# 火焰图（Flame Graphs）

![](articles/a72/images/a72-001.png)

_CPU 火焰图_

这里是火焰图的官方网站：火焰图是我创造的一种层级数据可视化方式，用来展示被剖析软件的调用栈，从而快速、准确地找出最频繁执行的代码路径。它们可以用我在 [github.com/brendangregg/FlameGraph](https://github.com/brendangregg/FlameGraph) 上的开源程序生成，生成的是可交互的 SVG。现在已有 100 多种其他实现，很多是开源的（见一节），大多数商业剖析器也提供了火焰图。我在 Netflix 性能工程团队的同事 Martin Spier 做了一个更可交互的 d3 版本，也被广泛使用：[d3-flame-graph](https://github.com/spiermar/d3-flame-graph)。

下面这些页面（或文章）介绍不同类型的火焰图：

1.  [CPU](https://www.brendangregg.com/FlameGraphs/cpuflamegraphs.html)
2.  [AI/GPU](https://www.brendangregg.com/blog/2024-10-29/ai-flame-graphs.html)
3.  [内存](https://www.brendangregg.com/FlameGraphs/memoryflamegraphs.html)
4.  [Off-CPU](https://www.brendangregg.com/FlameGraphs/offcpuflamegraphs.html)
5.  [热/冷](https://www.brendangregg.com/FlameGraphs/hotcoldflamegraphs.html)
6.  [差分](https://www.brendangregg.com/blog/2014-11-09/differential-flame-graphs.html)

右边的示例是一张 CPU 火焰图的一部分，展示正在消耗 CPU 周期的 MySQL 代码路径，以及各自消耗多少。

火焰图也可以用于任何层级数据。比如文件系统内容（见[说明](https://www.brendangregg.com/blog/2017-02-05/file-system-flame-graph.html)；[与 treemap、sunburst 的对比](https://www.brendangregg.com/blog/2017-02-06/flamegraphs-vs-treemaps-vs-sunburst.html)）。如果想按自定义时间范围生成火焰图，用来研究变化、扰动和周期性活动，请看 [FlameScope](https://www.brendangregg.com/flamescope.html)。

本页内容：、、、、、。

## 摘要

x 轴展示栈剖面的总体分布，按字母顺序排列（它不是时间的流逝），y 轴展示栈的深度，从底部的 0 开始计数。每个矩形代表一个栈帧。帧越宽，它在栈中出现的次数就越多。顶部边缘展示的是 on-CPU 的内容，它下面是它的祖先。最初的火焰图使用随机颜色，帮助在视觉上区分相邻的帧。变体包括把 y 轴倒置（“冰柱图”）、改变色调来表示代码类型，以及用色谱表达额外的维度。

火焰图既是静态可视化也是动态可视化。作为静态可视化，火焰图可以存成图片、放进印刷品（书籍），仍然能传达“全局图景”，因为只有最频繁的帧才有足够的宽度显示标签。动态可视化则提供交互特性来辅助导航和理解，包括：

-   鼠标悬停会在状态栏显示更多帧的细节。
-   鼠标点击会横向缩放可视化，露出此前被省略的函数名。
-   搜索会匹配并高亮给定词，并显示包含该搜索词的栈的“累计百分比”。

这套可视化在我的 ACMQ 文章 [The Flame Graph](http://queue.acm.org/detail.cfm?id=2927301) 中有完整解释，该文也发表在 [Communications of the ACM, Vol. 59 No. 6](http://cacm.acm.org/magazines/2016/6/202665-the-flame-graph/abstract)。

另请参阅我的 [CPU 火焰图](https://www.brendangregg.com/FlameGraphs/cpuflamegraphs.html)页面，以及下面的。

## 演讲

我在 USENIX ATC 2017 做了一场讲解火焰图的更新版演讲，题为 [Visualizing Performance with Flame Graphs](https://www.usenix.org/conference/atc17/program/presentation/gregg-flame)，有 [youtube](https://www.youtube.com/watch?v=D53T1Ejig1Q) 和 [slideshare](https://www.slideshare.net/brendangregg/usenix-atc-2017-visualizing-performance-with-flame-graphs)（[PDF](https://www.brendangregg.com/Slides/USENIX_ATC2017_flamegraphs.pdf)）

![](articles/a72/images/a72-002.png)

我关于火焰图的第一次演讲是在 [USENIX LISA 2013](https://www.usenix.org/conference/lisa13/technical-sessions/plenary/gregg)，最后变成了一场全体会议演讲（[youtube](http://www.youtube.com/watch?v=nZfNehCzGdw)、[slideshare](http://www.slideshare.net/brendangregg/blazing-performance-with-flame-graphs)、[PDF](https://www.brendangregg.com/Slides/LISA13_Flame_Graphs.pdf)）：

## 操作系统

有些操作系统的剖析器现在内置了火焰图支持：

-   Linux：perf（perf script report flamegraph）
-   Windows：WPA、PerfView

火焰图也可以从任何包含调用栈的剖面数据生成，包括来自以下剖析工具的数据：

-   Linux：perf、eBPF、SystemTap 和 ktap
-   FreeBSD：DTrace
-   Mac OS X：Instruments
-   Windows：Xperf.exe

一旦你拥有一个能生成有意义的栈的剖析器，把它们转成火焰图通常就是简单的步骤。

现在也有众多剖析产品和公司在支持火焰图。见下面的更新一节。

## 变体

**冰柱图（Icicle charts）** 是倒过来的火焰图。有些人更喜欢那种样子。我的 flamegraph.pl 用 --inverted 就能生成。我更偏好标准的“火焰”布局，y 轴从底部的 0 向上计栈深度。我也习惯自上而下扫视图找平台。但对很深的栈来说，火焰图布局（在从顶部开始的 GUI 里）常常意味着初始视图可能大部分是空的（只有几个很细的中断栈），逼得开发者向下滚动才能看到剖面的主体。对于本来就喜欢从根到叶阅读的开发者，冰柱布局意味着起点总在屏幕上、不用滚动。因此很多火焰图实现默认改用冰柱布局；另一些用火焰图布局但从底部开始显示，让根帧出现在屏幕上。我对此没有强烈意见，选你喜欢的就好！最好提供一个开关，让最终用户选自己偏好的布局。

**火焰图（charts）** 最早由 Google Chrome 的 WebKit Web Inspector 加入（[bug](https://bugs.webkit.org/show_bug.cgi?id=111162)）。它受火焰图启发，但火焰图把时间的流逝放在 x 轴上，而不是字母顺序。这意味着可以研究基于时间的模式。火焰图把 x 轴样本按字母重排，这最大化了帧的合并，也更好地展示剖面的全局图景。多线程应用无法用单张火焰图合理展示，用火焰图则可以（火焰图不需要处理这个问题，因为它最初用于单线程的 JavaScript 分析）。两种可视化都很有用，工具最好能同时提供（例如 TraceCompass 就做到了）。有些分析工具实现了火焰图却误称其为 flame graphs。

**旭日布局（Sunburst layout）** 用极坐标作为 x 轴，可以把火焰图变成层级饼图。Google Web Inspector 团队[做了原型](https://bugs.chromium.org/p/chromium/issues/detail?id=452624)。我也在[对比文章](https://www.brendangregg.com/blog/2017-02-06/flamegraphs-vs-treemaps-vs-sunburst.html)里讨论过它们与火焰图的差异。

## 起源

我是在处理一个 MySQL 性能问题时发明火焰图的，当时需要快速而深入地理解 CPU 使用情况。常规的剖析器/跟踪器产生了大段大段的文字，于是我在探索可视化。我最初跟踪 CPU 函数调用，并用 Neelakanth Nadgir 的时间序调用栈可视化来展示，它本身受 Roch Bourbonnais 的 CallStackAnalyzer 和 Jan Boerhout 的 vftrace 启发。这些看起来和火焰图相似，但 x 轴是时间的流逝。但有两个问题：函数跟踪的开销太高，会扰动目标；而当时间跨度达到数秒时，最终的可视化太密、读不动。我改用定时采样（profiling）解决开销问题，但这样一来函数流程不再可知（采样有间隙），于是我去掉了 x 轴上的时间，把样本重新排序以最大化帧合并。这奏效了，最终的可视化可读性好得多。Neelakanth 和 Roch 的可视化用完全随机的颜色来区分帧。我觉得缩小色板会更好看，最初只选了暖色，因为它解释了为什么 CPU 是“热的”（忙）。由于它像火焰，很快就被叫做火焰图。

我在 ACMQ/CACM 文章（上面有链接）里更详细地描述了引出火焰图的那个原始性能问题。火焰图可视化其实是一张邻接图，采用倒置的冰柱布局，我用它来可视化被剖析的调用栈。

## 更新

火焰图于 2011 年 12 月发布。不久之后（2012 年更新）：

-   Alan Coopersmith 生成了 [X 服务器](http://blogs.oracle.com/alanc/entry/flame_on_graphing_hot_paths) 的火焰图。
-   Dave Pacheco 用它来展示 [node.js](http://dtrace.org/blogs/dap/2012/01/05/where-does-your-node-program-spend-its-time/) 函数。
-   Max Bruning 也演示了他如何用它解决 [IP 扩展问题](http://smartos.org/2012/02/28/using-flamegraph-to-solve-ip-scaling-issue-dce/)。
-   Dave Pacheco 还创建了 [stackvis](https://www.npmjs.com/package/stackvis)，一个 Node.js 实现，可在 npm 上获取。
-   Zoltan Farkas 受火焰图启发创建了 [Spf4j（Simple performance framework for java）](http://zolyfarkas.github.io/spf4j/#)，其中在 GUI 里包含了火焰图。

更多火焰图新闻（2013 年 4 月更新）：

-   我写了 [Linux 内核火焰图](https://www.brendangregg.com/FlameGraphs/cpuflamegraphs.html#perf) 的文档，剖面数据用 perf 或 SystemTap 生成。
-   Mark Probst 开发了 Mac OS X 上的 [Flame Graphs for Instruments](http://schani.wordpress.com/2012/11/16/flame-graphs-for-instruments/)。
-   Sam Saffron 开发了 [Ruby MiniProfiler 里的火焰图](http://samsaffron.com/archive/2013/03/19/flame-graphs-in-ruby-miniprofiler)，并展示了深得惊人的栈的例子。
-   Bruce Dawson 有一篇很棒的博文讲在 Microsoft Windows 上用火焰图[汇总 Xperf CPU 使用率](http://randomascii.wordpress.com/2013/03/26/summarizing-xperf-cpu-usage-with-flame-graphs/)，包含 Visual Studio 和 Outlook 的示例，以及处理 Xperf 输出的栈折叠脚本。
-   Google Chrome 的性能分析工具 WebKit Web Inspector 推出了受火焰图启发的“[Flame Charts](https://bugs.webkit.org/show_bug.cgi?id=111162)”。这是相似的可视化，但 x 轴是时间而不是字母顺序。看看[截图](https://bug-113052-attachments.webkit.org/attachment.cgi?id=194532)，里面有个鼠标悬停弹窗可链接到源码。（更新：有一个 bug 请求在 Chrome 里除火焰图之外也加入 flame graphs：[Chromium 452624](https://code.google.com/p/chromium/issues/detail?id=452624)。）
-   Tim Bunce 一直在改进火焰图、增加特性，并把它加进了 Perl 最好的剖析器 Devel::NYTProf，用于剖析 Perl。见他的文章 [NYTProf v5 – Flaming Precision](http://blog.timbunce.org/2013/04/08/nytprof-v5-flaming-precision/)。

更多火焰图新闻（2013 年 8 月更新）：

-   我写了一份文档，总结生成[内存泄漏（与增长）火焰图](https://www.brendangregg.com/FlameGraphs/memoryflamegraphs.html)的四种技术，这种图用字节数可视化栈，而不是传统的 CPU 采样火焰图。我还把它们涂成绿色，表示是另一种类型。
-   John Graham-Cumming 展示了 CloudFlare 如何用 SystemTap 生成的火焰图来优化他们的 [Lua WAF](http://blog.cloudflare.com/cloudflares-new-waf-compiling-to-lua)。
-   Yichun Zhang 展示了 [Off-CPU 时间火焰图](http://t.co/tusuJkqKXF)（PDF）如何解决阻塞时间的问题。为什么这很重要，见 [Off-CPU 分析](https://www.brendangregg.com/offcpuanalysis.html)。
-   Igor Soarez 写了 [How To Make Flame Graphs](http://blog.crowdprocess.com/post/58797416513/how-to-make-flame-graphs) 用于 node.js 分析，展示了所有步骤。
-   [Paul Irish](https://plus.google.com/+PaulIrish/posts/3nqbozQF3VN) 和 [Umar Hansa](https://plus.google.com/111696301786817020074/posts/7PjohGxGECZ) 发布了一个很棒的演示，用 FlameCharts 研究 V8 里的时间，包括放大、点击函数跳到代码；Addy Osmani 还发布了一个更长的[视频教程](http://addyosmani.com/blog/devtools-flame-charts/)。虽然这些不是火焰图，但展示了相关可视化的发展：保留序列与顺序的时间序列版本。

更多火焰图新闻（2014 年 6 月更新）：

-   我在 USENIX/LISA13 做了一场演讲，题为 [Blazing Performance with Flame Graphs](https://www.usenix.org/conference/lisa13/technical-sessions/plenary/gregg)，非常详细地讲了火焰图。见[幻灯片](http://www.slideshare.net/brendangregg/blazing-performance-with-flame-graphs)和[视频](http://www.youtube.com/watch?v=nZfNehCzGdw)。最后一刻因为另一位讲者生病取消，这场演讲变成了全体会议演讲。
-   Joab Jackson 为 [PCWorld](http://www.pcworld.com/article/2062160/usenix-flame-graph-shows-system-performance-in-a-new-light.html)、[InfoWorld](http://www.infoworld.com/d/business-intelligence/flame-graph-shows-system-performance-in-new-light-230520?page=0,1) 和 [CIO](http://www.cio.com/article/742883/USENIX_Flame_Graph_Shows_System_Performance_in_a_New_Light?page=2&taxonomyId=600010) 写了一篇关于火焰图的文章。
-   我写了 [Off-CPU 火焰图](https://www.brendangregg.com/FlameGraphs/offcpuflamegraphs.html) 和 [热/冷火焰图](https://www.brendangregg.com/FlameGraphs/hotcoldflamegraphs.html) 的文档，基于我此前为 USENIX 演讲记录的内容。
-   我写了一篇博文，展示如何用 Google lightweight-java-profiler 生成 [Java 火焰图](http://www.brendangregg.com/blog/2014-06-12/java-flame-graphs.html)。这只是 Java 代码的时间，不含其他 CPU 消耗者。想要另一种更完整的剖面，看我后来用 Java（-XX:+PreserveFramePointer）做的工作。
-   [Vladimir Kirillov](https://twitter.com/darkproger) 开发了 [eflame](https://github.com/proger/eflame)（github），一个 Erlang 的火焰图剖析器。阻塞调用是蓝色的，见截图。
-   [Trevor Norris](https://twitter.com/trevnorris) 发布了创建 [Linux Node.js](https://gist.github.com/trevnorris/9616784) CPU 火焰图的说明，用 [perf_events](https://www.brendangregg.com/perf.html) 和 --perf-basic-prof。见[示例](https://twitter.com/trevnorris/status/445720118207606784)。
-   [Luca Canali](https://twitter.com/LucaCanaliDB) 提供了许多 [Oracle 数据库火焰图](http://externaltable.blogspot.com/2014/05/flame-graphs-for-oracle.html) 的例子，并解释了它们的含义。
-   Julien Charbon 在 FreeBSD 上发布了一些 CPU 火焰图，用来分析[短连接下的 TCP 栈锁争用](https://lists.freebsd.org/pipermail/freebsd-net/2014-May/038810.html)。
-   Gabriel 发布了 [Profiling and optimising with Flamegraph](http://www.gabriel.urdhr.fr/2014/05/23/flamegraph/)，用一些很好的例子讲解了所有步骤。

更多火焰图新闻（2014 年 12 月更新）：

-   Facebook 的 Strobelight 用倒置火焰图做性能分析。见 Yannick Brosseau 演讲 [Using tracing at Facebook scale](http://tracingsummit.org/w/images/6/6f/TracingSummit2014-Tracing-at-Facebook-Scale.pdf)（PDF）里的幻灯片。
-   [剖析 Meteor 应用：Telescope](https://meteorhacks.com/profiling-a-meteor-app-telescope.html) 这篇文章里包含火焰图。
-   Adrien Mahieux 给原始 [FlameGraph](https://github.com/brendangregg/FlameGraph) 软件加上了 [Click to Zoom](https://github.com/brendangregg/FlameGraph/pull/35) 特性。这真的很棒！
-   我写了一篇关于 [差分火焰图](https://www.brendangregg.com/blog/2014-11-09/differential-flame-graphs.html) 的博文，展示我为性能回归测试给火焰图新增的特性。
-   我给差分火焰图想出了一个不寻常但有用的用法：[CPI 火焰图](https://www.brendangregg.com/blog/2014-10-31/cpi-flame-graphs.html)，用来突出内存停顿周期。
-   我在 2014 FreeBSD Developer and Vendor Summit 上做了关于 [FreeBSD 上的火焰图](http://www.brendangregg.com/blog/2015-03-10/freebsd-flame-graphs.html) 的演讲。
-   我写了一篇关于 [Linux 上的 Node.js 火焰图](http://www.brendangregg.com/blog/2014-09-17/node-flame-graphs-on-linux.html) 的博文，使用 Linux perf_events 和 v8 的 --perf-basic-prof 选项。
-   Yunong Xiao 在 [Node.js in Flames](http://techblog.netflix.com/2014/11/nodejs-in-flames.html) 一文中展示了火焰图如何帮 Netflix 解决一个重要的生产性能问题。
-   Oozou 为 ruby-prof 开发并发布了 [RubyProf::FlameGraphPrinter](https://github.com/oozou/ruby-prof-flamegraph)，用来生成折叠栈以供生成火焰图。
-   Thorsten Lorenz 开发了一个[网页版火焰图界面](https://github.com/thlorenz/flamegraph)，能加载新的剖面并执行正则搜索。见他的[示例](http://thlorenz.com/flamegraph/web/)。

更多火焰图新闻（2015 年 6 月更新）：

-   Shawn Sterling 发文介绍他在 Linuxfest Northwest 2014 的精彩演讲 [Getting Started With Flamegraph](http://systemtemplar.org/blog/2015/04/07/getting-started-with-flamegraph/)，含幻灯片与视频（把音量调大）。
-   Scott Lystig Fritchie 在 Erlang Factory San Francisco 2015 做了一场关于[剖析 Erlang 代码](http://www.snookles.com/erlang/ef2015/)的精彩演讲，其中包含火焰图。
-   我给 [Google Chrome（Issue 452624）](https://code.google.com/p/chromium/issues/detail?id=452624) 和 [Firefox（bug 1123495）](https://bugzilla.mozilla.org/show_bug.cgi?id=1123495) 提交了火焰图/flame chart 切换的工单。很希望两者都实现。Chromium 工单引发了有趣的讨论和原型。
-   在我的 SCALE13x 演讲（2015）里，我预告了用 Linux perf_events（“perf”）做的 [混合模式 Java 火焰图](http://www.slideshare.net/brendangregg/scale2015-linux-perfprofiling/57)。它用了一个 JVM 帧指针补丁，后来成为 JDK9（[JDK-8068945](https://bugs.openjdk.java.net/browse/JDK-8068945)）和 JDK8u60（[JDK-8072465](https://bugs.openjdk.java.net/browse/JDK-8072465)）里的 -XX:+PreserveFramePointer 选项。我们第一次能在同一个可视化里看到所有 CPU 消耗者！详见第 40 到 57 页幻灯片，以及我关于它的博文（等我写出来！）。
-   Francesco Mazzoli 发文介绍[用 ghc-prof-flamegraph 为 GHC 时间剖面画火焰图](https://www.fpcomplete.com/blog/2015/04/ghc-prof-flamegraph)，包含从现有 GHC（Haskell）剖析器输出制作火焰图的教程。
-   Robin Moffatt 发文介绍[用火焰图分析 ODI 性能](http://www.rittmanmead.com/2015/04/analysing-odi-performance-with-flame-graphs/)，用于理解 Oracle Data Integrator 里的负载计划。
-   火焰图在 d3NYC (Drupal) 2015 上被[演示](https://twitter.com/bleen18/status/589886547262058499)了，但我还没在网上找到幻灯片。
-   Cor-Paul Bezemer 一直在用他的 [Flamegraphdiff](http://corpaul.github.io/flamegraphdiff/) 软件研究火焰图差分，它同时显示三张火焰图来表示从 A 到 B 的差异。这也是 SANER2015 [论文](http://ieeexplore.ieee.org/xpl/login.jsp?tp=&arnumber=7081872&url=http%3A%2F%2Fieeexplore.ieee.org%2Fiel7%2F7066219%2F7081802%2F07081872.pdf%3Farnumber%3D7081872)（$）和[演讲](http://www.slideshare.net/corpaulbezemer/saner-2015-era-track)的主题。
-   M. Isuru Tharanga Chrishantha Perera 为 [Java Flight Recorder](https://github.com/chrishantha/jfr-flame-graph) 剖面写了一个转换器，用来生成火焰图。
-   Jan Stępień 开发了 [Clojure 的可插拔火焰图](https://github.com/jstepien/flames/)（[示例](https://stepien.cc/~jan/flames-01.svg)）。
-   Evan Hempel 为 Python 创建了 [python-flamegraph](https://github.com/evanhempel/python-flamegraph) 剖析器，它生成适合制作火焰图的折叠栈输出。用法见 github 上的 README。
-   Franck Pachot 发布了另一个用 CPU 火焰图定位 [Oracle 数据库缺陷](http://www.dbi-services.com/index.php/blog/entry/flame-graph-for-quick-identification-of-oracle-bug) 的例子。
-   Strongloop 在他们的 Arc Profiler 里加入了一个好看的 [Node.js 火焰图模块](https://strongloop.com/strongblog/transaction-tracing-node-js-root-cause)。
-   [@yoheia](https://twitter.com/yoheia) 发布了一篇详细的火焰图文章，展示 [Linux 内核剖析（日文）](http://d.hatena.ne.jp/yohei-a/20150706/1436208007)。
-   Zoltan Majo 为 Java 9 修了 [JDK-8068945](https://bugs.openjdk.java.net/browse/JDK-8068945)、为 Java 8 update 60 build 19（或更晚，早期访问版在[这里](https://jdk8.java.net/download.html)下载）修了 [JDK-8072465](https://bugs.openjdk.java.net/browse/JDK-8072465)。这加入了 -XX:+PreserveFramePointer，让 Linux perf_events 能采样完整栈来制作火焰图。这始于我开发并提交的一个原型补丁（[A hotspot patch for stack profiling](http://mail.openjdk.java.net/pipermail/hotspot-compiler-dev/2014-December/016477.html)）。很高兴看到这个功能进入 JVM！
-   Min Zhou 开发了 [PerfJ](https://github.com/coderplay/perfj)，用帧指针补丁（见上一条）自动收集 Java 火焰图。

更多火焰图新闻（2015 年 12 月更新）：

-   我和 Martin Spier 为 Netflix 技术博客撰写了 [Java in Flames](http://techblog.netflix.com/2015/07/java-in-flames.html)（[PDF](https://www.brendangregg.com/Articles/Netflix_Java_in_Flames.pdf)），展示用新的 -XX:+PreserveFramePointer JVM 选项做 Java 混合模式火焰图。
-   Jonathan Perkin 用内存火焰图来[减少 pkgin 的 RAM 占用](http://www.perkin.org.uk/posts/reducing-ram-usage-in-pkgin.html)。
-   Isuru Perera 发布了 [Java CPU 火焰图](http://isuru-perera.blogspot.com/2015/07/java-cpu-flame-graphs.html)，附有使用 Min 的 PerfJ 的示例。
-   Uber 的 Ben Sandler 发布了 [go-torch](https://github.com/uber/go-torch)，一个 golang 程序的火焰图剖析器。
-   Andi Kleen 演示了[用 Processor Trace 生成火焰图](http://halobates.de/blog/p/329)，这是现代 Intel CPU 上一项用于极高频采样的特性。
-   我写了关于新的[火焰图搜索](http://www.brendangregg.com/blog/2015-08-11/flame-graph-search.html)特性的文章。匹配百分比很方便，这样我不必把鼠标移到很多很小的帧上再手工相加。
-   Eben Freeman 发布了[在生产环境剖析 Python](https://nylas.com/blog/performance/)，包含一个 Python 剖析器和基础的 d3 火焰图。
-   Will Sewell 在他的[优化 Haskell 的最佳技巧与工具](https://blog.pusher.com/top-tips-and-tools-for-optimising-haskell/)一文里提到了火焰图，并链接到 Francesco Mazzoli 关于 [GHC 火焰图](https://www.fpcomplete.com/blog/2015/04/ghc-prof-flamegraph#flame-graphs-for-ghc-time-profiles)的工作。
-   Bo Lopker 创建了 [djdt-flamegraph](https://github.com/23andMe/djdt-flamegraph)（github），用于在 Django Python Web 框架里获取当前请求的火焰图。
-   NodeSource 在他们的 [NSolid](https://nodesource.com/products/nsolid) Node.js 分析产品里提供了火焰图。图形看起来很漂亮，他们也有 treemap 和 sunburst（我认为这两者通常都不如火焰图有效，但有得选我也不介意）。
-   Alex Ciminian 一直在为 d3 开发 [d3-flame-graphs](https://github.com/cimi/d3-flame-graphs) 库（github），用 CoffeeScript 实现。看看 demo，目前看起来很好。
-   Martin Spier（Netflix 的同事）一直在开发 [d3-flame-graph](https://github.com/spiermar/d3-flame-graph)，一个用 JavaScript 实现的 d3 库。它会被集成进我们的开源 [Vector](http://techblog.netflix.com/2015/04/introducing-vector-netflixs-on-host.html) 实例分析工具。它有缩放过渡动画！
-   我在 JavaOne 2015 做了一场 [Java 混合模式火焰图](http://www.brendangregg.com/blog/2015-11-06/java-mixed-mode-flame-graphs.html) 演讲，包含所有最新进展。
-   David Calavera 写了 [Go 的 Docker 火焰图](https://medium.com/@calavera/docker-flame-graphs-f9523e98d57d#.m2xz1vl18)。
-   Carol Nichols 写了详细的[在 OSX 上用 Instruments 和 FlameGraph 剖析 Rust：CPU/时间](http://carol-nichols.com/2015/12/09/rust-profiling-on-osx-cpu-time/)说明。

更多火焰图新闻（2016 年 6 月更新）：

-   Apekshit Sharma 发布了一篇关于[节省 CPU！在 HBase 中用原生 Hadoop 库做 CRC 计算](https://blogs.apache.org/hbase/entry/saving_cpu_using_native_hadoop)的文章。
-   Mike Huang 在 Netflix 技术博客上发帖，展示他如何[用火焰图每天节省 1300 万计算分钟](http://techblog.netflix.com/2016/04/saving-13-million-computational-minutes.html)。
-   Srdjan Marinovic 和 Ryan Day 创建了 [goprofui](https://github.com/wirelessregistry/goprofui)，包含一个 golang 的 cpu.go 剖析器和火焰图。
-   我为 ACMQ 写了一篇 [The Flame Graph](http://queue.acm.org/detail.cfm?id=2927301)，定义了火焰图、讲述其起源、解释如何解读，并讨论了未来可能的发展。
-   David Mark Clements 开发了 [0x](https://github.com/davidmarkclements/0x)，一个面向 Linux 和 OS X 上 Node.js 进程的新型交互式火焰图剖析器。见 [demo](http://davidmarkclements.github.io/0x-demo/)。
-   [Qt Creator 4.0.0](https://blog.qt.io/blog/2016/05/11/qt-creator-4-0-0-released/?utm_content=32276554&utm_medium=social&utm_source=twitter) 现在包含[火焰图](https://doc.qt.io/qtcreator/creator-qml-performance-monitor.html#visualizing-statistics-as-flame-graphs)，以及时间线和统计视图。就该这么做：同一份数据的不同视图，可以互相切换。
-   Antonio Pérez 开发了 [4gl-flamegraph](https://github.com/skarcha/4gl-flamegraph)，处理 4Js（Four Js）Genero 的剖析器输出。
-   Ty Overby 发布了 [Rust 的火焰图剖析工具](https://github.com/TyOverby/flame)。
-   [vprof Python 包](https://github.com/nvdv/vprof)提供交互式剖析可视化，其中包括火焰图。
-   Alastair Butler 和 Kei Yoshimoto 发表了论文 [Large scale semantic representation with flame graphs](http://www.anlp.jp/proceedings/annual_meeting/2015/pdf_dir/C1-5.pdf)（PDF），用火焰图可视化被解析成层级的语义标注语料。
-   Jonathan Newbrough 开发了 [Gumshoe Load Investigator](https://github.com/dcm-oss/gumshoe) 用于 Java 分析（最初供 Dell Cloud Manager 内部使用），很好地利用了火焰图。
-   Mahesh Dathrika 发布了 [Igniting Node.js Flame](http://www.ebaytechblog.com/2016/06/15/igniting-node-js-flames/)，展示他们如何在 eBPF 上用 v8-profiler 生成 Node.js 火焰图。
-   Maciek Lesiczka 正在构建一个包含火焰图的 ASP.NET 剖析器，并在 [netric.io - lightweight ASP.NET profiler](http://macieklesiczka.github.io/2016/06/29/netric_io/) 里介绍了它。
-   Nitsan Wakart 在 Devoxx UK 的演讲 [Extreme Profiling: Digging Into Hotspots by Nitsan Wakart](https://www.youtube.com/watch?v=7PkkxDaFDj8)（youtube）里讲了 Java 火焰图和各种 Java 剖析难题。
-   Maciek Lesiczka 一直在开发 [netric.io - lightweight ASP.NET profiler](http://macieklesiczka.github.io/2016/06/29/netric_io/)，一个包含火焰图的 ASP.NET 剖析器。
-   我的文章 [The Flame Graph](http://cacm.acm.org/magazines/2016/6/202665-the-flame-graph/abstract) 发表在 CACM 上。

更多火焰图新闻（2016 年 12 月更新）：

-   Twitch 的 Rhys Hiltner 发文讲 [Go 迈向低延迟 GC](https://blog.twitch.tv/gos-march-to-low-latency-gc-a6fa96f06eb7#.yit1viugb)，其中包含对 GC 时间的火焰图分析。
-   ebay 技术博客的 Dmytro Semenov 发布了 [Mastering the Fire](http://www.ebaytechblog.com/2016/07/14/mastering-the-fire/)，讲他们如何一键在生产服务器上随时生成火焰图。
-   Olivier Cano 发文讲[测量 Snap 性能](https://medium.com/intel-sdi/measuring-snap-performance-7cde2b315a62#.m8t6nxb8i)，包含 golang 的火焰图。
-   Kay Ousterhout 写了[用 Java Flight Recorder 为 Apache Spark 生成火焰图](https://gist.github.com/kayousterhout/7008a8ebf2babeedc7ce6f8723fd1bf4)。
-   Adam Perry 发布了 [Rust Performance: A story featuring perf and flamegraph on Linux](http://blog.adamperry.me/rust/2016/07/24/profiling-rust-perf-flamegraph/)，其中也有很好的 perf 使用示例。
-   Bruce Dawson 发布了 [ETW 火焰图变得简单](https://randomascii.wordpress.com/2016/09/05/etw-flame-graphs-made-easy/)，以及 Windows Performance Analyzer（[WPA](https://msdn.microsoft.com/en-us/windows/hardware/commercialize/test/wpt/graphs#flame_graphs)）里的新支持。
-   PayPal 工程的 Aviem Zur 写了 [Spark in Flames - 用火焰图剖析 Spark 应用](https://www.paypal-engineering.com/2016/09/08/spark-in-flames-profiling-spark-applications-using-flame-graphs/)。
-   应该是 Cédric Champeau 为 [Gradle 的性能测试](https://twitter.com/gradle/status/773836017677795328) 加上了自动生成火焰图。这很合理，给软件版本和构建自动生成也同理（只要有负载生成器）。
-   indeed 工程的 Bill Smith 发布了 [A Funny Thing Happened on the Way to Java 8](http://engineering.indeedblog.com/blog/2016/09/job-search-web-app-java-8-migration/)，用火焰图调查代码缓存问题（我也用这个办法发现过一个代码缓存问题！）。
-   Bert Hubert 在详细分析 [Optimizing optimizing: some insights that led to a 400% speedup of PowerDNS](https://hackernoon.com/optimizing-optimizing-some-insights-that-led-to-a-400-speedup-of-powerdns-5e1a44b58f1c#.wnny5y5fc) 里用到了火焰图。
-   Luca Canali 又发布了更多火焰图，这次是 [用火焰图研究 Apache Spark 2.0 的性能改进](http://db-blog.web.cern.ch/blog/luca-canali/2016-09-spark-20-performance-improvements-investigated-flame-graphs)，甚至还包含一些 perf stat 分析。
-   Mahmoud Hatem 发文讲 [perf_events：用 Oracle 等待事件扩展到 Off/On/Mixed CPU 火焰图](https://mahmoudhatem.wordpress.com/2016/09/23/perf_events-offonmixed-cpu-flamegraph-extended-with-oracle-wait-events/)，展示了 Oracle 负载的 on-CPU 和 off-CPU 火焰图。
-   Evan Klitzke 发布了 [pyflame：Uber 工程面向 Python 的 ptrace 剖析器](https://eng.uber.com/pyflame/)，源码也在 [github](https://github.com/uber/pyflame) 上。Python 只解释执行，剖析很棘手，因此仅基于帧指针的栈遍历只能识别解释器帧。
-   我发布了[Linux 4.9 高效的基于 BPF 的剖析器](https://www.brendangregg.com/blog/2016-10-21/linux-efficient-profiler.html)，这是一个重要特性，会让火焰图剖析高效得多。
-   Jerome Terry 发布了[生成 Java 混合模式火焰图](http://blog.jerometerry.com/2016/12/generating-java-mixed-mode-flame-graphs.html)的说明，汇总了所有最新步骤。
-   Joel Fernandes 发布了 [ARMv8：火焰图与 NMI 支持](http://www.linuxinternals.org/blog/2016/12/31/nmi-perf-armv8/)。

更多火焰图新闻（2017 年 6 月更新）：

-   LinkedIn 在火焰图上做了很棒的工作：[ODP：按需服务剖析的基础设施](https://engineering.linkedin.com/blog/2017/01/odp--an-infrastructure-for-on-demand-service-profiling)，包括搜索和对比（差分）能力。
-   Alice Goldfuss 发文讲[用容器化的 Java 制作火焰图](http://blog.alicegoldfuss.com/making-flamegraphs-with-containerized-java/)，摸索出如何在容器环境里让 perf 工作。
-   Nitsan Wakart 写了一篇很好的文章 [Java 火焰图入门：Fire For Everyone!](http://psy-lob-saw.blogspot.co.za/2017/02/flamegraphs-intro-fire-for-everyone.html)，深入讲解了各种 Java 剖析器。
-   Benoit Bernard 发布了[用 Uber 的 Pyflame 和日志解决扩展性问题](https://benbernardblog.com/using-ubers-pyflame-and-logs-to-tackle-scaling-issues/)，展示了所有步骤。
-   我发布了[我的磁盘空间去哪了？文件系统的火焰图](https://www.brendangregg.com/blog/2017-02-05/file-system-flame-graph.html)，并附带后续文章 [火焰图 vs 树图 vs 旭日图](https://www.brendangregg.com/blog/2017-02-06/flamegraphs-vs-treemaps-vs-sunburst.html)。
-   Sasha Goldshtein 发布了[在 Linux 上剖析 .NET Core 应用](http://blogs.microsoft.co.il/sasha/2017/02/27/profiling-a-net-core-application-on-linux/)，其中他解决了问题，并讨论了在 Linux 上剖析 Windows .NET 的下一个挑战。
-   Steve Robinson 发布了 [Making sense out of flamegraphs (Ruby on Rails)](https://hackernoon.com/making-sense-out-of-flamegraphs-f25e1a0eb760#.6v25aac4s)，附栈采样剖析器的简介。
-   Ross Schlaikjer 发布了[用火焰图剖析 Android 应用](https://blog.rhye.org/post/android-profiling-flamegraphs/)，并有一个在线的 [Android Trace 文件转火焰图工具](https://aflame.rhye.org/)。
-   Claes Redestad 发布了 [Bytestacks](http://cr.openjdk.java.net/~redestad/bytestacks/bytecode-startup-analysis.html)，可视化 -XX:+TraceBytecodes 的输出。
-   Lari Hotari 创建了 [jfr-report-tool](https://github.com/lhotari/jfr-report-tool)，把 Java Flight Recorder（JFR）的转储转成 CPU 火焰图或分配火焰图。
-   Nan Xiao 发布了[在 Linux 上用 perf 和 FlameGraph 剖析程序](http://nanxiao.me/en/use-perf-and-flamegraph-to-profile-program-on-linux/)，包含一个可分析的 C++ 示例程序。
-   Heap 的 Michael Malis 发布了[基础性能分析如何为我们省下数百万](http://heap.engineering/basic-performance-analysis-saved-us-millions/)，其中有对 Postgres 的火焰图分析。
-   我发布了 [Java 包火焰图](http://www.brendangregg.com/blog/2017-06-30/package-flame-graph.html)，展示这种查看 Java CPU 使用情况的新方式。

更多火焰图新闻（2017 年 12 月更新）：

-   我 USENIX ATC 2017 的演讲发布了：[Visualizing Performance with Flame Graphs（youtube）](https://www.youtube.com/watch?v=D53T1Ejig1Q)（[幻灯片](https://www.slideshare.net/brendangregg/usenix-atc-2017-visualizing-performance-with-flame-graphs)）：这是我的更新版火焰图演讲。
-   我发布了 [给火焰图着色：代码色相](http://www.brendangregg.com/blog/2017-07-30/coloring-flamegraphs-code-type.html)，解释我如何改进它们。
-   Oracle 把火焰图加进了 [Oracle Developer Studio Performance Analyzer](http://www.oracle.com/technetwork/server-storage/solarisstudio/documentation/o11-151-perf-analyzer-brief-1405338.pdf)（PDF）。
-   Mark Price 写了[用火焰图分析并确定压力下的 Cassandra 性能](https://medium.com/linode-cube/using-flame-graphs-to-analyze-determine-cassandra-performance-under-stress-part-2-of-3-b2f9eebd9c5)（三部分之二），其中用 jstack 的 Java 线程池名来分组塔。
-   LinkedIn 增强了火焰图来做 [CPU 剖析的常见问题检测](https://engineering.linkedin.com/blog/2017/09/common-issue-detection-for-cpu-profiling?utm_content=buffer21674&utm_medium=social&utm_source=twitter.com&utm_campaign=buffer)，并把它应用于若干常见 JVM 问题。这是个好主意。
-   Alexey Ivanov 写了[为高吞吐低延迟优化 Web 服务器](https://blogs.dropbox.com/tech/2017/09/optimizing-web-servers-for-high-throughput-and-low-latency/)，是一次很棒的对许多 Linux 性能工具（包括火焰图和 bcc/BPF）的巡览。去看看。
-   Nitsan Wakart 在 JavaZone 2017 做了一场精彩的演讲 [Exploring Java Perf Flamegraphs](https://2017.javazone.no/program/56179b136b91458a843383e13fd2efa1)。
-   Mark Price 用 USDT object-alloc 探针，给 grav 工具包加上了 [Java 堆分配火焰图](https://epickrram.blogspot.co.uk/2017/09/heap-allocation-flamegraphs.html)。
-   我在 Kernel Recipes 2017 的演讲里包含了火焰图：[Using Linux perf at Netflix（youtube）](https://www.youtube.com/watch?v=UVM3WX8Lq2k)（[幻灯片](https://www.slideshare.net/brendangregg/kernel-recipes-2017-using-linux-perf-at-netflix)）。
-   Miel Donkers 发布了 [The JVM on Fire – 用火焰图分析性能](https://blog.codecentric.de/en/2017/09/jvm-fire-using-flame-graphs-analyse-performance/)，并把火焰图与 JProfiler 的树视图做了对比。
-   Nudge APM 似乎把火焰图放进了他们分析器的[剖析](https://www.nudge-apm.com/features/#profiling)部分（面向 Java、PHP、.NET）。
-   Adam Sitnik 为 [Windows PerfView](https://github.com/Microsoft/perfview/pull/440) 开发了火焰图，并已被[合并](https://twitter.com/SitnikAdam/status/950729146627391489)（太好了）。
-   Martin Spier 把火焰图加进了 [pprof 的 Web UI](https://github.com/google/pprof/issues/166)。
-   Konrad Malawski 发布了[从 JMH 基准测试自动生成火焰图（用 SBT JMH Extras，普通 Java 也行）](http://kto.so/2017/12/10/automatic-flamegraph-generation-from-jmh-benchmarks-using-sbt-jmh-extras-plain-java-too/)。
-   Alexander Yakushev 发布了[剖析工具：async-profiler](http://clojure-goes-fast.com/blog/profiling-tool-async-profiler/)，展示它如何为 JVM 上的 Clojure 应用生成火焰图。
-   Ruth Grace Wong 在 Salt Conf 17 做了演讲 [FlameGraph That: 用 SaltStack 和 Rundeck 做自助剖析](https://www.youtube.com/watch?v=smW9VXOdAIg)（谢谢！）。
-   Milian Wolff 的 [Hotspot - Linux perf 的性能分析 GUI](https://github.com/KDAB/hotspot) 工具也有火焰图（我不确定具体是什么时候合入的）。

更多火焰图新闻（2018 年 12 月更新）：

-   Jon Hadad 写了[用火焰图分析 Cassandra 性能](http://thelastpickle.com/blog/2018/01/16/cassandra-flame-graphs.html)。
-   Amir Langer 做了一场演讲（希伯来语），讲 [eBay 的火焰图与 JVM](https://www.youtube.com/watch?v=Hw3G272Ztb0)（youtube）。
-   Datadog 说他们为 [Java 性能](https://www.datadoghq.com/dg/apm/java-performance) 加了火焰图，但看起来像是 flame charts。我还不确定。
-   Brendan Ryan 写了[用火焰图剖析 Go 应用](http://brendanjryan.com/golang/profiling/2018/02/28/profiling-go-applications.html)，使用 Uber 的 go-torch 库。
-   Kiran 发布了[如何使用 Linux perf 工具并省钱 - 第 2 部分](http://techunravel.blogspot.com/2018/03/how-to-use-flame-graph.html)，包含 perf 样本的火焰图。
-   Vladimir Agafonkin 开发了 [Flamebearer](https://twitter.com/mourner/status/980828722692489218)，面向 Node.js 和 v8 的轻量响应式图形。
-   Trace Compass 加上了[火焰图和 flame charts](https://twitter.com/DavisTurlis/status/978449942200102912)，第一个同时支持两者的工具（太好了）。
-   我和 Netflix 同事 Martin Spier 发布了 [FlameScope](https://medium.com/netflix-techblog/netflix-flamescope-a57ca19d47bb)，一个新的性能分析工具，能把剖面可视化为一小时内偏移的热图，然后选择时间范围再以火焰图展示。它也在 github 上：[Netflix/flamescope](https://github.com/Netflix/flamescope)。
-   Sadiq Jaffer 和 Richard Warburton 写了[面向 Java 的常开生产火焰图](https://www.opsian.com/blog/always-on-production-flame-graphs/)。
-   Alexandru Olaru 发布了[用火焰图榨干 node.js 性能](https://www.alxolr.com/articles/squeeze-node-js-performance-with-flame-graphs)。
-   Ivan Babrou 发布了一篇案例研究 [https://blog.cloudflare.com/tracing-system-cpu-on-debian-stretch/](https://www.brendangregg.com/Tracing%20System%20CPU%20on%20Debian%20Stretch)，其中包含火焰图（以及 bcc/eBPF 工具）。
-   Marcus Hirt 开发了 [jmc-flame-view](https://github.com/thegreystone/jmc-flame-view) 并发布了[使用说明](http://hirt.se/blog/?p=989)：这给 Java Mission Control 加上了火焰图。
-   Jamie Wong 开发了 [SpeedScope - 交互式火焰图浏览器](http://jamie-wong.com/post/speedscope/)，支持“时间顺序”（flame charts）、“left heavy”（按大小排序、最大的帧靠左的火焰图）和“sandwich”（“middle-out” 合并）。很高兴在一个 GUI 里看到全部三种。
-   Sebastián Reca（Muun）在 Kaizen 上展示了火焰图如何帮助[扩展 Bitcoin](https://www.youtube.com/watch?v=nwSuctrzV7Y&t=2913s)（youtube 视频）。

更多火焰图新闻（2019 年 10 月更新）：

-   Nina Li 发布了[用 SAP HANA Dump Analyzer 的并发火焰图可视化 SAP HANA 系统上的 OLAP 请求](https://blogs.sap.com/2019/04/22/visualizing-olap-requests-on-sap-hana-system-with-concurrency-flame-graph-using-sap-hana-dump-analyzer/)。
-   [AMD uProf](https://developer.amd.com/amd-uprof/?sf215410082=1) 性能分析工具现在包含[火焰图](https://developer.amd.com/wordpress/media/2019/07/image-03.png)。
-   [YourKit](https://www.yourkit.com/eap/) Java 剖析器在 2019.8 版本（目前是 EAP）里加入了[火焰图](https://www.yourkit.com/docs/java/help/cpu_flame_graph.jsp)。
-   [IntelliJ IDE](https://blog.jetbrains.com/idea/2019/06/intellij-idea-2019-2-eap-4-profiling-tools-structural-search-preview-and-more/) 现在有[火焰图](https://d3nmt5vlzunoa1.cloudfront.net/idea/files/2019/06/Profiler2.png)，用来可视化 Java Flight Recorder 或 Async profiler 的栈。
-   Michael Hunger 为 O'Reilly Media 的 97 Things 博客写了一篇 [Firing on All Engines: Java 程序的火焰图](https://medium.com/97-things/firing-on-all-engines-f33e340c3374)。
-   Agustin Gallego 写了[用 perf 和火焰图剖析软件](https://www.percona.com/blog/2019/11/20/profiling-software-using-perf-and-flame-graphs)，以 MySQL 服务器为目标（这也正是最初促使我创造火焰图的用例）。

更多火焰图新闻（2020 年 10 月更新）：

-   Amazon 推出了包含火焰图的 [AWS CodeGuru](https://aws.amazon.com/codeguru/features/) 剖析器。火焰图示例也见 [用 Amazon CodeGuru Profiler 优化应用性能](https://aws.amazon.com/blogs/machine-learning/optimizing-application-performance-with-amazon-codeguru-profiler/)。
-   Google 把火焰图加进了 [Google Cloud Profiler](https://www.brendangregg.com/=%22https://cloud.google.com/profiler/docs/focusing-profiles%22)。默认使用最大帧靠左的排序（我更希望按字母顺序，这样对比同一系统的两份剖面时塔不会换位置）。火焰图示例见 [Mercari 如何用 Cloud Profiler 把请求延迟降低 15%](https://cloud.google.com/blog/products/management-tools/mercari-uses-cloud-profiler-to-reduce-service-latency)。

更多火焰图新闻（2021 年 11 月更新）：

-   Intel 把[火焰图加进了 Intel vTune](https://www.intel.com/content/www/us/en/develop/documentation/vtune-cookbook/top/configuration-recipes/analyzing-hot-code-paths-using-flame-graphs.html)。
-   _还有更多新闻，我这边加链接有点跟不上了。以后补上。_

感谢所有写过火焰图、进一步发展它们并分享成果的人！我会不时用更多新闻更新本页。
