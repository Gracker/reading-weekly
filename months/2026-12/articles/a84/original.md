# Android 后台 App 的 Toast 为什么会出现在另一个 App 上

在一台 Android 10 手持机上，两个仓库 App 都停在扫码页。从一个 App 切到另一个 App 后，按一次物理扫码键，两个 App 都发出了接口请求。奇怪的是，一个方向切换能看到后台 App 的报错浮在当前页面上，反过来却看不到。差别出在两边的提示实现上。

### 同样叫 Toast，显示范围可以不同

| 实现 | 显示在哪里 | 切到另一个 App 后 |
| --- | --- | --- |
| Android 原生 Toast，例如 `Toast.makeText(...).show()` | Android 10 通过窗口系统显示一个独立的临时 Toast 窗口 | 后台 App 发出的提示可以浮在前台 App 上方 |
| 应用内 Toast，例如 React Native 的 Ant Design Toast | 由组件渲染在自己的 App 界面内 | 提示随自己的 App 一起退到后台 |

Android 10 的原生实现将窗口类型设为 `TYPE_TOAST`，宽高随内容大小，并设置为不可获取焦点、不可接收触摸。它可以浮在当前页面上方，底下的页面也能继续操作。React Native 组件的 `zIndex` 只会影响它在应用界面内的叠放顺序。把 `zIndex` 调得再大，也不会把组件变成 Android 的 Toast 窗口。 [Android 10 Toast 源码](https://link.juejin.cn/?target=https%3A%2F%2Fgithub.com%2Faosp-mirror%2Fplatform_frameworks_base%2Fblob%2Fandroid-10.0.0_r1%2Fcore%2Fjava%2Fandroid%2Fwidget%2FToast.java%23L357-L369 "https://github.com/aosp-mirror/platform_frameworks_base/blob/android-10.0.0_r1/core/java/android/widget/Toast.java#L357-L369") · [Android Toast 概览](https://link.juejin.cn/?target=https%3A%2F%2Fdeveloper.android.com%2Fguide%2Ftopics%2Fui%2Fnotifiers%2Ftoasts "https://developer.android.com/guide/topics/ui/notifiers/toasts")

### 为什么两个方向的现象不一样

这次一个 App 通过 Flutter 的 `Fluttertoast.showToast()` 弹原生 Toast，另一个 App 用 Ant Design React Native 在应用内显示提示。React Native App 在前台时，屏幕上可能同时看到它自己的提示和后台 Flutter App 的原生 Toast。Flutter App 在前台时，React Native App 的提示留在后台界面里，虽然它的接口请求仍可能照常发出。

真机的广播历史还显示，厂商扫码服务发出的一条 `com.rfid.SCAN` 同时投递给了两个 App。两边处理了同一个条码，各自的业务提示又走了不同的显示路径。排查这类问题时，可以依次对照**广播投递记录、两个进程的请求日志、提示组件的实现**。光看屏幕上弹了几条提示，无法判断实际发了几个请求。

### 修复应该放在哪里

如果业务要求一次物理扫码只由前台页面处理，就在**条码进入业务逻辑、发接口之前**检查 App 是否在前台，以及当前页面是否允许扫码。只在弹 Toast 前做判断，可以藏掉后台报错，但后台仍会发请求。如果还想避免切换页面后看到旧提示，可以在异步请求返回时，再检查页面是否仍在前台。

验收时让两个 App 都停在扫码页，来回切换后各扫一次，核对每次只有前台 App 发出一条业务请求。再把两个 App 都退到桌面，确认从桌面按扫码键时，两边都不发业务请求。

### Android 版本会影响 Toast 表现

上面跨 App 显示的案例发生在 **Android 10**。从 Android 11 开始，当应用以 API 30 或更高版本为目标时，系统会阻止后台应用显示**自定义视图 Toast**，标准文本 Toast 仍可从后台发出。以 API 31 或更高版本为目标的应用，其标准文本 Toast 在 Android 12 上还有两行文字和显示应用图标的规则。复现时应同时记录设备系统版本、应用的 `targetSdkVersion` 和 Toast 的实现。 [Android 11 的 Toast 变更](https://link.juejin.cn/?target=https%3A%2F%2Fdeveloper.android.com%2Fabout%2Fversions%2F11%2Fbehavior-changes-11%23custom-toast-views "https://developer.android.com/about/versions/11/behavior-changes-11#custom-toast-views") · [Android 11 兼容性说明](https://link.juejin.cn/?target=https%3A%2F%2Fdeveloper.android.com%2Fabout%2Fversions%2F11%2Freference%2Fcompat-framework-changes%23change_background_custom_toast_block "https://developer.android.com/about/versions/11/reference/compat-framework-changes#change_background_custom_toast_block") · [Android Toast 概览](https://link.juejin.cn/?target=https%3A%2F%2Fdeveloper.android.com%2Fguide%2Ftopics%2Fui%2Fnotifiers%2Ftoasts "https://developer.android.com/guide/topics/ui/notifiers/toasts")
