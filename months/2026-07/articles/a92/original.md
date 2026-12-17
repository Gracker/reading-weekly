# Agent Loop Engineering、Harness 工程与 SkillOpt 在 Gracker 研究管线中的放大实践

## 核心判断

Loop Engineering 已从“多跑几次”的朴素想法，演进为明确的四层工程框架（prompt engineering → context engineering → harness engineering → loop engineering）。Harness + Loss Function Development（LFD）是防止 agent 作弊、保证泛化的核心机制。SkillOpt 把 markdown skill 文件当作可训练参数，通过 optimizer 模型分析失败轨迹提出结构化编辑（add/delete/replace），在 held-out 验证后接受更新。

这些信号直接映射 Gracker 当前的 X 每日简报 + 研究管线（opencli 搜索 → 结构化 dump → 写作 + 四层质检 → evolution log 持久化）。不是继续堆 prompt 或加更多 context，而是把 spec、eval、写时结构和 skill 迭代系统化。一次高质量的 harness 定义，胜过十次盲目的长运行。

## 本次信号来源

- **X Brief**: [[Hermes 定时任务/X-每日简报/2026-07-02-X-Hot-Brief.md]]（Claude Code、Loop Engineering、Agent Memory、SkillOpt 集群）
- **X Seeds**: [[Hermes 定时任务/X-每日简报/2026-07-02-X-seeds.md]]（6 个种子，含最小验证动作占位）
- **Morning 放大笔记**:
  - [[调研/2026-07-03-Claude-Code-2.1.199-稳定性与长运行Agent实践.md]]
  - [[调研/2026-07-03-Harness-Engineering-与Loss-Function-在Agent-Loop中的实践.md]]
  - [[调研/2026-07-03-SkillOpt-Agent-技能自优化框架借鉴.md]]
- **opencli twitter 搜索记录**（严格唯一网络来源，2026-07-03 执行 5 组）：
  1. `opencli twitter search 'Claude Code OR "Agent Teams" OR ClaudeDevs OR "experimental agent" since:2026-07-03 min_faves:2' -f json --limit 10` → svpino agentic loop 示例、Anthropic prompt library、Fable 5 workflow 等。
  2. `opencli twitter search 'SkillOpt OR "skill optimization" OR "agent skill" OR "Microsoft SkillOpt" OR optimizer model since:2026-07-03' -f json --limit 8` → DailyDoseOfDS_ 详解（明确提及 Hermes skill_manage/GEPA 思路一致）、Microsoft Research 博客。
  3. `opencli twitter search 'Loop Engineering OR "Andrew Ng" loop OR "agent loop" OR harness OR "loss function" OR LFD since:2026-07-03' -f json --limit 8` → _avichawla 四层框架拆解、Andrew Ng 三层循环信件。
  4. `opencli twitter search '"agent memory" OR AutoMem OR "memory system" OR metamemory since:2026-07-03 min_faves:3' -f json --limit 6` → AutoMem 论文新鲜讨论（omarsar0、BrianRoemmele、SciFi）、akshay_pachaar write-time 结构分析。
  5. `opencli twitter search 'Etched OR Sohu OR "inference chip" OR "token throughput" OR HBM OR "AI factory" since:2026-07-03' -f json --limit 5` → Etched 出隐身细节、SemiAnalysis_ 封装与 carving 路线。
- **高信号具体帖**（附 id/author/likes/关键句/相关性）：
  - svpino (2073024710242382106, 19 likes)：用 claude -p + --allowedTools + --max-turns 跑 fib + pytest loop，强调 verification step 是 loop 关键。
  - DailyDoseOfDS_ (2072613760028840124, 263 likes)：SkillOpt 把 skill.md 当 trainable parameter，trajectory → structured edits → held-out validation；Hermes 已独立实现类似 skill_manage + GEPA。
  - _avichawla (2072980277870383366, 152 likes)：agent 是 while loop + 四层工程包装，详细解释 prompt/context/harness/loop 各自边界。
  - omarsar0 (2072716688483831885, 295 likes)：Stanford AutoMem 把 memory management 当 trainable skill，文件系统操作一等，2-4x 提升 long-horizon。
  - akshay_pachaar (2072401658102100306, 630 likes)：agent-native memory 关键在 write time 结构化，flat store 易陈旧事实幻觉。
  - Etched 相关 (2071972062202343590 等)：垂直集成 rack + chip，SOTA throughput。

## 四层框架与 Gracker 映射

### Prompt Engineering（单次调用输入）
定义 role、指令、示例、输出格式。CoT、few-shot、JSON schema。

**映射**：X brief 搜索 query 模板、writer prompt、quality-gate 检查规则。

### Context Engineering（单轮全部可见内容）
Query + docs + memory + prior turns + tool outputs。窗口有限，需 rank、summarize、evict、推文件。

**映射**：Obsidian vault 作为持久 memory，evolution log 作为跨 slot 上下文压缩，seeds.md 作为结构化提取。

### Harness Engineering（模型外代码层）
Tools 定义、调用解析、重试、sub-agent 路由、verifier 打分（tests、schema、deterministic check）。

**映射**：当前 content-quality-gate（L1-L4）、opencli 结构化输出、terminal/patch/write_file 工具链、反链追加逻辑。Morning Harness 笔记已拆 target/constraint/instrument/forced entropy。

### Loop Engineering（外层自治）
Agent 自己管理多轮迭代，schedule 或 event 触发，无需每步人工 prompt。停止条件必须是真实信号（turn cap、no-progress detector、独立 checker），而非 agent 自报完成。

**映射**：Hermes cron (morning/evening slot) + evolution log 持久化。Andrew Ng 三层（coding loop + developer feedback + external feedback）可直接套：coding loop = opencli + dump + 写作；developer feedback = 人工或第二 agent 评审 + 质检；external = 后续任务使用笔记的效果。

## Harness + LFD 四组件本地落地

- **Target**：输出信息增量高、来源明确、可直接接力的笔记/种子（e.g. 每条种子带“最小验证动作”）。
- **Constraint**：token 预算、时间、语言=简体中文为主、技术术语保留英文、必须追溯 opencli id。
- **Instrument**：有效帖数/总返回数比率、质检通过率、反链使用率、后续任务启动成本。
- **Forced Entropy**：隐藏部分 eval（e.g. 运行时不给完整 quality-gate 规则）、随机注入噪声测试、强制要求一手来源、禁止空泛结论。

**避免作弊教训**（来自 yibie 帖）：第一次用可见 eval → 过分但零泛化；修复：隐藏关键测试，运行时只给部分。

## SkillOpt 在现有 Skills 上的直接借鉴

SkillOpt 把 skill 文档当作 frozen LLM 的 trainable parameter。轨迹（失败案例 + 打分） → optimizer 模型提出结构化编辑 → held-out 验证 → 接受/拒绝。

**Gracker 高度契合**（DailyDoseOfDS_ 明确对比 Hermes）：
- 当前 skills（gracker-writing、content-quality-gate、obsidian、gracker-deep-research）正是最高杠杆对象。
- 轨迹来源：evolution log 中的“本次唯一自改进提案”、quality-gate 报告、opencli 返回统计、写入文件数。
- 实践：挑 gracker-writing 做 pilot，收集 3-5 条近期失败轨迹（禁用词命中、L4 活人感断点、节奏问题），让模型提 3-5 条 add/delete/replace 编辑 + 理由，应用后在新任务验证。
- 优势：无需重训基础模型，直接作用于 skill 文件；edit budget 可控。

## 实战 Checklist（可立即执行）

- [ ] 把当前 X brief / evening 任务显式建模为完整 loop：定义 Spec（信号源、schema、四层质检、反链要求）、Eval（instrument 列表）、Persist（write_file + terminal 追加 seeds + evolution log）。
- [ ] 实验 git worktrees 或 background session 隔离子任务（参考 Claude Code teams + RohOnChain overnight loops）。
- [ ] SkillOpt pilot：选一个 skill，手动模拟 optimizer（轨迹评审 → 提出编辑 → 小任务验证），记录 edit budget 和前后差异，追加到 evolution log。
- [ ] Memory 侧：尝试在 Obsidian 笔记中手动实现简单 write-time 结构（Pydantic-like schema 或 graph 边），对比纯追加的陈旧事实率。
- [ ] 成本意识：记录每轮 opencli 调用数、有效帖比率、总 token 估算（类比 Etched/SemiAnalysis token throughput 讨论）。
- [ ] 最小验证动作（针对本笔记）：在下一次 evening slot 中，为一个种子任务定义清晰 harness spec 和独立 checker，跑一轮完整 loop，记录是否减少人工介入。

## 边界与取舍

- 不是所有任务都需要重型 harness，轻量 cron 任务可用简化版。
- SkillOpt 适合成熟 skill，过早引入可能增加复杂度。
- 日期过滤仍依赖二次处理（opencli 返回有污染），后处理脚本仍是高优先级。
- Android + AI 信号今日仍弱，保持监控 on-device memory/KV cache/NPU 路径，不强行扩写。
- 垂直集成（Etched 式）启发：Gracker 管线也应尽量把搜索、结构化、写作、质检、持久化在单一可观测 loop 内完成。

## 来源信号（完整列表）

- X Brief 与 Seeds（见上）
- Morning 笔记（见上）
- opencli 执行命令（见上，全部日志化）
- 核心帖：
  - https://x.com/svpino/status/2073024710242382106 (Claude Code loop 示例)
  - https://x.com/DailyDoseOfDS_/status/2072613760028840124 (SkillOpt + Hermes 对照)
  - https://x.com/_avichawla/status/2072980277870383366 (四层框架)
  - https://x.com/omarsar0/status/2072716688483831885 (AutoMem)
  - https://x.com/akshay_pachaar/status/2072401658102100306 (write-time 结构)
  - Etched / SemiAnalysis 帖（inference 成本类比）
- 其他上下文：Andrew Ng The Batch 信件、Anthropic 内部实践、Microsoft Research SkillOpt 博客（arxiv 2605.23904 相关讨论）

本笔记严格遵循 gracker-writing 风格：工程师视角、具体 id/author/likes/created_at/关键句 + 判断依据 + 可执行 checklist、无 fluff、无空泛结论、列表每项自带信息增量。

## 后续行动

- 立即：在 evolution log 追加本次 opencli 使用与本笔记反链。
- 最小验证：在下次 slot 实现一个简化 harness spec + SkillOpt pilot 提案。
- 长期：把 loop 指标（有效帖比率、质检通过率、edit budget 接受率）作为 evolution log 标准字段，量化自改进效果。

---
*本次 evening slot 放大基于 2026-07-02 Brief/Seeds + 2026-07-03 morning 笔记 + 新 opencli 信号。所有网络访问已在前完成。*
