# Chain-of-Tools：在冻结语言模型的 CoT 推理中利用海量未见工具

Mengsong Wu, Tong Zhu, Han Han, Xiang Zhang, Wenbiao Shao, Wenliang Chen  
苏州大学，中国苏州市十梓街 1 号，215006  
{mswumsw,tzhu7,hhan,xzhangxzhang23,wbshao}@stu.suda.edu.cn, wlchen@suda.edu.cn

arXiv:2503.16779v1 [cs.CL] 21 Mar 2025

*本书编者在既有中文稿基础上借助 AI 补译、校订，书目及提示模板保留原文。*

## 摘要

工具学习可以进一步拓宽大型语言模型（LLM）的使用场景。然而，现有的大多数方法要么需要对模型进行微调，使其只能使用训练数据中见过的工具，要么将工具演示添加到提示中，效率较低。本文提出了一种新的工具学习方法 Chain-of-Tools。它充分利用冻结 LLM 的强大语义表示能力，在 CoT 推理中完成工具调用，工具池可以巨大且灵活，可能包含未见过的工具。特别是，为了验证我们的方法在大量未见工具场景中的有效性，我们构建了一个新数据集 SimpleToolQuestions。我们在两个数值推理基准（GSM8K-XL 和 FuncQA）和两个基于知识的问答基准（KAMEL 和 SimpleToolQuestions）上进行了实验。实验结果表明，我们的方法优于基线。我们还识别了模型输出中对于工具选择至关重要的维度，增强了模型的可解释性。我们的代码和数据可在此获取：https://github.com/fairyshine/Chain-of-Tools

## 1. 引言

大型语言模型（LLM）的现实应用（Achiam 等，2023）推动了自主智能体系统的发展（Wang 等，2024，Xi 等，2023），这一方向已成为学界和业界的热门研究课题。LLM 具备综合考量问题的涌现能力（Wei 等，2022a，Zhao 等，2023），因此它驱动的智能体有可能在多轮对话中逐步给用户提供出色的解决方案。尽管 LLM 擅长逻辑推理和拆解问题，计算数学公式或绘画等具体任务仍有很多超出其能力范围。为扩大适用范围，可以给智能体配备外部工具。工具学习（Qin 等，2023a）研究的正是怎样让 LLM 在推理中更好地使用工具。

![Figure 1](images/a35-001.png)

图 1　理想的工具调用过程。以输入问题“明天我的目的地天气如何？”为例。

> 本书编者补译图中内容　用户问明天目的地的天气。智能体逐个词元生成文本。粉色提示要求逐步回答，附相关上下文学习示例。青色为输入问题，黑色为输出，蓝色为工具调用结果。回答为“明天你会参加上海的自然语言处理会议。上海将是晴天……”每次生成词元前，判断器都判断这里是否需要调用工具。否就生成下一个词元（#），是就调用工具，把天气结果“晴”加入回答（#）。回复中的答案是“晴”，思考栏写道“明天你要参加上海的自然语言处理会议。上海天气晴朗。祝你愉快！”调用记录中，POST 1 用明天的日期查日程，GET 1 得到自然语言处理会议、上海。POST 2 用上海和明天的日期查天气，GET 2 返回晴，气温 18–26°C。

有两种典型的工具学习方法：

**(1) 基于微调的方法**，如 API-Bank（Li et al., 2023）和 ToolLLM（Qin et al., 2023b），可以高效且精确地调用训练期间见过的工具，但 LLM 的通用能力（如涌现能力和链式思维）可能会受到微调的影响（Wei et al., 2022b）。ToolkenGPT（Hao et al., 2024）引入了一种只微调额外工具词元嵌入而不损害原始模型的方法，但它仍然无法使用未见工具。

**(2) 基于上下文学习（ICL）的方法**，如 HuggingGPT（Shen et al., 2024）和 AgentBench（Liu et al., 2023），灵活地使用 ICL 提示调用未见工具，但在给定大量工具时推理效率较低。

表 1 中的方法在让 LLM 智能体使用工具方面已取得一定成效。然而，我们认为 LLM 智能体应该能够高效管理大量工具，并在 CoT 推理过程中充分利用未见工具，因为许多新工具可能在现实应用场景中每天出现。

| 工具学习范式 | 冻结语言模型 | 可插拔 | 海量工具 | 未见工具 | 能利用大量数据 |
| --- | --- | --- | --- | --- | --- |
| 微调 | ✘ | ✘ | ✘ | ✘ | ✔ |
| 上下文学习 | ✔ | ✔ | ✘ | ✔ | ✘ |
| ToolkenGPT | ✔ | ✔ | ✔ | ✘ | ✔ |
| CoTools（本文） | ✔ | ✔ | ✔ | ✔ | ✔ |

表 1：主流工具学习范式的比较。"可插拔"意味着工具可以灵活加载。"使用大量数据的能力"意味着训练数据可用于改进方法的性能。（本表部分参考 ToolkenGPT 论文的表 1。）

本文介绍了 Chain-of-Tools（CoTools），一种全新的基于微调的工具学习方法。我们遵循基于微调的方法，因为它调用工具的效率更高，这对实际应用至关重要。剩余的问题是如何在不损害模型能力的情况下，在 CoT 推理过程中有效利用未见工具。为了解决这个问题，我们设计了图 1 中显示的理想工具学习过程。CoTools 充分利用词元语义表示（通常称为 LLM 生成的隐藏状态）作为输入，判断在哪里调用工具以及选择调用哪些工具（例如图 1 中的"Weather"工具），然后将工具调用结果添加到答案中（例如图 1 中的"sunny"）。

首先，用户查询在输入 LLM 之前使用 ICL 和 CoT 提示。然后，当 LLM 生成每个答案词元时，CoTools 使用新答案词元的隐藏状态判断是否调用工具。如果需要工具调用，CoTools 分别使用相应的隐藏状态计算查询向量和工具向量以进行工具选择。未见工具的工具向量也可以从其描述中计算以进行灵活检索。更重要的是，由于 LLM 是冻结的，其 CoT 推理能力保持不受影响。

**本文的贡献**

1. **新方法：** CoTools 可以在 CoT 推理过程中利用冻结 LLM 高效使用大量未见工具。它充分探索了 LLM 的生成能力和语义表示能力，以实现更好的工具学习过程。未见工具可以凭详细说明加入候选集合，无需引入外部检索器。

2. **新数据集：** 我们构建了 SimpleToolQuestions（STQuestions）数据集，包含 1836 个工具，用于评估每种方法的工具选择性能。与之前的基准相比，它专注于在大量未见工具场景中进行评估。

3. **详细评估：** 我们在四个基准上进行了实验：GSM8K-XL、FuncQA、KAMEL 和 STQuestions。实验结果表明，CoTools 在数值推理和基于知识的问答方面都优于基线。此外，我们发现了用于工具选择的隐藏状态的关键维度，这可能增强模型的可解释性。

## 2. 相关工作

### 2.1 工具学习

工具学习（Qin et al., 2023a）使基础模型能够利用专业的外部工具。这样，LLM 可以在现实场景中完成更复杂的任务。

**基于微调的工具学习：** 这类研究大多会构建相关的工具数据集来微调 LLM。Toolformer（Schick et al., 2024）探索如何在给定原始数据集的情况下生成工具学习数据。API-Bank（Li et al., 2023）构建了包含许多领域工具的综合工具学习基准。GeneGPT（Jin et al., 2024）使用 NCBI Web API 作为工具来验证模型在特定领域调用工具的能力。Gorilla（Patil et al., 2023）将 HuggingFace 等平台的在线模型作为工具来扩展工具调用的使用场景。ToolLLM（Qin et al., 2023b）使用大量现实世界工具生成数据集 ToolBench，并提出了多步工具学习推理方法 DFSDT。API-BLEND（Basu et al., 2024）聚合了各种类型的可用数据集并进行详细分析。ToolkenGPT（Hao et al., 2024）保持模型权重不变，在词汇表中添加许多特殊词元。一个特殊词元代表一个外部工具。当模型生成特殊词元时调用相应的工具。ToolkenGPT 只需要训练词元嵌入，这很高效。CoTools 冻结基础模型，只训练处理该模型输出隐藏状态的后处理模块。

**基于上下文学习的工具学习：** 上下文学习（Brown et al., 2020）是 LLM 最突出的能力之一。在 ICL 的帮助下，模型在许多任务的少样本场景中的性能显著提高。ICL 已成为 LLM 广泛使用的基本技巧。工具学习任务也不例外。TaskMatrix.AI（Liang et al., 2023）提出了多模态对话系统，为基础模型配备 API 平台提供的多种跨模态工具。HuggingGPT（Shen et al., 2024）也将 Huggingface 模型视为工具。ToolDoc（Hsieh et al., 2023）用工具文档替代 ICL 提示中的工具演示。AgentBench（Liu et al., 2023）是商业和开源 LLM 的综合智能体基准。ToolTalk（Farn and Shin, 2023）使用 OpenAI API 评估 GPT-3.5 和 GPT-4（Achiam et al., 2023），强调影响外部世界的工具，如发送电子邮件。TaskWeaver（Qiao et al., 2023）要求模型以生成 Python 代码的格式调用工具。其中的工具是可以执行的 Python 函数。ChatCoT（Chen et al., 2023）根据给定问题生成迭代的工具增强推理。CoTools 不使用 ICL 提示进行工具选择，从而在大量工具场景中提高效率。它使用 ICL 提示填充工具参数，并提供工具调用演示。

### 2.2 链式思维

提示学习随着 LLM 的兴起而快速发展。链式思维首先在 Wei et al. (2022b) 中提出。它鼓励模型生成关于问题的思考，从而得出更好的答案。Zero-shot-CoT（Kojima et al., 2022）发现，在提示中添加短语"让我们一步步思考"是有效的。这个短语现在广泛用于 LLM 的提示工程中。也有尝试将 Zero-shot-CoT 和工具学习结合在一起，如 ChatCoT 和 ToolkenGPT。这有助于改进复杂问题的模型工具选择和调用。后续可以尝试利用改进版本的 CoT，如思维树（Yao et al., 2024），来完成工具学习任务。

## 3. 方法论

本节介绍 Chain-of-Tools，一种新的基于微调的工具学习方法。CoTools 的核心思想是利用冻结基础模型的语义表示能力，确定在哪里调用工具、调用什么工具。基础模型 $\mathcal M$ 通常是自回归语言模型，逐个词元生成输出。将输入文本切分为长度为 $n$ 的词元列表 $[x_1,x_2,\ldots,x_n]$（$x\in V$，$V$ 是 $\mathcal M$ 的词表）。模型 $\mathcal M$ 可以生成最后一个词元的隐藏状态，记为 $h_n$（$h_n\in\mathbb R^d$，$d$ 为隐藏状态的维度）。

$$
h_n=\mathcal M(x_n;x_1,\ldots,x_{n-1})\tag{1}
$$

接着，$\mathcal M$ 的语言模型头 $H_{LM}$ 算出下一个词元 $x_{n+1}$。

$$
x_{n+1}=H_{LM}(h_n)\tag{2}
$$

隐藏状态 $h_n$ 通常只用于生成下一个词元，在我们的方法中却有重要作用。

CoTools 的主要结构包含 3 部分：Tool Judge（工具判断）、Tool Retriever（工具检索）和 Tool Calling（工具调用），如图 2 所示。Tool Judge 确定在 CoT 推理过程中是否调用工具。Tool Retriever 根据查询和已生成的答案片段选择最合适的工具。Tool Calling 使用 ICL 提示填充所选工具的参数，执行它并获取返回值。

### 3.1 Tool Judge：是否调用工具

Tool Judge J 用于确定在答案的特定位置是否调用工具。它使用输入隐藏状态 h 计算：

$$
\mathcal J(h)=W^{\mathcal J}_{down}((\sigma W^{\mathcal J}_{gate}(h))\otimes W^{\mathcal J}_{up}(h))\tag{3}
$$

![Figure 2](images/a35-003.png)

图 2　CoTools 方法概览。如图 1 的例子，每当即将生成新的回答词元，CoTools 都会判断是否调用工具。回答片段指基础模型已生成的回答文本。

> 本书编者补译图中内容　左上是思维链推理。任务提示含问题与回答。Ⅰ 工具判断器接收基础模型的输出，若否，语言模型头生成下一词元（#）。若是，进入右侧工具选择。Ⅱ 工具检索器把问题和回答片段作为检索提示，把工具名和描述作为工具提示。工具数据库含工具池，支持添加、移除和执行工具。两路输入经基础模型和各自的查询编码器、工具编码器生成查询向量和工具向量。计算相似度得分并选最大值。Ⅲ 工具调用把工具文档、示例、问题和回答片段组成调用提示，送到基础模型，执行工具并把结果加入回答（#）。

![Figure 3](images/a35-004.png)

图 3　模型组成与结构。基础模型参数冻结。我们只训练工具判断器、查询编码器和工具编码器。

> 本书编者补译图中内容　（a）雪花标出冻结的基础模型，火焰标出可训练的判断器与检索器中的两个编码器。（b）判断器把门控分支经 σ 激活的结果与上投影逐位相乘，再下投影。（c）编码器在上述运算后加回输入，加权并归一化。

其中 $W^J_{gate},W^J_{up}\in\mathbb R^{d\times D}$、$W^J_{down}\in\mathbb R^{D\times1}$ 为待优化参数（$D$ 是控制中间层大小的超参数）。$\sigma$ 表示激活函数，$\otimes$ 表示对应位置相乘。把查询配上 ICL 和 CoT 提示再切分，就得到初始输入词元列表。每生成一个新回答词元之前，CoTools 都判断是否调用工具。设当前列表为 $[x_1,x_2,\ldots,x_t]$，按式（1）算出最后一个词元 $x_t$ 的隐藏状态 $h_t$，再用它求 $Score_J$。

$$
Score_J=\mathcal J(h_t)\in[0,1]\tag{4}
$$

若 $Score_J$ 大于阈值 $\theta$（通常设为 0.5），就在此尝试调用工具。否则模型按式（2）输出下一个词元 $x_{t+1}$。我们按序列标注任务训练判断器 $\mathcal J$，以二元交叉熵损失为目标函数。

$$
\mathcal L_{Judge}=\mathcal L_{BCE}(Score_J,Label)\tag{5}
$$

其中 Label ∈ {0, 1}。

### 3.2 Tool Retriever：找到需要的工具

工具检索器由查询编码器 $E_Q$ 和工具编码器 $E_T$ 组成。它们都用于计算检索的向量。Query Encoder $E_Q$ 将词元的隐藏状态作为输入。为了在原始隐藏状态中保留尽可能多的信息，我们使用残差连接，这对最终结果非常重要。$E'_Q$ 可以被视为检索时对原始隐藏状态偏移量的优化：

$$
\begin{aligned}\mathcal E_{\mathcal Q}'(h)&=W^{\mathcal Q}_{down}((\sigma W^{\mathcal Q}_{gate}(h))\otimes W^{\mathcal Q}_{up}(h))\\ \mathcal E_{\mathcal Q}(h)&=norm(W_{dim}\otimes(h+\mathcal E_{\mathcal Q}'(h)))\end{aligned}\tag{6}
$$

其中 $W^Q_{gate},W^Q_{up}\in\mathbb R^{d\times D}$、$W^Q_{down}\in\mathbb R^{D\times d}$ 和 $W_{dim}\in\mathbb R^d$ 为待优化参数。$\otimes$ 表示对应位置相乘，$norm$ 表示张量归一化。

当 CoTools 在推理中决定调用工具时，就对检索提示中的查询和回答片段分词，末尾加上特殊结束词元 $x_{end}$（例如 LLaMA2 的 “&lt;/s&gt;”），得到 $[x_1,x_2,\ldots,x_{L_q},x_{end}]$。模型 $\mathcal M$ 再计算 $x_{end}$ 的隐藏状态，用来计算查询向量 $V_Q$。

$$
V_Q=\mathcal E_{\mathcal Q}(\mathcal M(x_{end};x_1,\ldots,x_{L_q}))\tag{7}
$$

设外部工具池为 $\mathcal T$，对于其中任一工具 $T\in\mathcal T$，我们用与查询向量 $V_Q$ 类似的方法计算工具向量 $V_T$。

$$
\begin{aligned}\mathcal E_{\mathcal T}'(h)&=W^{\mathcal T}_{down}((\sigma W^{\mathcal T}_{gate}(h))\otimes W^{\mathcal T}_{up}(h))\\ \mathcal E_{\mathcal T}(h)&=norm(W_{dim}\otimes(h+\mathcal E_{\mathcal T}'(h)))\\ V_T&=\mathcal E_{\mathcal T}(\mathcal M(x_{end};x_1,\ldots,x_{L_t}))\end{aligned}\tag{8}
$$

其中 $W^T_{gate},W^T_{up}\in\mathbb R^{d\times D}$、$W^T_{down}\in\mathbb R^{D\times d}$ 为待优化参数。$E_Q$ 和 $E_T$ 共享参数 $W_{dim}$，因为该参数用来辨别隐藏状态的哪些维度在工具检索中起作用。将查询向量 $V_Q$ 与工具向量 $V_T$ 做点积，就能计算工具 $T$ 对应的相似度分数。得分最高的工具 $T^*_Q$ 就是此处所需的工具。

$$
Score_{Q,T}=V_Q\cdot V_T\tag{9}
$$

$$
T_Q^*=\underset{T}{\operatorname{argmax}}\ Score_{Q,T}\tag{10}
$$

像其他检索器一样（Karpukhin 等，2020），工具检索器采用批内对比学习训练。训练时只在当前批次涉及的工具中搜索，评估时搜索整个工具池。目标函数为交叉熵损失。

$$
\mathcal L_{Retriever}=\mathcal L_{CE}(Score_{Q,T_{Batch}},Label)\tag{11}
$$

### 3.3 Tool Calling：使用检索到的工具

找到需要的工具后，基础模型使用 ICL 提示生成其参数。提示中应强调工具调用格式，以便我们可以使用正则表达式从模型输出中正确提取参数值。然后执行工具并将结果添加到答案中。

## 4. 实验

本节将 CoTools 应用于两种不同的英语工具学习应用场景：计算算术问题和在知识库中查找相关知识。对于前者，我们使用 ToolkenGPT（Hao et al., 2024）创建的数值推理数据集 GSM8K-XL 和 FuncQA。对于后者，我们选择基于知识的问答（KBQA）数据集 KAMEL（Kalo and Fichtel, 2022）和 SimpleQuestionsv2（Weston et al., 2015）。为了使 SimpleQuestionsv2 更适合评估，我们使用 ChatGPT 重写它，得到新数据集 SimpleToolQuestions（STQuestions）。这些数据集中的工具数量如表 2 所示。

| 数据集 | 工具数量 |
| --- | --- |
| GSM8K-XL | 4 |
| FuncQA | 13 |
| KAMEL | 234 |
| SimpleToolQuestions | 1,836 |

*表 2：几个数据集的工具数量。数据集 SimpleToolQuestions 有 999 个已见工具和 837 个未见工具（仅在测试集中）。*

这些基准的实验表明，CoTools 全面优于基线。我们的方法即使在工具规模非常大时也能更准确地选择工具。它还展示了在未见工具上的泛化性能。此外，我们发现使用隐藏状态进行向量检索的关键维度，有助于增强模型的可解释性。

### 4.1 实验设置

#### 4.1.1 数值推理

为了评估数值推理任务上的工具学习范式，我们使用 ToolkenGPT（Hao et al., 2024）创建的两个数据集：

1. **GSM8K-XL：** 它是现有 GSM8K（Cobbe et al., 2021）数据集的增强版本，以 4 种基本算术运算（+ − ×÷）作为工具。

2. **FuncQA：** 它是一个合成数据集，包含 13 个算术工具，有单跳和多跳问题。

因为同一个算术问题通常可以通过许多不同的过程解决，我们在评估中关注最终结果的正确性，不限定具体的工具调用过程。评估指标就像在 ToolkenGPT 中一样。我们对 GSM8K-XL 和 FuncQA 单跳测试集使用 Round Accuracy 指标。浮点数四舍五入到两位小数。对 FuncQA 多跳测试集使用 Approx Accuracy 指标。它允许多步计算中有 0.1% 的误差。

#### 4.1.2 基于知识的问答

为了评估工具学习范式是否可以在 KBQA 任务上选择适当的相关工具，我们使用现有数据集 KAMEL 并构建一个工具数量更多的新数据集 SimpleToolQuestions。

1. **KAMEL（Kalo and Fichtel, 2022）：** 它是使用 KB Wikidata 中的知识构建的 QA 数据集。它有 234 个关系，被视为工具。我们使用 ToolkenGPT 论文（Hao et al., 2024）的后处理版本，包括金标准训练集 KAMEL(sup) 和 ChatGPT 生成的合成训练集 KAMEL(syn)。

2. **SimpleToolQuestions（STQuestions）：** 我们基于 KBQA 数据集 SimpleQuestionsv2（Weston et al., 2015）构建它。原始数据中的一个案例包含一个问题和三元组（头实体、关系、尾实体）。原始数据需要模型在问题中找到头实体。然后在 KB Freebase 中找到关于头实体的知识子图。在小范围内搜索关系。但是如果我们将所有关系添加到工具池中，在整个范围内仅凭短问题检索工具就很难奏效。有许多类似的工具，因此无法判断。为了使这个数据集更适合工具学习评估，我们使用 ChatGPT 重写原始问题。新问题提供了所需关系的更详细描述。该数据集有 1836 个来自许多不同领域的工具，每种都附有描述。其中 999 个出现在训练集中，837 个未见工具仅在测试集中。我们还为每个工具生成工具描述，格式类似于 KAMEL。它可用于评估在大规模工具场景中对见过和未见工具的选择准确性，以及模型是否偏向某些领域的工具。

对于 KBQA 基准，我们更关注工具选择的准确性。我们想评估模型是否能够理解问题的语义信息并选择相关工具，特别是当工具池非常大或工具未见时。

### 4.2 主要结果

这是论文的主要评估部分。我们把所提方法 CoTools 与 0-shot ChatGPT 和 ToolkenGPT 等基线进行比较。

数值推理任务中，不同方法在 GSM8K-XL 和 FuncQA 上的表现见表 3。

| 方法 | GSM8K-XL | FuncQA 单跳 | FuncQA 多跳 |
| --- | --- | --- | --- |
| 零样本 ChatGPT | 0.17 | 0.55 | 0.09 |
| 零样本 提示 LLaMA | 0.04 | 0.05 | 0.00 |
| CoT 提示 LLaMA | 0.00 | 0.00 | 0.00 |
| ToolkenGPT LLaMA | 0.18 | 0.48 | 0.06 |
| CoTools（本文） LLaMA | 0.19 | 0.53 | 0.07 |
| 零样本 提示 Mistral | 0.14 | 0.17 | 0.04 |
| CoT 提示 Mistral | 0.10 | 0.20 | 0.06 |
| CoTools（本文） Mistral | 0.42 | 0.63 | 0.07 |

*表 3：数值推理基准的主要结果。GSM8K-XL 和 FuncQA One-Hop 使用 Round Acc 指标（浮点数四舍五入到两位小数）。FuncQA Multi-Hops 使用 Approx Acc 指标（允许 0.1% 误差）。LLaMA 指 LLaMA2-7B-Chat。Mistral 指 Mistral-7B-Instruct-v0.2。每个结果来自单次运行。*

在 GSM8K-XL 数据集上，基于 LLaMA2-7B 的 CoTools 和 ToolkenGPT 在效果上与 ChatGPT 相当。在 FuncQA 数据集上，基于基础模型 LLaMA2-7B 的 CoTools 在单跳问题上略好于 ToolkenGPT，而在多跳问题上持平。CoTools 的性能非常依赖于基础模型自身的能力。与基线方法相比，它改善了各个能力层次的基础模型的表现，强模型还能进一步提高。

| 方法（%） | KAMEL 金标准 | KAMEL 合成 | STQuestions 已见 | STQuestions 未见 |
| --- | --- | --- | --- | --- |
| ToolkenGPT LLaMA | 93.4 | 20.6 | 23.8 | 0.0 |
| CoTools（本文） LLaMA | 93.8 | 43.6 | 35.1 | 10.4 |

*表 4：KBQA 基准的主要结果。评估指标是工具选择的准确性。由于工具数量多，我们不评估效率低且难以保证结果的提示方法。LLaMA 指 LLaMA2-7B-Chat。*

对于 KBQA 基准，不同方法的工具选择结果列于表 4。对于有大量金标准训练数据的案例（如 KAMEL(sup)），两种方法都表现良好。使用 ChatGPT 创建的合成训练集 KAMEL(syn)，CoTools 表现更好，尽管距离可用还有很长的路要走。CoTools 在低质量训练数据场景中表现更好，可能是因为对比学习训练方法。同样，CoTools 在大规模工具（STQuestions 数据集中的 999 个已见工具）场景中表现更好。对于 STQuestions 数据集中的 837 个未见工具，CoTools 可以使用工具的详细描述进行更好的检索，而 ToolkenGPT 只能使用已经训练过的工具。第 4.3.3 节进一步研究了未见工具。

### 4.3 分析

#### 4.3.1 数据合成

用于微调的数据集质量非常重要（Zhou et al., 2024），所以我们想调查人类和 LLM 生成的数据集的影响。我们使用两个版本的 KAMEL 训练集进行比较验证：

1. **KAMEL(sup)** 从原始 KAMEL 训练集中采样。它模拟了有足够领域内训练数据的现实场景。

2. **KAMEL(syn)** 由 ChatGPT 合成。对于大量新工具添加到工具池的情况，人类标注者标注足够数据的成本很高。现在人们常用 LLM 辅助生成调优数据。

![Figure 4](images/a35-005.png)

图 4　使用 KAMEL(sup) 微调基础模型时各方法的表现。横轴是工具池中的工具数，纵轴是工具选择准确率。

> 本书编者补译图中内容　红实线为 ToolkenGPT，青实线为 CoTools，青虚线为 CoTools 前五名命中率。工具数为 30、60、100、234，纵轴刻度从 90 到 100，每格 1。

使用 KAMEL(sup) 时，图 4 显示两种方法都表现良好。这说明当优质训练数据充足时，现有方法已能很好地解决工具选择这一子任务。CoTools 选出的前五个工具几乎总能包含正确工具，准确率接近 100%，因而适合用于现实场景。

![Figure 5](images/a35-006.png)

图 5　使用 KAMEL(syn) 微调基础模型时各方法的表现。其余设置与图 4 相同。

> 本书编者补译图中内容　红实线为 ToolkenGPT，青实线为 CoTools，青虚线为 CoTools 前五名命中率。横轴为 30、60、100、234，纵轴刻度从 10 到 100，每格 10。

对于合成训练集 KAMEL(syn)，图 5 表明 CoTools 比 ToolkenGPT 强 20% 以上。在基础模型冻结、训练数据有限的条件下，CoTools 所用的对比学习方法可能特别有效。即使数据质量较低，它也能更好地教会智能体区分工具。

#### 4.3.2 工具数量

本节尝试探究各方法能加载的工具数量上限。STQuestions 基准中有 999 个工具出现在训练集，图 6 给出了评估结果。

![Figure 6](images/a35-007.png)

图 6　大规模工具集上的工具选择结果。横轴是工具池内的工具数，纵轴是工具选择准确率。

> 本书编者补译图中内容　红实线为 ToolkenGPT，青实线为 CoTools，青虚线为 CoTools 前五名命中率。横轴为 200、400、600、800、999，纵轴刻度从 10 到 90，每格 10。

工具数量达到千级时，CoTools 仍比基线高出 10% 以上。工具越多，出现相似工具的概率就越高。LLM 本身拥有很强的语言理解能力，CoTools 能更好地利用这种能力，所以在这种情形下表现更好。

#### 4.3.3 未见工具

评估微调后模型的泛化能力很有意义，在工具学习中尤其如此。每增加一些新工具就调整模型权重很不方便。如第 4.1.2 节所述，STQuestions 中共有 837 个工具从未在训练集中出现。我们把这些未见工具作为域外分布，考察模型的泛化能力。表 4 已列出未见工具的主要结果。CoTools 的第一名准确率为 10.41%，前五名准确率为 33.68%。ToolkenGPT 的第一名准确率为 0.0%。我们统计了错误案例，见图 7。从图中很容易看出，ToolkenGPT 明显偏好一小组工具，CoTools 则没有这种偏好。换言之，CoTools 在训练时更重视如何区分和识别工具，较少依赖记忆工具本身。

![Figure 7](images/a35-008.png)

图 7　未见工具样例的错误分析。我们统计了本该调用未见工具却调用了已见工具的样例数。横轴代表 999 个已见工具，纵轴是各已见工具被误调用的次数。（建议查看彩色印刷版。）

> 本书编者补译图中内容　红色为 ToolkenGPT，绿色为 CoTools。纵轴从 0 至 40，每格 10 次，未标各工具的名称。

#### 4.3.4 隐藏状态中的关键维度

本节探究检索工具时隐藏状态中的哪些维度起关键作用。实验中，我们发现一种针对 LLM 输出的稳健模型探测方法（Alain 和 Bengio，2016），可能有助于提高模型的可解释性。

如第 3.2 节所述，查询编码器 $E_Q$ 和工具编码器 $E_T$ 共享权重 $W_{dim}$（$W_{dim}\in\mathbb R^d$，初值全为 1）。我们分别将该权重的学习率设为 0.001、0.01、0.1 进行训练，其余超参数保持不变。图 8 展示了训练后部分 $W_{dim}$ 原始权重。

![Figure 8](images/a35-009.png)

图 8　原始 $W_{dim}$ 权重片段（仅前 64 维）。权重初值全为 1。

> 本书编者补译图中内容　蓝、黄、绿对应的学习率依次为 0.001、0.01、0.1。横轴标出第 1 至 64 维，纵轴刻度为 0 至 4.5，每格 0.5。

从图 8 可以明显看出，学习率越大，参数变化越剧烈。当学习率为 0.1 时，许多参数从初值 1 变为 0。另外，三条折线隐约呈现出相似趋势。为更好地分析不同学习率下参数的共性，我们用式（12）对参数进行归一化。图 9 清晰地展示了三条折线的相似趋势。我们把三组 $W_{dim}$ 权重共同取高值的维度视为关键维度。对应于这些维度的分量在工具选择中发挥重要作用。

$$
\widehat W_{dim}=\frac{W_{dim}-\overline{W}_{dim}}{\sigma_{W_{dim}}}\tag{12}
$$

![Figure 9](images/a35-010.png)

图 9　用式（12）归一化后的 $W_{dim}$ 权重片段（仅前 64 维）。

> 本书编者补译图中内容　蓝、黄、绿对应的学习率依次为 0.001、0.01、0.1。横轴标出第 1 至 64 维，纵轴刻度从 −2.5 到 4，每格 0.5。

进一步，我们观察了原始 $W_{dim}$ 权重的数据分布。图 10 展示了 4096 个维度的值按降序排列的结果。学习率越大，关键维度就越集中。当学习率为 0.01 时，4096 维中有 1561 维的权重大于初始值 1。我们只用这些维度检索工具，第一名准确率在原来 93.8% 的基础上只下降了 1.4%，前五名准确率保持不变。这为 LLM 隐藏状态各维度在表示语义信息时存在分工提供了一些证据。

![Figure 10](images/a35-002.png)

图 10　排序后的原始 $W_{dim}$ 权重，使用 KAMEL 数据集训练。

> 本书编者补译图中内容　蓝、黄、绿对应的学习率依次为 0.001、0.01、0.1。横向为降序排列的 4096 维，纵轴标为 0、1、2、3、4、5。

## 5 结论

本文提出了一种基于冻结 LLM 的新思维链工具学习方法 CoTools。CoTools 把工具调用纳入模型生成回答的过程，保留基础模型原有的泛化能力。它利用基础模型强大的语义表示能力判断是否调用工具、调用哪个工具。数值推理和基于知识的问答基准实验表明，我们的方法在不同场景下都表现良好，尤其是工具选择能力比基线有很大提高。此外，我们初步探究了模型输出的隐藏状态中不同维度在工具选择过程中起的作用，这有助于提高模型的可解释性。我们相信，基于冻结 LLM 的理想工具学习智能体框架及其实现方法 CoTools，能在现实应用中发挥作用，甚至推动工具学习进一步发展。

## 局限

LLM 工具学习研究仍处于早期阶段。尽管开源社区已有不少工具学习数据集，其中很大一部分过于简单或质量不高，因而整体上限制了我们的研究。

一项局限是我们没有对返回多个值的工具进行实验。遇到这种情况，需要选出应该加入回答的返回值。我们的方案是训练一个与第 3.2 节的 $E_Q$ 相似的返回值编码器 $E_R$。遗憾的是，由于缺少包含此类工具的思维链工具学习数据集，目前还无法评估它。就这类工具的返回值选择而言，目前有一种可暂时代替提示方案的办法。

另一项可能的局限是，我们没有在大规模真实工具集上尝试完整的工具学习过程。目前还没有包含大规模可实际执行工具的工具学习数据集。ToolBench（Qin 等，2023b）最接近这一目标，但其金标准数据的格式过于繁琐，筛选也不充分。

## 参考文献

Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. 2023. Gpt-4 technical report. arXiv preprint arXiv:2303.08774.

Guillaume Alain and Yoshua Bengio. 2016. Understanding intermediate layers using linear classifier probes. arXiv preprint arXiv:1610.01644.

Kinjal Basu, Ibrahim Abdelaziz, Subhajit Chaudhury, Soham Dan, Maxwell Crouse, Asim Munawar, Sadhana Kumaravel, Vinod Muthusamy, Pavan Kapanipathi, and Luis A Lastras. 2024. Api-blend: A comprehensive corpora for training and benchmarking api llms. arXiv preprint arXiv:2402.15491.

Tom Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. 2020. Language models are few-shot learners. Advances in neural information processing systems, 33:1877–1901.

Zhipeng Chen, Kun Zhou, Beichen Zhang, Zheng Gong, Xin Zhao, and Ji-Rong Wen. 2023. ChatCoT: Tool-augmented chain-of-thought reasoning on chat-based large language models. In Findings of the Association for Computational Linguistics: EMNLP 2023, pages 14777–14790, Singapore. Association for Computational Linguistics.

Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, et al. 2021. Training verifiers to solve math word problems. arXiv preprint arXiv:2110.14168.

Nicholas Farn and Richard Shin. 2023. Tooltalk: Evaluating tool-usage in a conversational setting. arXiv preprint arXiv:2311.10775.

Shibo Hao, Tianyang Liu, Zhen Wang, and Zhiting Hu. 2024. Toolkengpt: Augmenting frozen language models with massive tools via tool embeddings. Advances in neural information processing systems, 36.

Cheng-Yu Hsieh, Si-An Chen, Chun-Liang Li, Yasuhisa Fujii, Alexander Ratner, Chen-Yu Lee, Ranjay Krishna, and Tomas Pfister. 2023. Tool documentation enables zero-shot tool-usage with large language models. arXiv preprint arXiv:2308.00675.

Qiao Jin, Yifan Yang, Qingyu Chen, and Zhiyong Lu. 2024. Genegpt: Augmenting large language models with domain tools for improved access to biomedical information. Bioinformatics, 40(2):btae075.

Jan-Christoph Kalo and Leandra Fichtel. 2022. Kamel: Knowledge analysis with multitoken entities in language models. In Proceedings of the Conference on Automated Knowledge Base Construction.

Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and Wen-tau Yih. 2020. Dense passage retrieval for open-domain question answering. In Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP), pages 6769–6781, Online. Association for Computational Linguistics.

Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka Matsuo, and Yusuke Iwasawa. 2022. Large language models are zero-shot reasoners. Advances in neural information processing systems, 35:22199–22213.

Minghao Li, Yingxiu Zhao, Bowen Yu, Feifan Song, Hangyu Li, Haiyang Yu, Zhoujun Li, Fei Huang, and Yongbin Li. 2023. API-bank: A comprehensive benchmark for tool-augmented LLMs. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, pages 3102–3116, Singapore. Association for Computational Linguistics.

Yaobo Liang, Chenfei Wu, Ting Song, Wenshan Wu, Yan Xia, Yu Liu, Yang Ou, Shuai Lu, Lei Ji, Shaoguang Mao, et al. 2023. Taskmatrix. ai: Completing tasks by connecting foundation models with millions of apis. arXiv preprint arXiv:2303.16434.

Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, Yu Gu, Hangliang Ding, Kaiwen Men, Kejuan Yang, et al. 2023. Agentbench: Evaluating llms as agents. arXiv preprint arXiv:2308.03688.

Shishir G Patil, Tianjun Zhang, Xin Wang, and Joseph E Gonzalez. 2023. Gorilla: Large language model connected with massive apis. arXiv preprint arXiv:2305.15334.

Bo Qiao, Liqun Li, Xu Zhang, Shilin He, Yu Kang, Chaoyun Zhang, Fangkai Yang, Hang Dong, Jue Zhang, Lu Wang, et al. 2023. Taskweaver: A code-first agent framework. arXiv preprint arXiv:2311.17541.

Yujia Qin, Shengding Hu, Yankai Lin, Weize Chen, Ning Ding, Ganqu Cui, Zheni Zeng, Yufei Huang, Chaojun Xiao, Chi Han, et al. 2023a. Tool learning with foundation models. arXiv preprint arXiv:2304.08354.

Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan Yan, Yaxi Lu, Yankai Lin, Xin Cong, Xiangru Tang, Bill Qian, et al. 2023b. Toolllm: Facilitating large language models to master 16000+ real-world apis. arXiv preprint arXiv:2307.16789.

Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. 2024. Toolformer: Language models can teach themselves to use tools. Advances in Neural Information Processing Systems, 36.

Yongliang Shen, Kaitao Song, Xu Tan, Dongsheng Li, Weiming Lu, and Yueting Zhuang. 2024. Hugginggpt: Solving ai tasks with chatgpt and its friends in hugging face. Advances in Neural Information Processing Systems, 36.

Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang, Hao Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang, Xu Chen, Yankai Lin, et al. 2024. A survey on large language model based autonomous agents. Frontiers of Computer Science, 18(6):1–26.

Jason Wei, Yi Tay, Rishi Bommasani, Colin Raffel, Barret Zoph, Sebastian Borgeaud, Dani Yogatama, Maarten Bosma, Denny Zhou, Donald Metzler, et al. 2022a. Emergent abilities of large language models. arXiv preprint arXiv:2206.07682.

Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al. 2022b. Chain-of-thought prompting elicits reasoning in large language models. Advances in neural information processing systems, 35:24824–24837.

Jason Weston, Antoine Bordes, Sumit Chopra, Alexander M Rush, Bart Van Merriënboer, Armand Joulin, and Tomas Mikolov. 2015. Towards ai-complete question answering: A set of prerequisite toy tasks. arXiv preprint arXiv:1502.05698.

Zhiheng Xi, Wenxiang Chen, Xin Guo, Wei He, Yiwen Ding, Boyang Hong, Ming Zhang, Junzhe Wang, Senjie Jin, Enyu Zhou, et al. 2023. The rise and potential of large language model based agents: A survey. arXiv preprint arXiv:2309.07864.

Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Tom Griffiths, Yuan Cao, and Karthik Narasimhan. 2024. Tree of thoughts: Deliberate problem solving with large language models. Advances in Neural Information Processing Systems, 36.

Wayne Xin Zhao, Kun Zhou, Junyi Li, Tianyi Tang, Xiaolei Wang, Yupeng Hou, Yingqian Min, Beichen Zhang, Junjie Zhang, Zican Dong, et al. 2023. A survey of large language models. arXiv preprint arXiv:2303.18223.

Chunting Zhou, Pengfei Liu, Puxin Xu, Srinivasan Iyer, Jiao Sun, Yuning Mao, Xuezhe Ma, Avia Efrat, Ping Yu, Lili Yu, et al. 2024. Lima: Less is more for alignment. Advances in Neural Information Processing Systems, 36.

## A 超参数

表 5 列出了微调超参数。在 GSM8K-XL 上微调工具检索器时，CUDA 报告显存不足，因此我们调整了批量大小。用 FuncQA 微调检索器时，由于只有 611 条数据，我们也调整了反向传播频率。

| 模块 | 轮次 | 学习率 | 批量大小 | 梯度累积步数 |
| --- | --- | --- | --- | --- |
| 判断器 | 3 | 1e-5 | 8 | 16 |
| 检索器 | 10 | 1e-4 | 16 | 12 |
| 检索器(GSM8K-XL) | 10 | 1e-4 | 12 | 16 |
| 检索器(FuncQA) | 10 | 1e-4 | 8 | 6 |

表 5　使用 LLaMA2-7B-Chat 和 Mistral-7B-Instruct-v0.2 作为基础模型微调时采用的超参数。

我们通常把 $W_{dim}$ 的学习率设为 0.01。实际上，$W_{dim}$ 对微调效果影响很小，可以在源码设置中把 “tensor_weighting” 设为 “false” 来移除它。它主要用于探索隐藏状态中包含的语义信息。

## B 数据集

### B.1 数据集划分

表 6 列出了四个数据集的细节。另作几点说明。FuncQA 的测试集包含 60 个单跳问题和 68 个多跳问题。KAMEL 的训练集包含 19,000 条人工构造的金标准数据（sup）和 8,095 条 ChatGPT 合成数据（syn），两者分别用于训练。STQuestions 有 999 个已见工具和 837 个未见工具，其测试集也分成两组，其中 1,707 道题用于已见工具，1,066 道题用于未见工具。

| 数据集 | 工具 | 训练 | 开发 | 测试 |
| --- | --- | --- | --- | --- |
| GSM8K-XL | 4 | 5,054 | 1,000 | 568 |
| FuncQA | 13 | 611 | 39 | 60 / 68 |
| KAMEL | 234 | 19,000 / 8,095 | 1,000 | 500 |
| STQuestions | 999 / 837 | 10,483 | 1,707 | 1,707 / 1,066 |

表 6　四个数据集的详细信息，包括各自的工具数量和训练集、开发集、测试集的数据分布。

### B.2 数据集许可

- GSM8K-XL 采用 MIT 许可证。
- FuncQA 采用 Apache 许可证 2.0。
- KAMEL 采用知识共享署名－非商业性使用 4.0 国际许可协议。
- STQuestions 采用知识共享署名 3.0 许可协议。

## C 提示

为确保实验公平，我们推理时一律使用数据集或基线方法给出的提示。其他用到的提示见下文。

工具提示

```
tool name: [Tool Name], tool description:
[Tool Description]
```

> 本书编者补译　工具名称：[工具名]，工具描述：[工具描述]

GSM8K-XL 数据集的检索提示

```
[Query] Let’s think step by step.[Answer
Fragment]
```

> 本书编者补译　[查询] 让我们一步一步思考。[回答片段]

FuncQA 数据集的检索提示

```
Q: [Query]
A: [Answer Fragment]
```

> 本书编者补译　问：[查询]　答：[回答片段]

KAMEL 和 STQuestions 数据集的检索提示

```
Question: [Question]
Answer: The answer is
```

> 本书编者补译　问题：[问题]　回答：答案是

## D 计算资源

对于 LLaMA2-7B-Chat，我们使用两块 NVIDIA V100 32G。用 GSM8K-XL 数据集（5,054 个样例）训练工具检索器，每轮约需两小时。

## E 保障声明

本文关注如何应用工具学习来解决数值推理和知识检索任务。我们认为这不会带来任何政治、伦理或法律风险。未来我们还将探索如何让 LLM 与工具学习更好地结合，为人类社会服务。
