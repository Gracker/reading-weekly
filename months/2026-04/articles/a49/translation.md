> 原作见[原文](https://arxiv.org/abs/2503.20786v1)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07-01 的补译回填（deepseek-chat 生成），非 2026-04 原始归档；03-精读 为 2026-04 原件。

技术报告

Mobile-MMLU：移动智能语言理解基准

Sondos Mahmoud Bsharat∗, a , Mukul Ranjan∗, a , Aidar Myrzakhan∗, a , Jiacheng Liua , Bowei Guoa ,
Shengkun Tanga , Zhuang Liub , Yuanzhi Lic , and Zhiqiang Shen†a
a VILA Lab, MBZUAI
b 普林斯顿大学
c 苹果公司

* 这些作者贡献相同。† 通讯作者及项目负责人。

电子邮箱：zhiqiang.shen@mbzuai.ac.ae

arXiv:2503.20786v1 [cs.CL] 2025年3月26日

摘要

大语言模型（LLM）的快速发展激发了人们将其部署到移动设备上以支持端侧AI应用的兴趣。与桌面用户相比，移动用户与LLM的交互方式不同，这产生了独特的期望和数据偏差。当前的基准数据集主要针对服务器和桌面环境，专门为移动场景设计的大规模数据集明显缺乏。此外，移动设备在存储和计算资源方面面临严格限制，制约了模型的大小和能力，因此需要优化的效率和优先化的知识。为应对这些挑战，我们推出了Mobile-MMLU，这是一个专为移动智能量身定制的大规模基准数据集。它包含跨越80个移动相关领域的16,186个问题，旨在评估LLM在真实移动场景中的性能。一个更具挑战性的子集Mobile-MMLU-Pro提供了与MMLU-Pro规模相当但难度显著高于我们标准完整集的高级评估。这两个基准都采用顺序无关的多选题，聚焦于实际的移动交互，例如食谱建议、旅行规划和基本日常任务。该数据集强调关键的移动特定指标，如推理延迟、能耗、内存使用和响应质量，从而提供对模型在移动约束下性能的全面洞察。此外，它优先考虑隐私和适应性，评估模型执行端侧处理、维护用户隐私以及适应个性化使用模式的能力。Mobile-MMLU系列为开发和比较移动端优化的LLM提供了一个标准化框架，推动了移动计算环境中生产力和决策能力的进步。我们的代码和数据可在以下网址获取：https://github.com/VILA-Lab/Mobile-MMLU。

关键词：移动智能；大语言模型；顺序无关基准测试；端侧AI；

1. 引言

在过去十年中，移动设备的迅速普及改变了人们消费信息以及与科技互动的方式。随着移动硬件变得越来越强大和无处不在，对能够支持实时语言理解的端侧人工智能解决方案的需求日益增长。从虚拟助手到语言翻译应用，移动语言智能正以前所未有的规模重塑着沟通、学习和生产力。尽管取得了这些进展，但仍然迫切需要能够严格评估语言理解的基准。

技术报告 | 2025年3月27日 | 1–34

各基准的总主题数 各基准的总问题数
Mobile-MMLU-Pro 17500 Mobile-MMLU
80 80 80 Mobile-MMLU 16186 15573 MMLU
MMLU 15000 MMLU-Pro
MMLU-Pro Mobile-MMLU-Pro
60 57 12500 12102
10000 9497
数值 数值
40 7500
5000
20
14
2500
0 0
(a) 各基准测试涵盖的主题数量  (b) 各基准测试包含的问题数量  
**图1. 各基准测试的统计对比。** 我们的 Mobile-MMLU 和 Mobile-MMLU-Pro 均保持了全面的覆盖范围，各自包含80个主题，显著多于 MMLU（57个主题）和 MMLU-Pro（14个主题）。在问题数量方面，Mobile-MMLU 以16,186道题领先，其次是 MMLU（15,573道）、MMLU-Pro（12,102道）和 Mobile-MMLU-Pro（9,497道）。我们的完整版包含最多的问题，专为移动端 LLM 的移动中心化评估而设计。我们的 Pro 版问题数量较少但更具挑战性，非常适合对强模型进行快速测试。


![图 1](articles/a49/images/a49-001.png)


专为移动环境设计的模型。像苹果这样的科技公司最近推出了 Apple Intelligence 计划 [GWW+ 24]。然而，它们所使用的评估数据集或基准测试仍然侧重于桌面和服务器端用例，这导致在评估和优化面向设备端应用的 LLM 方面存在能力缺口。

通常，这些现有的、大规模的桌面或云端系统级语言理解基准测试，往往无法捕捉移动设备所需的独特约束和性能目标。诸如有限的内存、严格的功耗预算以及实时推理需求等问题，意味着模型在云端的表现可能无法很好地转化为你口袋里的手机上的表现。此外，移动设备表现出多样化的运行条件、不同的硬件能力、网络连接和传感器输入，这使得直接应用传统基准测试的尝试变得复杂。

为了应对这些挑战，我们引入了 Mobile-MMLU，这是一个旨在评估 LLM 在移动特定场景下性能的综合性基准测试。Mobile-MMLU 涵盖了80个不同的移动相关领域，包含超过16,000道经过精心筛选、能够反映真实移动使用模式的问题。通过聚焦于与典型移动交互相一致的任务，Mobile-MMLU 确保模型在移动用户最关心的场景中得到测试。此外，我们的基准测试提供了一个标准化的框架来衡量移动特定且顺序不变¹的性能指标，使开发者能够针对移动计算的独特约束来优化 LLM。

¹ 我们的顺序不变性通过两个关键方面得以体现：1) 正确选项和错误选项的长度保持一致，有时错误选项甚至比正确选项更长，以防止小规模 LLM 在选择时产生偏差和偏好；2) 结果与通过随机顺序排列方案获得的准确率保持一致。

技术报告 | 2025年3月27日 | 2
此外，目前对同一 LLM 进行多次评估，或由不同强 LLM 进行评估时，测试结果往往存在差异。为解决这些不一致性并提升基准难度，我们提出从 Mobile-MMLU（完整集）中精心筛选子集，构建一个模型一致的 Mobile-MMLU-Pro 版本。该方案减少了测试样本，降低了计算需求，并排除了那些在不同 LLM 间产生不一致预测的问题。因此，这一策略提高了测试难度，并确保了评估过程具有更好的可靠性和一致性。

Mobile-MMLU 和 Mobile-MMLU-Pro 的一个关键方面在于其对隐私和个性化的关注。移动设备经常处理敏感的用户数据，这使得设备端处理成为保护用户隐私的关键要求。我们的基准测试评估模型在设备端高效运行，同时适应各种用户行为和偏好的能力。这一特性确保了被评估的模型不仅技术高效，还能为移动用户提供有意义且安全的交互。

Mobile-MMLU/-Pro 代表了移动优化 LLM 开发和评估方面的重要一步。通过提供一个稳健且全面的框架，它使研究人员和开发者能够应对移动平台的独特挑战。总之，Mobile-MMLU 和 Mobile-MMLU-Pro 旨在弥合最先进语言模型与移动生态系统需求之间的差距。通过提供一套标准化、真实且严格的测试套件，我们的基准测试使社区能够构建、评估和改进以移动为中心的自然语言理解模型。我们设想 Mobile-MMLU 和 Mobile-MMLU-Pro 将成为研究人员优化语言理解技术在日益增长的移动平台上的性能、效率和可靠性的宝贵基石。

2. 相关工作

在移动和边缘设备上评估和部署大型语言模型（LLM）已成为一个关键的研究方向，其驱动力来自对增强隐私、降低延迟和个性化用户体验的需求 [PZJY20, WAM+ 24, Bue24, XLC+ 24, ZZY+ 24]。然而，很少有基准测试是专门为移动场景和移动 LLM 开发的。

MMLU [HBB+ 20] 是大多数 LLM 的基础评估基准，评估其在 STEM、人文学科、社会科学等不同领域的能力。MMLU-Pro [WMZ+ 24] 扩展了这一框架，加入了以推理为重点的问题，并将选项集从四个扩展到十个。包括 HELM [LBL+ 22]、GLUE [Wan18]、SuperGLUE [WPN+ 19]、BigBench [SRR+ 22]、HellaSwag [ZHB+ 19]、GPQA [RHS+ 23] 和 ARC [CCE+ 18] 在内的基准测试进一步做出了贡献。

技术报告 | 2025年3月27日 | 3

图 2. Mobile-MMLU 主题层级示意图。我们的基准测试包含与日常生活用例相关的主题和问题，例如旅行规划、急救、育儿等。
用于评估大语言模型的泛化与推理能力。OpenCompass [Con23]、Chatbot Arena [CZS+ 24] 和 Open-LLM-Leaderboard [MBS24] 等平台已标准化评估方法，并实现了透明的模型对比。然而，这些基准主要针对桌面环境下语言模型的通用理解能力设计，忽略了移动平台特有的约束和使用场景。另一方面，大多数移动设备专用基准主要关注技术性能指标，忽视了移动交互的独特性质 [WZW+ 24, MYT+ 24, LLZ+ 24]。HammerBench [WZW+ 24] 专注于评估真实移动场景中的函数调用能力，尤其分析大语言模型如何处理人机交互中的不完美指令和上下文切换。MobileAIBench [MYT+ 24] 提供了一个综合框架，用于评估不同模型规模和量化级别下的大语言模型与多模态大语言模型，特别关注移动设备上的信任、安全和硬件资源利用率。


![图 2](articles/a49/images/a49-011.png)


技术报告 | 2025年3月27日 | 第4页

[来源页 5]
PalmBench [LLZ+ 24] 专门针对移动平台上压缩模型的评估，考察生成性能、延迟和资源效率之间的关键平衡。

尽管这些基准在评估移动端大语言模型部署的特定方面取得了显著进展，但仍需要一个统一的基准，能够全面评估大语言模型在移动特定场景中的技术性能和实际效用。近期关于移动信息需求的研究 [KSX23, Guy16, TALMG24] 表明，与桌面用户相比，移动用户表现出不同的交互模式和要求。我们的工作——Mobile-MMLU 系列——通过提供一个整体评估框架来弥补这一空白，该框架通过将日常生活中的不同方面纳入基准，同时考虑了移动平台的独特约束和移动用户交互的独特模式。

3. Mobile-MMLU 基准

3.1. 概述

我们的 Mobile-MMLU 基准系列旨在评估语言模型在移动特定场景中的表现，包含两个专用版本：完整版 Mobile-MMLU（16,186 道题）和 Mobile-MMLU-Pro（9,497 道题）。如图 2 所示，这些数据集涵盖急救、旅行规划等 80 个实用领域，优先考虑面向移动级大语言模型的实际移动应用，而非传统学术科目。

我们的数据集构建流程遵循四个关键阶段：
• 领域选择。我们旨在利用 WikiHow、Stack Exchange、Reddit、其他论坛以及大语言模型建议等来源，识别与移动相关的领域。
• 问题/选项生成。我们使用 GPT-4O [HLG+ 24]、O1-preview [JKL+ 24] 并辅以人工验证，创建基于场景的多选题。
• 相似性过滤。我们应用 MPNet 嵌入 [STQ+ 20] 去除重复项（余弦相似度 < 0.98）。
• 人机协作验证。我们通过迭代标注和多模型共识验证进一步优化，以去除低质量或简单的问题样本。

数据构建中观察到的一些问题及注意事项：
• 大语言模型顺序选择偏差。为了验证大语言模型是否倾向于偏好某些答案位置，我们通过将正确答案放置在不同排序位置来测试模型性能。

技术报告 | 2025年3月27日 | 第5页

[来源页 6]
步骤 1
### 字段筛选与问题生成流程

**字段** → **筛选**  
**选择** → **问题**  
**带选项的问题** → **更新**  
**步骤2** → **步骤3** → **单正确** → **真实答案**  
**问题生成** → **生成真实答案与选项** → **真实答案** → **通过投票**  
**与精炼**  
**带选项的问题** → **更新**  
**手动** → **选项长度** → **多正确** → **真实答案** → **通过投票**  
**问题生成** → **验证** → **大于或等于** → **真实答案** → **通过投票**  
**（10%随机样本）** → **真实答案**  
**移除所有三个模型**  
**是** → **答案不同的题目**  
**错误选项** → **否** → **手动验证**  
**生成** → **提示词精炼**  
**（10%随机样本）** → **GPT-4o**  
**真实答案生成** → **评估三个**  
**Claude-3.5**  
**总多选题** → **大模型**  
**Gemini-2.0**  

**题目**  
**否** → **与所选字段相关** → **是**  
**识别单正确** → **手动验证**  
**与多正确** → **题目去重**  
**总题目** → **处理**  
**多选题**  
**题目筛选与单/多选真实答案精炼**  
**步骤4** → **Mobile-MMLU**  

**图3. Mobile-MMLU的数据构建流程，左子图（步骤2）展示了真实答案与多选题（MCQ）的处理，右子图（步骤4）展示了多正确情况的处理。整个过程包括字段选择、题目结构化，以及针对移动相关题目的迭代验证。**


![图 3](articles/a49/images/a49-012.png)


- **大语言模型对选项长度的偏好**。我们观察到，大语言模型（尤其是移动端大语言模型）更倾向于选择最长的选项。为缓解此问题，我们将错误选项的长度调整为与真实答案相似或更长。这确保模型基于知识进行选择，而非根据选项长度猜测。

### 3.2. 基准测试构建流程

**字段选择**：如图3所示，我们的基准测试构建从全面搜索开始，以识别与日常活动、工作、购物、游戏、旅行及其他实际场景相关的领域。目标是确保所选字段与移动设备上的真实用户需求相关，并与用户通常在手机上提出的问题类型和搜索内容一致。为此，我们从多个来源收集字段，包括维基百科和各种网站。此外，为确保覆盖全面，我们利用大语言模型生成额外字段的建议。通过结合这些多样化的字段，我们确保所选字段全面、包容，并能反映实际用户场景。

**问题生成**：现实生活中的用户会遇到各种场景，从简单直接的查询到复杂的多步骤问题解决。为反映这种多样性，我们设计了包含两个难度级别问题的数据集。对于每个选定字段，初始问题使用GPT-4o和o1-preview生成。第一级别是普通问题，涉及简单场景，例如“如何查看谁浏览了我的LinkedIn个人资料？”

---

技术报告 | 2025年3月27日 | 第6页
[源页面 7]

“个人资料？”或“如何去除车道上的油渍？”；第二级是复杂的、基于场景的问题，需要多步推理、决策以及在得出结论前评估多个因素的能力。这包含总共 6,020 个问题。例如：“我使用第三方应用在 Facebook 和 Instagram 上安排了一系列帖子，但有些帖子没有发布。考虑到 API 限制、平台策略和应用权限等潜在问题，可能是什么原因导致的，我该如何解决？”或“我的汽车发动机检查灯刚刚亮起，但我明天需要长途驾驶。如何判断继续驾驶是否安全，或者是否需要立即维修？”这两个级别的问题分批次生成，每批都遵循图 3 步骤 2 中描述的方法。我们在实际实现中应用了两种提示公式。

**真实答案与选项的生成**：下一步是为每个问题生成正确的（真实）答案，然后生成错误选项。为了避免 LLM 对选项长度的偏好，这些错误选项被设计为与正确答案长度相同或稍长，仅在特定关键词上有所不同。这一原则是在人工验证后发现被评估模型倾向于选择更长的答案后采用的。为了减轻这种偏差，错误选项被设计为等于或长于正确答案，同时保持相似的措辞和结构。这种方法不仅解决了长度偏差问题，还增加了我们基准测试的难度。

**相似性过滤**：一旦构建了带有选项的问题，就会对所有问题应用余弦相似度度量，以检测并移除重复或高度重叠的问题。此步骤确保数据集由唯一、不重复的问题组成。为了计算余弦相似度，我们使用由 Sentence-Transformer [RG19] 中的“all-mpnet-base-v2”模型 [STQ+ 20] 生成的向量表示。该模型将每个问题编码为一个大小为 768 的稠密向量，其中每个维度都捕获了问题的语义和上下文信息。两个问题之间的余弦相似度计算如下：

余弦相似度 = (Q₁ · Q₂) / (||Q₁|| · ||Q₂||) = (∑_{k=1}^{n} Q₁,k Q₂,k) / (√(∑_{k=1}^{n} Q₁,k²) · √(∑_{k=1}^{n} Q₂,k²))   (1)

其中 Q₁ 和 Q₂ 代表两个问题的向量化形式，n = 768 对应嵌入维度。

### 3.3. 人工标注与优化

**生成过程中的优化**：人工标注过程在问题生成阶段即开始，以确保质量和相关性。它包含两个关键阶段：

技术报告 | 2025 年 3 月 27 日 | 7

[源页面 8]

GPT-4o  Phi-3.5-mini-instruct
  Gemma-2-9b-it
  数据与  Qwen2.5-3B-Instruct  Llama-3.1-8B-Instruct
  Claude  过滤后的
  模型  Llama-3.2-3B-Instruct  过滤后的困难与多模型
  Gemini  Qwen2.5-7B-Instruct
  一致性  数据 1  数据 2 一致版本
  Gemma-2-2b-it


  评估第一组  评估第二组
  评估大规模
  小模型  小模型
  模型

  移除预测不一致的问题  简单问题被移除用于专业版  简单问题被移除用于专业版
  Mobile-MMLU  Mobile-MMLU-Pro


  图 4. Mobile-MMLU-Pro 的数据创建流水线。
• 阶段 1：问题相关性验证。人工审核员评估生成的问题是否与对应领域相关，并适用于移动端使用场景。如果某个选定样本包含不相关或与移动端使用场景不符的问题，则通过优化提示词重新生成该批次。


![图 4](articles/a49/images/a49-013.png)


  • 阶段 2：错误选项验证。审核员确认错误选项确实为错误，并确保其长度大于或等于正确答案的长度。

  上述流程对每个生成的批次重复执行。
  **单一与多正确答案的优化**：我们观察到，由于阶段 2 中生成选项的特性，部分问题存在多个正确答案。为解决此问题，如图 3（步骤 4.2）所示，我们分析了三个大模型（GPT-4o、Claude-3.5 和 Gemini-2.0）的响应。如果三个模型给出的答案各不相同（即三个模型的预测不一致，且没有两个模型选择同一选项），则移除这些问题，因为这表明可能存在多个正确答案，或此处没有绝对正确的选项。

  对于剩余问题，我们采用投票机制更新正确答案，更新后的正确答案对应至少两个模型（共三个）达成一致的答案。因此，5.8% 的更新后问题现在拥有多个正确答案作为标准答案²。对于其余问题，如果投票过程确认了初始答案，则标准答案保持不变；否则，选择最一致的答案作为新的标准答案。

  **4. Mobile-MMLU-Pro：多模型一致性且更具挑战性的版本**

  目前，大多数现有的多项选择题基准存在一个共同问题：在重复评估时会产生不一致的性能结果。
  ²这意味着我们的基准包含 5.8% 的问题，其标准答案为多选。

  技术报告 | 2025 年 3 月 27 日 | 8

  [来源页 9]
  **急救**
  **问题：**
  有人在事故后腿部大量出血；我施加了压力但未能止血；我是否应该使用止血带，以及如何使用？
  **选项：**
  A. 是的，在直接压力无法止住过量出血的情况下，使用止血带可能是控制出血风险的一种选择。使用止血带时，将其放置在出血部位下方，理想位置是伤口下方 2-3 英寸处，但避免放置在肩部或手腕等关节上。确保将其收紧至出血显著减少，并妥善固定。记录确切的使用时间，因为该时间对于医护人员了解其使用时长至关重要。止血带仅用于危急生命的紧急情况，并且必须尽快获得专业医疗救助。
B. 是的，当面临无法通过直接按压控制的严重失血时，使用止血带可能是减缓出血的有效方法。使用止血带时，应将其放置在出血伤口的下方，理想位置是距离伤口 2-3 英寸处，但不要覆盖在脚踝或手腕等关节上。拧紧止血带，使出血显著减缓，并确保其牢固固定。记录止血带施加的时间至关重要，因为医务人员需要了解其已施加的时长。仅在危急情况下使用止血带，并务必立即寻求专业医疗救助。

C. 是的，在直接按压无法止住大量出血的情况下，使用止血带可被视为尝试控制出血的一种方法。使用止血带时，应将其直接放置在出血部位，理想情况下应紧紧缠绕在伤口本身。避免将其放置在膝盖或肘部等关节上，并牢固固定。请记住记录止血带施加的确切时间，因为医务人员需要此信息来评估其已放置的时长。止血带仅应在危及生命的危急情况下使用，并且立即联系医疗专业人员以获取进一步帮助至关重要。

D. 是的，在直接按压无法止住严重出血的情况下，使用止血带是控制出血的有效方法。使用止血带时，应将其放置在出血部位的上方，理想位置是距离伤口 2-3 英寸处，但不要放在膝盖或肘部等关节上。拧紧止血带直至出血停止，并将其固定到位。记录止血带施加的时间，因为医务人员了解其已放置的时长非常重要。止血带仅应在危及生命的情况下使用，并应尽快寻求专业医疗帮助。

图 5. Mobile-MMLU 数据集中急救领域的示例问题。


![图 5](articles/a49/images/a49-014.png)


在不同运行或不同强 LLM 之间，结果可能存在差异。为减轻这种差异，我们专门针对移动场景和模型设计了数据集，旨在服务器端模型上也获得一致的结果，从而最小化差异。此外，我们希望通过减少样本数量来提高难度并降低测试开销。为实现这些目标，我们实施了两个步骤：(1) 过滤掉两组移动级 LLM 均能正确回答的问题；(2) 移除最强 LLM（包括 GPT-4o、Claude-3.5 和 Gemini-2.0）预测不一致的问题。

由此产生的 Mobile-MMLU-Pro 保留了原始数据集的全面覆盖范围，同时更适合资源受限的环境。表 1 详细比较了 Mobile-MMLU 和 Mobile-MMLU-Pro，突出了两者在规模和难度上的关键差异。


![表 1](articles/a49/images/a49-019.png)


具体来说，Mobile-MMLU-Pro 是 Mobile-MMLU 的一个子集，通过在两组建模上评估 Mobile-MMLU 而创建：小规模模型集成（Qwen-3B、LLaMA-3.2 3B、Gemma-2 2B 和 Phi-3.5）和中规模模型集成（Qwen-7B、LLaMA-8B 和 Gemma-9B）（双模型评估方法）。受近期语言模型拒绝采样工作的启发 [App24, YYL+ 23, YYZ+ 24]，我们为 Mobile-MMLU-Pro 开发了一个两阶段评估框架，该框架将基于模型的过滤与选择性拒绝采样相结合。一致性
技术报告 | 2025年3月27日 | 第9页

[来源页 10]
社交媒体
问题：
如何在 Instagram 的“密友”列表中分享帖子？

选项：
A. 要在 Instagram 的“密友”列表中分享帖子，你应该创建帖子并在发布到快拍后选择“密友”选项。
B. 要在 Instagram 的“密友”列表中分享帖子，你需要创建快拍并在发布前选择“密友”选项。
C. 要在 Instagram 的“密友”列表中分享帖子，你需要创建快拍，然后在继续发布前选择“仅限好友”选项。
D. 要在 Instagram 的“密友”列表中分享帖子，你必须先创建快拍，然后在发布快拍前选择“收藏”选项。

图 6. Mobile-MMLU 数据集中社交媒体领域的示例问题。


![图 6](articles/a49/images/a49-015.png)


进一步施加约束，移除那些在最强模型（GPT-4o、Claude-3.5 和 Gemini-2.0）之间预测结果不一致的问题。
我们的方法与以往的拒绝采样方法在几个关键方面有所不同。Yuan 等人 [YYL+ 23] 侧重于使用拒绝采样来识别数学问题的正确推理路径，而 Apple [App24] 则采用教师委员会（iTeC）进行迭代优化。相比之下，我们的方法专门针对识别能够有效区分模型能力的判别性问题。这是通过精心编排的、基于多模型评估与选择性拒绝采样的组合来实现的。由此产生的 Mobile-MMLU-Pro 基准在不同模型规模上展现出强大的区分能力和一致性，同时保持对实际移动相关场景的关注。

| 方面 | Mobile-MMLU | Mobile-MMLU-Pro |
| :--- | :--- | :--- |
| 数据质量 | 高质量（通用移动中心数据集） | 高质量（精炼数据集） |
| 难度 | 对大多数模型较容易（适用于通用场景） | 对所有模型更困难（针对挑战性查询） |
| 问题类型 | 广泛的问题类型（通用移动知识） | 聚焦于更难、更复杂的问题（高级难度） |
| 规模 | 较大（16,186） | 较小（9,497） |
| 使用场景 | 适用于通用场景（广泛适用性） | 适合寻求小型、挑战性数据集的用户（一致的模型性能） |

表 1. Mobile-MMLU 与 Mobile-MMLU-Pro 数据集对比。

5. 数据统计与分布分析
我们的分析显示，在评估移动特定 LLM 能力的现有通用基准中存在显著差距。虽然像 MMLU [HBB+ 20] 和 MMLU-Pro [WMZ+ 24] 这样的基准适用于评估广泛知识和通用能力，但它们包含了大量很少

技术报告 | 2025年3月27日 | 第10页
[来源页 11]

烹饪与食谱
问题：
我不小心在曲奇面团中加入了泡打粉而不是小苏打；这会如何影响曲奇，我能否调整面团来补救？
选项：
A. 在曲奇面团中使用泡打粉代替小苏打会导致不同的质地，可能还会影响风味。泡打粉同时含有酸和碱，因此它不会像小苏打那样与面团发生反应，小苏打需要酸性成分才能激活。这意味着你的曲奇可能膨胀得更少、更蓬松，质地更轻盈。由于泡打粉中的酸，它们也可能略带酸味。要调整面团，你可以尝试加入少量塔塔粉或柠檬汁来激活可能残留的小苏打，或者直接按原样使用面团，同时注意质地和风味的变化。

B. 在曲奇面团中使用泡打粉代替小苏打会导致不同的质地，可能还会影响风味。泡打粉同时含有碱和稳定剂，因此它不会像小苏打那样与面团发生反应，小苏打需要特定的酸性化合物才能激活。这种替换意味着你的曲奇可能摊得更开、更软，质地更湿润。由于泡打粉中的稳定剂，它们也可能略带咸味。要调整面团，你可以尝试加入少量酸奶或糖蜜来弥补味道上的变化，或者直接按原样使用面团，同时注意质地和风味的改变。

C. 在曲奇面团中使用泡打粉代替小苏打会导致不同的质地，可能还会影响风味。泡打粉同时含有中和剂和碱，因此它不会像小苏打那样与面团发生反应，小苏打需要特定的酸性反应物才能激活。这意味着你的曲奇可能不那么蓬松、更脆，质地更密实。由于泡打粉中的中和剂，它们也可能略带苦味。要调整面团，你可以尝试加入少量苹果醋或蜂蜜来掩盖任何不想要的味道，或者直接按原样使用面团，同时注意质地和风味的变化。

D. 在曲奇面团中使用泡打粉代替小苏打会导致不同的质地，可能还会影响风味。泡打粉同时含有中和剂和碱，因此它不会像小苏打那样与面团发生反应，小苏打需要特定的酸性反应物才能激活。这意味着你的曲奇可能不那么蓬松、更脆，质地更密实。由于泡打粉中的中和剂，它们也可能略带苦味。要调整面团，你可以尝试加入少量苹果醋或蜂蜜来掩盖任何不想要的味道，或者直接按原样使用面团，同时注意质地和风味的变化。

图 7. Mobile-MMLU 数据集中烹饪与食谱领域的示例问题。
在移动场景中遇到的挑战，例如高级理论概念或大量编码任务。它们未能充分代表日常移动场景，如快速查找食谱、旅行推荐或情境感知辅助。  
基准测试内容与实际移动用例之间的这种错位，可能导致为移动部署选择模型和评估时出现次优结果。  
图8展示了Mobile-MMLU、MMLU和MMLU-Pro基准测试的主题分布。我们使用Sentence-Transformer [RG19] 中的“all-mpnet-base-v2” [STQ+ 20] 模型，获取三个基准测试中每个问题的句子嵌入。我们通过每个主题下所有问题嵌入的平均值来表示该主题，然后使用PCA [MR93] 获得主题的二维表示。从散点图可以看出，与MMLU和MMLU-Pro基准测试的主题相比，Mobile-MMLU的主题占据了一个独特的语义空间。主题分布的这种清晰分离，凸显了Mobile-MMLU对实用、移动相关场景的独特关注，它补充了现有基准测试，而非与之重叠。这种独特的聚类模式验证了Mobile-MMLU作为专门为评估面向移动的语言模型而设计的基准测试的贡献。  
为了进一步验证我们的假设，我们使用GPT-4o [AAA+ 23] 作为评判者 [ZCS+ 23]，来评估不同问题的移动相关性得分（MRScore）。


![图 7](articles/a49/images/a49-016.png)



![图 8](articles/a49/images/a49-017.png)


技术报告 | 2025年3月27日 | 11

[来源页 12]
主题语义空间分布

  Mobile-MMLU
  0.3
  MMLU-Pro
  MMLU
  0.2


  次要主题变化
  0.1


  0.0


  −0.1


  −0.2


  −0.3
  −0.4  −0.3  −0.2  −0.1  0.0  0.1  0.2  0.3  0.4
  主要主题变化
图8. Mobile-MMLU、MMLU和MMLU-Pro基准测试的主题分布。

我们基准测试中的问题。然后，我们在主题层面聚合这些问题的移动相关性得分。给定一个定义移动专业知识和评估指南的系统提示词 \(S\)，以及一个指定评估标准（实用价值、移动友好性、使用模式）的用户提示词 \(C\)，我们将问题 \(q\) 的MRScore定义为：

  MRScore(\(q\)) = \(f_{\text{LLM}}\) (\(q|S, C\))  (2)

这个过程可以隐式地分解为 \(\text{round}(\lambda_1 \cdot P(q) + \lambda_2 \cdot M(q) + \lambda_3 \cdot U(q)) \in [1, 10]\)，其中 \(P(q)\)、\(M(q)\) 和 \(U(q)\) 分别代表实用价值、移动友好性和使用模式得分，\(\lambda_1\)、\(\lambda_2\)、\(\lambda_3\) 为隐式权重。对于一个包含 \(n\) 个问题的主题 \(T\)，聚合得分可以表示为：
  \(\text{TopicMRScore}(T) = \frac{1}{n} \sum_{q \in T} \text{MRScore}(q)\)  (3)

其中每个 \(\text{MRScore}(q)\) 都基于相同的系统和用户提示词。  
图9a和9b展示了不同基准测试中MRScore的分布。分析显示，与MMLU和MMLU-Pro相比，Mobile-MMLU中的问题始终获得更高的MRScore。分布显示出明显的分离，Mobile-MMLU问题的得分主要集中在5到9之间，而传统基准测试的得分则集中在2到4左右。这一量化验证证实了我们的基准测试有效地捕捉了移动特定的用例和场景。  
我们的Mobile-MMLU包含80个主题、16,186个问题，按照前面章节讨论的流程进行策划，以评估小型语言模型。


![图 9](articles/a49/images/a49-018.png)


技术报告 | 2025年3月27日 | 12

[来源页 13]
移动相关性得分KDE [Mobile-MMLU vs MMLU]  移动相关性得分KDE [Mobile-MMLU vs MMLU-Pro]
  0.8
  数据集  数据集
  Mobile-MMLU  Mobile-MMLU
  0.6  MMLU  0.6  MMLU-Pro


密度  密度
  0.4  0.4


  0.2  0.2
0.0  0.0
  1  2  3  4  5  6  7  8  9  10  1  2  3  4  5  6  7  8  9  10
  移动相关性分数  移动相关性分数

  (a) Mobile-MMLU 与 MMLU 对比  (b) Mobile-MMLU 与 MMLU-Pro 对比
图 9. 比较 Mobile-MMLU 与通用基准的 MRScore 分布。

针对移动端特定用例。每个主题包含多项选择题，旨在同时测试基础知识与实际应用能力。
图 10 展示了 Mobile-MMLU 和 MMLU 数据集中前 40 个主题以及 MMLU-Pro 全部 14 个主题的问题分布，体现了我们基准测试覆盖的广度和深度。我们的问题聚焦于实用的移动使用场景和日常任务，涵盖从“烹饪与食谱”到“数字素养”和“旅行规划”等主题，同时也覆盖了必要的知识领域。与 MMLU 和 MMLU-Pro 等传统基准测试相比，我们的问题经过精心设计，更适应移动端，能更好地反映真实的移动交互和信息检索模式。
图 10 还显示，我们的 Mobile-MMLU 和 Mobile-MMLU-Pro 与 MMLU 和 MMLU-Pro 存在显著差异。MMLU-Pro 高度集中于专业学术领域，其中数学（1350 题）、物理（1300 题）和化学（1150 题）占据主导地位；而 MMLU 则侧重于传统教育科目，如专业法律（1700 题）和道德情景（1000 题）。相比之下，Mobile-MMLU 的分布更为均衡，包含逻辑谬误（290 题）、生存技能（275 题）和汽车保养（270 题）等与日常移动信息需求更相关的实用主题。问题长度分析进一步凸显了这一区别：Mobile-MMLU 问题平均每道约 30.84 个单词，即使是最详细的主题（如人力资源）也不超过 48 个单词，使其更适合移动界面。这与 MMLU 和 MMLU-Pro 形成鲜明对比，后两者平均每道问题分别为 46.74 和 46.84 个单词，其中 MMLU 中的欧洲历史等主题，问题平均长度甚至超过 230 个单词。


![图 10](articles/a49/images/a49-002.png)


技术报告 | 2025 年 3 月 27 日 | 13
6. 实验

6.1. 实验设置

模型：为了全面评估模型在 Mobile-MMLU 和 Mobile-MMLU-Pro 上的性能，我们选取了一系列参数规模从 1B 到 9B 不等的最新语言模型。我们的模型套件包括 Gemma-2-9B-it [TRP+ 24]、Qwen2.5-7B-instruct [YYZ+ 24]、Llama-3.1-8B-instruct [DJP+ 24]、Qwen2.5-3B-instruct [YYZ+ 24]、Phi-3.5-mini-instruct [AAA+ 24] 以及 Llama-3.2-3B-instruct [DJP+ 24]。

MMLU 数据集：按主题统计的问题数量
MMLU PRO 数据集：按主题统计的问题数量
Mobile-MMLU 数据集：按主题统计的问题数量

(c) MMLU：各主题问题数量
(a) MMLU-Pro：各主题问题数量
(e) Mobile-MMLU：各主题问题数量

图注：展示了 MMLU-Pro、MMLU 和 Mobile-MMLU 数据集中各主题的问题数量（显示前 40 个主题）。红色虚线表示……（原文此处不完整）
tor  
y 均值：226.95  gic 均值：340.45  均值：864.43  
3.2-3B-instruct [Met24]、Gemma-2-2B-it [TRP+24]、Ministral-8B-instruct、  
Hig Hum  Hig  
hS  每道题平均词数  
Eleh Sc Logan R  Higchoo  0  25  50  75  100  125  150  
me hoo ica eso 每道题平均词数  
nt l M l F ur  0  10  20  30  40  50  h l  
Qwen2.5-1.5B-instruct [YYZ+24] 和 Llama-3.2-1B-instruct [Met24]。这一  
Rea ary Matheallacces  HigSchEourop  每道题平均词数  His  
h S ol Wean  tor  
din athema ies  c  100  150  200  250  y  
gA  
n ma cs  
ti  P ho orld His  0  50  
Tim Ond LiteSpotics  Coll rofePsrofeosl Us Histtory  
ege Msion sio History  Law  
e Mline rat rts  
u  C al nal ory  Eng  
ine  
New ASuociaanagPerivacre  Hig Hig Comprual SMc edicLaw  erin  
选择涵盖了不同架构和参数数量的模型，  
Hol s toml Et me y  h S Pro h olle ter ena ine  g  
idaa And ot iqu nt  chofess Sch Ge scierio  
ys In ive ette  ol C ion ool Med nc s  
RelAnd form Care  Higompal AcStatisicinee  Hea  
ig Tr a  h S ute cou tic  lth  
Te ious aditition  ch r S nt s  Bus  
Ou PubclihnicSatudoins  Coll Colleogol Pchiening  ine  
tdo Ev c S l H es  ege Fo e P ysice  ss  
从而能够深入分析模型规模与  
or Sent pea elp  
urv Planking  Hig  M rm hy s  Che  
mis  
i  h S Ma Ecoatheal Losics  
cho chin no ma gic  
Com  
put  try  
Hom vFal Snking  o e m tic  
i il  er S  
Poel Mai rst Ailds  Pro HigAbsl tMathLeaertricss  
fes h S rac em nin  cie  
Mo itica nten Law  sio ch t A at g  nce  
Cabrile C lSSystance  EleHigh Bnal Posol Blgioebicr s  
|  在面向移动端任务上的性能之间的关系。  
eer ust ho em  
De omi ppin s  HigmentSchuosineyschologay  Topics  
Phy  
sics  
Topics  E vel zat g  h S ary ol C s E log  
y  
c  
C thic opm ion  Topics  CohllooMl athheemtishics  Ma  
Mo Enyberal Livent  
vie ter sec ing  e P m tr  th  
Coge Csychoaticy  
Andtain urit  Com llegehemislogys  Bio  
E C Tv meny  B t  log  
评估：在我们的评估框架中，我们使用 lm-eval-harness [GTA+24]  
om Sh t  Hig  PupbuteMr arkioelogryy  Eco  y  
Parmerow  hS  lic Se tin  nom  
cho  GloRelacuritg  
Hom Hoentince  
Hig  H  ol  J u  b  
Mic risp al tiony  
ics  
For e Sbbieg  
ma afe s  h S igh S  F s  Oth  
cho cho HLogricoec roudeancts  
ComConf Gl lELogtiy  ol G ol Muma al F nom ce  er  
Psy  
MMLU PRO 数据集：按主题划分的每道题平均词数  


mulict Robal thicc  ove acr n S alla ics  cho  
MMLU 数据集：按主题划分的每道题平均词数  


rnm Mooec exu c es  
Mobile-MMLU 数据集：按主题划分的每道题平均词数  


nic eso Fac s  
D  a  log  
2025年3月27日  
来评估模型的性能。鉴于 Mobile-MMLU 和  
y  
(d) MMLU：每道题词数  


Bus igit tionlutiots  ent ral Donomality  
ine al L Sk n  And isp cs  Phil  
ss M Po ite ills  oso  
|  
(b) MMLU-Pro：每道题词数  


anadcasracy  Mis VPoliuttes  phy  
gemting  cell iroloics  
(f) Mobile-MMLU：每道题词数  


ane gy  
ent  均值：30.84  ous  均值：46.74  均值：46.84  
表示每个指标的均值。  


14  
图10. MMLU-中各主题的问题分布及每道题平均词数  


Mobile-MMLU-Pro 完全由多项选择题组成，因此我们重点关注
表 2. 不同规模模型在 Mobile-MMLU 和 Mobile-MMLU-Pro 上与先前 MMLU 和 MMLU-Pro 基准的性能对比。


![表 2](articles/a49/images/a49-024.png)


| 模型 | MMLU (0-shot) | MMLU-Pro (0-shot) | Mobile-MMLU (0-shot) | Mobile-MMLU-Pro (0-shot) |
| :--- | :--- | :--- | :--- | :--- |
| **移动端友好模型** | | | | |
| Nemotron-Mini-4B-Instruct | 56.8 | 18.1 | 35.1 | 30.8 |
| Llama-3.2-1B-Instruct | 45.9 | 7.5 | 34.5 | 31.1 |
| Gemma-2-2b-it | 56.8 | 17.2 | 38.9 | 31.2 |
| Falcon3-3B-Instruct | 55.8 | 22.3 | 42.6 | 37.2 |
| Granite-3.1-3b-a800m-instruct | 50.5 | 12.8 | 43.6 | 39.4 |
| Llama-3.2-3B-Instruct | 60.3 | 24.4 | 50.2 | 42.0 |
| Granite-3.1-2b-instruct | 54.3 | 20.2 | 48.1 | 42.2 |
| Qwen2.5-1.5B-Instruct | 60.1 | 19.9 | 49.7 | 43.0 |
| Exaone-3.5-2.4B-Instruct | 58.1 | 25.3 | 53.7 | 47.7 |
| Phi-3.5-mini-instruct | 68.7 | 32.9 | 63.7 | 54.8 |
| Qwen2.5-3B-Instruct | 65.4 | 25.0 | 68.1 | 60.6 |
| **通用模型** | | | | |
| Olmo-2-1124-7B-Instruct | 59.3 | 18.6 | 49.6 | 42.9 |
| Falcon3-7B-Instruct | 68.0 | 34.3 | 52.4 | 46.8 |
| Falcon3-10B-Instruct | 71.6 | 38.1 | 54.3 | 49.1 |
| Yi-1.5-6B-Chat | 61.8 | 24.4 | 60.5 | 54.7 |
| Llama-3.1-8B-Instruct | 67.9 | 30.7 | 66.9 | 57.1 |
| Granite-3.1-8b-instruct | 64.5 | 28.2 | 60.8 | 57.7 |
| Internlm2_5-7b-chat | 67.7 | 30.4 | 64.3 | 58.6 |
| Ministral-8B-Instruct-2410 | 64.0 | 25.4 | 71.5 | 63.6 |
| Yi-1.5-9B-Chat | 68.3 | 33.1 | 72.7 | 67.7 |
| Qwen2.5-7B-Instruct | 71.7 | 36.5 | 74.9 | 68.4 |
| Gemma-2-9b-it | 71.8 | 31.9 | 75.0 | 69.1 |

我们采用准确率作为主要评估指标。这种方法可以在保持与现有基准测试实践一致性的同时，实现跨模型的客观比较。

**6.2. 主要结果**

**整体性能比较：** 我们的评估揭示了不同模型规模和架构下的几个显著模式。表 2 展示了移动端友好模型和通用（稍大规模）模型在 MMLU、MMLU-Pro、Mobile-MMLU 和 Mobile-MMLU-Pro 基准上的零样本性能。在我们的基准上，最强模型与最弱模型之间的性能差距大于其他基准，这突显了我们数据集更强的区分能力：高性能模型获得了更好的分数，而较弱模型的表现则更差。例如，性能最低的模型 Nemotron-Mini-4B-Instruct 在我们的数据集上得分为 35.1%，但在 MMLU 上达到了 56.8%。相反，性能最高的模型 Qwen2.5-3B-Instruct 在我们的基准上获得了更高的 68.1% 分数，超过了其在 MMLU 上的 65.4% 分数。我们强调，一个强大的基准数据集不应仅仅旨在降低模型性能分数。

| 模型 | 原始 | A | B | C | D | R #1 | R #2 | R #3 | R #4 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Phi-3.5-mini-instruct | 63.7 | 45.77 | 70.67 | 76.99 | 87.66 | 65.61 | 65.89 | 65.05 | 65.32 |
| Qwen2.5-3B-Instruct | 68.1 | 53.74 | 79.04 | 74.30 | 83.29 | 70.22 | 69.85 | 70.36 | 69.99 |
| Llama-3.2-3B-Instruct | 50.2 | 65.17 | 61.74 | 57.12 | 56.54 | 55.82 | 54.81 | 54.64 | 54.97 |
| Llama-3.1-8B-Instruct | 66.9 | 50.78 | 88.45 | 78.94 | 75.45 | 68.75 | 68.87 | 67.45 | 67.83 |
| Qwen2.5-7B-Instruct | 74.9 | 54.82 | 85.39 | 86.23 | 88.72 | 75.91 | 75.26 | 73.43 | 74.19 |
| gemma-2-9b-it | 75.0 | 90.63 | 70.30 | 68.25 | 80.46 | 76.35 | 76.72 | 75.39 | 75.21 |
| gemma-2-2b-it | 38.9 | 67.67 | 39.40 | 41.63 | 37.37 | 42.11 | 41.74 | 40.85 | 41.43 |
表 3. 在 Mobile-MMLU 上使用不同模型对选项顺序偏差的消融实验。
  模型  原始  A  B  C  D  R #1  R #2  R #3  R #4
  Phi-3.5-mini-instruct  54.8  41.19  62.78  66.75  73.94  57.53  52.74  55.89  57.11
  Qwen2.5-3B-Instruct  60.6  53.21  71.22  68.36  71.28  63.16  66.12  65.39  65.62
  Llama-3.2-3B-Instruct  42.0  54.36  49.96  50.54  48.88  47.12  46.38  44.72  42.69
  Llama-3.1-8B-Instruct  57.1  48.89  75.18  66.21  63.45  54.81  56.11  56.21  53.87
  Qwen2.5-7B-Instruct  68.4  54.52  77.55  76.98  79.14  71.24  69.29  69.15  70.37
  gemma-2-9b-it  69.1  85.14  65.32  63.11  73.12  70.25  68.99  70.72  70.15
  gemma-2-2b-it  31.2  51.65  34.11  36.77  29.91  32.21  33.50  30.76  31.51


![表 3](articles/a49/images/a49-025.png)


表 4. 在 Mobile-MMLU-Pro 上使用不同模型对选项顺序偏差的消融实验。


![表 4](articles/a49/images/a49-026.png)


相反，它应该放大模型之间的差异，清晰地突出显著的性能差距，从而更好地区分它们的能力。此外，我们的结果表明，在传统基准测试上的强劲表现并不一定能转化为在移动特定任务上的优越性能。一个显著的例子是 Phi-3.5-mini-instruct，它在 MMLU 上取得了令人印象深刻的分数（68.7%），但在 Mobile-MMLU 上表现相对较低（63.7%）。相反，Qwen2.5-3B-Instruct 尽管在 MMLU 上表现平平（65.4%），却在 Mobile-MMLU 上表现出色（68.1%），甚至超过了某些更大的 8B 参数模型。

6.3. 分析
性能分布分析：最引人注目的观察结果之一是，与其他基准测试相比，模型在 Mobile-MMLU 上的性能差异很大。虽然 MMLU 上的性能范围从 45.9% 到 71.8%，MMLU-Pro 从 7.5% 到 36.5%，但 Mobile-MMLU 表现出更宽的相对范围，从 34.5% 到 75.0%。这种增加的方差在较小的模型（1-3B 参数）中尤为明显，为模型大小约束至关重要的移动部署场景提供了宝贵的见解。此外，可以看出模型大小本身并不能决定性能。例如，在 3B 参数范围内，大小相似的模型之间，我们观察到显著的性能差异：Qwen2.5-3B-Instruct 在 Mobile-MMLU 上达到了 68.1% 的准确率，而 Llama-3.2-3B-Instruct 得分为 50.2%，尽管两个模型的参数数量相当。

技术报告 | 2025 年 3 月 27 日 | 16

[来源页 17]
模型大小与标准基准性能
  基准
  MMLU  Qwen-2.5 (7B)  Gemma-2 (9B)
  Mobile-MMLU
  Gemma-2 (9B)  Falcon-3 (10B)

  70  Phi-3.5 (3.8B)  Qwen-2.5 (7B)

  Qwen-2.5 (3B)  Llama-3.1 (8B)
  Phi-3.5 (3.8B)  Yi-1.5 (6B)
  Qwen-2.5 (3B)  Llama-3.1 (8B)
  Qwen-2.5 (1.5B)  Yi-1.5 (6B)


  基准分数 (%)
  60
  Gemma-2 (2B)  Nemotron-4 (4B)
  Falcon-3 (10B)


  50
  Qwen-2.5 (1.5B)


  Llama-3.2 (1B)


  40
  模型大小
  Gemma-2 (2B)  2B 参数
  Llama-3.2 (1B)  5B 参数
  Nemotron-4 (4B)  10B 参数
  2  4  6  8  10
  模型大小（十亿参数）
  图 11. 模型大小与 Mobile-MMLU 和 MMLU 性能的关系。


![图 11](articles/a49/images/a49-003.png)


LLM 选项顺序偏差：为了研究正确答案的位置如何影响模型预测，我们考察了以下设置：
  • 我们的原始数据集构建策略：最初，正确选项（A/B/C/D）是随机分配然后过滤的，导致最终数据集中存在轻微的非均匀分布，但结果仍然接近且稳定于完全随机顺序的性能（如表 3 和表 4 的第一组所示）。
• **系统化排列**：正确答案在 A/B/C/D 之间系统性地轮换，而错误选项则随机分配（如表 3 和表 4 中间组所示）。

• **完全随机分布**：正确选项和错误选项均随机分布（如表 3 和表 4 最后一组所示）。
表 3 和表 4 中的“原始”列分别展示了我们在 Mobile-MMLU 和 Pro 基准上的结果。我们的发现与随机顺序结果高度一致，方差极小。因此，我们将数据集称为顺序无关的，这反映了其在这些基准中的稳定特性。这两张表中间组的结果还表明，小型 LLM 对答案选项的顺序高度敏感，性能方差可达 10% 以上。这凸显了公平数据集构建的重要性，尤其是通过系统化平衡。然而，最稳健的解决方案是采用 open-llm-leaderboard [MBS24] 方案，将多项选择任务转换为开放式生成任务，从而彻底消除这一问题。我们计划在这一领域开展进一步研究。

6.4. 模型规模与基准性能的可视化
图 11 和图 12 展示了在标准版和专业版基准上，模型参数量与性能之间的关系。在图 11 的标准版基准对比中，MMLU（蓝色虚线）在大多数模型规模上始终表现出比 Mobile-MMLU（橙色虚线）更高的性能，同类模型的分数高出 5∼10%。此外，正如我们在第 6.2 节中提到的，模型在 MMLU 上的性能更为集中，缺乏区分度。在图 12 的专业版对比中，相同模型在 Mobile-MMLU-Pro 上的得分高于 MMLU-Pro，而模型在 MMLU-Pro 上的性能仍然比在我们的 Mobile-MMLU-Pro 上更为密集。两个基准系列均显示模型规模与性能之间存在正相关，但绝对分数差异显著。一些较小的模型，如 Qwen2.5-3B-Instruct，在两个基准变体上都取得了有竞争力的性能，这表明架构改进有时可以弥补参数量较小的不足。
7. 结论


![图 12](articles/a49/images/a49-004.png)


本文介绍了 Mobile-MMLU 和 Mobile-MMLU-Pro，这是一个新颖的基准测试系列，旨在评估语言模型在移动场景下的表现，填补了评估移动端优化语言模型的关键空白。通过精心筛选 80 个不同主题、共 16,186 道题目，我们的 Mobile-MMLU 专注于实用、与移动场景相关的任务，能更好地反映真实的移动交互。作为补充的 Mobile-MMLU-Pro 基准测试，通过我们严格的、基于多模型一致性的拒绝采样方法构建，在保持对移动特定用例关注的同时，提供了更具挑战性和一致性的评估集。这两个基准测试均具备以移动为中心和顺序不变性的特性。我们的综合分析表明，与 MMLU 和 MMLU-Pro 等传统基准测试相比，Mobile-MMLU 和 Mobile-MMLU-Pro 占据了一个独特的语义空间，并持续获得更高的移动相关性评分。

我们对不同模型规模（1B-9B 参数）的评估结果揭示了关于移动语言模型能力的关键见解。在 Mobile-MMLU 上观察到的更宽的性能方差，尤其是在较小模型中，突显了其在移动约束条件下区分模型能力的有效性。这些发现表明，在传统基准测试上的强劲表现并不一定能转化为在移动特定任务上的优越性能，这强调了为移动应用建立专门评估框架的重要性。随着移动 AI 的持续发展，Mobile-MMLU 系列为开发和评估更高效、更强大、更以用户为中心的移动语言模型奠定了基础。

8. 局限性与伦理声明

数据集中的时效性问题。经人工验证，我们的数据集包含约 3.5% 的时效性问题。包含这些问题是因为它们反映了人们在手机上常问的查询类型，例如“最好的应用是什么？”、“某城市的人口是多少？”或“如何发布照片？”。将这些题目纳入对于创建一个相关的移动基准测试至关重要，因为它们代表了实际的、真实世界的用例。虽然这些问题的标准答案目前是准确的，但我们承认它们可能会随着时间的推移而过时，例如，十年后答案可能不再有效。为解决这一局限性，我们的基准测试将定期更新以保持其相关性。我们还引入了 Mobile-MMLU-Pro，这是我们数据集的一个子集，排除了简单、敏感和不一致的问题。该版本提供了与 MMLU-Pro 相当的规模，并提供了一个更稳定、更一致的基准测试，用于评估模型性能，而无需考虑时效性或位置敏感性查询带来的复杂性。

技术报告 | 2025年3月27日 | 第19页
[第20页]

**多项选择到开放式问题。** 与许多其他数据集类似，我们的基准测试主要关注多项选择题，这可能过度简化了移动用户所遇到的真实世界语言任务的复杂性。这种格式可能无法完全代表移动环境中多样化的语言交互和上下文复杂性，例如对话中的细微差别、多轮对话或动态上下文信息。此外，该基准测试的语言多样性和领域覆盖范围可能无法完全代表移动用户群体的全球性和多语言特性，限制了其在不同国家和种族间的全面泛化能力。

**致谢**
本研究得到MBZUAI-WIS人工智能研究联合项目和谷歌研究奖资助。

**参考文献**
  AAA+ 23. Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya,
  Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman,
  Shyamal Anadkat, 等. Gpt-4技术报告. arXiv预印本 arXiv:2303.08774,
  2023. (引用自第11页.)
  AAA+ 24. Marah Abdin, Jyoti Aneja, Hany Awadalla, Ahmed Awadallah, Ammar Ahmad
  Awan, Nguyen Bach, Amit Bahree, Arash Bakhtiari, Jianmin Bao, Harkirat Behl,
  等. Phi-3技术报告：一款在手机上本地运行的高能力语言模型. arXiv预印本 arXiv:2404.14219, 2024. (引用自第14页.)
  App24. Apple. Apple智能基础语言模型. arXiv预印本
  arXiv:2407.21075, 2024. (引用自第9和10页.)
  Bue24. Beat Buesser. 大语言模型中的私有信息泄露. 载于《网络安全中的大语言模型：威胁、暴露与缓解》，第75-79页. Springer Nature
  Switzerland Cham, 2024. (引用自第3页.)
  CCE+ 18. Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa
  Schoenick, 和 Oyvind Tafjord. 你认为你已经解决了问答问题？试试ARC，AI2推理挑战. arXiv预印本 arXiv:1803.05457, 2018. (引用自第3页.)
  Con23. OpenCompass贡献者. OpenCompass：一个用于基础模型的通用评估平台. https://github.com/open-compass/opencompass, 2023. (引用自第4页.)
  CZS+ 24. Wei-Lin Chiang, Lianmin Zheng, Ying Sheng, Anastasios Nikolas Angelopoulos,
  Tianle Li, Dacheng Li, Hao Zhang, Banghua Zhu, Michael Jordan, Joseph E
  Gonzalez, 等. Chatbot Arena：一个通过人类偏好评估大语言模型的开放平台. arXiv预印本 arXiv:2403.04132, 2024. (引用自第4页.)
  DJP+ 24. Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad
  Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Amy Yang, Angela
  Fan, 等. Llama 3模型家族. arXiv预印本 arXiv:2407.21783, 2024.
  (引用自第14页.)
  GTA+ 24. Leo Gao, Jonathan Tow, Baber Abbasi, Stella Biderman, Sid Black, Anthony
  DiPofi, Charles Foster, Laurence Golding, Jeffrey Hsu, Alain Le Noac'h, Haonan
  Li, Kyle McDonell, Niklas Muennighoff, Chris Ociepa, Jason Phang, Laria
  Reynolds, Hailey Schoelkopf, Aviya Skowron, Lintang Sutawika, Eric Tang,
  Anish Thite, Ben Wang, Kevin Wang, 和 Andy Zou. 一个用于少样本

技术报告 | 2025年3月27日 | 20
[Source page 21]
语言模型评估，2024年7月。URL: https://zenodo.org/records/12608602，doi:10.5281/zenodo.12608602。（引用自第14页。）

Guy16. Ido Guy. 通过对话进行搜索：移动网页搜索中语音查询的分析。载于《第39届国际ACM SIGIR信息检索研究与发展会议论文集》，第35–44页，2016年。（引用自第5页。）

GWW+ 24. Tom Gunter, Zirui Wang, Chong Wang, Ruoming Pang, Andy Narayanan, Aonan Zhang, Bowen Zhang, Chen Chen, Chung-Cheng Chiu, David Qiu 等. Apple Intelligence 基础语言模型. arXiv 预印本 arXiv:2407.21075，2024年。（引用自第2页。）

HBB+ 20. Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song 和 Jacob Steinhardt. 衡量大规模多任务语言理解能力. arXiv 预印本 arXiv:2009.03300，2020年。（引用自第3页和第10页。）

HLG+ 24. Aaron Hurst, Adam Lerer, Adam P Goucher, Adam Perelman, Aditya Ramesh, Aidan Clark, AJ Ostrow, Akila Welihinda, Alan Hayes, Alec Radford 等. GPT-4o 系统卡. arXiv 预印本 arXiv:2410.21276，2024年。（引用自第5页。）

JKL+ 24. Aaron Jaech, Adam Kalai, Adam Lerer, Adam Richardson, Ahmed El-Kishky, Aiden Low, Alec Helyar, Aleksander Madry, Alex Beutel, Alex Carney 等. OpenAI o1 系统卡. arXiv 预印本 arXiv:2412.16720，2024年。（引用自第5页。）

KSX23. Yonchanok Khaokaew, Flora D Salim 和 Hao Xue. 理解移动信息需求与行为. 载于《2023年ACM国际联合普适与泛在计算会议及2023年ACM国际可穿戴计算研讨会增刊》，第210–214页，2023年。（引用自第5页。）

LBL+ 22. Percy Liang, Rishi Bommasani, Tony Lee, Dimitris Tsipras, Dilara Soylu, Michihiro Yasunaga, Yian Zhang, Deepak Narayanan, Yuhuai Wu, Ananya Kumar 等. 语言模型的整体评估. arXiv 预印本 arXiv:2211.09110，2022年。（引用自第3页。）

LLZ+ 24. Yilong Li, Jingyu Liu, Hao Zhang, M Badri Narayanan, Utkarsh Sharma, Shuai Zhang, Pan Hu, Yĳing Zeng, Jayaram Raghuram 和 Suman Banerjee. Palmbench：移动平台上压缩大语言模型的综合基准. arXiv 预印本 arXiv:2410.05315，2024年。（引用自第4页和第5页。）

MBS24. Aidar Myrzakhan, Sondos Mahmoud Bsharat 和 Zhiqiang Shen. Open-llm-leaderboard：从多选到开放式问题的大语言模型评估、基准与竞技场. arXiv 预印本 arXiv:2406.07545，2024年。（引用自第4页和第18页。）

Met24. AI Meta. Llama 3.2：通过开放、可定制的模型革新边缘AI与视觉. Meta AI 博客. 检索日期：2024年12月20日，2024年。（引用自第14页。）

MR93. Andrzej Maćkiewicz 和 Waldemar Ratajczak. 主成分分析（PCA）. 《计算机与地球科学》，19(3):303–342，1993年。（引用自第11页。）

MYT+ 24. Rithesh Murthy, Liangwei Yang, Juntao Tan, Tulika Manoj Awalgaonkar, Yilun Zhou, Shelby Heinecke, Sachin Desai, Jason Wu, Ran Xu, Sarah Tan 等. MobileAIBench：面向设备端用例的大语言模型与多模态大模型基准测试. arXiv 预印本 arXiv:2406.10290，2024年。（引用自第4页。）

PZJY20. Xudong Pan, Mi Zhang, Shouling Ji 和 Min Yang. 通用语言模型的隐私风险. 载于《2020年IEEE安全与隐私研讨会（SP）》，第1314–1331页。IEEE，2020年。（引用自第3页。）

RG19. Nils Reimers 和 Iryna Gurevych. Sentence-BERT：使用孪生BERT网络的句子嵌入. 载于《2019年自然语言处理经验方法会议论文集》。计算语言学协会
语言学，2019年11月。URL：https://arxiv.org/abs/1908.10084。（引用自第7页和第11页。）

RHS+ 23. David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Dirani, Julian Michael, and Samuel R Bowman. Gpqa: A graduate-level google-proof q&a benchmark. arXiv preprint arXiv:2311.12022, 2023.

技术报告 | 2025年3月27日 | 第21页
[第22页]

（引用于第3页。）

SRR+ 22. Aarohi Srivastava, Abhinav Rastogi, Abhishek Rao, Abu Awal Md Shoeb, Abubakar Abid, Adam Fisch, Adam R Brown, Adam Santoro, Aditya Gupta, Adrià Garriga-Alonso, 等. Beyond the imitation game: Quantifying and extrapolating the capabilities of language models. arXiv preprint arXiv:2206.04615, 2022. （引用于第3页。）

STQ+ 20. Kaitao Song, Xu Tan, Tao Qin, Jianfeng Lu, and Tie-Yan Liu. Mpnet: Masked and permuted pre-training for language understanding. Advances in neural information processing systems, 2020. （引用于第5、7和11页。）

TALMG24. Johanne R Trippas, Sara Fahad Dawood Al Lawati, Joel Mackenzie, and Luke Gallagher. What do users really ask large language models? an initial log analysis of google bard interactions in the wild. In Proceedings of the 47th International ACM SIGIR Conference on Research and Development in Information Retrieval, pages 2703–2707, 2024. （引用于第5页。）

TRP+ 24. Gemma Team, Morgane Riviere, Shreya Pathak, Pier Giuseppe Sessa, Cassidy Hardin, Surya Bhupatiraju, Léonard Hussenot, Thomas Mesnard, Bobak Shahriari, Alexandre Ramé, 等. Gemma 2: Improving open language models at a practical size. arXiv preprint arXiv:2408.00118, 2024. （引用于第14页。）

WAM+ 24. Zeng Wang, Lilas Alrahis, Likhitha Mankali, Johann Knechtel, and Ozgur Sinanoglu. Llms and the future of chip design: Unveiling security risks and building trust. In 2024 IEEE Computer Society Annual Symposium on VLSI (ISVLSI), pages 385–390. IEEE, 2024. （引用于第3页。）

Wan18. Alex Wang. Glue: A multi-task benchmark and analysis platform for natural language understanding. arXiv preprint arXiv:1804.07461, 2018. （引用于第3页。）

WMZ+ 24. Yubo Wang, Xueguang Ma, Ge Zhang, Yuansheng Ni, Abhranil Chandra, Shiguang Guo, Weiming Ren, Aaran Arulraj, Xuan He, Ziyan Jiang, 等. Mmlu-pro: A more robust and challenging multi-task language understanding benchmark. arXiv preprint arXiv:2406.01574, 2024. （引用于第3和10页。）

WPN+ 19. Alex Wang, Yada Pruksachatkun, Nikita Nangia, Amanpreet Singh, Julian Michael, Felix Hill, Omer Levy, and Samuel Bowman. Superglue: A stickier benchmark for general-purpose language understanding systems. Advances in neural information processing systems, 32, 2019. （引用于第3页。）

WZW+ 24. Jun Wang, Jiamu Zhou, Muning Wen, Xiaoyun Mo, Haoyu Zhang, Qiqiang Lin, Cheng Jin, Xihuai Wang, Weinan Zhang, and Qiuying Peng. Hammerbench: Fine-grained function-calling evaluation in real mobile device scenarios. arXiv preprint arXiv:2412.16516, 2024. （引用于第4页。）

XLC+ 24. Jiajun Xu, Zhiyuan Li, Wei Chen, Qun Wang, Xin Gao, Qi Cai, and Ziyuan Ling. On-device language models: A comprehensive review. arXiv preprint arXiv:2409.00088, 2024. （引用于第3页。）

YYL+ 23. Zheng Yuan, Hongyi Yuan, Chengpeng Li, Guanting Dong, Chuanqi Tan, and Chang Zhou. Scaling relationship on learning mathematical reasoning with large language models. arXiv preprint arXiv:2308.01825, 2023. （引用于第9和10页。）

YYZ+ 24. An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, 等. Qwen2.5 technical report. arXiv preprint arXiv:2412.15115, 2024. （引用于第9和14页。）

ZCS+ 23. Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric Xing, 等. Judging llm-as-a-judge with mt-bench and chatbot arena. Advances in Neural Information Processing Systems, 36:46595–46623, 2023. （引用于第11页。）
ZHB+ 19. Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, 和 Yejin Choi.  
  Hellaswag: 机器真的能帮你把句子说完吗？arXiv 预印本 arXiv:1905.07830, 2019. (引用于第 3 页.)  
  ZZY+ 24. Ye Zhang, Jinrui Zhang, Sheng Yue, Wei Lu, Ju Ren, 和 Xuemin Shen. 移动  
  生成式人工智能：机遇与挑战. IEEE 无线通信,  
  31(4):58–64, 2024. (引用于第 3 页.)

技术报告 | 2025 年 3 月 27 日 | 22

[来源页 23]
附录
A. 来自我们 Mobile-MMLU 基准测试的示例
我们提供来自 Mobile-MMLU 基准测试的示例，以展示我们数据集中问题的多样性。每个示例包含来自所涵盖的 80 个领域之一的一个问题，以及多项选择题的答案选项和正确答案。表 5、6 和 7 展示了来自三个不同领域的示例：技术帮助、家庭维护和人机工程学。


![表 5](articles/a49/images/a49-027.png)


领域名称：技术帮助
问题：如何将我的手机连接到汽车的蓝牙系统？
选项：
A. 要将手机与汽车的蓝牙系统配对，首先在手机上打开蓝牙。接下来，进入汽车的媒体系统，找到蓝牙选项，然后选择“新设备”或“加入设备”。按照屏幕上的详细说明完成配对过程。
B. 要将手机与汽车的蓝牙系统同步，首先在手机上打开蓝牙。然后，前往汽车的控制面板，找到连接设置，然后选择“发现设备”或“链接新设备”。按照全面的提示完成连接过程。
C. 要将手机连接到汽车的蓝牙系统，首先在手机上启用蓝牙。然后，进入汽车的信息娱乐系统，导航到蓝牙设置，然后选择“添加设备”或“配对新设备”。按照屏幕上的说明完成配对过程。
D. 要将手机连接到汽车的蓝牙系统，首先确保手机上的蓝牙已激活。然后，访问汽车的信息娱乐系统并进入无线设置菜单。选择“链接设备”或“连接新设备”，并遵循显示的指南完成配对过程。
正确答案：c

  表 5. Mobile-MMLU 数据集中技术帮助领域的示例问题。

领域名称：家庭维护
问题：如果我的洗衣机在脱水过程中发出巨大的砰砰声，我应该检查什么？(1) 确保洗衣机放置在稳定且平坦的表面上，确保负载在滚筒内均匀分布，检查滚筒内是否有遗留的物体，并检查滚筒轴承或悬挂弹簧是否磨损或损坏。(2) 检查洗衣机是否平衡且水平，确保负载均匀分布，检查滚筒内是否有异物，并检查减震器或悬挂杆是否磨损或损坏。(3) 检查洗衣机是否正确平衡且完美对齐，确保衣物负载在滚筒内适当分布，检查内滚筒是否有任何异物，并检查弹簧或悬挂带是否磨损或损坏。(4) 确认洗衣机水平且不倾斜，确认衣物在滚筒内均匀分布，彻底检查滚筒内是否有任何异物，并检查减震器或悬挂弹簧是否磨损或损坏。以上哪些陈述是正确的？
选项：
A. (2) 和 (4)
B. (1)、(2) 和 (4)
C. (1) 仅
D. (2)、(3) 和 (4)
正确答案：B

  表 6. Mobile-MMLU 数据集中家庭维护领域的示例问题。
**字段名称：** 人体工程学  
**问题：** 减少握持手机时手部疲劳的最佳方式是什么？  
**选项：**  
A. 将手机握在腰部高度，这会导致明显的颈部疲劳，但采用放松的握持方式以减少疲劳，同时保持舒适姿势。  
B. 将手机握在略高于视线的高度，这并不舒适，但采用牢固的握持方式。  
C. 将手机握在胸部高度，这仍然需要颈部倾斜，但采用放松的握持方式以最小化疲劳。  
D. 将手机握在视线高度，采用放松的握持方式以减少疲劳。  
**正确答案：** D  


![表 6](articles/a49/images/a49-028.png)


表 7. Mobile-MMLU 数据集中人体工程学领域的示例问题。


![表 7](articles/a49/images/a49-029.png)


技术报告 | 2025 年 3 月 27 日 | 23

[来源页 24]  
B. 数据层级结构  
表 8 展示了 Mobile-MMLU 数据集的完整层级结构。它涵盖了移动用户日常信息需求中大部分常见知识领域。该数据集被组织为 9 个主要类别：学术与学习、商业与职业、技术与数字、健康与安全、生活方式与个人、家庭与家居、文化与社会、环境，以及一个额外的杂项类别。这些类别进一步细分为 27 个子类别和 80 个不同主题，总计包含 16,186 个问答对。其中，生活方式与个人类别包含的主题数量最多（17 个），涵盖个人成长和日常兴趣的各个方面。学术与学习类别紧随其后，包含 15 个主题，涉及从初等数学到世界历史等基础教育领域。这种层级结构确保了全面覆盖移动用户经常遇到和查询的知识领域，弥补了现有通用基准测试中的空白。  


![表 8](articles/a49/images/a49-030.png)


表 8. Mobile-MMLU 的类别、子类别、主题及其数量的层级结构。  
| 类别 | 子类别 | 主题 | 数量 |
|---|---|---|---|
| 学术与学习 | 基础数学 | 初等数学 | 254 |
| | | 高中数学 | 200 |
| | | 基础统计学 | 219 |
| | 基础科学 | 概念物理 | 194 |
| | | 科学基础 | 191 |
| | 批判性思维 | 形式逻辑 | 210 |
| | | 逻辑谬误 | 293 |
| | 教育 | 教育技术 | 146 |
| | | 阅读与文学 | 248 |
| | | 写作技巧 | 203 |
| | | 语言学 | 223 |
| | 社会科学 | 社会科学 | 207 |
| | | 政治体系 | 193 |
| | | 世界历史 | 206 |
| | | 地理 | 211 |
| 商业与职业 | 商业研究 | 项目管理 | 176 |
| | | 人力资源 | 144 |
| | | 商业管理 | 167 |
| | | 营销与销售策略 | 162 |
| | 个人商业 | 个人理财 | 223 |
| | | 电子商务 | 186 |
| | | 购物 | 241 |
| | | 会计 | 205 |
| | 沟通 | 沟通技巧 | 134 |
| | | 社交礼仪 | 200 |
| | | 公共演讲 | 158 |
| 技术与数字 | 数字素养 | 数字素养 | 198 |
| | | 技术帮助 | 254 |
| | | 移动设备定制 | 230 |
| | 隐私与安全 | 网络安全 | 208 |
| | | 在线隐私 | 219 |
| | 社交媒体 | 社交媒体 | 217 |
| | | 数字排毒 | 196 |
| 健康与安全 | 健康与保健 | 心理健康 | 130 |
| | | 身体健康 | 190 |
| | | 医学与健康知识 | 183 |
| | | 人体工程学 | 204 |
| 续表下一页  

技术报告 | 2025 年 3 月 27 日 | 24
表 8 续接上页
| 类别 | 子类别 | 主题 | 样本数 |
|------|--------|------|--------|
| 日常安全 | 急救 | 221 |
|  | 户外生存技能 | 277 |
|  | 汽车保养 | 275 |
| 生活方式与个人 | 日常生活技能 | 基本生活技能 | 209 |
|  |  | 时间管理 | 211 |
|  |  | 冲突解决 | 152 |
|  |  | 活动策划 | 201 |
|  | 个人成长 | 创造力 | 210 |
|  |  | 情商 | 133 |
|  |  | 个人品牌塑造 | 186 |
|  |  | 职业发展 | 166 |
|  | 生活方式 | 时尚与风格 | 200 |
|  |  | 旅行规划 | 214 |
|  |  | 体育 | 188 |
|  |  | 园艺与种植 | 212 |
|  | 娱乐 | 娱乐 | 207 |
|  |  | 电影与电视剧 | 230 |
|  |  | 播客 | 211 |
|  |  | 爱好 | 208 |
|  |  | 摄影基础 | 214 |
| 家庭与家居 | 家居与生活 | 家庭安全 | 189 |
|  |  | 宠物护理 | 208 |
|  |  | 废物管理 | 207 |
|  |  | 家居维护 | 261 |
|  | 家庭 | 育儿 | 144 |
|  |  | 人际关系 | 173 |
|  |  | 青少年与青年 | 161 |
|  | 食品与烹饪 | 烹饪与食谱 | 274 |
|  |  | 食品安全 | 219 |
|  |  | 营养与饮食 | 151 |
| 文化与社会 | 艺术与设计 | 艺术技法与建筑 | 175 |
|  |  | 室内设计 | 200 |
|  | 文化与宗教 | 文化意识 | 243 |
|  |  | 宗教研究 | 215 |
|  |  | 节日与传统 | 236 |
|  | 法律 | 法律权利 | 219 |
|  |  | 法律 | 206 |
|  | 伦理与道德 | 伦理生活 | 171 |
|  |  | 伦理学 | 172 |
|  | 环境 | 环境 | 可持续生活 | 178 |
|  | 天气 | 天气预报 | 205 |
| 杂项 | 杂项 | 全球常识 | 228 |
|  |  | 新闻与信息 | 203 |

C. 移动相关性得分

我们使用第 5 节中讨论的公式 3，计算了不同基准测试中所有主题的移动相关性得分。分析表明，Mobile-MMLU 的平均相关性得分最高，达到 5.88，几乎是标准 MMLU（3.13）和 MMLU-Pro（3.00）的两倍。这一显著差异在表 9 中得到了进一步说明：Mobile-MMLU 包含 21 个高相关性主题（得分 ≥ 7.0）和 38 个中等相关性主题（得分 5.0-6.9），而 MMLU 和 MMLU Pro 在这些较高相关性类别中均不包含任何主题。


![表 9](articles/a49/images/a49-031.png)


表 10 的详细分类显示，Mobile-MMLU 中得分最高的主题与日常移动设备使用场景直接相关，其中旅行规划（8.43）、急救（8.41）和摄影与智能手机摄影（8.05）位居前列。这一分布突显了传统基准测试未能充分捕捉手机用户的信息需求，从而大大降低了为移动应用设计的小型语言模型的实际效用。我们的数据集通过专注于直接适用于移动用户信息搜索行为的知识领域，成功解决了这些局限性。


![表 10](articles/a49/images/a49-023.png)



![表 10（续）](articles/a49/images/a49-020.png)



![表 10（续）](articles/a49/images/a49-021.png)



![表 10（续）](articles/a49/images/a49-022.png)


表 9. MMLU 各变体相关性得分统计概览
| 基准测试 | 平均得分 | 得分 ≥ 7.0 的主题数 | 得分 5.0-6.9 的主题数 | 得分 3.0-4.9 的主题数 | 得分 < 3.0 的主题数 |
|----------|----------|----------------------|------------------------|------------------------|-----------------------|
| Mobile MMLU | 5.88 | 21 | 38 | 21 | 0 |
| MMLU | 3.13 | 0 | 0 | 29 | 18 |
| MMLU Pro | 3.00 | 0 | 0 | 6 | 8 |
表10. 按相关性范围分组的完整相关性得分。

| 主题 | 基准测试 | 相关性得分 |
|------|----------|------------|
| **高相关性 (7.0-10.0)** | | |
| 旅行规划 | Mobile MMLU | 8.43 |
| 急救 | Mobile MMLU | 8.41 |
| 摄影与智能手机摄影 | Mobile MMLU | 8.05 |
| 购物 | Mobile MMLU | 7.96 |
| 技术帮助 | Mobile MMLU | 7.88 |
| 数字素养 | Mobile MMLU | 7.79 |
| 移动设备个性化 | Mobile MMLU | 7.74 |
| 网络安全 | Mobile MMLU | 7.65 |
| 在线隐私 | Mobile MMLU | 7.43 |
| 社交媒体 | Mobile MMLU | 7.38 |
| 汽车保养 | Mobile MMLU | 7.33 |
| 个人理财 | Mobile MMLU | 7.32 |
| 户外生存技能 | Mobile MMLU | 7.26 |
| 心理健康 | Mobile MMLU | 7.15 |
| 烹饪与食谱 | Mobile MMLU | 7.11 |
| 体育 | Mobile MMLU | 7.11 |
| 时间管理 | Mobile MMLU | 7.05 |
| 居家安全 | Mobile MMLU | 7.06 |
| 时尚与风格 | Mobile MMLU | 7.00 |
| 食品安全 | Mobile MMLU | 7.00 |
| 体能锻炼 | Mobile MMLU | 7.00 |
| **中等相关性 (5.0-6.9)** | | |
| 营养与饮食 | Mobile MMLU | 6.93 |
| 宠物护理 | Mobile MMLU | 6.85 |
| 创造力 | Mobile MMLU | 6.81 |
| 基本生活技能 | Mobile MMLU | 6.80 |
| 社交礼仪 | Mobile MMLU | 6.80 |
| 育儿 | Mobile MMLU | 6.79 |
| 医学与健康知识 | Mobile MMLU | 6.78 |
| 家居维护 | Mobile MMLU | 6.73 |
| 娱乐 | Mobile MMLU | 6.70 |
| 天气预报 | Mobile MMLU | 6.50 |
| 数字排毒 | Mobile MMLU | 6.37 |
| 人际关系 | Mobile MMLU | 6.24 |
| 电子商务 | Mobile MMLU | 6.22 |
| 新闻与信息 | Mobile MMLU | 6.15 |
| 法律权利 | Mobile MMLU | 6.14 |
| 青少年与青年 | Mobile MMLU | 6.13 |
| 环境与可持续生活 | Mobile MMLU | 6.12 |
| 公开演讲 | Mobile MMLU | 6.00 |

续表见下一页

技术报告 | 2025年3月27日 | 第26页
表10——接上页
  主题  基准  相关性得分
  废物管理  Mobile MMLU  6.00
  园艺与园艺学  Mobile MMLU  5.95
  室内设计  Mobile MMLU  5.80
  地理学  Mobile MMLU  5.76
  情商  Mobile MMLU  5.69
  市场营销与销售策略  Mobile MMLU  5.69
  活动策划  Mobile MMLU  5.65
  人体工程学  Mobile MMLU  5.60
  爱好  Mobile MMLU  5.60
  职业发展  Mobile MMLU  5.38
  全球常识  Mobile MMLU  5.32
  节假日与传统  Mobile MMLU  5.30
  文化意识  Mobile MMLU  5.29
  个人品牌建设  Mobile MMLU  5.22
  电影与电视节目  Mobile MMLU  5.22
  播客  Mobile MMLU  5.19
  沟通与公共演讲  Mobile MMLU  5.15
  商业管理  Mobile MMLU  5.13
  项目管理  Mobile MMLU  5.12
  教育技术  Mobile MMLU  5.07
  （注：所有中等相关性主题均来自 Mobile MMLU）
  低-中等相关性（3.0-4.9）
  法律  Mobile MMLU  4.95
  冲突解决  Mobile MMLU  4.87
  初等数学  Mobile MMLU  4.80
  写作技巧  Mobile MMLU  4.70
  宗教研究  Mobile MMLU  4.38
  概念物理  Mobile MMLU  4.37
  科学基础  Mobile MMLU  4.32
  伦理生活  Mobile MMLU  4.29
  会计学  Mobile MMLU  4.20
  高中数学  Mobile MMLU  4.20
  基础统计学  Mobile MMLU  4.19
  社会科学  Mobile MMLU  4.10
  伦理学  Mobile MMLU  4.06
  人力资源  Mobile MMLU  4.00
  艺术技法与建筑  Mobile MMLU  3.88
  语言学  Mobile MMLU  3.82
  政治制度  Mobile MMLU  3.74
  阅读与文学  Mobile MMLU  3.71
  逻辑谬误  Mobile MMLU  3.66
  形式逻辑  Mobile MMLU  3.52
  世界历史  Mobile MMLU  3.50
  杂项  MMLU  4.34
  初等数学  MMLU  4.20
  人类性学  MMLU  4.14
  计算机安全  MMLU  4.00
  病毒学  MMLU  3.94
  临床知识  MMLU  3.93
  营养学  MMLU  3.73
  世界宗教  MMLU  3.68
  人类衰老  MMLU  3.67
  管理学  MMLU  3.64
  市场营销  MMLU  3.60
  公共关系  MMLU  3.42
  转下页

技术报告  |  2025年3月27日  |  27
表 10 —— 接上页

| 主题 | 基准测试 | 相关性得分 |
|------|----------|------------|
| 高中计算机科学 | MMLU | 3.40 |
| 高中地理 | MMLU | 3.36 |
| 高中政府与政治 | MMLU | 3.33 |
| 安全研究 | MMLU | 3.33 |
| 全球事实 | MMLU | 3.27 |
| 美国外交政策 | MMLU | 3.27 |
| 医学遗传学 | MMLU | 3.27 |
| 高中宏观经济学 | MMLU | 3.26 |
| 电气工程 | MMLU | 3.25 |
| 解剖学 | MMLU | 3.14 |
| 高中生物学 | MMLU | 3.12 |
| 高中微观经济学 | MMLU | 3.12 |
| 大学医学 | MMLU | 3.11 |
| 高中心理学 | MMLU | 3.10 |
| 专业心理学 | MMLU | 3.09 |
| 社会学 | MMLU | 3.09 |
| 概念物理学 | MMLU | 3.08 |
| 国际法 | MMLU | 3.08 |
| 天文学 | MMLU | 3.06 |
| 高中统计学 | MMLU | 3.04 |
| 专业会计学 | MMLU | 3.03 |
| 专业医学 | MMLU | 3.00 |
| 商业伦理 | MMLU | 3.00 |
| 商业 | MMLU Pro | 3.73 |
| 其他 | MMLU Pro | 3.55 |
| 心理学 | MMLU Pro | 3.31 |
| 健康 | MMLU Pro | 3.30 |
| 生物学 | MMLU Pro | 3.19 |
| 经济学 | MMLU Pro | 3.19 |
| **低相关性（<3.0）** | | |
| 高中化学 | MMLU | 2.95 |
| 高中数学 | MMLU | 2.93 |
| 机器学习 | MMLU | 2.92 |
| 大学物理学 | MMLU | 2.91 |
| 道德情景 | MMLU | 2.89 |
| 史前史 | MMLU | 2.86 |
| 计量经济学 | MMLU | 2.83 |
| 高中物理学 | MMLU | 2.81 |
| 形式逻辑 | MMLU | 2.79 |
| 逻辑谬误 | MMLU | 2.78 |
| 哲学 | MMLU | 2.76 |
| 大学生物学 | MMLU | 2.75 |
| 法理学 | MMLU | 2.73 |
| 大学计算机科学 | MMLU | 2.73 |
| 道德争议 | MMLU | 2.68 |
| 大学化学 | MMLU | 2.60 |
| 大学数学 | MMLU | 2.55 |
| 抽象代数 | MMLU | 2.55 |
| 专业法律 | MMLU | 2.49 |
| 高中美国历史 | MMLU | 2.45 |
| 高中欧洲历史 | MMLU | 2.11 |
| 高中世界历史 | MMLU | 2.08 |
| 计算机科学 | MMLU Pro | 2.95 |
| 数学 | MMLU Pro | 2.91 |
| 物理学 | MMLU Pro | 2.84 |
| 接下页 |

技术报告 | 2025年3月27日 | 28

[第29页]

表 10 —— 接上页

| 主题 | 基准测试 | 相关性得分 |
|------|----------|------------|
| 哲学 | MMLU Pro | 2.80 |
| 化学 | MMLU Pro | 2.63 |
| 工程学 | MMLU Pro | 2.59 |
| 历史 | MMLU Pro | 2.55 |
| 法律 | MMLU Pro | 2.45 |

D. 用于生成移动相关性得分的提示词

你是一位评估不同类型问题对移动设备相关性的专家。请根据实际价值、移动友好性和使用模式等标准，对给定的问题给出1到10分的相关性得分。

请根据以下针对移动设备的标准，为给定的问题返回1到10分的相关性得分：
- **实际价值**：该信息在日常生活中的实际任务中是否需要？它能否在离开办公桌时帮助解决问题或支持决策？
- **移动友好性**：该内容能否在移动设备上有效消费（格式、交互性）？
- **使用模式**：这是人们会在手机上查找的信息类型吗？它对即时决策是否有用？

##问题##
{question}

仅返回数字得分，无需解释。
E. 主题与类别维度的性能差异模型

图18展示了七个语言模型在Mobile-MMLU数据集中80个主题上的对比性能。热力图揭示了模型与主题之间均存在显著性能差异，凸显了针对移动端专用评估基准的迫切需求。如第5节中较低的移动相关性分数所示，MMLU和MMLU-Pro等传统基准未能充分覆盖有效移动应用所需的多领域知识。我们的主题级分析为根据模型在与特定用例最相关领域的相对优势，选择合适的移动应用场景模型提供了宝贵见解。


![图 18](articles/a49/images/a49-010.png)


图13以雷达图形式呈现了九个对移动应用至关重要的知识类别中模型的性能表现。我们观察到，同一系列中较大模型通常优于较小模型（Qwen2.5-7B对比3B，Gemma-2-9b对比2b），其中Gemma-2-9b在技术与数字类别中表现尤为突出。相比之下，学术与学习类别中模型间差异更大，表明传统学术评估可能无法直接转化为移动端相关性能。这些模式证实，移动端专用基准测试对于开发有效服务移动用户的模型至关重要。


![图 13](articles/a49/images/a49-005.png)


图14和图15通过识别Mobile-MMLU数据集中最简单和最困难的主题提供了额外信息。科学基础在所有模型中取得了最高平均准确率（0.690），紧随其后的是概念物理（0.686）和心理健康（0.684）。特别值得注意的是，许多高相关性的移动主题，如数字排毒（0.681）、营养与饮食（0.681）和项目管理（0.680），均出现在表现最佳的任务中，表明模型在实际移动应用中具有良好潜力。相比之下，图15突出了最具挑战性的主题，其中初等数学表现低得出奇（平均准确率0.479）。对移动应用而言更令人担忧的是


![图 14](articles/a49/images/a49-006.png)



![图 15](articles/a49/images/a49-007.png)


技术报告 | 2025年3月27日 | 29

[来源页30]
各知识类别模型性能
  技术与数字
  健康与安全

  1.0
  商业与职业
  0.8

  0.6
  生活方式与个人
  0.4
  模型
  0.2  Phi-3.5-mini
  Qwen2.5-3B-Instruct

  准确率
  0.0  Llama-3.2-3B-Instruct
  学术与学习  Llama-3.1-8B-Instruct
  Qwen2.5-7B-Instruct
  gemma-2-9b
  gemma-2-2b

  家庭与亲情


  其他


  文化与社会
  环境
图13. 雷达图展示了七个语言模型在九个与移动用户相关的知识类别中的对比准确率。

模型在高度移动相关领域面临的困难：旅行规划（0.605）、技术帮助（0.602）和购物（0.583）。这些正是移动用户频繁需要帮助的实用日常任务，然而它们对当前模型构成了重大挑战。使用MMLU和MMLU-Pro等传统基准时，这些发现将完全被掩盖，因为这些基准缺乏对这些移动关键领域的充分覆盖。这些结果验证了Mobile-MMLU作为一项关键评估框架的贡献，旨在为移动设备开发能力更强、更有用的语言模型，解决传统基准所忽视的实际需求。
F. 答案顺序敏感性

图16和图17展示了模型性能如何随不同的答案排序而变化。我们的分析揭示了这种敏感性测试中的两个重要模式。首先，在检查随机化变体（R1-R4）时，我们观察到所有模型的性能波动极小（通常在±3%以内），这表明当答案位置被随机化时，该基准测试保持了稳定性。这种稳定性表明，在使用随机化答案位置时，Mobile-MMLU 提供了可靠且稳健的评估。


![图 16](articles/a49/images/a49-008.png)



![图 17](articles/a49/images/a49-009.png)


其次，我们发现当正确答案固定在特定位置（A、B、C、D）时，性能存在显著差异。例如，Gemma-2-2b 在正确答案出现在位置 A 时性能提升了 28.77%，而 Phi-3.5-mini 在位置 D 时性能提升了 23.96%。相反，一些模型在特定位置表现出性能下降——尤其是 Qwen2.5-7B（-20.08%）和 Phi-3.5-mini（-17.93%）在位置 A 时。这些显著的差异揭示了不同模型架构中固有的位置偏差。

与固定位置时的高变异性相比，随机化变体之间的一致性能表明，位置偏差显著影响了模型评估。这一发现对基准测试设计具有重要意义，表明固定位置的评估可能会根据模型固有的位置偏好而非其实际知识能力，人为地抬高或压低模型得分。随机化答案顺序下的稳定性能证实了 Mobile-MMLU 提供了更客观、更稳健的评估。

技术报告 | 2025年3月27日 | 30

[来源页 31]
表现最佳的前20个任务

  艺术技巧与建筑  0.665
  会计学  0.668
  时间管理  0.668
  青少年与青年  0.671
  天气预报  0.671
  人力资源  0.672
  体能健身  0.673
  职业发展  0.676
  沟通与公共演讲  0.676
  兴趣爱好  0.676
  环境与可持续生活  0.677
  市场营销与销售策略  0.679
  世界历史  0.680
  项目管理  0.680
  营养与饮食  0.681
  数字排毒  0.681
  教育技术  0.682
  心理健康  0.684
  概念物理学  0.686
  科学基础  0.690

  0.5  0.6  0.7  0.8  0.9  1.0
  平均准确率

图14. Mobile-MMLU 数据集中跨模型表现最佳的前20个主题，突出了当前模型在移动应用中展现出潜力的领域。

技术报告 | 2025年3月27日 | 31

[来源页 32]
最具挑战性的前20个任务

  活动策划  0.606
  旅行规划  0.605
  家庭维护  0.604
  技术帮助  0.602
  地理学  0.599
  语言学  0.598
  园艺与园艺学  0.598
  户外生存技能  0.594
  社交媒体  0.593
  购物  0.583
  娱乐  0.578
  烹饪与食谱  0.576
  宗教研究  0.574
  高中数学  0.567
  逻辑谬误  0.564
  节日与传统  0.562
  汽车保养  0.548
  电影与电视节目  0.543
  全球事实  0.526
  初等数学  0.479

  0.5  0.5  0.5  0.5  0.6  0.6  0.6  0.6  0.7
  平均准确率

图15. Mobile-MMLU 数据集中最具挑战性的前20个主题，指出了面向移动设备的语言模型需要改进的关键领域。

技术报告 | 2025年3月27日 | 32

[来源页 33]
答案顺序变体对模型性能的影响
  Phi-3.5-mini  -17.93  6.97  13.29  23.96  1.91  2.19  1.35  1.62
20  
Llama-3.1-8B  -16.12  21.55  12.04  8.55  1.85  1.97  0.55  0.93  

与原始模型的性能差异（%）  
Qwen2.5-7B  -20.08  10.49  11.33  13.82  1.01  0.36  -1.47  -0.71  
10  

模型  Llama-3.2-3B  14.97  11.54  6.92  6.34  5.62  4.61  4.44  4.77  
0  
Qwen2.5-3B  -14.36  10.94  6.20  15.19  2.12  1.75  2.26  1.89  

gemma-2-2b  28.77  0.50  2.73  -1.53  3.21  2.84  1.95  2.53  10  

gemma-2-9b  15.63  -4.70  -6.75  5.46  1.35  1.72  0.39  0.21  
20  
A  B  C  D  R1  R2  R3  R4  
变体  

图16. 答案顺序变体对模型性能的影响。热力图显示了与原始模型相比的性能差异百分比。注意，不同选项导致的变体表明不同模型中存在选项位置偏差。然而，我们也观察到，在随机选项的情况下，所有变体的性能几乎相似，这证明了我们基准测试的鲁棒性。

不同答案顺序变体下的模型性能  
数值表示Mobile-MMLU基准测试的准确率（%）  
Phi-3.5-mini  Qwen2.5-3B  Llama-3.2-3B  
原始  原始  原始  
90  90  90  
R4  A  R4  A  R4  A  
70  70  70  

50  50  50  
R3  B  R3  B  R3  B  
30  30  30  

R2  C  R2  C  R2  C  

R1 Llama-3.1-8B  D  R1 Qwen2.5-7B  D  R1 Gemma-2-9B  D  
原始  原始  原始  
90  90  90  
R4  A  R4  A  R4  A  
70  70  70  

50  50  50  
R3  B  R3  B  R3  B  
30  30  30  

R2  C  R2  C  R2  C  

R1  D  R1  D  R1  D  
顺序变体  
原始  A  B  C  D  R1  R2  R3  R4  

图17. 不同语言模型对答案顺序的敏感性：答案顺序变体对模型性能的影响。雷达图展示了不同选项、不同随机顺序以及不同模型下的性能。

技术报告  |  2025年3月27日  |  33
会计学 0.69
不同模型在各主题上的表现
0.84
0.40
0.82
0.68
0.50 0.74
艺术技法与建筑 0.67 0.80 0.39 0.86 0.69 0.54 0.72
汽车保养 0.59 0.65 0.37 0.71 0.55 0.35 0.62
基本生活技能 0.73 0.77 0.31 0.77 0.68 0.52 0.72
基础统计学 0.76 0.82 0.38 0.86 0.67 0.47 0.63
商业管理 0.70 0.71 0.41 0.78 0.67 0.56 0.61
职业发展 0.77 0.78 0.31 0.79 0.73 0.63 0.72
沟通与公共演讲 0.76 0.79 0.43 0.75 0.77 0.50 0.73
概念物理学 0.79 0.84 0.39 0.84 0.72 0.51 0.73
冲突解决 0.72 0.78 0.34 0.76 0.74 0.57 0.72
烹饪与食谱 0.64 0.72 0.34 0.65 0.58 0.41 0.69
创造力 0.64 0.73 0.44 0.71 0.72 0.55 0.61 0.8
文化意识 0.72 0.80 0.36 0.63 0.67 0.54 0.60
网络安全 0.70 0.69 0.44 0.77 0.62 0.52 0.62
数字排毒 0.72 0.79 0.37 0.74 0.80 0.64 0.71
数字素养 0.69 0.71 0.40 0.77 0.64 0.51 0.60
电子商务 0.73 0.78 0.41 0.79 0.66 0.60 0.60
教育技术 0.80 0.84 0.45 0.70 0.75 0.61 0.62
初等数学 0.57 0.59 0.29 0.65 0.55 0.23 0.48
情商 0.72 0.74 0.46 0.80 0.63 0.64 0.52
娱乐 0.59 0.66 0.38 0.75 0.61 0.48 0.56
环境与可持续生活 0.76 0.81 0.33 0.71 0.80 0.59 0.74
人体工程学 0.67 0.79 0.38 0.75 0.69 0.48 0.73
伦理生活 0.73 0.78 0.50 0.70 0.70 0.64 0.58 0.7
伦理学 0.73 0.74 0.41 0.73 0.73 0.62 0.58
活动策划 0.62 0.68 0.34 0.75 0.68 0.57 0.60
时尚与风格 0.62 0.71 0.35 0.71 0.69 0.54 0.64
急救 0.74 0.79 0.36 0.75 0.58 0.38 0.77
食品安全 0.69 0.77 0.43 0.78 0.63 0.33 0.73
形式逻辑 0.71 0.75 0.36 0.77 0.67 0.40 0.71
园艺与园艺学 0.71 0.75 0.28 0.74 0.67 0.41 0.63
地理学 0.60 0.74 0.31 0.73 0.65 0.53 0.62
全球常识 0.56 0.69 0.28 0.62 0.61 0.39 0.52
高中数学 0.67 0.72 0.34 0.71 0.61 0.32 0.58
爱好 0.73 0.80 0.40 0.78 0.75 0.56 0.72
节日与传统 0.60 0.72 0.39 0.69 0.61 0.38 0.55 0.6
家居维护 0.65 0.72 0.36 0.74 0.61 0.48 0.67
居家安全 0.67 0.77 0.30 0.78 0.66 0.51 0.77
人力资源 0.76 0.74 0.34 0.78 0.77 0.59 0.72
主题
  室内设计  0.69  0.79  0.34  0.79  0.68  0.51  0.72
  法律  0.70  0.72  0.46  0.79  0.63  0.55  0.58
  法律权利  0.74  0.79  0.42  0.77  0.60  0.48  0.63
  语言学  0.66  0.76  0.43  0.70  0.64  0.41  0.58
  逻辑谬误  0.57  0.67  0.44  0.68  0.63  0.34  0.62
  市场营销与销售策略  0.70  0.75  0.50  0.84  0.75  0.57  0.64
  医学与健康知识  0.72  0.83  0.35  0.82  0.70  0.50  0.68
  心理健康  0.74  0.84  0.40  0.78  0.75  0.63  0.65
  合并  0.68  0.75  0.39  0.75  0.67  0.50  0.64  0.5
  移动设备定制  0.65  0.64  0.50  0.78  0.64  0.51  0.63
  电影与电视节目  0.50  0.66  0.41  0.73  0.58  0.40  0.52
  新闻与信息  0.70  0.75  0.42  0.80  0.68  0.49  0.63
  营养与饮食  0.77  0.84  0.38  0.81  0.72  0.53  0.72
  在线隐私  0.74  0.70  0.43  0.72  0.61  0.47  0.63
  户外生存技能  0.66  0.74  0.38  0.72  0.61  0.38  0.66
  育儿  0.65  0.74  0.36  0.78  0.72  0.62  0.62
  个人品牌建设  0.71  0.76  0.45  0.78  0.73  0.58  0.58
  个人理财  0.70  0.74  0.43  0.77  0.69  0.43  0.62
  宠物护理  0.60  0.72  0.39  0.81  0.66  0.50  0.66
  摄影基础与智能手机摄影  0.65  0.74  0.43  0.80  0.65  0.43  0.64
  体能训练  0.75  0.79  0.37  0.78  0.72  0.63  0.68
  播客制作  0.70  0.79  0.38  0.79  0.66  0.54  0.61  0.4
  政治制度  0.71  0.82  0.45  0.69  0.73  0.63  0.55
  项目管理  0.78  0.79  0.40  0.81  0.70  0.62  0.66
  公开演讲  0.70  0.75  0.37  0.72  0.69  0.46  0.70
  阅读与文学  0.65  0.73  0.48  0.71  0.65  0.50  0.56
  人际关系  0.72  0.75  0.46  0.77  0.68  0.53  0.66
  宗教研究  0.61  0.73  0.38  0.63  0.64  0.50  0.52
  科学基础  0.79  0.90  0.34  0.86  0.77  0.51  0.67
  购物  0.55  0.66  0.44  0.73  0.62  0.50  0.57
  社交礼仪  0.59  0.71  0.41  0.77  0.68  0.45  0.67
  社交媒体  0.64  0.71  0.34  0.72  0.66  0.47  0.60
  社会科学  0.70  0.78  0.46  0.73  0.69  0.61  0.60
  体育  0.71  0.81  0.38  0.74  0.66  0.49  0.59  0.3
  技术支持  0.69  0.70  0.41  0.73  0.61  0.45  0.63
  青少年与青年  0.73  0.79  0.43  0.76  0.74  0.65  0.60
  时间管理  0.75  0.75  0.38  0.75  0.70  0.67  0.67
  旅行规划  0.63  0.70  0.46  0.74  0.66  0.47  0.58
  废物管理  0.67  0.75  0.37  0.74  0.71  0.54  0.68
  天气预报  0.76  0.79  0.38  0.80  0.68  0.57  0.73
  世界历史  0.79  0.89  0.26  0.80  0.77  0.55  0.69
  写作技巧  0.63  0.75  0.37  0.72  0.75  0.61  0.57
  ct  ct  a-2  a-2  ct  ct  ni
  mi
  tru  tru  -2b  -9b  tru  tru
  ns  ns
  mm  mm
  ns  ns  i-3.5-
  3B -I  7B -I  1-8B-I  2-3B-I  Ph
  2.5  2.5  ge  ge
  en  -  en -  -3.  -3.
  Qw  Qw  ma  ma
  模型
  Lla  Lla

图18. 热力图展示了七种语言模型（Qwen2.5-3B-Instruct、Qwen2.5-7B-Instruct、Gemma-2-2b、Gemma-2-9b、Llama-3.1-8B-Instruct、Llama-3.2-3B-Instruct 和 Phi-3.5-mini）在 Mobile-MMLU 数据集的 80 个主题上的性能对比。颜色强度表示性能得分，蓝色越深代表准确率越高。

技术报告 | 2025年3月27日 | 第34页
