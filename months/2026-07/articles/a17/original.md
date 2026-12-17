# Camera 性能分析：Perfetto 与延迟拆解实战

"相机打开太慢了"——这是 Camera 性能优化中最常见的反馈。但"慢"是多慢？慢在哪个阶段？是 HAL 初始化慢，还是 Sensor 上电慢，还是第一帧处理慢？

如果你的回答是"感觉大概

## 引言

<br />

"相机打开太慢了"——这是 Camera 性能优化中最常见的反馈。但"慢"是多慢？慢在哪个阶段？是 HAL 初始化慢，还是 Sensor 上电慢，还是第一帧处理慢？

如果你的回答是"感觉大概 2 秒左右"，那基本等于没有数据。真正的性能分析需要**精确到毫秒级的延迟拆解**：从用户点击相机图标的那一刻起，到第一帧画面出现在屏幕上，中间经过的每一个阶段各花了多少时间。

Perfetto 是 Android 平台的系统级 tracing 工具，它能以微秒级精度记录 Camera 管线中每个阶段的耗时。本篇将从 Perfetto 配置开始，实战演练 Camera Open Latency 和 First Frame Latency 的拆解，再覆盖帧率抖动和内存监控。

## Perfetto 配置 Camera trace category

<br />

### Perfetto vs Systrace

<br />

Perfetto 是 Systrace 的现代替代品。两者核心区别：

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

特性 Systrace Perfetto 数据格式 HTML (Chrome Trace) Protobuf (可后处理) 采集时长 通常 <10s 支持长时间采集 内存占用 环形缓冲区固定 可配置 flush 策略 自定义 trace point atrace 标签 Track Event + 自定义 DataSource 后处理能力 无 SQL 查询 (Trace Processor) UI Systrace HTML Perfetto UI (ui.perfetto.dev)   

### Camera 相关 trace category

<br />

# 查看设备支持的所有 atrace category`adb` `shell` `atrace` `--list_categories` | `grep` `-i` `cam`

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

Category 覆盖范围 关键 trace 点 `camera` CameraService + Framework openDevice / configureStreams / processCaptureRequest `hal` HAL 层通用 HIDL/AIDL 调用 `video` 编码器相关 MediaCodec 配合录像分析 `freq` CPU 频率调度 确认是否被限频 `sched` CPU 调度 线程唤醒延迟 `binder_driver` Binder 调用 IPC 耗时 `memory` 内存分配 Buffer 分配延迟   

### Perfetto 配置文件

<br />

创建 `camera_trace_config.pbtx`：

buffers { size_kb: 65536 fill_policy: RING_BUFFER}duration_ms: 10000` `data_sources { config { name: "linux.ftrace" ftrace_config { ftrace_events: "sched/sched_switch" ftrace_events: "sched/sched_waking" ftrace_events: "power/cpu_frequency" atrace_categories: "camera" atrace_categories: "hal" atrace_categories: "binder_driver" atrace_categories: "freq" atrace_categories: "sched" atrace_apps: "com.android.camera*" atrace_apps: "cameraserver" atrace_apps: "vendor.camera*" } }}` `data_sources { config { name: "linux.process_stats" process_stats_config { scan_all_processes_on_start: true proc_stats_poll_ms: 100 } }}

<br />

### 采集命令

<br />

# 推送配置文件`adb` `push` `camera_trace_config.pbtx` `/data/local/tmp/`` `# 开始采集`adb` `shell` `perfetto` `-c` `/data/local/tmp/camera_trace_config.pbtx` `-o` `/data/local/tmp/camera_trace.pb`` `# 采集完成后拉取`adb` `pull` `/data/local/tmp/camera_trace.pb`` `# 在 ui.perfetto.dev 打开分析

<br />

## Camera Open Latency 拆解

<br />

Camera Open Latency 是从 `openCamera()` 调用到 `onOpened()` 回调的总耗时。这个过程涉及多个子阶段：

### 延迟阶段拆解

<br />

![](articles/a17/images/a17-001.png)

时序图

### 各阶段耗时参考

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

<br />

阶段 典型耗时 瓶颈因素 优化方向 Binder IPC 1-3ms 系统负载 基本不可优化 权限检查 1-2ms SELinux 规则数量 --- HAL IPC 1-2ms AIDL/HIDL 序列化 --- Pipeline 初始化 30-80ms Node 数量/拓扑复杂度 延迟初始化、预创建 Sensor 上电 50-150ms 硬件物理特性 提前上电（pre-open） ISP 初始化 20-50ms Firmware 加载 Firmware 常驻 / 预加载 **总计** **100-300ms** --- 目标 <200ms   

### Perfetto 中定位 Open Latency

<br />

在 Perfetto UI 中，搜索以下 trace 事件名：

`CameraService::connect // Framework 层入口``Camera3Device::initialize // Device 初始化``CameraHal::open // HAL 层入口（CamX: "CamX::HALOpen"）``SensorInit // Sensor 初始化`

<br />

用鼠标框选从 `CameraService::connect` 到 `onOpened` 回调的时间跨度，Perfetto 会自动计算 duration。

## First Frame Latency 分析

<br />

First Frame Latency（首帧延迟）是从 `configureStreams` 完成后第一个 `processCaptureRequest` 发出，到第一个 `processCaptureResult` 带着有效 buffer 返回的时间差。这直接决定了用户看到"黑屏到出画面"的等待时长。

### 首帧延迟的组成

<br />

`First Frame Latency = ISP Pipeline Fill Time `` + Sensor Exposure Time `` + ISP Processing Time `` + 3A Convergence Time (首次)`` + Buffer Allocation Time (首次)`

<br />

典型值分解：

* ISP Pipeline Fill：1-3 帧时间（30fps 下 ~33-100ms）
* Sensor 曝光：取决于光线条件（暗光可达 1/15s = 66ms）
* ISP 处理：10-20ms/帧
* 3A 首次收敛：通常需要 3-5 帧 (~100-166ms)
* Buffer 分配：首次 ~10-30ms

<br />

**总计：200-500ms**（室内环境），暗光场景可能超过 1 秒。

### 优化首帧的关键策略

<br />

1. **Pre-allocate Buffers**：在 configureStreams 阶段就完成 Buffer 分配
2. **3A 状态继承**：使用上次关闭时的 3A 参数作为初始值
3. **Pipeline Warming**：提前发送 dummy request 让 ISP pipeline 充满
4. **Sensor Fast Settle**：配置 MIPI CSI 快速建链模式

<br />

## 帧率抖动与 Pipeline Bubble 定位

<br />

### 什么是 Pipeline Bubble

<br />

Camera ISP pipeline 是流水线架构：第 N 帧在 ISP 后处理时，第 N+1 帧正在 ISP 前处理，第 N+2 帧正在 Sensor 曝光。如果某一帧的某个阶段耗时异常增长，就会产生"气泡"（Bubble），导致后续帧延迟堆积，表现为帧率抖动。

### 帧率抖动定位决策树

<br />

![](articles/a17/images/a17-002.png)

帧率抖动 / FPS 不稳定

### 用 Perfetto SQL 量化帧间隔

<br />

-- 在 Perfetto Trace Processor 中查询帧间隔分布SELECT ts / 1000000 as timestamp_ms, dur / 1000000 as duration_ms, nameFROM sliceWHERE name LIKE '%processCaptureResult%'ORDER BY ts;` `-- 计算帧间隔的统计分布WITH frame_intervals AS ( SELECT ts - LAG(ts) OVER (ORDER BY ts) as interval_ns FROM slice WHERE name LIKE '%CaptureResult%')SELECT COUNT(*) as frame_count, AVG(interval_ns) / 1000000 as avg_interval_ms, MIN(interval_ns) / 1000000 as min_interval_ms, MAX(interval_ns) / 1000000 as max_interval_msFROM frame_intervalsWHERE interval_ns IS NOT NULL;

<br />

理想情况下，30fps 的帧间隔应该稳定在 33.3ms ±2ms。如果 max 值超过 50ms，说明存在明显的 Bubble。

## 内存占用监控（dmabuf/ion tracking）

<br />

Camera 是 Android 系统中最大的内存消费者之一。一个 4K 预览流 + 12MP 拍照流 + 1080p 录像流的场景，Buffer 内存占用可轻松超过 500MB。

### dmabuf 内存追踪

<br />

Android 12+ 推荐使用 dmabuf（替代 ION）进行 Buffer 分配。追踪方式：

# 查看系统级 dmabuf 使用情况`adb` `shell` `cat` `/proc/dmabuf/buffers`` `# 按进程统计 dmabuf 占用`adb` `shell` `dmabuf_dump`` `# 输出示例：# PID PSS(KB) RSS(KB) Process# 1234 524288 524288 vendor.camera-provider# 5678 262144 262144 cameraserver

<br />

### Perfetto 中的内存追踪配置

<br />

在 Perfetto 配置中添加内存追踪：

data_sources { config { name: "linux.ftrace" ftrace_config { ftrace_events: "dmabuf_heap/dma_heap_stat" ftrace_events: "ion/ion_stat" ftrace_events: "kmem/rss_stat" } }}

<br />

### Camera 内存泄漏排查

<br />

常见的 Camera 内存泄漏模式：

1. **Buffer 未归还**：Consumer 消费完 buffer 后未 release 回 BufferQueue
2. **Session 重建泄漏**：切换分辨率时老 Session 的 buffer 未释放
3. **HAL 内部泄漏**：CamX/MtkCam Pipeline 销毁时 Node 持有的 buffer 未清理

<br />

监控命令：

# 持续监控 camera provider 的内存while `true`; do MEM=$(`adb` `shell` `dumpsys` `meminfo` `vendor.camera-provider` | `grep` "TOTAL PSS") echo "$(`date`): $MEM" `sleep` 5done

<br />

如果 PSS 持续增长且不回落，基本可以确认存在内存泄漏。此时需要结合 HAL 层的 buffer reference count log 进一步定位。

## 结语

<br />

Camera 性能分析的核心方法论可以总结为三步：

1. **量化**：用 Perfetto 精确测量每个阶段的耗时，把"感觉慢"变成"HAL open 花了 280ms"
2. **拆解**：将总延迟分解为各子阶段，找到占比最大的瓶颈
3. **对比**：建立 baseline，每次优化后对比前后数据

<br />

性能优化不是猜测，而是数据驱动的工程实践。

<br />

*** ** * ** ***

<br />

**参考链接**

[1] Perfetto 官方文档；https://perfetto.dev/docs/

[2] Android Camera 性能优化指南；https://source.android.google.cn/docs/core/camera/camera3_requests_hal

[3] Perfetto Trace Processor SQL 参考；https://perfetto.dev/docs/analysis/trace-processor

[4] Android dmabuf 内存管理；https://source.android.google.cn/docs/core/architecture/kernel/dma-buf-heaps

[5] Qualcomm Camera 性能调优；https://developer.qualcomm.com/software/qualcomm-camera-hal

[6] Android Graphics 内存追踪；https://source.android.google.cn/docs/core/graphics/arch-bq-gralloc



**深研集**

分享认知，记录过程！主攻AI、多媒体技术，分享理财、历史、读书笔记，欢迎交流。

138篇原创内容

<br />

公众号  

，
