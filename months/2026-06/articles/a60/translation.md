# 在 Google I/O ‘26 打造高品质 Android 体验

_由 Android 开发者关系工程师 Ataul Munim 发布_

![图 1](articles/a60/images/a60-001.png)

真正有差异化的 Android 体验，意味着无论用户在哪里，都能带去高品质的愉悦感。在 Google I/O ‘26 上，我们展示了 Android 生态的最新进展如何帮助你提升应用品质，同时最大化开发效率。

为了帮你打造脱颖而出的应用，我们将深入介绍一批关键工具和库，它们用于优化核心性能、把应用的使用场景延伸到其他设备，并简化应用对高质量媒体的处理。

以下是本次回顾中你需要了解的重要更新和演讲，帮助你跨各种设备形态交付下一代的体验！

[视频 9](https://www.youtube.com/watch?v=Wh3LWb_Phfk)

### 用 R8 Configuration Analyzer 最大化应用性能与投资回报

高品质体验的前提是扎实的基础，而性能过硬的基础才能让应用在 Android 生态中扩展。随着 Android 17 的发布，这一点尤为明显：Android 17 引入了保守的、基于设备 RAM 的应用内存上限，目的是在极端内存泄漏和异常情况引发系统级不稳定之前将其拦下。要把内存控制在这些新的系统阈值之下、避免应用被终止，精简的内存占用不再是可选项，而是一项关键要求。

今年，我们通过 Android Studio 中的 [R8 Configuration Analyzer](https://developer.android.com/topic/performance/app-optimization/r8-configuration-analyzer) 让构建高度优化、快速的应用变得更容易。R8 是提升应用性能最强大的工具，但它的效果常常受限于过于宽泛的 keep 规则——这些规则会阻止编译器剥离未使用的代码。新的 Configuration Analyzer 会给出优化、混淆和压缩三项评分，让你能定位到具体是哪些规则在妨碍 R8 优化发挥作用。

通过优化 R8 配置，Monzo 的开发者实现了冷启动 30% 的提升，ANR 减少了 35%。更小、更快的代码不只关乎效率，它还关乎确保应用拥有足够的内存余量，在从手机到汽车的每一种设备形态上都能带来愉悦体验。

[视频 10](https://www.youtube.com/watch?v=fOXJR5qLq54)

### 用统一的方式把小组件扩展到手机、手表和汽车

用户交互正在转向快速、可一眼看完的瞬间——短促的信息流让用户无需打开完整应用就能保持连接。为了帮助你扩大应用内容的触达范围，我们正通过 Jetpack Glance 统一整个 Android 生态的开发体验。借助一致的、基于 Compose 的模型，你可以用熟悉的工作流，把对用户最重要的内容直接呈现在手机主屏、Wear 小组件（此前的 Tiles！）以及汽车上。

为了帮助用户即使离开应用也能与你的内容和功能互动，我们通过 RemoteCompose 让小组件更具表现力、更自适应。在 Wear OS 上，RemoteCompose 允许你用已经熟悉的 Compose 工具定义 UI 逻辑，并在远端表面上原生渲染，从而确保即使硬件资源受限，快速浏览的体验依然高性能、响应灵敏。在手机和汽车上，RemoteCompose 则作为新框架，为小组件带来更强的表现能力。

你可以用 Jetpack Glance（在 Wear 上配合 RemoteCompose）交付连贯的用户旅程。无论是在汽车仪表盘上查看航班状态、在手表上确认登机口变更，还是从手机小组件管理登机牌，这种共享的方式都能最大化应用的存在感，同时让开发投入保持聚焦和高效。

[视频 11](https://www.youtube.com/watch?v=VnjgKzAa0ws)

### 用完整、可投入生产的工具链为媒体管线提速

Android 已经成为覆盖整个媒体生命周期的世界级平台，我们正在简化从第一次拍摄到最终播放的全过程。借助 Jetpack CameraX 和 Media3，你可以构建在整个生态中都像原生一样流畅的专业级体验。

起点是使用 CameraXViewfinder 这个 Composable 实现高保真拍摄，它能保证预览在任何设备形态（包括折叠屏和平板）上都保持正确的缩放比例和响应速度。你可以用它构建自适应拍摄体验，例如用于多任务的画中画视图，或者借助 CameraX v1.5 利用高帧率、慢动作拍摄等现代特性。

新的 Media3 AI Effects 库将为 Image & Video Enhance、Magic Eraser 和 Studio Sound 等高级功能提供统一接口。这让开发者可以专注于创作意图，而由 Media3 承担选择设备上最高效、最可靠路径的重活。随后，再用 Media3 Transformer 中多素材编辑的最新改进，把已编辑的视频合成到一起。

最后用一批面向专业级导出与观看的工具补全整条管线，包括：

*   CodecDB：针对特定芯片组提供数据驱动的编码建议，确保导出的视频保持高画质，噪声和模糊最小
*   ExoPlayer 中的 Scrubbing Mode：提供高品质媒体应用用户所期待的顺滑拖动定位体验
*   Media3 中新的 CastPlayer API：增强的投屏支持

通过统一这些技术支柱，你可以构建连贯、高性能的媒体旅程，既为你的用户带来愉悦，也为你的开发团队带来高投资回报。

[视频 12](https://www.youtube.com/watch?v=Ch1EwR18Dqc)

更多细节，请查看*高品质* Android 体验的 [YouTube 播放列表](https://youtube.com/playlist?list=PLWz5rJ2EKKc8lSdmWQ_fSpV9yEGRvEL6S&si=H6-8-AbtEyTqSxeY)。
