# 全文翻译:Android-2026-05-18-Scaling-LLM-NPU

> 源 PDF:[[01-paper.pdf]]
> 翻译模型:deepseek-chat
> 生成时间:2026-07-01T01:25:35+08:00
> PDF 抽取页数:17
> 抽取文本规模:68270 compact chars

---
在智能手机上利用移动 NPU 扩展 LLM 测试时计算

Zixu Hao  Jianyu Wei  Tuowei Wang  
清华大学  中国科学技术大学  清华大学  
haozx23@mails.tsinghua.edu.cn  noob@mail.ustc.edu.cn  wtw23@mails.tsinghua.edu.cn  

Minxing Huang  Huiqiang Jiang  Shiqi Jiang  
清华大学  微软研究院  微软研究院  
huangmx25@mails.tsinghua.edu.cn  hjiang@microsoft.com  shijiang@microsoft.com  

arXiv:2509.23324v1 [cs.DC] 2025年9月27日  

Ting Cao∗  Ju Ren∗  
清华大学人工智能产业研究院 (AIR)  清华大学  
tingcao@mail.tsinghua.edu.cn  renju@tsinghua.edu.cn  

摘要  
在移动设备上部署大型语言模型(LLM)面临小模型性能不足和大模型资源消耗过高的双重挑战。本文指出,在典型的 LLM 推理过程中,移动神经处理单元(NPU)的计算资源,特别是其矩阵乘法单元,并未得到充分利用。为了利用这部分闲置的计算能力,我们提出在移动 NPU 上应用并行测试时扩展技术,以提升较小 LLM 的性能。然而,这种方法面临 NPU 固有的挑战,包括对细粒度量化的硬件支持不足以及通用计算效率低下。为克服这些困难,我们引入了两项关键技术:一种硬件感知的分块量化方案,将分组量化与 NPU 的内存访问模式对齐;以及基于查找表(LUT)的高效替代方案,用于实现 Softmax 和反量化等复杂操作。我们设计并实现了一个端到端的推理系统,利用 NPU 的计算能力在 Qualcomm Snapdragon 平台上支持测试时扩展。实验表明,我们的方法带来了显著的加速:混合精度通用矩阵乘法(GEMM)最高加速 19.0 倍,Softmax 最高加速 2.2 倍。更重要的是,我们证明,采用测试时扩展的小模型能够达到甚至超越大模型的准确率,实现了新的性能-成本帕累托前沿。

CCS 概念:• 计算机系统组织 → 单指令多数据;• 以人为中心的计算 → 普适与移动设备;• 计算方法 → 自然语言处理。

关键词:神经处理单元,移动设备,大型语言模型

ACM 引用格式:  
Zixu Hao, Jianyu Wei, Tuowei Wang, Minxing Huang, Huiqiang Jiang, Shiqi Jiang, Ting Cao, and Ju Ren. 2026. 在智能手机上利用移动 NPU 扩展 LLM 测试时计算. 收录于欧洲计算机系统会议 (EUROSYS '26), 2026年4月27–30日, 英国苏格兰爱丁堡. ACM, 纽约, 美国, 17页. https://doi.org/10.1145/3767295.3769382

1  引言

随着商用硬件和算法的进步,在移动设备上部署大型语言模型(LLM)正变得越来越可行。许多专为移动设备定制的语言模型已经出现,包括 Llama 3.2 [42]、MiniCPM [23, 72]、Gemma [56, 57]。然而,这些模型的性能通常不如其更大的对应版本。提升模型性能的一种直接方法是扩大模型规模,但这会显著增加内存消耗和带宽需求,给资源受限的移动平台带来严峻挑战。

最近,一种名为“测试时扩展”的新范式通过增加推理时的计算量,为增强 LLM 能力带来了新的机遇。并行测试时扩展方法涉及生成多条路径,并在众多生成候选中选择最佳样本 [3, 5, 24, 37, 54, 61, 63, 67]。到目前为止,这些方法仅限于计算资源充足的云端或离线环境。
EUROSYS ’26,2026年4月27–30日,英国苏格兰爱丁堡  Zixu Hao 等人
直观来看,在移动设备上采用测试时扩展技术来提升 LLM 的生成质量,似乎并不现实。智能手机等移动设备通常被认为是资源受限的,而 LLM 推理又以高资源消耗著称。在此基础上,在运行时扩展计算资源需要更多的算力。

然而,近年来神经处理单元(NPU)在移动 SoC 中的集成开始改变这一局面。包括高通、英特尔和 AMD 在内的厂商已经设计并集成了 NPU 来加速 AI 工作负载 [10, 41, 52]。这些 NPU 不仅实现了高峰值计算能力,而且发展迅速:高通声称其骁龙 X Elite 中的 Hexagon NPU 可提供 45 TOPS 的 INT8 性能 [26],而最新几代 AMD NPU 的性能提升了 3.1 倍 [25]。这些发展正在改变移动设备的计算能力。

我们发现,移动 NPU 通过专为大型矩阵块设计的专用矩阵乘法单元实现了高峰值性能。然而,在典型的 LLM 推理中,GEMM 运算在解码阶段通常会退化为 GEMV,导致硬件利用率低下,并浪费了为大型块优化的矩阵单元的计算能力。这种低利用率反而提供了一个机会:增加采样并行度的测试时扩展方法可以利用这种可用的计算能力,而不会显著增加推理开销。

尽管存在这种潜力,但在移动 NPU 上实现高效的测试时扩展面临着巨大的硬件挑战,我们将其归纳为两个方面:

*   **精度**:移动 NPU 最初是为粗粒度量化模型设计的,缺乏对细粒度分组量化的原生支持,而这对于以低位宽部署的现代 LLM 至关重要。我们观察到,使用传统逐通道方法量化的模型在推理任务上性能严重下降,而这些任务对于测试时扩展至关重要。
*   **效率**:虽然 NPU 擅长矩阵乘法,但需要支持测试时扩展工作负载。为了满足设备上的资源约束和精度要求,我们主要采用仅权重的 4 位细粒度分组量化。针对由此产生的效率挑战,我们的解决方案包含以下关键技术:

    *   **硬件感知的 Tile 量化方案**:我们提出了一种新颖的矩阵和向量单元感知的量化布局。通过在量化前后进行权重布局变换,我们在硬件友好的 tile 上应用细粒度分组量化,并与 NPU 的内存访问模式对齐,从而最小化运行时内存访问开销并最大化向量计算利用率。
    *   **基于高效查找表(LUT)的计算**:我们用高效的查表(LUT)指令替换了复杂的关键操作,包括 Softmax 中的指数计算和混合精度 GEMM 中的反量化过程,从而缓解了向量单元上的计算瓶颈。

我们在三代高通骁龙平台上评估了我们的系统。与基线相比,我们提出的技术为混合精度 GEMM 带来了高达 19.0 倍的加速,为 Softmax 带来了 2.2 倍的加速。结果证明了利用移动 NPU 进行 LLM 测试时扩展工作负载的有效性。值得注意的是,我们表明测试时扩展实现了最先进的性能-成本权衡:使用较小模型进行测试时扩展可以匹配甚至超越未使用扩展的较大模型的性能。据我们所知,这是首个探索在移动设备上使用 NPU 进行 LLM 测试时扩展方法的可行性并评估其权衡的工作。我们的贡献总结如下:

*   我们分析了现代移动 NPU 的架构,并识别出在 LLM 解码阶段专用矩阵单元利用率不足的问题。
*   我们提出了两种技术:一种硬件感知的 tile 量化方案和基于 LUT 的计算,以加速移动 NPU 上的 LLM 测试时扩展。
其通用向量单元提供的计算吞吐量和内存带宽有限。LLM推理中用于测试时扩展的许多关键非矩阵计算必须在向量单元上运行,这成为了一个突出的瓶颈。此外,宽SIMD向量组件与数据粒度之间的不匹配,加上硬件内存访问的限制,使得软件难以充分利用向量单元的计算能力,进一步加剧了问题。

为了解决这些挑战,我们提出了一种端到端的LLM推理系统,该系统利用丰富的计算资源。

* 我们设计并实现了一个端到端的LLM推理系统2,该系统利用移动NPU来支持测试时扩展工作负载,且对专有软件栈的依赖最小。
* 我们证明,测试时扩展可以有效地利用原本闲置的NPU计算能力来增强设备端小语言模型的生成质量,在准确性和成本方面实现了相比传统模型扩展的帕累托前沿性能。这为在移动设备上部署LLM开辟了新的机遇。

1 该值通过将AMD Ryzen AI 9 HX 370 NPU的50 TOPS除以AMD Ryzen 7 8845HS NPU的16 TOPS得到。  
2 我们的代码可在 https://github.com/haozixu/llama.cpp-npu (主仓库) 和 https://github.com/haozixu/htp-ops-lib (算子库) 获取。

[来源页 3]
在智能手机上利用移动NPU扩展LLM测试时计算  EUROSYS '26,2026年4月27-30日,英国苏格兰爱丁堡

Best-of-N  束搜索  
架构。此类NPU在硬件执行模型上与常见GPU存在显著差异。如图2所示,在GPU的SIMT模型中,不同线程可以独立执行分支、内存访问和计算;而在NPU基于SIMD的执行模型中,单个线程对大型向量或矩阵数据块进行操作。在硬件层面,NPU通常采用更少的硬件线程,并使用VLIW架构来减少控制逻辑开销。与GPU相比,NPU牺牲了编程灵活性和易用性,以换取更高的执行效率和能效。

最终补全  最终补全  
剪枝  选择  
应用ORM  应用PRM  
补全  补全  

图1. 两种典型的测试时扩展方法:Best-of-N和束搜索。

![图 1](articles/a81/images/a81-001.png)

T0  T1  T2  T3  T0  T1
2  背景

2.1  测试时扩展 LLM 计算

并行测试时扩展已成为一种流行且有效的全新范式,无需修改模型参数即可提升模型精度;相反,它在测试时投入更多计算。最简单的测试时扩展方法是多数投票和自一致性 [3, 61],用于从多组生成样本中选出最一致的答案。对于结果可验证的数学或编程问题,以及具有奖励模型(即结果奖励模型)的领域,可以从完成的样本集中选择得分最高的选项,这种策略称为 Best-of-N [54]。通过前瞻展开,类似于蒙特卡洛树搜索(MCTS)的方法可以从部分生成的序列中选择最优路径,从而衍生出直接对中间结果进行评分的过程奖励模型(PRM)[14, 45, 60, 74]。借助 PRM 的辅助,无需前瞻的步骤级波束搜索 [54, 63] 会动态丢弃低质量的生成路径,以平衡探索与利用。图 1 展示了两种流行测试时扩展方法的算法。

2.2  神经网络处理单元

随着 AI 工作负载的增长,现代 SoC 越来越多地集成 NPU 以加速神经网络推理 [10, 41, 52]。NPU 的特点是专门加速低精度、计算密集型的核心神经网络运算(例如 GEMM),在提供极高计算吞吐量的同时保持良好能效。

一种广泛采用的 NPU 架构采用“向量 + 矩阵”组合,其中矩阵单元加速矩阵乘法和卷积等运算,向量单元处理归一化和复杂激活函数等通用计算。著名的例子包括高通 Hexagon NPU [41]、华为昇腾 NPU [32]、AMD XDNA NPU [52]、英特尔 NPU [10] 以及英特尔 Gaudi HPU [11] 均采用此类架构。

[来源页 4]
EUROSYS '26,2026 年 4 月 27–30 日,英国苏格兰爱丁堡  Zixu Hao 等

  ×6~8  ×4~6  (a) 第一级
  32 列
  标量核心  HVX:向量核心  HMX:  2 行
  a0 a1 a 2 a3 a4 a5 a6 a7  ... a24 a25 a26 a27 a28 a29 a30 a31
  矩阵核心  b0 b1 b 2 b3 b4 b5 b6 b7  b24 b25 b26 b27 b28 b29 b30 b31
  VLIW 槽位  向量资源
  累加器
  S1  mpy  shift  ld  转换  ...
  S0  S2  S3  乘法
  mpy  xlane  st  器  元素在
  或
  通用寄存器文件:R0 - R31
  V0  1024 位  内存
  P0 - P3  激活  权重  ...
  向量寄存器文件  内存  内存
  32 行
  L1i 缓存  L1d 缓存  V31  1024 位
  ...

  L2 缓存:1 MiB  TCM:8 MiB  ...

  l2fetch:20~30 GB/s  DMA:~60 GB/s
  (b) 第二级
  DDR 内存

  激活

  图 3. Hexagon NPU 架构。  A0 A1 A2 A3 A4 A5 A6 A7  ×  k

![图 3](articles/a81/images/a81-011.png)
  k

3  动机与挑战

在本节中,我们首先介绍移动 NPU 的一些关键特性,然后分析利用 NPU 空闲计算的机会以及在实现高效测试时扩展工作负载系统时面临的挑战。

3.1  高通的 Hexagon NPU

高通骁龙 SoC 上的 Hexagon NPU 因其典型的架构、广泛的应用以及相对易用的 SDK,是一款具有代表性的移动 NPU。因此,我们用它来展示移动 NPU 的核心特性。

3.1.1  编程接口。对高通 Hexagon NPU 进行编程的主要方式是通过高通 AI Engine Direct 51,这是一个专有的、闭源的 DNN 推理框架。在大多数情况下,即使 Hexagon SDK 中提供了完整的 Hexagon NPU LLVM 工具链,开发人员也无法自定义高性能底层内核,主要原因在于矩阵单元的指令仍未公开。我们能够通过逆向工程二进制库中未公开的指令来利用 FP16 矩阵单元。

3.1.2  架构。
计算单元。Hexagon NPU 采用典型的“向量+矩阵”混合架构。其向量单元和矩阵单元分别命名为 HVX(Hexagon 向量扩展)和 HMX(Hexagon 矩阵扩展)。Hexagon NPU 集成了 6 到 8 个标量 VLIW 硬件线程用于逻辑控制。所有向量或矩阵指令均从标量核心的四个 VLIW 槽之一发出。HVX 单元上下文包含 32 个宽度为 1024 位的向量寄存器,此类单元的数量范围为 4 到 6 个。HMX 单元的数量推断为 1 或 2 个。

内存子系统。Hexagon NPU 包含一个共享的 1 MiB L2 缓存和 8 MiB 的 TCM(紧耦合内存),后者是一段由软件管理的片上内存。HVX 可以从 L2 缓存或 TCM 读取数据。向量分散/聚集操作以及所有 HMX 指令只能访问 TCM。数据可以通过 l2fetch 指令和 DMA 机制分别从 DDR 内存加载到 L2 缓存和 TCM。两者都支持一维或二维张量数据的异步传输。

HMX 单元。Hexagon NPU 强大的矩阵乘法能力源自 HMX 组件。根据高通公司的资料,HMX 单元支持多种精度,包括 INT4、INT8、INT16 和 FP16 [41]。以下介绍主要基于 FP16 HMX,相关信息来源于逆向工程、Hexagon SDK、QNN SDK 以及高通公司公开的信息。

HMX 操作的基本数据单元是一个 tile,每个 tile 包含一个特定大小的矩阵。对于 FP16 HMX,一个 tile 的大小为 32*32,占用 2 KiB 空间。HMX 单元可以从 TCM 加载多个权重内存和激活内存的 tile。在对每对矩阵 tile 执行矩阵乘法后,它将结果累加到一个内部累加器中。最后,它输出一个对应于累加器的 tile。同时,HMX 单元可以独立地对输出 tile 的每个通道(列)进行缩放和添加偏置。

FP16 HMX tile 具有特殊的内存布局,如图 4 (a) 所示。输入和输出 tile 都遵循此布局。构建此布局的一种典型方法是使用 HVX 指令对原始矩阵的每相邻两行执行跨通道混洗。

3.2 机遇:LLM 解码过程中的自由矩阵计算

在自回归生成过程中,LLM 的输入通常只对应一个 token,这导致 GEMM 操作退化为 GEMV。例如,一个形状为 [1, hidden_dim] 的激活矩阵与一个形状为 [hidden_dim, proj_dim] 的权重矩阵相乘。在使用 FP16 HMX 的情况下,每个计算 tile 的有效大小为 [1,32]×[32,32]。由于硬件计算的基本单元是 32 × 32 的 tile,输入激活 tile 中的 31 行并不对应实际有用的内容,导致矩阵单元利用率低和计算能力浪费。

同时,一些测试时扩展算法可以通过增加生成过程中的计算量来实现更好的生成质量,包括并行采样方法,例如

[源页面 5]
在智能手机上使用移动 NPU 扩展 LLM 测试时计算  EUROSYS '26,2026 年 4 月 27-30 日,英国苏格兰爱丁堡
自一致性(Self-Consistency)、Best-of-N 与束搜索(Beam Search)。它们的共同特征在于使用大于 1 的批大小探索多条生成路径,并通过特定方式(例如外部验证器)选取较优的生成路径。图 5 展示了使用 Best-of-N 进行测试时扩展的示例。随着生成预算(即解码阶段的最大批大小)增加,模型在 MATH500 数据集上的准确率显著提升。

基于此,我们提出在移动端 NPU 上运行 LLM 的测试时扩展工作负载。这样,传统 LLM 生成过程中浪费的 NPU 算力可以得到有效利用。理论上解码开销不会显著增加,并且可以在运行时提升模型生成质量,而无需修改模型权重。

如表 1 所示,Llama 3.2 1B-Instruct 模型在 QNN 逐通道量化3与 AWQ 逐组 4 比特量化(两者均采用 W4A16 配置)下的准确率结果表明,逐通道量化模型在具有挑战性的数学推理任务中性能严重下降。不幸的是,由于测试时扩展方法应用于此类任务,QNN 所达到的基线准确率甚至无法满足性能扩展的最低要求。

| 数据集 | AutoAWQ (W4A16) | QNN (W4A16) |
|--------|----------------|-------------|
| MATH500 (↑) | 15.9 | 2.1 |
| GSM8K (↑) | 32.6 | 3.4 |
| Wiki PPL (↓) | 19.42 | 28.99 |

表 1. Llama3.2-1B-Instruct 在不同实现下的性能对比。QNN 的量化严重损害了模型的推理能力。

Best-of-N 扩展结果
70
MATH500 准确率 (%)

60  通用计算能力与内存带宽不足。在缺乏原生硬件支持细粒度分组量化的情况下,常见做法是依赖通用计算单元来处理此类计算。然而,我们发现通用向量单元与 NPU 内部专用矩阵单元在计算和内存访问能力之间存在显著差距。我们使用 1024×1024×1024 的 GEMM 运算,在 Hexagon V75 NPU 上测量了 HVX 和 HMX 的 FP16 GEMM 性能,所有输入和输出均位于片上 TCM 中,以反映硬件的峰值性能。如表 2 所示,矩阵单元的 FP16 GEMM 吞吐量高达 12 TFLOPS——比单个向量线程高出 300 倍以上。在内存带宽方面,专用 DMA 引擎从 DDR 读取的带宽超过 60 GB/s,而向量单元通过核心数据路径的内存读取带宽仍低于 30 GB/s。然而,DMA 提供的高带宽仅限于大型、规则的 1D 或 2D 数据块,无法高效处理小型或不规则的内存访问。这些观察结果表明,向量单元的通用计算能力和内存带宽不足以跟上专用矩阵单元的计算吞吐量,这为在细粒度量化下实现高性能混合精度 GEMM 内核带来了重大挑战。

50
40
30  Llama3.2-1B-Instruct
   Qwen2.5-1.5B-Instruct
20
1 2  4  6  8  12  16
生成预算(最大批量大小)

图 5. 两个模型的测试时扩展示例。MATH500 上的准确率随着生成预算的增加而提高。

![图 5](articles/a81/images/a81-013.png)

3.3 挑战

尽管在理论上利用移动 NPU 进行测试时扩展是可行的,但高效实现面临众多硬件挑战。我们将这些挑战总结如下。

精度不足。虽然 HMX 单元支持 FP16 GEMM,但在资源受限的设备上部署 FP16 模型仍然不切实际,这使得量化模型成为典型的替代方案。大多数移动 NPU(包括 HMX)中的矩阵单元最初设计用于加速采用粗粒度量化方案(如逐张量或逐通道量化)的整数量化 DNN 模型。具体来说,Hexagon NPU 缺乏对现代 LLM 所必需的细粒度量化方法的原生硬件支持。这一限制进一步体现在软件栈中:QNN 仅支持逐张量或逐通道的权重量化。将粗粒度低位量化直接应用于 LLM 权重会导致显著的精度下降。

4 设计概述

我们提出了一种专为移动 NPU 设计并针对测试时扩展工作负载优化的 LLM 推理系统。为了解决精度挑战,我们对主要权重采用 4 位细粒度分组量化,同时

[来源页 6]
EUROSYS '26,2026 年 4 月 27–30 日,英国苏格兰爱丁堡  Zixu Hao 等
硬件单元 HVX(1 线程) HMX NPU 带来了重大的系统挑战。我们识别出两个主要问题:

表 2. HVX 和 HMX 单元在 FP16 GEMM 计算能力(单位:GFLOPs)和内存读取带宽(单位:GB/s)方面的性能指标。

FP16 GEMM GFLOPs 32.93 12032.54
内存读取带宽(GB/s) 26 60(DMA)

• 矩阵单元期望的权重布局与传统的分组量化布局不匹配;
• 小分组大小导致宽向量寄存器的利用率欠佳。

为了克服这些限制,我们提出了一种新颖的分块量化方案,该方案包含两个组成部分:
• 一种基于分块的量化策略,旨在与矩阵单元固有的数据布局对齐;
• 一种量化后权重置换方法,可最大化向量单元处理能力的利用率。

在运行时,我们动态地将权重反量化为浮点值,利用 NPU 强大的 FP16 矩阵计算能力来高效支持测试时扩展任务。

对于不可避免的通用计算——其中向量处理单元的内存带宽和计算吞吐量有限——我们的核心策略包括:
• 采用硬件感知的离线设计,以最小化运行时计算开销;
• 充分利用 SIMD 向量单元的内在能力,弥合专用硬件与灵活软件需求之间的差距。

具体来说,我们引入了以下技术:

**硬件感知的细粒度分块量化方案。** 我们提出了一种新颖的量化布局,该布局在细粒度的矩形分块内执行分组量化,而不是传统方法中沿累加轴进行分组。为了与矩阵单元和向量单元的内存访问模式对齐,我们引入了一个离线流水线,包括权重预量化变换、量化和后量化变换。这增强了运行时内存访问的连续性,并消除了不必要的计算开销。

**高效的基于查找表的计算。** 对于更复杂的运行时操作,我们利用向量单元的查找表指令和通用查找表机制来替代复杂的变换逻辑。这种方法加速了测试时扩展工作负载中的关键瓶颈操作,包括混合精度 GEMM 中的反量化以及注意力机制中的 Softmax 操作。

## 5 系统设计

### 5.1 硬件感知的细粒度分块量化方案

现有工作 [30, 36] 表明,在数学推理等具有挑战性的任务中,量化误差会显著降低模型性能。然而,由于严格的片上内存限制,将激活值保持在浮点格式。在运行时,我们动态地将权重反量化为浮点值,利用 NPU 强大的 FP16 矩阵计算能力来高效支持测试时扩展任务。

对于不可避免的通用计算——其中向量处理单元的内存带宽和计算吞吐量有限——我们的核心策略包括:
• 采用硬件感知的离线设计,以最小化运行时计算开销;
• 充分利用 SIMD 向量单元的内在能力,弥合专用硬件与灵活软件需求之间的差距。

具体来说,我们引入了以下技术:

**硬件感知的细粒度分块量化方案。** 我们提出了一种新颖的量化布局,该布局在细粒度的矩形分块内执行分组量化,而不是传统方法中沿累加轴进行分组。为了与矩阵单元和向量单元的内存访问模式对齐,我们引入了一个离线流水线,包括权重预量化变换、量化和后量化变换。这增强了运行时内存访问的连续性,并消除了不必要的计算开销。

**高效的基于查找表的计算。** 对于更复杂的运行时操作,我们利用向量单元的查找表指令和通用查找表机制来替代复杂的变换逻辑。这种方法加速了测试时扩展工作负载中的关键瓶颈操作,包括混合精度 GEMM 中的反量化以及注意力机制中的 Softmax 操作。

#### 5.1.1 分块分组量化。在传统的量化 GEMM 中,权重矩阵通常以列主序布局存储,这与基于 CPU 的矩阵乘法(例如 llama.cpp CPU 后端)中使用的向量点积运算一致。权重沿列维度被划分为连续的分组——通常大小为 32。在每个分组内,值被量化,得到的整数权重及其对应的缩放因子和零点参数交错存储在内存中,保留了矩阵原始的按列顺序。

然而,在具有专用矩阵单元的 NPU 上,传统的分组布局通常与硬件要求不一致。如图 6 所示,在传统布局中连续的元素在片上 TCM 中变得分散。对于 SIMD 向量单元,这种非顺序访问模式是有问题的。尽管现代向量引擎提供了收集/分散操作来缓解分散访问,但这些操作仍然代价高昂。简单地转置权重矩阵并不能解决不匹配问题,因为矩阵单元期望的复杂多级数据布局仍然会导致非连续的内存访问。

量化分组 0 片上内存
分散
a b c a b c
分组 1 分组 2
...
HMX 期望的顺序
HMX 分块
...
设备资源限制下,全精度模型仍不可行,这使得细粒度量化成为保持精度的关键。然而,在移动设备上实现基于反量化的高效GEMM内核时,细粒度量化存在一个根本性问题:量化组布局与HMX矩阵单元块布局不匹配(图6为简化示意)。

[来源页 7]
智能手机端利用移动NPU扩展LLM测试时计算  EUROSYS '26, 2026年4月27–30日, 英国爱丁堡

为解决此问题,我们首先将权重重排为矩阵单元期望的布局,然后逐组应用四舍五入量化。对于组大小为32的情况,该方法实际上以2×16矩阵块为单位执行组量化。由于典型预训练模型的权重近似服从零均值高斯分布,与常规分组相比,在这些重排后的矩阵块组内进行量化不会显著改变各组的统计特性,因此量化误差保持可比。

具体而言,我们按照图4所示的层级结构对量化前的权重进行重排:外层采用列主序的矩阵块排列,与矩阵单元的块级内积运算相匹配;内层在每个矩阵块内对每两行进行交错重排。随后,我们按新的内存顺序对权重进行逐组量化。

图7展示了将8个细粒度量化组重新打包为一个超级块的过程。INT4量化值可容纳于一个向量寄存器中。

Hexagon FlashAttention延迟分解
100  QKVO加载/存储
延迟百分比(%)
  MatMul (QK, DO+PV)
  80  39.2%  Softmax
5.1.2 合并宽向量访问的量化组。默认情况下,量化权重以结构体数组(AoS)布局存储。以 Q4_0 对称量化为例,每组 32 个元素包含 16 字节的 INT4 量化值和 2 字节的 FP16 缩放值,量化值与缩放值在内存中交错排列。由于 NPU 架构上的内存访问严重依赖软件管理的局部一维或二维预取,我们避免使用数组结构体(SoA)布局(其中量化值和缩放值分别位于独立的大连续数组中),以更好地匹配硬件偏好的访问模式。

  然而,细粒度量化组与原生向量处理粒度之间存在不匹配:单个量化组太小,无法填满 128 字节宽的向量寄存器。访问如此小的组需要多次内存操作或额外指令来合并来自多个寄存器的数据,导致内存带宽利用率低下和计算开销增加。

  为解决此问题,我们将 8 个量化组合并成一个更大的超级组,并重新组织其内容,使得来自 256 个连续元素的 INT4 值恰好占据一个完整的 HVX 寄存器。此过程如图 7 所示。

5.2 基于查找表的计算
鉴于向量单元的通用计算性能有限,我们提出使用广义查找表(LUT)指令来替代复杂计算,从而减少指令数量和计算开销。基于 LUT 的计算对于加速测试时扩展工作负载中的关键操作特别有效,例如 Softmax 中的指数函数和反量化过程。

5.2.1 通过向量收集实现快速 Softmax。测试时扩展方法通常会增加采样并行度,导致更大的批大小和更长的上下文长度。我们分析了这些缩放因子对基于 Transformer 的 LLM 在生成过程中主要算子的影响:
  • GEMM。根据先前描述的 NPU 硬件特性,在测试时扩展工作负载中适度增加批大小不会显著增加 GEMM 延迟。此外,GEMM 延迟与上下文长度无关。
  • 杂项算子。对于激活函数、LayerNorm、残差加法和 RoPE 等算子,尽管其计算开销大致与输入大小成正比,但由于其计算量和内存访问量较小,我们忽略其影响。
  • 注意力机制。注意力的理论计算复杂度随批大小和上下文长度扩展,使其成为测试时扩展场景中潜在的性能瓶颈。

  我们在 Hexagon NPU 上使用 FP16 HMX 实现了 FlashAttention [12],并在不同输入批大小(查询长度)下测量了其在提示长度为 4096 时的延迟组成,如图 8 所示。结果表明,矩阵乘法对整体延迟贡献很小,而随着查询长度增加,Softmax 主导了注意力的执行时间。

[来源页 8]
EUROSYS '26,2026 年 4 月 27–30 日,英国苏格兰爱丁堡  齐子旭 等
我们的分析表明,片上Softmax的主要瓶颈在于指数计算,该计算必须应用于Θ(Nq × Nkv)个元素。雪上加霜的是,这些昂贵的指数运算必须在HVX上执行,而HVX缺乏对特殊数学函数的专用硬件支持。遵循常见做法,我们用exp2替换exp,并将系数log2e吸收到QKT的缩放因子1/√d中。对于分解为整数部分k和小数部分f的输入元素x,使用泰勒级数多项式展开来近似2^f,而k则直接加到2^f的IEEE-754表示形式的指数字段中。然而,多项式求值涉及顺序依赖关系,限制了VLIW架构下的指令级并行性。

为了缓解指数计算瓶颈,我们探索用预计算的查找表(LUT)替换显式指数计算。HVX提供了vgather指令,该指令可以从TCM中分散的位置收集值到连续的128字节TCM区域。尽管vgather可以实现大型LUT,但使用LUT进行exp计算仍然具有挑战性:为32位浮点数存储2^32个元素是不切实际的。此外,vgather本身会引入显著的延迟——在Hexagon V75上为24到48个指令包,因此必须尽量减少其使用。

为了实现实用的基于LUT的exp计算,我们设计了以下方法。首先,我们在FlashAttention中广泛使用FP16,片上计算过程如算法1所示。矩阵S、P、O以及向量®m、l®以16位浮点数存储,exp计算的输入和输出均为16位浮点数。特别地,FP16 HMX在内部使用更高精度的浮点数进行累加,对于关键操作(如矩阵P的行求和),我们将元素提升到32位精度。

使用16位输入和输出将LUT限制为65536个条目,需要128 KiB的存储空间,这适合TCM。vgather的一个变体支持单条指令收集64个2字节元素,最大地址偏移量为65536字节。然而,65536个FP16条目占用128 KiB,并且

我们的分析表明,片上Softmax的主要瓶颈在于指数计算,该计算必须应用于Θ(Nq × Nkv)个元素。雪上加霜的是,这些昂贵的指数运算必须在HVX上执行,而HVX缺乏对特殊数学函数的专用硬件支持。遵循常见做法,我们用exp2替换exp,并将系数log2e吸收到QKT的缩放因子1/√d中。对于分解为整数部分k和小数部分f的输入元素x,使用泰勒级数多项式展开来近似2^f,而k则直接加到2^f的IEEE-754表示形式的指数字段中。然而,多项式求值涉及顺序依赖关系,限制了VLIW架构下的指令级并行性。

为了缓解指数计算瓶颈,我们探索用预计算的查找表(LUT)替换显式指数计算。HVX提供了vgather指令,该指令可以从TCM中分散的位置收集值到连续的128字节TCM区域。尽管vgather可以实现大型LUT,但使用LUT进行exp计算仍然具有挑战性:为32位浮点数存储2^32个元素是不切实际的。此外,vgather本身会引入显著的延迟——在Hexagon V75上为24到48个指令包,因此必须尽量减少其使用。

为了实现实用的基于LUT的exp计算,我们设计了以下方法。首先,我们在FlashAttention中广泛使用FP16,片上计算过程如算法1所示。矩阵S、P、O以及向量®m、l®以16位浮点数存储,exp计算的输入和输出均为16位浮点数。特别地,FP16 HMX在内部使用更高精度的浮点数进行累加,对于关键操作(如矩阵P的行求和),我们将元素提升到32位精度。

使用16位输入和输出将LUT限制为65536个条目,需要128 KiB的存储空间,这适合TCM。vgather的一个变体支持单条指令收集64个2字节元素,最大地址偏移量为65536字节。然而,65536个FP16条目占用128 KiB,并且

图9. 通过查表将INT4量化值转换为FP16数字。

![图 9](articles/a81/images/a81-017.png)

5.2.2 以LUT为中心的高效反量化。运行时HVX反量化需要精心设计以避免额外开销。我们提出了一种基于HVX查找表指令的高效反量化过程。vlut16指令能够针对源向量寄存器中每个8位索引,在包含16个元素的表中执行查表操作。每个输入字节被转换为一个16位值,因此vlut16会产生一对寄存器。

通过查表快速将INT4转换为FP16。使用vlut16指令,我们直接将4位量化值转换为Q4_0量化方案对应的[-8, 7] FP16值,避免了传统的掩码-解包-转换指令序列。图9展示了两种方法的对比。对于V79之前的Hexagon NPU,所有HVX浮点运算都会产生一种称为qfloat的内部格式结果,这需要额外的指令才能转换回标准的IEEE-754格式。使用查表消除了这些开销。这种以LUT为中心的设计可以轻松支持不同的4位编码方案(例如FP4、NF4 [13]、llama.cpp中使用的IQ4_NL),只需调整表内容即可。

通过查表广播缩放因子。一个128字节的HVX寄存器可以容纳两个大小为32的FP16量化组。因此,传统方法是将标量缩放因子广播到整个向量寄存器,然后进行拼接。
直接寻址方式下,一半的条目无法访问。为了解决这个问题,我们利用了安全 softmax [44] 的特性,该特性通过减去行最大值 \(m_i\),确保所有输入到 \(e^x\) 的值都是非正数。因此,我们只存储 \(x \leq 0\) 的值,从而得到一个包含 32768 个条目(64 KiB)的查找表(LUT)。在基于 LUT 的指数计算中,我们忽略 FP16 输入的 MSB(符号位),并将输入左移一位,以生成 vgather 指令所需的字节偏移量。

该 LUT 在系统初始化期间预先计算,不会给模型推理带来额外开销。它在紧耦合内存(TCM)中占用固定的 64 KiB 区域,仅占 TCM 总容量 8 MiB 的约 0.8%(64 KiB / 8 MiB ≈ 0.8%),因此对 TCM 用于其他操作的可用性影响极小。

[来源页 9]
在智能手机上利用移动 NPU 扩展 LLM 测试时计算  EUROSYS '26, 2026年4月27–30日, 英国爱丁堡

算法 1:我们 FP16 FlashAttention 的片上计算(省略了不同注意力头)
输入:头维度 \(d\),查询块数量 \(T_q\),KV 块数量 \(T_{kv}\),查询块大小 \(B_q\),KV 块大小 \(B_{kv}\)
输入:矩阵 \(Q_i\) (FP16) ∈ R^{B_q × d},\(K_j\),\(V_j\) (FP16) ∈ R^{B_{kv} × d}
1 初始化 \(O_i^{(0)} = (0) \in R^{B_q × B_{kv}}\) (FP16),\(m = (-\infty) \in R^{B_q}\) (FP16),\(l = (0) \in R^{B_q}\) (FP16);
2 \(S_i^{(j)} = \text{MatMul}(Q_i, K_j^T, \text{AccumType=FP32}) \in R^{B_q × B_{kv}}\) (FP16);
3 \(m_i^{(j)} = \max(m_i^{(j-1)}, \text{rowmax}(S_i^{(j)})) \in R^{B_q}\) (FP16);
4 \(P_i^{(j)} = \text{LUT\_Exp}(S_i^{(j)} - m_i^{(j)}) \in R^{B_q × B_{kv}}\) (FP16);
5 \(l_i^{(j)} = e^{m_i^{(j-1)} - m_i^{(j)}} l_i^{(j-1)} + \text{rowsum}(P_i^{(j)}, \text{AccumType=FP32}) \in R^{B_q}\) (FP16);
6 \(O_i^{(j)} = \text{diag}(e^{m_i^{(j-1)} - m_i^{(j)}}) O_i^{(j-1)} + P_i^{(j)} V_j \in R^{B_q × d}\) (FP16, AccumType=FP32);
输出:\(O_i = \text{diag}(l_i^{(T_{kv})})^{-1} O_i^{(T_{kv})}\)
我们的实现主要由两个模块组成:一个模块是面向 Hexagon NPU 的算子库,它被编译成一个独立的 Hexagon DSP 共享对象;另一个模块与 CPU 端的 llama.cpp 集成。NPU 算子库实现了计算内核、电源管理、硬件资源管理以及一个计算线程池。我们在 llama.cpp 中添加了一个 Hexagon NPU 后端,利用 rpcmem 共享内存作为底层缓冲区类型。rpcmem 是内核 dmabuf 内存的封装,支持 CPU 与 NPU 之间共享物理内存。相关的分配、释放和映射接口由 Android 系统供应商库中的 libcdsprpc.so 提供。通过使用共享内存缓冲区,我们不仅消除了不必要的处理器间数据拷贝,还尽可能复用了现有的内存管理系统。此外,我们能够将尚未在 NPU 上实现的算子调度到 CPU 上运行,从而实现与上层应用的无缝集成。

在后端初始化阶段,我们调用 Hexagon SDK 的 FastRPC [50] 工具来启动远程 NPU 会话,并初始化一块用于通信的共享内存区域。在 NPU 端,有一个线程持续轮询该共享内存区域,以接收来自 CPU 的计算请求。与默认的 RPC 实现相比,通过共享内存进行通信可以降低延迟。我们注意到,在 CPU 将数据写入共享内存后,由于 Snapdragon SoC 上 CPU 与 NPU 之间只有单向一致性,NPU 不会自动使相应区域的缓存失效。因此,我们在 NPU 轮询之前手动清除缓存。对于包含模型激活值的共享缓冲区,也需要执行类似的缓存维护操作。

7 评估

7.1 实验设置

设备。NPU 性能实验在三款 Android 设备上进行:OnePlus Ace3、OnePlus 12 和 OnePlus Ace5 Pro。部分精度结果是在配备 NVIDIA RTX3090 GPU 的服务器测试平台上获得的。

| 设备 | SoC | NPU 架构 |
|------|-----|----------|
| OnePlus Ace3 | Snapdragon 8 Gen 2 | V73 |
| OnePlus 12 | Snapdragon 8 Gen 3 | V75 |
| OnePlus Ace5 Pro | Snapdragon 8 Elite | V79 |

表 3. 评估中使用的移动设备。

模型。我们从 Qwen 2.5 [70] 和 Llama 3.2 [42] 模型系列中选择模型。考虑到手机的实际资源限制,我们主要评估模型大小为 1.5B 和 3B 的 Qwen 2.5,以及模型大小为 1B 和 3B 的 Llama 3.2,这些对应于实际可部署的模型大小。在评估时间缩放方法的性能-成本权衡时,我们额外考虑了模型大小为 7B 的 Qwen 2.5。在数学推理任务的评估中,我们使用 Qwen 2.5 和 Llama 3.2 的 Instruct 模型变体。对于 Best-of-N 搜索和步级束搜索,使用 Skywork-1.5B-PRM [45] 作为结果奖励和过程奖励评分器。

数据集与指标。在测试时缩放任务中,我们评估模型在两个数学推理任务 MATH500 [21] 和 GSM8K [9] 上的 pass@1 准确率,并统一使用 0-shot CoT 提示。对于其他精度测量,使用 llama-perplexity 工具评估 WinoGrande [53] 准确率、MMLU [20] 准确率和 Wikitext-2 困惑度。

基线方法。由于我们专注于测试时缩放任务,我们主要展示我们的实现在不同解码工作负载下的性能。为了展示使用 NPU 运行测试时缩放工作负载的优势,我们选择最近 llama.cpp 的 OpenCL 后端作为基于 GPU 的对比系统。该 OpenCL 后端包含了针对 Snapdragon Adreno GPU 优化的 Q4_0 矩阵乘法内核。由于现有的基于 NPU 的系统在处理测试时缩放工作负载时都存在一定局限性,我们不将其作为主要对比对象。

[来源页 10]
EUROSYS '26, 2026年4月27–30日, 英国苏格兰爱丁堡  Zixu Hao 等
基线方法:llm.npu [66] 在解码阶段未利用NPU进行计算;其他基于QNN的系统(如PowerServe [2])精度较低;而Powerinfer-2 [68] 和 HeteroLLM [7] 等系统未开源。尽管如此,我们仍在第7.2.4节中报告基于QNN的数据作为参考。

设置。在GEMM的算子级评估中,我们选择了对应Qwen2.5-1.5B、Qwen2.5-3B、Llama3.2-1B和Llama3.2-3B的线性层权重矩阵的尺寸。具体来说,这些包括注意力投影矩阵 \(W_q, W_o\) 以及前馈网络(FFN)中的 \(W_{gate}, W_{up}, W_{down}\)。(对于使用分组查询注意力(GQA)的现代模型,注意力中的投影矩阵 \(W_k, W_v\) 未被选择,因为其规模相比 \(W_q, W_o\) 较小)。大多数矩阵采用Q4_0量化方案,对应每权重4.5比特(BPW)。至于FFN的下投影矩阵,我们应用Q8_0量化方案(8.5 BPW)以减少量化误差,因为现有工作表明这些矩阵在保持模型精度方面的重要性[27, 33, 35]。

7.2 整体性能

7.2.1 测试时扩展的精度-延迟权衡。图10展示了测试时扩展方法的性能-成本权衡。我们使用MATH500和GSM8K的准确率作为生成质量的指标,并使用设备端模型的平均解码延迟作为成本指标(此处数据考虑了TTS引入的上下文长度增加)。在图中,顶行和底行分别对应Best-of-N和Beam Search的结果,而“QN”/“LN”表示具有N十亿参数的Qwen2.5或Llama3.2模型。由于骁龙8 Gen 2已知的NPU虚拟地址空间限制[18],该SoC结果排除了“8G2”条目,该限制阻止了具有3B或更多参数的模型运行。标记为“base”的孤立点表示通过传统采样方法获得的模型平均性能。

由于OnePlus Ace3上2GiB虚拟地址空间的限制,Llama-3.2-1B无法在较旧的NPU上运行。数据显示,对于这三款设备,系统的端到端解码吞吐量随着批次大小的增加而显著提升。解码吞吐量提升的根本原因是HMX单元的空闲计算能力得到了利用,并且,本质上,核心HMX上消耗的计算时间完全没有增加。然而,解码吞吐量并非完美线性扩展,因为推理过程包含一些随着输入长度增长而显著变慢的部分。具体来说,在我们的实现中,我们保守地将lm_head(从隐藏状态到词汇表的投影矩阵)的权重以及相关的激活值放置在CPU而非NPU上。现代LLM拥有庞大的词汇表,使得lm_head和logits占用大量空间。不幸的是,Hexagon NPU只有32位虚拟地址空间,因此将完整的logits张量放置在NPU上可能会阻止完整模型的运行。目前,我们观察到当批次大小等于16时,CPU上logits计算时间的占比接近或超过50%。我们预计,在解决NPU地址空间限制并将logits计算放置在NPU上之后,系统将实现更好的吞吐量扩展特性。

7.2.3 功耗与能耗。我们通过sysfs接口在开启性能模式的OnePlus 12上测量了LLM解码期间的功耗。随着解码阶段批次大小的增加,运行1.5B Qwen模型的功耗增加,但设备的整体功耗仍在5W以内;相比之下,运行3B Qwen模型对应的功耗稳定在约4.3W。图12显示了归一化能耗,该能耗通过将相应功耗乘以相对解码延迟计算得出。能耗随批次大小的扩展特性与吞吐量类似。
数据表明,测试时扩展在解码延迟上存在权衡;因此,将图10中的成本指标替换为能耗,也会产生类似的精度-成本权衡特性。特别地,我们注意到,在批大小为8时,1.5B模型的解码能耗低于批大小为1时的3B模型,而1.5B模型在数学任务上以批大小8解码时的测试时扩展精度,与3B模型的基础精度相当。

7.2.2 设备端解码性能。图11展示了不同模型在不同批大小下的设备端解码吞吐量。我们仅评估了Qwen2.5-1.5B

[来源页 11]
在智能手机上利用移动NPU扩展LLM测试时计算  EUROSYS '26, 2026年4月27–30日, 英国爱丁堡

  Q1.5-TTS  Q3-TTS  L1-TTS  L3-TTS  Q3-base  L3-base  Q7-base

  MATH500 - 8G3  GSM8K - 8G3  MATH500 - 8G4  GSM8K - 8G4


束搜索精度 (%) 最佳N精度 (%)
  90  90

  80  80
  60  60
  70  70

  40  60  40  60

  50  50
  0.1  0.2  0.3  0.4  0.1  0.2  0.3  0.4  0.1  0.2  0.3  0.1  0.2  0.3
  MATH500 - 8G3  GSM8K - 8G3  MATH500 - 8G4  GSM8K - 8G4
  90  90
  70  70

  60  80  60  80

  50  50
  70  70
  40  40
  60  60
  0.1  0.2  0.3  0.1  0.2  0.3  0.1  0.2  0.3  0.1  0.2  0.3
  每令牌解码延迟 (s)  每令牌解码延迟 (s)  每令牌解码延迟 (s)  每令牌解码延迟 (s)


图10. 不同测试时扩展方法在多种数据集和硬件组合下的精度-延迟权衡。

![图 10](articles/a81/images/a81-002.png)

  Llama3.2-1B  Llama3.2-3B  Qwen2.5-1.5B  Qwen2.5-3B


  解码吞吐量 (tokens/s)
  8G2  8G3  8G4
  120

  100

  80

  60

  40

  20


  1 2  4  6  8  12  16  1 2  4  6  8  12  16  1 2  4  6  8  12  16
  批大小  批大小  批大小


  图11. 不同模型在不同批大小和硬件设置下的端到端解码吞吐量。

![图 11](articles/a81/images/a81-003.png)

  Qwen2.5-1.5B  Qwen2.5-3B  数据集  瓦片组  公共组  F16


  能耗 (归一化)
  4
  WinoGrande (↑)  62.559  63.349  64.613
  MMLU (↑)  35.465  35.271  34.819

  功耗 (W)
  3
  4.5
  Wiki PPL (↓)  10.206  10.190  9.798
  2
  表4. 使用针对HMX布局的瓦片量化组与使用传统量化组的模型精度对比。
  4.0
  1
  12  4  8  16  12  4  8  16
  批大小  批大小
图12:LLM解码阶段的功耗与能量消耗。  

![图 12](articles/a81/images/a81-004.png)
7.3 精度评估  
量化方案。我们评估了基于HMX布局的瓦片量化组和传统量化组对应的Qwen2.5-1.5B模型的精度。如表4所示,采用我们量化布局的模型在MMLU上的精度略高于传统布局的模型,而在Winogrande和Wikitext PPL上仅有轻微下降。此外,这些精度差异远小于量化本身造成的性能损失(如Wikitext困惑度中“F16”列所示)。总体而言,使用我们提出的瓦片量化组不会导致量化模型精度显著下降。

在测试时扩展工作负载中使用NPU时,我们的系统在预填充吞吐量上始终优于基于GPU的系统,并在特定工作负载下达到与专有QNN相当的性能。

[来源页12]  
EUROSYS '26,2026年4月27–30日,英国苏格兰爱丁堡  
Zixu Hao 等  

加速比(LUT16 vs 基线)  
我们的方法  llama.cpp-OpenCL  QNN FP16  
我们的方法  llama.cpp-OpenCL  Qwen2.5-1.5B  

Softmax延迟(微秒)  

预填充速度(tokens/s)  
F32 exp  
103  
Qwen2.5-1.5B  Qwen2.5-3B  F16 exp  1.75  
LUT16 exp  
加速比 vs F32  1.50  
102  加速比 vs F16  
75  40  1.25  
50  10  1  1.00  
20  
25  =1  =4 =16  =1  =4 =16  =1  =4  6  
=1  
,N  Nq  Nq  Nq  Nq  Nq  
q  
4,  ,N  6,  6,  ,N  4,  4,  ,N  
q  q  q  
0  24  02  24  09  09  96  38  38  84  
0  0  =1  =1  1 0  =  4  =4  4 0  1  6  1 6  
16  
3  
12  4  8  16  12  4  8  16  Nk  v  
N kv N kv=  N kv  N kv N kv= N kv= N kv= kv=  
N  

解码速度(tokens/s)  
批量大小  批量大小  注意力工作负载  
600  

加速比(LUT16 vs 基线)  
1500  
Llama3.2-1B  

Softmax延迟(微秒)  
400  103  F32 exp  
1000  F16 exp  2.0  
LUT16 exp  
200  102  加速比 vs F32  
500  加速比 vs F16  1.5  
0  0  101  
128  256  512 1024 2048  128  256  512 1024 2048  1.0  
提示长度  提示长度  
=1  =4 =16  =1  =4 =16  =1  =4  =1  
6  
,N  Nq  Nq  Nq  Nq  Nq  
q  
4,  ,N  6,  6,  ,N  4,  4,  ,N  
q  q  q  
0  24  02  24  09  09  96  38  38  84  
=1  =1  1 0  =  4  =4  4 0  1  6  1 6  
16  
3  
Nk  v  
N kv N kv=  N kv  N kv N kv= N kv= N kv= kv=  
图13:推理吞吐量对比。  

![图 13](articles/a81/images/a81-005.png)
N  
注意力工作负载  

图14:我们提出的基于LUT指数计算的F16注意力中片上Softmax的消融研究。性能在OnePlus 12上测量。

![图 14](articles/a81/images/a81-006.png)
数据集 我们的LUT16 FA F32注意力机制
  WinoGrande (↑)  62.796  62.559  可使用32位或更高精度计算中间结果。因此,基于LUT的指数函数计算
  MMLU (↑)  35.207  35.465  比16位多项式近似的指数函数具有更高精度。当上下文长度较短时,
  Wiki PPL (↓)  10.205  10.206  较大的输入查询会略微降低加速比,但这一现象在KV长度较长时会得到缓解。

表5. 使用基于LUT的Softmax的F16 FlashAttention模型与使用传统F32注意力机制的模型精度对比。

  基于反量化的GEMM。图15展示了GEMM反量化布局优化的消融实验。基线方法对应传统内存布局,
  其中按列主序的权重矩阵根据内存中的连续组进行量化。GEMM内核在运行时逐组反量化32大小的组,
  然后将元素分散到TCM中的正确位置。"HMX布局"项对HMX布局应用了离线权重重排和分块量化组,
  使得FP16权重能够连续写入TCM。"我们的方法"是采用了包括量化组合并在内的所有优化的版本。
  此外,我们添加了一组标记为"无反量化"的数据。在该实现中,不执行实际的权重反量化,
  而是直接从内存读取量化权重并复制到片上内存,不进行任何计算。这组数据可视为基于反量化方法的性能上限。

注意力机制实现。表5展示了使用相同模型和数据集时,基于LUT的FP16注意力机制与传统FP32注意力机制对应的模型精度。
可以看出,将注意力机制中非关键部分(累加除外)替换为较低FP16精度,对模型的端到端精度没有显著影响。

7.4 消融研究

  注意力机制中的Softmax。图14展示了在不同注意力工作负载下,使用不同方法计算指数函数exp的片上softmax延迟。
  注意力机制的输入查询长度设置为1、4和16,KV长度设置为1024、4096或16384。该图表明,
  与传统32位浮点exp相比,我们的基于LUT的指数计算实现了1.26至2.19倍的加速,
  与16位浮点exp相比,加速比最高可达1.60倍。值得注意的是,在预计算exp查找表时,
  使用宽度为32位的浮点数可以计算中间结果。因此,基于LUT的指数函数计算比16位多项式近似的指数函数具有更高精度。
  当上下文长度较短时,较大的输入查询会略微降低加速比,但这一现象在KV长度较长时会得到缓解。

[来源页13]
在智能手机上使用移动NPU扩展LLM测试时计算  EUROSYS '26,2026年4月27-30日,英国苏格兰爱丁堡

  104  基线
  带HMX布局  17.5

GEMV延迟(微秒)
  我们的方法
  15.0

  加速比
  无反量化
  加速比(我们的方法 vs 基线)  12.5
  103  加速比(我们的方法 vs 带HMX布局)
  10.0

  7.5

  5.0
  102
  2.5

  Q4  ,Q
  4
  ,Q
  8
  ,Q
  4  Q4  Q8  Q4  Q8  Q4  Q4  Q8
  6,  60  36  48  2,  8,  8,  8,  2,  2,  2,
  1  53  89  15  20  819  204  1  00  2  04  307  819  3 07
  36*  3 6*  6  0*  4 8*  4  8*  92*  *1  8*  72*  72*  92*
  15  15  89  20  20  81  48  00  30  30  81
  20  11
  权重矩阵配置

图15. 提出的GEMM反量化优化消融研究。我们在OnePlus 12上测量了GEMV的性能。

![图 15](articles/a81/images/a81-007.png)

与基线相比,我们的方法在不同矩阵大小下实现了9.65至19.04倍的加速。这主要是因为基线中的分散操作极其昂贵。
应用HMX布局后,  批量大小 = 1
  批量大小 = 2
  批量大小 = 4
  批量大小 = 8
  批量大小 = 16
解码吞吐量(tokens/s)
量化组融合与重排操作也有效减少了计算浪费,带来了1.82倍至3.45倍的加速。特别是,与“无去量化”组相比,我们的方法平均仅慢27%,表明该实现已接近去量化的性能上限。

7.5 开销与敏感性分析

提示长度的影响。图17展示了提示长度对解码吞吐量的影响。在所有批次大小和两个模型上,当提示长度从512 tokens增加到4096 tokens时,解码吞吐量呈现轻微下降趋势。然而,在提示长度不超过4096 tokens的范围内,这种下降相对平缓,表明在此区间内提示长度对解码吞吐量的影响有限。

CPU与内存使用情况。我们评估了在OnePlus 12上解码阶段1.5B和3B Qwen2.5模型的CPU利用率和内存消耗。图16中展示的CPU内存使用量来源于top命令报告的常驻内存大小。我们还使用pmap测量了dmabuf(即NPU使用的内存)的总大小,在上下文预算为4096 tokens时,1.5B和3B模型分别得到1056 MiB和2090 MiB的恒定值。1.5B模型的总内存消耗约为1.3 GiB,3B模型约为2.4 GiB。CPU利用率随批次大小增加而上升,这是因为CPU上词汇投影的计算量增加,但使用的核心数始终限制在4个以内。

8 讨论

对其他硬件的通用性。我们认为NPU的“向量+矩阵”架构具有一定程度的通用性,并观察到CPU与NPU之间的界限正在逐渐模糊。除了NPU,现代CPU也开始集成专用的矩阵乘法单元,例如Intel AMX和ARM SME,使其具备类似的“向量+矩阵”架构。此外,我们注意到现代AI加速器普遍存在通用计算性能与专用低精度矩阵乘法能力(例如NVIDIA GPU)之间的显著差距。尽管具体硬件架构可能有所不同,但我们技术背后的核心思想仍具有广泛的适用性。
## 系统性能与局限性

(a) **解码性能**:当前系统的解码速度相对受限,主要源于反量化的开销。然而,这并不削弱测试时缩放的有效性。基于 QNN 的量化 GEMM 通常仅使用 DMA 和 HMX 组件,而不引入 HVX 计算开销。类似 T-MAC [62] 的方法有望在 NPU 上实现细粒度分组量化的高效 GEMV,从而加速 LLM 解码过程。(b) **预填充性能**:当前系统的预填充性能仍有改进空间。将更多算子卸载到 NPU、通过算子融合减少内存访问和通信开销,以及优化矩阵乘法的分块和流水线策略,都有助于提升预填充性能。我们将这些优化留给未来工作。(c) **模型大小限制**:当前实现受限于旧设备上单个 NPU 会话的 32 位地址空间。使用多个 NPU 会话有助于缓解此问题。

## 并行测试时缩放的应用范围

尽管并行测试时缩放方法目前主导数学推理任务,但近期研究 [8, 17, 22, 49, 69, 71] 的证据表明,它们可扩展到更广泛的推理和规划领域,显示出巨大的泛化潜力。

## 9 相关工作

### 设备端 LLM 推理与 NPU

llm.npu [66] 率先在 NPU 上使用逐张量量化的 INT8 GEMM 来加速 LLM 的预填充阶段,并利用 CPU 辅助处理与异常值相关的计算以保持精度。HeteroLLM [7] 通过张量分区实现 GPU 与 NPU 之间的协同推理。PowerServe [2] 是一个开源推理框架,利用中间 ONNX 格式实现自定义量化与浮点计算分区。ShadowAttn [73] 利用 NPU 与 CPU/GPU 的协作来加速稀疏注意力。ExecuTorch [48, 58] 是一个成熟的框架。

DuQuant [33] 将范围扩展到权重-激活量化,通过开发缓解激活值异常分布问题的技术,应对更具挑战性的激活量化任务。最近,QuaRot [1] 和 SpinQuant [38] 等综合性方法出现,旨在量化所有主要组件——权重、激活值和关键的 KV 缓存——通常降至 4 比特。这些方法利用旋转变换在整个模型中创建更利于量化的特征分布。

### 推测解码

推测解码 [29, 39, 43] 是一类 LLM 推理加速方法,其核心是在一次模型前向传播中验证多个推测出的 token,以缓解 LLM 解码的内存瓶颈问题。推测解码有多种扩展变体,其中一些 [19, 31] 不再严格遵循目标模型的分布。理论上,广义推测解码和测试时缩放方法都属于广义的“生成-验证”框架,我们的系统理论上可以无缝支持这些应用。

## 10 结论

本工作展示了利用移动 NPU(特别是高通 Hexagon NPU)未被充分利用的计算能力进行 LLM 测试时缩放的可行性和有效性。通过设计一个包含硬件感知的 tile 量化、权重布局优化和基于 LUT 的关键算子加速的端到端推理系统,我们证明了经过测试时缩放增强的小模型,在准确性和延迟方面可以超越传统部署的更大模型。这种方法为在资源受限的移动设备上部署高性能语言模型提供了一条新路径,推动了设备端 AI 效率与能力的帕累托前沿。

## 11 致谢

我们感谢所有匿名审稿人和我们的指导人 Yubin Xia 提供的富有洞察力的反馈和建议。
已知的开源边缘侧DNN推理框架,本研究受清华大学(AIR)-亚信科技(中国)有限公司6G网络与智能计算联合研究中心资助(项目编号20233910006),支持SpinQuant [38]和QNN后端。上述所有工作均基于高通Hexagon NPU,并使用闭源QNN [51]作为后端。vivo [6, 40]的研究工作已利用联发科NPU,但由于NeuroPilot SDK未公开,此类研究仍然稀少。

LLM量化。最知名的训练后量化算法包括GPTQ [15]和AWQ [34],它们仅对权重进行量化,且仅需少量校准数据,因此被广泛使用。后续方法如SmoothQuant [65],

[来源第15页]
在智能手机上利用移动NPU扩展LLM测试时计算 EUROSYS '26,2026年4月27–30日,英国苏格兰爱丁堡

参考文献
[1] Saleh Ashkboos, Amirkeivan Mohtashami, Maximilian Croci, Bo Li, Pashmina Cameron, Martin Jaggi, Dan Alistarh, Torsten Hoefler, 和 James Hensman. Quarot: 旋转LLM中无离群值的4位推理. 神经信息处理系统进展, 37:100213–100240, 2024.
[2] PowerServe作者. PowerServe. https://github.com/powerserve-project/PowerServe/tree/main, 2025.
[3] Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V Le, Christopher Ré, 和 Azalia Mirhoseini. 大型语言猴子:
[3] 通过重复采样扩展推理计算。arXiv预印本 arXiv:2103.03874, 2021。
arXiv:2407.21787, 2024。
[22] Sirui Hong, Xiawu Zheng, Jonathan Chen, Yuheng Cheng, Ceyao
[4] Jerry Chee, Yaohui Cai, Volodymyr Kuleshov, 和 Christopher De Sa。 Lin, Wen-Yi Liu, Bill Yin, David Jiang, Deheng Fu, Zhiyuan Lin, 等。
QuIP:具有保证的大语言模型2比特量化。 MetaGPT:面向多智能体协作框架的元编程。
载于 Alice H. Oh, Tobias Scheffer, Stephen Bach, Finale Doshi-Velez, arXiv预印本 arXiv:2308.00352, 2023。
David Garrido, Matt J. Kusner, Peter Richtarik, 和 Isabel Valera 编,
《神经信息处理系统进展》,第36卷, [23] Shengding Hu, Yuge Tu, Xu Han, Chaoqun He, Ganqu Cui, Xiang Long,
第63563–63584页。Curran Associates, Inc., 2023。 Zhi Zheng, Yewei Fang, Yuxiang Huang, Weilin Zhao, 等。MiniCPM:
[5] Jiefeng Chen, Jie Ren, Xinyun Chen, Cheng Run Yang, Ruoxi Sun, 通过可扩展训练策略揭示小语言模型的潜力。
和 Sercan O. Arik。SETS:利用自我验证和自我修正改进测试时扩展。 arXiv预印本 arXiv:2404.06395, 2024。
arXiv预印本 arXiv:2501.19306, 2025。 [24] HuggingFaceH4。扩展测试时计算——一个Hugging Face
[6] Jiyu Chen, Poh Seng Lim, Shuang Peng, Daxiong Luo, JungHau Foo, 空间。 https://huggingface.co/spaces/HuggingFaceH4/blogpost-
Yap Deep, Timothy Lee Jun Jie, Kelvin Teh Kae Wen, Fan Yang, Danyu scaling-test-time-compute, 2025。
Feng, 等。EdgeInfinite-Instruct:桥接基于SFT的优化与 [25] AMD公司。AMD处理器规格。https://www.amd.com/en/
边缘设备的NPU级效率。arXiv预印本 arXiv:2508.00370, products/specifications/processors.html, 2025。访问日期:2025。
2025。 [26] 高通公司。利用NPU和异构计算解锁设备端生成
[7] Le Chen, Dahu Feng, Erhu Feng, Rong Zhao, Yingrui Wang, Yubin 式AI。 https:
Xia, Haibo Chen, 和 Pinjie Xu。HeteroLLM:在移动SoC平台上利用异构 //www.qualcomm.com/content/dam/qcomm-martech/dm-
AI加速器加速大语言模型推理。arXiv预印本 arXiv:2501.14794, 2025。 assets/documents/Unlocking-on-device-generative-AI-with-
[8] Mouxiang Chen, Binyuan Hui, Zeyu Cui, Jiaxi Yang, Dayiheng Liu, an-NPU-and-heterogeneous-computing.pdf, 2024。访问日期:2025。
Jianling Sun, Junyang Lin, 和 Zhongxin Liu。语言模型的并行缩放定律。 [27] Oleksandra Kovaleva, Tim Dettmers, Mikel Artetxe, Luke Zettlemoyer,
arXiv预印本 arXiv:2505.10475, 2025。 Mike Lewis, Gautier Izacard, 和 Edouard Grave。大语言模型中的系统性异常值。
[9] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Jacob Hilton, Rei- arXiv预印本 arXiv:2402.01353, 2024。
ichiro Nakano, Christopher Hesse, 和 John Schulman。训练验证 [28] Tanishq Kumar, Zachary Ankner, Benjamin F Spector, Blake Bordelon,
器解决数学应用题。arXiv预印本 arXiv:2110.14168, Niklas Muennighoff, Mansheej Paul, Cengiz Pehlevan, Christopher
2021。 Ré, 和 Aditi Raghunathan。精度的缩放定律。arXiv预印本
[10] 英特尔公司。英特尔NPU加速库。https://intel.github. arXiv:2411.04330, 2024。
io/intel-npu-acceleration-library/npu.html, 2024。访问日期:[在此处插入日期]。 [29] Yaniv Leviathan, Matan Kalman, 和 Yossi Matias。通过推测解码实现Transformer的快速推理。
[11] 英特尔公司。英特尔Gaudi 3 AI加速器白皮 载于《国际机器学习大会》,第19274–19286页。PMLR, 2023。
书。https://www.intel.com/content/www/us/en/content-details/ [30] Zhen Li, Yupeng Su, Runming Yang, Congkai Xie, Zheng Wang, Zhong-
817486/intel-gaudi-3-ai-accelerator-white-paper.html, 2025。访 wei Xie, Ngai Wong, 和 Hongxia Yang。量化遇上推理:
问日期:2025。 探索大语言模型低位量化退化对数学推理的影响。arXiv预印本 arXiv:2501.03035, 2025。
[31] Bao Hao Liao, Yuhui Xu, Hanze Dong, Junnan Li, Christof Monz,
[12] Tri Dao. FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning, 2023年7月.
[13] Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, 与 Luke Zettlemoyer. Qlora: Efficient finetuning of quantized llms. arXiv preprint arXiv:2305.14314, 2023.
[14] Yash Dwivedi, Aman Madaan, Uri Alon, Graham Neubig, Kyle Richardson, Wen-tau Yih, Sourav Roy, 与 Arman Cohan. Making language models better reasoners with step-aware verifier. arXiv preprint arXiv:2306.04509, 2023.
[15] Elias Frantar, Saleh Ashkboos, Torsten Hoefler, 与 Dan Alistarh. Gptq: Accurate post-training quantization for generative pre-trained transformers. arXiv preprint arXiv:2210.17323, 2022.
[16] Georgi Gerganov. llama.cpp: Inference of meta's llama model (and others) in pure c/c++. https://github.com/ggml-org/llama.cpp, 2025.
[17] Danijar Hafner, Pranav Deka, Shixiang Shane Gu, Timothy Lillicrap, 与 Mohammad Norouzi. Reasoning as planning: LLMs as building blocks of a rational agent. 收录于第十二届国际学习表征会议 (ICLR), 2024.
[18] Zixu Hao. fastrpc_munmap/remote_mem_unmap does not seem to remove dsp-side mapping immediately #137, 2025.
[19] Zixu Hao, Huiqiang Jiang, Shiqi Jiang, Ju Ren, 与 Ting Cao. Hybrid slm and llm for edge-cloud collaborative inference. 收录于边缘与移动基础模型研讨会论文集, 第36–41页, 2024.
[20] Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul Arora, Steven Basart, Eric Tang, Dawn Song, 与 Jacob Steinhardt. Measuring massive multitask language understanding. arXiv preprint arXiv:2009.03300, 2020.
[21] Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul Arora, Steven Basart, Eric Tang, Dawn Song, 与 Jacob Steinhardt. Measuring mathematical problem solving with the math dataset. arXiv preprint arXiv:2305.14314, 2023.
Silvio Savarese, Doyen Sahoo, 与 Caiming Xiong. Reward-guided speculative decoding for efficient llm reasoning. arXiv preprint arXiv:2501.19324, 2025.
[32] Heng Liao, Jiajin Tu, Jing Xia, Hu Liu, Xiping Zhou, Honghui Yuan, 与 Yuxing Hu. Ascend: a scalable and unified architecture for ubiquitous deep neural network computing: Industry track paper. 收录于2021年IEEE国际高性能计算机体系结构研讨会 (HPCA), 第789–801页. IEEE, 2021.
[33] Haokun Lin, Haobo Xu, Yichen Wu, Jingzhi Cui, Yingtao Zhang, Linzhan Mou, Linqi Song, Zhenan Sun, 与 Ying Wei. Duquant: Distributing outliers via dual transformation makes stronger quantized llms. 神经信息处理系统进展, 37:87766–87800, 2024.
[34] Ji Lin, Jiaming Tang, Haotian Tang, Shang Yang, Wei-Ming Chen, Wei-Chen Wang, Guangxuan Xiao, Xingyu Dang, Chuang Gan, 与 Song Han. Awq: Activation-aware weight quantization for on-device llm compression and acceleration. 机器学习与系统会议论文集, 6:87–100, 2024.
[35] Yu-Shan Lin, Cheng-En Wu, Hsin-Hsuan Chen, Chi-Jen Lee, 与 Da-Cheng Juan. Do emergent abilities exist in quantized large language models: An empirical study. 收录于计算语言学协会 (ACL) 2023 发现卷, 第14076–14087页. 计算语言学协会, 2023.
[36] Ruikang Liu, Yuxuan Sun, Manyi Zhang, Haoli Bai, Xianzhi Yu, Tiezheng Yu, Chun Yuan, 与 Lu Hou. Quantization hurts reasoning? An empirical study on quantized reasoning models. arXiv preprint arXiv:2504.04823, 2025.
[37] Runze Liu, Junqi Gao, Jian Zhao, Kaiyan Zhang, Xiu Li, Biqing Qi, Wanli Ouyang, 与 Bowen Zhou. Can 1b llm surpass 405b llm? Rethinking compute-optimal test-time scaling. arXiv preprint arXiv:2504.04823, 2025.

[来源页 16]
EUROSYS '26, 2026年4月27–30日, 英国苏格兰爱丁堡  Zixu Hao 等.
arXiv:2502.06703, 2025.
[57] Gemma Team, Thomas Mesnard, Cassidy Hardin, Robert Dadashi, Surya Bhupatiraju, Shreya Pathak, Laurent Sifre, Morgane Rivière, Mihir Sanjay Kale, Juliette Love, 等. Gemma: 基于 Gemini 研究与技术的开放模型. arXiv 预印本 arXiv:2403.08295, 2024.
[38] Zechun Liu, Changsheng Zhao, Igor Fedorov, Bilge Soran, Dhruv Choudhary, Raghuraman Krishnamoorthi, Vikas Chandra, Yuandong Tian, 和 Tijmen Blankevoort. Spinquant: 基于学习旋转的 LLM 量化. arXiv 预印本 arXiv:2405.16406, 2024.
[39] Xiaofan Lu, Yixiao Zeng, Feiyang Ma, Zixu Yu, 和 Marco Levorato. 改进多候选推测解码. arXiv 预印本 arXiv:2409.10644, 2024.
[40] Xudong Lu, Yinghao Chen, Cheng Chen, Hui Tan, Boheng Chen, Yina Xie, Rui Hu, Guanxin Tan, Renshou Wu, Yan Hu, 等. Bluelm-v-3b: 面向移动设备的多模态大语言模型的算法与系统协同设计. arXiv 预印本 arXiv:2411.10640, 2024.
[41] Eric Mahurin. 高通® HexagonTM NPU. 2023 年 IEEE Hot Chips 35 研讨会 (HCS), 第 1–19 页, 2023.
[42] Meta. Llama 3.2: 面向多模态与移动 AI 的视觉与边缘优化模型. Meta AI 博客, 2024.
[43] Xupeng Miao, Gabriele Oliaro, Zhihao Zhang, Xinhao Cheng, Zeyu Wang, Zhengxin Zhang, Rae Ying Yee Wong, Alan Zhu, Lijie Yang, Xiaoxiang Shi, 等. Specinfer: 通过基于树的推测推理与验证加速大语言模型服务. 第 29 届 ACM 编程语言与操作系统架构支持国际会议论文集, 第 3 卷, 第 932–949 页, 2024.
[44] Maxim Milakov 和 Natalia Gimelshein. Softmax 的在线归一化计算. arXiv 预印本 arXiv:1805.02867, 2018.
[45] o1 Team Skywork. Skywork-o1 开放系列. https://huggingface.co/Skywork, 2024.
[46] OpenAI. OpenAI o1 系统卡. arXiv 预印本 arXiv:2412.16720, 2024.
[47] OpenAI. 基于大型推理模型的竞争性编程. arXiv 预印本 arXiv:2502.05530, 2025.
[48] Andrew Or, Apurva Jain, Daniel Vega-Myhre, Jesse Cai, Charles David Hernandez, Zhenrui Zheng, Driss Guessous, Vasiliy Kuznetsov, Christian Puhrsch, Mark Saroufim, 等. Torchao: PyTorch 原生训练到服务的模型优化. arXiv 预印本 arXiv:2507.16099, 2025.
[58] PyTorch Team. Executorch: 用于设备端部署的 PyTorch 平台. https://github.com/pytorch/executorch, 2025. 访问日期: 2025.
[59] Albert Tseng, Jerry Chee, Yaohui Cai, Volodymyr Kuleshov, 和 Christopher De Sa. QuIP#: 通过哈达玛非相干性与格码本实现更优的 LLM 量化. 第十二届国际学习表征会议, 2024.
[60] Peiyi Wang, Li Li, Zhihong Shao, RX Xu, Damai Dai, Yifei Li, Deli Chen, Yu Wu, 和 Zhifang Sui. Math-shepherd: 无需人工标注的逐步验证与强化 LLM. arXiv 预印本 arXiv:2312.08935, 2023.
[61] Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc Le, Ed Chi, 和 Denny Zhou. 自一致性改进了语言模型中的思维链推理. arXiv 预印本 arXiv:2303.11366, 2023.
[62] Jianyu Wei, Shijie Cao, Ting Cao, Lingxiao Ma, Lei Wang, Yanyong Zhang, 和 Mao Yang. T-mac: 通过查表实现边缘低比特 LLM 部署的 CPU 复兴. 第二十届欧洲计算机系统会议论文集, 第 278–292 页, 2025.
[63] Yangzhen Wu, Zhiqing Sun, Shanda Li, Sean Welleck, 和 Yiming Yang. 推理缩放定律: 面向语言模型问题求解的计算最优推理的实证分析. arXiv 预印本 arXiv:2408.00724, 2024.
[64] Chaojun Xiao, Jie Cai, Weilin Zhao, Guoyang Zeng, Biyuan Lin, Jie Zhou, Zhi Zheng, Xu Han, Zhiyuan Liu, 和 Maosong Sun. LLM 的致密化定律. arXiv 预印本 arXiv:2412.04315, 2024.
[65] Guangxuan Xiao, Ji Lin, Mickael Seznec, Hao Wu, Julien Demouth, 和 Song Han. Smoothquant: 面向大语言模型的精确且高效的训练后量化. 国际机器学习大会, 第 38087–38099 页. PMLR, 2023.
[66] Daliang Xu, Hao Zhang, Liming Yang, Ruiqi Liu, Gang Huang,
[49] Bhavana Paranjape, Amit Budhiraja, Amir Stdehghani, Gholamreza  Mengwei Xu, and Xuanzhe Liu. Fast on-device llm inference with
  Haffari, and Sameer Sawhney. Boosting llm reasoning: A crossover of  npus. In Proceedings of the 30th ACM International Conference on
  tree of thoughts and retrieve-augmented generation. arXiv preprint  Architectural Support for Programming Languages and Operating
  arXiv:2310.00844, 2023.  Systems, Volume 1, pages 445–462, 2025.
[50] Qualcomm Innovation Center, Inc. fastrpc: Fastrpc library for linux  [67] Fengli Xu, Qianyue Hao, Zefang Zong, Jingwei Wang, Yunke Zhang,
  userspace. https://github.com/quic/fastrpc, 2025.  Jingyi Wang, Xiaochong Lan, Jiahui Gong, Tianjian Ouyang, Fan Jin-
[51] Inc. Qualcomm Technologies.  Qualcomm® ai engine direct  meng, et al. Towards large reasoning models: A survey on scaling llm
  sdk. https://developer.qualcomm.com/software/qualcomm-ai-enginereasoning capabilities. arXiv preprint arXiv:2501.09686, 2025.
  direct-sdk, 2025. Unified API for AI development on Qualcomm ac-  [68] Zhenliang Xue, Yixin Song, Zeyu Mi, Xinrui Zheng, Yubin Xia, and
  celerators (Hexagon DSP, Kryo CPU, Adreno GPU). Supports direct  Haibo Chen. Powerinfer-2: Fast large language model inference on a
  offloading for TensorFlow Lite/ONNX Runtime, with HTP (Hexagon  smartphone. arXiv preprint arXiv:2406.06282, 2024.
  Tensor Accelerator) and CDSP (Hexagon Compute DSP) backend opti-  [69] Yuxuan Yan, Shiqi Jiang, Ting Cao, Yifan Yang, Qianqian Yang,
  mizations. Accessed: 2025-05-16.  Yuanchao Shu, Yuqing Yang, and Lili Qiu. Empowering agentic
[52] Alejandro Rico, Satyaprakash Pareek, Javier Cabezas, David Clarke,  video analytics systems with video language models. arXiv preprint
  Baris Ozgul, Francisco Barat, Yao Fu, Stephan Münz, Dylan Stuart,  arXiv:2505.00254, 2025.
  Patrick Schlangen, et al. Amd xdnaTM npu in ryzenTM ai processors.  [70] An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng,
  IEEE Micro, 2024.  Bowen Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, et al.
[53] Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin  Qwen2.5 technical report. arXiv preprint arXiv:2412.15115, 2024.
  Choi. Winogrande: An adversarial winograd schema challenge at scale.  [71] Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Tom Griffiths, Yuan
  arXiv preprint arXiv:1907.10641, 2019.  Cao, and Karthik Narasimhan. Tree of thoughts: Deliberate problem
[54] Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. Scaling llm  solving with large language models. Advances in neural information
  test-time compute optimally can be more effective than scaling model  processing systems, 36:11809–11822, 2023.
  parameters. arXiv preprint arXiv:2408.03314, 2024.  [72] Yuan Yao, Tianyu Yu, Ao Zhang, Chongyi Wang, Junbo Cui, Hongji
[55] DeepSeek Team. Deepseek-r1: Incentivizing reasoning capability  Zhu, Tianchi Cai, Haoyu Li, Weilin Zhao, Zhihui He, et al. Minicpm-v:
  in llms via reinforcement learning. arXiv preprint arXiv:2501.12948,  A gpt-4v level mllm on your phone. arXiv preprint arXiv:2408.01800,
  2025.  2024.
[56] Gemma Team, Aishwarya Kamath, Johan Ferret, Shreya Pathak, Nino  [73] Wangsong Yin, Daliang Xu, Mengwei Xu, Gang Huang, and Xu-
  Vieillard, Ramona Merhej, Sarah Perrin, Tatiana Matejovicova, Alexananzhe Liu. Dynamic sparse attention on mobile socs. arXiv preprint
  dre Ramé, Morgane Rivière, et al. Gemma 3 technical report. arXiv  arXiv:2508.16703, 2025.
  preprint arXiv:2503.19786, 2025.

[来源页 17]
在智能手机上利用移动 NPU 扩展 LLM 测试时计算  EUROSYS ’26, 2026年4月27–30日, 英国苏格兰爱丁堡


[74] Chujie Zheng, Zhenru Zhang, Beichen Zhang, Runji Lin, Keming Lu,  [75] Xingyu Zheng, Yuye Li, Haoran Chu, Yue Feng, Xudong Ma, Jie Luo,
  Bowen Yu, Dayiheng Liu, Jingren Zhou, and Junyang Lin. ProcessJinyang Guo, Haotong Qin, Michele Magno, and Xianglong Liu. An em-
  bench: Identifying process errors in mathematical reasoning. arXiv  pirical study of qwen3 quantization. arXiv preprint arXiv:2505.02214,
  preprint arXiv:2412.06559, 2024.  2025.
