Graviton 性能 Runbook 目录

有时，性能不如预期是硬件而不是代码的问题。这在 on-CPU 剖面里表现为：Graviton 上每个函数都略慢一些、消耗的 CPU 时间更多，但找不到明显的热点函数。如果是这种情况，测量硬件的运行状况能提供线索。要做到这一点，需要统计 CPU 中的特殊事件，了解 CPU 的哪个部件拖慢了代码的执行。

现代服务器 CPU，无论来自 Intel、AMD 还是 AWS，除了以高频率运行之外，都在试图通过以下 4 项基本操作在固定时间内执行尽可能多的指令：

  * 用多个步骤执行指令（流水线，pipelining）
  * 并行执行指令（乱序执行，out-of-order execution）
  * 预测接下来需要哪些指令（推测执行，speculation）
  * 预测哪些 DRAM 中的数据应当缓存到处理器附近（缓存，caching）

现代 CPU 上的 PMU（Performance Monitoring Unit，性能监控单元）拥有可编程计数器，能为一系列事件计数，给出这 4 项基本操作各方面表现如何的统计。当 CPU 的某个方面成为瓶颈时，例如缓存开始存错值，CPU 执行指令会变慢，因为它被迫去主存读取正确的值，而主存比缓存慢很多倍。

今天的服务器 CPU 有数百个事件可监控，远多于现代 CPU 的 4 项基本支柱。这是因为有数百个部件协同工作，现代 CPU 才能快速执行指令。下面这份指南描述应当用 PMU 计数的主要事件，并解释它们的含义，以便对观察到的性能问题做第一层的根因分析。

## 如何收集 PMU 计数器

并非所有实例规格都支持 PMU 事件采集。通常，拥有整颗独享 socket 的实例规格可以完全访问所有 PMU 事件；较新一代的较小规格有一组缩减后的事件，足以满足大多数剖析需求；对更早的几代，较小的实例规格可能完全不支持 PMU 事件采集。下表列出这些细节：

|实例族 |  完全支持 PMU 事件的规格 | 较小规格上的基础支持
|------|------------|------|
|*9g   | 12xlarge, 24xlarge, 48xlarge   | 是  |
|*8a   | 24xlarge, 48xlarge   | 是  |
|*8i   | 48xlarge   | 是  |
|*8g   | 24xlarge, 48xlarge   | 是  |
|*7a   | 24xlarge, 48xlarge   | 是  |
|*7g   | 16xlarge   | 是  |
|*7i   | 24xlarge, 48xlarge   | 是  |
|*6a   | 24xlarge, 48xlarge   | 否   |
|*6g   | 16xlarge   | 是  |
|*6i   | 16xlarge, 32xlarge   | 否   |
|*5    | c5.9xlarge, *5.12xlarge | 否


要测量标准的 CPU PMU 事件，请这样做：

1. 预留被测系统（SUT）实例，比如一台 m6g.16xl 和一台 c5.12xl，以获得对所有事件的访问权
2. 把内存和 vCPU 削减到你需要的规模，用来代表你目标中的实例规格
  ```bash
  # Cut memory down to the required size
  %> ssh <username>@<instance-ip>
  %> cd ~/aws-graviton-getting-started/perfrunbook/utilities/
  %> sudo ./configure_mem_size.sh <size in GB>
  %> sudo reboot now
    
  # Cut down vCPUs needed to the required size on x86
  %> sudo ./configure_vcpus.sh <# vcpus> threads
  # Cut down vCPUs needed on Graviton
  %> sudo ./configure_vcpus.sh <# vcpus> cores
  ```
3. 如果你安装了 [APerf](https://github.com/aws/aperf)，把 `/proc/sys/kernel/perf_event_paranoid` 设为 -1（或执行 `sudo sysctl -w kernel.perf_event_paranoid=-1`），默认情况下 `aperf record` 会采集本指南提到的所有 PMU 事件（如果实例类型支持的话）。在 APerf 报告里，查看 PMU Events 页面上的所有 PMU 指标：
   ![pmu events](articles/a75/images/a75-001.png)
   
   如果你不用 [APerf](https://github.com/aws/aperf)，按接下来的两步采集 PMU 事件。
4. 用我们的辅助脚本测量单个硬件事件或有用的比值（例如指令提交事件数除以周期数得到每周期指令吞吐）。它会画出事件计数随时间变化的时序曲线，并给出几何平均值与分位数统计。
  ```bash
  # In terminal 1
  %> <start load generator or benchmark>
    
  # In terminal 2
  %> cd ~/aws-graviton-getting-started/perfrunbook/utilities
  # AMD (5a, 6a and 7a) instances not supported currently.
  %> sudo ./measure_and_plot_basic_pmu_counters.py --stat ipc
    
  # Example Output
  1.6 ++-----------------------+------------------------+------------------------+-----------------------+------------------------+-----------------------++
       +                        +                        +                        +                       +                        +                        +
       |                                                                                           *                                                        |
  1.55 ++                                           *           *                                 **                                  *                    ++
       |         *                                 * *         * *               **              * *              *                 ***                     |
       |        **      *                ******    * *  **     *  *     *    **** *     **      *  *             * *             ***   *                    |
       | ***   *  *    * *   ***  *    **         *   **  *  **   *   ** * **     *   **  *     *   *     ***** *   *       ** **      *                    |
   1.5 ++*  ***   *    *  * *    * *  *        ***         **      ***    *       *   *    *** *    *     *    *     *      * *        *     ***    **     ++
       |*         *   *    *    *   * *                                            *  *        *    *    *            *    *            *    *  **** *      |
       |*          ***               *                                             * *        *     *    *            *    *            *    *       *      |
  1.45 +*          *                                                               * *              *   *              *   *            *    *       *     ++
       *                                                                           * *              *   *               * *              *  *        *      |
       *                                                                           * *              *   *               * *              *  *        *      |
   1.4 ++                                                                          * *              *  *                 *               *  *         *    ++
       |                                                                            **               * *                 *                * *         *     |
       |                                                                            *                **                                   * *         *     |
  1.35 ++                                                                           *                **                                   * *         *    ++
       |                                                                            *                *                                    **          *     |
       |                                                                                                                                   *          *     |
       |                                                                                                                                   *          *     |
   1.3 ++                                                                                                                                             *    ++
       |                                                                                                                                              *     |
       |                                                                                                                                              *     |
  1.25 ++                                                                                                                                             *    ++
       |                                                                                                                                              *     |
       |                                                                                                                                               *    |
   1.2 ++                                                                                                                                              *   ++
       |                                                                                                                                               *    |
       |                                                                                                                                               *    |
       |                                                                                                                                               *    |
  1.15 ++                                                                                                                                              *   ++
       |                                                                                                                                                    |
       +                        +                        +                        +                       +                        +                        +
   1.1 ++-----------------------+------------------------+------------------------+-----------------------+------------------------+-----------------------++
       0                        10                       20                       30                      40                       50                       60
                                                           gmean:   1.50 p50:   1.50 p90:   1.50 p99:   1.61
  ```
5. 如果你不需要时序视图，也可以用我们的聚合 PMU 测量脚本一次性测出所有相关比值。它最后会打印一张测得的 PMU 比值表，支持同样的事件。
  ```bash
  # In terminal 1
  %> <start load generator or benchmark>
    
  # In terminal 2
  %> cd ~/aws-graviton-getting-started/perfrunbook/utilities
  # AMD (5a, 6a, and 7a) instances not supported currently.
  %> sudo ./measure_aggregated_pmu_stats.py --timeout 300
|Ratio               |   geomean|       p10|       p50|       p90|       p95|       p99|     p99.9|      p100|
|ipc                 |      1.81|      1.72|      1.81|      1.90|      1.93|      1.95|      1.95|      1.95|
|branch-mpki         |      0.01|      0.01|      0.01|      0.01|      0.01|      0.02|      0.02|      0.02|
|code_sparsity       |      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|
|data-l1-mpki        |     11.24|     10.48|     11.25|     12.05|     12.21|     12.62|     12.62|     12.62|
|inst-l1-mpki        |      0.08|      0.07|      0.08|      0.09|      0.10|      0.15|      0.15|      0.15|
|l2-ifetch-mpki      |      0.06|      0.05|      0.06|      0.06|      0.07|      0.12|      0.12|      0.12|
|l2-mpki             |      0.71|      0.66|      0.70|      0.76|      0.77|      1.03|      1.03|      1.03|
|l3-mpki             |      0.49|      0.42|      0.49|      0.55|      0.63|      0.67|      0.67|      0.67|
|stall_frontend_pkc  |      1.97|      1.61|      1.90|      2.49|      2.68|      5.28|      5.28|      5.28|
|stall_backend_pkc   |    425.00|    414.64|    424.81|    433.63|    435.82|    441.57|    441.57|    441.57|
|inst-tlb-mpki       |      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|
|inst-tlb-tw-pki     |      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|
|data-tlb-mpki       |      1.49|      1.23|      1.55|      1.65|      1.66|      1.78|      1.78|      1.78|
|data-tlb-tw-pki     |      0.00|      0.00|      0.00|      0.01|      0.01|      0.01|      0.01|      0.01|
|inst-neon-pkc       |      0.31|      0.30|      0.30|      0.31|      0.31|      0.40|      0.40|      0.40|
|inst-scalar-fp-pkc  |      2.43|      2.37|      2.44|      2.49|      2.51|      2.52|      2.52|      2.52|
|stall_backend_mem_pkc|     90.73|     83.97|     90.71|     97.67|     97.98|    100.98|    100.98|    100.98|
|inst-sve-pkc        |    419.00|    409.92|    419.83|    426.79|    430.73|    433.08|    433.08|    433.08|
|inst-sve-empty-pkc  |      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|      0.00|
|inst-sve-full-pkc   |    180.89|    176.99|    181.24|    184.31|    185.91|    187.16|    187.16|    187.16|
|inst-sve-partial-pkc|      2.39|      2.27|      2.38|      2.50|      2.53|      2.58|      2.58|      2.58|
|flop-sve-pkc        |   1809.47|   1768.84|   1813.91|   1842.77|   1860.45|   1871.86|   1871.86|   1871.86|
|flop-nonsve-pkc     |      2.48|      2.41|      2.48|      2.54|      2.56|      2.57|      2.57|      2.57|
  ```

## 自上而下调试硬件性能的方法

这份检查清单描述自上而下（top-down）的方法：调试硬件是否表现不佳、是哪个部件表现不佳。清单列出了辅助脚本中包含的、需要检查的事件比值。所有比值要么是每 1000 条指令的未命中数（misses-per-1000(kilo)-instruction），要么是每 1000 个周期的数量。这份清单用来帮助判断硬件变慢是来自处理器的前端还是后端，以及具体是哪个部件。处理器前端负责取指和供给指令；后端负责尽快执行前端提供的指令。任一部分出现瓶颈都会造成停顿、性能下降。确定瓶颈可能在哪里之后，可以转到 第 6 节 阅读缓解问题的优化建议。

1. 先测量各实例规格的 `ipc`（每周期指令数）。IPC 越高越好。Graviton 上的 `ipc` 比 x86 低，说明_确实_存在性能问题。此时继续采集前端和后端停顿指标，尝试定位较低 IPC 的瓶颈来自哪里。
2. 接着测量 `stall_frontend_pkc` 和 `stall_backend_pkc`（pkc = 每千周期），看哪个更高。前端停顿更高，说明 CPU 中负责预测和获取下一条待执行指令的部件在造成变慢。后端停顿更高，说明执行指令、从内存读数据的机制在造成变慢。

### 下钻前端停顿

前端停顿常见于 CPU 无法取到正确的指令：要么它推测了错误的分支目标，要么在等从内存取指令时卡住。下面是判断是否属于这种情况的步骤。

1. 测量 `branch-mpki`，它表示有多少次分支预测错误、从而取错了下一步要执行的指令。每次 CPU 预测错误，都要冲刷当前正在处理的那批指令，然后从正确的位置重新取指。`branch-mpki` 平均值 >10 表示分支预测逻辑在成为处理器瓶颈。
2. 测量 `inst-l1-mpki`。值 >20 表示工作集的代码足迹很大，正在溢出处理器上最快的缓存，可能构成瓶颈。
3. 测量 `inst-tlb-mpki`。值 >0 表示 CPU 在取指前必须额外停顿，把指令的虚拟地址翻译成物理地址，说明足迹太大。
4. 测量 `inst-tlb-tw-pki`。值 >0 表示指令足迹可能太大。
5. 测量 `code-sparsity`。数值 >0.5 表示 CPU 执行的代码非常稀疏。这个计数器只在 Graviton 16xlarge 或 metal 实例上可用。如果被测负载的这个数值 >0.5，请看为大型指令足迹做优化。
6. 如果根因确实是前端停顿，就需要缩小指令足迹，转到 第 6 节 查看如何为你的应用减少前端停顿的建议。

### 下钻后端停顿

后端停顿发生在 CPU 因为某种计算资源已耗尽而无法继续推进指令执行时。这通常是因为没有足够资源并行执行足够多的内存操作：数据集很大，当前的内存请求仍在等待响应。这份清单说明如何收集核心对数据集的缓存做得如何，以及判断后端是否因此停顿。

1. 测量 `data-l1-mpki`。若该数 >20，表示工作集的数据足迹可能有问题。
2. 测量 `l2-mpki`。若该数 >10，表示工作集的数据足迹可能有问题。
3. 测量 `l3-mpki`。若该数 >10，表示工作集数据放不进 L3，数据引用要靠 DRAM 来服务。l3-mpki 也反映应用的 DRAM 带宽需求：数值越高，消耗的 DRAM 带宽越多。如果你的实例与多个邻居共置、它们在也消耗可观的 DRAM 带宽，这可能成为问题。
4. 测量 `data-tlb-mpki`。数值 >0 表示 CPU 在把 load/store 指令的虚拟地址翻译成 DRAM 能理解的物理地址、再把 load/store 发往内存系统之前，必须额外停顿。TLB（translation lookaside buffer）是一种缓存，保存着最近的虚拟地址到物理地址的翻译。
5. 测量 `data-tlb-tw-pki`。数值 >0 表示 CPU 在把 load/store 指令的虚拟地址翻译成 DRAM 能理解的物理地址、发往内存系统之前必须额外停顿。这种情况下停顿是因为 CPU 必须遍历操作系统建立的页表，这在应用请求的那次内存引用能执行之前会引入**额外的内存引用**。
6. 如果问题在于缓存系统和内存系统导致的后端停顿，就需要优化数据集的大小和布局。
7. 转到 第 6 节 查看针对大数据集导致后端停顿的优化建议。

### 下钻向量化

向量化由 SVE 或 NEON 指令完成。SVE 向量化在 Graviton3（Neoverse V1）处理器上使用 256 位向量，在 Graviton4（Neoverse V2，SVE2）上使用 128 位向量；但 SVE 的可扩展特性使代码和二进制都与向量长度无关。NEON 向量化的向量长度永远是 128 位，并且没有 SVE 的谓词（predicate）特性。

对 SVE 指令，有一些指标描述有多少 SVE 指令的 SVE 谓词为空、为满、为部分填充：`inst-sve-empty-pkc`、`inst-sve-partial-pkc` 和 `inst-sve-full-pkc`。这些指标适用于所有 SVE 指令（load、store、整数和浮点运算）。`pkc` 表示这些计数器单位是“每千周期”。

一条 SVE 指令可以在 ALU 里执行多个（向量化的）浮点运算。它们由 `flop-sve-pkc` 分别计数。例如：在 Graviton 3 的 256 位向量上，一条针对 32 位浮点的 SVE `FMUL` 指令会让 `flop-sve-pkc` 加 8，因为这个操作作用于装进 256 位向量的 8 个 32 位浮点上。有些指令如 `FMA`（Fused Multiply Add，融合乘加）对向量中的每个元素执行两个浮点运算，计数器也相应增加。`flop-sve-pkc` 是在假定 SVE 谓词为满的情况下计数的。

NEON 与标量指令的浮点运算合在 `flop-nonsve-pkc` 计数器里。对一条针对 32 位浮点的 NEON `FMUL` 指令，`inst-neon-pkc` 加 1，`flop-nonsve-pkc` 加 4（即 128 位 NEON 寄存器里 32 位浮点的个数）。对一条标量 `FMUL` 指令，`flop-nonsve-pkc` 加 1。有些指令（例如融合乘加）会让该值加 2。

每 1000 个周期退休的浮点指令总数是 `inst-scalar-fp-pkc + (inst-neon-pkc + inst-sve-pkc)*<alpha>`，其中 `<alpha>` 是使用者提供的估计值：SVE 和 NEON 指令中占用浮点 ALU 而非 load、store 或整数操作的比例。这些指令执行的浮点运算总数是 `flop-nonsve-pkc + flop-sve-pkc*<beta>`，其中 `<beta>` 是使用者提供的谓词为满的频率估计。要计算这些指标的最大期望值，请查阅 ARM 软件优化指南，根据指令吞吐与操作元素大小算出每千周期的 FLOP。一段没有 load、store 或依赖、完全在 L1 缓存里对 32 位浮点做 `FMUL` 的代码，理论上用 SVE 可以观测到 16,000 的 `flop-sve-pkc`，用 NEON SIMD 可以观测到 16,000 的 `flop-nonsve-pkc`，用标量操作可以观测到 4,000 的 `flop-nonsve-pkc`。

给读 ARM 架构 PMU 事件说明的读者一个脚注：硬件上报 SVE 浮点运算时，单位是“每 128 位向量长度上的浮点运算数”；不过我们提供的聚合脚本在上报前已经按 Graviton 3 的向量宽度做了换算。

## 额外 PMU 与 PMU 事件

在 metal 实例上，所有可用的硬件 PMU 及其事件都向实例暴露，只要所用操作系统有相应驱动支持就能访问。
这些额外的 PMU 有助于诊断特定场景，但一般不如更广泛使用的 CPU PMU 适用。
这些 PMU 与事件包括：为被采样指令提供精确数据的 Statistical Profiling Extension（统计剖析扩展），以及 Graviton 实例上用来测量系统级事件（如全系统 DRAM 带宽占用）的 Coherent Mesh Network PMU。
本节会介绍这些 PMU，并附上文档和 Linux 内核支持的链接。

### 在 Graviton metal 实例上捕获 SPE 硬件事件

Graviton 上的 SPE PMU 让核心能够精确跟踪单条指令的事件，并用 Linux 的 `perf` 工具把它们记录到内存缓冲区。它从已执行的指令流中随机采样指令。它特别适合查找这些信息：总是长延迟的 load、原子变量的伪共享，或经常预测错误并导致变慢的分支。
由于 SPE 是精确的，这些信息可以归因到具体需要优化的代码行。
SPE 在 Graviton 2、3、4、5 的 metal 实例上启用。下表列出已知启用了 SPE 的 Linux 发行版与内核版本。

| Distro       | Kernel  |
|--------------|---------|
| AL2          | 5.10    |
| AL2023       | >=6.1.2 |
| Ubuntu 20.04 | >=5.15  |
| Ubuntu 22.04 | >=6.2   |
| Ubuntu 24.04 | >=6.17.0|
| Ubuntu 26.04 | >=7.0.0 |

在 Amazon Linux 2 和 2023 上，Graviton metal 实例默认可用 SPE PMU，可以通过下面的方式确认其存在：
```
# Returns the directory exists
ls /sys/devices/arm_spe_0

# or check perf list for arm_spe_0// event with
sudo perf list
```

在 Ubuntu 上启用 SPE 需要额外四步：
```
# Install the arm_spe_pmu.ko module
sudo apt install linux-modules-extra-$(uname -r)

# Add kpti=off to the kernel boot command line for Graviton2: GRUB_CMDLINE_LINUX in /etc/default/grub, to set it for all the installed kernels.
# Note, the options passed to GRUB_CMDLINE_LINUX_DEFAULT will only propagate to the default kernel and not to all the installed kernels.
# Reboot instance

sudo modprobe arm_spe_pmu

# Verify exists
ls /sys/devices/arm_spe_0

# or check perf list for arm_spe_0// event with
sudo perf list
```

SPE 可以通过 Linux 的 `perf` 使用。下面这个例子在 core 0 上系统范围地每 1000 个分支采样一次：
`perf record -C0 -c1000 -a -e arm_spe_0/branch_filter=1,ts_enable=1,pct_enable=1,pa_enable=1,jitter=1/ -- sleep 30`

处理数据可以用 `perf report` 查看热点函数、注释汇编。如果你想直接看样本，可以用 [Arm SPE Parser](https://gitlab.arm.com/telemetry-solution/telemetry-solution/-/tree/spe-parser-prototype/tools/spe-parser)。

要注意，如果采样周期短、采集时间长，SPE 会产生很大的数据量（许多 GB）。

### 捕获缓存一致性问题
`perf c2c` 命令可以用来分析多核系统中的缓存一致性问题与伪共享。它需要 Graviton metal 实例上可用的 SPE PMU。

`perf c2c record ./application`

### 在 Graviton metal 实例上捕获 Coherent Mesh Network（CMN）硬件事件

在 Graviton 上，CMN 把各个 CPU 彼此连接起来，并连接到内存控制器、I/O 子系统，还提供系统级缓存（SLC）。
它的 PMU 统计对 SLC 的请求、DRAM（内存带宽）、IO 总线请求或一致性监听（snoop）事件等。
这些指标可以用来评估应用对这类系统级资源的使用情况，以及资源是否被高效利用。
CMN 计数器只能在 Graviton metal 类型实例上、并且需要特定操作系统与内核才能访问。


|Distro      |Kernel   | Graviton2 (c6g) | Graviton3 (c7g) |  Graviton4 (c8g) | Graviton5 (m9g) |
|------------|---------|-----------------|-----------------|------------------|-----------------|
|Ubuntu-20.04| 5.15    | yes             | no              | no               | no              |
|Ubuntu-20.04| >=5.19  | yes             | yes             | no               | no              |
|Ubuntu-22.04| >=6.8.0  | yes             | yes             | yes              | no              |
|Ubuntu-24.04| >=6.17.0 | yes             | yes             | yes              | no              |
|Ubuntu-26.04| >=7.0.0 | yes             | yes             | yes              | no              |
|AL2         | 5.10    | no              | no              | no               | no              |
|AL2023      | 6.1.x   | yes             | yes             | no               | no              |
|AL2023      | 6.12.x  | yes             | yes             | yes              | no              |
|AL2023      | 6.18.x  | yes             | yes             | yes              | no              |


Ubuntu 上的一般步骤
```
sudo apt install linux-modules-extra-aws
sudo modprobe arm-cmn
ls /sys/devices/arm_cmn_0/events
```
在 AL2023/AL2 上：
```
sudo modprobe arm_cmn
ls /sys/devices/arm_cmn_0/events
```
捕获事件的示例：
```
sudo perf stat -C 0 -e /arm_cmn_0/hnf_mc_reqs/ sleep 15 #count of memory request
sudo perf stat -C 0 -e /arm_cmn_0/rnid_rxdat_flits/ sleep 15 #count AXI 'master' read requests
sudo perf stat -C 0 -e /arm_cmn_0/rnid_txdat_flits/ sleep 15 #count AXI 'master' write requests
```
关于捕获 fabric 事件的更多信息见这里：

[Graviton2 的 CMN-600 的 ARM 文档](https://developer.arm.com/documentation/100180/0302/?lang=en)

[Graviton3 的 CMN-650 的 ARM 文档](https://developer.arm.com/documentation/101481/0200/?lang=en)

[Graviton4 的 CMN-700 的 ARM 文档](https://developer.arm.com/documentation/102308/latest/?lang=en)
