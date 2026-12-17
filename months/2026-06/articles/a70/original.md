> 在 [CppCon 2024](https://zhida.zhihu.com/search?content_id=259682215&content_type=Article&match_order=1&q=CppCon+2024&zhida_source=entity) 上，来自 Optiver 的 David Gross 分享了《When Nanoseconds Matter: Ultrafast Trading Systems in C++》）。在上一篇中，我们通过对“订单簿”这个核心数据结构的不断打磨，揭示了性能优化的前5项原则。在本篇中，我们需要将“订单簿”产生的信息传递给下游多个并行的交易策略。这就是关于后5项原则的下一站：**网络与并发**。

### 尝试六：从内核到用户态

传统上，网络数据包会先进入操作系统的内核，经过层层协议栈处理，最后才被我们的应用程序读取。对于纳秒必争的世界，这太慢了，而且充满了不确定性（Jitter）。

我们需要“抄近道”，绕过操作系统。这就是所谓的 [内核旁路](https://zhida.zhihu.com/search?content_id=259682215&content_type=Article&match_order=1&q=%E5%86%85%E6%A0%B8%E6%97%81%E8%B7%AF&zhida_source=entity)（Kernel Bypass）技术。

![](articles/a70/images/a70-001.png)

-   **内核旁路 (Kernel Bypass)**：使用像 [Solarflare OpenOnload](https://zhida.zhihu.com/search?content_id=259682215&content_type=Article&match_order=1&q=Solarflare+OpenOnload&zhida_source=entity)（透明替换 socket 调用）或 [TCPDirect](https://zhida.zhihu.com/search?content_id=259682215&content_type=Article&match_order=1&q=TCPDirect&zhida_source=entity)（自定义 TCP/UDP 栈）这样的技术，让应用程序直接与网卡硬件交互，绕过内核。
-   **EF\_VI / [DPDK](https://zhida.zhihu.com/search?content_id=259682215&content_type=Article&match_order=1&q=DPDK&zhida_source=entity)**：更进一步，直接在 Layer 2 操作，应用程序完全控制数据包收发和缓冲区管理，延迟最低，但复杂性也最高。

内核旁路，省去的是一次内存复制的延迟。下图是一个真实数据对比，你可以清晰地看到内核（Kernel，红色曲线）和用户态网络（如 ef\_vi，蓝色曲线）之间的巨大鸿沟，延迟从几微秒降低到了几百纳秒。

![](articles/a70/images/a70-002.png)

这引出了我们旅程中的第六条原则，它与第四条“极致简单”遥相呼应，但视角不同：

> **原则 #6: 真正的效率，在于做减法而不是加法**

![](articles/a70/images/a70-003.png)

Linux 内核是一部精美绝伦的机器，它设计用来处理通用计算的各种复杂情况。但对于我们的特定需求——尽可能快地接收原始数据包——内核的大部分功能都成了不必要的开销。移除它们，就是效率的来源。

审视你的系统，问问自己：“哪些层是真正必需的？” 移除那些为了通用性或便利性而添加、但在你的特定场景下只会增加开销的层。简洁的架构往往更快。

### 尝试七：共享内存与消息分发

好了，数据通过内核旁路进入了我们的机器。现在，我们需要将解码后的订单簿信息分发给机器上的几十个交易策略进程。

![](articles/a70/images/a70-004.png)

传统的方式是使用本地套接字（sockets）。但这又回到了原则 #6：我们真的需要套接字吗？套接字是为了跨机器、跨网络通讯而设计的复杂协议。

更直接、更快速的方式是**共享内存（Shared Memory）**。它允许不同的进程直接读写同一块物理内存，没有任何内核的介入。这就是我们能得到的最快的进程间通讯方式。

在共享内存的世界里，什么工作得最好？答案和我们之前得出的结论一样：**连续的数据块，也就是数组。** 而在并发模型上，为了避免复杂的锁和争用，最佳实践是：**单写多读 (Single-Writer, Multiple-Readers)**。

![](articles/a70/images/a70-005.png)

这是我们系统架构的一个缩影：一个专门的“解码进程”通过内核旁路接收数据，更新共享内存中的订单簿，而所有的“策略进程”都只是从这块共享内存中读取信息。

这种架构不仅快，而且健壮。每个策略都是一个独立的进程，一个策略崩溃了，不会影响到其他策略，最大化地隔离了风险。

### 设计一个闪电般快的并发队列

现在，问题的核心落在了如何设计一个高效的、基于共享内存的、单写多读的并发队列上。这个队列需要将订单簿的更新事件（Add, Modify, Delete）从解码进程广播给所有策略进程。

在设计用于进程间通信（IPC）的并发队列时，我们面临许多选择。我们需要什么样的队列？

| 特性 | 选择及原因 |
| --- | --- |
| 固定大小 (Bounded)? | 是 – 更简单，更快，避免动态内存分配 |
| 阻塞 (Blocking)? | 否 – 读取者不应影响写入者（避免慢消费者阻塞） |
| 消费者数量 (# Consumers)? | 多个 (Many) – 需要支持扇出 (Fan-out) |
| 消息大小 (Message Size)? | 可变长度 (Variable length) – 更灵活 |
| 分发 (Dispatch)? | 扇出 (Fan-out) – 所有消费者看到相同数据 |
| 类型支持 (Type Support)? | PODs (Plain Old Data) – 易于在共享内存中传输 |

面对这些需求，市面上有许多成熟的并发队列库，比如 [LMAX Disruptor](https://zhida.zhihu.com/search?content_id=259682215&content_type=Article&match_order=1&q=LMAX+Disruptor&zhida_source=entity), Aeron。它们都非常优秀。但作为一个追求极致和理解本质的工程师，我们不禁要问：我们能自己做一个吗？而且做得更好吗？

> **原则 #7: 为正确的任务选择正确的工具。**

![](articles/a70/images/a70-006.png)

这句话的另一层含义是：当没有完全合适的工具时，就亲手打造一个。

我们的设计 (`[FastQueue](https://zhida.zhihu.com/search?content_id=259682215&content_type=Article&match_order=1&q=FastQueue&zhida_source=entity)`) 极其简单，这是一个 SPSC (Single Producer, Single Consumer) 队列，但可以通过为每个消费者实例化独立的读取逻辑来实现 SPMC (Single Producer, Multiple Consumer) 的扇出效果。

它的核心只有两个原子计数器，都放在共享内存中，来实现无锁操作。并且为了避免伪共享（False Sharing），各自独占一个缓存行。

-   `mReadCounter`: 所有数据都已就绪，可供读取的位置。
-   `mWriteCounter`: 写入者将要写入的位置

![](articles/a70/images/a70-007.png)

![](articles/a70/images/a70-008.png)

这两个计数器都只由写入者（Producer）更新。读取者（Consumers）只读不写。

该队列对外的接口也很简洁，一个是给写入的接口**Write**，一个是给尝试读取的接口**TryRead**：

**写入流程：**

![](articles/a70/images/a70-009.png)

1.  写入者先移动 `mWriteCounter`，为新消息“预留”出空间。
2.  然后，写入者将消息数据（包括长度头）拷贝到队列的缓冲区中。
3.  最后，写入者移动 `mReadCounter`，宣告这块数据已准备就绪。

![](articles/a70/images/a70-010.png)

> 从C++语言标准的角度看，Write函数中`std::memcpy` 区域存在数据竞争（Data Race），因为我们在向一个非原子区域写入，而其他线程可能正在读取它。尽管在 x86 架构下，配合正确的内存序和逻辑检查，这个算法在实践中是正确的，但它游走在语言标准的灰色地带。这也是像 `seqlocks` 这类无锁技术在标准C++中难以“合法”实现的原因。这是一个充满争议和深度的话题，我们今天点到为止。

**读取流程：**

![](articles/a70/images/a70-011.png)

1.  读取者检查自己的本地读取位置是否等于全局的 `mReadCounter`。如果相等，说明没有新数据。
2.  如果不等，就先读取消息的长度头。
3.  **关键**：在真正拷贝消息体之前，再次检查 `mWriteCounter`，确保在读取期间没有发生环形队列的回绕（wrap-around）。这是一个安全检查。
4.  拷贝消息体。
5.  再次检查 `mWriteCounter`，确保万无一失。

![](articles/a70/images/a70-012.png)

这个设计的美妙之处在于，写入者和读取者之间几乎没有争用。写入者只管写，读取者只管读。唯一的同步点就是那两个原子计数器。

我们的 `FastQueue` 在经过如下3个关键优化后，性能超越了业界顶尖的 Aeron 和 Disruptor（在我们的特定测试场景下）：

-   **优化1、缓存写入计数器**：不是每写一条消息就更新 `mWriteCounter`，而是一次性批量“预留”一大块空间（比如100KB），这使得更新原子变量的昂贵操作从“每条消息一次”降低到“每几千条消息一次”。

![](articles/a70/images/a70-013.png)

-   **优化2、数据对齐**：将每条消息对齐到8字节边界，这是x86上最高效的访问粒度。

![](articles/a70/images/a70-014.png)

-   **优化3、缓存读取计数器**：读取者在本地缓存 `mReadCounter` 的值，如果知道还有很多数据可读，就没必要频繁地去访问共享内存中的那个原子变量。

![](articles/a70/images/a70-015.png)

最终的结果令人振奋。我们的“简单”队列，在大部分情况下都取得了最好的吞吐量。这再次印证了原则 #4：**简单是终极的复杂**。我们没有使用任何复杂的锁、框架或上万行代码的库，仅仅通过对硬件行为和并发模型的深刻理解，就打造出了一个3000万TPS的性能猛兽。

![](articles/a70/images/a70-016.png)

### 尝试八：性能监控

性能不是一次性的成就，而是一个持续的过程。代码会变，依赖会变，硬件会变，市场环境也会变。昨天的最优解可能明天就不是了。

所以，没有持续的测量和监控，性能必然会逐渐下降。

对于高性能的系统，就必须配套高性能、高精度的度量手段。如下就介绍两种常用的方法：**侵入式打点**和**编译插桩**：

-   **侵入式打点 (Intrusive Probes)**：在代码关键路径插入测量点（如使用 RAII 对象记录时间戳），调用rdtsc()，直接纳秒级读取CPU时间戳计数器，并将结果写入低延迟队列，由单独线程异步处理（写入磁盘或发送到监控系统）。

![](articles/a70/images/a70-017.png)

-   **[Clang X-Ray](https://zhida.zhihu.com/search?content_id=259682215&content_type=Article&match_order=1&q=Clang+X-Ray&zhida_source=entity)**：编译器级别的插桩。编译时可用`-fxray-instrument`编译选项，在函数入口和出口插入 `nop` 指令。运行时可以用`__xray_set_handler(MyHandler)`动态地将 `nop` 替换为自定义的 profiling 函数（如记录时间戳），并用`__xray_patch_function(id)`实现低开销、按需开启的 profiling。这是一种比侵入式打点更灵活的方式。在不开启时，也不会有额外开销。

![](articles/a70/images/a70-018.png)

-   **自动化监控与告警 (Automated Monitoring & Alerting)**：将测量数据导入时序数据库（如 Prometheus, InfluxDB），使用 Grafana 等工具可视化。关键是设置自动化检查和告警，当延迟超过阈值或出现异常分布时能及时发现。

![](articles/a70/images/a70-019.png)

这个实验揭示了一个残酷的真相。

> **原则 #8: 比变快更好的是保持快。**

![](articles/a70/images/a70-020.png)

### 尝试九：系统是个整体性

我们已经优化了数据结构，优化了并发模型。我们的系统在单项测试中表现完美。但这就够了吗？

我们做一个实验。编写一个程序，它在内存中进行随机访问，模拟缓存不友好的操作。代码如下：

![](articles/a70/images/a70-021.png)

我们先在一个CPU核心上运行一个实例（蓝色曲线），可以看到它的吞吐量随着工作集大小的增加而下降，清晰地反映出L1, L2, L3缓存的边界。

然后，我们在六个不同的CPU核心上同时运行六个这样的实例。它们之间不共享任何数据，完全独立。结果如何？在L1和L2缓存区域，它们的性能几乎不受影响。但一旦工作集进入L3缓存（这是一个被所有核心共享的缓存），所有进程的性能都急剧下降。六个进程的总吞吐量，几乎和一个进程一样（看右边的“扩展因子”红虚线，跌至接近1）。

![](articles/a70/images/a70-022.png)

你可能已经把你的代码优化到了极致，但如果你不关心整个系统，你的努力可能付诸东流。这引出了我们最后两条原则。

> **原则 #9: 将系统视为一个整体来思考。**

![](articles/a70/images/a70-023.png)

你的应用程序不是孤立存在的。它和其他几十个应用程序共享着服务器的资源——CPU核心、缓存、内存带宽。你不能只盯着自己的代码。你必须像一个城市规划师一样，思考整个服务器的资源分配和布局。

一个进程对共享L3缓存的滥用，会拖慢所有其他进程。

> **原则 #10: 你同事的代码，也可能影响你代码的性能。**

![](articles/a70/images/a70-024.png)

这是原则#9的社会学延伸。低延迟编程最终是一项团队运动。你需要建立一种性能文化，让团队里的每个人都理解并遵循这些原则。一个人的“坏代码”（比如，在关键路径上随意使用 `std::map` 或进行无节制的内存分配），可能会成为整个系统的瓶颈，让你所有人的优化都化为泡影。

### 结语

我们从一个简单的订单簿出发，一路攀登，从数据结构到CPU微观架构，从内核旁路到无锁队列，最后到达了对系统整体性的思考。

低延迟编程，和市场交易一样，是一场“不能犯错的游戏”。没有银弹。它关乎纪律、关乎对第一性原理的深刻理解、关乎对简单性的不懈追求。它要求我们不仅仅是程序员，更是硬件的知音、数据的侦探和系统的架构师。

最后，别忘了，还有一个最重要的“延迟”——**上市时间（Time to Market）**。保持简单，不仅因为简单的东西快，更因为简单的东西容易构建、理解和维护。这能让你更快地把想法变成现实。

这，或许才是最终的胜利。

### 点击**关注**，共同进步

**拓展阅读**：[Optiver交易性能调优10法（上篇）](https://zhuanlan.zhihu.com/p/1920020055720190557)：

**参考文档**：[演讲官方视频](https://link.zhihu.com/?target=https%3A//optiver.com/working-at-optiver/career-hub/designing-low-latency-cpp-systems/)
