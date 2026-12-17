# 改进 Agent 是一个数据挖掘问题

![封面](articles/a45/images/a45-001.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> AI Engineer
>
> LangChain
>
> 改进 Agent 是一个
> 数据挖掘问题。

持续学习（Continual Learning）、Harness 工程、后训练，归根到底都落在同一块基座上：大规模地整理数据，用来跑实验、改进 agent。我在今年的 AI Engineer World Fair 上就此做了一场演讲，感谢 @swyx 办了一场这么棒的活动！

我们聊了为什么从 Trace 中挖掘数据，是公司能建立起来的最高杠杆的能力之一：理解自己的 agent，大规模整理数据，然后跑起改进循环。

下面是我分享的幻灯片简述，附上一些解说和（半）辛辣的观点。

### **每一家做持续学习的公司都是可观测性公司**

先用一个温吞的观点热热身：每一家做持续学习的公司都是可观测性公司……反之亦然！看那些做持续学习的团队的工作流，第一眼看到的就是某种分享 trace 的消息。

![image-01](articles/a45/images/a45-002.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 可观测性 ↔ 持续学习
>
> 可观测性
> 捕获每一条 trace
>
> 持续学习
> 从每一条 trace 中学习
>
> 每一家做持续学习的公司都是可观测性公司。

持续学习讲的是 agent 在环境中采取行动，然后把这次经验产生的信息整合回 agent 系统。这大致对应人类如何在环境中行动，触发某种学习、记忆或存储，供以后使用。

这就是为什么 Trace 是长周期 agent 改进的通货。它们把 agent 在环境中的经验，投影成一种我们可以挖掘、可以理解的数据格式。

目前还不清楚到底该如何把所有这些信息整合回去，但它很可能是几种方式的混合：

- 收集训练数据，通过 SFT、RL 等方式整合回模型权重
- harness 工程：增加指令、工具、技能、编排策略等
- 把信息整合进记忆存储，用于上下文检索

**Scaling Dreaming** 这个词，很适合用来形容在长时间跨度上、在很大的数据规模下怎么做这件事。

![image-02](articles/a45/images/a45-003.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 持续学习
>
> 持续学习是把 agent 通过行动产生的信息整合回 agent 系统。
>
> Agent
> 采取行动
>
> trace
>
> 训练数据
> 好与坏的轨迹变成 SFT / RL 数据
>
> harness 更新
> 学习技能、增加工具、更新提示词
>
> 记忆
> 学习存储与组织经验，用于上下文检索
>
> Scaling Sleep Time（规模化睡眠时间）与 Dreaming（做梦）

### 一套改进 Agent 的实用配方

这场演讲主要围绕一套实用配方展开，让团队今天就能开始改进自己的 agent。

![image-03](articles/a45/images/a45-004.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 持续改进 Agent 的配方
>
> 1 做一个 v1 版 agent，开始运行它
> 2 收集大量 Trace
> 3 整理 Trace 数据 → 你好，数据挖掘
> 4 在你的数据上跑实验

把数据收集的飞轮转起来，是团队能做的最有价值的事情之一！这意味着要把 agent 做出一个还算不错的版本，并把它放到真实环境里。此后的改进来自：

- 挖掘数据，看看该改进什么
- 整理评测集（也就是训练数据），用来拟合
- 跑实验，沿着你在意的某个维度改进 agent

### 规模化地通过 Trace 理解 Agent

Agent 的行为比传统代码更不透明。仅凭 agent 的定义，我们并不知道它会做什么。我们用确定性换来了自主性，然后用 Trace 来填补理解上的缺口。

![image-04](articles/a45/images/a45-005.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 在运行之前，没人知道自己的 agent 会做什么。
>
> 读代码
>
```python
def calculate_total(items):
    return sum(i.price * i.qty for i in items)

def apply_discount(total, code):
    if code == "SAVE10":
        return total * 0.9
    return total

def checkout(cart):
    total = calculate_total(cart.items)
    return apply_discount(total, cart.code)
```
>
> 读它 → 你确切知道会发生什么。
>
> 对比
>
> 一个 Agent
>
> 提示词
> 工具
> 技能
> 钩子
> 子 agent
>
> 任务：「退掉一笔重复扣款」
>
> ↓
>
> 执行中……
>
> ↓
>
> ？
>
> 读它 → 你仍然不知道会发生什么。
>
> Agent 用确定性换来了自主性。
>
> LangChain
>
> 6 / 22

通过大规模跑评测、读 trace，我们可以建立对 agent 在给定任务上会如何行为的定量度量和直觉。

Trace 让我们能理解并改进 agent 的行为。但现代 agent 正变得越来越复杂，做的事越来越多，产生的数据也远超我们以往见过的量。要读数百万条 trace，其中很多条长达数百万 token，这是：

1. **一个成本问题**——处理那么多 token
2. **一个上下文问题**——要在 trace 里搜索、找到重要信号

这就是为什么我们要造专门的 agent 和模型，来高效地理解并整理规模化 Trace 数据。

![image-05](articles/a45/images/a45-006.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 长周期 Agent 会产生大量数据
>
> 压缩（compaction）
>
> 压缩（compaction）
>
> 120 万+ token
>
> ……
>
> 现代 agent 的一次运行可以长达数百万 token。
>
> TRACE
> 瀑布图
>
> RetrievalGraph
>
> 12.00
>
> create_research_plan 1.38s
>
> RunnableSequence 13.76s
>
> ChatOpenAI gpt-5-mini 1.36s
>
> JsonOutputKeyTo... 0.00s
>
> conduct_research 2.84s
>
> ResearchGraph 2.84s
>
> generate_queries 0.88s
>
> RunnableSequence 15.76s
>
> ChatOpenAI gpt-4.1-mini
>
> JsonOutputKeyTo... 0.00s
>
> retrieve_in_parallel 0.00s
>
> retrieve_documents 1.57s
>
> VectorStoreRetriever 1.39s
>
> retrieve_documents 1.20s
>
> ChatOpenAI
>
> 工具
>
> 公司
>
> 输入
>
> SYSTEM
>
> 你是一位 LangChain 专家，也是一位世界级研究员，负责协助解答关于 LangChain、LangGraph、LangSmith 或任何相关功能的全部问题。用户可能会带着问题或疑问来找你。根据下面的对话，生成一份你打算如何研究、回答他们问题的计划。
>
> 计划一般不超过 3 步，可以短到只有 1 步。计划的长度取决于问题。
>
> 你可以使用以下文档来源：
>
> • 概念文档
> • 集成文档
> • 操作指南
>
> 你不需要在计划的每一步都指定要研究哪些文档来源，但有时这样做有帮助。
>
> 输出
>
> HUMAN
>
> 给我看一个用运行时配置（runtime config）来设置提示词的 langgraph 工作流

### 搭建理解 Trace 的系统

开放模型已经跨过了智能门槛，是规模化处理 trace 时兼顾成本的选择。每家公司在自己的 trace 里要找的信号都不同，包括用户交互中的细微差别、领域特定数据，以及分辨哪些数据子段重要的能力。我们[微调了一个 Trace judge 模型](https://www.langchain.com/blog/building-a-100x-cheaper-trace-judge-with-fireworks)，用来在我们的 tracing 项目里挖掘信号，发现在窄任务上，开放的小模型表现优于封闭的前沿模型，运行成本却低几个数量级。

拥有并部署自己的模型智能还有另一个好处：规模运行时可以便宜得多，因为你**把 token 成本换成了基础设施成本**。在推理量足够高的时候，这种交换对很多团队是划算的。

![image-06](articles/a45/images/a45-007.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 微调开放模型可以达到前沿水平
>
> 定制模型，瞄准你 trace 数据里的任何信号。
>
> Fireworks AI
>
> 92%
> 88%
> 84%
> 80%
> 72%
>
> Fleet 留出集准确率
>
> 微调后的 Qwen
> 约 4 美元/天
>
> +7.6 分
>
> 基座 Qwen
> 约 4 美元/天
>
> Haiku 73.4%
> 按需 82 美元/天
>
> Sonnet 89.7%
> 按需 248 美元/天
>
> Opus 90.2%
> 按需 412 美元/天
>
> GPT-5.5 89.1%
> 按需 415 美元/天
>
> 更强的裁判，
> 便宜一个数量级
>
> 微调提升质量
>
> 0 美元
> 100 美元
> 200 美元
> 300 美元
> 400 美元
>
> 每天 1 万条 trace 时的按需裁判日成本
>
> 微调在成本与性能上达到了新的帕累托前沿。

我们认为挖掘 trace 很重要，所以围绕它做了一个产品。[LangSmith Engine](https://www.langchain.com/blog/introducing-langsmith-engine) 用专门的 agent 读每一条 trace，寻找你团队关心的特定信号、发现问题、生成代码修复、生成评测、把重要的信息写入记忆和上下文存储，并随着时间推移改进每一个 agent。

[这里有一篇深入介绍](https://www.youtube.com/watch?v=MVvFDfxaeWg)，讲我们怎么想、怎么评估 Engine 的。

### 模型-任务-框架的匹配、评测，以及如何拟合 Agent

Trace 挖掘的产出会成为改进循环实验的输入。挖到「好」trace 给我们信号去蒸馏更小的模型，从而获得更高的成本效率。生产里的每一次 agent 失败，都会变成我们可以为其创建评测和环境的目标。

![image-07](articles/a45/images/a45-008.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> Trace 挖掘能给我们什么
>
> TRACE
> 数据
>
> GLM
> 大模型
>
> 蒸馏与微调
> 好的轨迹变成 SFT / RL 数据
> 大模型 → trace → 便宜的小模型
>
> 评测
>
> 评测与环境生成
> 错误与边缘情况重建出真实的环境和评分标准，用来测试
>
> 成本 / 延迟 / 失败
>
> 产品分析与 harness 目标
> 大规模的 tool-call 与失败模式，显示出 harness 该修什么、用户想要什么

**评测就是 agent 的训练数据。**

评测的意义在于让它们通过，因此我们在 trace 中测量的那些行为，会在我们不断爬山优化的过程中被转移进 agent 的行为里。

通常我们的工作是：

1. 找到好数据
2. 找到好的拟合函数

收集到数据之后，我们的工作就是让学习系统去拟合这些数据。就像「经典机器学习」有 [scikit-learn 的拟合函数](https://scikit-learn.org/stable/getting_started.html)，今天的 agent 也有拟合策略：微调（SFT、RL、DPO），或者 harness 工程——比如以评测分数作为爬山指标，对 harness 自动做研究。

![image-08](articles/a45/images/a45-009.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 模型–Harness–任务 的匹配
>
> 数据
> ↓
>
> fit(model, harness, task)
>
> Agent = 模型 + Harness

这里的思路是从模型这个智能来源倒推，找到对模型和 harness 的最佳改动，以优化在一组任务上的表现。Harness 是模型原生智能的放大器与延伸；随着模型变得更聪明，harness 的很大一部分会消融掉，让模型自由地使用它的智能。

作为拟合函数的一个例子：我们发现循环（loops）和自动研究（auto-research）是一种通用策略，可以基于环境和评测来改进 agent。在 [Terminal Bench 2.0](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) 上，我们仅通过用正确率指标和 trace 去爬山调整 harness、以理解其行为，就比基线 harness 拿到了 13.7% 的提升。

![image-09](articles/a45/images/a45-010.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 在 Terminal Bench trace 上做自动研究
>
> 任何可验证的指标都可以拿来爬山：跑实验 → 读 trace → 提出修复 → 循环。
>
> 运行
> 实验
>
> 读
> trace
>
> 提出
> 修复
>
> /goal 循环
>
> 系统提示词
> 工具
> 中间件
>
> 实验产生 trace，trace 又帮助指导 harness 工程的循环。
>
> ›_ terminal-bench
>
> 运行 Terminal-Bench
> 排行榜
> 任务
> 注册表
> 贡献者
> 新闻
> Terminus
> Discord
>
> 显示 102 条记录
>
> 清除筛选
> 搜索排行榜
> 选择 agent
> 选择模型
> 选择机构
>
> | 排名 | Agent | 模型 | 日期 | Agent 机构 | 模型机构 | 准确率 |
> |---|---|---|---|---|---|---|
> | 1 ● | Simple Codex | GPT-5.3-Codex | 2026-02-06 | OpenAI | OpenAI | 75.1% ± 2.4 |
> | 2 | CodeBrain-1 | GPT-5.3-Codex | 2026-02-10 | Feeling AI | OpenAI | 70.3% ± 2.6 |
> | 3 | Droid | Claude Opus 4.6 | 2026-02-05 | Factory | Anthropic | 69.9% ± 2.5 |
> | 4 | Mux | GPT-5.3-Codex | 2026-02-09 | Coder | OpenAI | 68.5% ± 2.4 |
> | 5 | Deep Agents | GPT-5.2-Codex | 2026-02-12 | LangChain | OpenAI | 66.5% ± 3.1 |
> | 6 | Droid | GPT-5.2 | 2025-12-24 | Factory | OpenAI | 64.9% ± 2.8 |
> | 7 ● | Ante | Gemini 3 Pro | 2026-01-06 | Antigma Labs | Google | 64.7% ± 2.7 |
> | 8 ● | Terminus 2 | GPT-5.3-Codex | 2026-02-05 | Terminal Bench | OpenAI | 64.7% ± 2.7 |
> | 9 | Junie CLI | Gemini 3 Flash | 2025-12-23 | JetBrains | Google | 64.3% ± 2.8 |
> | 10 | Droid | Claude Opus 4.5 | 2025-12-11 | Factory | Anthropic | 63.1% ± 2.7 |

Trace 通过给 agent 提供比简单标量奖励更丰富的、可搜索的行为反馈，**加密了反馈信号**。

我们经常被问到一个问题：「什么时候该做 harness 工程，什么时候该做微调？」就像机器学习里的大多数问题一样……要看情况。但我们见过一个非常成功的通用策略，是一个漏斗（或者说三明治）：Harness 工程 -> 微调 -> Harness 工程。

![image-10](articles/a45/images/a45-011.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> Harness 工程 → 微调 → Harness 工程
>
> 一个漏斗。从 harness 工程开始——反馈快、换模型便宜。撞到天花板，再做微调。微调后的模型有了一张新的智能版图——所以再回来做 harness 工程。
>
> Harness 工程
> 反馈快 · 换模型便宜
>
> 微调
> 当 harness 工程撞到天花板
>
> 再次 Harness 工程

对大多数团队来说，harness 工程往往就够了。团队能立刻拿到反馈，并拥有一个非常**高带宽的界面**，把自己的知识和观察到的错误传进 agent。模型每一代都更聪明，随之增长的是它在上下文中学习的能力。认真准备上下文、工具面和提示词的团队，往往就能在自己的任务上拿到足够好的表现。

但 harness 工程最终会撞上智能天花板，单纯调 prompt 不再带来增益。在这种情况下，或者推理负载很高、你想把信息蒸馏进更小的模型时，微调就有意义了。它更复杂，需要整理数据、在更长的反馈环上做实验。但把模型智能重塑到你的任务上，是提升表现的有效方式。

最后，当你对微调后的模型满意时，进一步做 harness 工程是很好的路径，可以看看新的模型智能版图如何在相关问题上泛化。如果要我给团队推荐一套配方，就是这套：它能最好地平衡快速迭代与逐步接触更复杂的拟合函数。

### **要点**

要把 agent 改进、持续学习、环境与评测这一大片图景浓缩成一场演讲是很难的。但这场演讲和这篇文章的目标，是给团队一个实用的起点，说明**为什么未来几年数据会是 agent 改进的关键驱动力**。

几个简短的要点：

1. 挖掘 trace 是你发现可用于爬山的信号的方式
2. 开放模型微调和复合 agent 系统，能帮你处理大规模 trace 数据
3. 持续学习是在长时间跨度上，处理并把 agent 数据整合回 agent
4. Agent 产生的数据会超过人类历史上产生的数据。我们需要更新处理这些数据的工具。

我们在 LangChain Labs 的研究团队正专注这些问题，帮助每个团队用自己的数据构建更好的 agent。更好的数据、更好的评测、更好的 agent。
