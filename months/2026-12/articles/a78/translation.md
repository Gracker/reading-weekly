# MiniMax Code：面向 Agent 效率的 Harness 工程

MiniMax Code：面向 Agent 效率的 Harness 工程 MiniMax Code1 | MiniMax-AI/minimax-code

Agent Harness 常被视作模型外的一层薄封装；然而在 230 道任务上使用同一 M4 检查点横向评测八款主流编码 Harness 的结果表明，尽管第一梯队得分趋同，单任务 Token 成本却相差近三倍。因为一个靠透支用户精力来节省算力的 Agent 只是把账单转嫁成了人类注意力税，我们在非劣效质量门禁下将全系统效率定义为 “单位稀缺资源所交付的有效工作量”，并沿三个以人为中心的层级展开建模：Token 效率（消除上下文的二次方级重复读取）、注意力效率（通过非对称模型协同将开发者从多窗口盯屏监工中解放出来）以及杠杆效率（将经过验证的工作流封装为跨任务复利增值的技能（Skills） 、插件（Plugins）与轻应用（Mini Apps） ）。围绕三层协同工程化的 MiniMax Code 位于帕累托前沿——以减少 57% 的 Token（不到单任务一半的 Token 成本）对齐 Claude Code 的前沿质量，且没有任何一款 Harness 能在消耗更少 Token 的同时取得更高得分—— 并以 MIT 许可证开源。

(a) Three-Layer Agent Efficiency (b) Same M4 Across 8 Harnesses (230 Tasks) Efficiency = accepted work / scarce resource 59

```
   1. Token Efficiency              save compute                                                                      MiniMax Code oh-my-pi                Claude Code
   Cut quadratic context re-reading every turn.                                                                 58
```

Score (%, higher is better)

```
    Prefix Freeze Tool Search         PTC      CU/BU
```

OpenCode 57 leaner context → longer autonomous runs

reuse cuts future cost DeepSeek Harness

```
   2. Attention Efficiency      save human focus                                                                               Codex
   One thread; step in only on key decisions.                                                                   56
```

```
    Coordinator      Non-blocking           Self-check                                                                             −57% tokens vs. Claude Code
```

20.7M vs. 48.2M per task 55 freed focus → package proven workflows

```
   3. Leverage Efficiency         compound reuse
                                                                                                                54        pi           Hermes
```

Build once; reuse across tasks at low tax.

```
    Skills   Plugins Mini Apps Shared Context
                                                                                                                     15      20     25     30     35     40     45      50
```

Tokens per assigned task (M, lower is better)

```
     Quality gate: non-inferior task quality required                                                           Pareto frontier: none scores higher on fewer tokens
```

![图 1，第 1 页](images/zh-p01.png)

图 1 | MiniMax Code 的全系统效率。（a）围绕以人为中心的三个层级——Token、注意力与杠杆 ——系统性构建效率工程：前层节省向后层传导，封装后的工作流在后续任务中产生复利收益，且每一项收益均须通过非劣效质量门禁（第 2 节）。（b）在 230 道任务上使用同一 M4 检查点评测八款主流编码 Agent Harness，MiniMax Code 位于帕累托前沿，以单任务减少 57% Token 的消耗对齐 Claude Code 的前沿得分（第 6.5 节）。

图中文字：（a）三层效率，等于已验收的工作除以稀缺资源。Token 效率是省计算，少做每轮上下文的二次方重读，手段包括前缀冻结、工具搜索、PTC、桌面和浏览器操作。注意力效率是省人的注意力，一条线程，只在关键决定时介入，靠协调器、非阻塞和自检。杠杆效率是一次做好、低税复用，形式是技能、插件、轻应用和共享上下文。质量门禁要求任务质量不得更差。（b）同一 M4、八个 Harness、230 项任务。纵轴是得分，越高越好；横轴是每个已分配任务的 Token（百万），越低越好。点上标着 MiniMax Code、oh-my-pi、Claude Code、OpenCode、DeepSeek Harness、Codex、pi、Hermes。旁注写比 Claude Code 少 57% Token，每任务 20.7M 对 48.2M。没有谁用更少 Token 拿到更高分。

1 通讯请联系 MiniMaxCode@minimax.io。

通讯作者：MiniMax Code © 2026 MiniMax. All rights reserved

## 目录

```
1 引言                                                                                              3
  1.1 为何聚焦效率而非能力 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            3
  1.2 三类稀缺资源 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      4
  1.3 Harness 与模型的协同调优 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            5
2 效率建模                                                                                            6
  2.1 基本定义 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    6
  2.2 三大层级：资源分母与核心指标 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                  6
  2.3 跨层效率传导 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      8
  2.4 质量约束 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    9
3 Token 效率                                                                                10
  3.1 问题：隐形的上下文税 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10
  3.2 工具搜索（Tool Search） . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11
  3.3 程序化工具调用（PTC） . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
  3.4 前缀缓存友好的设计 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14
  3.5 上下文压缩与记忆 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 16
  3.6 面向桌面操作与浏览器操作的高效感知 . . . . . . . . . . . . . . . . . . . . . . . . . . 16
4 注意力效率                                                                                  21
  4.1 协调器架构与注意力机制 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 21
  4.2 人机边界文本向注意力分钟数的折算 . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
  4.3 八组基准对比评测 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
  4.4 高性价比模型配对与运行范式 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26
5 杠杆效率                                                                                  28
  5.1 轻应用（Mini Apps）：面向人类与 Agent 的双界面封装 . . . . . . . . . . . . . . . . . 28
  5.2 插件、插件市场与上下文持有成本 . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
  5.3 盈亏平衡复用与测量边界 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 29
  5.4 团队与产品案例研究 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 30
6 基准评测                                                                                         32
  6.1 评测原则 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 32
  6.2 公开基准评测 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
  6.3 自建效率基准评测 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 33
  6.4 跨模型代际与家族的 Harness 收益 . . . . . . . . . . . . . . . . . . . . . . . . . . . . 34
  6.5 与其他 Harness 的横向对比 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 35
7 相关工作                                                                                           36
8 讨论                                                                                              37
  8.1 跨层权衡 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 37
  8.2 局限性 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
  8.3 后续工作 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 38
9 结论                                                                                             38
附录                                                                                               44
```

## 1. 引言

Agent Harness 常被视作前沿模型外围的一层薄封装——似乎真正的科学都发生在模型训练之中，而 Harness 不过是凭直觉拼装的手艺活。然而，当我们在八款主流编码 Agent Harness 中运行同一个 M4 检查点（Checkpoint）并评测 230 项任务时，排名前六的系统最终得分相差不超过 1.31 个百分点（56.87%–58.18%），但单任务 Token 消耗却相差高达 2.3×（单任务 20.68M 对比 48.23M，在全部八款 Harness 间更是相差 2.8×；见第 6.5 节）。模型训练决定了能力——即 Agent 能否完成一项工作；而 Harness 工程决定了 Agent 效率——即每一项有效交付工作需要付出多少成本。此外，最终买单的是人而非机器：如果一个 Agent 虽然削减了机器 Token，却让开发者因时刻盯守窗口、反复重申指令而精疲力竭，那它只是将算力开销转嫁成了“人类注意力税”（Human Attention Tax）。因此，我们将“模型—Harness”组合作为一个完整的实验系统加以研究，在非劣效质量门禁约束下，围绕三个以人为中心的层级优化有效交付工作量除以所消耗稀缺资源（图 1）：面向机器 Token 的 Token 效率、面向人类注意力的注意力效率，以及面向可复用能力的杠杆效率。

### 1.1. 为何聚焦效率而非能力

过去两年间，Agent 评测基准主要奖励能力上限：即模型能否独立解决更难的问题，或维持更长的任务跨度（Horizon）。在 Kwa et al. (2025) 追踪的评测集上，自 2019 年以来，前沿 Agent 以 50% 可靠性完成的任务时长大约每七个月翻一番。然而，日常开发任务上的能力趋同，暴露出不同 Harness 之间悬殊的成本差异；这使得实际部署的瓶颈不再是前沿智能能否完成一项工作，而是每一项有效交付任务在算力消耗、人工监督与团队复用上是否足够经济，足以支撑整个工作日的持续运行。在构建 MiniMax Code、并每天使用 MiniMax Code 构建 MiniMax Code 自身的过程中，我们遇到了三种形态的成本：

• Token 与轮次开销高昂。一项成功的任务仍可能耗费上百次请求，每次请求都要重新读取不断增长的上下文。仅工具定义就可能主导早期轮次的开销：连接 162 个 MCP 工具时，尚未开始任何实质工作，每次请求就已占用约 46k Token（第 3.2 节）。

• 耗费心力。 Agent 固然能够完成任务，但人仍需反复重申约束、检查进度，并在不同会话之间搬运上下文。

• 重复劳动。优质的工作流被困在单一会话之内；换一位团队成员或换一个代码仓库，一切又得从头开始。

这些成本绝非细枝末节。在一项面向资深开源维护者的随机对照试验中，尽管参与者主观认为 AI 提升了开发速度，2025 年初的 AI 工具实际上却使任务完成时间增加了 19% (Becker et al., 2025)； OpenAI 对 Agent 原生工程的总结同样将人类的时间与注意力指认为核心约束资源 (Lopopolo, 2026)。遵循 Schwartz et al. (2020) 的理念，我们将成本与质量并列为一等结果指标，将效率分母从机器算力拓展至人类注意力与可复用能力，并通过验证器对完整系统——即运行在 Harness 内的单模型或按角色分工的模型组合——进行端到端评测。本报告做出三项贡献（各层级的实证成熟度刻意保持不同梯度）：

• 统一的效率建模框架（第 2 节）：将价值与资源之比定义为评测集总量之比，建立各层级的资源分母（含多模型价格加权成本）、跨层传导方程，以及预先设定的非劣效质量门禁。

• 受控的 Token 层消融与跨 Harness 实证（第 3 节与第 6 节）：针对重复上下文账单中的每一项开销设计对应机制——工具搜索（Tool Search）、程序化工具调用（PTC）、前缀缓存友好型窗口、上下文压缩（Compaction）与记忆机制，以及紧凑的浏览器操作（Browser Use）与桌面操作（Computer Use）感知——在 M4 检查点及多款 Flash 级模型（M3.1-Flash 与 DeepSeek-V4.1-Flash-1017）上完成受控评估，并在 230 项任务上对八款主流编码 Harness 展开横向对比。

稀缺资源（承担

```
  效率层级                                       典型浪费                           指标与分母（第 2 节）
```

方）

```
                         机器 Token（机          未使用的工具定义；完整回填的工具               𝜂tok = 𝑊 /𝜏，式 (3)；
```

Token 效率

```
                         器）                  输出；导致缓存未命中的前缀变更                𝜂cost = 𝑊 /𝐶cost ，式 (4)
                         人类注意力（个             反复重申约束；跨会话搬运信息；轮               𝐸 = 𝑊 / 𝐴，注意力分钟
```

注意力效率

```
                         人）                  询进度；可避免的返工                     数 𝐴，式 (6)
```

Í

```
                         可复用能力（团             经验留存于单一会话；每个已安装工               Λ𝑐 = Δ/( 𝐵 + 𝑀 )，构
```

杠杆效率

```
                         队）                  具带来高昂的上下文持有成本                  建与维护 𝐵 + 𝑀 ，式 (8)
```

![表 1，第 4 页](images/zh-p04.png)

表 1 | 三类稀缺资源与效率层级。Token 效率与注意力效率均以有效交付工作量 𝑊（第 2.1 节）除以当前资源消耗；杠杆效率 Λ𝑐 度量单位能力成本所带来的无量纲节省，在统一的质量门禁（第 2.4 节）下降低未来任务的分母开销（第 2.3 节）。

```
    Machine: tokens                                                                          Section 3
   requests 𝑗 = 1, . . . , 𝑁 ;                                             input grows with
   each re-reads its context                                               history; static prefix
```

is paid 𝑁 times

```
    Human: attention                                                                      Section 4
   agents run in parallel;                                                    value judgment
   the human is serial                                                        coordination
```

```
    Team: reusable capability                                                              Section 5
   built once at cost 𝐵,                                                   each reuse saves tokens
   reused 𝑛 times           Skill / Plugin     task   task   task   task   and attention Δ
```

![图 2，第 4 页](images/zh-p04.png)

图 2 | Agent 工作流在三类资源上的消耗分布（示意图；高度与长度非实测数值）。每次请求都会重新读取上下文，人类注意力一次只能串行处理一个会话，而可复用能力只需构建一次即可降低后续任务的成本。

• 注意力与杠杆评测协议及高性价比模型配对（第 4 节与第 5 节） ：提出注意力折算协议，在不同并发上限（ 𝐾 ∈ {3, 5}）与 45 组参数敏感性网格上开展八组对比评估；通过 111 项任务的协调器—工作节点（Coordinator–Worker）实验证明，在 API 定价场景下，将 M4 协调器与 M3.1-Flash 或 DeepSeek-V4.1-Flash-1017 工作节点配对，相比 M4 High + M4 Medium 可降低 55%–77% 的价格加权成本，同时保持较高的协调器评分量表（Rubric）得分；并给出技能（Skills）、插件（Plugins）与轻应用（Mini Apps）的复用盈亏平衡分析。

为支持对本文所研究 Harness 机制的审阅与复现，MiniMax Code 的独立终端客户端、无头 CLI （Headless CLI）及进程内运行时（In-Process Runtime）已基于 MIT 许可证开源，仓库地址为 https://github.com/MiniMax-AI/minimax-code。

### 1.2. 三类稀缺资源

表 1 与图 2 对比了这三类资源。机器 Token 在每次请求时均会重新计费，因此静态前缀与累积的工具输出会被反复买单。人类注意力无法在多个并发会话之间无损并行，否则必然伴随切换开销、插件（Plugins）与轻应用（Mini Apps）—— （ 𝐴recap ）与重复纠偏。可复用能力——技能（Skills）既需要投入前置注意力来构建，又会在每次请求中附加持有成本，除非 Harness 严格约束其上下文占用。“Token → 注意力 → 杠杆”的顺序从最高频的机器开销一路延伸至团队层面的复利积累，恰与

```
Token Layer Session Context & Execution Engine               Section 3 · ∼90% of delegated tokens        Reuse
```

Flywheel

```
 1. Prefix Freeze         2. Tool Search           3. PTC (run_code)        4. Compact CU/BU
 Freeze prompt, tools     Defer schemas &          Batch calls in JS;       Compact DOM/GUI
 & catalog per            load on demand           large intermediate       views + programs              −Δtok
 window (−95.9%           (−46.4% input on         outputs stay in          (−40% / −51%              skips repeated
 uncached).               162 tools).              sandbox.                 tokens).                   exploration
```

5. Async Compaction & Memory: rebuild context in background past 𝐿soft , keep ledger constraints intact, and retrieve archived transcript & memory on demand.

cheaper, clean sessions enable longer autonomous runs & multi-task coordination Attention Layer Human–Coordinator Plane Section 4 · ∼10% of delegated tokens

```
 Human                  Coordinator Agent (M4 High / Medium)            External Working State
 One persistent         Owns lifecycle & closure; 20-slot               Persistent ledger
 thread; steps in       non-blocking queue; turn-boundary               (≤500-tok active
 only on login,         batching; 4k cap & pre-delivery check; no       constraints), task graph,         −Δatt
 payment, or            GUI/browser tools.                              AGENTS.md.                    fewer steering
```

submission. & rework turns

Routine & delegated regime: M4 coordinator + Complex single-session regime: M3.1-Flash or DeepSeek-V4.1-Flash-1017 workers M4 solo for tightly coupled, (55%–77% lower API cost, 111 tasks). long-horizon work.

```
            freed attention invests in 𝐵𝑐                  deferral bounds holding cost ℎ𝑐
```

Leverage Layer Reusable Capability Plane Section 5 · built once, amortized across tasks

```
 Skills (mcode-stack)              Plugins & Marketplaces           Mini Apps (e.g., Video)
```

Packaged

```
 Portable SKILL.md                 Decoupled catalog; deferred      Dual human UI + agent tools
 engineering & review stacks;      MCP 285 → 12 tok (23×            on shared persistent project      skills, plugins
 1 line until loaded.              lower 𝑟𝑐∗ ).                     state.                             & Mini Apps
```

Open-Source Runtime (@minimax/code 0.8.0) System-Wide Quality Gate (𝑄 ≥ 𝑄 0 − 𝜀, Section 2.4) pi turn loop (MIT), sandbox-runtime (Apache-2.0), −57.1% raw tokens vs. Claude Code on M4 (230 tasks, and host permission gate. −0.59 pt; Section 6.5).

![图 3，第 5 页](images/zh-p05.png)

图 3 | MiniMax Code 按三大效率层级（Token → 注意力 → 杠杆）组织的全系统架构。在单会话内部，五项机制共同约束 Token 与观测成本；在跨会话层面，M4 协调器（占委派任务总 Token 的 ∼10%）统一管理单一人工交互线程与外部状态，在常规任务上与 Flash 工作节点配对，而在强耦合任务上保留 M4 单会话独立执行；在跨任务层面，封装后的可复用能力在全系统统一的质量门禁下实现成本节省的复利累积。

效率增益的跨层传导路径一致（第 2.3 节）。

### 1.3. Harness 与模型的协同调优

本报告从 Harness 一侧展开论述。在 MiniMax Code 中，开源终端界面与轮次循环（自研代码基于 MIT 许可证发布，并保留上游版权声明）构建于 MIT 许可的 pi (pi-mono) (Zechner, 2026) 与 Apache-2.0 许可的 sandbox-runtime (Anthropic, 2026b) 之上，并在其上构建了上下文、工具发现、程序化调用、感知、协调与能力复用各层（图 3） 。由于交互界面与接口设计会改变同一模型的实际表现 (Yang et al., 2024)，我们将效率视为“模型策略 m 与 Harness ℎ”二元组 (m, ℎ) 的联合属性，并遵循四项工作准则：（1）每一项改动均须对照第 2.4 节的质量门禁进行验证；（2）当模型迭代变更时，重新校准 Harness 的各项阈值； （3）检验 Harness 增益能否跨模型代际（从 M3.1-Flash 到 M4）以及跨外部 Flash 模型家族（DeepSeek-V4.1-Flash-1017，第 6.4 节）迁移； （4）充分利用

角色非对称性——委派的工作节点消耗约 90% 的 Token，而协调器仅消耗约 10% 的 Token，却主导着约束保持与交付验收——在常规及委派工作上将 M4 协调器与 Flash 级工作节点配对，而在复杂的单会话任务上保留 M4 独立执行（第 4.4 节）。我们将同样的效率准则运用于 Harness 自身的工程研发：先利用轻量级终端构建版本，在经人工审阅的小规模诊断切片上快速迭代，再在全量基准与留出基准集上验证全局质量与成本收益（第 6.1 节） 。本文不探讨模型训练；所有结论均聚焦于给定模型检查点在特定 Harness 下的运行表现。

## 2. 效率建模

本节对第 3–6 节所共用的交付价值、各层级资源分母、跨层传导关系以及非劣效质量门禁进行形式化定义（完整符号汇总见附录 B 中的表 17）。

### 2.1. 基本定义

我们在任务集 X 上评估系统 𝑠 = ( 𝑚, ℎ)——即运行在 Harness ℎ 内的单模型 𝑚 或多模型策略 m。每项任务 𝑥 结束时均获得归一化验证器得分 𝑞 ( 𝑥 ; 𝑠) ∈ [0, 1]，并由此导出二元采纳指标 𝑎 ( 𝑥 ; 𝑠) ∈ {0, 1} （在二元评测集上为通过/失败，在部分得分评测集上则取严格满分标准 𝑎 ( 𝑥 ; 𝑠) = 1[𝑞 ( 𝑥 ; 𝑠) = 1]；见附录 B.2） ，同时配有任务权重 𝑤 ( 𝑥 ) > 0（例如专业人员的预期完成耗时 (Kwa et al., 2025)；本文所有实验均取 𝑤 ( 𝑥 ) ≡ 1，并对全部计划运行轮次求和）。定义 2.1 (效率). 设 𝑐𝑘 ( 𝑥 ; 𝑠) ≥ 0 为系统在任务 𝑥 上消耗的第 𝑘 类稀缺资源量（无论该任务是否被采纳），𝑐sh 𝑘 ( 𝑠) ≥ 0 为无法归属到单一任务的共享资源消耗（如跨任务切换开销 𝐴recap 或全局协调器开销）。有效交付工作量与资源 𝑘 的效率定义为：

```
                             Õ                                                         𝑊 ( 𝑠)
                  𝑊 ( 𝑠) =         𝑤 ( 𝑥 ) 𝑎 ( 𝑥 ; 𝑠) ,      𝜂 𝑘 ( 𝑠) = Í                                     .   (1)
                             𝑥∈X                                            𝑥 ∈ X 𝑐 𝑘 ( 𝑥 ; 𝑠)   + 𝑐sh
```

𝑘 ( 𝑠)

以下三项性质约束着本文后续的所有测量。第一，𝜂𝑘 是总量之比，而非单任务比值的均值：未被采纳的运行对 𝑊 的贡献为零，但其全部成本仍计入分母，因此“低成本失败”绝不会显得高效；当 𝑤 ≡ 1 时，1/𝜂tok 即为每项有效交付任务的 Token 消耗（对于无二元通过阈值的连续得分评测集，我们将 Í 平均质量 𝑄 ( 𝑠) = | X1 | 𝑥 ∈ X 𝑞 ( 𝑥 ; 𝑠) 与单任务平均开销 𝐶 𝑘 ( 𝑠)/|X| 配对报告，通过 (𝐶 𝑘 /|X|)/𝑄 = 𝐶 𝑘 /𝑊𝑄 与质量加权价值 𝑊𝑄 = |X| 𝑄 保持一致）。第二，Token 层与注意力层共享分子 𝑊 ( 𝑠)，而杠杆层则以单位能力成本所节省的 Token 数或分钟数来度量可复用能力的无量纲回报 Λ𝑐 ，使三个层级的效率增益得以在连续任务流上复合叠加（第 2.3 节）。第三，固定模型 𝑚、对比不同 Harness ℎ1 与 ℎ0 ，可定义 Harness 增益比与跨模型交互项：

```
                                                 𝜂𝑘 ( 𝑚, ℎ1 )                 𝐺 𝑘 ( ℎ1 | ℎ0 ; 𝑚new )
                    𝐺 𝑘 ( ℎ1 | ℎ0 ; 𝑚 ) =                     ,     𝐼𝑘 =                             ,            (2)
                                                 𝜂𝑘 ( 𝑚, ℎ0 )                 𝐺 𝑘 ( ℎ1 | ℎ0 ; 𝑚old )
```

其中 𝐺 𝑘 > 1 表示存在可迁移的 Harness 增益，而 𝐼 𝑘 度量该增益在更强模型或外部模型上是进一步放大还是有所收缩（第 6.4 节）。

### 2.2. 三大层级：资源分母与核心指标

Í Token 层。在整个评测集的全部 𝑁tot = 𝑥 ∈ X 𝑁𝑥 次模型请求（包括所有共享协调器调用）中，第 𝑗 次请求读取 𝐿 𝑗 个输入 Token（其中 𝜅 𝑗 个命中前缀缓存）并生成 𝑜 𝑗 个输出 Token。单模型加权 Token 成本将未命中缓存的输入权重归一化为 𝛼u = 1： Õ

```
                             𝑁tot h                                           i                      𝑊
                     𝜏 =              𝛼u ( 𝐿 𝑗 − 𝜅 𝑗 ) + 𝛼c 𝜅 𝑗 + 𝛼o 𝑜 𝑗 ,                𝜂tok =       ,          (3)
```

𝜏 𝑗=1

```
                      Í      Í Í
```

并与各项原始分量（ 𝐿 𝑗 、 𝜅 𝑗 、 𝑜 𝑗 及单次运行请求数 𝑁 ）一并报告，以便读者按不同权重重新换算。当工作流将不同价格与能力的模型配对使用时——例如以 M4 协调器调度 M3.1-Flash 或 DeepSeek-V4.1-Flash-1017 工作节点（第 3.5 节与第 4.4 节）——设服务第 𝑗 次请求的模型为 𝑚 𝑗 ，其对应单价为 ( 𝑝𝑚 u , 𝑝c , 𝑝o )：

```
                    𝑚    𝑚
```

Õ

```
                                                    𝑁tot h                                              i                        𝑊
                                       𝐶cost =                u
                                                             𝑝𝑚   ( 𝐿 𝑗 − 𝜅 𝑗 ) + 𝑝𝑚
```

c 𝜅 𝑗 + 𝑝𝑚 o

```
                                                                                                  𝑜𝑗 ,            𝜂cost =             ,                         (4)
                                                                𝑗                    𝑗          𝑗
```

𝐶cost 𝑗=1

其倒数 𝐶cost /𝑊 即为每项有效交付任务的成本。跨模型对比在提供明确 API 价目表与人民币（CNY）总额的同时，报告以全 M4 配置为基准（1.00×，如第 4.4 节中的 M4 High + M4 Medium）归一化的无量纲成本比。在包含 𝑁 次请求的单次运行中，将第 𝑗 次请求拆解为系统提示词 𝑆、工具声明 𝐷 𝑗 、累积历史 𝐻 𝑗 ≈ ( 𝑗 − 1) 𝑔 以及当轮输入 𝑢 𝑗 （图 4）：

Õ 𝑁 𝑁 ( 𝑁 − 1)

```
                                      𝐿 𝑗 = 𝑆 + 𝐷 𝑗 + 𝐻 𝑗 + 𝑢 𝑗,                        𝐿 𝑗 ≈ 𝑁 (𝑆 + 𝐷
                                                                                                     ¯ + 𝑢¯) + 𝑔                             .                  (5)
```

𝑗=1 2

静态前缀会被重复计费 𝑁 次，而历史记录则随 𝑁 呈二次方增长。第 3 节中的每项机制分别针对其中一项：工具搜索（Tool Search）缩减 𝐷 𝑗 ，程序化工具调用（PTC）与动作批处理削减 𝑁 与 𝑔，上下文压缩（Compaction）与紧凑感知约束 𝑔，而压缩窗口冻结（窗口冻结）则保护前缀缓存命中量 𝜅 𝑗 。

```
                                𝑆: system prompt              𝐷 𝑗 : tool declarations        𝐻 𝑗 : accumulated history                  𝑢 𝑗 : turn input
```

```
                      (a) Unbounded loop: context tax compounds                               (b) MiniMax Code: bound each term
```

History snowballs (∝ 𝑔𝑁 2 ) Unbounded peak (turn 6) raw outputs re-read

```
                          Inline schemas 𝐷 𝑗                                                                               2. Compact history
```

Input tokens 𝐿 𝑗

```
                          re-billed each turn                                                                              PTC & perception bound 𝑔
```

1. Window freeze

```
                                                                                              preserve prefix 𝜅 𝑗          3. Tool Search
```

defer schemas to shrink 𝐷 𝑗

4. Multi-step programs PTC & batches cut turns 𝑁

```
                            1     2       3       4      5          6                            1          2    3       4     5                 6
                                      Request 𝑗 ( 𝑁 turns)                                                  Request 𝑗 (reduced 𝑁 )
```

![图 4，第 7 页](images/zh-p07.png)

图 4 | 单次运行重复上下文账单的构成剖析（示意图），见式 (5)。（a）未加约束时，内联工具声明 𝐷 𝑗 在全部 𝑁 次请求中被重复计费，原始历史 𝐻 𝑗 ≈ ( 𝑗 − 1) 𝑔 呈二次方复利式增长。（b）第 3 节对各项分别加以约束：压缩窗口冻结保留字节级完全一致的前缀缓存 𝜅 𝑗 ，PTC 与紧凑感知限制单步增长量 𝑔，工具搜索缩减 𝐷 𝑗 ，而多步程序与批处理则直接减少请求次数 𝑁 。

注意力层。人类注意力 𝐴 统计跨越 |X| 项任务的主动目标分钟数——包括任务内阅读 𝐴read,𝑖 、任务内编写 𝐴write,𝑖 ，以及任务间回顾 𝐴recap（重新熟悉上下文、轮询进度、会话切换与跨任务查找）—— 不包含被动等待时间：

Õ |X|

```
                                                                            𝐴recap                           𝑊                                            𝑊
 𝐴=                        𝐴read,𝑖 + 𝐴write,𝑖 + 𝐴recap ,           𝛾 =1−                ,   𝑌 = Í                               ,         𝐸 = 𝜂att =         = 𝛾 𝑌.
```

𝑖=1

```
                                                                                𝐴                    𝑖 ( 𝐴read,𝑖 + 𝐴write,𝑖 )                              𝐴
```

(6) 其中 𝛾 为任务内注意力占比，𝑌 为任务内注意力回报率， 𝐸 为每分钟注意力对应的有效交付工作量（第 4 节同时报告按小时计的吞吐率 𝐸hr = 60 𝐸，单位为任务数/小时）。在相同工作节点模型 𝑚 下，

将协调器 Harness ℎ1 与单会话基线 ℎ0 进行对比，注意力增益可分解为放大倍数与保持率之积：

```
                                                   𝐸1         𝛾1           𝑌1         1       𝑌1
                       𝐺att ( ℎ1 | ℎ0 ; 𝑚) =          =               ×          ≤        ·      ,              (7)
                                                   𝐸0         𝛾0           𝑌0        𝛾0       𝑌0
                                                           |{z}           |{z}
                                                           放大倍数           保持率
```

当 𝑌 不变时，该增益以 1/𝛾0 为上界，符合阿姆达尔定律（Amdahl’s Law） (Amdahl, 1967)。由于 𝛾 与 𝑌 存在交互作用——吸收会话切换能够提高 𝛾 ，精炼汇报内容即便在 𝛾 下降时也能提高 𝑌 ，而有损的信息转述则会降低 𝑌 ——因此以 𝐸 作为核心主指标，并将 ( 𝛾, 𝑌 ) 与质量指标结合起来共同解读。杠杆层。在单一资源账本内进行评估（统一采用加权 Token 或统一采用注意力分钟数，不跨单位混，对于一项构建成本为 𝐵𝑐 、累计维护成本为 𝑀𝑐 的可复用能力 𝑐（技能、插件或轻应用）加） ，若其在非劣效质量下经过 𝑛𝑐 次复用、单次节省量为 Δ𝑐,𝑖 （均值为 Δ̄𝑐 ），则其无量纲杠杆率、均摊单任务成本及盈亏平衡复用次数分别为： Í𝑛 𝑐 Δ

```
               𝑖=1 𝑐,𝑖                       𝐵 𝑐 + 𝑀𝑐         𝐵 𝑐 + 𝑀𝑐
        Λ𝑐 =           , 𝑐¯( 𝑛) = 𝑐0 − Δ̄𝑐 +          , 𝑛∗𝑐 =          .    (8)
             𝐵 𝑐 + 𝑀𝑐                            𝑛                Δ̄𝑐
```

当 𝑀𝑐 仅由固定的修订维护成本 𝑀𝑐upkeep 构成时（如在注意力账本上，或对于零上下文占用的能力） ，越过有限的盈亏平衡点 𝑛∗𝑐 后，¯𝑐 ( 𝑛) 将趋近于 𝑐0 − Δ̄𝑐 （图 5）；而当 𝑀𝑐 还在无关轮次中持续产生按请求计费的 Token 持有成本时，这一持续税负会移动渐近线位置，并要求达到最低单请求复用率方可实现盈亏平衡（第 5.3 节）。

cost per task

with capability: 𝑐¯( 𝑛) = 𝑐0 − Δ̄ + ( 𝐵 + 𝑀 )/𝑛

break-even

```
                                   𝑛∗ = ( 𝐵 + 𝑀 )/Δ̄                                  without capability: 𝑐0
```

net saving per task for 𝑛 > 𝑛∗

𝑐0 − Δ̄

```
                               4                       8              12                  16              20
```

reuses 𝑛

![图 5，第 8 页](images/zh-p08.png)

图 5 | 固定构建与修订维护成本 𝐵 + 𝑀 下可复用能力的均摊单任务成本，见式 (8)（持续性 Token 持有成本对渐近线的偏移推导见第 5.3 节）。越过盈亏平衡点 𝑛∗ 后，每一次后续复用均可带来趋近于 𝑐0 − Δ̄ 的净节省。

### 2.3. 跨层效率传导

由于 Token 层与注意力层共享同一分子 𝑊 ，注意力效率可通过 Token 效率进行因式分解（图 6）：

```
                         𝑊            𝜏                                          𝛾1         𝜌task
                 𝐸 =           ×            = 𝛾 𝜂tok 𝜌task ,          𝐺att =                 1
                                                                                    × 𝐺tok × task ,             (9)
                         𝜏            𝐴                                          𝛾0         𝜌0
```

|{z} |{z}

```
                        𝜂tok          𝜌
```

Í 其中 𝐴task = 𝑖 ( 𝐴read,𝑖 + 𝐴write,𝑖 )，而 𝜌task = 𝜏/ 𝐴task 度量每分钟任务内人工注意力所支撑的加权 Agent Token 消耗。记人工干预次数为 𝑛int 、平均编写耗时为 𝑤 ¯ ，会话切换次数为 𝑛sw 、单次切换恢

复开销为 𝑟¯，则有： Õ 𝐴write,𝑖 ≈ 𝑛int ¯

```
                                                          𝑤,             𝐴recap ≈ 𝑛sw 𝑟¯.                                 (10)
```

𝑖

更精简、更干净的上下文能够拉长自主运行跨度，并减轻“迷失在中间”（Lost-in-the-Middle）引发的约束漂移 (Liu et al., 2024)，从而降低 𝑛int ；反之，若在 𝑊 不变的情况下单纯消耗更多 Token，则只会等幅推高 𝜌 并压低 𝜂tok ，而不会改变 𝐸。在注意力账本上，释放出的注意力分钟数可投入可复用能力的创建与修订维护（成本为 𝐵𝑐 + 𝑀𝑐 ，注意力层回报为 Λ𝑐 ），从而在总价值为 𝑊𝑃 、基线注意力为 𝐴0𝑃 的任务流上闭合整个效率循环：

𝑊𝑃

```
                                          𝐸𝑃 =              Í                              .                              (11)
                                                 𝐴0𝑃   −        𝑐 ( Λ𝑐 − 1) ( 𝐵 𝑐 + 𝑀𝑐 )
```

满足 Λ𝑐 > 1 的可复用能力会在未来任务中形成效率复利；而未被充分复用的能力（Λ𝑐 < 1）则会拉低整体效率。

reuse removes repeated tokens and attention (Δtok , Δatt ) from later tasks: the loop closes

```
                            clean, cheap context                                   freed attention is
                               ⇒ longer runs                                          invested in
          Token               without a person              Attention                 capabilities            Leverage
```

Í

```
       𝜂tok = 𝑊 /𝜏                                         𝐸 = 𝑊/𝐴 = 𝛾 𝑌                                  Λ=     Δ/( 𝐵 + 𝑀 )
                                𝐸 = 𝜂tok · 𝜌                                         pays 𝐵 and 𝑀
 value per weighted token                          value per human minute                               savings per build cost
```

Quality gate on every arrow: a gain counts only if 𝑄 ( 𝑚, ℎ) ≥ 𝑄 ( 𝑚, ℎ0 ) − 𝜀 (Section 2.4)

![图 6，第 9 页](images/zh-p09.png)

图 6 | 三大层级之间的串联传导关系，见式 (9)–(11)。每一次跨层传导均须通过统一的质量门禁（第 2.4 节）。

### 2.4. 质量约束

只要某类高难度、低于平均效率的子任务集 𝐹 满足下式，放弃这些任务就会人为虚增总体效率 𝑊 /𝐶 ：

```
                                         𝑊 − 𝑊𝐹   𝑊                         𝑊𝐹   𝑊
                                                >                 ⇐⇒           <   .                                      (12)
                                         𝐶 − 𝐶𝐹   𝐶                         𝐶𝐹   𝐶
```

因此，每一项 Harness 优化都必须在明确的质量门禁约束下求解：

```
                             max 𝜂𝑘 ( 𝑚, ℎ)            满足            𝑄 ( 𝑚, ℎ) ≥ 𝑄 ( 𝑚, ℎ0 ) − 𝜀,                         (13)
```

ℎ

其中非劣效裕度在原生 0–1 量纲上取 𝜀 = 0.05——等价于 100 分制评测集上的 5 分以及通过率评测集上的 5 个百分点——且必须在实验执行之前预先固定，并通过 Δ𝑄 c = 𝑄 ( 𝑚, ℎ) − 𝑄 ( 𝑚, ℎ0 ) 的 95% 成对任务自助法（Paired Task-Bootstrap）置信区间 [ ℓ, 𝑢] 的下界 ℓ 进行检验 (Efron, 1979)（单侧检验 𝛼 = 0.025；见表 2 与图 7）。未预先设定非劣效裕度的对比实验仅报告置信区间而不宣称正式的优化判定结论；若资源节省伴随得分下降，则将其单独作为“成本—质量权衡”予以报告。

```
   质量变化（Δ𝑄    c 及其 95% 置信区
                                          目标资源（𝐶 𝑘 ）                    判定结论
```

间 [ ℓ, 𝑢]）

```
   优效（ℓ > 0）                              不高于基线                         有效优化
   非劣效（−𝜀 < ℓ ≤ 0）                        低于基线                          有效优化
   优效（ℓ > 0）                              高于基线                          质量—成本权衡；单独报告
```

成本—质量权衡（非有效优化）；单独

```
   劣效（𝑢 ≤ −𝜀）                             低于基线
```

报告跨越裕度边界（ℓ ≤ −𝜀 < 𝑢）

```
                    ，或                                                  门禁未决（不宣称为有效优化；补充运
```

低于基线

```
   未预设固定 𝜀 时 ℓ ≤ 0                                                      行轮次或按权衡报告）
```

不构成优化（成本持平/更高或质量退

```
   非优效（ℓ ≤ 0）                             不低于基线
```

化）

![表 2，第 10 页](images/zh-p10.png)

表 2 | 本报告中针对各层级目标资源 𝐶 𝑘（𝜏、𝐶cost 或 𝐴）的所有效率结论判定规则；同时一并报告任务得分、成功率、原始/未缓存/缓存命中/输出 Token 数、请求次数、重试次数以及每项有效交付任务的 Token 消耗。

quality 𝑄

```
                        valid optimization                                  trade-off
                       better or equal quality,                   better quality, more resources:
                          fewer resources                                report separately
```

ℎ0 𝑄0

```
                 valid: non-inferior,               ℎ1
```

non-inferior but costlier cheaper 𝑄0 − 𝜀

not an optimization

```
                       cost–quality trade-off:                                regression
```

quality outside margin

baseline 𝐶 𝑘 ( ℎ0 ) resource 𝐶 𝑘 (tokens, requests, minutes)

![图 7，第 10 页](images/zh-p10.png)

图 7 | 受质量约束的决策平面（示意图）。仅当 95% 置信区间保持在 𝑄 0 − 𝜀 之上时，资源节省才计为有效优化。

## 3. Token 效率

Token 效率旨在以更少的加权 Token 数 𝜏（式 (3)）完成相同的有效交付工作量。第 3.1 节剖析了 Agent 循环中重复计费的上下文账单；第 3.2–3.6 节依次介绍用于约束各项开销的五种 Harness 机制——工具搜索（Tool Search）、程序化工具调用（PTC）、前缀缓存友好的窗口设计、上下文压缩（Compaction）与记忆，以及紧凑的浏览器与桌面感知。遵循第 6.1 节的评测原则，每项机制在进入锁定评测之前，均先在小规模人工审阅的诊断轨迹上通过离线请求组装回放或轻量级终端构建进行快速迭代；锁定评测主要在 M4 检查点上运行完整基准套件，并辅以确定性的技能目录回放（第 3.4 节）以及在 M3.1-Flash 上开展的长对话压缩阈值扫描（第 3.5 节）。

### 3.1. 问题：隐形的上下文税

Agent 并非仅为上下文付费一次，而是在每次请求中都要为其买单。根据式 (5)，系统指令、工具声明以及累积的工具输出会在一次运行的全部 𝑁 次请求中被反复计费——只要前缀保持字节级完全一致，就按缓存权重 𝛼c 计费；一旦出现首个差异字节，其后内容均按完整的未缓存权重 𝛼u 计费。

其中有两项开销在不产生实际任务进展的情况下持续膨胀：工具定义随所连接的服务端数量而非用户目标扩展（接入 162 个 MCP 工具时，每次请求约占 46,168 个估算 Token），而冗长的中间工具输出则滞留在历史记录 𝐻 𝑗 中，在此后的每一轮请求里被反复重读。短会话主要为静态前缀买单；长会话则因历史累积而承受二次方增长的开销。为此，工具搜索（Tool Search）用于约束声明项 𝐷 𝑗 （第 3.2 节） ，窗口冻结用于维持缓存前缀 𝜅 𝑗（第 3.4 节）

```
                                 ，而程序化工具调用（PTC）   、上下文压缩与
```

紧凑感知则协同削减请求次数 𝑁 与单步历史增长率 𝑔（第 3.3、3.5 及 3.6 节）。

### 3.2. 工具搜索（Tool Search）

工具搜索（Tool Search）针对交错式“推理—行动”循环 (Schick et al., 2023; Yao et al., 2023) 中的工具声明项 𝐷 𝑗 进行优化。尽管 Harness 可以保持内置工具的精简，但用户连接的 MCP 服务端 (Anthropic and Model Context Protocol contributors, 2024) 与插件（Plugins）会在每一轮请求中注入完整的 JSON Schema。在我们的工具使用评测套件所涵盖的 32 个 MCP 服务端（共 162 个工具）中，内联声明在任务尚未开始前就已占据 46,168 个估算 Token（图 9）。即便前缀缓存能够对重复读取打折，缓存输入也并非免费：在表 3 的全量工具内联配置下，工具 Schema 约占总输入 Token 的 60%，并且在 𝛼c = 0.2 时依然是加权成本 𝜏 中占比最大的单一来源（约占 40%）。延迟加载的范围。几乎每轮都会用到的核心文件、搜索与 Shell 工具保持内联。来自 MCP 服务端与插件的扩展工具，在其 Schema 总量不超过 27.5k 估算 Token 且工具总数不超过 64 个（以符合模型服务商的函数数量上限）时保持内联；一旦超出任一上限，所有扩展工具将一并转为延迟加载（在较小上下文窗口及 PTC 轮次中则采用与窗口大小成比例的动态上限；见附录 D.1）。工具发现、目录索引与无损参数修复。两个客户端发现工具可在任意模型 API 上替代被延迟加载的工具声明（不同于特定服务商绑定的服务端搜索 (Anthropic, 2025)）：tool_search 基于 BM25 (Robertson and Zaragoza, 2009) 在工具名称、描述与参数上对延迟加载的 Schema 进行相关性排序（有别于学习型 API 检索器 (Qin et al., 2024)），返回精确的单工具匹配结果或分页的 mcp__<server> 列表；mcp_invoke 则在与直接调用完全一致的校验、钩子（Hooks）与权限门禁下执行延迟加载的工具。由于离线评测中针对英文 Schema 的跨语言中文查询 Recall@5 仅为 0.111 （而精确名称匹配可达 24/24），每次请求都会附带一份 ≤ 2,000 Token、按服务端分组的工具目录（完整列出各服务端工具或折叠为单行工具计数，确保部分展示绝不会暗示工具缺失）。此外，由于延迟加载工具的参数在传输时没有内联 JSON Schema 约束，mcp_invoke 会在 Schema 校验前执行无损往返类型转换（如数字字符串或对象包裹的数组）；在 M3.1-Flash 上，该修复机制将调用错误率从 3.15% 降至 0.46%，而 M4 本身已处于 0.41%–0.31% 的低错误率基线附近。压缩窗口内的前缀稳定性。若在会话中途每次连接或断开 MCP 服务端时都重新规划工具列表，就会改变前缀并引发额外的 ( 𝛼u − 𝛼c ) 𝜅 缓存未命中开销——在 150k 上下文、𝛼c = 0.2 的条件下，这大约相当于单轮缓存命中输入成本的 4×。为此，工具搜索改为在每个压缩窗口内冻结内联工具声明与工具目录（图 8） ：通过 tool_search 按需获取的 Schema 保留在对话历史的工具返回结果中，而不修改顶层工具列表；已移除的工具在调用时返回明确的不可用提示；窗口中途的工具变更则作为用户消息通知追加在缓存前缀之后。评测结果与过程指标权衡。我们在 M4 检查点上对工具搜索进行了评测（采用直接工具调用、5 轮重复运行及预设非劣效裕度 (Piaggio et al., 2012)；详见附录 B.3），评测涵盖基于 32 个 MCP-Atlas 服务端 (Bandi et al., 2026) 构建的 42 任务中英双语主套件（非劣效裕度为 −5 pt）以及横跨 7 个 25k–44k 工具池的 16 任务阈值套件（非劣效裕度为 −3 pt），加权成本 𝜏 按 𝛼c = 0.2, 𝛼o = 4 计价（表 3、图 10） 。在接入 162 个工具时，延迟加载使输入 Token 减半（从 1,016k 降至 545k），在通过率提升 +4.5 pt 且满足非劣效检验的前提下，将估算成本 𝜏 降低了 44% [26, 64]（点估计为 −43.8%）：首次请求减少了 43k 工具 Token，而未缓存输入几乎不变，因为节省主要来自每次请求都会重读的缓存前缀。在阈值套件上，27.5k 预算在 25k–44k 各工具池上整体节省了 45% 的输入 Token 与 39.2% 的成本（各工具池规模下节省 38%–64%） ；1.3k Token 的工具目录将首次有效工具调用提前了 39%（从第 6.3 次请求提前至第 3.8 次），从而将总输入进一步降低 11%；窗口冻结则在 54 组

Turn 𝑡 first request of the window

```
                                                  Tool declarations        Deferred-tool catalog
 System prompt                                                                                          Conversation history       User message 𝑡
                                               frozen for the window       request-only, frozen
```

Between turns an MCP server is added, removed, or changes a tool: the tool list and catalog stay unchanged; new tools are only searchable, removed tools return “not available”, and the change is stated in the next user message.

Turn 𝑡 + 1 after the change

```
                                                   Tool declarations       Deferred-tool catalog           History incl.         Availability notice
```

System prompt

```
                                                     byte-identical           byte-identical              user message 𝑡        + user message 𝑡 + 1
```

```
                                                   cached prefix: everything sent in turn 𝑡 is reused                                new input
```

Without the window, re-planning the tools would change the tool list or catalog and invalidate the cache from that point on, so the whole conversation history would be re-processed as uncached input. The window ends at the next compaction, which rewrites the history anyway; the following turn plans the tool set again from the current tools.

![图 8，第 12 页](images/zh-p12.png)

图 8 | 单个压缩窗口内的请求布局。会话中途的工具变更以尾部通知的形式追加，而非修改工具声明或目录字节，从而完整保留缓存前缀。

```
                                                         All tools inline (Tool Search off)                 Tool Search, 512k or 1M window
```

50k

Tool-definition tokens per request 46.2k 40k

30k fixed budget 27.5k 20k 12th server: 66 tools exceed the 64-tool cap, so all MCP tools are deferred 10k 2.0k 0

```
                                              1                     8                   16                         24                     32
                                             (5)                  (32)                 (94)                      (129)                  (162)
```

MCP servers connected (tools)

![图 9，第 12 页](images/zh-p12.png)

图 9 | 32 个 MCP 服务端（共 162 个工具）逐一接入时每次请求的工具定义 Token 数变化（离线统计，不含核心工具）。在 162 个工具全部接入时，内联声明增长至 46.2k Token；在 27.5k 固定预算（适用于 512k/1M 窗口）下，64 个工具的数量上限会从第 12 个服务端起（达 66 个工具）将全部 MCP 工具转为延迟加载，使每次请求的工具开销降至约 2.0k Token（在 128k 窗口下，0.15× 即 19.2k 的预算上限会提前一个服务端触发）。

配对会话中使工具变更后的前缀字节一致率从 0% 提升至 100%，将未缓存输入削减了 95.9%（与 M3.1-Flash 上 −94.7% 的降幅一致） 。延迟加载的额外开销体现在过程指标而非通过率上：搜索步骤使首次有效工具调用推迟了约 1 次请求（主套件上为 2.9 → 3.9，阈值套件上为 2.0 → 2.8） ，平均每个会话增加 3.5 次请求（13.3 → 16.8，+26%），每会话调用错误数从 0.13 次翻倍至 0.26 次，并在 30 个无需工具的会话中触发了 2 次无害搜索——但由于每次请求都少重读 43k 前缀 Token，总输入消耗依然下降了一半。

```
                                 工具搜索（162 个工具）                        工具目录             预算上限（25k–44k 集合）
 单会话均值                           全量内联             开启          无目录        有目录           全量内联             27.5k
 通过率（%）                            88.5         93.0           92.0        93.0          84.7          87.4
 Δ 通过率，pt [95% CI]                 +4.5 [−0.5, +10.5]           +1.0 [−3.5, +5.5]          +2.7 [−1.1, +7.9]
 非劣效裕度，pt                                 −5                           −5                         −3
 输入 Token                        1,016k        545k            613k      545k           1,165k        636k
 未缓存输入 Token                      34.9k       29.0k†          35.5k      29.0k           38.2k        30.3k
 请求次数                             13.3         16.8            18.0      16.8†           16.5         15.1†
 单次通过输入 Token                    1,148k        586k            666k      586k           1,376k        727k
 相对估算成本 [95% CI]                 −43.8% [−64.3, −25.8]        −11.6% [−21.3, −2.5]       −39.2% [−57.7, −23.0]
 𝐺tok ，式 (2)                             1.87                        1.14                        1.70
```

![表 3，第 13 页](images/zh-p13.png)

表 3 | M4 检查点上的工具搜索评测结果（直接工具调用，单会话均值；主套件包含 40 个可判分任务共 200 组配对运行，阈值套件包含 555 组配对运行；详见附录 B.3）。三组对比均通过预设的非劣效裕度检验；除 † 标注项外，其余配对资源差异均具有统计显著性（95% CI 不包含 0）。

```
                                           (a) Δ pass rate (pt)             (b) Ratio to baseline (×)
```

Catalog and search vs. search without a catalog

Deferral at 27.5k tokens vs. all tools inline, 25k–44k-token tool sets

Deferral of 162 tools vs. tool discovery disabled

Argument repair vs. deferral without repair

Compaction-window freeze vs. tool set planned every turn

```
                                            −4     0    +4    +8 +12        0     0.2 0.4 0.6 0.8   1   1.2 1.4 1.6
```

```
   Δ pass rate, 95% CI         Pre-specified non-inferiority margin
   Input tokens        Call-error rate       Uncached input after a tool change
```

Filled markers: interval excludes 1× (b) or lies above the margin (a); hollow: otherwise. Bars: 95% confidence intervals. All tools called one per request.

![图 10，第 13 页](images/zh-p13.png)

图 10 | M4 上的工具搜索受控消融评测。(a) 通过率变化及其 95% CI 与预设非劣效裕度。(b) 实验组相对于基线的资源或错误率比值（1× 表示无变化）。五个子组件中有四项通过检验；参数修复则因 M4 本身较低的基线错误率而被吸收。

### 3.3. 程序化工具调用（PTC）

工具搜索缩减了声明项 𝐷 𝑗 ，而程序化工具调用（PTC）则旨在同时削减式 (5) 中的请求次数 𝑁 与历史增长项 𝐻 𝑗 ；该机制建立在可执行代码动作 (Wang et al., 2024) 以及面向工具的类型化代码 API (Anthropic, 2025; Jones and Kelly, 2025; Varda and Pai, 2025) 之上。基于工具的程序编排与缓存交互。启用 PTC 后，模型为 run_code 编写异步 JavaScript 函数体，在无默认文件系统、网络或进程全局对象的沙箱工作线程中调用 tools.*。每一次 tools.* 调用都会经过宿主环境的标准 Schema 校验、钩子（Hooks）与权限审批，并以结构化错误值代替异常抛出，确保单次调用失败不会丢弃同批次其他并发调用的结果。用户交互、会话控制、技能加载、 tool_search 以及子 Agent 派发工具仍保留在顶层，以便模型在生成程序前先加载延迟工具的 Schema。在 run_code 内部，工具以紧凑的 TypeScript 类型签名形式呈现（原本占 25k–44k Token 的 JSON Schema 可压缩至 13k–17k Token，并将延迟加载阈值设为 0.15 × window）；切换 PTC 模式会开启一个新的压缩窗口（产生一次缓存未命中），但此后在 JS 内部批量并发读取并过滤输出即可避免数十次对缓存上下文的重复读取——例如收集 25 条产品记录仅需 3 次程序请求（全程共 14 次请求），而单步收集则需要 69 次请求（全程共 93 次请求）。评测结果与 GDPval 质量权衡。在开启最高推理强度的 M4 检查点上，针对 150 个任务的内部编码基准与 63 个 GDPval 任务 (Patwardhan et al., 2026)（每任务运行 3 次；表 4、图 11），PTC 将单次运行 Token 消耗分别降低了 23% 与 44%（0.77× 与 0.56×），将模型请求次数分别减少了 28% 与 36%（0.72× 与 0.64×），主要收益来自消除对缓存上下文的重复读取。内部编码基准得分提升了 +2.0 pt（49.1 → 51.1，95% CI [−0.2, +4.7]，未预先注册非劣效裕度）。在 GDPval 上，平均得分变化为 −1.7 pt（81.9 → 80.2，95% CI [−4.6, +0.7]）。超时及提前终止导致的零分运行（4 次对比 2 次）构成了这一分差的主要来源（若剔除受影响配对，在其余 184 组匹配运行上分差仅为 −0.7 pt）；但事后剔除违反了第 2.4 节的评测准则，且实验前未预先固定非劣效裕度：因此依据表 2 的质量门禁判定规则，不能宣称 PTC 在 GDPval 上构成有效优化，本文将其单独作为节省成本的质量权衡予以报告。此前在同一批套件、相同构建版本下基于 M3.1-Flash 开展的一轮评测中，PTC 同样在不引起显著得分变化的前提下，将 Token 消耗分别降低了 13% 与 35%，将请求次数分别减少了 11% 与 31%（附录 B.5，表 18）。

```
    评测基准                 得分（0–100） 单次运行 Token（M）              单次运行请求数
    内部编码基准（150 个任务） 49.1 → 51.1         8.08 → 6.24 (−23%)    73.4 → 52.8 (−28%)
    GDPval（63 个任务）  81.9 → 80.2         14.92 → 8.36 (−44%)   93.9 → 59.7 (−36%)
```

![表 4，第 14 页](images/zh-p14.png)

表 4 | M4 检查点（最高推理强度）上 PTC 关闭 → 开启的对比结果（每任务运行 3 次；得分覆盖全部计划运行，失败运行记 0 分；Token 数含缓存读取，与请求数均在已完成运行上统计，分别为 450/450 与 189/188；不含裁判模型开销；详见附录 B.5）。

### 3.4. 前缀缓存友好的设计

推理服务的前缀缓存 (Gim et al., 2024) 仅能匹配至首个差异字节处；此后每一个 Token 在式 (3) 中都需额外支付 ( 𝛼u − 𝛼c ) 的权重差价。MiniMax Code 强制执行一项请求布局不变量：会话期内可变字段绝不置于不可变前缀块之前；而对于必须前置的目录索引——包括 MCP 工具列表（第 3.2 节）与系统提示词中的 <available_skills> 技能目录——均按压缩窗口予以冻结，窗口中途发生的变更一律作为尾部用户消息通知追加（附录 D.1） 。基于 61 个已安装技能（17 个内置技能、44 个用户技能；512k 窗口，桩服务商；附录 B.4）的请求组装回放表明：若不启用窗口冻结，修改技能会从第 863–4,531 个 Token 处起改变长达 6.8k 的系统提示词，并导致整段对话历史的缓存全部失效——在 150k 历史上下文、𝛼c = 0.2 条件下单轮即额外增加 ∼ 120k 加权 Token；而启用窗口冻结后，所有变更场景下系统提示词均保持字节级完全一致，仅需在单轮追加一条 140–296 Token 的变更通知（表 5） 。为在用户安装数百个技能（Skills）

Each square is one model request, in call order; color = main action of the request.

```
  Read / search                       Edit / write                    Run command
  Other                               Final reply                     Program combining ≥2 tool calls
```

(a) Coding: add “Delete topic” to the topic action sheet (zulip-mobile; hidden tests)

PTC off 134 req.

PTC on 64 req. 34 of 63 programs combine ≥2 tool calls Median of 3 runs per mode: 134 → 64 requests, 11.34M → 7.18M tokens, 17.6 → 19.5 min of agent time; hidden tests passed in all 6 runs. Requests per run: off 141/134/109; on 64/94/64. Rows show the run with the median request count in each mode.

(b) Office document: write a change-control SOP (GDPval; DOCX, rubric-scored)

PTC off 96 req.

PTC on 44 req. 25 of 42 programs combine ≥2 tool calls Median of 3 runs per mode: 96 → 44 requests, 10.75M → 4.93M tokens, 21.0 → 13.9 min of agent time; scores 0.92/0.84/0.87 → 0.82/0.85/0.87. Requests per run: off 115/84/96; on 51/43/44. Rows show the run with the median request count in each mode.

![图 11，第 15 页](images/zh-p15.png)

图 11 | M4 检查点上两个代表性编码任务与 GDPval 任务在中位请求运行上的请求时间线示意：在 Zulip Mobile 编码任务上，中位请求次数从 134 次降至 64 次（6/6 全部通过）；在某 GDPval 流程任务上，中位请求次数从 96 次降至 44 次（三次运行平均得分 0.875 → 0.845；图中所绘中位请求运行得分 0.87 → 0.87）。

图中文字：每个方块是一次模型请求。颜色表示主动作：读或搜索、编辑或写入、跑命令、其他、最终回复，以及把至少两次工具调用合进一段程序。编码例子是给主题操作单加“删除主题”，PTC 关闭时 134 次请求，打开后 64 次；三次运行的中位数从 134 降到 64，Token 从 11.34M 降到 7.18M，隐藏测试 6 次都通过。文档例子是写变更控制规程，请求从 96 降到 44，Token 从 10.75M 降到 4.93M，三次分数 0.92/0.84/0.87 对 0.82/0.85/0.87。

时依然约束目录体积，所有已启用技能均按名称列出，而完整描述则按 30 天时间衰减的使用频率排序，填入上限为 min(2% of window, 5,000) Token 的预算内：当技能数量从 25 个扩展至 2,000 个时，技能目录在 128k 窗口下仅从 3.1k 增长至 9.6k Token（在 1M 窗口下从 3.3k 增长至 12.6k），从而将单个技能的边际持有成本严格限制为其名称本身（第 5 节）。

```
                                                      关闭窗口冻结                                     开启窗口冻结
 相邻两轮间的变更                     前缀一致          首个差异 Token 位置             其后系统提示词长度              前缀一致       通知长度
 新增 1 个技能                         否                  1,068                    5,737              是       142
 移除 1 个技能                         否                  4,352                    2,404              是       140
 编辑 1 条技能描述                       否                  4,531                    2,257              是       296
 安装含 5 个技能的插件                     否                   863                     5,934              是       245
 无变更                              是                    —                        0                是        0
```

![表 5，第 15 页](images/zh-p15.png)

表 5 | 技能变更后的请求组装回放结果（61 个技能，512k 窗口，单位为估算 Token）。窗口冻结使系统提示词保持字节级完全一致，仅在缓存前缀之后追加一条变更通知。

### 3.5. 上下文压缩与记忆

针对长程会话，MiniMax Code 在多 Agent 委派 (Wu et al., 2023) 与分页上下文记忆 (Packer et al., 2023) 的基础上，从两个层级约束历史项 𝐻 𝑗 ：其一是将具体执行拆分为相互隔离的任务会话，使常驻协调器（Bunny，第 4.1 节）无需摄入原始工具输出；其二是对协调器进行异步上下文压缩（Compaction），并配合按需历史记录检索（图 12） 。协调器—工作节点交接与双模型路由。协调器负责解析请求、派发项目作用域的任务会话（运行时限制委派深度为 1） ，并审阅结构化完成报告（含目标、验收标准、状态及首尾摘要片段） ；向下派发时，协调器会将用户的原话以及 ≤ 500 Token 的活跃台账约束作为非持久化提醒一并下发，而共享的工作区规范则存放在 AGENTS.md 中。由于协调器与工作节点（Worker）的上下文彼此隔离，二者可独立绑定模型：由 M4 承担协调工作（占总 Token 的 ∼10%），同时将边界明确的工作节点执行任务（占总 Token 的 ∼90%）路由至 M3.1-Flash 或 DeepSeek-V4.1-Flash-1017，即可将优化目标从单模型加权 Token 𝜏 转向多模型实际价格成本 𝐶cost（式 (4)，评测见第 4.4 节） ，以每个工作节点的静态前缀冷启动开销换取协调器历史长度的严格受控（第 8.1 节）。异步上下文压缩、按需检索与长期记忆。当协调器输入超过软阈值 𝐿soft = 0.6 𝐿max 时，运行时会在后台对已覆盖轮次生成摘要（控制在 ≤ min(0.2 𝐿soft , 25k) Token），并在下一轮开始前替换历史头部而无需重写约束台账；与此同时，更早的历史细节仍支持按需检索，跨会话的长期记忆笔记则在空闲或归档窗口期内自动提取。在经人工核验的 BEAM 1M 级别子集（含 8 段对话、144 个问题 (Tavakoli et al., 2025)）上使用 M3.1-Flash 进行评测（附录 B.4；表 6、图 13）表明：在开启按需检索的情况下，将压缩触发线从 0.95 𝐿max 下调至 0.6 𝐿max 可在得分保持不变（+0.033，95% CI [−0.03, +0.09]）的前提下，将主请求成本降低 28%（1.03× → 0.74×，较默认压缩降低 −26%）；而一旦关闭按需检索，得分便从 0.65 跌回 0.47。主请求成本不含后台压缩调用：尽管将触发线从 0.95 𝐿max 下调至 0.6 𝐿max 会使每段对话的平均压缩次数从 4.25 次（默认压缩）增至 7.9 次，但每次调用所需摘要的片段也相应更短（累计压缩器输入 Token 为 1.55M–1.62M，对比默认压缩的 1.40M），使得按未缓存计价的压缩器开销上限在四个阈值下基本持平（每段对话 $0.23–$0.27，在 0.6 𝐿max 下占主请求成本的 11%–12%） ，合并回放与后台压缩后的总成本为 0.77×（较默认压缩降低 −23%）。

```
        配置      压缩触发线         按需检索       主请求成本        单轮上下文        平均得分（95% CI）
        默认压缩    0.95 𝐿max     无          1.00×        185k         0.47 (0.41–0.52)
        协调器     0.95 𝐿max     开启         1.03×        181k         0.62 (0.53–0.69)
        协调器     0.8 𝐿max      开启         0.92×        164k         0.66 (0.59–0.71)
        协调器     0.7 𝐿max      开启         0.83×        148k         0.65 (0.58–0.72)
        协调器     0.6 𝐿max      开启         0.74×        130k         0.65 (0.59–0.71)
        协调器     0.6 𝐿max      关闭         0.74×†       130k†        0.47 (0.43–0.52)
```

![表 6，第 16 页](images/zh-p16.png)

表 6 | 不可与公开 BEAM 榜单直接横向对比。适配版 BEAM 上的压缩触发线扫描结果（M3.1-Flash；得分与单轮上下文在 8 段对话上统计，影子计费的主请求成本在 3 段对话上统计，不含后台压缩与空闲记忆提取开销；详见附录 B.4）。† 与“按需检索：开启”共享同一条 0.6 𝐿max 回放轨迹，仅在回放结束后的提问探测阶段切换检索开关。

### 3.6. 面向桌面操作与浏览器操作的高效感知

浏览器操作（Browser Use）与桌面操作（Computer Use）Agent 将第 3.1 节所述的上下文税暴露得最为突出。若 Agent 几乎在每次点击后都要通过 DOM、无障碍树（Accessibility Tree）或屏幕截图来检视页面或窗口，就会同时推高式 (5) 中的两项开销：其一是请求次数 𝑁 ，因为每次观察与动作都要消耗一次往返请求；其二是单步历史增长率 𝑔，因为原始状态转储会滞留在历史记录 𝐻 𝑗 中，在此后的每次请求里被反复重读。在 MiniMax Code 的三种产品形态——桌面端应用内置浏览器、 TUI 无头 Chrome 以及用户侧 Chrome 浏览器扩展——中，所有浏览器任务均共享统一的 Browser

(a) Message flow

```
                                 Coordinator                  assignment_create: goal,                    Task session
                                                               done_when, user_words                 (one per assignment)
```

understands the user,

```
      User                                                     (verbatim user request)
                             dispatches, reviews,                                                   ordinary agent sessions
 one long-lived              reports; no browser,                                                     in a project or space;
  conversation                computer or phone             <task-report>: status, goal,           load project rules; routed
                            tools; frontier model             final reply (≤ 4k tokens,                worker model (e.g.,
                            (M4 High / Medium)                else head + tail preview)            Flash High); depth-1 cap
```

```
      full snapshot at segment start,                                                       execution reminder
                    deltas every turn                                                             every request
```

State held outside any context window

```
         Task graph                Working-state ledger                Space context                  Conversation log
      who dispatched,             corrections, constraints,         goal and conventions               full transcript,
    goal, rounds, closure             open questions                   of a workspace                    searchable
```

(b) Coordinator context (one segment)

```
                                                           soft line 𝐿soft = 0.6 𝐿max            hard line ≈ 0.95 𝐿max
```

```
   system prompt       memory          hand-off         segment: deltas + turns
```

growth room

```
       + tools                          header         (append-only, cache hits)
```

```
𝐿max = window − min(max output, window/4).            past 𝐿soft : rebuild in background,         Background compactor
Header budget: min(0.2 𝐿soft , 25k) tokens.                   prefix-replace at next turn         summary + ledger delta
```

Older detail is retrieved from the log on demand.

(c) Properties

```
             Isolation                                    Hand-off up                                Long horizon
   A task sees its brief, the user’s              Only the final reply returns;              Constraints live in the ledger,
      words and shared state,                      the full transcript stays in             not in summaries, so rebuilding
    not the coordinator’s turns.                  the task session for review.              a segment does not drop them.
```

![图 12，第 17 页](images/zh-p17.png)

图 12 | MiniMax Code 中的协调器与任务会话架构。任务会话从不继承协调器的对话历史；协调器仅接收结构化完成报告，而不摄入中间工具调用轨迹。

Core，而桌面操作任务则运行在我们的无障碍树与截图驱动层之上。在这两类底层底座上，我们均通过多步执行来削减 𝑁 ，并通过面向决策裁剪的观测来压缩 𝑔。图 14 在两个代表性任务上展示了由此带来的转变：原本由单步动作与全量状态读取交替组成的冗长调用链，被折叠为简短的页面程序或动作批处理序列。下文将详细阐述支撑这一转变的三项机制：面向浏览器操作的浏览器程序与紧凑页面观测，以及面向桌面操作的动作批处理与语义变更反馈。浏览器程序。仅将单步浏览器工具调用包裹在外层 run_code 程序（第 3.3 节）中并未能削减 𝑁 ：一旦点击触发页面跳转或重新渲染，快照中的元素引用便会失效，且自然语言形式的执行回执无法在循环中直接遍历，导致大多数程序最终仍只发起单次浏览器调用。启用 PTC 后，浏览器工具的 run_script 转而在隔离工作线程中针对一套 Playwright 风格的 API 执行 JavaScript；该 API 基于角色（role） 、标签（label）与文本的定位器会在每一步针对实时页面动态解析，并内置自动等待机制。由于模型本身熟稔 Playwright 编程惯例，它无需预先检视页面即可按子目标编写一段完整程序

0.75

0.70 0.8Lmax

```
                                              0.6Lmax               0.7Lmax
```

0.65

Mean score (95% CI) Hard line (0.95Lmax ) 0.60

0.55

0.50 Default compaction (0.95L max ) 0.45 Asynchronous compaction with on-demand retrieval

```
                      0.40           Default single-session compaction
```

```
                              0.70         0.75         0.80         0.85       0.90         0.95         1.00       1.05      1.10
```

Main-request cost per conversation, relative to default compaction

![图 13，第 18 页](images/zh-p18.png)

图 13 | 适配版 BEAM 上不同压缩触发线下的主请求成本与平均得分关系（M3.1-Flash；表 6）。

(a) Browser use: fork every repository of a GitLab user

```
                      Single steps, PTC off    132 requests, 15.9M tokens
```

Browser programs, PTC on 26 requests, 1.43M tokens

one program forks four repositories (Figure 15)

(b) Computer use: pick the best run in a tracking dashboard and complete a paper on Overleaf Original interfaces 439 requests, 129.7M tokens

Optimized interfaces 79 requests, 16.9M tokens

one batch: nine clicks, each followed by a wait

```
                        Observation: page query or inspect, window state, screenshot            Program or batch
                        Single action: navigate, click, type, key, scroll                       program with a loop
```

Other tool or final answer

图 14 | 感知优化前后的请求轨迹对比。(a) 浏览器操作（派生 GitLab 仓库）：单步调用对比浏览器程序（M3.1-Flash，两者均通过）。(b) 桌面操作（看板筛选与 Overleaf 编辑）：原始桌面操作接口对比优化后桌面操作接口（M4 检查点，两者均获满分）。

——依次完成定位、交互与结果回读。中间读取的数据全部留在工作线程内部，仅有最终返回值或失败断点信息会进入 𝐻 𝑗 （图 15）。

```javascript
   const page = await browser.page();
   const results = [];
   for (const p of ["nvidia-patch", "SimCache", "viewgrades-scraper", "dots"]) {
     await page.goto("/aklsh/" + p + "/-/forks/new");
     await page.getByRole("button", { name: "Select a namespace" }).click();
     await page.getByRole("menuitem", { name: "byteblaze", exact: true }).click();
     const slug = await page.getByRole("textbox", { name: "Project slug" })
```

.inputValue();

```javascript
     await page.getByRole("button", { name: "Fork project", exact: true }).click();
     await page.waitFor({ url: /byteblaze/ });
     results.push({ project: p, slug, url: await page.url() });
   }
   return results; // four summaries enter history; form pages stay in worker
```

![图 15，第 19 页](images/zh-p19.png)

图 15 | 图 14(a) 所示 GitLab 任务中连续派生四个仓库步骤的 M4 浏览器程序节选，在单个模型轮次内即完成全部四个仓库的派生。

图中文字：这是一段删节后的浏览器程序，用角色、标签和文本定位去点命名空间、读项目 slug、点 Fork，再等 URL 出现。四个仓库的摘要回到历史，表单页留在 worker 里。

紧凑观测。当页面观测确需写入 𝐻 𝑗 时，全量浏览器转储会输出每个可交互元素的全部属性、几何坐标及子节点结构。我们的紧凑格式则为每个可操作元素仅输出单行记录——包含引用标识、角色、名称、仅与决策相关的状态（禁用、选中、展开、当前值）以及链接目标 (Yang et al., 2025) ——在 WA60 上将单次 inspect 输出压缩至 0.10×（从 40.5k → 4.2k 字符；图 16a 所示单行元素从 7,035 → 925 字符），并将累计 inspect 字符数压缩至 0.18×（配合简短指令时为 0.10×，因为更轻量的读取会被更频繁地调用） 。将链接目标（href）内联保留使模型能够一步直接跳转至目标 URL，而无需退化为截屏加坐标点击；同时，被截断的页面会报告剩余元素数量，并在 Browser Core 中保留完整元素记录以供后续定向查询。 (a) Browser use: one table row returned by inspect

```
 Full output   7,035 characters                                Compact output     925 characters
  { "role": "combobox", "name": "Status user37",                e1 checkbox Select user37 [checked]
    "state": { "focusable": true, "expanded": false },          e2 link user37 [href=/users/37]
    "ref": "browser-element:2-837d…",                           e3 combobox Status user37 [expanded=false]
    "frame": "browser-frame:e81c…", "actionable": true,         e4 button Delete user37
    "rect": { "x": 89, "y": 15, "width": 86, "height": 19 },    e5 button Export [disabled] [not-actionable]
    "children": [ { "role": "option", "name": "Active", …},
      { "role": "option", "name": "Suspended", …} ] },
```

References are shortened to e1–e5 here. The

```javascript
  { "role": "button", "name": "Delete user37",
    "state": { "invalid": "false", "focusable": true }, …},    selected option of the status box is not in the
```

… compact line; reading it takes one more query.

(b) Computer use: the result of one click carries what changed Clicked at (1070.4, 30.2) × 1 (delivery_mode=foreground, …) Window screenshot: 1433x802 pixels. … Changes in this window since the previous read: ~ e1: label "LoanHub - Application Dashboard - Google Chrome" -> "ADP Workforce Now - Login - Google Chrome" ~ e39: selected true -> false + e93 document web "ADP Workforce Now - Login" [actions=[doDefault,showContextMenu]] + e98 entry "User ID" [actions=[activate,showContextMenu]] + e99 password text "Password" [actions=[activate,showContextMenu]] …

![图 16，第 19 页](images/zh-p19.png)

图 16 | 写入 𝐻 𝑗 的紧凑感知载荷：(a) 浏览器操作单行元素的全量转储与紧凑观测对比；(b) 桌面操作点击后的语义差分，使模型无需额外读取窗口即可立即填写表单。

桌面操作：动作批处理与变更反馈。桌面操作（Computer Use）Agent 面向无障碍树与像素而非 DOM 进行操作。computer_batch 可在单次请求中执行一连串 GUI 动作与等待步骤，遇到首个失败动作时立即停止并记录已完成进度。对于此前已读取过的窗口，任何动作执行后不再仅返回迫使

模型额外发起窗口读取的未验证回执，而是自动重读窗口并返回变更反馈（语义差分）——即基于动作前后无障碍树快照（而非底层驱动事件或像素 (Wang et al., 2026)）计算出的新增、移除与变更元素，并以 e12 等短引用标识作为索引（图 16b）。为在包含数千个节点的复杂窗口（如电子表格或 IDE）上约束 𝑔，默认窗口读取会对节点数封顶并附带明确的截断提示；当控件缺少无障碍标签或位于密集布局中时，computer_zoom 仅裁剪并放大目标局部区域，同时将坐标映射回原窗口，从而避免重复全屏截图与误点重试。

资源消耗单次成功

```
         评测套件                配置                  得分 Token (M)       请求数 Token (M)
         WebArena Verified   关闭浏览器程序             81.0      1.974      31.8     2.44
         困难子集，210 × 1        开启浏览器程序             82.9      1.192      17.5     1.44
                             变化                  +1.9      −40%      −45%     −41%
         OSWorld 2.1         原始桌面操作接口            62.8      64.56     299.1   201.75
         108 个任务 × 2         优化后桌面操作接口           69.2      31.45     165.0   101.92
                             变化                  +6.4      −51%      −45%     −49%
```

![表 7，第 20 页](images/zh-p20.png)

表 7 | M4 检查点上浏览器操作与桌面操作感知优化的端到端评测结果。“得分”覆盖全部计划运行（210 个 WebArena 任务，通过数 170 → 174；216 次 OSWorld 2.1 运行，失败执行记 0 分） ，而“资源消耗”各列覆盖两组均有完整用量记录的运行（全部 210 个 WebArena 任务；OSWorld 2.1 涵盖 93 个任务的 175 组配对运行，其中按式 (18) 严格满分运行 𝑧 𝑖 = 1[𝑞𝑖 = 1] 的次数为 56 → 54，而部分得分的提升推高了整体平均得分；详见附录 B.5）。

评测结果。表 7 与图 17 报告了 M4 检查点上的端到端评测与固定构建消融实验结果（完整实验台账见附录 E）。在 210 任务的 WebArena Verified 困难子集 (El Hattami et al., 2025; Zhou et al., 2024) 上，浏览器程序将通过率从 81.0% 提升至 82.9%，同时将单次运行 Token 消耗降低 40%、请求次数减少 45%（单次通过 Token 降低 −41%）。在 OSWorld 2.1 (Xie et al., 2024; Yuan et al., 2026)（108 个任务 × 2）上，优化后的桌面操作接口将平均得分从 62.8 提升至 69.2，同时将单次运行 Token 消耗降低 51%、请求次数减少 45%（单次满分运行 Token 降低 −49%）。将上述端到端运行与 M4 上的两组固定构建消融实验——WA60 上的 2 × 2 双因素实验（观测格式与指令长度交叉，60 × 2 次运行）以及 24 任务桌面操作消融实验（24 × 2 次运行）——结合分析，可以分离出式 (5) 中两个正交的优化杠杆（图 17）：浏览器程序尽管使单次请求 Token 上升 9.6%，但大幅削减了请求次数；桌面操作动作批处理在单次请求体积几乎不变（相差 3% 以内）的情况下显著减少了请求次数；而紧凑观测则在请求次数不变（1.01×，两组均为 98/120 次通过）的前提下将总 Token 压缩至 0.73×。通过在 WA60 与 24 个诊断任务上进行轨迹检视 (Yang et al., 2024) 筛选出的接口改进，在完整基准套件与互不重叠的留出集 (Kapoor et al., 2025) 上依然保持了其 Token 节省效果——并在桌面操作上提升了任务得分——具体体现了第 6.1 节所述的双速迭代闭环（附录 C.1）。

Browser programs (0.60) 1.1

Tokens per request (log) reference 1.0 Action batches (0.65)

0.9 All computer-use changes (0.49)

← smaller requests 0.8

Compact observations (0.73)

```
                            0.7                                           −50%                                   tokens −25%
```

```
                                    0.5               0.6           0.7          0.8         0.9       1.0              1.2
```

```
                                            ← fewer requests     Requests per run, relative to reference (log scale)
```

```
                                  Browser use          Computer use       Total-token ratio in parentheses; dotted lines: equal total tokens
```

![图 17，第 21 页](images/zh-p21.png)

图 17 | M4 在 WebArena Verified（210 个任务）、WA60 双因素实验、24 任务桌面操作消融实验以及 OSWorld 2.1（175 组配对运行）上的请求次数比值与单次请求 Token 比值对比。虚线表示等总 Token 比值曲线。

## 4. 注意力效率

注意力效率关注的是人类稀缺的注意力资源，而非模型内部的注意力机制。第 2.2 节界定了效率公式的分母：在用户为达成某一目标所投入的 𝐴 分钟里， 𝐴read,𝑖 与 𝐴write,𝑖 分别用于任务 𝑖 的任务内阅读与任务内输入，而 𝐴recap 则消耗在跨任务复盘切换开销上——包括重新理清上下文、轮询进度、调度任务与跨会话传话——这部分开销可由更完善的 Harness 予以吸收，从而给出 𝐸 = 𝑊 / 𝐴 = 𝛾 𝑌 。传统的单会话编程 Agent 每次只能推进单一任务，将多任务切换的负担留给人类；围绕这一瓶颈，本章从四个方面展开阐述：协调器（Bunny）运行时如何作用于 𝐴 的各个分项（第 4.1 节） ，如何在参数化速率网格上将运行轨迹转化为折算注意力分钟数（第 4.2 节），在该评测协议下覆盖 𝐾 ∈ {3, 5} 的八组基准实验（共 384 次任务运行）呈现何种结果（第 4.3 节），以及如何通过 M4 协调器搭配 Flash 级工作节点（Worker）消除多会话协调带来的货币化 Token 成本溢价（第 4.4 节）。

### 4.1. 协调器架构与注意力机制

Bunny 位于单个用户与多个相互隔离的 Agent 会话之间。用户无需手动在 𝐾 个独立的聊天标签页之间来回切换，也无需记忆每个会话已知的上下文，只需与单一持久化的主会话交互；Bunny 则负责将需求拆解为边界清晰的子任务，将每个任务派发至隔离的项目级任务会话中，并跟踪执行进度、审查交付物、汇报汇总结果。以下四项运行时机制直接对应式 (6) 与式 (10) 中的各个分项。主控角色、派发权限与持久化约束台账。Bunny 的职责边界通过工具可见性与状态路由在系统层面强制执行，而非依赖提示词约定。仅 Bunny 持有任务生命周期工具——创建（create） 、发送（send） 、取消（cancel）、停止（stop）与汇总（summarize）——且仅 Bunny 有权完结任务，并仅向其自身派发的任务发送后续指令。在主会话中，用户仅能看到 Bunny 通过 send_to_user 发出的内容，该接口会对载荷进行严格校验，而非静默丢弃格式异常的字段；反之，浏览器、手机端及桌面操作（Computer-Use）工具均从协调器的工具面中移除，确保所有环境交互始终在宿主权限门控下的委派任务会话内执行。为承载原本需要用户凭记忆维持的工作状态，每个任务空间均维护一份共享上

下文文件（AGENTS.md），并配有一份跨上下文压缩持久保留的台账，用于记录用户纠偏、生效约束与待决问题——每条记录均附有失效条件、替代链路与关闭原因。台账中处于生效状态的全局约束（上限为 500 Token）会自动注入 Bunny 派发的每一个任务中。对应到式 (6)，每个空间仅需支付一次工作区与规则配置成本，即可缩短 𝐴write,𝑖 并提升任务内产出率 𝑌 ；而与单一协调器主线程对话替代同 𝐾 个独立会话交互，则消除了跨会话切换开销 𝐴recap 并提升了任务专注占比 𝛾 。这一间接层具有明确的下限成本：当仅有一个活跃任务（ 𝐾 = 1）时，协调器纯属额外的 Token 与轮次开销（表 9） 。选择性打断与高风险上报。协调器唯有避免将每一次后台事件都转化为新的打断，才能真正节省人类注意力。Bunny 仅在任务推进受阻于必须由用户本人做出的决策时才会打断用户；其余一切事项均留待下一个自然汇报节点统一呈现。在 Bunny 每一轮次开始时，有序状态块会将等待审批或答复、已失败、已停止或未通过审查的任务排在运行中任务之前优先展示，使子任务的提问随 Bunny 的下一次汇总报告一并送达用户，而非单独触发异步提醒。停滞状态——如重复出现相同错误、长期无进展或命令挂起——会标记在任务记录上，供下一轮状态块检视，而不会唤醒 Bunny 或打断用户；新到达的子任务报告绝不会抢占正在执行中的协调器轮次，并在 60 秒滑动窗口内受速率限制；派发子任务无需用户额外点击审批；用户在子会话内直接发起的交互轮次也不会重新进入队列等待 Bunny 审批。对于委派执行的浏览器与桌面操作任务，人工介入上报被严格限定在三类高风险边界：登录（由用户私密输入凭据，Agent 绝不索要密码或验证码）、支付与提交（任何不可逆或对外可见的提交动作，如发布、发送、购买或删除） ，而页面导航、内容读取与可逆的表单填写则在已授予的权限范围内自主推进。对应到式 (10)，每避免一次打断至少可省去一次输入耗时 𝑤 ¯ ，而将不可避免的提问并入用户本就在阅读的汇总报告中，则可省去一次上下文恢复延迟 𝑟¯。非阻塞执行、轮次边界批处理与崩溃恢复。在常规单会话 Agent 中，用户要么在阻塞式工具循环前被动等待，要么需要凭脑力记挂何时回头查看后台任务。非阻塞执行通过四项运行时保障消除了这两重负担：（1）准入控制与自动排队支持单用户跨空间最多并发运行 20 个任务，并在槽位释放时按先进先出（FIFO）顺序出队等待中的任务，同时等待人工输入的任务会主动释放其并发槽位，使新工作绝不会因待决提问而阻塞（代价是人工待决事项可能会累积）；（2）轮次边界报告合并会暂存轮次中途到达的子任务完成事件，待 Bunny 当前轮次结束后将同一时间窗口内的所有报告合并为单次交付；（3）持久化重启恢复在磁盘上记录交付水位线，确保重启前尚未汇报的完成结果在重启后精确投递一次，被中断的轮次作为失败精确汇报一次而不会静默重跑，且排队中的任务能够干净地恢复执行； （4）无重叠交接确保在替代任务启动前，先停止并关闭被取代的旧任务。在式 (10) 中，即便阅读比例 𝜙 趋近于零，上述机制仍能直接压缩 𝐴recap ，由此预测当并发度 𝐾 从 3 升至 5 时， Bunny 的折算注意力将保持近似平坦（第 4.3 节对此进行了实证检验）。交付前自检与完结权限。在交付物呈现给用户之前，每项任务完成事件均按固定结构送达 Bunny ——包含任务标识、发起方、状态、目标、逐项验收标准、最终回复及交付产物路径——超过 4,000 Token 的回复会被截断为首尾各 800 Token，并附带指向完整轨迹的指针，使 Bunny 可按需查阅细节而不会撑满其上下文窗口。当 Bunny 派发独立审查任务时，运行时直接从被检轮次的持久化状态中拷贝目标、验收标准、回复内容与产物引用，而非依赖协调器重新转述，从而确保审查方绝不会基于过时或走样的输出进行评判；当存在活跃的前台辅助检查时，任务关闭将等待检查完成后方可执行。任务完结权限完全归属于 Bunny：仅当接收到汇报的协调器轮次显式宣告完结时，任务才会正式关闭。约束面向用户的交付文本篇幅能够降低 𝐴read,𝑖 ，而在交付给用户前拦截缺失文件或未达标项则能减少纠偏干预次数 𝑛int ；表 9 始终将折算注意力与验证器质量成对报告，确保精炼的回复绝不会掩盖未完成的工作。

### 4.2. 人机边界文本向注意力分钟数的折算

本报告并未直接对真人受试者进行秒表计时，而是基于参数化的人因工程速率，将跨越人机边界的文本量及模拟用户的会话切换返回次数折算为注意力分钟数（图 18、表 8）： 𝜆 𝑂vis

```
                               𝑖                      𝜆 𝜇𝑖                       𝜆 𝑂rec
              𝐴read,𝑖 = 𝜙            ,   𝐴write,𝑖 =        ,        𝐴recap = 𝜙          + 𝑛sw 𝑟¯,
                             𝜈𝑟                       𝜈𝑤                           𝜈𝑟
                                                        Õ                                           (14)
                  𝑎𝑖 = 𝐴read,𝑖 + 𝐴write,𝑖 ,      𝐴=            𝑎𝑖 + 𝐴recap .
```

𝑖

所有文本计数均使用 tiktoken 0.12.0（o200k_base）从运行记录中分词统计。

```
        符号        含义
        𝑎𝑖            任务 𝑖 的任务内注意力， 𝐴read,𝑖 + 𝐴write,𝑖 ，以分钟计，见式 (14)
                      首次呈现给用户的任务                 𝑖 相关文本 Token 数（o200k_base）
```

，含每任务 4 𝑂vis

```
          𝑖           个文件的检视配额（跨提交按内容哈希去重）
        𝑂rec          同时覆盖多个任务的展示文本 Token 数（如状态汇总），计入 𝐴recap
        𝜇𝑖            在共享初始任务提示词之后，模拟用户发送的后续消息 Token 数
```

每 Token 折算词数（示例 A 采用 Token 速率单位，取 𝜆 = 1）与阅读比例 𝜆, 𝜙 （𝜙 ∈ [0, 1]；主分析取 𝜙 = 1）

```
                      阅读速率与输入速率（tok/min）              ，以及以分钟计的单次切换恢复时间（示
```

𝜈𝑟 , 𝜈𝑤 , 𝑟¯ 例 A：分别为 300 与 30 tok/min；¯𝑟 = 5 s = 1/12 min）总折算注意力（全部 24 个任务的累计分钟数）与小时吞吐率（小时注意

```
        𝐴, 𝐸hr        力效率） 𝐸hr = 60 𝐸 = 𝑊 /( 𝐴/60)（二元通过任务数/小时；由式 (6) 按 60
```

倍缩放换算）原始求解器 Token 总量（取单位权重的式 (3)），为未命中缓存输入、缓 𝜏raw 存写入、缓存读取与输出之和实验组相对于对照组的 𝐸（等价于 𝐸hr ）百分比变化，即 𝐺att − 1 ( 𝐸cand / 𝐸ctrl − 1) × 100%

![表 8，第 23 页](images/zh-p23.png)

表 8 | 注意力折算所使用的符号说明；𝐴read,𝑖 、𝐴write,𝑖 、𝐴recap 、𝛾 、𝑌 、𝐸、𝐺att 、𝐾 、𝑛sw 、𝑊 、𝑄 、𝑛int 、 ¯ 与 𝑟¯ 沿用第 2 节的定义。 𝑤

计数规则与 45 点敏感性网格。首次接触阅读量 𝑂vis 𝑖 汇总了面向用户的会话（Bunny 主线程、共享批处理会话或各独立任务会话）中展示的公开助手消息，外加每任务最多四个文件的交付产物检视配额（跨提交按内容哈希去重，使未变更文件绝不重复计费）。由于所有实验组的初始任务提示词完全一致，𝜇 𝑖 仅统计初始派发之后发送的后续用户消息。在 Bunny 组与批处理组中，主线程的所有消息均计入 𝑂vis （𝑂rec = 0），且在会话返回计数规则下，始终停留在单一面向用户的会话线程内使得 𝑛sw = 0（尽管产品界面允许按需打开侧边栏查看详情；见第 8.2 节）。由于 GDPval 任务在 [0, 1] 区间上连续计分、无二元通过阈值，而共享协调器线程与批处理线程贯穿整套评测集，因此有效交付工作量 𝑊 统计 16 个二元任务中的验收通过数，而 𝐴 与 𝜏raw 则在全部 24 个任务上累加（这使得小时吞吐率 𝐸hr 成为保守的全套任务二元吞吐率，而非仅针对 16 个任务的速率）；成对比值 𝐺att 在完全相同的 24 任务组合上对比各实验组，并在每一行中与 GDPval 平均得分 𝑄 并列解读。我们的主基准代理配置（示例 A）设定 𝜈𝑟 = 300 tokens/min、𝜈𝑤 = 30 tokens/min，以及每次会话返回的恢复时间 𝑟¯ = 5 s（合 1/12 min；取 𝜆 = 𝜙 = 1，文献参数范围见附录 F.1）。为确保结论不依赖于单一速率选择，每组配对比较均在 𝜈𝑟 ∈ {200, 300, 500} tokens/min × 𝜈𝑤 ∈ {20, 30, 60} tokens/min × 𝑟¯ ∈ {0, 5, 15, 30, 60} s（代入式 (14) 时折算为 0–1 min；见表 26）的全部 45 种参数组合下进行评估，且仅当全部 45 个网格点均满足 𝐴cand / 𝐴ctrl < 1 时，才称该注意力节省具有方向稳健性。

### 4.3. 八组基准对比评测

实验设计、模型配置与测量控制。我们在 MiniMax Code 0.8.0 中使用 M4 检查点（Medium 与 High 两档推理强度）及固定版本的 M3.1-Flash 端点（Medium 与 High 两档推理强度） ，在 𝐾 = 3 与 𝐾 = 5

```
               Task 1                                    Task 2                                              Task |X|
               𝐴read,1                                   𝐴read,2                                             𝐴read, | X |
         results, evidence,                     results, evidence,                                  results, evidence,
       questions of this task                 questions of this task                ···           questions of this task
              𝐴write,1                                   𝐴write,2                                            𝐴write, | X |
       instructions, answers,                 instructions, answers,                             instructions, answers,
       corrections, approvals                 corrections, approvals                             corrections, approvals
```

Relay between tasks: finding, reading and copying in source task 1 is 𝐴recap ; composing and sending the message in target task 2 is 𝐴write,2 . 𝐴recap : booked once for the run rebuilding context after switching back · polling who is done or stuck deciding which task to look at next · the source-task side of a relay

```
                                              Í                       
                                         𝐴=       𝑖   𝐴read,𝑖 + 𝐴write,𝑖 + 𝐴recap
                                                                           Í                            
             𝐸 = 𝑊/𝐴       𝛾 = 1 − 𝐴recap / 𝐴 (on-task share)       𝑌 =𝑊        𝑖   𝐴read,𝑖 + 𝐴write,𝑖            𝐸 = 𝛾𝑌
```

Illustrative diagram: box sizes are schematic, not durations. Waiting for the system and idle time are not part of 𝐴.

![图 18，第 24 页](images/zh-p24.png)

图 18 | 式 (6) 的分母构成。任务内阅读与任务内输入计入其所服务的具体任务；跨任务复盘切换不归属于任何单一任务，在整次运行中统一计入；一次跨任务传话则拆分为源任务侧的复盘切换与目标任务侧的输入（示意图；方框大小不代表实际时长）。

两种并发上限下开展了八组对比评测（共 16 个实验条件，分别独立报告而不做跨 𝐾 合并） 。每个实验条件均执行同一套 24 任务评测集——包含 16 个二元验收任务（选自 Terminal-Bench 2.1 (Merrill et al., 2026)、SWE-bench Verified (Chowdhury et al., 2024)、LiveSQLBench (BIRD Team, 2025) 以及 OfficeQA Pro 中的 OfficeQA (Opsahl-Ong et al., 2026)）与 8 个连续计分的 GDPval 任务 (Patwardhan et al., 2026)——共计 384 次原生任务评估（图 19）。单任务对照组为 G1（Flash Medium）、G2 （Flash High） 、G3（M4 Medium）与 G4（M4 High） ；Bunny 协调器实验组为 G5（Flash 协调器 + Flash 工作节点，配对比较 G2） 、G6（M4 协调器 + M4 工作节点，配对比较 G4）与 G7（Flash 协调器 + M4 High 工作节点，配对比较 G4 与 G6）；G8 则将 𝐾 个任务批处理合并至同一个共享上下文的 M4 会话中（配对比较 G3）。全部 16 个实验条件统一执行四项测量控制：将协调器预览路径还原至挂载隔离沙箱文件的 GDPval 产物解析机制、在全部 128 次 GDPval 运行中锁定静态评分量表分母并采用确定性 Python 脚本判分、每任务 4 个文件的观察者检视配额与内容哈希去重，以及针对瞬时基础设施故障的单任务重试机制（全部 16 个条件下求解器用量记录缺失调用数为 0；每个条件在固定模拟用户下执行单轮运行，未预设非劣效性界值）。实验结果（ 𝐾 = 3 与 𝐾 = 5 分别独立报告）。图 20 与表 9 报告了全部 16 个实验条件的结果（完整 45 点敏感性网格见附录 F.1 表 26） 。第一，Bunny 带来的注意力削减在全部 45 组敏感性参数设置下均成立，且零符号反转：在示例 A 参数与 𝐾 = 3 下，G5/G2 的折算注意力降至 0.352×（60.01 对比 170.71 min，𝐺att − 1 = +164.2%） ，G6/G4 降至 0.803×（152.75 对比 190.33 min，+15.7%） ，G7/G4 降至 0.600×（114.15 对比 190.33 min，+66.7%） ；在 𝐾 = 5 下，降幅进一步扩大，G5/G2 降至 0.316× （78.04 对比 246.68 min，+193.5%） ，G6/G4 降至 0.667×（136.34 对比 204.43 min，+29.9%） ，G7/G4 降至 0.509×（104.06 对比 204.43 min，+70.3%） ，同时 G7 的注意力消耗也低于全 M4 配置的 G6（在两档并发下分别为 0.747× 与 0.763×）。相比之下，共享会话批处理组 G8 受非结构化回复合并影响而剧烈波动——当逐任务输出冗长拼接时，其注意力膨胀至 G3 的 2.055×（ 𝐾 = 3 下首次阅读 Token 数为 78,781 对比 35,927）；而当五个任务被压缩进同一份共享摘要时，又骤降至 0.364×（ 𝐾 = 5 下为 33,413 Token）。第二，Bunny 下的跨 𝐾 扩展保持平坦：将并发度从 𝐾 = 3 提升至 𝐾 = 5 时，测得 𝐴 𝐾 =5 / 𝐴 𝐾 =3 分别为

(a) Single task arm: (b) Bunny arm: the coordinator the person is the scheduler takes over scheduling

```
                      Person                                                        Person
               same attention budget                                         same attention budget
```

```
                                                                        reply:                  read report:
                                                                    write𝑖 or recap            read𝑖 or recap
```

```
                           read / write                                       Bunny coordinator
```

dispatch · follow up carry constraints · merge reports

```
   Session 1          Session 2            Session 3
                                                                 Task 1               Task 2              Task 3
     task 1             task 2               task 3
```

The person switches among 𝐾 sessions: rebuilding The coordinator carries polling and

```
   context after switching back, polling each one,                   switching; the person reads bounded
     relaying results from one session to another                  reports in one conversation and replies.
```

Converted attention uses simulated-user logs rather than direct human timing.

![图 19，第 25 页](images/zh-p25.png)

图 19 | 𝐾 个独立任务会话（左）与 Bunny 单一协调器主会话（右；示意图）下的注意力路由对比。

```
               Bunny coordinator (Example A and 45-setting range)            Shared-session batch (G8)
```

(a) 𝐾 = 3 (b) 𝐾 = 5

```
                                                 Ex. A                                                          Ex. A
 G2 → G5                                         0.352       G2 → G5                                            0.316
```

```
 G4 → G6                                         0.803       G4 → G6                                            0.667
```

```
 G4 → G7                                         0.600       G4 → G7                                            0.509
```

```
 G6 → G7                                         0.747       G6 → G7                                            0.763
```

```
 G3 → G8                                         2.055       G3 → G8                                            0.364
```

```
        0.0×   0.5×    1.0×    1.5×       2.0×                        0.0×    0.5×     1.0×    1.5×    2.0×
```

Converted attention ratio 𝐴cand / 𝐴ctrl (< 1.0× favors candidate)

![图 20，第 25 页](images/zh-p25.png)

图 20 | 24 任务评测集（MiniMax Code 0.8.0，M4 与 M3.1-Flash）在 𝐴cand / 𝐴ctrl（< 1 表示实验组更优）指标下 𝐾 = 3（左）与 𝐾 = 5（右）的预设成对注意力比值，图中展示了示例 A 点估计及 45 组参数敏感性区间。

1.300×（G5） 、0.893×（G6）与 0.912×（G7），而单任务对照组 G2 与 G3 则攀升至 1.445× 与 2.392×。第三，交付质量保持接近，而原始求解器 Token 消耗揭示了角色非对称性：二元任务总通过数为 217/256（84.8%） ，全部 128 次 GDPval 运行的平均得分为 0.8136（在 𝐾 = 3 下，G7 以 14/16 的二元通过数追平 G4，GDPval 为 0.8380 对比 0.8571；G6 在单轮 8 任务上的 GDPval 波动至 0.7804 反映了无配对区间下的小样本方差，并在 𝐾 = 5 时恢复至 0.8124，此时所有 Bunny 实验组均取得 13/16 的二元通过数与 0.8028–0.8138 的 GDPval 得分）。然而，纯 Flash 配置的 Bunny 组 G5 消耗了 G2 求解器 Token 的 2.00×–2.27×；而 G7（Flash 协调器 + M4 High 工作节点）虽缩短了面向用户的汇总文本，却将 ∼ 90% 的多会话 Token 留在了 M4 High 上，不仅未能降低货币化成本 𝐶cost ，还存在协调器对细微约束判断力下降的风险——这直接引出了第 4.4 节中角色对调的配对评估。

```
𝐾 实验组                            二元 𝑊   GDPval 𝑄 示例 𝐴 输入 + 切换    𝐸hr    首次阅读 原始 𝜏raw 𝜏raw /𝑊
    （架构 / 模型）                   （共 16 题） （8 题） (min)   (min)  (tasks/h) (tokens) (Mtok) (Mtok)
```

𝐾 = 3（最高 3 任务并发，每条件 24 个任务）

```
3   G1 (单会话, Flash Med)            12     0.7127   206.73   12.84      3.483   58,168   42.31    3.53
3   G2 (单会话, Flash High)           14     0.8409   170.71   15.08      4.921   46,688   46.55    3.33
3   G3 (单会话, M4 Med)               15     0.8200   127.79    8.03      7.043   35,927   33.61    2.24
3   G4 (单会话, M4 High)              14     0.8571   190.33   14.50      4.413   52,748   52.55    3.75
3   G5 (Bunny, Flash)              13     0.8280   60.01     0.00     12.998   18,003   93.23    7.17
3   G6 (Bunny, M4)                 13     0.7804   152.75    0.00      5.106   45,825   58.75    4.52
3   G7 (Bunny, Flash+M4 High)      14     0.8380   114.15    0.00      7.359   34,246   63.64    4.55
3   G8 (批处理, M4)                   15     0.7886   262.60    0.00      3.427   78,781   39.49    2.63
```

𝐾 = 5（最高 5 任务并发，每条件 24 个任务）

```
5   G1 (单会话, Flash Med)            11     0.8195   176.12   13.37     3.747    48,825   52.32    4.76
5   G2 (单会话, Flash High)           14     0.8408   246.68   16.83     3.405    68,954   67.58    4.83
5   G3 (单会话, M4 Med)               15     0.8191   305.67   11.70     2.944    88,191   33.26    2.22
5   G4 (单会话, M4 High)              15     0.8321   204.43    9.75     4.402    58,404   49.27    3.28
5   G5 (Bunny, Flash)              13     0.8138   78.04     3.60     9.995    22,333   153.12   11.78
5   G6 (Bunny, M4)                 13     0.8124   136.34    0.00     5.721    40,902   70.66    5.44
5   G7 (Bunny, Flash+M4 High)      13     0.8028   104.06    0.00     7.496    31,219   53.95    4.15
5   G8 (批处理, M4)                   13     0.8110   111.38    0.00     7.003    33,413   33.17    2.55
```

![表 9，第 26 页](images/zh-p26.png)

表 9 | 24 任务评测集（16 个二元任务 + 8 个 GDPval 任务；MiniMax Code 0.8.0，M4 检查点与固定 M3.1-Flash 端点；全部 16 个条件下缺失用量调用数为 0）在 𝐾 = 3 与 𝐾 = 5 下的八组基准结果。示例 𝐴 采用 300 tok/min 阅读速率、30 tok/min 输入速率与 5 s 切换返回耗时；“输入 + 切换”列为 𝐴 − 𝑂vis /300。

### 4.4. 高性价比模型配对与运行范式

在委派式工作流中，工作节点（Worker）在有界探索与执行上消耗了约 90% 的总 Token，而协调器仅消耗约 10% 的 Token，却主导着隐含约束识别、无歧义任务拆解、对照验收标准的交付物核验，以及将已验证结果与待决问题清晰区分的状态汇报。由于这些跨任务判断无法再向下委派，其质量直接取决于协调器模型自身的能力上限。协调器评估与选型。在包含 59 个任务的产品评测集与三维行为量表上对协调器选型进行的评估印证了这一敏感性（图 21） 。在相同运行时、模拟用户与裁判设置下，固定以 DeepSeek-V4.1-Flash-1017 High 作为工作节点完成 68 组配对评估时，M4 Medium 在总分（73.2 对比 69.6 与 65.1）及全部三个行为维度上均领先于 DeepSeek-V4.1-Flash-1017 High 与 M3.1-Flash High：需求理解（75.3 对比 71.7 与 67.9）、委派与核验（75.6 对比 70.8 与 64.3）以及状态汇报（68.4 对比 66.1 与 62.6）。改用自研 M3.1-Flash High 固定作为工作节点，在 69 组配对评估上复现该单因素对比，同样呈现出一致的非对称效应：M4 High（73.1）与 M4 Medium（72.9）在总分上领先 M3.1-Flash High（65.3）达 +7.6 至 +7.8 分，优势主要来自需求理解（78.7 与 76.5 对比 68.6）以及委派与核验（72.0 与 74.3 对，其中 M4 Medium 在所有维度上均紧随 M4 High（差比 61.1；状态汇报为 67.8 与 67.5 对比 65.8）距在 2.3 pt 以内），且成本更低。工作节点评估与成本—质量权衡对比。图 22 与表 10 在 MiniMax Code 0.8.0 中覆盖 111 个工程与知识工作任务（每任务预设四轮交互；评测协议见附录 F.2），对六组 Bunny“协调器—工作节点” 配对方案进行了对比。在保留 M4 担任协调器的同时，将约 90% 的委派 Token 迁移至 Flash 工作节点，按官方 API 刊例价及 DeepSeek 高峰时段费率计算，可将价格加权成本 𝐶cost （式 (4)）在搭配 DeepSeek-V4.1-Flash-1017 时降至 M4 High + M4 Medium 组合的 0.23×–0.28×，在搭配 M3.1-Flash 时降至 0.37×–0.45×（成本降低 55%–77%），同时在 69 组工作节点评估队列上保持了较高的协调器行为量表得分（四组 M4 + Flash 方案为 72.9–73.9，而 M4 High + M4 Medium 为 72.6）。采用 M4 High 担任协调器时，基准测试均分为 0.688–0.689（M4 Medium 协调器下为 0.676–0.681），对比 M4 High + M4 Medium 的 0.700；上述点估计并不构成统计等价性结论。DeepSeek + DeepSeek 数据点保留了其原始在线评测得分 0.658，未执行其他配对组所采用的 BrowseComp 交付提取重跑

Fixed worker: DeepSeek-V4.1-Flash-1017 High

```
 Coordinator:    M4 Medium          DeepSeek-V4.1-Flash-1017 High                                         M3.1-Flash High
```

Requirements interpretation 75.3 71.7 (𝑛 = 25) 67.9

Delegation and verification 75.6 70.8 (𝑛 = 21) 64.3

Status reporting 68.4 (𝑛 = 22) 66.1 62.6

73.2 Overall (68 evaluations) 69.6 65.1

```
                                                             0              20            40              60                 80            100
```

Behavioral rubric score (0–100)

![图 21，第 27 页](images/zh-p27.png)

图 21 | 固定 DeepSeek-V4.1-Flash-1017 High 为工作节点时，在 68 组配对评估（需求理解 25 组、委派与核验 21 组、状态汇报 22 组）上的单因素协调器行为量表对比（0–100 分制）。

（附录 F.2）。

```
                                Bunny: M4 + DeepSeek-V4.1-f-1017                    Bunny: M4 + M3.1-f
```

Pareto frontier

```
                                0.71                                        M4 High + DS-V4.1-f                   M4 High + M4 Medium
                                           M4 Medium + DS-V4.1-f            (0.28×, 0.688)
                                           (0.23×, 0.681)                                                                  (1.00×, 0.700)
```

𝑄 = 0.700

Benchmark mean 𝑄 (𝑛 = 111) 0.70

0.69 M4 High + M3.1-f (0.45×, 0.689) 0.68

```
                                0.67                         M4 Medium + M3.1-f
```

(0.37×, 0.676)

```
                                0.66                    DS-V4.1-f + DS-V4.1-f
```

(0.18×, 0.658) 0.65

```
                                       0              0.2×                0.4×               0.6×               0.8×                1.0×
```

Relative price-weighted cost 𝐶cost

![图 22，第 27 页](images/zh-p27.png)

图 22 | 六组 Bunny 配对方案的 API 价格加权成本与基准均分 𝑄 对比，成本以 M4 High + M4 Medium = 1.00× 归一化。标签按“协调器 + 工作节点”顺序排列；f 为 Flash 的缩写，DS 代表 DeepSeek-V4.1-Flash-1017，所有 Flash 模型均采用 High 推理强度。折线标示上凸包边界；其下方的 M4 High + M3.1-f 仍属非支配解。连线仅作视觉引导，不代表实测配置或统计占优声明。 DeepSeek + DeepSeek 保留原始在线得分，未执行其他配对组采用的 BrowseComp 交付提取重跑，因此其分数未完全对齐。

图中文字：纵轴是 111 项任务的基准平均分 Q，横轴是相对价格加权成本，M4 High + M4 Medium 记为 1.00 倍。标签顺序是协调器加工节点。f 是 Flash，DS 是 DeepSeek-V4.1-Flash-1017。图上的线是上凸包边界，不是实测配置，也不表示统计上的支配。DeepSeek 对 DeepSeek 保留的是原来的在线分数，没有做其他组那次 BrowseComp 交付提取重跑，口径没有完全对齐。

若将角色反置——即与 G7 方向类似，由 DeepSeek-V4.1-Flash-1017 High 担任协调器、M4 High 负责工作节点执行——会导致超过 94% 的 Token 落在 M4 High 上，不仅使总成本反超 M4 High + M4 Medium（达 1.08×）

```
                 ，还会同时拉低基准任务质量（0.654）与行为量表得分（68.0）      。在第 2.3 节
```

的效率传导链中，由 M4 镇守根级协调能够保障意图保真度与交付物核验质量（即任务内产出率

```
协调器                                  工作节点                              相对 𝐶cost   元 / 任务       𝑄
DeepSeek-V4.1-Flash-1017 High        DeepSeek-V4.1-Flash-1017 High        0.18×      2.28   0.658
M4 Medium                            DeepSeek-V4.1-Flash-1017 High        0.23×      2.97   0.681
M4 High                              DeepSeek-V4.1-Flash-1017 High        0.28×      3.63   0.688
M4 Medium                            M3.1-Flash High                      0.37×      4.73   0.676
M4 High                              M3.1-Flash High                      0.45×      5.73   0.689
M4 High                              M4 Medium                            1.00×     12.87   0.700
```

![表 10，第 28 页](images/zh-p28.png)

表 10 | 与图 22 相同 API 定价场景下的六组 Bunny 配对结果。成本按每百万 Token 的常规输入/缓存读取/输出人民币费率计算：M4 为 5/0.30/20 元，M3.1-Flash 为 1/0.10/4 元，DeepSeek 高峰费率为 2/0.04/8 元。相对成本以 M4 High + M4 Medium 为分母，未计入任何 MPlan 套餐折扣。

𝑌 ），而 Flash 级工作节点则消除了多会话 Token 膨胀带来的货币化成本溢价。结合单任务协调下限成本（第 4.1 节中 𝐾 = 1 时独立协调器仅带来纯轮次与前缀开销）以及 MiniMax Code 低单模型 Token 占用特性（第 6.5 节） ，上述结果支撑起两种互补的运行范式，而无需维护脆弱的任务专用模型矩阵：在多任务或可委派工作流中，M4 + Flash 配对模式以比全 M4 委派低 55%–77% 的 API 成本承担常规代码库探索与有界子任务执行（表 10）；而在无法从多会话扇出中获益的紧耦合、需求模糊或单线程长程任务上，M4 单机直连模式（M4 solo）可避免协调间接层开销，完整保留前沿模型的能力上限。

## 5. 杠杆效率

前两层效率所节省的机器 Token 与人类注意力分钟数仅作用于当前单次任务。而一项封装好的可复用能力——无论是编码了高效工作流的技能（Skill） 、插件（Plugin）还是轻应用（Mini App）—— 只需支付一次构建与维护成本（ 𝐵𝑐 + 𝑀𝑐 ），即可在其后续服务的每一个任务上持续产生净节省 Δ𝑐,𝑖 ，见式 (8)。在实践中，有两种结构性阻力会削弱这种复利效应：其一，用户或 Agent 无法发现的能力永远不会被复用（𝑛𝑐 ≈ 0）；其二，已安装的能力若在每次请求中都注入冗长的工具 Schema 或指令说明，便会对大量根本用不到该能力的轮次征收隐性税负。本章将依次剖析 MiniMax Code 中的能力封装载体（第 5.1–5.2 节），推导约束上下文持有成本如何将盈亏平衡复用阈值降低 23 倍并阐明反事实杠杆比 Λ𝑐 为何仍属开放测量问题（第 5.3 节），最后对照式 (8) 追踪两个已上线交付的团队与产品级工作流案例（第 5.4 节）。

### 5.1. 轻应用（Mini Apps）：面向人类与 Agent 的双界面封装

轻应用（Mini App）将行之有效的领域解决方案封装为 MiniMax Code 内部可安装的应用程序。每个轻应用本质上是一个带版本管理的插件，其清单文件声明了由宿主渲染的交互式 Web 视图以及在独立进程中托管的 Node 后端，并可在同一分发单元内打包技能（Skills）、子 Agent 定义与 MCP 服务端工具。用户可通过 /miniapp-creator 从一段任务描述或具体工作流出发，以对话方式创作轻应用：本地发布可立即安装软件包并启动运行时，而通过公共社区仓库与官方插件市场进行共享，则将本地原型验证与团队级或公开分发清晰解耦。安装完成后，宿主会将轻应用自带的技能注册至 <available_skills>，将其 MCP 工具注册至 Agent 的工具列表，同时将应用后端对宿主或 Agent 能力的反向调用置于用户可随时撤销的权限门控之下。由此，可复用产物不再是一次性的聊天记录或静态导出文件，而是一个已安装的双界面软件包：人类可在图形界面上直观操作，Agent 则可在后续会话中以编程方式调用。对应到式 (8)，开发创作、运行时维护与市场审核计入 𝐵𝑐 + 𝑀𝑐upkeep ，而已注册技能与 MCP 工具占用的提示词开销则计入下文所述的单次请求持有成本 ℎ𝑐 （有别于操作系统进程内存占用）。由于安装量与工具调用日志反映的是分发触达面与调用频次，而非反事实的单任务净节省 Δ𝑐,𝑖 ，因此我们从结构机制层面评估轻应用的杠杆效应，而不宣称未经实测的 Λ𝑐 比值。

### 5.2. 插件、插件市场与上下文持有成本

插件（Plugin）是 MiniMax Code 的原子分发单元：单个带版本管理的软件包即可整合技能（Skills） 、 MCP 服务、托管应用连接器、生命周期钩子（Hooks） 、子 Agent 以及轻应用（Mini App） ，并直接通过国内与海外官方目录仓库发布，无需等待客户端二进制版本更新。式 (8) 中的每一项均对应着具体的 Harness 机制。降低构建成本 𝐵𝑐 与分摊维护成本 𝑀𝑐upkeep 。开发者遵循统一的声明式软件包契约进行编写，提交审核前由确定性校验器完成检查；合入目录分支后，所有客户端在下一次同步时即可获取该软件包。外部社区贡献遵循同一契约流经准入流水线——包括确定性 Schema 与安全卫生检查、自动化预审及人工合并请求（MR）审核——而内置的创作类技能（Creator Skills）则允许 Agent 自行生成插件与轻应用脚手架，将部分构建成本 𝐵𝑐 从人类注意力转移至机器 Token。同样地，一次缺陷修复或工作流优化发布后会自动更新所有已安装用户：例如，当内部评审人员发现使用我们的数据分析插件生成的两份产品埋点分析报告难以快速提炼核心结论时，仅需将该插件的报告生成技能更新一次，把核心结论前置到附录查询语句与数据表之前，这一结构规范便自动同步至后续所有分析任务中，无需对用户逐一重新培训。约束上下文持有成本与提升能力发现率。在式 (8) 的 Token 账本上——我们将人类编写与修订所耗费的分钟数严格保留在独立的注意力层账本中，绝不混用量纲——每一项已安装能力除搭建或更新所消耗的机器 Token（ 𝐵𝑐 + 𝑀𝑐upkeep ）外，还附带一项隐性的上下文持有成本。若能力 𝑐 在其持有者发出的累计 𝑁𝑃 次请求（包括绝大多数根本未调用 𝑐 的交互轮次）中，每次向请求前缀增加 ℎ𝑐 个 Token，则 Token 层的累计维护成本为 upkeep

```
                              𝑀𝑐 = 𝑀𝑐          + 𝛼c ℎ𝑐 𝑁𝑃 ,                (15)
```

在前缀保持缓存命中的情况下，按式 (3) 中的缓存输入权重 𝛼c 计费。若缺乏 Harness 层面的约束，丰富的生态反而会自我反噬：一个 ℎ𝑐 较大的能力在大量请求前缀中空转所消耗的加权 Token，可能超过它在少数实际运行场合所节省的开销。MiniMax Code 通过第 3 节的 Token 层机制严格约束 ℎ𝑐 ：工具搜索（Tool Search）将 162 个工具评测集中的平均单 MCP 工具单次请求占用从 285 Token （全量内联共 46,168 Token）压缩至约 12 Token（总计 ∼ 2.0k Token，且与服务端数量无关） ；技能描述预算机制对技能描述总长度设限，使超出预算的新增技能仅消耗其名称长度；压缩窗口冻结机制则确保会话中途安装插件实现零前缀缓存未命中。在分子端（𝑛𝑐 ） ，能力发现同时覆盖插件市场界面与活跃会话内联场景：当任务需要某项尚未安装的集成能力时，Agent 会自动检索官方目录并弹出非阻塞式配置卡片。

### 5.3. 盈亏平衡复用与测量边界

在 Token 账本上结合式 (8) 与式 (15)（其中 𝐵𝑐 、 𝑀𝑐upkeep 与 Δ̄𝑐 均以加权 Token 𝜏 计量），一项能力实现净正 Token 杠杆（Λ𝑐 > 1）的条件为 upkeep

```
                           𝑛𝑐 Δ̄𝑐 > 𝐵𝑐 + 𝑀𝑐        + 𝛼c ℎ𝑐 𝑁𝑃 .            (16)
```

在持续的单次请求复用率 𝑟𝑐 = 𝑛𝑐 / 𝑁𝑃 下（此时 𝑁𝑃 = 𝑛𝑐 /𝑟𝑐 随 𝑛𝑐 线性增长），每次实际复用需分摊 𝛼c ℎ𝑐 /𝑟𝑐 的后台持有税负，从而将式 (8) 的摊销单任务成本渐近线从 𝑐0 − Δ̄𝑐 推高至 𝑐0 − ( Δ̄𝑐 − 𝛼c ℎ𝑐 /𝑟𝑐 )，并将有限盈亏平衡复用次数变为 𝑛∗𝑐 = ( 𝐵𝑐 + 𝑀𝑐upkeep )/( Δ̄𝑐 − 𝛼c ℎ𝑐 /𝑟𝑐 )。由于 𝐵𝑐 仅支付一次、 𝑀𝑐upkeep 每次版本修订支付一次，而 𝛼c ℎ𝑐 𝑁𝑃 随每次请求持续累加，因此要想实现盈亏平衡，复用率必须首先越过渐近盈亏平衡复用率阈值： 𝛼c ℎ𝑐

```
                                  𝑟𝑐 > 𝑟𝑐∗ =           .                   (17)
```

Δ̄𝑐 由于 𝑟𝑐∗ 与 ℎ𝑐 呈线性正比关系，将 ℎ𝑐 压缩 𝑘 倍（在 Δ̄𝑐 不变的前提下）即可将该能力收回自身持有成本所需的复用频率降低 𝑘 倍。对于 MCP 工具而言，将 Schema 延迟加载从而把占用从 ∼ 285 Token

降至 ∼ 12 Token，可将 𝑟𝑐∗ 降低约 23 倍：在 𝛼c = 0.2 下，假设某工具每次使用可节省 1,000 加权 Token，内联声明时需在约 1 / 18 的请求中被调用方能回本，而延迟加载后仅需在约 1 / 400 的请求中被调用（扣除 Δ̄𝑐 中一次工具搜索往返开销，见第 3.2 节）。表 11 总结了 Harness 对各分项的作用机制以及尚待测量的开放指标。

```
  分项            Harness 改进机制               本报告实证依据                    开放测量项
```

声明式契约、校验器、与客户国内与海外官方目录无需等待

```
  𝐵𝑐            端解耦的目录发布、准入流水                                         单项能力的开发耗时
```

客户端发版即可持续扩充线、创作类技能

```
       upkeep   单次目录合入即可在下次同步  多版本插件更新在全量安装实
```

𝑀𝑐 单次修订的维护投入

```
                时更新全部持有者       例间自动共享
```

单 MCP 工具 ∼ 285 → 12 tok

```
                工具搜索延迟加载；技能描述 （23× 幅度降低 𝑟𝑐∗ ）；边际技能                    单项能力的活跃请求
```

𝛼c ℎ𝑐 𝑁 𝑃

```
                预算；压缩窗口冻结      仅占名称长度；安装零缓存未                          量 𝑁𝑃
```

命中

```
                插件市场检索与会话内联配置                                         已完成的任务级复用
```

𝑛𝑐 安装覆盖度记录

```
                卡片                                                    次数
```

成对反事实 Token 与

```
  Δ̄𝑐           —                          —
```

注意力净节省

![表 11，第 30 页](images/zh-p30.png)

表 11 | MiniMax Code 对式 (8) 各分项的作用机制。持有成本基于请求组装过程离线测算；本报告不对任何具体能力宣称实测 Λ𝑐 值。

出于三项方法学原因，我们不报告经验实测的 Λ𝑐 数值。第一，Δ̄𝑐 本质上是反事实量：对安装插件的用户做简单的安装前后对比，会将能力本身的价值与任务选择偏差、用户熟练度以及同期的模型或 Harness 更新混杂在一起，因此有效估计必须在固定质量或成本边界下进行有无能力 𝑐 的成对评估（第 2.4 节与第 4.2 节） 。第二，线上遥测记录的是安装量（覆盖度）与原始工具调用次数，而非已完成的独立任务级复用次数 𝑛𝑐 。第三，人类开发创作所耗费的分钟数（注意力账本上的 𝐵𝑐 ）并未按软件包粒度采集埋点。

### 5.4. 团队与产品案例研究

以下两个已上线交付的产物展示了能力封装如何在工程研发习惯与多模态编辑场景中作用于式 (8) （此处不宣称实测 Λ𝑐 值）。 MiniMax Code Stack：将工程研发习惯沉淀为可移植技能。MiniMax Code Stack2 将我们团队构建 MiniMax Code 所使用的日常工作流——何时委派给子 Agent、后台命令等待多长时间、何时压缩上下文以及如何审查 Agent 编写的代码变更（diff）——封装为面向贡献者的技能栈（Stacks），内含 SKILL.md 技能文件、纯文本检查清单与日常 WORKFLOW.md 指南。该仓库随附四套技能栈：包含 19 项技能的日常工程研发栈、基于证据的合并请求（MR）代码审查栈（其通过/未通过判定由每周根据团队 MR 调优的确定性脚本强制执行；在一次合并请求中，该脚本成功捕获了一条截断工具输入预览的批量更新路径，并促成补充了回归测试）、需求管理栈，以及架构走查幻灯片生成技能；其中多项技能直接将第 3 节的机制（上下文账单审计、前缀缓存检视与压缩策略选择）落地为可执行流程，并配有工程实践笔记文章。标准化模板与官方插件校验器的 CI 流水线约束了构建成本 𝐵𝑐 ；受版本门控的插件市场更新机制在分摊 𝑀𝑐 的同时，使每项技能在按需加载前仅占用一行目录索引；而严禁包含内部主机名、项目代号、业务指标或密钥的安全卫生检查，则使复用次数 𝑛𝑐 得以从单一作者扩展至整个团队、外部开发者以及其他兼容 SKILL.md 规范的 Agent。 MiniMax Video：在持久化项目界面上协同编辑。MiniMax Video3 展示了轻应用（Mini App）如何通过跨轮次保留可编辑的多轨时间线，重塑人与 Agent 之间的返工协作模式（图 23）。与文字已被 2 https://github.com/MiniMax-AI/mcode-stack，基于 MIT 许可证开源发布。 3 MiniMax Video 1.1.6，位于国内官方插件市场目录 plugins/minimax-video。

```
         Human                                                                                           Agent
```

```
              edit                                                                                      call
```

```
   Graphical interface                          Persistent project state                           Tools and scripts
                               direct edits                                   same project
   inspect, select, edit,                         saved timeline and                             batch edits, code, and
   undo, and continue                               editable objects                               project operations
```

```
                     targeted check                 Visual preview                         re-inspect
```

inspect the current edit

Exported video

![图 23，第 31 页](images/zh-p31.png)

图 23 | MiniMax Video 中的共享工作界面：图形化编辑器与 Agent 工具在同一个持久化时间线上协同操作，且双方均可在导出前检视预览画面。

烘焙进像素的导出 MP4 文件不同，动态图形标题卡将文案措辞、字体排印与配色保留为对象级属性：用户可在播放过程中直接微调（支持撤销），而 Agent 则可读取这些属性、通过 edit_item 批量更新，并在用户批准方案前逐帧预览效果。 (a) Review an export in chat

```
                 Describe the            Include style request
```

Human Check all six titles

```
               opening title edit          for the other five
```

Edit opening title and Agent style the other five

(b) Edit the shared project

```
                Edit the opening            Request matching
```

Human Check all six titles

```
             title during playback       style for the other five
```

Agent Style the other five titles

图 24 | 修改一张片头标题卡并将其样式同步至后续五张卡片的两种路径对比： （a）纯聊天导出审阅模式需要用自然语言描述局部微调需求；（b）共享项目协同编辑模式允许用户在播放时直接调整片头卡片，再将批量样式同步委派给 Agent（示意图；色块宽度不代表实测耗时）。

图 24 对比了在纯聊天导出模式与共享项目界面下修改一组六张标题序列的流程差异。在纯聊天审阅模式下，即便只是对片头卡片做微小的措辞与节奏调整，也必须先将其转化为自然语言坐标描述，由 Agent 在新一轮交互中执行修改，并重新导出视频文件逐一核验后，才能确认样式同步是否准确。而在打开共享项目界面的情况下，用户无需经历 Agent 往返交互即可在播放过程中直接调好片头卡片，随后只需指示 Agent 在一份可审阅的草稿中将匹配的字体排印与配色同步至其余五张卡片。对应到式 (8)，封装好的视频编辑器即能力 𝑐，保存下来的时间线则是具体任务产物：重新打开昨天的时间线以完成同一项作业计为单个任务，而为另一项独立作业剪辑新成片时，即便基于现有模板起步，也会使复用次数 𝑛𝑐 增加 1。编辑器的封装与维护计入 𝐵𝑐 + 𝑀𝑐 ，而量化其净 Token 与注意力节省量 Δ̄𝑐 ，则需在对齐输出质量的前提下开展成对多任务计时评估。

## 6. 基准评测

本章介绍全系统评测方法与跨评测集结果，涵盖双速迭代闭环与判定准则（第 6.1 节）、基于同一 M4 检查点的公开基准评测（第 6.2 节）、包含 79 项任务的自建通用工作评测集与核心算子回归评测（第 6.3 节）、Harness 收益在跨代际与跨模型家族间的迁移特性（第 6.4 节），以及在 230 项任务上开展的八款 Harness 横向对比（第 6.5 节）。

### 6.1. 评测原则

前沿 Agent 基准评测由高难度、长程任务组成，全量运行一次往往消耗数十亿 Token 并需数小时的沙箱执行，因此对持续演进的 Harness 进行多轮试错时，频繁重跑全量评测集并不现实。为此，我们将同样的效率准则应用于 Harness 自身的研发过程，构建了双速迭代闭环（图 25）。由于终端（TUI）与桌面客户端共享同一套核心 Agent 运行时、提示词组装逻辑与工具层，日常迭代会将轻量级 TUI 构建产物打包进容器以实现快速执行——仅在涉及 GUI 专属路径时才启用较重的桌面虚拟机镜像——并在经人工审校的高价值小规模诊断切片上快速迭代；这些诊断用例旨在暴露提示词、工具契约、上下文或运行时层面的共性缺陷，而非特定基准集上的偶发特例。仅当某项机制在该诊断切片上收敛后，我们才会将该构建版本推进至全量基准评测集以及互不重叠的留出集（held-out splits），并采用版本化验证器进行核验（附录 B.1）；在浏览器、桌面及工具调用等各类评测集中，依托小规模人工审校切片打磨出的通用修复方案，均稳定转化为全集得分与 Token 效率的同步提升（第 3 节及第 6.2–6.5 节）。启用程序化工具调用（PTC）时，验证器会深入检查 run_code 内部实际执行的工具操作，而非仅核对顶层工具名称；除 Agent 能力评测外，每次发版还会针对 50 个客户端场景对桌面端与 CLI 的响应性能——包括冷启动耗时、空闲 CPU/RSS 占用、长历史会话滚动、流式输出延迟以及数小时长稳压测——设立门禁，防止运行时性能退化潜伏在未变的任务得分背后上线。质量得分 𝑄 对所有计划运行轮次的归一化验证器得分取均值（执行失败计零分），并配对统计每次有效交付运行的原始 Token 数、模型请求次数与重试次数（式 (18)；附录 B.2） 。依据表 2，一项优化必须在不增加资源消耗的前提下提升质量，或在预先设定的非劣效裕度 𝜀 内降低资源消耗；凡未

multi-round iteration at low build and token cost until mechanism converges

```
    Curated diagnostic slice           Lightweight TUI build               Diagnose & refine
     Small human-reviewed               Shared core runtime                 Audit trajectories
```

Fast inner

```
           high-value                       in container                   and token ledgers;
```

iteration

```
         cases targeting                  sandboxes; fast,                  fix tool contract,
       core failure modes                  low-cost runs                   prompt, or runtime
```

```
                 curate small                         promote converged build
```

diagnostic slice

```
     Full & held-out suites            Full-scale sandbox run               Suite-wide gains
            Versioned                     Evaluate terminal                 Verify generalized
```

Full-suite

```
      benchmarks, disjoint                 or desktop build                    score 𝑄 and
```

validation

```
         held-out splits,                   across isolated                   token/request
         frozen verifiers                container/VM pools                 savings (Table 2)
```

Verifier calibration: replay archived trajectories and inspect changed verdicts. Publish a new verifier version to the task store; earlier results are never overwritten.

![图 25，第 32 页](images/zh-p32.png)

图 25 | 双速 Harness 迭代与全量评测集验证。快速内环迭代将共享核心运行时的轻量级 TUI 构建版本与经人工审校的小规模诊断切片相结合；收敛后的机制将在冻结验证器下推进至全量评测集与留出集进行验证（验证器更新会在归档轨迹上重放校验，且绝不覆盖历史判定结果）。

预先注册非劣效裕度的对比实验，仅报告配对自助法置信区间，而不宣称正式的优化达标判定。

### 6.2. 公开基准评测

表 12 汇总了集成至 MiniMax Code 的 12 项公开基准评测集的端到端得分，覆盖软件工程、网页深度调研、专业知识工作与 GUI 操作。其中，软件工程类基准、BrowseComp、DRACO 与 GDPval 均基于同一 M4 检查点并以最高推理强度运行 MiniMax Code 0.8.0；WebArena Verified 报告表 7 中启用浏览器程序实验组的结果；APEX-Agents、AutomationBench 与 OSWorld 2.1 则采用各评测集专属配置。这套评测矩阵既涵盖成熟的 Agent 基准，也纳入了近期尚未饱和的 CLI 与科学工作流评测集（Terminal-Bench 4.0 CPU 与 Terminal-Bench-Science 0.1），以锚定不同难度区间下的前沿能力边界；由于各行的任务跨度、评分规则及评测集专属运行配置各不相同，此处不作跨行 Token 总量合并，配对资源账本详见第 3–4 节与第 6.3–6.5 节。

```
基准评测集                                                            评测规模            得分（0–100）
```

软件工程与终端执行

```
DeepSWE (Datacurve, 2026)                                        113 × 4             68.14
ProgramBench (Yang et al., 2026)                                 200 × 1             74.81
Terminal-Bench 2.1 (Merrill et al., 2026)                        89 × 5              92.13
Terminal-Bench 4.0 CPU (Marten, 2026)                            63 × 3              35.98
Terminal-Bench-Science 0.1 (Terminal-Bench-Science Team,         70 × 3              15.24
```

2026) 网页调研与专业知识工作

```
BrowseComp (Wei et al., 2025)                                    1266 × 1            87.44
DRACO (Zhong et al., 2026)                                       100 × 1             69.36
GDPval (Patwardhan et al., 2026)                                 220 × 1             88.33
APEX-Agents (Vidgen et al., 2026)                                480 × 1             48.33
AutomationBench (Shepard and Salimans, 2026)                     600 × 1             46.17
```

桌面操作与浏览器操作

```
OSWorld 2.1 (Xie et al., 2024; Yuan et al., 2026)                108 × 2             69.21
WebArena Verified (El Hattami et al., 2025; Zhou et al., 2024)   210 × 1（困难子集）       82.86
```

![表 12，第 33 页](images/zh-p33.png)

表 12 | 基于同一 M4 检查点对集成至 MiniMax Code 的公开基准评测集的内部评测结果（任务数 × 重复轮次；执行失败计零分；BrowseComp 与 DRACO 采用 M4 裁判模型评分）。

### 6.3. 自建效率基准评测

为了在专项机制评测集之外检验端到端交付物质量，我们维护了一套包含 79 项任务的内部通用工作回归评测集，涵盖软件构建、代码调试、数据分析，以及商业、科研与法律文档生产（每项任务综合考察三种能力并至少包含一种非显见失效模式；协议见附录 C.1）。每项任务对执行前锁定的等权重二值量规检查项取均值计分，并以 𝜀 = 5 pt 的配对自助法非劣效裕度作为版本发布质量门禁（第 2.4 节）。表 13 按目标产物类型报告了同一 M4 检查点在最高推理强度下的质量得分与 Token 账本；其中电子表格类任务占 79 项中的 52 项，占全集总加权成本 𝜏 的 71.6%，全评测集整体缓存命中率达 98.1%。针对在小规模人工审校诊断轨迹中识别出的通用编辑与截断失效模式，我们在定向打磨后于 M4 上固定的核心算子专项评测集（表 19）中进行了量化测量：文件编辑内核的累计改进在 93 项任务上将通过率从 0.925 提升至 0.978，而融合截断恢复引导的结果处理机制则将检索准确率从 0.706 提升至 0.754。

```
                    得分          单次运行原始             单次运行              缓存命      占全集
```

产物类型（任务数）

```
                    (%)          Token (M)          𝜏 (M)             中率      𝜏 比例
电子表格（52）           77.51            26.53            6.90            98.2%    71.6%
文档（20）             80.76            15.14            4.16            97.9%    17.1%
工程工作区（4）           92.45            32.60            9.06            97.7%     7.5%
网页或幻灯片（3）          80.96            22.04            6.16            97.1%     3.8%
全评测集汇总（79）         79.22            23.72            6.28            98.1%     100%
```

![表 13，第 34 页](images/zh-p34.png)

表 13 | 基于同一 M4 检查点（最高推理强度）的 79 任务通用工作评测集分产物类型结果（每任务运行 3 轮，共 237 轮计划运行；5 轮执行失败计零分；资源统计覆盖 232 轮用量完整记录， 𝛼c = 0.2, 𝛼o = 4；附录 C.1）。

### 6.4. 跨模型代际与家族的 Harness 收益

针对单一模型调优的 Harness 机制，在迁移至更强模型或第三方模型时，其收益可能持续留存、有所收敛，或被模型自身能力的演进所吸收（式 (2)） 。表 14 对比了五项 Token 层机制在 M3.1-Flash、 DeepSeek-V4.1-Flash-1017 与 M4 检查点上的表现（M3.1-Flash 历史构建版本说明及 0.8.0 跨模型家族评测协议见附录 B.3 与附录 E.1）。

```
机制组件         度量指标                     M3.1-Flash    DeepSeek-V4.1-   M4       结论解读
```

Flash-1017

```
工具搜索延迟加      𝐺tok ，162 工具主评测集         2.02          1.85             1.87     跨代际持续
```

载（§3.2）留存

```
 无损参数修复      调用错误率，无修复 → 启 3.15% →                  0.45% → 0.51% 0.41% →      被新模型吸
（§3.2）       用修复           0.46%                    (n.s.)        0.31% (n.s.) 收
窗口冻结（§3.2） 工具变更后字节级一致前                2% → 98%;     0% → 100%;       0% →     与模型无关
           缀占比；未缓存输入变化                −94.7%        −95.9%           100%;
             Δ                                                       −95.9%
 紧凑浏览器观测     WA60 上的 𝐺raw             1.63          1.38             1.59     持续留存
```

（§3.6）

```
紧凑观测 + 浏览 WA60 上的 𝐺raw                3.58          2.37             3.31     跨模型家族
```

器程序（§3.6）留存

![表 14，第 34 页](images/zh-p34.png)

表 14 | Token 层机制在 M3.1-Flash、DeepSeek-V4.1-Flash-1017 与 M4 上的效率收益对比（𝐺tok 基于加权成本 𝜏，见式 (3)；𝐺raw 基于等权原始 Token 效率 𝜂raw ，见式 (18)；实验协议见附录 B.3 与附录 E.1）。

表中各行清晰呈现了式 (2) 所刻画的三类演化形态。约束上下文规模的机制持续有效：在 MiniMax Code 0.8.0 中，162 项工具延迟加载在 M3.1-Flash 上取得了 𝐺tok = 2.02（95% CI [1.58, 2.57]；通过率由 87.8% → 94.9%，提升 +7.1 pt [+1.0, +14.5]；输入 Token 减少 −36.6%，加权成本降低 −46.6%） ，在 DeepSeek-V4.1-Flash-1017 上取得 𝐺tok = 1.85（[1.48, 2.30]；通过率由 83.0% → 91.0%，提升 +8.0 pt [+2.0, +15.0]；输入 Token 减少 −42.9%，加权成本降低 −40.7%），与 M4 上的 1.87 高度一致。在 0.8.0 的 WA60 评测中——其单步基线已通过工具搜索延迟加载浏览器工具 Schema—— 紧凑观测在 DeepSeek-V4.1-Flash-1017 上实现 𝐺raw = 1.38（95% CI [1.17, 1.64]；通过次数 96/120 对比基线 100/120，原始 Token 为 0.694×，请求数为 0.998×；加权 𝐺tok = 1.38），叠加浏览器程序后进一步达到 𝐺raw = 2.37（[1.94, 2.89]；通过 101/120，原始 Token 为 0.427×，请求数为 0.622×；加权 𝐺tok = 2.10），其保留趋势与 M4 相对 M3.1-Flash 的 𝐺raw 比值（0.98 与 0.92）一致。修补模型局部错误的垫片机制会被模型演进所吸收：无损参数修复在 M3.1-Flash 上将工具调用错误率降低了近七倍（3.15% → 0.46%），而 DeepSeek-V4.1-Flash-1017（0.45% → 0.51%，即 33/7,324

对比 40/7,858 次调用；通过率变化 −0.9 pt [−4.7, +2.7]）与 M4（0.41% → 0.31%）本身的原生错误率均已收敛至 0.4%–0.5% 的底线水平。纯粹的运行时不变量与具体模型无关：压缩窗口冻结在 DeepSeek-V4.1-Flash-1017 的 54 组工具变更配对测试中，使字节级一致前缀比例从 0% → 100%，未缓存输入减少 −95.9%（[−96.3, −95.3]），且通过率变化为 +0.0 pt，其效果与 M4 完全一致。

### 6.5. 与其他 Harness 的横向对比

鉴于许多公开基准主要测试孤立的模型智力而非“模型 + Harness”的联合系统能力，我们从软件工程、终端与协作工作流、桌面与产物操作、网络安全、深度网页搜索、工具辅助推理以及多模态理解等领域的公开评测集中，精选出 230 项高强度考验 Harness 能力的任务（下文简称 230 任务基准集）。我们在该 230 任务基准集上，使用同一 M4 检查点与冻结验证器，将 MiniMax Code 与七款外部主流 Harness——Claude Code (Anthropic, 2026a)、oh-my-pi (omp) (Stencil Labs, 2026)、 OpenCode (OpenCode contributors, 2026)、Codex (OpenAI, 2026)、DeepSeek Harness (DeepSeek-AI, 2026)、独立版 pi (Zechner, 2026) 以及 Hermes Agent (Nous Research, 2026)——在各自原生默认配置下进行对比评测（附录 D.2；表 15 与图 26）。

```
                                                      原始候选 Token               加权成本
          Harness            版本           得分 (%)    总计 (B)    单任务 (M)        单任务 𝜏 (M)
          claude-code        2.1.280        58.18    11.092          48.23        11.16
          omp                18.2.7         57.64     5.478          23.82         6.14
          minimax-code       0.8.0          57.59     4.755          20.68         5.01
          opencode           1.18.32        56.96     5.911          25.70         6.04
          codex              0.153.4        56.90     4.901          21.31         5.03
          deepseek-harness   0.2.0-rc.2     56.87     5.522          24.01         6.03
          pi                 0.80.7         54.19     3.991          17.35         4.21
          hermes             0.18.2         53.89     5.433          23.62         5.62
```

![表 15，第 35 页](images/zh-p35.png)

表 15 | 八款 Harness 基于同一 M4 检查点在 230 任务基准集上的评测对比（单次快照；执行失败计零分，快照采集时 minimax-code 与 pi 各有 1 项末尾运行中任务未计入得分统计 [229/230；附录 D.2]，而单任务 Token 各列均将 M4 网关统计的未缓存输入、缓存读取与输出总和除以全部 230 项分配任务；𝜏 采用 𝛼c = 0.2, 𝛼o = 4）。

排名前六的 Harness 得分差距仅 1.31 个百分点（58.18% 对比 56.87%） ，而单任务候选 Token 消耗在各系统间相差近三倍（每任务 17.35M 至 48.23M） 。MiniMax Code 取得 57.59% 的得分——与每一款第一梯队竞品的任务簇配对 95% 自助法置信区间均跨越零点（相对 Claude Code 为 Δ𝑄 = −0.59 pt [−3.65, +2.46]，相对 oh-my-pi 为 −0.05 pt [−3.93, +3.76]，相对 OpenCode 为 +0.62 pt [−3.27, +4.56]，相对 Codex 为 +0.69 pt [−3.39, +4.73]，相对 DeepSeek Harness 为 +0.71 pt [−3.26, +4.63]；附录 D.2） ——同时其原始候选 Token 消耗比 Claude Code 减少 57.1%，比 OpenCode 减少 19.6%，比 DeepSeek Harness 减少 13.9%，比 oh-my-pi 减少 13.2%，比 Hermes 减少 12.5%，比 Codex 减少 3.0%；独立版 pi 虽然少用 16.1% 的原始 Token（𝜏 低 16.0%） ，但得分落后 3.40 pt（ [−0.45, +7.46]；相对 Hermes 领先 +3.70 pt [−0.22, +7.60]） ，因此没有任何一款 Harness 能在消耗更少原始或加权候选 Token 的同时取得比 MiniMax Code 更高的得分。在全部八款 Harness 中，网关缓存读取占候选 Token 总量的 94.5%（oh-my-pi）至 97.7%（Claude Code）不等（MiniMax Code 为 96.4%：含 4.582B 缓存读取、 152.73M 未缓存输入与 20.75M 输出，𝜏 ≈ 1.15B，即每任务 5.01M） ，因此加权成本 𝜏 同样保持这一优势：即便对比缓存命中率高达 97.7% 的 Claude Code，MiniMax Code 仍将 𝜏 降低了 55.1%（每任务 5.01M 对比 11.16M） ，并分别比 oh-my-pi（6.14M）低 18.5%、比 OpenCode（6.04M）低 17.0%、比 DeepSeek Harness（6.03M）低 16.9%、比 Hermes（5.62M）低 10.8%、比 Codex（5.03M）低 0.4%。由于 Claude Code、MiniMax Code、DeepSeek Harness、Hermes、OpenCode 与 Codex 均将子 Agent 路由至同一 M4 检查点，而按角色路由的 Harness 未将非 M4 辅助调用计入候选总量，因此 MiniMax Code 相对于角色路由方案的 Token 优势属于保守估计。结合第 4.4 节的结论，每项

59

```
                                              MiniMax Code      oh-my-pi (omp)                                         Claude Code
```

58

Score (%), higher is better OpenCode 57

56 Codex DeepSeek Harness

55

54

```
                                         pi                         Hermes
```

```
                                   15            20            25              30            35            40            45          50
```

Candidate tokens per assigned task (M), lower is better

```
                                      MiniMax Code            Other harnesses               Observed Pareto frontier (guide only)
```

MiniMax Code vs. Claude Code Tokens: 4.755 B vs. 11.092 B (57.13% fewer) Score: 57.59% vs. 58.18% (0.59 pt lower)

![图 26，第 36 页](images/zh-p36.png)

图 26 | 同一 M4 检查点下八款 Harness 的得分与单分配任务候选 Token 消耗对比（230 项任务，单轮运行）。虚线连接实测非支配点。

图中文字：纵轴得分，越高越好；横轴每个已分配任务的候选 Token（百万），越低越好。点包括 MiniMax Code、oh-my-pi、Claude Code、OpenCode、DeepSeek Harness、Codex、pi、Hermes。虚线连接观察到的非支配点，只作引导。旁注：MiniMax Code 对 Claude Code，Token 4.755B 对 11.092B，少 57.13%；得分 57.59% 对 58.18%，低 0.59 个百分点。

有效交付任务的全系统成本（𝐶cost /𝑊 ）通过两根相乘叠加的杠杆协同下降：MiniMax Code 削减了 M4 上的单模型 Token 总量，而“M4 + Flash”分层配对则压低了委派执行过程中的单 Token 价格。

## 7. 相关工作

Agent 的成本感知评测。Schwartz et al. (2020) 倡导在报告准确率的同时披露计算成本；在 Agent 评测领域，Kapoor et al. (2025) 与 Holistic Agent Leaderboard (Kapoor et al., 2026) 揭示了成本与准确率之间的权衡关系，FrugalGPT 探索了跨模型级联的查询路由机制 (Chen et al., 2023)，而任务时间跨度与开发者生产力研究则量化了能力增长规律及人类引导开销 (Becker et al., 2025; Kwa et al., 2025)。本文沿此脉络进一步拓展：在单位有效交付任务的多模型成本度量（式 (4)）下，跨模型代际与模型家族对 (m, ℎ) 组合开展联合评测（式 (2)） ，将人类注意力与可复用能力同机器 Token 一并纳入资源核算体系，并以预先设定的非劣效裕度作为一切效率宣称的质量门禁 (Piaggio et al., 2012)。 Agent 循环中的工具与上下文成本。交错式工具调用循环 (Schick et al., 2023; Yao et al., 2023) 会因不断膨胀的工具 Schema 与交互历史而在每轮请求中重复支付开销。学习式工具检索 (Patil et al., 2024; Qin et al., 2024)、服务端工具搜索 (Anthropic, 2025) 以及代码动作接口 (Jones and Kelly, 2025; Varda and Pai, 2025; Wang et al., 2024) 致力于缩减 Schema 体积或交互往返轮次；提示词与上下文压缩 (Jiang et al., 2023; Kang et al., 2026)、轨迹精简 (Xiao et al., 2026)、分页式记忆管理 (Packer et al., 2023) 及推理服务前缀缓存 (Gim et al., 2024; Zheng et al., 2024) 旨在降低单次请求的计算开销；紧凑的浏览器操作（Browser Use）与桌面操作（Computer Use）动作空间则有效

提升了 GUI Agent 的运行效率 (Wang et al., 2026; Yang et al., 2024, 2025)。我们将上述机制统一建模为作用于上下文税方程（式 (5)）的定向优化杠杆，在跨压缩窗口间强制维持字节级一致前缀（第 3.4 节），并在统一质量门禁下基于同一 M4 检查点对每项杠杆逐一进行实证评测。人类注意力与多会话协调。混合主动权交互设计 (Horvitz, 1999) 与任务中断研究 (Altmann and Trafton, 2004; Iqbal and Horvitz, 2007; Mark et al., 2005; Parnin and Rugaber, 2011) 量化了上下文切换与任务恢复成本，而多 Agent 与人在回路系统 (Mozannar et al., 2025; Wu et al., 2023) 及主观工作负荷量表 (Hart, 2006) 则探讨了人类监督开销。与此同时，DeepSeek Harness 团队提出的 Super-agent 架构同样指出了多任务工程场景下人类同时监管 3 至 5 个会话时的注意力瓶颈，并将持久化路由会话与隔离的工作节点（Worker）会话相解耦 (DeepSeek Harness Team, 2026)。我们在架构解耦的基础上补充了定量建模与实证支撑：将人类注意力定量分解为阅读、撰写与回顾三部分（ 𝐸 = 𝛾 𝑌 ，式 (7)），建立了覆盖 45 点速率网格的时间折算协议，并通过涵盖 111 项任务的成本 —质量联合研究表明，以旗舰模型担任协调器并驱动 Flash 级工作节点可消除多会话架构的成本溢价（第 4.4 节） 。可复用能力与插件组合。具备技能积累机制的 Agent 能够显著提升基准评测中的经验复用率 (Wang et al., 2023, 2025)，而 Shi et al. (2026) 则在 DeepSeek Harness (DeepSeek-AI, 2026) 底层的 Cordis 框架中，借助可逆效应与响应式余效应形式化刻画了插件的时空可组合性。Cordis 从运行时层面保障了插件的干净挂载与卸载，而本文第 5 节则为已安装能力在每一个无关轮次中持续占用的模型上下文定价（𝛼c ℎ𝑐 𝑁𝑃 ，式 (15)），并证明工具搜索（Tool Search）与技能预算管控能够将盈亏平衡复用率门槛降低 23 倍（式 (17)）。

## 8. 讨论

### 8.1. 跨层权衡

第 2 节建立的效率模型之所以具有指导意义，重要原因之一在于它清晰揭示了三个效率层之间彼此牵制的张力（表 16） 。在交付前投入 Token 进行验证，仅当首次通过率 𝜌 的增幅足以覆盖加权成本 𝜏 的支出时才具净收益；省去验证虽能暂时节约机器 Token，却极易诱发人类返工，从而推高任务内注意力 𝐴task 并拉低任务内回报率 𝑌 。将工作委派给隔离的任务会话虽能约束协调器的上下文膨胀并降低人类切换回顾开销 𝐴recap ，但每个工作节点（Worker）首轮均无法命中协调器缓存且需独立支付静态前缀开销——除非将工作节点流量路由至 Flash 级模型（第 4.4 节） 。压减向用户提问的频次固然能提升专注占比 𝛾 ，却伴随着意图漂移的风险（导致 𝑌 下降） ，因此式 (7) 中的两个因子必须联立审视；此外，由于庞大的指令文件与插件在缺乏维护时会逐渐“腐化” (Lopopolo, 2026)，任何杠杆率 Λ𝑐 < 1 的能力都会拉低式 (11) 中的组合总效率。

```
    调控杠杆               正向收益                潜在代价                      需配对报告的指标
```

返工增加： 𝐴task 上升，在 Token 节省旁同步报告首

```
    减少交付前验证            𝜏 下降
                                           𝑌 下降                      次通过率与干预次数
```

Í 总输入 𝐿 𝑗 上升（各

```
    委派至独立任务会                                                         全部会话的总 Token，而非仅
                       协调器上下文下降        会话独立支付静态前
    话                                                                统计协调器会话
```

缀）

```
    将工作节点路由至                           紧耦合任务上质量下                     资费表、相对全量 M4 的
```

𝐶cost 下降（式 (4)）

```
    Flash                              降                             𝐶cost 以及 Δ𝑄
```

式 (7) 的两个因子，而非仅报

```
    减少向用户提问            𝐴recap 下降，𝛾 上升      意图漂移：𝑌 下降
```

告𝛾

```
                                           前期投入 𝐵 + 𝑀 ；低频            按单项能力报告 Λ𝑐 与盈亏平
    构建可复用能力            后续 𝑐tok 、𝑐att 下降
                                           复用时 Λ < 1                 衡次数 𝑛∗𝑐
```

![表 16，第 37 页](images/zh-p37.png)

表 16 | 跨效率层的权衡关系及确保各项调控杠杆评估客观诚实所需的配对指标。

### 8.2. 局限性

本文模型与实证结论的解读受以下六项边界条件约束：

• 验证器与价值代理变量。𝑊 统计的是验证器验收通过的任务数量（取 𝑤 ≡ 1） ，而非实际经济价值或人类基线完成耗时（不同维护者与承包商之间存在 5–18× 的耗时方差 (Kwa et al., 2025)） ，且式 (13) 会继承验证器本身的任何盲区；端到端挂钟延迟仅通过人类注意力项间接体现。

• 基于折算而非真人实测计时的注意力。第 4 节在 45 点速率网格上对边界文本与模拟用户回访记录进行时间折算，而非对真人受试者计时（单纯依赖主观自报并不可靠 (Becker et al., 2025)）；表 9 中的 𝑊 统计 16 项二值任务并与连续评分的 GDPval 质量 𝑄 并列呈现；此外，第 4.4 节对“M4 + Flash”配对的评测聚焦于单轮成本与质量，尚未开展多轮注意力联合计时。

• 观测性的杠杆效率评估。表 11 离线界定了上下文持有成本的压缩幅度（每项工具由 285 → 12 Token）并追踪了目录覆盖率，但尚未对单次复用净节省 Δ̄𝑐 或已完成任务复用次数 𝑛𝑐 开展配对反事实估计。

• 预设非劣效裕度与事后置信区间。仅工具搜索（Tool Search）评测集（以及 79 任务发版门禁）

```
    在执行前固定了 𝜀；程序化工具调用（PTC）      、感知层消融、BEAM、单轮注意力与八款 Harness
```

横向评测，以及 111 任务配对研究均报告点差值或配对置信区间，而不宣称预先注册的非劣效正式判定（表 2）。

• 开发集重叠与汇总统计口径。 WebArena Verified 的部分任务（210 项中有 92 项与 WA60 模板重叠）及 OSWorld 2.1 的部分任务（108 项中有 24 项诊断任务）曾参与迭代分析，但留出子集同样保持了显著的 Token 节省（附录 C.1）；表 18、BEAM 及文件编辑/检索核心算子数据引自评测汇总记录；八款 Harness 快照则反映单轮运行结果，其中各系统均保留原生默认配置，且任务级网关总量包含自动触发的重试尝试（附录 D.2）。

• 资费标准与构建版本演进。多模型 𝐶cost （式 (4)）反映特定时间点的 API 公开刊例价场景（DeepSeek 采用峰值时段费率，且未计入 MPlan 订阅折扣），因此在报告 𝐶cost 时均同步列出显式百万 Token 费率表；第 6.4 节中的 M3.1-Flash 历史对照行亦跨越了较早的客户端构建版本（附录 B.3）。

### 8.3. 后续工作

弥合上述差距需要在同一质量门禁下推进五项具体扩展：（1）将分层效率指标（表 1）与表 2 的判定规则直接接入每一次客户端发版门禁；（2）通过多轮次重复运行，利用埋点采集的真人停留时长与跨任务焦点切换记录对折算注意力进行标定；（3）记录单项能力的构建成本并开展配对反事实实验，以直接测量 Λ𝑐 ； （4）在同一共享评测集上跨 M3.1-Flash、DeepSeek-V4.1-Flash-1017 与 M4 冻结两个 Harness 构建版本，以估计交叉交互项 𝐼 𝑘 （式 (2)）并探索“M4 + Flash”与“M4 单会话”之间的学习式复杂度路由；（5）在真实场景研究中串联多会话返工链路，确保中途失败的短会话绝不会被误计为单位有效交付任务的更低成本。

## 9. 结论

能力决定了 Agent 能否完成一项任务；而效率——即在非劣效质量门禁约束下，单位机器 Token、人类注意力与可复用能力所能产出的有效交付工作量——决定了每一项已完成任务的真实代价。纵观本文的全系统评测，三条核心经验定律支配着 Agent 全系统效率的运行机理与扩展规律：

1. Harness 成本差距与跨模型持久机制。一旦多款系统均能解决任务，底层模型便设定了能力上限，而 Harness 则主导着高达 2×–3× 的成本差距：基于同一 M4 检查点在 230 项任务上的评

```
    测显示，排名前六的 Harness 得分落在 1.31 pt 的极窄区间内（56.87%–58.18%）       ，单任务候选
```

Token 消耗却高达 20.68M 至 48.23M；其中 MiniMax Code 相较 Claude Code 将原始 Token 消耗降低了 57.1%（加权成本 𝜏 降低 55.1%），且没有任何一款 Harness 能在消耗更少 Token

的前提下取得更高得分（第 6.5 节）。横跨 M3.1-Flash、DeepSeek-V4.1-Flash-1017 与 M4 的跨量级、跨模型家族消融实验揭示了哪些工程投入能够持久生效：修补模型局部失误的垫片机制（如无损参数修复）会随模型能力提升而被自然吸收；反之，凡是约束二次方上下文账单的结构性机制——包括前缀窗口冻结（工具更新后保持 100% 字节级一致前缀，未缓存输入减少、工具搜索（Tool Search，跨 162 项 MCP 工具减少 −46.4% 输入，𝐺tok = 1.85–2.02）

```
     −95.9%）                                                            、
```

浏览器程序与桌面操作接口（在取得更高得分的同时，于 WebArena Verified 上减少 −40% Token、于 OSWorld 2.1 上减少 −51% Token）以及程序化工具调用（PTC）——均能跨越模型代际与家族持续留存（第 3 节与第 6.4 节）。 2. 多 Agent 协调的 90/10 角色非对称定律。在委派式多任务执行中，工作节点（Worker）消耗约 90% 的 Token，而协调器仅消耗约 10% 的 Token，却把控着约束保持、结果核验与人类打断控制的关键职责。将多任务并发监管收束至单一协调器（Bunny）主线程后，在 𝐾 ∈ {3, 5} 下，全部 45 组阅读、撰写与会话切换参数配置中的折算人类注意力均一致下降（第 4.3 节）；与此同时，在 111 项任务上将 M4 部署于占 10% 流量的协调器角色，并将 M3.1-Flash 或 DeepSeek-V4.1-Flash-1017 部署于占 90% 流量的工作节点负载，可将 API 公开刊例价成本压缩至“M4 High + M4 Medium”的 0.23×–0.45×（降幅达 −55% 至 −77%；M4 High + Flash 的质量得分为 𝑄 = 0.688–0.689，对比基准 0.700，此处作为点估计报告而不作正式等价性宣称；第 4.4 节） 。一旦颠倒这一角色分配——以 Flash 担任协调器统领 M4 High 工作节点——超过 94% 的 Token 仍将滞留于 M4，不仅将成本推高至基准的 1.08×，更使质量跌至 0.654；而 M4 单会话（solo）模式则依然是紧耦合单线程前沿攻坚任务的互补范式。 3. 可复用能力的持有成本悖论。技能（Skills）、插件（Plugins）与轻应用（Mini Apps）唯有在累计复用节省超越初始构建成本以及在大量未调用轮次中持续支付的上下文持有税（𝛼c ℎ𝑐 𝑁𝑃 ）

```
     之和时，才能实现团队效率复利（Λ𝑐 > 1）     。将 162 项 MCP 工具直接内联声明，会在工作尚未
```

开始前便对每一次请求征收约 46k Token 的上下文税，使低频工具无法获得净正收益；通过将每项工具的常驻 Schema 从 ∼285 Token 延迟加载压缩至 ∼12 Token，并结合技能描述预算管控与窗口冻结，可将盈亏平衡复用率门槛大幅降低约 23 倍（在参考算例中由 ∼1/18 次请求复用一次降至 ∼1/400 次请求复用一次；第 5.3 节），从而使构建广泛的长尾能力生态在经济学上切实可行；而真人实测计时的注意力标定与配对反事实的 Λ𝑐 测量，则是尚待推进的下一步方向（第 8 节）。

在机器 Token、人类分钟数与可复用工程经验三个维度上同步降低每项有效交付任务的综合成本，正是将前沿模型能力转化为日常工程实践的核心所在。MiniMax Code 的开源终端客户端、无头 CLI 与进程内运行时现已发布于 https://github.com/MiniMax-AI/minimax-code。

## 参考文献

Erik M. Altmann and J. Gregory Trafton. Task interruption: Resumption lag and the role of cues. In Proceedings of the 26th Annual Conference of the Cognitive Science Society, 2004.

Gene M. Amdahl. Validity of the single processor approach to achieving large scale computing capabilities. In Proceedings of the April 18–20, 1967, Spring Joint Computer Conference (AFIPS ’67 Spring), pages 483–485, 1967.

Anthropic. Introducing advanced tool use on the Claude developer platform. Anthropic engineering blog, 2025. https://www.anthropic.com/engineering/advanced-tool-use. Published 24 November 2025.

Anthropic. Claude Code. Software, version 2.1.280, 2026a. https://github.com/anthropics/claude-code.

Anthropic. Sandbox Runtime. Software, version 0.0.74, 2026b. https://github.com/anthropic-experimental/sandbox-runtime.

Anthropic and Model Context Protocol contributors. Model Context Protocol (MCP). Specification / documentation, 2024. https://modelcontextprotocol.io/introduction.

Chaithanya Bandi et al. MCP-Atlas: A large-scale benchmark for tool-use competency with real MCP servers. arXiv preprint arXiv:2602.00933, 2026.

Joel Becker, Nate Rush, Elizabeth Barnes, and David Rein. Measuring the impact of early-2025 AI on experienced open-source developer productivity. arXiv preprint arXiv:2507.09089, 2025.

BIRD Team. LiveSQLBench: A dynamic and contamination-free benchmark for evaluating LLMs on real-world text-to-SQL tasks. Public benchmark repository, 2025. https://github.com/bird-bench/livesqlbench.

Marc Brysbaert. How many words do we read per minute? A review and meta-analysis of reading rate. Journal of Memory and Language, 109:104047, 2019.

Lingjiao Chen, Matei Zaharia, and James Zou. FrugalGPT: How to use large language models while reducing cost and improving performance. arXiv preprint arXiv:2305.05176, 2023.

Neil Chowdhury et al. Introducing SWE-bench Verified, 2024. https://openai.com/index/introducing-swe-bench-verified/.

Datacurve. DeepSWE. Public benchmark repository, 2026. https://github.com/datacurve-ai/deep-swe. Accessed 2026-11-23.

DeepSeek-AI. DeepSeek Harness. Software, version 0.2.0-rc.2, 2026. https://github.com/deepseek-ai/deepseek-harness.

DeepSeek Harness Team. Exploring super-agent design: Towards a more autonomous agent system. DeepSeek Technical Article and Open-Source Prototype, 2026. https://github.com/deepseek-ai/dsh-superagent-prototype.

Vivek Dhakal, Anna Maria Feit, Per Ola Kristensson, and Antti Oulasvirta. Observations on typing from 136 million keystrokes. In Proceedings of the 2018 CHI Conference on Human Factors in Computing Systems, 2018.

Bradley Efron. Bootstrap methods: Another look at the jackknife. The Annals of Statistics, 7(1): 1–26, 1979.

Amine El Hattami, Megh Thakkar, Nicolas Chapados, and Chris Pal. WebArena Verified: Reliable evaluation for web agents. NeurIPS 2025 Workshop on Scaling Environments for Agents, 2025. https://openreview.net/forum?id=94tlGxmqkN.

In Gim, Guojun Chen, Seung-seob Lee, Nikhil Sarda, Anurag Khandelwal, and Lin Zhong. Prompt cache: Modular attention reuse for low-latency inference. In Proceedings of Machine Learning and Systems, volume 6, 2024.

Sandra G. Hart. NASA-Task Load Index (NASA-TLX); 20 years later. In Proceedings of the Human Factors and Ergonomics Society Annual Meeting, volume 50, pages 904–908, 2006.

Eric Horvitz. Principles of mixed-initiative user interfaces. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, pages 159–166, 1999.

Shamsi T. Iqbal and Eric Horvitz. Disruption and recovery of computing tasks: Field study, analysis, and directions. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, pages 677–686, 2007.

Huiqiang Jiang, Qianhui Wu, Chin-Yew Lin, Yuqing Yang, and Lili Qiu. LLMLingua: Compressing prompts for accelerated inference of large language models. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, 2023.

Adam Jones and Conor Kelly. Code execution with MCP: Building more efficient agents. Anthropic Engineering Blog, November 2025. https://www.anthropic.com/engineering/code-execution-with-mcp.

Minki Kang, Wei-Ning Chen, Dongge Han, Huseyin A. Inan, Lukas Wutschitz, Yanzhi Chen, Robert Sim, and Saravan Rajmohan. ACON: Optimizing context compression for long-horizon LLM agents. In Proceedings of the 43rd International Conference on Machine Learning, volume 306 of Proceedings of Machine Learning Research, pages 55321–55375. PMLR, 2026.

Sayash Kapoor, Benedikt Stroebl, Zachary S. Siegel, Nitya Nadgir, and Arvind Narayanan. AI agents that matter. Transactions on Machine Learning Research, 2025.

Sayash Kapoor et al. Holistic agent leaderboard: The missing infrastructure for AI agent evaluation. In International Conference on Learning Representations, pages 98778–98849, 2026.

Thomas Kwa et al. Measuring AI ability to complete long tasks. arXiv preprint arXiv:2503.14499, 2025.

Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, and Percy Liang. Lost in the middle: How language models use long contexts. Transactions of the Association for Computational Linguistics, 12:157–173, 2024.

Ryan Lopopolo. Harness engineering: Leveraging Codex in an agent-first world. OpenAI blog, 2026. https://openai.com/index/harness-engineering/. Published 11 February 2026.

Gloria Mark, Victor M. Gonzalez, and Justin Harris. No task left behind? Examining the nature of fragmented work. In Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, pages 321–330, 2005.

Ryan Marten. Terminal-Bench 4.0, 2026. https://www.tbench.ai/news/terminal-bench-4-0. Release v4.0.0; the CPU-only subset contains 63 tasks.

Mike A. Merrill et al. Terminal-Bench: Benchmarking agents on hard, realistic tasks in command line interfaces. In The Fourteenth International Conference on Learning Representations, 2026.

Hussein Mozannar et al. Magentic-UI: Towards human-in-the-loop agentic systems. arXiv preprint arXiv:2507.22358, 2025.

Nous Research. Hermes Agent. Software, version 0.18.2, 2026. https://github.com/NousResearch/hermes-agent.

OpenAI. Codex CLI. Software, version 0.153.4, 2026. https://github.com/openai/codex.

OpenCode contributors. OpenCode. Software, version 1.18.32, 2026. https://github.com/anomalyco/opencode.

Krista Opsahl-Ong et al. OfficeQA Pro: An enterprise benchmark for end-to-end grounded reasoning. arXiv preprint arXiv:2603.08655, 2026.

Charles Packer, Sarah Wooders, Kevin Lin, Vivian Fang, Shishir G. Patil, Ion Stoica, and Joseph E. Gonzalez. MemGPT: Towards LLMs as operating systems. arXiv preprint arXiv:2310.08560, 2023.

Chris Parnin and Spencer Rugaber. Resumption strategies for interrupted programming tasks. Software Quality Journal, 19(1):5–34, 2011.

Shishir G. Patil, Tianjun Zhang, Xin Wang, and Joseph E. Gonzalez. Gorilla: Large language model connected with massive APIs. In Advances in Neural Information Processing Systems, 2024.

Tejal Patwardhan et al. GDPval: Evaluating AI model performance on real-world economically valuable tasks. In The Fourteenth International Conference on Learning Representations, 2026.

Gilda Piaggio, Diana R. Elbourne, Stuart J. Pocock, Stephen J. W. Evans, Douglas G. Altman, and CONSORT Group. Reporting of noninferiority and equivalence randomized trials: Extension of the CONSORT 2010 statement. JAMA, 308(24):2594–2604, 2012.

Yujia Qin et al. ToolLLM: Facilitating large language models to master 16000+ real-world APIs. In International Conference on Learning Representations, 2024.

Stephen Robertson and Hugo Zaragoza. The probabilistic relevance framework: BM25 and beyond. Foundations and Trends in Information Retrieval, 2009.

Timo Schick, Jane Dwivedi-Yu, Roberto Dessí, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language models can teach themselves to use tools. In Advances in Neural Information Processing Systems, volume 36, 2023.

Roy Schwartz, Jesse Dodge, Noah A. Smith, and Oren Etzioni. Green AI. Communications of the ACM, 63(12):54–63, 2020.

Daniel Shepard and Robin Salimans. AutomationBench. arXiv preprint arXiv:2604.18934, 2026.

Yifan Shi, Wei Zhang, and Tianyi Cui. A programming paradigm for spatiotemporal composability. arXiv preprint arXiv:2608.25512, 2026.

Stencil Labs. oh-my-pi (omp). Software, version 18.2.7, 2026. https://github.com/can1357/oh-my-pi.

Mohammad Tavakoli, Alireza Salemi, Carrie Ye, Mohamed Abdalla, Hamed Zamani, and J. Ross Mitchell. Beyond a million tokens: Benchmarking and enhancing long-term memory in LLMs. arXiv preprint arXiv:2510.27246, 2025.

Terminal-Bench-Science Team. Terminal-Bench-Science: Evaluating AI agents on research workflows across scientific domains, 2026. https://github.com/harbor-framework/terminal-bench-science. Version v0.1.0.

Kenton Varda and Sunil Pai. Code mode: the better way to use MCP. Cloudflare Blog, September 2025. https://blog.cloudflare.com/code-mode/.

Bertie Vidgen et al. APEX-Agents. arXiv preprint arXiv:2601.14242, 2026.

Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima Anandkumar. Voyager: An open-ended embodied agent with large language models. arXiv preprint arXiv:2305.16291, 2023. Haoqing Wang, Xiaoyi Zhang, Sicheng Fan, Zhexin Zhang, Xinjie Zhang, Jiahao Li, Bin Li, and Yan Lu. Hybrid Computer Use: A unified programmatic, semantic, and visual interface for general agents. arXiv preprint arXiv:2610.41432, 2026. Xingyao Wang, Yangyi Chen, Lifan Yuan, Yizhe Zhang, Yunzhu Li, Hao Peng, and Heng Ji. Executable code actions elicit better LLM agents. In International Conference on Machine Learning, 2024. Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried, and Graham Neubig. Agent workflow memory. In Proceedings of the 42nd International Conference on Machine Learning, 2025. Jason Wei, Zhiqing Sun, Spencer Papay, Scott McKinney, Jeffrey Han, Isa Fulford, Hyung Won Chung, Alex Tachard Passos, William Fedus, and Amelia Glaese. BrowseComp: A simple yet challenging benchmark for browsing agents. arXiv preprint arXiv:2504.12516, 2025. Qingyun Wu et al. AutoGen: Enabling next-gen LLM applications via multi-agent conversation. arXiv preprint arXiv:2308.08155, 2023. Yuan-An Xiao, Pengfei Gao, Chao Peng, and Yingfei Xiong. Reducing cost of LLM agents with trajectory reduction. Proceedings of the ACM on Software Engineering, 3(FSE):1241–1263, 2026. Tianbao Xie et al. OSWorld: Benchmarking multimodal agents for open-ended tasks in real computer environments. In The Thirty-eighth Conference on Neural Information Processing Systems Datasets and Benchmarks Track, 2024. John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press. SWE-agent: Agent-computer interfaces enable automated software engineering. In Advances in Neural Information Processing Systems, volume 37, pages 50528–50652, 2024. John Yang et al. ProgramBench: Can language models rebuild programs from scratch? arXiv preprint arXiv:2605.03546, 2026. Ke Yang, Yao Liu, Sapana Chaudhary, Rasool Fakoor, Pratik Chaudhari, George Karypis, and Huzefa Rangwala. AgentOccam: A simple yet strong baseline for LLM-based web agents. In International Conference on Learning Representations, pages 97533–97565, 2025. Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. ReAct: Synergizing reasoning and acting in language models. In International Conference on Learning Representations, 2023. Mengqi Yuan et al. OSWorld 2.0: Benchmarking computer use agents on long-horizon real-world tasks. arXiv preprint arXiv:2606.29537, 2026. Mario Zechner. Pi coding agent. Software, version 0.80.7, 2026. https://github.com/earendil-works/pi.

Lianmin Zheng et al. SGLang: Efficient execution of structured language model programs. In Advances in Neural Information Processing Systems, 2024. Joey Zhong, Hao Zhang, Clare Southern, Jeremy Yang, Thomas Wang, Kate Jung, Shu Zhang, Denis Yarats, Johnny Ho, and Jerry Ma. DRACO: A cross-domain benchmark for deep research accuracy, completeness, and objectivity. arXiv preprint arXiv:2602.11685, 2026.

Shuyan Zhou et al. WebArena: A realistic web environment for building autonomous agents. In The Twelfth International Conference on Learning Representations, 2024.

## 附录

## A. 贡献者

本报告贡献者按英文字母顺序排列如下： Bowen Mao, Canyu Cai, Chenhao Zhang, Chunfu Zhou, Dian Li, Dongyang Lian, Fanjing Luo, Guang Zheng, Hanyu Wang, Haotian Long, Hezijian Xiao, Honglin Wang, Hongyan Li, Jiachen Yu, Jiahao Zheng, Jue Dong, Junjie Yan, Kewei Li, Li Xiong, Lirui Wang, Minlong Zhou, Peng Yu, Qihua Han, Qiyue Sun, Shijie Xie, Shuangyuan Wang, Sijie Tong, Tao He, Wenhui Gu, Xiaojie Wu, Xiaoyu Que, Xihao Song, Yan Zhang, Yixuan Diao, Yonghong Duan, Yuan He, Yuan Li, Yuping Guo, Yuting Tao, Zhen Wang, Zhixuan Li, Zijie Han.

## B. 实验设置

表 17 汇总了第 2–8 节通用的符号定义。

符号含义 𝑠 = ( 𝑚, ℎ) , (m, ℎ) Harness ℎ 内的单模型 𝑚 或多模型路由策略 m（ℎ0 ：参考基线 Harness）评测集 X 中的任务、[0, 1] 归一化质量得分、{0, 1} 二值验收结果及任务权重（本 𝑥 ∈ X , 𝑞 ( 𝑥 ; 𝑠) , 𝑎 ( 𝑥 ; 𝑠) , 𝑤 ( 𝑥 ) 文取 𝑤 ≡ 1） Í 有效交付工作量 𝑥 𝑤 ( 𝑥 ) 𝑎 ( 𝑥 ; 𝑠)、第 𝑘 类资源总成本（含分摊共享开销 𝑐sh ）及资源 𝑊 ( 𝑠) , 𝐶 𝑘 ( 𝑠) , 𝜂 𝑘 ( 𝑠) 𝑘 效率 𝑊 /𝐶 𝑘 全集总请求数与单次运行模型请求数；第 𝑗 次请求的总输入、缓存命中输入及输出 𝑁tot , 𝑁, 𝐿 𝑗 , 𝜅 𝑗 , 𝑜 𝑗 Token 数 𝜏, 𝐶cost 全集单模型加权 Token 成本（式 (3)）与多模型价格加权成本（式 (4)）任务内阅读/撰写分钟数、跨任务切换回顾分钟数（含 𝑛int 次干预、𝑛sw 次切换） 𝐴read,𝑖 , 𝐴write,𝑖 , 𝐴recap , 𝐴 及总注意力（式 (6)、(10)）

```
                                             任务内专注占比 1 − 𝐴recap / 𝐴、任务内回报率、注意力效率 𝛾𝑌 （任务/分钟）       、小时
```

𝛾, 𝑌 , 𝐸, 𝐸hr , 𝐺att 效率 60 𝐸（任务/小时）及收益比（式 (7)）

```
                                             同量纲能力构建成本、维护与持有成本（Token 账本下为 𝑀𝑐upkeep + 𝛼c ℎ𝑐 𝑁𝑃 ）   、单次
```

𝐵𝑐 , 𝑀𝑐 , Δ𝑐,𝑖 , Λ𝑐 复用净节省及无量纲杠杆率（式 (8)、(15)） 𝑄 ( 𝑠) , 𝜀 评测集质量得分与预先设定的非劣效裕度（默认 𝜀 = 0.05）

![表 17，第 44 页](images/zh-p44.png)

表 17 | 第 2–8 节通用符号汇总。

### B.1. 评测平台体系（第 6.1 节）

所有实验均在同一内部评测平台上运行，平台统一托管版本化任务仓库、容器与虚拟机沙箱镜像（Linux、Windows、macOS）以及冻结验证器。在同一套版本化任务仓库之上，平台将快速内环运行——在容器沙箱内的小规模精选诊断切片上执行轻量级 TUI 构建产物——与全量及跨平台评测相解耦；后者在完成环境就绪性检查后，于完全一致的任务镜像上跨数百个并发沙箱统一调度执行。修订后的验证器绝不覆盖历史判定结果，并通过历史归档重放进行校验（一次覆盖 1,687 条历史轨迹的重放仅改变了 2 条判定结果）。

### B.2. 指标定义、统计方法与报告规范（第 6.1 节）

对于运行轮次 𝑖 ∈ P，记归一化得分为 𝑞𝑖 ( ℎ) ∈ [0, 1]、二值验收结果为 𝑧 𝑖 ( ℎ) ∈ {0, 1}（在部分给分评测集上取 𝑧 𝑖 = 1[𝑞𝑖 = 1]）、原始 Token 数为 𝜏raw,𝑖 ( ℎ)、请求数为 𝑁𝑖 ( ℎ)、重试次数为 𝑟𝑖 ( ℎ)：

```
                                         Í                           Í                        Í
           1 Õ                             𝑖 𝜏raw,𝑖 ( ℎ)               𝑖 𝑁 𝑖 ( ℎ)                𝑟 𝑖 ( ℎ)
 𝑄 ( ℎ) =            𝑞𝑖 ( ℎ) , TPS( ℎ) =  Í              , RPS( ℎ) = Í            , RtPS( ℎ) = 𝑖
                                                                                              Í           . (18)
          |P | 𝑖 ∈ P                           𝑧
                                              𝑖 𝑖 ( ℎ )                  𝑧
                                                                        𝑖 𝑖 ( ℎ )               𝑖 𝑖 ( ℎ)
```

𝑧

当 𝑤 ≡ 1 时，等权原始 Token 收益比为 𝐺raw = 𝜂raw ( ℎ1 )/𝜂raw ( ℎ0 ) = TPS( ℎ0 )/TPS( ℎ1 )（𝛼u = 𝛼c = ，而式 (2) 中的 𝐺tok 则采用式 (3) 定义的加权成本 𝜏。质量指标对全部计划运行轮次取均值 𝛼o = 1） （执行失败计零分）；资源均值覆盖各对比实验组中用量记录完整的运行轮次（剔除裁判模型与模拟用户调用） 。置信区间采用 95% 任务簇自助法分位数区间 (Efron, 1979)。预先设定的非劣效裕度为 𝜀 = 0.05（5 pt；工具搜索阈值评测集上为 −3 pt），且绝不在事后逆向重构。

### B.3. 工具搜索评测设置（第 3.2 节）

主评测集、阈值评测集与窗口冻结评测集均在 MCP-Atlas 沙箱 (Bandi et al., 2026) 中使用同一 M4 检查点（1M 窗口、Anthropic 兼容 API、直接工具调用、禁用网页搜索），所有 M4 实验组并发执行，并由 M4 量规裁判模型评分（各核查点按 1/0.5/0 计分，≥ 0.5 判定通过；窗口冻结评测集采用精确文件匹配）。参数修复与窗口冻结两组实验将正式发版构建与紧邻该特性引入前的构建版本配对对比；其余实验组仅切换配置开关（内联上限 109 对比延迟加载上限 1）。加权成本采用 𝛼u = 1, 𝛼c = 0.2, 𝛼o = 4，基于 10,000 次任务级自助法重采样计算。主评测集剔除 2 项沙箱内无法获取比特币价格的任务后保留 40 项任务（跨 5 个轮次共 200 组配对；含 36 项全量 162 工具任务与 4 项中等工具池任务） ；全部 2,439 个 M4 会话均执行完毕，全部 2,295 个经裁判评分的会话均在首次尝试中获得有效判定。对于表 14，八个跨模型家族实验组（共 2,094 个计划会话，2,089 个到达终态：其中 M3.1-Flash 延迟加载两组分别完成 210 个中的 207 与 209 个 [196 组配对]，DeepSeek-V4.1-Flash-1017 延迟加载两组均完成全部 210 个 [200 组配对]，DeepSeek-V4.1-Flash-1017 参数修复两组分别完成 555 个中的 554 与 555 个 [554 组配对]，DeepSeek-V4.1-Flash-1017 窗口冻结两组均完成全部 72 个 [54 组工具变更配对与 18 组工具未变更配对]；1,945/1,945 均获有效 M4 裁判判定）均在 MiniMax Code 0.8.0 的 1M 上下文下基于 M3.1-Flash 与 DeepSeek-V4.1-Flash-1017 运行（高推理强度，128k 输出上限）；较早的 M3.1-Flash 阈值/参数修复/窗口冻结数据来自 512k 窗口开发轮次。

### B.4. 技能目录重放与 BEAM 记忆实验设置（第 3.4–3.5 节）

技能目录重放实验调用生产环境的本地配置构建器与窗口钩子对接桩模型服务端，在 61 项真实技能（17 项内置、44 项用户自定义；512k 窗口，每次变更运行 3 轮）及 25–2,000 项合成技能（128k 与 1M 窗口）上测试，按每 4 个 ASCII 字符折算 1 个估计 Token。记忆机制扫描实验在对 ∼20% 的参考量规进行人工审计后，基于 M3.1-Flash 在 BEAM 1M 量级子集 (Tavakoli et al., 2025) 的 8 段对话（144 个问题）上开展；脚本化助手重放从上方界定了缓存命中率上界，协调器实验组在重放后探测阶段切换检索工具开关，影子计费主请求成本覆盖 3 段对话，且不含后台压缩与空闲记忆抽取调用（第 3.5 节）。

### B.5. 基准评测队列与历史轮次

桌面操作与浏览器操作队列。 OSWorld 2.1 在同一 M4 检查点上计划运行 108 × 2 轮（步数上限 800 步，超时上限 16 h）：原始组与优化组的完成/失败轮次分别为 191/25 与 204/12，跨 93 项任务形成 175 组用量完整的最终轨迹配对（单次运行 Token 由 64.56M → 31.45M，降幅 −51%，95% CI [−57.9, −43.7]%，20,000 次任务级自助法抽样） 。WebArena Verified 在两组实验中均调度完成了全部 210 项困难子集任务且保留完整最终账本，分别通过 170 项与 174 项任务（+1.9 pp，95% CI [−2.4, 6.7]）。

PTC 历史 M3.1-Flash 轮次与汇总统计。表 18 记录了第 3.3 节引用的同构建版本 M3.1-Flash 程序化工具调用（PTC）评测结果（与 BEAM 及核心算子评测集一样整理自评测汇总记录；表 4 则基于单次运行明细记录进行 10,000 次任务簇配对自助法重采样）。

```
  基准评测集                          得分（0–100） 单次运行 Token (M)                 单次运行请求数
  内部编码基准集（150 项任务 × 3） 45.1 → 46.0                10.96 → 9.54 (−13%)     104.3 → 92.6 (−11%)
  GDPval（63 项任务 × 3）   70.5 → 69.2                12.55 → 8.18 (−35%)     101.8 → 70.1 (−31%)
```

![表 18，第 46 页](images/zh-p46.png)

表 18 | 固定 Harness 构建版本下基于 M3.1-Flash 的历史 PTC 关闭 → 开启对比轮次（得分覆盖全部 450 轮与 189 轮运行；资源均值覆盖配对完成的 448 轮与 114 轮首次尝试运行，不含验证器开销） 。

## C. 评测任务集

表 19 索引了未在表 12 中详列的各项评测任务集。

```
   任务集                规模                    来源                            使用章节
   内部编码基准集            150 项任务               内部构建                          §3.3
                      63 / 8 / 25 / 220 项   公开数据集 (Patwardhan             §3.3, §4.3, §4.4,
```

GDPval

```
                      任务                    et al., 2026)                 §6.2
   BEAM（1M 量级子                              改编自 BEAM (Tavakoli
                      8 段对话，144 题                                         §3.5
   集）                                       et al., 2025)
```

公开数据集 (El Hattami WA60 / WebArena

```
                      60 / 210 项任务          et al., 2025; Zhou et al.,    §3.6, §6.2
```

Verified 2024)

```
   OSWorld 2.1 / 诊断                         公开数据集 (Xie et al.,
                      108 / 24 项任务                                        §3.6, §6.2
   子集                                       2024; Yuan et al., 2026)
```

公开数据集 (BIRD Team, 2025; Chowdhury et al., 24 项任务（16 二值

```
   八组注意力评测集                                 2024; Merrill et al., 2026;   §4.3
```

+ 8 GDPval） Opsahl-Ong et al., 2026; Patwardhan et al., 2026)

```
   产品协调行为评测集          59 项任务                内部量规                          §4.4
```

协调器—工作节点配

```
                      111 项任务               9 个评测集组合（附录 F.2）              §4.4
```

对集文件编辑 / 检索算子

```
                      93 项 / 内部任务           内部构建                          §6.3
```

集

```
   230 任务基准集          230 项任务               精选自多个公开评测集                    §6.5
```

![表 19，第 46 页](images/zh-p46.png)

表 19 | 第 3–6 节所使用的评测任务集汇总。

### C.1. 工具搜索、感知留出集与 79 任务通用工作评测集

工具搜索评测集。包含 42 项任务的中英双语主评测集横跨 32 个 MCP-Atlas 服务端的七个任务组（162 项工具，含核心工具在内 ∼48k Token）；16 项任务的阈值评测集交叉覆盖七个嵌套工具池（25k–44k Token，≤ 64 项工具，111 条记录 × 5 轮） ；24 条记录的三轮窗口冻结评测集在第 2 轮与第 3 轮之间变更本地桩服务端；120 条查询的离线检索集则等比例划分中英文精确名称与关键词查询。感知层开发集与留出集划分。在 WebArena Verified（210 项任务）中，92 项任务与 WA60 共享任务模板，其余 118 项使用互不重叠的留出模板；在 OSWorld 2.1（108 项任务）中，24 项诊断任务参与了迭代调优，其余 84 项在筛选阶段严格留出。表 20 证实，两个留出子集上均同样实现了显著的请求数与 Token 缩减，且无统计学显著的得分下降。

```
子集划分                任务数     请求数比值             Token 比值            得分（差值）
```

浏览器操作，210 任务集（M3.1-Flash）

```
全部任务           210 0.54 [0.51, 0.58]          0.38 [0.34, 0.41]   170 → 166 (−1.9 [−7.1, 3.3])
共享 WA60 模板任      92 0.57 [0.52, 0.62]         0.41 [0.36, 0.47]   74 → 76 (+2.2 [−6.5, 10.9])
```

务

```
留出模板任务         118 0.53 [0.48, 0.58]          0.35 [0.31, 0.41]   96 → 90 (−5.1 [−11.0, 0.8])
```

桌面操作，OSWorld 2.1（M4，任务数 / 运行轮数）

```
全部任务           101 (189) 0.57 [0.51, 0.64]    0.51 [0.44, 0.58]   70.8 → 73.7 (+2.9 [−1.1, 7.3])
诊断子集             24 (45) 0.46 [0.37, 0.56]    0.36 [0.28, 0.47]   77.4 → 81.7 (+4.2 [−6.4, 15.8])
留出任务集           77 (144) 0.61 [0.53, 0.69]    0.56 [0.47, 0.65]   68.6 → 71.2 (+2.5 [−1.5, 7.0])
```

![表 20，第 47 页](images/zh-p47.png)

表 20 | 开发重叠子集与留出子集上优化组相对参考基线组的请求数与 Token 比值（< 1 表示节省资源）及 95% 任务簇自助法置信区间（涵盖 202 项用量完整的 M3.1-Flash 浏览器操作任务；189 轮具备完整逐请求记录的 M4 桌面操作运行，统计口径区别于附录 B.5 中的 175 组配对）。

79 任务通用工作评测协议。任务覆盖 11 类工作流家族与 9 类能力标签，任务目标、输入材料、交 Í 𝑖 付物契约及可执行脚本/量规二值检查项（𝑞𝑖 = 𝑚𝑗=1 𝑏𝑖 𝑗 /𝑚𝑖 ）均在 Agent 执行前锁定；评测脚本自身故障与 Agent 执行失败严格分离。表 13 中的基线快照记录于同一 M4 检查点（最高推理强度）上的 MiniMax Code 0.8.0。

## D. 实现细节

### D.1. 工具搜索与技能目录（第 3.2 节与第 3.4 节）

在直接调用轮次中，当用户级、项目级与插件级 MCP 工具数量 > 64 或估计 Schema Token 数超过 min(27,500, 0.15 × window) 时（在 PTC 轮次中阈值为 0.15 × window），系统将这些 MCP 工具整体转为延迟加载；原生核心工具保持内联，而内置按需工具始终保持延迟加载。MCP 工具列表/目录与 <available_skills> 均自每个压缩窗口首个已获响应的请求起冻结其字节序列，直至发生上下文压缩或模型/前缀变更触发窗口重建；窗口中途发生的工具或技能更新以累积式用户消息通知形式注入，并在同一窗口内取代早先的旧通知。在 <available_skills> 中，两项核心引导技能保留完整描述，所有已启用技能均列出名称，其余完整描述（单条 ≤ 1,024 字符）按 30 天半衰期使用得分优先级依次填充 min(2% of window, 5,000) Token 的预算空间。

### D.2. 八款 Harness 评测配置（第 6.5 节）

表 15 中的全部八款 Harness 共享同一 M4 检查点、230 任务规范、任务超时阈值、冻结验证器以及 250 并发的调度器配置。上下文窗口为 1M Token（pi 在客户端侧声明为 1.5M）；输出上限为 128k（Codex 未设上限） 。Claude Code 将子 Agent 绑定至 M4；DeepSeek Harness、MiniMax Code、 Hermes、OpenCode 与 Codex 默认继承父会话的 M4 模型；oh-my-pi 按角色路由；pi 则通过扩展机制运行。各系统配置的压缩触发阈值分别为：800k（DeepSeek Harness） 、850k–872k（oh-my-pi） 、 828.4k（MiniMax Code、Hermes） 、872k（OpenCode、Codex 及 Claude Code 覆盖配置） ，pi 则采用溢出重试压缩机制。候选 Token 汇总了每款 Harness 在所有任务尝试中由 M4 网关统计的未缓存输入、缓存读取与输出总量（不含裁判模型及非 M4 辅助模型）。第 6.5 节中的得分差值 Δ𝑄 报告基于 230 项任务进行 10,000 次任务簇配对自助法重采样所得的 95% 分位数置信区间；快照采集时刻，MiniMax Code 与 pi 各有 1 项末尾任务仍在运行（已完成 229/230；待两者全部完成后，完整的 230 任务最终得分分别为 57.75% 与 53.99%，此时相对 Claude Code 的差值为 Δ𝑄 = −0.43 pt [−3.47, +2.61]）。

```
观测模式            指令长度        𝑊 /120    通过率变化 Δ (pp)               原始 Token 比值                𝜂raw 收益比
完整（Full）    长（Long）             98              参考基线                     1.000                1.000
紧凑（Compact） 长（Long）             98    +0.00 [−5.00, 5.00] 0.730 [0.644, 0.830] 1.371 [1.179, 1.595]
完整（Full）    短（Short）            95    −2.50 [−8.33, 3.33] 0.815 [0.643, 1.020] 1.189 [0.942, 1.495]
紧凑（Compact） 短（Short）           100    +1.67 [−3.33, 6.67] 0.597 [0.514, 0.674] 1.710 [1.459, 2.046]
```

![表 21，第 48 页](images/zh-p48.png)

表 21 | 同一 M4 检查点上的 WA60 2 × 2 浏览器感知双因素消融实验（每组 120 轮运行，报告 95% 任务级自助法置信区间）。

```
度量指标                      完整组        无批处理 无自动反馈                   无批处理 / 完整           无自动反馈 / 完整
平台二值通过数（满分             27 / 0.789 23 / 0.784    27 / 0.814            −4 [−10, 2]              0 [−4, 4]
```

48）/ 部分得分

```
模型请求数 𝑁                    8,204       12,410       9,155 1.513 [1.320, 1.738] 1.116 [1.018, 1.235]
原始 Token 总量 (M)         1,455.54     2,249.98    1,685.43 1.546 [1.298, 1.888] 1.158 [1.018, 1.344]
𝜂raw （每 109 Token 的        18.55        10.22       16.02 0.551 [0.403, 0.726] 0.864 [0.674, 1.098]
```

𝑊）

![表 22，第 48 页](images/zh-p48.png)

表 22 | 同一 M4 检查点上的 24 任务桌面操作消融实验（每组 48 轮运行；二值通过数差值与资源比值均附 95% 置信区间）。

```
浏览器操作，相对完整/长指令组的比值（每组 120 轮）                                         紧凑/长指令                 紧凑/短指令
模型请求数 𝑁                                                      1.010 [0.941, 1.079]   0.932 [0.854, 1.008]
单次请求平均输入 𝐿¯                                                  0.722 [0.671, 0.786]   0.640 [0.592, 0.679]
inspect 累计输出字符数                                              0.179 [0.149, 0.215]   0.104 [0.084, 0.126]
浏览器结果累计总字符数                                                  0.385 [0.338, 0.438]   0.365 [0.320, 0.414]
桌面操作，相对完整组的比值（19 项轨迹完整任务）                                               无批处理                 无自动反馈
单次模型请求执行的 GUI 动作数                                            0.527 [0.460, 0.595]   0.998 [0.846, 1.151]
单位 GUI 动作触发的 app_state 读取数                                   3.154 [2.519, 4.156]   2.004 [1.459, 2.817]
显式图像请求数                                                      0.850 [0.743, 0.998]   1.274 [1.067, 1.537]
```

![表 23，第 48 页](images/zh-p48.png)

表 23 | 机制层指标比值及 95% 任务簇自助法置信区间。

## E. 感知层实验细节

### E.1. 冻结构建版本消融表、机制指标与跨模型家族轮次

两组消融实验均基于同一冻结构建版本，在同一 M4 检查点上以最高推理强度运行所有实验组，且关闭 PTC（10,000 次任务簇自助法抽样，随机种子 20261112；各项比值均覆盖含失败轮次在内的全部运行） 。在 WA60 评测集上（每组 60 × 2 轮；表 21） ，从完整/长指令（Full/Long）切换为紧凑/长指令（Compact/Long）可在通过轮数完全一致（98/120）的前提下将原始 Token 压缩至 0.730×，而。在 24 任务桌面操作诊断紧凑/短指令（Compact/Short）进一步压缩至 0.597×（通过 100/120 轮）集上（每组 24 × 2 轮；完整组与无自动反馈组包含 39 项工具，无批处理组移除 computer_batch 后包含 38 项工具；表 22） ，移除批处理会使请求数膨胀 51.3%、原始 Token 膨胀 54.6%，而移除动作后语义差分反馈则会使请求数增加 11.6%、Token 增加 15.8%。表 23 印证了底层的机制迁移：紧凑浏览器观测将单次 inspect 调用输出从 40.5k 字符缩减至 4.2k 字符（0.104×），并将 inspect 累计输出字符数降至 0.179×（配合短指令降至 0.104×）；而移除桌面操作批处理则会使单次请求的 GUI 动作数减半（0.527×），并使单位动作触发的显式 app_state 读取次数增加至三倍以上（3.154×）。表 24 记录了支撑表 14 中 M3.1-Flash 与 M4 浏览器实验项的 WA60 历史开发轮次（第 7 轮与第 8 轮中浏览器程序组相对完整观测组的累计 Token 比值分别为 0.285 与 0.302）。对于表 14 的

```
           轮次     模型           完整观测       紧凑观测       浏览器程序        紧凑 / 完整 Token 比值
           5/6    M3.1-Flash    47 / 50    51 / 44      50 / 51           0.650 / 0.841
           7      M3.1-Flash         50         49           51                   0.602
           8      M4                 49         50           49                   0.641
```

![表 24，第 49 页](images/zh-p49.png)

表 24 | WA60 开发轮次（满分 60 项任务的通过数；第 7–8 轮提供了表 14 中 M3.1-Flash 与 M4 的浏览器 𝐺raw 单元格数据）。

```
 实验配置                               𝑁     未缓存输入 𝑈          缓存读取 𝑅          输出 𝑂     原始 Token 总计
 浏览器：完整/长指令                      3,985      8,658,012    325,216,888    1,141,186     335,016,086
```

（Full/Long）

```
 浏览器：紧凑/长指令                      4,023      4,732,656    238,547,148    1,115,568     244,395,372
```

（Compact/Long）

```
 浏览器：完整/短指令                      3,593      8,903,804    263,106,128    1,015,549     273,025,481
```

（Full/Short）

```
 浏览器：紧凑/短指令                      3,713      4,404,554    194,527,760     944,641      199,876,955
```

（Compact/Short）

```
 浏览器：完整观测                        3,407      8,139,754    239,883,904     981,667      249,005,325
```

（DeepSeek-V4.1-Flash-1017）

```
 浏览器：紧凑观测                        3,401      4,599,140    167,224,820     948,418      172,772,378
```

（DeepSeek-V4.1-Flash-1017）

```
 浏览器：浏览器程序                       2,119      4,861,382    100,472,576     984,478      106,318,436
```

（DeepSeek-V4.1-Flash-1017）

```
 桌面操作：完整组（Full）       8,204                25,435,356   1,425,700,616   4,406,713    1,455,542,685
 桌面操作：无批处理（No batch） 12,410                22,418,518   2,223,464,764   4,096,406    2,249,979,688
 桌面操作：无自动反馈（No        9,155                23,375,114   1,657,702,040   4,356,282    1,685,433,436
```

auto-feedback）

![表 25，第 49 页](images/zh-p49.png)

表 25 | 感知层实验在 M4 与 DeepSeek-V4.1-Flash-1017 上的精确累计 Token 账本（包含失败/超时轮次；已剔除验证器调用）。

DeepSeek-V4.1-Flash-1017 列，在 MiniMax Code 0.8.0 中执行的配对 60 × 2 轮 WA60 运行（全部 360 轮均正常完成）分别通过 100/120 轮（完整单步基线） 、96/120 轮（紧凑单步；−3.3 pt，95% CI [−9.2, 1.7]；原始 Token 比值 0.694 [0.596, 0.805]，请求数比值 0.998，𝐺raw = 1.38 [1.17, 1.64]）以及 101/120 轮（紧凑 + 浏览器程序；+0.8 pt [−5.0, 6.7]；原始 Token 比值 0.427 [0.362, 0.507]，请求数比值 0.622，𝐺raw = 2.37 [1.94, 2.89]）。

### E.2. 精确 Token 汇总账本

表 25 报告了 WA60 M4 双因素实验、WA60 DeepSeek-V4.1-Flash-1017 跨模型家族评测以及 24 任务 M4 桌面消融实验在全部计划运行轮次上的精确累计请求数与分项 Token 组成（𝑈 ：未缓存输入， 𝑅：缓存读取，𝑂：输出；缓存写入计数为零；占比 < 0.01% 的验证器调用已剔除） 。

## F. 注意力敏感性分析、参考速率与配对协议

### F.1. 敏感性网格、参考速率与日志记录字段（第 4.2–4.3 节）

表 26 在包含 45 种组合的会话切换敏感性网格（𝜈𝑟 ∈ {200, 300, 500} tok/min × 𝜈𝑤 ∈ {20, 30, 60} tok/min × 𝑟¯ ∈ {0, 5, 15, 30, 60} s，即式 (14) 中的 0–1 min）上，对表 9 中的全部 10 组预设成对比较进行了评估。在 𝐾 = 3 与 𝐾 = 5 下，每一组核心协调器（Bunny）对比（G5/G2、G6/G4、G7/G4、

G7/G6）在全部 45 种参数设置下的比值均严格低于 1.0；六个 Bunny 实验单元中有五个的非阅读开销为 0.00 min（ 𝐾 = 5 时的 G5 为 3.60 min） ，而单任务对照组则为 8.03–16.83 min。表 27 与表 28 记录了支撑式 (14) 的人因工程学文献速率与运行日志精确统计字段。

```
   𝐾    对照组 → 候选组                 算例 A 下 会话切换敏感性     Δ𝑊   GDPval                  𝐺att − 1   方向是否
                                   𝐴 比值   范围（45 点） （满分 16） Δ𝑄                       (%)       稳健？
   3    G2 → G5（Flash Bunny）        0.352    0.131–0.386       −1       −0.0129   +164.2      是（< 1）
   3    G4 → G6（M4 Bunny）           0.803    0.328–0.869       −1       −0.0767   +15.7       是（< 1）
   3    G4 → G7（Flash+M4 Bunny）     0.600    0.245–0.649        0       −0.0191   +66.7       是（< 1）
   3    G6 → G7（混合对比纯 M4）           0.747    0.747–0.747       +1       +0.0576   +44.1       是（< 1）
   3    G3 → G8（M4 批处理）             2.055    0.958–2.191       0        −0.0314   −51.3      否（跨越 1）
   5    G2 → G5（Flash Bunny）        0.316    0.137–0.363       −1       −0.0270   +193.5     是（< 1）
   5    G4 → G6（M4 Bunny）           0.667    0.350–0.700       −2       −0.0197   +29.9      是（< 1）
   5    G4 → G7（Flash+M4 Bunny）     0.509    0.267–0.535       −2       −0.0293   +70.3      是（< 1）
   5    G6 → G7（混合对比纯 M4）           0.763    0.763–0.763        0       −0.0096   +31.0      是（< 1）
   5    G3 → G8（M4 批处理）             0.364    0.228–0.378       −2       −0.0081   +137.8     是（< 1）
```

![表 26，第 50 页](images/zh-p50.png)

表 26 | 𝐾 = 3 与 𝐾 = 5 下的成对注意力比值（ 𝐴cand / 𝐴ctrl ，< 1 表示候选组更优）及 45 组合敏感性区间。

```
 行为类别                 模型项           算例 A 取值 [网格 / 文献范围]         文献依据
                                   300 tok/min [200–500；        成人非虚构文本默读元分析（238 wpm）
```

阅读结果 / 交付产物 𝐴read,𝑖

```
                                   175–300 wpm]                 (Brysbaert, 2019)
```

168,960 名用户抄写打字均值 52 30 tok/min [20–60；15–35

```
 构思并撰写指令              𝐴write,𝑖                                  wpm (Dhakal et al., 2018)；自主构思取击键
```

wpm] 速率之半实验室任务恢复延迟 (Altmann and Trafton, 5 s（1/12 min）[0–60 s；文献

```
 会话回访切换               𝐴recap                                    2004) 至 IDE 编程任务恢复耗时 (Parnin and
```

3.8 s–5 min] Rugaber, 2011)

![表 27，第 50 页](images/zh-p50.png)

表 27 | 支撑算例 A 与 45 点敏感性网格的人因文献参考速率。

```
       模型项           统计内容                                  日志来源 / 评分器
```

首次展示的可见文本 + 4 份文件配额用户侧会话线程与观察者日志，tiktoken

```
                          （按哈希去重）   ；初始提示词之后的后续
       𝐴read,𝑖 , 𝐴write,𝑖                                  0.12.0（o200k_base）
```

用户追问消息会话回访切换次数 × 𝑟¯（遍历 45 点网

```
       𝐴recap                                              模拟用户观察日志
```

格；Bunny 与批处理模式下 𝑂rec = 0）

```
                           二值通过数（满分 16）   ；确定性
```

原生评分器、Python GDPval 评分脚本及服务

```
       𝑊, 𝑄, 𝜏raw          GDPval 均值（8 项任务）；全部 24 项
```

商用量日志（0 缺失调用）任务的等权求解侧 Token

![表 28，第 50 页](images/zh-p50.png)

表 28 | 八组注意力评测中运行日志记录字段与模型各项的映射关系。

### F.2. 协调器—工作节点配对协议（第 4.4 节）

```
包含 111 项任务的评测集覆盖 DeepSWE（25）                    、GDPval（25）    、DRACO（14）  、BrowseComp（14）   、
𝜋-Bench（14）  、Terminal-Bench 2.1（10）   、ProgramBench（5）      、GAIA2（3）与 Async（1）(Datacurve,
```

2026; Merrill et al., 2026; Patwardhan et al., 2026; Wei et al., 2025)，在 MiniMax Code 0.8.0 中基于同一 M4 检查点、M3.1-Flash 与 DeepSeek-V4.1-Flash-1017 按每项任务计划运行 4 轮、等任务权重进行评估（执行失败计零分，平台自身故障剔除：每组在 444 个总任务轮次中保留 434–442 个有效任务轮次；完整用量资源均值剔除模拟用户与评分器调用）。单轮 Bunny 运行将协调器 send_to_user 投递的内容投影至基准评分器，唯角色反转对照组与“DeepSeek + DeepSeek”配对

组保留原始运行结果。后者尚未补跑 BrowseComp 交付提取重评测，因此其报告的 𝑄 = 0.6582 与图中其他配对组尚未完全统一口径；评测全程不施加任何离线子串匹配投影或估计偏差修正。行为量规抽取自动忽略投影标记。行为量规研究采用包含 69 次评测的跨厂商工作节点队列（在 M4 Medium + DeepSeek-V4.1-Flash-1017 High 上得分为 73.9，而在图 21 的 68 次评测三协调器交集上为 73.2）以及包含 69 次评测的自研 M3.1-Flash 队列；两个队列的 65 次评测共同交集在所有实验组上的差异均在 1.3 分以内（角色反转组使用了独立的 M4 裁判端点）。
