
[Source page 1]

Published as a conference paper at ICLR 2026

用于基于 LLM 的代理工作流程中的性能预测的多视 图编码器

Patara Trirat1、Wonyong Jeong1、Sung Ju Hwang1 2 1DeepAuto.ai、2KAIST {patara、young、sjhwang} @deepauto.ai

抽象的

大型语言模型 (LLM) 在不同的任务中表现出了卓越的能力,但由于代理配 置、提示策略和通信模式的搜索空间巨大,优化基于 LLM 的代理系统仍然 具有挑战性。现有的方法通常依赖于基于启发式的调整或详尽的评估,这 可能在计算上昂贵且次优。本文提出了 Agentic Predictor,一种用于高效代 理工作流程评估的轻量级预测器。 Agentic Predictor 配备了 multi-view workflow encoding 技术,通过结合代码架构、文本提示和交互图 功能来利用代理系统的多视图表示学习。为了实现高预测准确性,同时显 着减少训练预测器所需的工作流程评估数量,Agentic Predictor 采用 cross-domain unsupervised pretraining。通过学习近似任务成功率,Agentic P redictor 可以快速准确地为给定任务选择最佳代理工作流程配置,从而显着 减少昂贵的试错评估的需要。在跨越三个领域的精心策划的基准上进行的 实验表明,我们的预测器在预测准确性和工作流程实用性方面都优于几个 强大的基于图形的基线,凸显了性能预测器在简化基于 LLM 的代理工作流 程设计方面的潜力。

## 1 简介

大型语言模型(LLM)促进了能够自主执行复杂、多步骤任务的代理系统的发展(Hong et al., 2024;Wu et al., 2024;Xi et al., 2024;Mialon et al., 2024)。这些系统通常通过细致的手 动工程构建,集成了思想链推理、工具调用和内存管理等组件,以实现复杂的行为来编排 复杂的工作流程(Xi 等人,2025;Ke 等人,2025;Gridach 等人,2025;Plaat 等人,2025 )。然而,这些系统的手工性质限制了可扩展性、适应性和跨不同领域的快速部署。

为了解决这些局限性,最近的趋势已经转向代理系统的自动化设计方法(Hu等人,2025a; Shang等人,2025;Zhang等人,2025b;Zhuge等人,2024;Liu等人,2024b;Hu等人,202 5b;Yuan等人,2025)。自动化方法通常采用搜索算法,通过系统地探索广阔的设计空间 来发现最佳的工作流程配置。这些方法通常不依赖人类直觉,而是涉及候选生成、评估和细 化的迭代。虽然很有希望,但这些方法表现出显着的缺点,主要是与搜索的探索和评估阶段 所需的广泛验证步骤相关的高计算成本。每个候选配置都必须经过严格的评估,通常是通过 与 LLM API 进行昂贵的重复交互,从而导致搜索成本高昂且耗时。

在本文中,我们认为纯粹基于搜索的自动化设计方法本质上效率低下,并提出了一种预测 方法来显着加速工作流程评估。具体来说,我们提倡基于预测器的框架,该框架可以快速 估计候选代理工作流程的性能,类似于神经架构搜索中的性能预测器(White et al., 2021) ,从而减少对广泛验证的需求。

1

a rX

iv

.L G

[Source page 2]

Published as a conference paper at ICLR 2026

**图 1:代理工作流生成的 (a) 基于执行和 (b) 基 于预测的候选评估之间的比较。基于执行的方 法依赖于昂贵的运行时或 LLM 调用,而我们 基于预测的方法通过学习的预测器提供更快、 可扩展的评估。**

![图 1](articles/a64/images/a64-001.png)

如图 1 所示,预测模型可以评估代理工作流 程的质量和可行性,而不是全面评估每个候 选者,从而更有效地指导搜索过程。通过减 少搜索过程中成本高昂的真实执行或环境交 互,基于预测的方法有望显着提高搜索效率 和解决方案质量。然而,为代理工作流构建 高质量的预测器会带来两个基本挑战。

工作流程异构性。代理工作流程表现出相当 大的异质性;配置的细微变化可能会导致性 能显着不同。具体来说,工作流程在通信结 构上可能存在很大差异, 提示策略、工具调用模式和推理风格,使得学习统一的预测模型变得具有挑战性。此外, 代理系统在任务、领域和工具集之间存在显着差异,导致工作流配置多样化且复杂,难以 统一建模(Xu 等人,2024;Qiao 等人,2025)。

标记数据的稀缺。由于通过详尽的验证生成性能标签的成本高昂,用于训练有效预测模型 的标记数据的可用性受到严重限制。构建大量具有已知执行结果的多样化标记工作流程的 成本特别高,从而为监督学习方法造成了数据瓶颈。此外,为代理工作流程收集大规模、 高质量的标签(例如成功率和执行结果)通常是不可行的,这进一步限制了可用于学习准 确预测变量的监督训练数据量。

为了应对这些挑战,我们提出了 Agentic Predictor,这是一个多视图编码器框架,用于基于 LLM 的代理工作流程中的性能预测。为了解决工作流异构性,Agentic Predictor 使用 multi-view workflow encoders 联合建模互补信号 - 结构(例如,代理拓扑)、行为(例如, 工具使用)和语义(例如,提示) - 捕获工作流配置的多样化、任务相关特征。为了缓解标 签稀缺性,我们引入了 cross-domain unsupervised pretraining,表示为 Agentic Predictor+,它 利用来自相关领域的大量未标记工作流程。我们使用对比和重建目标对多视图编码器进行预 训练,然后对有限的标记数据进行微调,从而产生用于预测的鲁棒且可转移的表示。本文的 主要贡献如下。

• 我们提出多视图编码器和跨域无监督预训练,共同捕获基于 LLM 的代理工作流程的异构 方面,从而在有限的标签下产生更高的预测性能、更好的泛化和有效的预测器训练。

• 我们引入了 Agentic Predictor,将这些组件统一起来,以解决异构、标签稀缺的基于 LLM 的代理工作流程中尚未探索的性能预测问题,从而降低试错成本并加速开发。

• 我们凭经验证明,在三个领域的平均水平上,Agentic Predictor 与强基线相比,预测精度 提高了 6.90%,实用性提高了 5.87%。

## 2 相关工作

自动生成代理工作流程。代理工作流程的最新进展(Xi et al., 2025; Ke et al., 2025; Gridach et al., 2025; Plaat et al., 2025)导致了各种框架的开发,旨在增强复杂任务的多代理协作(Guo et al., 2024; Trirat et al., 2025; Niu et al., 2025; Trirat &李,2025a)。 MetaGPT (Hong et al., 20 24) 和 ChatDev (Qian et al., 2024) 使用预定义的多智能体结构来解决编码挑战,而 AgentVers e (Chen et al., 2024) 引入了迭代协作,智能体在其中讨论、执行和评估任务。 LLM-Debate( Du et al., 2024)聘请多名专家代理人进行多轮辩论以获得最终答案。然而,这些系统通常依 赖于静态配置,这限制了它们对跨不同任务和域的各种查询的适应性。

2

[Source page 3]

Published as a conference paper at ICLR 2026

为了优化代理工作流程,GPTSwarm (Zhuge et al., 2024) 和 G-Designer (Zhang et al., 2025a) 应 用 REINFORCE 算法的变体来优化表示为有向无环图 (DAG) 的工作流程结构,而 DyLAN ( Liu et al., 2024b) 根据任务要求动态选择代理。 ADAS (Hu et al., 2025a) 和 AFlow (Zhang et al. , 2025b) 进一步利用强大的 LLM(例如 Claude-3.5-Sonnet 和 GPT-4)来迭代生成特定于任务 的多代理系统。类似地,AgentSquare(Shang et al., 2025)提出了一个用于自动 LLM 代理搜 索的模块化设计空间,增强了对新任务的适应性。尽管它们很有效,但这些方法通常需要大 量的 LLM 调用,从而导致大量的计算和财务开销,使得它们在实际应用中不太实用。

**表 1:我们的框架与现有的基于预测的工作流生成框架 之间的比较。**

Framework Multi-View Representation Unsupervised Pretraining Lightweight Predictor Search Agnostic

Agent Predictor 不是手动设计固定 的工作流程 (Qian et al., 2024; Chen et al., 2024; Du et al., 2024) 或支付 重复的推理成本来合成每个查询的 工作流程 (Zhuge et al., 2024; Liu et al., 2024b),而是提供了一种轻量 级的预测器。 性能预测器可快速估计候选代理工作流程的质量,从而无需进行详尽的评估即可进行广泛的 探索。在最近的努力中,FLORA-Bench(Zhang 等人,2025c)提倡基于 GNN 的预测器, 并发布了一个基准,将工作流程建模为单视图图,其中提示是节点特征。一个补充方向 MA S-GPT(Ye 等人,2025)对 LLM 进行微调,以在单次调用中直接生成工作流程。与这些方 向相反,Agentic Predictor 在三个方面有所不同:representation (代理拓扑、代码和系统提示 的多视图编码与单视图图)、learning (跨域无监督预训练以缓解标签稀缺性,而不是无预训 练配方或监督 LLM 微调),以及efficiency (紧凑的预测器,无需重复的 LLM 调用即可快速评 估)。表 1 总结了这些区别。

NAS 的性能预测器。神经架构搜索(NAS)促进了性能预测器的发展,旨在减少评估候选 架构的大量计算成本。 PRE-NAS(Peng et al., 2022)采用预测辅助进化策略来估计模型性 能,从而减轻了详尽训练的需要。 BRP-NAS(Dudziak et al., 2020)集成图卷积网络来预测 硬件感知的性能指标,提高 NAS 在资源限制下的实用性。 CAP(Ji et al., 2024)引入了上下 文感知神经预测器,利用自我监督学习来生成富有表现力和可概括的架构表示,从而实现更 有效的搜索空间探索。 FlowerFormer(Hwang 等人,2024)通过流感知图转换器推进架构 编码,从而提高预测精度。这些方法的一个统一趋势是强调学习更多的 informative representations 来指导搜索过程。基于这一见解,我们提出了 Agentic Predictor 框 架,该框架从 representation-centric 角度进行性能预测。通过合并以工作流配置为条件的多 视图表示,Agentic Predictor 有助于准确的性能估计和对代理工作流空间的有效探索。

## 3 方法论:代理预测器

3.1 问题表述 将代理工作流表示为 W = {V, E, P, C},其中 V = {vi}N i=1 表示 N 代理的集合,E 表示定义 代理之间连接的边集,P = {pi}N i=1 表示每个代理 i 的系统提示。 C 表示指定工作流逻辑和 结构的完整代码。因此,工作流W被表示为有向无环图(DAG)。

给定任务描述 T ,工作流 W 按拓扑顺序自主执行代理,其中第 i 个代理接收任务描述 T 以 及来自其前任代理的输出 y。形式上,智能体 i 的输入定义为 Xi = {T} ∪{yj : vj ∈N (in) i } ,其中 N (in) i 表示智能体 i 的前任智能体集合,yj 是智能体 j 的输出。代理 i 的输出 yi 是通 过查询 LLM 生成的:yi = LLM(Xi, pi)。执行完所有代理后,代理工作流的最终响应定义为 r = fLLM(W, T),其中fLLM表示给定LLM的整体执行过程。通常,会重复此过程来评估 r ,这会产生大量的计算和财务开销。

3

[Source page 4]

Published as a conference paper at ICLR 2026

**图 2:我们的 Agentic Predictor 框架概述。 (a) 多视图工作流编码器旨在将一组从图形、代码 和提示方面的代理工作流编码为统一表示,作为训练预测器的特征。在 (b) 预训练阶段,编 码器使用跨域无监督预训练目标,在跨越不同任务和领域的未标记工作流上学习这些表示 。在(c)预测器引导的搜索阶段,性能预测器在小型(工作流配置、性能)数据集上进行 训练,以将配置分类为通过或失败,并随后引导搜索到有希望的配置。**

![图 2](articles/a64/images/a64-002.png)

相比之下,本文旨在设计一个预测模型 M,该模型可以有效地估计代理工作流 W 在给定 任务描述 T 上的最终性能,而不需要昂贵的 LLM 调用。因此,我们将工作流程 W 和任务 描述 T 作为预测器 M 的输入,预测器 M 输出估计性能 ˆe。形式上,ˆe = MΘ(W, T),其 中 Θ 表示性能预测器的可学习参数。

学习目标。给定工作流程 W、任务描述(或查询)T 和由 Θ 参数化的性能预测器 MΘ,我 们的目标是找到最佳的 Θ,以最小化估计性能 ˆe 和真实性能 e 之间的误差。形式上,我们 解决

min Θ E(W,T )[L(e, ˆe)], (1)

其中 L(·, ·) 是一个损失函数,用于量化真实情况与预测性能之间的差异。 L 可以是交叉熵 损失或均方误差损失,具体取决于预测任务是否被表述为分类问题或回归问题。

## 3.2 框架概述

我们在图 2 中概述了代理预测器框架。首先,多视图工作流编码器将代理工作流的关键方面 (图结构 (V, E)、代码实现 C 和系统提示 P)集成到统一表示 F 中。集成是通过特定于模态 的编码器和随后的聚合层来实现的,该聚合层整合了跨模态的特征。其次,当标记实例稀缺 时,我们通过无监督目标、重建和对比学习来完善这些表示,以提高跨不同任务和配置的泛 化性和适应性。第三,专用性能预测器 MΘ 在包含工作流配置 W、任务描述 T 和观察到的 性能结果 e 的标记集(通常很小)上进行训练。最后,利用训练有素的预测器,我们执行预 测器引导的搜索,可以有效地排名和选择有前途的工作流程配置,而不会产生昂贵的 LLM 调用。由于 Agentic Predictor 与搜索无关,因此我们故意不致力于框架内的特定搜索算法。

## 3.3 多视图工作流编码

NAS 文献(White et al., 2020; Akhauri & Abdelfattah, 2024; Trirat & Lee, 2025b)的最新发现 表明架构表示强烈影响预测器性能,受此启发,我们主张针对代理工作流程定制富有表现力 的全面表示。由于代理工作流程与传统的神经架构有根本的不同,传统的

4

[Source page 5]

Published as a conference paper at ICLR 2026

仅基于图的编码是不够的。尽管 DAG 自然地捕获显式的代理间通信和依赖性,但它们忽略 了关键的隐式信号,例如工具使用模式、代码结构、计算复杂性以及代理提示中存在的细 微差别语义。为了解决这些限制,我们提出了一种多视图编码方案,该方案集成了多个粒 度的互补表示,每个视图捕获基于 LLM 的代理工作流程的不同但重要的方面。

• 图形视图显式地模拟了代理之间的结构依赖关系和直接交互,强调代理间的通信渠道。 我们将图视图表示为G = (V, E)。 • 代码视图隐式编码程序级语义、控制和逻辑序列、计算复杂性以及工作流实现中固有的工 具使用模式C。 • Prompt View 提供语义嵌入,可捕获代理角色、行为规范以及嵌入系统和指令提示 P 中的 更广泛的上下文指导。

我们采用这种多视图框架的理由是聚合异构信息源可以减少表示偏差,从而提高鲁棒性和 预测准确性。

## 3.3.1 编码器网络

现在,我们详细介绍了我们提出的多视图工作流编码方法的组件,该方法用于使用神经网络 在代理工作流中进行性能预测。令 Enc(·) 表示一个编码器函数,它将由 (G, C, P) 组成的候选 工作流程映射到 d 维欧几里德空间,即 Enc(·) : (G, C, P) →Rd。考虑到工作流配置的异构性 ,我们设计了三个专门的编码器网络,每个网络负责学习与不同视图相对应的表示。然后, 这些视图特定的表示被聚合到一个共享的潜在空间中,用 Z = Enc(G, C, P) 表示,其中 Z ∈Rd。这种连续的潜在表示用于训练性能预测器MΘ (参见§3.5)。每个视图的单独编码器 被集成到统一的架构中,如下所述。

图编码器。我们使用图神经网络(GNN)层来编码基于图的表示。该工作流被建模为 DAG ,其中每条边都编码一个单向消息通道。我们不依赖单个图,而是采用一种 multi-graph 方 法,该方法集成了多个视图的节点特征,包括每个代理节点的特定于代理的定义和函数调用 实现。我们使用从工作流程 W 构建的三个图形视图来实例化这个多图表示。在 prompt graph Gprompt中,节点特征是通过汇集每个代理系统和指令提示的嵌入来获得的。在 code graph Gcode 中,节点特征对应于与每个代理关联的函数调用代码。在 operator graph Goperator 中,节点特征对运算符类型及其定义进行编码。所有三个图共享相同 的节点和边集,其中边可以从张等人建议的抽象语法树中导出。 (2025c)。

然后,我们在 RN×d 中获得特定于视图的节点嵌入 Hprompt = GNN(Gprompt)、Hcode = GNN( Gcode) 和 Hoperator = GNN(Goperator),将它们沿视图维度堆叠以形成 X ∈RN×V ×d 和 V = 3, 并应用具有残差连接和层归一化的跨视图自注意力块 ˆX = LN(MHA(X, X, X) + X),其中 MHA 是跨每个节点的视图应用的多头注意力(序列轴是视图轴;拓扑不变)。

接下来,视图注意力池模块使用 L 层多层感知器(MLP)和 tanh 非线性计算每个节点的注 意力权重,然后是视图上的 softmax,并生成跨视图 H = ViewAttnPool( ˆX) ∈RN×d 的加权 和。最后,图读出 Gpool 将节点嵌入聚合到单个图表示中,ZG = Gpool(H) = Gpool(View AttnPool(CrossGraphAttn(X))),它保留来自上游 GNN 的边缘方向性,同时在图级汇总之前 捕获节点级的跨视图上下文依赖关系。在这里,CrossGraphAttn 通过多视图上下文依赖性丰 富了每个节点,而 ViewAttnPool 则突出显示了哪些视图信息最丰富。

代码编码器。虽然 Gcode 和 Goperator 主要对从不同工作流图派生的结构信息进行编码,但此代 码编码器旨在提供整个工作流代码的补充、整体表示。为了对工作流程级嵌入进行建模,我 们使用 L 层 MLP 来提取潜在语义特征,使模型能够在 global 级别学习复杂的计算逻辑和工 具交互。代码表示计算为 ZC = MLPC(C)。

5

[Source page 6]

Published as a conference paper at ICLR 2026

提示编码器。我们没有将代理提示仅仅编码为节点级特征(Zhang et al., 2025c),而是使用 单独的 L 层 MLP 对 entire 工作流指令提示进行整体编码。这种方法捕获角色描述、行为意 图和全局上下文,从而产生更丰富、语义更丰富的表示。提示编码为ZP = MLPP(P)。

聚合层。来自图形、代码和提示编码器的表示(ZG、ZC 和 ZP)被连接并通过最终的 MLP 层。这种聚合机制自适应地集成所有视图中的信息,使模型能够强调与上下文最相关的方 面。编码器 Enc(·) 的最终输出计算为 Z = MLP([ZG, ZC, ZP ])。

因此,聚合层充当 learnable 融合模块。基于注意力的图形编码器生成已嵌入跨视图交互的 ZG,下游融合为图形、代码和提示级表示分配任务相关的重要性,而不是将所有视图视为 同等信息。这些编码器不仅从不同的工作流角度进行学习,而且还以不同的粒度级别进行学 习,特别是在代理交互的图形级别、逻辑结构的代码级别以及特定于代理的指令的提示级别 。

## 3.3.2 解码器网络

解码器是一个生成模块,它根据潜在变量 Z 重建 ˆG、ˆC 和 ˆP,以鼓励学习代理工作流程的可 概括表示。它由一堆 MLP 层组成。为简单起见,解码器输出 G、C 和 P 的模态特定 input embedding 向量。因此,我们用 MLP 参数化 Dec(·) 并定义 ˆG = MLP(ZG)、ˆC = MLP(ZC) 和 ˆP = MLP(ZP )。该解码器仅在预训练期间使用,用于从 Z 中自监督重建特定于模态的嵌 入,并且不是推理时编码路径的一部分。

## 3.4 跨域无监督预训练

在现实场景中,由于评估成本高昂,代理工作流程的标记性能数据很少。为了实现数据高 效训练而不会出现标签泄漏,我们optionally采用了两阶段策略。我们不是直接用性能标签 来监督编码器,而是首先执行跨域无监督预训练以获得丰富且可概括的工作流表示Z。此阶 段不使用性能标签(例如成功/失败)。由此产生的表示提高了下游预测的样本效率,与 NA S 中的观察结果一致(White et al., 2020; Yan et al., 2020; 2021; Akhauri & Abdelfattah, 2024; T rirat & Lee, 2025b)。当有足够多的标签可用时,预测器的直接监督学习仍然可行。

多任务预训练。我们通过最小化包含重建和对比目标的组合损失,在 M 未标记工作流配置 上训练多视图编码器:Lrec = 1 M �M i=1 ∥Gi −ˆGi∥2 + ∥Ci −ˆCi∥2 + ∥Pi −ˆPi∥2 和 Lcon = 1 M �M i=1 −log exp(sim(Zi,Z+ j )/τ) �M k=1 exp(sim(Zi,Zk)/τ) 。这里,Gi, Ci, Pi 分别表示输入图、代码和提示嵌 入,而 ˆ· 表示通过特定于模态的解码器进行重建。值得注意的是,图分支使用停止梯度重建 其自己的嵌入目标,而代码和提示/文本在输入空间中重建。对比损失通过批量采样实例化 cross-modally。对于每个配置 i,正数 (Zi, Z+ j ) 是跨两个不同视图的配置的索引对齐嵌入( 例如,Gi 和 Ci),而负数是批次中的所有其他配置。我们通过交换锚点/目标来对称化目标 ,并在三个视图对 (G, C)、(G, P) 和 (C, P) 上进行平均。这一学习目标鼓励编码器捕获结构 和内容感知信号,而无需观察性能结果。因此,总损失函数为Lenc = Lrec + Lcon。

## 3.5 性能预测器

在多视图编码器的无监督预训练之后,我们引入了一个轻量级性能预测器来指导对大型代 理工作流程空间的探索。此阶段仅使用一小组标记的工作流程-性能对,即可在最少的监督 下有效识别高性能配置。如图 2(c) 所示,我们的预测器对学习的工作流嵌入进行操作,并 通过特定于任务的上下文进行丰富,以形成用于性能预测和下游搜索的联合表示 F。

6

[Source page 7]

Published as a conference paper at ICLR 2026

任务编码器。为了捕获特定于任务的特征,我们结合了一个任务编码器,它从自然语言任务 描述生成高级语义嵌入。这些嵌入源自预训练的语言模型(例如 T5 或 BERT),提供全局 上下文,有助于区分具有相似表面形式但功能需求不同的任务。任务嵌入与多视图工作流表 示连接,形成F = [Z, T],其中Z是编码的工作流,T是任务嵌入。对于工作流内容本身( 提示和代码),我们将其与多视图主干中的轻量级、特定于域的编码器配对,以平衡表示能 力和效率。这种模态分离和融合捕获了互补的成分和上下文信号,并支持跨具有不同操作目 标和约束的异构任务的泛化。

性能预测器是一个轻量级预测头 MΘ (,例如,在有限的标记数据集 (Xtrain, ytrain) 上训练的 MLP),其中每个 Xtrain 对应于 F,而 ytrain 是性能标签(例如,二元成功/失败或标量分数) 。我们实例化目标以匹配标签类型。对于二元标签,我们使用二元交叉熵损失,即 Lpred = −1 N �N i=1 [ei log ˆei + (1 −ei) log(1 −ˆei)],其中 ˆei 是预测的成功概率。对于数字标签,我们 可以使用均方误差,即Lpred = 1 N �N i=1(si −ˆsi)2。通过对语义丰富的预训练嵌入进行操作 ,预测器在低数据状态下获得了很高的准确性,从而实现了标签高效的搜索。

Integration with Workflow Optimization.通过训练有素的预测器,我们可以执行预测器引导的 搜索,以有效地探索工作流配置空间。我们不是通过完整执行来评估每个配置,而是将候 选者嵌入到它们的联合表示 F 中,并使用预测器对它们进行评分。选择得分最高的候选人 进行评估。通过关注搜索空间中最有希望的区域,这大大降低了计算成本。该策略的一个 简单而有效的实例是使用随机搜索从完整的配置空间中对 K 工作流程候选进行采样,然后 使用学习到的预测器对它们进行排名。我们选择 top-k 配置(对基准测试中的样本进行平均 )进行评估。这种预测器即排序器设置将随机搜索转变为标签高效的引导过程,而不需要 复杂的启发式方法。由于我们的主要贡献是性能预测器而不是优化算法,因此我们在下一 节中重点评估预测准确性和排名质量(即工作流程实用程序)。工作流程优化的其他结果 显示在 §B.6 中。

## 4 实验

我们从多个角度对所提出的 Agentic Predictor 框架进行了全面评估,并以以下问题为指导: (Q1)与相关基线相比,Agentic Predictor 作为代理工作流程性能的预测器表现如何? (Q2) Agentic Predictor 的不同设计选择如何影响其预测准确性? (Q3)预训练阶段是否有助于在 不同数量的标签下保持预测质量? (问题 4)在分布外变化的情况下,代理预测器是否能保 持强大的预测性能? (问题 5)Agentic Predictor 与基于小样本 LLM 的工作流程性能预测器 相比如何?

## 4.1 设置

**表 2:基准统计数据摘要。**

Domains Code Generation (GD/AF) Math (GD/AF) Reasoning (GD/AF)

# workflows 739 / 38 300 / 42 189 / 30 Avg. # nodes 5.96 / 6.11 6.06 / 5.49 5.97 / 6.58 # tasks 233 / 233 782 / 782 2,400 / 2,400 # samples 30,683 / 7,362 12,561 / 4,059 453,600 / 72,000

基准。为了评估代理工作流程的性能预 测器,我们使用 FLORA-Bench(Zhang 等人,2025c),这是唯一公开可用的 基准(据我们所知),它枚举了跨多个 领域和 LLM 主干的各种工作流程。它 跨越五个数据集 涵盖三个核心领域:代码生成(HumanEval (Chen et al., 2021)、MBPP (Austin et al., 2021)) 、数学问题求解(GSM8K (Cobbe et al., 2021)、MATH (Hendrycks et al., 2021b))和一般推理 (MMLU (Hendrycks et al., 2021a))。表 2 总结了基准。这里,GD和AF分别表示 independently开发的G-Designer(Zhang等人,2025a)和AFlow(Zhang等人,2025b)代理 框架。我们强调结构和程序的多样性,而不是原始的难度;即使对于通常被认为通过提示解 决的数据集(例如 GSM8K),预测跨工作流变体的成功仍然很重要。对于每个数据集,我 们将实例随机分为训练集 (80%)、验证集 (10%) 和测试集 (10%)。

7

[Source page 8]

## Published as a conference paper at ICLR 2026

**表 3:Agentic Predictor 与基线之间的性能比较。最佳结果和次佳结果分别以粗体和下划线 突出显示。 GD是G-Designer,AF是AFlow。**

Domain CodeGD CodeAF MathGD MathAF ReasonGD ReasonAF Average

Model Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility

MLP 83.88 76.16 78.02 73.94 63.22 64.13 73.73 69.64 71.54 62.41 78.45 88.48 74.81 72.46 (±0.04) (±0.03) (±0.59) (±1.35) (±0.30) (±0.44) (±0.31) (±0.29) (±0.09) (±1.67) (±0.08) (±0.63) (±0.24) (±0.74)

GCN 84.23 79.31 84.35 72.73 64.12 63.03 76.19 66.52 72.22 59.18 87.12 91.82 78.04 72.10 (±0.04) (±0.10) (±0.34) (±1.18) (±0.17) (±0.59) (±0.42) (±1.66) (±0.03) (±0.85) (±0.14) (±0.46) (±0.19) (±0.81)

GAT 85.14 79.50 84.49 76.46 64.84 62.32 76.44 66.51 72.16 59.44 87.07 89.40 78.36 72.27 (±0.25) (±0.14) (±0.56) (±0.91) (±0.96) (±0.93) (±0.61) (±1.28) (±0.03) (±1.06) (±0.08) (±0.68) (±0.42) (±0.83)

GCN-II 83.81 78.45 83.72 77.75 63.56 66.02 75.04 64.33 72.29 59.10 87.28 89.92 77.62 72.60 (±0.07) (±0.74) (±0.40) (±0.98) (±0.74) (±0.10) (±0.31) (±0.47) (±0.09) (±1.02) (±0.14) (±1.90) (±0.29) (±0.87)

Graph Transformer 85.24 80.20 84.71 74.09 63.25 64.97 75.45 66.48 72.26 60.92 86.93 90.60 77.97 72.88 (±0.19) (±0.64) (±0.45) (±0.35) (±0.70) (±0.36) (±0.23) (±0.96) (±0.08) (±1.79) (±0.27) (±1.97) (±0.32) (±1.01)

Dir-GNN 84.85 79.81 83.45 76.08 63.01 64.68 76.11 67.97 74.25 62.64 86.66 90.07 78.05 73.54 (±0.11) (±0.69) (±0.41) (±0.92) (±0.54) (±1.66) (±0.65) (±0.16) (±0.12) (±0.92) (±0.13) (±1.68) (±0.33) (±1.01)

One For All 83.74 75.93 81.05 73.42 63.17 66.65 75.21 69.08 72.29 60.35 82.52 87.64 76.33 72.18 (±0.09) (±0.12) (±0.34) (±1.39) (±0.21) (±0.82) (±0.23) (±0.64) (±0.12) (±1.25) (±0.13) (±1.98) (±0.19) (±1.03)

Agentic Predictor 85.33 81.42 85.62 80.08 66.20 67.88 79.56 74.08 75.13 63.06 87.96 91.47 79.97 76.33 (±0.05) (±0.26) (±0.47) (±0.46) (±0.17) (±0.21) (±0.25) (±0.47) (±0.01) (±0.45) (±0.02) (±0.44) (±0.16) (±0.38)

∆vs. best baseline (% Improvement) +0.09 +1.22 +0.91 +2.33 +1.36 +1.23 +3.12 +4.44 +0.88 +0.42 +0.68 -0.35 +1.61 +2.79 (0.11%) (1.52%) (1.07%) (3.00%) (2.09%) (1.85%) (4.08%) (6.38%) (1.19%) (0.67%) (0.78%) -(0.38%) (2.05%) (3.79%)

## 评估指标。为了确保公平和一致的比较,我们严格遵守基准测试指定的官方评估协议。

• 准确性量化了模型预测代理工作流程性能的程度。它被定义为 accuracy = 1 |Dtest| �|Dtest| i 1(ˆei = ei),其中|Dtest|是测试分割的大小,ˆei和ei分别表示预测 和真实性能。 1(·) 是指示函数,如果 ˆei = ei 返回 1,否则返回 0。

• Utility 评估模型预测的工作流程排名与真实排名之间的一致性,强调模型确定不同工作 流程相对顺序的能力。首先,我们通过对 Dtest 中所有任务的 e 和 ˆe 进行平均来计算工作 流程 Wi 的真实率和预测成功率。然后,我们对工作流程进行排名,并根据各自的分数 提取 top-k 工作流程,从而产生两个有序集:H = {Wi}k i=1 和 ˆH = {W′ i}k i=1。正式来说, utility = 1 k �k i=1 1(W′ i ∈H)。

基线。由于没有专门为代理系统性能预测而设计的直接基线方法,因此我们采用基准论文 中的比较基线。其中一些方法之前已被用作 NAS 的性能预测器(White et al., 2021)。所选 基线包括一个朴素 MLP 和几个基于图的强大模型:GCN (Kipf & Welling, 2017)、GAT (Veli ˇckovi ́c et al., 2018)、GCN-II (Chen et al., 2020)、Graph Transformer (Shi et al., 2021)、Dir-GN N (Rossi et al., 2024)和One For All(Liu 等人,2024a)。

实施细节。对于所有方法,我们遵循Zhang等人建议的相同设置。 (2025c)。具体来说, 我们使用隐藏维度为 512 的 2 层主干网,将 dropout 设置为 0.5,并使用批量大小为 512。使 用 Adam 优化器(Kingma & Ba,2014)使用学习率为 1 × 10−4 和权重衰减为 5 × 10−4 来 优化模型。在单个 NVIDIA A100-SXM4-80GB GPU 上进行 200 个 epoch 的训练,并根据验 证子集上的最高准确度选择最佳检查点。我们的框架在设计上与编码器无关。为了确保受控 比较,我们重用了全 MiniLM-L6-v2(Wang 等人,2020)文本编码器,并采用 CodeRankEm bed(Suresh 等人,2025)进行代码,两者都通过具有默认超参数的 SentenceTransformers( Reimers 和 Gurevych,2019)。文本输入被截断为 256 个标记并编码为 384 维向量,而代码 输入(功能级节点和完整工作流文件)被标记化并截断为模型限制(最多 8,192 个标记), 生成 768 维向量。所有嵌入最终都使用 2 层 MLP (L = 2) 映射到统一的 512 维空间。

## 4.2 主要结果(第一季度)

我们报告了代理工作流程性能预测的所有实验结果,对同一数据集上使用不同随机种子的 三次运行进行平均。表 3 列出了所有数据集的主要性能分数和标准差。我们提出的框架 Age ntic Predictor 在三个任务领域始终优于基线方法。就准确性而言,Agentic Predictor 在每个 领域都取得了最高的结果,分别为 85.62%、79.56% 和 87.96%,总体平均准确率最高,达 到 79.97%。这相当于比比较基线提高了 2.05% 至 6.90%。效用分数也显示出类似的模式。 Agentic Predictor 在代码生成 (81.42%) 和数学问题解决 (74.08%) 方面获得最高效用,并且

## 8

[Source page 9]

Published as a conference paper at ICLR 2026

**表 4:不同输入视图变化的消融研究结果。**

Variations Code Generation Math Problem Common Reasoning Average

Code Graph Text Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility

✓ 82.04 75.66 75.70 68.52 83.19 91.51 80.31 78.56 ✓ 84.44 77.22 79.14 67.99 87.00 91.03 83.53 78.75 ✓ 79.87 70.34 76.60 68.45 68.06 71.04 74.84 69.94 ✓ ✓ 83.72 73.97 75.86 70.18 86.88 86.14 82.15 76.76 ✓ ✓ 82.27 77.28 76.03 66.66 54.17 53.21 70.82 65.72 ✓ ✓ 82.45 74.64 75.70 67.83 69.47 70.55 75.87 71.01 ✓ ✓ ✓ 85.62 80.08 79.56 74.08 87.96 91.47 84.38 81.88

塔ble 5:不同输入图变量的消融研究结果 昂斯。

Variations Code Generation Math Problem Commong Reasoning Average

Single View Multi View Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility

✓ 82.58 78.52 78.57 67.51 86.95 90.14 82.70 78.72 ✓ 84.44 77.22 79.14 67.99 87.00 91.03 83.53 78.75

在推理任务中得分接近最高(91.47%),仅次于 GCN(91.82%)。平均而言,它的实用得 分最高为 76.33%,比基线提高了 3.79% 至 5.87%。这些结果表明,Agentic Predictor 不仅提 高了预测准确性,而且还提高了不同代理工作流程中的下游效用,突出了其稳健性和通用 性。一致的性能提升进一步凸显了利用多视图编码实现异构代理工作流程的优势。

## 4.3 附加分析

消融研究(Q2)。为了证实我们对 Agentic Predictor 中多视图工作流编码的具体设计的贡献 ,我们使用 AFlow 子集对两个主要组件进行了消融研究:多视图编码器和多图编码技术。 根据表 4 中的结果,我们发现合并所有三种输入视图(代码、图形和文本)可以在所有任务 中实现最佳整体性能。具体而言,完整模型配置实现了最高的平均准确度(84.38%)和效 用(81.88%),强调了每种模态的互补价值。值得注意的是,删除任何单个视图都会导致 性能持续下降,这证明了多模态输入在 Agentic Predictor 的预测能力中的协同作用。

此外,表 5 中的结果揭示了多图编码的重要性。当使用多个图而不是单个图时,模型显示 出明显的性能改进,特别是在代码生成(准确率从 82.58% 提高到 84.44%)和推理任务( 效用从 90.14% 提高到 91.03%)方面。这支持了我们的假设,即不同的图视角丰富了结构 上下文并导致更稳健的表示。总之,这些发现验证了 Agentic Predictor 中的架构选择,证明 多视图和多图设计是其卓越性能不可或缺的一部分。

**图 3:Agentic Predictor 与不同标 签比率的基线之间的准确度比较 。**

![图 3](articles/a64/images/a64-003.png)

预训练阶段(Q3)的效果。由于从代理工作流程中获取 大量真实标签的成本很高,因此我们研究了跨域无监督 预训练(表示为代理预测器+)是否有利于标记实例有限 的设置。我们将标签比率从 0.1 更改为 0.5,从基准测试 中所有数据集的训练分割中选择标记样本。我们在训练 集的剩余 50% (M ) 上对所提出的多视图编码器进行预训 练,批量大小为 32,持续 20 个时期。请参阅§B.5 中的更 多详细信息。平均而言,图 3 中显示的结果表明 Agentic Predictor+ 在所有标签比率上始终优于所有基线模型,这 证明了我们无监督预训练策略的有效性。收获特别多

在低标签情况下尤为明显:在标签比率为 0.1 时,Agentic Predictor+ 的准确度保持在 73% 以上,而其他模型则下降到接近 70%。这些发现强调了通过预训练利用跨域结构进行可概 括的工作流性能预测的重要性,特别是在直接监督有限的情况下。

9

[Source page 10]

Published as a conference paper at ICLR 2026

分销外 (OOD) 绩效(第四季度)。我们在 cross-system 泛化(在一个代理框架上训练并在另 一个代理框架上测试)和 cross-domain 泛化(在一个任务域上训练并在不相交域上测试)下 评估 OOD 鲁棒性。如 §B.4 所示,Agentic Predictor 始终超越分布内记忆,在两种设置中保 持强大的性能并保留相对工作流程排名。例如,在 AFlow 上进行训练并在 G-Designer 上进 行测试时,Agentic Predictor 将平均准确度从 59.52%(最佳基线)提高到 62.05%,实用性从 55.33% 提高到 58.49%。类似的增益在相反方向和跨域分裂下也存在。

与 LLM 预测因子的比较(Q5)。我们使用标准化 LLM-PP 模板(Jawahar 等人,2023)以 及 GPT-4.1、Claude 4 Sonnet 和 Gemini 2.5 Flash 评估 5 次、基于提示的 LLM 分类器(温度 0)。如表 9 所示,这些仅提示的 LLM 预测器的性能远远低于我们基于图的模型,这表明 它们很难利用代理工作流程的结构化性质。 Agentic Predictor 实现了 84.97% 的准确率和 81. 37% 的实用性,远远超过了第二好的 GPT-4.1(62.86% 和 58.92%),同时还避免了 LLM 推理的相当大的延迟和金钱开销。总体而言,小样本法学硕士可以作为有用的基线,但对于 大规模代理搜索来说仍然效率较低且经济性较低。

## 4.4 资源成本

**表 6:计算成本比较。**

Model Training Inference

Time (s/epoch) Memory (GB) Time (ms/sample) Memory (GB)

MLP 0.195 0.033 0.002 0.020

GCN 4.867 0.058 0.017 0.040 GAT 5.108 0.058 0.023 0.042 GCN-II 4.623 0.058 0.015 0.040 Graph Transformer 5.372 0.087 0.023 0.060 Dir-GNN 4.965 0.077 0.023 0.050 One For All 6.140 0.038 0.018 0.038

GPT-4.1 N/A (via OpenRouter API)

2253.333 N/A Claude 4 Sonnet 1888.333 Gemini 2.5 Flash 2606.667

Agentic Predictor (+ pretraining) 4.840 (168.104) 2.760 (13.520) 0.054 0.490

我们进一步检查了通过计算时间和内存使用来衡量的 Agentic Predictor 的效率。如表 6 所示,尽管我们的 框架具有更高的模型容量和更丰富的输入特征,但与 标准 GNN 基线相比仍然具有竞争力,仅需要 0.054m s 和 0.49GB 即可在推理时对工作流程进行评分,比 少样本 LLM 预测器更快、更便宜几个数量级。 Agen tic Predictor 的完整运行涉及 ≈ 1.2 A100 GPU 小时的 一次性成本(200 个监督时期加上 20

可选的预训练周期),具有适合单个 16 GB GPU 的适度内存要求。相比之下,基于 LLM 的 评分成本约为每 1,000 名考生 21 美元(≈Gemini 2.5 Flash 每个样本 0.021 美元),这意味着 假设 A100 费率为 2 美元/小时,仅经过 110-120 次评估后即可达到收支平衡点。由于实际搜 索涉及数千名候选人,并且训练有素的预测器可以跨任务和框架重复使用,这种适度的一次 性成本很快就会被摊销,使得 Agentic Predictor 比重复的 LLM 调用更加经济,同时提供接 近零的边际延迟和更高的准确性。

**表 7、8、9、10、11 和 12 分别报告了不同底层 LLM、各种 GNN 主干、LLM 分类器比较和 分布外测试的完整实验结果。 §B.6 和 §C 中还提供了对用作代理工作流程优化奖励函数的 性能预测变量的额外评估以及案例研究结果。**

## 5 结论

本文介绍了 Agentic Predictor,这是一种利用多视图预测方法有效预测代理工作流性能的新 颖框架。通过将多视图图结构、代码语义和提示嵌入集成到统一的表示中,Agentic Predicto r 捕获了代理系统的不同特征。此外,它采用跨域无监督预训练来减轻有限标记数据的挑战 ,从而增强跨不同任务的泛化能力。通过跨越三个领域的综合实验,Agentic Predictor 在预 测准确性和工作流程实用性方面始终优于强大的基线。

局限性和未来的工作。虽然 Agentic Predictor 表现出强大的性能,但它也有一定的局限性。 当前的预测器侧重于二进制成功指标,受到可用基准的限制,这可能会忽略工作流行为的更 细微的方面。评估新的、独立策划的代理基准是未来工作的一个重要方向。此外,适应高度 专业化的领域可能仍然需要一些标记数据。未来的工作包括扩展到多目标优化(例如,平衡 准确性和成本),纳入更丰富的视图(例如时间轨迹和用户反馈),以及探索人机交互工作 流程以进行实时细化。这些方向旨在使 Agentic Predictor 在复杂的现实环境中更具通用性和 交互性。

10

[Source page 11]

Published as a conference paper at ICLR 2026

致谢

这项工作是 DeepAuto.ai 研究活动的一部分。这项工作得到了韩国政府 (MSIT) 资助的信息 与通信技术规划与评估研究所 (IITP) 赠款 (RS-2019-II190075,人工智能研究生院计划 (KAI ST))、MSIT 资助的 IITP 赠款 (No.RS-2022-II220713,适用于现实世界问题的元学习)、由 D APA 和 ADD 资助的人工智能应用研究中心 (CARAI) 赠款(UD190031RD),以及韩国政府 ( MSIT) 资助的韩国国家研究基金会 (NRF) 赠款(编号 RS-2023-00256259)。

## 再现性声明

我们通过在 https://github.com/DeepAuto-AI/agentic-predictor 上提供包含所有源代码的匿名存 储库来促进可重复性。算法 1 提供了所提出框架的完整伪代码。为了实验的一致性,每次运 行的随机种子为 2r,其中 r 是从 0 开始的运行索引。

参考

亚什·阿卡乌里 (Yash Akhauri) 和穆罕默德·S·阿卜杜勒法塔 (Mohamed S Abdelfattah)。基于预 测的神经架构搜索的编码。在 Forty-first International Conference on Machine Learning, 2024. 4, 6 Jacob Austin、Augustus Odena、Maxwell Nye、Maarten Bosma、Henryk Michalewski、David Dohan、Ellen Jiang、Carrie Cai、Michael Terry、Quoc Le 等。使用大型语言模型进行程序综 合。 arXiv preprint arXiv:2108.07732,2021.7

Mark Chen、Jerry Tworek、Heewoo Jun、Qiming Yuan、Henrique Ponde De Oliveira Pinto、J ared Kaplan、Harri Edwards、Yuri Burda、Nicholas Joseph、Greg Brockman 等。评估在代码 上训练的大型语言模型。 arXiv preprint arXiv:2107.03374,2021.7

陈明,魏哲伟,黄增峰,丁柏林,李亚良。简单而深度的图卷积网络。在 Proceedings of the 37th International Conference on Machine Learning,第 1725–1735 页,2020 年。 8

陈伟泽、苏雨生、左经纬、杨成、袁晨飞、陈志敏、于和阳、卢亚熙、洪一新、陈茜、秦 雨佳、丛欣、谢若冰、刘志远、孙茂松和周杰。 Agentverse:促进多智能体协作并探索紧急 行为。在 The Twelfth International Conference on Learning Representations, 2024. 2, 3

Karl Cobbe、Vineet Kosaraju、Mohammad Bavarian、Mark Chen、Heewoo Jun、Lukasz Kaise r、Matthias Plappert、Jerry Tworek、Jacob Hilton、Reiichiro Nakano 等。培训验证员解决数 学应用题。 arXiv preprint arXiv:2110.14168,2021.7

杜一伦、李爽、安东尼奥·托拉尔巴、约书亚·B·特南鲍姆和伊戈尔·莫达奇。通过多智能体辩 论提高语言模型的事实性和推理能力。在 Forty-first International Conference on Machine Learning, 2024. 2, 3

Dheeru Dua、王一中、Pradeep Dasigi、Gabriel Stanovsky、Sameer Singh 和 Matt Gardner。 D ROP:阅读理解基准,需要对段落进行离散推理。 Proceedings of the 2019 Conference of the North American Chapter of the Association for Com-putational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers),第 2 368–2378 页,2019 年。 19

Lukasz Dudziak、Thomas Chau、Mohamed Abdelfattah、Royson Lee、Hyeji Kim 和 Nicholas Lane。 Brp-nas:使用 gcns 的基于预测的 nas。 Advances in neural information processing systems,第 10480–10490 页,2020 年。3

穆拉德·格里达奇、杰·纳纳瓦蒂、卡尔顿·齐因·阿比丁、列侬·门德斯和克里斯蒂娜·麦克。用 于科学发现的代理人工智能:进展、挑战和未来方向的调查。 arXiv preprint arXiv:2503.08979, 2025. 1, 2

11

[Source page 12]

Published as a conference paper at ICLR 2026

郭太成、陈秀英、王雅琪、常睿迪、裴世超、Nitesh V Chawla、Olaf Wiest 和张相亮。基于 大型语言模型的多智能体:进展和挑战的调查。 Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence,第 804 8–8057 页,2024 年。2 Dan Hendrycks、Collin Burns、Steven Basart、Andy Zou、Mantas Ma zeika、Dawn Song 和 Jacob Steinhardt。测量大规模多任务语言理解。在 International Conference on Learning Representations,2021a。 7 Dan Hendrycks、Collin Burns 、Saurav Kadavath、Akul Arora、Steven Basart、Eric Tang、Dawn Song 和 Jacob Steinhardt。 使用数学数据集衡量数学问题的解决能力。 NeurIPS,2021b。 7 洪思瑞、诸葛明臣、陈乔 纳森、郑夏武、程宇恒、王金林、张策耀、王自立、丘嘉诚、林子娟、周立阳、冉晨宇、肖 凌峰、吴成林和 Jürgen Schmidhuber。 MetaGPT:多代理协作框架的元编程。 The Twelfth International Conference on Learning Representations,2024. 1, 2 胡胜然、陆聪和 杰夫·克鲁恩。代理系统的自动化设计。在 The Thirteenth International Conference on Learning Representations,2025a。 1、3 胡悦、蔡玉柱、杜亚欣、 朱新宇、刘向瑞、于子杰、侯雨辰、唐硕和陈思恒。用于软件开发的自我进化多代理网络。 在 The Thirteenth International Conference on Learning Representations,2025b。 1 Dongyoung Hwang、Hyunju Kim、Sunwoo Kim 和 Kijung Shin。 Flowerformer:使用流感知图转换器增 强神经架构编码。 Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition,第 6128–6137 页,2024 年。3 Ganesh Jawahar、Muhammad Abdul-Mageed、Laks VS Lakshmanan 和 Dujian Ding。 Llm 性能预测器 是架构搜索的良好初始化器。 arXiv preprint arXiv:2310.16712, 2023. 10, 16 韩吉、冯玉琪、 孙亚楠。 Cap:nas 的上下文感知神经预测器。 Proceedings of the Thirty-Third International Joint Conference on Artificial Intelligence,第 4219–4227 页,2024 年。 3 Zixuan Ke、Fangkai Jiao、Yfei Ming、Xuan-Phi Nguyen、Austin Xu、Do Xuuan Long 、Minzhi Li、Chengwei Qing、Peifeng Wang、Silvio Savarese 等。 LLM 推理前沿综述:推 理扩展、推理学习和代理系统。 arXiv preprint arXiv:2504.09037,2025。1, 2 Diederik P King ma 和 Jimmy Ba。 Adam:一种随机优化方法。 arXiv preprint arXiv:1412.6980,2014 年。8 托马斯·N·基普夫和马克斯·韦林。使用图卷积网络的半监督分类。 International Conference on Learning Representations,2017 年。8 刘浩、冯嘉瑞、孔乐成、梁 宁月、陶大成、陈一新、张木涵。一举多得:为所有分类任务训练一个图模型。在 The Twelfth International Conference on Learning Representations,2024a。 8 刘子君、张彦哲 、李鹏、刘阳、杨迪一。由 LLM 支持的动态代理网络,用于面向任务的代理协作。在 First Conference on Language Modeling,2024b。 1、3 Grégoire Mialon、Clémentine Fourrier、 Thomas Wolf、Yann LeCun 和 Thomas Scialom。 GAIA:通用人工智能助手的基准。 The Twelfth International Conference on Learning Representations,2024 年。1 牛博野、宋一 廖、连凯、沉一帆、姚宇、张坤和刘铜良。流程:模块化代理工作流程自动化。在 The Thirteenth International Conference on Learning Representations,2025 年。2

12

[Source page 13]

Published as a conference paper at ICLR 2026

彭亚萌、宋安迪、Vic Ciesielski、Haytham M. Fayek 和张晓君。 Pre-nas:预测辅助进化神经 结构搜索。 Proceedings of the Genetic and Evolutionary Computation Conference,第 1066-107 4 页,2022 年。3 Aske Plaat、Max van Duijn、Niki van Stein、Mike Preuss、Peter van der Putt en 和 Kees Joost Batenburg。 Agentic 大语言模型,一项调查。 arXiv preprint arXiv:2503.23037, 2025. 1, 2 陈谦、刘伟、刘宏章、陈诺、党宇凡、李家豪、程 阳、陈伟泽、苏雨生、丛新、徐巨源、李大海、刘志远、孙茂松。 ChatDev:软件开发的通 信代理。见 Lun-Wei Ku、Andre Martins 和 Vivek Srikumar(编辑), Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),第 15174–15186 页,2024。2, 3 Shuofei Qiao、Runnan F ang、Zhisong Qiu、Xiaobin Wang、Ningyu Zhang、Yong Jiang、Pengjun Xie、Fei Huang 和 Huajun Chen。对代理工作流程生成进行基准测试。 The Thirteenth International Conference on Learning Representations,2025 年。2 尼尔斯·雷默斯 (Nils Reimers ) 和伊琳娜·古列维奇 (Iryna Gurevych)。 Sentence-bert:使用暹罗 bert 网络的句子嵌入。 Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing,2019 年 11 月。8 Emanuele Rossi、Bertrand Charpentier、Francesco Di Giovanni、Fabrizio Frasca、 Stephan Günnemann 和 Michael M Bronstein。边缘方向性改善了异嗜图的学习。在 Learning on graphs conference中,第25-1页。 PMLR,2024。8 尚宇、李宇、赵克宇、马立 凯、刘嘉禾、徐峰利和李勇。 Agentsquare:在模块化设计空间中自动进行 llm 代理搜索。 The Thirteenth International Conference on Learning Representations,2025. 1, 3 施云生、黄正杰 、冯世坤、钟慧、王文静、孙宇。屏蔽标签预测:用于半监督分类的统一消息传递模型。 Proceedings of the Thirtieth International Joint Conference on Artificial Intelligence, IJCAI-21,第 1548–1554 页,2021 年 8 月。8 Tarun Suresh、Revanth Gangi Reddy、Yifei Xu、Zach Nussba um、Andriy Mulyar、Brandon Duderstadt 和 Heng Ji。 CoRNStack:高质量对比数据,用于更 好的代码检索和重新排名。 The Thirteenth International Conference on Learning Representations,2025 年。8 Patara Trirat 和 Jae-Gil Lee。 MONAQ:多目标神经架构查询,用于资源受限设备上的时间序列分析。在 Findings of EMNLP,2025a。 2 帕塔拉·特里拉特 (Patara Trirat) 和李在吉 (Jae-Gil Lee)。 Pasta :神经架构搜索多元时间序列中的异常检测。 IEEE Transactions on Emerging Topics in Computational Intelligence,9(4):2924–2939,2025b。 4、6 Patara Trirat、Wonyong Jeong 和 Sung Ju Hwang。 AutoML-agent:用于全流程 autoML 的多代理 LLM 框架。 Forty-second International Conference on Machine Learning,2025 年。2 Petar Veliˇckovi ́c、Guillem Cucurull、Arantxa Casanova、Adriana Romero、Pietro Liò 和 Yoshu a Bengio。图注意力网络。 International Conference on Learning Representations,2018。8 王文辉,魏福如,李东,包航波,南阳,周明。 Minilm:深度自注意力蒸馏,用于预训练 Transformer 的任务无关压缩。 Advances in neural information processing systems,33:5776–5 788,2020。8 Colin White、Willie Neiswanger、Sam Nolen 和 Yash Savani。神经架构搜索编 码的研究。 NeurIPS,第 20309–20319 页,2020. 4, 6 Colin White、Arber Zela、Binxin Ru、 Yang Liu 和 Frank Hutter。神经架构搜索中的性能预测器有多强大?在 Advances in Neural Information Processing Systems, 2021. 1, 8

13

[Source page 14]

Published as a conference paper at ICLR 2026

吴庆云、Gagan Bansal、张杰宇、吴怡然、李北滨、朱尔康、姜丽、张晓云、张少坤、刘嘉 乐、Ahmed Hassan Awadallah、Ryen W White、Doug Burger 和 Chi Wang。 AutoGen:通过 多代理对话启用下一代 LLM 应用程序。 First Conference on Language Modeling,2024年。1 奚志恒、丁一文、陈文祥、洪博阳、郭洪林、王俊哲、杨丁文、廖晨阳、郭鑫、何伟、高松 阳、陈璐、郑锐、邹一成、桂涛、张琪、邱西鹏、黄玄晶、吴祖玄和蒋玉刚。 AgentGym: 在不同环境中进化基于大型语言模型的智能体,2024 年。 1 奚志恒、陈文祥、郭鑫、何伟 、丁一文、洪博阳、张明、王俊哲、金森杰、周恩宇等。基于大型语言模型的代理的兴起和 潜力:一项调查。 Science China Information Sciences, 68(2):121101, 2025. 1, 2 Frank F. Xu、Y ufan Song、Boxuan Li、Yuxuan Tang、Kritanjali Jain、Mengxue Bao、Zora Z. Wang、Xuhui Zhou、zhitonguo、慕容曹、Mingyang Yang、Hao Yang Lu、Amaad Martin、Zhe Su、Leande r Maben、Raj Mehta、Wayne Chi、Lawrence Jang、谢一清、周书彦、Graham Neubig。 The AgentCompany:对 llm 智能体在现实世界任务中进行基准测试,2024 年。2 Shen Yan、Yu Cheng、Wei Ao、Xiao Zeng 和 Mi Zhang。无监督架构表示学习有助于神经架构搜索吗? Advances in neural information processing systems, 33:12486–12498, 2020。 6 严沉、宋凯强、 刘飞、张咪。 Cate:使用 Transformer 进行计算感知的神经架构编码。在 International Conference on Machine Learning 中,第 11670–11681 页。 PMLR,2021 年。6 杨志林、齐鹏、张赛正、Yoshua Bengio、William Cohen、Ruslan Salakhutdinov 和 Christoph er D. Manning。 HotpotQA:用于多样化、可解释的多跳问答的数据集。见 Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing,第2 369-2380页,2018年。 19 叶锐、唐硕、葛锐、杜亚新、尹振飞、陈思恒、邵静。 MAS-GPT :培训法学硕士构建基于法学硕士的多代理系统。 Forty-second International Conference on Machine Learning,2025 年。3 Siyu Yuan、Kaitao Song、Jiangjie Chen、Xu Tan、Dongsheng Li 和 Deqing Yang。 Evoagent:通过进化算法实现自动多智能体生成。 NAACL,2025。1 张 桂斌、岳彦伟、孙祥国、万冠城、于苗、方俊峰、王坤、陈天龙和程大伟。 G-designer:通 过图神经网络构建多代理通信拓扑。在 ICML,2025a。 3, 7, 16 张嘉译、向金宇、于朝阳、 滕峰伟、陈雄辉、陈佳琪、诸葛名臣、程鑫、洪思瑞、王金林、郑秉南、刘邦、罗宇宇和吴 成林。 AFlow:自动生成代理工作流程。在 The Thirteenth International Conference on Learning Representations,2025b。 1, 3, 7, 16, 18 张元硕、侯雨辰、唐博涵、陈硕、张木 涵、董晓文和陈思恒。 FLORA:GNN 作为代理工作流程性能的预测器。在 The Fourth Learning on Graphs Conference,2025c。 3, 5, 6, 7, 8, 15, 16, 18 诸葛明臣、王文一 、Louis Kirsch、Francesco Faccio、Dmitrii Khizbullin 和 Jürgen Schmidhuber。 GPTSwarm: 作为可优化图的语言代理。在 Forty-first International Conference on Machine Learning, 2024. 1, 3

14

[Source page 15]

Published as a conference paper at ICLR 2026

## 代理预测器的伪代码

我们在下面的算法 1 中展示了所提出的代理预测器框架的伪代码。

Algorithm 1 Overall Procedure of Agentic Predictor Initialization: Multi-View Encoder Enc(·) and Performance Predictor Model MΘ Input: User Instruction (or Task Description) T ∈T and Training Data Dtrain

1: ▷Multi-View Graph Construction (§3.3) 2: Construct a node-aligned view set G = {Gv = (V, E, Xv) | v ∈{prompt, code, operator}} where Xv is the view-specific node features. 3: ▷Cross-Domain Unsupervised Pretraining (§3.4, Optional) 4: Sample M unlabeled workflows W1, W2, ..., WM from multiple domains 5: for each Wi = (Gi, Ci, Pi) do 6: Zi ←Enc(Gi, Ci, Pi) ▷Encode multiview graph, code, and prompts 7: ( ˆGi, ˆCi, ˆPi) ←Dec(Zi) ▷Decode reconstructions 8: end for 9: Lenc = Lrec + Lcon ▷Minimize total pretraining loss 10: ▷Training Performance Predictor (§3.5) 11: Obtain (small) labeled dataset {(Wj, Tj, ej)}N j=1 from Dtrain

12: for each (Wj, Tj) do 13: Zj ←Enc(Wj) ▷Encode workflow 14: Tj ←TaskEncoder(Tj) ▷Encode task description 15: Fj ←MLP([Zj, Tj]) ▷Form joint representation 16: ˆej ←MΘ(Fj) ▷Predict performance 17: end for 18: Train MΘ using binary cross-entropy loss Lpred(ej, ˆej), where {ej}N j=1 19: ▷Predictor-Guided Candidate Ranking 20: Sample K candidate workflows {Wk}K k=1 21: for each Wk do 22: Zk ←Enc(Wk) ▷Encode workflow 23: Fk ←MLP([Zk, T]) ▷Encode task 24: ˆek ←MΘ(Fk) ▷Predict score 25: end for 26: Rank all {Wk} by predicted scores ˆek 27: return top-k ranked workflows for final evaluation

## B 额外的实验结果

本节提供了补充研究,进一步描述了我们的方法:代理控制器 LLM 骨干变化时的稳健性( §B.1);多个 GNN 主干网的消融(§B.2);与少样本 LLM 预测器的比较(§B.3);和分 布外 (OOD) 泛化评估(§B.4)。

B.1 不同 LLM 骨干上的表现

如表 7 所示,我们评估当代理工作流程由不同的法学硕士驱动时预测器性能是否稳健。具体 来说,我们复制我们的评估,同时在 GPT-4o-mini、DeepSeek、Qwen 7B 和 Mistral 7B 之间 交换控制器 LLM,同时保持训练数据构建、多视图编码器和评估协议固定。除了 Mistral 7B 案例之外,Agentic Predictor 表现出稳定的性能,并保留了这些主干中工作流程的相对排名 ,这表明它捕获了代理程序的结构和行为规律,而不是任何单个 LLM 的特质。

B.2 不同 GNN 主干上的性能

我们的主要实验使用 2 层 GCN(隐藏大小 512),遵循 FLORA-Bench(Zhang 等人,2025c )中的标准设置,从而能够与基线预测器进行受控比较。测试

15

[Source page 16]

Published as a conference paper at ICLR 2026

**表 7:不同主干驱动的代理工作流程的结果。**

Domain GPT-4o-mini DeepSeek Qwen 7B Mistral 7B

Model Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility

MLP 83.88 76.16 85.89 71.72 84.25 80.52 89.23 85.07 GCN 82.94 80.40 86.56 75.69 86.71 84.48 92.58 88.48 GAT 83.03 80.25 84.42 75.18 86.98 84.26 92.62 88.72 GCN-II 82.81 79.48 84.34 75.68 85.17 82.71 90.94 85.89 Graph Transformer 83.42 79.83 86.34 73.06 86.76 84.65 92.80 88.87 Dir-GNN 84.85 79.81 85.38 71.27 86.36 84.50 91.87 88.47 One For All 81.24 71.92 84.73 73.23 84.51 80.42 89.13 85.06

Agentic Predictor 85.33 81.42 88.39 76.64 86.99 85.02 92.33 88.69

为了考虑架构敏感性,我们对五个不同的 GNN 主干(GCN、GAT、GCN-II、Graph Transfo rmer 和 Dir-GNN)进行了消融,同时保持提示和代码视图固定。如表 8 所示,所有主干网 络都产生可比的预测精度并复制相同的趋势,这强化了性能改进源于多视图编码和预训练 ,而不是特定的 GNN 设计。这些结果支持了代理预测器与架构无关的性质。

B.3 与 LLM 预测因子的比较

我们使用 GPT-4.1、Claude 4 Sonnet 和 Gemini 2.5 Flash 与使用标准化 LLM-PP 样式模板(Ja wahar 等人,2023)实现的少样本、基于提示的 LLM 分类器进行比较,其中 5 样本且温度 设置为 0。表 9 中的结果与 FLORA-Bench(Zhang 等人,2025c)(评估 DeepSeek-v3)的 先前发现一致,这些表明 LLM 甚至表现不佳,甚至是简单的 MLP 预测器,并且大大落后 于我们基于图的方法。一个可能的原因是提示 LLM 分类器没有利用代理工作流程中存在的 结构化执行模式和工具使用动态。除了准确性之外,提示 LLM 推理还会产生每个样本的货 币和延迟成本,而我们的预测器会在训练时摊销成本。在我们的设置中,在 LLM 提示下为 每个任务生成最多 1,000 个样本的预测大约需要 300 美元,这意味着在全基准规模下费用要 高得多。相比之下,学习的预测器可以在推理时以恒定的每样本计算成本扩展到大型候选集 。总体而言,虽然小样本法学硕士提供了有用的基线,但它们对于大规模代理搜索来说效率 较低且经济性较差。

B.4 分布外 (OOD) 泛化性能

我们研究了实现 OOD 稳健性的两个因素。首先,多视图编码器通过图形、代码和提示视图 联合表示工作流程,所有这些都与架构无关。这种设计允许合并看不见的代理和工具,只 要它们的实现和文本描述可用;图编码器通过结构和属性信号嵌入新实体,而不依赖于固 定 ID。其次,对各种未标记工作流程的跨域无监督预训练为编码器提供了常见结构和行为 主题(例如工具调用模式和推理流程)的先验,从而提高了对不可见配置的鲁棒性。

关于评估,按照 FLORA-Bench 中的 RQ3(Zhang 等人,2025c),我们执行两个级别的 OO D 泛化。 Cross-system generalization: 在一个代理框架(例如 AFlow(Zhang 等人,2025b) )上进行训练并在另一个代理框架(例如 G-Designer(Zhang 等人,2025a))上进行测试 ,以及 cross-domain generalization: 在一组下游任务(例如数学)上进行训练并在训练期间 未观察到的不相交任务(例如编码)上进行测试。如表 10、表 11 和表 12 所示,在这两种 设置中,Agentic Predictor 都保持了强大的性能并保留了相对的工作流程排名,这表明它的 泛化能力超越了分布内记忆。

B.5 预训练阶段的效果(完整结果)

由于从代理工作流程中获取大量真实标签的成本很高,因此我们研究了跨域无监督预训练 (表示为代理预测器+)是否有利于标记实例有限的设置。我们将标签比率从 0.1 更改为 0.5 ,从基准测试中所有数据集的训练分割中选择标记样本。具体来说,我们构造一个

16

[Source page 17]

Published as a conference paper at ICLR 2026

**表 8:Agentic Predictor 不同 GNN 主干的结果。**

Domain Code Generation Math Problem Common Reasoning Average

GNN Backbone Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility

GCN 85.62 80.08 79.56 74.08 87.96 91.47 84.38 81.88 GAT 83.74 73.11 75.86 67.03 86.95 87.20 82.19 75.78 GCN-II 84.71 73.83 76.68 68.41 86.76 86.04 82.72 76.09 Graph Transformer 83.22 78.17 76.64 70.03 86.88 89.50 82.25 79.23 Dir-GNN 84.62 79.64 80.26 75.03 87.93 94.77 84.27 83.15

**表 9:比较 Agentic Predictor 和基于 LLM 的少秀 cl 之间的争论 亚化。**

**图 4:Agentic Predictor 与不同标签比率的基线之间的准确性(上)和实用性(下)比较。**

![图 4](articles/a64/images/a64-004.png)

通过跨代码、数学和推理任务以及 AFlow 和 G-Designer 框架汇集来自 FLORA-Bench 剩余 训练部分的所有工作流配置,在池中均匀采样,无需额外的重复数据删除或域重新加权, 从而实现未标记语料库。这会产生 M = 232, 104 个不同的样本(≈ 6.56% 代码,2.86% 数 学,90.58% 推理)。不包含验证和测试工作流程或标签以避免泄漏。我们对所提出的多视 图编码器进行预训练,批量大小为 32,持续 20 个周期。

根据正文中的平均结果,我们在 0.5 到 0.1 的不同标签比率下,对三个任务领域(代码生成 、数学问题和推理)的准确性(顶行)和效用(底行)进行了全面比较(图 4)。

在所有设置中,我们提出的框架 Agentic Predictor 及其预训练变体 Agentic Predictor+ 始终优 于基线模型,尤其是在资源匮乏的情况下。在代码生成领域(图 4a、4e),随着标签比率 的降低,Agentic Predictor+ 实现了卓越的准确性和显着更高的实用性,优于所有基于图和非 图的基线。同样,对于数学问题(图 4b、4f),即使标记数据减少,Agentic Predictor+ 也能 保持稳定的准确性,同时显着提高实用性,表明在标签稀缺条件下具有更好的性能。在推理 任务中(图 4c、4g),尽管模型之间的准确度增量很窄,但 Agentic Predictor+ 在所有标签 比率上都保持了强大的效用,突出了其泛化的鲁棒性。当跨域进行平均时(图 4d、4h),A gentic Predictor+ 在有限的监督下在这两个指标上都显示出明显的优势。实用性的改进尤其 突出,这表明我们的预训练编码器捕获了可增强决策的可转移表示,即使在微调数据稀疏的 情况下也是如此。这些发现验证了无监督预训练阶段的有效性,并强调了跨域数据集对于预 训练的重要性。

17

[Source page 18]

Published as a conference paper at ICLR 2026

**表 10:在 AFlow 上训练并在 G-Designer 上测试时的结果。**

Domain Code Generation Math Problem Common Reasoning Average

Model Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility

GCN 56.76 54.29 49.64 51.92 61.37 54.13 55.92 53.45 GAT 57.25 56.05 48.29 48.71 57.03 53.12 54.19 52.63 GCN-II 64.16 62.67 48.85 50.56 65.55 52.76 59.52 55.33 Graph Transformer 60.83 58.39 47.73 46.65 55.88 48.87 54.81 51.30 One For All 58.97 53.25 50.60 51.02 63.84 55.22 57.80 53.16

Agentic Predictor 65.02 64.91 53.62 52.83 67.51 57.74 62.05 58.49

**表 11:在 G-Designer 上训练并在 AFlow 上测试时的结果。**

Domain Code Generation Math Problem Common Reasoning Average

Model Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility

GCN 58.21 57.33 67.57 54.63 57.51 53.37 61.10 55.11 GAT 59.29 59.68 66.34 52.70 56.07 50.38 60.57 54.25 GCN-II 58.75 61.17 67.32 52.96 55.93 52.19 60.67 55.44 Graph Transformer 60.52 61.44 58.97 57.49 56.50 54.86 58.66 57.93 One For All 62.01 54.57 58.72 61.23 59.40 54.17 60.04 56.66

Agentic Predictor 60.94 59.75 69.11 63.02 58.56 56.73 62.87 59.83

B.6 工作流程优化结果

在主要实验中,我们证明了预测代理工作流性能的可行性和鲁棒性。然而,此类预测是否能 够有效地提高效率以及它们可能在多大程度上导致代理工作流程的性能下降仍然是一个悬而 未决的问题。为了研究这一点,我们评估 whether using Agentic Predictor as a predictor enhances the optimization of agentic workflows compared to alternative baselines。具体来说,我 们测量使用性能预测器时产生的性能改进(或损失)。

为了确保公平比较,我们采用与Zhang等人相同的实验设置。 (2025c),它提供了一个统一的 平台来优化代理工作流程并评估其性能。在每个基准的优化过程中,预测器用于估计候选代 理工作流程的性能。这些预测的性能值被视为指导优化的奖励。优化完成后,将根据保留的 测试任务的准确性分数来评估生成的工作流程的质量。

我们将 Agentic Predictor 与四个基线进行比较:(1)真实基线,它直接评估代理工作流程 以获得真实性能分数(如原始 AFlow 中所做的那样(Zhang 等人,2025b)); (2) 两个基 于 GNN 的强预测器 GCN 和 GAT; (3) 随机基线,分配随机绩效分数作为奖励。该实验针 对五个基准进行:MATH、GSM8K、MBPP、HumanEval 和 MMLU。

如表 13 所示,Agentic Predictor 始终优于随机、GCN 和 GAT 基线,平均准确度得分为 74.4 3%,显着高于随机 (62.56%)、GCN (68.42%) 和 GAT (71.00%)。值得注意的是,与 39.83 美 元的真实成本相比,预测器的搜索成本为零,这一结果强调了 Agentic Predictor 作为优化代 理工作流程的可靠预测器的有效性和效率。请注意,搜索成本为 0,因为预测变量不会产生 任何 LLM 推理成本。请注意,使用性能预测器时的搜索成本实际上为零,因为预测器不会 引发 LLM 推理调用(即,没有任务查询的下游任务执行)来决定当前工作流程是否失败。 在每次通过/失败决策后应用的轻量级 LLM 更新,其成本约为 0.005 − 0.01,在现有工作流 程上使用 GPT-4.1-mini 每轮更新,是所有方法报告成本中的 excluded。

在实际部署中,Agentic Predictor 可以与任何工作流生成器(例如 AFlow)结合使用。在这 种情况下,总体成本分解为 (1) 候选生成 LLM 成本 (shared across all search strategies) 和 (2) 评估成本。我们的预测器通过用廉价但更准确的预测替换大多数候选评估来减少 (2),同时 仅产生一次性训练成本(参见§4.4)。该分析也同样适用于其他预测变量。

18

[Source page 19]

Published as a conference paper at ICLR 2026

**表 12:跨域 OOD 测试结果。 Domain Code-Math Code-Reason Math-Reason Math-Code Reason-Code Reason-Math Average**

Model Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility Accuracy Utility

GCN 48.89 54.07 52.61 53.29 49.38 46.69 50.07 48.75 32.56 50.53 33.42 50.57 44.49 50.65 GAT 45.95 49.42 53.71 57.90 46.83 38.90 51.02 47.40 33.79 52.62 33.42 51.10 44.12 49.56 GCN-II 56.02 44.49 53.44 45.93 50.38 47.36 39.48 51.55 38.13 51.35 36.61 57.93 45.68 49.77 Graph Transformer 47.67 56.18 53.71 57.95 47.90 43.63 54.00 56.20 60.92 52.37 41.77 52.91 51.00 53.21 One For All 36.61 61.11 50.33 39.82 44.92 45.88 65.40 56.24 63.36 50.60 38.08 45.27 49.78 49.82

Agentic Predictor 57.17 61.03 54.22 62.99 53.86 61.75 59.88 60.25 61.60 54.52 62.90 52.69 58.27 58.87

**表 13:基于跨方法所选工作流程的工作流程优化性能。**

Methods Math Problems Code Generation Reasoning Average

MATH GSM8K MBPP HumanEval MMLU DROP HotpotQA Score Search Cost ($)

Ground Truth (AFlow) 87.38 94.53 73.22 97.20 83.10 84.25 69.94 84.23 39.83

Random 78.40 75.23 67.84 76.34 42.87 80.42 16.86 62.56 0.00 GCN 79.22 86.16 68.23 97.46 46.43 82.33 19.14 68.42 0.00 GAT 80.11 86.22 68.62 97.71 57.00 85.83 21.47 71.00 0.00

Agentic Predictor 81.89 92.65 68.42 98.73 79.70 86.25 13.37 74.43 0.00

B.7 可转让性

考虑到 MMLU 基准包含各种推理任务,我们进一步研究了在 MMLU 数据集上训练的预测 器的可迁移性,以确定它们是否可以用于优化类似的推理任务,特别是 DROP(Dua 等人, 2019)和 HotpotQA(Yang 等人,2018)。如表 13 所示,使用 Agentic Predictor 优化的工作 流程在这些任务上实现了具有竞争力的性能:DROP 为 86.25%,HotpotQA 为 13.37%,展 示了显着的可迁移性。虽然 HotpotQA 的性能低于基线,但结果仍然具有广泛的可比性,这 表明通过 Agentic Predictor 优化的工作流程在转移到密切相关的推理任务时保持了显着的有 效性。这凸显了 Agentic Predictor 在工作流优化场景中具有更广泛适用性的实际潜力。

## C 案例研究

本节介绍使用代理预测器作为跨三个领域的奖励函数的工作流程优化过程的定性结果。

C.1 代码生成

HumanEval 数据集上的代码生成工作流程表明,初始解决方案生成步骤通常需要通过明确 的审查和修订周期进行后续细化。通过系统地审查最初生成的代码,并根据自动化测试的 反馈进行有条件的修改,工作流程大大提高了最终解决方案的正确性。这种迭代方法有效 地平衡了计算成本和性能,从而产生了比单步生成始终更加稳健和准确的解决方案。

代码生成工作流程 (HumanEval)

从输入 import Literal 导入workspace.HumanEval.workflows.template.operator作为操作符导入workspace.HumanEval.workf lows.round_19.prompt作为prompt_custom从metagpt.provider.llm_provider_registry导入create_llm_in stance从metagpt.utils.cost_manager导入CostManager

数据集类型 = 文字[“HumanEval”,“MBPP”,“GSM8K”,“数学”,“HotpotQA”,“下降”,“MMLU”]

类工作流程: def __init__( self, 名称: str, llm_config, 数据集: DatasetType,

19

[Source page 20]

## Published as a conference paper at ICLR 2026

) -> None: self.name = name self.dataset = dataset self.llm = create_llm_instance(llm_config) self.llm.cost_manager = CostManager() self.custom = operator.Custom(self.llm) self.custom_code_generate = operator.CustomCodeGenerate(self.llm) self.test = operator.Test(self.llm)

async def __call__(self, problem: str, entry_point: str): """ Implementation of the workflow 1. Generate initial solution using custom_code_generate. 2. Review the solution using custom operator. 3. Test the solution; if test fails, revise using custom operator and retest. """ # Step 1: Generate initial solution initial_solution = await self.custom_code_generate(problem=problem, entry_point= entry_point, instruction="")

# Step 2: Review the solution to improve quality reviewed = await self.custom(input=initial_solution[’response’], instruction= prompt_custom.REVIEW_PROMPT)

# Step 3: Test the reviewed solution test_result = await self.test(problem=problem, solution=reviewed[’response’], entry_point=entry_point)

# If test fails, revise solution based on test feedback and retest once if not test_result[’result’]: revised = await self.custom(input=reviewed[’response’] + "\n" + test_result[’ solution’], instruction=prompt_custom.REVISE_PROMPT) test_result = await self.test(problem=problem, solution=revised[’response’], entry_point=entry_point) final_solution = revised[’response’] if test_result[’result’] else reviewed[’ response’] else: final_solution = reviewed[’response’]

## return final_solution, self.llm.cost_manager.total_cost

## C.2 数学问题

在使用 MATH 数据集解决数学问题时,工作流程通过生成多个候选解决方案来利用集成策 略,然后通过自洽集成步骤选择最一致的解决方案。然后通过额外的审查流程进一步完善 所选的解决方案。这种组合的集成和审查机制显着提高了解决方案质量,突出了集成技术 在解决复杂数学推理任务中的价值,同时保持受控的计算预算。

## 数学问题 (MATH) 的工作流程

从输入导入文字导入workspace.MATH.workflows.template.operator作为运算符导入workspace.MAT H.workflows.round_88.prompt作为prompt_custom从metagpt.provider.llm_provider_registry导入create _llm_instance从metagpt.utils.cost_manager导入CostManager

DatasetType = Literal["HumanEval", "MBPP", "GSM8K", "MATH", "HotpotQA", "DROP", "MMLU"]

类工作流程: def __init__( self, name: str, llm_config, dataset: DatasetType, ) -> None: self.name = name self.dataset = dataset self.llm = create_llm_instance(l lm_config) self.llm.cost_manager = CostManager() self.custom = operator.Cust om(self.llm) self.sc_ensemble = 运算符.ScEnsemble(self.llm)

## 20

[Source page 21]

## Published as a conference paper at ICLR 2026

async def __call__(self, problem: str): """ Implementation of the workflow with ensemble and review step """ # Generate multiple candidate solutions using custom operator with different instructions candidates = [] for i in range(3): response = await self.custom(input=problem, instruction=prompt_custom.SOLVE_PROMPT + f" Attempt {i+1}.") candidates.append(response[’response’])

# Use self-consistency ensemble to select the best solution ensemble_result = await self.sc_ensemble(solutions=candidates, problem=problem) best_solution = ensemble_result[’response’]

# Review and refine the best solution review_response = await self.custom(input=problem + "\nSolution to review:\n" + best_solution, instruction=prompt_custom.REVIEW_PROMPT) final_solution = review_response[’response’]

## return final_solution, self.llm.cost_manager.total_cost

## C.3 推理任务

对于 MMLU 数据集上的推理任务,工作流程结合了多种生成技术,包括自定义生成的解决 方案以及由专门的答案生成操作员生成的不同提示和答案,以使初始候选答案多样化。自一 致性集成步骤有效地选择了最一致的候选者,随后对其进行严格的审查和格式验证步骤。这 个细致的过程,包括有条件的重新生成和修改,以确保严格遵守指定的答案格式,事实证明 ,在提高最终答案的准确性和可靠性方面非常有效。

## 推理任务 (MMLU) 工作流程

from typing import Literal import workspace.MMLU.workflows.template.operator as operator import workspace.MMLU.workflows.round_19.prompt as prompt_custom from metagpt.provider.llm_provider_registry import create_llm_instance from metagpt.utils.cost_manager import CostManager

DatasetType = Literal["HumanEval", "MBPP", "GSM8K", "MATH", "HotpotQA", "DROP", "MMLU"]

class Workflow: def __init__( self, name: str, llm_config, dataset: DatasetType, ) -> None: self.name = name self.dataset = dataset self.llm = create_llm_instance(llm_config) self.llm.cost_manager = CostManager() self.custom = operator.Custom(self.llm) self.answer_generate = operator.AnswerGenerate(self.llm) self.sc_ensemble = operator.ScEnsemble(self.llm)

async def __call__(self, problem: str): """ Implementation of the workflow with multiple custom answers, multiple AnswerGenerate answers, ensemble, review, and revision """ # Step 1: Generate multiple candidate answers using custom operator with a concise prompt custom_answers = [] for _ in range(2): custom_response = await self.custom(input=problem, instruction=prompt_custom. CUSTOM_PROMPT) custom_answer = custom_response[’response’] custom_answers.append(custom_answer)

## 21

[Source page 22]

## Published as a conference paper at ICLR 2026

# Add 1 answer with diversity prompt to increase answer variety custom_diverse_response = await self.custom(input=problem, instruction=prompt_custom. CUSTOM_DIVERSE_PROMPT) custom_answers.append(custom_diverse_response[’response’])

# Step 2: Generate multiple candidate answers using AnswerGenerate operator to increase diversity answergen_answers = [] for _ in range(2): answergen_response = await self.answer_generate(input=problem) answergen_answer = answergen_response[’answer’] answergen_answers.append(answergen_answer)

# Step 3: Ensemble all candidate answers to select the most consistent answer all_answers = custom_answers + answergen_answers ensemble_response = await self.sc_ensemble(solutions=all_answers) ensemble_answer = ensemble_response[’response’]

# Step 4: Review the ensemble answer to ensure format and correctness review_input = problem + "\nAnswer: " + ensemble_answer review_response = await self.custom(input=review_input, instruction=prompt_custom. REVIEW_PROMPT) reviewed_answer = review_response[’response’]

# Step 5: If reviewed answer is not in correct format, regenerate with a stricter prompt if not reviewed_answer.startswith("Answer: Option "): strict_regen_input = problem + "\nPlease provide the final answer strictly in the format ’Answer: Option X’." strict_regen_response = await self.custom(input=strict_regen_input, instruction= prompt_custom.STRICT_REGEN_PROMPT) reviewed_answer = strict_regen_response[’response’]

# Step 6: Revision step to refine the reviewed answer for strict format adherence revision_input = problem + "\nAnswer: " + reviewed_answer revision_response = await self.custom(input=revision_input, instruction=prompt_custom. REVISION_PROMPT) final_answer = revision_response[’response’]

## return final_answer, self.llm.cost_manager.total_cost

## D 大语言模型的使用

在准备本次提交时,我们严格使用 ChatGPT-5 作为语言细化工具,包括润色文本、提高清 晰度以及纠正语法和印刷错误。它的作用仅限于语法纠正、句子重组和重新措辞以提高可读 性。所有模型生成的内容都经过人类作者的彻底审查和修改,以确保准确性、原创性并遵守 研究完整性标准。法学硕士没有对核心研究思想、实验设计或工作的任何实质性智力组成部 分做出贡献。请注意,如上所述,LLM 还可以作为基于 LLM 的预测 (§B.3) 和案例研究 (§C ) 实验的基线。

## 22
