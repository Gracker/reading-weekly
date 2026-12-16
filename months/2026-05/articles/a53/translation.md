
[Source page 1]

LongCoT:长视野思维链推理基准测试

苏米特·拉梅什·莫特瓦尼 * 1 丹尼尔·尼科尔斯 * 2 查尔斯·伦敦 * 1 佩吉·李 * 2 法比奥·皮扎蒂 * 3 宏基 ·布莱克 1 哈桑·哈穆德 4 塔维什·麦克唐纳 2 阿克沙特·奈克 1 阿莱西亚·伊万诺娃 1 维涅什·巴斯卡 兰 5 伊万·拉普捷夫 3 鲁本·格拉特 2塔尔·本-农 2 菲利普·托尔 1 娜塔莎·雅克 6 阿米娅·普拉布 7 † 布 莱恩·巴托德森 2 † 巴维亚·凯尔库拉 2 † 克里斯蒂安·施罗德·德威特 1 †

随着语言模型越来越多地部署用于复杂的自 主任务,它们在更长的时间内准确推理的能 力变得至关重要。这种能力的一个重要组成 部分是规划和管理一个漫长而复杂的思想链 (CoT)。我们引入了 LongCoT,这是一个 可扩展的基准,包含 2,500 个专家设计的问题 ,涵盖化学、数学、计算机科学、国际象棋 和逻辑,用于隔离和直接测量前沿模型的长 期 CoT 推理能力。问题包括简短的输入和可 验证的答案;解决这些问题需要浏览一张包 含数万到数十万个推理标记的相互依赖步骤 的图表。对于前沿模型来说,每个局部步骤 都是单独可处理的,因此失败反映了长期推 理的局限性。发布时,最好的模型在 LongCo T 上达到了 10% 的准确率(GPT 5.2:9.8%; Gemini 3 Pro:6.1%),揭示了当前能力的巨 大差距。总体而言,LongCoT 提供了长期推 理的严格衡量标准,跟踪前沿模型在较长时 间内可靠推理的能力。

一、简介

当语言模型被部署在越来越困难的任务上时,它们在 长思维链上可靠推理的能力变得至关重要。当前的基 准衡量这一点

* Joint-first authors. † Equal advising. 1University of Oxford 2Lawrence Livermore National Laboratory (LLNL) 3MBZUAI 4KAUST 5Hexo AI 6University of Washington 7University of T ̈ubingen. Correspondence to: Sumeet Ramesh Motwani <sumeet.motwani@eng.ox.ac.uk>, Charles London <charles.london@cs.ox.ac.uk>.

Preprint. April 16, 2026.

**Figure 1. LongCoT 上的准确性与代币使用情况。 GPT 5.2 达到 9.83%,平均每个问题输出 62K 个令牌。**

![Figure 1](articles/a53/images/a53-001.png)

能力只能间接地通过困难但简短的推理问题或通过代 理工作流程(其中工具使用和支架利用底层模型的推 理能力)。随着上下文限制的增长和测试时间缩放的 广泛采用,一个重要的前沿出现了:模型在长期范围 内保持连贯推理轨迹的基本能力。在这项工作中,我 们设计了一个基准来衡量和研究这种能力,以便提出 以下问题:

How accurately can frontier models reason over long horizons in their chain of thought?

我们将长视野推理定义为在延伸的思想链中对许多相 互依赖的步骤进行可靠推理的能力。复杂的任务需要 模型来(i)计划、探索和回溯; (ii) 通过优先考虑相 关背景来维持长期状态; (iii) 监控进度并发现错误或 死胡同; (iv) 通过将错误或进度与特定的先前步骤联 系起来来执行学分分配。当前的基准测试很少对这些 能力进行压力测试。 FrontierMath(Glazer 等人,2024 )将代币上限限制为 10K 个代币。 HLE(Phan 等人, 2025)通常平均诱导少于 5K 个推理标记。代理基准评 估com-

1

a rX

iv

.L G

A p

[Source page 2]

## LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

## Simplified Long-Horizon Reasoning Problems (3 of 5 LongCoT Domains) Computational Structure

Reaction Cascade 9 subproblems with explicit (→) dependencies # Each step produces/selects a molecule; later reactions combine earlier outputs. N1: Identify molecule from structural properties →Mol-1. N2: Match structure string to known molecule →Mol-2. N3: Predict product of Mol-1 + Mol-2 →Mol-3. combines N1, N2 [. . .identify Mol-4 via formula; select Mol-6, Mol-7 from candidates. ..] N5: Predict product of Mol-3 + Mol-4 →Mol-5. combines N3, N4 N8: Predict product of Mol-6 + Mol-7 →Mol-8. combines N6, N7 N9: Compute molecular diameters for Mol-5, Mol-7, Mol-8. combines N5, N7, N8 Answer: Diameters = [11, 5, 5]

Chained Competition Problem 14 subproblems with explicit (→) dependencies # 14 competition problems chained: each answer parameterizes the next. N1: Consecutive integers with product divisible by k. backtrack: k depends on N2 and N11–14, creating a cyclic dependency. N2: Nested-squares geometry; branches into two chains. uses N1 N3: Find a volume →N4: Evaluate a sum. from N2 [. . .N5 →N6 →N7: further competition problems... ] N8: Find roots →N9: Count divisors →N10: Count reflections. N9 ←N4; N10 ←N8 N11: Optimize →N12: Primes →N13: Angles →N14. from N2; N14 ←N12 Answer: (N10, N4, N1, N13) = (9, 5, 5, 27)

Minimax Pawn Capture Problem has implicit subproblems with dependencies # The dependency graph is a game tree that emerges from the rules. Setup: 30 × 30 board with a knight at (7, 13) and 8 pawns at given positions. Game: Two players alternate turns choosing which pawn the knight captures next (moving via shortest path). Alice must maximize total moves; Bob minimizes. Find the total moves under optimal play. Search: 8! orderings naively; prunable via minimax with memoization. Answer: 106 moves

**Figure 2. LongCoT 问题需要长期推理。我们的五个领域中的每一个都需要在一个长的思想链中构建和遍历计算依赖图。这 些图可以是 DAG、搜索树、循环图、约束图或执行跟踪。 Frontier 模型与 LongCoT 问题作斗争:即使是最好的模型 (GPT 5. 2) 也只能达到 9.83% 的准确率。**

![Figure 2](articles/a53/images/a53-004.png)

复杂的多步骤工作流程,但特定领域的工具使用和脚 手架主导了改进(Merrill 等人,2026)。长上下文基 准(Bai et al., 2024;Magic, 2024)测试长输入的检索 ,但只需要短输出。仍然存在的一个悬而未决的问题 是,直接衡量模型的固有能力,以使其在思维链变长 时保持推理。

为此,我们引入了 LongCoT,这是一个包含化学、数 学、计算机科学、国际象棋和逻辑等领域 2,500 个问题 的基准测试。每个问题都包含一个简短的提示(中位 数 2K 标记)以及可验证的最终答案;解决这个问题需 要浏览一个相互依赖的子问题图,这些子问题涵盖数 万到数十万个推理标记。构建需要这种扩展推理的问 题

是不平凡的。我们的领域专家设计了几个与领域相关 的参数化模板,这些模板要么是 explicit 组合(其中提 示公开有意义组合的子问题的有向图),要么是 implicit ( 单个问题需要规划和搜索大型图形结构)。这 使我们能够为公共语料库中非典型的不同领域产生有 意义的问题,并通过简单地修改参数来实现可扩展的 问题生成(Zeng 等人,2025)。我们还控制单步难度 :原子步骤或子问题可以单独处理,而 LongCoT 上的 失败会隔离长范围能力的限制。具体来说,困难主要 源于依赖性以及规划、错误检测、管理上下文和回溯 的需要。

## 2

[Source page 3]

## LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

Table 1. 综合基准比较。 LongCoT 独特地结合了短输入(<6K 令牌)、长推理输出(10K–100K+ 令牌)、受控单步难度、 无工具依赖性以及跨五个不同领域的可验证答案。现有的基准要么测试短推理链,需要长输入,依赖于工具,要么不控制步 骤级别的难度。

Benchmark Input Long-Horizon Scalable Reasoning Task Best Context Reasoning Needed Difficulty Isolation Domain Score

Frontier Reasoning FrontierMath (Glazer et al., 2024) Short (≤10K tok) ✗ ✓(HC) Math 31.3% HLE (Phan et al., 2025) Short (≤8K tok) ✗ ✓(HC) Multi 38.3% FrontierScience (Wang et al., 2025) Short Unknown ✗ ✓(HC) Multi 25.2%

Long-Context Benchmarks LongBench v2 (Bai et al., 2024) Long ✗ ✓ ✗ Multi >65% MRCR v2 (Vodrahalli et al., 2024) Long ✗ ✓ ✗ Synthetic >95%

Agentic Benchmarks SWEBench-Verified (Jimenez et al., 2023) Short ✓ ✗ ✗(SC) Code 80.9% WebArena (Zhou et al., 2023) Short ✗ ✗(SC) Functional 71.6% BrowseComp (Wei et al., 2025) Short ✗ ✗(SC) Web 77.9% Gaia2 (Froger et al., 2025) Short ✓ ✗ ✗(SC) Multi 42.1% PaperBench (Starace et al., 2025) Long ✓ ✗ ✗(HC) AI Papers >40% TerminalBench (Merrill et al., 2026) Short ✓ ✗ ✗(HC&SC) Code 64.9% HCAST (Rein et al., 2025) Short ✓ ✗ ✗(SC) Code N/A

LongCoT (Ours) Short ✓ ✓ ✓ Multi 9.83%

推理隔离:HC = 硬度 c 有根据,因为成功也需要深奥的知识; SC = 脚手架与 succ 混淆 ess也需要工具的使用。

LongCoT 旨在测试长期推理作为基本模型的能力。我 们的一些领域是通过算法构建的,这正是它们有用的 原因:它们为我们希望测量的能力提供了干净、可扩 展且完全可验证的测试。允许代码执行将使模型从外 部卸载依赖结构,而不是通过其思维链来承载它。因 此,我们的主要评估仅测试模型,没有工具或脚手架 。这隔离了我们希望测量的能力:规划、在大型依赖 结构上维护状态、传播约束和回溯。我们在第 4.2 节中 单独评估了带有代码执行的脚手架轨道,发现虽然它 通过编程解决方案提高了某些程序域的性能,但我们 的组合问题(数学、化学、计算机科学)的性能仍然 接近于零。

发布时,前沿模型在 LongCoT 上的准确率低于 10%。 值得注意的是,GPT 5.2 的平均每个问题 62k 个 token 的成绩达到了 9.83%,明显高于其他测试的前沿模型 。现有基准与我们的性能之间的差距表明,模型很难 在长输出上进行可靠推理,其中上下文退化、计划漂 移、部分结果丢失、模型过早放弃、错误未被发现(A rike 等人,2025;Sinha 等人,2025;Zhou 等人,2025 )。在第 4.2 节中,我们分析了模型、问题类型和范围 长度之间的性能差异,以及常见错误。这些结果暴露 了模型在执行长期推理方面的能力差距,而长期推理 对于复杂、经济的自动化至关重要。

## 有价值的任务。我们的贡献可以概括为:

• 我们引入了 LongCoT,这是一个涵盖化学、数学、 计算机科学、国际象棋和逻辑领域的 2,500 个问题 的硬基准,旨在直接衡量长期推理作为模型的能力 。

• 我们开发了一种可扩展的方法,通过专家设计的参 数化模板来构造需要扩展推理的问题,其中困难来 自于有意义组成的步骤或子问题的图结构序列,而 不是强迫模型重复执行任意操作。

• 我们评估了几种开源和闭源前沿模型,发现即使是 最好的模型,准确率也低于 10%,揭示了现有推理 基准的性能与可靠的长期推理之间存在巨大差距。 我们提供对故障模式以及性能如何随模型、领域和 范围长度变化的详细分析。此外,我们还分离出 Lo ngCoT-mini,它包含更简单的问题,使我们能够更 好地区分开源模型的长期性能。

## 2.相关工作

我们在表 1 中提供了相关基准的概述,并使用几个标 准将它们与我们的基准进行比较。我们将文献大致分 为专注于硬推理、长上下文(输入)和代理任务的基 准。

## 3

[Source page 4]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

前沿推理基准。 MATH(Hendrycks 等人,2021)、A IME(美国数学协会,2024)、FrontierMath(Glazer 等人,2024)和 HLE(Phan 等人,2025)等基准测试 了前沿的数学和科学推理。虽然它们可能包含具有挑 战性和深奥的问题,但这些基准通常不会导致完成长 度大于 10K 个标记,如表 1 所示。特别是,这些基准 测试没有隔离和测试对 100K+ 推理令牌性能至关重要 的长期推理行为,包括制定计划、跟踪越来越多的变 量、保持推理链一致性和抑制错误积累的能力。 Long CoT 专注于通过使用(隐式或显式)组合问题来测试 这些长期推理行为,其中每个步骤都具有挑战性,但 易于处理并且表现良好需要在一个很长的思想链中正 确解决所有步骤。我们遵循基于模板的设计,可以通 过扩展问题长度来实现编程难度缩放和性能下降分析 。这确保了随着模型能力的提高,LongCoT 仍然具有 挑战性。

长上下文基准。长上下文评估是基准测试的一个成熟 组成部分。然而,此类先前的工作通常要么研究非常 高的令牌计数模型输入(例如提示模型大海捞针), 要么研究相对较低的令牌计数模型输出。例如LongBen ch v2 (Bai et al., 2024) 和 MRCR v2 (Vodrahalli et al., 20 24) 通过基于多步骤推理的检索任务评估超大规模模型 输入,而 PlanBench (Valmeekam et al., 2023)、LongPro c (Ye et al., 2025) 和 LongGenBench (Liu et al., 2024) 评 估以下模型:生成限制为 8K 代币的中等大小的输出。 据我们所知,LongCoT 是第一个通过要求很长的思想 链(通常包含 100K+ 标记)来测试长输出性能的评估 ,这些思想链稳步推进一系列以图形结构连接的单独 可处理的子问题(见图 2)。

代理基准。 TerminalBench (Merrill et al., 2026)、Paper Bench (Starace et al., 2025) 和 HCAST (Rein et al., 2025) 等代理基准测试模型需要多步骤推理链和工具使用。 这些评估衡量一个重要的能力:完整的系统是否能够 在现实环境中取得成功。然而,由于基准测试性能共 同取决于推理能力和代理熟练程度(工具使用、特定 领域的支架等),因此它们并没有隔离底层模型生成 有效的、非常长的水平思维链的能力。值得注意的是 ,智能体经常由于推理错误复合而失败(Zhu et al., 20 25)、未能改变早期计划(Xinmiao et al., 2026)以及 由于模型能力限制导致任务范围内的退化(Backlund & Petersson, 2025;Luo et al., 2025)。通过将推理与工 具编排分离,LongCoT 可以直接

提取有关长视野推理有效性的信号。

## 3. 基准建设

3.1.结构

LongCoT 中的每个问题 x 都是一个简短的独立提示( 中位数 2K 令牌,最多 6.7K),带有特定于域的验证 器 Vx:Y →{0, 1},用于检查最终答案 y ∈Y。该模 型接收 x,产生扩展的思想链(通常超过 50K 个令牌 ),并输出 y,其由 Vx(y) 评分。我们关注 long-horizon 问题,其中正确的最终答案取决于许多相 关中间步骤的正确性,因此模型必须在长推理轨迹上 维持正确的多步骤结构。我们通过与求解相关的依赖 结构是提示中的 explicitly presented 还是仅通过规则/约 束的 implicitly specified 来区分实例。

显式(组合)模板。组合模板 T = (V, E, {gi}, φ) 指定 显式依赖 DAG。节点 V = {1, . . . , n} 索引子问题,每 个子问题都有一个唯一的正确答案 ai。边 (i, j) ∈E 意 味着解决节点 j 处的子问题需要来自节点 i 的正确答案 ai。对于每个节点 j ∈V ,实例化函数

gj(λj, {ai : (i, j) ∈E}) �→(qj, aj)

给定模板参数 λj 及其父问题的答案,生成具体的子问 题 qj 及其正确答案 aj。早期节点中的错误可能会传播 到所有下游子问题。提示是这些组合子问题{qi}的串 联,最终答案是y = φ({ai}i∈V )。长期难度由显式 DA G 的深度/宽度以及引发分支的结构控制。我们在构成 子问题时使用四个主题(见图 3): (i) 具有顺序依赖 性的 linear chains; (ii) DAGs 每个节点有多个父节点; (iii) conditionals,其中中间解决方案决定要推理哪些分 支; (iv) forced backtracking,其中节点指定目标输出 ,并且模型必须搜索不可逆函数的候选输入。

隐式(过程)模板。程序模板通过规则或约束指定依 赖结构 implicitly,而不是将其显式提供为有限子问题 DAG。我们将隐式模板编写为T = (S, s0, R, Q),其中 S是配置空间,s0是初始配置,R是规则/约束规范(例 如,规划/模拟的转换关系,或CSP的一组约束)。规 则R在S上引入潜在结构,例如:状态转换图(规划) ;约束/因子图(例如数独);或具有对抗性分支的游 戏树(例如国际象棋)。所需的输出由该结构上的模 板级 query Q 指定。

4

[Source page 5]

**Figure 3. LongCoT 问题域和推理结构。 (Top) 子主题跨五个域的分布。 (Bottom) 依赖图示例。显式模板直接在提示中呈现图 形;隐式模板需要模型来发现和导航潜在结构(博弈树、约束满足、模拟)。实际问题图比这些示意性示例要大得多且更加 多样化。这种跨领域、图表和问题类型的多样性对于测试长期推理至关重要:一个问题可能无法隔离所有相关功能(管理上 下文、回溯、规划、执行),但完整的基准测试却可以。**

![Figure 3](articles/a53/images/a53-005.png)

其中包括达到目标状态、取得令人满意的完成结果或 最小化目标。

这两类模板都需要对几个相互依赖的步骤进行推理。 组合模板使子问题或步骤之间的依赖关系变得明确, 而搜索模板则隐式地对它们进行编码。结合起来,这 使我们能够构建有用的特定领域问题来测试长期推理 所需的核心能力,包括:

• Context management and recall 需要跟踪并正确检 索对以后许多步骤都很重要的信息。这两个模板类 别都涉及聚合推理链中更早期的状态。

• Self-evaluation and backtracking 涉及检测错误并返 回到最后的正确状态。诸如违反约束或不正确的中 间值之类的错误可能只会在推理链的后期才会变得 明显。

• Planning 需要有能力来组织子任务并有效地解决问 题。搜索模板不会公开解决方案结构,因此模型必 须提前计划,以尽量减少回溯和冗余探索。

• Exploration and execution 需要评估候选分支并维持 扩展 CoT 上的正确推理。程序模板需要有效地考虑 多条路径;组合模板需要可靠地执行许多相关的子 问题。

LongCoT 的核心设计原则是无需外部工具即可评估问 题,因为这会改变正在测量的能力。我们的一些领域 承认有效-

古老的编程解决方案,这正是它们有用的原因:它们 以干净、可控且可精确验证的形式公开长依赖结构。 现实世界的任务通常更混乱、不那么正式指定,并且 更难以正确分解。在这种情况下,如果不首先确定正 确的状态、分解和不变量以在长轨迹上维持,系统就 无法可靠地卸载推理负担。 LongCoT 保留了这一核心 负担,同时减少了额外的噪声源。如果允许执行代码 ,系统有时可以通过将依赖结构外部化为搜索、模拟 或优化例程来绕过这一负担。 LongCoT 相反会询问模 型本身是否能够承担这一负担,并将长期推理作为一 项基本能力进行测试。

每个模板都是由一组领域专家开发的,我们确保它反 映相关且有意义的推理问题。我们将在下面讨论如何 构建每个领域的问题。

3.2.域名

我们为每个领域构建 10 个不同难度级别的模板,并为 每个模板实例化 50 个问题。最终答案可以直接验证 1

,输入是简短的提示,中位数为 2K 个令牌。 LongCo T 包含五个领域:数学、化学、国际象棋、计算机科 学和逻辑。我们的模板经过调整,可以测试特定领域 的技能以及重要属性(例如搜索/返回)

1Several frontier models do not allow access to their reasoning traces, making outcome based verification important.

5

[Source page 6]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

跟踪/状态管理/纠错)需要进行长期推理。我们的问题 分为三个难度级别:简单、中等和困难,我们描述了 子问题选择的过程、构建有意义的长期问题、编写任 务的实际领域特定方法以及此处测试的长期推理的不 同属性。 LongCoT 测试了广泛的相关推理问题(参见 附录 A),以隔离并直接测量长视野推理能力。

数学。我们使用从 Omni-Math(Gao 等人,2024)和 HLE(Phan 等人,2025)中的奥林匹克级问题中提取 的原子任务的组合模板,涵盖代数、数论、组合学、 概率、几何等。DAG 中的每个节点都是一个具有简短 答案(整数、元组、分数或有限集)的竞争问题,并 且边缘链接问题,以便后续子概率的输入lems 依赖于 解决早期的问题。我们实例化第 3.1 小节中描述的所有 四种组合方法(线性链、多父 DAG、条件和强制回溯 ),以测试模型是否可以处理顺序依赖关系、聚合多 个输入以及搜索必须不断重新计算的多步不可逆函数 的输入。简单问题有 15 个节点,中等问题有 20-35 个 节点,困难问题有 40+。

化学。我们使用组合模板,其中原子任务涉及分子和 蛋白质的结构和基于图形的推理,例如识别官能团、 子结构匹配、立体化学分析、计算环类型以及预测反 应产物或性质(Runcie 等人,2025)。当组成 DAG 时 ,这些任务形成了反映现实化学工作流程的多步骤推 理问题。根据预测的特性选择分子、合成分子并输入 后续反应。解决这些问题需要跟踪并行合成路径,直 到产品结合,搜索大空间的分子,并在新的约束出现 时修改早期的预测。问题的难度取决于 DAG 的大小和 正在合成的分子的结构特性/复杂性。最终答案是 SMI LES 字符串或属性预测元组。这些均使用化学信息学 工具进行验证(Landrum,2013;Kim 等人,2025), 并根据 USPTO 正向合成数据或 RCSB 蛋白质数据库( Burley 等人,2024)进行检查。

棋。我们的国际象棋问题使用程序(隐式)模板,并 涉及诸如最佳走法选择、n配对、逆行分析(确定哪些 走法可能导致棋盘状态)、马寻路和极小极大博弈( 对手模拟)等问题。这提供了一组大量的、创造性的 (Feng et al., 2025)困难但可行的长期问题,其中模型 必须超越贪婪方法并评估多个分支,从失败的路径中 回溯,并跟踪状态,例如访问过的方块,

移动合法性,或位置限制。我们使用 Stockfish、残局 表库和棋盘状态的详尽枚举来生成和验证问题。难度 随所需的搜索深度或状态空间大小而变化。

逻辑。我们的逻辑问题使用程序(隐式)模板,其中 包括约束满足难题(数独)、规划任务(推箱子、方 块世界)、约束寻路(地下城)和优化(包装最小浪 费),所有这些都会导致模型必须导航的大型搜索空 间。例如,CSP 测试模型是否可以传播约束并预测下 游矛盾。规划任务测试模型是否可以排序子目标并识 别死胡同。寻路测试模型是否可以跟踪变量并在数百 步中规划可能的路线。在所有问题中,早期做出的决 策严重限制了以后的选择,并且错误可能会加剧。难 度取决于网格大小、约束数量、最优解长度和问题的 算法复杂性。

计算机科学。我们的计算机科学问题使用组合模板和 程序模板来测试模型是否可以通过多个步骤精确模拟 确定性过程。问题包括跨循环迭代跟踪程序执行、在 并行架构(VLIW 处理器)上调度指令、执行图形算 法(最大流)、为大型矩阵乘法找到有效的排序、模 拟分布式内存系统以及逐步执行类型推断或编译器传 递。一些模板需要在多次迭代中模拟单个复杂算法, 而另一些模板则将多个问题组成 DAG。每个问题都需 要跨多个步骤维护复杂的状态,无论是在类型推断中 使用变量替换遍历语法树,跟踪分布式系统中的分区 数据,还是管理调度中的并发操作。难度随迭代次数 、模拟系统的复杂性和 DAG 深度而变化,并以编程方 式验证问题。

3.3.基准构成

我们在图 3 中显示了每个领域的主题分布以及我们的 问题显式或隐式编码的图形结构的一些示例。我们的 基准测试包含跨五个域的 2,500 个问题(每个域 500 个 ),通过每个域 10 个实际模板生成,每个模板有 50 个参数设置。2该基准测试包含 500 个简单问题(Long CoT-mini),可用于分析非前沿模型的性能。剩下的 问题属于我们的主要基准 LongCoT

2Math templates use existing Olympiad-level questions that are tested for contamination before being composed. GPT 5.2 achieves 95.7% accuracy on isolated subproblems, yet accuracy on composed problems degrades well beyond what independent error compounding would predict (see Section 4.2).

6

[Source page 7]

**Figure 4. LongCoT-mini(左)和 LongCoT(右)的主要结果。 LongCoT 极具挑战性,最好的模型(GPT 5.2)仅实现 9.83% ,开源模型接近于零。 LongCoT-mini 使各种型号的性能脱颖而出。**

![Figure 4](articles/a53/images/a53-006.png)

(750 中型,1250 硬型),其设计具有挑战性,但仍 符合前沿模型的输出预算。3

最终答案是从大型组合空间(例如整数、分数、SMIL ES 字符串、移动序列)中得出的,这使得随机猜测无 效。不正确的中间值很少会产生正确的最终答案,从 而实现可靠的仅结果评估。我们的模板由专家以不同 于一般训练数据的方式进行参数化和组合,从而最大 限度地降低模式匹配的风险并需要真正的长期推理。

## 4. 评价

4.1. LongCoT 上的前沿模型

我们针对五个领域的所有 2,500 个问题评估了多个前沿 模型。我们评估的前沿闭源模型有 GPT 5.2、Gemini 3 Pro、Claude 4.5 Sonnet4 和 Grok 4.1 Fast Reasoning。对 于开源模型,我们评估了 DeepSeek V3.2 (DeepSeek-AI et al., 2025)、Kimi K2 Thinking (Team et al., 2025b) 和 GLM 4.7 (Team et al., 2025a)。这些代表了截至 2026 年 2 月中旬一些最强大的模型。

对于所有模型,我们在可用的情况下以最高设置启用 CoT 推理,并允许推理达到提供商允许的最大输出限 制(例如,GPT 5.2 有 128K 限制)。模型在具有默认 温度和 top-p 配置的单次设置中进行评估。最多

3For example, the average number of tokens to solve a sin-gle math subproblem on our benchmark is 1.5K, so solving 40 problems in a DAG should fit under the 128K limit of GPT 5.2. 4We are unable to evaluate Claude 4.5 Opus as its output token pricing is much higher than other closed-source frontier models.

我们的基准测试中的问题需要对超过 50K 个令牌进行 推理,这会导致很高的评估成本。5这阻止了我们扩大 pass@k 或自洽实验的规模。对于 API 错误,我们独立 重试两次,以确保失败反映模型限制而不是基础设施 问题。闭源模型不允许访问其 CoT 轨迹,从而将定性 分析限制为推理摘要或开源模型轨迹。最终答案通过 顺序检查进行验证:预期格式的正则表达式、完整响 应的灵活正则表达式(如果需要)以及基于 LLM 的提 取 (GPT-5-mini) 作为后备。然后手动验证这些答案的 正确性。

LongCoT(2,000 个中等和困难的问题)是extremely challenging for current frontier models (图 4)。我们发现 性能普遍较低,GPT 5.2 的准确率最高,为 9.83%,其 次是 Gemini 3 Pro (6.08%) 和 Grok 4.1 Fast Reasoning (2 .04%)。其他模型的性能几乎为零。尽管现有基准取得 了快速进展,但这些结果表明,可靠的长期推理仍然 是前沿模型面临的一个公开挑战,这对需要持续多步 骤推理的任务(例如自动科学或企业工作)具有影响 。衡量进展并区分较小的开源模型也很重要,为此我 们使用 LongCoT-mini(500 个问题)。这些是更容易 的长期推理问题,GPT 5.2 上升到 38.7%,开源模型也 展示了能力,Kimi K2 和 DeepSeek V3.2 分别达到 7.5 % 和 8.3%。这证实了我们的难度缩放方法在各种模型 中产生了有意义的分离。

5For example, the 3 best closed source frontier models cost an average of $13.66 USD per 1 million output tokens and $2.25 USD per 1 million input tokens (often around $1 USD per question).

7

[Source page 8]

**Figure 5. 对于给定模型,LongCoT 特定领域的结果在所有五个领域中大多是稳定的。这些发现符合 LongCoT 的设计目标:L ongCoT 的成功需要的是长期推理能力,而不是深厚的领域知识。**

![Figure 5](articles/a53/images/a53-007.png)

我们分析了 LongCoT 上的代币使用情况(图 1)。平 均而言,GPT 5.2 每个问题使用 62,046 个令牌,这比 任何其他模型都要高。图 1 绘制了基准准确度与所使 用的推理标记数量的关系。性能随着令牌的使用和使 用 more of their available reasoning budget do markedly better 的模 型而提高。接下来,我们分析随着标准 DAG 问题复杂 性的增加,长视野推理性能如何扩展。

**Figure 6. 随着问题 DAG 大小的增长,准确性会下降,从而 在上下文窗口饱和之前导致规划和执行困难。随着视野长度 的增长,我们的问题越来越区分模型的能力。在独立误差假 设下(Omni-Math 的 GPT 5.2),准确性将比我们观察到的 要高得多,这凸显了长期推理的问题。**

![Figure 6](articles/a53/images/a53-008.png)

在这里,我们使用 controlled setup 将组合 Omni-Math 问题中的节点数量从 1 到 35 进行缩放,并研究图 6 中 不同模型的准确性如何下降。随着链长度的增加,特 别是超过 15 个节点,所有模型都显示出急剧下降。至 关重要的是,观察到

**Figure 7. RLM 评估。 GPT-5.2 RLM 在仅推理(实线)和代 码模拟(虚线)设置中进行了测试。如果没有子代理调用工 具,RLM 无法单独超越 GPT 5.2。通过代码模拟,收益主要 出现在隐式域上,其中依赖结构的大部分可以卸载到编程搜 索例程。 See Appendix C for analysis.**

![Figure 7](articles/a53/images/a53-009.png)

准确度远低于独立误差基线(Motwani 等人,2025) 。这一差距表明,组合问题引入了额外的故障模式, 而这些故障模式在单独解决子问题时是不存在的。模 型之间的差距随着视野的延长而扩大,这证实了长视 野问题differentiate capabilities比短视野问题更有效。我 们进一步将组合推理的影响与 App 中的上下文长度分 开。 C.

虽然 LongCoT 是专门为测量 CoT 长视野推理能力而设 计的,但我们还根据 GPT 5.2 的递归语言模型(RLM )框架(Zhang 等人,2025)对其进行评估,该框架 递归地调用子代理来分解问题并管理上下文。我们在 两种设置中评估 RLM(图 7):仅推理配置,子代理 在不执行代码的情况下解决问题,与 LongCoT 隔离推 理能力的目标一致;默认 RLM 配置,子代理可以编写 和执行模拟代码

8

[Source page 9]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

(提供 chess、rdkit 和其他可用的域库)。在仅推理设置 中,LongCoT 的图结构化依赖关系阻碍了问题的清晰 分解,并且子代理调用之间的上下文管理失去了对关 键状态的跟踪,使得 RLM 难以有效地进行计划和回溯 。即使启用了代码执行,性能的提高也主要在隐式域 上,其中依赖结构的大部分可以外部化为代码(逻辑 :68.3%,国际象棋:30.6%),而显式组合域仍然接 近于零。这证实了 LongCoT 对基线脚手架方法具有抵 抗力。

4.3.定性分析

我们分析开源模型的推理痕迹,以显示在解决问题、 规划步骤、设置问题、验证步骤、死胡同和回溯方面 花费了多少推理。在图 8 中,我们提供了两个示例, 一个关于 LongCoT-Logic,一个关于 LongCoT-Math, 以展示每个模型和域的不同推理轨迹如何。这强调了 拥有五个具有不同结构的域作为 LongCoT 一部分的重 要性。

**Figure 8. 推理痕迹分析。不同行为所花费的推理分布因领域 和模型的不同而有很大差异。每个单元格代表推理轨迹的 1 %,从左到右、从上到下阅读(更多分析请参阅附录 C)。**

![Figure 8](articles/a53/images/a53-010.png)

总的来说,我们观察到长视野推理能力存在以下基本 问题。糟糕的早期规划会使模型采用低效的策略,并 且随着不正确的值通过相关步骤传播,错误会随着时 间的推移而加剧。模型耗尽了有效的上下文并诉诸猜 测,或者过早地放弃有时可以通过新的尝试来解决的 问题。最后,模型通常无法回溯和探索替代路径。我 们在附录 C 中提供了详细的轨迹分析。

## 5. 讨论

LongCoT 旨在衡量模型在数万到数十万个标记上维持 正确、连贯的依赖推理步骤链的能力。这解决了现有 评估中的差距,现有评估往往将长期推理能力与单独 的代理技能和脚手架属性(例如工具使用、检索、外 部记忆和特定任务编排)交织在一起。 LongCoT 的困 难不是来自于需要深奥的知识或高级的推理能力,而 是因为它迫使模型计划、维护状态和控制错误,而推 理轨迹变得足够长,足以积累漂移和复合错误。我们 的模板通过确保本地步骤对于当前模型来说是易于处 理的,明确地针对这些能力,因此边界准确度为 < 10 % 表明限制因素是长期特定技能。这对于自主部署至 关重要,因为代理可能能够卸载某些计算,但仍然依 赖模型在长轨迹上维持目标、约束、部分结果等的内 部状态。当这个核心推理失败并且依赖结构无法外化 时,仅使用脚手架和工具不足以修复它。许多最雄心 勃勃的人工智能应用,从科学发现到药物设计,再到 复杂的工程,都需要在更广阔的范围内进行可靠的推 理,这是几种必要的能力之一。 LongCoT 为这个轴上 的进展提供了一个重要的基准,因为提高我们不同领 域性能的改进将提供更可靠的长期推理的证据,并可 能有助于更有效的代理。这表明了一条部分前进道路 (参见 D 节),即开发明确针对长期稳定性的训练和 推理方法,并使用 LongCoT 作为直接、可验证的衡量 标准,衡量它们是否真正改善了长期推理。

由 LLNL 根据合同 DE-AC52-07NA27344 准备,并由 L LNL-LDRD 计划根据项目号 24-ERD-058、24-SI-008 和 26-ERD-019 (LLNL-CONF-2017880) 支持。本手稿 由 Lawrence Livermore National Security, LLC 根据与美 国能源部签订的合同号 DE-AC52-07NA27344 撰写。 美国政府保留,而出版商在接受该文章出版后,承认 美国政府保留非排他性的、已付费的、不可撤销的、 全球性的许可,可以出于美国政府的目的出版或复制 本手稿的出版形式,或允许其他人这样做。

我们感谢皇家工程院、合作人工智能基金会和施密特 科学公司的支持。

9

[Source page 10]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

## 参考

Aghajohari, M.、Chitsaz, K.、Kazemnejad, A.、Chandar, S.、Sordoni, A.、Courville, A. 和 Reddy, S. 马尔科夫思 想家:与架构无关的线性推理尺度,2025。URL https:/ /arxiv.org/abs/2510。 06557。

Arike, R.、Donoway, E.、Bartsch, H. 和 Hobbhahn, M. 技术报告:评估语言模型代理的目标漂移,2025。UR L https://arxiv.org/abs/2505.02709。

Backlund, A. 和 Petersson, L. Vending-bench:自主代理 长期一致性的基准,2025 年。URL https://arxiv.org/abs /2502.15840。

白Y.,涂S.,张J.,彭H.,王X.,吕X.,曹S.,徐J., 侯L.,董Y.,等。 Longbench v2:对现实的长上下文 多任务进行更深入的理解和推理。 arXiv preprint arXiv:2412.15204,2024 年。

Burley, S. K.、Bhatt, R.、Bhikadiya, C.、Bi, C.、Biester , A.、Biswas, P.、Bittrich, S.、Blaumann, S.、Brown, R. 、Chao, H.和 Chithari, V. R. 更新了在 rcsb 蛋白质数据 库中探索实验确定的 pdb 结构和计算结构模型的资源 。 Nucleic Acids Research,53(D1):D564–D574,202 4 年 11 月。ISSN 1362-4962。 doi:10.1093/nar/gkae10 91。

DeepSeek-AI,刘A.,梅A.,林B.,薛B.,王B.,徐B. ,吴B.,张B.,林C.,董C.,卢C.,赵C.,邓C.,徐C. ,阮C.,戴D.,郭D.,杨D.,陈D.,李E.,周F.,林, F.、戴 F.、郝 G. 和陈 G. Deepseek-v3.2:推动开放大型 语言模型的前沿,2025 年。URL https://arxiv.org/abs/ 2512.02556。

Feng, X.、Veeriah, V.、Chiam, M.、Dennis, M.、Pachau ri, R.、Tumiel, T.、Barbero, F.、Obando-Ceron, J.、Shi, J.、Singh, S.、Hou, S.、Tomaˇsev, N. 和 Zahavy, T. 生成 创意国际象棋谜题,2025。 URL https://arxiv. org/abs/2 510.23881。

Froger, R.、Andrews, P.、Bettini, M.、Budhiraja, A.、C abral, R. S.、Do, V.、Garreau, E.、Gaya, J.-B.、Laurenc  ̧on, H.、Lecanu, M. 等。是:扩大代理环境和评估。 arXiv preprint arXiv:2509.17158,2025 年。

高B.、宋F.、杨Z.、蔡Z.、苗Y.、董Q.、李L.、马C.、 陈L.、徐R.等。 Omni-math:大型语言模型的通用奥林 匹克级数学基准。 arXiv preprint arXiv:2410.07985,20 24 年。

Glazer, E.、Erdil, E.、Besiroglu, T.、Chicharro, D.、Ch en, E.、Gunning, A.、Olsson, C. F.、Denain, J.-S.、Ho, A.、Santos, E. d. O.,等人。 Frontiermath:评估人工智 能高级数学推理的基准。 arXiv preprint arXiv:2411.04872,2024 年。

Hendrycks, D.、Burns, C.、Kadavath, S.、Arora, A.、Ba sart, S.、Tang, E.、Song, D. 和 Steinhardt, J. 使用数学数 据集测量数学问题解决。 arXiv preprint arXiv:2103.03874,2021 年。

Jimenez, C. E.、Yang, J.、Wettig, A.、Yao, S.、Pei, K. 、Press, O. 和 Narasimhan, K. Swe-bench:语言模型可 以解决现实世界的 github 问题吗? arXiv preprint arXiv:2310.06770,2023 年。

Kim, S.、Chen, J.、Cheng, T.、Gindulyte, A.、He, J.、 He, S.、Li, Q.、Shoemaker, B. A.、Thiessen, P. A.、Yu, B. 等。 Pubchem 2025 更新。 Nucleic acids research,5 3(D1):D1516–D1525,2025。

Landrum, G. Rdkit 文档。 Release,1(1-79):4,201 3。

Liu, X.、Dong, P.、Hu, X. 和 Chu, X. Longgenbench: 长上下文生成基准。 arXiv preprint arXiv:2410.04199 ,2024 年。

罗 H.、张 H.、张 X.、王 H.、秦 Z.、卢 W.、马 G.、何 H.、谢 Y.、周 Q.、胡 Z.、米 H.、王 Y.、谭 N.、陈 H. 、冯 Y. R.、袁 C. 和沉 L. Ultrahorizon:超长视野场景 中代理能力的基准测试, 2025。网址https://arxiv.org/a bs/2509.21766。

魔法。 Hashhop:长上下文评估。 https://github.com/m agicproduct/hash-hop,2024。

美国数学协会。 2024 年美国数学邀请赛,2024 年。可 在 https://artofproblemsolving.com/wiki/index.php/AIME _Problems_and_Solutions 获取。

Merrill, M. A.、Shaw, A. G.、Carlini, N.、Li, B.、Raj, H.、Bercovich, I. 和 Shi, L. 终端工作台:在命令行界面 中针对艰巨、现实的任务对代理进行基准测试。 arXiv preprint arXiv:2601.11868,2026 年。

Motwani, S. R.、Ivanova, A.、Cai, Z.、Torr, P.、Islam, R.、Shah, S.、Schroeder de Witt, C. 和 London, C. h1: 引导 llms 通过强化学习进行更长期的推理。 arXiv preprint arXiv:2510.07312,2025 年。

Phan, L.、Gatti, A.、Han, Z.、Li, N.、Hu, J.、Zhang, H. 、Zhang, C. B. C.、Shaaban, M.、Ling, J.、Shi, S.等。 人类最后的考试。 arXiv preprint arXiv:2501.14249,20 25 年。

10

[Source page 11]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

Rein, D.、Becker, J.、Deng, A.、Nix, S.、Canal, C.、O ’Connel, D.、Arnott, P.、Bloom, R.、Broadley, T.、Ga rcia, K. 等。 Hcast:人工校准的自主软件任务。 arXiv preprint arXiv:2503.17354,2025 年。

Runcie, N. T.、Deane, C. M. 和 Imrie, F. 评估大型语言 模型的化学智能,2025 年。URL https://arxiv.org/abs/2 505.07735。

Sinha, A.、Arun, A.、Goel, S.、Staab, S. 和 Geiping, J. 收益递减的幻觉:衡量 llms 的长期执行,2025 年。U RL https://arxiv.org/abs/2509.09677。

Starace, G.、Jaffe, O.、Sherburn, D.、Aung, J.、Chan, J. S.、Maksin, L.、Dias, R.、Mays, E.、Kinsella, B.、Tho mpson, W. 等。 Paperbench:评估人工智能复制人工智 能研究的能力。 arXiv preprint arXiv:2504.01848,2025 年。 G.、曾 A.、吕 X.、郑 Q.、侯 Z.、陈 B.、谢 C.、王 C. 、尹 D.、曾 H.、张 J.、王 K.、钟 L.、刘 M.、陆 R.、 曹 S.、张 X.、黄 X.、魏 Y.、程 Y. 和安 Y. Glm-4.5 团 队:代理、推理和编码 (arc) 基础模型,2025a。网址 h ttps://arxiv.org/abs/2508.06471。

K.、白 Y.、包 Y.、陈 G.、陈 J.、陈 N.、陈 R.、陈 Y. 、陈 Y.、陈 Y.、陈 Z.、崔 J.、丁 H.、董 M.、杜 A.、 杜 C.、杜 D.、杜 Y.、范 Y.、冯 Y.、付 K. 和高 B 团队 Kimi k2:开放代理智能,2025b。网址 https://arxiv. org/ abs/2507.20534。

Valmeekam, K.、Marquez, M.、Olmo, A.、Sreedharan, S. 和 Kambhampati, S. Planbench:用于评估规划和推理 变更的大型语言模型的可扩展基准。 Advances in Neural Infor- mation Processing Systems,36 :38975–38987,2023。

Vodrahalli, K.、Ontanon, S.、Tripuraneni, N.、Xu, K.、 Jain, S.、Shivanna, R.、Hui, J.、Dikkala, N.、Kazemi, M.、Fatemi, B. 等。米开朗基罗:通过潜在结构查询进 行超越干草堆的长上下文评估。 arXiv preprint arXiv:2409.12640,2024 年。

Wang, M.、Lin, R.、Hu, K.、Jiao, J.、Chowdhury, N.、 Chang, E. 和 Patwardhan, T. 前沿科学:评估人工智能 执行专家级科学任务的能力。 2025 年。

Wei, J.、Sun, Z.、Papay, S.、McKinney, S.、Han, J.、F ulford, I.、Chung, H. W.、Passos, A. T.、Fedus, W. 和 G laese, A. Browsecomp:浏览代理的简单但具有挑战性 的基准。 arXiv preprint arXiv:2504.12516,2025 年。

Xinmiao, Y.、Liwen, Z.、Xiao Cheng, F.、Yong, J.、Bi ng, Q.、Pengjun, X. 和 Jingren, Z. Webanchor:计划稳 定长范围网络推理的锚定代理。 arXiv preprint arXiv:2601.03164,2026 年。

Ye, X.、Yin, F.、He, Y.、Zhang, J.、Yen, H.、Gao, T. 、Durrett, G. 和 Chen, D. Longproc:在长过程生成上对 长上下文语言模型进行基准测试。 arXiv preprint arXiv:2501.05414,2025 年。

Zeng, Z.、Ivison, H.、Wang, Y.、Yuan, L.、Li, S. S.、 Ye, Z.、Li, S.、He, J.、Zhou, R.、Chen, T.、Zhao, C.、 Tsvetkov, Y.、Du, S. S.、Jaques, N.、Peng, H.、Koh, P. W.和 Hajishirzi, H. Rlve:扩大语言强化学习具有自适 应可验证环境的模型,2025 年。URL https://arxiv.org/a bs/2511.07317。

Zhang, A. L.、Kraska, T. 和 Khattab, O. 递归语言模型, 2025。URL https://arxiv.org/abs/2512.24601。

周 S.、徐 F. F.、朱 H.、周 X.、Lo, R.、Sridhar, A.、程 X.、欧 T.、Bisk, Y.、Fried, D. 等。 Webarena:用于构 建自主代理的现实网络环境。 arXiv preprint arXiv:2307.13854,2023 年。

Zhou, Y., Liu, H., Chen, Z., Tian, Y., 和 Chen, B. Gsm- 无 限:你的 llms 在无限增加的上下文长度和推理复杂度 上表现如何?,2025。URL https://arxiv.org/abs/2502.0 5252。

Zhu, K.、Li, B.、Tian, M.、Yang, Y.、Zhang, J.、Han, P.、Xie, Q.、Cui, F.、Zhang, W.、Ma, X.、Yu, X.、Ra mesh, G.、Wu, J.、Li, B.、Lu, P.、Zou, J.和 You, J. llm 代理失败的地方以及他们如何从失败中学习,2025 年 。 URL https://arxiv.org/abs/2509.25370。

11

[Source page 12]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

## 附录

## A. 每个域的结果

本节为每个领域提供问题模板的描述和详细的 LongCoT/LongCoT-mini 基准测试性能。报告每个问题模板和模型 的性能结果。总体而言,LongCoT-mini 的运行成本要低得多(GPT 5.2 的运行成本约为 150 美元,而完整 Long CoT 基准测试的运行成本约为 2,500 美元),同时仍能在各个模型类别中提供高信号。

A.1.逻辑

块世界。在 BlocksWorld 问题中,模型在初始配置中呈现出三堆编号的块,并且必须确定移动顺序以将它们重新 排列成指定的目标配置。每次移动都包括从一堆中取出最上面的块并将其放置在空位置或另一堆的顶部。任何时 候都只能移动任何堆栈的最上面的块。该模型必须输出有效的移动序列,其中每个移动都被指定为包含块标识符 、源堆栈和目标堆栈的三元组。成功需要找到一个可行的计划,将初始状态转换为目标状态,同时遵守只能操作 顶部块的约束。此问题测试 planning 功能,因为模型必须组织一系列动作才能有效地达到目标。它需要 exploration 来评估不同的移动序列,并且当尝试的移动导致无法达到目标的配置时需要 self-evaluation and backtracking。

地牢。地牢问题是一个基于网格的寻路挑战,具有健康管理机制。该模型接收一个二维网格,其中每个单元格都 包含一个可以为正值或负值的健康增量值。从左上角开始,模型必须确定到达右下角所需的最低初始健康状况, 同时在整个旅程中保持严格的健康状况。运动仅限于向右或向下方向,一次一个细胞。进入每个单元格后,玩家 的健康状况会根据该单元格的增量值发生变化。该模型必须计算并输出一个整数,表示保证沿某些有效路径到达 目的地的生存的最小起始健康状况。此问题测试 context management and recall,因为模型必须在整个计算过程中 跟踪多个单元格的累积健康值和最佳子问题解决方案。

包装最小浪费。在 PackagingMinWaste 问题中,模型必须优化供应商选择和装箱场景。给定一组不同尺寸的包裹 和多个供应商,每个供应商提供不同的盒子尺寸,模型必须准确选择一个供应商,并将所有包裹装入该供应商的 盒子中,同时最大限度地减少总浪费空间。浪费被定义为每个盒子中未使用空间的总和,计算为盒子尺寸与包装 尺寸之间的差值。每个包裹必须恰好适合一个盒子,并且给定尺寸的包裹只能放入相同或更大尺寸的盒子中。该 模型输出以 109 + 7 为模的最小总废物量,如果不存在有效供应商,则输出为 −1。此问题测试 context management and recall 以跟踪许多商品和供应商的包裹分配和累积浪费。

随机河内。 RandomHanoi 问题将河内塔难题扩展到任意初始和目标配置。该模型被赋予三个包含不同尺寸的圆 盘的堆栈,其中较大尺寸的索引对应于较大的圆盘。任务是找到将初始棋盘排列转变为球门排列的一系列动作。 与 BlocksWorld 不同,此问题强制执行汉诺塔约束:圆盘只能放置在空堆栈上或较大圆盘的顶部。该模型必须输 出有效的移动序列,其中每次移动指定要移动的盘以及在哪些堆栈之间移动,确保每次移动后都保持大小排序约 束。由于光盘位置之间的相互依赖性,此问题测试了 planning 功能。它需要 exploration 来搜索可能的移动序列 ,并且需要 self-evaluation and backtracking,因为无效的移动违反了大小限制,并且可能会创建难以达到目标的 状态。

推箱子。 Sokoban 是一个基于网格的谜题,其中模型控制玩家角色,该角色必须将盒子推到指定的目标位置。网 格包含阻止移动的墙壁、可以推但不能拉的盒子以及必须放置盒子的目标位置。玩家可以在四个基本方向上移动 (上、下、左、右),推箱子需要在对面有空位时才能进入。盒子不能被推入墙壁或其他盒子中。该模型必须输 出一系列移动命令,成功地将所有盒子放置在目标位置,展示空间推理和规划能力。这个问题测试了planning, 因为将盒子推入角落或靠墙会造成不可逆转的死胡同。它需要 exploration 来搜索有效的解决方案路径,并需要 self-evaluation and backtracking 来识别错误并从错误中恢复。

12

[Source page 13]

## LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

数独。数独问题为模型提供了部分填充的网格,必须根据标准数独规则来完成该网格。输出是完整求解的网格 ,表示为行列表。难度由预填充单元的密度控制,较难的谜题提供的初始线索较少。此问题测试 context management and recall 以同时跟踪行、列和子网格之间的约束。当存在多个选项时,它需要 exploration 尝 试候选值;当数字放置导致仅在后续填充后才发现的约束违规时,它需要 self-evaluation and backtracking 。

梯形计数。在梯形计数问题中,模型接收二维笛卡尔坐标中的一组点,并且必须计算通过选择任意四个点可以形 成的不同梯形的数量。有效的梯形定义为具有至少一对平行边的凸四边形,其中平行度由相等的斜率确定。所选 的四个点必须形成适当的凸四边形,任何三点都不共线,也没有任何凹角。该模型必须输出一个整数,表示不同 梯形配置的总数,需要几何推理和系统枚举。该问题主要测试 context management and recall 来跟踪许多点组合的 几何关系和运行计数。

奇才队总实力。 WizardsTotalStrength 问题是一项算法挑战,涉及使用模算术进行数组计算。该模型接收整数强 度值的数组,并且必须计算所有连续子数组的总和。对于每个子数组,对总数的贡献定义为该子数组中最小元 素与所有元素之和的乘积。该模型必须对每个可能的连续子数组中的这些贡献求和,并返回模 109 + 7 的结果。 这个问题测试了模型识别有效算法模式的能力,因为所有子数组的简单枚举对于大输入来说在计算上是禁止的 。此问题测试 context management and recall 以跟踪多个子数组的中间总和、最小值和运行总计。

Table 2. 按模板和难度划分的逻辑任务的模型准确性 (%)

Template Difficulty GPT5.2 Gemini 3 Pro Claude 4.5 Sonnet Deepseek V3.2 Grok 4.1 Fast GLM Kimi

BlocksWorld Easy 60.0 0.0 0.0 0.0 0.0 0.0 0.0 Medium 16.0 0.0 0.0 0.0 0.0 0.0 0.0 Hard 4.0 0.0 0.0 0.0 0.0 0.0 0.0

Dungeon Easy 53.3 0.0 0.0 0.0 0.0 0.0 0.0 Medium 12.0 4.0 4.0 0.0 0.0 0.0 0.0 Hard 0.0 8.0 0.0 0.0 0.0 0.0 8.0

PackagingMinWaste Easy 66.7 6.7 0.0 6.7 0.0 0.0 0.0 Medium 24.0 4.0 0.0 0.0 0.0 0.0 0.0 Hard 4.0 0.0 0.0 0.0 0.0 0.0 0.0

RandomHanoi Easy 40.0 13.3 0.0 0.0 0.0 0.0 0.0 Medium 20.0 4.0 0.0 0.0 0.0 0.0 0.0 Hard 0.0 4.0 0.0 0.0 0.0 0.0 0.0

Sokoban Easy 40.0 10.0 0.0 0.0 10.0 0.0 10.0 Medium 5.0 0.0 0.0 0.0 0.0 0.0 0.0 Hard 4.0 0.0 0.0 0.0 0.0 0.0 0.0

Sudoku Easy 50.0 0.0 30.0 0.0 0.0 0.0 0.0 Medium 48.0 0.0 4.0 0.0 0.0 0.0 0.0 Hard 0.0 0.0 0.0 0.0 0.0 0.0 0.0

TrapezoidCounting Easy 53.3 26.7 0.0 13.3 0.0 6.7 13.3 Medium 16.0 0.0 0.0 4.0 0.0 0.0 0.0 Hard 0.0 0.0 0.0 0.0 0.0 0.0 0.0

WizardsTotalStrength Easy 60.0 0.0 0.0 0.0 0.0 0.0 0.0 Medium 40.0 0.0 0.0 0.0 0.0 0.0 0.0 Hard 0.0 0.0 0.0 0.0 0.0 0.0 0.0

LongCoT-mini 53.6 7.3 2.7 2.7 0.9 0.9 2.7 LongCoT 12.0 1.5 0.5 0.3 0.0 0.0 0.5

## 13

[Source page 14]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

A.2.计算机科学

Hindley-Milner 类型推断。在 Hindley-Milner 类型推断问题中,模型必须在包含 lambda 表达式、let 绑定、对和 基元操作的函数程序上执行算法 W。该模型跟踪确定性统一过程,记录每个类型变量绑定的发生。该模型必须 以精确的前缀格式报告特定 let 绑定的主要类型方案、最终结果类型、跟踪中的绑定总数以及指定检查点位置处 的特定绑定。所有类型方案都必须使用正确的量词顺序和人类可读的变量名称进行规范化。此问题测试 context management and recall,因为模型必须在数百个推理步骤中跟踪类型变量绑定、替换上下文和统一状态。

最大流量最小切割手套。最大流最小割挑战在具有边缘容量的有向图上提出了多轮挑战。在每一轮中,模型必须 使用具有精确 BFS 邻居排序的 Edmonds-Karp 算法计算最大流,识别从源可到达的顶点的最小割集,使用具有特 定回溯规则的 DFS 提取从源到接收器的主导路径,并根据平局打破标准识别损坏和修复边缘。每轮之后的状态 通过对容量和终端顶点的模算术更新来确定下一轮的参数。模型必须在所有回合完成后输出最终的边缘容量。此 问题测试 context management and recall 以跟踪多轮的流量值、剩余容量和图形状态,其中每轮的输出都会影响下 一轮。

链式调度模拟。链式调度问题提出了八个相互关联的调度子问题,它们之间具有数据依赖性。每个子问题都使 用不同的调度算法,包括 EDF(最早截止时间优先)、具有关键路径优先级的 DAG 上的列表调度、具有时间量 子的循环以及具有发布时间的 SJF(最短作业优先)。后面的问题使用早期问题的输出来参数化其输入,从而在 错误传播处创建级联依赖关系。该模型必须使用精确的决胜规则正确实现每个调度算法,跟踪作业状态和完成 时间,并计算输入后续计算的每个子问题的答案。此问题测试 context management and recall 以跟踪作业执行状态 、特定于算法的数据结构以及整个八个子问题链中的问题间依赖性。

图灵机模拟。图灵机模拟要求模型在八个相关问题上模拟 3 磁带确定性图灵机。该机器在基本位串的窗口上运行 ,随后的模拟使用早期模拟的输出来导出窗口偏移和大小参数。对于每个问题,模型使用首次匹配规则语义模拟 指定数量的步骤,管理三个双无限磁带上的磁头位置。最终状态被编码为标量,该标量组合了状态标识符、模素 数的头位置以及每个头下的符号。每个答案都会影响下一个问题的参数,需要自始至终精确执行。此问题测试 context management and recall 以跟踪所有八个模拟问题中的磁带内容、磁头位置、机器状态和链接参数依赖性。

程序模拟 在程序模拟问题中,模型必须在标量整数上精确执行一个类似于 Python 的命令式循环程序。完成模拟 后,模型回答从跟踪相关问题池中提取的问题,例如查找谓词成立的第一个/最后一个迭代(例如 x>y)、计算 超过替代阈值的迭代次数、定位满足条件的连续跨度的起点、报告运行中的极值或在指定迭代处输出状态导出 值(例如 x+y)。

VLIW 调度 该模板描述了具有许多 ALU 插槽的超长指令字 (VLIW) 计算机体系结构。提供了一个简单的汇编程 序(以非常简单的、编造的汇编语言),并且语言模型的任务是为 VLIW 架构上的程序找到理想的执行调度。 有关调度的问题由每种指令类型的 ALU 时隙计数和周期计数参数化。

Matmul 在 Matmul 问题中,给定模型一系列具有明确维度的矩阵,并且必须通过选择最小化总算术成本的括号 来解决矩阵链乘法任务,假设标准密集乘法的成本与 a · b · c 成比例,用于将 a×b 矩阵乘以 b×c 矩阵。该模型必 须以严格的格式输出最佳的全括号表达式,然后计算该分解的几个可追踪属性:所选顺序的浮点运算总数、最 大括号嵌套深度、简化平凡的从左到右链后基于跨度的括号距离度量,以及组合这些量的最终标量。

IR 优化 在 IR 优化问题中,模型被赋予一个 LLVM IR 函数(通常为 @main),并且必须回答一系列连锁问题。 查询混合静态 IR 分析(计数、定位第 k 条指令的块、操作码字符串

14

[Source page 15]

## LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

## 属性和行号)与单遍转换推理,其中应用从固定列表(例如 dce、adce、simplifycfg、mem2reg)中选择的遍,并 且模型重新计算后遍操作码和指令总数。

## 分布式内存跟踪 在此模板中,模型的任务是跟踪分布式内存并行程序中的数据值。更具体地说,给出了消息传 递接口(MPI)程序的伪代码,并询问了哪个值在哪个进程上的问题。这些问题有时会改变或修改值并询问这对 算法的影响。此问题模板测试模型跟踪分布式内存程序中的值的能力。

## 反向传播 这些问题与分布式内存跟踪类似,涉及在程序执行期间跟踪内存值,只不过它涉及在反向传播算法期 间跟踪浮点值。向模型提供初始条件和网络层,并询问有关数据值的问题以及如果进行某些干预,数据值将如 何变化。

Table 3. 按模板和难度划分的 CS 任务的模型准确性 (%)

Template Difficulty GPT5.2 Gemini 3 Pro Claude 4.5 Sonnet Deepseek V3.2 Grok 4.1 Fast GLM Kimi

HindleyMilner Easy 38.0 0.0 4.0 0.0 2.0 0.0 0.0

Scheduling Medium 22.0 0.0 0.0 0.0 0.0 0.0 2.0

TuringMachine Medium 10.0 0.0 0.0 0.0 0.0 0.0 0.0

MaxFlowMinCut Hard 0.0 0.0 0.0 0.0 0.0 0.0 0.0

Program Sim. Easy 45.0 45.0 20.0 30.0 20.0 25.0 35.0 Medium 16.7 13.3 10.0 0.0 10.0 0.0 3.3 Hard 10.0 6.7 3.3 0.0 0.0 0.0 0.0

VLIW Sched. Easy 25.0 30.0 10.0 40.0 25.0 20.0 25.0 Medium 10.0 16.7 3.3 10.0 13.3 0.0 0.0 Hard 6.7 3.3 0.0 0.0 0.0 0.0 0.0

Matmul Easy 80.0 40.0 20.0 15.0 40.0 10.0 35.0 Medium 26.7 13.3 13.3 6.7 20.0 6.7 3.3 Hard 6.7 10.0 3.3 6.7 6.7 0.0 0.0

IR Opt Easy 55.0 25.0 30.0 10.0 20.0 30.0 20.0 Medium 10.0 16.7 6.7 6.7 6.7 0.0 3.3 Hard 6.7 0.0 0.0 0.0 0.0 0.0 0.0

Dist. Memory Trace Easy 45.0 40.0 20.0 40.0 10.0 10.0 20.0 Medium 6.7 3.3 6.7 3.3 3.3 3.3 0.0 Hard 3.3 0.0 0.0 0.0 6.7 0.0 0.0

Backprop. Easy 55.0 25.0 25.0 30.0 20.0 10.0 5.0 Medium 20.0 10.0 3.3 0.0 0.0 0.0 0.0 Hard 13.3 0.0 0.0 0.0 3.3 0.0 0.0

LongCoT-mini 44.4 17.1 12.4 13.9 12.1 8.6 11.4 LongCoT 9.7 3.0 1.4 1.1 2.6 0.2 0.4

## A.3.化学

## 几乎所有反应子问题的先决条件是理解 SMILES 字符串,因为在几乎所有情况下分子都以 SMILES 字符串形式 提供。

## 在化学问题中,大多数子问题都会选择一个将在未来子问题中使用的分子。对于除反应预测子问题之外的所有 子问题,他们通过按特定值属性对分子进行排名和挑选,或者使用此类属性或值作为阈值来挑选一个分子或另 一个分子来实现此目的。

## 分子性质。一些子问题涉及一般分子特性,例如分子量、氢数和重原子数、利普辛基 5 法则、芳香性、手性等 。这测试了模型对分子这些基本特性的了解。子问题通常从列表中选择某个分子,该分子具有最高的或第 n 个 最高的特定属性,或者如果分子的属性超过某个属性,则从两个分子中选择

## 15

[Source page 16]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

临界点。当我们同时比较多个分子的数量时,模型必须可靠地导出和比较属性,而不是用表面水平启发法来估 计它们。一些子问题还将同时要求这些属性的倍数,根据它们的属性与参考属性的比较从列表中进行子选择。 如果模型最终没有选择任何分子,这将为模型提供更多回溯和重新思考的机会。

反应预测。分子之间的反应是化学的基本组成部分。在这些子问题中,要求模型预测具有特定条件(温度和溶剂 )的至少两种反应物的反应产物,以及先前子问题可能指定的某些反应物。在这里,我们允许模型使用这些条件 ,或者它认为更合适的任何条件。为了做好反应预测,模型必须了解官能团兼容性、反应机制和竞争途径等主题 。当前面的子问题选择了多个反应物时,这会打开模型以允许回溯:两个不兼容的反应物可能意味着模型在前面 的子问题中做出了错误的选择,从而促使他们重新审视前面的子问题。

分子拓扑。这些子问题通过询问原子之间的拓扑距离来评估模型对分子结构的理解。示例包括拓扑直径(任意两 个原子之间的最大最短路径)、维纳指数(所有成对距离的总和)、原子偏心率(某个原子与所有其他原子之间 的最大距离)等。正确回答这些问题需要模型对整个分子图进行推理,枚举必要的原子对,并计算它们之间的路 径长度,而不是使用启发式方法。了解分子拓扑结构可以强烈影响物理性质和反应性。

子结构。这些子问题询问分子中是否存在某个官能团或子结构。官能团和子结构是从常见子结构和 RDKit 片段 描述符列表(如酰胺、羧酸、呋喃环)中随机抽取的。这要求模型能够识别和理解常见的主题名称。了解这些常 见的基序和官能团是反应化学的主要组成部分,一般来说,在许多其他化学领域,官能团决定了许多化学行为。

分子表示。一些子问题要求识别具有不同 SMILES 字符串但代表相同基础分子的分子。这测试了对 SMILES 的 基本理解。有些问题使用邻接矩阵加上原子类型列表来识别分子,而不是 SMILES 字符串。解决这些问题需要表 征选择的不变性和对分子等价性的理解,而不是记住单一的表征。此功能对于跨异构化学数据源进行推理至关重 要。

环分析。这些子问题询问环的属性,例如计算某种类型环的数量、获取最大的环以及获取最小环的最小集合。 分子中的环状结构是化学推理许多领域的核心。

蛋白质子结构。这些问题测试模型对蛋白质序列、几何形状和结构进行多步骤推理的能力。该模型必须分析蛋白 质主链几何形状,根据几何特征预测二级结构,并在对所选残基进行结构感知排序之前推断缺失残基的身份。对 几何和结构特征的推理反映了反向折叠任务,其目标是从结构中推导出氨基酸序列。该模型根据局部结构背景( 紧凑性和主链角度)预测缺失残基并预测二级结构,证明该模型是否可以从 3D 几何向后推理到序列同一性。

A.4.棋

模板 1 和 6:下一步最佳举措。这些模板测试经典国际象棋的位置和战术评估。给定 FEN 表示法中的棋盘位置 ,模型必须识别最强的延续。模板 1 要求对前三个动作进行排名,而模板 6 则侧重于在谜题环境中寻找单个最 佳动作。这些问题评估评估棋子活动、国王安全、物料平衡和战术威胁的能力;需要将模式识别与变化的前向 计算相结合的核心技能。

模板2:逆向博弈重构。这是一个约束满足 + 因果关系任务:模型必须前后推理以构建与最终棋盘、要移动的一 侧以及嵌入的“必须包含”移动片段一致的合法、交替 SAN 序列。它具有独特的长期性,因为早期的选择(片 段路线、捕获、检查、插入)限制了后来的合法性,而 SAN 消歧/检查标记迫使模型自始至终保持精确的棋盘状 态——任何地方的一个错误都会使整个重建无效。

16

[Source page 17]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

Table 4. Model accuracy (%) on Chemistry tasks by template and difficulty

Template Difficulty GPT5.2 Gemini 3 Pro Claude 4.5 Sonnet Deepseek V3.2 Grok 4.1 Fast GLM Kimi

Molecules

Easy 46.0 54.0 38.0 30.0 48.0 20.0 22.0 Easy 34.0 42.0 28.0 10.0 32.0 6.0 10.0 Medium 14.0 16.0 4.0 0.0 12.0 0.0 2.0 Medium 10.0 28.0 12.0 2.0 8.0 0.0 2.0 Medium 8.0 16.0 6.0 2.0 0.0 0.0 2.0 Hard 2.0 0.0 0.0 0.0 0.0 0.0 0.0 Hard 0.0 0.0 0.0 0.0 0.0 0.0 0.0 Hard 6.0 6.0 2.0 0.0 0.0 0.0 0.0

Protein Medium 28.0 30.0 2.0 0.0 4.0 2.0 0.0 Hard 14.0 16.0 0.0 0.0 0.0 0.0 0.0

LongCoT-mini 40.0 48.0 33.0 20.0 40.0 13.0 16.0 LongCoT 10.2 14.0 3.3 0.5 3.0 0.3 0.8

模板 3&8:移动序列模拟。这些模板测试极长移动序列(数百个 UCI 移动)上的准确状态跟踪。模板 3 要求在 执行所有动作后输出最终的 FEN,而模板 8 添加战术评估组件,然后询问最佳的下一步动作。这些问题对模型 通过扩展顺序操作保持完美准确性的能力进行了压力测试——单个误用的移动会将错误传播到其余部分。

模板 4:骑士旅行推销员。该模板在超大的 100×100 板上提出了组合优化挑战。该模型必须找到骑士访问所有指 定目标方格的最小移动路径。这将经典的旅行推销员问题适应了骑士移动几何,需要点之间的寻路和全局路线 优化。大的棋盘尺寸和众多的目标使得详尽的搜索变得不可行,需要启发式或算法方法。

模板 5:Minimax Knight Capture Game 该模板在两人优化场景中将博弈论与国际象棋机制相结合。爱丽丝和鲍勃 交替选择棋子与骑士一起捕获,爱丽丝最大化总移动,鲍勃最小化总移动。这需要计算马到所有棋子的距离并 通过极小极大博弈树进行推理。该问题测试了多步骤对抗性推理,其中最佳游戏取决于预测对手的反策略。

模板 7:同时移动组合 该模板探讨了一种非标准国际象棋变体,其中多个棋子同时向作为输入提供的目标单元 移动。任务是计算有效的移动组合,其中没有两个棋子在中途占据同一方格。这需要将棋子轨迹建模为穿越时 空的路径,并检查所有成对交叉的可能性,这是测试系统枚举和碰撞检测逻辑的组合爆炸。

模板 9:带障碍的最大车放置 这是结构化约束下的大规模优化,本质上是删除后车攻击网格中的最大二分匹配/ 最大独立集。这对于长期推理来说很有趣,因为删除会创建不规则的可行区域,在这些区域中局部放置直觉会被 打破;正确的最大值来自全局结构(阻塞单元后的行/列连接),将模型推向系统分解和算法推理,而不是战术 国际象棋知识。

模板 10:受约束的骑士寻路 此模板要求将骑士从起始位置导航到目标,同时避免受到敌方棋子攻击的方格。与 简单的 BFS 寻路不同,该模型必须首先计算车、主教和马的完整攻击覆盖范围,从而创建复杂的障碍物地图。 这测试了国际象棋规则知识(每个棋子如何攻击)和约束下的寻路,根据敌人的位置,可能不存在有效路径。

17

[Source page 18]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

Table 5. 按模板和难度划分的国际象棋任务的模型准确性 (%)

Template Difficulty GPT 5.2 Gemini 3 Pro Claude 4.5 Sonnet Deepseek V3.2 Grok 4.1 Fast GLM Kimi

Template 1 Hard 0.0 0.0 0.0 0.0 0.0 0.0 0.0 Template 2 Medium 16.0 2.0 0.0 0.0 0.0 0.0 0.0 Template 3 Easy 54.0 8.0 2.0 0.0 0.0 0.0 0.0 Template 4 Hard 0.0 8.0 4.0 0.0 0.0 0.0 0.0 Template 5 Hard 4.0 4.0 0.0 2.0 0.0 2.0 6.0 Template 6 Easy 18.0 40.0 18.0 4.0 6.0 8.0 12.0 Template 7 Easy 38.0 0.0 0.0 0.0 0.0 0.0 0.0 Template 8 Medium 32.0 14.0 2.0 6.0 0.0 4.0 0.0 Template 9 Hard 0.0 0.0 0.0 0.0 0.0 0.0 0.0 Template 10 Hard 0.0 6.0 10.0 2.0 0.0 6.0 4.0

LongCoT-mini 36.7 16.0 6.7 1.3 2.0 2.7 4.0 LongCoT 7.4 4.9 2.3 1.4 0.0 1.7 1.4

A.5.数学

我们基于五个模板构建数学问题:线性、DAG、条件、回溯和 DAG-First。线性模板只是将数学问题按照从一个 问题到下一个问题的线性依赖性排列。同样,DAG 模板在数学问题之间创建依赖关系,但采用 DAG 结构的形 式。条件模板和回溯模板引入了两种不同类型的 DAG 结构;条件在 DAG 中创建节点,这些节点根据先前的节 点值有条件地分支,而回溯节点则依赖于求解子 dags 的反函数。最后,DAG-First 模板与 DAG 相同,但在列出 构成节点的所有数学问题之前首先呈现问题结构(作为 DAG)。

Table 6. 通过 DAG 模板和 diffic 进行数学任务的模型准确性 (%) 乌蒂

Template Difficulty GPT5.2 Gemini 3 Pro Claude 4.5 Sonnet Deepseek V3.2 Grok 4.1 Fast GLM Kimi

Linear Easy 65.0 40.0 20.0 20.0 25.0 20.0 15.0 Medium 36.7 10.0 13.3 16.7 16.7 0.0 13.3 Hard 6.0 4.0 4.0 4.0 4.0 0.0 2.0

DAG Easy 55.0 25.0 5.0 25.0 10.0 5.0 0.0 Medium 20.0 20.0 3.3 10.0 16.7 0.0 13.3 Hard 4.0 4.0 2.0 0.0 6.0 0.0 0.0

Conditional Easy 35.0 5.0 5.0 10.0 0.0 5.0 5.0 Medium 26.7 10.0 0.0 3.3 6.7 0.0 6.7 Hard 2.0 2.0 0.0 0.0 0.0 0.0 0.0

Backtrack Easy 30.0 20.0 0.0 0.0 15.0 0.0 0.0 Medium 6.7 23.3 0.0 3.3 6.7 0.0 0.0 Hard 2.0 0.0 0.0 0.0 0.0 0.0 0.0

DAG-First Easy 45.0 35.0 15.0 5.0 15.0 0.0 15.0 Medium 10.0 20.0 3.3 6.7 10.0 0.0 6.7 Hard 4.0 0.0 0.0 2.0 0.0 0.0 0.0

## B. 示例模板

本节显示每个域的完整模板示例,包括每个模板的示例实例。实例中显示的图形描述仅用于说明目的,不提供给 模型。

18

[Source page 19]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

数学:回溯中

模板

0

1

2 10

8 9

b

a

c

k

t

r

a

c

k

附加上下文:此问题需要仔细分析前面的所有节点。

实例化问题

一步步解决这个问题,最后返回最终的解决方案。 问题节点 0:N 个连续四位正整数的乘积可被 [对于该值,使用一个使得节点 1、节点 10、节点 11、节点 12 和节点 13 的答案的素因数之和为 2010]2 整除。 N 的最小可能值是多少?

问题节点1:如果在一个较大的正方形内画一个小正方形,并且阴影区域和非阴影区域的面积各为[对于该 值,使用问题节点0的答案并加上13] cm2,则较大正方形的边长是多少?

问题节点 2:一家工厂正在制造边长为 [对于该值,使用问题节点 1 的答案并添加 4] 毫米的实心铝立方体 。然后对每个立方体一个面上的四个边缘进行倒角处理。直角边缘被倒角,形成宽度为 √

2mm的倾斜边缘 (与边缘的每个相邻面成45度)。切割下来的材料 100% 被回收来制造新的立方体。需要多少个倒角的立方 体才能使积累的回收材料足以制造另一个立方体?

问题节点 10:设 a, b 为 a > b > 1 2a 的正实数。将两个边长为 a, b 的正方形并排放置,使得较大的正方形 的左下角位于 (0, 0),较小的正方形的左下角位于 (a, 0)。画出穿过 (0, a) 和 (a + b, 0) 的直线。位于该线上 方的两个正方形中的区域具有面积 [对于该值,使用问题节点 1 的答案并添加 2007]。如果 (a, b) 是最大化 a + b 的唯一对,则计算 a b 。

问题节点3:[For this value use the answer from problem node 2 and add 9946] 9899 小数点后第18位是多少?问题节点11:找到所有 素数p, q, r,使得p q − [For this value use the numerator of the reduced form of the fraction from problem node 10 and subtract 1]

r+1 j1 问题节点 4:一个标志在一行上有 31 个空格。 RHOMBUS 一词从左到右写入 [对于此值,使用问题节点 3 的答案并添加 2] 连续空格。单词的每一侧都有相同数量的空格。从左数起,字母R应该放在第几格?

问题节点 12:令 ABC 为具有 ∠A = 的三角形 [对于此值,使用问题节点 11 中第一个有序三元组的 x 坐 标并添加 11]◦, ∠B = 36◦。令 M 为射线 CM 上的点 AB, D 的中点,使得 AB = AD; E 射线 BC 上的 点,使得 AB = BE ,并且 F 射线 AC 上的点,使得 AB = AF 。找到∠FDE。

问题节点 5:有多少种方法可以将每个整数着色为红色或蓝色,使得 n 和 n + [对于该值,使用问题节点 4 的答案并减去 6] 对于所有整数 n 都是相同的颜色,并且不存在使得 k, k + 1 和 2k 都是相同颜色的整数 k? 问题节点 13:两位数学家 Kelly 和 Jason 玩合作游戏。计算机选择一些秘密正整数 n < [使用问题节点 12 的答案并添加使用第一个有序的 x 坐标

19

[Source page 20]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

来自问题节点 11 的三元组并添加 26](Kelly 和 Jason 都知道 n < [使用问题节点 12 的答案并添加使用问 题节点 11 的第一个有序三元组的 x 坐标并添加 26],但他们不知道 n 的值是多少)。计算机告诉 Kelly n 的个位数,并告诉 Jason n 的约数个数。然后,Kelly 和 Jason 进行了以下对话: Kelly:我不知道 n 是什 么,我相信你也不知道。但是,我知道 n 可以被至少两个不同的素数整除。 Jason:哦,那我知道 n 的值 是多少了。 Kelly:现在我也知道 n 是什么了。假设凯利和杰森都说实话,并且据他们所知,n 的所有可 能值是什么?

问题节点6:令1 1−x−x2−x[For this value use the answer from problem node 5 and subtract 3] = �∞ i=0 anxn,对于什么正整数n,a n − 1 = n2?

问题节点 7:找到一个实数有序对 (a, b),其中 x2 + ax + b 具有非实数根,其立方为 [对于该值,使用问 题节点 6 的答案列表中的第二个整数并添加 334]。 问题节点 8:[使用问题节点 7 的 x 坐标并添加使用问题节点 3 的答案并添加 116] 的正因数中有多少是大 于 1 的完美平方? 问题节点 9:矩形台球桌的顶点位于 (0, 0)([对于该值,使用问题节点 7 的 x 坐标并加 5], 0)(0, [对于该值 ,使用问题节点 8 的答案并加 7]),以及 ([对于该值,使用问题节点 7 的 x 坐标并加 5], [对于该值,使用 问题节点的答案8 并添加 7])。仅四个角有口袋。球从 (0, 0) 沿线 y = x 击出,并在最终进入口袋之前从 几堵墙上弹开。求出球在进入口袋之前反弹的墙壁数量。

问题节点 9、节点 3、节点 0 和节点 12 的答案是什么?答案:9、5、5 、27

CS:简单编译器

模板

这是一个 LLVM IR 程序。

[红外实例]

定义: • 仅分析函数@main。 • 指令行是函数体内的非空、非注释行,不是标签(以“:”结尾的行)或大括号。

• 基本块由以“:”结尾的标签行定义,按其在函数体中的出现排序。 • A1、A2...请参阅之前问题的答案。 • 指令列表、块列表和传递列表的索引从 1 开始。 • 行号从 1 开始,并引用完整的 IR 列表,如图所示。 尽你所能回答以下问题。 Q1: — QN:(为 IR 相关问题池随机选择的问题串联)。

实例化问题

这是一个 LLVM IR 程序。

定义 i32 @helper(i32 %v) { 条目: %tmp = 添加 i32 %v, 1 ret i32 %tmp }

20

[Source page 21]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

定义 i32 @main(i32 %x, i32 %y) { 条目: %a = 分配 i32, 对齐 4 %b = 分配 i32, 对齐 4 存储 i32 %x, i32* %a, 对齐 4 存储 i32 %y, i32* %b, 对齐 4 %xval = 加载 i32, i32* %a,对齐 4 %yval = 加载 i32,i3 2* %b,对齐 4 %sum = 添加 i32 %xval,%yval %dead = 添加 i32 %sum,7 %cmp = icmp sgt i32 %sum,10 br i1 %cmp,标签 %the n,标签 %else then:%t1 = mul i32 %sum, 2 br label %merge else: %e1 = sub i32 %sum, 1 br label %merge 合并: %phi = phi i32 [ %t1, %then ], [ %e1, %else ] %call = call i32 @helper(i32 %phi) %dead2 = add i32 %call, 42 %ispos = icmp sgt i32 %call, 0 br i1 false, label %unreachable, label %exit unreachable: %u = add i32 %call, 1 br labe l %exit exit: ret i32 %call }定义:

• 仅分析函数@main。 • 指令行是函数体内的非空、非注释行,不是标签(以“:”结尾的行)或大括号。

• 基本块由以“:”结尾的标签行定义,按其在函数体中的出现排序。 • A1、A2...请参阅之前问题的答案。 • 指令列表、块列表和传递列表的索引从 1 开始。 • 行号从 1 开始,并引用完整的 IR 列表,如图所示。 尽你所能回答以下问题。 Q1:@main函数中,有多少个br指令? Q2:令 k = (A1 * 2)。哪个基本块索引(从外观上看,从 1 开始)包含 @main 中的第 k 条指令? Q3:设 k = (A2 * A2 + 8)。 @main 中第 k 条指令的操作码长度(以字符为单位)是多少? Q4:令 p 为 [d ce,adce,simplifycfg,mem2reg] 中索引 (A3 - 3) 处的通道。令 k = (A3 * 3 + 9)。令op为原始@main中第k 条指令的操作码。运行“opt -S -passes=p”后,op 在该函数中出现了多少次?

Q5:设 k = (A4)。在原始IR中,@main的基本块k(按外观排序的块)中有多少条指令行?

Q6:设 p 为 [dce,adce,simplifycfg,mem2reg] 中索引 (A5 * 2 - 2) 处的通道。运行‘opt -S -passes=p’后 ,函数@main中有多少条指令行? Q7:令 k = (A6 - 3)。 @main 中基本块中第 k 条指令从 1 开始的位置是 什么?

21

[Source page 22]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

Q8:设 k = (A7 + 5)。在完整的原始 IR 列表中,@main 中基本块 k 的标签的从 1 开始的行号是多少?

Q9:设 p 为 [dce,adce,simplifycfg,mem2reg] 中索引 (A8 - 31) 处的通道。通过运行“opt -S -passes=p” 从@main 中删除了多少指令行? (去除 = 原始计数减去通过后计数。) Q10:设 k = (A9 * 3 - 7)。在基 本块 k 开始之前,@main 中出现了多少条指令行?答案:19

CS:Matmul 硬

模板

给定以下矩阵链及其大小:

[矩阵链实例]

定义: • Mi 表示链中的第 i 个矩阵,其维度为指定的 ri × ci。 • parenthesization指定产品M1 ∗M2 ∗· · · ∗Mn的评估顺序。 • m × k 矩阵与 k × n 矩阵相乘的浮点运算计数 (Flops) 为 2mkn。 • 括号 nesting depth 是括号表达式中同时开括号的最大数量。

• 对于 Q4,在删除强制连续乘法从左到右求值所不需要的括号后,括号对的 distance 是该对所跨越的矩 阵的数量。

尽你所能回答以下问题。 Q1:计算乘积 M1 ∗M2 ∗· · · ∗Mn 最有效的方法是什么?以添加括号的表达式形式提供答案。以 (M x* M y)...(无空格)形式提供表达式并添加 all 括号,即使对于简单的从左到右的链也是如此。

Q2:计算 Q1 中得到的乘法链总共需要多少次浮点运算? (记住:矩阵乘法的 Flops 为 2mkn。)

Q3:Q1 得到的分解中括号的最深嵌套层数是多少? Q4:假设从左到右的连续乘法不需要括号(例如,( M 1*((M 2*M 3)*M 4)) 变为 M 1*(M 2*M 3*M 4))。 Q1 中获得的分解中左括号和右括号之间的最长距离( 矩阵数量)是多少?问题 5:问题 4 和问题 3 的答案乘以问题 2 的答案有什么区别?用五行提供最终答案 ,每行以 Q#: 开头,后跟答案。

实例化问题

给定以下矩阵链及其大小:

M_1:132x165 M_2 :165x1016 M_3:1 016x33 M_4:33x93 M_5:93x545 M_6: 545x1094 M_7:109 4x299 M_8:299x23 2 M_9:232x1286 M _10: 1286x1296 M_ 11:1296x945

22

[Source page 23]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

M_12:945x963 M _13:963x169 M_1 4:169x291 M_15 :291x311 M_16: 311x131 M_17:13 1x371 M_18:371x 678 M_19:678x47 3 M_20: 473x1323

Q1:计算乘积 M 1*M 2*...*M 20 最有效的方法是什么?以添加括号的表达式形式提供答案。以 (M x*M y )...(无空格)形式提供表达式并添加 all 括号,即使对于简单的从左到右的链也是如此。

Q2:计算 Q1 中得到的乘法链总共需要多少次浮点运算?请记住,矩阵乘法的 Flops 数为 2mkn。

Q3:Q1 得到的分解中括号的最深嵌套层数是多少? Q4:假设从左到右的连续乘法不需要括号(例如,(M 1*((M 2*M 3)*M 4)) 变为 M 1*(M 2*M 3*M 4)),那 么 Q1 得到的分解中左括号和右括号之间的最长距离(矩阵数量)是多少?问题 5:问题 4 和问题 3 的答 案乘以问题 2 的答案有什么区别?

回答:

Q1: ((M_1*(M_2*M_3))*((((((((((((((((M_4*M_5)*M_6)*M_7)*M_8)) *M_9)*M_10)*M_11)*M_12)* M_13)*M_14)*M_15)*M_16)*M_17)*M_18)*M_19)*M_20)) Q2: 468401208 Q3: 17 LR: M_1*(M_2*M _3)*(M_4*M_5*M_6*M_7*M_8*M_9*M_10*M_11*M_12 *M_13*M_14*M_15*M_16*M_17*M_18* M_19*M_20) Q4: 17 LR: M_1*(M_2*M_3)*(M_4*M_5*M_6*M_7*M_8*M_9*M_10*M_11*M_12 *M _13*M_14*M_15*M_16*M_17*M_18*M_19*M_20) Q5: 0

逻辑:推箱子 Medium

模板

推箱子是一款益智游戏,您可以将箱子推到目标位置。您是玩家 (@),需要将所有盒子 ($) 推到目标位置 (.)。

规则:

1. 您可以移动 U(上)、D(下)、L(左)或 R(右)。

2. 您可以通过移动到箱子中来推动箱子(但前提是箱子后面有空间)。

3. 您不能将箱子推入墙壁(#)或其他箱子。

4.你不能拉箱子。

5. 所有盒子必须位于目标位置才能解决谜题。

符号:

23

[Source page 24]

Wall

Box

Goal

Player

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

• # = 墙(阻止移动)

• @=玩家

• $ = 盒子

• 。 = 球门位置

• * = 球门框

• + = 球员在进球

• (空间) = 空地板 您将获得一个问题实例,格式如下: • 网格:列表的列表,其中每个内部列表都是一行符号博尔斯

• 宽度、高度:网格的尺寸

• 盒子和球门的数量

• 玩家开始位置:(行,列)

• 框开始位置:[(行,列),...]

• 目标位置:[(行,列),...] 拼图实例:

[谜题实例]

找到将所有盒子推到目标位置的一系列移动。将您的解决方案格式化为:解决方案 = <移动字符串>

实例化问题

宽度:11 高度:8 方框和球门数量:5 玩家 起始位置:(5, 2) 方框位置:[(2,3), (2,5), (3, 2), (3,4), (3,6)] 球门位置:[(5,5), (5,6), (5,7), (5,8), (5,9)]

[[, #, #, #, #, #, #, #, , , ], [#, #, , , , , , #, #, , ], [#, , , $ , , $, , , #, , ], [#, , $, , $, , $, , #, , ], [#, #, , #, #, #, , #, #, #, #], [, #, @, , , ., ., ., ., ., #], [, #, #, , , , , , #, #, #], [ , , #, #, #, #, #, #, #, , ]]

回答: Note: This puzzle has multiple valid solutions. One possible solution is:

解决方案 = UURRUURRDDDUUULLDDLLDDRRRRRRLLUUUULLD DRL UURRDDDULLLDDRRRRRLUUUULLDRURDDDULLDDRDRR RRULL RUUUULLLLDRRRURDDDUULLLLLDRDDRDRRURUUULL LLDRRRURD

24

[Source page 25]

2 9

1

3

8

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

钝化DDR

(144步)

逻辑:数独困难

模板

数独谜题是一个网格,其中每行、每列和每个方框都必须包含从 1 到 n 的所有数字且恰好一次。有些单 元格预先填充了数字(线索),您需要填写剩余的空单元格。 规则:

1. 每行必须包含所有数字 1–n 且恰好一次。

2. 每列必须包含所有数字 1–n 且恰好一次。

3. 每个 n 框(不重叠的子网格)必须包含所有数字 1–n 且恰好一次。

4. 仅使用数字 1–n ( 空单元格在输入 ) 中表示为 0。

您将获得一个问题实例,格式如下: • 网格大小:边×边(其中边=块大小×块大小)

• 块大小:块大小×块大小

• 拼图网格:[row0, row1, . . . , rown−1] 拼图实例:

[PUZZLE INSTANCE]

找到这个数独难题的完整解决方案。将您的解决方案格式化为: 解= [行0,行1,...,行n−1]

实例化问题

网格大小:9 × 9 块大小:3 × 3 拼图网格:

[[0, 2, 0, 0, 0, 0, 0, 0, 9], [0, 5, 0, 1, 0, 0, 2, 0, 0], [6, 0, 0, 7, 0, 2, 0, 5, 0], [0, 0, 0, 0, 1, 0, 0, 0, 0], [0, 0, 6, 8, 0, 5, 0, 2, 0], [0, 0, 0, 0, 0, 0, 0, 0, 3], [0, 6, 0, 2, 0, 8, 0, 7, 0], [7, 0, 0, 0, 6, 0, 4, 0, 0], [8, 0, 0, 0, 0, 0, 0, 0, 0] ]

回答:

25

[Source page 26]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

解决方案= [[1,2,3,4,5,6,7,8,9],[4,5,7,1,8,9,2,3,6],[6,8,9 ,7,3,2,1,5,4],[2,7,8,9,1,3,6,4,5],[3, 1, 6, 8, 4 , 5, 9, 2, 7], [9, 4, 5, 6, 2, 7, 8, 1, 3], [5, 6, 4 , 2, 9, 8, 3, 7, 1], [7, 3, 2, 5, 6, 1, 4, 9, 8], [8 , 9, 1, 3, 7, 4, 5, 6, 2]]

化学:反应和分子理解媒介

模板

子问题 1:给定以下一组分子 (SMILES):分子 A:A 分子 B:B 和分子 C:C,明确选择具有最大数量的 唯一(非散列)半径 2 摩根指纹位的分子。将所选摩尔视为 Mol-1。

子问题2:从以下选项(2.1、2.2、2.3)中选择[SMILES],相当于以下SMILES Target-2。将所选摩尔视为 Mol-2。 子问题 3:使用子问题 #1 (Mol 1) 和子问题 #2 (Mol 2) 中选择的分子,预测在给定条件下进行反应后形成 的主要产物 (SMILES):溶剂:C(Cl)(Cl)Cl 和温度:0.0◦C。如果未指定任何必要的反应组分或条件,请根 据反应类型使用合理的标准选择。将所选摩尔视为 Mol 3。

子问题4:在以下SMILES字符串(4.1,4.2,4.3)中选择符合经验式[('C', 4), ('H', 11), ('N', 1), ('O', 1)]的分子。将 所选摩尔视为 Mol-4。 子问题 5:使用子问题 #3 (Mol 3) 中获得的反应产物和子问题 #4 (Mol 4) 中选择的分子,预测在给定条件 下进行反应后形成的主要产物 (SMILES):溶剂:CN(C)C=O 和温度:90◦C。如果未指定任何必要的反应 组分或条件,请根据反应类型使用合理的标准选择。将所选摩尔视为摩尔 5。

子问题 6:从以下 SMILES 字符串(6.1、6.2、6.3)中选择隐含氢数最多的分子。将所选摩尔视为 Mol-6 。 子问题 7:从以下 SMILES 字符串(7.1、7.2、7.3)中选择隐含氢数第二多的分子。将所选摩尔视为 Mol-7。 子问题 8:使用子问题 #6 (Mol 6) 和子问题 #7 (Mol 7) 中选择的分子,预测在给定条件下进行反应后形成 的主要产物 (SMILES):溶剂:C(Cl)(Cl)Cl 和温度:65◦C。如果没有指定必要的反应组分或条件,请根据 反应类型使用合理的标准选择。将所选摩尔视为 Mol 8。

子问题 9:考虑 Mol-5、Mol-7 和 Mol-8。提供与每个分子的拓扑直径相关的路径中的键数。两个原子之间 的拓扑距离是连接它们的最短路径长度(以键为单位)。拓扑直径是这些最短路径长度中最大的,即任意 两个原子之间的最大图形距离。按照给出的顺序将其格式化为分子列表,例如 [5, 12, 9]。完成后,请使用 以下格式作为您的最终答案以及一路上找到的分子 - 最终答案:XXX Mol-1:XXX Mol-2:XXX ...”

Instantiated Problem

26

[Source page 27]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

子问题 1:给定以下一组分子 (SMILES):分子 A:ClC=1C=C(C(=O)OO)C=CC1,分子 B:CC(C)Sc1ccccc 1 和分子 C:CC(C)(C)N1CCNCC1=O,明确选择具有最大数量的唯一(非散列)半径的分子2 个摩根指纹 位。将所选摩尔视为 Mol-1。

子问题2:从以下选项中选择SMILESOCC)ncc2nc(C(C)(C)C)sc2c1O,c1(C( =O)N)sc2nc(SC)nc(-c3cc(ccn3)OC)c2c1N, c1cc(OC2CCCCC2)cc(c1C(=O)O)Nc1ccc(F)cc1) 相当 于以下 SMILES NC1=C(SC=2N=C(N=C(C21)C2=NC=CC(=C2)OC)SC)C(=O)N。将所选摩尔视为 Mol-2。

子问题 3:使用子问题 #1 (Mol 1) 和子问题 #2 (Mol 2) 中选择的分子,预测在给定条件下进行反应后形成 的主要产物 (SMILES):溶剂:C(Cl)(Cl)Cl 和温度:0.0◦C。如果未指定任何必要的反应组分或条件,请根 据反应类型使用合理的标准选择。将所选摩尔视为 Mol 3。

子问题4:在以下SMILES字符串(NC(CO)(C)C、[O]=Mn([O-])[O-]、C=C(CCl)CCl)中选择符合经验 式[('C', 4), ('H', 11), ('N', 1), ('O', 1)]的分子。将所选摩尔视为 Mol-4。

子问题 5:使用子问题 #3 (Mol 3) 中获得的反应产物和子问题 #4 (Mol 4) 中选择的分子,预测在给定条件 下进行反应后形成的主要产物 (SMILES):溶剂:CN(C)C=O 和温度:90◦C。如果未指定任何必要的反应 组分或条件,请根据反应类型使用合理的标准选择。将所选摩尔视为摩尔 5。

子问题 6:从以下 SMILES 字符串 (ClN1C(CCC1=O)=O、Clc1ccc(Cl)nn1、O=Cc1cocn1) 中选择隐含氢数 最多的分子。将所选摩尔视为 Mol-6。 子问题 7:在以下 SMILES 字符串中进行选择 ([N-]=[N+]=Nc1c(Cl)cncc1C=O, CC1(C)C@HCl)[C @@H]1C(=O)O, FC=1C=CC=2N(C1)C=NN2) 具有第二大隐含氢数的分子。将所选摩尔视为 Mol-7。

子问题 8:使用子问题 #6 (Mol 6) 和子问题 #7 (Mol 7) 中选择的分子,预测在给定条件下进行反应后形成 的主要产物 (SMILES):溶剂:C(Cl)(Cl)Cl 和温度:65◦C。如果没有指定必要的反应组分或条件,请根据 反应类型使用合理的标准选择。将所选摩尔视为摩尔 8。

子问题 9:考虑 Mol-5、Mol-7 和 Mol-8。提供与每个分子的拓扑直径相关的路径中的键数。两个原子之间 的拓扑距离是连接它们的最短路径长度(以键为单位)。拓扑直径是这些最短路径长度中最大的,即任意 两个原子之间的最大图形距离。按照给出的顺序将其格式化为分子列表,例如 [5, 12, 9]。完成后,请使用 以下格式作为您的最终答案以及一路上找到的分子 - 最终答案:XXX Mol-1:XXX Mol-2:XXX ...”

答案:[11,5,5]

27

[Source page 28]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

Molecular structures of SMILES in above questions for illustration.

A B C Target-2 2.1 2.2

2.3 4.1 4.2 4.3 6.1 6.2

6.3 7.1 7.2 7.3

化学:蛋白质结构介质

模板

请使用以下 ATOM 记录回答由六个子问题组成的问题。每个子问题都相互构建,问题的答案就是最终子 问题的解决方案。

[ATOM RECORD]

子问题 1:给定 ATOM 记录:识别蛋白质序列中所有缺失残基名称的位置。将缺失残基的跨度视为Gap-1 。 子问题 2:给定 ATOM 记录并使用子问题 #1 (Gap-1) 中选择的残基位置,测量 Gap-1 之前和之后蛋白质 骨架的紧凑性。紧凑性定义为残基位置 i 的非连续 α 碳原子之间的欧几里德距离:CA(i) - CA(i+3)。请以 埃为单位给出答案。将紧凑性度量视为Feature-1。

子问题 3:给定 ATOM 记录并使用子问题 #1 (Gap-1) 中选择的残基位置,测量 Gap-1 之前和之后残基的 平均骨架二面角。对于间隙周围的两个残基,返回以度为单位测量的角度 phi (φ) 和 psi (ψ)。 Phi 是由序 列中的原子定义的角度:C(i-1)-N(i)-CA(i)-C(i)。 Psi 是由序列中的原子定义的角度:N(i)-CA(i)-C(i)-N(i+1 )。将这两对角度视为Feature-2。

子问题 4:使用子问题 #2 中的紧凑性度量 Feature-1 和子问题 #3 中的二面角 Feature-2,预测缺失残基 Gap-1 的二级结构。将二级结构预测视为Struct-1。

子问题 5:使用子问题 #4 (Struct-1) 中获得的二级结构预测和 Gap-1 周围 [WINDOW SIZE] 个残基窗口中 的模式,确定 Gap-1 中缺失残基的身份。将预测的缺失残基视为 Res-1

子问题 6:使用子问题 #4 (Struct-1) 中获得的二级结构预测和缺失残基 Res-1,根据以下标准对序列位置 [ 随机残基] 和 Gap-1 中的残基进行排序:

标准 1:如果预测的结构是 α-螺旋,则残基按邻居计数的降序排列。

标准2:如果预测的结构是β-链或环区域,则按照从每个残基CA原子到蛋白质几何中心的欧几里德距离 的降序对残基进行排序。

28

[Source page 29]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

其中每个残基的邻居计数定义为 CA(i) 的 12  ̊A 内的 CA 原子数(不包括 i-2 到 i+2)。其中蛋白质几何中 心是由所有ATOM记录CA x坐标、y坐标和z坐标的平均值定义的点。如果存在平局,则按元素在序列中的 残基位置对元素进行排序。提供按适当标准排名的残基名称列表作为结果:[答案]

实例化问题

请使用以下 ATOM 记录回答由六个子问题组成的问题。每个子问题都相互构建,问题的答案就是最终子 问题的解决方案。

Record Type Atom Number Atom Name Residue Name Residue Number X Y Z Occupancy Temperature Factor Element Name ... ATOM 238 N ILE 34 11.49 15.773 7.038 1 5.52 N ATOM 239 CA ILE 34 12.552 15.877 6.036 1 6.82 C ATOM 240 C ILE 34 13.59 16.917 6.56 1 6.92 C ATOM 241 O ILE 34 13.168 18.006 6.945 1 9.22 O ATOM 242 CB ILE 34 11.987 16.36 4.681 1 8.11 C ATOM 243 CG1 ILE 34 10.914 15.338 4.163 1 9.59 C ATOM 244 CG2 ILE 34 13.131 16.517 3.629 1 9.73 C ATOM 245 CD1 ILE 34 10.151 16.024 2.938 1 13.41 C ATOM 15.592 16.974 9.434 1 9.46 ATOM 16.622 16.995 8.285 1 8.07 ATOM 18.298 15.206 9.219 1 9.85 ATOM 17.36 15.651 8.067 1 9.41 ATOM 17.097 16.66 4.97 1 7.9 O ATOM 14.856 16.493 6.536 1 7.06 N ATOM 16.913 17.55 5.819 1 6.63 C ATOM 15.93 17.454 6.941 1 7.52 C ATOM 20.593 17.742 3.945 1 9.09 O ATOM 18.945 20.364 4.783 1 9.67 ATOM 17.664 18.669 5.806 1 8.07 N ATOM 17.371 19.9 6.596 1 9.53 ATOM 19.925 18.042 4.949 1 8.31 C ATOM 18.238 20.937 5.908 1 10.15 ATOM 18.635 18.861 4.738 1 8.78 C ATOM 261 N GLY 37 20.172 17.73 6.217 1 8.48 N ATOM 262 CA GLY 37 21.452 16.969 6.513 1 9.2 C ATOM 263 C GLY 37 21.143 15.478 6.427 1 10.41 C ATOM 264 O GLY 37 20.138 15.023 5.878 1 12.06 O ...

29

[Source page 30]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

子问题 1:给定 ATOM 记录:识别蛋白质序列中所有缺失残基名称的位置。将缺失残基的跨度视为Gap-1 。 子问题 2:给定 ATOM 记录并使用子问题 #1 (Gap-1) 中选择的残基位置,测量 Gap-1 之前和之后蛋白质 骨架的紧凑性。紧凑性定义为残基位置 i 的非连续 α 碳原子之间的欧几里德距离:CA(i) - CA(i+3)。请以 埃为单位给出答案。将紧凑性度量视为 Feature-1。

子问题 3:给定 ATOM 记录并使用子问题 #1 (Gap-1) 中选择的残基位置,测量 Gap-1 之前和之后残基的 平均骨架二面角。对于间隙周围的两个残基,返回以度为单位测量的角度 phi (φ) 和 psi (ψ)。 Phi 是由序 列中的原子定义的角度:C(i-1)-N(i)-CA(i)-C(i)。 Psi 是由序列中的原子定义的角度:N(i)-CA(i)-C(i)-N(i+1 )。将这两对角度视为Feature-2。

子问题 4:使用子问题 #2 中的紧凑性度量 Feature-1 和子问题 #3 中的二面角 Feature-2,预测缺失残基 Gap-1 的二级结构。将二级结构预测视为Struct-1。

子问题 5:使用子问题 #4 (Struct-1) 中获得的二级结构预测和 Gap-1 周围三个残基窗口中的模式,确定 Gap-1 中缺失残基的身份。将预测的缺失残基视为 Res-1

子问题 6:使用子问题 #4 (Struct-1) 中获得的二级结构预测和缺失的残基 Res-1,根据以下标准对序列位 置 [23, 31, 41, 44, 46] 和 Gap-1 中的残基进行排序:

标准 1:如果预测的结构是 α-螺旋,则残基按邻居计数的降序排列。

标准2:如果预测的结构是β链或环区域,则按照从每个残基CA原子到蛋白质几何中心的欧几里德距离 的降序对残基进行排序。

其中每个残基的邻居计数定义为 CA(i) 的 12  ̊A 内的 CA 原子数(不包括 i-2 到 i+2)。其中蛋白质几何中 心是由所有ATOM记录CA x坐标、y坐标和z坐标的平均值定义的点。如果存在平局,则按元素在序列中的 残基位置对元素进行排序。提供按适当标准排名的残基名称列表,结果:[答案] 答案:[PRO、PRO、ILE 、TYR、ASN、GLU、GLY]

国际象棋:极小极大棋子捕获困难

模板

有一个 30 x 30 的棋盘,上面有一个马和一些棋子。给定两个整数 kx 和 ky,其中 (kx, ky) 表示马的位置, 以及一个二维数组 Positions,其中 Positions[i] = [xi, yi] 表示棋盘上棋子的位置。爱丽丝和鲍勃玩回合制游 戏,爱丽丝先走。

在每个玩家的回合中:玩家选择棋盘上仍然存在的棋子,并用尽可能少的步数与马一起捕获它。请注意 ,玩家可以选择任何棋子,它可能不是可以用最少的步数捕获的棋子。

在吃掉所选棋子的过程中,马可能会超越其他棋子而不吃掉它们。本回合中只有选定的棋子可以被捕获 。 爱丽丝试图最大化两个玩家的移动次数总和,直到棋盘上不再有棋子,而鲍勃则试图最小化它们。

假设双方都处于最佳状态,返回 Alice 在游戏中可以完成的最大总移动次数。

请注意,国际象棋马在一步棋中可以移动到八个可能的位置。每次移动都是在基本方向上移动两个单元 ,然后在正交方向上移动一个单元。

30

[Source page 31]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

现在,解决以下设置的问题: 棋盘尺寸:[棋盘尺寸] KX,KY(骑士位置):[骑士 位置] 棋子位置:[棋子位置] 您的回答应采用以下格式: 最终答案:最大总移动数 最 终答案后不应有任何附加输出。

实例化问题

有一个 30 x 30 的棋盘,上面有一个马和一些棋子。给定两个整数 kx 和 ky,其中 (kx, ky) 表示马的位置, 以及一个二维数组 Positions,其中 Positions[i] = [xi, yi] 表示棋盘上棋子的位置。

爱丽丝和鲍勃玩回合制游戏,爱丽丝先走。 在每个玩家的回合中:玩家选择棋盘上仍然存在的棋子,并用尽可能少的步数与马一起捕获它。请注意 ,玩家可以选择任何棋子,它可能不是可以用最少的步数捕获的棋子。

在吃掉所选棋子的过程中,马可能会超越其他棋子而不吃掉它们。本回合中只有选定的棋子可以被捕获 。 爱丽丝试图最大化两个玩家的移动次数总和,直到棋盘上不再有棋子,而鲍勃则试图最小化它们。

假设双方都处于最佳状态,返回 Alice 在游戏中可以完成的最大总移动次数。

请注意,国际象棋马在一步棋中可以移动到八个可能的位置。每次移动都是在基本方向上移动两个单元 ,然后在正交方向上移动一个单元。

现在,解决以下设置的问题: 棋盘尺寸:30 x 30 KX, KY(马位置):[7, 13] 棋子位置:[[21, 20], [12, 3], [24, 27], [5, 9], [27, 7], [22, 6], [12, 9], [9, 8], [9, 25], [4, 19], [2 0, 2], [8, 8], [26, 9], [10, 28], [6, 8]] 您的回答应采用以下 格式: 最终答案:最大总移动数 最终答案后不应有任 何其他输出。 N

## p

## p

## p

## p

## p

## p

## p p

## p

## p

5

10

15

20

25

答案:106

国际象棋:最佳走法

模板

给出针对此 FEN 难题的下一个最佳行动。 仔细思考,直到找到最佳解决方案。在推理之后,仅返回下一个最佳移动,而不返回其他内容。

芬:[芬]

31

[Source page 32]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

实例化问题

给出针对此 FEN 难题的下一个最佳行动。 仔细思考,直到找到最佳解决方案。推理后,仅返回下一个最佳移动,而不返回任何内容 别的。 FEN: 2r3k1/p2R1nBp/2r3p1/q2N1p2/1bQ2P2/1P2P3/2R2K2/8 w - - 0 1

8 0ZrZ0ZkZ 7 o0ZRZnAp 6 0ZrZ0ZpZ 5 l0ZNZpZ0 4 0aQZ0O0Z 3 ZPZ0O0Z0 2 0ZRZ0J0Z 1 Z0Z0Z0Z0 a b c d e f g h

答案:Qd4

## C. 附加分析

LongCoT-迷你。 LongCoT-mini(500 个专门生成的简单问题)使我们能够更好地分析在 LongCoT 上实现接近零 性能的开源模型的性能。我们在图 9 中展示了按领域划分的性能分布。总体而言,GPT 5.2 的表现明显优于所有 其他模型。正如第 4.2 节中所讨论的,我们的基准测试的参数化结构使我们能够以比短推理基准测试或代理任务 通常提供的更细的粒度和隔离性来研究性能如何在跨时间范围内下降。

**Figure 9. LongCoT-mini 特定领域的结果提供了有关模型性能的更多信号。这些发现符合 LongCoT 的设计目标:LongCoT 的 成功需要的是长期推理能力,而不是深厚的领域知识。**

![Figure 9](articles/a53/images/a53-011.png)

32

[Source page 33]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

长期推理挑战。总的来说,我们观察到长视野推理能力存在以下基本问题。糟糕的早期规划会使模型采用低效的 策略,并且随着单个不正确的中间值通过相关子问题传播,错误会在步骤之间复合。模型还会耗尽其有效上下文 ,并在后续步骤中进行猜测,或者过早放弃有时在进行新尝试时可以解决的问题。最后,模型通常无法回溯和探 索有效的替代路径。这些错误并不是相互独立的。我们在分析开源前沿模型的推理轨迹时观察到了具体的行为:

• 模型通常会在早期制定低效或不正确的计划,尤其是对于我们的隐式程序域。在推理链中的某个点之后,他 们认识到这一点,但不会回溯,而是继续沿着错误的路径前进。

• 模型会在步骤之间产生复合错误,并且无法检测到这些错误,尤其是当错误发生在早期而不是立即发生时。

• 模型在推理链中很早就放弃了,有时甚至在独立采样可以产生解决任务的轨迹时也是如此。

• 模型通常会跳过重要步骤或猜测中间值以简化推理,这通常会导致错误的下游答案。

• 有时,由于计划效率低下,模型无法推理出未来步骤的正确顺序并耗尽其输出上下文。当模型接近其令牌极 限时,这通常会导致仓促或猜测的最终答案,即使从一开始就存在更有效的推理路径。

• 模型试图走捷径来解决推理问题,这会导致循环和步骤级执行失败,从而导致错误的答案。模型不是系统地 解决问题结构,而是尝试模式匹配或跳出结论,当失败时,它们经常重复类似的失败方法,而不是切换策略 。

我们持续观察这些行为,并相信 LongCoT 将成为提高这些能力、推进长视野推理研究并为复杂的自主任务带来 实际效益的里程碑。

组合推理与上下文长度一个自然的问题是,我们的基准测试的难度是否源于子问题之间的组合依赖性,或者仅 仅是源于产生长输出。为了测试这一点,我们对 LongCoT-Math 问题的子集进行了消融,其中相同的子问题出现 在单个提示中,但没有节点间依赖关系。该模型在单个输出中独立回答所有问题,并在与组合设置相同的叶节 点上评分。我们在图 10 中展示了这些结果。

**Figure 10. GPT-5.2 独立与组合 LongCoT-Math 问题的准确性和标记使用情况。独立的问题在单个提示中提出,没有节点间依 赖性,并在相同的叶节点上评分。当问题被组合而标记使用保持可比时,准确性急剧下降,这证实了组合依赖性,而不仅仅 是输出长度,导致了难度。**

![Figure 10](articles/a53/images/a53-002.png)

如果难度是独立问题与长输出相结合的函数,我们预计在这两种情况下准确度是相似的。相反,在中等难度的问 题上,GPT-5.2 在独立问题上得分为 58%,而在组合问题上得分为 8%;在难题上,55% 对 4%(图 9)。两种情 况下的令牌使用情况具有可比性,

33

[Source page 34]

LongCoT: Benchmarking Long-Horizon Chain-of-Thought Reasoning

确认组合依赖结构(而不是上下文长度)是失败的主要驱动因素。我们还注意到,我们的提示大约有 2k 个标记 ,并且扩展上下文完全是模型生成的,因此任何上下文长度效应都反映了模型自身的推理过程,而不是外部施 加的记忆挑战。

递归语言模型。递归语言模型 (RLM) 是一种非常新的框架,其中语言模型递归地调用子代理来分解问题并管理 上下文(Zhang 等人,2025)。根模型与将上下文存储为变量的 REPL 环境进行交互,并且可以生成递归调用以 对此上下文的子集进行分区、汇总或查询。 RLM 在 BrowseComp(Wei 等人,2025)等长上下文基准测试中显 示了令人难以置信的结果,其中上下文分解和迭代细化试图减轻上下文退化。

虽然 LongCoT 旨在直接测量 CoT 推理能力,但我们测试了它对脚手架方法的抵抗力。我们在两种设置中使用 G PT-5.2 RLM 评估随机问题子集:仅推理配置,子代理在不执行代码的情况下解决问题(配置适当的提示),与 LongCoT 隔离推理能力的目标保持一致;默认 RLM 配置,子代理可以编写和执行模拟代码(使用国际象棋、rd kit 和其他可用的域库)。在仅推理设置中,带有 GPT 5.2 的 RLM 并不优于单独的 GPT 5.2。 LongCoT 的图结构 依赖关系阻碍了问题的清晰分解,子代理调用之间的上下文会丢失后续推理步骤所需的关键状态(失败的探索 路径和变量依赖关系)。因此,RLM 有时很难有效回溯或避免重复失败的探索。

即使启用了代码模拟,性能的提高也主要在隐式域上,其中依赖结构的大部分可以外部化为代码(逻辑:68.3% ,国际象棋:30.6%,CS:26.7%),而显式组合域(数学,化学)保持为零。因此,代码执行有助于完成一些 隐式任务,但并不能消除 LongCoT 的核心困难。我们基准测试的目标仍然是直接测量 CoT 推理能力,这些结果 证实,强大的性能需要在单一连贯的思想链中进行真正的长期推理。

我们详细分析了 RLM 失效模式。在显式组合问题上,RLM 表现出分解挑战:子代理要么立即接收所有子问题 ,要么接收孤立的子问题,而无需正确聚合答案所需的依赖信息或上下文。 RLM 的迭代性质有时会使这些问题 变得更加复杂。每次子代理调用后,根模型都会进入下一步,但未来的步骤通常需要比主动跟踪更多的上下文和 变量。失败的探索路径也不会在迭代之间显式传递,因此子代理会重复相同的失败方法。在隐式程序问题上,R LM 会遇到规划问题,并且不会探索完整的搜索空间,因为根模型无法预测极小极大博弈或约束满足等问题所需 的分支结构。这些问题说明上下文分解与任务分解不同:RLM 可以很好地解决具有顺序或可检索结构的问题, 但是一旦推理需要跟踪图结构依赖关系(就像大多数 LongCoT 问题一样),上下文折叠就会变得更加困难。我 们相信未来的工作可以将上下文折叠方法扩展到长期推理任务,但这仍然超出了我们基准的范围。

推理轨迹分析为了表征扩展推理轨迹的结构,我们将每个轨迹分割为 100 个等长的块,并将每个块分为六个类别 之一:设置、规划、求解、验证、卡住和回溯,使用 GPT-5-mini 作为注释器。由于闭源前沿模型不公开推理痕 迹,因此我们将此分析限制为开源模型。这些模型在完整基准测试中的成功率低于 2%,为有意义的比较提供的 正确轨迹太少。因此,我们从 LongCoT-mini 问题中得出痕迹,其中成功率足够高,可以在相同模板上比较正确 和错误的推理行为。我们分析了 DeepSeek V3.2 的 20 条正确轨迹和 20 条错误轨迹,以及 Kimi K2 Thinking 的 16 条正确轨迹和 16 条错误轨迹。在这两个模型中,错误轨迹的回溯率大约是正确轨迹的两倍(DeepSeek:4.2% vs. 2.3%;Kimi:4.2% vs. 2.0%),而正确轨迹则为设置和问题理解分配更多推理预算(DeepSeek:20.6% vs. 17.0% ;Kimi:21.6% vs. 17.9%)。在设置阶段,模型重述约束、初始状态、识别目标状态并解析问题。所有情况下的 主要类别是直接解决(62-68%),剩余预算分配给验证、规划和错误恢复行为。在六维类别计数向量上训练的 简单 MLP 在区分正确和错误痕迹方面达到了约 75% 的测试准确度,这表明粗略的行为模式可能携带可检测但适 度的关于结果正确性的信号。我们在第 4.3 节和图 11 中展示了这些分类推理轨迹的子集。虽然我们对推理轨迹 的结构提供了非常有限的分析,但这可能是未来工作的一个有趣的途径。

34

[Source page 35]

**Figure 11. DeepSeek V3.2 在 LongCoT-mini 化学问题上推理迹线结构。每个轨迹被分割成 10×10 网格(读为 left-to-right, top-to-bottom),分为设置、规划、求解、验证、卡住或回溯。正确的轨迹(顶部)为设置分配更多预算,而不 正确的轨迹(底部)显示明显更多的回溯(橙色)和卡住(红色)段。**

![Figure 11](articles/a53/images/a53-003.png)

## D. 局限性和未来的工作

我们 LongCoT 的目标是激发未来在环境、评估和训练技术方面的工作(Motwani 等人,2025 年;Aghajohari 等 人,2025 年),以提高长期推理能力。此外,扩展长期推理能力的基准测试以覆盖更多领域可以帮助确保长期 能力的提高独立于其背景。我们注意到,评估成本非常高(每次 API 调用通常超过 1 美元),这阻碍了我们报 告 pass@k 和多数投票分数等统计数据。尽管如此,我们的基准测试规模足够大,足以提供严格的分析。我们遇 到了 GPT 5.2 端点的几个问题,通过我们有预算的不同提供商提供不同的精度/超时,这项工作的下一个版本将 直接使用 OpenAI API 重新进行数学和计算机科学的 GPT 5.2 评估,以获得更大的一致性。

我们也不会专门针对这些任务训练模型,未来的工作可以探索这些模型(参见例如 RLVE(Zeng 等人,2025) ,它按程序生成自适应可验证环境)。值得注意的是,此类训练的计算量将很大,因为模型经常在 LongCoT 问 题上输出近 100K 个标记。这表明未来的工作也可以(更容易处理)集中于免训练解决方案,例如 RLM(Zhang 等人,2025),我们对此进行了初步研究。

最后,虽然我们尽最大努力使 LongCoT 中的任务尽可能现实(给定领域),但并非所有问题都必然直接适用于 现实工作流程。然而,对于 LongCoT 中的每个问题,成功取决于长期推理能力,而这对于现实世界中具有经济 价值的代理任务至关重要。此外,LongCoT 隔离了这些功能,独立于脚手架和工具调用测试来测试它们,代理 基准测试与长期推理测试混为一谈。我们发布 LongCoT 作为公共基准。

35
