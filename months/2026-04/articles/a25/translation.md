# Android 17 第四个 Beta 版

*Posted by Dan Galpin, Developer Relations Engineer（开发者关系工程师）*

![Android 17 Beta 横幅](articles/a25/images/a25-001.png)

Android 17 已进入 Beta 4，这是本次发布周期中计划内的最后一个 Beta，也是应用兼容性和平台稳定性的关键里程碑。无论你是在打磨应用的用户体验、确保边到边渲染流畅，还是利用最新的 API，Beta 4 都提供了你需要的近乎最终的测试环境。

### 让你的应用、库、工具和游戏引擎做好准备！

如果你开发 Android SDK、库、工具或游戏引擎，现在就准备好必要的更新至关重要，这样可以避免下游的应用和游戏开发者被兼容性问题卡住，让他们能够使用最新的 SDK 特性。如果需要更新才能完整支持 Android 17，请告知你的下游开发者。

![Android 17 时间线](articles/a25/images/a25-002.png)

测试的方式是用 Google Play 或其他途径，把你的生产应用或一个使用了你的库/引擎的测试应用，安装到运行 Android 17 Beta 4 的设备或模拟器上。把应用的流程走一遍，查找功能性或 UI 问题。每个 Android 版本都包含提升隐私、安全和整体用户体验的平台变更；请查阅针对[运行于](https://developer.android.com/about/versions/17/behavior-changes-all)和[目标为](https://developer.android.com/about/versions/17/behavior-changes-17) Android 17 的应用的行为变更，以聚焦你的测试，其中包括以下几项：

- **大屏上的可调整大小：**一旦你以 Android 17 为目标，就不能再选择退出对方向、可调整大小和宽高比约束的维护，[在大屏上](https://developer.android.com/about/versions/17/changes/ff-restrictions-ignored)也是如此。
- **动态代码加载：**如果你的应用以 Android 17 或更高版本为目标，Android 14 [引入的](https://developer.android.com/about/versions/14/behavior-changes-14#safer-dynamic-code-loading)更安全的动态代码加载（DCL）保护（针对 DEX 和 JAR 文件）现在扩展到了原生库。所有通过 System.load() 加载的原生文件都必须标记为只读，否则系统会抛出 UnsatisfiedLinkError。
- **默认启用 CT：**[证书透明度（CT）](https://developer.android.com/privacy-and-security/security-config#CertificateTransparencySummary)默认启用。（在 Android 16 上，CT 可用，但应用必须[主动开启](https://developer.android.com/privacy-and-security/security-config#certificateTransparency)。）
- **本地网络保护：**以 Android 17 或更高版本为目标的应用，[默认被阻止访问本地网络](https://developer.android.com/privacy-and-security/local-network-permission#android-17-enforcement)。尽可能改用保护隐私的选择器；需要广泛、持久访问时，使用新的 [ACCESS_LOCAL_NETWORK](https://developer.android.com/reference/kotlin/android/Manifest.permission#access_local_network) 权限。
- **后台音频加固：**从 Android 17 开始，音频框架对后台音频交互施加[限制](https://developer.android.com/about/versions/17/changes/bg-audio)，包括音频播放、[音频焦点](https://developer.android.com/media/optimize/audio-focus)请求和[音量调节](https://developer.android.com/reference/android/media/AudioManager#adjustStreamVolume(int,%20int,%20int)) API。根据你的反馈，自 Beta 2 以来我们做了一些调整，包括对「使用中」FGS 执行按 targetSDK 分级，以及豁免闹铃音频。完整细节见[更新后的指南](https://developer.android.com/about/versions/17/changes/bg-audio)。

### 应用内存上限

Android 正在引入基于设备总内存的应用内存上限，为应用和 Android 用户创造更稳定、更可预期的环境。在 Android 17 中，上限设置得比较保守，用来建立系统基线，针对的是极端内存泄漏和其他异常情况，避免它们在引发系统级不稳定（UI 卡顿、耗电增加、应用被杀）之后才被处理。我们预计对绝大多数应用会话影响极小，但建议你遵循[以下内存最佳实践](https://developer.android.com/topic/performance/memory)，包括建立内存基线。

在当前实现中，如果你的应用受到影响，[ApplicationExitInfo](https://developer.android.com/reference/kotlin/android/app/ApplicationExitInfo) 中的 [getDescription](https://developer.android.com/reference/android/app/ApplicationExitInfo#getDescription()) 会包含字符串 "MemoryLimiter"。你还可以使用[基于触发器的性能分析](https://developer.android.com/topic/performance/tracing/profiling-manager/trigger-based-capture)配合 [TRIGGER_TYPE_ANOMALY](https://developer.android.com/reference/android/os/ProfilingTrigger#TRIGGER_TYPE_ANOMALY)，在命中内存上限时获取堆转储。

![Android Studio Profiler 中的 LeakCanary 任务](articles/a25/images/a25-003.png)

*Android Studio Profiler 中的 LeakCanary 任务*

为了帮你找出内存泄漏，Android Studio Panda 直接在 Android Studio Profiler 中加入了 LeakCanary 集成，作为一个专门的任务，与 IDE 上下文结合，并与你的源代码完全集成。

更轻的内存占用直接转化为更流畅的性能、更长的续航，以及在各种形态设备上的高端体验。让我们一起为 Android 生态构建一个更快、更可靠的未来！

### 针对应用异常的性能分析触发器

Android 引入了一个设备端的异常检测服务，监控资源密集型行为和潜在的兼容性回退。该服务与 [ProfilingManager](https://developer.android.com/topic/performance/tracing/profiling-manager/overview) 集成，让你的应用能收到由特定系统检测事件触发的性能分析产物。

使用 [TRIGGER_TYPE_ANOMALY](https://developer.android.com/reference/kotlin/android/os/ProfilingTrigger#trigger_type_anomaly) 触发器来检测系统性能问题，比如过多的 binder 调用和过高的内存使用。当应用突破系统定义的内存上限，异常触发器让开发者收到应用专属的堆转储，帮助定位和修复内存问题。此外，对于过多的 binder 调用，异常触发器会提供 binder 事务的栈采样性能分析。

这个 API 回调发生在系统强制执行任何措施之前。例如，它可以帮助开发者在应用因超出内存上限被系统终止之前收集调试数据。要了解如何使用这个触发器，请查阅我们关于[基于触发器的性能分析](https://developer.android.com/topic/performance/tracing/profiling-manager/trigger-based-capture)的文档。

```
val profilingManager = applicationContext.getSystemService(ProfilingManager::class.java)
val triggers = ArrayList<ProfilingTrigger>()
triggers.add(ProfilingTrigger.Builder(
        ProfilingTrigger.TRIGGER_TYPE_ANOMALY))
val mainExecutor: Executor = Executors.newSingleThreadExecutor()
val resultCallback = Consumer<ProfilingResult> { profilingResult ->
    if (profilingResult.errorCode != ProfilingResult.ERROR_NONE) {
        // upload profile result to server for further analysis
        setupProfileUploadWorker(profilingResult.resultFilePath)
    }
}
profilingManager.registerForAllProfilingResults(mainExecutor, resultCallback)
profilingManager.addProfilingTriggers(triggers)
```

### Android Keystore 中的后量子密码学（PQC）

Android Keystore [新增了](https://security.googleblog.com/2026/03/post-quantum-cryptography-in-android.html)对 [NIST 标准化](https://csrc.nist.gov/pubs/fips/204/final)的 ML-DSA（基于模块格的数字签名算法）的支持。在支持的设备上，你可以生成 ML-DSA 密钥并用它们生成抗量子签名，完全在设备的安全硬件内完成。Android Keystore 通过标准的 Java 密码体系架构 API（[KeyPairGenerator](https://developer.android.com/reference/java/security/KeyPairGenerator)、[KeyFactory](https://developer.android.com/reference/java/security/KeyFactory) 和 [Signature](https://developer.android.com/reference/java/security/Signature)）暴露 ML-DSA-65 和 ML-DSA-87 两种算法变体。更多细节请看[开发者文档](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec#example:-ml-dsa-key-pair-for-signing)。

```
KeyPairGenerator generator = KeyPairGenerator.getInstance(
        “ML-DSA-65”, "AndroidKeyStore");
generator.initialize(
        new KeyGenParameterSpec.Builder(
                “my-key-alias”,
                KeyProperties.PURPOSE_SIGN | KeyProperties.PURPOSE_VERIFY)
        .build());
KeyPair keyPair = generator.generateKeyPair();
```

### 开始使用 Android 17

你可以[注册任何受支持的 Pixel 设备](https://www.google.com/android/beta)，通过 OTA 获得本次和未来的 Android Beta 更新。如果没有 Pixel 设备，可以在 Android Studio 中[使用 64 位系统镜像配合 Android 模拟器](https://developer.android.com/about/versions/17/get#on_emulator)。

如果你已在 Android Beta 计划中，会收到 Beta 4 的 OTA 更新。请继续在[反馈页面](https://developer.android.com/about/versions/16/feedback)[报告问题并提交功能请求](https://developer.android.com/about/versions/17/feedback)。越早收到反馈，我们就能把越多内容纳入最终版本的工作。

为了获得 Android 17 的最佳开发体验，我们建议使用最新预览版的 [Android Studio（Panda）](https://developer.android.com/studio/preview)。设置好之后，以下是你应该做的事情：

- 针对新 SDK 编译，在 CI 环境中测试，并在我们的 tracker 的[反馈页面](https://developer.android.com/about/versions/17/feedback)上报告任何问题。
- 测试你当前应用的兼容性，了解应用是否受 Android 17 变更的影响，并把应用安装到运行 Android 17 的设备或模拟器上充分测试。

在 Android 17 的整个发布周期中，我们会定期更新[预览/Beta 系统镜像](https://developer.android.com/about/versions/17/download)和 SDK。安装 Beta 版本后，后续所有预览版和 Beta 版本都会通过 OTA 自动推送。完整信息请访问 [Android 17 开发者网站](https://developer.android.com/about/versions/17)。

### 参与讨论

你的反馈仍然是我们最宝贵的资产。无论你是 [Canary 频道的早期尝鲜者](https://www.reddit.com/r/android_canary/)，还是[在 Beta 4 上测试的应用开发者](https://www.reddit.com/r/android_beta/)，都欢迎加入我们的社区并提交反馈。我们在听。
