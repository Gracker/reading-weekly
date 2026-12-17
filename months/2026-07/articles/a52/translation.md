# C2C - Linux Perf 中的伪共享检测

你是否在 NUMA 环境中运行应用？它是否是多线程的？是否是带共享内存的多进程？如果是，你的性能是否受到伪共享（false sharing）的影响？

现在有一种简便方法可以查明。我们正在向 Linux perf 工具提交一个名为 “c2c”（cache-2-cache）的新功能补丁。
我们在 Red Hat 已在许多大型 Linux 应用上运行 c2c 的开发原型，它已发现许多热的伪共享缓存行。

我一直在大量使用这个工具。它相当酷。让我分享一下它是什么以及如何使用。

在高层次上，“perf c2c” 会向你展示：
\* 检测到伪共享的缓存行。
\* 这些缓存行的读者与写者，以及这些访问发生的偏移。
\* 这些读者与写者的 pid、tid、指令地址、函数名、二进制对象名。
\* 每个读者与写者的源文件与行号。
\* 对这些缓存行的 load 的平均加载延迟。
\* 缓存行采样来自哪些 numa 节点，以及涉及哪些 cpu。

使用 perf c2c 与如今使用 Linux perf 工具类似。
首先用 “perf c2c record ” 收集数据，然后用 “perf c2c report ” 生成报告输出。

在介绍输出数据之前，这里是调用 “perf c2c” 时使用标志的 “how to”：
[c2c usage flags](https://github.com/joemario/perf-c2c-usage-files/blob/master/perf-c2c-usage.out)

然后这里是我最近一次 “perf c2c” 运行的输出文件：
[c2c output file](https://github.com/joemario/perf-c2c-usage-files/blob/master/c2c_example_report.out)

如果你想自己试用，这里有一个生成大量伪共享的简单源文件。
[False sharing .c src file](https://github.com/joemario/perf-c2c-usage-files/blob/master/false_sharing_example.c)

##### 首先我来过一遍输出文件，突出有趣的字段。

输出文件中的第一张表给出了收集到的所有 load 与 store 采样的高层摘要。看看你的程序的 load 指令从哪里获得数据是很有趣的。
注意术语 “HITM”，表示命中了已修改（Modified）缓存行的 load。这是已发生伪共享的关键信号。远程 HITM，即跨 numa 节点的，代价最高——尤其是当有大量读者与写者时。

```
 1  =================================================
 2              Trace Event Information
 3  =================================================
 4    Total records                     :     329219  << Total loads and stores sampled.
 5    Locked Load/Store Operations      :      14654
 6    Load Operations                   :      69679  << Total loads
 7    Loads - uncacheable               :          0
 8    Loads - IO                        :          0
 9    Loads - Miss                      :       3972
10    Loads - no mapping                :          0
11    Load Fill Buffer Hit              :      11958
12    Load L1D hit                      :      17235  << loads that hit in the L1 cache.
13    Load L2D hit                      :         21
14    Load LLC hit                      :      14219  << loads that hit in the last level cache (LLC).
15    Load Local HITM                   :       3402  << loads that hit in a modified cache on the same numa node (local HITM).
16    Load Remote HITM                  :      12757  << loads that hit in a modified cache on a remote numa node (remote HITM).
17    Load Remote HIT                   :       5295
18    Load Local DRAM                   :        976  << loads that hit in the local node's main memory.
19    Load Remote DRAM                  :       3246  << loads that hit in a remote node's main memory.
20    Load MESI State Exclusive         :       4222
21    Load MESI State Shared            :          0
22    Load LLC Misses                   :      22274  << loads not found in any local node caches.
23    LLC Misses to Local DRAM          :        4.4% << % hitting in local node's main memory.
24    LLC Misses to Remote DRAM         :       14.6% << % hitting in a remote node's main memory.
25    LLC Misses to Remote cache (HIT)  :       23.8% << % hitting in a clean cache in a remote node.
26    LLC Misses to Remote cache (HITM) :       57.3% << % hitting in remote modified cache. (most expensive - false sharing)
27    Store Operations                  :     259539  << store instruction sample count
28    Store - uncacheable               :          0
29    Store - no mapping                :         11
30    Store L1D Hit                     :     256696  << stores that got L1 cache when requested.
31    Store L1D Miss                    :       2832  << stores that couldn't get the L1 cache when requested (L1 miss).
32    No Page Map Rejects               :       2376
33    Unable to parse data source       :          1
```

输出文件中的第二张表（如下）给出检测到伪共享的最热缓存行的简要一行摘要。按哪一行有最多远程 HITM 排序（如果你选择该排序选项，则按本地 HITM）。它对每条缓存行的 load 与 store 活动给出不错的高层感觉。
我查看缓存行是否有大量 “Rmt LLC Load Hitm's”。如果有，就该进一步深挖。

```
54  =================================================
55             Shared Data Cache Line Table
56  =================================================
57  #
58  #                              Total      Rmt  ----- LLC Load Hitm -----  ---- Store Reference ----  --- Load Dram ----      LLC    Total  ----- Core Load Hit -----  -- LLC Load Hit --
59  # Index           Cacheline  records     Hitm    Total      Lcl      Rmt    Total    L1Hit   L1Miss       Lcl       Rmt  Ld Miss    Loads       FB       L1       L2       Llc       Rmt
60  # .....  ..................  .......  .......  .......  .......  .......  .......  .......  .......  ........  ........  .......  .......  .......  .......  .......  ........  ........
61  #
62        0            0x602180   149904   77.09%    12103     2269     9834   109504   109036      468       727      2657    13747    40400     5355    16154        0      2875       529
63        1            0x602100    12128   22.20%     3951     1119     2832        0        0        0        65       200     3749    12128     5096      108        0      2056       652
64        2  0xffff883ffb6a7e80      260    0.09%       15        3       12      161      161        0         1         1       15       99       25       50        0         6         1
65        3  0xffffffff81aec000      157    0.07%        9        0        9        1        0        1         0         7       20      156       50       59        0        27         4
66        4  0xffffffff81e3f540      179    0.06%        9        1        8      117       97       20         0        10       25       62       11        1        0        24         7
```

接下来是 Pareto 表，展示关于每条争用缓存行的大量有价值信息。这是输出中最重要的表。我这里只展示三条缓存行以保持博客简洁。内容如下。

    \* 第 71 和 72 行是每条缓存行中发生情况的列标题。
    \* 第 76 行显示每条缓存行的 HITM 与 store 活动——先是 load 与 store 活动计数，然后是缓存行虚拟数据地址。
    \* 然后是数据地址列。第 76 行显示缓存行的虚拟地址。
       下面每一行表示这些访问发生的缓存行内偏移。
    \* 下一列显示 pid，和/或如果你为输出选择了线程 id (tid)。
    \* 接着是指令指针代码地址。
    \* 接下来是三列显示平均加载延迟。我总是在这里查找长延迟平均值，这是争用对该缓存行有多痛苦的信号。
   \* “cpu cnt” 列显示采样来自多少不同的 cpu。
   \* 然后是函数名、二进制对象名、源文件与行号。
   \* 最后一列显示对每个节点，采样来自哪些具体 cpu。

```
67  =================================================
68        Shared Cache Line Distribution Pareto
69  =================================================
70  #
71  #        ----- HITM -----  -- Store Refs --        Data address                               ---------- cycles ----------       cpu                                     Shared
72  #   Num      Rmt      Lcl   L1 Hit  L1 Miss              Offset      Pid        Code address  rmt hitm  lcl hitm      load       cnt               Symbol                Object                  Source:Line  Node{cpu list}
73  # .....  .......  .......  .......  .......  ..................  .......  ..................  ........  ........  ........  ........  ...................  ....................  ...........................  ....
74  #
75    -------------------------------------------------------------
76        0     9834     2269   109036      468            0x602180
77    -------------------------------------------------------------
78            65.51%   55.88%   75.20%    0.00%                 0x0    14604            0x400b4f     27161     26039     26017         9  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:144   0{0-1,4}  1{24-25,120}  2{48,54}  3{169}
79             0.41%    0.35%    0.00%    0.00%                 0x0    14604            0x400b56     18088     12601     26671         9  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:145   0{0-1,4}  1{24-25,120}  2{48,54}  3{169}
80             0.00%    0.00%   24.80%  100.00%                 0x0    14604            0x400b61         0         0         0         9  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:145   0{0-1,4}  1{24-25,120}  2{48,54}  3{169}
81             7.50%    9.92%    0.00%    0.00%                0x20    14604            0x400ba7      2470      1729      1897         2  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:154   1{122}  2{144}
82            17.61%   20.89%    0.00%    0.00%                0x28    14604            0x400bc1      2294      1575      1649         2  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:158   2{53}  3{170}
83             8.97%   12.96%    0.00%    0.00%                0x30    14604            0x400bdb      2325      1897      1828         2  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:162   0{96}  3{171}

84    -------------------------------------------------------------
85        1     2832     1119        0        0            0x602100
86    -------------------------------------------------------------
87            29.13%   36.19%    0.00%    0.00%                0x20    14604            0x400bb3      1964      1230      1788         2  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:155   1{122}  2{144}
88            43.68%   34.41%    0.00%    0.00%                0x28    14604            0x400bcd      2274      1566      1793         2  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:159   2{53}  3{170}
89            27.19%   29.40%    0.00%    0.00%                0x30    14604            0x400be7      2045      1247      2011         2  [.] read_write_func  no_false_sharing.exe  false_sharing_example.c:163   0{96}  3{171}

90    -------------------------------------------------------------
91        2       12        3      161        0  0xffff883ffb6a7e80
92    -------------------------------------------------------------
93            58.33%  100.00%    0.00%    0.00%                 0x0    14604  0xffffffff810cf16d      1380       941      1229         9  [k] task_tick_fair              [kernel.kallsyms]  atomic64_64.h:21   0{0,4,96}  1{25,120,122}  2{53}  3{170-171}
94            16.67%    0.00%   98.76%    0.00%                 0x0    14604  0xffffffff810c9379      1794         0       625        13  [k] update_cfs_rq_blocked_load  [kernel.kallsyms]  atomic64_64.h:45   0{1,4,96}  1{25,120,122}  2{48,53-54,144}  3{169-171}
95            16.67%    0.00%    0.00%    0.00%                 0x0    14604  0xffffffff810ce098      1382         0       867        12  [k] update_cfs_shares           [kernel.kallsyms]  atomic64_64.h:21   0{1,4,96}  1{25,120,122}  2{53-54,144}  3{169-171}
96             8.33%    0.00%    0.00%    0.00%                 0x8    14604  0xffffffff810cf18c      2560         0       679         8  [k] task_tick_fair              [kernel.kallsyms]  atomic.h:26        0{4,96}  1{24-25,120,122}  2{54}  3{170}
97             0.00%    0.00%    1.24%    0.00%                 0x8    14604  0xffffffff810cf14f         0         0         0         2  [k] task_tick_fair              [kernel.kallsyms]  atomic.h:50        2{48,53}
```

#### 我经常如何使用 “perf c2c”

以下是我最常用的标志。

```
   perf c2c record -F 60000 -a --all-user sleep 5
   perf c2c record -F 60000 -a --all-user sleep 3     // or to sample for a shorter time.
   perf c2c record -F 60000 -a --all-kernel sleep 3   // or to only gather kernel samples.
   perf c2c record -F 60000 -a -u --ldlat 50 sleep 3  // or to collect only loads >= 50 cycles of load latency (30 is the ldlat default).
```

要生成报告文件，你可以使用图形化 tui 报告或将输出发送到 stdout：

```
 perf report -NN -c pid,iaddr                 // to use the tui interactive report
 perf report -NN -c pid,iaddr --stdio         // or to send the output to stdout
 perf report -NN -d lcl -c pid,iaddr --stdio  // or to sort on local hitms
```

默认情况下，符号名被截断为固定宽度——为了可读性。
你可以使用 “–full-symbols” 标志在输出中获取完整符号名。
例如：

```
 perf c2c report -NN -c pid,iaddr --full-symbols --stdio
```

#### 查找这些缓存行的调用者：

有时知道调用者是谁很有价值。以下是如何获取调用图信息。
我从不在一开始就生成调用图信息，因为它发出太多数据，使判断是否存在伪共享问题以及存在于何处变得非常困难。我先在没有调用图的情况下找到问题，然后如果需要再带调用图重新运行。

```
perf c2c record --call-graph dwarf,8192 -F 60000 -a --all-user sleep 5
perf c2c report -NN -g --call-graph -c pid,iaddr --stdio
```

#### 提高 perf 的采样率有帮助吗？

我有时会用 “-F 60000” 或 “-F 80000” 提高 perf 采样率。
没有必须这样做的要求，但这是在更短时间内获得更丰富采样集合的好方法。如果你这样做，用以下两条 echo 命令提高内核的 perf 采样率会有帮助。（参见 dmesg 中 “perf interrupt took too long …” 采样降低条目）。

```
 echo    500 > /proc/sys/kernel/perf_cpu_time_max_percent
 echo 100000 > /proc/sys/kernel/perf_event_max_sample_rate
 <then do your "perf c2c record" here>
 echo     50 > /proc/sys/kernel/perf_cpu_time_max_percent
```

#### 当 perf 被过多采样淹没时该怎么办：

在较大系统上运行时（例如 4、8 或 16 路系统），采样可能如此之多，以致 perf 工具会消耗大量 cpu 时间，且 perf.data 文件大小显著增长。
一些有帮助的技巧包括：
\- 将 ldlat 从默认的 30 提高到 50。这让 perf 可以跳过更快的不感兴趣的 load。
\- 降低采样率。
\- 缩短 “perf record” 窗口期间的 sleep 时间。例如，从 “sleep 5” 到 “sleep 3”。

#### 我在众多应用上使用 C2C 学到了什么：

看任何性能工具输出时，常会问“这些数据都意味着什么？”。
以下是我学到的一些东西。希望它们有帮助。

    \* 我倾向于运行 “perf c2c” 3、5 或 10 秒。运行更久可能让你
       从看到并发伪共享变为看到在时间上分离的缓存行访问。
    \* 如果你对内核采样不感兴趣，通过指定 –all—user 会在你的程序中获得更好的采样。
       相反，当关注内核时，指定 –all-kernel 有用。
    \* 在高 cpu 计数的繁忙系统上，例如 >148 个 cpu，将 –ldlat 设为更高值
       （如 50 甚至 70）可能使 perf 生成更丰富的 C2C 采样。
    \* 看顶部的 Trace Event 表，特别是 “LLC Misses to Remote cache HITM”
       数字。如果它不接近零，则可能有值得解决的伪共享。
    \* 大多数时候，Shared Cache Line Distribution Pareto 表中前一、二或三条缓存行
       是应关注的。
    \* 不过，有时你会看到来自多个线程的相同代码导致“不那么热”的
       争用，但你会在不同数据地址的多条缓存行上看到它。
       即使其中任何一条单独不那么热，修复它们往往是
       胜利，因为收益分布在许多缓存行上。这也会发生在
       执行相同代码访问共享内存的不同进程上。
    \* 在 Shared Cache Line Distribution Pareto 表中，如果你看到长的平均加载延迟，
       这往往表明伪共享争用很重并在损害性能。
    \* 然后查看这些访问的采样来自哪些节点和 cpu
       往往可以成为对你的进程或内存做 numa 绑定的有价值指南。

对于使用共享内存的进程，它们可能使用不同的虚拟地址，
都指向（并争用）同一共享内存位置。它们会在 Pareto 表中显示
为不同的缓存行，但实际上它们是同一缓存行。
这些可能难以发现。我通常通过先查看是否在使用共享内存，然后查找每条缓存行所提供信息中的相似模式来发现这些。

最后，Shared Cache Line Distribution Pareto 表也可以为任何
对齐不良的热数据提供很好的洞察。
例如：
    \* 很容易发现需要放入自己缓存行的重度修改变量。
       这将使它们争用更少（并运行更快），并帮助访问
       共享其缓存行的其他变量不被拖慢。
    \* 很容易发现未对齐并溢出到多条缓存行的热锁或互斥量。
    \* 很容易发现可以分组到自己缓存行中的“主要为读”变量。

#### 原始采样可能有帮助。

我经常发现查看 perf.data 文件（由 “perf c2c record” 生成）中包含的原始指令采样很有价值。你可以使用 “perf script” 获取这些原始采样。参见 man perf-script。输出可能晦涩，但你可以按 load weight（第 5 列）排序，查看哪些 load 受伪共享争用影响最大、执行时间最长。

#### c2c 功能自 Linux 4.2 内核起在上游 perf 中可用。

#### 最后，这是集体努力。

虽然 Don Zickus、Dick Fowles 和 Joe Mario 一起实现了它，我们从 Arnaldo Carvalho de Melo、Stephane Eranian、Jiri Olsa 和 Andi Kleen 那里得到了很多早期帮助。
此外 Jiri 最近深度参与将 c2c 功能集成到 perf 中。
非常感谢你们所有人帮助把这一切拼在一起！
