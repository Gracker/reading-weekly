# 文件系统就是新数据库：我如何为 AI 智能体搭建个人操作系统



每次和 AI 对话，开头都一样。你解释自己是谁，解释正在做什么，粘贴自己的文风指南，重新描述目标。昨天、前天、大前天说过的上下文，今天又得说一遍。聊到 40 分钟时，模型忘了你的口吻，开始写得像新闻通稿。

我受够了，于是做了一套系统来解决这个问题。

我叫它 Personal Brain OS。这是一个住在 Git 仓库里的、基于文件的个人操作系统。克隆仓库，用 Cursor 或 Claude Code 打开，AI 助手就有了全部资料：我的口吻、个人品牌、目标、联系人、内容流水线、研究和失败经历。不需要数据库、API 密钥或构建步骤。只有 80 多个 Markdown、YAML 和 JSONL 文件，人和语言模型都能直接阅读。

我会分享完整架构、设计取舍和踩过的坑，让你搭出自己的版本。你不必复制我的系统，应该做适合自己的那套。具体模块、文件 schema 和技能定义会随工作不同而变化，但这些模式可以借用。为 AI 智能体组织信息的原则具有通用性。选用合适的部分，忽略不合适的部分，做出能让 AI 真正派上用场、而不只是泛泛帮忙的东西。

下面讲我怎么搭建、这些架构决策为什么重要，以及我吃过亏才学到什么。

## 1）核心问题：上下文，而不只是提示词

大多数人觉得 AI 助手的瓶颈在提示词：提示词写好一点，回答就好一点。对单次交互和生产环境中的智能体提示词来说，这话成立。但如果你希望 AI 在几周、几个月里，跨几十项任务按你的方式做事，这个思路就不够用了。

注意力预算：语言模型的上下文窗口有限，而且窗口里各个位置的效果并不相同。把所有已知信息都塞进系统提示词，既浪费，也会实际降低表现。每增加一个 token，都在争夺模型的注意力。

![原图](images/01.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张个人 AI 上下文工程示意图：说明 token（词元）所处的位置会影响被回忆的概率，并对比“全部加载”和“只加载任务相关内容”。
> - **BRAINOS**：品牌名称。
> - **CONTEXT ENGINEERING FOR PERSONAL AI**：面向个人 AI 的上下文工程。
> - **TOKEN POSITION DETERMINES RECALL PROBABILITY**：词元位置决定回忆概率。
> 传送带按以下顺序展示上下文位置：
> 1. **START**：开始。
> - **CRITICAL INSTRUCTIONS**：关键指令。
> - **VOICE RULES**：表达风格规则；纸张上重复该文字。
> - **ROUTING**：路由。
> - **GUARDRAIL CONSTRAINTS**：防护约束。
> 2. **MIDDLE**：中间。
> - **BURIED CONTEXT**：被埋没的上下文；在图中重复出现。
> - **COMPETING TOKENS**：相互竞争的词元。
> - **LOST-IN-MIDDLE ZONE**：中间信息易丢失区域。
> 3. **END**：末尾。
> - **RECENT QUERY**：最近的查询；纸张上重复该文字。
> - **LATEST CONTEXT**：最新上下文；纸张上重复该文字。
> 蓝色曲线在开头较高、中间下降、末尾回升；未标注坐标刻度或具体概率数值。
> - 蓝色叉号对应：
> - **80+**。
> - **5,000 TOKENS — EVERYTHING LOADED**：5,000 个词元——全部内容均加载。
> - 蓝色勾号对应：
> - **5–8**。
> - **650 TOKENS — TASK-RELEVANT ONLY**：650 个词元——仅限任务相关内容。
> - “80+”与“5–8”旁未明确标注单位，不作推定。


我们的大脑也类似。开会前有人给你讲了 15 分钟背景，你会记得开头和结尾，中间则模糊了。语言模型也有同样的 U 形注意力曲线，只是它的情况可以用数学方法测量。token 所在的位置会影响回忆出信息的概率。新模型在这方面有所改善，但你仍可能让模型分心，没法专注于最重要的内容。理解这一点，就会改变你为 AI 系统设计信息架构的方式。

我没有写一份巨大的系统提示词，而是把 Personal OS 拆成了 11 个相互隔离的模块。让 AI 写博客时，它加载我的口吻指南和品牌文件；让它准备会议时，它加载联系人数据库和交往历史。做内容任务时，模型看不到人脉数据；准备会议时，也看不到内容模板。

渐进式披露（Progressive Disclosure）：这是让整套系统运作起来的架构模式。系统不一次加载全部 80 多个文件，而是分为三级。第一级是始终加载的轻量路由文件，告诉 AI 哪个模块相关。第二级是模块专属指令，仅在需要该模块时加载。第三级才是实际数据，包括 JSONL 日志、YAML 配置和研究文档，只有任务需要时才加载。

这和专家的工作方式相似。三级形成一个漏斗：先做大范围路由，再进入模块上下文，最后获取具体数据。每一步，模型拿到的都恰好是所需信息，不多不少。

![原图](images/02.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张个人 AI 的上下文工程示意图：将上下文分为三级，按需逐层加载，以减少 token（词元）消耗；图中强调，访问任意信息最多经过两次跳转。
> - **BrainOS**：名称。
> - **CONTEXT ENGINEERING FOR PERSONAL AI**：面向个人 AI 的上下文工程。
> - **THREE LEVELS OF CONTEXT LOADING**：三级上下文加载。
> - **MAXIMUM TWO HOPS TO ANY PIECE OF INFORMATION**：到达任意一条信息最多两次跳转。
> L1: ROUTER（第一级：路由器）
> - 文件：`SKILL.md`（技能说明文件）。
> - **~50 TOKENS**：约 50 个词元。
> L2: MODULE INSTRUCTIONS（第二级：模块指令）
> 可见文件标签：
> - `CONTENT.md`：内容。
> - `NETWORK.md`：关系网络。
> - `OPERATIONS.md`：运营／操作。
> - `IDENTITY.md`：身份。
> - **80–200 TOKENS EACH**：每个模块 80—200 个词元。
> L3: DATA FILES（第三级：数据文件）
> 可辨认的文件标签：
> - `posts.jsonl`：帖子数据。
> - `contacts.jsonl`：联系人数据。
> - `decisions.jsonl`：决策记录。
> - `bookmarks.jsonl`：书签数据。
> - `tone-of-voice.md`：语气风格说明。
> - `ideas.jsonl`：想法记录。
> 右侧另有一处倾斜的小字文件标签，无法可靠辨清，不猜写。
> **AS NEEDED**：按需加载。
> **EXAMPLE TRACE —（示例追踪）**
> **Query: Write a post about context engineering**  
> 请求：写一篇关于上下文工程的帖子。
> 1. **L1 → SKILL.md routes to content 50 tokens**  
> 第一级：`SKILL.md` 将请求路由到内容模块，50 个词元。
> 2. **L2 → brand/ module loads 200 tokens**  
> 第二级：加载 `brand/`（品牌）模块，200 个词元。  
> 注：这里按示例框原文转写，与上一步的 “content” 表述不同。
> 3. **L3 → scan posts.jsonl 150 tokens**  
> 第三级：扫描 `posts.jsonl`，150 个词元。
> - **Total: 650 tokens**：总计 650 个词元。  
> 注：图中标出的三步数值相加为 400，与所写总计不一致。
> - **Without progressive disclosure: 5,000 tokens**：不采用渐进式披露时，需 5,000 个词元。
> 三层平台、文件图标和方块用于表示层级与数据；绿色文件及箭头突出一条按需加载路径。背景网格和示例框后的叠层线条属于装饰。


我的路由文件是 `SKILL.md`，它会告诉智能体「这是内容任务，加载品牌模块」，或「这是人脉任务，加载联系人」。模块指令文件（`CONTENT.md`、`OPERATIONS.md`、`NETWORK.md`）各有 40—100 行，包含文件清单、工作流顺序，以及规定该领域行为规则的 `<instructions>` 块。数据文件最后加载，而且只在需要时加载。AI 逐行读取 JSONL 联系人记录，不解析整个文件。总共三级，最多跳转两次就能找到任何一条信息。

智能体指令层级：我建立了三层指令，分别约束 AI 在不同层级的行为。仓库层的 `CLAUDE.md` 是入门文档，每个 AI 工具先读它，获得完整项目地图。大脑层的 `AGENT.md` 包含七条核心规则，以及把常见请求映射到确切操作顺序的决策表。模块层则由各目录自己的指令文件，规定特定领域的行为约束。

![原图](images/03.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张 **BRAINOS（品牌名）个人 AI 上下文工程示意图**，用三层架构展示不同作用范围的行为规则，强调规则之间不冲突。
> 标题与核心说明
> - **BRAINOS**
> - **CONTEXT ENGINEERING FOR PERSONAL AI**  
> 面向个人 AI 的上下文工程。
> - **SCOPED BEHAVIORAL RULES / ACROSS THREE INSTRUCTION LAYERS / NO RULE CONFLICTS**  
> 在三个指令层中按作用范围设置行为规则；规则不冲突。
> 第一层：仓库级
> - **REPOSITORY LEVEL**：仓库级。
> - **CLAUDE.MD**：文件名。
> - **SCOPE: ALL TASKS, ALL MODULES**：适用于所有任务、所有模块。
> 上方标签：
> - **FULL PROJECT MAP**：完整项目地图。
> - **SETUP COMMANDS**：设置命令。
> - **CONVENTIONS**：约定。
> - **MODEL TABLE**：模型表。
> - 另一个蓝色标签字母不清，无法可靠转写。
> 第二层：大脑级
> - **BRAIN LEVEL**：大脑级。
> - **AGENT.MD**：文件名。
> - **SCOPE: ALL BRAIN TASKS**：适用于所有大脑任务。
> 本层规则或表格标签：
> - **DECISION TABLE**：决策表，图中出现两处。
> - **7 CORE RULES**：7 条核心规则。
> - **APP TOOLS TABLE**：应用工具表。
> - **GOLDEN CHECKLIST**：黄金检查清单。
> - **MCP TOOLS TABLE**：MCP 工具表。
> 第三层：模块级
> - **MODULE LEVEL**：模块级。
> - **SCOPE ONLY WHEN AGENT ENTERS MODULE**：仅当智能体进入模块时适用。
> 可辨认的文件名：
> - **CONTENT.MD**
> - **CONTACT.MD**
> - **OPERATIONS.MD**
> - **NETWORK.MD**
> - **KNOWLEDGE.MD**
> 其中 **CONTENT.MD** 在本层重复出现。文件名中的普通词义分别为“内容、联系人、运营／操作、网络、知识”；“.MD”为文件扩展名。
> - **DESIGN PRINCIPLE:**  
> 设计原则：
> - **USER SAYS “SEND EMAIL TO X”**  
> 用户说：“向 X 发送电子邮件。”
> - **→ 1. LOOK UP HUBSPOT**  
> → 1. 查询 HubSpot。
> - **→ 2. VERIFY EMAIL**  
> → 2. 核实电子邮件地址。
> - **→ 3. SEND VIA GMAIL**  
> → 3. 通过 Gmail 发送。
> - **DECISION TABLE, NOT PROSE.**  
> 使用决策表，而非散文式描述。
> - **UPDATE ONE MODULE WITHOUT REGRESSING IN ANOTHER.**  
> 更新一个模块，而不使另一个模块发生功能退化。
> 三层架子、文件、表格、工具及锁形图标用于说明层级、规则与模块；背景网格属于装饰。文件内部细小文字不可可靠辨认，不补写。


这解决了大型 AI 项目常见的「指令冲突」问题。如果所有内容都放在一份系统提示词里，规则就会相互矛盾。内容创作指令可能与人脉维护指令冲突。把规则的作用范围限定在各自领域，可以消除冲突，给智能体清楚且互不重叠的指引。这种层级还意味着，更新某个模块的规则时，不必担心另一个模块的行为发生回归。

![原图](images/04.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张 **BrainOS（大脑操作系统）**的个人 AI 上下文组织示意图，展示如何把不同类型的资料分成独立模块，按任务需要提供给中央 **AGENT（智能体）**。
> **标题与副标题**
> - BrainOS（大脑操作系统）
> - CONTEXT ENGINEERING FOR PERSONAL AI（面向个人 AI 的上下文工程）
> **核心说明**
> - 11 ISOLATED MODULES（11 个彼此隔离的模块）
> - EACH IS SELF-CONTAINED CONTEXT（每个模块都是自包含的上下文）
> - ONLY LOAD WHAT THE TASK REQUIRES（仅加载任务所需的内容）
> **周围模块与内容**
> - **IDENTITY/（身份）**  
> BIO · VOICE · VALUES（个人简介、表达风格、价值观）  
> TONE-OF-VOICE · ANTI-PATTERNS（语气风格、反面模式）  
> 纸张上另有 BRAND/（品牌）字样。
> - **CONTENT（内容）**  
> IDEAS · POSTS · DRAFTS · TEMPLATES（想法、帖子、草稿、模板）  
> 纸张上另有 PERSONAL（个人）字样。
> - **AUDIENCE PROFILES（受众画像）**
> - **KNOWLEDGE/（知识）**  
> BOOKMARKS · RESEARCH · LEARNING（书签、研究、学习）
> - **OPERATIONS/（运营／运作）**  
> GOALS · TODOS · METRICS · RHYTHMS（目标、待办事项、指标、节奏）
> - **MEMORY/（记忆）**  
> EXPERIENCES · DECISIONS · FAILURES（经历、决策、失败）  
> 卡片中可见 WHO、WHY、HOW（谁、为什么、如何）。
> - **NETWORK/（人际网络）**  
> CONTACTS · INTERACTIONS · CIRCLES（联系人、互动、圈层）
> - **VENTURES/（创业项目）**  
> STARTUP IDEAS（创业想法）
> - **AGENTS/（智能体）**  
> AUTOMATION SCRIPTS（自动化脚本）
> - **MCPS/（MCP）**  
> EXTERNAL TOOL DOCS（外部工具文档）
> **中央与连接线文字**
> - AGENT（智能体）
> - 中央小方块上可见重复的 SKILL.md、AGENT.md 文件名字样，部分方向倒置或较小。
> - CONTENT PILLARS（内容支柱）
> - BOOKMARKS → IDEAS（书签 → 想法）
> - JUDGMENT INFORMS ALL（判断为所有部分提供指导）
> - MEETING PREP（会议准备）
> - 图中没有编号操作步骤，主要表达模块化组织及关联。
> - 明示数量：**11 个独立模块**。
> - 明示限定：**每个模块自包含；只加载任务所需内容**。


我的 `AGENT.md` 是一张决策表。AI 读到「用户说：给 Z 发邮件」，马上就能看到：

1. 第一步，在 HubSpot 查找联系人。
2. 第二步，核对邮箱地址。
3. 第三步，通过 Gmail 发送。

`OPERATIONS.md` 这样的模块级文件定义优先级：P0 今天做，P1 本周做，P2 本月做，P3 放入待办池，让智能体始终按同一套标准分拣任务。智能体遵循我使用的优先级体系，因为这套体系被明确写下来了，而不只是隐含在我的习惯里。

## 2）把文件系统用作记忆

我做过的一个最反直觉的决定是：不用数据库，不用向量存储。除了 Cursor 或 Claude Code 自带的功能，也不用其他检索系统。只有磁盘上的文件，由 Git 管理版本。

![原图](images/05.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张“BRAINOS”文件式记忆架构示意图，说明如何用 JSONL、YAML、Markdown 和 Git 仓库组织 AI 智能体的信息；没有展示具体操作步骤。
> **BRAINOS**（名称）  
> **THE FILE SYSTEM AS MEMORY**（将文件系统用作记忆）
> **NO DATABASE. NO VECTOR STORE. EVERY FORMAT CHOSEN FOR HOW AI AGENTS PROCESS INFORMATION.**  
> 不使用数据库，不使用向量存储。每种格式都根据 AI 智能体处理信息的方式来选择。
> 1. JSONL — STRUCTURED LOGS
> **JSONL——结构化日志**
> 特性：
> - **APPEND-ONLY**：仅追加
> - **STREAM-FRIENDLY**：适合流式处理
> - **SCHEMA IN LINE 1**：第 1 行包含模式定义
> 内容：
> - **posts · contacts**：帖子、联系人
> - **interactions**：交互
> - **ideas · metrics**：想法、指标
> - **decisions · failures**：决策、失败记录
> - **11 FILES**：11 个文件
> 2. YAML — CONFIGURATION
> **YAML——配置**
> 特性：
> - **HIERARCHICAL**：层级式
> - **COMMENTS**：支持注释
> - **HUMAN-READABLE**：便于人类阅读
> 内容：
> - **goals · values**：目标、价值观
> - **learning**：学习
> - **circles**：圈子
> - **rhythms · heuristics**：节奏、启发式规则
> - **6 FILES**：6 个文件
> 3. MARKDOWN — NARRATIVE
> **Markdown——叙述性内容**
> 特性：
> - **LLMS READ NATIVELY**：大语言模型可原生阅读
> - **UNIVERSAL RENDERING**：通用渲染
> - **CLEAN DIFFS**：清晰的差异对比
> 内容：
> - **voice · research**：表达风格、研究
> - **bios · drafts**：简介、草稿
> - **templates · todos**：模板、待办事项
> - **50+ FILES**：50 个以上文件
> 右侧关联工具：
> - **CURSOR**：Cursor（工具名）
> - **GITHUB**：GitHub（平台名）
> - **BROWSER**：浏览器
> 4. 仓库
> **GIT REPOSITORY**：Git 仓库
> 5. 底部关键规则
> **CRITICAL RULE: JSONL FILES ARE APPEND-ONLY. MARK ENTRIES AS ARCHIVED. NEVER DELETE. 3 MONTHS OF DATA LOST WHEN AN AGENT REWROTE POSTS.JSONL.**
> **关键规则：JSONL 文件只能追加。将条目标记为已归档，绝不删除。某个智能体重写 POSTS.JSONL 时，导致 3 个月的数据丢失。**
> 纸张、文件夹、文档卡片、立方体及连线用于表现文件分类与关联；红色叉号强调禁止删除。背景网格为装饰，文档上的短线用于示意正文，不是可转写文字。


格式与功能的对应：系统中的每种文件格式，都根据 AI 智能体处理信息的方式作了具体选择。日志用 JSONL，因为它的设计适合只追加和流式读取，智能体可以逐行读取，不用解析整个文件，而且每一行都是独立、有效的 JSON。配置用 YAML，因为它能清晰表达层级数据、支持注释，人和机器都容易读，也没有 JSON 括号带来的视觉干扰。叙述性内容用 Markdown，因为大语言模型可以直接读，各处都能渲染，在 Git 里也能生成清楚的差异。

JSONL 的只追加方式能避免一类错误：智能体不小心覆盖历史数据。我见过 JSON 文件出这种问题：智能体重写整个文件，三个月的联系人历史就丢了。采用 JSONL 时，智能体只能增加行。删除通过将条目标记为 `"status": "archived"` 来完成，这样就能保留完整历史，用于分析模式。YAML 支持注释，我可以在目标文件里补充背景，智能体读得到，又不会污染数据结构。Markdown 的通用渲染则让口吻指南在 Cursor、GitHub 和任意浏览器里看起来都一样。

我的系统使用 11 个 JSONL 文件，分别记录文章、联系人、互动、书签、想法、指标、经历、决策、失败、互动表现和会议；6 个 YAML 文件，分别记录目标、价值观、学习、人脉圈、节奏和启发式规则；还有 50 多个 Markdown 文件，用于口吻指南、研究、模板、草稿和待办事项。每个 JSONL 文件都以一行 schema 开始：`{"_schema": "contact", "_version": "1.0", "_description": "..."}`。智能体总能在读数据之前先了解结构。

情景记忆（Episodic Memory）：大多数「第二大脑」系统存储事实，我的系统还存储判断。`memory/` 模块有三份只追加日志：`experiences.jsonl` 记录关键时刻，以及 1—10 分的情感分量评分；`decisions.jsonl` 记录关键决策、理由、考虑过的其他选项，并跟踪结果；`failures.jsonl` 记录出了什么问题、根因和预防步骤。

![原图](images/06.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张“BrainOS：以文件系统作为记忆”的概念图，用经历、决策和失败记录，说明智能体如何积累经验、识别模式并预防重复失败。
> 标题与主旨
> - **BRAINOS**：BrainOS。
> - **THE FILE SYSTEM AS MEMORY**：以文件系统作为记忆。
> - **GRANULAR JUDGMENT ENCODING / ACROSS ALL FORMS OF MEMORY**：细粒度判断编码／贯穿所有形式的记忆。
> 左侧：经历记忆
> 底座标注：
> - **EXPERIENCES.JSONL**：经历记录文件（JSONL 格式）。
> 较清晰的记录卡片：
> - **9 — FIRST PRODUCTION AI SYSTEM**：9——首个生产环境 AI 系统。
> - **7–8 — FIRST ACADEMIC CITATION**：7–8——首次学术引用。
> - **9 — CHOOSING SULLY.AI OVER ANTLER**：9——选择 Sully.ai，而非 Antler。
> - **CAREER**：职业／职业发展。
> - **RECOGNITION**：认可。
> 其余小卡片可见数字、短标题与横线式正文，但字号过小，不作猜写。
> 上方：选择分支
> 起点：
> - **ANTLER $250K vs SULLY.AI**：Antler 的 25 万美元与 Sully.ai 之间的比较。
> 两条分支：
> - **A — BUILD OWN COMPANY**：A——创办自己的公司。
> - **B — LEARN AT EDGE OF CAPABILITY**：B——在能力边界处学习。
> 图中 A 分支采用浅色虚线，B 分支采用绿色实线。分支下方的小标签不够清晰，不补写。
> 中央：智能体与决策记忆
> - **AGENT**：智能体。
> - **LEARNING > IMPACT**：学习优先于影响。
> - **REVENUE > GROWTH**：收入优先于增长。
> - **DECISIONS.JSONL**：决策记录文件（JSONL 格式）。
> - **DECISION HEURISTICS**：决策启发式规则。
> - **PATTERN RECOGNITION**：模式识别。
> - **FAILURE PREVENTION**：失败预防。
> 右侧：失败记录与应对
> 底座标注：
> - **FAILURES.JSONL**：失败记录文件（JSONL 格式）。
> 可见问题及箭头关系：
> 1. **AI AUTOMATION HYPE ONLY**：只有 AI 自动化的炒作。
> 2. **BURNED OUT ON MANUAL WORK**：因手工作业而精疲力竭。  
> 旁侧绿色卡片：**VALIDATE AUTOMATION-FIRST**：验证“自动化优先”。
> 3. **API RATE LIMIT EXCEEDED**：超出 API 速率限制。
> 4. **IMPROPER ERROR HANDLING**：错误处理不当。  
> 旁侧绿色卡片：**IMPLEMENT EXPONENTIAL BACKOFF**：实施指数退避。
> 绿色箭头表示问题记录与相应应对之间的联系；它们是示意关系，并非完整操作流程。
> - 明确金额：**$250K，即 25 万美元**。
> - 左侧卡片可见 **9、7–8** 等数字；原图未清楚说明其计量含义，不解释为评分或步骤编号。
> - 图中未给出 API 限流阈值、指数退避参数或具体执行代码。
> - 网格背景、立体柱、脑与芯片图标属于装饰或结构示意；卡片横线表示正文，不包含可转写的完整文字。


拥有你的文件和拥有你的判断，是两回事。事实告诉智能体发生了什么；情景记忆告诉它什么重要、我会在哪些地方换一种做法，以及我如何权衡。当智能体遇到与已记录决策相似的问题时，它可以参考我过去的推理，而不只是生成泛泛的建议。失败日志最有价值，它记录了那些付出真实代价才学会的模式识别经验。

> 当我在接受 Antler Canada 的 25 万美元投资与加入 Sully.ai 担任上下文工程师之间作选择时，决策日志记录了两个选项、各自理由和最终结果。以后再遇到类似的职业取舍，智能体就不会只给通用职业建议。它会参考我实际如何思考这类决策：「学习 > 影响力 > 收入 > 成长」是我的优先顺序；「我能接触到各方面的工作吗？我能在能力边界上学习吗？我尊重这些创始人吗？」则是我选择加入公司的判断框架。

跨模块引用：系统采用平面文件关系模型。虽然没有数据库，但结构足够清楚，智能体可以跨文件关联数据。`interactions.jsonl` 中的 `contact_id` 指向 `contacts.jsonl` 的条目；`ideas.jsonl` 中的 `pillar` 对应 `identity/brand.md` 定义的内容支柱。书签为内容选题提供材料，文章指标用于周度回顾。模块在加载时隔离，在推理时相连。

只有隔离、没有关联，就只是一堆文件夹。交叉引用让智能体在需要时遍历知识图谱。「帮我准备和 Sarah 的会议」会触发一串查找：在联系人中找到 Sarah，调出和她的互动，检查涉及她的待办，然后整理简报。智能体沿着引用跨模块查找，不必加载整个系统。

我的会前流程串起三个文件：`contacts.jsonl` 告诉它对方是谁，`interactions.jsonl` 按 contact_id 筛选历史，`todos.md` 提供未完成事项。智能体生成一页简报，包含关系背景、上次交谈摘要，以及尚未跟进的事项。不必手工拼装，是数据结构让这个流程成为可能。

## 3）技能系统：教 AI 如何做你的工作

文件存储知识，技能编码流程。我遵循 Anthropic 的 Agent Skills 标准构建技能，用结构化指令告诉 AI 如何执行具体任务，并把质量检查直接写进流程。

自动加载与手动调用：两类技能分别解决两类问题。参考型技能（`voice-guide`、`writing-anti-patterns`）在 YAML frontmatter 中设置 `user-invocable: false`。智能体读取 description 字段，任务涉及写作时就自动注入它们。我从不主动调用，它们每次都会在后台启用。任务型技能（`/write-blog`、`/topic-research`、`/content-workflow`）设置 `disable-model-invocation: true`，智能体无法自行触发。我输入斜杠命令后，该技能就成为它执行这项任务的完整指令集。

自动加载解决一致性问题。我不用每次要草稿时都记着说「用我的口吻」，系统会替我记住。手动调用解决精确性问题。研究任务和博客文章的质量检查不同，将两者分开，可以避免智能体混淆不同工作流。YAML frontmatter 就是实现机制，几个元数据字段控制了整个加载行为。

![原图](images/07.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张“BRAINOS 技能系统”的概念示意图，以传送带比喻两种技能加载方式：自动加载以保持一致性，手动调用以提高精确度；右侧以写博客为例，展示显式触发后汇集多类上下文的过程。
> 标题
> - **BRAINOS**
> - **THE SKILL SYSTEM**：技能系统。
> - **AUTO-LOADING FOR CONSISTENCY / MANUAL INVOCATION FOR PRECISION**：自动加载以保持一致性／手动调用以提高精确度。
> 左侧：自动加载
> 图中由 **ANY WRITING TASK**（任何写作任务）进入传送带，沿途加入规则：
> - **VOICE-GUIDE**：语气指南。下方小字字形失真，无法可靠转写。
> - **WRITING-ANTI-PATTERNS**：写作反模式。下方小字字形失真，无法可靠转写。
> - **SILENT INJECTION — EVERY TIME**：静默注入——每次都执行。
> 中央告示可辨：
> - **SKILLS REFERENCE MODULES, NEVER DUPLICATE THEM.**：技能引用模块，绝不重复它们。
> - 下行意为“单一事实来源”的英文存在字形失真，不作完整转写。
> 右侧：手动调用
> 1. 输入命令：**/WRITE-BLOG [TOPIC]**  
> 中译：调用写博客技能，`[TOPIC]` 为主题占位符。
> 2. 加载 **WRITE-BLOG**（写博客）技能文件。
> 3. 图中蓝线连接以下上下文资料：
> - **IDENTITY/**：身份／  
> **TONE-OF-VOICE.MD**：语气风格 Markdown 文件。
> - **BRAND/**：品牌／  
> 文件名呈现为 **AI-…TONE-…GUIDE.MD**，部分字形不清，不补写。
> - **TEMPLATES/**：模板／  
> **LONG-FORM-BLOG.MD**：长篇博客 Markdown 文件。
> - **PERSONAS/**：角色画像／
> - **RESEARCH/**：研究资料／
> 4. 底部说明：  
> **EXPLICIT TRIGGER — FULL CONTEXT ASSEMBLY**：显式触发——完整上下文组装。
> 底部配置文本
> text
> ---
> NAME: WRITE-BLOG
> DISABLE-MODEL-INVOCATION: TRUE
> ARGUMENT-HINT: [TOPIC]
> 
> 中译：
> - 名称：写博客。
> - 禁止模型调用：真。
> - 参数提示：主题。
> - 未见明确的数值参数。
> - 可见限定包括“任何写作任务”“每次”“绝不重复”“显式触发”“完整上下文组装”，以及配置中的 `TRUE`。
> - 传送带、齿轮、控制台、纸张线条及勾选图标属于示意或装饰；纸面上的普通横线不代表可转写正文。


当我输入 `/write-blog context engineering for marketing teams`，会自动发生五件事：加载口吻指南，了解我怎么写；加载反模式清单，了解我绝不写什么；加载博客模板，其中有七节结构和字数目标；检查 persona 文件夹中的受众画像；检查 research 文件夹中是否已有主题研究。一条斜杠命令触发完整的上下文组装。技能文件自己写着「读取 `brand/tone-of-voice.md`」，始终引用来源模块，不复制内容。只保留一个权威来源。

口吻系统：我的口吻编码成结构化数据，老实说，也掺了一点凭感觉的判断。口吻画像对五组属性按 1—10 分打分：正式／随意（6）、严肃／俏皮（4）、技术化／简单（7）、克制／外放（6）、谦逊／自信（7）。反模式文件包含分为三档的 50 多个禁用词、禁用开头、结构陷阱（强行三分法、回避系动词、过度保留），并硬性规定每段最多使用一个破折号。

![原图](images/08.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张“BrainOS 技能系统”示意图，用于把写作身份与表达风格编码为结构化规则：通过五组风格滑杆、强制模式、禁用模式、结构约束及四轮检查，控制文本输出。
> 标题与核心说明
> - **BrainOS — THE SKILL SYSTEM**：BrainOS——技能系统。
> - **IDENTITY ENCODED AS STRUCTURED DATA, NOT VIBES**：身份被编码为结构化数据，而不是凭感觉。
> 五组风格滑杆
> 图中按 **1—5** 编号；每条滑杆两端标有 **1、10**。滑块没有标注具体数值，不根据位置推算。
> 1. **FORMAL ↔ CASUAL**：正式 ↔ 随意。
> 2. **SERIOUS ↔ PLAYFUL**：严肃 ↔ 活泼。
> 3. **TECHNICAL ↔ SIMPLE**：技术性 ↔ 简明。
> 4. **RESERVED ↔ EXPRESSIVE**：内敛 ↔ 富于表达。
> 5. **HUMBLE ↔ CONFIDENT**：谦逊 ↔ 自信。
> 强制模式
> **ENFORCED PATTERNS**：强制执行的模式。
> - **2-4 SENTENCES/PARAGRAPH**：每段 2—4 句。
> - **SHORT DECLARATIVE**：简短陈述句。
> - **SIGNATURE PHRASES**：标志性短语。
> 禁用模式
> **BANNED PATTERNS**：禁用模式。以下词语前均画有叉号：
> - **DELVE**：深入探究。
> - **TAPESTRY**：织锦；交织的整体。
> - **TESTAMENT**：证明；见证。
> - **BEACON**：灯塔；指引。
> - **LANDSCAPE**：景观；格局。
> - **REALM**：领域。
> 结构约束
> **STRUCTURAL CONSTRAINTS**：结构约束。
> - **MAX 1 EM-DASH/¶**：每段最多使用 1 个长破折号。
> - **500 WORDS · 3 TIERS**：500 词 · 3 层级。
> - **NO FORCED RULE OF THREE**：不要强行采用“三项法则”。
> - **NO COPULA AVOIDANCE**：不要刻意回避系动词。
> 检查步骤
> **4-PASS GATE: STRUCTURE → VOICE → EVIDENCE → READ-ALOUD**  
> 四轮检查关卡：**结构 → 文风 → 证据 → 朗读**。


大多数人用形容词描述口吻：「专业但平易近人」。这对 AI 没用。在技术化／简单这组属性上打 7 分，能告诉模型应落在哪个位置。禁用词清单更有力；界定自己不是什么，比界定自己是什么更容易。智能体用反模式清单检查每份草稿，重写所有触发规则的地方。最后的内容像我，是因为护栏阻止了它写得像 AI。

每个内容模板每隔 500 个英文单词就设一次口吻检查：「我有没有先给出洞见？数字够具体吗？我自己真的会发这个吗？」博客模板内置四轮编辑：结构编辑，检查开头能否吸引人；口吻编辑，扫描禁用词、检查句子节奏；证据编辑，检查论断是否有来源；以及朗读测试。质量检查是技能的一部分，不是事后再加的步骤。

用模板搭结构：五套内容模板为不同内容类型定义结构。长篇博客模板有七节：开头、核心概念、框架、实际应用、失败模式、入门和结尾；每节各有字数目标，总计 2,000—3,500 个英文单词。串文模板定义 11 条帖子的结构，包含开头、深入展开、结果和行动引导。研究模板则分四个阶段：领域全貌梳理、技术深挖、证据收集和缺口分析。

模板既约束创意，也约束混乱。没有结构，智能体会生成一团没有清晰形状的文字；有了结构，内容才有节奏、推进和回应。每个模板还附质量清单，让智能体在呈交草稿前自评。

研究模板把结果写到 `knowledge/research/[topic].md`，采用固定结构：执行摘要、领域地图、核心概念、证据库（统计、引语、案例和论文，每项标注来源与日期）、失败模式、内容机会，以及按高／中／低可靠性评级的来源清单。这份研究文档随后进入博客模板的大纲阶段。一个技能的输出成为下一个技能的输入，流水线逐步积累。

## 4）操作系统：我每天实际怎么用

没有执行，架构就没有意义。
下面是这套系统的实际运行方式。

内容流水线有七个阶段：想法、研究、大纲、草稿、编辑、发布、推广。

- 想法记录到 `ideas.jsonl`，并使用评分系统。每个想法分别按定位契合度、独特洞见、受众需求、时效性，以及投入与影响的比值打 1—5 分，总分达到 15 分才继续。
- 研究结果写入知识模块。
- 草稿经过四轮编辑。
- 已发布内容写入 `posts.jsonl`，记录平台、URL 和互动指标。
- 推广阶段用串文模板生成 X 公告及 LinkedIn 改编版。

![原图](images/09.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张内容生产流程图，介绍从创意评分到跨平台推广的七个阶段，以及评分门槛、编辑检查和反馈修改机制。
> - **BRAINOS — THE OPERATING SYSTEM**  
> BRAINOS——操作系统。
> - **SEVEN STAGES WITH QUALITY GATES / FROM IDEA SCORING TO / CROSS-PLATFORM PROMOTION**  
> 设置质量关卡的七个阶段：从创意评分到跨平台推广。
> 1. IDEA（创意）
> - **SCORE 1–5 ON 5 DIMENSIONS**：按五个维度评分，每个维度为 **1—5 分**。
> - 评分板标有 **1、2、3、4、5**。
> - 通过门槛：**≥ 15/25**，即满分25分，至少15分。
> - 文件标注：`ideas.jsonl`。
> 2. RESEARCH（研究）
> - **LANDSCAPE / DEEP DIVE / EVIDENCE GAPS**：领域概况／深入研究／证据缺口。
> - 文件标注：`knowledge/research/[topic].md`。
> - 绿色虚线标注 **IDEA REFINED**：创意得到完善，并指回创意阶段。
> 3. OUTLINE（提纲）
> - 文件标注：`templates/long-form-blog.md`。
> 4. DRAFT（初稿）
> - 文件标注：`drafts/[slug].md`。
> - **EVERY 500 WORDS**：每500词。图中未进一步写明这一间隔对应的具体操作。
> 5. EDIT（编辑）
> 依次检查：
> - **STRUCTURE**：结构。
> - **VOICE**：表达风格。
> - **EVIDENCE**：证据。
> - **READ-ALOUD**：朗读检查。
> 6. PUBLISH（发布）
> - 可见文件标注：`posts.jsonl`、`published-blogs.md`。
> - 绿色虚线回路标注 **REWRITE NEEDED?**：是否需要重写？箭头指回编辑阶段。
> 7. PROMOTE（推广）
> - 文件标注：`/write-thread template`（`/write-thread` 模板）。
> - 箭头通向 **X** 和 **LinkedIn（领英）** 图标，表示跨平台推广。
> 各阶段以道路状连线串联；评分板、显微镜、文稿、打字机、编辑工具和印章等图案用于示意相应工作。绿色主要用于标示门槛、检查与反馈路径。


我每周日集中做内容，花 3—4 小时，目标是为 3—4 篇内容写出草稿和大纲。内容日历把每天对应到具体平台和内容类型。

个人客户关系管理（CRM）：联系人分为四个圈层，维护频率各不相同：核心圈每周联系，活跃圈每两周联系，人脉圈每月联系，沉寂圈每季度重新激活。每条联系人记录都有 `can_help_with` 和 `you_can_help_with` 字段，用来支持引荐匹配。交叉比对这些字段，就能发现对双方都有价值的引荐机会。互动记录还会跟踪情绪状态：positive、neutral、needs_attention，让关系状态一眼可见。

![原图](images/10.jpg)

> **编者图释与中译（AI 辅助）**
>
> 这是一张联系人关系维护系统示意图：将联系人分为四层，按不同周期维护关系，并结合联系记录、圈层配置和互助方向，筛选需要主动联系的人。
> **标题与主旨**
> - **BrainOS**：大脑操作系统。
> - **THE OPERATING SYSTEM**：操作系统。
> - **SYSTEMATIC RELATIONSHIP MAINTENANCE ACROSS FOUR CONTACT TIERS**：跨四个联系人层级，系统化维护关系。
> **四层联系人及周期（由内向外）**
> 1. **INNER**：核心层。附近标有 **WEEKLY**：每周。
> 2. **ACTIVE**：活跃层。附近标有 **BIWEEKLY**：每两周。
> 3. **NETWORK**：关系网络层。附近可见 **BIWEEKLY**（每两周）和 **MONTHLY**（每月）。
> 4. **DORMANT**：休眠层。附近标有 **QUARTERLY**：每季度；以及 **QUARTERLY REACTIVATION**：每季度重新激活联系。
> 以上按图中文字及位置列出；图中未进一步解释同一区域多个周期标注之间的关系。
> **底部互助匹配卡片**
> - **CROSS-REFERENCE FOR MUTUALLY VALUABLE INTROS**：交叉比对，寻找对双方有价值的引荐。
> - **can_help_with:**：能够提供的帮助：
> - **FUNDRAISING, INTRODUCTIONS**：融资、引荐。
> - 箭头指向：
> - **you_can_help_with:**：你能够提供的帮助：
> - **AI SYSTEMS, CONTENT STRATEGY**：人工智能系统、内容策略。
> **右侧流程与文件标注**
> - **contacts.jsonl**：联系人数据文件。
> - **interactions.jsonl**：互动记录文件。
> - **circles.yaml**：圈层配置文件。
> - **stale_contact.py**：久未联系联系人处理脚本。
> - **WHO NEEDS OUTREACH?**：谁需要主动联系？
> 联系人圈层数据经管线接入脚本；互动记录和圈层配置也接入同一脚本，输出需要主动联系的对象。底部卡片另示意通过双方可提供的帮助进行交叉匹配。
> 圆环上的人物、木纹底座及部分重复人物属于示意装饰；没有显示具体联系人姓名。图中未给出人数配额、具体日期或其他数值限制。


大多数人把联系人记在脑子里，疏于维护，关系就慢慢淡了。`stale_contacts` 脚本交叉检查联系人（对方是谁）、互动（上次什么时候交谈）和圈层（应该多久联系一次），找出需要主动联系的人。每周花 30 秒扫一遍，我就知道哪些关系需要留意。

`circles.yaml` 中的专门群组，包括 founders、investors、ai_builders、creators、mentors、mentees，都有明确的关系发展策略。对 AI 构建者：分享有用内容、合作开源项目、反馈工具使用情况、帮助传播他们的工作。对导师：带具体问题、更新上次建议之后的进展、寻找能回馈对方的方式。我问「这周应该联系谁」时，智能体遵循的就是这些操作指令。

自动化链：五个脚本处理反复出现的工作流，它们可以串起来完成复合操作。周日的周度回顾依次运行三个脚本：`metrics_snapshot.py` 更新数字，`stale_contacts.py` 标记需要维护的关系，`weekly_review.py` 生成汇总文档，包含实际完成与计划的对比、指标趋势，以及下周优先事项。内容选题链读取最近书签、检查尚未展开的想法、提出新建议，再对照内容日历寻找排期空缺。这些不是 cron 定时任务：我要求回顾时，由智能体运行；我也可以用 `npm run weekly-review` 触发。

脚本把结果以智能体可读的格式输出到 stdout，打通了数据与行动之间的闭环。周度回顾脚本不只告诉我发生了什么，还参考我的目标，判断哪些关键结果进展正常、哪些落后，以及下周应优先做什么。脚本和智能体日常读取同一批文件，因此没有数据重复或同步问题。

![原图](images/11.jpg)

> **编者图释与中译（AI 辅助）**
>
> 图示以文件系统作为记忆的 **BrainOS（大脑操作系统）**：使用平面文件及字段关联组织内容、联系人、互动与决策，供智能体遍历，不依赖数据库。
> - **THE FILE SYSTEM AS MEMORY**：将文件系统作为记忆。
> - **FLAT-FILE RELATIONAL MODEL / NO DATABASE, BUT STRUCTURED / FOR AGENT TRAVERSAL**：平面文件关系模型；没有数据库，但具有结构，供智能体遍历。
> | 文件名 | 图中说明及中译 |
> |---|---|
> | `brand.md`（品牌文件） | CONTENT PILLARS DEFINED：已定义内容支柱 |
> | `bookmarks.jsonl`（书签文件） | SAVED RESOURCES：已保存的资源 |
> | `goals.yaml`（目标文件） | OBJECTIVES：目标 |
> | `ideas.jsonl`（创意文件） | PILLAR FIELD：内容支柱字段 |
> | `calendar.md`（日历文件） | SCHEDULING：排期 |
> | `posts.jsonl`（帖子文件） | METRICS TRACKED：跟踪指标 |
> | `metrics.jsonl`（指标文件） | WEEKLY SNAPSHOTS：每周快照 |
> | `contacts.jsonl`（联系人文件） | CONTACT_ID：联系人标识 |
> | `interactions.jsonl`（互动文件） | REFERENCES CONTACT_ID：引用联系人标识 |
> | `decisions.jsonl`（决策文件） | JUDGMENT ARCHIVE：判断归档 |
> 图中以蓝色实线、虚线箭头连接文件，部分连线附有说明：
> - **PILLAR TAGS**：内容支柱标签。
> - **RESOURCES → IDEAS**：资源 → 创意。
> - **ALIGNS PUBLISHING**：使发布安排与目标对齐。
> - **ENGAGEMENT FEEDS REVIEW**：互动反馈用于复盘。
> - **CONTACT_ID FK**：联系人标识外键。
> - **INFORMS JUDGMENT**：为判断提供依据。
> 会议联系人示例：
> text
> QUERY: PREPARE FOR MEETING WITH [会议联系人] —
> TRAVERSAL: contacts.jsonl → FIND [会议联系人],
> interactions.jsonl → FILTER BY CONTACT_ID,
> todos.md → PENDING ITEMS,
> → GENERATE ONE-PAGE BRIEF
> 
> 中译：
> 1. 查询：为与指定联系人的会议做准备。
> 2. 遍历 `contacts.jsonl`，找到该联系人。
> 3. 在 `interactions.jsonl` 中按 `CONTACT_ID`（联系人标识）筛选。
> 4. 从 `todos.md`（待办文件）获取待处理事项。
> 5. 生成**一页简报**。
> **数值与限定：**简报限定为一页；指标为每周快照；互动记录按联系人标识筛选；模型明确“不使用数据库，但具有结构”。
> 文件图标、浅色网格背景与边框属于示意或装饰，不代表额外正文。


周度回顾运行后，智能体就掌握了全部所需信息，可以更新下周的 `todos.md`、调整 `goals.yaml` 中的进度数字，并围绕进展不佳的关键结果建议内容选题。回顾不只是报告，它也是下周规划的起点。自动化形成一条反馈回路：目标驱动内容，内容产生指标，指标驱动回顾，回顾再影响目标。

## 5）我做错了什么，以及重来会怎样做

- 第一版 schema 设计过度。最初每条 JSONL 记录有 15 个以上字段，大部分为空。智能体不擅长处理稀疏数据，会尝试填空，或评论为什么缺内容。我把 schema 缩减为 8—10 个必要字段，只有实际拿到相应数据才增加可选字段。schema 简单了，智能体的行为也更好。
- 最初的口吻指南太长。第一版 `tone-of-voice.md` 有 1,200 行。智能体开头写得不错，到第四段就开始跑偏，因为口吻指令落进了上下文中间的信息易被忽略区域。我重新组织文件，把最有辨识度的模式——标志性短语、禁用词、开头模式——放在前 100 行，扩展示例放到后面。关键规则要放在顶部，不要埋在中间。
- 模块边界比想象中重要。最初，我把个人身份和品牌放在同一个模块。智能体只需要禁用词清单时，也会加载整份个人简介。拆成两个模块后，只涉及口吻的任务，其 token 用量减少了 40%。每个模块边界都是一次加载决策，划错了就会加载太多或太少。
- 只追加这一点不能妥协。早期，一个智能体重写了 `posts.jsonl`，没有向末尾追加，导致我丢掉三个月的文章互动数据。JSONL 的只追加模式不只是约定，它还是安全机制。智能体可以添加数据，不能破坏数据。这是整套系统里最重要的架构决策。

## 6）结果，以及背后的原则

实际结果比任何指标都简单。我打开 Cursor 或 Claude Code，开始对话，AI 就已经知道我是谁、我怎样写作、正在做什么，以及在意什么。它用我的口吻写作，因为我的口吻被编码成了结构化数据。它遵循我的优先级，因为目标写在 YAML 文件中，它在建议工作内容前会先读。它能维护我的关系，因为联系人和互动都在它可以查询的文件中。

背后的原则是上下文工程，与提示词工程关注的问题不同。提示词工程问：「怎样把这个问题表述得更好？」上下文工程问：「这个 AI 需要什么信息才能作出正确决策？又该怎样组织信息，让模型真正用起来？」

重点从优化单次交互，转向设计信息架构。就像写好一封邮件与搭好一套归档系统的区别：前者帮你一次，后者每次都能帮忙。

整套系统装在一个 Git 仓库里。克隆到任意机器，让任意 AI 工具指向它，操作系统就能运行。零依赖，完全可迁移。而且因为用了 Git，每次变更都有版本，每项决策都可追溯，任何东西都不会真正丢失。

Muratcan Koylan 是 Sully.ai 的上下文工程师，为医疗 AI 设计上下文工程系统。他的上下文工程开源工作获得了 8,000 多个 GitHub star，并与 Anthropic 一起被学术研究引用。此前，他在 99Ravens AI 担任 AI 智能体系统经理，搭建每周处理 10,000 多次交互的多智能体系统。

框架：[Agent Skills for Context Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering)
