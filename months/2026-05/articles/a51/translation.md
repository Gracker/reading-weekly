
[Source page 1]

大语言模型视觉编码器的分层预训练

Eugene Lee1、Ting-Yu Chang2、Jui-Huang Tsai2、Jiajie Diao1、Chen-Yi Lee2 1 辛辛那提大学 2 国立阳明交通大学 eugene.lee@uc.edu, jiajie.diao@uc.edu, cylee@nycu.edu.tw

抽象的

The field of computer vision has experienced significant advancements through scalable vision encoders and mul-timodal pre-training frameworks. However, existing ap-proaches often treat vision encoders and large language models (LLMs) as independent modules, limiting the inte-gration of hierarchical visual features. In this work, we pro-pose HIVE (Hierarchical Pre-Training of Vision Encoders), a novel framework that enhances vision-language align-ment by introducing hierarchical cross-attention between the vision encoder and LLM. Unlike conventional meth-ods that flatten image embeddings, HIVE enables struc-tured feature fusion across multiple layers, improving gra-dient flow and representation learning. To optimize this in-teraction, we introduce a three-stage training strategy that progressively aligns the vision encoder with the LLM, en-suring stable optimization and effective multimodal fusion. Empirical evaluations demonstrate that HIVE achieves su-perior performance not only in image classification but also on various vision-language tasks, outperforming self-attention-based methods in benchmarks such as MME, GQA, OK-VQA, and ScienceQA. Our results highlight the benefits of hierarchical feature integration, paving the way for more efficient and expressive vision-language models.

一、简介

通过可扩展的视觉编码器和多模态预训练,计算机 视觉领域迅速发展。像 AIMv2 [16] 这样的模型利用自 回归预训练来在不同的基准上实现强大的性能。然而 ,一个关键的挑战仍然存在:现有的方法通常将扁平 图像嵌入直接输入到大型语言模型(LLM)的输入层 中。这种浅层集成限制了分层视觉特征的利用,并限 制了跨模型层的梯度流。

Project page and code: https://eugenelet.github.io/ HIVE-Project/

**图 1. 所提出的视觉编码器分层预训练 (HIVE) 框架概述。视 觉编码器提取分层视觉特征,通过交叉注意力将其投影并集 成到大语言模型(LLM)中。这使得多层特征对齐成为可能 ,改善表示学习、语义理解和梯度流。绿色文本表示正确的 模型预测,而红色文本突出显示不正确的预测。**

![图 1](articles/a51/images/a51-001.png)

虽然法学硕士表现出卓越的自然语言能力 [29, 45], 并且像 CLIP 这样的多模态模型有效地协调了视觉和语 言,但他们通常将视觉编码器和法学硕士视为很大程 度上独立的模块。纯粹依靠法学硕士的自注意力来处 理视觉输入,无法充分利用视觉编码器提取的丰富的 多层次特征,从而降低了表征能力和下游性能。

替代策略试图弥合这一差距。 BLIP-2 [22] 引入了 Q -Former 来为冻结的 LLM 提取一小组视觉特征,减少 计算开销,但限制直接的跨模式交互。类似地,Flami ngo [3] 提出了门控交叉注意力来合并视觉信息,同时 保持冻结的语言能力。然而,这些方法主要优化了 LL M 的视觉处理,而不是显式提高视觉编码器学习分层 表示的能力。

除了CLIP之外,多样化策略旨在提升形象

a rX

iv

.C V

M

[Source page 2]

LLM 整合前的陈述。拉梅什等人。 [32]利用 CLIP 潜 在图像生成,而 Yu 等人。 [43] 利用对比字幕。他等 人。 [18]证明了掩蔽自动编码器(MAE)对于可扩展 视觉学习的功效,强调分层特征提取。最近的工作还 探索了自回归多模态建模 [27] 和自监督视觉表示学习 ,如 SimCLR [11]。尽管取得了这些进步,标准方法在 LLM 交互过程中仍然没有充分利用视觉编码器的分层 结构。

为了解决这些限制,我们提出了视觉编码器的分层 预训练(HIVE)。 HIVE 不是将扁平图像嵌入输入到 LLM 中,而是在视觉编码器和 LLM 之间建立多层交 叉注意力。这使得分层视觉特征和语言表示之间能够 动态交互,保留细粒度的空间信息,增强梯度流,并 改进下游泛化。图 4 说明了我们的框架。

为了稳定这种分层集成,我们受先前多模式管道的 启发,改进了 three-stage training strategy [20, 26]。第 一阶段训练一个轻量级投影仪将视觉表示映射到法学 硕士的输入空间,同时保持两个基本模型冻结。第二 阶段联合优化投影仪和LLM以适应多层次的视觉特征 。最后,第 3 阶段对所有组件进行端到端微调,使视 觉编码器能够与分层交叉注意机制无缝对齐。这种渐 进式优化成功地减轻了早期的错位。

我们的贡献总结如下:

1. Hierarchical Cross-Attention:我们提出了一种新颖 的框架,将多级视觉编码器功能集成到法学硕士中, 改进视觉文本对齐和特征传播。 2. Adapted Three-Stage Training:我们完善已建立的训练 流程,以稳定分层交叉注意力,确保高效、结构化的 视觉语言交互。 3. Enhanced Performance and Efficiency:HIVE 在分类和 视觉语言基准方面始终优于自注意力基线,同时显着 降低了计算开销。

大量实验展示了 HIVE 强劲的性能提升。本文的其 余部分结构如下:第 2 节回顾相关工作。第 3 节详细 介绍了我们的交叉注意力框架和训练策略。第 4 节介 绍实验结果,第 5 节总结本文。

## 2.相关工作

视觉编码器和分层特征集成诸如CLIP [31]和SigLIP [44 ]之类的视觉编码器已经显示出通过对比预训练来对齐 视觉和文本表示的潜力,从而在各种基准测试中实现 最先进的结果。 AIMv2 [16] 是一种领先的视觉编码器 ,引入了自回归预训练,可有效处理图像补丁和文本 标记,从而在视觉和多模态任务上实现稳健的性能。 然而,这些方法的一个关键限制在于它们依赖于扁平 图像嵌入作为大型语言模型(LLM)的输入,这忽略 了视觉编码器提取的特征的层次性质。最近的努力, 例如 Rezaei 等人。 [33],利用自我监督学习来改善基 于变压器的视觉编码器中的注意力机制,而 Pan 等人 。 [30]提出了标记化方法来实现细粒度的特征提取。

除了标准的预训练方法之外,Alpha-CLIP [37] 和 Le xLIP [28] 等模型还分别通过改进局部特征提取和词典 瓶颈表示来探索基于 CLIP 的编码器的有针对性的增强 。同样,巴尔德拉蒂等人的研究。 [5] 和 Sain 等人。 [ 34]研究了新的基于检索的机制,以增强构图图像文本 对齐。这些模型说明了结构化视觉编码器的重要性, 但它们仍然缺乏明确的分层特征利用,这一点仍未得 到充分探索,特别是在预训练框架中,其中跨模式交 互在提高表示能力方面发挥着重要作用。

在这种背景下,Alabdulmohsin 等人。 [2]提出了一 个可扩展的 ViT 框架,该框架优化模型设计以提高计 算效率,同时保持稳健的性能。此外,Barbu 等人。 [7 ]介绍了ObjectNet,这是一个通过控制偏差来系统评估 对象识别模型的数据集,为提高视觉模型的泛化能力 提供了宝贵的见解。

视觉语言模型和交叉注意力机制视觉语言模型通过引 入跨模态对齐和推理机制来扩展视觉编码器的功能。 例如,LLaVA-o1 [41]和Qwen2-VL [39]通过结合高分 辨率视觉处理和逐步推理策略来提高感知和推理能力 。生成多模态模型,例如 Sun 等人。 [36] 展示了增强 多模态推理的上下文学习能力,而 Bai 等人。 [4]利用 指令调整框架来处理复杂的多模式任务,包括文本阅 读和对象定位。

除了这些发展之外,Qwen-VL [4] ex-

[Source page 3]

通过改进多模态理解的视觉编码,探索了多功能的视 觉语言能力。同样,Alabdulmohsin 等人的研究。 [1] 解决了多模式学习期间平衡数据的挑战,而 Evans 等 人。 [14]引入了通过示例选择策略加速多模式学习的 数据管理方法。

虽然这些方法取得了显着的成功,但它们经常将视 觉编码器和法学硕士视为独立的组件,依赖于简单的 集成策略,而这些策略无法利用视觉编码器生成的丰 富的分层特征。交叉注意力机制可以实现跨多个视觉 编码器和 LLM 层的深度特征交互,在改进此类集成方 面已显示出希望。例如,TCP [42] 和 CoOp [45] 等技术 已经证明特定于任务的提示可以改善模式之间的一致 性。然而,这些方法缺乏整合多层层次表示的深度, 突出表明需要更强大的预训练框架,利用交叉注意力 来增强梯度流和语义对齐。

最近的几种方法侧重于利用冻结视觉编码器,同时 训练法学硕士执行视觉语言任务。 BLIP-2 [22] 引入了 一种查询转换器(Q-Former),该转换器在将其传递 给冻结的法学硕士之前提取少量信息丰富的视觉特征 ,从而以最小的计算开销有效地创建视觉语言接口。 类似地,Flamingo [3] 在冻结视觉编码器和预训练的 L LM 之间引入了门控交叉注意层,允许通过交错的图像 文本序列进行视觉语言对齐。 UMG-CLIP [35] 等方法 侧重于开放世界视觉任务的多粒度处理,而 Tong 等人 的模型则侧重于开放世界视觉任务的多粒度处理。 [38 ]批判性地分析了多模态视觉语言模型在视觉理解能力 方面的局限性。

虽然这些方法展示了强大的零样本和少样本学习能 力,但它们的主要目标是 LLM 训练,而不是视觉编码 器预训练。相比之下,所提出的 HIVE 框架明确地预 训练了视觉编码器,确保在与 LLM 交互之前有效捕获 分层特征。这种区别使 HIVE 能够充分利用多层表示 ,从而提高特征提取和下游分类性能。

多模态预训练的可扩展性和挑战可扩展性和计算效率 仍然是多模态预训练框架开发中的关键问题。 AIMv2 [ 16] 展示了大型数据集自回归预训练的可扩展性,而 Q wen2-VL [39] 等模型则探索了在不影响性能的情况下 处理高分辨率图像的有效策略。

形式。同时,基于提示的方法,例如 Pro-tuning [29] 和 Kan 等人。 [19]引入了通过文本提示增强特定任务对 齐的机制,提高了对不同应用程序的适应性。

FlexiViT [9] 等模型已经展示了可扩展视觉转换器的 计算优化设计,而 Dehghani 等人。 [13]探索了灵活的 视觉转换器架构,可以有效地处理任意输入分辨率。 同样,范等人。 [15]提出了有效的语言重写机制,以 增强 CLIP 训练,从而改善视觉-语言对齐。

此外,拜尔等人。 [8] 探讨了 ImageNet 规模数据集 的局限性,并提出了可扩展模型设计的增强功能,而 P aliGemma [10] 则引入了一种通用视觉语言模型,以改 进多模态传输能力。

然而,这些方法常常忽略了与跨视觉编码器和法学 硕士集成分层视觉特征相关的计算复杂性。潘等人。 [ 30]通过保留细粒度特征的标记化策略部分解决了这一 挑战,但这种方法缺乏大规模跨模式训练所需的可扩 展性。王等人。 [40]提出了 DIVA,它使用扩散模型的 生成反馈来完善 CLIP 的视觉表示。然而,DIVA 纯粹 在视觉领域运行,没有利用视觉语言数据集或视觉编 码器和法学硕士之间的交叉注意力。

一些基于生成和检索的模型试图增强跨模态可扩展 性,例如 CLIP-Draw [17] 和 Text2LIVE [6],它们专注 于利用多模态编码器进行图像和视频操作。克劳森等 人。 [12] 使用 VQGAN-CLIP 探索了视觉语言编辑机制 ,进一步说明了如何将 CLIP 衍生的架构应用于各种创 意领域。

相比之下,所提出的方法集成了视觉和语言模态之 间的交叉注意力,有效地捕获层次特征,同时受益于 大规模视觉语言数据集。这种方法可以在视觉语言任 务中实现更丰富的多模式理解和更好的可扩展性。

## 3. 方法

在本节中,我们介绍了所提出的分层交叉注意框架, 用于使用大型语言模型(LLM)预训练视觉编码器。 核心思想是通过交叉注意力将多级视觉特征集成到LL M中,在视觉编码器和LLM之间建立层次交互。与将 图像特征扁平化为单个向量输入的传统方法不同,我 们的方法使法学硕士能够处理跨多个抽象层次的结构 化视觉表示。

[Source page 4]

牵引。这可以改善跨模式对齐,并增强视觉编码器对 下游任务的表示能力。

## 3.1.概述

所提出的框架采用分层交叉注意机制来逐步将视觉编 码器特征与法学硕士对齐。视觉编码器的多个层被投 射到 LLM 中,而不是直接提供单级特征表示,从而使 其能够处理低级细节和高级语义概念。这使得细粒度 的特征集成能够保留空间和结构信息。

给定输入图像 I ∈RH×W ×C,视觉编码器提取不同 深度的层次特征,这些特征随后通过轻型投影仪进行 映射,然后由法学硕士处理。这种分层集成允许法学 硕士在多个级别处理视觉信息,增强其推理细粒度对 象结构和高级场景语义的能力。整体架构如图 4 所示 。

## 3.2.分层特征集成

输入图像 I 被标记为一系列视觉标记 Tv = [ t1, t2, . . . , tN ],其中 N 是补丁的数量。视觉编码器通 过多层处理这些标记,生成一系列分层特征表示:

Fl = fl(Fl−1), l = 1, . . . , L

其中F0 = Tv和fl表示编码器层l的变换函数。为了防 止维度不匹配和参数爆炸,我们不会投影每一层。相 反,我们定义一个选择子集 S ⊂{1, . . . , L} 表示编码 器深度的 25% 均匀采样。

轻量级投影函数 gl 将这些选定的分层特征映射到与 LLM 兼容的维度:

TLLM,l = gl(Fl), l ∈S

函数gl被实现为具有GELU激活和残差连接的2层多层 感知器(MLP)。这确保了投影特征保持其结构完整 性,而不会引入严重的训练瓶颈。

## 3.3.分层交叉注意力

为了实现结构化特征融合,投影视觉特征通过分层交 叉注意机制与法学硕士进行交互。具体来说,我们将 交叉注意力层注入到 LLM 中与我们选择的子集 S 相对 应的深度。

对于给定的对齐层 l,交互作用公式为:

## Hl = CrossAttention(Ql, Kl, Vl)

其中查询 Ql 严格源自 LLM 在层 l 的中间隐藏状态。 键Kl和值Vl矩阵是从相应的视觉编码器特征TLLM,l线 性投影的。注意力权重计算如下:

�

其中 d 是特征维度。通过将中间视觉特征物理路由到 中间 LLM 层,我们迫使视觉编码器在其早期层中保留 低级结构数据(如边缘和纹理),并在其较深层中保 留抽象语义,直接由 LLM 的语言建模损失进行监督。

## 3.4.训练优化

该模型使用下一个令牌预测交叉熵损失进行训练:

L = − �

t pt log ˆpt, (1)

其中 pt 表示真实标记概率,ˆpt 是 LLM 预测的标记分 布。 三阶段训练过程逐步优化模型的不同组成部分: -第 1 阶段:在保持视觉编码器和 LLM 冻结的同时训练 函数 gl (projector),确保视觉特征正确映射到 LLM 的 令牌空间中。 - 第 2 阶段:函数 gl 和 LLM 联合训练, 同时保持视觉编码器冻结,从而允许 LLM 改进其特征 处理。 - 第 3 阶段:整个模型(包括 fl (视觉编码器) )经过端到端训练,以全面优化分层特征交互。

这种分阶段的方法可确保稳定的训练动态,并防止 视觉编码器和 LLM 之间的早期错位。分层交叉注意力 机制使法学硕士能够处理丰富的、结构化的视觉表示 ,从而提高跨模式理解。

## 3.5.三阶段训练程序

训练过程遵循结构化的三阶段进程,以对齐视觉编码 器fl、投影仪gl和大语言模型(LLM)L,同时确保稳 定的优化和有效的跨模式交互。这种分阶段方法已在 视觉语言训练流程中广泛采用,如 DeepSeek-VL [26] 和 LLaVA [20, 21] 所示。受这些作品的启发,我们为 基于分层交叉注意的多模态学习实现了该过程的定制 变体。因为

[Source page 5]

如果从头开始优化,分层交叉注意力的大量参数空间 很容易出现灾难性遗忘和梯度爆炸,我们不会取消投 影预热阶段。大量的先前工作 [21, 26] 根据经验证明, 如果没有这种三阶段渐进解锁,未对齐的视觉语言关 节就无法收敛。

第一阶段:投影仪预训练 在第一阶段,仅训练投影仪 gl,而视觉编码器 fl 和 LLM L 保持冻结。视觉编码器 提取分层特征Fl,这些特征由gl映射到LLM的令牌空 间中作为TLLM,l。此步骤确保投影表示在更深层次的集 成之前与 LLM 的嵌入空间保持一致。 LLM 在不更新 的情况下处理这些特征,并由下一个令牌预测损失驱 动优化。

第 2 阶段:LLM 和投影仪的联合训练 在视觉编码器仍 然冻结的情况下,第二阶段优化投影仪 gl 和 LLM L。 这一步完善了法学硕士利用投影层次特征的能力,同 时允许投影仪更好地适应法学硕士的内部表示。投影 表示 TLLM,l 作为 LLM 的输入,LLM 生成令牌级输出 O。这个阶段促进了更强大的跨模式对齐的发展,正 如之前的视觉语言模型中的类似探索[21]。

第 3 阶段:所有组件的联合训练在最后阶段,所有组 件(视觉编码器 fl、投影仪 gl 和 LLM L)一起训练, 以全面优化分层跨模式交互。视觉编码器现已更新, 可生成为 LLM 集成提供最大信息的特征。交叉注意力 应用于两个模型的多个层,从而实现视觉和语言模式 之间的结构化信息交换。使用相同的下一个令牌预测 损失对整个管道进行端到端优化,确保跨模态的内聚 表示学习。

## 3.6.微调和评估

完成三阶段预训练过程后,模型针对分类和视觉语言 模型(VLM)任务进行微调,以确保最佳性能。

对于分类任务,在冻结视觉编码器的末端添加了一 个轻量级分类器头。在此阶段,仅训练分类器头,而 视觉编码器本身保持冻结状态。由于投影仪和LLM仅 在视觉编码器的预训练阶段使用,因此它们不参与分 类微调

过程。这种简化的方法有效地将视觉编码器的学习表 示适应下游分类任务。

对于视觉语言任务,我们采用受 LLaVA [20, 21] 启 发的两阶段微调策略。在第一阶段,仅训练连接器( 投影仪),同时保持视觉编码器和 LLM 冻结。在第二 阶段,视觉编码器保持冻结状态,仅更新LLM。这种 分阶段的微调过程增强了法学硕士利用视觉特征进行 下游多模式任务的能力,同时保持稳定和高效的优化 。

下游架构转变的基本原理:一个自然的问题是,为什 么在预训练期间采用分层交叉注意力,而在下游微调 期间使用标准令牌串联(LLaVA 式)或线性探测。这 是针对推理效率进行优化的深思熟虑的设计选择。我 们的主要假设是分层交叉注意力充当严格的pre-training regularization objective。通过强制法学硕士在 预训练阶段关注中间视觉层,我们明确监督视觉编码 器保留密集的、多尺度的语义信息。一旦视觉编码器 经过充分训练,其最终层表示本质上会更丰富且结构 更健全。因此,在下游微调期间,这种丰富的编码器 可以简单地将其最终层令牌馈送到标准架构中。这转 移了分层预训练的表征优势,而不会在部署和推理过 程中产生多层交叉注意力的大量计算开销。

## 3.7.计算复杂度分析

与视觉语言模型(VLM)中传统的自注意力机制相比 ,我们总结了我们提出的分层交叉注意力框架的计算 复杂性。

在传统的自注意力中,注意力机制和 MLP 层都在整 个视觉和文本标记集上运行,从而导致复杂性:

其中 N = Nv + Nt 是视觉和文本标记的总数。二次项 N 2 来自自注意力中的成对令牌交互,而 MLP 复杂度 项与 N 线性缩放。

相比之下,我们提出的分层交叉注意机制选择性地 将多层次视觉特征集成到法学硕士中。通过绕过 LLM 的 MLP 层获取视觉标记,仅将特征子集传递给

[Source page 6]

LLM, the complexity is reduced to:

O(LlLsd2 + LlNtd2) (3)

其中 Ls ≪Nv 是所选视觉编码器层的数量。该设计通 过消除冗余 MLP 计算并将跨模式交互限制为较小的特 征集,显着降低了计算开销。

通过减少处理的视觉标记的数量和 MLP 层引入的开 销,分层交叉注意力比完全自注意力实现了显着的效 率提高。这些计算节省使我们的框架能够有效扩展, 同时在不同的视觉和多模式任务中保持强大的性能。 详细推导和复杂度比较请参见附录。

## 4. 实验

我们通过综合实验评估我们的分层交叉注意框架(HIV E)。我们的评估涵盖与自注意力基线的基准比较、用 于研究优化动力学的梯度流分析以及用于突出改进的 特征对齐的注意力图可视化。我们还进行了效率分析 ,展示了 HIVE 的计算优势。附录中提供了详细结果 ,包括复杂性分析。

## 4.1.实验装置

数据集。对于分类任务,我们在 CIFAR-10、CIFAR-10 0、ImageNet-1K、Tiny-ImageNet、Food-101、Stanford Cars、Oxford-IIIT Pets 和 Caltech-256 上评估我们的方 法。这些数据集涵盖各种规模和复杂性,确保稳健的 性能评估。 对于视觉语言模型 (VLM) 评估,我们使用 MME、 GQA、OK-VQA 和 ScienceQA,它们评估视觉推理、 对象理解和多模态知识基础。

基线。我们将 HIVE 与两个基线配置进行比较:

• Base:原始基础模型 CLIP (clip-vit-large-patch14-336) 和 SigLIP (siglip-large-patch16-384),无需额外的 LL M 支持的预训练。 • SA:使用我们的三阶段预训练方法训练的基于自注 意力的视觉编码器。 SA 和 HIVE 都遵循相同的视觉编码器预训练策略, 以确保公平比较。对于视觉语言模型(VLM)评估,S A 和 HIVE 均按照 LLaVA [23] 中使用的程序进行进一 步微调。这些基线提供了一个强有力的基准来评估分 层交叉注意力相对于传统的基于自注意力的模型的好 处。

实施细节。对于预训练,我们使用 MobileLLM-350M [ 24] 作为自注意力和分层交叉注意力配置的语言模型主 干。使用解耦 AdamW [25] 进行优化,峰值学习率为 1 × 10−3 和余弦衰减时间表。为了保持稳定性,我们应 用梯度裁剪和线性预热阶段。对于 VLM 微调,我们采 用 LLaVA,使用 Llama-3.2-1B-Instruct 模型,遵循标 准 VLM 训练实践和超参数。

对于分类任务,我们将分类器头附加到视觉编码器 ,并仅微调分类器,同时保持视觉编码器冻结。

由于计算资源有限,所有实验均在单个 RTX 3090 G PU 上进行。由于硬件限制(24GB VRAM),我们在 早期阶段使用最大批量大小 256,并在必要时累积梯度 。这种计算环境也为我们的消融目标方法提供了信息 ,优先考虑理论上合理的训练阶段而不是详尽的网格 搜索。

## 4.2.与自注意力方法的比较

视觉编码器分类。我们根据基于自注意力的方法评估 了我们提出的分层交叉注意力框架 HIVE 的分类性能 。我们的主要目标是评估预训练视觉编码器在提取高 质量视觉表示方面的有效性。如表 1 所示,HIVE 在多 个数据集上始终优于基于自注意力的基线。值得注意 的是,最显着的改进是在细粒度分类基准上观察到的 ,例如 Food-101、Caltech-256 和 Pets(基于 SigLIP) ,这证明了 HIVE 捕获复杂视觉细节的能力。此外,H IVE 在 Tiny-ImageNet 上的强大性能凸显了它在不同大 小和复杂性的数据集上的强大泛化能力。这些结果验 证了我们的分层交叉注意设计在增强不同分类任务的 视觉特征提取方面的有效性。

视觉语言模型评估。为了进一步评估分层预训练的好 处,我们评估了视觉编码器在视觉语言任务上与大型 语言模型(LLM)集成时的性能。由于使用 SigLIP 观 察到了一致的性能提升,我们在这些实验中仅关注基 于 SigLIP 的模型,以减少计算开销。

我们的自注意力(SA)和分层交叉注意力(HIVE )模型都遵循我们提出的用于视觉编码器训练的三阶 段预训练方法。对于最终的视觉语言模型(VLM)训 练阶段,我们采用 LLaVA [41] 中概述的训练程序,其 中 vi-

[Source page 7]

**表 1. 将我们提出的方法 HIVE 与基于自注意力的方法进行比较的各种基准的分类准确性 (%)。结果报告为 3 次运行的平均 ± 标 准差 (SD)。 Base 代表原始基础模型(CLIP 或 SigLIP),无需额外的 LLM 支持的预训练。 SA代表一种基于自注意力的视觉编 码器,具有LLM支持的预训练,而HIVE代表我们提出的基于交叉注意力的预训练框架。最好的结果以粗体显示。**

Method CIFAR-10 CIFAR-100 ImageNet-1K Tiny-ImageNet Food-101 Cars Pets Caltech-256

CLIP-based Models

Base 98.32±0.04 87.92±0.08 84.01±0.01 86.65±0.11 95.75±0.03 91.17±0.04 96.02±0.10 96.12±0.08

SA 98.37±0.01 87.93±0.06 84.14±0.02 86.51±0.04 95.77±0.03 91.04±0.13 95.98±0.05 96.27±0.10

HIVE 98.49±0.01 88.49±0.07 84.08±0.00 86.71±0.08 95.78±0.03 91.15±0.23 95.92±0.07 96.35±0.11

SigLIP-based Models

Base 98.43±0.01 90.08±0.11 85.99±0.02 82.27±0.20 96.55±0.01 94.86±0.15 96.76±0.04 97.27±0.09

SA 98.42±0.04 89.97±0.10 86.04±0.07 82.46±0.10 96.55±0.03 94.85±0.20 96.76±0.08 97.27±0.05

HIVE 98.45±0.04 90.19±0.15 86.06±0.02 82.48±0.05 96.56±0.03 95.09±0.19 96.78±0.02 97.33±0.11

从预训练编码器中提取的sual特征被作为token嵌入输 入到LLM中。 如表 2 所示,使用我们的分层交叉注意力框架预训 练视觉编码器可以显着提高视觉语言任务的性能。请 注意,MME 基准报告的分数代表感知和推理子任务的 总和。在所有评估基准中,HIVE 始终优于 SigLIP 基 线和 SA 模型。最实质性的改进是在视觉问答任务(G QA 和 OK-VQA)和 ScienceQA 中观察到的,这需要 强大的多模态推理能力。这些结果表明,分层特征集 成不仅增强了独立的视觉任务,而且还提高了法学硕 士处理和推理视觉信息的能力。

**表 2. 使用 SigLIP 对视觉语言任务进行基于法学硕士的评估 结果。 SA 和 HIVE 都遵循我们的视觉编码器三阶段预训练 方法。最后的 VLM 训练阶段遵循 LLaVA 中使用的程序。最 好的结果以粗体显示。**

Encoder MME GQA OK-VQA ScienceQA

Base 1296 57.74 48.78 62.34 SA 1263 57.69 46.19 59.56 HIVE 1298 58.05 51.01 63.12

## 4.3.梯度图可视化

为了理解分层交叉注意力如何影响优化,我们分析了 视觉编码器层的梯度流。该评估是通过定性可视化进 行的。

我们可视化梯度分布来检查模型的不同区域如何响 应反向传播。

图 2 显示了从第一个视觉编码器层到最后一个视觉编 码器层的梯度图。第一张图像显示了原始输入图像, 标题为“一位穿着全套骑行装备的骑马者骑在马上 -库存照片”。随后的图像说明了编码器层上的梯度分 布。 我们的结果表明,早期层中的梯度表现出更细粒度 的模式,这可以归因于我们的交叉注意力预训练策略 所实现的改进的特征细化。这种粒度使得模型能够更 好地捕获低级特征,增强分层交叉注意力的整体稳定 性和有效性。定性地,我们观察到早期层中这些独特 的局部模式与基线形成对比。虽然不是稳定性的明确 定量证明,但这种视觉证据表明,交叉注意目标成功 地迫使梯度流回早期视觉层,这是标准后期融合模型 中经常遇到的挑战。

## 4.4.注意力图可视化

我们分析模型交叉注意力层的注意力图,以检查分层 交互如何影响视觉特征选择。 HIVE 有效地利用了多 级特征,增强了法学硕士将视觉特征与生成的令牌保 持一致的能力。

我们的模型展示了灵活的注意力行为,动态适应细 粒度的细节和更广泛的语义概念。如图 3 所示,较低 层专注于特定区域,捕获纹理、边缘和精细的视觉线 索。相比之下,较高层显示出更加分散的注意力模式 ,反映了抽象和全局语义概念。这种行为源于梯度流 聚合,其中较低层通过连续的特征集成积累精致的视 觉线索。

在图 3 中,我们可视化提示中的五个采样标记:“a ”(广泛的焦点)、“words”、“today”、“cross” 和“logo”(更具体的目标)。早期层显示出局部的高 强度激活,反映了精确的特征提取

[Source page 8]

**图 2.从第一层到最后一层的渐变图可视化。第一张图片是原 始图片,标题为:“一位穿着全套骑行装备的骑马者骑在马 上 - 图库照片。”由于交叉注意力预训练,其余图像在早期 层中表现出更细粒度的梯度。**

![图 2](articles/a51/images/a51-007.png)

。随着深度的增加,注意力图变得更加分散,与更广 泛的视觉环境保持一致。这种逐步完善证明了 HIVE 在结合详细和抽象信息、提高视觉语言任务中的视觉 基础和可解释性方面的优势。

## 4.5.分层连接策略

我们通过简短的研究评估了分层交叉注意策略的效果 ,没有进行广泛的消融。 所有实验均使用 25% 连接密度,从初步观察中选择 ,以平衡性能和效率。在 CLIP 中,连接是均匀分布的 ,以利用其类标记进行语义聚合。在 SigLIP 中,它们 被应用于后面的层,由于没有类标记,这些层可以更 好地捕获分散的特征。

该策略在 CLIP 和 SigLIP 上都产生了强劲的性能。 虽然更密集的连接可能会带来轻微的收益,但 25% 的 设置有效地平衡了特征丰富度和计算成本。

## 4.6.运行时间和效率分析

我们使用 MobileLLM-350M 模型将分层交叉注意力框 架的训练效率与完整的自注意力基线进行比较。虽然 第 3.7 节介绍了理论复杂性,但我们提供了有关训练时 间和内存使用的实证结果。

分层交叉注意力提供了显着的效率提升,在每轮挂 钟训练时间上实现了 3× 加速,并减少了峰值 GPU 内 存消耗。

**图 3. 注意力图可视化展示了分层交叉注意力行为。 x 轴对应 于采样的令牌,而 y 轴表示从较低(顶部)到较高(底部) 层的编码器层。 HIVE 有效地集成了多级功能,较低层负责 特定细节,较高层产生更广泛、更抽象的激活。**

![图 3](articles/a51/images/a51-008.png)

提高了 55%,从而提高了大规模训练的可扩展性。

这些结果表明,分层交叉注意力提高了训练效率, 同时又不影响视觉语言性能。详细指标请参见附录 8.2 。

## 5. 结论

我们引入了 HIVE,这是一种分层交叉注意力框架,可 改进分类和视觉语言任务的视觉编码器预训练。通过 将多级特征直接集成到大型语言模型中,HIVE 绕过了 标准后期融合架构的限制,提高了性能,同时显着降 低了计算成本。我们的实证结果表明,HIVE 始终优于 自注意力基线,特别是在细粒度视觉识别和复杂的多 模态推理方面。在不牺牲表示能力的情况下实现了训 练时间和内存开销的大幅减少,凸显了 HIVE 作为高 效且可扩展的预训练解决方案的潜力。未来的工作将 探索将这种分层集成扩展到时间模态,例如视频语言 模型,并研究动态层选择以进一步优化跨模态效率。

[Source page 9]

## 致谢

## 这项工作得到了台湾国家科学技术委员会的支持(NS TC 114-2221-E-A49-157)。

## 参考

[1] Ibrahim Alabdulmohsin、小王、Andreas Steiner、Priya G oyal、Alexander D'Amour 和翟晓华。消除偏见:在多模式 学习中平衡数据有多有用? arXiv preprint arXiv:2403.04547 ,2024 年。3 [2] Ibrahim M Alabdulmohsin、Xiaohua Zhai、 Alexander Kolesnikov 和 Lucas Beyer。让生命体成形:计算 最优模型设计的缩放法则。 Advances in Neural Information Processing Systems, 36:16406–16425, 2023. 2 [3] J ean-Baptiste Alayrac, Jeff Donahue, Pauline Luc, Antoine Miec h, Iain Barr, Yana Hasson, Karel Lenc, Arthur Mensch, Katherin e Millican, Malcolm Reynolds, 等。 Flamingo:用于小样本学 习的视觉语言模型。 Advances in neural information processing systems, 35:23716–23736, 202 2. 1, 3 [4] 白金泽,白帅,杨树生,王世杰,谭思南,王鹏 ,林俊阳,周常,周景仁。 Qwen-vl:一种用于理解、本地 化的多功能视觉语言模型。 Text Reading, and Beyond, 2, 20 23. 2 [5] Alberto Baldrati、Marco Bertini、Tiberio Uricchio 和 Alberto Del Bimbo。结合基于剪辑的特征进行有效的条件和 组合图像检索。见 Proceedings of the IEEE/CVF conference on computer vision and pattern recognition,第 21466–21474 页,2022 年。 2 [6] Omer Bar-Tal、Dolev Ofri-Amar、Rafail Fridman、Yoni Kasten 和 Tali Dekel。 Text2live:文本驱动的分层图像和视频编辑。在 European conference on computer vi- sion,第 707-723 页。 施普林格,2022 年。3 [7] Andrei Barbu、David Mayo、Julia n Alverio、William Luo、Christopher Wang、Dan Gutfreund 、Josh Tenenbaum 和 Boris Katz。 Objectnet:一个大规模的 偏差控制数据集,用于突破对象识别模型的极限。 Ad-vances in neural information processing systems, 32, 2019. 2 [8 ] Lucas Beyer、Olivier J H ́enaff、Alexander Kolesnikov、Xia ohua Zhai 和 A ̈aron van den Oord。我们已经完成了 imagenet 的工作了吗? arXiv preprint arXiv:2006.07159, 2020. 3 [9] Lu cas Beyer、Pavel Izmailov、Alexander Kolesnikov、Mathilde Caron、Simon Kornblith、Xiaohua Zhai、Matthias Minderer 、Michael Tschannen、Ibrahim Alabdulmohsin 和 Filip Paveti c。 Flexivit:一种适用于所有贴片尺寸的型号。 Pro-ceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,第 14496–14506 页,2023 年。 3

[10] Lucas Beyer、Andreas Steiner、Andr ́e Susano Pinto、Alex ander Kolesnikov、Xiao Wang、Daniel Salz、Maxim Neuman n、Ibrahim Alabdulmohsin、Michael Tschannen、Emanuele B ugliarello 等。 Paligemma:用于传输的多功能 3b vlm。 arXiv preprint arXiv:2407.07726,2024.3

[11] Ting Chen、Simon Kornblith、Mohammad Norouzi 和 Geo ffrey Hinton。对比学习的简单框架

的视觉表征。在 International conference on ma-chine learning,第 1597-1607 页。 PMLR,2020。2 [12] Kath erine Crowson、Stella Biderman、Daniel Kornis、Dashiell Stan der、Eric Hallahan、Louis Castricato 和 Edward Raff。 Vqgan-clip:使用自然语言指导进行开放域图像生成和编辑。 European Con- ference on Computer Vision,第 88-105 页。 Sp ringer,2022。3 [13] Mostafa Dehghani、Basil Mustafa、Josip Djolonga、Jonathan Heek、Matthias Minderer、Mathilde Caron 、Andreas Steiner、Joan Puigcerver、Robert Geirhos、Ibrahim M Alabdulmohsin 等。 Patch n’pack:Navit,适用于任何宽 高比和分辨率的视觉转换器。 Advances in Neural Infor-mation Processing Systems,36:2252–2274,2023。3 [14]塔 尔凡·埃文斯,尼基尔·帕塔萨拉西,哈姆扎·梅尔齐克和奥利 维尔·赫纳夫。通过联合示例选择的数据管理进一步加速了多 模式学习。 Advances in Neural Information Processing Systems ,37:141240–141260,2024。3 [15] 范丽杰,迪利普·克里 希南,菲利普·伊索拉,迪娜·卡塔比和田永龙。通过语言重 写改进剪辑训练。 Advances in Neural Information Processing Sys- tems, 36:35544 –35575, 2023. 3 [16] Enrico Fini, Mustafa Shukor, Xiujun Li, Phi lipp Dufter, Michal Klein, David Haldimann, Sai Aitharaju, Victo r Guilherme Turrisi da Costa, Louis B ́ethune, Zhe Gan, 等。大型 视觉编码器的多模态自回归预训练。 arXiv preprint arXiv:2411.14402,2024 年。1,2,3 [17] 凯文·弗 兰斯、丽莎·索罗斯和奥拉夫·维特科斯基。 Clipdraw:通过 语言图像编码器探索文本到绘图的合成。 Advances in Neural Information Processing Sys- tems, 35:5207– 5218, 2022. 3 [18] 何凯明、陈欣蕾、谢赛宁、李阳浩、Piotr Doll ́ar 和 Ross Girshick。屏蔽自动编码器是可扩展的视觉学 习器。 Proceedings of the IEEE/CVF conference on computer vision and pattern recognition,第 16000–16009 页,2022 年。 2 [19] Baoshuo Kan、Teng Wang、Wenpeng L u、Xiantong Jen、Weiliguan 和 Feng Cheng。针对通用视觉语 言模型的知识感知提示调整。见Proceed-ings of the IEEE/CVF International Conference on Com-puter Vision,第15670-15680页,2023年。3 [20] Bo Li,Yuan han Zhang,DongGuo,RenruiZhang,FengLi,HaoZhang,K achenZhang,PeiyuanZhang,YanweiLi,Zi-weiLiu,et al。 L lava-onevision:轻松的视觉任务转移。 arXiv preprint arXiv:2408.03326, 2024. 2, 4, 5 [21] 李锋,张仁 瑞,张浩,张远汉,李波,李伟,马泽君,李春元。 Llava-n ext-interleave:处理大型多模态模型中的多图像、视频和 3D 。 arXiv preprint arXiv:2407.07895, 2024. 4, 5 [22] 李俊楠、李 东旭、Silvio Savarese 和 Steven Hoi。 Blip-2:使用冻结图像 编码器和大型语言模型引导语言图像预训练。 In-ternational conference on machine learning,第 19730–19742 页。PMLR,2023. 1, 3 [23]Haotian Liu、Chunyuan Li、Qingy ang Wu 和 Yong Jae Lee。视觉指令调整。 Advances in neural information processing systems,36,2024. 6

[Source page 10]

[24] 刘泽春,赵长生,Forrest Iandola,赖晨,田远东,Igor Fedorov,熊云阳,Ernie Chang,石阳阳,Raghuraman Krishn amoorthi,等。 Mobilellm:针对设备上的用例优化数十亿个 参数语言模型。在 Forty-first International Confer-ence on Machine Learning,2024 年。 6 [25] 我洛什奇洛夫。 解耦权重衰减正则化。 arXiv preprint arXiv:1711.05101, 2017. 6, 2, 3 [26] 卢浩宇, 刘文, 张波, 王秉轩, 董凯, 刘波, 孙景祥, 任 同正, 李卓书, 杨浩, 等. Deepseek-vl:实现现实世界视觉-语言 理解。 arXiv preprint arXiv:2403.05525, 2024. 2, 4, 5 [27] Jiase n Lu、Christopher Clark、Sangho Lee、Zichen Zhang、Savya Khosla、Ryan Marten、Derek Hoiem 和 Aniruddha Kembhavi 。 Unified-io 2:使用视觉语言、音频和动作扩展自回归多模 态模型。见Proceed-ings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,第26439–26455页,2024年。 2 [28] Ziya ng Luo,Pu Zhao,Can Xu,Xiubo Geng,Tao Shen,Chongy ang Tao,Jing Ma,Qingwei Lin和Daxin Jiang。 Lexlip:用于 大规模图像文本稀疏检索的词典瓶颈语言图像预训练。见 Proceedings of the IEEE/CVF international conference on computer vision,第1 1206-11217页,2023年。2 [29] Xing Nie,Bolin Ni,Jianlong Chang,Gaofeng Meng,Chun-lei Hu,Shiming Xiang,和 Qi Tian。专业调优:视觉任务的统一提示调优。 IEEE Transactions on Cir-cuits and Systems for Video Technology, 2023. 1, 3 [30] 潘婷,唐 璐璐,王新龙,单世光。通过提示标记任何内容。在 European Conference on Computer Vision,第 330-348 页。 Sp ringer, 2025. 2, 3 [31] Alec Radford、Jong Wook Kim、Chris H allacy、Aditya Ramesh、Gabriel Goh、Sandhini Agarwal、Giri sh Sastry、Amanda Askell、Pamela Mishkin、Jack Clark 等。 从自然语言监督中学习可迁移的视觉模型。在 International conference on machine learning 中,第 8748–8763 页。 PMLR,2021。2 [32] Aditya Ramesh、Prafulla Dhariwal 、Alex Nichol、Casey Chu 和 Mark Chen。具有剪辑潜在特征 的分层文本条件图像生成。 arXiv preprint arXiv:2204.06125, 1 (2):3, 2022. 2 [33] Razieh Rezaei、Masoud Jalili Sabet、Jindo ng Gu、Daniel Rueckert、Philip Torr 和 Ashkan Khakzar。学 习视觉提示来引导视觉转换器的注意力。 arXiv preprint arXiv:2406.03303, 2024. 2 [34] Aneeshan Sain、 Ayan Kumar Bhunia、Pinaki Nath Chowdhury、Subhadeep Kol ey、Tao Xiang 和 Yi-Zhe Song。用于所有零样本基于草图的 图像检索的剪辑,无论细粒度与否。见 Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,第2765–2775页 ,2023年。 2 [35] Bowen Shi,Peisen Zhao,Zichen Wang,Y uhang Zhang,Yaoming Wang,Jin Li,Wenrui Dai,Junni Zo u,hongkai Xiong,Qi Tian,et al。 Umg-clip:用于开放世界 理解的统一多粒度视觉通才。在 European Conference on Computer Vision,第 259-277 页。施普林格,2 024. 3

[36] 孙权,崔玉峰,张晓松,张帆,于其英,王越泽,饶永 明,刘晶晶,黄铁军,王新龙。生成多模态模型是上下文学 习器。见Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,第1 4398–14409页,2024年。2 [37] Zeyi Sun, Ye Fang, Tong Wu, Pan Zhang, Yuhang Zang, Shu Kong, Yuanjun Xiong, Dahua Lin , and Jiaqi Wang。 Alpha-剪辑:剪辑模型专注于您想要的任 何地方。 Pro-ceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,第 13019–13029 页,2024 年。 2 [38 ] 童胜邦,刘壮,斋月香,马一,Yann LeCun,谢赛宁。睁 大眼睛?探索多模式 LLMS 的视觉缺陷。见Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,第9568–9578页,2024年。3 [39] Peng Wang,S huai Bai,Sinan Tan,Shijie Wang,Zhihao Fan,Jinze Bai,K eqin Chen,Xuejing Liu,Jialin Wang,Wenbin Ge,等。 Qw en2-vl:增强视觉语言模型在任何分辨率下对世界的感知。 arXiv preprint arXiv:2409.12191, 2024. 2, 3 [40] 王文轩,孙权 ,张凡,唐业鹏,刘静,王新龙。扩散反馈有助于剪辑看得 更清楚。 CoRR, 2024. 3 [41] 徐国伟,金鹏,李浩,宋一兵, 孙立超,袁莉。 Llava-o1:让视觉语言模型逐步推理。 arXiv preprint arXiv:2411.10440, 2024. 2, 6, 1 [42] 姚瀚涛,张 睿,徐长生。 Tcp:用于视觉语言模型的基于文本的类感知 提示调整。 Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,第 23438–23448 页,2024 年 。 3 [43] Jiahui Yu、Zirui Wang、Vijay Vasudevan、Legg Yeu ng、Mojtaba Seyedhosseini 和 Yonghui Wu。 Coca:对比字幕 是图像文本基础模型。 arXiv preprint arXiv:2205.01917,202 2。2 [44] 翟晓华,Basil Mustafa,Alexander Kolesnikov,Luc as Beyer。语言图像预训练的 Sigmoid 损失。见 Proceedings of the IEEE/CVF International Conference on Computer Vision,第 11975–11986 页,2023. 2, 1 [45] Kaiy ang Zhou、Jingkang Yang、Chen Change Loy 和 Ziwei Liu。 学习提示视觉语言模型。 In-ternational Journal of Computer Vision, 130(9):2337–2348, 2022 . 1, 3

[Source page 11]

## 大语言模型视觉编码器的分层预训练

## 补充材料

## 6. 分层预训练与级联预训练

在本节中,我们比较视觉编码器的分层和级联预训练 方法,强调它们对梯度传播和特征集成的影响。

分层预训练分层预训练在视觉编码器和 LLM 的多层之 间建立了直接交叉注意力。通过跨不同抽象级别的梯 度流,这种方法保留了细粒度的信息,同时允许更深 的层来细化高级表示。因此,分层预训练可以促进更 好的特征传播并提高整体模型收敛性。

级联预训练相比之下,级联预训练遵循顺序学习过程 ,其中只有视觉编码器的最后一层与 LLM 交互。这种 方法降低了计算复杂性,但会导致早期层中的梯度信 号衰减。因此,较低层的特征无法有效地融入模型中 ,这可能会限制需要详细视觉理解的任务的性能。

主要观察结果如图 4 所示,分层预训练提供了卓越的 梯度流,从而实现更好的优化和改进的特征学习。级 联方法虽然计算效率更高,但可能会阻碍有效利用低 级和中级视觉特征的能力。

我们的实验结果(第 4 节详细介绍)表明,分层预 训练显着提高了分类准确性,特别是对于需要细粒度 特征对齐的视觉语言任务。这些发现表明,分层交叉 注意力是将视觉编码器与法学硕士集成的更有效策略 。

## 7. 超参数

预训练我们在表 3 中概述了 HIVE 预训练期间使用的 优化超参数和数据增强。对于标记化,我们采用 SigLI P [44] 使用的标记生成器并截断任何长度超过 77 个标 记的文本。

分类器微调表4详细介绍了分类器微调过程中使用的优 化超参数。对于所有实验,我们在冻结的预训练视觉 编码器之上训练一个轻量级分类器来评估

学到的视觉表征。这确保了不同预训练方法之间的公 平比较。

针对视觉语言任务的 VLM 微调对于视觉语言模型评估 ,我们采用基于 LLaVA [41] 框架的两阶段微调过程:

• 第一阶段:连接器培训。我们训练连接器模块,将 视觉编码器的输出与 LLM 令牌空间对齐,同时保持 视觉编码器和 LLM 冻结。

• 第二阶段:法学硕士微调。我们冻结视觉编码器并 在下游视觉语言数据集上训练法学硕士,以完善模 型的推理能力。 表 5 详细介绍了两个阶段使用的超参数。

## 8. 计算效率

与自注意力方法相比,我们评估了分层交叉注意力的 计算效率。表 6 列出了模型预训练期间测得的训练成 本和内存开销。

我们的方法通过仅将交叉注意力应用于 25% 的视觉 编码器层,从而显着减少了参与标记的数量,从而提 高了效率。尽管计算成本降低了,我们的模型在分类 和视觉语言任务中始终优于基于自注意力的模型(参 见第 4.2 节)。

这些结果凸显了我们的方法的效率优势,尽管训练 期间的计算成本较低,但该方法仍实现了性能的提高 。

## 8.1.计算复杂度分析

在本节中,我们分析了分层交叉注意力与完全自注意 力相比的计算复杂性,特别是在视觉语言模型(VLM )的背景下。自注意力机制广泛用于视觉语言预训练 ,但在处理高维视觉输入时会带来显着的计算开销。 所提出的分层交叉注意机制通过有选择地将多级视觉 特征集成到大语言模型(LLM)中,减少冗余计算, 提供了更有效的替代方案。

自注意力复杂性在标准视觉语言模型中,自注意力应 用于整套视觉和文本标记。给定输入图像 I ∈RH×W ×C,视觉编码器将其标记为 Nv 视觉标记, 其中

[Source page 12]

## Hierarchical Pre-Training of Visual Encoder Cascaded Pre-Training of Visual En编码员

Stronger gradient signal Attenuated gradient signal

**图 4. 视觉编码器的分层和级联预训练方法的比较。分层预训练(左)建立了跨多个层的直接交叉注意力,从而实现更强的梯度 传播和更好的特征集成。级联预训练(右)将交互限制在最后一层,导致梯度信号衰减和层次特征学习较弱。**

![图 4](articles/a51/images/a51-009.png)

**表 3. 预训练用于三阶段预训练过程使用的超参数 d 在蜂巢中。**

Stage Stage 1 (Projector) Stage 2 (Projector + LLM) Stage 3 (Full Model)

Optimizer Fully decoupled AdamW [25] Optimizer Momentum β1 = 0.9, β2 = 0.999 β1 = 0.9, β2 = 0.95 β1 = 0.9, β2 = 0.95 Peak learning rate 1 × 10−3 2 × 10−5 2 × 10−6

Minimum learning rate 1 × 10−4 2 × 10−6 0 Weight decay 0 0 0 Batch size 256 256 1024 Epoch 1 2 1 Gradient clipping 1.0 10.0 10.0 Warmup iterations 70 140 18 Total iterations 2326 4652 581 Learning rate schedule Cosine decay [25]

## Nv = HW/P2 和 P 是补丁大小。代币总数由下式给 出:

## N = Nv + Nt

## 其中 Nt 是文本标记的数量。 LLM 中完全自注意力的复杂度为:

## 其中: - Ll 是 LLM 中变压器层的数量, - N 2/2 源 自自我中的因果掩蔽

## 注意力,防止未来的标记被关注, - d 是隐藏维度, -第二项 O(LlNd2) 对应于处理转换器层中所有标记的 MLP 复杂度。

## 对于高分辨率图像,这个二次项 N 2 和大量的 MLP 计算成为重要的瓶颈,使得大规模视觉语言预训练的 完全自注意力成本高昂。

## 分层交叉注意复杂性所提出的分层交叉注意机制减少 了复杂性

[Source page 13]

**表 4. HIVE 和基线的分类器微调超参数。**

Config Setting

Optimizer AdamW [25] Optimizer Momentum β1 = 0.9, β2 = 0.999 Peak learning rate grid 2 × 10−4

Minimum learning rate 0 Weight decay 0.01 Batch size 512 Gradient clipping 3.0 Warmup epochs 1.5 Learning rate schedule Cosine decay

Augmentations

RandomResizedCrop Scale [0.4, 1.0] Ratio [0.75, 1.33] Interpolation Bicubic RandomHorizontalFlip p = 0.5 ColorJitter Brightness 0.2 Contrast 0.2 Saturation 0.2 Hue 0

**表 5. 视觉语言 t 上 VLM 微调的超参数 问道。**

Config Stage 1 (Connector Training) Stage 2 (LLM Fine-Tuning)

Optimizer AdamW [25] AdamW [25] Optimizer Momentum β1 = 0.9, β2 = 0.999 β1 = 0.9, β2 = 0.999 Peak learning rate 1 × 10−3 2 × 10−5

Minimum learning rate 0 0 Weight decay 0 0 Batch size 256 64 Gradient clipping 1.0 1.0 Warmup iterations 66 347 Total iterations 2180 11540 Learning rate schedule Cosine decay Cosine decay

**表 6. self-attention 和 HIVE 之间的计算效率比较。值是相对 于自注意力基线报告的。**

## Method Relative Efficiency

Training Cost (TFLOPs) Self-Attention 1.0× HIVE (Ours) 0.14×

Memory Overhead Self-Attention 1.0× HIVE (Ours) 0.8×

## putational cost by restricting interactions to a subset of vi-

sion 编码器层并选择性地将多级特征集成到 LLM 中。 分层交叉注意力不是在每一层处理所有 Nv 视觉标记, 而是对来自视觉编码器的信息层的子集 S 进行操作, 每个层都包含减少的特征表示。

## 由于视觉标记不由 LLM 的 MLP 层处理,因此这种 设计可以节省大量成本。 分层交叉注意力的复杂度为:

O � LlLsd2 + LlNtd2� (5)

## 其中: - Ls 是选定的有助于交叉注意力的视觉编码 器层的数量, - Nt 是仍然通过 LLM 的 MLP 层的文本 标记的数量。

## 从 Ls ≪Nv 开始,分层交叉注意力避免了

[Source page 14]

在完全自注意力中看到的视觉标记的二次爆炸并消除 了冗余的 MLP 计算。

比较和权衡与完全自注意力相比,分层交叉注意力显 着降低了计算开销,同时在下游视觉任务中保持强大 的性能。表 7 总结了复杂性比较。

**表 7. 视觉语言模型中完全自注意力和分层交叉注意力之间的 计算复杂度比较。**

## Method Complexity

Self-Attention (Causal) O � Ll N2d 2 + LlNd2�

Cross-Attention (Causal) O(LlLsd2 + LlNtd2)

完全自注意力提供了最大的特征交互,但由于其与 视觉标记数量和大量 MLP 计算的二次缩放,对于高分 辨率视觉语言任务来说变得不切实际。这会导致较高 的计算成本和内存开销,从而限制了可扩展性。

相比之下,分层交叉注意力选择性地将多层次视觉 特征集成到LLM中,减少了冗余计算并显着降低了计 算要求。通过绕过 LLM 的 MLP 层来获取视觉标记, 分层交叉注意力可以实现大量节省,同时在视觉和多 模式任务中保持强劲的性能。实验结果表明,交叉注 意力在细粒度和大规模分类基准上取得了优异的性能 ,增强了其在下游视觉任务中的有效性。

## 8.2.运行时间和效率分析

与使用 LLaVA 1B 模型预训练的完整自注意力基线相 比,我们根据经验评估了分层交叉注意力框架的计算 效率。虽然理论复杂性在第 8.1 节中讨论,但在这里我 们测量实际的运行时间和内存使用情况以证明实际的 可扩展性。

实验设置我们测量五次运行的以下平均指标:

• Wall-clock training time:每个训练周期的持续时间。 • Memory consumption:训练期间 GPU 内存使用峰值 。所有评估都使用相同的训练参数和批量大小,确保 公平比较。

训练时间比较 表 8 总结了平均训练周期持续时间。分 层交叉注意力通过限制与选定编码器层的交互来显着 减少训练时间。

**表 8. 每个 epoch 的平均挂钟训练时间。分层交叉注意力比自 注意力提供了显着的加速。**

Model Training Time (min/epoch) Speedup

Self-Attention 240 -Cross-Attention 70 3.43×

内存消耗 训练期间的峰值 GPU 内存消耗如表 9 所示。 我们的方法通过减少令牌级计算来显着降低内存需求 。

**表 9. 训练期间 GPU 内存使用峰值。分层交叉注意力大大减 少了内存开销。**

Model Peak Memory (GB) Reduction

Self-Attention 54.2 -Cross-Attention 22.03 59.3%

## 9. 梯度和注意力图可视化

在本节中,我们提出梯度流和注意力图的定性可视化 ,以说明分层交叉注意力对特征提取和对齐的影响。

**图 5 至图 11 显示了各种示例图像的梯度图可视化。每 个图都显示原始输入(最左边的图像),然后是从视 觉编码器的第一层到最后一层的连续层上可视化的梯 度图。**

![图 5](articles/a51/images/a51-010.png)

观察结果。与自注意力模型相比,HIVE 产生更尖锐、 更结构化的梯度分布。在早期层中,渐变是高度精细 的,可以有效地捕获精细的视觉细节,例如纹理、边 缘和对象边界。随着网络的加深,梯度逐渐变宽,重 点关注更高级别的语义区域。这种行为反映了 HIVE 交叉注意力机制的层次性质,其中低级特征被保留, 而更高级别的层捕获更抽象的概念。

改进的梯度流在复杂场景中尤其明显,其中对象、 文本和运动提示等关键视觉元素得到有效强调。这

[Source page 15]

结构化梯度传播有助于 HIVE 在训练过程中增强稳定 性并改进视觉表示学习。

结论。这些可视化突出了 HIVE 通过在编码器层之间 有效分配梯度来促进稳定梯度流的能力。观察到的特 征细化和梯度稳定性方面的改进与 HIVE 在视觉语言 和分类基准方面的增强性能相一致。

**图 5. 示例 1 的梯度图可视化:“周三发生袭击后,调查人员 和记者聚集在该人的汽车周围。”梯度强调在早期层中具有 尖锐、局部激活的个人和车辆。**

**图 12、13 和 14 显示了 HIVE 交叉注意力层生成的注 意力图的可视化。与自注意力方法相比,HIVE 的交叉 注意力实现了更清晰、更有意义的激活,从而改善了 t oken 到区域的对齐。**

![图 12](articles/a51/images/a51-004.png)

在图 12 中,对应标题“调查员和记者在周三发生袭 击后聚集在人员汽车周围”,HIVE 有效地突出了汽车 和周围人员等关键元素。对这些主题的集中关注说明 了 HIVE 在复杂环境中捕获关键语义细节的能力。

**图 13 对应的标题“咖啡馆户外用餐区靠在桌子上的 彩色塑料和铝制椅子”显示了 HIVE 隔离不同物体( 尤其是椅子和桌子)的能力。重点交流**

![图 13](articles/a51/images/a51-005.png)

**图 6. 示例 2 的渐变图可视化:“咖啡馆户外用餐区靠在桌子 上的彩色塑料和铝制椅子。”早期的层突出了细粒度的细节 ,例如椅子边缘,而较深的层则强调更广泛的场景结构。**

![图 6](articles/a51/images/a51-011.png)

**图 7. 示例 3 的梯度图可视化:“在春季比赛期间,人对防守 者采取了行动。” HIVE 捕捉动态运动线索,重点关注运动 员和防守者。**

![图 7](articles/a51/images/a51-012.png)

动机与场景的核心视觉特征相一致,强调 HIVE 改进 的对象定位。 在图 14 中,对应标题“在春季比赛期间,人对防守 队员采取了行动”,HIVE 有效地强调了运动员的移动 和周围的球员。这一行为凸显了 HIVE 的实力

[Source page 16]

**图 8. 示例 4 的梯度图可视化。HIVE 保持对关键视觉特征的 精细关注,从而改善梯度流。**

![图 8](articles/a51/images/a51-013.png)

**图 9. 示例 5 的梯度图可视化。增强的梯度稳定性可以在早期 层中实现更清晰的特征细化。**

![图 9](articles/a51/images/a51-014.png)

## 捕捉动态视觉线索并区分动作驱动场景中的关键元素 。

结论。这些可视化说明 HIVE 的交叉注意力机制有效 地整合了低级和高级视觉特征。通过动态关注任务相 关区域,HIVE 增强了视觉基础,提高了复杂视觉场景 的性能

**图 10.示例 6 的梯度图可视化。HIVE 始终强调跨编码器层的 有意义的视觉元素。**

![图 10](articles/a51/images/a51-002.png)

**图 11. 示例 7 的梯度图可视化。稳定的梯度传播确保跨层次 层的有效视觉特征学习。**

![图 11](articles/a51/images/a51-003.png)

## 在静态和动态环境中。

[Source page 17]

**图 12.示例 1 的注意力图可视化:“周三发生袭击后,调查人员和记者聚集在某人的汽车周围。” HIVE 强调汽车和周围个体 等关键元素,展示了改进的语义定位。**

**图 13. 示例 2 的注意力图可视化:“咖啡馆户外用餐区靠在桌子上的彩色塑料和铝制椅子。” HIVE 以更清晰的焦点突出显示 椅子和桌子,从而增强对象级定位。**

**图 14.示例 3 的注意力图可视化:“在春季比赛期间,人对防守者采取了行动。” HIVE有效地突出了运动员的动作和周围的运 动员,提高了对动态元素的关注。**

![图 14](articles/a51/images/a51-006.png)
