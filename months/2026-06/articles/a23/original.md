# 从零写OS内核 | memcg--内存 cgroup：进程被关禁闭后的内存管控

从零写OS内核 | memcg——内存 cgroup：进程被关禁闭后的内存管控 引子：进程的"禁闭室" 想象一下：你的服务器上跑着 100 个容器，每个容器里都运行着不同的服务。如果某个容器里的一个进程突然疯狂申请内存，整个服务器都会卡死—

## 引子：进程的"禁闭室"

<br />

想象一下：你的服务器上跑着 100 个容器，每个容器里都运行着不同的服务。如果某个容器里的一个进程突然疯狂申请内存，整个服务器都会卡死——这不是我们想要的结果。我们需要一种机制，**给每个进程或进程组分配一个"独立的内存预算"**，超支就杀或者限制。

这就是 **cgroup（Control Group）** 的核心价值，而 **memcg（Memory Cgroup）** 则是 cgroup 体系中专门负责**内存管控**的子系统。

Linux 的 memcg 起源于 Google 工程师 2007 年左右的 patches，后来合并进 2.6.38 内核。wandos 目前还没有完整的 cgroup 实现，但理解 Linux 的 memcg 机制，对我们设计自己的资源隔离方案有重要参考价值。

本文深入解析 memcg 的：cgroup 层级结构、memory.max / memory.oom_control 等关键接口、以及页面缓存（page cache）如何被 cgroup 单独统计。

*** ** * ** ***

<br />

## 一、cgroup 层级：树形结构的资源隔离

<br />

### 1.1 cgroup 是什么

<br />

cgroup 是 Linux 内核提供的**进程分组机制**，可以在系统运行过程中动态创建、删除、修改。每个 cgroup 形成一棵树，树的每个节点代表一个"资源控制组"。

```text
cgroup 树（简化）
/
├── system.slice # 系统服务
│ ├── sshd.service
│ └── rsyslog.service
├── user.slice # 用户会话
│ ├── user-1000.slice
│ │ ├── session-1.scope
│ │ └── session-2.scope
└── docker/ # Docker 容器
 ├── container-1
 └── container-2
```

<br />

每个节点可以独立配置**不同的资源上限**：CPU、内存、IO、网络等。子节点继承父节点的限制，但可以在父节点的限制范围内进一步收紧。

### 1.2 cgroup v1 vs cgroup v2

<br />

Linux 有两代 cgroup 实现：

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

特性 cgroup v1 cgroup v2 出现 2.6.24 (2008) 4.5 (2016) 层级 每种资源独立树 单一统一树 控制器 每个控制器独立挂载 统一树 + 统一挂载 进程位置 进程可属于多个树的多个节点 进程只属于一个树的一个节点   

**cgroup v2 是当前主流**，本文以 v2 为重点讨论对象。

cgroup v2 的统一树结构：

```text
cgroup 树（v2）
/
├── init.scope
├── system.slice
│ └── memory.max=512M # 这个节点配置了内存上限
│ └── nginx.service
│ └── memory.min=64M
└── user.slice
```

<br />

### 1.3 进程与 cgroup 的关系

<br />

在 cgroup v2 中，每个进程**只属于一棵树的一个节点**：

```bash
# 查看进程所属的 cgroup
cat /proc/self/cgroup
```

<br />

输出：

```text
0::/user.slice/user-1000.slice/session-1.scope
```

<br />

`0::` 表示使用 cgroup v2（v1 会显示 `memory:/user.slice/...` 这样的格式）。

进程通过 `echo PID > cgroup.procs` 来将自身或子进程移入某个 cgroup：

```bash
# 创建 cgroup 并设置内存上限
mkdir -p /sys/fs/cgroup/test
echo "100M" > /sys/fs/cgroup/test/memory.max
echo $$ > /sys/fs/cgroup/test/cgroup.procs
# 当前 shell 及其子进程都在 test cgroup 里了
```

<br />

*** ** * ** ***

<br />

## 二、memcg 核心接口：memory.max / memory.min

<br />

### 2.1 memory.max —— 硬上限

<br />

`memory.max` 是 memcg 最核心的接口，表示**该 cgroup 允许使用的最大内存** 。当进程申请内存导致 cgroup 总用量超过 `memory.max` 时：

1. **优先回收**（reclaim）：内核会尝试回收该 cgroup 的 page cache、swap 等
2. **回收失败后** ：向进程发送 `SIGTERM` 或触发 OOM Killer

<br />

```bash
# 设置 100MB 内存上限
echo "104857600" > /sys/fs/cgroup/test/memory.max
# 或者用人类可读格式
echo "100M" > /sys/fs/cgroup/test/memory.max
```

<br />

查看当前内存使用量：

```bash
cat /sys/fs/cgroup/test/memory.current
```

<br />

### 2.2 memory.min —— 软下限（cgroup v2 新增）

<br />

`memory.min` 保证**即使系统内存紧张，该 cgroup 也能获得至少这么多内存**。这是 cgroup v2 才有的特性，用于保护关键服务不会被邻居抢走内存：

```bash
echo "50M" > /sys/fs/cgroup/production/memory.min
echo "200M" > /sys/fs/cgroup/production/memory.max
```

<br />

### 2.3 OOM 行为控制：memory.oom_control

<br />

当 cgroup 内存达到上限且无法回收时，会触发 **OOM Killer** 。可以通过 `memory.oom_control` 查看和控制 OOM 行为：

```bash
# 查看 OOM 控制接口
cat /sys/fs/cgroup/test/memory.oom_control
```

<br />

输出：

```text
oom_group 0
oom_kill_disable 0
under_oom 0
```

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

字段 含义 `oom_kill_disable` 设为 1 则 OOM 时不杀进程，改为阻塞等待 `oom_group` 设为 1 则 OOM 时杀死整个 cgroup（而不是只杀一个进程） `under_oom` 当前是否处于 OOM 状态（只读）   

```bash
# 禁止 OOM kill，改为等待（内存紧张时 cgroup 会暂停）
echo 1 > /sys/fs/cgroup/test/memory.oom_control
```

<br />

### 2.4 实际演示：触发 memcg OOM

<br />

让我们用 `cgcreate` + `cgset` 演示一个完整的 memcg 限制场景：

```bash
# 1. 创建 cgroup
sudo cgcreate -g memory:/memcg_test

# 2. 设置 50MB 内存上限
sudo cgset -r memory.max=52428800 memcg_test

# 3. 在 cgroup 里运行内存分配程序
# 分配 60MB，预期会触发 OOM 或被拒绝
sudo cgexec -g memory:memcg_test bash -c '
echo "当前 cgroup: $(cat /proc/self/cgroup)"
echo "memory.max: $(cat /memory.max)"
echo "memory.current: $(cat /memory.current)"

# 用 Python 分配 60MB
python3 -c "
import sys
try:
 buf = bytearray(60 * 1024 * 1024) # 60MB
 print(f\"分配成功: {len(buf)} bytes\")
except MemoryError as e:
 print(f\"分配失败: {e}\")
"
'
```

<br />

注意：`cgcreate`/`cgset` 是 **cgroup v1** 的工具，cgroup v2 推荐直接操作 `/sys/fs/cgroup/` 目录。

*** ** * ** ***

<br />

## 三、页面缓存（Page Cache）单独统计

<br />

### 3.1 什么是 page cache accounting

<br />

在传统 Linux 中，页面缓存是**全局共享资源**——所有进程的 page cache 都在同一个池子里，kernel reclaim 时可以任意回收任意进程的缓存。

但对于容器化场景，这有问题：**Web 服务器的文件缓存 vs 数据库的共享内存**，如果它们在同一个 cgroup 里，reclaim 可能把数据库的缓存也回收掉。

memcg 提供了 **`memory.stat`** 接口，可以**按类型分开统计**内存使用：

```bash
cat /sys/fs/cgroup/test/memory.stat
```

<br />

典型输出：

```text
anon 12345678 # 匿名映射（堆、栈、mmap）
file 98765432 # 文件-backed 映射（page cache）
kernel_stack 65536 # 内核栈
pagetables 131072 # 页表
percpu 4096 # Per-CPU 分配
...
```

<br />

### 3.2 memory.swap —— 控制 swap 使用

<br />

```bash
# 设置该 cgroup 最多使用 50MB swap
echo "52428800" > /sys/fs/cgroup/test/memory.swap.max

# 关闭 swap（设为 0）
echo "0" > /sys/fs/cgroup/test/memory.swap.max
```

<br />

### 3.3 memory.pressure —— 内存压力通知

<br />

cgroup v2 提供了 **`memory.pressure`** ，可以监听 cgroup 的内存压力事件（类似于 `/proc/pressure/`）：

```bash
# 监控 memory.pressure
cat /sys/fs/cgroup/test/memory.pressure
```

<br />

*** ** * ** ***

<br />

## 四、memcg 的内核实现：关键数据结构

<br />

### 4.1 mem_cgroup 结构

<br />

内核中，每个 cgroup 的内存状态由 `struct mem_cgroup` 表示（位于 `mm/memcontrol.c`）：

```c
struct mem_cgroup {
 struct cgroup_subsys_state css; // 嵌入的 cgroup 状态

 /* 内存统计 */
 atomic_long_t memory[NR_MEMCG_TYPE]; // 当前用量
 atomic_long_t memory_max[NR_MEMCG_TYPE]; // 上限
 atomic_long_t memory_min[NR_MEMCG_TYPE]; // 下限

 /* 页面统计 */
 struct mem_cgroup_stat stat; // 统计信息
 struct mem_cgroup_reclaim reclaim; // 回收状态

 /* 树形结构 */
 struct rb_node memcg_id_node; // ID 红黑树节点
 struct list_head memcg_all_children; // 所有子节点

 /* OOM */
 struct cgroup_oom_policy oom_policy; // OOM 控制
 wait_queue_head_t oom_waitq; // OOM 等待队列
};
```

<br />

关键点：  

- `css` 是所有 cgroup 控制器的基础结构，嵌在 `mem_cgroup` 里  

- `memory[NR_MEMCG_TYPE]` 区分了 **anonymous** （匿名页）和 **file** （文件页）两类统计  

- `oom_waitq` 是 OOM 发生时进程等待的队列

### 4.2 页面分配hook：mem_cgroup_try_charge

<br />

每次页面分配时，内核通过 `mem_cgroup_try_charge()` 检查是否超过 cgroup 上限：

```c
// 简化版逻辑
int mem_cgroup_try_charge(struct page *page, struct mem_cgroup *memcg,
 unsigned int nr_pages)
{
 struct mem_cgroup *target;

 // 获取当前进程所属的 memcg
 target = get_mem_cgroup_from_current();

 // 超过上限？
 if (atomic_long_add_return(nr_pages, &target->memory[MEM_CGROUP_TYPEAnon])
 > READ_ONCE(target->memory_max[MEM_CGROUP_TYPEAnon])) {
 // 尝试回收
 try_to_reclaim(target, nr_pages);
 // 回收后仍然超限 → OOM
 if (atomic_long_read(&target->memory[MEM_CGROUP_TYPEAnon]) >
 READ_ONCE(target->memory_max[MEM_CGROUP_TYPEAnon])) {
 goto force_oom;
 }
 }

 // 成功，关联页面到 memcg
 page->memcg = target;
 return 0;

force_oom:
 mem_cgroup_oom(target);
 return -ENOMEM;
}
```

<br />

### 4.3 OOM Killer 集成

<br />

memcg 的 OOM 与全局 OOM Killer 协同工作，但只杀当前 cgroup 内的进程：

```c
static void mem_cgroup_oom(struct mem_cgroup *memcg)
{
 // 标记该 memcg 处于 OOM 状态
 atomic_inc(&memcg->under_oom);

 // 如果禁用了 oom kill，等待内存释放
 if (READ_ONCE(memcg->oom_policy.oom_kill_disable)) {
 wake_up(&memcg->oom_waitq);
 return;
 }

 // 触发 OOM Killer（只选该 memcg 内的进程）
 mem_cgroup_select_oom_victim(memcg);
}
```

<br />

### 4.4 层级回收（Hierarchical Reclaim）

<br />

memcg 支持**层级回收** ：当一个 cgroup 超限，内核会先尝试回收**其所有子 cgroup**的内存，再考虑杀进程。这保证了"父 cgroup 设置的总上限"能被遵守：

```c
static void reclaim_high(struct mem_cgroup *memcg, unsigned long nr_pages)
{
 // 从叶子节点开始向上回收
 struct mem_cgroup *parent = parent_memcg(memcg);

 if (parent)
 reclaim_high(parent, nr_pages);

 // 执行具体回收操作
 try_to_reclaim(memcg, nr_pages);
}
```

<br />

*** ** * ** ***

<br />

## 五、wandos 中的内存隔离思路

<br />

wandos 目前没有完整的 cgroup 实现，但内存管理架构（`kernel/memory/`）中已经具备了一些基础能力，可以作为未来实现 memcg 的参考：

### 5.1 buddy 分配器的 per-region 统计

<br />

wandos 的 buddy allocator 按 **region** 管理物理内存，每个 region 可以单独统计分配量：

```c
// memory/buddy.cpp
struct MemRegion {
 uint64_t base; // 起始物理地址
 uint64_t size; // 大小
 uint64_t allocated; // 已分配量 ← 可作为 cgroup 的 per-region 上限依据
 uint32_t flags;
};
```

<br />

### 5.2 进程级别的内存上限

<br />

wandos 的 `Process` 结构体已经有 `memory_limit` 字段：

```c
// process/process.h
class Process {
 uint64_t memory_limit; // 该进程的内存上限
 uint64_t memory_used; // 当前已用
 // ...
};
```

<br />

`memory_used` 在每次页面分配时递增，在 `ProcessManager::free_pages()` 时递减。当 `memory_used > memory_limit` 时拒绝分配——这正是 memcg `memory.max` 的简化版。

### 5.3 slab cache 的 per-cgroup 思想

<br />

Linux memcg 会单独统计每个 cgroup 的 slab 使用量（`/sys/fs/cgroup/memory.current` 中的 `slab` 字段）。wandos 的 slab allocator（`kernel/memory/slab.cpp`）已经支持按 cache 分类统计，为未来实现 per-cgroup slab accounting 打下基础。

*** ** * ** ***

<br />

## 六、实战：用 cgroup 限制容器内存

<br />

让我们用一个完整例子，展示如何用 cgroup v2 限制一个进程的内存：

```bash
#!/bin/bash
# memcg_demo.sh --- memcg 内存限制演示

set -e

CGROUP_NAME="memcg_limit_demo"
MEMORY_LIMIT="80M" # 允许最多 80MB
TEST_ALLOC="100M" # 尝试分配 100MB

# 创建 cgroup（使用统一层级）
sudo mkdir -p /sys/fs/cgroup/$CGROUP_NAME

# 设置内存上限
echo "$MEMORY_LIMIT" | sudo tee /sys/fs/cgroup/$CGROUP_NAME/memory.max

# 禁止 OOM kill（改为等待）
echo "1" | sudo tee /sys/fs/cgroup/$CGROUP_NAME/memory.oom_control

# 查看当前进程
echo "=== 当前 shell 的 cgroup ==="
cat /proc/self/cgroup

# 将当前进程加入 cgroup
echo $$ | sudo tee /sys/fs/cgroup/$CGROUP_NAME/cgroup.procs

echo "=== 已加入 cgroup ==="
cat /proc/self/cgroup

echo "=== memory.max ==="
cat /sys/fs/cgroup/$CGROUP_NAME/memory.max

echo "=== memory.current ==="
cat /sys/fs/cgroup/$CGROUP_NAME/memory.current

echo ""
echo "=== 尝试分配 $TEST_ALLOC 内存 ==="
python3 -c "
import os
alloc_size = ${TEST_ALLOC//M/} * 1024 * 1024
try:
 buf = bytearray(alloc_size)
 print(f'分配成功: {alloc_size} bytes')
except MemoryError as e:
 print(f'分配失败: {e}')
"

echo ""
echo "=== 再次查看 memory.current ==="
cat /sys/fs/cgroup/$CGROUP_NAME/memory.current

# 清理
echo "=== 清理 cgroup ==="
sudo rmdir /sys/fs/cgroup/$CGROUP_NAME
```

<br />

运行效果：进程会进入 OOM 等待状态（因为 `oom_kill_disable=1`），`memory.current` 会保持在 `memory.max` 附近。

*** ** * ** ***

<br />

## 总结：memcg 的核心价值

<br />

memcg 不只是"限制内存"，它提供了一套**进程资源隔离的基础设施**：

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

机制 作用 **cgroup 树** 层级继承 父子资源控制，可层层收紧 **memory.max** 硬上限 超限触发回收或 OOM **memory.min** 软下限 保证关键服务的最小内存 **memory.swap.max** swap 上限 防止过多使用 swap **oom_control** OOM 行为 选杀进程 or 等待 **page cache accounting** 分类统计 区分 anon vs file 内存   

理解 memcg 的设计，对我们设计 wandos 的资源隔离方案（per-process memory limit、OOM handling）有直接帮助。下一篇文章我们将探讨 **进程间通信（IPC）**——管道、消息队列、共享内存——看看 Linux 和 wandos 如何在多核环境里安全地传递数据。

*** ** * ** ***

<br />

**作者** ：Dean  

**相关项目** ：wandos  

**系列目录**：从零写OS内核 --- 目录

> <br />
>
> 系列说明：本文为"从零写OS内核"系列第256篇，结合 Linux 原理与 wandos 源码（zhangfuwen/wandos）深入解析操作系统核心概念。wandos 当前覆盖：内存管理（buddy/slab/paging）、进程调度（scheduler/elf）、文件系统（VFS/ext2/memfs）、系统调用、中断与SMP。
>
