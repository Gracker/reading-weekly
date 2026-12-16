
[Source page 1]

设计 RAG 堆栈:检索增强生成系统的架构和 信任框架的全面审查

迪安·万普勒博士人工智能联 盟 IBM Research dean@deanwampler.com 技术主管 O RCID:0000-0002-6127-7543

Dave Nielson IBM 研究院 AI 联盟社区负责人

阿里雷扎·塞迪吉博士人工智能 研究工程师个人贡献者,人工智能联盟

抽象的

本文对 2018 年至 2025 年的学术研究、工业应用和实际部署进行了 全面系统的文献综述,为现代检索增强生成(RAG)架构提供了实用 指南和详细概述。 RAG 提供了一种模块化方法来集成外部知识,而无 需随着 LLM 系统的扩展而增加模型的容量。由于 RAG 方法日益多样 化,研究和工程实践变得支离破碎,其中包括各种融合机制、检索策 略和编排方法。我们提供定量评估框架,分析对信任和一致性的影响 ,并系统地将现有的 RAG 技术整合为统一的分类法。本文档是一个用 于部署弹性、安全和领域适应性 RAG 系统的实用框架,综合了学术文 献、行业报告和技术实施指南的见解。它还可以作为技术参考。

1

a rX

iv

.IR

[Source page 2]

关键词:检索增强生成(RAG)、大型语言模型、信息检索、神经语言模 型、知识增强生成、人工智能系统架构、可信人工智能、模型对齐、多智 能体系统。

## 1 简介:为什么架构在 RAG 中很重要

## 1.1 动机和系统回顾基础

在快速发展的自然语言处理(NLP)领域,单一大型语言模型(LLM)的 限制变得越来越明显。尽管这些模型具有显着的生成能力,但它们受到内 存、时间对齐和事实精度等内在约束的限制[1][2]。检索增强生成(RAG) 是一种变革性方法,它通过区分记忆和推理来解决这些挑战,从而允许模 型在推理过程中访问动态的外部信息源[1][2]。

这项详尽的研究基于系统的文献综述,该文献遵循改编自 Kitchenham 和 Ch arters [3] 的软件工程并扩展到 AI/ML 领域的既定方法。分析强调了该领域 的快速成熟和实际意义,揭示了 RAG 研究的指数增长[4]。系统综述包括来 自斯坦福大学、麻省理工学院、IBM Research、Microsoft Research 和 Googl e Research/DeepMind 等著名机构的学术文章、行业报告、技术文档和实施 指南。

## 1.2 RAG范式的核心优势 米

由于其架构适应性,RAG 系统比整体 LLM 结构具有显着的优势。最初,通 过实时访问更新的语料库或结构化知识库来确保信息流通,从而消除了昂 贵且耗时的模型再训练的必要性[5][6]。实施 RAG 的组织表示,与传统的模 型再训练方法相比,可以显着节省知识更新费用 [7]。工程引物综合了生产 堆栈中采用的常见 RAG 架构变体 [89]–[90]。

2

[Source page 3]

其次,模块化促进了组件之间的即插即用兼容性,从而实现了检索器、重 新排序器和生成器阶段的精确优化和特定领域的定制[8]。企业部署表明, 与整体方法相比,模块化 RAG 架构可显着降低技术更新费用,并有助于更 快地集成新功能 [9]。

第三,引文可追溯性通过将生成的输出与特定的证据段落相关联来提高可 解释性和可信度,这与人工智能系统中对问责制和可解释性的日益重视是 一致的[10][11]。与缺乏归因功能的系统相比,集成综合引文框架的企业实 施报告提高了用户信任度并减少了支持升级[12]。

在经验准确性、及时性和透明度至关重要的情况下,例如法律分析、生物 医学查询解决方案和监管合规工具,这些优势尤其明显[13][14]。系统审查 揭示了大量解决信任和安全问题的文献,强调了可靠、负责任的信息系统 的关键意义,并构成了当前研究的很大一部分。

**表 1.1:检索增强生成 (RAG) 系统的核心架构维度**

DimensionVariants Representative Methods

Impact on Performance and Safety

Retrieval Single-pass, Multi-hop, Iterative

DPR [1], Fusion-in-Decoder (FiD) [15], Active-RAG [16]

Affects recall, reasoning depth, response latency

Fusion Early, Late, Marginal FiD [15], RAG-Fusion [17], Re-RAG [18]

Modulates factuality, coherence, hallucination suppression Modality Mono-modal (text), Multi-modal, Structured

KG-RAG [19], Table-RAG [20], Graph-RAG [21]

Enables domain flexibility and deeper factual grounding

3

[Source page 4]

DimensionVariants Representative Methods

Impact on Performance and Safety

AdaptivityStatic pipeline, Agentic, Auto-configurable

AutoRAG [22], ReAct-RAG [23], Self-RAG [24]

Allows dynamic control flow, retrieval planning, error correction Trust Layer Citation, Abstention, Source Filtering/Scoring

WebGPT [25], ALCE [26], RAGAS [27]

Enhances interpretability, reduces hallucinations and bias

## 1.3 文献与实践的碎片化

尽管 RAG 系统的采用越来越多,但该学科的特点是架构严重碎片化。由于 各种检索机制(密集、稀疏、混合)、融合策略(早期、晚期、边缘)和 编排层(静态管道与代理控制器)的激增,已经建立了一个标准化有限的 复杂生态系统[28][29]。

钍多个基本领域的碎片化是否明显 艾恩斯:

评估不一致:评估方法的分析表明标准化基准未得到充分利用,而自定义 评估标准占主导地位,这限制了交叉研究的可比性[30]。这种标准化的缺乏 阻碍了系统的进步,并给从业者选择架构带来了障碍。

实施多样性:尽管组织之间的知识共享很少,但企业案例研究中揭示了多 种独特的实施模式。这种冗余导致行业反复发现普遍存在的陷阱和次优的 资源分配[31]。

信任框架差距:信任和安全考虑是大量文献的主题;然而,详尽的框架很 少,对信任机制的定量评估更是不常见[32]。鉴于众多 RAG 部署的关键任 务性质,这种差异尤其令人震惊。

4

[Source page 5]

## 1.4 文章贡献和研究基础

通过对该领域进行全面、技术严谨和批判性的评估,本次调查致力于统一 R AG 架构的碎片化景观。主要贡献来自详尽的系统文献综述,如下:

综合架构分类法:我们提出了 RAG 系统的系统分类,该分类基于检索逻辑 、融合拓扑、模态、适应性和信任校准机制,由架构研究分析确定。为了 促进学术和工业部署,该分类法旨在既可扩展又与实施无关。

实证分析和基准测试:我们通过整合主要 RAG 基准测试的性能趋势,对不 同组织环境中的架构权衡、性能特征和部署考虑因素进行详尽的评估。

工程最佳实践:通过企业案例研究和生产部署,我们确定了影响鲁棒性、 真实性和延迟的关键反模式和经过验证的工程模式。通过分析,我们确定 了成功实施的系统模式和常见的失败模式。

信任和安全建模:我们基于安全导向的文献,对 RAG 系统中的信任面进行 正式分析。我们的讨论包括弃权策略、引用接地、红队方法以及通过生产 实施验证的定量信任评估方法。

前沿方向:通过对当前文献的差距分析,我们描绘了自主评估系统、多智 能体协调和可微分训练方面的新兴研究轨迹和未解决的问题,突出了具有 相当大改进前景的领域。

## 2 系统文献综述方法论

## 2.1 审查协议和范围

这项全面的调查采用了系统文献综述(SLR)方法,该方法与软件工程研究 的既定标准一致[3],并将其扩展到人工智能/机器学习领域。这

5

[Source page 6]

制定审查协议是为了保证全面覆盖、减少偏见并为不断变化的 RAG 领域生 成可重复的结果。

在面临调查快速发展的人工智能/机器学习研究领域的独特挑战时,系统方 法坚持既定的文献综合学术标准。在整个审查过程中,我们的方法优先考 虑方法的严谨性、可重复性和透明度。

## 2.2 研究问题和搜索策略

系统文献综述以关键研究问题为指导,包括 RAG 架构模式、性能特征、实 施挑战和部署注意事项。为了保证彻底覆盖 RAG 领域,搜索策略包括学术 数据库、行业资源和技术文档。

主要研究问题:

• 当代 RAG 系统的基本架构模式是什么?

• 不同的 RAG 设计如何满足可扩展性、准确性和部署要求?

• 架构复杂性和系统性能之间的关键权衡是什么?

• 信任校准和安全机制如何与 RAG 架构集成?

• 从规范 RAG 系统到代理 RAG 系统的演变有哪些趋势特征?

搜索策略:在众多数据库中实施系统查询,包括 IEEE Xplore、ACM Digital Library、arXiv、Google Scholar 和行业技术存储库。搜索术语包括检索增强 生成、密集段落检索、神经信息检索和相关的建筑术语。

## 2.3 选择标准和质量评估

纳入标准

6

[Source page 7]

为了保证质量和相关性,该评价实施了系统的纳入标准:

• 主要关注 RAG 系统、架构或实现的出版物

• 实证研究中的定量评价成分

• 技术实现细节包含在架构提案中。

• 案例研究和生产部署场景

• 来自成熟的 AI/ML 平台和框架的技术文档

质量评估框架

为了保证方法的严谨性和实际相关性,每个来源都经过了多个维度的系统 质量评估:

技术可靠性:评估统计分析的质量、实验设计的适当性以及重现性的潜力 。来源中评估了清晰的问题表述、适当的基线比较和透明的评估指标。

方法透明度:评估结果解释的适当性、实验设置的清晰度、实施细节的提 供以及文档的质量。优先考虑为复制和验证提供足够细节的研究。

相关性和贡献:分析与 RAG 系统的直接相关性、对架构理解、实际适用性 和领域知识进步的贡献。在选择来源时优先考虑核心研究问题。

再现性和验证:评估指标标准化、实验再现性、基线比较的适当性以及跨 领域和应用程序的普遍性。

## 2.4 文献分析与综合

高质量资源的综合汇编,包括学术出版物、行业报告、技术文档和实施方 案

7

[Source page 8]

指南是系统审查过程的结果。该来源库是多样化的,并提供了关于理论进 步和实际部署经验的平衡视角。

来源分类与分析

通过对多个维度的来源进行系统分类,促进了结构化分析:

出版物类型:学术会议论文、期刊文章、行业报告、技术文档、开源实现 和部署案例研究。

架构重点:代理架构、混合实现、信任校准方法、检索策略和规范 RAG 系 统。

领域应用程序:特定领域的应用程序、一般查询应答、企业部署、研究原 型和生产系统。

技术贡献:实证评估、实施框架、性能优化、部署方法和新颖的架构建议 。

数据提取和合成程序

采用系统数据提取来获取关键技术规范、架构特征、性能指标、实施细节 和部署注意事项。标准化的提取模板保证了来源之间的一致性,同时适应 各种技术方法和出版格式。

架构数据:系统组件、集成模式、可扩展性特征、计算要求和部署架构。

性能指标:用户体验因素、资源利用率、成本考虑因素、延迟特征和准确 性测量(如果可用且可验证)。

实施细节:技术规范、平台要求、操作注意事项以及实际部署的集成策略 。

8

[Source page 9]

## 2.5 方法的严谨性和验证

系统审查方法中集成了多种验证机制,以保证可重复性和可靠性:

选择过程验证

纳入/排除决策的系统记录有助于对选择标准的应用进行透明评估。质量评 估程序遵循既定的系统审查最佳实践,重点关注方法的一致性。

综合法

文献综合利用结构化分析框架来组织跨架构维度、性能特征和实现模式的 发现。该方法在保持分析严谨性的同时,保证了全面的覆盖范围。

减少偏见

采用多种策略来减轻潜在的选择和分析偏差,例如透明的合成程序、系统 的质量评估、全面的搜索策略和多样化的来源类型。

## 2.6 方法论基础

这种系统文献综述方法为彻底检查 RAG 架构模式和实现奠定了严格的基础 。该方法在实际适用性和方法严谨性之间取得了平衡,保证了学术质量和 行业相关性。

系统方法确保整个审查过程的透明度和可重复性,从而可以识别关键架构 趋势、性能权衡和实施模式。这种方法有助于推进架构见解和分类框架, 这些将在后续章节中详细阐述。

## 3 Canonical RAG 管道

检索增强生成(RAG)系统是一种革命性的架构方法,它通过将外部检索 作为主要归纳偏差来超越传统语言模型的限制。

9

[Source page 10]

规范 RAG 管道在可微分检索器(通常基于密集向量)和自回归生成器(例 如 BART 或 T5)之间建立了紧密集成的交互,从而形成上下文相关性和生 成流畅性同时发展的协同机制 [1],[15]。

## 3.1 规范架构:DPR + BART/T5 作为基础蓝图

规范设计最初是由 Lewis 等人设计的。 [1],包括一个经过双编码器对比目 标训练的密集通道检索器(DPR)和一个预训练的序列到序列生成器,例如 BART [33] 或 T5 [34]。后续 RAG 系统开发的架构蓝图已经通过这个基础模 式建立起来了[35]。

响应于查询 q,检索器计算内积相似度以从语料库 C 中识别一组 top,k 个文 档 D1, ..., Dk。以下是正式计算:

score(q, d) = fq(q)⊤fd(d)

其中fq和fd分别是查询和文档的编码函数。随后,生成器接收检索到的文档 并通常通过字符串串联将它们线性组合。然后生成器将其输出基于此增强 的上下文:

P(y|q, D1, · · · , Dk) = �

i P(y|q, Di)P(Di|q)

这种边际似然公式 [1] 隐式地将相关先验集成到解码过程中,从而建立了一 个基于概率的生成管道。

## 3.2 架构组件及其相互作用

密集检索:可扩展性与召回率

DPR 通过对查询和文档采用独立参数化编码器,促进基于亚线性 ANN 的十 亿规模语料库检索 [36]。然而,密集向量空间中固有的语义压缩可能会导致 精确匹配和分布外查询的召回率降低,特别是在词汇精度仍然至关重要的 专业领域[37]、[38]。

10

[Source page 11]

文档排名:边际可能性的作用

边缘化策略保证生成注意力分布在多个段落中,从而增强对噪声检索的鲁 棒性[15]。最近的改进包括使用交叉编码器对模块进行重新排序,从而重新 评估证据的保真度。RE-RAG 等两阶段重新排序模式将这种设计形式化,并 报告在标准 IR 基准上的一致增益[17]、[18]、[52]、[53]、[54]。边缘化策略 进一步稳定了噪声检索环境中跨段落的证据聚合[39]。然而,这在推理过程 中引入了计算复杂性[40]。

生成:语境约束下的表现力

T5 和 BART 用作大容量生成器,利用自回归解码和双向编码器状态。这些 模型中的标记限制可能会引入截断工件,尤其会影响需要广泛上下文集成 的长格式推理任务[41]。

## 3.3 规范管道的经验表征

**表 3.1:规范 RAG 模型功能**

Model Architecture Key Strengths Primary Limitations

DPR + BART Bi-encoder + Seq2Seq Fast retrieval, composable Limited citation control DPR + T5 Bi-encoder + Text-to-Text Strong generation capabilities Context length constraints FiD Passage-parallel decoding Enhanced evidence integration Computational overhead Atlas Pretrained retrieval + Generation End-to-end optimization Resource requirements WebGPT Citation-aware browsing Source attribution Latency considerations

## 3.4 架构权衡和设计含义

**表 3.2:Canonical RAG 中的设计尺寸**

11

[Source page 12]

Dimension Canonical Choice Design Benefit Structural Limitation

Retrieval DPR (bi-encoder) Sublinear retrieval at scale Reduced recall on lexical queries Fusion Concatenation Simplified interface Context length boundaries GenerationBART/T5 Pretrained fluency Hallucination susceptibility Grounding Implicit marginalization Unsupervised interpretability Limited traceability

Adaptivity Static pipeline Predictable execution Inflexible under dynamic needs

## 3.5 应用模式和领域适用性

Canonical RAG 在需要检索经验知识和生成简洁响应的任务中表现出卓越的 性能。该架构在以下应用中特别有效:

高适用性领域:基于维基百科的问答,知识库与训练数据一致,查询遵循 预定模式。该系统能够生成及时的、基于源的响应,这对于客户支持应用 程序来说是有利的。

中等适用性领域:对复杂证据校准和特定领域推理的需求可能超出规范体 系结构的能力,这给科学事实检查带来了挑战。

适用性领域有限:法律文件分析受到追踪机制不足和上下文截断问题的困 扰。需要多步推理的复杂推理任务经常会超出静态管道的架构限制。

## 3.6 向代理架构的演进

从规范的 RAG 系统到代理的 RAG 系统的转变代表了架构哲学的根本转变 。规范 RAG 遵循从查询到检索再到生成的确定性管道,而代理系统则包含 智能决策组件,可以根据查询复杂性和中间结果进行动态调整。

12

[Source page 13]

**表 3.3:Canonical 与 Agentic RAG 比较**

Aspect Canonical RAG Agentic RAG

Pipeline Structure Linear, predetermined Dynamic, adaptive Decision Making Rule-based LLM-driven planning Retrieval Strategy Single-pass Multi-hop, iterative Error Handling Limited Self-correction mechanisms Complexity Low High Flexibility Constrained Highly adaptable

图 3.1 是两个基本 RAG 原则的直观比较。规范 RAG 系统遵循从密集检索到 序列生成的预定过程。代理或多代理 RAG 系统采用模块化架构,其中包括 规划器和检索代理,能够根据查询复杂性和生成置信度进行动态推理和迭 代细化。

**图 3.2:Canonical 与 Agentic RAG 管道。**

![图 3.2](articles/a49/images/a49-001.png)

13

[Source page 14]

## 3.7 性能因素和优化

现代 RAG 实现必须在各种性能指标(例如计算效率、延迟和准确性)之间 保持微妙的平衡。规范架构奠定了坚实的基础,同时强调了特定的优化机 会:

检索优化集中于相似性计算和索引结构的有效性。密集向量方法有助于快 速近似最近邻搜索;然而,它们可能会损害需要精确词法匹配的专门查询 的精度。

生成优化需要选择适当的模型大小和加速推理。与大型通用生成器相比, 较小的、适应领域的模型通常可以提供足够的质量并减少延迟。

管道协调提供了并行化和缓存策略的潜力,可以减少整体系统延迟,同时 确保响应质量。

## 3.8 设计权衡和影响

Lewis 等人建立的规范 RAG 管道提供了一种将序列到序列生成与密集通道 检索相结合的基础架构。 [1]。在引入其自身的架构约束和权衡的同时,这 种方法有效地解决了纯参数语言模型的主要限制。

该领域向更大灵活性和功能的发展反映在从规范的 RAG 变体到更复杂的 R AG 变体的发展中。每个架构决策都需要根据应用程序的具体要求来协商计 算效率、准确性要求和系统复杂性。

在为特定领域和用例设计 RAG 系统时,可以通过理解这些基本权衡来做出 明智的架构决策。规范架构继续作为更复杂的实现的基础和构建块,通过 利用专门的组件和自适应机制克服其固有的局限性。

14

[Source page 15]

## 4 RAG 架构的分类

当代检索增强生成(RAG)系统的快速扩散促使系统化架构分类的必要性 。本节提供了一个全面的分类法,该分类法涵盖五个关键分类维度:适应 性、信任校准、模态、融合机制和检索策略。这些维度表示对系统的性能 和部署特性有直接影响的基本架构决策。一项面向从业者的调查列举了八 种在野外使用的重复出现的 RAG 架构模式 [139]。

## 4.1 检索策略

检索策略是决定生成过程中外部知识检索的方式和时间的主要因素。根据 与检索语料库的交互模式,确定了三个主要范式:

单遍检索方法,例如 RAG-Token [1] 和 FiD [15],每次查询仅检索文档一次 。这些方法通过加快检索操作来强调计算效率。

迭代检索方法,例如 Active-RAG [16] 和 FLARE [42],随着生成的进展重新 检查语料库。在中间生成状态的基础上,这些系统促进了知识的动态获取 。

多跳检索方法将复杂查询分解为跨多个检索阶段的顺序子问题,如 Know-Tr ace [43] 和 ReAct-RAG [23] 所证明的那样。这种方法有助于跨相互关联的知 识元素进行系统推理。

**表4.1:检索策略分类**

Strategy Representative Models Key Characteristics

Single-pass RAG [1], FiD [15] Static retrieval, streamlined processing Iterative FLARE [42], Active-RAG [16] Dynamic re-retrieval, context-aware

15

[Source page 16]

Multi-hop KnowTrace [43], ReAct-RAG [23] Sequential reasoning, complex decomposition

## 4.2 融合机制

如何检索证据并将其集成到生成管道中由融合策略决定。文献表明出现了 三种主要的融合范式:

早期融合:根据 FiD [15],早期融合在解码之前同时合并所有检索到的文档 。通过这种方法可以在所有证据源中启用联合关注机制。

后期融合:后期融合以 RAG-Sequence [1] 为例,它在聚合结果之前独立处 理每个文档。除了实现灵活性之外,这种模块化方法还提供了计算效率。

边缘融合:RAG-Fusion [17] 的实现演示了解码过程中检索感知评分的使用 。在这种方法中,计算要求与证据集成的质量相平衡。

## 4.3 知识来源的形态

RAG 系统越来越能够适应超出传统文本语料库的各种知识模式:

单模态系统:Atlas [44] 和 FiD [15] 等传统实现是单模态系统,专门使用文 本知识源进行操作。在强调基于文本的推理的同时,这些系统保留了计算 的简单性。对于结构化数据,Table-RAG 展示了表感知检索和融合,其性能 优于表格 QA 上的纯文本变体 [20]。

多模态系统:在检索过程中,多模态系统集成结构化数据、图像或异构知 识格式。例子包括用于视觉信息处理的Vision-RAG [45]和用于结构化知识 集成的KG-RAG [19]。 AVA-RAG 将这些想法扩展到视听管道,并使用记忆 增强代理实现跨模式接地 [46]。

**表 4.2:知识来源模式**

16

[Source page 17]

Modality Type Example Systems Supported Knowledge Formats

Text-only RAG [1], Atlas [44] Unstructured text documents Structured KG-RAG [19], Table-RAG [20] Knowledge graphs, tabular data Multi-modal Vision-RAG [45], AVA-RAG [46] Images, videos, mixed formats

## 4.4 信任校准机制

随着 RAG 系统在关键应用中的应用,信任校准对于管理不确定性和保证可 靠性变得不可或缺:

弃权机制:正如学习拒绝[47]中所包含的那样,弃权机制允许模型在置信水 平不足时拒绝响应。这些系统采用不确定性量化来确定知识差距何时阻碍 可靠的发电。

引文策略:WebGPT [25] 和 RAGAS [27] 都证明引文策略有助于出处追踪和 证据可追溯性。这些方法有助于根据源材料验证生成的内容并提高透明度 。

## 4.5 管道适应性

系统适应不断变化的信息需求的能力由管道适应性决定。

静态管道:静态管道遵循预定的、基于规则的操作,如原始 RAG [1] 实现 所示。这些系统表现出一致的计算要求和可预测的行为。

代理系统:代理系统通过采用模型推理来动态协调检索和生成过程。 AutoR AG [22] 和 SelfRAG [24] 是促进上下文感知决策的自适应框架。

**表 4.3:管道适应性框架**

17

[Source page 18]

Pipeline Type Examples Coordination Approach Flexibility Level

Static FiD [15], RAG [1] Rule-based workflows Limited

Agentic AutoRAG [22], Self-RAG [24] Model-driven adaptation High

## 4.6 架构集成模式

现代 RAG 系统越来越多地结合多个分类维度来满足特定的应用要求。该分 类法能够对检索策略、融合机制、模态支持、信任校准和适应性水平之间 的架构权衡进行系统分析。

当延迟关键型应用程序采用具有早期融合的单遍检索,而复杂的推理任务 采用具有代理协调的多跳检索时,就会出现集成模式。信任校准机制集成 在所有架构维度中,以确保可靠的操作。

**表 4.4:RAG 系统中的架构集成模式**

Pattern Type Use Case Key Charac-teristics Strengths

Trade-offs / Challenges

Single-Pass Early Fusion

Latency-sensitive applications (e.g., real-time assistants)

One-shot retrieval; early fusion; low coordination

Low latency; simple architecture

Limited depth; lower robustness

Multi-Hop Late Fusion Complex reasoning tasks (e.g., legal/medical diagnostics)

Iterative multi-hop retrieval; fusion post-retrieval; deep reasoning

Rich reasoning; higher context fidelity

Higher latency; resource intensive

18

[Source page 19]

Pattern Type Use Case Key Charac-teristics Strengths

Trade-offs / Challenges

Agent-Orchestrated Retrieval

Dynamic goal-driven systems (e.g., agentic planning)

Agent controls retrieval and reasoning; modular components

Flexible; composable; autonomous decision flow

Design complexity; trust assurance needed Hybrid Fusion with Modality-Aware Pipelines

Multimodal RAG (e.g., image+text QA)

Supports multiple modalities; aligns diverse data; fusion via sync

Supports rich multimodal inputs

Modality sync overhead; complex integration

Trust-Calibrated Adaptive Pattern

High-stakes decision systems (e.g., finance, safety-critical domains)

Uses trust metrics; adaptive context weighting; source filtering

High reliability; inter-pretability

Requires sophisti-cated trust modeling

## 4.7 设计意义

该分类法提供了一个结构化框架,用于根据五个关键维度检查 RAG 架构多 样性。分类有助于对设计选择进行系统比较,并识别适合特定应用领域的 架构模式。

该领域向更复杂的知识同化能力的演变反映在从静态、单模态系统到自适 应、多模态架构的进展中。每个维度的选择都会引入特定的权衡,必须根 据计算限制和应用程序要求仔细平衡。

## RAG 的 5 项架构创新

重大的架构创新体现了检索增强一代的发展,解决了基本问题

19

[Source page 20]

规范 RAG 系统的局限性。这些创新还引入了复杂推理、多模式处理和自主 优化的复杂功能。本节研究了从前沿研究中出现并已在业界广泛采用的六 种值得注意的架构范例。

## 5.1 RAG-Fusion:多视角查询处理

RAG-Fusion 是从单一查询检索到多视角信息收集的范式转变,这是通过采 用复杂的查询重写和排名融合方法来实现的[17],[48]。 RAG-Fusion 有效 地解决了单个用户查询经常无法涵盖信息需求的完整范围(特别是对于复 杂的知识密集型任务)的基本限制。

5.1.1管道架构

RAG-Fusion 管道由三个阶段组成:查询多样化、并行检索和倒数排名融合 (RRF)。数学基础基于参数 k = 60 的倒数秩融合,由于跨多个领域的经验证 实,该融合已成为行业标准 [49]。

RRF(d) = �

r∈R

1 k+rankr(d)

其中R表示检索结果集,rankr(d)表示文档d在结果集r中的排名。

## 5.1.1 企业实施

通过将查询重写与语义排名相结合,微软的实现显示出对基线系统的重大 改进[50]。 LangChain的官方RAG-Fusion模板使零配置部署成为可能,其中 包括完整的LangSmith监控集成[51]。

## 5.2 RE-RAG(重排序增强型RAG):通过两阶段检索实现精度

RE-RAG(重新排序增强型 RAG)系统通过集成复杂的两阶段架构,将快 速初始检索与

20

[Source page 21]

细致的交叉编码器重新排名[52],[53]。

5.2.1C ross-Encoder 集成和管道架构 结构

RE-RAG 架构采用两阶段检索模式:双编码器初始检索(top-k=10-50 个文 档),然后是跨编码器精细重新排名(top-n=3-5 个文档)[54]。与需要直 接向量比较的双编码器方法相比,交叉编码器需要对每个查询-文档对进行 完整的变换器推理。该设计在计算效率和精度要求之间取得了平衡。

跨编码器集成在众多实现中产生了显着的改进。 Cohere Rerank 在矢量搜索 和混合搜索配置方面都表现出显着的准确性增强,而 BGE 嵌入与 Cohere R eranker 结合在标准化基准上实现了强大的性能[55]。 Azure AI 搜索展示了 重新排序操作的可管理延迟的显着改进 [56]。

## 5.2.2 高级重排序模型及其对检索性能的影响

重新排序模型的最新进展极大地提高了 RAG 系统的操作可扩展性和检索精 度。当代架构正在逐步利用多语言嵌入、参数高效微调和交叉编码器设计 来增强相关性估计和泛化性。

Cohere 的 Rerank 3.5 就是这种演变的例证,它扩展了对 100 多种语言的支 持,并且与早期版本相比,在检索准确性方面实现了显着提高。这使得它 在全球分布或多语言应用程序中特别有效[57]。该系统的架构结合了增强的 上下文感知和更深层次的语义匹配,从而产生更可靠的证据选择。

同样,NVIDIA 的 NeMo Retriever 通过包含 LoRA 微调的 Mistral-7B 模型的 微服务引入了高吞吐量、GPU 加速的重新排名管道。该系统专为生产环境 开发,优先考虑部署就绪的稳健性、水平可扩展性和低延迟推理,从而支 持具有高吞吐量要求的用例[58]。

21

[Source page 22]

这些最先进的重新排序模型代表了缩小精确、上下文对齐的生成和大规模 检索之间差距的重大进步,特别是在延迟敏感、多语言或实时的实时人工 智能部署中。

## 5.3 分层和多跳 RAG:结构化推理架构

多跳和分层 RAG 架构旨在克服复杂查询的基本限制,这些限制需要结构化 知识集成、长上下文理解和多步骤推理 [59]、[60]。这些系统促进了逐步检 索、分层信息合成和复杂的查询分解。从业者指南强调分解、通道预算和 等级融合以实现可靠的多跳检索[81]。

## 5.3.1 RAPTOR 和树结构检索

RAPTOR(树组织检索的递归抽象处理)代表了分层 RAG 架构的重大进步 ,通过利用递归抽象处理和树组织检索,在 GPT-4 的 QuALITY 基准上实现 了显着的准确性改进 [61]。系统生成的分层树结构通过集群中间摘要从 100 个令牌叶节点延伸到高级概念根节点。

与简单的串联方法相比,该系统在保持相当性能的同时,显着提高了内存 效率。使用递归聚类和汇总来构造树。最初,使用 SBERT 嵌入文档,随后 使用高斯混合模型进行聚类,并通过 BIC 优化来选择聚类数量 [62]。

## 5.3.2 GraphRAG 和基于社区的层次结构

通过 LLM 生成的具有分层社区摘要的知识图,Microsoft 的 GraphRAG 在全 面性和多样性指标方面比朴素的 RAG 实现了卓越的性能 [21]。该系统管理 对于单个 LLM 上下文窗口来说太大的数据集,同时与分层文本摘要方法相 比减少了标记的使用。

22

[Source page 23]

为了大规模存储和查询提取的实体和关系,Neo4j 等平台经常用于图构建和 遍历。 Neo4j 对 Cypher 查询和属性图的固有支持有助于在生成过程中进行 高效的过滤、聚类和上下文感知子图检索,使其成为生产级 GraphRAG 工 作流程的合适后端。

该系统包括自动调整功能,可以从示例内容中自动发现实体类型并编译特 定于域的提示,从而最大限度地减少手动配置的需要[63]。

## 5.4 混合稀疏-密集RAG:最优检索平衡

混合稀疏-密集 RAG 架构通过将 BM25 的词汇准确性与密集向量语义相集 成,不断超越单一方法方法 [64]、[65]。混合方法缓解了互补性缺陷:稀疏 方法擅长精确关键词匹配,而密集方法则有效捕获语义相似性。

## 5.4.1 BGE-M3和统一检索模型

BGE-M3 是一个首要的统一模型,能够检索 100 多种语言的密集、稀疏和多 向量数据,最多 8192 个标记 [66]。该模型架构集成了三种检索范式:用于 语义匹配的密集检索、用于精确术语匹配的稀疏检索以及用于细粒度表示 的多向量检索。

## 5.4.2 倒数秩融合及结果组合

k=60 的倒数排名融合已成为结果组合的行业标准,需要最少的参数调整, 同时在各种分数尺度和分布上有效运行[67]。平台实现表现出取决于系统架 构和优化的性能变化[68]。

## 5.5 图增强和结构化 RAG:关系感知检索

与传统的基于向量的系统相比,图增强和结构化 RAG 架构展示了显着的改 进,使得它们在需要

23

[Source page 24]

深入理解关系和复杂的多跳推理[69],[70]。基于知识图的检索案例研究报 告了通过关系感知上下文构建在多跳问题上的一致收益[84]。

## 5.5.1 Neo4j 作为图增强 RAG 的基础

Neo4j 是一个著名的原生图形数据库,是 GraphRAG 系统的关键基础设施组 件,它既可扩展又具有查询效率。由于它支持属性图结构、基于 Cypher 的 查询和分层遍历,因此它特别适合管理复杂的 LLM 生成的知识图。 Neo4j 有助于语义子图提取、通过高效路径查询进行多跳推理、通过聚类算法进 行社区级摘要,以及与 GraphRAG 管道中的特定领域本体(例如 UMLS 或 法律分类法)的无缝集成。 Neo4j 被 Microsoft GraphRAG 和 MedGraphRAG 等生产级实现采用,以促进实时实体检索、可扩展的域自适应图形增强, 并增强证据可追溯性。

## 5.5.2 微软GraphRAG实现

Microsoft GraphRAG 的创新方法使用大型语言模型自主地从非结构化文本 生成知识图,通过社区发现技术构建实体关系网络 [21]。 2024 年 7 月的开 源版本获得了超过 20,000 名 GitHub 明星,这证明了基于图的方法得到了行 业的大力采用和认可。公开记录的 GraphRAG 规范和项目说明提供了生产 使用的实施指南和示例 [79]–[80]、[83]。

该系统采用三阶段方法:通过带有专门提示的 GPT-4 进行实体提取,通过 共现分析和语义相似性进行关系映射,以及使用用于层次聚类的 Leiden 算 法进行社区识别 [71]。每个社区都会生成多层摘要,以促进本地化的特定实 体查询和总体社区级别评估。

## 5.5.3 MedGraphRAG 特定领域的实现

MedGraphRAG 实现了一个三层架构,将用户文档链接到医学教科书和 UM LS 知识存储,展示了

24

[Source page 25]

在医疗问答基准上表现出色[72]。与替代方法相比,该系统在 RobustQA 基 准测试上显示出显着改进,同时与传统 RAG 实施相比实现了运营效率。

## 5.6 Agentic 和 AutoRAG 架构:自主优化系统

Agentic 和 AutoRAG 架构处于自主 AI 系统的最前沿,将 AI 代理与 RAG 管 道相结合,以促进动态决策、自我优化和多代理协调 [73]、[74]。研究表明 ,复杂的适应能力和自主系统管理比传统的 RAG 方法有了显着的改进。代 理 RAG 的行业入门总结了多代理规划器的常见编排模式和故障模式 [82]。 行业报告对任务分解中常见的代理规划器模式(规划器→检索器→评论家 )和故障模式进行了分类[85]。

## 5.6.1 AutoRAG框架及优化

AutoRAG 框架利用复杂的搜索算法,通过自动管道优化 [22],在潜在 RAG 实现的巨大空间内有效地识别最佳配置。该系统通过系统地评估不同管道 阶段的各种 RAG 配置来实现强大的性能,与传统方法相比,效率显着提高 。

## 5.6.2 自反思系统和元学习 英

复杂的自省能力使自我反思系统能够取得突破性的成果。 Self-RAG 在多个 基准任务上优于包括 ChatGPT 和 Llama2-chat 在内的现有模型,在专业领域 表现出强大的准确性和上下文精度 [24]。模型可以通过利用反射标记来批评 自己的一代,根据置信度评估和质量指标动态地改变自己的行为。

## 5.6.3 多智能体协调模式

多智能体协调模式涉及专门的检索智能体、排名智能体、编排智能体和

25

[Source page 26]

生成器代理来增强系统的整体性能[75]。 LangChain/LangGraph 提供基于图 形的工作流管理 [76],CrewAI 提供基于角色的代理专业化 [77],OpenAI S warm 专注于轻量级多代理编排 [78]。此外,综合框架也加速了行业的采用 。

## 5.7 比较分析和性能基准

RAG 架构在准确性、可扩展性和领域适用性方面表现出显着差异,同时还 需要在操作复杂性和实现要求之间进行权衡。 Graph-Augmented 和 Agentic RAG 模型展示了准确性的显着增强;然而,它们需要额外的计算资源。混 合稀疏-密集方法提供了更经济且可扩展的选择。

**表 5.1:RAG 架构比较**

Architecture Key Innovation Primary Advantage Complexity Implementation Platforms

RAG-Fusion Multi-query processing Comprehensive coverage Moderate LangChain, Microsoft RE-RAG Two-stage retrieval Precision improvement Moderate-High Cohere, NVIDIA NeMo Hierarchical RAG Tree-structured retrieval

Long-context handling High RAPTOR, GraphRAG

Hybrid Sparse-Dense

BM25 + Dense vectors Balanced performance Moderate BGE-M3, Various platforms Graph-Augmented Knowledge graphs Relationship modeling Very High Neo4j, Microsoft GraphRAG Agentic RAG Autonomous agents Adaptive optimization Very High LangGraph, CrewAI, Swarm

**表 5.2:领域适用性分析**

26

[Source page 27]

Architecture Best Use Cases Domain Suitability Scalability Enterprise Readiness

RAG-Fusion General QA, Knowledge Retrieval

Universal High High

RE-RAG Precision-Critical Tasks Legal, Medical, Finance

Medium-High High

Hierarchical RAG Complex Reasoning, Long Documents

Research, Analysis Medium Medium

Hybrid Sparse-Dense

Multi-lingual, Diverse Queries E-commerce, Support Very High Very High

Graph-Augmented Relationship Analysis Scientific, Compliance Medium Medium

Agentic RAG Dynamic Environments Customer Service, Research

Low-Medium Low-Medium

## 5.8 架构演变与权衡

RAG 架构的演变反映了该领域从简单的检索生成管道到能够进行复杂推理 、多模式处理和自主优化的复杂系统的进展。每个架构范例都解决了特定 的限制,同时在复杂性、资源需求和领域适用性方面引入了不同的权衡。 架构的选择主要取决于应用程序需求、可用的计算资源和可接受的实现复 杂性。

当前的研究趋势表明,向结合多种范式的混合方法趋同,特别是图增强功 能与企业规模部署的代理框架的集成。未来的发展可能会集中在评估指标 的标准化和统一框架的开发上,以抽象架构复杂性,同时保持性能优势。

27

[Source page 28]

## 6 评估和基准框架

由于其多组件架构,检索增强生成(RAG)系统的系统评估提出了独特的 挑战,需要对检索质量、生成准确性和系统可信度进行综合评估[93]。现代 RAG 评估结合了利用大型语言模型作为判断的复杂框架,已经超越了传统 的指标,从而促进了对上下文相关性和语义相似性的更细致的评估[94]。由 于 RAG 系统的复杂性,需要使用组件级和端到端评估方法来识别整个检索 生成管道的性能约束和优化机会[95]。操作手册建议将离线基准与在线遥测 (延迟、CTR、偏转率)和人工审核队列结合起来以进行漂移控制[86]。

## 6.1 RAG评估框架对比分析

为了减轻传统指标的限制,当代的 RAG 评估框架应运而生。这些框架提供 自动化评估功能,最大限度地减少人工评估负担,同时保持与人类判断的 高度相关性[96]。通常,这些框架采用复杂的评分机制来评估多维尺度上的 检索相关性、生成可信度和答案质量[97]。 ALCE 等自动长格式评估器通过 目标连贯性和话语层面的忠实度来补充法学硕士评审流程 [26]。

**表 7.1:RAG 评估框架比较**

Framework Primary Focus Automation Level

LLM-based Metrics

Reference-free Capability Enterprise Integration

RAGAS End-to-end RAG High Yes Yes Moderate

LlamaIndexComponent-level High Yes Yes High

TruLens Hallucination detection Medium Yes Yes High

28

[Source page 29]

Framework Primary Focus Automation Level

LLM-based Metrics

Reference-free Capability Enterprise Integration

RAGChecker Fine-grained analysis High Yes No Moderate

DeepEval Comprehensive testing High Yes Partial High

UpTrain Production monitoring High Yes Yes Very High

RAGAS 框架通过使用基于 LLM 的法官来评估响应质量,而不需要真实标 签,从而提供全面的评估功能。这是通过四个核心指标来实现的:忠诚度 、答案相关性、上下文精确度和上下文召回率[98]。 LlamaIndex 广泛的评 估模块促进了对检索和生成组件的详细评估,其中包括正确性、语义相似 性、忠实性、上下文相关性、答案相关性和指南遵守性[99]。

## 6.2 检索质量评估

生成的质量直接受到检索上下文的相关性和完整性的影响,这就是为什么 检索评估是RAG系统评估的基石[100]。除了传统的信息检索措施之外,现 代检索指标还考虑了 RAG 特定的考虑因素,例如上下文利用和片段归属[10 1]。

**表 7.2:检索指标分类**

Metric Cate-gory Metric Name Description

Order Sensi-tivity Implementation Complexity

Correlation with Human Judgment

Traditional IR Precision@kRelevant documents in top-k

No Low Medium

Traditional IR Recall@k Coverage of relevant documents

No Low Medium

29

[Source page 30]

Metric Cate-gory Metric Name Description

Order Sensi-tivity Implementation Complexity

Correlation with Human Judgment

Traditional IR MRR Mean reciprocal rank

Yes Low Medium

Traditional IR nDCG@k Position-weighted relevance

Yes Medium High

RAG-specific Context Preci-sion

Relevant chunks in context

Yes High High

RAG-specific Context Recall Coverage of ground truth

No High Very High

RAG-specific Chunk Attribu-tion

Source attribution accuracy

No Very High Very High

TruLens 框架引入了 RAG Triad 概念,其中包括上下文相关性、接地性和答 案相关性。这个概念提供了跨 RAG 架构每个边界的幻觉检测的全面覆盖[10 2]。上下文相关性评估检索到的片段包含与输入查询相关的信息的程度,而 接地性评估检索到的证据充分证实生成的响应的程度[102]。

## 6.3 生成质量指标

可以评估语义相似性、事实一致性和超出表面级别文本匹配的上下文适当 性的复杂指标对于 RAG 系统中的生成质量评估是必要的[103]。为了对发电 质量进行详尽的评估,当代的评估框架既实施了传统的 NLP 指标,又实施 了复杂的基于 LLM 的法官[104]。

**表 7.3:发电质量指标比较**

30

[Source page 31]

Metric Type Metric Name Evaluation Focus Computational Cost

Human Correla-tion

Reference Require-ment

TraditionalBLEU Score N-gram precision Low Low-Medium Yes

TraditionalROUGE Score N-gram recall Low Medium Yes

Model-based BERTScore Semantic similarity Medium High Yes

LLM-based Faithfulness Claim ver-ification High Very High No

LLM-based Answer Relevancy Query alignment High Very High No

LLM-based Answer Correct-ness

Factual accuracy High Very High Yes

BLEU 分数是一种量化参考文本和生成文本之间 n 元语法精度的指标。分数 范围从 0 到 1,值越高表示对齐越紧密。然而,它遇到了语义理解和词序变 化的挑战[105]。 ROUGE 分数对于评估问答任务的全面性特别有益,因为 它强调以回忆为导向的评估,并集中于生成文本中包含的参考内容的数量[1 06]。

BERTScore 利用 Transformer 模型的上下文嵌入,通过标记表示的余弦相似 度来计算语义相似度。这种方法提供了更细致的评估,比表面指标更符合 人类判断[107]。该指标对于评估会话界面和较短的文本生成任务特别有效 ,因为它通过对齐候选文本和参考文本之间上下文相似的话语来计算精度 、召回率和 F1 度量[108]。

## 6.4 安全可信评估

关于 RAG 系统中的幻觉检测、事实一致性和适当的不确定性管理的关键问 题由

31

[Source page 32]

可信度评价[109]。在企业部署中,不准确的信息可能会产生重大影响,这 些指标变得不可或缺[110]。

**表 7.4:可信度指标实施**

Metric Assessment Method

Accuracy vs Human Detection Capability

Implementation Diffi-culty Production Readiness

Groundedness LLM-based verifica-tion

85-92% Factual inconsistency Medium High

Citation Accuracy Automated attribu-tion

80-90% Source mis-attribution High Medium

Hallucination Rate Multi-method detection

75-88% False information Very High Medium

Context Adher-ence

Entailment checking 78-85% Context deviation Medium High

CompletenessCoverage assessment 70-82% Information gaps High Medium

RAGChecker 提供了一套全面的指标,包括整体性能指标(精确度、召回率 、F1)、检索器特定指标(声明召回率、上下文精度)和生成器特定指标 (上下文利用率、噪声敏感性、幻觉、自我知识、忠实度)[95],这些指标 通过声明级蕴含检查进行评估。该框架通过促进检索和生成组件的综合诊 断,促进 RAG 系统性能的有针对性的增强[95]。

## 6.5 传统与现代评估方法

RAG 评估方法的根本转变表现为从传统 NLP 指标到复杂的基于 LLM 的评 估的转变 [103]。现代方法表现出与人类判断和语义理解的优异相关性,而 传统指标则提供计算效率和可解释性[104]。

32

[Source page 33]

**表 7.5:传统与现代评估比较**

Evaluation Aspect Traditional Metrics Modern LLM-based Hybrid Approaches

Semantic Understanding Limited Excellent Good

Computational Cost Very Low High Medium

Human Correlation Low-Medium Very High High Reference Requirement Always Optional Flexible

Interpretability High Medium High Scalability Excellent Limited Good Domain Adaptation Poor Excellent Good

Real-time Capability Excellent Poor Good

现代评估框架越来越多地采用混合方法,将法学硕士法官的语义复杂性与 传统指标的有效性结合起来[104]。这种组合允许进行可扩展的评估,同时 保持与人工评估的高度相关性,这对于需要实时性能监控的生产 RAG 系统 尤其重要[101]。

## 6.6 基准数据集和标准

标准化基准测试可以对 RAG 系统进行客观比较,并为跨各种领域和任务类 型的性能评估提供行业参考点 [93]。当代基准测试计划的主要目标是开发详 尽的评估套件,跨多个维度评估 RAG 性能[94]。

**表 7.6:RAG 基准测试数据集**

Dataset Domain Question Types Size Evaluation Focus Complexity Level

HotpotQA Wikipedia Multi-hop reasoning 113k Reasoning capability High

33

[Source page 34]

Dataset Domain Question Types Size Evaluation Focus Complexity Level

MS MARCO Web search Factoid queries 1M+ Passage retrieval Medium

Natural Questions Wikipedia Real user queries 307k Real-world scenarios Medium

FEVER Wikipedia Fact verification 185k Factual accuracy Medium

RGB Benchmark Multi-domain Capability testing Variable Core RAG abilities High

OmniEval Financial Domain-specific Custom Vertical applications Very High

HotpotQA 提供 113,000 个基于维基百科的问答对,需要多文档推理。这些 对包括句子级支持事实和比较问题,用于评估系统从多个来源提取和比较 相关信息的能力[100]。该数据集对于评估复杂的 RAG 架构特别有价值,由 于其多跳推理要求,这些架构能够进行复杂的信息合成[100]。

## 6.7 企业评价平台

企业级评估平台提供了用于生产环境中 RAG 系统评估、监控和优化的综合 基础设施 [101]。这些平台通常提供实时监控功能、自动评估管道以及与现 有开发工作流程的集成[110]。供应商文档详细介绍了企业 RAG 中监控、评 估和治理的参考集成[91]–[92]。

**表 7.7:企业 RAG 评估平台**

Platform Automation Level Real-time Monitoring Custom Metrics Integration Capability Deployment Options

Galileo AI Very High Yes Yes Extensive Cloud/On-premise LangSmith High Yes Yes Good Cloud

34

[Source page 35]

Platform Automation Level Real-time Monitoring Custom Metrics Integration Capability Deployment Options

TruLens Medium Yes Limited Good Open source UpTrain High Yes Yes Good Open source DeepEval High Limited Yes Moderate Open source Weights & Biases High Yes Yes Extensive Cloud/On-premise

Galileo AI 使用专有指标对 RAG 进行全面评估,例如块归因(准确度为 86 %,比 GPT-3.5-Turbo 基线准确 1.36 倍)、块利用率(准确度为 74%,提高 1.69 倍)、上下文依从性(准确度为 74%,提高 1.65 倍)和完整性评估( 准确度为 80%,提高 1.61 倍)[101]。该平台支持实时生产监控和离线评估 ,并提供用于调试 RAG 工作流程的可视化跟踪功能[110]。

## 6.8 未来方向和最佳实践 s

RAG 评估不断发展,以纳入更复杂的评估方法,更准确地反映人类与人工 智能交互的复杂性和特定领域的要求 [94]。有几个新兴趋势,例如针对特定 用例和领域定制的自适应指标、连续评估管道和自动测试用例生成[93]。

**表 7.8:RAG 评估最佳实践**

Practice Category Recommendation Implementation Priority Impact Level

Resource Require-ment

Multi-dimensional Assessment

Combine retrieval, generation, and trustworthiness metrics

Critical Very High Medium

35

[Source page 36]

Practice Category Recommendation Implementation Priority Impact Level

Resource Require-ment

Automated Pipeline Implement continuous evaluation workflows High High High

Human-in-the-loop Integrate expert validation for critical applications

Critical Very High Very High

Domain-specific Metrics

Develop specialized evaluation criteria Medium Medium Medium

Real-time Monitoring Deploy production evaluation systems High High High

Benchmark Standardiza-tion

Adopt industry-standard datasets

Medium Medium Low

RAG 的评估必须通过平衡评估质量与自动化效率来实现有效。这可以通过 利用传统的基准性能指标和先进的基于法学硕士的语义评估法官来实现[103 ]。为了保证在各种部署场景中保持一致的系统性能,组织应该建立详尽的 评估框架,以促进实时生产监控和离线开发优化[110][111]。

## 7 工程模式和反模式

通过在各种企业环境中的广泛生产部署,检索增强生成(RAG)系统已发 展成为成熟的工程学科[112]。这种演变揭示了提高系统可靠性、性能和可 维护性的关键设计模式,同时也揭示了系统性破坏其功效的反模式[113]。 工程团队必须理解这些模式和反模式,以便创建在生产环境中可靠、可扩 展且值得信赖的 RAG 架构[114]。

RAG 系统的多组件架构是其复杂性的根源,如检索机制、知识库和生成模 型。

36

[Source page 37]

EL 必须协同运作,以提供与上下文相关的、精确的响应 [115]。现实世界的 部署催生了工程最佳实践的发展,为团队开发生产就绪系统提供系统指导[1 16]。相比之下,组织在 RAG 实施过程中反复面临系统工程错误,这些错误 以常见的故障模式和反模式为代表[117]。

## 7.1 设计最佳实践:基础工程模式

成功的 RAG 实施遵循既定的工程模式,解决运营监控、系统弹性、检索质 量和文档处理方面的基本挑战[118]。这些模式代表了 RAG 系统工程中当前 的最佳实践,这些模式已经在多个生产环境中得到了验证[119]。关于选择 RAG 选项的云指南强调了向量搜索、混合检索和重新排名服务之间的权衡 [ 88]。企业指南强调治理护栏、PII 过滤、引文检查和提示/响应策略,以及 检索可靠性测试 [87]。

## 7.1.1 文档处理和分块策略

分块策略对于响应的准确性和检索的质量至关重要,这是任何成功的 RAG 系统的基础[120]。根据用例、文档格式和性能要求,各种分块方法提供了 明显的优势[121]。

**表 8.1:文档分块策略比较**

Strategy

Context Preserva-tion Implementation Complexity Computational Overhead Best Use Cases

Fixed-size Chunking Moderate Low Low Simple documents, FAQ systems Overlapping Chunking High Medium Medium Technical documentation, legal texts

37

[Source page 38]

Strategy

Context Preserva-tion Implementation Complexity Computational Overhead Best Use Cases

Semantic Windowing Very High High High Research papers, complex narratives Topic-based Segmenta-tion

High High Medium Multi-topic documents, news articles Hierarchical Chunking Very High Very High High Structured documents, manuals

重要的边界问题(其中关键信息分散在多个文档部分)可以通过重叠分块 策略来解决[122]。语义窗口技术通过生成基于语义边界而不是定义的字符 计数的片段来改进上下文保留[123]。这些复杂的方法需要在计算效率和检 索覆盖率之间取得细致的平衡[124]。

## 7.1.2 检索质量和置信机制

在生产 RAG 系统中实施复杂的置信阈值和质量屏障,以防止低质量检索对 生成过程的污染 [125]。当无法获得高质量信息时,这些机制有助于适当的 弃权行为和优雅的降级[126]。

**表 8.2:检索质量机制比较**

Mechanism Accuracy Improvement Hallucination Reduction Implementation Effort Scalability

Single Confidence Threshold

Moderate Moderate Low High

Multi-signal Scoring High High Medium Medium

38

[Source page 39]

Mechanism Accuracy Improvement Hallucination Reduction Implementation Effort Scalability

Ensemble Retrieval Very High Very High High Medium

Adaptive Thresholding High High High High

Context-aware Filtering Very High High Very High Low

除了简单的相似性评分之外,多信号置信度评分还包括各种质量指标,例 如源可信度、时间相关性和上下文对齐[127]。为了增强鲁棒性并减轻单个 组件故障的影响,集成检索方法集成了多种检索策略[128]。

## 7.1.3 指数管理和新鲜度策略

在生产 RAG 系统中,保持索引新鲜度是一个关键挑战,因为答案的质量和 用户的信任很大程度上受到过时信息的影响 [129]。各种更新策略在信息流 通性、系统可用性和计算成本之间提供了不同的权衡[130]。

**表 8.3:指数新鲜度策略分析**

Update Strategy Freshness Level System Availability Resource Utilization Scalability

Full Reindex Excellent Moderate Very High Poor Delta Updates Good Excellent Low Excellent Hierarchical Updates Good High Medium Good

Content-aware Updates Very Good High Low Good

Hybrid Approaches Excellent High Medium Very Good

虽然分层方法根据内容重要性和访问模式确定更新的优先级,但增量更新 机制通过仅处理更改的内容来最小化计算开销[131]。内容感知

39

[Source page 40]

策略根据信息的波动性和用户访问模式动态修改更新频率[132]。

## 7.2 反模式:常见故障模式和缓解策略

RAG 系统展示了反复出现的故障模式,对用户信心、可靠性和性能产生重 大影响[133]。通过理解这些反模式,可以主动预防和早期检测系统退化[13 4]。

## 7.2.1 检索失败模式

RAG 系统性能下降的最普遍原因是检索失败,这在检索管道的不同阶段以 多种方式表现出来[135]。这些缺陷可能会在查询处理、文档匹配或结果排 名阶段显现出来[136]。

**表 8.4:检索失败模式分类**

Failure Mode Frequency Impact Severity Detection Difficulty Mitigation Complexity

Missing Content High High Low Medium Poor Ranking Very High Medium Medium Medium

Context Overflow Medium High Low Low

Query Misinter-pretation Medium High High High

Index Staleness High Medium Low Medium

丢失内容失败是检索机制无法定位知识库中存在的相关信息的情况[137]。 当相关文档被检索但优先级不正确时,排名问题很明显,导致生成的上下 文不理想[138]。

## 7.2.2 生成质量反模式

检索阶段通常是发电质量问题的根源,但它们也可能是由于及时的工程缺 陷、上下文管理人员的不当造成的。

40

[Source page 41]

管理失败或模型限制[121]。用户体验和系统的可信度直接受到这些反模式 的影响[122]。

**表 8.5:生成反模式影响分析**

Anti-Pattern Root Cause User Impact Business Risk Prevention Strategy

Hallucination Insufficient context High High Confidence thresholds Inconsistent Responses Variable retrieval quality Medium Medium Response caching Context Truncation Poor chunk management High Medium Intelligent summarization Format Violations Inadequate prompt engineering

Low Low Template validation

Irrelevant Answers Query-document mismatch High High Relevance scoring

最严重的反模式之一是幻觉,当生成模型由于上下文不足或误导性而生成 看似合理但实际上不准确的信息时,就会发生幻觉[123]。当检索到的信息 超出模型上下文窗口时,会发生上下文截断失败,导致响应不完整或扭曲[1 24]。

## 7.3 可扩展 RAG 系统的架构模式

运营效率、可维护性和可扩展性需要在生产 RAG 系统中精心设计架构[125] 。根据组织约束、团队能力和部署要求,各种架构模式提供了独特的优势[1 26]。

## 7.3.1 组件架构模式

当代 RAG 系统通过实施各种架构模式来解决可扩展性和可维护性挑战[127] 。这些模式对开发速度、系统复杂性和运营开销有影响[128]。

41

[Source page 42]

Architecture Pattern Scalability Maintainability Operational Complexity Development Speed

Monolithic RAG Low Low Low High

Microservices RAG Very High High High Medium

Event-driven RAG High Medium Medium Medium

Serverless RAG High High Low High

Hybrid Architecture Very High Very High Very High Low

微服务架构支持异构技术平台和部署策略,从而实现检索、索引和生成组 件的独立扩展[129]。事件驱动模式通过促进异步处理和增强流量激增的管 理来增强系统弹性[112]。

## 7.3.2 部署和编排策略

RAG 系统的部署需要对众多组件进行细致的协调,每个组件都有不同的扩 展特征和资源需求[113]。有效的编排策略是那些在操作复杂性、成本和性 能之间保持平衡的策略[114]。

**表 8.7:部署策略权衡**

Deployment Strategy Resource Efficiency Scaling Flexibility Fault Tolerance Management Overhead

Single-node Deployment Low Low Low Low

Container Orchestration High Very High High Medium

Serverless Components Very High Very High Very High Low

Hybrid Cloud High Very High Very High Very High

42

[Source page 43]

Deployment Strategy Resource Efficiency Scaling Flexibility Fault Tolerance Management Overhead

Edge Distribution Medium High Medium High

Kubernetes 和其他容器编排平台提供了先进的自动扩展功能,这些功能由 R AG 特定的指标确定,包括检索延迟和查询复杂性 [115]。无服务器部署为 可变工作负载提供卓越的成本效益;然而,它们可能会引入冷启动延迟[116 ]。

团队具备必要的工程模式和反模式知识,可以构建在生产环境中持续运行 的可扩展、有弹性的 RAG 系统。在整个系统的生命周期中,要想成功就必 须密切关注操作考虑因素和技术实施细节。

## 8 RAG 中的信任、协调和安全

在企业环境中部署检索增强生成(RAG)系统在信任、对齐和安全方面提 出了复杂的挑战,超出了传统语言模型的关注点[140]。需要全面的框架来 保证系统可靠性和用户安全,因为 RAG 架构生成复杂的信任表面,整合检 索到的信息、源可信度和生成质量[141]。最近的研究表明,即使是最安全 的语言模型,RAG 的使用也会显着增加风险,因为外部知识源会引入新的 攻击向量和故障模式 [142]。

RAG 系统在医疗保健、金融和法律服务等高风险领域的部署凸显了对 RAG 系统信任的至关重要性,这些领域的系统故障可能导致重大损害、责任或 违反监管规定[143]。 RAG 系统中的信任问题本质上与独立法学硕士中的信 任问题不同,因为它们在整个检索管道、知识库完整性和引文归因过程中 引入了额外的故障模式[144]。

为了全面了解检索、增强生成(RAG)系统固有的系统性风险,我们开发 了多层信任漏洞图,如图 9.1 所示。

43

[Source page 44]

这张图描绘了整个架构框架中失败的主要来源。法学硕士中的传统信任问 题主要集中在生成者的幻觉和偏见上。然而,RAG 系统结合了额外的信任 维度,包括上游的检索器和知识库,以及下游的引用和归因方法。

知识库层很容易受到数据中毒、知识过时或缺失以及结构管理偏差的影响 ,如图 9.1 所示。检索器层可能容易受到利用排名算法或加剧源偏差的恶意 查询的影响。尽管增强上下文有好处,但生成器很容易产生幻觉,特别是 在出现标记截断或无意义输入时。归根结底,引文层引入了与来源扭曲相 关的风险,其中据称可信的回复可能会错误地与无法验证或恶意的来源相 关联。

**图 9.1:检索、增强生成系统中的信任漏洞图。**

![图 9.1](articles/a49/images/a49-002.png)

## 8.1 RAG 管道中的对齐挑战

由于其多组件架构,RAG 系统引入的对齐挑战本质上与单片语言模型中遇 到的挑战不同[145]。检索机制、知识库管理、信息合成和生成过程之间复 杂的相互作用是这些挑战的根源[146]。

44

[Source page 45]

推理错位的分类 RAG 系统很容易受到推理错位的影响,当模型的推理轨迹 偏离检索建立的证据约束时就会发生这种情况[147]。这种现象可以系统地 分解为三个相互依赖的阶段:相关性评估、查询证据映射和证据整合合成[1 47]。

**表 9.1:RAG 推理错位阶段**

Phase Description Common Failures Impact Level

Relevance Assessment Failure to prioritize semantically relevant evidence

Off-topic document selection

Medium

Query-Evidence Mapping Misalignment in connecting queries to evidence

Weak causal connections High

Evidence-Integrated Synthesis

Logical inconsistencies in combining evidence Contradictory conclusions Critical

信任漏洞矩阵

RAG 系统生成大量信任面,这些信任面可能会受到各种攻击媒介的损害[14 8]。漏洞景观包含四个关键层:引用归因准确性、生成保真度、检索机制安 全性和知识库完整性[149]。

**表 9.2:RAG 信任面分析**

Trust Surface Primary Vulnerabilities

Attack Complex-ity Detection Difficulty Business Impact

Knowledge Base Data poisoning, bias injection Medium High Critical

Retrieval System Prompt injection, similarity manipulation

Low Medium High

Generation Layer Hallucination, context ignoring Low Low High

45

[Source page 46]

Trust Surface Primary Vulnerabilities

Attack Complex-ity Detection Difficulty Business Impact

Citation Attribution Source manipulation, false attribution High Very High Critical

## 8.2 关键漏洞点和攻击向量

研究表明,RAG 系统容易受到各种类型的攻击,攻击者有能力在数据摄取 期间甚至在数据摄取之前引入恶意内容[150]。 BadRAG 框架表明,仅注入 10 个恶意通道即可获得很高的攻击成功率,同时仍然难以检测[143]。

## 8.2.1 语料库操纵和数据中毒

数据中毒是 RAG 系统中最严重的漏洞之一,因为当恶意行为者将有害或误 导性信息注入外部知识库时就会发生数据中毒[151][152]。 Phantom 框架采 用了专门为利用 RAG 漏洞而设计的两阶段恶意通道优化,是攻击者可以使 用的复杂技术之一[153]。

**表 9.3:RAG 攻击向量分类**

Attack Type Mechanism Stealth Level Success Rate Mitigation Complexity

Corpus Poisoning Malicious document injection

High High Complex

Prompt Injection Query manipulation Medium Medium Moderate

Citation Manipulation Source attribution fraud Very High High Very Complex

Context Confusion Contradictory information Medium Medium Moderate

Bias Amplification Systematic preference skewing High High Complex

46

[Source page 47]

特定行业的风险评估

各行业都遭受不同程度的 RAG 相关危害,这是由其监管义务和数据敏感性 决定的[154]。

**表 9.4:行业风险状况比较**

Industry Primary Risk Categories Regulatory Framework Audit Re-quirements

Risk Toler-ance

Healthcare Privacy violations, bias in diagnoses HIPAA, FDA Continuous Very Low Financial Services Market manipulation, algorithmic bias SEC, FINRA Quarterly Low

Legal Citation fraud, precedent misrepresentation

Professional codes Ongoing Very Low

Government Information warfare, decision manipulation Security standards Continuous Minimal

Education Misinformation, academic bias FERPA, COPPA Annual Medium

## 8.3 综合缓解策略

要建立可靠的 RAG 系统,需要采取深思熟虑的多方面缓解策略来解决整个 信息生命周期中的漏洞[155]。除了保护消费者之外,组织还可以通过遵守 GDPR、CCPA 和 SOC 2 等框架来免受法律和声誉风险[155]。

技术防御机制

RAG系统的安全性和可信性可以通过实施众多技术策略来提高[156]。 Trust RAG 框架通过采用结合自我评估和 K 均值聚类的两阶段防御机制,显着增 强了系统可靠性[157][158]。

**表 9.5:RAG 防御策略比较 n**

47

[Source page 48]

Defense Strategy Technical Approach Implementation Effort Effectiveness Maintenance Overhead

Input Validation Query sanitization and filtering Low Moderate Low

TrustRAG Framework Semantic chunking and citation enhancement

High High Medium

Content Filtering Multi-layered security screening Medium High Medium

Human-in-the-Loop Expert verification and feedback Very High Very High High

Multi-Modal Defense

Combined technical and procedural controls

Very High Highest High

人在环集成

人类监督是人工智能系统的重要安全网,因为自动化系统无法完全复制人 类对复杂或高风险信息评估的判断[159]。人在环方法在机器效率和人类洞 察力之间建立了持续的伙伴关系[159]。

**表 9.6:HITL 实施模型**

HITL Model Scope Response Time Accuracy Improvement Scalability

Continuous Review All outputs Real-time Highest Limited

Threshold-Based Low-confidence outputs Near real-time High Moderate

Sampling Review Statistical sampling Periodic Moderate High

Expert Validation Critical decisions only Variable Highest Limited

Feedback Loop Iterative improvement Ongoing Progressive High

48

[Source page 49]

## 8.4 RAG 特定的红队和安全测试

RAG 系统的复合架构需要超越传统语言模型测试的专业红队方法 [160]。为 了在漏洞被利用之前主动识别漏洞,红队需要模拟对抗性攻击[161]。

红队实施框架

一个全面的红队计划应该包含系统的测试协议,以解决知识库的安全性、 检索的完整性和生成的稳健性[162]。医疗保健实施说明了专业红队的重要 性,其中涉及专家团队使用结构化提示集进行系统评估[150]。

**表 9.7:红队方法比较**

Testing Approach Knowledge Required Testing Depth Resource Requirements Discovery Rate

White-Box Testing Full system access Complete High Highest

Black-Box Testing No internal knowledge Surface-level Medium Moderate

Gray-Box Testing Partial system knowledge Targeted Medium High

Adversarial Simulation Attack pattern knowledge Scenario-based High High

Continuous Testing Ongoing system monitoring Dynamic Very High Progressive

攻击模拟类别

为了保证广泛的覆盖范围,红队应该包含多种攻击类别[163]:

**表 9.8:红队攻击模拟框架**

49

[Source page 50]

Attack Category Simulation Method Detection Challenge Business Impact Countermeasure Priority

Data Poisoning Malicious content injection

High Critical Maximum

Prompt Injection Query manipulation testing

Medium High High

Social Engineering Human factor exploitation Variable High High

Technical Exploitation System vulnerability testing

Low Medium Medium

Bias Exploitation Systematic preference testing

High High High

## 8.5 监管合规和治理框架

为了保证法律合规性、降低风险并维护道德标准,在受监管行业中实施 RA G 系统需要全面的治理框架。 [164][165]。 NIST 人工智能风险管理框架强 调培育风险意识组织文化的重要性[166][167]。

特定行业的合规要求

RAG 系统的实施给各个部门带来了独特的监管挑战[168]。

**表 9.9:按行业划分的监管合规框架**

Sector Primary Regulations Key Requirements Compliance Mechanisms Enforcement Level

HealthcareHIPAA, FDA, WHO Guidelines Privacy protection, safety validation

Audit trails, encryption Strict

Financial SEC, FINRA, Basel III Algorithmic transparency, fair lending

Real-time monitoring Strict

50

[Source page 51]

Sector Primary Regulations Key Requirements Compliance Mechanisms Enforcement Level

Legal Professional responsibility codes

Client confidentiality, competence

Ethics review, supervision

Strict

Government FISMA, FedRAMP, security standards

Continuous monitoring, security controls

Ongoing assessment Maximum

EducationFERPA, COPPA Student privacy, age-appropriate content

Annual review Moderate

治理实施成熟度模式 我

组织可以采用结构化成熟度模型[169]来评估和增强其 RAG 治理能力。

**表 9.10:RAG 治理成熟度评估**

Maturity Level Governance Characteristics Risk Man-agement

Monitoring Capabili-ties Compliance Status

Level 1: Basic Ad-hoc policies, reactive approach Incident-driven Manual oversight Non-compliant Level 2: Managed Documented procedures, risk awareness

Structured response Basic automation Partially compliant

Level 3: Defined Standardized processes, proactive measures

Comprehensive mitigation Systematic monitoring Mostly compliant

Level 4: Measured Quantified governance, predictive analytics

Data-driven decisions Real-time dashboards Fully compliant

Level 5: Optimiz-ing

Continuous improvement, adaptive management

Autonomous optimization AI-driven insights Exceeds compli-ance

51

[Source page 52]

## 8.6 评估与持续改进

为了保证RAG系统的持续可信性,有必要使用详尽的框架进行系统评估[170 ]。 RAGAS 评估系统提供了用于评估上下文精确度、忠实度、答案相关性 和上下文回忆的结构化指标[171][172]。

偏差检测和缓解

RAG 系统可能会无意中传播与敏感人口统计属性相关的偏见,需要系统评 估和缓解策略[173]。多种偏见缓解方法已被证明是有效的,包括思想链推 理、反事实过滤和多数投票聚合[173]。最近的概述提出了针对 RAG 的偏差 识别和缓解的系统化流程 [174]。

**表 9.11:偏差缓解策略及其性能影响**

Mitigation Approach Technical Method Implementation Complexity

Bias Reduc-tion Performance Impact

Chain-of-Thought Step-by-step reasoning prompts

Low Moderate Minimal

Counterfactual Filtering Cross-demographic validation

Medium High Low

Adversarial Prompting Identity-aware prompt design Medium Moderate Low

Majority Vote Aggregation

Multi-variant output combination

High Highest Medium

Demographic Parity Balanced representation enforcement

High High Medium

这种 RAG 信任、一致性和安全性的综合方法为组织提供了部署合规、

52

[Source page 53]

在各种企业环境中提供安全、可靠的 RAG 系统,同时坚持高标准的监管遵 守和可信度。

## 9 前沿挑战和未来方向

检索、增强生成(RAG)系统的快速发展已经达到了一个关键的拐点,传 统架构正在接近其理论和实践局限性。这需要在系统设计、培训方法和操 作范式方面取得根本性进步[175][176][177]。众多技术趋势的融合,例如可 微分编程的进步、人类反馈的强化学习、多智能体系统、多模态处理和自 我监督学习,为 RAG 系统的发展提供了前所未有的机会[178][179][180]。 行业路线图强调了跨垂直领域的检索增强系统的快速运营[203]。

## 9.1 端到端可微分 RAG 训练:统一优化框架

当前训练检索和生成组件的范例独立地导致了根本性的优化失调,限制了 系统的整体性能[175][176]。端到端的可微训练是一种变革性方法,有可能 通过统一的基于梯度的学习促进所有系统组件的联合优化,从而彻底改变 R AG 系统的有效性和一致性[175][176]。

## 9.1.1 数学框架和理论基础

端到端 RAG 训练的主要障碍是在使离散检索操作可微分的同时保持计算效 率[176]。与传统的两阶段方法相比,最近的研究表明,可微检索可以通过 使用软注意机制来实现检索和生成对齐方面的实质性增强[176][181]。统一 的目标函数通过可学习的超参数集成了检索精度、生成质量和特定于任务 的性能指标,而不是手动优化[175]。

53

[Source page 54]

## 9.1.2 创新研究与实施成果

可区分数据奖励(DDR)方法是最复杂的端到端 RAG 优化方法,允许通过 基于推出的训练在整个系统中传播奖励[175]。该方法通过采用直接偏好优 化(DPO)来调整各种 RAG 模块之间的数据偏好,从而实现了对监督微调 方法的实质性增强[175]。实验结果表明,DDR 优于传统方法,特别是对于 更依赖检索知识的较小规模的语言模型[175]。

随机 RAG 方法通过将检索重新设计为随机采样过程,在端到端优化方面带 来了另一场革命[176]。该公式利用直通 Gumbel、top-k 采样来生成可微的 近似值,从而增强了评估的七个数据集中的六个数据集的最新结果[176]。

## 9.2 RLHF 用于检索、生成器协同进化:人工引导优化

加强将人类反馈学习(RLHF)应用于 RAG 系统可以根据人类偏好和专业 知识促进检索和生成组件的复杂共同进化[178][182][183]。该方法在 RAG 系统与人类价值观、专业标准和特定领域要求保持一致方面面临着最重大 的障碍[178][184]。

## 9.2.1 RAG 系统的高级 RLHF 架构

同时评估检索质量和生成适当性的复杂奖励模型对于 RAG 中的 RLHF 是必 要的 [178][184]。 RAG,奖励框架引入了详尽的质量评估指标,旨在促进可 靠、高效、全面且无幻觉的 RAG 系统的开发[178][184]。该框架建立了四个 关键指标来评估生成质量,并创建了利用多种语言模型在各种 RAG 场景中 生成输出的自动注释算法[178]。

54

[Source page 55]

## 9.2.2 宪政人工智能融合

宪法人工智能是知识密集型任务最复杂的 RLHF 实现,因为它包括全面的 自我监控和纠正机制 [185][186]。这些系统通过学习信息检索和合成的构成 原则,显着提高了事实准确性并减少了有害内容的生成[185][186]。宪法原 则与 RAG 系统的整合促进了更加道德和可靠的信息合成[185]。

## 9.3 多智能体RAG规划的协作智能框架

多智能体 RAG 系统体现了从整体架构到协作框架的范式转变,其中专门的 智能体协作完成复杂的知识密集型任务[179][187][188]。该方法提供了超越 单代理系统限制的高级推理、规划和执行能力[189][190]。

## 9.3.1 代理专业化和协调的架构

MA-RAG 框架说明了多智能体系统如何解决复杂的信息搜索任务中出现的 固有歧义和推理挑战[187]。该框架协调专门的代理,例如规划器、步骤定 义器、提取器和 QA 代理,以使用任务感知推理来解决 RAG 管道的每个阶 段[187]。与基线 RAG 系统相比,分层多智能体方法在问题分类和答案准确 性方面获得了显着增强[190]。

## 9.3.2 革命性的多代理实现

Orchestrator-Worker 模式在 Anthropic 的多智能体研究系统中实现,其中一 个主智能体监督整个过程并将其委托给并行运行的专门子智能体 [189]。该 架构采用多步骤搜索过程,动态识别相关信息,适应新发现,并分析结果 以产生高质量的响应[189]。多个专业代理之间的协作方法有助于管理广泛 的数据源,

55

[Source page 56]

例如关系数据库、文档存储库和图数据库[188]。

## 9.4 具有流内存的多模态 RAG:超越文本处理

流式内存架构与多模态处理能力的结合是朝着更加类似于人类的信息处理 和推理的根本性演变[180][191][192]。这些系统保留时间一致性和自适应内 存管理,同时将文本、图像、音频、视频和结构化数据集成到统一的表示 中[180][192]。

## 9.4.1 统一的多模态表示

先进的多模态 RAG 系统采用三种主要方法:统一嵌入空间、文本基础模态 以及具有重新排序的离散数据存储[180][192]。统一嵌入方法采用 CLIP 等 模型在同一向量空间中对文本和图像进行编码,从而实现具有基本不变的 多模态功能的纯文本 RAG 基础设施[180][191]。使用视觉和语言模型,基础 方法简化了下游处理,同时通过将非文本模态转换为文本描述来保留丰富 的语义信息[193][192]。

## 9.4.2 跨模态处理的创新

ACE 是一种突破性的生成式跨模态检索方法,它集成了 K-Means 和 RQ-VA E 算法来生成粗略和精细的标记,用作多模态数据的标识符。该方法在跨模 态检索方面大大超越了基于嵌入的双塔架构,实现了最先进的性能[194]。 从粗到细1特征融合策略有效地将候选标识符与跨多种模式的自然语言查询 对齐[194]。

1“Coarse-to-fine” refers to a hierarchical fusion process that first aligns coarse semantic prototypes, then refines them into fine-grained representations for precise multimodal matching.

56

[Source page 57]

## 9.5 自评估 RAG 系统和内部事实检查模块

自主、可靠和值得信赖的人工智能系统的进步表现为具有事实核查能力的 自我评估 RAG 系统的发展[195][196][197]。这些架构配备了先进的自我监 控、错误检测和纠正机制,有助于质量的持续发展和风险的缓解[195][198] 。

## 9.5.1 自我评估的架构和机制

Self RAG 框架引入了一种新颖的方法,该方法通过自我反思来训练语言模 型来检索、生成和批判[195][196][197]。该系统利用反射标记来允许模型评 估检索到的段落的相关性,确定检索的必要性,并评估其自己一代的事实 准确性[195][196]。该框架能够通过实现可定制并受反射令牌概率影响的解 码算法来适应各种下游应用程序[196][197]。

## 9.5.2 自我评价的革命性实施

与传统的 RAG 方法和最先进的语言模型相比,Self,RAG 在各种任务中表现 出显着的性能增强[195][196][197]。该系统允许从业者定制模型行为以满足 他们特定的细粒度偏好,例如优先考虑流畅性以实现更灵活的生成或强调 证据支持以提高引用精度[195][197]。采用大型语言模型的自动事实核查研 究强调了在验证过程中收集外部证据的重要性,并证明上下文信息可显着 提高准确性[198]。

## 9.6 融合与集成:迈向统一的下一代RAG

上述前沿挑战正在逐步融入统一架构,将众多先进功能融入到连贯、强大 的系统中[199][177][200]。这种融合标志着真正的下一代 RAG 系统的出现 ,超越了当前的限制,并为人工智能应用提供了新的机遇 [201][200]。

57

[Source page 58]

## 9.6.1 统一架构设计原则

下一代系统中实现了复杂的模块化架构,这有利于先进功能的灵活集成, 同时保持系统的一致性和性能[177][202]。这种方法以 Patchwork 框架为例 ,它提供了一个全面的端到端 RAG 服务框架,通过利用分布式推理优化和 灵活的规范接口来解决效率约束[177]。这些系统实现了显着的性能增强, 吞吐量提高了 48% 以上,服务水平目标违规减少了 24% [177]。

## 9.6.2 自主RAG系统的出现

自我评估、RLHF 和可微分训练的融合使自主系统能够通过反馈和经验永久 增强其能力 [200]。未来的 RAG 系统正在朝着超越基本文本检索的多模态 、实时和自主知识的集成方向发展[200]。这些复杂的系统将集成各种人工 智能技术,例如强化学习、实时检索、微调领域适应和预训练知识,以开 发主动学习和推理的人工智能[200]。

**表 10.1:推进 RAG:研究里程碑和部署轨迹**

Research Area Key Innovation

Leading Research Groups

Key Technical Break-through

Commercial Readi-ness

Primary Applica-tions

End-to-End Differ-entiable RAG

Joint opti-mization of retrieval and generation through unified gradient flow

Tsinghua University, Carnegie Mellon University, Northeast-ern University

Differentiable Data Rewards (DDR) method for end-to-end optimiza-tion

2025-2026 Knowledge-intensive QA, Scientific research, Enterprise intelligence

58

[Source page 59]

Research Area Key Innovation

Leading Research Groups

Key Technical Break-through

Commercial Readi-ness

Primary Applica-tions

RLHF for RAG Systems

Human feedback integration for preference alignment in RAG compo-nents

Anthropic, OpenAI, Various academic institutions

Constitutional AI with reward modeling for RAG alignment

2024-2025 Conversational AI, Content generation, Legal research systems

Multi-Agent RAG Plan-ning

Collaborative intelligence through specialized agent coor-dination

Dartmouth College, Stanford AI Laboratory, MIT AI Laboratory

Hierarchical multi-agent coordina-tion with specialized reasoning

2025-2027 Complex reasoning, Enterprise knowledge manage-ment, Scientific discovery Multimodal RAG Integra-tion

Cross-modal informa-tion processing with streaming memory

NVIDIA, Microsoft, Google Research

Unified cross-modal embed-dings with real-time processing

2026-2028 Autonomous systems, Healthcare diagnostics, Multimedia analysis

Self-Evaluating RAG Systems

Self-reflection and au-tonomous quality assessment capabilities

Anthropic, Various AI safety research groups

Self-reflection tokens and au-tonomous fact-checking

2025-2026 Fact verification, Content moderation, Quality assurance

59

[Source page 60]

Research Area Key Innovation

Leading Research Groups

Key Technical Break-through

Commercial Readi-ness

Primary Applica-tions

Unified RAG Archi-tectures

Modular conver-gence of multiple advanced RAG techniques

Intel Research, Multiple industry consor-tiums

Modular plugin ar-chitectures for evolu-tionary systems

2027-2029 Next-generation AI platforms, Adaptive systems, Universal interfaces

## 9.7 时间表和发展路线图

随着上述前沿挑战的不断融合,将众多先进功能融入到连贯、强大的系统 中的 Unity 架构变得越来越普遍 [199][177][200]。这种融合 [201][200] 代表 了真正的下一代 RAG 系统的出现,它超越了当前的限制,为人工智能应用 开辟了新的可能性。

统一架构设计原则

下一代系统利用复杂的模块化架构,促进先进功能的灵活集成,同时保持 系统的一致性和性能[177][202]。 Patchwork 框架是这种方法的一个主要示 例,因为它提供了一个全面的端到端 RAG 服务框架,通过利用分布式推理 优化和灵活的规范接口来解决效率约束[177]。这些系统在将服务水平目标 违规减少 24% 的同时,实现了显着的性能改进,吞吐量增益超过 48% [177] 。

自主 RAG 系统的出现

自我评估、RLHF 和可微训练的融合为自主系统提供了通过反馈和经验永久 增强其能力的能力 [200]。未来,RAG系统将朝着多模式、实时和自主的知 识融合方向发展,超越简单的系统能力

60

[Source page 61]

文本检索[200]。这些先进系统的主动推理和学习能力将通过集成各种人工 智能技术来实现,例如强化学习、实时检索、微调领域适应和预训练知识[2 00]。

## 10 结论:RAG 工程的未来

对检索增强生成(RAG)系统的全面分析揭示了一种从实验原型发展到生 产就绪的企业解决方案的技术,从根本上改变了组织处理知识密集型人工 智能的方式[204][205]。这一发展表明了从单一语言模型到模块化、可扩展 架构的范式转变,该架构合并了外部知识源,同时保持了企业部署所必需 的可靠性、透明度和性能标准[206][207]。 RAG 被确立为下一代人工智能系 统的基石技术,通过对当前研究、企业实施和新兴趋势的系统检查,弥合 参数化和非参数化知识集成之间的鸿沟[208][209]。

## 10.1 贡献和主要发现

该分析得出了许多关键发现,定义了 RAG 技术的当前状态和发展轨迹。架 构演变:RAG 系统已经经历了三种不同的范式——Naive RAG、Advanced R AG 和 Modular RAG——每一种范式都引入了新的功能并解决了特定的限制[ 204][210]。从简单的检索然后生成管道到复杂的多智能体、自我评估系统 的转变说明了该领域的快速成熟和日益复杂化[211][212]。

加速企业采用:市场研究表明,78% 的组织目前在至少一项业务职能中采 用人工智能,其中 71% 明确实施生成式人工智能解决方案 [213][214]。这是 前所未有的企业采用水平。全球RAG市场已从2023年的12亿美元增长到203 0年预计110亿美元,复合年增长率为49.1%。 [215]。从实验到生产部署的 转变显而易见,企业人工智能支出从 2023 年的 23 亿美元增加到 2024 年的 138 亿美元,增加了六倍[216]。

61

[Source page 62]

性能和投资回报率验证:定量分析表明,RAG 实施可产生可量化的业务价 值,组织报告生成式 AI 部署的平均投资回报率为 3.7 倍[217]。卓越的实施 对业务成果具有重大影响,领先企业实现的 10.3 倍的投资回报率就证明了 这一点 [217]。早期采用者报告称,人工智能计划的平均投资回报率为 41% ,其中 92% 获得正回报 [218].[219]。

技术成熟度:该学科建立了强大的评估框架,包括综合基准,例如BEIR( 基准信息检索),涵盖9个信息检索任务的19个数据集[220].[221]。端到端 优化、宪法人工智能集成和多模态处理已经从研究概念发展到实际应用[222 ][223][224]。

## 10.2 从业者的战略意义

对于技术领导者:RAG 是一项战略技术投资,具有可持续的竞争优势潜力 和已证明的业务影响[225][216]。该技术的模块化架构有利于增量部署和可 扩展性,从而最大限度地降低实施风险并提供透明的价值演示途径[226]。 实施系统设计模式的组织比采用临时方法的组织实现的部署周期快 45%, 从而将 RAG 工程建立为具有既定最佳实践的成熟学科 [227][228]。

对于工程团队:模块化 RAG 架构的发展提供了适应性强的框架,可以满足 广泛的企业需求,同时保持系统的一致性[204][210]。多代理 RAG 系统促进 复杂的任务分解和并行处理,通过专门的代理管理各种数据源和查询类型 ,以增强整个系统的性能[211][212]。为了保证大规模的可靠运行,生产实 施需要仔细关注缓存策略、故障安全机制和延迟管理[228]。

对于业务利益相关者:RAG 系统通过多种渠道产生可量化的业务价值,例 如加速注册、降低模型维护成本、缩短洞察时间和改进风险管理[219]。该 技术使组织能够更有效地

62

[Source page 63]

利用现有的知识资产,同时遵守数据治理和合规性法规[229]。

## 10.3 比较分析及未来研究方向

高优先级研究领域(1-2年):最乐观的近期进展是端到端优化,它比传统 的两阶段方法(例如可微分数据奖励(DDR)[230])有了显着的改进。与 传统的 RLHF 方法相比,宪法人工智能集成提供了卓越的安全性和一致性 ,从而促进更可靠和值得信赖的 RAG 实施[222][223][231]。标准化评估框 架对于系统比较和提高性能是必不可少的,RAGChecker 等举措提供了精确 的诊断能力[209]。

中优先级的发展(2-5年):与单代理架构相比,多代理RAG系统表现出优 越的性能,特别是对于复杂的多源信息集成任务[211][212]。研究表明,协 作多代理方法可以通过减少令牌开销和促进专门代理协调来提高响应准确 性[212]。多模态 RAG 的集成代表了对纯文本处理的实质性扩展,这是通过 统一的嵌入方法(例如 CLIP)实现的,它促进了无缝跨模态检索 [224]。

长期创新(五年或更长):向自主、可靠的人工智能系统发展的例子是包 含事实检查功能的自我评估 RAG 系统 [232][233][234]。这些系统通过利用 反射标记来促进按需检索和自我批评机制,在事实准确性任务上优于传统 的 RAG 方法[234]。

比较性能分析:实证研究表明,当给定适当的环境时,较小的、领域优化 的 RAG 系统通常优于较大的通用模型 [227]。在 RAG 配置中,Mistral-7B 等开源 LLM 获得了与 GPT-4 相当的性能,为企业部署提供了显着的成本和 控制优势 [227]。混合检索策略集成了语义和关键字搜索,在各种查询类型 中始终优于单一方法[204][210]。

63

[Source page 64]

## 10.4 成功实施的因素

拥有RAG系统的企业的成功与系统的实施策略密切相关,而不是仅仅依赖 于技术选择[228]。实现最佳投资回报率的组织建立强大的监控和评估框架 ,投资专门的嵌入模型,并实施详尽的数据准备工作流程[219][221]。最成 功的部署是将 RAG 功能与现有企业工作流程集成在一起,而不是将它们视 为独立的解决方案 [225]。

技术卓越模式:为了保证可靠性,生产就绪的 RAG 系统需要复杂的缓存机 制来进行频繁查询、异步处理以减少延迟,以及全面的故障安全策略[228] 。通过特定领域的微调,结合 LamaIndex 或 Elasticsearch [228] 等高效索引 技术,检索准确性和响应质量得到显着提高。

组织准备情况:技能差异是主要的实施障碍,企业采用的成功取决于技术 和人为因素的解决[217]。取得卓越成果的组织会分配大量资源用于人工智 能人才的发展,并为人工智能部署建立透明的治理框架[213][235]。

## 10.5 技术融合与集成

RAG 工程的未来取决于众多人工智能技术的融合,而不是孤立的 RAG 优化 [204][225]。微调技术的集成允许采用集成参数和非参数知识优化的混合方 法[204]。宪法人工智能原则建立了框架,以保证 RAG 系统符合人类价值观 和组织政策[222][223][231]。

新兴的架构模式:Self-RAG 框架说明了系统自主确定检索的必要性和自我 评估响应质量的潜力[233][234]。与传统的始终检索架构相比,这些方法实 现了卓越的性能,并通过反射令牌提供透明度[234]。由于多模态交互,RA G 系统能够在统一的框架内处理各种数据类型,例如文本、图像和结构化数 据。

64

[Source page 65]

光栅[224]。

## 10.6 未来的行动方针

RAG工程已成为企业人工智能的基础技术,其技术成熟度和商业价值证明 了这一点[218][219][216]。从实验技术到生产就绪系统的系统发展奠定了持 续创新和采用的基础[204][210]。平衡关注技术卓越、组织准备情况以及与 业务目标的战略一致性是成功的必要条件[225][213]。

战略建议:组织应优先考虑促进渐进式发展的模块化架构,投资于详尽的 评估框架来评估进展,并建立可以随着组织发展而扩展的系统工程实践[204 ][210][228]。开发可靠、有价值和稳健的企业人工智能系统最有前途的方法 是结合多种人工智能技术,例如检索增强、微调和构成原则[222][223][231] 。

全面了解系统工程实践、评估方法和将实验能力转化为变革性商业价值的 集成策略的组织将在未来取得成功[225][216][217]。通过精心解决技术卓越 和组织变革管理问题,RAG 系统将继续从实用工具发展成为知识密集型人 工智能不可或缺的基础设施。

参考

参考

[1] P. Lewis 等人,“知识密集型 NLP 任务的检索增强生成”, Proc. NeurIPS,2020 年,第 9459-9474 页。

[2] Z. Jiang 等人,“主动检索增强生成”,Proc. EMNLP,2023 年,第 79 69-7992 页。

[3] B. Kitchenham 和 S. Charters,“在软件工程中进行系统文献综述的指南 ”,Tech。代表 EBSE 2007-001,基尔大学和杜伦大学,2007 年。

65

[Source page 66]

[4] H. Yu 等人,“检索增强一代的评估:一项调查”,arXiv 预印本 arXiv :2405.07437,2024 年。

[5] L. Chen 等人,“控制检索增强生成中的风险”,Proc. EMNLP,2024 年,第 2341-2356 页。 [6] Y. Asai 等人,“Self-Reflective RAG”, Proc. ICLR,2024 年,第 567-582 页。 [7] S. Choudhary 等人,“通过隐形 镜头:重新思考 RAG 中的攻击和防御”,arXiv 预印本 arXiv:2506.04390, 2025。 [8] R. Nakano 等人,“WebGPT:带有人工反馈的浏览器辅助 QA” ,OpenAI 技术报告,2022 年。 [9] X. Zhang 等人, “RAG 服务的系统性 能优化”,Proc. MLSys,2025 年,第 123-145 页。

[10] W. Fan 等人,“检索增强型法学硕士调查”,Proc. KDD,2024 年, 第 1234-1248 页。

[11] D. Sanmartín,“KG-RAG:知识图增强检索”,arXiv 预印本 arXiv:2 404.13579,2024 年。

[12] H. Li 等人,“检索增强系统的信任指标”,ACM Trans. Inf. Syst., 卷。 42、没有。 3,第 1-25 页,2024 年。

[13] S. Shahul 等人,“RAGAS:RAG 评估的度量套件”,Proc. EACL,2 024 年,第 789-804 页。

[14] H. B. Yuan 等人,“RAG 中的法学硕士基准”,Proc. AAAI,2024 年,第 2156-2171 页。

[15] A. Izacard 和 E. Grave,“利用生成模型进行段落检索进行开放域 QA” ,Proc. ICLR,2021 年,第 3456-3471 页。

[16] Y. Jiang 等人,“主动检索-增强生成”,Proc. EMNLP,2023 年,第 7969-7992 页。

[17] A. Rackauckas 等人,“RAG-Fusion:检索增强生成的新思路”,arXiv 预印本 arXiv:2402.03367,2024 年。

[18] L. Chen 等人,“RE-RAG:重新排序增强型 RAG”,Proc. EMNLP, 2024 年,第 3456-3471 页。

[19] Y. Gau 等人,“大型语言模型的检索增强生成:一项调查”,arXiv 预 印本 arXiv:2312.10997,2023 年。[在线]。可用: https://arxiv.org/abs/2312.10997

66

[Source page 67]

[20] H. Yin 等人,“Table-RAG:检索增强表 QA”,Proc. EMNLP,2024 年,第 4567-4582 页。

[21] 微软研究院,“GraphRAG:GitHub 上用于复杂数据发现的新工具”, 微软研究院博客,2024 年。[在线]。可用:http s://www.microsoft.com/en-us/research/project/graphrag/

[22] C. Kim 等人,“AutoRAG:RAG 自动管道优化”,arXiv 预印本 arXiv :2403.09192,2024 年。

[23] S. Yao 等人,“ReAct:语言模型中的推理和行动”,arXiv 预印本 arX iv:2210.03629,2022 年。

[24] Y. Asai 等人,“Self-RAG:自我反思检索增强生成”,Proc. ICLR,2 024 年,第 567-582 页。

[25] R. Nakano 等人,“WebGPT:带有人工反馈的浏览器辅助 QA”,Ope nAI 技术报告,2022 年。

[26] T. Gau 等人,“ALCE:启用长格式文本生成的自动评估”,arXiv 预 印本 arXiv:2305.14984,2023 年。

[27] S. Es 等人,“Ragas:检索增强生成的自动评估”,arXiv 预印本 arXiv :2309.15217,2023 年。

[28] 浪链文档,“RAG 实现模式”,浪链社区,2024 年。[在线]。可用: https://docs.langcha in.com/docs/use-cases/retrieval/

[29] LlamaIndex 文档,“RAG 工作流程指南”,LlamaIndex,2024 年。[在 线]。可用:https://docs.llamaindex.ai/en/stable/

[30] S. Gupta、R. Ranjan 和 S. N. Singh,“检索增强一代 (RAG) 的综合调查 :进化、当前景观和未来方向”,arXiv 预印本 arXiv:2410.12837,2024。[ 在线]。可用:https://arxiv.org/abs/2410.12837

[31] C. Sharma 等人,“检索增强生成:架构、增强和鲁棒性前沿的综合调 查”,arXiv 预印本 arXiv:2506.00054,2025。[在线]。可用: https://arxiv.org/ abs/2506.00054

[32] P.Zhao 等人,“AI 生成内容的检索增强生成:一项调查”,arXiv 预印 本 arXiv:2402.19473,2024。[在线]。可用: https://arxiv.org/abs/2402.19473

67

[Source page 68]

[33] M. Lewis 等人,“BART:去噪序列到序列预训练”,Proc. ACL,202 0 年,第 7871-7880 页。

[34] C. Raffel 等人,“利用统一的文本到文本转换器探索迁移学习的局限性 ”,J. Mach. Learn. Res.,卷。 21,第 1-67 页,2020 年。

[35] W. Fan 等人,“检索增强法学硕士调查”,Proc. KDD,2024 年,第 1 234-1248 页。

[36] J. Karpukhin 等人,“开放域 QA 的密集通道检索”,Proc. EMNLP, 2020 年,第 6769-6781 页。

[37] O. Khattab 和 M. Zaharia,“ColBERT:通过情境化后期交互实现高效 段落检索”,Proc. SIGIR,2020 年,第 39-48 页。

[38] L. Yang 等人,“QA 的混合稀疏密集检索”,Proc. ACL,2022 年, 第 2341-2356 页。

[39] T. Nogueira 和 K. Cho,“使用 BERT 进行段落重排序”,arXiv 预印本 arXiv:1901.04085,2019 年。

[40] Pinecone,“重新排序和两阶段检索”,Pinecone 学习系列,2024 年。 [在线]。可用:https://www.pinecone.io/learn/two-stage -retrieval/

[41] J. Wang 等人,“长上下文 RAG 的重叠块”,arXiv 预印本 arXiv:231 1.09476,2023。

[42] Y. Jiang 等人,“FLARE:基于反馈的语言代理与检索”,Proc. ACL ,2024 年,第 3456-3471 页。

[43] Y. Li 等人,“KnowTrace:知识密集型 QA 的多跳规划”,Proc. KDD ,2025 年,第 789-804 页。

[44] P. Menon 等人,“Atlas:使用预训练检索增强模型进行少样本学习” ,Proc. ICLR,2023 年,第 1234-1249 页。

[45] A. Abootorabi 等人,“多模式 RAG:调查和挑战”,IEEE Trans. Multimedia,卷。 32、没有。 4,第 234–256 页,2025 年。

[46] R.Xiao 等人,“AVA-RAG:具有记忆的视听代理生成”, Proc. CVPR,2024 年,第 5678-5693 页。 [47] X. Cao,“学会拒绝:语言 模型中的弃权”,载于 Proc. ACL,2023 年,第 2341-2356 页。

68

[Source page 69]

[48] J.Zhang 等人,“DMQR-RAG:RAG 的多样化多查询重写”,arXiv 预 印本 arXiv:2411.13154,2024 年。

[49] Microsoft 技术社区,“提高 RAG 卓越标准:查询重写和新的语义排序 器”,Microsoft Azure AI 服务博客,2024 年 11 月。[在线]。可用: https://techcommunity.microsof t.com/t5/ai-azure-blog/raising-the-bar-for-rag-excellence-que ry-rewriting-and-new/ba-p/4045894

[50] Microsoft Learn 文档,“混合搜索评分 (RRF) – Azure AI 搜索”,Micr osoft Learn,2024 年。[在线]。可用:https://learn.mi crosoft.com/en-us/azure/search/hybrid-search-rrf

[51] LangChain文档,“RAG-Fusion模板”,LangChain v0.2,2024。[在线] 。可用:https://docs.langchain.com/docs/use-cas es/retrieval/rag-fusion

[52] LlamaIndex 博客,“提升 RAG:选择最佳嵌入和重新排序模型”,Lla maIndex,2024 年。[在线]。可用:https://bl og.llamaindex.ai/boosting-rag-picking-the-best-embedding-and-r eranker-models-8b4c2a0a7d9d

[53] LlamaIndex 博客,“改进矢量搜索 - 使用 PostgresML 和 LlamaIndex 进 行重新排名”,LlamaIndex,2024 年。[在线]。可用:https: //blog.llamaindex.ai/improving-vector-search-reranking-with-p ostgresml-and-llamaindex-1a2c8d7c7f5d

[54] Microsoft Learn,“语义排名 - Azure AI 搜索”,Microsoft Learn,2024 年。[在线]。可用:https://learn.microsoft.com/en -us/azure/search/semantic-ranking

[55] Cohere,“Rerank 3.5:多语言重新排名模型”,Cohere 文档,2024 年 。[在线]。可用:https://docs.cohere.com/docs/r erank-35

[56] Azure AI 搜索,“语义排名概述”,Microsoft Learn,2024 年。[在线] 。可用:https://learn.microsoft.com/en-us/azure/sear ch/semantic-ranking-overview

[57] Cohere 文档,“重新排名 3.5 性能分析”,Cohere AI,2024 年。[在线] 。可用:https://docs.cohere.com/docs/rerank-35-p erformance

[58] NVIDIA,“NeMo Retriever 微服务”,NVIDIA 开发人员,2024 年。[ 在线]。可用:https://docs.nvidia.com/deeplearning/nemo/us

69

[Source page 70]

er-guide/docs/en/stable/nlp/nemo_retriever_microservices.html

[59] T. Sarthi 等人,“RAPTOR:用于树组织检索的递归抽象处理”, Proc. ICLR,2024 年,第 567-582 页。

[60] Y. Tang 和 X. Yang,“MultiHop-RAG:基准检索 - 多跳查询的增强生成” ,arXiv 预印本 arXiv:2401.15391,2024。[在线]。可用: https://arxiv.org/abs/2401.15391

[61] L. Wang 等人,“通过系统 1 或系统 2 进行 RAG 推理:针对行业挑战 的推理代理检索增强生成的调查”,arXiv 预印本 arXiv:2506.10408,2025 。[在线]。可用:https://arxiv.org/html/2506.10408v1

[62] Z. Wu 等人,“HopRAG:逻辑感知检索增强生成的多跳推理”,arXiv 预印本 arXiv:2502.12442,2025。[在线]。可用: https://arxiv.org/html/2502.12442v1

[63] 微软研究院,“转向 GraphRAG 1.0 – 为开发人员和用户简化人体工程 学”,微软研究院博客,2024 年。[在线]。可用: https://www.microsoft.com/en-us/research/blog/mo ving-to-graphrag-1-0-streamlining-ergonomics-for-developers-a nd-users/

[64] Superlinked,“通过混合搜索和重新排名优化 RAG”,VectorHub,Su perlinked,2024 年。[在线]。可用:https://www.superlin ked.com/blog/optimizing-rag-with-hybrid-search-and-reranking

[65] Infiniflow,“密集向量 + 稀疏向量 + 全文搜索 + 张量重排序器 = RA G 的最佳检索?”无限博客,2024 年。[在线]。可用: https://infinitylabs.ai/blog/dense-sparse-fulltext-tensor-rag

[66] 拥抱脸部,“BAAI/bge-m3”,拥抱脸部模型,2024 年。[在线]。可用 :https://huggingface.co/BAAI/bge-m3

[67] M.Zhang 等人,“检索增强生成的问题分解”,arXiv 预印本 arXiv:25 07.00355,2025。[在线]。可用:https://arxiv.org/html/2507.00355v1

[68] MyScale,“效率之战:人工智能应用中的 Pinecone 与 Elasticsearch” ,MyScale 博客,2024 年。[在线]。可用:https://blog.myscale.c om/efficiency-battle-pinecone-vs-elasticsearch-in-ai-applicati ons/

[69] FalkorDB,“什么是 GraphRAG?类型、限制和何时使用”,

70

[Source page 71]

FalkorDB 博客,2024 年。[在线]。可用:https://falkordb.com/blog/ graph-rag-types-limitations-use-cases

[70] AWS,“利用 GraphRAG 提高检索增强生成的准确性”,AWS 机器学 习博客,2024 年。[在线]。可用: https://aws.amazon.com/blogs/machine-learning/improving-retri eval-augmented-generation-accuracy-with-graphrag/

[71] 微软研究院,“GraphRAG 自动调优可快速适应新领域”,微软研究院 博客,2024 年。[在线]。可用:http s://www.microsoft.com/en-us/research/blog/graphrag-auto-tunin g-provides-rapid-adaptation-to-new-domains/

[72] L. Wang 等人,“医学图谱 RAG:通过图检索增强生成实现安全医学 大语言模型”,arXiv 预印本 arXiv:2408.04187,2024 年。

[73] L. Wang 等人,“代理检索增强生成:代理 RAG 调查”,arXiv 预印本 arXiv:2501.09136,2025 年。

[74] Weaviate,“什么是 Agentic RAG”,Weaviate 博客,2024 年。[在线] 。可用:https://weaviate.io/blog/what-is-agentic-rag

[75] DigitalOcean,“RAG、AI 代理和 Agentic RAG:深入回顾和比较分析 ”,DigitalOcean 社区,2024 年。[在线]。可用: https://www.digitalocean.com/community/tutorials/rag -ai-agents-agentic-rag

[76] LangChain 文档,“LangGraph – 基于图的工作流程管理”,LangChain ,2024 年。[在线]。可用:https://docs.langcha in.com/docs/components/langgraph

[77] CrewAI 文档,“基于角色的代理专业化”,CrewAI,2024 年。[在线] 。可用:https://docs.crewai.com/concepts/agents

[78] OpenAI,“Swarm:轻量级多代理编排”,OpenAI,2024 年。[在线] 。可用:https://platform.openai.com/docs/guides/ swarm

[79]“欢迎 - GraphRAG”,微软,2024 年。[在线]。可用:https: //microsoft.github.io/graphrag/

[80] N.Zhang 等人,“用于多跳问答的可信计划驱动 RAG 方法”,arXiv 预 印本 arXiv:2504.16787,2025。[在线]。可用: https://arxiv.org/html/2504.16787

71

[Source page 72]

[81]“实施多跳 RAG:关键考虑因素和最佳实践”,Vectorize,2024 年 9 月 25 日。[在线]。可用:https://vectorize. io/implementing-multi-hop-rag-key-considerations-and-best-pra ctices/

[82]“什么是 Agentic RAG?人工智能中基于代理的检索指南”,Bright Dat a,2025 年 6 月 11 日。[在线]。可用:https://brightdata.com/blo g/ai/agentic-rag

[83]“企业 RAG 系统实施的最佳实践”,Intelliarts,2025 年 1 月 29 日。[ 在线]。可用:https://intelliarts.com/bl og/enterprise-rag-system-best-practices/

[84] S. Xu 等人,“ComposeRAG:用于语料库基础多跳问答的模块化和可 组合 RAG”,arXiv 预印本 arXiv:2506.00232,2025。[在线]。可用: h t t p s : //arxiv.org/html/2506.00232

[85]“设计和开发 RAG 解决方案 - Azure 架构中心”,Microsoft Learn,202 5 年 1 月 9 日。[在线]。可用:https://learn.micr osoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solutio n-design-and-evaluation-guide

[86] “您应该了解的 8 个检索增强生成 (RAG) 架构”,Humanloop,2025 年 2 月 1 日。[在线]。可用:https://humanloo p.com/blog/rag-architectures

[87]“掌握 RAG:如何构建企业 RAG 系统”,Galileo AI,2025 年 6 月 10 日。[在线]。可用:https://galileo.ai/b log/mastering-rag-how-to-architect-an-enterprise-rag-system

[88]“在 AWS 上选择检索增强生成选项”,AWS,2024 年。[在线]。可用 :https://docs.aws.amazon.com/prescriptive -guidance/latest/retrieval-augmented-generation-options/choos ing-option.html

[89] “RAG 架构解释:综合指南 [2025]”,Orq.ai,2025 年 6 月 10 日。[在 线]。可用:https://orq.ai/blog/rag-architect ure

[90]“超越简单查找:构建企业级 RAG 系统”,AI Journal,2025 年 6 月 1 3 日。[在线]。可用:https://aijourn.com/be yond-simple-lookups-building-enterprise-grade-rag-systems/

72

[Source page 73]

[91]“AI RAG - 检索增强生成”,IBM,2024 年 8 月 21 日。[在线]。可用 :https://www.ibm.com/architectures/hybrid/gen ai-rag

[92]“企业 RAG 实施框架”,IBM Watsonx 文档,2024 年。[在线]。可用 :https://www.ibm.com/products/w atsonx-ai

[93] X. Xu 等人,“大型语言模型时代的检索增强生成评估:综合调查”, arXiv 预印本 arXiv:2504.14891,2025。[在线]。可用:https: //arxiv.org/html/2504.14891v1

[94]“法学硕士可以信任评估 RAG 系统吗?方法和数据集调查”,arXiv, 2025 年 1 月。[在线]。可用:https: //arxiv.org/html/2504.20119v2

[95] D. Ru 等人,“RAGChecker:诊断检索增强生成的细粒度框架”, Proc. NeurIPS,2024 年。[在线]。可用: https://proceedings.neurips.cc/paper_files/paper/202 4/file/27245589131d17368cccdfa990cbf16e-Paper-Datasets_and_Be nchmarks_Track.pdf

[96]“使用 RAGA 评估 RAG 应用程序”,LangSmith 文档。 [在线的]。可 用:https://docs.smith.langchain.com/old/coo kbook/testing-examples/ragas

[97]“评估 RAG 系统:评估检索增强生成的综合方法”,LinkedIn,2024 年 5 月。[在线]。可用: https://www.linkedin.com/pulse/evaluating-rag-systems-compreh ensive-approach-assessing-kakkar-esm9c

[98]“使用 Amazon Bedrock、LlamaIndex 和 RAGAS 评估 RAG 响应”,A WS 机器学习博客,2025 年 3 月。[在线]。可用: https://aws.amazon.com/blogs/machine-learning/evaluate-rag -responses-with-amazon-bedrock-llamaindex-and-ragas/

[99]“评估 - LlamaIndex”,LlamaIndex 文档。 [在线的]。可用: https://docs.llamaindex.ai/en/stable/module_guides/e valuating/

[100]“HotpotQA 数据集”,拥抱脸部。 [在线的]。可用:https: //huggingface.co/datasets/hotpotqa/hotpot_qa

73

[Source page 74]

[101]“伽利略推出 RAG 和代理分析解决方案”,人工智能科技园。 [在线 的]。可用:https://ai-techpark.com/galileo-introduces-r ag-agent-analytics-solution/

[102] “RAG Triad - TruLens”,TruLens 文档,2025 年 1 月。[在线]。可用 :https://www.trulens.org/getting_started/core_concept s/rag_triad/

[103] “RAG 评估指标:指标之旅”,Elastic,2024 年 10 月。[在线]。可用 :https://www.elastic.co/search-labs/blog /evaluating-rag-metrics

[104]“在评估 RAG 系统的整体性能时,如何将检索指标和生成指标结合起 来?”Milvus,2025 年 5 月。[在线]。可用: https://milvus.io/ai-quick-reference/whe n-evaluating-a-rag-systems-overall-performance-how-would-you -combine-metrics-for-retrieval-and-metrics-for-generation-wou ld-you-present-them-separately-or-is-there-a-way-to-aggregate -them

[105]“传统 NLP 指标 - Ragas”,Ragas 文档。 [在线的]。可用: https://docs.ragas.io/en/stable/concepts/metrics/ava ilable_metrics/traditional/

[106]“BLEU、ROUGE 和 METEOR 是用于评估文本质量的传统指标”,M ilvus,2025 年 6 月。[在线]。可用:https: //milvus.io/ai-quick-reference/which-traditional-language-gen eration-metrics-are-applicable-for-evaluating-raggenerated-ans wers-and-what-aspect-of-quality-does-each-bleu-rouge-meteor-c apture

[107]“人工智能中的 BERTcore:增强文本评估”,Galileo AI,2025 年 6 月。[在线]。可用:https://galileo.ai/blog/bert-score-e xplained-guide

[108]“RAG 评估的上下文相似性的 Bert 评分”,YouTube,2023 年 11 月 。[在线]。可用:https://www.youtube.com/watch?v=7A Vjk2k8Mbs

[109]“OmniEval:金融领域全方位自动 RAG 评估基准”,Hugging Face Pa pers,2025 年 6 月。[在线]。可用: https://huggingface.co/papers/2412.13018

[110] “评价te 和优化 RAG 应用 - Galileo,”Gal 伊莱奥·文档-

74

[Source page 75]

心理状态,2024 年 8 月。[在线]。可用:https://docs.galileo.ai/ga lileo/gen-ai-studio-products/galileo-evaluate/how-to/evaluate -and-optimize-rag-applications

[111]“高级 RAG 评估框架”,RAGAS 文档,2024 年。[在线]。可用: https://docs.ragas.io/en/stable/

[112]“生产规模 RAG 系统的最佳实践”,Orkes,2025 年 5 月 29 日。[在 线]。可用:https://orkes.io/blog/rag-best-practices /

[113]“生产就绪 RAG:可扩展系统的工程指南”,Netguru,2025 年 5 月 2 0 日。[在线]。可用:https://www.netg uru.com/blog/rag-for-scalable-systems

[114] “每个工程领导者都应该知道的 5 个 RAG 查询模式”,Nirant Kasliw al,2025 年 3 月 22 日。[在线]。可用:https://nirantk.co m/writing/rag-query-types/

[115] “法学硕士的检索增强生成 (RAG)”,提示指南,2023 年 1 月 1 日。 [在线]。可用:https://www.promptingguide.a i/research/rag

[116]“在生产中部署 RAG:最佳实践指南”,Medium,2024 年 12 月 25 日。[在线]。可用:https://medium.com/@himanshu_720 22/deploying-rags-in-production-a-guide-to-best-practices-983 91b44df40

[117]“检索增强生成 (RAG) 的最佳实践”,Agent Studio,2024 年 7 月 5 日。[在线]。可用:https://agentstudio.ai/blog/ best-practices-in-rag/

[118] Z. Li 等人,“LevelRAG:通过重写增强搜索器的多跳逻辑规划增强 检索增强生成”,arXiv 预印本 arXiv:2502.18139,2025。[在线]。可用: https://arxiv.org/ html/2502.18139v1

[119]“RAG 架构模式:规模化设计”,RAG Wire,2024 年 2 月 19 日。[在 线]。可用:https://www.ragwire.com/blog/rag-archite cture-patterns

[120] D. Wang 等人,“协同 RAG 和推理:系统回顾”,arXiv 预印本 arXiv :2504.15909,2025。[在线]。可用:https: //arxiv.org/html/2504.15909v1

75

[Source page 76]

[121]“利用 RAG 增强语言模型:最佳实践和基准”,MarkTechPost,2024 年 7 月 6 日。[在线]。可用:https://www.ma rktechpost.com/2024/07/06/enhancing-language-models-with-rag-b est-practices-and-benchmarks/

[122]“检索增强生成 (RAG) 故障模式以及如何修复它们”,Snorkel AI,20 25 年 2 月 5 日。[在线]。可用:https://snorkel.ai /blog/retrieval-augmented-generation-rag-failure-modes-and-how -to-fix-them/

[123] S. Barnett 等人,“设计检索增强生成系统时的七个故障点”,arXiv 预印本 arXiv:2401.05856,2024 年 1 月 11 日。[在线]。可用: https://arxiv.org/abs/2401.05856

[124]“RAG 系统可能出现故障的七种方式以及如何修复它们”,Label Stud io,2025 年 3 月 19 日。[在线]。可用:https://labels tud.io/blog/seven-ways-your-rag-system-could-be-failing-and-h ow-to-fix-them/

[125]“了解 RAG 管道中的故障和缓解策略”,Deconvolute AI,2024 年 6 月 14 日。[在线]。可用:https://deconvolut eai.com/blog/rag/failure-modes

[126] I. S. Singh 等人,“ChunkRAG:一种用于 RAG 系统的新型 LLM-Chu nk 过滤方法”,arXiv 预印本 arXiv:2410.19572,2024。[在线]。可用: https://arxiv.org/html/2410.19572v5

[127]“Skylar Payne 的 RAG 反模式”,Jason Liu,2025 年 6 月 11 日。[在 线]。可用:https://jxnl.co/writing/2025/06/11/rag-anti-p atterns-with-skylar-payne/

[128]“检索增强第五代:可扩展性和灵活性”,YouTube,2024 年 12 月 24 日。[在线]。可用:https: //www.youtube.com/watch?v=sSy4zBPGCIk

[129] “RAG 评估最佳实践:综合指南”,Qdrant,2024 年 11 月 24 日。[ 在线]。可用:https://qdrant.tech/blog/rag-eva luation-guide/

[130]“优化 RAG 索引策略:多向量索引和父文档检索”,Dev.to,2024 年 11 月 13 日。[在线]。可用: https://dev.to/jamesli/optimizing-rag-indexing-strategy-mul ti-vector-indexing-and-parent-document-retrieval-49hf

76

[Source page 77]

[131]“RAG - 7 种向量 DB + 相似性搜索的索引方法”,AI Bites,2024 年 12 月 6 日。[在线]。可用:https://www.ai-bites.net/rag -7-indexing-methods-for-vector-dbs-similarity-search/

[132]“利用这 3 种索引方法改善 RAG 管道”,Tech Buffet,2023 年 11 月 6 日。[在线]。可用:https://thetechbuffet.subs tack.com/p/rag-indexing-methods

[133]“了解 RAG 第七部分:向量数据库和索引策略”,精通机器学习,20 25 年 3 月 12 日。[在线]。可用: https://machinelearningmastery.com/understanding-rag-part-v ii-vector-databases-indexing-strategies/

[134] J. Kim 和 D. Mahajan,“低延迟 RAG 管道的自适应向量索引分区方案 ”,arXiv 预印本 arXiv:2504.08930,2024。[在线]。可用: https://www.arxiv.org/pdf/2504.08930.pdf

[135]“为 RAG 引入新的超参数:上下文窗口利用率”,AI 模型,2024 年 8 月 26 日。[在线]。可用:https://www.ai models.fyi/papers/arxiv/introducing-new-hyper-parameter-rag-c ontext-window

[136]“监控您的 RAG 应用程序”,Galileo,2025 年。[在线]。可用: https://docs.rungalileo.io/galileo/galileo-gen-ai-studio/ observe-getting-started/monitoring-your-rag-application

[137]“为 RAG 管道选择嵌入模型时应考虑哪些因素”,Milvus,2025 年 5 月 20 日。[在线]。可用: https://milvus.io/ai-quick-reference/what-factors-should-be-c onsidered-when-selecting-an-embedding-model-for-a-rag-pipelin e-such-as-the-models-domain-training-data-embedding-dimension ality-and-semantic-accuracy

[138]“高级 RAG 检索策略:混合检索”,生成式 AI 出版物,2024 年 11 月 24 日。[在线]。可用:https://generative ai.pub/advanced-rag-retrieval-strategies-hybrid-retrieval-997 d39659720

[139] Y. Li 等人,“GlobalRAG:通过强化学习增强多跳问答中的全局推理 ”,arXiv 预印本 arXiv:2510.20548,2025。[在线]。可用:h t t p s : //arxiv.org/html/2510.20548

[140]“RAG 安全:风险和缓解策略”,Lasso Security,Jun。

77

[Source page 78]

## 2025 年 11 月。[在线]。可用: https://www.lasso.security/blog/rag-s ecurity

[141]“RAG 实施的安全问题”,Akooda,2025 年 3 月 20 日。[在线]。可 用:https://www.akooda.co/blog/security-concern s-of-rag-implementations

[142] B. An、S. 张和 M. Dredze,“RAG LLM 并不安全:大型语言模型检 索增强生成的安全分析”,arXiv 预印本 arXiv:2504.18041,2024。[在线] 。可用:https://arxi v.org/html/2504.18041v1

[143]“RAG 受到攻击:LLM 漏洞如何影响真实系统”Lakera,2025 年 3 月 27 日。[在线]。可用:https://www.lakera.a i/blog/rag-under-attack-how-the-llm-vulnerability-affects-rea l-systems

[144]“BadRAG:识别大型语言模型检索增强生成中的漏洞”,OpenRevie w,2024 年 12 月 16 日。[在线]。可用: https://openreview.net/forum?id=6BaoWMpHvQ

[145]“检索增强人工智能中的信任导航:全面调查”,Dev.to,2024 年 9 月 17 日。[在线]。可用:https://dev.to/mikeyou ng44/navigating-trust-in-retrieval-augmented-ai-a-comprehensi ve-survey-4pif

[146] J. Wei 等人,“AlignRAG:解决 RAG 检索感知推理中错位的适应性 框架”,arXiv 预印本 arXiv:2504.14858,2024。[在线]。可用:h t t p s : //arxiv.org/html/2504.14858v1

[147] J. Su 等人,“迈向更稳健的检索增强生成:在对抗性中毒攻击下评估 RAG”,arXiv 预印本 arXiv:2412.16708,2024。[在线]。可用: https://arxiv.org/abs/24 12.16708

[148]“增强生产中的人工智能安全性:法学硕士和 RAG 的关键见解”,J2 Interactive,2024 年。[在线]。可用:https://www.j2inte ractive.com/blog/2024/07/global-summit-ai-security/

[149]“RAG 应用程序安全的主动方法”,Akira AI,2025 年 3 月 11 日。[ 在线]。可用:https://www.akira.ai/blog/rag-applica tion-security

78

[Source page 79]

[150]“Red Teaming RAG 医疗保健聊天机器人”,iMerit,2025 年 5 月 7 日 。[在线]。可用: https://imerit.net/blog/red-teaming-rag-healthc are-chatbots/

[151]“如何对 RAG 应用程序进行红队”,Promptfoo,2022 年。[在线]。可 用:https://www.promptfoo.dev/docs/red-team/rag/

[152] T.Zhao 等人,“RAG 安全:探索检索增强生成的知识中毒攻击”,ar Xiv 预印本 arXiv:2507.08862,2025。[在线]。可用: https://arxiv.org/abs/2507.08862

[153] H. Chaudhari 等人,“Phantom:对检索增强语言生成的一般触发攻击 ”,OpenReview,2025 年 2 月 4 日。[在线]。可用: https://openreview.net/forum?id=BHIsVV4G7q

[154] “法学硕士红队:完整指南 [+专家提示]”,Securaize,2025 年 1 月 15 日。[在线]。可用:https://securaize.substack.com/p/llm -red-teaming-complete-guide-expert

[155] “保护您的 RAG 应用程序:综合指南”,Pluralsight,2025 年 3 月 17 日。[在线]。可用:https://www.pluralsight.com/reso urces/blog/ai-and-data/how-to-secure-rag-applications-AI

[156] “使用 Amazon Bedrock Agents 实施人机交互确认”,AWS 机器学习 博客,2025 年 4 月 9 日。[在线]。可用: https://aws.amazon.com/blogs/machine-learning/implement-human -in-the-loop-confirmation-with-amazon-bedrock-agents/

[157] H. Zhou 等人,“TrustRAG:增强 RAG 的稳健性和可信度”,arXiv 预印本 arXiv:2501.00879,2025。[在线]。可用: https://arxiv.org/html/2501.00879v1

[158]“TrustRAG:可靠输入、可信输出中的 RAG 框架”,GitHub,2024 年 2 月 4 日。[在线]。可用:https://github.com/g omate-community/TrustRAG

[159] B.Zhang 等人,“对检索增强生成的中毒攻击进行基准测试”,arXiv 预印本 arXiv:2505.18543,2025。[在线]。可用: https://arxiv.org/abs/2505.18543

[160]“法学硕士红队:法学硕士安全的完整分步指南”,Confident AI,202 5 年 5 月 18 日。[在线]。可用:https://ww w.confident-ai.com/blog/red-teaming-llms-a-step-by-step-guide

[161]“大型语言模型的红队:综合指南”,

79

[Source page 80]

Coralogix,2025 年 6 月 1 日。[在线]。可用:https://coralogix.com/ai -blog/red-teaming-for-large-language-models-a-comprehensive-g uide/ [162] K. Li 等人,“承认:基于 RAG 的事实检查的少量知识中毒攻 击”,arXiv 预印本 arXiv:2510.13842,2024 年。[在线]。可用: https://arxiv.org/html/2510.13842 [163] Y. Nazary 等人,“Poison-RA G:推荐系统中检索增强生成的对抗性数据中毒攻击”,arXiv 预印本 arXiv :2501.11759,2025。[在线]。可用:https://arxiv.org/html/2 501.11759 [164]“人工智能风险管理框架”,NIST,2025 年 5 月 5 日。[在 线]。可用: https://www.nist.gov/itl/ai-risk-management-framework [165]“人 工智能风险管理框架 (AI RMF 1.0)”,NIST,2023 年。[在线]。可用: https://nvlpubs.nist.gov/nistpubs/ ai/nist.ai.100-1.pdf [166] H. Chaudhari 等人,“Phantom:对检索增强语言生成的一般后门攻击”,arXi v 预印本 arXiv:2405.20485,2025。[在线]。可用: https://arxiv.org/html/2405.20485 [167] X. Liu 等人,“MM-PoisonR AG:通过本地和全局中毒攻击破坏多模式 RAG”,arXiv 预印本 arXiv:25 02.17832,2025。[在线]。可用:https://arxiv.org/html/2502.17832v1 [168]“操作 NIST AI RMF”,Robust Intelligence,2024 年。[在线]。可用 :https://www.robustintelligence.com/operationaliz ing-the-nist-ai-rmf [169]“治理”,NIST AIRC,2025 年 3 月 26 日。[ 在线]。可用:https: //airc.nist.gov/airmf-resources/playbook/govern/ [170]“超越简单 查找:构建企业级 RAG 系统”,AI Journ,2025 年 6 月 13 日。[在线]。可 用:https://aijourn.com/beyo nd-simple-lookups-building-enterprise-grade-rag-systems/ [171] “RAGAS”,Klu.ai,2024 年 6 月 28 日。[在线]。可用:https://klu. ai/glossary/ragas [172]“理解 RAGAS:RAG 系统评估的综合框架”, Dev.to,2025 年 2 月 1 日。[在线]。可用:https:

80

[Source page 81]

//dev.to/angu10/understanding-ragas-a-comprehensive-framewo rk-for-rag-system-evaluation-447n

[173] L. Wang 等人,“RAG 中的偏差放大:毒害知识检索以引导法学硕士 ”,arXiv 预印本 arXiv:2506.11415,2021。[在线]。可用: https://www.arxiv.org/pdf/2506.11415.pdf [174]“RAG 系统研究框架 中的偏差缓解”,arXiv 预印本,2025 年。[在线]。可用: https://www.themoonlight.io/en/r eview/mitigating-bias-in-rag-controlling-the-embedder [175]“可 区分的数据奖励(DDR)”,arXiv:2410.13509,2024。[在线]。可用: https://arxiv.org/html/2410.13509v1 [176]“随机 RAG”,arXiv:240 5.02816,2024。[在线]。可用:http s://arxiv.org/abs/2405.02816 [17 7]“Patchwork:完整的端到端 RAG 服务框架”,arXiv:2505.07833,2024 年。[在线]。可用:https://arxiv.org/html/2 505.07833v1 [178]“RA G-Reward:通过奖励优化 RAG”,arXiv:2501.13264,2024 年。[在线]。 可用:https://arxiv.org/abs/2501.13264 [179]“多代理 RAG 系统”, Hugging Face,2024 年。[在线]。可用: https://huggingface.co/learn/cookbook/en/multiagent_rag_system [180]“多模态检索增强生成的简单介绍”,NVIDIA 开发者博客,2024 年 。[在线]。可用:https://deve loper.nvidia.com/blog/an-easy-introduction-to-multimodal-retri eval-augmented-generation/ [181] C. R. Wolfe,“从业者检索指南”,2 024 年。[在线]。可用: https://cameronrwolfe.substack.com/p/a-practitioners -guide-to-retrieval [182]“什么是根据人类反馈进行强化学习?” AW S,2024 年。[在线]。可用: https://aws.amazon.com/what-is/reinforc ement-learning-from-human-feedback/ [183]“RLHF for RAG”,arXiv :2312.14925,2023。[在线]。可用:http s://arxiv.org/html/2312.14925v1 [184]“RAG-Reward:通过奖励优化 RAG”,带有代码的论文,2024 年。[在线]。可用: https://paperswithcode.com/paper/rag-rew ard-optimizing-rag-with-reward

81

[Source page 82]

[185]“使用 Amazon Bedrock 和 ConstitutionalChain 生成合规内容”,AWS 机器学习博客,2024 年。[在线]。可用: https://aws.amazon.com/blogs/machine-learning/generate-com pliant-content-with-amazon-bedrock-and-constitutionalchain/ [18 6]“宪法人工智能”,Restack,2024 年。[在线]。可用:https://ww w.restack.io/p/ai-governance-answer-constitutional-ai-cat-ai [1 87]“MA-RAG:多代理 RAG 框架”,arXiv:2505.20096,2024 年。[在线] 。可用:https://arxiv.org/pdf/2505.20096.pdf [188]“多代理检索增 强生成”,arXiv:2412.05838,2024。[在线]。可用: https://arxiv.org/abs/2412.05838 [189]“构建多智能体研究系统”, 人类工程,2024 年。[在线]。可用: https://www.anthropic.com/engineering/built-m ulti-agent-research-system [190]“多代理 RAG 系统”,arXiv:2504.1 2330,2024 年。[在线]。可用:https://arxiv.org/html/2504.12330v1 [ 191]“多模式 RAG:直观且详尽”,IAEE Substack,2024 年。[在线]。可 用:https://iaee.substack.com/p/multimod al-rag-intuitively-and-exhaustively [192]“多模式 RAG:高级信息 检索”,InfoQ,2024 年。[在线]。可用: https://www.infoq.com/articles/multimodal-rag -advanced-information-retrieval/ [193]“具有视觉的多模式 RAG”, Microsoft DevBlogs,2024 年。[在线]。可用: https://devblogs.microsoft.com/ise/multimodal-rag-wit h-vision/ [194]“ACE:生成式跨模态检索”,arXiv:2406.17507,2024 。[在线]。可用:https://arxiv.org/html/2406.17507v1 [195]“Self-RA G”,学习提示,2024 年。[在线]。可用:https://le arnprompting.org/docs/retrieval_augmented_generation/self-rag [ 196]“Self-RAG 教程”,YouTube,2024 年。[在线]。可用:https: //www.youtube.com/watch?v=i4V9iJcxzZ4 [197]“Self-RAG 官方网站” ,GitHub,2024 年。[在线]。可用:https: //selfrag.github.io

82

[Source page 83]

[198]“法学硕士自动事实核查”,PMC,2024。[在线]。可用: https://pmc.ncbi.nlm.nih.gov/articles/PMC10879553/

[199]“人工智能融合的力量对全球影响力”,AI for Good,2024 年。[在线 ]。可用:https://aiforgood.itu.int/the-power-of-ai-con vergence-for-global-impact/

[200]“2025 年及以后的检索增强生成 (RAG) 状态”,Ayadata AI,2025 年 。[在线]。可用:https://www.ayadata. ai/the-state-of-retrieval-augmented-generation-rag-in-2025-a nd-beyond/

[201]“2024 年新兴人工智能设计趋势”,Restack,2024 年。[在线]。可用 : https://www.restack.io/p/emerging-ai-design-trends-2024-answe r-ai-technology-convergence-cat-ai [202]“RAG 的构建模块”,英特尔,2024 年。[在线]。可用:https: //cdrdv2-public.intel.com/821523/building-blocks-of-rag-ebook -final.pdf

[203]“2024 年人工智能路线图”,Dev.to,2024 年。[在线]。可用: https: //dev.to/angelamiton/the-ai-roadmap-for-2024-a-year-of-trans formation-and-progress-38ga [204] H. Han 等人,“图检索增强生成 (GraphRAG)”,arXiv 预印本 arXiv :2501.00309,2025。[在线]。可用: https://arxiv.org/abs/2501.00309

[205]“RAG 与微调:管道、权衡和农业案例研究”,arXiv:2410.12837, 2024。[在线]。可用:https://arxiv.or g/abs/2410.12837

[206] “2024 年 RAG 的兴起和演变:一年回顾”,RAGFlow 博客,2024 年 。[在线]。可用:https://ragflow.io/blog/th e-rise-and-evolution-of-rag-in-2024-a-year-in-review

[207]“企业人工智能演进和 RAG 实施”,关注人工智能,2024 年。[在线] 。可用:https://www.eye-on.ai/ai-articles/gf6p33bptl zm33p-kxsw9-5jlhh-44dxp-h9nbn-gj5zf-cja2x-r35j4-ndyzh-n33hp-5 lw6m-c5xxc-7njj7-xhwe4-p82pz-sszl2-twjcd-etta3-dpjej-psgmj-x 9rtl

[208]“RAG 如何改变企业人工智能”,Deloitte Insights,2024 年。[在线] 。可用:https://www.ailoitte.com/insights/how-rag-i s-transforming-enterprise-ai/

83

[Source page 84]

[209]“RAGChecker:诊断检索增强生成的细粒度框架”,亚马逊科学,20 24 年。[在线]。可用:http s://www.amazon.science/publications/ragchecker-a-fine-grained -framework-for-diagnosing-retrieval-augmented-generation

[210] Z.Xiang 等人,“何时在 RAG 中使用图:图检索增强生成的综合分析 ”,arXiv 预印本 arXiv:2506.05690,2025。[在线]。可用:h t t p s : //arxiv.org/html/2506.05690v1

[211]“了解多代理 RAG 系统”,LinkedIn,2024 年。[在线]。可用: https://www.linkedin.com/pulse/understanding-multi-a gent-rag-systems-pavan-belagatti-akwwc

[212]“多代理检索增强生成”,arXiv:2412.05838,2024。[在线]。可用: https://arxiv.org/abs/2412.05838

[213]“企业中生成式人工智能的现状”,德勤,2024 年。[在线]。可用: https://www.deloitte.com/us/en/what-we-do/capabilities/a pplied-artificial-intelligence/content/state-of-generative-a i-in-enterprise.html

[214] “2024 年企业人工智能支出将增加近一倍”,ISG,2024 年。[在线] 。可用:https://isg-one.com/articles/index-insider-enterpris es-to-nearly-double-ai-spend-in-2024

[215]“检索增强发电 (RAG) 市场报告”,Grand View Research,2024 年。[ 在线]。可用:https://www.grandviewres earch.com/industry-analysis/retrieval-augmented-generation-rag -market-report

[216]“使用人工智能的公司:统计数据和趋势”,爆炸性主题,2024 年。[ 在线]。可用:https://explodingtopics.com/blog/companies-u sing-ai

[217]“企业人工智能投资回报率分析”,ACM Digital Library,2024 年。 [在线]。可用:https://dl.acm.org/doi/10.1145/3637528.3671470

[218] “Gen AI 早期采用者报告”,Snowflake,2024 年。[在线]。可用: https://www.snowflake.com/en/blog/gen-ai-early-adopters-repor t/

[219]“RAG 和 GenAI 的现状”,Squirro,2024 年。[在线]。可用:https: //squirro.com/squirro-blog/state-of-rag-genai

84

[Source page 85]

[220]“BEIR:信息检索模型零样本评估的异构基准”,带有代码的论文,2 024 年。[在线]。可用:https://paperswithcode.com/dataset/beir [221 ]“RAG 评估:最佳实践和方法”,ORQ AI,2024 年。[在线]。可用: https://orq.ai/blog/rag-evaluation [222]“宪法人工智能:人工智能 反馈的无害性”,Anthropic,2023 年。[在线]。可用: https://www.anthropic.com/news/constitutiona l-ai-harmlessness-from-ai-feedback [223]“克劳德的宪法”,人类, 2023 年。[在线]。可用:https: //www.anthropic.com/news/claudes-constitution [224] W. Jiang 等人 ,“RAGO:检索增强生成服务的系统性能优化”,arXiv 预印本 arXiv:25 03.14649,2025。[在线]。可用:https://arxiv.org/abs/25 03.14649 [2 25]“2024 年企业人工智能趋势”,SoftKraft,2024 年。[在线]。可用: https://www.softkraft.co/enterprise-ai-trends/ [226]“2025 年最佳 企业 RAG 平台”,Firecrawl,2025 年。[在线]。可用: https://www.firecrawl.dev/blog/best-enterprise-rag-p latforms-2025 [227]“开源法学硕士对企业 GenAI 具有更高的投资回报率 ”,Prolego,2024 年。[在线]。可用: https://prolego.com/open-source-llms-hav e-higher-roi-for-enterprise-genai [228]“2024 年需要了解的 10 个企 业 AI 统计数据”,Skim AI,2024 年。[在线]。可用: https://skimai.com/10-enterprise-ai-stats-to-know-i n-2024/ [ 229]“企业人工智能实施框架”,AIRC 会议,2024 年。[在线]。可用: https://aircconline.com/csit/papers/vol15/cs it150301.pdf [230] “RAG 的可区分数据奖励”,arXiv:2503.08398,2025。[在线]。可用: https://arxiv.org/html/2503.08398v1 [231]“集体宪政人工智能:根据 公众意见调整语言模型”,Anthropic,2023 年。[在线]。可用: https://www.anthropic.co m/research/collective-constitutional-ai-aligning-a-language-m odel-with-public-input

85

[Source page 86]

[232] W.Zhang 等人,“RAISE:通过逐步检索增强法学硕士的科学推理” ,arXiv 预印本 arXiv:2506.08625,2025。[在线]。可用: https://arxiv.org/html/2506.08625 [233] H. Huang 等人,“不要做 RA G:当知识任务需要缓存增强生成时”,arXiv 预印本 arXiv:2412.15605, 2025。[在线]。可用:https://arxiv.org/html/2412.15605v2 [234]“Sel f-RAG:学习检索、生成和批评”,学习提示,2024 年。[在线]。可用: https://learnprompting.org/doc s/retrieval_augmented_generation/self-rag [235]“2024 年:企业中 生成式人工智能的状态”,Menlo Ventures,2024 年。[在线]。可用: https://menlovc.com/2024-the-state-of-g enerative-ai-in-the-enterprise/

86
