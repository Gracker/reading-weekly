# Android 手机中的锁：一场看不见的性能战争

> 用户感知到的每一次卡顿背后，很可能都有一把锁在作祟。这篇文章深入探讨锁在 Android 系统中为什么如此关键，它经历了怎样的演进，以及各大手机厂商是如何在这个微观战场上拼刺刀的。 Android UI 渲染以 60fps 为基准...

> 用户感知到的每一次卡顿背后，很可能都有一把锁在作祟。这篇文章深入探讨锁在 Android 系统中为什么如此关键，它经历了怎样的演进，以及各大手机厂商是如何在这个微观战场上拼刺刀的。
>
<br />

## 1. 为什么锁是 Android 性能的命门？

<br />

### 1.1 16.6ms 的死亡线

<br />

Android UI 渲染以 60fps 为基准（高刷屏 120fps 更苛刻），每帧只有 **16.6ms**（8.3ms）的预算。一旦 UI 线程在锁上等待超过这个时间，用户看到的就是掉帧、卡顿、ANR。

```bash
一帧的时间预算：16.6ms

其中：
- 测量布局：~2ms
- 绘制：~4ms  
- GPU 合成：~4ms
- 剩余余量：~6ms  ← 所有锁等待必须在这里完成

锁等待超过 6ms → 掉帧
锁等待超过 5000ms → ANR 弹窗，用户骂娘
```

<br />

在服务器上，一个请求慢 1ms 用户无感知。在手机上，一帧慢 1ms 就可能被感知为卡顿。

### 1.2 锁无处不在

<br />

一次简单的"用户点击按钮 → 屏幕显示结果"，可能经过 **20-50 把锁**：

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

路径 涉及的锁 触摸事件从驱动到 App InputDispatcher 锁 → Binder 锁 → MessageQueue 锁 View 绘制 RenderThread 锁 → Surface 锁 → SurfaceFlinger 锁 内存分配 malloc arena 锁 → mmap 锁 → page fault 处理锁 Binder 通信 Binder 驱动锁 → 进程锁 → 线程池锁 GC（垃圾回收） Heap 锁 → STW（Stop-The-World）全局暂停 文件 I/O inode 锁 → journal 锁 → block layer 锁   

任何一把锁的异常等待，都会沿着链路传导，最终变成用户感知的卡顿。

### 1.3 功耗：看不见的杀手

<br />

一个自旋锁在等待时，CPU 满载运行、频率被拉高、触发 DVFS 升频，进而产生恶性循环：

```bash
自旋等待 → CPU 满载 → 升频升压 → 发热
→ thermal throttling → 降频 → 临界区执行更慢
→ 锁持有时间更长 → 等待者自旋更久 → 更热
```

<br />

服务器插着电有风扇，无所谓。手机放在口袋里，热了就降频，降频了就更卡。

### 1.4 不只是性能问题，更是稳定性问题

<br />

Android 的 Watchdog 会监控关键锁的持有时间：

- `ActivityManagerService` 锁超时 → **系统重启**
- `WindowManagerService` 锁超时 → **系统重启**
- `PowerManagerService` 锁死 → **系统重启**

<br />

锁的问题在 Android 中不是"慢一点"，而是直接导致手机重启。

## 2. Android 中锁的分层体系

<br />

Android 系统中存在多种锁，各有适用场景：

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

锁类型 等待方式 持锁时可以 典型持锁时间 使用场景 Spinlock 死等（禁抢占） 不能睡眠、不能调度 纳秒级 中断处理、调度器内部 Mutex 自旋 → 睡眠 可以睡眠、可以被调度 微秒~毫秒 驱动、文件系统 RT Mutex 自旋 → 睡眠 + 优先级继承 可以睡眠 微秒~毫秒 实时任务、UI 关键路径 RW Semaphore 自旋 → 睡眠 可以睡眠 毫秒级 内存管理 mmap_lock Futex 用户态 CAS → 内核态睡眠 可以睡眠 微秒~毫秒 Java synchronized、pthread_mutex   

其中对用户体验影响最大的是 **Mutex** 和 **Futex**——它们覆盖了绝大多数 Android 框架和应用层的锁操作。

## 3. 锁的演进历史

<br />

### 3.1 第一阶段：简单自旋（Linux 2.0 时代）

<br />

```c
void spin_lock(spinlock_t *lock) {
    while (test_and_set(lock))
        ;  // 死转
}
```

<br />

谁抢到算谁的，没有公平性可言。在 NUMA 架构下，离锁近的核总是赢，远的核可能被永远饿死。

### 3.2 第二阶段：Ticket Lock（Linux 2.6.25）

<br />

引入取号排队机制，严格先来先服务：

```c
void spin_lock(ticketlock_t *lock) {
    u16 ticket = atomic_fetch_add(&lock->next, 1);  // 取号
    while (lock->owner != ticket)                    // 等叫号
        cpu_relax();
}
```

<br />

解决了公平性问题，但带来新问题：所有等待者都在同一个变量上自旋，解锁时 N-1 次缓存失效（惊群效应）。

### 3.3 第三阶段：Queue Spinlock / MCS Lock（Linux 3.15 至今）

<br />

核心突破——**每个等待者在自己的本地变量上自旋**：

```c
void mcs_lock(mcs_lock_t *lock, struct mcs_node *node) {
    node->locked = 1;
    struct mcs_node *prev = xchg(&lock->tail, node);
    if (prev) {
        prev->next = node;
        while (node->locked)  // 本地自旋！
            cpu_relax();
    }
}
```

<br />

解锁只通知下一个人，O(1) 代价，无惊群。

### 3.4 第四阶段：Mutex Adaptive Spinning（Linux 3.x+）

<br />

Mutex 引入"乐观自旋"——在睡眠之前先自旋一小段时间：

```c
// 简化逻辑
void mutex_lock(mutex_t *lock) {
    if (CAS 获取成功) return;         // 快速路径

        if (owner 在 CPU 上跑着) {
        while (owner 还持有锁 && owner 在跑) {
            cpu_relax();              // 先自旋等一下
        }
    }

        // 自旋失败，进入睡眠
    加入等待队列;
    schedule();
}
```

<br />

这个设计的关键判断是 `owner_on_cpu()`：如果持锁者**正在 CPU 上执行**，说明它很快就会释放锁，自旋等一下比睡眠再被唤醒更划算。

### 3.5 第五阶段：Android GKI + Vendor Hook（Linux 5.10+ / Android 12+）

<br />

Google 推出 GKI（Generic Kernel Image）统一内核后，在锁的关键路径插入了 **Vendor Hook**，允许厂商注入自己的策略：

```c
// 内核中的 hook 点
trace_android_vh_mutex_opt_spin_start(lock, &time_out, &cnt);
trace_android_vh_mutex_can_spin_on_owner(lock, &retval);
trace_android_vh_mutex_opt_spin_finish(lock, taken);
trace_android_vh_mutex_wait_start(lock);
trace_android_vh_mutex_wait_finish(lock);
```

<br />

这些 hook 就是留给小米、三星、OPPO 等厂商的"插座"——内核逻辑不变，但厂商可以根据自己 SoC 的大小核特性注入自旋超时策略。

## 4. Android 手机面临的独特挑战

<br />

### 4.1 挑战一：ARM 不是 x86

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

差异 x86 ARM 内存模型 TSO（强序） 弱序，必须显式加内存屏障 原子操作 `LOCK CMPXCHG`（单指令 CAS） `LDXR/STXR`（LL/SC，可能伪失败） 自旋提示 `PAUSE`（仅延迟提示） `WFE`（真正挂起核心）   

ARM 的 LL/SC 有"伪失败"问题：即使锁没人动过，`STXR` 也可能因为别的核碰了同一缓存行而失败。基于失败次数做退避决策可能过度悲观。

### 4.2 挑战二：大小核异构

<br />

现代手机 SoC 是非对称多核架构：

```bash
天玑 9300:
超大核 Cortex-X4 × 1 (3.25GHz) ← 性能怪兽
大核   Cortex-X4 × 3 (2.85GHz) ← 高性能
中核   Cortex-A720 × 4 (2.0GHz) ← 能效均衡
```

<br />

这意味着：

- 大核等小核：大核以 3GHz 空转等一个 2GHz 的核执行完临界区，疯狂浪费电
- 小核等大核：大核很快释放，但小核可能自旋太慢还没检测到就被调度走了
- 同样的自旋参数，在不同核上的实际等待时间可以差 1.6 倍

<br />

### 4.3 挑战三：优先级反转

<br />

```bash
经典死局：
1. 低优先级后台线程 L 获取锁
2. 高优先级 UI 线程 H 来获取同一把锁，开始等待
3. 中优先级线程 M 被唤醒，抢占了 L
4. L 无法执行，无法释放锁
5. H (UI 线程) 持续等待
6. 用户看到画面冻结

H 等 L，L 被 M 压制 → UI 被不相关的 M 间接阻塞
```

<br />

### 4.4 挑战四：缓存拓扑差异

<br />

```bash
┌────────────────────────────────┐
│  大核 Cluster                   │
│  L1 × 4 → 共享 L2 (2MB)        │
├────────────────────────────────┤
│  中核 Cluster                   │
│  L1 × 4 → 共享 L2 (1MB)        │
├────────────────────────────────┤
│       共享 L3 / SLC (4-8MB)     │
└────────────────────────────────┘

同 Cluster 内 CAS：~10ns（走 L2）
跨 Cluster CAS：~50-80ns（走 L3）
代价差 5-8 倍
```

<br />

### 4.5 挑战五：频率动态变化

<br />

手机 CPU 频率每秒变化几十次。同样的 spin 参数：

- 高频时自旋 1000 次 ≈ 0.3μs
- 降频后自旋 1000 次 ≈ 1.5μs

<br />

自旋本身还会触发升频，抢占临近核的 thermal budget，导致持锁者被降频——适得其反。

## 5. 内核如何解决这些问题

<br />

### 5.1 解法一：WFE 硬件级低功耗等待

<br />

ARM64 内核的 spinlock 等待最终走到这段汇编（`arch/arm64/include/asm/cmpxchg.h`）：

```text
sevl // 设置本地事件
wfe // Wait For Event（如果已有事件则立即通过）
ldxr tmp, [ptr] // Load Exclusive: 读锁值并建立监视
eor tmp, tmp, val // 与期望值比较
cbnz tmp, 1f // 不相等 → 值变了，有人释放锁，退出
wfe // 相等 → 没人释放，核心挂起，零功耗等待
1:
```

<br />

当持锁者写入新值释放锁时，硬件 exclusive monitor 自动产生事件唤醒 WFE。不需要轮询，不烧电。

这是 **ARM 相比 x86 的结构性优势**：x86 的 PAUSE 只是延迟提示（核心仍在跑），ARM 的 WFE 是真正的硬件级挂起。

### 5.2 解法二：Owner 跟踪 + 自适应自旋

<br />

Mutex 的核心优化逻辑（`kernel/locking/mutex.c`）：

```c
bool mutex_spin_on_owner(struct mutex *lock, struct task_struct *owner)
{
    while (__mutex_owner(lock) == owner) {
        // 关键：持锁者还在 CPU 上跑吗？
        if (!owner_on_cpu(owner) || need_resched()) {
            return false;  // 不在了，停止自旋，去睡眠
        }
        cpu_relax();
    }
    return true;  // owner 变了（锁释放或易手），再试一次
}
```

<br />

`owner_on_cpu()` 的实现：

```c
static inline bool owner_on_cpu(struct task_struct *owner)
{
    return READ_ONCE(owner->on_cpu) && !vcpu_is_preempted(task_cpu(owner));
}
```

<br />

**逻辑** ：只有持锁者**正在某个 CPU 上执行**时才自旋。一旦它被调度走（可能因为在小核上被抢占、被迁移、或被降频后变慢），立即停止自旋进入睡眠。

### 5.3 解法三：优先级继承（RT Mutex）

<br />

内核的 `rt_mutex` 实现了完整的 PI（Priority Inheritance）链式传播（`kernel/locking/rtmutex.c`）：

```c
static void rt_mutex_adjust_prio(struct rt_mutex_base *lock,
                                  struct task_struct *p)
{
    struct task_struct *pi_task = NULL;

    // 取出等待我锁的最高优先级任务
    if (task_has_pi_waiters(p))
        pi_task = task_top_pi_waiter(p)->task;

    // 把我的优先级提升到和它一样
    rt_mutex_setprio(p, pi_task);
}
```

<br />

更关键的是 `rt_mutex_adjust_prio_chain()`——它会**沿着锁依赖链向上传播**提升：

```bash
H 等锁 A → 持有者 M 被提升
M 等锁 B → 持有者 L 被提升
→ L 以 H 的优先级运行，不会被中优先级任务抢占
```

<br />

用户态通过 Futex PI 接口暴露（`pthread_mutexattr_setprotocol(PTHREAD_PRIO_INHERIT)`），Android 的 ART 虚拟机和框架层可以直接使用。

### 5.4 解法四：Spinlock 与 Mutex 的分工

<br />

内核用设计约束消除了 spinlock "大核等小核"的问题：

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

约束 效果 持锁时禁止抢占 持锁者一定在 CPU 上跑，不会被调度走 持锁时禁止睡眠 临界区不会做耗时操作 临界区极短（纳秒级） 即使小核慢 1.6 倍，多等几百纳秒而已 ARM64 WFE 等待时零功耗，几百纳秒的 WFE 不影响电量   

所以 spinlock 不需要异构感知——它的设计约束从根本上消灭了问题场景。真正需要异构感知的是 Mutex（持锁时间长、持锁者可被调度）。

## 6. 各大厂商如何优化

<br />

### 6.1 Google：GKI Vendor Hook 架构

<br />

Google 的策略是**不在内核里硬编码任何厂商策略**，而是在关键路径留 hook：

```c
// include/trace/hooks/dtask.h --- 锁相关的 hook 点
DECLARE_HOOK(android_vh_mutex_opt_spin_start, ...);   // 自旋开始时
DECLARE_HOOK(android_vh_mutex_opt_spin_finish, ...);  // 自旋结束时
DECLARE_HOOK(android_vh_mutex_can_spin_on_owner, ...); // 是否应该自旋
DECLARE_HOOK(android_vh_mutex_wait_start, ...);       // 进入睡眠等待时
DECLARE_HOOK(android_vh_mutex_wait_finish, ...);      // 被唤醒时
DECLARE_HOOK(android_vh_rwsem_opt_spin_start, ...);   // 读写锁自旋
DECLARE_HOOK(android_vh_rwsem_can_spin_on_owner, ...);
```

<br />

厂商通过内核模块注册这些 hook，注入自己的策略，如锁超时则触发优先级提升。GKI 内核二进制全球统一，差异化全在 vendor 模块中。

### 6.2 各厂商的典型优化方向

<br />

**自旋超时控制** （通过 `mutex_opt_spin_start` hook）：

```c
// 厂商 vendor module 中的典型实现思路
void vendor_mutex_opt_spin_start(void *data, struct mutex *lock,
                                  bool *time_out, int *cnt)
{
    struct task_struct *owner = __mutex_owner(lock);
    int my_cpu = smp_processor_id();
    int owner_cpu = task_cpu(owner);

    (*cnt)++;

    // 策略 1：大核等小核 → 少自旋（小核慢，等太久不划算）
    if (is_big_core(my_cpu) && is_little_core(owner_cpu)) {
        if (*cnt > 50) *time_out = true;
    }
    // 策略 2：同 Cluster → 多自旋（CAS 代价低）
    else if (same_cluster(my_cpu, owner_cpu)) {
        if (*cnt > 300) *time_out = true;
    }
    // 策略 3：跨 Cluster → 少自旋（CAS 代价高）
    else {
        if (*cnt > 100) *time_out = true;
    }
    // 策略 4：设备过热 → 不自旋（避免加剧热问题）
    if (thermal_level > 2) *time_out = true;
}
```

<br />

**是否应该自旋** （通过 `mutex_can_spin_on_owner` hook）：

```c
void vendor_mutex_can_spin_on_owner(void *data, struct mutex *lock, int *retval)
{
    struct task_struct *owner = __mutex_owner(lock);

        // UI 线程等锁：直接不自旋，立刻让出 CPU
    // 让持锁者更快拿到 CPU 时间释放锁
    if (current_is_ui_thread() && !same_cluster(my_cpu, task_cpu(owner))) {
        *retval = 0;
    }
}
```

<br />

### 6.3 高通的优化

<br />

高通在其 SoC 上的典型策略包括：

*
  **自旋次数与 CPU capacity 挂钩**：大核的自旋预算更少（它等一次消耗的能量更多）
*
  **持锁者 CPU affinity boost**：当高优先级任务等锁时，通过调度器将持锁者迁移到大核加速释放
*
  **Lock contention aware scheduling**：调度器感知锁竞争热点，倾向于把频繁竞争同一把锁的线程放在同一 Cluster（减少跨 Cluster CAS）

<br />

### 6.4 三星的优化

<br />

*
  **EAS（Energy Aware Scheduling）与锁联动**：自旋时不触发 DVFS 升频请求，避免恶性循环
*
  **Mutex waiter 优先级临时提升**：即使不是 RT Mutex，也在锁竞争时临时 boost 持锁者

<br />

### 6.5 手机厂的优化

<br />

从内核 GKI symbol 列表中可以看到厂商注册了相关 hook：

```bash
gki/aarch64/symbols/:
  __traceiter_android_vh_mutex_wait_start
  __traceiter_android_vh_mutex_init
  ...
```

<br />

具体策略是厂商机密，但方向与上述类似：基于 SoC 拓扑的自旋超时控制、thermal 感知、优先级协调。

## 7. Futex：用户态锁的终极形态

<br />

Android 应用层（Java `synchronized`、`ReentrantLock`、C++ `pthread_mutex`）最终都依赖 **Futex**（Fast Userspace Mutex）：

```c
// 用户态的 pthread_mutex_lock 简化逻辑
void pthread_mutex_lock(mutex_t *mutex) {
    // 第 1 级：无竞争快速路径（纯用户态，一次 CAS，~10ns）
    if (atomic_cmp_set(&mutex->state, UNLOCKED, LOCKED))
        return;

    // 第 2 级：短暂自旋（用户态，不进内核）
    for (int i = 0; i < spin_count; i++) {
        if (try_lock(mutex)) return;
        __asm__ ("yield");
    }

    // 第 3 级：futex 系统调用，陷入内核睡眠
    mutex->state = LOCKED_CONTENDED;  // 标记有竞争
    futex_wait(&mutex->state, LOCKED_CONTENDED);
}
```

<br />

**三级策略的精髓**：

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

级别 代价 适用场景 CAS 快速路径 ~10ns，纯用户态 99% 的无竞争情况 短暂自旋 ~几百ns，用户态 短暂竞争，锁很快释放 futex 内核休眠 ~μs 级系统调用 长竞争，不值得烧 CPU   

futex 的革命性在于：**无竞争时完全不进内核**（零系统调用开销），有竞争时精确唤醒（不浪费 CPU）。

## 8. 未来方向

<br />

### 8.1 硬件层面

<br />

*
  **ARM FEAT_WFxT**（WFE with Timeout）：WFE 加超时，不需要软件计数自旋次数
*
  **更细粒度的 exclusive monitor**：减少伪失败频率
*
  **Hardware Lock Elision**：x86 已有（TSX），ARM 未来可能跟进

<br />

### 8.2 软件层面

<br />

*
  **Lock-free 数据结构普及**：Android 框架中越来越多的 mutex 被替换为无锁实现
*
  **Per-CPU 化**：将全局数据拆分为 Per-CPU 副本，从根本上消除竞争
*
  **调度器与锁的深度协同**：调度决策感知锁持有状态，避免在关键路径上做不利的迁移/降频

<br />

### 8.3 系统设计层面

<br />

最根本的优化方向是——**减少锁的使用**：

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

传统方案 优化方案 全局锁保护共享计数器 `atomic_t` 原子操作 Mutex 保护队列 Lock-free 无锁队列 大锁保护整个子系统 细粒度锁，每个对象一把 STW 垃圾回收 并发 GC + Read Barrier Binder 全局锁 Per-node 锁 + RCU   

## 9. 总结

<br />

Android 中的锁优化是一场多层次的战争：

**硬件层**：ARM WFE 指令让等待不再烧电，exclusive monitor 提供原子性基础。

**内核层** ：Queue Spinlock 解决公平性，Mutex Adaptive Spinning 解决"睡还是等"的决策，RT Mutex PI 解决优先级反转，`owner_on_cpu()` 感知持锁者状态。

**厂商层**：通过 GKI Vendor Hook 注入 SoC 特定策略——大小核感知的自旋超时、缓存拓扑感知的自旋预算、thermal 联动的动态降级。

**应用层**：Futex 三级递进（CAS → 自旋 → 内核休眠），无竞争时零开销。

这一切的目标只有一个：**让用户永远感觉不到锁的存在。** 每一把锁从获取到释放的几百纳秒里，浓缩了二十年的工程演进和硬件协同设计。用户看到的是流畅的 120fps 动画，看不到的是这场纳秒级的性能战争。
