一个开放、成体系的 Agent Skills 集合，聚焦上下文工程原则，用来构建能在生产环境运行的 AI agent 系统。这些技能讲的是如何筛选上下文这门手艺和科学，目标是在任何 agent 平台上都把 agent 的效果做到最好。

## 什么是上下文工程？

上下文工程是管理语言模型上下文窗口的学科。提示词工程关注的是写出有效的指令，上下文工程不同，它处理的是进入模型有限注意力预算的全部信息的整体筛选：系统提示词、工具定义、检索到的文档、消息历史和工具输出。

根本难题在于，上下文窗口受限的不是原始 token 容量，而是注意力机制。随着上下文变长，模型会表现出可预测的退化模式：「lost-in-the-middle」（中间遗忘）现象、U 形注意力曲线和注意力稀缺。有效的上下文工程，意味着找到能最大程度提高理想结果出现概率的、最小的高信号 token 集合。

## 被引用情况

本仓库被学术研究引用为静态技能架构的基础性工作：

> "While static skills are well-recognized [Anthropic, 2025b; Muratcan Koylan, 2025], MCE is among the first to dynamically evolve them, bridging manual skill engineering and autonomous self-improvement."
>
> （译：虽然静态技能已得到广泛认可 [Anthropic, 2025b; Muratcan Koylan, 2025]，MCE 属于最早对它们做动态演化的工作之一，连接起人工技能工程与自主自我改进。）

— [Meta Context Engineering via Agentic Skill Evolution](https://arxiv.org/pdf/2601.21557)，北京大学通用人工智能国家重点实验室（2026）

## 技能总览

### 基础技能

这些技能建立后续所有上下文工程工作所需的基础理解。

| 技能 | 说明 |
|-------|-------------|
| [context-fundamentals](skills/context-fundamentals/) | 理解上下文是什么、为什么重要，以及 agent 系统中上下文的构成 |
| [context-degradation](skills/context-degradation/) | 识别上下文失效的模式：中间遗忘、投毒、干扰和冲突 |
| [context-compression](skills/context-compression/) | 为长时间运行的会话设计并评估压缩策略 |

### 架构技能

这些技能涵盖构建有效 agent 系统的模式与结构。

| 技能 | 说明 |
|-------|-------------|
| [multi-agent-patterns](skills/multi-agent-patterns/) | 掌握编排者、点对点和分层式多 agent 架构 |
| [memory-systems](skills/memory-systems/) | 设计短期、长期和基于图的记忆架构 |
| [tool-design](skills/tool-design/) | 构建 agent 能有效使用的工具 |
| [filesystem-context](skills/filesystem-context/) | 用文件系统做动态上下文发现、工具输出卸载和计划持久化 |
| [hosted-agents](skills/hosted-agents/) | **新** 构建后台编码 agent，带沙箱 VM、预构建镜像、多人支持和多客户端界面 |

### 运行技能

这些技能处理 agent 系统的持续运行与优化。

| 技能 | 说明 |
|-------|-------------|
| [context-optimization](skills/context-optimization/) | 应用压缩、屏蔽和缓存策略 |
| [evaluation](skills/evaluation/) | 为 agent 系统构建评估框架 |
| [advanced-evaluation](skills/advanced-evaluation/) | 掌握 LLM-as-a-Judge 技术：直接打分、成对比较、量规生成和偏差缓解 |

### 开发方法论

这些技能涵盖构建 LLM 项目的元层面实践。

| 技能 | 说明 |
|-------|-------------|
| [project-development](skills/project-development/) | 从构想到部署设计并构建 LLM 项目，包括任务-模型匹配分析、流水线架构和结构化输出设计 |

### 认知架构技能

这些技能涵盖理性 agent 系统的形式化认知建模。

| 技能 | 说明 |
|-------|-------------|
| [bdi-mental-states](skills/bdi-mental-states/) | **新** 用形式化 BDI 本体模式，把外部 RDF 上下文转换为 agent 的心智状态（信念、愿望、意图），用于审慎推理和可解释性 |

## 设计理念

### 渐进式披露

每个技能的结构都为高效使用上下文而设计。启动时，agent 只加载技能名称和描述。只有当某个技能被激活用于相关任务时，才加载完整内容。

### 平台无关

这些技能关注可迁移的原则，而不是某家厂商的具体实现。这些模式在 Claude Code、Cursor 以及任何支持技能或允许自定义指令的 agent 平台上都能用。

### 概念基础加实际示例

脚本和示例用 Python 伪代码演示概念，在各种环境里都能跑通，不需要安装特定依赖。

## 用法

### 在 Claude Code 中使用

本仓库是一个 **Claude Code 插件市场**，包含上下文工程技能，Claude 会根据你的任务上下文自动发现并激活它们。

### 安装

**第 1 步：添加插件市场**

在 Claude Code 中运行这条命令，把本仓库注册为插件来源：

```
/plugin marketplace add muratcankoylan/Agent-Skills-for-Context-Engineering
```

**第 2 步：浏览并安装**

选项 A — 浏览可用插件：
1. 选择 `Browse and install plugins`
2. 选择 `context-engineering-marketplace`
3. 选择一个插件（例如 `context-engineering-fundamentals`、`agent-architecture`）
4. 选择 `Install now`

选项 B — 用命令直接安装：

```
/plugin install context-engineering-fundamentals@context-engineering-marketplace
/plugin install agent-architecture@context-engineering-marketplace
/plugin install agent-evaluation@context-engineering-marketplace
/plugin install agent-development@context-engineering-marketplace
/plugin install cognitive-architecture@context-engineering-marketplace
```

### 可用插件

| 插件 | 包含的技能 |
|--------|-----------------|
| `context-engineering-fundamentals` | context-fundamentals、context-degradation、context-compression、context-optimization |
| `agent-architecture` | multi-agent-patterns、memory-systems、tool-design、filesystem-context、hosted-agents |
| `agent-evaluation` | evaluation、advanced-evaluation |
| `agent-development` | project-development |
| `cognitive-architecture` | bdi-mental-states |

### 技能触发词

| 技能 | 触发条件 |
|-------|-------------|
| `context-fundamentals` | "understand context"、"explain context windows"、"design agent architecture" |
| `context-degradation` | "diagnose context problems"、"fix lost-in-middle"、"debug agent failures" |
| `context-compression` | "compress context"、"summarize conversation"、"reduce token usage" |
| `context-optimization` | "optimize context"、"reduce token costs"、"implement KV-cache" |
| `multi-agent-patterns` | "design multi-agent system"、"implement supervisor pattern" |
| `memory-systems` | "implement agent memory"、"build knowledge graph"、"track entities" |
| `tool-design` | "design agent tools"、"reduce tool complexity"、"implement MCP tools" |
| `filesystem-context` | "offload context to files"、"dynamic context discovery"、"agent scratch pad"、"file-based context" |
| `hosted-agents` | "build background agent"、"create hosted coding agent"、"sandboxed execution"、"multiplayer agent"、"Modal sandboxes" |
| `evaluation` | "evaluate agent performance"、"build test framework"、"measure quality" |
| `advanced-evaluation` | "implement LLM-as-judge"、"compare model outputs"、"mitigate bias" |
| `project-development` | "start LLM project"、"design batch pipeline"、"evaluate task-model fit" |
| `bdi-mental-states` | "model agent mental states"、"implement BDI architecture"、"transform RDF to beliefs"、"build cognitive agent" |

![Explore：Find Context Degradation principles 的输出](images/01-explore-context-degradation.png)

### 用于 Cursor、Codex 和 IDE

把技能内容复制进 `.rules`，或者创建项目专属的 Skills 文件夹。这些技能提供 agent 所需的上下文和准则，帮助它做好上下文工程和 agent 设计。

### 用于自定义实现

从任意技能中提取原则和模式，在你的 agent 框架里实现。这些技能刻意做成平台无关的。

## 示例

[examples](examples/) 目录包含完整的系统设计，演示多个技能如何在实际中协同工作。

| 示例 | 说明 | 应用的技能 |
|---------|-------------|----------------|
| [digital-brain-skill](examples/digital-brain-skill/) | **新** 面向创始人和创作者的个人操作系统。完整的 Claude Code 技能，含 6 个模块、4 个自动化脚本 | context-fundamentals、context-optimization、memory-systems、tool-design、multi-agent-patterns、evaluation、project-development |
| [x-to-book-system](examples/x-to-book-system/) | 监控 X 账号并生成每日合成书籍的多 agent 系统 | multi-agent-patterns、memory-systems、context-optimization、tool-design、evaluation |
| [llm-as-judge-skills](examples/llm-as-judge-skills/) | 可用于生产的 LLM 评估工具，TypeScript 实现，19 个测试通过 | advanced-evaluation、tool-design、context-fundamentals、evaluation |
| [book-sft-pipeline](examples/book-sft-pipeline/) | 训练模型以任意作者的风格写作。包含 Gertrude Stein 案例，在 Pangram 上获得 70% 人类评分，总成本 2 美元 | project-development、context-compression、multi-agent-patterns、evaluation |

每个示例都包含：
- 完整的 PRD 及架构决策
- 技能映射，说明每个决策参考了哪些概念
- 实现指引

### Digital Brain Skill 示例

[digital-brain-skill](examples/digital-brain-skill/) 示例是一个完整的个人操作系统，演示技能的综合应用：

- **渐进式披露**：三级加载（SKILL.md → MODULE.md → 数据文件）
- **模块隔离**：6 个独立模块（身份、内容、知识、人脉、运营、agent）
- **只追加的记忆**：JSONL 文件中的记录行采用 schema 优先的设计，便于 agent 解析
- **自动化脚本**：4 个整合后的工具（weekly_review、content_ideas、stale_contacts、idea_to_draft）

[HOW-SKILLS-BUILT-THIS.md](examples/digital-brain-skill/HOW-SKILLS-BUILT-THIS.md) 里有详细的可追溯表，把每个架构决策对应到具体的技能原则。

### LLM-as-Judge Skills 示例

[llm-as-judge-skills](examples/llm-as-judge-skills/) 示例是一个完整的 TypeScript 实现，演示：

- **直接打分**：按加权标准评估回答，支持量规
- **成对比较**：比较回答，并缓解位置偏差
- **量规生成**：创建领域专用的评估标准
- **EvaluatorAgent**：组合全部评估能力的高层 agent

### Book SFT Pipeline 示例

[book-sft-pipeline](examples/book-sft-pipeline/) 示例演示训练小模型（8B）以任意作者的风格写作：

- **智能切分**：带重叠的两级分块，最大化训练样本
- **提示词多样性**：15 个以上模板，防止死记硬背，迫使模型学习风格
- **Tinker 集成**：完整的 LoRA 训练流程，总成本 2 美元
- **验证方法**：用现代场景测试证明是风格迁移，而非内容记忆

与上下文工程技能集成：project-development、context-compression、multi-agent-patterns、evaluation。

## Star History

![Star History](images/02-star-history.png)

## 结构

每个技能遵循 Agent Skills 规范：

```
skill-name/
├── SKILL.md              # Required: instructions + metadata
├── scripts/              # Optional: executable code demonstrating concepts
└── references/           # Optional: additional documentation and resources
```

（译注：SKILL.md 为必需，放指令和元数据；scripts/ 可选，放演示概念的可执行代码；references/ 可选，放补充文档和资源。）

规范的技能结构见 [template](template/) 目录。

## 参与贡献

本仓库遵循 Agent Skills 开放开发模式。欢迎更广泛的生态贡献。贡献时：

1. 遵循技能模板结构
2. 提供清晰、可执行的指令
3. 在合适的地方附上可运行的示例
4. 记录权衡和潜在问题
5. 为保证性能，SKILL.md 保持在 500 行以内

合作机会或任何咨询，请联系 [Muratcan Koylan](https://x.com/koylanai)。

## 许可证

MIT 许可证 — 详情见 LICENSE 文件。

## 参考资料

这些技能中的原则来自领先 AI 实验室和框架开发者的研究与生产经验。每个技能都包含参考其建议所依据的研究和案例。

---

## 原图文字转写（编者补充）

图 1：一张终端风格的 AI 助手截图（Claude Code Explore 任务输出，深色界面，无浏览器或窗口边框）。第一行：● Explore(Find Context Degradation principles) Haiku 4.5；缩进的完成行：└ Done (11 tool uses · 30.9k tokens · 32s)。随后是回答正文：

Based on the context-engineering skill documentation, here are the 5 core principles of Context Degradation:

1. Lost-in-Middle Phenomenon — Models show U-shaped attention patterns with better recall at beginning/end；Information in the middle suffers 10–40% lower recall accuracy；Attention budget stretches thinner as context grows；Solution: Place critical information at start or end of context
2. Context Poisoning — Hallucinations or errors enter context and compound through repeated reference；Creates feedback loops reinforcing incorrect beliefs；Entry points: Tool errors, incorrect retrieval, hallucinated summaries；Recovery: Remove poisoned content, truncate, or restart with clean context
3. Context Distraction — Models over-focus on provided context at expense of training knowledge；Even single irrelevant document reduces performance；Models cannot "skip" irrelevant context—must attend to everything；Solution: Careful curation, relevance filtering, clear organization
4. Context Confusion — Irrelevant information influences responses in degrading ways；Especially problematic when mixing multiple task types；Signs: Wrong query aspects addressed, incorrect tool calls, mixed requirements；Solution: Explicit task segmentation, clear transitions, state isolation
5. Context Clash — Accumulated information directly conflicts, creating contradictory guidance；Sources: Multi-source retrieval, version conflicts, perspective differences；Resolution: Conflict marking, priority rules, version filtering

Key Insight — Context degradation is not binary—it's a continuum of predictable performance degradation patterns. Degradatio〔右侧被截断〕／〔左侧被截断〕radation occurring much earlier than advertised context limits.

The skill includes a degradation_detector.py module for monitoring these patterns in production.

说明：Key Insight 段落在截图左右两侧均被裁切，缺失文字无法从图中恢复，未作猜补。

**图 1 中译（本书编者补译，AI 辅助）**

Explore 用 Haiku 4.5 查找上下文退化的原则，调用工具 11 次，使用 3.09 万个 token，耗时 32 秒。以下是助手根据上下文工程技能文档归纳的五条原则：

1. 中间信息容易遗漏。模型的注意力呈 U 形，开头和结尾的信息更容易被记住，中间信息的召回准确率低 10–40%。上下文越长，注意力越分散。把关键信息放在开头或结尾。
2. 上下文投毒。工具报错、检索出错或摘要中的幻觉会把错误带入上下文。反复引用又会强化误解。要恢复，可以删掉受污染的内容、截短上下文，或用干净的上下文重新开始。
3. 注意力分散。模型过度依赖眼前的材料，忽略训练中学到的知识。它不能跳过无关内容，哪怕一份无关文档也会拖累表现。先按相关性筛选材料，再把它们组织清楚。
4. 上下文混淆。混合多类任务时，无关信息尤其容易干扰回答。模型可能答错重点、调错工具或混淆需求。把任务明确分段，标出切换点，隔离各段的状态。
5. 上下文冲突。不同来源、版本或观点的资料可能给出互相矛盾的指引。标记冲突，规定优先级，并按版本筛选。

关键观察（Key Insight）：上下文退化有一系列可预见的表现，程度连续变化。〔中间文字缺失〕……退化出现的时间远早于标称的上下文上限。

这项技能包含 `degradation_detector.py` 模块，用于在生产环境中监测上述现象。

图 2：Star History 折线图（手绘风格，白底）。标题 Star History；横轴 Date，刻度 Dec 28、Jan 04、Jan 11（未标年份）；纵轴 GitHub Stars，刻度 1K 到 6K；图例 muratcankoylan/Agent-Skills-for-Context-Engineering；右下角 star-history.com。单条橙红色曲线持续上升，末端约 6.8K；按曲线读数（非图中标注）Dec 28 约 3.6K、Jan 04 约 5.5K、Jan 11 约 6.4K。
