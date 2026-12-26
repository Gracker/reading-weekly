# 构建有效的 AI 智能体（Building effective AI agents）

![](images/00-cover.jpg)

*注（Note）：自 2024 年 12 月（December 2024）以来，本文所描述的工具格局已有很大变化。关于我们目前的做法，请参阅[**我们如何构建 Claude Managed Agents（how we built Claude Managed Agents）**](https://www.anthropic.com/engineering/managed-agents)* *以及[**Managed Agents 文档（Managed Agents documentation）**](https://platform.claude.com/docs/en/managed-agents/overview)。*

过去一年，我们与数十个团队（dozens of teams）合作，他们在各个行业构建大语言模型（large language model, LLM）智能体（agents）。始终一致的是，最成功的实现并没有使用复杂框架或专用库。相反，他们用简单、可组合的模式来构建。

在这篇文章中，我们分享从与客户合作、以及我们自己构建智能体中学到的东西，并为开发者提供关于如何构建有效智能体的实用建议。

## 什么是智能体？（What are agents?）

「智能体（Agent）」可以有几种定义方式。一些客户把智能体定义为完全自主的系统：它们在较长时间内独立运行，使用各种工具来完成复杂任务。另一些人用这个词来描述更偏规定性的实现，也就是遵循预定义工作流的实现。在 Anthropic，我们把所有这些变体都归类为**智能体式系统（agentic systems）**，但在**工作流（workflows）**和**智能体（agents）**之间划出一条重要的架构区分：

- **工作流（Workflows）**是这样的系统：LLM 和工具通过预定义的代码路径被编排起来。
- **智能体（Agents）**则是这样的系统：LLM 动态地指导自己的流程和工具使用，并保持对如何完成任务的控制。

下面，我们将详细探讨这两类智能体式系统。在附录 1（“Agents in Practice”）中，我们描述客户发现这类系统特别有价值的两个领域。

## 何时使用智能体，何时不用（When (and when not) to use agents）

在用 LLM 构建应用时，我们建议尽可能找到最简单的解决方案，只在需要时才增加复杂度。这可能意味着根本不去构建智能体式系统。智能体式系统常常用延迟和成本换取更好的任务表现，你应当考虑这种权衡在什么时候说得通。

当更复杂的方案确有理由时，工作流为定义明确的任务提供可预测性和一致性；而当需要灵活性、以及大规模的由模型驱动的决策时，智能体是更好的选择。不过，对许多应用而言，用检索（retrieval）和上下文示例（in-context examples）来优化单次 LLM 调用，通常就够了。

## 何时以及如何使用框架（When and how to use frameworks）

有许多框架让智能体式系统更容易实现，包括：

- [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview)；
- [AWS 的 Strands Agents SDK（Strands Agents SDK by AWS）](https://strandsagents.com/latest/)；
- [Rivet](https://rivet.ironcladapp.com/)，一个拖放式 GUI 的 LLM 工作流构建器；以及
- [Vellum](https://www.vellum.ai/)，另一个用于构建和测试复杂工作流的 GUI 工具。

这些框架简化了调用 LLM、定义和解析工具、以及把多次调用串联起来等标准底层任务，因此容易上手。然而，它们常常制造额外的抽象层，可能遮住底层的提示和响应，使调试更难。它们也可能让人在更简单的设置已经够用时，仍忍不住增加复杂度。

我们建议开发者从直接使用 LLM API 开始：许多模式用几行代码就能实现。如果你确实使用框架，请确保你理解底层代码。对底层实现的错误假设，是客户出错的一个常见来源。

一些示例实现见我们的 [cookbook](https://platform.claude.com/cookbook/patterns-agents-basic-workflows)。

## 构建块、工作流与智能体（Building blocks, workflows, and agents）

在这一节，我们将探讨我们在生产中见过的智能体式系统常见模式。我们从基础构建块——增强型 LLM（augmented LLM）——开始，并逐步增加复杂度，从简单的组合式工作流到自主智能体。

### 构建块：增强型 LLM（Building block: The augmented LLM）

智能体式系统的基本构建块，是经过检索、工具（tools）和记忆（memory）等增强的 LLM。我们当前的模型可以主动使用这些能力——自己生成搜索查询、选择合适的工具，并决定保留哪些信息。

![](images/01.png)


增强型 LLM（The augmented LLM）

> 原图转写（编者据原图转写并译出，非作者正文）
> 标签：「输入（In）」（左）→「LLM」（中）→「输出（Out）」（右）。LLM 有三个挂件，各配一条双向箭头和一对标签：「检索（Retrieval）」（「查询 / 结果」）、「工具（Tools）」（「调用 / 响应」）、「记忆（Memory）」（「读 / 写」）。

我们建议把实现的重点放在两个方面：把这些能力裁剪到你的具体用例，并确保它们为你的 LLM 提供易用、文档完善的接口。实现这些增强有许多方式，其中一种是通过我们近期发布的[模型上下文协议（Model Context Protocol）](https://www.anthropic.com/news/model-context-protocol)。它允许开发者用一个简单的[客户端实现（client implementation）](https://modelcontextprotocol.io/tutorials/building-a-client#building-mcp-clients)，接入不断增长的第三方工具生态。

在本文其余部分，我们假定每次 LLM 调用都能使用这些增强能力。

### 工作流：提示链（Workflow: Prompt chaining）

提示链（Prompt chaining）把一项任务分解为一系列步骤，每一次 LLM 调用处理上一次调用的输出。你可以在任何中间步骤上加入程序化检查（见下图中的 “gate”），以确保流程仍在正轨上。

![](images/02.png)


提示链工作流（The prompt chaining workflow）

> 原图转写（编者据原图转写并译出，非作者正文）
> 链上标签：「输入（In）」→「LLM 调用 1」→「输出 1」→「门（Gate）」。从「门」出发，「通过（Pass）」继续到「LLM 调用 2」→「输出 2」→「LLM 调用 3」→「输出（Out）」；「失败（Fail）」向下分支到「退出（Exit）」。

**何时使用此工作流：** 此工作流适用于任务可以轻松、干净地分解为固定子任务的情形。主要目标是用延迟换取更高的准确度，办法是让每一次 LLM 调用都变成一个更容易的任务。

**提示链有用的例子：**

- 生成营销文案，然后把它翻译成另一种语言。
- 先写一份文档大纲，检查该大纲是否满足某些标准，再根据大纲撰写文档。

### 工作流：路由（Workflow: Routing）

路由（Routing）对输入进行分类，并把它导向专门的后续任务。此工作流便于关注点分离（separation of concerns），并构建更专门的提示。没有此工作流，针对一种输入做优化，可能会损害对其他输入的表现。

![](images/03.png)


路由工作流（The routing workflow）

> 原图转写（编者据原图转写并译出，非作者正文）
> 标签：「输入（In）」→ 一个标着「LLM 调用 / 路由器（Router）」的方框，扇出到「LLM 调用 1」「LLM 调用 2」「LLM 调用 3」三个方框，再汇合到「输出（Out）」。

**何时使用此工作流：** 路由适用于这样的复杂任务：存在更适合分开处理的不同类别，并且分类可以被准确完成——无论是由 LLM，还是由更传统的分类模型或算法。

**路由有用的例子：**

- 把不同类型的客户服务查询（一般问题、退款请求、技术支持）导向不同的下游流程、提示和工具。
- 把容易或常见的问题路由到更小、更具成本效率的模型，例如 Claude Haiku 4.5，把困难或不寻常的问题路由到能力更强的模型，例如 Claude Sonnet 4.5，从而优化最佳表现。

### 工作流：并行化（Workflow: Parallelization）

LLM 有时可以同时处理一项任务，再以程序方式聚合它们的输出。这种工作流，即并行化（parallelization），表现为两种关键变体：

- **分段（Sectioning）**：把任务拆成独立的子任务，并行运行。
- **投票（Voting）：** 把同一任务运行多次，以得到多样的输出。

![](images/04.png)


并行化工作流（The parallelization workflow）

> 原图转写（编者据原图转写并译出，非作者正文）
> 标签：「输入（In）」扇出到并行的「LLM 调用 1」「LLM 调用 2」「LLM 调用 3」三个方框，汇入标着「聚合器（Aggregator）」的方框，再到「输出（Out）」。

**何时使用此工作流：** 当拆开的子任务可以并行以换取速度，或者需要多种视角或多次尝试才能得到更高置信度的结果时，并行化是有效的。对于包含多重考量的复杂任务，若每个考量由单独一次 LLM 调用处理，LLM 通常表现更好，因为这样可以把注意力集中在每个具体方面。

**并行化有用的例子：**

- **分段（Sectioning）**：
	- 实现护栏（guardrails）：一个模型实例处理用户查询，另一个筛查不当内容或请求。这往往比让同一次 LLM 调用同时处理护栏和核心回复表现更好。
		- 为评估 LLM 表现而做自动化评估（evals）：每次 LLM 调用评估模型在给定提示上表现的一个不同方面。
- **投票（Voting）**：
	- 审查一段代码是否存在漏洞：若干不同的提示审查这段代码，若发现问题就将其标记。
		- 评估某段给定内容是否不当：多个提示评估不同方面，或要求不同的投票阈值，以平衡假阳性与假阴性。

### 工作流：编排者-工作者（Workflow: Orchestrator-workers）

在编排者-工作者（orchestrator-workers）工作流中，一个中心 LLM 动态拆解任务，把任务委托给工作者 LLM，并综合它们的结果。

![](images/05.png)


编排者-工作者工作流（The orchestrator-workers workflow）

> 原图转写（编者据原图转写并译出，非作者正文）
> 标签：「输入（In）」→「编排者（Orchestrator）」方框，连到「LLM 调用 1」「LLM 调用 2」「LLM 调用 3」三个工作者方框，再连到「综合者（Synthesizer）」方框 →「输出（Out）」。

**何时使用此工作流：** 此工作流很适合你无法预测所需子任务的复杂任务（例如在编程中，需要改动的文件数量，以及每个文件里改动的性质，很可能取决于任务）。尽管它在拓扑上与并行化相似，与并行化的关键区别在于灵活性——子任务并非预先定义，而是由编排者根据具体输入决定。

**编排者-工作者有用的例子：**

- 每次都对多个文件做复杂改动的编程产品。
- 需要从多个来源收集并分析信息、以寻找可能相关信息的搜索任务。

### 工作流：评估者-优化者（Workflow: Evaluator-optimizer）

在评估者-优化者（evaluator-optimizer）工作流中，一次 LLM 调用生成回复，另一次在循环中提供评估和反馈。

![](images/06.png)


评估者-优化者工作流（The evaluator-optimizer workflow）

> 原图转写（编者据原图转写并译出，非作者正文）
> 标签：「输入（In）」→「LLM 调用 / 生成者（Generator）」方框。上方标着「解决方案（Solution）」的回路通向「LLM 调用 / 评估者（Evaluator）」方框；由它出发，「接受（Accepted）」通向「输出（Out）」，下方标着「拒绝 + 反馈（Rejected + Feedback）」的回路回到生成者。

**何时使用此工作流：** 当我们有清晰的评估标准，并且迭代改进能提供可衡量的价值时，此工作流特别有效。契合良好的两个迹象是：第一，当人类把自己的反馈说清楚时，LLM 的回复可以被证明得到改进；第二，LLM 能够提供这样的反馈。这类似于人类写作者在产出一份打磨过的文档时可能经历的迭代写作过程。

**评估者-优化者有用的例子：**

- 文学翻译：其中有一些细微差别，译者 LLM 起初可能捕捉不到，但评估者 LLM 可以提供有用的批评。
- 需要多轮搜索和分析才能收集全面信息的复杂搜索任务，由评估者决定是否有必要继续搜索。

### 智能体（Agents）

随着 LLM 在关键能力上成熟——理解复杂输入、进行推理和规划、可靠地使用工具，以及从错误中恢复——智能体正在进入生产。智能体开始工作时，要么接受人类用户的命令，要么与人类用户进行交互式讨论。一旦任务明确，智能体就独立规划并运行，并可能回到人类那里，以获取进一步的信息或判断。执行期间，智能体必须在每一步从环境中获得「地面真值（ground truth）」（例如工具调用结果或代码执行），以评估自身进展，这一点至关重要。智能体随后可以在检查点、或遇到阻碍时暂停，等待人类反馈。任务常常在完成时终止，但纳入停止条件（例如最大迭代次数）以保持控制，也很常见。

智能体可以处理复杂精巧的任务，但其实现往往很直接。它们通常只是在循环中、根据环境反馈来使用工具的 LLM。因此，清晰而审慎地设计工具集及其文档至关重要。我们在附录 2（“Prompt Engineering your Tools”）中展开工具开发的最佳实践。

![](images/07.png)


自主智能体（Autonomous agent）

> 原图转写（编者据原图转写并译出，非作者正文）
> 标签：「人类（Human）」→「LLM 调用」方框；上方标着「行动（Action）」的箭头通向「环境（Environment）」方框；下方标着「反馈（Feedback）」的箭头回到「LLM 调用」；「停止（Stop）」位于回路底部。

**何时使用智能体：** 智能体可用于开放式问题：所需步骤数很难或不可能预测，而且你无法把一条固定路径硬编码进去。LLM 可能会运行很多轮，你必须对其决策有一定程度的信任。智能体的自主性使它们适合在受信任的环境中扩展任务规模。

智能体的自主性质意味着更高的成本，以及错误复合（compounding errors）的可能。我们建议在沙箱环境（sandboxed environments）中做大量测试，并配合适当的护栏。

**智能体有用的例子：**

以下例子来自我们自己的实现：

- 一个用于解决 [SWE-bench 任务（SWE-bench tasks）](https://www.anthropic.com/research/swe-bench-sonnet) 的编程智能体（coding Agent），这些任务涉及根据任务描述对许多文件进行编辑；
- 我们的[「计算机使用（computer use）」参考实现](https://github.com/anthropics/anthropic-quickstarts/tree/main/computer-use-demo)，其中 Claude 使用一台计算机来完成任务。

![](images/08.png)


编程智能体的高层流程（High-level flow of a coding agent）

> 原图转写（编者据原图转写并译出，非作者正文）
> 泳道时序图，四条泳道的表头从左到右是「人类（Human）」「界面（Interface）」「LLM」「环境（Environment）」。图中自上而下的标签依次为：「查询（Query）」（人类与界面之间）；「直到任务清楚（Until tasks clear）」（界面泳道左侧）；「澄清（Clarify）」「细化（Refine）」（界面泳道右缘一侧）；「发送上下文（Send context）」（界面与 LLM 之间）；「搜索文件（Search files）」「返回路径（Return paths）」「写代码（Write code）」（括注「直到测试通过（Until tests pass）」）「测试（Test）」「结果（Results）」「状态（Status）」（都在 LLM 与环境之间）；「完成（Complete）」（界面与 LLM 之间）；「展示（Display）」（人类与界面之间）。各箭头的起止与方向未逐条核对，以上按标签横坐标所在位置列出。

## 组合并定制这些模式（Combining and customizing these patterns）

这些构建块不是规定性的。它们是开发者可以塑造、组合以适应不同用例的常见模式。与任何 LLM 功能一样，成功的关键是衡量表现，并对实现进行迭代。再说一遍：只有当增加复杂度被证明能改善结果时，你才应当考虑增加复杂度。

## 总结（Summary）

在 LLM 领域取得成功，不是去构建最精密的系统，而是为你的需求构建*合适*的系统。从简单提示开始，用全面的评估来优化它们，只有当更简单的方案达不到时，才加入多步骤的智能体式系统。

在实现智能体时，我们尝试遵循三条核心原则：

1. 在智能体的设计中保持**简单（simplicity）**。
2. 通过明确展示智能体的规划步骤，把**透明（transparency）**放在优先位置。
3. 通过彻底的工具**文档和测试（documentation and testing）**，仔细打造你的智能体-计算机接口（agent-computer interface, ACI）。

框架可以帮助你快速上手，但在走向生产时，不要犹豫减少抽象层，改用基本组件来构建。遵循这些原则，你可以创建不仅强大，而且可靠、可维护、并受其用户信任的智能体。

## 附录 1：实践中的智能体（Appendix 1: Agents in practice）

我们与客户的合作显示出 AI 智能体两个特别有前景的应用，它们展示了上文所讨论模式的实用价值。这两个应用都说明：对于既需要对话也需要行动、有清晰的成功标准、能够形成反馈循环、并纳入有意义的人类监督的任务，智能体增加的价值最大。

### A. 客户支持（A. Customer support）

客户支持把熟悉的聊天机器人界面，与通过工具集成得到的增强能力结合起来。这对更开放的智能体是自然的契合，因为：

- 支持交互自然地沿着对话流程进行，同时又需要访问外部信息和采取行动；
- 可以集成工具来拉取客户数据、订单历史和知识库文章；
- 发放退款或更新工单等行动可以用程序处理；并且
- 成功可以通过用户定义的解决（user-defined resolutions）来清晰衡量。

若干公司已经通过基于用量的定价模型（usage-based pricing models）展示了这种方法的可行性：只对成功的解决收费，以此显示对其智能体有效性的信心。

### B. 编程智能体（B. Coding agents）

软件开发领域已经显示出 LLM 功能的显著潜力，能力从代码补全演进到自主解决问题。智能体特别有效，因为：

- 代码解决方案可以通过自动化测试来验证；
- 智能体可以用测试结果作为反馈，对解决方案进行迭代；
- 问题空间定义良好且有结构；并且
- 输出质量可以被客观衡量。

在我们自己的实现中，智能体现在可以仅根据 pull request 描述，在 [SWE-bench Verified](https://www.anthropic.com/research/swe-bench-sonnet) 基准上解决真实的 GitHub issue。然而，尽管自动化测试有助于验证功能，人类审查对于确保解决方案与更广泛的系统要求相一致，仍然至关重要。

## 附录 2：为你的工具做提示工程（Appendix 2: Prompt engineering your tools）

无论你在构建哪一种智能体式系统，工具都很可能是你的智能体的重要部分。[工具（Tools）](https://www.anthropic.com/news/tool-use-ga)使 Claude 能够与外部服务和 API 交互，办法是在我们的 API 中指定它们的确切结构和定义。当 Claude 响应时，如果它计划调用某个工具，就会在 API 响应中包含一个[工具使用块（tool use block）](https://docs.anthropic.com/en/docs/build-with-claude/tool-use#example-api-response-with-a-tool-use-content-block)。工具的定义和规格，应当得到与整体提示同等的提示工程关注。在这个简短的附录里，我们描述如何为你的工具做提示工程。

指定同一个动作，常常有几种方式。例如，你可以通过写一份 diff 来指定文件编辑，也可以通过重写整个文件。对于结构化输出，你可以在 markdown 里返回代码，也可以在 JSON 里返回。在软件工程中，这类差异是表面的，可以无损地从一种转换到另一种。然而，有些格式对 LLM 来说比其他格式难写得多。写 diff 要求在写出新代码之前，就知道块头（chunk header）里有多少行在变化。把代码写进 JSON（相比写进 markdown）需要对换行和引号做额外转义。

我们关于如何决定工具格式的建议如下：

- 给模型足够的 token，让它在把自己写进死角之前先「思考（think）」。
- 让格式接近模型在互联网文本中自然见过的样子。
- 确保没有格式「开销（overhead）」，例如必须对成千上万行代码保持准确计数，或者对它写出的任何代码做字符串转义。

一条经验法则是：想想人机界面（human-computer interfaces, HCI）投入了多少努力，并计划在打造良好的*智能体*-计算机接口（agent-computer interfaces, ACI）上投入同样多的努力。关于如何做到这一点，下面是一些想法：

- 站在模型的位置上想。根据描述和参数，如何使用这个工具是否一目了然，还是你需要仔细想一想？如果是后者，那么对模型来说很可能也是如此。一个好的工具定义常常包括使用示例、边界情况、输入格式要求，以及与其他工具之间的清晰边界。
- 你可以怎样修改参数名称或描述，让事情更显而易见？把这想成为团队里的初级开发者写一份出色的 docstring。当使用许多相似的工具时，这一点尤其重要。
- 测试模型如何使用你的工具：在我们的 [workbench](https://console.anthropic.com/workbench) 里运行许多示例输入，看看模型会犯什么错，然后迭代。
- 对你的工具做[防错（Poka-yoke）](https://en.wikipedia.org/wiki/Poka-yoke)。改变参数，使犯错变得更难。

在构建我们用于 [SWE-bench](https://www.anthropic.com/research/swe-bench-sonnet) 的智能体时，我们实际上花在优化工具上的时间，比花在整体提示上的更多。例如，我们发现：在智能体离开根目录之后，模型会在使用相对文件路径的工具上犯错。为了修复这一点，我们把工具改成始终要求绝对文件路径——并且我们发现，模型毫无差错地使用了这种方法。
