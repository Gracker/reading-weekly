# 内存分配的隐藏成本

[← Slow Symbol Loading in Microsoft’s Profiler, Take Two](https://randomascii.wordpress.com/2014/11/04/slow-symbol-loading-in-microsofts-profiler-take-two/)

[Home Network Printer Setup That Works →](https://randomascii.wordpress.com/2015/01/05/home-network-printer-setup-that-works/)

## [Hidden Costs of Memory Allocation](https://randomascii.wordpress.com/2014/12/10/hidden-costs-of-memory-allocation/)

Posted on [December 10, 2014](https://randomascii.wordpress.com/2014/12/10/hidden-costs-of-memory-allocation/ "1:12 am") by [brucedawson](https://randomascii.wordpress.com/author/brucedawson/ "View all posts by brucedawson")

![IMG_8410 cropped](articles/a55/images/a55-001.jpg)理解内存分配的成本很重要，但这一成本出奇地难以测量。用计时器包裹 new[] 和 delete[] 调用似乎很合理。然而，对大缓冲区来说，这些计时器可能漏掉这些操作真实成本的 99% 以上，而这些隐藏成本比我预期的更大。

进一步复杂化这些测量的是：结果证明部分成本可能记在另一个进程上，因此不会出现在你可能合理做出的任何计时中。

在这篇（Windows 特定的）文章中，我将解释这些隐藏成本是什么、它们如何隐藏、如何测量它们，以及你应该怎么做。

## 快速测试

要完整记录释放并重新分配内存（而不是重用）的成本，你需要测量哪些？

1.  分配和释放内存所花的时间
2.  使用内存所花的时间
3.  系统进程中消耗的 CPU 时间
4.  以上全部

剧透：答案是 #4。对足够大的内存块，分配和释放内存的时间只是与分配相关的 CPU 成本的一部分。细节如下。

## 我喜欢大块，而且我无法说谎

本文我专门聚焦于分配大块内存——大到堆把分配委托给操作系统。我忽略低碎片堆、堆争用和堆碎片，以便聚焦于分配大块内存的操作系统问题。这是我多次遇到的真实问题，修复它可以轻松获得性能收益，但我不想在一篇文章里试图涵盖所有内存分配问题。

## 测量分配与释放

测量分配和释放内存的成本似乎很容易。只需在循环中对各种大小的内存块调用 new[]/delete[] 并测量它们花多久。在我的测试中，对 8 MB 到 32 MB 的大小，new[]/delete[] 对的成本平均约 7.5 μs（微秒），其中约 5.0 μs 用于分配，约 2.5 μs 用于释放。对我测试的大分配，分配大小似乎没有显著影响结果。

## 释放即将变慢

![I thought you said 'freezing'](articles/a55/images/a55-002.jpg)分配内存却不用有点人为，所以下一步是在释放前写入整块内存。停一下，想想这应对分配和释放内存的成本有什么影响。我等着。

在此场景中，分配内存的成本略有上升，大概是因为写入内存会从 CPU 缓存中冲掉各种有用数据，使后续分配稍慢。这一效应给分配成本增加约 8.0 μs。

释放内存变得*昂贵得多*。当释放前写入内存时，释放成本约为每 MB 75 μs——从释放未使用内存的约 2.5 μs 大幅跃升。这意味着释放 32 MB 已使用内存大约要 2,400 μs（2.4 ms）！

## 按需内存

这种看似奇特的行为与 Windows 操作系统的懒惰有关。对大分配（我相信 1 MB 或更大），Windows 堆（new/new[]、malloc/HeapAlloc）会使用系统 [VirtualAlloc](http://msdn.microsoft.com/en-us/library/windows/desktop/aa366887(v=vs.85).aspx) 函数（带 MEM_COMMIT | MEM_RESERVE）请求内存。这会保留地址空间并分配提交额度，但实际上并不提交任何页面。VirtualAlloc 返回的指针基本上只是一张期票——操作系统承诺当页面被触及时会有内存，但如文档所说 “Actual physical pages are not allocated unless/until the virtual addresses are actually accessed.” 这往往是好事，因为分配了比需要更多内存的应用最终可能比预期更少浪费，Linux 行为类似。

所以，当内存被分配并在未触碰的情况下释放时，释放操作几乎不用做什么。但如果内存已被触碰，页面已被 fault 进来，释放时实际上必须把它们移除。从进程地址空间移除这些页面就是每 MB 花费 75 μs 的部分。

## 有问题的塔楼

如果从进程地址空间移除页面每 MB 要 75 μs，那么把页面*带进*地址空间大概也要一些时间。这更难测量，因为它按需发生，每当页面首次被访问时。最简单的测量方式是测量写入一块新分配内存要多久，并与写入一块先前已写入的内存要多久比较。

这是一项危险的测量。你最终可能测量到许多不同效应。如果内存块太小，你可能主要测量缓存效应。再大一些，你可能在测量 TLB 效应。如果内存不够，页面可能从工作集被移除，然后需要再 page 回来，其他进程也很容易干扰结果。CPU 频率变化可能扭曲结果。

但我尽了力。我的 CPU L3 缓存是 6 MB，所以我用 8 MB 到 32 MB 的缓冲区测试以避免缓存效应。我有很多内存，并尽可能关闭进程以避免干扰。我多次运行测试。我使用高性能电源配置文件，并运行后台忙线程以保持 CPU 频率一致地高。我还记录了 ETW（xperf）profile 并检查它们以识别误差来源。

结果相当清晰。首次使用时 fault 进页面的成本最低约每 MB 175 μs。在某些情况下成本高得多，原因我不理解，但对 8+ MB 的分配，你应假设内存首次使用时最低成本约每 MB 175 μs。

## 缺页：软 vs 硬

![Memory is minor/soft and fast](articles/a55/images/a55-003.jpg)软/次要缺页（soft/minor page fault）与硬/主要缺页（hard/major page fault）有区别。软缺页是从内存中 fault 进页面。这发生在新分配页面首次被引用时，也发生在从待机列表（standby list）fault 进页面时——也许是从工作集裁剪下来的页面，或系统磁盘缓存中的内存映射文件。软缺页在此上下文中虽贵，但仍相当便宜。

![Hard disks are major/hard and slow](articles/a55/images/a55-004.jpg)硬缺页是需要访问磁盘的缺页，也许是 page 进内存映射文件，或从交换文件取回数据。这些更贵，因为，你知道，磁盘很慢。硬缺页很容易每 MB 超过一秒。但那些是硬缺页，而本文完全关于*软*缺页，它们便宜得多。

> （更多细节见 [http://en.wikipedia.org/wiki/Page_fault](http://en.wikipedia.org/wiki/Page_fault "http://en.wikipedia.org/wiki/Page_fault")）

## 清零这些

但是等等，还有我们尚未计入的另一项分配内存成本。

出于安全原因，新映射的页面必须被清零至关重要，否则信息会在进程间泄露——所有现代操作系统都这样做。清零页面不是*超级*贵，但也不免费。

在 Windows 上，OS 试图保持一个清零页面池可用。这些页面可以快速 fault 进需要它们的进程。但这个池必须通过取空闲页面并清零来补充。这意味着 System 进程有一个低优先级线程，在页面被释放时清零它们。如果它能跟上，那么释放后的所有内存清零都在你的进程外完成，真实成本被彻底隐藏。

> （关于内存页面生命周期的更多信息见 [http://blogs.msdn.com/b/tims/archive/2010/10/29/pdc10-mysteries-of-windows-memory-management-revealed-part-two.aspx](http://blogs.msdn.com/b/tims/archive/2010/10/29/pdc10-mysteries-of-windows-memory-management-revealed-part-two.aspx)）

然而没有什么能躲过 ETW（xperf）跟踪的全知之眼。CPU Usage (Precise) 图显示我的测试进程为红色、系统进程为绿色。在每个测试循环结束、我的测试进程释放内存时，你可以看到系统进程苏醒：

![image](articles/a55/images/a55-005.png)

这意味着测量你“廉价”内存分配真实成本的唯一方式是用 WPT 记录跟踪，并同时查看你的进程（找 KiPageFault）和系统进程（找零页线程在 KeZeroMemory 中花费的时间——Windows 8.1 上是 KeZeroPages）。

如果零页线程跟不上，页面可能在你的进程上下文中按需清零，此时可能出现 KeZeroMemory/KeZeroPages。这在 CPU 更少的机器上更可能发生。

CPU Usage (Sampled) 数据告诉你零页线程在做什么。然后，一旦你知道线程 8 总是零页线程，你可以用 CPU Usage (Precise) 数据精确测量该线程每次找到工作时苏醒多久。结果是：触碰然后释放的内存约每 MB 150 μs。

## 总成本

总之……

![image](articles/a55/images/a55-006.png)对分配和释放大块内存成本的朴素测量会得出每对 alloc/free 约 7.5 μs。然而大分配有三项独立的每 MB 成本。如图所示，它们合计约每 MB 400 μs。所以，每帧分配一个 8 MB 缓冲区（也许用于保存 1080p RGBA 图像）很容易每帧浪费 3.2 ms（3,200 μs）CPU 时间。其中一些会隐藏在系统进程中，在多核开发者机器上不会伤害性能，但在双核客户机器上会损害帧率。

如果你不喜欢在*使用*内存时支付缺页成本，可以用 [VirtualLock](https://msdn.microsoft.com/en-us/library/windows/desktop/aa366895(v=vs.85).aspx) 强制它在分配时发生。不过，如 [Raymond Chen 所讨论](https://blogs.msdn.microsoft.com/oldnewthing/20170512-00/?p=96146)，你应确保这样做确实合适——往往并不合适。[PrefetchVirtualMemory](https://msdn.microsoft.com/en-us/library/hh780543(v=vs.85).aspx) 是内存映射文件的等价物，类似警告适用。

值得一提的是，这些数字大多是*最低*成本。特别是 fault 进页面的时间有时高得多，原因我不理解。

## 实时零页监控

记录 ETW 跟踪是找出你进程中性能相关情况的最准确可靠方式。我记录了大量跟踪，学到很多。最近我养成了在进程中查找 KiPageFault、并在零页线程中查找重度活动的习惯。

但这乏味且耗时。实时监控零页线程的活动可能非常有帮助。该线程中的活动是重度使用新分配内存的代理，使它易于与我正在采取的操作相关联。

结果证明这种监控很容易。

> 我即将提供的信息使用了未文档化的 Windows 细节，可能在未来、现在或过去的 Windows 版本中改变。此信息只应用于诊断目的。它目前对我有效，但如果你发布使用此信息的产品，我会请 Raymond Chen 和我一起组成义警小组，在你的编译器中破坏随机字节。
>
> 注意 Windows 10 确实改变了下面的假设。你被警告了。

我观察到（见上述免责声明）在我的测试中零页线程总是有线程 ID 8。因此我们可以通过以下方式轻松监控零页线程的活动水平：

1.  使用 OpenThread 获取线程 ID 8 的句柄
2.  使用 QueryThreadCycleTime 获取该线程使用的周期
3.  在循环中调用 Sleep(1000) 并打印上一秒消耗的零页周期

就这样。程序必须以管理员运行，而且显然是可怕的 hack，但它帮我识别了过于频繁重新分配内存的代码。如果你的代码运行时零页线程明显更忙，也许值得记录跟踪并查找 KiPageFault。

## 测试设置

所有测试在我的四核八线程 Intel(R) Core(TM) i7-2720QM CPU @ 2.20 GHz（TurboBoost 最高 3.3 GHz）、8 GB RAM、Windows 7 SP1 上完成。在 Windows 8.1 上做了抽查，结果类似。

![image](articles/a55/images/a55-007.png)

粗略设计的测试代码[可在此获得](https://www.cygnus-software.com/ftp_pub/virtualalloccosts.zip)。

## Linux

我在 Linux 上做了一些抽查，但无法干净地测量把页面映射进/出内存的成本。我确实看到内核在首次写入后映射时清零内存——当你运行 *perf top* 时留意 *_clear_page_c_e_* 或类似函数。一点搜索显示开发者[之前就注意到了 clear_page_c_e 的成本](http://www.linuxforums.org/forum/kernel/199904-clear_page_c_e-eating-lots-cpu.html)。Linux 似乎按需清零页面，而不是在专用线程中，这有利有弊。

## 相关文章

[Making VirtualAlloc Arbitrarily Slower](https://randomascii.wordpress.com/2011/08/05/making-virtualalloc-arbitrarily-slower/)

[64-Bit Made Easy](https://randomascii.wordpress.com/2012/02/14/64-bit-made-easy/)

如果你想了解如何用 ETW 做这类 Windows 性能深度调查，请查看 [ETW Central](https://randomascii.wordpress.com/2015/09/24/etw-central/)。

Arseny Kapoulkine 写了一篇很棒的[博客文章](http://zeuxcg.org/2014/12/21/page-fault-queue/)，解释了软缺页的其他问题，例如内核中的明显串行化，这会使它们更昂贵！
