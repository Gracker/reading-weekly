# EC2 的 PMC：测量 IPC

![](articles/a60/images/a60-001.png)

*随负载扩展时的 IPC 与 LLC 负载*

性能监控计数器（Performance Monitoring Counters，PMC）现在已可从 AWS EC2 云中的专用主机（dedicated host）类型上公开使用。全世界的 PMC 爱好者欢呼吧！（我们一共六个人。）以后这类人应该会更多：随着处理器规模和存储设备速度的提升，常见的瓶颈正从磁盘转向内存子系统。CPU 缓存、MMU、内存总线和 CPU 互连，这些只有靠 PMC 才能分析。

> 内存是新的磁盘。

如果你对 PMC 还陌生，简而言之，它们是一类特殊的硬件计数器，可以通过处理器寄存器访问，并通过特定指令来启用和读取。PMC 提供的是别处拿不到的低层 CPU 性能统计。

本文会总结 EC2 上可用的 PMC（仅限专用主机，例如 m4.16xl、i3.16xl），并演示如何测量 IPC。注意 PMC 也叫 HPC（hardware performance counters），还有别的叫法。

### EC2 专用主机的 PMC

可用的 PMC 是 [Intel 64 与 IA-32 架构开发者手册：第 3B 卷](http://www.intel.com/content/www/us/en/architecture-and-technology/64-ia-32-architectures-software-developer-vol-3b-part-2-manual.html) 18.2.1.2 节「Pre-defined Architectural Performance Events」、表 18-1「UMask and Event Select Encodings for Pre-Defined Architectural Performance Events」中列出的架构级 PMC。下面是我自己画的一张表，附上事件助记符示例。

**架构级 PMC**

| 事件名称                 | UMask | Event Select | 事件掩码助记符示例      |
|----------------------------|-------|--------------|----------------------------------|
| UnHalted Core Cycles       | 00H   | 3CH          | CPU_CLK_UNHALTED.THREAD_P        |
| Instruction Retired        | 00H   | C0H          | INST_RETIRED.ANY_P               |
| UnHalted Reference Cycles  | 01H   | 3CH          | CPU_CLK_THREAD_UNHALTED.REF_XCLK |
| LLC Reference              | 4FH   | 2EH          | LONGEST_LAT_CACHE.REFERENCE      |
| LLC Misses                 | 41H   | 2EH          | LONGEST_LAT_CACHE.MISS           |
| Branch Instruction Retired | 00H   | C4H          | BR_INST_RETIRED.ALL_BRANCHES     |
| Branch Misses Retired      | 00H   | C5H          | BR_MISP_RETIRED.ALL_BRANCHES     |

这七个架构级 PMC 有什么特别之处？

它们确实能让你对 CPU 的关键行为有个不错的整体把握。但 Intel 还把这一组选成了「黄金集合」，在 PMC 手册里优先突出，并且它们的存在可以通过 CPUID 指令暴露出来。

注意这里 LLC 的 Intel 助记符是「longest latency cache」（最长延迟缓存），但它也被称为「last level cache」（最后一级缓存）或「level 3 cache」（假定它是 L3）。

### PMC 的用法

在演示 PMC 之前，需要知道它们有两种截然不同的用法：

-   **计数（Counting）**：给出某个区间内的计数值。
-   **采样（Sampling）**：基于事件数量触发中断，对程序计数器或栈回溯进行采样。

计数很便宜。采样的开销更高，取决于中断频率（可通过调整事件触发阈值来调节），以及你读的是 PC 还是整条栈回溯。

我这次用计数方式来演示 PMC，用来测量 IPC。

## 测量 IPC

每周期指令数（Instructions-per-cycle，IPC）是 PMC 分析的一个好起点，通过计数 instruction 和 cycle 两类 PMC 得到。（在某些系统上会显示它的倒数，即每指令周期数 CPI。）

IPC 之于 CPU 就像每加仑英里数（miles-per-gallon）之于汽车：看的是单位投入能换多少产出。这里的资源不是汽油升数而是 CPU 周期，结果不是行驶里程而是 retire（即完成）的指令数。用固定的周期资源完成越多指令越好。

为保持篇幅简短，IPC 的一些注意事项我就略过了。有些情况下它有误导性，比如程序遭遇更多自旋锁竞争、而那些自旋指令恰好非常快时，IPC 反而上升。就像 MPG 也会有误导，因为它受行驶路线影响，不只是车本身的特性。

我会用 Linux 的 [perf](https://brendangregg.com/perf.html) 命令来测量程序 noploop 的 IPC，这个程序循环执行一串 NOP 指令（空操作）：

    # perf stat ./noploop
    ^C./noploop: Interrupt

     Performance counter stats for './noploop':

           2418.149339      task-clock (msec)         #    1.000 CPUs utilized
                     3      context-switches          #    0.001 K/sec
                     0      cpu-migrations            #    0.000 K/sec
                    39      page-faults               #    0.016 K/sec
         6,245,387,593      cycles                    #    2.583 GHz                      (75.03%)
       <not supported>      stalled-cycles-frontend
       <not supported>      stalled-cycles-backend
        24,766,697,057      instructions              #    3.97  insns per cycle          (75.02%)
            14,738,991      branches                  #    6.095 M/sec                    (75.02%)
                24,744      branch-misses             #    0.17% of all branches          (75.04%)

           2.418826663 seconds time elapsed

我在输出里标出了 IPC（「insns per cycle」）。我喜欢拿 noploop 做个合理性检查。这颗处理器是 4 发射宽度（指令预取/解码宽度），每个 CPU 周期最多能处理 4 条指令。由于 NOP 是最快的指令（它什么都不做），它可以以 4.0 的 IPC 速率 retire。加上一点循环逻辑后（程序是在一个 NOP 块上循环），这个值降到 3.97。

「\<not supported>」的指标表示该 PMC 当前不可用（在这个例子里，它们不在架构级集合之内）。

你也可以用 perf -a 测量整个系统。这次我测的是一次软件构建：

    # perf stat -a -- sleep 10

     Performance counter stats for 'system wide':

         641398.723351      task-clock (msec)         #   64.116 CPUs utilized            (100.00%)
               379,651      context-switches          #    0.592 K/sec                    (100.00%)
                51,546      cpu-migrations            #    0.080 K/sec                    (100.00%)
            13,423,039      page-faults               #    0.021 M/sec
     1,433,972,173,374      cycles                    #    2.236 GHz                      (75.02%)
       <not supported>      stalled-cycles-frontend
       <not supported>      stalled-cycles-backend
     1,118,336,816,068      instructions              #    0.78  insns per cycle          (75.01%)
       249,644,142,804      branches                  #  389.218 M/sec                    (75.01%)
         7,791,449,769      branch-misses             #    3.12% of all branches          (75.01%)

          10.003794539 seconds time elapsed

这里报告的 IPC 是 0.78。

perf 也能按时间间隔打印统计（-I），但输出会变得很啰嗦。我写了一个小包装脚本，把架构级 PMC 整理并汇总到一行里。它就是 [pmcarch](https://github.com/brendangregg/pmc-cloud-tools/blob/master/pmcarch)（第一版）：

    # pmcarch 1
    CYCLES        INSTRUCTIONS    IPC BR_RETIRED   BR_MISPRED  BMR% LLCREF      LLCMISS     LLC%
    90755342002   64236243785    0.71 11760496978  174052359   1.48 1542464817  360223840  76.65
    75815614312   59253317973    0.78 10665897008  158100874   1.48 1361315177  286800304  78.93
    65164313496   53307631673    0.82 9538082731   137444723   1.44 1272163733  268851404  78.87
    90820303023   70649824946    0.78 12672090735  181324730   1.43 1685112288  343977678  79.59
    76341787799   50830491037    0.67 10542795714  143936677   1.37 1204703117  279162683  76.83
    [...]

这来自 EC2 上一个生产实例，输出每行是一秒钟的汇总。

### 解读 IPC

对真实应用，我会这样解读 IPC：

-   **IPC \< 1**：很可能是 stall cycle 受限，也很可能是内存受限（还需要更多 PMC 来确认）。stall cycle 是 CPU 没有向前推进的时候，多半是在等内存 I/O。这种情况下，去看内存使用：分配更少或更小的对象、做零拷贝、看 NUMA 与内存放置的调优。[CPU 火焰图](https://brendangregg.com/FlameGraphs/cpuflamegraph.html) 能显示这些 stall cycle 期间是哪些代码在 CPU 上运行，应该能给出该从哪查内存使用的线索。
-   **IPC \> 1**：很可能是指令受限。去看指令： [CPU 火焰图](https://brendangregg.com/FlameGraphs/cpuflamegraph.html) 能显示是哪些代码在 CPU 上执行指令，想办法减少被执行的代码量。

你可以把 IPC 和火焰图结合起来一次看全：[CPI 火焰图](https://brendangregg.com/blog/2014-10-31/cpi-flame-graphs.html)（CPI 是 IPC 的倒数）。这需要用 PMC 的采样模式在溢出事件上抓栈回溯。不过这样做有它的注意事项，我会在另一篇文章里讲。

注意我用的是较新的 Linux 内核，4.4 以上。旧内核（3.x）上曾有一个问题，PMC 会被错误地计量，导致 IPC 测出来是错的。

## RxNetty 案例

2015 年我发现，要充分理解 RxNetty 和 Tomcat 随客户端负载扩展时的性能差异，PMC 非常关键。Tomcat 为每个连接用线程来服务请求，而 RxNetty 用事件循环线程。在客户端数量从低到高变化时，Tomcat 的每请求 CPU 周期数基本不变，而 RxNetty 随着客户端增多变得*更*高效，每请求消耗的 CPU *更少*。你猜得出为什么吗？

![](articles/a60/images/a60-002.png)
*随负载扩展时的 IPC 与 CPU/req*

点开这份幻灯片看我的解释，在[第 25-27 页](https://brendangregg.com/Slides/RxNetty_vs_Tomcat_April2015/#25)（这些幻灯片来自 [WSPerfLab](https://github.com/Netflix-Skunkworks/WSPerfLab/tree/master/test-results) 仓库，总结了我、Nitesh Kant 和 Ben Christensen 的一项研究）。

我们已知请求率高出 46%，于是开始研究，想找出并量化原因。有 5% 是 X 造成的，3% 是 Y 造成的，诸如此类。但研究了几周之后还差一截：那 46% 里有超过 10% 无法解释。我反复核对数字，每次都对不上。这让我抓狂，也开始怀疑之前找到的所有结论。

靠 PMC 我找出了最后这一截性能差异，数字终于对上了！我们能把 46% 的差异拆开，解释每一个百分点。非常痛快。这也说明了 PMC 的重要性：理解 CPU 层面的差异是这个行业里的常见任务，没有 PMC，你手里永远少一块拼图。

这项研究是在物理机上做的，不是 EC2，当时我测量并研究了数十个 PMC。但我在那份幻灯片总结里列出的关键 PMC 是 IPC 和 LLC 的测量，这些现在都能用 EC2 上可用的架构级 PMC 做出来。

## 在云里这怎么可能做到？

你也许会奇怪，云里的客户机究竟怎么读 PMC。原理是这样的：PMC 通过特权指令 RDMSR 和 WRMSR 来配置（我写过一篇 [EC2 的 MSR](http://www.brendangregg.com/blog/2014-09-15/the-msrs-of-ec2.html)），用 RDPMC 来读取。特权指令会引起 guest exit，由 hypervisor 处理。hypervisor 于是可以运行自己的代码，在硬件实际允许时配置 PMC，并在客户机之间做上下文切换时保存和恢复其状态。

主流 Xen 多年前就支持这个功能，叫虚拟性能监控单元（vPMU）。在 Xen 启动行里用 vpmu=on 配置。不过它很少被打开。为什么？

PMC 有几百个，vpmu=on 时全部暴露。其中一些会不会带来安全风险？已有一批论文展示了 PMC 侧信道攻击：在向已知目标程序发送输入的同时测量某些 PMC，最终可以泄露目标状态的比特。这类攻击在实际中不太可能发生，而且这类攻击也不限于 PMC（比如还有计时攻击），但你还是能理解一个偏执的安全策略为什么不希望默认打开全部 PMC。

在云里做这类攻击更难，因为 Xen 在客户机之间做上下文切换时也会把 PMC 换掉。但话说回来，如果并非全都需要，为什么要打开全部 PMC 呢？设想我们能给安全环境建一个允许的 PMC 白名单。这个问题我在 2015 年底琢磨过，最后给 Xen 贡献了 [x86/VPMU: implement ipc and arch filter flags](http://xenbits.xen.org/gitweb/?p=xen.git;a=commitdiff;h=e3cce1799df2f957dfa00f84a5315cbf896490fe) 补丁，提供两套白名单集合作为选项，用 vpmu 启动标志选择：

-   **ipc**：只够测 IPC 的 PMC。最小集合。
-   **arch**：七个架构级 PMC（见上表）。包含 IPC。

还可以加更多集合。比如我能设想一个扩展集合，允许做一些 Intel vTune 分析。

AWS 刚刚启用了架构级 PMC。我那组补丁可以作为一个如何实现这种白名单的示例，不过 EC2 的实现方式可能与此不同。

## 结论

PMC 对分析现代系统的一个瓶颈（如果不是*唯一*的瓶颈的话）至关重要：内存 I/O。EC2 云的专用主机上现在有了一组 PMC，足以对内存 I/O 问题做高层分析。我在本文里用它们测量 IPC，它能指出你的应用是更可能受内存限制还是受指令限制，从而引导后续的调优方向。

我以前就用过 PMC，它们帮你找到的收益小到个位数百分比，大到 2 倍。对 Netflix 这样的公司，净结果是我们的工作负载在 EC2 上会跑得更快，因为我们能用 PMC 找到这些性能收益。下次有人只靠微基准测试来比较云的时候，想想这一点。重要的不只是开箱性能，还有你观察和调优自己应用的能力。

> 你没法分析的云，就是一朵更慢的云。

感谢 Netflix 支持我这项工作的人、在 vPMU 上付出的 Xen 社区，以及 Amazon 和 Intel 让这事成真的所有人！（感谢 Joe、Matt、Subathra、Rosana、Uwe、Laurie、Coburn、Ed、Mauricio、Steve、Artyom、Valery、Jan、Boris 等等。）(是的，我很开心。)
