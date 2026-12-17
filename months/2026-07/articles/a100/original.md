# 通用工作 Agent 的运营账本：从单价到三维

## 执行摘要

**本次产出文件**：
- [[调研/2026-07-14-通用工作Agent运营账本-从单价到三维.md]]（本报告）
- [[DeepResearch/2026-07-14-运营账本三维-reset可靠性-研究材料/master-research.md]]
- [[Content/Drafts/2026-07-14-草稿-通用工作Agent的账单长什么样.md]]
- [[Content/Adapted/2026-07-14-X线程草稿-账单是三维乘子不是单价表.md]]

**1-4 条关键发现**：
1. **账本三维**：任务单位（cost/task）× 产品乘子（context/juice/fanout/子上下文/auto-review）× 控制面可靠性（reset 到账、墙、路由可执行）。
2. **07-14 增量**：全量 banked reset 运营帖之后，社区报告「reset 没到账」；回复口径含 **investigating bug**（DanDr1s 线程，id [2076955392022614461](https://x.com/DanDr1s/status/2076955392022614461)）——礼包必须测到账率。
3. **路由失败模式**：企业侧「易任务便宜模型 / 难任务 Fable·Sol」正在流行；回复指出 **难度分类本身难**、错分导致静默失败与返工（JustinLin610 线程）。南大工作经机器之心转述提出 **Reasoning Trap**：重推理 orchestrator 被 context 挤垮（arXiv 2606.01351，全文 503 未核）。
4. **观察层进账本**：Pi CU v0.4.3 幽灵光标 + 并行子 agent；并行子 agent 直接乘在 fanout 与权限风险上，不是纯 UX。

**主要 takeaway**：早间三篇已经分别证明「贵模型可以更便宜」「乘子会烧穿额度」「桌面 CU 分叉」。晚间结论是：运营与选型要用 **一张三维账本** 同时读这三件事，并给 reset/路由单独开「可靠性」栏。

## 来源信号
- X Brief: [[Hermes 定时任务/X-每日简报/2026-07-13-X-Hot-Brief_7M额度-Devin-Fable-vLLM-pi桌面CU.md]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-07-13-X-seeds_7M额度-Devin-Fable-vLLM-pi桌面CU.md]]
- 早间专论: [[调研/2026-07-14-Devin-Fusion与cost-per-task编排经济.md]] · [[调研/2026-07-14-Sol账单五项-context-juice-multi-agent.md]] · [[调研/2026-07-14-桌面Computer-Use多路径对照-pi-cua-Codex.md]]
- 邻近: [[调研/2026-07-13-生成便宜后的三角瓶颈-审查额度对抗.md]] · [[调研/2026-07-13-Work-Codex额度SLA与banked-reset.md]]


## 问题

公开讨论仍爱贴两张表：模型 **$/M token**，以及某榜 **第几名**。订阅和团队账单打在另一处：一次任务闭环烧掉多少额度、撞墙几次、reset 有没有真到账、路由有没有把难任务送进便宜模型然后默默失败。

2026-07-13 到 07-14，这组事实已经够拼成一张运营账本。本篇不做第四份平行机制文，只做 **升维与补丁**。

## 先给三维图

```text
                    ┌─────────────────────┐
                    │ ① 任务单位 cost/task │
                    │  剪枝 / 委托 / 轮次  │
                    └──────────┬──────────┘
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
 ┌────────────────┐  ┌──────────────────┐  ┌────────────────────┐
 │ ② 产品乘子      │  │ ③ 控制面可靠性    │  │ （交叉）观察-动作层 │
 │ context        │  │ reset 到账率      │  │ CU / browser / 移动 │
 │ juice          │  │ 墙 / 熔断策略     │  │ 权限与回滚          │
 │ fanout         │  │ 路由可执行性      │  │ 并行子 agent 风险   │
 │ 子上下文策略    │  │                  │  │                    │
 │ auto-review    │  │                  │  │                    │
 └────────────────┘  └──────────────────┘  └────────────────────┘
```

**读法**：① 决定「同一任务该不该上 frontier」；② 决定「上了之后默认会不会爆炸」；③ 决定「产品表面承诺是否进得了你的 runbook」。缺任何一维，都会在选型会上吵错架。

## ① 任务单位：cost/task（早间已证，一句收口）

Cognition 公开：Devin Fusion 接 Fable 5 后，**单任务成本**可低于 Opus 4.8，尽管模型单价更高（id [2076714965344342382](https://x.com/cognition/status/2076714965344342382)，`[厂商自报]`）。社区同线程把机制说穿：没有 pruning，经济学反向。

可操作公式（工程用，非审计）：

```text
cost/task ≈ Σ (tokens_i × price_i × copies_i) / completed_tasks
```

观察点：frontier 次数/任务、送入 frontier 的 prompt 体积、worker token 占比、子代理是否 full parent copy、重试与 auto-review 轮次。细节见 [[调研/2026-07-14-Devin-Fusion与cost-per-task编排经济.md]]。

## ② 产品乘子：五项写进检查单（早间已证，表化）

thsottiaux 07-13 changelog（id [2076495156757577895](https://x.com/thsottiaux/status/2076495156757577895)）把账单拆开：

| 乘子 | 07-13 事实 | 运营含义 |
|------|------------|----------|
| 推理效率 | 约 +10% 可用额度 | 软扩容，不是套餐永久上调 |
| context | 试 372k → 回退 272k | 更大窗可更贵；cache-read 是主因叙事（官方纠正「简单 2× 阶梯」） |
| juice | 实验后回滚 | effort 是全局旋钮 |
| multi-agent / auto-review | high/xhigh 扇出偏多；审查可更省 | 扇出与自动审查是一等公民 |
| 5h 墙 | 仍临时关闭 | incident 策略，禁止写进永久架构 |

同日 7M **全量 banked reset**（桌面/web）是里程碑礼包。细节见 [[调研/2026-07-14-Sol账单五项-context-juice-multi-agent.md]]。

社区 Luna / Sol medium / Sol Ultra 三档路由（mweinbach）只能当 **注释级经验**，必须与乘子同读：Ultra + 默认高扇出时，路由表纸面好看、账单先爆。

## ③ 控制面可靠性：07-14 必须补的一刀

### Reset 到账不是 100%

运营帖发布「全量账户 banked reset」之后约一天，DanDr1s（id [2076955392022614461](https://x.com/DanDr1s/status/2076955392022614461)，likes ~171）写：多次所谓 usage reset **自己账户没真正拿到**。线程里有人回复 **confirmed bug they are investigating**；也有 Pro 20x 用户同病；还有人区分「限额刷新」与「控制面板可见的 reset」。

**口径**：
- 到账失败是 **社区高置信体感 + 未由 OpenAI 官方帖背书的 bug 说辞** → 写作标 `[社区/调查中]`
- 对 runbook：礼包类事件增加三列——**宣布时间 / 本账户可见时间 / 是否补发**
- 对 Hermes cron：长任务不要假设「昨天运营说了 reset → 今天一定有额度」

这与 07-13 三角笔记里的「额度熔断」同轴，但粒度从「有没有墙」细化到 **「礼包控制面是否收敛」**。

### 路由有自己的失败模式

JustinLin610（id [2076990577950785985](https://x.com/JustinLin610/status/2076990577950785985)）描述的企业习惯接近公开常识：格式化/易任务走 seed、qwen、dpsk；agentic 难任务走 Fable / Sol。订阅侧「折算 token 可能远超套餐价」的媒体数字 **标[待验证]**，只作量级直觉。

线程里更有用的是反方：
- **难度分类本身难**；中途换模有 context 污染
- 路由把风险挪到 classifier：便宜模型静默失败 → 返工成本吃掉节省

机器之心转述南大工作（id [2076852682908918009](https://x.com/jiqizhixin/status/2076852682908918009)；arXiv **2606.01351**，opencli 拉全文 503 → `[待核]`）：multi-agent 是「求解」与「信息过载」的拔河；**重推理模型当 orchestrator 会因 context squeezing 崩溃**（Reasoning Trap）。

与 ① 对齐：Fusion 叙事是「编排让贵模型便宜」；Reasoning Trap 叙事是「错误的编排角色让强推理变负债」。两者不矛盾——**委托图与上下文策略**决定哪边发生。

## 观察-动作层：只记进账单的增量

完整四路径对照见 [[调研/2026-07-14-桌面Computer-Use多路径对照-pi-cua-Codex.md]]。07-14 日窗增量（yibie 综述，id [2076866515073405214](https://x.com/yibie/status/2076866515073405214)）：

| 增量 | 进哪一维 |
|------|----------|
| Codex CU「感官上像真的」 | 产品完成度 / 演示价值；闭源难嵌任意 harness |
| Pi v0.4.3 幽灵光标 | 可观测性 → 降误操作；权限/回滚仍是门槛 |
| Pi 并行子 agent | 直接乘 **fanout** 与跨 App 权限面 |
| Claude 无 native 桌面 CU | 选型空白，不是优劣判决 |

**一句话**：computer-use 的并行子 agent 不是「功能列表多一项」，是乘子 ② 的新入口。

## 运营账本检查单（可执行）

```text
[A 任务单位]
[ ] 本任务成功定义（可 merge / 可演示 / 可回放）写清了吗？
[ ] frontier 调用预算：次数上限 / 平均 prompt 体积上限
[ ] worker 承接比例有没有目标（哪怕是定性：高/中/低）

[B 产品乘子]
[ ] context：默认紧；仅超大输入拉高；禁止「能开最大就开最大」
[ ] juice：默认 medium；xhigh 要写观察理由
[ ] fanout：默认 0 或 ≤N；子代理 fresh history 还是 full copy？
[ ] auto-review：全开 / 抽样 / 关闭 — 写死
[ ] 输出日志字段：fanout、子上下文策略、是否触发审查

[C 控制面可靠性]
[ ] 本周额度基线与撞墙策略（dump 落盘 + 可恢复）
[ ] 若存在 banked reset / 礼包：记录宣布源、本账户到账时间、未到账是否升级
[ ] 路由表：档位 × 任务类型；标「社区/内部经验」还是「硬 SLA」
[ ] 错分回退：便宜模型失败后如何升级，会不会带着污染 context

[D 观察-动作层（若用 CU）]
[ ] 驱动路径：cua / pi / 产品插件 / 移动验证
[ ] 并行子 agent：是否允许；跨 App 权限范围
[ ] 回滚与人工接管路径（幽灵光标不等于可接管）
```

## 对 Hermes / Gracker 的默认

| 默认 | 绑定的维 |
|------|----------|
| 轻规划 + 窄 dump 子任务 | ① 委托 |
| 禁止默认父上下文整包复制给 N 子代理 | ② 乘子 |
| cron 长任务假设额度可能未 reset | ③ 可靠性 |
| worker 档位注释写「社区经验」并挂乘子表 | ②+③ |
| CU 仅沙箱/低权限任务默认开 | D |
| 报告同时给 cost/task 线索与失败模式 | ① |

## 与三角瓶颈的衔接

07-13 evening 写的是生成变便宜之后的 **审查 · 额度 · 对抗**。本篇把额度轴拆成 **乘子 + 控制面到账**，把编排经济从「生成侧」接到「账单侧」。Ghostcommit 类媒体指令隔离仍归对抗轴，不在此重复展开。

## 边界

- Fusion cost/task 与 arXiv 2606.01351 全文均未在本机复现/精读
- reset bug 说辞来自用户回复，非 OpenAI 官方 changelog
- 8000 美元/月折算等媒体数字 `[待验证]`
- HBM/memory-bound 仅作物理层旁注，不做基础设施选型结论
- 日窗 metrics：`returned=88 in_window=62 ge30=4 kept=8 day=2026-07-14`；主硬证据仍大量来自 07-13

## opencli 日志（摘要）

```
opencli twitter search ... since:2026-07-14  # 7 路，见 master-research
opencli twitter thread 2076955392022614461  # reset
opencli twitter thread 2076990577950785985  # routing cost
opencli twitter thread 2076866515073405214  # CU 综述
opencli twitter thread 2076852682908918009  # Reasoning Trap
opencli twitter thread 2076996658802372815  # memory-bound
python3 <hermes-bin>/opencli_postprocess.py（路径已脱敏） --day 2026-07-14 --ge30 --min-likes 10
# returned=88 in_window=62 ge30=4 unique_ids=87 kept=8 top5_authors=jietang,DanDr1s,michael_timbs,JustinLin610,ScarletKc_
opencli arxiv paper 2606.01351  # HTTP 503
```
