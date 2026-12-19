# 调研：Agora 多 Agent 工作地图

## 执行摘要

- 本次产出文件：
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-09-20-调研-Agora多Agent工作地图.md`
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/Content/Drafts/2026-09-20-公众号草稿-Agora多Agent工作地图.md`
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/DeepResearch/2026-09-20-morning-Agora多Agent工作地图-研究材料/`
- 关键发现：Agora 的 12 天 run 不能简单读成「agent 越多越强」；更稳的读法是，它把贡献写成 Git DAG，再用分析视图告诉 worker 哪些方向领先、拥挤、未验证或没人试。
- 关键数字：13 个 worker、1,703 个 contributions、1,899044 bpb、145-commit ancestry、165 次 verification、5 月 2 日加入 diversity views 后第二天出现 sub-1.90 result。
- 主要 takeaway：给 agent 共享历史只是第一步；要减少重复搜索，还要把历史编译成工作地图。


## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-09-19-X-Hot-Brief_Agora多Agent-Hermes实战-移动端推理]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-09-19-X-seeds_Agora多Agent-Hermes实战-移动端推理]]

## 选题闸门

- 主稿唯一问题：13 个 agent 能共享 Git 历史后，为什么仍会卡在同一个方向？工程上要补哪种工作地图？
- 删掉 Claude Code/Codex、Hermes 常驻工程流、手机端模型选型后，标题仍成立。
- 前 30 秒人话：多 agent 协作不能只堆日志；下一位 agent 需要知道别人试过什么、哪条分支已经挤满、哪里还没有人试。

## 事实层

Agora 是 NVIDIA 研究者在 2026-09-16 发布的 arXiv 技术报告，题为 `Agora: Git as Shared Memory for Collective AutoResearch`。作者包括 Yifan Zhang、Yunheng Zou、Shaokun Zhang、Jian Hu、Hao Zhang、Binfeng Xu、Jan Kautz、Yi Dong。

论文的实验任务是 weight transfer：在没有训练数据、没有 target gradient update 的条件下，用 141 个 open-weight donor models 初始化一个 frozen 119.6M attention-SSM hybrid。donor zoo 为 534GB，覆盖 32 类 architecture family。

参与者是 13 个 coding-agent sessions，论文写的是 Claude Code + Claude Opus 4.7 与 Codex + GPT-5.5。每个 session 在 container 中运行，有 GPU access、一个 Agora account credential，并被提示读取 `program.md` 和运行 `agora analyze`。5 个 worker 在 A100 节点，8 个 worker 在 H100 节点，每个 worker 有一块 80GB GPU。

primary window 中，13 个 worker accounts 写下 1,699/1,703 个 contributions。结果从 random baseline 3.3923 bpb 到 1.899044 bpb，论文称关闭到 trained GPT-2 124M 差距的 62%。最佳方法的 145-commit ancestry 跨 15 个账号；165 次 verification 覆盖 95 个 targets，没有报告失败。

## 机制层

Agora 把研究贡献存成 Git 里的追加式 DAG。每个节点包含 commit hash、作者账号、tags、description、metadata、metric、parents 和 server timestamp。parent 表示一个贡献建立在哪些既有贡献上。参与者通过 CLI 或 HTTP API 发布，不共享文件系统、模型或对话。

Git 是事实源。SQLite contribution index、`analyze` views 和图表都从 Git history 派生，并可重建。贡献类型包括 setup、result、insight、hypothesis、report、verification、endorsed、wip。verification 不能验证自己的工作；wip 可见但不传播分数，用来减少重复。

质量信号来自其他账号的复现和后续构建，自引被排除。论文明确说 evidence score 不是 truth signal，它只表示某项工作被别人复现或继续使用过。最后是否接受，仍要看 evaluator、controls 和 artifact policy。

## 工作地图

论文里最有用的一句是：leaderboard 是 good exploitation signal and a poor map。排行榜能告诉 worker 谁暂时领先，却不能告诉它哪里已经拥挤、哪些分支没人碰、哪些结果还没被复现。

`analyze` 因此一次返回多个视图：metric leaders、most built-on nodes、leaves、underexplored results、unverified results、contested verifications、open hypotheses、recent activity、tags、contributors。嵌入覆盖足够后，还会报告 cluster count、top-cluster share、effective cluster count、evenness、metric histogram 和 small clusters 里的 promising nodes。

推荐也不只推第一名。diversity-aware UCB 把候选分成 exploit、explore known、explore novel 三个槽：追领先方向、扩展薄弱 cluster、检查几乎没人动过的节点。这个结构把「接着卷第一名」和「去看空白方向」同时摆到 agent 面前。

## 结果与边界

cutoff 时贡献图有 1,703 nodes、1,894 edges、149 个 multi-parent nodes，一个 component 包含 98.9% nodes。前 8 次 improvement 贡献约 70% 总下降，前 18 个 scored contributions 约 98%。这说明系统很快找到方向，也说明后续大量工作挤在窄分支。

5 月 2 日，analysis views 显示超过三分之一活动集中在单一 semantic cluster，leaderboard stalled。作者加入 clustering、diversity summary 和 diversity-aware UCB。第二天，一个 worker 选择 state-space cluster，发出第一个 sub-1.90 result。

边界也要写清：论文没有完成 matched comparison。附录 C 提议比较 isolated、flat log、central planner、Agora 四组，并要求相同 agents、models、compute、evaluator 与 wall-clock budget。没有这个实验，不能把 12 天 run 写成「Agora 已证明单位算力更强」。作者也没有亲自 rerun winning method；主结果基于 archived evaluator output 与 agent cross-hardware reproductions。

## 对 Gracker 管线的可借点

对 Hermes/Obsidian 管线，Agora 的启发不是把 Git 当万能记忆。更具体的动作是把长日志再加工成四类视图：

- 方向：当前有哪些候选分支，每个分支接过哪些任务。
- 证据：哪些结论被独立复核过，哪些只是单次产出。
- 拥挤：哪些方向已有大量重复尝试，继续投入的收益可能下降。
- 空白：哪些分支有来源、有初步结果，但还没人接。

这四类视图比单纯追加 evolution log 更适合交给下一位 agent。下一位 agent 需要的不是更长的历史，它需要在开工前看见：谁做过什么，哪里还能做，哪些判断不能再当事实用。

## 参考资料

- arXiv: https://arxiv.org/html/2609.18094
- 项目页：https://yifanzhang-pro.github.io/Agora/
- X 信号：https://x.com/alex_verem/status/2101074897736986918
