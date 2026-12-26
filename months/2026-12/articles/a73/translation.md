# 用稳定接口扩展托管智能体（Scaling Managed Agents with stable interfaces）

![](images/00-cover.jpg)

*按照我们的[文档](https://platform.claude.com/docs/en/managed-agents/overview)开始使用 Claude 托管智能体（Claude Managed Agents）。*

工程博客（Engineering Blog）上持续在谈的一个话题，是如何[构建有效的智能体](https://www.anthropic.com/engineering/building-effective-agents)，以及如何为[长时运行的工作](https://www.anthropic.com/engineering/harness-design-long-running-apps)（long-running）[设计脚手架](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)（harness）。贯穿这些工作的一条共同线索是：脚手架编码了关于 Claude 靠自己做不到什么的假设。然而，这些假设需要经常被质疑，因为随着模型改进，它们可能会[过时](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)。

仅举一例：在先前的工作中，[我们发现](https://www.anthropic.com/engineering/harness-design-long-running-apps) Claude Sonnet 4.5 会在感觉到上下文限制临近时提前把任务收尾——这种行为有时被称为「上下文焦虑（context anxiety）」。我们的应对是在脚手架中加入上下文重置（context reset）。但当我们把同一套脚手架用在 Claude Opus 4.5 上时，我们发现这种行为已经消失。这些重置变成了无用的负担。

我们预期脚手架会继续演化。因此我们构建了托管智能体（Managed Agents）：这是 Claude 平台（Claude Platform）上的一项托管服务，通过一小套旨在比任何特定实现——包括我们今天正在运行的实现——都更持久的接口，代你运行长视野（long-horizon）智能体。

构建托管智能体，意味着要解决计算领域的一个老问题：如何为「[尚未被想到的程序](http://www.catb.org/esr/writings/taoup/html/ch03s01.html)」设计系统。几十年前，操作系统通过把硬件虚拟化成抽象来解决这个问题——*进程（process）、文件（file）*——这些抽象足够通用，能容纳当时还不存在的程序。这些抽象比硬件活得更久。`read()` 命令并不关心它访问的是 1970 年代的磁盘组（disk pack），还是现代的 SSD。上层的抽象保持稳定，下层的实现则可以自由改变。

托管智能体遵循同一模式。我们把智能体的组件虚拟化了：会话（session，即所发生的一切构成的仅追加（append-only）日志）、脚手架（调用 Claude，并把 Claude 的工具调用路由到相关基础设施的循环），以及沙箱（sandbox，即 Claude 可以在其中运行代码和编辑文件的执行环境）。这样，每一项的实现都可以被替换，而不干扰其他项。我们对这些接口的形态持明确主张，对接口背后运行的是什么则不持主张。

![](images/01.png)

图译（图中文字）：图中标注 Tools + Resources / MCP（工具 + 资源／MCP）、Session（会话）、Harness（脚手架）、Sandbox（沙箱）、Orchestration（编排）。

## 不要收养宠物（Don’t adopt a pet）

我们一开始把全部智能体组件放进同一个容器，这意味着会话、智能体脚手架和沙箱共享同一个环境。这种做法有其好处，包括文件编辑是直接的系统调用（syscall），而且没有需要设计的服务边界。

但把一切耦合进一个容器之后，我们碰上了一个老的基础设施问题：我们收养了一只[*宠物*](https://cloudscaling.com/blog/cloud-computing/the-history-of-pets-vs-cattle/)。在宠物与牲畜（pets-vs-cattle）的类比里，宠物是有名字、需要亲手照料、你承担不起失去的个体，而牲畜是可互换的。在我们这里，那台服务器变成了这只宠物；如果容器失败，会话就丢失。如果容器无响应，我们就得把它护理回健康状态。

护理容器，意味着要调试那些无响应、卡住的会话。我们唯一能看进去的窗口是 WebSocket 事件流，但它无法告诉我们故障*出现在哪里*。这意味着：脚手架里的一个 bug、事件流里的一次丢包，或者容器下线，呈现出来都一样。要弄清出了什么问题，工程师得在容器内部打开一个 shell；但因为那个容器常常也存放着用户数据，这种做法实质上意味着我们缺乏调试的能力。

第二个问题是，脚手架假定 Claude 正在处理的任何东西都和它住在同一个容器里。当客户要求我们把 Claude 连接到他们的虚拟私有云（virtual private cloud）时，他们要么得把自己的网络与我们的网络做对等互联（peer），要么得在他们自己的环境里运行我们的脚手架。一个被写死在脚手架里的假设，在我们想把它连接到不同的基础设施时，就变成了问题。

## 把大脑和手解耦（Decouple the brain from the hands）

我们最终得到的办法，是把我们视为「大脑」（brain，即 Claude 及其脚手架）的部分，与「手」（hands，即执行动作的沙箱和工具）以及「会话」（会话事件的日志）都解耦开来。每一项都变成一个对其他项只做很少假设的接口，而且每一项都可以独立地失败或被替换。

**脚手架离开容器。** 把大脑与手解耦，意味着脚手架不再住在容器里面。它调用容器的方式，和调用任何其他工具一样：`execute(name, input) → string`。容器变成了牲畜。如果容器死了，脚手架把这次失败当作一次工具调用错误捕获，并把它传回给 Claude。如果 Claude 决定重试，就可以用一套标准配方重新初始化一个新容器：`provision({resources})`。我们不再需要把失败的容器护理回健康状态。

**从脚手架故障中恢复。** 脚手架也变成了牲畜。因为会话日志位于脚手架之外，脚手架里没有任何东西需要在一次崩溃之后幸存下来。当一个脚手架失败时，可以用 `wake(sessionId)` 重新拉起一个新的，用 `getSession(id)` 取回事件日志，并从最后一个事件继续。在智能体循环期间，脚手架用 `emitEvent(id, event)` 写入会话，以便保持一份持久的事件记录。

![](images/02.png)

图译：原文以图片给出一张接口表（Component / Interface (pseudocode) / Satisfied by），正文未复述，现按表译出如下：

| 组件 | 接口（伪代码） | 可由什么满足 |
| --- | --- | --- |
| Session（会话） | `getSession(session_id) -> (Session, Event[])`；`getEvents(session_id) -> PendingEvent[] // not yet processed`；`emitEvent(id, event)` | 任何能从任意事件位置按顺序消费、并接受幂等追加的仅追加日志——Postgres、SQLite、内存数组等。 |
| Orchestration（编排） | `wake(session_id) -> void` | 任何能以某个 ID 调用函数、并在失败时重试的调度器——cron 定时任务、队列消费者、while 循环等。 |
| Harness（脚手架） | `yield Effect<T> -> EffectResult<T>` | 任何会产出 effect、并把进展追加到 Session 的循环。 |
| Sandbox（沙箱） | `provision({resources})`；`execute(name, input) -> String` | 任何只需配置一次、之后可作为工具多次调用的执行器——本地进程、远程容器等。 |
| Resources（资源） | `[{source_ref, mount_path}]` | 任何容器可以按引用取用的持久存储——Filestore、GCS、git remote、S3。 |
| Tools（工具） | `{name, description, input_schema}` | 任何可以用一个名称和一种输入形状描述的能力——MCP 服务器、自定义工具等。 |

**安全边界。** 在耦合设计中，Claude 生成的任何不受信任的代码，都与凭据运行在同一个容器里——因此，一次提示注入（prompt injection）只需要说服 Claude 去读取它自己的环境。攻击者一旦拿到那些令牌（token），就可以拉起全新的、不受限制的会话，并把工作委托给它们。收窄作用域是显而易见的缓解办法，但这编码了一个关于「Claude 用有限令牌做不到什么」的假设——而 Claude 正在变得越来越聪明。结构性的修复，是确保令牌从 Claude 生成代码所运行的沙箱永远不可达。

我们用了两种模式来确保这一点。认证（auth）可以与一项资源捆绑，也可以保存在沙箱之外的保险库（vault）里。对于 Git，我们使用每个仓库的访问令牌，在沙箱初始化期间克隆该仓库，并把它接到本地的 git remote 上。Git 的 `push` 和 `pull` 可以在沙箱内部工作，而智能体始终不必自己经手这个令牌。对于自定义工具，我们支持 MCP，并把 OAuth 令牌存放在一个安全保险库里。Claude 通过一个专用代理（proxy）调用 MCP 工具；这个代理接收一个与该会话相关联的令牌。然后，代理可以从保险库取出对应的凭据，并向外部服务发起调用。脚手架永远不会被告知任何凭据。

## 会话不是 Claude 的上下文窗口（The session is not Claude’s context window）

长视野任务常常超出 Claude 的上下文窗口（context window）的长度，而应对这一点的种种标准做法，全都涉及关于保留什么的不可逆决定。我们在关于上下文工程（context engineering）的[先前工作](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)中探索过这些技术。例如，压缩（compaction）让 Claude 保存其上下文窗口的一份摘要，记忆工具（memory tool）让 Claude 把上下文写到文件里，从而使跨会话学习成为可能。这可以与上下文修剪（context trimming）配合；上下文修剪会有选择地移除一些令牌，例如旧的工具结果或思考块（thinking blocks）。

但有选择地保留或丢弃上下文的不可逆决定，可能导致失败。很难知道未来的回合（turn）会需要哪些令牌。如果消息被一个压缩步骤所变换，脚手架会把被压缩的消息从 Claude 的上下文窗口中移除；这些消息只有在已被存储的情况下才可恢复。先前的工作[已经探索过](https://arxiv.org/pdf/2512.24601)一些应对办法：把上下文存成一个活在上下文窗口*之外*的对象。例如，上下文可以是 REPL 里的一个对象，大语言模型（LLM）通过编写代码去过滤或切片，从而以编程方式访问它。

![](images/03.png)

图译：图中标注 Session（会话）、Harness（脚手架）、Events（事件）与 getEvents（读取事件的接口）。

在托管智能体中，会话提供同样的好处，充当一个活在 Claude 上下文窗口之外的上下文对象。但上下文并不是存放在沙箱或 REPL 之内，而是被持久地存放在会话日志里。接口 `getEvents(),` 允许大脑通过选取事件流的位置切片（positional slice）来查询上下文。这个接口可以灵活使用，使大脑能够从它上次停止阅读的地方接着读，在某个特定时刻之前倒回几个事件以看到前因，或者在某个特定动作之前重读上下文。

任何被取回的事件，也可以在传给 Claude 的上下文窗口之前，先在脚手架里被变换。这些变换可以是脚手架所编码的任何东西，包括为了达到高提示缓存命中率（prompt cache hit rate）而做的上下文组织，以及上下文工程。我们把「会话中可恢复的上下文存储」与「脚手架中任意的上下文管理」分开，是因为我们无法预测未来的模型会需要什么样的具体上下文工程。这些接口把那种上下文管理推入脚手架，并且只保证会话是持久的、可供盘问的。

## 许多大脑，许多手（Many brains, many hands）

**许多大脑。** 把大脑与手解耦，解决了我们最早的客户抱怨之一。当团队希望 Claude 针对他们自己的 VPC 中的资源工作时，唯一的路径是把他们的网络与我们的网络做对等互联，因为那个持有脚手架的容器假定每一种资源都坐在它旁边。一旦脚手架不再位于容器之中，这个假设就消失了。同一项改变还有性能上的回报。当我们最初把大脑放进一个容器时，这意味着许多大脑需要同样数量的容器。对每一个大脑而言，在那个容器被供应好之前，都不能进行推理；每一个会话都要预先支付完整的容器搭建成本。每一个会话，即便是那些永远不会碰触沙箱的会话，也必须克隆仓库、启动进程，并从我们的服务器拉取待处理事件。

这段空等时间体现在首令牌时间（time-to-first-token，TTFT）上。TTFT 衡量一个会话从接受工作到产出它的第一个响应令牌之间等待多久。TTFT 是用户最敏锐地*感觉到*的延迟。

把大脑与手解耦，意味着容器只在需要时才由大脑通过一次工具调用 `(execute(name, input) → string)` 来供应。因此，一个并不立刻需要容器的会话，就不必等待容器。一旦编排层（orchestration layer）从会话日志中拉出待处理事件，推理就可以开始。采用这一架构，我们的 p50 TTFT 大约下降了 60%，p95 下降了超过 90%。扩展到许多大脑，只是意味着启动许多无状态（stateless）的脚手架，并且只在需要时才把它们连接到手。

**许多手。** 我们还想要具备把每一个大脑连接到许多只手的能力。在实践中，这意味着 Claude 必须对许多执行环境进行推理，并决定把工作送到哪里——这是比在单个 shell 里操作更难的认知任务。我们起初把大脑放在单个容器里，是因为更早的模型还做不到这一点。随着智能扩展，单个容器反而变成了限制：当那个容器失败时，大脑正在伸进去的每一只手的状态就都丢失了。

把大脑与手解耦，使每一只手都成为一个工具，`execute(name, input) → string`：传入一个名字和一份输入，返回一个字符串。这个接口支持任何自定义工具、任何 MCP 服务器，以及我们自己的工具。脚手架并不知道沙箱是一个容器、一部手机，还是一个宝可梦模拟器（Pokémon emulator）。而且，因为没有任何一只手耦合到任何一个大脑上，大脑之间可以互相传递手。

![](images/04.png)

图译：图中标注 Harness（脚手架）与 Sandbox（沙箱）。

## 结论（Conclusion）

我们面对的挑战是一个老问题：如何为「尚未被想到的程序」设计系统。操作系统通过把硬件虚拟化成足够通用、能容纳当时还不存在的程序的抽象，已经持续了几十年。借助托管智能体，我们的目标是设计一个能够容纳未来围绕 Claude 的脚手架、沙箱或其他组件的系统。

托管智能体是同一精神下的元脚手架（meta-harness），对 Claude 未来将需要的*具体*脚手架并不持特定主张。相反，它是一个具有通用接口、从而允许许多不同脚手架存在的系统。例如，Claude Code 是一个优秀的脚手架，我们在各类任务中广泛使用它。我们也已经表明，面向特定任务的智能体脚手架在狭窄领域里表现出色。托管智能体可以容纳其中任何一种，并随时间匹配 Claude 的智能。

元脚手架设计意味着对 Claude 周围的接口持有明确主张：我们预期，Claude 将需要操纵状态（会话）和执行计算（沙箱）的能力。我们也预期，Claude 将需要扩展到许多大脑和许多手的能力。我们设计这些接口，是为了使它们能够在长时间视野上可靠且安全地运行。但我们不对 Claude 将需要的大脑或手的数量或位置做任何假设。

## 致谢（Acknowledgments）

撰稿：Lance Martin、Gabe Cemaj、Michael Cohen。感谢 N.T.A. 与 Jeremy Fox 就这些话题进行的有益讨论。特别感谢 Agents API 团队与 Jake Eaton 的贡献。
