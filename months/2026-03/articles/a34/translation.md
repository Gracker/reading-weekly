# MeKi：基于记忆的专家知识注入，用于高效扩展大语言模型

AI 模型工作组，2026 年 1 月  
arXiv:2602.03359v1 [cs.LG] 3 Feb 2026

Ning Ding¹†, Fangcheng Liu¹†, Kyungrae Kim², Linji Hao¹, Kyeng-Hun Lee², Hyeonmok Ko², and Yehui Tang¹ ✉

¹ 三星研究院，中国北京　² 三星研究院，韩国  
{ning1.ding, yehui.tang}@samsung.com  
† 贡献相同　✉ 通讯作者

*本书编者借助 AI 翻译，书目保留原文。*

## 摘要

扩展大语言模型（LLM）时，人们通常增加参数量或测试时的计算量来提升性能。边缘设备的 RAM 和 NPU 资源有限，部署时很难沿用这些策略。即使硬件受限，在手机等边缘设备上部署高性能 LLM 仍然关乎用户体验。为此，我们提出 MeKi（基于记忆的专家知识注入），这套新系统利用存储空间扩展模型容量，无须增加浮点运算量（FLOPs）。MeKi 在每个 Transformer 层配备词元级记忆专家，在生成时注入预存的语义知识。为了兼顾训练容量与推理效率，我们用重参数化把训练所用的参数矩阵折叠成紧凑的静态查找表。将知识转存到 ROM 后，MeKi 把模型容量与计算成本分开，推理时延开销为零。大量实验表明，推理速度相同时，MeKi 的表现显著优于稠密 LLM 基线，验证了利用记忆扩展端侧 LLM 的有效性。项目主页为 https://github.com/ningding-o/MeKi 。

![Figure 1](images/a34-012.png)

图 1　用于端侧部署的记忆扩展。增加 LLM 的参数会大幅拖慢 NPU 上的推理¹，促使我们把静态知识移到只读存储器（ROM），借助记忆扩展容量。1.7B-MeKi 在零样本基准上平均得分 59.7，在统计上可与 4B 稠密模型的 60.5 媲美，同时保持 2.26 倍的解码速度优势。

> 本书编者补译图内标注　横轴为解码速度（词元/秒，刻度 6 至 20，每格 2），纵轴为基准平均得分（50 至 64，每格 2）。蓝虚线代表基线，红实线代表 MeKi。由小到大的圆对应 0.6B、1.7B、4B。

¹ 我们在高通骁龙 8 Elite 移动平台测量生成速度（词元/秒），KV 缓存长度为 10K。

## 1 引言

大语言模型（LLM）的扩展定律（Kaplan 等，2020，Hoffmann 等，2022）已成为各旗舰模型持续提升性能的通行方法。沿着这条路线，有人抓取、合成海量训练语料（Raffel 等，2020，Almazrouei 等，2023，Penedo 等，2024），延长训练。也有人不断增加 Transformer 架构内的参数量。例如，早先的 SwiGLU（Shazeer，2020）扩展了前馈网络（FFN），如今广泛使用的前沿架构混合专家（MoE）（Shazeer 等，2017，Fedus 等，2022，Jiang 等，2024）则包含多个 FFN，每个词元只激活很少一部分。近来，研究者发现增加测试时的浮点运算也能提高性能。探索推理路径（Wei 等，2022）、验证中间输出（Cobbe 等，2021），或采用基于搜索的解码策略（Yao 等，2023，Snell 等，2024），都能让模型用时延换取准确率。这种方法把重点从训练时更新权重转到部署阶段动态分配测试计算。

这些计算密集型策略在数据中心取得了显著成功，部署到边缘设备上却困难重重。稠密模型的参数增多，浮点运算量也会增加，移动硬件上的时延和功耗会高到用户难以接受，而用户对两者通常很敏感。图 1 详列了稠密 LLM 在内置高通 NPU 的智能手机平台上的推理速度（Qualcomm，2025）。MoE 虽靠稀疏激活降低了单个词元的运算量，却要频繁加载彼此分离的大块专家权重，带来可观的时延。在手机这样的资源受限硬件上，ROM 到 RAM、RAM 到 NPU 的带宽远低于数据中心服务器级 GPU，MoE 的访存模式会成为时延的主要瓶颈。

因此，在边缘设备上扩展 LLM 需要改变以计算为中心的设计。我们在现代移动片上系统（SoC）上观察到，矩阵乘法计算成本高，查表（例如读取 ROM）则比较便宜且省电。模型推理期间，ROM 带宽大多空闲。由此产生一个关键问题。

能否用存储空间扩展模型容量，同时保持推理时延和浮点运算量不变？

为回答这个问题，我们提出了把模型容量与计算成本分离的新 LLM 架构 MeKi（基于记忆的专家知识注入）。正如 MoE 为不同词元调用专门的专家，MeKi 在每一层都从大型记忆库检索词元专属的知识向量，把学到的知识注入隐藏状态。

为兼顾容量与效率，MeKi 在训练和推理时使用不同的结构。训练阶段，MeKi 结合嵌入记忆和非线性投影，学习词元级专家知识表示。低秩门控机制将这些特征与隐藏状态融合，把有用信息注入隐藏序列。训练结束后，我们用重参数化把复杂的投影并入记忆库中的表示，再把记忆库转移到 ROM。这样，原本繁重的在线计算在推理时就成了简洁的静态查表操作。MeKi 与 Transformer 的 FFN 模块并行，几乎无须额外浮点运算就能隐式扩展网络层。

本文有以下贡献。

- 我们提出了以记忆为中心的扩展方法 MeKi，让 LLM 的容量增长与计算分离。我们把每层记忆视为一组携带丰富先验知识的词元级专家，并设计了与 FFN 并行的高效融合架构，借知识注入扩充模型容量。
- 我们提出的重参数化策略兼顾了训练容量与测试效率。训练时可以用复杂的非线性投影，尽可能增强特征表达能力。之后将投影合并为静态嵌入表，实现零成本推理。
- 我们在 0.6B、1.7B 和 4B 三种参数规模上验证了 MeKi 的效果。我们的方法在十个常用基准的评测中优于稠密基线。
- 我们在搭载高通骁龙的安卓设备上测试了 MeKi 和相应基线的推理时延。我们的方法在保持相同推理速度的同时显著提高了性能。

## 2 相关工作

**LLM 架构的演变。** LLM 的发展（Touvron 等，2023，Achiam 等，2023）已到关键转折点。扩展定律仍在大型数据中心推动性能增长，如何在边缘设备上部署这些模型却远未得到充分研究。混合专家（MoE）范式（Shazeer 等，2017，Fedus 等，2022，Liu 等，2024）通过稀疏激活部分参数扩大容量。但在边缘硬件上，动态路由的时延和内存碎片让 MoE 的推理开销很大。本文提出的 MeKi 消除了在线路由成本，能顺畅地预取数据，更适合资源有限的环境。

**借助 RAM 之外的资源扩展。** 一个新兴方向是用外部存储提高模型性能，同时保持活跃内存（RAM）和运算量不变。

1. 检索增强的性能扩展（Khandelwal 等，2019，Borgeaud 等，2022，Asai 等，2024，Huang 等，2024）。从海量语料中检索信息来增强 LLM。
2. 以记忆为中心扩充容量。Zeng 等（2023）的 LookupFFN 探讨了用查找表替换整个 FFN，Sadhukhan 等（2026）用查找表替换部分 FFN。Ding 等（2024）进一步用查找表替换模型的所有线性层。逐层嵌入（PLE，DeepMind，2025）利用以词元 ID 为索引的嵌入记忆增加模型深度，但前向传播时容易形成信息瓶颈。MeKi 在 PLE 的基础上把嵌入记忆与 FFN 并行放置，用以扩大容量。与本研究同期的 Engram（Cheng 等，2026）利用 N 元组统计实现短语级缓存。Engram 依靠在线哈希检索知识，MeKi 用低秩门控机制以词元级专家知识动态增强隐藏状态，因而能更好地适应上下文，边缘部署时的时延也更低。

## 3 架构

### 3.1 概览

本节详述基于记忆的专家知识注入（MeKi）系统的架构。我们先介绍整体框架，再给出各组成部分的具体形式。第 3.2 节介绍训练阶段词元级专家的构成，第 3.3 节阐述如何借低秩特征融合机制把检索到的知识注入隐藏状态，第 3.4 节提出用于优化推理的重参数化策略。

MeKi 的核心动机是把浮点矩阵乘法（FLOPs）的负担转移到高密度记忆查找上，令模型容量与计算成本分离。图 2 展示了 MeKi 如何融入标准 Transformer 层。MeKi 是标准前馈网络（FFN）的一条并行分支。在第 $l$ 层，MeKi 从该层专属的记忆库为每个词元检索特定的知识向量。检索结果用来调节输入隐藏状态，生成适应上下文的专家知识。随后，分支将词元知识投影回模型维度，加到残差流上。关键在于架构在训练与推理时采用不同参数配置。训练时使用复杂的非线性投影学习丰富的表示。部署前用重参数化把复杂计算折叠进记忆库权重，确保推理时延不受影响。

![Figure 2](images/a34-001.png)

图 2　MeKi 架构总览。训练后，所有可重参数化的部分合并为一张静态记忆表，避免额外浮点运算。

> 本书编者补译图内标注　分词器输出词元 ID，经词表嵌入层得到词嵌入。左侧重复 L 层，先做均方根归一化（RMSNorm）、注意力和残差相加，再归一化，送入并行的前馈网络与 MeKi 并汇合、加残差。右侧 MeKi 模块中，词元 ID 在记忆库查表，词嵌入经非线性投影后乘 β，两者相加、归一化、乘 α。这部分可重参数化。融合器接收该值与另一支的输入，输出经投影和归一化。

### 3.2 基于记忆的词元级专家

MeKi 模块将嵌入记忆看作稀疏的词元级专家。混合专家（MoE）模型按路由机制激活不同网络权重。MeKi 直接从只读存储器（ROM）结构检索专家知识，从而确保对任一输入词元只激活其 ID 对应的特定向量。

设输入序列的词元 ID 为 $x\in\{1,\ldots,|V|\}^T$，$T$ 为序列长度，$|V|$ 为词表大小。对第 $l$ 个 Transformer 层，我们定义层专属的记忆嵌入矩阵 $M^l\in\mathbb R^{|V|\times d_{mem}}$。这里 $d_{mem}$ 是记忆维度（如 128 或 256），通常远小于 $d_{model}$。给定输入词元 ID $x_t$，通过标准嵌入查表得到静态记忆向量 $m^l_{static}(x_t)$。

$$
m^l_{static}(x_t)=M^l[x_t].\tag{1}
$$

为了在不增加推理成本的前提下进一步增强专家的表示能力，我们在训练阶段引入动态投影组件。它用非线性投影函数 $G^l(\cdot)$（实际以 SwiGLU 实现）处理全局词嵌入 $E_{global}\in\mathbb R^{|V|\times d_{model}}$。这样模型就能更好地从共享语义空间合成各层专用的知识特征。

$$
m^l_{dyn}(x_t)=G^l(E_{global}[x_t]).\tag{2}
$$

把静态先验知识与动态投影汇集起来，就得到第 $l$ 层第 $t$ 个词元最终的专家向量 $e^l_t$。归一化和两个可学习标量 $\alpha^l$、$\beta^l$ 使融合保持稳定。

$$
e^l_t=\alpha^l\cdot\operatorname{RMSNorm}\left(m^l_{static}(x_t)+\beta^l\cdot m^l_{dyn}(x_t)\right).\tag{3}
$$

其中，$\beta^l$ 让 MeKi 在各层学习静态知识与动态投影特征的混合比例，$\alpha^l$ 则控制各层知识的注入强度。

### 3.3 知识注入

检索到专家向量 $e^l_t$ 后，必须将它注入 Transformer 的隐藏状态流。融合机制是 MeKi 的一项关键设计，调节检索到的专家知识 $e^l_t$ 与第 $t$ 个词元隐藏状态 $h^l_t\in\mathbb R^{d_{model}}$ 的交互。值得注意的是，MeKi 块与 FFN 块共用输入隐藏状态 $H$，其中 $H=\{h^l_1,\ldots,h^l_T\}$ 是前一个归一化层的输出。

我们采用加法门控融合，相比乘法门控，优化过程更加稳定。具体来说，先对隐藏状态做低秩线性投影，再经 sigmoid 激活生成门控信号 $g_t$。

$$
g^l_t=\sigma(W^l_{gate}h^l_t),\quad W^l_{gate}\in\mathbb R^{d_{mem}\times d_{model}}.\tag{4}
$$

随后把门控信号加到专家向量 $e^l_t$ 上，完成调制。换言之，$g^l_t$ 是由上下文决定的逐通道偏移量，用来调整专家知识。

$$
v^l_t=e^l_t+g^l_t.\tag{5}
$$

调制后的向量 $v_t$ 处于记忆维度 $d_{mem}$。为将它注回 Transformer 层的主残差流，我们用另一个线性投影将其升至隐藏维度 $d_{model}$。

$$
y^l_t=\operatorname{RMSNorm}(W^l_{out}v^l_t),\quad W^l_{out}\in\mathbb R^{d_{model}\times d_{mem}}.\tag{6}
$$

接着把 MeKi 模块的最终输出 $y^l_t$ 加到 Transformer 层的残差连接上。以 $F(·)$ 表示 FFN 块，$H$ 表示输入序列，第 $l$ 个 Transformer 层按下式更新输出。

$$
H=\operatorname{RMSNorm}_{pre\_ffn}(A)\tag{7}
$$

$$
H'=F(H)+\operatorname{MeKi}(H)+A,\tag{8}
$$

其中，$A$ 是注意力模块之后残差加法的输出序列。这种并行结构使 MeKi 可以隐式拓宽 Transformer 层，在保留 FFN 模块原连接路径的同时增加容量。

### 3.4 用重参数化加快推理

MeKi 模块中的非线性投影 $G^l(·)$ 显著增强了模型的学习能力，也给前向传播增加了运算量。为实现零成本推理，我们提出一种重参数化技术，将动态投影 $m^l_{dyn}(·)$ 并入静态记忆的嵌入表 $M^l$。

我们观察到，动态投影 $G^l(·)$ 只作用于全局词嵌入权重 $E_{global}$，而这些权重训练后就是常数，可以预先算出投影结果。具体来说，定义新嵌入表 $\widetilde M^l$ 如下。

$$
\widetilde M^l=\operatorname{Re-parameterize}(M^l,E_{global},G^l)\tag{9}
$$

$$
=\alpha^l\cdot\operatorname{RMSNorm}\left(M^l+\beta^l\cdot G^l(E_{global})\right).\tag{10}
$$

用 $\widetilde M^l$ 替换原来的记忆权重 $M^l$，能大幅简化推理时词元级专家向量的求取。新查找表已吸收 $G^l(E_{global}[x_t])$ 这一项，生成专家知识向量 $e^l_t$ 时不再需要矩阵乘法。

于是，推理时的知识检索变成

$$
\tilde e^l_t=\widetilde M^l[x_t],\quad \widetilde M^l\in\mathbb R^{|V|\times d_{mem}},\tag{11}
$$

随后进行轻量融合。融合步骤仅涉及两次规模为 $d_{mem}\times d_{model}$ 的小矩阵乘法和一次加法。因此 MeKi 的推理过程如下。

$$
g^l_t=\sigma(W^l_{gate}h^l_t),\tag{12}
$$

$$
v^l_t=\tilde e^l_t+g^l_t,\tag{13}
$$

$$
y^l_t=\operatorname{RMSNorm}(W^l_{out}v^l_t)\tag{14}
$$

### 3.5 计算复杂度分析

我们按每层、每个词元分析浮点运算量，以说明 MeKi 的效率。

**MeKi 训练的浮点运算量。** 非线性投影 $G^l$ 生成动态知识特征 $m^l_{dyn}(x_t)$，用中间维度为 $d_{model}/2$ 的 SwiGLU 实现。每个词元上，$G^l$ 的浮点运算量为 $O(d_{model}^2+\frac{d_{model}}{2}\cdot d_{mem})$。再计入两个低秩门控投影 $W^l_{gate}$ 和 $W^l_{out}$，MeKi 模块训练时每个词元的运算量为 $O(d_{model}^2+\frac52 d_{model}\cdot d_{mem})$。

**重参数化后的推理运算量。** 去掉计算昂贵的投影 $G^l$ 后，剩下嵌入查表（I/O 成本可忽略）和运算量为 $O(d_{model}\cdot d_{mem})$ 量级的低秩门控投影。由于记忆维度 $d_{mem}\ll d_{model}$（如 128 对 2048），重参数化后的推理把复杂度从矩阵乘法转移到访存带宽上。

**端侧情况。** 一个 $d_{mem}=256$ 的 28 层模型，从 ROM 搬运的记忆权重数量仅为 $d_{mem}\times L=7168$，按 float16 格式，每个词元对应 14KB。在带 NPU 的现代移动 SoC 上，嵌入表通常缓存在高速存储器中，ROM 带宽充裕，例如 UFS-4.0 读取速度达 4.2GB/s（Semiconductor，2025）。因此，重参数化后的模型与不含 MeKi 的基线模型相比，生成词元的时延几乎相同。

## 4 实验

本节评估所提架构，展示 MeKi 如何有效分离参数记忆与计算成本，在综合基准上取得更好表现，且不增加推理时延。

### 4.1 实验设置

**数据集与基线。** 我们使用 FineWeb-Edu-Dedup 数据集（Ben Allal 等，2024）预训练，其中收录了互联网上的优质教育内容。为公平比较，我们随机抽取 500 亿个词元，用同一份 50B 子集预训练文中所有模型。模型采用 Megatron-LM 框架（Shoeybi 等，2019）实现。主要的稠密基线采用 Qwen3-0.6B、-1.7B 和 -4B 的架构（Team，2025）。

表 1　下游任务的零样本表现。我们从头训练 50B 词元，比较 MeKi 与稠密基线。MeKi 在每个模型规模上的平均表现都最好，显示了所提架构的效果。

| RAM 参数量 | 模型 | ROM 权重数 | 速度（词元/秒） | ARC-E | ARC-C | BoolQ | COPA | HellaSwag | LAMBADA | OBQA | PIQA | SCIQ | WinoGrande | 平均 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.6B | 基线 | - | 20.1 | 30.5 | 56.0 | 58.3 | 71.0 | 45.7 | 35.5 | **34.8** | 68.7 | 77.3 | 52.6 | 53.0 |
| 0.6B | MeKi | 0.5B | 19.9 | **33.6** | **60.2** | **63.0** | **72.0** | **49.2** | **39.8** | 34.6 | **70.2** | **78.4** | **53.8** | **55.5** |
| 1.7B | 基线 | - | 13.8 | 34.4 | 61.7 | 58.9 | 69.0 | 51.7 | 41.3 | 37.6 | 70.8 | 80.6 | 53.6 | 56.0 |
| 1.7B | MeKi | 1.1B | 13.7 | **37.9** | **66.2** | **62.4** | **74.0** | **56.6** | **45.6** | **39.0** | **71.7** | **85.4** | **58.7** | **59.7** |
| 4B | 基线 | - | 6.1 | 38.0 | 66.3 | 62.7 | **80.0** | 57.9 | 45.6 | 39.4 | 72.9 | 84.4 | 58.1 | 60.5 |
| 4B | MeKi | 2.8B | 6.1 | **42.2** | **70.2** | **64.4** | 77.0 | **62.3** | **50.1** | **40.2** | **75.4** | **87.2** | **61.6** | **63.0** |

**训练细节。** 所有模型均从头训练，采用 AdamW 优化器（$\beta_1=0.9$，$\beta_2=0.95$）和 BFloat16 混合精度。为保证稳定，权重衰减设为 0.1，梯度裁剪的全局范数阈值为 1.0。学习率按余弦调度，预热 500 步，峰值与最小值分别为 $4.0\times10^{-4}$ 和 $2.0\times10^{-4}$。全局批量为 256，序列长度为 4,096，每步含 100 万个词元。所有模型均训练 50,000 步。表 5 汇总了详细架构和超参数配置。

**评估基准。** 为评估模型表现，我们选取十个公认的基准，沿用 LLaMA（Touvron 等，2023）的做法，按所需推理能力分类。

1. 科学与知识。用 ARC-E/C（Clark 等，2018）、OBQA（Mihaylov 等，2018）和 SciQ（Welbl 等，2017）测试事实检索与科学推理。
2. 常识与因果。用 PIQA（Bisk 等，2020）、COPA（Roemmele 等，2011）和 HellaSwag（Zellers 等，2019）评估物理常识、因果关系和合理续写场景的能力。
3. 理解与逻辑。用 BoolQ（Clark 等，2019）和 WinoGrande（Sakaguchi 等，2021）评估判断是非的阅读理解能力和稳健的代词消解能力。
4. 语言建模。用 LAMBADA（Paperno 等，2016）衡量模型根据大范围篇章上下文预测词语的熟练程度。

### 4.2 实验结果

我们在上述基准上评估预训练检查点的零样本表现／准确率。

**与稠密基线比较。** 表 1 全面比较了 MeKi 和稠密基线在不同基准上的表现。结果清楚地验证了把记忆容量与计算逻辑分开能在浮点运算量不增加的情况下带来显著收益。

- **知识密集型任务。** 在需要回忆事实的任务上，MeKi 优势最大。MeKi-1.7B 在 ARC-Challenge 上得 37.9 分，超过 1.7B 基线（34.4）3.5 分，基本追平大得多的 4B 稠密模型（38.0）。类似地，它在 SciQ 上得到 85.4 分，比基线高 4.8 分。这提示 ROM 能充当扩展的键值存储，保存静态世界知识，减轻 FFN 参数的记忆负担。
- **推理与上下文。** 在 BoolQ 和 HellaSwag 等强调推理的任务上，MeKi-1.7B 分别得 62.4 和 56.6 分，均优于基线（58.9 和 51.7）。值得注意的是，它在语言建模基准 LAMBADA 上获得 45.6 分，与 4B 基线相同（45.6）。这说明注入的“专家向量”为预测长程依赖提供了关键的语义参照，只需 1.7B 活跃参数和外部记忆便能有效模拟 4B 参数模型的容量。

表 2　下游任务的零样本表现。在转存到 ROM 的记忆量相近的情况下，我们比较了 MeKi、PLE（DeepMind，2025）和 Engram（Cheng 等，2026）。星号表示我们复现的结果，详见本页脚注。

| 基准 | 0.6B PLE\* | 0.6B Engram\* | 0.6B MeKi | 1.7B PLE\* | 1.7B Engram\* | 1.7B MeKi |
| --- | --- | --- | --- | --- | --- | --- |
| RAM 参数量 | 0.61B | 0.60B | 0.60B | 1.76B | 1.75B | 1.75B |
| ROM 权重数 | 0.54B | 0.62B | 0.54B | 1.09B | 1.24B | 1.09B |
| ARC-C | 31.5 | 31.4 | **33.6** | 33.7 | 36.8 | **37.9** |
| ARC-E | 58.8 | **60.3** | 60.2 | 62.3 | 65.8 | **66.2** |
| BoolQ | 57.9 | 61.9 | **63.0** | 61.6 | 60.9 | **62.4** |
| COPA | 67.0 | 68.0 | **72.0** | 73.0 | 72.0 | **74.0** |
| HellaSwag | 46.6 | 45.3 | **49.2** | 52.7 | 54.0 | **56.6** |
| LAMBADA | 36.1 | 34.5 | **39.8** | 41.5 | 42.3 | **45.6** |
| OBQA | **35.0** | 33.6 | 34.6 | 36.4 | 36.0 | **39.0** |
| PIQA | 69.1 | 69.2 | **70.2** | 69.7 | **71.9** | 71.7 |
| SCIQ | **80.3** | 78.5 | 78.4 | 81.8 | 83.0 | **85.4** |
| WinoGrande | 52.9 | **54.5** | 53.8 | 57.4 | 56.3 | **58.7** |
| 平均 | 53.5 | 53.7 | **55.5** | 57.0 | 57.9 | **59.7** |

![Figure 3](images/a34-003.png)

图 3　不同方法的验证损失比较。MeKi 优于基线和 Engram。

> 本书编者补译图内标注　横轴为训练步数（0 至 50,000，间隔 10,000），纵轴为验证损失（2.2 至 3.0，间隔 0.1）。蓝、绿、红依次为基线、Engram、MeKi，虚线表示 0.6B，实线表示 1.7B。

**与稀疏记忆架构比较。** 为评估我们提出的架构，我们比较了² MeKi、PLE（DeepMind，2025）及 Engram（Cheng 等，2026）。如表 2 所示，MeKi-1.7B 平均得分 59.7，分别超过 PLE 和 Engram 2.7 分和 1.8 分。图 3 的验证损失曲线表明，无论是 0.6B 还是 1.7B 规模，MeKi 都大幅领先其他方法。这些结果表明，MeKi 在扩展存储之余，还能更有效地把大规模静态知识融入 Transformer 主干。

**推理时延。** 表 1 报告了 MeKi 架构与对应稠密基线的生成速度（词元/秒）。测试使用搭载高通骁龙 8 Elite 平台的安卓智能手机，KV 缓存长度设为 10K。推理期间，MeKi 在 RAM 中保留与稠密基线同样多的活跃参数。重参数化后把记忆权重转存到 ROM，直接按词元 ID 异步预取，额外时延几乎为零。

² 我们根据 Gemma-3n 官方代码实现 PLE，根据官方 GitHub 仓库实现 Engram。

表 3　使用不同类型记忆的零样本表现。两种变体也都基于 0.6B 基线。

| 模型 | $m^l_{static}$ | $m^l_{dyn}$ | ARC-E | ARC-C | BoolQ | COPA | HellaSwag | LAMBADA | OBQA | PIQA | SCIQ | WinoGrande | 平均 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 基线-0.6B | × | × | 30.5 | 56.0 | 58.3 | 71.0 | 45.7 | 35.5 | 34.8 | 68.7 | 77.3 | 52.6 | 53.0 |
| 仅静态-0.6B | ✓ | × | 32.8 | 59.7 | 61.4 | 71.0 | 49.0 | 37.4 | **36.0** | 69.1 | 79.2 | 52.4 | 54.8 |
| 仅动态-0.6B | × | ✓ | 31.2 | 57.5 | 62.0 | 71.0 | 47.7 | 39.0 | 35.6 | 69.3 | **79.5** | **54.1** | 54.7 |
| MeKi-0.6B | ✓ | ✓ | **33.6** | **60.2** | **63.0** | **72.0** | **49.2** | **39.8** | 34.6 | **70.2** | 78.4 | 53.8 | **55.5** |

表 4　在不同位置加入 MeKi 模块的零样本表现。所有模型都基于 MeKi-0.6B。

| 位置 | ARC-E | ARC-C | BoolQ | COPA | HellaSwag | LAMBADA | OBQA | PIQA | SCIQ | WinoGrande | 平均 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ①与 FFN 并行 | **33.6** | 60.2 | **63.0** | **72.0** | **49.2** | **39.8** | 34.6 | **70.2** | 78.4 | 53.8 | **55.5** |
| ②与注意力并行 | 31.4 | **61.0** | 61.7 | 71.0 | 48.4 | 38.6 | **36.0** | 69.0 | 78.4 | **55.8** | 55.1 |
| ③注意力之后 | 31.7 | 60.2 | 58.9 | 71.0 | 48.6 | 37.4 | 35.8 | 69.0 | **81.7** | 54.9 | 54.9 |
| ④FFN 之后 | 33.3 | 60.4 | 61.4 | 71.0 | 46.9 | 38.7 | 33.2 | 69.5 | 79.4 | 53.3 | 54.7 |

## 5 消融实验与分析

本节分析 MeKi 的关键架构选择，探究它们对整体表现的贡献。所有实验沿用第 4.1 节的设置。

### 5.1 静态记忆与动态记忆的作用

为验证 MeKi 模块中两个不同记忆组件各自的贡献，我们在训练时分别禁用静态记忆检索 $m^l_{static}$ 或动态记忆投影 $m^l_{dyn}$。表 3 汇总了结果，下面给出分析。

**仅静态。** 首先评估只依赖可训练记忆嵌入表 $M^l$ 的变体。此时式（3）简化为

$$
e^l_t=\alpha^l\cdot\operatorname{RMSNorm}(M^l[x_t]).\tag{15}
$$

与 0.6B 基线相比，该变体显著改善了表现（平均分由 53.0 增至 54.8）。结果说明静态记忆能直接在嵌入空间有效学习词元级先验和事实知识。

**仅动态。** 接着考察移除静态记忆表 $M^l$ 的变体。对全局词嵌入施加非线性投影 $G^l$，得到词元级专家。此时式（3）简化为

$$
e^l_t=\alpha^l\cdot\operatorname{RMSNorm}\left(\beta^l\cdot G^l(E_{global}[.x_t])\right).\tag{16}
$$

该变体表现与仅静态的变体相近。这提示复杂的非线性变换能从全局语义空间合成富有表现力的逐层特征，即使各层没有专属记忆，也能增强模型的表示能力。

MeKi-0.6B 通过可学习系数 $\alpha^l$ 和 $\beta^l$ 整合两个组件，在多数基准上都胜过仅静态和仅动态的变体。稳定的增益（比仅静态高 0.7 分，比仅动态高 0.8 分）提示静态记忆和动态投影捕捉到互补信息。两者结合使模型能充分利用存储预算注入知识。

### 5.2 注入记忆的最佳位置

我们研究在 Transformer 层的哪个位置引入 MeKi 模块最好。如第 5.2 节所示，我们比较四种位置，① 与 FFN 并行，② 与注意力并行，③ 在注意力之后，④ 在 FFN 之后。

![Figure 4](images/a34-002.png)

![Figure 4](images/a34-004.png)

图 4　左图为架构中引入 MeKi 模块的四个候选位置，右图为各位置的验证损失。

> 本书编者补译图内标注　左侧 ATTN 表示注意力，FFN 表示前馈网络。右图比较 MeKi 的不同位置，蓝、红、绿、橙线分别对应 ① 至 ④。横轴为步数（0 至 50,000，间隔 10,000），纵轴为验证损失（2.40 至 2.80，间隔 0.05）。

![Figure 5](images/a34-005.png)

![Figure 5](images/a34-006.png)

图 5　不同特征融合策略的验证损失。

> 本书编者补译图内标注　左为 0.6B、记忆维度 128，右为 1.7B、维度 256。横轴为步数（0 至 50,000，间隔 10,000），纵轴标为语言模型损失，刻度分别为 2.50 至 2.90、2.35 至 2.70，每格 0.05。蓝、红、绿、橙依次为乘法 Sigmoid、加法 Sigmoid、乘法 SiLU、加法 SiLU。

表 4 显示，选项 ① 即与 FFN 并行，在十个下游任务上的平均分最高。第 5.2 节还显示，选项 ① 在训练中的验证损失最优。选项 ③ 和 ④ 表现最差，我们推测是因为单独使用 MeKi 时，内部的低秩门控结构形成了信息瓶颈，导致表现下降。选项 ② 次优，原因在于注意力负责建立序列中不同词元之间的全局依赖。在位置 ②，词元级专家知识的作用要比与 FFN 并行扩容时弱得多。

### 5.3 最优特征融合方式

怎样把检索到的知识向量 $e^l_t$ 融入 Transformer 块，直接关系到能否充分利用记忆专家。为节省浮点运算，MeKi 在低秩空间操作，将专家知识 $e^l_t$ 注入带有上下文的词元隐藏状态 $h^l_t$。

$$
v^l_t=e^l_t+g^l_t=e^l_t+\sigma(W^l_{gate}h^l_t).\tag{17}
$$

我们共探索了以下四种特征融合策略。为简明起见，略去上下标。

- 加法 Sigmoid　$v=e+\sigma(W_{gate}h)$

- 乘法 Sigmoid　$v=e\odot\sigma(W_{gate}h)$

- 加法 SiLU　$v=e+\operatorname{SiLU}(W_{gate}h)$

- 乘法 SiLU　$v=e\odot\operatorname{SiLU}(W_{gate}h)$

以 MeKi-0.6B 和 MeKi-1.7B 为基础，我们从头训练了所有变体，图 5 显示相应训练损失曲线。曲线表明，这几种融合策略中“加法 Sigmoid”效果最好。

![Figure 6](images/a34-009.png)

![Figure 6](images/a34-010.png)

图 6　不同记忆容量下的最终验证损失。所有模型均从头训练 500 亿个词元。

> 本书编者补译图内标注　左图蓝点为采用不同记忆维度的 MeKi-0.6B，右图红点为对应的 MeKi-1.7B。横轴是对数刻度的记忆权重数，五个取值分别见第 5.4 节。纵轴为验证损失，左图刻度 2.415 至 2.435，间隔 0.005，右图 2.246 至 2.254，间隔 0.002。数据点未标精确值。

![Figure 7](images/a34-007.png)

![Figure 7](images/a34-008.png)

图 7　逐层 KL 散度分析。MeKi 在各层的散度都更低，显示它能加速预测收敛。

> 本书编者补译图内标注　横轴是层索引（左图 0 至 27，右图 0 至 35，主刻度间隔 5），纵轴为 KL 散度（左图刻度 0、2、4、6，右图 0、2、4）。左为 1.7B，右为 4B，红色是 MeKi，蓝色是基线。末层两线均到 0。

### 5.4 记忆容量的扩展定律

我们考察知识向量所用记忆维度 $d_{mem}$ 的影响，以此研究 MeKi 架构的扩展特性。对 MeKi-0.6B，我们将 $d_{mem}$ 依次设为 [64, 96, 128, 160, 192]，相应的记忆容量为 [2.72 × 10⁸, 4.08 × 10⁸, 5.44 × 10⁸, 6.80 × 10⁸, 8.15 × 10⁸]。记忆权重数按 $L\times|V|\times d_{mem}$ 计算，$L$ 是 Transformer 层数。同样，对 MeKi-1.7B，令 $d_{mem}$ 依次取 [192, 256, 320, 384, 448]，相应的记忆容量为 [8.15 × 10⁸, 1.09 × 10⁹, 1.36 × 10⁹, 1.63 × 10⁹, 1.90 × 10⁹]。

图 6 给出了在训练数据预算相同且活跃参数预算固定时不同模型的最终验证损失。与预期一致，模型表现随记忆容量变化始终呈对数线性趋势。为平衡存储成本（例如 ROM 空间）与模型容量，我们在主要实验中选取的最佳折中是让 MeKi-0.6B 的 $d_{mem}=128$，MeKi-1.7B 的 $d_{mem}=256$。

### 5.5 加快预测收敛

我们用 LogitLens（nostalgebraist，2020）考察预测如何逐层演变。把各层中间隐藏状态输入最终分类头，计算这些早期预测与最终输出分布之间的 KL 散度。这个量衡量了潜在表示朝最终预测状态收敛的程度。

图 7 的统计结果取自验证集抽样的 10K 个词元的平均值。与基线相比，MeKi 在所有层上都呈现出系统性更低的 KL 散度。持续较低的数值说明 MeKi 促使中间特征分布更快地与最终输出对齐。这提示 MeKi 通过从各层专属记忆库检索知识向量加快了预测收敛，让模型在网络内部更早达到高置信度状态。

### 5.6 扩大训练时的浮点运算量

训练时，投影器 $G^l(·)$ 将全局词嵌入动态映射到 MeKi 各层较低维的知识空间。我们尝试用一个简单线性投影层作为 $G^l$，替代现用的 SwiGLU 函数。所有规模的模型都出现了训练损失曲线变差、下游表现下降的情况。推理阶段，不论如何构造投影 $G^l$，它都会经重参数化吸收到最终的嵌入记忆 $\widetilde M^l$ 中，完全不带来计算开销。这提示，即使这些浮点运算在推理时一次都用不到，增加训练阶段的运算量仍有助于提升最终表现。

## 6 结论

MeKi 为扩展 LLM 引入了一种基于记忆的新范式。它利用充足的 ROM 空间绕开端侧资源限制，使模型容量与计算成本分离。MEKI 通过重参数化，把训练时的额外计算转化为静态记忆查找表，既能利用存储有效扩展端侧模型容量，又实现了零额外推理时延。大量实验表明，我们的方法使 1.7B 模型的表现足以媲美 4B 稠密模型，同时在高通骁龙硬件上保持相同的解码速度。结果证实，把扩展瓶颈从计算转到记忆，是在端侧实现强大 AI 能力的高效策略。

## 参考文献

Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. Gpt-4 technical report. arXiv preprint arXiv:2303.08774, 2023.

Ebtesam Almazrouei, Hamza Alobeidli, Abdulaziz Alshamsi, Alessandro Cappelli, Ruxandra Cojocaru, Mérouane Debbah, Étienne Goffinet, Daniel Hesslow, Julien Launay, Quentin Malartic, et al. The falcon series of open language models. arXiv preprint arXiv:2311.16867, 2023.

Akari Asai, Zeqiu Wu, Yizhong Wang, Avirup Sil, and Hannaneh Hajishirzi. Self-rag: Learning to retrieve, generate, and critique through self-reflection. 2024.

Loubna Ben Allal, Anton Lozhkov, Guilherme Penedo, Thomas Wolf, and Leandro von Werra. Smollm-corpus, 2024. URL https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus.

Yonatan Bisk, Rowan Zellers, Jianfeng Gao, Yejin Choi, et al. Piqa: Reasoning about physical commonsense in natural language. In Proceedings of the AAAI conference on artificial intelligence, volume 34, pp. 7432–7439, 2020.

Sebastian Borgeaud, Arthur Mensch, Jordan Hoffmann, Trevor Cai, Eliza Rutherford, Katie Millican, George Bm Van Den Driessche, Jean-Baptiste Lespiau, Bogdan Damoc, Aidan Clark, et al. Improving language models by retrieving from trillions of tokens. In International conference on machine learning, pp. 2206–2240. PMLR, 2022.

Xin Cheng, Wangding Zeng, Damai Dai, Qinyu Chen, Bingxuan Wang, Zhenda Xie, Kezhao Huang, Xingkai Yu, Zhewen Hao, Yukun Li, et al. Conditional memory via scalable lookup: A new axis of sparsity for large language models. arXiv preprint arXiv:2601.07372, 2026.

Christopher Clark, Kenton Lee, Ming-Wei Chang, Tom Kwiatkowski, Michael Collins, and Kristina Toutanova. Boolq: Exploring the surprising difficulty of natural yes/no questions. arXiv preprint arXiv:1905.10044, 2019.

Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa Schoenick, and Oyvind Tafjord. Think you have solved question answering? try arc, the ai2 reasoning challenge. arXiv preprint arXiv:1803.05457, 2018.

Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, et al. Training verifiers to solve math word problems. arXiv preprint arXiv:2110.14168, 2021.

Google DeepMind. Gemma 3n. 2025. URL https://ai.google.dev/gemma/docs/gemma-3n.

Ning Ding, Yehui Tang, Haochen Qin, Zhenli Zhou, Chao Xu, Lin Li, Kai Han, Heng Liao, and Yunhe Wang. Memoryformer: Minimize transformer computation by removing fully-connected layers. Advances in Neural Information Processing Systems, 37:20259–20275, 2024.

William Fedus, Barret Zoph, and Noam Shazeer. Switch transformers: Scaling to trillion parameter models with simple and efficient sparsity. Journal of Machine Learning Research, 23(120):1–39, 2022.

Jordan Hoffmann, Sebastian Borgeaud, Arthur Mensch, Elena Buchatskaya, Trevor Cai, Eliza Rutherford, Diego de Las Casas, Lisa Anne Hendricks, Johannes Welbl, Aidan Clark, et al. Training compute-optimal large language models. arXiv preprint arXiv:2203.15556, 2022.

Zihao Huang, Qiyang Min, Hongzhi Huang, Defa Zhu, Yutao Zeng, Ran Guo, and Xun Zhou. Ultra-sparse memory network. arXiv preprint arXiv:2411.12364, 2024.

Albert Q Jiang, Alexandre Sablayrolles, Antoine Roux, Arthur Mensch, Blanche Savary, Chris Bamford, Devendra Singh Chaplot, Diego de las Casas, Emma Bou Hanna, Florian Bressand, et al. Mixtral of experts. arXiv preprint arXiv:2401.04088, 2024.

Jared Kaplan, Sam McCandlish, Tom Henighan, Tom B Brown, Benjamin Chess, Rewon Child, Scott Gray, Alec Radford, Jeffrey Wu, and Dario Amodei. Scaling laws for neural language models. arXiv preprint arXiv:2001.08361, 2020.

Urvashi Khandelwal, Omer Levy, Dan Jurafsky, Luke Zettlemoyer, and Mike Lewis. Generalization through memorization: Nearest neighbor language models. arXiv preprint arXiv:1911.00172, 2019.

Aixin Liu, Bei Feng, Bing Xue, Bingxuan Wang, Bochao Wu, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chenyu Zhang, Chong Ruan, et al. Deepseek-v3 technical report. arXiv preprint arXiv:2412.19437, 2024.

Todor Mihaylov, Peter Clark, Tushar Khot, and Ashish Sabharwal. Can a suit of armor conduct electricity? a new dataset for open book question answering. arXiv preprint arXiv:1809.02789, 2018.

nostalgebraist. Interpreting GPT: the logit lens. LessWrong, 2020. URL https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens.

Denis Paperno, Germán Kruszewski, Angeliki Lazaridou, Ngoc-Quan Pham, Raffaella Bernardi, Sandro Pezzelle, Marco Baroni, Gemma Boleda, and Raquel Fernández. The lambada dataset: Word prediction requiring a broad discourse context. In Proceedings of the 54th annual meeting of the association for computational linguistics (volume 1: Long papers), pp. 1525–1534, 2016.

Guilherme Penedo, Hynek Kydlíček, Anton Lozhkov, Margaret Mitchell, Colin A Raffel, Leandro Von Werra, Thomas Wolf, et al. The fineweb datasets: Decanting the web for the finest text data at scale. Advances in Neural Information Processing Systems, 37:30811–30849, 2024.

Qualcomm. Qualcomm snapdragon mobile processors. 2025. URL https://www.qualcomm.com/processors/mobile-processors/.

Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, and Peter J Liu. Exploring the limits of transfer learning with a unified text-to-text transformer. Journal of machine learning research, 21(140):1–67, 2020.

Melissa Roemmele, Cosmin Adrian Bejan, and Andrew S Gordon. Choice of plausible alternatives: An evaluation of commonsense causal reasoning. In AAAI spring symposium: logical formalizations of commonsense reasoning, pp. 90–95, 2011.

Ranajoy Sadhukhan, Sheng Cao, Harry Dong, Changsheng Zhao, Attiano Purpura-Pontoniere, Yuandong Tian, Zechun Liu, and Beidi Chen. Stem: Scaling transformers with embedding modules. arXiv preprint arXiv:2601.10639, 2026.

Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin Choi. Winogrande: An adversarial winograd schema challenge at scale. Communications of the ACM, 64(9):99–106, 2021.

Samsung Semiconductor. Mobile storage’s big leap forward. 2025. URL https://semiconductor.samsung.com/estorage/ufs/ufs-4-0/.

Noam Shazeer. Glu variants improve transformer. arXiv preprint arXiv:2002.05202, 2020.

Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton, and Jeff Dean. Outrageously large neural networks: The sparsely-gated mixture-of-experts layer. arXiv preprint arXiv:1701.06538, 2017.

Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, Jared Casper, and Bryan Catanzaro. Megatron-lm: Training multi-billion parameter language models using model parallelism. arXiv preprint arXiv:1909.08053, 2019.

Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling llm test-time compute optimally can be more effective than scaling model parameters, 2024. URL https://arxiv.org/abs/2408.03314, 20, 2024.

Qwen Team. Qwen3 technical report, 2025. URL https://arxiv.org/abs/2505.09388.

Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, et al. Llama: Open and efficient foundation language models. arXiv preprint arXiv:2302.13971, 2023.

Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al. Chain-of-thought prompting elicits reasoning in large language models. Advances in neural information processing systems, 35:24824–24837, 2022.

Johannes Welbl, Nelson F Liu, and Matt Gardner. Crowdsourcing multiple choice science questions. arXiv preprint arXiv:1707.06209, 2017.

Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Thomas L Griffiths, Yuan Cao, and Karthik Narasimhan. Tree of thoughts: Deliberate problem solving with large language models, 2023. URL https://arxiv.org/abs/2305.10601, 3:1, 2023.

Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi. Hellaswag: Can a machine really finish your sentence? arXiv preprint arXiv:1905.07830, 2019.

Zhanpeng Zeng, Michael Davies, Pranav Pulijala, Karthikeyan Sankaralingam, and Vikas Singh. Lookupffn: making transformers compute-lite for cpu inference. In International Conference on Machine Learning, pp. 40707–40718. PMLR, 2023.

## A 附录

### A.1 模型架构与超参数明细

表 5　模型架构详情和训练超参数。

| 超参数 | MeKi-0.6B | MeKi-1.7B | MeKi-4B |
| --- | --- | --- | --- |
| RAM参数量 | 0.60B | 1.75B | 4.12B |
| ROM权重数 | 0.54B | 1.09B | 2.80B |
| 训练词元数 | 50B | 50B | 50B |
| 层数 | 28 | 28 | 36 |
| 隐藏维度 $d_{model}$ | 1024 | 2048 | 2560 |
| MeKi维度 $d_{mem}$ | 128 | 256 | 512 |
| 中间维度 | 3072 | 6144 | 9728 |
| 注意力模块 | 分组查询注意力 | 分组查询注意力 | 分组查询注意力 |
| RoPE角度θ | 500000 | 500000 | 500000 |
| 训练步数θ | 50000 | 50000 | 50000 |
| 序列长度 | 4096 | 4096 | 4096 |
| 词表大小 | 151680 | 151680 | 151680 |
| 批量 | 256 | 256 | 256 |
| 基础学习率 | 4e-4 | 4e-4 | 4e-4 |
| 学习率调度 | 余弦 | 余弦 | 余弦 |
| Adam系数β | (0.9, 0.95) | (0.9, 0.95) | (0.9, 0.95) |
| 权重衰减 | 0.1 | 0.1 | 0.1 |
| 梯度裁剪 | 1.0 | 1.0 | 1.0 |

### A.2 NPU 推理分项统计

![Figure 8](images/a34-011.png)

图 8　NPU 推理时不同模型组件的耗时占比。

> 本书编者补译图内标注　按注意力计算（黄）、注意力 DMA（蓝）、FFN 计算（绿）、FFN DMA（橙）的顺序，Qwen3-0.6B 为 60%、22%、7%、10%，Qwen3-1.7B 为 33%、35%、14%、17%，Qwen3-4B 为 32%、15%、14%、38%。图示各组均合计 99%，按图保留。

针对小规模 Qwen3 系列模型，我们测量了端侧推理过程中各组件的耗时百分比。这些统计来自在高通骁龙 8 Elite 上对生成速度（词元/秒）的测量，KV 缓存长度为 10K。

DMA 部分指将相应参数从 RAM 搬运至 NPU 的时间。推理时，Qwen3-4B 用 38% 的时间将 FFN 参数从 RAM 搬到 NPU。实际上，FFN 计算所花时间少于参数搬运，占推理时间的 32%。DMA 耗时成了主要瓶颈，导致稠密 LLM 增加参数量后在 NPU 上的推理大幅变慢。部署 MoE 架构需要的 DMA 时间比稠密 LLM 多得多。
