## 1　Android 主线内核中导致掉帧的锁竞争热点

![LPC 2026 · 1](images/p-01.png)

![1](images/raw-000.jpg)

从掉帧归因到优化三把竞争激烈的内核锁

主讲：小米的 Bo Zhang。共同作者：Barry Song、Hongru Zhang、Bo Zhang（小米公司）。Linux Plumbers Conference 2026，Android 分会。会标：捷克布拉格，2026 年 10 月 5 至 7 日。


## 2　背景与方法：内核锁竞争为什么会影响界面？

![LPC 2026 · 2](images/p-02.png)

刷新率为 90 Hz 时，每帧只有约 11 ms。负责界面显示的关键线程（如 RenderThread）一旦在内核中阻塞，这一帧很可能就丢了。

我们在 Pixel 6 上运行 Android 17 和 Linux 7.1.0-mainline，刷新率设为 90 Hz，对 17 款热门 Android 应用做了性能分析。我们把 ftrace 的 contention_begin、contention_end 事件与 Perfetto 的 FrameTimeline 对照，判断因果关系。全部掉帧中，约 4.7% 可归因于内核锁竞争。


## 3　测试模型：让后台应用常驻，反复滚动前台界面

![LPC 2026 · 3](images/p-03.png)

我们让用户能看到的操作可以重复执行，同时模拟多个应用一起运行时的系统压力，在同一时间窗口记录帧表现和内核锁竞争。

执行流程与测试矩阵：共跑 10 轮，每轮遍历 17 款前台应用。每次先关闭目标应用和所有后台应用，启动固定的 20 款后台应用，再启动目标应用，打开预设页面。重复 5 次：按脚本滚动，同时采集 Perfetto 数据和 eBPF 锁跟踪记录。随后关闭目标应用和全部 20 款后台应用。表列总重复次数为 1,000，锁等待阈值为 ≥ 3 ms。

后台预先启动热门应用和系统应用并保持常驻，模拟实际的内存、调度和异步活动压力。前台应用涵盖社交信息流、短视频、电商、本地服务、媒体、直播和导航，每款只测一个预设页面。

Perfetto 记录帧时间线、调度和系统活动。eBPF 记录已经结束且耗时至少 3 ms 的锁等待，事件为 `lock:contention_begin/end`。测试设备：Google Pixel 6，8 GiB，CPU 0–7，Android 17，Linux 7.1.0-mainline。


## 4　如何把卡顿帧归因于内核锁竞争

![LPC 2026 · 4](images/p-04.png)

我们给每个卡顿帧打分，看锁竞争发生在哪里，等锁时间占超时量的比例有多大。

图中时间向右推进。FrameTimeline 从帧开始画到实际结束，截止时间把它分成限时以内和超时两段。UI 或渲染线程先运行，等锁时阻塞，随后恢复运行。`overrun_ns` 是这帧超出的时间。`ov` 是当前阶段窗口内各段内核锁等待时间的并集长度，重叠部分只算一次。

证据路径决定分数上限。直接证据看 UI 或渲染线程的时间窗口：UI 主线程在 doFrame 中阻塞，上限 10 分；RenderThread 在 DrawFrames 中阻塞，9 分。间接证据沿调度器唤醒链最多追 3 跳：通向应用线程为 6 分，SurfaceFlinger 为 5 分，硬件合成器（HWC/composer）为 4 分，内核线程为 3 分。找不到锁相关路径就记 0 分。

`overrun_share = min(1, ov / overrun_ns)`

`score = round(ceiling × [0.3 + 0.7 × overrun_share])`

按等待时间与超时量之比，取上限的 30% 到 100%，再取整。得分 ≥ 6 才算锁导致的卡顿，低于 6 不算。只有 SurfaceFlinger、HWC 或内核线程路径时，上限分别只有 5、4、3 分，都过不了门槛。


## 5　全貌：五个子系统占锁竞争所致掉帧的 90% 以上

![LPC 2026 · 5](images/p-05.png)

1. Mali GPU 驱动：作业提交和调度用的锁阻塞 RenderThread，待讨论。
2. mmap_lock：缺页与 mmap、mprotect 之间有读写竞争。
3. ZRAM 压缩：换入路径出现优先级反转，超过 20 ms。
4. Binder IPC 分配器：分配缓冲区时等锁超过 8 ms。
5. cgroup 的 threadgroup 读写信号量：fork 和退出路径上的竞争超过 11 ms，待讨论。

今天讲中间三把已经有征求意见稿（RFC）补丁的锁，涉及内存管理和进程间通信。


## 6　第一把锁 · 内存管理：缺页时对 mmap_lock 的读写竞争

![LPC 2026 · 6](images/p-06.png)

![2](images/raw-001.jpg)

让更多缺页处理只用轻量的单个虚拟内存区域（VMA）锁，避免写者争用 mmap_lock 时跟着等。

优先级反转是这样发生的：读者拿着读锁等 I/O；写者（mmap 或 mprotect）等写锁；后来的读者，包括 UI 主线程，都排在写者后面，无法继续执行。

在各架构的缺页处理程序中，退回 mmap_lock 之前，先用单个 VMA 的锁重试一次。第一次处理缺页时已经等过相应的 folio，所以重试通常能成功。每种架构约改 8 行，不动内存管理核心代码。

图中腾讯视频主线程处理缺页，读锁等待（rwsem_read）持续约 24 ms。T1 是垂直同步开始，T2 是帧截止时间；T3 开始等 mmap_lock，到 T4 拿到锁时已过截止时间。


## 7　第一把锁 · mmap_lock 微基准结果

![LPC 2026 · 7](images/p-07.png)

Intel i7-12700 上的 filemap 测试，mmap_lock 竞争次数越少越好。

线程数 | 原版 | 打补丁后 | 变化
---|---:|---:|---:
40 | 3,187,336 | 52,086 | −98.4%
60 | 4,385,154 | 65,079 | −98.5%
80 | 5,337,890 | 69,708 | −98.7%

有 8 个 mmap 写者时，交换吞吐量从每秒 0.58 次升到 15,420 次。原版几乎停住，打补丁后仍能维持吞吐。


## 8　第一把锁 · mmap_lock 在真实 Android 应用中的表现

![LPC 2026 · 8](images/p-08.png)

用户能感到两种影响，程度因应用而异。其一是冷启动变慢。vivo 测试抖音冷启动，耗时下降 15.5%，从 666 ms 降至 563 ms（SM8975，100 次平均值）。其二是运行时掉帧。主线程等 mmap_lock，错过垂直同步截止时间（见前页跟踪图）。

17 款热门应用各做 10 次滚动或滑动测试。下表为主线程 mmap_lock 竞争，箭头从原版指向打补丁后。

应用 | 竞争次数 | 竞争总时长（ms） | 时长变化
---|---:|---:|---:
全部 17 款 | 722 → 235 | 12,315 → 4,284 | −65%
腾讯视频 | 158 → 17 | 2,452 → 177 | −92.8%
京东 | 80 → 32 | 3,145 → 1,172 | −62.7%
抖音 | 41 → 6 | 572 → 95 | −83.4%
网易云音乐 | 50 → 0 | 521 → 0 | −100%

17 款都有改善，其中 12 款竞争时间缩短了 60% 以上。测的是实际设备上的真实应用，没有用合成基准代替。


## 9　第二把锁 · 块设备与 ZRAM：换入时的优先级反转

![LPC 2026 · 9](images/p-09.png)

![3](images/raw-002.jpg)

分配内存可能睡眠或触发直接回收时，别一直拿着压缩流的互斥锁。用中转缓冲区就能安全地放锁。

自提交 `2efa9e9eb4db` 允许压缩过程睡眠和被抢占以来，持锁线程可能在锁还没释放时停下来：（a）被抢占或迁到小核；（b）持锁调用 zs_malloc()，直接回收使线程睡眠。结果，高优先级线程（RenderThread）换入时会卡住超过 20 ms。

第一步针对（a）：同步后端在占用压缩流期间用 preempt_disable() 禁止抢占。第二步针对（b）：持锁时不睡眠。先尝试不会睡眠的 zs_malloc()；失败就把数据复制到中转缓冲区，释放互斥锁，再做允许睡眠的分配，不必重新压缩。

图中抖音极速版的预期时间线与实际时间线出现偏差。主线程在 doFrame 期间进入直接回收，调用栈经过换出写页和 zcomp_stream_get，互斥锁竞争持续约 38.49 ms，其中约 99.49% 处于不可中断睡眠（非 I/O）。下方另列渲染线程的绘制活动。


## 10　第三把锁 · Android 驱动：Binder 分配器中的 alloc->mutex 竞争

![LPC 2026 · 10](images/p-10.png)

![4](images/raw-003.jpg)

从热路径移除可睡眠锁，消除优先级反转。内存回收器（shrinker）尝试加锁但不阻塞，避免自死锁或加锁顺序相反造成的 ABBA 死锁。

Android 设备上，alloc->mutex 竞争激烈。低优先级任务拿着它睡眠，高优先级的 Binder 事务就会被挡住，导致优先级反转和延迟突增。我们观察到分配缓冲区时等锁超过 8 ms。

把互斥锁拆成两把，各管一类操作。自旋锁 alloc->lock 保护频繁访问且操作时不睡眠的元数据：pages[]、LRU 链表、红黑树和 free_async_space。install_mutex 只负责串行执行可能睡眠的页表项（PTE）操作，即安装页面和回收器清除映射。

图中美团主线程执行 Binder 事务，在 binder_alloc_new_buf 中等互斥锁，耗时约 89.78 ms，约 99.94% 处于不可中断睡眠（非 I/O）。


## 11　第三把锁 · Binder 分配器结果

![LPC 2026 · 11](images/p-11.png)

在高通 SM8850 上运行 binderThroughputTest，使用 2 个工作线程，测 10 次，同时执行 drop_caches。

指标 | 互斥锁（基线） | 自旋锁加 install_mutex
---|---:|---:
吞吐量（每秒迭代次数） | 27,000–59,000 | 84,000–89,000
平均延迟（ms） | 0.031–0.068 | 0.021–0.022
第 99 百分位延迟（ms） | 0.088–0.148 | 0.046–0.058

启用 KASAN（HW_TAGS）、PROVE_LOCKING 和 DEBUG_ATOMIC_SLEEP 测试，未见警告。P99 延迟约减半，吞吐量约为原来的 1.5–3 倍。


## 12　总结与讨论

![LPC 2026 · 12](images/p-12.png)

这些案例的共同点是锁竞争引发优先级反转或读写互斥，拖长尾部延迟，导致掉帧。

- mmap_lock：缩短回退路径，改用 mmap_lock 前先用轻量的单个 VMA 锁重试一次。
- ZRAM：同步压缩后端禁止抢占，消除优先级反转。
- Binder：拆锁。热路径改用自旋锁，可能睡眠的工作单独用一把互斥锁。

想和社区讨论：现有缓解措施实际效果如何？还有什么要解决？Mali GPU 驱动和 cgroup_threadgroup_rwsem 的问题大家是否已经知道？能从哪些方向减少竞争？


## 13　谢谢！有问题吗？

![LPC 2026 · 13](images/p-13.png)

征求意见的补丁：

- [mmap_lock](https://lore.kernel.org/lkml/20260911025613.1220845-1-zhanghongru@xiaomi.com)
- [ZRAM](https://lore.kernel.org/linux-mm/20260805005545.66112-1-baohua@kernel.org)
- [Binder](https://lore.kernel.org/lkml/20260908145854.1130776-1-zhangbo0325@gmail.com)


## 14　备用材料

![LPC 2026 · 14](images/p-14.png)

代码细节和测试方法，问答时按需展示。


## 15　附录 · 内存管理：在架构的缺页处理程序中重试 mmap_lock 之前的步骤

![LPC 2026 · 15](images/p-15.png)

```diff
   lock_vma:
       vma = lock_vma_under_rcu(mm, addr);
       if (!vma)
           goto lock_mmap;
       ...
       /* fault handled under per-VMA lock */

   +   if (!vma_lock_retried) {
   +       vma_lock_retried = true;
   +       goto lock_vma;      /* retry once, still on per-VMA lock */
   +   }

   lock_mmap:                /* only now fall back to mmap_lock */
   retry:
       ...
```

先在单个 VMA 锁保护下处理缺页。重试一次仍走这条路径，之后才回退到 mmap_lock。arm、arm64、loongarch、powerpc、riscv、s390、x86 各做同样的约 8 行修改。内存管理核心代码不变。


## 16　附录 · 块设备与 ZRAM：分两步修复

![LPC 2026 · 16](images/p-16.png)

```diff
   /* Part 1: sync backend can't be preempted while holding stream */
   struct zcomp_strm *zcomp_stream_get(struct zcomp *comp) {
       mutex_lock(&zstrm->lock);
   +   if (!comp->ops->async && !IS_ENABLED(CONFIG_PREEMPT_RT))
   +       preempt_disable();
   }

   /* Part 2: never sleep under the mutex during allocation */
   +static unsigned long zram_zs_malloc(..., struct zcomp_strm *zstrm,
   +                                    size_t comp_len, void **bounce) {
   +   handle = zs_malloc(..., __GFP_KSWAPD_RECLAIM ...); /* no direct reclaim */
   +   if (!IS_ERR_VALUE(handle)) return handle;
   +
   +   *bounce = kmalloc(comp_len, GFP_ATOMIC);   /* preserve compressed data */
   +   memcpy(*bounce, zstrm->buffer, comp_len);
   +   zcomp_stream_put(zstrm);                   /* DROP the mutex */
   +   handle = zs_malloc(..., GFP_NOIO ...);     /* now safe to sleep */
   +   return handle;
   +}
```

第一步，同步后端持有压缩流时禁止抢占，代码条件排除了 CONFIG_PREEMPT_RT。第二步，分配时不在互斥锁内睡眠。先不做直接回收；失败时用中转缓冲区保存压缩后的字节，先复制出来就不用重新压缩，放锁后才可以睡眠。struct zcomp_ops 新增了 async 标志，几乎所有 CPU 后端都设为 false。


## 17　附录 · Android 驱动：Binder 拆锁与回收器尝试加锁

![LPC 2026 · 17](images/p-17.png)

```diff
   struct binder_alloc {
   -       struct mutex mutex;
   +       spinlock_t     lock;          /* hot metadata */
   +       struct mutex   install_mutex; /* sleeping PTE ops */
           ...
   };

   /* hot path: no more sleeping lock */
   -   mutex_lock(&alloc->mutex);
   +   spin_lock(&alloc->lock);
       buffer = binder_alloc_new_buf_locked(...);

   /* shrinker must not block -> avoid self-deadlock & ABBA */
   +   if (!mutex_trylock(&alloc->install_mutex))
   +       goto err_get_install_mutex_failed;
```

自旋锁保护热点元数据，互斥锁负责可能睡眠的页表项操作。热路径不再用可睡眠锁。回收器不能阻塞，以防自死锁和 ABBA 死锁。pages[] 和 LRU 始终在 alloc->lock 保护下一起更新，保证状态一致。deferred_release 在执行可能睡眠的 memset 或释放页面时暂时放开 alloc->lock。


## 18　附录 · 方法细节

![LPC 2026 · 18](images/p-18.png)

- 设备：Pixel 6，内核 7.1.0-mainline，90 Hz。
- 负载：17 款热门 Android 应用。
- 信号：ftrace 的 lock_contention 事件和 Perfetto FrameTimeline。
- 归因：把界面关键线程上的锁竞争事件与错过截止时间的帧关联起来。
- 结果：约 4.7% 的掉帧可归因于锁竞争，其中五个子系统合计占 90% 以上。
