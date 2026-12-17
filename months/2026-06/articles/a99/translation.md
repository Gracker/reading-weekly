# eScope:移动应用的细粒度功耗预测机制

**作者**:Dipayan Mukherjee\*, Atul Sandur\*, Kirill Mechitov, Pratik Lahiri, Gul Agha

† 伊利诺伊大学厄巴纳-香槟分校(University of Illinois, Urbana-Champaign, USA)
‡ Embedor Technologies, USA

(\* 共同第一作者)

**arXiv**: 2405.08819v1 [cs.DC],2024 年 4 月 5 日

---

## 摘要

在移动平台上管理有限电量,对于执行长时间、资源密集型流式应用至关重要——需要根据各算子的功耗来调整其执行参数(例如,当渲染算子功耗过高时降低帧刷新率)。目前,预测应用功耗需要(1)为每个硬件组件构建设备特定的功耗模型,以及(2)分析应用代码。鉴于应用逻辑和异构硬件平台的复杂性,这种方法既复杂又容易出错。本文提出 eScope——一种直接估算应用中每个算子功耗的替代方法。eScope 将应用执行 trace 与设备级能耗进行关联分析。eScope 作为 Android 平台工具实现,使用多个合成应用和两个视频流分析应用进行评估。评估结果表明,eScope 以 97% 或更高的精度预测应用功耗,计算时间开销低于 3%。

**CCS 概念**:硬件 → 功耗估算与优化;软件及其工程 → 运行时环境;一般性参考 → 性能;估算。

**附加关键词与短语**:功耗预测、细粒度能耗管理

---

## 1 引言

电池驱动的移动设备能量有限。长时间运行、资源密集型应用以更高速率消耗能量(即功耗更大),更快耗尽电池。短电池续航是移动设备用户不满的重要来源 [46, 51]。由于视频会议和社交媒体应用(如 Snap)等长时间运行应用的执行时间不确定,无法预先知道其总能耗。但如果能降低其功耗,就能延长电池续航。

应用可以看作由一组算子组成,这些算子按某种序列调用,具体取决于应用的输入。其中一些算子消耗大量功率,另一些几乎不消耗。许多算子都有降低功耗的方法——降低流式应用的比特率 [63]、使用更简单但精度更低的机器学习模型 [50]、控制采样率或帧率等配置参数 [34, 57]、或将计算卸载到远程服务器 [10, 22, 33, 65]。但这些方法都涉及权衡:降低能耗也降低结果质量。如果能预测长时间运行应用的功耗,就可以决定如何管理这种权衡。

**目标**:预测长时间运行应用在不同阶段的功耗。注意,功耗取决于输入配置和执行平台的特性。

当前方法 [17, 22, 24, 59] 预测算子级功耗需要:分析每个硬件组件的功耗、插桩算子源代码、映射算子级软件参数。基于硬件的功耗模型通过在不同工作状态(如利用率和频率)下运行硬件组件,并使用外部功率计测量功耗来生成。细粒度功耗归因需要插桩算子级源代码来估算每个应用算子对每个硬件组件的使用量。功耗估算通过组合各硬件组件的功耗 profile 和各算子对它们的使用量来完成。

然而,现有方法面临几个挑战。构建基于硬件的功耗模型需要手动识别影响每个组件功耗的参数,随着异构组件(多核 CPU、GPU、NPU 等)日益多样化,这变得越来越困难 [21, 24, 56, 69]。细粒度模型还面临源代码插桩的额外挑战。专有应用缺乏源代码,限制了代码插桩方法的适用范围。代码插桩增加了模型复杂度,给开发者带来维护负担 [9]。算子功耗取决于软件参数以及输入视频帧的内容(例如,输入给人脸检测器的帧是否包含人脸),仅靠代码插桩无法提供足够信息。此外,算子功耗与输入特征之间可能存在复杂的非线性关系(见 §3.1)。因此,识别所有相关硬件和软件参数及其跨算子的依赖关系,使现有方法在应用和底层硬件组件多样性与复杂度增加时变得繁琐且不可行。

我们提出 eScope——一种自适应的、与资源模型无关的功耗预测方法,解决细粒度功耗预测的上述挑战。该方法不需要手动进行应用分析或底层硬件分析。eScope 还考虑了输入数据对每个算子功耗的影响。实现这些目标具有挑战性,因为没有工具可以直接测量每个算子的功耗成本,而我们不对算子代码进行插桩也不分析其硬件使用。相反,我们收集移动设备上易于获取的设备级功耗信息(即电池荷电状态 SoC),同时监控不同应用中算子执行组合的变化。利用这些信息,将一个时间间隔内的功耗归因到活跃算子。基于此数据训练一个直接将算子执行时间映射到对应功耗的预测模型,并部署到移动设备上为运行时功耗优化决策提供预测。

我们将 eScope 作为 Android 平台工具实现,支持两种不同的编程语言。在多个基准测试和两个视频流应用上跨不同硬件平台进行了实验评估。由于无法单独测量每个执行算子的功耗,使用电池放电间隔(即固定能量被消耗的时间段,如智能手机上 1% 电池 SoC 下降所需时间)来衡量模型精度。评估表明,eScope 在多个算子并发执行的场景下,能以 97% 的精度预测电池放电间隔,移动设备上的计算开销低于 3%。与之前的方法相比,对于复杂算子执行 profile,预测精度提升达 40%。本文做出以下贡献:

- 一种用于移动视频分析应用的功耗预测方法,对应用代码透明,能推断动态信息(处理变化的输入流),与设备功耗模型无关
- 对多种最先进 ML 模型的定量分析,找出最适合在设备上进行功耗预测的模型,能处理具有复杂功耗特性的应用(如算子根据输入处于不同功耗状态),且开销可忽略
- 一个完整的工具 eScope,支持两种编程语言的移动应用:(1) SALSA [6]——支持 actor 抽象和代码迁移,(2) Kotlin [5]——流行的移动开发语言

---

## 2 相关工作

鉴于手机功耗管理的重要性,建模各种应用的功耗和预测手机电池续航一直受到广泛关注。本节将相关工作按移动手机功耗的测量、建模和归因技术进行分类。

### 功耗测量方法

移动设备功耗可以通过外部功率计 [4, 60] 轻松测量,如近期工作 [13, 17, 29, 47] 所示,或使用专用硬件如 Sesame [25] 中使用的基于 OCV 的燃料计芯片。使用功率计或专用硬件来建模应用功耗仅限于实验室环境,不适合广泛采用。

自动化测量方案使用设备上的剩余电池容量 SoC 或电池电压读数(如 V-edge [62])来测量功耗。V-edge 通过映射瞬时电池动态与电池电量来建模功耗,但需要根据电池老化和磨损频繁校准。我们使用电池 SoC 来测量功耗 [56, 61],可在实验室外进行建模,避免了上述方法的局限性。

### 功耗建模

基于资源的功耗建模利用各硬件组件(CPU、网络等)的利用率生成映射到功耗成本的模型。PowerTutor [68] 通过将不同硬件功耗状态映射到 SoC 来建模功耗;DevScope [38]、AppScope [66] 和 MARVEL [19] 隔离共享硬件资源的用量。这些基于资源利用率的模型提供粗粒度模型。然而,粗粒度应用级模型无法捕获软件参数(如帧率和输入分辨率)和输入内容对功耗的影响。

近期工作 [16, 17, 47] 采用了混合方法,在基于资源的功耗模型之外加入基于应用的数据,以解决资源模型的局限性。RECON [17] 在资源利用率模型基础上加入应用组件数据;eProf [47] 追踪系统调用来建模尾功率。混合模型提供细粒度的算子级功耗信息,但需要硬件参数和软件参数来捕获算子基于输入数据的动态功耗状态。例如,人脸识别算子的功耗会因输入帧中是否存在人脸而增加。然而,随着硬件组件种类增多(多核 CPU、GPU、内存、网络、NPU 等),为每个硬件找到相关特征需要大量时间和精力。eScope 使用算子执行时间等替代特征(以高精度 profile 获得)来区分算子处理不同类型输入数据时产生的多种功耗状态。

应用级软件参数(如帧率、图像分辨率、深度学习模型权重精度)已被用于构建算子级功耗模型 [16, 17]。这些方法需要开发者手动识别模型参数,在大型视频分析代码库中探索大量指数级参数空间具有挑战性 [37, 54]。这些模型依赖于帧率、分辨率等软件参数。我们的工作解决了输入视频帧内容对功耗的影响,不依赖大空间软件参数。

### 功耗归因

现代 SDK 工具(如 Android 的 BatteryStats 和 BatteryHistorian [11]、iOS 的 Instruments [12])使用基于资源的模型来估算执行期间的能耗。这些工具提供粗粒度信息,不适合细粒度算子级功耗建模。近期工作 [16, 59] 提出针对特定工作负载(如 CNN 或神经网络)使用特定资源模型(如 GPU 和 TPU)开发细粒度功耗模型。但这些方法需要为每次新硬件迭代重新建模。我们通过采用资源无关模型克服了重新建模的局限性。

当前细粒度功耗预测依赖于构建硬件资源模型和程序插桩 [22]。插桩面临挑战——增加的代码复杂度给开发者带来负担并增加维护成本 [9]。静态分析可以实现自动插桩 [27],但这些方法仍需动态分析来量化循环操作,而动态分析依赖资源特定模型 [23, 49]。我们在 §4 中详细分析了插桩和硬件模型的局限性。eScope 不使用代码注解或任何资源特定建模,避免了这些局限。

---

## 3 动机场景

移动视频分析应用——如视频会议、增强现实游戏(如 Pokémon Go)、社交媒体面部滤镜(如 Snap)——是广泛使用的长时间运行、资源密集型应用。这些应用包含计算密集型算子,如人脸检测器、面部表情分类器(如图 1 所示)。算子功耗取决于多种因素:应用的软件参数(帧率和输入分辨率)、输入视频帧内容(如输入给人脸检测器的帧是否包含人脸)、执行硬件平台以及电池当前状态。

为了准确预测这些应用的功耗,需要准确理解执行应用的细粒度(算子级)功耗。现有算子级功耗预测技术在应用和底层硬件组件的多样性与复杂度增加时面临挑战。

### 3.1 挑战

现有功耗预测技术依赖基于计算资源利用率的算子级功耗建模。随着硬件进步,开发分析功耗模型越来越具挑战性。简单的基于利用率的线性模型不适用于多种资源——如多核 CPU(无法捕获 CPU 空闲功耗的影响 [69])、GPU(功耗取决于显存带宽、着色器核心频率等额外因素 [15, 39])。已有工作强调了为每个新硬件组件构建复杂分析功耗模型的困难 [16, 24, 52, 56, 69]。此外,同一应用在不同移动设备上运行时功耗差异很大。为展示这种硬件依赖性,我们在两台不同手机上运行基于 ML Kit [28] 的人脸检测应用:Pixel 5(芯片:Snapdragon 765G)和 Moto G5(芯片:Snapdragon 430)。尽管输入相同,两台手机的功耗和能耗差异很大(分别为 4.1W 和 5.3W),如图 2 所示。每个算子的功耗对其运行的硬件设备和处理的输入视频内容特性高度敏感。

**输入依赖的功耗**。为量化功耗对输入帧内容的依赖性,我们改变运行在 Pixel 5 上的人脸识别应用(图 1)的输入。该应用包含两个算子:人脸边界框检测器和面部表情分类器。如果第一个算子在帧中检测到人脸,则发送给分类器;否则丢弃。两种输入视频流(有面部和无面部)的功耗在不同帧采样率下表现出显著差异(13% 到 92%)(图 3)。这种差异可归因于应用的条件逻辑——有面部的帧额外执行资源密集型分类器。还观察到帧率增加会增加功耗,表明帧率是影响功耗的重要因素。

更细粒度的算子定义(即为人脸检测器和分类器设置不同算子)可以通过将每个算子映射到单一功耗来消除输入依赖。但 eScope 无法控制算子的粒度。粗粒度算子导致每帧顺序执行,而细粒度算子可能产生显著的控制/调度开销。因此,算子设计基于业务逻辑和性能考量。此外,第三方库开发者通常在算子内部为终端用户应用定义条件逻辑(如视频聊天中的用户头像)。关于算子功耗输入依赖性的观察已被近期工作 [54] 证实。需要一种考虑算子功耗成本输入依赖性的预测机制。

---

## 4 系统模型与问题定义

本节描述系统模型和假设,并定义功耗预测问题。

### 应用模型

应用表示为有向无环图(DAG)。DAG 的顶点表示映射到特定应用功能(如人脸检测器)的流操作,边表示算子间的数据流依赖。调度在算子级别进行,可以从底层调度器追踪算子执行,无需代码级修改。

### 设备模型

考虑电池驱动的移动设备,通常暴露电池状态 API 用于估算荷电状态(SoC)——以总容量的百分比衡量剩余电量。SoC 帮助衡量执行应用所消耗的设备级能耗。设备操作系统暴露查询 SoC 的 API,使用称为电池燃料计 [35] 的硬件组件。燃料计的估算误差在 2% 以内 [7]。

客户端可以注册电池状态 API,当 SoC 估算值发生变化时通知监听者。获得的估算值通过以下公式 [68] 转换为能耗:

$$P \times (t_1 - t_2) = E \times (SoC(V_1) - SoC(V_2)) \quad (1)$$

其中 $P$ 是时间段 $[t_1, t_2]$ 内的平均功耗,$E$ 是额定电池容量,$SoC(V_i)$ 是电压 $V_i$ 处的电池荷电状态($i$ 为 1 或 2)。某 SoC 水平下的电池持续时间与平均设备功耗成反比。大多数移动设备 SoC 变化的最低粒度为 1%。

我们使用 SoC 估算值,因为它提供了一种易于获取(无需功率计)、跨平台(使用手机内置电池传感器)的移动设备功耗测量方案 [56]。但这些估算值可能噪声很大,且电池特性会因温度和老化而变化 [41, 66, 68]。§5.3 讨论了用于提取算子功耗估算相对差异的预处理步骤。

### 功耗消费模型

算子根据编程的应用逻辑执行计算和/或通信任务。这些任务导致被调度的算子消耗功率。SoC 测量值与该电池放电间隔内调度的算子相关联。为验证这一点,我们运行了一个实验:算子随时间向远程服务器上传不同大小的视频数据,并记录此期间的 SoC 变化。根据网络接口功耗模型 [22, 58, 68],预期功耗随上传数据量增加而增加。执行异步发送/接收操作的算子导致能耗,可通过该时间段内 SoC 的变化来衡量。基于其他资源(如 CPU [22, 68]、内存 [35, 64])使用量的功耗模型也表明,算子的资源使用量与其执行功耗成本相对应。资源使用产生负载,影响观测到的电池输出电压,并反映在 SoC 测量值中。

算子还可能表现出复杂的功耗特性——根据视频输入处于多种功耗状态。例如,人脸识别应用中的算子可以预处理视频帧(产生 CPU/内存开销),并根据预处理输出要么上传帧进行人脸数据库匹配(在移动设备上产生网络开销)要么丢弃(不消耗额外能量)[17, 58]。图 3 也表明帧率等输入参数会影响算子功耗。功耗消费模型考虑了同一算子根据输入数据存在于不同功耗状态的情况。

### 问题定义

考虑一组在电池放电间隔(battery discharge interval,即因移动设备上执行应用导致固定能量被消耗的时间段,如智能手机上 1% 电池 SoC 下降)内在移动设备上调度的应用算子。当算子被调度运行时,它被视为活跃状态直到在当前调度间隔中完成执行。执行段(execution segment)是活跃算子组合保持不变的时间段。因此,执行段是不重叠的。

段的序列表示为 $SS_i = \{s_{ij} | j \in \{1, ..., NS_i\}, s_{ij} \subseteq V_o\}$,其中 $s_{ij}$ 包含第 $i$ 个放电间隔中第 $j$ 个段的活跃算子集合,$NS_i$ 是第 $i$ 个放电间隔的段总数,$V_o$ 是应用算子集合。$E_{ij}$ 是段 $s_{ij}$ 在执行时间 $t_{ij}$ 内的实际(即真实值)能耗。定义从段到能耗成本的映射 $EMap: SS_i \times \mathbb{R}_{\geq 0} \to \mathbb{R}_{\geq 0}$,$EMap(s_{ij}, t_{ij}) = ecost_{ij}$,其中 $ecost_{ij}$ 是段 $s_{ij}$ 执行 $t_{ij}$ 时长的能耗。假设每个放电间隔对应 1% 电池 SoC 下降,因此 $i \in [1, 100]$。能耗预测问题是找到 $EMap$,使每个放电间隔 $i$ 中段的实际能耗与估算能耗的均方误差最小:

$$\text{Mean-squared error} = \frac{1}{NS_i} \sum_{j=1}^{N_i^S} (E_{ij} - EMap(s_{ij}, t_{ij}))^2 \quad (2)$$

目标是使用粗粒度的设备级能耗值并将其归因到细粒度的应用算子。

### 挑战

现有工作 [22, 58, 68] 通过外部功率计 [35] 分析硬件资源来构建基于资源利用率的功耗模型 [68]。算子被插桩以监控资源使用,功耗模型用于确定其能耗。然而,这种功耗监控技术有几个缺点:依赖外部功率计,不切实际;源代码插桩给应用开发者带来负担,增加代码复杂度和维护成本 [9];资源功耗模型预测误差高 [45],需要为新硬件组件重建 [39, 53, 69]。算子功耗取决于输入内容和帧率、分辨率等软件参数。近期工作 [17, 59] 将软件参数纳入功耗模型,但通常是简单的线性模型或与特定平台紧密集成(如 NVIDIA GPU 工具链),无法捕获同一算子根据输入帧内容处于多种功耗状态的影响。

为克服上述缺点,我们提出以下解决方案目标:(i) 经验性和资源模型无关——不需要为每个硬件或应用组件手动构建分析功耗模型;(ii) 易于采用/零成本——不需要修改应用代码;(iii) 动态——支持根据输入帧内容变化的复杂运行时资源使用行为;(iv) 轻量——移动设备上的资源开销最小。

功耗预测问题的一个重大挑战是:移动设备不提供直接测量每个算子功耗的机制。电池 SoC 易于在设备上查询,但噪声大且粒度粗。此外,由于无法访问应用代码,每个算子的行为及其能耗和功耗使用是隐藏的,使得将粗粒度电池 SoC 归因到执行算子具有挑战性。

---

## 5 提出的方法

我们的方法利用操作系统暴露的电池状态 API 来估算剩余电池电量(SoC)占总量的百分比。插桩系统运行时调度器以监控移动设备上活跃应用算子的执行时长。观察到活跃算子的组合随每个电池 SoC 水平而变化,取决于流式应用的输入(例如,过滤器后的下游算子在帧被过滤掉时不会执行)。此外,放电间隔中算子的执行时长也会变化。利用这些洞察来训练活跃算子在每次放电间隔中功耗成本的预测模型。

### 5.1 执行段

通过追踪应用中算子的调度和完成来获取执行段。插桩底层运行时调度器,将算子详情(如类型——过滤器、特征提取器——以及每种类型的实例数)存储在映射表中,同时避免修改应用。运行时暴露一个可被轮询的 API 用于查询段信息。连续轮询之间的时间间隔可配置,称为轮询间隔。过大的间隔会增加运行时存储的段数据内存大小,过小的间隔会增加轮询开销。实验中发现 1 秒轮询间隔效果良好。

### 5.2 功耗归因

eScope 功耗预测器将算子直接映射到其功耗成本(无需分析模型)。在公式 2 中,我们定义了估算每次放电间隔内算子功耗成本的最小化目标。每个放电间隔被分解为执行段序列,从而提供一个训练数据点。图 4 展示了执行段如何与电池放电间隔对齐。

第 $i$ 次放电间隔中的执行段序列 $SS_i$ 包含执行中的活跃算子(活跃段)或无活跃算子的设备空闲时段(空闲段)。活跃段和空闲段的出现取决于输入视频流的性质和底层运行时的调度行为。如图 4 所示,一个活跃段可能包含一个或多个并发执行的活跃算子。第 $j$ 个段 $s_{ij} \in SS_i$ 表示为 $s_{ij} = \{o_k | k \in [1, M], o_k \text{ 是段 } s_{ij} \text{ 中的活跃算子}\}$。若 $s_{ij} = \{\}$ 则为空闲段。

根据公式 1,若将 SoC 固定为 1%,则放电间隔的长度与该时间段内的预期功耗成反比。用 $E_{1\%}$ 表示放电间隔中消耗的固定能量。第 $i$ 次放电间隔内的能耗如下:

$$E_{1\%} = \sum_{j=1}^{NS_i} EMap(s_{ij}, t_{ij})$$

$$= \sum_{j \in [1,NS_i]: s_{ij} \neq \{\}} EMap(s_{ij}, t_{ij}) + \sum_{j \in [1,NS_i]: s_{ij} = \{\}} EMap(s_{ij}, t_{ij})$$

$$= \sum_{j \in [1,NS_i]: s_{ij} \neq \{\}} p(s_{ij}) \cdot t_{ij} + p_{idle} \cdot (T_i^{1\%} - \sum_{j \in [1,NS_i]: s_{ij} \neq \{\}} t_{ij}) \quad (3)$$

其中 $p(s_{ij})$ 是第 $i$ 次放电间隔中第 $j$ 个段执行的功耗,$p_{idle}$ 是移动设备上的恒定空闲功耗,$T_i^{1\%}$ 是第 $i$ 次放电间隔的持续时间。

重排公式 3,得到:

$$T_i^{1\%} = \frac{E_{1\%}}{p_{idle}} + \frac{\sum_{j \in [1,NS_i]: s_{ij} \neq \{\}} (p_{idle} - p(s_{ij}^i)) \cdot t_{ij}^i}{p_{idle}} \quad (4)$$

根据公式 4,若 $p(s_{ij}) > p_{idle}$,则放电间隔中观测到算子的段越多,该间隔中的总段数越少。给定电池 SoC 的 trace 和应用 trace,可以获得第 $i$ 次放电间隔的 $T_i^{1\%}$ 值、段序列 $SS_i$ 中的活跃段及其持续时间以及每个段中的算子。这使我们能够估算公式 4 的参数。注意,对于放置目的,估算这些参数即可——对于给定段 $s_{ij}$,计算系数 $\frac{p_{idle} - p(s_i^j)}{p_{idle}}$。该系数的绝对值称为对应段的相对功率。

### 5.3 功耗预测模型

在 §3.1 中观察到,功耗对输入流内容敏感。算子可因输入变化而具有多种功耗状态。我们提出使用每个算子在放电间隔内的执行时间作为预测模型的输入特征。执行时间捕获了:

- 计算密集型算子因输入视频内容变化导致的处理器利用率变化
- 软件参数(帧率、ML 算子中使用高精度 vs 低精度 DNN 模型、帧分辨率等)的影响

依赖高质量训练数据集(即覆盖广泛执行条件、包含不同输入内容和帧率等参数变化的数据)来训练预测模型。为处理不同目标硬件上算子功耗的变化,每台移动设备独立训练。评估中将展示设备特定模型能为视频分析应用提供高精度功耗预测。

线性模型在使用硬件或软件参数预测算子功耗成本方面很流行 [17, 59, 68]。在 §5.2 中观察到,线性功耗模型最适合处理固定输入流、运行在单一功耗状态的算子。对于变化输入,需要复杂的非线性函数来映射算子功耗成本与执行时间。为展示这一点,使用移动视频会议应用(图 9)进行了实验——该应用在视频通话中支持背景 subtract 和模糊操作。以不同帧分辨率生成输入流,同时通过仅部分帧包含面部来改变内容,从而仅在包含面部的帧中触发背景 subtract 算子内的分割执行。

关注以下目标场景:电池 SoC 高时使用较高采样率,SoC 低时使用较低采样率,以在能耗约束下最大化用户体验质量。由于输入特征空间可能很大,开发者可以提供针对该目标场景的代表性训练输入集。图 5 绘制了视频会议应用的训练数据集,基于公式 4 中的功耗预测模型的自变量和因变量。电池放电间隔变化范围很大(100-200 秒),与算子执行持续时间的相关系数为 -0.7。§7 将研究复杂预测模型(如支持向量回归 [26]),它们在处理非线性数据方面显著优于线性回归器。背景 subtract 算子可存在于多种功耗状态——仅在输入帧包含面部时执行分割步骤。因此,eScope 需要根据应用的目标用例处理复杂训练数据。

在讨论 eScope 考虑的不同预测模型之前,先介绍清理训练数据和减少噪声/测量误差的预处理步骤。

**预处理**:从移动设备收集的功耗测量值噪声很大,可能影响预测模型精度。噪声来源有多种:(1) 对于相同的固定计算负载,多次样本间的放电间隔长度可能差异很大。然而,在高负载下差异较小,使得隔离更有趣的计算密集型算子成本更容易。(2) 在高计算负载下,算子在一个段中被调度但在下一个段中才获得 CPU 周期,或者轮询运行时 API 查询段的线程可能未被调度,增加段数据的内存开销并可能丢失算子信息。

执行以下预处理步骤来减轻测量噪声影响:(1) 计算放电间隔中的预期轮询次数,丢弃实际与预期轮询次数差异超过阈值(如 10%)的间隔。(2) 为处理高方差的放电间隔,对段持续时间进行分桶,将每个放电间隔映射到对应的桶持续时间。超出桶持续时间两个标准差的放电间隔被过滤掉。最后,在报告训练模型的精度之前,检查残差图和 Cook 距离 [42] 以丢弃异常样本。

**训练和预测**:预处理后,每个放电间隔有了段级活跃 actor 集合数据。这些数据从移动设备上传到远程 eScope 服务器,用于训练一组预测模型。eScope 在后台持续收集活跃 actor 和放电间隔数据,改进功耗模型并在模型参数因动态资源条件或应用更新而变化时重新部署。

公式 4 表明,线性回归器足以建模活跃 actor 在固定功耗状态下执行的功耗行为。但一些真实应用——如网页浏览器 [17] 和实时人脸检测器(§7)——表现出更复杂的行为。基于 ML Kit 库 [28] 的人脸检测器的 profiling 结果表明,存在取决于组件执行时长的多种功耗状态。能捕获段功耗成本与其执行持续时间之间非线性依赖关系的训练模型,对于展现多种功耗状态的复杂组件能提供更好的精度。我们分析了多种 ML 模型在移动设备上进行功耗预测的精度和资源开销:

- **线性回归**:基于公式 4,线性回归器可以建模在固定功耗状态下执行的活跃 actor 的功耗行为。
- **广义加性模型(GAM)** [44]:比线性模型更灵活,通过链接函数连接预测变量的函数与因变量。但需要手动选择特征并为这些特征选择最优平滑参数。
- **支持向量回归(SVR)** [26]:当特征空间维度远大于训练观测数时有用,适合处理线性函数在高维特征空间中的局限性。
- **基于树的回归器**:被视为黑盒技术,难以解释。随机森林(RFR)[14] 和梯度提升回归器(GBR)[31] 是集成学习方法,容易训练且能很好地捕获数据中的复杂性。与 RFR 不同,GBR 是一种 boosting 技术,调优得当可以优于 RFR,但数据有噪声时容易过拟合。
- **神经网络(NN)**:非常灵活,能从复杂输入数据中学习重要特征。虽然训练困难且需要更大量数据,但计算成本可能低于 RFR 等技术。

使用嵌套交叉验证(Nested CV)[18] 评估每个预测模型。训练后的最佳模型部署回移动设备,用于运行时功耗预测。eScope 在预测精度和移动设备开销之间选择最佳模型。

---

## 6 实现

eScope 由两个组件组成(图 6):(1) 运行在移动设备上的客户端;(2) 远程机器上的服务器。客户端定期查询语言运行时调度器中实现的 `GetActiveOperators` API,返回上一个轮询间隔内段中的活跃算子。`GetBatteryStatus` API 提供电池 SoC 信息。预测模型在服务器上使用设备训练阶段收集的日志进行训练。识别出的最佳模型用于应用算子级预测。

eScope 在两种语言运行时中实现:SALSA [6] 和 Kotlin [5]。选择这两种语言是因为 SALSA 提供 actor 抽象来实现算子并支持代码迁移,而 Kotlin 是流行的主流编程语言,对 Android 开发有强力支持。选择 Android [2] 平台是因为其可编程性强且支持多种工具。

**SALSA** 可轻松移植到 Android,因为它编译为 Java 字节码。利用先前研究 [36] 来建模 SALSA actor 在 Android 上交互的架构(图 7a)。`AndroidTheaterService` 和 `AndroidProxy` 服务支持 SALSA actor 与 Android 驱动的托管、迁移和通信。

**Kotlin 协程** 是可挂起的计算,允许代码并发运行而不绑定到线程,概念上类似于轻量级线程。协程用于实现视频分析算子。修改底层语言运行时来实现 eScope,使其能提取协程和调用算子的信息。将协程信息(如运行时状态和活跃/非活跃状态)添加到以唯一 `coroutineID` 为键的字典中,以消除同一协程多次调用的歧义。eScope 使用暴露的 API 查询算子信息,用于训练和推断功耗成本。

eScope Android 应用有多个阶段(图 8):
1. 启动语言运行时调度器运行算子,定期轮询段和电池 SoC [3]
2. 数据加上时间戳添加到日志文件,训练阶段后上传到服务器
3. 应用从服务器下载训练好的模型,用于设备上的功耗预测

预测模型使用 scikit-learn [48] Python 模块实现,神经网络使用 Keras [30] + TensorFlow [8]。实现了嵌套 CV [18] 和网格搜索 [40] 超参数调优进行比较。最佳模型导出为 PMML 文件供客户端使用。

---

## 7 评估

本节评估 eScope 在广泛的应用和执行 profile 下的功耗监控效果。

### 7.1 实验设置

**设备**:
1. Samsung Galaxy Nexus (GT-I9250):Android 4.1.2,双核 ARMv7 CPU,710.8 MB RAM,锂离子电池 1750mAh。可拆卸电池便于直接连接电源获取工作负载的功耗真实值。
2. Samsung Galaxy S6 (SM-G920T):Android 7.0,八核(Cortex-A57 和 Cortex-A53)CPU,3 GB RAM,锂离子电池 2550mAh。
3. Google Pixel 5:Android 12.0,Qualcomm Snapdragon 765G,八核 CPU(1×2.4GHz Kryo 475 Prime + 1×2.2GHz Kryo 475 Gold + 6×1.8GHz Kryo 475 Silver),8 GB RAM,锂离子电池 4080mAh,Adreno 620 GPU。

Pixel 5 用于真实世界应用。电源使用 Topward 6306D 双跟踪直流电源 [1]。eScope 服务器为 16 核机器,配备 2.7GHz Intel Xeon CPU ES-2680 处理器,6 GB RAM,运行 CentOS Linux 7.4.1708。

**工作负载**:基于 [58] 中的基准在 SALSA 中实现多种工作负载,使用不同移动设备,涵盖计算、网络、内存和 I/O。使用这些工作负载实现各种执行 profile,并用模拟器实验复杂 profile 中不同执行配置下处于不同功耗状态的算子。

真实世界应用评估了两个应用:(1) 基于 ML Kit 的人脸识别应用 [32,(2) 视频会议应用(图 9)。人脸识别器识别人脸并检测面部表情(如微笑或皱眉)。ML Kit 人脸检测应用从相机 API 提取视频帧,配置为应用内设定的分辨率。然后人脸检测器(来自 ML Kit 库)识别帧中人脸周围的边界框(如果存在人脸),再发送给面部表情分类器。

视频会议应用检测人脸,识别背景的分割掩码,然后移除背景。此功能在视频会议应用中已广泛普及,允许用户移除/更换背景。利用第一个应用的人脸检测库。人脸检测后,对帧执行分割模块,提供背景掩码应用于选定帧,从而移除背景并叠加不同的背景图像。所有执行段的轮询间隔设为 1 秒。

### 7.2 eScope 在移动设备上的可行性

eScope 的训练和预测与移动设备上的其他工作负载并行运行。因此,最小化监控资源开销是关键设计目标。通过研究功耗和 CPU 利用率开销来评估 eScope 在移动设备上部署的可行性。

eScope 客户端在移动设备上的开销与图 8 所示的每个阶段相关。

**数据收集阶段**:周期性采样训练数据产生平均 225mW 的附加功耗,而移动设备的平均空闲功耗为 717mW。可以通过增大轮询间隔来降低收集成本。

**数据上传阶段**:发送日志文件(平均 802.1KB)对能耗的影响可忽略(约 17.94J),约等于某些网页加载一次的能耗 [17]。

**预测阶段**:识别并训练最佳模型后,部署到移动设备上并定期对采样的执行 profile 进行预测。

**CPU 利用率开销**:比较不同预测模型的 CPU 利用率开销,因为它们是计算密集型的。使用固定的 NQueens 工作负载来分析每个预测模型的开销(图 10)。线性模型和 GAM 开销最低,归功于确定模型系数后的简单算术运算。其次是 SVR 和 NN,产生中等开销。最后,RFR 和 GBR 使用回归树作为基础学习器。更多树使预测更稳定,但计算成本显著更高(如图 10 所示)。

**功耗开销**:线性模型和 GAM 产生可忽略的功耗开销。NN 比 SVR 更昂贵,但即使是 NN 的附加功耗也仅为 72.5mW,远低于(约 30%)数据收集的功耗开销。缓存之前观测到的数据样本的功耗预测等优化可以进一步降低开销。

观察到 eScope 的开销与移动设备的空闲功耗相比较低。由于 RFR 和 GBR 模型的高开销使其不适合部署,予以排除。

### 7.3 功耗测量精度

依赖电池 SoC 估算值来测量移动设备上的功耗(§4),测量误差低于 1% [67],直接影响功耗预测。

为验证电池 SoC 的精度,实现了一个通过改变屏幕亮度(DispApp)提供固定工作负载的应用。将电池 SoC 测量值与电源监控器的真实值对比,观测到测量误差为 0.59%,与先前工作 [67] 的观察一致。

### 7.4 eScope 精度

在不同执行 profile 下评估 eScope 的功耗预测高置信度。

#### 7.4.1 固定工作负载

移动应用中的周期性任务很常见,如手动动画、网络数据上传等。为评估此类任务,实现了具有固定周期和持续时间的固定工作负载 profile。表 1 显示了算子的相对功率以及各种估算模型(线性、SVR 和 NN)的精度。精度使用 8 折嵌套 CV 的平均 RMSE。线性模型和 SVR 在基于算子执行 profile 估算放电间隔长度方面表现很好。两者精度相当,SVR 略好(约 2.1%)。图 11 显示线性模型可以准确预测执行固定工作负载时的电池下降间隔。因此,对于固定工作负载,由于算子在固定功耗状态下执行,线性模型因其低资源开销和高精度而更受青睐。

NN 在这些工作负载上表现不佳。训练 NN 困难,原因是超参数搜索空间大且训练数据不足导致精度差。通过合并五次电池放电运行的数据验证了训练数据规模的影响——随数据量增加精度有所改善。排除了 GAM,因为它们需要每个应用手动调参,大大增加了不同应用间的精度差异,降低了可扩展性。

**表 1:固定负载基准测试结果**。†使用线性模型。‡电池放电间隔预测精度。

| 主要负载资源 | 描述 | 线性 RMSE | SVR RMSE | NN RMSE | 预测功率† (精度‡) |
|---|---|---|---|---|---|
| 计算 | NQ:在 N×N 棋盘上放置 N 个皇后 | 15.56 | 13.76 | 102.8 | 3.2W (97%) |
| 计算 | Trap:梯形法计算曲线下面积 | 14.85 | 16.82 | 55.56 | 1.4W (98.6%) |
| 计算 | Nums:并发算术运算 | 17.65 | 16.82 | 57.93 | 1.7W (98.1%) |
| 内存 | Fib:计算斐波那契数列 | 11.9 | 11.63 | 88.52 | 1.8W (98.6%) |
| 计算+I/O | Sort:文件内容外部排序 | 4.32 | 5.63 | 71.99 | 4.4W (98.8%) |
| 计算+I/O | Image:读取图像并提取 Haar-like 特征 [43] | 9.92 | 9.94 | 70.03 | 0.9W (99.4%) |
| 计算+I/O | NQ+Sort:并发运行 NQ 和 Sort | 12.35 | 9.5 | 50.69 | NQ:2.7W, Sort:4.0W (97.3%) |
| 网络+I/O | Scp:从移动设备复制文件到服务器 | 12.32 | 12.3 | 122.86 | 0.52W (99.5%) |
| 计算+内存 | NQ+Fib:并发运行 NQ 和 Fib | 13.87 | 16.58 | 90.38 | NQ:3.5W, Fib:2.5W (97.3%) |
| 计算+网络+I/O | NQ+Scp:并发运行 NQ 和 Scp | 11.2 | 10.72 | 85.63 | NQ:2.8W, Scp:0.9W (98.6%) |

#### 7.4.2 可变工作负载

移动应用还包含持续时间/周期不固定的任务,如运行时间取决于用户输入的交互式任务。为建模此类应用并评估工作负载变化对电池 SoC 测量的影响,在放电间隔间运行不同持续时间的可变计算和网络密集型工作负载。

**计算**:实现了一个计算密集型算子,创建 6 个算子实例生成随机数并执行算术运算,调度为在放电间隔间交替 120 秒和 10 秒。eScope 预测算子功率为 0.84W ± 0.05W(95% 置信度)。

**网络**:实现了网络密集型 `Upload` 算子,使用 WiFi(上传带宽 115Mbps)每秒上传 11.29MB 数据。数据保持在内存中以消除 I/O 成本(与 `scp` 不同)。此应用在放电间隔间交替 120 秒和 10 秒。eScope 预测算子功率为 0.91W ± 0.1W(95% 置信度)。

#### 7.4.3 真实世界应用

评估了两个真实世界应用——人脸识别器 [32] 和视频会议应用(图 9),使用多种输入和配置。通过在 144p 到 1080p 之间扫描分辨率值和应用中的采样率来配置视频帧的分辨率和帧率。这提供了帧率和分辨率如何影响功耗的洞察。先前工作 [37] 观察到帧率和分辨率显著影响视频分析应用的能耗。

为研究算子功耗的输入依赖性,按以下方式改变输入帧内容。首先输入无人脸的图像——将摄像头对准空白背景(模拟用户离开手机)。然后输入有面部的图像——将摄像头对准包含人脸(占屏幕面积 50%)的屏幕。观察到叠加背景图像与视频会议应用中其他算子相比功耗可忽略,因此在分析中未考虑。

**人脸识别器**:线性回归模型的电池放电间隔持续时间预测 RMSE 为 17.6 ± 11.24 秒,对应 0.24W(3%)的功率预测误差。SVR 模型的 RMSE 为 14.3 ± 9 秒(0.12W(1.5%)功率预测误差)。尽管开销更高,由于 SVR 模型的精度高于线性模型(图 12),部署 SVR 模型在移动设备上进行推理。

**视频会议应用**:线性回归模型的 RMSE 为 26.37 ± 12.9 秒(0.23W(3.4%)功率预测误差),SVR 的 RMSE 为 24.7 ± 16.5(0.25W(3.6%)功率预测误差)。两个模型之间的精度差异不显著。因此 eScope 为此应用选择线性模型进行推理(图 13)。

eScope 使用启发式选择训练模型——如果 SVR 在放电间隔预测精度上比线性模型高出 >15%,则选择 SVR(尽管开销更高)。观察到可以通过在训练阶段收集更多执行日志来提高精度。因此,更强大的模型(如 SVR)可以增强复杂真实世界应用的功耗预测精度。

基于不同模型的精度和开销,识别出线性和 SVR 是 eScope 服务器上训练的理想候选。线性模型资源开销最小,而 SVR 以可接受的开销增量更好地处理复杂执行 profile(详见 §7.6)。

#### 7.4.4 与相关工作的比较

基于 §2 的讨论,将 eScope 与 MAUI 和 RECON 进行比较。MAUI [22] 是一个代码卸载框架,依赖分析每个资源的能耗并插桩源代码来估算每个应用组件的资源使用。RECON [17] 同时监控资源使用和应用组件,用于细粒度应用功耗建模。

在使用不同资源(计算、内存和网络)的合成工作负载上比较性能。MAUI 需要代码注解来测量细粒度算子级功率值,这些在合成工作负载中 readily 可用。此外,由于 MAUI 和 RECON 都需要硬件模型,这些合成基准测试具有多样的资源使用 profile,允许在不同场景下比较模型精度。观察到 eScope 的预测精度在 MAUI 和 RECON 的 99% 以内(图 14)。使用了细粒度算子执行 trace,它们与执行期间影响功耗的资源利用率变化密切相关。对于算子可能以显著不同功耗状态执行的复杂工作负载,eScope 依赖 SVR 等非线性模型来准确建模算子的功耗行为。

注意,RECON 在突发短时工作负载(如网页加载)上可能表现更好,因为短期行为可能被资源模型更好地捕获。

### 7.5 预测模型总结

总结基于评估中研究的不同预测模型的分析和洞察:

- **线性模型**:所有评估应用(基准和真实世界)中开销低、精度高(放电间隔估算误差 < 17.65 秒)。当观测间隔(执行段)粒度比预测间隔(放电间隔)更细时表现良好。只要能耗行为的复杂性包含在放电间隔内,就不会影响模型精度。
- **SVR**:开销可接受,精度略高于线性模型。能捕获非线性,在具有大量特征和小训练观测的复杂数据集上表现出色。

考虑了其他模型——GAM、RFR、GBR 和 NN——但由于高开销(RFR 和 GBR)或低精度(GAM、NN)不适合。SVR 精确且开销可接受,虽然 CPU 开销高于线性模型(约 10%),但如果能更好地捕获复杂执行 profile,SVR 的较高开销是可以接受的。Lasso 回归有其局限性(见 [70]),当算子在多种功耗状态下执行或训练数据中特征之间存在依赖时表现不佳。训练数据中的每个特征对应一个算子类型及其实例数。

### 7.6 多功耗状态算子的详细分析

eScope 从复杂预测模型(如 SVR)中受益,适用于真实世界(§7.4.3)和其他展现复杂资源使用特性的移动应用。例如,加载包含利用不同资源组件的网页(如 fico.com 的图片/gif 下载组件中的计算和网络交替 [17])。模拟复杂执行 profile 来研究段功耗与执行持续时间之间的非线性功耗特性以及 SVR 的优势。

模拟器使用从移动设备收集的真实数据集生成不同的执行配置,建模放电间隔、执行段中的活跃算子和噪声特性。图 15b 显示,对于算子功耗状态之间较大的比率,SVR 可以比线性模型表现显著更好(高达 40%)。对于算子的固定功耗状态比率,图 15a 显示了随训练数据量增加,SVR 相对于线性模型的精度增益趋势。其他评估的功耗比率也观察到类似趋势。线性模型资源开销低,但 SVR 在监控非线性工作负载时能提供显著的精度增益。

---

## 8 结论与未来工作

本文提出并实现了 eScope——一种用于估算移动设备上视频分析应用能耗成本的功耗预测技术。eScope 使用设备级能耗信息和应用执行 trace 来预测算子级功耗,不使用任何基于资源利用率的功耗模型。eScope 高度可扩展和可移植——预测模型在服务器上使用设备特定数据独立训练。因此,新设备的建模或重新训练只需在服务器上进行额外计算,不需要之前训练的数据,降低了数据成本。该方法满足设计目标:细粒度、与资源模型无关、自适应(不需要代码级修改)、动态(捕获输入变化的影响)、易于移植到新硬件和应用。

评估表明 eScope 能以最小开销准确建模多种工作负载。还评估了多种 ML 模型分析其在本方法中的可行性。eScope 可与优化移动能耗的移动-云放置框架集成——通过识别能耗密集型算子,使框架能将它们放置在远程服务器上,降低设备上的计算功耗成本。

未来计划:支持更多语言、扩展到移动设备以外(如无人机控制器)、研究影响功耗优化决策的性能和安全策略。

---

## 参考文献

[1] 1995. Topward 6306D Dual Tracking DC Power Supply 0-30V/0-6A x 2; 5V/5A. https://www.topward.com.tw/data/6000.pdf.

[2] 2008. Android. https://www.android.com/.

[3] 2008. Android Battery Manager Service. https://developer.android.com/reference/android/os/BatteryManager.

[4] 2014. Monsoon Power Monitor. https://www.msoon.com/LabEquipment/PowerMonitor/.

[5] 2016. Actors in Kotlin. https://github.com/Kotlin/kotlinx.coroutines/blob/master/docs/shared-mutable-state-and-concurrency.md#actors.

[6] 2016. SALSA on Android. http://osl.cs.illinois.edu/software/salsa-android/.

[7] Maxim. 2014. MAX17047/MAX17050, ModelGauge m3 Fuel Gauge. Technical Report.

[8] Martín Abadi, Ashish Agarwal, Paul Barham, Eugene Brevdo, Zhifeng Chen, Craig Citro, Greg Corrado, Andy Davis, Jeffrey Dean, Matthieu Devin, Sanjay Ghemawat, Ian Goodfellow, Andrew Harp, Geoffrey Irving, Michael Isard, Yangqing Jia, Rafal Jozefowicz, Lukasz Kaiser, Manjunath Kudlur, Josh Levenberg, Dan Mané, Rajat Monga, Sherry Moore, Derek Murray, Chris Olah, Mike Schuster, Jonathon Shlens, Benoit Steiner, Ilya Sutskever, Kunal Talwar, Paul Tucker, Vincent Vanhoucke, Vijay Vasudevan, Fernanda Viégas, Oriol Vinyals, Pete Warden, Martin Wattenberg, Martin Wicke, Yuan Yu, and Xiaoqiang Zheng. 2015. TensorFlow: Large-Scale Machine Learning on Heterogeneous Distributed Systems. http://download.tensorflow.org/paper/whitepaper2015.pdf

[9] Gul Agha, Minas Charalambides, Kirill Mechitov, Karl Palmskog, Atul Sandur, and Reza Shiftehfar. 2018. Inferring and Enforcing Use Patterns for Mobile Cloud Assurance. In Assured Cloud Computing, R. H. Campbell and K. A. Kwiat C. A. Kamhoua (Eds.). Wiley/IEEE Press, 237–376.

[10] Gul Agha, Dipayan Mukherjee, and Atul Sandur. 2022. Performance, Energy and Parallelism: Using Near Data Processing in Utility and Cloud Computing. In 2022 IEEE/ACM 15th International Conference on Utility and Cloud Computing (UCC). 173–180. https://doi.org/10.1109/UCC56403.2022.00031

[11] Android. 2021. Profile battery usage with Batterystats and Battery Historian. https://developer.android.com/topic/performance/power/setup-battery-historian.

[12] Apple. 2019. Measure the energy impact of an iOS device. https://web.archive.org/web/20200620073428/https://help.apple.com/instruments/mac/current/#/deva0db8947.

[13] Frank Bellosa. 2000. The Benefits of Event-Driven Energy Accounting in Power-Sensitive Systems. In Proceedings of the 9th ACM SIGOPS European Workshop. Kolding, Denmark.

[14] Leo Breiman. 2001. Random Forests. Machine Learning 45, 1 (01 Oct 2001), 5–32. https://doi.org/10.1023/A:1010933404324

[15] Robert A. Bridges, Neena Imam, and Tiffany M. Mintz. 2016. Understanding GPU Power: A Survey of Profiling, Modeling, and Simulation Methods. ACM Comput. Surv. 49, 3, Article 41 (sep 2016), 27 pages. https://doi.org/10.1145/2962131

[16] Ermao Cai, Da-Cheng Juan, Dimitrios Stamoulis, and Diana Marculescu. 2017. NeuralPower: Predict and Deploy Energy-Efficient Convolutional Neural Networks. In Proceedings of The 9th Asian Conference on Machine Learning, ACML 2017, Seoul, Korea, November 15-17, 2017 (Proceedings of Machine Learning Research, Vol. 77), Min-Ling Zhang and Yung-Kyun Noh (Eds.). PMLR, 622–637. http://proceedings.mlr.press/v77/cai17a.html

[17] Yi Cao, Javad Nejati, Muhammad Wajahat, Aruna Balasubramanian, and Anshul Gandhi. 2017. Deconstructing the Energy Consumption of the Mobile Page Load. Proc. ACM Meas. Anal. Comput. Syst. 1, 1, Article 6 (June 2017), 25 pages. https://doi.org/10.1145/3084443

[18] Gavin C. Cawley and Nicola L.C. Talbot. 2010. On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation. J. Mach. Learn. Res. 11 (Aug. 2010), 2079–2107.

[19] Kaifei Chen, Tong Li, Hyung-Sin Kim, David E. Culler, and Randy H. Katz. 2018. MARVEL: Enabling Mobile Augmented Reality with Low Energy and Low Latency. In Proceedings of the 16th ACM Conference on Embedded Networked Sensor Systems (Shenzhen, China) (SenSys '18). Association for Computing Machinery, New York, NY, USA, 292–304. https://doi.org/10.1145/3274783.3274834

[20] Tiffany Yu-Han Chen, Lenin Ravindranath, Shuo Deng, Paramvir Bahl, and Hari Balakrishnan. 2015. Glimpse: Continuous, Real-Time Object Recognition on Mobile Devices. In Proceedings of the 13th ACM Conference on Embedded Networked Sensor Systems (Seoul, South Korea) (SenSys '15). Association for Computing Machinery, New York, NY, USA, 155–168. https://doi.org/10.1145/2809695.2809711

[21] Chen, Yu-Hsin and Krishna, Tushar and Emer, Joel and Sze, Vivienne. 2016. Eyeriss: An Energy-Efficient Reconfigurable Accelerator for Deep Convolutional Neural Networks. In IEEE International Solid-State Circuits Conference, ISSCC 2016, Digest of Technical Papers. 262–263.

[22] Eduardo Cuervo, Aruna Balasubramanian, Dae-ki Cho, Alec Wolman, Stefan Saroiu, Ranveer Chandra, and Paramvir Bahl. 2010. MAUI: making smartphones last longer with code offload. In Proceedings of the 8th international conference on Mobile systems, applications, and services. ACM, 49–62.

[23] Ankush Das, Jan Hoffmann, and Frank Pfenning. 2018. Work Analysis with Resource-Aware Session Types. In Proceedings of the 33rd Annual ACM/IEEE Symposium on Logic in Computer Science (Oxford, United Kingdom) (LICS '18). ACM, New York, NY, USA, 305–314. https://doi.org/10.1145/3209108.3209146

[24] Dario Di Nucci, Fabio Palomba, Antonio Prota, Annibale Panichella, Andy Zaidman, and Andrea De Lucia. 2017. Software-based energy profiling of Android apps: Simple, efficient and reliable?. In 2017 IEEE 24th International Conference on Software Analysis, Evolution and Reengineering (SANER). 103–114. https://doi.org/10.1109/SANER.2017.7884613

[25] Mian Dong and Lin Zhong. 2011. Self-constructive High-rate System Energy Modeling for Battery-powered Mobile Systems. In Proceedings of the 9th International Conference on Mobile Systems, Applications, and Services (Bethesda, Maryland, USA) (MobiSys '11). ACM, New York, NY, USA, 335–348. https://doi.org/10.1145/1999995.2000027

[26] Harris Drucker, Christopher J. C. Burges, Linda Kaufman, Alex J. Smola, and Vladimir Vapnik. 1997. Support Vector Regression Machines. In Advances in Neural Information Processing Systems 9, M. C. Mozer, M. I. Jordan, and T. Petsche (Eds.). MIT Press, 155–161.

[27] Yue Duan, Mu Zhang, Heng Yin, and Yuzhe Tang. 2015. Privacy-Preserving Offloading of Mobile App to the Public Cloud. In 7th USENIX Workshop on Hot Topics in Cloud Computing (HotCloud 15). USENIX Association, Santa Clara, CA.

[28] Brahim Elbouchikhi. 2018. Introducing ML Kit. https://developers.googleblog.com/2018/05/introducing-ml-kit.html.

[29] Jason Flinn and M. Satyanarayanan. 1999. PowerScope: A Tool for Profiling the Energy Usage of Mobile Applications. In Proceedings of the Second IEEE Workshop on Mobile Computer Systems and Applications (WMCSA '99). IEEE Computer Society, Washington, DC, USA, 2–.

[30] François Chollet and Others. 2015. Keras. https://github.com/fchollet/keras.

[31] Jerome H. Friedman. 2001. Greedy Function Approximation: A Gradient Boosting Machine. The Annals of Statistics 29, 5 (2001), 1189–1232.

[32] Google. 2023. Face Detection. https://developers.google.com/ml-kit/vision/face-detection.

[33] Peizhen Guo, Bo Hu, Rui Li, and Wenjun Hu. 2018. FoggyCache: Cross-Device Approximate Computation Reuse. In Proceedings of the 24th Annual International Conference on Mobile Computing and Networking (New Delhi, India) (MobiCom '18). ACM, New York, NY, USA, 19–34. https://doi.org/10.1145/3241539.3241557

[34] Peizhen Guo and Wenjun Hu. 2018. Potluck: Cross-Application Approximate Deduplication for Computation-Intensive Mobile Applications. ACM SIGPLAN Notices 53 (03 2018), 271–284. https://doi.org/10.1145/3296957.3173185

[35] Mohammad Ashraful Hoque, Matti Siekkinen, Kashif Nizam Khan, Yu Xiao, and Sasu Tarkoma. 2015. Modeling, Profiling, and Debugging the Energy Consumption of Mobile Devices. ACM Comput. Surv. 48, 3, Article 39 (Dec. 2015), 40 pages. https://doi.org/10.1145/2840723

[36] Shigeru Imai. 2012. Task Offloading between Smartphones and Distributed Computational Resources. Master's thesis. Rensselaer Polytechnic Institute.

[37] Junchen Jiang, Ganesh Ananthanarayanan, Peter Bodík, Siddhartha Sen, and Ion Stoica. 2018. Chameleon: Scalable Adaptation of Video Analytics. In ACM Special Interest Group on Data Communication (SIGCOMM).

[38] Wonwoo Jung, Chulkoo Kang, Chanmin Yoon, Donwon Kim, and Hojung Cha. 2012. DevScope: A Nonintrusive and Online Power Analysis Tool for Smartphone Hardware Components. In Proceedings of the Eighth IEEE/ACM/IFIP International Conference on Hardware/Software Codesign and System Synthesis (Tampere, Finland) (CODES+ISSS '12). ACM, New York, NY, USA, 353–362. https://doi.org/10.1145/2380445.2380502

[39] Young Geun Kim, Minyong Kim, Jae Min Kim, Minyoung Sung, and Sung Woo Chung. 2015. A Novel GPU Power Model for Accurate Smartphone Power Breakdown. ETRI Journal 37, 1 (2015), 157–164. https://doi.org/10.4218/etrij.14.0113.1411

[40] M. Kuhn. 2015. caret: Classification and Regression Training. Astrophysics Source Code Library. ascl:1505.003

[41] J. Lee, H. Joe, and H. Kim. 2014. Automated power model generation method for smartphones. IEEE Transactions on Consumer Electronics 60, 2 (May 2014), 190–197. https://doi.org/10.1109/TCE.2014.6851993

[42] Jian Li, Tomonori Nagayama, Kirill A. Mechitov, and Billie F. Spencer Jr. 2012. Efficient campaign-type structural health monitoring using wireless smart sensors. In Sensors and Smart Structures Technologies for Civil, Mechanical, and Aerospace Systems 2012, Vol. 8345. International Society for Optics and Photonics, SPIE, 270–280. https://doi.org/10.1117/12.914860

[43] R. Lienhart and J. Maydt. 2002. An extended set of Haar-like features for rapid object detection. In Proceedings. International Conference on Image Processing, Vol. 1. I–I. https://doi.org/10.1109/ICIP.2002.1038171

[44] John Maindonald. 2006. Generalized Additive Models: An Introduction with R. Journal of Statistical Software, Book Reviews 16, 3 (2006), 1–2. https://doi.org/10.18637/jss.v016.b03

[45] John C. McCullough, Yuvraj Agarwal, Jaideep Chandrashekar, Sathyanarayan Kuppuswamy, Alex C. Snoeren, and Rajesh K. Gupta. 2011. Evaluating the Effectiveness of Model-based Power Characterization. In Proceedings of the 2011 USENIX Conference on USENIX Annual Technical Conference (Portland, OR) (USENIXATC'11). USENIX Association, Berkeley, CA, USA, 12–12.

[46] Chulhong Min, Seungwoo Kang, Chungkuk Yoo, Jeehoon Cha, Sangwon Choi, Younghan Oh, and Junehwa Song. 2015. Exploring Current Practices for Battery Use and Management of Smartwatches. In Proceedings of the 2015 ACM International Symposium on Wearable Computers (Osaka, Japan) (ISWC '15). ACM, New York, NY, USA, 11–18. https://doi.org/10.1145/2802083.2802085

[47] Abhinav Pathak, Y. Charlie Hu, Ming Zhang, Paramvir Bahl, and Yi-Min Wang. 2011. Fine-grained Power Modeling for Smartphones Using System Call Tracing. In Proceedings of the Sixth Conference on Computer Systems (Salzburg, Austria) (EuroSys '11). ACM, New York, NY, USA, 153–168. https://doi.org/10.1145/1966445.1966460

[48] Fabian Pedregosa, Gaël Varoquaux, Alexandre Gramfort, Vincent Michel, Bertrand Thirion, Olivier Grisel, Mathieu Blondel, Peter Prettenhofer, Ron Weiss, Vincent Dubourg, Jake Vanderplas, Alexandre Passos, David Cournapeau, Matthieu Brucher, Matthieu Perrot, and Édouard Duchesnay. 2011. Scikit-learn: Machine Learning in Python. J. Mach. Learn. Res. 12 (Nov. 2011), 2825–2830.

[49] Frank Pfenning and Dennis Griffith. 2015. Polarized Substructural Session Types. In Foundations of Software Science and Computation Structures, Andrew Pitts (Ed.). Springer Berlin Heidelberg, Berlin, Heidelberg, 3–22.

[50] Davy Preuveneers, Ilias Tsingenopoulos, and Wouter Joosen. 2020. Resource Usage and Performance Trade-offs for Machine Learning Models in Smart Environments. Sensors 20, 4 (2020). https://doi.org/10.3390/s20041176

[51] Ahmad Rahmati, Angela Qian, and Lin Zhong. 2007. Understanding Human-battery Interaction on Mobile Phones. In Proceedings of the 9th International Conference on Human Computer Interaction with Mobile Devices and Services (Singapore) (MobileHCI '07). ACM, New York, NY, USA, 265–272. https://doi.org/10.1145/1377999.1378017

[52] S. V. Rajaraman, M. Siekkinen, and M. A. Hoque. 2014. Energy consumption anatomy of live video streaming from a smartphone. In 2014 IEEE 25th Annual International Symposium on Personal, Indoor, and Mobile Radio Communication (PIMRC). 2013–2017. https://doi.org/10.1109/PIMRC.2014.7136502

[53] Stefan Reif, Benedict Herzog, Judith Hemp, Wolfgang Schröder-Preikschat, and Timo Hönig. 2021. AI Waste Prevention: Time and Power Estimation for Edge Tensor Processing Units: Poster. In Proceedings of the Twelfth ACM International Conference on Future Energy Systems (Virtual Event, Italy) (e-Energy '21). Association for Computing Machinery, New York, NY, USA, 300–301. https://doi.org/10.1145/3447555.3466579

[54] Francisco Romero, Mark Zhao, Neeraja J. Yadwadkar, and Christos Kozyrakis. 2021. Llama: A Heterogeneous and Serverless Framework for Auto-Tuning Video Analytics Pipelines. In Proceedings of the ACM Symposium on Cloud Computing (Seattle, WA, USA) (SoCC '21). Association for Computing Machinery, New York, NY, USA, 1–17. https://doi.org/10.1145/3472883.3486972

[55] Atul Sandur, ChanHo Park, Stavros Volos, Gul Agha, and Myeongjae Jeon. 2022. Jarvis: Large-scale Server Monitoring with Adaptive Near-data Processing. https://doi.org/10.48550/ARXIV.2202.06021

[56] K. Shankari, Jonathan Fürst, Yawen Wang, Philippe Bonnet, David E. Culler, and Randy H. Katz. 2018. Zephyr: Simple, Ready-to-use Software-based Power Evaluation for Background Sensing Smartphone Applications. Technical Report UCB/EECS-2018-168. EECS Department, University of California, Berkeley.

[57] Hashim Sharif, Yifan Zhao, Maria Kotsifakou, Akash Kothari, Ben Schreiber, E. Wang, Yasmin Sarita, Nathan Zhao, Keyur Joshi, V. Adve, Sasa Misailovic, and S. Adve. 2021. ApproxTuner: a compiler and runtime system for adaptive approximations. Proceedings of the 26th ACM SIGPLAN Symposium on Principles and Practice of Parallel Programming (2021).

[58] Reza Shiftehfar, Kirill Mechitov, and Gul Agha. 2015. A Fine-Grained Adaptive Middleware Framework for Parallel Mobile Hybrid Cloud Applications. https://doi.org/10.5176/2382-5669_ICT-BDCS15.08

[59] Dimitrios Stamoulis, Ermao Cai, Da-Cheng Juan, and Diana Marculescu. 2018. HyperPower: Power- and memory-constrained hyper-parameter optimization for neural networks. In 2018 Design, Automation Test in Europe Conference Exhibition (DATE). 19–24. https://doi.org/10.23919/DATE.2018.8341973

[60] Aaron Schulman, Thomas Schmid, Prabal Dutta, and Neil Spring. 2011. Demo: Phone Power Monitoring with BattOr.

[61] C. Wang, F. Yan, Y. Guo, and X. Chen. 2013. Power estimation for mobile applications with profile-driven battery traces. In International Symposium on Low Power Electronics and Design (ISLPED). 120–125. https://doi.org/10.1109/ISLPED.2013.6629277

[62] Fengyuan Xu, Yunxin Liu, Qun Li, and Yongguang Zhang. 2013. V-edge: Fast Self-constructive Power Modeling of Smartphones Based on Battery Voltage Dynamics. In 10th USENIX Symposium on Networked Systems Design and Implementation (NSDI 13). USENIX Association, Lombard, IL, 43–55.

[63] Jian Yang, Yongyi Ran, Shuangwu Chen, Weiping Li, and Lajos Hanzo. 2016. Online Source Rate Control for Adaptive Video Streaming Over HSPA and LTE-Style Variable Bit Rate Downlink Channels. IEEE Transactions on Vehicular Technology 65, 2 (2016), 643–657. https://doi.org/10.1109/TVT.2015.2398515

[64] Tien-Ju Yang, Yu-Hsin Chen, Joel Emer, and Vivienne Sze. 2017. A method to estimate the energy consumption of deep neural networks. In 2017 51st Asilomar Conference on Signals, Systems, and Computers. 1916–1920. https://doi.org/10.1109/ACSSC.2017.8335698

[65] Shuochao Yao, Jinyang Li, Dongxin Liu, Tianshi Wang, Shengzhong Liu, Huajie Shao, and T. Abdelzaher. 2020. Deep compressive offloading: speeding up neural network inference by trading edge computation for network latency. Proceedings of the 18th Conference on Embedded Networked Sensor Systems (2020).

[66] Chanmin Yoon, Dongwon Kim, Wonwoo Jung, Chulkoo Kang, and Hojung Cha. 2012. AppScope: Application Energy Metering Framework for Android Smartphone Using Kernel Activity Monitoring. In Presented as part of the 2012 USENIX Annual Technical Conference (USENIX ATC 12). USENIX, Boston, MA, 387–400.

[67] Jingliang Zhang and Jay Lee. 2011. A review on prognostics and health monitoring of Li-ion battery. Journal of power sources 196, 15 (2011), 6007–6014.

[68] L. Zhang, B. Tiwana, R. P. Dick, Z. Qian, Z. M. Mao, Z. Wang, and L. Yang. 2010. Accurate online power estimation and automatic battery behavior based power model generation for smartphones. In 2010 IEEE/ACM/IFIP International Conference on Hardware/Software Codesign and System Synthesis (CODES+ISSS). 105–114.

[69] Yifan Zhang, Yunxin Liu, Li Zhuang, Xuanzhe Liu, Feng Zhao, and Qun Li. 2015. Accurate CPU Power Modeling for Multicore Smartphones. Technical Report MSR-TR-2015-9. https://www.microsoft.com/en-us/research/publication/accurate-cpu-power-modeling-for-multicore-smartphones/

[70] Hui Zou and Trevor Hastie. 2005. Regularization and variable selection via the elastic net (vol B 67, pg 301, 2005). Journal of the Royal Statistical Society Series B 67 (02 2005), 768–768. https://doi.org/10.1111/j.1467-9868.2005.00527.x

---

*(全文翻译完成。原文共 20 页,含正文 8 节 + 附录 A 讨论 + 参考文献 [1]–[70]。)*
---

## 附录 A 讨论

### A.1 扩展到大量移动设备

服务器可以并发处理多台移动设备和 eScope 客户端的日志。通过配置更多云服务器来执行训练作业即可轻松扩展。每台设备收集的训练日志特定于该设备,需要独立于其他发送数据的设备进行训练。客户端间的训练作业之间没有共享状态或数据通信,因此每个作业可以映射到一个服务器节点。训练作业目前不是分布式的,每个作业完全在一个服务器节点上执行。未来可以考虑分布式训练以加快速度。

对于客户端预测模型的重新训练,目前采用简单策略:将每个训练作业视为无状态的,即不积累客户端之前运行的训练数据。这简化了对设备上最新硬件和应用条件的训练需求。未来可以扩展策略以纳入更复杂的策略。

### A.2 推理期间使用 eScope

eScope 需要向放置框架提供算子级功耗预测,从而做出能耗感知的放置决策。利用 adaptation epoch(做出适配决策的时间间隔)的概念。训练好的 eScope 模型部署到移动设备进行推理后,基于上一个 epoch 中观测到的算子执行时间,为下一个 adaptation epoch 做算子级功耗预测。放置框架查询 eScope 来为即将到来的 epoch 做每个算子的放置决策——是在设备上本地执行还是在远程服务器上执行。

如果输入流内容变化很快,adaptation epoch 大小可能需要配置为足够小的持续时间,以使系统能跟上输入变化,不会停留在次优放置方案中。但这需要频繁在设备上运行 eScope 推理,从而增加推理开销。因此,只要 epoch 持续时间足够长以避免过于频繁地进行功耗预测和调用放置决策,eScope 的有效性就能维持。注意,在目标场景中输入变化缓慢,约为几十秒 [20]。这允许 adaptation epoch 大小足够长(§7 中的评估以 1 秒 epoch 大小进行了压力测试,但可以配置为更长),使放置框架不会过于频繁地查询算子功耗成本,同时仍能跟上输入流变化的速率。

例如,在 Snapchat 等社交媒体应用中使用人脸识别时,视频流是用户使用前置摄像头对面部表情进行分类——只要用户在摄像头前,流就是稳定的。类似地,发生背景模糊的视频会议应用在通话期间有稳定的输入流,持续数分钟。

**推理期间使用训练好的 eScope 预测模型存在一个关键挑战**。训练模型的输入特征是电池放电间隔内的算子活跃持续时间。但这意味着推理期间需要等待放电间隔发生(对于评估的真实世界应用约 140 秒),因此预测可能跟不上输入数据的变化(约几十秒级)。为解决这个问题,提出引入一个额外的训练好的线性回归器,简单地将 1 秒段内的算子活跃持续时间映射到电池放电间隔内对应的总算子活跃持续时间。例如,如果在训练期间确定算子在每个 1 秒段中执行 400ms,则训练模型输出算子在放电间隔持续时间内总共活跃了 40%——如果段内算子活跃持续时间与放电间隔内的持续时间之间存在线性映射。事实上,为真实世界应用收集的数据分析表明,段内算子活跃持续时间与放电间隔内总算子活跃持续时间之间的相关系数在 0.82-0.93 之间。因此,作为在细粒度时间尺度上启用 eScope 推理的第一步,提出使用简化的线性回归模型来解决训练与推理之间输入特征不匹配的问题。未来工作将分析更多真实世界应用的数据,并使用比线性回归器更强大的预测模型,以找到段级和放电间隔级算子活跃持续时间之间更准确的映射。

可以安全地假设目标场景中输入流变化足够慢,使功耗预测和相关的放置适配决策能跟上输入变化。

### A.3 与放置框架的集成

eScope 专注于解决移动视频应用算子的细粒度功耗预测。在先前工作 Jarvis [55] 中,提出了数据中心服务器监控管线中流分析查询的细粒度算子级放置机制。该工作可应用于视频分析应用,因为此类应用也可以建模为算子的有向无环图(DAG)(类似服务器监控查询),顶点表示分析算子,边表示算子间的数据流依赖。

Jarvis 中的放置机制使用计算预算约束作为输入,以最小化服务器监控管线中网络数据传输成本为目标,在服务器节点的可用计算预算约束下对应用算子进行分区。可以扩展此框架,在优化问题中加入额外约束——移动视频分析应用的能耗预算。新的放置解决方案可以适配视频分析算子的放置策略,在不违反计算和能耗资源预算约束的情况下,最大化从移动设备减少网络传输成本的幅度。

注意,到目前为止关注的是移动设备上使用计算资源的功耗成本。然而,最大化移动设备上的计算资源利用率可能产生高功耗成本,而最小化设备上的计算资源使用也可能因移动设备的网络条件而产生高功耗成本。例如,使用蜂窝连接向边缘服务器传输数据可能比使用 WiFi 连接更耗能 [22]。为解决这个问题,基于先前根据网络传输数据量估算能耗的工作 [68],依赖于一个关键假设:减少网络传输的数据大小也会降低网络功耗成本。结合分析算子的特性——随着在计算图中处理更多算子,中间数据大小会缩减——可以利用 Jarvis 中的放置算法来识别满足计算和能耗预算约束的放置配置。将上述概念集成到面向移动设备的综合能耗感知放置解决方案中是一个有趣的未来工作方向。

---

*(全文翻译完成。原文共 20 页,含正文 8 节 + 附录 A 讨论。参考文献 [1]–[70] 编号与原文一致,详细书目信息见原文。)*
