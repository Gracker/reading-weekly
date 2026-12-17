# android 17 eBPF可观测增强

eBPF目录`bpfprogs /bpf`增强监控新增 4 个 eBPF 程序：

* **cyclePerUid（按 UID 统计 CPU 周期）、**
* **dmabufIter（DMA-BUF 迭代器）**
* **kernelwakelockduration（内核唤醒锁持续时间）**
* **locks（锁竞争分析）**

1) cyclePerUid

在 Android 17中，Android 引入了基于 eBPF 的高精度 CPU 周期与功耗归属框架 cyclePerUid，用于 x86 等平台上准确统计每个应用 UID 所消耗的物理 CPU 周期与实际功耗。

原理：挂载在 sched:sched_switch 跟踪点（tracepoint）。每当 CPU 进行进程上下文切换时触发，使用 bpf_perf_event_read_value 读取硬件层面的 CPU 周期计数器 (TSC - Time Stamp Counter)，存入 tsc_events 映射，然后计算出刚刚换出的进程（prev task）在本次运行期间所消耗的 CPU 周期数。

![](articles/a20/images/a20-001.png)

2) dmabufIter

Android 引入了基于 eBPF 迭代器的 DMA-BUF 统计机制 dmabufIter，用于低开销、高效率地转储内核中当前所有活跃的 DMA-BUF 分配指标，辅助应用和 Display 内存诊断。

定义为一个通用的 BPF 迭代器程序：DEFINE_BPF_PROG("iter/dmabuf", AID_ROOT, AID_SYSTEM, iter_dmabuf)，dmabufIter.c 通过 BPF CO-RE 辅助函数安全读取内核内存：使用 BPF_CORE_READ_INTO(&inode, dmabuf, file, f_inode, i_ino) 读取底层的 i-node 编号；使用 bpf_core_read(&size, sizeof(size), &dmabuf->size) 读取缓冲区容量大小。分别读取 name 与导出器名称 exp_name 指针。

**安全性设计**：利用 bpf_probe_read_kernel_str 安全拷贝 exporter 名字字符串。因为用户空间可以给 DMA-BUF 命名，可能注入换行符破坏解析。sanitize_string 函数遍历字符串，将所有的 \n 强转为空格（因为 BPF 输出是依靠换行符分隔的）。

**格式化流输出**：将 inode\nsize\nname\nexporter\n 的格式通过 BPF_SEQ_PRINTF 序列化输出给内核 seq_file 流设备。

该 BPF 程序被 AOSP 加载器加载并固定在 /sys/fs/bpf/dmabuf/prog_dmabufIter_iter_dmabuf

![](articles/a20/images/a20-002.png)

工程创新点：使用https://docs.kernel.org/bpf/bpf_iterators.html按需计算，轻量化计算。使用 BPF Iterator ( iter/dmabuf ) 替代高耗能的 /proc 及 /sys 深度文件扫描。用户空间发起 read 时，内核现场遍历底层struct dma_buf 数据，直接返回 inode、size、exporter 等精简字段，实现零拷贝与零冗余系统调用

3) kernelwakelockduration

基于 eBPF 的内核唤醒锁（Kernel Wakelock）持续时间度量机制 kernelWakelockDuration.c。该机制旨在以极低的运行时开销精确统计"内核至少持有了一个唤醒锁的累计时间"，该值最终会上报给 StatsD 用于分析系统耗电和挂起受阻问题。BPF 挂载在两个 raw tracepoint 上：wakeup_source_activate 和 wakeup_source_deactivate。

在内核中，Wakelock 激活和释放的 Tracepoint 传来的第二个参数为 state，即 CEC**(Combined Event Counter)**：

* **Lower 16 bits** (cec & MAX_IN_PROGRESS)：当前系统中处于 **Active 状态的唤醒锁计数**。

* **Upper 16 bits** (cec >> 16)：系统已完成（释放）的唤醒锁累计数量。

![](articles/a20/images/a20-003.png)

工程创新点："非阻塞时间戳差值"低开销累加器 (kernelWakelockDuration.c)，采用无锁设计，仅在唤醒锁从 0 -> 1 时执行减法，1 -> 0 时执行加法，用户空间读取时动态相加系统当前时间即可实时还原当前累加持有时间，从而实现在 BPF 高频触发的热点路径上零自旋锁、零缓存抖动。

4) locks

**Android 17 引入的用于监控内核全局锁与动态锁竞争延迟的 eBPF 诊断工具。该模块主要通过挂载内核的锁竞争跟踪点（Tracepoints），静态或动态解析锁的内存地址，计算锁的竞争耗时，并按进程和锁名称将数据聚合BPF Map 中。核心挂载点：**

- tp/lock/contention_begin：当内核线程尝试获取锁但发生阻塞（Contention）时触发。

-tp/lock/contention_end：当线程终于成功获取锁、退出等待时触发。

锁对象的识别与匹配是该模块最核心的设计。Tracepoint 仅为 BPF 提供锁的虚拟内存地址（ lock_addr ）。为了知道这是哪一个锁，BPF 程序通过bpf_lock_macros.h 函数将地址映射到具体的锁 ID：

• 全局锁（Global Locks）： 如 tasklist_lock 、 cgroup_mutex 等。通过与弱引用声明（ __weak ）的内核全局变量地址进行比较判断：

```c
 if ((uint64_t)&lock == lock_addr) return ENUM_##lock;
```

• 动态锁（Dynamic Locks）： 如与进程绑定的 mmap_lock 。通过读取当前进程的 task_struct指针，计算锁在其内部的动态偏移地址进行匹配：

```c
if ((uint64_t)&task->path == lock_addr) return ENUM_##lock;
```

如何计算：

开始阶段（Begin）：通过 bpf_get_current_task_btf() 获取当前 task_struct ；解析出锁的 ID 并映射为可读名称。 以 {pid, tid, lock_name} （类型为 bpf_lock_contention.h）为 Key，将当前时间戳（纳秒）存入 contention_start_map 。

结束阶段（End）：以相同的 Key 查找 contention_start_map 。若存在记录，计算差值 delta = now - start_time 并删除该条在途记录。 以 {pid, lock_name} （类型为 bpf_lock_contention.h）为 Key，在 contention_latency_map 中累加统计数据（数据结构为bpf_lock_contention.h）。

为了保证在多核环境下的线程安全，使用无锁原子操作 __sync_fetch_and_add 累加竞争总时长 sum 和总次数 count并用快速检测更新最大值 max 与最小值 min

工程创新点：锁对象的识别与匹配：全局锁通过弱符号解析映射和动态锁利用 BPF CO-RE 或 BTF 特性直接读取 task->mm->mmap_lock 等识别。将这两种不同生命周期的锁统一在同一个处理框架与 ID 映射机制中。

![](articles/a20/images/a20-004.png)
