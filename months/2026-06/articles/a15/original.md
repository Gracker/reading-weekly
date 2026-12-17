# AOSP开源项目日报 2026-06-09：Google 联手 Datadog：解密 Android 15 ProfilingManager 带来的低开销线上调优变革

![](articles/a15/images/a15-001.png)

### 1. 核心背景与痛点

在传统的 Android 生产环境监控中，开发者主要依赖 Datadog 的 RUM 监控高层级的应用健康度（如页面首次渲染时间、ANR 率、CPU 负载和冻结帧等）。然而，当出现线上偶发性的复杂性能回退时，由于缺乏代码级（Code-level）的系统底层上下文，团队很难精准定位导致问题的核心代码或具体函数。

### 2. 什么是 ProfilingManager？

ProfilingManager 是 **Android 15** 中引入的一项全新系统服务。它允许应用程序在生产环境（Production）中，以极低的运行时开销，通过编程方式直接收集底层的性能数据。

* **支持的数据类型** ：方法调用栈采样（Call Stack Samples）、字段追踪（Field Traces）、内存堆转储（Java Heap Dumps）以及原生堆分析（Native Heap Profiles）。

* **分析生态** ：支持将生成的追踪文件导出，并直接在 **Perfetto UI** 等可视化分析工具中进行深度调试。

### 3. Datadog 集成 ProfilingManager 的核心技术优势

通过统一的观测 API，Datadog 实现了以下 6 大核心能力：

* **精细的阶段诊断（Granular diagnostic phases）** ：直接提供操作系统层级的追踪数据，解决了以往自定义日志与系统服务对齐困难、可见度不足的痛点。

* **自动遥测触发（Automated telemetry triggers）** ：利用原生系统事件自动触发追踪。目前初期版本重点关注 APP_FULLY_DRAWN（应用完全绘制信号），未来计划扩展至 ANR（应用无响应）、OOM（内存溢出）和 COLD_START（冷启动）等关键触发点。

* **主动追踪快照（Proactive trace snapshotting）** ：直接对接系统级的 Perfetto 服务，采用主动背景记录模型捕获不可预测的偶发问题，提供比手动埋点更深度的洞察。

* **大规模瓶颈侦测（Large-scale bottleneck detection）** ：汇总 Datadog 全球客户群的遥测数据，能精准识别出仅在特定硬件配置或复杂网络环境下才会出现的性能回退。

* **系统强制的资源稳定性（System-enforced resource stability）** ：该 API 采用采样追踪（Sampling Trace）机制，确保数据收集对设备整体性能和用户体验的影响几乎不可察觉（Negligible overhead）。

* **设备端数据管控（On-device data governance）** ：在 Profile 文件传给应用前，系统会过滤掉非本应用进程的其他无关信息，不仅确保了隐私与数据安全，也极大缩减了文件体积。

### 总结

通过引入 Android 15 的 ProfilingManager，Datadog 成功消除了"移动客户端"与"后端系统"之间的观测黑盒。目前 Datadog 每周在生产环境中处理数百万个 Profile 文件，帮助 Android 开发者在低开销下获取代码级洞察，快速修复复杂的性能 Bug，从而提升应用在 Google Play Store 的性能指标（性能信号）。
> 每天三分钟，洞悉 Android 技术演进：
>
> AOSP 开源项目日报根据谷歌 Gerrit 网站每日提交更新进行 AI 总结， 旨在帮助开发者及时了解 Android/Kernel 社区的最新开发内容与技术方向。 详细提交请访问官方网站： https://android-review.googlesource.com

## AI 摘要总结

### Kernel 内存与 CMA 支持

*
  **Kernel 内存管理：** 为 do_swap_page 添加 vendor hook，允许厂商监控换入页行为以增强内存统计与优化；新增 __GFP_CMA 支持，使不可移动分配（如 shmem）可直接从 CMA 区域获取连续物理内存，提升 ION/DMA‑BUF 效率，同时 pKVM 受保护内存亦可利用该标志进行分配。
*
  **多 swap 设备管理：** 新增 vendor hook 支持多交换设备的功能与管理，便于 OEM 定制 swap 优先级、负载均衡及换出策略，为异构存储（如 UFS + ZRAM）下的内存回收提供系统级扩展点。

### Kernel 虚拟化安全加固

*
  **pKVM 中断与 DMA 保护：** 在 x86 平台引入 TOCTOU 与 memcache 重填顺序修复；IOMMU 驱动实现一系列加固，包括中断重映射表写保护、MMIO 访问拒绝默认策略、PMU 寄存器校验、嵌套转换与懒模式支持等，全面限制宿主对受保护虚拟机的 DMA/MSI 攻击面。
*
  **Arm64 pKVM 扩展：** 支持 CPU 的后上线，适应热插拔场景；应用 SME DVMsync 勘误缓解，并通过 SMC 钩子延迟初始化 vGIC 与 CPU 上下文，提升部署灵活性。新增 hypercall 用于 IRTE 管理，加强中断隔离。
*
  **中断亲和性重构：** 引入通用 per‑cpu 中断亲和性框架，移除旧的 irq‑partition‑percpu 机制，使 GICv3、Apple AIC 等控制器能按亲和性共享 per‑cpu 中断，为 PMU、TRBE 等设备提供精确中断定位，提升性能监测准确性。

### Kernel 调度、中断与 Vendor Hook

*
  **调度器修复：** 尝试强制执行 se 的 vlag/vprot 联合规则，防止类型混淆，避免调度统计异常。
*
  **Vendor Hook 扩展：** 新增挂钩支持回收页面以缓解内存压力，并导出 reclaim_pages 符号；为 f2fs 添加 pin 文件与文件打开钩子，允许厂商自定义缓存策略。
*
  **实时性增强：** 启用硬锁定检测器，提升内核死锁检测能力；修正 rtmutex 中的 remove_waiter 使用 current 而非 task，避免优先级继承错误。

### Kernel 网络与 Rust 抽象

*
  **Rust netlink 抽象：** 实现原始 netlink 与网络核心抽象，并将 Rust binder 使用 lock_vma_under_rcu 优化 shrinker，减少内存回收时的锁竞争；新增 netlink 事务上报功能，为 Binder 调试提供更多维度。
*
  **网络修复：** 移除 WiFi 代码中的零长度数组以符合 C11 规范；FROMLIST 合并 f2fs 潜在死锁修复，并 revert 错误的 netfilter netlink 策略校验。

### CameraX 架构演进与功能扩展

*
  **UseCase Kotlin 化：** 将 Preview、ImageCapture、ImageAnalysis 等核心 UseCase 由 Java 转为 Kotlin，并同步更新测试与样例，利用 Kotlin 特性简化代码，提升可维护性。
*
  **Viewfinder 功能增强：** CameraXViewfinder 新增屏幕闪光、点按对焦、捏合缩放与流状态回调监听；定义 FocusState 常量以实现通用取景器状态管理，丰富预览交互。
*
  **流处理修复：** 修复 ZSL 回退遗漏流使用案，确保会话协商正确；实现捕获会话监控，优化相机信息上报；增加非直接缓冲区回退路径，防止兼容性问题。

### 图形与显示修复

*
  **三维渲染约束：** SpatialGltfModel 仅在 Loaded 状态才创建 SubspaceLayout，避免加载中闪屏或布局异常；修正 ImageLayout 使用实际位图尺寸，消除外部图像变形。
*
  **合规性修复：** 修复 VTS 动态音频处理测试中无效截止频率，确保 HAL 正确性；修复 deqp 大着色器编译与 BVH 构建看门狗超时，提升图形 CTS 通过率。

### Android Framework 核心修复

*
  **多媒体与输入：** 修复 TvInput 中 AudioPatch 路由错误与 MediaSyncTest 失败；JobServiceContext 处理超时时 NPE 保护；当无有效编辑器时隐藏 IME，避免键盘残留；锁屏 PIN 计数过程中的数字抖动修复。
*
  **设备策略：** 桌面设备上防范企业安全标识碰撞，确保 DP 正常工作。

### Compose 性能与内存优化

*
  **渲染调度优化：** 将 outOfFrameQueue 回调合并入 scheduleFrameEndCallback，减少无效帧回调；优化 LocalScrollCaptureInProgress 以避免无关重组；延迟创建 AndroidViewsHandler，降低初始组成开销。
*
  **内存与分配：** 减少 SharedContentNode 中的分配，优化动态颜色加载改用资源数组，使 ExposedDropdownMenuDefaults 和 SwitchDefaults 缓存 token，避免重复查找；延迟初始化 SoundEffect，降低首帧负担。
*
  **基准测试增强：** 强制要求 benchmark 使用 AOT 与主线程测试，确保微基准准确反映性能；停止 Perfetto 失败改为非致命，防止 trace 收集异常中断基准测试。

### Compose 无障碍与交互增强

*
  **语义与无障碍：** 实现合并父节点隐藏属性的裁剪传播与祖先检查；新增 Compose Semantics API 处理无障碍事件；修复可点击组件无障碍失效，并增加 TalkBack 遍历集成测试；考虑节点形状轮廓以提升边界准确性。
*
  **手势系统：** 支持触控板捏合手势重新解释，默认开启；修复 Draggable 初始事件消耗错误；实现滚动条淡入淡出动画，并利用协程通道和平台处理使动画流畅。
*
  **组件行为：** 修正 TextFieldSelectionState.inputMode 初值，确保输入模式正确；Indirect Scroll 测试修正；修复快速滚动条超出范围问题；允许从空白区域开始选择。

### PDF 引擎重构与 OCR

*
  **架构清理：** 将核心 PDF 模型、编辑草稿、注释模型迁移至新 pdf-core 工件，公开可编辑文档和注释类；内部化线格式，去重模型，消除循环依赖，提升模块边界清晰度。
*
  **AI 文本识别：** 实现 MlKitOcrProvider 接口，利用 ML Kit 提供 PDF 文档 OCR 能力；使用几何启发式算法提取表单提示文本，并缓存提示结果，优化填写体验。
*
  **功能补全：** 支持 PDF 注释视图公开、表单填写一致性、多表单字段自动填充 feature flag。

### App Functions 与动态功能

*
  **动态 AppFunction：** 生成索引 XML 文件以支持设备端动态注册；新增签名注解与 Schema 类，完善函数元数据；支持旧版 Schema 兼容处理。
*
  **搜索框架：** 提供 searchAppFunctions API 并在 API 37+ 使用平台实现；新增 AppFunctionSearchSpec 参数和函数名称过滤；扩展 onDescendants 选择器用于 Compose 测试。

### 构建系统与工具链

*
  **Rust 工具链升级：** bootloader 更新至 Rust 1.95.0；Kleaf 支持合并多个 fragment 进行 menuconfig。
*
  **记录与可追溯：** bootloader 收集并记录构建指纹和 VCS 信息；Soong 将常量信息从 product vars 中分离，提升可维护性。
*
  **AGP 与 Perfetto 更新：** 导入 AGP 9.3.0‑alpha11；更新 Perfetto traceprocessor 至 v56，并修正 proto 配置截断。

### CTS 兼容性测试修复

*
  **窗口与显示：** 修正投影显示坐标转换、弹出窗口定位与 SurfaceControlViewHost 测试适配；跳过不支持旋转或 USB 的设备测试，避免误报。
*
  **功能测试：** 调谐器测试处理有限 demux 设备；相机录制测试适应 OEM 自定义 camcorder 配置文件；自动填充服务测试移除密度解决方案；增加空路径检查提升健壮性。
*
  **性能定位：** 减少 Scroller 延迟，修正触控模态窗口定位，提升 UI 测试稳定性。

### 车载与无线模块修复

*
  **车载服务：** 捕获 SecurityException 防止启动/绑定厂商服务时崩溃；修复 CarUserNoticeService 解绑失败与 garage mode 状态检查；应用 Google 补丁解决 CTS Watchdog 测试失败。
*
  **蓝牙与 Wi-Fi：** 为 RolePermissionListener 添加防御性处理，防止 RoleManager 异常；优化 Wi-Fi ScanDetailCache 内存占用，提升长时间扫描的稳定性。

### 游戏性能与其它

*
  **帧率与可视化：** 实现实时帧时间滚动图叠加，采用四舍五入除法准确计算 30fps 刷新倍率；支持动态切换 Swappy 节奏选项，并在禁用时隐藏统计叠加，降低开销。
*
  **权限与存储：** 修复权限自动视图中的 NPE 问题；针对 tmpfs 无扩展属性情况动态返回 EOPNOTSUPP，提高 LTP 测试通用性。

*** ** * ** ***
