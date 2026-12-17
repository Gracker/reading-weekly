# TLB Shootdowns：如何威慑或解除它们

# TLB Shootdowns: How To Deter or Disarm Them

-   [Mark Dawson, Jr.](https://www.jabperf.com/author/j4bp3rf2021/)
-   [October 17, 2021](https://www.jabperf.com/2021/10/17/)
-   4:00 pm

![TLB Shootdowns](articles/a59/images/a59-001.webp)

预计阅读时间：10 分钟

本月标志着 Earps 与 Cowboys 之间“O.K. Corral 枪战”140 周年。传说这场冲突始于亡命之徒违反市内必须上缴火器的城市条例。执法官 Virgil Earp、他的兄弟们以及 Doc Holiday 上前解除他们的武装。那次命运的会面以一场致命的 30 秒枪战告终，此后被印刷品、电影和电视纪念。类似地，我们也规定平台必须遵守的条例。一条要求对我们的应用低到零系统干扰的条例。然而，尽管有明确命令，平台枪战仍会发生。被称为 *TLB Shootdowns*，这些二进制暴力的爆发对[多线程应用延迟构成重大风险](https://www.jabperf.com/game-of-low-latency/)。在本文中，我将演示威慑与解除武装的方法，它们应能比 Tombstone 那场臭名昭著的遭遇更和平地解决对抗。

## 目录

-   
-   
    -   
    -   
-   
    -   
    -   
    -   
    -   
-   
-   
-   

## **什么是 TLB Shootdowns？**

每核单元称为 [Translation Lookaside Buffers (TLB)](https://wiki.osdev.org/TLB)，缓存最近的虚拟 → 物理内存页转换。因此，它们通过限制为完成转换而遍历内存中 [3–5 级内核页表](https://www.jabperf.com/5-level-vs-4-level-page-tables-does-it-matter/) 的需要，降低内存引用延迟。虽然这听起来类似于每核 L1/L2 缓存提供的好处，但有一个重要区别：基于硬件的[缓存一致性协议](https://en.wikipedia.org/wiki/Cache_coherency_protocols_\(examples\))（例如 MESIF、MOESI 等）维护 L1/L2 一致性。但对 TLB 一致性维护不存在此类硬件支持；因此，这一责任落在内核自身。Linux 内核通过称为 *TLB Shootdowns* 的处理器间中断（inter-processor interrupts, IPIs）履行这一角色。

## **TLB Shootdowns 的来源**

在多线程应用中，进程线程共享同一地址空间。因此，内核必须把某些类型的地址空间变更传达给运行这些线程中任何一个的任何核的 TLB。1)Linux 过去在进程 `mm_struct` 的 *[cpu_vm_mask_var](https://elixir.bootlin.com/linux/v4.18.20/source/include/linux/mm_types.h#L420)* 成员中跟踪感兴趣核的列表，但这一跟踪方法似乎在 v4.19 有所改变。诸如 *munmap*、*mprotect* 和 *madvise* 的 syscalls 造成这些类型的变更。尽管开发者可以在代码中避免显式使用这些 syscalls，TLB Shootdowns 仍可能从其他来源爆发。

### *真实世界例子*

几年前在前雇主，我们计划把交易基础设施从 CentOS 6.8 升级到 CentOS 7。本质上，这涉及从 v2.6 到 v3 的内核升级。在 R&D 实验室，我们旗舰算法交易应用突然开始出现数十到数百微秒的零星延迟尖峰！初步调查在 */proc/interrupts* 中发现类似这样的情况：

```
           CPU0       CPU1       CPU2       CPU3       CPU4       CPU5       CPU6       CPU7

 45:          0          0          0          0          0          0          0          0   PCI-MSI-edge      eth0
 46:     192342          0          0          0          0          0          0          0   PCI-MSI-edge      ahci
 47:         14          0          0          0          0          0          0          0   PCI-MSI-edge      mei

NMI:          0          0          0          0          0          0          0          0   Non-maskable interrupts
LOC:     552219    1010298    2272333    3179890    1445484    1226202    1800191    1894825   Local timer interrupts
SPU:          0          0          0          0          0          0          0          0   Spurious interrupts

IWI:          0          0          0          0          0          0          0          0   IRQ work interrupts
RTR:          7          0          0          0          0          0          0          0   APIC ICR read retries
RES:      18708       9550        771        528        129        170        151        139   Rescheduling interrupts
CAL:        711        934       1312       1261       1446       1411       1433       1432   Function call interrupts
TLB:       4493       6108      73789       5014       1788       2327       1967        914   TLB shootdowns
```

注意我们延迟关键线程所在的 CPU2 与其他核之间 TLB Shootdowns 数量级的差异。对 *native_flush_tlb_others()*（TLB Shootdowns 背后的内核函数）的栈跟踪揭示了来自 *task_numa_work()* 的频繁调用。这一线索暴露罪魁祸首是 v3 内核新特性 *[Auto NUMA Balancing](https://documentation.suse.com/sles/15-SP1/html/SLES-all/cha-tuning-numactl.html)*，它定期摆弄进程地址空间映射。其运行时拨弄产生成批 TLB Shootdowns。幸运的是，一个简单的 *sysctl -w numa_balancing=0* 就和平解除了它。

### *其他来源*

但这不是 TLB Shootdowns 的唯一来源。其他包括 [Transparent Huge Pages](https://www.kernel.org/doc/html/latest/admin-guide/mm/transhuge.html)、[memory compaction](https://lwn.net/Articles/368869/)、[page migration](https://www.kernel.org/doc/html/latest/vm/page_migration.html)，以及 [page cache writeback](https://www.kernel.org/doc/html/latest/filesystems/vfs.html?highlight=writeback#the-address-space-object)。通用内存分配器库如 *ptmalloc2*，以及 Java 等流行语言的垃圾收集器是其他例子。

但 TLB Shootdowns 的延迟含义是什么，什么因素影响影响的量级？

## **TLB Shootdowns 的影响**

为更好把握 TLB Shootdown 影响，让我们更详细地分解它如何工作。如前所述，内核使用 IPIs 做 shootdowns。所以，举例说，你在多线程应用的一个线程中执行了 *mprotect()*。内核中发生的是：

1.  内核调用 *native_flush_tlb_others()*
2.  它用必须刷新的地址空间部分信息填写 *flush_tlb_info* 结构体，把该结构体设为 *flush_tlb_func()* 回调函数的参数，然后用 cpu mask、前述回调函数和该结构体作为函数参数调用 *smp_call_function_many()*
3.  *smp_call_function_many()* 然后使用 *llist_add_batch()* 把该回调函数与结构体追加到所提供 cpumask 中每个核的每 cpu “call_single_function” 链表
4.  内核然后在 *\_\_x2apic_send_IPI_mask()* 的 “for 循环” 中向前述 cpumask 中的每个核发送 IPIs
5.  每个收到 IPI 的核在中断模式下执行其 “call_single_function” 队列中的 *flush_tlb_func()* 回调，清除其中指定的 TLB 项
6.  向 cpumask 中每个核发起 IPIs 的核然后在另一个 “for 循环” 中等待每个核完成其回调例程
7.  一旦所有核完成其 *flush_tlb_func()* 回调，发起核终于可以返回用户态执行

### 延迟含义

从上述 7 步描述，我们更好理解延迟关键的卡点。它们包括：

-   *flush_tlb_info* 结构体中描述的要执行的刷新量
-   决定 *\_\_x2apic_send_IPI_mask()* 中循环次数的 cpumask 中的核数
-   每个接收核在收到 IPI 执行 ISR 时从 ring 3 到 ring 0 的转换
-   最糟糕的是，发送核在继续前等待所有接收核的完成 ACK2)如果某些核在收到 IPI 期间暂时禁用了中断，等待可能更长。

让我们考虑一个微基准，在扩展线程数时衡量其延迟影响。

### 示例微基准

我改编了 Stijn Schilderman 的[微基准](https://github.com/StijnSchildermans/tlb_shootdown_mitigation/blob/master/system_test_program/madv.c)，它循环调用 *madvise()* 1,000,000 次，线程数可变。我对他源码的更新包括：

-   添加 “thread count” 命令行参数
-   [把每个线程钉到自己的核](https://www.jabperf.com/cpu-affinity-because-even-a-single-chip-is-nonuniform/)
-   用屏障跨线程同步循环
-   计时每个线程的循环

```
pthread_barrier_t barrier;

void* madv(void* mem)
{
  pthread_barrier_wait(&barrier);

  std::chrono::steady_clock::time_point begin = std::chrono::steady_clock::now();
  for (int i = 0;i < 1'000'000; i++)
  {
    madvise(*((char**) mem), 4096, MADV_DONTNEED);
  }
  std::chrono::steady_clock::time_point end = std::chrono::steady_clock::now();
  std::cout << "Time difference = " << std::chrono::duration_cast<std::chrono::milliseconds>(end - begin).count() << "[ms]" << std::endl;
  return 0;
}

int main(int argc, char** argv)
{
  void *mem;
  posix_memalign(&mem, 4096, 8192);

  auto thread_count = atoi(argv[1]);
  auto barrier_count = thread_count + 1;
  pthread_barrier_init(&barrier, nullptr, barrier_count);

  pthread_t threads[thread_count];
  pthread_attr_t attr;
  pthread_attr_init(&attr);
  pthread_attr_setscope(&attr, PTHREAD_SCOPE_SYSTEM);
  cpu_set_t cpus;

  for (int i = 0; i < thread_count; i++)
  {
    CPU_ZERO(&cpus);
    CPU_SET(i, &cpus);
    pthread_attr_setaffinity_np(&attr, sizeof(cpu_set_t), &cpus);
    pthread_create(&threads[i], &attr, madv, &mem);
  }

  sleep(2); pthread_barrier_wait(&barrier);

  for (int i = 0; i < thread_count; i++)
  {
    pthread_join(threads[i], nullptr);
  }
  return 0;
}
```

### 延迟分解

对每个连续线程数迭代平均循环工作负载运行时间，得到下图：

![TLB Shootdown Microbenchmark](articles/a59/images/a59-002.webp)

单线程时，不需要发生 TLB Shootdowns，完成循环只需 342ms。但从 1 到 2 线程时，我们看到 TLB Shootdowns 生效，运行时间大幅跳到 2,700ms。此后相当线性扩展，到 14 线程时最大平均运行时间 16,400ms。重申，这些数字表示完成相同、不变的 *madvise()* 工作负载循环的时长——*唯一*改变的是并发线程数。

注意当我们从 2 到 8 到 14 线程时，TLB Shootdowns 和 flushes 的数量如何扩展：

```
[root@eltoro]# perf stat -r 3 -e probe:native_flush_tlb_others,tlb_flush.stlb_any chrt -f 90 ./madv 2

 Performance counter stats for 'chrt -f 90 ./madv 2' (3 runs):

         3,958,266      probe:native_flush_tlb_others                        ( +-  0.28% )
         7,928,801      tlb_flush.stlb_any                                   ( +-  0.24% )

[root@eltoro]# perf stat -r 3 -e probe:native_flush_tlb_others,tlb_flush.stlb_any chrt -f 90 ./madv 8

 Performance counter stats for 'chrt -f 90 ./madv 8' (3 runs):

        15,946,430      probe:native_flush_tlb_others                        ( +-  0.03% )
       123,288,313      tlb_flush.stlb_any                                   ( +-  0.05% )

[root@eltoro]# perf stat -r 3 -e probe:native_flush_tlb_others,tlb_flush.stlb_any chrt -f 90 ./madv 14

 Performance counter stats for 'chrt -f 90 ./madv 14' (3 runs):

        27,986,605      probe:native_flush_tlb_others                        ( +-  0.01% )
       376,502,522      tlb_flush.stlb_any                                   ( +-  0.01% )
```

最后，注意 *native_flush_tlb_others()* 的延迟分布随核数增加而同步移动。回想它必须迭代核数以发送 IPIs。然后，它必须等待所有完成的 acks：

```
[root@eltoro]# funclatency.py -p 37344 native_flush_tlb_others
Tracing 1 functions for "native_flush_tlb_others"... Hit Ctrl-C to end.
^C
     nsecs               : count     distribution
         0 -> 1          : 0        |                                        |
         2 -> 3          : 0        |                                        |
         4 -> 7          : 0        |                                        |
         8 -> 15         : 0        |                                        |
        16 -> 31         : 0        |                                        |
        32 -> 63         : 0        |                                        |
        64 -> 127        : 0        |                                        |
       128 -> 255        : 0        |                                        |
       256 -> 511        : 0        |                                        |
       512 -> 1023       : 87926    |                                        |
      1024 -> 2047       : 3861380  |****************************************|
      2048 -> 4095       : 32924    |                                        |
      4096 -> 8191       : 3628     |                                        |
      8192 -> 16383      : 543      |                                        |
     16384 -> 32767      : 526      |                                        |
     32768 -> 65535      : 7        |                                        |
     65536 -> 131071     : 0        |                                        |
    131072 -> 262143     : 0        |                                        |
    262144 -> 524287     : 0        |                                        |
    524288 -> 1048575    : 0        |                                        |
   1048576 -> 2097151    : 0        |                                        |
   2097152 -> 4194303    : 11       |                                        |

avg = 1398 nsecs, total: 5582920090 nsecs, count: 3991212

[root@eltoro]# funclatency.py -p 37600 native_flush_tlb_others
Tracing 1 functions for "native_flush_tlb_others"... Hit Ctrl-C to end.
^C
     nsecs               : count     distribution
         0 -> 1          : 0        |                                        |
         2 -> 3          : 0        |                                        |
         4 -> 7          : 0        |                                        |
         8 -> 15         : 0        |                                        |
        16 -> 31         : 0        |                                        |
        32 -> 63         : 0        |                                        |
        64 -> 127        : 0        |                                        |
       128 -> 255        : 0        |                                        |
       256 -> 511        : 0        |                                        |
       512 -> 1023       : 24       |                                        |
      1024 -> 2047       : 224605   |                                        |
      2048 -> 4095       : 9608508  |****************************************|
      4096 -> 8191       : 6012919  |*************************               |
      8192 -> 16383      : 18881    |                                        |
     16384 -> 32767      : 2468     |                                        |
     32768 -> 65535      : 66       |                                        |
     65536 -> 131071     : 41       |                                        |
    131072 -> 262143     : 39       |                                        |
    262144 -> 524287     : 16       |                                        |
    524288 -> 1048575    : 72       |                                        |
   1048576 -> 2097151    : 0        |                                        |
   2097152 -> 4194303    : 86       |                                        |
   4194304 -> 8388607    : 3        |                                        |

avg = 3891 nsecs, total: 62126896400 nsecs, count: 15963897

[root@eltoro]# funclatency.py -p 37786 native_flush_tlb_others
Tracing 1 functions for "native_flush_tlb_others"... Hit Ctrl-C to end.
^C
     nsecs               : count     distribution
         0 -> 1          : 0        |                                        |
         2 -> 3          : 0        |                                        |
         4 -> 7          : 0        |                                        |
         8 -> 15         : 0        |                                        |
        16 -> 31         : 0        |                                        |
        32 -> 63         : 0        |                                        |
        64 -> 127        : 0        |                                        |
       128 -> 255        : 0        |                                        |
       256 -> 511        : 0        |                                        |
       512 -> 1023       : 23       |                                        |
      1024 -> 2047       : 158263   |                                        |
      2048 -> 4095       : 990737   |*                                       |
      4096 -> 8191       : 22814615 |****************************************|
      8192 -> 16383      : 3699448  |******                                  |
     16384 -> 32767      : 15401    |                                        |
     32768 -> 65535      : 676      |                                        |
     65536 -> 131071     : 53       |                                        |
    131072 -> 262143     : 83       |                                        |
    262144 -> 524287     : 28       |                                        |
    524288 -> 1048575    : 169      |                                        |
   1048576 -> 2097151    : 179      |                                        |
   2097152 -> 4194303    : 131      |                                        |

avg = 6610 nsecs, total: 184948768204 nsecs, count: 27976588
```

**注意**：关于使用 *perf* 做 profiling 以及读取硬件 PMU 计数器做应用性能分析的深入讨论，请查看我们的书 *[Performance Analysis and Tuning on Modern CPUs](https://amzn.to/3VMu5pC)*。3)付费联盟链接

### 主动基准测试

你们现在知道，我从不会在不遵守 [Active Benchmarking 方法论](https://www.jabperf.com/cpu-benchmarks-and-bad-tinder-dates/#h-active-benchmarking) 的情况下发布结果。所以，让我们看看这个微基准运行时系统范围发生了什么。

这是 8 线程运行期间的 *top -H* 输出，清楚显示 CPU 受限的工作负载：

```
top - 10:28:48 up 19 days, 20:18, 12 users,  load average: 1.10, 0.85, 0.54
Threads: 831 total,  14 running, 817 sleeping,   0 stopped,   0 zombie
%Cpu(s):  1.9 us, 26.7 sy,  0.0 ni, 71.3 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
KiB Mem : 32641888 total, 15656160 free,  6306076 used, 10679652 buff/cache
KiB Swap:  8388604 total,  7868156 free,   520448 used. 25766320 avail Mem

 P   PID  TGID USER     %CPU %MEM  PR    VIRT    RES S     TIME+ WCHAN      COMMAND
 1 78090 78088 root     99.9  0.0 -91   80416   1108 R   0:03.27 ?          madv
 7 78096 78088 root     99.9  0.0 -91   80416   1108 R   0:03.27 ?          madv
 2 78091 78088 root     99.9  0.0 -91   80416   1108 R   0:03.26 ?          madv
 3 78092 78088 root     99.9  0.0 -91   80416   1108 R   0:03.26 ?          madv
 5 78094 78088 root     99.9  0.0 -91   80416   1108 R   0:03.26 ?          madv
 0 78089 78088 root     99.9  0.0 -91   80416   1108 R   0:03.26 ?          madv
 4 78093 78088 root     99.9  0.0 -91   80416   1108 R   0:03.26 ?          madv
 6 78095 78088 root     99.9  0.0 -91   80416   1108 R   0:03.26 ?          madv
24 78023 78023 mdawson   1.3  0.0  20  162980   3040 R   0:00.26 -          top
```

这是系统范围 *perf top* 对该 CPU 受限工作负载把周期花在哪里的分解：

```
  23.34%  [kernel]                            [k] smp_call_function_many
   7.87%  [kernel]                            [k] llist_add_batch
   7.15%  [kernel]                            [k] native_flush_tlb_single
   5.85%  [kernel]                            [k] irq_return
   5.14%  [kernel]                            [k] flush_smp_call_function_queue
   3.84%  [kernel]                            [k] native_write_msr_safe
   3.01%  [kernel]                            [k] flush_tlb_func
   2.83%  [kernel]                            [k] llist_reverse_order
   1.94%  [kernel]                            [k] __x2apic_send_IPI_mask
   1.48%  [kernel]                            [k] retint_userspace_restore_args
   1.34%  [kernel]                            [k] sysret_check
   1.32%  [kernel]                            [k] call_function_interrupt
   1.16%  [kernel]                            [k] find_next_bit
   1.01%  [kernel]                            [k] tlb_finish_mmu
   0.85%  libc-2.17.so                        [.] __madvise
   0.84%  [kernel]                            [k] _raw_spin_lock
   0.83%  [kernel]                            [k] rcu_irq_exit
   0.73%  [kernel]                            [k] cpumask_next_and
   0.68%  [kernel]                            [k] down_read
   0.66%  [kernel]                            [k] rcu_irq_enter
   0.62%  [kernel]                            [k] tlb_gather_mmu
   0.53%  [kernel]                            [k] irq_work_run_list
   0.50%  [vdso]                              [.] __vdso_clock_gettime
```

这些快照进一步保证我们在基准测试的正是我们打算测量的东西。注意上面列出的所有函数都与上一节 7 步描述中概述的那些相关。

## **威慑技术**

很清楚，随着线程/核数增长，TLB Shootdowns 对多线程应用呈现可观的延迟影响。但我们能做什么？对这些不法枪战有没有久经考验的威慑技术？

如果你能访问源码，解决方案很简单：[预分配然后永不归还内存](https://www.jabperf.com/game-of-low-latency/#h-weapon-1-address-space)。实时系统的人过去用 *mallopt()* 和 *mlockall()* 调整 Glibc 的分配器来实现这一点。但当你没有源码访问时——例如 Java 垃圾收集器或商业应用——这帮不上忙。

幸运的是，几个可用的 LD_PRELOAD-able *malloc* 替代方案，仅凭以类似于 Glibc 方法的方式牺牲内存效率，就能达到类似结果。4)例子包括 jemalloc 和 tcmalloc。但这些威慑技术都没有解决占主导地位的、软件控制的 TLB Shootdown 过程本身的低效。

## **解除武装技术**

而这正是 Intel 这一[最新实验性功能提案](https://www.intel.com/content/dam/develop/external/us/en/documents/341431-remote-action-request-white-paper.pdf)如此令人兴奋的原因！称为 *Remote Action Request*（RAR），它为 TLB Shootdown 过程的关键部分提供硬件支持。我鼓励你阅读文档了解更细的点。但用前面详述的 7 步过程概括如下：

-   在第 4 步，不是 IPI，我们向每个指定核发送 RAR 信号
-   在第 5 步，目标核收到 RAR 并**完全在硬件中**处理 flush
-   由于 TLB Shootdown 不再是必须通过 ISR 服务的 IPI，它不要求目标核从 ring 3 转换到 ring 0
-   这种基于硬件的 shootdown 处理将大幅减少完成 tlb flush 操作所需时间，进而意味着发送核等待完成 ACK 的时间将少得多

换句话说，每个人都赢——发送*和*接收核！随着每 CPU 核数越来越多的稳定趋势，是时候让这一能力进入硬件了。在即将到来的 Sapphire Rapids 微架构中寻找它。

## **维护和平**

像 Tombstone 镇上的 Virgil Earp 一样，你是数据中心的警长。而当地条例是你管辖范围内所有运行应用的和平与安宁。本文概述了你可用于威慑或解除暴力、破坏性 TLB Shootdowns 的工具。此外，它强调了即将到来的基于硬件的增援，用于限制那些尽管我们尽了最大努力仍爆发的损害。

谁知道呢？也许像 “O.K. Corral 枪战” 一样，他们也会以视频形式在世界各地的 [P99](https://www.p99conf.io/about/)、[PAC](https://www.tricentis.com/pac-highlights-2021/) 和 [ICPE](https://icpe.spec.org/) 会议上纪念你的英勇。只是结局更快乐。

> *“I'm your huckleberry.”*
>
> **Val Kilmer as “Doc Holiday” in TOMBSTONE (1993)**

-   1

    Linux 过去在进程 `mm_struct` 的 *[cpu_vm_mask_var](https://elixir.bootlin.com/linux/v4.18.20/source/include/linux/mm_types.h#L420)* 成员中跟踪感兴趣核的列表，但这一跟踪方法似乎在 v4.19 有所改变。

-   2

    如果某些核在收到 IPI 期间暂时禁用了中断，等待可能更长。

-   3

    付费联盟链接

-   4

    例子包括 jemalloc 和 tcmalloc。
