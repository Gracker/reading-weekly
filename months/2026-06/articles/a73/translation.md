# 智能操作系统：让 AI 代理更有效地服务 Android 应用

_2026 年 2 月 25 日_

_发布：Matthew McCullough，Android 开发产品管理副总裁_

![](articles/a73/images/a73-001.png)

用户对设备上 AI 的期待，正在从根本上改变他们与应用交互的方式。过去，用户打开应用、一步步完成任务；现在，他们让 AI 代劳。在这种新的交互模型里，成功不再只是让用户打开你的应用，而是成功完成他们的任务，帮助他们更快做成更多事。

为了帮助你为这个代理化的未来演进应用，我们推出了一系列早期开发者能力，在应用与代理型应用、Gemini 这类个性化助手之间搭桥。虽然我们还处在 beta 早期，但我们在设计这些功能时始终把隐私和安全放在核心位置，这是我们在应用生态中探索这一范式转变的第一步。

## 用 AppFunctions 为应用赋能

Android [AppFunctions](https://developer.android.com/ai/appfunctions) 允许应用直接向 AI 代理和助手暴露数据与功能。借助 [AppFunctions Jetpack 库](https://developer.android.com/jetpack/androidx/releases/appfunctions)与[平台 API](https://developer.android.com/reference/android/app/appfunctions/package-summary)，开发者可以创建自描述的函数，代理型应用能够通过自然语言发现并执行它们。这类似于后端能力通过 MCP 云服务器声明，AppFunctions 为 Android 应用提供了端侧方案。和 [WebMCP](https://developer.chrome.com/blog/webmcp-epp) 很像，这些函数在设备本地执行，而不是在服务器上。

Galaxy S26 系列上三星相册与 Gemini 的集成展示了 AppFunctions 的实际效果。用户不必再手动翻相册，只需对 Gemini 说“给我看三星相册里我家猫的照片”。Gemini 接收查询，智能识别并触发正确的函数，然后直接在 Gemini 应用里展示三星相册返回的照片，用户无需离开。这个体验是多模态的，可以通过语音或文字发起。用户还可以在后续对话中使用返回的照片，比如通过短信发给朋友。

![](articles/a73/images/a73-002.png)

该集成目前已在 Galaxy S26 系列上线，很快会扩展到运行 OneUI 8.5 及以上版本的三星设备。通过 AppFunctions，Gemini 已经可以跨多个厂商的设备自动完成任务，覆盖[日历](https://support.google.com/gemini/answer/15305236?hl=en&ref_topic=16695931&sjid=2355454043249888712-NC&co=GENIE.Platform%3DAndroid&oco=1)、[笔记](https://support.google.com/gemini/answer/15230597?hl=en&ref_topic=16695931&sjid=2355454043249888712-NC&co=GENIE.Platform%3DAndroid&oco=1)和[任务](https://support.google.com/gemini/answer/15230285?hl=en&ref_topic=16695931&sjid=2355454043249888712-NC&co=GENIE.Platform%3DAndroid&oco=1)等应用类别。无论是协调日历事件、整理笔记，还是设置待办提醒，用户都能在一个地方简化日常事务。

![](articles/a73/images/a73-003.gif)

## 通过智能 UI 自动化启用代理型应用

AppFunctions 提供了结构化的框架，也给应用与 AI 代理、助手通信更多控制权，但我们知道并非每种交互都已经有专门集成。我们还在开发一套 UI 自动化框架，让 AI 代理和助手能够智能地在用户已安装的应用上执行通用任务，并内置用户透明度和控制能力。平台承担繁重的工作，开发者无需写代码就能获得代理触达。对于现阶段不想投入大工程去扩展触达的开发者，这是一种低成本的途径。

为了在完善框架的过程中获得反馈，我们率先在 Galaxy S26 系列和部分 Pixel 10 设备上推出早期预览：用户只需长按电源键，就能把多步任务委派给 Gemini。作为 Gemini 应用里的 beta 功能，初期支持美国与韩国餐饮外卖、杂货和网约车类别中的精选应用。无论是为口味各异的家人点一份复杂的披萨、与同事协调多站拼车，还是重新订购上次的杂货，Gemini 都能利用应用中已有的上下文帮助完成任务，不需要开发者做任何开发工作。

![](articles/a73/images/a73-004.gif)

任务在后台通过 UI 自动化执行时，用户始终拥有控制权。对于任何自动化操作，用户都可以选择通过通知或“实时视图”监控任务进度，也可以随时切回手动控制接管体验。Gemini 还被设计为在完成敏感任务（例如购买）之前提醒用户。

## 展望

在 Android 17 中，我们希望把这些能力扩展到更多用户、开发者和设备厂商。

我们目前正在与一小批应用开发者一起构建体验，随着生态演进聚焦高质量的用户体验。我们计划今年晚些时候公布更多细节，说明如何用 AppFunctions 和 UI 自动化为你的应用启用代理集成。敬请关注更新。
