> 原作见[原文](https://arxiv.org/abs/2508.02866)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07 补译回填，非 2026-04 原始归档。

# PROV-AGENT：面向 Agentic Workflow 中 AI Agent 交互的统一溯源模型

**作者**：Renan Souza\*, Amal Gueroudji†, Stephen DeWitt‡, Daniel Rosendo\*, Tirtharkar Ghosal\*, Robert Ross†, Prasanna Balaprakash§, Rafael Ferreira da Silva\*

 *\* 国家计算科学中心，橡树岭国家实验室，田纳西州橡树岭，美国*
 *† 数学与计算机科学部，阿贡国家实验室，伊利诺伊州莱蒙特，美国*
 *‡ 计算科学与工程部，橡树岭国家实验室，田纳西州橡树岭，美国*
 *§ 计算机科学与数学部，橡树岭国家实验室，田纳西州橡树岭，美国*

---

## 摘要

大语言模型（LLM）和其他基础模型正越来越多地被用作 AI Agent 的核心组件。在 agentic workflow 中，这些 Agent 负责任务规划、与人类和对等 Agent 交互，并在跨设施、异构环境中影响科学结果。然而，Agent 可能产生幻觉或推理错误，当一个 Agent 的输出成为另一个 Agent 的输入时，错误会传播扩散。因此，确保 Agent 行为的透明性、可追溯性、可复现性和可靠性，对于评估幻觉风险和减轻其工作流影响至关重要。虽然溯源（provenance）技术长期以来一直在支持这些原则，但现有方法无法捕获和关联以 Agent 为中心的元数据（如 prompt、response、decision）与更广泛的工作流上下文及下游结果之间的联系。本文提出 PROV-AGENT，一种扩展 W3C PROV 标准的溯源模型，利用模型上下文协议（MCP）和数据可观测性，将 Agent 交互集成到端到端工作流溯源中。主要贡献包括：（1）专为 agentic workflow 设计的溯源模型；（2）捕获 agentic 溯源数据的近实时开源系统；（3）跨越边缘、云端和 HPC 环境的跨设施评估，展示对关键溯源查询和 Agent 可靠性分析的支持。

**关键词**：工作流，Agentic Workflow，溯源，谱系，负责任 AI，LLM，Agentic AI

---

## I. 引言

基础模型（通常称为大"X"模型，LxM）向计算工作流的集成正在科学和工业领域快速推进 [1]。这些模型在语言、视觉、时间序列和机器人任务中表现出色，推动了基因组学、化学和制造业的创新。这一趋势催生了 agentic workflow 的出现——其中自主 Agent 负责决策、任务规划，并与人类及其他 Agent 协同。这些 Agent 运行在跨越边缘设备、云端系统和高性能计算（HPC）的异构动态环境中。与具有静态、确定性路径的传统工作流 [2] 不同，agentic workflow 是非确定性的，受近实时数据、自适应决策和持续演化的交互所驱动 [3], [4]。它们通常表现出动态的循环行为：Agent 输出会反馈到后续决策或反馈循环中。

尽管人工智能（AI）Agent 提供了自动化复杂过程的能力，但它们也给透明性、可复现性和可靠性带来了新的挑战。Agent 可能产生幻觉或错误的输出，尤其是在依赖生成式模型时，这些输出会在工作流中传播，使错误叠加，导致难以评估结果的正确性 [5]。当 Agent 的决策影响其他 Agent 或下游任务时，风险被进一步放大——可能影响科学结论或运营结果。溯源数据管理长期以来在提供计算工作流透明性、可复现性和可靠性方面扮演核心角色 [6]。然而，传统溯源方法并非为捕获现代 AI Agent 的内在动态而设计。溯源数据不仅需要捕获数据流和任务执行历史，还需要表示驱动 Agent 决策的推理过程、模型调用和上下文信息。这种详细程度使得当意外或错误行为发生时能够进行严格的根因分析。例如，理解一个令人意外的结果是如何产生的，需要回溯多个 Agent 交互、prompt、response 和中间计算。

一个将 AI Agent 行为视为与传统工作流任务同等重要的第一等组件的统一溯源图，能够实现全面的追溯和分析。该结构支持以下关键查询：（1）什么具体输入数据导致 Agent 做出特定决策？（2）Agent 的决策如何影响工作流内的控制流或数据流？（3）哪些下游输出受到了特定 Agent 交互的影响？（4）错误数据起源于何处，通过哪些 Agent 决策或工作流任务传播？这些问题对于解读结果、调试工作流以及通过优化 prompt 和模型调优来改善 Agent 性能至关重要。

本文在研究工作流溯源的基础上，提出一个同时捕获传统工作流元数据和 AI Agent 交互的框架。主要贡献包括三个方面：（1）PROV-AGENT——一种扩展 W3C PROV [7] 标准并融入模型上下文协议（MCP）[8] 概念的溯源模型，用于表示 Agent 行为及其与数据和工作流任务的连接；（2）用于数据可观测性和运行时 agentic 溯源捕获的开源系统 [9]；（3）涉及边缘设备、云服务和 HPC 系统的跨设施 agentic workflow 初步评估。

---

## II. 背景与相关工作

### A. 面向动态跨设施工作流中 AI Agent 追踪的溯源

Agentic workflow 正在成为科学计算的新范式——自主 AI Agent 被集成到复杂的多步骤过程中。这些 Agent 通常由 LLM 等基础模型驱动，承担传统上由人类或静态脚本完成的职责。它们解读数据、做出决策，并自适应地引导工作流执行。为支持此类 agentic workflow 的开发和编排，已出现多种框架。例如 LangChain [10], [11]、AutoGen [12]、LangGraph [13]、Academy [3] 和 CrewAI [14]，它们支持通过 prompt 交换、调用通常由云端 AI 服务提供商（如 OpenAI、SambaNova）托管的基础模型、以及共享上下文来进行多 Agent 交互。这些框架支持 MCP [8]，后者正在成为学术界和工业界的事实标准。MCP 定义了核心 agentic AI 开发概念，包括工具、prompt、资源、上下文管理，以及可与外部数据源（如知识库或网页）通信的 Agent-客户端架构，用于检索增强生成（RAG）[15]，以动态增强 prompt。

这类工作流面临的一个日益增长的挑战是：管理跨越物理和逻辑分布式设施（包括边缘设备、云服务和 HPC 系统）的执行 [16]–[19]（图 1）。科学实验可能在外部实验室或边缘进行，近实时生成数据。这些数据必须立即传输到 HPC 系统，用于仿真、分析流水线或机器学习（ML）训练过程。这种紧密集成不仅需要跨站点的可靠数据传输，还需要连贯地理解 AI Agent 如何在系统间与这些数据交互。


![图 1](articles/a36/images/a36-001.png)


虽然一些基于 MCP 的 Agent 框架会记录 prompt、response 和 AI 服务调用，但这些数据通常与工作流的其余部分隔离。这种脱节阻碍了对 Agent 交互的上下文化理解或对其下游影响的分析。现有溯源技术缺乏对关键 Agent 制品及其与工作流集成的显式表示。它们通常将工作流建模为静态图，缺少捕获 agentic 行为、动态决策和模型驱动推理所需的语义。我们认为，agentic 溯源——即跟踪 AI Agent 执行的任务及其对工作流中下游非 agentic 任务和数据的影响的溯源数据——提供了将上述元素统一到单个可查询图中的粘合力。这使得可追溯性、根因分析和 Agent 持续改进（如优化 prompt 或调优模型参数以减少幻觉）成为可能，这些对于支持负责任、可复现和可信赖的 AI 驱动决策至关重要 [6]。

### B. W3C PROV 及其在工作流、AI 和 Agent 方面的扩展

W3C PROV 标准 [7] 是一个广泛采用的溯源表示模型，提供了结构化的方式来描述数据是如何产生的、由谁产生、通过什么过程产生。W3C PROV 标准已经定义了 Agent——本工作的核心抽象——作为其三个核心类之一，另外两个是 Entity（数据）和 Activity（过程），Agent 代表负责活动的软件或人类参与者。图 2 展示了这些核心类及其主要关系。


![图 2](articles/a36/images/a36-002.png)


PROV 支持领域和应用特定的扩展，并支撑许多需要标准化、可互操作的复杂过程表示的工作流溯源系统。例如，PROV-DfA [20] 扩展 PROV 以捕获人类引导工作流中的人类行为；ProvONE [21] 添加了工作流特定的元数据，旨在支持现有的工作流管理系统。对于 AI/ML 工作流，PROV-ML [22] 将通用工作流概念与 ML 特定的制品相结合，尤其是模型训练和评估。FAIR4ML [23] 采用以模型为中心的方法来支持 FAIR 原则（可发现性、可访问性、可互操作性和可复现性）。这些工作与我们正交，因为它们定义的是互补概念，而非表示引导工作流的 AI Agent。虽然 W3C PROV 已被扩展用于 Agent 和多 Agent 系统 [24], [25]，但这些早期努力早于 agentic workflow 的出现，缺乏对核心 agentic AI 概念 [26] 及其与更广泛工作流关系的支持。

---

## III. 面向 Agentic Workflow 的溯源模型

PROV-AGENT 是一种溯源模型，用于表示 AI Agent 交互、模型调用及其与 agentic workflow 中非 agentic 任务和数据的关系（图 3）。它扩展了 W3C PROV 并融入 MCP 概念，将 Agent 和传统组件统一为第一等元素。


![图 3](articles/a36/images/a36-003.png)


该模型的核心包含标准工作流结构，如 Campaign、Workflow 和 Task，均建模为 PROV Activity 的子类。Campaign 通过 wasAssociatedWith 与 Person 或 Organization Agent 关联（图中省略以减少混乱）。Task 消耗（PROV used）和产生（PROV generated）领域特定的数据对象（DomainData）。在溯源图中，它们通常包含参数、参数值、KPI、QoI 以及指向存储在其他位置的领域数据文件或数据对象的指针 [27]。Task 还生成两类额外的元数据：SchedulingData 和 TelemetryData。

SchedulingData 包含任务运行的位置信息，包括计算节点、CPU 核心或 GPU ID 等细节。TelemetryData 包含运行时指标，如 CPU 和 GPU 使用率、磁盘使用率。这些数据建模为 DataObject 的子类，而 DataObject 是 PROV Entity 的子类，用基础设施级别的上下文丰富溯源图，服务于可追溯性和性能分析。

我们通过将 AIAgent 建模为抽象 W3C PROV Agent 的子类来扩展它，使 Agent 行为和交互能够自然地集成到更广泛的工作流溯源图中。这种建模不局限于单 Agent 场景。多 Agent 工作流——每个 AI Agent 拥有自己的工具和推理路径——可以在同一个溯源图中实例化，从而表示工作流内的协作或并行 Agent 行为。

遵循 MCP 术语，一个 AI Agent 可以与一个或多个工具执行（AgentTool）关联，每个工具可以通过 PROV wasInformedBy 与一个或多个 AIModelInvocation 关联。每个 AIModelInvocation 使用一个 Prompt 和一个特定的 AIModel，后者持有模型元数据（包括名称、类型、提供商、温度等参数），并生成一个 ResponseData 对象，该对象归属于相应的 Agent。虽然 LLM 更为常见，但 PROV-AGENT 设计为模态无关，支持视觉、音频或多模态推理等其他基础模型，只要它们遵循 prompt-调用-response 的交互模式。

Agent 使用或生成的数据（包括 prompt、response）表示为 DataObject Entity 的子类。这使得 Agent 不仅能消费和产生 DomainData，还能处理系统级和上下文数据，如 SchedulingData 和 TelemetryData。当 DataObject 子类的实例由 Agent 工具生成时，它们归属于（wasAttributedTo）该 Agent 实例。这些额外的数据类型可供 Agent 作为推理或规划的一部分使用，例如通过 RAG 策略用相关的上下文知识增强 prompt。由于这些关系使用标准 PROV 构造（如 used、wasGeneratedBy、wasAssociatedWith 和 wasInformedBy）显式建模，所得到的图是全连接且可查询的。这使得用户能够从最终输出或决策一路追溯到 Agent 推理、prompt、输入数据、系统上下文和执行元数据，解决将 agentic 行为作为端到端工作流一部分进行捕获的关键挑战。

---

## IV. 系统实现与评估

### A. 实现

我们没有从头构建新的溯源系统，而是扩展了 Flowcept [9]——一个开源的分布式溯源框架，专为跨越边缘实验设施、云平台和 HPC 环境的复杂异构工作流而设计。Flowcept 使用联邦式、基于代理的模型，其中原始溯源数据（可能来自不同格式和模式）可以从已埋点的脚本、工作流工具中的数据可观测性钩子（如 Dask、MLflow），以及数据流服务和存储层（如 Redis、Kafka、SQLite、文件系统和对象存储）中在工作流运行期间流式传输 [18]。一个中央整合服务将这些数据统一、整理到持久的溯源数据库中，同时应用 W3C PROV 扩展模型，使其非常适合捕获和上下文化端到端 agentic workflow 中的溯源。

基于 MCP 概念，当 MCP 服务器初始化时，首先创建一个新的 AIAgent 实例，为其分配标识符和名称，以便正确地与其执行的工具关联。Flowcept 支持多种埋点方法，但对于基于 MCP 的工具，最直接的方法是通过装饰器。在通用 Python 函数中，应用 `@flowcept_task` 装饰器可确保函数执行时自动捕获输入、输出以及生成的遥测或调度数据。类似地，由于 MCP 工具具有明确定义的输入参数和返回值，我们引入了一个新装饰器 `@flowcept_agent_tool`，它为每次工具执行创建相应的 AgentTool 执行活动。该活动与执行 Agent 关联，并使用 PROV-AGENT 模型中定义的 PROV 关系链接到其输入和输出。

工具执行通常由一个或多个 AI 模型调用驱动。鉴于我们的驱动用例以及大多数 agentic workflow 用户使用 LLM 作为其 Agent，PROV-AGENT 的首次实现聚焦于支持 LLM，提供了一个通用封装器用于抽象 LLM 对象，兼容来自 CrewAI、LangChain 和 OpenAI 等流行 LLM 接口的模型。当 prompt 发送到云端 LLM 服务提供商（如 OpenAI、SambaNova、Azure）时，封装器捕获 prompt、response、模型元数据（如提供商、名称和温度等参数），以及响应时间等可选遥测数据。图 4 展示了一个带有装饰器并使用 FlowceptLLM 封装器的 MCP 工具示例。模型元数据记录在 AIModel 实例中，每次调用记录为 AIModelInvocation 活动，并根据定义的关系链接到模型、prompt 和 response。当工具依赖于 LLM 结果时，Flowcept 从 AgentTool 到相关 AIModelInvocation 活动建立 wasInformedBy 关系。虽然当前实现仅记录 Agent 的 ID 和名称，但该模型支持扩展元数据，如模型和工具的版本控制状态以及进一步的配置参数。


![图 4](articles/a36/images/a36-004.png)


Flowcept 还提供了一个带有 Streamlit GUI 的 MCP Agent，使用户能够在运行时通过自然语言查询与溯源数据库交互。虽然该 Agent 的细节超出了本文范围，但在下一节中我们展示了它如何帮助用户查询和探索使用 PROV-AGENT 捕获的溯源数据。

### B. 初步评估

本节通过展示 Agent 决策、LLM 交互和工作流任务如何统一在单个溯源图中，评估 PROV-AGENT 及其实现，使用户能够将错误输出追溯到其上游的 prompt、输入和先前决策。

**用例。** 我们在橡树岭国家实验室（ORNL）正在开发的自主增材制造工作流中应用 PROV-AGENT [28]。该工作流将 ORNL 制造示范设施（MDF）的金属 3D 打印机与 ORNL 领导计算设施（OLCF）的 HPC 系统集成，将近实时的传感器数据流式传输到 HPC 仿真，展示了图 1 中通用工作流的一个具体实例。虽然传感器与仿真之间的直接实时数据连接仍在开发中，但我们的实现已经适用于 ORNL 的 Agent 控制循环和分布式设施。在 MDF，传感器驱动逐层收集金属组件制造过程中的数据。这些逐层数据用于估计系统的当前状态。使用模型预测控制 [29] 的方法，前向物理模型探索后续层的决策后果。每个前瞻决策通过分析例程评分。研究人员正在研究通过调用 LLM（gpt-4o，云托管）的 Analysis Agent 工具进行 AI 驱动决策的优势。Agent 使用结构化 prompt，基于评分和 Agent 上下文中的其他数据（如先前决策和用户指导），决定哪个控制结果最适合打印控制。因此，每层的决策都会影响下一层的决策逻辑，使系统能在整个打印过程中学习。然而，由于 Agent 依赖 LLM，存在幻觉或错误输出的风险。由于在此迭代循环中每个决策都影响下一个，单个错误可能跨层传播，可能导致下游输出受损，因此溯源跟踪至关重要。

**端到端溯源图。** 图 5-A 展示了 PROV-AGENT 在增材制造用例中的运作方式。科学家输入实验设置后，驱动器（Sensor_Driver_i）逐层迭代触发传感器。生成的 Sensor_Data_i 流式传输到 HPC 系统，由基于物理的模型（Physics_Model_i）和评估任务（Model_Evaluation_i）处理，产生控制结果和评分。Experiment_Setup、Sensor_Data_i、Control_Result_i 和 Scores_i 建模为 DomainData，其关联的活动为 Task。


![图 5](articles/a36/images/a36-005.png)


对于每一层 i，执行 Agent 决策工具来评估物理模型预测的评分，创建 AgentTool 类的实例（Agent_Tool_i），并与 AIAgent 实例 Analysis_Agent_i 关联。每次工具执行使用物理模型的输出及其评估评分，并通过 LLM_Invocation_i（AIModelInvocation 的实例）调用云端 LLM 模型。LLM 调用显式连接到所使用的 Prompt_i 和生成的 Response_i 实例，response 归属于 Agent 实例。产生的 Agent 决策（Agent_Decision_i）也是 DomainData 的实例，同样归属于 Agent，完成每个 agentic 推理周期。

PROV-AGENT 模式中的若干模型组件在图中有意省略，包括 Campaign、Workflow、TelemetryData 和 SchedulingData。这些类记录在底层的溯源数据库中，但从可视化中排除以减少混乱。活动（如工作流任务和 Agent 工具）链接到指示其运行位置的位置元数据（如边缘、HPC 或云端）。虽然在图中省略，但这些 PROV Location 实体有助于在 Edge-Cloud-HPC 连续体上映射执行。

**PROV-AGENT 支持的查询示例。** 借助 PROV-AGENT，多种新查询可用于支持 Agent 问责和错误/幻觉发生时的追溯。以下展示使用分布式 Edge-Cloud-HPC 工作流（模拟上述 agentic 增材制造工作流）的几个查询示例。

- **Q1. 给定一个 Agent 决策，到第一个输入数据的完整谱系是什么？**
  给定 Agent 决策 Agent_Decision_i，查询遍历到生成它的 Agent_Tool_i，然后到其使用的输入：Scores_i、Control_Result_i 和 Agent_Decision_i-1。这些通过 Model_Evaluation_i 和 Physics_Model_i 追溯到由驱动器为层 i 生成（使用了记录的 Experiment_Setup）的原始 Sensor_Data_i。

- **Q2. 打印第 2 层时，Agent 的决策是什么？可用的评分选项是什么？决策背后的推理是什么？**
  从 Agent_Decision_2 出发，追溯到 Agent_Tool_2，检查输入 Scores_2、Control_Result_2 以及来自 LLM_Invocation_2 的 Response_2，以理解决策上下文。

- **Q3. 当发现一个令人意外的 Agent 决策时，LLM 的 prompt 和 response 是什么？**
  在识别到 Agent 评估第 2 层评分时产生幻觉后，找到意外的 Agent_Decision_2，查询追溯到 Agent_Tool_2 及其关联的 LLM_Invocation_2，检索相应的 Prompt_2 和 Response_2。此查询在 Flowcept Agent 的 Streamlit 聊天 GUI 中展示（图 5-B）。

- **Q4. Agent 决策如何影响后续工作流活动？**
  给定 Agent 决策 Agent_Decision_i 被另一个 Agent_Decision_i+1 使用，查询递归地在路径上的 used/wasGeneratedBy 关系中导航，从 Agent_Decision_i 到最后一层 Agent 决策。

- **Q5. 错误数据起源于何处？如何传播？**
  在识别出错误的 Agent_Decision_i 后，查询向后追踪通过工具、LLM response、模型输出和 Sensor_Data_i 以找到原因，并向前追踪以识别受影响的下游结果。

这些查询展示了 PROV-AGENT 如何实现工作流内 Agent 行为的端到端分析，支持问责、调试和迭代改进。

---

## V. 结论

随着 AI Agent 成为工作流的核心组件，确保透明性、问责性和可复现性至关重要，特别是考虑到它们的非确定性行为和产生幻觉、跨工作流数据和任务传播错误的可能性。PROV-AGENT 通过扩展 W3C PROV 标准并利用模型上下文协议（MCP）来捕获细粒度的 agentic 溯源，解决了这一需求。我们在既有溯源基础上添加了关键 AI Agent 制品——包括工具、prompt、response 和模型调用——并将它们与工作流中的非 agentic 任务和数据集成。这种统一方法不仅支持可追溯性和根因分析，还通过比较不同 prompt 工程改进或模型参数微调的决策来实现 Agent 的持续改进。我们在一个运行在分布式设施上、具有反馈循环和 AI Agent 引导执行的 agentic workflow 用例中展示了开源实现。

据我们所知，这是第一个为 agentic workflow 中 Agent 行为和决策设计的溯源框架。虽然这只是早期的一步，但它建立了一个基础，研究者和实践者可以在其上进一步构建——不仅用于根因分析、可解释性和模型/prompt 微调，还可以探索检测并最终修复 AI 驱动决策中幻觉的新技术。

---

### 致谢

作者感谢 ORNL 团队：Miaosen Chai、Timothy Poteet、Phillipe Austria、Marshall McDonnell、Ross Miller、A.J. Ruckman、Tyler Skluzacek、Feiyi Wang、Sarp Oral、Arjun Shankar 在用例开发中的帮助。ChatGPT-4o 用于辅助润色写作、提高简洁性和检查语法。本研究使用了橡树岭领导计算设施的 HPC 资源，由美国能源部（DOE）科学办公室支持，合同号 DE-AC05-00OR22725。额外的 DOE 支持在合同号 DE-AC02-06CH11357 下提供。

---

### 参考文献

[1] P. Fettke, H.-G. Fill, and J. Köpke, "LLM, LAM, LxM Agent: From Talking to Acting Machines: Insights from the Perspective of Conceptual Modeling," *Enterprise Modelling and Information Systems Architectures (EMISAJ)*, vol. 20, 2025.

[2] F. Suter, T. Coleman, İ. Altınış, R. M. Badia, B. Balis, K. Chard, I. Colonnelli, E. Deelman, P. Di Tommaso, T. Fahringer et al., "A terminology for scientific workflow systems," *Future Generation Computer Systems*, p. 107974, 2025.

[3] J. G. Pauloski, Y. Babuji, R. Chard, M. Sakarvadia, K. Chard, and I. Foster, "Empowering Scientific Workflows with Federated Agents," *arXiv preprint arXiv:2505.05428*, 2025.

[4] R. Ferreira da Silva, M. Abolhasani, D. A. Antonopoulos, L. Biven, R. Coffee, I. T. Foster, L. Hamilton, S. Jha, T. Mayer, B. Mintz et al., "A Grassroots Network and Community Roadmap for Interconnected Autonomous Science Laboratories for Accelerated Discovery," *arXiv preprint arXiv:2506.17510*, 2025.

[5] X. Gu, X. Zheng, T. Pang, C. Du, Q. Liu, Y. Wang, J. Jiang, and M. Lin, "Agent smith: a single image can jailbreak one million multimodal llm agents exponentially fast," in *Proceedings of the 41st International Conference on Machine Learning*, ICML'24. JMLR.org, 2024.

[6] R. Souza, S. Caino-Lores, M. Coletti, T. J. Skluzacek, A. Costan, F. Suter, M. Mattoso, and R. F. Da Silva, "Workflow provenance in the computing continuum for responsible, trustworthy, and energy-efficient ai," in *2024 IEEE 20th International Conference on e-Science (e-Science)*, 2024.

[7] P. Groth and L. Moreau. (2013) W3C PROV: an overview of the prov family of documents. [Online]. Available: https://www.w3.org/TR/prov-overview

[8] "Model context protocol," https://modelcontextprotocol.io/introduction, 2025.

[9] "Flowcept code repository," https://github.com/ORNL/flowcept, 2025.

[10] O. Topsakal and T. C. Akinci, "Creating large language model applications utilizing langchain: A primer on developing llm apps fast," in *International Conference on Applied Engineering and Natural Sciences*, vol. 1, no. 1, 2023, pp. 1050–1056.

[11] B. Auffarth, *Generative AI with LangChain: Build large language model (LLM) apps with Python, ChatGPT, and other LLMs*. Packt Publishing Ltd, 2023.

[12] Q. Wu, G. Bansal, J. Zhang, Y. Wu, B. Li, E. Zhu, L. Jiang, X. Zhang, S. Zhang, J. Liu et al., "Autogen: Enabling next-gen llm applications via multi-agent conversation," *arXiv preprint arXiv:2308.08155*, 2023.

[13] J. Wang and Z. Duan, "Agent AI with langgraph: A modular framework for enhancing machine translation using large language models," *arXiv preprint arXiv:2412.03801*, 2024.

[14] "CrewAI," https://www.crewai.com/, 2025.

[15] Y. Gao, Y. Xiong, X. Gao, K. Jia, J. Pan, Y. Bi, Y. Dai, J. Sun, H. Wang, and H. Wang, "Retrieval-augmented generation for large language models: A survey," *arXiv preprint arXiv:2312.10997*, vol. 2, no. 1, 2023.

[16] S. Murugesan, "The rise of agentic AI: implications, concerns, and the path forward," *IEEE Intelligent Systems*, vol. 40, no. 2, pp. 8–14, 2025.

[17] D. B. Acharya, K. Kuppan, and B. Divya, "Agentic ai: Autonomous intelligence for complex goals–a comprehensive survey," *IEEE Access*, 2025.

[18] R. Souza, T. J. Skluzacek, S. R. Wilkinson, M. Ziatdinov, and R. F. da Silva, "Towards lightweight data integration using multi-workflow provenance and data observability," in *IEEE International Conference on e-Science*, 2023.

[19] R. Ferreira da Silva, D. Bard, K. Chard, d. W. Shaun, I. T. Foster, T. Gibbs, C. Goble, W. Godoy, J. Gustafsson, U.-U. Haus, S. Hudson, S. Jha, L. Los, D. Paine, F. Suter et al., "Workflows community summit 2024: Future trends and challenges in scientific workflows," 2024.

[20] R. Souza and M. Mattoso, "Provenance of dynamic adaptations in user-steered dataflows," in *Provenance and Annotation of Data and Processes (IPAW)*. Cham: Springer International Publishing, 2018, pp. 16–29.

[21] Y. Cao, C. Jones, V. Cuevas, M. Jones, B. Ludäscher, T. M. McPhillips, P. Missier, C. R. Schwalm, P. Slaughter, D. Vieglais, L. Walker, and Y. Wei, "Provone: extending prov to support the dataone scientific community."

[22] R. Souza, L. G. Azevedo, V. Lourenço, E. Soares, R. Thiago, R. Brandão, D. Civitarese, E. Vital Brazil, M. Moreno, P. Valduriez, and M. Mattoso, "Workflow provenance in the lifecycle of scientific machine learning," *Concurrency and Computation: Practice and Experience*, vol. 34, no. 14, p. e6544, 2022.

[23] L.-J. Castro, D. Garijo, D. Rebholz-Schuhmann, D. Solanki, J. T. Ciuciu-Kiss, D. Katz, L. Eklund, and G. Bharathy, "FAIR4ML Metadata Schema," https://w3id.org/fair4ml, 2025.

[24] D. B. Davis, J. Featherston, M. Fukuda, and H. U. Asuncion, "Data provenance for multi-agent models," in *2017 IEEE 13th International Conference on e-Science (e-Science)*. IEEE, 2017, pp. 39–48.

[25] S. Friedman, J. Rye, D. LaVergne, D. Thomsen, M. Allen, and K. Tunis, "Provenance-based interpretation of multi-agent information analysis," *arXiv preprint arXiv:2011.04016*, 2020.

[26] R. Sapkota, K. I. Roumeliotis, and M. Karkee, "AI agents vs. Agentic AI: A conceptual taxonomy, applications and challenges," *arXiv preprint arXiv:2505.10468*, 2025.

[27] R. Souza, L. Azevedo, R. Thiago, E. Soares, M. Nery, M. A. S. Netto, E. V. Brazil, R. Cerqueira, P. Valduriez, and M. Mattoso, "Efficient runtime capture of multiworkflow data using provenance," in *IEEE eScience*, 2019.

[28] https://intersect-architecture.readthedocs.io/en/latest/examples/aam/index.html.

[29] M. Schwenzer, M. Ay, T. Bergs, and D. Abel, "Review on model predictive control: an engineering perspective," *The International Journal of Advanced Manufacturing Technology*, vol. 117, no. 5, pp. 1327–1349, 2021. [Online]. Available: https://doi.org/10.1007/s00170-021-07682-3
