# 自动驾驶代码库

后台智能体与企业软件交付的下一个时代。

自动驾驶代码库

## 后台智能体贯穿整个 SDLC。

软件交付的设计，始终围绕着坐在键盘前的人所面临的种种限制。如今，智能体在后台跨越数千个代码仓库自主运行。这一趋势已经在 Stripe 等公司展开，Stripe 最近发表了关于其 [Minions 平台](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)的文章，[Ramp](https://builders.ramp.com/post/why-we-built-our-background-agent) 也是如此。我们的旧流程已经无法再消化这些变化。现在，每一位工程负责人都在问同一个问题：**我们该如何从今天的交付流程，走向自动驾驶代码库？**


## 我们的系统受制于 localhost

自动补全演变成了编程智能体。编程智能体又演变成了在你笔记本电脑上并行运行的三个编程智能体。工程师们用上了 worktree、越来越多的终端、闲置的 Mac Mini。只要能运行更多智能体，什么办法都试。

但 localhost 并不是为此而生的。智能体争抢机器状态，机密信息暴露在外，而机器一旦休眠，一切就都停了。

这对独立开发者来说还行，但**对专业工程开发而言根本不可持续。**我们必须将工程师与工作站解耦。智能体需要在后台安全地、大规模地运行。
[阅读：Localhost 的最后一年，作者 Johannes Landgraf，Ona 联合创始人](https://ona.com/stories/the-last-year-of-localhost?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)

假顶峰

## 个人速度 ≠ 组织效能。

你推广了编程智能体。工程师们更快了。PR 蜂拥而至。

然而，周期时间纹丝不动。DORA 指标没有起色。积压任务越来越多。

因为收益在个人身上不断累积，而不是在组织层面。你越是持续投入编程智能体，却不去解决其周边系统的问题，就越会深陷其中。  
**这就是假顶峰。**


什么是后台智能体

## 答案：在后台运行的智能体

编程智能体需要你的机器，也需要你的注意力。后台智能体两者都不需要。它在云端自己的开发环境中运行：完整的工具链、测试套件，一应俱全。与你的设备和会话完全解耦。

在笔记本电脑上启动一个，用手机查看结果。通过 PR、Slack 讨论串、Linear 工单、webhook 触发它，或者直接手动启动一个。

你不用指挥它。你不用盯着它。这是一项异步任务：委派出去，转身去忙，稍后审查。它需要运行多久，就运行多久。

| | 编程智能体 | 后台智能体 |
|---|---|---|
| 运行位置 | 你的笔记本电脑或本地机器 | 云基础设施，远程触发 |
| 触发方式 | 由你手动调用 | 事件、定时计划、Slack 消息、API 调用 --- 任何信号 |
| 范围 | 一个代码仓库中的单项任务 | 跨代码仓库、团队以及整个 SDLC |
| 开发者的角色 | 参与执行闭环 --- 观察、引导、迭代 | 监督执行闭环 --- 给出提示，转身去忙，审查输出 |

步骤 01

<br />

## 建立后台智能体的基础构件

<br />

自主智能体需要你的笔记本电脑上并不存在的基础设施。下面这些构件，正是演示与实际部署之间的区别所在 --- 沙箱化执行、治理、与内部系统的连接、触发自动化，以及智能体集群协调。每一项都为下一项铺平道路。

开发环境

#### 智能体需要一台计算机

在后台运行的智能体需要自己的执行环境，具备完整的工具链、运行测试的能力，以及通过机密凭据访问系统的能力。

环境应当相互隔离、可复现，并与生产系统保持高度一致，从而支持智能体集群。其他一切都建立在这个基础之上。

模式 1

智能体拥有开发环境

智能体拥有完整的开发环境。一台虚拟机运行着开发容器，其中包含你的代码库、测试套件、数据库，以及内部网络访问能力。

这最接近人类开发者的工作方式。所有公开分享过智能体架构的企业，包括 Stripe 和 Ramp，都选择了这种模式。

模式 2

沙箱作为工具

智能体在服务器上或本地运行。当它需要执行代码时，会通过 API 调用一个独立的远程沙箱。沙箱运行代码并返回结果。这让机密信息和执行在一定程度上保持隔离，但智能体只能执行代码，无法进行完整的开发。

相比于改进自身工程工作流的组织，这更适合构建智能体产品的公司。

[阅读：不要自己构建沙箱，作者 Lou Bichard，Ona 的 Field CTO](https://ona.com/stories/dont-build-a-coding-agent-sandbox?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)

治理

#### 在运行时强制执行，而不是靠提示词

智能体是你系统中的行动主体。它们需要与人类贡献者相同的管控措施 --- 身份、权限、审计追踪。

区别在于：靠系统提示词（“请不要删除文件”）执行的治理，只是一种建议。在执行层强制落实的治理 --- 禁止清单、限定作用域的凭据、确定性的命令阻断 --- 才是真正的治理。没有这些，安全团队就会彻底否决自主智能体。而且他们有理由这么做。

上下文 \& 连接能力

#### 在你的防火墙之内

无法访问内部系统的沙箱，只是个玩具。智能体需要承担 IAM 角色并获取相应权限、查询数据库副本、调用内部 API，以及从私有镜像仓库拉取内容——这一切都要在你的网络内部完成。上下文和连接能力，让隔离执行变成真正有用的工作。

触发器

#### 将人从调用循环中移除

如果每次运行智能体都得由开发者输入提示词来启动，那你自动化的就不是工作流——只是工作本身。触发器将智能体与重要事件连接起来：定时计划、webhook、系统信号。每种模式都对应不同的范围和节奏。

⏱

#### 定时智能体

由定时器触发。可预测、有明确边界、大批量执行——更新依赖、全面检查代码规范、强制落实覆盖率要求。

⚡︎

#### 事件驱动智能体

由系统事件触发——有人创建 PR、某个 CVE 发布、某条告警触发。响应式、并发执行、始终监听。

⊞

#### 智能体集群

跨多个代码仓库执行同一项任务。每个智能体独立工作，产出各自的贡献。

◉

#### 智能体蜂群

多个智能体，一个共同成果。每个智能体负责不同方面，最终将结果汇聚成一份交付物。

#### 移动端

直接通过手机或 iMessage 触发一个或多个智能体。一条消息，整个集群便分头行动。全新的 TDD：出租车驱动开发。

集群协调

#### 一个意图，覆盖每个仓库

更新一个代码仓库，是编码智能体的任务。更新 500 个，则是集群的任务。将相同的沙箱复制到每个需要变更的仓库——并行配置、跟踪进度、汇总结果。个人生产力正是在这里转化为组织吞吐量。

步骤 02

<br />

## 找出你的系统瓶颈

<br />

这些基础构件赋予你能力。真正重要的是把它们用在哪里。这意味着要踏踏实实地做功课：调查开发者，与团队坐下来交流，梳理时间都花在了哪里。每个组织的瓶颈都不同。最值得优先解决的问题，并不总是一目了然。

代码审查以前所未有的速度积压

当你在不同上下文之间切换时，PR 一搁就是几个小时。规模扩大后，审查队列开始积压，即使编码速度加快，交付前置时间也没有缩短。后台智能体会在人类看到每个 PR 之前先行审查，让审查者专注于设计，而不是格式。

步骤 03

## 扩大你的软件工厂规模

工程组织是一个工业系统。如今，每个工位上都站着开发者：编写、审查、测试。后台智能体改变了这种运行模式。工厂照常运转，但你的工程师从*身处*循环之中，转为在循环*之上*进行监督。

每个 PR 都在人类看到之前由智能体审查

CI 故障在开发者收到呼叫通知前就已被调查并修复

开发者不再手动解决智能体 PR 中的合并冲突

智能体对每一起生产事故进行初步调查

安全漏洞在数小时内修补，而不是等上几个迭代周期

[阅读：软件开发工业化，作者：Ona 联合创始人 Christian Weichel](https://ona.com/stories/industrializing-software-development?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)

迈向自动驾驶式代码库

## 你的工程师不在循环之中。
他们在循环之上。

工厂车间正在运转。代码不断地、自主地被编写、审查、测试和部署。你的工程师在观察。设定约束。验证结果。

## 后台智能体实践

精选网络研讨会

自动驾驶式代码库的基础构件

为什么后台智能体不能运行在 localhost 上

沙箱化执行、治理、上下文与连接能力，以及智能体集群编排——这些基础设施构件，将编码智能体转变为自动驾驶式代码库。

2026 年 2 月 26 日 · 30 分钟

[报名](https://ona.com/events/background-agent-primitives?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)

应用场景深度解析

网络研讨会

大规模 CI 迁移

了解后台智能体如何自动完成数百个仓库的 CI 流水线迁移——无需人类参与循环。

2026 年 3 月 4 日

[报名](https://ona.com/events/agent-fleet-ci-migration?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)

网络研讨会

CVE 修复

从漏洞披露到部署修复，只需数小时，而非数周。后台智能体为你的整个代码库修补漏洞。

2026 年 3 月 11 日

[报名](https://ona.com/events/ai-cve-remediation?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)

网络研讨会

COBOL 到 Java 迁移

借助后台智能体实现遗留系统现代化——来自大规模自主执行的企业迁移项目的真实模式。

2026 年 3 月 18 日

[报名](https://ona.com/events/cobol-agent-fleets?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)


## 延伸阅读

1. \[1\]

   [我们为什么构建自己的后台智能体](https://builders.ramp.com/post/why-we-built-our-background-agent)https://builders.ramp.com/post/why-we-built-our-background-agent

   Ramp
2. \[2\]

   [Minions：Stripe 的一次完成式端到端编码智能体](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents

   Stripe
3. \[3\]

   [Minions：Stripe 的一次完成式端到端编码智能体——第 2 部分](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2

Stripe
4. \[4\]

   [两次接管之间的时间：软件指挥家的崛起](https://ona.com/stories/time-between-disengagements-the-rise-of-the-software-conductor?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)https://ona.com/stories/time-between-disengagements-the-rise-of-the-software-conductor

   Ona
5. \[5\]

   [软件开发工业化](https://ona.com/stories/industrializing-software-development?utm_source=background-agents&utm_medium=microsite&utm_campaign=background-agent-manual)https://ona.com/stories/industrializing-software-development

   Ona
6. \[6\]

   [迈向自动驾驶式代码库](https://cursor.com/blog/long-running-agents)https://cursor.com/blog/long-running-agents

   Cursor
7. \[7\]

   [扩大我们的长时间运行智能体研究预览范围](https://cursor.com/blog/self-driving-codebases)https://cursor.com/blog/self-driving-codebases

   Cursor
