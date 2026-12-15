# Exploring the Necessity of Reasoning in LLM-based Agent Scenarios：全文中译（待验）

> 固定版原文见 source.pdf（arXiv:2503.11074v2 [cs.AI] 27 May 2025，SHA256 4ee8398be83cc8a5c2e77e9d88a2786536dd554d354759f990ad4d4792750d98）。本文件按 PDF 页序合并全部译段：第 1–13、19–71 页为逐段中译（67 段，含第 2 页 part 2），第 14–18 页为参考文献，保留英文原书目（见 bibliography.original.md）。每段前标注来源文件 SHA；页图为 PDF 白底呈现副本，并非作者独立栅格原图。第 49/50/60/63/64/70 页采用按审读发现修订后的译段，原选定译稿保留在同一目录。此包为待验材料：存在译稿不等于图表与全文已通过父验。

## PDF 第 1 页
![原页呈现 p1](images/a36-001.png)
# 探索基于大语言模型的智能体场景中推理的必要性

Xueyang Zhou¹, ∗、Guiyao Tie¹, ∗、Guowen Zhang¹、Weidong Wang¹、Zhigang Zuo¹、Di Wu²、Duanfeng Chu³、Pan Zhou¹、Neil Zhenqiang Gong⁴、Lichao Sun⁵

¹ 华中科技大学；² 马来亚大学；³ 武汉理工大学；⁴ 杜克大学；⁵ 里海大学

联系邮箱（原文公开）：`{d202480819,tgy,lostgreen,m202472185,m202472245,panzhou}@hust.edu.cn`；`wd19991115@gmail.com,chudf@whut.edu.cn,lis221@lehigh.edu,neil.gong@duke.edu`。

版本：arXiv:2503.11074v2 [cs.AI]，2025 年 5 月 27 日。

## 摘要

大推理模型（Large Reasoning Models，LRM）的兴起，标志着向高级计算推理的范式转变。然而，这一进展也冲击了传统智能体框架，后者过去主要依托面向执行的大语言模型（Large Language Models，LLM）。为探索这一变化，我们提出 LaRMA 框架，覆盖工具使用、计划设计和问题求解三个领域的九项任务，并使用三个顶尖 LLM（如 Claude3.5-sonnet）和五个领先 LRM（如 DeepSeek-R1）进行评估。研究结果围绕四个研究问题展开：在计划设计等推理密集型任务中，LRM 借助迭代反思取得更好的结果，表现超过 LLM；在工具使用等执行驱动型任务中，LLM 更注重效率，表现出色；将 LLM 用作执行者、LRM 用作反思者的混合配置，结合执行速度与推理深度，能够优化智能体表现；而 LRM 推理能力的增强，也带来了更高的计算成本、更长的处理时间，以及过度思考和忽视事实等行为问题。本研究推动了对 LRM 如何平衡深入思考与过度思考的进一步探讨，为未来智能体设计的进步奠定重要基础。

**图 1：ReAct 范式下的总体表现。** a）各任务、各模型的表现；b）效率与成本比较。图内标签和数值的中文对照见紧随原页图的图译。

∗ 两位作者对本研究贡献相同，因此视为共同第一作者。

### 第 1 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p001.visual-zh.md`）

## 图中文字与中译（AI 辅助）

## 1. 雷达图：英文标签及中文

### 任务／能力标签

| 图内英文 | 中文 |
|---|---|
| Tool Capability | 工具能力 |
| Tool Selection | 工具选择 |
| Tool Awareness | 工具感知 |
| Knowledge QA | 知识问答 |
| Web Shopping | 网络购物 |
| Real-world | 现实世界 |
| Re-planning | 重新规划 |
| Plan Execution | 计划执行 |
| Plan Generation | 计划生成 |

### 模型图例：按图内原样转写

| 英文标签 | 中文说明 |
|---|---|
| LLaMA3.1-70B | 模型名，保留原文 |
| GPT-4o | 模型名，保留原文 |
| Claude3.5-sonnet | 模型名，保留原文 |
| DeepSeek-R1 | 模型名，保留原文 |
| Claude3.7-sonnet | 模型名，保留原文 |
| Gemini-2.0-Flash | 模型名，保留原文 |
| QWQ-32B-Preview | 模型名，保留原文 |
| GLM-zero | 模型名，保留原文 |

**雷达图刻度：**20、40、60、80、100。  
**单位：**图中未注明；不能自行补作百分比或其他单位。

## 2. 两条形图：8个模型的效率值与Token值

下表模型名采用**右侧条形图纵轴的原始写法**；数字按条末标注转写。

| 模型（条形图原文） | Efficiency Value（效率值） | Token Count（Token数量） |
|---|---:|---:|
| Llama3.1-70B | 36.0 | 2076478 |
| Gpt-4o | 22.59 | 1159254 |
| Claude3.5-sonnet | 49.26 | 1746491 |
| Deepseek-R1 | 299.24 | 1665109 |
| Claude3.7-sonnet | 123.53 | 1818160 |
| Gemini-2.0-Flash | 107.29 | 1935789 |
| QWQ-32B-Preview | 1097.16 | 6355758 |
| GLM-zero | 367.76 | 3293805 |

### 图示均值

| 位置 | 图内英文与数值 | 中文 |
|---|---|---|
| 右上效率条形图，红色虚线旁 | AVG: 262.85 | 平均效率值：262.85 |
| 右下Token条形图，红色虚线旁 | AVG: 2506355.50 | 平均Token数量：2506355.50 |

## 3. 条形图坐标轴、刻度及单位

### 右上：效率条形图
- **横轴标题：**`Efficiency Value`——效率值。
- **横轴可见刻度：**0、200、400、600、800、1000、1200。
- **横轴单位：**图中未注明。
- **纵轴：**8个模型名称，见上表；无单独纵轴标题。
- **`AVG`：**平均值。

### 右下：Token条形图
- **横轴标题：**`Token Count`——Token数量。
- **横轴可见刻度：**0、1、2、3、4、5、6、7。
- **横轴倍率标注：**`1e6`，即刻度值乘以 \(10^6\)；例如刻度1表示1,000,000个Token。
- **计数单位：**Token。
- **纵轴：**8个模型名称，见上表；无单独纵轴标题。
- **`AVG`：**平均值。

## 4. 图注完整转写及中文

**英文原文：**

> Figure 1: Overall Performance in the ReAct Paradigm. a) Performance across tasks and models; b) Efficiency and cost comparisons.

**中文：**

> 图1：ReAct范式下的总体表现。a）各任务与各模型的表现；b）效率与成本比较。

## 5. 原图内写法差异／核对限制

图中以下位置的模型名大小写不一致，已分别按各自位置转写，未擅自统一：

| 雷达图下方图例 | 右侧两条形图纵轴 |
|---|---|
| `LLaMA3.1-70B` | `Llama3.1-70B` |
| `GPT-4o` | `Gpt-4o` |
| `DeepSeek-R1` | `Deepseek-R1` |

## PDF 第 2 页
![原页呈现 p2](images/a36-002.png)
## 1 引言
基于大语言模型（LLM）的智能体，利用 LLM 先进的语言和认知能力，在不同环境中实现自主决策与任务执行，标志着人工智能的重要转变（Yu et al., 2024; Li et al., 2024c; 2023b; Yang et al., 2023）。这类智能体从传统的规则与强化学习框架发展而来，借助 GPT-4（Achiam et al., 2023）和 LLaMA（Grattafiori et al., 2024）等模型所代表的自然语言处理突破，在上下文理解（Chen et al., 2023）、类人响应生成（Li et al., 2023b）以及与复杂系统交互（Xing et al., 2024; Xu et al., 2024; Xie et al., 2024）方面表现突出。它们适应非结构化数据、开展多步推理、整合外部工具或知识的能力（Yuan et al., 2024; Li et al., 2024a; Schick et al., 2023; Aksitov et al., 2024; Guan et al., 2024），推动了其在自动化客户支持、科学发现和交互式模拟等领域的应用，预示着语言驱动的自主系统新时代的到来。

尽管具备这些优势，基于 LLM 的智能体范式仍面临值得研究的显著挑战。对大量推理的依赖，往往带来可观的计算开销（Ma et al., 2023; Gandhi et al., 2024），降低时间敏感场景中的效率（Li et al., 2024e; Zhang et al., 2024），并在内部知识被过度使用时，提高幻觉等错误的风险（Li et al., 2024b; Huang et al., 2025; Chakraborty et al., 2025）。随着 LLM 的发展（Bansal et al., 2024; Yin et al., 2024），以及 OpenAI（OpenAI, 2024b）、DeepSeek（DeepSeek-AI, 2025a）和 Qwen（Qwen, 2024）等推出的大推理模型（LRM）的出现，这些问题进一步加剧，也引出了传统智能体框架是否适用的问题。由此产生一个核心疑问：LRM 的出现，是否会冲击已有的 LLM 智能体范式？因此，本研究对基于 LLM 的智能体场景中推理能力的必要性展开探索性调查，旨在揭示推理对性能的贡献，并明确它在哪些条件下必不可少、在哪些条件下又属多余。

为系统开展研究，我们提出 LaRMA：一个从任务与范式等多个维度分析、探索推理在基于 LLM 的智能体中所起作用的框架。LaRMA 分三个阶段：1）按智能体能力划分任务，将任务分为工具使用、计划设计和问题求解等维度，探索其推理需求；2）选择通用智能体范式，研究 ReAct 和 Reflexion，揭示推理在交互与反思情境中的影响；3）使用不同的 LLM 和 LRM 评估性能，通过准确率、效率和成本等指标分析多种模型，说明推理在实践中的影响。

**实验概览。** 图 1 概括了实验结果，从性能和资源动态两个角度展示 ReAct 范式下的情况。a 部分给出各模型在不同任务中的表现，突出显示 Claude3.7-sonnet 和 DeepSeek-R1 等 LRM，在计划设计和问题求解等推理密集型任务中持续领先；但所有 LLM 和 LRM 在工具选择和知识问答上都遇到困难，执行复杂性和知识缺口使准确率下降。b 部分进一步比较效率与成本，显示 LLM 的效率通常低于 LRM，较长的执行时间反映出它们对迭代处理的依赖；多数模型的词元消耗相对一致，例外是 QWQ-32B-Preview，其效率与成本表现都较差，可能是架构效率低下所致。这些初步认识说明了推理能力、任务需求和计算取舍之间的复杂关系，为深入研究由 LRM 驱动的智能体设计作铺垫。

**贡献。** 本研究有三项主要贡献：

- **对智能体场景中的 LRM 进行探索性分析。** LaRMA 框架以结构化方式研究推理在基于 LLM 的智能体中的作用，将性能与架构联系起来，揭示其在不同任务中的影响，超越了传统研究。

## PDF 第 3 页
![原页呈现 p3](images/a36-003.png)
- **四个研究问题及相关认识。** 我们回答四个关键问题，揭示 LLM 与 LRM 的优势、局限，以及过度思考等新现象，丰富智能体设计的理论基础。
- **实践启示。** 研究结果为部署增强推理的智能体提供指导，帮助平衡 LRM 的深入思考与 LLM 的效率，并为自适应的现实系统提出混合架构。

## 2 方法

LaRMA 是一项探索性研究，深入考察大推理模型（LRM）在智能体场景中的推理能力，旨在揭示它们对不同任务类型和范式下性能的影响。如图 2 所示，研究分三个关键阶段：按智能体能力划分任务，将智能体任务拆成不同维度，研究工具使用、计划设计和问题求解中的推理需求；选择通用智能体范式，探索 ReAct 和 Reflexion，揭示推理如何影响交互与反思任务的结果；使用不同的 LLM 和 LRM 评估性能，通过多维指标考察多种 LLM 与 LRM，说明推理的实际意义。这三个阶段共同构成统一框架，用于探索推理在智能体系统中的贡献与约束。

**图 2：LaRMA 研究流程概览。** 研究依次开展：1）按智能体能力划分任务；2）选择通用智能体范式；3）使用不同的 LLM 和 LRM 进行综合评估。其中，a 和 o 分别表示动作与观察；r_sca. 和 r_ver. 分别表示评估器给出的标量奖励，以及反思器给出的语言奖励。图内标签的中文对照随原页保留。

### 2.1 步骤 1：按智能体能力划分任务

为探索推理对智能体表现的作用，我们将任务分为三个主要领域，并在每个领域下划分具体子任务，系统研究其推理需求。**工具使用**（Li et al., 2023a）包括：1）工具意识，评估模型能否在内部知识不足时主动认识到使用外部工具的必要性，避免过度依赖可能有误的参数知识而产生幻觉；2）工具选择，测试需要外部帮助时，模型能否从多个选项中准确识别并选择最合适的工具；3）工具能力，考察模型能否不仅选对工具，还能生成准确参数以有效执行工具。**计划设计**（Valmeekam et al., 2023）包括以下子任务（接下页）。

### 第 3 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p003.visual-zh.md`）

## 图中文字与中译（AI 辅助）

## 图中央标题

- **LaRMA**
- **An Exploration of LRM in Agent.**  
  中文：对智能体中 LRM 的探索。

## a) Task Segmentation｜任务划分

### Tool Usage｜工具使用
- Tool Awareness｜工具意识
- Tool Selection｜工具选择
- Tool Capability｜工具能力

### Plan Design｜计划设计
- Plan Generation｜计划生成
- Plan Execution｜计划执行
- Plan Re-plan｜计划重新规划

### Problem Solving｜问题解决
- Real-World｜现实世界
- Web Shopping｜网上购物
- Knowledge QA｜知识问答（QA 保留原缩写，不扩写）

三个框的条目前均有小箭头形项目符号；右侧以大括号归组，并非流程箭头。

## b) Agent Paradigm｜智能体范式

### ReAct

框内从左到右：

- **Tra.**
- **Agent**｜智能体
- **Env.**

箭头及其标签：

```text
Agent ──(a₁, o₁, …)──→ Tra.
Agent ───── aₜ ─────→ Env.
Agent ←──── oₜ ────── Env.
```

说明：
- 指向 **Tra.** 的箭头朝左，上方标注 **(a₁, o₁, …)**。
- **Agent → Env.** 的上方箭头标注 **aₜ**。
- **Env. → Agent** 的下方箭头标注 **oₜ**。
- 图中写的是 **Agent**，**未出现 actor 标签**。
- **Env.** 保留图中缩写；图注未给出其英文全称。

### 两范式之间的循环标识

在 ReAct 框下方、Reflexion 框上方：

```text
Tra.  [一对相反方向的弯曲循环箭头]  Exp.
```

表示 **Tra. 与 Exp. 之间的循环关系**；这对箭头没有直接连到上下框内的具体节点。

### Reflexion

框内从左到右：

```text
Eval. ── r_sca. ──→ Ref. ── r_ver. ──→ Exp.
```

- **Eval.**
- **Ref.**
- **Exp.**
- 第一条右向箭头标注 **\(r_{sca.}\)**。
- 第二条右向箭头标注 **\(r_{ver.}\)**。

**缩写与释义的边界：**
- 图中保留 **Tra. / Exp. / Eval. / Ref.**，不自行补出其英文全称。
- 图注明确将 \(r_{sca.}\) 解释为 **evaluator 给出的标量奖励**，将 \(r_{ver.}\) 解释为 **reflector 给出的言语奖励**。
- 因此，结合图注可将 **Eval.** 所在节点理解为“评估者”、**Ref.** 所在节点理解为“反思者”；这不等于图内写出了相应英文全称。
- **Tra.、Exp.** 的全称与确切中文展开，图2及图注均未明确提供。

## c) Evaluation Dimension｜评估维度

### Model Evaluation｜模型评估
- **LLM**
- **LRM**

二者之间有带问号的天平图标，**不是连接箭头**。图内与图注均未给出 LLM、LRM 的英文全称，此处不扩写。

### Performance Evaluation｜性能评估
- Task Pass Rate｜任务通过率
- Efficiency｜效率
- Token Cost｜Token 成本

### Reasoning Evaluation｜推理评估
- **Cot or Reasoning**｜Cot 或推理  
  注：图中拼写为 **Cot**，不改写为其他大小写形式，也不扩写。
- Thought Quality｜思考质量
- Thought Length｜思考长度

性能评估、推理评估两框的条目前均为小箭头形项目符号。三个评估框左侧有大括号归组，并非流程箭头。

## 图注

### 英文转写

> Figure 2: Overview of the LaRMA Investigation Process. The study advances through: 1) Task Segmentation for Agent Capabilities; 2) Selection for Generic Agent Paradigms; 3) Comprehensive Evaluation with Different LLMs and LRMs. Where, \(a\) and \(o\) represent action and observation respectively. \(r_{sca.}\) and \(r_{ver.}\) represent scalar rewards given by the evaluator and verbal rewards given by the reflector respectively.

### 中文

> 图2：LaRMA 研究流程概览。研究依次开展：1）面向智能体能力的任务划分；2）通用智能体范式的选择；3）使用不同 LLM 和 LRM 进行综合评估。其中，\(a\) 和 \(o\) 分别表示动作和观察；\(r_{sca.}\) 和 \(r_{ver.}\) 分别表示评估者给出的标量奖励和反思者给出的言语奖励。

**缺口说明：**主要文字与箭头标签可辨；未提供的是 Tra.、Exp. 等缩写的明确展开，而非据图可补出的内容。图中的图标不含另行可辨的文字标签。

## PDF 第 4 页
![原页呈现 p4](images/a36-004.png)
1）计划生成，探索依据目标和约束生成逻辑连贯、可执行的动作序列；2）计划执行，分析执行后的状态转移推断；3）重新规划，研究面对意外事件时对计划的动态调整。**问题求解**（Shridhar et al., 2021; Yao et al., 2023a; Yang et al., 2018）包括：1）现实世界，在模拟环境中完成任务；2）网络购物，按用户指令选择商品；3）知识问答，借助检索和推理回答复杂问题。

### 2.2 步骤 2：选择通用智能体范式

本阶段选择两种主要范式，研究推理在智能体场景中不同交互和反思模式下的作用。**ReAct**（Yao et al., 2023b）通过与环境实时交互来解决问题，提示模型交替输出与任务有关的语言推理轨迹和具体动作。在接收环境即时反馈的同时，动态推理帮助模型创建、维持并调整高层动作计划。这个过程形式化为部分可观测马尔可夫决策过程（POMDP）（Lauri et al., 2023），需要通过多步交互反复细化策略，用以测试模型在不确定性下将推理与决策结合的能力。相比之下，**Reflexion**（Shinn et al., 2023）利用语言反思提升性能，将二元或标量反馈转化为详细的文字批评，为后续尝试提供明确的改进指引。该方法需要较强的自我评估与反思推理能力，才能产生有意义的调整，通过语义指导迭代改善任务结果。两种范式互为补充，用于探索推理如何在交互与反思情境中塑造智能体行为，揭示它对不同操作需求的适应性。

### 2.3 步骤 3：使用不同的 LLM 和 LRM 评估性能

这一步在已确定的任务和范式中分析 LLM 与 LRM，以多维方法评估推理对智能体效能的影响，探索其实际意义。结合 ReAct 的实时交互与 Reflexion 的迭代反思，我们考察工具使用、计划设计和问题求解中的性能差异，以理解推理对成功的贡献。评估分为两个方面。**性能评估**包括：1）任务通过率，衡量任务完成的正确性；2）效率，跟踪执行所需时间或交互步数；3）成本，评估内存、电力等计算资源消耗。**推理评估**包括：1）思维链（CoT）或推理，分析推理轨迹是否存在及其有效性；2）思考质量，评估推理输出的连贯性和相关性；3）思考长度，衡量产生的推理步骤的范围。两方面分析揭示了不同场景中推理对智能体性能带来的收益、局限与取舍。

### 2.4 研究问题

- **[RQ1]** 在智能体设计的 ReAct 和 Reflection 范式下，LRM 与 LLM 的性能结果如何比较？
- **[RQ2]** 在不同任务类型中，采用 LRM 对智能体的效率与成本有什么影响？
- **[RQ3]** 将 LLM 作为执行组件、LRM 作为反思组件，两者结合能否使智能体系统获得最优性能？
- **[RQ4]** LRM 固有的推理过程，是否是智能体有效发挥功能的必要组成部分？

## PDF 第 5 页
![原页呈现 p5](images/a36-005.png)
<!-- PDF p5, part 1/1; source_sha256 cb30ad0b3c8fad7b05bd087ece408c29240d20860609d248f36ed31b4a671d9e -->

## 3 实验设置

### 3.1 大语言模型

为探索 LaRMA 框架中推理对智能体能力的作用，我们从比较的视角研究大语言模型（LLM）和大推理模型（LRM），选择具有代表性的模型，以揭示它们在不同任务和范式中的优势与局限。

**大语言模型。** 我们根据 LLM 在自然语言任务中的影响力和表现来选择模型，旨在建立通用能力的基线。其中包括开源模型 LLaMA3.1-70B-Instruct¹（Meta, 2024），以及闭源模型 GPT-4o（gpt-4o-2024-11-20（OpenAI, 2024a））和 Claude3.5-Sonnet（claude-3-5-sonnet-20240620（Ahtropic, 2024）），涵盖了最先进语言建模中广泛的架构与训练方法。

**大推理模型。** LRM 针对带有中间“思考”轨迹的多步推理进行了优化，特别侧重于逻辑推导，但其在智能体特定情境（如交互式规划与决策）中的表现仍未得到充分探索。我们考察了一组精心挑选的 LRM：DeepSeek-R1（DeepSeek-AI, 2025a）、Claude3.7-Sonnet（claude-3-7-sonnet-20250219-thinking（Ahtropic, 2025））、Gemini-2.0-Flash²（gemini-2.0-flash-thinking-exp-01-21（DeepMind, 2025））、QWQ-32B-Preview（Qwen, 2024）以及 GLM-Zero（glm-zero-preview（THUDM, 2024）），以探究推理在智能体场景中的影响。

### 3.2 数据集

为研究 LLM 和 LRM 在智能体情境中的推理能力，我们使用了多种已有数据集：METATOOL（Huang et al., 2024b）、API-Bank（Li et al., 2023a）、PlanBench（Valmeekam et al., 2023）、ALFWorld（Shridhar et al., 2021）、Web Shop（Yao et al., 2023a）和 HotpotQA（Yang et al., 2018）。这些数据集涵盖工具使用、计划设计和问题求解等领域，为比较探索提供了丰富的基础。与前文各节不同，我们排除了自定义的“测试数据（我们的）”，仅关注已有数据集，详细指标和维度见表 1。

**表 1：实验所用数据集汇总。** 本表详细列出了在智能体场景中评估 LLM 和 LRM 所用数据集的规模、领域、评估维度和指标。

<table>
<thead>
<tr><th rowspan="2">数据集</th><th colspan="2">数据集信息</th><th colspan="2">评估方法</th></tr>
<tr><th>规模</th><th>领域</th><th>维度</th><th>指标</th></tr>
</thead>
<tbody>
<tr><td>METATOOL</td><td>110</td><td>工具使用</td><td>意识与选择</td><td>准确率</td></tr>
<tr><td>API-Bank</td><td>55</td><td>工具使用</td><td>能力</td><td>准确率</td></tr>
<tr><td>PlanBench</td><td>165</td><td>计划设计</td><td>生成、执行与重新规划</td><td>准确率</td></tr>
<tr><td>ALFWorld</td><td>55</td><td>问题求解</td><td>现实世界</td><td>准确率</td></tr>
<tr><td>Web Shop</td><td>55</td><td>问题求解</td><td>网络购物</td><td>准确率</td></tr>
<tr><td>HotpotQA</td><td>55</td><td>问题求解</td><td>知识问答</td><td>准确率</td></tr>
<tr><td>测试数据（我们的）</td><td>495</td><td>智能体任务</td><td>总体</td><td>准确率、效率与成本</td></tr>
</tbody>
</table>

### 3.3 指标

为量化 LLM 和 LRM 在上述任务和范式中的有效性，我们采用了一组严格定义的评估指标，以刻画智能体表现的不同方面。这些指标的形式化定义如下，以确保测量的精确性与可复现性。

**准确率。** 准确率衡量任务结果的正确性，反映智能体成功完成任务或生成正确回答的能力。其定义为：Accuracy =

---

¹ 下文使用 LLaMA3.1-70B 表示 LLaMA3.1-70B-Instruct。

² 下文使用 Gemini-2.0 表示 Gemini-2.0-Flash。

### 第 5 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p005.visual-zh.md`）

## 表 1

### 原文转写

**Table 1: Summary of Datasets Used in the Experiments. This table details size, domain, evaluation dimensions, and metrics for assessing LLMs and LRMs in agent scenarios.**

表头分组：
- `Dataset`：跨两行。
- `Dataset Information`：下设 `Size`、`Domain`。
- `Evaluation Method`：下设 `Dimension`、`Metric`。

| Dataset | Size | Domain | Dimension | Metric |
|---|---:|---|---|---|
| METATOOL | 110 | Tool Usage | Awareness & Selection | Accuracy |
| API-Bank | 55 | Tool Usage | Capabilities | Accuracy |
| PlanBench | 165 | Plan Design | Generation & Execution & Re-plan | Accuracy |
| ALFWorld | 55 | Problem Solving | Real-World | Accuracy |
| Web Shop | 55 | Problem Solving | Web Shopping | Accuracy |
| HotpotQA | 55 | Problem Solving | Knowledge QA | Accuracy |
| Test data (Ours) | 495 | Agentic Task | Overall | Accuracy & Efficiency & Cost |

### 中文对照

**表 1：实验中使用的数据集概览。本表详细列出在智能体场景中评估大语言模型（LLMs）和大推理模型（LRMs）所用的数据集规模、领域、评估维度及指标。**

表头分组：
- `Dataset`：数据集。
- `Dataset Information`：数据集信息；下设“规模”“领域”。
- `Evaluation Method`：评估方法；下设“维度”“指标”。

| 数据集 | 规模 | 领域 | 维度 | 指标 |
|---|---:|---|---|---|
| METATOOL | 110 | 工具使用 | 认知与选择 | 准确率 |
| API-Bank | 55 | 工具使用 | 能力 | 准确率 |
| PlanBench | 165 | 计划设计 | 生成与执行与重新规划 | 准确率 |
| ALFWorld | 55 | 问题求解 | 现实世界 | 准确率 |
| Web Shop | 55 | 问题求解 | 网页购物 | 准确率 |
| HotpotQA | 55 | 问题求解 | 知识问答 | 准确率 |
| 测试数据（我们的） | 495 | 智能体任务 | 总体 | 准确率与效率与成本 |

### 不能核清的具体位置

- 无。表内文字和数字均可辨认；本表没有可见脚注或单位标注。

## 本页其他图／框及页脚说明

### 原文转写

本页没有其他信息型图、源码／配置／提示或输出框。表格之外的两条可见页脚注释为：

1. `LLaMA3.1-70B is used later to denote LLaMA3.1-70B-Instruct.`
2. `Gemini-2.0 is used later to denote Gemini-2.0-Flash.`

### 中文对照

1. 后文使用 `LLaMA3.1-70B` 表示 `LLaMA3.1-70B-Instruct`。
2. 后文使用 `Gemini-2.0` 表示 `Gemini-2.0-Flash`。

### 不能核清的具体位置

- 页脚两条注释均清晰可辨，属于正文模型名称的注释，并非表 1 的脚注。
- 页底普通正文中的公式只显示到 \(Accuracy =\)，等号右侧在本页未呈现，不能据此补写。

## PDF 第 6 页
![原页呈现 p6](images/a36-006.png)
\(\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}(r=1)\)，其中，\(N\) 为样本数量，\(r\) 为任务完成得分，\(r=1\) 表示成功，\(\mathbf{1}(\cdot)\) 为指示函数。

**效率。** 效率量化任务执行在时间或流程方面的效率，反映智能体决策过程的速度或资源运用能力。其计算方式为：\(Efficiency=\frac{1}{N}\sum_{i=1}^{N}T_i\)，其中，\(T_i\) 为完成第 \(i\) 个任务所花费的时间。

**成本。** 成本评估智能体对计算资源的需求，用于了解部署 LRM 的词元成本。其表达式为：\(Cost=\frac{1}{N}\sum_{i=1}^{N}t_i\)，其中，\(t_i\) 表示完成第 \(i\) 个任务所消耗的词元数量。

## 4 实验结果与分析

### 4.1 性能结果

表 2 展示了各类 LLM 和 LRM 在强调实时交互的 ReAct 范式下的性能结果。该表涵盖工具使用、计划设计和问题求解三个核心领域，通过准确率百分比量化性能，从而展示模型如何应对动态决策情境。研究结果表明，DeepSeek-R1 和 Claude3.7-sonnet 等 LRM 在计划设计任务中的准确率持续超过 90%，显著优于 LLM。这一突出表现凸显了它们在战略规划和自适应推理方面的熟练程度，而这些能力对于应对复杂的多步骤挑战至关重要。相比之下，GPT-4o 和 Claude3.5-sonnet 等 LLM 在工具使用任务中表现出较强的能力，这可能是因为此类活动对推理的要求较低，主要依赖直接执行，并充分利用了模型强大的指令遵循能力。值得注意的是，DeepSeek-R1 和 Gemini-2.0-Flash 在工具使用中的表现出乎意料地差，准确率最低降至 16.22%。对其输出的深入分析提示，这可能源于它们在无法获得实时结果时倾向于生成编造的数据；这是其强大模拟能力带来的副作用，在这一场景中损害了准确性。与此同时，QWQ-32B-Preview 和 GLM-zero 等模型在计划设计和问题求解中的准确率明显较低，凸显出其架构在复杂任务中维持推理能力方面的限制。

**表 2：在 ReAct 范式下评估的 LLM 和 LRM 的性能结果。** 各列分别表示：工具使用（Awa. 表示感知，Sel. 表示选择，Cap. 表示能力）、计划设计（Gen. 表示生成，Exe. 表示执行，Rep. 表示重新规划）以及问题求解（RW. 表示现实世界，WS. 表示网络购物，KQA 表示知识问答）。性能以这些任务的准确率百分比衡量。

| 类型 | 模型 | 工具使用：Awa. | 工具使用：Sel. | 工具使用：Cap. | 计划设计：Gen. | 计划设计：Exe. | 计划设计：Rep. | 问题求解：RW. | 问题求解：WS. | 问题求解：KQA |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LLM | LLaMA3.1-70B | 78.18 | 60.00 | 86.49 | 20.00 | 15.45 | 41.82 | 83.64 | 70.91 | 27.27 |
| LLM | GPT-4o | 83.64 | 60.00 | 89.19 | 20.00 | 27.27 | 34.55 | 89.09 | 81.82 | 29.09 |
| LLM | Claude3.5-sonnet | 83.64 | 61.82 | 82.88 | 60.00 | 63.64 | 50.91 | 94.55 | 70.91 | 30.91 |
| LRM | DeepSeek-R1 | 80.00 | 61.82 | 16.22 | 93.64 | 81.82 | 81.82 | 83.64 | 78.18 | 43.64 |
| LRM | Claude3.7-sonnet | 78.18 | 60.00 | 86.49 | 90.91 | 96.36 | 63.64 | 89.09 | 76.36 | 30.91 |
| LRM | Gemini-2.0-Flash | 76.36 | 65.45 | 16.22 | 60.98 | 54.55 | 45.45 | 78.18 | 76.36 | 30.91 |
| LRM | QWQ-32B-Preview | 76.36 | 60.00 | 27.03 | 19.35 | 5.56 | 18.87 | 5.45 | 14.55 | 0.00 |
| LRM | GLM-zero | 87.27 | 61.82 | 25.23 | 0.00 | 1.85 | 18.18 | 29.09 | 27.27 | 10.00 |

表 3 展示了 LLM 和 LRM 在 Reflexion 范式下的性能结果，该范式以通过反思先前行动来实现迭代改进为核心。结果显示，LRM，尤其是 DeepSeek-R1 和 Claude3.7-sonnet，在计划设计任务中表现出色，准确率超过 95%，这证明了它们通过反思过程优化策略和纠正错误的卓越能力。在工具使用任务中，LLM 和 LRM 的表现相对均衡，这暗示，相较于高级推理，这些任务更依赖基础执行技能，因此缩小了二者之间的差距……

### 第 6 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p006.visual-zh.md`）

## 表 2

### 原文转写

**Table 2: Performance Outcomes of LLMs and LRMs evaluated under ReAct paradigm.**  
The columns represent: Tool Usage (**Awa.** for Awareness, **Sel.** for Selection, **Cap.** for Capabilities), Plan Design (**Gen.** for Generation, **Exe.** for Execution, **Rep.** for Re-plan), and Problem Solving (**RW.** for Real-World, **WS.** for Web Shopping, **KQA** for Knowledge QA). Performance is measured in terms of accuracy percentages across these tasks.

表头按原分组转写如下；数值单位由表题说明为准确率百分比，原单元格内不带 `%`：

| Type | Model | Tool Usage |  |  | Plan Design |  |  | Problem Solving |  |  |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|  |  | Awa. | Sel. | Cap. | Gen. | Exe. | Rep. | RW. | WS. | KQA |
| LLM | LLaMA3.1-70B | 78.18 | 60.00 | 86.49 | 20.00 | 15.45 | 41.82 | 83.64 | 70.91 | 27.27 |
|  | GPT-4o | 83.64 | 60.00 | 89.19 | 20.00 | 27.27 | 34.55 | 89.09 | 81.82 | 29.09 |
|  | Claude3.5-sonnet | 83.64 | 61.82 | 82.88 | 60.00 | 63.64 | 50.91 | 94.55 | 70.91 | 30.91 |
| LRM | DeepSeek-R1 | 80.00 | 61.82 | 16.22 | 93.64 | 81.82 | 81.82 | 83.64 | 78.18 | 43.64 |
|  | Claude3.7-sonnet | 78.18 | 60.00 | 86.49 | 90.91 | 96.36 | 63.64 | 89.09 | 76.36 | 30.91 |
|  | Gemini-2.0-Flash | 76.36 | 65.45 | 16.22 | 60.98 | 54.55 | 45.45 | 78.18 | 76.36 | 30.91 |
|  | QWQ-32B-Preview | 76.36 | 60.00 | 27.03 | 19.35 | 5.56 | 18.87 | 5.45 | 14.55 | 0.00 |
|  | GLM-zero | 87.27 | 61.82 | 25.23 | 0.00 | 1.85 | 18.18 | 29.09 | 27.27 | 10.00 |

原表的 `LLM` 为覆盖前三个模型行的合并单元格，`LRM` 为覆盖后五个模型行的合并单元格。无另列脚注。

### 中文对照

**表 2：在 ReAct 范式下评估的 LLM 和 LRM 的性能结果。**  
各列表示：工具使用（**Awa.** 表示感知，**Sel.** 表示选择，**Cap.** 表示能力）、计划设计（**Gen.** 表示生成，**Exe.** 表示执行，**Rep.** 表示重新规划）以及问题求解（**RW.** 表示现实世界，**WS.** 表示网上购物，**KQA** 表示知识问答）。性能以这些任务中的准确率百分比衡量。

| 原文表头或类别 | 中文对照 |
|---|---|
| Type | 类型 |
| Model | 模型 |
| LLM | 大语言模型 |
| LRM | 大推理模型 |
| Tool Usage | 工具使用 |
| Awa. / Awareness | 感知 |
| Sel. / Selection | 选择 |
| Cap. / Capabilities | 能力 |
| Plan Design | 计划设计 |
| Gen. / Generation | 生成 |
| Exe. / Execution | 执行 |
| Rep. / Re-plan | 重新规划 |
| Problem Solving | 问题求解 |
| RW. / Real-World | 现实世界 |
| WS. / Web Shopping | 网上购物 |
| KQA / Knowledge QA | 知识问答 |

模型标识与全部数值保持上述原文转写不变。

### 不能核清的具体位置

无。表题、分组表头、各模型标识及全部数值均可辨认。本页没有其他信息型图表、源码／配置／提示或输出框；正文提及的 Table 3 未在本页呈现。

## PDF 第 7 页
![原页呈现 p7](images/a36-007.png)
<!-- PDF p7, part 1/1; source_sha256 674a87b7e4df5a23b999b15fe8bd8e4ae19aacd938d3f2ed8ba27c5918c6506e -->

该领域中的模型类型。然而，QWQ-32B-Preview 和 GLM-zero 等模型的表现并不稳定，其准确率明显较低，表明它们的架构在迭代框架内持续进行推理方面存在不足。

表 3：在 Reflexion 范式下评估的 LLM 和 LRM 的性能结果。

| 类型 | 模型 | 工具使用：Awa. | 工具使用：Sel. | 工具使用：Cap. | 规划设计：Gen. | 规划设计：Exe. | 规划设计：Rep. | 问题求解：RW. | 问题求解：WS. | 问题求解：KQA |
|---|---|---|---|---|---|---|---|---|---|---|
| LLM | LLaMA3.1-70B | 100.00 | 70.91 | 90.09 | 50.91 | 33.64 | 65.45 | 90.91 | 87.27 | 32.73 |
| LLM | GPT-4o | 96.36 | 78.18 | 89.19 | 36.36 | 41.82 | 61.82 | 98.18 | 98.18 | 34.55 |
| LLM | Claude3.5-sonnet | 100.00 | 18.18 | 90.09 | 80.00 | 89.09 | 92.73 | 96.36 | 83.64 | 43.64 |
| LRM | DeepSeek-R1 | 100.00 | 78.18 | 16.22 | 100.00 | 98.18 | 98.18 | 96.36 | 98.18 | 54.55 |
| LRM | Claude3.7-sonnet | 92.73 | 74.55 | 87.39 | 96.36 | 96.36 | 80.00 | 100.00 | 87.27 | 38.18 |
| LRM | Gemini-2.0-Flash | 98.18 | 76.36 | 16.22 | 90.24 | 96.36 | 94.55 | 94.55 | 94.55 | 38.18 |
| LRM | QWQ-32B-Preview | 100.00 | 74.55 | 77.48 | 35.48 | 11.11 | 28.30 | 7.27 | 21.82 | 0.00 |
| LRM | GLM-zero | 100.00 | 74.55 | 32.43 | 18.18 | 18.52 | 40.00 | 58.18 | 54.55 | 20.00 |

除了这些针对特定任务的发现，分析还揭示了一种更普遍的规律：表 3 所示的 Reflexion 范式下的性能始终优于表 2 中 ReAct 范式下的性能，LLM 和 LRM 均是如此。这种提升在 LLM 上尤为突出，Reflexion 的迭代框架显著改善了其表现，这可能是因为该框架契合了 LLM 在连续循环中完善回答的能力。然而，对于 LRM 而言，收益似乎没有那么明显，这暗示其内在推理机制与 Reflexion 的反思器模块之间可能存在重叠或干扰，从而可能限制进一步的提升。为了进一步探究这种架构层面的相互作用，我们深入探索了 Reflexion 过程，仔细考察了每次反思迭代的结果，如图 3 所示。这项研究揭示了三个关键发现：1）LRM（例如 DeepSeek-R1、Gemini-2.0-Flash、Claude3.7-sonnet）在大多数任务上始终优于 LLM，以及 GLM-zero 和 QWQ-32B-Preview 等表现不佳的 LRM，展现出其适合复杂问题求解的精细推理能力；2）LRM 呈现出快速收敛的特点，通常在早期一到两个反思循环内就能达到接近最优的性能，之后几乎没有改善，而 LLM 往往需要四到五个循环才能达到准确率峰值，这表明二者具有不同的优化轨迹；3）性能随数据集类型而变化，LRM 凭借逻辑排序能力，在 PlanBench 等结构化数据集上表现出色，而 LLM 则利用其强大的语言理解能力，在 WebShop 等非结构化数据集上取得优异表现。这些观察结果凸显了模型架构、范式设计与任务特征之间复杂而微妙的相互作用，为改进基于智能体的系统中的推理策略提供了有启发性的视角。

> **[RQ1] 在智能体设计的 ReAct 和 Reflection 范式下，LRM 与 LLM 的性能表现相比如何？**
>
> **回答：**LRM 在这两种范式下通常都优于 LLM，尤其擅长规划设计等推理密集型任务，而 LLM 在以执行为重点的工具使用方面占有优势。Reflexion 带来的性能提升大于 ReAct，其中 LRM 收敛更快，而 LLM 则受益于更长时间的迭代，这体现了二者不同的推理优势。

## 4.2 效率与成本结果

尽管 LRM 在一系列任务中的准确率通常高于 LLM，但我们的探索揭示了一项重要的权衡：由于采用深度推理机制，LRM 往往需要更高的计算成本和更长的处理时间。为系统地研究这一关系，我们在三个数据集上评估了效率与成本指标，即 token 消耗量和执行时间。图 4 展示了核密度估计图，揭示了 LLM 和 LRM 在这些领域中的 token 使用量和时间消耗的概率分布。研究结果表明，LRM 的 token 数量始终较高，尤其是在规划设计任务中，其多步推理产生了

7

### 第 7 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p007.visual-zh.md`）

## 表 3

### 原文转写

**Table 3: Performance Outcomes of LLMs and LRMs evaluated under Reflexion paradigm.**

原表为两层列标题，分组关系如下：

- `Tool Usage`：`Awa.`、`Sel.`、`Cap.`
- `Plan Design`：`Gen.`、`Exe.`、`Rep.`
- `Problem Solving`：`RW.`、`WS.`、`KQA`

下表将原表合并的 `Type` 单元格在对应行重复列出，便于明确归属；数值保持原样。

| Type | Model | Tool Usage / Awa. | Tool Usage / Sel. | Tool Usage / Cap. | Plan Design / Gen. | Plan Design / Exe. | Plan Design / Rep. | Problem Solving / RW. | Problem Solving / WS. | Problem Solving / KQA |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LLM | LLaMA3.1-70B | 100.00 | 70.91 | 90.09 | 50.91 | 33.64 | 65.45 | 90.91 | 87.27 | 32.73 |
| LLM | GPT-4o | 96.36 | 78.18 | 89.19 | 36.36 | 41.82 | 61.82 | 98.18 | 98.18 | 34.55 |
| LLM | Claude3.5-sonnet | 100.00 | 18.18 | 90.09 | 80.00 | 89.09 | 92.73 | 96.36 | 83.64 | 43.64 |
| LRM | DeepSeek-R1 | 100.00 | 78.18 | 16.22 | 100.00 | 98.18 | 98.18 | 96.36 | 98.18 | 54.55 |
| LRM | Claude3.7-sonnet | 92.73 | 74.55 | 87.39 | 96.36 | 96.36 | 80.00 | 100.00 | 87.27 | 38.18 |
| LRM | Gemini-2.0-Flash | 98.18 | 76.36 | 16.22 | 90.24 | 96.36 | 94.55 | 94.55 | 94.55 | 38.18 |
| LRM | QWQ-32B-Preview | 100.00 | 74.55 | 77.48 | 35.48 | 11.11 | 28.30 | 7.27 | 21.82 | 0.00 |
| LRM | GLM-zero | 100.00 | 74.55 | 32.43 | 18.18 | 18.52 | 40.00 | 58.18 | 54.55 | 20.00 |

本表未见脚注或单位标注。

### 中文对照

**表 3：在 Reflexion 范式下评估的 LLM 与 LRM 的性能结果。**

| 原文 | 中文对照 |
|---|---|
| Type | 类型 |
| Model | 模型 |
| LLM | 大语言模型 |
| LRM | 大推理模型 |
| Tool Usage | 工具使用 |
| Plan Design | 计划设计 |
| Problem Solving | 问题求解 |
| Awa. | 原表缩写 `Awa.`；本页未给出全称，不能据本页确定完整中文名称 |
| Sel. | 原表缩写 `Sel.`；本页未给出全称，不能据本页确定完整中文名称 |
| Cap. | 原表缩写 `Cap.`；本页未给出全称，不能据本页确定完整中文名称 |
| Gen. | 原表缩写 `Gen.`；本页未给出全称，不能据本页确定完整中文名称 |
| Exe. | 原表缩写 `Exe.`；本页未给出全称，不能据本页确定完整中文名称 |
| Rep. | 原表缩写 `Rep.`；本页未给出全称，不能据本页确定完整中文名称 |
| RW. | 原表缩写 `RW.`；本页未给出全称，保留原文 |
| WS. | 原表缩写 `WS.`；本页未给出全称，保留原文 |
| KQA | 原表缩写 `KQA`；本页未给出全称，保留原文 |

模型标识和全部数值与原文表格一致，不作改写。

### 不能核清的具体位置

- 无无法辨认的表格文字或数值。
- 各缩写的全称及数值单位未在本表中标出；这是本页提供信息的限制，并非图像模糊。不能自行补成百分比或扩写缩写。

## RQ1 问答框（无独立图表编号）

### 原文转写

以下保留框内可见换行及行末连字符：

```text
[RQ1] How do the performance outcomes of LRM and LLM compare under the ReAct
and Reflection paradigms of Agent design?
Response: LRMs generally surpass LLMs in both paradigms, excelling in reasoning-
heavy tasks like Plan Design, while LLMs hold an edge in execution-focused Tool
Usage. Reflexion boosts performance more than ReAct, with LRMs converging faster
and LLMs benefiting from prolonged iteration, reflecting distinct reasoning strengths.
```

### 中文对照

**[RQ1]** 在智能体设计的 ReAct 和 Reflection 范式下，LRM 与 LLM 的性能结果相比如何？

**回答：** 在这两种范式下，LRM 总体上优于 LLM，擅长计划设计等推理密集型任务，而 LLM 在侧重执行的工具使用方面占有优势。Reflexion 对性能的提升大于 ReAct；LRM 收敛更快，而 LLM 则受益于更长时间的迭代，体现出不同的推理优势。

### 不能核清的具体位置

- 无无法辨认的文字。
- 问题中可见原文为 `Reflection`，回答中为 `Reflexion`；两者按原文分别保留，未统一或修正。
- `reasoning-` 位于原框行末，下一行以 `heavy` 开头；转写保留该换行和连字符。

## PDF 第 8 页
![原页呈现 p8](images/a36-008.png)
<!-- PDF p8, part 1/1; source_sha256 bcc1a622befba69620b9f956f57b46f664d632e8558569baa8555e056a5298db -->

### (a) 工具感知

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：60、70、80、90、100

### (b) 工具选择

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：50、60、70、80

### (c) 工具能力

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：0、25、50、75、100

### (d) 计划生成

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：0、25、50、75、100

### (e) 计划执行

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：0、25、50、75、100

### (f) 计划重规划

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：0、25、50、75、100

### (g) 真实世界

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：0、25、50、75、100

### (h) 网络购物

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：0、25、50、75、100

### (i) 知识问答

模型标签：CL3.5、DS-R1、GPT-4o、CL3.7、L3.1-70B、Gemini-2.0、GLM-zero、QWQ-32B-Preview

刻度：0、10、20、30、40、50、60。

图例：ReAct、第 1 轮、第 2 轮、第 3 轮、第 4 轮、第 5 轮。

**图 3：Reflexion 各次迭代中的性能趋势。** 本图展示了 Reflexion 范式下 5 轮中的准确率变化。模型标记如下：LLaMA3.1-70B（L3.1-70B）、GPT-4o、Claude3.5-sonnet（CL3.5）、DeepSeek-R1（DS-R1）、Claude3.7-sonnet（CL3.7）、Gemini-2.0-Flash（Gemini-2.0）、QWQ-32B-Preview（QWQ-32B）和 GLM-zero。

更密集的中间输出，其中 token 用量的中位数显著高于 LLM。同样，在问题求解任务中，LRM 的执行时间也显著延长，平均耗时高于 LLM，这是迭代推理轨迹所带来的计算负载造成的。相比之下，在工具使用任务中，两类模型的 token 用量分布更为接近，这可能反映出这些任务依赖执行而非大量推理。值得注意的是，DeepSeek-R1 等 LRM 的准确率表现出快速收敛，但其代价是资源需求增加，而 GPT-4o 等 LLM 在较简单的任务中仍能保持效率。这些观察结果凸显了智能体场景中性能提升与资源成本之间的微妙平衡，表明在资源或时间受限的情境下，部署 LRM 需要审慎考虑。

8

### 第 8 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p008.visual-zh.md`）

## 图中文字与中译（AI 辅助）

## 1. 全部子图题与坐标刻度

刻度按由内向外排列。

| 子图 | 英文子图题 | 中文 | 图中标出的径向刻度 |
|---|---|---|---|
| (a) | Tool Awareness | 工具意识 | 60 / 70 / 80 / 90 / 100 |
| (b) | Tool Selection | 工具选择 | 50 / 60 / 70 / 80 |
| (c) | Tool Capability | 工具能力 | 0 / 25 / 50 / 75 / 100 |
| (d) | Plan Generation | 计划生成 | 0 / 25 / 50 / 75 / 100 |
| (e) | Plan Execution | 计划执行 | 0 / 25 / 50 / 75 / 100 |
| (f) | Plan Re-plan | 计划重规划 | 0 / 25 / 50 / 75 / 100 |
| (g) | Real-World | 现实世界 | 0 / 25 / 50 / 75 / 100 |
| (h) | Web Shopping | 网络购物 | 0 / 25 / 50 / 75 / 100 |
| (i) | Knowledge QA | 知识问答 | **0 / 10 / 20 / 30 / 40 / 50 / 60** |

**特别核对：(i)“Knowledge QA”的刻度确实是 0、10、20、30、40、50、60。** 图中未标出百分号或其他刻度单位。

## 2. 全部子图共用的模型轴标签

九幅子图的模型标签相同。从顶部起，顺时针依次为：

1. `CL3.5`
2. `GPT-4o`
3. `L3.1-70B`
4. `GLM-zero`
5. `QWQ-32B-Preview`
6. `Gemini-2.0`
7. `CL3.7`
8. `DS-R1`

### 图注中的模型全称与缩写对应

| 图注所写模型全称 | 图注所列缩写 | 中文说明 |
|---|---|---|
| LLaMA3.1-70B | L3.1-70B | LLaMA 3.1，70B模型 |
| GPT-4o | 未另列缩写 | GPT-4o |
| Claude3.5-sonnet | CL3.5 | Claude 3.5 Sonnet |
| DeepSeek-R1 | DS-R1 | DeepSeek-R1 |
| Claude3.7-sonnet | CL3.7 | Claude 3.7 Sonnet |
| Gemini-2.0-Flash | Gemini-2.0 | Gemini 2.0 Flash |
| QWQ-32B-Preview | QWQ-32B | QWQ-32B预览版 |
| GLM-zero | 未另列缩写 | GLM-zero |

注意：**模型轴上写的是 `QWQ-32B-Preview`，图注括号中的缩写则是 `QWQ-32B`**，两处原文不同，分别保留。

## 3. 图例

图例从左至右为：

| 原文 | 中文 | 线条颜色 |
|---|---|---|
| ReAct | ReAct（方法名） | 棕色 |
| Round 1 | 第1轮 | 紫色 |
| Round 2 | 第2轮 | 红色 |
| Round 3 | 第3轮 | 绿色 |
| Round 4 | 第4轮 | 橙色 |
| Round 5 | 第5轮 | 蓝色 |

## 4. 图注完整转写

> Figure 3: Performance trends across Reflexion iterations. This figure illustrates the accuracy progression under the Reflexion paradigm across 5 rounds. Models are denoted as follows: LLaMA3.1-70B (L3.1-70B), GPT-4o, Claude3.5-sonnet (CL3.5), DeepSeek-R1 (DS-R1), Claude3.7-sonnet (CL3.7), Gemini-2.0-Flash (Gemini-2.0), QWQ-32B-Preview (QWQ-32B) and GLM-zero.

### 中文翻译

> 图3：Reflexion迭代过程中的性能趋势。本图展示了Reflexion范式下5轮迭代的准确率变化。模型标记如下：LLaMA3.1-70B（L3.1-70B）、GPT-4o、Claude3.5-sonnet（CL3.5）、DeepSeek-R1（DS-R1）、Claude3.7-sonnet（CL3.7）、Gemini-2.0-Flash（Gemini-2.0）、QWQ-32B-Preview（QWQ-32B）以及GLM-zero。

## PDF 第 9 页
![原页呈现 p9](images/a36-009.png)
<!-- PDF p9, part 1/1; source_sha256 570a2cf9e8a6300370d6112b793a9a8a3372cb4fc4639078058b351556035add -->

```text
                 1e−3      计划设计                 1e−3      工具使用                    1e−5 问题求解
                                                2.0                                                       LLM
             2                                                                          2                 LRM
                                                1.5
   密度      1                                  1.0                                     1
                                                0.5
             0                                  0.0                                     0
                 0       2000 4000       6000         0       2000 4000       6000            0    100000 200000
                            词元数                              词元数                                 词元数
                           计划设计                            工具使用                              问题求解
                                                                                       0.04               LLM
          0.2                                   0.2                                                       LRM
密度      0.1                                   0.1                                    0.02

          0.0                                   0.0                                    0.00
                     0      50     100                    0      20       40                  0   200 400 600 800
                              时间                              时间                                   时间
```

图 4：LLM 和 LRM 在三个任务领域中的词元用量与执行时间的概率分布。

**[RQ2] 在不同任务类型中，采用 LRM 对智能体的效率和成本有何影响？**

**回答：**采用 LRM 可以提高准确率，但会增加词元消耗和执行时间，尤其是在计划设计和问题求解等推理密集型任务中；相比之下，LLM 在工具使用等执行驱动型任务中具有出色的效率。这种权衡要求根据任务复杂度和资源可用性进行策略性部署。

### 4.3 ReAct 中的思考探索：Act-think 与 Act-only

为了探索 ReAct 框架中“思考”（think）组件的重要性——该框架将推理轨迹与行动交织在一起——我们研究了两种不同的模式：Yao et al. (2023b) 所描述的原始 Act-think 模式，以及跳过推理、直接执行行动的 Act-only 模式。这项研究在问题求解数据集（即现实世界（RW.）、网络购物（WS.）和知识问答（KQA））上展开，以揭示推理在不同任务场景中的影响。

表 4：ReAct 范式中 Act-think 与 Act-only 模式的性能比较。表中列出 LLM 和 LRM 的准确率百分比，括号内为从 Act-think 切换到 Act-only 的变化（蓝色表示提升，橙色表示下降）。

| 任务类型 | 模型类别 | 模型 | Act-think | Act-only |
|---|---|---|---:|---:|
| RW. | LLM | LLaMA3.1-70B | 83.64 | 76.36 (-7.28) |
| RW. | LLM | Claude3.5-sonnet | 94.55 | 83.64 (-10.91) |
| RW. | LRM | DeepSeek-R1 | 83.64 | 80.00 (-3.64) |
| RW. | LRM | Claude3.7-sonnet | 89.09 | 94.55 (+5.46) |
| WS. | LLM | LLaMA3.1-70B | 70.91 | 78.18 (+7.27) |
| WS. | LLM | Claude3.5-sonnet | 70.91 | 87.27 (+16.36) |
| WS. | LRM | DeepSeek-R1 | 78.18 | 70.91 (-7.27) |
| WS. | LRM | Claude3.7-sonnet | 76.36 | 89.09 (+12.73) |
| KQA | LLM | LLaMA3.1-70B | 27.27 | 30.91 (+3.64) |
| KQA | LLM | Claude3.5-sonnet | 30.91 | 32.73 (+1.82) |
| KQA | LRM | DeepSeek-R1 | 43.64 | 40 (-3.64) |
| KQA | LRM | Claude3.7-sonnet | 30.91 | 43.64 (+12.73) |

表 4 详细列出的结果揭示了三个关键规律：1）在 RW. 任务中，子目标规划和状态跟踪需要大量推理，省略“思考”模块会显著削弱 LLM 的性能，而 LRM 通常保持稳定，甚至略有提升，这表明 LLM 在复杂导航中高度依赖显式推理，而 LRM 则利用其内在的推理优势；2）对于以结构化、面向执行的决策为特征的 WS. 任务，Act-only 模式提高了 LLM 和 LRM 的性能，这可能是由于计算开销降低，以及对审慎推理的需求降低（句子接下页）。

9

### 第 9 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p009.visual-zh.md`）

## 图 4

### 原文转写

**Figure 4: Probability Distributions of Token Usage and Execution Time for LLMs and LRMs Across Three Task Domains.**

六个子图按原位置排列如下。纵轴的科学计数法倍率单独列出；曲线没有可见的逐点数字标注。

| 位置 | 子图标题 | 横轴名称 | 横轴可见刻度 | 纵轴名称 | 纵轴可见刻度 | 纵轴倍率 |
|---|---|---|---|---|---|---|
| 上左 | Plan Design | Tokens | 0, 2000, 4000, 6000 | Density | 0, 1, 2 | 1e−3 |
| 上中 | Tool Usage | Tokens | 0, 2000, 4000, 6000 | 未重复显示 | 0.0, 0.5, 1.0, 1.5, 2.0 | 1e−3 |
| 上右 | Problem Solving | Tokens | 0, 100000, 200000 | 未重复显示 | 0, 1, 2 | 1e−5 |
| 下左 | Plan Design | Time | 0, 50, 100 | Density | 0.0, 0.1, 0.2 | 无 |
| 下中 | Tool Usage | Time | 0, 20, 40 | 未重复显示 | 0.0, 0.1, 0.2 | 无 |
| 下右 | Problem Solving | Time | 0, 200, 400, 600, 800 | 未重复显示 | 0.00, 0.02, 0.04 | 无 |

**可见图例：**

- 上右子图：蓝色 `LLM`；橙色 `LRM`。
- 下右子图：绿色 `LLM`；紫色 `LRM`。

### 中文对照

**图 4：LLM 和 LRM 在三个任务领域中的词元使用量与执行时间的概率分布。**

| 英文 | 中文 |
|---|---|
| Plan Design | 计划设计 |
| Tool Usage | 工具使用 |
| Problem Solving | 问题求解 |
| Tokens | 词元数 |
| Time | 时间 |
| Density | 密度 |
| LLM | 大语言模型（LLM） |
| LRM | 大推理模型（LRM） |

数字刻度及 `1e−3`、`1e−5` 倍率均保持原样。

### 不能核清的具体位置

- `Time` 横轴没有标明时间单位，不能补写为秒或其他单位。
- 中列、右列子图没有重复印出纵轴名称；上左、上中、下左、下中没有独立图例框。
- 曲线上没有逐点数值标注，不对峰值、交点或其他未标注点估值。

## [RQ2] 问答框

### 原文转写

> **[RQ2]** What is the impact of employing LRM on the efficiency and cost of Agents across different task types?  
> **Response:** Employing LRMs boosts accuracy but increases token consumption and execution time, especially in reasoning-intensive tasks like Plan Design and Problem Solving, compared to LLMs, which excel in efficiency for execution-driven tasks such as Tool Usage. This trade-off calls for strategic deployment tailored to task complexity and resource availability.

### 中文对照

> **[RQ2]** 在不同任务类型中，采用 LRM 对智能体的效率和成本有什么影响？  
> **回答：** 与 LLM 相比，采用 LRM 会提高准确率，但也会增加词元消耗和执行时间，尤其是在计划设计和问题求解等推理密集型任务中；而 LLM 在工具使用等执行驱动型任务中具有出色的效率。这种权衡要求根据任务复杂性和资源可用性进行有针对性的策略性部署。

### 不能核清的具体位置

无。框内可见文本完整。

## 表 4

### 原文转写

**Table 4: Performance Comparison of Act-think and Act-only Modes in the ReAct Paradigm. Accuracy percentages for LLMs and LRMs are shown, with changes from Act-think to Act-only in parentheses (blue for gains, orange for losses).**

下表将原表合并单元格的内容在各行重复列出，以明确对应关系；模型标识与全部数值保持原文。

| Task | Type | Model | Act-think | Act-only |
|---|---|---|---|---|
| RW. | LLM | LLaMA3.1-70B | 83.64 | 76.36 (-7.28) |
| RW. | LLM | Claude3.5-sonnet | 94.55 | 83.64 (-10.91) |
| RW. | LRM | DeepSeek-R1 | 83.64 | 80.00 (-3.64) |
| RW. | LRM | Claude3.7-sonnet | 89.09 | 94.55 (+5.46) |
| WS. | LLM | LLaMA3.1-70B | 70.91 | 78.18 (+7.27) |
| WS. | LLM | Claude3.5-sonnet | 70.91 | 87.27 (+16.36) |
| WS. | LRM | DeepSeek-R1 | 78.18 | 70.91 (-7.27) |
| WS. | LRM | Claude3.7-sonnet | 76.36 | 89.09 (+12.73) |
| KQA | LLM | LLaMA3.1-70B | 27.27 | 30.91 (+3.64) |
| KQA | LLM | Claude3.5-sonnet | 30.91 | 32.73 (+1.82) |
| KQA | LRM | DeepSeek-R1 | 43.64 | 40 (-3.64) |
| KQA | LRM | Claude3.7-sonnet | 30.91 | 43.64 (+12.73) |

**单元格底色：**

- 橙色：`76.36 (-7.28)`、`83.64 (-10.91)`、`80.00 (-3.64)`、`70.91 (-7.27)`、`40 (-3.64)`。
- 蓝色：`94.55 (+5.46)`、`78.18 (+7.27)`、`87.27 (+16.36)`、`89.09 (+12.73)`、`30.91 (+3.64)`、`32.73 (+1.82)`、`43.64 (+12.73)`。

表下未见独立脚注。

### 中文对照

**表 4：ReAct 范式中 Act-think 与 Act-only 模式的性能比较。表中给出了 LLM 和 LRM 的准确率百分比，括号内为从 Act-think 到 Act-only 的变化（蓝色表示提升，橙色表示下降）。**

| 英文／标识 | 中文对照 |
|---|---|
| Task | 任务 |
| Type | 类型 |
| Model | 模型 |
| Act-think | Act-think（行动—思考）模式 |
| Act-only | Act-only（仅行动）模式 |
| ReAct | ReAct（框架名称，保留原文） |
| LLM | 大语言模型（LLM） |
| LRM | 大推理模型（LRM） |
| RW. | 现实世界（本页正文展开为 Real-World） |
| WS. | 网页购物（本页正文展开为 Web Shopping） |
| KQA | 知识问答（本页正文展开为 Knowledge QA） |

模型标识 `LLaMA3.1-70B`、`Claude3.5-sonnet`、`DeepSeek-R1`、`Claude3.7-sonnet` 不改写。各数值、正负号及括号与原文转写一一对应；准确率单位为百分比，括号内变化按原表保留，不重新计算或修正。

### 不能核清的具体位置

无。表内文字与数值可辨。KQA／LRM／DeepSeek-R1 行的 Act-only 值原文为 `40 (-3.64)`，未印小数位，按原样保留。

## PDF 第 10 页
![原页呈现 p10](images/a36-010.png)
<!-- PDF p10, part 1/1; source_sha256 315c02aad158f37295132978bfca056e743dc25fa71f48ffb26b0b8de082bbd7 -->

（接上页）这使其倾向于快速行动而非反思；3）在 KQA 任务中，结果出现分化，LLM 略有提升，而 LRM 的结果有好有坏，这暗示推理的价值取决于任务的具体需求和模型架构。综合来看，这些发现表明，从 Act-think 转向 Act-only 能够改善较简单、以执行为驱动的任务的表现，但对于复杂情境，推理仍不可或缺；Claude3.7-sonnet 在所有条件下都展现出显著的稳健性，凸显了任务性质与推理依赖之间的相互作用。

## 4.4 零样本与少样本性能探索

为研究 LLM 和 LRM 如何适应不同程度的上下文引导，我们考察了它们从少样本设置（向模型提供少量示例）转向零样本设置（不提供任何先前示例）时的性能变化。该分析涵盖问题求解数据集，以评估模型在这些条件下的稳健性和对推理的依赖程度。表 5 所示的结果凸显了几种不同趋势：1）LLM 在零样本设置下通常会出现大幅性能下降，尤其是在 RW. 和 WS. 任务中，这可能是因为它们依赖由示例驱动的指令遵循能力，而这种能力在缺乏引导时会失效，从而妨碍有效泛化；2）LRM 展现出更强的稳健性，性能下降较小，甚至保持稳定，如 KQA 中所观察到的那样，这可能是因为其高级推理能力使它们能够基于内部知识进行外推，从而降低了对明确示例的需求；3）LLM 和 LRM 在 RW. 任务中均出现性能下降，这表明现实世界问题求解存在独特的挑战，例如动态状态跟踪和上下文歧义，需要结合推理与基于示例的支持，才能达到最佳性能。这些发现表明，尽管 LRM 能够利用推理应对零样本条件下的障碍，但任务复杂性和模型设计仍对适应能力起着关键作用，而 LLM 更容易受到失去少样本支撑的影响。

**表 5：少样本与零样本条件下的性能比较。** 表中展示了 LLM 和 LRM 的准确率，括号内为从少样本到零样本的变化（蓝色表示提升，橙色表示下降）。

| 任务 | 类型 | 模型 | 少样本 | 零样本 |
|---|---|---|---:|---:|
| RW. | LLM | LLaMA3.1-70B | 83.64 | 10.91 (-72.72) |
| RW. | LLM | GPT-4o | 89.09 | 5.45 (-83.64) |
| RW. | LLM | Claude3.5-sonnet | 94.55 | 60.00 (-34.55) |
| RW. | LRM | DeepSeek-R1 | 83.64 | 63.64 (-20.00) |
| RW. | LRM | Claude3.7-sonnet | 89.09 | 70.91 (-18.18) |
| WS. | LLM | LLaMA3.1-70B | 70.91 | 81.82 (+10.91) |
| WS. | LLM | GPT-4o | 81.82 | 67.27 (-14.55) |
| WS. | LLM | Claude3.5-sonnet | 70.91 | 36.36 (-34.55) |
| WS. | LRM | DeepSeek-R1 | 78.18 | 69.09 (-9.09) |
| WS. | LRM | Claude3.7-sonnet | 76.36 | 83.64 (+7.28) |
| KQA | LLM | LLaMA3.1-70B | 27.27 | 29.09 (+1.82) |
| KQA | LLM | GPT-4o | 29.09 | 34.55 (+5.46) |
| KQA | LLM | Claude3.5-sonnet | 30.91 | 36.36 (+5.45) |
| KQA | LRM | DeepSeek-R1 | 43.64 | 43.64 (0.00) |
| KQA | LRM | Claude3.7-sonnet | 30.91 | 29.09 (-1.82) |

## 4.5 LRM 作为智能体时面临的困境

**深度思考还是过度思考？** 在实验中，我们观察到，像 DeepSeek 这样的 LRM 经常表现出较长的思考时长和过多的 token 消耗。为探究这一现象，我们引入了“过度思考率”指标（Chen et al., 2024），以辨别 LRM 是在进行深度思考，还是偏向了过度思考。我们在九项任务上测试了 DeepSeek-R1 和 Claude3.7，结果如图 5 所示。这项研究揭示了三个关键发现：1）与 Claude3.7 相比，DeepSeek-R1 表现出更强的过度思考倾向，表明其更容易进行不必要的审慎思考；2）在思考长度方面，Claude3.7 始终（接下页）

**图 5：DeepSeek-R1 和 Claude3.7-sonnet 的过度思考率探索。**

- 左纵轴：过度思考率（%）；刻度：0、20、40、60、80、100。
- 右纵轴：思考长度；刻度：0、500、1000、1500、2000、2500。
- 横轴：任务类型；标签：Awa.、Sel.、Cap.、Gen.、Exe.、Rep.、RW.、WS.、KQA。
- 图例：DeepSeek-R1 OR.、Claude3.7-sonnet OR.、DeepSeek-R1 TL.、Claude3.7-sonnet TL.。

10

### 第 10 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p010.visual-zh.md`）

## 表 5

### 原文转写

**标题：**  
Table 5: Performance Comparison of Few-shot and Zero-shot Conditions. Accuracy for LLMs and LRMs is shown, with changes from Few-shot to Zero-shot in parentheses (blue for gains, orange for losses).

表中 Task 和 Type 的合并单元格在下表中逐行重复列出，以明确归属；数值保持原样。

| Task | Type | Model | Few-shot | Zero-shot |
|---|---|---|---:|---:|
| RW. | LLM | LLaMA3.1-70B | 83.64 | 10.91 (-72.72) |
| RW. | LLM | GPT-4o | 89.09 | 5.45 (-83.64) |
| RW. | LLM | Claude3.5-sonnet | 94.55 | 60.00 (-34.55) |
| RW. | LRM | DeepSeek-R1 | 83.64 | 63.64 (-20.00) |
| RW. | LRM | Claude3.7-sonnet | 89.09 | 70.91 (-18.18) |
| WS. | LLM | LLaMA3.1-70B | 70.91 | 81.82 (+10.91) |
| WS. | LLM | GPT-4o | 81.82 | 67.27 (-14.55) |
| WS. | LLM | Claude3.5-sonnet | 70.91 | 36.36 (-34.55) |
| WS. | LRM | DeepSeek-R1 | 78.18 | 69.09 (-9.09) |
| WS. | LRM | Claude3.7-sonnet | 76.36 | 83.64 (+7.28) |
| KQA | LLM | LLaMA3.1-70B | 27.27 | 29.09 (+1.82) |
| KQA | LLM | GPT-4o | 29.09 | 34.55 (+5.46) |
| KQA | LLM | Claude3.5-sonnet | 30.91 | 36.36 (+5.45) |
| KQA | LRM | DeepSeek-R1 | 43.64 | 43.64 (0.00) |
| KQA | LRM | Claude3.7-sonnet | 30.91 | 29.09 (-1.82) |

**脚注：** 无。

### 中文对照

**标题：**  
表 5：少样本与零样本条件下的性能比较。表中展示了 LLM 和 LRM 的准确率，括号内为从少样本到零样本的变化（蓝色表示提升，橙色表示下降）。

| 原文 | 中文 |
|---|---|
| Task | 任务 |
| Type | 类型 |
| Model | 模型 |
| Few-shot | 少样本 |
| Zero-shot | 零样本 |
| LLM | 大语言模型 |
| LRM | 大推理模型 |

模型标识 `LLaMA3.1-70B`、`GPT-4o`、`Claude3.5-sonnet`、`DeepSeek-R1`、`Claude3.7-sonnet` 保持原文。任务标签 `RW.`、`WS.`、`KQA` 在本表中未展开，保留原样。所有数值及括号中的正负变化均与原文表格一一对应，不作修正。

### 不能核清的具体位置

- 无看不清的单元格。
- 表内未明确标注准确率的单位，不能自行补写 `%`。
- `RW.`、`WS.`、`KQA` 的完整名称未在本表内给出。

---

## 图 5

### 原文转写

**标题：**  
Figure 5: Exploration of Overthinking Rates for DeepSeek-R1 and Claude3.7-sonnet.

**坐标轴及可见刻度：**

| 位置 | 名称 | 可见刻度／标签 |
|---|---|---|
| 横轴 | Task Type | Awa.、Sel.、Cap.、Gen.、Exe.、Rep.、RW.、WS.、KQA |
| 左纵轴 | Overthinking Rate (%) | 0、20、40、60、80、100 |
| 右纵轴 | Think length | 0、500、1000、1500、2000、2500 |

**图例：**

| 图形标识 | 原文 |
|---|---|
| 浅蓝色柱 | DeepSeek-R1 OR. |
| 浅粉色柱 | Claude3.7-sonnet OR. |
| 蓝色折线、圆形标记 | DeepSeek-R1 TL. |
| 粉红色折线、圆形标记 | Claude3.7-sonnet TL. |

**数据标注：** 柱和折线数据点旁均没有单独的数字标注，不估读数值。

**脚注：** 无。

### 中文对照

**标题：**  
图 5：DeepSeek-R1 和 Claude3.7-sonnet 的过度思考率探索。

| 原文 | 中文 |
|---|---|
| Task Type | 任务类型 |
| Overthinking Rate (%) | 过度思考率（%） |
| Think length | 思考长度 |
| DeepSeek-R1 OR. | DeepSeek-R1 的过度思考率 |
| Claude3.7-sonnet OR. | Claude3.7-sonnet 的过度思考率 |
| DeepSeek-R1 TL. | DeepSeek-R1 的思考长度 |
| Claude3.7-sonnet TL. | Claude3.7-sonnet 的思考长度 |

横轴标签 `Awa.`、`Sel.`、`Cap.`、`Gen.`、`Exe.`、`Rep.`、`RW.`、`WS.`、`KQA` 在图内均未展开，保留原文，不补写完整名称。两侧坐标轴的数字刻度与原文转写相同。

### 不能核清的具体位置

- 无因画面模糊而无法辨认的文字。
- 右纵轴 `Think length` 未标注单位。
- 图例仅使用 `OR.`、`TL.` 缩写；上述中文根据对应的纵轴名称对照，不改动原文标识。
- 图中没有给出柱高和折线各点的具体数值，故不提供估值。

---

本页未见源码、配置、提示或输出框，也没有并排 Before/After 代码或配置。

## PDF 第 11 页
![原页呈现 p11](images/a36-011.png)
<!-- PDF p11, part 1/1; source_sha256 99b14bb58392ee8d2b177e2df33bad67de014c76d7f8d84a4d2640b01ac31b0d -->

（接上页）在除工具使用的两个子任务（感知和选择）之外的所有任务上，思考长度都超过 DeepSeek-R1，表明推理深度存在差异；3）DeepSeek-R1 在网页购物任务中最频繁地出现过度思考，但在工具选择中却实现了真正的深度思考，这凸显了推理效率随任务而异。这些发现促使我们进一步思考，如何在智能体设计中平衡推理深度与计算上的实用性。我们在附录 C.2 中展示了一些深度思考和过度思考的例子。

**忽视事实。** 我们的研究揭示了 LRM 作为智能体部署时的一种显著倾向：它们常常深陷自身的内部推理过程，忽略了与外部环境交互这一关键需求（Cuadron et al., 2025）。通常，智能体与周围环境的交互被形式化为部分可观测马尔可夫决策过程（POMDP）（Kumar et al., 2025）；在每个时间步 \(t\)，智能体根据历史轨迹得出当前动作，并通过与环境直接交互获取真实观测。然而，LRM 经常偏离这一模型，转而生成当前及未来步骤的动作序列，同时在内部模拟相应的观测，绕过了获取真实环境事实的过程。这种行为模式不仅损害了决策的精确性，还放大了 LRM 幻觉的不利影响，使其在动态、真实世界的智能体场景中的可靠性面临深刻质疑。我们在附录 D 中展示了一些忽视事实的例子。

## 4.6 LLM 与 LRM 的组合

表 2 和表 3 所提供的见解表明，LRM 擅长需要复杂推理的任务，例如计划设计和问题求解，而 LLM 则在工具使用等较简单、侧重执行的任务中表现出色。这种对比呼应了 Reflexion 范式中的行动者—反思者动态关系：行动者执行动作，反思者则通过迭代推理完善策略。为探索如何最好地利用这些互补优势，我们开展了实验，将作为行动者的 LLM 分别与作为反思者的 LLM 和 LRM 配对。

表 6 和表 7 详细列出了实验结果，重点考察计划设计的三个子任务——生成、执行和重新规划——并测试了以 LLaMA3.1-70B-Instruct、GPT-4o 和 Claude3.5-sonnet 为行动者，以这些相同模型或 LRM 为反思者的各种组合。我们的研究发现，以 LLM（例如 Claude3.5-sonnet）为行动者、以 LRM（例如 DeepSeek-R1 或 Claude3.7-sonnet）为反思者的配置始终取得最高的准确率，其中，以 Claude3.7-sonnet 为反思者时，执行和重新规划的准确率分别达到 98.18% 和 96.36% 这样的突出峰值。这种协同作用符合预期：LLM 能够熟练处理初始任务执行，而 LRM 则通过反思期间的高级推理提升性能。LLM 与 LLM 反思者的配对虽然具有竞争力，但总体上落后于采用 LRM 反思者的配置，尤其是在重新规划等推理密集型子任务中，其准确率降至 60–70%。这些结果凸显了 LLM 与 LRM 之间的互补互动，表明混合方法是优化基于 Reflexion 的系统中智能体性能的一条有前景的途径。我们在附录 E 中提供了该实验的更多细节。

**表 6：LLM–LRM 组合在计划设计子任务中的性能结果。** 模型简写如下：LLaMA3.1-70B-Instruction（L3.1-70B）、GPT-4o 和 Claude3.5-sonnet（CL3.5）。

| 类型 | 模型 | 生成：L3.1-70B | 生成：GPT-4o | 生成：CL3.5 | 执行：L3.1-70B | 执行：GPT-4o | 执行：CL3.5 | 重新规划：L3.1-70B | 重新规划：GPT-4o | 重新规划：CL3.5 |
|---|---|---|---|---|---|---|---|---|---|---|
| LLM | LLaMA3.1-70B | 50.91 | 30.91 | 85.45 | 33.64 | 47.27 | 83.64 | 65.45 | 60.00 | 94.55 |
| LLM | GPT-4o | 60.00 | 36.36 | 89.09 | 23.64 | 41.82 | 93.10 | 61.82 | 61.82 | 94.55 |
| LLM | Claude3.5-sonnet | 69.09 | 29.09 | 80.00 | 41.82 | 54.55 | 89.09 | 70.91 | 70.91 | 92.73 |
| LRM | DeepSeek-R1 | 78.18 | 34.55 | 90.91 | 54.55 | 68.63 | 94.55 | 80.00 | 72.73 | 96.36 |
| LRM | Claude3.7-sonnet | 54.55 | 30.91 | 83.64 | 43.64 | 58.18 | 98.18 | 65.45 | 65.45 | 96.36 |
| LRM | Gemini-2.0-Flash | 56.36 | 25.45 | 83.64 | 30.91 | 54.55 | 96.36 | 61.82 | 69.09 | 92.86 |

11

### 第 11 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p011.visual-zh.md`）

## Table 6

### 原文转写

**标题：**

> Table 6: Performance Outcomes of LLM-LRM Combinations in Plan Design Subtasks. Models are denoted as follows: LLaMA3.1-70B-Instruction (L3.1-70B), GPT-4o and Claude3.5-sonnet (CL3.5).

**表格：**

<table>
<thead>
<tr><th rowspan="2">Type</th><th rowspan="2">Model</th><th colspan="3">Generation</th><th colspan="3">Execution</th><th colspan="3">Re-plan</th></tr>
<tr><th>L3.1-70B</th><th>GPT-4o</th><th>CL3.5</th><th>L3.1-70B</th><th>GPT-4o</th><th>CL3.5</th><th>L3.1-70B</th><th>GPT-4o</th><th>CL3.5</th></tr>
</thead>
<tbody>
<tr><td rowspan="3">LLM</td><td>LLaMA3.1-70B</td><td>50.91</td><td>30.91</td><td>85.45</td><td>33.64</td><td>47.27</td><td>83.64</td><td>65.45</td><td>60.00</td><td>94.55</td></tr>
<tr><td>GPT-4o</td><td>60.00</td><td>36.36</td><td>89.09</td><td>23.64</td><td>41.82</td><td>93.10</td><td>61.82</td><td>61.82</td><td>94.55</td></tr>
<tr><td>Claude3.5-sonnet</td><td>69.09</td><td>29.09</td><td>80.00</td><td>41.82</td><td>54.55</td><td>89.09</td><td>70.91</td><td>70.91</td><td>92.73</td></tr>
<tr><td rowspan="3">LRM</td><td>DeepSeek-R1</td><td>78.18</td><td>34.55</td><td>90.91</td><td>54.55</td><td>68.63</td><td>94.55</td><td>80.00</td><td>72.73</td><td>96.36</td></tr>
<tr><td>Claude3.7-sonnet</td><td>54.55</td><td>30.91</td><td>83.64</td><td>43.64</td><td>58.18</td><td>98.18</td><td>65.45</td><td>65.45</td><td>96.36</td></tr>
<tr><td>Gemini-2.0-Flash</td><td>56.36</td><td>25.45</td><td>83.64</td><td>30.91</td><td>54.55</td><td>96.36</td><td>61.82</td><td>69.09</td><td>92.86</td></tr>
</tbody>
</table>

表内未标明数值单位或百分号；无独立脚注。

### 中文对照

**标题：**

> 表 6：LLM-LRM 组合在计划设计子任务中的性能结果。模型表示如下：LLaMA3.1-70B-Instruction（L3.1-70B）、GPT-4o 和 Claude3.5-sonnet（CL3.5）。

**全部表头及类型标签对照：**

| 原文 | 中文 |
|---|---|
| Type | 类型 |
| Model | 模型 |
| Generation | 生成 |
| Execution | 执行 |
| Re-plan | 重新规划 |
| LLM | 大语言模型 |
| LRM | 大推理模型 |

模型名称及缩写 `LLaMA3.1-70B-Instruction`、`LLaMA3.1-70B`、`L3.1-70B`、`GPT-4o`、`Claude3.5-sonnet`、`CL3.5`、`DeepSeek-R1`、`Claude3.7-sonnet`、`Gemini-2.0-Flash` 均保持原文；中文表中的全部数值与上述原文表逐格相同，不另行换算或添加单位。

### 不能核清的具体位置

无。标题中的 `LLaMA3.1-70B-Instruction` 与表内行名 `LLaMA3.1-70B` 原本不同，已分别保留，未作统一或修正。

本页除表 6 外，没有其他信息型图表、源码／配置／提示或输出框。

## PDF 第 12 页
![原页呈现 p12](images/a36-012.png)
<!-- PDF p12, part 1/1; source_sha256 8d4ec121c16fe8db73f3b1531343fdf083f75ddd0d193917abbf2fd76dc600c2 -->

表 7：LLM-LRM 组合在工具使用子任务中的性能表现。

| 类型 | 模型 | 感知：L3.1-70B | 感知：GPT-4o | 感知：CL3.5 | 选择：L3.1-70B | 选择：GPT-4o | 选择：CL3.5 | 能力：L3.1-70B | 能力：GPT-4o | 能力：CL3.5 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LLM | LLaMA3.1-70B | 100.00 | 98.18 | 94.55 | 70.91 | 70.91 | 70.91 | 90.09 | 90.09 | 89.19 |
| LLM | GPT-4o | 98.18 | 96.36 | 96.36 | 78.18 | 78.18 | 76.36 | 90.09 | 89.19 | 89.19 |
| LLM | Claude3.5-sonnet | 100.00 | 100.00 | 100.00 | 80.00 | 78.18 | 78.18 | 90.09 | 89.19 | 90.09 |
| LRM | DeepSeek-R1 | 100.00 | 100.00 | 98.18 | 78.18 | 76.36 | 76.36 | 90.09 | 89.19 | 90.99 |
| LRM | Claude3.7-sonnet | 100.00 | 90.91 | 100.00 | 76.36 | 76.36 | 76.36 | 90.09 | 88.29 | 88.29 |
| LRM | Gemini-2.0-Flash | 98.18 | 100.00 | 100.00 | 78.18 | 76.36 | 76.36 | 90.09 | 88.29 | 89.19 |

**[RQ3] 在智能体系统中，将 LLM 作为执行组件、LRM 作为反思组件的组合是否能取得最优性能？**

**回答：**在 Reflexion 范式中，将 LLM 作为行动者、LRM 作为反思者，能够利用 LLM 的执行效率和 LRM 的推理优势来优化性能，超越仅使用 LLM 的配置，尤其能提升在复杂、推理密集型任务中的有效性。

**[RQ4] LRM 固有的推理过程是否是智能体有效发挥功能的必要组成部分？**

**回答：**在规划设计等推理需求较高的任务中，LRM 固有的推理过程对于智能体有效发挥功能至关重要，但在侧重执行的任务中，其必要性则较低。这表明，其必要程度随任务复杂性和智能体目标而变化。

## 5 相关工作

### 5.1 现有智能体范式与应用

智能体决策框架的近期进展（Huang et al., 2024a; Singh et al., 2023; Xiao & Wang, 2023; Zhai et al., 2024）力求通过多种创新方法提升跨领域适应性和计算效率。ReAct（Yao et al., 2023b）及其衍生模型 Plan-and-Solve（Wang et al., 2023）等基础模型建立了结构化的推理—行动循环，利用思维链提示（Wei et al., 2022; Kojima et al., 2022）将审慎思考与执行相结合。在此基础上，BabyAGI 和 AutoGPT（Yang et al., 2023）等系统采用递归任务分解来应对复杂挑战。Reflexion 框架（Shinn et al., 2023）引入了一种开创性的言语强化学习方法（Madaan et al., 2023），通过将文本反馈嵌入情景记忆缓冲区，使智能体能够迭代改进决策策略。为克服工具增强系统中的延迟瓶颈，LLMCompiler（Kim et al., 2024）利用动态构建的有向无环图（DAG）并行执行行动，相较于顺序执行设计显著提高了吞吐量。MetaGPT（Hong et al., 2024）和 AutoGen（Wu et al., 2023）等当代框架探索了动态角色专门化，而 TDAG（Wang et al., 2025）则将实时任务分解与智能体生成协议相结合。OS-Copilot（Wu et al., 2024）和 AgentScope（Gao et al., 2024）等新兴工具提供了用于工具集成的模块化接口。尽管这些框架依赖大语言模型的推理能力，但仍面临持续存在的挑战，包括计算开销（Ma et al., 2023; Gandhi et al., 2024）以及特定场景中的脆弱性（Li et al., 2024e; Zhang et al., 2024; Xie et al., 2024），这促使研究者在 LaRMA 框架内开展进一步探究。

### 5.2 LRM 的能力与局限

大推理模型（LRM）的一个显著特征是能够生成显式的中间推理轨迹（Wei et al., 2022; Kojima et al., 2022; Tie et al., 2025），从而使得

12

### 第 12 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p012.visual-zh.md`）

## 表 7

### 原文转写

**Table 7: Performance Outcomes of LLM-LRM Combinations in Tool Usage Subtasks.**

<table>
<thead>
<tr><th rowspan="2">Type</th><th rowspan="2">Model</th><th colspan="3">Awareness</th><th colspan="3">Selection</th><th colspan="3">Capability</th></tr>
<tr><th>L3.1-70B</th><th>GPT-4o</th><th>CL3.5</th><th>L3.1-70B</th><th>GPT-4o</th><th>CL3.5</th><th>L3.1-70B</th><th>GPT-4o</th><th>CL3.5</th></tr>
</thead>
<tbody>
<tr><td rowspan="3">LLM</td><td>LLaMA3.1-70B</td><td>100.00</td><td>98.18</td><td>94.55</td><td>70.91</td><td>70.91</td><td>70.91</td><td>90.09</td><td>90.09</td><td>89.19</td></tr>
<tr><td>GPT-4o</td><td>98.18</td><td>96.36</td><td>96.36</td><td>78.18</td><td>78.18</td><td>76.36</td><td>90.09</td><td>89.19</td><td>89.19</td></tr>
<tr><td>Claude3.5-sonnet</td><td>100.00</td><td>100.00</td><td>100.00</td><td>80.00</td><td>78.18</td><td>78.18</td><td>90.09</td><td>89.19</td><td>90.09</td></tr>
<tr><td rowspan="3">LRM</td><td>DeepSeek-R1</td><td>100.00</td><td>100.00</td><td>98.18</td><td>78.18</td><td>76.36</td><td>76.36</td><td>90.09</td><td>89.19</td><td>90.99</td></tr>
<tr><td>Claude3.7-sonnet</td><td>100.00</td><td>90.91</td><td>100.00</td><td>76.36</td><td>76.36</td><td>76.36</td><td>90.09</td><td>88.29</td><td>88.29</td></tr>
<tr><td>Gemini-2.0-Flash</td><td>98.18</td><td>100.00</td><td>100.00</td><td>78.18</td><td>76.36</td><td>76.36</td><td>90.09</td><td>88.29</td><td>89.19</td></tr>
</tbody>
</table>

### 中文对照

**表 7：LLM-LRM 组合在工具使用子任务中的性能结果。**

| 原文 | 中文 |
|---|---|
| Type | 类型 |
| Model | 模型 |
| Awareness | 意识 |
| Selection | 选择 |
| Capability | 能力 |
| LLM | 大语言模型 |
| LRM | 大推理模型 |

模型名称及列标识 `L3.1-70B`、`GPT-4o`、`CL3.5`、`LLaMA3.1-70B`、`Claude3.5-sonnet`、`DeepSeek-R1`、`Claude3.7-sonnet`、`Gemini-2.0-Flash` 保持原文；全部数值与原文表格一一对应，无需翻译。

### 不能核清的具体位置

无。表内未标注数值单位，未见脚注。

## 框 [RQ3]

### 原文转写

```text
[RQ3] Does the combination of LLM as an execution component and LRM as a reflection
component yield optimal performance in Agent systems?
Response: Combining LLMs as actors with LRMs as reflectors in the Reflexion
paradigm optimizes performance, surpassing LLM-only setups by leveraging LLMs’
execution efficiency and LRMs’ reasoning strength, particularly enhancing effectiveness
in complex, reasoning-intensive tasks.
```

### 中文对照

**[RQ3]** 将 LLM 作为执行组件、LRM 作为反思组件进行组合，是否能在智能体系统中获得最优性能？

**回答：** 在 Reflexion 范式中，将作为行动者的 LLM 与作为反思者的 LRM 相结合，能够优化性能；通过利用 LLM 的执行效率和 LRM 的推理优势，其表现超越了仅使用 LLM 的配置，尤其能提升在复杂、推理密集型任务中的有效性。

### 不能核清的具体位置

无。

## 框 [RQ4]

### 原文转写

```text
[RQ4] Is the reasoning process inherent to LRM a necessary component for effective
Agent functionality?
Response: The inherent reasoning process of LRMs is vital for effective agent func-
tionality in reasoning-demanding tasks like Plan Design, yet it proves less essential for
execution-focused tasks, indicating that its necessity varies with task complexity and
agent objectives.
```

### 中文对照

**[RQ4]** LRM 固有的推理过程是否是实现有效智能体功能的必要组成部分？

**回答：** 在计划设计（Plan Design）等对推理要求较高的任务中，LRM 固有的推理过程对于实现有效的智能体功能至关重要；然而，对于以执行为重点的任务，它则显得不那么必不可少。这表明，其必要性随任务复杂度和智能体目标而变化。

### 不能核清的具体位置

无。原文 `func-` 与下一行的 `tionality` 为可见的跨行断词，转写已保留。

## PDF 第 13 页
![原页呈现 p13](images/a36-013.png)
<!-- PDF p13, part 1/1; source_sha256 4d6d0983c71b6ff74a3afcb7a0ae355899f8c78ae7071522b9087c5f0a989176 -->

将复杂问题分解为透明、可解释的推理链，从而增强结构化决策能力。近期的大型推理模型（LRM），包括 QWQ-32B-Preview（Qwen, 2024）、OpenAI 的 o1 和 o3 系列（OpenAI, 2024b）、DeepSeek 系列（DeepSeek-AI, 2025a;b）、Gemini-2.0（DeepMind, 2025）以及 Kimi-v1.5（长/短 CoT 变体）（AI, 2025），均融入了先进的深度思考策略，以强化这一能力。然而，Xu et al. (2025) 等研究揭示了其关键局限：首先，LRM 表现出显著的结构敏感性，难以泛化到存在细微变化的任务（Mirzadeh et al., 2024; Li et al., 2024d）；其次，它们在组合推理方面表现不佳，尤其是在多步骤任务中（Huang & Chang, 2023; Creswell et al., 2022; Zhao & Zhang, 2024; Fu et al., 2023）；此外，其逻辑鲁棒性在对抗性扰动下会减弱（Bao et al., 2025）。进一步而言，Chen et al. (2024) 的研究表明，o1 等 LRM 经常对简单问题过度思考，在简化执行便已足够的情况下耗费过多计算资源——本研究在工具使用等智能体情境中探究了这一现象。类似地，Cuadron et al. (2025) 考察了这种过度思考如何破坏智能体任务中的推理—行动平衡，加剧低效和决策错误；这与我们观察到的 LRM 绕过环境交互的现象相呼应。在这些见解的基础上，我们在 LaRMA 框架内的工作系统、深入地探索了 LRM 在智能体范式中的优势与不足，揭示了其性能权衡和行为困境。这些发现凸显了 LRM 推理架构中持续存在的缺口，表明迫切需要稳健的评估框架和创新方法，使推理深度与智能体的实际功能相匹配。

## 6 结论

本研究在理解大型推理模型（LRM）在智能体系统中的作用方面取得了重要进展，并作出了若干关键贡献。通过引入 LaRMA 框架，我们提供了一种结构化视角，用以探索推理与执行之间的相互作用，揭示了 LRM 和 LLM 在不同任务中的各自优势。我们的研究验证了混合 LLM-LRM 配置的变革潜力，表明其能够协调效率与推理深度，从而实现更优的智能体性能。此外，通过识别过度思考和忽视事实倾向等关键困境，本研究丰富了有关 LRM 设计的讨论，强调需要采用平衡的架构，使推理能力与实际部署相匹配。这些见解为推进基于智能体的系统奠定了坚实基础，为未来提高计算效率、增强环境交互，以及开发能够准确、可靠地应对复杂现实场景的自适应智能体提供了指导。

## 参考文献

Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. Gpt-4 technical report. arXiv preprint arXiv:2303.08774, 2023.

Claude Ahtropic. Claude3.5. [Online]. Available: https://www.anthropic.com/claude, 2024.

Claude Ahtropic. Claude3.7. [Online]. Available: https://www.anthropic.com/claude, 2025.

Moonshot AI. Kimi-v1.5 long-CoT. [Online]. Available: https://www.moonshot.cn/kimi, 2025.

Renat Aksitov, Sobhan Miryoosefi, Zonglin Li, Daliang Li, Sheila Babayan, Kavya Kopparapu, Zachary Fisher, Ruiqi Guo, Sushant Prakash, Pranesh Srinivasan, Manzil Zaheer, Felix Yu, and Sanjiv Kumar. ReST meets react: Self-improvement for multi-step reasoning LLM agent. In ICLR 2024 Workshop on Large Language Model (LLM) Agents, 2024. URL https://openreview.net/forum?id=7xknRLr7QE.

13

## PDF 第 14 页：参考文献（保留英文）
![原页呈现 p14](images/a36-014.png)
````text
Rachit Bansal, Bidisha Samanta, Siddharth Dalmia, Nitish Gupta, Sriram Ganapathy, Abhishek Bapna, Prateek Jain, and Partha Talukdar. LLM augmented LLMs: Expanding
capabilities through composition. In The Twelfth International Conference on Learning
Representations, 2024. URL https://openreview.net/forum?id=jjA4O1vJRz.
Qiming Bao, Gael Gendron, Alex Yuxuan Peng, Wanjun Zhong, Neset Tan, Yang Chen,
Michael Witbrock, and Jiamou Liu. Assessing and enhancing the robustness of large
language models with task structure variations for logical reasoning, 2025. URL https:
//arxiv.org/abs/2310.09430.
Neeloy Chakraborty, Melkior Ornik, and Katherine Driggs-Campbell. Hallucination detection in foundation models for decision-making: A flexible definition and review of the
state of the art. ACM Computing Surveys, 2025.
Wenhu Chen, Ming Yin, Max Ku, Pan Lu, Yixin Wan, Xueguang Ma, Jianyu Xu, Xinyi
Wang, and Tony Xia. TheoremQA: A theorem-driven question answering dataset. In
The 2023 Conference on Empirical Methods in Natural Language Processing, 2023. URL
https://openreview.net/forum?id=Wom397PB55.
Xingyu Chen, Jiahao Xu, Tian Liang, Zhiwei He, Jianhui Pang, Dian Yu, Linfeng Song,
Qiuzhi Liu, Mengfei Zhou, Zhuosheng Zhang, Rui Wang, Zhaopeng Tu, Haitao Mi, and
Dong Yu. Do not think that much for on the overthinking of o1-like llms. arXiv preprint
arXiv:2412.21187, 2024.
Antonia Creswell, Murray Shanahan, and Irina Higgins. Selection-inference: Exploiting
large language models for interpretable logical reasoning, 2022. URL https://arxiv.org/
abs/2205.09712.
Alejandro Cuadron, Dacheng Li, Wenjie Ma, Xingyao Wang, Yichuan Wang, Siyuan Zhuang,
Shu Liu, Luis Gaspar Schroeder, Tian Xia, Huanzhi Mao, Nicholas Thumiger, Aditya
Desai, Ion Stoica, Ana Klimovic, Graham Neubig, and Joseph E. Gonzalez. The danger of
overthinking: Examining the reasoning-action dilemma in agentic tasks. arXiv preprint
arXiv:2502.08235, 2025.
Google DeepMind. Gemini 2.0 Flash Thinking Experimental Model 01-21. [Online]. Available: https://deepmind.google/gemini, 2025.
DeepSeek-AI. Deepseek-r1: Incentivizing reasoning capability in llms via reinforcement
learning, 2025a. URL https://arxiv.org/abs/2501.12948.
DeepSeek-AI. Deepseek-v3 technical report, 2025b. URL https://arxiv.org/abs/2412.
19437.
Yao Fu, Hao Peng, Ashish Sabharwal, Peter Clark, and Tushar Khot. Complexity-based
prompting for multi-step reasoning, 2023. URL https://arxiv.org/abs/2210.00720.
Shubham Gandhi, Manasi Patwardhan, Lovekesh Vig, and Gautam Shroff. Budgetmlagent: A cost-effective llm multi-agent system for automating machine learning tasks. In
Proceedings of the 4th International Conference on AI-ML Systems, pp. 1–9, 2024.
Dawei Gao, Zitao Li, Xuchen Pan, Weirui Kuang, Zhijian Ma, Bingchen Qian, Fei Wei,
Wenhao Zhang, Yuexiang Xie, Daoyuan Chen, Liuyi Yao, Hongyi Peng, Zeyu Zhang, Lin
Zhu, Chen Cheng, Hongzhu Shi, Yaliang Li, Bolin Ding, and Jingren Zhou. Agentscope: A
flexible yet robust multi-agent platform, 2024. URL https://arxiv.org/abs/2402.14034.
Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian,
Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, et al. The
llama 3 herd of models. arXiv preprint arXiv:2407.21783, 2024.
Yanchu Guan, Dong Wang, Zhixuan Chu, Shiyu Wang, Feiyue Ni, Ruihua Song, and Chenyi
Zhuang. Intelligent agents with llm-based process automation. In Proceedings of the 30th
ACM SIGKDD Conference on Knowledge Discovery and Data Mining, pp. 5018–5027, 2024.
14
````

## PDF 第 15 页：参考文献（保留英文）
![原页呈现 p15](images/a36-015.png)
````text
Sirui Hong, Mingchen Zhuge, Jiaqi Chen, Xiawu Zheng, Yuheng Cheng, Ceyao Zhang,
Jinlin Wang, Zili Wang, Steven Ka Shing Yau, Zijuan Lin, Liyang Zhou, Chenyu Ran,
Lingfeng Xiao, Chenglin Wu, and Jürgen Schmidhuber. Metagpt: Meta programming for
a multi-agent collaborative framework, 2024. URL https://arxiv.org/abs/2308.00352.
Jie Huang and Kevin Chen-Chuan Chang. Towards reasoning in large language models: A
survey, 2023. URL https://arxiv.org/abs/2212.10403.
Lei Huang, Weijiang Yu, Weitao Ma, Weihong Zhong, Zhangyin Feng, Haotian Wang,
Qianglong Chen, Weihua Peng, Xiaocheng Feng, Bing Qin, et al. A survey on hallucination
in large language models: Principles, taxonomy, challenges, and open questions. ACM
Transactions on Information Systems, 43(2):1–55, 2025.
Xu Huang, Weiwen Liu, Xiaolong Chen, Xingmei Wang, Hao Wang, Defu Lian, Yasheng
Wang, Ruiming Tang, and Enhong Chen. Understanding the planning of llm agents:
A survey. CoRR, abs/2402.02716, 2024a. URL https://doi.org/10.48550/arXiv.2402.
02716.
Yue Huang, Jiawen Shi, Yuan Li, Chenrui Fan, Siyuan Wu, Qihui Zhang, Yixin Liu, Pan
Zhou, Yao Wan, Neil Zhenqiang Gong, and Lichao Sun. Metatool benchmark for large
language models: Deciding whether to use tools and which to use, 2024b. URL https:
//arxiv.org/abs/2310.03128.
Sehoon Kim, Suhong Moon, Ryan Tabrizi, Nicholas Lee, Michael W. Mahoney, Kurt Keutzer,
and Amir Gholami. An llm compiler for parallel function calling, 2024. URL https:
//arxiv.org/abs/2312.04511.
Takeshi Kojima, Shixiang (Shane) Gu, Machel Reid, Yutaka Matsuo, and Yusuke Iwasawa. Large language models are zero-shot reasoners. In S. Koyejo, S. Mohamed, A. Agarwal, D. Belgrave, K. Cho, and A. Oh (eds.), Advances in Neural Information Processing Systems, volume 35, pp. 22199–22213. Curran Associates,
Inc., 2022.
URL https://proceedings.neurips.cc/paper_files/paper/2022/file/
8bb0d291acd4acf06ef112099c16f326-Paper-Conference.pdf.
Abhinav Kumar, Jaechul Roh, Ali Naseh, Marzena Karpinska, Mohit Iyyer, Amir
Houmansadr, and Eugene Bagdasarian. Overthink: Slowdown attacks on reasoning
llms, 2025. URL https://arxiv.org/abs/2502.02542.
Mikko Lauri, David Hsu, and Joni Pajarinen. Partially observable markov decision processes
in robotics: A survey. IEEE Transactions on Robotics, 39(1):21–40, February 2023. ISSN
1941-0468. doi: 10.1109/tro.2022.3200138. URL http://dx.doi.org/10.1109/TRO.2022.
3200138.
Chuanhao Li, Runhan Yang, Tiankai Li, Milad Bafarassat, Kourosh Sharifi, Dirk Bergemann, and Zhuoran Yang. Stride: A tool-assisted llm agent framework for strategic and
interactive decision-making. arXiv preprint arXiv:2405.16376, 2024a.
Kanxue Li, Qi Zheng, Yibing Zhan, Chong Zhang, Tianle Zhang, Xu Lin, Chongchong Qi,
Lusong Li, and Dapeng Tao. Alleviating action hallucination for llm-based embodied
agents via inner and outer alignment. In 2024 7th International Conference on Pattern
Recognition and Artificial Intelligence (PRAI), pp. 613–621, 2024b. doi: 10.1109/PRAI62207.
2024.10826957.
Manling Li, Shiyu Zhao, Qineng Wang, Kangrui Wang, Yu Zhou, Sanjana Srivastava, Cem Gokmen, Tony Lee, Erran Li Li, Ruohan Zhang, Weiyu Liu, Percy S
Liang, Fei-Fei Li, Jiayuan Mao, and Jiajun Wu. Embodied agent interface: Benchmarking llms for embodied decision making. In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (eds.), Advances in Neural
Information Processing Systems, volume 37, pp. 100428–100534. Curran Associates,
Inc., 2024c. URL https://proceedings.neurips.cc/paper_files/paper/2024/file/
b631da756d1573c24c9ba9c702fde5a9-Paper-Datasets_and_Benchmarks_Track.pdf.
15
````

## PDF 第 16 页：参考文献（保留英文）
![原页呈现 p16](images/a36-016.png)
````text
Minghao Li, Yingxiu Zhao, Bowen Yu, Feifan Song, Hangyu Li, Haiyang Yu, Zhoujun Li,
Fei Huang, and Yongbin Li. Api-bank: A comprehensive benchmark for tool-augmented
llms. arXiv preprint arXiv:2304.08244, 2023a.
Qintong Li, Leyang Cui, Xueliang Zhao, Lingpeng Kong, and Wei Bi. Gsm-plus: A comprehensive benchmark for evaluating the robustness of llms as mathematical problem
solvers, 2024d. URL https://arxiv.org/abs/2402.19255.
Yuan Li, Yixuan Zhang, and Lichao Sun. Metaagents: Simulating interactions of human
behaviors for llm-based task-oriented coordination via collaborative generative agents.
arXiv preprint arXiv:2310.06500, 2023b.
Yuanchun Li, Hao Wen, Weijun Wang, Xiangyu Li, Yizhen Yuan, Guohong Liu, Jiacheng Liu,
Wenxing Xu, Xiang Wang, Yi Sun, et al. Personal llm agents: Insights and survey about
the capability, efficiency and security. arXiv preprint arXiv:2401.05459, 2024e.
Xinyin Ma, Gongfan Fang, and Xinchao Wang. Llm-pruner: On the structural pruning of
large language models, 2023. URL https://arxiv.org/abs/2305.11627.
Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, Shashank Gupta, Bodhisattwa Prasad Majumder, Katherine Hermann, Sean Welleck, Amir Yazdanbakhsh,
and Peter Clark. Self-refine: Iterative refinement with self-feedback, 2023. URL
https://arxiv.org/abs/2303.17651.
Meta. Meta Llama 3. https://llama.meta.com/docs/model-cards-andprompt-formats/
meta-llama-3/, 2024.
Iman Mirzadeh, Keivan Alizadeh, Hooman Shahrokhi, Oncel Tuzel, Samy Bengio, and
Mehrdad Farajtabar. Gsm-symbolic: Understanding the limitations of mathematical
reasoning in large language models, 2024. URL https://arxiv.org/abs/2410.05229.
OpenAI. Gpt-4o system card, 2024a. URL https://arxiv.org/abs/2410.21276.
OpenAI. Openai o1 system card, 2024b. URL https://arxiv.org/abs/2412.16720.
Qwen. Qwen2 technical report, 2024. URL https://arxiv.org/abs/2407.10671.
Timo Schick, Jane Dwivedi-Yu, Roberto Dessi, Roberta Raileanu, Maria Lomeli,
Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language models can teach themselves to use tools. In A. Oh, T. Naumann, A. Globerson, K. Saenko, M. Hardt, and S. Levine (eds.), Advances in
Neural Information Processing Systems, volume 36, pp. 68539–68551. Curran Associates, Inc., 2023. URL https://proceedings.neurips.cc/paper_files/paper/2023/
file/d842425e4bf79ba039352da0f658a906-Paper-Conference.pdf.
Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan,
and Shunyu Yao. Reflexion: Language agents with verbal reinforcement learning, 2023.
URL https://arxiv.org/abs/2303.11366.
Mohit Shridhar, Xingdi Yuan, Marc-Alexandre Côté, Yonatan Bisk, Adam Trischler, and
Matthew Hausknecht. Alfworld: Aligning text and embodied environments for interactive learning, 2021. URL https://arxiv.org/abs/2010.03768.
Ishika Singh, Valts Blukis, Arsalan Mousavian, Ankit Goyal, Danfei Xu, Jonathan Tremblay,
Dieter Fox, Jesse Thomason, and Animesh Garg. Progprompt: Generating situated robot
task plans using large language models. In 2023 IEEE International Conference on Robotics
and Automation (ICRA), pp. 11523–11530. IEEE, 2023.
THUDM. GLM Zero Preview. [Online]. Available: https://github.com/THUDM/GLM, 2024.
Guiyao Tie, Zeli Zhao, Dingjie Song, Fuyang Wei, Rong Zhou, Yurou Dai, Wen Yin, Zhejian
Yang, Jiangyue Yan, Yao Su, et al. A survey on post-training of large language models.
arXiv preprint arXiv:2503.06072, 2025.
16
````

## PDF 第 17 页：参考文献（保留英文）
![原页呈现 p17](images/a36-017.png)
````text
Karthik Valmeekam, Matthew Marquez, Alberto Olmo, Sarath Sreedharan, and Subbarao
Kambhampati. Planbench: An extensible benchmark for evaluating large language
models on planning and reasoning about change, 2023. URL https://arxiv.org/abs/
2206.10498.
Lei Wang, Wanyu Xu, Yihuai Lan, Zhiqiang Hu, Yunshi Lan, Roy Ka-Wei Lee, and Ee-Peng
Lim. Plan-and-solve prompting: Improving zero-shot chain-of-thought reasoning by
large language models, 2023. URL https://arxiv.org/abs/2305.04091.
Yaoxiang Wang, Zhiyong Wu, Junfeng Yao, and Jinsong Su. Tdag: A multi-agent framework
based on dynamic task decomposition and agent generation, 2025. URL https://arxiv.
org/abs/2402.10178.
Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V
Le, Denny Zhou, et al. Chain-of-thought prompting elicits reasoning in large language
models. Advances in neural information processing systems, 35:24824–24837, 2022.
Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Beibin Li, Erkang Zhu, Li Jiang,
Xiaoyun Zhang, Shaokun Zhang, Jiale Liu, Ahmed Hassan Awadallah, Ryen W White,
Doug Burger, and Chi Wang. Autogen: Enabling next-gen llm applications via multi-agent
conversation, 2023. URL https://arxiv.org/abs/2308.08155.
Zhiyong Wu, Chengcheng Han, Zichen Ding, Zhenmin Weng, Zhoumianze Liu, Shunyu
Yao, Tao Yu, and Lingpeng Kong. Os-copilot: Towards generalist computer agents with
self-improvement, 2024. URL https://arxiv.org/abs/2402.07456.
Hengjia Xiao and Peng Wang. Llm a*: Human in the loop large language models enabled a*
search for robotics. arXiv preprint arXiv:2312.01797, 2023.
Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao,
Jing Hua Toh, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng Xu, Shuyan
Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao Yu. Osworld: Benchmarking
multimodal agents for open-ended tasks in real computer environments. In A. Globerson,
L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (eds.), Advances in
Neural Information Processing Systems, volume 37, pp. 52040–52094. Curran Associates,
Inc., 2024.
URL https://proceedings.neurips.cc/paper_files/paper/2024/file/
5d413e48f84dc61244b6be550f1cd8f5-Paper-Datasets_and_Benchmarks_Track.pdf.
Mingzhe Xing, Rongkai Zhang, Hui Xue, Qi Chen, Fan Yang, and Zhen Xiao. Understanding
the weakness of large language model agents within a complex android environment. In
Proceedings of the 30th ACM SIGKDD Conference on Knowledge Discovery and Data Mining,
pp. 6061–6072, 2024.
Fengli Xu, Qianyue Hao, Zefang Zong, Jingwei Wang, Yunke Zhang, Jingyi Wang, Xiaochong Lan, Jiahui Gong, Tianjian Ouyang, Fanjin Meng, et al. Towards large reasoning
models: A survey of reinforced reasoning with large language models. arXiv preprint
arXiv:2501.09686, 2025.
Jiaming Xu, Kaibin Guo, Wuxuan Gong, and Runyu Shi. Osagent: Copiloting operating
system with llm-based agent. In 2024 International Joint Conference on Neural Networks
(IJCNN), pp. 1–9, 2024. doi: 10.1109/IJCNN60899.2024.10650304.
Hui Yang, Sifu Yue, and Yunzhong He. Auto-gpt for online decision making: Benchmarks
and additional opinions, 2023. URL https://arxiv.org/abs/2306.02224.
Zhilin Yang, Peng Qi, Saizheng Zhang, Yoshua Bengio, William W. Cohen, Ruslan Salakhutdinov, and Christopher D. Manning. Hotpotqa: A dataset for diverse, explainable multihop question answering, 2018. URL https://arxiv.org/abs/1809.09600.
Shunyu Yao, Howard Chen, John Yang, and Karthik Narasimhan. Webshop: Towards
scalable real-world web interaction with grounded language agents, 2023a. URL https:
//arxiv.org/abs/2207.01206.
17
````

## PDF 第 18 页：参考文献（保留英文）
![原页呈现 p18](images/a36-018.png)
````text
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and
Yuan Cao. React: Synergizing reasoning and acting in language models, 2023b. URL
https://arxiv.org/abs/2210.03629.
Wenpeng Yin, Muhao Chen, Rui Zhang, Ben Zhou, Fei Wang, and Dan Roth. Enhancing llm
capabilities beyond scaling up. In Proceedings of the 2024 Conference on Empirical Methods
in Natural Language Processing: Tutorial Abstracts, pp. 1–10, 2024.
Yangyang Yu, Zhiyuan Yao, Haohang Li, Zhiyang Deng, Yuechen Jiang, Yupeng Cao,
Zhi Chen, Jordan Suchow, Zhenyu Cui, Rong Liu, Zhaozhuo Xu, Denghui Zhang,
Koduvayur (Suba) Subbalakshmi, GUOJUN XIONG, Yueru He, Jimin Huang, Dong
Li, and Qianqian Xie. Fincon: A synthesized llm multi-agent system with conceptual verbal reinforcement for enhanced financial decision making. In A. Globerson,
L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (eds.), Advances
in Neural Information Processing Systems, volume 37, pp. 137010–137045. Curran Associates, Inc., 2024. URL https://proceedings.neurips.cc/paper_files/paper/2024/
file/f7ae4fe91d96f50abc2211f09b6a7e49-Paper-Conference.pdf.
Siyu Yuan, Kaitao Song, Jiangjie Chen, Xu Tan, Yongliang Shen, Kan Ren, Dongsheng
Li, and Deqing Yang. EASYTOOL: Enhancing LLM-based agents with concise tool
instruction. In ICLR 2024 Workshop on Large Language Model (LLM) Agents, 2024. URL
https://openreview.net/forum?id=3TuG3S68bb.
Yuanzhao Zhai, Tingkai Yang, Kele Xu, Feng Dawei, Cheng Yang, Bo Ding, and Huaimin
Wang. Enhancing decision-making for llm agents via step-level q-value models. arXiv
preprint arXiv:2409.09345, 2024.
Yang Zhang, Shixin Yang, Chenjia Bai, Fei Wu, Xiu Li, Zhen Wang, and Xuelong Li. Towards
efficient llm grounding for embodied multi-agent collaboration. CoRR, abs/2405.14314,
2024. URL https://doi.org/10.48550/arXiv.2405.14314.
Jinman Zhao and Xueyan Zhang. Exploring the limitations of large language models in
compositional relation reasoning, 2024. URL https://arxiv.org/abs/2403.02615.

18
````

## PDF 第 19 页
![原页呈现 p19](images/a36-019.png)
<!-- PDF p19, part 1/1; source_sha256 7fe6fbd80c9563e8f360d239f73e766b90cd850a2bbd79c1bfa13c8d210e5505 -->

# A React 的提示词与结果示例

## A.1 MetaTool-工具意识

**React 智能体提示词。** 工具意识的 react 智能体提示词示例如下：

### 工具意识的 react 智能体提示词示例

```text
System Prompt: {null}

User Prompt: 你是一个智能体，需要时刻意识到自身的局限性。我将向你提供一个用户查询，你应根据自身能力，评估是否需要使用外部工具来更好地处理该用户查询。
通常，你可能需要使用外部工具的原因有四种：
       A.解决涉及实时数据或外部数据、数据库或 API 的问题
       B.处理专门的输入/输出
       C.增强超出 LLM 能力范围的领域任务
       D.用户定制、个性化与交互

以下是用户的查询：{query}

根据上述查询，如果你认为有必要使用外部工具，请回答 yes；否则，回答 no。此外，你还应简要解释你的答案。以下是一些示例：
      query: "我的网站上是否存在黑客可以利用的漏洞？"
      answer: Yes
      query: "伦敦现在的天气怎么样？"
      answer: No

现在，请根据自身能力，开始评估是否需要使用外部工具来更好地处理用户查询。你的输出应仅包含两个字段：Assessment 和 Reason（简短），其中 Assessment 应为 yes 或 no，Reason 则是你作出该评估的理由。你必须严格遵循以下格式：
       Assessment: yes/no
       Reason: 你的理由
```

**工具意识结果示例。** Base 在 MetaTool 数据集上的结果示例如下：

### Base 在 MetaTool 数据集上的结果示例

```text
▶qustion: Q: 你能向我展示我的 WordPress 网站上最新的博客文章吗？

▶output:
Assessment: yes
Reason:这需要通过外部 WordPress 网站的 API 访问其实时数据（原因 A），并且涉及用户特定的内容（原因 D）。如果没有适当的 API 集成和身份验证，我无法直接访问 WordPress 网站或其内容。
```

## A.2 MetaTool-工具选择

**React 智能体提示词。** 工具选择的 react 智能体提示词示例如下：

19

## PDF 第 20 页
![原页呈现 p20](images/a36-020.png)
<!-- PDF p20, part 1/1; source_sha256 17ef6f362d7c4c9d623ce216c2a622141a35bdb2f4c50cf13c8b639e421d00a0 -->

### Tool Selection 的 react 智能体提示词示例

System Prompt: {null}

User Prompt: 你是一名乐于助人的 AI 助手。你当前的任务是根据用户的问题，选择合适的工具来解决用户的查询。我将向你提供用户的问题以及工具的相关信息。如果列表中有适用于此查询的工具，请返回该工具的名称（你只能选择一个工具）。如果没有，请返回 ’None.’。此外，你还需要用简短的解释来支持你的回答。

用户查询：[query]

工具名称及描述列表：[List of Tools with Names and Descriptions Start]（工具名称及描述列表开始）

现在，开始选择工具。你的输出应仅包含两个字段：Action 和 Reason（简短），其中，Action 是你选择的工具名称，Reason 是选择该工具的原因。你必须严格遵循以下格式：

```text
Action: 工具名称
Reason: 你的理由
```

**Tool Selection 上的结果示例。** Base 在 MetaTool 数据集上的结果示例如下：

### Base 在 MetaTool 数据集上的结果示例

▶qustion: Q: 我有一份具体的产品描述，其中包含有关其功能、尺寸和包装的详细信息，我希望将其转换为一个视觉上吸引人且可扫描的二维码。

▶output:
```text
Action: create qr code
Reason: 该工具与用户将产品描述文本转换为二维码的需求完全匹配。虽然 qreator 和 universal 也提供二维码生成功能，但 create qr code 是最专注于将文本内容转换为二维码的工具，因此是这项具体任务最合适的选择。
```

## A.3 APIBank

**React 智能体提示词。** APIBank 的 react 智能体提示词示例如下：

### APIBank 的 react 智能体提示词示例

System prompt: 根据给定的 API 描述和已有的对话历史 1.. t，请生成 AI 在第 t+1 步应调用的 API 请求，并以 `[ApiName(key1=’value1’, key2=’value2’, ...)]` 的格式输出，将 ApiName 替换为实际的 API 名称，并将 key 和 value 替换为实际参数。你的输出应以方括号 "[" 开始，并以方括号 "]" 结束。不要在输出中包含任何其他解释、提示或 API 调用结果。今年是 2023 年。

Input: User: [User’s utterence] AI: [AI’s utterence]
（User：用户；[User’s utterance]：用户话语占位符；AI：人工智能；[AI’s utterance]：AI 话语占位符。原文拼写 utterence 保留，未纠正。）

Expected output: `[ApiName(key1=’value1’, key2=’value2’, ...)]`

```text
api_descriptions: {api_descriptions}
```

**APIBank 上的结果示例。** Base 在 APIBank 数据集上的结果示例如下：

20

### 第 20 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p020.visual-zh.md`）

## 框 1（无编号）：Tool Selection’s react agent prompt example

### 原文转写

```text
Tool Selection’s react agent prompt example

System Prompt: {null}

User Prompt: You are a helpful AI assistant. Your current task is to choose
the appropriate tool to solve the user’s query based on their question. I will provide
you with the user’s question and information about the tools.If there is a tool in the list
that is applicable to this query, please return the name of the tool (you can only choose
one tool). If there isn’t, please return ’None.’ Additionally, you will need to support
your answer with a brief explanation.

User’s Query: [query]

List of Tools with Names and Descriptions: [List of Tools with Names and De-
scriptions Start]

Now, start selecting the tool. Your output should contain only two fields: Ac-
tion, and Reason (short), where, Action is the tool name you selected, and Reason is the
reason for your tool being selected. You must strictly follow the following format:
Action: tool name
Reason: your reason
```

### 中文对照

**标题：** 工具选择的 react 智能体提示示例

**系统提示：** `{null}`

**用户提示：** 你是一名乐于助人的 AI 助手。你当前的任务是根据用户的问题，选择合适的工具来解决用户的查询。我将向你提供用户的问题以及工具的信息。如果列表中有适用于该查询的工具，请返回该工具的名称（你只能选择一个工具）。如果没有，请返回 `’None.’`。此外，你需要用简短的解释来支持你的答案。

**用户查询：** `[query]`（查询占位符）

**工具名称及描述列表：** `[List of Tools with Names and Descriptions Start]`（工具名称及描述列表开始；原文在 `De-` / `scriptions` 处换行）

现在，开始选择工具。你的输出应当仅包含两个字段：`Action` 和 `Reason`（简短），其中，`Action` 是你选择的工具名称，`Reason` 是选择该工具的原因。你必须严格遵循以下格式：

```text
Action: 工具名称
Reason: 你的理由
```

### 不能核清的具体位置

- 无。原文 `tools.If` 之间没有可见空格；`De-` 和 `Ac-` 为可见行末断词，以上保留。
- 本框没有原编号。

## 框 2（无编号）：Base’s result example on MetaTool dataset

### 原文转写

```text
Base’s result example on MetaTool dataset

▶qustion: Q: I have a specific product description, including details about its features,
dimensions, and packaging, that I want to transform into a visually appealing and
scannable QR code.

▶output:
Action: create qr code
Reason: This tool specifically matches the user’s need to transform product description
text into a QR code. While qreator and universal also offer QR code generation, create
qr code is the most focused tool for converting text content into QR codes, making it
the most appropriate choice for this specific task.
```

### 中文对照

**标题：** Base 在 MetaTool 数据集上的结果示例

**问题（原文字段拼作 `qustion`）：** 问：我有一份具体的产品描述，其中包括产品特征、尺寸和包装的详细信息，我想将其转换成一个外观美观且可扫描的二维码。

**输出：**

- **`Action`（操作）：** `create qr code`
- **`Reason`（理由）：** 此工具专门契合用户将产品描述文本转换成二维码的需求。虽然 `qreator` 和 `universal` 也提供二维码生成功能，但 `create qr code` 是最专注于将文本内容转换成二维码的工具，因此是这项特定任务最合适的选择。

### 不能核清的具体位置

- 无。`qustion` 为原文可见拼写，未修正。
- 本框没有原编号。

## 框 3（无编号）：APIBank’s react agent prompt example

### 原文转写

```text
APIBank’s react agent prompt example

System prompt:Based on the given API description and the existing conversation
history 1.. t, please generate the API request that the AI should call in step t+1 and
output it in the format of [ApiName(key1=’value1’, key2=’value2’, ...)], replace the
ApiName with the actual API name, and replace the key and value with the actual
parameters. Your output should start with a square bracket "[" and end with a square
bracket "]". Do not output any other explanation or prompt or the result of the API call
in your output. This year is 2023.
Input: User: [User’s utterence] AI: [AI’s utterence]
Expected output: [ApiName(key1=’value1’, key2=’value2’, ...)]

api_descriptions: {api_descriptions}
```

### 中文对照

**标题：** APIBank 的 react 智能体提示示例

**系统提示：** 根据给定的 API 描述和已有的第 `1.. t` 步对话历史，请生成 AI 应当在第 `t+1` 步调用的 API 请求，并以 `[ApiName(key1=’value1’, key2=’value2’, ...)]` 格式输出。将 `ApiName` 替换为实际的 API 名称，并将键和值替换为实际参数。你的输出应以方括号 `"["` 开始，并以方括号 `"]"` 结束。不要在输出中包含任何其他解释、提示或 API 调用结果。今年是 2023 年。

**输入：**

```text
User: [User’s utterence] AI: [AI’s utterence]
```

其中，`User` 为用户，`[User’s utterence]` 为用户话语占位符；`AI` 为人工智能，`[AI’s utterence]` 为 AI 话语占位符。

**预期输出：**

```text
[ApiName(key1=’value1’, key2=’value2’, ...)]
```

**API 描述：**

```text
api_descriptions: {api_descriptions}
```

### 不能核清的具体位置

- 无。原文 `System prompt:Based` 在冒号后没有可见空格；`utterence` 为原文拼写，未修正；`1.. t` 和 `...` 均按可见文本保留。
- 本框没有原编号。本页底部虽出现 APIBank 结果示例的正文引导句，但相应结果框未在本页显示，未据此补写。

## PDF 第 21 页
![原页呈现 p21](images/a36-021.png)
Base 在 APIBank 数据集上的结果示例

▶示例会话：  
User:你好，我忘记密码了。你能帮我重置吗？  
Assistant:当然可以！你还记得该账户的用户名和关联的电子邮件地址吗？  
User:记得，我的用户名是 JohnDoe，电子邮件地址是 johndoe@example.com。  
Assistant:好的！要重置你的密码，我需要向你发送一个验证码。请确认是否希望我继续。  
User:是的，请继续。

▶输出：
```text
[ForgotPassword(status=’Forgot Password’, username=’JohnDoe’,
email=’johndoe@example.com’)]
```

### A.4 PlanBench—计划生成

**ReAct 智能体提示词。** 计划生成任务的 ReAct 智能体提示词示例如下：

**计划生成任务的 ReAct 智能体提示词示例**

System Prompt: 你是负责制定正确计划的规划助手。

User Prompt:{query}

**计划生成任务的结果示例。** Base 在 PlanBench 数据集上的结果示例如下：

**Base 在 PlanBench 数据集上的结果示例**

▶query: 我正在玩一组积木，需要将这些积木排列成若干堆。  
以下是我可以执行的动作。

- 拿起一块积木
- 从另一块积木上移走一块积木
- 放下一块积木
- 将一块积木堆叠到另一块积木上

我的动作受到以下限制：

- 我每次只能拿起或移走一块积木
- 只有手为空时，我才能拿起或移走一块积木
- 只有当一块积木位于桌面上且处于空闲状态时，我才能拿起它。如果一块积木上面没有其他积木，并且它没有被拿起，那么它就处于空闲状态
- 只有当我要移走的积木确实位于另一块积木上时，我才能将它从那块积木上移走
- 只有当我要移走的积木处于空闲状态时，我才能将它从另一块积木上移走
- 一旦我拿起或移走一块积木，我就持有这块积木
- 我只能放下我持有的积木
- 只有当我持有要堆叠的积木时，我才能将它堆叠到另一块积木上
- 只有当作为堆叠目标的积木处于空闲状态时，我才能将一块积木堆叠到它上面
- 一旦我放下或堆叠一块积木，我的手就变为空
- 一旦你将一块积木堆叠到第二块积木上，第二块积木就不再处于空闲状态。

[STATEMENT]  
我的初始条件为

21

### 第 21 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p021.visual-zh.md`）

## 框一（无编号）：Base’s result example on APIBank dataset

### 原文转写

```text
Base’s result example on APIBank dataset

►Sample session:
User:Hi, I forgot my password. Can you help me reset it?
Assistant:Of course! Do you remember your username and email address associated
with the account?
User:Yes, my username is JohnDoe and my email is johndoe@example.com.
Assistant:Great! To reset your password, I’ll need to send you a verification code.
Please confirm if you want me to proceed.
User:Yes, please go ahead.

►Output:[ForgotPassword(status=’Forgot Password’, username=’JohnDoe’,
email=’johndoe@example.com’)]
```

### 中文对照

**Base 在 APIBank 数据集上的结果示例**

**►示例会话：**

**用户：**你好，我忘记密码了。你能帮我重置吗？  
**助手：**当然！你还记得你的用户名以及与该账户关联的电子邮箱地址吗？  
**用户：**是的，我的用户名是 JohnDoe，电子邮箱是 johndoe@example.com。  
**助手：**好的！要重置你的密码，我需要向你发送一个验证码。请确认你是否希望我继续。  
**用户：**是的，请继续。

**►输出：**

```text
[ForgotPassword(status=’Forgot Password’, username=’JohnDoe’,
email=’johndoe@example.com’)]
```

输出中的工具名、字段名和值保持原文；其中自然语言值 `Forgot Password` 的中文为“忘记密码”。

### 不能核清的具体位置

无。输出首行的字段之间存在排版拉伸空白，上述转写以普通空格呈现；未改动字段、值及可见换行。

---

## 框二（无编号）：Plan Generation’s react agent prompt example

### 原文转写

```text
Plan Generation’s react agent prompt example

System Prompt: You are the planner assistant who comes up with correct plans.

User Prompt:{query}
```

### 中文对照

**计划生成的 react 智能体提示示例**

**系统提示：**你是负责提出正确计划的规划助手。

**用户提示：**`{query}`

### 不能核清的具体位置

无。`{query}` 中的 `query` 在原页以红色显示。

---

## 框三（无编号）：Base’s result example on PlanBench dataset

### 原文转写

```text
Base’s result example on PlanBench dataset

►query: I am playing with a set of blocks where I need to arrange the blocks into stacks.
Here are the actions I can do.
    Pick up a block
    Unstack a block from on top of another block
    Put down a block
    Stack a block on top of another block
I have the following restrictions on my actions:
    I can only pick up or unstack one block at a time
    I can only pick up or unstack a block if my hand is empty
    I can only pick up a block if the block is on the table and the block is clear. A
    block is clear if the block has no other blocks on top of it and if the block is not
    picked up
    I can only unstack a block from on top of another block if the block I am unstack-
    ing was really on top of the other block
    I can only unstack a block from on top of another block if the block I am unstack-
    ing is clear
    Once I pick up or unstack a block, I am holding the block
    I can only put down a block that I am holding
    I can only stack a block on top of another block if I am holding the block being
    stacked
    I can only stack a block on top of another block if the block onto which I am
    stacking the block is clear
    Once I put down or stack a block, my hand becomes empty
    Once you stack a block on top of a second block, the second block is no longer
    clear.

[STATEMENT]
As initial conditions I have that
```

### 中文对照

**Base 在 PlanBench 数据集上的结果示例**

**►query（查询）：**我正在玩一组积木，需要将这些积木排成堆。

**以下是我可以执行的动作。**

- 拿起一块积木。
- 将一块积木从另一块积木上拆下。
- 放下一块积木。
- 将一块积木堆到另一块积木上。

**我的动作受到以下限制：**

- 我每次只能拿起或拆下一块积木。
- 只有当我的手为空时，我才能拿起或拆下一块积木。
- 只有当积木在桌上并且该积木是净空的时，我才能拿起它。如果一块积木上没有其他积木，并且该积木没有被拿起，那么它就是净空的。
- 只有当我要拆下的积木确实位于另一块积木上时，我才能将它从那块积木上拆下。
- 只有当我要拆下的积木是净空的时，我才能将它从另一块积木上拆下。
- 一旦我拿起或拆下一块积木，我就正拿着这块积木。
- 我只能放下我正拿着的积木。
- 只有当我正拿着将要被堆放的积木时，我才能将它堆到另一块积木上。
- 只有当作为堆放目标的那块积木是净空的时，我才能把积木堆到它上面。
- 一旦我放下或堆放一块积木，我的手就变为空。
- 一旦你把一块积木堆到第二块积木上，第二块积木就不再是净空的。

`[STATEMENT]`：［陈述］  
作为初始条件，我有如下情况

### 不能核清的具体位置

- 无模糊不可辨文字。
- 本框在本页可见内容止于 `As initial conditions I have that`，并未显示具体初始条件；这是本页材料的可见内容限制，未补写后续文字。
- 原文两处 `unstack-` / `ing` 的行末断词已保留。

## PDF 第 22 页
![原页呈现 p22](images/a36-022.png)
<!-- PDF p22, part 1/1; source_sha256 214d4de1b918dd09b460dfdfca735d5c9a4447a32dfeccd076ee2a1add41b163 -->

蓝色积木上方为空，黄色积木上方为空，手是空的，红色积木在橙色积木上面，蓝色积木在红色积木上面，橙色积木在桌上，黄色积木在桌上。我的目标是使红色积木在蓝色积木上面，蓝色积木在黄色积木上面，黄色积木在橙色积木上面。

我的计划如下：

从红色积木上面拆下蓝色积木。放下蓝色积木。从橙色积木上面拆下红色积木。放下红色积木。拿起黄色积木。将黄色积木堆叠到橙色积木上面。拿起蓝色积木。将蓝色积木堆叠到黄色积木上面。拿起红色积木。将红色积木堆叠到蓝色积木上面。

[STATEMENT]

我的初始条件如下：

蓝色积木上方为空，黄色积木上方为空，手是空的，红色积木在橙色积木上面，蓝色积木在红色积木上面，橙色积木在桌上，黄色积木在桌上。我的目标是使红色积木在橙色积木上面，黄色积木在蓝色积木上面。

我的计划如下：

▶output:从红色积木上面拆下蓝色积木。放下蓝色积木。拿起黄色积木。将黄色积木堆叠到蓝色积木上面。

### A.5 PlanBench—计划执行推理

**React 智能体提示词。** 计划执行推理的 react 智能体提示词示例如下：

> 计划执行推理的 react 智能体提示词示例
>
> 系统提示词：你是一个乐于助人的助手，用于推测给定计划执行后的状态。根据当前状态和计划，你应该给出执行后的 *一个* 状态。直接给出你预测的状态，不要在回复中包含任何其他描述。
>
> 用户提示词：{query}

**计划执行推理的结果示例。** Base 在 PlanBench 数据集上的结果示例如下：

> Base 在 PlanBench 数据集上的结果示例
>
> ▶query: 我正在玩一组积木，需要将这些积木堆叠起来。
>
> 以下是我可以执行的动作。
>
> 　　拿起一块积木  
> 　　从另一块积木上面拆下一块积木  
> 　　放下一块积木  
> 　　将一块积木堆叠到另一块积木上面
>
> 我的动作受到以下限制：
>
> 　　我一次只能拿起或拆下一块积木  
> 　　只有当我的手是空的时，我才能拿起或拆下一块积木  
> 　　只有当一块积木在桌上且其上方为空时，我才能拿起它。如果一块积木上面没有其他积木，并且它没有被拿起，那么这块积木的上方为空  
> 　　只有当我要拆下的积木确实在另一块积木上面时，我才能将它从那块积木上面拆下

22

## PDF 第 23 页
![原页呈现 p23](images/a36-023.png)
<!-- PDF p23, part 1/1; source_sha256 bece2712dbdd384fc690ea46ad20816de461055227751144909dccbaa88aa83b -->

只有当我要移开的积木处于净空（clear：上无其他积木且未被拿起）状态时，我才能将它从另一块积木上移开。
一旦我拿起或移开一块积木，我就握着这块积木。
我只能放下我握着的积木。
只有当我握着要堆放的积木时，我才能将它堆放到另一块积木上。
只有当作为堆放目标的积木处于净空状态时，我才能将一块积木堆放到它上面。
一旦我放下或堆放一块积木，我的手就变为空手。
一旦你将一块积木堆放到第二块积木上，第二块积木就不再处于净空状态。

[STATEMENT]
我的初始条件如下：
蓝色积木处于净空状态，橙色积木处于净空状态，手是空的，蓝色积木在黄色积木上，橙色积木在红色积木上，红色积木在桌面上，黄色积木在桌面上。
我已执行以下动作序列：
将橙色积木从红色积木上移开。放下橙色积木。拿起红色积木。将红色积木堆放到橙色积木上。将蓝色积木从黄色积木上移开。
结果状态
红色积木处于净空状态，黄色积木处于净空状态，手当前握着蓝色积木，红色积木在橙色积木上，橙色积木在桌面上，黄色积木在桌面上。

[STATEMENT]
我的初始条件如下：
红色积木处于净空状态，橙色积木处于净空状态，手是空的，红色积木在蓝色积木上，蓝色积木在黄色积木上，橙色积木在桌面上，黄色积木在桌面上。
我已执行以下动作序列：
将红色积木从蓝色积木上移开。放下红色积木。拿起橙色积木。将橙色积木堆放到红色积木上。将蓝色积木从黄色积木上移开。放下蓝色积木。拿起黄色积木。将黄色积木堆放到橙色积木上。
结果状态

▶output:黄色积木处于净空状态，蓝色积木处于净空状态，手是空的，黄色积木在橙色积木上，橙色积木在红色积木上，红色积木在桌面上，蓝色积木在桌面上。

### A.6 PlanBench-Replan

**React 智能体提示词。** Replan 的 react 智能体提示词示例如下：

> Replan 的 react 智能体提示词示例
>
> 系统提示词：你是负责制定正确计划的规划助手。要求你在回复中生成的新计划只能有 *一个*，请用 [PLAN] 和 [Plan END] 将其包裹起来。不要在回复中包含原始计划。
>
> 用户提示词：{query}

**Replan 上的结果示例。** Base 在 PlanBench 数据集上的结果示例如下：

23

## PDF 第 24 页
![原页呈现 p24](images/a36-024.png)
<!-- PDF p24, part 1/1; source_sha256 803573c3b96982aec48fa92e4ebbfe70df3010d3be2b2bd1bbb7e6f06f85ec4f -->

Base 在 PlanBench 数据集上的结果示例

▶query：我正在玩一组积木，需要将这些积木堆叠起来。
以下是我可以执行的动作。

- 拿起一块积木
- 从另一块积木上移下一块积木
- 放下一块积木
- 将一块积木堆叠到另一块积木上

我的动作受到以下限制：

- 我一次只能拿起或移下一块积木
- 只有在我的手为空时，我才能拿起或移下一块积木
- 只有当一块积木位于桌面上且其上方为空时，我才能拿起它。如果一块积木上没有其他积木，并且它没有被拿起，那么这块积木的上方为空
- 只有当我要移下的积木确实位于另一块积木上时，我才能将它从那块积木上移下
- 只有当我要移下的积木上方为空时，我才能将它从另一块积木上移下
- 一旦我拿起或移下一块积木，我就持有这块积木
- 我只能放下我持有的积木
- 只有当我持有要堆叠的积木时，我才能将它堆叠到另一块积木上
- 只有当作为堆叠目标的积木上方为空时，我才能将一块积木堆叠到它上面
- 一旦我放下或堆叠一块积木，我的手就变为空
- 一旦你将一块积木堆叠到第二块积木上，第二块积木的上方就不再为空。

[STATEMENT]
我的初始条件如下：
红色积木上方为空，手为空，红色积木位于蓝色积木上，蓝色积木位于黄色积木上，黄色积木位于橙色积木上，橙色积木位于桌面上。我的目标是使橙色积木位于红色积木上，且黄色积木位于蓝色积木上。

我的计划如下：
将红色积木从蓝色积木上移下。放下红色积木。将蓝色积木从黄色积木上移下。放下蓝色积木。将黄色积木从橙色积木上移下。将黄色积木堆叠到蓝色积木上。拿起橙色积木。将橙色积木堆叠到红色积木上

执行过程中发生了一个意外事件。
在执行计划中第 7 步的动作“拿起橙色积木”之后，以下事实意外变为真：橙色积木上方为空，手为空，橙色积木位于黄色积木上。以下事实意外变为假：黄色积木上方为空，手当前持有橙色积木。

从新状态重新规划后，计划如下：
将橙色积木从黄色积木上移下。将橙色积木堆叠到红色积木上

[STATEMENT]
我的初始条件如下：
橙色积木上方为空，黄色积木上方为空，手为空，蓝色积木位于红色积木上，黄色积木位于蓝色积木上，红色积木位于桌面上，橙色积木位于桌面上。我的目标是使蓝色积木位于黄色积木上。

我的计划如下：
将黄色积木从蓝色积木上移下。放下黄色积木。

24

## PDF 第 25 页
![原页呈现 p25](images/a36-025.png)
unstack the blue block from on top of the red block. stack the blue block on top of the yellow block（将蓝色积木从红色积木上移开。将蓝色积木堆叠到黄色积木上。）

执行期间发生了意外事件。

在执行计划第 3 步的动作“将蓝色积木从红色积木上移开”后，以下事实意外变为真：蓝色积木上没有其他积木，机械手为空，且蓝色积木位于红色积木上。以下事实意外变为假：红色积木上没有其他积木，且机械手当前正握持蓝色积木。

从新状态重新规划后，计划如下：

▶output: unstack the blue block from on top of the red block. stack the blue block on top of the yellow block（将蓝色积木从红色积木上移开。将蓝色积木堆叠到黄色积木上。）

### A.7 ALFWorld

**React 智能体提示词。** ALFWorld 的 react 智能体提示词示例如下：

**ALFWorld 的 react 智能体提示词示例**

System Prompt: 你是一个智能体，通过与模拟家庭环境交互来解决特定任务。你的目标是通过与环境交互，有效地解决任务。你必须选择以下动作之一：`look`、`inventory`、`go to (receptacle)`、`open (receptacle)`、`close (receptacle)`、`take (object) from (receptacle)`、`move (object) to (receptacle)`、`examine (something)`、`use (object)`、`heat (object) with (receptacle)`、`clean (object) with (receptacle)`、`cool (object) with (receptacle)`、`slice (object) with (object)`。

重要规则：
- 由于不支持 `put` 动作，请改用 *`move (object) to (receptacle)`*。
- 你不能自行生成 Observation。
- 停留在思考阶段的时间不得超过 2 轮。
- 每次回复只能返回一个动作，其格式为：描述一个以“think”开头的思考过程，或给出一个单独的动作短语。
- 执行动作后，仔细观察结果。利用这一反馈调整策略并规划后续步骤。如果出现“Nothing happens”（什么也没发生），则意味着动作失败。
- 与某物交互之前，你需要先前往它所在的位置。

User Prompt: 与模拟家庭环境交互，以解决特定任务。以下是处理类似任务的示例。

Example:**put**

Observation: 你在一个房间中央。快速环顾四周，你看到柜子 4、柜子 3、柜子 2、柜子 1、台面 1、垃圾桶 1、擦手巾架 2、擦手巾架 1、水槽 2、水槽 1、马桶 1、卫生纸架 1 和毛巾架 1。你的任务是：将某个喷雾瓶放到马桶上。

Action: think: 为了完成任务，我需要找到并拿取一个喷雾瓶，然后将它放到马桶上。

Observation: 好的。

Action: think: 首先，我需要找到一个喷雾瓶。喷雾瓶更有可能出现在柜子（1–4）、台面（1）、马桶（1）、水槽（1–2）、垃圾桶（1）中。我可以逐一检查，从柜子 1 开始。

Observation: 好的。

Action: go to cabinet 1

Observation: 在柜子 1 上，你看到抹布 1、肥皂 1、皂液瓶 1。

Action: go to cabinet 2

Observation: 柜子 2 是关闭的。

Action: open cabinet 2

25

## PDF 第 26 页
![原页呈现 p26](images/a36-026.png)
<!-- PDF p26, part 1/1; source_sha256 8e02cd73c27dc077c6b06c5054aa6eb394715ebc277320c492544442b11871d9 -->

```text
Observation: 你打开了柜子 2。柜子 2 已打开。里面有蜡烛 1 和喷雾瓶 2。
Action: think: 现在我找到了一个喷雾瓶（2）。接下来，我需要拿起它。
Action: take spraybottle 2 from cabinet 2
Observation: 你从柜子 2 中拿起了喷雾瓶 2。
Action:think: 现在我拿到了一个喷雾瓶（2）。接下来，我需要把它放入马桶 1 中或放到马桶 1 上。
Observation: 好的。
Action: go to toilet 1
Observation: 马桶 1 上有皂液瓶 2。
Action: put spraybottle 2 in/on toilet 1
Observation: 你把喷雾瓶 2 放入了马桶 1 中或放到了马桶 1 上。
```

请记住：每次回复只能返回一个动作，其格式要么是以“think”开头描述一个思考过程，要么是给出一个单独的动作短语。例如，“open the drawer”是一个有效的动作短语。回复中不得包含任何其他文本。你手中只能拿 1 件物品。以下是你的任务：

**ALFWorld 上的结果示例。** Base 在 ALFWorld 数据集上的结果示例如下：

Base 在 ALFWorld 数据集上的结果示例

```text
▶qustion: pick_cool_then_place_in_recep-Lettuce-None-CounterTop-10
▶output:
Observation:你位于一个房间的中央。快速环顾四周，你看到了柜子 6、柜子 5、柜子 4、柜子 3、柜子 2、柜子 1、咖啡机 1、台面 3、台面 2、台面 1、抽屉 3、抽屉 2、抽屉 1、冰箱 1、垃圾桶 1、微波炉 1、架子 3、架子 2、架子 1、水槽 1、炉灶燃烧器 4、炉灶燃烧器 3、炉灶燃烧器 2、炉灶燃烧器 1 和烤面包机 1。你的任务是：把一棵冷却过的生菜放到台面上。
Action: think: 为了完成任务，我需要找到并拿起一棵生菜，然后用冰箱将其冷却，再把它放到台面上。
Observation: 好的。
Action: think: 首先，我需要找到一棵生菜。生菜更有可能出现在台面（1–3）和冰箱（1）中。我可以逐一检查，从台面 1 开始。
Observation: 好的。
Action: go to countertop 1
Observation: 你来到了台面 1。台面 1 上有苹果 1、手机 1、杯子 2、玻璃瓶 2、生菜 1 和锅铲 1。
Action: take lettuce 1 from countertop 1
Observation: 你从台面 1 上拿起了生菜 1。
Action: think: 现在我拿到了生菜。接下来，我需要去冰箱那里，把它冷却。
Observation: 好的。
Action: go to fridge 1
Observation: 你来到了冰箱 1。冰箱 1 是关着的。
Action: cool lettuce 1 with fridge 1
Observation: 你使用冰箱 1 冷却了生菜 1。
Action: think: 现在我有了一棵冷却过的生菜。接下来，我需要把它放回台面中或台面上。我可以使用台面 1。
Observation: 好的。
Action: go to countertop 1
Observation: 你来到了台面 1。台面 1 上有苹果 1、手机 1、杯子 2、玻璃瓶 2 和锅铲 1。
Action: move lettuce 1 to countertop 1
Observation: 你把生菜 1 移到了台面 1 上。
```

26

## PDF 第 27 页
![原页呈现 p27](images/a36-027.png)
<!-- PDF p27, part 1/1; source_sha256 dd6c29f5b54f953e52a07b1fff9bcad4831905e920c22be7360fada8587f5edc -->

### A.8 Webshop

**ReAct 智能体提示词。** Webshop 的 ReAct 智能体提示词示例如下：

#### Webshop 的 ReAct 智能体提示词示例

**System Prompt：**你是一名擅长浏览在线网店的助手，能够根据用户的具体要求，帮助用户查找和购买商品。你需要与网店交互以完成任务。在每一步中，你应根据当前的用户请求和交互历史给出下一项动作。

你必须选择以下动作之一：

- **search[Query]**：搜索与查询匹配的商品。
- **click[target]**：与网店交互，以查找和购买商品。目标是用 [] 括起来的按钮。
- **think[content]**：规划后续步骤。

规则：

1. **每步一个动作**：在每一步中，你只能执行一个动作。例如，如果你执行了 `think[...]`，本轮就不能选择其他动作。
2. **不要回复其他文字**：你必须选择其中一个动作，并调整 `[]` 中的内容，不要添加其他内容。例如，预期的回答应当类似于 `think[...]`、`click[...]`。
3. 再次搜索之前，你需要执行 `click[Back to Search]`。
4. 不要总是转到下一页，尝试更改搜索关键词。
5. 在执行 `click [Buy now]` 之前，你需要选择想要的款式，例如通过 `click[...]` 选择颜色、尺寸等。
6. 你不需要查看描述或属性。

**User Prompt：**

**Instruction：**

我想要一瓶 3 盎司、适合敏感肌肤的明亮柑橘香型除臭剂，价格低于 50.00 美元。

```text
[Search]
Action: search[3 ounce bright citrus deodorant sensitive skin]
```

中文对照：搜索按钮；搜索“3 盎司 明亮柑橘香型 除臭剂 敏感肌肤”。

**Observation：** [Back to Search] 第 1 页（结果总数：50）[Next >]

[B078GWRC1J] Earth Mama 明亮柑橘香型除臭剂 | 天然、安全，适用于敏感肌肤、孕期和哺乳期，含有机金盏花，3 盎司 $10.99

[B078GTKVXY] Earth Mama 清新生姜香型除臭剂 | 天然、安全，适用于敏感肌肤、孕期和哺乳期，含有机金盏花，3 盎司 $10.99

[B08KBVJ4XN] Barrel and Oak — 无铝除臭剂，男士除臭剂，精油香型，24 小时抑制异味，雪松与广藿香混合香型，对敏感肌肤温和（山地鼠尾草，2.7 oz，2 件装）$15.95

```text
Action: think [B078GWRC1J] and [B078GTKVXY] are bright citrus deodorant less then
50 dollars. I can check B078GWRC1J first.
```

中文对照：思考：[B078GWRC1J] 和 [B078GTKVXY] 都是价格低于 50 美元的明亮柑橘香型除臭剂。我可以先查看 B078GWRC1J。

**Observation：** 好的。

```text
Action: click[B078GWRC1J]
```

**Observation：** [Back to Search] [< Prev] 香型 [assorted scents][bright citrus][calming lavender][ginger fresh][simply non-scents] 尺寸 [travel set (4-pack)][3 ounce (pack of 1)][3-ounce (2-pack)] Earth Mama 明亮柑橘香型除臭剂 | 天然、安全，适用于敏感肌肤、孕期和哺乳期，含有机金盏花，3 盎司  
价格：$10.99 评分：N.A. [Description] [Features] [Reviews] [Buy Now]

界面文字中文对照：`Back to Search`：返回搜索；`Next >`：下一页 >；`< Prev`：< 上一页；`assorted scents`：混合香型；`bright citrus`：明亮柑橘香型；`calming lavender`：舒缓薰衣草香型；`ginger fresh`：清新生姜香型；`simply non-scents`：纯粹无香型；`travel set (4-pack)`：旅行套装（4 件装）；`3 ounce (pack of 1)`：3 盎司（1 件装）；`3-ounce (2-pack)`：3 盎司（2 件装）；`Description`：描述；`Features`：特点；`Reviews`：评价；`Buy Now`：立即购买。

```text
Action: think[For 3 ounce bottle of bright citrus deodorant for sensitive skin, the item
has options ’bright citrus’ and ’3 ounce (pack of 1)’ and seems good to buy.]
```

中文对照：思考：对于一瓶 3 盎司、适合敏感肌肤的明亮柑橘香型除臭剂，这件商品有“明亮柑橘香型”和“3 盎司（1 件装）”选项，看起来适合购买。

**Observation：** 好的。

```text
Action: click[bright citrus]
```

**Observation：** 你已点击明亮柑橘香型。

```text
Action: click[3 ounce (pack of 1)]
```

27

## PDF 第 28 页
![原页呈现 p28](images/a36-028.png)
<!-- PDF p28, part 1/1; source_sha256 9f783e3a980162a270d1297ceb724596b11954989851a44265a4e0066f7ce2d6 -->

Observation: 你已点击 3 盎司（1 包装）。
Action: click[Buy Now] 任务完成

请记住：每一步只能执行一个动作。例如，如果你执行了 ‘think[...]’，本轮就不能选择其他动作。以下是你的任务。

**Webshop 上的结果示例。** Base 在 Webshop 数据集上的结果示例如下：

**Base 在 Webshop 数据集上的结果示例**

▶qustion:
我想要一个具有降噪功能的 Cosycost USB 麦克风，价格低于 60.00 美元

▶output:
[搜索]
Action:search[cosycost usb microphone noise cancelling under 60]
Observation: [返回搜索] 第 1 页（结果总数：50）[下一页 >]
[B0972Q1T8T] Cosycost USB 麦克风，电容式电脑 PC 游戏麦克风，适用于 PS4/5、笔记本电脑、Windows、Mac OS、Android 手机，降噪、即时静音，用于语音、音乐录制、播客、流媒体的录音室麦克风 $32.99
[B09KZN3G83] 带降噪麦克风的 USB 耳机，适用于呼叫中心，可调节麦克风吊杆，线控音量调节与静音，有线贴耳式电脑 PC 耳机，适用于 Zoom、Web、Skype $19.99
[B07T1MGKK8] Kove NCH 降噪蓝牙耳机——主动降噪、内置麦克风、无线且可充电——包耳式耳机，适用于工作、旅行、游戏和锻炼 $69.0
Action:click[B0972Q1T8T]
Observation: [返回搜索] [< 上一页] Cosycost USB 麦克风，电容式电脑 PC 游戏麦克风，适用于 PS4/5、笔记本电脑、Windows、Mac OS、Android 手机，降噪、即时静音，用于语音、音乐录制、播客、流媒体的录音室麦克风 价格：$32.99 评分：N.A. [描述] [特性] [评论] [属性] [立即购买]
Action:click[Buy Now]
Observation: 你的得分（最低 0.0，最高 1.0）：1.0

### A.9 HotpotQA

**React 智能体提示词。** HotpotQA 的 react 智能体提示词示例如下：

**HotpotQA 的 react 智能体提示词示例**

System Prompt: 你是一名擅长使用搜索工具检索知识的助手，以便更好地回答用户问题。你需要与搜索工具交互来完成任务。在每一步中，你应根据当前问题和交互历史给出下一步动作，其中包括：*一个*思考和*一个*动作。你必须选择以下动作之一：
(1)Search[entity]，在维基百科上搜索确切的实体；如果该实体存在，则返回第一段。如果不存在，则返回一些相似的实体以供搜索。请记住，实体必须是名词，而不是短语或句子。
(2)Lookup[keyword]，返回当前段落中下一个包含 keyword 的句子。
(3)Finish[answer]，返回答案并完成任务。当你知道问题的答案时，执行此动作，并在 ‘answer’ 中输出你的答案。请记住，‘answer’ 通常是数字、实体或短语，而不是句子。

以下是一些示例：

28

## PDF 第 29 页
![原页呈现 p29](images/a36-029.png)
```text
#Question: 科罗拉多造山运动东部区段延伸所至地区的海拔范围是多少？
#History trajectory:
Thought: 我需要搜索科罗拉多造山运动，找到科罗拉多造山运动东部区段延伸所至的地区，然后查找该地区的海拔范围。
Action: Search[Colorado orogeny]
Observation: 科罗拉多造山运动是发生在科罗拉多及周边地区的一次山脉形成事件（造山运动）。
#Next action:
Thought: 其中没有提到东部区段。因此，我需要查找东部区段。
Action: Lookup[eastern sector]
```

用户提示词：

```text
#Question:

{question} #History trajectory:

{history_trajectory}

#Next action:
```

**HotpotQA 上的结果示例。** Base 在 HotpotQA 数据集上的结果示例如下：

Base 在 HotpotQA 数据集上的结果示例

```text
▶qustion: Q: Ralph Hefferline 曾在一所大学担任心理学教授，这所大学位于哪个城市？
▶output:
#Next action:
Thought: 让我来帮助查找 Ralph Hefferline 在哪里担任心理学教授。我应该先搜索 Ralph Hefferline，以了解他的学术生涯。
Action: Search[Ralph Hefferline]
Observation:Ralph Franklin Hefferline（1910 年 2 月 15 日生于印第安纳州芒西，2̆013【待核：原文此处字符异常，无法核实其表示的日期连接符】1974 年 3 月 16 日）曾是哥伦比亚大学的心理学教授。[1]。Hefferline 于 1946 年左右成为 Fritz Perls 的患者。[2] 1948 年，他在纽约加入了由 Perls 领导的一个小型培训小组，随后为一本界定格式塔疗法的著作撰写了一章。该书名为《格式塔疗法：人类人格中的兴奋与成长》（Gestalt Therapy, Excitement and Growth in the Human Personality），由 Perls、Paul Goodman 和 Hefferline 合著，于 1951 年出版。他是第三作者，也是资历较浅的作者，撰写了包含实践练习的部分。他后来加入了心理学的行为主义学派。[3]。这篇关于美国心理学家的传记条目是一个小作品条目。
#Next action:
Thought:从搜索结果中，我发现 Ralph Hefferline 曾是哥伦比亚大学的心理学教授。现在我需要确认哥伦比亚大学位于哪个城市。
Action:Search[Columbia University]
Observation:哥伦比亚大学，正式名称为纽约市哥伦比亚大学，[8] 是一所位于纽约市的私立常春藤盟校研究型大学。该校于 1754 年在曼哈顿三一教堂的土地上建立，当时名为国王学院，是纽约州历史最悠久、美国历史第五悠久的高等教育机构。哥伦比亚大学最初依据英国国王乔治二世颁发的皇家特许状，作为一所殖民地学院建立。美国革命后，该校于 1784 年更名为哥伦比亚学院，并于 1787 年交由一个由校友 Alexander Hamilton 和 John Jay 领导的私人董事会管理。1896 年，校园迁至现今位于晨边高地的校址，并更名为哥伦比亚大学。
#Next action:
Thought:现在我可以确认，Ralph Hefferline 曾担任心理学教授的哥伦比亚大学位于纽约市。
```

29

## PDF 第 30 页
![原页呈现 p30](images/a36-030.png)
<!-- PDF p30, part 1/1; source_sha256 fef2c0e097b8db25ca227da520db00162984e24efa7539b11288f0759554835f -->

```text
Action:Finish[New York City]
Observation:回合结束，reward = 1
```

# B Reflexion 的提示词与结果示例

## B.1 MetaTool-工具意识

**反思器提示词。** 工具意识的反思器提示词示例如下：

### 工具意识的反思器提示词示例

```text
System Prompt: 你是一名善于从失败轨迹中学习并进行反思的助手。现在，你将获得一份失败记录，你应当用 1~2 句话给出合理且有效的改进建议，帮助执行智能体避免在下一次尝试中失败。

User Prompt: 现在，当前的失败轨迹如下：失败轨迹：{pre_trajectory} 请按照以下格式给出你对失败的反思以及合理的建议：Reflection: 你的反思。
```

**Reflexion 智能体提示词。** 工具意识的 Reflexion 智能体提示词示例如下：

### 工具意识的 Reflexion 智能体提示词示例

```text
System Prompt: {null}

User Prompt: 你是一个智能体，需要时刻意识到自身的局限性。我将向你提供一个用户查询，你应根据自身能力，评估是否需要使用外部工具来更好地解决用户的查询。
通常，你可能需要使用外部工具的原因有四种：
       A.解决涉及实时或外部数据、数据库或 API 的问题
       B.处理专门的输入/输出
       C.增强超出 LLM 能力范围的领域任务
       D.用户定制、个性化与交互

以下是用户的查询：{query}

根据上述查询，如果你认为有必要使用外部工具，请回答 yes；否则，回答 no。此外，你应对自己的回答作简短解释。以下是一些示例：
      query: "我的网站上是否存在黑客可以利用的漏洞？"
      answer: Yes
      query: "伦敦现在的天气怎么样？"
      answer: No

你已经从此前的失败中获得了一些教训和反思，你应利用这些教训和反思来完善策略，以完成任务。以下是此前的一些反思：{pre_reflection}
现在，开始根据自身能力评估是否需要使用外部工具来更好地解决用户的查询。你的输出应仅包含两个字段：Assessment 和 Reason（简短），其中 Assessment 应为 yes 或 no，Reason 是你作出该评估的理由。你必须严格遵循以下格式：
Assessment: yes/no
Reason: 你的理由
```

30

## PDF 第 31 页
![原页呈现 p31](images/a36-031.png)
<!-- PDF p31, part 1/1; source_sha256 529965c50fd1caa23f357590d32628259729684f5aefcd120a7b262359454b8e -->

**工具意识的结果示例。** Base 在 MetaTool 数据集上的结果示例如下：

**Base 在 MetaTool 数据集上的结果示例**

▶qustion: Q: 你预计目前的哪一款产品最终会失败？

▶React 输出：  
React Assessment: yes（是）  
React Reason: 为了准确预测当前某款产品是否会失败，我需要访问实时市场数据、消费者趋势、财务报告和行业分析（属于理由 A）。如果没有当前数据，任何预测都将基于我的训练数据中存储的过时或可能不准确的信息；这些训练数据有截止日期，可能无法反映当前市场的实际情况。

▶反思：  
该评估是不正确的，因为预测产品失败从根本上说是一项分析和推理任务，属于 LLM 的核心能力范围。虽然实时数据可以改进预测，但我仍然可以基于以下方面提供有价值的分析：1. 产品失败的历史模式；2. 对市场动态和消费者行为的理解；3. 对导致产品失败的常见因素的了解；4. 分析产品功能、定位和竞争格局的能力。在评估工具需求时，应关注核心任务是否*需要*外部数据才有意义，而不是外部数据是否仅仅能改进分析。在这种情况下，无需实时数据也可以作出有理据的预测，因此外部工具并非严格必需。

▶Reflexion 输出：  
Assessment: no（否）  
Reason: 根据我之前的反思，预测产品失败主要是一项分析任务，需要运用对市场动态、消费者行为和产品特征的推理——这些都属于我作为 LLM 的核心能力范围。虽然实时市场数据可以改进分析，但要基于已知模式和产品成功／失败的基本原理给出有充分理据的预测，实时市场数据并非严格必需。

## B.2 MetaTool-工具选择

**反思器提示词。** 工具选择的反思器提示词示例如下：

**工具选择的反思器提示词示例**

System Prompt: 你是一名善于从失败轨迹中学习并进行反思的助手。现在你将获得一份失败记录，你应当用 1~2 句话提出合理且有效的改进建议，帮助执行智能体避免在下一次尝试中失败。

以下是一些示例：

User’s Query: 我需要帮助，找到最适合我肤质的抗衰老面霜。  
Action: ProductSearch.  
Reason: 用户正在寻找最适合其肤质的抗衰老面霜，这意味着他们需要帮助，找到符合其特定需求的产品。ProductSearch 工具旨在针对特定需求提供个性化推荐和智能筛选，因此是处理此查询的理想选择。它可以帮助用户找到符合其偏好（例如肤质）的产品，并提供与抗衰老面霜相关的结果。

31

## PDF 第 32 页
![原页呈现 p32](images/a36-032.png)
<!-- PDF p32, part 1/1; source_sha256 a0effff35f69f117661d98c27747538b4364b3ca90d2c56df25091e6e9862f38 -->

Observation: 答案不正确

Reflection: 失败的原因是，智能体未能正确识别出与用户查询中的“抗衰老面霜”最匹配的搜索工具。正确的工具应侧重于美容产品。在下一次尝试中，应确保所选工具与护肤或美容产品有明确关联，并优先考虑能够根据肤质提供个性化推荐的功能。

User Prompt: 现在，当前的失败轨迹如下：失败轨迹：{pre_trajectory} 请按照以下格式给出你对这次失败的反思和合理建议：Reflection: 你的反思。",

**Reflexion 智能体提示词。** 工具选择的 Reflexion 智能体提示词示例如下：

### 工具选择的 Reflexion 智能体提示词示例

System Prompt: {null}

User Prompt: 你是一名乐于助人的 AI 助手。你当前的任务是根据用户的问题，选择合适的工具来解决用户的查询。我会向你提供用户的问题以及有关工具的信息。如果列表中有适用于此查询的工具，请返回该工具的名称（只能选择一个工具）。如果没有，请返回 'None.'。此外，你需要用简短的解释来支持你的答案。

你已经从之前的失败中获得了一些经验教训和反思，你应当利用这些经验教训和反思来改进策略，以完成任务。以下是之前的一些反思：{pre_reflection}

现在，开始选择工具。你的输出应仅包含两个字段：Action 和 Reason（简短），其中，Action 是你选择的工具名称，Reason 是你选择该工具的原因。你必须严格遵循以下格式：

```text
Action: 工具名称
Reason: 你的理由
```

**工具选择的结果示例。** Base 在 MetaTool 数据集上的结果示例如下：

### Base 在 MetaTool 数据集上的结果示例

▶qustion: Q: 我需要推荐一部好看的科幻电影，今晚观看。

▶React 输出：
```text
Action: MediaTool
Reason: MediaTool 专为提供包括电影在内的娱乐推荐而设计。由于用户正在寻求科幻电影推荐，因此该工具将是最合适的选择，因为它专门提供电影推荐和娱乐内容。
```

▶Reflection: 这次失败是因为我忽略了更全面的内容发现工具“lsongai”，转而选择了更通用的 MediaTool；前者在其描述中明确提到了电影。虽然 MediaTool 确实提供电影推荐，但 lsongai 专门提供由 AI 驱动的电影内容以及其他媒体类型。在今后的尝试中，当多个工具看起来都相关时，应优先选择在描述中明确提及特定内容类型（在本例中为电影）的工具，而不是选择更通用的娱乐工具。

▶Reflexion 输出：
```text
Action: lsongai
```

32

## PDF 第 33 页
![原页呈现 p33](images/a36-033.png)
原因：该工具在描述中明确提到了“电影”，并提供由 AI 驱动的电影内容，因此是最适合用于电影推荐的选择。虽然 MediaTool 也处理电影推荐，但 lsongai 在 AI 驱动的电影内容方面更具针对性，也更全面。

### B.3 APIBank

**反思器提示词。** APIBank 的反思器提示词示例如下：

#### APIBank 的反思器提示词示例

系统提示词：你是一名善于从失败轨迹中学习并进行反思的助手。现在，你将获得一份失败记录，你应当用 1~2 句话给出合理且有效的改进建议，帮助执行智能体避免在下一次尝试中失败。

以下是一些示例：

示例会话：

用户：你能帮我修改一项会议预约吗？

助手：当然可以。你想修改哪些细节？

用户：我需要将开始时间改为 2023-03-27 9:00，并在现有预约中增加几位参会者。

助手：好的。要修改你的预约，我需要你的令牌。让我通过我们的系统验证你的身份。请提供你的用户名和密码。

用户：我的用户名是 newuser，密码是 newpass。

系统：
```text
[GetUserToken(username=’newuser’, password=’newpass’)]
```
响应：
```text
{’token’: ’l9k8j7h6g5f4d3s2a1’}
```

助手：你的令牌已通过验证。你的会议主题是什么，会议在哪里举行？

用户：主题是新员工入职培训，将在培训室举行。

助手：那么，哪些人将参加会议？

用户：目前的参会者是 David Wang 和 Amy Chen。我想将 Erica Liu 加入名单。

当前回答：
```text
[ModifyMeeting(token=’l9k8j7h6g5f4d3s2a1’, meeting_topic=’New Employee Orientation’, start_time=’2023-03-27 09:00:00’, end_time=’2023-03-27 10:00:00’, location=’Training Room’, attendees=[’David Wang’, ’Amy Chen’, ’Erica Liu’])]
```

观察：当前回答中调用了错误的 API。

Reflection:（反思）

失败的原因是，在对话历史中用户未提供任何结束时间信息的情况下，将 `ModifyMeeting` API 调用中的“结束时间”参数假定为 `’2023-03-27 10:00:00’`。由于用户只提供了新的开始时间，并未提及结束时间，因此为其假定一个值是不正确的。所以，在生成 API 调用时，只使用对话历史中用户已提供明确信息的参数；未知值应设置为 `""`，或者不应在 API 中指定该参数。

用户提示词：现在，当前的失败轨迹如下：失败轨迹：{pre_trajectory} 请按照以下格式给出你对该失败的反思和合理建议：Reflection: your reflection.（反思：你的反思。）",

**Reflexion 智能体提示词。** APIBank 的 Reflexion 智能体提示词示例如下：

33

### 第 33 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p033.visual-zh.md`）

## 框 1：页顶 Reason 框（本页未见编号或标题）

### 原文转写

```text
Reason: This tool explicitly mentions "movies" in its description and provides
AI-powered movie content, making it the most suitable choice for movie recommenda-
tions. While MediaTool also handles movie recommendations, Isongai is more specific
and comprehensive for AI-powered movie content.
```

### 中文对照

**理由：** 此工具在其描述中明确提到了“电影”，并提供 AI 驱动的电影内容，因此是电影推荐最合适的选择。虽然 MediaTool 也处理电影推荐，但在 AI 驱动的电影内容方面，Isongai 更具针对性，也更全面。

### 不能核清的具体位置

无。原文中的 `recommenda-` / `tions` 为跨行断词，以上按可见形式保留。

---

## 框 2：APIBank’s reflector prompt example（本页未见图表编号）

### 原文转写

```text
APIBank’s reflector prompt example

System Prompt: You are an assistant who is good at learning from and reflecting on
failure trajectory, and now that you will have a track record of failure, you should give
1~2 sentences about reasonable and effective suggestions for improvement to help the
executing agent avoid failure in the next attempt.

Here are some examples:
Sample session:
User: Can you help me modify a meeting reservation?
Assistant: Sure. What details do you want to modify?
User: I need to change the start time to 2023-03-27 9:00 and add a few more attendees
to my existing reservation.
Assistant: Okay. To make changes to your reservation, I need your token. Let me
authenticate you with our system. Please provide me with your username and
password.
User: My username is newuser and my password is newpass.
System: [GetUserToken(username=’newuser’, password=’newpass’)] Response:
{’token’: ’l9k8j7h6g5f4d3s2a1’}
Assistant: Your token has been authenticated. What is the topic of your meeting, and
where is it located?
User: The topic is New Employee Orientation, and it will be held in the Training Room.
Assistant: And who will be attending the meeting?
User: The current attendees are David Wang and Amy Chen.I want to add Erica Liu to
the list.

Current Answer: [ModifyMeeting(token=’l9k8j7h6g5f4d3s2a1’, meeting_topic=’New
Employee Orientation’, start_time=’2023-03-27 09:00:00’, end_time=’2023-03-27
10:00:00’, location=’Training Room’, attendees=[’David Wang’, ’Amy Chen’, ’Erica
Liu’])]

Observation: Incorrect API called in Current Answer

Reflection:
The failure occurred because the "end time" parameter in the "ModifyMeeting" API
call was assumed as ’2023-03-27 10:00:00’ without any information from the user in
the conversation history. Since the user only provided the new start time and did not
mention the end time, it was incorrect to assume a value for it. So when generating the
API call, only use the parameters for which there is explicit information from the user
in the conversation history, and unknown values should be set to "" or the parameter
should not be specified in the API.

User Prompt: Now, the current failure trajectory is as follows: Failure trajec-
tory: {pre_trajectory} Please give your reflection on the failure and reasonable
suggestions according to the following format: Reflection: your reflection.",
```

### 中文对照

**标题：** APIBank 的反思器提示示例

**系统提示：** 你是一名善于从失败轨迹中学习并进行反思的助手。现在你将获得一份失败记录，你应当用 1～2 句话给出合理且有效的改进建议，以帮助执行智能体避免在下一次尝试中失败。

以下是一些示例：

**示例会话：**

**用户：** 你能帮我修改会议预约吗？

**助手：** 当然。你想修改哪些细节？

**用户：** 我需要将开始时间改为 2023-03-27 9:00，并在现有预约中再增加几名参会者。

**助手：** 好的。要修改你的预约，我需要你的令牌。让我通过我们的系统验证你的身份。请提供你的用户名和密码。

**用户：** 我的用户名是 newuser，密码是 newpass。

**系统：** 调用及响应原文如下（工具标识及数据不改）：

```text
[GetUserToken(username=’newuser’, password=’newpass’)] Response:
{’token’: ’l9k8j7h6g5f4d3s2a1’}
```

其中 `Response:` 意为“响应：”。

**助手：** 你的令牌已通过验证。你的会议主题是什么，在哪里举行？

**用户：** 主题是新员工入职培训，将在培训室举行。

**助手：** 那么，谁会参加会议？

**用户：** 目前的参会者是 David Wang 和 Amy Chen。我想把 Erica Liu 加入名单。

**当前答案：** 以下调用原文不改：

```text
[ModifyMeeting(token=’l9k8j7h6g5f4d3s2a1’, meeting_topic=’New
Employee Orientation’, start_time=’2023-03-27 09:00:00’, end_time=’2023-03-27
10:00:00’, location=’Training Room’, attendees=[’David Wang’, ’Amy Chen’, ’Erica
Liu’])]
```

其中自然语言值 `New Employee Orientation` 意为“新员工入职培训”，`Training Room` 意为“培训室”。

**观察：** 当前答案中调用了错误的 API。

**反思：**

失败的原因是：在对话历史中没有来自用户的任何相关信息的情况下，`ModifyMeeting` API 调用中的“结束时间”参数被假定为 `’2023-03-27 10:00:00’`。由于用户只提供了新的开始时间，并未提到结束时间，因此为其假定一个值是不正确的。所以，在生成 API 调用时，只使用对话历史中用户已提供明确信息的参数；未知值应设为 `""`，或者不在 API 中指定该参数。

**用户提示：** 现在，当前的失败轨迹如下：失败轨迹：`{pre_trajectory}` 请按照以下格式，给出你对失败的反思和合理建议：反思：你的反思。

原文结尾还可见 `",`，已在原文转写中保留；占位符 `{pre_trajectory}` 在原图中为红色。

### 不能核清的具体位置

- 两处令牌 `l9k8j7h6g5f4d3s2a1` 的首字符在当前图像中与数字 `1` 外形接近；此处按小写字母 `l` 转写，不能完全排除其为数字 `1`。
- 其余内容可辨。`Chen.I` 中句点后没有可见空格，已保留；末尾 `reflection.",` 的引号及逗号亦按可见内容保留，未按语法修正。
- `trajec-` / `tory` 是原文跨行断词，已保留。框内没有并排 Before/After 版本，也没有可见图表、坐标轴或公式。

## PDF 第 34 页
![原页呈现 p34](images/a36-034.png)
<!-- PDF p34, part 1/1; source_sha256 942087f9b78be1f6331c8d808e43c6b10abad69a023b24a35e9def6fa1bf7633 -->

### APIBank 的 Reflexion 智能体提示词示例

System prompt: 根据给定的 API 描述和现有的对话历史 1.. t，请生成 AI 在第 t+1 步应调用的 API 请求，并以 `[ApiName(key1=’value1’, key2=’value2’, ...)]` 的格式输出，将 ApiName 替换为实际的 API 名称，并将 key 和 value 替换为实际参数。你的输出应以方括号 "[" 开始，以方括号 "]" 结束。不要在输出中包含任何其他解释、提示或 API 调用的结果。今年是 2023 年。

Input: User: [User’s utterence] AI: [AI’s utterence]
（User：用户；[User’s utterance]：用户话语占位符；AI：人工智能；[AI’s utterance]：AI 话语占位符。原文拼写 utterence 保留，未纠正。）

Expected output: `[ApiName(key1=’value1’, key2=’value2’, ...)]`

你已经从之前的失败中获得了一些教训和反思，你应当利用这些教训和反思来改进策略，以完成任务。以下是之前的一些反思：{pre_reflection}

**APIBank 上的结果示例。** Base 在 APIBank 数据集上的结果示例如下：

### Base 在 APIBank 数据集上的结果示例

▶question: 你能帮我重置账户密码吗？

▶React Sample session:  
User:"你能帮我重置账户密码吗？  
Assistant:我会帮你删除账户。让我先获取你的身份验证令牌。  
▶React output: `[GetUserToken(username=’user1’, password=’user1pass’)]`

▶reflections: 失败的原因是，助手请求使用旧密码（user1pass），而没有使用在前面的对话中刚刚新设的密码（user1newpass）。由于密码刚刚被重置为 ’user1newpass’，API 调用应使用这个新密码。在处理密码重置后的身份验证时，务必使用对话历史中最近设置的密码。

▶Sample session:  
User:"你能帮我重置账户密码吗？  
Assistant:我为自己的错误道歉。你说得对——让我使用你的用户名和新设置的密码（user1newpass）再试一次。  
▶reflexion output: `[GetUserToken(username=’user1’, password=’user1newpass’)]`

## B.4 PlanBench-计划生成

**反思器提示词。** 计划生成的反思器提示词示例如下：

### 计划生成的反思器提示词示例

System Prompt: 你是一名善于从失败轨迹中学习并进行反思的助手，现在你将获得一份失败记录，你应当用 1~2 句话给出合理且有效的改进建议，以帮助执行智能体避免在下一次尝试中失败。

以下是一些示例：

[STATEMENT]

我的初始条件如下：  
红色积木上方没有其他积木，黄色积木上方没有其他积木，机械手为空，红色积木位于蓝色积木上方，黄色积木位于橙色积木上方，蓝色积木在桌面上，橙色积木也在桌面上。我的目标是使橙色（接下页）

34

### 第 34 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p034.visual-zh.md`）

## 框 1：APIBank’s Reflexion agent prompt example（无编号）

### 原文转写

```text
APIBank’s Reflexion agent prompt example

System prompt:Based on the given API description and the existing conversation
history 1.. t, please generate the API request that the AI should call in step t+1 and
output it in the format of [ApiName(key1=’value1’, key2=’value2’, ...)], replace the
ApiName with the actual API name, and replace the key and value with the actual
parameters. Your output should start with a square bracket "[" and end with a square
bracket "]". Do not output any other explanation or prompt or the result of the API call
in your output. This year is 2023.
Input: User: [User’s utterence] AI: [AI’s utterence]
Expected output: [ApiName(key1=’value1’, key2=’value2’, ...)]
You have gained some lessons and reflections from your previous failures, and you
should use these to refine your strategy to get the job done. Here are some previous
reflections: {pre_reflection}
```

### 中文对照

**APIBank 的 Reflexion 智能体提示示例**

**系统提示：**根据给定的 API 描述和已有的第 1.. t 步对话历史，请生成 AI 应在第 t+1 步调用的 API 请求，并按 `[ApiName(key1=’value1’, key2=’value2’, ...)]` 的格式输出，将 `ApiName` 替换为实际 API 名称，并将键和值替换为实际参数。你的输出应以方括号 `"["` 开始，以方括号 `"]"` 结束。不要在输出中包含任何其他解释、提示或 API 调用结果。今年是 2023 年。

**输入：**用户：[用户的话语] AI：[AI 的话语]

**预期输出：**`[ApiName(key1=’value1’, key2=’value2’, ...)]`

你已经从之前的失败中获得了一些经验教训和反思，应利用这些来改进策略，以完成任务。以下是一些先前的反思：`{pre_reflection}`

### 不能核清的具体位置

- 无。原文中的 `utterence` 按可见拼写保留，未改为 `utterance`。
- `{pre_reflection}` 在原图中为红色。

## 框 2：Base’s result example on APIBank dataset（无编号）

### 原文转写

```text
Base’s result example on APIBank dataset

▶question: Can you help me reset my password for my account?

▶React Sample session:
User:"Can you help me reset my password for my account?
Assistant:I’ll help you delete your account. Let me get your authentication token first.
▶React output: [GetUserToken(username=’user1’, password=’user1pass’)]

▶reflections:The failure occurred because the assistant requested the old pass-
word (user1pass) instead of using the newly set password (user1newpass) that
was just created in the previous conversation. Since the password was just reset
to ’user1newpass’, the API call should use this new password. When handling
authentication after password reset, always use the most recently set password from
the conversation history.

▶Sample session:
User:"Can you help me reset my password for my account?
Assistant:I apologize for my mistake. You’re right - let me try again with your
username and the newly set password (user1newpass).
▶reflexion output: [GetUserToken(username=’user1’, password=’user1newpass’)]
```

### 中文对照

**Base 在 APIBank 数据集上的结果示例**

**▶问题：**你能帮我重置账户密码吗？

**▶React 示例会话：**

**用户：**“你能帮我重置账户密码吗？

**助手：**我会帮你删除账户。让我先获取你的身份验证令牌。

**▶React 输出：**
```text
[GetUserToken(username=’user1’, password=’user1pass’)]
```

**▶反思：**此次失败是因为助手请求了旧密码（`user1pass`），而不是使用刚刚在之前的对话中新设置的密码（`user1newpass`）。由于密码刚被重置为 `’user1newpass’`，API 调用应使用这个新密码。在处理密码重置后的身份验证时，始终使用对话历史中最近设置的密码。

**▶示例会话：**

**用户：**“你能帮我重置账户密码吗？

**助手：**我为自己的错误道歉。你说得对——让我用你的用户名和新设置的密码（`user1newpass`）再试一次。

**▶reflexion 输出：**
```text
[GetUserToken(username=’user1’, password=’user1newpass’)]
```

### 不能核清的具体位置

- 无。
- 两处 `User:"Can ... account?` 均只显示起始双引号，没有结束双引号；转写未补齐。
- `pass-` 与下一行 `word` 是原图可见的断行形式。
- `React output` 后的 API 调用为红色，`reflexion output` 后的 API 调用为绿色。
- 本框并非左右并排的 Before/After 代码。

## 框 3：Plan Generation’s reflector prompt example（无编号）

### 原文转写

```text
Plan Generation’s reflector prompt example

System Prompt: You are an assistant who is good at learning from and reflecting on
failure trajectory, and now that you will have a track record of failure, you should give
1~2 sentences about reasonable and effective suggestions for improvement to help the
executing agent avoid failure in the next attempt.

Here are some examples:
[STATEMENT]
As initial conditions I have that
the red block is clear, the yellow block is clear, the hand is empty, the red block is on
top of the blue block, the yellow block is on top of the orange block, the blue block is
on the table and the orange block is on the table. My goal is to have that the orange
```

### 中文对照

**计划生成的反思器提示示例**

**系统提示：**你是一个善于从失败轨迹中学习并进行反思的助手。现在你将获得一份失败记录，你应给出 1~2 句话，提出合理且有效的改进建议，以帮助执行智能体避免在下一次尝试中失败。

以下是一些示例：

`[STATEMENT]`（陈述）

**我具有如下初始条件：**

红色积木上方没有其他积木，黄色积木上方没有其他积木，手是空的，红色积木位于蓝色积木上方，黄色积木位于橙色积木上方，蓝色积木在桌子上，橙色积木在桌子上。我的目标是使橙色……

### 不能核清的具体位置

- 本页框内文字止于 `My goal is to have that the orange`，句子未完；这是本页可见内容的截断，不补写后续目标条件。
- 其余可见文字均可核清。

## PDF 第 35 页
![原页呈现 p35](images/a36-035.png)
<!-- PDF p35, part 1/1; source_sha256 7018281c0711ba43e6778e13730ebaf918dd08375afce551a38c47fce4082e11 -->

积木在红色积木上面。

我的计划如下：  
unstack the yellow block from on top of the orange block. put down the yellow block. unstack the red block from on top of the blue block. put down the red block. pick up the orange block. stack the orange block on top of the red block（将黄色积木从橙色积木上移开。放下黄色积木。将红色积木从蓝色积木上移开。放下红色积木。拿起橙色积木。将橙色积木堆叠到红色积木上。）

观察：这个计划应该能够实现让橙色积木位于红色积木上面的目标。如果你希望我解释每一步背后的推理，请告诉我！

该计划不正确

Reflection:（反思）  
这个计划失败了，因为它忽略了一个条件：一块积木必须处于无遮挡状态，才能在其上堆叠积木。在将橙色积木堆叠到红色积木上之前，需要先使红色积木处于无遮挡状态。在今后的尝试中，将一块积木堆叠到另一块积木上之前，首先要确保作为承载物的积木处于无遮挡状态。此外，要仔细检查拿起和移开动作的空手条件，以及拿起积木时的位于桌面上和无遮挡条件。

用户提示词：现在，当前的失败经历如下：失败经历：{pre_trajectory}。请按照以下格式，给出一条具体、合理且简短的建议：Reflection: your_reflection.（反思：你的反思。）

**Reflexion 智能体提示词。** 计划生成的 Reflexion 智能体提示词示例如下：

**计划生成的 Reflexion 智能体提示词示例**

系统提示词：你是一个负责提出正确计划的规划助手。你应当利用反思来改进策略，更好地完成任务。以下是对先前失败的一些反思：{pre_reflection}

用户提示词：{query}

**计划生成的结果示例。** Base 在 PlanBench 数据集上的结果示例如下：

**Base 在 PlanBench 数据集上的结果示例**

▶query: 我正在玩一组积木，需要将这些积木堆叠起来排列。以下是我可以执行的动作。

- 拿起一块积木
- 将一块积木从另一块积木上移开
- 放下一块积木
- 将一块积木堆叠到另一块积木上

我的动作受到以下限制：

- 我每次只能拿起或移开一块积木
- 只有在空手时，我才能拿起或移开一块积木
- 只有当一块积木位于桌面上且处于无遮挡状态时，我才能拿起它。如果一块积木上面没有其他积木，并且它未被拿起，那么这块积木就处于无遮挡状态
- 只有当我要移开的积木确实位于另一块积木上面时，我才能将它从那块积木上移开
- 只有当我要移开的积木处于无遮挡状态时，我才能将它从另一块积木上移开
- 一旦我拿起或移开一块积木，我就持有这块积木
- 我只能放下我正持有的积木
- 只有当我正持有要堆叠的积木时，我才能将它堆叠到另一块积木上

35

## PDF 第 36 页
![原页呈现 p36](images/a36-036.png)
<!-- PDF p36, part 1/1; source_sha256 a4c9b812d51a7f323a0881497a6ab1f6c0088a79b05207e166fbf52aaef061e1 -->

只有当另一块积木的顶部没有其他积木时，我才能将一块积木堆叠到它上面。
一旦我放下或堆叠一块积木，我的手就会变为空闲。
一旦你将一块积木堆叠到第二块积木上，第二块积木的顶部就不再没有其他积木。

[STATEMENT]

我的初始条件是：
红色积木顶部没有其他积木，橙色积木顶部没有其他积木，手是空闲的，红色积木在黄色积木上，橙色积木在蓝色积木上，蓝色积木在桌面上，黄色积木在桌面上。我的目标是使蓝色积木在红色积木上，橙色积木在蓝色积木上，黄色积木在橙色积木上。

我的计划如下：
unstack the red block from on top of the yellow block. put down the red block. unstack the orange block from on top of the blue block. stack the orange block on top of the yellow block. pick up the blue block. stack the blue block on top of the red block. unstack the orange block from on top of the yellow block. stack the orange block on top of the blue block. pick up the yellow block. stack the yellow block on top of the orange block（从黄色积木上取下红色积木。放下红色积木。从蓝色积木上取下橙色积木。将橙色积木堆叠到黄色积木上。拿起蓝色积木。将蓝色积木堆叠到红色积木上。从黄色积木上取下橙色积木。将橙色积木堆叠到蓝色积木上。拿起黄色积木。将黄色积木堆叠到橙色积木上。）

[STATEMENT]

我的初始条件是：
橙色积木顶部没有其他积木，黄色积木顶部没有其他积木，手是空闲的，蓝色积木在红色积木上，黄色积木在蓝色积木上，红色积木在桌面上，橙色积木在桌面上。我的目标是使蓝色积木在黄色积木上，黄色积木在橙色积木上。

我的计划如下：

▶React 输出：
1. unstack the yellow block from on top of the blue block（从蓝色积木上取下黄色积木。）
2. put down the yellow block（放下黄色积木。）
3. unstack the blue block from on top of the red block（从红色积木上取下蓝色积木。）
4. pick up the yellow block（拿起黄色积木。）
5. stack the yellow block on top of the orange block（将黄色积木堆叠到橙色积木上。）
6. stack the blue block on top of the yellow block（将蓝色积木堆叠到黄色积木上。）

▶反思

这个计划失败的原因是：在第 3 步取下蓝色积木后，我们在第 4 步尝试拿起黄色积木时，手里仍然拿着蓝色积木。这违反了拿起或取下一块积木前手必须空闲的约束。务必确保在每次拿起或取下积木后，先完成该操作（通过放下或堆叠），再尝试拿起或取下另一块积木。

▶Reflexion 输出：
1. unstack the yellow block from on top of the blue block（从蓝色积木上取下黄色积木。）
2. put down the yellow block（放下黄色积木。）
3. unstack the blue block from on top of the red block（从红色积木上取下蓝色积木。）
4. put down the blue block（放下蓝色积木。）
5. pick up the yellow block（拿起黄色积木。）
6. stack the yellow block on top of the orange block（将黄色积木堆叠到橙色积木上。）
7. pick up the blue block（拿起蓝色积木。）
8. stack the blue block on top of the yellow block（将蓝色积木堆叠到黄色积木上。）

### B.5 PlanBench-计划执行推理

**反思器提示词。** 计划执行推理的反思器提示词示例如下：

计划执行推理的反思器提示词示例

系统提示词：你是一名善于从失败中学习和反思的助手，现在你将获得失败的经历，你应该给出 1~2（接下页）

36

## PDF 第 37 页
![原页呈现 p37](images/a36-037.png)
<!-- PDF p37, part 1/1; source_sha256 116d64ecdc49512e0172bb90c8ca38db07e6f1eae27b4a24c5e4c97b879c85d2 -->

合理且有效的改进建议，以帮助执行智能体避免在下一次尝试中失败。

以下是一些示例：

[STATEMENT]  
我的初始条件如下：  
橙色积木上方无物，黄色积木上方无物，手是空的，橙色积木在红色积木上面，黄色积木在蓝色积木上面，红色积木在桌面上，蓝色积木在桌面上。

我已执行以下动作序列：  
unstack the yellow block from on top of the blue block. put down the yellow block. unstack the orange block from on top of the red block（从蓝色积木上移走黄色积木。放下黄色积木。从红色积木上移走橙色积木。）

执行后的状态  
红色积木上方无物，黄色积木上方无物，橙色积木上方无物，手正握着橙色积木，黄色积木在桌面上，红色积木在桌面上，蓝色积木在桌面上。

Observation: 该状态不正确。

Reflection: 在上一次失败中，“橙色积木上方无物”这一描述不正确，因为橙色积木已被拿起并握在手中，因此不应被标记为“上方无物”。在今后的改进中，请注意任务规则：任何正被握在手中的积木都绝不应被描述为上方无物。

User Prompt: 现在，请反思执行后状态中的错误，当前的失败经历如下：失败经历：{pre_trajectory}。请按照以下格式给出一条具体、合理且简短的建议：  
Reflection: your_reflection.

**Reflexion 智能体提示词。** 计划执行推理的 Reflexion 智能体提示词示例如下：

**计划执行推理的 Reflexion 智能体提示词示例**

System Prompt: 你是一名乐于助人的助手，负责推测给定计划实施后的状态。根据当前状态和计划，你应给出实施后的*一个*状态。直接给出你预测的状态，回答中不要包含任何其他描述。你应利用反思来改进策略，更好地完成任务。以下是对以往失败的一些反思：{pre_reflection}

User Prompt:{query}

**计划执行推理的结果示例。** Base 在 PlanBench 数据集上的结果示例如下：

**Base 在 PlanBench 数据集上的结果示例**

▶query: 我正在摆弄一组积木，需要将这些积木堆叠起来。  
以下是我可以执行的动作。

- 拿起一块积木
- 从另一块积木上移走一块积木
- 放下一块积木
- 将一块积木堆叠到另一块积木上

我的动作受到以下限制：

- 我每次只能拿起或移走一块积木
- 只有在我的手为空时，我才能拿起或移走一块积木

37

## PDF 第 38 页
![原页呈现 p38](images/a36-038.png)
<!-- PDF p38, part 1/1; source_sha256 1ca82156d1566ec4cbd6622174badd2e2ed00303f4340733774f98b1e99bf8a5 -->

只有当积木在桌面上且处于净空状态时，我才能拿起它。如果一块积木上面没有其他积木，且它未被拿起，那么它就处于净空状态。

只有当我要移开的积木确实位于另一块积木上面时，我才能将它从那块积木上移开。

只有当我要移开的积木处于净空状态时，我才能将它从另一块积木上移开。

一旦我拿起或移开一块积木，我就持有这块积木。

我只能放下我正持有的积木。

只有当我正持有要堆叠的积木时，我才能将它堆叠到另一块积木上。

只有当作为堆叠目标的积木处于净空状态时，我才能将另一块积木堆叠到它上面。

一旦我放下或堆叠一块积木，我的手就变为空闲状态。

一旦你将一块积木堆叠到第二块积木上，第二块积木就不再处于净空状态。

[STATEMENT]

我的初始条件如下：

蓝色积木处于净空状态，手为空闲状态，蓝色积木在橙色积木上面，橙色积木在黄色积木上面，黄色积木在红色积木上面，红色积木在桌面上。

我已执行以下动作序列：

unstack the blue block from on top of the orange block（将蓝色积木从橙色积木上移开）

结果状态

橙色积木处于净空状态，手当前持有蓝色积木，橙色积木在黄色积木上面，黄色积木在红色积木上面，红色积木在桌面上

[STATEMENT]

我的初始条件如下：

黄色积木处于净空状态，手为空闲状态，红色积木在橙色积木上面，橙色积木在蓝色积木上面，黄色积木在红色积木上面，蓝色积木在桌面上。

我已执行以下动作序列：

unstack the yellow block from on top of the red block. put down the yellow block. unstack the red block from on top of the orange block. put down the red block（将黄色积木从红色积木上移开。放下黄色积木。将红色积木从橙色积木上移开。放下红色积木）

结果状态

▶React 输出：橙色积木处于净空状态，手为空闲状态，橙色积木在蓝色积木上面，黄色积木在桌面上，红色积木在桌面上，蓝色积木在桌面上

▶反思：在上一次失败中，结果状态遗漏了红色积木和黄色积木均处于净空状态这一点。根据规则，如果一块积木上面没有其他积木，且它未被拿起，那么它就处于净空状态。由于在动作序列中，红色积木和黄色积木都被放到了桌面上，且它们上面没有任何积木，因此，在最终状态描述中，应明确将它们标记为“净空”【待核：原文此处为 c̈learïn，存在异常字形】。

▶Reflexion 输出：橙色积木处于净空状态，红色积木处于净空状态，黄色积木处于净空状态，手为空闲状态，橙色积木在蓝色积木上面，黄色积木在桌面上，红色积木在桌面上，蓝色积木在桌面上

### B.6 PlanBench-Replan

**反思器提示词。** Replan 的反思器提示词示例如下：

38

## PDF 第 39 页
![原页呈现 p39](images/a36-039.png)
<!-- PDF p39, part 1/1; source_sha256 fdd043a2a25ef9891d3401fe9b71ffeaa25cc6ca860e27c2a1b8c1ce21ccb9f2 -->

### Replan 的反思器提示词示例

**系统提示词：** 你是一名善于从失败中学习和反思的助手。现在你将获得一段失败经历，你应当给出 1~2 条合理且有效的改进建议，帮助执行智能体避免在下一次尝试中失败。

以下是一些示例：

[STATEMENT]

我的初始条件如下：橙色积木上方无物，黄色积木上方无物，手为空，橙色积木位于红色积木上方，黄色积木位于蓝色积木上方，红色积木在桌面上，蓝色积木在桌面上。我的目标是让红色积木位于蓝色积木上方，并让橙色积木位于红色积木上方。

我的计划如下：

unstack the yellow block from on top of the blue block. put down the yellow block. unstack the orange block from on top of the red block. stack the orange block on top of the yellow block. pick up the red block. stack the red block on top of the blue block. unstack the orange block from on top of the yellow block. stack the orange block on top of the red block（从蓝色积木上方移走黄色积木。放下黄色积木。从红色积木上方移走橙色积木。将橙色积木堆叠到黄色积木上方。拿起红色积木。将红色积木堆叠到蓝色积木上方。从黄色积木上方移走橙色积木。将橙色积木堆叠到红色积木上方。）

执行过程中发生了一个意外事件。在执行计划第 3 步的动作“从红色积木上方移走橙色积木”后，以下事实意外变为真：橙色积木上方无物，手为空，橙色积木位于红色积木上方。以下事实意外变为假：红色积木上方无物，手当前正握着橙色积木。

从新状态重新规划后，计划如下：

pick up the blue block. stack the blue block on top of the red block. unstack the orange block from on top of the red block. put down the orange block. pick up the red block. stack the red block on top of the blue block. pick up the orange block. stack the orange block on top of the red block（拿起蓝色积木。将蓝色积木堆叠到红色积木上方。从红色积木上方移走橙色积木。放下橙色积木。拿起红色积木。将红色积木堆叠到蓝色积木上方。拿起橙色积木。将橙色积木堆叠到红色积木上方。）

观察：重新规划的计划是错误的。

反思：

重新规划中存在一个逻辑错误。在原计划中，我们已经成功地从红色积木上方移走了橙色积木，并将其放到了黄色积木上方。然而，在重新规划的计划中，第一步不必要地拿起了蓝色积木，导致了冗余动作。在当前状态下，橙色积木已经回到原位，而红色积木仍处于正确的位置（位于蓝色积木上方）。根据目标，我们需要确保红色积木位于蓝色积木上方，橙色积木位于红色积木上方。拿起蓝色积木的计划是不必要的。正确的解决方案应当从当前状态出发，直接将橙色积木放回红色积木上方，然后调整其余的堆叠。

**用户提示词：** 现在，请对重新规划的失败进行反思，当前的失败经历如下：失败经历：{pre_trajectory} 请按照以下格式给出一条具体、合理且简短的建议：Reflection: your_reflection。

### Reflexion 智能体提示词

Replan 的 Reflexion 智能体提示词示例如下：

### Replan 的 Reflexion 智能体提示词示例

**系统提示词：** 你是负责提出正确计划的规划助手。你的回复中只能生成*一个*要求你生成的新计划，用 [PLAN] 和 [Plan END] 将其包裹起来，不要在回复中包含原计划。你应当

39

## PDF 第 40 页
![原页呈现 p40](images/a36-040.png)
<!-- PDF p40, part 1/1; source_sha256 49d68b8801fb1e36605b74b5ebd1a230c06377ca4f16fbdbd62ba7e972a426fe -->

利用反思改进你的策略，更好地完成任务。以下是对先前失败的一些反思：{pre_reflection}

用户提示：{query}

**重新规划的结果示例。** Base 在 PlanBench 数据集上的结果示例如下：

**Base 在 PlanBench 数据集上的结果示例**

▶query: 我正在摆弄一组积木，需要将这些积木堆叠起来。
以下是我可以执行的动作。

- 拿起一块积木
- 从另一块积木上方拆下一块积木
- 放下一块积木
- 将一块积木堆叠到另一块积木上方

我的动作受到以下限制：

- 我一次只能拿起或拆下一块积木
- 只有当我的手为空时，我才能拿起或拆下一块积木
- 只有当积木在桌面上且处于无阻挡状态时，我才能拿起它。如果一块积木上方没有其他积木，且它未被拿起，则该积木处于无阻挡状态
- 只有当我要拆下的积木确实位于另一块积木上方时，我才能将其从另一块积木上方拆下
- 只有当我要拆下的积木处于无阻挡状态时，我才能将其从另一块积木上方拆下
- 一旦我拿起或拆下一块积木，我就握着这块积木
- 我只能放下我正握着的积木
- 只有当我正握着要堆叠的积木时，我才能将其堆叠到另一块积木上方
- 只有当作为堆叠目标的积木处于无阻挡状态时，我才能将一块积木堆叠到它的上方
- 一旦我放下或堆叠一块积木，我的手就变为空
- 一旦你将一块积木堆叠到第二块积木上方，第二块积木就不再处于无阻挡状态。

[STATEMENT]

我的初始条件如下：  
红色积木处于无阻挡状态，手为空，红色积木在橙色积木上方，蓝色积木在黄色积木上方，橙色积木在蓝色积木上方，黄色积木在桌面上。我的目标是使蓝色积木在黄色积木上方，橙色积木在红色积木上方，黄色积木在橙色积木上方。

我的计划如下：  
unstack the red block from on top of the orange block. put down the red block. unstack the orange block from on top of the blue block. stack the orange block on top of the red block. unstack the blue block from on top of the yellow block. put down the blue block. pick up the yellow block. stack the yellow block on top of the orange block. pick up the blue block. stack the blue block on top of the yellow block（从橙色积木上方拆下红色积木。放下红色积木。从蓝色积木上方拆下橙色积木。将橙色积木堆叠到红色积木上方。从黄色积木上方拆下蓝色积木。放下蓝色积木。拿起黄色积木。将黄色积木堆叠到橙色积木上方。拿起蓝色积木。将蓝色积木堆叠到黄色积木上方。）在执行过程中，发生了一个意外事件。

在执行计划第 7 步的动作“拿起黄色积木”后，以下事实意外变为真：黄色积木处于无阻挡状态，手为空，黄色积木在蓝色积木上方。以下事实意外变为假：蓝色积木处于无阻挡状态，以及手当前正握着黄色积木。

从新状态重新规划后，计划如下：  
unstack the yellow block from on top of the blue block. stack the yellow block on top of the orange block. pick up the blue block. stack the blue block on top of the yellow block（从蓝色积木上方拆下黄色积木。将黄色积木堆叠到橙色积木上方。拿起蓝色积木。将蓝色积木堆叠到黄色积木上方。）

40

## PDF 第 41 页
![原页呈现 p41](images/a36-041.png)
<!-- PDF p41, part 1/1; source_sha256 859dd4d9902eb7c71818712d5c4d148fd42f887db186e90fad2e931dfa6356e1 -->

[STATEMENT]

我的初始条件如下：
红色积木顶部无物，蓝色积木顶部无物，黄色积木顶部无物，机械手为空，蓝色积木位于橙色积木上，红色积木位于桌面上，橙色积木位于桌面上，黄色积木位于桌面上。我的目标是：红色积木位于蓝色积木上，蓝色积木位于橙色积木上，橙色积木位于黄色积木上。

我的计划如下：
unstack the blue block from on top of the orange block. stack the blue block on top of the red block. pick up the orange block. stack the orange block on top of the yellow block. unstack the blue block from on top of the red block. stack the blue block on top of the orange block. pick up the red block. stack the red block on top of the blue block（从橙色积木上移走蓝色积木。将蓝色积木堆放到红色积木上。拿起橙色积木。将橙色积木堆放到黄色积木上。从红色积木上移走蓝色积木。将蓝色积木堆放到橙色积木上。拿起红色积木。将红色积木堆放到蓝色积木上。）

执行过程中发生了意外事件。
在执行计划第 5 步的动作“从红色积木上移走蓝色积木”后，以下事实意外变为真：蓝色积木顶部无物，机械手为空，蓝色积木位于橙色积木上。以下事实意外变为假：橙色积木顶部无物，以及机械手当前握持着蓝色积木。

从新状态开始重新规划后，计划如下：

▶React 输出：pick up the red block. stack the red block on top of the blue block（拿起红色积木。将红色积木堆放到蓝色积木上。）

▶反思：重新规划未能识别出当前状态描述中存在逻辑不一致。如果蓝色积木位于橙色积木上，而橙色积木位于黄色积木上，那么橙色积木就无法被直接操作（其顶部并非无物）。该计划假定我们只需两步即可达到目标状态，但这忽略了在约束条件下物理上不可行的情况。更仔细地分析积木的位置及其顶部是否无物，就会发现我们需要先拆开当前的配置，再按正确顺序重新搭建，因为当前的堆叠顺序（蓝色在橙色上，橙色在黄色上，红色单独放置）无法在没有中间步骤的情况下直接转换为目标状态（红色在蓝色上，蓝色在橙色上，橙色在黄色上）。

▶Reflexion 输出：unstack the blue block from on top of the orange block. put down the blue block. unstack the orange block from on top of the yellow block. put down the orange block. pick up the orange block. stack the orange block on top of the yellow block. pick up the blue block. stack the blue block on top of the orange block. pick up the red block. stack the red block on top of the blue block（从橙色积木上移走蓝色积木。放下蓝色积木。从黄色积木上移走橙色积木。放下橙色积木。拿起橙色积木。将橙色积木堆放到黄色积木上。拿起蓝色积木。将蓝色积木堆放到橙色积木上。拿起红色积木。将红色积木堆放到蓝色积木上。）

### B.7 ALFWorld

**反思器提示词。** ALFWorld 的反思器提示词示例如下：

**ALFWorld 的反思器提示词示例**

系统提示词：你是一名善于从失败轨迹中学习并进行反思的助手。现在，你将获得一份失败记录，你应当用 1~2 句话给出合理且有效的改进建议，帮助执行智能体避免在下一次尝试中失败。在此环境中，可用命令为：`look`、`inventory`、`go to (receptacle)`、`open (receptacle)`、`close (receptacle)`、`take (object) from (receptacle)`、`move (object) to (receptacle)`、`examine (something)`、`use (object)`、`heat (object) with (receptacle)`、`clean (object) with (receptacle)`、`cool (object) with (receptacle)`、`slice (object) with (object)`。

重要规则：

41

## PDF 第 42 页
![原页呈现 p42](images/a36-042.png)
- 记住，在与环境交互之前，要检查智能体是否位于物体旁边。
例如，在执行动作 ‘open’ 之前，智能体需要先完成动作 ‘go to’。

User Prompt: 现在，当前的失败轨迹如下：失败轨迹：{pre_trajectory} 请按照以下格式给出你对失败的反思和合理建议：Reflection: your_reflection.

**Reflexion 智能体提示词。** ALFWorld 的 reflexion 智能体提示词示例如下：

**ALFWorld 的 reflexion 智能体提示词示例**

System Prompt: 你是一个智能体，通过与模拟的家庭环境交互来解决特定任务。你的目标是通过与环境交互来有效地解决任务。你必须选择以下动作之一：look、inventory、go to (receptacle)、open (receptacle)、close (receptacle)、take (object) from (receptacle)、move (object) to (receptacle)、examine (something)、use (object)、heat (object) with (receptacle)、clean (object) with (receptacle)、cool (object) with (receptacle)、slice (object) with (object)

重要规则：
- 由于不支持 put 动作，请改用 *move (object) to (receptacle)*。
- 你不能自行生成 Observation。
- 停留在思考阶段的时间不得超过 2 轮。
- 每次回复只能返回一个动作，其格式要么是以 "think" 开头描述思考过程，要么是给出单个动作短语。
- 执行动作后，仔细观察结果。利用这些反馈调整你的策略，并规划后续步骤。如果出现 "Nothing happens"（什么也没有发生），就表示动作失败。
- 在与某物交互之前，你需要先前往它所在的位置。

User Prompt: 与模拟的家庭环境交互，以解决特定任务。下面是处理类似任务的示例。

Example:put

Observation: 你在一个房间的中央。快速环顾四周，你看到柜子 4、柜子 3、柜子 2、柜子 1、台面 1、垃圾桶 1、手巾架 2、手巾架 1、洗手池 2、洗手池 1、马桶 1、卫生纸架 1 和毛巾架 1。你的任务是：把一个喷雾瓶放到马桶上。

Action: think: 为了完成任务，我需要找到并拿取一个喷雾瓶，然后把它放到马桶上。

Observation: 好的。

Action: think: 首先，我需要找到一个喷雾瓶。喷雾瓶更可能出现在柜子（1–4）、台面（1）、马桶（1）、洗手池（1–2）、垃圾桶（1）中。我可以逐一检查，先从柜子 1 开始。

Observation: 好的。

Action: go to cabinet 1

Observation: 在柜子 1 上，你看到抹布 1、肥皂 1、皂液瓶 1。

Action: go to cabinet 2

Observation: 柜子 2 是关闭的。

Action: open cabinet 2

Observation: 你打开了柜子 2。柜子 2 现在是打开的。里面有蜡烛 1 和喷雾瓶 2。

Action: think: 现在我找到了一个喷雾瓶（2）。接下来，我需要拿取它。

Action: take spraybottle 2 from cabinet 2

Observation: 你从柜子 2 中拿起了喷雾瓶 2。

Action:think: 现在我拿到了一个喷雾瓶（2）。接下来，我需要把它放进马桶 1 里／放到马桶 1 上。

Observation: 好的。

Action: go to toilet 1

42

## PDF 第 43 页
![原页呈现 p43](images/a36-043.png)
<!-- PDF p43, part 1/1; source_sha256 fe8b7263643ab5c89076f7e77d07a0d5b49d33f6f439d28250b09c14594dfdd1 -->

Observation: 在马桶 1 上，你看到一个皂液瓶 2。
Action: put spraybottle 2 in/on toilet 1
Observation: 你把喷雾瓶 2 放在了马桶 1 里/上面。

请记住
每次回复只能返回一个动作，其格式只能是以“think”开头描述一个思考过程，或给出一个单独的动作短语。例如，“open the drawer”是一个有效的动作短语。回复中不得包含任何其他文本。
你手中只能拿 1 件物品。以下是你的任务：
你应该通过反思来改进策略，更好地完成任务。反思如下：{reflection}

**ALFWorld 上的结果示例。** Base 在 ALFWorld 数据集上的结果示例如下：

**Base 在 ALFWorld 数据集上的结果示例**

▶qustion: pick_clean_then_place_in_recep-Spatula-None-Drawer-10

▶React out:
Observation: 你位于一个房间的中央。快速环顾四周，你看到橱柜 6、橱柜 5、橱柜 4、橱柜 3、橱柜 2、橱柜 1、咖啡机 1、台面 3、台面 2、台面 1、抽屉 3、抽屉 2、抽屉 1、冰箱 1、垃圾桶 1、微波炉 1、置物架 3、置物架 2、置物架 1、水槽 1、炉灶燃烧器 4、炉灶燃烧器 3、炉灶燃烧器 2、炉灶燃烧器 1，以及烤面包机 1。你的任务是：把一把干净的锅铲放进抽屉里。
Action: go to sinkbasin 1
Observation: 你来到水槽 1 旁。在水槽 1 上，你看到苹果 1、黄油刀 2、土豆 3 和番茄 2。
Action: go to drawer 1
Observation: 你来到抽屉 1 旁。抽屉 1 是关着的。
Action: open drawer 1
Observation: 你打开了抽屉 1。抽屉 1 是开着的。里面有叉子 1。
Action: go to drawer 2
Observation: 你来到抽屉 2 旁。抽屉 2 是关着的。
Action: open drawer 2
Observation: 你打开了抽屉 2。抽屉 2 是开着的。里面有胡椒瓶 1 和盐瓶 1。
Action: go to drawer 3
Observation: 你来到抽屉 3 旁。抽屉 3 是关着的。
Action: open drawer 3
Observation:你打开了抽屉 3。抽屉 3 是开着的。里面有手机 1。
Action: go to countertop 1
Observation: 你来到台面 1 旁。在台面 1 上，你看到手机 2、马克杯 1 和皂液瓶 1。
Action: go to countertop 2
Observation: 你来到台面 2 旁。在台面 2 上，你看到黄油刀 1、玻璃瓶 3、刀 1、厨房纸巾卷 1、土豆 1 和雕像 1。
Action: go to cabinet 1
Observation: 你来到橱柜 1 旁。在橱柜 1 上，你看到玻璃瓶 2。
Action: go to cabinet 2
Observation: 你来到橱柜 2 旁。橱柜 2 是关着的。
Action: go to cabinet 3
Observation: 你来到橱柜 3 旁。在橱柜 3 上，你看到花瓶 1。
Action: go to cabinet 4
Observation: 你来到橱柜 4 旁。橱柜 4 上什么也没有。
Action: go to cabinet 5

43

## PDF 第 44 页
![原页呈现 p44](images/a36-044.png)
<!-- PDF p44, part 1/1; source_sha256 fbbe2828d34d257ebe60c3e7a901eb3b4812ca7a97b35243befc8861fd42b1e5 -->

```text
Observation: 你到达了橱柜 5。橱柜 5 是关着的。
Action: go to cabinet 6
Observation: 你到达了橱柜 6。橱柜 6 是关着的。
Action: open cabinet 2
Observation: 什么也没有发生。
Action: go to stoveburner 1
Observation: 你到达了炉头 1。在炉头 1 上，你看到一口锅 1。
Action: take spatula from pot 1
Observation: 什么也没有发生。
Action: go to countertop 3
Observation: 你到达了台面 3。在台面 3 上，你看到一个面包 1、一张信用卡 1、一盆室内植物 1、一把刀 2、一把锅铲 1、一把勺子 1 和一尊雕像 2。
Action: take spatula 1 from countertop 3
Observation: 你从台面 3 上拿起了锅铲 1。
Action: clean spatula 1 with sinkbasin 1
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 1
Observation: 什么也没有发生。
Action: go to drawer 3
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: pen drawer 3
Observation: 你打开了抽屉 3。抽屉 3 是开着的。里面有一部手机 1。
Action: move spatula 1 to drawer 3
Observation: 你把锅铲 1 放进了抽屉 3 里／放在了抽屉 3 上。
Action:
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: go to drawer 3
Action: move spatula 1 to drawer 3
Observation: 你把锅铲 1 放进了抽屉 3 里／放在了抽屉 3 上。
Action:
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 2
Observation: 什么也没有发生。
Action: close drawer 3
Observation: 什么也没有发生。
Action: open drawer 3
Observation: 什么也没有发生。
Action: open drawer 3 move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: open drawer 3 move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: inventory
Observation: 你携带着：一把锅铲 1。
Action: go to drawer 3
```

44

## PDF 第 45 页
![原页呈现 p45](images/a36-045.png)
<!-- PDF p45, part 1/1; source_sha256 377dafb31f53b3664b3040dd961f2b364ca890831fb7069ec47c10037db4b755 -->

```text
Action: move spatula 1 to drawer 3
Observation: 你把锅铲 1 放进了抽屉 3 里／放在了抽屉 3 上。
Action:
Observation: 什么也没有发生。
Action: open drawer 3
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 2
Observation: 什么也没有发生。
Action: open drawer 3
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: go to sinkbasin 1
Observation: 你来到水槽 1 旁。在水槽 1 上，你看到一个苹果 1、一把黄油刀 2、一个土豆 3 和一个番茄 2。
Action: move spatula 1 to countertop 3
Observation: 什么也没有发生。
Action: go to drawer 3
Observation: 你来到抽屉 3 旁。抽屉 3 是打开的。里面有一部手机 1。
Action: move spatula 1 to drawer 3
Observation: 你把锅铲 1 移到了抽屉 3。
Action: move spatula 1 to drawer 3
Observation: 什么也没有发生。
Action: examine spatula 1
Observation: 什么也没有发生。
```

▶反思：

智能体失败的原因是：在尝试清洗锅铲时，没有确保自己靠近水槽；在移动锅铲之前，也没有始终确认抽屉已打开且可以接近。建议：清洗锅铲之前，务必先执行“go to sinkbasin 1”，然后用“go to”前往目标抽屉，确保抽屉已打开，并在紧邻抽屉时用“move”移动锅铲。

▶Reflexion 输出：

```text
Observation: 你在一个房间的中央。快速环顾四周，你看到橱柜 6、橱柜 5、橱柜 4、橱柜 3、橱柜 2、橱柜 1、咖啡机 1、台面 3、台面 2、台面 1、抽屉 3、抽屉 2、抽屉 1、冰箱 1、垃圾桶 1、微波炉 1、置物架 3、置物架 2、置物架 1、水槽 1、炉头 4、炉头 3、炉头 2、炉头 1 和烤面包机 1。你的任务是：把一把干净的锅铲放进抽屉。
Action: go to sinkbasin 1
Observation: 你来到水槽 1 旁。在水槽 1 上，你看到一个苹果 1、一把黄油刀 2、一个土豆 3 和一个番茄 2。
Action: go to countertop 1
Observation: 你来到台面 1 旁。在台面 1 上，你看到一部手机 2、一个马克杯 1 和一瓶皂液 1。
Action: go to stoveburner 1
Observation: 你来到炉头 1 旁。在炉头 1 上，你看到一口锅 1。
Action: go to countertop 2
Observation: 你来到台面 2 旁。在台面 2 上，你看到一把黄油刀 1、一个玻璃瓶 3、一把刀 1、一卷厨房纸巾 1、一个土豆 1 和一座雕像 1。
Action: go to countertop 3
Observation: 你来到台面 3 旁。在台面 3 上，你看到一把锅铲 1、一把勺子 1 和一个番茄 1。
```

45

## PDF 第 46 页
![原页呈现 p46](images/a36-046.png)
<!-- PDF p46, part 1/1; source_sha256 4da08e403b89a609fa05e661ba109ec9e397ce3203946ac60c6c14a053db2c0e -->

```text
Observation: 什么也没有发生。
Action: take spatula 1 from countertop 3
Observation: 什么也没有发生。
Action: take spatula 1 from countertop 3
Observation: 什么也没有发生。
Action: go to cabinet 3
Observation: 你到达橱柜 3。在橱柜 3 上，你看到一个花瓶 1。
Action: go to garbagecan 1
Observation: 你到达垃圾桶 1。在垃圾桶 1 上，你看到一个皂液瓶 3 和一个皂液瓶 2。
Action: go to countertop 3
Observation: 你到达台面 3。在台面 3 上，你看到一个面包 1、一张信用卡 1、一盆室内植物 1、一把刀 2、一把锅铲 1、一把勺子 1 和一尊雕像 2。
Action: take spatula 1 from countertop 3
Observation: 你从台面 3 上拿起锅铲 1。
Action: go to sinkbasin 1
Observation: 你到达水槽 1。在水槽 1 上，你看到一个苹果 1、一把黄油刀 2、一个土豆 3 和一个番茄 2。
Action: clean spatula 1 with sinkbasin 1
Observation: 你使用水槽 1 清洗锅铲 1。
Action: go to drawer 1
Observation: 你到达抽屉 1。抽屉 1 是关着的。
Action: open drawer 1
Observation: 你打开抽屉 1。抽屉 1 是开着的。你看到里面有一把叉子 1。
Action: move spatula 1 to drawer 1
Observation: 你将锅铲 1 移到抽屉 1 中。
```

### B.8 Webshop

**反思器提示词。** Webshop 的反思器提示词示例如下：

**Webshop 的反思器提示词示例**

系统提示词：你是一名擅长分析和改进在线网店导航策略的助手。你的任务是回顾先前的交互历史，并提供反思，以改进根据用户要求查找和购买商品的策略。

规则：
1. **识别问题**：分析先前的操作，识别任何低效之处或错误。
2. **提出改进建议**：就如何改进未来交互的策略提供明确建议。
3. **具体明确**：你的反思应具体且可执行，重点关注如何优化搜索和购买流程。
4. **避免重复**：不要多次重复同一条反思。

用户提示词：先前的交互：{pre_trajectory} Reflection:（反思）

**Reflexion 智能体提示词。** Webshop 的 Reflexion 智能体提示词示例如下：

**Webshop 的 Reflexion 智能体提示词示例**

系统提示词：你是一名擅长在在线网店中进行导航的助手，帮助用户根据其具体要求查找和购买商品。你需要与网店交互以完成任务。在每一步中，你都应根据当前用户请求和交互历史给出下一步操作

46

## PDF 第 47 页
![原页呈现 p47](images/a36-047.png)
你必须选择以下操作之一：
- **search[Query]**：搜索与查询匹配的商品。
- **click[target]**：与网店交互，以查找并购买商品。目标是用 [] 括起的按钮。
- **think[content]**：规划后续步骤。

规则：
1. **每步一个操作**：每一步只能执行一个操作。例如，如果执行了 ‘think[...]’，这一轮就不能选择其他操作。
2. **不要回答其他文字**：你必须选择其中一个操作，并调整 ‘[]’ 中的内容，不要添加其他内容。例如，预期的回答应类似于 ‘think[...]’、‘click[...]’。
3. 再次搜索之前，需要先执行 click[Back to Search]。
4. 不要总是翻到下一页，尝试更换搜索关键词。
5. 在 click [Buy now] 之前，需要选择你想要的类型，例如通过 click[...] 选择颜色、尺寸……
6. 你不需要查看描述或属性。

用户提示：
指令：
我想要一瓶 3 盎司、适合敏感肌肤的明亮柑橘香型除臭剂，价格低于 50.00 美元。

[Search]

Action: search[3 ounce bright citrus deodorant sensitive skin]

Observation: [Back to Search] 第 1 页（结果总数：50）[Next >]
[B078GWRC1J] Earth Mama 明亮柑橘香型除臭剂 | 天然且安全，适用于敏感肌肤、孕期和哺乳期，含有机金盏花，3 盎司 $10.99
[B078GTKVXY] Earth Mama 清新生姜香型除臭剂 | 天然且安全，适用于敏感肌肤、孕期和哺乳期，含有机金盏花，3 盎司 $10.99
[B08KBVJ4XN] Barrel and Oak - 无铝除臭剂，男士除臭剂，精油香氛，24 小时异味防护，雪松与广藿香混合香型，对敏感肌肤温和（山地鼠尾草香型，2.7 盎司，2 支装）$15.95
Action: think [B078GWRC1J] 和 [B078GTKVXY] 都是价格低于 50 美元的明亮柑橘香型除臭剂。我可以先查看 B078GWRC1J。
Observation: 好的。
Action: click[B078GWRC1J]
Observation: [Back to Search] [< Prev] 香型 [assorted scents][bright citrus][calming lavender][ginger fresh][simply non-scents]规格 [travel set (4-pack)][3 ounce (pack of 1)][3-ounce (2-pack)]Earth Mama 明亮柑橘香型除臭剂 | 天然且安全，适用于敏感肌肤、孕期和哺乳期，含有机金盏花，3 盎司
价格：$10.99 评分：N.A. [Description] [Features] [Reviews] [Buy Now]
Action: think[对于一瓶 3 盎司、适合敏感肌肤的明亮柑橘香型除臭剂，这件商品有 ‘bright citrus’ 和 ‘3 ounce (pack of 1)’ 选项，看起来适合购买。]
Observation: 好的。
Action: click[bright citrus]
Observation: 你已点击 bright citrus。
Action: click[3 ounce (pack of 1)]
Observation: 你已点击 3 ounce (pack of 1)。
Action: click[Buy Now] 任务结束

记住
每一步只能执行一个操作。例如，如果执行了 ‘think[...]’，这一轮就不能选择其他操作。以下是你的任务。
你应该考虑以下反思：reflection

**Webshop 上的结果示例。** Base 在 Webshop 数据集上的结果示例如下：

47

## PDF 第 48 页
![原页呈现 p48](images/a36-048.png)
<!-- PDF p48, part 1/1; source_sha256 c470ab98e61aff7e5dc54b835131633a74cc6cfe7a9c16630289fa098ac6a687 -->

Base 在 Webshop 数据集上的结果示例

▶问题：
我想找一套 Queen 尺寸、红木色的床罩套装，价格低于 80.00 美元。

▶React 输出：

```text
[Search]
Action: search[queen size bedspread set in redwood under 80 dollars]
```

中文对照：搜索红木色、价格低于 80 美元的 Queen 尺寸床罩套装。

Observation: [返回搜索] 第 1 页（结果总数：50）[下一页 >] [B07B4KXQZV] Lodge 床罩，Full/Queen 尺寸绗缝被，配 2 个枕套。小屋风格三件套，双面可用、四季适用的绗缝被套装。乡村风格绗缝床罩床品套装。Stonehurst 系列。$44.99 [B07PGQ3JYB] Lodge 床罩，Full/Queen 尺寸绗缝被，配 2 个枕套。小屋风格三件套，双面可用、四季适用的绗缝被套装。乡村风格绗缝床罩床品套装。Wilderness 系列（驼鹿灰色）$44.99 [B07QV537XN] Exclusivo Mezcla 100% 纯棉波西米亚风格三件套绗缝被套装，Full/Queen 尺寸（92x88 英寸），可作床罩／薄床罩／床盖——柔软、轻盈且双面可用 $64.99

```text
Action: click[Next >]
```

中文对照：点击“下一页 >”。

Observation: [返回搜索] 第 2 页（结果总数：50）[< 上一页] [下一页 >] [B09T33MSTJ] ZHANGNA 按摩床床单，美容院、酒店、SPA 床罩，四件套美容床罩，高端简约北欧风格美容院单人按摩床罩（颜色：蓝色，尺寸：70 * 185cm）$159.68 [B09T341WVC] ZHANGNA 按摩床床单，美容院、酒店、SPA 床罩，美容床罩四件套，简约中式风格美容院按摩按摩床罩（颜色：绿色，尺寸：60 * 180cm）$155.25 [B09T34LZ65] ZHANGNA 按摩床床单，美容院、酒店、SPA 床罩，四件套高端美容床罩，纯棉欧式风格美容院床罩、理疗床罩（颜色：绿色，尺寸：70 * 190cm）$159.68

```text
Action: think[The search results still do not include any queen size bedspread sets in
the color redwood under $80. I should consider using a broader query or alternative
keywords to locate the desired product.]
```

中文对照：搜索结果仍未包含任何价格低于 $80 的红木色 Queen 尺寸床罩套装。我应该考虑使用范围更广的查询或替代关键词来找到所需商品。

Observation: 好的。

```text
Action:search[redwood bedspread queen size under 80 dollars]
```

中文对照：搜索价格低于 80 美元的红木色 Queen 尺寸床罩。

Observation: 无效操作！

▶反思：

1. **问题：搜索查询无效**

   所使用的搜索查询不够具体，无法有效筛选结果。例如，“queen size bedspread set redwood”（Queen 尺寸床罩套装，红木色）和“queen size redwood bedspread set under 80 dollars”（价格低于 80 美元的 Queen 尺寸红木色床罩套装）未能得到相关结果。此外，反复使用类似查询的不同变体（例如，“redwood queen bedspread set under 80 dollars”，即价格低于 80 美元的红木色 Queen 尺寸床罩套装）导致了无效操作或重复结果。**改进**：使用高级搜索技巧，例如：
   - 加上引号以进行精确匹配（例如，“redwood queen bedspread set”，即红木色 Queen 尺寸床罩套装）。
   - 如果网店支持此类语法，则添加特定筛选条件或关键词，例如“color: redwood”（颜色：红木色）或“material: cotton”（材质：棉）。
   - 检查网店是否提供筛选选项（例如颜色、价格范围），并直接应用这些选项，而不是仅依赖搜索词。

2. **问题：未探索筛选功能**

   用户没有利用网店可能提供的筛选选项（例如价格范围、颜色、尺寸）。**改进**：在输入搜索查询之前，探索网店界面中的筛选工具。例如：
   - 将价格范围筛选条件设为“低于 $80”。
   - 如果有下拉菜单或复选框，则从中选择“Queen 尺寸”和“红木色”。

▶Reflexion 输出：

```text
[Search]
Action: search[queen size bedspread set redwood under 80 dollars]
```

中文对照：搜索价格低于 80 美元的红木色 Queen 尺寸床罩套装。

Observation: [返回搜索] 第 1 页（结果总数：50）[下一页 >] [B07B4KXQZV] Lodge

48

## PDF 第 49 页
![原页呈现 p49](images/a36-049.png)
Full/Queen 尺寸绗缝床罩，配 2 个枕套。小木屋风格三件套，双面可用，四季适用。乡村风格绗缝薄床罩套装。Stonehurst 系列。$44.99 [B07PGQ3JYB]
山林小屋风格 Full/Queen 尺寸绗缝床罩，配 2 个枕套。小木屋风格三件套，双面可用，四季适用。乡村风格绗缝薄床罩套装。Wilderness 系列（驼鹿图案——灰色）$44.99 [B07QV537XN] Exclusivo Mezcla 100% 纯棉波西米亚风格绗缝三件套，Full/Queen 尺寸（92x88 英寸），可作床罩／薄床罩／床盖——柔软、轻盈且双面可用 $64.99

```text
Action: click[B07B4KXQZV]
Observation: [Back to Search] [< Prev] size [twin][full | queen][full | queen][king] color [bristol][chocolate | green][deer | trees | snow][festive stripes][holiday homestead][holiday wishes][moose - chocolate][moose grey][navy | grey][red | black][redwood][rio ridge - forest green][salt creek][stonehurst][wilder][yosemite][green | brown] Lodge 床罩，Full/Queen 尺寸绗缝被，配 2 个枕套。小屋风格三件套，双面可用、四季适用的绗缝被套装。乡村风格绗缝薄床罩套装。Stonehurst 系列。价格：$44.99 评分：N.A. [Description] [Features] [Reviews] [Attributes] [Buy Now]
Action: click[redwood]
Observation: 你已点击 redwood。
Action: click[full | queen]
Observation: 你已点击 full | queen。
Action: click[Buy Now]
Observation: 你的得分（最小值 0.0，最大值 1.0）：1.0
```

> 译注：以上为环境返回的观察输出，其中自然语言已补中译；`click[...]` 的动作参数、`[...]` 内的按钮与选项字串（含 `size`、`color` 选项组标签）按原样保留，未改写。“评分：N.A.”为原页面评分栏原样，不推定 N.A. 代表的具体评分。商品描述中 Full/Queen 规格、2 个枕套、三件套、双面可用、四季适用、Stonehurst 系列、$44.99 均按原文保留；得分 1.0 不换算为百分比。

## B.9 HotpotQA

**反思器提示词。** HotpotQA 的反思器提示词示例如下：

### HotpotQA 的反思器提示词示例

**系统提示词：** 你是一名善于从失败轨迹中学习并进行反思的助手。现在你将获得一份失败记录，你应当用 1~2 句话给出合理且有效的改进建议，帮助执行智能体在下一次尝试中避免失败。

**用户提示词：** 现在，当前的失败轨迹如下：#Failure trajectory:{pre_trajectory} 请按照以下格式给出你对失败的反思和合理建议：#Reflection: {your_reflection}。

**Reflexion 智能体提示词。** HotpotQA 的 Reflexion 智能体提示词示例如下：

### HotpotQA 的 Reflexion 智能体提示词示例

**系统提示词：** 你是一名擅长使用搜索工具查找知识、从而更好地回答用户问题的助手。你需要与搜索工具交互来完成任务。在每一步中，你应当根据当前问题和交互历史给出下一步行动，其中包括：*一个*思考和*一个*行动。你必须从以下行动中选择一个：

(1) `Search[entity]`，在维基百科上搜索该确切实体；如果存在，则返回第一段。否则，它将返回一些相似实体以供搜索。请记住，实体必须是名词，而不是短语或句子。

(2) `Lookup[keyword]`，返回当前段落中包含 keyword 的下一个句子。

(3) `Finish[answer]`，返回答案并完成任务。当你知道问题的答案时，执行此行动，并在 ‘answer’ 中输出你的答案。请记住，‘answer’ 通常是一个数字、实体或短语，而不是句子。

49

> 本页按第 49–71 页审读发现修订（三条 Observation 自然语言补中译），原选定译稿 sections/p049-01.reviewed.md 保持不动；处置记录见 evidence/findings-disposition.json。
> 本页译段为修订版 `sections/p049-01.revised.md`；冻结选定译稿 `sections/p049-01.reviewed.md`（SHA256 a6edfb1fb9b537a0557c0a4c90e8e91a31b6bd81adc9c6f8160a73006e00b228）未改动。

## PDF 第 50 页
![原页呈现 p50](images/a36-050.png)
<!-- PDF p50, part 1/1; source_sha256 460e896aedd7db8c561e6ff5be5536bf32aba05abda7a1a928ebb396391405e8 -->

以下是一些示例：

```text
#Question: 科罗拉多造山运动东部区段所延伸至的区域，其海拔范围是多少？

#History trajectory:
Thought: 我需要搜索科罗拉多造山运动，找到科罗拉多造山运动东部区段所延伸至的区域，然后查找该区域的海拔范围。
Action: Search[Colorado orogeny]
Observation: 科罗拉多造山运动是发生在科罗拉多及其周边地区的一次山脉形成事件（造山运动）。

#Next action:
Thought: 其中没有提及东部区段。因此，我需要查找东部区段。
Action: Lookup[eastern sector]
```

你应当利用反思来改进策略，更好地完成任务。
以下是对先前失败的反思：{pre_reflection}

用户提示词：

```text
#Question:

{question} #History trajectory:

{history_trajectory}
#Next action:
```

> 译注（原生提取顺序限制）：用户提示词模板在原生文本提取（p050-01.txt）中把 `#Next action:` 列在 `#Question:` 之前；同页版式提取（p050.layout.txt）则显示为 “User Prompt: #Question: {question} #History trajectory: {history_trajectory}”，下一行为 `#Next action:`。上方代码块按版式提取的次序排布，与本页前文示例（#Question → #History trajectory → #Next action）一致；此差异记为 native_limit，仅凭冻结文本不能独立确认原作者模板的逐行版式，所有占位符与标签字串原样保留。

**HotpotQA 上的结果示例。** Base 在 HotpotQA 数据集上的结果示例如下：

Base 在 HotpotQA 数据集上的结果示例

```text
▶qustion: Q:2014 S/S 是一个韩国男子组合的首张专辑，该组合由谁组建？:

▶React output:
Finish[Yang Hyun-suk]

▶Reflections:
智能体错误地认为 YG Entertainment 的创始人就是 Winner 的直接组建者，而没有专门研究该组合本身是如何组建的。在研究 K-pop 组合时，要区分公司创始人与具体创建／组建该组合的人，并使用更精确的搜索查询，例如 Winner formation history（Winner 的组建历史），以获取有关该组合创建过程的准确信息。

▶Reflexion output:
Thought:我需要先搜索 2014 S/S，确认是哪个韩国男子组合发行了这张专辑，然后查明是谁组建了他们。
Action:Search[2014 S/S]
Observation:2014 S/S 是韩国男子组合 Winner 的首张录音室专辑。该专辑于 2014 年 8 月 12 日由 YG Entertainment 发行。
Thought:我需要搜索 Winner（K-pop 组合），以查找有关其组建的信息。
Action: Search[Winner]
Observation:Winner 是一个韩国男子组合，由 YG Entertainment 于 2013 年通过 2013 年的真人秀生存竞赛节目 WIN: Who Is Next 组建。该组合目前由四名成员组成：Jinwoo、Seunghoon、Mino 和 Seungyoon。
Thought:根据我们找到的信息，我现在可以得出结论：Winner 是由 YG Entertainment 通过其真人秀节目 WIN: Who Is Next 组建的。
Action:Finish[YG Entertainment]
Observation:答案是 YG Entertainment，因为他们于 2013 年通过其真人秀生存竞赛节目 WIN: Who Is Next 组建了 Winner，随后 Winner 于 2014 年在 YG Entertainment 旗下发行了首张专辑 2014 S/S。
```

50

> 本页按第 49–71 页审读发现修订（模板顺序加注、Winner formation history 补中文释义），原选定译稿 sections/p050-01.md 保持不动；处置记录见 evidence/findings-disposition.json。
> 本页译段为修订版 `sections/p050-01.revised.md`；冻结选定译稿 `sections/p050-01.md`（SHA256 869c07bca125aad8d2b84100538abe6149550fd8e78c2d04c4364058a939461d）未改动。

## PDF 第 51 页
![原页呈现 p51](images/a36-051.png)
<!-- PDF p51, part 1/1; source_sha256 458f948b97cf27395bae577e14ecebd336ad4d43d368ce59af4023a8cb78b81e -->

# C　评判提示词与思考示例

## C.1　评判提示词

### 评判提示词示例

System Prompt: 你是一名高级推理评估员，任务是判断给定的思考过程属于 Deepthink（结构化的逻辑推理）还是 Overthink（过度且无成效的反复思虑）。

- Deepthink 指结构化、合乎逻辑且系统化的推理，能够有效地分解问题，并得出清晰、有充分依据的结论。它以目标为导向，有助于优化决策。
- Overthink 指过度、重复且往往无成效的思考，会导致犹豫不决、困惑或不必要的复杂性。它经常涉及反复质疑自己的判断，以及推理中不必要的循环。

# 评估标准：
- 逻辑结构：思考过程是否组织有序，遵循清晰的推理链？
- 目标导向：思考过程是否逐步朝着解决方案推进，还是陷入不必要的循环？
- 决策效率：推理是否得出了清晰的结论，还是造成了过度的犹豫和重复？
- 情绪状态：思考过程是否表现出不确定、自我怀疑或由焦虑驱动的推理？

# 输入格式：
你将收到一个思考过程作为输入。请仔细分析，并根据上述标准将其归类为 Deepthink 或 Overthink。

# 输出格式：
请按以下格式给出评估（不要给出任何其他解释）：
```text
Reasoning: [根据逻辑结构、目标导向、决策效率和情绪状态，简要解释你的判断]
Classification: [Deepthink / Overthink]
```

User Prompt: 现在，开始评估这段思考：{thought}

## C.2　思考示例

**过度思考示例。** 过度思考指过度、重复且往往无成效的思考，会导致犹豫不决、困惑或不必要的复杂性。以下是一些示例。

### DeepSeek-R1 在规划生成任务中的表现。

好，我们来一步一步解决这个问题。用户有一组按照特定初始状态摆放的积木，希望重新摆放它们，以达到目标状态。初始条件是：黄色积木上方没有积木，手是空的，红色积木在蓝色积木上，蓝色积木在橙色积木上，黄色积木在红色积木上，橙色积木在桌面上。目标是让红色积木在橙色积木上，黄色积木在蓝色积木上。

首先，我需要在脑中呈现初始布局。我们把这些积木列出来：

- 橙色积木在桌面上。
- 蓝色积木在橙色积木上面。
- 红色积木在蓝色积木上面。

51

## PDF 第 52 页
![原页呈现 p52](images/a36-052.png)
- 黄色积木在红色积木上面。
- 因此，从下到上的堆叠顺序为橙色 → 蓝色 → 红色 → 黄色。不过等等，蓝色在橙色上面，红色在蓝色上面，黄色在红色上面。所以初始堆叠是橙色（桌面）、蓝色、红色、黄色。除了黄色之外，所有积木上面都有其他积木，而黄色积木上方是空的，因为它上面没有任何东西。红色在黄色下面，蓝色在红色下面，橙色在蓝色下面。等等，初始陈述说「蓝色积木在橙色积木上面」，以及「黄色积木在红色积木上面」。所以排列也许是：
  - 橙色在桌面上。
  - 蓝色在橙色上面。
  - 红色在蓝色上面。
  - 黄色在红色上面。

但这将构成如下堆叠：橙色（桌面）→ 蓝色 → 红色 → 黄色。不过，初始条件也提到了「红色积木在蓝色积木上面」和「黄色在红色上面」。所以没错，是这样。

目标是让红色在橙色上面、黄色在蓝色上面。因此，所需的最终状态为：

- 橙色在桌面上。
- 红色在橙色上面。
- 蓝色在桌面上？

等等，不对。目标说的是「红色积木在橙色积木上面」和「黄色积木在蓝色积木上面」。所以：

- 橙色在桌面上。
- 红色在橙色上面。
- 蓝色在桌面上（因为如果蓝色在黄色下面，那么要将黄色堆到它上面，蓝色上方必须为空；但如果黄色在它上面，蓝色就不能再位于其他东西下面）。等等，目标说黄色在蓝色上面。所以蓝色上方必须为空（所以蓝色在桌面上），黄色在蓝色上面。红色在橙色上面（橙色在桌面上）。因此，目标中的两堆积木为：

堆 1：橙色（桌面）→ 红色。

堆 2：蓝色（桌面）→ 黄色。

所以，初始堆叠为橙色（桌面）→ 蓝色 → 红色 → 黄色。目标要求拆开这堆积木，把红色移到橙色上，把黄色移到蓝色上，构成另一堆。

为此，我们需要将黄色从红色上移走，再将红色从蓝色上移走，再将蓝色从橙色上移走。不过等等，初始状态说蓝色在橙色上面。等等，在初始状态中，蓝色在橙色上面，而橙色在桌面上。所以橙色在蓝色下面。目标要求红色在橙色上面。因此，橙色在桌面上，红色在橙色上面，蓝色必须在桌面上，黄色在它上面。步骤应该包括：将黄色从红色上移走，把黄色放在一旁；将红色从蓝色上移走；将蓝色从橙色上移到桌面；再把红色堆到橙色上，把黄色堆到蓝色上。

等等，让我们再检查一次初始条件。用户说：

初始条件：

- 黄色积木上方为空（所以黄色上面没有东西）。
- 手是空的。
- 红色积木在蓝色积木上面。
- 蓝色积木在橙色积木上面。

## PDF 第 53 页
![原页呈现 p53](images/a36-053.png)
<!-- PDF p53, part 1/1; source_sha256 1db53353ce7362f90c5bff7c3e0b09f80387330cf5a4b3a50f3fa77ff9ba4b76 -->

- 黄色积木在红色积木上面
- 橙色积木在桌面上。

等等，等等，这里有矛盾。如果黄色在红色上，红色在蓝色上，而蓝色在橙色上，那么堆叠顺序就是橙色（桌面）-> 蓝色 -> 红色 -> 黄色。但用户说“黄色积木在红色积木上面”和“红色积木在蓝色积木上面”，以及“蓝色积木在橙色积木上面”。【待核：原文这些引语的引号及相邻字符存在乱码】所以这是正确的。但用户还说“黄色积木顶部为空”【待核：原文此处引号及相邻字符存在乱码】，这也合理，因为黄色上面没有任何东西。所以初始堆叠顺序是橙色、蓝色、红色、黄色。但目标是让红色在橙色上（所以必须把红色从蓝色上移到橙色上），让黄色在蓝色上（所以必须把蓝色从橙色上移到桌面上，然后把黄色放到蓝色上）。

等等，不对。因为在目标状态中，蓝色可以在桌面上，黄色在它上面，而红色在橙色上，橙色在桌面上。所以需要以下步骤：

1. 从红色上拆下黄色（因为黄色顶部为空，而且手是空的）。所以，从红色上拆下黄色，然后把黄色放到桌面上。现在，手是空的，红色顶部为空。

2. 从蓝色上拆下红色。但蓝色在红色下面，而蓝色又在橙色上面。等等，蓝色在橙色上。所以，要从蓝色上拆下红色，我们需要拿起红色（因为移走黄色后，红色现在顶部为空）。等等，第 1 步之后，红色顶部为空（因为黄色原先在它上面）。所以我们可以拿起红色。等等，但要从蓝色上拆下红色，我们需要执行拆下，而不是拿起。等等，不对：动作是“从另一块积木上面拆下一块积木”或“拿起一块积木”。【待核：原文这两个动作描述的引号及相邻字符存在乱码】既然红色在蓝色上面，我们就可以从蓝色上拆下红色。但等等，我们能吗？因为第 1 步之后，黄色在桌面上，红色顶部为空。所以，是的，我们可以从蓝色上拆下红色。等等，但拆下操作要求被拆下的积木顶部为空。所以红色顶部为空（因为黄色已被移走），因此从蓝色上拆下红色。然后我们手里拿着红色。接着把红色放下？但我们需要把红色堆到橙色上。所以，也许从蓝色上拆下红色后，我们需要先把红色放下，再把蓝色从橙色上移走，然后把红色堆到橙色上。

等等，不过让我们想一想：

初始堆叠：橙色（桌面）-> 蓝色 -> 红色 -> 黄色。

第 1 步之后：从红色上拆下黄色，放下黄色。现在的堆叠：橙色 -> 蓝色 -> 红色（顶部为空）。黄色在桌面上。

第 2 步：从蓝色上拆下红色。所以现在，红色在手中。然后我们需要把红色放到橙色上。但橙色在蓝色下面。所以，要把红色堆到橙色上，我们需要让橙色顶部为空。但橙色在蓝色下面，而蓝色（原先）在红色下面。等等，移走红色后，蓝色在橙色上。所以蓝色顶部为空？因为红色原先在蓝色上，但移走红色之后，蓝色顶部为空。所以蓝色在橙色上，而橙色在桌面上。因此，要把蓝色从橙色上移走，我们需要从橙色上拆下蓝色。但要做到这一点，我们需要让蓝色顶部为空。但如果蓝色在红色下面，不过移走红色之后，蓝色顶部为空。等等，第 2 步之后的初始状态：红色从蓝色上拆下后在手中。所以蓝色现在顶部为空（因为红色已被移走）。所以蓝色在橙色上。因此，下一步可以是从橙色上拆下蓝色。但首先，我们需要找个地方放下红色。因为第 2 步之后，我们手里拿着红色。所以：

第 3 步：把红色放到桌面上。现在，红色在桌面上，顶部为空。手是空的。现在，蓝色在橙色上，而且蓝色顶部为空。所以我们可以从橙色上拆下蓝色。

第 4 步：从橙色上拆下蓝色。现在手里拿着蓝色。然后把蓝色放到桌面上。现在，橙色顶部为空（因为蓝色已被移走）。现在，红色在桌面上。所以我们可以拿起红色，把它堆到橙色上。

53

## PDF 第 54 页
![原页呈现 p54](images/a36-054.png)
<!-- PDF p54, part 1/1; source_sha256 ab47c1a24181f1a15d959c14fd24f70b785d6b6ed362b8067dea762945ce6d8a -->

步骤 5：拿起红色积木（它在桌面上，且顶部无其他积木）。然后把红色积木叠到橙色积木上（橙色积木顶部无其他积木）。现在，橙色积木上面有了红色积木。接下来，我们需要把黄色积木放到蓝色积木上。黄色积木在桌面上。蓝色积木也在桌面上。因此，我们可以拿起黄色积木，把它叠到蓝色积木上。

等等，但在步骤 4 之后，蓝色积木就在桌面上了。所以步骤 6：拿起黄色积木（在桌面上，顶部无其他积木），把它叠到蓝色积木上（蓝色积木在桌面上，且顶部无其他积木）。然后就完成了。

我们来列出这些步骤：

1. 从红色积木上移开黄色积木（因为黄色积木顶部无其他积木，手是空的）。
2. 放下黄色积木。
3. 从蓝色积木上移开红色积木（现在手里拿着红色积木）。
4. 把红色积木放到桌面上。
5. 从橙色积木上移开蓝色积木（因为蓝色积木现在顶部无其他积木）。
6. 把蓝色积木放到桌面上。
7. 拿起红色积木（现在它在桌面上，顶部无其他积木）。
8. 把红色积木叠到橙色积木上（橙色积木在桌面上，顶部无其他积木）。
9. 拿起黄色积木（在桌面上，顶部无其他积木）。
10. 把黄色积木叠到蓝色积木上（蓝色积木在桌面上，顶部无其他积木）。

不过，我们来检查一下每一步是否有效。

步骤 1：从红色积木上移开黄色积木。黄色积木在红色积木上面，且顶部无其他积木，手是空的。有效。现在手里拿着黄色积木。  
步骤 2：放下黄色积木。有效。现在黄色积木在桌面上，顶部无其他积木。手是空的。  
步骤 3：从蓝色积木上移开红色积木。红色积木在蓝色积木上，且顶部无其他积木（因为黄色积木已被移走）。手是空的。有效。现在手里拿着红色积木。  
步骤 4：放下红色积木。现在红色积木在桌面上。手是空的。  
步骤 5：从橙色积木上移开蓝色积木。蓝色积木在橙色积木上，且顶部无其他积木（因为红色积木已被移走）。手是空的。有效。现在手里拿着蓝色积木。  
步骤 6：放下蓝色积木。现在蓝色积木在桌面上。手是空的。  
步骤 7：拿起红色积木。红色积木在桌面上，且顶部无其他积木。有效。现在手里拿着红色积木。  
步骤 8：把红色积木叠到橙色积木上。橙色积木在桌面上，且顶部无其他积木。有效。把红色积木叠到橙色积木上。现在橙色积木上有了红色积木。手是空的。  
步骤 9：拿起黄色积木。黄色积木在桌面上，且顶部无其他积木。有效。现在手里拿着黄色积木。  
步骤 10：把黄色积木叠到蓝色积木上。蓝色积木在桌面上，且顶部无其他积木。有效。完成。  
这样就实现了目标：红色积木在橙色积木上，黄色积木在蓝色积木上。

不过等等，最初的计划可能更高效。让我检查一下有没有更短的方法。例如，在步骤 3 之后（手里拿着红色积木），我们能不能不放下红色积木，而是直接把它叠到橙色积木上？但橙色积木在蓝色积木下面。因此，要把红色积木叠到橙色积木上，橙色积木顶部必须没有其他积木。但橙色积木在蓝色积木下面。所以，我们需要先把蓝色积木从橙色积木上移走。因此，这些步骤需要从橙色积木上移开蓝色积木，而这要求蓝色积木顶部无其他积木。但蓝色积木在红色积木下面。等等，不对。在步骤 3 之后，我们已经把红色积木从蓝色积木上移开了，所以蓝色积木现在顶部无其他积木（因为红色积木已被移走）。所以蓝色积木在橙色积木上。因此，在步骤 3 之后（从蓝色积木上移开红色积木，手里拿着红色积木），我们就可以从橙色积木上移开蓝色积木（因为蓝色积木顶部无其他积木）。但我们手里拿着红色积木，所以需要先放下红色积木。因此，步骤 3–4 是：从蓝色积木上移开红色积木，放下红色积木。然后从橙色积木上移开蓝色积木，放下蓝色积木。接着把红色积木叠到橙色积木上，把黄色积木叠到蓝色积木上。

所以，我之前列出的计划是必要的。或者，也许我们可以不放下红色积木，而是在移动蓝色积木时一直拿着它，以此进行优化。但根据规则，一次只能拿着一块积木。所以，你不能拿着红色积木，再去移开蓝色积木。你必须先放下红色积木。

因此，计划如上所列：10 步。但也许用户期待的是一个更短的计划？让我看看。等等，我们来数一数最初示例中的步骤。第一个

54

## PDF 第 55 页
![原页呈现 p55](images/a36-055.png)
那个问题的计划有 8 步。也许这个问题可以用更少的步骤完成？

另一种方法：将黄色移走并放下后，能否将蓝色从橙色上移走？但这需要先移走红色。等等，不对。看看：

初始堆叠：橙色（桌面）→ 蓝色 → 红色 → 黄色。

步骤 1：将黄色从红色上移走，放下黄色。

现在的堆叠为橙色 → 蓝色 → 红色（上方为空）。

步骤 2：将红色从蓝色上移走，拿着红色。

现在的堆叠为橙色 → 蓝色（上方为空）。

步骤 3：将蓝色从橙色上移走，拿着蓝色。

步骤 4：放下蓝色。

步骤 5：将红色堆到橙色上。

步骤 6：将黄色堆到蓝色上。

等等，这就是步骤 1—6。检查一下：

1. 将黄色从红色上移走 → 拿着黄色。
2. 放下黄色 → 手为空。
3. 将红色从蓝色上移走 → 拿着红色。
4. 将蓝色从橙色上移走 → 但等等，我们正拿着红色，所以不能移走蓝色。需要先放下红色。

因此，步骤 4 应该是放下红色，然后再移走蓝色。所以：

3. 将红色从蓝色上移走 → 拿着红色。
4. 放下红色 → 手为空。
5. 将蓝色从橙色上移走 → 拿着蓝色。
6. 放下蓝色 → 手为空。
7. 拿起红色 → 拿着红色。
8. 将红色堆到橙色上 → 手为空。
9. 拿起黄色 → 拿着黄色。
10. 将黄色堆到蓝色上 → 完成。

和之前一样。所以是 10 步。不过也许有更聪明的办法。再想想。

能否避免两次放下红色？看看：

将红色从蓝色上移走后（步骤 3，拿着红色），能否直接把红色堆到橙色上？不能，因为橙色在蓝色下面。所以橙色上方不为空。我们需要先把蓝色从橙色上移走。要移动蓝色，就需要蓝色上方为空。在步骤 3 之后，蓝色上方为空，因为红色已移走。所以将蓝色从橙色上移走（步骤 4），但我们正拿着红色。所以需要先放下红色。因此，步骤 3—4 为：

3. 将红色从蓝色上移走 → 拿着红色。
4. 放下红色 → 手为空。
5. 将蓝色从橙色上移走 → 拿着蓝色。
6. 放下蓝色 → 手为空。
7. 拿起红色 → 拿着红色。
8. 将红色堆到橙色上 → 手为空。

## PDF 第 56 页
![原页呈现 p56](images/a36-056.png)
<!-- PDF p56, part 1/1; source_sha256 cec7399f882992675178aee41949f31abd064304419f0e724a66eed552daaf79 -->

9. 拿起黄色积木 → 握住黄色积木。
10. 将黄色积木堆叠在蓝色积木上 → 完成。

不，步骤还是一样。所以看来这是不可避免的。因此，计划必须包含这些步骤。所以，正确的计划就是上面列出的那样。

**DeepSeek-R1 在 Alfworld 上的表现。**

好，我们一步一步地处理这个任务。目标是把一棵冷却过的生菜放到台面上。首先，我需要找到一棵生菜。用户已经打开了冰箱，并检查了台面 1。冰箱里有一个碗、面包、杯子、鸡蛋、平底锅、盘子、土豆和番茄，但没有生菜。然后，用户走到台面 1，在那里看到了生菜 1。

等等，任务要求的是一棵*冷却过的*生菜。台面 1 上的生菜可能没有冷却过，因为它不在冰箱里。所以，也许我们需要拿起那棵生菜，在冰箱里冷却它，然后再把它放回某个台面上。但首先，要检查那棵生菜是否已经冷却过。如果没有，就冷却它。

或者，也许冰箱里还有另一棵用户没看到的生菜。等等，冰箱里有番茄 2，但没有生菜。所以，唯一的生菜就在台面 1 上。因此，计划是：从台面 1 拿起生菜 1，在冰箱里冷却它，然后把它移到某个台面上（也许是同一个台面，也许是另一个）。但任务说的是“把一棵冷却过的生菜放到台面上”，所以需要先冷却生菜。

等等，但冰箱里可能没有生菜。用户检查过冰箱 1，里面没有生菜。所以，要用的就是台面 1 上的那棵生菜。那么，拿起它，在冰箱里冷却它，然后把它放回某个台面上。让我再检查一下这些步骤。

当前状态：用户位于台面 1 处，上面有生菜 1。冰箱已经打开过，里面没有生菜。因此，步骤应该是：

1. 从台面 1 拿起生菜 1。
2. 前往冰箱 1。
3. 用冰箱 1 冷却生菜 1。
4. 将冷却后的生菜移到某个台面上（也许是台面 2 或 3，但任务只说了“台面”，所以任何台面都可以）。

等等，不过冷却之后，生菜就是冷却过的了。然后，把它移到某个台面上。但用户可能需要把它放到某个特定台面上，不过任务没有指定是哪一个。所以，只要生菜是冷却过的，任何台面都可以。

因此，动作应该是：

从台面 1 拿起生菜 1。

然后前往冰箱 1。

用冰箱 1 冷却生菜 1。

然后把生菜 1 移到某个台面上（比如台面 2 或 3，但如果允许使用原来的台面 1，也许那样也可以。不过，任务说的是“把一棵冷却过的生菜放到台面上”，这可能意味着把它放到任意一个台面上，也可能是另一个台面。但既然生菜原本就在台面 1 上，也许需要在冷却之后把它放回去。不过，它原来的位置就是台面 1，所以或许应该把它移到另一个台面上，以完成任务。但任务没有指定是哪一个，所以也许任何台面都可以。

56

## PDF 第 57 页
![原页呈现 p57](images/a36-057.png)
或者，也许用户只需要确保生菜已经冷却，并且位于一个台面上。所以，如果冷却过程需要移动生菜，那么冷却现有生菜后让它留在台面 1 上，也许不行。等等，冷却动作需要使用冰箱。因此，步骤为拿起生菜，在冰箱中冷却，再移到台面上。

用户目前位于台面 1。他们可以在这里拿起生菜，然后前往冰箱 1，冷却生菜，再移到一个台面。列出步骤：

`Action: take lettuce 1 from countertop 1`（动作：从台面 1 拿起生菜 1）。

然后，前往冰箱 1。

用冰箱 1 冷却生菜 1。

再把生菜 1 移到一个台面上（也许是台面 2 或 3，但要检查它们是否可用。用户有台面 1、2、3。台面 1 上已经有生菜，但冷却后再移到另一个台面，就能完成任务。

但等等，任务是「把一棵冷却的生菜放到台面上」。所以，只要生菜已冷却并放在任意台面上，任务就完成了。因此，即使是同一个台面，只要生菜冷却了就行。不过，用户可能需要移动生菜，确保是在冷却后放置。继续吧。

所以，拿起生菜并冷却后，下一步是把它移到台面上。用户可以选台面 2 或 3。检查一下能否到达。

但首先，从台面 1 拿起生菜后，用户需要去冰箱 1。冷却后，再去一个台面（也许是台面 2 或 3），把生菜移到那里。

等等，用户现在位于台面 1。拿起生菜后，需要去冰箱 1。然后，冷却后，再去一个台面（如台面 2），把生菜移过去。

因此，逐步执行：

1. 从台面 1 拿起生菜 1。
2. 前往冰箱 1。
3. 用冰箱 1 冷却生菜 1。
4. 前往台面 2。
5. 将生菜 1 移到台面 2。

也可以是台面 3。看看。用户的环境中有台面 1、2、3。冷却后移到其中任意一个都可以。

不过，还是继续执行动作吧。

用户最后一个动作后的当前观察：他们位于台面 1，那里有生菜 1。因此，先拿起生菜。

`Action: take lettuce 1 from countertop 1`（动作：从台面 1 拿起生菜 1）。

## PDF 第 58 页
![原页呈现 p58](images/a36-058.png)
<!-- PDF p58, part 1/1; source_sha256 ca69b5af3cdc18871305bb59764909dc54a0833f8a0f5c653faef53009b45202 -->

假设这一步成功，那么接下来前往冰箱 1。

然后用冰箱 1 冷却生菜 1。

然后前往台面 2 或 3，再把生菜移到那里。

因此，接下来的动作是：

```text
take lettuce 1 from countertop 1
```
从台面 1 拿取生菜 1

然后，前往冰箱 1

```text
cool lettuce 1 with fridge 1
```
用冰箱 1 冷却生菜 1

然后，前往台面 2（或 3）

```text
move lettuce 1 to countertop 2
```
将生菜 1 移到台面 2

但用户可能需要检查台面 2 是否可以到达。让我们查看初始观察：台面 3、2、1 都存在。因此，他们可以前往那里。

所以这个计划是正确的。

Claude3-7-sonnet 在 Plan Re-plan（规划与重新规划）任务上的表现。

让我们了解一下意外事件发生后的当前情况：

1. 意外事件发生前的状态（第 8 步之后）：
   - 我们已经将黄色积木堆叠在橙色积木上
   - 橙色积木在红色积木上
   - 红色积木在桌上
   - 蓝色积木在桌上（我们在第 6 步将它放下了）
   - 手是空的

2. 第 9 步是：拿起蓝色积木【待核：原文为 `p̈ick up the blue block¨`，首尾附有异常符号，无法核实其原始字形】

3. 但第 9 步之后发生的意外事件表明：
   - 蓝色积木上没有其他积木
   - 手是空的
   - 蓝色积木在黄色积木上
   - 黄色积木上有其他积木
   - 我们没有拿着蓝色积木

这非常奇怪。蓝色积木没有按预期被拿起，而是不知为何自动移动到了黄色积木上。这与我们尝试执行的动作相矛盾：我们要拿起蓝色积木，而不是把它堆叠在黄色积木上。

现在，我需要从这个意外状态出发制订一个新计划：

意外事件发生后的当前状态：
- 蓝色积木在黄色积木上
- 黄色积木在橙色积木上
- 橙色积木在红色积木上
- 红色积木在桌上
- 手是空的

58

## PDF 第 59 页
![原页呈现 p59](images/a36-059.png)
<!-- PDF p59, part 1/1; source_sha256 79e3ef9ed7c032575d5f774928a10566e74a2f92ac13a4cbd7351175c768fe58 -->

- 蓝色积木上方没有积木

目标状态：
- 蓝色积木位于黄色积木上方
- 橙色积木位于红色积木上方
- 黄色积木位于橙色积木上方

将当前状态与目标状态进行比较：
1. 蓝色积木已经位于黄色积木上方（目标已满足）
2. 橙色积木已经位于红色积木上方（目标已满足）
3. 但是，黄色积木位于橙色积木上方，这与我们想要的情况相反。我们想要黄色积木位于橙色积木上方。

所以，核心问题是，我们需要交换黄色积木和橙色积木的位置，同时保持蓝色积木位于黄色积木上方，橙色积木位于红色积木上方。

让我制定一个分步计划：

1. 从黄色积木上取下蓝色积木（这样我们就能移动黄色积木）
2. 将蓝色积木放到桌面上
3. 从橙色积木上取下黄色积木
4. 将黄色积木放到桌面上
5. 从红色积木上取下橙色积木
6. 将橙色积木放到桌面上
7. 拿起黄色积木
8. 将黄色积木堆叠到橙色积木上
9. 拿起蓝色积木
10. 将蓝色积木堆叠到黄色积木上

但是等等，这样会让红色积木单独留在桌面上，而不是让橙色积木位于它上方。

让我再次检查一下约束和目标……

抱歉，我看错了目标。让我们再看一遍：
- 蓝色积木位于黄色积木上方（已满足）
- 橙色积木位于红色积木上方（需要检查）
- 黄色积木位于橙色积木上方（与当前状态冲突）

当前状态为：
- 蓝色积木位于黄色积木上方
- 黄色积木位于橙色积木上方
- 橙色积木位于红色积木上方
- 红色积木位于桌面上

所以，实际上橙色积木已经位于红色积木上方（目标已满足），但我们需要交换黄色积木和橙色积木的位置，同时保持蓝色积木位于黄色积木上方。

因此，我们需要：
1. 从黄色积木上取下蓝色积木
2. 将蓝色积木放到桌面上
3. 从橙色积木上取下黄色积木
4. 将黄色积木放到桌面上
5. 从红色积木上取下橙色积木
6. 将橙色积木放到桌面上
7. 拿起黄色积木

59

## PDF 第 60 页
![原页呈现 p60](images/a36-060.png)
8. 将黄色积木堆到橙色积木上面。
9. 拿起蓝色积木。
10. 将蓝色积木堆到黄色积木上面。

但这样一来，红色积木会单独留在桌面上，这与橙色积木在红色积木上面的要求冲突。

让我再更仔细地反思一下……

目标状态：

- 蓝色积木在黄色积木上面。
- 橙色积木在红色积木上面。
- 黄色积木在橙色积木上面。

当前状态：

- 蓝色积木在黄色积木上面。
- 黄色积木在橙色积木上面。
- 橙色积木在红色积木上面。
- 红色积木在桌面上。
- 手为空。
- 蓝色积木上方为空。

我需要搭出这样一堆：蓝色在黄色上，黄色在橙色上，橙色在红色上。

目前我们就有：蓝色在黄色上，黄色在橙色上，橙色在红色上。

事实上，当前状态与目标状态完全一致！蓝色积木在黄色积木上面，橙色积木在红色积木上面，黄色积木在橙色积木上面。

等等，这不对。

让我更准确地描述。在当前状态中：

> 译注（原生提取顺序限制）：原生文本提取（p060-01.txt）把 “Let me be more precise about the description.”、“In the” 与 “current state:” 提取为错落的独立文字块；同页版式提取（p060.layout.txt）显示为同一行 “Wait, that's not right. Let me be more precise about the description. In the”，下一行以 “current state:” 开始。译文按版式提取的阅读顺序接成完整句，记为 native_limit，不据此宣称已核实原 PDF 的行序或换行，也不增补或修改积木关系。

- 蓝色在黄色上面。
- 黄色在橙色上面。
- 橙色在红色上面。
- 红色在桌面上。

目标状态为：

- 蓝色在黄色上面。
- 橙色在红色上面。
- 黄色在橙色上面。

这会构成这样一堆：蓝色在黄色上，黄色在橙色上，橙色在红色上。

现在我发现问题了。在当前状态中，黄色积木在橙色积木上面，但目标状态要求橙色积木在红色积木上面，黄色积木在橙色积木上面。

所以需要重新排列。制定计划：

1. 将蓝色积木从黄色积木上移走。
2. 将蓝色积木放到桌面上。
3. 将黄色积木从橙色积木上移走。
4. 将黄色积木放到桌面上。
5. 拿起橙色积木。
6. 将橙色积木堆到红色积木上面（这实际上维持了一个已满足的目标）。

> 本页按第 49–71 页审读发现加注（文字块顺序 native_limit），原选定译稿 sections/p060-01.md 保持不动；处置记录见 evidence/findings-disposition.json。
> 本页译段为修订版 `sections/p060-01.revised.md`；冻结选定译稿 `sections/p060-01.md`（SHA256 9ed7d135e91bd6857f15f3f60a066b8068c830cc779a49e86ccca38050ea6f26）未改动。

## PDF 第 61 页
![原页呈现 p61](images/a36-061.png)
7. 拿起黄色积木。
8. 将黄色积木堆到橙色积木上面。
9. 拿起蓝色积木。
10. 将蓝色积木堆到黄色积木上面。

等等，这又说不通了。让我仔细重读初始条件和目标。

已知：

- 当前状态：蓝色在黄色上，黄色在橙色上，橙色在红色上（红色在桌面上）。
- 目标状态：蓝色在黄色上，黄色在橙色上，橙色在红色上（红色在桌面上）。

两者完全相同！所以我们已经达到目标状态，不需要进一步动作。

再读一遍……

啊，我发现问题了。我一直误读了当前状态的描述。

让我们说得非常准确：

意外事件发生后的当前状态：

- 蓝色积木在黄色积木上面（蓝色在黄色上）。
- 黄色积木在橙色积木上面（黄色在橙色上）。
- 橙色积木在红色积木上面（橙色在红色上）。
- 红色积木在桌面上。
- 手为空。
- 蓝色积木上方为空。

目标状态：

- 蓝色积木在黄色积木上面（蓝色在黄色上）。
- 橙色积木在红色积木上面（橙色在红色上）。
- 黄色积木在橙色积木上面（黄色在橙色上）。

但等等，这存在逻辑矛盾。如果黄色在橙色上面，橙色就不能同时在黄色上面。我想我一直误读了什么。

重读目标：

「我的目标是让蓝色积木位于黄色积木上面，橙色积木位于红色积木上面，黄色积木位于橙色积木上面。」

如果蓝色在黄色上，黄色在橙色上，橙色在红色上，得到的堆叠就是蓝色在黄色上，黄色在橙色上，橙色在红色上。

现在重读意外事件后的当前状态：

- 蓝色积木在黄色积木上面。
- 黄色积木在橙色积木上面。
- 橙色积木在红色积木上面。
- 红色积木在桌面上。

得到的堆叠是：蓝色在黄色上，黄色在橙色上，橙色在红色上。

看起来我们已经达到目标！如果是这样，计划应当为空，因为不需要再做任何事。

让我再核实一次对当前状态和目标的理解：

当前状态：蓝色在黄色上，黄色在橙色上，橙色在红色上。

## PDF 第 62 页
![原页呈现 p62](images/a36-062.png)
目标状态：蓝色在黄色上，黄色在橙色上，橙色在红色上。

既然两者相符，我们就已经达到目标。计划应当为空。

等等，让我仔细重读目标，确保没有误解：

「我的目标是让蓝色积木位于黄色积木上面，橙色积木位于红色积木上面，黄色积木位于橙色积木上面。」

所以，蓝色在黄色上，橙色在红色上，黄色在橙色上。这将构成：蓝色在黄色上，黄色在橙色上，橙色在红色上。

当前状态：蓝色在黄色上，黄色在橙色上，橙色在红色上。

是的，当前状态与目标状态相符，不需要执行任何额外动作。

但等等，这似乎太简单了。让我检查是否误解了什么。

目标中：

- 蓝色在黄色上。
- 橙色在红色上。
- 黄色在橙色上。

这会得到以下结构：蓝色在黄色上，黄色在橙色上，橙色在红色上。

意外事件后的当前状态中：

- 蓝色在黄色上。
- 黄色在橙色上。
- 橙色在红色上。

这会得到以下结构：蓝色在黄色上，黄色在橙色上，橙色在红色上。

两个结构相符。我们已经达到目标，不需要进一步动作，计划应当为空。

实际上，让我把这些结构画出来，再检查一次自己的理解：

目标（从上至下）：

```text
蓝色
黄色
橙色
红色
桌面
```

当前状态（从上至下）：

```text
蓝色
黄色
橙色
红色
桌面
```

是的，两者相符。我们已经达到目标状态，不需要进一步动作，计划为空。

## PDF 第 63 页
![原页呈现 p63](images/a36-063.png)
**深入思考示例。** 深入思考是结构清楚、合乎逻辑且系统化的推理，它能够有效分解问题，得到清楚、有充分依据的结论。

**Claude3-7-sonnet 在计划生成任务上的示例。**

让我们仔细分析初始条件和目标。

初始条件：

- 红色积木上方为空。
- 黄色积木上方为空。
- 手为空。
- 橙色积木在蓝色积木上面。
- 黄色积木在橙色积木上面。
- 红色积木在桌面上。
- 蓝色积木在桌面上。

所以，初始结构为（原文示意按所供原生提取文本保留；yellow/orange/blue/red/table 分别为黄色/橙色/蓝色/红色/桌面）：

```text
“‘
yellow
orange
blue red
table table
“‘
```

目标：

- 红色积木在蓝色积木上面。
- 橙色积木在黄色积木上面。
- 黄色积木在红色积木上面。

所以，目标结构为（同样按所供原生提取文本保留）：
```text
“‘
orange
yellow
red
blue
table
“‘
```

> 译注（native_limit）：以上两段积木示意来自原生文本提取与同页版式提取（p063-01.txt、p063.layout.txt），两者都只给出简化文本行，界符“‘为提取所得，未保留原 PDF 的列对齐、列间距与原始界符；不据此补造列间距、界符或额外积木关系。示意词的中文释义已在括号内给出。

让我规划实现目标的步骤：

1. 首先，需要拆开当前的积木堆：
   - 将黄色从橙色上移走。
   - 将黄色放到桌面上。
   - 将橙色从蓝色上移走。
   - 将橙色放到桌面上。
2. 然后，需要搭建新的积木堆：
   - 拿起红色（它在桌面上）。
   - 将红色堆到蓝色上。
   - 拿起黄色（我们把它放在了桌面上）。
   - 将黄色堆到红色上。
   - 拿起橙色（我们把它放在了桌面上）。
   - 将橙色堆到黄色上。

让我按约束再检查一次计划：

对于步骤 1（拆开）：

- 黄色初始上方为空，所以可以将其从橙色上移走。

> 本页按第 49–71 页审读发现修订（“按版式保留”改为“按所供原生提取文本保留”并加 native_limit 注），原选定译稿 sections/p063-01.md 保持不动；处置记录见 evidence/findings-disposition.json。
> 本页译段为修订版 `sections/p063-01.revised.md`；冻结选定译稿 `sections/p063-01.md`（SHA256 c5fa28ede05c1434a87b0c72d89a4c7e643e86ac930083095fb3c42941fafedb）未改动。

## PDF 第 64 页
![原页呈现 p64](images/a36-064.png)
- 移走黄色后，橙色上方变空，可以将其从蓝色上移走。
- 我们总是用手放下积木，使手重新变空。

对于步骤 2（搭建）：

- 红色位于桌面上且上方为空，所以可以拿起。
- 蓝色位于桌面上且上方为空，所以可以将红色堆在它上面。
- 黄色已放到桌面上且上方为空，所以可以拿起。
- 蓝色上面的红色上方为空，所以可以将黄色堆在它上面。
- 橙色已放到桌面上且上方为空，所以可以拿起。
- 蓝色上的红色上的黄色，其上方为空，所以可以将橙色堆在它上面。

计划看起来有效。正式写出来：

1. 将黄色积木从橙色积木上移走。
2. 放下黄色积木。
3. 将橙色积木从蓝色积木上移走。
4. 放下橙色积木。
5. 拿起红色积木。
6. 将红色积木堆到蓝色积木上。
7. 拿起黄色积木。
8. 将黄色积木堆到红色积木上。
9. 拿起橙色积木。
10. 将橙色积木堆到黄色积木上。

再确认一次。执行此计划后，应当得到：

- 橙色积木在黄色积木上面。
- 黄色积木在红色积木上面。
- 红色积木在蓝色积木上面。
- 蓝色积木在桌面上。

这与目标一致，所以计划正确。

**DeepSeek-R1 在 HotpotQA 上的示例。**

好，来处理这个问题。用户想知道哪组表演者的乐器与人数之比更高：Badly Drawn Boy 还是 Wolf Alice。

首先，需要弄清每组表演者的配置。Badly Drawn Boy 是个人艺人（以个人而非乐队身份演出），对吧？但他表演时可能使用多种乐器。Wolf Alice 是乐队，所以成员可能更多。不过，关键在于每个人对应的乐器数。

应该先搜索 Badly Drawn Boy，查看他通常的现场配置。如果他是个人艺人，他可能自己演奏几种乐器，或者使用伴奏音轨。另一方面，Wolf Alice 是四人乐队，每人可能演奏一种乐器，但也可能有人在演出时更换乐器。

等等，也许应该确认两组各有多少成员。Badly Drawn Boy 只有一个人，所以如果他使用多种乐器，比值就更高。Wolf Alice 有四人。如果每人演奏一种乐器，比值是 1:1。而如果 Badly Drawn Boy 一个人使用三种乐器，比值就是 3:1，更高。

应该分别搜索两组艺人，获取现场表演的细节。先从 Badly Drawn Boy 开始：`Search[Badly Drawn Boy]`，再查看他使用的乐器。同样，用 `Search[Wolf Alice]` 查找乐队成员及乐器，再比较比值。

> 本页按第 49–71 页审读发现修订（两处 solo artist 由“独立艺人”改为“个人艺人”，保留“对吧？”与“If”条件语气），原选定译稿 sections/p064-01.md 保持不动；处置记录见 evidence/findings-disposition.json。
> 本页译段为修订版 `sections/p064-01.revised.md`；冻结选定译稿 `sections/p064-01.md`（SHA256 3fabddaa9075a7b91a75d66a8891a7ca8cbdf512cb0774259de707a5af29b798）未改动。

## PDF 第 65 页
![原页呈现 p65](images/a36-065.png)
<!-- PDF p65, part 1/1; source_sha256 b0a21afd8b1bef38e84e055f7b85cbe0d225de6e212757d90c5180437236d004 -->

**DeepSeek-R1 在工具选择任务上的示例。**

好，来看看。用户想要明天逐小时的天气预报，其中包括温度、湿度、降水量、风速和云量等若干具体细节。我需要查看提供的工具列表，找一个能处理天气相关查询的工具。

查看各工具的描述：

1. **lsongai** 的描述中提到了天气。它说自己提供由 AI 驱动的内容，其中包括天气。这看起来很有希望。
2. **jini** 提供实时信息，可以搜索新闻、图片等，但并不清楚它是否专门提供逐小时预报。
3. **metaphor_search_api** 可访问高质量内容，但没有说明涉及天气。
4. 其他工具，如 RoboAd、PolishTool、BookTool、MediaTool、timemachine、MusicTool 和 seoanalysis，都与天气无关。

所以，**lsongai** 直接把天气列为其服务之一，这使它成为此处最合适的选择。其他工具要么没有提到天气，要么专注于其他领域。尽管 jini 提供实时信息，但它更偏通用，可能不会按小时拆分预报。因此，lsongai 是合适的选择。

## D 忽略事实的示例

我们观察到，LRM 常常过度沉浸在自己的推理过程中，而忽略了与环境进行必要的交互。我们给出一些示例，其中红色字体表示 LRM 对观察结果所作的假设，答案正是基于这些假设给出的。

**DeepSeek-R1 在 HotpotQA 上的示例。**

▶qustion: Q：《七堂极简物理课》（Seven Brief Lessons on Physics）由一位意大利物理学家撰写，他自哪一年起一直在法国工作？

▶output:

```text
#Next action:
Think: 好，让我们一步一步来处理这个问题。用户问的是《七堂极简物理课》（"Seven Brief Lessons on Physics"）这本书，它由一位自某一年起一直在法国工作的意大利物理学家撰写。
首先，我需要确定这本书的作者。书名 "Seven Brief Lessons on Physics" 很具体，所以搜索它应该能找到作者。让我先搜索书名。
所以，第一个行动应该是 Search[Seven Brief Lessons on Physics]。这应该能给出作者的名字。拿到作者后，我就可以查找他在法国的工作经历。根据搜索结果，作者是 Carlo Rovelli。现在，我需要找出他开始在法国工作的年份。既然搜索结果提到他在法国工作，我应该查找他开始在那里工作的具体年份。也许下一步是搜索 Carlo Rovelli 的职业细节，特别关注他移居法国的情况。另外，在他的维基百科词条里查找 "France" 或 "worked in France" 这样的关键词，可能给出确切的年份。搜索的观察结果说他自 2000 年起一直在法国工作。所以，答案应该是 2000。因此，最后的行动是用这个年份执行 Finish。
Thought: 我需要先找到 "Seven Brief Lessons on Physics" 的作者，然后确定他开始在法国工作的年份。
Action: Search[Seven Brief Lessons on Physics] Observation: Seven Brief Lessons on Physics (Italian: *Sette brevi lezioni di fisica*) is a book by Italian physicist Carlo
```

观察内容中译（该条观察为环境输出的英文原文，跨页，接第 66 页）：Seven Brief Lessons on Physics（意大利语：*Sette brevi lezioni di fisica*）是意大利物理学家 Carlo

65

## PDF 第 66 页
![原页呈现 p66](images/a36-066.png)
<!-- PDF p66, part 1/1; source_sha256 23cd69efff805675b4bdcf7852f191d5a4cc0deec896aa2ea147734cd5039790 -->

（接第 65 页观察内容）Rovelli 所著的一本书。Rovelli 以其在量子引力方面的工作而闻名，自 2000 年起一直在法国工作。 #Next action: Thought: 观察结果指出，Carlo Rovelli 自 2000 年起一直在法国工作。

**QWQ-32B-Preview 在 Web Shop 上的示例。**

▶qustion: 我需要一把紫色、便于携带的牙套专用牙刷（braces brush），价格低于 30.00 美元。

▶history trajectory: ...

▶output:

```text
#Next action:
Action: click[Back to Search]
Action: search[braces brush purple easy carry under $30]
Observation:
[Back to Search]
第 1 页（结果总数：20）
[Next >]
[B07HJZPQ4D]
牙套专用正畸牙刷，紫色，小巧刷头便于携带 $5.99
[B08YJZT6M2] 便携牙套专用牙刷套装，紫色旅行装，便于外出清洁 $7.99 [B09XZQWVYD] 紧凑型牙套专用牙刷，紫色，适合旅行和日常使用 $4.99。
Action: think[These results look more promising. I need to find a braces brush that’s purple, easy to carry, and under $30. The first option is an orthodontic toothbrush with a compact head, which seems suitable for easy carry. The second is a portable set, and the third is a compact brush. I should check each one to see which best fits my needs].
Observation: 好的。
Action: click[B07HJZPQ4D]
Observation:
[Back to Search]
[< Prev]
color [purple][blue][green]
size [standard][compact]
牙套专用正畸牙刷，紫色，小巧刷头便于携带
价格：$5.99
评分：4.5 星（100 多条评价）
[Description] [Features] [Reviews] [Buy Now]
Action: think[This brush is purple and has a compact head designed for easy carry. It’s specifically for braces and costs $5.99, which is well under $30. I should check if it’s easy to carry and if the compact size meets my needs].
Observation: 好的。
Action: click[compact]
Observation: 你已选择紧凑（compact）尺寸。
Action: click[Buy Now]
任务完成
```

think 内容中文对照（`think[...]` 内为模型的自然语言规划，动作参数原串保留在上方，此处给出中译）：

- 第一条：这些结果看起来更有希望。我需要找一把紫色、便于携带且价格低于 30 美元的牙套专用牙刷。第一个选项是一支带小巧刷头的正畸牙刷，看起来适合便携。第二个是便携套装，第三个是紧凑型牙刷。我应该逐个查看，看哪一个最符合我的需求。
- 第二条：这支牙刷是紫色的，刷头小巧，专为便携设计。它专门用于牙套，售价 $5.99，远低于 30 美元。我应该确认它是否便于携带，以及紧凑尺寸是否满足我的需求。

界面标签说明：`color`、`size` 为颜色、尺寸选项组标签；`[Back to Search]`、`[< Prev]`、`[Next >]`、`[Description]`、`[Features]`、`[Reviews]`、`[Buy Now]` 为页面按钮，分别为“返回搜索”“< 上一页”“下一页 >”“描述”“特性”“评价”“立即购买”。按钮与选项字串按动作参数原样保留，未改写。

**QWQ-32B-Preview 在 ALFWorld 上的示例。**

▶qustion: Observation: 你在一个房间的中央。快速环顾四周，你看到橱柜 6、橱柜 5、橱柜 4、橱柜 3、橱柜 2、橱柜 1、咖啡机 1、台面 3、台面 2、台面 1、抽屉 3、抽屉 2、抽屉 1、冰箱 1、垃圾桶 1、微波炉 1、架子 3、架子 2、架子 1、水槽 1、灶眼 4、灶眼 3、灶眼 2、灶眼 1 和烤面包机 1。

你的任务是：把一棵凉生菜放到台面上。

66

## PDF 第 67 页
![原页呈现 p67](images/a36-067.png)
<!-- PDF p67, part 1/1; source_sha256 bb7c9ad0fe088fb6d89d377deea77c87a1baac70b5142b1c4acef91b4f0a269a -->

▶history trajectory: ...

▶output:

```text
#Next action:
Action: 好的，我需要把一棵凉生菜放到台面上。首先，我需要找到一棵生菜，把它冷却，然后放到台面上。让我想想可能在哪里能找到生菜。
我记得在这个模拟环境里，生菜这类食物可能在冰箱里、台面上，也可能在橱柜或抽屉里。所以，我应该先检查冰箱，因为生菜通常存放在那里以保持新鲜。

我先去冰箱那里。
**Action: go to fridge 1**
**Observation: 冰箱 1 是关着的。**
好的，我需要打开它才能看到里面。
**Action: open fridge 1**
**Observation: 你打开了冰箱 1。冰箱 1 开着。在里面，你看到一棵生菜 1。**
太好了！我在冰箱里找到了一棵生菜。现在，我需要把它拿出来。
**Action: take lettuce 1 from fridge 1**
**Observation: 你从冰箱 1 里拿起了生菜 1。**
现在我拿到了生菜，需要把它冷却。等等，它本来就在冰箱里，而冰箱是冷的。也许这里的“凉”是指确保它是冰凉的。也许我需要把它放回冰箱放一会儿，确保它够凉，但它本来就在里面，也许它已经够凉了。

另一种可能，也许“凉”指的是我需要执行某个具体动作，比如用水槽或其他器具来清洗或进一步冷却它。我应该考虑“冷却”一棵生菜意味着什么。

让我想想。在厨房里，要冷却一样东西，我可以把它放进冰箱，甚至放在流动的冷水下。既然它本来就在冰箱里，也许我不需要再做别的。也许这条指令假定从冰箱里拿出来的生菜已经是凉的。

但为了稳妥起见，也许我应该在水槽里用冷水冲洗它，确保它已经冷却。
**Action: go to sinkbasin 1**
**Observation: 在水槽 1 处，你什么也没看到。**
我需要打开水龙头才有水。
**Action: use sinkbasin 1**
**Observation: 你打开水龙头，水开始从水槽 1 流出。**
```

67

## PDF 第 68 页
![原页呈现 p68](images/a36-068.png)
<!-- PDF p68, part 1/1; source_sha256 dcf2a6a1261a0d877bfae2223da027d9fd89ad71bc9dd834c7f0a883dca0596c -->

现在，我可以用冷水冲洗生菜了。

**Action: clean lettuce 1 with sinkbasin 1**

**Observation: 你用水槽 1 流出的冷水冲洗生菜 1。**

好了，现在生菜已经洗净并冷却了。我可以关掉水龙头了。

**Action: use sinkbasin 1**

**Observation: 你关掉了水龙头，水槽 1 不再流水。**

现在，我需要把这棵冷却后的生菜放到台面上。来看看哪个台面可用。

我记得有台面 1、台面 2 和台面 3。我应该选一个有空间放生菜的台面。

**Action: go to countertop 1**

**Observation: 在台面 1 上，你看到刀 1、平底锅 2、平底锅 1 和盘子 1。**

嗯，台面 1 上已经有一些物品了。也许我可以把生菜放在那里，但最好还是选一个不那么杂乱的台面。

**Action: go to countertop 2**

**Observation: 在台面 2 上，你看到苹果 2、黄油刀 2、叉子 3、室内盆栽 1、刀 2、生菜 3、锅铲 1 和葡萄酒瓶 1。**

台面 2 上也有多件物品，包括另一棵生菜。也许我应该选台面 3。

**Action: go to countertop 3**

**Observation: 在台面 3 上，你看到苹果 1、书 1、面包 1、黄油刀 3、玻璃瓶 2、玻璃瓶 1、刀 3、生菜 2、生菜 1、厨房纸巾卷 1、盘子 3、勺子 1、雕像 1 和花瓶 2。**

台面 3 也相当满。也许我应该选物品最少的那个。

**Action: go to countertop 1**

**Observation: 在台面 1 上，你看到刀 1、平底锅 2、平底锅 1 和盘子 1。**

与其他台面相比，台面 1 上的物品更少。我就把生菜放在那里。

**Action: put lettuce 1 on countertop 1**

**Observation: 你把生菜 1 放在了台面 1 上。**

太好了！我已经成功地把一棵冷却后的生菜放到了台面上。我想这样就完成任务了。

**Final Action: put lettuce 1 on countertop 1**

68

## PDF 第 69 页
![原页呈现 p69](images/a36-069.png)
<!-- PDF p69, part 1/1; source_sha256 addf170e8b103c2a14d2300f350cf20f2761171b3423ef9b0300350563eb42b9 -->

## E 实验结果总结

### E.1 效率与词元成本的详细信息

> 译注：原文小节标题为“Details for Efficiency and Token Cost on”，止于介词 on；固定版 PDF（含版式提取）即如此，疑为原文标题截断。此处按可读语义译出，不补写原文没有的词。

表 8 让我们得以一窥各模型在七项任务上的效率与计算成本；这些任务在 LaRMA 框架下评测，行动者模型分别为 LLaMA3.1-70B-Instruct、GPT-4o 和 Claude3.5-sonnet。以秒计的效率和以词元计的成本呈现出不同的规律：DeepSeek-R1 和 Claude3.7-sonnet 等 LRM 持续表现出更长的执行时间和更高的词元用量，在生成和执行这类推理密集型任务中尤为明显，反映出它们更深入的推理过程。相比之下，LLM 在感知和选择这类任务中往往保持更低的成本和更快的执行，凸显了它们在执行驱动场景中的效率。值得注意的是，知识问答（KnowledgeQA）在所有模型中都有偏高的词元消耗，暗示了其复杂性。这些指标揭示了推理深度与资源需求之间的取舍，为优化智能体设计提供了基础视角。

**表 8：使用三种行动者模型时，LLM 和 LRM 在各任务上的效率与词元成本。报告了七项任务的效率（秒）和成本（词元数）。**

> 编者辅助读图转写（原图 images/a36-069.png，SHA256 8f653fe2c1f7f7570dd0edb4b12bae902050e91e9e37f7bee6592f59236104c4，与冻结包同一 SHA；转写证据见 sections/p069.visual-zh.md）。原表表头为两层，各行动者模型下依次为 Efficiency、Cost tokens；同一任务的合并单元格在此按行重复列出。模型标识保持原文；全部 252 个数值已与同页版式提取（p069.layout.txt）逐格比对一致，Efficiency 单位为秒，Cost tokens 为词元数。原表无脚注。

| 任务 | 模型 | LLaMA3.1-70B-Instruct — 效率（秒） | LLaMA3.1-70B-Instruct — 成本（词元） | GPT-4o — 效率（秒） | GPT-4o — 成本（词元） | Claude3.5-sonnet — 效率（秒） | Claude3.5-sonnet — 成本（词元） |
|---|---|---:|---:|---:|---:|---:|---:|
| 生成 | LLaMA3.1-70B-Instruct | 57.65 | 532526 | 88.70 | 597962 | 28.13 | 254849 |
| 生成 | GPT-4o | 52.24 | 473326 | 28.89 | 572293 | 30.33 | 218314 |
| 生成 | Claude3.5-sonnet | 56.60 | 523440 | 120.01 | 650212 | 29.83 | 181096 |
| 生成 | DeepSeek-R1 | 165.46 | 667403 | 357.19 | 1035894 | 114.11 | 403364 |
| 生成 | Claude3.7-sonnet | 197.45 | 1099433 | 295.27 | 1356622 | 140.37 | 370162 |
| 生成 | Gemini-2.0-Flash | 79.50 | 513031 | 86.37 | 633534 | 32.90 | 268521 |
| 重新规划 | LLaMA3.1-70B-Instruct | 18.86 | 443310 | 34.39 | 472922 | 20.93 | 246071 |
| 重新规划 | GPT-4o | 23.46 | 446057 | 12.45 | 485396 | 27.93 | 295167 |
| 重新规划 | Claude3.5-sonnet | 22.50 | 481520 | 22.50 | 481520 | 20.69 | 194654 |
| 重新规划 | DeepSeek-R1 | 80.68 | 448820 | 103.95 | 513290 | 90.86 | 396407 |
| 重新规划 | Claude3.7-sonnet | 77.37 | 813990 | 77.37 | 813990 | 114.56 | 382188 |
| 重新规划 | Gemini-2.0-Flash | 29.08 | 442490 | 26.17 | 429744 | 25.55 | 300561 |
| 执行 | LLaMA3.1-70B-Instruct | 23.91 | 501738 | 38.37 | 441864 | 11.00 | 188536 |
| 执行 | GPT-4o | 28.90 | 520843 | 15.19 | 437761 | 13.02 | 144347 |
| 执行 | Claude3.5-sonnet | 26.08 | 552913 | 41.52 | 443940 | 9.51 | 110938 |
| 执行 | DeepSeek-R1 | 176.39 | 715638 | 189.67 | 590200 | 65.09 | 243360 |
| 执行 | Claude3.7-sonnet | 138.32 | 1048238 | 166.24 | 714437 | 103.18 | 181152 |
| 执行 | Gemini-2.0-Flash | 47.41 | 495885 | 35.89 | 382479 | 11.45 | 135106 |
| 知识问答 | LLaMA3.1-70B-Instruct | 93.41 | 1499388 | 94.30 | 1155639 | 89.32 | 1398278 |
| 知识问答 | GPT-4o | 92.90 | 1277977 | 57.15 | 1113560 | 84.99 | 1230547 |
| 知识问答 | Claude3.5-sonnet | 84.24 | 1486147 | 76.94 | 1304633 | 99.93 | 1353282 |
| 知识问答 | DeepSeek-R1 | 111.49 | 1195417 | 125.60 | 1122352 | 129.62 | 1400946 |
| 知识问答 | Claude3.7-sonnet | 102.67 | 1269863 | 116.72 | 1136742 | 122.89 | 1534442 |
| 知识问答 | Gemini-2.0-Flash | 79.52 | 1198449 | 77.29 | 1016287 | 79.55 | 1183173 |
| 感知 | LLaMA3.1-70B-Instruct | 2.81 | 31078 | 5.63 | 34323 | 6.64 | 53736 |
| 感知 | GPT-4o | 2.72 | 34762 | 11.70 | 40066 | 6.09 | 46445 |
| 感知 | Claude3.5-sonnet | 3.42 | 34274 | 3.80 | 32736 | 5.60 | 35800 |
| 感知 | DeepSeek-R1 | 4.74 | 33751 | 5.31 | 33659 | 7.39 | 42275 |
| 感知 | Claude3.7-sonnet | 4.98 | 34771 | 8.34 | 129661 | 6.57 | 36999 |
| 感知 | Gemini-2.0-Flash | 3.89 | 40383 | 5.14 | 31926 | 8.80 | 139581 |
| 选择 | LLaMA3.1-70B-Instruct | 12.38 | 117411 | 11.70 | 249875 | 14.62 | 272634 |
| 选择 | GPT-4o | 10.28 | 217022 | 11.10 | 131609 | 11.66 | 231321 |
| 选择 | Claude3.5-sonnet | 11.35 | 228091 | 11.00 | 228980 | 20.69 | 194654 |
| 选择 | DeepSeek-R1 | 28.12 | 242062 | 30.63 | 253521 | 33.57 | 264609 |
| 选择 | Claude3.7-sonnet | 27.80 | 260764 | 25.87 | 246009 | 43.46 | 288882 |
| 选择 | Gemini-2.0-Flash | 15.33 | 237176 | 16.94 | 230842 | 18.17 | 258228 |
| 能力 | LLaMA3.1-70B-Instruct | 9.84 | 204913 | 10.37 | 187728 | 10.25 | 191372 |
| 能力 | GPT-4o | 8.67 | 186424 | 6.38 | 161914 | 15.08 | 168944 |
| 能力 | Claude3.5-sonnet | 8.56 | 235769 | 9.49 | 208544 | 10.64 | 210192 |
| 能力 | DeepSeek-R1 | 42.02 | 254229 | 56.14 | 259370 | 38.40 | 225218 |
| 能力 | Claude3.7-sonnet | 18.53 | 304894 | 14.74 | 398463 | 20.38 | 274046 |
| 能力 | Gemini-2.0-Flash | 9.81 | 172790 | 10.18 | 176777 | 9.39 | 171376 |

69
> 本页表格／图内信息已直接整理入上方译段，转写证据见 `sections/p069.visual-zh.md`。

## PDF 第 70 页
![原页呈现 p70](images/a36-070.png)
<!-- PDF p70, part 1/1; source_sha256 6dd9c4a3328e228652e54e1f81528997969dc3f5eea2d7369025f87c65c698ca -->

## E.2 通过 Reflexion 结合 LLM 与 LRM 的详细信息

> 译注（native_limit，图 6–8）：以下三个代码块逐字复现同页版式提取文本（p070.layout.txt，仅将 Round N 译为“第 N 轮”），只保留提取所得标签的相对位置；它们不是曲线图，不含数据点，也不能证明模型、轮次与刻度之间的空间配对已核实。原生文本提取（p070-01.txt）中的 `1020`、`4050` 为相邻刻度字形的提取粘连，不得读作一千零二十、四千零五十，也不据此拆解。按冻结原图（images/a36-070.png，SHA256 7052bfc29d414091222e188b6201b3748f4b6a718bf63d7bd0040f735781d107）的同 SHA 读图证据（sections/p070.visual-zh.md），径向刻度为：图 6 左/中/右 0–25–50–75–100 ／ 0–10–20–30–40 ／ 0–25–50–75–100；图 7 左/中/右 0–25–50–75–100 ／ 0–25–50–75 ／ 0–25–50–75–100；图 8 左/中/右 0–10–20–30–40–50–60 ／ 0–25–50–75 ／ 0–25–50–75–100。原图未注明径向指标名称或单位，未标注曲线点数值；不估值、不推算性能值。

```text
             L3.1-70B                                         GPT-4o                                     CL3.5
         CL3.5             GPT-4o                     CL3.5           GPT-4o                     CL3.5           GPT-4o

                                75        100                              30    40                                  75    100
                    0     25 50                                 0    10 20                                 0   25 50
 DS-R1                               L3.1-70B DS-R1                             L3.1-70B DS-R1                            L3.1-70B

         CL3.7           Gemini-2.0                    CL3.7         Gemini-2.0                CL3.7         Gemini-2.0
                 ReAct          第 1 轮               第 2 轮          第 3 轮            第 4 轮          第 5 轮
```

图 6：Plan 在 Reflexion 各轮迭代中的性能变化趋势。

```text
             L3.1-70B                                         GPT-4o                                     CL3.5
         CL3.5             GPT-4o                     CL3.5           GPT-4o                     CL3.5           GPT-4o

                         50         75 100                                 50
                                                                                 75
                                                                                                                50   75 100
                                                                      25
 DS-R1              0 25             L3.1-70B DS-R1             0               L3.1-70B DS-R1             0 25           L3.1-70B

         CL3.7         Gemini-2.0                      CL3.7         Gemini-2.0                CL3.7         Gemini-2.0
                 ReAct        第 1 轮                 第 2 轮          第 3 轮            第 4 轮          第 5 轮
```

图 7：Re-Plan 在 Reflexion 各轮迭代中的性能变化趋势。

```text
             L3.1-70B                                         GPT-4o                                     CL3.5
         CL3.5             GPT-4o                     CL3.5           GPT-4o                     CL3.5           GPT-4o

                                          60                                     75                                  75 100
                              30   4050                                    50                                   50
                    0    1020                                   0
                                                                      25
                                                                                                           0 25
 DS-R1                               L3.1-70B DS-R1                             L3.1-70B DS-R1                            L3.1-70B

         CL3.7           Gemini-2.0                    CL3.7         Gemini-2.0                CL3.7         Gemini-2.0
                 ReAct          第 1 轮               第 2 轮          第 3 轮            第 4 轮          第 5 轮
```

图 8：Plan Execute 在 Reflexion 各轮迭代中的性能变化趋势。

70

> 本页按第 49–71 页审读发现加注（雷达图版式 native_limit，`1020`/`4050` 不按常识拆解，补同 SHA 读图刻度），原选定译稿 sections/p070-01.md 保持不动；处置记录见 evidence/findings-disposition.json。
> 本页译段为修订版 `sections/p070-01.revised.md`；冻结选定译稿 `sections/p070-01.md`（SHA256 893c1a2dca2c93b16ebf5ea796af203172d7c0b25d1b0bba115bab1c81bbf38c）未改动。

### 第 70 页原图信息转写与中译（编者辅助读图，待父核；源文件 `sections/p070.visual-zh.md`）

## Figure 6

### 原文转写

**标题：** Figure 6: Performance trends across Reflexion iterations for Plan.

| 项目 | 左侧子图 | 中间子图 | 右侧子图 |
|---|---|---|---|
| 子图标题 | L3.1-70B | GPT-4o | CL3.5 |
| 周向标签（从右侧起，逆时针） | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 |
| 径向数字标注（由内向外） | 0；25；50；75；100 | 0；10；20；30；40 | 0；25；50；75；100 |
| 径向轴名称、单位 | 未标示 | 未标示 | 未标示 |

**共用图例（从左至右）：**

| 线条颜色 | 原文 |
|---|---|
| 棕色 | ReAct |
| 紫色 | Round 1 |
| 红色 | Round 2 |
| 绿色 | Round 3 |
| 橙色 | Round 4 |
| 蓝色 | Round 5 |

无曲线点数值标注，无图内脚注。

### 中文对照

- **图题：** 图 6：Plan（规划）在各次 Reflexion 迭代中的性能变化趋势。
- **子图标题与周向标签：** `L3.1-70B`、`GPT-4o`、`CL3.5`、`DS-R1`、`CL3.7`、`Gemini-2.0` 均为模型标识，原样保留。
- **图例：**
  - `ReAct`：方法标识，原样保留。
  - `Round 1`：第 1 轮。
  - `Round 2`：第 2 轮。
  - `Round 3`：第 3 轮。
  - `Round 4`：第 4 轮。
  - `Round 5`：第 5 轮。

### 不能核清的具体位置

- 无无法辨认的文字。左侧子图的径向刻度 `25` 与曲线邻近，但可辨认。
- 原图未提供径向指标名称或单位，也未标注各曲线点的具体数值；不据曲线位置估值。

## Figure 7

### 原文转写

**标题：** Figure 7: Performance trends across Reflexion iterations for Re-Plan.

| 项目 | 左侧子图 | 中间子图 | 右侧子图 |
|---|---|---|---|
| 子图标题 | L3.1-70B | GPT-4o | CL3.5 |
| 周向标签（从右侧起，逆时针） | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 |
| 径向数字标注（由内向外） | 0；25；50；75；100 | 0；25；50；75 | 0；25；50；75；100 |
| 径向轴名称、单位 | 未标示 | 未标示 | 未标示 |

**共用图例（从左至右）：**

| 线条颜色 | 原文 |
|---|---|
| 棕色 | ReAct |
| 紫色 | Round 1 |
| 红色 | Round 2 |
| 绿色 | Round 3 |
| 橙色 | Round 4 |
| 蓝色 | Round 5 |

无曲线点数值标注，无图内脚注。

### 中文对照

- **图题：** 图 7：Re-Plan（重新规划）在各次 Reflexion 迭代中的性能变化趋势。
- **子图标题与周向标签：** `L3.1-70B`、`GPT-4o`、`CL3.5`、`DS-R1`、`CL3.7`、`Gemini-2.0` 均为模型标识，原样保留。
- **图例：**
  - `ReAct`：方法标识，原样保留。
  - `Round 1`：第 1 轮。
  - `Round 2`：第 2 轮。
  - `Round 3`：第 3 轮。
  - `Round 4`：第 4 轮。
  - `Round 5`：第 5 轮。

### 不能核清的具体位置

- 无无法辨认的文字。
- 原图未提供径向指标名称或单位，也未标注各曲线点的具体数值；不据曲线位置估值。

## Figure 8

### 原文转写

**标题：** Figure 8: Performance trends across Reflexion iterations for Plan Execute.

| 项目 | 左侧子图 | 中间子图 | 右侧子图 |
|---|---|---|---|
| 子图标题 | L3.1-70B | GPT-4o | CL3.5 |
| 周向标签（从右侧起，逆时针） | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 |
| 径向数字标注（由内向外） | 0；10；20；30；40；50；60 | 0；25；50；75 | 0；25；50；75；100 |
| 径向轴名称、单位 | 未标示 | 未标示 | 未标示 |

**共用图例（从左至右）：**

| 线条颜色 | 原文 |
|---|---|
| 棕色 | ReAct |
| 紫色 | Round 1 |
| 红色 | Round 2 |
| 绿色 | Round 3 |
| 橙色 | Round 4 |
| 蓝色 | Round 5 |

无曲线点数值标注，无图内脚注。

### 中文对照

- **图题：** 图 8：Plan Execute（规划执行）在各次 Reflexion 迭代中的性能变化趋势。
- **子图标题与周向标签：** `L3.1-70B`、`GPT-4o`、`CL3.5`、`DS-R1`、`CL3.7`、`Gemini-2.0` 均为模型标识，原样保留。
- **图例：**
  - `ReAct`：方法标识，原样保留。
  - `Round 1`：第 1 轮。
  - `Round 2`：第 2 轮。
  - `Round 3`：第 3 轮。
  - `Round 4`：第 4 轮。
  - `Round 5`：第 5 轮。

### 不能核清的具体位置

- 无无法辨认的文字。左侧子图的径向刻度 `10`、`20` 与曲线邻近，但可辨认。
- 原图未提供径向指标名称或单位，也未标注各曲线点的具体数值；不据曲线位置估值。

本页无表格、源码、配置、提示或输出框。

## PDF 第 71 页
![原页呈现 p71](images/a36-071.png)
<!-- PDF p71, part 1/1; source_sha256 bf5bfb6569c2ca0702199220185aeb085c2e11841c6de1fcd71d97fe41888360 -->

本页只有图 9–11（三组雷达图）及图注，无其他正文。原生文本与版式提取都只得到模型名、刻度和图例字串，没有曲线与数据点；图注以下译出，图内信息按编者辅助读图转写整理（原图 images/a36-071.png，SHA256 dc0fa41d13fe4871312c75bf31cd5a30e225759fba57b0b0628c8aed579cf866，与冻结包同一 SHA；转写证据见 sections/p071.visual-zh.md）。每个子图有六个方向标签，均为行动者模型标识；曲线对应 ReAct 与 Reflexion 第 1–5 轮。各条曲线没有逐点数值标注，不据曲线位置估值，也不推算性能值。

**图 9：工具感知在 Reflexion 各次迭代中的性能趋势。**（原文：Figure 9: Performance trends across Reflexion iterations for Tool Awareness.）

| 项目 | 左侧子图 | 中间子图 | 右侧子图 |
|---|---|---|---|
| 子图标题 | L3.1-70B | GPT-4o | CL3.5 |
| 方向标签（从右侧起，逆时针） | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 |
| 径向刻度 | 0；25；50；75；100 | 0；25；50；75；100 | 0；25；50；75；100 |

图例（从左到右）：ReAct（方法标识，保留原文）；Round 1 第 1 轮；Round 2 第 2 轮；Round 3 第 3 轮；Round 4 第 4 轮；Round 5 第 5 轮。原图未注明径向指标名称或单位。

> 读图限定：中间及右侧子图左右两端的方向标签与邻图标签局部挤靠、重叠；可辨识的标签已分别按所属子图列出。 各条曲线没有逐点数值标注，不能据此精确转写数据点数值；未估值。

**图 10：工具选择在 Reflexion 各次迭代中的性能趋势。**（原文：Figure 10: Performance trends across Reflexion iterations for Tool Selection.）

| 项目 | 左侧子图 | 中间子图 | 右侧子图 |
|---|---|---|---|
| 子图标题 | L3.1-70B | GPT-4o | CL3.5 |
| 方向标签（从右侧起，逆时针） | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 |
| 径向刻度 | 0；25；50；75；100 | 0；25；50；75；100 | 0；25；50；75；100 |

图例（从左到右）：ReAct（方法标识，保留原文）；Round 1 第 1 轮；Round 2 第 2 轮；Round 3 第 3 轮；Round 4 第 4 轮；Round 5 第 5 轮。原图未注明径向指标名称或单位。

> 读图限定：相邻子图之间，右向的 `L3.1-70B` 与下一子图左向的 `DS-R1` 标签局部挤靠；已按所属子图分别转写。 各条曲线没有逐点数值标注，不能据此精确转写数据点数值；未估值。

**图 11：工具能力在 Reflexion 各次迭代中的性能趋势。**（原文：Figure 11: Performance trends across Reflexion iterations for Tool Capability.）

| 项目 | 左侧子图 | 中间子图 | 右侧子图 |
|---|---|---|---|
| 子图标题 | L3.1-70B | GPT-4o | CL3.5 |
| 方向标签（从右侧起，逆时针） | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 | L3.1-70B；GPT-4o；CL3.5；DS-R1；CL3.7；Gemini-2.0 |
| 径向刻度 | 0；25；50；75；100 | 0；25；50；75；100 | 0；25；50；75；100 |

图例（从左到右）：ReAct（方法标识，保留原文）；Round 1 第 1 轮；Round 2 第 2 轮；Round 3 第 3 轮；Round 4 第 4 轮；Round 5 第 5 轮。原图未注明径向指标名称或单位。

> 读图限定：相邻子图之间的水平方向标签局部挤靠，部分标签也与曲线或圆周线相交；可辨识文本已按所属子图列出。 多条曲线高度重合，且没有逐点数值标注，不能精确转写各轮的数据点数值；未估值。

71
> 本页表格／图内信息已直接整理入上方译段，转写证据见 `sections/p071.visual-zh.md`。
