# Fable 5 多代理成本优化与 Gracker 并行 Workflow 放大实践

## 执行摘要

**本次产出文件**：
- [[调研/2026-07-08-Fable-5多代理成本优化-Gracker并行Workflow-放大实践.md]]（本放大实践笔记）
- 已使用 opencli 抓取关键线程详情（记录于下文）
- 已追加反向引用到 [[Hermes 定时任务/X-每日简报/2026-07-07-X-seeds_Fable-5-多代理成本优化.md]]
- 参考 morning 研究材料：[[DeepResearch/2026-07-08-Fable-5多代理Gracker实践-研究材料/]] 及主报告 [[调研/2026-07-08-Fable-5多代理成本优化与Gracker并行Workflow实践.md]]

**1-4 条最关键发现/信号**：
1. ClaudeDevs 官方帖确认两种模式：Advisor（Sonnet 5 executor 轻调用 Fable 5 指导，大部分 tokens 按低 executor 费率）；Orchestrator（Fable 5 规划并委托 Sonnet 5 workers 执行，大部分 tokens 按低 worker 费率）。BrowseComp 96% 性能仅 46% 成本，SWE-bench ~92% at 63% 成本。
2. 用户社区实践：Fable 拥有 loop（目标、chunks、diff review、可验证退出），Sonnet workers 做具体工作；强调 sub-agents 独立缓存与状态隔离，避免重复付费。Loop engineering 用户直接关联。
3. Antidoom（liquidai）开源方法：将 reasoning model doom loop 率从 10.2%-22.9% 降至 1%-1.4%，greedy sampling 胜出，训练快，完全开源。适用于长运行 agent loop 的 verifier/停止信号。
4. Gracker 直接放大点：orchestrator 分配搜索簇（opencli）、dump 合成、写作+质检等 sub-tasks；workers 用独立 session 执行；结合 Antidoom 思路强化 cron loop 可靠性；严格遵守 AGENTS.md（per-conversation prompt caching sacred、core narrow waist、skills at edges）。

**主要 takeaway**：
Fable 5 advisor/orchestrator + sub-agent 独立缓存是现成的高性价比并行模板，可直接移植到 Gracker 研究管线（morning/evening slot），通过现有 skills/CLI 扩展实现低成本、高可靠性长运行研究，而非依赖单一强模型。成本可控 + loop 修复 + 独立上下文 = 管线可持续放大。所有扩展必须走 edges（skills/plugins/CLI），E2E 记录 token/完成率/loop 率/缓存命中。

**本次任务自改进点**：
强化 thread 结构化提取（id、text、likes、user patterns）到 dump 格式，便于后续 synthesis；evolution log 追加“放大实践”专用跟踪字段（pilot 命令、实际 token 节省估计、cache 命中观察）。


## 信号来源与证据（opencli 作为首要网络工具）

本次放大严格优先使用 opencli（#1 强制规则），补充 morning 研究材料和 X brief/seeds 的高信号帖。

**opencli 执行记录**（terminal 命令，日志化）：
- `opencli twitter thread 2074606058128224365 --format markdown`：ClaudeDevs advisor 模式主帖 + 用户回复（Fable 作为 consultant、orchestrator 委托、loop engineering 关联、独立 sub agents 实践）。
- `opencli twitter thread 2074494130126811473 --format markdown`：liquidai Antidoom 发布帖 + 社区反馈（小模型 loop 问题、agent 适用性）。
- `opencli twitter search "Fable 5 OR Fable5 advisor OR orchestrator OR sub-agent cache since:2026-07-07" --format json --limit 5`：确认 orchestrator 第二帖（id 2074606061567574181，Fable 规划委托 workers，大部分 token 低费率）及其他用户确认。

**关键帖证据摘录**（结合 brief/seeds）：
- ClaudeDevs (id 2074606058128224365, 22k+ likes)： "Use Fable 5 as an 'advisor.' An executor (Sonnet 5) calls Fable 5 for guidance. Most tokens are billed at the lower executor rate."
- ClaudeDevs orchestrator 帖 (id 2074606061567574181)： "use Fable 5 as an orchestrator. Fable 5 plans and delegates to workers (Sonnet 5). Most tokens are billed at the lower worker rate."
- 用户 jackhnels 等：Fable owns the loop (goal, chunks, diff review, verifiable exit)，Sonnet workers typing；advisor 每任务 steering ~once。
- liquidai Antidoom：LFM2.5-2.6B 10.2% → 1.4%；Qwen3.5-4B 22.9% → 1% (greedy 胜出)。视频展示 loop 减少。
- 其他：用户用 Fable + sub agents 降低成本，强调 context 管理与长 horizon 可靠性。

来源 wikilinks：
- [[Hermes 定时任务/X-每日简报/2026-07-07-X-Hot-Brief_Fable-5-多代理成本优化.md]]
- [[Hermes 定时任务/X-每日简报/2026-07-07-X-seeds_Fable-5-多代理成本优化.md]]
- Morning 深度报告 [[调研/2026-07-08-Fable-5多代理成本优化与Gracker并行Workflow实践.md]]

## Fable 5 模式拆解与 Gracker 映射

**Advisor 模式**（轻指导，成本优化核心）：
- Executor (Sonnet 5 等便宜模型) 在关键判断点调用 Fable 5。
- 大部分 token 按 executor 低费率计费。
- 适合 Gracker sub-task 中的规则检查、边界判断、content-quality-gate、handoff 验证。
- 用户反馈：advisor 每任务 steering 极少，节省显著。

**Orchestrator 模式**（规划+委托）：
- Fable 5 负责整体规划、任务分解、委托 workers。
- Workers (Sonnet 5) 执行 token-heavy 工作（搜索、合成、写作）。
- 大部分 token 按 worker 低费率。
- 数据支撑：BrowseComp 96% perf @46% cost；SWE-bench Pro 92% @63% cost。
- 映射到 Gracker：主 orchestrator 规划当日/ slot 研究任务（e.g. "并行处理 Fable 信号 + Gemma 部署 + loop 修复"），分配给 workers：
  - Worker 1: opencli 多簇搜索 + 帖提取 + 结构化 dump。
  - Worker 2: 参考本地 master-research + local context，合成判断。
  - Worker 3: 按 gracker-writing 写草稿 + content-quality-gate 四层自检。
  - Verifier worker: 独立 completion check + 交叉验证（信号覆盖、事实一致、无 L1 禁用词）。
- Handoff：结构化 spec（问题、输入数据/路径、预期输出格式、边界、AGENTS.md 约束、E2E 指标）。

**子代理独立缓存与状态隔离（实用关键）**：
- "Each sub-agent keeps its own cache"：重复调用不全额付费。
- 用户实践：独立 session/context key per sub-task。
- Gracker 工程实现建议（结合 07-06 并行笔记 + AGENTS.md）：
  - Cache key 命名：`gracker-{subtask}-{date}-{cluster}-{session-id}`。
  - 每个 worker 使用独立 Claude Code / Hermes skill session 或 CLI invocation，避免共享上下文锚定（防止重复输出）。
  - Obsidian 作为 write-time 持久层：每个 sub-task 独立 dump 文件 + backlinks。
  - Session hub：orchestrator 管理切换，类似 tom_doerr 165 sub-agents 经验。
  - AGENTS.md 遵守：per-conversation prompt caching sacred → 独立 session 保护主 prefix cache；core narrow waist → 所有 sub-agent 能力通过 skills/plugins/CLI 扩展（e.g. 新 skill "gracker-orchestrator" 或 terminal harness），不新增 core tools。
  - E2E 验证：pilot 时记录 token 使用、完成率、handoff 延迟、loop 发生率、缓存命中/节省。

**社区用户模式放大**：
- Fable owns loop + workers do work：直接对应 Gracker research loop（planning → execution → verifier → merge to master + evolution）。
- Loop engineering 关联：用户已将 Fable 模式用于复杂 workflow 的可验证退出。
- 成本架构：expensive model 作为 consultant，cheap workers 做 legwork。

## 结合 Antidoom 强化 Gracker Loop 可靠性

Morning 研究已覆盖 loop/harness 基础，本放大补充 Antidoom 具体开源方法：
- Final Token Preference Optimization：针对 reasoning 模型常见 doom loop（重复、无进展）。
- 实验数据：早期 checkpoint 大幅降低 loop 率，eval 分数整体上升；greedy sampling 优于其他。
- Gracker 应用 checklist：
  1. 在现有 harness/loop 中添加 no-progress 检测（e.g. 连续 N turn 无新信号或重复输出）。
  2. 集成 verifier（独立 worker 或 skill）：使用 Antidoom 思路或简单 preference 优化检查最终 token/输出多样性。
  3. 停止条件：turn cap + completion check + independent verifier。
  4. 记录指标：loop 率（目标从当前 X% 降至 <2%）、token 浪费、greedy vs sampling 对比。
  5. 小模型/本地类比：Gemma 4 等 edge 模型可先用 Antidoom 风格训练或 post-training 减少 loop。
- 最小验证动作：修改现有 Gracker cron loop 脚本，添加 simple no-progress + verifier step，跑 3-5 个 Fable 相关任务，记录前后 loop 率和 token。

## Gemma 4 / Muse / Gemini Managed Agents 辅助放大点

- Gemma 4（encoder-free 12B 变体、QAT、MTP drafters）：本地/边缘 Agent 组件潜力。映射到 Gracker on-device research tool 或低成本 worker 补充。Perfetto 类比：用 trace 观测 inference 效率（tok/s、内存、latency）。
- Muse agentic tool use：精确编辑、多参考合成 → 内容创作 pipeline 放大（gracker-writing 配图/视频摘要生成）。
- Gemini Managed Agents：background tasks、remote MCP、sandboxed workers → 生产化 research task（长时间运行、不依赖 HTTP）。Android vibe coding：直接部署物理设备原型，测试端侧 agent。
- 放大实践：pilot 用 Gemini API 跑 background research sub-task，连接本地 Obsidian/MCP；记录 credential refresh、状态持久化。

## 实践 checklist & 最小验证动作（可立即执行）

**Gracker 并行 sub-agent pilot checklist**（遵循 AGENTS.md + gracker-writing + content-quality-gate）：
1. Orchestrator 定义：用现有 skill 或 Claude Code prompt，输出结构化 spec + sub-task 分配。
2. Workers 实现：独立 session（不同 CLI 窗口或 skill invocation），执行具体 opencli / dump / write。
3. Cache/状态：独立 key + Obsidian 独立文件 + backlinks。
4. Verifier：content-quality-gate 四层 + 信号覆盖检查 + 事实 cross-ref。
5. 合并：orchestrator 汇总到 master-research + evolution log。
6. 指标记录：token 消耗（预估节省 40-60%）、完成率、handoff 延迟、loop 率、E2E 时间。
7. 边界：pilot 限于 1-2 个 sub-task，记录失败隔离；不扩大 core。

**最小验证动作**（本次放大提出，供下轮 slot 执行）：
- 用 Claude Code / Hermes 定义 1 个 orchestrator + 2 个 workers（搜索簇 + 合成/质检），针对 Fable 5 信号跑一次 evening slot 任务。
- 记录前后 token 使用、完成率、是否触发 doom loop。
- 输出：pilot 结果 dump + 改进到 evolution log。
- 工具：terminal + opencli + write_file + patch（反链）。

**AGENTS.md 硬约束检查**：
- Prompt caching sacred：独立 session 保护。
- Narrow core：扩展仅通过 skills/CLI/terminal harness。
- E2E validation：真实路径跑，记录真实指标。
- Extend don't duplicate：复用现有 parallel sub-agent 笔记 + harness + Obsidian 记忆。

## 来源信号

- [[Hermes 定时任务/X-每日简报/2026-07-07-X-Hot-Brief_Fable-5-多代理成本优化.md]]
- [[Hermes 定时任务/X-每日简报/2026-07-07-X-seeds_Fable-5-多代理成本优化.md]]
- [[调研/2026-07-08-Fable-5多代理成本优化与Gracker并行Workflow实践.md]]（morning 深度调研）
- [[DeepResearch/2026-07-08-Fable-5多代理Gracker实践-研究材料/00-local-context.md]] 等 dumps/master
- AGENTS.md（/Users/chris/Hermes/hermes-agent/AGENTS.md）
- opencli 抓取帖 ids：2074606058128224365、2074606061567574181、2074494130126811473 等
- 相关 prior：[[调研/2026-07-06-并行Sub-Agent在Gracker研究workflow中的工程实践.md]]、[[调研/2026-07-06-Fable-5-System-Prompt-迁移与Gracker-Skills工程.md]]、loop/memory 笔记

所有内容基于 opencli 一手数据 + 本地文件，无臆测。严格简体中文叙述，技术术语保留英文。

## 本次任务自改进点

在 Gracker 管线 evening slot 中，增加“放大实践”专用产出模板（结构化 checklist + pilot 命令 + 量化指标），并在 evolution log 自动追加跟踪。下一轮优先落地 Fable sub-agent pilot，记录真实 token 节省数据以验证成本假设。
