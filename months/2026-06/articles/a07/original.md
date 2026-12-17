# 为何手机厂商都要优化内核调度

打开任何一台 Android 手机的内核源码，你都能发现大量厂商私有的调度代码：高通的 WALT、联发科的 FPSGO 和 EAS+、各家手机品牌的 VIP 线程标记和选核策略……为什么 Linux 内核有现成的 CFS/EAS 调度...

## 1. 前言

<br />

打开任何一台 Android 手机的内核源码，你都能发现大量厂商私有的调度代码：高通的 WALT、联发科的 FPSGO 和 EAS+、各家手机品牌的 VIP 线程标记和选核策略......为什么 Linux 内核有现成的 CFS/EAS 调度器，这些厂商还要"重复造轮子"？

本文从 Linux 内核调度的底层原理出发，讲清楚这个问题的来龙去脉。

*** ** * ** ***

<br />

## 2. 一、Linux 内核的设计哲学

<br />

在深入技术细节之前，必须先理解 Linux 内核的设计哲学——这直接决定了为什么上游调度器无法满足手机场景。

### 2.1 1.1 "通用性优先"原则

<br />

Linux 内核的首要目标是**在所有硬件和所有场景上表现合理**：

```bash
Linux 服务的场景：
  - 数据中心：数千核 NUMA 机器，数百万并发连接
  - 超级计算机：Top500 中 100% 运行 Linux
  - 桌面/笔记本：开发者日常使用
  - 嵌入式/IoT：路由器、机顶盒、工业控制器
  - 手机/平板：Android 设备
  - 汽车：车机系统
```

<br />

一个调度改动如果只对手机有利而对服务器有害，上游**不会接受**。这不是保守，而是对数十亿设备的责任。

### 2.2 1.2 "机制与策略分离"

<br />

Linux 内核遵循经典的 Unix 设计理念——**内核提供机制（mechanism），用户态决定策略（policy）**：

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

内核提供的机制 用户态/厂商决定的策略 uclamp 接口 哪个任务设多大的 uclamp_min cgroup/cpuset 哪些任务归为"前台"，绑哪些核 sched_setattr() 哪个线程设什么优先级 Energy Model 框架 具体 SoC 的能效参数 PELT 负载追踪 负载数据如何用于调频决策   

内核不会硬编码"UI 线程应该放大核"这种策略，而是提供工具让外部做决策。

### 2.3 1.3 "不接受启发式黑魔法"

<br />

上游内核社区对代码质量有严格要求：

> <br />
>
> "Show me the math, not the heuristic."
>
<br />

厂商的优化往往是基于经验的启发式规则（如"检测到触控事件就提频 500ms"），这类代码在上游审查中通常会被拒绝，因为：

- 无法证明在所有工作负载上都正确
- 魔法数字（500ms、阈值 80%）缺乏理论依据
- 一旦合入，永远需要维护，但只有特定场景受益

<br />

### 2.4 1.4 "演进而非革命"

<br />

上游调度器的演进是渐进式的：

```bash
2007: CFS 取代 O(1) 调度器 --- 引入公平性
2018: EAS 合入 --- 引入能效感知
2019: uclamp 合入 --- 引入性能/功耗钳制
2020: UTIL_EST --- 改善负载响应
2023: EEVDF 取代 CFS --- 改善延迟保证
2024: DL server --- CFS 任务获得带宽保证
```

<br />

每一步都经过数年讨论、数十轮 review、数千次测试。相比之下，厂商可以一个版本就上线全新调度策略，因为他们只需要在自家 SoC 上验证。

### 2.5 1.5 总结：设计哲学的必然结果

<br />

```bash
通用性优先 → 不能为手机特化
机制策略分离 → 不硬编码"UI线程优先"
拒绝启发式 → 厂商经验规则进不了上游
渐进演进 → 跟不上每年一代的手机 SoC 节奏
```

<br />

**这不是 Linux 内核的"缺陷"，而是服务数十亿异构设备的必然选择。手机厂商的优化恰恰是在这个通用基座之上，针对特定硬件和场景的"最后一公里"定制。**

*** ** * ** ***

<br />

## 3. 二、Linux 内核调度的现状

<br />

### 3.1 2.1 EEVDF：当前的公平调度算法

<br />

Linux 6.6 开始，CFS（Completely Fair Scheduler）正式被 **EEVDF（Earliest Eligible Virtual Deadline First）** 取代。核心思想是：

- 每个任务有一个 **vruntime** （虚拟运行时间）和 **deadline**（虚拟截止时间）
- 调度器总是选择 deadline 最小的 eligible 任务运行
- 高权重任务 deadline 更紧迫，被调度更频繁，获得更多 CPU 时间

<br />

```bash
deadline = vruntime + slice / weight
```

<br />

权重越大 → 虚拟时间片越短 → deadline 越紧 → 调度越频繁。

与旧 CFS 相比，EEVDF 的改进在于：所有任务使用相同的物理时间片（默认 3ms），通过调度频率而非单次运行时长来区分优先级，提供了**更好的延迟保证**。

### 3.2 2.2 PELT：负载追踪机制

<br />

**PELT（Per-Entity Load Tracking）** 是内核追踪每个任务和 CPU 利用率的机制。它为每个调度实体维护三个关键指标：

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

指标 累积条件 用途 `load_avg` 在队列上 负载均衡 `runnable_avg` 可运行 CPU 过载判断 `util_avg` 正在执行 **驱动 DVFS 调频**   

PELT 使用**指数加权移动平均**，半衰期约 32ms：

```bash
新值 = 旧值 × y^p + 新贡献
其中 y^32 = 0.5
```

<br />

这意味着 32ms 前的历史贡献衰减到一半，既记忆了历史，又能反映最新变化。

### 3.3 2.3 EAS：能效感知调度

<br />

**EAS（Energy Aware Scheduling）** 在任务唤醒时选择能耗最低的 CPU。其核心函数 `find_energy_efficient_cpu()` 的算法是：

```bash
对每个性能域（大核/中核/小核）:
    1. 假设把任务放入，模拟 CPU 利用率
    2. 通过能量模型（EM）查表计算功耗
    3. 比较能耗增量（delta energy）
选择 delta 最小的 CPU
```

<br />

EAS 依赖 PELT 提供的 `util_avg` 来模拟放入任务后的 CPU 利用率。

### 3.4 2.4 schedutil：基于利用率的调频

<br />

`schedutil` 是 Linux 内核的 CPU 调频策略，直接消费 PELT 数据：

```bash
目标频率 = util / capacity × f_max
```

<br />

利用率越高，频率越高。这是一个**被动响应**模型——先有负载，再提频率。

### 3.5 2.5 uclamp：利用率钳制

<br />

uclamp 为每个任务设置利用率的"地板"和"天花板"：

```bash
uclamp_min = 600  → 该任务的利用率不低于 600/1024 ≈ 58%
                   → 调频器至少给 58% 的频率
                   → EAS 选核时小核放不下，必须走大核

uclamp_max = 300  → 利用率不超过 30%，限温省电
```

<br />

这是上游提供的**通用性能/功耗控制接口** ，任何用户态程序都可以通过 `sched_setattr()` 设置。

*** ** * ** ***

<br />

## 4. 三、手机场景的特殊挑战

<br />

以上机制在服务器和桌面上表现良好，但在手机场景面临严重不足：

### 4.1 3.1 延迟敏感度极高

<br />

手机用户对卡顿的感知阈值是 **1 帧（16.6ms@60Hz / 8.3ms@120Hz）**。而：

- PELT 半衰期 32ms，负载从 0 拉满需要 ~100ms 收敛
- 从滑动开始到频率升上来，可能已经丢了好几帧

<br />

### 4.2 3.2 内核不理解"哪个任务重要"

<br />

```bash
Linux 内核视角：所有 CFS 任务通过 nice 值区分，平等竞争

手机现实：
  UI 主线程（必须保帧率）
  > RenderThread（渲染管线）
  > SurfaceFlinger（合成）
  > Binder（IPC）
  > 后台同步/推送（无所谓延迟）
```

<br />

内核没有"前台 App""UI 线程""游戏渲染线程"这些语义，不知道该优先保障谁。

### 4.3 3.3 大小核异构调度复杂

<br />

手机 SoC 通常有 3 簇 CPU（如 1 超大核 + 3 大核 + 4 小核），性能差异巨大。EAS 的能量模型虽然能感知异构，但：

- 不知道这一帧的预算时间是多少
- 不知道当前是否正在触控交互
- 不知道游戏场景需要多少算力

<br />

### 4.4 3.4 调频反应滞后

<br />

schedutil 是"被动型"——任务跑起来了、利用率上去了、PELT 收敛了，频率才提上来。手机需要的是"预测型"——知道马上要渲染一帧，提前拉高频率。

*** ** * ** ***

<br />

## 5. 四、Android 调度的混乱历史

<br />

### 5.1 4.1 早期：各自为政

<br />

在 Android 内核 GKI 统一之前（~2020 年前），每家 SoC 厂商直接修改内核调度器源码：

```bash
高通：直接替换 PELT 为 WALT，大面积修改 fair.c
MTK：在 fair.c 中插入 EAS 扩展代码，加入 FPSGO 帧感知
Google：维护 Android Common Kernel，尝试合入 EAS 到上游
手机厂商：在 SoC 厂商代码基础上再打补丁
```

<br />

结果是：

- 同一个 `fair.c` 文件，高通版和 MTK 版面目全非
- 内核升级极度困难——每次上游更新，厂商要重新 merge 海量冲突
- 安全补丁无法及时推送——改动太多，无法直接 cherry-pick
- Bug 修复不可复用——高通修了一个调度 bug，MTK 用不上

<br />

### 5.2 4.2 碎片化的代价

<br />

```bash
上游内核 5.4 发布 → Google ACK 适配 → 高通 fork → 手机厂商 fork
                                    → MTK fork  → 手机厂商 fork

每层都有大量私有修改，形成"fork 树"：
  - 同一个安全漏洞需要修 N 次
  - 手机通常只能获得 2-3 年内核更新
  - 不同设备运行完全不同的调度代码
```

<br />

*** ** * ** ***

<br />

## 6. 五、GKI 如何解决混乱

<br />

### 6.1 5.1 GKI（Generic Kernel Image）架构

<br />

Google 从 Android 12 (kernel 5.10) 开始强推 GKI：

```bash
┌─────────────────────────────┐
│  GKI 内核镜像（Google 统一编译）│  ← 所有设备相同，不可修改
├─────────────────────────────┤
│  Vendor Hook 接口            │  ← 预定义的扩展点
├─────────────────────────────┤
│  Vendor 模块 (.ko)           │  ← 厂商私有逻辑，模块化加载
└─────────────────────────────┘
```

<br />

**核心规则：厂商不能修改 GKI 内核源码，只能通过 vendor hook 注入逻辑。**

### 6.2 5.2 Vendor Hook 机制

<br />

GKI 在调度器的关键路径上预埋了 `trace_android_rvh_*` hook 点：

```c
// fair.c 中的选核路径：
int ret = -1;
trace_android_rvh_select_task_rq_fair(p, prev_cpu, sd_flag, wake_flags, &target_cpu);
if (target_cpu >= 0)
    return target_cpu;  // 厂商接管，跳过原生逻辑

// 原生 EAS 逻辑（厂商不处理时的 fallback）
find_energy_efficient_cpu(p, prev_cpu, sync);
```

<br />

```c
// pelt.c 中的负载追踪：
int ret = -1;
trace_android_rvh_update_load_avg_se(now, cfs_rq, se, &ret);
if (ret != -1)
    return ret;  // 厂商接管 PELT 计算

// 原生 PELT 逻辑
___update_load_sum(...);
```

<br />

### 6.3 5.3 GKI 解决了什么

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

问题 GKI 前 GKI 后 内核碎片化 每家内核面目全非 统一 GKI 镜像 + 模块化厂商代码 安全更新 需要各家适配 Google 直接推送 GKI 更新 厂商优化 魔改源码，升级困难 通过 hook 注入，与 GKI 解耦 上游合入 几乎不可能 通用优化可合入 GKI，特化逻辑留 hook   

*** ** * ** ***

<br />

## 7. 六、高通与 MTK 如何通过 GKI 扩展调度

<br />

### 7.1 6.1 高通方案：WALT（Window Assisted Load Tracking）

<br />

#### 核心思想

<br />

用**滑动窗口取最大值**替代 PELT 的指数衰减：

```bash
PELT: 历史贡献按 y^n 衰减，平滑但响应慢
      → 适合稳定负载（服务器数据库）

WALT: 在最近 N 个窗口中取最大需求值，激进但响应快
      → 适合突发负载（手机触控/App 启动）
```

<br />

#### 使用的 Hook

<br />

```bash
数据采集层（替代 PELT）:
  android_rvh_update_load_avg_se      → WALT 窗口计算
  android_rvh_update_load_avg_cfs_rq  → WALT CPU 统计
  android_rvh_enqueue_task / dequeue  → WALT 记账
  android_rvh_tick_entry              → WALT 窗口滚动

决策层:
  android_rvh_select_task_rq_fair     → WALT 选核
  android_rvh_cpu_overutilized        → WALT 过载判断
  android_vh_map_util_freq            → WALT 调频
  android_rvh_find_busiest_queue      → WALT 负载均衡
```

<br />

#### 架构

<br />

```bash
android_rvh_select_task_rq_fair
    → walt_select_task_rq_fair()
        → walt_find_energy_efficient_cpu()
            → 使用 WALT 窗口数据而非 PELT util_avg
            → 结合 SchedTune/uclamp 做大小核决策
```

<br />

### 7.2 6.2 MTK 方案：DPT + EAS+ + FPSGO

<br />

MTK 的方案是多层协作：

#### DPT（Dynamic Performance Tuning）--- 替代 PELT

<br />

```c
// 通过 android_rvh_update_load_avg_se 注入
void mtk_update_load_avg_se(...) {
    mtk_update_load_sum(cpu, now, ...,
        dpt_rq->global_clock_ratio[NON_S],    // S 曲线频率补偿
        dpt_rq->global_clock_ratio[S_COEF1],
        dpt_rq->global_clock_ratio[S_COEF2],
        ...);
    *ret = 0;  // 跳过原生 PELT
}
```

<br />

DPT 的特色是引入了**非线性频率-性能映射（S 曲线）**：高频段能效比急剧下降，线性模型会高估高频的性能收益，S 曲线更精确。

#### EAS+（增强版选核）

<br />

```c
// 通过 android_rvh_select_task_rq_fair 注入
void sched_select_task_rq_fair_hook(...) {
    // 多层策略依次执行：
    vip_loom_select_task_rq_fair_hook(p, target_cpu, &flag);   // VIP 线程
    task_turbo_select_task_rq_fair_hook(p, target_cpu);         // 加速任务
    mtk_find_energy_efficient_cpu(..., target_cpu, reason);     // MTK EAS+
}
```

<br />

#### FPSGO（Frame-rate Performance and Schedule GOvernor）

<br />

FPSGO 不直接挂调度 hook，而是**间接控制**：

```bash
SurfaceFlinger → 帧信息 → FPSGO
                              ├── FSTB: 计算目标帧率 → 帧预算时间
                              ├── FBT:  帧预算 → 需要的 CPU 频率
                              └── 输出:
                                   ├── uclamp_min (per-task)  → 影响 EAS 选核
                                   ├── android_vh_map_util_freq → 修改调频
                                   └── cpufreq min/max → 频率地板
```

<br />

FPSGO 是**帧感知的性能控制器**——知道"下一帧需要多少算力"，提前拉频，而不是等 PELT 慢慢收敛。

### 7.3 6.3 选核路径对比

<br />

```bash
原生 Linux:
  select_task_rq_fair() → find_energy_efficient_cpu()
                           → 读 PELT util_avg
                           → 能量模型计算
                           → 选最省电的 CPU

高通:
  android_rvh_select_task_rq_fair → walt_select_task_rq_fair()
                                    → 读 WALT 窗口需求
                                    → 高通版能效选核
                                    → 跳过原生 EAS

MTK:
  android_rvh_select_task_rq_fair → sched_select_task_rq_fair_hook()
                                    → VIP/Loom/Turbo 多层策略
                                    → mtk_find_energy_efficient_cpu()
                                    → 读 DPT 增强的 PELT
                                    → 跳过原生 EAS
```

<br />

*** ** * ** ***

<br />

## 8. 七、各调度方案的优劣势对比

<br />

### 8.1 7.1 负载追踪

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

<br />

PELT（上游） WALT（高通） DPT（MTK） 算法 指数衰减移动平均 滑动窗口取最大值 PELT + S 曲线频率补偿 响应速度 慢（32ms 半衰期） 快（一个窗口即反映） 中等（改良 PELT） 稳定性 高（平滑） 低（可能过度反应） 中等 功耗 省电（保守） 偏高（激进） 中等 适合场景 稳态负载 突发负载、交互 兼顾两者 复杂度 O(1) 更新 O(1) 更新 O(1) 更新   

### 8.2 7.2 选核策略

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

EAS（上游） WALT 选核（高通） EAS+（MTK） 目标 最小能耗增量 性能优先 + 能效兼顾 帧感知 + 能效 输入数据 PELT util_avg WALT demand DPT util + VIP flag 任务分类 无（平等对待） TopApp boost VIP/Loom/Turbo 多级 帧感知 无 有限 FPSGO 深度集成 通用性 最强 仅手机 仅手机   

### 8.3 7.3 调频策略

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

schedutil（上游） 高通调频 MTK FPSGO/FBT 模型 被动：f = util/cap × f_max 混合：WALT 窗口 + boost 预测：帧预算 → 目标频率 响应 跟随 PELT 变化 跟随 WALT（更快） 提前拉频（最快） 功耗 最省 中等 中等（但帧率稳定） 帧率保障 弱 中 强   

*** ** * ** ***

<br />

## 9. 八、为什么上游不直接合入这些方案

<br />

### 9.1 8.1 通用性 vs 特化

<br />

Linux 内核服务的场景远超手机：

```bash
服务器：数千核 NUMA 机器，追求吞吐量和公平性
桌面：几十个应用混合运行，追求响应性
嵌入式：资源极度受限，追求确定性
手机：异构 SoC，追求帧率和功耗平衡
```

<br />

一个在手机上提升帧率的优化（如"窗口取最大值"），可能导致服务器数据库工作负载的功耗飙升。

### 9.2 8.2 硬件紧耦合

<br />

```bash
MTK DPT 的 S 曲线系数 → 每颗 SoC 不同，需要实测标定
高通 WALT 的窗口参数 → 根据微架构特性调优
FPSGO 的帧预算计算 → 依赖 GPU/Display pipeline 延迟
```

<br />

这些参数**换一代 SoC 就要重新调**，不可能写入通用内核。

### 9.3 8.3 缺乏通用语义

<br />

上游内核没有：

- "前台 App" 的概念
- "渲染帧" 的概念
- "游戏场景" 的概念
- "触控事件" 的概念

<br />

这些是 Android Framework 层面的概念，内核只看到 task_struct。厂商通过 vendor data 字段和 hook 注入这些语义，但这些不属于通用 Linux 内核的职责。

### 9.4 8.4 商业竞争

<br />

调度优化直接影响跑分和用户体验口碑，是 SoC 厂商的核心竞争力。高通 WALT 和 MTK FPSGO 都不会开源到上游——否则竞争对手可以直接使用。

### 9.5 8.5 上游的解决方式

<br />

上游不是"不解决"手机问题，而是用**通用机制 + 可扩展接口**的方式：

```bash
手机需要性能保障 → 上游提供 uclamp（通用接口）
手机需要快速响应 → 上游提供 UTIL_EST（通用估算）
手机需要延迟保证 → 上游提供 EEVDF + DL server（通用机制）
手机需要大小核感知 → 上游提供 EAS + Energy Model（通用框架）
```

<br />

**上游提供"能力"，厂商通过 hook 实现"策略"。**

*** ** * ** ***

<br />

## 10. 九、全景架构图

<br />

```bash
┌─────────────────────────────────────────────────┐
│           用户态 / Framework 层                    │
│  PowerHAL / SurfaceFlinger / ActivityManager      │
│     ↓ uclamp  ↓ cgroup  ↓ 帧信息  ↓ sched_attr  │
├─────────────────────────────────────────────────┤
│           厂商 Vendor 模块层 (.ko)                 │
│                                                   │
│  ┌─────────────┐  ┌──────────────┐              │
│  │ 高通 WALT    │  │ MTK DPT/EAS+ │              │
│  │  窗口统计    │  │  S曲线PELT   │              │
│  │  WALT选核    │  │  VIP/Turbo   │              │
│  └──────┬──────┘  └──────┬───────┘              │
│         │                 │                       │
│  ┌──────┴─────────────────┴───────┐              │
│  │     FPSGO (MTK) / Game Opt      │              │
│  │     帧感知 → uclamp/调频控制      │              │
│  └──────────────────────────────────┘              │
├─────────────────────────────────────────────────┤
│         GKI Vendor Hook 接口层                     │
│  android_rvh_select_task_rq_fair                  │
│  android_rvh_update_load_avg_se                   │
│  android_vh_map_util_freq                         │
│  android_rvh_cpu_overutilized                     │
│  android_rvh_find_busiest_queue                   │
│  ... (100+ hook 点)                               │
├─────────────────────────────────────────────────┤
│         Linux GKI 内核（通用，不可修改）             │
│                                                   │
│  EEVDF (公平调度)                                  │
│  PELT (负载追踪)                                   │
│  EAS (能效感知选核)                                 │
│  schedutil (利用率调频)                             │
│  uclamp (利用率钳制)                               │
│  Energy Model (能量模型)                           │
│  load_balance (负载均衡)                           │
└─────────────────────────────────────────────────┘
```

<br />

*** ** * ** ***

<br />

## 11. 十、总结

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

层级 角色 特点 Linux 上游 提供通用框架和机制 正确、可维护、全场景通用 Android GKI 统一内核 + hook 接口 解决碎片化，允许扩展 SoC 厂商 (高通/MTK) 针对硬件优化调度策略 性能竞争力，硬件紧耦合 手机厂商 针对用户体验微调 品牌差异化   

**手机厂商优化内核调度不是因为 Linux 做得"不好"，而是因为手机场景的需求（毫秒级响应、帧感知、异构调度、功耗极致优化）超出了通用操作系统内核的设计范畴。GKI + Vendor Hook 架构在"通用性"和"定制化"之间找到了平衡——统一的内核保证安全和可维护性，模块化的 hook 保留了厂商的优化空间和商业竞争力。**

这不是"重复造轮子"，而是"在统一的底盘上安装不同的发动机调校程序"。
