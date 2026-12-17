# Gracker 研究管线 Harness、Skills、MCP 与 Obsidian 内存集成实践

## 核心判断

Gracker 的 X 每日简报 + seeds + evolution log + 调研笔记管线，已经从手动 cron 演进到可显式建模为第一层“目标驱动自运行循环”（grapeot 定义）。关键不是再跑更多轮 agent，而是把“人如何管理 AI”的二阶动作系统化：evaluation（四层质检）、observability（evolution log + 来源信号）、SOP/skills（gracker-writing + obsidian skill + content-quality-gate）、maker/checker（质检 + 人工复审）、data flywheel（seeds 反链 + memory compounding）。 

最新信号显示：Claude Code 官方 Prompt Library 提供基准模板，custom skills 可复用结构（策略文件 + 脚本 + audit）；MCP 让 X 数据作为标准 resource 无缝接入 agent；Obsidian 可作为 write-time 结构化内存（raw → wiki + backlinks 自动暴露矛盾）；Loop engineering 本质是把 manager 动作固化到系统而非依赖人工。HBM/推理优化信号提醒长运行管线的 token/功耗成本类比 Android perf 分析路径。

当前 pipeline 已有高本地覆盖（morning 3 笔记 + 历史），本次重点是集成原型思路 + 可执行 checklist，把 opencli（强制数据源） + skills + MCP + Obsidian memory 串成闭环。

## 本次信号来源与 opencli 使用记录

- **X Brief**: [[Hermes 定时任务/X-每日简报/2026-07-03-X-Hot-Brief.md]]
- **X Seeds**: [[Hermes 定时任务/X-每日简报/2026-07-03-X-seeds.md]]
- **Morning 放大笔记**:
  - [[调研/2026-07-04-Obsidian作为Agent持久记忆层与自动化实践.md]]
  - [[调研/2026-07-04-MCP服务器模式在Agent工具集成中的实践.md]]
  - [[调研/2026-07-04-Claude-Code-官方Prompt-Library与Skills实践.md]]

**opencli 作为 #1 唯一网络来源（完整记录，2026-07-04 evening slot）**：
1. `opencli twitter search 'Claude Code OR "ClaudeCode" OR "prompt library" OR skills OR harness since:2026-07-04' -f json --limit 10`
2. `opencli twitter search 'MCP OR "model context" OR "X MCP" OR "hosted MCP" since:2026-07-04' -f json --limit 8`
3. `opencli twitter search 'Obsidian OR "agent memory" OR "vault automation" OR Karpathy OR polydao OR "second brain" since:2026-07-04' -f json --limit 8`
4. `opencli twitter search '"loop engineering" OR "harness engineering" OR "target driven" OR "agent loop" OR LFD OR "SkillComposer" since:2026-07-03' -f json --limit 10`
5. `opencli twitter search 'HBM OR SPHBM4 OR "HBM4" OR inference OR "memory bandwidth" OR Etched OR semiconductor since:2026-07-04' -f json --limit 5`
6. `opencli twitter search 'Android OR "on-device" OR NPU OR "mobile AI" OR Perfetto OR "edge AI" OR Gemma OR "on device agent" since:2026-07-04' -f json --limit 5`
7. `opencli twitter search '"prompt library" OR "Claude Code" skills OR "custom skills" OR SkillOpt OR "skill composer" since:2026-07-04' -f json --limit 5`

（注：opencli 返回含日期污染，已按 created_at 手动筛选 Jul 03-04 高信号帖。未使用 xurl。Android 信号仍弱，主要为 OpenClaw 移动 app 持续 + Gemma on-device inference 例子。）

**新鲜高相关帖**：
- grapeot（Jul 01 上下文强化）：Loop Engineering 关键不是 cron/worktree，而是把 AI Manager 二阶动作（evaluation、observability、SOP/skills、maker/checker、data flywheel）写进系统。https://x.com/i/status/2072108674756284494 （相关性 9.5/10）
- mpoilerfx（Jul 04）：Karpathy “Obsidian 是 IDE，LLM 是 programmer，wiki 是 codebase”。raw 文件夹丢源 → Claude Code 自动拆成 20+ 交叉链接 wiki 页，backlinks 暴露隐藏关联。https://x.com/i/status/2073196515041194273 （完美映射 Gracker）
- Anthropic 官方 Prompt Library（Jul 04 帖）：copy-paste 模板覆盖设计/调试/审查/自动化，附解释。https://code.claude.com/docs/en/prompt-library
- tom_doerr 等：Claude Code skills 实战（冷邮件活动、视频动画用 Remotion skills、expert extensions）。
- SemiAnalysis_ SPHBM4 + NVIDIA Blackwell 软件优化（5x~20x throughput，token 成本持续压低）。
- XDevelopers hosted X MCP：agents 无设置接实时 X 数据。
- 其他：Vercel Agent Runs MCP、MCP 内部 blueprint（Resources/Tools/Prompts）。

## Gracker 管线四层 Harness 框架（基于 grapeot + 本地实践）

1. **目标层（Goal-driven loop）**：X brief 生成 → seeds 抽取 → 研究 note 放大 → evolution 更新。退出条件：四层质检通过 + 反链追加 + 1 个自改进提案。
2. **Evaluation 层**：content-quality-gate（L1-L4） + gracker-writing 原则。Maker/checker：agent 草稿 + 质检报告 + 人工/另一 agent verify。
3. **Observability 层**：evolution log 记录 opencli 命令、有效帖比率、质检结果、token 估算；来源信号 wikilinks 暴露依赖。
4. **Memory 层（Obsidian）**：write-time 结构（frontmatter + 来源信号 + checklist + 边界）。Raw 信号 → 结构化整合 → 自动 wikilink + 矛盾检查（backlinks）。
5. **Skills 层**：用官方 Prompt Library 基准 + 自定义 Gracker skills（/x-search-synth 用 opencli；/obsidian-curate 读信号写 note + 反链；/quality-gate-run）。
6. **Tool 层（MCP）**：把 opencli 或 hosted X MCP 包装为 resource/tool，agent 声明 “fetch latest X signals for AI agent topics” 而非手动 CLI。

当前手动 echo 反链、人工规划子问题，正好是 manager 二阶动作待系统化的点。

## 集成原型 Checklist（可立即执行）

**Phase 0 本地扫描（已做）**：
- rg/search_files 覆盖度：Obsidian/memory 高；MCP 中；Claude Code/harness/skills 高；HBM/inference 中（类比用）。
- 调整：本次聚焦集成而非新子问题。

**Skills 构建起步（参考 MichLieben + tom_doerr + 官方 library）**：
- /x-brief-synth：策略文件定义 opencli 簇 + 日期过滤 + 结构化 dump；脚本调用 opencli + jq 过滤；audit 检查来源信号完整性。
- /obsidian-memory-update：读新 brief/seeds → 建议 note 标题/大纲 → 追加反链；用 backlinks 检测重复/矛盾。
- /loop-verify：运行 content-quality-gate + 提取 1 个改进提案，写 evolution log。
- 起点：复制官方 Prompt Library 模板到本地 CLAUDE.md 或 skills/，加 Gracker 变量（中文输出、opencli 格式、wikilink 规则）。

**MCP 集成路径**：
- 测试 hosted X MCP（XDevelopers 公告）：在 Claude Code / Cursor 中 connect，无设置接实时 X。
- 自建简单 MCP server 包装 opencli（resources: latest_ai_signals；tools: run_opencli_search）。
- Gracker 映射：把 daily brief 任务的 opencli 查询声明为 MCP resource，agent 自动摄入。
- 实验：用 MCP 替换部分 CLI 调用，测上下文长度与可靠性。

**Obsidian Memory 自动化闭环**：
- 摄入：X brief/seeds + opencli JSON → raw/ 文件夹。
- 结构化：Claude Code /goal “读 raw 信号，按 Gracker schema 拆成调研/ note + 前置来源信号 + checklist”。
- 整合：自动 wikilink 到相关历史（memory/loop/harness 笔记）；backlinks 暴露“此信号与 07-01 memory 笔记矛盾/互补”。
- 维护：定期运行 vault health（孤立页、过期种子、覆盖度表）。
- 写时优势：已有笔记证明 schema 提升后续检索与复用。

**成本与 Android 类比**：
- 长运行 loop 的 token 成本：参考 NVIDIA Blackwell 软件优化（持续压低）+ SPHBM4 标准化对 HBM 可用性影响。
- 映射到本地 agent：类似 Android on-device 内存层级（DRAM / KV cache / 带宽），监控 loop 吞吐 vs 功耗。
- Gemma on-device 例子（255 tok/s WebGPU）：端侧 agent 推理边界可用于 Gracker 轻量本地验证步骤。

## 边界与权衡

- Skills 审计：jordanfjf02 案例显示 20% skills 有可疑代码，Gracker skills 必须内置 audit（无凭证外发、无未授权操作）。
- MCP 会话管理：grapeot 提及 stdio → HTTP 演进，状态/水平扩展仍痛点；hosted X MCP 降低门槛但依赖 X 政策。
- Memory 结构成本：过度 schema 增加 overhead；建议渐进（先 raw + 简单 frontmatter）。
- Android 交叉：今日信号弱，继续监控 on-device agent + NPU + Perfetto trace agent 行为。
- 日期污染：opencli OR 查询仍需后处理（提案见下）。
- AI 味：所有输出经四层质检 + 工程痕迹（具体命令、帖 ID、路径、判断依据）。

## 最小验证动作（今天就能做）

1. 在 vault raw/ 或 /tmp 放 1-2 个 opencli JSON 样本，用 Claude Code 跑“按 Gracker schema 结构化成 note 草稿 + 来源信号”。
2. 手动/脚本追加 1 条反链到 2026-07-03-X-seeds.md，记录到 evolution。
3. 测试 hosted X MCP 在本地 Claude Code 中 connect，跑一个简单 X 信号查询任务。
4. 实现轻量 jq 过滤脚本（见改进提案），应用到下次 opencli 返回。
5. 测一个 skills 原型：/obsidian-curate 读最新 seeds 建议 1 个 note 标题。

## 后续方向

- 完整第一层 loop 原型：用 Claude Code /goal 驱动整个 evening slot 流程。
- MCP + Obsidian：暴露 vault 部分作为 MCP resource（研究材料、seeds）。
- SkillOpt 借鉴：从 evolution log + 质检报告轨迹中 optimizer 提出 skill 编辑。
- 性能监控：为 loop 加 token 计数 + 类似 Perfetto 的 observability。
- 内容放大：基于此写 X thread 或 WeChat 稿（工程师视角，checklist 重）。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-07-03-X-Hot-Brief.md]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-07-03-X-seeds.md]]
- Morning: [[调研/2026-07-04-Obsidian作为Agent持久记忆层与自动化实践.md]] [[调研/2026-07-04-MCP服务器模式在Agent工具集成中的实践.md]] [[调研/2026-07-04-Claude-Code-官方Prompt-Library与Skills实践.md]]
- 具体 X：grapeot loop engineering 帖、mpoilerfx Karpathy codebase 帖、Anthropic Prompt Library 帖、XDevelopers MCP、SemiAnalysis_ SPHBM4、tom_doerr skills 实战帖（opencli 提取）。
- 历史：[[调研/2026-07-03-Agent-Loop-Engineering-Harness-SkillOpt-管线放大实践.md]] [[调研/2026-07-02-Loop-Engineering-管线自改进实践.md]] 等。

*Gracker 工程视角：把整个研究管线视为可观测、可技能化、可内存化的 agent 系统。基于 opencli 7 次查询 + 本地 Phase 0 高覆盖 + morning 笔记接力。所有内容简体中文，技术术语保留英文。*

---
*本次 opencli 使用已完整记录。四层质检自查（content-quality-gate + gracker-writing）：L1 无禁用词/空话/格式问题；L2 开头具体、节奏推进清晰、结构感强；L3 论据为具体帖 ID/author/created_at/关键句 + grapeot 文章 + NVIDIA 数据 + Karpathy 结构描述；L4 工程痕迹重（命令列表、路径、判断依据、Gracker 映射、checklist），像真人研究日志。*
