
[Source page 1]

## 逐层 LoRA 微调:相似性度量方法

基思·安藤·小川 1 布鲁诺·洛佩斯·山本 1 卢卡斯·劳顿·德·阿尔坎塔拉 1 卢卡斯·佩利塞尔 2 罗西梅 雷·佩雷拉·科斯塔 2 埃德森·博利斯 2 安娜·海伦娜·雷利·科斯塔 1 阿图尔·乔丹 1

## 抽象的

在网络规模数据集上预训练大型语言模型(L LM)成为推进通用人工智能的基础。相比之 下,增强他们对下游任务的预测性能通常需 要通过微调来调整他们的知识。参数高效的 微调技术,例如低秩适应(LoRA),旨在通 过冻结预训练模型并更新较少数量的参数来 降低此过程的计算成本。与完全微调相比, 这些方法可将可训练参数数量减少 99% 以上 ,具体取决于配置。不幸的是,随着法学硕 士规模的不断扩大,这种减少可能是不够的 。在这项工作中,我们通过系统地选择几个 层来使用 LoRA 或其变体进行微调来解决之 前的问题。我们认为并非所有层都对模型适 应做出同样的贡献。利用这一点,我们通过 测量它们对内部表示变化的贡献来确定最相 关的层进行微调。我们的方法与现有的低秩 适应技术正交并且易于兼容。我们将基于 Lo RA 的技术中的可训练参数减少了 50%,同时 保持了不同模型和任务的预测性能。具体来 说,在仅编码器架构上,可训练参数的减少 导致 GLUE 基准的预测性能下降可以忽略不 计。在仅解码器架构上,我们在数学问题解 决能力和编码任务的预测性能方面实现了小 幅下降甚至改进。最后,这种有效性扩展到 多模态模型,我们还观察到与所有层中 LoRA 模块的微调相关的竞争结果。代码可在 GitHu b 上获取

1Escola Polit ́ecnica, Universidade de S ̃ao Paulo, S ̃ao Paulo, Brazil 2Instituto de Ciˆencia e Tecnologia Ita ́u (ICTi), S ̃ao Paulo, Brazil.

## 一、简介

预训练的大型语言模型(LLM)在自然语言处理方面 表现出卓越的性能,现在在解决复杂推理任务方面形 成了新的进步浪潮(Bengio & et al., 2025;Maslej, 202 5)。然而,这种有效性伴随着法学硕士的训练和微调 阶段的大量计算成本。例如,具有 65B 参数的 LLaMA 的常规 16 位微调需要超过 780GB 的 GPU 内存(Dett mers 等人,2023)。由于学术界和小型研究中心缺乏 开发大型和高容量模型的资源,此类计算和基础设施 需求推动行业引领前沿人工智能研究的最重大进展( Maslej,2025;Morrison 等,2025)。

为了解决前面的问题,参数高效微调(PEFT)方法作 为替代方案出现,以在资源匮乏的环境中进行微调(D ing et al., 2023)。这些技术通过冻结大部分参数并保 留或引入少量参数来优化,从而减少了可训练参数的 数量(Ding 等人,2023)。特别是,低秩适应(LoRA )因其在微调时的简单性和有效性以及没有额外的推 理延迟而受到关注(Hu et al., 2022)。基于模型适应 过程中权重变化具有低内在秩的假设,LoRA 通过冻结 模型的原始权重并适应低秩分解矩阵来运行,从而导 致可调整参数的大幅减少(Hu et al., 2022)。形式上 ,LoRA 不是像完全微调那样优化整个预训练权重矩阵 W0 ∈Rd×k,而是采用两个矩阵 B ∈Rd×r 和 A ∈Rr×k,其中 r ≪ min(d, k)。他们的产品是更新 ∆W ∈Rd×k,进一步按 α r 缩放并添加到 W0 以生成微 调矩阵 W ∈Rd×k,如下所示:

W = W0 + ∆W = W0 + α r BA. (1)

尽管显着减少了可调节参数的数量,但剩余的参数仍 然会造成令人望而却步的计算负担。不管现有的挑战 如何,LoRA 及其大多数变体都在矩阵级别解决问题, 重点关注初始化策略等方面。

1

a rX

iv

## .L G

[Source page 2]

**图 1. 使用和不使用我们的方法的 LoRA 之间的权衡。我们在 MetaMathQA 上微调 LLaMA 2-7B、Mistral-7B 和 Gemma-7B, 并在 GSM8K 上进行评估。值得注意的是,与使用 LoRA 模块微调所有层(标准做法)相比,我们的方法减少了可训练参数 的数量,同时保留了预测性能(在本例中提高了准确性)。我们在不同的架构(包括多模式模型)中观察到相同的行为。**

![图 1](articles/a71/images/a71-001.png)

gies (Meng et al., 2025) 和分解格式 (Zhang et al., 2023) ,而最近的方法则探索高秩更新 (Huang et al., 2025)。 尽管更高级别的选择有可能进一步降低计算成本,但 它们通常不属于这些方法的一部分。特别是,确定要 微调的变压器层的选择是与这些方法正交的有前途的 方法。除非另有说明,在本工作中,微调指的是 LoRA 微调。在这个方向上,最近的文献表明,层次对内部 表征变化的贡献是不平等的。更具体地说,Skean 等人 。 2025 驳斥了最终层表示对于下游任务最有用的普遍 假设,这意味着一些低层和中深度层在各种任务中发 挥着至关重要的作用。金等人。 2025建议LLM在不同 层中处理不同复杂度的任务,由此得出层的贡献是特 定于任务的。这种情况自然会产生一个问题: Is it possible to systemat-ically choose the most important layers for a specific task adaptation?

为了回答这个问题,我们提出了一种简单但有效的方 法,该方法探索内部表示之间的相似性,以识别特定 任务模型中最重要的转换器层。通过测量整个变压器 层的重要性,我们的技术与类似 LoRA 的方法正交, 从而能够轻松集成,进一步提高计算效率。图 1 描述 了这种效率提升:我们在使用一半 LoRA 模块(标准 做法)的情况下获得了与微调结果相当的结果。

研究陈述和贡献。总的来说,我们的工作有以下研究 陈述。 Given a LLM

and a task, we can effectively choose a subset of trans-former layers to fine-tune by measuring their participation in changes on internal representations. We quantify this relevance to the task by assessing the similarity between the input and output representations of a layer. The greater the contribution of a layer to the representation, the lower the similarity between its inputs and outputs. This subset comprises a configuration that, when fine-tuned, leads to an effective predictive ability while notably reducing the number of trainable parameters.

在我们的贡献中,我们强调以下内容。我们引入了一 种新颖的系统方法来选择转换器层进行微调,该方法 依赖于层对内部表示变化的贡献。从实践的角度来看 ,我们为计算效率的进步做出了贡献,涉及大语言和 多模态模型的微调。我们的技术具有层级粒度,可以 进一步减少受限场景中可训练参数的数量。从理论角 度来看,我们的结果不仅表明某些层对特定任务的微 调过程更具影响力,而且相似性度量是找到它们的充 分工具,优于简单的策略和现有方法。

大量的实验证实了我们的陈述和贡献。具体来说,对 于仅编码器模型,与使用 LoRA 微调所有层相比,我 们将主干可训练参数减少了 50%,预测性能在 GLUE 基准的平均得分中最大下降了 2.5 个百分点。此外,在 仅解码器模型上,我们获得了相同的减少,但大多数 任务的预测性能都有所提高

2

[Source page 3]

## Layer-wise LoRA fine-tuning: a similarity metric approach

LLaMA 2-7B 和 Mistral-7B-v0.1,以及 Gemma-7B 的小 幅下降。图 1 说明了这些结果,并强调了即使参数数 量减半也具有竞争性的预测性能。最后,对于这个计 算预算,我们在多模态模型 LLaVA-1.5-7B 中观察到类 似的结果。

## 2.相关工作

LoRA 及其变体。随着法学硕士规模的不断扩大,PEF T 技术成为一种有前景的解决方案,可提高微调过程 中的性能参数比(Ding 等人,2023)。该研究领域最 近的工作集中在基于 LoRA 的方法上,因为 LoRA 利 用了一种简单但有效的方法:引入低秩矩阵分解来适 应可训练参数少得多的大型模型。 (胡等人,2022) 。 AdaLoRA 扩展了 LoRA,采用类似 SVD 的分解, 并根据重要性得分在矩阵之间动态分配参数预算(Zha ng 等人,2023)。从不同的角度来看,PiSSA 保留了 LoRA 的低秩分解结构,但用预训练矩阵 (W0) 的主奇 异值和向量对其进行初始化 (Meng et al., 2025)。

通常,LoRA 及其大多数变体将调整矩阵的秩限制为 r 超参数,从而限制了其表示表达能力。另一方面,HiR A 通过使用 Hadamard 产品来构建其调整来保证高等级 更新(Huang 等人,2025)。与这些和其他基于 LoRA 的方法相比,我们的方法在正交方向上运行,通过选 择一组变压器层通过计算高效的过程进行微调,提供 了进一步降低计算成本的额外选项。我们的方法在开 始微调阶段之前起作用,并依赖于推理,避免昂贵的 额外训练步骤或任何干扰微调延迟的操作。我们确认 ,我们的技术不仅适用于 LoRA,而且适用于其现代变 体,例如 PiSSA(Meng 等人,2025)。

内部表示和相似性度量。内部表示分析是更好地理解 深度学习模型的流行范例(Jin 等人,2025;Skean 等 人,2025)。具体来说,表示相似性度量成为探索复 杂现象的强大工具(Klabunde 等人,2025;Kornblith 等人,2019)。作为一个具体的例子,Jiang 等人。 20 25 通过探索 saturation of events 现象,使用相似性度量 来改善推理延迟,其中模型预测完全在特定层构建, 并在后续转换中保持不变。在模型压缩的背景下,Pon s 等人。 2024采用相似性度量作为层修剪过程中层重 要性的估计。我们不是在促进架构变革,而是在

在工作中,我们采用相似性度量作为选择要微调的层 的重要度量。我们的方法通过评估输入和输出表示之 间的差异来量化变压器层与内部表示变化的相关性。 我们选择具有高度不相似性的层进行微调,因为我们 将其与对内部表示的影响联系起来,见图2。

图层选择。在视觉领域,Lee 等人。 2023 年引入术语 surgical fine-tuning:仅微调一小部分连续子集的实践 。此外,他们提出了一种基于梯度的度量来为层块分 配重要性值。 Lodha 等人将这一想法应用于自然语言 处理。 2023 年建立费舍尔信息矩阵(FIM)评分作为 参数重要性的衡量标准,并评估其在仅编码器模型上 的有效性。我们的工作还解决了要微调的层的选择, 但是,我们通过内部表示的角度来解决问题。尽管我 们的技术与以前的方法具有相同的属性,但从特定于 任务的意义上来说,我们通过提出一种新颖的视角、 专注于与其他 PEFT 方法的交互并研究其在现代架构 上的有效性来为该领域做出贡献。此外,与 FIM 方法 相比,我们的方法不仅表现出更好的预测性能,而且 还利用了计算成本更低的过程,因为它依赖于推理而 不是昂贵的训练步骤。

## 3. 准备工作和建议的方法

问题陈述。最近的文献表明,虽然一些转换器层在表 示的构建中发挥着至关重要的作用,但其他层对于特 定模型和数据可能不太重要(Jiang 等人,2025;Jin 等人,2025;Skean 等人,2025)。这一证据表明,仅 针对特定任务微调最重要的层可以进一步提高现有 PE FT 方法的参数效率。基于这个想法,我们提出以下问 题:how to select a subset of transformer layers to finetune that matches the predictive performance of fine-tuning all layers? 这里,术语“层”指的是整个转换器 块,由归一化、跳跃连接、注意力模块和多层感知器 模块组成。

定义。令 F 为由 M 变换层组成的预训练大型语言模型 ,写为 L1, L2, . . . , LM ,其中嵌入输出依次从 L1 转换 为 LM 。将 D = {(xj, yj)}t j=1 定义为我们要微调 F 的 t 样本的下游数据集。对于每一层Li,我们定义一 个内部表示Ri作为跨输入xj的Li输出中特定位置的令 牌表示集合。类似地,我们将R0定义为嵌入层输出

3

[Source page 4]

## Layer-wise LoRA fine-tuning: a similarity metric approach

表示。

给定 F 和 D,我们的层重要性度量使用 R0, . . . , RM 为每个 Li 分配一个值。根据这个重要性,我们可以选 择最重要的 N 个,其中 N 是一个参数,使我们能够控 制计算成本。在我们的工作中,我们探索了中心核对 齐(CKA)相似性度量来衡量层的重要性。根据 Korn blith 等人的说法。 2019 年,CKA 是希尔伯特-施密特 独立准则 (HSIC) (Gretton et al., 2005) 的标准化版本, 它确保了相似性度量所需的属性。为了符号简单起见 ,假设 w 和 z 作为两个表示 Ri 和 Rj。具体来说,比 较w和z,令Kij = k(zi, zj)和Qij = q(wi, wj),其中k 和q是两个内核,p是内部表示的样本数,H是中心矩 阵Hp = Ip − 1 p11T。 HSIC 的经验估计量为:

HSIC(K, Q) = 1 (p −1)2 tr(KHQH). (2)

根据公式 2,Kornblith 等人。 2019 年 CKA 的估算如 下:

CKA(K, Q) = HSIC(K, Q) p HSIC(K, K)HSIC(Q, Q) . (3)

提议的方法。基于之前的定义,我们的技术进行如下 。最初,我们从每个转换器层的输出和嵌入层输出中 提取内部表示。根据 Klabunde 等人的说法。到 2025 年,LLM 层输出中最具代表性的令牌表示是仅编码器 架构上的 <CLS> 令牌和自回归架构(仅解码器)上 的最后一个令牌。由于仅编码器模型的最终分类器使 用 <CLS> 标记,而仅解码器模型使用最后一个标记 来定义推理的预测,因此作者认为这些标记应该包含 所有相关信息。因此,我们使用它们的表示作为层输 出表示。

随后,我们使用这些表示为每个层 Li 分配重要性值 ILi ∈ [0, 1]。我们将层重要性度量定义为 1 减去 Ri−1 和 Ri 的相似性(相异性)(使用 CKA 测量):

ILi = 1 −CKA(Ri−1, Ri). (4)

重要的是,鉴于 Li 是 Ri−1 和 Ri 之间的唯一结构,因 此可以直观地将 Ri 中的变化(通过其不同性进行量化 )归因于 Li。我们假设输入和输出表示之间差异最大 的层对内部表示的变化影响最大。因此,它是一个有 希望进行微调的候选者。基于之前的想法,

**图 2.我们的方法概述。我们仅微调输入和输出表示之间相似 度最低的层子集(红色部分)。**

![图 2](articles/a71/images/a71-002.png)

我们通过选择差异性最高的顶部 N 层来选择 N 层进行 微调。使用这个子集,我们可以降低任何类似 LoRA 的方法的计算成本,例如 PiSSA(Meng 等人,2025) ,同时将预测能力下降降至最低。大量的实验支持我 们的想法,表明用 CKA 构建的重要性度量适合选择变 压器层的良好子集进行微调。

## 4. 实验

实验设置。我们与 RoBERTabase (Liu 等人,2019) 和 D eBERTa-v3base (He 等人,2021) 对仅编码器的 Transfor mer 架构进行了实验。在仅解码器的变压器架构上, 我们使用 LLaMA 2-7B (Touvron et al., 2023)、Mistral-7 B-v0.1 (Jiang et al., 2023) 和 Gemma-7B (Team et al., 202 4)。在多模态背景下,我们在 LLaVA-1.5-7B 上评估我 们的方法(Liu 等人,2024a)。我们对法学硕士的评 估任务包括自然语言理解(NLU)和生成(NLG)。 为了确保与以前的工作进行公平比较,我们遵循 Hu 等 人的设置。 2022 年和张等人。 2023 年,RoBERTabase 和 DeBERTa-v3base 分别在 NLU 上实现。因此,我们 将两个模型的 LoRA 等级设置为 8,将 alpha 设置为 16 。在NLG上,我们采用Meng等人的设置。 LLaMA 2-7 B、Mistral-7B-v0.1 和 Gemma-7B 将于 2025 年推出。 因此,我们将这些模型的 LoRA 等级和 alpha 设置为 1 28。对于多模态模型 LLaVA-1.5-7B,我们采用作者设 置来微调科学问题回答。我们还将多模式模型的 LoRA 等级和 alpha 设置为 128。

对 NLU 进行评估。对于 NLU,我们在 GLUE 基准上 使用 RoBERTabase 和 DeBERTa-v3base 评估我们的方法 (Wang 等人,2019)。对于这两个模型,我们选择六 层(构成架构的层的一半)来

4

[Source page 5]

## Layer-wise LoRA fine-tuning: a similarity metric approach

使用 LoRA 进行微调。特别是,我们避免考虑仅编码 器模型的第一层,请参阅附录了解更多详细信息。表 1 总结了结果。

我们观察到,应用我们的方法并使用 LoRA 微调层子 集会导致预测性能边际下降,并且主干可训练参数减 少 50%。由于我们的方法表现出相当的平均预测性能 ,并且可训练参数的数量显着减少,因此这些结果转 化为更有效地利用计算资源。据我们所知,Lodha 等 人的工作。 2023 是解决变压器架构中选择层进行微调 问题的唯一现有方法。与我们的方法相比,他们的技 术涉及更高的计算成本,因为它需要在训练步骤中计 算 FIM 分数,并且还表现出较低的预测性能。具体来 说,与常规 LoRA 相比,DeBERTa-v3base 的参数减少 了 50%,预测性能平均仅下降 0.27 个百分点。相比之 下,Lodha 等人的方法。 2023年同配置平均下降7.68 。使用 RoBERTabase,尽管与 FIM 评分方法相比,我 们的方法也呈现出更好的平均预测性能(Lodha 等人 ,2023),但差距很小。我们认为模型之间结果的差 异是由于 RoBERTabase 中层外的大量参数造成的,因 为它可能会减少层选择对微调的影响。之前的结果支 持了我们的研究陈述。特别是,我们确定了要微调的 层子集,这些子集表现出有竞争力的预测性能,同时 仍显着减少可训练参数的数量。此外,我们的方法优 于现有方法,增强了其有效性。

对 NLG 进行评估。对于 NLG,我们使用 LLaMA 2-7B 、Mistral-7B-v0.1 和 Gemma-7B 评估我们的方法的数 学问题解决能力和编码能力。论解决数学问题的能力

**表 1. RoBERTabase 和 DeBERTa-v3base 在 GLUE 基准上微调的 结果。我们报告了 CoLA 的 Matthew 相关性、MNLI 的总体 (匹配和不匹配)准确性、STSB 的 Pearson 相关性以及其他 任务的准确性。完全微调和 LoRA(Hu 等人,2022)的 DeB ERTa-v3base 结果来自 PiSSA(Meng 等人,2025)的工作。 完全微调的 RoBERTabase 结果和 LoRA 来自 LoRA(Hu 等人 ,2022)的工作。其余结果来自我们的实验。我们报告三轮 运行的平均值。**

Model & Method Params MNLI SST2 MRPC CoLA QNLI QQP RTE STSB ALL

DeBERTa-v3base (Full FT) 184M 89.90 95.63 89.46 69.19 94.03 92.40 83.75 91.60 88.25 DeBERTa-v3base (LoRA) 1.33M 90.65 94.95 89.95 69.82 93.87 91.99 85.20 91.60 88.50 DeBERTa-v3base (FIM + LoRA) 0.66M 86.85 91.44 78.43 61.11 92.32 90.69 58.24 85.46 80.82 DeBERTa-v3base (Ours + LoRA) 0.66M 89.93 94.84 89.38 67.16 93.80 91.93 87.84 90.90 88.23

RoBERTabase (Full FT) 125M 87.60 94.80 90.20 63.60 92.80 91.90 78.70 91.20 86.40 RoBERTabase (LoRA) 0.3M 87.50 95.10 89.70 63.40 93.30 90.80 86.60 91.50 87.2 RoBERTabase (FIM + LoRA) 0.15M 86.90 93.65 89.22 58.73 93.01 89.67 71.60 90.45 84.16 RoBERTabase (Ours + LoRA) 0.15M 86.70 93.60 88.60 61.30 92.80 89.70 74.50 90.20 84.70

为了提高性能,我们在 MetaMathQA(Yu 等人,2024 )上微调模型,并在 GSM8K(Cobbe 等人,2021)和 MATH(Hendrycks 等人,2021)验证集上进行评估。 在编码熟练度方面,我们在 Code-Feedback(Zheng et a l., 2024)上微调模型,并在 HumanEval(Mark Chen, 2 021)和 MBPP(Austin et al., 2021)上进行评估。我们 再次为所有模型选择总层数的一半。表 2 介绍了结果 。

与 NLU 相比,跨模型的结果共享不同的模式。具体来 说,从表 2 中我们注意到,在 Gemma-7B 上应用我们 的方法与 LoRA 和 PiSSA 会导致所有任务的预测性能 出现小幅下降。另一方面,在 LLaMA 2-7B 和 Mistral-7B-v0.1 上,即使可训练参数大幅减少,大多数任务的 预测性能都有所提高。图 4 说明了每个模型的这些差 异。

根据图 4,尽管不同的纯解码器架构在我们的方法中表 现出不同的行为,但对于每个模型,跨任务的结果是 同质的。因此,我们认为选择层的子集进行微调可能 是特定于模型的。此外,就我们所知,尚不清楚每个 模型是否都有一个理想的子集进行微调,从而导致对 所有层进行微调时预测性能的改进或下降可以忽略不 计。然而,在下面的实验中,我们表明我们的方法生 成的子集可以进行微调,其性能优于其他简单策略, 这表明 CKA 相异性可以识别足够的子集。无论模型 之间存在不同的模式,结果都支持我们的研究陈述。 具体来说,我们成功地仅微调了一小部分层,同时匹 配甚至超越了微调所有层的预测性能。最后,我们观 察到,将我们的方法与 PiSSA 一起应用也可以带来有 效的预测性能,这强化了我们的方法与 PEFT 技术无 关。

**表 2. LLaMA 2-7B、Mistral-7B-v0.1 和 Gemma-7B 的结果。 我们报告 HumanEval 和 MBPP 的基本测试为 pass@1。对于 GSM8K 和 MATH,我们报告准确性,因为它是标准指标。 完全微调、LoRA(Hu 等人,2022)和 PiSSA 的结果来自 Pi SSA(Meng 等人,2025)的工作。其余结果来自我们的实验 。我们报告三次运行的平均值和标准差。**

Model Params Strategy GSM8K MATH HumanEval MBPP

LLaMA 2-7B

6738M Full FT 49.13±0.21 7.29±0.22 21.20±0.30 35.59±0.25 320M LoRA 42.85±0.12 5.50±0.33 18.35±0.31 35.50±0.14 320M PiSSA 53.22±0.55 7.47±0.34 21.92±0.38 37.24±0.63 159M LoRA + Ours 47.28±0.44 6.45±0.06 21.77±0.97 37.67±0.40 159M PiSSA + Ours 54.79±0.92 8.83±0.13 25.63±2.80 40.50±1.14

Mistral-7B

7240M Full FT 69.91±0.25 18.64±0.35 45.31±0.14 51.46±0.13 335M LoRA 69.50±0.42 20.08±0.20 43.78±0.34 58.46±0.37 335M PiSSA 73.31±0.23 23.12±0.52 46.88±0.25 62.55±0.58 167M LoRA + Ours 72.76±0.88 20.85±0.75 48.20±1.20 61.80±0.66 167M PiSSA + Ours 72.66±0.46 20.77±0.28 49.40±0.60 60.90±0.17

Gemma-7B

8540M Full FT 72.09±0.32 22.71±0.34 47.02±0.27 55.67±0.50 400M LoRA 75.11±0.64 30.41±0.48 53.70±0.23 65.58±0.29 400M PiSSA 77.78±0.32 31.33±0.33 54.31±0.28 66.17±0.43 200M LoRA + Ours 74.58±0.38 28.59±0.38 51.56±2.33 62.07±1.94 200M PiSSA + Ours 74.83±1.07 27.75±0.32 52.00±0.35 62.97±1.52

5

[Source page 6]

## Layer-wise LoRA fine-tuning: a similarity metric approach

CKA 相异性是一个很好的层重要性度量吗?为了评估 CKA 相异性作为层重要性度量的有效性,我们首先用 简单的启发式方法替换它,以选择要在 GLUE 基准上 进行微调的层。我们认为,一个好的层重要性度量应 该匹配或超过简单启发式的性能,因为人们可以使用 它们而不是更复杂的标准,例如 FIM(Lodha 等人,2 023)或 CKA。图 3 概述了这些启发式方法。重要的 是,这些启发式方法在不同的数据集中保持固定,而 我们的方法选择子集来针对每个数据集进行微调。总 的来说,当从 RoBERTabase 中选择层以在 GLUE 基准 上进行微调时,我们的方法优于朴素策略。与大多数 方法相比,我们取得了显着的改进,而与选择中间层 相比,我们取得了轻微的进步。特别是,我们的方法 与 Last、First、Middle、Extremes 和 Alternate 启发法 之间的 GLUE 平均得分差异分别为:1.3、2.5、0.2、1. 5 和 0.4。我们假设选择中间层会带来有竞争力的结果 ,因为它们在处理复杂输入方面发挥着关键作用(Ske an et al., 2025)。因此,仅针对这些结构是保证适应下 游任务的能力的简单方法。为了进一步研究我们的技 术如何与这种性能最佳的简单启发式方法区分开来, 我们评估了两种选择层的方法,以微调 LLaMA 2-7B、 Mistral-7B-v0.1 和 Gemma-7B 的数学问题解决能力和 编码熟练程度。表 3 介绍了结果。

尽管中间层启发式在 Gemma-7B 评估中显示出更好的 预测性能,但我们的方法总体上表现出更好的结果。 具体来说,虽然我们的技术与在失败案例中选择中间 层相比保持了最大 2.73 个百分点的差异,但与我们的 方法在 HumanEval 和 Mistral-7B 上的预测性能相比, 朴素策略达到了灾难性的 7.57 个百分点的差距。我们 认为我们的方法避免了这些灾难性的情况,因为它选 择了对表示变化有很大贡献的层子集。相反,仅查看 相同层(例如中间层)可能会错过

**图 3. 简单的层选择策略。红色矩形代表可训练层,蓝色矩形 代表冻结层。**

![图 3](articles/a71/images/a71-003.png)

特定任务的关键层。这些结果证实了 CKA 相异性作 为层重要性度量的有效性。我们的方法不仅匹配所有 层的微调,而且优于简单的启发式方法。总之,这些 观察结果表明我们找到了有效的层子集来进行微调, 证实了我们的研究陈述。

关于计算效率。一组层中缺少 LoRA 模块有助于降低 微调过程的计算成本。为了量化这种影响,我们测量 了 GLUE 基准上的 RoBERTabase 微调和 MetaMathQA 上的 LLaMA 2-7B 微调中的训练时间和 GPU 内存使用 情况。

图 5(左)显示,应用我们的方法大大减少了 RoBERT abase 的训练时间。加速度根据所选图层的不同而变化 。例如,虽然选择第一层的配置(例如 RTE 配置)显 示的平均加速度约为 1.1,但不选择第一层的配置(例 如 SST2 配置)则表现出更高的值,几乎达到 1.4。我 们认为,出现这种差异是因为只有最后一层的配置可 以完全将前一层排除在反向传播过程之外。相比之下 ,包含这些层的其他层需要计算梯度,直到到达它们 为止。除了这种额外的加速之外,选择要微调的层也 会产生显着的加速。在 LLaMA-2-7B 微调中,我们通 过包含初始层的配置获得了大约 1.25 的加速比。这一 结果与 RoBERTabase 的平均加速度 1.174 一起,证实了 我们的方法在不同场景下提供的有效加速。

关于内存使用,图 5(右)显示内存消耗与加速具有相 同的模式:集中深层的配置可进一步减少内存消耗。 不管这种行为如何,RoBERTabase 的内存使用量平均减 少了接近 20%。 LLaMA-2-7B 再次呈现

**表 3. LLaMA 2-7B、Mistral-7B-v0.1 和 Gemma-7B 使用我们 的方法和中间层启发式选择层的结果。我们报告 HumanEval 和 MBPP 的基本测试为 pass@1。对于 GSM8K 和 MATH, 我们报告准确性,因为它是标准指标。粗体值表示每个模型 的 LoRA 和 PiSSA 的最佳结果。我们报告三次运行的平均值 和标准差。**

Model Params Strategy GSM8K MATH HumanEval MBPP

LLaMA 2-7B 159M LoRA + Ours 47.28±0.44 6.45±0.06 21.77±0.97 37.67±0.40 159M LoRA + Middle 45.33±0.87 6.62±0.21 23.80±1.59 35.80±0.66 159M PiSSA + Ours 54.79±0.92 8.83±0.13 25.63±2.80 40.50±1.14 159M PiSSA + Middle 52.86±0.50 8.44±0.08 23.20±1.04 39.33±0.75

Mistral-7B 167M LoRA + Ours 72.76±0.88 20.85±0.75 48.20±1.20 61.80±0.66 167M LoRA + Middle 71.95±0.53 20.69±0.55 40.63±2.89 62.23±0.29 167M PiSSA + Ours 72.66±0.46 20.77±0.28 49.40±0.60 60.90±0.17 167M PiSSA + Middle 72.80±0.57 21.51±0.08 46.53±2.48 61.30±0.82

Gemma-7B 200M LoRA + Ours 74.58±0.38 28.59±0.38 51.56±2.33 62.07±1.94 200M LoRA + Middle 76.72±0.53 29.03±0.22 50.20±1.25 64.80±0.50 200M PiSSA + Ours 74.83±1.07 27.75±0.32 52.00±0.35 62.97±1.52 200M PiSSA + Middle 76.52±0.59 27.49±0.19 52.63±1.44 62.60±1.91

6

[Source page 7]

**图 4. 我们的方法在多个任务中使用不同的仅解码器模型的相对性能。每个值都是所有层中微调的预测性能与 50% 层的子集 中的预测性能之间的差异;因此,正数表示增长,负数表示下降。**

![图 4](articles/a71/images/a71-004.png)

即使选择第一层,内存使用量也可减少约 15%,从而 显着提高效率。因此,即使使用非特权配置,我们也 能显着减少内存使用量。

关于所选层数。在我们之前的实验中,我们选择选择 一半的层进行微调,从而将参数减少了 50%。由于此 选择可能过多或不足以满足特定的计算预算,因此迫 在眉睫的问题是:What is the behavior of our method with different numbers of selected layers?

为了回答这个问题,我们在 GLUE 基准上评估了 RoB ERTabase 微调的不同层数(参见第 3 节中的参数 N) 。表 4 介绍了结果并显示了一个有趣的模式:大多数 任务通过三到六个选定的层实现了最高的预测性能或 接近它的值。这一结果表明,几个层可能足以解决下 游任务的大部分适应问题。不管这种行为如何,我们 的技术在不同数量的选定层上都表现出较低的预测性 能下降。因此,我们确认我们的方法适用于各种计算 预算,具有处理不同资源限制的能力。

关于LoRA等级的作用。 LoRA的等级超参数(r)既定 义了调整的最大等级,也定义了模块中参数的数量。 黄等人。 2025年

**表 4. 在 GLUE 基准上使用我们的方法和 RoBERTabase 选择不 同大小的层子集的结果。我们报告了 CoLA 的 Matthew 相关 性、MNLI 的总体(匹配和不匹配)准确性、STSB 的 Pearso n 相关性以及其他任务的准确性。我们报告三轮运行的平均 值。**

Model & Method Params MNLI SST2 MRPC CoLA QNLI QQP RTE STSB ALL

RoBERTabase (LoRA + Ours - One Layer) 0.025M 80.49 92.85 81.54 51.55 89.18 86.70 61.61 85.77 78.71 RoBERTabase (LoRA + Ours - Three Layers) 0.075M 85.18 93.80 87.17 59.93 91.98 88.18 73.40 90.02 83.70 RoBERTabase (LoRA + Ours - Six Layers) 0.15M 86.74 93.60 88.60 61.30 92.80 89.70 74.50 90.17 84.66 RoBERTabase (LoRA + Ours - Nine Layers) 0.22M 87.03 90.34 86.93 60.82 92.80 89.54 77.61 90.52 84.96

将排名的提高与更新和预测性能增益的额外表现力联 系起来,强调了这个超参数的重要性。当我们通过使 用更少的模块来减少参数数量时,一个自然的问题就 会出现:Does redistributing all parameters to the most important layers, via a rank increase in their LoRA modules, improve predictive performance compared to fine-tuning all layers?

为了回答这个问题,我们使用我们的方法选择层的子 集,以使用 LoRA 微调 RoBERTabase,在 GLUE 基准 上将基线设置的排名加倍到 16。一个重要的观察结果 是,此设置保持与基线相同数量的参数,因为层的选 择和排名的增加在参数计数方面相互补偿。当增加排 名时,我们确保LoRA的排名和α超参数之间的比率保 持不变,正如之前的工作所建议的那样(Huang等人, 2025;Liu等人,2024b;Meng等人,2025)。表5介绍 了结果并表明参数的重新分配并不能有效地提高任务 性能。我们发现这些结果违反直觉,因为最近的工作 强调了排名的重要性(Huang 等人,2025)。然而, 特定层中排名增加的独特设置可以解释这种差异。具 体来说,MRPC、CoLA、QNLI 和 STSB 的结果略有 下降,而其他任务则略有增长。总体而言,这些变化 意味着平均增长率提高了 0.09 个百分点。

**表 5. 使用我们的方法在 RoBERTabase 上选择层子集之间的比 较。遵循 GLUE 基准标准实践,我们报告了 CoLA 的 Matthe w 相关性、MNLI 的总体(匹配和不匹配)准确性、STSB 的 Pearson 相关性以及其他任务的准确性。我们报告三轮运 行的平均值。**

Model & Method Params MNLI SST2 MRPC CoLA QNLI QQP RTE STSB ALL

RoBERTabase (LoRAr=8) 0.30M 87.50 95.10 89.70 63.40 93.30 90.80 86.60 91.50 87.2 RoBERTabase (LoRA + Oursr=8) 0.15M 86.70 93.60 88.60 61.30 92.80 89.70 74.50 90.20 84.70 RoBERTabase (LoRA + Oursr=16) 0.30M 86.92 93.84 88.23 60.14 92.69 90.04 76.30 90.18 84.79

7

[Source page 8]

**图 5. 左:GLUE 基准测试中 RoBERTabase 微调的加速。我们计算了与所有层中 LoRA 模块的微调相比的加速比。右图:在 G LUE 基准测试中微调 RoBERTabase 时为每个任务分配的平均内存。我们测量每个训练步骤的最大内存使用量。**

![图 5](articles/a71/images/a71-005.png)

与我们排名第八的结果相比的年龄。我们认为,这种 意外结果的原因在于我们方法的本质。当我们使用表 示的不同性(包括多个样本)时,我们选择与数据的 一般特征相互作用的层。我们的假设是,低等级调整 足以解决这些粗粒度模式,因为与细粒度细节相比, 它们往往不太复杂。因此,我们认为排名增加对我们 的方法无效,因为我们的目标是可能缺乏额外表达能 力的层和数据之间的交互。

多模式模型的有效性。除了语言领域之外,我们还使 用多模态模型 LLaVA-1.5-7B(Liu 等人,2024a)在问 答基准 ScienceQA(Lu 等人,2022)上评估我们的方 法。我们选择语言塔总层的一半来使用 LMMS-eval 框 架进行微调和评估(Zhang 等人,2024)。

在此设置下,我们的方法实现了 79.26% 的平均准确度 ,而对所有 LoRA 模块进行微调的平均准确度为 79.49 %。即使可训练参数从 160M 减少到 80M,这种 0.23 个百分点的边际差异表明我们的技术也为多模态模型 选择了足够的层子集。因此,我们确认了我们的方法 在多模式模型上的有效性,与法学硕士之前广泛讨论 的相比,该模型具有不同的训练过程和架构。

## 5. 结论

LoRA 及其变体展示了在保持可训练参数数量的同时大 幅减少可训练参数数量的能力

微调模型的预测性能。在这项工作中,我们通过表示 相似性的角度探索这些方法的正交方向,以进一步提 高计算效率:选择层以使用 LoRA 进行微调。通过大 量的实验,我们表明,与常规 LoRA 相比,我们的方 法成功地减少了可训练参数的数量,同时保留了预测 性能。特别是,我们观察到 LLaMA-2-7B 和 Mistral-7B 的预测性能提升,可训练参数减少了 50%,而其他流 行语言模型的下降可以忽略不计。值得注意的是,我 们还利用多模态模型 LLaVA-1.5-7B 实现了有竞争力的 预测性能,证明了我们的方法在语言领域之外的有效 性。最后,据我们所知,我们的工作是第一个探索有 效的层子集,以便在广泛的模型和任务(包括多模式 架构)中使用 LoRA 进行微调。

开放性问题和改进空间尽管取得了积极的结果,但本 文中仍然存在一些问题:1)ILi 是衡量每层单独贡献 的重要性指标。是否存在一个重要性度量,不仅可以 成功捕获层对内部表示变化的贡献,还可以捕获它们 之间的交互? 2)是否可以为每一层定义一个理想的L oRA等级,而不是选择重要的层进行微调? 3)我们 选择层通过相似性度量角度进行微调。还有其他有效 的方法吗?尽管我们在研究中没有解决这些问题,但 我们强调它们是未来工作有希望的研究方向。

8

[Source page 9]

## Layer-wise LoRA fine-tuning: a similarity metric approach

## 6. 致谢

作者要感谢 Instituto de Ciˆencia e Tecnologia Ita ́u (ICTi) 和 Programa de Bolsas Ita ́u (PBI)。本研究部分由 Coorde nac ̧ ̃ao de Aperfeic ̧oamento de Pessoal de N ́vel Superior – Brasil (CAPES) – Finance Code 001 资助。Anna H. Re ali Costa 衷心感谢拨款 #312360/2023-1 CNPq。

## 参考

Austin, J.、Odena, A.、Nye, M.、Bosma, M.、Michalew ski, H.、Dohan, D.、Jiang, E.、Cai, C.、Terry, M.、Le, Q. 和 Sutton, C. 使用大型语言模型进行程序综合。在 arXiv,2021 年。 Bengio, Y. 等人。国际人工智能安全 报告,2025 年。Cobbe, K.、Kosaraju, V.、Bavarian, M. 、Chen, M.、Jun, H.、Kaiser, L.、Plappert, M.、Tworek , J.、Hilton, J.、Nakano, R.、Hesse, C. 和 Schulman, J. 培训验证者解决数学应用题,2021 年。

Dettmers, T.、Pagnoni, A.、Holtzman, A. 和 Zettlemoyer , L. Qlora:量化 llms 的高效微调。在 Neural Information Processing Systems (NeurIPS),2023 年。 丁宁,秦Y.,杨G.,魏F.,杨Z.,苏Y.,胡S.,陈Y., 陈C.-M.,陈W.,易J.,赵W.,王X.,刘Z.,郑H.-T., 陈J.,刘Y.,唐J.,李J.和孙M.的参数高效微调大规模 预训练语言模型。 Nature Machine Intelligence,2023 年。

Gretton, A.、Bousquet, O.、Smola, A. 和 Scholkopf, B. 用希尔伯特-施密特范数测量统计依赖性。在 International Conference on Algorithmic Learning Theory (ALT),2005 年。

He, P.、Liu, X.、Gao, J. 和 Chen, W. Deberta:通过解 开注意力解码增强 bert。在 Interna-tional Conference on Learning Representations (ICLR), 2021 年。

Hendrycks, D.、Burns, C.、Kadavath, S.、Arora, A.、Ba sart, S.、Tang, E.、Song, D. 和 Steinhardt, J. 使用 MAT H 数据集测量数学问题解决。 2021 年 Neural Information Processing Systems (NeurIPS)。

Hu, E. J.、Shen, Y.、Wallis, P.、Allen-Zhu, Z.、Li, Y. 、Wang, S.、Wang, L. 和 Chen, W. LoRA:大型语言模 型的低阶适应。在 International Conference on Learning Representations (ICLR),2022 年。

Huang, Q., Ko, T., Zhuang, Z., Tang, L., 和Zhang, Y. HiR A:大型语言模型的参数高效哈达玛高阶自适应。在 International Confer-ence on Learning Representations (ICLR),2025 年。

Jiang, A. Q.、Sablayrolles, A.、Mensch, A.、Bamford, C .、Chaplot, D.S.、de las Casas, D.、Bressand, F.、Lengy el, G.、Lample, G.、Saulnier, L.、Lavaud, L.R.、Lachau x, M.-A.、Stock, P.、Scao, T. L.、Lavril, T.、Wang, T. 、Lacroix, T. 和 Sayed, W. E. Mistral 7b,2023。

Jiang, J.、Zhou, J. 和 Zhu, Z. 跟踪表示进展:分析和增 强逐层相似性。在 International Conference on Learning Representations (ICLR),2025 年。

Jin, M., Yu, Q., Huang, J., Zeng, Q., Wang, Z., Hua, W., Z hao, H., Mei, K., meng, Y., Ding, K., Yang, F., Du, M., an d Zhang, Y. 探索概念深度:大型语言模型如何获取不 同层次的知识和概念?在 International Conference on Computational Linguistics (COLING),2025 年。

Klabunde, M.、Wald, T.、Schumacher, T.、Maier-Hein, K.、Strohmaier, M. 和 Lemmerich, F. Resi:代表性相似 性度量的综合基准。在 International Conference on Learning Representations (ICLR),2025 年。

Kornblith, S.、Norouzi, M.、Lee, H. 和 Hinton, G. 重新 审视神经网络表示的相似性。在 International Conference on Machine Learning (ICML), 2019 年。

Lee, Y.、Chen, A. S.、Tajwar, F.、Kumar, A.、Yao, H. 、Liang, P. 和 Finn, C. 手术微调可改善对分布变化的适 应。在 International Conference on Learning Representations (ICLR),2023 年。

Liu, H.、Li, C.、Li, Y. 和 Lee, Y. J. 通过视觉指令调整 改进基线。在 Computer Vision and Pattern Recognition Conference (CVPR),2024a。

刘,S.-Y.,王,C.-Y.,尹,H.,Molchanov,P.,王, Y.-C。 F.、Cheng, K.-T. 和 Chen, M.-H. Dora:权重分 解的低阶适应。在 International Con-ference on Machine Learning (ICML),2024b。

Liu, Y.、Ott, M.、Goyal, N.、Du, J.、Joshi, M.、Chen, D.、Levy, O.、Lewis, M.、Zettlemoyer, L. 和 Stoyanov, V. Roberta:一种稳健优化的 bert 预训练方法。在 arXiv,2019 年。

Lodha, A.、Belapurkar, G.、Chalkapurkar, S.、Tao, Y.、 Ghosh, R.、Basu, S.、Petrov, D. 和 Srinivasan, S. 关于语 言编码器的外科微调。在 Conference on Empirical Methods in Natural Language Processing (EMNLP),2023 年。

Lu, P.、Mishra, S.、Xia, T.、Qiu, L.、Chang, K.-W.、Z hu, S.-C.、Tafjord, O.、Clark, P. 和 Kalyan, A. 学习解释 :通过思维链进行多模态推理以进行科学问答。在 Neural Information Pro- cessing Systems (NeurIPS),202 2 年。

9

[Source page 10]

## Layer-wise LoRA fine-tuning: a similarity metric approach

马克·陈,E.一个。评估在代码上训练的大型语言模型 。 2021 年 arXiv。

Maslej, N. 人工智能指数报告。 https://hai.stanford.edu/a i-index/2025-ai-index-report,2025。

孟,F.,王,Z.,和张,M.皮萨:大语言模型的主奇 异值和奇异向量适应。在 Neural Information Processing Systems (NeurIPS),2025 年。

莫里森,J.,等人。全面评估创建语言模型对环境的影 响。在 Interna-tional Conference on Learning Representations (ICLR), 2025 年。

Pons, I.、Yamamoto, B.、Costa, A. H. R. 和 Jordao, A. 通过相似性度量视角进行有效层修剪。在 International Conference on Pattern Recognition (ICPR), 2024 年。

Skean, O.、Arefin, M. R.、Zhao, D.、Patel, N.、Naghiye v, J.、LeCun, Y. 和 Shwartz-Ziv, R. 逐层:揭示语言模 型中的隐藏表示。在 International Conference on Machine Learning (ICML), 2025 年。

Team, G.、Mesnard, T.、Hardin, C.、Dadashi, R.、Bhup atiraju, S.、Pathak, S.、Sifre, L.、Rivi`ere, M.、Kale, M. S. 等人,J. L. Gemma:基于双子座研究和技术的开放 模型。 2024 年 arXiv。

Touvron, H.、Martin, L.、Stone, K.、Albert, P.、Almah airi, A.、Babaei, Y.、Bashlykov, N.、Batra, S.、Bhargav a, P. 等人,S. B. Llama 2:开放基础和微调聊天模型。 在 arXiv,2023 年。

Wang, A.、Singh, A.、Michael, J.、Hill, F.、Levy, O. 和 Bowman, S. R. Glue:用于自然语言理解的多任务基准 和分析平台。在 International Conference on Learning Representations (ICLR),2019 年。

Yu, L.、Jiang, W.、Shi, H.、YU, J.、Liu, Z.、Zhang, Y. 、Kwok, J.、Li, Z.、Weller, A. 和 Liu, W. Metamath: 针对大型语言模型引导您自己的数学问题。在 International Conference on Learning Representa-tions (ICLR),2024 年。

张,K.,李,B.,张,P.,浦,F.,卡约诺,J.A.,胡 ,K.,刘,S.,张,Y.,杨,J.,李,C.,和刘,Z.Lm mseval:大型多模态模型评估的现实检验,2024年。

张,Q.,陈,M.,布哈林,A.,何,P.,程,Y.,陈 ,W.,和赵,T。参数高效微调的自适应预算分配。 在 International Confer-ence on Learning Representations (ICLR),2023 年。

Cheng, T.、Zhang, G.、Shen, T.、Liu, X.、Lin, B. Y.、 Fu, J.、Chen, W. 和 Yue, X. OpenCodeInterpreter:将代 码生成与执行和细化集成。在 Findings of the Association for Computational Linguistics (ACL),2024 年。

10

[Source page 11]

## Layer-wise LoRA fine-tuning: a similarity metric approach

## A. 第一层仅编码器模型

我们观察到,我们的方法为第一层仅编码器模型分配 了一个违反直觉的重要性值。图 6 显示第一层输入和 输出表示始终显示出接近零的相似度,这意味着 IL1 接近其最大值。出现这种现象是因为 CKA 在计算中使 用中心矩阵。在第一层的输入中,表示仍然保持不变 。因此,当我们对每个样本采用“CLS”标记表示时 ,平均值就变成了这种表示形式,并且中心矩阵归零 ,这导致第一层仅编码器模型中的CKA为零。除了这 项调查之外,我们还进行了一项实验来评估第一层对 预测性能的影响。我们选择一组层来微调 GLUE 基准 测试中的 RoBERTabase,无论是否有第一个层。当我们 观察到这两种配置之间的平均差异小于 0.2 个百分点时 ,我们得出结论,第一层并不对所有任务都发挥关键 作用。因此,为了确保一致性,我们从所选层子集的 候选层中排除第一层。

**图 6. GLUE 基准测试的不同任务中 RoBERTabase 每层的 CKA 值。**

![图 6](articles/a71/images/a71-006.png)

11
