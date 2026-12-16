# AI 手机之后，Agent OS 才是主战场

Gemini Intelligence 进入 Android，信号不是多一个 AI 功能，而是 Android 开始向 Agent OS 推进。


> Gemini Intelligence 将在今年夏季将Gemini AI融入Android系统，不是 Android 多了几个 AI 功能，而是 Google 开始把"理解上下文、填写表单、改写消息、创建 Widget、预约服务"这些动作放进系统层。

![](articles/a22/images/a22-001.jpg)

**图 1：Gemini Intelligence 功能示意图**

<br />

从Google 放出的 Android + Gemini Intelligence 信息看，是一次 AI 功能更新：智能 Autofill、Rambler、Create My Widget、自动预约课程，多了一组能在手机上执行任务的能力。但如果把它和最近几条线索放在一起看，含义会更清楚。

豆包手机助手已经把"手机 Agent"做成了可感知的产品形态：看屏幕、理解意图、操作 App、完成连续任务。OpenAI 与 Jony Ive / io 的合作，则说明模型公司也在寻找更可控的终端环境，不想永远被限制在一个 App 里。

Google 这次更直接。它手里已经有 Android，有系统权限、默认入口、App 生态和设备分发。Gemini Intelligence 进入 Android，信号不是"Google 又把 Gemini 放进手机了"，而是 Android 开始从传统 OS 往 Agent OS 推。

所以这篇文章讨论的不是 AI 手机这个硬件品类，而是同一个目标：移动设备上的下一层操作系统。手机只是物理载体，真正被争夺的是上下文、权限、App 调用和跨任务执行权。

## 设备只是载体

<br />

"AI 手机"这个词容易把问题带到硬件外壳上。

只看硬件，故事会变成谁要重新做手机、谁要抢 iPhone、谁要替代 Android。更有效的观察角度是设备承载什么系统能力。手机、耳机、眼镜、车机、手表都可以成为 Agent OS 的物理载体。

Agent OS 真正要解决的是执行问题。

一个移动端 Agent 如果只能聊天，它就是 App；如果能看屏幕、理解当前任务、跨 App 调用能力、在用户确认下完成多步操作，它才开始接近系统层能力。

这几件事都离不开 OS：

- 屏幕和 UI 上下文：Agent 要知道用户当前看到了什么、在哪个 App、处于什么任务状态。

- 权限模型：联系人、相册、位置、通知、日历、支付、后台任务，都不是普通 App 可以随便拿的。

- App 间协作：Intent、Deep Link、分享面板、默认应用、系统服务，决定 Agent 能不能把任务从一个 App 带到另一个 App。

- 用户确认机制：Agent 可以建议、准备、填写，但高风险动作必须有清晰授权和可回退路径。

- 开发者接口：如果每个 App 都只能靠 UI 自动点击，体验会不稳定；如果系统提供标准接口，Agent 才能规模化调用。

所以 AI 手机的竞争，不是"手机里多一个 AI 助手"。它更像是移动 OS 的升级竞赛。

## 豆包的路线

<br />

豆包手机助手的价值，不在于它是不是重新定义了手机硬件，而在于它把手机 Agent 这件事做成了一个可感知的产品形态。

![](articles/a22/images/a22-002.jpg)

**图 2：豆包手机助手官方演示图**

<br />

豆包手机在 Android 之上搭一层 Agent 执行体验，内置与系统之中使用系统权限，让 Agent 能识别屏幕、理解意图、操作 App、完成任务。

它已经超过传统 App 助手的边界。传统助手更多是"问答 + 快捷入口"，手机 Agent 要处理的是连续动作：打开 App、找入口、填信息、确认结果、必要时切换到另一个 App。

所以豆包路线更像"在 Android 上实现 Agent OS 体验"，完整 Agent OS 仍然受限于 Android 和 OEM。

它能证明需求，也能证明交互形态，但系统级分发和标准化不在自己手里。

## OpenAI 的路线

<br />

OpenAI 和 Jony Ive / io 的合作，不能简单理解成"OpenAI 要做 AI 手机"。OpenAI 官方页面讲的是 AI 设备和新的产品形态，并没有正式宣布一台手机。

![](articles/a22/images/a22-003.jpg)

**图 3：OpenAI phone 概念图**

<br />

这条路线的本质是：OpenAI 需要一个可控的终端环境。

模型能力越来越强，但模型如果只能待在 App 里，很多能力会被系统边界卡住。它看不到足够多的上下文，不能长期驻留在任务流里，也不能自然地接管设备上的多步操作。

做自有设备的吸引力在这里。它可以重新设计输入方式、唤醒方式、反馈方式、传感器组合和用户授权流程。OpenAI 不一定要复制今天的智能手机形态，它更可能想要一个围绕 AI 交互设计的新容器。

但这条路最难。

硬件只是第一步。更难的问题是：用户为什么带第二个设备？开发者为什么适配新的环境？原有 App、账号、支付、通知、内容服务怎么进入这个设备？

这些问题解决不了，自有 AI 设备就只能成为一个更漂亮的 AI 外设，达不到 Agent OS 的层级。

OpenAI 的优势是模型、产品定义和交互设计想象力；短板是移动 OS、App 生态和系统权限不在自己手里。它需要通过硬件去获得新的控制面，但硬件本身不等于 OS。

## Google 的路线

<br />

Google 的位置完全不同。

它不需要先证明用户为什么要换一台 AI 手机，因为 Android 已经在用户手里。它也不需要从零开始说服开发者进入一个新平台，因为 Android 本来就是移动 App 的主要平台之一。

Google 官方对 Gemini Intelligence 的表述很直接：Android 正在从 operating system 过渡到 intelligence system。

这个表述值得重视。

Google 提到的功能不是简单的聊天入口，而是几类系统级能力：

- 多步任务自动化：比如订车、购物、预约、从 Gmail 找课程大纲再把书加入购物车。

- 屏幕和图片上下文：比如用户在 Notes 里有一份购物清单，长按电源键唤起 Gemini，让它基于这份清单生成配送购物车。

- 更智能的 Autofill：用 Gemini 帮用户填写跨 App 和 Chrome 里的复杂表单，并且强调连接 Gemini 是 opt-in。

- Rambler：把自然口语整理成更适合发送的消息。

- Create My Widget：用自然语言创建 Android / Wear OS 上的功能型 widget。

另一篇 Google 官方文章也提到，Gemini 已经可以在手机上的 YouTube、Google Maps、Gmail、Spotify 等 App 之间完成任务；在 Galaxy S25 上，还可以操作 Samsung Calendar、Notes、Reminder、Clock 等 Samsung App。Multi-extension prompts 则允许用户在一个 prompt 里调用多个扩展，比如生成食谱后保存到 Samsung Notes 或 Google Keep。

这些点放在一起看，Google 正在让 Gemini 接近 Android 的执行层。

这就是 Google 的天然优势：Android 已经控制了移动设备上最关键的几层。

- 它有系统权限模型。

- 它有默认入口和系统 UI。

- 它有 App 间协作机制。

- 它有 Google Play 和开发者规则。

- 它有 Pixel、Samsung 等设备分发路径。

- 它还有 Gmail、Maps、Chrome、YouTube、Calendar 这些高频服务。

把 Gemini 放进 Android，Google 得到的是一个可以逐步接管系统任务流的 Agent 层。

## 三条路线

<br />

这三家公司看起来在做不同东西：豆包做手机助手，OpenAI 做 AI 设备，Google 把 Gemini 放进 Android。

放到 Agent OS 这个框架下，它们其实是在同一个问题上从三个方向靠近。

| 路线 | 代表 | 起点 | 优势 | 约束 |
|---|---|---|---|---|
| Android 上层 Agent | 豆包手机助手 | 基于 Android 做系统级体验 | 验证快，离真实手机使用场景近 | 系统权限、默认入口、分发规则不完全可控 |
| 自有 AI 设备 | OpenAI + io | 从硬件和交互形态切入 | 可以重设输入、反馈和授权方式 | 设备、用户习惯、开发者适配都要重建 |
| Android 原生升级 | Google | Android OS + Gemini | 有用户量、权限体系、应用平台和系统服务 | 要处理隐私、权限、OEM、监管和开发者接口 |

只看"谁做 AI 手机"，豆包和 OpenAI 会显得更激进，Google 像是在追赶。

换成"谁更接近 Agent OS"这个问题，Google 的位置反而更强。Agent OS 拼的是系统控制面，硬件外壳只是承载形式。

Agent 要跨 App 执行任务，最终会遇到几个硬问题：

第一，用户授权怎么设计。Agent 替用户操作，不等于可以替用户决定。哪些动作可以自动做，哪些必须确认，哪些必须二次验证，这是 OS 层问题。

第二，App 怎么暴露能力。靠 UI 自动点击可以做 Demo，但长期看不够稳定。App 需要提供更明确的 action schema、权限声明和执行回执。Android 如果把这套能力做成平台接口，开发者就要重新思考 App 的可调用性。

第三，隐私边界怎么守。屏幕内容、邮件、日历、购物车、表单、位置都可能成为 Agent 上下文。Agent OS 需要让用户知道它看了什么、用了什么、做了什么，并且可以随时停下。

第四，结果怎么验收。聊天回答错了可以重问，跨 App 操作错了可能会下单、预约、发消息。Agent OS 必须有任务进度、可取消、可回滚、可审计的交互设计。

单个 AI App 很难完整解决这些问题。

## 客户端要变

<br />

对客户端开发者来说，Agent OS 会改变 App 的设计假设。

过去 App 主要服务人类用户：页面给人看，按钮给人点，流程给人走。AI 助手最多提供搜索、问答、摘要和推荐。

Agent OS 出现后，App 还要服务 Agent。

UI 仍然重要，它是用户确认和监督的核心界面。但 App 需要多一层"可被 Agent 调用"的能力设计。

未来客户端可能要关注几件事：

- Action 暴露：App 的核心动作能不能被系统 Agent 安全调用，比如创建日程、加入购物车、保存笔记、发起导航。

- 状态可读：Agent 能不能理解当前页面状态、任务进度、错误原因，而不是只看到一堆无法解释的 UI 文本。

- 权限分级：低风险动作可以自动准备，高风险动作必须用户确认，涉及支付、发送、删除、公开发布时要更严格。

- 结果回执：Agent 调用 App 后，App 要返回明确结果，不能只靠"页面跳了一下"让 Agent 猜。

- 失败恢复：如果网络失败、库存变化、权限不足，App 要给 Agent 和用户都能理解的失败原因。

这会让客户端工程从"人机交互"扩展到"人、Agent、App、OS"的协作模型。

谁能提前把 App 能力结构化，谁在 Agent OS 里就更容易被调用。

## 结论

<br />

AI 手机这条线，后面大概率会继续热。

更值得跟踪的问题是：谁在控制 Agent 的执行环境。

豆包证明了 Android 上层 Agent 体验可以做得很接近真实任务。OpenAI 证明了模型公司想要自己的终端控制面。Google 现在给出的信号更强：如果 Android 自己升级成 Agent OS，AI 手机就不再是一个新硬件品类，而是 Android 设备的系统能力升级。

这对移动端开发者的影响会比一次发布会更长。

过去我们做 App，是把能力包装成页面。接下来，App 可能还要把能力包装成 Agent 可以理解、可以调用、可以验证的动作。

*** ** * ** ***

<br />

**迷斯特的小宇宙**，客户端技术背景，大前端技术、AI前沿技术分享，偶尔写写生活日记。

> 如果这篇文章对你有启发，点个「在看」或转发给朋友，是对我最大的支持 🙏
