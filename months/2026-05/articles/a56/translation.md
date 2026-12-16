
[Source page 1]

Published as a conference paper at ICLR 2025

AFLOW:自动生成代理工作流

张嘉译1,2∗、项金宇1∗、于朝阳3、滕凤威3、陈雄辉4、陈嘉琪5、诸葛名臣6、程欣3、洪 思瑞1、王金林1、郑秉南5、刘邦7、罗玉宇2,8†、成林吴1†

1DeepWisdom、2香港科技大学(广州)、3中国人民大学、4南京大学、5复旦大 学、6阿卜杜拉国王科技大学、7蒙特利尔大学 ́eal & Mila、8香港科技大学

抽象的

大型语言模型(LLM)在解决跨不同领域的复杂任务方面表现出了巨大的 潜力,通常通过采用遵循详细指令和操作序列的代理工作流程。然而,构 建这些工作流程需要大量的人力,限制了可扩展性和通用性。最近的研究 试图自动生成和优化这些工作流程,但现有方法仍然依赖于初始手动设置 ,无法实现完全自动化和有效的工作流程生成。为了应对这一挑战,我们 将工作流优化重新表述为代码表示的工作流上的搜索问题,其中 LLM 调用 节点通过边连接。我们引入了 AFLOW,这是一个自动化框架,它使用蒙 特卡罗树搜索有效地探索这个空间,通过代码修改、树形结构体验和执行 反馈迭代地完善工作流程。对六个基准数据集的实证评估证明了 AFLOW 的功效,与最先进的基线相比平均提高了 5.7%。此外,AFLOW 使较小的 模型能够在特定任务上优于 GPT-4o,而推理成本仅为美元的 4.55%。该代 码可从 https://github.com/FoundationAgents/AFlow 获取。

## 1 简介

大型语言模型(LLM)已成为解决各个领域复杂任务的强大工具,包括代码生成、数据分 析、决策和问答(Liu et al., 2024; Li et al., 2024a; Zhu et al., 2024; Xie et al., 2024b; Sun et al., 2024; Wang et al., 2024b; Song et al., 2023;谢等人,2024a;钟等人,2024a)。然而,法学硕 士的快速发展在很大程度上依赖于手动设计的代理工作流程——法学硕士调用的结构化序列 以及详细的说明。设计和完善这些工作流程需要大量的人力,这限制了法学硕士对新的复 杂领域的可扩展性和适应性,并阻碍了他们跨不同任务转移技能的能力(Tang et al., 2024) 。

最近的工作重点是自动发现有效的代理工作流程,以减少对人为干预的依赖(Khattab 等人 ,2024 年;Y ̈uksekg ̈on ̈ul 等人,2024 年;Liu 等人,2023 年;Hu 等人,2024 年)。尽管取 得了这些进步,但尚未实现完全自动化。例如,哈塔布等人。 (2024) 需要在自动提示优化 之前手动设置工作流程。类似地,Y ̈uksekg ̈on ̈ul 等人提出的方法。 (2024)和诸葛等人。 ( 2024) 未能捕获各种任务所需的工作流程的全部多样性 (Yu et al., 2023; Yang et al., 2024b; Su n et al., 2023),因为他们的优化目标难以代表可能工作流程的广度。由于无法在这些自动化 系统中有效地建模不同的工作流程结构,限制了它们的实用性和影响。 ADAS(Hu et al., 2 024)代表使用代码的工作流程,实现了

∗These authors contributed equally to this work. †Corresponding authors: Yuyu Luo (E-mail:yuyuluo@hkust-gz.edu.cn), Chenglin Wu (E-mail: alexan-derwu@deepwisdom.ai)

1

a rX

iv

.A

A p

[Source page 2]

P e

r fo

rm

30

40

50

60

70

80

90

100

HotpotQA DROP HumanEval MBPP GSM8K Math Benchmark

IO

CoT

CoT SC

MedPrompt

MultiPersona

Self Refine

Published as a conference paper at ICLR 2025

图 1:与其他方法的性能比较。为了评估该方法的性能,我们在不同数据集上采用了各种指 标:Math 和 GSM8K 的求解率、HotpotQA 和 DROP 的 F1 分数以及 HumanEval 和 MBPP 的 pass@1。我们的 AFLOW(以黄色突出显示)在所有六个基准测试中始终优于所有自动 化工作流程优化和手动设计的方法。

![图 1](articles/a56/images/a56-001.png)


比较完整的代表性。然而,由于其线性启发式搜索算法的效率限制,ADAS 很难在有限的 迭代次数内生成有效的工作流程。这凸显了需要更有效的技术来表示和自动化代理工作流 程的生成,这将加速法学硕士跨领域的应用。

为了应对这些挑战,我们引入了一个用于自动生成代理工作流程的创新框架。我们的关键 思想是将工作流程建模为一系列互连的LLM调用节点,其中每个节点代表一个LLM操作, 边定义这些操作之间的逻辑、依赖关系和流程。这种结构将工作流程转变为巨大的搜索空 间,包含各种潜在的配置。我们的目标是有效地驾驭这个空间,自动生成优化的工作流程 ,最大限度地提高任务性能,同时最大限度地减少人为干预。

然而,任务的多样性和复杂性带来了巨大的挑战。具体来说,每个任务可能有不同的需求 、操作和依赖关系,这使得很难以统一而灵活的方式表示它们(Chen et al., 2021; Cobbe et a l., 2021; Yang et al., 2018; Luo et al., 2018)。此外,可能的工作流程的搜索空间(包括大量 代码结构和节点配置)几乎是无限的,这为高效探索和优化带来了额外的挑战。

为了应对这些挑战,我们提出了 AFLOW,这是一个基于蒙特卡罗树搜索(MCTS)的框架 ,旨在系统地探索和发现最佳的代理工作流程。 AFLOW 将工作流表示为由基于代码的边 缘连接的灵活节点,封装了可能的关系,例如逻辑流、条件和依赖关系。这些边允许将工 作流程建模为图形(Zhuge et al., 2024)或网络(Liu et al., 2023),为捕获 LLM 调用之间 的复杂交互提供强大的结构。

为了增强搜索过程并提高效率,AFLOW引入了一种新颖的运算符概念——代表常见代理操 作(例如,集成、审查和修订)的预定义的、可重用的节点组合。这些运算符充当构建工 作流的基础构建块,并集成到搜索空间中,确保探索过程利用有效代理操作的已知模式。

AFLOW 采用 MCTS 算法来导航这个无限的搜索空间。该框架的工作流优化过程包含了几 项关键创新:用于节点探索的软混合概率选择机制、LLM驱动的节点扩展以引入新的可能 性、执行评估以评估工作流性能以及经验反向传播以完善未来的搜索迭代。这种技术组合 确保 AFLOW 有效地发现适应不同任务复杂性的工作流程,同时减少对人工干预的依赖。

我们做出以下关键贡献:(1)问题表述:我们将工作流程优化问题形式化,将先前的方法 概括为具体案例。这为节点和工作流优化级别的未来研究提供了统一的框架。 (2) 流量:

2

[Source page 3]

Published as a conference paper at ICLR 2025

我们引入了 AFLOW,这是一种基于 MCTS 的方法,能够以最少的人工干预自动发现跨多 个领域的有效工作流程。 (3)广泛评估:我们在六个基准数据集上评估 AFLOW:Human Eval、MBPP、MATH、GSM8K、HotPotQA 和 DROP。 AFLOW 比手动设计的方法高出 5.7 %,比现有的自动化方法高出 19.5%。值得注意的是,AFLOW 生成的工作流程使较小的法 学硕士能够胜过较大的模型,提供更好的性价比,对实际应用具有重大影响。

## 2 相关工作

代理工作流程 代理工作流程和自主代理(Zhuge et al., 2023;Hong et al., 2024a;Zhang et al. , 2024c;Wang et al., 2023)代表了法学硕士申请的两种不同范式。前者通过多次LLM调用 的预定义流程静态地完成任务,而后者通过灵活的自主决策动态地解决问题。与需要针对 环境设计的特定操作和决策模式的自主代理相比,代理工作流程可以基于现有的人类领域 经验和迭代细化来构建,为自动化构建提供了更高的潜力。

代理工作流程可以大致分为一般类型和特定领域类型。一般工作流程强调通用的问题解决 方法,例如(Wei 等人,2022;Wang 等人,2022;Madaan 等人,2023;Wang 等人,2024 a)。特定领域的工作流程侧重于构建有效的流程来解决特定领域的问题,例如代码生成( Hong等人,2024b;Ridnik等人,2024;Zhong等人,2024a)、数据分析(Xie等人,2024b ;Ye等人,2024;Li等人,2024a;Zhou等人,2023)、数学(Zhong等人) al.,2024b;X u 等人,2024),问答(Nori 等人,2023;Zhou 等人,2024a)。现有的工作已经手动发现 了许多有效的代理工作流程,但要穷尽不同领域的各种任务具有挑战性,这进一步凸显了 自动化工作流程生成和优化的重要性。

自动代理优化最近的工作旨在自动化代理工作流的设计,分为三种类型:自动提示优化、 超参数优化和自动工作流优化。提示优化(Fernando 等人,2024;Y ̈uksekg ̈on ̈ul 等人,2024 ;Yang 等人,2024a;Khattab 等人,2024)使用 LLM 来优化固定工作流程中的提示。超 参数优化(Saad-Falcon et al., 2024)侧重于优化预定义参数。虽然这些方法提高了性能,但 它们仅限于新任务的泛化,并且通常需要适度的人力来进行特定于任务的设计。

自动化工作流程优化(Li et al., 2024b;Zhou et al., 2024b;Zhuge et al., 2024;Hu et al., 2024 )旨在优化整个工作流程结构,为全自动生成提供更多潜力。最近的作品探索了不同的表 现形式和方法。 GPTSwarm(Zhuge et al., 2024)使用带有强化学习的图结构,但由于图结 构的限制,很难用条件状态表示工作流。 ADAS(Hu et al., 2024)利用代码结构来表示工 作流程,并将历史工作流程存储在线性列表结构中,与我们的目标紧密结合。然而,它受 到搜索算法效率的限制,因为它依赖于搜索过程中经验的过于简单的表示,使得发现有效 的工作流程具有挑战性。

AFLOW 也使用代码来表示工作流程,但更进一步,提供了一种称为命名节点的更基本的结 构。该结构包含各种 LLM 调用参数,允许更详细的工作流程表示。我们还介绍了实现预定 义节点组合功能的运算符。同时,AFLOW采用专门设计的MCTS算法进行自动化工作流程 优化,利用树形结构的经验和执行反馈来高效发现有效的工作流程。

## 3 初步

在本节中,我们将首先在第 3.1 节中阐述自动化代理工作流生成问题,然后在第 3.2 节中讨 论 AFLOW 的设计注意事项。对于本节的核心概念,我们在图2中提供了示例解释。

3

[Source page 4]

Prompt: You’re a helpful assistant... Let’s think step by step... Reason and act... Generate answer based on the context... Temperatrue:[0,1]

Models

## Node Operator

Generate Node

Ensemble Node

Review Node

Judge Node

Revise Node

Multi-Agent Debate

History Conditions

Self Refine

Conditions

Self-Consistency Ensemble

...

## Edge

Graph

Code

...

Networks

... ...

<thought>...</thought> <solution>...</solution>

Published as a conference paper at ICLR 2025

图 2:节点、运算符和边的示例。我们演示了节点的可选参数、一些运算符的结构以及边的 常见表示。

![图 2](articles/a56/images/a56-002.png)


## 3.1 问题表述

代理工作流我们将代理工作流W定义为一系列通过边连接的LLM调用节点来定义执行顺序 ,表示为N = {N1, N2, . . . , Ni . . .}。每个节点 Ni 代表 LLM 执行的特定操作,并由以下参 数表征。节点的代码抽象如附录A.2所示。

• 模型 M :在节点 Ni 处调用的特定语言模型。 • Prompt P :在每个节点提供给模型的输入或任务描述。 • 温度 τ :控制节点 Ni 处 LLM 输出随机性的参数。 • 输出格式 F :模型输出的结构化格式(e.g.、xml、json、markdown、raw)。受 Tam 等人的启发,工作流中的节点应提供不同的输出格式。 (2024)。

边 E 表示定义节点关系、控制执行顺序的抽象结构。边 E 可以通过各种结构来表示,例如 :

• 图诸葛等人。 (2024):一种灵活的结构,表示节点之间的分层、顺序或并行关系,允 许复杂的分支工作流程。

• 神经网络(Liu et al., 2023):一种可以表示节点之间复杂的非线性关系的结构,允许 基于输入和反馈的自适应和可学习的工作流程。

• 代码(Hu et al., 2024):一种全面的表示形式,可以表达线性序列、条件逻辑、循环 ,并合并图形或网络结构,为法学硕士提供对工作流程执行的最精确控制。

虽然图结构可以表示工作流关系,但它们需要基本 DAG 之外的复杂扩展(例如 Petri 网、B PMN)才能自然地表达并行执行和条件逻辑。神经网络可以实现自适应转换,但缺乏对工 作流程执行的精确控制。相反,代码表示本质上通过标准编程结构支持所有这些关系。因 此,我们采用代码作为主要边缘结构,以最大限度地提高表现力。

自动工作流程优化给定任务T和评估函数G,工作流程优化的目标是发现最大化G(W, T)的 工作流程W。这可以表述为一个搜索过程,其中算法 A 探索搜索空间 S 以确定最佳工作流 程配置。工作流优化问题的搜索空间 S 包含节点参数和边结构的所有可能配置:

4

[Source page 5]

## Search Result

Task

Identity Check

Fact Check

Analysis

Format

Answer

Question-Answering Workflow

Task

Solution Generate Refine Detail Simplify

Solution

Math Workflow

Task

if ... else ...

False Solution Fix Code

True

Code Generation Workflow

## Search Space

def __call__(self, ...): init_response = await self.generate(...) response = await self.custom(...) if response == 'False': ... else: ... return final_response

Code Represented Edges

if ... else ...

...

False True

Node

PROMPT = """ Think step by step and then answer the question. Question: {question} """

Variable Parameters

Operators

Format

ContextualGenerate

CodeGenerate

Review&Revise

Test Programmer

Ensemble

## Search via AFLOW

Selected Workflow

Candidate Workflow

Expanded Workflow

Global Performance

if max N rounds or no improvement

Soft Mixed Probability Selection

m

LLM-Based Expansion

m

n

Executing Evaluation

m

n

performance

Execute

Experience Backpropagation

m

n Experience

Model Temperature

Output Format

Fixed Parameters

Published as a conference paper at ICLR 2025

图 3:AFLOW 整体框架:通过设置一个由仅具有灵活提示参数的节点、给定的运算符集和 表示边缘的代码组成的搜索空间,AFLOW 在该空间内执行基于 MCTS 的搜索。通过专为 工作流程优化而设计的 MCTS 变体,AFLOW 迭代执行软混合概率选择、基于 LLM 的扩展 、执行评估和经验反向传播的循环,直到达到最大迭代次数或满足收敛标准。

![图 3](articles/a56/images/a56-003.png)


S = {(N, E) | E ∈E},

其中 N = {N(M, τ, P, F) | M ∈M, τ ∈ [0, 1], P ∈P, F ∈F},其中 M, P, F, E 分别表示 可能的语言模型、提示、输出格式和边缘配置的集合。

通过这个公式,工作流优化问题可以表示为:

W = A(S, G, T), W ∗= arg max W ∈S G(W, T),

其中 A 是探索搜索空间 S 的搜索算法,W ∗ 是最大化给定任务 T 的评估函数 G 的最佳工作 流程配置。

## 3.2 流程概述

先前方法的局限性 先前方法 Y ̈uksekg ̈on ̈ul 等人。 (2024);哈塔布等人。 (2024);诸葛 等人。 (2024)工作流优化主要受到其搜索空间有限范围的限制,基于第 3.1 节中的问题 定义。另一项相关工作 ADAS(Hu et al., 2024)在由提示 N(P, T) 和边缘 E 组合组成的更 大空间中进行搜索,但由于其线性启发式搜索算法的效率限制而未能发现有效的工作流程 。

为了解决以前方法的局限性,我们提出了 AFLOW,这是一种新颖的框架,它利用大型语言 模型(LLM)作为蒙特卡罗树搜索(MCTS)变体中的优化器来搜索最佳工作流程。正如 3. 1 节中所讨论的,边可以用图和代码来表示。为了确保 AFLOW 能够探索所有可能的代理工 作流程,我们通过代码表示节点 N 和边 E。具体如图3所示,

5

[Source page 6]

Published as a conference paper at ICLR 2025

AFLOW 使用 MCTS 的变体来迭代探索工作流搜索空间、评估不同的配置并反向传播经验 以完善工作流优化过程。

为了提高实践中的搜索效率,我们通过固定模型 M 、温度 τ 和格式 F 等关键参数来简化搜 索空间。这种简化允许 AFLOW 将搜索主要集中在代码表示的边 E 和提示上。为了有效地 导航这个仍然巨大的搜索空间,我们引入了运算符的概念。这些 Operator 通过将 N 和 E 组 合到统一接口中,封装了常见的代理操作(例如 Ensemble、Review、Revise),从而使 AF LOW 能够更有效地利用。通过使用这些运算符,我们实现了更高效的搜索和简化的工作流 程生成。

形式上,给定一组表示预定义节点组合的算子O,以及通过代码表示的边空间E,优化问题 可以形式化为:

SAFlow = {(P1, . . . , Pn, E, O1, . . . , On) | Pi ∈P, E ∈E, Oi ∈O} (1)

W ∗= AFLOW(SAFlow, G, T) (2)

任务范围和操作在本文中,我们重点关注将 AFLOW 应用于具有数值评估函数的推理任务 。我们从现有文献中提取常见操作并将其定义为操作符集O的一部分。这些操作包括:(1) 生成,(2) 格式化,(3) 审查和修订 Madaan 等。 (2023), (4) Ensemble Wang 等人。 (2022), (5) 钟测试等人。 (2024a)、(6)程序员和(7)自定义作为基本节点构建的默认操作符。算子集O可 以很容易地扩展,以提高各种任务的搜索效率。即使没有任何预定义的运算符,AFLOW 也 可以使用基本的 Custom 运算符构建不同的工作流节点。这些方法之间的效率比较详见第 5. 2 节。为了全面了解运算符,我们在附录 A.4 中提供了它们的详细结构。

## 4 AFLOW的设计细节

AFLOW 的核心概念是采用大型语言模型 (LLM) 作为蒙特卡罗树搜索 (MCTS) 变体中的优 化器来发现有效的工作流程。在我们的 MCTS 结构中,每个树节点代表一个完整的工作流 程,而不是单个 LLM 调用节点,从而能够发现各类问题的通用解决方案。搜索过程通过软 混合概率选择、基于 LLM 的优化扩展、执行评估和经验反向传播的迭代循环进行操作,直 到达到最大迭代或收敛标准。简化示意图如图 3 所示,详细算法流程和理论分析分别参见 附录 A.6 和附录 G。

现有的工作流程优化方法迭代地使用过去的工作流程结构来促使法学硕士发现新的结构。 然而,由于积累过程中的信息丢失(随着输入令牌的增加),这种方法很难指导法学硕士 达到特定的绩效指标。再加上代码的巨大搜索空间,这降低了搜索效率。我们的主要想法 是利用 MCTS 的树结构在 Nmax 轮工作流优化中保留基于工作流的探索体验。当重新审视 工作流程时,我们准确地重用过去的成功经验并避免失败,从而实现有效的工作流程生成 并提高搜索效率。为了防止局部最优,我们引入了一种特殊的选择机制,允许在任何一轮 中从空白模板生成。接下来我们介绍一下AFLOW的完整流程,如算法1所示。

初始化 AFLOW 从模板工作流 W0 开始,它提供了调用节点和运算符的框架。附录 A.3 中 详细介绍的代码模板允许 LLM 优化器只需完成调用函数即可完成工作流程。在开始搜索过 程之前,我们将数据集随机划分为验证集 (20%) 和测试集 (80%),随机种子固定为 42。为 了优化计算效率,AFLOW 在验证数据集上执行空白模板五次。从这些执行中,我们选择分 数表现出高方差的问题子集,这将成为最终的验证集。

选择我们的算法通过评估验证集上的空工作流程来形成初始工作流程。然后根据软混合概 率选择策略不断选择工作流程。 c我们提出了这种工作流程优化策略:将统一和基于分数相 结合

6

[Source page 7]

Published as a conference paper at ICLR 2025

## Algorithm 1 Algorithm of AFLOW: Detailed implementation Require: Evaluator G, Dataset D, Operators O Ensure: Optimized Workflow W ∗

1: Initialize W0, split D into DV and DT 2: W ∗←W0 3: for iteration ←1 to Nmax do 4: workflow ←Select(tree) ▷Using soft mixed probability strategy 5: child.workflow ←Expand(workflow, O) ▷LLM-based expansion 6: score ←Evaluate(child.workflow, G, DV ) ▷Multiple runs for robustness 7: Backpropagate(child.workflow, score) ▷Update experience and scores 8: Update W ∗if improved 9: if ConvergenceCriteriaMet() then break 10: end if 11: end for 12: return W ∗

从 top-k 工作流程和初始工作流程中进行选择的加权概率分布,其中包括初始工作流程可确 保持久探索能力,同时避免局部最优。该选择策略的公式如下:

Pmixed(i) = λ · 1 n + (1 −λ) · exp(α · (si −smax)) �n j=1 exp(α · (sj −smax)), (3)

其中,n 是工作流程数量, si 是工作流程 i 的分数, smax 是最高分数, α (0.4) 控制分数影响 ,λ (0.2) 平衡探索和利用.

扩展 在扩展阶段,我们采用LLM作为优化器来创建新的工作流程,优化提示如附录A.1所示 。优化器利用所选工作流的经验来生成新的提示或通过更改代码来修改节点连接,从而产 生新的工作流。具体来说,为了最大限度地从过去的迭代中发现见解,体验包括所选工作 流程的所有修改及其相应的改进或失败,以及精确的预测日志和预期输出。

由于推理任务中具有明确的评估功能,评估 AFLOW 直接执行工作流程以获取反馈。我们 在验证集上测试每个生成的工作流程 5 次,计算平均值和标准差。虽然这会增加每次迭代 的成本,但它为优化器提供了更准确的反馈。这种精度提高了搜索效率,最终减少了获得 有效解决方案所需的迭代次数。

反向传播执行后,我们记录:(1)工作流的性能,(2)优化器对其父工作流的修改,以 及(3)相对于其父工作流的优化成功。该信息存储在经验中并传播回父工作流程,而性能 分数则添加到全局记录中以供选择。

终止条件我们实施提前停止以减少不必要的执行成本:如果前k个平均得分在连续n轮中没 有显示出任何改进,或者在N总轮之后,则过程终止。有关算法详细信息,请参阅附录 A.6 。

## 5个实验

## 5.1 实验设置

数据集 我们在实验中使用了六个公共基准。遵循工作流程优化中的既定实践(Saad-Falcon et al., 2024;Hu et al., 2024),我们使用 1:4 的比例将数据分为验证集和测试集。具体来说 ,我们使用 GSM8K(Cobbe 等人,2021)、HumanEval(Chen 等人,2021)和 MBPP(Au stin 等人,2021)的完整数据集。对于 HotpotQA(Yang 等人,2018)和 DROP(Dua 等人 ,2019),我们随机选择 1,000 个样本,与(Hu 等人,2024;Shinn 等人,2023)一致。对 于 MATH (Hendrycks et al., 2021) 数据集,我们遵循 (Hong

7

[Source page 8]

Published as a conference paper at ICLR 2025

et al., 2024a) 从四种典型问题类型(组合与概率、数论、初级代数、初级微积分)中选择了 617 个问题,难度级别为 5。

基线 我们将 AFLOW 发现的工作流程与手动设计的 LLM 方法进行比较,包括 IO(直接 LL M 调用)、思想链(Wei 等人,2022)、自我一致性 CoT(5 个答案)(Wang 等人,2022 )、MultiPersona Debate(Wang 等人,2024a)、Self-Refine(最多 3 轮迭代)(Madaan 等 人, 2023)和 MedPrompt(3 个答案和 5 票)(Nori 等人,2023)。我们还与自动工作流 程优化方法 ADAS 设计的工作流程进行了比较(Hu et al., 2024)。

实施细节 AFLOW 利用不同的模型进行优化和执行。我们采用 Claude-3.5-sonnet (Anthropic, 2024) 作为优化器并使用模型:DeepSeek-V2.5 (Deepseek, 2024)、GPT-4o-mini-0718 (OpenAI , 2024b)、Claude-3.5-sonnet-0620 (Anthropic, 2024)、GPT-4o-0513 (OpenAI, 2024a)) 作为执行 人。所有模型均通过 API 访问。我们将 DeepSeek-V2.5 的温度设置为 1,将其他型号设置为 0。我们将 AFLOW 的迭代轮数设置为 20。对于 ADAS,我们使用 Claude-3.5-sonnet 作为优 化器,GPT-4o-mini 作为执行器,迭代轮数设置为 30。

指标。对于 GSM8K 和 MATHlv5∗,我们将求解率 (%) 报告为主要指标。对于 HumanEval 和 MBPP,我们报告了 (Chen et al., 2021) 中提出的 pass@1 指标来评估代码准确性。对于 Hotp otQA 和 DROP,我们报告 F1 分数。此外,对于所有数据集,我们通过跟踪令牌使用情况 来构建帕累托前沿来计算成本,直观地展示不同方法之间的性能成本权衡。

## 5.2 实验结果与分析

主要结果主要实验结果如表1所示,证明了AFLOW的有效性。 AFLOW 优化的工作流程平 均优于所有手动设计的方法 5.7%,超过当代自动工作流程优化工作 19.5%。在 QA、代码 和数学领域的六个数据集上,AFLOW 的平均性能达到 80.3%,标志着该方法的能力和可用 性。值得注意的是,与类似的工作相比,AFLOW 在更具挑战性的任务上表现更好,在 MA THlv5∗ 和 MBPP 任务上比 ADAS 提高了 57%,展示了模型在复杂数据集上的鲁棒性。

表 1:在 QA、代码和数学场景中手动设计的方法与自动工作流优化方法生成的工作流之间 的性能比较。所有方法均在划分的测试集上使用 GPT-4o-mini 执行,我们测试了 3 次并报 告其平均值。

Method Benchmarks Avg. HotpotQA DROP HumanEval MBPP GSM8K MATH IO (GPT-4o-mini) 68.1 68.3 87.0 71.8 92.7 48.6 72.8 CoT (Wei et al., 2022) 67.9 78.5 88.6 71.8 92.4 48.8 74.7 CoT SC (5-shot) (Wang et al., 2022) 68.9 78.8 91.6 73.6 92.7 50.4 76.0 MedPrompt (Nori et al., 2023) 68.3 78.0 91.6 73.6 90.0 50.0 75.3 MultiPersona (Wang et al., 2024a) 69.2 74.4 89.3 73.6 92.8 50.8 75.1 Self Refine (Madaan et al., 2023) 60.8 70.2 87.8 69.8 89.6 46.1 70.7 ADAS (Hu et al., 2024) 64.5 76.6 82.4 53.4 90.8 35.4 67.2 Ours 73.5 80.6 94.7 83.4 93.5 56.2 80.3

为了探讨AFLOW搜索的工作流是否与模型无关,我们使用GPT-4o-mini和DeepSeek-V2.5作 为执行LLM来搜索不同结构的有效工作流,结果如表2所示。当将这些工作流应用于其他模 型时,绝大多数表现出比基线更强的性能,展示了AFLOW发现的工作流的通用性。同时, 我们观察到,与使用 GPT-4o-mini 本身发现的工作流程相比,使用 DeepSeek-V2.5 识别的工 作流程在 GPT-4o-mini 上的表现明显较弱。这表明不同的语言模型需要不同的工作流程才 能实现最佳性能。

成本分析 我们使用 GPT-4o-mini 和 DeepSeek-V2.5 作为执行 LLM,展示了基线与 AFLOW 发现的前三个工作流程之间的性能和成本比较。对具有不同功能和价位的四种型号进行了 比较。

8

[Source page 9]

Cost ($) in Log Scale

HumanEval 帕累托前沿的散点图

(%

)

Published as a conference paper at ICLR 2025

表 2:手动设计的方法与 AFLOW 使用两个执行器 LLM 生成的工作流程之间的性能比较: GPT-4o-mini(“我们的”)和 DeepSeek-V2.5(“我们的*”)。所有工作流程均在人性化 测试集上进行了三次测试,并报告了平均结果。 “MP”表示“MedPrompt”(Nori 等人, 2023),“MPD”表示“MultiPersona Debate”(Wang 等人,2024a)。结果表明,通过 A FLOW 获得的工作流程具有很强的可移植性。

Model Methods IO CoT CoT SC MP MPD SR Ours Ours∗

GPT-4o-mini 87.0 88.6 91.6 91.6 89.3 87.8 94.7 90.8 DeepSeek-V2.5 88.6 89.3 88.6 88.6 89.3 90.0 93.9 94.7 GPT-4o 93.9 93.1 94.7 93.9 94.7 91.6 96.2 95.4 Claude-3.5-sonnet 90.8 92.4 93.9 91.6 90.8 89.3 95.4 94.7

图 4:成本是指执行分割后的 HumanEval 测试集的总费用。 AFLOW(执行模型)是指AFL OW使用执行模型来获取反馈而发现的工作流程。图例中的颜色代表用于执行测试数据集中 每个工作流程的 LLM。该图的具体数值可以在附录D中找到。

![图 4](articles/a56/images/a56-004.png)


结果表明,AFLOW 可以识别允许较弱模型在成本效益帕累托前沿上优于较强模型的工作流 程。这一突破有效地消除了代理工作流程在各个领域广泛应用的障碍。通过自动设计有效 的代理工作流程,AFLOW 消除了以前所需的人力成本。此外,与更强大的模型相比,以更 低的成本实现卓越性能的能力为广泛采用开辟了进一步的可能性。

消融研究我们引入算子作为人类设计的努力来提高搜索效率。针对 GSM8K 的消融研究( 图 5)表明,运营商帮助 AFLOW 更高效地发现更好的工作流程,实现渐进式改进。值得注 意的是,即使没有操作员,AFLOW 也能保持强劲的性能 (93.1%),超越手动设计。值得注 意的是,AFLOW 可以自主开发无需操作员的集成式结构,展示了其独立工作流程设计的能 力,标志着朝着完全自动化迈出了重要一步。详细信息参见附录 B。

案例研究 AFLOW 演示了一个清晰的迭代过程,如图 6 所示,说明了它如何从空白模板( 仅包含单个节点,没有提示)演变为图 5(B) 所示的结构。在每次迭代中,AFLOW 都采用 单步修改,这意味着它要么添加一个运算符(第 2、3 轮),要么对提示进行有针对性的修 改(第 8、10 轮)。在不成功的探索轮次中,AFLOW 引入了自定义审核节点,该节点直接 修改通过复杂流程生成的答案,无需额外推理(第 5 轮),从而降低了准确性。在第 14 轮 中,AFLOW 试图重新表述问题,但过度关注“折扣”信息,导致准确性下降。这个迭代过 程展示了基于树的搜索如何允许 AFLOW 进一步优化已知路径,同时保留

9

[Source page 10]

## (A) (B)

async def __call__(self, problem: str): """ Implementation of the graph """ solutions = [] for _ in range(5): # Generate 5 solutions solution = await self.custom( input=problem, instruction=MATH_SOLVE_PROMPT ) solutions.append(solution['response'])

final_solution = await self.sc_ensemble( solutions=solutions, problem=problem ) # Add a verification step using Programmer operator verification = await self.programmer( problem=problem, analysis=final_solution['response'] )

if verification['output']: return verification['output'], self.total_cost else: return final_solution['response'], self.total_cost

## The Code Represented Workflow of GSM8K The Test and Validation Curve of GSM8K

## Iteration Round

S o

lv e

R a

te

(%

)

94

92

90

88

86

84

82

80

78

1

10

8

5 3

4 2

12

13

14

15 16

Score: 0.8591 Score: 0.8872

Modification:Add a ScEnsemble operator. Score: 0.9160

Modification:Add a review step using the Programmer operator.

6

7

9 Score: 0.9333

Modification:Modify the custom prompt for formatting the final answer.

Score: 0.9352

Modification:Modify the custom prompt for reasoning and checking step by step.

round in the optimal path round out of the optimal path

MATH_SOLVE_PROMPT = """ ...Provide a clear and concise final answer. ... Ensure that your final answer is a single numerical value without any units or additional text. Do not include any explanatory text with your final answer, just the number itself... """

MATH_SOLVE_PROMPT = """ ...Double-check your calculations and reasoning at each step. Verify your solution by plugging it back into the original problem or using an alternative method if possible. ... Show each step of your solution process clearly. ... """

## Published as a conference paper at ICLR 2025

图 5:(A) AFLOW 在有和没有操作员的情况下生成的验证集和测试集在 GSM8K 上的最高 性能曲线比较。与其他数据集相比,GSM8K具有更大的数据量,这意味着相同百分比的改 进意味着正确解决的样本有更大的增加,避免了由于数据量较小而影响比较的改进波动; ( B):AFLOW 在 GSM8K 数据集上发现的性能最佳工作流程的代码。

![图 5](articles/a56/images/a56-005.png)


## 图 6:GSM8K 上 AFLOW 的树形结构迭代过程:我们突出显示从初始轮(第 1 轮)到性能 最佳工作流程的路径,报告每个节点的分数及其相对于前一个节点的修改。两侧提示中的 紫色部分代表了本次迭代的主要提示修改。

![图 6](articles/a56/images/a56-006.png)


## 探索新事物的能力。在 MBPP 数据集上,AFLOW 发现了与当前手动设计的工作流程类似 的结构,例如由法学硕士生成和执行测试,如 Ridnik 等人所见。 (2024)。附录 B 中介绍 了工作流程和更多发现的结果,附录 C 中介绍了完整的优化过程。

## 6 结论

本文介绍了 AFLOW,一种用于自动化工作流程优化的新颖框架。我们全面阐述了自动化工 作流程优化问题,为未来的研究奠定了基础结构。 AFLOW 利用蒙特卡罗树搜索和代码表 示的工作流程来有效地导航可能工作流程的巨大搜索空间。我们在六个基准测试中的实验 证明了 AFLOW 的有效性,它的性能优于手动设计的方法和现有的自动优化方法。消融研 究表明,即使没有预先定义的运算符,AFLOW 也可以自主发现有效的结构。重要的是,A FLOW 使较弱的模型在成本效益的帕累托前沿上优于较强的模型。我们在附录 F 中进一步 讨论了 AFLOW 在不同领域的潜在应用,这可能会彻底改变跨领域代理工作流程的采用。 这些结果凸显了 AFLOW 在增强法学硕士解决问题能力、同时优化计算成本方面的潜力。

## 10

[Source page 11]

Published as a conference paper at ICLR 2025

致谢

本文得到国家自然科学基金(62402409)、广州市大数据智能重点实验室(2023A03J0012 )、广东省基础与应用基础研究基金(2023A1515110545)、广州市基础与应用基础研究基 金(2025A04J3935)和广州市-香港科技大学(广州)联合资助项目的资助(2025A03J3714 )。

参考

人为的。介绍克劳德 3.5 十四行诗。 https://www.anthropic.com/news/claude-3-5-sonnet,2024 年。

Jacob Austin、Augustus Odena、Maxwell I. Nye、Maarten Bosma、Henryk Michalewski、Dav id Dohan、Ellen Jiang、Carrie J. Cai、Michael Terry、Quoc V. Le 和 Charles Sutton。使用大 型语言模型进行程序综合。 CoRR,abs/2108.07732,2021。

马克·陈、Jerry Tworek、Jun Heewoo、袁启明、Henrique Pond ́e de Oliveira Pinto、Jared Kapl an、Harri Edwards、Yuri Burda、Nicholas Joseph、Greg Brockman、Alex Ray、Raul Puri、G retchen Krueger、Michael Petrov、Heidy Khlaaf、Girish Sastry、Pamela Mishkin、Brooke Cha n、Scott Gray、Nick Ryder、Mikhail巴甫洛夫、Alethea Power、Lukasz Kaiser、Mohammad Bavarian、Clemens Winter、Philippe Tillet、Felipe Petroski Such、Dave Cummings、Matthias Plappert、Fotios Chantzis、Elizabeth Barnes、Ariel Herbert-Voss、William Hebgen Guss、Ale x Nichol、Alex Paino、Nikolas Tezak、Jie Tang、Igor Babuschkin、Suchir Balaji、尚塔努·杰 恩、威廉·桑德斯、克里斯托弗·黑塞、安德鲁·N·卡尔、扬·雷克、约书亚·阿希亚姆、韦丹特· 米斯拉、埃文·森川、亚历克·雷德福、马修·奈特、迈尔斯·布伦戴奇、米拉·穆拉蒂、凯蒂·梅 尔、彼得·韦林德、鲍勃·麦格鲁、达里奥·阿莫迪、萨姆·麦坎迪什、伊利亚·苏茨克弗和沃伊 切赫·扎伦巴。评估在代码上训练的大型语言模型。 CoRR,abs/2107.03374,2021。

Karl Cobbe、Vineet Kosaraju、Mohammad Bavarian、Mark Chen、Heewoo Jun、Lukasz Kaise r、Matthias Plappert、Jerry Tworek、Jacob Hilton、Reiichiro Nakano、Christopher Hesse 和 Jo hn Schulman。培训验证员解决数学应用题。 arXiv preprint arXiv:2110.14168,2021 年。

戴艳琪、胡焕然、王雷、金胜杰、陈旭、陆志武。 Mmrole:用于开发和评估多模式角色扮 演代理的综合框架。 arXiv preprint arXiv:2408.04203,2024 年。

深探。 DeepSeek-V2.5。 https://huggingface.co/deepseek-ai/DeepSeek-V2。 2024 年 5 月。

Dheeru Dua、王一中、Pradeep Dasigi、Gabriel Stanovsky、Sameer Singh 和 Matt Gardner。 D ROP:阅读理解基准,需要对段落进行离散推理。在NAACL-HLT (1)中,第2368-2378页。 计算语言学协会,2019。

克里斯塔·费尔南多 (Chrisantha Fernando)、迪伦·巴纳斯 (Dylan Banarse)、亨利克·米查勒夫 斯基 (Henryk Michalewski)、西蒙·奥辛德罗 (Simon Osindero) 和蒂姆·罗克特 (Tim Rockt ̈asche l)。 Promptbreeder:通过快速进化进行自我参照的自我完善。在ICML中。 OpenReview.net ,2024 年。 Dan Hendrycks、Collin Burns、Saurav Kadavath、Akul Arora、Steven Basart、Eric Tang、Da wn Song 和 Jacob Steinhardt。使用数学数据集衡量数学问题的解决能力。在 Thirty-fifth Conference on Neural Information Processing Systems Datasets and Benchmarks Track (Round 2),2021 年。

洪思瑞、林宜章、刘邦、刘邦邦、吴斌浩、李丹阳、陈嘉琪、张嘉译、王金林、张莉、张 令耀、杨敏、诸葛名臣、郭太成、周拓、伟涛、王文一、唐相如、卢向涛、郑夏武、梁新 兵、费亚英、程宇恒、徐宗泽和吴成林。数据解释器:数据科学的法学硕士代理人。 CoRR ,abs/2402.18679,2024a。

洪思瑞、诸葛名臣、陈乔纳森、郑夏武、程宇恒、王金林、张策耀、王自立、邱嘉诚、林 紫娟、周立阳、冉晨宇、肖凌峰、吴成林和 J ̈urgen Schmidhuber。 Metagpt:多代理协作框 架的元编程。在ICLR中。 OpenReview.net,2024b。

11

[Source page 12]

Published as a conference paper at ICLR 2025

胡盛然、卢聪和杰夫·克鲁恩。代理系统的自动化设计。 arXiv preprint arXiv:2408.08435,2 024 年。Omar Khattab、Arnav Singhvi、Paridhi Maheshwari、Zhiyuan 张、Keshav Santhanam 、Sri Vardhamanan、Saiful Haq、Ashutosh Sharma、Thomas T. Joshi、Hanna Moazam、Heath er Miller、Matei Zaharia 和 Christopher Potts。 Dspy:将声明性语言模型调用编译到最先进 的管道中。在The Twelfth International Conference on Learning Representations, ICLR 2024, Vienna, Austria, May 7-11, 2024中。 OpenReview.net,2024。李博彦、罗玉宇、柴成亮 、李国亮和唐南。自然语言到 SQL 的曙光:我们准备好了吗? Proc. VLDB Endow.,17(11) :3318–3331,2024a。李泽龙、徐淑媛、梅凯、华文月、Balaji Rama、Om Raheja、王浩、 朱鹤和张永峰。 Autoflow:大型语言模型代理的自动工作流程生成。 CoRR,abs/2407.1282 1,2024b。刘新宇、沉书宇、李博彦、马培贤、蒋润志、罗玉宇、张雨欣、范菊、李国良 和唐南。大型语言模型 NL2SQL 调查:我们在哪里,我们要去哪里? CoRR,abs/2408.0510 9,2024。刘子君、张彦哲、李鹏、刘杨和杨迪一。动态 llm-agent 网络:具有代理团队优化 的 llm-agent 协作框架。 arXiv preprint arXiv:2310.02170,2023。罗玉宇,秦学迪,唐南, 李国良。 Deepeye:迈向自动数据可视化。在 ICDE 中,第 101-112 页。 IEEE 计算机协会 ,2018 年。Aman Madaan、Niket Tandon、Prakhar Gupta、Skyler Hallinan、Luyu Gau、Sara h Wiegreffe、Uri Alon、Nouha Dziri、Shrimai Prabhumoye、Yiming Yang 等。自我细化:通 过自我反馈进行迭代细化。 Thirty-seventh Conference on Neural Information Processing Systems,2023 年。牛博野、宋 一廖、连凯、沉一凡、姚宇、张昆和刘铜良。流程:模块化代理工作流程自动化,2025 年 。URL https://arxiv.org/abs/2501。 07834. Harsha Nori、Yin Tat Lee、Sheng Zhu、Dean Carig nan、Richard Edgar、Nicol`o Fusi、Nicholas King、Jonathan Larson、Yuanzhi Li、Weishung L iu、Renqian Luo、Scott Mayer McKinney、Robert Osazuwa Ness、Hoifung Poon、Taoqin、N aoto Usuyama、Chris White 和 Eric Horvitz。通用基础模型能否胜过专用调整?医学案例研 究。 CoRR,abs/2311.16452,2023。OpenAI。你好 gpt-4o。 https://openai.com/index/hello-g pt-4o/,2024a。开放人工智能。 GPT-4o mini:推进经济高效的智能。 https://openai.com/ind ex/gpt-4o-mini-advancing-cost-efficient-intelligence/,2024b。乔硕飞、方润南、邱志松、王晓 斌、张宁宇、蒋勇、谢鹏军、黄飞和陈华军。对代理工作流程生成进行基准测试,2025 年 。URL https://arxiv.org/abs/2410.07869。塔尔·里德尼克、戴迪·克雷多和伊塔玛·弗里德曼。 使用 alphacodium 生成代码:从提示工程到流程工程。 CoRR,abs/2401.08500,2024。Jon Saad-Falcon、Adrian Gamarra Lafuente、Shlok Natarajan、Nahum Maru、Hristo Todorov、Eta sh Guha、E. Kelly Buchanan、Mayee Chen、Neel Guha、Christopher R ́e 和 Azalia Mirhoseini 。 Archon:推理时间技术的架构搜索框架。 arXiv preprint arXiv:2409.15254,2024 年。Noa h Shinn、Federico Cassano、Ashwin Gopinath、Karthik Narasimhan 和 Shunyu Yao。反射: 具有言语强化学习的语言代理。在 NeurIPS,2023 年。

12

[Source page 13]

Published as a conference paper at ICLR 2025

Chan Hee Song、Brian M Sadler、Jiaman Wu、Wei-Lun Chao、Clayton Washington 和 Yu Su 。 Llm-planner:针对具有大型语言模型的具体代理的少镜头基础规划。在 2023 IEEE/CVF International Conference on Computer Vision (ICCV)中,第2986-2997页。 IE EE 计算机学会,2023。孙宏达、徐伟凯、刘伟、栾建、王斌、尚硕、温继荣和严睿。从不 确定性到确定性:利用大型语言模型增强逻辑推理能力。 arXiv preprint arXiv:2310.18659, 2023。孙一友、胡俊杰、程伟和陈海峰。聊天机器人遇见管道:用明确的有限自动机增强 大型语言模型。 arXiv preprint arXiv:2402.04411,2024。谭志锐、吴成光、蔡依林、林杰彦 、李洪毅和陈云农。让我畅所欲言吗?格式限制对大型语言模型性能影响的研究。 CoRR, abs/2408.02442,2024。Nan Tang、Chenyu Yang、Ju Fan、Lei Cao、Yuyu Luo 和 Alon Y. H alevy。 Verifai:经过验证的生成式人工智能。在CIDR中。 www.cirddb.org,2024。Guanzhi Wang、Yuqi Xie、Yunfan Jiang、Ajay Mandlekar、Chaowei Shaw、Yuke Zhu、Linxi Fan 和 Anima Anandkumar。 Voyager:具有大型语言模型的开放式实体代理。 arXiv preprint arXiv:2305.16291,2023。Xuezhi Wang、Jason Wei、Dale Schuurmans、Quoc V Le、Ed H Chi、Sharan Narang、Aakanksha Chowdhery 和 Denny Zhou。自我一致性改善了 语言模型中的思维链推理。 The Eleventh International Conference on Learning Representations ,2022 年。王振海龙、毛绍光、吴文山、葛涛、魏福如、吉恒。释放大型语言模型中新兴 的认知协同作用:通过多人自我协作来解决任务的代理。 Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers),第 257–279 页,2024a。王子龙、张浩、李春亮、Julian Martin Eisenschlos、Vincen t Perot、王子峰、Lesly Miculicich、Yasuhisa Fujii、Jingbo Shang、Chen-Yu Lee 等。 Chain-o f-table:在推理链中不断演化表以实现表理解。在 The Twelfth International Conference on Learning Representations,2024b。 Jason Wei、王学智、Dale Schuurmans、Maarten Bosma、 Fei Xia、Ed Chi、Quoc V Le、Denny Zhou 等。思维链提示引发大型语言模型中的推理。 Advances in Neural Information Processing Systems,35:24824–24837,2022。谢健,张凯, 陈江杰,朱廷辉,楼仁泽,田远东,肖阳华,苏宇。 Travelplanner:使用语言代理进行现 实世界规划的基准。在 Forty-first International Conference on Machine Learning,2024a。谢 玉鹏,罗玉玉,李国良,唐南。 Haichart:人类和人工智能配对的可视化系统。 Proc. VLDB Endow.,17(11):3178–3191,2024b。徐一恒,苏宏进,陈星,米博宇,刘谦, 石伟佳,惠斌源,周范,刘一涛,谢天宝,等。狐猴:协调语言代理的自然语言和代码。 The Twelfth International Conference on Learning Representations,2024 年。Chengrun Yang、 Xuezhi Wang、Yifeng Lu、Hanxiao Liu、Quoc V. Le、Denny Zhou 和 Xinyun Chen。作为优 化器的大型语言模型。在ICLR中。 OpenReview.net,2024a。杨凌、余兆晨、张天军、曹诗 一、徐敏凯、张文涛、Joseph E Gonzalez 和崔斌。思想缓冲区:使用大型语言模型进行思 想增强推理。 arXiv preprint arXiv:2406.04271,2024b。杨志林、齐鹏、张赛正、Yoshua Be ngio、William W. Cohen、Ruslan Salakhutdinov 和 Christopher D. Manning。 Hotpotqa:用于 多样化、可解释的多跳问答的数据集。在EMNLP中,第2369-2380页。计算语言学协会,20 18。

13

[Source page 14]

Published as a conference paper at ICLR 2025

叶依琳、郝佳宁、侯逸涵、王展、肖诗诗、罗玉玉和曾伟。用于可视化的生成人工智能: 最先进的技术和未来的方向。 Vis. Informatics, 8(1):43–66, 2024。余俊驰、何冉、应志涛。 思想传播:使用大型语言模型进行复杂推理的类比方法。 The Twelfth International Conference on Learning Representations,2023 年。Mert Y ̈uksekg ̈on ̈ ul、Federico Bianchi、Joseph Boen、Sheng Liu、Zhi Huang、Carlos Guestrin 和 James Zou。 Textgrad:通过文本自动“区分”。 CoRR,abs/2406.07496,2024。张桂斌、岳彦伟、李志 勋、Sukwon Yun、Guan Cheng Wan、Kun Wang、Dawei Cheng、Jeffrey Xu Yu和Tianlong C hen。少说废话:基于 llm 的多代理系统的经济通信管道。 arXiv preprint arXiv:2410.02506, 2024a。张贵斌、岳彦伟、孙相国、万冠城、于苗、方俊峰、王坤和程大伟。 G-designer: 通过图神经网络构建多代理通信拓扑。 arXiv preprint arXiv:2410.11782,2024b。张嘉译、 赵闯、赵一涵、于朝阳、何明和范建平。移动专家:移动设备中支持动态工具的代理团队 。 CoRR,abs/2407.03913,2024c。郑连民、蒋伟林、盛英、庄思源、吴章浩、庄永浩、林 子、李卓涵、李大成、邢伟等。使用 mt-bench 和聊天机器人竞技场对 llm 进行评判。 Advances in Neural Information Processing Systems,36:46595–46623,2023。李忠,王子龙 ,商静波。像人类一样调试:通过逐步验证运行时执行的大型语言模型调试器。 ACL (Findings),第 851–870 页。计算语言学协会,2024a。钟其黄、王康、徐子阳、刘菊华 、丁亮、杜波、陶大成。在 gsm8k 上实现 97%:深入理解问题使 llms 成为完美的推理机。 arXiv preprint arXiv:2404.14963,2024b。 Andy Zhou、Kai Yan、Michal Shlapentokh-Rothma n、王浩瀚和王玉雄。语言代理树搜索统一了语言模型中的推理、行动和规划。在 Forty-first International Conference on Machine Learning,2024a。周王春树、欧一新、丁盛伟、李龙、 吴家龙、王天南、陈嘉敏、王帅、徐晓华、张宁宇、陈华君和江雨辰。符号学习使代理能 够自我进化。 CoRR,abs/2406.18532,2024b。周宣和、李国良、刘志远。 LLM 为 dba。 arXiv preprint arXiv:2308.05481,2023。朱宜章,杜诗银,李博彦,罗玉玉,唐南。大型语 言模型是优秀的统计学家吗? NeurIPS,2024 年。Mingchen Zhuge、Haozhe Liu、Francesco Faccio、Dylan R Ashley、R ́obert Csord ́as、Anand Gopalakrishnan、Abdullah Hamdi、Hasan A bed Al Kader Hammoud、Vincent Herrmann、Kazuki Irie 等。基于自然语言的心灵社会中的 心灵风暴。 arXiv preprint arXiv:2305.17066,2023。诸葛明臣、王文一、Louis Kirsch、Fran cesco Faccio、Dmitrii Khizbullin 和 J ̈urgen Schmidhuber。 Gptswarm:作为可优化图的语言代 理。在 Forty-first International Conference on Machine Learning,2024 年。

14

[Source page 15]

## Published as a conference paper at ICLR 2025

## 附录

## A.1 基于 LLM 的扩展:提示 LLM 优化器

## 工作流程优化提示

## A.2 节点基本结构

## Node structure

class ActionNode: async def fill(self, context, llm, schema...): """ :param context: Everything we should know when filling node. :param llm: Large Language Model with pre-defined system message. :param schema: json/markdown/xml, determine example and output format. - raw: free form text - json: it's easy to open source LLM with json format - markdown: when generating code, markdown is always better - xml: its structured format is advantageous for constraining LLM outputs """ ... return self

## A.3 工作流程的基本结构

## Workflow structure

DatasetType = Literal["HumanEval", "MBPP", "GSM8K", "MATH", "HotpotQa", "DROP"]

class Workflow: def __init__( self, name: str, llm_config, dataset: DatasetType, ) -> None: self.name = name self.dataset = dataset self.llm = create_llm_instance(llm_config) self.llm.cost_manager = CostManager()

## 15

[Source page 16]

## Published as a conference paper at ICLR 2025

async def __call__(self, problem: str): """ Implementation of the workflow """ raise NotImplementedError("This method should be implemented by the subclass")

## A.4 操作员

## 运营商

class ContextualGenerate(Operator): async def __call__(self, problem, context, mode: str = None): prompt = CONTEXTUAL_GENERATE_PROMPT.format(problem_description=problem, thought=context) �→ fill_kwargs = {"context": prompt, "llm": self.llm} if mode: fill_kwargs["mode"] = mode node = await ActionNode.from_pydantic(GenerateOp).fill(**fill_kwargs) response = node.instruct_content.model_dump() return response

class CodeGenerate(Operator): async def __call__(self, problem, function_name, mode: str = None): prompt = GENERATE_CODEBLOCK_PROMPT.format(problem_description=problem) fill_kwargs = {"context": prompt, "llm": self.llm, "function_name": function_name} �→ if mode: fill_kwargs["mode"] = mode node = await ActionNode.from_pydantic(CodeGenerateOp).fill(**fill_kwargs) response = node.instruct_content.model_dump() return response

class Format(Operator): async def __call__(self, problem, solution, mode: str = None): prompt = FORMAT_PROMPT.format(problem_description=problem, solution=solution) fill_kwargs = {"context": prompt, "llm": self.llm} if mode: fill_kwargs["mode"] = mode node = await ActionNode.from_pydantic(FormatOp).fill(**fill_kwargs) response = node.instruct_content.model_dump() return response

class Review(Operator): async def __call__(self, problem, solution, mode: str = None): prompt = REVIEW_PROMPT.format(problem_description=problem, solution=solution, criteria=self.criteria) �→ fill_kwargs = {"context": prompt, "llm": self.llm} if mode: fill_kwargs["mode"] = mode node = await ActionNode.from_pydantic(ReviewOp).fill(**fill_kwargs) response = node.instruct_content.model_dump() return response

class Revise(Operator): async def __call__(self, problem, solution, feedback, mode: str = None): prompt = REVISE_PROMPT.format(problem_description=problem, solution=solution, feedback=feedback) �→ fill_kwargs = {"context": prompt, "llm": self.llm} if mode: fill_kwargs["mode"] = mode node = await ActionNode.from_pydantic(ReviseOp).fill(**fill_kwargs) response = node.instruct_content.model_dump() return response

class Ensemble(Operator): async def __call__(self, solutions: List[str], problem: str, mode: str = None): answer_mapping = {} solution_text = "" for index, solution in enumerate(solutions): answer_mapping[chr(65 + index)] = index solution_text += f"{chr(65 + index)}: \n{str(solution)}\n\n\n"

## 16

[Source page 17]

## Published as a conference paper at ICLR 2025

prompt = ENSEMBLE_PROMPT.format(solutions=solution_text, problem_description=problem) �→ fill_kwargs = {"context": prompt, "llm": self.llm} if mode: fill_kwargs["mode"] = mode node = await ActionNode.from_pydantic(EnsembleOp).fill(**fill_kwargs) response = node.instruct_content.model_dump()

answer = response.get("solution_letter", "") answer = answer.strip().upper()

return {"solution": solutions[answer_mapping[answer]]}

class Test(Operator): def exec_code(self, solution, entry_point): fail_cases = [] ... if fail_cases != []: return fail_cases else: return "no error"

async def __call__(self, problem, solution, entry_point, test_loop: int = 3): for _ in range(test_loop): result = self.exec_code(solution, entry_point) if result == "no error": return {"result": True, "solution": solution} elif "exec_fail_case" in result: result = result["exec_fail_case"] prompt = REFLECTION_ON_PUBLIC_TEST_PROMPT.format( problem=problem, solution=solution, exec_pass=f"executed unsuccessfully, error: \n {result}", test_fail="executed unsucessfully", ) node = await ActionNode.from_pydantic(ReflectionTestOp).fill(context=prompt, llm=self.llm, mode="code_fill") �→ �→ response = node.instruct_content.model_dump() solution = response["reflection_and_solution"] else: ... result = self.exec_code(solution, entry_point) if result == "no error": return {"result": True, "solution": solution} else: return {"result": False, "solution": solution}

class Programmer(Operator): async def exec_code(code, timeout=180): def run_code(): try: global_namespace = {}

exec(code, global_namespace) except ...

done_event = threading.Event() result = ["Error", "subprocess error"]

def wrapper(): nonlocal result result = run_code() done_event.set()

with concurrent.futures.ThreadPoolExecutor(max_workers=1) as executor: future = executor.submit(wrapper) try: if done_event.wait(timeout=timeout): return result else: future.cancel() return "Error", "Exceed time limit" finally: executor.shutdown(wait=False)

async def code_generate(self, problem, analysis, feedback, mode): prompt = PYTHON_CODE_VERIFIER_PROMPT.format(problem=problem, analysis=analysis, feedback=feedback) �→

## 17

[Source page 18]

## Published as a conference paper at ICLR 2025

fill_kwargs = {"context": prompt, "llm": self.llm, "function_name": "solve"} if mode: fill_kwargs["mode"] = mode node = await ActionNode.from_pydantic(CodeGenerateOp).fill(**fill_kwargs) response = node.instruct_content.model_dump() return response

async def __call__(self, problem: str, analysis: str = "None"): code = None for i in range(3): code = await self.code_generate(problem, analysis, feedback, mode="code_fill") �→ code = code["code"] status, output = await self.exec_code(code) if status == "Success": return {"code": code, "output": output} else: ... return {"code": code, "output": "error"}

提供预定义算子可以有效提升AFLOW的搜索效率。我们实现了六种常见的运算符结构,包 括:生成(上下文、代码)、格式、审查和修订、集成、测试和程序员。对于Test Operator ,我们使用数据集的公共测试数据集作为测试数据。对于像MBPP这样不提供公共测试数据 集的数据集,我们遵循Zhong等人的设置。 (2024a),我们使用每个问题的第一个测试用例 作为公共测试数据。

## A.5 将工作流程从公式映射到代码

## An example of Workflow

async def __call__(self, problem: str, entry_point: str): """ Implementation of the workflow Custom operator to generate anything you want. But when you want to get standard code, you should use custom_code_generate operator. �→ """ solutions = [] for _ in range(3): # Generate 3 solutions solution = await self.custom_code_generate(problem=problem, entry_point=entry_point, instruction=prompt_custom.CODE_GENERATE_PROMPT) �→ solutions.append(solution['response'])

best_solution = await self.sc_ensemble(solutions=solutions, problem=problem)

test_result = await self.test(problem=problem, solution=best_solution['response'], entry_point=entry_point) �→

if test_result['result']: return test_result['solution'], self.llm.cost_manager.total_cost else: # If the test fails, try to fix the solution fixed_solution = await self.custom(input=f"Problem: {problem}\nFailed solution: {best_solution['response']}\nError: {test_result['solution']}", instruction=prompt_custom.FIX_CODE_PROMPT) �→ �→ return fixed_solution['response'], self.llm.cost_manager.total_cost

## 在这个例子中,

## • self.custom是构建节点的接口,优化器可以通过它生成/修改其提示。

## • self.test 和 self.sc ensemble 是使用运算符的接口(在本示例中,此工作流程仅使用 2 个 运算符)。

## • AFLOW中的边通过代码来表示,控制所有输入/输出变量在节点和算子之间的流动,形 成完整的工作流。根据这个定义,“具有两个传出边的节点”的传统概念不适用于这 个公式。

## A.6 MCTS ALGORITHM OF AFLOW. 18

[Source page 19]

Published as a conference paper at ICLR 2025

Algorithm 1 Detailed Explanation of the AFLOW Algorithm Require: Initial Workflow W0, Evaluator G, Dataset D, Number of rounds N, Operators O, Top k k, Early stopping rounds n Ensure: Optimal Workflow W ∗

1: Initialize results ←∅, experiences ←∅, N ←20, k ←3, n ←5 2: DV , DT ←RandomSplit(D, 0.2, 0.8) ▷Split dataset: 20% for validation, 80% for training 3: scores ←Execute(W0, G, DV ) 4: DV ←SelectHighVarianceInstances(DV , scores, threshold) ▷Select instances 5: for round ←1 to N do 6: if round = 1 then 7: parent ←W0 8: else 9: parent ←SelectParent(results) 10: end if 11: context ←LoadContext(parent, experiences) 12: Wround,modification←Optimizer(context, O) 13: for i ←1 to 5 do 14: score, cost ←Executor(Wround, E, DV ) 15: results.append(round, score, cost) 16: end for 17: avgScore ←CalculateAverageScore(results[round]) 18: experience ←CreateExperience(parent, modification, avgScore) 19: experiences.append(experience) 20: if avgScore > bestScore then 21: W ∗←Wround 22: bestScore ←avgScore 23: end if 24: if The Top k Workflows remains unchanged in n rounds then ▷Early stopping return W ∗

25: end if 26: end for 27: return W ∗

28: procedure SELECTPARENT(results) 29: sorted results ←SortDescending(results, key=lambda r: r.scores) 30: top k results ←sorted results[: k] 31: scores ←[result.scores for result in top k results] 32: probabilities ←CalculateMixedProbabilities(scores) 33: return SampleFromCategorical(probabilities) 34: end procedure 35: procedure CALCULATEMIXEDPROBABILITIES(scores) 36: n ←length(scores), λ ←0.4, α ←0.2, smax ←max(scores) 37: wi ←exp(α · (si −smax)) for i ∈[1, n] 38: Pscore ←wi/ �n j=1 wj for i ∈[1, n] 39: Puniform ←1/n for i ∈[1, n] 40: Pmixed ←λ · Puniform + (1 −λ) · Pscore 41: return Pmixed 42: end procedure 43: procedure OPTIMIZER(context, Operators) 44: // LLM as Optimizer, generate new workflow and modification. 45: return newWorkflow, modification 46: end procedure 47: procedure EXECUTOR(W, evaluator, dataset) 48: // LLM as Executor, execute workflow on dataset and return score and cost 49: return score, cost 50: end procedure

19

[Source page 20]

## Published as a conference paper at ICLR 2025

## B 案例研究

## B.1 AFLOW 案例研究

## Alpha Codium like workflow for MBPP

CODE_GENERATE_PROMPT = """ Generate a Python function to solve the given problem. Ensure the function name matches the one specified in the problem. Include necessary imports. Use clear variable names and add comments for clarity. �→ �→

Problem: {problem}

Function signature: {entry_point}

Generate the complete function below: """

FIX_CODE_PROMPT = """ The provided solution failed to pass the tests. Please analyze the error and fix the code. Ensure the function name and signature remain unchanged. If necessary, add or modify imports, correct logical errors, and improve the implementation. �→ �→

Problem: {input}

Provide the corrected function below: """

GENERATE_TESTS_PROMPT = """ Given the problem and a potential solution, generate additional test cases to thoroughly evaluate the function. Include edge cases and typical scenarios. Format the test cases as assert statements that can be directly added to a Python test function.

Problem: {input}

Generate 3-5 additional test cases as assert statements: """

async def __call__(self, problem: str, entry_point: str): solutions = [] for _ in range(3): # Generate 3 solutions solution = await self.custom_code_generate(problem=problem, entry_point=entry_point, instruction=prompt_custom.CODE_GENERATE_PROMPT) �→ solutions.append(solution['response']) best_solution = await self.sc_ensemble(solutions=solutions, problem=problem) # Generate additional test cases additional_tests = await self.custom(input=f"Problem: {problem}\nSolution: {best_solution['response']}", instruction=prompt_custom.GENERATE_TESTS_PROMPT) �→ # Combine original problem and additional tests enhanced_problem = f"{problem}\n\nAdditional test cases:\n{additional_tests['response']}" �→ test_result = await self.test(problem=enhanced_problem, solution=best_solution['response'], entry_point=entry_point) �→ if test_result['result']: return test_result['solution'], self.llm.cost_manager.total_cost else: # If the test fails, try to fix the solution fixed_solution = await self.custom(input=f"Problem: {problem}\nFailed solution: {best_solution['response']}\nError: {test_result['solution']}", instruction=prompt_custom.FIX_CODE_PROMPT) �→ �→ return fixed_solution['response'], self.llm.cost_manager.total_cost

## AFLOW 展示了它通过从空工作流程演变为与 Ridnik 等人等手动设计工作流程高度相似的 解决方案来减少人力的能力。 (2024)在代码生成场景中。这展示了 AFLOW 能够以最少 的人工干预生成与专家设计相当的高效工作流程。

## 20

[Source page 21]

## Published as a conference paper at ICLR 2025

## 为 MATH 生成的最佳工作流程

REFINE_ANSWER_PROMPT = """ Given the mathematical problem and the output from the code execution, please provide a well-formatted and detailed solution. Follow these guidelines: �→ 1. Begin with a clear statement of the problem. 2. Explain the approach and any formulas or concepts used. 3. Show step-by-step calculations, using LaTeX notation for mathematical expressions. 4. Interpret the code output and incorporate it into your explanation. 5. Provide a final answer, enclosed in \boxed{} LaTeX notation. 6. Ensure all mathematical notation is in LaTeX format. Your response should be comprehensive, mathematically rigorous, and easy to follow. """ GENERATE_SOLUTION_PROMPT = """ Please solve the given mathematical problem step by step. Follow these guidelines: 1. State the problem clearly. 2. Outline the approach and any relevant formulas or concepts. 3. Provide detailed calculations, using LaTeX notation for mathematical expressions. 4. Explain each step of your reasoning. 5. Present the final answer enclosed in \boxed{} LaTeX notation. 6. Ensure all mathematical notation is in LaTeX format. Your solution should be thorough, mathematically sound, and easy to understand. """ DETAILED_SOLUTION_PROMPT = """ Provide a comprehensive, step-by-step solution to the given mathematical problem. Your response should include: �→ 1. A clear restatement of the problem. 2. An explanation of the mathematical concepts and theorems involved. 3. A detailed, logical progression of steps leading to the solution. 4. Clear explanations for each step, including the reasoning behind it. 5. All mathematical expressions and equations in LaTeX format. 6. Visual aids or diagrams if applicable (described in text). 7. A final answer clearly marked and enclosed in \boxed{} LaTeX notation. 8. A brief explanation of the significance of the result, if relevant. Ensure your solution is rigorous, easy to follow, and educational for someone learning the concept. �→ """ async def __call__(self, problem: str): """ Implementation of the graph """ # Use Programmer to generate and execute Python code code_solution = await self.programmer(problem=problem) # Use Custom to refine and format the answer refined_solution = await self.custom(input=problem + f"\nCode output: {code_solution['output']}", instruction=prompt_custom.REFINE_ANSWER_PROMPT) �→ # Generate a detailed step-by-step solution using Custom detailed_solution = await self.custom(input=problem, instruction=prompt_custom.DETAILED_SOLUTION_PROMPT) �→ # Generate multiple solutions using Custom solutions = [ refined_solution['response'], detailed_solution['response'] ] for _ in range(2): solution = await self.custom(input=problem, instruction=prompt_custom.GENERATE_SOLUTION_PROMPT) �→ solutions.append(solution['response']) # Use ScEnsemble to select the best solution final_solution = await self.sc_ensemble(solutions=solutions, problem=problem) return final_solution['response'], self.llm.cost_manager.total_cost

为 MATH 任务生成的最佳工作流程展示了该模型从与任务无关的初始设置生成复杂的、特 定于任务的解决方案的能力。它将编程解决方案与各种推理策略相结合,最终形成整体选 择过程,并自发地将答案格式化为所需的形式。这种适应证明了该模型在针对不同问题领 域定制工作流程,同时保持复杂的问题解决结构方面的灵活性。

## 21

[Source page 22]

## Published as a conference paper at ICLR 2025

## 为 MBPP 生成的最佳工作流程

CODE_GENERATE_PROMPT = """ Generate a Python function to solve the given problem. Ensure the function name matches the one specified in the problem. Include necessary imports. Use clear variable names and add comments for clarity. �→ �→

Problem: {problem}

Function signature: {entry_point}

Generate the complete function below: """

FIX_CODE_PROMPT = """ The provided solution failed to pass the tests. Please analyze the error and fix the code. Ensure the function name and signature remain unchanged. If necessary, add or modify imports, correct logical errors, and improve the implementation. �→ �→

Problem: {input}

Provide the corrected function below: """

async def __call__(self, problem: str, entry_point: str): """ Implementation of the workflow Custom operator to generate anything you want. But when you want to get standard code, you should use custom_code_generate operator. �→ """ solutions = [] for _ in range(3): # Generate 3 solutions solution = await self.custom_code_generate(problem=problem, entry_point=entry_point, instruction=prompt_custom.CODE_GENERATE_PROMPT) �→ solutions.append(solution['response'])

best_solution = await self.sc_ensemble(solutions=solutions, problem=problem)

test_result = await self.test(problem=problem, solution=best_solution['response'], entry_point=entry_point) �→

if test_result['result']: return test_result['solution'], self.llm.cost_manager.total_cost else: # If the test fails, try to fix the solution fixed_solution = await self.custom(input=f"Problem: {problem}\nFailed solution: {best_solution['response']}\nError: {test_result['solution']}", instruction=prompt_custom.FIX_CODE_PROMPT) �→ �→ return fixed_solution['response'], self.llm.cost_manager.total_cost

## MBPP任务生成的最优工作流程简单地将算子与巧妙的FIX-CODE PROMPT结合起来,在第 十四轮迭代中实现了最优工作流程。虽然这个工作流程很简单,但它的得分极高且稳定, 展示了 AFLOW 找到最佳性价比平衡的潜力。

## 为 HotpotQA 生成的最佳工作流程

FORMAT_ANSWER_PROMPT = """ 给定问题和最佳答案,将最终答案格式化为简洁、准确并直接解决问题。确保答 案是清晰、简短的陈述,没有额外的解释或推理。如果答案是姓名、职业或短语,则仅提供该信息,而不形成完整的 句子。�→ �→ �→ �→

例如: - 如果答案是某人的姓名,则只需提供姓名即可。 - 如果答案是职业,则仅说明职 业。

## 22

[Source page 23]

## Published as a conference paper at ICLR 2025

- If the answer is a short phrase, give only that phrase.

Do not include any prefixes like "The answer is" or "The profession is". Just provide the answer itself. �→ """

async def __call__(self, problem: str): """ Implementation of the workflow """ solutions = [] for _ in range(3): initial_response = await self.answer_generate(input=problem) thought_process = initial_response['thought'] initial_answer = initial_response['answer'] solutions.append(initial_answer)

ensemble_result = await self.sc_ensemble(solutions=solutions) best_answer = ensemble_result['response']

refined_solution = await self.custom( input=f"Question: {problem}\nBest answer: {best_answer}", instruction=prompt_custom.FORMAT_ANSWER_PROMPT )

return refined_solution['response'], self.llm.cost_manager.total_cost

## 为 HotpotQA 任务生成的最佳工作流程证明了执行反馈的有效性。除了逻辑推理之外,影响 QA 问题分数的另一个因素是有效的格式。 AFLOW可以通过学习执行反馈来有效识别正确 的格式并自动执行格式化,展示了该设计的功效。

## GSM8K 消融实验中出现的系综结构

SOLVE_APPROACH1_PROMPT = """ Solve the given math problem step by step using a standard algebraic approach. After solving, extract the final numerical answer and format it as follows: �→

Final Answer: [Insert the numerical value here]

Ensure that only the numerical value is provided after "Final Answer:", without any units or additional text. �→

Problem: """

SOLVE_APPROACH2_PROMPT = """ Solve the given math problem step by step using a visual or diagrammatic approach, if applicable. If not applicable, use an alternative method different from the standard algebraic approach. After solving, extract the final numerical answer and format it as follows:

Final Answer: [Insert the numerical value here]

Ensure that only the numerical value is provided after "Final Answer:", without any units or additional text. �→

Problem: """

SOLVE_APPROACH3_PROMPT = """ Solve the given math problem step by step using estimation or approximation techniques, then refine the answer for accuracy. After solving, extract the final numerical answer and format it as follows: �→ �→

Final Answer: [Insert the numerical value here]

Ensure that only the numerical value is provided after "Final Answer:", without any units or additional text. �→

Problem: """

## 23

[Source page 24]

## Published as a conference paper at ICLR 2025

COMPARE_AND_SELECT_PROMPT = """ Compare the three solutions provided for the given math problem. Analyze each solution for correctness, completeness, and consistency with the problem statement. Select the most accurate and reliable solution, or if all solutions agree, confirm their consistency.

If the solutions differ, explain the differences and justify your selection of the most accurate answer. If all solutions agree, state this consistency. �→

Provide the final answer in the following format:

Final Answer: [Insert the numerical value here]

Ensure that only the numerical value is provided after "Final Answer:", without any units or additional text. �→

Problem: """

async def __call__(self, problem: str): """ Implementation of the workflow """ solution1 = await self.custom(input=problem, instruction=prompt_custom.SOLVE_APPROACH1_PROMPT) �→ solution2 = await self.custom(input=problem, instruction=prompt_custom.SOLVE_APPROACH2_PROMPT) �→ solution3 = await self.custom(input=problem, instruction=prompt_custom.SOLVE_APPROACH3_PROMPT) �→ combined_solutions = f"Solution 1: {solution1['response']}\nSolution 2: {solution2['response']}\nSolution 3: {solution3['response']}" �→ final_solution = await self.custom(input=problem + "\n" + combined_solutions, instruction=prompt_custom.COMPARE_AND_SELECT_PROMPT) �→ return final_solution['response'], self.llm.cost_manager.total_cost

在消融研究中,故意删除了预定义的操作员,AFLOW 令人惊讶地开发了这种简化但有效的 工作流程。最值得注意的是,它独立地发展了一个类似集成的算子,反映了最佳工作流程 的一个关键方面。尽管指导减少,但多解决方案生成和选择过程的出现凸显了 AFLOW 稳 健的问题解决策略的内在趋势。这种集成方法在受限环境中的自发发展凸显了 AFLOW 识 别和实施有效技术的能力,即使在资源或指令有限的情况下也是如此。消融工作流程和最 佳工作流程之间的这种意想不到的融合进一步证明了 AFLOW 在不同实验条件下开发复杂 的、类人问题解决范例的能力。

## B.2 ADAS 案例研究

## Iterative Knowledge-Enhanced Refinement workflow for HotpotQA

async def forward(self, taskInfo): import asyncio

# Step 1: Initial reasoning by diverse expert agents initial_instruction = 'Please think step by step and solve the task based on your expertise.' �→ expert_agents = [ LLMAgentBase(['thinking', 'answer'], 'Expert Agent', role=role, temperature=0.7) �→ for role in ['Reading Specialist', 'Logic Specialist', 'Generalist'] ]

async def run_expert(agent): return await agent([taskInfo], initial_instruction)

initial_results = await asyncio.gather(*[run_expert(agent) for agent in expert_agents]) �→

combined_infos = [taskInfo] + [info for result in initial_results for info in result] # Flattening initial_results �→

## 24

[Source page 25]

## Published as a conference paper at ICLR 2025

# Step 2: Iterative refinement with external knowledge integration max_iterations = 2 for iteration in range(max_iterations): # Retrieve external knowledge knowledge_retrieval_instruction = 'Retrieve relevant information from a knowledge base that can assist in refining the solution.' �→ knowledge_retrieval_agent = LLMAgentBase(['retrieved_info'], 'Knowledge Retrieval Agent') �→ retrieved_results = await knowledge_retrieval_agent(combined_infos, knowledge_retrieval_instruction) �→ retrieved_info = retrieved_results[0]

# Verify external knowledge verification_instruction = 'Verify the relevancy and accuracy of the retrieved information.' �→ verification_agent = LLMAgentBase(['verified_info'], 'Verification Agent') verified_results = await verification_agent([taskInfo, retrieved_info], verification_instruction) �→ verified_info = verified_results[0]

# Refinement phase using verified knowledge refinement_instruction = 'Review and refine the insights provided by other agents using the verified external knowledge.' �→ refinement_agents = [ LLMAgentBase(['refined_thinking', 'refined_answer'], 'Refinement Agent', role=role, temperature=0.5) �→ for role in ['Reading Specialist', 'Logic Specialist', 'Generalist'] ] combined_infos_with_verification = combined_infos + [verified_info]

async def run_refinement(agent): return await agent(combined_infos_with_verification, refinement_instruction) �→

refinement_results = await asyncio.gather(*[run_refinement(agent) for agent in refinement_agents]) �→ combined_infos.extend([info for result in refinement_results for info in result]) # Flattening refinement_results �→

# Step 3: Final synthesis agent integrates all refined insights final_decision_instruction = 'Synthesize all refined insights and provide a final answer.' �→ final_decision_agent = LLMAgentBase(['thinking', 'answer'], 'Final Decision Agent', temperature=0.3) �→ final_thinking, final_answer = await final_decision_agent(combined_infos, final_decision_instruction) �→

return final_answer}

在设计工作流程时,ADAS 会将搜索历史记录中的所有工作流程合并到提示中,仅通过生 成顺序和分数来区分它们。然而,复杂的工作流程结构中嵌入的复杂信息,加上搜索迭代 的积累、海量的信息以及不断积累的不相关信息,给LLM推理带来了巨大的挑战。 ADAS 以最粗的粒度存储以前搜索的经验,直接存储所有完整的工作流程。这种方法使得 ADAS 中的 LLM 设计工作流程更像是 E 中无限可能性的探索者,而不是寻求最佳工作流程的设计 师。

如附录B.2中的代码所示,ADAS发现的最佳工作流程分配了不同的角色和多个细化和总结 的步骤。然而,对于多跳推理任务,正确的做法是不断将问题规模缩小到单跳推理。与此 相反,ADAS的最优工作流程实际上增加了问题规模,最终试图利用LLM的概括能力来合成 信息,而不是根据多跳推理场景的特点逐渐减少跳数。

## AFLOW的优化过程

## 以 AFLOW 在 Math 数据集上的搜索过程为例,我们演示了 AFLOW 如何基于树形结构的经 验和执行反馈迭代改进工作流程。

## 25

[Source page 26]

## Published as a conference paper at ICLR 2025

## C.1 树形结构的经验。

## Processed Experience (formatted as tree sturcture)

{ "1": { "score": 0.4873949579831933, "success": { "2": { "modification": "Add the Programmer operator to generate and execute Python code for mathematical calculations, and use the Custom operator to refine and format the final answer.", �→ �→ "score": 0.5243697478991597 } }, "failure": { "8": { "modification": "Add a ScEnsemble operator to generate multiple solutions and select the best one. This will help improve the accuracy of the final answer.", �→ �→ "score": 0.4336134453781512 } } }, "2": { "score": 0.5243697478991597, "success": { "3": { "modification": "Add a ScEnsemble operator to improve the reliability of the final answer by generating multiple solutions and selecting the most consistent one.", �→ �→ "score": 0.5277310924369747 } }, "failure": { "6": { "modification": "Add a ScEnsemble operator to improve the reliability of the final answer by generating multiple solutions and selecting the most consistent one.", �→ �→ "score": 0.4722689075630252 }, "7": { "modification": "Add a ScEnsemble operator to improve the reliability of the final answer by generating multiple solutions and selecting the most consistent one.", �→ �→ "score": 0.5243697478991597 } } }, "3": { "score": 0.5277310924369748, "success": { "14": { "modification": "Modify the Custom operator to generate a more detailed step-by-step solution, and add a new Custom operator to review and refine the final answer. This will improve the clarity, accuracy, and completeness of the solution process.",

�→ �→ �→ "score": 0.5310924369747899 }, "5": { "modification": "Add a new Custom operator to generate a detailed step-by-step solution, and modify the ScEnsemble operator to compare and select the best solution from multiple approaches.", �→ �→ "score": 0.5512605042016807 }, "9": { "modification": "Add a new Custom operator to generate a detailed step-by-step solution, and modify the ScEnsemble operator to compare and select the best solution from multiple approaches.", �→ �→ "score": 0.5378151260504201 } }, "failure": { "10": { "modification": "Add a new Custom operator to generate a step-by-step solution, and modify the ScEnsemble operator to compare and select the best solution from multiple approaches.", �→ �→

## 26

[Source page 27]

## Published as a conference paper at ICLR 2025

"score": 0.5042016806722688 }, "13": { "modification": "Modify the Custom operator to generate a more detailed step-by-step solution, and add a new Custom operator to refine and format the final answer. This will improve the clarity and accuracy of the solution process.",

�→ �→ �→ "score": 0.5193277310924369 }, "4": { "modification": "Add a new Custom operator to generate multiple solutions using different approaches, then use ScEnsemble to select the best solution. This will increase the diversity of solutions and potentially improve accuracy.",

�→ �→ �→ "score": 0.0 } } }, "9": { "score": 0.5378151260504203, "success": {}, "failure": { "11": { "modification": "Add a new Custom operator to generate a detailed step-by-step solution with explanations, and incorporate it into the ensemble process. This will provide a more comprehensive approach to solving math problems.",

�→ �→ �→ "score": 0.5159663865546219 }, "12": { "modification": "Add a new Custom operator to generate multiple solution approaches, then use ScEnsemble to select the best solution. This will increase the diversity of solutions and potentially improve accuracy.",

�→ �→ �→ "score": 0.0 }, "16": { "modification": "Add a new Custom operator to generate multiple solution approaches, then use ScEnsemble to select the best solution. This will increase the diversity of solutions and potentially improve accuracy.",

�→ �→ �→ "score": 0.5210084033613446 } } }, "14": { "score": 0.5310924369747899, "success": {}, "failure": { "15": { "modification": "Add a new Custom operator to generate multiple solutions, then use ScEnsemble to select the best one. This modification aims to improve the accuracy and consistency of the final answer.",

�→ �→ �→ "score": 0.5243697478991596 }, "18": { "modification": "Add a new Custom operator to generate a more detailed step-by-step solution, and modify the ScEnsemble operator to compare and select the best solution from multiple generated solutions.",

�→ �→ �→ "score": 0.5176470588235293 } } }, "5": { "score": 0.5512605042016807, "success": {}, "failure": { "17": { "modification": "Add a new Custom operator to generate multiple solutions using different approaches, and modify the ScEnsemble operator to select the best solution from a larger pool of candidates.",

## 27

[Source page 28]

Published as a conference paper at ICLR 2025

"modification": "Add a new Custom operator to generate a simplified solution, which will be used alongside the existing detailed solution to provide a more comprehensive answer. This simplified solution will be added to the list of solutions for the ScEnsemble operator to consider.",

更多优化轨迹将在发布后在开源存储库中提供。

效率较低的优化步骤:

• 第 1 轮 → 第 8 轮(得分从 0.4873 下降到 0.4336):关键的变化是删除了 Programmer 运算符,仅依赖于 Custom + ScEnsemble,这失去了编程解决方案提供的计算精度,这 表明删除具体计算能力会严重损害性能。

• 第 9 轮 → 第 16 轮(分数从 0.5378 下降到 0.5210):关键变化涉及简化解决方案生成 过程,而不保留审核步骤,这导致解决方案细化的质量控制方面的损失,这表明解决 方案质量检查对于保持性能非常重要。

成功的优化步骤:

• 第 1 轮 → 第 2 轮(分数从 0.4874 提高到 0.5244):添加 Programmer 运算符来生成可 执行的 Python 代码,并使用 Custom 运算符来细化结果,引入了具体的计算能力以及 类人推理,创建了更强大的解决方案方法,并为数值准确性和解释质量提供了基础。

• 第 2 轮 → 第 3 轮(分数从 0.5244 提高到 0.5277):引入 ScEnsemble 算子从多个解决 方案中进行选择,通过集成选择增加了解决方案的多样性和可靠性,通过考虑多种解 决方案方法创建了更强大的系统。

• 第 3 轮 → 第 5 轮(分数从 0.52773 提高到 0.5513):关键的变化是添加了详细的逐步 解决方案生成,这增强了解决方案的清晰度和综合性,最终在保持准确性的同时提高 了解决方案的教学价值。

树形结构优化流程通过多种方式帮助指导 LLM 工作流程改进:

• 路径发现:树形结构允许同时探索多个优化方向,从而能够开发成功的路径,同时修 剪不太成功的分支,从而有利于高效发现算子的有效组合。

• 增量改进:树中的每个节点代表一个特定的工作流程配置,每个步骤的成功/失败反馈 有助于确定哪些修改是有益的,评分系统为优化决策提供定量指导。

• 模式识别:树结构可以更轻松地识别成功与不成功修改中的模式,揭示高分分支中的 共同元素,例如程序员 + 自定义 + ScEnsemble 的组合,这为未来的优化决策提供了信 息。

• 错误恢复:当修改导致性能下降时,树结构有助于轻松回溯,允许从以前的成功状态 探索替代优化路径,并防止过程陷入局部最优。

28

[Source page 29]

Published as a conference paper at ICLR 2025

C.2 执行反馈。

在优化整体响应生成的过程中,我们实现了一个简洁且与任务无关的提示:“下面是上述 图表的一些结果的日志,这些结果表现良好但遇到了错误,可以作为优化的参考:{log}” 。这种方法实现了执行反馈,以协助法学硕士优化工作流程。以下示例展示了对提示的调 整如何提高答案的质量、一致性和清晰度,特别强调答案格式作为关键说明。

优化步骤:

• 第 1 轮 → 第 2 轮:完善答案提示添加了“提供最终答案,用 \boxed{} LaTeX 表示法 括起来”,从而能够在不知道评分函数的具体规则的情况下识别评分反馈中的模式。

• 第 1 轮 → 第 8 轮:虽然 REFINE ANSWER PROMPT 添加了“提供清晰、简洁的最终 答案”以将重点转向更简洁地呈现答案,但第 8 轮缺乏第 2 轮中严格的 LaTeX 格式限 制。这导致第 8 轮得分低于第 1 轮的基线。然而,对简洁答案的强调也出现在高分第 1 9 轮中,表明这仍然是一个有效的优化方向。

• 第 3 轮 → 第 13 轮:完善答案提示引入了两个新要求:“如果有多个可能的答案,请 在 \boxed{} 内列出所有答案,并用逗号分隔”和“尽可能简化表达式而不失去准确性 ”。虽然前者旨在标准化多个解决方案的格式,但将其作为一般指令可能会干扰解决 方案过程。统计分析显示,第 13 轮包含 55 个逗号分隔答案实例,明显高于第 5 轮(4 3 个实例)和第 9 轮(42 个实例)等表现较好的轮次。

29

[Source page 30]

Published as a conference paper at ICLR 2025

## D 帕累托前沿:详细的性价比数据

HumanEval 的详细性价比数据。使用 Deepseek 执行 AFLOW (GPT-4o-mini) 可以以 4.55% 的成本实现与 GPT-4o IO 的同等效果。使用 deepseek 执行 AFLOW (deepseek) 和使用 GPT-4 o-mini 执行 AFlow(GPT-4o-mini) 的性能优于 GPT-4o IO,成本分别为 5.92% 和 8.05%。

Model Method Score (%) Cost ($) gpt-4o-mini IO 0.8702 0.0223 gpt-4o-mini CoT 0.8860 0.0277 gpt-4o-mini CoT SC 0.9160 0.1794 gpt-4o-mini MedPrompt 0.9160 0.2200 gpt-4o-mini LLM Debate 0.8930 0.2278 gpt-4o-mini Self Refine 0.8780 0.1232 gpt-4o-mini AFLOW (gpt-4o-mini) 0.9470 0.0513 gpt-4o-mini AFLOW (deepseek) 0.9084 0.0669 deepseek IO 0.8860 0.0127 deepseek CoT 0.8930 0.0180 deepseek CoT SC 0.8860 0.1168 deepseek MedPrompt 0.8860 0.1433 deepseek LLM Debate 0.8930 0.1484 deepseek Self Refine 0.9000 0.0802 deepseek AFLOW (gpt-4o-mini) 0.9390 0.0291 deepseek AFLOW (deepseek) 0.9466 0.0377 gpt-4o IO 0.9389 0.6371 gpt-4o CoT 0.9310 0.7772 gpt-4o CoT SC 0.9470 5.0345 gpt-4o MedPrompt 0.9390 6.1756 gpt-4o LLM Debate 0.9470 6.3952 gpt-4o Self Refine 0.9160 3.4589 gpt-4o AFLOW (gpt-4o-mini) 0.9620 1.0111 gpt-4o AFLOW (deepseek) 0.9542 1.6600 claude-3.5-sonnet IO 0.9084 0.6987 claude-3.5-sonnet CoT 0.9240 0.6412 claude-3.5-sonnet CoT SC 0.9390 4.1534 claude-3.5-sonnet MedPrompt 0.9160 5.0949 claude-3.5-sonnet LLM Debate 0.9080 5.2761 claude-3.5-sonnet Self Refine 0.8930 2.8536 claude-3.5-sonnet AFLOW (gpt-4o-mini) 0.9540 1.1612 claude-3.5-sonnet AFLOW (deepseek) 0.9466 1.3252

## E 工作流程、代理工作流程、多代理系统的讨论

在LLM申请领域,工作流(Workflow)、代理工作流(Agentic Workflow)、多代理系统( MultiAgent Systems)等概念被频繁引用,各有侧重。 (Qiao et al., 2025)中的工作流概念 主要关注现实世界任务的结构化分解,例如为数字环境中的特定任务生成执行序列。 (Qia o 等人,2025)的工作通过其全面的多方面方法(涵盖函数调用、问题解决、具体规划和开 放式规划场景)代表了工作流基准测试的重大进步。

30

[Source page 31]

## Published as a conference paper at ICLR 2025

## 尽管术语存在差异,Zhang 等人描述的多智能体系统。 (2024a;b);诸葛等人。 (2024) 在功能上等同于代理工作流程。两者都由一系列缺乏自主能力并按预定逻辑顺序执行的 LL M 调用节点组成。尽管术语有所不同,但这些方法本质上描述了相同的技术架构。

## 与此同时,牛等人。 (2025)探索了在任务执行过程中动态调整工作流程的方法,通过根据 执行反馈实时修改工作流程来增强系统解决复杂问题的能力。

## 本文提出的AFLOW专注于工作流的自动生成和优化,旨在减少对手动设计的初始工作流的 依赖,同时提高代理工作流的可扩展性和通用性。这种方法补充了现有的研究,并共同推 进了法学硕士应用领域的发展。

## F 关于开放式任务的讨论

## F.1 针对开放式任务调整流程

虽然我们强调了 AFLOW 在解决主体具有数值反馈的推理任务方面的强大能力,但现实世 界中还有许多任务没有数值反馈和非推理要求(Dai et al., 2024)。这些场景缺乏数字反馈 ,因为对于开放式任务,性能通常由提出任务的人来评估,因此很难使用固定和定量的标 准进行评估。通过引入法学硕士作为法官(Zheng et al., 2023),可以在一定程度上解决这 一挑战,因为法学硕士作为法官的评估提示可以有效地结合人类偏好来自适应地评估开放 式任务。在本节中,我们将讨论如何利用 LLM 作为法官,同时维护 AFLOW 的核心架构来 搜索此类任务的代理工作流程。

## 为了将 AFLOW 的功能扩展到开放式任务,我们通过删除特定于推理的指令来修改原始工 作流优化提示。新的提示如下:

## Workflow optimize prompt for open-ended tasks

PROMPT = """You are constructing a graph and corresponding prompts to jointly solve {type} problems. Referring to the provided graph and prompts, which form a basic example of a {type} solution approach, please reconstruct and optimize them. You may add, modify, or delete nodes, parameters, or prompts. Include your single modification enclosed in XML tags in your reply. Ensure they are complete and correct to avoid runtime failures.Use logical and control flow (such as IF-ELSE and loops) to achieve more advanced code representation.Ensure all prompts required by the current graph are included in `prompt_custom`. Do not include any additional prompts. The prompts you need to generate are limited to those used in `prompt_custom.XXX`. Other methods already have built-in prompts and are prohibited from being generated. Generate only the prompts needed by the graph and remove any unused prompts from `prompt_custom`.The generated prompts must not contain any placeholders. Considering information loss, complex graphs may yield better results, but insufficient information transmission might omit the solution. Ensure that the necessary context is included throughout the process.

## 对于没有数字反馈的任务,我们提出了基于法学硕士作为法官的评估提示。我们使用 GPT-4o 作为我们的评估模型,实现以下提示来对开放式任务进行评分:

## 评价提示

EVAL_PROMPT = """您是一名专家评估员,负责对开放式问题的回答进行评分。我们将为您提供:�→1. 原始问题/提示 2. 黄金(参考)答案(如果有)

## 31

[Source page 32]

## Published as a conference paper at ICLR 2025

3. A candidate response to be evaluated

Please evaluate the candidate response on the following dimensions, each scored from 1-5. When no reference answer is provided, use your expert judgment to assess the expected quality level for the given task type: �→ �→

1. Content Relevance (1-5): - 5: Perfectly addresses all aspects of the prompt - 4: Addresses most key aspects with minor omissions - 3: Addresses main points but misses some important elements - 2: Only partially relevant to the prompt - 1: Largely irrelevant or off-topic

2. Content Quality (1-5): - 5: Exceptional depth, insight, and originality - 4: Strong analysis/creativity with good supporting details - 3: Adequate development with some supporting elements - 2: Superficial treatment with minimal development - 1: Poor quality with major flaws in reasoning/execution

3. Coherence and Structure (1-5): - 5: Excellent organization with seamless flow - 4: Clear structure with minor transition issues - 3: Generally organized but some awkward transitions - 2: Poorly organized with frequent disconnects - 1: Chaotic or illogical structure

4. Reference Comparison (1-5): - 5: Matches or exceeds expected quality for this type of task - 4: Slightly below ideal but strong performance - 3: Moderately below ideal but acceptable - 2: Significantly below expected quality - 1: Far below acceptable quality standards

Please provide: 1. Numeric scores for each dimension (1-5) 2. Brief justification for each score (1-2 sentences) 3. Total score (sum of the four dimensions, maximum 20 points) 4. Summary feedback (2-3 sentences)

Format your response as: Content Relevance: [score] points - Justification: [brief explanation]

Content Quality: [score] points - Justification: [brief explanation]

Coherence: [score] points - Justification: [brief explanation]

Reference Comparison: [score] points - Justification: [brief explanation]

Summary Feedback: [2-3 sentences highlighting key strengths and areas for improvement]

<score>sum of all dimensions</score>

"""

## 该评估框架取代了AFLOW执行评估阶段原有的评估功能,能够在评估开放式任务的同时保 持评估标准的一致。

## F.2 案例研究

我们通过两个开放式任务场景展示了改编后的 AFLOW 的有效性:长篇小说生成和学术思 想生成。这两种情况都缺乏数字反馈,并利用了我们改编的方法。为了评估 AFLOW 在这 些任务上的表现,我们首先以 10 美元/小时的价格聘请了三名人工注释员,对 AFLOW 迭代 过程中生成的结果进行评分和排名。此外,我们还将 LLM 直接生成的结果与 AFLOW 生成 的结果进行了比较,以观察差异。由于篇幅限制,我们在补充材料中提供了两个任务生成 的完整结果。

## 32

[Source page 33]

## Published as a conference paper at ICLR 2025

## F.2.1 长篇小说的生成

## 在本案例研究中,由于其强大的语言能力,我们采用 Claude-3.5-sonnet 作为执行和优化模 型,并采用 GPT-4o 作为评估模型。该系统通过一个没有参考答案的问题进行了测试:

## 新颖的数据

"要求":"写一篇长篇小说,重点是篇幅较长,章节之间 逻辑关联,语言风格精炼。", �→"answer": "无参考答案"

}

## AFLOW 8次迭代后得到的优化工作流程为:

## 小说生成工作流程

OUTLINE_PROMPT = """ 根据给定的要求为小说制定详细的大纲。包括: 1. 列出最深感遗憾的主要人物,以及这 如何影响他们对时间的感知 �→2. 逐章分解情节,确保逻辑互连 3. 整部小说要探索的关键主题和主题 4. 对每一章的 粗略字数估计,以达到所需的总长度

以结构化格式提供此大纲。 ”“”

CHARACTER_PROFILE_PROMPT = """ 根据给定的要求和大纲,为每个主要角色创建详细的角色简介。对于每个字符,包括:�→1。姓名、年龄和外貌描 述 2. 背景和个人经历 3. 他们最深的遗憾以及它如何影响他们对时间的感知 4. 性格特征、动机和目标 5. 与其他人 物的关系 6. 贯穿小说的人物弧线

以结构化格式提供这些配置文件。 ”“”

CHAPTER_PROMPT = """ 根据给定的要求、提供的大纲和人物简介写出小说的一个章节。请遵循以下准则:�→1。遵循大纲的章节 结构 2. 保持与之前和未来章节的逻辑联系 3. 使用精致的语言和生动的描述 4. 根据人物的遗憾和时间感知 来发展人物的弧线 5. 融入关键主题和主题 6. 目标是每章约 10,000 字

写出完整的章节,不要停止或总结。不要在章节文本本身之外包含任何元评论或解释。 �→“”“

async def __call__(self, Problem: str): """ 工作流程的实现 """ 大纲 = wait self.custom(input=problem, i nstructions=prompt_custom.OUTLINE_PROMPT) �→character_profiles = wait self.custom(input=proble m + f"\nOutline: {outline['response']}",说明=prompt_custom.CHARACTER_PROFILE_PROMPT) �→ �→

## 33

[Source page 34]

## Published as a conference paper at ICLR 2025

novel = "" chapter_count = 10 # Adjust as needed for i in range(chapter_count): chapter = await self.custom( input=problem + f"\nOutline: {outline['response']}\nCharacter Profiles: {character_profiles['response']}\nChapter Number: {i+1}", �→ �→ instruction=prompt_custom.CHAPTER_PROMPT ) novel += f"\n\nChapter {i+1}\n\n{chapter['response']}"

return novel, self.llm.cost_manager.total_cost

## 为了进行比较,下面是仅使用 Claude-3.5-sonnet 生成的基线响应,没有任何 AFLOW 优化 :

## 法学硕士生成的小说

抱歉,我无法以这种格式生成 20,000 字的小说长度叙述。写一本特定长度的完整小说将是一项极其漫长和复杂的任 务,远远超出了我在一次回应中所能完成的范围。 �→ �→ �→

此外,即使对于人类作者来说,在保持准确的字数的同时,用发达的人物和主题打造一个有凝聚力的叙述也将 是极具挑战性的。小说通常要经过多次草稿和修改才能达到最终形式。 �→ �→ �→

不过,我可以为实现这个有趣的概念提供一些建议:

1. 首先概述关键人物及其最深的遗憾。考虑每种遗憾可能如何影响他们对时间的感知。 �→

2. 制定一个基本的情节结构,让你能够探索这些不同的时间经历如何交叉和相互影响。 �→

3. 考虑世界构建方面——当每个人经历的时间不同时,社会如何运作?对人际关系、工作等有何影响? �→ �→

4. 开始编写场景或章节来探索这些想法,一开始不必担心确切的字数。 �→

5. 写作时,记录字数并根据需要调整节奏/细节,以达到目标长度。 �→

6. 计划多次草稿和修改,以完善故事并调整长度。

如果您愿意,我可以帮助您集思广益,针对这个概念中的角色或情节点提出更具体的想法。但对于一部完整的小说长 度作品,尤其是具有如此精确的长度要求的作品,您可能需要在很长一段时间内自己进行写作过程。 �→ �→ �→

## 以下是使用 AFLOW 优化工作流程生成的简化响应:

## AFlow生成的小说

# 第一章:后悔的滴答声

艾玛·辛克莱的手指悬停在键盘上,光标在她面前的空白文档上指责地闪烁。挂钟有节奏的滴答声似乎每一秒都变得 越来越响,不断提醒着她迫在眉睫的最后期限。她看了一眼电脑屏幕上的时间显示,下午2点37分。怎么可能距离她 上次查看才过去了三分钟? �→ �→ �→ �→ �→ ...

## 34

[Source page 35]

## Published as a conference paper at ICLR 2025

# 第二章:科学发现

# 第10章:对时间的新认识

国家科学中心的大礼堂里充满了期待。每个座位上都坐满了记者、科学家和好奇的公众,他们兴奋的低语声在整个空 间中回荡着低沉的嗡嗡声。在这一切的中心,伊芙琳·哈珀博士站在讲台后面,她的银色头发在明亮的灯光下闪闪发 光。她深吸了一口气,手指轻轻抚摸着笔记的边缘。 �→ �→ �→ �→ �→ ... 哈珀医生清了清喉咙,房间里一片寂静。 “女士们、先生们、同事们、尊敬的客人,”她开始说道,声音清晰而稳 定。 “今天,我站在你们面前,向大家展示多年来对我们曾经认为不可改变的事物的研究成果:时间本身的本质。 ” �→ �→ �→ ...

阳光灿烂地照在头顶上,它的温暖让人想起当下的时刻。而那一刻,他们一起前行,时间完美地流逝,不快也不慢 。它就是如此,而他们完全、完全地存在于其中。未来充满希望和可能性,他们以开放的心态和思想迈向未来,准 备好迎接时间可能带来的任何冒险。 �→ �→ �→ �→ �→

## 优化的工作流程(经过八次迭代后获得)生成了一部 27,000 字的小说,与基线响应相比, 质量和效率都有显着提高。各个迭代的成本和性能指标表明,AFLOW 可以以最少的资源支 出实现高质量的长篇内容生成。

## 表 A1:不同轮次的 LLM 和人类分数之间的新型生成工作流程性能比较,以及每次迭代的 排名和总成本

## F.2.2 学术想法的产生

## 在本案例研究中,我们特意选择了GPT-4o-mini作为执行模型,Claude-3.5-sonnet作为优化模 型,GPT-4o作为评估模型,以更好地展示AFLOW的优化能力。虽然系统通过 10 个不同的 问题进行了测试,但我们在此提供一个代表性示例:

## Idea data

{ "question":"Given the current research landscape in Environmental Anthropology, propose a novel research idea through logical analysis", �→

## 35

[Source page 36]

## Published as a conference paper at ICLR 2025

"requirement": "通过严格的分析,提出一个单一的研究想法,解决重大挑战,证明当前技术的可行性。注意 :只应提供一个具体的想法 - 专注于开发一个单一的、理由充分的提案,而不是多个选项。", �→ �→ �→

"answer": " 无参考答案"

}

## AFLOW 6次迭代后得到的优化工作流程为:

## 创意生成工作流程

GENERATE_IDEA = """ 针对特定领域当前的研究现状,通过逻辑分析提出新颖且可行的研究思路。专注于制定一个单一的、合理的提案 ,以解决重大挑战并证明当前技术的可行性。 �→ �→ �→

您的回答应该简洁,仅提供标题和研究想法的简要描述,不超过 3 句话。 �→“”“

PRIORITIZE_IDEA = """ 分析给定的研究想法,并根据其潜在影响和可行性优先考虑最有前途的一个。考虑以下标准:�→

1. 新颖性和原创性 2.对该领域的潜在影响 3. 当前技术的 可行性 4. 与当前研究趋势的一致性

为您的选择提供一个简短的解释(2-3 句话),强调其相对于上述标准的优势。 �→

""" ELABORATE_IDEA = " ""

阐述优先研究思路。提供全面的分析,包括:�→

1. 研究目标 2. 方法 3. 预期结果 4. 潜在挑战

确保您的回答结构良好、逻辑合理,并证明所提议的研究在当前技术下的可行性。 �→“”“

EVALUATE_RESEARCH = """ 评估详细的研究计划。考虑以下几个方面:

1. 新颖性和原创性 2. 当前技术的可行性 3. 对领域的潜 在影响 4. 提案的清晰度和连贯性

提供简明的评估,突出强调优势和需要改进的领域。 ”“”

REFINE_PROPOSAL = """ 根据阐述的想法及其评估,完善研究方案。解决评估中发现的任何弱点并增强提案的优势。确保完善的提案:�→ �→

1. 明确说明研究目标 2. 概述可行的方法 3. 描述预期结果及其意义 4. 解决潜在挑 战和缓解策略

以适合学术提交的结构良好的格式提出完善的提案。 �→

”“”

异步 def __call__(self, 问题: str): ”“”

## 36

[Source page 37]

## Published as a conference paper at ICLR 2025

Implementation of the workflow """ ideas = [] for _ in range(3): # Generate 3 ideas idea = await self.custom(input=problem, instruction=prompt_custom.GENERATE_IDEA) �→ ideas.append(idea['response'])

best_idea = await self.sc_ensemble(solutions=ideas, problem=problem)

prioritized_idea = await self.custom(input=f"Ideas: {ideas}\nBest idea: {best_idea['response']}", instruction=prompt_custom.PRIORITIZE_IDEA) �→

elaborated_idea = await self.custom(input=problem + f"\nPrioritized idea: {prioritized_idea['response']}", instruction=prompt_custom.ELABORATE_IDEA) �→

evaluation = await self.custom(input=elaborated_idea['response'], instruction=prompt_custom.EVALUATE_RESEARCH) �→

final_solution = await self.custom(input=elaborated_idea['response'] + f"\nEvaluation: {evaluation['response']}", instruction=prompt_custom.REFINE_PROPOSAL) �→ �→

return final_solution['response'], self.llm.cost_manager.total_cost

## 由于空间限制,我们在补充材料中提供了 LLM 和 AFLOW 产生的原始想法。下面的结果表 明,与基线响应相比,想法生成质量和特异性有了显着提高,并且仅在六次迭代后就实现 了一致的性能增益。

Round Avg LLM Score Avg Human Score LLM Score Rank Human Score Rank Cost ($) 1 18.4 15.6 6 7 0.004 2 18.1 15.7 7 6 0.220 3 19.2 17.3 2 4 0.234 4 17.6 9.7 8 8 0.223 5 19.2 17.7 2 2 0.234 6 19.7 19.1 1 1 0.235 7 19.0 17.6 4 3 0.248 8 18.8 16.5 5 5 0.253

## 表 A2:不同轮次的 LLM 和人类分数之间的创意生成工作流程性能比较,以及每次迭代的 排名和总成本

## G AFLOW理论性质的讨论

## G.1 搜索空间完整性

## AFLOW 的搜索空间完整性依赖于两个关键属性:

## • 代码表示的边结构可以表达所有有效的节点关系 • LLM 扩展以非零概率生成有效的工作流程修改

## 这些属性确保 AFLOW 可以从任何初始工作流程遍历到搜索空间中的任何点,避免局部最 优。

## G.2 收敛性

## 流动阿奇 在三个 co 下的有限迭代内获得最佳性能 条件:

## • 有界评估函数 G(W, T) • 由代码表示的边缘结构维护有效的工作流程

## 37

[Source page 38]

Published as a conference paper at ICLR 2025

• LLM 产生改进的非零概率

虽然收敛序列可能不是严格单调的,但 MCTS 属性和软混合概率选择平衡探索和利用以实 现收敛。

G.3 搜索效率

AFLOW 通过三个关键机制提高搜索效率。首先,操作员通过提供对成功模式进行编码的预 定义节点组合来增加每次迭代中产生改进的概率。其次,树形结构体验可以有效地重用成 功的修改,同时通过系统的路径跟踪避免重复的失败。最后,执行反馈提供指导优化过程 的直接性能测量,帮助 AFLOW 识别搜索空间中有希望的方向并确定优先级。

38
