
[Source page 1]

像人类一样学习:利用元认知反思进行有效的自我提升

Xinmeng Hou1, Peiliang Gong1, Bohao Qu2, Wuqi Wang3, Qing Guo4, Yang Liu1 1N anyang Technological University, Singapore 2A*STAR, Singapore 3Chang’an Univ ersity, China 4Nankai University, China {hou_xinmeng, cs-peiliang.gong, yangliu}@ ntu.edu.sg qubohao@126.com, wuqiwang@chd.edu.cn, tsingqguo@ieee.org

抽象的

虽然大型语言模型(LLM)能够实现复杂 的自主行为,但当前的智能体仍然受到静 态的、人为设计的提示的限制,从而限制 了适应性。现有的自我改进框架试图弥补 这一差距,但通常依赖于低效的多轮递归 循环,这会产生高昂的计算成本。为了解 决这个问题,我们提出了元认知代理反射 性自我改进(MARS),这是一个在单个循 环周期内实现高效自我进化的框架。受教 育心理学的启发,MARS通过整合基于原则 的反思(抽象规范规则以避免错误)和程 序性反思(推导成功的逐步策略)来模仿 人类学习。通过将这些见解综合成优化指 令,MARS 允许智能体系统地完善其推理 逻辑,而无需持续的在线反馈。对六个基 准进行的大量实验表明,MARS 的性能优 于最先进的自进化系统,同时显着降低了 计算开销。代码可在 https://anonymous 获取 。 4open.science/r/MARS-9F16

## 1 简介

Large language models (LLMs) have enabled au- t onomous agents capable of complex reasoning, pla nning, and tool use (Brown et al., 2020; Wei et al., 2022; Yao et al., 2023). However, current agents r ely on fixed, human-designed components— manu ally crafted prompts, predefined workflows, and st atic configurations—limiting their adaptabil- ity to strategies within human intuition (Hu et al., 2025a; Wang et al., 2024). While machine learn- ing histo ry shows hand-designed solutions are con- sistentl y replaced by learned ones (Elsken et al., 2019; Zo ph and Le, 2017), agent development re- mains lar gely manual.自我改进人工智能的理论基础可以 追溯到 Schmidhuber 的

**图 1:MARS 背后的认知灵感。该框架将人类的反 思与 MARS(具有反思性自我改进的元认知代理) 代理并行,将基线代理失败转换为基于原则和程序 的指令,以综合增强的提示。**

![图 1](articles/a60/images/a60-001.png)

哥德尔机(Schmidhuber,2007),它形式化 了重写自己代码的自引用系统。 Although form al proof requirements make the original framewor k impractical (Steune- brink and Schmidhuber, 20 11), it has inspired mod- ern self-improving syste ms that rely on empirical validation instead.

However, current self-improvement framework s for LLM agents tend to be constrained by multi-turn recursiveness, which results in inefficient lear n- ing and adaptation, as well as excessive comput a- tional resource usage.相比之下,人类能够通 过结构化学习方法更有效地解决以前的错误并 适应新的解决方案。教育科学研究已经确定了 两种指导学习者的互补范式(Hiebert 和 Lefevr e,1986;Anderson,1983)。 The first is principle-based learning, which focuses on helpi ng learners avoid mistakes by establishing concept ual categories of what is correct versus incorrect, a nd understanding the un- derlying rules that gover n a domain (Hiebert and Lefevre, 1986; Rittle-Joh nson et al., 2001). The second is procedural learning, which emphasizes

a rX

iv

.A

[Source page 2]

使用先前的经验和逐步推理来增加成功结果的 可能性(Anderson,1983;Kolb,1984)。当 人类通过系统反思和总结经验来整合这两种方 法时,而不是孤立地学习,他们会受益最多。 元认知研究表明,结构化反思(学习者明确分 析什么有效、什么失败以及原因)可以显着提 高学习效率和知识转移(Flavell,1979;Kapla n 等,2013;Stanton 等,2021)。此外,对生 产性失败的研究表明,在适当的指导下,从自 己的错误中学习可以比单独的直接指导带来更 深入的概念理解(Kapur,2014,2010)。

在这项工作中,我们提出了 MARS(具有反 思性自我改进的元认知代理),这是一个框架 ,通过集成基于原则和程序的学习方法,使多 代理系统能够在单个循环内实现有效的自我改 进。受人类元认知学习的启发,MARS 允许智 能体系统地反思他们的经验,提取有助于避免 过去错误的一般原则,同时导出可复制成功策 略的程序知识。与现有的依赖多轮递归改进的 自进化代理框架不同,MARS通过结构化总结 来巩固学习过程,从而使代理能够在每个改进 周期中最大化适应效率。

我们的主要贡献如下:

• 我们提出了 MARS,这是一种多智能体系 统的自我完善框架,它集成了受人类元认 知理论启发的基于原则的学习和程序学习 。

• 我们引入了一种三路径反射机制,该机制 提取:(1)避免错误的规范原则,(2) 成功复制的程序策略,以及(3)两种路 径的统一综合。

• 我们设计了一个结构化摘要模块,将学习 巩固在一个周期内,减少了多轮递归改进 的计算开销。

• 我们对具有挑战性的知识和推理平台进行 了广泛的实验

标记,表明 MARS 优于现有的自我进化 框架,同时需要更少的迭代。

## 2 相关工作

最近的研究已经从静态提示转变为 self-evolving agents——能够分析自身表现、从 错误中学习并修改行为以随着时间的推移而改 进的系统。根据元学习原理(Finn et al., 2017 ;Hospedales et al., 2022),这些方法可以大 致分为两种范式:言语反思和结构自我修改。

第一类利用言语反思来促进从失败中学习。 Reflexion (Shinn 等人,2023) 引入了这种范式 ,使代理能够生成对其错误的自然语言批评, 并将其存储在情景记忆中以指导未来的推理。 RISE (Qu 等人,2024) 通过训练模型来扩展这 一点,以迭代地检测和纠正多个回合的错误, 证明自我纠正能力可以通过微调来内化。虽然 有效,但这些方法主要依赖于推理时间递归或 内存检索,而不是永久参数或提示优化。第二 类侧重于自动化架构和代码演化。像 ADAS (H u 等人,2025a) 这样的系统采用元代理在代码 中迭代生成和评估新的代理设计,而 AgentSquare (Shang 等人,2025) 采用模块化方 法来发展用于规划、推理和工具使用的组件。 同样,Agent-Pro (Zhang et al., 2024) 通过反思 历史轨迹来优化政策。更进一步,完全自引用 的方法允许代理修改自己的底层源代码。 Gödel Agent (Yin 等人,2025) 使智能体能够在 高级目标的指导下重写其逻辑,这一概念由 Darwin Gödel Machine (Zhang 等人,2025) 和 SICA (Robeyns 等人,2025) 扩展,它们集成了 进化搜索以探索不同的自我改进路径。

尽管取得了这些进步,当前的框架仍面临着 严重的效率瓶颈。基于反射的方法通常依赖于 计算成本昂贵的多轮递归循环,而代码修改代 理需要复杂的验证环境。与这些方法不同,我 们的框架从人类元认知中汲取灵感 -

[Source page 3]

在single recurrence cycle内实现有效的自我完 善。

## 3 方法论

为了在没有递归循环计算开销的情况下实现有 效的自我改进,我们提出了 MARS,这是一个 三阶段框架,旨在系统地将偶发的模型故障转 化为有针对性的、可操作的提示增强。我们的 方法不是将错误视为孤立的事件,而是通过聚 合失败来识别系统性弱点,综合补救策略,并 将其整合到一个自我改进的循环中。图 2 展示 了完整的流程。

该框架的运行方式如下。在 Evalu- ation 阶 段,分析器模型 Mφ 检查每个失败的问题并生 成结构化分析 Ai,捕获问题特征(类型 τi、主 题 Ti)和失败属性(错误类型 εi、根本原因 ρi 、特定错误 μi)。然后,Failure Alloca- tion 阶 段应用分组函数 κ,根据共享类型主题键将分 析划分为组 G = {Gj},将诊断属性聚合到组 级错误配置文件 Ψj 中。最后, Enhancement Generation阶段为每个组合成有针 对性的增强(E(c) j , E(r) j ),并通过加权聚合将 它们与基本提示P相结合,以产生增强提示 P ′(c)和P ′(r)。我们在下面详细介绍每个阶段。

## 3.1 评价

我们增强管道的第一阶段对每个错误回答的问 题进行细粒度的诊断。我们不是将故障视为同 质集合,而是独立分析每个实例,以了解导致 错误响应的精确推理故障。

正式地,让 Q = {qi}n i=1 表示基准评估中的 一组失败问题。每个实例 qi 包含问题文本、选 项、真实答案 a∗ i、模型的预测答案 ˆai 和生成 的推理轨迹。我们采用专门的分析器模型 Mφ 来剖析这些组件。对于每个 qi,分析器都会生 成结构化分析

Ai = (τi, Ti, εi, ρi, μi) (1)

,它封装了两个不同类别的属性:

第一类描述了问题本身的特征。它分配一个 “问题类型”τi ∈Y (其中Y =

{事实、概念、计算、应用}),并识别从领域 词汇D派生的一组“主题”Ti ⊆D。如表1所 示,问题类型τi和主题Ti的组合作为后续分配 阶段失败分组的组合键。第二类具有特定的错 误机制。这包括“错误类型”εi ∈E、解释基 本推理缺陷的自然语言“根本原因”ρi,以及 精确指出逻辑分歧的确切步骤的“特定错误” μi。表 2 中列出的错误分类法 E 定义了从概念 误解到计算错误的六个类别。

为了确保分类的一致性,我们执行严格的排 他性规则:每个故障都被分配到 E 中的一个类 别。在多种故障模式同时出现的情况下(例如 ,由于概念误解而导致计算错误),分析器会 分配与推理链中的 earliest point of divergence 相对应的类别。该阶段的最终输出是结构化分 析的集合A = {Ai}n i=1。

## 3.2 故障分配

这种聚合将稀疏的、每个实例的观察结果转换 为密集的、组级的模式。通过对具有共享特征 的故障进行聚类,分配阶段使后续系统能够生 成同时解决错误类别的高级指导,确保增强提 示具有针对性和可扩展性。

第二阶段将各个错误分析组织成语义一致的 组,以实现模式发现。虽然前一阶段单独检查 每个故障,但此阶段确定了可能共享共同修复 策略的故障之间的结构相似性。我们定义一个 复合分组函数

κ : A →Y × 2D, κ(Ai) = (τi, Ti) (2)

通过 κ(Ai) = (τi, Ti) 将每个分析映射到其“ 类型主题键”。这种二维分组捕捉到了这样的 直觉:热力学计算问题的错误可能源于与分子 生物学概念问题的错误不同的原因,因此需要 不同的增强策略。

给定前一阶段的分析集A,我们构造一个分 区

Ψj = (Ej, Rj, Fj) (3)

[Source page 4]

**图 2:所提出框架的概述:(1) 将失败的问题诊断为结构化分析 Ai,(2) 按类型主题键分组并聚合错误配 置文件 Ψj,以及 (3) 通过加权聚合综合增强功能以生成 P ′(c) 和 P ′(r)。**

![图 2](articles/a60/images/a60-006.png)

Type Description Example

Factual Recall of specific facts or definitions “What is the atomic number of carbon?” Conceptual Understanding of principles or theories “Why does entropy increase in isolated systems?” Calculation Quantitative problem requiring computation “Calculate the final velocity given...” Application Applying knowledge to novel scenarios “Which treatment would be most effective for...” Analysis Breaking down complex information “What can be inferred from this experimental data?” Comparison Evaluating similarities or differences “Which compound has higher boiling point?”

**表 1:问题类型类别。**

,其中每个组 Gj = {Ai ∈A : κ(Ai) = kj} 包含共享相同类型主题键 kj 的所有分析。在 每个组中,我们聚合诊断属性以形成一个集体 “错误配置文件”Ψj = (Ej, Rj, Fj),其中包 括一组观察到的错误类型 Ej = {εi : Ai ∈Gj}、重复出现的根本原因 Rj = {ρi : Ai ∈Gj} 以及常见的难度因素 Fj。

这种聚合将稀疏的、每个实例的观察结果转 换为密集的、组级的模式。通过对具有共享特 征的故障进行聚类,分配阶段使后续系统能够 生成同时解决错误类别的高级指导,确保增强 提示具有针对性和可扩展性。

## 3.3 增强生成

最后阶段将组级错误模式综合为提示增强,引 导模型进行正确推理。对于每个组Gj ∈G,我 们首先执行模式分析以提取可操作的指导,然 后将该指导集成到原始提示模板中。

给定一个组 Gj 及其聚合误差亲

文件Ψj,我们查询分析器模型Mφ以综合有针 对性的修复策略。分析器检查常见错误类型Ej 、共同的根本原因Rj以及组内重复出现的错误 ,然后生成结构化指导,包括要避免的典型陷 阱、要执行的验证步骤以及特定领域的推理策 略。这种组级综合捕获的模式在任何单个故障 中可能并不明显,但在检查多个相关错误时会 清楚地显现出来。

我们定义一个增强生成函数

ξ : G →S(c) ×S(r), ξ(Gj) = (E(c) j , E(r) j ) (4)

产生两种不同的增强变体以适应不同的推理场 景。 “简洁”增强E(c) j ∈S(c)提供了简短的警 告和要点,适合推理过程中的快速参考。 “推 理”增强 E(r) j ∈S(r) 提供了最少的提示,旨 在触发自我纠正,而不会过度限制推理过程。 形式上,对于每个组 Gj,我们生成一个增强对 ξ(Gj) = (E(c) j , E(r) j )。

[Source page 5]

## Category Description Typical Manifestation

Conceptual Misunderstanding Fundamental confusion about domain principles Misapplying laws; confusing related concepts Calculation Error Computational or mathematical mistakes Arithmetic errors; unit conversion mistakes Misreading Misinterpretation of question or choices Overlooking negation; misidentifying the question Incomplete Analysis Premature termination of reasoning Stopping after partial solution Wrong Elimination Incorrect rejection of candidate answers Eliminating correct answer based on flawed logic Knowledge Gap Absence of requisite domain knowledge Missing facts; unfamiliar terminology

**表 2:错误类别和描述。**

Benchmark Focus Categories Details

Primary Domains Sub-categories Key Features Size

DROP (Dua et al., 2019) Discrete Reasoning Numerical Operations Add/Sub, Min/Max, Count, Select, Compare NFL & History passages 96K

MGSM (Shi et al., 2023) Multilingual Math Grade-school Math Arithmetic, Word Problems, Algebra 11 languages (BN, SW, TE incl.) 250

STEM Physics, Chemistry, CS, Math, Biology Humanities History, Philosophy, Law, Ethics MMLU (Hendrycks et al., 2021) General Knowledge Social Sciences Economics, Psychology, Politics 57 subjects; Elem.–Prof. 15.9K

Biology Molecular Bio (8%), Genetics Physics General (10%), Electromagnetism GPQA (Rein et al., 2024) Graduate Science Chemistry Organic (36%), General PhD-level; Google-proof 448

Mathematics (41%) Algebra, Analysis, Combinatorics Sciences (27%) Physics, Chemistry, Biology HLE (Phan et al., 2025) Expert Academic Tech & Humanities (32%) CS/AI, Engineering, Social Sci. 100+ areas; 14% multimodal 2.5K

Algebra & Number Theory Linear, Abstract, Primes, Modular Geometry Euclidean, Analytic, Projective Omni-MATH (Gao et al., 2024) Olympiad Math Analysis & Discrete Calculus, Combinatorics, Graph Theory 33+ sub-domains; 10 levels 4.4K

**表 3:用于基于类别的混合增强的六个 LLM 评估基准的问题类别。**

最终的增强提示 P ′ 是通过将相关增强附加 到基本提示 P 来构造的。我们定义了一个聚合 算子 �,它结合了按组基数 |Gj| 加权的增强 功能,优先考虑从较大组中导出的指导,其中 更多失败共享相同的类型主题特征。由此产生 的增强提示由

## P ′(c) = P ⊕

m �

j=1 wjE(c) j , P ′(r) = P ⊕

m �

j=1 wjE(r) j (5)

## ,其中 wj ∝|Gj|,每个嵌入从故障分析管道 中提取的集体修复知识。

除了统一应用增强功能之外,我们还引入了 一种混合策略,可以动态选择每个问题类别的 最佳增强类型。我们应用四种策略:简洁、推 理、简洁+推理和混合。前三个作为消融基线 。对于混合策略,每个数据集被划分为训练、 验证和测试部分(8:1:1)。训练集通过阶段 1-3 生成增强。验证集确定哪种增强类型对于每 个类别 c 表现最好:

E∗ c = arg max E∈{E(c),E(r),E(c+r)} Acc(E, Vc) (6)

其中 Vc 表示类别 c 中的验证问题,而 E(c+r) 结合了两种增强类型。所选的 E∗ c 将应用于匹 配的测试问题。

## 4 实验

数据集。我们根据推理能力和知识覆盖范围的 六个基准进行评估。对于推理能力,我们使用 DROP (Dua et al., 2019),这是一种阅读理解基 准,需要离散推理操作,例如加法、计数和排 序; MGSM(Shi et al., 2023),包含 250 个 问题的多语言小学数学基准; OMNI- math(G ao et al., 2024),这是一个奥林匹克级别的基 准,包含 33 个子领域的 4,428 个竞赛问题。对 于知识覆盖,我们使用 MMLU (Hendrycks et al ., 2021),涵盖 STEM、人文和社会科学等 57 个学科; GPQA (Rein et al., 2024),一个研究 生水平的“谷歌验证”问答基准,包含生物学 、物理学和化学领域的专家编写的问题;以及 HLE(Phan 等人,2025)(人类的最后考试) ,这是一个前沿基准测试,包含 2,500 个专家 级问题,旨在测试当前人工智能系统的极限。

对于 DROP、MGSM、MMLU 和 GPQA, 我们使用 gpt-3.5-turbo 与基线进行比较。对于 更具挑战性的基准测试,OmniMATH 和 Huma nity’s Last Exam,我们使用 gpt-4o,因为它 具有更强的推理能力和更新的训练数据截止。

[Source page 6]

Method Enhancement Reasoning Knowledge

DROP MGSM MMLU GPQA

MetaAgentSearch (Hu et al., 2025b) -79.4† 53.4† 69.6† 34.6†

Gödel Agent (Yin et al., 2025) -80.9† 64.2† 70.9† 34.9†

Zero-shot (Brown et al., 2020)

n/a 62.0 35.0 64.0 11.8 Concise 63.5+1.5 37.6+2.6 60.7-3.3 11.8+0.0 Reasoning 65.2+3.2 37.0+2.0 64.0+0.0 12.7+0.9 Concise+Reasoning 63.8+1.8 35.2+0.2 64.2+0.2 12.7+0.9 Hybrid 68.4+6.4 39.4+4.4 65.1+1.1 20.0+8.2

Zero-shot-CoT (Kojima et al., 2022)

n/a 74.5 52.9 65.8 16.4 Concise 77.2+2.7 54.4+1.5 66.8+1.0 19.1+2.7 Reasoning 78.8+4.3 54.1+1.2 69.0+3.2 19.1+2.7 Concise+Reasoning 78.1+3.6 54.6+1.7 69.0+3.2 17.3+0.9 Hybrid 81.6+7.1 56.4+3.5 70.5+4.7 22.2+5.8

Self-Refine (Madaan et al., 2023)

n/a 77.8 57.5 48.8 36.4 Concise 80.5+2.7 60.5+3.0 60.5+11.7 38.2+1.8 Reasoning 82.1+4.3 58.4+0.9 59.0+10.2 40.9+4.5 Concise+Reasoning 81.2+3.4 58.7+1.2 63.9+15.1 32.7-3.7 Hybrid 84.3+6.5 61.3+3.8 64.6+15.8 49.1+12.7

Self-Consistency (Wang et al., 2023)

n/a 79.5 63.5 61.8 18.2 Concise 83.8+4.3 73.7+10.2 69.3+7.5 26.4+8.2 Reasoning 84.5+5.0 73.2+9.7 71.3+9.5 24.6+6.4 Concise+Reasoning 83.2+3.7 73.7+10.2 71.7+9.9 21.8+3.6 Hybrid 86.2+6.7 74.3+10.8 72.5+10.7 33.6+15.4

**表 4:DROP、MGSM、MMLU 和 GPQA 基准测试的结果。 DROP使用F1分数;其他人使用准确度(% )。下标表示相对于 n/a 基线的改进。粗体表示结果超过哥德尔代理。 † 是从 Yin 等人,2025 年获得的 结果。**

执行。我们评估了四种基本提示方法:零样本 (Brown et al., 2020)、零样本CoT(Kojima et al., 2022),附加“让我们一步一步思考”来 引发推理,自我完善(Madaan et al., 2023), 迭代批评和改进响应,以及自我一致性(Wan g et al., 2023)。 al., 2023)对多个推理路径进 行采样并通过多数投票选择答案。

我们对每种提示方法应用了四种增强策略: 简洁(基于原则的注意事项,以避免常见错误 )、推理(明确的分步说明以遵循正确的基本 原理)、简洁推理(将两者结合起来)和混合 (根据问题类别动态选择策略)。简洁、推理 和简洁+推理充当消融基线,以隔离每种增强 类型的贡献。对于混合策略,我们利用表 3 中 列出的问题类别:DROP(5 种离散推理类型 )、MGSM(3 种数学类型 × 11 种语言)、M MLU(跨 4 个领域的 57 个科目)、GPQA(3 个科学领域)、Humanity’s Last Exam(8 个 大类)和 Omni-MATH(33+ 数学子领域)。 每个数据集被分为 train:val:test = 8:1:1。验证 集是

用于发现每个问题类别的最佳增强策略,然后 将其应用于测试集中的相应类别。我们与 Mate gAgentSearch 和 Gödel Agent (Yin et al., 2025) 进行比较,其中 Gödel Agent 代表了最先进的 元学习优化代理系统。所有实验均使用温度 T = 0 和最大标记长度 3,000。为了实现自洽 ,我们对温度为 T = 0.7 的 n = 5 个响应进行 采样。我们报告 DROP 的 F1 分数和所有其他 基准的准确性。

## 5 结果与分析

主要结果 表 4 显示了四个基准的结果:推理能 力(DROP 和 MGSM)和知识覆盖范围(MM LU 和 GPQA)。我们将我们的增强策略与 Me taAgentSearch (Hu et al., 2025b) 和 Gödel Agent (Yin et al., 2025) 进行比较。 MetaAgentSearch 和 Gödel Agent 通过多次递归迭代采用无指令 自我改进,自动发现代理架构,无需人工指导 。相比之下,像 Self-Refine (Madaan et al., 202 3) 这样的方法依赖于

[Source page 7]

**图 3:性能增益分析。 (a) 任务难度与增强效果之间的反比关系。 (b) 知识覆盖范围(蓝色)和推理能力 (红色)之间的性能景观比较。**

![图 3](articles/a60/images/a60-007.png)

Method Enhancement Reasoning Knowledge

OMNI-math HLE

Zero-shot

n/a 23.93 3.40 Concise 23.44-0.49 3.20-0.20 Reasoning 24.56+0.63 3.40+0.00 R+C ⋆ 22.43-1.50 4.20+0.80 Hybrid 25.30+1.37 4.60+1.20

Zero-shot-CoT

n/a 30.81 4.60 Concise 31.04+0.23 5.10+0.50 Reasoning 31.83+1.02 5.40+0.80 R+C ⋆ 31.72+0.91 5.20+0.60 Hybrid 33.60+2.79 6.40+1.80

Self-Refine

n/a 28.78 4.60 Concise 28.67-0.11 6.40+1.80 Reasoning 30.59+1.81 5.50+0.90 R+C ⋆ 29.12+0.34 6.00+1.40 Hybrid 32.40+3.62 7.10+2.50

Self-Consistency

n/a 33.30 3.00 Concise 33.60+0.30 3.40+0.40 Reasoning 34.60+1.30 5.20+2.20 R+C ⋆ 32.50-0.80 4.80+1.80 Hybrid 35.60+2.30 6.00+3.00

**表 5:OMNI 数学和 HLE 的结果。报告的准确度 (%)。下标表示相对于基线的改进。粗体表示每 个数据集的最佳结果。 ⋆ 是推理加简洁增强的缩写**

人为的提示在没有事实依据的情况下编码明确 的细化策略。值得注意的是,即使没有我们的 增强,Self-Refine (36.4%) 在 GPQA 上的表现 也已经超过了 Gödel Agent (34.9%) 和 MetaAge ntSearch (34.6%)。这表明精心设计的人工提示 可以超越无指令的递归优化。通过混合增强, Self-Consistency 在三个基准上超越了 Gödel Ag ent(DROP:86.2 vs. 80.9,MGSM:74.3 vs. 6 4.2,MMLU:72.5 vs. 70.9),而 Self-Refine with hy-

Brid 在 GPQA 上达到 49.1%。这些结果表明 M ARS 为复杂的递归代理系统提供了一种经济高 效的替代方案。

零样本和零样本 CoT 显示出一致的改进,混 合在 DROP 上分别产生 +6.4 和 +7.1。 Self-Ref ine 在知识基准上取得了巨大的进步:MMLU 上的 +15.8 和 GPQA 上的 +12.7。自我一致性 在所有基准测试中都有很大的好处(MGSM 上 的 +10.8,MMLU 上的 +10.7),表明多个推 理路径和增强提示之间的协同作用。混合增强 始终会产生最大的改进,验证类别感知选择。 在推理密集型任务中,推理通常优于 Concise 。结合两者(简明推理)并不总能产生额外的 好处——在 GPQA 和 Self-Refine 上,它的表现 低于单独的增强(推理为 32.7% 对 40.9%), 这表明在天真地组合策略时会产生干扰。

具有挑战性的基准的泛化 为了研究 MARS 是 否可以泛化到更具挑战性的评估设置,我们评 估了另外两个基准:Omni-MATH 和 Humanity ’s Last Exam (HLE)。表 5 列出了这些结果。

Omni-MATH 测试高级数学推理,基线准确 度低于 35%。尽管存在这一困难,我们的增强 功能仍提供了一致的改进。推理增强被证明特 别有效,在所有提示方法中都产生了收益(零 样本为 +0.63,零样本 CoT 为 +1.02,自我精 炼为 +1.81,自我一致性为 +1.30)。混合增强 实现

[Source page 8]

最好的结果,自我一致性达到 35.60% (+2.30) 。值得注意的是,简洁+推理通常比单独增强 表现要差(例如,自我一致性为 32.50% 与 34. 60%),这与主要结果中观察到的干扰模式一 致。

HLE 是一个极具挑战性的基准,其基线精度 低于 5%。即使在模型运行接近底层性能的困 难环境中,MARS 也证明了有效性。 Self-Refi ne 与混合增强实现了 7.10%,比基线 (4.60%) 相对提高了 54.3%。混合的零样本 CoT 达到 6. 40% (+1.80),自我一致性推理达到 5.20% (+2.2 0)。这些成果表明,我们的类别感知增强功能 即使在旨在挑战最先进系统的问题上也能带来 有意义的改进。最后,使用不同的模型进行增 强生成并没有导致重大变化,如附录 D 中所示 。Qwen2.5-72B-Instruct-Turbo 在知识覆盖范围 和推理能力基准上产生了可比的增强模式,这 证实了 MARS 增强的有效性在增强生成器中 通用,而不是依赖于特定模型。

性能增益分析 我们使用散点图和跨知识覆盖范 围(HLE、GPQA、MMLU)和推理能力(O MNI-math、MGSM、DROP)基准的散点图和 3D 表面可视化来分析基线性能和即时增强的 相对增益之间的关系(图 3)。

基线性能和相对增益之间存在显着的负相关 (Spearman ρ = −0.654,p < 0.001),拟合 模型增益= 188.54/基线+ 13.48 (R2 = 0.443) 。重要的是,这种关系是依赖于类别的:知识 覆盖数据集表现出很强的相关性(ρ = −0.79 5,p = 0.002),而推理能力数据集则没有表 现出显着的关系(ρ = 0.264,p = 0.433)。 这种差异表明了根本不同的增强机制——知识 任务在低基线下获益不成比例,而推理收益在 不同难度级别上保持一致。

3D 表面分析揭示了特定于推理任务的方法 增强交互。对于推理数据集,自洽性与一圈 M ARS 增强相结合产生了显着的效果。

与其他提示方法相比,收益显着放大(7.31% vs. 2.66%;Mann-Whitney U、p = 0.050)。这 种放大模式在知识覆盖数据集中是 not ob-served,其中高方差 (σ = 21.28%) 掩盖了潜在 的交互效应,而增益主要由基线增益关系来解 释。

Items Statistic p-value

Overall baseline-gain correlation ρ = −0.654 < 0.001*** Knowledge baseline-gain correlation ρ = −0.795 = 0.002** Reasoning baseline-gain correlation ρ = 0.264 = 0.433 SC amplification (Reasoning) U = 0.050* Categories differ in gain U = 0.003**

**表 6:增益分析的统计显着性总结。**

这些发现提出了类别感知增强策略:对于知 识任务,优先考虑收益最大化的低基线场景; 对于推理任务,利用自洽方法来独特地放大 M ARS 增强效果。

## 6 结论

我们提出了 MARS,一个元认知框架,它将基 于原则的反思(学习要避免什么)与程序性反 思(学习如何成功)相结合,以实现法学硕士 代理人的有效自我改进。现有的无指令自我改 进方法依赖于多轮递归优化,这不仅计算成本 昂贵,而且通常表现不佳。 MARS 通过结构 化总结将学习整合到单个循环中,同时从系统 故障分析中生成有针对性的、类别感知的增强 功能,从而克服了这两个缺点。六个基准测试 的实验表明,MARS 始终优于最先进的自我进 化系统,同时显着降低了计算开销,这表明受 人类启发的学习范式为资源密集型递归自我改 进提供了一种实用的替代方案。

## 局限性

有两个主要限制值得考虑。首先,预定义的错 误分类可能无法推广到所有任务类型。我们的 六个错误类别和类型主题分组专为具有明确正 确答案的结构化基准而设计。对于错误较少的 开放式或创造性任务

[Source page 9]

## 由于这些分类比较客观且更加主观,因此可能 被证明是不够的。将 MARS 扩展到此类领域 需要开发更灵活的分类方案。

其次,单周期学习以深度换取效率。虽然与 递归方法相比,我们的方法显着降低了计算成 本,但它本质上限制了一次性可实现的改进。 对于优先考虑最大性能而不是效率的应用程序 ,我们建议迭代地应用 MARS——使用增强的 提示来生成新的故障集,然后从残余错误中得 出进一步的改进。

## 参考

约翰·R·安德森。 1983。The Architecture of Cognition 。哈佛大学出版社,马萨诸塞州剑桥。

Tom Brown、Benjamin Mann、Nick Ryder、Melani e Subbiah、Jared D. Kaplan、Prafulla Dhariwal、Arv ind Neelakantan、Pranav Shyam、Girish Sastry、Am anda Askell 和其他 1 人。 2020 年。语言模型是小 样本学习者。 Advances in Neural Information Processing Systems,第 33 卷,第 1877-1901 页。

Dheeru Dua、王一中、Pradeep Dasigi、Gabriel Stan ovsky、Sameer Singh 和 Matt Gardner。 2019. DRO P:需要对段落进行离散推理的阅读理解基准。在 Proceed- ings of NAACL-HLT中。

托马斯·埃尔斯肯、扬·亨德里克·梅森和弗兰克·哈特 。 2019。神经架构搜索:一项调查。 Journal of Machine Learning Research,20(55):1-21。

切尔西·芬恩、彼得·阿贝尔和谢尔盖·莱文。 2017. 用于快速适应深度网络的模型无关元学习。 International Conference on Ma- chine Learning, 第 1126-1135 页。

约翰·H·弗拉维尔. 1979.元认知和认知监测:认知发 展探究的新领域。 American Psychologist,34(10 ):906-911。

高波飞等 1 人。 2024. Omni-math:大型语言模型 的通用奥林匹克级别数学基准。 arXiv preprint arXiv:2410.07985。

丹·亨德里克斯、科林·伯恩斯、史蒂文·巴沙特、安 迪·邹、曼塔斯·马泽卡、道恩·宋和雅各布·斯坦哈特 。 2021。测量大规模多任务语言理解。 ICLR。

詹姆斯·希伯特和帕特里夏·勒费弗尔。 1986. 数学 中的概念和程序知识:介绍性分析。在 Conceptual and Procedural Knowledge: The Case of Mathematics,第 1-27 页。 Lawrence Erlbaum Associates,新泽西州希尔斯代尔 。

蒂莫西·霍斯佩达莱斯、安特里亚斯·安东尼奥、保 罗·米卡利和阿乔·斯托基。 2022.神经网络中的元学 习:一项调查。 IEEE Transactions on Pattern Anal-ysis and Machine Intelligence,44(9):5149–5169。

胡盛然、卢聪和杰夫·克鲁恩。 2025a。代理系统的 自动化设计。在International Conference on Learning Representations中。

胡盛然、卢聪和杰夫·克鲁恩。 2025b。代理系统的 自动化设计。 Preprint,arXiv:2408.08435。

马修·卡普兰、娜奥米·西尔弗、丹妮尔·拉瓦克-曼蒂 和黛博拉·梅兹利什。 2013。Using Reflec-tion and Metacognition to Improve Student Learning: Across the Disciplines, Across the Academy。 Stylus Publishing,弗吉尼亚州斯特林。

马努·卡普尔。 2010. 解决数学问题的有效失败。 Instructional Science,38(6):523-550。

马努·卡普尔。 2014. 学习数学的失败。 Cognitive Science,38(5):1008–1022。

小岛武、顾世翔、马歇尔·里德、松尾丰和岩泽佑 介。 2022 年。大型语言模型是零样本推理机。在 Advances in Neural Information Processing Systems, 第 35 卷,第 22199-22213 页。

大卫·A·科尔布. 1984。Experiential Learning: Expe-rience as the Source of Learning and Development。 普伦蒂斯霍尔,恩格尔伍德悬崖,新泽西州。

Aman Madaan、Niket Tandon、Prakhar Gupta、Skyl er Hallinan、Luyu Taka、Sarah Wiegreffe、Uri Alon 、Nouha Dziri、Shrimai Prabhumoye、Yiming Yang 、Shashank Gupta、Bodhisattwa Prasad Majumder、 Katherine Hermann、Sean Welleck、Amir Yazdan-ba khsh 和 Peter Clark。 2023.自我完善:自我反馈的 迭代完善。在 Advances in Neu-ral Information Processing Systems,第 36 卷。

Long Phan、Alice Gatti、Ziwen Han、Nathaniel Li 、Josephina Hu、Hugh Zhang、Chen Bo Calvin Zhu 、Mohamed Shaaban、John Ling、Sean Shi、Micha el Choi、Anish Agrawal、Arnav Chopra、Adam Kho ja、Ryan Kim、Richard Ren、Jason Hausenloy、Oli ver Zhang、Mantas Mazeika 和其他 317 人。 2025 年,人类的最后一次考试。 Preprint,arXiv:2501. 14249。

曲玉晓、张天军、Naman Garg 和 Aviral Kumar。 2 024. 递归内省:教语言模型代理如何自我改进。在 Ad-vances in Neural Information Processing Systems, 第 37 卷。

奎文队。 2024.Qwen2.5技术报告。 arXiv preprint arXiv:2412.15115。

David Rein、Betty Li Hou、Asa Cooper Stickland、J ackson Petty、Richard Yuanzhe Pang、Julien Dirani 、Julian Michael 和 Samuel R. Bowman。 2024. GP QA:研究生水平的谷歌验证问答基准。 COLM。

[Source page 10]

贝瑟尼·里特尔-约翰逊、罗伯特·S·西格勒和玛莎·瓦 格纳·阿里巴利。 2001. 发展数学的概念理解和程序 技能:一个迭代过程。 Journal of Educational Psychology,93(2):346–362。

马克西姆·罗宾斯、马丁·苏默和劳伦斯·艾奇森。 20 25. 自我改进的编码代理。 arXiv preprint arXiv:2504.15228。 ICLR 2025 扩展自 我改进基础模型研讨会。

于尔根·施米德胡贝尔。 2007. 哥德尔机:完全自我 参照的最优通用自我改进器。在 Arti-ficial General Intelligence,第 199-226 页。施普林 格、柏林、海德堡。

尚宇,李宇,赵克宇,马立凯,刘嘉禾,徐凤利, 李勇。 2025. Agentsquare:模块化设计空间中的自 动 llm 代理搜索。在 International Conference on Learning Representa-tions中。

Freda Shi、Mirac Suzgun、Markus Freitag、Xuezhi Wang、Suraj Srivats、Soroush Vosoughi、Hyung W on Chung、Yi Tay、Sebastian Ruder、Denny Zhou 、Dipanjan Das 和 Jason Wei。 2023. 语言模型是多 语言的思维链推理器。在ICLR中。

诺亚·辛恩、费德里科·卡萨诺、阿什温·戈皮纳特、 卡蒂克·纳拉辛汉和姚舜宇。 2023.反射:具有言语 强化学习的语言代理。在 Advances in Neural Information Pro- cessing Systems ,第36卷。

朱莉·丹格蒙·斯坦顿、阿曼达·J·塞贝斯塔和约翰·邓 洛斯基。 2021.培养元认知以支持学生的学习和表 现。 CBE— Life Sciences Education,20(2):fe3。

Bas R. Steunebrink 和 Jürgen Schmidhuber。 2011. 一系列哥德尔机实现。在 In-ternational Conference on Artificial General Intelli-gence,第 275-280 页。施普林格。

王雷、马陈、冯雪阳、张泽宇、杨浩、张景森、陈 志远、唐家凯、陈旭、林彦凯、赵新、魏哲伟和温 继荣。 2024.基于大型语言模型的自治代理的调查 。 Frontiers of Com- puter Science,18(6)。

王学智、Jason Wei、Dale Schuurmans、Quoc Le、 Ed H. Chi、Sharan Narang、Aakanksha Chowdhery 和 Denny Zhou。 2023.自我一致性改善了语言模型 中的思维链推理。在 International Conference on Learning Representa-tions中。

Jason Wei、Xuezhi Wang、Dale Schuurmans、Maar ten Bosma、Brian Ichter、Fei Xia、Ed H. Chi、Quo c V. Le 和 Denny Zhou。 2022. 思维链提示引发大 型语言模型的推理。 Advances in Neural Information Processing Systems,35。

姚舜宇、赵杰弗里、余殿、杜南、伊扎克·沙夫兰 、卡蒂克·纳拉西姆汉和曹元。 2023.React:在语言 模型中协同推理和行动。 International Conference on Learning Rep-resentations。

尹训健、王欣怡、潘良明、林丽、万小军、王威廉 。 2025. 哥德尔代理:用于递归自我改进的自我参 照代理框架。 Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),第 27890–279 13 页,奥地利维也纳。计算语言学协会。

张珍妮、胡盛然、卢聪、罗伯特·兰格和杰夫·克鲁 恩。 2025.达尔文哥德尔机:自我改进代理的开放 式进化。 arXiv preprint arXiv:2505.22954。

张文琪、唐克、吴海、王梦娜、沉永亮、侯贵阳、 谭泽奇、李鹏、庄跃亭和卢伟明。 2024. Agent-pro :学习通过策略层面的反思和优化来进化。 Proceedings of the 62nd Annual Meeting of the Association for Computational Lin-guistics (Volume 1: Long Papers),第 5348-5375 页, 泰国曼谷。计算语言学协会。

Barret Zoph 和 Quoc V. Le。 2017. 使用强化学习的 神经架构搜索。在International Conference on Learning Representations中。

## 一种算法

## 算法 1 展示了主要的 MARS 管道,它接受一 组失败的问题并生成增强的提示。

**表 7 总结了算法中使用的关键符号。**

Symbol Description Q Failed question set A Set of failure analyses G Partition of clustered failures Mφ Analyzer model E Error taxonomy τ Question type T Topic set ε Error type ρ Root cause μ Specific mistake E(c) Concise enhancement E(s) Specific enhancement E(r) Reasoning enhancement ⊕ Prompt concatenation

**表 7:MARS 算法中使用的符号。**

## B 增强变体

## 我们的方法为每个类型主题组生成三个增强变 体,每个变体服务于不同的

[Source page 11]

## Algorithm 1 MARS Enhancement Pipeline

Require: Failed questions Q = {q1, . . . , qn}, ground truths {a∗ i }, predictions {ˆai}, base prompt P, analyzer Mφ, error taxonomy E Ensure: Enhanced prompts (P ′(c), P ′(s), P ′(r))

1: ▷Phase 1: Evaluation 2: A ←∅ 3: for qi ∈Q do 4: Ai ←DIAGNOSE(Mφ, qi, a∗ i , ˆai) 5: A ←A ∪{Ai}

6: ▷Phase 2: Failure Allocation 7: G ←CLUSTER(A)

8: ▷Phase 3: Enhancement Generation 9: E ←∅ 10: for Gj ∈G do 11: (E(c) j , E(s) j , E(r) j ) ←SYNTHESIZE(Mφ, Gj)

12: E ←E ∪{(E(c) j , E(s) j , E(r) j )}

13: ▷Aggregate into final prompts 14: (P ′(c), P ′(s), P ′(r)) ←AGGREGATE(P, E, G)

15: return (P ′(c), P ′(s), P ′(r))

推理过程中的目的。表 8 总结了它们的特性。

简洁的变体 E(c) 提供了来自常见错误的简短 警告,适用于需要考虑推理成本的场景。特定 变体 E(s) 包括详细的验证步骤和明确的推理策 略,适用于准确性优先于效率的情况。推理变 体 E(r) 提供了最低限度的指导,旨在触发自我 纠正,而不会过度限制模型的推理过程。

## C 提示符

本附录提供了我们实验中使用的完整提示模板 。所有提示均使用结构化 XML 样式输出格式 ,并带有 <reasoning> 和 <answer> 标记,以促 进一致的响应解析。占位符

{Question} 在推理时被替换为特定的问题实例 。

C.1 零样本提示

零样本基线直接提供问题,没有任何演示或推 理说明。

C.2 零射击思想链

零样本思维链提示(Kojima et al., 2022)无需 提供示例即可引发逐步推理。

C.3 少样本思维链

少镜头思维链提示(Wei et al., 2022)提供了 演示推理过程的示例。

C.4 自洽

自我一致性(Wang et al., 2023)对多个推理路 径进行采样,并通过多数投票聚合答案。我们 用 10 个样本评估配置。

C.5 自我完善

自我完善(Madaan 等人,2023)可以通过自 我反馈迭代改进响应。

C.6 增强分析器

增强分析器是我们的零样本增强管道中第一个 由 LLM 支持的代理。它通过检查每个错误回 答的 GPQA 问题来执行单独的故障分析,以确 定错误的确切原因。给定一个失败的问题以及 模型的预测答案和推理,分析器对问题类型进 行分类(事实、概念、计算、应用、分析或比 较),识别特定的科学主题,并诊断错误类型 (例如概念误解、计算错误、误读、分析不完 整、错误消除或知识差距)。代理生成结构化 JSON 输出,其中包含根本原因解释、失败的 具体推理步骤、所需的领域知识以及导致问题 难度的因素。这种精细分析可以实现跨多个故 障的下游模式识别。

C.7 增强合成器

增强合成器是第二个由 LLM 支持的代理,可 对具有共同特征的分组故障进行操作。增强分 析器处理完各个问题后,失败的问题会按问题 类型和主题进行聚类。然后,合成器分析每个 集群,以识别重复出现的错误模式,综合共同 的根本原因,并生成有针对性的增强策略。对 于每个类型主题组,它都会生成常见错误模式 、严重警告、验证步骤、特定于主题的指导以 及旨在防止类似错误的简洁提示添加。然后, 这种综合知识被用来构建增强提示的三种变体 (简洁、具体和注重推理),每种变体都针对

[Source page 12]

**表 8:三种增强变体的比较。**

**图 4:零样本提示模板。**

![图 4](articles/a60/images/a60-008.png)

解决已发现的弱点,同时保持基本提示策略的 结构。

C.8 型号配置

**表 9 总结了所有实验中使用的模型配置。**

Parameter Value

Default Model GPT-4o Evaluation Model o3-mini Max Tokens 2000 Timeout 30 seconds

**表 9:模型配置设置。**

Component Concise Reasoning Specific

Explicit warnings Yes No Yes Action sequences Yes No Yes Process guidance Brief Detailed Detailed Verification steps No Yes Yes Approach description No Yes Yes

Relative length Short Medium Long

**表 10:MARS 增强类型的结构比较。**

## 使用开源模型的 D 增强生成

为了评估不同增强生成器之间 MARS 增强的 通用性,我们使用 Qwen2.5-72B-Instruct-Turbo (Qwen Team,2024)重复实验,在一个知识 覆盖数据集(GPQA)和一个推理能力数据集 (OMNI-math)上进行增强生成。结果列于表 11 和表 12 中。

分析。 Qwen 生成的增强功能在两个数据集中 展示了一致的改进模式。混合增强实现了最高 的增益,自精炼 + 混合在 GPQA 上达到 48.20 %(相对于基线提高了 32.6%)。单独的增强 表现出适度的增益:简洁增强将零样本相对提 高了 7.7%,而简洁推理则为自我一致性提供 了最大的单次增强增益(相对 24.9%)。这些 结果证实了 MARS 增强效果在增强生成器中 具有普遍性,尽管最佳增强选择仍然依赖于任 务。

## E 一转火星增强样本

MARS 根据相同的错误分析生成三种类型的一 轮提示增强,每种都具有不同的结构和详细级 别。我们在零样本提示下使用代数方程类别演 示每种类型。

E.1 简洁增强

简洁的增强功能(图 11)提供了按类型主题组 组织的紧凑的、面向行动的指导。每组都包含 警告指示器 ([!]),突出显示常见故障模式和故 障计数,后面跟着操作箭头 (->),指定建议的 问题解决过程。这种格式最大限度地减少了提 示长度,同时保留了关键指导。

[Source page 13]

**图 5:零样本思维链提示模板。**

![图 5](articles/a60/images/a60-009.png)

**图 6:带有一个演示示例的少量思路提示模板。**

![图 6](articles/a60/images/a60-010.png)

E.2 推理增强

推理增强(图 12)强调解决问题的策略而不是 明确的警告。每个类型主题组都会收到一个项 目符号考虑因素(*),描述推荐的推理方法 。这种格式侧重于思考问题的 how,而不是要 避免的 what,这使得它对于需要灵活推理的任 务非常有效。

E.3 具体增强(推理+简洁)

具体的增强功能(图 13)将这两种方法结合 到每个类型主题组的全面的三部分结构中:( 1)常见错误(x)明确列举故障模式;

(2)验证步骤(+)提供具体的验证操作; (3) 方法 描述了推荐的解决问题的方法。这种格式最大 限度地提高了指导的完整性,但代价是增加了 提示长度。

E.4 增强比较

**表 10 总结了增强类型之间的结构差异。**

混合增强策略在验证集上评估所有三种类型 ,并结合它们的互补优势为每个问题选择最佳 增强。

[Source page 14]

**图 7:自洽提示模板(10 个示例)。**

![图 7](articles/a60/images/a60-011.png)

**图8:自我完善提示模板。**

![图 8](articles/a60/images/a60-012.png)

## F 计算成本分析

我们将 MARS 的计算成本与递归自我改进基 线进行比较:哥德尔代理(Yin 等人,2025) 和元代理搜索(ADAS)(Hu 等人,2025a) 。成本是根据报告的实验配置和当前 API 定价 进行估算的。

F.1 基线方法成本

元代理搜索。正如 (Hu et al., 2025a) 中所报告 的,元代理搜索运行 25 次迭代,其中每次迭 代涉及:(1) 元代理 (GPT-4) 对新代理设计进行 编程,(2) 自我反思细化(每个提案 2 次迭代 ,加上最多 3 次纠错细化),以及 (3) 使用 GP T-3.5 对验证数据进行评估。作者报告了四个 基准测试(DROP、MGSM、MMLU、GPQA )的总成本约为 300 美元。这种高成本源于迭 代代理设计中广泛使用 GPT-4 以及发现代理的 存档不断增加(这些代理必须包含在每个后续 提示中)。

哥德尔代理人。正如 (Yin et al., 2025) 中所报 道的,Gödel Agent 在四个基准上执行 30 次递 归自我改进,总成本约为 15 美元。该框架使 用GPT-4o进行自我修改,使用GPT-3.5进行策 略评估。与元代理搜索相比,成本降低归因于 持续的自我优化,可以实现更快的收敛。然而 ,作者指出,主要的成本驱动因素是不断增长 的历史内存,这表明较长的优化运行将带来更 高的成本。

F.2 MARS 成本估算

MARS 在一个循环中运行,分为三个阶段:

1. 评估阶段:分析器模型处理每个失败的问 题以产生结构化诊断。对于包含 ∼200 个失 败问题的典型基准测试,这需要 ∼200 次 AP I 调用。

2. 故障分配阶段:纯计算

[Source page 15]

**图9: 个别失败的增强分析器提示模板 e 分析。**

![图 9](articles/a60/images/a60-013.png)

Method Baseline Concise Reasoning R+C Hybrid

Zero-shot 11.82 12.73 11.82 13.64 19.10 Zero-shot-CoT 16.40 18.18 15.45 13.64 22.70 Self-refine 36.36 37.27 39.09 37.27 48.20 Self-consistency 18.20 19.09 17.27 22.73 32.60

**表 11:Qwen 生成的增强功能的 GPQA 性能 (%)。**

无需 API 调用的自定义分组。

3.增强生成阶段:合成器为每个类型主题组 生成增强。每个基准 ∼15-20 个组,这需要 ∼40-60 个 API 调用(包括简洁、推理和特定 变体)。

使用 GPT-3.5-turbo($0.0005/1K 输入,$0.0 015/1K 输出代币)进行分析和综合,每个基 准的估计成本为:

F.3 成本比较总结

**表 14 总结了各种方法的计算要求。**

F.4 分析

MARS 实现的成本降低源于三个设计决策:

1.单周期学习:递归方法需要 25-30 次迭代 才能收敛,而 MARS 将学习整合为一次,消 除了迭代的乘法成本。

2. 没有增长的上下文:递归方法累积历史内 存(哥德尔代理)或已发现代理的存档(元 代理搜索),导致令牌使用量随着每次迭代 而增长。 MARS 始终处理固定大小的输入。

3. 高效的模型选择:MARS使用GPT-3.5进行 分析和综合,同时重新

[Source page 16]

**图 10:用于基于模式的增强生成的增强合成器提示模板。**

![图 10](articles/a60/images/a60-002.png)

Method Baseline Concise Reasoning R+C Hybrid

Zero-shot 11.82 12.73 11.82 13.64 19.10 Zero-shot-CoT 16.40 18.18 15.45 13.64 22.70 Self-refine 36.36 37.27 39.09 37.27 48.20 Self-consistency 18.20 19.09 17.27 22.73 32.60

**表 12:Qwen 生成的增强功能的 OMNI 数学性能 (%)。**

Phase API Calls Tokens (K) Est. Cost

Evaluation ∼200 ∼400 ∼$0.40 Enhancement Gen. ∼50 ∼150 ∼$0.15

Total (per benchmark) ∼250 ∼550 ∼$0.55 Total (4 benchmarks) ∼1,000 ∼2,200 ∼$2.20

**表 13:使用 GPT-3.5-turbo 估计的 MARS 计算成本 。**

草书方法需要 GPT-4/GPT-4o 进行元级推 理。如附录 D 所示,增强质量对于发电机 模型的选择是稳健的。

成本性能权衡有利于 MARS:MARS 的成本 比元代理搜索低 136×,比哥德尔代理低 6.8× ,从而实现了相当或更好的性能(表 4)。对 于应用-

对于无论成本如何都需要最高性能的系统,M ARS 可以迭代应用——使用增强的提示生成新 的故障集以进行进一步细化——同时仍然保持 相对于递归基线的巨大成本优势。

## G MARS 实施细节

本附录提供了 MARS 实现的关键代码片段。

G.1 数据结构

清单 1 定义了与等式 1-3 相对应的核心数据结 构。

1 @dataclass 2 class IndividualFailureAnalysis: 3 """Structured analysis A_i = (tau_i, T_i, epsilon_i, rho_i, mu_i)""" 4 question_id: str 5 question_text: str

[Source page 17]

**图 11:简明增强模板结构。警告识别故障模式;箭头提供可操作的指导。**

![图 11](articles/a60/images/a60-003.png)

Method Iterations Meta Model Eval Model Cost (4 benchmarks) Relative

Meta Agent Search 25 GPT-4 GPT-3.5 ∼$300 136× Gödel Agent 30 GPT-4o GPT-3.5 ∼$15 6.8× MARS (Ours) 1 GPT-3.5 GPT-3.5 ∼$2.20 1×

**表 14:各种自我改进方法的计算成本比较。成本基于报告值(Yin 等人,2025;Hu 等人,2025a)和我 们的估计。**

6 Question_type: str # Y 中的 tau_i (问题类型) 7 Topics: List[str] # D 的 T_i 子集 (主题集) 8 error_type: str # E 中的 epsilon_i (错误分类) 9 root_cause: str # rho_i (推理缺陷) 10 Specific_mistake: str # mu_i (分歧点) 11 require_knowle dge: List[str] 12难度因素:列表[str] 1314 @dataclass 15类QuestionTypeTopic Group:16“”“组G_j与错误配置文件Psi_j = (E_j,R_j,F_j)”“”17问 题_类型:str 18主题:列表[str] 19失败:列表[IndividualFailureAnalysis] 20 common_error_patterns:列表[str]#E_j 21 shared_root_causes: List[str] # R_j 2 2 required_knowledge: Set[str] 23 key_difficulty_factors: List[str] # F_j 2425 @ dataclass 26 class TypeTopicEnhancement: 27 """类型主题组的增强变体: 28 E^(c):简洁,E^(r):推理, E^(c+r): Specific""" 29 Question_type: str 30 t opics: List[str] 31 num_questions: int # |G_j| 用于权重 w_j 32 # 用于简洁增 强 E^(c): 33 key_warnings: List[str] # 警告指示符 [!] 34 # 用于推理增强E^(r ): 35enhanced_prompt_addition: str # 面向流程

guidance 36 # For specific enhancement E^(c+r) = concise + reasoning: 37 common_mistakes: List[str] # Explicit error patterns (x) 38 verification_steps: List[str] # Validation actions (+) 39 type_specific_approach: str # Methodological guidance

## 列表 1:MARS 管道的核心数据结构。

## G.2 第 1 阶段:个体故障分析

## 清单 2 显示了评估阶段,该阶段为每个失败的 问题生成结构化分析 Ai。

1 def Analytics_individual_failure(self, failure: Dict, 2 Strategy: str) -> individu alFailureAnaanalysis: 3 Question = failure.get('question', '') 4 Correct_answer = f ailure.get(' Correct_answer', '') 5 model_answer = failure.get('predicted_answer', ' ') 67 提示= f"""使用“{strategy }”策略分析此失败问题。8 问题:{question[ :2000]} 9 正确:{ Correct_answer[:500]} 10 模型答案:{model_answer[:500] } 11

[Source page 18]

**图 12:推理增强模板结构。要点为每种问题类型提供面向过程的指导。**

![图 12](articles/a60/images/a60-004.png)

[Source page 19]

**图 13:具体增强模板结构。结合了明确的错误警告、验证步骤和方法指导。**

![图 13](articles/a60/images/a60-005.png)

[Source page 20]

12 Provide JSON analysis: 13 {{ 14 "question_type": "<factual/conceptual/calculation/ application>", 15 "topics": ["<topic_1>", "<topic_2>"], 16 "error_type": "<conceptual_misunderstanding/ calculation_error/...>", 17 "root_cause": "<fundamental reasoning deficit>", 18 "specific_mistake": "<exact step where logic diverged>", 19 "requires_knowledge": ["<knowledge_1>"], 20 "difficulty_factors": ["<factor_1>"] 21 }}""" 22 23 result = call_llm(self.client, self.model, 24 [{"role": "user", "content": prompt}], 25 temperature=0.3, max_tokens=800) 26 data = json.loads(extract_json(result)) 27 28 return IndividualFailureAnalysis( 29 question_type=data.get(’question_type’), 30 topics=data.get(’topics’, []), 31 error_type=data.get(’error_type’), 32 root_cause=data.get(’root_cause’, ’’), 33 specific_mistake=data.get(’specific_mistake’, ’’), 34 requires_knowledge=data.get(’requires_knowledge’, []), 35 difficulty_factors=data.get(’difficulty_factors’, []))

## 列表 2:单个故障分析的代码(评估阶段)。

## G.3 第 2 阶段:类型主题分组

## 清单 3 实现了分组函数 κ (Equation 2),将分 析划分为组 G = {Gj}。

1 def group_by_type_topic(self, analyses: List[ IndividualFailureAnalysis] 2 ) -> List[QuestionTypeTopicGroup]: 3 """Apply grouping function kappa: A -> Y x 2^D""" 4 5 # Partition by composite key (tau_i, T_i) 6 groups = defaultdict(list) 7 for analysis in analyses: 8 key = (analysis.question_type, 9 frozenset(analysis.topics[:2])) 10 groups[key].append(analysis) 11 12 type_topic_groups = [] 13 for (q_type, topics), group_analyses in groups.items(): 14 # Aggregate into error profile Psi_j 15 error_patterns = [a.error_type for a in group_analyses ] 16 root_causes = [a.root_cause for a in group_analyses] 17 required_knowledge = set() 18 difficulty_factors = [] 19 20 for a in group_analyses: 21 required_knowledge.update(a.requires_knowledge) 22 difficulty_factors.extend(a.difficulty_factors) 23 24 group = QuestionTypeTopicGroup( 25 question_type=q_type, 26 topics=list(topics), 27 failures=group_analyses, 28 common_error_patterns=list(set(error_patterns)), 29 shared_root_causes=list(set(root_causes)), 30 required_knowledge=required_knowledge, 31 key_difficulty_factors=list(set(difficulty_factors ))) 32 type_topic_groups.append(group) 33 34 return type_topic_groups

## 清单 3:通过类型主题分组进行故障分配的代码。

## G.4 第 3 阶段:增强生成

## 清单 4 实现了增强函数 ξ (方程 4) 和提示聚合 (方程 5)。

三个增强变体是:(1)简洁的E(c):警告指示 器+动作序列; (2)推理E(r):面向过程的指导 ; (3)具体E(c+r):简洁与推理相结合,提 供常见错误、验证步骤和方法论途径。

1 def create_enhanced_prompts(self, base_prompt: str, 2Enhancements:List[Ty peTopicEnhancement], 3strategy:str,category:str) ->Dict[str,str]:4 """通过加权 聚合生成P'^(c)和P'^(r)""" 56 # Sort by |G_j| 表示权重 w_j (等式 5) 7排序_ enh =排序(enhancements, 8 key=lambda e: e.num_questions, 反向=True) 9 all_p rompts = {} 1011 # 简洁增强 E^(c): 警告 + 动作序列12 if 'concise' in self.enha ncement_types: 13 text = f"\n## {category.upper()}\n" 的指导 14 text += "### 按问题类型列出的严重警告:\n\n" 15 for enh insorted_enh[:8]: # 最重要的组 16 text += f"**{enh.question_type} ({'/'.join(enh.topics)})** " 17 文本 += f"({en h.num_questions} 失败):\n" 18 文本 += "[!] " + " | ".join(enh.key_warnings[:3]) + "\n" 19 文本 += f" -> {enh.enhanced_prompt_addition}\n\n" 20 all_prompts['c oncise'] = base_prompt + text # P' = P + E 2122 # 推理增强 E^(r):面向过程的 提示 23 if 'reasoning' in self.enhancement_types: 24 text = f"\n## {category.uppe r()}\n" 指南 25 text += "### 按问题类型划分的关键注意事项:\n\n" 26 for enh insorted_enh[:6]: 27 text += f"* {enh.question_type} ({'/'.join(enh.topics)}): " 28 text += f"{enh.enhanced_prompt_addition}\n" 29 all_prompts['reasoning'] = base _prompt + text 3031 # 具体增强 E^(c+r):结合简洁的 + 推理 32 # 包含:错 误(简洁)+ 验证(简洁) + 方法 (推理) 33 if self.enhancement_types 中的“特 定”: 34 text = f"\n## {category.upper()}\n" 的指导 35 for enh insorted_enh[: 10]: 36 text += f"**{enh.question_type} - {' & '.join(enh. topic)}**\n" 37 # 简洁 :明确警告作为错误模式 38 text += "常见错误:\n" 39 for m in enh.common _mistakes[:3]: text += f" x {m }\n" 40 # 简洁:动作序列作为验证 41 text += " 验证步骤:\n" 42 for s in enh.verification_steps[:4]: text += f" + {s}\n" 43 # 从推 理:面向过程的方法 44 text += f"方法:{enh.type_specific_approach}\n \n" 4 5 all_prompts['specific'] = base_prompt + text 4647 return all_prompts

## 清单 4:增强生成和提示聚合的代码。

## G.5 混合选择

## 清单 5 实现了混合策略(公式 6),该策略为 每个类别选择最佳增强。

1德f select_hybrid_enhancement(self, val_data: Dict[str, List],

[Source page 21]

2 enhancements: Dict) -> Dict[str, str]: 3 """Select E*_c = argmax Acc(E, V_c) for each category c 4 where E in {E^(c), E^(r), E^(c+r)} (concise, reasoning, specific)""" 5 6 optimal = {} 7 # specific = concise + reasoning (c+r) 8 etypes = [’concise’, ’reasoning’, ’specific’] 9 10 for category, val_questions in val_data.items(): 11 best_acc, best_type = 0, ’concise’ 12 13 for etype in etypes: 14 enhanced_prompt = enhancements.get(f"{category}_{ etype}") 15 if not enhanced_prompt: continue 16 17 correct = sum(1 for q in val_questions 18 if self.evaluate(enhanced_prompt, q) 19 == q[’correct_answer’]) 20 accuracy = correct / len(val_questions) 21 22 if accuracy > best_acc: 23 best_acc, best_type = accuracy, etype 24 25 optimal[category] = best_type 26 print(f" {category}: ’{best_type}’ (acc: {best_acc :.1%})") 27 28 return optimal

## 清单 5:混合增强选择的代码。
