# Android Studio Panda 1 正式版来了：JDK 终于不用手动配了，内存泄漏也有原生方案了

> 作者：黄林晴　来源：掘金　发布：2026-02-11
> 原文链接：https://juejin.cn/post/7605097326727266350

---

每次换电脑、拉新项目，最让 Android 开发者头疼的是什么？

不是 Gradle 同步慢，不是模拟器卡——是 **JDK 版本又不对了**。

明明本地装了 JDK 17，但项目要 JDK 21；CI 机器上跑得好好的，你的电脑就是编译不过。改 `JAVA_HOME`、改 Gradle 配置、改 IDE 设置……折腾半天，代码一行没写。

好消息：**Android Studio Panda 1 稳定版正式发布了**，这个问题终于被系统级解决了。

## Gradle Daemon JVM Criteria：JDK 管理的终极方案

这是 Panda 1 最重要的新功能，也是最值得升级的理由。

**一句话总结：Gradle 现在能自动找到、甚至自动下载正确的 JDK 了。**

### 以前的痛苦

    // 每个开发者都经历过的噩梦
    ❌ Could not determine java version from '21.0.1'
    ❌ Incompatible because this component declares a component for use during compile-time...
    ❌ Gradle Daemon disappeared unexpectedly (JDK version mismatch)

JDK 版本不一致导致的问题五花八门：编译失败、Daemon 进程崩溃、多个 Daemon 同时运行拖慢电脑……每个 Android 开发者都被折磨过。

### 现在的方案

Panda 1 引入了 **Gradle Daemon JVM Criteria**（基于 Gradle 9.2.0），工作原理是：

1.  1.  **自动检测**：Gradle 扫描你机器上已安装的 JDK，找到兼容版本
2.  2.  **自动下载**：如果找不到合适的 JDK，Gradle 自动帮你下载并配置
3.  3.  **全局一致**：无论是 IDE 构建还是命令行构建，使用的 JDK 完全一致

![image.png](images/img_001.webp)

### 实际效果

| 场景            | 以前                               | 现在                      |
| ------------- | -------------------------------- | ----------------------- |
| 新电脑拉项目        | 手动安装 JDK → 配置环境变量 → 修改 Gradle 设置 | **直接 Sync，自动搞定**        |
| 团队成员 JDK 版本不同 | 各种诡异编译错误                         | **自动统一版本**              |
| CI/CD 环境      | 维护 JDK 安装脚本                      | **Gradle 自动 Provision** |
| 多项目切换         | 频繁切换 JAVA\_HOME                  | **每个项目独立管理**            |

### 怎么迁移？

对于已有项目，Android Studio 会弹出通知，提供**一键迁移**选项，自动将旧的 Gradle JDK 配置迁移到新的 Daemon JVM Criteria。

手动配置路径：**File → Settings → Build, Execution, Deployment → Build Tools → Gradle**

## LeakCanary 集成到 Profiler：内存泄漏分析搬到 PC 端

如果你是 Android 开发者，大概率用过 LeakCanary——那个检测内存泄漏的神器。

但 LeakCanary 有个不太爽的地方：**泄漏分析是在设备端进行的**。手机本身的算力有限，分析大型 Heap Dump 的时候，设备会明显卡顿，甚至可能 OOM。

Panda 1 的做法很聪明：

**把 LeakCanary 的分析能力集成到 Android Studio Profiler 中，分析过程在开发机上执行。**

具体来说：

*   • Profiler 中新增了专门的 **LeakCanary Task**
*   • 内存泄漏分析从设备端转移到开发机，**性能大幅提升**
*   • 分析结果直接关联源码，支持 **Jump to Source** 一键跳转
*   • 还能一键将分析结果复制给 **Gemini** 进行智能解读

这意味着：你不再需要盯着手机屏幕看那堆 Reference Chain，而是在 IDE 里就能完成从**检测 → 分析 → 定位 → 修复**的完整流程。

![image.png](images/img_002.webp)

## Gemini AI 能力全面升级

AI 辅助开发已经不是新鲜事了，但 Panda 1 把 Gemini 的能力又往前推了一大步。

### AI 创建新项目

没错，你现在可以用自然语言描述需求，让 Gemini 帮你**生成一个完整的项目**：

*   • **New Project → Create with AI**
*   • 输入描述，比如「一个带底部导航的天气 App，使用 Compose + MVVM」
*   • Gemini 会生成结构化方案，然后**自主执行生成循环**

支持生成的项目类型：

*   • 单页面静态 UI 布局
*   • 多页面带导航的应用
*   • 集成 Gemini API 的 AI 增强应用
*   • 调用公开 API 的应用

![image.png](images/img_003.webp)

### AI 升级依赖

依赖升级一直是 Android 项目维护中最头疼的事情之一。升一个库，可能牵出一堆兼容性问题。

现在你可以：

*   • **Refactor → Update dependencies**
*   • 或者在 `libs.versions.toml` 中悬停版本号 → **Update all libraries with Gemini**

Gemini 会：

1.  生成升级计划概览
2.  逐步执行升级
3.  **自动解决升级过程中的编译错误**
4.  提供变更审查，支持接受或回滚

![image.png](images/img_004.webp)

### AI 崩溃修复建议

在 **App Quality Insights** 面板中，选择一个崩溃 → 点击 **Suggest a fix**，Gemini 会结合你的源码和崩溃堆栈，给出具体的修复建议。

![image.png](images/img_005.webp)

## Compose 开发体验升级

### Compose Preview Screenshot Testing

这是一个非常实用的新工具：**自动生成 UI 回归测试报告**。

*   • 为你的 Compose Preview 生成截图基准
*   • 后续每次修改，自动对比是否有 UI 变化
*   • 生成 HTML 格式的可视化报告
*   • 帮你在代码合入前就发现 UI 回归问题

![image.png](images/img_006.webp)

### Recomposition State Reads（Panda 2 预览）

这个功能目前在 Panda 2 Canary 中可用，但值得提前关注：

*   • 在 Layout Inspector 中**追踪 Recomposition 的触发原因**
*   • 查看是哪个 State 变量的变化导致了重组
*   • 支持 **Explain with AI** 用自然语言解释重组链路

对于优化 Compose 性能来说，这简直是神器。

## IntelliJ 2025.3 平台升级

Android Studio Panda 1 基于 **IntelliJ IDEA 2025.3** 平台，带来了底层的全面升级：

| 改进                     | 说明                                               |
| ---------------------- | ------------------------------------------------ |
| **Command Completion** | 输入 `.` 触发代码补全、后缀补全和 Action 建议；输入 `..` 只过滤 Action |
| **800+ Bug 修复**        | 大量稳定性和性能改进                                       |
| **Java 25 支持**         | 捆绑工具全面兼容 Java 25 运行时                             |
| **AI 增强**              | 支持连接自定义 AI Provider，与 Claude Agent 在统一聊天界面中交互    |
| **统一版本**               | IntelliJ 不再区分 Community 和 Ultimate，更多功能免费开放      |

## AGP 兼容性：3 年滚动支持策略

Panda 1 支持的 Android Gradle Plugin 版本范围：**AGP 4.0 - 9.0**

Google 推行了新的 **3 年滚动兼容策略**：每个 Android Studio 版本支持过去 3 年内发布的 AGP 版本。超过 3 年的旧版本将不再兼容。

这意味着如果你的项目还在用 AGP 3.x，是时候升级了。

## 其他值得关注的变化

*   • **Material Symbols 集成**：Vector Asset Studio 现在可以直接搜索和使用 Google Material Symbols 图标库，支持调整 Weight、Grade、Optical Size
*   • **Monochrome Icon 支持**：Image Asset Studio 新增 Monochrome 标签页，方便为 Android 13+ 创建主题化应用图标
*   • **Layout Inspector 3D 模式废弃**：官方认为标准 2D 视图和 Component Tree 已能满足绝大多数调试需求
*   • **Custom View Preview 废弃**：随着 Compose 成为主流，旧的自定义 View 预览功能正式退场
*   • **云服务版本限制**：从 Narwhal Feature Drop 开始，Gemini、Play Vitals、Firebase Crashlytics 等云服务仅支持最新稳定版及前 10 个月内的主要版本

## 怎么升级？

1.  1.  **已安装 Android Studio**：Help → Check for updates
2.  2.  **全新安装**：前往 developer.android.com/studio 下载
3.  3.  **版本号**：2025.3.1
4.  4.  **最低要求**：AGP 4.0+，推荐使用 AGP 9.0

## 写在最后

Android Studio 的更新节奏越来越快，从 Meerkat 到 Narwhal 到 Otter，再到现在的 Panda——动物园已经快凑齐了。

但 Panda 1 这次的更新，是真的解决了实际痛点：

*   • **JDK 自动管理**，终于不用在每台新电脑上都折腾一遍环境了
*   • **LeakCanary 集成**，内存泄漏分析从此在 IDE 里一站式完成
*   • **Gemini 全面加持**，从建项目到升依赖到修崩溃，AI 无处不在
*   • **Compose 测试工具**，UI 回归再也不用肉眼对比了

如果你还在用 Narwhal 或更早的版本，强烈建议升级。这一次的体验提升，是肉眼可见的。

**你最期待 Panda 1 的哪个功能？评论区聊聊你的开发体验。**

***

觉得有用的话，点个「在看」转发给你的 Android 开发同事吧\~
