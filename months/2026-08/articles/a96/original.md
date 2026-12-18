# 【性能优化】动态内存分析篇

面向低性能 Android 嵌入式设备，系统讲解动态内存的趋势观测、根因定位、自动化回归与 7×24 小时稳定性验收。

ANDROID PERFORMANCE · MEMORY

## 动态内存分析
从定位到 7×24 小时验收

面向低性能 Android 嵌入式设备，建立从趋势观测、根因定位到自动化回归与长期验收的完整闭环。

**11** 分析维度**3** 级质量门禁**7×24** 长期验证

**适用范围** 本文的次数、时长和阈值是工程示例，不是 Android 平台通用标准；落地时应按设备 SKU、业务负载和无泄漏基线重新校准。

## 一、背景

本文聚焦低性能 Android 嵌入式设备。内存问题之所以更容易演变为卡顿、进程重启或系统不稳定，主要有三类约束：

1.**性能余量有限** ：CPU、内存与 I/O 余量较小，分配峰值、频繁 GC 与进程竞争更容易放大为卡顿或 LMK。

2.**升级困难** ：出货后物理内存不可升级，只能靠 OTA 优化软件侧。

3.**持续运行** ：缺少自然重启窗口，泄漏和缓存可能累积数天甚至数月。

静态内存优化只能回答开机或某一时刻的占用是否合理；真正的考验是连续使用数小时、上百次功能切换后，内存能否回到稳定基线。

这引出三个核心问题：

• 如何识别正常波动与不可逆增长？

• 增长发生在哪一层，如何定位根因？

• 修复后如何自动回归，并证明长期运行仍然稳定？

![](articles/a96/images/a96-001.png)

图 1｜动态内存三大挑战

## 二、判断异常：看趋势，而不是单点

动态内存分析，是按固定间隔或关键事件采集内存时间序列，并结合场景标记判断变化趋势。静态分析回答"某一时刻占用多少"；动态分析回答"为何增长、能否回落、何时趋稳"。

五个关键特征：

•**斜率** ：单位时间的增长速率。持续为正则存在泄漏。

•**峰值** ：操作序列中的最大占用，决定极端场景是否触发 LMK。

•**回收率** ：静置后回落基线的比例。允许合理缓存，但必须稳定而非持续上升。

•**渐近线** ：长期运行后曲线是否趋平——这是 7×24 的核心判据。

•**拐点** ：增长模式突变的位置，帮助定位触发源。

这五个特征先回答"是否异常"；确认异常后，再进入分层定位。

![](articles/a96/images/a96-002.png)

图 2｜动态内存观测模型

## 三、分层定位：先定方向，再下钻

工具不是并列使用，而是按"进程趋势 → Java 对象 → 分配热点 → Native 调用栈"逐层收敛：

**dumpsys meminfo** --- 回答"涨在 Java 还是 Native"，连续采样、分项对比。PSS 适合评估进程对整机的分摊占用；高频趋势采样可同时记录 RSS，避免只依赖计算成本较高且会受共享页变化影响的 PSS。

**Heap Dump + MAT** --- 回答"涨的是什么对象、被谁持有"，两次 dump 对比，Histogram + Path to GC Roots 定位。

**Profiler / Allocation Tracker** --- 回答"分配频率和热点在哪里"，录制分配栈，按次数排序 Top 20。

**Perfetto heapprofd** --- 回答"Native 分配来自哪行代码"，调用栈记录，total size 排序定位 C/C++ 行。

![](articles/a96/images/a96-003.png)

代码示例 1｜dumpsys、Heap Dump 与 heapprofd

![](articles/a96/images/a96-004.png)

图 3｜工具选择决策树

## 四、系统排查：十一维度

工具链解决"怎么查"，十一维度解决"查什么"。从对象、运行时、系统资源到工程治理逐项排除，避免只盯 Java Heap。

### 1. 内存泄漏

重复进出目标功能 5～10 轮，每轮基线不应抬高。还要关注"不退出"的长期操作——斜率本身就是判据。

**原理** ：GC 不回收是因为从 GC Root 存在强引用链。常见 Root：静态变量、Thread 栈、JNI GlobalRef、Binder 缓存。

**案例** ：Handler 延迟消息在 Fragment 销毁后未清理 → 在 onDestroyView 中移除本组件提交的回调和消息。单例持有 Activity 引用 → 取消跨生命周期持有，只有在语义允许时才使用 Application Context；WeakReference 不能替代生命周期设计。WebView 退出后不回落 → 解除回调与宿主引用，并按生命周期执行 removeAllViews()、destroy()。

**检查清单** ：全局单例是否持有 Activity/View → Listener 是否反注册 → Handler 延迟消息是否清理 → Cursor/Stream 是否关闭 → WebView 是否完整清理 → SDK 是否绑定了 Activity Context。

### 2. 内存抖动

Profiler 曲线出现高频锯齿时需要关注，但不存在适用于所有设备的"GC 间隔小于 2 秒"统一阈值。应结合分配速率、GC 总耗时、暂停时间和丢帧共同判断。

**原理** ：现代 ART 以并发回收为主，典型 GC 只有短暂停顿；但持续高分配仍会提高 GC CPU 开销，并可能因暂停或资源竞争造成丢帧。GC_FOR_ALLOC 在典型现代 ART 上已较少见，不应作为唯一判据。

**案例** ：onDraw 中 new Paint()/new Path() → 成员变量复用。列表 onBindViewHolder 中 String.format() → 预格式化。主线程解析大型 JSON → 后台流式解析，峰值从 45MB 降至 12MB。

### 3. Native 内存

Native Heap 持续增长但 Java Heap 平稳。

**案例** ：4K 视频播放后 Native +160MB 不回落，渲染线程持有 buffer 比 release 晚几帧。OpenGL 纹理每次预览创建 3 个且未在 Surface 销毁时释放 → 在 onSurfaceTextureDestroyed 中显式 glDeleteTextures。

### 4. Binder 事务

大 Parcel 和高频事务消耗 kernel binder buffer 和收发双方临时内存。

**案例** ：Binder 事务缓冲区当前通常为每进程 1MB，且由该进程正在进行的事务共享；单次大对象容易触发 TransactionTooLargeException。可将 512KB 设为项目预警线而非平台上限，并改为分批、文件描述符或共享内存传输。列表每 Item 发一次 Binder 查询 → 批量查询 + 本地缓存。

### 5. DMA-BUF 与图形内存

**方法** ：dmabuf_dump + dumpsys SurfaceFlinger 追踪 buffer 生命周期。

**案例** ：多窗口叠加 DMA 增加 12 个 buffer（~45MB allocator），关闭部分窗口后 4 个残留——Camera session 关闭与 Surface 销毁时序偏差。

### 6. 多进程

同时采集主进程、WebView renderer、后台 service。

**案例** ：主进程优化后整体可用内存反而下降——WebView 子进程被提前初始化，PSS +35MB。

### 7. 第三方 SDK

对每个 SDK 做"集成 vs 不集成"的单变量对比，形成 SDK 内存台账。

**案例** ：某 SDK 在 Application.onCreate 初始化时分配 18MB Native 缓存和 4 条线程，只在特定场景使用 → 懒加载。某 SDK 内部静态 HashMap 缓存所有 Activity → 升级版本改用 WeakHashMap。

### 8. 线程池累积

线程数随使用时间增长，ThreadLocal 持有的缓冲区不释放。

**案例** ：newCachedThreadPool() 高峰创建 120+ 条线程，每条栈 1MB + ThreadLocal 200KB → 有界线程池（max 8）并清理 ThreadLocal，Stack 和 Native 下降约 130MB。

### 9. 低内存与 LMK

通过受控内存压力测试验证降级与恢复路径，不建议把修改 LMK minfree 当作通用应用测试方法；Android 10+ 的 lmkd 通常基于 PSI 判断压力，具体策略还可能被 OEM 调整。

**案例** ：多任务并发下应用未释放可重建缓存，后台留存能力明显下降。优化后在 TRIM_MEMORY_UI_HIDDEN / TRIM_MEMORY_BACKGROUND 等仍有效的生命周期信号到来时释放 UI 与可重建缓存，并验证前台恢复成本。注意：运行态 TRIM_MEMORY_RUNNING_* 常量已在 API 35 废弃，且从 API 34 起不再下发，不能作为新系统上的验收前提。

### 10. GC 策略

logcat GC 事件时间线判断是回收延迟还是实际泄漏。

**案例** ：PSS 回落延迟 45 秒时，先结合 GC 日志、对象存活与 RSS/PSS 判断是回收时机、共享页变化还是实际泄漏。应用层不应把"调小堆上限"当作通用修复；若是可控的系统镜像或 OEM 参数调整，也必须联动验证 OOM、启动耗时、GC CPU 与整机压力。

### 11. 序列化开销

**案例** ：800KB JSON 主线程解析峰值 8MB（Gson 产生大量 LinkedTreeMap$Node）→ Moshi 流式解析 + 后台线程，峰值降至 2.5MB。

## 五、自动化回归：Master-Agent 模式

一次性定位和修复只建立了当前基线，不能阻止后续版本回归。要把场景执行、持续采样、增量判定和失败留证纳入 CI，可将"执行"和"分析"拆为两个角色：

•**Master** ：场景编排和操作驱动。写入事件 marker（scene_start / scene_end），不关心分析。

•**Agent** ：通过 adb 持续采样，读取 marker 切分窗口，场景结束立刻增量判定，FAIL 时自动 heap dump。

两者通过设备上的事件文件解耦通信。

![](articles/a96/images/a96-005.png)

图 5｜Master-Agent 自动化检测架构

核心代码结构：

![](articles/a96/images/a96-006.png)

代码示例 2｜Master 场景编排

![](articles/a96/images/a96-007.png)

代码示例 3｜Agent 采样与判定

阈值通过无泄漏版本跑 10 次校准：threshold = median_noise + 3 × MAD_noise。

CI 集成：python3 mem_agent.py & python3 mem_master.py; wait $!，Agent 退出码 0=通过，1=存在泄漏。

![](articles/a96/images/a96-008.png)

图 6｜CI/CD 自动化检测流水线

边界：自动化回答"是否又涨了、涨了多少"，不回答"涨在哪里、怎么修"。FAIL 时自动 heap dump 供后续分析。

## 六、长期验证：从短时通过到趋势趋稳

短时自动化回归能发现快泄漏，却难以覆盖定时器、队列和缓存等小时级累积。7×24 稳定性验证因此补上"长时间、低强度、混合场景"这一层。

7×24 小时测试设计（下列阈值为示例，需按设备 SKU、业务负载和无泄漏基线校准）：

• 白天模拟正常使用（每小时 6 个场景循环），夜间低强度（待机模式）

• 每 5 分钟采集全进程 PSS + 整机 meminfo

• 判定：PSS 在 144--168h 阶段斜率应趋零

三个判定指标：

1.**斜率** ：144--168h 线性回归斜率 ≤ 0.1MB/h（每天 ≤ 2.4MB）。

2.**峰谷差** ：波动范围在基线 ±15% 内。

3.**不可逆增长** ：无"涨上去就下不来的平台"。

快泄漏与慢泄漏来源不同：

**快速泄漏（分钟级）** ：Activity/Fragment 直接引用、一次性加载过大、Media/Bitmap 未释放、回调未反注册。

**慢泄漏（小时级）** ：定时器/心跳产生的累积对象、日志缓冲区和事件列表、ThreadLocal 累积、上报队列。两者根因和排查路径不同，不能混用同一种诊断方式。

**案例** ：7×24 小时测试 PSS 每天增约 8MB。排查发现 30 秒定时器每次请求将结果追加到全局 LinkedList，从未清理，7×24 小时累积 20160 条。修复：上限 100 条，超出淘汰最早记录。

## 七、验收闭环：三级质量门禁

把前面的单场景诊断、全流程回归和长期验证收束为三级门禁（次数、时长与阈值均应按设备 SKU 和历史噪声校准）：

•**L1 单场景** ：单场景重复 10 轮 / ~15min，每轮基线不抬高。每次提测必须通过。

•**L2 全流程** ：所有主流程依次 1 轮 / ~30min，各场景 Δ < 阈值，无交叉泄漏。发版前必须通过。

•**L3 长期** ：混合场景循环 + 待机 7×24 小时，144--168h 斜率趋零。大版本或内存相关改动必须通过。

通过条件：增长可控 + 不转移成本（操作耗时/GC/CPU 无退化）+ 可复现 + 异常有因可查。

常见伪收益：延迟创建但不回收 → 只延迟不减少；缓存上限过低 → 抖动加剧；调大堆上限 → 挤占其他进程；hide() 当 release() → 不可见不等于 Buffer 已释放。

## 结语

完整闭环依次是：先看趋势识别异常，再按工具链和十一维度定位根因，修复后进入 Master-Agent 回归，最后用 7×24 小时长期曲线验收。对低性能设备而言，目标不是追求某个绝对数值，而是让峰值可控、回收可证、趋势趋稳、回归可重复。

## 参考资料

01. Android Developers：Manage your app's memory

02. Perfetto：Callstack-based allocation profiling

03. Android Developers：Overview of memory management

04. Android Developers：Memory allocation among processes

05. Eclipse MAT：Heap Dump Analysis

06. AOSP：ART GC overview

07. AOSP：LMKD and PSI

08. Android Developers：Parcelables and bundles

09. AOSP：Graphics --- BufferQueue and DMA-BUF

10. Android Developers：ComponentCallbacks2

Dynamic Memory Analysis · Engineering Playbook
