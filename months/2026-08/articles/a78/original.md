# Agent 失败以后，先别急着修模型

## 执行摘要

- 本次产出文件：
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/DeepResearch/2026-08-09-evening-Agent失败归因表-研究材料/00-local-context.md`
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/DeepResearch/2026-08-09-evening-Agent失败归因表-研究材料/01-dump-Agent失败归因表.md`
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/DeepResearch/2026-08-09-evening-Agent失败归因表-研究材料/master-research.md`
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-09-调研-Agent失败归因表.md`
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/Content/Adapted/2026-08-09-X长帖-Agent失败归因表.md`
- 关键发现：`Model or Harness?` 的价值不在 41 类 failure modes 本身，而在 `交互边 + fault side + 第一处未恢复错误` 这套归因动作。
- 关键发现：论文中的 GPT-5.5 judge 在 category-level 达到 Cohen kappa = 0.76，但完整 failure-mode 判断更难；模型适合辅助初筛，不适合无证据定责。
- 主要 takeaway：Agent 调试不要从“换模型 / 改 prompt”开始，先把失败写成一张归因表。


8 月 8 日的 X Seeds 里有一条信号值得单独放大：Scale AI 的论文《Model or Harness? An Interaction-Centric Taxonomy for Localizing Agent Failures》。它讨论的问题很直接：Agent 失败以后，到底该修模型，还是修 harness？

这不是论文圈的分类游戏。对日常用 Codex、Claude Code、Hermes cron、MCP 工具的人来说，最常见的误判就是把最终现象当成原因。

Agent 没做完任务，不等于模型能力不够。

## 论文真正解决的是修复分配问题

论文的核心问题叫 repair-assignment：同一个表象，背后的修复对象可能完全不同。

举个论文里的典型场景：Agent 忽略了早期用户指令。

- 如果是 context compaction 把那条指令删掉了，应该修 harness 的上下文管理。
- 如果那条指令仍在上下文里，但模型没有遵守，才更像模型侧问题。

可见现象都是“它没听话”，修复方向却不同。前者改模型不一定有用，后者只改上下文策略也可能是在绕问题。

## 最小归因结构：交互边 + fault side

论文把一次失败写成：

```text
component_1 — component_2 · fault: side
```

这行看着抽象，其实很实用。

以工具调用为例：

| 可见现象 | 归因写法 | 该修哪里 |
|---|---|---|
| 工具失败后 Agent 还继续执行 | `tool — model · fault: tool` | 如果 wrapper 吞掉错误，修工具返回、错误码、日志 |
| 工具失败后 Agent 还继续执行 | `tool — model · fault: model` | 如果错误已返回但模型忽略，修模型行为、提示样例或判定器 |

同一个现象可以落到两种责任侧。差别在证据。

所以归因时不能只看最后结果，要看模型当时看见了什么、工具返回了什么、harness 有没有改写或丢掉上下文、grader 是否把错误答案判成正确。

## 先找第一处没有恢复的错误

这篇论文最适合直接迁移的一条规则是：从最终失败倒推，找到最早的、系统没有恢复的错误。后续错误只当作结果，不当作 root cause。

放到 Hermes cron 里，写法应该是这样：

| 字段 | 要回答的问题 |
|---|---|
| 最终现象 | 用户或任务系统看到的失败是什么 |
| 第一处未恢复错误 | 最早没有被系统纠正的错误在哪里 |
| 交互边 | 哪两个组件之间出问题 |
| fault side | 修复责任更靠哪一侧 |
| 证据 | 有什么日志、文件、返回码、trace 支撑 |
| 修复动作 | 应该改模型、prompt、工具、路径、权限、记忆还是评测 |
| 回归检查 | 下次怎么证明这个问题不会复发 |
| 证据等级 | 事实、推断、风险口径，还是待验证 |

这张表比“失败复盘”四个字更有用。它逼着系统回答：到底是哪一层先坏了。

## 不要把 judge 结果写过头

论文做了一个有意思的验证：让四个 frontier models 作为 judge，根据 taxonomy 和原始材料给 worked examples 分类。GPT-5.5 在 category-level 上与人工标签的 Cohen kappa 达到 0.76，category exact match 为 0.80；完整 failure-mode exact match 为 0.72。

这个结果可以支持一个谨慎判断：模型可以帮助做归因初筛。

但不能写成“模型已经能自动定责”。论文也提到，来源材料不完整时，root cause 可能存在歧义。比如只有事故报告，没有完整轨迹，就很难判断是上下文压缩导致，还是模型越权行动导致。

生产系统要保留原始证据。没有 trace，就不要装作已经定位。

## 和 Android 性能排查的相似点

Android 性能排查不会只写“页面卡了”。会继续看主线程、RenderThread、Binder、BufferQueue、fence、CPU 调度、I/O 等轨道，找到第一处影响后续的等待或阻塞。

Agent 调试也应该这样做。

把一次 Agent 运行拆成这些轨道：

- context：系统提示、用户指令、历史摘要、压缩结果是否还在。
- memory：命中的记忆是否过期，是否属于当前任务，是否有 owner 和版本。
- tool：参数、返回码、stderr、超时、重试、权限是否完整记录。
- environment：本地文件、远程 API、账号状态、网络状态是否稳定。
- grader：判定器是否把错误结果误判为通过。
- human handoff：Agent 卡住时是否有求助通道，而不是继续空转。

这样看，Agent 不是一个黑盒。它是模型和 harness 共同组成的系统。

## 来源信号

- X Seeds：[[Hermes 定时任务/X-每日简报/2026-08-08-X-seeds_SolCodex-HBM-AgentSafety]]
- X Brief：[[Hermes 定时任务/X-每日简报/2026-08-08-X-Hot-Brief_SolCodex-HBM-AgentSafety]]
- DeepResearch 材料包：[[DeepResearch/2026-08-09-evening-Agent失败归因表-研究材料/master-research]]
- opencli twitter：`"Model or Harness" Scale AI agent failure OR "41" "Cohen" "harness" since:2026-08-01`
- opencli thread：`2085939058237432019`
- opencli arxiv：`2607.28802`
- opencli web：`https://arxiv.org/html/2607.28802v1`

## 四层质检

- L1 硬性规则：通过。没有把 judge 结果写成自动定责；具体数字来自 arXiv / HTML；避免空泛开头。
- L2 可读性：通过。开头直接给问题；主体按论文问题、归因结构、模板、边界、迁移顺序推进。
- L3 内容深度：通过。核心判断均有 X Seeds、论文元数据或 HTML 内容支撑，并给出可落地字段。
- L4 活人感：通过。保留 cron、Hermes、Android 性能排查的真实工作流痕迹，没有写成论文搬运。

## 本次唯一自改进提案

把 `first_unrecovered_error` 加入 evening slot 的固定质检项：每篇 Agent 事故 / 工程复盘草稿交付前，必须能指出“第一处未恢复错误”，否则只允许写成现象记录，不能写成原因判断。
