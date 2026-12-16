# 编者说明

## 来源与版本

- 原文为 Android Developers Blog 2026 年 4 月 16 日发布的文章，作者 Dan Galpin。RSS 存档地址为 http 协议，本次按 https 地址抓取，内容一致。
- 全文由脚本从网页正文区提取；两段示例代码按网页 `<pre>` 原样恢复缩进（首轮转换丢失了行首空格，本次已修正）。文末的标签与分享按钮属于站点界面，未收录。

## AI 辅助范围

- 全文中译由本书编者借助 AI 完成，按原文标题层级、段落、列表与代码块位置对齐；文中链接保留原地址。译文未逐句人工校订。
- 三张图由本书编者借助 AI 读图转写，英文界面标签附中译。
- 篇首总结由本书编者（AI 辅助）撰写。

## 原文缺陷记录（未修改）

- 两段示例代码中的字符串引号在网页上被转成弯引号（如 `“ML-DSA-65”`、`“my-key-alias”`），直接复制无法编译。按原文保留，读者使用需自行改回直引号。本包未运行任何代码。

## 图中信息转写

### 图 1（`img_001.png`）：Android 17 标识

黑底、绿色花纹圆环与品红描边的徽标，无其他文字。

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
ANDROID 17
```

### 图 2（`img_002.png`）：Android 17 发布时间线

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Android 17
Release Timeline
Feb
ANDROID
17
Mar
Platform Stability
General Availability
```

中译：

Android 17 发布时间线：2 月、3 月两个月份节点，以及「Platform Stability（平台稳定）」「General Availability（正式可用）」两个里程碑。

### 图 3（`img_003.png`）：Android Studio Profiler 的 Home 窗口（LeakCanary 任务）

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Profiler

Profiler    Home    Past Recordings

Pixel 9 Not running
Tasks

Process name    PID    Manifest Configuration
com.example.mem...    Not running

Record App and System
Performance Data
System Trace

Analyze Memory Usage
Heap Dump

Analyze Time Spent per
Call Stack
Stack Sampling

Record Memory
Allocations (Java/Kotlin)
Java/Kotlin Allocations

Record Method Calls
Java/Kotlin Method
Recording

Record Memory
Allocations (Native)
Native Allocations

View Live Telemetry

Find memory leaks with
LeakCanary

Start profiler task from    Not specified
No task starting point selected    Start profiler task
```

中译：

Profiler（性能分析器）Home / Past Recordings（历史录制）；Pixel 9 Not running（未运行）；Tasks（任务）列：Record App and System Performance Data（录制应用与系统性能数据）→ System Trace；Analyze Memory Usage（分析内存占用）→ Heap Dump；Analyze Time Spent per Call Stack（按调用栈分析耗时）→ Stack Sampling；Record Memory Allocations (Java/Kotlin) / (Native)；Record Method Calls (Java/Kotlin Method Recording)；View Live Telemetry（查看实时遥测）；Find memory leaks with LeakCanary（用 LeakCanary 找内存泄漏）；Start profiler task from: Not specified（未指定起点）/ Start profiler task。
