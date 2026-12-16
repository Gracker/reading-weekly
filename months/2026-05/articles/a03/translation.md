# Hello eBPF：使用自定义 Linux 调度器进行并发测试

这是 P99 CONF 演讲者 Johannes Bechberger（SAP SE 的 OpenJDK 开发者）的客座文章。Johannes 和 Jake Hillion（Meta 软件工程师）将在 P99 CONF 2025（免费 + 线上）上深入讲解“使用自定义 Linux 调度器进行并发测试”。他们的演讲简介如下：

*Linux 内核的新特性让我们能够开发自己的 Linux 调度器。本次演讲将展示任何人如何编写一个基础的 Linux 调度器并加以使用，例如用来对并发缺陷进行模糊测试（fuzz），或针对特定工作负载进行优化。*

[报名参加 P99 CONF 2025（免费 + 线上）](https://p99conf.io/#register-popup)

本文最初发布于 Johannes 的博客 [Mostly nerdless](https://mostlynerdless.de/)。

***

欢迎回到我的 [hello-ebpf](https://mostlynerdless.de/blog/tag/hello-ebpf/) 系列。今年年初我参加了 [FOSDEM](https://fosdem.org/2025/schedule/speaker/johannes_bechberger/)，做了三场（左右）演讲。这篇博客文章覆盖了其中一场，与并发测试相关。

## 背景故事

整个故事始于去年夏天，当时我思考了自定义 Linux 调度器（custom Linux schedulers）的潜在用例。那时仅有两个突出的用例：

1. 提升服务器和异构系统上的性能
2. 让人们出于教育目的编写自己的调度器

当然，后者对 hello-ebpf 项目也很重要，该项目允许 Java 开发者创建自己的调度器。但那时我还有另一个想法：为什么我们不能用自定义 Linux 调度器来做并发测试？我在九月的 [eBPF summit](https://ebpf.io/summit-2024/) 主题演讲中提出了这个想法，你可以在[这里](https://www.youtube.com/watch?v=JWwX3uCEPO8&list=PLDg_GiBbAx-m7yn_FYcc41PNrgtxlISBK&index=24)观看。

*我最终做了这场演讲，是因为某位 Bill Mulligan，他喜欢在一场演讲中同时展示我的 Java eBPF SDK 和 sched-ext 的想法。不知出于什么原因，*我愚蠢地同意了做这场演讲，并在 JavaZone 之前于奥斯陆度过了一整个周末，疯狂地为 hello-ebpf 实现 sched-ext 支持。*

我当时的想法是，可以用一个自定义调度器来测试特定的调度顺序，以发现（并可能）复现并发代码的错误行为。我演讲中的一个例子是死锁：

![image](articles/a03/images/a03-001.png)

## Task-Control

这个想法的成果是我的博客文章 [Hello eBPF: Control task scheduling with a custom scheduler written in Java (16)](https://mostlynerdless.de/blog/2024/12/03/hello-ebpf-control-task-scheduling-with-a-custom-scheduler-written-in-java-16/) 以及随附的代码：

![image](articles/a03/images/a03-002.png)

该调度器会在每一次调度决策时检查某个任务是否可以被调度。配合一个合适的 API，这本身就已经很有用了。

## Initial Idea

但后来 FOSDEM 到来了，我想把关于这个主题的演讲提交到 [Testing and Continuous Delivery](https://fosdem.org/2025/schedule/track/testing/) 议题轨道。在 [Jake Hillion](https://fosdem.org/2025/schedule/speaker/jake_hillion/) 的帮助下，我构思了以下想法：一个可以对并发程序进行模糊测试（fuzz）的调度器。把 task-control 代码再往前推进一步，将调度顺序的随机化直接实现在调度器里：

*假设你遇到一个并发 bug，它要求各个线程以特定顺序运行。如果你能随机地停止和启动线程，那该有多好？阻止它们被调度到 CPU 上？最棒的是：应用程序无法阻止这一切——不像使用 POSIX STOP 和 START 信号时它可以自行应对。这就轮到 Linux 内核的调度器扩展登场了。它们在 6.12 版本中引入，让你可以用 eBPF 快速编写自己的调度器，并可以作为一些简单库的基础，让你能够直接在 Linux 内核中启动和停止线程。这为随心所欲地创建复杂的调度器场景打开了大门。*

*在这次演讲中，我们将向你展示一个基于 sched_ext 的并发测试原型库。*

正如任何操作系统教科书（以及 Wikipedia）中所述，调度器开发者通常怀着以下几个目标：

- *最大化[吞吐量](https://en.wikipedia.org/wiki/Throughput)（单位时间内完成的工作总量）；*
- *最小化[等待时间](https://en.wikipedia.org/wiki/Computer_performance#Response_time)（从工作就绪到开始执行那一刻之间的时间）；*
- *最小化[延迟](https://en.wikipedia.org/wiki/Latency_(engineering))或[响应时间](https://en.wikipedia.org/wiki/Response_time_(technology))（对于批处理活动，指从工作就绪到完成的时间，[[1]](https://en.wikipedia.org/wiki/Scheduling_(computing)#cite_note-liu1973-1)[[2]](https://en.wikipedia.org/wiki/Scheduling_(computing)#cite_note-kleinrock1976-2)[[3]](https://en.wikipedia.org/wiki/Scheduling_(computing)#cite_note-feitelson2014-3)；对于交互式活动，指到系统响应并向用户交付首个输出为止的时间）；[[4]](https://en.wikipedia.org/wiki/Scheduling_(computing)#cite_note-silberschatz2012-4)*
- **最大化公平性（为每个进程分配相等的 CPU 时间，或更一般地，根据每个进程的优先级和工作负载分配合适的时间）。** *[WIKIPEDIA](https://en.wikipedia.org/wiki/Scheduling_(computing))*

这意味着所有常见的调度器都表现出某种程度可预测的行为。因此，这个演讲提案的主要思路是创建一个行为古怪的调度器——一个最终无视公平性或最小化等待时间这类目标的调度器。有了 sched-ext，实现这样的调度器成为可能。

令我们惊讶的是，这个演讲被接受了。要知道，这是 FOSDEM 上唯一一个面向非内核或 eBPF 人群的 sched-ext 演讲。

## 演讲

更令人惊讶的是 FOSDEM 上爆满的会场，甚至有人因为关注的人太多而没能进场。遗憾的是，尽管我为演讲做了准备、也写了代码，我却没能到场，因为我前往布鲁塞尔的火车行程脱轨了（只是打比方）。Jake 后来告诉我，他早上 8 点收到我的消息时还睡眼惺忪，但当他意识到自己得独自讲完中午 12 点的演讲时，睡意立刻消散了。好在，演讲进行得很顺利。

我很高兴 Jake Hillion 接受了挑战，并做了一场非常精彩的演讲（SAP 的一位同事后来告诉我：“连我 17 岁的女儿都能听懂”）。

更妙的是，这引起了 Daroc Alden 的注意，他写了一篇[关于 LWN 的精彩文章](https://lwn.net/Articles/1007689/)，对这场演讲以及相关话题的解读比我本人能做到的还要好：

*Hillion 和 Bechberger 的调度器是故意这么做的：当一个线程准备好运行时，他们的调度器不会立刻把它分配到某个 CPU 上，而是根据一些可配置的参数让它随机睡眠一段时间。这给了那些通常彼此跟得上节奏的线程一个机会，让其中一个线程抢先运行并压垮另一个。它还确保线程以随机顺序运行，这同样有助于暴露 bug。从某种意义上说，正是因为 Linux 默认调度器表现得太好，这些问题才难以复现，Hillion 解释道。[EEVDF](https://lwn.net/Articles/925371/) 太公平了，只有在机器已经过载时才会真正让一个线程压垮另一个，而且即便如此也很少见。*

*以随机顺序运行线程的想法并不新鲜。有很多专门的并发测试工具都在做类似的事情。但 concurrency-fuzz-scheduler 远没有这类工具通常做到的那么细粒度。例如，它无法确定性地找出对某个特定内存模型的违反。不过，它能找出真实应用中常见的那类粗大的逻辑错误。*

*[用自定义调度器暴露并发 bug](https://lwn.net/Articles/1007689/)*

## 代码

我开发的这个工具还处于早期阶段；它更像是一个概念验证，帮助理解这个概念及其可能性。

代码在 [GitHub](https://github.com/parttimenerd/concurrency-fuzz-scheduler) 上，当然是用 Java 写的。接下来我会讲代码中的 [eBPF 部分](https://github.com/parttimenerd/concurrency-fuzz-scheduler/blob/3af6d29fc23efa6b552a4dc6ea7ff46ceea555fc/src/main/java/me/bechberger/fuzz/scheduler/FIFOScheduler.java)，跳过样板式的 CLI 部分。

首先，我们定义几个数据结构：

我们关心的每一项任务（与被测程序相关的任务）都可以处于三种状态之一：

- `START`：任务刚进入系统；我们需要为它完成一切初始化设置
- `RUNNING`：任务当前可以被调度，因此能够运行
- `SLEEPING`：任务无法被调度

每当状态内已流逝的当前时间（`timeAllowedInState`）到期时，我们就在 `RUNNING` 和 `SLEEPING` 之间切换，该值存储在 `TaskContext` 中。所以，我们本质上拥有一个简单的状态机：

![image](articles/a03/images/a03-003.png)

我们必须把上下文存储在某个地方，因此还需要一些映射（map）：

我们把某项任务是否与被测程序相关的信息缓存在一个映射中，这样就不必总是重新计算它：
  
当然，接下来我们需要定义一些基本方法，用来在指定范围内获取随机数

以及初始化任务上下文：

根据相关新任务随机选定的初始状态，初始化由不同的方法完成；当任务改变其状态时，也会使用这些方法：

实际的状态切换（以及必要时的检查）在 `updateState` 方法中完成：

实际的调度现在相当简单。我们先从 `init` 和 `enqueue` 方法开始，它们按照 FIFO 调度器的惯常方式实现（参见 [Hello eBPF: Writing a Linux scheduler in Java with eBPF (15)](https://mostlynerdless.de/blog/2024/09/10/hello-ebpf-writing-a-linux-scheduler-in-java-with-ebpf-15/)）：

必须注意的是，我们把所有任务都调度到全局队列，即使由于其当前状态我们并不想把它们调度到 CPU 上。这一点可以——而且应该——通过为 `SLEEPING` 状态的任务创建一个二级队列来改进。

接下来是分发（dispatching），它只调度不在 `SLEEPING` 状态的任务，并忽略带有任何 CPU 约束的任务：

我们还需要在每项相关任务的上下文中更新启动和停止信息：

并且在任务退出时把它们从 `isScriptRelated` 映射中移除，因为任务 ID 可能会被复用：
  
这就是代码的相关部分。是的，它可以在多个方面加以改进，但那是以后的事了。

## 使用方法

通过 `mvn package` 构建[这个工具](https://github.com/parttimenerd/concurrency-fuzz-scheduler)之后，你可以配置 `SchedulerSettings` 对象：
  
更多细节见 [README](https://github.com/parttimenerd/concurrency-fuzz-scheduler/blob/3af6d29fc23efa6b552a4dc6ea7ff46ceea555fc/README.md)，简单来说，你只需运行 `./scheduler.sh PROGRAM`，就能在 fuzzer 的上下文中运行一个程序。

## 示例程序

在演讲中，我用了一个简单的玩具示例，它与我在[一个新的 Java profiler](https://github.com/openjdk/jdk/pull/20752) 上的工作相关：

![image](articles/a03/images/a03-004.png)

这个示例包含一个生产者，它生产带有最佳食用日期（best-before date）的物品，这些物品必须在特定时间窗口内使用。消费者定期消费这些物品，如果物品太旧就会崩溃。物品通过一个并发队列传递。这是对一个相当典型场景的简化：物品并非永久有效，在某些状态变更之后就会包含失效的信息。

你可以在 [GitHub](https://github.com/parttimenerd/concurrency-fuzz-scheduler/blob/3af6d29fc23efa6b552a4dc6ea7ff46ceea555fc/samples/Queue.java) 上找到这个玩具示例的代码。

构建时使用 `samples/build_queue.sh`。然后就可以用这个工具运行：
  
这个不稳定的调度器会随机暂停消费者线程，在某一次运行中，它处理了一个已失效的物品。当然，这个玩具示例是为了让错误快速出现以便演示而特意构造的。但同样的技术也应该适用于真正的应用程序，只是会慢很多。Fuzzing 需要时间。

## 改进空间

改进主要有两个方面：让模糊测试更有针对性，以及改进调度器。对于后者，我们可以使用多个队列，并且有可能用一个比 FIFO 更高级的调度器作为基础调度器。为了改进模糊测试，举个例子，我们可以把 yield 之后的 sleep 设为随机时长。这些调度器 yield 可能发生在一个任务没有拿到它请求的锁而不得不等待更久的时候；当然，也可能发生在任务 sleep 的时候。如果我们对应用程序进行插桩，还能获得更多关于任务的信息。这在 Java 中借助字节码插桩相当容易实现，可以让我们动态地把更多信息推送给模糊测试调度器。

改进这个 fuzzer 的方式还有很多；唯一的问题是如何挤出时间去实现和测试它们。

## 结语

我想以 [Daroc Alden](https://lwn.net/Articles/1007689/) 的话来作结：

*Hillon 和 Bechberger 的 [concurrency-fuzz-scheduler](https://github.com/parttimenerd/concurrency-fuzz-scheduler) 是一个很有前景的 sched_ext 调度器范例，它所做的远不止充当调度想法的试验场。它是一件实用的工具，能把更多 bug 从应用中抖出来——在一个软件只会越来越复杂的世界里，这件事永远有益。*

当然，这也印证了 hello-ebpf 的多用途潜力。这个工具尚处于早期阶段，但假以时日，它有望成长为一个有用的工具，用于发现 OpenJDK 等项目中的 bug。

感谢你与我一同踏上这段把 eBPF 和 sched-ext 带入 Java 世界的旅程。

P.S.：这并不是我在 FOSDEM 上的唯一一场演讲；我还在 *eBPF* 议题轨做了一场关于 sched-ext 的演讲，并在 *Free Java* 议题轨参与了一场关于 Java 剖析（profiling）未来的演讲。详情见我的 [FOSDEM 讲者页面](https://fosdem.org/2025/schedule/speaker/johannes_bechberger/)。

P.P.S.：Jake Hillion 在 [scx 仓库](https://github.com/sched-ext/scx/tree/main/scheds/rust/scx_chaos)中创建了这个调度器的一个版本，并用它发现了一个[内核 bug](https://blog.hillion.co.uk/posts/kernel-driver-scheduling-bug-with-chaos/)。

*本文是我在 [SAP](https://sap.com/) 的 [SapMachine](https://sapmachine.io/) 团队工作的一部分，旨在让每个人都能更轻松地进行性能分析和调试。感谢 Jake 在演讲和这篇博客文章中提供的帮助。*

***

**附赠内容：** 想先睹为快 Johannes 和 Jake 将在 P99 CONF 上讨论的 bug，请参阅 Jake 的博客文章，[Fixing a Kernel Driver Scheduling Bug with scx_chaos](https://blog.hillion.co.uk/posts/kernel-driver-scheduling-bug-with-chaos/)
