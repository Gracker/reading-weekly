# Build Your Own Claw Empire: How OpenClaw (and Emerging Claws) Work Under the Hood!（中文翻译）


OpenClaw 在 84 天内获得了 200,000 个 GitHub Star，是有史以来增长最快的软件仓库。人们在旧游戏电脑上运行自主智能体，让它发布走红的 TikTok 内容、管理整个收件箱、控制智能家居。只要在 Telegram 上给智能体发条消息，就能完成这些事。

Andrej Karpathy（@karpathy）刚买了一台新 Mac mini，专门准备用周末折腾各种 claw。他说，Apple Store 的店员告诉他，这些机器卖得特别快，「大家都很困惑」。这就是我们现在所处的阶段：AI 领域最有名的一些人，也在利用周末在家搭建这些系统。

但有个问题：大多数 OpenClaw 用户并不知道它实际怎样运行。

如果你只想安装后直接使用，这没什么。可如果你想用它开发东西，甚至只是想弄明白智能体读取邮件、起草回复时，内部发生了什么，就需要看清它的架构。我想用一个循序渐进的故事来讲：从最简单的一次 LLM 工具调用，逐步搭建到在你的机器上全天候运行的完整自主智能体，避免一上来就堆满密密麻麻的规格。

这就是本文要做的事。我们会在概念上从零构建一个 AI 智能体，一次加上一块组件。沿途会看六个真实的开源仓库：它们实现着同样的核心思想，却采取不同的方案，代码规模从 500 行 TypeScript 到超过 400,000 行。

可以把它想成六种不同的车。它们都有发动机、车轮和转向系统，但其中有卡丁车、特斯拉，也有装甲车。底层构成相同，取舍却大不一样。

先从最小的基本单元开始。

## 第 1 步：基本单元——能做事的 LLM

无论多复杂，世界上所有 AI 智能体的起点都是同一件东西：一个能够调用工具的语言模型。

就是这样。LLM 收到消息，判断自己需要采取行动，不能只作回复，于是发起一次「工具调用」。大致就是：「运行这条 bash 命令」「读取这个文件」或「上网搜索这个内容」。工具执行后返回结果，LLM 再据此判断下一步该做什么。

![第 1 步：LLM 与工具调用](images/01.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

第 1 步：基本单元。每个智能体都从一个能做事的 LLM 开始。LLM（Claude、GPT 等）向工具（bash、读取、写入）发起工具调用，工具返回结果。整个过程就是：调用工具、得到结果、判断下一步。然后在此基础上一块一块搭建。

</details>

工具调用出现以前，LLM 就像高级的自动补全机器。它们能谈论怎样做事，却没法实际去做。工具调用改变了这一切，把聊天机器人变成了智能体。

我们稍后要看的几个仓库都使用了 Claude Agent SDK。它让这件事变得非常简单：你只要给出一条指令，例如「修复 auth.py 中的 bug」，剩下的由 SDK 处理。Claude 会读取文件，判断问题，修改代码，甚至运行测试。SDK 会管理完整的循环：推理、行动、观察、重复，直到任务完成。你无须自己构建这套循环，由 Claude 来完成。

这就是基本单元。其余的一切都建立在它之上。

## 第 2 步：加上耳朵和嘴——消息层

能调用工具的 LLM 很强大，但如果只能通过终端与它沟通，就发挥不了作用。你需要通过自己已经在用的平台，给它加上接收消息的「耳朵」和作出回复的「嘴」。

这时就需要渠道。

![第 2 步：消息渠道与消息总线](images/02.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

第 2 步：加上耳朵和嘴。智能体需要与外界沟通的方式。「人」是你；「智能体」包含渠道（Telegram）、消息总线、LLM 和工具。消息从你发往渠道，再进入总线；总线与 LLM 交换消息，LLM 调用工具，回复再返回给你。Telegram、WhatsApp、Discord 等平台的消息被路由给 LLM，由它推理并回复。

</details>

渠道是把智能体连接到消息平台的适配器，可以接 Telegram、WhatsApp、Discord、Slack 等平台。它把平台特有的消息转换成智能体理解的标准格式，再把智能体的回复转换为对应平台的输出。

这些仓库大多会在渠道和智能体之间插入消息总线：用一个简单的队列，把消息接收与智能体处理解耦。这很重要，因为你肯定不希望一次缓慢的 LLM 响应阻塞后续消息的接收。

消息流很简单：你的 Telegram 消息进入渠道适配器 → 转成标准格式，放入消息总线 → 智能体取出消息，进行推理，必要时调用工具 → 把回复放回总线 → 渠道适配器将回复发回 Telegram。

每个「claw」仓库都实现了这种模式。区别在于支持多少渠道，以及怎样管理路由。

## 第 3 步：智能体循环——持续运转的核心

智能体循环让智能体与聊天机器人区别开来。每次智能体收到消息，都会执行这套核心推理过程：

1. 从总线接收消息。

2. 推理该做什么，这一步会调用 LLM。

3. 执行决策，例如调用工具、运行命令。

4. 观察结果。

5. 判断：已经完成，还是需要再循环一次？

6. 完成后回复。

![第 3 步：接收、推理、行动、观察与完成判断](images/03.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

第 3 步：智能体循环。它让智能体能够自主行动，超出被动响应。1 接收 → 2 推理 → 3 行动 → 4 观察 → 判断完成了吗？未完成就返回推理，完成则进入 5 回复。它是每个智能体的核心。Nanobot 最多循环 20 次，NanoClaw 委托 Agent SDK 管理，OpenClaw 在完整 Gateway 编排器中运行循环。

</details>

这个循环让自主行动成为可能。没有它，就只有一个单次问答机器人。有了它，智能体能串起复杂的多步骤任务：读文件、找 bug、修复、跑测试、检查是否通过，再汇报结果。

不同仓库处理循环的方式不同。Nanobot 在 loop.py 中显式实现它，并设置最多 20 次迭代的硬上限，防止循环失控。NanoClaw 把它完全交给 Anthropic 的 Claude Agent SDK，由 SDK 在内部管理。OpenClaw 则把循环包在 Gateway 编排器里，协调不同会话中并发运行的多个循环。

循环也是安全最关键的位置。如果智能体陷入无限循环，例如提示注入让它不断执行 shell 命令，有没有迭代上限，就可能决定你遭遇的是「一点小麻烦」，还是「意外的 500 美元 API 账单」。

## 第 4 步：记忆加技能，成为真正有用的智能体

没有记忆的智能体会在会话之间忘掉一切。没有技能的智能体只能使用内置工具。两者都加上以后，系统才会真正让人觉得有用。

## 记忆

记忆让智能体在不同对话之间保留知识。在这些仓库的大多数实现中，记忆的形式简单得很：Markdown 文件。

- SOUL.md：智能体的身份、性格和硬性边界，例如「永远不要执行金融交易」。

- MEMORY.md：智能体学到的长期事实，例如「用户喜欢深色模式」「Postiz 的 API 密钥放在 .env 文件中」。

- HISTORY.md：对话日志和交互历史。

- USER.md：用户偏好和指令。

每次会话开始时，上下文构建器都会把这些文件注入 LLM 的上下文。这个组件会把记忆文件、对话历史和已启用的技能组装成完整提示词。

Markdown 记忆的妙处在于，人能读，也能直接编辑。用文本编辑器打开 SOUL.md，调整智能体的性格，变化立刻生效。无须数据库迁移，无须管理后台，只是一个文件。

## 技能

技能是让这些仓库保持精简的扩展机制。你可以用 SKILL.md 文件定义新能力，把使用特定工具、执行特定流程的方法写进 Markdown 指令文档，无须把所有可能的功能都塞进核心代码库。

想让智能体发 TikTok？写一个技能文件就行，无须开发 TikTok 模块。纯文本里写清：「需要的工具是 Postiz；流程是生成 6 张竖版幻灯片，在第 1 张叠加吸引人的开头文案，上传为 TikTok 草稿，再把配文发来审核。」智能体读完指令，理解并执行流程。@oliverhenry 的 OpenClaw 智能体「Larry」就是靠技能自动制作走红的 TikTok 内容，一周获得超过 500K 次观看。人们也是用技能把智能体接入 Gmail、GitHub、智能家居和钱包。

Claude Agent SDK 会自动从 .claude/skills/ 目录发现技能，在相关时把它们加载进上下文。模型自己会根据用户请求决定什么时候调用技能。

![第 4 步：记忆、技能和智能体核心](images/04.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

第 4 步：记忆加技能，组成真正的智能体。没有记忆就会忘记，没有技能就会受限。记忆：SOUL.md、MEMORY.md、HISTORY.md，持久保存后送入上下文构建器。智能体核心：智能体循环、上下文构建器。技能：SKILL.md、/add-telegram、/summarize。其他组件：MCP 工具、渠道、心跳和定时任务、沙箱。技能接入智能体循环，其余组件接入上下文构建器。这是完整蓝图，每个 claw 仓库有不同实现，值得比较的地方由此产生。

</details>

智能体循环、记忆、技能，这套架构是六个仓库共有的基础。接下来看看各自怎样实现。

## 六种 Claw：相同基础，不同取舍

![Claw 生态中的功能与代码规模](images/05.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

Claw 生态。从 500 行到 400k 行：相同基础，不同取舍。坐标轴为功能与代码规模，标注「精简、聚焦」和「更多功能、更多代码」。NanoClaw：500 行 TypeScript。Nanobot：4K 行 Python。PicoClaw：Go，内存不到 10MB。IronClaw：Rust，侧重安全。ZeroClaw：Rust，侧重 Trait。OpenClaw：400k 行 TypeScript，52 个以上模块。

</details>

这就是整体格局。六个仓库的代码规模从 500 行到超过 400,000 行，对什么最重要，各有自己的判断。我们逐个来看。

## NanoClaw：500 行代码加一个容器

仓库：github.com/qwibitai/nanoclaw
语言：TypeScript，约 500 行
消息平台：WhatsApp，通过 baileys 接入
模型：通过 Agent SDK 使用 Claude
理念：代码尽可能少，隔离尽可能强

NanoClaw 证明，用 500 行 TypeScript 就能构建一个功能完整的 AI 智能体，一个下午就能读懂。

整个架构用餐巾纸就能画下：WhatsApp（baileys）→ SQLite → 轮询循环 → 容器（Claude Agent SDK）→ 回复。全部就这些，由一个 Node.js 进程统一协调。

真正的创新在安全模型上。NanoClaw 为每个 WhatsApp 群组分配独立隔离的 Linux 容器，采用真正的操作系统级边界，超出了应用层权限检查的范围。在 macOS 上，它使用 Apple Container，也就是随 macOS Tahoe 提供的轻量虚拟机；在 Linux 上则使用 Docker。

![NanoClaw：按群组进行容器隔离](images/06.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

NanoClaw：容器隔离。500 行 TypeScript，每个群组一个 Linux 容器。宿主进程为 Node.js：WhatsApp → SQLite → 轮询循环，另有调度器和 IPC。轮询循环连接群组 A、B、C 的容器，各容器运行 Claude Agent SDK；A、B 容器还画有 CLAUDE.md 与工作区。每个群组对应隔离的操作系统容器，没有共享内存，智能体无法访问挂载目录以外的文件。

</details>

每个容器都有自己的文件系统、IPC 命名空间和进程空间。无论智能体代码里存在什么 bug 或提示注入，容器 A 中的智能体都无法访问容器 B 的文件。安全边界由操作系统承担，应用程序无须单独撑起这道边界。

这与依赖应用层权限检查的 OpenClaw 有根本区别；后者采用白名单、配对码和配置开关等机制。NanoClaw 的做法意味着，攻击面只有 500 行可审计的 TypeScript，加上操作系统容器运行时，没有更多东西。

代价是什么？NanoClaw 刻意做了明确取舍：只用一个 LLM（Claude）、一个平台（WhatsApp）、一个数据库（SQLite）、一类目标机器（Mac）。它舍弃通用性，选择简单。它的理念是，新模型每隔 3—6 个月就会出现，代码没有必要经受漫长时间的考验，更强的智能体会直接重写它。

技能通过 Claude Code 的技能系统工作。想添加 Telegram 支持？无须直接修改核心，只需在 .claude/skills/add-telegram/SKILL.md 放入一个技能文件，教 Claude Code 怎样改造这份安装。

@karpathy 专门谈过这一点。他说，NanoClaw 的可配置方式「让我有点震惊」：它完全不用配置文件，而用技能。/add-telegram 技能会指导 AI 智能体修改实际代码，把 Telegram 集成进来。他的结论是，新的做法是把仓库写得尽可能便于分叉，再用技能将它改造成任何需要的配置。没有混乱的配置，也没有庞大的 if-then-else 分支，只有用自然语言写成的指令，让智能体据此重塑代码库。

最适合：想确切理解智能体能做什么的人；非常重视安全隔离的人；想一次坐下来就审完整个智能体的人。

## Nanobot：MCP 优先的方案

仓库：github.com/HKUDS/nanobot
语言：Python，约 4,000 行
消息平台：Telegram、Discord、WhatsApp、Slack，以及另外 5 个平台
模型：Claude、GPT、DeepSeek、Gemini，以及另外 8 个提供商
理念：超轻量、MCP 优先、便于研究

Nanobot 来自香港大学的数据智能实验室，试图回答一个问题：构建功能完整、支持多平台的 AI 智能体，最少需要多少代码？

答案是约 4,000 行 Python，比 OpenClaw 少 99%。

![Nanobot：MCP 优先的架构](images/07.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

Nanobot：MCP 优先。4,000 行 Python，所有东西通过 MCP 工具接入。渠道含 Telegram、Discord、WhatsApp、Slack 和另外 5 个平台，经 asyncio 消息总线进入智能体核心。核心含 AgentLoop、ContextBuilder、SkillsLoader、MemoryStore。模型提供商示例为 Claude、GPT、DeepSeek。MCP 工具含网页搜索、文件系统、代码执行、图像生成及任意 MCP。其他模块为定时任务和心跳、会话、SOUL/USER.md。智能体只做轻量编排，主要能力来自接入的工具。

</details>

NanoClaw 把一切交给 Claude Agent SDK；Nanobot 则用清晰的分层架构，自行实现智能体编排。它有五个主要组件：

AgentLoop（loop.py）运行核心推理循环，最多迭代 20 次。ContextBuilder（context.py）从 SOUL.md、USER.md、记忆和技能中组装提示词。MessageBus（bus/queue.py）使用 asyncio 队列，实现非阻塞的发布订阅路由。SkillsLoader 管理两类技能：「始终加载」的技能，每次提示都包含全文；「按需加载」的技能，在激活前只包含摘要。MemoryStore 把对话转成可搜索的事实。

关键设计是 MCP 优先架构。Nanobot 只承担轻量编排，真正有意思的工作由接入的 MCP 工具完成。网页搜索、文件操作、图像生成、代码执行，都来自智能体启动时连接的外部 MCP 工具服务器。增加能力只需接入新 MCP 服务器，无须修改核心代码库。

模型提供商系统同样清晰。单一的 Provider Registry 把 LLM 调用路由到超过 12 个提供商中的任意一个。添加新提供商只需要两步，无须堆砌 if-elif 分支，也无须把逻辑散落各处。

性能也很出色：内存约 100MB，启动需要 0.8 秒，普通硬件就能运行。但更突出的还是开发体验。只有 4,000 行代码，有经验的开发者几天就能理解整个代码库，并有把握地开始修改。它既是产品，也是教学工具。

最适合：想深入理解智能体架构的开发者；需要清晰、易改造代码库的研究者；需要多平台消息能力、又不想承担 OpenClaw 体量的人。

## OpenClaw：完整平台

仓库：github.com/openclaw/openclaw
语言：TypeScript，约 400,000 行以上
消息平台：11 个以上，包括 WhatsApp、Telegram、Discord、Slack、Signal、iMessage、Matrix、Teams、Google Chat、Zalo、WebChat
模型：Claude、GPT、DeepSeek、Ollama、Mistral 等
理念：功能完整、面向生产、开箱即用

OpenClaw 是起点。Peter Steinberger（@steipete）创建了它，也由此带动了整个「claw」生态。超过 200,000 个 GitHub Star，ClawHub 上有超过 5,700 个社区技能，还有 macOS、iOS、Android 配套应用。它就像 AI 智能体中的特斯拉：功能全面、打磨完善，对怎样把事情做好有自己的明确主张。

![OpenClaw 的完整架构](images/08.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

OpenClaw：完整架构。超过 400,000 行 TypeScript、52 个以上模块，构成完整平台。11 个以上渠道，包括 WhatsApp、Telegram、Discord、Slack、Signal、iMessage、Matrix、Teams、Google Chat、WebChat 等，接入 WebSocket Gateway。Gateway 包含会话、RPC、路由器、配置、Canvas、控制界面，再连接智能体运行时中的 LLM 层、工具注册表、记忆、技能和沙箱。生态包括 ClawHub 的 5,700 个以上技能、macOS 应用、iOS 应用、Android 和浏览器。LLM 提供商示例为 Claude、OpenAI、DeepSeek、Ollama，另有 Tailscale 远程访问。

</details>

它采用三层的中心辐射式架构：

第 1 层：Gateway 是运行在 18789 端口的 WebSocket 服务器，相当于中枢神经系统。它管理会话、路由消息、协调渠道、提供 Web UI，并处理配置。Gateway 是唯一持有渠道会话的进程，其余组件都通过它连接。

第 2 层：渠道适配器连接各类消息平台。每个适配器独立运行，单个渠道故障不会让 Gateway 崩溃，同时会把消息规范化为统一格式。OpenClaw 内置支持 11 个以上渠道，架构还允许持续扩展。

第 3 层：Agent Runtime 执行 AI 循环，包括组装上下文、调用 LLM、执行工具调用、流式返回响应。同一个 Gateway 可以容纳多个智能体，并根据发送者 ID 进行多智能体路由。

技能生态是 OpenClaw 真正拉开差距的地方。ClawHub 上超过 5,700 个技能，让智能体几乎什么都能做：用 Gog 技能管理 Gmail 和日历，用 Summarize 技能总结网页和 PDF，自动处理 GitHub 工作流，生成图片，编辑 PDF，控制智能家居，跟踪加密资产组合。技能一条命令就能安装，无须修改核心代码。

记忆系统也很复杂：结合 BM25 全文搜索与向量嵌入进行混合检索，内容都保存在本地 Markdown 中。沙箱通过带网络隔离的 Docker 容器执行工具，远程访问通过 Tailscale 完成。

2026 年 2 月 14 日，Steinberger 宣布加入 OpenAI，并把项目交给开源基金会。由社区而非一个人治理，有望加强项目的长期独立性——至少希望如此。社区规模庞大、活跃，而且一直在开发。

代价是复杂性。52 个以上模块、超过 400,000 行 TypeScript，要全部理解可能需要数周乃至数月。启动约需 6 秒，内存约 1.5GB。Karpathy 说得很直接：对于把自己的私密数据和密钥交给这个 400K 行、靠 vibe coding 写成、又正在遭受大规模攻击的庞然大物，他「有点不放心」。他提到过暴露在公网的实例、远程代码执行漏洞、供应链投毒和注册表中的恶意技能。他的原话是：「完全是一片蛮荒之地，一场安全噩梦。」这并不等于否定 OpenClaw，只是在承认：系统如此庞大、迭代如此快、社区贡献如此多，就会产生巨大的攻击面。对许多人来说，这种取舍完全可以接受，因为他们需要完整产品，并不想把它当学习练习。

最适合：想要功能最完整、经过大量实际使用的 AI 智能体平台的人；重视庞大技能生态和社区支持的人；无须理解每行代码的人。

## IronClaw：用 Rust 编写，安全优先

仓库：github.com/nearai/ironclaw
语言：Rust
数据库：PostgreSQL + pgvector
理念：隐私优先、纵深防御、零信任

当安全研究者审视智能体生态、决定从头把安全做好时，就有了 IronClaw。还记得 Karpathy 对暴露实例、远程代码执行漏洞、供应链投毒的担忧吗？IronClaw 正面回应了这些问题。它从零用 Rust 重写，安全模型足以让最谨慎的系统管理员满意。

![IronClaw 完整架构](images/09.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

IronClaw：完整架构。Rust、纵深防御、PostgreSQL。运行时二进制文件为 3.4MB。Telegram、Discord、WhatsApp、WebChat 进入安全流水线：TLS 和 SSRF 防护、端点过滤器、凭据保险库、注入扫描器；通过安全检查后进入智能体核心，含循环、上下文、LLM 提供商路由器。工具调用进入 WASM 沙箱，执行网页工具、文件工具、MCP 工具服务器；高负载任务进入 Docker，限制 CPU、内存和时间。记忆存入 PostgreSQL 与 pgvector，BM25 和向量通过 RRF 融合。凭据存储采用 AES-256-GCM，22 种正则泄漏扫描模式采用 Aho-Corasick。二进制 3.4MB，启动不到 10ms，内存 7.8MB。

</details>

![IronClaw 的纵深防御](images/10.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

IronClaw：纵深防御。每层都是安全边界，以 Rust 编写，不走捷径。第 1 层：TLS 1.3、SSRF 防护、限流。第 2 层：端点白名单、提示注入检测。第 3 层：AES-256-GCM 凭据加密和泄漏检测。第 4 层：WASM 沙箱，运行工具 A、工具 B 和 MCP。第 5 层：Docker 隔离，执行高负载任务和文件操作。二进制 3.4MB，启动不到 10ms，内存 7.8MB。22 种泄漏检测模式采用 Aho-Corasick 扫描。凭据不向工具层暴露。

</details>

安全架构有五层，每层都是一道硬边界：

第 1 层：网络。采用 TLS 1.3 加密、SSRF 防护，并对每个工具限流。

第 2 层：请求过滤。采用端点白名单，把 HTTP 请求限制在明确批准的主机和路径内，同时检测提示注入模式、清理内容。

第 3 层：凭据管理。密钥用 AES-256-GCM 加密，在宿主边界注入，工具从不接触原始凭据。22 种正则模式结合 Aho-Corasick 优化，实时扫描所有请求和响应，检测凭据泄漏。

第 4 层：WASM 沙箱。不可信工具在隔离的 WebAssembly 容器中运行，采用基于能力的权限，没有默认访问整个系统的权力。

第 5 层：Docker 隔离。高负载任务在 Docker 容器中运行，按任务限制 CPU、内存和执行时间。

数字很醒目：二进制文件 3.4MB，启动不到 10ms，内存约 7.8MB。相比之下，OpenClaw 是 28MB 以上、6 秒启动、1.5GB 内存。Rust 的零成本抽象带来了 Node.js 无法匹敌的性能。

IronClaw 使用 PostgreSQL 和 pgvector 存储记忆，以倒数排名融合（Reciprocal Rank Fusion，RRF）实现混合检索，将全文 BM25 评分和向量相似度合并成一份排序结果。

最适合：高安全要求的环境；处理敏感数据的人；确实面临提示注入和数据外传威胁的生产部署；希望获得企业级安全能力的开源智能体用户。

## PicoClaw：10 美元硬件上的智能体

仓库：github.com/sipeed/picoclaw
语言：Go，95% 的代码由 AI 辅助启动构建
消息平台：Telegram、Discord、QQ、钉钉、LINE、微信
理念：以极低成本，尽可能在任何设备、任何地方运行

PicoClaw 提出一个大胆的问题：如果 AI 智能体能运行在一块 10 美元的硬件上呢？

![PicoClaw 的组件与目标硬件](images/11.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

PicoClaw：10 美元硬件上的智能体。Go 二进制，内存不到 10MB，适配多种架构。渠道为 Telegram、Discord、QQ、钉钉、LINE、微信，连接 Go 智能体核心：循环、上下文构建器、支持 7 个以上提供商的 LLM 路由器、工具执行器、Groq 上的 Whisper；95% 由 AI 编写。七个性格文件为 AGENTS.md、SOUL.md、USER.md、TOOLS.md、IDENTITY.md、HEARTBEAT.md、MEMORY.md。运行平台为 RISC-V、ARM、x86、树莓派、LicheeRV、旧手机。内存不到 10MB，启动不到 1 秒，处理器 0.6GHz。单个 Go 二进制，跨平台编译。支持在 Zeabur 一键部署。尚未到 v1.0，边缘优先，面向物联网。

</details>

PicoClaw 用 Go 编写，可以跨平台编译为单个二进制文件。它占用不到 10MB 内存，在 0.6GHz 处理器上启动不到一秒。它面向 RISC-V、ARM、x86 架构，可以运行在 LicheeRV-Nano、树莓派、旧手机或云服务器上。

更出人意料的是它的开发方式：95% 的代码由 AI 智能体编写。开发团队采用 AI 引导的构建方式，让智能体主导架构迁移和代码优化，人类提供反馈、纠正方向。智能体确实在帮助演进自己的代码。

它的性格系统由七个 Markdown 文件构成：AGENTS.md、SOUL.md、USER.md、TOOLS.md、IDENTITY.md、HEARTBEAT.md、MEMORY.md，定义智能体行为的方方面面。要改变性格，编辑文本文件就行，无须写代码。

代价是，PicoClaw 还没到 v1.0，仍有一些未解决的网络安全问题。它更像探索中的先行者，还算不上打磨成熟的产品。但对于边缘计算和物联网场景，例如在酒店每个房间的温控器上运行 AI 助手，它打开了重型框架根本无法进入的空间。

最适合：边缘计算和物联网部署；资源受限的环境；想在特殊硬件上试验 AI 智能体的人；喜欢探索的人。

## ZeroClaw：所有组件都可替换

仓库：github.com/zeroclaw-labs/zeroclaw
语言：Rust
数据库：SQLite，内嵌运行，没有外部依赖
理念：Trait 驱动架构，避免厂商锁定

ZeroClaw 的标语可以是：「如果不改代码，就能替换每一个组件呢？」

![ZeroClaw 的 Trait 驱动架构](images/12.jpg)

<details>
<summary>原图文字中译（编者补充）</summary>

ZeroClaw：所有组件都可替换。Rust，13 个 Trait，避免锁定。渠道 Trait 连接 Telegram、Discord、WhatsApp、Slack 和另外 4 个平台；智能体核心包含循环、上下文、安全、可观测性、工具等 Trait，共 13 个。模型提供商 Trait 包括 Claude、GPT、Ollama、DeepSeek 和另外 19 个。记忆 Trait 使用 SQLite 混合检索、BLOB 与 FTS5、BM25 与余弦相似度，无须外部数据库。可替换项包括模型提供商、记忆后端、渠道、安全策略、工具执行器、可观测性，全部通过配置完成，无须改代码。二进制 3.4MB，启动不到 10ms，内存不到 5MB，支持 22 个以上 LLM 提供商，避免厂商锁定。

</details>

ZeroClaw 用 Rust 构建，采用 Trait 驱动架构，定义了 13 个核心 Trait，也就是把每个子系统与具体实现解耦的抽象接口。Provider Trait 抽象 LLM 提供商，有超过 22 种实现；Channel Trait 规范化消息平台；Memory Trait 抽象存储后端；Tool Trait 支持插件执行，等等。

实际效果是：你能把 LLM 提供商从 Claude 换成本地 Ollama 模型，把记忆后端从 SQLite 改成 PostgreSQL，添加新的消息渠道，或实现自定义安全策略。这一切通过配置完成，无须修改代码。

记忆系统尤其值得一提。ZeroClaw 完全在 SQLite 内实现向量与关键词的混合搜索：嵌入存为 BLOB，使用余弦相似度；FTS5 虚拟表使用 BM25 评分；再以可配置权重合并结果。不需要 Pinecone、Weaviate 或外部向量数据库，所有东西都在本地的单个文件里运行。

性能与 IronClaw 相当：二进制文件 3.4MB，启动不到 10ms，运行时内存不到 5MB。

最适合：基础设施需求多样的团队；想先用一个 LLM 提供商、以后方便切换的人；需要运维灵活性的生产部署；不愿被厂商锁定的人。

## 横向对比：完整图景

下面从重要维度对比这六个项目：

![六个项目的完整对比表](images/13.png)

<details>
<summary>原图文字中译（编者补充）</summary>

| 维度 | NanoClaw | Nanobot | PicoClaw | IronClaw | ZeroClaw | OpenClaw |
|---|---|---|---|---|---|---|
| 语言 | TypeScript | Python | Go | Rust | Rust | TypeScript |
| 代码规模 | 约 500 行 | 约 4K 行 | 约 41K 行，95% 为 AI 编写 | 约 128K 行 | 约 144K 行 | 约 400K 行以上 |
| 启动 | 快 | 0.8 秒 | 不到 1 秒 | 不到 10ms | 不到 10ms | 约 6 秒 |
| 内存 | 低 | 约 100MB | 不到 10MB | 约 7.8MB | 不到 5MB | 约 1.5GB |
| 渠道 | WhatsApp | 9 个以上 | 6 个以上 | 4 个以上 | 8 个以上 | 11 个以上 |
| LLM 提供商 | Claude，使用 SDK | 12 个以上 | 7 个以上 | 6 个，另加 OpenAI 兼容接口 | 22 个以上 | 6 个以上 |
| 安全模型 | 操作系统容器 | 应用层 | 应用层 | WASM 加 Docker | 基于 Trait | 应用层加 Docker |
| 记忆系统 | CLAUDE.md | Markdown 加图结构 | Markdown | PostgreSQL + pgvector | SQLite 混合检索 | Markdown 加混合检索 |
| 技能 | Claude Code 技能 | Markdown SKILL.md | Markdown 配置 | MCP 加插件 | Trait 插件 | ClawHub，5,700 个以上 |
| 最适合 | 审计、安全 | 学习、研究 | 边缘计算、物联网 | 高安全场景 | 灵活性 | 全面用途 |

</details>

## 缺口与机会：还有什么没有做好

深入研究这六个仓库后，可以看到共同模式，也能看到缺口。生态在以下方面还需要改进：

1. 多智能体协作仍然初级

大多数仓库把智能体视作一个与单个用户对话的独立实体。但真实场景越来越需要智能体合作：研究智能体收集数据，写作智能体起草内容，编辑智能体负责润色。NanoClaw 通过 Agent SDK 支持「Agent Swarms」，OpenClaw 也有基本的多智能体路由，但还没人解决优雅的多智能体编排，以及共享状态和冲突解决问题。

机会：构建轻量的多智能体协调层，能跨任何「claw」仓库工作。

2. 测试支持薄弱

怎样测试 AI 智能体？当然可以给消息总线写单元测试，但怎样检查它能否正确处理提示注入？怎样确认它解析含糊邮件时不会幻觉？API 宕机时能否平稳降级？这类测试框架几乎还不存在。

机会：构建覆盖安全、可靠性和正确性场景的智能体测试框架。可以把它想成面向智能体行为的 Playwright。

3. 可观测性与调试往往事后才考虑

智能体凌晨 3 点做了件奇怪的事，你该怎样查原因？虽然有会话日志，却没有相当于应用性能监控（APM）的智能体工具，没有跨工具调用的追踪，也没有显示推理模式的仪表盘。ZeroClaw 内置了可观测性 Trait，但整个生态基本仍在摸黑运行。

机会：构建智能体可观测性技术栈，从收到消息到发出回复，追踪完整推理链，并记录工具调用延迟、Token 用量和决策质量指标。

4. 技能质量与安全验证

OpenClaw 的 ClawHub 有超过 5,700 个技能，但检查技能是否安全仍主要靠人工。KoiSecurity 的 Clawdex 扫描器有所帮助，不过生态需要大规模自动审计技能，包括静态分析、沙箱执行测试和信誉评分。

机会：构建自动化技能安全流水线，让每个技能进入注册表前都经过安全检查。

5. 非开发者的入门路径

安装这些仓库仍然要求熟悉命令行。从「有兴趣的非开发者」到「让智能体跑起来」，距离太远。PicoClaw 在 Zeabur 上的一键部署朝正确方向迈了一步，但生态需要真正无代码的路径。

机会：为轻量 claw 提供托管服务，可以把它想成「智能体的 Vercel」。

6. 跨 Claw 的技能可移植性

为 OpenClaw 编写的技能不能直接用于 Nanobot，NanoClaw 的 Claude Code 技能也无法转移到 IronClaw。每个仓库都有自己的技能格式和发现机制。MCP 协议规范了工具，但技能把指令、工具和上下文组合起来，这个更高层的概念还没有标准化。

机会：制定适用于所有「claw」实现的通用技能格式规范，成为智能体技能领域的 OCI（Open Container Initiative，开放容器倡议）。理论上，它应属于 agentskills.io 标准的一部分，并能在所有「claw」中工作。

7. 语音与多模态交互

大多数仓库专注于文本消息。PicoClaw 通过 Groq 上的 Whisper 转写 Telegram 语音消息，OpenClaw 的 macOS 应用也有语音唤醒，但生态还没有认真解决摄像头输入、屏幕共享或实时语音对话。模型变得多模态，智能体也需要跟上。

机会：构建共享的语音和视觉适配层，能与任何 claw 仓库的渠道系统协作。

8. 离线与本地优先 AI

目前，这些仓库都需要通过 API 访问云端 LLM 提供商，使用 Ollama 或 vLLM 运行本地模型的情况除外。真正的本地优先运行，包括在消费级硬件上运行能力足够的本地模型，仍是待实现的目标。PicoClaw 面向边缘设备，ZeroClaw 的记忆只依赖 SQLite，两者最接近这个目标，但模型本身仍是瓶颈。

机会：紧密集成蒸馏、量化后的模型，针对特定智能体任务优化，避免只以通用聊天为目标。

## 从哪里开始

读到这里，你大概已经想实际试一试。

我建议按下面的路径选择：

如果你是靠读代码学习的开发者，从 NanoClaw 开始，一个下午就能理解全貌。接着读 Nanobot 源码，看看多提供商、多渠道架构怎样工作。从 NanoClaw 到 Nanobot 再到 OpenClaw，概念上的过渡很平滑。

如果你今天就想用上一个智能体，安装 OpenClaw。它的生态很大，社区活跃，技能库让你无须写代码就能增加能力。

如果安全要求不能妥协，选 IronClaw。WASM 与 Docker 双重沙箱，加上凭据注入，是这个生态中最严格的安全架构。

如果要部署到特殊硬件，选 PicoClaw。别的项目还无法在 10 美元、不到 10MB 内存的硬件上运行真正的智能体。

如果想要最大的灵活性，选 ZeroClaw。Trait 驱动架构让你能从一套配置起步，随着需要演进，无须重写代码。

这个生态的妙处是，理解其中任何一个仓库，都能学到所有项目背后的模式：智能体循环、消息总线、渠道适配器、用 Markdown 保存记忆、用技能进行扩展。这些思想反复出现，只是实现不同。

学会一次模式，就能用其中任何一个项目来构建。

## 更大的图景

我们正处在 AI 智能体「寒武纪大爆发」的早期。Karpathy 的概括很好：正如 LLM 智能体是在 LLM 之上增加的新一层，claw 又是在 LLM 智能体之上增加的新一层，把编排、调度、上下文、工具调用和持久化推进了一步。OpenClaw 验证了这个概念，轻量替代方案则代表生态正在成熟。

社区的回应直接对应真实需求：我需要理解智能体在做什么（NanoClaw）；我需要它在便宜硬件上运行（PicoClaw）；我需要足以用于生产的安全性（IronClaw）；我需要足够灵活，适应自己特殊的基础设施（ZeroClaw）。

Peter Steinberger 建起了大教堂，社区正在搭建集市。

Karpathy 还有一段话，道出了为什么这次与过去的 AI 热潮感觉不同。他谈到，桌上摆着一台实体设备，里面「住着一个个人数字家养小精灵的幽灵」，这件事很吸引人。它有别于云服务或浏览器标签页里的聊天机器人：它就在家中，知道你的偏好，帮你跑腿，随着时间推移越来越好。这就是这些仓库共同追求的愿景。

我们才刚起步。仓库演进很快，每周发版，每天出现新技能，架构实验不断探索边界。如果你对 AI 智能体的兴趣超出了追逐流行词，现在正适合深入研究、理解模式、动手构建。

智能体循环正等着你的第一条消息。

对其中某个仓库有疑问？发现了我遗漏的缺口？正在「claw」生态里开发东西？欢迎告诉我，我很想听听你正在做什么。

本文提到的仓库：

- OpenClaw：最初的完整功能平台。

- NanoClaw：500 行代码，容器隔离。

- Nanobot：4K 行代码，MCP 优先，便于研究。

- IronClaw：Rust，安全优先。

- PicoClaw：Go，能在 10 美元硬件上运行。

- ZeroClaw：Rust，Trait 驱动的灵活架构。
