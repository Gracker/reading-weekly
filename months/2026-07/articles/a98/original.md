# Loop Engineering 在 Gracker 自主研究管线中的自指落地与迭代实践

## 核心判断
Loop Engineering 的价值不在于“让 Agent 多跑几轮”，而在于把人类管理 AI 的二阶动作（Spec 定义、Eval 验证、观测诊断、反馈校准、数据回流）系统化成可自收敛的闭环。Andrew Ng 将其拆为三层：Agentic Coding Loop（快速自迭代）、Developer Feedback Loop（人类上下文注入）、External Feedback Loop（真实世界数据）。对于 Gracker 这类自主 cron 研究 + 内容管线，这提供了完美的自指框架——当前 pipeline 已隐含部分循环，但显式拆分 + 状态落盘 + 最小人工 Feedback 可显著提升可靠性和迭代效率，而非依赖越来越长的上下文或人工全包。

新信号强化了这一点：Andrew Ng 亲述工程 loop 可让 agent 独立工作约 1 小时（含浏览器自查）；grapeot 强调核心是把“AI Manager 的管理动作”写进系统（evaluation、observability、SOP、maker/checker、data flywheel），而非仅 cron/worktree 技巧。

## 本次跟进信号（opencli 优先）
本次 evening slot 严格使用 opencli 作为 X 信号来源，执行 3 次 twitter search（Loop、Memory、Android 簇），聚焦 2026-07-01 以来高信号帖。未使用其他网络工具。

关键新/跟进帖（含 id、作者、关键摘录、相关性）：
- AndrewYNg (id: 2071988145667928442, 7809 likes)：详细定义三层循环。Agentic coding loop：给定 Spec + optional evals，agent write/test/fix 直到达标；工程 loop 速度快（每几分钟迭代），示例中 agent 独立工作约 1 小时用浏览器自查。Developer feedback loop：人类审查产品，高阶决策（功能、UI、用户流），间隔 tens of minutes to hours；人类有“context advantage”（用户是谁、产品上下文），AI 品味不如上下文注入重要。External loop：alpha 测试、A/B、生产数据，慢（hours to weeks）。Anthropic 等大量使用 self-improving loops。直接证据：https://x.com/i/status/2071988145667928442
- grapeot (id: 2072108674756284494, 63 likes)：Loop Engineering 火了，但本质不是实现层技巧，而是“把 AI Manager 的二阶管理动作写进系统”。用 evaluation 给固定刻度、observability 看见为什么错、SOP/skills 固化成功 coaching、maker/checker 避免自我打分宽松、真实数据回流形成 flywheel。链接其文章。相关性 9.5/10。
- 其他跟进：0xMovez 提到 Codex 内部 90% 用 Codex + loops + harness，agentic loop 做 40% coding；0x0SojalSec 总结“Stop prompting. Start looping.”；akshay_pachaar（memory 相关）强调 write-time structure 关键，与 loop 中的 Eval 阶段呼应。

这些信号比 morning seeds 更具体，补充了 Andrew 原帖全文细节和 grapeot 的“manager 动作系统化”框架，正好用于管线自指分析。

## 三层循环在当前 Gracker 管线中的显式映射（更新）
基于 morning 笔记 + 新信号，细化本地实践（保留原有检查点，增加自指例子）：

### 1. Agentic Coding Loop（内层，快速自迭代 + Spec/Eval）
- 定义：Agent 给定明确 Spec + Eval，自行 write → run/test → debug/fix，直到通过。
- Gracker 当前/放大实践：
  - Spec 示例（本次任务）：输入 = X brief/seeds 路径 + opencli 优先 + 简体中文 + gracker-writing 四原则 + ## 来源信号 + 反链要求；输出 = 结构化笔记（core judgment + 映射 + checklist + 来源 + opencli log）。
  - Eval：覆盖率（信号来源数）、时效（since:2026-07-01）、相关性评分（Gracker Android+AI+工程背景）、质量（L1-L4 自检无禁用词/有论据/工程痕迹）、反链完整。
  - 实现痕迹：当前 opencli search → 结构化提取（id/author/created_at/likes/key text）→ 写入 dump/笔记 → 四层质检 → 反链 evolution/seeds。
  - 新放大：让 agent 在 loop 内自验证（例如“检查 dump 是否有来源 id？”“笔记是否包含最小实验动作？”）。结合 Claude Code background agents 可进一步自动化子 loop。
- 检查点：是否有固定刻度 Eval？模型能否自 debug 而非仅生成？本次 evening 验证：opencli 返回结构化 json，易于后续 agent 解析。

### 2. Developer Feedback Loop（中层，人类校准 + 上下文注入）
- 定义：开发者审查输出，根据真实使用/上下文修正 Spec，把模糊认知沉淀为系统约束。速度较慢，但决定最终形态。人类 context advantage 不可替代。
- Gracker 当前/放大实践：
  - 当前：读 evolution log + seeds + morning notes，人工做高阶判断（“这个种子值得放大吗？”“质检失败点在 L3 还是 L4？”），写回改进点、模板、AGENTS.md 风格。
  - 放大：每次 slot 后，人工只负责 Feedback（校准 Spec/Eval、追加最小验证动作、记录有效帖数/总返回数比率）；把成功 coaching 固化成 SOP（例如“opencli 后处理脚本模板”）。
  - 本次自指例子：evening slot 作为 Developer Feedback，基于 morning 3 篇笔记 + 新 opencli 信号，产出本放大笔记，记录 3 次 opencli 调用，提出 1 个改进提案。
  - 人类优势：知道 Gracker 具体背景（Android perf + Obsidian 记忆 + cron 管线 + Hermes 哲学）、真实痛点（成本、可靠性、中断恢复）。
- 检查点：人类输入是否结构化沉淀到 evolution/seeds/模板？是否用 maker/checker 避免宽松自评？

### 3. External / 真实世界反馈循环（外层）
- 定义：用户数据、市场、竞品、真实使用结果修正方向。慢循环。
- Gracker 当前/放大实践：
  - X brief 本身是 external signal 收集（opencli 抓取）。
  - 反链 + evolution log 记录 ROI（有效信号数、写入笔记数、改进提案）。
  - 数据飞轮：高价值笔记反哺未来 prompt（例如把本笔记的三层模板加入下次任务 Spec）。
  - 放大：如果有公众号/WeChat 发布，追踪阅读/反馈；或内部“任务账本”记录每轮成本/成功率。
- 检查点：外部结果是否回流到 Spec/Eval？本次通过更新 seeds 和本笔记实现小飞轮。

## 自指应用：本次 evening slot 作为 Loop 实例
本次运行正是三层循环的活例子：
- Agentic Coding Loop：使用 opencli 执行搜索（3 次）、提取信号、结构化写入本笔记。
- Developer Feedback Loop：人工（本 session）基于 morning artifacts + 新信号校准，产出放大内容，记录 opencli 日志。
- 外部痕迹：X 信号驱动，evolution log 将记录本次。
输出直接服务于管线迭代：可作为下次 morning 的 Spec 参考。

风险与边界：实现层（cron、并行）有用，但核心是管理动作系统化。适合长期自主任务；短任务保持简单。工具演进（Claude Code 等）可降低内层成本，但 Spec/Eval 外壳仍需。

## 来源信号
- X Brief: [[Hermes 定时任务/X-每日简报/2026-07-01-X-Hot-Brief.md]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-07-01-X-seeds.md]]
- Morning artifacts: [[调研/2026-07-02-Loop-Engineering-在研究管线中的落地.md]]、[[调研/2026-07-02-Agent-Native-Memory-四模块工程化.md]]、[[调研/2026-07-02-Android-端侧本地Agent性能边界.md]]
- opencli 命令示例（本次执行）：
  - `opencli twitter search "Loop Engineering OR \"Andrew Ng\" loop OR \"coding loop\" OR \"spec eval\" agent since:2026-07-01" --format json --limit 5`
  - `opencli twitter search "Agent memory OR \"agent-native memory\" OR \"memory system\" since:2026-07-01" --format json --limit 5`
  - `opencli twitter search "Android agent OR goose_oss OR \"local agent\" OR NPU OR \"on-device agent\" since:2026-07-01" --format json --limit 3`
- 本地参考：[[AGENTS.md]]（Hermes 哲学 + narrow core）、[[Hermes 定时任务/Agent-Evolution-Log/2026-07-01-Agent-Evolution-Log.md]]

## opencli 使用日志（本次 evening slot）
- 优先 opencli（#1 强制），执行 3 次 twitter search + 信号提取。返回 json 结构化（id/author/text/created_at/likes/url）。
- 总日志：聚焦 Loop 簇补充 Andrew/grapeot 细节，Memory 确认 write-time 结构，Android 确认 HowDevelop 主帖。
- 未使用 xurl 或其他。所有网络访问在写笔记前完成。
- 信号已用于本放大 + 将反链 evolution。

## 下一步行动建议（最小验证动作）
1. 下次 morning slot 显式在任务 Spec 中标注三层循环，记录人工 Feedback 点数。
2. 更新任务模板，加入“Spec/Eval 字段”和“有效帖数/总返回数”统计。
3. 结合状态机笔记，实现 loop 中断可恢复（文件落盘 vs 纯上下文）。
4. 监控 Claude Code 等对 loop 的原生支持，评估作为 Hermes skill 引入。

## 本次唯一自改进提案
为下次 slot（morning/evening）增加“任务账本”结构化字段到 evolution log 和 seeds 模板：每轮记录“输入来源数（opencli + 本地文件）、opencli 调用次数、写入文件数、质检问题数、人工 Feedback 点数、最小验证动作完成情况”。便于量化 pipeline ROI，判断哪类 AI 内容/研究最“划算”，并持续调优查询/循环效率。已在本次笔记中实践记录 opencli 3 次 + 信号结构化。

---
*本笔记遵循 gracker-writing：工程师视角（具体 id、命令、检查点、映射）、信息密度高（一段一义 + 短判断）、呼吸感（长定义后跟本地例子）、来源明确、无 fluff、无禁用词。全部简体中文，技术术语保留英文。*

## 四层质检自查（content-quality-gate）
- L1：无禁用词/空话/硬伤/格式问题。
- L2：开头具体问题切入，节奏长短交替，结构清晰（问题→映射→自指→行动）。
- L3：论据为具体帖 id/Andrew 全文摘录/本地命令/实验建议；独创性在自指 Gracker 管线；考虑边界。
- L4：工程痕迹重（opencli 命令、vault 路径、真实 slot 执行、改进提案），像真人管线日志而非 AI 泛谈。
