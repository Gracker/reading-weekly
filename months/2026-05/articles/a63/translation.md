
[Source page 1]

超越 LoRA 与完全微调:LLM 适应的梯度引导优化 器路由

唐浩占1,2,朱秀琪1,∗张馨音1,∗李博勋3维吉尼亚·史密斯 1郭凯文1,

1卡内基梅隆大学2清华大学3Infinigence AI

抽象的

最近关于微调大型语言模型的文献凸显了一场根本性的争论。虽然完全微 调 (FFT) 提供了高熵知识注入所需的表征可塑性,但低秩适应 (LoRA) 可以 匹配或超越 FFT 性能,因为许多任务只需要低秩空间中的更新,并受益于 LoRA 的额外正则化。通过对不同任务(SQL、医学 QA 和反事实知识)和 不同语言模型(Gemma-3-1B、Qwen2.5-1.5B 和 Qwen2.5-3B)的实证评估 ,我们验证了这两种趋势,并证明仅依赖任一静态架构在结构上都是有限 的。为了应对这一挑战,我们提出了 LoRA 和 Full (MoLF) Fine-Tuning 的 混合,这是一个统一的框架,可以在两种训练机制之间进行连续导航。 Mo LF 在优化器级别动态路由 FFT 和 LoRA 之间的更新,以确保在整个训练过 程中两位专家都能获得准确的梯度信号,从而产生稳定的训练动态。对于 内存受限的环境,我们还引入了 MoLF-Efficient,它会冻结基本权重,并且 仅在一对可能不同级别的 LoRA 专家之间路由更新。我们的评估表明,在 所有设置中,MoLF 都比 FFT 和 LoRA 的更好方法有所改进或保持在 1.5% 之内,而 MoLF-Efficient 在 Fact 上比之前的自适应 LoRA 方法高出 20%, 在 Med 和 SQL 上比之前的自适应 LoRA 方法高出 9%。我们的代码在 https ://github.com/11785T23/molf.git 上开源。

## 1 简介

微调预训练大型语言模型 (LLM) 是一种标准范例,可在下游 NLP 任务上产生强大的性能 [1, 2,3,4]。然而,由于法学硕士的参数容量远远超过微调数据集中有限的示例数量,有效的微 调具有挑战性。这在表征可塑性和泛化之间造成了紧张,激进的优化可能会导致过度拟合或 降低预训练表征的性能 [5, 6]。控制这种结构的一个自然轴是微调更新本身的参数化 [7, 8]。

在这个领域,一个基本但尚未解决的问题是完全微调(FFT)还是低秩适应(LoRA)[9]更 有效。人们普遍认为 FFT 由于其更高的容量,应该比 LoRA 具有更高的精度。因此,LoRA 的扩展通常旨在通过混合具有共同等级的多个 LoRA 模块 [10, 11] 或在整个训练过程中调整 模块的等级来提高其有效等级 [12, 13, 14]。然而,经验证据表明,原始容量并不是性能的唯 一因素,低秩约束可以充当正则化器,使

∗These authors contributed equally. Corresponding authors: hztang801@gmail.com, kkuo2@andrew.cmu.edu.

Preprint.

a rX

iv

.C L

M

a y

[Source page 2]

**图 1:我们的实证评估揭示了微调中的结构性权衡:FFT 在高熵事实领域表现出色,而 LoR A 提供了在适应过程中保留预训练推理所需的正则化。 LoRA 和 Full (MoLF) 框架的混合在 优化器级别动态路由全参数和低秩路径之间的更新:将稀疏性转移到优化步骤可确保每位 专家在整个训练过程中接收全批次梯度信号。**

![图 1](articles/a63/images/a63-001.png)

LoRA 的性能优于 FFT [9, 15]。总之,这些工作表明依赖单一静态架构在结构上是有限的, 从而激发了可以利用两者优势的解决方案。

为此,我们提出了 LoRA 和完全微调 (MoLF) 的混合,可同时训练 FFT 和 LoRA 专家。与之 前的 PEFT 混合或自适应 LoRA 方法 [10, 12] 不同,MoLF 保持专家参数完整并在专家级别 稀疏参数 updates;所有专家都参与每一次前向和后向传递。因此,参数空间和优化器状态 在整个训练过程中保持固定,避免了自适应排名方法在提升排名时产生的冷启动 AdamW 时 刻,并且每个专家都会从整个批次中积累梯度统计数据,随着每个专家的重要性发生变化, 产生稳定的训练动态。

对于内存受限的设置,我们还提出了 MoLF-Efficient (MoLF-E),它放弃了 FFT 专家并在一 对 LoRA 专家之间路由更新。 MoLF-E 继承了 MoLF 的训练一致性优势,同时以全参数表 达能力换取减少的内存占用。总之,我们的贡献是:

1. 我们在 9 个设置中广泛调整 FFT 和 LoRA,其中我们在 3 个数据集(CounterFact、 MedMCQA 和 Text-to-SQL)上微调 3 个 LLM(Gemma-3-1B、Qwen2.5-1.5B、Qwen2. 5-3B)。我们的结果表明,方法和排名的最佳选择因设置而异,这表明方法不应简单 地寻求最大化架构的有效排名。 2.我们提出MoLF,它将FFT和LoRA统一在专家混合 框架内。 MoLF 对 FFT 和 LoRA 专家进行微调,同时根据基于动量和容量感知的专家 评分函数系统地限制更新。在 3 个基准数据集和 3 个 LLM 架构中,MoLF 的性能始终 优于最佳基线(FFT 或 LoRA)或在 1.5% 以内。 3. 我们提出 MoLF-E,一种内存高效 的变体,它冻结基本模型并在一对 LoRA 专家之间路由更新。在可比较的参数预算下 ,MoLF-E 始终优于现有的自适应排名方法,与性能最低的基线方法相比,Fact 的性 能提高了 20% 以上。

## 2 相关工作

FFT 与 LoRA。先前的工作表明,预训练的 LLM 微调发生在低维子空间中,这解释了为什 么 LoRA 非常有效 [9,16,17]。后续工作试图通过模仿 FFT 或提高 LoRA 的有效等级来进一 步改进 LoRA [11,18,19,20]。两种方法之间的实证比较得出了混合的结论:一些工作发现 Lo RA 匹配或超过 FFT,低秩约束充当隐式正则化器,可以减轻遗忘并减少 RLHF 期间对显式 KL 惩罚的依赖 [9,15,21,22]。相反,其他工作发现 FFT 优于 LoRA,特别是在指令调优和知 识密集型设置中 [23, 24]。除了原始精度之外,FFT 和 LoRA 的学习解决方案结构以及对分 布偏移的鲁棒性也有所不同 [15, 25]。

2

[Source page 3]

自适应 LoRA。 LoRA 是一种参数高效微调 (PEFT) 方法,它将可训练的低秩矩阵注入到冻 结的基础模型中 [9]。尽管其效率很高,但 LoRA 对排名的选择很敏感,这激发了一系列使 用重要性分数(例如参数或梯度范数)来跨层动态提升或修剪排名组件的方法的工作[12,13, 14,26]。类似的方法系列采用更细粒度的方法,将 LoRA 更新分解为 1 级组件,并通过稀疏 正则化、元学习或基于重要性的修剪有选择地对它们进行门控或路由 [27,28,29]。最后,相 关工作旨在生成对推理时的排名截断具有鲁棒性的 LoRA 模块 [30, 31]。

PEFT 混合物。专家混合 (MoE) 模型维护多个并行子网络(专家)并将每个输入路由到它们 的子集 [32, 33]。一些作品将 PEFT 与 MoE 式路由相结合,将每个 LoRA 适配器视为专家。 这些作品的动机是两个相关但不同的目标。首先,单个固定等级适配器的容量有限,而通过 适配器池进行路由可以以较低的额外计算成本增加此容量[10,34,35]。其次,当尝试专注于 多个领域时,共享 LoRA 会遭受梯度冲突和负迁移。因此,路由允许个别专家专注于每个领 域或任务 [36,37,38,39]。然而,所有这些方法都以低等级约束为给定,并关注如何在同等约 束的专家之间进行最佳分配或路由。相比之下,MoLF 假设一个满秩搜索空间,并让数据确 定如何限制该空间内的更新以最大化性能。

总体而言,之前的工作并未充分利用 FFT/LoRA 张力本身。 MoLF 通过混合 FFT 和 LoRA 专家并稀疏化参数 updates 而不是专家参数来解决这个问题;所有专家都对每次前向传递做 出贡献,并不断累积梯度统计数据,从而比截断或门控专家的方法产生更稳定的动态。

## 3 理解微调动力学:实证分析

最近的文献对法学硕士的微调动态提出了两种相互矛盾的观点。其中一行[9,16,17]认为有意 义的权重更新驻留在低秩子空间中,使得低秩适应(LoRA)不仅是一种有效的近似,而且 是避免过度参数化的理论上的最佳近似。一条竞争路线 [15] 认为,无约束完全微调 (FFT) 对于复杂任务来说更强大,结论是 “LoRA Learns Less and Forgets Less”:LoRA 在注入高熵 知识时遇到容量瓶颈,但相同的低秩约束也可以充当保护性正则器,防止 FFT 的破坏性高 秩更新。

为了系统地解决这一争议,我们在不同的任务和模型规模上对 FFT 和 LoRA 进行了实证评 估。我们的设置包括 Google Gemma-3-1B、Qwen2.5-1.5B 和 Qwen2.5-3B,在因其不同内在 维度而选择的数据集上进行评估:事实知识 (CounterFact [40])、医学 QA (MedMCQA [41]) 和文本到 SQL (Gretel 合成文本到 SQL [42])。在对学习率、调度程序和 LoRA 排名 (r ∈{8, 16, 32, 64, 128}) 进行严格的超参数扫描后,我们在表 1 中报告了每个设置的最佳结果。我 们在附录 A.2 中包含了超参数扫描的详细信息。

**表 1:微调性能基准。单元格是事实的功效得分 (%) 以及 Med 和 SQL 的准确性 (%),四舍 五入到小数点后两位。每行中的最佳分数以粗体显示,与最佳分数相差 1.5% 以内的任何分 数均以蓝色突出显示。**

Benchmark Model FFT LoRA (r = 8) LoRA (r = 16) LoRA (r = 32) LoRA (r = 64) LoRA (r = 128)

Fact Gemma-1B 65.50 60.05 60.77 60.49 54.43 54.63 Qwen-1.5B 74.95 68.39 69.05 65.89 65.34 70.78 Qwen-3B 76.54 70.56 66.88 61.32 65.08 70.85

Med Gemma-1B 42.15 40.90 42.10 43.65 46.09 46.19 Qwen-1.5B 55.39 54.03 54.48 54.46 55.99 57.66 Qwen-3B 59.55 58.95 59.96 60.67 60.84 61.85

SQL Gemma-1B 72.76 71.82 71.93 71.77 71.68 71.26 Qwen-1.5B 74.81 73.95 74.20 74.39 74.02 73.98 Qwen-3B 75.06 75.23 74.97 74.97 74.17 74.42

3

[Source page 4]

我们的结果分离了三种不同的微调机制,从数学上合理化了文献中的两种观点。令 Wbase ∈Rd×k 为预训练权重,∆W ∗= �min(d,k) i=1 σiuivT i 为通过奇异值分解更新的最佳权重 。

• 事实(容量瓶颈:“LoRA Learns Less”): FFT 在所有模型中严格控制 LoRA。事实注入需要记忆高熵、近乎正交的实体关联 ,从而产生 ∆W ∗ 的重尾内在维度。根据 Eckart-Young-Mirsky 定理 [43, 44],任何 秩 r 近似 BA 都会产生由截断尾部能量 ∥∆W ∗−BA∥2 F ≥�

i>r σ2 i 下界的误差,该 误差在重尾下很大,而无约束 FFT 可以准确表达 ∆W ∗。这个界限纯粹是代表性的 ,并不意味着 r 的单调改进,因为更高的秩同时提高了代表性上限并削弱了有限训 练集上的隐式谱正则化。表 1 证实了定性声明:在所有三个模型中,每个扫描 LoR A 排名在 Fact 上都落后 FFT 至少 4.17%,尽管最小化这一差距的排名是非单调的。

• Med(谱正则化:“LoRA Forgets Less”): 高阶 LoRA 系统性地优于 FFT。医学 QA 需要适应复杂的格式,同时严格保留预先 训练的推理。我们将经验梯度建模为 G = Gtask + Gnoise,其中 Gnoise 是高阶、近似 各向同性的涨落。 FFT 直接应用 −ηG,激进地改变正交维度并导致灾难性遗忘。 在 LoRA 因子上的普通 SGD 下,BnewAnew − BA 的一阶展开产生 ∆Weff ≈−η(BBT G + GAT A) + O(η2),这是一个有秩有界的线性映射,它将有 效更新限制为从左侧到 col(B) 和从右侧到 row(A)(当 B 和 A⊤ 具有正交列时减少 到正交投影,否则按其奇异值重新缩放)。这种子空间限制保留了 LoRA 因子捕获 的信号方向并衰减其外部的分量,从而提供隐式频谱正则化来保护预先训练的逻辑 ;同样的直觉大约延伸到 AdamW 预处理的更新。

• SQL(低内在维度:“LoRA Without Regret”): FFT 和 LoRA 的性能相似,LoRA 在不同级别的性能都很稳定。由于排名较低,Lo RA 甚至有可能超越 FFT。文本到 SQL 主要需要结构和语法对齐,而不是新颖的推 理。因此,最优更新具有集中的奇异值谱(i > r 为 σi ≈ 0)。在这种有利的情况 下应用 Eckart-Young-Mirsky,截断的尾部能量 � i>r σ2 i 可以忽略不计,因此 LoRA 以最小的表示损失捕获最佳更新。

这项实证研究表明静态微调架构在结构上是有限的。仅仅依赖 FFT 会在逻辑推理任务 (Med ) 上遭受灾难性遗忘,而依赖 LoRA 在高熵事实任务 (Fact) 上会出现不可约的容量瓶颈。现 实世界的应用需要两种机制的持续导航。

## 4 方法论:LoRA 和全面微调的混合

为了实现 FFT 的表征可塑性和 LoRA 的参数高效正则化之间的连续导航,我们提出了 LoRA 和完整(MoLF)微调框架的混合,以及其内存受限的变体 MoLF-Efficient。 MoLF 使模型 能够在梯度饱和程度最高的秩内执行每个更新步骤,在全参数更新和低秩更新之间动态路由 。

## 4.1 背景:LoRA 和混合专家

参数高效微调(PEFT),特别是低秩适应(LoRA)[9],通过冻结预先训练的权重 Wbase ∈Rdout×din 并注入可训练的低秩矩阵 A ∈Rr×din, B ∈Rdout×r 来降低完全微调(FFT) 的内存成本。固定瓶颈 r 严格限制了全局结构容量,从而引发了在高熵事实学习中观察到 的瓶颈。

专家混合 (MoE) 架构 [32, 33] 通过通过独立“专家”的稀疏子集有条件地路由令牌来扩展容 量,但这会破坏批次并引发噪声

4

[Source page 5]

梯度统计、负载平衡崩溃和训练不稳定。 MoLF(图 2)通过将稀疏性从前向传递转移到后 向优化步骤来弥合这些范例:每个专家无条件接收全批次梯度信号,产生稳定、高保真度 的梯度统计数据。

**图 2:MoLF 框架概述。**

![图 2](articles/a63/images/a63-002.png)

## 4.2 MoLF架构和推理

从结构上讲,MoLF 通过将每个线性投影表示为专家路径的无条件叠加,统一了 FFT 和 Lo RA。对于给定的输入激活 x,非门控前向传递计算:

y = Wbasex +

N �

i=1

这里,密集矩阵 Wbase 充当 FFT 专家,而每对 (Ai, Bi) 充当具有秩 ri 的独立 LoRA 专家。为 了稳定不同容量的学习动态,我们应用了Rank-Stabilized LoRA (RS-LoRA) 缩放αi/√ri [45] 。由于条件令牌门控被消除,所有结构路径都会评估每个令牌。因此,稀疏性被严格推迟到 优化器,优化器根据这些密集的、全局通知的梯度信号动态分配更新。

## 4.3 通过稀疏 AdamW 进行动态梯度路由

MoLF 框架的数学核心是基于 AdamW 优化器 [46, 47] 的解耦权重衰减原理构建的自定义稀 疏优化算法。路由机制在每个网络层上独立运行,执行分阶段更新,将信息流(时刻跟踪 )与操作(权重修改)严格分离。

第一阶段:通用动量追踪

令 i ∈{0, 1, . . . , N} 表示特定模块内专家的索引,其中 i = 0 对应于 FFT 矩阵 (Wbase),i > 0 表示 LoRA 适配器。对于在步骤 t 接收批量平均梯度 g(i) t 的每个专家 i,优化器会更新公 式 2 后的第一时刻 m(i) t 和公式 3 后的非中心第二时刻 v(i) t 的指数移动平均线 (EMA):

m(i) t = β1m(i) t−1 + (1 −β1)g(i) t (2)

v(i) t = β2v(i) t−1 + (1 −β2) � g(i) t �2 (3)

Adam 步数计数器 t 和时刻会针对所有专家进行普遍更新,无论选择何种物理更新。由于每 个专家都会看到完整的批次,因此偏差校正因子 (1 −βt 1, 1 − βt 2) 保持同步,并且休眠专家 保持成熟的、去偏差的动量状态,从而避免了稍后激活时的冷启动故障模式。

第 2 阶段:按预期预条件下降进行专家评分

决定哪个专家应该接收更新的相关量不是原始梯度大小,而是优化器实际采取的 AdamW 步 骤预期的损失减少。

5

[Source page 6]

由于 AdamW 不沿 g(i) t 下降,而是沿预处理方向 m(i) t /( � v(i) t +ε) 下降,因此原始梯度范数 仅松散地跟踪有用的下降并丢弃 AdamW 所依赖的每坐标自适应缩放。

因此,我们使用预期预条件下降 (EPD) 分数 S(i) t ,它估计专家 i 的 AdamW 步骤的一阶预期 损失减少,然后通过 N (i) params 进行归一化,以获得可在不同规模的专家之间进行比较的每个 参数数量:

S(i) t = η(i) t N (i) params

�

θ∈Θi

� v(i) t + ε (4)

这里 η(i) t 是每个专家的学习率,m(i) t , v(i) t 是在第 1 阶段跟踪的 AdamW 移动平均值。附录 A .1 中给出了该代理的一阶泰勒推导。

方程 4 的两个标度属性值得明确说明,因为它们故意与标度不变替代方案(例如预条件 Fro benius 范数(PFN;附录 A.3))不同。首先,分数不是等级不变的:在 RS-LoRA 缩放 αi/√ri 下,LoRA 专家上的每个元素梯度缩放为 1/√ri,因此 m2 t/√vt 缩放为 1/√ri。对 N (i) params ∝ri 个可训练参数求和并除以 N (i) params 得到的总得分为 η(i) t /√ri。因此,该分数会奖 励有效步长相对于参数数量较大的 LoRA 专家,当优化器必须向严格的专家子集提交 Top-K 更新时,这是正确的经济数量。其次,分数保留了每个专家的学习率 η(i) t ,因此两个具有相 同预处理幅度的评分函数可以通过优化器将采取的实际步骤正确区分。相比之下,PFN 取 消了这两个因素,纯粹根据方向梯度一致性对专家进行排名;第 5.4.2 节中的消融表明 EPD 中的附加信息产生了 Med 上观察到的增益。

第 3 阶段:Top-K 稀疏 AdamW 更新

每个线性模块内的专家按 EPD 分数 S(i) t 降序排序。对于 Top-K 获胜专家,我们使用在第 1 阶段跟踪的时刻 m(i) t , v(i) t 、每个专家的学习率 η(i) t 和解耦权重衰减 λi 应用标准 AdamW 更 新 [47]:

θ(i) t ←θ(i) t−1 � 1 −η(i) t λi � − η(i) t 1 −βt 1



 m(i) t � v(i) t /(1 −βt 2) + ε



 for i ∈Winners. (5)

失败的专家严格保留之前的体重(θ(i) t = θ(i) t−1)。在 MoLF 中,我们在本地模块级别执行此 路由,这意味着同一转换器层内的不同投影矩阵可以独立地将更新路由到完全不同的表示 能力。

## 4.4 MoLF 高效:仅自适应 LoRA 混合物

标准 MoLF 通过跟踪 Wbase 的密集 Adam 状态而产生高内存成本。对于内存受限的硬件,我 们引入了 MoLF-Efficient (MoLF-E) 变体。在这里,Wbase 和所有非线性参数被永久冻结并排 除在优化器状态跟踪之外。相反,该架构专门统一了多个不同级别的 LoRA 专家。

如果没有 FFT 路径,路由就变成了梯度感知子空间搜索。由于并行适配器是独立初始化的 ,因此它们映射到不同的优化轨迹。优化器不断评估并指导更新特定的低秩子空间,在每一 步提供最陡的预期损失减少。

## 4.5 训练后融合和零开销推理

与传统的 MoE 不同,MoLF 将稀疏性完全限制在优化器更新过程中。由于前向传递是所有 专家的叠加,因此多专家图在推理之前是完全可折叠的。

6

[Source page 7]

经过微调后,所有训练有素的 LoRA 专家都会通过数学方式直接投影到其相应的密集基本权 重中:

Wfinal = Wbase +

N �

i=1

αi √ri (BiAi) . (6)

这种代数投影将多专家组件永久折叠到 Wbase 的本机路径中,使最终导出的模型在结构上与 基础 LLM 相同。除了提供与标准下游推理引擎的兼容性之外,这还消除了 LoRA 的延迟损 失以及下游微调期间的架构漂移。

## 5 个结果

## 5.1 实验设置

我们评估第 3 节中介绍的三个基准(CounterFact [40]、MedMCQA [41]、Gretel 合成文本到 SQL [42]),跨三个开源语言模型:Gemma-3-1B [48]、Qwen2.5-1.5B 和 Qwen2.5-3B [49]。 我们将 MoLF 及其内存高效变体 MoLF-Efficient (MoLF-E) 与 FFT、LoRA 9 t 、λi、ε、K)以及用于 AdaLoRA 和 AdaMix 的配置记录在附录 A.2 中。我们报 告 Med 和 SQL 上事实的功效评分(ES,定义见附录 A.4)和准确性;这两个数量均以百分 比形式报告,因此表 1 和表 2 以及图 3 和图 7 中所有三个数据集共享相同的视觉比例。所 有微调实验均在单个 NVIDIA H100 Tensor Core 或 NVIDIA RTX PRO 6000 Blackwell GPU 上进行。

## 5.2 MoLF 与完全微调和调谐 LoRA

**表 2:MoLF 与完全微调和 LoRA(最佳排名)。单元格是事实的功效得分 (%) 和 Med 和 S QL 的准确性 (%)。每列中的最佳成绩以粗体显示;最佳基线(FFT 或 LoRA)1.5% 范围内 的任何分数均以蓝色突出显示。复选标记表示性能恢复在 1.5% 范围内。**

Method Fact Med SQL

Gemma-1B Qwen-1.5B Qwen-3B Gemma-1B Qwen-1.5B Qwen-3B Gemma-1B Qwen-1.5B Qwen-3B

Best of FFT/LoRA 65.50 74.95 76.54 46.19 57.66 61.85 72.76 74.81 75.23

FFT 65.50 74.95 76.54 42.15 55.39 59.55 72.76 74.81 75.06 �→within 1.5% of best ✓ ✓ ✓ ✓ ✓ ✓

LoRA (best rank) 60.77 70.78 70.85 46.19 57.66 61.85 71.93 74.39 75.23 �→within 1.5% of best ✓ ✓ ✓ ✓ ✓ ✓

MoLF 64.88 75.15 76.15 45.40 56.28 60.60 73.09 74.44 75.41 �→within 1.5% of best ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓ ✓

**表 2 通过引入 MoLF 扩展了第 3 节的静态基准。至关重要的是,MoLF 始终匹配或超过最佳 静态微调策略,无需在 LoRA 和完全微调 (FFT) 之间手动选择或进行详尽的排名搜索。在所 有九种配置中,MoLF 在 1.5% 的范围内恢复了最佳基线性能,在三种配置中取得了彻底的 最佳分数。相比之下,单一静态方法在跨领域中表现不佳:FFT 在 Med (Gemma-1B) 上落后 最佳基线高达 4.04%,而最佳调整的 LoRA 在 Fact (Qwen-3B) 上下降 5.69%。**

MoLF 无需手动选择即可适应每个域的内在维度。事实上,它与 FFT 级别的容量相当,甚 至超过 Qwen-1.5B 上的 FFT 0.20%;在 SQL 上,它倾向于集中的低秩子空间,它在三个模 型中的两个模型上并列或设置了最佳分数;在 Med 上,它的性能优于 FFT 高达 3.25%,并 在 1.38% 内跟踪最佳静态 LoRA。因此,MoLF 可以平衡参数容量与谱正则化,而无需按任 务进行超参数扫描。

7

[Source page 8]

## 5.3 MoLF-E 与自适应 PEFT 基线

接下来,我们根据两个广泛采用的自适应 PEFT 基线:AdaLoRA [12] 和 AdaMix [10] 来评估 MoLF-E,它删除了 FFT 专家以适应内存受限的硬件。我们使用 MoLF-E 与 64 级 LoRA 专 家和 128 级 LoRA 专家;附录 B.2 报告了对较小级别 LoRA 专家的级别选择的取消。图 3 给 出了比较。 MoLF-E 在 9 项(任务、模型)设置中的 8 项中均优于自适应基线,比 AdaLoR A 的优势高达 +11.70%,比 AdaMix 的优势高达 +20.01%。

**图 3:三个任务和三个模型的 MoLF-E 与自适应 PEFT 基线。 MoLF-E(蓝色)在 9 项(任 务、模型)设置中的 8 项上均优于自适应基线。**

![图 3](articles/a63/images/a63-003.png)

MoLF-E 和自适应基线之间的差距在 Fact 上最为明显,其中第 3 节中描述的 ∆W ∗ 的重尾奇 异谱强调了每种方法的排名分配策略。 AdaLoRA 基于重要性的排名剪枝和 AdaMix 的随机 路由都将优化器限制在任何给定步骤的单个低排名子空间,使它们无法吸收最佳更新的高排 名尾部; MoLF-E 通过并行维护多个不同级别的 LoRA 专家并通过 EPD 分数分配更新来避 开这一瓶颈,无需 FFT 路径即可恢复丢失的容量。在 Med 和 SQL 上,排名敏感性较弱,M oLF-E 仍然超过自适应基线,尽管差距较小。

## 5.4 MoLF 的消融

我们消除了 MoLF 的两个组成部分:稀疏路由决策(是否需要选择)和路由启发式本身(E PD 与 PFN)。表 3 报告了 SQL 和 Med,这两种机制暴露了路由必须解决的微妙权衡(分 别是低内在维度和谱正则化);事实上,FFT 路径在结构上是必要的,通过图 4 和附录 B.1 中的路由器行为分析分别进行检查。

**表 3:以准确度 (%)m 衡量的消融显示了基于分数的更新路由(PFN、EPD)相对于统一更 新的重要性,以及 EPD 的学习率项相对于 PFN 的增益。**

Method Qwen-3B Qwen-1.5B Gemma-1B

SQL Med SQL Med SQL Med

MoLF w/ no update routing 75.06 31.08 74.90 55.27 72.54 39.73 MoLF w/ PFN-based routing 75.03 59.14 74.92 55.77 73.09 42.31

MoLF w/ EPD-based routing 75.41 60.60 74.44 56.28 73.09 45.40

## 5.4.1 Expert的稀疏更新

为了验证稀疏路由,我们通过同时更新所有 FFT 和 LoRA 专家来消除选择机制。表 3 显示 ,密集更新严重降低了 Qwen2.5-3B (60.60% → 31.08%) 和 Gemma-3-1B (45.40% → 39.73%) 上的 Med 准确性:不受限制的 FFT 路径和瓶颈 LoRA 适配器竞争表示相同的特征,从而引 发优化振荡。稀疏更新在除 Qwen2.5-1.5B SQL 之外的所有设置上都获胜,其中本质上低等 级的任务在任一机制下都同样好地捕获。

8

[Source page 9]

## 5.4.2 专家选择启发法

为了证明预期预条件下降 (EPD) 的必要性,我们将其与预条件弗罗贝尼乌斯范数 (PFN) 基 线进行比较。 PFN 通过计算预处理 Adam 更新的均方根来提供直观的、尺度不变的度量。 附录 A.3 给出了预处理 Frobenius 范数的完整表述。这自然消除了 LoRA 扩展偏差,并隔离 纯粹基于梯度方向一致性的路由决策。

如表 3 所示,在六个(模型、任务)单元中的五个上,通过 EPD 分数进行的路由与通过 PF N 分数进行的路由相匹配或改进,其中 Med 的增益最大(例如,Gemma-3-1B 上的 +2.58 和 Qwen2.5-3B 上的 +1.46);两个评分函数在 Gemma-3-1B SQL (73.09) 上并列,EPD 在 Qwe n2.5-1.5B SQL 上落后 PFN 0.48。该模式表明,仅尺度不变性 (PFN) 在任务本质上是低等级 且任何合理的评分函数都有效 (SQL) 的情况下就足够了,但在 Med 上却不够,在 Med 上平 衡大规模和轻量级专家需要 EPD 分数通过合并学习率 (ηt) 获得的附加信息。通过考虑优化 器的预期步长和局部损失拓扑,EPD 分数会产生随任务变化的稳定混合。

此外,我们发现 EPD 实现了高度稳定的、任务条件微调混合物。如图 4 所示,路由器执行 持久的结构分配:各个模块在训练早期明确专门从事 FFT 或 LoRA,而不是在优化器步骤之 间不断交替。 EPD 的完整路由器选择行为在附录 B.1 中给出。

**图 4:MoLF 训练过程中的路由动态。每个热图行在优化器步骤中跟踪一个模块的结构偏好 (FFT 与 LoRA)。独特的水平条纹显示路由快速稳定:模块尽早以最小的振荡提交到密集 或低秩路径。**

![图 4](articles/a63/images/a63-004.png)

## 6 结论

微调预训练的 LLM 需要解决 FFT 的高容量和 LoRA 的隐式正则化之间的紧张关系。我们已 经表明,最佳选择因任务和模型而异,并且先前的工作使这种洞察力未被利用。 MoLF 通 过混合 FFT 和 LoRA 专家并仅稀疏化它们的参数更新来解决这个问题:在广泛的任务和模 型中,MoLF 可靠地跟踪最佳方法,而 MoLF-E 在可比较的参数预算下匹配或优于自适应 L oRA 方法。这些结果表明,保持富有表现力的可训练架构,同时仅稀疏专家级更新是获取 每个组件专家优势的有效方法。

我们确定了未来工作的三个自然方向。首先,MoLF目前使用单个FFT和单个LoRA专家;扩 展到多个 LoRA 专家可能会实现更细粒度的适应。其次,EPD 评分是由一阶泰勒近似驱动 的,高阶信息可以在高度非平稳损失情况下提高评分。最后,MoLF-E 以表征容量为代价减 少了内存,这使得 MoLF 优化框架是否可以与更具表现力的高效 LoRA 方法相结合尚无定 论。

9

[Source page 10]

## 参考

[1] Tom Brown、Benjamin Mann、Nick Ryder、Melanie Subbiah、Jared D Kaplan、Prafulla Dhariwal、Arvind Neelakantan、Pranav Shyam、Girish Sastry、Amanda Askell 等。语言模型 是小样本学习者。 Advances in neural information processing systems,33:1877–1901,2020 。 [2] Hugo Touvron、Thibaut Lavril、Gautier Izacard、Xavier Martinet、Marie-Anne Lachaux、 Timothée Lacroix、Baptiste Rozière、Naman Goyal、Eric Hambro、Faisal Azhar 等。 Llama :开放高效的基础语言模型。 arXiv preprint arXiv:2302.13971,2023 年。

[3] Hugo Touvron、Louis Martin、Kevin Stone、Peter Albert、Amjad Almahairi、Yasmine Ba baei、Nikolay Bashlykov、Soumya Batra、Prajjwal Bhargava、Shruti Bhosale 等。 Llama 2: 开放基础和微调的聊天模型。 arXiv preprint arXiv:2307.09288,2023 年。

[4] Hyung Won Chung、Le Hou、Shayne Longpre、Barret Zoph、Yi Tay、William Fedus、Y unxuan Li、Xuezhi Wang、Mostafa Dehghani、Siddhartha Brahma 等。扩展指令微调语言模 型。 Journal of Machine Learning Research,25(70):1-53,2024。

[5] 姜浩明,何鹏程,陈伟柱,刘晓东,高剑峰,赵拓。智能:通过有原则的正则化优化, 对预训练的自然语言模型进行稳健、高效的微调。 Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics,第 21 77-2190 页,2020 年。

[6] Armen Aghajanyan、Akshat Shrivastava、Anchit Gupta、Naman Goyal、Luke Zettlemoyer 和 Sonal Gupta。通过减少代表性崩溃来更好地进行微调。在 International Conference on Learning Representations,2020 年。

[7] 丁宁,秦雨佳,杨光,魏富超,杨宗瀚,苏玉胜,胡胜定,陈玉林,陈志敏,陈伟泽, 等。 Delta 调优:预训练语言模型参数有效方法的综合研究。 arXiv preprint arXiv:2203.06904,2022 年。

[8]徐玲玲,谢浩然,秦S乔,陶晓辉,王富丽。预训练语言模型的参数高效微调方法:严 格审查和评估。 IEEE Transactions on Pattern Analysis and Machine Intelligence,2026 年。

[9] Edward J Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen, et al. LoRA:大型语言模型的低秩适应。 ICLR,1 (2):3,2022。

[10] 王亚庆、Sahaj Agarwal、Subhabrata Mukherjee、刘晓东、高靖、Ahmed Hassan 和高剑 峰。 AdaMix:用于参数高效模型调整的混合适应。 Proceedings of the 2022 Conference on Empirical Methods in Natural Language Processing,第 5744-5760 页,2022 年。

[11] 保罗·艾伯特、弗雷德里克·Z·张、赫曼斯·萨拉查德兰、克里斯蒂安·罗德里格斯-奥帕佐 、安东·范·登·亨格尔和埃桑·阿巴斯内贾德。 RandLoRA:大型模型的全等级参数高效微调。 在 The Thirteenth International Conference on Learning Representations,2025 年。

[12] 张清如,陈敏硕,亚历山大·布哈林,何鹏程,程宇,陈伟柱,赵拓。用于参数高效微 调的自适应预算分配。在 The Eleventh International Conference on Learning Representations, 2023 年。

[13] 张飞宇,李亮智,陈俊豪,姜周强,王博文,钱一鸣。 IncreLoRA:用于参数高效微调 的增量参数分配方法。 arXiv preprint arXiv:2308.12043,2023 年。

[14] 刘泽全,林嘉文,朱伟,田星,伊维特·格雷厄姆。 ALoRA:分配低秩适应以微调大型 语言模型。 Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers),第 622-641 页,2024 年。

10

[Source page 11]

[15] Dan Biderman、Jacob Portes、Jose Javier Gonzalez Ortiz、Mansheej Paul、Philip Greengar d、Connor Jennings、Daniel King、Sam Havens、Vitaliy Chiley、Jonathan Frankle 等。 LoRA 学到的东西更少,忘记的东西也更少。 arXiv preprint arXiv:2405.09673,2024 年。

[16]Armen Aghajanyan、Sonal Gupta 和 Luke Zettlemoyer。内在维度解释了语言模型微调的 有效性。 Proceedings of the 59th annual meeting of the association for computational linguistics and the 11th international joint conference on natural language processing (volume 1: long papers),第 7319–7328 页,2021 年。

[17] 约翰·舒尔曼和思维机器。洛拉无悔,2025 年 9 月。URL https://thinkingmachines.ai/blog/ lora/。访问时间:2026 年 5 月 6 日。

[18] 郝永昌,曹艳帅,牟丽丽. FLoRA:低阶适配器是秘密的梯度压缩器。在 International Conference on Machine Learning 中,第 17554–17571 页。 PMLR,2024 年。

[19] 王少文,于林西,李健. LoRA-GA:具有梯度近似的低秩自适应。 Advances in Neural Information Processing Systems,37:54905–54931,2024。

[20] Vladislav Lialin、Sherin Muckatira、Namrata Shivagunde 和 Anna Rumshisky。 ReLoRA :通过低等级更新进行高等级训练。在 The Twelfth International Conference on Learning Representations,2024 年。

[21]孙思萌,达瓦尔·古普塔,莫希特·艾耶。探索低秩适应对 RLHF 性能、效率和正则化的 影响。 arXiv preprint arXiv:2309.09055,2023 年。

[22] 杜玉清,亚历山大·哈夫里拉,Sainbayar Sukhbaatar,彼得·阿贝尔,罗伯塔·莱莱亚努。 改进语言模型推理的研究。在 I Can’t Believe It’s Not Better Workshop: Failure Modes in the Age of Foundation Models,2024 年。

[23] Hamish Ivison、王一中、Valentina Pyatkin、Nathan Lambert、Matthew Peters、Pradeep Dasigi、Joel Jang、David Wadden、Noah A Smith、Iz Beltagy 等。气候变化中的骆驼:利用 Tulu 2. arXiv preprint arXiv:2311.10702 增强改性活的适应能力,2023 年。

[24]谢尔盖·普列捷涅夫、玛丽亚·玛丽娜、丹尼尔·莫斯科夫斯基、瓦西里·科诺瓦洛夫、帕维 尔·布拉斯拉夫斯基、亚历山大·潘琴科和米哈伊尔·萨尔尼科夫。在不损害 LLM 的情况下, 您可以将多少知识装入 LoRA 适配器中? arXiv preprint arXiv:2502.14502,2025 年。

[25] Reece S Shuttleworth、Jacob Andreas、Antonio Torralba 和 Pratyusha Sharma。 LoRA 与 完全微调:等效的错觉。在 The Thirty-ninth Annual Conference on Neural Information Processing Systems,2025 年。

[26] 常焕东,马自成,马明远,齐振廷,Andrew Sabot,姜红,孔海泰。 ElaLoRA:弹性且 可学习的低秩适应,用于高效的模型微调。 arXiv preprint arXiv:2504.00254,2025 年。

[27] 丁宁,吕兴太,王巧森,陈玉林,周博文,刘志远,孙茂松。预训练语言模型的稀疏 低阶适应。 Proceedings of the 2023 conference on empirical methods in natural language processing,第 4133–4145 页,2023 年。

[28] 张瑞毅,强如石,Sai Ashish Somayajula,谢鹏涛。 AutoLoRA:基于元学习自动调整低 秩适应中的矩阵秩。 Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers),第 5048-5060 页,2024 年。

[29] 毛玉龙,黄凯宇,关长浩,鲍刚林,莫枫然,徐济南。 DoRA:通过动态排名分布增强 参数高效微调。 Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),第 11662–11675 页,2024 年。

[30] Mojtaba Valipour、Mehdi Rezagholizadeh、Ivan Kobyzev 和 Ali Ghodsi。 DyLoRA:使用 动态免搜索低秩自适应对预训练模型进行参数高效调整。在 Proceedings of the 17th Conference of the European Chapter of the Association for Computa-tional Linguistics,第 3274-3287 页,2023 年。

11

[Source page 12]

[31] Hossein Rajabzadeh、Mojtaba Valipour、Tianshu Zhu、Marzieh S Tahaei、Hyock Ju Kwo n、Ali Ghodsi、Boxing Chen 和 Mehdi Rezagholizadeh。 QDyLoRA:量化动态低秩自适应, 用于高效的大型语言模型调整。 Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track,第 712-718 页,2024 年。

[32] 罗伯特·A·雅各布斯、迈克尔·乔丹、史蒂文·J·诺兰和杰弗里·E·辛顿。当地专家的适应性 组合。 Neural computation,3(1):79–87,1991。

[33] 诺姆·沙泽尔、阿扎利亚·米尔霍塞尼、克日什托夫·马齐亚兹、安迪·戴维斯、夸克·勒、 杰弗里·辛顿和杰夫·迪恩。极其庞大的神经网络:稀疏门控的专家混合层。 arXiv preprint arXiv:1701.06538,2017。

[34] 朱云,Nevan Wichers,林楚成,王欣怡,陈天龙,舒蕾,韩露,Canoee Liu,罗良辰, 陈金东,等。 Sira:低阶适应的稀疏混合物。 arXiv preprint arXiv:2311.09179,2023 年。

[35] 刘泽方,罗家华. AdaMoLE:LoRA 专家的自适应混合物。 arXiv preprint arXiv:2405.00361,2024。网址 https://arxiv.org/abs/2405.00361。

[36] Ted Zadouri、Ahmet Üstün、Arash Ahmadian、Beyza Ermis、Acyr Locatelli 和 Sara Hook er。将专家组合推向极限:用于指令调整的极其参数高效的 MoE。在 The Twelfth International Conference on Learning Representations,2024 年。

[37] 吴迅,黄少涵,魏福如。 LoRA 专家的混合体。在 The Twelfth International Conference on Learning Representations,2024 年。

[38] 李登春,马英子,王乃正,叶正茂,程志远,唐英豪,张艳,段磊,佐杰,杨卡尔,等 。 MixLoRA:通过基于 LoRA 的专家组合来增强大型语言模型的微调。 arXiv preprint arXiv:2404.15159,2024 年。

[39] 窦诗涵,周恩宇,刘岩,高松阳,沉伟,熊利茂,周宇豪,王晓,奚志恒,范晓然, 等。 LoRAMoE:通过 MoE 风格的插件减轻大型语言模型中的世界知识遗忘。 Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),第 1932–1945 页,2024 年 。 [40] 凯文·孟、大卫·鲍、亚历克斯·安多尼安和约纳坦·贝林科夫。在 GPT 中查找和编辑事实 关联。在 Advances in Neural Information Processing Systems,第 35 卷,2022 年。

[41] Ankit Pal、Logesh Kumar Umapathi 和 Malaikannan Sankarasubbu。 MedMCQA:用于医 学领域问答的大规模多主题多选择数据集。在 Proceedings of the Conference on Health, Inference, and Learning (CHIL),Proceedings of Machine Learning Research 第 174 卷,第 248-260 页。 PMLR,2022 年。

[42] Yev Meyer、Marjan Emadi、Dhruv Nathawani、Lipika Ramaswamy、Kendrick Boyd、Ma arten Van Segbroeck、Matthew Grossman、Piotr Mlocek 和 Drew Newberry。 Synthetic-Text-T o-SQL:用于训练语言模型以根据自然语言提示生成 SQL 查询的合成数据集。 https://huggin gface.co/datasets/gretelai/synthetic_text_to_sql,2024 年 4 月。

[43] 卡尔·埃卡特和盖尔·杨。一个矩阵通过另一个较低阶矩阵的近似。 Psychometrika,1(3) :211-218,1936 年。

[44] 莱昂·米尔斯基。对称规范函数和酉不变范数。 The quarterly journal of mathematics,11( 1):50–59,1960。

[45] 达姆扬·卡拉吉耶夫斯基。用于使用 LoRA 进行微调的排名稳定比例因子。 arXiv preprint arXiv:2312.03732,2023 年。

[46]迪德里克·P·金马和吉米·巴。 Adam:一种随机优化方法。 arXiv preprint arXiv:1412.6980 ,2014 年。

[47] 伊利亚·洛希洛夫和弗兰克·哈特。解耦权重衰减正则化。 arXiv preprint arXiv:1711.05101,2017 年。

12

[Source page 13]

[48] Aishwarya Kamath、Johan Ferret、Shreya Pathak、Nino Vieillard、Ramona Merhej、Sarah Perrin、Tatiana Matejovicova、Alexandre Ramé、Morgane Rivière 等。 Gemma 3 技术报告。 arXiv preprint arXiv:2503.19786,2025。[49]杨安,杨宝松,张北辰,惠斌源,郑波,于博文 ,李成远,刘大一恒,黄飞,等。 Qwen2.5技术报告。 https://arxiv.org/abs/2412 .15115,202 4。arXiv 预印本 arXiv:2412.15115。

13

[Source page 14]

## 实验细节

A.1 预期预条件下降 (EPD) 分数的推导

公式 4 中引入的预期预条件下降 (EPD) 分数 (S(i) t ) 通过数学推导得出,作为每个参数的预期 损失减少的严格代理。

通过一阶泰勒展开,优化步骤 ∆θ 之后损失函数 L 的预期变化由梯度和步骤方向的内积来 近似:

∆L ≈(∇θL)⊤∆θ. (7)

对于 AdamW 优化器(省略启发式的解耦权重衰减),参数更新方向由其移动平均值预先 决定:

∆θt ≈−ηt mt √vt + ε. (8)

假设梯度景观足够平滑,使得当前梯度很好地近似于其一阶矩 (gt ≈mt),将方程 8 中的预 处理 AdamW 步骤代入方程 7 中的泰勒展开式,得到预期的损失减少:

−∆L ≈g⊤ t

θ

m2 t √vt + ε (9)

为了确保大规模 FFT 主干网和轻量级 PEFT 路径之间在统计上公平、基于密度的竞争,我 们通过相应专家 i 的总参数计数 N (i) params 标准化此预期损失减少。这将产生用于动态路由的 最终 EPD 分数:

S(i) t = η(i) t N (i) params

�

θ∈Θi

� v(i) t + ε (10)

A.2 基线超参数扫描

为了建立严格的基线,我们对所有三个基准数据集(SQL、Fact 和 Med)中的每个模型架 构(Qwen2.5-1.5B、Qwen2.5-3B 和 Gemma-3-1B)进行了全面的超参数扫描。我们优化了 低秩适应 (LoRA) 和完全微调 (FFT) 的配置,以确保我们的基线获得最佳性能。

**表 4 详细介绍了两种调整方法的搜索空间。对于所有配置,我们保持固定的预热比率 0.05 。**

**表 4:Hyperp LoRA 和全微调 (FFT) b 的参数搜索空间 塞林斯。 Method Learning Rate Scheduler Warmup Ratio Rank (r)**

LoRA 5 × 10−4, 5 × 10−5 Cosine, Linear 0.05 8, 16, 32, 64, 128, 256 FFT 1 × 10−4, 5 × 10−5, 2 × 10−5 Cosine, Linear 0.05 –

MoLF 和 MoLF-E 超参数。等式 4 和 5 中 MoLF 和 MoLF-E 的每个专家学习率 η(i) t 设置为上 面扫描中发现的最佳学习率。等式 5 中的每个专家解耦权重衰减 λi 对于 FFT 路径为 λFFT = 0.1,对于每个 LoRA 专家为 λLoRA = 0.01。稳定性常数 ε 设置为 HuggingFace AdamW 默认 值 (ε = 10−8)。对于 MoLF 和 MoLF-E,我们在第 3 阶段使用 K = 1 进行 Top-K 路由,因此 每个模块只有一位专家在每一步接收物理权重更新。余弦调度器、线性预热比率 0.05 和 Ad amW (β1, β2) = (0.9, 0.999) 继承自基线扫描。

14

[Source page 15]

AdaLoRA 和 AdaMix 配置。对于 AdaLoRA [12],我们遵循原始论文的排名修剪计划,并在 所有(模型、任务)配置中重用上述扫描中发现的最佳 LoRA 学习率 (5 × 10−4),但有一个 例外:在 Gemma-3-1B 上,事实是学习率增加到 5 × 10−3 以获得合理的性能。我们还尝试 了在较高初始排名 (r = 128) 下使用 5 × 10−5 的学习率,但这种配置始终会降低准确性,因 此未报告。对于 AdaMix [10],我们评估了原始论文推荐的标准超参数和 5 × 10−5 的学习率 ;后者在我们的设置中优于前者,并且是第 5.3 节中报告的配置。

A.3 预处理弗罗贝尼乌斯范数 (PFN) 公式

在第 5.4.2 节中,我们利用预条件弗罗贝尼乌斯范数 (PFN) 作为尺度不变基线来评估专家选 择启发法。 PFN 通过计算预处理 Adam 更新方向的均方根来避免 LoRA 引入的人为缩放偏 差:

S(i) PFN = 1 � N (i) params

θ∈Θi



 m(i) t � v(i) t + ε





2

(11)

由于第一矩 (mt) 和第二矩的平方根 (√vt) 与梯度的缩放比例相同,因此除以它们自然会抵 消梯度大小并隔离每个参数的信噪比(当梯度方向在小批量中一致时接近 ±1,当梯度方向 有噪声时接近 0)。因此,PFN 仅根据梯度方向一致性对专家进行排名,使其成为异构专家 之间路由的公平基准指标,而不会根据参数计数对模块进行不公平的惩罚。

A.4 评估指标

我们报告了三个基准的两个评估指标。在 Med (MedMCQA) 和 SQL (Gretel 合成文本到 SQL ) 上,我们报告标准准确性:保留的 MedMCQA 验证拆分的 4 路多项选择准确性,以及保留 的文本到 SQL 查询的精确匹配准确性。在事实(CounterFact)上,我们报告了孟等人引入 的功效评分(ES)。 [40],它测量编辑后模型为新的反事实目标分配比原始真实对象更高 的概率的编辑比例:

ES = 1 |E|

�

(π,o∗,oc)∈E ⊮[ PG′(o∗| π) > PG′(oc | π) ] , (12)

其中 G′ 是微调(编辑)模型,π 是反事实提示,o∗ 是反事实目标对象,oc 是原始真实对象 ,E 是编辑集,⊮[·] 是指示函数。我们将 ES 报告为百分比,以便所有三个基准在我们的表 格和图中共享一个共同的 [0, 100] 比例。

## B 附加结果

B.1 路由器的行为

对于每个微调设置,我们都会检查路由器的行为。路由器充当 MoLF 优化器内部基于分数 的选择器:对于每个 MoLF 包装的线性模块,它使用从模块的 Adam 矩导出的 EPD 分数对 候选专家进行评分。只有具有较高 EPD 分数的微调专家才能在每一步收到参数更新。在这 些实验中,每个模块的两个候选者是原始基本权重 (FFT) 和 128 级 LoRA 专家。

B.2 MoLF-E 等级配置

我们还在 MoLF-E 中对不同级别的 LoRA 专家进行了实验,以隔离级别能力对三种微调机 制的影响。所有配置均使用两个并行的 LoRA 专家,等级为 r 和 128、Top-K=1 路由以及 MoLF-E 的冻结基本权重设置。来匹配参数

15

[Source page 16]

**图 5:针对训练的聚合路由器决策。条形代表在每个优化器步骤中选择 FFT(下/暗)与 Lo RA(上/亮)的模块的百分比。每个面板的 y 轴都根据其操作范围进行缩放,以突出显示边 界波动。所选择的混合物随任务和模型的不同而变化。 Med 在所有规模上都以 LoRA 为主 导,但对 Fact 和 SQL 的 FFT 偏好在架构之间反转:在 Gemma-3-1B 上,Fact 严重倾向于 F FT,而 SQL 大致平衡;在 Qwen2.5 模型上,SQL 严重倾向于 FFT,而 Fact 则大致平衡。 尽管存在这种异构性,路由器仍会在训练早期(通常在 500 步内)收敛到稳定的全局混合 物并对其进行维护。我们还观察到,与较小的模型 (Gemma-3-1B) 相比,较大的模型 (Qwen 2.5-3B) 表现出更紧密、更压缩的任务特定路由包络。**

![图 5](articles/a63/images/a63-005.png)

在标准 PEFT 基线的范围内,我们还冻结了非线性参数(嵌入、层范数和 lm_head),只留 下 LoRA 专家可训练。图 7 报告了排名扫描。

扫描表现出依赖于制度的排名敏感性,这强化了第 3 节的分析。事实上,功效得分随着较小 专家的排名 r 大幅增长。具体来说,在 Gemma-3-1B (r = 16 → 128) 上增加了 14.85%,在 Q wen2.5-1.5B 上增加了 7.73%,在 Qwen2.5-3B 上增加了 6.88%。我们注意到,在这种扫描中 ,两种效应交织在一起,超出了原始的表征能力。首先,r = 16 的配置在 Gemma-3-1B Fact (表 1)上的性能低于单个静态 16 级 LoRA,因此低 r 下的性能下降不能仅用容量来解释。 其次,根据下面等式 4 讨论的 EPD 分数 η(i) t /√ri 缩放,较小的 LoRA 专家与相同学习率的 排名 128 的合作伙伴配对会获得 � 128/r 的分数优势,因此 Top-1 路由往往会在容量限制领 域过度选择较小的专家,而排名 128 的合作伙伴很少更新。因此,当容量是约束条件时,事 实扫描应被理解为对容量和路由向更大的专家做出承诺的能力的联合测试;这两个因素可能 需要在未来的工作中通过排名感知学习率或路由先验来理清。在 Med 上,准确率随着排名 略有增加,并在 r=64 附近饱和(Gemma-3-1B 在 45.04% 处达到峰值,然后略有下降), 这与谱正则化解释一致:一旦捕获了任务梯度的主要成分,额外的排名就不会带来进一步的 好处。在 SQL 上,Qwen2.5 模型上的排名扫描基本持平(< 1.0% 分布),而 Gemma-3-1B 上的排名扫描仅略有增加(从 r=16 到 r=128 为 3.28%),反映了文本到 SQL 的集中奇异 谱。

16

[Source page 17]

**图 6:针对训练的每个模块路由器决策。行按参数顺序对模块进行索引(底部 = 最早,顶部 = 最新),列表示优化器步骤,像素对获胜专家进行编码。明显的水平条带表明,图 5 中的 聚合混合物是由持续的每个模块专业化产生的,而不是由均匀的逐步交替产生的。经验行 分布具有很强的双峰性:模块通常在运行早期明确选择 FFT 或 LoRA。在聚合视图中观察 到的微小逐步波动是由少量摆动模块驱动的,这证实了路由器执行持久的结构分配而不是 连续的重采样。**

![图 6](articles/a63/images/a63-006.png)

**图 7:MoLF-E 的排名消融:性能与第一个 LoRA 专家的排名 r 的比较,第二个专家固定在 排名 128 和 Top-K=1 路由。每个面板都在所有三个模型中绘制了一项任务; Y 轴是 Fact 的功效得分 (%) 以及 Med 和 SQL 的准确性 (%)。**

![图 7](articles/a63/images/a63-007.png)

17
