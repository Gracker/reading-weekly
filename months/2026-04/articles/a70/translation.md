# 构建能触达生产系统的 MCP 智能体

构建高效 MCP 集成的若干模式：服务器设计、带 CIMD 与 Vaults 的 OAuth、节省上下文的客户端，以及技能（skills）。此外还讨论了在把智能体接入你的系统时，MCP 与直接调用 API、CLI 相比各自适合什么场景。

智能体的用处，取决于它能触达哪些系统。团队在把智能体接入外部系统时，通常会收敛到三种做法——直接调用 API、CLI 和 MCP。这篇文章说明每一种适合在哪里、为什么生产环境的智能体往往最终落在 MCP 上，以及把这些集成做好的模式。

## 把智能体接入外部系统

我们大致看到三条把智能体接入外部系统的路径：直接调用 API、CLI 和 [MCP](https://claude.com/resources/articles/what-is-model-context-protocol)。每一种都有合理的适用场景，取决于你在构建什么。关键的区分点在于：智能体与服务之间有没有一个公共层，以及这个公共层能覆盖到多远。

### 直接调用 API

智能体直接调用你的 API——要么在代码执行沙箱里写代码发 HTTP 请求，要么通过一个通用的函数调用工具。大多数团队从这里起步，对一个智能体对接一个服务，或者数量不多、不需要跨智能体平台复用的集成来说，这没问题。

规模上去之后，挑战就来了。智能体与服务之间没有公共层，每一对「智能体–服务」都成了一份定制集成，各有各的鉴权处理、工具描述和边缘情况——这就是 M×N 集成问题。

### 命令行界面（CLI）

智能体在 shell 里运行你的命令行工具。这种方式快、轻量，而且可以依托已有的工具链。它在本地环境和沙箱容器里表现很好——只要有文件系统和 shell 就行。这提供了一个公共层，但很薄。

要触达移动端、Web 或不暴露容器的云托管平台时，CLI 会碰到硬性限制；而鉴权由 CLI 自己的机制处理——通常是磁盘上的一个凭据文件。它最适合本地环境里快速的、权限宽松的集成。

### 模型上下文协议（MCP）

MCP 以协议的形式提供这个公共层。智能体连接到一个暴露你系统能力的服务器，鉴权、发现和丰富的语义都是标准化的。一个远程服务器可以触达任何兼容的客户端（Claude、ChatGPT、Cursor、VS Code 等），在任何部署环境中都可以。

它需要多一点前期投入。回报是这份集成可以移植，并且提供了构建功能丰富的智能体集成所需的语义。

## 生产环境的智能体运行在云端

生产环境的智能体越来越多地运行在云端，这样才能扩展并持续运转。它们需要触达的系统也托管在云端：你的数据所在之处、工作被跟踪之处、你的基础设施运行之处。这些系统往往是远程的、在鉴权之后，正是 MCP 提供公共层的地方。

我们在采用率上已经看到了这一点。[MCP SDK](https://modelcontextprotocol.io/docs/sdk) 的月下载量最近突破了 3 亿次，而年初是 1 亿次，在企业部门和流行的智能体平台上都有很强的采用。每天有数百万人在 Claude 里使用 MCP，这个协议也是我们近期发布的许多功能的基础，包括 [Claude Cowork](https://claude.com/product/cowork)、[Claude Managed Agents](https://claude.com/blog/claude-managed-agents) 和 [Claude Code 中的 channels](https://code.claude.com/docs/en/channels)。

随着 MCP 继续支撑生产环境的智能体系统，我们分享一些把这些集成做好的模式：从构建高级服务器到节省上下文的客户端，以及技能在哪些地方可以补充这个协议。

## 构建高效的 MCP 服务器

我们的[目录](https://claude.ai/directory/connectors)里有 200 多个 MCP 服务器，每天有数百万人使用。通过与在该协议上构建的企业和开发者密切合作，我们总结出了一些决定智能体能否可靠使用某个服务器的设计模式。

### 构建远程服务器以获得最大触达范围

远程服务器是带给你分发能力的东西——它是唯一能在 Web、移动端和云托管智能体上运行的配置，也是所有主流客户端针对其优化的消费对象。构建远程服务器，让智能体无论在哪里运行都能使用你的系统。

### 围绕意图而非端点来组织工具

数量更少、描述良好的工具，始终胜过面面俱到的 API 镜像。不要把你的 API 一比一包进 MCP 服务器——要围绕意图来组织工具，让智能体几次调用就能完成一项任务，而不是把许多原语拼接起来。一个 create_issue_from_thread 工具，胜过 get_thread + parse_messages + create_issue + link_attachment。完整模式见 [writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)。

### 当接口面很大时，为代码编排而设计

如果你的服务需要数百个不同的操作，比如 Cloudflare、AWS 或 Kubernetes，按意图分组的工具集很可能覆盖不全。这时应该暴露一个接受代码的薄工具面：智能体写一段短脚本，你的服务器在沙箱里针对你的 API 运行它，只把结果返回。[Cloudflare 的 MCP 服务器](https://github.com/cloudflare/mcp)是参考范例——两个工具（search 和 execute）用大约 1K token 覆盖了约 2,500 个端点。

### 在有帮助的地方提供丰富的语义

[MCP Apps](https://modelcontextprotocol.io/extensions/apps/overview) 是第一个官方协议扩展，它让工具可以返回一个可交互的界面，比如图表、表单或仪表盘，全部内联渲染在聊天界面里。提供 MCP apps 的服务器，其采用率和留存率往往明显高于只返回文本的服务器。用它把你的产品 UI 在关键时刻摆到智能体或最终用户面前——该扩展在 Claude.ai、Claude Cowork 和许多其他顶级 AI 工具中都受支持。

[Elicitation](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation) 让你的服务器可以在工具调用中途暂停，向用户索取输入。[表单模式](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation#form-mode-elicitation-requests)发送一个简单的 schema，由客户端渲染成原生表单——用它来请求缺失的参数、确认破坏性操作，或消除选项的歧义。[URL 模式](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation#url-mode-elicitation-requests)把用户交给浏览器——用它来完成下游的 OAuth、收款，或收集任何绝不应经过 MCP 客户端的凭据。两者都让用户留在流程之中，而不是把他们打发到设置页。表单模式已被广泛支持；URL 模式在 Claude Code 中受支持，更多客户端正在跟进。

### 依托标准化的鉴权

标准化的鉴权让 MCP 对云托管的智能体来说切实可行。如果你的服务器要求 OAuth，最新的 [MCP 规范](https://modelcontextprotocol.io/specification/2025-11-25)支持用 [CIMD](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization#client-id-metadata-documents)（客户端元数据文档，Client ID Metadata Documents）做客户端注册——它给用户带来快速的首次鉴权流程，并大大减少出人意料的重新鉴权提示。这是我们推荐的鉴权方式，该能力已在 MCP SDK、Claude.ai 和 Claude Code 中支持，并且正在全行业被广泛采用。

用户授权之后，下一个问题是云托管的智能体在运行时如何持有并复用这些令牌。[Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) 中的 [Vaults](https://platform.claude.com/docs/en/managed-agents/vaults#mcp-oauth-credential) 解决了这一点：注册一次用户的 OAuth 令牌，在创建会话时按 ID 引用这个 vault，平台就会把正确的凭据注入到每个 MCP 连接里，并替你刷新——不需要自己构建密钥存储，也不用在每次调用时传递令牌。

## 让 MCP 客户端更省上下文

MCP 标准化了 AI 智能体（[*客户端*](https://modelcontextprotocol.io/docs/develop/build-client#python)）如何连接并使用它所需要的工具和数据源（[*服务器*](https://modelcontextprotocol.io/docs/develop/build-server)）。服务器安全地暴露一系列能力，客户端则负责编排它们并管理上下文。如果你在构建 MCP 客户端，可以用渐进式披露的模式让它更省上下文。

### 用工具搜索按需加载工具定义

[工具搜索](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)把所有工具加载进上下文的时机推迟，而不是一开始就全部加载。这让智能体可以在运行时搜索目录，在需要时把相关工具拉进来。在我们的[测试](https://www.anthropic.com/engineering/advanced-tool-use)中，工具搜索通常能把工具定义的 token 减少 85% 以上，同时保持很高的选择准确率。

![](articles/a70/images/a70-001.png)

用工具搜索减少上下文占用。来源：[advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use)

### 用程序化工具调用在代码中处理工具结果

[程序化工具调用](https://www.anthropic.com/engineering/code-execution-with-mcp)在代码执行沙箱里处理工具结果，而不是把原始结果直接返回给模型。这让智能体可以用代码跨多次调用进行循环、过滤和聚合，只有最终输出进入上下文。在我们的测试中，这在复杂的多步骤工作流上大约减少了 [37%](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling) 的 token 用量。

这些模式放在一起，可以跨多个服务器自然地组合：更精简的上下文、更少的往返、更快的响应。完整分析见 [*advanced tool use*](https://www.anthropic.com/engineering/advanced-tool-use)。

## 把 MCP 服务器与技能搭配使用

[技能与 MCP 是互补的](https://claude.com/blog/skills-explained)。MCP 让智能体能访问外部系统中的工具和数据，而技能教给智能体程序性知识——*如何*使用这些工具来完成真正的工作。最强大的智能体两者都用，而技能让 MCP 服务器能扩展到不止几个连接。组合它们有两种通用模式：

### 把技能和 MCP 服务器打包成插件

Claude 的[插件](https://code.claude.com/docs/en/plugins-reference#plugin-components-reference)是一种有用的抽象，让开发者能把技能、MCP 服务器、钩子、LSP 服务器和专门的子智能体打包成一种易于消费的分发方式。用这种方法是以最小摩擦统一多个上下文提供方的最佳途径。

把 MCP 服务器与技能组合起来，能让 Claude 的表现更接近某个领域的专家。通过 MCP 拿到工具，再给 Claude 技能来端到端地编排工作流。以我们为 Cowork 提供的[数据插件](https://claude.ai/directory/plugins/data%40knowledge-work-plugins)为例，它由 10 个技能和 8 个 MCP 服务器组成，覆盖 Snowflake、Databricks、BigQuery、Hex 等应用。

![](articles/a70/images/a70-002.png)

把技能与 MCP 组合起来。来源：[Extending Claude's capabilities with skills and MCP servers](https://claude.com/blog/extending-claude-capabilities-with-skills-mcp-servers)

### 从 MCP 服务器分发技能

越来越多的提供方会在发布 MCP 服务器的同时发布一个技能，这样智能体既拿到原始能力，也拿到一份关于如何用好它们的有主见的操作手册。[Canva](https://claude.com/connectors/atlassian)、[Notion](https://claude.com/connectors/notion)、[Sentry](https://claude.com/connectors/sentry) 等今天已在 Claude 中这样做了，在我们的 [Web 目录](https://claude.com/connectors)里，技能就列在它们的连接器旁边。

为了让这种搭配能移植到每一个客户端，MCP 社区正在积极开发一个[扩展](https://github.com/modelcontextprotocol/experimental-ext-skills)，用于直接从服务器分发技能。这样客户端就能自动继承相关的专业知识，并随它所依赖的 API 一起做版本管理。我们预计随着该扩展稳定下来，这种模式会被广泛采用。

## 会产生复利的那一层

我们开头讲了把智能体接入外部系统的三条路径。在实践中，成熟的集成会三者齐备：API 作为基础，CLI 面向本地优先的环境，MCP 面向云端的智能体。

随着生产环境的智能体迁往云端，MCP 成为关键的一层，也是会产生复利的一层。今天，一个远程服务器可以触达任何部署环境中的每一个兼容客户端，鉴权、交互和丰富的语义都由协议处理。随着更多客户端采用该规范、更多扩展落地，同一个服务器无需你发布任何新东西就会变得更强大。

在构建集成时，如果你的目标是让云端的生产智能体触达你的系统，那就构建一个 MCP 服务器，并用上面的模式把它做到出色。每一个构建在 MCP 之上的集成都会增强这个生态：需要独自解决的边缘情况更少，需要维护的定制集成更少。

### 致谢

感谢 Den Delimarsky、David Soria Parra、Henry Shi、Felix Rieseberg、Conor Kelly、Molly Vorwerck、Andy Schumeister、Kevin Garcia、Amie Rotherham、Matt Samuels、Angela Jiang、Katelyn Lesse、AJ Rebeiro 和 Jess Yan 对本文的贡献。
