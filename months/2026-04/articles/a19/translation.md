# 用 Android 模拟器测试多设备交互

![作者头像](articles/a19/images/a19-001.png)

_作者：Steven Jenkins，Android Studio 产品经理_

![图 32](articles/a19/images/a19-002.png)

借助 Android 模拟器，测试多设备交互现在比以往任何时候都更容易。无论你是在开发多人游戏、把移动应用扩展到多种形态因子，还是推出需要设备连接的虚拟设备，Android 模拟器现在都原生支持这些开发者场景。

以前，把多个 Android 虚拟设备（AVD）互连会带来很大的阻力。仅仅是为了让两个模拟器连起来，就得手动管理复杂的端口转发规则。

现在你可以利用 Android 模拟器的新网络栈，它为你的所有 AVD 带来零配置的点对点连接。

### 互连模拟器实例

Android 模拟器的新网络栈改变了模拟器之间的通信方式。以前，每个虚拟设备运行在自己的局域网（LAN）上，实际上与其他 AVD 隔离。新的 Wi-Fi 网络栈改变了这一点：它创建一个共享的虚拟网络背板，把同一台宿主机上所有运行中的实例桥接起来。

#### 主要好处：

- **零配置：**不再需要手动端口转发或编写 adb 命令脚本。同一宿主机上的 AVD 出现在同一个虚拟网络里。
- **点对点连接：**Wi-Fi Direct 和网络服务发现（NSD）等关键协议可以在模拟器之间开箱即用。
- **更高的稳定性：**解决了旧网络栈中长期存在的稳定性问题，比如数据丢失和连接中断。
- **跨平台一致性：**在 Windows、macOS 和 Linux 上表现相同。

### 使用场景

增强后的模拟器网络支持广泛的多设备开发场景：

- **多设备应用：**在手机和另一台 Android 设备之间测试文件共享、本地多人游戏或控制流。
- **持续集成：**构建健壮的自动化多设备测试流水线，不再有不稳定网络脚本。
- **Android XR 和 AI 眼镜：**在 Android Studio 内轻松测试手机与眼镜之间的伴生应用配对和数据流。
- **汽车与 Wear OS：**验证移动设备与车机头单元或智能手表之间的连接流程。

![图 33](articles/a19/images/a19-003.gif)

_新的模拟器网络栈允许多个 AVD 共享一个虚拟网络，_
_从而实现零配置的直接点对点通信。_

### 开始使用

这项新的网络能力在最新的 Android 模拟器发布版（36.5）中默认启用，可通过 [Android Studio SDK Manager](https://developer.android.com/studio/intro/update#sdk-manager) 获取。只需更新你的模拟器，然后启动多个设备！

如果你需要禁用此功能或想了解更多，请参阅我们的[文档](https://developer.android.com/studio/run/emulator-networking-interconnect)。

一如既往，我们感谢任何反馈。如果你发现 bug 或问题，请[提交 issue](https://developer.android.com/studio/report-bugs)。你也可以在 [LinkedIn](https://www.linkedin.com/showcase/androiddev/posts/?feedView=all)、[Medium](https://medium.com/androiddevelopers)、[Youtube](https://www.youtube.com/c/AndroidDevelopers/videos) 或 [X](https://x.com/androidstudio) 上加入我们活跃的 Android 开发者社区。
