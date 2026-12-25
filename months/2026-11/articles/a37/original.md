# Flutter 官方表示：AI 时代代码越来越容易写，为什么还要一套代码库？

[恋猫de小郭](https://juejin.cn/user/817692379985752/posts)

2026-10-23 2,043 阅读4分钟

最近不管是 Shopify 或者这两个月的舆论，貌似都在说：既然 AI 已经能低成本出 Swift 和 Kotlin 的原生代码，那企业为什么还要用 Flutter？直接让两个 Agent 分别维护 iOS 和 Android 不就好了？

![](images/img_001.webp)

> 编者图译（AI 辅助）｜图 1：插画：Flutter 吉祥物在长椅上读《Flutter 新闻》，报头下写着「突发新闻」。

对于这个，Flutter 官方的回答是：**持续维护成本**。

**大家理解的 AI 降低成本，实际上降低的是第一次把代码写出来的成本，但 App 上线几年的持续维护成本，比如让不同平台一直能保持相同的行为，一个 Bug 在多个代码仓库能都正常修复，这些都是成本。**

简单来说官方的角度是：

-   **一套代码库积累的不只是代码，还有大量产品决策和故障修复的历史**，AI 同时维护两套原生实现，但是可能把一个需求理解成两种行为落地都不同仓库里。
-   **写代码确实不慢，但是 AI 时代验收成本才是问题和瓶颈**，比如 Flutter 把热重载、Widget 测试、Analyzer 和运行时 Widget Inspector 接到 Agent 工具链，就是在试图缩短「修改—运行—检查」这样的循环
-   **Flutter 目前已经把 Agent 的工作流程当成工程基础设施维护**，包括 MCP、Skills、包作者提供的规则，还有真实插件里的测试门禁，也就是 Flutter 已经转型成面相 AI 的开发框架，这些其实我们之前都聊过了

其实这几个还挺好理解的，比如第一个，两套原生代码 AI 当然可以写，但行为偏差还是会在过程累积，一个结账状态机的例子：

-   iOS Agent 用异步流处理网络回包，发现旧请求过期就丢弃
-   Android Agent 用 Flow 实现时，但是反而把旧事件排队继续处理

> **这两边代码其实都合理，本地单元测试也可能通过，但是当用户在网络不稳定时触发重试，就有可能出现一端忽略旧结果，另一端又把旧结果写回状态的情况**。

![](images/img_002.webp)

> 编者图译（AI 辅助）｜图 2：并行智能体的难题。图中智能体 1 和 2 的轨迹逐渐分开。引文：「让两个自主智能体分别负责两套原生代码，协调工作并不会消失，反倒会出现难以预料的偏差。」

也就是，**AI 可以降低 Swift 和 Kotlin 的生产成本，但不是零成本就可以消除两套实现之间的需求理解、重试时序和边界行为差异**， 比如需求以后每改一次，两端还是需要各自实现和对照验证。

**这就是 Flutter 还存在的意义，特别是中小团队，Flutter 用一套 Dart 业务逻辑和状态机，至少可以让这部分行为只定义一次，UI 完整性也只需要验收一次，再共享到 iOS、Android 甚至鸿蒙等平台**。

当然，最重要还是，是 Flutter 开始给 Agent 建立验证闭环，比如 Flutter Stateful Hot Reload 可以走到低于 200 毫秒、Widget 测试低于 500 毫秒，对比传统原生构建需要 2～5 分钟，所以实际上 Agent 可以做到每修改一次代码，能直接看到确定性反馈，可以在相同时间里尝试和修正更多问题。

![](images/img_003.webp)

> 编者图译（AI 辅助）｜图 3：验证步骤对比（按图中说法）。
>
> - 从写好到运行：传统原生流程（Swift / Kotlin）每次构建、链接、归档并部署到模拟器需 2 至 5 分钟，调试四轮光等编译器就要 20 多分钟。Flutter 通过有状态热重载把改动注入运行中的 Dart 虚拟机，保留状态，用时不到 200 毫秒。
> - 自动测试：传统流程要管理开销很大的系统模拟器生命周期，还要在后台运行模拟器。Flutter 在隔离环境里运行无界面的组件测试，用时不到 500 毫秒。
> - 界面和状态检查：传统流程截取模拟器画面，让视觉模型根据像素猜测布局是否准确，速度慢，结果有不确定性。Flutter 通过 MCP 查询 Dart VM Service 和 DevTools，直接检查 Widget 树和 RenderObject 树，得到确定的结构化结果。

不过涉及原生插件这部分不可能也这么快，但是这部分才是 AI 时代最有价值的地方，以前你写 Flutter 最怕就是原生插件，没人适配，你自己又不懂，写起来就很烧心。

> 但是现在 AI 时代后，插件有问题直接改，这反而是一种优势。

目前官方维护了 [Flutter Agent Plugins](https://link.juejin.cn/?target=https%3A%2F%2Fgithub.com%2Fflutter%2Fagent-plugins "https://github.com/flutter/agent-plugins") 和 [Dart Skills](https://link.juejin.cn/?target=https%3A%2F%2Fgithub.com%2Fdart-lang%2Fskills "https://github.com/dart-lang/skills")，分别有 10 个 Flutter Skills 和 14 个 Dart Skills，配合 `dart mcp-server` 就能把静态分析、测试执行和运行时检查接进 Codex、Claude Code、Cursor 之类的开发工具。

> 甚至现在包作者可以直接把对应 Skill 跟着 `pub.dev` 依赖发布，开发者运行 `dart run skills@ get` 就能发现当前依赖提供的规则。

其他的 [A2UI](https://link.juejin.cn/?target=https%3A%2F%2Fa2ui.org%2F "https://a2ui.org/") 和 [GenUI SDK for Flutter](https://link.juejin.cn/?target=https%3A%2F%2Fdocs.flutter.dev%2Fai%2Fgenui "https://docs.flutter.dev/ai/genui") ，还是有 GenKit Agent SDK 什么的，这些都是 Flutter 围绕 AI 的适配和基建能力。

![](images/img_004.webp)

> 编者图译（AI 辅助）｜图 4：Flutter 与 AI。以下是图中列出的八项主张。
>
> 1. 单一代码库保存项目记忆：项目积累下来的知识有统一的权威出处。
> 2. 避免不可预测的偏差：共用状态机和架构，避免行为分叉、API 约定走样和额外协调成本。
> 3. 快速验证反馈：智能体可用有状态热重载和 MCP 检查，快速验证修改。
> 4. 生成式界面的理想载体：可移植的声明式框架适合流式呈现智能体实时生成的动态界面。
> 5. 覆盖多端：一套代码，六种或更多部署目标。
> 6. 多平台 GPU 加速渲染：Impeller 引擎在 Metal、Vulkan 和 OpenGL 上都能稳定达到每秒 120 帧。
> 7. 经企业应用验证的质量和稳定性：代码量大幅缩减，崩溃率接近零，用户评分与非 Flutter 应用在统计上没有差别。
> 8. 开发体验与 AI 支持：官方 AI 工具让编程智能体能以较高的准确度编写和重构代码。（原图末行有水印遮挡，只译可辨部分。）

**所以 Flutter 不只是跨平台框架，在 AI 时代它也进一步围绕 AI 在进化，这也是 Flutter 在 AI 时代的意义**。

## 链接

[flutter.dev/blog/ai-mak…](https://link.juejin.cn/?target=https%3A%2F%2Fflutter.dev%2Fblog%2Fai-makes-it-easy-to-migrate-flutter-makes-it-easy-to-scale "https://flutter.dev/blog/ai-makes-it-easy-to-migrate-flutter-makes-it-easy-to-scale")
