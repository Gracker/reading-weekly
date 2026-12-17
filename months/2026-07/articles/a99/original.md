# 并行 Sub-Agent 在 Gracker 研究 workflow 中的工程实践

## 执行摘要
**本次产出文件**：
- [[调研/2026-07-06-并行Sub-Agent在Gracker研究workflow中的工程实践.md]]（本报告）
- 追加反向引用到 [[Hermes 定时任务/X-每日简报/2026-07-05-X-seeds_Claude-Code-Agent-Engineering.md]]
- 参考并深化：[[DeepResearch/2026-07-05-AI-Agent-并行编排与工具可靠性-研究材料/master-research.md]]、[[DeepResearch/2026-07-06-Fable-5-Prompt-迁移-Gracker-Skills-研究材料/master-research.md]]
- X 来源：[[Hermes 定时任务/X-每日简报/2026-07-05-X-Hot-Brief_Claude-Code-Loop-Engineering-Fable5.md]]、[[Hermes 定时任务/X-每日简报/2026-07-05-X-seeds_Claude-Code-Agent-Engineering.md]]

**1-4 条最关键发现/信号**：
- tom_doerr 系列（07-05）：165 个专属 AI sub-agents 覆盖 Claude Code 全 SDLC，包括自动化代码/安全/设计审查、spec-driven TDD 强制执行、原生 session hub 统一管理 Codex/Claude Code 会话（帖 id 2073596248439820472 等，likes 72-109）。
- Agent 四层框架（_avichawla，高互动 1549 likes）：agent = while loop + prompt / context / harness / loop 工程。每层职责清晰：prompt 影响单次推理；context 需 rerank/evict/summarize；harness 含工具定义/路由/verifier；loop 自主触发 + 停止信号（turn cap、no-progress 检测、独立 completion check）。
- Fable 5 迁移与并行结合：25k+ 词 system prompt 泄露（github asgeirtj/system_prompts_leaks，Axel_bitblaze69 帖）可 selective paste formatting + search rules 到 sub-agents；context-to-image OCR hack 降成本 ~70%；sub-agents 可独立加载这些 rules 提升一致性。
- Gracker 映射价值：X 搜索簇、帖提取/合成、质量质检（content-quality-gate）、Obsidian 写入 + evolution log 更新 可并行作为 sub-tasks；结合 opencli 作为核心工具 harness，AGENTS.md narrow core + skills at edges 原则。

**主要 takeaway**：当前 AI tooling 信号强烈指向 sub-agent 模块化 + 可靠 harness/loop。从单代理串行 cron 进化到并行 sub-agent workflow，是 Gracker 研究管线（X 信号消费 + 落盘 + 写作 + 质检 + 记忆）的自然下一层工程实践。可直接借用 tom_doerr 任务分解模式 + Fable instruction 骨架 + 四层框架，实现更高覆盖度、更低总延迟、更好失败隔离和交叉验证。严格遵守 AGENTS.md，避免破坏 prompt caching 或扩大 core。

**本次任务自改进点**：在本次并行映射中强化了“独立上下文 + 交叉验证 + 指标记录”（时间/token/信号数/覆盖），为下轮 pilot 准备 prototype 脚本。


## 问题定义与为什么值得做
Gracker 自主研究管线（cron evening/morning slot）当前主要串行：读取 AGENTS + evolution + X brief/seeds → opencli 搜索 → 研究 dump/落盘 → 写作 + 四层质检 → Obsidian 记忆 + 反链 → evolution log。

从 2026-07-05 X 信号（tom_doerr 165 sub-agents 全 SDLC 实践）和 07-05 DeepResearch（并行编排与工具可靠性）可见，Claude Code 生态已从单模型对话转向专用 sub-agent 模块化 + harness 可靠性。_avichawla 四层框架提供了清晰的拆解语言。

对 Gracker 的直接价值：
- 覆盖度：多个搜索簇（AI agent / tooling / infra / Android+AI）并行，避免串行遗漏。
- 可靠性：独立 sub-agent 失败不影响整体；verifier（quality-gate）独立于 maker。
- 成本/时延：并行执行 + Fable 式 context 管理 + 停止条件，降低长运行 token 浪费。
- 自指：管线本身就是 agent loop，可用相同框架迭代自身（skills at edges）。

本地已有积累（DeepResearch parallel/Fable、调研 loop/harness/MCP/Obsidian 记忆、AGENTS.md），本次聚焦缺失的“具体 primitives 提取 + Gracker workflow 映射 + 最小 pilot checklist”。

## tom_doerr Sub-Agent 实践提取（一手信号）
2026-07-05 tom_doerr 系列帖（opencli twitter search + thread 确认）：
- 165 个专属 sub-agents 覆盖软件开发生命周期全流程（id 2073596248439820472，73 likes）。
- 具体应用：自动化代码审查、安全审查、设计审查（另一帖 18 likes）。
- Spec-driven development + TDD 强制执行，适用于 Claude Code 和 Codex（15 likes）。
- 原生 hub 统一管理 Codex 和 Claude Code CLI 会话（109 likes）。
- 其他：文档审计、equity investors/traders 专用 skills 等。

关键模式（非抽象框架）：
- 任务分解到专用 skills/persona。
- 明确 handoff 和闭环（review → fix → verify）。
- Session hub 管理状态和上下文切换。
- 强调“实际使用”和“过去一周还会不会用”这类现实考量（thread 回复）。

这些直接映射 Gracker 研究阶段：
1. 搜索 sub-agent（opencli twitter search 不同簇 + thread 跟进）。
2. 提取/合成 sub-agent（结构化 id/author/created_at/likes/key points + 相关性评分）。
3. 质量/质检 sub-agent（content-quality-gate L1-L4 + gracker-writing 自查）。
4. 落盘/记忆 sub-agent（写入 Obsidian + wikilinks + backref）。
5. 报告/ evolution sub-agent（汇总 + 1 个自改进提案 + log）。

## 四层工程框架落地到 Gracker 管线
基于 _avichawla 帖（id 2072980277870383366，opencli thread 提取） + Fable 迁移 + AGENTS.md：

**Prompt engineering**（单次输入层）：
- 当前 gracker-writing + DeepResearch 模板 + selective Fable formatting/search rules（behavior first → tools → formatting → limits with examples）。
- Sub-agent 专用 prompt：e.g. “你是 X 信号研究员，只输出结构化 JSON + 相关性评分 + Gracker 映射”。
- 避免全量 Fable（尊重 narrow core），只 paste 关键节作为 skill 文件。

**Context engineering**（记忆/状态层）：
- Per sub-agent 独立上下文：用 Obsidian note 作为 write-time 结构化内存（raw signals → processed dump → experiment result）。
- 管理 context rot：rerank/summarize 高信号帖；evict 旧日期内容。
- 跨 sub-agent 共享：主 loop 提供 seeds/brief wikilinks + master-research；sub-agent 输出追加 backlinks。
- Fable memory rules + local Obsidian 实践结合：从聊天/文件历史生成 memory，支持搜索。

**Harness engineering**（工具/路由/verifier 层）：
- 工具定义：opencli twitter search/thread（#1 强制）、file tools（read_file/search_files/write_file/patch）、terminal（background 并行）、obsidian skill。
- 路由：主 session 拆分 sub-tasks，派发（或 background=true 并行）。
- Verifier：独立 content-quality-gate + gracker-writing 检查；completion check（“是否覆盖所有种子？信号数/覆盖度是否达标？”）。
- 重试/容错：sub-agent 失败只重试该阶段；cross-validate（两个 sub-agent 结果对比）。
- 与 MCP/终端可靠性类比（本地 DeepResearch 积累）：命令索引 + 就绪评分 + 副作用检测。

**Loop engineering**（外层自主层）：
- 触发：cron（morning/evening slot）或事件（新 X brief 就绪）。
- 停止信号：turn/token cap、no-progress 检测（连续无新信号）、独立 completion check（verifier 通过 + 反链追加 + evolution 记录）。
- 自主：sub-agent 可建议下一步（e.g. “此信号需补充 inference 搜索”），主 loop 决策。
- 强调 upfront 设置目标和停止条件，让它跑（_avichawla）。

整体：agent = while loop + 四层包装。模型在中间，不与其他层竞争。

## 与 Fable 5 Prompt 迁移的结合（深化）
Fable 5 25k+ 词 prompt（github leak，opencli thread 确认）像工程文档：
- Behavior & Safety First（最高优先）。
- Tone & Formatting：warm/kind/constructive；prose 优先，避免过度 bullets（报告才用结构）。
- Tools & Search：优先 internal，复杂用 agentic 多调用。
- Limits + examples。

Gracker 迁移策略（已部分在 07-06 Fable DeepResearch 和调研笔记）：
- Selective paste 到 sub-agent prompts/skills（formatting + search rules 优先）。
- Sub-agents 加载后，输出更 sharp、一致性高、少 fluff（与 gracker-writing 目标重合）。
- 成本：结合 OCR hack 或本地轻量 verifier 控制长上下文。
- 验证：baseline vs 迁移后，用 content-quality-gate + 人工判断“sharper”；记录 token/质检分数。

并行 sub-agent 可各自加载不同 Fable 节（e.g. 一个专注 formatting，一个专注 search），实现专业化。

## 实际 Primitives 与 Pilot Checklist
从信号 + 本地研究提取可落地 primitives：
- 任务分解：按阶段或关键词簇拆 3-5 个 sub-tasks。
- 独立上下文：每个 sub-agent 自己的 prompt + seeds 切片 + Obsidian 工作区。
- 并行执行：terminal background=true 多进程，或多 Claude/Codex 会话；或 future 多实例。
- 结果聚合：主 loop 收集输出，交叉验证（一致性/覆盖/新信号）。
- 报告：结构化（id/来源/判断/Gracker 映射）；自动追加 wikilinks + backref。
- 指标记录：总时间、总 token、各 sub 耗时、有效帖数/总返回数、覆盖度（种子命中）、失败恢复。
- 停止与观测：cap + no-progress + verifier pass 作为完成。

**最小 Pilot Checklist（下次 slot 可立即执行）**：
1. 选 2-3 个 sub-tasks（e.g. “Claude Code sub-agents 搜索 + 提取”；“Fable 迁移规则应用 + 实验”；“四层框架映射检查”）。
2. 为每个写独立 prompt/skill 文件（基于 Fable selective + 当前模板）。
3. 用 terminal background 模拟并行执行（或串行记录时间对比）。
4. 每个 sub 独立读写 Obsidian note + 运行 content-quality-gate。
5. 主 loop 聚合、交叉验证、写汇总 note + 追加 seeds backref + 更新 evolution。
6. 记录指标到 note 和 evolution log。
7. 评估 vs 串行：覆盖是否↑、总时延↓、token 效率、可靠性（失败隔离）。

预期收益：更高信号密度、更少遗漏、管线自改进数据飞轮。

## 与 AGENTS.md 和现有管线对齐
严格遵守：
- Prompt caching sacred：sub-agent prompt 独立，不 mid-conversation mutate core。
- Narrow core, capability at edges：opencli / file tools / obsidian skill / quality-gate 作为 edges；sub-agent 是 skills/plugins 扩展。
- E2E validation：每个 sub 有 completion check + 整体 verifier。
- Engineer perspective：所有输出具体 id/author/likes/created_at/命令/路径/判断依据；无 fluff；列表自带信息增量。
- 一次交付自洽：本 note 作为完整单元，可评审。

与之前 DeepResearch（并行编排工具可靠性、Fable 迁移）无缝衔接：sub-agent 正是解决工具可靠性（verifier）和并行编排（handoff）的方式。

## 成本与 Infra 类比（Android + AI 交叉）
- Inference：prefill/decode 优化 + XBM 内存专利 → 长运行 agent loop 的 token/带宽瓶颈。
- 上下文管理：Fable OCR + per-sub context → 类比 Android DRAM/KV cache/带宽对长进程影响。
- 观测：用 Perfetto-style 思维记录 agent loop 的 token 时间线、内存 footprint、并行度。
- Android 17 Gemini：端侧 AI 特性可作为 agent “computer use” 入口实验（scrcpy + MCP），但今日信号仍以通用 tooling 为主。

Gracker 背景使这些类比特别 actionable。

## 来源信号
- X Hot Brief: [[Hermes 定时任务/X-每日简报/2026-07-05-X-Hot-Brief_Claude-Code-Loop-Engineering-Fable5.md]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-07-05-X-seeds_Claude-Code-Agent-Engineering.md]]
- DeepResearch 并行: [[DeepResearch/2026-07-05-AI-Agent-并行编排与工具可靠性-研究材料/]]
- DeepResearch Fable: [[DeepResearch/2026-07-06-Fable-5-Prompt-迁移-Gracker-Skills-研究材料/]]
- AGENTS.md: /Users/chris/AGENTS.md（工程协作者哲学、narrow core、skills at edges、E2E）
- opencli 使用记录：twitter search "sub-agents OR ... since:2026-07-04 min_faves:3" + thread 2073596248439820472 + 2072980277870383366 等（#1 强制网络来源，无 xurl）
- 其他本地: 调研/ 多篇 loop/harness/MCP/Obsidian 笔记、gracker-writing + content-quality-gate 原则

## 实验记录与下一步
- 本次 opencli 调用已执行并记录于本 note 和 evolution log。
- 反向引用已通过 terminal 追加到 seeds。
- Pilot 建议在下次 morning/evening slot 实施，记录真实 metrics。
- 潜在内容放大：可进一步产出 X thread draft 或 WeChat 稿，基于此 note（用 gracker-writing 精修）。

**本次唯一自改进提案**（延续前次并行提案）：实现轻量 opencli 后处理 + 并行编排 prototype（Python/jq 脚本或 terminal background 包装）：查询后自动结构化提取并行分发到 sub-task 脚本；sub-task 完成后自动聚合 + 质检 + backref；evolution log 自动追加“sub-agent 模式 metrics”（有效帖数比率、并行 speedup、覆盖增量）。下次 slot pilot 并量化收益，便于持续调优。符合 AGENTS.md 一次交付 + 工程自洽原则。

---
*所有 Obsidian 内容使用简体中文；技术术语保留英文；严格 opencli primary；遵循 gracker-writing（工程师视角、具体细节、呼吸感、信息增量列表、无 fluff）；执行摘要先行；描述性文件名。*
