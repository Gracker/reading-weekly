> 原作见[原文](https://arxiv.org/abs/2502.06975)。arXiv 页面只标注非独占分发许可，未标 CC 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07 补译回填，非 2026-04 原始归档。

# 立场论文：情景记忆是长期 LLM Agent 缺失的关键拼图

**作者**：Mathis Pink¹, Qinyuan Wu¹, Vy Ai Vo², Javier Turek³, Jianing Mu⁴, Alexander Huth⁴, Mariya Toneva¹

**机构**：¹ Max Planck Institute for Software Systems; ² EarthDynamics.ai; ³ Earth Dynamics.ai; ⁴ University of Texas at Austin

**arXiv**：2502.06975v1 [cs.AI] 2025年2月10日

**类型**：立场论文（Position Paper），正在审稿中

---

## 摘要

在动态交互式环境中进行长时间尺度的操作和推理，要求 Agent 不仅能回忆"发生了什么"，还要能回忆"何时发生、如何发生、为什么发生、涉及谁"。这些包含过去事件、动机和结果的丰富痕迹，构成了情境敏感行为的基础——在涉及人类利益相关者和多方参与者的大规模项目中尤为关键。例如，一个未来预期的长期 LLM Agent，如果要协助开发 Linux 这样一个跨越数十年、包含超过 4000 万行代码、还有无数过去的贡献、问题、评论和功能请求的庞大软件项目，就需要持续整合和推理大量不断演化的历史上下文，同时适应新的需求。这类系统的核心必要条件是：每个新 token 的计算成本恒定，且性能随时间稳定或提升。

大型语言模型（LLM）正从文本补全工具演变为在动态环境中运行的完整 Agent，必须解决持续学习和长期知识保留的挑战。许多生物系统通过情景记忆（episodic memory）来解决这些挑战——情景记忆支持对实例特定上下文的单次学习。受此启发，本文提出了一个面向 LLM Agent 的框架，围绕情景记忆的五项关键属性，这些属性是适应性和情境敏感行为的基础。随着各种研究努力已经覆盖了这些属性的部分内容，本立场论文认为，现在是时候对情景记忆进行显式、整合性的聚焦，以推动长期 Agent 的发展。为此，本文概述了一个路线图，将多个研究方向联合起来，以支持情景记忆的全部五项属性，从而实现更高效的长期 LLM Agent。

当前的研究方向从不同角度攻克长期保留和适应的问题，并取得了令人印象深刻的进展。然而，仍然缺乏能够在恒定成本下长时间保留相关上下文信息且不降低性能的方法——这是 LLM Agent 在许多长期场景中大规模采用的必要条件。

---

## 1. 引言

大型语言模型（LLM）正迅速超越其作为文本补全引擎的起源，演变为能够在复杂环境中执行有意义行动的Agent化系统（Xi et al., 2023）。这一转变可以催生一系列实际应用，包括：自主研究助手（Schmidgall et al., 2025），辅助文献综述、数据分析和假设生成；个性化客户支持（Li et al., 2024b），回忆过往交互以提供一致且定制化的帮助；交互式辅导系统（Lin et al., 2023），跟踪学习进度并回顾困难概念以确保有效的个性化教育。这些多样化应用暗示了 LLM 在实现具有意义和情境敏感交互的智能 Agent 方面的巨大潜力。

与此同时，许多生物系统通过一个专门的记忆系统来解决在持续演化环境中行动的需求，该系统同时支持快速学习和慢速学习：情景记忆（McClelland et al., 1995; Schwartz & Evans, 2001; O'Reilly & Norman, 2002; O'Reilly et al., 2014; Kumaran et al., 2016; Liao & Losonczy, 2024）。在本立场论文中，我们论证认为，对 LLM Agent 在长时间尺度上有效运行的不断增长的需求，加上长上下文模型、外部记忆系统和高效微调方法的持续进展，使得情景记忆成为一个及时的框架，用以统一推动真正的长期 LLM Agent 的发展。

为阐述这一论点，我们按如下方式展开：第2节通过强调五项关键属性来操作化情景记忆的概念，这些属性将情景记忆与生物系统中其他同样对 LLM Agent 有价值的记忆类型区分开来。第3节论证情景记忆作为一个统一目标的地位，展示现有各种改进 LLM 记忆的方法如何分别针对情景记忆中联合的不同属性。第4节强调将这些线索统一在一个共同目标下如何推动更全面的发展，并概述实现情景记忆的路线图。最后，第5节讨论替代观点——在这些观点下，情景记忆对于长期 LLM Agent 而言并非必要。

---

## 2. 为 LLM 操作化情景记忆

为将情景记忆的概念从认知科学转移到 LLM Agent 的语境中，我们突出情景记忆中对 LLM Agent 有用的五项属性，这些属性将情景记忆与动物和人类中的其他记忆类型区分开来。这五项属性自然分为两大类：涉及系统如何操作记忆的属性——即长期存储、显式推理和单次学习；以及涉及存储记忆内容的属性——即实例特定和情境关联。我们首先讨论这五项属性的组合如何将情景记忆与其他记忆类型区分开来，然后详述每项属性及其对 LLM Agent 的效用。

### 2.1. 情景记忆属性的独特组合

情景记忆是动物和人类中存在的多种记忆系统之一，以其独特的属性组合而区别于其他记忆（表1）。其他与情景记忆共享部分（但非全部）属性的生物记忆系统包括：


![表 1](articles/a38/images/a38-002.png)


1. **程序记忆**（Milner, 1962; Cohen & Squire, 1980）：允许长期存储隐式操作或任务行为的记忆，例如产生特定类型的序列，而非对该序列进行推理。
2. **语义记忆**（Collins & Quillian, 1969; Tulving, 1972）：允许长期存储事实知识并使用这些存储的记忆进行显式推理，但缺乏对单次获取信息及其上下文的特定性。
3. **工作记忆**（Baddeley, 1986; Baddeley & Hitch, 1974）：可以共享情景记忆的许多突出属性，但重要区别在于它不支持长期存储。

**表1**：情景记忆与动物和人类中其他相关记忆形式的属性对比。

| 记忆类型 | 长期 | 显式 | 单次 | 实例特定 | 情境关联 |
|----------|------|------|------|----------|----------|
| 情景记忆 | ✓ | ✓ | ✓ | ✓ | ✓ |
| 程序记忆 | ✓ | ✗ | ✗ | ✗ | ✗ |
| 语义记忆 | ✓ | ✓ | ✗ | ✗ | ✗ |
| 工作记忆 | ✗ | ✓ | ✓ | ✓ | ✓ |

情景记忆中这些重要属性的独特组合，使其成为转化到 AI 系统的有 promising 候选。

### 2.2. 情景记忆属性对 LLM Agent 的重要性

#### 2.2.1. 情景记忆操作

**长期存储**。在人类和其他动物中，情景记忆作为长期记忆的一种形式，能够在个体整个生命周期中存储知识（Conway, 2001; Mayes & Roberts, 2001; Squire & Zola, 1996; Hampton & Schwartz, 2004）。这将其与短暂的工作记忆区分开来。对于 LLM Agent，有效的情景记忆系统必须类似地支持跨任意数量 token 的记忆检索。这需要长期记忆机制，在整个与环境的持续交互中维持 Agent 的性能。一个适应性的长期 Agent 不仅要防止性能随时间下降，还应能够通过学习新的通用知识和技能来提升性能。

**显式推理**。在人类记忆的经典理论中，情景记忆被描述为陈述性或显式记忆的子集（Squire & Zola, 1996; Hampton & Schwartz, 2004）。显式记忆的一个定义特征是能够反思和推理记忆内容。在 LLM Agent 的语境中，记忆的显式性是必要的，因为 Agent 需要能够回答关于存储信息的直接查询，或在显式内部推理过程中使用这些信息。

**单次学习**。正如互补学习系统理论所强调的，情景记忆的一个关键特征是能够基于单次暴露来获取记忆（Liao & Losonczy, 2024; Schwartz & Evans, 2001; O'Reilly & Norman, 2002; O'Reilly et al., 2014; McClelland et al., 1995; Kumaran et al., 2016; Das et al., 2024b）。这种快速学习使得对独特经历或事件的快速编码成为可能。对于 LLM Agent，在持续部署可能不提供特定事件的多次变化或重复的环境中，这一能力尤为关键。环境中的某些事件可能只发生一次，因此需要能够有效捕捉和利用单次暴露信息的情景记忆系统。

#### 2.2.2. 情景记忆内容

**实例特定的记忆**。情景记忆存储特定事件序列的信息及其独特的时间上下文（Sugar & Moser, 2019; Colgin et al., 2008）。这种特定性使情景记忆能够捕捉特定发生的独特细节，使其在 Agent 环境中发挥价值——在这些环境中，对特定过去行动及其后果的推理至关重要。这可以包括与 LLM Agent 决策相关的过去推理链。

**情境关联的记忆**。情景记忆将上下文绑定到记忆内容中，例如事件发生的时间、地点和原因（Eichenbaum & Cohen, 2014; O'Keefe & Nadel, 1978; Eichenbaum, 2015）。存储与特定事件相关的多种上下文关系的能力，使得可以基于上下文线索进行检索以及显式的回忆。对于 LLM Agent，这一属性不仅重要的是记住过去发生了什么特定事件，还要记住何时发生、为什么发生以及在什么样的更广泛上下文中发生。

---

## 3. 当前方法

虽然目前已存在许多修改和增强 LLM 记忆的方法，但我们认为它们尚未达到能有效支持长期 LLM Agent 的记忆属性水平。我们将寻求改进 LLM 记忆的现有方法分为三大类，这些类别与情景记忆相关：

1. **上下文记忆方法（In-Context Memory）**：通过优化计算效率和长度泛化来扩展有效上下文长度。
2. **外部记忆方法（External Memory）**：用独立模块增强模型的上下文记忆容量，通常具有更低的 GPU 内存需求和/或计算成本。
3. **参数记忆方法（Parametric Memory）**：修改编码记忆的 LLM 参数（主要从语言建模训练数据中学习）。

在本节中，我们讨论每个类别中捕获情景记忆不同属性的示例（表2）。更重要的是，我们强调它们在孤立地支持 LLM Agent 情景记忆方面的不足。


![表 2](articles/a38/images/a38-003.png)


**表2**：上下文记忆、外部记忆和参数记忆方法未覆盖情景记忆的所有特征。∼ 用于表示某种方法是否恰当地满足了情景记忆的某个方面尚不清楚的情况。

| 记忆方法 | 长期 | 显式 | 单次 | 实例特定 | 情境关联 |
|----------|------|------|------|----------|----------|
| **上下文记忆** | | | | | |
| KV-压缩 | ✗ | ✓ | ✓ | ✓ | ✓ |
| 状态空间模型 | ✗ | ✓ | ✓ | ✓ | ✓ |
| **外部记忆** | | | | | |
| RAG | ✓ | ✓ | ∼ | ∼ | ✗ |
| GraphRAG | ✓ | ✓ | ∼ | ∼ | ∼ |
| **参数记忆** | | | | | |
| 高效微调 | ✓ | ✓ | ✗ | ✗ | ✗ |
| 知识编辑 | ✓ | ∼ | ✓ | ∼ | ✗ |
| 上下文蒸馏 | ✓ | ✓ | ✗ | ✗ | ✗ |

### 3.1. 上下文记忆

上下文记忆（ICM）允许 LLM 通过直接关注遇到的序列的表示，进行单次学习、实例特定和上下文相关的学习（表2）。ICM 的容量要么受到严格限制，要么可扩展但扩展成本高昂，通常需要序列并行化。最近的工作试图通过增加上下文窗口来扩展它，但模型在超出训练暴露的长度泛化方面仍然存在困难。我们回顾现有方法及其在解决这些挑战方面的局限性。

**内存减少**。对于基于 Transformer 的 LLM，多种方法旨在减少内存和计算成本。

稀疏化和压缩方法通过选择性保留相关信息来优化内存使用。稀疏化策略通过将注意力计算限制在序列中最相关的部分来优化内存（Lou et al., 2024），同时减少存储和计算开销。类似地，遗忘机制移除不太有用的 token 以保持效率（Anonymous, 2024）。其他基于压缩的方法通过仅存储最重要的 token 和键值对来动态减少 KV 缓存大小（Liu et al., 2023b; Ge et al., 2024; Tang et al., 2024）。自适应策略进一步在层间精炼压缩（Yang et al., 2024a; Nawrot et al., 2024）或合并相似状态以最小化冗余（Liu et al., 2024a）。

量化方法通过降低精度或选择性存储信息来减少内存占用。量化技术以降低的精度存储键值对（Liu et al., 2024c; Hooper et al., 2024; Yue et al., 2024; Duanmu et al., 2024），允许以相对最小的性能下降获得更大的上下文窗口。

**推理时间减少**。推理期间的效率改进集中在优化 KV 缓存管理和并行化上。分页缓存（Kwon et al., 2023; Lee et al., 2024; Zheng et al., 2024）等技术动态分配内存以适应更长的序列，而不会产生过多的开销。其他方法利用 GPU 内存池和自适应分块（Lin et al., 2024; Agrawal et al., 2024）来高效处理扩展上下文，同时保持快速检索和计算速度。其他策略通过跨层重用 KV 张量（Ye et al., 2024a; Brandon et al., 2024）来提高效率。

最近的工作旨在通过将 token 序列结构化为可检索事件来在 LLM 中引入情景记忆（Fountas et al., 2024），增强长上下文推理并超越基于检索的模型。然而，一个根本性挑战仍然是内存和检索成本的增加：为整个交互历史维护完整的 KV 缓存可能很快变得不切实际，特别是在大规模、长期和多模态应用中。这一局限性是 KV 缓存管理系统的固有问题——系统必须保留整个缓存，导致显著的存储和计算开销。

**Transformer 替代方案以减少内存和推理时间**。除了优化 KV 缓存存储和管理外，还提出了替代架构来解决标准 Transformer 在内存和推理时间方面的局限。

线性注意力（Li et al., 2020; Katharopoulos et al., 2020）通过基于核的或低秩变换近似完整的自注意力，显著降低了计算复杂度并提高了长序列处理的效率。状态空间模型（SSM）（Peng et al., 2023; Gu & Dao, 2023）通过维护固定大小的表示进一步实现了序列处理的线性扩展，使其本质上具有内存效率。混合架构（Goldstein et al., 2024）将这些技术与 Transformer 结合，以压缩 KV 缓存大小同时保持强劲的性能。其他替代方案重构 Transformer 架构本身以提高效率。一些模型（Sun et al., 2024a）修改解码器结构以减少内存使用和延迟，而另一些（Pang et al., 2024）将序列信息压缩为紧凑的表示以提高推理速度和可扩展性。

这些方法增强了 ICM 效率，但它们对压缩、近似和选择性保留的依赖，使其对使用情景记忆进行长期推理的支持有限。这凸显了需要一种保留过去信息的外部记忆结构。KV 缓存优化方法也可能丢弃较早的上下文，导致不可逆的信息丢失和不同的模型行为（Kirsten et al., 2024）。通常，具有恒定成本的方法（如 SSM）在动态环境中难以处理不断扩展的交互历史，而具有增长状态表示的方法在推理时间和 GPU 内存需求方面都会增加。

**长度泛化**。长度泛化是指模型在长序列上保持理解能力的能力，防止性能下降，例如在处理过程中遗忘或丢失上下文（Liu et al., 2024b）。本质上，人类通过存储压缩表示并自适应地检索知识来避免 SSM 的权衡，使我们能够毫不费力地管理不断扩展的信息。

为解决这一问题，轻量级解决方案（Yen et al., 2024; Xiao et al., 2024）创建适配器来处理和检索长输入，然后将内容传递给 LLM。其他方法（Han et al., 2024）精炼注意力模式和位置编码以增强长上下文理解。替代架构（Ye et al., 2024b; Dai et al., 2019）通过差分注意力和段级递归等机制改进长上下文学习。另一种有前景的方法将测试时信息嵌入模型参数，创建一种长期记忆形式（Sun et al., 2024b; Behrouz et al., 2024），将注意力与神经记忆模块结合，实现了对长上下文的适应性，但代价是推理开销增加。这些方法容量有限，在非常长的序列上仍然面临最终的遗忘。

### 3.2. 外部记忆

许多方法提出在信息超出模型的有效操作跨度时存储信息的独立记忆模块。这些增强记忆模型通常在需要使用存储信息的任务上进行评估。因此，这些方法通常具有长期和显式记忆（表2）。然而，它们通常缺乏将存储的记忆相互关联的信息——特别是关于模型如何获取记忆的上下文细节，或帮助区分特定实例的细节。它们通常不在单次学习上进行评估，特别是对于特定实例。最后，缺乏从这些实例中泛化信息并更新参数记忆的提案（图1a）。下面我们回顾一些相关的外部记忆方法并阐述关键示例以说明这些不足。


![图 1](articles/a38/images/a38-001.png)


**带循环控制器的槽位记忆**。在 Transformer 时代之前，记忆增强的一个关键进展是在主神经网络外部构建可学习的记忆模块（Bordes et al., 2015; Graves et al., 2014; Sukhbaatar et al., 2015）。外部记忆存储在独立槽位中，通过循环记忆控制器进行更新。这些模型被证明比原始长短期记忆（LSTM）网络能保留更长期的信息。类似的记忆增强方法已适配到 Transformer 上（Wu et al., 2022a）。然而，这些方法缺乏存储 LLM Agent 在情景记忆中所需的上下文细节的方式，因为它们严重依赖于输入数据中可用的细节。一个例外设计了记录记忆间时间关系的方法（Graves et al., 2016），但这在增强的 LLM 中尚未实现。

**分布式与槽位记忆**。基于槽位的记忆模块的一个问题是容量受限——无论是槽位数量还是每个槽位表示的维度都有限制。虽然这些模型采用遗忘机制来缓解这一问题，但容量限制仍然影响记忆可以存储多长时间。另一种方法通过以稀疏、分布式的方式存储外部记忆（Wu et al., 2018）而非在槽位中来解决这一缺陷。最近的工作（Das et al., 2024a）将分布式记忆集成到 LLM 中，并表明与基线 LLM 相比，该模型可以在更长的上下文中回忆更多事实。虽然他们展示了如何执行单次记忆更新（事实编辑），但未评估对新事实的单次学习。

**RAG 和 GraphRAG 方法**。检索增强生成（RAG）方法维护一个外部信息数据库，将其添加到输入数据中以增强 LLM 生成。朴素的 RAG 实现使用嵌入模型对文本块进行编码（Gao et al., 2023），通常没有太多关于原始文本的元数据或上下文细节。（一个例外是保留从数据库中检索文本顺序的工作（Yu et al., 2024）。）虽然文本嵌入模型可以捕获嵌入之间的一些相似性关系，但它们不包含 LLM Agent 在大多数应用中可能需要的丰富关系集合。GraphRAG 模型用结构化图替换向量嵌入数据库，将关系显式编码为节点间的连接（Peng et al., 2024）。尽管如此，这些图编码的关系类型数量有限，即使研究人员超越了现有数据集并直接从输入文本学习构建图（Li et al., 2024a; Edge et al., 2024; Gutiérrez et al., 2025），也缺乏丰富的上下文细节。

**外部存储过去的 LLM 输入和输出**。另一种方法维护过去 LLM 输入的数据库，以避免对类似的未来输入重新计算预测（Wu et al., 2022b; Khandelwal et al., 2020; Yogatama et al., 2021）。在这里，上下文信息（例如区分特定实例的细节）只有在 LLM 输入文本中显式给出时才会被存储。也就是说，记忆更加依赖于输入数据，限制了测试时的泛化。一种提议通过为上下文制定长期记忆模块来缓解这一问题，该模块根据当前输入用 LLM 激活值进行更新（Behrouz et al., 2024）。其他方法额外存储 LLM 输出，如生成的文本（Cheng et al., 2023）、摘要（Wang et al., 2024a; Lee et al., 2023）、思维链步骤（Liu et al., 2023a; Lu et al., 2023）和提取的关系三元组（Modarressi et al., 2025）。一种专用于聊天交互的方法将时间戳和用户人设档案作为上下文存储（Zhong et al., 2024）。这些修改使得能够存储对 LLM Agent 有用的上下文细节。然而，指定上下文细节的类型是限制性的，最好将其与更可学习和灵活的存储上下文的机制相结合。

**学习与外部记忆交互**。上述方法可能会微调或指示 LLM 与外部记忆交互并更新它。也就是说，LLM 学习记忆控制器的功能。例如，几种 RAG 方法微调 LLM 以更好地利用检索到的内容（Gao et al., 2023）。其他方法定义 LLM 应如何与记忆交互，要求它们学习特定的 API 调用（Modarressi et al., 2025）或记忆层次结构（Packer et al., 2024）。这些提供了向外部记忆添加信息的可能机制，如上下文细节和特定实例。然而，目前的大多数工作没有考虑如何修改 LLM 以跨特定实例进行泛化，从而将新知识存储到 LLM 参数中（图1a）。Behrouz et al. (2024) 提出了一种通过添加独立于数据的记忆系统（又称元记忆、持久记忆）来跨实例泛化的方法，作为更依赖数据的记忆模块的补充。然而，独立于数据的记忆被认为更接近任务记忆而非知识蒸馏，且元记忆参数与 LLM 本身保持分离。

### 3.3. 参数记忆

这类记忆允许 LLM 处理输入中的信息以获得适当的输出。参数记忆值最初通过在预训练数据集上的反向传播学习。在此过程中，参数记忆倾向于捕获从语法到常识和事实知识的通用知识和规则。由于参数记忆的庞大体积，预训练所需的数据量通常非常大，遵循幂律（Kaplan et al., 2020）。通常，参数记忆在训练后固定，即在推理时不随输入变化。

一个相关的研究方向聚焦于在资源有限时，使 LLM 参数适应特定领域、任务或应用。近年来已经开发了高效微调方法来解决这一过程的运行时间和内存消耗问题。另一种选择是提出了蒸馏技术来更新知识并在模型中传播。一个关键挑战是需要更新特定事实知识而不干扰其他知识。某些事实可能随时间变化，需要对模型参数进行精准的手术式更新。提出这些更新的工作路线被称为知识编辑。

**高效微调**。已提出多种方法来降低将模型更新到特定领域所需的计算需求（硬件内存）。其中，低秩适配（LoRA）（Hu et al., 2022）通过应用加性低秩近似更新来移动模型参数。几种方法提出了其他方式，通过减少和局部化更新来进一步提高效率（Wang et al., 2024b; Valipour et al., 2022; Xu et al., 2021; Yin et al., 2024）。其他工作学习的是表示上的修改而非参数上的修改（Wu et al., 2024; Yin et al., 2024）。在所有情况下，微调方法需要一个数据集来使模型适应特定任务或领域，即它们不具备单次学习或捕获实例特定和上下文丰富信息的能力。另一方面，额外的微调适配器参数通常在微调过程后冻结，支持信息的长期存储。此外，这些方法往往能在用新捕获的信息更新模型的同时保留推理能力（Wu et al., 2024）。

**知识编辑**。随着环境随时间演化，某些事实知识变得过时（例如，一个国家的总统可能在选举后更换）。知识编辑方法旨在通过对事实知识进行有针对性的更新来修改参数记忆中的事实知识，同时避免对其他事实的干扰。在 ROME（Meng et al., 2023a）和 MEM-IT（Meng et al., 2023b）中，第一步是通过因果干预找到影响特定事实的相关参数（在 MLP 中），然后用低秩模型编辑更新相关参数。另一个研究方向提出训练一个超网络（Cao et al., 2021; Tan et al., 2024）来预测给定要编辑的知识时每个参数的变化量。另一种不同的方法 SERAC 将编辑集合存储在外部记忆中，结合范围检测器和反事实模型来决定何时以及如何应用编辑（Mitchell et al., 2022）。所有知识编辑方法都处理本质上无上下文的事实，使得无法将编辑后的知识置于 Agent-环境交互的历史上下文中。然而，它们模仿了情景记忆从单次实例学习的特征，同时支持长期保留。

知识编辑问题已被扩展到持续学习设置，其中需要按时间顺序进行编辑以纠正模型。这导致了顺序编辑问题：超网络预测质量下降，因为它们未能反映更新后的模型；低秩参数更新相互干扰，导致灾难性遗忘（Gupta et al., 2024）。MELO（Yu et al., 2023）将动态 LoRA 适配到此问题，并引入向量数据库来搜索每层 LoRA 矩阵中动态激活的块的选择。WISE（Wang et al., 2024c）为网络中某些层添加 MLP 输出参数的副本，并在每次新编辑集时更新它们。路由机制决定是使用原始层还是更新后的层。它还使用分片和合并（Yadav et al., 2023）将编辑分布到随机子空间中，以改善泛化和参数利用率。

虽然基于持续学习的知识编辑允许模型随时间整合更新，但它存在根本性的局限。编辑后的知识通常缺乏泛化能力，在推理新关系或在多个步骤上进行推理时表现挣扎（Berglund et al., 2023; Yang et al., 2024b）。这突出了一个关键挑战——知识编辑方法可以引入更新，但不总能确保更深层次的理解或适应性。

**上下文蒸馏**。这些技术背后的理念是将上下文学习到的信息、能力和任务理解通过蒸馏转移到模型参数中。Snell et al. (2022) 提出在教师和学生是同一模型时使用蒸馏，但给学生较少的上下文信息。这能使学生学习到原本依赖于在昂贵且有限的上下文记忆中包含信息和实例的技能和知识表达。此外，Padmanabhan et al. (2023) 提出利用上下文蒸馏将知识注入并在模型中传播。原始模型被提供新的定义和续写。蒸馏过程仅用生成的续写来更新模型的副本，使更新后的模型隐式地条件化于新实体。这有助于将信息传播到参数中（即巩固它），从而改善与这些实体的推理。

---

## 4. 情景记忆作为统一框架

虽然当前工作已经推进了能够处理更长序列的上下文敏感 LLM，但它尚未提供能够支持长期 LLM Agent 的高效学习。现有方法——扩展上下文（工作）记忆、集成外部记忆或更新参数记忆——只分别解决了情景记忆五项基本属性的子集，如第3节所讨论的。这些方法仍然碎片化，阻碍了对新经验的即时吸收和随时间的逐步改进。

我们提出，实现情景记忆提供了一种统一的视角，将组合和 扩展现有方法以推进 LLM Agent 的能力。通过纳入长上下文记忆、外部记忆和更新参数记忆的机制，Agent 可以更无缝地适应新信息、巩固它，并在与环境的扩展交互中防止成本上升或性能下降。这一观点基于互补学习系统理论（O'Reilly et al., 2014; Kumaran et al., 2016; Arani et al., 2022），其中情景记忆是快速学习系统的一部分，存储来自单个实例的信息。随时间推移，这些信息被巩固到存储更稳定、持久知识的慢速学习系统中。

在图1中，我们呈现了一个通用架构和框架，在实现 LLM Agent 情景记忆全部五项关键特性的总体目标下结合了这些元素（如第2节详述）。作为在 LLM Agent 中实现情景记忆的路线图，我们特别呼吁四个主要研究方向（编码、检索、巩固和评测），并在这些领域下提出六个研究问题。

**图1 说明**：具有情景记忆系统的 LLM Agent。LLM Agent 对环境采取行动并从环境中获取反馈。反馈可以来自程序输出（E1）、其他 Agent（E2）、人类（E3）以及外部真实世界数据（E4）。行动可以修改环境的某些部分，并为环境中的人类或其他 Agent 提供反馈。在 Agent 内部，外部记忆系统作为参数记忆和上下文记忆之间的桥梁，同时允许快速编码和检索到上下文记忆（LLM 的上下文窗口）中。(a) 巩固：外部记忆中的片段被巩固到模型更广泛的参数记忆中，以避免容量限制并允许基于特定实例泛化到新的语义知识和程序技能。(b) 编码：有限的上下文记忆可以将其内容卸载到外部记忆中。(c) 检索：存储的片段以后可以被检索并用于恢复上下文记忆中的表示。

### 4.1. 编码

**RQ1：如何将上下文记忆中的信息存储到长期外部记忆库中？**

外部记忆库对于以保留单个实例上下文的结构化方式保留经验至关重要（图1，箭头(b)）。一种直接的方法是将文本块或嵌入存储在非参数化的类 RAG 数据库中，可能辅以元数据用于上下文（Mombaerts et al., 2024）。更结构化的表示（如 GraphRAG）也可以促进上下文敏感的检索。然而，这些类型数据库的容量约束可能使得有必要依赖更压缩的参数化表示。

**RQ2：如何将连续输入分割为离散片段，以及何时将它们存储到外部记忆中？**

一个主要的设计问题是何时以及如何将 Agent 经验的连续流分割为片段以编码到外部记忆中。LLM 已被证明能够将文本分割为有意义的事件，方式类似于人类（Michelmann et al., 2023），最近的方法表明，基于模型惊讶度进一步打包相关片段可以改善长期建模（Behrouz et al., 2024; Fountas et al., 2024）。

利用长上下文的进展可以进一步改善编码，提供一个空间，在其中新片段可以配备丰富的上下文化。大的隐藏状态或扩展的注意力窗口有助于捕获高保真度的上下文信息，这些信息随后可以被编码到外部记忆中的压缩格式中以供未来检索。

### 4.2. 检索

**RQ3：给定外部记忆，如何选择相关的过去片段以进行检索并恢复到上下文记忆中，用于显式推理？**

为了在当前任务中使用过去的经验，Agent 必须在正确的时机检索相关片段，并以适当的机制将它们重新整合到上下文记忆中（图1，箭头(c)）。常见策略包括将检索到的文本 token 前置到输入序列（如 RAG）、操作 Transformer 内的表示状态（例如记忆 token（Bulatov et al., 2022）），或适配内部表示（Wu et al., 2024）。

**RQ4：长上下文 LLM 中的检索机制如何改善和加速外部记忆检索和恢复的优化？**

可以利用长上下文的进展来通知在仍然可行的序列长度下何时以及检索什么。未来的研究可以探索外部记忆与模型前向传播的紧密集成（Berges et al., 2024），并采用跨架构蒸馏（Wang et al., 2025）来加速开发保留上下文记忆许多理想特性同时降低资源成本的外部记忆结构。

### 4.3. 巩固

**RQ5：如何定期将外部记忆内容巩固到 LLM 的基础参数中而不遗忘先前的知识？**

最终，将外部记忆内容合并到模型参数中（图1，箭头(a)）有望允许新的泛化知识在无需显式检索的情况下被使用。这一过程既防止外部记忆溢出，又支持 Agent 的语义和程序骨架对环境的持续适应。相关技术包括上下文蒸馏、参数知识编辑和局部化微调方法，这些方法捕获新遇到的信息而不会与其他知识产生灾难性干扰。关于何时巩固以及如何将许多片段实例压缩为更抽象的参数知识同时保留先前知识和技能，仍然存在开放性问题。

### 4.4. 评测

**RQ6：需要什么新类型的评测基准来评估 LLM Agent 的情景记忆？**

最后，评估情景记忆的有效性需要新的任务和指标。研究应测试长时间延迟后对上下文化事件的回忆，评估 Agent 记忆事件何时、何地以及如何发生的能力。一个此类研究的示例是 Pink et al. (2024) 提出的实例特定时间顺序记忆测试。除了受控的探针外，评测基准必须纳入真实世界的复杂性：Agent 应展示与长时间尺度上编码、检索和巩固过去经验相关的改善的任务性能。

---

## 5. 替代观点

虽然我们论证认为显式的情景记忆框架对于有效的长期和上下文敏感行为是必要的，但也存在替代观点，认为当前或新兴方法在未来可能足以应对，而无需情景记忆的概念来提供指导。

**扩展上下文记忆就足够了**。一种观点认为，长上下文方法的进展——例如改进的 Transformer、状态空间模型或其他具有扩展上下文窗口的架构——将实现对过去信息的几乎无限的访问。支持者声称，更好的位置编码、修改的注意力机制和其他上下文记忆扩展将覆盖 LLM Agent 的大多数相关应用。

**上下文化的外部记忆就足够了**。第二种观点认为，外部记忆结构——如知识图谱或检索增强生成（RAG）系统——可以消除对情景记忆框架的需求。通过将数据块上下文化并存储在结构化图中，这些系统旨在将过去的上下文有效地纳入当前任务。

然而，"无限"的上下文记忆仍然是一个推测性的前景。将有限的上下文窗口扩展到包含 Agent 所需的所有信息，需要预先知道相关信息的最大时间跨度。对于非常长的时间跨度，这将要么产生过高的计算成本，要么需要可能丢失关键细节的压缩方法。仅依赖外部记忆仍将产生高存储成本，并需要遗忘机制。情景记忆框架通过定期将信息巩固到大容量的参数记忆中来解决这些约束（图1，箭头(a)）。这还有一个额外的好处：使 LLM Agent 能随时间慢慢改善，因为它们在遗忘之前会继续从过去学习。

---

## 6. 结论

本立场论文论证认为，要充分实现高效的长期 LLM Agent，我们必须赋予 LLM Agent 情景记忆。我们从认知科学中借用情景记忆这一术语，通过突出五项关键特征来为 LLM 操作化这一概念——这些特征将情景记忆与生物系统中其他类型的记忆区分开来，并论证了每项属性对 LLM Agent 同样重要。我们将 LLM Agent 中对情景记忆的呼吁置于当前文献中，并讨论了情景记忆如何作为现有研究方向的统一目标。最后，我们提供了面向在 LLM 中实现情景记忆的研究问题路线图。通过描述这一研究方向的潜力，我们旨在激发社区范围内的转变——重新思考如何在迈向 Agent 化 AI 的过程中构思和工程化长期记忆——更深入地整合认知科学的经验教训，并在统一的具有广阔前景的目标下汇集现有的机器学习方法。

---

## 参考文献（选录）

> 以下列出论文中引用的关键参考文献。完整参考文献列表见原文。

- **Anonymous (2024)**. Forgetting transformer: Softmax attention with a forget gate. Submitted to ICLR 2024.
- **Arani et al. (2022)**. Learning fast, learning slow: A general continual learning method based on complementary learning system. arXiv:2201.12604.
- **Baddeley (1986)**. Working Memory. Clarendon Press.
- **Behrouz et al. (2024)**. Titans: Learning to memorize at test time. arXiv:2501.00663.
- **Berglund et al. (2023)**. The reversal curse: LLMs trained on "A is B" fail to learn "B is A". arXiv:2309.12288.
- **Bordes et al. (2015)**. Large-scale simple question answering with memory networks. arXiv:1506.02075.
- **Brandon et al. (2024)**. Reducing transformer key-value cache size with cross-layer attention. arXiv:2405.12981.
- **Bulatov et al. (2022)**. Recurrent memory transformer. arXiv:2207.06881.
- **Cao et al. (2021)**. Editing factual knowledge in language models. arXiv:2104.08164.
- **Cheng et al. (2023)**. Lift yourself up: Retrieval-augmented text generation with self-memory. NeurIPS 2023.
- **Cohen & Squire (1980)**. Preserved learning and retention of pattern-analyzing skill in amnesia. Science, 210(4466).
- **Collins & Quillian (1969)**. Retrieval time from semantic memory. J. Verbal Learning and Verbal Behavior, 8(2).
- **Conway (2001)**. Sensory-perceptual episodic memory and its context: Autobiographical memory. Phil. Trans. R. Soc. Lond. B.
- **Dai et al. (2019)**. Transformer-XL: Attentive language models beyond a fixed-length context. ACL 2019.
- **Das et al. (2024a)**. Larimar: Large language models with episodic memory control. arXiv:2403.11901.
- **Das et al. (2024b)**. Larimar: Large language models with episodic memory control. ICML 2024.
- **Duanmu et al. (2024)**. Skvq: Sliding-window key and value cache quantization for large language models. arXiv:2405.06219.
- **Edge et al. (2024)**. From local to global: A graph rag approach to query-focused summarization. arXiv:2404.16130.
- **Eichenbaum (2015)**. The hippocampus as a cognitive map of social space. Neuron.
- **Eichenbaum & Cohen (2014)**. Can we reconcile the declarative memory and spatial navigation views on hippocampal function? Neuron.
- **Fountas et al. (2024)**. Human-like episodic memory for infinite context llms. arXiv:2407.09450.
- **Gao et al. (2023)**. Enabling large language models to generate text with citations. arXiv:2305.14627.
- **Ge et al. (2024)**. Model tells you what to discard: Adaptive kv cache compression for llms. arXiv:2310.01801.
- **Goldstein et al. (2024)**. Goldfinch: High performance rwkv/transformer hybrid. arXiv:2407.12077.
- **Graves et al. (2014)**. Neural turing machines. arXiv:1410.5401.
- **Graves et al. (2016)**. Hybrid computing using a neural network with dynamic external memory. Nature, 538(7626).
- **Gu & Dao (2023)**. Mamba: Linear-time sequence modeling with selective state spaces. arXiv:2312.00752.
- **Gupta et al. (2024)**. Model editing at scale leads to gradual and catastrophic forgetting. arXiv:2401.07453.
- **Gutiérrez et al. (2025)**. Hipporag: Neurobiologically inspired long-term memory for large language models. arXiv:2405.14831.
- **Hampton & Schwartz (2004)**. Episodic memory in nonhumans. Curr. Opin. Neurobiol.
- **Han et al. (2024)**. LM-infinite: Zero-shot extreme length generalization for large language models. NAACL 2024.
- **Hooper et al. (2024)**. Kvquant: Towards 10 million context length llm inference with kv cache quantization. arXiv:2401.18079.
- **Hu et al. (2022)**. LoRA: Low-rank adaptation of large language models. ICLR 2022.
- **Kaplan et al. (2020)**. Scaling laws for neural language models. arXiv:2001.08361.
- **Katharopoulos et al. (2020)**. Transformers are rnns: Fast autoregressive transformers with linear attention. ICML 2020.
- **Khandelwal et al. (2020)**. Generalization through memorization: Nearest neighbor language models. ICLR 2020.
- **Kirsten et al. (2024)**. The impact of inference acceleration strategies on bias of llms. arXiv:2410.22118.
- **Kumaran et al. (2016)**. What learning systems do intelligent agents need? Trends Cogn. Sci., 20(7).
- **Kwon et al. (2023)**. Efficient memory management for large language model serving with pagedattention. SOSP 2023.
- **Li et al. (2020)**. Linear attention mechanism. arXiv:2007.14902.
- **Li et al. (2024a)**. Graphreader: Building graph-based agent to enhance long-context abilities of llms. arXiv:2406.14550.
- **Li et al. (2024b)**. Personal llm agents: Insights and survey. arXiv:2401.05459.
- **Liao & Losonczy (2024)**. Learning, fast and slow: Single- and many-shot learning in the hippocampus. Annu. Rev. Neurosci.
- **Lin et al. (2023)**. AI in intelligent tutoring systems toward sustainable education. Smart Learning Environments, 10(1).
- **Lin et al. (2024)**. Infinite-llm: Efficient llm service for long context with distattention and distributed kvcache. arXiv:2401.02669.
- **Liu et al. (2023a)**. Think-in-memory: Recalling and post-thinking enable llms with long-term memory. arXiv:2311.08719.
- **Liu et al. (2023b)**. Scissorhands: Exploiting the persistence of importance hypothesis for llm kv cache compression. NeurIPS 2023.
- **Liu et al. (2024a)**. Minicache: Kv cache compression in depth dimension for large language models. arXiv:2405.14366.
- **Liu et al. (2024b)**. Lost in the middle: How language models use long contexts. TACL, 12.
- **Liu et al. (2024c)**. Kivi: A tuning-free asymmetric 2bit quantization for kv cache. arXiv:2402.02750.
- **Lou et al. (2024)**. Sparser is faster and less is more: Efficient sparse attention for long-range transformers. arXiv:2406.16747.
- **Lu et al. (2023)**. Memochat: Tuning llms to use memos for consistent long-range open-domain conversation. arXiv:2308.08239.
- **Mayes & Roberts (2001)**. Theories of episodic memory. Phil. Trans. R. Soc. Lond. B.
- **McClelland et al. (1995)**. Why there are complementary learning systems in the hippocampus and neocortex. Psychol. Rev.
- **Meng et al. (2023a)**. Locating and editing factual associations in gpt (ROME). arXiv:2202.05262.
- **Meng et al. (2023b)**. Mass-editing memory in a transformer (MEM-IT). arXiv:2210.07229.
- **Michelmann et al. (2023)**. Large language models can segment narrative events similarly to humans. arXiv:2301.10297.
- **Milner (1962)**. Les troubles de la mémoire accompagnant des lésions hippocampiques bilatérales. Psychol. Méd., 51.
- **Mitchell et al. (2022)**. Memory-based model editing at scale (SERAC). arXiv:2206.06520.
- **Modarressi et al. (2025)**. Memllm: Finetuning llms to use an explicit read-write memory. arXiv:2404.11672.
- **Mombaerts et al. (2024)**. Meta knowledge for retrieval augmented large language models. arXiv:2408.09017.
- **Nawrot et al. (2024)**. Dynamic memory compression: Retrofitting llms for accelerated inference. arXiv:2403.09636.
- **O'Keefe & Nadel (1978)**. The Hippocampus as a Cognitive Map. Oxford Univ. Press.
- **O'Reilly & Norman (2002)**. Hippocampal and neocortical contributions to memory. Trends Cogn. Sci.
- **O'Reilly et al. (2014)**. Complementary learning systems. Cognitive Science.
- **Padmanabhan et al. (2023)**. Propagating knowledge updates to lms through distillation. NeurIPS 2023.
- **Packer et al. (2024)**. Memgpt: Towards llms as operating systems. arXiv:2310.08560.
- **Pang et al. (2024)**. Anchor-based large language models. arXiv:2402.07616.
- **Peng et al. (2023)**. Rwkv: Reinventing rnns for the transformer era. arXiv:2305.13048.
- **Peng et al. (2024)**. Graph retrieval-augmented generation: A survey. arXiv:2408.08921.
- **Pink et al. (2024)**. Assessing episodic memory in llms with sequence order recall tasks. arXiv:2410.08133.
- **Schmidgall et al. (2025)**. Agent laboratory: Using llm agents as research assistants. arXiv:2501.04227.
- **Schwartz & Evans (2001)**. Episodic memory in primates. Am. J. Primatol.
- **Snell et al. (2022)**. Learning by distilling context. arXiv:2209.15189.
- **Squire & Zola (1996)**. Structure and function of declarative and nondeclarative memory systems. PNAS.
- **Sugar & Moser (2019)**. Episodic memory: Neuronal codes for what, where, and when. Hippocampus.
- **Sukhbaatar et al. (2015)**. End-to-end memory networks. NeurIPS 2015.
- **Sun et al. (2024a)**. You only cache once: Decoder-decoder architectures for language models. arXiv:2405.05254.
- **Sun et al. (2024b)**. Learning to (learn at test time): Rnns with expressive hidden states. arXiv:2407.04620.
- **Tan et al. (2024)**. Massive editing for large language models via meta learning. arXiv:2311.04661.
- **Tang et al. (2024)**. Razorattention: Efficient kv cache compression through retrieval heads. arXiv:2407.15891.
- **Tulving (1972)**. Episodic and semantic memory. In Organization of Memory. Academic Press.
- **Valipour et al. (2022)**. Dylora: Parameter efficient tuning of pre-trained models. 
- **Wang et al. (2024a)**. Enhancing large language model with self-controlled memory framework. arXiv:2304.13343.
- **Wang et al. (2024b)**. Roselora: Row and column-wise sparse low-rank adaptation. arXiv:2406.10777.
- **Wang et al. (2024c)**. Wise: Rethinking the knowledge memory for lifelong model editing. arXiv:2405.14768.
- **Wang et al. (2025)**. The mamba in the llama: Distilling and accelerating hybrid models. arXiv:2408.15237.
- **Wu et al. (2018)**. The kanerva machine: A generative distributed memory. ICLR 2018.
- **Wu et al. (2022a)**. Memformer: A memory-augmented transformer for sequence modeling. AACL-IJCNLP 2022.
- **Wu et al. (2022b)**. Memorizing transformers. ICLR 2022.
- **Wu et al. (2024)**. Reft: Representation finetuning for language models. arXiv:2404.03592.
- **Xi et al. (2023)**. The rise and potential of large language model based agents: A survey. arXiv:2309.07864.
- **Xiao et al. (2024)**. Infllm: Training-free long-context extrapolation for llms with an efficient context memory. arXiv:2402.04617.
- **Xu et al. (2021)**. Raise a child in large language model: Towards effective and generalizable fine-tuning. EMNLP 2021.
- **Yadav et al. (2023)**. TIES-merging: Resolving interference when merging models. NeurIPS 2023.
- **Yang et al. (2024a)**. Pyramidinfer: Pyramid kv cache compression for high-throughput llm inference. arXiv:2405.12532.
- **Yang et al. (2024b)**. Do large language models latently perform multi-hop reasoning? arXiv:2402.16837.
- **Ye et al. (2024a)**. Chunkattention: Efficient self-attention with prefix-aware kv cache. arXiv:2402.15220.
- **Ye et al. (2024b)**. Differential transformer. arXiv:2410.05258.
- **Yen et al. (2024)**. Long-context language modeling with parallel context encoding. arXiv:2402.16617.
- **Yin et al. (2024)**. Lofit: Localized fine-tuning on llm representations. arXiv:2406.01563.
- **Yogatama et al. (2021)**. Adaptive semiparametric language models. TACL, 9.
- **Yu et al. (2023)**. Melo: Enhancing model editing with neuron-indexed dynamic lora. arXiv:2312.11795.
- **Yu et al. (2024)**. In defense of rag in the era of long-context language models. arXiv:2409.01666.
- **Yue et al. (2024)**. Wkvquant: Quantizing weight and key/value cache for large language models. arXiv:2402.12065.
- **Zheng et al. (2024)**. Sglang: Efficient execution of structured language model programs. arXiv:2312.07104.
- **Zhong et al. (2024)**. Memorybank: Enhancing large language models with long-term memory. AAAI 2024.

---

> **翻译说明**：本翻译保留了原论文的章节顺序，涵盖标题、摘要、第1-6节全部内容及参考文献选录。公式和符号以可读形式保留。表格已转换为 Markdown 格式。图1的说明以文字描述形式呈现。原论文共14页，参考文献完整列表见原文。

## 参考文献（原文完整列表，编者补入）

> 以下为原文书目，保留英文原样，供核对引用；译文中的选录书目不作删改。

Agrawal, A., Chen, J., ´I˜nigo Goiri, Ramjee, R., Zhang, C., Tumanov, A., and Choukse, E. Mnemosyne: Parallelization strategies for efficiently serving multi-million context length llm inference requests without approximations, 2024. URL https://arxiv.org/abs/ 2409.17264.

Anonymous. Forgetting transformer: Softmax attention with a forget gate. In Submitted to The Thirteenth International Conference on Learning Representations, 2024. URL https://openreview.net/forum? id=q2Lnyegkr8. under review.

Arani, E., Sarfraz, F., and Zonooz, B. Learning fast, learning slow: A general continual learning method based on complementary learning system, 2022. URL https://arxiv.org/abs/2201.12604.

Baddeley, A. D. Working Memory. Clarendon Press, Oxford, UK, 1986.

Baddeley, A. D. and Hitch, G. J. Working memory. In Bower, G. H. (ed.), The Psychology of Learning and Motivation: Advances in Research and Theory, volume 8, pp. 47–89. Academic Press, New York, 1974.

Behrouz, A., Zhong, P., and Mirrokni, V. Titans: Learning to memorize at test time, 2024. URL https://arxiv. org/abs/2501.00663.

Berges, V.-P., O˘guz, B., Haziza, D., tau Yih, W., Zettlemoyer, L., and Ghosh, G. Memory layers at scale, 2024. URL https://arxiv.org/abs/2412.09764.

Berglund, L., Tong, M., Kaufmann, M., Balesni, M., Stickland, A. C., Korbak, T., and Evans, O. The reversal curse: Llms trained on” a is b” fail to learn” b is a”. arXiv preprint arXiv:2309.12288, 2023.

Bordes, A., Usunier, N., Chopra, S., and Weston, J. Large-scale simple question answering with memory networks, 2015. URL https://arxiv.org/abs/ 1506.02075.

Brandon, W., Mishra, M., Nrusimha, A., Panda, R., and Kelly, J. R. Reducing transformer key-value cache size with cross-layer attention. arXiv preprint arXiv:2405.12981, 2024.

Bulatov, A., Kuratov, Y., and Burtsev, M. S. Recurrent memory transformer, 2022. URL https://arxiv. org/abs/2207.06881.

9

Cao, N. D., Aziz, W., and Titov, I. Editing factual knowledge in language models, 2021. URL https://arxiv. org/abs/2104.08164.

Cheng, X., Luo, D., Chen, X., Liu, L., Zhao, D., and Yan, R. Lift yourself up: Retrieval-augmented text generation with self-memory. In Oh, A., Naumann, T., Globerson, A., Saenko, K., Hardt, M., and Levine, S. (eds.), Advances in Neural Information Processing Systems, volume 36, pp. 43780–43799. Curran Associates, Inc., 2023.

Cohen, N. J. and Squire, L. R. Preserved learning and retention of pattern-analyzing skill in amnesia: Dissociation of “knowing how” and “knowing that”. Science, 210(4466): 207–210, 1980.

Colgin, L., Moser, E., and Moser, M. Understanding memory through hippocampal remapping. Trends in Neurosciences, 2008.

Collins, A. M. and Quillian, M. R. Retrieval time from semantic memory. Journal of Verbal Learning and Verbal Behavior, 8(2):240–247, 1969.

Conway, M. Sensory–perceptual episodic memory and its context: Autobiographical memory. Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences, 2001.

Dai, Z., Yang, Z., Yang, Y., Carbonell, J., Le, Q., and Salakhutdinov, R. Transformer-XL: Attentive language models beyond a fixed-length context. In Korhonen, A., Traum, D., and M`arquez, L. (eds.), Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pp. 2978–2988, Florence, Italy, July 2019. Association for Computational Linguistics. doi: 10.18653/v1/P19-1285. URL https: //aclanthology.org/P19-1285/.

Das, P., Chaudhury, S., Nelson, E., Melnyk, I., Swaminathan, S., Dai, S., Lozano, A., Kollias, G., Chenthamarakshan, V., Jiˇr´ı, Navr´atil, Dan, S., and Chen, P.-Y. Larimar: Large language models with episodic memory control, 2024a. URL https://arxiv.org/abs/ 2403.11901.

Das, P., Chaudhury, S., Nelson, E., et al. Larimar: Large language models with episodic memory control. In Proceedings of the 41st International Conference on Machine Learning (ICML), 2024b.

Duanmu, H., Yuan, Z., Li, X., Duan, J., Zhang, X., and Lin, D. Skvq: Sliding-window key and value cache quantization for large language models, 2024. URL https://arxiv.org/abs/2405.06219.



Position: Episodic Memory is the Missing Piece for Long-Term LLM Agents

Edge, D., Trinh, H., Cheng, N., Bradley, J., Chao, A., Mody, A., Truitt, S., and Larson, J. From local to global: A graph rag approach to query-focused summarization, 2024. URL https://arxiv.org/abs/2404.16130.

Eichenbaum, H. The hippocampus as a cognitive map . . . of social space. Neuron, 2015.

Eichenbaum, H. and Cohen, N. Can we reconcile the declarative memory and spatial navigation views on hippocampal function? Neuron, 2014.

Fountas, Z., Benfeghoul, M. A., Oomerjee, A., Christopoulou, F., Lampouras, G., Bou-Ammar, H., and Wang, J. Human-like episodic memory for infinite context llms, 2024. URL https://arxiv.org/abs/ 2407.09450.

Gao, T., Yen, H., Yu, J., and Chen, D. Enabling large language models to generate text with citations, 2023. URL https://arxiv.org/abs/2305.14627.

Ge, S., Zhang, Y., Liu, L., Zhang, M., Han, J., and Gao, J. Model tells you what to discard: Adaptive kv cache compression for llms, 2024. URL https://arxiv. org/abs/2310.01801.

Goldstein, D., Obeid, F., Alcaide, E., Song, G., and Cheah, E. Goldfinch: High performance rwkv/transformer hybrid with linear pre-fill and extreme kv-cache compression, 2024. URL https://arxiv.org/abs/2407. 12077.

Graves, A., Wayne, G., and Danihelka, I. Neural turing machines, 2014. URL https://arxiv.org/abs/ 1410.5401.

Graves, A., Wayne, G., Reynolds, M., Harley, T., Danihelka, I., Grabska-Barwi´nska, A., Colmenarejo, S. G., Grefenstette, E., Ramalho, T., Agapiou, J., et al. Hybrid computing using a neural network with dynamic external memory. Nature, 538(7626):471–476, 2016.

Gu, A. and Dao, T. Mamba: Linear-time sequence modeling with selective state spaces. arXiv preprint arXiv:2312.00752, 2023.

Gupta, A., Rao, A., and Anumanchipalli, G. Model editing at scale leads to gradual and catastrophic forgetting, 2024. URL https://arxiv.org/abs/2401.07453.

Guti´errez, B. J., Shu, Y., Gu, Y., Yasunaga, M., and Su, Y. Hipporag: Neurobiologically inspired long-term memory for large language models, 2025. URL https: //arxiv.org/abs/2405.14831.

Hampton, R. and Schwartz, B. Episodic memory in nonhumans: what, and where, is when? Current Opinion in Neurobiology, 2004.

10

Han, C., Wang, Q., Peng, H., Xiong, W., Chen, Y., Ji, H., and Wang, S. LM-infinite: Zero-shot extreme length generalization for large language models. In Duh, K., Gomez, H., and Bethard, S. (eds.), Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 3991–4008, Mexico City, Mexico, June 2024. Association for Computational Linguistics. doi: 10.18653/v1/2024.naacl-long. 222. URL https://aclanthology.org/2024. naacl-long.222/.

Hooper, C., Kim, S., Mohammadzadeh, H., Mahoney, M. W., Shao, Y. S., Keutzer, K., and Gholami, A. Kvquant: Towards 10 million context length llm inference with kv cache quantization, 2024. URL https: //arxiv.org/abs/2401.18079.

Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., and Chen, W. LoRA: Low-rank adaptation of large language models. In International Conference on Learning Representations, 2022. URL https:// openreview.net/forum?id=nZeVKeeFYf9.

Kaplan, J., McCandlish, S., Henighan, T., Brown, T. B., Chess, B., Child, R., Gray, S., Radford, A., Wu, J., and Amodei, D. Scaling laws for neural language models, 2020. URL https://arxiv.org/abs/2001. 08361.

Katharopoulos, A., Vyas, A., Pappas, N., and Fleuret, F. Transformers are rnns: Fast autoregressive transformers with linear attention. In International conference on machine learning, pp. 5156–5165. PMLR, 2020.

Khandelwal, U., Levy, O., Jurafsky, D., Zettlemoyer, L., and Lewis, M. Generalization through memorization: Nearest neighbor language models. In International Conference on Learning Representations, 2020. URL https:// openreview.net/forum?id=HklBjCEKvH.

Kirsten, E., Habernal, I., Nanda, V., and Zafar, M. B. The impact of inference acceleration strategies on bias of llms. arXiv preprint arXiv:2410.22118, 2024.

Kumaran, D., Hassabis, D., and McClelland, J. L. What learning systems do intelligent agents need? complementary learning systems theory updated. Trends in Cognitive Sciences, 20(7):512–534, July 2016. ISSN 1364- 6613. doi: 10.1016/j.tics.2016.05.004. URL http:// dx.doi.org/10.1016/j.tics.2016.05.004.

Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu, C. H., Gonzalez, J., Zhang, H., and Stoica, I. Efficient memory management for large language model serving with pagedattention. In Proceedings of the 29th Symposium on Operating Systems Principles, SOSP ’23, pp.



Position: Episodic Memory is the Missing Piece for Long-Term LLM Agents

611–626. ACM, October 2023. doi: 10.1145/3600006. 3613165. URL http://dx.doi.org/10.1145/ 3600006.3613165.

Lee, G., Hartmann, V., Park, J., Papailiopoulos, D., and Lee, K. Prompted llms as chatbot modules for long opendomain conversation. In Findings of the Association for Computational Linguistics: ACL 2023. Association for Computational Linguistics, 2023. doi: 10.18653/v1/ 2023.findings-acl.277. URL http://dx.doi.org/ 10.18653/v1/2023.findings-acl.277.

Lee, W., Lee, J., Seo, J., and Sim, J. Infinigen: Efficient generative inference of large language models with dynamic kv cache management, 2024. URL https: //arxiv.org/abs/2406.19707.

Li, R., Su, J., Duan, C., and Zheng, S. Linear attention mechanism: An efficient attention for semantic segmentation. arXiv preprint arXiv:2007.14902, 2020.

Li, S., He, Y., Guo, H., Bu, X., Bai, G., Liu, J., Liu, J., Qu, X., Li, Y., Ouyang, W., Su, W., and Zheng, B. Graphreader: Building graph-based agent to enhance long-context abilities of large language models, 2024a. URL https://arxiv.org/abs/2406.14550.

Li, Y., Wen, H., Wang, W., Li, X., Yuan, Y., Liu, G., Liu, J., Xu, W., Wang, X., Sun, Y., Kong, R., Wang, Y., Geng, H., Luan, J., Jin, X., Ye, Z., Xiong, G., Zhang, F., Li, X., Xu, M., Li, Z., Li, P., Liu, Y., Zhang, Y.-Q., and Liu, Y. Personal llm agents: Insights and survey about the capability, efficiency and security, 2024b. URL https: //arxiv.org/abs/2401.05459.

Liao, Z. and Losonczy, A. Learning, fast and slow: Singleand many-shot learning in the hippocampus. Annual Review of Neuroscience, 2024.

Lin, B., Zhang, C., Peng, T., Zhao, H., Xiao, W., Sun, M., Liu, A., Zhang, Z., Li, L., Qiu, X., Li, S., Ji, Z., Xie, T., Li, Y., and Lin, W. Infinite-llm: Efficient llm service for long context with distattention and distributed kvcache, 2024. URL https://arxiv.org/abs/2401.02669.

Lin, C.-C., Huang, A. Y., and Lu, O. H. Artificial intelligence in intelligent tutoring systems toward sustainable education: a systematic review. Smart Learning Environments, 10(1):41, 2023.

Liu, A., Liu, J., Pan, Z., He, Y., Haffari, G., and Zhuang, B. Minicache: Kv cache compression in depth dimension for large language models, 2024a. URL https://arxiv. org/abs/2405.14366.

Liu, L., Yang, X., Shen, Y., Hu, B., Zhang, Z., Gu, J., and Zhang, G. Think-in-memory: Recalling and postthinking enable llms with long-term memory, 2023a. URL https://arxiv.org/abs/2311.08719.

11

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., and Liang, P. Lost in the middle: How language models use long contexts. Transactions of the Association for Computational Linguistics, 12:157–173, 2024b.

Liu, Z., Desai, A., Liao, F., Wang, W., Xie, V., Xu, Z., Kyrillidis, A., and Shrivastava, A. Scissorhands: Exploiting the persistence of importance hypothesis for llm kv cache compression at test time. In Oh, A., Naumann, T., Globerson, A., Saenko, K., Hardt, M., and Levine, S. (eds.), Advances in Neural Information Processing Systems, volume 36, pp. 52342–52364. Curran Associates, Inc., 2023b.

Liu, Z., Yuan, J., Jin, H., Zhong, S., Xu, Z., Braverman, V., Chen, B., and Hu, X. Kivi: A tuning-free asymmetric 2bit quantization for kv cache. arXiv preprint arXiv:2402.02750, 2024c.

Lou, C., Jia, Z., Zheng, Z., and Tu, K. Sparser is faster and less is more: Efficient sparse attention for long-range transformers. arXiv preprint arXiv:2406.16747, 2024.

Lu, J., An, S., Lin, M., Pergola, G., He, Y., Yin, D., Sun, X., and Wu, Y. Memochat: Tuning llms to use memos for consistent long-range open-domain conversation, 2023. URL https://arxiv.org/abs/2308.08239.

Mayes, A. and Roberts, N. Theories of episodic memory. Philosophical Transactions of the Royal Society of London. Series B: Biological Sciences, 2001.

McClelland, J., McNaughton, B., and O’Reilly, R. Why there are complementary learning systems in the hippocampus and neocortex: Insights from the successes and failures of connectionist models of learning and memory. Psychological Review, 1995.

Meng, K., Bau, D., Andonian, A., and Belinkov, Y. Locating and editing factual associations in gpt, 2023a. URL https://arxiv.org/abs/2202.05262.

Meng, K., Sharma, A. S., Andonian, A., Belinkov, Y., and Bau, D. Mass-editing memory in a transformer, 2023b. URL https://arxiv.org/abs/2210.07229.

Michelmann, S., Kumar, M., Norman, K. A., and Toneva, M. Large language models can segment narrative events similarly to humans, 2023. URL https://arxiv. org/abs/2301.10297.

Milner, B. Les troubles de la m´emoire accompagnant des l´esions hippocampiques bilat´erales. Psychologie M´edicale, 51:39–52, 1962.

Mitchell, E., Lin, C., Bosselut, A., Manning, C. D., and Finn, C. Memory-based model editing at scale, 2022. URL https://arxiv.org/abs/2206.06520.



Position: Episodic Memory is the Missing Piece for Long-Term LLM Agents

Modarressi, A., K¨oksal, A., Imani, A., Fayyaz, M., and Sch¨utze, H. Memllm: Finetuning llms to use an explicit read-write memory, 2025. URL https://arxiv. org/abs/2404.11672.

Mombaerts, L., Ding, T., Banerjee, A., Felice, F., Taws, J., and Borogovac, T. Meta knowledge for retrieval augmented large language models, 2024. URL https: //arxiv.org/abs/2408.09017.

Nawrot, P., Ła´ncucki, A., Chochowski, M., Tarjan, D., and Ponti, E. M. Dynamic memory compression: Retrofitting llms for accelerated inference, 2024. URL https:// arxiv.org/abs/2403.09636.

O’Reilly, R. and Norman, K. Hippocampal and neocortical contributions to memory: Advances in the complementary learning systems framework. Trends in Cognitive Sciences, 2002.

O’Reilly, R., Bhattacharyya, R., Howard, M., and Ketz, N. Complementary learning systems. Cognitive Science, 2014.

O’Keefe, J. and Nadel, L. The Hippocampus as a Cognitive Map. Oxford: Clarendon Press, 1978.

Packer, C., Wooders, S., Lin, K., Fang, V., Patil, S. G., Stoica, I., and Gonzalez, J. E. Memgpt: Towards llms as operating systems, 2024. URL https://arxiv. org/abs/2310.08560.

Padmanabhan, S., Onoe, Y., Zhang, M., Durrett, G., and Choi, E. Propagating knowledge updates to lms through distillation. In Oh, A., Naumann, T., Globerson, A., Saenko, K., Hardt, M., and Levine, S. (eds.), Advances in Neural Information Processing Systems, volume 36, pp. 47124–47142. Curran Associates, Inc., 2023.

Pang, J., Ye, F., Wong, D. F., He, X., Chen, W., and Wang, L. Anchor-based large language models, 2024. URL https://arxiv.org/abs/2402.07616.

Peng, B., Alcaide, E., Anthony, Q., Albalak, A., Arcadinho, S., Biderman, S., Cao, H., Cheng, X., Chung, M., Grella, M., GV, K. K., He, X., Hou, H., Lin, J., Kazienko, P., Kocon, J., Kong, J., Koptyra, B., Lau, H., Mantri, K. S. I., Mom, F., Saito, A., Song, G., Tang, X., Wang, B., Wind, J. S., Wozniak, S., Zhang, R., Zhang, Z., Zhao, Q., Zhou, P., Zhou, Q., Zhu, J., and Zhu, R.-J. Rwkv: Reinventing rnns for the transformer era, 2023. URL https://arxiv.org/abs/2305.13048.

Peng, B., Zhu, Y., Liu, Y., Bo, X., Shi, H., Hong, C., Zhang, Y., and Tang, S. Graph retrieval-augmented generation: A survey, 2024. URL https://arxiv.org/abs/ 2408.08921.

12

Pink, M., Vo, V. A., Wu, Q., Mu, J., Turek, J. S., Hasson, U., Norman, K. A., Michelmann, S., Huth, A., and Toneva, M. Assessing episodic memory in llms with sequence order recall tasks, 2024. URL https://arxiv.org/ abs/2410.08133.

Schmidgall, S., Su, Y., Wang, Z., Sun, X., Wu, J., Yu, X., Liu, J., Liu, Z., and Barsoum, E. Agent laboratory: Using llm agents as research assistants. arXiv preprint arXiv:2501.04227, 2025.

Schwartz, B. and Evans, S. Episodic memory in primates. American Journal of Primatology: Official Journal of the American Society of Primatologists, 2001.

Snell, C., Klein, D., and Zhong, R. Learning by distilling context, 2022. URL https://arxiv.org/abs/ 2209.15189.

Squire, L. and Zola, S. Structure and function of declarative and nondeclarative memory systems. PNAS, 1996.

Sugar, J. and Moser, M. Episodic memory: Neuronal codes for what, where, and when. Hippocampus, 2019.

Sukhbaatar, S., Szlam, A., Weston, J., and Fergus, R. Endto-end memory networks. In Cortes, C., Lawrence, N., Lee, D., Sugiyama, M., and Garnett, R. (eds.), Advances in Neural Information Processing Systems, volume 28. Curran Associates, Inc., 2015. URL https://arxiv. org/abs/1503.08895.

Sun, Y., Dong, L., Zhu, Y., Huang, S., Wang, W., Ma, S., Zhang, Q., Wang, J., and Wei, F. You only cache once: Decoder-decoder architectures for language models, 2024a. URL https://arxiv.org/abs/2405. 05254.

Sun, Y., Li, X., Dalal, K., Xu, J., Vikram, A., Zhang, G., Dubois, Y., Chen, X., Wang, X., Koyejo, S., Hashimoto, T., and Guestrin, C. Learning to (learn at test time): Rnns with expressive hidden states, 2024b. URL https: //arxiv.org/abs/2407.04620.

Tan, C., Zhang, G., and Fu, J. Massive editing for large language models via meta learning, 2024. URL https: //arxiv.org/abs/2311.04661.

Tang, H., Lin, Y., Lin, J., Han, Q., Hong, S., Yao, Y., and Wang, G. Razorattention: Efficient kv cache compression through retrieval heads, 2024. URL https://arxiv. org/abs/2407.15891.

Tulving, E. Episodic and semantic memory. In Tulving, E. and Donaldson, W. (eds.), Organization of Memory, pp. 381–403. Academic Press, New York, 1972.



Position: Episodic Memory is the Missing Piece for Long-Term LLM Agents

Valipour, M., Rezagholizadeh, M., Kobyzev, I., and Ghodsi, A. Dylora: Parameter efficient tuning of pre-trained models using dynamic search-free low rank adaptation, 2022.

Wang, B., Liang, X., Yang, J., Huang, H., Wu, S., Wu, P., Lu, L., Ma, Z., and Li, Z. Enhancing large language model with self-controlled memory framework, 2024a. URL https://arxiv.org/abs/2304.13343.

Wang, H., Liu, T., Li, R., Cheng, M., Zhao, T., and Gao, J. Roselora: Row and column-wise sparse low-rank adaptation of pre-trained language model for knowledge editing and fine-tuning, 2024b. URL https: //arxiv.org/abs/2406.10777.

Wang, J., Paliotta, D., May, A., Rush, A. M., and Dao, T. The mamba in the llama: Distilling and accelerating hybrid models, 2025. URL https://arxiv.org/ abs/2408.15237.

Wang, P., Li, Z., Zhang, N., Xu, Z., Yao, Y., Jiang, Y., Xie, P., Huang, F., and Chen, H. Wise: Rethinking the knowledge memory for lifelong model editing of large language models, 2024c. URL https://arxiv.org/abs/ 2405.14768.

Wu, Q., Lan, Z., Qian, K., Gu, J., Geramifard, A., and Yu, Z. Memformer: A memory-augmented transformer for sequence modeling. In Findings of the Association for Computational Linguistics: AACL-IJCNLP 2022, pp. 308–318. Association for Computational Linguistics, November 2022a. doi: 10.18653/v1/2022.findings-aacl. 29. URL https://aclanthology.org/2022. findings-aacl.29/.

Wu, Y., Wayne, G., Graves, A., and Lillicrap, T. The kanerva machine: A generative distributed memory. In International Conference on Learning Representations, 2018. URL https://openreview.net/forum? id=S1HlA-ZAZ.

Wu, Y., Rabe, M. N., Hutchins, D., and Szegedy, C. Memorizing transformers. In International Conference on Learning Representations, 2022b. URL https: //openreview.net/forum?id=TrjbxzRcnf-.

Wu, Z., Arora, A., Wang, Z., Geiger, A., Jurafsky, D., Manning, C. D., and Potts, C. Reft: Representation finetuning for language models, 2024. URL https: //arxiv.org/abs/2404.03592.

Xi, Z., Chen, W., Guo, X., He, W., Ding, Y., Hong, B., Zhang, M., Wang, J., Jin, S., Zhou, E., Zheng, R., Fan, X., Wang, X., Xiong, L., Zhou, Y., Wang, W., Jiang, C., Zou, Y., Liu, X., Yin, Z., Dou, S., Weng, R., Cheng, W., Zhang, Q., Qin, W., Zheng, Y., Qiu, X., Huang, X.,

13

and Gui, T. The rise and potential of large language model based agents: A survey, 2023. URL https: //arxiv.org/abs/2309.07864.

Xiao, C., Zhang, P., Han, X., Xiao, G., Lin, Y., Zhang, Z., Liu, Z., and Sun, M. Infllm: Training-free longcontext extrapolation for llms with an efficient context memory, 2024. URL https://arxiv.org/abs/ 2402.04617.

Xu, R., Luo, F., Zhang, Z., Tan, C., Chang, B., Huang, S., and Huang, F. Raise a child in large language model: Towards effective and generalizable fine-tuning. In Moens, M.-F., Huang, X., Specia, L., and Yih, S. W.-t. (eds.), Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, pp. 9514–9528, Online and Punta Cana, Dominican Republic, November 2021. Association for Computational Linguistics. doi: 10.18653/v1/2021.emnlp-main. 749. URL https://aclanthology.org/2021. emnlp-main.749/.

Yadav, P., Tam, D., Choshen, L., Raffel, C., and Bansal, M. TIES-merging: Resolving interference when merging models. In Thirty-seventh Conference on Neural Information Processing Systems, 2023. URL https: //openreview.net/forum?id=xtaX3WyCj1.

Yang, D., Han, X., Gao, Y., Hu, Y., Zhang, S., and Zhao, H. Pyramidinfer: Pyramid kv cache compression for high-throughput llm inference, 2024a. URL https: //arxiv.org/abs/2405.12532.

Yang, S., Gribovskaya, E., Kassner, N., Geva, M., and Riedel, S. Do large language models latently perform multi-hop reasoning? arXiv preprint arXiv:2402.16837, 2024b.

Ye, L., Tao, Z., Huang, Y., and Li, Y. Chunkattention: Efficient self-attention with prefix-aware kv cache and two-phase partition, 2024a. URL https://arxiv. org/abs/2402.15220.

Ye, T., Dong, L., Xia, Y., Sun, Y., Zhu, Y., Huang, G., and Wei, F. Differential transformer, 2024b. URL https: //arxiv.org/abs/2410.05258.

Yen, H., Gao, T., and Chen, D. Long-context language modeling with parallel context encoding, 2024. URL https://arxiv.org/abs/2402.16617.

Yin, F., Ye, X., and Durrett, G. Lofit: Localized fine-tuning on llm representations, 2024. URL https://arxiv. org/abs/2406.01563.

Yogatama, D., de Masson d’Autume, C., and Kong, L. Adaptive semiparametric language models. Transactions of the Association for Computational Linguistics, 9:362–373, 04



Position: Episodic Memory is the Missing Piece for Long-Term LLM Agents

2021. ISSN 2307-387X. doi: 10.1162/tacl a 00371. URL https://doi.org/10.1162/tacl_a_00371.

Yu, L., Chen, Q., Zhou, J., and He, L. Melo: Enhancing model editing with neuron-indexed dynamic lora, 2023. URL https://arxiv.org/abs/2312.11795.

Yu, T., Xu, A., and Akkiraju, R. In defense of rag in the era of long-context language models, 2024. URL https: //arxiv.org/abs/2409.01666.

Yue, Y., Yuan, Z., Duanmu, H., Zhou, S., Wu, J., and Nie, L. Wkvquant: Quantizing weight and key/value cache for large language models gains more, 2024. URL https: //arxiv.org/abs/2402.12065.

Zheng, L., Yin, L., Xie, Z., Sun, C., Huang, J., Yu, C. H., Cao, S., Kozyrakis, C., Stoica, I., Gonzalez, J. E., et al. Sglang: Efficient execution of structured language model programs. arXiv preprint arXiv:2312.07104, 2024.

Zhong, W., Guo, L., Gao, Q., Ye, H., and Wang, Y. Memorybank: Enhancing large language models with long-term memory. Proceedings of the AAAI Conference on Artificial Intelligence, 38(17), Mar. 2024. doi: 10.1609/ aaai.v38i17.29946. URL https://ojs.aaai.org/ index.php/AAAI/article/view/29946.

14
