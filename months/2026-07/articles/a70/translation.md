# 为 perf 做数据类型剖析（Data-type profiling）

剖析内存使用与布局影响的工具，一直落后于剖析处理器活动的工具，因此 Namhyung Kim 的 [perf 数据类型剖析补丁集](https://lwn.net/Articles/954938/) 是个受欢迎的补充。它给出按数据类型聚合的内存访问分解，可以为结构体布局和访问模式的调整提供依据。现有工具要么像 [heaptrack](https://invent.kde.org/sdk/heaptrack) 那样专注于分配，要么像 perf mem 那样只在地址层面统计内存访问。这项新工作建立在前者（perf mem）的基础上，用 DWARF 调试信息把内存操作与源码层面的类型关联起来。

近期的内核历史里满是这样的提交：为了性能而[重排结构体](https://git.kernel.org/linus/54ff8ad69c6e93c0767451ae170b41c000e565dd)、[填充字段](https://git.kernel.org/linus/aee79d4e5271cee4ffa89ed830189929a6272eb8)或[把它们打包](https://git.kernel.org/linus/e5598d6ae62626d261b046a2f19347c38681ff51)。但一个人怎么找出需要优化的结构体，并刻画对它们的访问，从而做出这种决定？[Pahole](https://lwn.net/Articles/335942/) 给出结构体如何跨越缓存行、哪里有填充的静态视图，但揭示不了访问模式。[perf c2c](https://lwn.net/Articles/701098/) 是发现缓存行争用的有力工具，但对单线程访问给不出有用的信息。要理解运行中程序的访问行为，需要对数据结构访问有更全面的了解。Kim 的数据类型剖析工作正是在这里派上用场。

举个例子，[最近 perf 的一处改动](https://git.kernel.org/linus/dec07fe5d4fd29aed2faf17f56140cd402175d72) 来自 Ian Rogers，他简短地描述为：“避免为填充留下 6 字节空洞。把更常用的字段放在前面，尽量在常见情况下只用 1 个缓存行。”这是经典的结构体重排优化。Rogers 引用了优化前该结构体的 pahole 输出：

    struct callchain_list {
        u64                        ip;                   /*     0     8 */
        struct map_symbol          ms;                   /*     8    24 */
        struct {
                _Bool              unfolded;             /*    32     1 */
                _Bool              has_children;         /*    33     1 */
        };                                               /*    32     2 */

        /* XXX 6 bytes hole, try to pack */

        u64                        branch_count;         /*    40     8 */
        u64                        from_count;           /*    48     8 */
        u64                        predicted_count;      /*    56     8 */
        /* --- cacheline 1 boundary (64 bytes) --- */
        u64                        abort_count;          /*    64     8 */
        u64                        cycles_count;         /*    72     8 */
        u64                        iter_count;           /*    80     8 */
        u64                        iter_cycles;          /*    88     8 */
        struct branch_type_stat *  brtype_stat;          /*    96     8 */
        const char  *              srcline;              /*   104     8 */
        struct list_head           list;                 /*   112    16 */

        /* size: 128, cachelines: 2, members: 13 */
        /* sum members: 122, holes: 1, sum holes: 6 */
    };

我们能看出有一个空洞，整个结构体横跨两个缓存行，但也就仅此而已。Rogers 的补丁把 list_head 结构移到前面填补报告出的空洞，同时把一个访问频繁的结构放到与其他常用数据相同的缓存行里。不过要做这种改动，得知道哪些字段最常被访问。这就是 perf 新引入的数据类型剖析的用武之地。

使用它，先对内存操作采样：

    perf mem record

Intel、AMD 和 Arm 在当代处理器上都对记录精确内存事件有一定支持，但支持的完善程度各不相同。在支持把 load 与 store 剖析分开的处理器上（例如 [Arm SPE](https://community.arm.com/arm-community-blogs/b/architectures-and-processors-blog/posts/statistical-profiling-extension-for-armv8-a) 或 [Intel PEBS](https://xem.github.io/minix86/manual/intel-x86-and-64-manual-vol3/o_fe12b1e2a880e0ce-734.html)），像这样的命令：

    perf mem record -t store

可以用来找出被大量写入的字段。这里我们会把它用在 perf report 自身，配上一段长度合理的调用链，来验证这处改动。

用上面的命令跑完之后，就该用得到的数据做数据类型剖析了。Kim 的改动新增了一个命令：

    perf annotate --data-type

它按字段打印各结构体的采样数；传一个参数就能限定到某个类型。这就是：

    perf annotate --data-type=callchain_list

在 Rogers 补丁之前的输出（访问最多的字段用粗体标出）：

    Annotate type: 'struct callchain_list' in \[...\]/tools/perf/perf (218 samples):
    ============================================================================
    samples     offset       size  field
        218          0        128  struct callchain_list         {
         **18**          0          8      **u64      ip;**
        157          8         24      struct map_symbol        ms {
          0          8          8          struct maps* maps;
         **60**         16          8      **struct map*  map;**
         **97**         24          8      **struct symbol*       sym;**
                                       };
          0         32          2      struct    {
          0         32          1          _Bool        unfolded;
          0         33          1          _Bool        has_children;
                                       };
          0         40          8      u64      branch_count;
          0         48          8      u64      from_count;
          0         56          8      u64      predicted_count;
          0         64          8      u64      abort_count;
          0         72          8      u64      cycles_count;
          0         80          8      u64      iter_count;
          0         88          8      u64      iter_cycles;
          0         96          8      struct branch_type_stat* brtype_stat;
          0        104          8      char*    srcline;
         43        112         16      struct list_head list {
         **43**        112          8          **struct list_head*    next;**
          0        120          8          struct list_head*    prev;
                                       };
                                   };

这清楚说明了补丁的用意。能看到，list 是第二个缓存行上唯一在这个负载中被访问的字段。如果该字段能移到第一个缓存行，应用的缓存行为应该会改善。数据类型剖析让我们能验证这个假设；打完补丁后的输出是这样的：

    Annotate type: 'struct callchain_list' in \[...\]/tools/perf/perf (154 samples):
    ============================================================================
    samples     offset       size  field
        154          0        128  struct callchain_list         {
         28          0         16      struct list_head list {
         **28**          0          8          **struct list_head*    next;**
          0          8          8          struct list_head*    prev;
                                       };
          **9**         16          8      **u64      ip;**
        116         24         24      struct map_symbol        ms {
          1         24          8          struct maps* maps;
         **60**         32          8      **struct map*  map;**
         **55**         40          8      **struct symbol*       sym;**
                                       };
          1         48          8      char*    srcline;
          0         56          8      u64      branch_count;
          0         64          8      u64      from_count;
          0         72          8      u64      cycles_count;
          0         80          8      u64      iter_count;
          0         88          8      u64      iter_cycles;
          0         96          8      struct branch_type_stat* brtype_stat;
          0        104          8      u64      predicted_count;
          0        112          8      u64      abort_count;
          0        120          2      struct    {
          0        120          1          _Bool        unfolded;
          0        121          1          _Bool        has_children;
                                       };
                                   };

至少对这个负载而言，访问模式与宣称的一致。一些快速的 perf stat 基准测试显示，这处改动带来了每周期指令数的上升和耗时的下降。

凡是花大量时间琢磨 pahole 输出、试图调整结构体成员来平衡体积、缓存行访问、[伪共享](https://docs.kernel.org/kernel-hacking/false-sharing.html)等等的人，多半会觉得它有用。（还没掉进这个兔子洞的读者，可以先看 Ulrich Drepper 在 LWN 上的系列“[每个程序员都应该知道的内存知识](https://lwn.net/Articles/250967/)”，特别是第 5 部分“[程序员能做什么](https://lwn.net/Articles/255364/)”。）

数据类型剖析显然需要被分析程序的信息才能工作；具体来说，要确定一次 load 或 store 关联的数据类型，需要有位置、变量和类型的 DWARF 调试信息。perf 支持的语言应该都行。作者验证过，除 C 之外，Rust 和 Go 程序也能给出合理的结果，尽管有时不太符合相应语言的惯用写法。

采样内存访问之后，数据类型聚合会把采到的指令参数与相关 DWARF 信息中的位置对应起来，再对应到它们的类型。就像剖析中常见的那样，编译器优化会阻碍这种查找。遗憾的是这意味着有些情况下 perf 无法把内存事件关联到类型，因为 DWARF 信息要么不够详尽，要么太复杂导致 perf 无法解释。

Kim 在 2023 年 Linux Plumbers 大会上讲过这项工作（[视频](https://www.youtube.com/watch?v=gkoaTJlFvMI)），并指出涉及指针链的情形目前支持得不好、却很常见。虽然他对此有[一个变通办法](https://git.kernel.org/pub/scm/linux/kernel/git/namhyung/linux-perf.git/commit/?h=perf/data-profile-v3&id=b2946a8166eb7a0548e79455c74f36e7979739ca)，他也指出 DWARF 里[有一个倒置位置列表的提案](https://lists.dwarfstd.org/pipermail/dwarf-discuss/2023-June/002278.html)，那会是更通用的解法。

对任意给定的程序地址（通常是当前程序计数器 PC），[DWARF 中的位置列表［大 PDF］](https://dwarfstd.org/doc/DWARF5.pdf#page=61) 让调试工具能查出一个符号当前存放在哪里：它可以是一段位置描述，说明符号当前在某个寄存器里，或者是一个地址。而 perf 这类工具更希望看到的是从地址或寄存器到符号的映射。这实际上是位置列表的倒置，但计算这个倒置对最初生成调试信息的编译器来说要便宜得多。从 Arnaldo Carvalho de Melo 在 Linux Plumbers 大会 2022 年关于剖析数据结构的演讲（[视频](https://youtu.be/A23UopXKq6E?t=1659)）中他与 Peter Zijlstra 的讨论来看，这一直是 perf 的一个痛点。

截至本文，Kim 的工作还没有合入，但由于改动只在用户空间，很容易尝鲜：从 [Kim 的 perf/data-profile-v3 分支](https://git.kernel.org/pub/scm/linux/kernel/git/namhyung/linux-perf.git/log/?h=perf/data-profile-v3) 构建 perf 即可。鉴于 perf 工具维护者 [Arnaldo Carvalho de Melo](https://lwn.net/ml/linux-kernel/ZSlRGnFjEO9fuH3i@kernel.org/)、[Peter Zijlstra](https://lwn.net/ml/linux-kernel/20231012091128.GL6307@noisy.programming.kicks-ass.net/) 和 [Ingo Molnar](https://lwn.net/ml/linux-kernel/ZSeMGPPfxkMvdaP3@gmail.com/) 对 [v1 补丁集](https://lwn.net/ml/linux-kernel/20231012035111.676789-1-namhyung@kernel.org/) 的热烈反应，它大概不会在未合入状态停留太久。
