# Agent Loop Engineering、记忆系统与 J-space 在 Gracker 研究 workflow 中的工程实践

## 执行摘要

**本次产出文件**：
- [[Hermes 定时任务/X-每日简报/2026-07-06-X-Hot-Brief_Loop-Engineering-Agent-Memory-Infra.md]]
- [[Hermes 定时任务/X-每日简报/2026-07-06-X-seeds_Loop-Engineering-Agent-Memory-Infra.md]]
- [[DeepResearch/2026-07-07-Agent-Loop-Memory-Jspace-Gracker实践-研究材料/00-local-context.md]]
- [[DeepResearch/2026-07-07-Agent-Loop-Memory-Jspace-Gracker实践-研究材料/01-dump-loop-engineering.md]]
- [[DeepResearch/2026-07-07-Agent-Loop-Memory-Jspace-Gracker实践-研究材料/02-dump-agent-memory-obisidian.md]]
- [[DeepResearch/2026-07-07-Agent-Loop-Memory-Jspace-Gracker实践-研究材料/03-dump-memory-jspace-carmack.md]]
- [[DeepResearch/2026-07-07-Agent-Loop-Memory-Jspace-Gracker实践-研究材料/master-research.md]]
- 本报告：[[调研/2026-07-07-Agent-Loop-Engineering-记忆系统-Jspace-Gracker实践.md]]
- 反向引用已追加到 seeds 文件。

**1-4 条最关键发现/信号**：
- Fable 5 + Anthropic workshops 推动 self-improving agent loop 从 prompt 转向 harness + eval + 主动记忆；本地 Gracker 管线可直接映射并优化（已有并行 sub-agent 基础）。
- AutoMem 让 32B 模型长任务性能 2-4x，通过主动 write/search/clean 记忆；Obsidian vault + Claude Code 第二大脑提供现成持久后端（Karpathy 实践信号）。
- John Carmack：推理权重确定性访问使 NAND flash 比 HBM 便宜 100x+，split memory 可行；J-space 提供模型内部“全局工作空间”审计路径。
- 强类比 Android perf：内存层级、带宽、KV cache、长运行功耗；Gracker 研究 agent 的 dump/合成/迭代正需这些可靠性机制。

**主要 takeaway**：
Agent 工程核心已从单轮提示转向可靠 loop + harness + 主动记忆持久化 + 可审计内部状态。Gracker 作为研究 workflow 的 agent 化实现，正好处于高信号窗口：用最新 Fable/Obsidian/Carmack 信号迭代现有并行 sub-agent 和 obsidian 技能，可显著提升 token 效率、知识复利和长 horizon 可靠性。内存成本和可审计性是长运行 agent 的硬约束，与 Android 系统性能分析高度同构。

**本次任务自改进点**：
严格按最新 seeds 聚焦补充（避免重复本地已有 loop/parallel 笔记）；输出含最小验证动作和 checklist，便于立即落地实验。


## 问题与场景
Gracker 定时任务和研究 pipeline 本质是一个长运行、多步骤的 agent workflow：从 X brief/seeds 提取信号 → 规划子问题 → opencli 搜索 + dump → 合成 master → 质检 + 写作 → 进化 log 迭代。

当前痛点：简单 prompt 循环容易 token 浪费、无可靠停止条件、记忆被动（每次重置上下文）、内部状态黑箱、内存/成本不可预测。最新 X 信号（07-06）提供了清晰的工程化方向。

本文基于本地调研笔记（高覆盖 loop/harness/sub-agent/memory/Obsidian）和 2026-07-06 X seeds/brief，补充最新机制细节，输出可落地的 checklist 和类比。

## Loop Engineering：从 prompt 到 harness + eval + self-improving

### 最新信号
Anthropic 发布 5 个 workshop，直接覆盖自改进 agentic 系统构建：
- Ship first agent
- Build memory
- Make autonomous
- Proactive agent
- Self-improving (tools, skills)

Fable 5 成为核心工具。社区实践显示：用 Fable 审计现有 agent workflow 本身，能发现 reviewer 浪费 token、重复劳动等问题，通过生成 review package、合并 review、运行 autoresearch loop（25 次实验），将运行时间降 50%、token 成本降 60%。

Karpathy 强调：大多数 agent 死于弱 harness 而非弱模型。规则包括停止单纯迭代 prompt、让 loop 能删除自己工作重来、eval 是核心（没有评测，优化只是感觉）。

Obsidian + Claude Code 第二大脑实践：指向本地 vault 文件夹，drop raw 文章/PDF/transcript，agent 自动更新 summaries、cross-references，实现知识复利而非每次重置。

### Gracker 落地
Gracker 现有并行 sub-agent 笔记和 Fable prompt 迁移笔记已打下基础。

**更新 checklist**（基于最新信号）：
1. 目标驱动 loop：明确 goal + routines（搜索簇 → dump → 合成 → 质检 → 写入）。
2. 停止/恢复条件：no-progress 检测（连续 N 轮无新信号）、独立 completion verifier（检查 master 是否覆盖 seeds 所有点）、budget control（token/时间上限）。
3. Harness 轻量化：移除不必要 reminder，依赖模型能力 + 外部 eval。
4. Self-improving 层：让 sub-agent 审计自身 harness（例如 token 浪费点），输出优化建议，记录到 evolution log。
5. Obsidian 集成：所有 dump/research 自动 curate 到 vault，带 tags 和 cross-ref。

**最小验证动作**：
- 用 Claude Code / Codex 定义一个完整 research loop（基于本 seeds），跑 2 次，记录前后 token 消耗、失败恢复时间、一致性。
- 集成 /loop 风格命令或等效脚本到本地工具链。

与本地 2026-07-06 并行 sub-agent 笔记、Fable-5 迁移笔记形成闭环。

## Agent Memory：从被动上下文到主动 curate + 持久后端

### 最新信号
AutoMem 论文：代理不仅接收更大 context，而是学会写笔记、搜索记忆、清理无用信息。在长游戏任务上，32B 开放模型性能提升 2-4x，无需改变游戏技能。

Hindsight 等工作强调结构化：保留、回忆、反思。

Agent-native memory 系统不是简单 RAG，而是数据管理系统，拆成 4 模块：
- 表示与存储
- 从交互抽取有用信息
- 检索与路由
- 维护、更新、清理

不同任务瓶颈不同：有些卡检索精度，有些卡更新正确性或长期稳定性。

Karpathy/社区实践：用 Obsidian vault 作为第二大脑，Claude Code 直接操作文件夹，生成结构化 wiki，知识持续累积。

### Gracker 落地
本地已有 Agent-Memory 持久层、Obsidian 作为 agent 持久记忆层笔记。

**集成路径**：
- Curate sub-agent：从 X brief/seeds/dump 提取关键点 → 生成带 frontmatter 的 vault note（tags: loop, memory, gracker 等）。
- Retrieve：在新研究任务前，先 query vault 相关历史（例如之前 loop 实验数据）。
- Evict/Reflect：定期脚本清理旧记忆，生成 summary reflect 笔记。
- 第二大脑：所有研究材料自动进入 vault raw → processed 流程。

**4 模块 checklist for Gracker**：
- 存储：Obsidian markdown + frontmatter + wikilinks。
- 抽取：opencli 结果 + researcher dump 自动结构化。
- 检索：obsidian skill + 简单 semantic query（或 tags + rg）。
- 维护：时间衰减 + 重要性评分 + 定期 cleanup。

**最小验证动作**：
- 实现 curate 脚本（输入 seeds/brief → 输出 vault notes）。
- 在 3 个长任务上对比 recall 提升和上下文 token 节省。

这直接放大 obsidian skill 和研究管线持久化能力。

## 推理内存层级 + J-space：成本、稳定性和可审计性

### Carmack 信号
推理与训练内存需求不同。权重访问确定性强，可用 NAND flash（100x 更便宜），容忍 cold start，只要带宽满足连续读。

Split memory 或 flash 模拟 RAM 接口可行。Agent elbow grease 管理 scratchpad 传输。

市场背景：HBM 需求因 agentic AI 大增，DRAM 缺口；SGLang 等 disagg serving 优化成本。

### J-space 信号
Anthropic 研究：语言模型有类似大脑全局工作空间的 J-space。只有少量信息可报告、引导、用于推理。

可用于读/审计/塑造模型“正在想什么”。对 interpretability、安全、多代理共享有直接价值。视频和论文展示 parallels to minds。

### Android Perf 类比与 Gracker
- DRAM 带宽 / KV cache / 长上下文 → agent loop 中的 memory access 模式。
- Flash vs RAM 持久化 → research dump / master / vault 存储策略。
- 功耗与稳定性 → 长运行 agent 的 token 预算、失败恢复。
- Perfetto 观测 → 可在 agent harness 中加入 memory trace 风格 logging。

**J-space 在 harness 中的应用**：
- Verifier 捕获“隐藏”推理路径（类似 J-space 不可报告部分）。
- 暴露内部状态给 loop（可引导部分）。
- 多 sub-agent 共享 workspace。

**TCO / 类比 checklist**：
- 收集当前 HBM vs NAND 成本/带宽数据。
- 估算 Gracker 规模下（多次迭代 + 大 context）权重/中间状态加载成本占比。
- 设计 split：热数据 HBM/ RAM，历史 dump 用 flash-like（vault）。
- J-space 实验：prompt 引导“可报告思考”，对比输出质量和可审计性。

本地 AI 推理优化笔记提供起点，本次补充具体 Carmack 机制和 J-space 审计路径。

## 整体判断与边界
本地覆盖已非常扎实（loop、harness、sub-agent、Obsidian memory 多篇实践笔记），07-06 信号主要补充机制细节和最新 tooling（Fable workshops、AutoMem 性能数据、Carmack 经济学、J-space 审计）。

**核心判断**：Gracker 的优势在于已有 agent 化研究管线 + Obsidian 持久层。现在是把最新“harness > prompt + 主动记忆 + 可审计 + 内存经济学”原则系统性嵌入的最佳窗口。预期收益：token 节省 30-60%（参考社区案例）、知识复利加速、长任务可靠性提升。

**边界**：
- 不是模型发布新闻，而是工程可靠性问题。
- Android 类比是启发，不是直接移植（移动端 vs 云端 infra 差异）。
- 实验需记录真实数据（token、时间、成功率），避免感觉驱动。
- J-space / interpretability 目前仍以研究为主，落地到本地 harness 需小步验证。

## 来源信号
- X Brief: [[Hermes 定时任务/X-每日简报/2026-07-06-X-Hot-Brief_Loop-Engineering-Agent-Memory-Infra.md]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-07-06-X-seeds_Loop-Engineering-Agent-Memory-Infra.md]]
- 开放数据：opencli twitter 多簇搜索 + thread（具体 id 见 dumps）。
- 本地：调研/ 和 DeepResearch/ 相关笔记（见 Phase 0）。

## 下一步行动建议
1. 立即执行 3 个最小验证动作，记录数据到 evolution log。
2. 更新 Gracker skills/prompts 融入新 checklist。
3. 下一轮 brief 跟踪 Fable workshop 内容和 HBF/内存 fab 进展。
4. 考虑为 Gracker 增加 memory curate sub-agent 作为独立技能。

结尾克制：以上基于 07-06 信号和本地资产的合成判断。实际效果以实验数据为准。
