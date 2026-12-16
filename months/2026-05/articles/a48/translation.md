
[Source page 1]

深入研究克劳德代码:当今和未来人工智能代理系统的 设计空间

刘家成1、赵晓涵1、商欣怡1,2、佘志强 n1,†

1VILA 实验室,穆罕默德·本·扎耶德人工智能大学,2伦敦大学学院†通讯作者

Claude Code 是一种代理编码工具,可以代表用户运行 shell 命令、编辑文件和调用外部服务。本研究 通过分析公开的 TypeScript 源代码a,并进一步将其与 OpenClaw 进行比较,描述了其综合架构。Ope nClaw 是一个独立的开源 AI 代理系统,可以从不同的部署环境中回答许多相同的设计问题。我们的 分析确定了推动架构的五种人类价值观、哲学和需求(人类决策权、安全保障、可靠执行、能力放大 和上下文适应性),并通过十三个设计原则追踪它们到具体的实施选择。该系统的核心是一个简单的 while 循环,用于调用模型、运行工具并重复。然而,大多数代码都存在于围绕此循环的系统中:具 有七种模式和基于 ML 的分类器的权限系统、用于上下文管理的五层压缩管道、四种可扩展性机制( MCP、插件、技能和挂钩)、子代理委派和编排机制以及面向附加的会话存储。与多通道个人助理网 关 OpenClaw 的比较表明,当部署上下文发生变化时,相同的重复设计问题会产生不同的架构答案: 从每个操作安全评估到外围级访问控制,从单个 CLI 循环到网关控制平面内的嵌入式运行时,从上下 文窗口扩展到网关范围的功能注册。我们最终根据最近的经验、架构和政策文献确定了未来代理系统 的六个开放设计方向。我们的 GitHub 位于:https://github.com/VILA-Lab/Dive-into-Claude-Code。

通讯作者:沉志强(Zhiqiang.Shen@mbzuai.ac.ae)

av2.1.88,链接。免责声明:本作品中使用的所有材料均来自公开的在线资源。我们没有使用任何私人、机密或未经授权的 材料,并且我们无意侵犯任何版权或知识产权。源代码的原始知识产权属于Anthropic。

## 1 简介

人工智能辅助软件开发已经从 GitHub Copilot(Chen 等人,2021)等自动完成式工具,通过 Cursor(Cursor ,2026)等 IDE 集成助手,发展到自主规划多步修改、执行 shell 命令、读写文件以及迭代自己的输出的完 全代理系统。 Claude Code (Anthropic, 2026a) 是 Anthropic (Anthropic, 2026c) 发布的代理编码工具。其官方文 档描述了一个“代理循环”,它计划和执行行动以实现目标,并且可以调用工具、评估结果并继续直到任务 完成1。这种从建议到自主行动的转变引入了基于完成的工具没有对应的架构要求。这些需求定义了一个设计 空间,一组重复出现的问题,涵盖每个编码代理必须导航的安全性、上下文管理、可扩展性和委派等主题。 这项研究使用克劳德代码的源代码级分析来展示一个生产系统如何回答这些问题。

尽管采用率不断提高,Anthropic 发布了面向用户的 Claude Code 文档,但没有详细的架构描述。本研究使用 源代码分析来描述架构设计决策。 Anthropic 对 132 名工程师和研究人员进行的内部调查(Huang 等人,2025 )报告称,大约 27% 的 Claude Code 辅助任务是如果没有该工具就不会尝试的工作,这表明该架构能够实现 高质量的新工作流程,而不仅仅是加速现有的工作流程。

1https://code.claude.com/docs/en/how-claude-code-works.

1

a rX

iv

.S E

A p

[Source page 2]

在这项工作中,我们首先确定了推动架构的五种人类价值观/哲学和十三种设计原则(第 2 节),然后将分析 分为三个部分:

1.设计空间分析。我们识别重复出现的设计问题(推理在哪里、迭代循环如何构建、采用什么安全态势、 扩展表面如何分区、上下文如何管理、如何跨子代理委派工作以及会话如何持续),并通过 7 个组件的高 级结构和 5 层子系统架构分析 Claude Code 的答案,将每个选择跟踪到特定的源文件(第 3 节)。该分析 旨在加深对系统机制的理解,为更好、更强大的代理系统的设计提供信息。

2. 与OpenClaw的架构对比。除了分析 Claude Code 本身之外,我们还将其设计理念与开源代理系统 OpenC law(Steinberger 和 OpenClaw Contributors,2026)(一个多渠道个人助理网关)的设计理念进行了六个设 计维度的比较,以展示相同的重复问题如何在不同的部署环境下产生不同的答案(第 10 节),以突出商 业软件和开源软件之间的共同原则和关键区别。这种比较有助于揭示部署设置、产品目标、安全要求和用 户假设如何以不同的方式影响架构选择。通过研究这些系统的汇聚点和分歧点,我们的研究旨在为未来更 强大的代理系统的设计提供有用的指导和实用见解。

3.为未来代理系统开放方向。基于设计空间分析和 OpenClaw 对比,第 12 节确定了六个开放方向,涵盖可 观察性评估差距、跨会话持久性、利用边界演化、水平缩放、治理和评估镜头,每个方向都借鉴了经验、 架构和政策文献。作为评估镜头,我们的研究还揭示了一个悬而未决的问题:虽然克劳德代码代理系统大 大增强了程序员和最终用户的短期能力,但它提供了有限的机制,明确支持长期的人类改进、更深入的理 解和持续的代码库一致性。

核心代理循环是一个带有状态管理的 while-true 循环。安全性、可扩展性、上下文管理、委派和持久性的周 围子系统构成了实现的大部分。源代码级分析2使我们能够直接从系统本身识别设计选择、子系统边界和实现 权衡,而不是仅从产品描述中推断它们。

运行示例。为了保持架构具体,我们通过第 3 节到第 9 节跟踪任务“修复 auth.test.ts 中的失败测试”。这个 示例说明了看似简单的用户请求如何激活多个架构层,包括工具调用、权限检查、上下文选择、迭代修复、 委派和会话持久性。

论文组织。第 2 部分确定了推动架构的人类价值观和设计原则。第 3 节介绍了高层架构及其回答的设计问题 。第 4 节到第 9 节分别分析了主要子系统的设计选择。第 10 节将分析与 OpenClaw 进行对比,第 11 节提供 讨论,第 12 节调查未来代理系统的开放问题。第 13 节和第 14 节介绍了相关工作和结论。 B 部分描述了证 据基础和方法。

## 2 设计理念、设计原则和架构动机

生产编码代理由人类构建,为人类服务,它们嵌入的架构决策反映了其创建者认为重要的内容。本节确定了 激发 Claude Code 设计的人类价值观,通过重复出现的设计原则追踪它们,并构建了组织第 3 节至第 9 节中 分析的设计空间问题。

Anthropic 的安全代理框架提出了一个核心张力:“代理必须能够自主工作;他们的独立运作正是使他们有价 值的原因。但人类应该保留对其目标实现方式的控制”(Anthropic,2025a)。克劳德宪法没有通过严格的 决策程序来解决这个问题

2Our analysis is grounded primarily in the source code, supplemented by official Anthropic documentation and selected community analysis, Section B details the evidence base and methodology.

2

[Source page 3]

而是通过培养“可以根据具体情况应用的良好判断力和合理价值观”(Anthropic,2026b)。这些承诺以及 有关开发人员实际如何使用该工具的实证结果(Huang 等人,2025;McCain 等人,2026)指出了塑造架构的 五种人类价值观。

## 2.1 五种价值观和理念

人类决策权。人类保留对系统功能的最终决策权,通过主要层次结构(人择,然后操作员,然后用户)组织 ,正式确定谁对什么拥有权力(人择,2026b)。该系统的设计使人类能够进行知情控制:他们可以实时观 察操作、批准或拒绝提议的操作、中断兼容的正在进行的操作以及事后审核。当 Anthropic 发现用户批准了 9 3% 的权限提示时(Hughes,2026),回应不是添加更多警告,而是重构问题:定义代理可以在其中自由工 作的边界(沙箱、自动模式分类器),而不是用户一旦习惯就停止审查的每个操作批准(Dworken 和 Weller-Davies,2025)。

安全、安保和隐私。该系统可以保护人类及其代码、数据和基础设施免受伤害,即使人类不专心或犯错误。 这与人类决策权威不同:权威是关于人类选择的权力,而安全是关于系统即使在这种权力失效时也有保护的 义务。 Anthropic 的安全代理框架将安全代理交互和跨扩展交互的隐私保护分别确定为核心承诺(Anthropic ,2025a)。自动模式威胁模型(Hughes,2026)明确针对四种风险类别:过度急切的行为、诚实的错误、提 示注入和模型错位。

可靠的执行。代理按照人类实际的意思去做,随着时间的推移保持一致,并支持在宣布成功之前验证其工作 。该值涵盖单轮正确性(它是否忠实地解释了请求?)和长期可靠性(它是否在上下文窗口边界、会话恢复 和多代理委托之间保持一致?)。 Anthropic 的产品文档(Anthropic,2026d)描述了代理重复直到任务完成 的三阶段循环:收集上下文、采取行动和验证结果。代理设计指南(Schluntz 和Zhang,2024)进一步强调每 一步的“来自环境的基本事实”都会评估进展。安全带设计指南(Rajasekaran,2026)同样指出,即使质量 平庸,“代理人往往会通过自信地赞扬工作来做出回应”,从而促使将生成与评估分开。

能力放大。该系统大大增加了人类每单位努力和成本所能完成的工作。 Anthropic 的内部调查(Huang 等人 ,2025)(在第 1 节中讨论)表明,该架构支持全新的工作流程,而不仅仅是更快的现有工作流程:大约 27 % 的任务代表了原本不会尝试的工作。该系统被其创建者描述为“一个 Unix 实用程序,而不是传统产品” ,由“有用、可理解和可扩展”的最小构建块构建而成(Cherny 和 Wu,2025)。该架构投资于确定性基础 设施(上下文管理、工具路由、恢复),而不是决策脚手架(显式规划器或状态图),其前提是功能日益强 大的模型从丰富的操作环境中获益更多,而不是从限制其选择的框架中受益。

情境适应性。该系统适合用户的特定环境(他们的项目、工具、惯例和技能水平),并且关系随着时间的推 移而改善。扩展架构(CLAUDE.md、技能、MCP、挂钩、插件)提供了多个上下文成本级别的可配置性( 第 6 节和第 7 节)。纵向数据(McCain 等人,2026)显示,人与代理的关系不断发展:自动批准率从少于 5 0 次会话时的约 20% 增加到 750 次会话时的 40% 以上。这种模式被描述为“由模型、用户和产品共同构建” 的自主性,意味着系统是针对信任轨迹而不是固定的信任状态而设计的。 MCP 对 Linux 基金会 Agentic AI 基金会(The Linux Foundation,2025)的捐赠反映了这一价值的生态系统维度。

3

[Source page 4]

**表 1 设计原则、它们所服务的价值以及各自回答的设计空间问题。原则映射到多种价值观;实现出现在指定的部分中。**

Principle Values Served Design Question Sections

Deny-first with human escalation Authority, Safety Should unrecognized actions be allowed, blocked, or escalated to the human? 5, 8, 9

Graduated trust spectrum Authority, Adaptability Fixed permission level, or a spectrum users traverse over time? 5

Defense in depth with layered mechanisms Safety, Authority, Reliability Single safety boundary, or multiple overlapping ones using different techniques? 3, 5

Externalized programmable policy Safety, Authority, Adaptability Hardcoded policy, or externalized configs with lifecycle hooks? 5, 6

Context as scarce resource with progressive management Reliability, Capability What is the binding resource constraint, and how to manage it: single-pass truncation or graduated pipeline? 4, 6, 7, 8

Append-only durable state Reliability, Authority Mutable state, checkpoint snapshots, or append-only logs? 4, 9

Minimal scaffolding, maximal operational harness Capability, Reliability Invest in scaffolding-side reasoning, or operational infrastructure that lets the model reason freely? 3, 4

Values over rules Capability, Authority Rigid decision procedures, or contextual judgment backed by deterministic guardrails? 3, 5, 7

Composable multi-mechanism extensibility

Capability, Adaptability One unified extension API, or layered mechanisms at different context costs? 6

Reversibility-weighted risk assessment Capability, Safety Same oversight for all actions, or lighter for reversible and read-only ones? 4, 5, 8

Transparent file-based configuration and memory Adaptability, Authority Opaque database, embedding-based retrieval, or user-visible version-controllable files? 7

Isolated subagent boundaries Reliability, Safety, Capability Subagents share the parent’s context and permissions, or operate in isolation? 8

Graceful recovery and resilience Reliability, Capability Fail hard on errors, or silently recover and reserve human attention for unrecoverable situations? 4, 5

## 2.2 设计原则

## 这些价值观通过十三个设计原则进行操作,每个原则都回答了生产编码代理必须解决的重复出现的问题。表 1 总结了原则;随后的部分(第 3 节至第 9 节)通过具体的实现选择来跟踪每个部分。

这些原则可以根据三个主要的替代设计系列来解读。首先,基于规则的编排:LangGraph(LangChain,Inc. ,2024)等框架将决策逻辑编码为具有类型化边缘的显式状态图,选择脚手架而不是最小化的框架。其次, 容器隔离执行:SWE-Agent 和 OpenHands(Yang 等人,2024;Wang 等人,2024b)依赖于 Docker 隔离而不 是分层策略执行。第三,版本控制作为安全:像 Aider (Gauthier, 2024) 这样的工具使用 Git 回滚作为主要安全 机制,而不是拒绝优先评估。 Claude Code 的原则集的独特之处在于将最小的决策框架与分层策略执行、基 于价值的判断与拒绝优先默认值以及渐进式上下文管理与可组合的可扩展性相结合。

## 2.3 从价值观到架构

## 每个值都通过其原则追溯到特定的架构决策:

## 4

[Source page 5]

**图1 Claude Code的高层系统结构。该系统分为七个功能组件:用户、接口、代理循环、权限系统、工具、状态和持久性 以及执行环境。所有入口表面汇聚在同一个代理环路上。**

![图 1](articles/a48/images/a48-001.png)

• 人类决策权威促进拒绝优先评估、分级信任谱、仅附加状态(可审计历史)、外部化可编程策略和价 值高于规则(第 5 至 7 和 9 节)。 • 安全、保障和隐私激发了深度防御、拒绝优先默认值、可逆性加权评估、外部化策略和孤立的子代理 边界(第 5 节和第 8 节)。 • 可靠执行激发上下文作为稀缺资源、仅附加持久状态、优雅恢复、隔离子代理边界和深度防御(第 4 节和第 7 节到第 9 节)。 • 能力放大激发了最小的脚手架、可组合的可扩展性、可逆性加权风险、上下文管理和优雅的恢复(第 4 节到第 6 节)。 • 上下文适应性激发了透明的基于文件的内存、可组合的可扩展性、分级信任谱和外部化的可编程策略 (第 5 节到第 7 节)。

这些映射还揭示了该架构不做什么:它不会在模型的推理上强加显式的规划图,不提供单一的统一扩展机制 ,并且不会跨恢复恢复所有会话范围的信任相关状态。这些缺席与上述原则是一致的。

## 2.4 评估视角:长期能力保存

上述五个值描述了架构的设计目的。本文还应用了第六个关注点,即架构是否保留了人类的长期能力,作为 评估的视角。这种担忧是真实的:Anthropic 对 132 名工程师和研究人员的研究(Huang 等人,2025)记录了 一个“监督悖论”,即过度依赖人工智能可能会削弱监督所需的技能,而独立研究(Shen 和 Tamkin,2026 )发现,在人工智能辅助条件下的开发人员在理解测试中的得分降低了 17%。然而,这种担忧并未在架构或 Anthropic 规定的设计价值观中作为设计驱动因素得到突出体现。因此,我们不将其视为同等价值,而是将其 视为一个跨领域的关注点:一个适用于第 11 节中所有五个价值的问题,询问短期放大是否会以长期人类理 解、代码库一致性和开发人员管道为代价。

## 3 架构概述

构建生产编码代理需要回答几个反复出现的设计问题:推理应该在哪里进行、需要多少个执行引擎、采用什 么安全态势以及将什么资源视为绑定约束。 Claude Code 的架构可以被解读为这些问题的一组答案。在实现 层面,该系统具有通过主数据流连接的七个组件:用户通过几个接口之一提交提示,该提示将馈送到共享代 理循环中。代理循环组装上下文,调用 Claude 模型,接收可能包括工具使用请求的响应,通过权限系统路 由这些请求,并将批准的操作分派给与执行环境交互的具体工具。在整个过程中,状态和持久性机制都会记 录对话

5

[Source page 6]

transcript, manage session identity, and support resume, fork, and rewind operations.

## 3.1 设计问题和运行示例

该描述围绕四个设计问题进行组织,这些问题在生产编码代理中重复出现,每个问题都基于表 1 中确定的一 个或多个设计原则。这里介绍每个问题以及 Claude Code 的答案,对可行的替代方案进行注释,然后通过第 4 节到第 9 节逐步演示。

推理住在哪里?在克劳德代码中,模型推理要做什么;线束负责执行操作。该模型发出 tool_use 块作为其响 应的一部分,而该工具会解析它们、检查权限、将它们分派给工具实现并收集结果 (query.ts)。该模型从不直 接访问文件系统、运行 shell 命令或发出网络请求。这种分离会带来安全后果:由于推理和执行占用不同的代 码路径,因此受损或敌对操纵的模型无法覆盖工具中实现的沙箱、权限检查或拒绝优先规则。该模型与外界 的唯一接口是结构化的 tool_use 协议,该工具在执行之前会对其进行验证。社区对提取的源代码进行分析估 计,Claude Code 的代码库中只有约 1.6% 构成了 AI 决策逻辑,其余 98.4% 是运营基础设施,这一比例足以 说明核心代理推理层的薄弱程度。替代设计更多地投资于脚手架端推理:Devin 维护明确的规划和任务跟踪 结构,而 LangGraph(LangChain,Inc.,2024)通过开发人员定义的状态图路由控制流。

有多少个执行引擎? Claude Code 使用单个 queryLoop() 函数,无论用户是通过交互式终端、无头 CLI 调用、 Agent SDK 还是 IDE 集成 (query.ts) 进行交互,该函数都会执行。只有渲染和用户交互层有所不同。其他系统 使用特定于模式的引擎:例如,IDE 集成可能遵循与 CLI 工具不同的代码路径,以牺牲统一性来换取特定于 表面的优化。

默认的安全姿势是什么? Claude Code 的默认安全态势是拒绝优先并进行人为升级:拒绝规则覆盖询问规则 覆盖允许规则,并且无法识别的操作将升级给用户而不是静默允许(permissions.ts)。多个独立的安全层( 权限规则、PreToolUse 挂钩、启用时的自动模式分类器以及可选的 shell 沙箱)并行应用,因此任何人都可以 阻止某个操作(第 5 节)。这将拒绝优先与人为升级和深度防御与表 1 中的分层机制原则相结合。替代方法 将信任边界转移到其他地方:SWE-Agent 和 OpenHands(Yang 等人,2024;Wang 等人,2024b)依赖基于 容器的隔离来包含任意执行,而 Aider(Gauthier,2024)使用基于 git 的回滚作为其主要安全网。

什么是绑定资源约束?在 Claude Code 中,上下文窗口(旧型号为 200K,Claude 4.6 系列为 1M)是绑定资 源约束。在每次模型调用 (query.ts) 之前执行五种不同的上下文缩减策略,并且存在几个其他子系统决策( 延迟加载指令、延迟工具模式、仅摘要子代理返回)来限制上下文消耗(第 7 节)。五层管道的存在是因为 没有单一的压缩策略可以解决所有类型的上下文压力。预算削减的目标是超出规模限制的单个工具产出。 Sn ip 处理时间深度。 Microcompact 对缓存开销做出反应。上下文崩溃管理着很长的历史。自动压缩执行语义 压缩作为最后的手段。每个层都以不同的成本效益权衡运行,并且较早、较便宜的层先于较昂贵的层运行。 替代架构将其他资源视为主要瓶颈,例如计算预算(限制模型调用或工具调用的数量)或工作内存(维护显 式暂存器而不是依赖于对话历史记录)。

运行示例。为了落实这些原则,我们在第 3 节到第 9 节中串联了一个任务:“修复 auth.test.ts 中失败的测试 。”在本节中,用户通过 Claude Code 的界面之一提交提示。后续部分通过查询循环、权限门、工具池、上 下文窗口、子代理委派和会话持久性来跟踪请求。

6

[Source page 7]

**图 2 运行时转向流程显示了单个代理转向的端到端执行:用户提示通过上下文组装进入,模型被调用,工具请求通过权 限门,工具结果反馈到循环中,压缩管理上下文压力。**

![图 2](articles/a48/images/a48-002.png)

## 3.2 高层系统结构

七组件模型(图 1)直接映射到源文件:

1. 用户:提交提示、批准权限、审查输出。 2. 接口:交互式 CLI、无头 CLI (claude -p)、Agent SDK 和 ID E/桌面/浏览器。所有表面都馈送相同的循环。 3. 代理循环:模型调用、工具调度和结果收集的迭代循环 ,在 query.ts 中实现为 queryLoop() 异步生成器。 4. 权限系统:拒绝优先规则评估 (permissions.ts)、自动模 式 ML 分类器和基于钩子的拦截 (types/hooks.ts)。 5. 工具:通过 assembleToolPool() (tools.ts) 组装多达 54 个内置工具(19 个无条件工具,35 个基于功能标志和用户类型的条件工具),并与 MCP 提供的工具合并 。插件通过 MCP 服务器和技能/命令注册表间接贡献。 6. 状态和持久性:主要是仅附加 JSONL 会话记录 (sessionStorage.ts)、全局提示历史记录 (history.ts) 和子代理侧链文件。 7. 执行环境:带有可选沙箱(shoul dUseSandbox.ts)的 Shell 执行、文件系统操作、Web 获取、MCP 服务器连接和远程执行。

数据流遵循从左到右的主干:用户通过接口提交请求,该请求进入代理循环。该循环向权限系统提出操作建 议;批准的操作到达工具,工具与执行环境交互并将 tool_result 消息返回到循环。状态和持久性位于循环旁 边,记录转录并加载先前的会话数据。

main.tsx 中的应用程序入口点 main() 初始化安全设置(包括 NoDefaultCurrentDirectoryInExePath 以防止 Wind ows PATH 劫持)、注册信号处理程序以正常关闭,并分派到适当的执行模式。

7

[Source page 8]

Interactive CLI UI/ Render

Surface Layer

IDE/Desktop /Browser

Headless CLI

Agent SDK

Core Layer

Agent Loop

Compaction Pipeline

Safety / Action Layer

Permission System + auto classifier

Hook Pipeline

Extensibility (plugins & skills)

Built-in Tools

MCP Tools

Subagent spawning

Shell sandbox

Backend Layer

Execution Backends

External Resources

State Layer Context Assembly Runtime State Session Persistence CLAUDE.md + memory Sidechain Transcriptions

submit/ interupt

output/ progress

pre-model shapers compacted context

tool request

lifecycle events modify decision

Y/N

Y/N

Y/N

approval dialog

shell commands

local/ cloud/ remote

tool surface

summary only return

sandboxed execution

system prompt mutate state transcript Resume/fork subagent transcript

headless request

programmatic query

图 3 显示五个子系统层的扩展分层架构:表面(交互式 CLI、Headless CLI、Agent SDK、IDE/桌面/浏览器、UI/渲染器) 、核心(代理循环、压缩管道)、安全/操作(权限系统,包括自动模式分类器、钩子管道、可扩展性、内置工具、MCP 工具、shell 沙箱、子代理生成)、状态(上下文组装、运行时状态、会话持久性、CLAUDE.md) + 内存、侧链转录本 )和后端(执行后端、外部资源)。

## 3.3 分层子系统分解

五层分解(图 3)将七组件模型扩展为更细粒度的视图,将每一层映射到特定的源目录。

表面层(入口点和渲染)。 src/entrypoints/ 目录包含启动路径,包括带有 coreTypes.ts、controlSchemas.ts 和 c oreSchemas.ts 的 SDK 条目。 src/screens/ 目录组成全屏布局,src/components/ 通过 ink 框架提供终端 UI 构建 块。交互式 CLI 启动带有实时流、权限对话框和进度指示器的终端 UI。无头 CLI (claude -p) 创建一个 QueryE ngine 实例以进行单次处理。 Agent SDK 通过异步生成器发出类型化事件。

核心层(代理循环、压缩管道)。 queryLoop() 异步生成器 (query.ts) 实现迭代代理循环,使用来自状态层的 组装上下文并将工具请求分派到安全/操作层。在每次模型调用之前,由五个连续整形器 (query.ts:365–453) 组 成的压缩管道会管理上下文压力:预算缩减、剪断、微压缩、上下文折叠和自动压缩(第 4.3 节和第 7.3 节) 。

安全/操作层(权限系统、挂钩、可扩展性、工具、沙箱、子代理)。权限系统 (permissions.ts) 实现拒绝优先 规则评估,具有多达 7 种权限模式(如果还计算内部专用气泡和功能门控自动)(types/permissions.ts) 和集成 自动模式 ML 分类器 (yoloClassifier.ts),该分类器提供两阶段快速过滤和工具安全性的思想链评估(第 5 节) 。跨越 27 种事件类型(coreTypes.ts;types/hooks.ts 中的输出模式)的钩子管道可以阻止、重写或注释工具 请求;其中,5 个与安全相关,其余 22 个用于生命周期和编排目的(第 6 节)。可扩展性子系统允许插件和 技能将工具和挂钩注册到运行时中。通过 assembleToolPool() (tools.ts) 进行的工具池组装合并了内置工具和 M CP 提供的工具。批准的 shell 命令通过 shell 沙箱 (shouldUseSandbox.ts),该沙箱独立于权限系统限制文件系 统和网络访问。通过 AgentTool(AgentTool.tsx、runAgent.ts)生成的子代理与所有其他工具一样通过相同的 buildTool() 工厂进行调度,使用隔离的上下文窗口重新进入 queryLoop() 并仅将摘要返回给父代理(第 8 节) 。

8

[Source page 9]

状态层(上下文组装、运行时状态、持久性、内存、侧链)。上下文组件是一个记忆状态加载器,而不是路 由集线器: getSystemContext() (context.ts) 计算会话级系统上下文,包括 git status,而 getUserContext() (contex t.ts) 加载 CLAUDE.md 层次结构和当前日期。两者都被缓存以供重用:系统上下文附加到系统提示符中,而 用户上下文则作为用户上下文消息添加。 src/state/ 目录管理运行时应用程序状态。会话记录主要以仅附加 JS ONL 文件形式存储在项目特定路径 (sessionStorage.ts) 中。 CLAUDE.md + 内存子系统提供了从托管设置到特 定于目录的文件的四级指令层次结构 (claudemd.ts),以及 Claude 在对话期间写入的自动内存条目(第 7.2 节 )。侧链转录本 (sessionStorage.ts:247) 将每个子代理的对话存储在单独的文件中,防止子代理内容膨胀父上 下文(第 8.3 节)。全局提示历史记录保存在history.jsonl (history.ts) 中。恢复和分叉操作从记录中重建会话状 态 (conversationRecovery.ts)。

后端层(执行后端、外部资源)。使用可选沙箱(BashTool.tsx、PowerShellTool.tsx)执行 Shell 命令、远程 执行支持 (src/remote/)、跨多种传输变体(包括 stdio、SSE、HTTP、WebSocket、SDK 和 IDE 特定适配器 (se rvices/mcp/client.ts))的 MCP 服务器连接,以及 src/tools/ 中的 42 个工具子目录实现具体工具逻辑。

## 3.4 QueryEngine:澄清

QueryEngine.ts 的类文档指出:“QueryEngine 拥有对话的查询生命周期和会话状态。它将核心逻辑从 Ask() 提取到一个独立的类中,该类可以由 headless/SDK 路径和(在未来阶段)REPL 使用。”该类是非交互式表 面的对话包装器,而不是引擎本身。它的构造函数接受带有初始消息的 QueryEngineConfig、中止控制器、文 件状态缓存和其他每个会话状态。它的submitMessage()方法是一个异步生成器,可以编排单个回合。共享查 询路径位于 query() (query.ts) 中,它包装了一个内部 queryLoop(); QueryEngine 委托给 query()。

这种区别在架构上很重要:交互式 CLI 还调用 query(),完全绕过 QueryEngine。共享代码路径是循环函数, 而不是引擎类。

## 3.5 权限和安全层

默认安全原则是通过七个独立层实现的。请求必须通过所有适用的层,任何单个层都可以阻止它:

1. 工具预过滤(tools.ts):在任何调用之前,被拒绝的工具都会从模型的视图中删除,从而防止模型尝试 调用它们。 2. 拒绝优先规则评估 (permissions.ts):即使允许规则更具体,拒绝规则始终优先于允许规则。 3. 权限模式约束(types/permissions.ts):主动模式确定对未匹配显式规则的请求的基线处理。 4. 自动模 式分类器:基于机器学习的分类器评估工具安全性,可能会拒绝规则系统允许的请求。 5. Shell 沙箱 (shou ldUseSandbox.ts):批准的 shell 命令仍可以在限制文件系统和网络访问的沙箱内执行。 6. 恢复时不恢复权 限 (conversationRecovery.ts):恢复或分叉时不会恢复会话范围的权限。 7.基于Hook的拦截(types/hooks.ts ):PreToolUse钩子可以修改权限决策; PermissionRequest 挂钩可以与用户对话框一起异步解决决策(或 在协调器模式下在其之前)。

这些层在第 5 节中详细描述。

9

[Source page 10]

## 3.6 上下文作为瓶颈:超越压缩

除了五层压缩管道(第 7 节中详细介绍)之外,其他几个子系统决策也反映了上下文瓶颈约束:

• CLAUDE.md 延迟加载:基本 CLAUDE.md 层次结构在会话启动时加载,但仅当代理读取这些目录中 的文件时才会加载其他嵌套目录指令文件和条件规则,从而防止未使用的指令消耗上下文。

• 延迟工具架构:启用 ToolSearch 后,某些工具在初始上下文中仅包含其名称;完整模式按需加载。

• 仅返回子代理摘要:子代理仅向父代理返回摘要文本,而不返回完整的对话历史记录(第 8 节)。

• 每个工具结果的预算:单个工具结果的大小上限是可配置的,以防止单个详细输出消耗不成比例的上 下文。

## 4 轮次执行:代理查询循环

当用户提交“修复 auth.test.ts 中的失败测试”时,输入进入反应循环,这是编码代理的几种可能的编排模式 之一。本节研究 Claude Code 对简单 while 循环架构的选择,并端到端地跟踪该循环的一圈,说明表 1 中的 三个设计原则:具有最大操作利用的最小脚手架、具有渐进式管理的稀缺资源上下文以及优雅的恢复和弹性 。

## 4.1 查询管道

每个回合都遵循固定的顺序(图 2,query.ts):

1. 设置分辨率。 queryLoop() 函数解构不可变参数,包括系统提示、用户上下文、权限回调和模型配置。 2. 可变状态初始化。单个 State 对象存储迭代中的所有可变状态,包括消息、工具上下文、压缩跟踪和恢 复计数器。循环的七个继续点(“继续站点”)每个都在一个整体对象分配中覆盖该对象,而不是单独改 变字段。 3. 上下文组装。函数 getMessagesAfterCompactBoundary() 从最后一个压缩边界向前检索消息,确 保压缩内容由其摘要而不是原始消息表示。 4. 预建模环境塑造者。五个整形器按顺序执行(第 4.3 节)。 5.模型调用。 deps.callModel() 上的 for wait 循环流式传输模型的响应,传递组装的消息(前置用户上下文 )、完整的系统提示、思维配置、可用的工具集、中止信号、当前模型规范以及其他选项,包括快速模式 设置、工作量值和回退模型。 6、工具使用调度。如果响应包含 tool_use 块,它们将流向工具编排层(第 4.2 节)。 7. 许可门。每个工具请求都会经过权限系统(第 5 节)。 8. 工具执行和结果收集。工具结果将 作为 tool_result 消息添加到对话中,然后循环继续。 9. 停止条件。如果响应不包含 tool_use 块(仅限文本 ),则回合完成。

queryLoop() 函数被定义为 AsyncGenerator,在运行过程中产生 StreamEvent、RequestStartEvent、Message、T ombstoneMessage 和 ToolUseSummaryMessage 事件。这种基于生成器的设计可以将流式输出输出到 UI 层, 同时在循环内保持单个同步控制流。

Claude Code 的反应式循环遵循 ReAct 模式(Yao 等人,2022):模型生成推理和工具调用,工具执行操作 ,并将结果提供给下一次迭代。替代编排模式包括显式的基于图的路由(LangChain, Inc., 2024),其中控制 流被定义为具有类型化边缘的状态机,以及探索多个动作轨迹的树搜索方法(Zhou et al., 2023)

10

[Source page 11]

在提交之前。 Anthropic 自己的文档(Schluntz 和Zhang,2024)确定了五种可组合的工作流模式(提示链、 路由、并行化、编排器工作人员和评估器优化器),其中 Claude Code 主要使用编排工作人员模式进行子代 理委托(第 8 节),同时保持核心循环反应性。反应式设计以搜索完整性为代价换取简单性和延迟:每一轮 都致力于一个动作序列而无需回溯。

## 4.2 工具调度和流式执行

当模型响应包含 tool_use 块时,系统在两个执行路径之间进行选择。主要路径使用 StreamingToolExecutor, 它在工具从模型响应流入时开始执行工具,从而减少多工具响应的延迟。后备路径使用 toolOrchestration.ts 中 的 runTools(),它迭代由 partitionToolCalls() 生成的分区。这两种路径都将工具分类为并发安全或独占。只读 操作可以并行执行,而状态修改操作(例如 shell 命令)是串行执行的。

StreamingToolExecutor (StreamingToolExecutor.ts) 通过两种协调机制管理并发执行:

• 兄弟中止控制器。当任何 Bash 工具出错时触发,立即终止其他正在进行的子进程而不是让它们运行完 成。 • 进度可用信号。当新输出准备就绪时唤醒 getRemainingResults() 使用者。

结果按照工具接收的顺序进行缓冲和发出,因此即使工具并行运行,输出顺序也保持不变。这很重要,因为 模型期望工具结果与其工具使用请求的顺序相同。这种并发读取、串行写入执行模型占据了完全串行调度和 更激进的推测方法(例如 PASTE)(Sui 等人,2026)之间的中间立场,后者在模型仍在生成时推测性地预 执行预测的未来工具调用,通过推测隐藏工具延迟。

工具结果收集阶段迭代来自流式执行器或同步 runTools() 生成器的更新。每个更新可能携带工具结果、附件 或进度事件。特殊检查会检测 hook_stopped_continuation 附件:如果 PostToolUse 挂钩发出信号表明转弯不应 继续,则设置 shouldPreventContinuation 标志。通过 normalizeMessagesForAPI() 对 Anthropic API 的结果进行 标准化,过滤以仅保留用户类型的消息。

## 4.3 预模型上下文塑造器

在每次模型调用之前,五个上下文整形器在 query.ts 中按顺序执行,每个都对 messagesForQuery 数组进行操 作。五个整形器按顺序运行,前面的步骤应用较轻的缩减,然后后面的步骤应用更广泛的压缩。

预算减少。 (应用工具结果预算())。对工具结果强制执行每条消息的大小限制,用内容引用替换过大的 输出。豁免工具(maxResultSizeChars 不是有限的工具)保留其完整输出。代理和会话查询源的内容替换会 保留下来,以便在恢复时进行重建。预算缩减在 microcompact 之前运行,因为 microcompact 纯粹通过 tool_u se_id 运行并且从不检查内容;两人的组合干净利落。

剪断。 (snipCompactIfNeeded(),由 HISTORY_SNIP 门控)。一个轻量级的修剪,删除旧的历史片段,返 回{messages,tokensFreed,boundaryMessage}。 snipTokensFreed 值被检测为自动压缩,因为主令牌计数器从 最近的辅助消息上的使用字段派生上下文大小,并且该消息在剪断后仍然存在,其预剪断 input_tokens 仍然 附加;因此,除非明确通过,否则 snip 的节省对柜台来说是不可见的。

微型。细粒度压缩始终运行基于时间的路径和可选的缓存感知路径(由 CACHED_MICROCOMPACT 控制) 。启用缓存路径后,边界消息将推迟到 API 响应之后,以便它们可以使用实际的 cache_deleted_input_tokens 而不是估计值。返回{messages,compactionInfo},其中compactionInfo可能包括pendingCacheEdits。

11

[Source page 12]

语境崩溃。由 CONTEXT_COLLAPSE 控制。对话历史记录的阅读时间投影。源注释解释道:“没有产生任 何结果;折叠视图是对 REPL 完整历史记录的读取时间投影。摘要消息存在于折叠存储中,而不是 REPL 数 组中。这就是折叠在各个回合中持续存在的原因。”与其他塑造器不同,上下文崩溃不会改变 REPL 存储的 历史记录;它通过 applyCollapsesIfNeeded() 将 messagesForQuery 数组替换为投影视图,因此模型可以看到折 叠版本,同时完整的历史记录仍可用于重建。

自动紧凑。第五个整形器,通过compact.ts中的compactConversation()触发完整的模型生成的摘要。该函数执 行 PreCompact 挂钩,使用 getCompactPrompt() 创建摘要请求,并调用模型来生成压缩摘要。结果将输入到 b uildPostCompactMessages() (compact.ts) 中。仅当所有四个之前的整形器运行后上下文仍然超过压力阈值时, 自动压缩才会触发。

## 4.4 恢复机制

查询循环针对边缘情况实现了多种恢复机制:

• 最大输出令牌升级:当响应达到输出令牌上限时,系统可以使用升级的限制重试,具体取决于 GrowthB ook 标志并且不存在现有覆盖或环境变量上限。每回合最多允许 3 次恢复尝试 (MAX_OUTPUT_- TOKE NS_RECOVERY_LIMIT = 3)。

• 反应式压缩(由 REACTIVE_COMPACT 控制):当上下文接近容量时,反应式压缩会总结足够的空间 以释放空间。 hasAttemptedReactiveCompact 标志确保每回合最多触发一次。

• 提示太长处理:如果 API 返回提示太长错误,则循环首先尝试上下文崩溃溢出恢复和反应式压缩。只 有在这些失败之后,它才会因原因而终止:“prompt_too_long”。

• 流式回退:onStreamingFallback 回调处理流式 API 问题,允许循环使用不同的策略重试。

• 回退模型:fallbackModel 参数允许在主模型失败时切换到替代模型。

## 4.5 停止条件

多个条件可以终止循环:

1. 不使用工具:模型仅生成文本内容(主要停止条件)。 2. 最大匝数:达到可配置 的最大匝数限制。 3. 上下文溢出:API 返回prompt_too_long。 4. 钩子干预:PostToo lUse 钩子设置 hook_stopped_continuation。 5. 显式中止:abortController 信号触发。

转向管道决定如何编排和恢复工具请求。下一节将检查决定每个请求是否被允许执行的门。

## 5 工具授权和控制边界

生产编码代理采用不同的安全架构:分层策略实施、操作系统级沙箱或基于版本控制的回滚。 Claude Code 结合了前两者,实现了表 1 中的四个设计原则:拒绝优先与人为升级、分级信任谱、分层机制的深度防御以 及可逆性加权风险评估。

当 Claude 决定执行一个工具时(例如,通过 BashTool 运行 npm test 来重现身份验证测试失败),请求进入 如图 4 所示的权限管道。每次工具调用都会经过权限系统,默认行为是拒绝或询问,而不是静默允许。这种 默认行为是由记录的行为模式驱动的:Anthropic 的自动模式分析(Hughes,2026)

12

[Source page 13]

Principle Description

Progressive Trust The agent starts with minimal autonomy; users expand it by approving tool invocations that become permanent rules.

Deny-First, Ask-by-Default Deny rules always win, even under looser modes. If no rule matches, the gate asks the user instead of silently running or blocking.

Composable Policy Three mechanisms shape policy: declarative rules, global trust modes, and programmable hooks, each independently configurable.

**图 4 权限门概述和设计原则。**

![图 4](articles/a48/images/a48-004.png)

发现用户批准了大约 93% 的权限提示,这表明批准疲劳导致交互式确认作为唯一的安全机制在行为上不可 靠。由于用户习惯性地在不仔细审查的情况下进行批准,因此系统必须独立于人类的警惕性来维护安全。这 促使架构承诺将拒绝优先评估、全面拒绝预过滤和沙箱作为独立层,无论用户的注意力如何,都可以运行。

## 5.1 权限模式和规则评估

类型定义中存在七种权限模式(types/permissions.ts 中的 5 种外部模式;有条件地自动添加;类型联合中的 气泡):

1.计划:模型必须创建计划;仅在用户批准后才继续执行。 2.默认:标准交互使用。大多数操作需要用户 批准。 3.acceptEdits:工作目录和某些文件系统 shell 命令(mkdir、rmdir、touch、rm、mv、cp、sed)内 的编辑会自动批准;其他 shell 命令需要批准。 4. auto:基于 ML 的分类器评估未通过快速路径检查的请 求(由 TRANSCRIPT_CLASSIFIER 控制)。 5. dontAsk:没有提示,但拒绝规则仍然执行。 6.bypassPerm issions:跳过大多数权限提示,但安全关键检查和旁路免疫规则仍然适用。 7. bubble:仅限内部模式,用 于子代理权限升级到父终端。

五种外部可见模式(acceptEdits、bypassPermissions、default、dontAsk、plan)在 EXTERNAL_PERMISSION _MODES 数组中定义。仅当 TRANSCRIPT_CLASSIFIER 功能标志处于活动状态时,才会有条件地包含自动 模式。气泡模式存在于类型联合中,但不存在于任一模式数组中;它在内部用于子代理权限升级(第 8 节) 。

权限规则按拒绝优先的顺序进行评估 (permissions.ts)。 toolMatchesRule() 函数首先检查拒绝规则:拒绝规则 始终优先于允许规则,即使允许规则更具体也是如此。宽泛的拒绝(“拒绝所有 shell 命令”)不能被狭义 的允许(“允许 npm 测试”)覆盖。规则系统支持工具级匹配(按工具名称)和内容级匹配(匹配特定工具 输入模式,例如 Bash(prefix:npm))。

这七种模式涵盖了分级自治范围,从计划(用户在执行前批准所有计划)到默认和接受编辑到绕过权限(最 少提示)。这种梯度反映了反复出现的设计张力:随着自主权的增加,系统必须从交互式审批转向自动安全 检查。其他代理系统以不同的方式解决这种紧张关系。 SWE-Agent 和 OpenHands(Yang 等人,2024;Wang 等人,2024b)使用 Docker 容器隔离,对代理的整个执行环境进行沙箱处理,而不是评估单个工具调用。 Ai der (Gauthier, 2024) 依赖 Git 作为安全网,通过版本控制使所有更改都可逆。 Claude Code 的方法在可选的容 器沙箱之上分层了多种策略执行机制,以简单性换取对单个操作的细粒度控制。

13

[Source page 14]

## 5.2 授权管道

完整的授权管道经过几个阶段:

预过滤。在任何工具请求到达运行时评估之前,filterToolsByDenyRules() (tools.ts) 会在工具池组装时完全从 模型视图中删除全面拒绝的工具。文档指出:“使用与运行时权限检查相同的匹配器,因此像 mcp__server 这样的 MCP 服务器前缀规则会在模型看到它们之前从该服务器中删除所有工具。”这可以防止模型尝试调 用禁止的工具,因此模型不会浪费对它们的调用。

PreToolUse 挂钩。注册的钩子作为权限管道的一部分触发。 PreToolUse 钩子可以返回一个permissionDecision 来拒绝或询问,或者一个修改工具输入参数的updatedInput(types/hooks.ts)。挂钩允许不会绕过后续基于规 则的拒绝或安全检查。在交互路径中,用户对话框首先排队,钩子异步运行;协调器和类似的后台代理路径 在显示对话框之前等待自动检查。

规则评估。拒绝优先规则引擎评估该请求。 MCP 工具通过其完全限定的 mcp__server__tool 名称进行匹配, 并且服务器级规则与该服务器中的所有工具相匹配。

权限处理程序。 useCanUseTool.tsx 中的处理程序根据运行时上下文分支到四个路径之一:

1. Coordinator:用于多Agent协调模式。在回退到用户交互之前尝试自动解决(分类器、挂钩、规则)。 2 . Swarm Worker:使用自己的解析逻辑处理多代理群中的工作代理。 3. 推测分类器:当启用 BASH_CLAS SIFIER 并且工具是 BashTool 时,推测分类器会与预先启动的分类结果与超时进行竞争。如果分类器以高 置信度返回,则该工具会立即获得批准,无需用户交互。 4. 互动:后备路径。通过终端 UI 呈现标准用户 批准对话框。

在协调器和某些后台路径中,会在用户交互之前尝试自动解决。在标准交互路径中,对话框可以首先出现, 同时挂钩或分类器检查继续并行。当分类器或拒绝规则阻止某个操作时,系统会将拒绝视为路由信号而不是 硬停止:模型接收拒绝原因,修改其方法,并在下一个循环迭代中尝试更安全的替代方案。 PermissionDenie d 挂钩事件(第 6 节)使外部代码能够以编程方式观察和响应这些拒绝。这种以恢复为导向的设计意味着权 限执行会塑造代理的行为,而不是简单地停止它。

## 5.3 自动模式分类器和 Hook 生命周期

自动模式分类器(yoloClassifier.ts)在启用时参与权限决策。启用 TRANSCRIPT_CLASSIFIER 时,分类器会 加载三个提示资源:

• 基本系统提示符。 • 外部权限模板。 • 对于 Anthropic 内部用户,一个单独的内部模板。

分类器根据对话记录和权限模板评估建议的工具调用,生成允许、拒绝或手动批准请求。函数isUsingExternal Permissions() 检查USER_TYPE 和forceExternalPermissions 配置标志以选择适当的模板。

在源代码 (coreTypes.ts) 中定义的 27 个挂钩事件中,有 5 个直接参与权限流,每个事件都具有经过 Zod 验证 的特定输出模式 (types/hooks.ts):

• PreToolUse:可以返回permissionDecision(拒绝或询问,但允许不绕过后续检查)、permissionDecision Reason和updatedInput(修改参数)。 • PostToolUse:可以注入additionalContext,并且对于MCP工具,返回updatedMCPToolOutput以在进入上 下文之前修改结果。

14

[Source page 15]

• PostToolUseFailure:可以注入 extraContext 以获取特定于错误的指导。 • PermissionDenied:可以在自动模式拒绝后提供重试指导。 • PermissionRequest:可以返回允许或拒绝的决定。在协调器和类似路径中,这可以在用户对话之前解决 。在标准交互路径中,它也可以与对话框一起运行。

对于非 MCP 工具,tool_result 在 PostToolUse 挂钩触发之前发出。对于 MCP 工具,结果会延迟到运行后挂 钩之后,从而使 UpdatedMCPToolOutput 生效。

## 5.4 Shell 沙箱

Shell 沙箱为 Bash 和 PowerShell 命令提供了额外的保护层 (shouldUseSandbox.ts)。 shouldUseSandbox() 函数检查沙箱 是否全局启用、调用是否已选择退出以及命令是否与任何排除模式匹配。

当处于活动状态时,沙箱提供独立于应用程序级权限模型的文件系统和网络隔离。命令可以经过权限批准但 仍处于沙箱中,也可以被拒绝权限但永远不会到达沙箱检查。这两个系统在不同的轴上运行:授权与隔离。

分层安全架构基于独立假设:如果一层失败,其他层就会发现违规行为。然而,多个层具有共同的性能限制 。安全研究人员(Adversa.ai,2026)记录了具有超过 50 个子命令的命令会回退到单个通用批准提示,而不 是运行每个子命令的拒绝规则检查,因为每个子命令的解析会导致 UI 冻结。这个例子表明,当纵深防御的 各层共享故障模式时,纵深防御可能会降级,这是第 11.3 节中进一步分析的安全性和性能之间的结构张力。

权限管道控制工具请求是否执行。下一节将首先研究决定哪些工具存在的因素:组装模型操作界面的可扩展 性架构。

## 6 可扩展性:MCP、插件、技能和挂钩

编码代理的一个反复出现的设计问题是如何构建扩展表面:单个统一机制、少量专门机制或具有不同上下文 成本的分层堆栈。这里的分析说明了表 1 中的两个设计原则:可组合的多机制可扩展性和外部化的可编程策 略。回到正在运行的示例,一旦 Claude 尝试修复 auth.test.ts 并且早期的 npm 测试请求已由权限系统调解(第 5 节),下一个问题是哪些支持扩展的操作面可用于修复。当 Claude Code 中的回合开始时,模型不仅会看到 BashTool 和 FileReadTool 等内置工具,还会看到来自 MCP 服务器的数据库查询工具、来自 .claude/skills/ 的 自定义 lint 技能以及由已安装插件提供的工具。这些通过在循环的不同点扩展代理的四种机制实现:MCP 服 务器提供外部工具集成、插件打包和分发组件包、技能注入特定于域的指令以及拦截工具执行生命周期的钩 子。 Anthropic 的文档(Anthropic,2026d)提出了更广泛的观点,包括 CLAUDE.md(第 7 节)和子代理( 第 8 节)以及此处分析的四种机制。我们将 CLAUDE.md 和子代理放在各自的部分中,因为它们在不同的子 系统中运行(分别是上下文构建和委托),但上下文成本排序在架构上具有重要意义:它揭示了每个扩展点 如何权衡有界上下文窗口的表现力。

## 6.1 四种扩展机制

这些机制在不同的源目录中实现(图 5)并服务于不同的集成模式:

MCP 服务器。模型上下文协议是主要的外部工具集成路径。 MCP 服务器从多个范围进行配置:项目、用户 、本地和企业,并在运行时合并其他插件和 claude.ai 服务器 (services/mcp/config.ts)。 MCP 客户端 (services/ mcp/client.ts) 支持多种传输类型:stdio、SSE、HTTP、WebSocket、SDK,以及特定于 IDE 的变体(sse-ide 、ws-ide)和

15

[Source page 16]

CLAUDE.md files Loaded into context; files above the working directory load at startup, and subdi-rectory files load on demand Skill descriptions Advertises skills so the model calls SkillTool MCP resources & prompts Non-tool content an MCP server pushes Output style Replaces the response-formatting system block UserPromptSubmit hook Inject context, or block, on every user turn SessionStart hook One-shot context injection at session start

Built-in tools Read / Edit / Bash / . . . shipped with the CLI MCP tools Tools from any MCP server, in the same flat pool SkillTool Meta-tool that launches a skill by name AgentTool Meta-tool that spawns a sub-agent recursively

Permission rules Declarative allow / deny / ask per call PreToolUse hook Approve / block / rewrite a tool call PostToolUse hook Mutate output or inject context af-ter a call Stop hook Force the loop to keep going at model stop SubagentStop hook Same, for sub-agents spawned via AgentTool Notification hook External side effects on user notifi-cations

**图 5 Claude Code 的扩展机制插入代理循环。左侧的伪代码是图 1 中代理循环块的放大图。每个代理循环都有三个注入点 :a assemble() 控制模型看到的内容,b model() 控制模型可以到达的内容,cexecute() 控制操作是否实际运行以及如何运 行。**

![图 5](articles/a48/images/a48-005.png)

## 内部克劳代代理。每个连接的服务器都将工具定义作为 MCPTool 对象提供。专用内置工具 ListMcpResources Tool 和 ReadMcpResourceTool 提供对 MCP 资源的访问。

插件。插件有双重作用:它们既是一种打包格式,又是一种分发机制。 PluginManifestSchema (utils/plugins/sc hemas.ts) 接受十种组件类型:命令、代理、技能、挂钩、MCP 服务器、LSP 服务器、输出样式、通道、设置 和用户配置。插件加载器 (utils/plugins/pluginLoader.ts) 验证清单并将每个组件路由到其各自的注册表:命令 和技能通过 SkillTool 元工具显示,代理出现在 AgentTool 使用的定义中,挂钩合并到挂钩注册表中,MCP 和 LSP 服务器折叠到其标准配置中,输出样式修改响应格式。因此,单个插件包可以同时跨多个组件类型扩展 Claude Code,使插件成为第三方扩展的主要分发工具。

技能。每个技能都由带有 YAML frontmatter 的 SKILL.md 文件定义。 parseSkillFrontmatterFields() 函数 (loadS killsDir.ts) 解析 15+ 字段,包括显示名称、描述、允许的工具(授予技能访问其他工具的权限)、参数提示 、模型覆盖、执行上下文(用于隔离执行的“fork”)、关联的代理定义、工作量级别和 shell 配置。技能可 以定义自己的钩子,这些钩子在调用时动态注册。捆绑技能在启动时注册在内存中。调用时,SkillTool 元工 具会将技能的指令注入上下文中。

## 16

[Source page 17]

钩子。源代码定义了 27 个挂钩事件,涵盖工具授权(PreToolUse、PostToolUse、PostToolUseFailure、Permis sionRequest、PermissionDenied)、会话生命周期(SessionStart、SessionEnd、Setup、Stop、StopFailure)、 用户交互(UserPromptSubmit、Elicitation、EliitationResult)、子代理协调(SubagentStart、SubagentStop、Te ammateIdle、TaskCreated、TaskCompleted)、上下文管理(PreCompact、PostCompact、InstructionsLoaded、 ConfigChange)、工作区事件(CwdChanged、FileChanged、WorktreeCreate、WorktreeRemove)和通知(cor eTypes.ts、coreSchemas.ts)。其中,15 个具有特定于事件的输出模式,具有丰富的字段支持权限决策、上下 文注入、输入修改、MCP 结果转换和重试控制(types/hooks.ts)。通过设置和插件配置的持久挂钩命令使用 四种命令类型:shell 命令(类型:command)、LLM 提示挂钩(类型:prompt)、HTTP 挂钩(类型:http )和代理验证器挂钩(类型:agent)(schemas/hooks.ts)。运行时还支持 SDK 和内部检测 (types/hooks.ts) 使用 的非持久回调挂钩(类型:callback)。钩子源包括settings.json、插件和启动时的托管策略;技能挂钩在调用 时动态注册(utils/hooks.ts)。 5.3 节详细介绍了五个工具授权事件。

## 6.2 工具池组装

tools.ts 中的 assembleToolPool() 函数被记录为“将内置工具与 MCP 工具相结合的单一事实来源”。组装遵循 五步流程:

1. 基础工具枚举。 getAllBaseTools() (tools.ts) 返回最多包含 54 个工具的数组:始终包含 19 个工具(例如 BashTool、FileReadTool、AgentTool、SkillTool),根据功能标志、环境变量和用户类型有条件包含另外 35 个工具。 Anthropic-内部用户可以获得额外的内部工具。 Worktree 模式启用 EnterWorktreeTool 和 Exit WorktreeTool。代理群启用团队工具。当 Bun 二进制文件中提供嵌入式搜索工具时,将省略专用的 GlobT ool 和 GrepTool。 2.模式过滤。 getTools() (tools.ts) 应用特定于模式的过滤。在 CLAUDE_CODE_SIMPLE 模式下,仅 Bash、Read 和 Edit 可用(或 REPL 分支中的 REPLTool;加上协调器工具(如果适用))。 每个工具的 isEnabled() 方法都会被调用以进行运行时可用性检查。 3.拒绝规则预过滤。 filterToolsByDeny Rules() (tools.ts) 在任何调用之前从模型视图中删除全面拒绝的工具。 4.MCP工具集成。 appState.mcp.tools 中的 MCP 工具按拒绝规则过滤并与内置工具合并。 5. 重复数据删除。工具按名称进行重复数据删除,内 置工具优先于 MCP 工具。

REPL.tsx(通过 useMergedTools 挂钩)和 AgentTool.tsx(构建工作工具集时)都会调用此函数,以确保所有 执行路径中的汇编一致。在请求时,延迟工具可能会从模型上下文中隐藏,直到通过 ToolSearch (tools.ts) 显 式查询。

基于代理的扩展(通过 .claude/agents/*.md 和插件提供的代理进行自定义代理定义)将在第 8 节中介绍,因 为代理与上述四种机制有根本的不同:它们创建新的、独立的上下文窗口,而不是扩展当前窗口。

## 6.3 为什么有四种机制?

鉴于每种额外的扩展机制都会增加开发人员必须学习的表面积,一个自然的问题是为什么 Claude Code 使用 四种不同的机制而不是合并为一两种机制。答案在于观察到不同类型的可扩展性对上下文窗口施加了不同的 成本,并且单一机制无法跨越从零上下文生命周期挂钩到模式密集型工具服务器的整个范围,而不迫使扩展 作者进行不必要的权衡。

正如表 2 所总结的,每种机制都以部署复杂性换取不同类型的可扩展性。 MCP 服务器提供运行时工具集成 (模型获得新的可调用工具),但代价是工具模式消耗的服务器管理开销和上下文预算。技能以最小的上下 文成本塑造代理的思维方式(而不仅仅是其拥有的工具),因为提示中只有正面描述(而不是完整的内容) 。钩子提供横切生命周期控制(阻止、重写或注释工具调用),默认情况下没有上下文足迹,尽管钩子可以 选择注入额外的上下文。插件捆绑任何

17

[Source page 18]

**表 2 每种扩展机制独特提供的内容。上下文成本是指机制在活动时消耗多少有界上下文窗口。**

Mechanism Unique Capability Context Cost Insertion Point

MCP servers External service integration (multi-transport) High (tool schemas) model():tool pool Plugins Multi-component packaging + distribution Medium (varies) All three points Skills Domain-specific instructions + meta-tool invocation Low (descriptions only) assemble():context injection Hooks Lifecycle interception + event-driven automation Zero by default execute():pre/post tool

将其他三个组合成可分发包,充当打包和分发层而不是独特的运行时原语。分级上下文成本排序(挂钩为零 ,技能低,插件中等,MCP 高)意味着廉价的扩展可以在不耗尽上下文窗口的情况下广泛扩展,而昂贵的扩 展则保留给真正需要新工具表面的情况。

一些代理框架提供单一扩展机制,通常是纯工具 API,其中所有自定义都作为附加可调用工具到达。其他人 则使用两层,将工具与配置或指令注入分开。 Claude Code 的四种机制方法可以适应更广泛的扩展模式,从 零上下文事件处理程序到完整的外部服务集成,但它增加了开发人员在决定对给定集成任务使用哪种机制时 面临的学习曲线。

## 7 语境构建与记忆

代理如何管理其上下文窗口并保留用户指令是一个中心设计选择,不同的系统在基于文件的透明性、数据库 支持的检索和不透明的学习表示之间进行选择。这里的设计选择实现了表 1 中的两个原则:上下文作为稀缺 资源,具有渐进式管理和透明的基于文件的配置和内存。

此时,在运行示例中,任务已累积状态:原始请求、npm 测试权限结果、第 6 节中组装的工具池以及迄今为 止收集的任何文件读取或命令输出。本节询问如何在下一次模型调用之前将增长状态打包到 Claude Code 的 有界上下文窗口中。

在调用模型之前,代理循环从工具池(第 6 节)、CLAUDE.md 文件、自动内存和对话历史记录中组装上下 文窗口。以下小节介绍了组装顺序、CLAUDE.md 层次结构和多步骤压缩管道。

## 7.1 上下文窗口组装

上下文窗口(图 6)由以下来源组装而成,一些是在初始组装时进行的,另一些是在回合后期注入的:

1. 系统提示符,包含输出样式修改和任何 --append-system-prompt 标志内容。 2. 通过 getSystemContext() (c ontext.ts) 获取环境信息:git 状态(在远程模式下或禁用 git 指令时跳过)和用于内部构建的可选缓存破坏 注入(由 BREAK_CACHE_COMMAND 控制)。每个会话记住一次。 3. 通过 getUserContext() (context.ts) 的 CLAUDE.md 层次结构:四级指令文件层次结构(第 7.2 节)。也记下来了。 4. 路径范围规则:当代理 读取匹配目录中的文件时延迟加载的条件和目录匹配规则。 5. 自动内存:异步预取上下文相关的内存条目 。 6. 工具元数据:技能描述、MCP 工具名称和延迟工具定义(通过 ToolSearch,按需)。 7. 对话历史: 结转,需压缩。 8. 工具结果:文件读取、命令输出、子代理摘要。 9. 紧凑摘要:替换旧的历史片段。

18

[Source page 19]

**图 6 上下文构造和内存层次结构。汇聚在上下文窗口上的源包括系统提示、输出样式、环境信息、CLAUDE.md 层次结 构(通过特定于目录进行管理)、自动内存、路径范围规则、MCP 工具名称、通过 ToolSearch 的延迟工具定义、对话历 史记录、文件读取、命令输出、工具结果、子代理摘要和紧凑摘要。**

![图 6](articles/a48/images/a48-006.png)

query.ts 中的系统提示组件通过 asSystemPrompt(appendSystemContext(systemPrompt, systemContext))() 将系统 上下文与基本提示结合起来。用户上下文(CLAUDE.md 和日期)通过 prependUserContext() 添加到消息数组 之前。这种分离意味着 CLAUDE.md 内容在 API 请求中占据与系统提示不同的结构位置,可能会影响模型注 意力模式。

在构建主窗口之后,稍后注入多个上下文源:相关内存预取 (query.ts)、MCP 指令增量(仅新的或更改的服 务器指令)、代理列表增量和后台代理任务通知。因此,上下文窗口在组装时不是静态的,而是可以在转动 过程中增长。

## 7.2 CLAUDE.md 层次结构和自动内存

记忆系统的设计原则是:存储的上下文应该可由用户检查和编辑。 CLAUDE.md 文件是纯文本 Markdown, 而不是结构化配置或不透明的数据库条目。这种透明度选择以表达性换取可审计性:用户可以读取、编辑、 版本控制和删除代理看到的任何指令(MindStudio Team,2026)。替代内存架构说明了这种权衡。检索增强 方法使用基于嵌入的查找来显示相关的先验上下文,以牺牲可检查性为代价获得灵活性:用户无法轻松查看 或编辑检索系统认为相关的内容。数据库支持的内存提供结构化查询,但需要额外的基础设施,并且对版本 控制不透明。 Claude Code 基于文件的方法使代理看到的每条指令都可以与代码库一起直接读取、编辑和提 交。该系统不使用嵌入或向量相似性索引进行内存检索;相反,它使用基于 LLM 的内存文件头扫描来按需 选择最多五个相关文件,以文件粒度而不是条目粒度来显示它们。基于嵌入的系统可以更有选择性地检索单 个条目,但代价是可检查性和维护索引所需的基础设施。

19

[Source page 20]

CLAUDE.md 文件遵循多级加载层次结构。源头(claudemd.ts)定义了四种内存类型:

1. 托管内存(例如 Linux 上的 /etc/claude-code/CLAUDE.md):适用于所有用户的操作系统级策略。 2. 用 户内存(~/.claude/CLAUDE.md):私有全局指令。 3. 项目内存(项目根目录中的 CLAUDE.md、.claude/ CLAUDE.md 和 .claude/rules/*.md):签入代码库的指令。 4. 本地内存(项目根目录中的 CLAUDE.local.m d):gitignored,用于私有项目特定指令。

文件发现从当前目录向上遍历到根目录,检查每个目录中的所有项目和本地内存文件。靠近当前目录的文件 具有更高的优先级(稍后加载)。

文件以“优先级相反的顺序”加载:较晚加载的文件会受到更多模型关注。对于根到 CWD 目录,来自 .clau de/rules/*.md 的无条件规则在启动时会立即加载。对于 CWD 以下的嵌套目录,当代理读取匹配目录中的文 件时,即使是无条件规则也会延迟加载。这意味着随着代码库新部分的探索,模型的指令集可以在对话过程 中不断发展。

CLAUDE.md 内容作为用户上下文(用户消息)传递,而不是作为系统提示内容(context.ts)传递。这种架 构选择具有重要意义:因为 CLAUDE.md 内容是作为会话上下文而不是系统级指令提供的,所以模型对这些 指令的合规性是概率性的,而不是保证的。以拒绝优先顺序评估的权限规则(第 5 节)提供了确定性执行层 。这在指导(CLAUDE.md,概率性)和执行(许可规则,确定性)之间故意分开。该函数调用 setCachedCla udeMdContent() 来缓存自动模式分类器加载的内容,以避免 CLAUDE.md 加载器和权限系统之间的导入循环 。

内存文件支持模块化指令集的 @include 指令(claudemd.ts 中的 processMemoryFile())。语法变体包括@path 、@./relative、@~/home 和@/absolute。该指令仅适用于叶文本节点(不适用于代码块内)。在实现中,首先 推送包含文件,然后追加包含文件,通过跟踪处理的路径来防止循环引用,并且不存在的文件将被静默忽略 。

## 7.3 压实管道

五层压缩管道(第 4.3 节)通过分级压缩(query.ts)实现“上下文作为瓶颈”原则。 Claude Code 不是采用 单一策略,而是按顺序应用五层,每层都具有越来越大的攻击性(三层由功能标志控制;预算削减始终处于 活动状态,而自动压缩是用户可配置的)。这种分级方法与更简单的替代方案形成对比:许多代理框架使用 单遍截断(删除最旧的消息)或单个汇总步骤。分级设计反映了惰性降级原则:首先应用破坏性最小的压缩 ,只有当更便宜的策略证明不够时才升级。这种方法的成本是复杂性。五个交互的压缩层(其中几个由功能 标志控制)会创建用户难以完全预测的行为。自动压缩会在记录中生成可见的摘要,而微压缩会发出边界标 记,但上下文折叠会在没有用户可见的输出的情况下进行操作。更简单的单遍方法会牺牲信息,但更容易推 理。

1. 预算削减(始终有效):每个工具结果的大小限制。 2. Snip (HISTORY_SNIP):轻量级旧 历史修剪。 3. Microcompact (CACHED_MICROCOMPACT):细粒度缓存感知压缩。 4. 上下 文折叠(CONTEXT_COLLAPSE):读取时对历史的虚拟投影。 5. Auto-compact(默认启 用,可以禁用):完整模型生成的摘要。

buildPostCompactMessages() 函数 (compact.ts) 返回以下压缩输出结构:[boundaryMarker, ...summaryMessages, . ..messagesToKeep, ...attachments, ...hookResults]。边界标记通过 annotateBoundaryWithPreservedSegment() 用保 留段元数据进行注释,记录 headUuid、anchorUuid 和 tailUuid 以启用读取时间链修补。这种主要是附加的设 计意味着压缩永远不会修改或删除以前编写的转录行;它仅附加新的边界和摘要事件。

20

[Source page 21]

Other Built-in Tools statusline, verification +

**图 7 子代理隔离和委派架构。代理工具分派到内置子代理(探索、计划、通用)或自定义子代理,每个子代理都在具有 重建权限上下文和独立工具集的隔离上下文中运行。 Agent 工具沿着三个轴进行调度:路由(队友)、隔离(远程、工 作树)和生命周期(异步、同步)。**

![图 7](articles/a48/images/a48-007.png)

压缩函数compactConversation() (compact.ts) 包括多种设计选择。预压缩钩子首先触发,允许钩子注入自定义 指令。 GrowthBook 功能标志控制压缩路径是否重用主对话的提示缓存(代码注释记录了 2026 年 1 月的实验 :“错误路径是 98% 的缓存未命中,成本为 ∼fleet cache_creation 的 0.76%”)。压缩后,附件构建器从实时 应用程序状态重新宣布运行时状态(计划、技能和异步代理),因为压缩会丢弃先前的附件消息,但不会丢 弃底层状态。

当系统将工作委托给子代理(每个子代理都在自己的有界上下文窗口中运行)时,上下文隔离变得更加重要 。

## 8 子代理委派和编排

多代理编排是编码代理的一个关键设计维度,其选择涵盖父子层次结构、基于对等的对话框架(Wu et al., 20 24)和图结构工作流引擎(LangChain, Inc., 2024)。 Claude Code 的委托架构实现了表 1 中的隔离子代理边 界原则,以及拒绝优先、人工升级(权限覆盖)和可逆性加权风险评估(子代理工具限制)等方面。

当 Claude 确定身份验证测试修复需要首先探索身份验证模块的结构时,它可以将此探索委托给子代理。委托 机制是代理工具 (AgentTool.tsx),任务保留为旧别名。该模型使用结构化输入调用代理,包括委托提示、可 选的子代理类型以及隔离模式、权限覆盖和工作目录的配置。

## 8.1 代理工具和委托标准

代理工具输入架构(图 7)使用功能门控字段,在禁用其支持功能时省略可选参数。隔离字段为内部用户提 供[‘worktree’、‘remote’],为外部用户提供[‘worktree’],在构建时确定。 cwd 字段由功能标志控制 。当禁用后台任务或启用 fork-subagent 模式时,将省略 run_in_background 字段。

21

[Source page 22]

Claude Code 提供多达六种内置子代理类型,具体取决于功能标志和入口点:

• 探索:主要以阅读/搜索为导向的调查,在其拒绝列表中包含写入和编辑工具。 • 计划:创建结构化计划;执行通过标准权限模型进行。 • 通用:功能广泛,在明确请求时使用(注意:省略类型可能会路由到 fork-subagent 路径)。

• Claude 代码指南:入门和文档帮助,具有自己的许可模式覆盖。 • 验证:运行验证检查(测试套件、linting)。 • Statusline-setup:专门用于终端状态线配置。

除了内置插件之外,用户还可以通过 .claude/agents/*.md 文件定义自定义子代理,而插件则通过 loadPluginAg ents.ts 提供代理定义。每个文件的 markdown 正文作为代理的系统提示符,YAML frontmatter 指定配置字段, 包括描述、工具(白名单)、disallowedTools、模型、工作量、permissionMode、mcpServers、hooks、maxTu rns、技能、内存范围、后台标志和隔离模式。 JSON 格式的代理定义支持与显式字段 (loadAgentsDir.ts) 相同 的字段和提示。这意味着自定义代理可以是一个完全配置的、隔离的子系统,具有自己的工具、模型、权限 、挂钩、内存范围和隔离模式。 AgentTool 与 SkillTool 一起位于基础工具池中,作为一种分派这些定义的元 工具,但两者有根本的不同:SkillTool 将指令注入当前上下文窗口,而 AgentTool 则生成一个新的、独立的 窗口。代价是大多数子代理调用需要一个独立的提示,因为默认路径不会继承父级的对话历史记录(fork-sub agent 路径是一个例外)。共享完整记录历史的基于对话的框架避免了这种成本,但随着代理数量的增长,存 在上下文爆炸的风险。

## 8.2 隔离架构

子代理隔离支持多种模式(AgentTool.tsx):

• 工作树:创建一个临时 git 工作树,为子代理提供自己的存储库副本以进行修改,而不会影响父代理的 工作树。 • 远程(仅限内部):在远程 Claude Code Remote 环境中启动,始终在后台运行。

• 进程内(默认):与父级共享文件系统,但在隔离的对话上下文中运行。

子代理 (runAgent.ts) 的权限覆盖逻辑涉及几个特定规则。当子代理定义permissionMode时,除非父代理已经 处于bypassPermissions、acceptEdits或auto模式,否则将应用覆盖,因为这些模式始终优先,因为它们代表有 关安全/自治权衡的明确用户决策。对于异步代理,系统通过级联确定是否避免提示:首先显式 canShowPerm issionPrompts,然后是冒泡模式(始终显示,因为它们升级到父终端),然后是默认模式(同步代理显示提 示,异步代理不显示提示)。可以显示提示的后台代理设置了awaitAutomatedChecksBeforeDialog: true,确保 分类器和挂钩在中断用户之前解析。

这些隔离模式占据设计空间中的不同点。基于容器的隔离(由 SWE-Agent 和 OpenHands 使用(Yang 等人, 2024;Wang 等人,2024b))提供了更强的资源边界,但需要容器基础设施。仅上下文隔离(由 AutoGen( Wu 等人,2024)等基于对话的框架使用)共享文件系统,但分离对话历史记录。 Claude Code 基于工作树 的隔离提供了零外部依赖的文件系统级分离,利用 Git 的内置机制,而不是引入容器编排。

当 allowedTools 显式提供给 runAgent() (runAgent.ts) 时,将应用两层权限范围模型。保留 --allowedTools 中的 SDK 级别权限:“来自 SDK 使用者的显式权限应适用于所有代理。”但会话级规则被子代理声明的 allowed Tools 所取代。当未提供 allowedTools 时(公共 AgentTool 路径),父级的会话级规则将被继承而无需替换。

22

[Source page 23]

## 8.3 侧链转录本

每个子代理将自己的记录写入一个单独的 .jsonl 文件,其中包含 .meta.json 元数据文件 (sessionStorage.ts , runAgent.ts)。这种侧链设计意味着保留子代理历史记录以供调试和审计,但不会增加父代理的会话文件。 只有子代理的最终响应文本和元数据返回到父对话上下文;完整的子代理历史记录永远不会进入父代理的上 下文窗口,尊重“上下文作为瓶颈”原则。

runAgent() 函数接受 21 个参数,涵盖代理定义、提示、权限、工具、模型设置、隔离和回调。

仅摘要返回模型是一种有意的上下文保护选择:随着代理数量的增长,在代理之间共享完整转录历史记录的 基于对话的框架面临着上下文爆炸的风险。即使是孤立上下文并行也会带来巨大的成本。 Claude Code 的代 理团队在计划模式下消耗大约 7× 个标准会话的令牌(Anthropic,2025b),这使得当子代理也处于隔离上下 文中时,仅摘要返回变得更加重要。

对于代理团队中的多实例协调,该工具使用文件锁定而不是消息代理或分布式协调服务(Anthropic,2025b )。通过基于锁定文件的互斥从共享列表中声明任务,锁定文件存储在可预测的文件系统路径中。这以吞吐 量换取两个属性:零依赖部署(不需要外部基础设施)和完全可调试性(可以通过读取纯文本 JSON 文件来 检查任何代理的状态)。

## 9 会话保持和恢复

编码代理中的会话持久性涉及仅附加日志、结构化数据库、基于检查点的快照和无状态架构之间的设计选择 ,每种架构在可审核性、查询能力和部署复杂性方面都有不同的权衡。 Claude Code 的持久性设计实现了表 1 中的仅追加持久状态原则。会话范围的权限仅存在于内存中,不会序列化到记录中,因此,resume 会根据 C LI 参数和磁盘设置重建权限上下文;请求重建的上下文无法识别回退到拒绝优先提示。

当身份验证测试任务到达此部分时,会话包含原始提示、工具调用和结果、紧凑边界以及探索身份验证模块 的子代理摘要(第 8 节)。本节询问哪些工件是持久记录的,以及哪些工件可以在以后恢复而无需继承会话 的旧权限授予。

当事件发生时,Claude Code 的持久性机制将对话(消息、工具结果和紧凑边界)写入磁盘。

## 9.1 转录模型

会话记录主要以仅附加 JSONL 文件的形式存储在项目特定的路径中(显式清理重写作为例外)(图 8)。 ge tTranscriptPath() 函数 (sessionStorage.ts) 将其计算为 join(projectDir, ${getSessionId()}.jsonl),其中 projectDir 通 过首先检查 getSessionProjectDir() (在恢复/分支期间由 switchSession() 设置)并回退到 getProjectDir(getOrigi nalCwd())() 来确定。

三个持久通道独立运行:

1. 会话记录:对话记录,包括用户、助理、附件和系统消息,以及压缩和其他元数据事件。项目范围内, 每个会话一个文件。 2. 全局提示历史记录:仅限用户提示,存储在 Claude 配置主目录 (history.ts) 的 Histor y.jsonl 中。 makeHistoryReader() 生成器通过 readLinesReverse() 以相反的顺序生成条目,支持向上箭头和 c trl+r 导航。 3. 子代理侧链:每个子代理单独的 .jsonl + .meta.json 文件(第 8.3 节)。

会话记录除了简单的消息之外还存储多种事件,包括压缩标记、文件历史快照、属性快照和内容替换记录。 仅附加 JSONL 格式

23

[Source page 24]

**图 8 会话持久性和上下文压缩。该图将实时会话状态(上下文窗口、压缩)与持久存储(会话记录、history.jsonl、子代 理侧链、检查点)分开。恢复和分叉恢复消息,但不恢复会话范围的权限。**

![图 8](articles/a48/images/a48-008.png)

是一个经过深思熟虑的选择,有利于可审计性和简单性而不是查询能力。每个事件都是人类可读的、版本可 控的并且无需专门的工具即可重构。数据库支持的替代方案可以对会话历史记录进行更丰富的查询,但会引 入部署依赖性并降低透明度。

会话标识系统将 sessionId 与 sessionProjectDir 配对,在恢复或分支期间设置在一起。脚本路径必须使用与写 入消息时处于活动状态的相同项目目录,以避免挂钩在错误的目录中查找。

## 9.2 恢复、分叉和不恢复权限

--resume 标志通过重播记录 (conversationRecovery.ts) 来重建对话。 Fork 从现有会话 (commands/branch/branch .ts) 创建一个新会话。但是,resume 和 fork 不会恢复会话范围的权限;用户必须在新会话中再次授予它们。 这是一个经过深思熟虑的安全保守设计选择:会话被视为独立的信任域。恢复之前授予的简历权限会带来便 利,但也有可能将过时的信任决策带入变化的环境中。该架构选择重新授予而不是隐式持久性,接受用户摩 擦作为维护安全不变量(即信任始终在当前会话中建立)的成本。

Compact_boundary 标记经过精心设计,可与持久性一起使用。 annotateBoundaryWithPreservedSegment() 函数 (compact.ts) 记录边界事件中的 headUuid、anchorUuid 和 tailUuid。这些 UUID 使会话加载器能够在读取时修 补消息链:保留的消息将其原始parentUuid 保留在磁盘上,并且加载器使用边界元数据来正确链接它们。这 种主要是附加的设计意味着压缩永远不会修改或删除以前写入的转录行。

Claude Code 中的“检查点”是 --rewind-files 的文件历史记录检查点,存储在 ~/.claude/file-history/<sessionId >/ 中。这些是用于恢复文件系统更改的文件级快照,而不是通用检查点存储。

前面的部分记录了 Claude Code 对重复出现的设计问题的回答。下一节将 Claude Code 的设计选择与架构上独 立的人工智能代理系统的设计选择进行对比。

## 10 通讯 对比分析:Claude Code 和 Open 爪

前面的部分记录了 Claude Code 对循环架构、安全性、可扩展性、上下文管理、委托和持久性等反复出现的 设计问题的回答。为了校准这些发现,本节将 Claude Code 与 OpenClaw 进行比较,OpenClaw 是一个独立的 开源 AI 代理系统,它从根本不同的起点回答了许多相同的设计问题。 OpenClaw 是一个本地优先的 WebSock et 网关,它将大约二十几个消息传递界面(WhatsApp、Telegram、Slack、Discord、Signal 等)连接到嵌入式 代理运行时,并在 macOS、iOS 和 Android 上提供配套应用程序 (Steinberger

24

[Source page 25]

**表 3 架构比较:Claude Code 与 OpenClaw 跨越六个设计维度。每行捕获一个重复出现的设计问题以及两个系统提供的不 同答案。**

Dimension Claude Code OpenClaw

System scope CLI/IDE coding harness, ephemeral per-session process Persistent WS gateway daemon, multi-channel control plane

Trust model Deny-first per-action rule evaluation with hooks and optional ML classifier; 7 permis-sion modes; graduated trust spectrum

Single trusted operator per gateway; DM pairing and allowlists for inbound channels; opt-in sandboxing with configurable scope (per-agent, per-session, or shared) and mul-tiple backends

Agent runtime Iterative async generator (queryLoop()) as system center

Pi-agent runner embedded inside gateway RPC dispatch; per-session queue serializa-tion (with optional global lane)

Extension architecture 4 mechanisms at graduated context costs: MCP, plugins, skills, hooks

Manifest-first plugin system with 12 ca-pability types and central registry; sepa-rate skills layer; built-in MCP via openclaw mcp (server and outbound client registry)

Memory and context CLAUDE.md 4-level hierarchy; 5-layer compaction pipeline; LLM-based memory scan

workspace bootstrap files (AGENTS.md, SOUL.md, TOOLS.md, IDENTITY.md, USER.md, plus conditionally BOOT-STRAP.md, HEARTBEAT.md, and MEM-ORY.md); separate memory system (MEMORY.md, daily notes, optional DREAMS.md); auto-compaction with pluggable providers; optional hybrid search (vector + keyword, conditional on embed-ding provider); experimental dreaming for long-term promotion

Multi-agent and routing Task-delegating subagents (e.g., Explore, Plan, general-purpose); worktree isolation; final response text returned to parent

Two separate concerns: (a) multi-agent routing with isolated agents, distinct workspaces, and binding-based channel dis-patch; (b) sub-agent delegation with config-urable nesting depth (max 5, default 1, rec-ommended 2) and thread-bound sessions

## 和 OpenClaw 贡献者,2026)。 Claude Code 是绑定到单个存储库会话的 CLI 编码工具,而 OpenClaw 是用 于多渠道个人协助的持久控制平面。这两个系统占据代理设计空间的不同区域。比较的价值在于展示当部署 上下文发生变化时,相同的重复问题如何产生不同的架构答案。

## 10.1 六个比较维度

**表 3 总结了六个维度的比较。每个维度都对应两个系统都必须回答的设计问题。**

系统范围和部署模型。 Claude Code 作为绑定到单个存储库的临时 CLI 进程运行。每个会话都以终端开始和 结束。 OpenClaw 作为持久守护进程运行(默认端口 18789,仅环回),拥有所有消息传递表面连接并通过 类型化 WebSocket 协议协调客户端、工具和设备节点。系统范围的这种差异是最基本的架构差异:它决定了 如何构建其他所有设计问题。还存在组合关系:OpenClaw 可以通过 ACP(代理客户端协议)集成将 Claude Code、OpenAI Codex 和 Gemini CLI 托管为外部编码工具,从而使两个系统可堆叠而不是纯粹的替代。

## 25

[Source page 26]

信任模型和安全架构。这些系统应对不同的威胁模型。 Claude Code 假设在受信任的开发人员机器中运行不 受信任的模型:拒绝优先权限系统(第 5 节)评估每个工具调用,ML 分类器提供自动安全评估,七种权限 模式创建分级自治范围。 OpenClaw 假定每个网关实例都有一个受信任的操作员。其安全架构始于身份和访 问控制(DM 配对码、发件人白名单、网关身份验证),而不是按操作进行安全分类。工具策略使用每个代 理的可配置允许/拒绝列表,而不是集中式分类器。沙箱作为一项可选功能提供,具有多个后端(Docker、SS H 或 OpenShell)和可配置范围(每个代理、每个会话或共享);启用后,非主模式可以对所有非主会话进 行沙箱处理,但默认情况下沙箱处理未处于活动状态。 OpenClaw 安全文档明确指出共享网关上的敌对多租 户隔离不是受支持的安全边界。这种差异反映了关于信任边界所在位置的设计选择:Claude Code 将其放置 在模型和执行环境之间; OpenClaw 将其放置在网关周边。

代理运行时和工具编排。两个系统都实现了代理循环,但这些循环在各自的体系结构中占据不同的位置。在 Claude Code 中,queryLoop() 异步生成器(第 4 节)是系统的中心:所有接口都输入其中,它直接管理上下 文组装、模型调用、工具调度和恢复。在 OpenClaw 中,代理运行时(嵌入式 Pi 代理核心)位于更大的网关 调度层内。网关的代理RPC验证参数、解析会话并立即返回;然后,嵌入式运行器执行代理循环,同时通过 网关协议发出生命周期和流事件。运行通过每个会话队列和可选的全局通道进行序列化,从而防止多通道表 面上的工具和会话竞争。两个系统都遵循 ReAct 模式(Yao 等人,2022),但 OpenClaw 的循环是控制平面 内的一个组件,而不是控制平面本身。

扩展架构。 Claude Code 的四种扩展机制(MCP、插件、技能、钩子)按上下文成本组织(第 6 节):钩子 消耗零上下文,技能消耗低上下文,MCP 服务器消耗高上下文。所有四个都扩展了单个代理的上下文窗口和 工具界面。 OpenClaw 使用清单优先的插件系统,具有四个架构层(发现、启用、运行时加载、表面消耗) 和十二种功能类型,包括文本推理、语音、媒体理解、图像/音乐/视频生成、网络搜索和消息传递通道。插 件将功能注册到中央注册表中;网关读取注册表以公开工具、通道、提供程序设置、挂钩、HTTP 路由、CLI 命令和服务。 OpenClaw 还有一个单独的技能层,具有多个来源(工作区、项目级、个人、托管、捆绑和额 外目录,其中工作区技能具有最高优先级)以及公共注册表 (ClawHub),并通过内置 openclaw mcp 命令(服 务器和出站客户端注册表)支持 MCP。关键的架构差异在于 Claude Code 的扩展修改了一个代理的操作面, 而 OpenClaw 的插件则将网关的功能面扩展到所有代理。

记忆、情境和知识管理。两个系统都使用透明的基于文件的内存,而不是不透明的数据库。 Claude Code 加 载四级 CLAUDE.md 层次结构,并通过五层压缩管道管理上下文压力(第 7 节)。内存检索使用基于 LLM 的文件头扫描。 OpenClaw 在会话启动时将工作区引导文件注入到系统提示符中:五个核心文件(AGENTS. md、SOUL.md、TOOLS.md、IDENTITY.md、USER.md)以及有条件的 BOOTSTRAP.md、HEARTBEAT.md 和 MEMORY.md,其中大文件被截断。内存系统单独管理三种文件类型:用于长期持久事实的 MEMORY.md 、带日期标记的日常笔记 (内存/YYYY-MM-DD.md) 以及用于梦想扫描摘要的可选 DREAMS.md。配置嵌入 提供程序后,内存搜索将使用向量相似性与关键字匹配相结合的混合检索。实验性的做梦系统会进行背景巩 固,对候选者进行评分,并仅将合格的项目从短期回忆提升到长期记忆中。在压缩之前,OpenClaw 会自动提 醒代理将重要注释保存到内存文件中,以防止上下文丢失。两个系统都致力于用户可见、可编辑的内存的设 计。 OpenClaw 在结构化长期记忆提升(做梦、日常笔记、记忆搜索)方面投入更多,而 Claude Code 在分级 上下文压缩(具有缓存感知的五层)方面投入更多。 OpenClaw 还支持可插�压缩提供程序和会话修剪,但 其压缩管道的分级程度低于 Claude Code 的五层系统。

26

[Source page 27]

多代理架构和路由。这个维度揭示了最明显的架构差异。 Claude Code 的多代理模型是任务委托:父代理生 成子代理(探索、计划、通用和自定义类型),这些子代理在具有受限工具集的隔离上下文窗口中运行,并 返回仅摘要结果(第 8 节)。工作树隔离提供文件系统级分离。 OpenClaw 将两个不同的问题分开。首先, 多代理路由:单个网关可以托管多个完全隔离的代理,每个代理都有自己的工作区、身份验证配置文件、会 话存储和模型配置,通过确定性绑定规则路由到特定通道或发送者。其次,子代理委派:在单个代理内,可 以使用可配置的嵌套深度(最大 5,默认 1,建议 2)、受支持通道上的线程绑定会话以及按深度配置的工具 策略来生成后台运行。 OpenClaw 的项目愿景明确拒绝将代理层次结构框架作为默认架构。这种区别很重要 ,因为 Claude Code 的子代理是一个用户编码会话中的下属工作人员,而 OpenClaw 的多代理路由创建真正独 立的代理实例,通过不同的渠道为不同的用户或目的提供服务。

## 10.2 对比揭示了什么

通过比较,我们得出了关于人工智能代理系统设计空间的三个观察结果。

首先,第 3.1 节中确定的反复出现的设计问题(推理存在于何处、采用什么安全姿势、如何管理上下文、如 何构建可扩展性)适用于编码代理之外。 OpenClaw 回答了这些问题中的每一个问题,但起点是多渠道个人 助理,而不是存储库绑定的编码工具。问题稳定;答案因部署环境而异。

其次,系统在多个维度上进行相反的赌注。 Claude Code 投资于分级的每次操作安全评估; OpenClaw 投资 于外围级别的身份和访问控制。 Claude Code 将代理循环视为架构中心; OpenClaw以网关控制平面为中心, 将代理循环作为一个组件嵌入。 Claude Code 的扩展修改了单个上下文窗口; OpenClaw 的插件扩展了共享 网关表面。这些反转不是任意的:它们遵循不同的信任模型和部署拓扑。

第三,两个系统之间的组合关系在架构上具有重要意义。 OpenClaw 可以通过 ACP 将 Claude Code 作为外部 编码工具托管,这意味着这两个系统是可组合的,而不是排他性的替代方案。这表明人工智能代理的设计空 间不是一个平面分类法,而是一个分层的分类法,网关级系统和任务级线束可以在其中组合。

## 11 讨论

前面几节中的分析记录了 Claude Code 如何回答有关循环架构、安全态势、可扩展性、上下文管理、委派和 持久性的反复出现的设计问题。每个答案都反映了设计空间中的立场,具有真正的替代方案和可衡量的权衡 。本节将探讨这些答案在一起阅读时揭示的内容:它们反映的设计理念(第 11.1 节)、它们创造的价值张力 (第 11.2 节)、它们带来的架构权衡(第 11.3 节)、它们生成的经验预测(第 11.4 节)以及跨子系统重复 出现的跨领域承诺(第 11.7 节)。第 2.1 节中的五值框架始终充当组织镜头。

## 11.1 设计理念

第 2 节中介绍的价值观和设计原则预测了一种投资于运营基础设施而不是决策脚手架的架构。实现证实了这 一点:第 3 节到第 9 节中记录的架构是压倒性的确定性基础设施(权限门、工具路由、上下文管理、恢复逻 辑),并且 LLM 作为无状态完成端点调用。估计代码库的 1.6% 构成决策逻辑,其余 98.4% 是操作工具。这 个比例并非偶然。

第 2.2 节中记录的设计原则支撑了这种方法:线束创造了模型可以做出良好决策的条件,而不是限制其选择 。

27

[Source page 28]

**表 4 价值观之间的张力以及支持证据。每一种张力都表明这两种价值观抓住了真正不同的关注点。**

Value Pair Tension Evidence

Authority × Safety Approval fatigue vs. protection 93% approval rate undermines human vigi-lance (Hughes, 2026); safety must compensate via classifier and sandboxing

Safety × Capability Performance vs. defense depth >50-subcommand fallback skips per-subcommand deny checks due to parsing overhead (Adversa.ai, 2026); safety layers share performance constraints

Adaptability × Safety Extensibility vs. attack surface Multiple CVEs exploit pre-trust initialization of hooks and MCP servers (Donenfeld and Vanunu, 2026)

Capability × Adaptability Proactivity vs. disruption 12 to 18% more tasks but preference drops at high frequencies (Chen et al., 2025)

Capability × Reliability Velocity vs. coherence

Bounded context prevents full codebase awareness (Sec-tion 7); subagent isolation limits cross-agent consis-tency (Section 8); complexity increases observed in adjacent tools (He et al., 2025)

这种设计与代理工程中的主导模式背道而驰,其中 LangGraph 等框架通过具有类型化边缘的显式图形节点路 由模型输出,而 Devin 等系统将多步骤规划器与繁重的操作基础设施配对。相反,Claude Code 在丰富的操作 工具中为模型提供了最大的决策自由度。工程复杂性的存在不是为了限制模型的决策,而是为了实现它们。 这种由模型推理和工具执行的分层架构提出了这样一个问题:代理编码工具是否正在向类似操作系统的抽象 收敛,其中核心循环充当内核,而其他一切都构成操作系统。

随着前沿模型在编码任务的实际能力上的融合,该设计获得了额外的意义:周围操作工具的质量成为主要的 区别因素,验证了投资于基础设施而不是决策脚手架的架构。对于代理构建者来说,这意味着投资于上下文 管理、安全分层和恢复机制等确定性基础设施可能会比围绕功能日益强大的模型添加规划脚手架带来更大的 可靠性收益。

总而言之,前面的部分表明,生产编码代理面临着反复出现的设计选择:推理相对于线束的位置、迭代循环 的结构如何、默认采用什么安全姿势、扩展表面如何分区、上下文如何组装和压缩、子代理如何委派和编排 以及会话如何跨边界持续存在。 Claude Code 对这些问题的回答形成了一个连贯的设计点,在丰富的操作工 具中赋予模型自主权。

这种哲学假设丰富的确定性基础设施可以充分支持无约束的模型判断。以下小节将探讨该假设的检验情况。

## 11.2 价值张力

第 2.1 节中确定的五个价值观会产生紧张关系,其中追求一种价值观会限制另一种价值观(表 4)。这些紧张 局势并非设计失败,而是设计失败。它们是同时追求多种价值观的结构性后果。我们用最有力的支持证据来 报告紧张局势,而不是完整的组合集。

从长期能力保存的评估角度来看,另外两个紧张因素也浮现出来(第 2.4 节)。对 16 名经验丰富的开发人员 进行的一项针对 246 项任务的随机对照试验(Becker 等人,2025 年)发现,人工智能工具使开发人员的速度 慢了 19%,尽管人们认为改进了 20%。对 807 个存储库采用 Cursor 的因果分析(He et al., 2025)发现代码复 杂性增加了 40.7%。一项针对 54 名参与者的脑电图研究(Kosmyna 等人,2025)发现,法学硕士用户的神经 连接减弱,在人工智能被移除后,这种减弱仍然持续存在。研究人员提出了测量人工智能辅助编程中认知卸 载的协议,其动机是担心使用人工智能的学生在不理解的情况下生成应用程序

28

[Source page 29]

底层逻辑(艾尔斯兰,2026)。这些发现,加上 2023 年至 2024 年间入门级技术招聘下降 25%(Rak,2025 ),表明能力放大和长期可持续性之间的紧张关系超出了个人生产力,扩展到了更广泛的开发人员渠道。该 证据激发了评估视角,但并未专门针对 Claude Code 的架构;它适用于任何具有有限上下文和工具使用循环 的代理系统。

## 11.3 架构权衡

**表 4 中的紧张局势表现为四个领域的具体架构权衡。第 11.4 节的实证预测中的评估镜头段落中记录了长期可 持续性问题。**

安全与自主。权限模式(始终存在的五种,加上分类器功能标志处于活动状态时的自动以及内部气泡模式) 创建从计划(用户批准所有计划)到默认、acceptEdits、自动(ML 分类器)、dontAsk 到绕过权限(跳过大 多数提示,但仍然保留安全关键检查)的梯度。该进展代表随着自主性的增加,安全梯度单调递减。不在恢 复时恢复权限反映了故意选择安全性错误:安全状态不会跨会话边界隐式持续。

安全-自主梯度不仅由架构设计决定,还由用户行为决定。 Anthropic 的自动模式分析(Hughes,2026)发现 用户批准了大约 93% 的权限提示,这表明批准疲劳导致交互式确认行为不可靠。纵向使用数据(McCain 等 人,2026 年)显示,自动批准率从少于 50 个会话时的约 20% 增加到 750 个会话时的 40% 以上,并且会话持 续时间大幅增加。这些模式表明,梯度不是通过刻意的模式选择来引导的,而是通过逐渐习惯来引导的。沙 箱将权限提示的频率减少了约 84%(Dworken 和 Weller-Davies,2025),将问题重新定义为人为因素问题: 对不可靠的人类批准的架构响应是减少人类必须做出的决策数量。

更根本的是,第 5 节中描述的深度防御架构基于一个独立假设:如果一个安全层发生故障,其他安全层就会 发现违规行为。但 Claude Code 的安全层具有共同的性能和经济限制。自动模式分类器是一个单独的 LLM 调 用,具有直接令牌成本。 bashSecurity.ts 模块执行基于 AST 的顺序检查,并具有解析延迟。拒绝优先规则评 估在命令结构上运行。当性能压力推动降低这些成本时,各层可能会同时降级。安全研究人员(Adversa.ai, 2026)记录了具有超过 50 个子命令的命令会回退到单个通用批准提示,而不是运行每个子命令拒绝规则检 查,因为每个子命令解析导致 UI 冻结,这表明当违反独立性假设时,深度防御会失败。

这种紧张是结构性的。任何使用模型本身进行安全评估的基于LLM的代理系统都面临着它。相关的评估标准 不是是否可以绕过任何单个层,而是有多少个独立层必须同时发生故障以及它们是否共享故障模式。

对抗条件下的权限模型。独立安全研究提供了权限架构的经验验证,特别是通过揭示图 4 中未捕获的时间排 序属性。两个独立验证的漏洞在预信任初始化排序中共享一个根本原因:项目初始化期间执行的代码(挂钩 、MCP 服务器连接和设置文件解析)在交互式信任对话框呈现给用户之前运行3。此预信任执行窗口位于拒 绝优先评估管道 (permissions.ts) 之外,从而创建了一个结构特权阶段,其中第 5 节中记录的安全保证尚不适 用。

这种模式揭示了权限管道描述了安全检查的空间顺序,但没有捕获时间维度:具体来说,当在会话初始化期 间每个机制变得活跃时。初始化序列(扩展加载,然后信任对话框,然后权限强制)创建

3The two pre-trust ordering vulnerabilities are CVE-2025-59536 (CVSS 8.7) and CVE-2026-21852 (CVSS 5.3) (Donenfeld and Vanunu, 2026), discovered by Check Point Research. CVE-2025-54794 and CVE-2025-54795 (Beber, 2025) exploit path validation and command parsing flaws elsewhere in the permission pipeline, separately. All four were patched within weeks of disclosure.

29

[Source page 30]

在安全架构(第 5 节)完全投入使用之前,可扩展性架构(第 6 节)运行的窗口。这一发现通过添加安全维 度来细化可扩展性与简单性之间的紧张关系:可扩展性不仅通过组合复杂性而且通过初始化排序来创建攻击 面。

上下文效率与透明度。五层压缩管道实现了有效的上下文管理,但压缩对于用户来说基本上是不可见的。当 预算减少用参考替换长工具输出时,当上下文崩溃用摘要替换消息时(在源代码中描述为“对 REPL 完整历 史记录的读取时间投影”),或者当剪裁修剪旧历史记录时,用户没有简单的方法来检查丢失的内容。 micr ocompact 的缓存感知行为进一步增加了不透明性,因为压缩决策会以用户不可见的方式受到即时缓存的影响 。

简单性与可扩展性。四种扩展机制可实现丰富的定制,同时创建组合交互。插件提供了一个 PreToolUse 钩子 来修改工具输入。自动模式分类器读取缓存的 CLAUDE.md 内容。当读取新目录时,路径范围的规则会延迟 加载,这可能会在对话中改变分类器的行为。权限处理程序的四个分支在多个点与钩子管道交互。这些横切 关注点会产生难以从任何单个配置文件中预测的紧急行为。

## 11.4 经验预测和早期信号

本文中记录的架构属性生成有关代码质量结果的可测试预测,而这些预测不能仅从源代码中得出。有界上下 文窗口(第 7 节)阻止代理保持对完整代码库的同时感知:五层压缩管道保留有用的信息,但在每个阶段引 入有损压缩。这使得从架构上预测代理生成的代码将比使用完整代码库可见性生成的代码表现出更高的模式 重复和约定违反率。子代理隔离(第 8 节),其中每个子代理在其自己的上下文窗口中使用独立组装的工具 池运行,复合了效果:并行代理可以独立地重新实现其他地方已经存在的解决方案。第 11.1 节的设计理念相 信模型能够做出良好的局部决策,但当模型缺乏全局背景时,良好的局部决策可能会产生较差的全局结果。

已发表的关于架构相似工具的实证研究提供了与这些预测一致的数据。对 807 个存储库采用 Cursor 的因果分 析(He et al., 2025)发现,代码复杂性在统计上显着增加,初始速度峰值在第三个月时消散到基线;复杂性 的增加与未来开发速度的成比例下降相关,这表明收益是自我抵消的4。对 6,275 个存储库中 304,000 个人工 智能编写的提交进行的大规模审计(Liu 等人,2026)发现了可衡量的技术债务,大约四分之一的人工智能 引入的问题持续到最新版本,而与安全相关的问题持续存在的比例要高得多。虽然这些研究针对的是相邻系 统,但架构上的相似之处(有界上下文、工具使用循环、单遍生成)表明这些研究结果与此处分析的设计相 关。

Claude Code 的上下文管理管道专门设计用于减轻这些影响:分级压缩保留最新和最相关的上下文,缓存感 知压缩避免在压缩期间使提示缓存无效,读取时投影在向模型呈现压缩视图的同时维护完整的重建历史记录 ,子代理摘要隔离可防止探索性噪声在父上下文中累积。这些机制是否足以克服有界上下文的结构限制,是 一个可直接测量的实证问题,本文的源级分析无法解决。

## 11.5 限制

除了 B.3 节中的方法限制之外,还存在一些分析限制。记忆上下文组装函数(getSystemContext() 和 getUserC ontext() 都在 con- 处使用 lodash memoize

4Complexity +40.7% (p < 0.001); velocity spike +281% in month one, baseline by month three.

30

[Source page 31]

text.ts) 意味着 git status 和 CLAUDE.md 内容被缓存而不是每次都重新计算。尽管压缩可以清除缓存并且延迟 加载的路径范围规则提供了部分反机制,但会话期间的动态更改可能不会立即反映出来。

功能标志会产生构建时的可变性。在 TRANSCRIPT_CLASSIFIER 为 false 的构建中,整个自动模式分类器将 被消除。功能门控模块使用动态 require() 而不是静态导入(例如,用于上下文折叠的 query.ts),因为由于 B un:bundle 树摇动约束,feature() 只能在 if/三元条件下工作。不同的构建目标可能会产生功能不同的应用程序 。

## 11.6 新兴方向

实施的几个方面涉及更广泛的设计问题。较长的上下文窗口将减少压实压力,从而可能简化分级管道。多模 式工具(屏幕截图、图表、UI 预览)将扩展工具表面并带来新的上下文挑战。权限属性的正式验证(例如, 证明拒绝规则始终优先,沙盒命令无法逃脱隔离,或者恢复的会话无法继承过时的权限)将提供更强的安全 保证。

架构解耦。这里分析的紧密耦合的本地架构是已经在发展的频谱中的一个点。 Anthropic 自己的托管代理工 作(Martin 等人,2026)描述了对代理组件(会话、线束、沙箱)进行虚拟化,以便“每个组件都成为一个 对其他组件进行很少假设的接口,并且每个组件都可以独立失败或被替换”,这与操作系统如何将硬件虚拟 化为进程和文件进行了明确的类比。线束设计文章(Rajasekaran,2026)从不同的角度提出了类似的观点, 观察到“有趣的线束组合的空间不会随着模型的改进而缩小”;相反,“它移动”。因此,本文中记录的架 构应被视为共同进化系统的快照,而不是固定的最佳值。

内存作为一流的子系统。胡等人的记忆调查。 (2025) 认为代理记忆正在成为一种独特的认知基础,而不是上 下文窗口管理的副作用,并将自动记忆管理、强化学习驱动的记忆和可信记忆(隐私、可解释性和幻觉鲁棒 性)确定为开放前沿。 Claude Code 今天公开了事实层(CLAUDE.md,自动记忆)和工作层(对话窗口); 体验层(从过去的课程中学习到的策略的累积、自动策划的剧本)是自然的下一步,并且上下文工程文献( Zhang 等人,2025a)已经开始提供这种积累的机制。

可观察性和静默失败。行业调查表明,已部署代理的主要故障模式不是崩溃,而是无声错误。 Bessemer 的 2 026 年基础设施报告(Wade 等,2026)估计“78% 的人工智能故障是看不见的”,而 LangChain 的 1,340 名 受访者代理工程状态调查(LangChain,2026)将质量而非成本视为生产使用的最大障碍,并发现可观察性( 近 89% 采用率)和离线评估之间存在巨大差距(52.4%)。这里分析的架构使操作员能够了解工具调用、挂 钩和会话记录;缩小评估差距可能需要额外的脚手架(生成器-评估器分离、冲刺合同以及 Rajasekaran(2026 )中讨论的那种事后检查),而不仅仅是模型改进。

治理。随着代理变得更加自主,更广泛的治理趋势将限制设计空间。国际人工智能安全报告(Bengio 等人, 2026)警告说,“人工智能代理会带来更高的风险,因为它们自主行动,使人类更难在故障造成伤害之前进 行干预”,麻省理工学院人工智能代理索引(Staufer 等人,2026)发现,只有 13.3% 的索引代理系统发布了 代理特定的安全卡。新兴的监管框架,特别是欧盟人工智能法案(2026 年 8 月全面适用)以及围绕人工智能 生成代码不断发展的版权法学,可能会对日志记录、透明度和人类监督施加外部限制,从而影响编码代理架 构的演变。

主动架构。功能门控的 KAIROS 系统说明了该架构如何超越反应式工具的使用而发展。 KAIROS 实现了具 有基于滴答的心跳的持久后台代理:当没有待处理的用户消息时,系统会注入周期性的 <tick> 提示,并且 模型决定

31

[Source page 32]

是行动还是睡觉。该设计直接解决了记录在案的紧张局势:主动的人工智能助手将任务完成率提高了 12% 至 18%,但在高频情况下降低了用户偏好(Chen 等人,2025)。 KAIROS 通过终端焦点感知(用户离开时最大 化自主操作,在场时增加协作)和通过 SleepTool 进行经济节流(每次唤醒需要一次 API 调用;提示缓存在 五分钟不活动后过期,使睡眠/唤醒成为显式成本优化)解决了这个问题。尽管无法确认 KAIROS 在生产构建 中处于活跃状态,但这种主动性与用户存在和代币经济的结合在生产代理系统中并不常见。

## 11.7 重复设计选择

一起阅读六个子系统分析揭示了三个跨领域的设计承诺,这些设计承诺在其他独立的组件中重复出现。

整体机制上的分级分层。安全性、上下文管理和可扩展性都使用独立机制的分级堆栈,而不是单一的集成解 决方案。权限架构分为七个阶段,从工具预过滤到拒绝优先规则、权限模式、自动模式分类器、shell 沙箱、 恢复时不恢复和钩子拦截。上下文管理层有五个压缩阶段、延迟加载的 CLAUDE.md 文件、延迟工具模式和 仅摘要子代理返回。可扩展性以不同的上下文成本分层了四种机制(MCP 服务器、插件、技能和挂钩)(第 6 节)。在每种情况下,设计都会牺牲简单性和可调试性来换取深度防御,并接受层之间的交互可能会产生 难以从任何单一配置预测的紧急行为。

仅附加设计更注重可审核性而不是查询能力。会话记录是仅附加的 JSONL 文件,具有读取时间链修补功能 ;权限不会跨会话边界恢复;上下文压缩对整个历史记录应用读取时间投影,而不是破坏性编辑。此承诺会 重复出现,因为它保留了恢复、分叉和审核会话的能力,而无需修改先前写入的状态。代价是更丰富的结构 化查询(“显示跨会话修改文件 X 的所有工具调用”)需要事后重建而不是直接查找。

确定性框架内的模型判断。在所有子系统中,该架构相信模型在丰富的确定性工具中的判断,而不是限制其 选择。估计的 1.6% 决策逻辑比率定量地反映了这一点:工具创造了模型可以做出良好决策的条件(工具路 由、权限执行、上下文组装、恢复逻辑)。分层权限保留了跨代理边界的安全不变性,并且 assembleToolPoo l() 将内置工具和 MCP 工具合并到一个统一的接口中,但模型保留了调用哪些工具以及按什么顺序调用的完 全自由度。权衡是,当有界上下文阻碍全局意识时,良好的局部决策可能会产生糟糕的全局结果,正如第 11. 4 节文件的经验预测。

## 12 未来方向

第 11 节将第 3 节至第 9 节中记录的架构视为连贯的设计点,并揭示了设计点所暗示的紧张、权衡和近水平 方向。本节超越了架构本身,记录了第 11.6 节部分提及的六个开放问题,并且不断增长的外部文献已经足够 清晰地具体说明这些问题。这六项内容涵盖了本文的五价值框架(第 2.1 节)及其评估视角(第 2.4 节): 对权威层级的外部治理约束(第 12.5 节);安全方面的可观察性-评估差距(第 12.1 节);可靠性方面的状 态和关系的跨会话持久性(第 12.2 节);能力边界的四个扩展(第 12.3 节);水平扩展作为跨会话连续性 之外的可靠执行的独特轴(第 12.4 节);第 2.4 节的评估视角被重新构建为设计问题,而不是诊断问题(第 12.6 节)。与第 11.6 节的框架一致,每个问题都以 if /how /which 的形式提出;具体的机制选择在引用的来 源命名时命名,否则保持开放。

32

[Source page 33]

## 12.1 无声故障和可观察性-评估差距

第 11.6 节中报告的可观察性-评估采用差距是否反映了工具层的缺失、线束内评估接口的缺失,或者模型能 力的上限,这些问题都没有得到那里引用的来源的解决。因此,该段落中指出的无声错误故障模式应如何显 现是线束的架构问题,而不是模型的功能问题。最近的实证工作描述了几个决议中的差距。塞姆里等人。 ( 2025)目录十四种故障模式,涵盖系统设计问题、代理间错位和任务验证;帕塔克等人。 (2025) 建立专门用 于痕迹异常检测的代理轨迹基准;姚等人。 (2024) 通过 passk 指标暴露一致性差距(所有 k 独立试验成功的 概率);和卡普尔等人。 (2024) 认为当前的代理基准缺乏坚持和成本控制,限制了可观察性实际诊断的内容 。

相对于第 4 节和第 5 节中分析的权限管道和工具编排层,有两个架构问题仍然悬而未决。首先,论文引用的 Rajasekaran (2026) 脚手架(生成器-评估器分离、冲刺合同、事后检查、基于 Madaan 等人 (2023) 的自我完善 模式)是否属于线束内部(例如,作为第 6 节中记录的 27 个事件旁边的附加钩子事件),还是属于线束外 部作为单独的评估层,这一点并未由引用的来源确定。其次,第 6 节的现有钩子管道是否可以在其当前的上 下文成本范围内托管此类脚手架是一个进一步悬而未决的问题。缩小这一差距“可能需要额外的脚手架⋯⋯ 而不仅仅是模型改进”(第 11.6 节)的观察结果将开放工作定位在线束层。

## 12.2 持久性:记忆和纵向同事关系

今天的论文在两个不同的层面上讨论了代理状态和人与代理工作关系是否应该在会话中持续存在以及以什么 形式存在。第 7 节记录了 CLAUDE.md 的四级层次结构和自动内存;第 9 节记录了大多数仅附加的 JSONL 转录本(显式清理重写作为例外),其会话范围的权限恢复不会恢复。这两层之间的内容(持久状态既不是 静态指令也不是单个会话的记录)是一个开放的设计问题。胡等人。 (2025)和张等人。 (2025a),已在第 1 1.6 节中引用,激励累积层。帕克等人。 (2023) 将法学硕士重新构建为具有分页内存的操作系统;奇卡拉等 人。 (2025) 构建了一个面向生产的内存存储,可以在重新启动后继续存在,而 Xu 等人。 (2025) 提出了一种 研究代理记忆设计;王等人。 (2024c) 捕获可重用的程序痕迹;辛恩等人。 (2023)通过尝试中的言语强化 积累自我反思痕迹;和张等人的调查。 (2025b)和黄等人。 (2026)映射候选机制。

同样的持久性问题也出现在人类身上。第 11.6 节已经引用了纵向自治证据(Huang 等人(2025)、McCain 等人(2026));戴尔阿夸等人。 (2025) 对 776 名宝洁专业人员进行的现场实验,以及对 Copilot 部署的纵 向和组织研究 (Stray 等人,2025) 以及人工智能团队合作轨迹 (Xiao 等人,2025),报告了随着协作的积累, 人类与人工智能工作动态的变化。王等人。 (2023)展示了一个跨任务积累技能库的具体代理; Mollick(2 024)将人类与人工智能的工作关系定义为共同智能。

单个基质是否可以承载用户的个人指令层次结构和共享的组织上下文,同时保留第 7 节文档中的 CLAUDE.m d 基于文件的透明度,这是一个开放的架构问题。会话范围的权限如何与这样的基础交互,而不重新引入第 9 节作为有意的安全选择而关闭的恢复恢复问题,是一个进一步开放的问题。

## 12.3 利用边界演化:智能体在何处、何时、什么以及与谁一起行动

第 11.6 节引用了 Rajasekaran(2026)的观察,即“有趣的安全带组合的空间不会随着模型的改进而缩小; 它会移动。”第 3 节到第 9 节中的源代码分析并没有解决该运动是否在安全带运行的位置、作用时间、作用 对象或与谁协调方面最为明显。这四个部分中的每一个都有活跃的研究文献,本文只是顺便提及。

在哪里。马丁等人。 (2026) 的托管代理设计将会话、工具和沙箱虚拟化为独立的可替换接口,扩展了 Packer 等人的虚拟内存类比。 (2023)适用

33

[Source page 34]

上下文窗口管理以及 Karpathy (2023) 更广泛地普及;哈塔布等人。 (2023) 将线束本身视为编译目标。

什么时候。第 11.6 节已经介绍了 KAIROS 作为特征门控说明,其动机是 Chen 等人的 +12%–18% 任务传递 增益。 (2025) 报告和尖锐偏好惩罚(47% vs. 80-90%)仅限于高频持久建议变体。刘等人。 (2025),Pu 等 人。 (2025)和李等人。 (2025) 将主动设计空间扩展到编程和环境界面设置;帕斯捷尔纳克等人。 (2025 )和孙等人。 (2025) 引入了旨在强化它的基准和培训制度,Deng 等人。 (2025)调查了更广阔的前景。

什么。视觉-语言-动作工作将利用范围扩展到文本工具返回之外:Brohan 等人。 (2024)和布莱克等人。 (2 024) 训练执行物理动作的 VLA 策略,Ahn 等人。 (2022)机器人可供性的基础计划;行业系统,例如Figure AI (2025) 和Bjorck 等人。 (2025)将类似的想法推向人形控制。这些系统面临着可逆性加权风险原则(表 1 ),其成本不对称性被该原则命名,但并未量化非文本操作。和谁一起。角色区分的多智能体系统(Hong et al. (2023)、Li et al. (2023)、Chen et al. (2023)、Qian et al. (2024))组成具有不同职责的智能体;多智能体辩论 (Du et al., 2024;Liang et al., 2024)和图结构工作流程(Zhuge et al., 2024)探索了第 8 节的父/子智能体模式 的替代方案;郭等人。 (2024)调查了这个空间。

单个线束架构是否可以跨越所有四个扩展,或者 Rajasekaran(2026)描述的“线束组合”是否会分裂成专门 的堆栈,是一个开放的设计问题。 When-扩展直接延续了表 4 中的能力与适应性张力。with-whom-扩展部分 映射到能力与可靠性,但引发了表 4 本身未涵盖的跨代理一致性问题。地点和内容扩展提出了本文当前子系 统边界未涵盖的进一步问题:当线束组件成为托管服务时附加哪些治理义务(第 12.5 节),以及可逆性加权 风险(表 1)如何扩展到物理效果而不是文本效果。这些扩展如何跨轴而不是在任何轴内组成,并不是本文 的单子系统分析可以解决的问题。

## 12.4 地平线扩展:从会议到科学计划

第 2.1 节将可靠执行定义为涵盖“单轮正确性和长期可靠性”。当自主工作扩展到单个会话之外时,第 3、4 和 7 至 9 节中记录的架构(其主要单元是轮次、会话和子代理)如何继续支持长期可靠性是一个悬而未决的 问题。越来越多的文献针对这一政权。卢等人。 (2024) 提出一个端到端的自主研究流程,生成手稿草稿;贝 尔等人。 (2025) 提供了对该管道的独立 SIGIR 论坛评估,描述了“自主研究”目前提供的内容以及不足之处 。戈特维斯等人。 (2025) 开发了一种多代理假设生成系统,该系统可以跨天运行,而不是轮流运行,Noviko v 等人。 (2025)在过去需要人类专家几周时间的时间尺度上追求算法发现。 Kwa 等人的 METR 研究测量 了前沿智能体以固定可靠性(50% 的时间范围)成功的任务持续时间,以及该范围在模型代之间的演变,为 这个扩展问题提供了一个经验框架。

根据本文的分析,长期部署测试当会话组成多会话程序时,第 7 节的上下文管理管道、第 8 节的最后辅助文 本返回策略以及第 9 节的仅附加持久性是否仍然足够。第 11.4 节已经将此描述为“一个可直接测量的经验问 题”,源级分析无法解决。地平线扩展在几周的尺度上重申了这个问题:是否仅靠管理层来缩小差距,是否 需要跨会话内存基底(第 12.2 节),或者地平线规模的工作是否需要会话、子代理和内存之外的协调原语, 这些都不是本文的会话范围分析可以解决的问题。

## 12.5 大规模治理和监督

新兴的人工智能监管为实现第 2.1 节中记录的人类、运营商和用户的权威层次结构的架构添加了外部约束。 哪些日志记录、透明度和

34

[Source page 35]

在外部约束下,编码代理架构应公开的人类监督功能仍然是一个开放的设计问题。欧盟委员会的 GPAI 实践 守则(欧盟委员会,2025a)和实施指南(欧盟委员会,2025b)详细说明了 2026 年 8 月欧盟人工智能法案 全面适用所伴随的通用人工智能义务;麻省理工学院人工智能代理指数(Staufer 等人,2026 年)和国际人工 智能安全报告(Bengio 等人,2026 年)(已在第 11.6 节中引用)促进了这一限制的披露和监督。 Bartz v. A nthropic 裁决(bar,2025)增加了对训练数据来源(合法获取版权作品)的输入侧限制,这与新兴案件单独 解决的有关人工智能生成代码的输出侧版权问题不同。经合组织关于人工智能治理框架的报告(经合组织, 2025)以及 Nannini 等人对代理提供商合规义务的早期分析。 (2026) 勾勒出面向监管机构的接口可能是什么 样子,但没有规定具体细节。

对照第 5 节中分析的权限管道,当前架构的两个属性在此约束下是开放的。首先,本文记录的拒绝优先评估 可通过会议记录(第 9 节)进行内部审计,但尚未以 GPAI 实践准则(欧盟委员会,2025a)等新兴框架所考 虑的形式进行外部审计。其次,本文与确定性护栏相结合的价值高于规则的原则是否承认合规审查可能需要 的那种明确的规则表述,这是一个进一步悬而未决的问题。这两个属性都位于线束中,而不是模型中,未来 的架构可能需要在模型中公开新的接口。

## 12.6 的 重新审视评估镜头:长期人力上限 能力

第 2.4 节介绍了长期人类能力保存作为分析视角,而不是同等的设计价值;第 11.2 节和第 11.4 节通过外部证 据(感知与测量的生产力、理解损失、复杂性应计、技术债务持续性、神经连接持续性、早期职业招聘下降 )扩展了视角,第 14 节的重点是:“未来的系统可以将可持续性差距视为一流的设计问题,而不是下游评 估指标。”这个枢纽是否可能,以及一流的处理需要什么架构机制,是本节记录的最后一个开放问题。

两个子问题将测量差距与设计差距分开。首先,激发镜头的经验主张是否可以在会话粒度上进行衡量。现有 的引文在会话至数月的范围内进行(Becker 等人(2025)的 16 个开发者随机对照试验、Shen 和 Tamkin(20 26)的理解测试比较、Kosmyna 等人(2025)的脑电图研究、He 等人(2025)的 807 库因果分析、Liu 等人 (2026)的304,000 次提交审计,Rak(2025)的招聘系列),但第 3、4 和 7 节中记录的工具没有暴露每个会 话的理解或约定漂移信号。关于程序员交互模式(Barke et al., 2023)和人工智能引发的代码安全回归(Perry et al., 2023)的相关工作概述了会话粒度测量,而 Aiersilan(2026)提出了一种用于会话级认知卸载探测的协 议。其次,一旦这些测量存在,架构是否能够对其做出响应(类似于生成器-评估器分离(Rajasekaran,2026 )应用于人类循环、理解保留表面或尚未命名的机制)是第 14 节提出的设计差距问题。本文没有就哪种机制 类是合适的问题采取任何立场,并且此处记录的工具是否是该操作的正确位置(相对于 IDE、组织或人类开 发循环)是架构分析无法裁决的问题;第 13 节中调查的相关工作和第 14 节中的可持续性支点标志着本文留 下的问题。

## 13 相关工作

## 13.1 编码代理分类

人工智能编码工具可以根据它们支持的自主操作程度进行组织(表 5)。 GitHub Copilot(Chen 等人,2021 )等内联补全工具建议编辑器内的代码片段,无需自主操作。包括 Cursor 和 Windsurf 在内的聊天集成产品 添加了对话交互和多文件编辑,但仍与 IDE 环境耦合。 Agentic CLI 工具,包括 Claude Code、OpenAI 的 Co dex CLI 和 Aider(Gauthier,2024),从命令行进行操作,可以自主执行 shell 命令、读写文件以及在单个请 求中迭代输出。完全自主的系统

35

[Source page 36]

**表 5 按自主行动程度划分的人工智能编码工具类别。**

Category Examples Pattern

Inline completion Copilot, Tabnine Editor plugin Chat-integrated Cursor, Windsurf, Cody IDE-coupled product Agentic CLI Claude Code, Codex CLI, Aider Tool-use loop Fully autonomous Devin, SWE-Agent, OpenHands Sandbox + planning

像 Devin 一样,SWE-Agent(Yang 等人,2024)和 OpenHands(Wang 等人,2024b)的目标是尽量减少人 工监督,通常是在沙盒云环境中。

Claude Code 与更高自主权的代理共享功能(自动模式分类器、后台代理执行、远程环境),但默认保留交 互式批准。 SWE-Bench(Jimenez 等人,2023)和 HumanEval(Chen 等人,2021)等评估基准推动了学术界 对编码代理的关注。本文从源代码角度考察了 Claude Code 的内部架构。

## 13.2 代理架构模式

Claude Code 的核心循环遵循 ReAct 模式(Yao 等人,2022):模型生成推理和工具调用,工具执行操作,并 将结果提供给下一次迭代。 Toolformer (Schick et al., 2023) 证明了语言模型可以学习使用工具; Claude Code 使用多达 54 个内置工具和分层权限系统。多项调查已经绘制了更广泛的设计空间。 Weng(2023)提供了对 规划、记忆和工具使用的现在标准分解,Wang 等人。 (2024a) 对早期的自主代理工作进行了分类。 Xu(202 6)围绕三个反复出现的权衡(自主性与可控性、延迟与准确性、能力与可靠性)构建了该领域,这些权衡在 我们的分析中反复出现,而 Hu 等人。 (2024)将代理设计本身视为组件、算法和评估函数的搜索问题。本 文描述了该领域的一个具体点。

AutoGen(Wu et al., 2024)、LangChain 和 CrewAI 等多代理编排框架提供基于会话的代理协调。 Claude Cod e 的子代理委托(第 8 节)包括权限覆盖优先级、两级权限范围以及每个子代理的单独脚本文件。 LATS(Z hou et al., 2023)将推理、行动和规划统一在树搜索框架中; Claude Code 的计划许可模式实现了一种更简单 的计划然后执行的方法。

从业者的写作集中在 Claude Code 架构实例化的一些重复出现的模式上。 Anthropic 自己的“构建有效的代理 ”(Schluntz 和Zhang,2024)将代理与工作流程区分开来,并主张简单的可组合模式而不是重型框架。 Mar tin(2026)综合了在生产系统中观察到的七种模式,包括为代理提供文件系统和 shell 访问作为通用操作层, 以及按需发现操作而不是预先加载每个工具模式。 Chase(2025)观察到 Claude Code 的规划工具“基本上是 一个无操作”,其价值在于使代理保持在正轨上,而不是执行任何外部计算。 Wang (2025) 认为,权威是学 术框架最常忽略的元素,称信任是生产代理设计中“最被忽视的元素”,第 5 节中的权限分析试图弥补这一 差距。 Huyen (2025) 将复合错误问题具体化:在每步准确度为 95% 的情况下,100 步任务的成功率仅为 0.6 %,这激发了我们在第 4 节和第 5 节中追踪的每步验证模式。

上下文管理。表 6 展示了上下文管理方法的设计空间分类。 Claude Code 的五层压缩管道在升级之前以不同 粒度应用多种策略,并具有缓存感知压缩和读取时虚拟视图语义。张等人。 (2025a)描述了这种设计减轻 的两种故障模式(丢弃领域细节的总结,以及迭代上下文重写导致的细节丢失),并建议将上下文视为随着 时间的推移积累策略的“不断发展的剧本”。 Claude Code 的方法与该框架一致,因为 CLAUDE.md 层次结 构累积结构化指令而不是重复总结它们。胡等人。 (2025)将情境工程与代理记忆区分开来:情境工程处理 瞬态组装,而记忆则涵盖持久的事实知识和经验痕迹。 Claude Code 的架构将两者分开

36

[Source page 37]

**表6D LLM基础中上下文管理方法的设计空间 d 工具。**

Approach Mechanism Granularity

Simple truncation Drop oldest messages Coarse Sliding window Fixed-size recent history Medium RAG Retrieve relevant snippets Fine Single summarization One-pass compress Coarse Graduated compaction Multi-layer pipeline Very fine

同样的方式,将压缩管道与基于文件的内存层次结构配对。

安全和权限。生产编码代理采用沿三个轴变化的安全架构:批准模型(每个操作提示、分类器介导的自动化 或事后审查无提示)、隔离边界(操作系统级容器、文件系统沙箱、权限范围工具池或无)和恢复机制(版 本控制回滚、会话范围权限重置或基于检查点的倒带)。 SWE-Agent 和 OpenHands(Yang 等人,2024;Wa ng 等人,2024b)主要依赖于 Docker 容器隔离,提供限制所有代理操作的环境级沙箱。 Codex CLI 支持 shell 命令的沙箱模式和批准策略。 Aider (Gauthier, 2024) 使用 Git 作为其主要安全机制,通过版本控制使所有更改 都可逆。 Claude Code 结合了按操作拒绝优先规则、用于自动批准的基于 ML 的分类器、可选的 shell 沙箱和 会话范围的权限非恢复,分层多种机制而不是依赖于单个隔离边界。

协议和可扩展性。 Claude Code 用作其主要外部工具集成的模型上下文协议已成为事实上的标准,具有庞大 的生态系统和相应的攻击面。侯等人。 (2025) 对 26 个主要目录中的数千个社区开发的 MCP 服务器进行了编 目,并将 MCP 特定威胁组织为四个攻击者类别和 16 个场景,包括工具中毒、拉扯和跨服务器阴影。第 5 节 中分析的许可和拒绝规则机制以及第 6.2 节中的预过滤步骤可以理解为调查要求的缓解措施的运行时方面。

软件架构。分层架构模式(Garlan 等人,1993)告诉我们五层分解。基于角色的访问控制模型(Sandhu et al., 2002)为权限模式系统提供了理论。浏览器沙箱(Reis 和 Gribble,2009)是一种类似的每进程隔离方法。多 代理系统理论(Wooldridge,2009)有助于解释子代理委托。

定位。先前有关编码代理的工作主要集中在基准(代理解决任务的能力)、框架(如何组成代理)和产品( 用户可以做什么)。本文利用源代码级分析和架构比较来对生产编码代理进行基于源代码的设计空间分析, 以进行表面设计选择和权衡。它借鉴了软件架构案例研究传统(Garlan 等人,1993),但通过系统地识别设 计问题、映射替代方案并将 Claude Code 的选择与 OpenClaw(在不同部署环境中运行的独立 AI 代理系统) 的选择进行对比,将其应用于基于 LLM 的代理。

## 14 结论

本文表明,生产编码代理可以被理解为对一组重复出现的设计问题的答案:推理相对于工具的位置,如何组 织执行、安全性、可扩展性、上下文、委托和持久性,以及这些选择编码的权衡。克劳德·科德(Claude Code )在该空间中占据了清晰的设计点。它为模型提供了广泛的本地自治权,同时围绕它提供了用于许可、工具 路由、上下文压缩、可扩展性和会话恢复的密集确定性工具。仔细阅读第 2 节中确定的五个价值观和十三个 设计原则,这些选择是连贯的而不是临时的:系统始终优先考虑人类决策权、安全性、可靠的执行、能力放 大和上下文适应性。

37

[Source page 38]

OpenClaw 的比较通过显示相同的设计问题在不同的代理系统中重复出现但产生不同的答案来强化主要的架 构发现。 Claude Code 投资于 CLI 工具内的每个操作安全分类和分级上下文压缩,而 OpenClaw 投资于多通 道网关内的外围级访问控制和结构化长期内存。这两个系统甚至可以组合:OpenClaw 通过 ACP 将 Claude C ode 作为外部线束托管。因此,对于代理构建者来说,最重要的开放问题不是如何增加更多自主权,而是如 何随着时间的推移保持人类能力。作为第 2.4 节中的评估镜头、第 11 节中的分析以及第 12 节文档中调查的 开放性问题,该架构提供了有限的机制,明确地保留了长期的人类理解、代码库一致性或开发人员管道。未 来的系统可以将可持续性差距视为一流的设计问题,而不是下游评估指标。

## 参考

巴茨诉人类 PBC,无。 3:24-cv-05417-WHA。美国加利福尼亚州北区地方法院,关于简易判决动议的命令(2025 年 6 月 23 日),Alsup, J. 法院案卷:https://www.courtlistener.com/docket/69058235/bartz-v-anthropic-pbc/,2025 年。

Adversa.ai。严重的 Claude 代码漏洞:由于安全检查花费了太多令牌,因此静默绕过拒绝规则。 https://adversa.ai/blog/cla ude-code-security-bypass-deny-rules-disabled/,2026。

Michael Ahn、Anthony Brohan、Noah Brown、Yevgen Chebotar、Omar Cortes、Byron David、Chelsea Finn、Chuyuan Fu 、Keerthana Gopalakrishnan、Karol Hausman 等。尽我所能,而不是照我说的:在机器人可供性中奠定语言基础。 arXiv 预印本 arXiv:2204.01691, 2022。

艾子尔江艾尔斯兰。振动检查协议:量化人工智能编程中的认知卸载。 arXiv 预印本 arXiv:2601.02410, 2026。

人为的。我们开发安全且值得信赖的代理的框架。 https://www.anthropic.com/news/our-framework-for-developing-safe-and-t rustworthy-agents,2025a。人为的。协调 Claude Code 会议团队。 https://code.claude.com/docs/en/agent-teams,2025b。

人为的。克劳德代码概述。 https://code.claude.com/docs,2026a。官方克劳德代码文档。访问日期:2026 年 4 月 12 日。

人为的。克劳德宪法。 https://anthropic.com/constitution,2026b。

人为的。 github 上的人择。 https://github.com/anthropics,2026c。已验证的 GitHub 组织页面。访问日期:2026 年 4 月 12 日。

人为的。克劳德代码如何工作。 https://code.claude.com/docs/en/how-claude-code-works,2026d。

施拉达·巴克、迈克尔·B·詹姆斯和纳迪亚·波利卡尔波娃。接地副驾驶:程序员如何与代码生成模型交互。 ACM 编程语言 会议录,7(OOPSLA1):85–111,2023 年。

埃拉德·贝贝尔. InversePrompt:让克劳德与自己作对,一次一个提示。 https://cymulate.com/blog/cve-2025-547954-54795-cl aude-inverseprompt/,2025。CVE-2025-54794、CVE-2025-54795;更新于 2026 年 4 月 6 日。

乔尔·贝克尔、内特·拉什、伊丽莎白·巴恩斯和大卫·雷因。衡量 2025 年初人工智能对经验丰富的开源开发人员生产力的影 响。 arXiv 预印本 arXiv:2507.09089, 2025。

乔兰·贝尔、阚敏彦和莫里茨·鲍姆加特。评估 sakana 的人工智能科学家:大胆的主张、喜忧参半的结果和充满希望的未 来? ACM SIGIR 论坛,第 59 卷,第 1-20 页。 ACM 美国纽约州纽约市,2025 年。

约书亚·本吉奥、斯蒂芬·克莱尔、卡琳娜·普伦克尔、马克西姆·安德留先科、本·巴克纳尔、马尔科姆·穆雷、里希·博马萨 尼、斯蒂芬·卡斯帕、汤姆·戴维森、雷蒙德·道格拉斯等。 2026 年国际人工智能安全报告。arXiv 预印本 arXiv:2602.21012 , 2026。

Johan Bjorck、Fernando Castañeda、Nikita Cherniadev、Xingye Da、Runyu Ding、Linxi Fan、Yu Fang、Dieter Fox、Fengy uan Hu、Spencer Huang 等。 Gr00t n1:通用人形机器人的开放基础模型。 arXiv 预印本 arXiv:2503.14734, 2025。

凯文·布莱克、诺亚·布朗、丹尼·德里斯、阿德南·埃斯梅尔、迈克尔·埃奎、切尔西·芬恩、尼科洛·福赛、拉奇·格鲁姆、卡 罗尔·豪斯曼、布莱恩·伊希特等。 π0:用于通用机器人控制的视觉-语言-动作流模型。 arXiv 预印本 arXiv:2410.24164, 20 24。

## 38

[Source page 39]

安东尼·布罗汉、诺亚·布朗、贾斯蒂斯·卡巴哈尔、叶夫根·切博塔尔、陈曦、克日什托夫·乔罗曼斯基、丁天利、丹尼·德里 斯、阿维纳瓦·杜贝、切尔西·芬恩等。 Rt-2:视觉-语言-动作模型将网络知识转移到机器人控制,2023 年。URL https://ar xiv。 org/abs/2307.15818,1:2,2024 年。

Mert Cemri、Melissa Z Pan、Shuyi Yang、Lakshya A Agrawal、Bhavya Chopra、Rishabh Tiwari、Kurt Keutzer、Aditya Par ameswaran、Dan Klein、Kannan Ramchandran 等。为什么多代理 llm 系统会失败? arXiv 预印本 arXiv:2503.13657, 2025。

哈里森·蔡斯。深度代理。浪链博客,https://blog.langchain.com/deep-agents/,2025。

Mark Chen、Jerry Tworek、Heewoo Jun、Qiming Yuan、Henrique Ponde De Oliveira Pinto、Jared Kaplan、Harri Edwards、 Yuri Burda、Nicholas Joseph、Greg Brockman 等。评估在代码上训练的大型语言模型。 arXiv 预印本 arXiv:2107.03374, 20 21。

瓦莱丽·陈、朱艾伦、塞巴斯蒂安·赵、侯赛因·莫扎纳尔、大卫·桑塔格和阿米特·塔尔瓦卡。需要帮助吗?设计主动式人工 智能助手进行编程。 2025 年 CHI 计算系统人为因素会议记录,第 1-18 页,2025 年。

陈伟泽、苏雨生、左经纬、程阳、袁晨飞、陈志敏、于和阳、卢亚熙、洪一新、陈茜等。 Agentverse:促进多智能体协 作并探索紧急行为。第十二届学习表征国际会议,2023 年。

鲍里斯·切尔尼和吴猫。克劳德代码:Anthropic 在你的终端中的代理。潜在空间播客,https://www.潜在空间/p/克劳德代 码,2025。

Prateek Chhikara、Dev Khant、Saket Aryan、Taranjeet Singh 和 Deshraj Yadav。 Mem0:构建具有可扩展长期内存的生产 就绪型人工智能代理。 arXiv 预印本 arXiv:2504.19413, 2025。

光标。光标:使用人工智能编码的最佳方式。 https://cursor.com/,2026。官方产品网站。访问日期:2026 年 4 月 12 日。

Fabrizio Dell’Acqua、Charles Ayoubi、Hila Lifshitz、Raffaella Sadun、Ethan Mollick、Lilach Mollick、Yi Han、Jeff Gold man、Hari Nair、Stewart Taub 等。控制论队友:关于生成式人工智能重塑团队合作和专业知识的现场实验。技术报告, 国家经济研究局,2025 年。

邓阳、廖丽子、雷文强、杨慧慧、林伟和蔡达成。主动对话式人工智能:对进步和机遇的全面调查。 ACM 信息系统汇 刊,43(3):1–45,2025 年。

阿维夫·多南菲尔德和奥德·瓦努努。陷入困境:RCE 和 API 令牌通过 Claude Code 项目文件进行过滤。 https://research.che ckpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/,2026。CVE-2025-59536 ( CVSS 8.7)、CVE-2026-21852 (CVSS 5.3)。

杜一伦、李爽、安东尼奥·托拉尔巴、约书亚·B·特南鲍姆和伊戈尔·莫达奇。通过多智能体辩论提高语言模型的事实性和 推理能力。第四十一届机器学习国际会议,2024 年。

大卫·德沃肯和奥利弗·韦勒-戴维斯。超越权限提示:使 Claude Code 更加安全和自主。人择工程,https://www.anthropic.c om/engineering/claude-code-sandboxing,2025。

欧盟委员会。通用人工智能实践守则。 https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai,2025a。欧盟委员 会官方出版物,2025 年 7 月 10 日。

欧盟委员会。关于《人工智能法案》中通用人工智能模型提供商的义务范围的指南。 https://digital-strategy.ec.europa.eu/en /library/guidelines-scope-obligations-providers-general- Purpose-ai-models-under-ai-act,2025b。欧盟委员会官方指导文件。

图AI。 Helix:用于通用人形控制的视觉-语言-动作模型。 https://www.figure.ai/news/helix,2025。Figure AI 技术博客。

大卫·加兰、玛丽·肖等人。软件架构简介。软件工程和知识工程进展,1(3.4),1993。

保罗·高蒂尔. Aider:终端中的人工智能结对编程,2024 年。https://github.com/Aider-AI/aider。开源软件,https://aider.chat 。

## 39

[Source page 40]

Juraj Gottweis、Wei-Hung Weng、Alexander Daryin、Tao Tu、Anil Palepu、Petar Sirkovic、Artiom Myaskovsky、Felix Wei ssenberger、Keran Rong、Ryutaro Tanno 等。迈向人工智能联合科学家。 arXiv 预印本 arXiv:2502.18864, 2025。

郭太成、陈秀英、王雅琪、常睿迪、裴世超、Nitesh V Chawla、Olaf Wiest 和张向亮。基于大型语言模型的多智能体:进 展和挑战的调查。 arXiv 预印本 arXiv:2402.01680, 2024。

何浩、考特尼·米勒、夏姆·阿加瓦尔、克里斯蒂安·卡斯特纳和博格丹·瓦西莱斯库。以质量为代价的速度:cursor ai 如何 提高开源项目的短期速度和长期复杂性。 arXiv 预印本 arXiv:2511.04427, 2025。

洪思瑞、诸葛名臣、陈乔纳森、郑夏武、程宇恒、王金林、张策耀、王自立、邱嘉诚、林子娟等。 Metagpt:多代理协作 框架的元编程。 2023 年第十二届学习表征国际会议。

侯欣怡,赵艳杰,王深奥,王浩宇。模型上下文协议 (mcp):概况、安全威胁和未来研究方向。 ACM 软件工程和方法学 汇刊,2025 年。

胡盛然、卢聪和杰夫·克鲁恩。代理系统的自动化设计。 arXiv 预印本 arXiv:2408.08435, 2024。

胡宇阳,刘世春,岳彦伟,张贵斌,刘博阳,朱芳怡,林佳航,郭红林,窦诗涵,奚志恒,等。人工智能时代的记忆。 a rXiv 预印本 arXiv:2512.13564,2025。Saffron Huang、Bryan Seethor、Esin Durmus、Kunal Handa、Miles McCain、Mich ael Stern 和 Deep Ganguli。人工智能如何改变 Anthropic 的工作。人类研究博客,https://anthropic.com/research/how-ai-is-tra nsforming-work-at-anthropic,2025。Wei-Chieh Huang、Weizhi Zhang、Yueqing Liang、Yuanchen Bei、Yankai Chen、Tao Feng、Xinyu Pan、Zhen Tan、Yu Wang、Tianxin Wei 等。下半年重新思考基金会特工的记忆机制。 arXiv 预印本 arXiv:2 602.06052, 2026。约翰·休斯。克劳德代码自动模式:一种更安全的跳过权限的方法。人择工程学,https://www. anthropic. com/engineering/claude-code-auto-mode,2026。Chip Huyen。代理商。 https://huyenchip.com/2025/01/07/agents.html,2025 。Carlos E Jimenez、John Yang、Alexander Wettig、Shunyu Yao、Kexin Pei、Ofir Press 和 Karthik Narasimhan。 Swe-bench :语言模型可以解决现实世界的 github 问题吗? arXiv 预印本 arXiv:2310.06770, 2023。

Sayash Kapoor、Benedikt Stroebl、Zachary S Siegel、Nitya Nadgir 和 Arvind Narayanan。艾特代理很重要。 arXiv 预印本 ar Xiv:2407.01502, 2024。

安德烈·卡帕蒂. [1 小时演讲] 大语言模型简介。 YouTube 演讲,https://www.youtube.com/watch?v= zjkBMFhNj_g,2023 年。2023 年 11 月;普及了 LLM-as-OS 框架。

Omar Khattab、Arnav Singhvi、Paridhi Maheshwari、Zhiyuan 张、Keshav Santhanam、Sri Vardhamanan、Saiful Haq、Ashu tosh Sharma、Thomas T Joshi、Hanna Moazam 等。 Dspy:将声明性语言模型调用编译到自我改进的管道中。 arXiv 预印 本 arXiv:2310.03714, 2023。

Nataliya Kosmyna、Eugene Hauptmann、Ye Tong Yuan、Jessica Situ、廖贤浩、Ashly Vivian Beresnitzky、Iris Braunstein 和 Pattie Maes。你的大脑在chatgpt上:使用人工智能助手进行论文写作任务时认知债务的积累。 arXiv 预印本 arXiv:2506.08 872, 4, 2025。

Thomas Kwa、Ben West、Joel Becker、Amy Deng、Katharyn Garcia、Max Hasin、Sami Jawhar、Megan Kinniment、Nate Rush、Sydney Von Arx 等。衡量人工智能完成长软件任务的能力。在第三十九届神经信息处理系统年会上。

浪链.代理工程的状态。 https://www.langchain.com/state-of-agent-engineering,2026 年。2025 年 11 月至 12 月对 1,340 名 受访者进行了调查。

LangChain, Inc. LangGraph:以图形方式构建弹性语言代理,2024 年。https://github.com/langchain-ai/langgraph。 GitHub 存储库。

Geonsun Lee、Min Xia、Nels Numan、Xun Qi、David Li、Yanhe Chen、Achin Kulshrestha、Ishan Chatterjee、Yinda Zhang 、Dinesh Manocha 等。敏感代理:与主动代理进行不显眼交互的框架。第 38 届 ACM 用户界面软件和技术年度研讨会论 文集,第 1-22 页,2025 年。

## 40

[Source page 41]

李国豪、Hasan Hammoud、Hani Itani、Dmitrii Khizbullin 和 Bernard Ghanem。骆驼:大语言模型社会“心灵”探索的交 际代理。神经信息处理系统的进展,36:51991–52008,2023。

田亮、何志伟、焦文祥、王兴、王艳、王锐、杨玉九、施书明和涂兆鹏。通过多智能体辩论鼓励大型语言模型中的发散 思维。 2024 年自然语言处理实证方法会议论文集,第 17889-17904 页,2024 年。

刘星宇、方世涛、施伟言、吴建生、五十岚武夫和陈翔。具有内心想法的主动对话代理。 2025 年 CHI 计算系统人为因 素会议记录,第 1-19 页,2025 年。

刘悦、Ratnadira Widyasari、赵艳杰、Ivana Clairine Irsan 和 David Lo。人工智能繁荣背后的债务:对人工智能自然生成代 码的大规模实证研究。 arXiv 预印本 arXiv:2603.28592, 2026。

Chris Lu、Cong Lu、Robert Tjarko Lange、Jakob Foerster、Jeff Clune 和 David Ha。人工智能科学家:迈向全自动开放式 科学发现。 arXiv 预印本 arXiv:2408.06292, 2024。

Aman Madaan、Niket Tandon、Prakhar Gupta、Skyler Hallinan、高鲁宇、Sarah Wiegreffe、Uri Alon、Nouha Dziri、Shrima i Prabhumoye、Yiming Yang 等。自我细化:通过自我反馈进行迭代细化。神经信息处理系统的进展,36:46534–46594 ,2023。

兰斯·马丁.代理设计模式。 https://rlancemartin.github.io/2026/01/09/agent_design/,2026。

兰斯·马丁、加布·塞马吉和迈克尔·科恩。扩展托管代理:将大脑与双手分离。人类工程博客,https://www.anthropic.com/e ngineering/management-agents,2026。

Miles McCain、Thomas Millar、Saffron Huang、Jake Eaton、Kunal Handa、Michael Stern、Alex Tamkin、Matt Kearney、E sin Durmus、Judy Shen、Jerry Hong、Brian Calvert、Jun Shern Chan、Francesco Mosconi、David Saunders、Tyler Neylon、 Gabriel Nicholas、Sarah Pollack、Jack Clark 和 Deep Ganguli。在实践中衡量人工智能代理的自主性。人类研究博客,https ://anthropic.com/research/measuring-agent-autonomy,2026。MindStudio 团队。人为的 Claude Code 源代码泄露是什么?三 层内存架构解释。 https://www.mindstudio.ai/blog/claude-code-source-leak-三层-内存-架构,2026 年。

伊桑·莫里克。协同智能:与人工智能一起生活和工作。企鹅,2024 年。

卢卡·南尼尼、亚当·里昂·史密斯、米歇尔·约书亚·马吉尼、恩里科·帕奈、桑德拉·费里西亚诺、亚历山大·蒂乌尔卡诺夫、 埃琳娜·马兰、詹姆斯·吉利和皮尔科斯玛·比斯康蒂。艾特根据欧盟法律。 arXiv 预印本 arXiv:2604.04604, 2026。

Alexander Novikov、Ngân V ̃u、Marvin Eisenberger、Emilien Dupont、Po-Sen Huang、Adam Zsolt Wagner、Sergey Shirobo kov、Borislav Kozlovskii、Francisco JR Ruiz、Abbas Mehrabian 等。 Alphaevolve:用于科学和算法发现的编码代理。 arX iv 预印本 arXiv:2506.13131, 2025。

经合组织。人工智能治理:核心政府职能的现状和前进方向。 https://www.oecd.org/en/publications/governing-with-artificial -intelligence_795de142-en/full-report.html,2025 年。经合组织公共治理委员会官方报告,2025 年 9 月 18 日。

查尔斯·帕克、方维维安、Shishir_G Patil、凯文·林、莎拉·伍德斯和约瑟夫·E·冈萨雷斯。 Memgpt:将 llms 作为操作系统 。 2023 年。

吉尔·帕斯捷尔纳克、迪拉吉·拉贾戈帕尔、朱莉娅·怀特、德鲁夫·阿特雷亚、马修·托马斯、乔治·赫恩-马洛尼和阿什·刘易 斯。超越反应性:衡量 llm 代理主动解决问题的能力。 arXiv 预印本 arXiv:2510.19771, 2025。

迪维亚·帕塔克、哈希特·库马尔、阿努斯卡·罗伊、菲利克斯·乔治、穆迪特·维尔马和普拉蒂巴·穆吉。检测多代理人工智能 轨迹中的无声故障。 arXiv 预印本 arXiv:2511.04032, 2025。

尼尔·佩里、梅加·斯里瓦斯塔瓦、迪帕克·库马尔和丹·博内。用户使用人工智能助手编写的代码是否会更加不安全? 2023 年 ACM SIGSAC 计算机和通信安全会议记录,第 2785-2799 页,2023 年。

Kevin Pu、Daniel Lazaro、Ian Arawjo、夏海军、肖子昂、Tovi Grossman 和 Yan Chen。帮助还是干扰?探索和评估主动 人工智能编程支持的设计和权衡。 2025 年 CHI 计算系统中的人为因素会议记录,第 1-21 页,2025 年。

## 41

[Source page 42]

陈茜,刘伟,刘宏章,陈诺,党宇凡,李家豪,程阳,陈伟泽,苏玉生,丛欣,等。 Chatdev:软件开发的通信代理。 计算语言学协会第 62 届年会论文集(第 1 卷:长论文),第 15174-15186 页,2024 年。

普里特维·拉贾塞卡兰。用于长期运行的应用程序开发的线束设计。人类工程博客,https://anthropic.com/engineering/harnes s-design-long-running-apps,2026。

格温多林·拉克。作为一名职业早期工程师,如何保持人工智能领先地位。 IEEE 频谱,2025。https://spectrum.ieee。 org/a i-effect-entry-level-jobs.

查尔斯·里斯和史蒂文·D·格里布尔。在现代浏览器架构中隔离 Web 程序。第四届 ACM 欧洲计算机系统会议论文集,第 2 19-232 页,2009 年。

拉维·S·桑德胡、爱德华·J·科因、哈尔·L·范斯坦和查尔斯·E·尤曼。基于角色的访问控制模型。计算机,29(2):38-47,2 002。

Timo Schick、Jane Dwivedi-Yu、Roberto Dessì、Roberta Raileanu、Maria Lomeli、Eric Hambro、Luke Zettlemoyer、Nicola Cancedda 和 Thomas Scialom。 Toolformer:语言模型可以自学使用工具。神经信息处理系统的进展,36:68539–68551, 2023。

埃里克·施伦茨和巴里·张。建立有效的代理人。人类研究,https://www.anthropic.com/research/building- effective-agents,20 24。

朱迪·汉文·沉和亚历克斯·塔姆金。人工智能如何影响技能形成。 arXiv 预印本 arXiv:2601.20245, 2026。

诺亚·辛恩、费德里科·卡萨诺、阿什温·戈皮纳特、卡蒂克·纳拉辛汉和姚舜宇。反射:具有言语强化学习的语言代理。神 经信息处理系统的进展,36:8634–8652,2023。

Leon Staufer、Kevin Feng、Kevin Wei、Luke Bailey、Yawen Duan、Mick Yang、A Pinar Ozisik、Stephen Casper 和 Noam Kolt。 2025 年人工智能代理指数:记录已部署的代理人工智能系统的技术和安全特性。 arXiv 预印本 arXiv:2602.17753, 2 026。

Peter Steinberger 和 OpenClaw 贡献者。 OpenClaw:个人人工智能助理。 https://github.com/openclaw/ openclaw,2026。开 源多通道人工智能助手网关。麻省理工学院许可证。

维多利亚·斯特雷 (Viktoria Stray)、埃利亚斯·戈德曼·布兰德茨埃格 (Elias Goldmann Brandtzæg)、维果·泰勒夫森·维维斯塔 德 (Viggo Tellefsen Wivestad)、阿斯特里·巴尔巴拉 (Astri Barbala) 和尼尔斯·布雷德·莫 (Nils Brede Moe)。有和没有 github c opilot 的开发人员生产力:纵向混合方法案例研究。 arXiv 预印本 arXiv:2509.20353, 2025。

隋一帆、赵涵、马锐、何志远、王浩、李建勋和杨雨清。边思考边行动:通过模式感知推测工具执行加速 llm 代理。 ar Xiv 预印本 arXiv:2603.18897, 2026。

孙伟伟、周旭辉、杜伟华、王星耀、Sean Welleck、Graham Neubig、Maarten Sap 和杨一鸣。培训积极主动且个性化的 ll m 代理。 arXiv 预印本 arXiv:2511.02208, 2025。

Linux 基金会。 Linux 基金会宣布成立代理人工智能基金会 (AAIF),以模型上下文协议 (MCP)、goose 和 AGENTS.md 等 新项目贡献为基础。 Linux 基金会新闻稿,2025 年。https://www.linuxfoundation.org/press/linux-foundation-announces-the-f ormation-of-the-agentic-ai-foundation。

Janelle Teng Wade、Lance Co Ting Keh、Talia Goldberg、David Cowan、Grace Ma、Bhavik Nagda、Brandon Nydick 和 Bar Weiner。 AI 基础设施路线图:2026 年的五个前沿。Bessemer Venture Partners,https://www.bvp。 com/atlas/ai-infrastruct-r oadmap- Five-frontiers-for-2026, 2026。

王冠志、谢雨琪、蒋云帆、Ajay Mandlekar、肖超伟、朱雨克、范林西和阿尼玛·阿南德库玛。 Voyager:具有大型语言模 型的开放式实体代理。 arXiv 预印本 arXiv:2305.16291, 2023。

王雷,马陈,冯雪阳,张泽宇,杨浩,张景森,陈志远,唐家凯,陈旭,林彦凯,等。基于大语言模型的自治代理的调 查。计算机科学前沿,18 (6):186345, 2024a。

王肖恩.代理工程。潜在空间,https://www.latent.space/p/agent,2025。

王星耀、李博轩、宋宇凡、Frank F Xu、唐相如、诸葛名臣、潘嘉怡、宋悦琪、李博文、Jaskirat Singh 等。 Openhands: 一个开放平台,供人工智能软件开发人员作为多面手代理。 arXiv 预印本 arXiv:2407.16741, 2024b。

佐拉·王志若、毛嘉媛、丹尼尔·弗里德和格雷厄姆·纽比格。代理工作流程内存。 arXiv 预印本 arXiv:2409.07429, 2024c。

## 42

[Source page 43]

翁丽莲.由法学硕士支持的自主代理。 https://lilianweng.github.io/posts/2023-06-23-agent/,2023 年。

迈克尔·伍德里奇。多代理系统简介。约翰·威利父子公司,2009 年。

吴青云,Gagan Bansal,张洁宇,吴怡然,李北斌,朱尔康,姜丽,张晓云,张少坤,刘家乐,等。 Autogen:通过多代 理对话启用下一代 llm 应用程序。第一届语言建模会议,2024 年。

肖清、胡欣兰、胡欣兰、马克·E·怀廷、阿温德·卡鲁纳卡兰、沉洪和曹汉城。人工智能并没有修复团队合作,但它改变了 协作文化:基于项目的软件开发组织的纵向研究(2023-2025)。 arXiv 预印本 arXiv:2509.10956, 2025。

徐斌.人工智能代理系统:架构、应用程序和评估。 arXiv 预印本 arXiv:2601.01743, 2026。

徐吴江,梁祖杰,梅凯,高航,谭俊涛,张永峰。 A-mem:llm 代理的代理内存。 arXiv 预印本 arXiv:2502.12110, 2025 。

John Yang、Carlos E Jimenez、Alexander Wettig、Kilian Lieret、Shunyu Yao、Karthik Narasimhan 和 Ofir Press。 Swe-agent :代理计算机接口支持自动化软件工程。神经信息处理系统的进展,37:50528–50652,2024 年。

姚舜宇、赵杰弗里、余殿、杜南、伊扎克·沙夫兰、卡蒂克·R·纳拉西姆汉和曹元。 React:在语言模型中协同推理和行动 。 2022 年第十一届学习表征国际会议。

Shunyu Yao、Noah Shinn、Pedram Razavi 和 Karthik Narasimhan。 τ -bench:现实世界中工具-代理-用户交互的基准。 arX iv 预印本 arXiv:2406.12045, 2024。

张启正、胡昌然、Shubhangi Upasani、马博远、洪峰路、Vamsidhar Kamanuru、Jay Rainton、吴晨、季萌萌、李汉辰等。 主体上下文工程:不断发展的上下文以实现自我改进的语言模型。 arXiv 预印本 arXiv:2510.04618, 2025a。

张泽宇、戴全宇、波晓河、马陈、李瑞、陈旭、朱杰明、董振华和温继荣。基于大型语言模型的智能体记忆机制的调查 。 ACM 信息系统汇刊,43(6):1–47,2025b。

Andy Zhou、Kai Yan、Michal Shlapentokh-Rothman、王浩瀚和王玉雄。语言代理树搜索将语言模型中的推理、行动和规 划统一起来。 arXiv 预印本 arXiv:2310.04406, 2023。

诸葛明臣、王文一、Louis Kirsch、Francesco Faccio、Dmitrii Khizbullin 和 Jürgen Schmidhuber。 Gptswarm:作为可优化 图的语言代理。第四十一届机器学习国际会议,2024 年。

## 43

[Source page 44]

## 附录

## 封装结构

本附录显示了 TypeScript 包的每个部分在运行时的作用。

A.1 目录到职责映射

该包(图 9)围绕 src/ 目录进行组织。表 7 列出了构成主要子系统的关键文件。

**表 7 按大致大小和运行时责任划分的关键文件。**

File Size Responsibility

main.tsx 804KB Entry point, mode dispatch, setup query.ts 68KB Core agent loop, 5 context shapers QueryEngine.ts 47KB SDK/headless conversation wrapper Tool.ts 30KB Tool interface, types, utilities history.ts 14KB Global prompt history mcp/client.ts Large MCP client (8+ transport vari-ants) compact.ts Large Compaction engine AgentTool.tsx Large Agent tool, subagent dispatch runAgent.ts Large 21-parameter agent lifecycle

tools/ 目录包含大约 42 个实现工具的子目录,以及相应的架构、描述、权限要求和执行逻辑。 Commands/ 目 录包含大约 86 个斜杠命令子目录。

关键服务目录包括 services/tools/(StreamingToolExecutor、toolOrchestration、toolExecution)、services/compa ct/(压缩引擎)和 services/mcp/(MCP 客户端和配置)。权限基础结构涵盖 utils/permissions/(规则评估、分 类器)、hooks/useCanUseTool.tsx(权限处理程序)、types/permissions.ts(模式定义)和 types/hooks.ts(事 件架构)。

结构上的怪癖:query.ts(文件)和 query/(目录)共存。该文件包含主查询循环;该目录包含用于循环配置 和上下文组装的辅助模块。

A.2 有条件的工具可用性

getAllBaseTools() 函数 (tools.ts) 根据模式、构建、环境和功能标志构建不同的工具集(表 8)。该模型在简单 模式下可能会看到少至 3 个工具(Bash、Read、Edit),或者在启用所有功能的完整内部构建中看到 40+ 工 具。

A.3 跨文件依赖关系

导入图包括以下依赖结构。 QueryEngine.ts 委托给 query.ts 轮流执行。 query.ts 从 services/tools/ (StreamingToo lExecutor, runTools) 和 services/compact/ (autoCompact, buildPostCompactMessages) 导入。 QueryEngine.ts 从 me mdir/ 导入以进行内存和提示组装。该代码明确避免了循环导入:提取 types/permissions.ts 来打破导入循环, 而 context.ts 中的 setCachedClaudeMdContent() 避免了权限/文件系统路径的循环。

44

[Source page 45]

**表 8 有条件的工具可用性类别。**

Category Examples

Always included AgentTool, BashTool, FileReadTool, FileEditTool, FileWriteTool, SkillTool, WebFetchTool, WebSearchTool

Environment GlobTool/GrepTool (unless embedded), ConfigTool (ant-only), PowerShellTool (Windows)

Feature flag TaskCreate/Get/Update/List (todoV2), EnterWorktreeTool (worktree), TeamTools (swarms), ToolSearchTool

Null-checked SuggestBackgroundPRTool, WebBrowserTool, RemoteTriggerTool, MonitorTool, SleepTool

## B 证据基础和方法

本附录描述了本研究的证据来源、分析程序和认识论限制。

B.1 证据基础和证据层

本文中的主张基于三个证据层次 :

• A 级(产品记录):来自官方 Anthropic 文档和工程出版物的声明。这些确定了产品意图,但可能不反 映内部实施。 • B 层(代码验证):引用提取的 TypeScript 代码库(v2.1.88,从公开可用的 npm 包提取中获得)中的 特定文件和函数的声明。这是最有力的证据层。 • C 层(重构):源自社区分析、OpenClaw 结构比较或代码模式推断的主张。这些都是用对冲语言来表 述的。

源语料库包含约 1,884 个文件,总计约 512K 行 TypeScript。 OpenClaw 用于校准而不是地面实况。

B.2 设计空间分析程序

通过检查每个子系统是否存在其他生产代理中存在替代设计的重复选择点来确定设计问题。 Claude Code 对 每个问题的答案都是通过特定的源文件和函数实现来追踪的(B 层证据)。从官方文档和创建者声明(A 层 )中确定了五价值框架(人类决策权、安全性和隐私、可靠执行、能力放大和上下文适应性),然后通过十 三个设计原则追溯到架构决策。长期能力保留被单独视为评估镜头而不是设计价值,因为它并未在架构或 A nthropic 规定的价值中突出地体现为设计驱动因素(第 2.4 节)。代币经济学作为一种横切约束,同时限制了 所有五个值,揭示了各个子系统选择如何在共享资源压力下相互作用。

B.3 限制

• 静态快照。分析反映了一个版本(v2.1.88)。功能标志(例如 TRANSCRIPT_CLASSIFIER、CONTEX T_COLLAPSE)创建构建时可变性;不同的构建目标可能会产生功能不同的应用程序。

• 逆向工程认识论。源代码揭示了实现的结构、控制流、依赖关系和功能门。它无法确认设计意图、启 用的生产标志、运行时普遍性或未发货的行为。

• 单系统分析。研究结果描述了 Claude Code 的设计空间,而不是编码代理的整个设计空间。概括是有限 度的。 • OpenClaw 快照。 OpenClaw 分析反映了特定的开发状态,可能并不代表其当前的功能。

45

[Source page 46]

## Source Structure (v2.1.88) Runtime Responsibility

Entry & Startup main.tsx Application entry point, mode dispatch, signal handlers replLauncher.tsx Interactive REPL composition (components + screens) entrypoints/ SDK & headless startup (coreTypes.ts, coreSchemas.ts) cli/ CLI argument handlers (agents, auth, mcp, plugins)

UI Layer components/, screens/ Terminal UI building blocks (ink framework), screen composition outputStyles/ System-prompt output style logic

Core Loop query.ts Agentic query loop (queryLoop AsyncGenerator), 5 shapers query/ Loop config helpers (context assembly is in context.ts) QueryEngine.ts Headless/SDK conversation wrapper (delegates to query.ts) context.ts Context assembly (getSystemContext, getUserContext)

Tools & Commands Tool.ts Tool interface and types (execution lives in services/tools/) tools/ 42 concrete tool implementations (Bash, Read, Edit, Agent, ...) services/tools/ Tool execution and orchestration (not registration) commands/ 86 slash command implementations

Safety & Permissions utils/permissions/ Deny-first rule evaluation, yoloClassifier (auto-mode) types/permissions.ts 7 permission mode definitions (5 external + auto + bubble) hooks/useCanUseTool.tsx Permission handler (coordinator, swarm, classifier, interactive) components/permissions/ Permission dialog UI (PermissionDialog.tsx, per-tool prompts)

Extensibility plugins/ Plugin loader, manifest validation, component registration skills/ Skill loader, SKILL.md frontmatter parsing, bundled skills utils/hooks.ts Hook registry, lifecycle dispatch across 27 event types types/hooks.ts + schemas/hooks.ts Hook schemas (Zod) + types (cmd/prompt/http/agent)

Context & Memory services/compact/ 5-layer compaction (budget, snip, micro, collapse, auto) memdir/ Auto memory loading, entry cap enforcement utils/claudemd.ts CLAUDE.md 4-level hierarchy, @include processing state/ Runtime application state

Persistence history.ts Global prompt history (history.jsonl, reverse-order reader) utils/sessionStorage.ts Per-session JSONL transcripts, sidechains, file-history

Services & Integration services/ MCP client (8+ transports), API adapters, LSP, analytics remote/ Remote execution backend support coordinator/ Multi-agent coordination mode, worker management

Additional Infrastructure bootstrap/, bridge/, constants/, server/ App init, WebSocket communication, API configuration ink/, keybindings/, vim/, buddy/, ... Terminal rendering, input handling, optional features

**图 9 提取的包结构映射到运行时职责。左栏:TypeScript 源目录和关键文件。右栏:推断的运行时角色。本附录代表重 建分析(C 级证据),而不是官方 Anthropic 文档。**

![图 9](articles/a48/images/a48-009.png)

## 46
