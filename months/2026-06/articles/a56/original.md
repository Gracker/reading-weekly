# 从 5.9ms 到 1.0ms：一个 byte store 如何让 for 循环慢了 6 倍

先看一段 C++ 程序。请花半分钟读一下，心中估一个数——你觉得它跑完大概要多久？

```text
constexpr int N  = 1'000'000;
constexpr int NG = 262144;

auto* buf = new uint64_t[NG];
std::memset(buf, 0xfe, NG * 8);

for (int i = 0; i < N; ++i) {
  int g       = (i >> 7) & (NG - 1);     // 前 128 次 g=0，接下来 128 次 g=1…
  uint64_t w  = buf[g];                  // 读 64 位 word

  uint64_t fb = w & 0x8080808080808080ULL;
  int pos = fb ? (std::countr_zero(fb) / 8) : 0;

  ((uint8_t*)buf)[g * 8 + pos] = (i & 0x7f);  // 写入 1 byte
}
```

这段程序做的事其实不复杂：

1.  有一个 `uint64_t` 数组，全部初始化为 `0xfe`
2.  循环 100 万次，遍历方式简单说来：前 128 次迭代读写 `buf[0]`，接着 128 次读写 `buf[1]`，再 128 次读写 `buf[2]`……每 128 次前进一步。反复命中同一个 cache line——从缓存角度看这很友好
3.  每次循环：读一个 64 位值，做一点位运算，然后**修改其中 1 个字节**写回去。具体逻辑不用太关注，知道它只是做了简单的位运算就行。

由于循环是 `i` 从 0 到 N-1 的顺序推进，数组下标也顺次递增，预取器很容易预测。整段代码从时间局部性、空间局部性到硬件预取的角度来看，几乎挑不出毛病。

粗略来看，这段循环只有一次 L1 load、少量 ALU 运算和一次 store。直觉上，它不应该出现明显的 backend stall。据此估算的话，每次迭代一条 `mov` 加载、几条 ALU 位运算、一条 `mov` 写回。假设写回全命中 L1 缓存，每次迭代大约需要 5–8 个周期。100 万次 × 6 周期 ÷ 2.5 GHz ≈ **2.4 ms**。

实际跑一下：

```text
Time: 5.9 ms
```

**5.9 毫秒。** 不慢，但比直觉预期慢了一倍多。

* * *

## **思考...**

如果每次迭代只做一条读、几个位运算、一条写，到底是什么在拖慢它？

是 false sharing 吗？但单线程程序没有缓存一致性协议介入，排除。

是 cache miss 吗？连续 128 次都在操作同一个 slot，反复命中 L1d，缓存命中率高得不能再高。

分支预测出问题了吧？循环体里没有不可预测的 `if`，迭代次数在编译期就能推断。

那总不会是 TLB miss？整个数组才 2 MB，连 L2 都装得下。

* * *

## **继续思考...**

逐个排除之后，一个不起眼的细节突然变得醒目——**每次迭代读了一个完整的 `uint64_t`，但只修改了其中的一个 byte，然后写回去。**

读 → 改 1 byte → 写回 → 下一条又读同一个 64 位 word。

等一下。下一条迭代执行 `w = buf[g]` 的时候，我们刚才写进去的那个 byte 在哪？

它还在硬件的 **Store Buffer** 里。

![](articles/a56/images/a56-001.jpg)

等等，什么是 Store Buffer？为什么 CPU 内部有个 Store Buffer？因为 store 指令太慢了。一条 store 要把数据写进 L1d，但目标缓存行可能不在 L1d 里——比如被别的核心持有，需要先发 RFO（Request For Ownership）抢过来，来回几百个周期。如果没有 Store Buffer，流水线就得干等——store 不完成，后面的指令全卡住。换句话说，Store Buffer 存在的意义就是把流水线和写回 L1d 的漫长过程解耦：store 把数据往里一丢就算完事（指令可以退休了），流水线继续往前走，后台再慢慢排空。

可以把 Store Buffer 想象成 L1d 柜台前的一个待办筐。店员（L1d）处理一笔写入可能要等缓存行就位、要等总线空闲，但顾客（流水线）不必站在柜台前干等，把纸条丢进筐里就行。筐子里堆的纸条，店员有空再处理。

与此同时，为了让顾客不用傻等自己刚丢进去的纸条被处理完，柜台还有个快速通道叫 **Store-to-Load Forwarding**：如果顾客刚刚往筐里丢了张纸条（store），转头又来查同一个地址（load），店员直接从筐里把纸条抽出来递回去，不用等它变成正式文件。这个机制的独立性非常强，它运行在 store buffer 层面，不依赖 L1d 当前的状态，也不依赖任何一致性协议的握手。

这听起来完美——不是吗？我们刚写了一个 byte，下次读的时候 CPU 直接转发过来，什么都不用等。

但问题恰恰卡在"转发"这一步。Store-to-Load Forwarding 要能快速完成，有一个隐含前提：**store 完整覆盖了 load 要读的地址范围。** 如果你存的是一个完整的 64 位 uint64\_t，下一条指令读的也是同一个 64 位 uint64\_t，地址和长度完全匹配——这种情况下 forwarding 通常能走硬件的快速路径，额外代价很小。

但我们的场景里，store 只写了 **1 个 byte**，而紧跟着的 load 要读 **8 个 byte**。store 覆盖的地址范围（1 byte）只是 load 范围的子集。store buffer 里只有那个被修改的 byte 的新值——**剩下 7 个 byte 的最新数据还在 L1d 里**。

硬件这时候面临一个尴尬的局面：它不能简单地把 store buffer 里那 1 个 byte 直接"填充"给 8 byte 的 load——因为这相当于向处理器提供了不完整的数据。CPU 无法直接通过 Store Buffer 构造出这条 8-byte load 所需的完整数据，因此无法走最快的 forwarding 路径。于是只能走 **[Partial Store-to-Load Forwarding](https://zhida.zhihu.com/search?content_id=276743946&content_type=Article&match_order=1&q=Partial+Store-to-Load+Forwarding&zhida_source=entity)** 路径：等待 store 提交到 L1d 中，使完整的 64 位值在缓存中可用，再从缓存把完整的值读出来交给 load。不同微架构的具体实现并不完全相同——有的能用更激进的方式做 partial merge，有的则需要真正的 round-trip——但无论哪种，都会引入额外延迟。每次迭代都在等这条慢路径完成——积少成多，就是多出来的时间。

> 想深入了解 Store Buffer 的完整工作机制，请移步系列文章 [「底层系统基石 · 缓存篇」V —— 写策略、Store Buffer 与内存屏障](https://zhuanlan.zhihu.com/p/2048390129681686841)

* * *

## **尝试 1：全 Word 写入**

既然 byte→word 转发很慢，我们换个写法——不要写 1 个 byte，改成构造完整的 64 位值后一次性写回去（full-word RMW）：

```text
// 之前（byte store）：
((uint8_t*)buf)[g * 8 + pos] = (i & 0x7f);

// 改为（full-word store）：
buf[g] = (w & ~(0xFFULL << (pos * 8))) | ((uint64_t)(i & 0x7f) << (pos * 8));
```

只改了写入方式，访问模式完全不变。结果：

```text
byte store      5.9 ms
full-word RMW   3.2 ms    ← 快了 1.8 倍
```

**近两倍的提升，只靠多写了一点赘余的字节。** 这就是 Partial Store-to-Load Forwarding 的直接证据——换一种转发类型就能显著改善性能。

但 3.2ms 仍然不是终点。full-word RMW 虽然解决了 partial forwarding 的问题，但循环本身还在以非常短的距离反复读写同一个地址。还差什么？

问题更深一层：即使我们把 store 改成全字写入从而消除了 partial forwarding 的额外开销，我们仍然在对着**同一个地址**反复读-改-写。下一条迭代的 load 必须等上一条迭代的 store——这是 **RAW（Read-After-Write）数据依赖**：

> store → store buffer → load 命中 store buffer（转发）→ 再修改 → 又一个 store → ……

现代 CPU 依靠**[乱序执行](https://zhida.zhihu.com/search?content_id=276743946&content_type=Article&match_order=1&q=%E4%B9%B1%E5%BA%8F%E6%89%A7%E8%A1%8C&zhida_source=entity)**（Out-of-Order Execution）来从这种依赖中挤出并行度：当某条指令因为数据依赖而卡住时，CPU 可以背过身去执行后面那些不依赖它的独立指令，用其他人的进度"掩盖"等待的时间。这个能力的大小由 [Reorder Buffer](https://zhida.zhihu.com/search?content_id=276743946&content_type=Article&match_order=1&q=Reorder+Buffer&zhida_source=entity)（ROB）的容量决定——ROB 越大，能同时并行跟踪的指令越多，掩盖延迟的能力越强。

但这里有一个根本的限制：**如果后面那些指令也要等同一个地址上的数据，它们就不是"独立"的了。** 在我们的循环里，迭代 A 往 `buf[g]` 写了值，迭代 B 的 load 必须等迭代 A 的 store 完成。而迭代 C 的 load 又要等迭代 B 的 store 完成。这条依赖链把所有迭代**串行化**了——CPU 的乱序执行窗口里虽然可以装几十条迭代的指令，但它们全在等同一个地址上的上一次 store 完成。窗口再大也填不满，因为这个窗口里的所有指令都是**同一个依赖链上的**。

* * *

## **尝试 2：把依赖链打断**

核心问题：**每次迭代都在读自己上一次写的东西。** 如果连续迭代访问**不同**的数组元素，就不存在这个依赖了。

做法——在计算下标 `g` 时给 hash 加一个 bit mixer，把连续的输入打散到全空间：

```text
// 之前（顺序下标）：
int g = (i >> 7) & (NG - 1);

// 改为（hash mixer 打散）：
auto mix = [ {
    h ^= h >> 33; h *= 0xff51afd7ed558ccdULL;
    h ^= h >> 33; h *= 0xc4ceb9fe1a85ec53ULL;
    h ^= h >> 33; return h;
};
int g = mix(i) & (NG - 1);
```

mixer 是 MurmurHash3 的 finalizer，三个 XOR + 两个乘法 + 三个 shift，几纳秒之内完成。关键是 `mix(i)` 和 `mix(i+1)` 的值**完全不相关**——相邻迭代大概率访问不同地址。

结果：

```text
byte store      5.9 ms
full-word RMW   3.2 ms
hash mixer      1.0 ms    ← 再快 3 倍
```

1ms。从 5.9ms 到 3.2ms 再到 1.0ms，我们把这个循环的速度提升了将近六倍——每一步都是独立的、可归因的优化。

> 在不同平台上跑同样的代码，这个问题的影响程度并不一样。在 x86 架构上，同样的 toy benchmark 结果如下图所示

![](articles/a56/images/a56-002.jpg)

> Apple Silicon 和 x86 在 store buffer 深度、转发实现以及乱序窗口规模上存在差异，因此同样的模式在不同平台上的放大程度并不一致。本文并未进一步定位具体是哪一项微架构差异导致了这种量级上的区别，但优化方向在两类平台上保持一致。

Mixer 的工作原理很简单：一旦第 i 次迭代写入 `buf[A]` 而第 i+1 次迭代访问 `buf[B]`（`A ≠ B`），下一条 load 就不会在 store buffer 里撞上未排空的 store——因为 `buf[B]` 上一次被修改已经是很多个迭代之前的事情，store buffer 早就把它排空进 L1d 了。load 直接从 L1d 命中，3–4 个周期完事，没有 forwarding，没有依赖链，流水线全速运转。

* * *

到这里，我们用两个控制变量实验分别隔离了两种不同的瓶颈：

| 实验 | 改变什么 | 结果 |
| --- | --- | --- |
| byte → fullword | forwarding 类型 | 5.9ms → 3.2ms |
| fullword → mixer | 地址依赖关系 | 3.2ms → 1.0ms |

两者各自独立地揭示了 Partial Store-to-Load Forwarding 和 [RAW 依赖链](https://zhida.zhihu.com/search?content_id=276743946&content_type=Article&match_order=1&q=RAW+%E4%BE%9D%E8%B5%96%E9%93%BE&zhida_source=entity)串行化 OOO 的影响。

* * *

## **实战：Swiss Table 的性能优化**

以上不是一个虚构的 toy example。这段 benchmark 来自我在实现 **[Swiss Table](https://link.zhihu.com/?target=https%3A//go.dev/blog/swisstable)** 时遇到的真实瓶颈。

Swiss Table 是 Go 语言内置 map 的底层算法。它的核心数据结构是一个 `uint64_t` 数组——每个 64 位 word 紧凑存储着 8 个 slot 的控制字节（control bytes）。每次插入、查找都要读这个 word、做位运算匹配、然后写回 1 个 byte——在控制字节（control bytes）的更新路径上，与 toy benchmark 存在相似的读-改-写模式。

测试场景：**顺序插入 100 万个整数键值对**。

初始版本用的是 `std::hash<int>`（在 aarch64 上返回 key 本身）。连续 key 的 hash 也是连续的：低 7 位（h₂，控制匹配标签）循环变化，高位（h₁，决定组号）缓慢增加。每 128 个连续键落入同一个控制字组——和 toy benchmark 一模一样的模式。

结果：

-   插入 100 万条：**438 ms**
-   `std::unordered_map` 同样操作：12 ms

定位流程：

1.  perf 发现 `stall_backend_mem` 极高 → 怀疑 store 相关瓶颈
2.  把 `((uint8_t*)ctrl)[pos] = h2` 改成 full-word RMW → **几乎没有改善** ← 这和 toy benchmark 不一样！
3.  反复 profile，发现大量时间花在同一个 group 上的反复 probe → OOO 被 RAW 链锁死
4.  在 hash 后面插入 bit mixer → **438ms → 10ms，43 倍加速**

为什么步骤 2 在 toy benchmark 里有用（1.8x），在真实 Swiss Table 里却没用？

因为真实 Swiss Table 走的是完整插入路径——除了读写 ctrl word，还有 h₁/h₂ 拆分、probe 循环、空槽检测等大量额外计算。迭代体越大，RAW 依赖链锁住的指令越多，partial forwarding 那 3–5 个周期的节省被淹没在成百上千个周期的依赖等待中。

我们用一个 2×2 的 benchmark 来验证——在接近真实负载（85% load factor）的环境下测试四种组合：

```text
byte store   full-word RMW
identity     52.7 ms      53.7 ms         ← 几乎一样
hash mixer    1.1 ms       1.1 ms         ← 几乎一样
```

在真实高负载哈希表中，主要的性能瓶颈已经不是 Store-to-Load Forwarding，而是 **primary clustering**——连续 key 导致 probe 链不断延长，大量时间花在逐组探测上。如果你感兴趣，可以去 **[Swiss Table](https://link.zhihu.com/?target=https%3A//go.dev/blog/swisstable)** 学习。mixer 通过打散 key 分布，把 probe 链从几十次压缩到 1–2 次，最终达到了 48 倍的性能差距。换句话说，toy benchmark 回答的是“这个机制能否成为瓶颈”，而真实系统回答的是“在这个工作负载下，哪个瓶颈才是主要矛盾”。

> 在 x86 上跑同样的完整版 benchmark，结果和 M5 的格局基本一致

![](articles/a56/images/a56-003.jpg)

这也说明了：真实系统的瓶颈往往是多重因素叠加的结果，不能简单外推。

在我加入 mixer 之后，我实现的整体的 Swiss table 的性能得到了显著的优化

| 场景 | 优化前 | 优化后 | std 对照 |
| --- | --- | --- | --- |
| 顺序插入 | 438ms | 10ms | 12ms |
| 随机插入 | 226ms | 9ms | 35ms |
| 混合操作 | 834ms | 53ms | 70ms |

不是算法换成了更优的，不是重写了存储布局，就一条——**在 hash 后面接了一个 5 行的 bit mixer。**

* * *

## **结语**

现代 CPU 为性能优化提供了极其精密的硬件——Store Buffer、乱序执行、store-to-load forwarding——但它们的运作有其边界条件。一个 byte store 和紧跟着的 full-word load 之间，不是"简单转发"，而是 partial forwarding 的额外开销；连续迭代反复访问同一地址，不是"缓存友好"，而是 RAW 依赖链把整个乱序窗口锁死。

当你面对一个"看起来毫无问题"的循环，别只盯着大 O 复杂度，可以看看你的 store 和 load 之间，是不是藏着硬件比你先察觉的秘密。

* * *

## **附：Benchmark 复现**

本文所有 benchmark 均可在线复现。

### **Toy benchmark（Partial Store-to-Load Forwarding 与 RAW 依赖链）**

用于隔离并验证：

-   byte store → full-word load 带来的 Partial Store-to-Load Forwarding 开销；
-   连续访问同一地址导致的 RAW（Read-After-Write）依赖链对乱序执行的限制。

在线复现：

**[https://quick-bench.com/q/kEv1k\_6gKLAtkY1xSYJhIh3Qeoo](https://link.zhihu.com/?target=https%3A//quick-bench.com/q/kEv1k_6gKLAtkY1xSYJhIh3Qeoo)**

* * *

### **提取版 Swiss Table benchmark**

用于模拟 Swiss Table 控制字节（control byte）路径：

-   保留 probe sequence；
-   保留空槽检测逻辑；
-   保留 control byte 更新；
-   分别测试 identity hash / mixer 与 byte store / full-word RMW 的组合。

需要说明的是，这并不是完整的 Swiss Table 实现，而是为了隔离控制字节更新路径的影响，从真实实现中提取出的 benchmark。这样可以避免 resize、key 比较、payload 操作等额外因素掩盖本文讨论的微架构效应。

在线复现：

**[https://quick-bench.com/q/hv7\_ez6riX6ZQ3uzoSDhgnQFqIQ](https://link.zhihu.com/?target=https%3A//quick-bench.com/q/hv7_ez6riX6ZQ3uzoSDhgnQFqIQ)**

* * *

如果你在不同平台（x86、Apple Silicon 等）上得到了不同结果，也分享给我。微架构实现细节不同，效应大小可能存在差异；但本文讨论的两类现象——Partial Store-to-Load Forwarding 与由地址相关性导致的 RAW 依赖链，其优化方向是一致的。