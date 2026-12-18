# Agent harness 训练化与故障归因

## 执行摘要

- 本次产出文件：`/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-10-调研-AgentHarness训练化与故障归因.md`。
- 配套材料包：[[DeepResearch/2026-08-10-morning-AgentHarness安全与性能-研究材料/master-research]]。
- 关键发现：EvoHarness-RL 讨论何时读写状态，Model or Harness 讨论失败归因到哪一层，agent-skills 讨论把工程阶段做成可验收流程。
- 主要 takeaway：Agent 失败后不要先骂模型；先追到第一处不可恢复错误，再决定修模型、上下文、工具、权限、验证器还是任务阶段设计。


8 月 9 日 seeds 里最强的信号是 EvoHarness-RL。它的问题不是再给 Agent 加一个 Memory，而是 Agent 知不知道什么时候该读 Memory、什么时候该更新 Progress、什么时候该把 Experience 带到下一次任务里。

这个问题和 Gracker 的 cron 管线是同一个问题。Obsidian、DeepResearch、X seeds、AGENTS.md、演化日志都已经存在；真正影响输出质量的是读取顺序、读取范围、写入粒度和停止条件。

## 三个信号合成一件事

### EvoHarness-RL：状态不是越多越好

thread 把长时 Agent 的外部状态拆成 Belief、Progress、Experience。按 X thread 口径，EvoHarness-RL 在 Qwen3-8B + ALFWorld 上把普通 ReAct 的 47.9% 提到 96.9%，未见任务 86.6%。本轮没有直接核 PDF，只能作为 thread 转述使用。

工程含义是：不能只问有没有记忆，要问这条状态解决哪个错误、读取成本多少、什么时候更新、下次任务怎么判断它仍然有效。

### Model or Harness：失败不是一个锅

Agent 输出失败时，表象可能一样，修复位置完全不同。Agent 忽略早期指令，可能是上下文压缩删掉了它，也可能信息一直在但模型没有使用。前者该修 harness，后者才考虑模型或提示策略。

| 失败表象 | 可能第一现场 | 应修位置 |
|---|---|---|
| 写到了影子 Obsidian 目录 | 路径解析 | vault path guard |
| X Brief 采用旧帖 | 搜索后处理 | created_at 过滤脚本 |
| report 没有引用来源 | dump 阶段 | claim ledger |
| 草稿像新闻摘要 | 写作阶段 | Gracker writing gate |
| 命令跑了但没验收 | 收工阶段 | ls / wc / path check |

### agent-skills：阶段要有退出条件

8 月 10 日新增的 `agent-skills` 信号质量还不够一手，但它提供了阶段框架：DEFINE、PLAN、BUILD、VERIFY、REVIEW、SHIP。Gracker 的 DeepResearch 已经类似：Phase 0 本地扫描，Phase 1 网络探索并落盘，Phase 2 断网写作，Phase 2c 四层质检，Phase 3 交付。

后续可以把每个阶段的失败都写入同一张表：`run_id | phase | expected_evidence | actual_evidence | first_unrecoverable_error | repair_layer`。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-09-X-Hot-Brief]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-09-X-seeds]]
- DeepResearch：[[DeepResearch/2026-08-10-morning-AgentHarness安全与性能-研究材料/master-research]]
- X：`https://x.com/Xudong07452910/status/2086303204464320941`
- X：`https://x.com/omarsar0/status/2086509069762981896`
- X：`https://x.com/Xudong07452910/status/2085939058237432019`
- X：`https://x.com/XAMTO_AI/status/2086608465884233728`

## 四层质检

- L1 硬性规则：通过。论文数字均标注为 thread 口径；未补 arXiv PDF 的边界写明。
- L2 可读性：通过。开头直接进入问题，主体按三条信号推进。
- L3 内容深度：通过。每个判断都有来源或本地工作流例子支撑。
- L4 活人感：通过。保留真 vault、cron、材料包和失败表这些具体工作痕迹。
