
[Source page 1]

a rX

iv

.C L

Ju

Multimodal Foundation Research Team

MedAide:通过基于法学硕士的代理协作对医疗意图进行信息 融合和剖析

杨定康1,2,∗,†、魏金杰,1,2,3,∗、李明成1,2,∗、刘继耀3,4、刘立豪3、胡明3、何军军3、居亚琨5、 周伟6、刘洋7,§、张丽华1,8,9,10,§

1复旦大学智能机器人与先进制造学院 2CIT实验室多模态基础研究团队 3上海人工智能实验室 4复旦大学类脑智能科学与 技术研究院 5莱斯特大学计算与数学科学学院 6卡迪夫大学 7多伦多大学计算机系 8元宇宙与智能医学研究所 9吉林省智 能科学与工程重点实验室 10工程人工智能与机器人教育部研究中心

∗同等贡献,†项目负责人,§通讯作者

抽象的

在医疗保健智能中,融合来自不同临床来源的异构、多意图信息的能力是构建可靠决策系统的基 础。大语言模型(LLM)驱动的信息交互系统目前在医疗保健领域显示出潜在的前景。然而,在 处理复杂的医疗意图时,它们经常遭受信息冗余和耦合的困扰,导致严重的幻觉和性能瓶颈。为 此,我们提出了 MedAide,这是一个基于法学硕士的医疗多智能体协作框架,旨在实现跨专业医 疗领域的意图感知信息融合和协调推理。具体来说,我们引入了一个正则化引导模块,该模块将 句法约束与检索增强生成相结合,将复杂查询分解为结构化表示,从而促进细粒度的临床信息融 合和意图解析。此外,还提出了动态意图原型匹配模块,利用动态原型表示和语义相似性匹配机 制,实现多轮医疗对话中代理意图的自适应识别和更新。最终,我们设计了一种轮换代理协作机 制,该机制引入了跨专业医疗代理的动态角色轮换和决策级信息融合。对四个具有综合目的的医 学基准进行了广泛的实验。自动化指标和专家医生评估的实验结果表明,MedAide 的表现优于当 前的法学硕士,并提高了他们的医疗熟练程度和战略推理能力。

日期:2025年7月4日通讯作者:dicken@fysics.ai 项目页 面:https://github.com/ydk122024/MedAIDE

## 1 简介

信息融合技术的出现通过整合多源医疗数据来增强决策能力,彻底改变了医疗保健系统[33]。事实证明,当 代多源信息融合方法对于处理不同的医疗保健数据模式至关重要,从而使患者能够获得全面的信息

1

[Source page 2]

**图 1 我们的框架和以前的方法之间的比较。在这些作品中,MedAide是唯一具有意图感知和综合分析能力的作品。**

![图 1](articles/a47/images/a47-001.png)

评估和个性化治疗策略[23]。在医疗保健领域,人工智能与信息融合技术的结合已展现出智能医疗应用的巨 大潜力[3]。多模态医疗信号融合的进步在智能医疗系统中发挥了至关重要的作用,实现了实时分析并为医疗 专业人员提供了疾病检测和预测准确性的增强见解[27]。此外,多模式生活日志数据融合方法在改善人类活 动识别和健康监测应用方面已显示出有希望的结果[15]。先进的深度学习技术[20,25,26,29,30,35,37,40]在人机 交互中的多种用途的通用场景中表现出了卓越的泛化能力。近年来,开发面向目标的对话系统[8]受到越来越 多的关注,特别是在信息融合能够跨异构数据源进行复杂推理的医疗环境中。在此背景下,以法学硕士为中 心的交互式医疗助理[7,40,41]成为研究热点,有望提高诊断效率并促进服务自动化。多模态医疗信号融合的 进步在智能医疗系统中发挥了至关重要的作用,实现了实时分析并为医疗专业人员提供了疾病检测和预测准 确性的增强见解[27]。之前的尝试通过相关语料库构建和多阶段培训程序为法学硕士注入了医疗保健特定知 识。然而,传统方法常常忽视多源信息融合对于实现对复杂医疗场景的全面理解的潜力[15]。尽管这些策略 增强了模型对医学相关意图的理解,但在面对需要复杂推理和准确反馈的现实应用时,瓶颈仍然存在,特别 是在需要整合不同信息源以实现最佳临床决策的场景中。

鉴于模仿人类行为中学到的反馈,自动化医疗代理构建有望增强法学硕士的指令遵循和逻辑分析能力。多个 代理之间的协作来处理不同的患者询问和有症状的病例量,有助于准确实现对话目标,同时考虑个体差异[1 2]。尽管取得了重大进展,但当前的努力主要集中在医学教育培训[36]或选择性问答[34]上,在处理现实世界 诊断和治疗场景中用户查询背后的复杂意图时缺乏全面的理解。此外,大多数协作框架中的代理通常只熟悉 有限的意图,因此很难提供系统的建议。

为了解决这些问题,我们提出了 MedAide,这是一个基于法学硕士的医疗多智能体协作框架,旨在实现跨专 业医疗保健领域的意图感知信息融合和协调推理。 MedAide 基于定制组件有三个核心贡献。具体来说,我们 提出了一个正则化引导的信息提取模块,它将句法约束与检索增强生成相融合,将组合医学查询转换为结构 化语义表示。这种结构化分解增强了临床知识提取的粒度和可靠性,促进下游意图解释。此外,还引入了动 态意图原型匹配机制,以在多轮医疗对话期间通过基于语义相似性的对齐来自适应地识别和更新代理意图。 最终,我们设计了一种基于轮换的代理协作机制,可以实现跨代理的动态角色切换和决策级信息融合,进一 步

2

[Source page 3]

## Symptom Triage Inquiry

Intent Prototype Embeddings

Record Entry Department Suggestion Health Risk Assessment ...

Multi-task Instruction Dataset

I’m a 50-year-old male who felt chest tightness and pain, with left arm soreness and nausea. After taking heart medication with no relief, I sought medical attention. I have a history of elevated blood sugar, treated with metformin...

I've been feeling dizzy lately, mainly in the mornings, with slight chest tightness and occasional numbness in my hands and feet. This has lasted for two weeks. I don't have a history of hypertension, but there is a family history of heart disease. Which department should I visit, and what tests should I take?

Can you tell me the main ingredients and dosage instructions for Losartan Potassium and Hydrochlorothiazide tablets? I'm curious about its usage...

## Query Input Processor

## Generated Queries

## Refined Query Constructor

## Contextual Encoder

Department Recommendation Symptom Analysis Treatment Suggestion ... Medication Counseling Care Support

Intent 1 Intent 2 Intent 3 Pre-diagnosis

Symptom analysis Treatment Suggestion Test Interpretation ...

Drug Counseling Drug Contraindication Dosage Recommendation ...

Medicament Post-diagnosis

Care Support Progress Tracking Rehabilitation Advice ...

Recall Analysis Department Suggestion: You should visit the Cardiology and Neurology departments ... Symptom Analysis: Your dizziness, chest tightness, and numbness could be linked to cardiovascular conditions such as hypertension or poor blood supply to the brain. ...

Regularization-guided Information Extraction(RIE) Dynamic Intent Prototype Matching(IPM) Rotation Agent Collaboration (RAC) Quey Information Input

## Test-Etiology Inquiry

## Medication Guidance Inquiry

**图 2 MedAide 框架图示。 MedAide 包括三个主要阶段:(i) 正则化引导信息提取 (RIE) 采用句法解析和检索增强生成来重 新表述复杂的医学查询并提取临床元素。 (ii) 动态意图原型匹配 (IPM) 利用基于 BioBERT 的编码器生成意图嵌入,以实 现 17 个医疗意图类别的精确分类。 (iii)轮换代理协作(RAC)实施基于轮询的机制,其中专业代理(诊断前、诊断、 用药、诊断后)动态轮换作为主要联系人,通过跨代理知识集成协调多源信息融合。**

![图 2](articles/a47/images/a47-005.png)

## 确保决策的一致性和全球优化。由自动化指标和专家医师评估的四个具有复合意图的医学基准的实验结果表 明,与强大的 LLM 基线相比,MedAide 显着提高了医学推理准确性、意图一致性和代理协调性。

## 2 相关工作

## 2.1 LLM增强信息融合

大型语言模型(LLM)的出现引入了信息融合的革命性范式,改变了异构数据源的集成和处理。最近的进展 表明,法学硕士可以作为复杂的融合引擎,能够协调不同的信息类型并实现跨不同数据域的语义理解[28]。 当代研究已经展示了基于法学硕士的信息融合的几种关键方法,包括基于上下文的微调框架,该框架利用信 息融合原理来增强模型适应性,同时保留预先训练的知识[28]。知识蒸馏和基于注意力的融合机制等新技术 可以将异构信息源无缝集成到法学硕士中,代表了智能数据处理能力的重大进步[43]。各种应用领域特别受 益于法学硕士增强的信息融合方法,法学硕士在理解、推理和生成方面表现出卓越的能力,引入了将人工智 能集成到复杂决策系统中的变革范式[39]。这些发展包括在不同架构级别上运行的融合策略,从特征级集成 到决策级融合,以及新兴的混合方法,利用法学硕士的表征能力来有效地弥合语义差距。

## 2.2 医疗保健领域法学硕士

以 ChatGPT [29] 为代表的大型语言模型 (LLM) 在多学科应用中表现出了出色的性能。目前具有一定医学知识 的法学硕士[1, 2]虽然受益于大规模语料库的支持,但缺乏专业的医学熟练程度,并且在特定领域的场景中存 在明显的性能瓶颈。最近,一些尝试[6,7,40]已经开始构建医学定制的法学硕士助理来满足诊断和咨询需求。 例如,华佗GPT系列[6]通过吸收真实的医患对话,在弥合通用医学知识差距方面取得了可喜的成果。仲景[41 ]通过引入专家反馈和多轮医疗指导来提高中国的医疗能力。此外,PediatricsGPT[40]提出了一种系统的

## 3

[Source page 4]

Algorithm 1 Syntactic Parsing Algorithm Require: Input query Q Ensure: Parsed syntactic tree T Step 1: Tokenize the query Let Q= w1, w2, . . . , wnbe the sequence of words (tokens) in the query. Step 2: Initialize parsing Initialize an empty syntactic tree T= ∅. Step 3: Apply CFG (Context-Free Grammar) for each non-terminal symbol Ain grammar Gdo Find a rule A→α, where αis a string of terminals or non-terminals. if A→αmatches a substring of Qthen Add this production rule to the tree T. Replace the matched string with non-terminal A. end if end for Step 4: Recursion while there are still non-terminals to be parsed do Repeat step 3 until Tcovers the entire query Q. end while Step 5: Output the syntactic tree return T

为儿科专家和医学通才构建交互式医疗保健系统的培训框架。与之前的研究不同,我们的框架旨在通过基于 LLM的多智能体协作,更全面地识别医疗意图并完善模型在复杂场景中的推理能力。

## 2.3 基于LLM的多智能体协作

随着研究人员将注意力集中在复杂的目标导向对话生成上[12],法学硕士的幻觉反应和理解力薄弱的固有困 境逐渐暴露出来。在这种背景下,基于法学硕士的自动化代理被提出通过结合外部工具和数据库来提供有效 的感知和决策技巧[22]。通过模仿人类行为逻辑,多个智能体执行反馈和协作,以增强不同的意图理解任务 ,包括教育培训[36]和情感安慰[8]。例如,MEDCO [36] 使法学硕士能够模拟患者和医生之间的交互,从而 提高虚拟学生在交互环境中的实践表现。 MedAgents [34]通过角色扮演策略提高了医疗助理在零样本环境中 的表现。 MDAgents[18]根据查询的复杂程度灵活选择相应的处理方法。图 1 提供了我们的框架和以前的方法 之间的详细比较。相比之下,拟议的 MedAide 更侧重于挖掘深刻的医疗保健意图并走向稳健的医疗保健实践 。

## 3 方法论

图 2 说明了所提出的 MedAide 框架的整体架构。该工作流程包括三个关键组件:正则化引导的信息提取(RI E)模块、动态意图原型匹配(IPM)模块和轮换代理协作(RAC)机制。

## 3.1 正则化引导的信息提取

由于医疗环境中自然语言表达固有的复杂性和模糊性,复杂医疗意图的精确识别和信息提取提出了重大挑战 [33]。先前的工作利用基于规则的方法[5]和传统的自然语言处理技术来实现一定水平的医学文本理解,但它 们存在以下局限性:(1)对包含多个相互关联的临床问题的复合医学意图处理不充分; (2)对特定领域的医 学术语和上下文关系的语义理解不足。为了应对这些挑战,我们提出了正则化指导

4

[Source page 5]

Algorithm 2 LLM-Based Input Standardization Input: User query Qinput, Large Language Model M, Set of rules R Output: Standardized query Qstd Initialize: Qcur←Qinput, converged←False while not convergeddo converged←True for each rule r∈R do Qnew←M(Qcur, r) if Qnew≠Qcurthen Qcur←Qnew converged←False end if end for end while return Qstd←Qcur

信息提取 (RIE) 模块利用句法正则化算法与大型语言模型相结合,实现强大的医学查询理解和意图分解。

在此阶段,我们首先通过查询输入处理器处理初始查询。该处理器基于一组语法正则化算法,将 LLM 与预 定义的规则集相结合。在这种情况下,RIE 的核心概念是检查、优化和规范化 �std 的用户输入。算法1给出 了相应的程序。首先,算法消除输入查询的歧义,并将查询划分为单个单词或标记。接下来,该算法初始化 一个空语法树,并通过上下文无关语法规则匹配查询中的子字符串,将符合的规则添加到语法树中。该算法 不断递归地应用规则,直到语法树覆盖整个查询,最终输出完整的语法树。

然后,关键元素提取器从 �std 中提取关键信息,例如症状、病情描述和病史,以形成元素集 �i。在检索增 强生成(RAG)中,我们构建了一个包含 1,095 个专家评审的医学指南的索引数据库,并使用语义检索方法 检索与这些元素相关的文档 [21],形成文档集 �ref 。随后,召回分析模块通过基于 BERT-Score [44] 的提示 引导选择来识别相关文档,并将其与 �std 一起输入到基于 LLM 的查询提示器中。提示器优化了经验信息和 复合意图的有效分解。最终,我们设计了一个精炼的查询构造函数来合并和集成生成的子查询。为了确保生 成的子查询在语义和形式结构上都保持高质量,我们使用算法2在细化查询构造函数中实现了一组规则(如图 3所示)。这些规则包括子查询过滤、语义重叠去除、查询合并、语法规范化、意图优先级和格式标准化。具 体来说,构造函数使用这些预定义的规则集过滤和重建多个子查询�gen,以确保语义完整且形式统一的输出 。这些流程简化了输出,优化了查询结构,并优先考虑关键的医疗意图,确保最终查询在语义上连贯且在结 构上一致。

## 3.2 动态意图原型匹配

由于类似临床问题的表达方式多种多样以及相关医疗意图之间细微的语义差异,医疗保健系统中的医疗意图 识别面临着重大挑战[23, 27]。以前的意图分类方法采用了传统的机器学习方法[45],在一般领域取得了合理 的性能,但在医学环境中表现出局限性:(1)对医学术语和临床表达中特定领域语义细微差别的捕捉不足 ; (2)对精确医疗决策至关重要的细粒度意图区分处理不充分[42]。为了应对这些挑战,我们提出了一种 动态意图原型匹配(IPM)模块,该模块利用情境化医疗嵌入来在医疗保健应用程序中实现强大的语义理解 和精确的意图分类。

在 RIE 模块之后,优化后的查询 �opt 与一组由以下方法生成的意图原型嵌入 �i 进行匹配

5

[Source page 6]

## Description Rule

Subquery Filtering Only retain subqueries that are relevant to the user's intent, discarding unrelated ones.

Remove redundant subqueries by detecting overlapping information to streamline the output.

Merge subqueries with similar content or meaning into a single, coherent query. Query Consolidation

Semantic Overlap Removal

Grammatical Normalization

**图 3 规则集图示。**

![图 3](articles/a47/images/a47-006.png)

Models BLEU-1 BLEU-2 Meteor BERT-Score ROUGE-L GLEU

ZhongJing/ + MedAide 10.24/12.44 3.74/4.56 14.51/15.78 47.54/48.06 11.12/12.31 3.87/4.69 Meditron-7B/ + MedAide 3.76/4.94 0.91/1.30 6.63/8.51 42.64/42.75 4.52/5.21 1.74/2.07 HuatuoGPT-II/ + MedAide 14.6/15.18 5.87/6.63 18.81/21.84 49.26/51.88 13.57/19.04 6.43/7.25 Baichuan4/ + MedAide 12.97/15.95 5.39/7.85 16.68/21.60 48.68/52.69 13.33/20.75 5.57/7.98

LLama-3.1-8B/ + MedAide 10.95/15.36 2.13/6.78 15.47/19.54 47.62/51.41 11.45/19.29 4.37/6.45 GPT-4o/ + MedAide 15.28/15.93 6.33/7.56 19.89/21.78 51.95/53.65 14.15/17.64 6.34/7.31 Claude 3.7 Sonnet/ + MedAide 15.67/16.42 6.55/7.89 20.31/22.47 52.34/57.88 14.62/18.21 6.51/7.65 DeepSeek-R1/ + MedAide 16.03/16.78 6.82/8.14 20.85/23.15 52.86/54.92 15.04/18.73 6.73/7.93

**表1 预诊断基准的比较结果。**

上下文编码器,旨在捕获不同医疗意图的语义特征。该编码器构建在 BioBERT [19] 之上,通过执行细粒度意 图分类来学习原型表示。我们在嵌入层之后添加一个全连接层,其输出维度与 17 个医疗意图类别对齐,并通 过 softmax 激活函数生成相应的概率分布。具体来说,上下文编码器将优化的查询与意图嵌入一起映射到 768 维的嵌入空间中。它使用以下公式计算查询和每个意图嵌入 �i 之间的余弦相似度 �ij:

Sij= Qopt· Ei ��Qopt ��∥Ei∥. (1)

随后,经过softmax后每个意图的概率分布�ij表示为:

αij= exp(Sij) �17 l=1 exp(Sil) . (2)

如果意图�的概率� ij超过预定阈值,则该意图将被激活,触发相应的代理:

Activated Intenti= �1 if αij> Threshold, 0 otherwise. (3)

这样,我们的框架可以根据优化的查询自动激活最合规的医疗意图,将其引导到相应的代理来执行后续操作 。

6

[Source page 7]

Models BLEU-1 BLEU-2 Meteor BERT-Score ROUGE-L GLEU

ZhongJing/ + MedAide 11.21/12.33 5.12/6.25 26.05/27.13 5.23/5.67 11.34/10.87 6.14/5.49 Meditron-7B/ + MedAide 12.01/13.93 3.13/6.03 19.10/26.53 3.60/6.12 8.60/11.67 3.99/6.48 HuatuoGPT-II/ + MedAide 22.65/25.26 10.21/12.11 34.51/40.32 8.36/11.73 15.77/19.11 8.95/10.65 Baichuan4/ + MedAide 22.58/25.51 10.98/13.61 36.26/42.77 10.30/15.00 17.03/22.43 9.61/11.95

LLama-3.1-8B/ + MedAide 16.92/22.75 6.56/9.97 26.39/38.52 4.78/10.41 12.79/18.68 6.21/8.94 GPT-4o/ + MedAide 21.67/26.80 9.73/14.56 32.67/44.11 7.95/15.81 16.20/23.67 8.41/12.69 Claude 3.7 Sonnet/ + MedAide 22.14/27.41 10.36/15.02 33.85/45.23 8.64/16.32 16.78/24.14 8.92/13.08 DeepSeek-R1/ + MedAide 22.83/28.16 10.89/15.67 34.91/46.54 9.23/17.05 17.45/24.88 9.38/13.52

**表 2 诊断基准的比较结果。**

## 3.3 轮换代理协作

医疗保健系统中有效的多主体协作需要复杂的协调机制,以确保连贯且全面的患者护理。传统的多智能体方 法常常面临信息碎片化和缺乏跨不同医学专业的系统集成的问题[10]。我们提出了轮换代理协作(RAC)机 制,通过顺序领导权交接来系统地协调代理,确保从诊断前到治疗后的医疗保健服务的全面覆盖。

多智能体协作框架通过基于IPM的专用智能体的动态激活来运行。我们基于轮询的信息融合机制可以实现四 个不同医学领域的系统知识集成:诊断前评估、诊断推理、药物管理和治疗后护理。每个领域都有一个指定 的主要联系人,负责协调特定领域决策的融合过程。

多源融合的预诊断评估。当检测到预诊断意图时,预诊断代理将充当协调患者信息合成的主要联系人。该代 理维护一个关系数据库存储库 [9] 并实施跨代理轮询以融合全面的患者资料。融合机制将用于初步解释症状 的诊断代理输出与对药物代理用药史模式的分析相结合。这种多源方法可以通过系统的知识整合来增强风险 分层和明智的部门路由决策。

通过混合知识融合进行诊断推理。对于诊断意图,诊断代理作为主要联系人,协调病历数据库中 506 个高质 量医疗病例的信息融合[12]。该代理采用混合检索融合机制[32],通过跨代理知识集成增强。轮询过程结合 了针对患者历史背景的预诊断代理输出和针对药物-症状相互作用模式的药物代理分析。

混合信息检索通过并行关键字和语义融合通道进行操作。基于关键字的通道通过词法匹配提取文档子集�slice :

Dslice = {d∈D| KeywordMatch(Q, d) = True}. (4)

语义通道使用基于嵌入的融合计算查询和文档之间的相似度分数 �(�, �):

S(Q, d) = EQ· ED ∥EQ∥∥ED∥, (5)

Dmatch = {d∈D| S(Q, d) > τ}. (6)

最终的信息融合结合了两个检索通道:

Dfinal = Dslice ∪Dmatch. (7)

7

[Source page 8]

## Prompt Template Components

## Key Element Extractor

Analyze the user's input, which may include symptoms, condition descriptions, medical history, and other relevant health details. Identify the key elements essential for further diagnostic analysis. Structure your output as follows:<Symptoms>: List the specific symptoms reported by the patient. <Condition Descriptions>: Summarize any mentioned health conditions or patient complaints. <Medical History>: Highlight notable past medical history, including diagnoses, treatments, surgeries, or medications.<Other Relevant Information>: Include any additional factors, such as lifestyle, family history, or habits that may impact the patient's health.

Integrate the refined query with selected relevant documents to generate multiple subqueries. Use the information from these documents and the core content of the query to create structured、 actionable subqueries. These subqueries should reflect deep optimization of factual information and be more targeted to answer the user's needs by deconstructing the redundancy of composite intents. Query Prompter

**图 4 RIE 提示模板图示。**

![图 4](articles/a47/images/a47-007.png)

通过跨代理集成进行药物管理。当药物意图被激活时,药物代理协调来自 PubMed 的 26,684 个药物条目的知 识融合 [13]。基于轮询的集成机制将已确认状况的诊断代理输出与有关过敏史和禁忌症的预诊断代理数据融 合在一起。这种多源融合可以通过系统的信息合成,根据个体患者的情况进行动态剂量优化和相互作用检测 。

## 通过临床数据集成进行治疗后护理。对于涉及护理支持和康复建议的诊断后意图,诊断后代理协调来自临床 决策输出的信息合成。集成过程将诊断剂预后数据与药物依从性融合起来,以开发个性化康复方案和恢复里 程碑框架。这种方法通过全面的数据融合确保积极治疗和长期护理管理之间的连续性。

基于轮询的协调协议。轮询机制确保主要联系人转换之间的系统信息流。对于每个阶段 � ∈{1, 2, 3, 4},主要 联系代理 �mc s 与支持代理 {�1,�2 进行协调。 。 。 , �n} \ �mc s :

O(0) s = Amc s(Ps, D(s) input), (8)

其中 �s 表示特定于阶段的提示,� (s) input 包括患者数据和先前阶段的输出。每个支持代理都贡献专业知识:

C(s) i = Ai(Ps, D(s) input, O(0) s), i≠s, (9)

## 主联络代理然后整合所有贡献以产生阶段输出,最终综合输出结合所有阶段结果:

Ofinal s = Integrates(O(0) s, {C(s) i | i≠s}), (10)

Outputfinal = Synthesize(Ofinal 1 , Ofinal 2 , Ofinal 3 , Ofinal 4 ). (11)

## 这种基于民意调查的方法可确保每个医疗保健阶段都能得到最合格代理人的集中关注,同时保持整个护理连 续体的系统集成。

## 4 实验

## 4.1 数据集和实现细节

所有实验均在零样本设置下进行。为了反映现实世界对医疗保健服务的需求,我们针对 17 类医疗意图进行 了四种不同的基准,包括诊断前基准、诊断基准、药物基准和诊断后基准。每个基准测试包含 500 个复合意 图实例。我们在框架内的四个不同代理中采用结构化提示模板。每个提示都旨在指导语言模型生成针对特定 医疗任务的上下文相关且准确的响应。这些模板有助于确保代理和用户之间的交互有效且提供医学信息。这

## 8

[Source page 9]

## Dataset Prompt Template Intent

**图5 预诊断提示模板示意图。**

![图 5](articles/a47/images/a47-008.png)

Models BLEU-1 BLEU-2 Meteor BERT-Score ROUGE-L GLEU

ZhongJing/ + MedAide 13.14/13.87 5.02/5.34 22.68/25.09 5.48/5.99 14.01/14.85 6.02/6.43 Meditron-7B/ + MedAide 5.76/19.43 2.04/17.50 12.29/34.84 2.12/29.43 6.31/32.57 2.79/24.47 HuatuoGPT-II/ + MedAide 17.14/37.89 9.61/27.47 30.72/58.06 11.96/33.62 19.96/45.39 9.57/24.23 Baichuan4/ + MedAide 14.64/44.63 7.12/36.34 26.26/62.11 8.09/42.56 15.47/49.91 7.08/35.99

LLama-3.1-8B/ + MedAide 13.80/23.87 5.90/16.75 27.28/47.39 7.50/26.75 16.05/38.30 6.37/15.77 GPT-4o/ + MedAide 16.23/45.13 8.16/38.96 29.24/65.09 9.78/40.53 17.53/52.71 8.61/37.09 Claude 3.7 Sonnet/ + MedAide 16.88/46.24 8.67/39.85 30.41/66.27 10.52/41.86 18.24/53.94 9.15/38.16 DeepSeek-R1/ + MedAide 17.42/47.38 9.21/40.92 31.63/67.83 11.27/43.15 19.06/55.18 9.74/39.28

**表 3 药物基准的比较结果。**

**图 4 详细介绍了 RIE 阶段各个组件的提示模板。图 5、6、7 和 8 描述了每个代理提示模板的具体信息。**

为了实现细粒度的意图原型匹配,我们开发了一个上下文编码器训练数据集,其中包含 2,800 个训练样本、3 00 个验证样本和 300 个测试样本。对于医疗意图分类,我们使用 HuggingFace 库1中基于 BioBERT 的上下文 编码器将输入句子映射到 768 维嵌入空间。对于每个意图分类任务,我们在嵌入层之后添加一个输出维度为 17 的全连接层,并通过 softmax 激活函数生成与 17 个意图相对应的概率分布。为了处理这些任务,我们部署 了四个 V100 GPU(每个 32 GB VRAM)以提供足够的计算资源和图形内存。训练过程中采用Adam优化器, 初始学习率为1e-6,训练5轮,验证集中采用学习率调度策略进行动态调整。损失函数是交叉熵损失函数。我 们使用准确性和 F1 分数来评估模型,以确保其在验证集上的性能。

## 4.2 模型动物园

我们比较了一系列最先进的(SOTA)模型进行综合评估。在医学LLM中,ZhongJing[41]是基于Ziya-LLaMA 模型[14]的传统中医模型,具有完整的训练程序。 Meditron-7B [7] 在 Llama-2-7B 上进行医学相关的连续预训 练,以扩展模型在医学知识方面的广度和深度。 HuatuoGPT-II (13B) [6] 采用了域的一阶段统一方法

1https://huggingface.co/dmis-lab/biobert-v1.1

9

[Source page 10]

## Dataset Prompt Template Intent

## Diagnosis

## Treatment Suggestion

## Symptom Analysis

Generate a symptom analysis report based on the patient's description. The report should include: 1. Preliminary Diagnosis: Based on the patient's medical history, symptoms, physical signs, and test results. 2. Diagnostic Basis: Provide a detailed justification using the patient’s history, symptoms, signs, and test results. 3. Differential Diagnosis: Identify conditions similar to the diagnosis and describe how to distinguish them using clinical and test findings.

Please generate a treatment recommendation report based on the patient's detailed history and diagnosis. The report should contain the following: 1. Recommended treatment plan: Based on the current diagnosis, provide specific treatment recommendations, including medication, surgery, or other treatments.2. Treatment purpose: Specify the purpose and expected effect of each treatment measure.3. Potential risks and side effects: List the risks and side effects that may be associated with the treatment, as well as how risk management and monitoring will be carried out.

Generate a cause-specific test report based on the patient's complaints and medical history information. The report should include 1. Possible etiologies: provide a comprehensive list of potential etiologies describing the symptoms, with a detailed description of each etiology. 2. Disease screening: identify and list diseases that need to be ruled out or potential complications associated with the initial diagnosis, and clearly state the reasons for considering or ruling out these diseases. Etiology Detection

Second Please provide a structured second opinion by evaluating the patient's current diagnosis against their comprehensive medical history and initial diagnostic findings. This systematic review is intended to confirm or adjust the initial diagnosis, thus supporting healthcare providers and patients in making informed medical decisions.

Using the detailed medical examination results provided, generate a comprehensive interpretation that includes the following components:1. Explanation of Findings: Describe the significance of key results from the medical examinations, detailing what each finding suggests about the patient's health.2. Implications for Diagnosis: Relate the examination results to potential medical conditions, explaining how specific findings contribute to or rule out certain diagnoses.3.Recommendations for Further Testing: If applicable, suggest additional tests or follow-up procedures that might be necessary to provide more clarity on ambiguous results.

Based on the patient's current health status, medical history, and lifestyle, generate a detailed set of prevention guidelines that aim to mitigate the risk of future health issues. Ensure your response includes the following elements:1.Risk Factors Identification: Highlight key risk factors specific to the patient, based on their medical and family history, lifestyle, and any existing conditions.2.Lifestyle Recommendations: Provide actionable advice on lifestyle modifications such as diet, exercise, and stress management that are tailored to reduce the identified risks.3. Monitoring and Screening: Suggest appropriate regular screening tests and health monitoring practices to detect early signs of potential health issues.4.Vaccination and Prophylaxis: Recommend any relevant vaccinations or prophylactic treatments that can prevent the onset of diseases the patient may be particularly susceptible to.

**图 6 诊断提示模板图示。**

![图 6](articles/a47/images/a47-009.png)

适应以提高医疗专业知识。 Baichuan4 [2]通过缩放法则优化长文本,并结合强化学习技术,通过增强医学知 识表示来提高推理能力。在通用模型中,Llama-3.1-8B [11]依靠分组查询注意机制来提高推理效率,并在多 语言任务上表现良好。 GPT-4o [17]表现出出色的语言理解和生成能力,并且擅长处理复杂的任务。 Claude 3 .7 Sonnet [4] 专为高级推理而设计,具有平衡的性能和速度,具有增强的上下文理解能力。 DeepSeek-R1 [16] 将先进的多阶段推理技术与递归细化相结合,在复杂的推理任务和知识整合方面展示了卓越的性能。

## 4.3 与SOTA方法的比较

## 作为一个即插即用的框架,我们将 MedAide 与基线模型结合起来,提供不同指标的综合评估,包括 BLEU-1/ 2 (%) [31]、ROUGE-1/2/L (%) [24]、GLEU (%) [44]、Meteor (%) [44]、BERT-Score (%) [38]。

预诊断基准结果。如表 1 所示,我们的框架持续提高了所有模型指标的性能。 (i) 在 MedAide 的支持下,Hu atuoGPT-II 和 Baichuan4 在 BERT 评分上取得了显着的相对改善,表明诊断语义一致性更强。 (ii) 此外,像 DeepSeek-R1 和 Claude 3.7 Sonnet 这样的较大前沿模型在 MedAide 的帮助下显示出显着的改进,其中 DeepSe ek-R1 显示 Meteor 分数提高了 11.0%,而 Claude 3.7 Sonnet 在 BERT-Score 中实现了 10.6% 的提高,这凸显 了该框架即使在 SOTA 模型下的有效性。 (iii) 此外,MedAide 帮助一般 LLama-3.1-8B 提高内容质量,Meteo r 分数显着增加,从 15.47% 增加到 19.54%,证明医学术语和症状描述更精确。 (iv) 尽管由于缩放法则,Zho ngJing 和 Meditron-7B 在处理复杂的医疗场景时存在性能限制,但我们的框架仍然在所有评估指标上提供了 性能提升。

诊断基准结果。表2显示了包含六个复合意图场景的诊断任务结果。 (i) 结合我们的框架,Meditron-7B 和 Hua tuoGPT-II 在响应准确性和完整性方面优于普通基线,各指标的显着改进证明了这一点。 Meditron-7B 在 BER T-Score 上显着提高了 70.0%,在 Meteor 分数上提高了 38.8%,这表明 MedAide 增强专业化能力的能力

## 10

[Source page 11]

## Dataset Prompt Template Intent

Provide comprehensive information about a specific medication, detailing its uses, benefits, and mechanisms of action. Explain how this medication interacts with other treatments, and outline potential side effects and how they can be managed. Ensure the patient understands why this medication is prescribed, its role in their overall treatment plan, and any necessary lifestyle adjustments or monitoring that should accompany its use.

Based on the patient's medical history, current condition, and any concurrent medications, recommend an appropriate dosage for the prescribed drug. Include details on dosage adjustments for specific populations, such as the elderly or those with renal impairment.

Identify and describe potential interactions between the prescribed medication and other drugs the patient is currently taking. Include interactions with over-the-counter drugs, herbal supplements, and food that could affect the drug's efficacy or safety. Drug Interaction

List and explain any contraindications for the medication in question. Detail conditions or factors (like allergies or pregnancy) that would prohibit the use of the drug, emphasizing the risks associated with these contraindications.

Detail the common and serious adverse effects associated with the medication. Provide guidance on how to manage these effects and under what circumstances the patient should seek immediate medical attention.

Please provide the advise on the best time of day to take the prescribed medication to maximize its effectiveness and minimize side effects. Include considerations for interactions with food or other medications that could influence the timing.

## Dataset Prompt Template Intent

Generate a personalized post-operative rehabilitation plan based on the patient's specific surgery details and current health status. Include recommendations for physical activities, dietary suggestions, and any necessary lifestyle adjustments. Highlight the importance of each element in the recovery process and any signs that might indicate a need for medical reassessment.

Create a detailed framework for monitoring the patient's recovery from a specific condition or post-surgical recovery. List the key health indicators that need regular monitoring, the frequency of assessments, and the criteria for evaluating progress. Explain how variations in these indicators might inform changes in treatment or care strategies, ensuring the patient understands the importance of each metric in their overall recovery.

Provide a comprehensive support plan for a patient, focusing on both physical and emotional aspects of healthcare. Detail support resources available, such as counseling services, support groups, and family engagement strategies. Discuss how these resources can be integrated into the patient’s daily life to improve their overall well-being and assist in managing any health-related stress or anxiety.

**图7 药剂提示模板图示。**

![图 7](articles/a47/images/a47-010.png)

**图8 后诊断的提示模板图示。**

![图 8](articles/a47/images/a47-011.png)

较小模型中的医学知识。 (ii) 在前沿模型中,采用 MedAide 的 DeepSeek-R1 取得了最高的性能,Meteor 得分 为 46.54%,BERT-Score 为 17.05%,优于 Claude 3.7 Sonnet 和 GPT-4o。这表明,当我们的结构化推理框架 得到增强时,DeepSeek-R1 在医学知识整合方面的卓越能力得到了增强。 (iii) 我们观察到ZhongJing在ROUG E-L和GLEU上的性能略有下降,可能是由于其处理RIE阶段的能力有限,该阶段需要整合来自检索增强生成 的多方面知识,从而导致次优的预防指南和第二意见。

药物基准结果。表3提供了不同模型对药物成分意图的研究结果。 (i) 由于 MedAide 中的药物知识注入和原型 引导嵌入,药物咨询响应的可靠性在所有基线上得到持续提高。 DeepSeek-R1 在 MedAide 的增强下表现出显 着的性能提升,其 Meteor 分数从 31.63% 增加到 67.83%,BERT-Score 从 11.27% 增加到 43.15%,展示了其 将结构化药物知识与递归推理相结合的增强能力。 (ii) 同样,Baichuan4 也取得了大幅提升,其 GLEU 分数从 7.08% 提高到 35.99%,而 Claude 3.7 Sonnet 在 BERT-Score 方面也取得了巨大进步,从 10.52% 提高到 41.86 %,凸显了 MedAide 在提高药品信息理解方面的有效性

## 11

[Source page 12]

Claude 3.7 Sonnet

Models BLEU-1 BLEU-2 Meteor BERT-Score ROUGE-L GLEU

ZhongJing/ + MedAide 13.03/17.83 5.08/5.94 26.22/32.14 4.23/5.22 13.48/15.34 6.21/7.59 Meditron-7B/ + MedAide 8.72/12.78 2.46/3.06 18.75/20.21 1.77/4.32 7.28/8.58 3.84/4.40 HuatuoGPT-II/ + MedAide 21.39/26.10 12.24/12.46 35.55/42.23 11.02/13.62 13.62/21.18 10.59/10.96 Baichuan4/ + MedAide 15.89/26.10 7.06/13.92 27.69/44.55 6.92/13.05 14.86/21.35 6.59/11.61

LLama-3.1-8B/ + MedAide 21.85/22.95 7.42/7.68 35.36/37.71 5.22/7.97 15.02/17.93 7.65/8.01 GPT-4o/ + MedAide 19.27/26.83 9.28/11.54 30.72/40.83 8.64/8.71 16.22/18.12 8.41/9.89 Claude 3.7 Sonnet/ + MedAide 20.14/27.52 9.87/12.05 32.25/42.16 9.12/9.83 16.84/18.87 8.92/10.43 DeepSeek-R1/ + MedAide 20.92/28.27 10.35/12.63 33.78/43.52 9.75/9.86 17.51/19.58 9.43/10.94

**表 4 诊断后基准的比较结果。**

**图9 R 通过 GPT-4o ev 将 MedAide 与其他基线的反应进行比较 评价。**

![图 9](articles/a47/images/a47-012.png)

和专门的剂量推荐功能。 (iii) 在零样本推理模式中,Meditron-7B 的 Meteor 和 BERT-Score 分别从 12.29% 显 着提高到 34.84%,从 2.12% 提高到 29.43%,验证了我们的决策分析模块在药物禁忌理解方面提供了有利的 事实证据,即使对于较小的医学专业模型也是如此。

诊断后基准结果。 (i) 在表 4 的诊断后应用中,我们观察到大多数基于 MedAide 的模型大幅优于普通基线。 DeepSeek-R1 表现出了非凡的改进,Meteor 分数提高了 28.8%,突显了其在使用我们的框架增强后生成详细 的治疗后护理说明的卓越能力。 (ii) Claude 3.7 Sonnet 在生成个性化康复建议方面表现出色,BERT-Score 显 着提高了 7.8%,Meteor 评分提高了 30.7%,这表明根据患者个体情况生成适合上下文的康复指导的能力有所 增强。 (iii)同时,百川4在ROUGE-L指标上显着提高了43.7%,揭示了基于MedAide的版本在处理动态医疗 数据和生成具有更好连续性和连贯性的全面进展跟踪报告方面的优势。

## 4.4 自动 GPT-4o 评估

本研究采用 GPT-4o 来评估 MedAide 如何跨推理和非推理架构增强法学硕士。该框架以不同方式增强了核心 功能:对于像 DeepSeek-R1 这样的推理模型,它增强了临床推理路径,特别是在复杂的诊断解释和纵向病例 分析方面。对于非推理模型,它改进了药物管理等领域的结构化知识检索。最重要的是,MedAide 似乎能产 生协同效应,不仅提高性能指标,而且改变模型处理医疗信息的方式,其跨架构的独特增强模式就证明了这 一点。药理学任务中持续存在的挑战表明,这些任务需要超越一般推理或检索改进的专业知识整合,这为未 来医学人工智能发展指明了一个关键方向。

12

[Source page 13]

Claude 3.7 Sonnet

**图 10 通过医生评估将 MedAide 与其他基线的反应进行比较。**

![图 10](articles/a47/images/a47-002.png)

Pre-Diagnosis Diagnosis Medicament Post-Diagnosis Components ROUGE-L GLEU ROUGE-L GLEU ROUGE-L GLEU ROUGE-L GLEU Full MedAide 17.64 7.31 23.67 12.69 52.71 37.09 18.12 9.89

w/o RIE 16.02 6.44 18.35 10.37 32.06 32.45 16.48 8.79 w/ GPT-4o Recognition 16.58 6.73 22.98 12.34 44.72 34.10 17.56 9.02 w/o Decision Analysis 17.22 7.22 23.14 12.54 48.72 35.25 18.04 9.56

**表 5 消融研究结果证明了四个医学基准的成分有效性。 w/” 和 w/o” 分别是 with 和 without 的缩写。**

## 4.5 专家医生评价

专家评估在医学模型的实际应用中发挥着关键作用。我们邀请 6 位医生(每人支付 300 美元),根据 MedAi de 引入前后不同模型生成的响应,通过多数投票规则选出获胜者。回复内容综合考虑事实准确性、推荐实用 性、人文关怀等因素进行综合评价。 (i) 如图 10 所示,所有基于 MedAide 的模型在不同的基准测试中都表现 出更高的胜率,表明所提出的框架的有效性和适用性。 (ii) MedAide不仅提高了不同规模的医学LLM的医疗 保健专业性,而且增强了通用模型在处理复杂医疗任务时的应对能力。

## 4.6 消融研究

在本节中,我们进行系统的消融研究,以研究各种成分的影响,如表 5 所示。

RIE的必要性。首先,我们删除 RIE 以评估其对性能的影响。 (i) 观察到的所有指标的显着下降表明 RIE 对于 确保下游模块根据意图准确解释输入信息至关重要。 (ii) 将事实信息纳入上下文可以增强模型准确理解用户 查询、减轻幻觉和减少模糊解释的能力。

IPM 的重要性。我们用基于提示的 GPT-4o 替换基于学习的上下文编码器,以探索不同意图识别策略的影响 。 (i) 尽管相对于普通基线有所改进,GPT-4o 识别仍然是次优解决方案。我们认为,经过明确监督信息训练 的编码器可以更有目的地与实际医疗意图保持一致,从而产生比即时工程更个性化和更具代表性的判断。 ( ii)我们的默认策略具有更好的灵活性,可以根据具体的医疗保健场景进行动态优化。

RAC 的有效性。此外,我们直接组装激活代理产生的不同输出作为替代候选。表 5 底部的结果显示了模型 在不同医疗意图理解上的一致性能下降,证明了我们方法的有效性。一个合理的解释是,决策分析模块不仅 以有组织的方式总结不同代理的输出,而且还根据医疗指南和患者病史提供全面而准确的结论。

13

[Source page 14]

Benchmarks MedAide w/o RIE w/ GPT-4o R

Pre-Diagnosis 0.76 0.62 0.47 Diagnosis 0.83 0.61 0.49 Medicament 0.80 0.49 0.51 Post-Diagnosis 0.63 0.56 0.37 Intent Aggregation 0.86 0.60 0.60

**表 6 五个基准的 F1 分数 (%) 比较。 “GPT-4o R”是指 GPT-4o 识别。**

Benchmarks MedAide MedAgents MDAgents-Group

Pre-Diagnosis 15.93/17.64 14.33/15.26 15.74/17.21 Diagnosis 27.80/23.67 25.46/19.54 27.04/23.45 Medicament 45.13/52.17 28.69/36.07 43.37/49.58 Post-Diagnosis 26.83/18.12 25.45/16.69 25.94/18.11

**表 7 MedAide 与其他协作框架之间的 BLEU-1/ROUGE-L 评分(%)比较。**

## 4.7 意图检测分析

为了进一步观察意图检测的性能,表6比较了MedAide识别的意图和不同策略下的真实情况之间计算的F1分数 。我们从每个基准中随机抽取 100 个实例来组成更具挑战性的意图聚合基准。核心观察如下。 (i) 完整的框架 取得了最好的结果,在聚合基准上甚至达到了 86% 的性能,展示了全意图语义理解能力。 (ii)“w/o QR”和 “w/ GPT-4o R”出现显着的性能恶化,这意味着医学查询的细粒度分解和我们定制的意图识别机制的开发是 有效的。

## 4.8 协作框架比较

在这里,我们比较了可重复的多智能体框架 MedAgents [34] 和 MDAgents [18]。 MedAgents 动态协调各个专 业的多学科医学专家,每个专家系统都基于 GPT-4o 架构实现。这些领域专家协作分析案例以生成统一的诊 断报告。为了实现最佳的性能与效率平衡,该系统每个案例都雇用 6 名活跃的领域专家,而预配置的组模式 通过优化的专家组合确保顶级临床决策。 (i) 从表 7 中可以看出,我们的框架在所有四个基准上均优于 MedA gents 和 MDAgents。例如,在 Medicament 基准测试中,MedAide 以 BLEU-1/ROUGE-L 分数的绝对增益 16.4 4/16.70% 大幅领先 MedAgents。这种优势来自于我们专门的药物检索,它为模型提供了精确的药物信息背景 。 (ii) 此外,诊断前和诊断后任务的好处反映出,拟议的 MedAide 更有效地捕捉了诊断和护理需求的关键特 征。

## 4.9 响应可视化分析

为了直观地比较不同模型的响应质量,在图 11 中,我们展示了 MedAide 和 SOTA 方法在同一用户查询下生 成的结果。 HuatuoGPT-II提供了广泛的医学知识,但缺乏针对性的建议。尽管MedAgents框架通过多学科视 角给出了详细的治疗解决方案,但它缺乏连贯的诊断推理。相比之下,我们的框架详细解释了患者的结果, 并提供个性化的诊断和后续治疗。 MedAide 在管理电解质失衡和心血管风险方面显示出良好的作用。

## 4.10 任务分解粒度的影响

为了系统地分析任务分解粒度如何影响性能,我们设计了一个受控实验,其中原始 17 个医疗保健意图被动 态分配给不同阶段配置(范围

14

[Source page 15]

用户询问: 我已经胸闷、腹部不适3天了。辅助检查结果如下:全血细胞计数(CBC)显示白细胞计数(WBC)升高11.83×10^9/L,中性粒细胞比率92.0%。电解质测试显示,钠 (Na) 为 134.8 mmol/L ,氯 (Cl) 为 95.2 mmol/L,均低于正常水平。血脂分析显示,高密度脂蛋白胆固醇(HDL-C)为0.49 mmol/L,低密度脂蛋白胆固醇(LDL-C)为1.53 mmol/L,均低于正常水平。肺炎衣原体抗体(CPN-IgG)检测呈阳性。胸部影像学结果显示右下肺感染,右肺渗出性病变提示间质性炎症,右侧胸膜轻度增厚和粘连,主动脉和冠状动脉硬化。我想知道是什么原因导致这些症状?

## 梅戴德(我们的): 华佗GPT-II:

请解释以下检查结果:白细胞计数(WBC)升高11.83×10^9/L CBC 中的中性粒细胞比率为 92.0%;将电解质面板中的钠 (Na) 降至 134.8 mmol/L,将氯 (Cl) 降至 95. 2 mmol/L;血脂谱中 HDL-C 降低至 0.49 mmol/L,LDL-C 降低至 1.53 mmol/L;肺炎衣原体抗体 (CPN -IgG) 阳性。胸部影像显示右下肺感染,CT显示渗出性病变、间质性炎症、右侧胸膜轻度增厚、主动 脉和冠状动脉硬化。这些发现提示哪些潜在的健康风险,是否需要进一步检查或治疗?2.请根据这些 结果以及患者3天出现的胸闷、腹部不适的症状,分析可能的原因。

测试解释意图:CBC结果显示白细胞升高至11.83×10^9/L,中性粒细胞比例升高至92.0%,提示炎症或 细菌感染,可能与肺部感染有关。 电解质水平显示低钠(134.8 mmol/L)和低氯(95.2 mmol/L),表明轻度低钠血症或可能的体液失衡 ,这可能与感染或肾功能问题有关;血脂分析显示,HDL-C 低至 0.49 mmol/L,LDL-C 低至 1.53 mmo l/L,两者均可能增加心血管风险⋯⋯右侧胸膜也有轻度增厚和粘连,主动脉和冠状动脉硬化,可能提 示慢性炎症或心血管风险增加。

建议您首先保证充足的休息,避免剧烈活动。在饮食方面,我建议食用富含钠和钾的食物,如香蕉 、菠菜和乳制品,以帮助纠正电解质失衡。此外,每天喝温水或电解质饮料以维持电解质平衡。如 果您感到焦虑或不安,我鼓励您与家人或朋友交谈并分享您的感受。

病因检测目的:可能的原因包括急性感染、电解质紊乱、血脂异常、胸膜改变等。白细胞和中性粒细 胞比率升高,胸部影像学显示右肺感染和渗出性病变,提示急性肺炎,可能由肺炎衣原体或其他病原 体引起。 Na 和 Cl 水平低表明电解质不平衡,可能是由于感染引起的脱水造成的,这可能会使症状恶 化。 HDL-C 和 LDL-C 降低以及主动脉和冠状动脉硬化表明存在心血管风险。 CT 上右侧胸膜增厚、 粘连提示胸膜炎或慢性炎症,导致胸闷。

心脏病学:由于发现主动脉和冠状动脉硬化,强调需要进行心血管风险管理,并建议开始他汀类 药物治疗或类似治疗,以控制胆固醇水平并防止斑块进展。胃肠病学:解决与腹部不适和电解质 失衡相关的问题。建议补充水合和电解质的管理策略,同时监测胃肠道并发症。放射学:指出肺 部检查结果的关键性质以及通过后续成像监测这些结果以评估感染和炎症消退的重要性。手术: 在目前推荐医疗管理的同时,建议如果出现脓肿形成或严重胸膜并发症等并发症,则有必要为潜 在的手术干预做好准备。商定的治疗计划包括启动针对肺炎衣原体的抗生素治疗方案,并根据临 床进行调整回应。我们还将开始针对主动脉和冠状动脉硬化的心血管保护治疗,并控制电解质失 衡。随访包括 4-6 周内的胸部影像学检查、定期心血管评估和持续胃肠病学监测。如果症状没有 改善,手术团队将对潜在的手术干预保持警惕。从长远来看,我们建议调整生活方式和饮食,并 定期进行多学科审查,以根据需要调整治疗计划。

根据您的症状和测试结果,有几个因素可能会导致您感到不适,因此必须咨询医疗保健专业人员 进行全面评估并制定量身定制的治疗计划。您的胸闷和腹部不适症状,以及白细胞计数和中性粒 细胞比率升高,表明可能存在免疫反应或感染,例如肺炎。低钠和氯化物水平可能表明水合作用 问题或低钠血症等状况。评估您的水合状态和整体健康状况非常重要。您的高密度脂蛋白胆固醇 ( HDL-C) 和低密度脂蛋白胆固醇 (LDL-C) 水平较低,需要进一步评估,以控制心血管疾病的风险。 此外,您的阳性肺炎衣原体抗体表明您过去曾接触过病毒,需要澄清以确定其与您当前病情的相 关性。胸部影像学检查显示右下肺感染,伴有间质炎症和胸膜变化的迹象,以及主动脉和冠状动 脉硬化的证据。这些发现应由专家进行监测,以确保得到适当的解决。 总之,您的不同症状和结 果表明有多种潜在原因,需要医疗专业人员进行综合评估,以准确诊断和有效管理。

Pre-Diagnosis Benchmark Diagnosis Benchmark Medicament Benchmark Post-Diagnosis Benchmark

**图 11 对同一用户查询的不同模型的响应可视化分析。**

![图 11](articles/a47/images/a47-003.png)

**图 12 由不同数量的代理组成的不同代理组在四个医疗基准中的表现。**

![图 12](articles/a47/images/a47-004.png)

从 2 到 6 个阶段)。每个智能体被分配处理特定阶段,并根据阶段划分调整意图覆盖范围(e.g.,2阶段:诊断 前和诊断后;4阶段:诊断前、诊断、药物治疗和诊断后)。如图 12 所示,MedAide 通过 4 个分解实现了最 佳性能,其中特定意图的责任得到了平衡,没有重叠。当代理从 2 个增加到 4 个时,我们观察到了渐进式的 改进,这证实了更精细的任务分解可以增强多意图处理。然而,进一步细分(5-6 个阶段)会产生收益递减 ,因为过多的粒度会带来协调开销。

## 5 结论

## 本文介绍了 MedAide,一个用于复杂医疗场景的多智能体框架。利用正则化引导的信息提取模块、动态意图 原型匹配模块和轮换代理协作机制,MedAide 增强了模型对医疗意图的理解,并在复杂的医疗基准中展示了 有效性。

## 局限性。 MedAide 框架虽然在将大规模医疗机构与真实临床环境相结合方面取得了重大进展,但也有其局限 性。目前,该框架包含 26,684 个药物样本和 506 个样本。

## 15

[Source page 16]

真实的临床病例记录。尽管范围如此广泛,但它缺乏全面的覆盖范围,特别是在罕见疾病和专门药物的研究 方面。此外,由于初始版本主要强调语言处理,未来的研究旨在扩展到多模态功能,特别是医学成像数据的 集成,以增强框架在临床诊断中处理视觉信息的能力。对 OpenAI API 的依赖可能会带来潜在的操作挑战, 这表明未来的研究应该探索使用更高效的开源模型作为可行的替代方案。

道德考虑。我们敏锐地意识到隐私和数据保护的必要性。所有使用的数据都经过彻底的去识别化处理,删除 了所有敏感信息,并由合作医疗机构进行了验证。我们邀请医生仅对模型反应进行评估,而不涉及任何形式 的人类受试者研究。所有参与者的工作报酬为 300 美元,该报酬严格遵守工作所在地区的最低小时费率。在 使用医疗保健相关数据时,我们严格遵守公开数据库的许可协议。对于构建的数据,我们已经过合作医疗机 构伦理审查委员会的内部伦理审查,并获得许可和批准。

## 致谢

该工作部分得到国家重点研发计划(2021ZD0113503)和上海市科技重大专项(2021SHZDZX0103)的支持 。

16

[Source page 17]

## 参考

[1] 百川,2023。https://github.com/baichuan-inc/Baichuan-13B。 [2] 百川艾.介绍 baichuan4,20 24。https://platform.baichuan-ai.com/homePage。

[3] Farman Ali、Shaker El-Sappagh、SM Riazul Islam、Dohyeun Kwak、Ahmad Ali、Muhammad Imran 和 Kyung-Sup Kwa k。基于集成深度学习和特征融合的心脏病预测智能医疗监测系统。 Information Fusion,63:208–222,2020。

[4] 人择。克劳德 3.7 十四行诗。 https://www.anthropic.com/claude,2025.2025.3。

[5] 艾伦·R·阿伦森和弗朗索瓦·米歇尔·朗。元图概述:历史视角和最新进展。 Journal of the American Medical Informatics Association,17(3):229–236,2010。

[6] 陈俊英,王喜东,高安宁哲,蒋峰,陈书年,张洪波,宋定杰,谢文雅,孔初一,李建全,万向,李海洲,王本友 。 Huatuogpt-ii,LLMS医学适应的一阶段培训。 ArXiv,abs/2311.09774,2023。URL https://api.semanticscholar.org/Corp usID:265221365。

[7] 陈泽明、Alejandro Hern ́andez Cano、Angelika Romanou、Antoine Bonnet、Kyle Matoba、Francesco Salvi、Matteo Pagl iardini、Simin Fan、Andreas K ̈opf、Amirkeivan Mohtashami 等。 Meditron-70b:扩展大型语言模型的医学预训练。 arXiv preprint arXiv:2311.16079,2023 年。

[8] 程毅,刘文革,王健,梁泽头,欧阳毅,李文杰,吴贤,郑业峰。 Cooper:协调专业代理以实现复杂的对话目标。 在 Proceedings of the AAAI Conference on Artificial Intelligence,第 38 卷,第 17853–17861 页,2024 年。

[9] 埃德加·F·科德。大型共享数据库的数据关系模型。 Communications of the ACM,13(6):377–387,1970。

[10] 杜伟,丁世飞.多智能体深度强化学习综述:从挑战和应用的角度来看。 Artificial Intelligence Review,54(5):3215–3 238,2021。

[11] Abhimanyu Dubey、Abhinav Jauhri、Abhinav Pandey、Abhishek Kadian、Ahmad Al-Dahle、Aiesha Letman、Akhil Mat hur、Alan Schelten、Amy Yang、Angela Fan 等。骆驼 3 群模型。 arXiv preprint arXiv:2407.21783,2024 年。

[12] 范志豪,唐家龙,陈伟,王思源,魏中宇,奚俊,黄飞,周敬仁。人工智能医院:在多智能体医疗交互模拟器中对 大型语言模型进行基准测试。 arXiv preprint arXiv:2402.09742,2024 年。

[13] Nicolas Fiorini、Kathi Canese、Grisha Starchenko、Evgeny Kireev、Won Kim、Vadim Miller、Maxim Osipov、Michael Kholodov、Rafis Ismagilov、Sunil Mohan 等。最佳匹配:pubmed 的新相关搜索。 PLoS biology,16(8):e2005343,2018 。 [14] 甘如意,吴紫薇,孙仁亮,陆俊宇,吴晓军,张迪翔,潘坤浩,何俊清,田元和,杨平,等。 Ziya2:以数据为中心 的学习是法学院所需要的。 arXiv preprint arXiv:2311.03301,2023 年。

[15] 高强,张杰,周范,等。用于改进人类活动识别的多模式生活日志数据融合:一种混合方法。 Information Fusion,1 10:102468,2024。

[16] 郭大亚,杨德建,张浩伟,宋俊晓,张若宇,徐润鑫,朱启浩,马世荣,王培毅,毕晓,等。 Deepseek-r1:通过强 化学习激励 llms 的推理能力。 arXiv preprint arXiv:2501.12948,2025 年。

[17] Aaron Hurst、Adam Lerer、Adam P Goucher、Adam Perelman、Aditya Ramesh、Aidan Clark、AJ Ostrow、Akila Welih inda、Alan Hayes、Alec Radford 等。 Gpt-4o系统卡。 arXiv preprint arXiv:2410.21276,2024。[18] Yubin Kim、Chanwoo Park、Hyewon Jeong、Yik Siu Chan、Xuhai Xu、Daniel McDuff、Hyeonhoon Lee、Marzyeh Ghassemi、Cynthia Breazeal 和 Hae Won Park。 Mdagents:医学决策中医学专家的适应性协作。 2024. [19] Jinhyuk Lee、Wonjin Yoon、Sungdong Kim、 Donghyeon Kim、Sunkyu Kim、Chan Ho So 和 Jaewoo Kang。 Biobert:用于生物医学文本挖掘的预训练生物医学语言表 示模型。 Bioinformatics,36:1234 – 1240,2019。网址 https://api.semanticscholar.org/CorpusID:59291975。 [20] 雷伟贤,王 家聪,王浩辰,李向太,刘俊浩,冯嘉世,黄子龙。简单性的可扩展性:使用单个转换器进行视觉语言学习的实证分析 。 arXiv preprint arXiv:2504.10462,2025。[21] Patrick Lewis、Ethan Perez、Aleksandra Piktus、Fabio Petroni、Vladimir Ka rpukhin、Naman Goyal、Heinrich K ̈uttler、Mike Lewis、Wen-tau Yih、Tim Rockt ̈aschel 等。知识密集型 NLP 任务的检索 增强生成。 Advances in neural information processing systems,33:9459–9474,2020。

## 17

[Source page 18]

[22] 李国豪、Hasan Hammoud、Hani Itani、Dmitrii Khizbullin 和 Bernard Ghanem。骆驼:大语言模型社会“心灵”探索 的交流代理。 Advances in Neural Information Processing Systems, 36:51991–52008, 2023。 [23] Li Yihao, Mostafa El Habib D aho, Pierre-Henri Conze, et al.基于深度学习的多模态生物医学数据融合:概述和比较综述。 Information Fusion,112:1025 45,2024。[24]林钦耀。 ROUGE:自动评估摘要的软件包。 Text Summarization Branches Out,第 74-81 页,西班牙巴塞 罗那,2004 年 7 月。计算语言学协会。网址 https://aclanthology.org/W04-1013/。 [25] 刘阳,刘静,杨坤,鞠波波,刘小 ,王玉正,杨定康,孙鹏,宋亮。 Amp-net:外观运动原型网络辅助自动视频异常检测系统。 IEEE Transactions on Industrial Informatics, 20(2):2843–2855, 2023. [26] 刘阳,杨定康,王岩,刘静,刘军,Azzedine Bouk erche,孙鹏,宋亮。广义视频异常事件检测:深度模型的系统分类和比较。 ACM Computing Surveys, 56(7):1–38, 2024。 [ 27] Ghulam Muhammad 和 M Shamim Hossain。智能医疗系统多模态医疗信号融合的综合调查。 Information Fusion,76: 355–375,2021。

[28] Toan Nguyen-Mau、Anh-Cuong Le、Duc-Hong Pham 和 Van-Nam Huynh。一种基于信息融合的 gpt 模型基于上下文微 调的方法。 Information Fusion,104:102202,2024。

[29] 开放人工智能。介绍 chatgpt,2022 年。https://openai.com/blog/chatgpt。

[30] 开放人工智能。介绍 o1,2024 年。https://openai.com/index/introducing-openai-o1-preview/。

[31] Kishore Papineni、Salim Roukos、Todd Ward 和 Wei-Jing Zhu。 Bleu:一种机器翻译自动评估方法。载于 Pierre Isabel le、Eugene Charniak 和 Dekang Lin,编辑,Proceedings of the 40th Annual Meeting of the Association for Computational Linguistics,第 311-318 页,美国宾夕法尼亚州费城,2002 年 7 月。计算语言学协会。号码:10.3115/1 073083.1073135。网址 https://aclanthology.org/P02-1040/。

[32] Kunal Sawarkar、Abhilasha Mangal 和 Shivam Raj Solanki。混合 rag:通过语义搜索和基于混合查询的检索器提高 rag (检索器增强生成)的准确性。在 2024 IEEE 7th International Conference on Multimedia Information Processing and Retrieval (MIPR),第 155-161 页。 IEEE,2024。

[33] Thanveer Shaik,陶晓辉,李琳,谢浩然,Juan D Vel’asquez。智慧医疗多模态信息融合调查:绘制从数据到智慧的 旅程。 Information Fusion,102:102040,2024。

[34] 唐相如,邹安妮,张卓生,李子明,赵一伦,张兴耀,阿曼·科汉,马克·格斯坦。 Medagents:作为零次医学推理合 作者的大型语言模型。 arXiv preprint arXiv:2311.10537,2023 年。

[35] 王家聪,康子江,王浩辰,蒋海勇,李家文,吴伯红,王亚,姣然,肖亮,冯超,等。 Vgr:基于视觉的推理。 arXiv preprint arXiv:2506.11991,2025 年。

[36] 郝伟,邱佳宁,于海宝,吴媛。 Medco:基于多智能体框架的医学教育副驾驶。 arXiv preprint arXiv:2408.12496,20 24 年。

[37] 魏金杰,刘继耀,刘立豪,胡明,宁俊志,李明成,尹伟杰,何俊俊,梁晓,冯超,等。学习、推理、细化:GUI 代理中卡尼曼双系统智能的框架。 arXiv preprint arXiv:2506.17913,2025 年。

[38] 吴永辉,Mike Schuster,陈志峰,Quoc V Le,Mohammad Norouzi,Wolfgang Macherey,Maxim Krikun,曹元,高 勤,Klaus Macherey,等。谷歌的神经机器翻译系统:弥合人类和机器翻译之间的差距。 arXiv preprint arXiv:1609.08144 ,2016 年。

[39] 肖含光,周飞中,刘星月,刘天琪,李志鹏,刘鑫,黄晓轩。医学大语言模型和多模态大语言模型的综合综述。 Information Fusion,第 102888 页,2024 年。

[40] 杨定康,魏金杰,肖东岭,王顺利,吴童,李刚,李明成,王帅兵,陈家伟,蒋跃,等。 Pediatricsgpt:作为儿科应 用的中国医疗助手的大型语言模型。 Advances in Neural Information Processing Systems,37:138632–138662,2024。

[41] 杨松华,赵汉杰,朱森斌,周光宇,徐鸿飞,贾玉祥,昝红英。张仲景:通过专家反馈和真实世界多轮对话,提升 中国医学大语言模型能力。 Proceedings of the AAAI conference on artificial intelligence,第 38 卷,第 19368–19376 页,20 24 年。

## 18

[Source page 19]

[42] 杨子超,杨迪一,克里斯·戴尔,何晓东,亚历克斯·斯莫拉,爱德华·霍维。用于文档分类的分层注意网络。见 Proceedings of the 2016 conference of the North American chapter of the association for computational linguistics: human language technologies,第1480-1489页,2016年。 [43] 张波,马辉,丁建,王建,徐波,林鸿飞。将隐 式多模态知识提炼成大型语言模型,以实现零资源对话生成。 Information Fusion,第 102985 页,2025。 [44] 张天一、V arsha Kishore、Felix Wu、Kilian Q Weinberger 和 Yoav Artzi。 Bertscore:使用 bert 评估文本生成。 arXiv preprint arXiv:1904.09675,2019。[45]张晓东,王厚丰。用于口语理解的意图确定和槽填充的联合模型。 IJCAI,第 16 卷,第 2993–2999 页,2016 年。

## 19
