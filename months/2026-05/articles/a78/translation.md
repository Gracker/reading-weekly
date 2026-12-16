
[Source page 1]

a rX

iv

## .O S

Ju

## 剖析移动 DVFS 调速器对 LLM 推理性能和能源效率的 影响

## 张宗璞1,2∗、Pranab Dash2∗、Y. Charlie Hu2、徐强2、李健1

## 和关海兵1 1Shanghai Jiao Tong University, Shanghai, China

## 2Purdue University, West Lafayette, USA

## 抽象的

大型语言模型 (LLM) 越来越多地集成到数十亿移动设备 上运行的各种应用程序和服务中。然而,由于对计算、 内存和最终能源的高需求,在资源有限的移动设备上部 署法学硕士面临着重大挑战。虽然当前的移动设备 LLM 框架使用三个耗电组件——CPU、GPU 和内存——即使 在运行主要使用 GPU 的 LLM 模型时,现代移动设备中 针对 CPU、GPU 和内存的优化 DVFS 调节器也是独立 运行的,并且彼此无关。受上述观察的启发,在这项工 作中,我们首先测量了由手机上的各种 LLM 模型组成 的 SOTA LLM 框架的能源效率,结果表明,与 CPU、 GPU 和内存频率的最佳组合相比,在采样预填充和解码 长度的能耗相同的情况下,三元组移动调速器的预填充 和解码延迟延长了 40.4%。其次,我们进行了深入的测 量研究,以揭示移动调控器之间复杂的相互作用(或缺 乏相互作用)如何导致LLM推理中的上述低效率。最后 ,基于这些见解,我们设计了 FUSE——一个统一的能 源感知调节器,用于优化移动设备上 LLM 推理的能源 效率。我们使用 ShareGPT 数据集进行的评估显示,对 于各种移动 LLM 模型,在每个令牌能量相同的情况下 ,FUSE 将首次令牌时间和每个输出令牌时间延迟平均 减少了 7.0%-16.9% 和 25.4%-36.8%。

## 1 简介

随着由法学硕士技术[39]支持的生成式人工智能不断快 速发展,它越来越多地融入到广泛的社会应用中。特别 是,该技术用于为数十亿移动设备上运行的个人服务提 供支持,使用户能够轻松访问个性化推荐、智能虚拟助 理和语言翻译等高级功能。在此过程中,移动平台上的 法学硕士数量激增

* These authors contributed equally to this work.

正在改变个人与技术互动的方式,使其更加直观和易于 使用。 然而,由于对计算、内存和能源的高需求,在资源有 限的移动设备上部署法学硕士面临着重大挑战。移动设 备的处理能力、内存带宽和电池寿命有限,而 LLM 推 理需要执行矩阵乘法等计算密集型操作以及访问大型 K-V 缓存等内存密集型操作,这两者都会驱动 CPU/GPU 和内存消耗大量电量并迅速耗尽电池。解决这些挑战对 于使 LLM 技术在移动设备上更易于使用和更有效至关 重要。

最近的几项工作(例如,[25,35,44,46],[42]和[14,41, 43,45])专注于在不考虑能量限制的情况下最大限度地 减少推理延迟。然而,设备上 LLM 的能耗仍然非常高 ,可能会限制日常用户的常规使用。例如,最近的一项 研究 [21] 表明,在 iPhone 14 Pro 上使用专为移动设备定 制的 4 位量化 LLM 时,仅推断 490 到 590 个提示可能 会耗尽电池。

在本文中,我们对移动设备上的 LLM 推理服务进行 了两个关键观察。首先,当前用于移动设备的 LLM 框 架(例如 llama.cpp [13])使用三个耗电组件:CPU、GP U 和内存,即使主要运行基于 GPU 的 LLM 推理也是如 此。虽然预计基于 GPU 的 LLM 推理将大量使用 GPU 和内存,但 CPU 也发挥着重要作用。这是因为 CPU 仍 然积极支持 OpenCL,这是最先进的移动 LLM 框架常用 的 GPU 编程框架。

其次,现代移动操作系统 (OS) 具有针对 CPU、GPU 和内存进行优化的调节器,这些调节器执行 DVFS 以提 高相应组件的能效 [2,4,19]。但这些调节器被设计为独 立运行而无需协调,这可能导致整个系统的能源效率不 理想。例如,当运行基于 GPU 的 LLM 时,CPU 可能会 降低其频率以节省 CPU 功率,而不考虑

1

[Source page 2]

GPU 的高利用率,依赖于 CPU 快速为下一个算子提供 数据,可能会延长端到端推理延迟并增加每次推理的能 量。

受上述观察的启发,在本文中,我们首次深入研究了 LLM 推理过程中移动 CPU、GPU 和内存调节器的相互 作用。我们的研究回答了以下问题。

(1) 现代移动设备上的调控器对于 LLM 推理工作负载 的工作效果如何?为了研究调速器对 LLM 推理性能和 能效的影响,我们精心设计了一个基准测试平台,可以 在每次 LLM 推理运行期间控制 CPU/GPU/内存频率或使 用 Android 手机的默认调速器,并自动执行大量推理运 行,同时测量详细的推理性能(预填充与解码)和功耗 。使用测试台,我们搜索最佳的 CPU/GPU/内存频率, 在不消耗比使用采样预填充/解码长度的默认调节器更多 能量的约束下最大限度地减少推理延迟。我们的结果表 明,默认调节器的推理延迟和能源效率可能远非最佳。 例如,与默认调节器相比,固定组件以最佳频率组合运 行可以将预填充和解码延迟减少高达 40.4%,或将能耗 减少高达 16.6%。

(2)为什么单独优化的调节器在一起会导致LLM推 理的性能和能源效率低下?为了回答这个问题,我们设 计了一组受控实验,首先隔离并深入了解各个移动调控 器的行为和影响(例如,通过固定我们的基准测试台启 用的其他调控器的频率),然后检查它们同时运行时的 相互作用,以实现 LLM 推理工作负载。我们的实验提 供了几个重要的见解:(1)当默认调控器单独工作时 ,即尝试优化各个组件的能效时,GPU和CPU调控器倾 向于选择低频率,从而导致推理延迟长和能效低。例如 ,如果选择更高的 GPU 频率(848 和 762 MHz),Tiny Llama-1.1B 和 StableLM-Zephyr-3B 模型的 GPU 运行频 率为 424.4 和 411.4 MHz,则在 GPU 调速器下解码的每 个输出令牌时间(TPOT)可以减少 41.0% 和 34.6%,而 不会增加能耗。同样,在 EAS 调速器下,两种型号分别 选择了过低的 CPU 频率(1130.8 和 1038.8 MHz),如 果 EAS 为这两种型号分别选择了较高的 CPU 频率(225 2 和 2401 MHz),解码时的 TPOT 可以减少 13.2% 和 1 3.4%。 (2)当GPU

和 CPU 调速器同时起作用,它们可以拮抗地触发“螺 旋下降”效应,相互驱动以级联降低 CPU/GPU 频率, 这解释了 (1) 中观察到的长推理延迟和低能效。我们进 一步揭示了拮抗效应的根本原因,它源于每个调控器独 立地调整其频率以试图实现其指定的利用目标。

(3) 如何设计一个统一的能源感知调节器来优化 LLM 推理的所有三个耗电组件的能源效率?为了避免上述根 本原因分析中发现的独立作用的调速器之间的这种对抗 效应,需要一个整体的节能调速器来管理所有三个组件 。为此,我们推出了 FUSE,一个统一的能源感知调节 器,用于优化移动设备上 LLM 推理的能源效率。 FUSE 分两个阶段运行。在离线阶段,它对三个耗电组件执行 基于分析的高效搜索,以最小化给定能量预算的推理延 迟或最小化给定推理延迟目标的能量消耗,即用于预填 充的 TTFT 和用于解码的 TPOT。在运行时,对于每个 推理请求,它都会以最佳频率组合查找并固定组件。我 们在 Android Pixel 7 和 Pixel 7 Pro 手机上制作了 FUSE 原型,并使用 ShareGPT 数据集对其进行了评估。我们 的结果表明,与默认的移动调速器相比,FUSE 使各种 移动 LLM 模型的 TTFT 和 TPOT 平均降低了 7.0%-16.9 % 和 25.4%-36.8%。

我们发布了 FUSE 作为 llama.cpp 框架的扩展,以促 进节能 LLM 推理的进一步研究。

## 2 背景和动机 2.1 LLM Inference的计算特点

最流行的 LLM 模型(例如 GPT [7] 和 Llama [37] 系列) 的推理是以自回归方式完成的,它由两个阶段组成:预 填充阶段,其中处理用户提示以生成响应的第一个令牌 ;以及解码阶段,其中后续令牌被逐一生成,直到达到 特殊的序列结束令牌。两个阶段都运行相同的 LLM 模 型,该模型由多个(Llama-2 7B [38] 为 32 个)Transfor mer 块组成,每个 Transformer 块又由一个注意力组件和 一个 MLP 组件组成 [39]。 LLM 模型仅在预填充阶段运 行一次,其中来自用户提示的令牌会批量处理,这是非 常计算密集型的。另一方面,在解码阶段,模型为每个 输出令牌运行一次。

2

[Source page 3]

GPU Frequency (in MHz)

剖析 Im pact of Mobile DVFS Governors on LLM Inference Performance and Energy 效率

**表 1:Pixel 7 和 Pixel 7 Pro 中的可用频率**

## Governor Available Frequencies (MHz)

CPU 500, 851, 984, 1106, 1277, 1426, 1582, 1745, 1826, 2048, 2188, 2252, 2401, 2507, 2630, 2704, 2802, 2850

GPU 151, 202, 251, 302, 351, 400, 471, 510, 572, 701, 762, 848

Memory 421, 546, 676, 845, 1014, 1352, 1539, 1716, 2028, 2288, 2535, 2730, 3172

然而,随着广泛使用的KV缓存优化,模型只需要处理 最后一个令牌就可以生成下一个令牌。因此,该模型本 质上以批量大小 1 运行,并且计算强度较低。两个阶段 的不同计算特性通常需要不同的优化配置 [32, 50],这 也需要不同的能量特性(正如我们将在第 4 节中看到的 )。

## 2.2 LLM 推理使用多个硬件组件

当前的移动 LLM 框架 [13,17,36,42],例如 llama.cpp [13] ,使用所有三个耗电组件:CPU、GPU 和内存,即使在 主要运行基于 GPU 的 LLM 模型时也是如此。 LLM 模 型在移动 GPU 上运行通常比在移动 CPU 上运行效率更 高 [21]。这种基于 GPU 的 LLM 模型通常使用 OpenCL ,这是移动 GPU 的著名编程框架。 OpenCL 提供了一 种异步抽象,其中内核序列被排队到命令队列中,Open CL 客户端只需等待 GPU 完成执行排队的内核,而无需 与中间的 GPU 同步。然而,与桌面GPU相比,移动GP U对队列管理的硬件支持有限。例如,ARM Mali GPU 仅具有浅队列,最多有 2 个未完成的条目 [29]。因此, OpenCL 库(在 CPU 上运行)仍然需要管理更深的命令 队列,并在 GPU 上排队的内核完成时将新内核提供给 GPU。因此,即使大部分计算被卸载到移动 GPU,CPU 也会在 LLM 推理的整个持续时间内持续参与。

## 2.3 移动DVFS调速器

Android 等移动操作系统采用 DVFS 调节器来执行动态 电压和频率调节 (DVFS),以优化 GPU、CPU 和内存等 耗电硬件组件的能效。直观地说,组件的能效是其功耗 和完成给定工作负载 e= energy/load= power∗runtime/load 的运行时间的函 数。由于通常增加工作频率会减少运行时间,但会增加 功率,反之亦然,调速器的目标是选择一个平衡两者的 目标频率,以实现高能效。在实践中,由于功率和运行 时间都不容易测量,因此实用的调速器设计

**图 1:每个 GPU 频率的目标利用率范围**

是根据观察到的系统统计数据(例如组件的利用率)来 调整频率,即,如果硬件利用率超过(低于)某个阈值 ,则通过将运行频率增加(减少)到下一个频率(基于 预定义的利用率到频率查找表),尝试使组件围绕目标 利用率运行。

![图 1](articles/a78/images/a78-001.png)

Android 等移动操作系统中使用的现成调速器是针对 各个硬件组件单独设计和优化的;在运行时,它们彼此 独立运行。

GPU 调速器。 Quickstep [2] 调速器用于管理最近几代 手机(例如从 Pixel 6 到最新 Pixel 9 的 Google Pixel 系 列)的 GPU 频率。它根据制造商提供的每个 GPU 频率 的最小和最大利用率的预定义表来确定目标频率。图 1 描述了阈值限制(从 dvfs_table 中找到)——如果利用 率低于最小利用率,则频率会降低,如果超过最大利用 率,则频率会升高。

内存调速器。内存接口 (MIF) [3,4,9] 将主内存连接到 所有系统组件,例如 CPU 和 GPU。主内存的读写事务 数量受 MIF 频率的影响,例如,如果 MIF 频率太低, 则 CPU 将产生更高的数据延迟并开始停顿。当正在运 行的任务在计算阶段和内存阶段之间切换时,将会出现 内存事务突发与空闲或轻负载周期交织的情况。 MIF 的 主要目标是在突发期间以最小的延迟传输数据。为此, MIF 使用交互式调节器,当观察到内存总线利用率较高 时,将内存频率提高到峰值,并在利用率下降时降低频 率,方法是根据制造商提供的公式和预定义因子 [1] 计 算目标频率,并将 MIF 频率设置为表 1 中最接近目标频 率的 13 个频率之一。上述过程每 20 ms 重复一次 [5,6,8, 33]。

CPU调速器。 Android 智能手机采用能源感知调度 (E AS) [19] 进行 CPU 电源管理,

3

[Source page 4]

其中包括任务分配和 DVFS 控制。确定给定任务的正确 频率分两步完成。 (1)首先,EAS确定任务的负载。对任 务负载的直接估计是其 CPU 利用率。然而,这种估计 并不是频率不变的,因为频率较低时 CPU 利用率通常 较高。为此,EAS 对不同频率下测量的 CPU 利用率应 用不同的缩放因子,以便同一任务的缩放负载保持大致 相同。任务的当前负载是根据每毫秒采样的历史负载来 估计的,早期样本呈指数衰减。 (2) 其次,EAS 提供了 每个集群的负载频率查找表,用于查找可以满足估计任 务负载的最低频率。当任务等待 I/O 或其他资源(例如 GPU)时,任务负载继续衰减[10]。因此,由于任务负 载较低,EAS 可能会为 LLM 推理等 GPU 密集型任务选 择较低的 CPU 频率。

## 2.4 研究问题

上述讨论强调了两个观察结果:(1)当前的移动 LLM 框架使用三个耗电组件——CPU、GPU 和内存——即使 在运行主要基于 GPU 的 LLM 推理时也是如此; (2) An droid 等移动操作系统中采用的 DVFS 调节器旨在优化 各个组件(CPU、GPU 和内存)的能源效率。因此,他 们忽视了彼此的动态调整。不同管理者之间缺乏协调可 能会导致整个系统的能源效率不理想,并引发以下研究 问题:

• 现代移动设备上的调控器在 LLM 推理工作负载方面 的表现如何? (§4) • 管理者之间错综复杂的相互作用(或缺乏相互作用) 是如何导致法学硕士推理中的能源效率低下的? (§5) • 如何设计一个统一的能源感知调节器来优化LLM推理 中涉及的所有三个硬件组件的整体能源效率? (§6)

为了回答这些问题,我们首先进行深入的测量研究, 比较默认 DVFS 调节器和所有三个组件(CPU、GPU 和 内存)的受控工作频率下的 LLM 推理的能量消耗和性 能。

## 3 方法论

为了能够进行详细的性能和功耗测量,以研究默认移动 调节器在设备上 LLM 推理中的有效性,我们精心设计 了一个基准测试平台。

平台和功率测量。我们的硬件平台由多款中端智能手 机、Google Pixel 组成

Pixel 7 和 Pixel 7 Pro,配备 Google Tensor G2 CPU 和 M ali-G710 MP7 GPU,运行原生 Android 13。Pixel 7 配备 8GB DRAM,Pixel 7 Pro 配备 12GB DRAM。手机已root 并打开;它们的电池被绕过,电话由 Monsoon 功率监视 器 [26] 供电,该监视器每 0.2 毫秒报告一次细粒度的功 耗。由于adb [12]在实验期间不可用,我们在手机上实现 了一个分析守护进程来自动执行基准脚本。分析过程中 屏幕会关闭,因此不会消耗电力。

州长们。 Pixel 7 和 Pixel 7 Pro 手机默认使用一组现代 调节器:用于 CPU 的调度像素 EAS、用于 GPU 的 Quic kstep 调节器以及用于内存接口的交互式调节器。为了将 这些调速器下的 LLM 推理的性能/能量消耗与 CPU/GPU /内存频率的替代配置下进行比较,我们需要一种方法将 CPU/GPU/内存固定到给定的频率组合。我们通过利用 默认调控器来实现这一目标。具体来说,由于每个组件 的调速器在组件的最小和最大频率之间运行,因此我们 可以通过将组件(例如 GPU)写入调速器的目标最小频 率(scaling_min_freq 或 min_freq)和最大频率(scaling _max_freq 或 max_freq)来将组件(例如 GPU)固定到 固定频率(例如 fGPU )。我们将此设置表示为 Pin。

LLM 框架和模型。我们的测试床专注于流行的 llama. cpp [13] 框架,该框架是一个 C++ 库,用于执行高效的 LLM 跨平台推理,重点是优化张量运算以提高性能。我 们选择了一组广泛用于研究和实际移动应用的LLM模型 ,即TinyLlama 1.1B [48]、StableLM-Zephyr 3B和Llama-2 7B [38]。由于内存限制,所有 Llama-2 [38] 实验都在 Pixel 7 Pro 上运行,而其他实验则在 Pixel 7 上运行。 [2 1] 等先前的研究报告称,将 LLM 卸载到移动 GPU 可以 比在 CPU 上运行实现更高的能源效率,因此我们通过 将其链接到 CLBlast 库,在支持 OpenCL 的 llama.cpp 框 架中启用 GPU 推理 [27]。执行推理时,模型在性能核心 (ARM Cortex-X1)上启动,而其他分析过程则固定在 LITTLE 核心(ARM Cortex-A55)上。

指标。为了量化推理性能,我们报告了预填充阶段的 首次令牌时间(TTFT)和解码阶段的每个输出令牌时 间(TPOT)。我们考虑典型的移动LLM使用场景,即 电话用户在前一个请求返回后发起新的推理请求,即TT FT中不考虑预填充阶段的输入排队时间。一些实验中还 酌情报告了端到端延迟(E2E)。为了量化推理能源效 率,我们报告每个代币的能源,即(设备的)消耗了多 少能源

4

[Source page 5]

剖析 Im pact of Mobile DVFS Governors on LLM Inference Performance and Energy 效率

**图 2:默认调节器 (Gov) 和不同频率组合 (Pin) 下的推理延迟 和能量消耗比较。**

![图 2](articles/a78/images/a78-010.png)

每个预填充或解码令牌,分别计算为预填充和解码阶段 的 P∗TTFT/Np 和 P∗TPOT,其中 P 表示预填充或解码 阶段的平均功耗,Np 表示预填充提示长度(令牌数量 )。

## 4 移动DVFS调速器的最优性

我们通过测量默认移动 DVFS 调节器(表示为 Gov)以 及所有 CPU、GPU 和内存频率组合(表示为 Pin)下 L LM 推理的延迟和能效开始我们的研究。图 2 显示了使 用两种不同模型使用 32 个预填充令牌和 32 个解码令牌 进行 LLM 推理的每个频率组合(灰点)以及默认调节 器(“×”标记)的延迟和能耗。总共有 18 ∗ 12 ∗ 13 = 2 808 种频率组合,如表 1 所示。我们发现,在所有 Pin 频率组合中,与调速器相比,许多频率组合能够同时实 现更好的推理延迟和更低的能耗(每个图的左下区域) 。在与 Gov 相同的能耗下,TinyLlama 的预填充 TTFT 和解码 TPOT 分别可减少 40.4% 和 31.8%,StableLM 分 别可减少 23.0% 和 37.1%。另一方面,在与 Gov 相同的 TTFT 或 TPOT 的情况下,TinyLlama 在预填充和解码中 每代币能量最多可降低 14.9% 和 5.0%; StableLM 分别 高达 16.6% 和 12.3%。

为了了解不同序列长度的趋势,我们进行了额外的实 验,预填充和解码长度为 32、64、128 或 256 个标记( 总共 16 种组合)。图 3 将 Gov 下的端到端推理延迟与 TinyLlama 模型相同能耗下最快的 Pin 延迟组合进行了 比较,表示为

**图 3:使用默认调速器 (Gov) 的移动设备上的 TinyLlama 的端 到端推理延迟与以最佳频率组合 (Pin-Opt) 运行相比,该组合 消耗的能量与使用默认调速器时相同。 P32、P64、P128、P25 6 指预填充长度为 32、64、128、256 个令牌。**

![图 3](articles/a78/images/a78-011.png)

引脚选项。我们看到 Pin-Opt 始终如一地实现了更短的 端到端延迟。例如,通过 128 个预填充令牌和 256 个解 码令牌,Pin 将端到端延迟从 115.15 秒减少到 42.50 秒 (减少 63%)。平均而言,在 16 种组合中,Pin 下的端 到端延迟比 Gov 下低 54.9%。

综上所述,上述结果表明,默认调节器下的能源效率 和推理延迟远非最佳。

## 5 了解 DVFS 调控器的影响

为了了解 LLM 推理过程中 DVFS 调控器之间的相互作 用(或缺乏相互作用)及其对推理性能和能源效率的影 响,我们设计了受控实验,首先隔离各个调控器的行为 ,然后检查它们之间的级联效应。

## 5.1 GPU 调控器仅支持 GPU 能量感知

为了将 GPU 调速器对 LLM 推理的影响与其他调速器隔 离,我们固定 CPU 和内存频率,并比较默认 GPU 调速 器下的 LLM 推理与使用 Pin 将 GPU 频率固定到每个可 用频率时的 LLM 推理。由于页面限制,我们显示预填 充和解码长度固定为 32 个标记的结果;其他预填充/解 码长度组合的结果类似。

由于默认 GPU 调节器下的实际 GPU 频率在 LLM 推 理过程中可能会有所不同,为了直观地比较调节器下的 结果与单独固定 GPU 频率下的结果,我们报告一个有 效频率,计算为推理过程中每个观察到的频率的加权平 均值,对于在调节器下运行的每个推理;每个频率的权 重是调速器停留在该特定频率的时间百分比。

解码。在第一组实验中,我们将 CPU 和内存频率固 定为固定值。图 4(a) 上半部分显示了与 GPU 固定在各 种 LLM 模型的每个可用频率时相比,在 GPU 调速器下 解码 TPOT 与每个令牌的能耗之间的关系。总体而言, GPU 调控器未能实现延迟或延迟

5

[Source page 6]

## 102

## 103

## 104

## (m

## s

## )

Better

B e

t te

r

Gov-TinyLlama

Pin-TinyLlama

Gov-StableLM

Pin-StableLM

Gov-Llama-2

Pin-Llama-2

200 1200 2200 0

## 200

## 400

## 600

## 800

## F

## re q

## Energy (mJ)

## 0

## 200

## 400

## 600

## 800

## (m

## s

## )

Better

B e

t te

r

Gov-3172 Gov-2028 Gov-1014 Gov-421

Pin-3172 Pin-2028 Pin-1014 Pin-421

250 300 350 400 450 500 0

## 200

## 400

## 600

## 800

## F

## re q

## Energy (mJ)

## 0

## 200

## 400

## 600

## (m

## s

## )

Gov-2401 Gov-1826 Gov-1277 Gov-500

Pin-2401 Pin-1826 Pin-1277 Pin-500

Better

B e

t te

r

350 400 450 500 550 0

## 200

## 400

## 600

## 800

## F

## re q

## Energy (mJ)

## 100

## 101

## 102

## (s

## )

Better

B e

t te

r

Gov-TinyLlama Gov-StableLM Gov-Llama-2

Pin-TinyLlama Pin-StableLM Pin-Llama-2

0 500 1000 1500 0

## 200

## 400

## 600

## 800

## F

## re q

## Energy (mJ)

## 0

## 5

## 10

## 15

## (s

## )

Better

B e

t te

r

Gov-3172 Gov-2028 Gov-1014 Gov-421

Pin-3172 Pin-2028 Pin-1014 Pin-421

170 195 220 245 270 0

## 200

## 400

## 600

## 800

## F

## re q

## Energy (mJ)

## 0

## 5

## 10

## 15

## (s

## )

Gov-2401 Gov-1826 Gov-1277 Gov-500

Better

B e

t te

r

Pin-2401 Pin-1826 Pin-1277 Pin-500

180 210 240 270 300 330 0

## 200

## 400

## 600

## 800

## F

## re q

## Energy (mJ)

(a) Various Models (b) Varying pinned fMEM (c) Varying pinned fCPU 图 4:与将 GPU 固定在每个可用频率 (Pin) 相比,GPU 调速器 (Gov) 的解码延迟和每个令牌的能量。我们在(a)和(b)中设置fCPU=1 826 MHz,在(a)和(c)中设置fMEM=3172 MHz。 (b) 和 (c) 中的图适用于 TinyLlama。与 GPU 调速器 Pin-Opt 具有相同能量消耗的最 低延迟频率组合标有 。

(a) Various Models (b) Varying pinned fMEM (c) Varying pinned fCPU 图 5:预填充 TTFT 和 GPU 调速器 (Gov) 的每令牌能量与将 GPU 固定在每个可用频率 (Pin) 的比较。我们在(a)和(b)中设置fCPU=1 826 MHz,在(a)和(c)中设置fMEM=3172 MHz。 (b) 和 (c) 中的图适用于 TinyLlama。与 GPU 调速器 Pin-Opt 具有相同能量消耗的最 低延迟频率组合标有 。

能量最优性。例如,TinyLlama 每个代币的 402.7 mJ 实 现了 215.1 毫秒的 TPOT,而将 GPU 固定在 848 MHz 时,延迟降低了 41.0%(126.9 毫秒),而能耗却相似 (396.5 mJ)。对于 StableLM,它以每个令牌 937.5 mJ 的速度实现了 495.0 ms TPOT,而将 GPU 固定在 762 M Hz 时,延迟降低了 34.6%(323.6 ms),而能量消耗类 似(907.2 mJ)。另外,Pin 在两个模型的延迟相似的情 况下分别实现了 7.0% 和 7.6% 的能耗降低。

为了理解为什么 GPU 调速器无法实现最低 TPOT, 我们在图 4(a) 下半部分绘制了所有推理运行的相应 GP U 频率。我们发现 TinyLlama 和 StableLM 的 GPU 调速 器运行频率过低;两种型号的有效 GPU 频率分别为 42 4.4 MHz 和 411.0 MHz。

对于较大模型,GPU 调速器下的 TPOT 更接近最佳值 。这是因为解码较大的模型需要更多的计算密集度(解 码长度为 32 个令牌,TPOT 由 LLM 中的 MLP 层主导 )并驱动

GPU 以更高的利用率运行,允许调控器将 GPU 频率提 高到足够高(第 2.3 节)。例如,对于Llama-2,GPU调 速器下的有效频率为624.1 MHz,TPOT仅比相同能耗约 束下的最佳GPU频率高8.7%。

在第二组实验中,我们专注于 TinyLlama 模型,并重 复上述实验,同时改变内存固定的频率集。图4(b)显示 了结果。我们看到,当改变固定内存频率时,GPU 调速 器始终选择过低的频率,从而导致较高的 TPOT 和每令 牌能量。例如,当内存固定在 1014 MHz 的中频时,GP U 调速器下的有效 GPU 频率为 346.5 MHz,实现了 273. 9 ms TPOT 和 340.0 mJ 每个令牌的能量,而将 GPU 固 定在 762 MHz 时,TPOT 降低了 41.0%(161.6 ms), 能耗也类似(300.4 mJ)。此外,较低的内存频率似乎 会导致 GPU 调速器降低

6

[Source page 7]

Better

Gov-848 Gov-701 Gov-471 Gov-302

Pin-848 Pin-701 Pin-471 Pin-302

280 320 360 400 0

## Energy (mJ)

## 0

## 100

## 200

## 300

## 400

## (m

## s

## )

Better

B e

t te

r

Gov-2401 Gov-1826 Gov-1277 Gov-500

Pin-2401 Pin-1826 Pin-1277 Pin-500

280 305 330 355 380 405 0

## 1000

## 2000

## 3000

## ry

## F

## re q

## Energy (mJ)

剖析 Im pact of Mobile DVFS Governors on LLM Inference Performance and Energy 效率

(a) Various Models (b) Varying pinned fGPU (c) Varying pinned fCPU 图 6:与在每个可用频率 (Pin) 固定内存相比,内存调速器 (Gov) 的解码延迟和能量消耗。 GPU 和 CPU 频率固定为 471 MHz 和 1 826 MHz。 (b) 和 (c) 中的图适用于 TinyLlama。与内存调速器 Pin-Opt 具有相同能量消耗的最低延迟频率组合标有 。

**图 7:将 CPU 固定在每个可用频率和 fGPU=701 MHz(左) 时的 GPU 利用率,以及将 GPU 固定在每个可用频率和 fCPU= 2188 MHz(右)时的 CPU 利用率。绘图适用于 TinyLlama 和 fMEM=3172 MHz。**

![图 7](articles/a78/images/a78-015.png)

用于保持足够 GPU 利用率的 GPU 频率,例如,在给定 3172、2028、1014 和 421 MHz 固定内存频率的情况下 ,GPU 调节器下的有效 GPU 频率分别为 424.4、406.0 、346.5 和 259.7 MHz。 在第三组实验中,我们固定内存频率并在不同的固定 CPU频率下重复上述实验。如图 4(c) 所示,中高 CPU 频率对 GPU 调速器的影响有限。过低的 CPU 频率(例 如 500 MHz)会导致 GPU 调节器频繁选择较低的 GPU 频率,从而导致与最佳配置(高 GPU 频率)相比,TP OT 和每个令牌的能量较高。

GPU 调控器倾向于选择较低频率的原因是解码阶段的 GPU 利用率较低,促使调控器降低 GPU 频率以尝试将 利用率带到目标范围(第 2.3 节)。图 7(左图)展示 了当 CPU 固定在每个可用频率时的 GPU 利用率。即使 CPU 固定在最高频率 2850 MHz 时,平均 GPU 利用率 仍保持在 70.9%,低于图 1 所示的目标范围。因此,GP U 调速器会降低 GPU 频率。

预填充。我们在LLM推理的预填充阶段重复上述三组 实验。结果如图 5 所示。我们进行了以下观察。 (1) 图5 (a)

上图显示,与解码不同,GPU 调节器为三个 LLM 模型 实现了接近最佳的 TTFT 和每个令牌的能量。这是因为 与解码相比,预填充由于令牌批处理而享有更高的 GPU 利用率,这导致 GPU 调控器选择足够高的频率,如图 5 (a) 下半部分所示。例如,TinyLlama、StableLM 和 Lla ma-2 的有效 GPU 频率分别为 680.7、738.8 和 811.3 MH z;将 TinyLlama 的 GPU 频率固定到最佳频率 762 MHz 仅将 GPU 调速器的 TTFT 减少了 11.2%,从 3.2 秒减少 到 2.9 秒。 (2) 图 5(b) 显示 GPU 调速器还通过选择高频 ,在各种固定内存频率下实现了接近最佳的 TTFT 和能 效,例如,2028、1014 和 421 MHz 固定内存频率的有 效 GPU 频率分别为 664.8、682.1 和 733.3 MHz。 (3) 图 5(c) 显示 GPU 调速器可以通过选择高 GPU 频率和各种 固定 CPU 频率来实现接近最佳的 TTFT 和能源效率。

GPU调速器选择高频率的原因是预填充阶段GPU利用 率升高,这促使GPU调速器选择高GPU频率。如图 7( 左图)所示,当 CPU 固定在 2188 MHz 的中频时,平均 GPU 利用率达到 82.8%,根据图 1,处于第二高 GPU 频 率 762 MHz 的目标利用率范围内。

要点:努力满足利用率目标范围的 GPU 调速器往往会 在解码阶段以过低的频率运行 GPU,从而导致较长的延 迟和较低的能源效率。在预填充中,GPU利用率很高, GPU调速器可以以足够高的频率操作GPU,以实现接近 最佳的TTFT和能效。

7

[Source page 8]

## 102

## 103

## (m

## s

## )

Better

B e

t te

r

Gov-TinyLlama

Pin-TinyLlama

Gov-StableLM

Pin-StableLLM

Gov-Llama-2

Pin-Llama-2

200 600 1000 1400 0

## 500

## 1000

## 1500

## 2000

## 2500

## F

## re q

## Energy (mJ)

## 200

## 400

## 600

## 800

## (m

## s

## )

Better

B e

t te

r

Gov-848 Gov-701 Gov-471 Gov-302

Pin-848 Pin-701 Pin-471 Pin-302

860 920 980 1040 0

## 500

## 1000

## 1500

## 2000

## 2500

## F

## re q

## Energy (mJ)

## 200

## 400

## 600

## 800

## (m

## s

## )

Better

B e

t te

r

Gov-3172 Gov-2028 Gov-1014 Gov-421

Pin-3172 Pin-2028 Pin-1014 Pin-421

700 800 900 1000 0

## 500

## 1000

## 1500

## 2000

## 2500

## F

## re q

## Energy (mJ)

(a) Various Models (b) Varying pinned fGPU (c) Varying pinned fMEM 图 8:与将 CPU 固定在每个可用频率 (Pin) 相比,EAS (Gov) 的解码延迟和能量消耗。我们在(a)和(b)中设置fMEM= 3172 MHz, 在(a)和(c)中设置fGPU= 701 MHz。图 (b) 和 (c) 适用于 StableLM。与 EAS、Pin-Opt 具有相同能量消耗的最低延迟频率组合标有 。

## 5.2 内存调控器

接下来,我们通过固定 CPU 和内存频率,将内存调控 器对 LLM 推理的影响与其他调控器隔离开来,并比较 默认内存调控器下的 LLM 推理与使用 Pin 将内存固定 到每个可用频率时的 LLM 推理。图 6 显示了解码结果 。我们提出以下观察。 (1) 图 6(a) 显示了固定 GPU 和 C PU 频率为 471 MHz 和 1826 MHz 的各种模型的结果。 我们看到内存调控器实现了接近最佳的推理延迟和每个 令牌的能耗。例如,对于 TinyLlama,它实现了 313.5 m J 每个代币能量和 152.4 ms TPOT,有效频率为 1019.8 MHz。在相同的能量预算下,只有一种固定内存频率( 1539 MHz)略优于内存调速器;它实现了每个代币 309. 9 mJ 能量和 145.1 ms TPOT(比内存调节器低 4.8%)。 (2) 当我们关注 TinyLlama 并改变固定 GPU 频率(图 6( b))或固定 CPU 频率(图 6(c))时,可以观察到类似的 趋势。图 6(b) 中观察到一个例外,此时 GPU 固定在其 最高频率 848 MHz。在这种情况下,内存调控器持续以 最高内存频率(3172 MHz)运行,与最低能量固定内存 频率 2028 MHz(每个令牌 363.4 mJ)和内存调控器具 有相同的 TPOT(117.3 ms)相比,会导致高能耗(每 个令牌 385.6 mJ,118.2 ms TPOT)。在预填充中也观察 到类似的趋势,由于页数限制,结果被省略。

要点:当固定 CPU/GPU 频率时,默认内存调控器可以 实现接近最佳的推理延迟和每个令牌的能耗。

## 5.3 EAS 仅支持 CPU 能源感知

尽管移动 LLM 框架将大部分计算卸载到 GPU(如第 2.2 节中所述),但 CPU 仍然扮演着

在推理过程中发挥着关键作用,因此其频率可以直接影 响推理性能和能源效率。我们通过在以下实验中固定 G PU 和内存频率来分析 EAS 的影响。

解码。图 8 比较了 EAS 下解码阶段的推理性能以及 将 CPU 固定在每个可用频率上的情况。我们观察到, 与最佳固定 CPU 频率相比,EAS 始终实现更高的 TPOT 和能耗,无论模型大小(图 8(a))、固定 GPU 频率(图 8(b))或固定内存频率(图 8(c))如何。例如,当 GPU 固定在 471 MHz 的中频(如图 8(b)所示)时,EAS 实现了每个令牌 955.1 mJ 能量和 497.5 ms TPOT,而将 CPU 固定在 2252 MHz 时,在类似的能耗(943.5 mJ) 下,TPOT 降低了 11.8%(438.6 ms)。即使将 CPU 固 定在 1426 MHz,TPOT 也会降低 6.5%,每个令牌的能 量也较低 (930.2 mJ)。

EAS下较长的TPOT可以通过它如何选择CPU频率来解 释。上图的下半部分显示,EAS 始终选择比实现与 EAS 相同能量的最佳固定 CPU 频率更低的 CPU 频率。例如 ,TinyLlama、StableLM 和 Llama-2 的有效 CPU 频率分 别为 1130.8、1038.8 和 907.2 MHz,分别低于最佳固定 CPU 频率 2252、2401 和 2401 MHz。我们还观察到 EAS 选择的 CPU 频率遵循双峰分布模式; EAS 在推理期间 频繁地在两个值之间切换,时间大致相等:一种中频( 例如 1426 MHz)和一种低频(例如 851 或 500 MHz) 。

预填充。对于预填充阶段,与解码阶段类似,EAS 始 终实现更高的 TTFT(对于相同的能量预算)或更高的 能耗(对于相同的 TTFT),无论模型大小、固定 GPU 频率或固定内存频率如何,同样是由于始终选择低

8

[Source page 9]

剖析 Im pact of Mobile DVFS Governors on LLM Inference Performance and Energy 效率

**图 9:GPU(左)或 CPU(右)分别在 GPU 调节器或 EAS 下以特定频率运行的时间量的 CDF。在解码阶段使用 llama.cpp 提供的 三个模型收集结果。我们设置 fMEM=3172 MHz。**

![图 9](articles/a78/images/a78-017.png)

**图 10:CPU 和 GPU 频率的运行时跟踪显示了相反的效果。**

![图 10](articles/a78/images/a78-002.png)

所有设置中的频率。由于页面限制,与将 CPU 固定在 每个可用频率相比,EAS 下的预填充延迟和能量消耗的 详细结果如附录 A 中的图 15 所示。

EAS 调速器选择过低频率的原因是预填充或解码阶段 的 CPU 利用率较低。如图 7(右图)所示,即使 GPU 固定在最高频率 848 MHz,预填充和解码阶段在固定 C PU 频率 2188 MHz 下的平均 CPU 利用率也分别为 17.5 % 和 25.7%,导致 EAS 调速器降低 CPU 频率。

要点:EAS 在 LLM 推理的解码和预填充阶段以过低的 频率运行 CPU,这会降低推理延迟和能源效率。

## 5.4 EAS 和 GPU 调控器的对抗

从第 5.1 节和第 5.3 节中,我们了解到 GPU 调速器和 E AS 在单独运行时倾向于选择过低的频率,这会导致比 最佳固定频率更高的推理延迟(对于相同的能量预算) 。这些发现反过来又提出了一个重要问题:当两个调速 器同时运行时,它们是否会相互产生相反的影响,即以 螺旋式下降的方式逐级降低 GPU 和 CPU 频率。这种行 为可能会严重降低推理性能和能源效率。我们设计对照 实验来回答这个问题。

较低的 CPU 频率会导致较低的 GPU 频率。我们首先 将CPU频率固定在不同的值,并观察GPU调节器在各种 模型解码过程中选择的GPU频率的趋势。图 9(a) 显示了 在每个固定 CPU 频率的推理过程中 GPU 处于不同频率 的时间分布。我们看到,当我们将固定 CPU 频率从 250 7 MHz 降低到 500 MHz 时,

GPU 频率的 CDF 曲线明显向左移动,这意味着 GPU 调 速器在较低频率上花费更长的时间。例如,在解码 Tiny Llama 时,当 CPU 固定在 2507 MHz 时,GPU 调速器最 常选择的频率是 351 MHz(占总时间的 41%),但当 C PU 固定在 500 MHz 时,GPU 调速器最常选择的频率会 降低到 202 MHz(占总时间的 44%)。其次,不同模型 的趋势是一致的(图9(a))。在解码 Llama-2 时,当 CPU 固定在 2507 MHz 时,GPU 调速器主要以 701 MHz (82% 的时间)运行,但当 CPU 固定在 500 MHz 时, GPU 调速器主要以 471 MHz(67.6% 的时间)运行。

较低的 GPU 频率会导致较低的 CPU 频率。相反,图 9(b) 显示降低固定 GPU 频率会导致 EAS 降低所选的 CP U 频率。如第 5.3 节所述,EAS 控制的 CPU 频率通常在 两个频率之间波动大致相等的时间,导致图中的 CDF 曲线出现两个平坦区域。例如,在 TinyLlama 中,当 G PU 固定为 762 MHz 时,EAS 大多数情况下选择 851 M Hz CPU 频率(52.2% 的时间),而当 GPU 固定为 151 MHz 时,则选择 500 MHz(52.9% 的时间)。此外,这 种关系在不同模型中是一致的(图 9(b))。

拮抗作用。我们进一步实时捕捉 LLM 推理过程中 EA S 和 GPU 调节器之间的对抗效应,并将其可视化在图 1 0 中。GPU 在开始时被固定到最高频率 848 MHz,然后 在 250 ms 后取消固定(即让默认 GPU 调节器控制 GPU 频率)。在整个实验过程中,我们让默认的 EAS 调速 器控制 CPU 频率。如图 10 所示,在 GPU 取消固定后 ,GPU 调节器立即将其频率从 848 MHz 降到 510 MHz ,分 4 个步骤在 250 到 338 ms 之间进行。在此期间,C PU频率稳定在1277 MHz。在 363 ms 时,CPU 频率从 1 277 MHz 下降到 1106 MHz,这反过来又驱动 GPU 调速 器在 399 ms 时将 GPU 频率从 510 MHz 降低到 471 MHz 。对抗效应持续存在,最终驱动 GPU 调速器在 821 毫 秒时将 GPU 频率降低至最低 151 MHz,而 CPU 调速器 在 935 毫秒时将其频率降低至最低 500 MHz。由于页面 限制,默认 GPU 调控器控制的对抗效果图解

9

[Source page 10]

Low 附录 B 中的图 16 显示了 CPU 频率最初固定然后取消固 定时的 GPU 频率。 根本原因。对抗效应的根本原因在于每个调速器独立 的频率缩放,因为它们试图满足各自的利用目标。例如 ,GPU 调控器动态调整 GPU 频率,以使 GPU 利用率与 供应商定义的目标范围保持一致(第 2.3 节中的图 1) 。对抗效应始于运行推理引擎时任一组件的低利用率。 假设 CPU 利用率较低,CPU 调控器会降低 CPU 频率以 提高 CPU 利用率。然而,较低的 CPU 频率会减慢 CPU 上运行的 OpenCL 运行时速度(第 2.2 节),延迟发出 GPU 任务,从而降低 GPU 利用率(请参阅下一段)。 作为补偿,GPU 调速器会降低 GPU 频率,进一步延长 GPU 任务执行之间的等待时间。这种长时间的延迟会降 低 CPU 利用率,促使 CPU 调速器进一步降低 CPU 频率 ,从而使循环持续下去。

为了说明降低一个组件的频率会降低另一组件的利用 率,图 7 显示了 GPU 频率固定在不同级别时的平均 CP U 利用率,以及 CPU 频率固定在不同级别时的 GPU 利 用率。结果是在 Pixel 7 上推理 TinyLlama 模型时收集的 。在解码阶段,随着 CPU 频率从 2850 MHz 降至 500 M Hz,平均 GPU 利用率从 70.9% 降至 52.9%。同样,随 着 GPU 频率从 848 MHz 降至 151 MHz,平均 CPU 利用 率从 25.7% 降至 7.9%。

要点:EAS 和 GPU 调速器可以通过级联驱动彼此选择 较低的 CPU/GPU 频率来触发“螺旋下降”。为了避免 独立作用的调控器之间的这种对抗效应,需要一个整体 节能的调控器来管理 GPU 和 CPU。

## 6 FUSE:统一的能源感知调速器

受第 5 节中所示的独立调节器的限制的启发,我们设计 了 FUSE,这是一种统一的能源感知调节器,用于优化 移动设备上 LLM 推理的能源效率。给定LLM模型,FU SE的目标是找到并配置CPU/GPU/内存以在给定能量预 算1的情况下(G1)最小化推理延迟,或(G2)在给定 推理延迟目标(即用于预填充的TTFT和用于解码的TPO T)的情况下最小化能量消耗的频率组合运行。

1We assume the energy budget is input by the user, who could specify it in absolute terms, e.g., 40% battery level drop in 4 hours, or abstract terms such as low/medium/high.

**图 11:步骤 1 中选择的 GPU 频率(实心点)。**

![图 11](articles/a78/images/a78-003.png)

设计概述。我们观察到,在移动设备上由法学硕士支 持的个人服务中,通常会在较长时间内使用相同的法学 硕士模型(例如,嵌入应用程序或操作系统中[47])。 这催生了一种简单的、基于离线分析的方法。在应用程 序或操作系统安装过程中,FUSE 可以有效地搜索预填 充和解码阶段的最佳频率配置。然后,这些配置会在运 行时应用于每个模型推理,并由来自推理框架的通知触 发,指示这些阶段的开始和结束。

为了有效的频率搜索,我们观察到给定 LLM 模型的 最佳频率配置与输入内容无关,并且主要受预填充长度 的影响。基于此,FUSE 将预填充长度分类为五个不同 的范围,并对一个采样解码长度和五个代表性预填充长 度(每个范围各一个)执行频率搜索。下面我们详细介 绍一种设置的频率搜索过程。

## 6.1 高效频率搜索

FUSE 频率搜索的设计受到第 5 节中的发现的启发,即 (1)默认的 CPU/GPU 调节器往往会级联地降低彼此的 频率,(2)在 GPU/CPU/内存频率中,GPU 频率是影 响主要基于 GPU 的 LLM 推理的推理延迟和能源效率的 主要因素。这些观察结果激发了最佳频率组合的两步搜 索过程:(1)FUSE 通过首先搜索最佳 GPU 频率,将 GPU 固定在候选频率来减轻对抗效应; (2) 它通过探索 CPU 频率来微调 CPU 频率,同时将 GPU 固定在步骤 1 中选定的 GPU 频率(最多两个)。我们将内存调控器 保留为其默认设置,因为我们在第 5.2 节中的发现表明 它可以实现接近最佳的推理延迟和能源效率。

第1步:GPU频率搜索。为了在给定能量预算(即目 标 G1)的情况下最小化推理延迟,由于固定 CPU/内存 频率,改变 GPU 频率会导致 U 形每代币能量曲线(如 图 4 所示),我们的搜索从最高 GPU 频率开始,一次 一步递减。搜索在第一个 GPU 频率处停止,该频率实 现了比能量预算更低的每令牌能量,因为以下 GPU 频 率甚至更低

10

[Source page 11]

剖析 Im pact of Mobile DVFS Governors on LLM Inference Performance and Energy 效率

**图 12:针对目标 G1,FUSE 与 Gov(默认调控器)的性能比较。每个代币的能源预算是 t 他 默认调节器下的能源消耗。**

![图 12](articles/a78/images/a78-004.png)

即使可以满足能量预算,频率也会导致更高的推理延迟 ,如图 11a 所示。 对于给定的 GPU 频率,图 8 和图 15 显示,更改 CPU 频率会导致 U 形每代币能量曲线。因此,对于 G1,在 步骤 1 中,FUSE 既采用能量在能量预算之内的第一个 GPU 频率 F,又采用能量高于能量预算的前一个 GPU 频率 F′,因为可能存在总能量在能量预算之内的 F′ 的 C PU 频率。

为了最大限度地减少给定推理延迟目标(即目标 G2 )的能耗,搜索首先找到最小能量频率,定义为在没有 延迟限制的情况下具有最低能量消耗的 GPU 频率。搜 索从最高的GPU频率开始,并在比之前的频率消耗更多 能量的GPU频率处停止,即最小能量频率,如图11b所 示。接下来,如果延迟目标高于最小能量频率处的延迟 ,例如图11b中的L1,FUSE选择最小能量频率;否则, 它选择两个连续的 GPU 频率,其延迟高于和低于延迟 目标,例如图 11b 中的 L2。

第二步:CPU频率搜索。由于默认的 CPU 调控器往 往以过低的频率运行(第 5.3 节),对于 G1,在第二步 中,FUSE 搜索最佳 CPU 频率,同时将 GPU 固定在步 骤 1 中选择的每个(最多两个)候选 GPU 频率。搜索 从最高 CPU 频率开始,并在第一个 CPU 频率处停止, 该 CPU 频率实现比能量预算更低的每令牌能量。然后 ,它输出实现最低推理延迟的 CPU/GPU 频率组合。类 似地,对于 G2,搜索从最高 CPU 频率开始,并在实现 比延迟目标更高延迟的第一个 CPU 频率处停止,并输 出实现最低每令牌能量的 CPU/GPU 频率组合。

**表 2:llama.cpp 中评估的解码器模型。**

Model #Layers Hidden size Size Device

TinyLlama [48] 22 2048 1.1B Pixel 7 DeepSeek-R1-Distill-Qwen [11] 28 1536 1.5B Pixel 7 Smallcloudai Refact-fim 32 2048 1.6B Pixel 7 StableLM-Zephyr 32 2560 2.7B Pixel 7 Microsoft Phi-2 32 2560 2.7B Pixel 7 pro Meta Llama-2 [38] 32 4096 6.7B Pixel 7 pro

## 6.2 评价结果

我们在 Android 上制作了 FUSE 原型,以 2K 行 Python 代码支持 llama.cpp [13] 框架(版本:标签 b2202)。 §3 中描述的相同平台用于评估 FUSE 的性能。我们使用默 认调节器下的能量消耗和推理延迟作为能量预算和延迟 目标。我们使用一组流行的 4 位量化 LLM 模型来评估 F USE,如表 2 所列。

数据集和基线。我们从 ShareGPT 数据集中随机抽取 200 个请求,预填充长度不超过 512 个令牌,解码长度 不超过 256 个令牌(以适应测试设备的内存大小)。我 们采样的数据集的平均提示长度和解码长度分别为 232. 4 和 70.0 个标记。 FUSE 的性能与默认调节器(表示为 Gov)的性能进行了比较。

频率搜索的有效性。我们首先评估六种设置的频率搜 索的有效性(即使用 32 个令牌进行解码并使用 {32, 64, 128, 256, 512} 令牌进行预填充)。图 12 将 FUSE 的推 理延迟与 Gov 对于目标 G1 的推理延迟进行了比较。我 们看到,在使用与 Gov 相同的每代币能量进行推理时, 通过以最佳频率组合运行 CPU 和 GPU,FUSE 将所有模 型的 TPOT 和 TTFT 平均降低了 41.0% 和 24.8%。例如 ,在使用相同的每令牌能量(FUSE 为 460.5 mJ,Gov 为 459.0 mJ)解码 DeepSeek-R1-Distill-Qwen(缩写为 D S-Qwen)时,FUSE 通过将 GPU 频率设置为 701 MHz (相比之下,FUSE 为 448.5 MHz)将 TPOT 降低了 33. 8%(从 346.8 ms 到 229.6 ms)。 Gov),CPU 频率为 1 582 MHz(相比之下,Gov 为 1134.5 MHz)。图13 对比 FUSE的推论

11

[Source page 12]

**图 13:针对目标 G2,FUSE 与 Gov(默认调控器)的每代币 能量比较。延迟目标是默认调节器下的 TTFT 或 TPOT。**

![图 13](articles/a78/images/a78-005.png)

每个代币的能量与目标 G2 的 Gov 的能量相对照。我们 观察到,当使用与 Gov 相同的 TTFT 进行预填充或使用 不高于 Gov 的 TPOT 进行解码时,FUSE 在预填充和解 码阶段的所有模型中平均分别降低了每个令牌的能量 6. 9% 和 10.3%。由于页面限制,FUSE 为目标 G2 找到的 CPU/GPU 频率如附录 C 中的图 17 所示。

真实轨迹上的性能。对于目标 G1,图 14 顶行将 FUS E 的能耗和延迟与 Gov 在服务来自 ShareGPT 的 200 个 采样推理请求时的标准化能耗和延迟进行了比较。对于 TinyLlama,在消耗相同量的总能量(Gov 为 738.1 mAh ,FUSE 为 737.8 mAh)的同时,FUSE 将平均 TTFT、T POT 和 E2E 延迟减少了 14.4%(从 10.56 秒减少到 9.04 秒)、25.4%(从 210.7 毫秒减少到 157.2 毫秒)和 22.1 %(从25.2 至 19.6 秒),分别。同样,对于 DeepSeek-R 1-Distill-Qwen,在消耗相同量的总能量(Gov 为 1164.4 mAh,FUSE 为 1104.7 mAh)的同时,FUSE 分别将 TT FT、TPOT 和 E2E 延迟减少了 16.9%、36.8% 和 28.0% 。对于较大的 2.7B StableLM 模型,在消耗相同量的总 能量的情况下,FUSE 将 TTFT、TPOT 和 E2E 延迟分别 降低了 7.0%(从 24.2 秒减少到 22.5 秒)、35.2%(从 4 92.5 秒减少到 319.2 秒)和 24.7%(从 58.5 秒减少到 44. 0 秒)。

对于 TinyLlama 的目标 G2,在以相同目标平均 TTFT (Gov 为 10.56 秒,FUSE 为 10.22 秒)进行推理时,F USE 将总能耗降低了 8.9%(从 738.1 mAh 降至 672.3 m Ah)。请注意,FUSE 的 TPOT 和 E2E 延迟结果均低于 Gov,分别低 16.8% 和 17.1%。对于 DS-Qwen 和 Stable LM 模型,在具有较低 TPOT 和 E2E 延迟的相同平均 T TFT 下进行推理时,FUSE 分别将能耗降低了 14.3%( 从 1164.4 mAh 到 997.76 mAh)和 4.2%(从 1772.3 到 1 698.6 mAh)。

搜寻成本。对于每个模型,FUSE 对目标 G1 或 G2 的 六个设置中的每一个执行基于分析的频率搜索。对于目 标 G1,它在步骤 1 和步骤 2 中的 6 个模型中,每个设 置平均仅执行 2.4 和 5.1 次推理(即每个模型总共 14.5 和 30.8 次推理),

**图 14:FUSE 的能耗和性能标准化为 ShareGPT 轨迹上目标 G 1 和 G2 的默认调节器。**

![图 14](articles/a78/images/a78-006.png)

分别比 2808 个 CPU/G-PU/内存总频率组合减少了 374 倍。乘以每次推理时间(不同模型和设置的范围从 23.4 到 104.0 秒不等),TinyLlama、StableLM 和 Llama-2 模 型的所有设置的频率搜索在 17.7、43.1 和 78.5 分钟内完 成。对于目标 G2,FUSE 在步骤 1 和步骤 2 中的每个设 置中平均进行 3.6 和 4.8 次推理(即每个模型总共 21.8 和 28.8 次推理),这是 6 个模型的平均值。在寻找最小 能量 GPU 频率时,它在步骤 1 中花费的步骤比 G1 更多 。乘以每次推理时间,模型所有设置的频率搜索分别在 19.7、48.1 和 87.7 分钟内完成。

## 7 相关工作

移动法学硕士分析和基准测试。拉斯卡里迪斯等人。 [2 1] 执行了第一个系统的设备上 LLM 性能和能效分析。 李等人。 [22] 重点关注在没有功率测量的情况下分析移 动 LLM 推理的准确性、延迟和内存占用。肖等人的基 准。 [40]涵盖了许多移动设备和观点,包括CPU调度对 LLM推理性能的影响。然而,这些工作都没有分析 DVF S 调节器对 LLM 性能和能源效率的影响。

移动法学硕士性能优化。许多工作探索了在移动设备 上优化 LLM 推理。首先,一些作品提出了适合移动设 备的 LLM 模型设计或改编。其中包括通过更小的 LLM 模型架构 [25, 44] 优化 LLM 模型的内存占用、模型权重 量化 [35] 以及跨不同任务的模型重用 [46]。另一方面, 通过设计按需加载模型权重的移动 LLM 推理框架来解 决 LLM 推理的高内存占用问题 [14,41,43,45]。最后,利 用移动设备上的特殊硬件,例如NPU,来提高LLM

12

[Source page 13]

剖析 Im pact of Mobile DVFS Governors on LLM Inference Performance and Energy 效率

推理性能[42]。然而,没有一项工作研究移动设备上 LL M 推理的能耗。 移动 DVFS 优化。之前的一些工作针对不同场景优化 了 DVFS,例如避免热节流 [20,24,34]、适应并发任务 [2 3] 和边缘计算 [28]。另一方面,DVFS 优化已针对特定 应用提出,例如 DNN 推理 [18,30,49],其中搜索最佳频 率组合。然而,之前的工作(包括[15,16,31])都没有研 究移动操作系统中DVFS调节器之间复杂的相互作用及 其对LLM推理性能和能源效率的影响。

## 8 结论

在本文中,我们首次对 LLM 推理过程中移动 CPU、GP U 和内存调节器之间的相互作用进行了深入研究。我们 的研究表明,与相同能量预算下的 CPU/GPU/内存频率 的最佳组合相比,Android 等移动操作系统中使用的三 重调速器可能会导致预填充和解码延迟延长 23% 至 40.4 %,或者在相同延迟下增加 5.0% 至 16.6% 的能耗。通 过受控实验,我们进一步揭示了根本原因:(1)单独 行动时,这些调速器倾向于选择较低的频率;(2)同 时行动时,它们可以触发CPU/GPU频率的“螺旋式下降 ”。最后,我们提出了一个统一的能源感知调节器 FUS E,它被证明可以将各种移动 LLM 模型的 LLM 推理的 TTFT 和 TPOT 平均减少 7.0%-16.9% 和 25.4%-36.8%。

## 参考

[1] AOSP。 2022.AOSP 内核 Governor_simpleinteractive.c。 https://and roid.googlesource.com/kernel/gs/+/refs/heads/android-gs-pantah-5.10-and roid13-qpr3/drivers/devfreq/google/governor_ simpleinteractive.c。最后 访问时间:2024 年 10 月 18 日。[2] AOSP。 2022.AOSP 内核 gs201-gpu.dtsi。 https://android. googlesource.com/kernel/gs/+/refs/heads/andro id-gs-pantah-5.10-android13-qpr3/arch/arm64/boot/dts/google/gs201-gpu. dtsi。最后访问时间:2024 年 10 月 18 日。[3] ARM。 2012。AMBA ® AXI 和 ACE 协议规范。 https://developer.arm.com/-/media/Arm%20 Developer% 20Community/PDF/IHI0022H_amba_axi_protocol_spec.pdf ?修订版=71bd7c57-2ed7-487b-bc3e-68c4ab56fa5f&la=en&hash= 6325 311012DDADF238C35A6C0FD734E520754F82上次访问时间为2024年 10月5日。[4] ARM。 2015.内存接口。 https://developer.arm.com/docu mentation/100095/0003/Functional-Description/Interfaces/Memory-interf ace?lang=en 上次访问时间:2024 年 10 月 5 日。[5] Sarbartha Banerje e。 2018. 智能手机调速器策略的表征以及工作负载感知调速器的制 作。博士论文。 [6] 萨巴特·班纳吉和莉兹·库里安·约翰。 2018。智能 手机调速策略的特征。在欧洲标准杆。 120–134。 [7] Tom B. Brown 、Benjamin Mann、Nick Ryder、Melanie Subbiah、Jared Kaplan、Praf ulla Dhariwal、Arvind Neelakantan、Pranav Shyam、

吉里什·萨斯特里、阿曼达·阿斯克尔、桑迪尼·阿加瓦尔、阿里尔· 赫伯特-沃斯、格雷琴·克鲁格、汤姆·赫尼汉、Rewon Child、阿迪亚·拉 梅什、丹尼尔·M·齐格勒、杰弗里·吴、克莱门斯·温特、克里斯托弗·黑 塞、马克·陈、埃里克·西格勒、马特乌斯·利特温、斯科特·格雷、本杰 明·切斯、杰克·克拉克、克里斯托弗·伯纳、山姆·麦坎迪什、亚历克·雷 德福伊利亚·苏茨克韦尔和达里奥·阿莫代。 2020 年。语言模型是少样 本学习者。 arXiv:2005.14165 [cs.CL] https://arxiv.org/abs/2005.14165 [8 ] 迈克·陈。 2012.cpufreq:新的“交互式”调节器。 https://lkml. org/lk ml/2012/2/7/483 最后访问时间:2024 年 10 月 5 日。 [9] 汤姆·康威。 2 013. 为什么我需要 AMBA 5 CHI 内存控制器? https://community.arm.c om/arm-community-blogs/b/architectures-and-processors-blog/posts/why-d o-i-need-an-amba-5-chi-memory-controller 最后访问时间:2024 年 10 月 5 日。[10] Jonathan Corbet。 2013。每个实体的负载跟踪。 https://lwn. net/Articles/531853/ [11] DeepSeek-AI。 2025. DeepSeek-R1:通过强化 学习激励法学硕士的推理能力。 arXiv:2501.12948 [cs.CL] https://arxiv. org/abs/2501.12948 [12]developer.android.com。 2015。Android 调试桥 (adb)。 https://developer.android.com/tools/adb 上次访问时间为 2024 年 10 月 5 日。 [13] Georgi Gerganov。 2024. 骆驼.cpp。 https://github.c om/ggerganov/llama.cpp。 [14] 郭立伟,崔元桥,林小竹。 2023.STI: 通过弹性管道在边缘增强 NLP 推理。在 ASPLOS 中。 ACM,791–80 3。 [15] 何学新,陈雅舒。 2018。异构处理器的截止日期感知内存调 度程序和调控器。 2018年IEEE第16届国际工业信息学会议(INDIN) 。 IEEE,239–244。 [16] Chen-Ying Hsieh、Jurn-Gyu Park、Nikil Dutt 和 Sung-Soo Lim。 2015.用于移动游戏的内存感知协作CPU-GPU DVF S调控器。 2015 年第 13 届 IEEE 实时多媒体嵌入式系统研讨会 (ESTI Media)。 IEEE,1-8。 [17]蒋晓棠,王欢,陈一六,吴子奇,王利川 ,邹斌,杨亚峰,崔宗阳,蔡宇,于天行,吕成飞,吴志华。 2020.M NN:通用高效的推理引擎。在MLSys中。 [18] Meruyert Karzhaubayev a、Aidar Amangeldi 和 Jurn-Gyu Park。 2023. 嵌入式系统上的 CNN 工 作负载表征和集成 CPU-GPU DVFS 调控器。 IEEE 嵌入式系统快报 1 5、4 (2023)、202–205。 doi:10.1109/LES.2023.3299335 [19] kernel.org 。 2015。能源意识调度。 https://www.kernel。 org/doc/html/latest/sche duler/sched-energy.html 上次访问时间:2024 年 10 月 5 日。 [20] Seyeo n Kim、Kyungmin Bin、Sangtae Ha、Kyunghan Lee 和 Song Chong。 2 021. zTT:基于学习的 DVFS,适用于移动设备,具有零热节流功能 。在 MobiSys 中。 ACM,41-53。 [21] Stefanos Laskaridis、Kleomenis Katevas、Lorenzo Minto 和 Hamed Haddadi。 2024.熔点:语言转换器 的移动评估。在移动通信公司。 [22] 李翔,路振彦,蔡东奇,马晓, 徐梦伟。 2024。移动设备上的大型语言模型:测量、分析和见解。在 EdgeFM@MobiSys 中。 ACM,1-6。 [23] 林成东,王坤,李振江,浦 宇。 2023. 工作负载感知的 DVFS,对移动设备的并发任务具有鲁棒 性。在 Mobi-Com 中。 ACM,19:1-19:16。 [24] 刘迪,杨世贵, 何振丽,赵明雄,刘伟辰。 2022. CARTAD:编译器辅助强化学习, 用于多核上的热感知任务调度和 DVFS。 IEEE 传输。计算。辅助设 计。积分。电路系统。 41, 6 (2022), 1813–1826。 [25] 刘泽春、赵长生 、Forrest N. Iandola、赖晨、田远东、Igor Fedorov、熊云阳、Ernie Ch ang、石阳阳、

13

[Source page 14]

拉古拉曼·克里希那莫提、赖良珍和维卡斯·钱德拉。 2024.Mobile LLM:针对设备上用例优化数十亿参数语言模型。在ICML中。 [26] msoon.com。 2015。季风电力监测。 https://www.msoon. com/high-volt -power-monitor 上次访问时间为 2024 年 10 月 5 日。 [27] Cedric Nugte ren。 2018.CLBlast:经过调整的 OpenCL BLAS 库。在 IWOCL 中。 5 :1–5:10。 [28] Saroj Kumar Panda,曼林,周体。 2023. 使用深度强化 学习通过 DVFS 进行节能计算卸载,用于边缘计算中的时间关键型物 联网应用。 IEEE Internet Things J. 10, 8, 4 月 15 日 (2023), 6611–6621 。 [29] Heejin Park 和 Felix 小竹林。 2022. GPUReplay:用于客户端 ML 的 50 KB GPU 堆栈。在 ASPLOS 中。 157–170。 [30] Jurn-Gyu Pa rk、Nikil Dutt 和 Sung-Soo Lim。 2017. ML-Gov:用于移动游戏的机 器学习增强型集成 CPU-GPU DVFS 调控器。第 15 届 IEEE/ACM 实时 多媒体嵌入式系统研讨会论文集。 12-21。 [31] Jurn-Gyu Park、Chen-Ying Hsieh、Nikil Dutt 和 Sung-Soo Lim。 2015 年。用于节能移动游 戏的 CPU-GPU 协同频率上限 (Co-Cap)。 UCI 嵌入式和网络物理系统 中心 TR (2015)。 [32] Pratyush Patel、Esha Choukse、Chaojie 张、Aas haka Shah、Íñigo Goiri、Saeed Maleki 和 Ricardo Bianchini。 2024.Split wise:使用相分裂的高效生成法学硕士推理。在ISCA. 118-132。 [33] 军刀. 2015. [参考][指南]Sabre 关于 CPU 调速器、I/O 调度器等的指南 ! https://xdaforums.com/t/ref-guide-sabers-guide-on-cpu-governors-i-o-sc hedulers-and-more.3048957/ 最后访问时间:2024 年 10 月 5 日。 [34] Onur Sahin、Lothar Thiele 和 Ayse K. Coskun。 2019. Maestro:热约束 下移动应用的自主 QoS 管理。 IEEE 传输。计算。辅助设计。积分。 电路系统。 38, 8 (2019), 1557–1570。 [35] Fuwen Tan、Royson Lee、 ukasz Dudziak、Shell Xu Hu、Sourav Bhattacharya、Timothy Hospedale s、Georgios Tzimiropoulos 和 Brais Martinez。 2024.MobileQuant:设 备上语言模型的移动友好量化。 arXiv:2408.13933 [cs.CL] https://arxiv. org/abs/2408.13933 [36] MLC 团队。 2023.MLC-法学硕士。 https://gith ub.com/mlc-ai/mlc-llm [37] Hugo Touvron、Thibaut Lavril、Gautier Izac ard、Xavier Martinet、Marie-Anne Lachaux、Timothée Lacroix、Baptist e Rozière、Naman Goyal、Eric Hambro、Faisal Azhar、Aurelien Rodrig uez、Armand Joulin、Edouard Grave 和 Guillaume Lample。 2023.LLa MA:开放高效的基础语言模型。 arXiv:2302.13971 [cs.CL] https://arxi v。 org/abs/2302.13971

[38] Hugo Touvron、Louis Martin、Kevin Stone、Peter Albert、Amjad Almahairi、Yasmine Babaei、Nikolay Bashlykov、Soumya Batra、Prajj wal Bhargava、Shruti Bhosale、Dan Bikel、Lukas Blecher、Cristian Can ton Ferrer、Moya Chen、Guillem Cucurull、David Esiobu、Jude Fernan des、Jeremy Fu、傅文音、布莱恩·富勒、辛西娅·高、维达努吉·戈斯瓦 米、纳曼·戈亚尔、安东尼·哈茨霍恩、萨加尔·侯赛尼、侯瑞、哈坎·伊 南、马辛·卡达斯、维克多·科克兹、马迪安·哈布萨、伊莎贝尔·克鲁曼 、阿特姆·科热涅夫、普尼特·辛格·库拉、玛丽-安妮·拉乔、蒂博·拉夫 里尔、珍雅·李、戴安娜Liskovich、Yinghai Lu、Yuning Mao、Xavier Martinet、Todor Mihaylov、Pushkar Mishra、Igor Molybog、Yixin Nie 、Andrew Poulton、Jeremy Reizenstein、Rashi Rungta、Kalyan Saladi 、Alan Schelten、Ruan Silva、Eric Michael Smith、Ranjan Subramanian 、Xiaoqing Ellen Tan、Binh Tang、Ross Taylor、Adina Williams、Jian Xiang Kuan、徐璞鑫、严正、Iliyan Zarov、张雨辰、范安吉拉、Melan ie Kambadur、Sharan Narang、Aurelien Rodriguez、Robert Stojnic、Ser gey Edunov 和 Thomas Scialom。 2023. Llama 2:开放基础和微调聊天 模型。 arXiv:2307.09288 [cs.CL] https://arxiv.org/abs/2307.09288

[39] Ashish Vaswani、Noam Shazeer、Niki Parmar、Jakob Uszkoreit、L lion Jones、Aidan N. Gomez、Lukasz Kaiser 和 Illia Polosukhin。 2017 年。您所需要的就是注意力。在 NIPS 中。 5998–6008。 [40] 肖杰, 黄千一,陈旭,田陈。 2024。移动平台上的大型语言模型性能基准测 试:彻底的评估。 arXiv:2410.03613 [cs.LG] https://arxiv.org/abs/2410.0 3613 [41] 徐大良、尹王松、金鑫、张英、魏诗云、徐孟伟和刘轩哲。 2023.LLMCad:快速且可扩展的设备上大型语言模型推理。 arXiv:230 9.04255 [cs.NI] https: //arxiv.org/abs/2309.04255 [42] 徐大良、张浩、杨 黎明、刘瑞琪、黄刚、徐孟伟和刘轩哲。 2024 年。使用 mllm-NPU 实现每秒 1000 个令牌的设备上 LLM 预填充。 arXiv:2407.05858 [cs.AI ] https://arxiv.org/abs/2407.05858 [43] 薛振良、宋一欣、米泽宇、陈乐 、夏玉斌和陈海波。 2024. PowerInfer-2:智能手机上的快速大型语言 模型推理。 arXiv:2406.06282 [cs.LG] https://arxiv.org/abs/2406。 06282 [44] 姚远,于天宇,张敖,王崇义,崔俊波,朱红基,蔡天池,李浩 宇,赵伟林,何志辉,陈千宇,周华荣,邹振声,张浩业,胡胜定, 郑志,周杰,蔡杰,韩旭,曾国阳,李大海,刘志远,孙茂松。 2024 .MiniCPM-V:手机上的 GPT-4V 级别 MLLM。 arXiv:2408.01800 [cs. CV] https://arxiv.org/abs/2408.01800 [45] 易荣杰、郭立伟、魏诗云、周 傲、王尚光和徐梦伟。 2023. EdgeMoE:基于 MoE 的大型语言模型的 快速设备上推理。 arXiv:2308.14352 [cs.LG] https://arxiv.org/abs/2308.1 4352 [46] Jinliang Yuan、Chen Yang、Dongqi Cai、Shihe Wang、Xin Y uan、Zeling Zhang、Xiang Li、Dingge Zhang、Hanzi Mei、Xianqing Ji a、Shangguang Wang 和Mengwei Xu。 2024。移动基础模型作为固件 。在移动通信公司。 ACM,279-295。 [47] 袁金良,陈阳,蔡东奇, 王世和,袁鑫,张泽岭,李翔,张丁格,梅涵子,贾显庆,王尚光, 徐孟伟。 2024。移动基础模型作为固件。在移动通信公司。 ACM,2 79–295。 [48] 张培源,曾光涛,王天铎,卢伟。 2024.TinyLlama:开 源小语言模型。 arXiv:2401.02385 [cs.CL] [49] 张紫阳、赵阳、李欢、 林昌耀和刘杰。 2024.DVFO:基于学习的 DVFS,实现节能边缘云协 作推理。 IEEE 传输。暴民。计算。 23, 10 (2024), 9042–9059。 [50]钟 银民,刘胜宇,陈俊达,胡建波,朱一波,刘玄哲,金鑫,张浩。 20 24.DistServe:分解预填充和解码以实现 Goodput 优化的大型语言模型 服务。在 OSDI 中。 193-210。

## 附录 答:额外的 EAS 州长结果

在第 5.3 节中,我们通过固定解码阶段的 GPU 和内存频 率来分析 EAS 对 LLM 推理的影响。这里我们展示了预 填充阶段的结果。 预填充。对于预填充阶段,与解码阶段类似,EAS 始 终实现更高的 TTFT(对于相同的能量预算)或能耗( 对于相同的 TTFT),无论模型大小(图 15(a))、固 定 GPU 频率(图 15(b)或固定内存频率(图 15(c) )如何,由于在所有设置中一致选择低频,

14

[Source page 15]

## 100

## 101

## 102

## (s

## )

Better

B e

t te

r

Gov-TinyLlama

Pin-TinyLlama

Gov-StableLM

Pin-StableLLM Pin-Llama-2

Gov-Llama-2

100 300 500 700 900 0

## 500

## 1000

## 1500

## 2000

## 2500

## F

## re q

## Energy (mJ)

## 0

## 5

## 10

## 15

## 20

## (s

## )

Better

B e

t te

r

Gov-848 Gov-701 Gov-471 Gov-302

Pin-848 Pin-701 Pin-471 Pin-302

500 540 580 620 0

## 500

## 1000

## 1500

## 2000

## 2500

## F

## re q

## Energy (mJ)

## 0

## 5

## 10

## 15

## 20

## 25

## (s

## )

Better

B e

t te

r

Gov-3172 Gov-2028 Gov-1014 Gov-421

Pin-3172 Pin-2028 Pin-1014 Pin-421

400 500 600 700 800 0

## 500

## 1000

## 1500

## 2000

## 2500

## Energy-per-token (mJ)

## F

## re q

剖析 Im pact of Mobile DVFS Governors on LLM Inference Performance and Energy 效率

(a) Various Models (b) Varying pinned fGPU (c) Varying pinned fMEM 图 15:与将 CPU 固定在每个可用频率 (Pin) 相比,EAS (Gov) 的预填充延迟和能量消耗。我们在(a)和(b)中设置fMEM= 3172 MHz ,在(a)和(c)中设置fGPU= 701 MHz。 (b) 和 (c) 中的结果适用于 StableLM。 Pin-Opt 标有“ ”。

如图 15 下半部分所示。例如,TinyLlama、StableLM 和 Llama-2 在 EAS 下的 TTFT 分别为 3.6、7.8 和 16.8 秒, 通过以相似的能量将 CPU 固定到最佳频率 2802、2802 和 1426 MHz 可以减少 18.9%、16.2% 和 11.2%分别是消 费。 EAS下TTFT较长的原因是EAS选择的CPU频率过低 。具体而言,三种型号的有效 CPU 频率分别为 870.7、 858.2 和 763.4 MHz。

**图 16:CPU 和 GPU 频率的运行时跟踪显示了相反的效果。**

![图 16](articles/a78/images/a78-008.png)

在§5.4中,我们通过固定和取消固定GPU频率来实时 演示EAS和GPU调节器之间的对抗效应。

为了进一步说明 EAS 和 GPU 调速器之间的对抗效应 ,我们在整个实验过程中让默认 GPU 调速器控制 GPU 频率,并在开始时将 CPU 固定到 2188 MHz,然后在 2 50 ms 时取消固定,即让默认 EAS 调速器控制 CPU 频 率。如图 16 所示,CPU 取消固定后,CPU 调速器立即 在 287 ms 内将其频率从 2188 MHz 降至 984 MHz。在 此期间,GPU频率为471 MHz。在 320 ms 时,GPU 频 率从 471 MHz 降至 400 MHz,进而驱动 CPU

调节器在 343 毫秒内将 CPU 频率从 984 MHz 降低到 85 1 MHz。这种对抗效应持续存在,最终促使 CPU 调速 器在 445 毫秒时将其频率降低至最低 500 MHz,并且 G PU 调速器在 563 毫秒时将其频率降低至最低 151 MHz 。

**图 17:针对目标 G2,FUSE 与 Gov(默认调节器)的 CPU/G PU 频率比较。延迟目标是默认调节器下的 TTFT 或 TPOT。**

![图 17](articles/a78/images/a78-009.png)

图 17 显示了与之前在图 13 中呈现的每个令牌能量结 果相对应的 CPU/GPU 频率。我们看到,在使用与 Gov 相同的 TTFT 进行推理时,FUSE 通过搜索并将 CPU/GP U 设置为最佳频率组合来降低每个令牌的能量。例如, 在使用 DeepSeek-R1-Distill-Qwen(简称 DS-Qwen)预 填充 32 个 token 时,通过设置 GPU 和 CPU

15

[Source page 16]

当频率达到 572 和 2048 MHz(与 Gov 的 663.4 和 1045. 6 MHz 相比)时,FUSE 将每个令牌的能量降低了 10.3 %(从 310.3 mJ 到 278.2 mJ),同时以相同或更低的 TT FT 进行推理(Gov 为 5.6 秒,FUSE 为 5.4 秒)。使用 DS-Qwen 解码 32 个 token 时,通过设置 GPU

当 CPU 频率达到 471 和 851 MHz(与 Gov 的 448.5 和 1 134.5 MHz 相比)时,FUSE 将每个令牌的能量降低了 7 .8%(从 459.0 到 423.3 mJ),同时以相同或更低的 TPO T(Gov 为 346.8 ms,FUSE 为 298.4 ms)进行推理。

16
