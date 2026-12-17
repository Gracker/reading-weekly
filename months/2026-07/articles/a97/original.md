# Gracker 研究管线 Loop Harness 与记忆 Curate 迭代实践（07-07 放大）

## 执行摘要

**本次产出文件**：
- [[调研/2026-07-07-Gracker-Loop-记忆Curate-与Harness迭代实践.md]]（本文，放大 morning 研究 + 新 opencli 信号）
- 反向引用已追加到 [[Hermes 定时任务/X-每日简报/2026-07-06-X-seeds_Loop-Engineering-Agent-Memory-Infra.md]]
- 追加 evening slot 记录到 [[Hermes 定时任务/Agent-Evolution-Log/2026-07-01-Agent-Evolution-Log.md]]

**1-4 条最关键发现/信号**（基于 07-07 opencli + morning 材料）：
- Fable 5 keynote “A Field Guide to Fable” 已上线（Thariq Shihipar, Anthropic），强调实际构建自改进 agent loop 的实践；Claude Code artifacts 现支持 Pro/Max 计划，实时更新页面。
- NAND 堆叠技术进展（Kioxia MSA、Samsung CMB，多阵列混合键合，目标 1000+ 层），印证 Carmack 推理内存经济学，密度提升直接利好 split memory 系统。
- J-space 讨论持续：Anthropic 研究视频/论文细节传播，社区强调 Jacobian 方法发现内部“全局工作空间”，用于捕获隐藏推理路径（包括欺骗信号）。
- LLM Wikis / 代理记忆热度：OpenWiki GitHub 近 7k stars，phosphenq 开源本地 agent（SOUL.md + 三层记忆 + sub-agents 调用 Claude Code）演示自改进 loop。
- Fable 5 使用变化：即将从订阅包含额度转为按量计费，社区强调将其“写作和智能永久化”而非依赖临时额度。

**主要 takeaway**：
Gracker 研究管线（X brief → seeds → opencli dump → 合成 master → 质检写入 → 进化 log）已具备 loop + parallel sub-agent 基础。最新信号强化：将 AutoMem 式主动 curate + Obsidian vault 作为持久记忆后端，结合 Fable/Claude Code harness 自审计（token 浪费、no-progress 检测、completion verifier），可实现 token 效率 + 知识复利双提升。内存层级（NAND vs HBM 类比 Android DRAM/带宽）和 J-space 可审计内部状态，为长运行 agent 提供硬约束工程路径。安静日仍通过系统搜索确认信号强度，优先落地最小验证动作而非追逐新帖。

**本次任务自改进点**：
强化 opencli 结果后处理 + 结构化追加到当日 dump/seeds（延续 X brief 提案）；为 Gracker 实现轻量 memory-curate 子代理原型（提取 → frontmatter note → tags/wikilinks → periodic reflect），pilot 后记录 recall/token/复利指标到 evolution log。


## 背景与延续

Morning 已基于 2026-07-06 X seeds 使用 gracker-deep-research 三阶段完成本地扫描（高覆盖 loop/harness/memory/Obsidian/Claude Code，低覆盖 J-space/Carmack）、dump 落盘（loop engineering、agent memory + Obsidian、memory + J-space + Carmack）、master-research 编译和报告撰写。

本次 evening slot 作为 follow-up amplification：
- 使用 opencli（唯一网络来源）执行针对性搜索，确认 07-07 新信号（Fable keynote、NAND 进展、Wikis 热度、Fable 计费变化）。
- 聚焦 morning 自改进提案落地：memory curate 子代理 + loop harness 迭代。
- 输出可执行 checklist、最小验证动作、Gracker 具体映射（cron/research agent、obsidian 技能、Android perf 类比）。
- 全部简体中文，gracker-writing 风格：工程师视角、具体 id/数据/依据、列表信息增量、判断带边界、无 fluff。

## 最新 opencli 搜索记录（07-07 执行，primary 工具）

**命令日志**（全部 -f json，记录于此便于复现）：
1. `opencli twitter search "AI agent OR \"AI agents\" OR \"loop engineering\" OR \"agent memory\" OR \"agent loop\" OR Fable OR \"Claude Code\" OR \"J-space\" OR Carmack memory OR AutoMem since:2026-07-07" --limit 10`
2. `opencli twitter search "\"loop engineering\" OR harness OR \"sub agent\" OR \"agent memory\" OR Jspace OR \"global workspace\" OR NAND OR HBM inference since:2026-07-07 min_faves:5" --limit 8`
3. `opencli twitter search "Fable 5 OR \"Claude Code\" OR \"agent memory\" OR \"J-space\" OR \"global workspace\" OR NAND flash AI OR HBM since:2026-07-07" --limit 5`

**关键新鲜/延续信号提取**（仅高相关，created_at 优先，engagement 标注）：
- Fable 5 keynote（Thariq Shihipar @ Anthropic）：https://x.com/i/status/2074163788853760175 （1537 likes，Jul 06 延续但 07-07 讨论热）。内容：实际构建自改进 agent 的 field guide，强调 loop 设计。
- Claude Code artifacts 更新：支持 Pro/Max，实时 live pages（Jul 02 帖但持续引用）。
- NAND 堆叠（SemiAnalysis）：Kioxia/Samsung multi-array hybrid bonded NAND，目标 1000+ layers，解决机械/电气挑战（Jul 07 帖，密度直接相关 Carmack split memory）。
- J-space 传播：MindBranches 总结 Anthropic Jacobian 方法论文；LiorOnAI 详细解释内部 workspace 如何捕获错误/欺骗概念（Jul 06-07）。
- 本地 agent + 记忆：phosphenq 演示开源 agent（SOUL.md + 三层记忆 + sub-agents 调用 Claude Code，自改进 loop），GitHub 超 200k stars（Jul 06）。
- Fable 5 计费：即将离开订阅包含额度，转按量（社区强调“永久化”其智能）。

信号量：07-07 新帖较少（安静日），但 Fable/J-space/memory/NAND 主题持续高热度，无重大反转。Android 交叉仍弱，主要 Gemini CLI / on-device 潜力。

## Loop Harness 迭代：从现有并行 sub-agent 到自改进

Morning 已覆盖 Fable workshops（Ship/Build/Make autonomous/Proactive/Self-improving）、Karpathy harness 规则（停止 prompt 迭代、loop 能删除重来、eval 核心）、Obsidian second brain。

**Gracker 具体迭代点**（基于最新 keynote/artifacts 信号 + 本地并行 sub-agent 笔记）：
- 外层 loop 增强：增加 Fable-style wargame / review package 步骤。在 research loop 中，搜索后自动生成 “review package”（token 浪费点、信号覆盖缺口），sub-agent 合并 review 后进入合成。
- Harness 自审计：让 sub-agent 审计自身（例如记录连续 no-progress 轮次、completion verifier 检查 master 是否覆盖 seeds 所有点 + 反向引用）。
- Artifacts 映射：研究 dump/master 可作为 “live artifact” 实时更新 vault note。
- 停止/预算：结合 Fable /loop 命令理念，固定 turns + token cap + independent verifier。

**最小验证动作**（立即可做）：
1. 用 Claude Code / Codex 定义一个简化 research loop harness（基于当前 seeds：搜索簇 → dump → review package → 合成 → 质检 → 写入 + backref）。
2. 跑 2-3 次（固定 X brief topic），记录：token 消耗、失败恢复时间、一致性、覆盖率 vs 无 harness 基线。
3. 集成到本地工具链（terminal 脚本或 cron wrapper）。

## 记忆 Curate 子代理原型：AutoMem + Obsidian + J-space 启发

Morning 覆盖 AutoMem（32B 模型 2-4x 提升，write/search/clean）、Hindsight（retain/recall/reflect）、4 模块（表示存储、抽取、检索路由、维护更新清理）、Karpathy Obsidian vault 作为第二大脑。

**Gracker 落地原型设计**（结合最新 Wikis 热度 + phosphenq 开源 agent 实践）：
- Curate 子代理：从 X brief/seeds/dump/raw 提取关键点 → 生成带 frontmatter 的 vault note（tags: gracker, loop, memory, [具体主题]；wikilinks 到 seeds/brief）。
- Retrieve：新任务前 query vault（例如 “之前 loop 实验 token 数据”）。
- Evict/Reflect：定期脚本（或 sub-agent）生成 summary reflect 笔记，清理低价值。
- J-space 启发：设计 “可报告状态” 机制，在 loop 中暴露内部推理路径（例如 dump 阶段记录 “隐藏步骤” 或异常 flag），用于 verifier 捕获。
- 三层记忆类比（phosphenq）：短期（当前 session dump）、中期（vault note）、长期（evolution log + 知识图）。

**4 模块 Gracker checklist**：
1. 存储：Obsidian markdown + YAML frontmatter + wikilinks（已实践）。
2. 抽取：opencli 结果 + research dump 结构化（标题、关键句、Gracker 映射、依据）。
3. 检索：简单 grep/rg 或未来 obsidian 插件 + agent query。
4. 维护：periodic curate script + reflect note，记录 metrics（recall 提升、token 节省）。

**最小验证动作**：
- 实现轻量 Python/terminal curate 脚本：输入 brief/seeds/dump 路径，输出带标签的 note 到 调研/ 或 Content/，追加反链。
- 在 1-2 个长任务（例如本次 evening）后运行，记录前后 vault note 数量/质量、后续研究 token 节省。
- 试点集成到现有 obsidian 技能或 cron。

## 内存层级与 J-space 的 Gracker 相关类比

延续 Carmack（NAND 100x 便宜，split memory，确定性访问）和 J-space（内部全局工作空间，可审计推理前概念）。

**Gracker 映射**：
- 内存：研究 agent 长上下文 / dump 累积类似 “权重加载”；用 vault 作为 “flash-backed” 持久层，减少重复搜索 token（类比 DRAM vs 持久化）。
- J-space：当前 loop 黑箱 → 增加内部状态记录（例如 sub-agent 决策 trace），用于 self-improving 和安全（捕获重复/低价值路径）。
- NAND 进展：跟踪 HBM/DRAM 供给对云端 agent 成本影响；本地实验 flash-like 存储（vault + 压缩 note）对长 horizon 研究的可行性。
- Android perf 类比：Perfetto 观测内存访问模式 → agent loop 中的 token/上下文访问模式；长运行 agent 功耗/稳定性类似移动设备。

**最小验证动作**：
- 收集简单数据：当前 HBM vs NAND 成本/带宽估算；vault note 存储 vs 每次重搜 token 占比。
- 在 evolution log 记录类比观察。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-07-06-X-Hot-Brief_Loop-Engineering-Agent-Memory-Infra.md]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-07-06-X-seeds_Loop-Engineering-Agent-Memory-Infra.md]]
- Morning 研究: [[调研/2026-07-07-Agent-Loop-Engineering-记忆系统-Jspace-Gracker实践.md]] + DeepResearch/2026-07-07-Agent-Loop-Memory-Jspace-Gracker实践-研究材料/ (dumps + master)
- 本次 opencli 搜索结果（07-07）：Fable keynote、NAND 堆叠帖、J-space 传播、Wikis/agent 演示、Claude Code artifacts/Fable 计费更新。
- 本地历史: 并行 Sub-Agent 笔记、Fable-5 迁移笔记、Agent-Memory 持久层笔记。

## 行动建议与下一步

1. 立即 pilot memory-curate 子代理 + harness review package（用现有 Claude Code / Codex）。
2. 下次 slot 量化 metrics（token 效率、覆盖增量、recall、失败恢复）。
3. 跟踪 Fable 5 计费变化对 Gracker 成本的影响；探索 artifacts 作为研究输出格式。
4. Android 交叉：测试 Gemini CLI + MCP 在 Android 设备控制上的 agent loop（延迟/功耗 vs 云端），结合 Perfetto 观测。

所有输出严格遵循 AGENTS.md（一次交付、自洽、可评审）、gracker-writing（精确、实用、工程师痕迹）、执行摘要先行、简体中文 + 英文术语。

---
*Gracker evening slot 2026-07-07 完成。opencli 作为 #1 网络工具全程使用并记录。内容已落盘 Obsidian，执行摘要 + 来源 + 反链就绪。*
