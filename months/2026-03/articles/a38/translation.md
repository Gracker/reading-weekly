> 原作见[原文](https://arxiv.org/abs/2603.15946)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。本书编者借助 AI 翻译、校订并重排图文。

# 论证式人机决策

## 让 AI 智能体与我们一起推理，而非替我们推理

蓝天创想专场（Blue Sky Ideas Track）

- Stylianos Loukas Vasileiou，新墨西哥州立大学，美国新墨西哥州拉斯克鲁塞斯，stelios@nmsu.edu
- Antonio Rago，伦敦国王学院，英国伦敦，antonio.rago@kcl.ac.uk
- Francesca Toni，伦敦帝国理工学院，英国伦敦，f.toni@imperial.ac.uk
- William Yeoh，圣路易斯华盛顿大学，美国密苏里州圣路易斯，wyeoh@wustl.edu

arXiv:2603.15946v1 [cs.AI]，2026 年 3 月 16 日

## 摘要

计算论证为透明、可验证的推理提供了形式化框架，但长期依赖特定领域的信息和大量特征工程，应用因而受限。大语言模型（LLM）擅长处理非结构化文本，内部过程却不透明，推理既难评估，也难取信于人。我们主张，两个领域的融合将为一种新范式奠定基础，即论证式人机决策。

我们分析了论证框架挖掘、论证框架合成与论证推理如何协同，让智能体既能为决策提供依据，也能参与双方辩论、质疑和修订决策的过程。它们与人一起推理，而非代人推理。在事关重大的领域，要让 AI 顾及人的处境并值得信赖，计算论证与大语言模型的融合至关重要。

**关键词**　论证、人机协作

**ACM 引用格式**

Stylianos Loukas Vasileiou、Antonio Rago、Francesca Toni、William Yeoh，2026。《论证式人机决策——让 AI 智能体与我们一起推理，而非替我们推理》，蓝天创想专场。载《第 25 届自主智能体与多智能体系统国际会议论文集》（AAMAS 2026），塞浦路斯帕福斯，2026 年 5 月 25 至 29 日，IFAAMAS，共 6 页。https://doi.org/10.65109/EKAW8904

本作品采用[知识共享署名 4.0 国际许可协议](https://creativecommons.org/licenses/by/4.0/)。《第 25 届自主智能体与多智能体系统国际会议论文集》（AAMAS 2026），C. Amato、L. Dennis、V. Mascardi、J. Thangarajah 编，2026 年 5 月 25 至 29 日，塞浦路斯帕福斯。© 2026 国际自主智能体与多智能体系统基金会（www.ifaamas.org）。https://doi.org/10.65109/EKAW8904

## 1 引言

三十多年来，计算论证（CA）为有效且健全的推理提供了形式化框架。借助抽象论证 [5, 18]、结构化论证 [7] 等方法，人们可以透明、可验证地做出决策。然而，实际应用往往需要手工建立的知识库、特定领域的规则等结构化输入，因而受到限制。另一方面，大语言模型在处理和生成自然语言方面表现出了前所未有的能力 [12]。但其内部推理仍是近似的，且很大程度上不透明，输出难以核实和信赖 [8, 22, 37, 55]。

把两者结合起来，有机会让它们互补。LLM 可以通过形式化论证框架（例如语义定义清晰、论证之间相互连接的图）获得结构化推理能力。CA 则能摆脱对大量知识工程的依赖，大规模处理非结构化文本 [9]。近期已有系统展示了这种结合的威力。它们用 LLM 为可解释、可质疑的主张核验等任务构建形式化论证框架，再由形式化论证引擎评估这些框架 [21, 62]。

我们提出，CA 与 LLM 的融合催生了一种新范式，AI 智能体可以和人通过辩论共同推理。为阐明这一设想，我们先把三项核心任务分为论证挖掘、论证合成和论证推理，再考察各领域的最新进展，说明两者的结合既增强了现有能力，也创造了全新的人机协作方式。这些相互促进的进展预示着可交互、可质疑的 AI 智能体正在出现。这样的系统与人共同推理，而非代人推理。它们将标志着论证式人机决策的诞生。

## 2 论证任务分类

传统上，CA 围绕与论证框架（AF）相关的三项核心任务展开。论证挖掘从自然语言文本中提取形式化论证结构，论证合成在形式化约束下生成新论证，论证推理则通过形式化论证评估和解释各项论证。下文将逐项分析其进展，表 1 汇总了这些内容。

### 2.1 任务一　论证挖掘

论证挖掘的任务是从非结构化文本中自动识别并提取 AF [31]。在这一任务中使用 LLM，有助于弥合原始自然语言与形式推理所需结构化表示之间的差距，省去许多曾限制传统方法的手工特征和领域专用启发式规则。

![表 1 的原版排印](images/a38-001.png)

**表 1　LLM 与计算论证相互促进的任务分类**

| 任务 | 定义、改进及子任务 | 代表性工作 |
|---|---|---|
| 论证挖掘 | 自动识别并提取文本中的论证结构。LLM 免去了手工特征和结构化输入的要求。子任务为 AF 提取和内容检测。 | [10, 13, 23, 30, 32, 47, 49, 53] |
| 论证合成 | 生成新论证、前提、主张和摘要。借助 LLM，无需模板也能灵活地大规模生成。子任务为 AF 生成和 AF 摘要。 | [2, 16, 24, 28, 33, 40, 48] |
| 论证推理 | 应用计算论证做出有充分依据的决策。论证方法提供形式语义，使推理透明且可质疑。子任务为主张核验和可解释决策。 | [21, 27, 34, 41, 51, 61, 62] |

**AF 提取**　这项任务识别论证单元（如前提和主张）及其关系（如支持和攻击）。例如，给出「所提方法优于基线，因为它把推理时间缩短了 40%」，系统会识别出「把推理时间缩短了 40%」是支持「所提方法优于基线」这个主张的前提。

RoBERTa 等传统 Transformer 基线表现出色 [49]，但需要针对任务训练。LLM 把研究重心转向上下文学习，通用模型仅凭少样本提示就能捕捉复杂的论证关系 [23]。除了提示，近期研究也把提取当成文本生成任务。Cabessa 等人 [13] 微调开放权重模型，取得了当时最好的结果。ArgInstruct 框架 [53] 利用指令微调，在零样本条件下处理从未见过的任务，有效地统一了彼此割裂的提取流程。

**内容检测**　这项任务关注论证文本的特定属性，包括作者立场（如支持或反对某一观点）、推理模式（类比、因果）或语言标记。在上面的例子中，内容检测会识别出作者对该方法持肯定态度。

传统流程通常训练单任务分类器，跨体裁迁移能力往往有限。LLM 通过基于智能体和提示的方法缓解了这一限制。Lan 等人 [30] 提出的 COLA 把立场检测从静态分类改成多个智能体协作辩论，在没有标注数据的情况下取得了当时最好的表现。为增强跨体裁的稳健性，Rocha 等人 [47] 用 LLM 补入缺失的语篇标记，使隐含关系显现出来。此外，在对复杂论证模式进行分类时，较大的 LLM 已展示出很强的少样本能力，较小的 LLM 仍难胜任 [10]。

### 2.2 任务二　论证合成

论证合成涉及生成新的 AF，包括前提、主张、反驳和摘要 [15, 25, 46]。早期系统依赖模板或僵化的生成流程，灵活性有限 [19, 29, 50]。与挖掘一样，合成也得益于 LLM 的生成能力，可以根据自然语言提示灵活地创建新 AF 和摘要。

**AF 生成**　目标是创建语法正确、逻辑健全的新论证单元。这需要三种核心能力，即理解主题，把前提与主张组织成连贯的论证关系，并确保遵循定义清晰的论证模式。过去，生成论证依靠模板和领域专用流程，输出往往重复或缺乏说服力。

LLM 借助多步推理和遵循指令的能力克服这些限制。Chen 等人 [16] 在多项生成任务中取得了出色的表现，验证了这一潜力。近期架构通过智能体交互进一步改善质量。AMERICANO [28] 循环执行生成、批评和改进，确保论证有事实依据。研究者也开始解决生成内容的逻辑可靠性问题。Mouchel 等人 [40] 通过基于偏好的微调惩罚谬误推理，Gray 等人 [24] 则用基于论证模式的提示，要求模型遵循有效的法律论证模式。

**AF 摘要**　概括论证性话语需要保留核心主张和关键争议点。在篇幅很长或来源各异的语料中，早期方法难以兼顾覆盖面和重点。借助 LLM 和 OpenDebateEvidence [48] 等大规模资源，近期系统取得了更好的结果。Altemeyer 等人 [2] 把 LLM 用于 AF 摘要和评估，报告称比传统方法有大幅改善。

不过，端到端流程仍有困难。Li 等人 [33] 提出了一个多任务数据集，覆盖准备一篇议论文的完整流程，并评估了多个生成式基线。他们发现，LLM 在单个子任务上表现良好，任务串联后表现却会下降。这凸显了复杂流程中的误差传播问题。

### 2.3 任务三　论证推理

论证推理把 CA 的语义用于决策、核验和生成解释 [3, 4, 17]。论证挖掘和合成主要靠 LLM 增强，到了推理环节，两者的关系反过来。LLM 在前端把非结构化自然语言映射到形式化 AF，CA 则在后端提供透明、稳健、可验证的推理引擎。例如，LLM 提取论文的主张，形式推理引擎判断论文结论能否从所给实验结果中合乎逻辑地推出，或标出方法和结果之间的矛盾。这种混合方法能直接依据文本数据动态地做出可解释的决策，从而克服传统符号系统的脆弱性。

**主张核验**　核验者权衡相互冲突的证据，评估主张（或论证）的真实性。早期基于规则的方法缺乏适应开放领域的能力 [1, 11, 20]。如今，LLM 驱动的流程可以通过显式构建论证来核验主张。RAFTS [61] 用合成正反论证取代不透明的评分，更便于审计。CHECKWHY 基准 [51] 使系统能够用多步（因果）推理为裁决提供依据。

值得注意的是，近期工作引入了形式语义来保证逻辑一致性。Argumentative LLMs [21] 和 ArgRAG [62] 等系统用 LLM 把主张和证据映射到定量 AF，再把最终裁决交给确定性求解器。MArgE [41] 继而把这一神经符号方法扩展到多模型场景，融合不同 LLM 的论证，减轻单个模型产生幻觉的影响。

**可解释决策**　可解释性要求决策能接受检查和质疑。传统方法使用手工构建的 AF（综述见 [17, 60]），以及由此得到的其他形式的论证式解释（参见 [42]）。基于 LLM 的方法如今可以生成自然语言论证，并将其形式化为 AF，以便透明地推断。Argumentative LLMs [21] 和 ArgRAG [62] 等框架把推理呈现为可编辑的图。用户可以明确地添加、加强、削弱或移除论证，观察结果如何变化。这一能力也延伸到了专业领域。ArgMed-Agents [27] 用论证模式组织临床讨论，近期多模态系统则借助多智能体辩论，为图文分类提供明确依据 [34]。

综观这些任务，我们观察到 LLM 和 CA 相互促进。两者结合开始实现任何一方单独都做不到的事，尤其是通过自然语言交互来构建、评估和修订 AF，同时保有形式化保证。这指向我们的核心论点，即论证式人机决策正在兴起。

## 3 走向论证式人机决策

上一节梳理的各项进展正汇聚到一类 AI 智能体上。它们将超越辅助决策的角色，成为与人共同论证的伙伴。要充分实现这种人机协作，智能体需能提出和评估主张，找出并权衡证据，在人补充背景或表达偏好时调整推理。目标并非取代参与决策的人，而是让复杂推理更透明、更经得起质疑、更能适应领域规范，借此增强人的能力。下文将勾勒这类 AI 智能体可能的样貌，以及它们可能如何改变一些事关重大的领域的实践。

从现有系统走到这一愿景，需要跨越三道鸿沟。一次性生成论证要变成反复修订，解释单项决策要扩展到呈现整个推理过程，通用模型要发展成符合专业规范的系统。Argumentative LLMs [21] 和 ArgRAG [62] 等现有原型展示了可行性，但只能在受限环境中运行。下一代智能体必须能处理开放领域推理，同时保有形式化保证。

### 允许质疑的架构

这类智能体的决定性特征是可质疑性，即决策必须开放给人检查和修订。架构由三部分组成。

1. **分离生成与评估。** LLM 以结构化形式输出候选论证和关系，形式化论证求解器判断它们是否可接受。这样就能在以概率方式生成内容的同时，进行确定性推断。
2. **端到端溯源。** 每个论证节点都有指向原始文本片段的指针，便于审查幻觉或缺乏依据的主张。
3. **双向传播。** 用户修改框架，例如调整论证强度、添加攻击关系或引入新前提时，求解器会重新计算整张图的可接受性标签。

> 本书编者注（本节医学示例）：下文诊断与治疗建议属于作者的研究设想，不是本文报告的临床试验。求解器的结果依赖所输入的证据、论证关系和采用的形式语义；形式推断成立不保证证据完整或临床有效。

以医学诊断为例，初始框架可能依据论证 A₁（症状符合疾病 Y 的表现）和 A₂（药物 X 能有效治疗 Y）得出「开药 X」的结论。如果医生加入攻击 A₂ 的论证 A₃（患者存在禁忌证 Z），求解器会传播这一变化，结论可能反转为「避免使用 X，考虑替代方案」。这已经超出了解释的范畴，双方在借助形式结构共同推理。

请注意，我们的范式与传统可解释 AI（XAI）有所不同。现有 XAI 方法事后给出理由，解释一个不透明的模型做了什么 [6, 26]，或解释为什么会得出某些决策 [52, 57–59]。即便是允许用「如果……会怎样」来探查的交互式 XAI 系统，仍把模型的推理当作固定的黑箱。我们的范式与评估式 AI 框架 [38] 的思路相似¹，将推理外显为形式化 AF，让推断本身成为交互界面。换句话说，XAI 解释产物（决策），我们的方法则把过程（推理）本身作为主要成果。

> ¹ 评估式 AI 框架旨在通过向用户提供支持或反对某个决策的证据来改善人的决策，而非仅给出一项建议。

### 交互式修订

可质疑的架构让推理接受检查，交互式修订则让推理得以改进。我们设想，智能体会像文献 [44] 描述的那样反复提出方案、接受批评并作修订。这和单纯与模型「聊天」不同。双方遵循结构化的辩论协议，人给出理由和规范性约束 [56]，智能体再重新生成 AF，在满足约束的同时保持逻辑一致。

双方可以各司其职。人制定策略、设定价值公理，智能体处理把主张与证据连接起来时产生的组合复杂性。这些交互既解决眼前问题，也提供反馈数据，使智能体遵循特定领域的推理规范，例如法律上的证明标准或临床风险阈值。

### 可能的应用

要理解这种范式转变为何重要，可以看看医学和科学同行评审中以下两类风险较高的应用。

**医学。** 决策者需要在高度不确定的情况下整合临床试验、患者病史、治疗指南等不同类型的证据。当前临床决策支持系统往往像黑箱，给出建议却不让人看到推理。ArgMed-Agents [27] 指向另一条路，让 AI 智能体为临床建议构建明确的论证依据。如果再结合允许质疑的架构，建议就有了商量的余地。智能体可能因潜在的相互作用而反对一项治疗，但它可以列出论证所依据的前提，供医生根据患者的具体情况质疑。医生可能反驳说，患者的遗传特征降低了相互作用的风险，从而促使系统修订建议。

这样既能保留临床自主权，也能提供复杂的决策支持。作为论证伙伴，AI 智能体确保所有相关证据都纳入考虑，医生仍然掌握如何根据具体患者情况权衡证据的决定权。对智能体来说做到这一点并不容易。已有研究表明，在这种情境下，甚至连信息的呈现格式都会影响患者和医生对解释的理解与信任 [45]。不过，这也凸显了论证方法适合应对这一挑战，因为研究已表明，它能用不同格式给出解释，适应用户的偏好 [43]。

**科学同行评审。** 一项难题是如何在规模扩大时保持一致性。评审人面对持续增长的投稿量，必须判断证据能否支持结论，识别方法缺陷，评估贡献的重要性。这在 AI 领域尤其紧迫。所需评审人的数量无法随快速增长的投稿量同步线性增长，顶级会议已经在试用 LLM 辅助评审²。

论证式 AI 智能体可以构建详细的论证框架，把论文主张和证据联系起来，显式地对推断步骤建模并找出薄弱环节。评审人既能看到论文提出了什么主张，也能看到这些主张据称如何得到证据支持。他们可以质疑具体推断步骤，补充遗漏的考虑因素，或找出未明说的假设。长远来看，这类系统可以帮助学术共同体就各子领域怎样才算论据充分形成共识，也可以揭示逐篇阅读难以识别的系统性缺陷，例如反复依赖统计功效不足的研究。已有工作朝这一目标迈出了第一步 [54]，展示了其潜力。

> ² https://tinyurl.com/AAAI-LLM-Press-Release

### 挑战

这些应用有一个共同特点，体现了论证式人机决策的潜力。AI 智能体的优势在于规模和结构，能把海量信息整合成连贯、可修订的 AF，并生成人可能忽略的备选方案。人的优势在于规范性判断和对情境的敏感性，能设定目标，依据价值体系解读风险，识别出哪些形式上有效的结论在实践或伦理上不可接受。我们希望结合这些互补优势，在保留人自主性的同时提高决策质量。但实现这一愿景仍有几项挑战。

首先，当前基准只评估孤立任务（例如论证提取准确率），没有评估未来人机系统中典型的多轮交互。准确率等传统指标尤其可能无法反映人机团队是否比任何一方单独决策做得更好。我们需要新的评估框架来回答以下问题。

1. 系统真的节省时间吗？检查和纠正论证会不会比独立工作更费时？
2. 与人或 AI 独自决策相比，协作决策是否错误更少、依据更扎实？
3. 人能否轻松定位并改正错误？修正能否沿推理链正确传播？
4. 系统减轻了还是增加了用户的认知负担？³

> ³ 已有一些评估人机交互的工作 [14, 35, 36]，但如何将其用于可质疑的论证系统，仍是一项重大的开放挑战。

防止信任流失也是一项重要挑战。AI 智能体必须传达论证的不确定性和强度，同时避免引起过度依赖或不必要的怀疑。例如，人需要知道 AI 生成的论证何时有强证据支撑、何时只是猜测，多个模型何时意见不一，以及哪些结论对前提变化等因素最敏感。

我们需要明确定义角色和对话协议，包括谁发起对话和论证、如何解决分歧、何时结束对话，同时保证实际可行 [39]。理想情况下，智能体应及时高效地生成论证，不应消耗过多算力以至于部署成本难以承受，还应在处理法律或医疗等敏感数据时提供隐私保障。此外，智能体必须遵守领域规范，包括相应司法辖区的法律推理规则、医疗临床指南，或同行评审的方法学标准。缺乏适当的治理机制，AI 智能体就可能生成行文看似妥当、实质上却违反领域要求的论证。

尽管存在这些挑战，上述发展方向仍令我们振奋。近期工作表明，所需的技术条件正逐渐具备。接下来要做的，是把论证从一种形式化表示或一组自然语言处理任务，进一步发展成人机协作的设计范式。系统输出一项决策，真正的成果则是支撑这项决策、说明其适用条件，并在审查中必要时改变决策的论证过程。

## 4 结论

我们讨论了论证框架挖掘、合成与论证推理的进展。这些进展彼此关联，共同形成了支持论证式人机决策这一新范式的能力。

接下来需要多个群体共同参与。AI 研究者必须开发支持质疑推理和交互式修订的架构。人机交互研究者必须设计界面，让人能理解和操作复杂的论证。科学家、医生等领域专家必须协助界定本领域怎样的论证实践才算良好。伦理学家和政策制定者必须建立治理框架，确保系统尊重人的价值观和专业规范。

我们再次强调，目标是增强人的判断力，而非把人的判断自动化。我们希望创建能放大人的专长而非取代人的 AI 智能体。如果成功，论证式人机决策有望改变我们处理复杂问题的方式，把 AI 智能体的处理能力和一致性同人的价值观及对情境的理解结合起来。由此做出的决策将会更准确、更透明、更有理据，也更符合人的需求。

## 致谢

本研究获得美国国家科学基金会（项目编号 #2232055）及欧洲研究理事会（ERC）在欧盟「地平线 2020」研究与创新计划下（资助协议编号 #101020934）的部分支持。论文中的观点和结论属于作者，不一定反映资助组织、机构或政府的官方政策或立场。

## 参考文献

[1] Naser Ahmadi, Joohyung Lee, Paolo Papotti, and Mohammed Saeed. 2019. Explainable Fact Checking with Probabilistic Answer Set Programming. In Proceedings of the 2019 Truth and Trust Online Conference (TTO).

[2] Moritz Altemeyer, Steffen Eger, Johannes Daxenberger, Yanran Chen, Tim Altendorf, Philipp Cimiano, and Benjamin Schiller. 2025. Argument Summarization and its Evaluation in the Era of Large Language Models. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, (EMNLP). 35490–35511.

[3] Leila Amgoud. 2009. Argumentation for decision making. In Argumentation in Artificial Intelligence. Springer, 301–320.

[4] Katie Atkinson, Pietro Baroni, Massimiliano Giacomin, Anthony Hunter, Henry Prakken, Chris Reed, Guillermo Simari, Matthias Thimm, and Serena Villata. 2017. Towards artificial argumentation. AI Magazine 38, 3 (2017), 25–36.

[5] Pietro Baroni, Antonio Rago, and Francesca Toni. 2018. How Many Properties Do We Need for Gradual Argumentation?. In Proceedings of the AAAI Conference on Artificial Intelligence (AAAI). 1736–1743.

[6] Vaishak Belle and Ioannis Papantonis. 2021. Principles and practice of explainable machine learning. Frontiers in Big Data 4 (2021), 688969.

[7] Philippe Besnard and Anthony Hunter. 2014. Constructing Argument Graphs with Deductive Arguments: A Tutorial. Argument & Computation 5, 1 (2014), 5–30.

[8] Henrike Beyer and Chris Reed. 2025. Lexical Recall or Logical Reasoning: Probing the Limits of Reasoning Abilities in Large Language Models. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL). 13532– 13557.

[9] Elfia Bezou-Vrakatseli, Oana Cocarascu, and Sanjay Modgil. 2024. Towards Dialogues for Joint Human-AI Reasoning and Value Alignment. arXiv preprint arXiv:2405.18073 (2024).

[10] Elfia Bezou-Vrakatseli, Oana Cocarascu, and Sanjay Modgil. 2025. Can Large Language Models Understand Argument Schemes?. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL). 13666–13681.

[11] Nouf Bindris, N. Cristianini, and J. Lawry. 2020. Claim Consistency Checking Using Soft Logic. Machine Learning and Knowledge Extraction 2 (2020), 147–171.

[12] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini Agarwal, Ariel Herbert-Voss, Gretchen Krueger, Tom Henighan, Rewon Child, Aditya Ramesh, Daniel Ziegler, Jeffrey Wu, Clemens Winter, Chris Hesse, Mark Chen, Eric Sigler, Mateusz Litwin, Scott Gray, Benjamin Chess, Jack Clark, Christopher Berner, Sam McCandlish, Alec Radford, Ilya Sutskever, and Dario Amodei. 2020. Language Models are Few-Shot Learners. In Proceedings of the Conference on Neural Information Processing Systems (NeurIPS). 1877–1901.

[13] Jérémie Cabessa, Hugo Hernault, and Umer Mushtaq. 2025. Argument Mining with Fine-Tuned Large Language Models. In Proceedings of the International Conference on Computational Linguistics (COLING). 6624–6635.

[14] Federico Cabitza, Caterina Fregosi, and Lucia Vicente. 2025. Too Sure for Trust. The Paradoxical Effect of Calibrated Confidence in Case of Uncalibrated Trust in Hybrid Decision Making. In Proceedings of the World Conference on Explainable Artificial Intelligence (XAI). 233–254.

[15] Giuseppe Carenini and Johanna D Moore. 2006. Generating and evaluating evaluative arguments. Artificial Intelligence 170, 11 (2006), 925–952.

[16] Guizhen Chen, Liying Cheng, Anh Tuan Luu, and Lidong Bing. 2024. Exploring the Potential of Large Language Models in Computational Argumentation. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL). 2309–2330.

[17] Kristijonas Cyras, Antonio Rago, Emanuele Albini, Pietro Baroni, and Francesca Toni. 2021. Argumentative XAI: A Survey. In Proceedings of the International Joint Conference on Artificial Intelligence (IJCAI). 4392–4399.

[18] Phan Minh Dung. 1995. On the acceptability of arguments and its fundamental role in nonmonotonic reasoning, logic programming and n-person games. Artificial Intelligence 77, 2 (1995), 321–357.

[19] Roxanne El Baff, Henning Wachsmuth, Khalid Al Khatib, Manfred Stede, and Benno Stein. 2019. Computational argumentation synthesis as a language modeling task. In Proceedings of the International Conference on Natural Language Generation. 54–64.

[20] Alex Estes, Nikhita Vedula, Marcus D. Collins, Matt Cecil, and Oleg Rokhlenko. 2022. Fact Checking Machine Generated Text with Dependency Trees. In Proceedings of the Conference on Empirical Methods in Natural Language Processing (EMNLP).

[21] Gabriel Freedman, Adam Dejl, Deniz Gorur, Xiang Yin, Antonio Rago, and Francesca Toni. 2025. Argumentative large language models for explainable and contestable decision-making. In Proceedings of the AAAI Conference on Artificial Intelligence (AAAI).

[22] Debela Gemechu, Ramon Ruiz-Dolz, Henrike Beyer, and Chris Reed. 2025. Natural Language Reasoning in Large Language Models: Analysis and Evaluation. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL). 3717–3741.

[23] Deniz Gorur, Antonio Rago, and Francesca Toni. 2025. Can Large Language Models Perform Relation-based Argument Mining?. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL).

[24] Morgan Gray, Li Zhang, and Kevin D Ashley. 2025. Generating case-based legal arguments with LLMs. In Proceedings of the Symposium on Computer Science and Law. 160–168.

[25] Nancy Green, Rachael Dwight, Kanyamas Navoraphan, and Brian Stadler. 2011. Natural language generation of biomedical argumentation for lay audiences. Argument & Computation 2, 1 (2011), 23–50.

[26] Riccardo Guidotti, Anna Monreale, Salvatore Ruggieri, Franco Turini, Fosca Giannotti, and Dino Pedreschi. 2018. A survey of methods for explaining black box models. ACM computing surveys (CSUR) 51, 5 (2018), 1–42.

[27] Shengxin Hong, Liang Xiao, Xin Zhang, and Jianxia Chen. 2024. ArgMed-Agents: explainable clinical decision reasoning with LLM disscusion via argumentation schemes. In Proceedings of the IEEE International Conference on Bioinformatics and Biomedicine (BIBM). 5486–5493.

[28] Zhe Hu, Hou Pong Chan, and Yu Yin. 2024. AMERICANO: Argument Generation with Discourse-driven Decomposition and Agent Interaction. In Proceedings of the International Natural Language Generation Conference (INLG).

[29] Xinyu Hua, Zhe Hu, and Lu Wang. 2019. Argument Generation with Retrieval, Planning, and Realization. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL). 2661–2672.

[30] Xiaochong Lan, Chen Gao, Depeng Jin, and Yong Li. 2024. Stance detection with collaborative role-infused llm-based agents. In Proceedings of the International AAAI Conference on Web and Social Media (ICWSM). 891–903.

[31] John Lawrence and Chris Reed. 2020. Argument mining: A survey. Computational Linguistics 45, 4 (2020), 765–818.

[32] Hao Li, Viktor Schlegel, Yizheng Sun, Riza Batista-Navarro, and Goran Nenadic. 2025. Large Language Models in Argument Mining: A Survey. arXiv preprint arXiv:2506.16383 (2025).

[33] Hao Li, Yuping Wu, Viktor Schlegel, R. Batista-Navarro, Tharindu Madusanka, Iqra Zahid, Jiayan Zeng, Xiaochi Wang, Xinran He, Yizhi Li, and Goran Nenadic. 2024. Which Side Are You On? A Multi-task Dataset for End-to-End Argument Summarisation and Evaluation. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL).

[34] Hongzhan Lin, Ziyang Luo, Wei Gao, Jing Ma, Bo Wang, and Ruichao Yang. 2024. Towards explainable harmful meme detection through multimodal debate between large language models. In Proceedings of the ACM Web Conference (WWW). 2359–2370.

[35] Shuai Ma, Qiaoyi Chen, Xinru Wang, Chengbo Zheng, Zhenhui Peng, Ming Yin, and Xiaojuan Ma. 2025. Towards human-ai deliberation: Design and evaluation of llm-empowered deliberative ai for ai-assisted decision-making. In Proceedings of the Conference on Human Factors in Computing Systems (CHI). 1–23.

[36] Shuai Ma, Xinru Wang, Ying Lei, Chuhan Shi, Ming Yin, and Xiaojuan Ma. 2024. “Are you really sure?” Understanding the effects of human self-confidence calibration in AI-assisted decision making. In Proceedings of the Conference on Human Factors in Computing Systems (CHI). 1–20.

[37] R. Thomas McCoy, Shunyu Yao, Dan Friedman, Mathew D. Hardy, and Thomas L. Griffiths. 2024. Embers of autoregression show how large language models are shaped by the problem they are trained to solve. Proceedings of the National Academy of Sciences 121, 41 (2024), e2322420121.

[38] Tim Miller. 2023. Explainable AI is dead, long live explainable AI! Hypothesis-driven decision support using evaluative AI. In Proceedings of the ACM Conference on Fairness, Accountability, and Transparency (FAccT). 333–342.

[39] Sanjay Modgil. 2017. Dialogical Scaffolding for Human and Artificial Agent Reasoning. In Proceedings of the 5th International Workshop on Artificial Intelligence and Cognition, (AIC). 58–71.

[40] Luca Mouchel, Debjit Paul, Shaobo Cui, Robert West, Antoine Bosselut, and Boi Faltings. 2025. A Logical Fallacy-Informed Framework for Argument Generation. In Proceedings of the Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics (NAACL). 7296–7314.

[41] Ming Pok Ng, Junqi Jiang, Gabriel Freedman, Antonio Rago, and Francesca Toni. 2025. MArgE: Meshing Argumentative Evidence from Multiple Large Language Models for Justifiable Claim Verification. arXiv preprint arXiv:2508.02584 (2025).

[42] Antonio Rago. 2024. A Little of That Human Touch: Achieving Human-Centric Explainable AI via Argumentation. In Proceedings of the International Joint Conference on Artificial Intelligence (IJCAI). 8565–8570.

[43] Antonio Rago, Oana Cocarascu, Christos Bechlivanidis, David A. Lagnado, and Francesca Toni. 2021. Argumentative explanations for interactive recommendations. Artificial Intelligence 296 (2021), 103506.

[44] Antonio Rago, Hengzhi Li, and Francesca Toni. 2023. Interactive Explanations by Conflict Resolution via Argumentative Exchanges. In Proceedings of the International Conference on Principles of Knowledge Representation and Reasoning (KR). 582–592.

[45] Antonio Rago, Bence Pálfi, Purin Sukpanichnant, Kavyesh Vivek, Hannibal Nabli, Olga Kostopoulou, James Kinross, and Francesca Toni. 2025. Exploring the Effect of Explanation Content and Format on User Comprehension and Trust in Healthcare. In 28th European Conference on Artificial Intelligence (ECAI) Including 14th Conference on Prestigious Applications of Intelligent Systems (PAIS). 5400–5407.

[46] Chris Reed and Derek Long. 1998. Generating the structure of argument. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL). 1091–1097.

[47] Gil Rocha, Henrique Lopes Cardoso, Jonas Belouadi, and Steffen Eger. 2024. Cross-genre argument mining: Can language models automatically fill in missing discourse markers? Argument & Computation (2024), 1–41.

[48] Allen Roush, Yusuf Shabazz, Arvind Balaji, Peter Zhang, Stefano Mezza, Markus Zhang, Sanjay Basu, Sriram Vishwanath, and Ravid Shwartz-Ziv. 2024. Opendebateevidence: A massive-scale argument mining and summarization dataset. In Proceedings of the Conference on Neural Information Processing Systems (NeurIPS). 34270–34293.

[49] Ramon Ruiz-Dolz, Jose Alemany, Stella M Heras Barberá, and Ana García-Fornes. 2021. Transformer-based models for automatic identification of argument relations: A cross-domain evaluation. IEEE Intelligent Systems 36, 6 (2021), 62–70.

[50] Misa Sato, Kohsuke Yanai, Toshinori Miyoshi, Toshihiko Yanase, Makoto Iwayama, Qinghua Sun, and Yoshiki Niwa. 2015. End-to-end argument generation system in debating. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL) - System Demonstrations. 109–114.

[51] Jiasheng Si, Yibo Zhao, Yingjie Zhu, Haiyang Zhu, Wenpeng Lu, and Deyu Zhou. 2024. CHECKWHY: Causal Fact Verification via Argument Structure. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL). 15636–15659.

[52] Sarath Sreedharan, Tathagata Chakraborti, and Subbarao Kambhampati. 2021. Foundations of explanations as model reconciliation. Artificial Intelligence 301 (2021), 103558.

[53] Maja Stahl, Timon Ziegenbein, Joonsuk Park, and Henning Wachsmuth. 2025. ArgInstruct: Specialized Instruction Fine-Tuning for Computational Argumentation. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL).

[54] Purin Sukpanichnant, Anna Rapberger, and Francesca Toni. 2024. PeerArg: Argumentative Peer Review with LLMs. arXiv preprint arXiv:2409.16813 (2024).

[55] Karthik Valmeekam, Matthew Marquez, Sarath Sreedharan, and Subbarao Kambhampati. 2023. On the planning abilities of large language models-a critical investigation. In Proceedings of the Conference on Neural Information Processing Systems (NeurIPS). 75993–76005.

[56] Stylianos Loukas Vasileiou, Ashwin Kumar, William Yeoh, Tran Cao Son, and Francesca Toni. 2024. Dialectical Reconciliation via Structured Argumentative Dialogues. In International Conference on Principles of Knowledge Representation and Reasoning (KR). 777–787.

[57] Stylianos Loukas Vasileiou, Alessandro Previti, and William Yeoh. 2021. On exploiting hitting sets for model reconciliation. In Proceedings of the AAAI Conference on Artificial Intelligence (AAAI). 6514–6521.

[58] Stylianos Loukas Vasileiou, William Yeoh, Alessandro Previti, and Tran Cao Son. 2025. On generating monolithic and model reconciling explanations in probabilistic scenarios. Journal of Artificial Intelligence Research 84 (2025).

[59] Stylianos Loukas Vasileiou, William Yeoh, Tran Cao Son, Ashwin Kumar, Michael Cashmore, and Daniele Magazzeni. 2022. A Logic-Based Explanation Generation Framework for Classical and Hybrid Planning Problems. Journal of Artificial Intelligence Research 73 (2022), 1473–1534.

[60] Alexandros Vassiliades, Nick Bassiliades, and Theodore Patkos. 2021. Argumentation and Explainable Artificial Intelligence: A Survey. Knowledge Engineering Review 36 (2021), e5.

[61] Zhenrui Yue, Huimin Zeng, Lanyu Shang, Yifan Liu, Yang Zhang, and Dong Wang. 2024. Retrieval Augmented Fact Verification by Synthesizing Contrastive Arguments. In Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL). 10331–10343.

[62] Yuqicheng Zhu, Nico Potyka, Daniel Hernández, Yuan He, Zifeng Ding, Bo Xiong, Dongzhuoran Zhou, Evgeny Kharlamov, and Steffen Staab. 2025. ArgRAG: Explainable retrieval augmented generation using quantitative bipolar argumentation. In Proceedings of the Internation Conference on Neurosymbolic Learning and Reasoning (NeSy).
