# Scaling Managed Agents：把大脑和双手解耦

> **来源**：[Anthropic Engineering Blog](https://www.anthropic.com/engineering/managed-agents)
> **作者**：Lance Martin, Gabe Cemaj, Michael Cohen
> **日期**：2026-04-09

---

*想开始使用 Claude Managed Agents，请按照我们的[文档](https://platform.claude.com/docs/en/managed-agents/overview)操作。*

工程博客上有一个反复出现的话题：如何[构建有效的 agent](https://www.anthropic.com/engineering/building-effective-agents)，如何为[长时间运行的工作](https://www.anthropic.com/engineering/harness-design-long-running-apps)[设计 harness](https://www.staging.ant.dev/engineering/effective-harnesses-for-long-running-agents)。这些工作有一条共同的线索：harness 里编码了各种关于「Claude 自己做不到什么」的假设。而这些假设需要经常被重新审视，因为随着模型改进，它们会[过时](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)。

举一个例子：在之前的工作中，[我们发现](https://www.anthropic.com/engineering/harness-design-long-running-apps) Claude Sonnet 4.5 在感知到上下文上限临近时会过早收尾任务——这种行为有时被叫做「context anxiety（上下文焦虑）」。我们通过在 harness 里加入上下文重置来解决这个问题。但当我们把同一个 harness 用在 Claude Opus 4.5 上时，发现这个行为消失了。那些重置变成了死重。

我们预期 harness 还会继续演进。于是我们构建了 Managed Agents：Claude Platform 里的一个托管服务，替你运行长周期 agent。它通过一小组接口运作，这些接口的设计目标是比任何具体实现（包括我们今天运行的这些）活得更久。

构建 Managed Agents 意味着要解决计算领域的一个老问题：如何为「[还没被想到的程序](http://www.catb.org/esr/writings/taoup/html/ch03s01.html)」设计系统。几十年前，操作系统通过把硬件虚拟化成抽象——*进程、文件*——解决了这个问题，这些抽象足够通用，能容纳当时还不存在的程序。抽象比硬件活得更久。`read()` 命令并不关心它访问的是 1970 年代的磁盘组还是现代 SSD。底下的实现自由变化，而上层的抽象保持稳定。

Managed Agents 遵循同样的模式。我们把 agent 的组件虚拟化：session（会话，记录所有已发生事件的只追加日志）、harness（调用 Claude、并把 Claude 的工具调用路由到相应基础设施的循环）、sandbox（沙箱，Claude 可以在其中运行代码和编辑文件的执行环境）。这样一来，每个组件的实现都可以被替换而不干扰其他组件。我们对这些接口的形状有明确主张，但对接口背后跑什么不做限定。

![Managed Agents 架构](articles/a13/images/a13-001.png)

## 别养宠物

我们一开始把所有 agent 组件放进同一个容器，也就是说 session、agent harness 和 sandbox 共享一个环境。这种做法有好处：文件编辑就是直接的系统调用，也不需要设计服务边界。

但把所有东西耦合进一个容器之后，我们撞上了一个古老的基础设施问题：我们养了一只[*宠物*](https://cloudscaling.com/blog/cloud-computing/the-history-of-pets-vs-cattle/)。在「宠物 vs 牲口」的类比里，宠物是一个有名字、被精心照看、丢不起的个体，而牲口是可以互换的。在我们的案例里，服务器成了那只宠物：容器一挂，session 就丢了；容器没响应，我们就得把它护理回健康状态。

护理容器意味着调试无响应、卡死的 session。我们唯一的观察窗口是 WebSocket 事件流，但它无法告诉我们失败*出在哪里*——于是 harness 里的 bug、事件流里的丢包、容器离线，看起来全是一个样子。要弄清楚哪里出了问题，工程师得进容器里开一个 shell，但那个容器通常同时存放着用户数据，所以这种做法实际上等于我们没有调试能力。

第二个问题是，harness 假定 Claude 处理的任何东西都和它待在同一个容器里。当客户要求我们把 Claude 接到他们的虚拟私有云（VPC）时，他们要么得把网络和我们的对等互联，要么得在我们的环境里运行我们的 harness。一个写死在 harness 里的假设，在我们想把它接到不同基础设施上时成了麻烦。

## 把大脑和双手解耦

我们最终得到的方案，是把我们视为「大脑」的部分（Claude 及其 harness），既和「双手」（执行动作的 sandbox 与工具）解耦，也和「session」（session 事件日志）解耦。每一方都变成一个对其他几方几乎不做假设的接口，每一方都可以独立地失败或被替换。

**Harness 搬出容器。** 把大脑和双手解耦，意味着 harness 不再住在容器里。它像调用任何其他工具一样调用容器：`execute(name, input) → string`。容器变成了牲口。如果容器死了，harness 把这次失败捕获为一个工具调用错误，传回给 Claude。如果 Claude 决定重试，可以用标准配方重新初始化一个新容器：`provision({resources})`。我们再也不用把失败的容器护理回健康状态了。

![解耦后的架构](articles/a13/images/a13-002.png)

**从 harness 故障中恢复。** Harness 本身也变成了牲口。因为 session 日志位于 harness 之外，harness 里没有任何东西需要在崩溃中幸存。一个 harness 挂了，可以用 `wake(sessionId)` 重启一个新的，用 `getSession(id)` 取回事件日志，然后从最后一个事件继续。在 agent 循环过程中，harness 用 `emitEvent(id, event)` 向 session 写入，以保留一份持久的事件记录。

**安全边界。** 在耦合设计里，Claude 生成的任何不可信代码都和凭证跑在同一个容器里——因此一次 prompt injection 只需要说服 Claude 读取自己的环境就够了。攻击者一旦拿到这些 token，就能派生全新的、不受限制的 session，并把工作委托给它们。收窄权限范围是一个显而易见的缓解手段，但这实际上是在对「Claude 拿着受限 token 做不到什么」做假设——而 Claude 正变得越来越聪明。结构性的修复是：确保 token 从 Claude 生成代码所运行的 sandbox 里永远无法触及。

我们用了两种模式来保证这一点。认证信息既可以和某个资源绑定，也可以存放在 sandbox 之外的保险库里。对于 Git，我们在 sandbox 初始化时用每个仓库各自的访问令牌克隆仓库，并把它接进本地的 git remote。Git `push` 和 `pull` 在 sandbox 内部照常工作，而 agent 本身从不接触令牌。对于自定义工具，我们支持 MCP，并把 OAuth 令牌存进一个安全保险库。Claude 通过一个专用代理调用 MCP 工具；这个代理接收一个与 session 关联的令牌，然后可以从保险库里取出对应凭证，再去调用外部服务。Harness 永远不会知道任何凭证。

## Session 不是 Claude 的上下文窗口

长周期任务经常超出 Claude 上下文窗口的长度，而应对这一点的标准做法，全都涉及「保留什么」的不可逆决定。我们在之前关于[上下文工程](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)的工作里探讨过这些技术。例如，compaction（压缩）让 Claude 保存一份上下文窗口的摘要，memory 工具让 Claude 把上下文写入文件，从而实现跨 session 的学习。这些可以和 context trimming（上下文修剪）配合，后者有选择地移除旧的工具结果或 thinking 块之类的 token。

但对保留或丢弃上下文做不可逆决定，可能导致失败。很难知道未来的轮次会需要哪些 token。如果消息经过 compaction 步骤被转换，harness 会把已压缩的消息从 Claude 的上下文窗口里移除，而它们只有在被存储下来的前提下才可恢复。之前的工作[已经探索过](https://arxiv.org/pdf/2512.24601)一种应对方式：把上下文存储为一个活在*上下文窗口之外*的对象。例如，上下文可以是 REPL 里的一个对象，LLM 通过编写代码来过滤或切片它，以编程方式访问。

![Session 与上下文窗口](articles/a13/images/a13-003.png)

在 Managed Agents 里，session 提供了同样的好处，充当一个活在 Claude 上下文窗口之外的上下文对象。但它不是存放在 sandbox 或 REPL 里，而是持久地存储在 session 日志中。接口 `getEvents()` 让大脑可以通过选取事件流的位置切片来查询上下文。这个接口可以灵活使用：大脑可以从上次停下的地方继续读，可以在某个时刻之前回退几个事件查看前因，也可以在某个动作之前重读上下文。

任何取回的事件也可以先在 harness 里做转换，再传入 Claude 的上下文窗口。这些转换可以是 harness 编码的任何逻辑，包括为了提高 prompt 缓存命中率而做的上下文组织，以及各种上下文工程。我们把「session 里可恢复的上下文存储」和「harness 里任意的上下文管理」这两件事分开，是因为我们无法预测未来的模型会需要哪种具体的上下文工程。接口把上下文管理推给了 harness，只保证 session 是持久的、可供查询的。

## 多个大脑，多双手

![多个大脑 多双手](articles/a13/images/a13-004.png)

**多个大脑。** 把大脑和双手解耦，解决了我们最早的一批客户投诉之一。当团队想让 Claude 对他们自己 VPC 里的资源干活时，唯一的路径是把他们的网络和我们的对等互联，因为承载 harness 的容器假定每个资源都在它旁边。Harness 一旦不在容器里，这个假定就消失了。同样的改动还带来了性能回报。我们最初把大脑放进容器时，意味着有多少个大脑就要有多少个容器。对每个大脑来说，容器配置好之前无法进行任何推理；每个 session 都要预先支付完整的容器设置成本。每个 session——哪怕是从不触碰 sandbox 的 session——都得克隆仓库、启动进程、从我们的服务器拉取待处理事件。

这段空转时间体现为 time-to-first-token（TTFT，首 token 时间），它衡量的是 session 从接下工作到产出第一个响应 token 之间的等待时长。TTFT 是用户*感受*最真切的延迟。

把大脑和双手解耦，意味着容器只在需要时才由大脑通过工具调用 `(execute(name, input) → string)` 配置。因此一个不需要马上用容器的 session 不用等容器。编排层一旦从 session 日志里拉取到待处理事件，推理就可以开始。采用这种架构后，我们的 p50 TTFT 下降了大约 60%，p95 下降了 90% 以上。扩展到多个大脑，只是意味着启动多个无状态的 harness，并在需要时把它们接到双手上。

**多双手。** 我们还希望每个大脑能接到多双手上。在实践中，这意味着 Claude 必须对多个执行环境做推理，并决定把工作送到哪里——这是比在单个 shell 里操作更难的认知任务。我们起初把大脑放在单个容器里，是因为早期模型做不到这一点。随着智能水平提升，单个容器反而成了限制：那个容器一挂，大脑正伸向的每一双手的状态都丢了。

把大脑和双手解耦，让每只手都成为一个工具，`execute(name, input) → string`：进去一个名字和一份输入，返回一个字符串。这个接口支持任何自定义工具、任何 MCP 服务器，以及我们自己的工具。Harness 不知道 sandbox 是容器、手机，还是宝可梦模拟器。而既然没有任何一只手和任何一个大脑耦合，大脑之间可以互相传递手。

## 结语

我们面对的挑战是个老问题：如何为「还没被想到的程序」设计系统。操作系统把硬件虚拟化成足够通用的抽象，容纳了当时尚不存在的程序，因此延续了几十年。借助 Managed Agents，我们的目标是设计一个能容纳未来的 harness、sandbox 或 Claude 周边其他组件的系统。

Managed Agents 是同一精神下的一个元 harness（meta-harness）：对 Claude 将来需要的*具体* harness 不做限定。更准确地说，它是一个带有通用接口的系统，允许许多不同的 harness 存在。例如，Claude Code 是一个出色的 harness，我们在各类任务中广泛使用它。我们也展示过，针对特定任务的 agent harness 在狭窄领域表现出色。Managed Agents 可以容纳所有这些，并随着时间推移与 Claude 的智能相匹配。

元 harness 设计意味着对 Claude 周围的接口有明确主张：我们预期 Claude 需要操作状态（session）和执行计算（sandbox）的能力。我们也预期 Claude 需要扩展到多个大脑和多双手的能力。我们设计了这些接口，让它们能在长时间尺度上可靠且安全地运行。但我们对 Claude 需要多少个大脑和双手、它们位于何处，不做任何假设。

## 致谢

由 Lance Martin、Gabe Cemaj 和 Michael Cohen 撰写。特别感谢 Agents API 团队和 Jake Eaton 的贡献。
