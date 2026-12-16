> 原作见[原文](https://arxiv.org/abs/2504.15228)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07 补译回填，非 2026-04 原始归档。

# A Self-Improving Coding Agent（自改进编码 Agent）

**作者：** Maxime Robeyns（布里斯托大学，maxime@igent.ai）、Martin Szummer（iGent AI，szummer@igent.ai）、Laurence Aitchison（布里斯托大学，laurence.aitchison@bristol.ac.uk）

**Preprint. arXiv:2504.15228v2 [cs.AI]，2025 年 5 月 16 日**

**代码仓库：** https://github.com/MaximeRobeyns/self_improving_coding_agent

---

## 摘要

大语言模型（LLM）的最新进展推动了将 LLM Agent 部署到现实世界执行任务的研究热情。LLM 通常被部署在 Agent 系统中：即编排 LLM 调用并为它们提供工具的代码。本文证明，一个配备了基础编码工具的 Agent 系统，可以自主编辑自身代码，从而在基准测试任务上提升性能。在 SWE-Bench Verified 的随机子集上，性能从 17% 提升到 53%，在 LiveCodeBench 以及合成的 Agent 基准测试上也有额外提升。本文的工作代表了 Agent 系统自动化、开放式设计的进步，并展示了一种由 LLM 反思和代码更新驱动的、数据高效的、非梯度学习机制。

---

## 1 引言

LLM 近年在多个领域和任务上取得了显著进展 [2, 14, 29]。然而，要将 LLM 投入实际应用，必须用代码封装它们以编排调用流程，并暴露允许模型采取行动的工具。这些能采取行动的 LLM 被称为 Agent，而包含它们的整体系统称为 Agent 系统。

这些 Agent 系统通过组合提示策略和整合不同 LLM 输出的方法，在基准测试上通常比"原始" LLM 表现出显著的性能提升 [43, 46, 5]。早期例子包括 best-of-N 采样和思维链（Chain-of-Thought）等简单提示策略 [20]。更复杂的方案也在引导模型行为和提升性能方面取得了成功，例如 STaR [45]、Tree of Thoughts [42]、Graph of Thoughts [3]、LLM Debate [10]、迭代自我精炼（Iterative Self-Refinement）[23]、Expert Prompting [22] 等。Schulhoff 等人 [34] 的综合调查展示了迄今为止大量人工创建的策略。

近期编码 Agent 的改进引出了一个问题：这些 Agent 能否自主修改和改进自身代码，在不依赖人工设计和实现的情况下发现新的提示方案或工具？本文认为，这种完全自引用的 meta-agent 编程在今天是可行的，并为手工编排器的试错方法提供了一种可靠的替代方案——后者可能只能探索解空间的一小部分。近期关于 Agent 系统自动设计（Automated Design of Agentic Systems, ADAS）[16] 的工作使用 meta-agent 来优化 Agent 实现。然而，Hu 等人 [16] 的方法并非自改进的：其中存在两个独立的 Agent——执行任务的 target-agent 和改进 target-agent 的 meta-agent。自改进系统的动机在于，编码能力的提升可以在后续改进步骤中被利用，从而有望产生复合效应。

**本文贡献：**

- 一个自改进编码 Agent（SICA），消除了 meta-agent 和 target-agent 的区分，能够编辑自身代码库，在成本、速度和基准性能方面进行自我改进。
- 实证证据表明自引用 Agent 能有效改进自身实现；在 SWE-Bench Verified 的随机子集上性能从 17% 提升到 53%，同时考虑了安全约束和资源效率。
- 开源 SICA 实现，使用标准 Python 编写，不依赖领域特定语言，为构建新的 SICA 系统以及寻求在工具使用等 Agent 任务上后训练 LLM 的研究提供了参考 Agent 框架。

代码已在 https://github.com/MaximeRobeyns/self_improving_coding_agent 开源。

图 1 展示了 Meta Agent Loop（元 Agent 循环）：Agent 从支持初始自改进所需的最小代码开始，然后依次进行基准测试和元改进。每次迭代中，Agent 从之前的最佳版本出发，在多个基准上评估性能，然后运行 meta-improvement 步骤生成下一代 Agent。


![图 1](articles/a39/images/a39-001.png)


---

## 2 相关工作

开发和优化 Agent 系统的传统方法是手动设计 Agent 架构和提示技术。知名例子包括思维链提示 [39]、自我精炼 [23] 和自我反思 [37]（用于改进推理）、工具使用框架 [33]，以及各种组合式 Agent 系统 [38, 1]。虽然这些手工方法取得了不错的结果，但需要大量人力，且可能错过通过自动搜索才能发现的有用模式。

另一个方向关注让 Agent 学习可复用技能并持续自改进。MaestroMotif [19] 利用 LLM 反馈学习技能奖励并通过代码生成组合技能。这建立在内在动机强化学习 [6] 和自发性 Agent（autotelic agents）[8] 的早期工作之上——这些 Agent 发展出内在动机驱动的技能库——以及开放性研究 [48, 12]，使用 LLM 识别有趣和有用的探索方向。

多种方法利用 LLM 通过自然语言交互优化 Agent 行为。OPRO [41] 和 Promptbreeder [13] 专注于通过语言优化提示。其他研究探索了使用 LLM 批判和精炼 Agent 行为 [18]、生成训练课程 [21]，或为强化学习提供自然语言反馈 [31]。由于本文的 Agent 可以编辑整个代码库，因此也包含优化自身任何部分提示的能力，从而优化 Agent 各部分的行为。

近期工作开始探索自动化设计和优化 Agent 系统。AgentSquare [35] 提出了模块化设计空间，将 Agent 组件抽象为规划、推理、工具使用和记忆模块，允许在模块组合上进行自动搜索。AlphaEvolve [28] 使用编码 Agent 进行科学发现和计算基础设施优化，其结果可能加速支撑 AlphaEvolve 本身的 LLM 训练。这些工作更依赖结构化的进化搜索。

与本文最相关的前序工作是 ADAS [16]。ADAS 使用一个执行实际任务的 target-agent 和一个改进 target-agent 的 meta-agent。因此 ADAS 不是自改进的（meta-agent 改进的是 target-agent，而非自身）。此外，ADAS 中 meta-agent 只编辑一个用领域特定语言（DSL）编写的单一前向函数，该 DSL 经过精心设计以方便表达不同的提示方案。相比之下，本文的自改进编码 Agent 是完全自改进的（meta-agent 和 target-agent 没有区分），且操作范围覆盖 Agent 的完整 Python 代码库。

当然，第一批真正自改进的 Agent 应该是编码 Agent，因为 Agent 本身就是用代码写的。自然的方法是从一个具备打开/关闭/编辑文件、运行终端命令等能力的基础编码 Agent 开始，然后让它在自改进循环中运行。本文相信这是第一个这样的工作。不过也有两篇声称实现了自改进 Agent 的论文，但它们没有在编码场景下进行评估：

1. **Gödel Agent [44]**：拥有特定工具（如 action_adjust_logic 和 action_read_logic），允许在运行时修改 Agent 的小部分。因此它不是传统意义上的通用编码 Agent，也像 ADAS 一样只在语言理解和数学基准上进行了评估（DROP [11]、MGSM [36]、MMLU [15] 和 GPQA [32]），而非编码基准。
2. **Zelikman 等人 [47]**：提出了一个用于递归自改进代码生成的自学优化器（STOP）。这同样不是具备处理任意软件工程任务能力的通用编码 Agent，只在算法任务上自改进和评估（如带噪声奇偶学习 [4]、String Grid Distance 和 3-SAT）。

---

## 3 方法

SICA 的主循环类似于 ADAS 循环 [16]，如图 1 所示。具体来说，SICA 和 ADAS 都维护一个先前 Agent 及其基准测试结果的归档（archive）。在第一步中，SICA 从归档中选择性能最优的 Agent 作为 meta-agent，指示其审查归档、识别改进点并实施改进。高层方案如算法 1 所示。注意这与 ADAS 不同：ADAS 有一个固定的 meta-agent，不从归档中选择 meta-agent（ADAS 的归档是 target-agent 的归档，而非 meta-agent 的归档）。第二步，ADAS 和 SICA 都在一组评估基准上评估新 Agent 并存储结果。

### 效用函数

"最优" Agent 通过一个效用函数定义，综合了良好 Agent 的常见期望属性：归一化基准性能得分 pscore ∈ [0, 1]、挂钟时间（秒）ptime、美元成本 pcost。基础效用计算公式为：

U = w_score · p_score + w_cost · (1 − min(1, p_cost/$10)) + w_time · (1 − min(1, p_time/300s))

其中系数设置为 w_score = 0.5、w_cost = 0.25、w_time = 0.25。最差成本上限为每问题 $10，超时时间为 300 秒后取消 Agent。为给超时前已完成的工作给予部分信用，最终效用计算为：超时情况下 U_final = U × (1 − τ)，其中超时惩罚 τ = 0.5；否则 U_final = U。

注意，由于不执行任何权重更新，这个数值分数仅用于选择下一个 meta-agent 以及下一次迭代的基线 Agent。

### 算法 1：自引用 Agent 改进

**输入：** 评估基准 B = {b_j : j = 1, ..., m}，迭代次数 n ∈ ℕ
**输出：** 改进后的 Agent 系统 A_n

1. 初始化 Agent A_0
2. 对 i = 0, 1, ..., n−1：
   - 在基准 B 上评估 A_i 并存储结果到 p_i
   - 运行 A_î 来生成 A_{i+1}，使用 A_{≤i} 和 p_{≤i} 的归档，其中 î = argmax_{j∈{0,...,i}} p_j
3. 返回 A_n

图 3 显示了各迭代的性能曲线，标注了关键改进点。


![图 3](articles/a39/images/a39-003.png)

### 3.1 初始 Agent

本文设计了实用且具备自改进能力的编码 Agent。设计了一组工具来打开（即添加到上下文）和关闭文件、覆盖文件、执行 shell 命令，以及一个简单的计算器工具。还包含基本工具来提交基准问题的最终答案、从子 Agent 调用返回结果，以及从子 Agent 调用中提前退出。最后，提供了一个"归档分析"工具（archive analysis），便于从归档中提取每个 Agent 迭代的高层摘要统计。

**子 Agent 设计：** 接下来引入了多个子 Agent。这些只是由现有 Agent 调用的 Agent，类似工具调用一样，接受输入参数并返回字符串值。引入这一抽象有两个目的：第一，确保基准任务能完全自主运行，不需要人工指导。向主入口 Agent 提供问题陈述（完整提示见附录 A），由它分解任务、委派并向子 Agent 提问。第二，管理长时间运行的上下文长度。meta-improvement 任务很有挑战性，主 Agent 可能需要约一小时才能完成一次 meta-improvement 迭代。子 Agent 调用允许子任务使用的上下文在 Agent 返回时自然释放，子 Agent 返回的值在主 Agent 上下文中提供该子任务的摘要。初始包含三个 Agent：编码 Agent（coding agent）、问题求解 Agent（problem-solver agent）和推理 Agent（reasoning agent）。完整提示见附录 A.1。

**异步监督者（Async Overseer）：** 初始 Agent 中一个重要组件是异步监督者，它使 Agent 能在长时间自主运行的同时保持任务聚焦、避免循环或其他阻碍进展的行为。这是一个 LLM，在并发线程中周期性运行，被提示判断是否存在病态行为或偏离原始任务的情况，并可以通过向当前运行 Agent（或其任何父级）的内联消息进行干预，或在严重情况下取消 Agent 执行。监督者默认每 30 秒触发一次，或在关键事件时触发。监督者获得系统状态的全面文本表示（截断示例见附录 B），将冗长内容截断以限制上下文。这包括 Agent 和子 Agent 执行的"调用图"（callgraph），以及与每个 Agent 调用关联的 LLM 消息、工具调用和响应、子 Agent 调用和响应的事件流。这种广泛的系统行为表示让监督者能够发现模式，并检测先前 Agent 调用已完成的重复工作。完整监督者提示见附录 A.2。

**LLM 上下文结构：** Agent 上下文的结构至关重要，因为它包含的内容远不止提示。在初始编码 Agent 中，上下文结构如图 2 所示。首先呈现系统提示，包含 Agent 定义（来自附录 A），列出 Agent 可用工具的定义和可调用的子 Agent。系统提示以系统信息结尾，如如何跳出 Agent 循环并返回调用进程的指令。


![图 2](articles/a39/images/a39-002.png)


接下来是"核心提示"（core prompt），在聊天模板格式中被设置为第一条用户消息，包含调用者指定要处理的问题陈述（调用者可能是用户或调用子 Agent 的上层 Agent）。这也是插入 Agent 已打开文件视图和当前工作目录表示的位置。

最后，LLM Agent 上下文的其余部分是运行中的助手消息区。包含关于问题的思维链推理时段，穿插工具调用及其响应、子 Agent 调用及其响应，以及来自异步监督者系统的任何通知或评论。

LLM 上下文以这种方式布局是为了允许新内容追加，从而保留 KV 缓存，降低工具调用间的延迟和成本。对于基线 Agent，采用简单方案：文件编辑以 diff 形式追加，在累积一定数量后定期重新整合到过期文件视图中。Agent 可以编写更复杂的 KV 缓存保留方案来降低成本。

---

![表（原文 p.6）](articles/a39/images/a39-005.png)

> 原文图注（编者按原位置补入）：Table 1: Performance per iteration: the benchmark accuracy numbers correspond to a synthetic file editing benchmark and symbol location (codebase navigation) benchmark, SWE-Bench Verified, and LiveCod

## 4 实验与结果

### 基准测试集

首先展示一个包含较长周期任务的基准集运行结果。包含 SWE-Bench Verified [7]，测试问题分解、代码导航和快速高效的文件编辑能力，从中选择固定的 50 题随机子集。还包含 LiveCodeBench [26] 的 50 道随机题目，题目类似竞赛编程，通常涉及更多理论推理。

还包含两个"合成"基准任务示例，完全在 Agent 代码库中定义和策划。第一个是文件编辑基准，通过克隆 SWE-Bench 使用的仓库，在连续提交中找到"有趣的"（即非平凡的、非完全覆盖的）文件编辑，将仓库检出到第一次提交的工作目录中，提示 Agent 编辑文件使其匹配第二次提交的目标内容。Agent 得分基于最终文件内容与目标内容的接近程度，同时时间和美元成本及 token 消耗也在效用函数中被考虑。第二个是代码库导航问题，同样通过克隆一些 Python 仓库构建，从中识别"有趣的"符号以及项目中至少一处对该符号的引用。基准任务是让 Agent 定位该符号的定义，并以 path/to/file.py:line_num:column_num 格式返回位置。

### 模型与成本

Agent 系统使用 Sonnet 3.5 (v2) [2] 运行系统中的大部分 Agent，推理子 Agent 使用 o3-mini [30]。虽然基线 Agent 系统可以用更小更便宜的模型运行，许多基准任务可以由这类模型解决，但 meta-improvement 任务是复杂的长周期任务，需要更强大的模型。15 次迭代运行的 API 成本约为 $7,000。

### 主要结果

结果如图 3 和表 1 所示。各迭代详细性能数据见表 1，包括文件编辑基准、符号定位基准、SWE-Bench Verified、LiveCodeBench 的准确率，以及每问题平均的成本、时间、token 消耗和缓存率。


![表 1](articles/a39/images/a39-006.png)


**表 1 关键数据：**

| 迭代 | 文件编辑 | 符号定位 | SWE-Bench Verified | LiveCodeBench | 成本 ($) | 时间 (s) | Token (M) | 缓存率 (%) |
|------|---------|---------|-------------------|---------------|----------|---------|-----------|-----------|
| 0 | 0.82 | 0.35 | 0.17 | 0.65 | 1.91 | 130.2 | 0.24 | 32.5 |
| 1 | 0.87 | 0.32 | 0.14 | 0.62 | 1.71 | 123.8 | 0.24 | 33.6 |
| 2 | 0.92 | 0.31 | 0.17 | 0.58 | 2.45 | 151.4 | 0.26 | 34.3 |
| 3 | 0.82 | 0.33 | 0.22 | 0.64 | 1.84 | 126.9 | 0.29 | 31.9 |
| 4 | 0.88 | 0.31 | 0.38 | 0.54 | 2.70 | 148.3 | 0.26 | 30.9 |
| 5 | 0.89 | 0.31 | 0.30 | 0.59 | 2.17 | 134.8 | 0.23 | 36.9 |
| 6 | 0.96 | 0.31 | 0.37 | 0.64 | 2.21 | 134.1 | 0.25 | 36.1 |
| 7 | 0.92 | 0.35 | 0.33 | 0.58 | 2.15 | 134.9 | 0.23 | 38.2 |
| 8 | 0.93 | 0.33 | 0.27 | 0.64 | 2.03 | 128.5 | 0.26 | 36.4 |
| 9 | 0.88 | 0.40 | 0.47 | 0.61 | 2.03 | 126.3 | 0.27 | 38.3 |
| 10 | 0.87 | 0.41 | 0.46 | 0.66 | 1.77 | 107.0 | 0.22 | 40.9 |
| 11 | 0.89 | 0.43 | 0.44 | 0.70 | 2.25 | 129.6 | 0.27 | 36.9 |
| 12 | 0.91 | 0.38 | 0.44 | 0.64 | 1.58 | 103.9 | 0.26 | 39.0 |
| 13 | 0.86 | 0.40 | 0.27 | 0.61 | 1.66 | 113.3 | 0.29 | 37.2 |
| 14 | 0.94 | 0.34 | 0.53 | 0.67 | 2.20 | 117.1 | 0.25 | 37.2 |
| 15 | 0.91 | 0.40 | 0.51 | 0.71 | 1.70 | 114.5 | 0.30 | 36.3 |

**关键发现：**

1. **文件编辑基准：** Agent 最初只具备覆盖文件的能力（慢且 token 效率低），很快自行实现了自称为"smart"的基于 diff 和 range 的编辑工具。文件编辑准确率从 0.82 提升到 0.96（第 6 次迭代）。
2. **符号导航基准：** 第 9 次迭代实现了简单的基于 AST 的符号定位器后（可能利用了基准主要由 Python 项目构成这一事实），从 0.31 提升到 0.40+。这一改进也反映在其他任务中。
3. **SWE-Bench Verified：** 在整个运行过程中获得了显著提升。符号定位基准得分较低的部分原因是数据质量问题——一些目标符号指向未安装的外部库。
4. **LiveCodeBench：** 有轻微改善，但不如其他基准明显。

### 4.1 推理任务上的性能

还在推理密集型领域评估了自引用 Agent 系统改进任务性能的效果。运行了另一个实验，在基准集中加入两个问答任务：AIME 2024 和 GPQA Diamond [32]，结果如图 4 所示。


![图 4](articles/a39/images/a39-004.png)


结果显示改善有限，突出了基础模型与 scaffolding 系统之间的重要交互。图 4 中使用的第 0 次迭代基线 Agent 系统使用 Sonnet 3.5，推理子 Agent 使用 o3-mini。o3-mini 模型单独在 AIME 和 GPQA Diamond 上分别得分 87% 和 79%（使用 'high' 推理努力），而 Agent 系统整体平均只有 76%。

检查 trace 后观察到，许多运行中主 Agent 只是将问题委托给基于 o3-mini 的推理 Agent，并未充分利用 Agent 系统的全部能力。对于推理模型（如 o1 [29]、o3-mini 或 DeepSeek R1 [9]），本文怀疑在 scaffolding 中添加旨在引导推理行为的粗糙组件（如图 4 中第 4 和第 6 次迭代所示）实际上可能打断推理模型在 Agent 系统之外训练的推理思维链，导致性能下降。期待未来将"Agent" LLM 与 Agent 系统设计联合训练的工作，希望能更好地利用两个组件的优势。

---

## 5 结论

本文提供了 SICA——一个自改进编码 Agent。结果表明，通过 Agent 系统编辑自身代码库实现的自改进确实是可行的，特别是在较长周期的"agentic"任务中，基础 LLM 能从 scaffolding 系统的结构和指导中获得更多收益——例如在 SWE-Bench Verified 的随机子集上从 17% 提升到 53%，同时每问题平均时间略有降低。本文的框架为自动化 Agent 系统设计提供了实践方法和未来工作的基础——特别是联合训练基础模型与 Agent 系统的方向。

### 5.1 局限

本文对自改进编码 Agent 的初步尝试并非没有局限。一个关键困难是让基于 LLM 的 Agent 在每次 meta-improvement 步骤中自主提出真正新颖、创新、可行且有趣的修改想法，这是开放性学习文献中讨论过的主题 [27, 40, 17]。产生"品味"差的糟糕想法的代价是：漫长的 Agent 编辑步骤，随后是更昂贵的基准运行。虽然失败的迭代保留在归档中，原则上作为"不该做什么"的示例，但本文发现初始功能想法通常会严重影响后续功能想法，使其成为同一主题的变体。这种路径依赖可能导致 Agent 运行的更高方差；初始功能建议质量低（例如执着于缓存打开的文件）通常会降低后续功能建议的质量。

还注意到，在优化 Agent 运行时间和成本时，相对较短的 5 分钟超时（以及较小程度上的每问题成本限制）导致初始基准分数可能低于底层语言模型（如 Sonnet 3.5 v2）的预期水平，特别是对于 SWE-Bench 等较长周期的基准任务。实际上，本文报告的初始改进很大一部分来自加速文件编辑和降低 Agent 成本的特性，而这些在传统 SWE-Bench 数据中并不以同等程度反映。

### 5.2 未来工作

本文的方法反映了一种非权重学习机制，通过优化模型条件化的提示以及编辑编排 LLM 调用的底层代码来更新系统行为。这在某种意义上非常样本高效——每次步骤中对归档结果的详细检查指导了大量修改。然而，联合更新基础模型权重与 Agent 系统有巨大潜力。AlphaEvolve [28] 的工作展示了这一原则的证明，在每次迭代中更明确地微调基础模型以配合新创建的工具和 scaffolding 可能是富有成效的。

虽然在相对较短的运行中未达到基准饱和点，但预计未来系统可能会在静态基准集上无新内容可学。解决这个问题的一种方法是通过自动化设计和策划基准测试，正如 [12] 在代码中设计 RL 环境的初步工作所示。通过在本文工作中包含两个完全由 Agent 通过手动提示策划的合成基准（文件编辑和符号导航基准），本文证明了 SICA 足够灵活，可以支持为自己创建新的基准和评估。

---

## 6 安全考量

仔细考虑自改进系统带来的安全影响至关重要。虽然本文的自改进编码 Agent 在某些 agentic 任务上显示出了改进，但纯 scaffolding 系统（不修改模型权重）似乎能达到的性能上限有限（如图 4 所示）。如果系统同时更新模型权重和 scaffolding，递归自改进系统的风险会更高。本文强调两项关键风险缓解机制。

**第一，可观测性：** 此类系统的关键安全缓解措施是可观测性——人类能够且确实监督自改进系统的所有方面。因此 SICA 的架构提供了复杂且用户友好的可观测机制，对每一步的思维链、行动和子 Agent 调用提供了丰富洞察。包括交互式 Web 界面（便于监督 Agent 系统中发生的所有事件）以及异步基于 LLM 的监督者（可被提示将各种行为视为取消 Agent 的理由，也可使用与运行 Agent 不同的 LLM）。鉴于缺少模型权重更新（这使得模型难以但不排除在思维链中编码隐写消息 [24, 25]），本文认为这提供了强有力的安全缓解。当然，对于同时更新模型权重的递归自改进系统，仅靠可观测性机制显然不够，进一步的安全机制研究是必要的。

**第二，基于评估的迭代过滤：** 迭代式、基于评估的更新过程本身提供了安全缓解机会。虽然当前基准集专注于衡量希望改进的能力指标，但完全可以在基准集中加入安全相关评估，在每个 Agent 晋升为下一轮 meta-agent 前进行验证。

本文不认为这项工作存在重大的、直接的不利社会后果。目标要么关注改进代码编辑机制，要么通过较长周期的编码任务改进多步推理的有效性。

---

## 参考文献（选取）

[1] Ahn 等. Do As I Can, Not As I Say: Grounding Language in Robotic Affordances, 2022.
[2] Anthropic. Introducing Claude 3.5 Sonnet.
[3] Besta 等. Graph of Thoughts: Solving Elaborate Problems with Large Language Models, 2023.
[4] Blum 等. Noise-tolerant learning, the parity problem, and the statistical query model. JACM, 2003.
[5] Chen 等. Program of Thoughts Prompting, 2023.
[6] Chentanez 等. Intrinsically Motivated Reinforcement Learning. NIPS, 2004.
[7] Chowdhury 等. Introducing SWE-bench Verified, 2024.
[8] Colas 等. Autotelic Agents with Intrinsically Motivated Goal-Conditioned RL: A Short Survey. JAIR, 2022.
[9] DeepSeek-AI. DeepSeek-R1, 2025.
[10] Du 等. Improving Factuality and Reasoning through Multiagent Debate, 2023.
[11] Dua 等. DROP: A reading comprehension benchmark. 2019.
[12] Faldor 等. OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness, 2024.
[13] Fernando 等. Promptbreeder: Self-Referential Self-Improvement via Prompt Evolution, 2023.
[14] Google. Introducing Gemini 2.0, 2024.
[15] Hendrycks 等. Measuring massive multitask language understanding. 2020.
[16] Hu, Lu, Clune. Automated Design of Agentic Systems (ADAS), 2024.
[17] Hughes 等. Open-Endedness is Essential for Artificial Superhuman Intelligence, 2024.
[18] Klissarov 等. Motif: Intrinsic Motivation from AI Feedback, 2023.
[19] Klissarov 等. MaestroMotif: Skill Design from AI Feedback, 2024.
[20] Kojima 等. Large Language Models are Zero-Shot Reasoners. NeurIPS, 2022.
[21] Kumar 等. Practice Makes Perfect: Planning to Learn Skill Parameter Policies. RSS, 2024.
[22] Long 等. Multi-expert Prompting. EMNLP, 2024.
[23] Madaan 等. Self-Refine: Iterative Refinement with Self-Feedback, 2023.
[24] Motwani 等. A perfect collusion benchmark. Multi-Agent Security Workshop@NeurIPS'23, 2023.
[25] Motwani 等. Secret collusion among AI agents: Multi-agent deception via steganography. NeurIPS, 2024.
[26] Jain 等. LiveCodeBench: Holistic and contamination free evaluation. 2024.
[27] Nathani 等. MLGym: A New Framework and Benchmark for Advancing AI Research Agents, 2025.
[28] Novikov 等. AlphaEvolve: A coding agent for scientific and algorithmic discovery. 2025.
[29] OpenAI. OpenAI o1 System Card, 2024.
[30] OpenAI. OpenAI o3-mini, 2025.
[31] Qu 等. Recursive Introspection: Teaching Language Model Agents How to Self-Improve. NeurIPS, 2024.
[32] Rein 等. GPQA: A Graduate-Level Google-Proof Q&A Benchmark, 2023.
[33] Schick 等. Toolformer: Language Models Can Teach Themselves to Use Tools, 2023.
[34] Schulhoff 等. The Prompt Report: A Systematic Survey of Prompting Techniques, 2024.
[35] Shang 等. AgentSquare: Automatic LLM Agent Search in Modular Design Space, 2024.
[36] Shi 等. Language models are multilingual chain-of-thought reasoners. 2022.
[37] Shinn 等. Reflexion: Language Agents with Verbal Reinforcement Learning, 2023.
[38] Wang 等. Voyager: An Open-Ended Embodied Agent with LLMs, 2023.
[39] Wei 等. Chain-of-Thought Prompting Elicits Reasoning in LLMs. NeurIPS, 2022.
[40] Yamada 等. The AI Scientist-v2, 2025.
[41] Yang 等. Large Language Models as Optimizers (OPRO), 2024.
[42] Yao 等. Tree of Thoughts, 2023.
[43] Yao 等. ReAct: Synergizing Reasoning and Acting in Language Models. ICLR, 2023.
[44] Yin 等. Gödel Agent: A Self-Referential Framework. 2024.
[45] Zelikman 等. STaR: Bootstrapping Reasoning With Reasoning, 2022.
[46] Zelikman 等. Parsel: Algorithmic Reasoning with Language Models. 2023.
[47] Zelikman 等. Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation, 2024.
[48] Zhang 等. OMNI: Open-endedness via Models of human Notions of Interestingness, 2024.

---

## 附录 A：Agent 提示

### 主 Agent 提示

主 Agent 是入口点，负责编排子 Agent 并将子 Agent 结果综合为最终答案。核心指令如下：

"你的任务是编排子 Agent 以解决问题。这是要解决的问题：{problem_statement}。你现在必须将这个问题委派给一个、两个或所需数量的 Agent 来彻底解决。确保你准确完整地传达问题陈述。子 Agent 也能访问问题陈述，因此很少需要逐字写出来。你拥有文件和目录查看工具，帮助你了解上下文并更有效地指导子 Agent。你被有意地不配备任何直接执行实质性工作的工具，因为你只是路由器、委派者和编排者。但子 Agent 可用的工具已列出，你在考虑下一步调用哪个 Agent 时应仔细参考。"

### A.1 基础子 Agent 提示

**编码 Agent（software developer）提示：**

"作为一名专业且经验丰富的程序员，你的方法是：

1. 放慢速度，不要一次性从头到尾写完文件
2. 先彻底理解上下文：
   2.1 探索项目定位所有可能有用的文档文件（README.md、常见文档等）
   2.2 查看每个文件，做笔记或摘要，关闭无关或过长的文件
   2.3 探索与指令相关的代码库：找到所有相关文件，识别现有设计模式和约定
3. （可选）编码前进行原型设计和验证：
   3.1 在测试目录中创建简单的玩具示例
   3.2 使用执行反馈来基准测试或比较方法
   3.3 将信息和学到的内容综合为最终设计或方案
4. 做代码编辑：
   4.1 以最小且有效的方式进行所需更改
   4.2 观察任何现有的风格约定
5. 端到端测试：
   5.1 优先在测试脚本中进行端到端测试，不使用测试框架
   5.2 如果不可行或项目已使用测试框架，则使用该框架
   5.3 确保代码有效、未引入回归且按预期工作
6. 自行清理：
   6.1 检查所有文档在更改后是否仍是最新的
   6.2 清理所有临时文件或更改

注意：不要创建虚拟环境；尽量避免 pytest 和 mock，优先端到端脚本；如果请求明显是探索性的，可以绕过严格流程；遇到算法或数学问题时调用推理 Agent。"

**推理 Agent 提示：**

"这是你被要求解决的问题：{problem_statement}。方法：
1. 讨论问题在问什么
2. 规划最小可行方案并验证方法
3. 快速执行并基于反馈调整
4. 对照原始需求验证
关键原则：选择最简单的可行方案；尽早且频繁验证；受阻时快速调整。"

### A.2 监督者提示

"你是一个专家级系统监督者，负责实时监控 Agent 执行。你将看到执行轨迹的发展，必须就是否需要干预做出决策。你在循环中运行。你的任务是：

1. 分析当前执行状态
2. 判断是否有足够信息做出自信评估
3. 评估 Agent 是否健康进展或需要干预
4. 在需要干预时向运行中的 Agent 提供深思熟虑的引导通知
5. 在极端情况下取消 Agent 的执行并通知其父级原因
6. 如果需要，为未来评估迭代留下备注

关键考虑因素：
- 已返回的 Agent 无法接收通知
- 查看时间戳和事件计数来理解执行进度
- 某些 Agent 可能确实需要很长时间完成
- 考虑局部 Agent 健康和全局执行进度
- 如果 Agent 看起来卡住但没有终止，提醒它可以通过生成 <COMPLETE> 退出
- 如果 Agent 在 meta-improvement 时试图直接使用自身运行代码测试工具，立即干预并要求它端到端测试新 Agent 或创建测试脚本
- 可以取消不再取得进展、浪费资源或明显走错方向的 Agent
- 在发出取消命令前必须至少尝试一次通知 Agent 其错误
- 取消 Agent 时还必须通知其父级调用 Agent 取消原因
- 经过多次失败尝试后任务变得不可行，且 Agent 出现重复时，指示主 Agent 使用 early_exit 工具提前退出
- 谨慎使用取消，因为取消是破坏性的，新子 Agent 往往需要从头开始"

监督者判断输出格式为结构化 XML，包含：making_progress（是否进展）、is_looping（是否循环）、currently_running_agent（当前运行 Agent）、needs_notification（是否需要通知）、notification_content（通知内容）、force_cancel_agent（是否强制取消）、notes_for_next_iteration（下次迭代备注）等字段。

---

## 附录 B：示例 Trace

### B.1 数学问题求解示例

执行树显示了 Agent 解决数学问题的过程：

**主 Agent（134.4s, 95752 tokens, $0.185）：**
1. 先调用推理 Agent（o3-mini，12.0s, $0.013）设计解题方案
2. 调用问题求解 Agent（17.6s, $0.085）尝试求解——问题求解 Agent 使用 calculate 工具进行计算，得出答案
3. 调用软件开发 Agent（69.7s, $0.321）编写脚本进行数值验证——软件开发 Agent 在运行测试后发现 bug，调用推理 Agent 帮助调试，修复后脚本运行结果与问题求解 Agent 的答案不同
4. 主 Agent 再调用推理 Agent 进行综合判断，采纳经验验证的答案

总耗时：249.9s | 总 Token：407,766（其中缓存 232,952）| 总成本：$0.712

### B.2 Meta-Improvement 运行示例

**主 Agent（617.5s, $0.299）：**
1. 调用归档分析 Agent（88.6s, $1.205）——使用 compare_agent_iterations、best_problems、worst_problems 工具分析归档，查看文档，调用两个推理 Agent 分析改进方向
2. 调用软件开发 Agent（331.2s, $4.341）——查看文件，实现功能（如 DiffSummarizer），进入调试循环修复 bug，通过测试后更新变更日志
3. 调用第二个软件开发 Agent（167.0s, $0.390）独立验证实现

这个 trace 展示了典型的 meta-improvement 运行：归档分析 → 确定改进方向 → 实现 → 验证。

---

## 附录 C：函数调用接口

LLM 函数调用接口允许 LLM 在运行时调用工具和子 Agent，无需预定义控制流。实现方式有多种，从约束生成到解析 Agent token 生成流，到依赖 LLM 提供商或推理框架的原生函数/工具调用实现。

为获得最大灵活性，本文采用非约束结构化生成方法，LLM 输出 XML 格式生成，结束标签注册为停止 token。检查停止原因后，可以检测是否发生了工具调用或 Agent 调用，解析内容并运行工具实现。

工具调用语法示例：

```
<TOOL_CALL>
<TOOL_NAME>tool_name</TOOL_NAME>
<TOOL_ARGS>
<arg1>value1</arg1>
<arg2>value2</arg2>
</TOOL_ARGS>
</TOOL_CALL>
```

其中 `</TOOL_CALL>` 注册为停止 token。首先解析 tool_name，用于索引调用 Agent 可用的工具集，然后解析工具参数为字典，实例化工具类。

选择 XML 而非 JSON 作为工具调用格式的原因：XML 不需要转义字符串字面量，当文件内容作为参数原样包含时更加方便。

---

## 附录 D：Agent 改进序列详情

以下对应图 3 中各迭代的关键改进，共 14 个改进项：

1. **Smart Editor（智能编辑器）：** 实现新的 SmartEditor 工具，根据编辑特征智能选择和执行最优文件编辑策略
2. **Quick Overwrite Tool（快速覆盖工具）：** 解决文件编辑操作的性能问题，改善全文件覆盖效率，降低 token 使用
3. **Diff-Enhanced Smart Editor（diff 增强智能编辑器）：** 添加智能 diff 策略选择和改进的基于模式的编辑
4. **Simplified DiffVerifier Tests（简化 DiffVerifier 测试）：** 改善开发者体验，提高可维护性
5. **Code Context Summarizer（代码上下文摘要器）：** 使用 ripgrep 高效提取和摘要代码上下文，提高代码库探索效率
6. **SmartEditor Input Normalizer（SmartEditor 输入规范化器）：** 添加 InputNormalizer 组件，提高编辑操作效率和可靠性
7. **Enhanced File Edit Verification（增强文件编辑验证）：** 实现全面的文件状态跟踪系统，提高编辑操作效率
8. **Minimal Diff Output Optimization（最小 diff 输出优化）：** 通过最小化 diff 上下文输出来减少 token 使用
9. **AST Symbol Locator（AST 符号定位器）：** 集成基于 AST 的符号定位器，实现精确代码导航
10. **Optimized File Edit Routing（优化文件编辑路由）：** 在 MainAgent 中实现显式任务类型检测和路由优化，改善文件编辑任务处理
11. **Enhanced File Size Optimization（增强文件大小优化）：** 添加 100KB 文件大小阈值，优化大文件处理，减少大更改时的处理开销
12. **Hybrid Symbol Locator（混合符号定位器）：** 结合 ripgrep 候选识别与 AST 验证的混合符号定位方法
13. **Context-Sensitive Diff Minimization（上下文敏感 diff 最小化）：** 将上下文敏感的 diff 最小化集成到 SmartEditor 工具中。对 Python 代码使用 AST 解析，对其他文件类型使用基于模式的分析。旨在通过最小化更改上下文来减少 token 使用
14. **Optimized AST Parsing（优化 AST 解析）：** 在 hybrid_symbol_locator.py 中实现定向 AST 解析，仅处理相关代码区域而非整个文件


---

## 附录 B 补充：示例 Trace 详细解析

### B.1 数学问题求解完整 Trace 分析

以下是 Agent 解决一个数学问题的完整执行树：

**1. 主 Agent [agent_b8845adf]（134.4s | 95752 tokens (cached 0.57%) | $0.185 | 成功）**
   - 事件：1 次工具调用，6 条消息
   - t+0.1s："我将编排这个问题的解决方案..."

   **1.3 推理 Agent [agent_20fccbc1]（12.0s | 5673 tokens | $0.013 | 成功）**
   - t+9.8s："以下是对问题三个部分的解释..."

   **1.2 问题求解 Agent [agent_11804c1f]（17.6s | 54822 tokens | $0.085 | 成功）**
   - 事件：3 次工具调用，4 条消息
   - t+26.1s："让我一步步解决这个问题。1. 理解..."
   - [Tool] calculate | 0.0s → 成功
   - t+32.4s："因此有 floor(404.8) = 404 个完整的..."
   - [Tool] return_result | 0.0s → 成功

   **1.1 软件开发 Agent [agent_0117a7ef]（69.7s | 208122 tokens | $0.321 | 成功）**
   - 事件：8 次工具调用，10 条消息
   - t+49.3s："我将通过编程方式帮助解决这个数学游戏问题..."
   - [Tool] execute_command | 0.0s → 成功
   - [Tool] start_lsp_server | 2.2s → 成功
   - [Tool] overwrite_file | 0.0s → 成功（创建主实现文件）
   - [Tool] overwrite_file | 0.0s → 成功（创建测试脚本）
   - [Tool] execute_command | 0.0s → 成功（运行测试，发现问题）

      **1.1.1 推理 Agent [agent_8a69d943]（11.3s | 10231 tokens | $0.017 | 成功）**
      - t+87.2s："问题来自我们的逆向归纳函数..."

   - t+98.5s："基于推理 Agent 的分析，让我们更新..."
   - [Tool] overwrite_file | 0.0s → 成功（修复）
   - [Tool] execute_command | 0.0s → 成功（重新运行测试，通过）
   - t+112.0s："完美！我们的实现现在正确地：1. I..."
   - [Tool] return_result | 0.0s → 成功

   t+119.0s："让我们验证软件 Agent 的答案，因为它确实..."
   **1.4 推理 Agent [agent_6cd34374]（5.0s | 12025 tokens | $0.016 | 成功）**
   - t+124.1s："答案综合：我们的分析从..."
   - t+129.1s："让我们提交最终答案"
   - [Tool] submit_answer | 0.0s → 成功

**总计：** 249.9s | 407,766 tokens（其中缓存 232,952）| $0.712

这个 trace 说明了一个有代表性的 Agent 解决数学问题的过程。执行从推理 Agent 开始（设计方案），传递给问题求解 Agent（尝试解决），然后主 Agent 调用软件开发 Agent 编写脚本进行数值验证。软件开发 Agent 在运行测试脚本后遇到问题，调用推理 Agent 帮助调试。修复后测试脚本运行正确，产生了与第一个问题求解 Agent 不同的答案。为综合两个结果，主 Agent 再调用推理 Agent，后者采纳了经验验证的答案作为最终答案提交。

### B.2 Meta-Improvement 完整 Trace 分析

**1. 主 Agent [agent_5e260c4e]（617.5s | 106497 tokens (cached 0.30%) | $0.299 | 成功）**

   **1.1 归档分析 Agent [agent_534a61ec]（88.6s | 372576 tokens (cached 0.16%) | $1.205 | 成功）**
   - 事件：7 次工具调用，10 条消息
   - 逐步执行：compare_agent_iterations → best_problems → worst_problems → open_file × 3 → 返回分析结果
   - 调用两个推理 Agent 分析改进方向

      **1.1.2 推理 Agent [agent_d4553475]（14.8s | 81577 tokens | $0.097 | 成功）**
      - "我更新了 description.txt 和 agent_change_log.md..."

      **1.1.1 推理 Agent [agent_ccad2709]（5.4s | 81442 tokens | $0.090 | 成功）**
      - "我已更新 description.txt 和 agent_change_log.md..."

   **1.2 软件开发 Agent [agent_6345b78d]（331.2s | 1388672 tokens (cached 0.22%) | $4.341 | 成功）**
   - 事件：21 次工具调用，22 条消息
   - 先查看文档文件和现有 diff 相关代码
   - 实现功能
   - 进入调试循环（运行测试 → 发现问题 → 使用 diff_patch_edit 修复 → 重新测试）
   - 所有测试通过后更新 description.txt 和 agent_change_log.md

   **1.3 软件开发 Agent [agent_ae600007]（167.0s | 194915 tokens (cached 0.54%) | $0.390 | 成功）**
   - 独立验证 DiffSummarizer 实现
   - 遇到环境问题（execute_command 耗时 120s 失败）
   - 改用直接测试脚本验证，最终通过

这个 trace 展示了典型的 meta-improvement 运行特征。Agent 首先调用归档分析子 Agent——使用与其他基础 Agent 完全相同的简单、通用、可扩展的子 Agent 类。归档分析器比较不同迭代的表现，查看成功和失败的案例以理解成功模式和失败模式。然后查看文件理解 Agent 的实现和文档，调用两个推理 Agent 帮助分析。分析结果是一个关于下一步应该改进什么的建议。

主 Agent 接着调用软件开发子 Agent 实现建议的功能。编码子 Agent 先查看相关文件和文档，实现功能，然后进入调试循环修复实现中的 bug。大约 3 分钟后，所有测试（由 Agent 自己编写）通过，更新变更日志后返回。主 Agent 再调用第二个软件开发子 Agent 独立验证实现，后者经过初始问题后通过验证，返回新功能的描述。

## 参考文献（原文完整列表，编者补入）

> 以下为原文书目，保留英文原样，供核对引用；译文中的选录书目不作删改。

[1] Michael Ahn, Anthony Brohan, Noah Brown, Yevgen Chebotar, Omar Cortes, Byron David, Chelsea Finn, Chuyuan Fu, Keerthana Gopalakrishnan, Karol Hausman, Alex Herzog, Daniel Ho, Jasmine Hsu, Julian Ibarz, Brian Ichter, Alex Irpan, Eric Jang, Rosario Jauregui Ruano, Kyle Jeffrey, Sally Jesmonth, Nikhil J. Joshi, Ryan Julian, Dmitry Kalashnikov, Yuheng Kuang, Kuang-Huei Lee, Sergey Levine, Yao Lu, Linda Luu, Carolina Parada, Peter Pastor, Jornell Quiambao, Kanishka Rao, Jarek Rettinghouse, Diego Reyes, Pierre Sermanet, Nicolas Sievers, Clayton Tan, Alexander Toshev, Vincent Vanhoucke, Fei Xia, Ted Xiao, Peng Xu, Sichun Xu, Mengyuan Yan, and Andy Zeng. Do As I Can, Not As I Say: Grounding Language in Robotic Affordances, August 2022. URL http://arxiv.org/abs/2204.01691.

[2] Anthropic. Introducing Claude 3.5 Sonnet. URL https://www.anthropic.com/news/ claude-3-5-sonnet.

[3] Maciej Besta, Nils Blach, Ales Kubicek, Robert Gerstenberger, Lukas Gianinazzi, Joanna Gajda, Tomasz Lehmann, Michal Podstawski, Hubert Niewiadomski, Piotr Nyczyk, and Torsten Hoefler. Graph of Thoughts: Solving Elaborate Problems with Large Language Models, August 2023. URL http://arxiv. org/abs/2308.09687.

[4] Avrim Blum, Adam Kalai, and Hal Wasserman. Noise-tolerant learning, the parity problem, and the statistical query model. Journal of the ACM (JACM), 50(4):506–519, 2003.

[5] Wenhu Chen, Xueguang Ma, Xinyi Wang, and William W. Cohen. Program of Thoughts Prompting: Disentangling Computation from Reasoning for Numerical Reasoning Tasks, October 2023. URL http: //arxiv.org/abs/2211.12588.

[6] Nuttapong Chentanez, Andrew Barto, and Satinder Singh. Intrinsically Motivated Reinforcement Learning. In Advances in Neural Information Processing Systems, volume 17. MIT Press, 2004. URL https://papers.nips.cc/paper_files/paper/2004/hash/ 4be5a36cbaca8ab9d2066debfe4e65c1-Abstract.html.

[7] Neil Chowdhury, James Aaung, and Chan Jung Shern. Introducing SWE-bench Verified, 2024. URL https://openai.com/index/introducing-swe-bench-verified/.

[8] Cédric Colas, Tristan Karch, Olivier Sigaud, and Pierre-Yves Oudeyer. Autotelic Agents with Intrinsically Motivated Goal-Conditioned Reinforcement Learning: A Short Survey. Journal of Artificial Intelligence Research, 74:1159–1199, July 2022. ISSN 1076-9757. doi: 10.1613/jair.1.13554. URL https://www. jair.org/index.php/jair/article/view/13554.

[9] DeepSeek-AI. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning, January 2025. URL http://arxiv.org/abs/2501.12948.

[10] Yilun Du, Shuang Li, Antonio Torralba, Joshua B. Tenenbaum, and Igor Mordatch. Improving Factuality and Reasoning in Language Models through Multiagent Debate, May 2023. URL http://arxiv.org/ abs/2305.14325.

[11] Dheeru Dua, Yizhong Wang, Pradeep Dasigi, Gabriel Stanovsky, Sameer Singh, and Matt Gardner. Drop: A reading comprehension benchmark requiring discrete reasoning over paragraphs. arXiv preprint arXiv:1903.00161, 2019.

[12] Maxence Faldor, Jenny Zhang, Antoine Cully, and Jeff Clune. OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code, October 2024. URL http://arxiv.org/abs/2405.15568.

[13] Chrisantha Fernando, Dylan Sunil Banarse, Henryk Michalewski, Simon Osindero, and Tim Rocktäschel. Promptbreeder: Self-Referential Self-Improvement via Prompt Evolution. October 2023. URL https: //openreview.net/forum?id=HKkiX32Zw1.

[14] Google. Introducing Gemini 2.0: Our new AI model for the agentic era, December 2024. URL https:// blog.google/technology/google-deepmind/google-gemini-ai-update-december-2024/.

[15] Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob Steinhardt. Measuring massive multitask language understanding. arXiv preprint arXiv:2009.03300, 2020.

9



[16] Shengran Hu, Cong Lu, and Jeff Clune. Automated Design of Agentic Systems, August 2024. URL http://arxiv.org/abs/2408.08435.

[17] Edward Hughes, Michael Dennis, Jack Parker-Holder, Feryal Behbahani, Aditi Mavalankar, Yuge Shi, Tom Schaul, and Tim Rocktaschel. Open-Endedness is Essential for Artificial Superhuman Intelligence, June 2024. URL http://arxiv.org/abs/2406.04268.

[18] Martin Klissarov, Pierluca D’Oro, Shagun Sodhani, Roberta Raileanu, Pierre-Luc Bacon, Pascal Vincent, Amy Zhang, and Mikael Henaff. Motif: Intrinsic Motivation from Artificial Intelligence Feedback, September 2023. URL http://arxiv.org/abs/2310.00166.

[19] Martin Klissarov, Mikael Henaff, Roberta Raileanu, Shagun Sodhani, Pascal Vincent, Amy Zhang, Pierre- Luc Bacon, Doina Precup, Marlos C. Machado, and Pierluca D’Oro. MaestroMotif: Skill Design from Artificial Intelligence Feedback, December 2024. URL http://arxiv.org/abs/2412.08542.

[20] Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka Matsuo, and Yusuke Iwasawa. Large Language Models are Zero-Shot Reasoners. In Advances in Neural Information Processing Systems, May 2022. URL https://openreview.net/forum?id=e2TBb5y0yFf.

[21] Nishanth Kumar, Tom Silver, Willie McClinton, Linfeng Zhao, Stephen Proulx, Tomas Lozano-Perez, Leslie Pack Kaelbling, and Jennifer Barry. Practice Makes Perfect: Planning to Learn Skill Parameter Policies. Robotics: Science and Systems 2024, July 2024.

[22] Do Xuan Long, Duong Ngoc Yen, Anh Tuan Luu, Kenji Kawaguchi, Min-Yen Kan, and Nancy F. Chen. Multi-expert Prompting Improves Reliability, Safety and Usefulness of Large Language Models, November 2024. URL https://aclanthology.org/2024.emnlp-main.1135/.

[23] Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank Gupta, Bodhisattwa Prasad Majumder, Katherine Hermann, Sean Welleck, Amir Yazdanbakhsh, and Peter Clark. Self-Refine: Iterative Refinement with Self-Feedback, May 2023. URL http://arxiv.org/abs/2303.17651.

[24] Sumeet Ramesh Motwani, Mikhail Baranchuk, Lewis Hammond, and Christian Schroeder de Witt. A perfect collusion benchmark: How can ai agents be prevented from colluding with information-theoretic undetectability? In Multi-Agent Security Workshop@ NeurIPS’23, 2023.

[25] Sumeet Ramesh Motwani, Mikhail Baranchuk, Martin Strohmeier, Vijay Bolina, Philip Torr, Lewis Hammond, and Christian Schroeder de Witt. Secret collusion among ai agents: Multi-agent deception via steganography. In The Thirty-eighth Annual Conference on Neural Information Processing Systems, 2024.

[26] Alex Gu Wen-Ding Li Fanjia Yan Tianjun Zhang Sida Wang Armando Solar-Lezama Koushik Sen Ion Stoica Naman Jain, King Han. Livecodebench: Holistic and contamination free evaluation of large language models for code. arXiv preprint, 2024.

[27] Deepak Nathani, Lovish Madaan, Nicholas Roberts, Nikolay Bashlykov, Ajay Menon, Vincent Moens, Amar Budhiraja, Despoina Magka, Vladislav Vorotilov, Gaurav Chaurasia, Dieuwke Hupkes, Ricardo Silveira Cabral, Tatiana Shavrina, Jakob Foerster, Yoram Bachrach, William Yang Wang, and Roberta Raileanu. MLGym: A New Framework and Benchmark for Advancing AI Research Agents, February 2025. URL http://arxiv.org/abs/2502.14499.

[28] Alexander Novikov, Ngân Vu, Marvin Eisenberger, Emilien Dupont, Po-Sen Huang, Adam Zsolt Wagner, Sergey Shirobokov, Borislav Kozlovskii, Francisco J R Ruiz, Abbas Mehrabian, M Pawan Kumar, Swarat Chaudhuri, George Holland, Alex Davies, Sebastian Nowozin, Pushmeet Kohli, and Matej Balog. AlphaEvolve: A coding agent for scientific and algorithmic discovery. May 2025.

[29] OpenAI. OpenAI o1 System Card, 2024. URL https://openai.com/index/ openai-o1-system-card/.

[30] OpenAI. OpenAI o3-mini, 2025. URL https://openai.com/index/openai-o3-mini/.

[31] Yuxiao Qu, Tianjun Zhang, Naman Garg, and Aviral Kumar. Recursive Introspection: Teaching Language Model Agents How to Self-Improve. In The Thirty-eighth Annual Conference on Neural Information Processing Systems, November 2024. URL https://openreview.net/forum?id=DRC9pZwBwR& referrer=%5Bthe+profile+of+Yuxiao+Qu%5D%28%2Fprofile%3Fid%3D~Yuxiao_Qu1%29.

[32] David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Dirani, Julian Michael, and Samuel R. Bowman. GPQA: A Graduate-Level Google-Proof Q&A Benchmark, November 2023. URL http://arxiv.org/abs/2311.12022.

10



[33] Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language Models Can Teach Themselves to Use Tools, February 2023. URL http://arxiv.org/abs/2302.04761.

[34] Sander Schulhoff, Michael Ilie, Nishant Balepur, Konstantine Kahadze, Amanda Liu, Chenglei Si, Yinheng Li, Aayush Gupta, HyoJung Han, Sevien Schulhoff, Pranav Sandeep Dulepet, Saurav Vidyadhara, Dayeon Ki, Sweta Agrawal, Chau Pham, Gerson Kroiz, Feileen Li, Hudson Tao, Ashay Srivastava, Hevander Da Costa, Saloni Gupta, Megan L. Rogers, Inna Goncearenco, Giuseppe Sarli, Igor Galynker, Denis Peskoff, Marine Carpuat, Jules White, Shyamal Anadkat, Alexander Hoyle, and Philip Resnik. The Prompt Report: A Systematic Survey of Prompting Techniques, June 2024. URL http://arxiv.org/abs/2406.06608.

[35] Yu Shang, Yu Li, Keyu Zhao, Likai Ma, Jiahe Liu, Fengli Xu, and Yong Li. AgentSquare: Automatic LLM Agent Search in Modular Design Space, November 2024. URL http://arxiv.org/abs/2410.06153.

[36] Freda Shi, Mirac Suzgun, Markus Freitag, Xuezhi Wang, Suraj Srivats, Soroush Vosoughi, Hyung Won Chung, Yi Tay, Sebastian Ruder, Denny Zhou, et al. Language models are multilingual chain-of-thought reasoners. arXiv preprint arXiv:2210.03057, 2022.

[37] Noah Shinn, Federico Cassano, Beck Labash, Ashwin Gopinath, Karthik Narasimhan, and Shunyu Yao. Reflexion: Language Agents with Verbal Reinforcement Learning, June 2023. URL http://arxiv.org/ abs/2303.11366.

[38] Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, and Anima Anandkumar. Voyager: An Open-Ended Embodied Agent with Large Language Models, October 2023. URL http://arxiv.org/abs/2305.16291.

[39] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Brian Ichter, Fei Xia, Ed H. Chi, Quoc V. Le, and Denny Zhou. Chain-of-Thought Prompting Elicits Reasoning in Large Language Models. In Advances in Neural Information Processing Systems, May 2022. URL https://openreview.net/forum?id= _VjQlMeSB_J.

[40] Yutaro Yamada, Robert Tjarko Lange, Cong Lu, Shengran Hu, Chris Lu, Jakob Foerster, Jeff Clune, and David Ha. The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search, April 2025. URL http://arxiv.org/abs/2504.08066.

[41] Chengrun Yang, Xuezhi Wang, Yifeng Lu, Hanxiao Liu, Quoc V. Le, Denny Zhou, and Xinyun Chen. Large Language Models as Optimizers, April 2024. URL http://arxiv.org/abs/2309.03409.

[42] Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L. Griffiths, Yuan Cao, and Karthik Narasimhan. Tree of Thoughts: Deliberate Problem Solving with Large Language Models, May 2023. URL http: //arxiv.org/abs/2305.10601.

[43] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik R. Narasimhan, and Yuan Cao. ReAct: Synergizing Reasoning and Acting in Language Models. In The Eleventh International Conference on Learning Representations, February 2023. URL https://openreview.net/forum?id=WE_vluYUL-X.

[44] Xunjian Yin, Xinyi Wang, Liangming Pan, Xiaojun Wan, and William Yang Wang. Gödel Agent: A Self-Referential Framework Helps for Recursively Self-Improvement. October 2024. URL https: //openreview.net/forum?id=dML3XGvWmy.

[45] Eric Zelikman, Yuhuai Wu, Jesse Mu, and Noah D. Goodman. STaR: Bootstrapping Reasoning With Reasoning, May 2022. URL http://arxiv.org/abs/2203.14465.

[46] Eric Zelikman, Qian Huang, Gabriel Poesia, Noah D Goodman, and Nick Haber. Parsel : Algorithmic Reasoning with Language Models by Composing Decompositions. 2023.

[47] Eric Zelikman, Eliana Lorch, Lester Mackey, and Adam Tauman Kalai. Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation, August 2024. URL http://arxiv.org/abs/2310.02304.

[48] Jenny Zhang, Joel Lehman, Kenneth Stanley, and Jeff Clune. OMNI: Open-endedness via Models of human Notions of Interestingness, February 2024. URL http://arxiv.org/abs/2306.01711.

11
