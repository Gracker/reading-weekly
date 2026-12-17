# GAPP



## 通用自动并行分析器（Generic Automatic Parallel Profiler）



GAPP 是一个用于检测并行 Linux 应用中串行化瓶颈的分析器。它通过由扩展 Berkeley Packet Filter（eBPF）框架管理的内核探针，跟踪内核上下文切换事件。已在多线程与 MPI 的 C/C++ 应用上测试。

## 前置条件



1.  Linux 内核版本 >= 4.9
2.  BCC - BPF Compiler Collection [https://github.com/iovisor/bcc/blob/master/INSTALL.md](https://github.com/iovisor/bcc/blob/master/INSTALL.md)
3.  Binutils [https://www.gnu.org/software/binutils/](https://www.gnu.org/software/binutils/)
4.  应用应使用编译选项 `-fno-omit-frame-pointer`、`-fno-pie` 以及链接选项 `-no-pie` 编译。

## 如何使用 GAPP



1.  下载 GAPP

2.  切换到超级用户

    2.1. 在一个终端中运行 GAPP

3.  在另一个终端中运行待跟踪的应用

4.  用 <Ctrl-C> 终止 GAPP。若在按下 <Ctrl-C> 时缓冲区中仍有样本，可能不会立即得到结果。你需要等待所有样本处理完毕。

## 运行与定制 GAPP



GAPP 允许通过多个命令行参数定制其执行。

1.  查看提供的选项：

    python GAPP\_thread\_process.py -h

    usage: GAPP\_thread\_process.py \[-h\] -x \[-t \] \[-f \] \[-d \] \[-b \] \[--threads\_only\] \[--process\_only\] \[--trace\_lib\]

2.  必选参数：

    \-x - 待分析可执行文件的绝对路径。

3.  可选参数：

    \-h, --help - 显示此帮助信息并退出

    \-t - 触发栈跟踪的活跃线程数阈值。默认 = 总线程数/2

    \-f - 采样频率（Hz）。默认 = 333Hz（相当于 3 ms）

    \-d - 栈展开的最大栈深度。默认 = 10

    \-b - 为环形缓冲区分配的页数（应为 2 的幂），默认 = 64。

    \--threads\_only - 仅跟踪线程

    \--process\_only - 仅跟踪进程

    \--trace\_lib - 在跟踪中包含库路径

    \--kernel\_stack - 显示关键路径的内核栈跟踪

可选参数说明

1.  \-t：阈值——开始分析时的活跃线程数。阈值默认值为 'n/2'，其中 'n' 为总线程数。例如，若应用创建 16 个线程，则默认仅在执行期间活跃线程数 ≤ 8 时进行跟踪。

    可用 `-t` 开关指定阈值的绝对值。例如，若希望找到以 4 个或更少线程执行的代码段，可运行：python GAPP.py -x /a/b/foo -t 4

2.  \--process\_only：仅跟踪应用中的进程（忽略线程）

3.  \--threads\_only：仅跟踪应用中的线程（忽略进程）

4.  \--trace-lib：包含由动态共享库触发的栈跟踪（仅当库以帧指针编译时才能得到完整栈跟踪）

5.  \--kernel\_stack：显示关键路径的内核栈跟踪。这有助于识别由硬件事件引起的瓶颈。

例如，

python GAPP.py -x /home/myHome/foo -f 999 -d 20 --threads-only --trace-lib

将仅分析 `/home/myHome/foo` 中的线程，采样频率约 1 ms，并打印深度最多 20 的栈跟踪，包括来自动态库的。

## GAPP 对输入参数的敏感性



本节基于在选定应用上的实验，评估 GAPP 对不同输入参数值的行为。

**1. 阈值 - N\_min**

在所做实验中，阈值 N\_min 设为 n/2，其中 n 为应用中的总线程数。当阈值降为 n/4 时，关键栈跟踪数量减少。但对所评估应用，关键函数与代码行保持相同。更低的 N\_min 能更准确地定位更“极端”的瓶颈，但可能错过并行度损失较温和的情况。

我们发现，较小的 Nmin 往往能很好地识别由锁等同步原语引起的瓶颈。

**2. 采样周期**

实验中采样探针周期设为 Δt = 3ms。选择该值是因为它约为平均时间片时长的一半，平均而言每个时间片大约会有两个额外采样探针点。将 Δt 降到 1 ms 并未使识别出的瓶颈位置发生可观察变化，但增加了瓶颈函数与代码行的出现频率，使其更显眼。这种变化在生成有限数量栈跟踪的应用上更明显。Δt = 1 ms 时，平均开销仅略有上升：从 4% 到 5%。

在更低采样率 10 msec 时，尽管关键函数与代码行保持相同，有时瓶颈函数的排序会变化，因为来自较小函数的样本更少。

**3. 环形缓冲区大小** eBPF 将环形缓冲区默认大小设为 8 页。在采样周期 Δt = 3ms 时，三个应用——Dedup、Facesim 与 Streamcluster——导致环形缓冲区溢出。为防止溢出，这三个应用的缓冲区大小分别需增至 256、16 与 4096 页。这使 GAPP 的内存占用分别增至 372 MB、118 MB 与 2.8 GB。不过，即使有样本丢失，结果仍与增大缓冲区后生成的结果相同。这是因为样本仅从瓶颈生成，瓶颈越频繁/越长，生成的样本越多。

为限制内存占用，我们将缓冲区大小设为 64 页，对 Streamcluster 最大内存开销为 782MB。不过该参数（应为 2 的幂）也可由用户通过命令行参数 -d 配置。
