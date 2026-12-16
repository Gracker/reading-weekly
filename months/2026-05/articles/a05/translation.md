# 介绍 Android Performance Analyzer：Android 性能分析的下一代演进

*作者：Simon Cooke，开发者关系工程师（[X](https://x.com/fleetingshadow)）；Mayank Jain，产品经理（[X](https://x.com/makuchaku)）*

![image](articles/a05/images/a05-001.png)

### 什么是 Android Performance Analyzer？

**Android Performance Analyzer（APA）** 是 Android 面向移动生态推出的全新性能分析器与性能分析工具。

APA 定位为一款面向所有 Android 开发者的性能分析工具，帮助你让自己的应用或游戏运行得更好、更快。它对所有关注性能的工程师都有帮助，尤其是那些在游戏引擎中使用 Vulkan、想要榨取代码每一分性能的开发者。

APA 的目标是成为一款帮助你针对所有现代 Android 设备优化应用和游戏的工具，简化最常见的性能分析工作流，并提供一个团队里任何人都能快速上手、高效使用的简洁界面。

APA 的全新 System Profiler 今天已开放 **open beta**，你可以用它分析应用或游戏的 CPU、GPU、内存和功耗表现，并查看它们与系统行为的交互。

APA 由三星奥斯汀研发中心（SARC）与 LunarG 合作开发，依赖 [Perfetto](https://perfetto.dev/) 进行系统追踪；其即将推出的帧级性能分析与调试功能（敬请期待！）将由 LunarG 的 GFXReconstruct 图形捕获与回放技术提供支持。

运行 Android 12 及以上版本的设备，可以在捕获系统级性能数据以及 GPU 计数器与渲染阶段时获得最佳体验。

我们也在与业界优秀的合作伙伴一起，在整个 Android 生态中把更多与性能分析和优化相关的数据引入 APA。

![image](articles/a05/images/a05-002.png)

*Android Performance Analyzer*

### 如何获取 Android Performance Analyzer

APA 提供两种发布形式，你可以根据需要选择下载最适合的一种

- 作为[轻量级独立桌面应用](https://developer.android.com/android-performance-analyzer)。
- 同时也直接集成进 Android Studio，作为更新后的 System Trace 查看器（在 [Panda 4 canary 版本](https://developer.android.com/studio/preview)及后续版本中可用）。

这款独立桌面应用无需 Android Studio 项目或 Gradle 构建即可使用，并提供对录制配置的深度自定义、用于图形分析的内置 Vulkan layers、对 GPU 计数器（GPU counters）的深度检查等诸多功能。

APA 同样是跨平台的：可在 Windows、MacOS 和 Linux 上原生运行。

### 本次发布的功能

## 基础性能剖析功能

**捕获你的性能剖析数据**

你并不总是希望在应用或游戏启动时立即进行捕获。APA 允许你自由选择：可以在启动时捕获设备上的 trace，也可以手动触发。用户界面允许你选择在 trace 中捕获哪些 GPU 计数器及其他数据 —— 如果你有更复杂的需求，还可以提供自己的自定义 [Perfetto 配置](https://perfetto.dev/docs/concepts/config)。

**深度系统分析**

借助 APA，你可以在一个视图中分析整个系统的行为。例如，你可以轻松查看 CPU 核心 —— 包括它们的频率以及调度到其上的工作，或者检查进程（processes）及其线程活动。

对于图形密集型应用，APA 提供来自 Qualcomm、Arm、Imagination 和 Samsung 各类硬件的 GPU 性能计数器数据。你甚至可以跟踪电池和功耗，以查看你的代码对功耗的影响。

为了准确了解帧在哪些环节花费了时间，SurfaceFlinger 事件提供了对渲染和显示合成管线（rendering and display composition pipeline）的深度可见性，从最初的代码获取（acquisition）到最终上屏。借助全新的截图功能，你还可以通过可视化方式来回滑动浏览，轻松找到你想要重点关注的确切区域。

你可以打开现有的 Perfetto trace，在时间轴上缩放以查看精确细节，并使用标尺（rulers）来测量工作与事件的持续时间。APA 还允许你为有趣的发现添加书签和注释，并可将关键轨道（tracks）固定到屏幕顶部，以便在优化时始终保持注意力集中于真正需要的地方。

### 工作流功能

**多标签界面与分屏窗口**：你可以在并排的标签页中打开多个 trace，或将单个 trace 拆分为两个窗口，以同时比较同一 trace 的不同区域。

![image](articles/a05/images/a05-003.png)

*并排显示两条 trace 的标签页界面。*

**基于项目的工作流：** APA 采用项目模型，让你能从项目侧边栏跟踪多条 trace。这对汇总 A/B testing 和纵向测试的结果，并把你的所有结果放在一起以便对比和快速访问，特别有用。

![image](articles/a05/images/a05-004.png)

*新的项目窗口帮助你管理多条 trace。*

**用截图进行可视化导航**: APA 允许你在 trace 期间捕获截图（没有明显的性能开销），通过 scrub 时间轴，定位到你看到有东西影响性能的区域。或者只是用来找准方位。

![image](articles/a05/images/a05-005.gif)

*用截图 scrub 时间轴以进行导航（trace 取自 NetMarble 的 Seven Deadly Sins: Origin）。*

**持久化的视图自定义：** 当你固定 track 或垂直调整其大小时，我们会保存这些自定义，以便下次打开该 trace 时仍然保留。

### 面向 AI agent 的分析工具与新 skill

**用于 render pass 的 Vulkan debug trace marker：** 我们支持 render pass 的 Vulkan debug annotation，让你能在 APA 显示的 track 和 slice 中，直接查看你在代码库中设置的 Render Pass 名称。

这能极大帮助你在 profiler 中看到的 workload 与它们在代码库中的来源之间建立逻辑关联。

![image](articles/a05/images/a05-006.png)

*Vulkan Debug Marker 让你能跟踪 trace 中正在执行的是哪类工作。*

**用 AI 构建用于自定义分析工作的 SQL 查询**: APA 支持通过 SQL 查询进行 trace 分析，并附带一个新的 Perfetto SQL skill，供你喜欢的 AI agent 使用。这样构建查询时就不必记住 Perfetto SQL schema 或 SQL 语法。

![image](articles/a05/images/a05-007.png)

  

*AI 帮助你构建 SQL 查询，以便对 trace 进行自定义分析。*

**让 Gemini 为你分析 trace：** 我们还添加了另一个 Perfetto Analysis skill，用来替你回答高层问题——比如“为什么我的应用启动很慢？”——帮助你在分析复杂 trace 时找到切入点，并用你喜欢的 AI agent 定位答案。

![image](articles/a05/images/a05-008.png)

*Android Performance Analyzer 中的 agentic trace 分析*

**FPS 与帧耗时时间：** 你可以在轨道（tracks）中一目了然地查看 FPS 与帧耗时时间，从而将其与 trace 中发生的其他活动关联起来。

![image](articles/a05/images/a05-009.png)

*APA 中的 FPS 与帧计时轨道*

## 速度与稳定性提升

**速度与稳定性提升：** 现在，渲染一个 trace 通常比 Android GPU Inspector 快 6 到 26 倍，并且在处理大型 trace 时，APA 的稳定性也显著提升。

### 案例研究

我们与早期访问合作伙伴合作，制作了详细的案例研究，展示如何使用 APA 来提升 Vulkan 应用与游戏的性能。

## The Forge Interactive

[The Forge](https://theforge.dev/) 使用 Android Performance Analyzer 确定了有必要对 vkCmdBindDescriptorSets 的调用进行批处理，这将 CPU 初始化成本降低了约 50%。这反过来又使其设备上的发热速度降低了 2-3 倍，从而延长了会话时长。他们还使用 APA 找到了将字体和 UI 渲染工作迁移到 GPU 上的机会，提升了可扩展性。

你可以在[这里阅读 The Forge 的完整案例研究](https://developer.android.com/android-performance-analyzer/case-study/the-forge)。

**注意：** 该案例研究演示了如何在分析器（profiler）中使用自定义 SQL 查询来生成总渲染成本指标。

![image](articles/a05/images/a05-010.png)

*The Forge 案例研究：使用 APA 后帧以稳定的 30 FPS 持续呈现*

## NetMarble – 七大罪：起源

[Netmarble](https://www.netmarble.com/) 使用 Android Performance Analyzer 对其游戏 [*七大罪：起源*](https://play.google.com/store/apps/details?id=com.netmarble.nanaori) 进行了微调，特别侧重于通过调整着色器（shader）的精度来提升性能，并探讨了升采样（upscaling）对其渲染器性能的影响。

这使他们能够将某些场景的 GPU 渲染成本降低多达 90%。

在[这里阅读 NetMarble 的完整案例研究](https://developer.android.com/android-performance-analyzer/case-study/netmarble-perf-analyzer)。

![image](articles/a05/images/a05-011.png)

*Netmarble 使用 APA 对其游戏《七大罪：起源》进行优化前后性能变化的验证*

## 在 Google 的 Filament 引擎中分析模型复杂度

Google 一直在改进 [Filament](https://github.com/google/filament) glTF Viewer，我们的 physically-based rendering 引擎。

我们花了一些时间，用多种场景深入分析了这个 viewer，并展示了如何使用 Android Performance Analyzer 识别对 GPU 过于复杂的场景，以及如何通过改进 texture compression 和优化 geometry，将它们精简到目标 60FPS。这一过程中，内存消耗也降低了。

你可以在此阅读[我们对 Filament 的探索](https://developer.android.com/android-performance-analyzer/case-study/filament)。

![image](articles/a05/images/a05-012.png)

*截图显示：引入 dynamic resolution 并通过 APA 测量后，GPU wait time 从 25ms 降至 20ms*

### 今天就来试用 Android Performance Analyzer Beta！

Android Performance Analyzer 今天即可供你试用和使用：

- **独立 profiler：** <https://developer.android.com/android-performance-analyzer>
- **Android Studio Canary Build（Panda 4 canary builds 及之后版本）：** <https://developer.android.com/studio/preview>

这是 beta 软件，也就是说你偶尔可能会遇到 bug – 如果发现，请向我们报告（**Help Menu > Submit a bug report**）。

我们很期待看到你如何使用新的 Android Performance Analyzer，以及它将如何帮助你项目的性能与可靠性。

在 [io.google](https://io.google/2026/?utm_source=blogpost&utm_medium=pr&utm_campaign=devblogs&utm_content=) 上探索本公告以及所有 Google I/O 2026 更新。
