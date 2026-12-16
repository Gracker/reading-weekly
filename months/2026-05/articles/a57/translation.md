
[Source page 1]

EvoCUA:通过学习可扩展的综合经验来发展计算机使用代 理

薛涛峰*,†1、彭崇*,†1、黄棉秋*1,2、郭林森1、韩天成1,3、王浩哲1,4、王佳宁1、张晓成1、杨鑫1、 赵登昌1、丁金瑞1、马先迪1、谢雨辰1、彭裴1、蔡训良1、邱西鹏2

1美团2复旦大学3同济大学4香港科技大学

抽象的

本地计算机使用代理(CUA)的开发代表了多模式人工智能的重大飞跃。然而,它们的潜 力目前受到静态数据扩展的限制。现有的范式主要依赖于静态数据集的被动模仿,难以捕捉 长期计算机任务中固有的复杂因果动态。在这项工作中,我们介绍了 EvoCUA,一种本机计 算机使用代理模型。与静态模仿不同,EvoCUA 将数据生成和策略优化集成到一个自我维持 的进化循环中。为了缓解数据稀缺性,我们开发了一个可验证的合成引擎,可以自动生成各 种任务以及可执行的验证器。为了实现大规模经验获取,我们设计了一个可扩展的基础设施 ,编排了数以万计的异步沙箱部署。基于这些巨大的轨迹,我们提出了一种迭代发展的学习 策略,以有效地内化这种经验。该机制通过识别能力边界来动态调节策略更新——强化成功 的例程,同时通过错误分析和自我纠正将失败轨迹转化为丰富的监督。 OSWorld 基准的实 证评估表明,EvoCUA 的成功率达到 56.7%,建立了新的开源最先进水平。值得注意的是, EvoCUA 的性能显着优于之前最好的开源模型 OpenCUA-72B (45.0%),并超过了领先的封闭 权重模型,例如 UI-TARS-2 (53.1%)。至关重要的是,我们的结果强调了这种方法的普遍性 :从经验中学习驱动的不断发展的范式在不同规模的基础模型中产生了一致的性能增益,为 提升本地代理能力建立了一条强大且可扩展的路径。

**图 1:OSWorld-Verified 基准测试的性能比较。我们的 EvoCUA-32B 在开放权重模型中实现了最先进的性能 (56.7%)。**

![图 1](articles/a57/images/a57-001.png)

*Equal contribution. †Corresponding authors.

a rX

iv

.A

[Source page 2]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

## 1 简介

能够掌握图形用户界面(GUI)的多面手代理的开发代表了通用人工智能的一个关键里程碑。与专用工具不 同,这些代理必须感知复杂的视觉上下文并跨异构应用程序执行长期工作流程,从而有效地模拟人机交互。 虽然最近的原生视觉语言模型(VLM)已经成功地将感知和行动集成到端到端架构中[Bai et al., 2025a, Byte Dance Seed Team, 2025],但实现人类级别的可靠性仍然是一个重大挑战。尽管通过 UI-TARS-2 [Wang et al., 2025a] 和 OpenCUA [Wang et al., 2025b] 等最先进的工作建立了基础架构,但进一步的进展越来越受到关键 瓶颈的限制:静态数据集扩展的收益递减。

现有的缩放法则很大程度上局限于对固定的、非交互式数据集的被动模仿,无法捕获现实世界计算机使用中 固有的因果反馈。克服这一限制需要进行范式转变,从通过静态跟踪进行的数据扩展转变为通过大规模交互 式部署来体验扩展。动态体验提供了比静态文本更丰富的监督信号,包括环境反馈以及来自成功和失败的关 键见解。然而,将原始交互转变为自我改进的学习循环面临着三个主要挑战:1) Verifiable data synthesis。仅 仅综合文本查询通常会导致幻觉,代理会为不可行的任务生成看似合理的计划。因此,一个强大的框架对于 确保生成的查询严格基于可解决的状态、符合可验证奖励的原则至关重要。 2)Scalable interaction infrastructure:高通量的体验生产需要一个统一的系统,将海量环境模拟与高性能强化学习相结合,以支持 连续、异步交互。 3) Efficient training recipe:给定一个大规模的交互空间,无约束的探索在计算上是令人望 而却步的。有效的学习需要一种模仿人类学习动态的在策略方法:巩固已掌握的例程,同时密切关注代理在 成功和失败之间摇摆的边界任务。

为了解决这些问题,在本报告中,我们介绍了 EvoCUA,这是一种本机计算机使用代理,它通过从经验中学 习驱动的不断发展的范例来解决这些挑战。如图 2 所示,通过统一可验证的合成、高吞吐量基础设施和进化 优化,EvoCUA 建立了一个自我维持的循环,不断将合成计算转化为高质量的代理能力。我们的核心贡献有 三个:

• 可验证的合成引擎。为了克服数据瓶颈,同时确保严格的环境基础,我们首先提出了一种综合引擎,可以 自动生成不同的任务及其可执行验证器。超越纯文本生成,我们分析原子能力来合成独立的任务定义。这 种“生成即验证”方法消除了自然语言奖励的模糊性,为代理提供了精确、确定性的监督信号。

• 可扩展的交互基础设施。为了支持所需的体验扩展的规模,我们构建了一个集成了大型沙箱环境的高性能 基础设施。除了单纯的轨迹生成之外,该系统还充当动态体育馆,提供策略优化所必需的实时反馈和状态 转换。通过构建完全异步的推出机制,我们将模拟与模型更新解耦,使系统能够编排数以万计的并发交互 式会话。

• 通过从经验中学习不断发展的范式。我们引入了一种以从经验中学习为中心的迭代培训范式,以确保效率 。该过程从具有多样性意识的冷启动开始,以建立稳健的先验。随后,通过持续的环境探索,该模型将成 功与失败的轨迹进行对比,以巩固有效模式并纠正错误。这种动态反馈循环将积累的经验转化为模型参数 ,从而产生精确而稳健的执行策略。

实证评估表明,EvoCUA 在 OSWorld 基准上实现了 56.7% 的最先进成功率 [Xie et al., 2024],显着优于之前 的开源 SOTA OpenCUA-72B (45.0%) [Wang et al., 2025b],并超越领先的闭源模型 UI-TARS-2 (53.1%) [Wang 等人,2025a]。此外,不断发展的经验学习范式被证明是一条可推广的路径,可以在不同规模的多个基础模 型中产生一致的收益。

## 2 预赛

在介绍我们的 EvoCUA 之前,我们先介绍一下 CUA 的基本任务定义。形式上,CUA 可以被视为具有显式推 理的部分可观察马尔可夫决策过程 (POMDP) [Kaelbling et al., 1998],它通过可验证的任务合成和策略细化的 共同进化循环进行优化。

2

[Source page 3]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

**图 2:EvoCUA 概述。该图说明了从静态模仿到主动演变的经验学习周期(中心)的范式转变。该方法统一 了三个核心模块:可验证合成引擎(左上);可扩展的交互基础设施(右);和迭代优化(左下)。**

![图 2](articles/a57/images/a57-002.png)

## 2.1 POMDP

给定自然语言指令g,交互过程被建模为元组(S, A, Z, O, P, Rsyn),其中S、A、Z、O、P和Rsyn分别表示状 态空间、动作空间、思维空间、观察、转移核和奖励函数。详情如下:

• 状态空间 (S):环境使用底层计算机系统状态 st ∈S 进行建模,其中包括应用程序状态、系统配置和隐式 系统级上下文。代理无法直接观察到此状态。相反,代理感知从状态 It ≜ Render(st) ∈RH×W ×3 渲染的视 觉观察,对应于时间 t 的屏幕图像。 H, W分别表示屏幕截图的高度和宽度尺寸。渲染的屏幕截图 It 作为 代理观察环境的唯一感知界面。

• 观察 (O):在步骤 t,代理接收原始视觉观察 ot ∈O,其中 ot ≜It ∈RH×W ×3。为了解决部分可观察性 问题,我们定义了交互历史记录 ht = {g, o0, z0, a0, . . . , ot−1, zt−1, at−1},,它作为代理决策过程的条件上下 文。在实际实现中,为了防止上下文窗口被淹没,我们按照[Wang et al., 2025b, Bai et al., 2025a]执行上下文 工程策略。我们将视觉历史记录限制为最近的五个屏幕截图,并使用带有动作表示的结构化内部独白来压 缩文本历史记录,以平衡性能和令牌效率。

• 操作空间 (A):我们定义了一个统一的本机操作空间 A,其中包含基于坐标的鼠标事件 Amouse、键盘输入 Akeyboard 和用于管理任务执行流程的特殊控制 Acontrol 原语。正式地,我们定义了 A = Amouse ∪Akeyboard ∪Acontrol。

• 思维空间 (Z):我们将推理过程明确建模为内部思维空间 Z。在每个步骤 t 中,代理在执行操作之前都会 生成自然语言推理轨迹 zt ∈Z。它充当代理内部的中间认知状态,用于将后续的物理动作置于当前的视觉 上下文中。

• 策略 (πθ):代理遵循参数化策略 πθ(zt, at | ht, ot),该策略控制推理和操作选择。在每个步骤t,策略首先 生成以当前交互上下文为条件的推理跟踪zt,然后以生成的推理为条件选择可执行操作at。这种顺序生成 确保动作执行以显式推理为条件。

3

[Source page 4]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

• 转换 (P):环境状态根据状态转换内核 P(st+1 | st, at) 演变,状态转换内核捕获底层计算机系统响应执行 的物理动作 at 的动态。给定更新后的状态 st+1,后续的视觉观察将渲染为 It+1 = Render(st+1)。

• 可验证的奖励(Rsyn):监督基于通过可验证的综合机制执行的正确性。对于给定指令g,综合引擎提供 可执行验证器Vg,用于评估任务目标是否满足。我们根据终端环境状态定义一个稀疏的、二元的、指令条 件的奖励:Rsyn(sT; g) ≜I[Vg(sT ) = True] ,,其中 sT 表示情节终止时的环境状态。这种奖励制定提供 了结果级别的监督,而不需要中间注释。

## 2.2 目的

我们没有将训练数据视为静态数据集,而是将其概念化为根据当前策略快照 πold 自适应参数化的动态分布。 优化目标 J(θ) 的制定是为了最大限度地提高综合引擎 Tsyn 编排的耦合课程的验证率:

• 理论目标:从形式上来说,我们的目标是最大化根据当前策略的能力自适应演化的任务分布的预期成功率 (πold):

其中Tsyn(·|πold)表示合成引擎的分布,它根据代理的性能动态调整任务复杂性和多样性。我们使用 τ ∼πθ(· | g) 表示在指令 g 下在环境动态 P 中执行策略 πθ 引起的轨迹。

• 经验近似:由于上述期望不允许封闭式解,因此我们通过大规模蒙特卡罗估计来求助于经验近似。可扩展 的交互基础设施维护着一个瞬态体验池 B,它聚合了新交互轨迹的高吞吐量流:

B = {(τ, Vg) | τ ∼πold(·|g), (g, Vg) ∼Tsyn},

其中 πold 表示驱动数万个异步沙箱的策略快照。通过使用从 B 采样的批次不断更新 θ,我们有效地关闭了 可验证综合、大规模执行和策略优化之间的循环。

在此基础上,以下各节详细介绍了 EvoCUA 三大核心支柱的实施。第 3 节介绍了可验证综合引擎,详细介绍 了耦合分布 (g, Vg) 的生成。第 4 节描述了可扩展交互 Gymnasium,这是促进大规模部署池 B 的基础设施。 最后,第 5 节通过从经验中学习详细阐述了演进范式,演示了 πθ 的初始化和迭代优化以实现最先进的性能 。

## 3 可验证的合成引擎

在本节中,我们介绍一个可验证的合成引擎,其重点是克服固有的限制,例如奖励黑客和缺乏精确的训练信 号。与被动数据收集不同,基于该引擎,我们可以实现“生成即验证”范式的操作,如图3所示。

形式上,给定一条合成指令 g,引擎必须共同生成一个确定性的可执行验证器 Vg。这确保了奖励信号 Rsyn(sT; g)源于对最终环境状态的严格验证,从而绕过了语义匹配的模糊性。该架构被组织成三个级联模 块:结构化任务空间构建、代理双流合成和严格的质量保证。

## 3.1 结构化任务空间构建

为了确保综合分布 Tsyn 捕获现实世界计算机使用的复杂性,我们首先建立一个分解为域和资源的结构化任 务空间。

层次域分类法。我们认为,原子能力本质上是可转移的,并且可以组合形成复杂的任务。在此原则的指导下 ,我们系统地对核心桌面应用程序(例如Web浏览器、Excel和Word)进行分类,并将用户行为分解为 atomic capabilities。这种正交分解使代理能够通过原始技能的重组泛化到不同的场景。例如,Excel中的财务 分析任务被分解为公式操作、数据排序和图表等子技能

4

[Source page 5]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

**图 3:可验证合成引擎的架构。该管道分三个级联阶段运行:(1)结构化任务空间构建,用于根据领域分 类和混合资源定义不同的场景; (2) Agentic Dual-Stream Synthesis,其中任务架构器(VLM)通过闭环反馈 机制共同生成指令(g)和可执行验证器(Vg); (3) 严格的质量保证,以过滤输出以实现高一致性并确保净 化,从而产生最终的可验证数据集。**

![图 3](articles/a57/images/a57-003.png)

一代。利用分层领域分类法,我们合成了具有不同用户角色的广泛任务场景 [Ge et al., 2024],以确保数据多 样性。综合场景范围从教育工作者设计讲座幻灯片到算法工程师进行技术文献调查。

混合资源注入。为了弥补模拟与现实之间的差距,我们对环境的初始状态实施了混合策略:

• Parametric synthesis: 对于结构化数据(例如生产销售数据),我们利用基于代码的生成器通过参数化名称 、价格和日期等变量来批量生成文档(Word、Excel、PDF)。这确保了数值和布局的高度可变性。

• Non-parametric injection: 为了减轻合成模板的贫乏性,我们注入公共互联网数据(例如图像、音频、复杂 的幻灯片)。这迫使代理处理现实世界文件中固有的视觉噪声和结构多样性。

## 3.2 代理双流合成

核心合成过程被建模为基于 ReAct 的代理工作流程 [Yao et al., 2022]。给定一个采样场景元组(角色、能力 、资源),基础 VLM 充当 task architect 来执行双流生成:

1. Instruction stream (g): 架构师根据特定资源上下文制定自然语言查询,确保用户意图清晰且可实现。

2. Validator stream (Vg): 同时,架构师生成真实值(GT)和相应的可执行评估器代码。该代码定义了任务的 精确成功条件 [Yang et al., 2025]。

为了保证可执行性,我们强制执行 closed-loop feedback mechanism。生成的代码立即在真实的沙箱环境中执 行。执行结果——包括成功运行的输出文件,以及失败执行的错误消息(例如语法错误、API 不匹配)—— 被反馈到模型以评估 GT 文件和评估器的质量。这个过程会迭代多轮,直到执行成功并通过质量检查。为了 进一步增强稳定性,我们将常用的验证逻辑抽象为标准化工具

5

[Source page 6]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

图书馆。最后,有效元组被格式化为与 OSWorld 等既定基准兼容的标准化 JSON 结构。

## 3.3 严格的质量保证

最后阶段通过严格的协议过滤原始合成对 {(g, Vg)},以消除误报(幻觉成功)、误报和数据泄漏。

基于一致性的过滤。我们部署一个参考计算机使用代理来对综合任务执行沙箱部署。我们对数据包含实行很 高的标准。首先,由于参数配置异常等问题而未能完成上线的任务,将返回错误消息给基于ReAct的代理工 作流进行修改。其次,对于成功推出的任务,我们使用奖励模型和评估器来计算通过率。根据我们的分层域 分类法,我们对这两个来源的通过率显示出显着差异的任务进行手动抽查。对于手动检查发现明显的评估器 故障导致误报或漏报的情况,我们改进了基于 ReAct 的代理工作流程以缓解这些问题。最后,我们保留通过 沙箱部署、奖励模型和手动检查交叉验证的任务。

三重净化。虽然合成数据生成有效地缓解了高质量轨迹的稀缺性,但它引入了数据泄漏的风险,因为强大的 模型可能会无意中从其庞大的预训练语料库中重现基准内容。为了防止夸大的指标并确保我们实验见解的有 效性,我们强制执行严格的净化:(1) semantic decontamination,使用基于 LLM 的过滤来删除语义上与基准 查询等效的指令; (2) configuration decontamination,在某些域内修剪具有相同应用程序初始化设置的任务; (3) evaluator decontamination,验证生成的成功条件和地面实况文件不与现有评估脚本重叠。

通过这个管道,我们成功地将可验证的训练数据扩展到数万个实例,有效地打破了手动数据管理的瓶颈。

## 4 可扩展的交互基础设施

从静态数据扩展到不断发展的经验学习的转变需要基础设施能力的根本转变。与被动训练管道不同,我们的 主动学习范式需要一个能够大规模生成连续、多样化和交互式反馈的高通量体育馆。为了解决大规模强化学 习固有的异构性、高并发和严格会话隔离的挑战,我们开发了统一环境沙箱平台。如图 4 所示,该平台是 E voCUA 的基石,每天协调数十万个沙盒会话,每天处理数百万个交互请求,并具有工业级稳定性。

## 4.1 架构和抽象

为了管理不同交互任务的复杂性,该平台围绕两个核心抽象进行架构:tools 和 clusters。

工具。工具封装了模拟环境的不可变定义,包括版本控制的系统映像和公开的交互 API。该平台目前支持数 百种不同的环境类型,从通用基准到专门的代理环境。这种设计将环境迭代与实验分离,确保向后兼容性和 可重复性。

集群(动态缩放单元)。集群代表工具的运行时实例化,并作为环境扩展的基本单元。通过指定工具类型和 配置资源配额,用户可以立即为不同的工作负载提供定制的环境服务。这种抽象允许基础设施动态扩展环境 实例(从少数调试会话到数以万计的并发训练节点),而不会出现资源争用或交叉污染。

## 4.2 高吞吐量编排

支持大规模探索的能力取决于我们微服务架构的效率,该架构专门用于消除 I/O 瓶颈并实现快速环境扩展。

6

[Source page 7]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

**图 4:可扩展的基础设施。该架构通过异步网关和分布式调度程序(右上)协调来自在线 RL 循环(左上) 的大量交互请求。底层部署并行沙箱集群,突出计算机使用沙箱,利用QEMU-KVM虚拟化和校准操作系统 来确保高保真环境的输入确定性、渲染一致性和运行时稳定性。**

![图 4](articles/a57/images/a57-004.png)

该基础设施依赖于基于反应器模式的异步网关服务来实现非阻塞 I/O。该服务实现了每分钟数十万个请求的 路由吞吐量。通过将控制平面(生命周期管理)与数据平面(环境交互)解耦,网关可以防止长时间运行的 环境执行阻塞关键路由逻辑。

分布式调度程序是对网关的补充,旨在实现极高的弹性,管理大量沙箱映像的生命周期。调度器利用分布式 分片和资源池,实现高效的节点调度。更关键的是,它支持突发扩展能力,一分钟内引导数以万计的沙箱实 例。这种快速实例化确保环境扩展严格匹配策略强化学习的训练需求,最大限度地减少策略更新和经验收集 之间的延迟。最终,这种弹性调度主干使基础设施能够稳定维持超过 100,000 个并发沙箱。

## 4.3 高保真环境实例化

为了支持计算机使用任务的严格要求,我们实现了一种混合虚拟化架构,将 QEMU-KVM 虚拟机封装在 Doc ker 容器中。

混合虚拟化。虽然 Docker 提供了与我们的编排层的兼容性,但内部执行依赖于带有 KVM 硬件加速的 QEM U。我们构建了一个定制的 QEMU 启动序列,可以显式禁用非必要的外设,同时优化 I/O 性能。这种嵌套设 计可确保严格的内核级隔离(对于代理执行任意代码时的安全性至关重要),同时保持 GUI 渲染和 I/O 操作 接近本机的性能。

确定性环境校准。我们基于 Ubuntu 22.04 构建了一个定制的操作系统映像,以解决模拟和实际部署之间的差 距,实现特定的内核和用户空间补丁:

• 输入确定性(HID 修补):标准虚拟化经常遭受键映射冲突的困扰。我们在 xkb 内核级别校准了人机界面 设备映射。具体来说,我们修改了

7

[Source page 8]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

/usr/share/x11/xkb/symbols/pc 定义用于解决符号冲突(例如,US 布局中的 < 与 > 移位状态错误),确保代 理的符号意图严格匹配已实现的字符输入。

• 渲染一致性:为了防止办公软件中的布局变化混淆视觉代理,我们将一套完整的专有字体直接注入系统字 体缓存(fc-cache)。这保证了文档呈现与其本机副本相同的方式。

• 运行时稳定性:该映像通过系统级代理配置进行了强化,以解决网络不稳定问题,并包含 xsel 和 qpdf 等 预安装的依赖项,以消除剪贴板操作和 PDF 处理期间常见的运行时错误。

## 5 通过从经验中学习不断发展的范式

为了弥合原子模仿和通才解决问题之间的差距,我们提出了通过从经验中学习的不断发展的范式。这种范式 从静态数据扩展转变为动态能力演进周期。该过程分为三个渐进阶段:监督冷启动以建立行为先验,拒绝采 样微调以通过自适应缩放来巩固成功经验,以及强化学习以纠正失败并通过交互探索复杂的动态。

## 5.1 冷启动

为了使用强大的行为先验初始化策略 πinit,我们构建了一个数据集 Dprior,其中包含展示精确执行和连贯推 理的轨迹。我们首先正式定义统一的行动和思维空间,以建立代理的结构界限,然后利用这些定义来综合和 格式化扎根的交互数据。

统一操作空间 (A)。我们实现语义动作映射来构建统一的动作空间 A = Amouse ∪Akeyboard ∪Acontrol,如附录 A 所示。我们将原始事件流分为两个主要组件:

• Physical Interaction (Amouse ∪Akeyboard):该组件包含基于坐标的鼠标事件和键盘输入。至关重要的是,为了 支持复杂的多步骤操作,我们实现了状态交互机制。通过将离散按键分解为 key_down 和 key_up 事件,该 策略可以维持复杂任务所需的活动状态(例如,按住 Shift 等修饰键进行多选)。

• Control Primitives (Acontrol):我们引入元操作来管理与物理 I/O 不同的执行流。具体来说,等待原语允许代 理处理异步 UI 渲染,而终止则充当结束任务的正式信号。

构建思维空间(Z)。为了实现可解释和稳健的决策,我们为潜在思维空间 Z 定义了一个推理模式。该模式 采用结构化格式来确保推理过程与执行逻辑严格一致:

• Goal Clarification (z0):在初始步骤(t = 0),代理需要明确解释用户的目标。这澄清了不明确的指示,并 为后续的规划过程奠定了基础。 • Observation Consistency (zobs):为了最大限度地减少幻觉,推理轨迹必须包括关键视觉元素的简明摘要。 我们在文本摘要和实际观察到的状态之间强制执行严格的语义一致性。

• Self-Verification (zcheck):在发出最终终止信号之前,系统会提示代理执行辅助交互步骤(例如检查文件状 态),以直观地确认执行结果与用户指令一致。

• Reflection and Correction (zreflect):我们利用失败的推出来纠正错误。在识别出失败轨迹中的关键错误步骤 后,我们将环境恢复到错误前的状态。为了考虑沙箱的非确定性,我们严格过滤恢复的环境和原始跟踪之 间的状态一致性。从这个有效的恢复状态,我们使用高温采样进行自我校正,以生成成功的补救路径。

• Reasoning-Augmented Termination (zT ):为了防止模型过度拟合终止标签,终止操作必须严格以前面的推 理轨迹为条件。该跟踪要求代理显式地综合视觉证据来证明任务完成的合理性,确保决策基于逻辑而不是 记忆的模式。

8

[Source page 9]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

基于这些形式化定义,我们通过在模块化框架内利用基础视觉语言模型(例如 Qwen3-VL、OpenCUA)来合 成先前的数据集 Dprior。至关重要的是,为了确保推理和行动之间的一致性,我们采用了事后推理生成策略 。将真实执行路径视为已知的未来信息,我们回顾性地生成解释观察到的动作的推理轨迹 zt,从而用连贯的 认知链增强物理轨迹。

培训细节。对于模型训练,我们将这些多匝轨迹分解为单匝样本。为了平衡信息密度和内存限制,输入上下 文仅保留最近五个步骤的完整多模式细节(屏幕截图、推理和操作),而早期历史记录被压缩为纯文本语义 操作。训练损失仅根据当前步骤的推理和行动来计算。

最后,为了保留通用基础能力,我们整合了多种通用数据,涵盖 STEM、OCR、视觉基础和基于文本的推理 。该一般数据的数量是平衡的,以匹配分解的单匝轨迹样本的规模。

定性分析。我们按照该模式合成轨迹数据。冷启动训练后,定性分析确认代理有效地掌握了原子功能,如附 录 D 所示。然而,在复杂场景中仍然存在关键的鲁棒性差距。虽然代理可以执行标准的长期工作流程,但 它在边界情况下表现出脆弱性。为了解决这些限制,我们进入下一阶段:内部化可扩展的高质量体验。

## 5.2 拒绝采样微调

拒绝采样微调 (RFT) [Ahn et al., 2024] 的目标是通过专门从高质量、成功的执行中学习来巩固代理解决任务 的能力。这个过程涉及两个关键部分:通过动态计算有效生成成功的轨迹,并对它们进行去噪以最大化信噪 比。

动态计算预算。为了在计算限制下优化高质量体验的生成,我们提出了动态计算预算。该机制不是统一分配 部署资源,而是根据代理当前每个特定任务的熟练程度调整探索预算。

我们建立了一个分层预算范围 K = {k1, . . . , kn} 与下降的成功率阈值 Λ = {τ1, . . . , τn} 配对。对于从综合引 擎 Tsyn 提取的给定任务查询 g,系统识别满足充分性条件的最佳部署预算 K∗:

K∗= ki∗ where i∗= min{i | SR(ki) ≥τi} (1)

这里,SR(ki)表示使用预算ki观察到的通过率。该策略有效地修剪了有效解决的任务,并将计算能力集中在 边界查询上,即策略表现出高方差的任务。

阶梯级去噪。尽管成功的推出展示了模型的能力,但它们通常包含显着的噪音。我们使用判断模型来分析轨 迹并掩盖冗余步骤。这种过滤对于不可行的任务尤其重要;为此,我们删除所有中间操作并严格保留推理跟 踪和最终终止=失败操作。这个过程将原始数据细化为高质量的监督,然后汇总到经验池B中。

通过这个生成和过滤管道,我们将高保真体验池 B 扩展到数万个轨迹。我们将这种特定领域的经验与通用 多模态数据的平衡语料库交织在一起,以防止灾难性遗忘。

## 5.3 强化学习

虽然 RFT 整合了代理 can 的功能,但它没有明确纠正它 does wrong 的功能。为了突破能力边界,我们使用 强化学习从失败中学习并通过在线交互进行探索。

由于状态不一致,标准轨迹级偏好优化不适合长期任务。相反,我们提出了一种以图 5 所示的 Critical Forking Points 为目标的步进级直接偏好优化策略 [Lai et al., 2024]。

因果偏差发现。给定失败的推出 τ − 和从相同或语义等效的任务中检索到的成功引用 τ + (,我们采用引用引 导诊断机制。我们将关键偏差步骤 t∗ 确定为代理的操作偏离参考的第一个时间戳,尽管环境状态在功能上 保持等效。这隔离了导致智能体离开最优解流形的特定响应 (z− t∗, a− t∗)。

9

[Source page 10]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

**图 5:双范式 DPO 概述。该过程从关键分叉点 t∗ 开始。范式 I(动作校正)建立了所选动作 (zw, aw) 相对于 被拒绝动作 (zl, al) 的偏好。范式 II(反射)解决了 t∗+ 1 处的偏离状态,优先考虑反射而不是盲目继续。 两种范式都定义了优化 DPO 损失 J (θ) 的偏好对,以最大化有效策略和无效策略之间的差距。**

![图 5](articles/a57/images/a57-005.png)

结构化偏好建设。一旦识别出关键错误(zl, al)= (z− t∗, a− t∗),我们就构建偏好对来提供全面的监督。

• 范式 I:动作修正(在步骤 t∗)。目标是用最佳选择的响应 (zw, aw) 替换被拒绝的错误 (zl, al)。我们通过 基于窗口的参考对齐(通过 VLM 语义匹配从 τ + 迁移思想和动作)或基于视觉的合成(当不存在对齐时 通过通用模型合成新痕迹)获得 (zw, aw)。

• 范式 II:反思和恢复(在步骤 t∗+ 1)。为了提高鲁棒性,我们立即解决状态 after 错误 (t∗+ 1)。我们将 智能体的盲目继续视为被拒绝的样本。对于所选样本,我们合成反射轨迹。智能体不会盲目行动,而是被 训练停止并生成推理链:(1) 观察意外的屏幕状态,(2) 制定补救计划。

优化目标。我们使用直接偏好优化 (DPO) 来优化策略 πθ。与我们的表述一致,其中策略生成推理轨迹 z 和 以历史 ht 和观察 ot 为条件的操作 a,损失函数定义为:

J (θ) = −E(ht,ot,(z,a)w,(z,a)l)∼D

� log σ � β log πθ(zw, aw|ht, ot) πref(zw, aw|ht, ot) −β log πθ(zl, al|ht, ot) πref(zl, al|ht, ot)

通过使用这些结构化偏好迭代更新策略,EvoCUA 不断扩展其能力边界,有效地将瞬态交互体验转换为稳健 的模型参数。

总之,不断发展的经验学习范式建立了一个严格的循环来增强代理的可靠性。通过协同拒绝微调来巩固基本 执行模式,并通过强化学习来纠正复杂的长尾场景中的错误,EvoCUA 迭代地将可扩展的合成经验转化为策 略参数。这种双重机制保证了智能体不仅能够在标准任务上稳定表现,而且能够显着提高跨边界条件的鲁棒 性和泛化性,从而实现更加稳定和通用的计算机使用能力。

## 6 评价

在本节中,我们对EvoCUA进行全面的实证评估。我们的分析侧重于三个关键维度:(1)在线代理能力, 评估现实环境中的长期交互; (2) Offline Grounding,评估细粒度的UI元素理解; (3)通用VLM能力,确保保 留通用多模态推理。

10

[Source page 11]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

## 6.1 实验设置

为了超越静态模仿,我们采用统一的训练过程,从轻量级冷启动阶段开始,利用大约 1k 高质量轨迹来建立 完整的动作空间和结构化推理模式。随后,模型进入将经验生成与策略细化相结合的连续迭代优化周期。在 这个不断发展的阶段,我们通过从大规模拒绝采样中收集成功的轨迹,应用阶梯级去噪,逐步扩大训练分布 ,同时通过从错误中得出的偏好学习和现实环境中的在线探索相结合来优化策略。整个过程由 pass@k 引导 的动态计算策略驱动,该策略自动将计算资源集中在更难的查询上,并为表现不佳的域合成补充数据,确保 跨迭代的持续能力增长。

我们通过对 Qwen3-VL-Thinking [Bai et al., 2025a] (8B, 32B) 和 OpenCUA [Wang et al., 2025b] (7B, 32B, 72B) 基础模型进行后训练,在不同尺度上验证我们的方法。

## 6.2 主要结果

## 6.2.1 在线代理评估

我们在 OSWorld 基准上评估 EvoCUA,该基准是开放式计算机使用任务的代表性测试平台。如表 1 所示, 我们的结果凸显了所提出方法的有效性:

• 最先进的公开重量表现。我们的主要模型 EvoCUA-32B,根据 Qwen3-VL-32B-Thinking [Bai et al., 2025a] 主干进行微调,实现了 56.7% 的成功率。这一性能确保了所有评估的开放权重模型中的最高排名。

• 显着改进和效率。 EvoCUA-32B 与之前最先进的开放模型 OpenCUA-72B (45.0%) 相比,绝对提高了 +11.7 %,并且比其基本模型提高了 +15.1%。值得注意的是,这些结果是在严格的 50 步约束下实现的,而基线 通常需要 100 步预算才能达到峰值性能,这表明我们的模型具有卓越的执行精度。

• 与封闭权重边界竞争。 EvoCUA-32B 有效缩小了与封闭重量模型的差距。最值得注意的是,它的性能比强 大的封闭权重基线 UI-TARS-2-2509 (53.1%) 高出 +3.6%。在同等步长限制下,EvoCUA-32B 与业界领先的 Claude-4.5-Sonnet(58.1%)之间的性能差距缩小至仅 1.4%。

• 扩展效率和培训优势。我们的方法的功效扩展到较小的模型规模。 EvoCUA-8B 的成功率达到 46.1%,超 过了 OpenCUA-72B 等专用 72B 参数模型。与 Step-GUI-8B [Yan et al., 2025] 的直接比较特别具有启发性: 尽管两个模型都是从相同的 Qwen3-VL-8B 主干网络初始化的,但 EvoCUA-8B 的成功率提高了 +5.9%(46. 1% vs. 40.2%)。这严格隔离了我们不断发展的经验学习范式的贡献,证实我们的数据合成和强化学习策 略从相同的基础架构中释放出更大的潜力。

## 6.2.2 离线接地和一般能力

我们在两个关键维度上评估 EvoCUA 的性能:细粒度 GUI 基础(ScreenSpot-v2 [Wu et al., 2024]、ScreenSpot -Pro [Li et al., 2025]、OSWorld-G [Xie et al., 2025])和一般多模态鲁棒性(MMMU [Yue et al., 2024]、MMMU -Pro [Yue et al., 2025]) 2025]、MathVista [Lu 等人,2024]、MMStar [Chen 等人,2024]、OCRBBench [Liu 等 人,2024])。表 2 总结了不同模型规模和骨干网的结果。

分析。根据所使用的基本模型,我们观察到不同的行为。对于 OpenCUA-72B 主干网,我们的训练后策略在 基础基准和一般基准测试中保持性能平衡或产生轻微改进(例如,在改进 OSWorld-G 的同时保留 MMMU 分数)。这种稳定性证实了当数据分布对齐时,我们的训练方法有效地保留了基础模型的知识。

相反,与 Qwen3-VL-32B-Thinking 基线相比,EvoCUA-32B 变体在特定指标上表现出性能下降,特别是在 S creenSpot-Pro 和 MMMU 上。我们将这种性能下降主要归因于数据分布和模式的差异。由于时间限制,用于 微调 EvoCUA 的通用数据集直接采用 OpenCUA-72B 变体实验。然而,该数据集是非思维的,与 Qwen3-VL-32B-Thinking 模型的基于思维的分布存在显着的不匹配。我们进一步分析了 Qwen3-VL-32B-Thinking 和 Evo CUA 在通用基准上的输出长度。结果显示,与 Qwen3-VL-32B-Thinking 相比,EvoCUA 的令牌数量显着减 少(2,514 vs 3,620),同时输出风格也发生了变化。

11

[Source page 12]

## EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

**表 1:OSWorld-Verified 基准测试的性能比较。模型按可访问性进行分类(封闭权重与开放权重)。最大步 数表示每个任务的交互预算。 EvoCUA-32B 在开放模型中实现了最先进的性能,显着优于较大的基线。**

Model Type Max Steps Success Rate (Pass@1)

Closed-Weights Models OpenAI CUA [OpenAI, 2025] Specialized 50 31.3% Step-GUI-8B [Yan et al., 2025] Specialized 100 40.2% Qwen3-VL-Flash [Bai et al., 2025a] General 100 41.6% UI-TARS-2-2509 [Wang et al., 2025a] General 100 53.1% Claude-4.5-Sonnet [Anthropic, 2025] General 50 58.1% Seed-1.8 [ByteDance Seed Team, 2025] General 100 61.9% Claude-4.5-Sonnet [Anthropic, 2025] General 100 62.9%

Open-Weights Models Qwen2.5-VL-32B-Instruct [Bai et al., 2025b] General 100 5.9% Qwen2.5-VL-72B-Instruct [Bai et al., 2025b] General 100 8.8% ScaleCUA-32B [Liu et al., 2025] Specialized 50 17.7% UI-TARS-72B-DPO [Qin et al., 2025] Specialized 50 24.6% OpenCUA-7B [Wang et al., 2025b] Specialized 100 26.6% UI-TARS-1.5-7B [Qin et al., 2025] Specialized 100 27.5% Qwen3-VL-8B-Thinking [Bai et al., 2025a] General 100 30.6% OpenCUA-32B [Wang et al., 2025b] Specialized 100 34.8% GUI-Owl-7B-Desktop-RL [Ye et al., 2025] Specialized 15 34.9% Qwen3-VL-235B-A22B Thinking [Bai et al., 2025a] General 100 38.1% Qwen3-VL-32B-Thinking [Bai et al., 2025a] General 100 41.0% OpenCUA-72B [Wang et al., 2025b] Specialized 100 45.0% EvoCUA-8B (Ours) General 50 46.1% EvoCUA-32B (Ours) General 50 56.7%

**表 2:离线接地和一般基准测试的性能比较。标有 * 的值来自其他公开报告。**

Model GUI Grounding General Multimodal Capabilities

ScreenSpot v2 ScreenSpot Pro OSWorld-G MMMU MMMU-Pro MathVista MMStar OCRBench

OpenCUA-72B 92.90* 60.80* 66.95 60.67 43.04 70.90 66.47 83.8 Qwen3-VL-8B-Thinking 90.09 46.40* 56.70* 74.10* 60.40* 81.40* 75.30* 81.9* Qwen3-VL-32B-Thinking 91.11 57.10* 64.00* 78.10* 68.10* 85.90* 79.40* 85.5*

EvoCUA-OpenCUA-72B 93.47 63.24 67.65 59.22 46.51 69.40 67.80 84.05 EvoCUA-8B 85.21 45.39 55.08 62.11 53.30 75.80 69.07 80.30 EvoCUA-32B 90.40 49.76 63.86 68.11 59.16 80.40 73.20 85.35

## 结论。 OpenCUA 主干上的一致性能验证了我们训练策略的有效性。基于 Qwen3-VL-Thinking 的变体中观察 到的性能下降主要归因于一般数据分布和模式的变化。 EvoCUA 模型的未来更新将包含升级后的基于思维 的通用数据集。这种对齐有望解决当前的差异并进一步提高模型的泛化性能。

## 6.3 消融研究

## 为了严格验证 EvoCUA 中每个组件的贡献,我们进行了广泛的消融研究。我们利用两个不同的基础模型:Q wen3-VL-32B-Thinking 和 OpenCUA-72B,来展示我们特定模块的功效和进化体验学习范式的普遍性。

## 6.3.1 EvoCUA-32B 的成分分析

## 我们采用 Qwen3-VL-32B-Thinking 作为基础检查点来剖析统一操作空间、冷启动、拒绝微调 (RFT) 和 RL 的 累积增益。如表 3 所示,进化周期的每个阶段都会产生显着的单调改进。

## 行动空间和冷启动的影响。我们首先通过受控单变量实验量化统一动作空间的影响,将标准 SFT 基线与包 含我们改进的动作定义的 SFT 变体进行比较。统一动作空间的显式表述提供了 +4.84% 的基础增益。通过进 一步

## 12

[Source page 13]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

**表 3:EvoCUA-32B 的详细消融研究。我们显示相对于前一阶段的绝对增益。 Stage Improvement (∆)**

+ Unified Action Space +4.84% + Cold Start +2.62% + RFT +3.13% + Offline DPO +3.21% + Iterative Training +1.90%

通过对合成的高质量痕迹进行冷启动训练来注入行为先验,我们观察到 +2.62% 的额外增益。这验证了以结 构化动作模式和连贯推理模式为基础的本机模型是有效的大规模经验学习的先决条件。

进化学习(RFT 和 DPO)的功效。过渡到主动学习阶段,拒绝微调(RFT)通过巩固成功经验,将性能显 着提升+3.13%。随后,通过 DPO 显式解决故障模式,我们实现了 +3.21% 的大幅改进,这凸显了学习 what not to do 与学习成功例程一样重要。至关重要的是,对整个进化周期进行额外的迭代(叠加另一轮 RFT 和 DPO)会产生进一步的 +1.90%。这种持续的增益证实了我们范式的自我维持性质,其中模型通过递归综合 和校正迭代地细化其能力边界。

## 6.3.2 OpenCUA-72B 上的通用性

为了验证我们方法的普遍性,我们将相同的范例应用于更大的 OpenCUA-72B 模型。如表 4 所示,不断发展 的体验学习范式在不同模型规模上提供了一致的收益。

**表 4:OpenCUA-72B 上的消融结果,突出了该范例在不同模型规模上的稳健性。 Stage Improvement (∆)**

+Cold Start +2.14% +RFT +3.69% +Offline DPO +3.02% +Iterative Training +1.82%

OpenCUA-72B 上的结果与我们在 Qwen3-VL 上的发现相呼应,其中 DPO (+3.02%) 和 RFT (+3.69%) 提供了 强大的贡献。有趣的是,我们观察到纯 RFT(堆叠 3 轮,没有显式冷启动)实现了 +8.12% 的显着增益,如 表 5 所示。这表明,通过足够强大的基础模型,即使没有显式的事先注入,合成引擎和可扩展的交互基础设 施本身也可以推动大规模的能力改进。另外,OpenCUA-72B采用标准的pyautogui格式。该操作空间本身支 持有状态操作(例如shift+单击)并且没有明显的功能缺陷。

## 6.4 尺度分析

我们通过分析不同 Pass@k 值、最大推理步骤和数据量的性能增益 (∆%) 来研究 EvoCUA 的可扩展性。

使用 Pass@k 进行扩展。在图 6a 中,EvoCUA 在所有 Pass@k 指标上都保持了相对于基本模型 (Qwen3-VL-T hinking) 的一致性能领先优势。如图 6a 所示,32B 模型保持正增益,在 k = 16 处达到 +4.93% 的峰值,即使 在较高的 k 值下也保持显着优势。这种一致的差距表明,我们优化动作空间和推理先验的训练策略从根本上 提高了模型的性能上限。

使用最大步数进行缩放。在图 6b 中,我们观察到随着最大步数限制的增加,性能稳步提高。将推理能力从 15 步增加到 50 步可以带来持续的收益,32B 模型比基线提高了 +16.25%。超过 50 步时,改进速度会放缓, 这主要是由于当前训练分布中超过 50 步的轨迹稀缺。

13

[Source page 14]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

体验扩展。我们对 RFT 进行了经验扩展实验。具体来说,我们对 OpenCUA-72B 模型的早期迭代进行了消 融研究,省略了冷启动和 dpo 阶段,专门关注多轮 RFT。如表 5 所示,相对于基线的性能增益如下:

• Round 1:对 20k 样本进行独立训练可产生 +2.61 pp 增益。

• Round 2:对 226k 样本进行迭代训练,从第 1 轮检查点初始化,将增益增加到 +6.79 pp。

• Round 3:基于从 3 次 RFT 迭代聚合的 100 万个样本来训练 OpenCUA-72B,实现了 +8.12 pp 的改进。

我们的分析强调了数据规模、离策略分布和信噪比 (SNR) 之间的关键权衡。随着模型能力随着规模的扩大 而提高,对噪声的容忍度会降低,从而为现有迭代方法带来瓶颈。然而,至关重要的是,只要数据质量、政 策一致性和信噪比得到有效优化,我们仍然有信心进一步扩大规模是可以持续的。

环境不确定性和评估。区分 Pass@k 在代理任务中与标准 LLM 基准中的作用至关重要。在传统的文本生成 中,“环境”(提示)是静态的、确定性的;因此,Pass@k 仅衡量模型内部容量的多样性。相反,GUI 环 境引入了固有的环境随机性。系统延迟、网络波动和较小的渲染变化等因素意味着相同的动作序列可能会产 生不同的状态转换。因此,在这种情况下,Pass@k 具有双重目的:它不仅评估模型的生成多样性,还评估 其对环境噪声的鲁棒性。我们观察到,即使采用确定性采样(温度=0),成功率也会因这些系统扰动而表现 出差异。这一发现凸显了纯数据扩展的一个关键限制。为了实现人类水平的可靠性,未来的研究必须优先考 虑环境扩展——扩大环境多样性和对动态不确定性进行建模,以确保现实世界系统的稳健性。

2

4

6

+4.55% +4.93%

+2.39% +2.99% +2.35%

+4.21%

+4.65% +4.37%

+3.74% +3.43%

a

in

(∆ %

)

EvoCUA-32B - Qwen3-VL-32B-Thinking

EvoCUA-8B - Qwen3-VL-8B-Thinking

5

10

15

20

Baseline

+10.71%

+16.25% +17.36%

+7.58%

+10.25% +10.84%

a

in

(∆ %

)

EvoCUA-32B - EvoCUA-32B (Step 15)

EvoCUA-8B - EvoCUA-8B (Step 15)

**图 6:EvoCUA 模型的性能分析。 (a) 在不同的 Pass@k 指标上对基本模型进行了改进。图例表示所使用的特 定骨干模型。 (b) 通过增加最大推理步骤来扩展性能。图例表示相对于步骤 15 基线的性能增益。 32B模型 显示出明显更强的扩展能力。**

![图 6](articles/a57/images/a57-006.png)

**表 5:RFT 上的体验扩展结果。绝对增益都是相对于基线的。 Stage Data Size Gain (∆%)**

RFT Round 1 20k +2.61 RFT Round 2 226k +6.79 RFT Round 3 1M +8.12

14

[Source page 15]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

## 6.5 讨论

根据总计超过 100 万加速器小时的一千多个单独实验,我们将有关本机计算机使用代理的训练动态的观察结 果分为四个关键维度。

1. 体验的双重性。我们的分析表明,成功轨迹和失败轨迹之间的信噪比存在根本差异,因此需要不同的处理 策略。

• Success trajectories: 该模型生成的轨迹代表已知的知识,其特征是低噪声但信息增益有限。虽然最终结果 是正确的,但阶梯级冗余构成了主要的噪声源。如果不对这些低效步骤进行积极过滤,模型就会变得脆弱 ,导致诸如动作混叠(为单个状态输出冲突的动作)和循环重复(无休止地单击相同坐标)等现象。因此 ,有效的滤波是多轮拒绝采样微调的先决条件。

• Failure trajectories: 相反,故障轨迹是高噪声但高信息量的。它们描绘了模型的功能边界并包含当前策略 无法处理的极端情况。虽然原始故障数据对于直接学习来说噪音太大,但识别关键错误步骤可以构建偏好 对。这将失败的尝试转化为边界对齐的高价值来源。

2. 基本约束和初始化。初始化阶段极大地影响智能体的潜在性能。

• Completeness of action space: 全面定义行动空间是先决条件。缺少高效操作(例如三次单击、基于班次的 快捷方式)会导致特定任务(例如复杂的电子表格编辑)实际上无法解决。与正确的初始定义相比,事后 添加操作空间的效率较低。

• Pattern-centric cold start: 冷启动阶段应优先考虑模式多样性而不是数据量。我们观察到,轻量级冷启动足 以建立潜在的对齐——使动作空间接地并稳定输出格式。严重的冷启动通常会产生较高的监督指标,但会 创建一个稍后难以细化的检查点。轻量级初始化,然后是严格的拒绝采样和偏好优化,始终如一地产生卓 越的最终性能。

3.迭代优化的动力学。计算机使用任务本质上是长期的,通常需要数十次交互轮次。为此进行优化需要严格 遵守特定的动态属性。

• The on-policy imperative: 我们强调在迭代学习期间严格使用策略数据的必要性。我们假设离策略数据扰乱 了监督过程中建立的优化向量的主方向。一旦模型的权重由于分布变化而偏离最优流形,恢复正确的优化 路径在计算上就变得令人望而却步。

• Termination asymmetry: 终止动作的分布是最关键的控制变量。我们观察到明显的不对称性:模型在失败识 别上快速收敛,而识别成功则需要仔细校准阳性样本的密度。成功信号过度集中会导致过早终止,而缺陷 会阻止代理停止。

• Self-correction and future potential: 为了减少长期任务中的错误积累,我们利用专注于状态检查和反射的偏 好优化。通过针对代理无法感知错误的步骤,我们增强了鲁棒性。这些改进表明逻辑演化是向在线强化学 习的过渡,其中先进的学分分配机制可以进一步优化复杂、多步骤环境中的性能。

4. 可视化驱动的诊断和迭代。我们认为,在长期任务中实现 SOTA 性能需要的不仅仅是算法的新颖性;它需 要透明的调试基础设施。我们开发了一套全面的轨迹分析和可视化工具,作为我们进化周期的“眼睛”。这 些工具在三个关键阶段发挥了关键作用:

• Quality Assurance for Synthesis:它们使我们能够将合成样本及其真实状态可视化,从而能够在合成引擎中 的“幻觉验证器”或可执行逻辑错误污染训练池之前快速识别它们。

• Cold-Start Data Construction:通过视觉对比不同基础模型的轨迹特征,我们确定了优越的推理模式和动作 序列。这指导了我们高质量冷启动数据集的管理,确保代理学习稳健的行为先验,而不是嘈杂的模仿。

15

[Source page 16]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

• Failure Analysis for Refinement:我们的 Pass@k 差异分析工具聚合同一查询的成功和失败轨迹。这种精细的 比较帮助我们查明特定的故障模式——例如坐标漂移或推理-动作不一致——直接通知我们的步骤级策略优 化的设计,以纠正这些特定的弱点。

## 7 在线代理强化学习的未来工作

具有可验证奖励的强化学习(RLVR)[Guo et al., 2025]已成为提高模型可靠性、泛化性和性能的关键框架。 在此基础上,我们未来的工作旨在探索基于 GUI 的代理任务中的在线代理强化学习。受时间限制,我们还 没有进行足够的模型训练和全面的基准评估。因此,本节的后续部分将首先对训练与推理差异问题进行深入 分析,然后讨论未来的研究方向以推进这项工作。

轨迹级训练算法中的训练与推理差异 GRPO [Shao et al., 2024] 等训练算法已被证明在广泛的推理任务中有效 。这些算法收集单个查询的一组轨迹,计算轨迹组内的优势函数,并在轨迹粒度上进行训练。然而,轨迹级 训练会导致 GUI 任务中训练与推理的差异。在推出阶段,GUI模型并不保留所有完整的上下文信息,而只保 留最近步骤的完整信息(包括屏幕截图、推理和动作),而早期的历史信息被压缩为纯文本语义动作。如果 直接使用最后一步的轨迹进行训练,模型将无法学习中间步骤的监督信号。

步骤级策略优化为了解决轨迹级训练中的训练与推理差异,我们提出了步骤级策略优化(STEPO),这是一 种简单而有效的策略优化算法。

对于长度为 T 的轨迹 τ ,每个步骤 t ∈{1, 2, . . . , T} 包含 Kt 个标记。我们将步骤 t 中的第 k 个标记表示为 xt,k (k ∈{1, 2, ..., Kt}),步骤 t 的完整标记序列由 xt = (xt,1, xt,2, . . . , xt,Kt) 表示。对于轨迹集合 T = {τ1, τ2, . . . , τn},第i条轨迹中步骤t的位置k处的标记表示为xi,t,k。

对于每个问题 q,与 GRPO 类似,STPO 对一组 G 轨迹 {τ1, τ2, . . . , τn} 进行采样,并计算轨迹组内的优势:

ˆAi = Ri −mean({Rj}G j=1) std({Rj}G j=1) (3)

其中Ri表示轨迹τi的奖励。随后,将每条轨迹τi对应的优势值ˆAi统一分配给该轨迹包含的所有步骤,即:

ˆAi,t = ˆAi/Ti, t ∈{1, 2, . . . , Ti}, (4)

其中 Ti 表示轨迹 τi 中包含的步数。同一步骤内的所有代币共享该步骤对应的优势值Ai,t。在此基础上,我们 使用所有阶梯级样本进行模型训练。所提出算法的优化目标可以表示为:

J STEPO(θ) = E[q ∼P(Q), {τi}G i=1 ∼πθold(T |q)]

## 1 G

G �

i=1

Ti �

t=1

## 1 Kt

Kt �

k=1 {min[ri,t,k(θ) ˆAi,t, clip(ri,t,k, 1 −εlow, 1 + εhigh) ˆAi,t] −βDKL(πθ∥πref)}, (5)

在哪里

ri,t,k(θ) = πθ(τi,t,k|q, τi,t,<k) πθold(τi,t,k|q, τi,t,<k), (6)

表示重要性采样率。 ε表示裁剪参数,DKL表示KL惩罚项,β控制KL散度正则化。该策略通过将一条轨迹的 优势值统一分配到其包含的所有步骤,实现了两个核心优化效果:一是驱动优势值高的轨迹以更少的步骤完 成任务,从而减少冗余的执行步骤;其次,提示低优势值轨迹扩大探索步数,从而提高任务完成率。通过步 级策略优化机制,STPO可以有效规避训练与推理差异问题。

16

[Source page 17]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

实验与分析为了阐明训练推理差异的影响并验证STPO的有效性,我们在OpenCUA-32B模型上进行在线强化 学习训练。如图7所示,STPO的训练性能明显优于使用最终轨迹训练的GRPO,这充分证实了STPO的有效性 。

**图7:图中所示的值分别表示两种方法的16次平均得分。**

![图 7](articles/a57/images/a57-007.png)

然而,STPO 面临着训练成本高的问题,因为政策模型的更新次数大幅增加。因此,我们假设不同训练阶段 对步骤级训练的要求可能并不统一,仅训练特定关键步骤也可能获得与训练所有步骤相当的性能。未来,我 们将探索扩大在线强化学习规模和开发更有效的强化学习训练方案等方向。

## 8 相关工作

基础 VLM 和计算机使用能力。大型视觉语言模型 (VLM) 的发展迅速,可以支持复杂的代理任务。专有的前 沿模型,最著名的是 Claude 4.5 Sonnet [Anthropic,2025] 和 Seed 1.8 [ByteDance Seed Team,2025],已经设 定了行业标准,展示了人类在零样本指令跟踪和长期规划方面的熟练程度。在开放权重领域,Qwen3-VL [B ai et al., 2025a] 已成为强大的骨干网,引入了下一代动态分辨率和增强的 OCR 功能。 EvoCUA 直接构建在 Q wen3-VL 架构之上,通过专门的进化后训练课程对其进行增强,以超越通用预训练限制。

多面手 GUI 代理和基准。为了评估在线代理的性能,OSWorld [Xie et al., 2024] 作为主要测试平台。 OpenC UA [Wang et al., 2025b] 利用 AgentNet 数据集建立了关键基础,而 UI-TARS-2 [Wang et al., 2025a] 和 Step-GU I [Yan et al., 2025] 等最先进的成果分别利用了多轮 RL 和逐步视觉推理。与这些大量演示的方法不同,EvoC UA 利用自主合成、可验证的经验来降低注释成本,同时在 OSWorld 排行榜上实现卓越的性能。

视觉基础和行动执行。精确的 GUI 基础仍然是本地计算机使用的基石。 Aguvis [Xu et al., 2024] 等早期方法 奠定了基础,而 ShowUI [Lin et al., 2025] 和 UGround [Gou et al., 2024] 等最新模型专门针对高分辨率布局优 化了视觉-语言-动作架构。 EvoCUA 结合了来自这些接地专用架构的见解,在高级规划优化之前建立强大的 执行原语。

从模仿到从经验中学习。训练范式正在从行为克隆(BC)转向强化学习(RL)。虽然 PPO [Schulman et al., 2017] 等标准算法已成功适应 UI-TARS-2 [Wang et al., 2025a] 的多轮 GUI 交互,但最近的研究重点是激励推 理能力。这一转变是由 DeepSeek-R1 [Guo et al., 2025] 和 DeepSeekMath [Shao et al., 2024] 率先提出的,它引 入了可验证奖励的强化学习 (RLVR) 范式。他们证明了强化学习可以隐式验证复杂的推理链,而无需密集的 过程监督。随后,冯等人。 [Feng et al., 2025] 提出了 Group-in-Group 优化来稳定这种训练,而Zhang et al. [ 张等人,

17

[Source page 18]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

2025]通过无奖励的“早期体验”探索学习。 EvoCUA 通过可验证的合成引擎解决数据稀缺瓶颈,从而推动 了这一方向,该引擎可自动生成可扩展的、经过地面实况验证的合成数据。这个基础使我们能够通过从经验 中学习来不断发展范式,这是一个自我维持的循环,通过大规模拒绝采样和对可验证的合成轨迹的偏好学习 来迭代地增强代理的能力。

## 9 结论

在这项工作中,我们提出了 EvoCUA,这是一种通过从经验中学习不断发展的范式开发的本机计算机使用代 理。通过将可验证的合成与可扩展的交互基础设施集成,我们展示了将合成计算转换为高质量训练信号的功 效。 OSWorld 基准的实证评估验证了这种方法,EvoCUA 的成功率达到 56.7%,在开放权重模型中建立了 新的最先进水平。

尽管取得了这些进步,当前的开放模型与领先的封闭权重系统或人类水平的可靠性之间仍然存在性能差距。 这种差异凸显了仅从合成痕迹进行离线学习的局限性。为了解决这个问题,我们对在线强化学习的初步调查 发现,积极的环境互动是进一步改进的关键驱动力,奖励积累的持续上升趋势就证明了这一点。未来的工作 将集中于系统地扩展这一在线进化边界,旨在弥合剩余的差距并实现完全自主的计算机使用能力。

18

[Source page 19]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

## 致谢

我们衷心感谢开源社区为计算机使用代理领域做出的重大贡献。我们特别感谢 OpenCUA 和 OSWorld 的核心 作者 Xinyuan Wang 和 Tianbao Xie,他们富有洞察力的讨论、宝贵的评估反馈以及整个项目的持续支持。他 们的开创性工作极大地启发并推进了我们的研究。我们致力于回馈社区,并将继续开源我们的研究以推动该 领域的发展。

我们还要感谢下面列出的同事和家人。我们衷心感谢他们在整个项目过程中给予的持续支持、鼓励和有益的 讨论。列表按名字的字母顺序排列:

陈高道润潘 家辉王江科 范家荣史克 峰张如梅李 文龙朱文龙

薛佳史学智 曹颖欧阳业 瑞孙玉超朱 雨飞张雨伟 蒋

19

[Source page 20]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

## 参考

白帅、蔡宇轩、陈瑞哲、陈克勤、陈雄辉、程泽森、邓良浩、丁伟、高昌、葛春江、葛文斌、郭志方、黄启 东、黄杰、黄飞、惠斌源、姜树桐、李兆海、李明生、李梅、李开新、林子成、林俊阳、刘学静、刘家伟、 刘成龙、刘洋、刘大一恒、刘世轩、陆敦杰、罗瑞林、吕晨旭、门锐、孟令辰、任宣城、任兴章、宋思波、 孙宇冲、唐军、涂建红、万建强、王鹏、王鹏飞、王秋月、王雨轩、谢天宝、徐逸恒、徐海洋、徐进、杨志 波、杨明坤、杨建新、安阳、余博文、费张、张航、张曦、郑博、钟虎门、周敬仁、周范、周静、朱远志和 朱克。 Qwen3-vl技术报告。 arXiv preprint arXiv:2511.21631,2025a。

字节跳动种子团队。种子1.8。 https://github.com/ByteDance-Seed/Seed-1.8/,2025。GitHub 存储库。 王浩明,邹浩阳,宋华通,冯家占,方俊杰,卢俊廷,刘龙翔,罗勤宇,梁世豪,黄世爵,等。 Ui-tars-2 技 术报告:通过多轮强化学习推进 gui 代理。 arXiv preprint arXiv:2509.02544,2025a。

王新元、王博文、卢敦杰、杨俊林、谢天宝、王俊丽、邓嘉琪、郭小乐、徐一恒、陈亨利吴等。 Opencua: 计算机使用代理的开放基础。 arXiv preprint arXiv:2508.09123,2025b。谢天宝,张丹阳,陈继轩,李晓川 ,赵思恒,曹瑞生,Toh J Hua,周军成,Dongchan Shin,Fangyu Lei,等。 Osworld:对真实计算机环境中 开放式任务的多模式代理进行基准测试。 Advances in Neural Information Processing Systems,37:52040–52094 ,2024。莱斯利·帕克·凯尔布林、迈克尔·L·利特曼和安东尼·R·卡桑德拉。在部分可观察的随机域中进行规划 和行动。 Artificial intelligence, 101(1-2):99–134, 1998。葛涛、陈鑫、王晓阳、于殿、米海涛、于东。使用 1,0 00,000,000 个角色扩展合成数据创建。 arXiv preprint arXiv:2406.20094,2024。Shunyu Yao、Jeffrey Zhao、D ian Yu、Nan Du、Izhak Shafran、Karthik R Narasimhan 和 Yuan Cao。 React:在语言模型中协同推理和行动 。 The eleventh international conference on learning representations,2022 年。Yuhao Yang、Zhen Yang、Zi-Yi D ou、Anh Nguyen、Keen You、Omar Attia、Andrew Szot、Michael Feng、Ram Ramrakhya、Alexander Toshev 等。 Ultracua:具有混合动作的计算机使用代理的基础模型。 arXiv preprint arXiv:2510.17790,2025。Janice Ahn、Rishu Verma、Renze Lou、Di Liu、Rui Zhu 和 Wenpeng Yin。用于数学推理的大型语言模型:进展和 挑战。 arXiv preprint arXiv:2402.00157,2024。赖鑫、田卓涛、陈玉康、杨森桥、彭相如和贾佳雅。 Step-dp o:LLMS长链推理的逐步偏好优化。 arXiv preprint arXiv:2406.18629,2024。严浩龙,王佳,黄鑫,沉叶青 ,孟紫阳,范志敏,谭凯军,高金,史烈宇,米杨,等。 Step-gui技术报告。 arXiv preprint arXiv:2512.15431 ,2025。OpenAI。计算机使用代理 (cua)。 https://openai.com/index/computer-using-agent/,2025 年。访问时 间:2025 年 10 月 1 日。人为的。介绍克劳德十四行诗 4.5。 https://www.anthropic.com/news/claude-sonnet-4-5,2025 年。访问时间:2025 年 10 月 31 日。白帅、陈克勤、刘雪晶、王嘉琳、葛文斌、宋思波、党凯、王 鹏、王世杰、唐军、钟虎门、朱远志、杨明坤、李兆海、万建强、王鹏飞、丁伟、付哲人、徐一恒、叶家波 、张曦、谢天宝、程泽森、张航、杨志博、徐海洋和林俊阳。 Qwen2.5-vl技术报告。 arXiv preprint arXiv:2502.13923,2025b。刘朝阳、谢晶晶、丁子辰、李泽浩、杨博文、吴振宇、王学慧、孙 秋实、刘石、王伟云、叶胜龙、李庆云、董轩、余悦、陆晨宇、莫云翔、姚岩、田泽跃、张晓、黄元、刘益 谦、苏伟杰、罗根、岳翔宇、齐碧清、陈凯、周博文、乔宇、陈奇峰、王文海. Scalecua:使用跨平台数据扩 展开源计算机使用代理。 2025。网址 https://github.com/OpenGVLab/ScaleCUA。秦宇佳,叶一宁,方俊杰, 王浩明,梁世豪,田世佐,张俊达,李家豪,李云欣,黄世爵,等。 Ui-tars:开创了与本机代理的自动化 G UI 交互。 arXiv preprint arXiv:2501.12326,2025。叶佳波,张曦,徐海洋,刘浩伟,王俊阳,朱兆庆,郑紫 薇,高飞宇,曹俊杰,陆正熙,等。 Mobile-agent-v3:GUI 自动化的基础代理。 arXiv preprint arXiv:2508.15144,2025 年。

20

[Source page 21]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

吴志勇,吴振宇,徐方志,王一安,孙秋实,贾成友,程侃志,丁子辰,陈立恒,梁浦浦,等。 Os-atlas: 通用 GUI 代理的基础操作模型。 arXiv preprint arXiv:2410.23218,2024。李凯欣、孟紫阳、林宏展、罗紫阳 、田雨辰、马晶、黄志勇和蔡达成。 Screenspot-pro:GUI 接地,适合专业高分辨率计算机使用。在 Workshop on Reasoning and Planning for Large Language Models,2025 年。URL https://openreview.net/forum?i d=XaKNDIAHas。谢天宝、邓嘉琪、李晓川、杨俊林、吴浩源、陈继轩、胡文静、王新源、徐宇辉、王泽坤 、徐一恒、王俊丽、Doyen Sahoo、余涛和熊才明。通过用户界面分解和合成扩展计算机使用基础,2025 年 。URL https://arxiv.org/abs/2505.13227。岳翔、倪远生、张凯、郑天宇、刘若琪、张戈、塞缪尔·史蒂文斯、 蒋东福、任伟明、孙宇轩、魏丛、于波涛、袁瑞斌、孙仁良、尹明、郑博远、杨珍珠、刘一波、黄文浩、孙 欢、苏宇和陈文虎。 Mmmu:专家 agi 的大规模多学科多模式理解和推理基准,2024 年。URL https://arxiv.o rg/abs/2311.16502。岳翔、郑天宇、倪元生、王宇波、张凯、童胜邦、孙宇轩、于伯涛、张戈、孙欢、苏宇 、陈文虎和 Graham Neubig。 Mmmu-pro:更强大的多学科多模式理解基准,2025 年。URL https://arxiv.org/a bs/2409.02813。卢潘、Hritik Bansal、托尼·夏、刘家成、李春园、Hannaneh Hajishirzi、程浩、张凯伟、米歇 尔·加利和高剑锋。 Mathvista:评估视觉环境中基础模型的数学推理,2024 年。URL https://arxiv.org/abs/231 0.02255。陈林、李劲松、董晓义、张潘、臧宇航、陈泽慧、段浩东、王嘉琪、乔宇、林大华和赵峰。我们是 否走在评估大型视觉语言模型的正确道路上?,2024 年。URL https://arxiv.org/abs/2403.20330。刘玉良、张 莉、黄明欣、杨彪、于雯雯、李春媛、尹旭成、刘成林、金连文和白翔。 Ocrbench:探讨大型多模式模型中 ocr 隐藏的秘密。 Science China Information Sciences,67(12),2024 年 12 月。ISSN 1869-1919。 doi:10.100 7/s11432-024-4235-6。网址http://dx.doi.org/10.1007/s11432-024-4235-6。郭大亚、杨德建、张浩伟、宋俊晓、 张若宇、徐润新、朱启豪、马世荣、王培毅、毕晓等。 Deepseek-r1:通过强化学习激励 llms 的推理能力。 arXiv preprint arXiv:2501.12948,2025。邵志宏,王培毅,朱启浩,徐润鑫,宋俊晓,毕晓,张浩伟,张明 川,李YK,吴阳,等。 Deepseekmath:在开放语言模型中突破数学推理的极限。 arXiv preprint arXiv:2402.03300,2024。徐一恒、王泽坤、王俊丽、陆敦杰、谢天宝、Amrita Saha、Doyen Sahoo、 Tao Yu 和 Caiming Xiong。 Aguvis:用于自主 GUI 交互的统一纯视觉代理。 arXiv preprint arXiv:2412.04454 ,2024。Kevin Qinghong Lin、Linjie Li、Difei Taka、Zhengyuan Yang、Shiwei Wu、Zechen Bai、Stan Weixia n Lei、Lijuan Wang 和 Mike Cheng Shou。 Showui:一种 GUI 视觉代理的视觉-语言-动作模型。 Proceedings of the Computer Vision and Pattern Recognition Conference,第 19498–19508 页,2025。Boyu Gou 、Ruohan Wang、Boyuan Cheng、Yanan Xie、Cheng Chang、Yiheng Shu、Huan Sun 和 Yu Su。像人类一样浏 览数字世界:GUI 代理的通用视觉基础。 arXiv preprint arXiv:2410.05243,2024 年。约翰·舒尔曼、菲利普· 沃尔斯基、普拉富拉·达里瓦尔、亚历克·雷德福德和奥列格·克里莫夫。近端策略优化算法。 arXiv preprint arXiv:1707.06347,2017。冯朗,薛正海,刘廷聪,安波。 LLM 代理培训的组内策略优化。 arXiv preprint arXiv:2505.10978,2025。张凯,陈向超,刘波,薛天赐,廖泽一,刘志涵,王希耀,宁雨婷, 陈兆润,付晓涵,等。代理通过早期经验进行学习。 arXiv preprint arXiv:2510.08558,2025 年。

21

[Source page 22]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

## 统一的行动空间

下表详细介绍了 EvoCUA 中实现的统一本机操作空间 A。代理通过使用特定操作及其相应参数调用computer _use 函数来与环境交互。

**表 6:EvoCUA 本机操作空间的详细定义 Category Action Primitive Description Required Arguments**

## Keyboard

key Performs a key press and release sequence on the specified keys. keys (array)

key_down Presses and holds the specified key(s). Used for stateful operations (e.g., holding Shift). keys (array)

key_up Releases the specified key(s) in reverse order. keys (array) type Types a string of text on the keyboard. text (string)

## Mouse

mouse_move Moves the cursor to the specified pixel coordinates. coordinate (x, y) left_click Clicks the left mouse button at the specified coordinates. coordinate (x, y) right_click Clicks the right mouse button at the specified coordinates. coordinate (x, y) middle_click Clicks the middle mouse button at the specified coordi-nates. coordinate (x, y)

double_click Double-clicks the left mouse button at the specified coor-dinates. coordinate (x, y)

triple_click Triple-clicks the left mouse button (useful for text selec-tion). coordinate (x, y)

left_click_drag Clicks and drags the cursor to the target coordinates. coordinate (x, y) scroll / hscroll Performs a vertical or horizontal scroll. pixels (number)

Control wait Pauses execution for a specified duration to allow UI ren-dering. time (number)

terminate Terminates the current task and reports the final status. status ("success"|"failure")

## B 冷启动:事后推理生成

为了为监督冷启动阶段构建高质量数据,我们将原始物理交互痕迹转换为通过显式认知链增强的训练样本。 我们采用事后推理生成策略来实现这一目标。通过将真实执行路径视为已知的未来信息,我们利用通用模型 来回顾性地生成解释观察到的动作的推理轨迹(zt),从而在认知和执行之间建立因果关系。

生成过程由一系列上下文感知提示模板驱动,这些模板强制执行我们的思维空间 (Z) 中定义的结构模式。根 据执行阶段,生成逻辑适应如下:

1. 目标明确 (z0) 在轨迹的初始步骤 (t = 0),推理生成的重点是解决歧义并建立全局计划。

• 上下文:一般模型提供用户指令、初始屏幕截图和第一个可执行代码块。

• 生成逻辑:我们利用一个特定的模板来强制执行第一人称视角。在证明所采取的具体行动的合理性之前, 模型必须明确说明当前的环境状态、阐明任务目标并阐明高级计划(例如“I need to open the browser to search for...”)。这确保了后续的物理执行以明确的意图为基础。

2. 观察一致性(zobs)对于中间步骤,目标是保持视觉观察和推理轨迹之间的语义一致性。

• 上下文:模型分析从先前状态到当前状态的转变。

• 生成逻辑:提示指示模型识别环境中的 “What changed” 并解释 “Why this action is needed” 以推进工作流 程。

22

[Source page 23]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

• 语义抽象:为了防止过度拟合特定的屏幕分辨率,提示明确限制生成以避免提及原始像素坐标。相反,模 型被引导以语义方式描述目标 UI 元素(例如,“Click on the ‘File’ menu”而不是“Click at (100, 200)” ),确保推理对于布局变化保持稳健。

3. 反射和纠正(zreflect) 对于涉及错误恢复(“恢复”跟踪)的轨迹,我们实现了专门的反射机制。

• 上下文:当处理从故障中恢复的轨迹段时,合成引擎将特定的analysis_reason(先前故障的根本原因)注 入到提示上下文中。

• 生成逻辑:模型强制以专用标题开始思维追踪:“Reflection:”。它必须回顾性地分析失败(例如,“ Reflection: I realize that my previous attempt to click the icon failed because...”)。

• 自修正:经过反思,模型必须自然地过渡到修正计划(例如“Now I will try a different approach...”),有 效地将自修正的逻辑内化到训练数据中。

4. 推理增强终止 (zT) 为了减少过早或延迟停止的情况,终止操作以严格的视觉验证过程为条件。

• 背景:生成是在轨迹的最后一步触发的。

• 生成逻辑:需要通用模型来根据初始指令评估最终屏幕截图。它必须生成推理跟踪,在发出最终终止信号 之前提供任务完成(或失败)的视觉证据。这确保了智能体的终止决策基于逻辑验证而不是记忆的轨迹长 度。

算法 1 事后推理生成

Input: Instruction g; Raw Trajectory τ = {(ot, at)}T t=0; Error Context cerr (optional, for resume traces) Output: Reasoning Traces Z = {zt}T t=0 1: Z ←∅ 2: hprev ←∅ ▷Initialize interaction history 3: for t ←0 to T do 4: prompt ←NULL 5: if t = 0 then ▷Phase 1: Initialization 6: if cerr ̸= NULL then 7: ▷Trigger Reflection Mechanism for error recovery 8: prompt ←CONSTRUCTREFLECTPROMPT(g, cerr, o0, a0) 9: else 10: ▷Standard Goal Clarification 11: prompt ←CONSTRUCTGOALPROMPT(g, o0, a0) 12: end if 13: else if t = T then ▷Phase 3: Termination 14: ▷Reasoning-Augmented Termination Verification 15: prompt ←CONSTRUCTTERMPROMPT(g, hprev, oT ) 16: else ▷Phase 2: Intermediate Execution 17: ▷Ensure Observation Consistency 18: prompt ←CONSTRUCTOBSPROMPT(g, hprev, ot, at) 19: end if 20: ▷Query General Model 21: zt ←GeneralLLM(prompt) 22: Z ←Z ∪{zt} 23: hprev ←hprev ∪{(zt, at)} 24: end for 25: return Z

23

[Source page 24]

EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

## DPO 的 C 算法

在本节中,我们将介绍步进级直接偏好优化(DPO)的算法实现。该方法重点关注两个核心过程:关键错误 识别和偏好对构建。算法 2 详细介绍了我们如何从故障轨迹中识别关键分叉点,并为“行动校正”和“反思 ”构建配对数据。

## Algorithm 2 Step-Level DPO Pair Construction

Input: Target Trajectory Ttgt (Failure Case), Reference Trajectory Tref (Success Case) Input: VLM M (for alignment and synthesis) Output: DPO Dataset Ddpo 1: ▷Step 1: Error Identification 2: E ←AnalyzeErrorSteps(Ttgt, Tref) 3: Ddpo ←∅ 4: for each error step index t in E do 5: ▷Extract context from the failure trajectory 6: ot, arejected ←GetStateAndAction(Ttgt, t) 7: ▷Step 2: Critical Forking Point Discovery 8: Saligned ←None 9: for k ←t −w to t + w do 10: oref, aref ←GetStateAndAction(Tref, k) 11: if CheckAlignment(M, ot, arejected, aref) is True then 12: Saligned ←NormalizeCoords(aref, ot) 13: break 14: end if 15: end for 16: if Saligned ̸= None then 17: ▷Step 3: Construct Paradigm I (Correction) 18: zenhanced ←M.SynthesizeThought(ot, Saligned) 19: τchosen ←(zenhanced, Saligned) 20: Ddpo.add({state : ot, chosen : τchosen, rejected : arejected}) 21: ▷Step 4: Construct Paradigm II (Reflection) 22: if t + 1 < Length(Ttgt) then 23: onext, ablind ←GetStateAndAction(Ttgt, t + 1) 24: ▷Observe Error →Stop →Plan 25: zreflect ←M.GenerateReflection(onext, arejected, Saligned) 26: τchosen_ref ←(zreflect, Saligned) 27: Ddpo.add({state : onext, chosen : τchosen_ref, rejected : ablind}) 28: end if 29: end if 30: end for 31: return Ddpo

## D 轨迹分析和可视化

为了对代理行为进行精细诊断并严格验证我们综合生成的体验的质量,我们开发了 EvoCUA 轨迹检查器。 该可视化系统允许我们检查代理的视觉观察 (ot)、内部推理跟踪 (zt) 和可执行代码操作 (at) 之间的逐帧对齐 情况。

我们使用电子表格领域的代表性合成任务来说明该系统的实用性: "Find the greatest value per row and place it in Column G." 这个长期任务可作为严格的测试平台,用于验证我们的合成引 擎的逻辑一致性。图 8 展示了这些关键时间戳的可视化。

24

[Source page 25]

## EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

(a) 第 1 步:明确目标 (t = 1)。检查员可视化初始状态。推理面板显示代理对指令的明确解释(“找到最大的值......将其 放入 G 列”),验证我们的合成数据中的目标基础机制。

(b) 第 2 步:文本输入 (t = 1)。该系统捕获从计划到执行的过渡。代理的推理(“输入‘Max’...”)与生成的原子动作 序列(按(‘M’)、按(‘a’)、按(‘x’))完全一致。

**图 8:合成轨迹的可视化(第一部分)。 EvoCUA 轨迹检查器验证合成训练数据的逻辑一致性: (a) 用户指 令和代理规划之间的明确一致性; (b) 推理和原子键盘动作之间的精确对应。**

![图 8](articles/a57/images/a57-008.png)

## 25

[Source page 26]

## EvoCUA: Evolving Computer Use Agents via Learning from Scalable Synthetic Experience

## ...

(c) 步骤 9:状态交互 (t = 9)。该视图验证了 Unified Action Space。合成地面实况需要有状态操作(Shift-Select)。检查 员确认代理正确执行了 key_down:shift → click → key_up:shift 序列。

(d) 步骤 15:验证终止 (t = 15)。最终帧验证 Reasoning-Augmented Termination 模式。该工具强调代理会生成视觉证据( “我可以看到...最大列...计算”)来证明成功终止状态的合理性。

**图 8:合成轨迹的可视化(第二部分)。 (c) 验证 GUI 操作所必需的复杂状态原语(Shift+Click)。 (d) 验证 终止逻辑以确保任务完整性。**

![图 8](articles/a57/images/a57-009.png)

## 26
