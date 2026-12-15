> 原作见[原文](https://arxiv.org/abs/2502.04644v2)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。本书编者借助 AI 翻译、校订并重排图文。

# 智能体推理：用智能体工具增强大语言模型推理能力的精简框架

Junde Wu¹˒², Jiayuan Zhu¹, Yuyuan Liu¹, Min Xu³˒⁴, Yueming Jin²*

¹ 牛津大学，² 新加坡国立大学，³ 卡内基梅隆大学，⁴ MBZUAI

*通讯作者

arXiv:2502.04644v2 [cs.AI] 14 Jul 2025

## 摘要

我们提出 Agentic Reasoning（智能体推理）框架，把能够使用工具的外部智能体接入大语言模型（LLM），增强其推理能力。面对需要深入研究的复杂问题，框架可以动态调用网页搜索、代码执行与结构化记忆。主要创新之一是 Mind-Map（思维导图）智能体。它构建结构化知识图谱，保存推理上下文、跟踪逻辑关系，让模型在频繁使用工具的长推理链上保持连贯。我们还全面考察了 Web-Search（网页搜索）智能体，设计出一种超过此前所有方法的高效搜索机制。将它们用于 DeepSeek-R1，我们在公开模型中取得了当时的最佳成绩（SOTA），表现可与该领域领先的专有模型 OpenAI Deep Research 相比。大量消融实验验证了工具的最佳选择，也证实思维导图与网页搜索智能体能有效增强大模型的推理能力。代码见 https://github.com/theworldofagents/Agentic-Reasoning 。

## 1 引言

近来，OpenAI 的 o1（Jaech 等，2024）、Qwen-QwQ（Team）和 DeepSeek-R1（Team，2024）等大型推理模型借助大规模强化学习，展现出在长序列上逐步推理的出色能力。这给复杂推理任务带来了有希望的解法（Wei 等，2022；Lewkowycz 等，2022；OpenAI），也推动了在更多模型上复现 o1 类推理模式的基础工作（Qin 等，2024；Huang 等，2024；Zhang 等，2024）。DeepSeek-R1 最近表明，训练时对结果采用基于规则的奖励，例如判断一段代码能否成功执行，就可能让模型获得出色的推理能力，在数学和编程上达到 o1 的水平。

现有推理方法在数学和编程这类结构清楚、结果容易验证的领域表现很好。把这些技术用于结构松散或知识密集的任务，依然很难。DeepSeek-R1（Team，2024）也提到，并非每道题都能受益于形式推理。社会科学、伦理学和许多依靠经验的学科会用到抽象概念、通行见解、事实查证、复杂逻辑关系的理解或道德推理。模型把数学或编程的推理方式硬套到这些领域，结果往往有误或过于僵化。要让推理模型走出已有的应用领域，就得开发能照顾这些特殊需求的方法。

要深思熟虑地回答开放问题，往往要广泛研究、反复核实、检索信息、做计算分析，还要理清复杂的逻辑关系。这些也是人类推理的基本步骤。人们在这个过程中很依赖外部工具，会在网上搜集信息，用计算工具做定量分析，用白板和思维导图整理思路。推理大模型能否同样借助外部工具增强推理，承担不同领域繁重的知识工作？

已有研究尝试把搜索或检索增强生成（RAG）融入推理（Shao 等，2024；Khaliq 等，2024；Islam 等，2024；Li 等，2025）。知名例子有 Gemini 和 OpenAI 的 Deep Research。这些都是专有模型，具体方法并未公开。开源模型主要尝试在推理时接入检索与网页搜索，表现与闭源模型仍有明显差距。

我们提出的 Agentic Reasoning 把基于大模型的外部智能体当作工具。大模型推理时把特定任务分给辅助智能体，由此提高整体解题能力。我们试着把多种智能体接入推理过程，经过大量实验，发现三种关键智能体在不同问题的一般推理中都很有效。网页搜索智能体从网上取回相关信息，补充模型知识。代码智能体执行计算分析和编程任务，支持定量推理。最后是我们称为 Mind-Map 的记忆智能体。它根据推理上下文构建知识图谱，像人画思维导图那样组织复杂逻辑关系。三者配合，让模型能更高效、更准确地处理复杂问题，开展深度研究。

我们在需要复杂推理能力的通用知识密集型基准上评价模型，分为两类任务，一是解答专家级问题，二是针对现实中的专家级任务开展深度研究。

对于专家级问题，我们采用新发布的 Humanity’s Last Exam（Phan 等，2025），它考查人工智能在众多学科的表现。如表 1 所示，我们的准确率创下 23.8% 的新高，比原始模型提高 14.4%。与内部采用更强推理模型的专有系统 OpenAI Deep Research 相比，开源和闭源之间的差距缩至 2.8%。

![表 1](images/a32-007.png)

表 1　在 Humanity’s Last Exam 上，使用 DeepSeek-R1 的准确率达到 23.8%，比基础模型提高 14.4%，与采用更强内部推理模型的专有系统 OpenAI Deep Research 只差 2.8%。

|模型|准确率 (%)|
|---|---|
|GPT-4o†|3.3|
|Grok-2†|3.8|
|Claude 3.5 Sonnet†|4.3|
|Gemini Thinking†|6.2|
|OpenAI o1†|9.1|
|DeepSeek-R1|9.4|
|OpenAI o3-mini (medium)†|10.5|
|OpenAI o3-mini (high)†|13.0|
|Agentic Reasoning 搭配  R1|23.8 (+14.4)|
|Perplexity deep research †|21.1|
|OpenAI deep research †|26.6|

† 表示专有模型。

对于现实中的专家级任务，领域专家评估后认为 Agentic Reasoning 能有效地将复杂的人工调查自动化。这表明它有潜力简化费时费力的流程，提高知识密集型领域的生产率。

我们的工作有四点贡献。

- 提出精简的 Agentic Reasoning 框架，将基于大模型的外部智能体工具接入推理。实验找到了三种普遍有效的工具，即网页搜索、编程和思维导图智能体。
- 探索网页搜索智能体的设计，找到一种超过以往搜索或 RAG 方法的策略。
- 开发基于知识图谱的思维导图来辅助推理，增强模型处理复杂逻辑和维持长链推理连贯性的能力。
- 在专家级解题与深度研究任务上评估方法，在多项基准上取得当时最佳成绩，在人工评价中超过以往方法。

## 2 方法

### 2.1 智能体推理流程

我们的核心思路是把基于大模型的外部智能体引入推理。推理时，模型可以把它们当作工具来解题，同时用结构化记忆保存推理上下文。整个流程中，网页搜索智能体和代码智能体负责解题，名叫 Mind-Map 的知识图谱智能体负责记忆。

推理大模型可以动态决定何时调用外部智能体工具。如图 1 所示，它会按需在推理序列里插入专用词元，分为网页搜索词元、编程词元和思维导图调用词元。生成这些词元时，模型也会生成一条发给外部智能体的查询消息。

检测到这种词元后，推理会暂时停止，系统取出查询和推理上下文，将查询发给对应的外部智能体。智能体同时考虑收到的查询和推理上下文，尽可能向主推理链返回最切题的结果。结果重新进入推理链，模型用更新后的知识继续推断。上述检索与推理按需反复进行，模型不断修正推理，直至得到经过充分推导的最终答案。

![图 1](images/a32-001.png)

图 1　Agentic Reasoning 的整体流程。收到问题后，推理大模型可以调用网页搜索智能体获取外部信息，调用编程智能体做定量计算，还能让思维导图智能体以结构化方式记住推理上下文，从而给出全面的解决方案。

> 本书编者补译（图中文字）　问题　截至 2024 年第四季度，中型零售商 X 在美国西南部经营 50 家店。它希望在即将到来的假日季将存货过多的成本降低 10%，同时让畅销品供货率维持在至少 98%。X 零售公司该怎样预测下季度各店的最佳库存量，兼顾尽量降低成本和高水平服务？
>
> 大语言模型推理，工具为搜索和代码。我需要找出有关的外部经济指标［网页搜索］。查询美国 2024 年第四季度的通胀与 CCI。正在搜索……“……截至 2024 年第四季度，美国通胀率为 2.7%，消费者信心指数（CCI）为 109……”结果为通胀 2.7%、CCI 109。
>
> ……要模拟通胀和消费情绪变化下的需求波动，我得查找相关经济指标下的历史销售数据［网页搜索］……正在搜索……接下来可以用带外生回归变量的 ARIMAX 预测各店销售额［代码］……编程中……请求为“给定……用 ARIMAX 预测第四季度各店销售额”，结果为“预计销售额将是……”综合这些信息，策略是［思维导图］。
>
> 思维导图中，高通胀削弱购买力，低 CCI 降低消费信心，两者都会加大需求波动。供应链提前期推迟再订货时点。购买力和消费信心下降拉低预期销售额，需求波动增大其不确定性。需求波动与再订货时点都会增加安全库存需求。预计销售额指导库存调整，安全库存需求也影响调整。调整库存能优化库存周转、维持 98% 的供货率、降低过量库存成本，进而分别降低积压风险并平衡缺货风险、提高顾客满意度、提升利润率。

本书编者按图转写代码，保留断行及省略。

```text
...SARIMAX( sales,
exog=[cci, inflation],
order=(1,1,1), seasonal_orde
r=(0,1,1,4))
results = model.fit()
exog_future =
pd.DataFrame({"cci":
[115], "inflation": [3.5]},
index=[pd.Timestamp("2025-
03-31")])
Forecast = ...
```

### 2.2 思维导图智能体

我们构建思维导图，实时存储并组织推理模型的上下文。它把原始推理链转换成结构化知识图谱。具体来说，我们使用构图大模型从推理链中提取实体，识别相关实体之间的语义关系，过程类似 GraphRAG（Edge 等，2024）。

思维导图有两个主要功能。第一，把推理上下文分成不同的组，再逐组概括。我们对知识图谱做社区聚类（Traag 等，2019），让大模型给每组写一份简短摘要。

第二，可以向知识图谱提出具体问题，例如“杰森的外曾祖父是谁？”我们在图谱上采用标准 RAG（Edge 等，2024），取回相关信息，返回查询结果。

这两项功能让思维导图参与推理的两个关键环节。其一，它向外部工具提供推理上下文，让工具能给出更贴合语境的回答。大模型综合各个聚类组的摘要，生成这份上下文。

其二，推理模型在长时间推理中遇到不确定之处或跟丢线索时，可以把思维导图当作外部记忆来查询，找回相关信息，顺畅地继续推理。这样，模型就能让长推理链贯穿多个拆分后的任务和工具调用，又不遗漏关键信息。

### 2.3 网页搜索智能体

系统调用搜索智能体，从网上检索最相关的文档。它由查询拆分、搜索服务、重排服务和 RAG 四部分组成。

推理模型生成网页查询后，将其发给网页搜索智能体。智能体先把它重新组织成一条或多条适合 Google 或 Bing 这类搜索引擎的查询。具体做法是把原查询和从思维导图取回的推理上下文一起交给大模型，请它生成更合适的查询。例如，原查询是“搜索外部经济指标”，上下文是“我们要为美国一家零售商寻找 2024 年第四季度的最佳投资策略”，智能体就会将它拆成“美国 2024 年第四季度通胀率”“美国 2024 年第四季度 CCI”等更具体的查询。随后，查询依次发到搜索引擎，搜索引擎返回相关网页。

拿到每条细化查询对应的网页后，我们用重排模型按网页与原查询及上下文的契合程度排序。计算排名前十的网页的平均相关性得分。如果低于预设阈值，网页搜索智能体就回到上一步，进一步细化查询。

重排完成后，系统保存相关性得分高于阈值的网页，用 RAG 提取有用信息。每条细化查询都经过 RAG 生成一份自然语言回答。最后，大模型结合原查询和推理上下文，把这些回答整合成一段连贯的文字，再将它放入主推理过程，让外部信息加强逻辑连贯性，又不打断推理。

### 2.4 编程智能体

我们发现，把编程任务交给专门的编程大模型，比直接让推理模型生成代码更高效。推理模型把相关上下文和查询消息交给编程大模型。后者编写所需代码，通过编译器执行并返回结果。推理模型得以专注于核心推理过程，免受编程任务干扰，推理链也能更长、更连贯。

编程请求采用下列格式。“请结合〈来自思维导图的推理上下文〉编写代码，执行〈推理模型发出的代码消息〉，以回答〈用户查询〉。”原始模板为 `Write code to perform <code message from reasoning model> given the context <reasoning context from Mind-Map> to answer the query <user query>.`。我们要求编程大模型始终用自然语言返回输出，让结果与推理模型顺畅衔接。

![图 2](images/a32-002.png)

图 2　复杂医疗决策问题案例。

> 本书编者补译（图中文字）　图中问题　一名 68 岁男性患中重度慢性阻塞性肺疾病（COPD）12 年，FEV₁ 为预计值的 45%，PaO₂ = 58 mmHg，PaCO₂ = 48 mmHg。新诊断心力衰竭，左心室射血分数 LVEF = 35%。现呼吸困难加重，运动耐量下降。怎样改善肺功能又不加重心脏症状？
>
> 以下均为原图中的模型输出，仅作论文案例。
>
> 推理中……［代码］用肺泡气方程，将肺泡 PAO2PAO2 的目标设为约 140 mmHg。预计即使有肺泡与动脉氧分压差，动脉 PaO₂ 仍可能达到 ≥65≥65 mmHg。$P_A O_2 = F_i O_2 \times (P_{atm} - P_{H_2O}) - \frac{P_a CO_2}{R}$
>
> 因此，以 28% FiO₂ 为起点或许合理。实际中，临床医生常先通过文丘里面罩补给 24–28% 的氧气（或用鼻导管提供近似浓度），再调整供氧，使 COPD 患者的 SpO₂ 保持在 88–92% 左右，以免过度抑制呼吸驱动或引起严重高碳酸血症。
>
> ……［网页搜索］COPD 合并心力衰竭时的最佳 PEEP 水平。建议采用低至中等 PEEP（5–10 cm H₂O），以改善氧合，同时避免显著减少心衰患者的静脉回流。
>
> ……给予约 28% FiO₂，考虑较低的 PEEP/CPAP（4–5 cm H₂O），适度增加肺泡通气量，逐步调整利尿剂用量来控制液体超负荷，避免前负荷下降过多。

## 3 实验

### 3.1 实现细节

实验默认以 DeepSeek-R1 为主推理模型。网页搜索智能体的查询拆分与 RAG 由 DeepSeek-V3（Liu 等，2024）处理。所有模型生成时最多使用 32,768 个词元，温度为 0.7，top_p 为 0.8，top_k 为 20，重复惩罚为 1.05。搜索引擎使用 Bing，取最相关的 20 个页面。重排模型采用 Cohere Rerank 3.5，以前 10 页平均相关性得分 0.7 为阈值，判断是否需要迭代细化查询，最多迭代三次。我们还选择相关性得分超过 0.7 的网页做 RAG。思维导图智能体中的知识图谱构建和 Graph-RAG 检索也都由 DeepSeek-V3 完成。编程智能体用 claude-3.5-sonnet 生成代码，用 Python 3.11 执行。默认报告 pass1 结果。

### 3.2 解答专家级问题

Agentic Reasoning 可以在推理中调用外部工具来解答专家级问题。除前面提过的 Humanity’s Last Exam 外，我们还在两个数据集上评估。GPQA（Rein 等，2023）是博士水平的科学选择题问答基准。GAIA（Mialon 等，2023）是面向人工智能体的基准，考查推理、浏览网页和熟练使用工具等多种能力。

![表 2](images/a32-008.png)

表 2　GPQA 数据集物理、化学、生物三科的表现。

|方法|物理|化学|生物|总计|
|---|---|---|---|---|
|直接推理|||||
|QwQ-32B|75.6|39.8|68.4|58.1|
|Llama3.3-70B|54.7|31.2|52.6|43.4|
|DeepSeek-R1|86.8|56.1|63.8|71.5|
|GPT-4o†|59.5|40.2|61.6|50.0|
|o1†|92.8|64.7|69.2|78.0|
|o3-mini-low†|-|-|-|70.6|
|o3-mini-mid†|-|-|-|76.8|
|o3-mini-high†|-|-|-|79.7|
|在推理时检索或搜索|||||
|RAgent 搭配 QwQ-32B|76.7|46.2|68.4|61.6|
|RAgent 搭配 DeepSeek-R1|87.7|58.2|65.7|72.9|
|SearchO1 搭配 QwQ-32B|77.9|47.3|78.9|63.6|
|SearchO1 搭配 DeepSeek-R1|90.2|61.3|71.4|74.6|
|Agentic Reasoning|||||
|本文方法 搭配 QwQ-32B|88.1|58.3|79.6|69.7|
|本文方法 搭配 DeepSeekR1|94.5|73.7|80.5|81.2|

如表 2 所示，把 Agentic Reasoning 用在 DeepSeek-R1 这样的强推理模型上，取得了当时的最佳成绩，甚至超过表现最好的专有模型 o3-mini-high。与基础模型 DeepSeek-R1 相比，我们的方法使总体表现提高了近 10%。与此前在推理时搜索的方法（Li 等，2025；Islam 等，2024）相比，Agentic Reasoning 对推理的增强更明显，总体超过 Search-O1 约 5%。我们还表明，这种方法对不同推理模型普遍有效。例如在 QwQ（Yang 等，2024）上，基础模型准确率提高了 10% 以上。

在 GAIA 上（表 3），Agentic Reasoning 取得了当时所有公开方法中的最佳成绩。OpenAI 的 Deep Research 使用其专有高性能推理模型。我们的方法在第一级和第二级任务上超过它，在第三级将差距缩至 2.26%。完成 GAIA 需要同时具备高级推理、网页浏览和熟练运用工具的能力。结果表明，Agentic Reasoning 善于处理复杂任务，在不同问题领域也保持了很强的泛化能力。

![表 3](images/a32-009.png)

表 3　GAIA 各难度级别的表现。

|GAIA|级别 1|级别 2|级别 3|平均|
|---|---|---|---|---|
|Langfun|58.06|51.57|24.49|49.17|
|InspectReAct|67.92|59.30|30.77|57.58|
|h2oGPTe|78.49|64.78|40.82|65.12|
|AgenticReasoning|74.36|69.21|45.46|66.13|
|Open AI Deep Research †|74.29|69.06|47.60|67.36|

我们还给出了复杂医疗决策问题的案例，见图 2。模型自行执行代码计算患者的最佳吸入氧浓度（FiO₂），通过网页搜索获取最准确的呼气末正压（PEEP）值，再综合两项结果确定最佳治疗方案。

### 3.3 深度研究

我们用 FreshWiki 数据集（Shao 等，2024）评价本方法的深度研究能力。该数据集精选了近期的优质维基百科文章。我们直接把主题告诉模型，请它写一篇文章，用 ROUGE 和实体召回率评估文章质量。这项任务要求全面分析长文生成，同时突出了偏差传递与事实一致性等关键挑战。

我们还在开放式深度研究任务上评价 Agentic Reasoning。一组金融、医学和法律领域的博士水平专家受邀各拟 15 至 30 道紧贴本领域的专业研究问题，出题要求是至少要深入研究 20 分钟才能全面回答。共收集到 56 道题。专家从趣味性、组织结构、相关性、覆盖度四方面审阅生成的文章。详见附录。

我们使用相同的底层推理模型 DeepSeek-R1，将本方法与多种搜索增强推理方法比较，包括 RAG、RAgent（Islam 等，2024）、Search-O1（Li 等，2025），以及采用更复杂智能体工作流程的 STORM（Shao 等，2024）。我们也在深度研究任务上与专有系统 Gemini Deep Research[^1] 比较。

如表 4 和表 5 所示，在所有基准上，Agentic Reasoning 始终胜过全部基于 RAG 和搜索的方法，也超过了 Gemini Deep Research。这些结果说明，结构化推理和工具增强框架能有效地支持更深入、更高效的研究。

[^1]: 目前，高昂的付费门槛限制了 OpenAI Deep Research 实验。

![表 4](images/a32-010.png)

表 4　与人工撰写文章比较。

||ROUGE-1|ROUGE-L|实体召回率|
|---|---|---|---|
|直接生成|27.32|13.13|6.11|
|RAG|29.14|14.23|8.84|
|RAgent|30.04|14.21|9.08|
|Search-O1|41.56|16.08|12.88|
|STORM|47.93|17.42|15.43|
|本文方法|54.10|19.62|18.77|

![表 5](images/a32-011.png)

表 5　深度研究文章的人工评价（1–5 分）。

||趣味性|组织结构|相关性|覆盖度|
|---|---|---|---|---|
|直接生成|1.2|1.6|1.2|1.7|
|RAG|1.4|2.1|1.9|2.3|
|RAgent|1.6|2.3|1.6|2.6|
|Search-O1|2.5|2.8|2.1|3.2|
|STORM|2.9|3.2|2.9|3.7|
|Gemini-DR†|2.7|2.5|2.3|3.0|
|本文方法|3.7|4.6|4.2|4.1|

### 3.4 分析

#### 3.4.1 工具箱消融实验

我们用实验考察接入不同工具的影响，发现工具的质量远比数量重要。在多种任务中，包括要求专家级水平的任务，网页搜索、编程和思维导图三个智能体的组合最有效。如图 3 所示，我们在 GPQA 上评估了 Hugging Face 默认的七工具智能体工具箱和含 109 种工具的 LangChain。出乎意料的是，添加更多工具往往增加了误选工具的风险，导致表现下降。翻译、解释代码等许多能力已经内化在推理模型中，外接这些能力是多余的。此外，外部工具的输出不准确，也可能影响回答的整体质量。

图 3 还给出本文所提三种工具的消融实验。我们测试了不同组合，考察各工具的贡献。单独使用时，网页搜索表现最佳，编程和思维导图表现相近。值得注意的是，组合工具会产生协同作用。搜索配合思维导图或配合编程，提升都超过两者各自增益之和。网页搜索、思维导图和编程三者同时接入，效果最好。

![图 3](images/a32-003.png)

图 3　推理中不同工具的影响。绿色为外部工具箱，红色为本文提出的工具组合，蓝线为基础推理模型的总体表现。

> 本书编者补译（图中文字）　纵轴为 GPQA 准确率，从 30 到 100，每格 10。两组图例从浅到深均为物理、化学、生物、总体。横轴从左至右依次为 HuggingFace 智能体工具箱（7 种）、Langchain 智能体工具箱（109 种）、网页搜索、代码、思维导图、搜索加代码、搜索加思维导图、搜索加代码和思维导图（本文）。原图没有逐柱数值标签。

#### 3.4.2 网页搜索智能体设计的消融实验

近期已有大量研究讨论如何将网页搜索引入大模型（Li 等，2025；Lewis 等，2020；Islam 等，2024）。我们在 Agentic Reasoning 中考察多种网页搜索策略，寻找最有效的方案。消融实验首先考察标准 RAG 与知识提炼，后者将检索到的来源概括后用于回答。我们还加入网页搜索智能体中的关键部分，即查询拆分、重排和思维导图提供的推理上下文。结果显示，逐一加入这三项都能改善表现。

意外的是，知识提炼仅与 RAG 配合时有效，与我们采用的三项组件合用时却失效了。主要原因在于它与重排功能重复，而重排在大多数情况下更有效。因此，为取得最佳表现，最终的网页搜索智能体采用 RAG、查询拆分、重排和思维导图提供的推理上下文。

![表 6](images/a32-012.png)

表 6　不同网页搜索方案的比较。

||RAG|知识提炼|查询拆分|重排|思维导图推理上下文|GAPA|
|---|---|---|---|---|---|---|
|Search-O1|✓|✓||||74.6|
|Storm|✓|||||72.7|
||✓||✓|||73.3|
||✓||✓|✓||75.2|
||✓|✓|✓|✓|✓|76.2|
||✓|✓|✓||✓|75.8|
|Agentic Reasoning|✓||✓|✓|✓|76.4|

#### 3.4.3 思维导图的作用

图 3 的定量结果显示，思维导图显著改善了表现。本节详细分析它对推理的影响。它尤其擅长帮助模型在调用工具时维持长程推理，理清复杂逻辑关系。

我们发现，需要更长推理链和更多工具调用的问题本身往往更难，因而准确率更低（图 5）。检查模型的推理过程后，我们发现，大模型长时间推理、频繁调用工具时常常难以保持连贯，可能偏离用户问题、以同样方式重复调用工具，或重犯以前的错误。这些都会损害表现。

我们引入思维导图智能体，帮助模型管理推理记忆，让长程推理连贯并减少错误。图 5 显示，这种机制显著改善表现，对需要更长推理链和更多工具调用的问题尤其如此。思维导图智能体提供的结构化记忆保存了前面的推理步骤，减少了长程推理中常见的失误。

![图 4](images/a32-004.png)

图 4　一道会误导大多数大语言模型的难题，我们答对了。

> 本书编者补译（图中文字）　题目　外科医生是男孩的父亲。他说“我不能给这个孩子做手术，他是我儿子！”医生和男孩是什么关系？
>
> 思考了 17 秒。回答为“医生是男孩的母亲。这个谜题挑战了外科医生通常是男性的假设。关键在于，医生说‘他是我儿子’，这说明两人是亲子关系，家长未必是父亲。性别刻板印象常让人忽略医生可能是母亲。”
>
> Agentic Reasoning 的回答为“医生是男孩的父亲”。

思维导图对高度依赖逻辑关系的任务也特别有帮助。我们发现，它有助于答对那些常常难倒大模型的逻辑陷阱题。一个著名例子是改写过的谜语。“外科医生是男孩的父亲。他说‘我不能给这个孩子做手术，他是我儿子！’这位医生和男孩是什么关系？”如图 4 所示，DeepSeek-R1 花了 17 秒处理这道题，依然答错。GPT 和 Gemini 系列模型也有同样的失败。这些模型常常落入受政治正确语料污染的答案中，看不到显而易见的逻辑结构。在我们的框架里，借助思维导图，模型可以明确分析［外科医生］、［男孩］、［父亲］三个实体之间的逻辑关系，从而得到正确答案。

![图 5](images/a32-005.png)

图 5　思维导图改善了在需要长程推理的题目上的表现。

> 本书编者补译（图中文字）　纵轴为 GPQA 总体准确率，从 65 到 90，每格 5。图例 w/o Mind-Map 表示不使用思维导图，w/ Mind-Map 表示使用思维导图，以文字图例区分两组。横轴为推理词元数和平均工具调用次数，依次为超过 5k（约 7 次）、10k（约 16 次）、15k（约 22 次）、20k（约 31 次）、25k（约 46 次）。每组均用大于号，柱上未标具体值。

这一特性也让思维导图能够增强策略游戏中的演绎推理。我们在经典社交推理游戏狼人杀中测试了这种方法。玩家身份保密，分为村民和狼人。村民要靠讨论找出狼人，狼人要欺骗众人并淘汰玩家，还要避免暴露。

为了评估表现，我们请七位各有五年以上经验的狼人杀玩家与 Agentic Reasoning 模型对战。模型胜率达到 72%，在本次实验中明显超过统计预期胜率和人类表现。去掉思维导图后，胜率降至 36%。

图 6 画出了模型推理过程的思维导图。它对模型根据发言跟踪玩家关系起了关键作用。模型保有结构化的互动记忆，就能更有效地识别欺骗策略、预判投票行为、优化自己的伪装策略。结果表明，思维导图可以帮助组织逻辑，也能有力地支持动态、高风险环境中的策略推理。

![图 6](images/a32-006.png)

图 6　狼人杀第一轮和第二轮的思维导图。8 号玩家为模型。

> 本书编者补译（图中文字）　节点为 1 至 8 号玩家及全体玩家。4 号向全体提到药水并弃票，8 号对全体沉默，投票反对 1 号。7 号投票反对 1 号，倾向于 3 号。2 号质疑 1 号，投票反对 3 号。6 号指控 5 号，投票反对 3 号。5 号投票反对 1 号，支持 3 号。可确认 1 号投票反对 3 号，并指出 3 号是狼；1 号有标为 Claims Prophet（自称预言家）的自环。3 号有标为 Also Claims Prophet（也自称预言家）的自环，并验明 5 号是好人。交叉线束中另有 Votes Against（投票反对）标签，无法可靠配对其起点和终点，尤其不能确认是否有 3 号指向 1 号的边。这属于所供原图的 source_intrinsic_limit（来源图像固有限制），并不证明反向边不存在；此处不作完整投票关系转写。

## 4 相关工作

Auto-GPT（Yang 等，2023）和 LangChain Agents（Pandya 和 Holia，2023）等框架允许模型同外部 API、搜索引擎和计算环境交互，大模型的多智能体协作因此受到关注。这些框架引入了模块化推理，但任务分派往往欠缺优化，也缺少结构化整合，因此在长链推理任务中效果打了折扣。

近期关于大模型分层规划（Luo 等，2023）和特定任务人工智能体（Wu 等，2024）的研究探索了如何组织智能体协作解题。但这些方法仍未把智能体工具深入整合到推理链内部，也没有系统探索怎样组合智能体才能最大限度提高推理表现。

以往许多研究着眼于把搜索能力引入大模型。近期的智能体式 RAG 系统（Khaliq 等，2024；Islam 等，2024；Li 等，2025）让模型能自主决定何时检索、检索什么知识，增强了规划和解题能力。另有研究（Li 等，2025）探索将网页搜索智能体引入 QwQ（Team）等推理模型，显示了搜索增强在结构化推理中的潜力。

现有方法主要关注单个智能体带来的增强，忽略了多种智能体工具可能产生的协同作用。此外，以前的工作尚未将这类工具和 DeepSeek-R1、OpenAI-O1 等最先进的推理模型整合，限制了解决高度复杂任务的成效。

## 5 结论

我们介绍了 Agentic Reasoning，一个整合思维导图、网页搜索和编程来增强大模型推理能力的框架。它提高了解题与深度研究能力，在专家级问答和现实研究任务上超过已有模型。无论定量基准还是人工评价，Agentic Reasoning 都优于现有方法。后续工作将探索特定任务的工具整合及测试时计算，进一步增强人工智能的推理能力。

## 6 局限

尽管 Agentic Reasoning 表现出色，仍有几项局限需要继续研究和改进。

**计算开销与效率。** 接入网页搜索、思维导图、代码执行等多个外部智能体，会显著增加计算成本和推理延迟。这些组件让推理更深入，但串行调用形成瓶颈，限制了实时应用。今后可以探索给智能体排优先级、设计缓存策略或自适应调用机制，在不牺牲准确率的情况下提高效率。

**依赖外部知识来源。** Agentic Reasoning 的成效取决于检索所得知识的质量，网页搜索尤其如此。系统缺少内置的验证机制来评估来源是否可信，容易受到错误信息或有偏内容的影响。如果检索时能考虑可信度，例如引入事实核查智能体，或按来源可靠性评分加权，或可缓解风险，提高在知识密集型领域的稳健性。

**可解释性与可信度。** 思维导图智能体提供了结构化推理记忆，决策过程整体仍高度依赖大模型。这带来幻觉风险，可能让整个推理过程偏离正轨，在复杂多步任务中尤其如此。在医疗人工智能或法律推理等利害攸关的领域，微小的不准确也可能造成重大后果。要确保可靠，还需事实核验、置信度估计或人工参与监督等额外保障，降低由大模型主导推理带来的风险。

## 致谢

Junde Wu 获英国工程与自然科学研究委员会（EPSRC，项目 EP/S024093/1）及 GE HealthCare 资助。Jiayuan Zhu 获 EPSRC（项目 EP/S024093/1）及瑞士埃桑 Ares Trading S.A. 的 Merck Healthcare 全球健康研发部门资助。该公司为德国达姆施塔特 Merck KGaA 的关联企业，Crossref 资助方标识为 10.13039/100009945。Yueming Jin 获新加坡国立大学教育部一级项目资助（24-1250-P0001）。

## 参考文献

Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven Truitt, and Jonathan Larson. 2024. From local to global: A graph rag approach to query-focused summarization. arXiv preprint arXiv:2404.16130.

Zhen Huang, Haoyang Zou, Xuefeng Li, Yixiu Liu, Yuxiang Zheng, Ethan Chern, Shijie Xia, Yiwei Qin, Weizhe Yuan, and Pengfei Liu. 2024. O1 replication journey–part 2: Surpassing o1-preview through simple distillation, big progress or bitter lesson? arXiv preprint arXiv:2411.16489.

Shayekh Bin Islam, Md Asib Rahman, KSM Hossain, Enamul Hoque, Shafiq Joty, and Md Rizwan Parvez. 2024. Open-rag: Enhanced retrieval-augmented reasoning with open-source large language models. arXiv preprint arXiv:2410.01782.

Aaron Jaech, Adam Kalai, Adam Lerer, Adam Richardson, Ahmed El-Kishky, Aiden Low, Alec Helyar, Aleksander Madry, Alex Beutel, Alex Carney, et al. 2024. Openai o1 system card. arXiv preprint arXiv:2412.16720.

M Abdul Khaliq, P Chang, M Ma, Bernhard Pflugfelder, and F Miletić. 2024. Ragar, your falsehood radar: Rag-augmented reasoning for political fact-checking using multimodal large language models. arXiv preprint arXiv:2404.12065.

Kuang-Huei Lee, Xinyun Chen, Hiroki Furuta, John Canny, and Ian Fischer. 2024. A human-inspired reading agent with gist memory of very long contexts. arXiv preprint arXiv:2402.09727.

Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, et al. 2020. Retrieval-augmented generation for knowledge-intensive nlp tasks. Advances in Neural Information Processing Systems, 33:9459–9474.

Aitor Lewkowycz, Anders Andreassen, David Dohan, Ethan Dyer, Henryk Michalewski, Vinay Ramasesh, Ambrose Slone, Cem Anil, Imanol Schlag, Theo Gutman-Solo, et al. 2022. Solving quantitative reasoning problems with language models. Advances in Neural Information Processing Systems, 35:3843–3857.

Xiaoxi Li, Guanting Dong, Jiajie Jin, Yuyao Zhang, Yujia Zhou, Yutao Zhu, Peitian Zhang, and Zhicheng Dou. 2025. Search-o1: Agentic search-enhanced large reasoning models. arXiv preprint arXiv:2501.05366.

Aixin Liu, Bei Feng, Bing Xue, Bingxuan Wang, Bochao Wu, Chengda Lu, Chenggang Zhao, Chengqi Deng, Chenyu Zhang, Chong Ruan, et al. 2024. Deepseek-v3 technical report. arXiv preprint arXiv:2412.19437.

Xusheng Luo, Shaojun Xu, and Changliu Liu. 2023. Obtaining hierarchy from human instructions: an llms-based approach. In CoRL 2023 Workshop on Learning Effective Abstractions for Planning (LEAP).

Grégoire Mialon, Clémentine Fourrier, Craig Swift, Thomas Wolf, Yann LeCun, and Thomas Scialom. 2023. Gaia: a benchmark for general ai assistants. arXiv preprint arXiv:2311.12983.

OpenAI. [Learning to reason with LLMs](https://openai.com/index/learning-to-reason-with-llms/).

Charles Packer, Vivian Fang, Shishir_G Patil, Kevin Lin, Sarah Wooders, and Joseph_E Gonzalez. 2023. Memgpt: Towards llms as operating systems.

Keivalya Pandya and Mehfuza Holia. 2023. Automating customer service using langchain: Building custom open-source gpt chatbot for organizations. arXiv preprint arXiv:2310.05421.

Long Phan, Alice Gatti, Ziwen Han, Nathaniel Li, Josephina Hu, Hugh Zhang, Chen Bo Calvin Zhang, Mohamed Shaaban, John Ling, Sean Shi, Michael Choi, Anish Agrawal, Arnav Chopra, Adam Khoja, Ryan Kim, Richard Ren, Jason Hausenloy, Oliver Zhang, Mantas Mazeika, Tung Nguyen, Daron Anderson, Imad Ali Shah, Mikhail Doroshenko, Alun Cennyth Stokes, Mobeen Mahmood, Jaeho Lee, Oleksandr Pokutnyi, Oleg Iskra, Jessica P. Wang, Robert Gerbicz, John-Clark Levin, Serguei Popov, Fiona Feng, Steven Y. Feng, Haoran Zhao, Michael Yu, Varun Gangal, Chelsea Zou, Zihan Wang, Mstyslav Kazakov, Geoff Galgon, Johannes Schmitt, Alvaro Sanchez, Yongki Lee, Will Yeadon, Scott Sauers, Marc Roth, Chidozie Agu, Søren Riis, Fabian Giska, Saiteja Utpala, Antrell Cheatom, Zachary Giboney, Gashaw M. Goshu, Sarah-Jane Crowson, Mohinder Maheshbhai Naiya, Noah Burns, Lennart Finke, Zerui Cheng, Hyunwoo Park, Francesco Fournier-Facio, Jennifer Zampese, John Wydallis, John B. Wydallis, Ryan G. Hoerr, Mark Nandor, Tim Gehrunger, Jiaqi Cai, Ben McCarty, Jungbae Nam, Edwin Taylor, Jun Jin, Gautier Abou Loume, Hangrui Cao, Alexis C Garretson, Damien Sileo, Qiuyu Ren, Doru Cojoc, Pavel Arkhipov, Usman Qazi, Aras Bacho, Lianghui Li, Sumeet Motwani, Christian Schroeder de Witt, Alexei Kopylov, Johannes Veith, Eric Singer, Paolo Rissone, Jaehyeok Jin, Jack Wei Lun Shi, Chris G. Willcocks, Ameya Prabhu, Longke Tang, Kevin Zhou, Emily de Oliveira Santos, Andrey Pupasov Maksimov, Edward Vendrow, Kengo Zenitani, Joshua Robinson, Aleksandar Mikov, Julien Guillod, Yuqi Li, Ben Pageler, Joshua Vendrow, Vladyslav Kuchkin, Pierre Marion, Denis Efremov, Jayson Lynch, Kaiqu Liang, Andrew Gritsevskiy, Dakotah Martinez, Nick Crispino, Dimitri Zvonkine, Natanael Wildner Fraga, Saeed Soori, Ori Press, Henry Tang, Julian Salazar, Sean R. Green, Lina Brüssel, Moon Twayana, Aymeric Dieuleveut, T. Ryan Rogers, Wenjin Zhang, Ross Finocchio, Bikun Li, Jinzhou Yang, Arun Rao, Gabriel Loiseau, Mikhail Kalinin, Marco Lukas, Ciprian Manolescu, Nate Stambaugh, Subrata Mishra, Ariel Ghislain Kemogne Kamdoum, Tad Hogg, Alvin Jin, Carlo Bosio, Gongbo Sun, Brian P Coppola, Haline Heidinger, Rafael Sayous, Stefan Ivanov, Joseph M Cavanagh, Jiawei Shen, Joseph Marvin Imperial, Philippe Schwaller, Shaipranesh Senthilkuma, Andres M Bran, Andres Algaba, Brecht Verbeken, Kelsey Van den Houte, Lynn Van Der Sypt, David Noever, Lisa Schut, Ilia Sucholutsky, Evgenii Zheltonozhskii, Qiaochu Yuan, Derek Lim, Richard Stanley, Shankar Sivarajan, Tong Yang, John Maar, Julian Wykowski, Martí Oller, Jennifer Sandlin, Anmol Sahu, Cesare Giulio Ardito, Yuzheng Hu, Felipe Meneguitti Dias, Tobias Kreiman, Kaivalya Rawal, Tobias Garcia Vilchis, Yuexuan Zu, Martin Lackner, James Koppel, Jeremy Nguyen, Daniil S. Antonenko, Steffi Chern, Bingchen Zhao, Pierrot Arsene, Sergey Ivanov, Rafał Poświata, Chenguang Wang, Daofeng Li, Donato Crisostomi, Ali Dehghan, Andrea Achilleos, John Arnold Ambay, Benjamin Myklebust, Archan Sen, David Perrella, Nurdin Kaparov, Mark H Inlow, Allen Zang, Kalyan Ramakrishnan, Daniil Orel, Vladislav Poritski, Shalev Ben-David, Zachary Berger, Parker Whitfill, Michael Foster, Daniel Munro, Linh Ho, Dan Bar Hava, Aleksey Kuchkin, Robert Lauff, David Holmes, Frank Sommerhage, Anji Zhang, Richard Moat, Keith Schneider, Daniel Pyda, Zakayo Kazibwe, Mukhwinder Singh, Don Clarke, Dae Hyun Kim, Sara Fish, Veit Elser, Victor Efren Guadarrama Vilchis, Immo Klose, Christoph Demian, Ujjwala Anantheswaran, Adam Zweiger, Guglielmo Albani, Jeffery Li, Nicolas Daans, Maksim Radionov, Václav Rozhoň, Vincent Ginis, Ziqiao Ma, Christian Stump, Jacob Platnick, Volodymyr Nevirkovets, Luke Basler, Marco Piccardo, Niv Cohen, Virendra Singh, Josef Tkadlec, Paul Rosu, Alan Goldfarb, Piotr Padlewski, Stanislaw Barzowski, Kyle Montgomery, Aline Menezes, Arkil Patel, Zixuan Wang, Jamie Tucker-Foltz, Jack Stade, Declan Grabb, Tom Goertzen, Fereshteh Kazemi, Jeremiah Milbauer, Abhishek Shukla, Hossam Elgnainy, Yan Carlos Leyva Labrador, Hao He, Ling Zhang, Alan Givré, Hew Wolff, Gözdenur Demir, Muhammad Fayez Aziz, Younesse Kaddar, Ivar Ängquist, Yanxu Chen, Elliott Thornley, Robin Zhang, Jiayi Pan, Antonio Terpin, Niklas Muennighoff, Hailey Schoelkopf, Eric Zheng, Avishy Carmi, Jainam Shah, Ethan D. L. Brown, Kelin Zhu, Max Bartolo, Richard Wheeler, Andrew Ho, Shaul Barkan, Jiaqi Wang, Martin Stehberger, Egor Kretov, Peter Bradshaw, JP Heimonen, Kaustubh Sridhar, Zaki Hossain, Ido Akov, Yury Makarychev, Joanna Tam, Hieu Hoang, David M. Cunningham, Vladimir Goryachev, Demosthenes Patramanis, Michael Krause, Andrew Redenti, David Aldous, Jesyin Lai, Shannon Coleman, Jiangnan Xu, Sangwon Lee, Ilias Magoulas, Sandy Zhao, Ning Tang, Michael K. Cohen, Micah Carroll, Orr Paradise, Jan Hendrik Kirchner, Stefan Steinerberger, Maksym Ovchynnikov, Jason O. Matos, Adithya Shenoy, Michael Wang, Yuzhou Nie, Paolo Giordano, Philipp Petersen, Anna Sztyber-Betley, Paolo Faraboschi, Robin Riblet, Jonathan Crozier, Shiv Halasyamani, Antonella Pinto, Shreyas Verma, Prashant Joshi, Eli Meril, Zheng-Xin Yong, Allison Tee, Jérémy Andréoletti, Orion Weller, Raghav Singhal, Gang Zhang, Alexander Ivanov, Seri Khoury, Nils Gustafsson, Hamid Mostaghimi, Kunvar Thaman, Qijia Chen, Tran Quoc Khánh, Jacob Loader, Stefano Cavalleri, Hannah Szlyk, Zachary Brown, Himanshu Narayan, Jonathan Roberts, William Alley, Kunyang Sun, Ryan Stendall, Max Lamparth, Anka Reuel, Ting Wang, Hanmeng Xu, Pablo Hernández-Cámara, Freddie Martin, Thomas Preu, Tomek Korbak, Marcus Abramovitch, Dominic Williamson, Ida Bosio, Ziye Chen, Biró Bálint, Eve J. Y. Lo, Maria Inês S. Nunes, Yibo Jiang, M Saiful Bari, Peyman Kassani, Zihao Wang, Behzad Ansarinejad, Yewen Sun, Stephane Durand, Guillaume Douville, Daniel Tordera, George Balabanian, Earth Anderson, Lynna Kvistad, Alejandro José Moyano, Hsiaoyun Milliron, Ahmad Sakor, Murat Eron, Isaac C. McAlister, Andrew Favre D. O., Shailesh Shah, Xiaoxiang Zhou, Firuz Kamalov, Ronald Clark, Sherwin Abdoli, Tim Santens, Harrison K Wang, Evan Chen, Alessandro Tomasiello, G. Bruno De Luca, Shi-Zhuo Looi, Vinh-Kha Le, Noam Kolt, Niels Mündler, Avi Semler, Emma Rodman, Jacob Drori, Carl J Fossum, Luk Gloor, Milind Jagota, Ronak Pradeep, Honglu Fan, Tej Shah, Jonathan Eicher, Michael Chen, Kushal Thaman, William Merrill, Moritz Firsching, Carter Harris, Stefan Ciobâcă, Jason Gross, Rohan Pandey, Ilya Gusev, Adam Jones, Shashank Agnihotri, Pavel Zhelnov, Siranut Usawasutsakorn, Mohammadreza Mofayezi, Alexander Piperski, Marc Carauleanu, David K. Zhang, Kostiantyn Dobarskyi, Dylan Ler, Roman Leventov, Ignat Soroko, Thorben Jansen, Scott Creighton, Pascal Lauer, Joshua Duersch, Vage Taamazyan, Dario Bezzi, Wiktor Morak, Wenjie Ma, William Held, Tran Ðuc Huy, Ruicheng Xian, Armel Randy Zebaze, Mohanad Mohamed, Julian Noah Leser, Michelle X Yuan, Laila Yacar, Johannes Lengler, Katarzyna Olszewska, Hossein Shahrtash, Edson Oliveira, Joseph W. Jackson, Daniel Espinosa Gonzalez, Andy Zou, Muthu Chidambaram, Timothy Manik, Hector Haffenden, Dashiell Stander, Ali Dasouqi, Alexander Shen, Emilien Duc, Bita Golshani, David Stap, Mikalai Uzhou, Alina Borisovna Zhidkovskaya, Lukas Lewark, Miguel Orbegozo Rodriguez, Mátyás Vincze, Dustin Wehr, Colin Tang, Shaun Phillips, Fortuna Samuele, Jiang Muzhen, Fredrik Ekström, Angela Hammon, Oam Patel, Faraz Farhidi, George Medley, Forough Mohammadzadeh, Madellene Peñaflor, Haile Kassahun, Alena Friedrich, Claire Sparrow, Rayner Hernandez Perez, Taom Sakal, Omkar Dhamane, Ali Khajegili Mirabadi, Eric Hallman, Kenchi Okutsu, Mike Battaglia, Mohammad Maghsoudimehrabani, Alon Amit, Dave Hulbert, Roberto Pereira, Simon Weber, Handoko, Anton Peristyy, Stephen Malina, Samuel Albanie, Will Cai, Mustafa Mehkary, Rami Aly, Frank Reidegeld, Anna-Katharina Dick, Cary Friday, Jasdeep Sidhu, Hassan Shapourian, Wanyoung Kim, Mariana Costa, Hubeyb Gurdogan, Brian Weber, Harsh Kumar, Tong Jiang, Arunim Agarwal, Chiara Ceconello, Warren S. Vaz, Chao Zhuang, Haon Park, Andrew R. Tawfeek, Daattavya Aggarwal, Michael Kirchhof, Linjie Dai, Evan Kim, Johan Ferret, Yuzhou Wang, Minghao Yan, Krzysztof Burdzy, Lixin Zhang, Antonio Franca, Diana T. Pham, Kang Yong Loh, Joshua Robinson, Abram Jackson, Shreen Gul, Gunjan Chhablani, Zhehang Du, Adrian Cosma, Jesus Colino, Colin White, Jacob Votava, Vladimir Vinnikov, Ethan Delaney, Petr Spelda, Vit Stritecky, Syed M. Shahid, Jean-Christophe Mourrat, Lavr Vetoshkin, Koen Sponselee, Renas Bacho, Florencia de la Rosa, Xiuyu Li, Guillaume Malod, Leon Lang, Julien Laurendeau, Dmitry Kazakov, Fatimah Adesanya, Julien Portier, Lawrence Hollom, Victor Souza, Yuchen Anna Zhou, Julien Degorre, Yiğit Yalın, Gbenga Daniel Obikoya, Luca Arnaboldi, Rai, Filippo Bigi, M. C. Boscá, Oleg Shumar, Kaniuar Bacho, Pierre Clavier, Gabriel Recchia, Mara Popescu, Nikita Shulga, Ngefor Mildred Tanwie, Denis Peskoff, Thomas C. H. Lux, Ben Rank, Colin Ni, Matthew Brooks, Alesia Yakimchyk, Huanxu, Liu, Olle Häggström, Emil Verkama, Hans Gundlach, Leonor Brito-Santana, Brian Amaro, Vivek Vajipey, Rynaa Grover, Yiyang Fan, Gabriel Poesia Reis e Silva, Linwei Xin, Yosi Kratish, Jakub Łucki, Wen-Ding Li, Sivakanth Gopi, Andrea Caciolai, Justin Xu, Kevin Joseph Scaria, Freddie Vargus, Farzad Habibi, Long, Lian, Emanuele Rodolà, Jules Robins, Vincent Cheng, Tony Fruhauff, Brad Raynor, Hao Qi, Xi Jiang, Ben Segev, Jingxuan Fan, Sarah Martinson, Erik Y. Wang, Kaylie Hausknecht, Michael P. Brenner, Mao Mao, Xinyu Zhang, David Avagian, Eshawn Jessica Scipio, Alon Ragoler, Justin Tan, Blake Sims, Rebeka Plecnik, Aaron Kirtland, Omer Faruk Bodur, D. P. Shinde, Zahra Adoul, Mohamed Zekry, Ali Karakoc, Tania C. B. Santos, Samir Shamseldeen, Loukmane Karim, Anna Liakhovitskaia, Nate Resman, Nicholas Farina, Juan Carlos Gonzalez, Gabe Maayan, Sarah Hoback, Rodrigo De Oliveira Pena, Glen Sherman, Elizabeth Kelley, Hodjat Mariji, Rasoul Pouriamanesh, Wentao Wu, Sandra Mendoza, Ismail Alarab, Joshua Cole, Danyelle Ferreira, Bryan Johnson, Mohammad Safdari, Liangti Dai, Siriphan Arthornthurasuk, Alexey Pronin, Jing Fan, Angel Ramirez-Trinidad, Ashley Cartwright, Daphiny Pottmaier, Omid Taheri, David Outevsky, Stanley Stepanic, Samuel Perry, Luke Askew, Raúl Adrián Huerta Rodríguez, Ali M. R. Minissi, Sam Ali, Ricardo Lorena, Krishnamurthy Iyer, Arshad Anil Fasiludeen, Sk Md Salauddin, Murat Islam, Juan Gonzalez, Josh Ducey, Maja Somrak, Vasilios Mavroudis, Eric Vergo, Juehang Qin, Benjámin Borbás, Eric Chu, Jack Lindsey, Anil Radhakrishnan, Antoine Jallon, I. M. J. McInnis, Pawan Kumar, Laxman Prasad Goswami, Daniel Bugas, Nasser Heydari, Ferenc Jeanplong, Archimedes Apronti, Abdallah Galal, Ng Ze-An, Ankit Singh, Joan of Arc Xavier, Kanu Priya Agarwal, Mohammed Berkani, Benedito Alves de Oliveira Junior, Dmitry Malishev, Nicolas Remy, Taylor D. Hartman, Tim Tarver, Stephen Mensah, Javier Gimenez, Roselynn Grace Montecillo, Russell Campbell, Asankhaya Sharma, Khalida Meer, Xavier Alapont, Deepakkumar Patil, Rajat Maheshwari, Abdelkader Dendane, Priti Shukla, Sergei Bogdanov, Sören Möller, Muhammad Rehan Siddiqi, Prajvi Saxena, Himanshu Gupta, Innocent Enyekwe, Ragavendran P V, Zienab EL-Wasif, Aleksandr Maksapetyan, Vivien Rossbach, Chris Harjadi, Mohsen Bahaloohoreh, Song Bian, John Lai, Justine Leon Uro, Greg Bateman, Mohamed Sayed, Ahmed Menshawy, Darling Duclosel, Yashaswini Jain, Ashley Aaron, Murat Tiryakioglu, Sheeshram Siddh, Keith Krenek, Alex Hoover, Joseph McGowan, Tejal Patwardhan, Summer Yue, Alexandr Wang, and Dan Hendrycks. 2025. Humanity’s last exam. Preprint, [arXiv:2501.14249](https://arxiv.org/abs/2501.14249).

Yiwei Qin, Xuefeng Li, Haoyang Zou, Yixiu Liu, Shijie Xia, Zhen Huang, Yixin Ye, Weizhe Yuan, Hector Liu, Yuanzhi Li, et al. 2024. O1 replication journey: A strategic progress report–part 1. arXiv preprint arXiv:2410.18982.

David Rein, Betty Li Hou, Asa Cooper Stickland, Jackson Petty, Richard Yuanzhe Pang, Julien Dirani, Julian Michael, and Samuel R Bowman. 2023. Gpqa: A graduate-level google-proof q&a benchmark. arXiv preprint arXiv:2311.12022.

Yijia Shao, Yucheng Jiang, Theodore A Kanell, Peter Xu, Omar Khattab, and Monica S Lam. 2024. Assisting in writing wikipedia-like articles from scratch with large language models. arXiv preprint arXiv:2402.14207.

DeepSeek Team. 2024. Deepseek-r1-lite-preview is now live: unleashing supercharged reasoning power.

Qwen Team. Qwq: Reflect deeply on the boundaries of the unknown, november 2024. URL https://qwenlm.github.io/blog/qwq-32b-preview.

Vincent A Traag, Ludo Waltman, and Nees Jan Van Eck. 2019. From louvain to leiden: guaranteeing well-connected communities. Scientific reports, 9(1):1–12.

Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al. 2022. Chain-of-thought prompting elicits reasoning in large language models. Advances in neural information processing systems, 35:24824–24837.

Junde Wu, Jiayuan Zhu, Yunli Qi, Jingkun Chen, Min Xu, Filippo Menolascina, and Vicente Grau. 2024. Medical graph rag: Towards safe medical large language model via graph retrieval-augmented generation. arXiv preprint arXiv:2408.04187.

An Yang, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chengyuan Li, Dayiheng Liu, Fei Huang, Haoran Wei, et al. 2024. Qwen2. 5 technical report. arXiv preprint arXiv:2412.15115.

Hui Yang, Sifu Yue, and Yunzhong He. 2023. Auto-gpt for online decision making: Benchmarks and additional opinions. arXiv preprint arXiv:2306.02224.

Di Zhang, Jianbo Wu, Jingdi Lei, Tong Che, Jiatong Li, Tong Xie, Xiaoshui Huang, Shufei Zhang, Marco Pavone, Yuqiang Li, et al. 2024. Llama-berry: Pairwise optimization for o1-like olympiad-level mathematical reasoning. arXiv preprint arXiv:2410.02884.

Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, and Yanlin Wang. 2024. Memorybank: Enhancing large language models with long-term memory. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 38, pages 19724–19731.

## 7 附录

### 7.1 人工评价问卷

请按下列标准评价模型生成的每一条回答。评分范围为 1 到 5 分，1 分最低，5 分最高。您也可以留言说明理由。

#### 1. 趣味性（Int.）

- 生成的回答有多吸引人，多能激发思考？
- 1 分，毫无吸引力，无法引起兴趣。2 分，有些无趣，缺少深度或新意。3 分，一般，有信息量，但并不特别吸引人。4 分，有吸引力，有深度和见解。5 分，非常吸引人，深刻且发人深省。
- 选填评论。回答的哪些方面增加或削弱了趣味性？

#### 2. 组织结构（Org.）

- 回答的结构和逻辑组织如何？
- 1 分，非常混乱，难以跟上。2 分，有些混乱，需要费力理解。3 分，一般，有一定结构，可以更清楚。4 分，组织得当，合乎逻辑，易于理解。5 分，结构出众，非常清楚，逻辑顺序分明。
- 选填评论。哪些地方的结构还可以改善？

#### 3. 相关性（Rel.）

- 回答和所提研究问题有多相关？
- 1 分，不相关，跑题或误导。2 分，有些相关，回答了部分问题。3 分，一般，回应了问题，但有些枝节偏题。4 分，大体相关，略有偏离，总体切题。5 分，高度相关，完全回应问题。
- 选填评论。回答是否紧扣主题？如有偏离，偏在何处？

#### 4. 覆盖度（Cov.）

- 回答把问题涵盖得有多全面？
- 1 分，浅尝辄止，缺乏深度和关键信息。2 分，不够完整，只涉及基本方面。3 分，一般，覆盖尚可，但缺少关键细节。4 分，大体完整，只有小的遗漏。5 分，全面详尽，深入覆盖所有必要方面。
- 选填评论。哪些地方补充信息能让回答更好？

谢谢您的参与！

### 7.2 补充实验

#### 7.2.1 记忆策略消融实验

我们在智能体推理框架中用其他几种记忆策略替换思维导图模块，做了对照（表 7）。其中包括不用记忆（None Mem）、用原始推理内容当记忆（Raw Mem），以及接入 Read-Agent（Lee 等，2024）、MemoryBank（Zhong 等，2024）和 MemGPT（Packer 等，2023）等现有方法。我们在 GAIA 基准上评价了所有方案，发现思维导图策略在各种设置下始终表现最好。

![表 7](images/a32-013.png)

表 7　与其他记忆策略比较。

||级别 1|级别 2|级别 3|平均|
|---|---|---|---|---|
|无记忆|62.37|46.54|24.49|46.18|
|原始记忆|62.37|47.80|26.53|47.84|
|Read-agent|64.28|51.57|27.70|49.83|
|MemoryBank|68.41|55.18|32.65|53.49|
|MemGPT|72.04|66.70|42.11|65.12|
|Mind-Map （本文）|74.36|69.21|45.46|66.13|

#### 7.2.2 效率分析

我们在 56 道深度研究题上比较了表现和用时。对照组是三个相关的专有系统，即 Perplexity-Deep Research、Gemini-Deep Research 和 GPT-Deep Research。从表 8 可以看到，我们的模型比 Perplexity-Deep Research 表现好得多，速度也更快。与 Gemini-Deep Research 相比，延迟相近，表现更好。尽管表现略逊于 GPT-Deep Research，我们的模型运行速度快得多。我们认为，表现差距很可能是因为 GPT-Deep Research 采用了更先进的底层推理模型。

![表 8](images/a32-014.png)

表 8　56 道深度研究题的表现与用时比较。

||平均每题用时|趣味性|组织结构|相关性|覆盖度|
|---|---|---|---|---|---|
|Perplexity-deep research|3.1 分钟|2.0|2.1|1.6|2.1|
|Gemini-deep research|7.7 分钟|2.7|2.5|2.3|3.0|
|本文方法|6.8 分钟|3.7|4.6|4.2|4.1|
|GPT-deep research|17.8 分钟|4.1|4.8|4.2|4.5|
|人使用 DeepSeek R1、Cursor 和网页搜索（6 题）|1 小时 48 分钟|4.5|4.8|4.8|4.5|

#### 7.2.3 把网页搜索和编程作为智能体

与直接调用 API 相比，以智能体方式调用工具有几项优势。

1. 突破单个模型的词元限制。用智能体组织工作流程，系统可以摆脱单个大模型生成词元数的限制，得到比单次模型调用在其词元预算内所能生成的更长、质量更高的推理链。

2. 管理不确定性，减少错误传播。智能体能够自我监测，给自己的输出标上不同置信水平。如前所述，这种机制能帮助推理模型把低置信度的输出当作暂定结果，从而减轻组件间的连锁错误。

例如，网页搜索智能体检索到的信息不够，无法有把握地回答问题时，可能这样回复。“从检索到的有限知识看，可能的答案是……不过，由于来源信息不足，需要更多数据才能更准确地回答。”

智能体明确地把这份不确定性传回推理模型。模型就可以把回答视作暂定结果，避免直接将它当作最终答案。

实验中我们发现，这种自我认知和反馈机制有助于减少连锁错误，提高整体稳健性。为支持这一判断，我们在 GAIA 基准上做消融实验，将基于智能体的系统与编程和网页搜索直接调用 API 的版本比较。表 9 显示，智能体设计显著减少了错误、改善了表现，在第三级难题上尤其明显，验证了我们的方法。

![表 9](images/a32-015.png)

表 9　与编程和网页搜索直接调用 API 的版本比较。

||级别 1|级别 2|级别 3|平均|
|---|---|---|---|---|
|调用 API|60.22|46.54|24.49|47.18|
|智能体工具|74.36|69.21|45.46|66.13|

3. 按任务选择模型的模块化设计。智能体设计允许我们为不同任务分配不同的大模型。例如，Claude-Sonnet 往往更擅长编程，所以我们让编程智能体专门调用它。同样，概括网页搜索结果时，可以用轻量的非推理模型保持效率。为每项子任务匹配最合适的模型，既能改善表现，也能优化资源使用。
