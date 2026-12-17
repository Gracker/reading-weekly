# 深入缓存一致性

## Sunday, 15 September 2013

### Diving Deeper into Cache Coherency

我最近在 Facebook 做了一次关于 Mechanical Sympathy 的演讲，主要内容是通过 SPSC 队列优化系列文章来看这个主题。演讲中我展示了（取自 Martin 原始队列实现系列的）优化步骤：为 head 和 tail 增加 cache 字段。从[这个](https://github.com/nitsanw/examples/blob/revisited/src/main/java/uk/co/real_logic/queues/P1C1QueueOriginal21.java)：

```java
// P1C1QueueOriginal21 — head/tail 有 padding，无 cache 字段
// 完整源码见: https://gist.github.com/nitsanw/6443158
public final class P1C1QueueOriginal21<E> implements Queue<E> {
    private final int capacity;
    private final int mask;
    private final E[] buffer;
    private final AtomicLong tail = new AtomicLong(0);
    // ... tail padding ...
    private final AtomicLong head = new AtomicLong(0);
    // ... head padding ...
    // offer 读取 head（对端），poll 读取 tail（对端）
}
```

[view raw](https://gist.github.com/nitsanw/6443158/raw/e83e5586b8c9872a8fe05843f2f78b9156e25c95/gistfile1.java) [gistfile1.java](https://gist.github.com/nitsanw/6443158#file-gistfile1-java) hosted with ❤ by [GitHub](https://github.com/)

到[这个](https://github.com/nitsanw/examples/blob/revisited/src/main/java/uk/co/real_logic/queues/P1C1QueueOriginal3.java)：

```java
// P1C1QueueOriginal3 — head/tail 有 padding，另加 headCache/tailCache 有 padding
// 完整源码见: https://gist.github.com/nitsanw/6443301
public final class P1C1QueueOriginal3<E> implements Queue<E> {
    private final int capacity;
    private final int mask;
    private final E[] buffer;
    private final AtomicLong tail = new AtomicLong(0);
    // ... tail padding ...
    private long headCache;  // producer 侧缓存的 head
    // ... headCache padding ...
    private final AtomicLong head = new AtomicLong(0);
    // ... head padding ...
    private long tailCache;  // consumer 侧缓存的 tail
    // ... tailCache padding ...
}
```

[view raw](https://gist.github.com/nitsanw/6443301/raw/99b7e5af88f6f8d5099e8e48710cb0e9f50ef2d1/gistfile1.java) [gistfile1.java](https://gist.github.com/nitsanw/6443301#file-gistfile1-java) hosted with ❤ by [GitHub](https://github.com/)

这一变更带来巨大的吞吐量提升，我解释为核之间一致性流量的减少。这是：

1.  与我先前[在此](http://psy-lob-saw.blogspot.com/2013/03/single-producerconsumer-lock-free-queue.html)所述不同。
2.  一个非常简短且不令人满意的解释。

我将在本文中尝试补救。

### 忏悔

在我原来的分步文章中，我把上述优化的好处解释为用普通读替换 volatile 读。Martin 好心地在评论中温和纠正我：

> “The "volatile read" is not so much the issue. The real issues come from the read of the head or tail from the opposite end will pretty much always result in a cache miss. This is because the other side is constantly changing it.”

我回嘴了，说 JIT 编译器可以把字段提升到寄存器，并憧憬我能想出实验来证明哪边。**我大部分错了，Martin 完全正确。**
我说大部分而不是完全，因为消除 volatile 读不是坏优化，也负责部分性能提升。但不是大头。为证明这一点，我黑了原版，引入对 headCache/tailCache 字段的 volatile 读（但仍然是普通写）。我不会用代码烦你，它用字段偏移和 Unsafe.getLongVolatile 来做。
我跨核运行测试 30 次并平均汇总结果。在新硬件上运行（因此与先前引用的结果无参考点）i7-4700MQ/Ubuntu 13.04/JDK7u25。以下是结果，比较 Original21（head/tail 有 padding，无 cache 字段）、Original3（head/tail 有 padding，head/tailCache 有 padding）和 VolatileRead（与 Original3 相同，但对 cache 字段做 volatile 读）：

```
Original21:     65M ops/sec
Original3:     215M ops/sec
VolatileRead:  198M ops/sec
```

如我们所见，Original3 与 VolatileRead 之间没有巨大差异（尤其是考虑到与 Original21 的差异），这让我接受需要请 Martin 喝啤酒，并向读了这博客、因读我文章而得到错误想法的任何读者道歉。
给读者的练习：我本打算用 perf 运行上述内容以量化对 cache-misses 的影响，但 perf 在 Haswell 上不支持此功能，我只好作罢。如果有人愿意完成练习并发表评论，将非常受欢迎。

### 缓存一致性是什么意思？

继续前进，现在我们接受 volatile 读的减少不是这里的显著优化，让我们更深入挖掘缓存一致性流量这件事。我将避免重复别处已充分覆盖的内容（如 Wikipedia 上的 [cache-coherence](http://en.wikipedia.org/wiki/Cache_coherency)、或 [MESIF](http://en.wikipedia.org/wiki/MESIF_protocol)，或[这篇论文](http://rolfed.com/nehalem/nehalemPaper.pdf)，一些[优秀例子在此](http://www.cs.utexas.edu/~pingali/CS378/2011sp/lectures/mesi.ppt%E2%80%8E)，以及[仅 Windows 用户的动画在此](https://www.scss.tcd.ie/~jones/vivio/caches/MESI.htm)）并总结：

![MESI State Diagram](articles/a54/images/a54-004.jpg)

-   现代 CPU 使用一组缓存来改善内存访问延迟。
-   当发生对内存的并发访问时，为向我们呈现一致的世界视图，缓存必须通信以给出一致状态。
-   使用的协议有变体。MESI 是基本的。近期的 Intel 使用 MESIF。在下面的例子中我用 MESI，因为 MESIF 中增加的状态对此用例没有增加什么。
-   它们追求的保证是基本的：

-   一次一个变更（对一条缓存行）：一条线从不会在超过一个地方处于 **M** 状态。
-   如果我需要新副本请告诉我：如果我有副本而别人改了它，我需要拿到新副本。（我的副本将从 **S**hared 变为 **I**nvalid）

这一切在你的 CPU 引擎盖下发生，无需你失眠，但如果我们以某种方式造成大量缓存一致性流量，我们的性能就会受损。关于状态图的一点说明。细心的读者（谢谢 [Darach](https://twitter.com/darachennis)）会注意到 Processor Write(PW) 的 **I** 到 **E** 转换是红色的。这不是我的图，但我认为背后的原因是该转换远非平凡（或者说是真正的痛苦），如下所示。

### 伪共享（再一次）

伪共享（False sharing）是这一问题的一种表现，两个线程竞争写同一缓存行，而该行在它们自己的缓存中不断处于 **I**nvalid。
以下是以缓存一致性流量角度对伪共享的逐步说明：

![](articles/a54/images/a54-001.jpg)

1.  Thread1 和 Thread2 都在其缓存中拥有被伪共享的缓存行（**S**hared）
2.  Thread1 修改 HEAD（状态从 S 到 E），Thread2 的副本现在是 **I**nvalid
3.  Thread2 想修改 TAIL 但其缓存行现在处于状态 **I**，因此经历写缺失：

1.  发出 Read With Intent To Modify (RWITM)
2.  RWITM 被 Thread1 拦截
3.  Thread1 **I**nvalidate 自己的副本
4.  Thread1 把行写到内存
5.  Thread2 重新发出 RWITM，导致从内存（或下一层缓存）读取

5.  Thread1 想写 HEAD :( 同样的歌又跳一遍，上述又挡在路上等等。

右侧的图是我的，注意左侧的数字跟踪解释，想法是在时间线上展示缓存行如何突变。希望有帮助 :-)。

### 减少读缺失

所以伪共享真的很糟，但这不是关于伪共享（换个口味）。原理类似。有了伪共享我们得到写/读缺失，上述操作是关于消除读缺失。没有 HEADC/TAILC 字段时发生的是：

![](articles/a54/images/a54-002.jpg)

2.  Thread1 和 Thread2 都在其缓存中以 **S**hared 状态拥有 HEAD/TAIL 缓存行
3.  Thread1 修改 HEAD（状态从 S 到 E），Thread2 的副本现在是 **I**nvalid
4.  Thread2 想读 HEAD 以检查队列是否回绕，经历读缺失：

1.  Thread2 发出对 HEAD 缓存行的请求
2.  读被 Thread1 拾起
3.  Thread1 把 HEAD 缓存行交付给 Thread2，对内存的请求被丢弃
4.  缓存行被写出到主存，现在 Thread1/2 以 **S**hared 状态拥有该行

这没有以前那么糟，但仍远非理想。关键是我们不需要 HEAD/TAIL 的最新值来推进，知道我们计数器的下一次递增可用就足够了。所以在此用例中，缓存 head/tail 通过避免所有这些读缺失给我们巨大收益，我们只在对缓存值无法再推进时才碰到读缺失。这看起来非常不同：

![](articles/a54/images/a54-003.jpg)

2.  Thread1 和 Thread2 都在其缓存中以 **S**hared 状态拥有 HEAD/TAIL/HEADC/TAILC 缓存行（TAILC 只在 Thread1，HEADC 只在 Thread2，但为对称性把它们都包括进来）。
3.  Thread1 读 TAILC 并修改 HEAD（状态从 S 到 E），Thread2 的副本现在是 **I**nvalid。
4.  Thread2 从 HEADC 读取，它未改变。如果 TAIL 小于 HEADC，我们可以毫无进一步延迟地推进（offer 元素）。**这持续到 TAIL 等于 HEADC。只要如此，就不读 HEAD，让它在 Thread1 的缓存中保持 M 状态。类似地，TAIL 保持 M 状态，Thread2 可以推进。这是我们获得巨大性能提升的时候，因为线程互不挡道。**
5.  Thread1 现在需要读 TAIL 以检查队列是否回绕，经历读缺失：

1.  Thread1 发出对 TAIL 缓存行的请求
2.  请求被 Thread2 拾起
3.  Thread2 把 TAIL 缓存行交付给 Thread1，对内存的请求被丢弃
4.  缓存行被写出到主存，现在 Thread1/2 以 **S**hared 状态拥有该行
5.  TAIL 被写到 TAILC（TAILC 行现在是 **E**）

重要的是我们大部分时间不需要最新的 HEAD 值，这意味着 Thread2 不会经历那么多读缺失，额外好处是线程不必在写时在 **S**hared 与 **E**xclusive/**M**odified 状态之间来回切换。一旦我有一行处于 **M** 状态，我就可以一直修改而无需任何一致性流量。还要注意我们从不经历写缺失。

### 总结

在理想应用中（从缓存一致性性能视角），线程从不/很少碰到读或写缺失。这转化为对任何数据有单一写者，并最小化对可能快速变化的任何外部数据的读取。当我们能够达到这种状态时，我们真正受 CPU 限制（而不是内存访问）。

这里的要点是：快速变化的数据应尽可能处于 M 状态。任何竞争该行的其他线程的读/写缺失都会导致回退到 S/I，这可能有显著性能影响。上述例子展示了如何通过在另一线程本地缓存陈旧但可用的副本实现这一点。
