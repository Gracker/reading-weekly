
[Source page 1]

MAGICGUI:具有可扩展数据管道和强化微调的基础移动 G UI 代理

唐刘建1 ∗董少康1 ∗黄一佳1项敏琪1阮洪涛1王斌1李硕2奚志恒2曹志辉1庞海亮1恒孔1何阳1柴明旭2高志 林1刘星宇1付英男 1 刘家明 1 黄轩静 2 蒋玉刚 2 陶贵 2 † 张琪 2 † 王康 1 † 张云科 1 † 王钰然 1 †

1 Honor Device Co., Ltd

2 Fudan University

抽象的

本文介绍了 MagicGUI,这是一个基础移动 GUI 代理,旨在解决现实移动 GUI 环境中感知 、基础和推理方面的关键挑战。该框架由以下六个关键组件支撑:(1)通过可扩展的 GUI 数据管道构建的全面且准确的数据集,它聚合了迄今为止来自开源存储库、自动爬行和有针 对性的手动注释的最大且最多样化的以 GUI 为中心的多模式数据; (2) 增强感知和接地能力 ,促进 UI 元素引用、接地和屏幕理解的细粒度多模态对齐; (3) 全面、统一的操作空间, 包括基本的 UI 操作和支持人机交互的复杂交互意图; (4)面向计划的推理机制,使模型 能够将复杂的用户指令分解为具有显式中间元计划推理的顺序动作; (5)迭代两阶段训练 过程,将780万样本的大规模连续预训练与利用空间增强复合奖励和双重过滤策略的强化微 调相结合; (6) 在专有的 Magic-RICH 基准测试和十几个公共基准测试上都具有竞争性的性 能,在 GUI 感知和代理任务方面实现了卓越的性能,同时在实际移动 GUI 场景中展示了强 大的泛化能力和实际部署潜力,如图 1 所示。§

## 1 简介

随着多模态大语言模型(MLLM)的快速发展,这些模型在感知和推理能力方面表现出了显着的进步(Schn eider et al., 2024; Wang et al., 2024c; Chen et al., 2024c; Wang et al., 2024e)。他们现在能够更准确地感知现实 世界中的视觉信息,包括文本、图像和视频,同时还能更逼真地模拟人类与环境的交互行为。这些基本能力 的增强促使人们越来越多地研究应用 MLLM 来解决各种现实世界的任务。一项著名的研究是使基于 MLLM 的代理能够与图形用户界面 (GUI) 无缝交互,以自动执行用户命令,从而开创 GUI 自动代理的新时代(Wan g 等人,2024b;Nguyen 等人,2024)。

∗These authors contributed equally to this work. †Corresponding authors: Tao Gui (tgui@fudan.edu.cn), Qi Zhang (qz@fudan.edu.cn), Kang Wang (wangkang12@honor.com), Yunke Zhang (zhangyunke@honor.com), and Yuran Wang (wangyuran1@honor.com). §Our proprietary Magic-RICH benchmark and the MagicGUI model are available in https://huggingface.co/GUIAgent. In addition, we release the inference and evaluation scripts at https://github.com/MagicAgent-GUI/MagicGUI/tree/main.

a rX

iv

.H C

[Source page 2]

**图 1:(a) 我们提出的 Magic-RICH 基准的代表性样本。 (b) 性能比较。**

![图 1](articles/a52/images/a52-001.png)

GUI代理被认为是一种计算实体,能够解释复杂的人类指令,并通过感知和推理,利用图形元素(例如图标 、按钮、输入字段)和通用界面工具,在数字环境中以最少的人为干预自动执行任务。以前的 GUI 代理始 终采用模块化混合方法,通过集成用于从 GUI 界面进行结构化提取的文本表示模块(例如,Web HTML、 应用程序 XML)、理解和推理模块(例如,GPT-4o(Hurst 等人,2024))和内存存储模块(Wang & Liu, 2024;Wu 等人,2024b;Zhang 等人,2024a;Xie)来实现特定领域任务的快速开发。等人,2024)。然而 ,这种方法本质上依赖于专家知识、专门的 VLM 和受限的操作环境。即使任务、视觉语言模型(VLM)或 运行时环境的微小变化也可能导致整个框架的系统性故障(Xia et al., 2024; Xu et al., 2024),与当代主流的 端到端代理架构相比,其可扩展性和适应性明显较差。

端到端代理框架(Wu等人,2024c;Hong等人,2024;Qin等人,2025;Zhang等人,2025b;Luo等人,202 5;Wu等人,2025a)将用户指令的理解、GUI界面的感知、任务推理和执行集成在一个统一的模型中。该模 型展示了跨不同任务和操作环境的类似人类的适应能力,表现出卓越的可扩展性。它展现了发展成为所有数 字生态系统的通用人工智能助手的巨大潜力。

尽管 GUI 代理开发取得了重大进步,但当前的自动代理仍然面临几个关键挑战:(1)数据规模和质量:现 有的开源数据集在应用程序覆盖范围上受到限制,并且存在固有的噪声问题。收集大规模、高质量和多语言 的用户轨迹数据仍然极具挑战性,而基于自动化模拟的数据收集或合成数据生成也面临不可避免的噪音。 (2 ) 感知优化:GUI 环境在 UI 样式、页面布局和信息密度方面表现出很大的异质性。这种异质性给代理在所有 UI 界面上保持细粒度的感知准确性带来了很大的困难,特别是当 UI 元素非常小、数量众多且密集时。 (3)推 理泛化:智能体需要在各种GUI环境下展示泛化推理和执行能力,包括根据环境特征制定自适应操作序列以 及根据上下文变化动态调整行动策略的能力。

为了应对这些挑战,我们提出了一种基础移动 GUI 代理 MagicGUI,其特点是强大的泛化和自适应推理功能 ,如图 2 中的几个案例所示。具体来说,MagicGUI 具有以下贡献:

• 充足且准确的数据集:我们提出了一个可扩展和模块化的GUI数据管道,用于收集高质量的数据集 ,用于HONOR N、HONOR X、HONOR Magic和HONOR Flip系列设备的移动GUI感知和基础。我们 利用大量开源通用数据,例如 Infinity (Gu et al., 2024) 和 ScreenQA (Hsiao et al., 2024) 来实现通用能 力。集成于

2

[Source page 3]

Task: Please help me find the highest-rated hotel on Douyin’s group buying page, and check the price of the comfortable king bed room.

Observation: The screenshot shows the home screen of a smartphone with various app icons visible. Currently, there is no available plan. I need to formulate a plan based on the user's task and proceed with the first step. Since I aim to open the app directly, using the API call is appropriate for accuracy.

Plan: 1. Open the Douyin app. 2. Navigate to the group buying page. 2. Navigate to the hotel group buying section. 3. Browse the list of hotels and check the ratings for each hotel. 4. Click on the highest rating hotel. 5. Click on the comfortable king bed room and check its price. 6. Task completed.

Action: Open the Douyin app via API call.

Observation: The screenshot shows the Douyin app interface. At the top of the screen, there is a navigation bar with options such as Featured (推荐), Group Buying (团购), Nanjing (南京), Following (关注), Mall (商 城), and Recommended (推荐). According to the plan, the next logical action is to switch to the Group Buying section.

Plan: 1. Open the Douyin app. -Done 2. Navigate to the group buying page. 2. Navigate to the hotel group buying section. 3. Browse the list of hotels and check the ratings for each hotel. 4. Click on the highest rating hotel. 5. Click on the comfortable king bed room and check its price. 6. Task completed.

Action: Click on the Group Buying section.

Observation: The current screenshot shows the Douyin app‘s group purchase page. The interface displays various categories. Among these options, the Hotels and Homestays (酒店 民宿) category is visible, which is likely the next step for accessing hotel listings. The plan aligns with user’s task.

Plan: 1. Open the Douyin app. -Done 2. Navigate to the group buying page. -Done 2. Tap on the Hotels and Homestays section. 3. Browse the list of hotels and check the ratings for each hotel. 4. Click on the highest rating hotel. 5. Click on the comfortable king bed room and check its price. 6. Task completed.

Action: Tap on the Hotels and Homestays section.

Observation: The current screenshot shows a list of hotels and homestays available for booking in Nanjing. The interface includes various options with ratings, distances, and prices. To identify the hotel with the highest rating, sorting the list by rating would be helpful. Selecting this smart sorting (智能排序) feature may enable us to filter or sort hotels based on their ratings.

Plan: 1. Open the Douyin app. -Done 2. Navigate to the group buying page. -Done 2. Tap on the Hotels and Homestays section. -Done 3. Sort by highest rating. 4. Click on the highest rating hotel. 5. Click on the comfortable king bed room and check its price. 6. Task completed.

Action: Tap on the Smart Sorting option.

Observation: The current screenshot displays a sorting menu with options including high rating preference. To find the hotel with the highest rating, I should select the option High Rating Preference (好评优先) to sort the listings by rating, which aligns with the plan.

Plan: 1. Open the Douyin app. -Done 2. Navigate to the group buying page. -Done 2. Tap on the Hotels and Homestays section. -Done 3. Sort by highest rating. 4. Click on the highest rating hotel. 5. Click on the comfortable king bed room and check its price. 6. Task completed.

Action: Click on High Rating Preference to sort listings by rating.

Observation: The screenshot shows a list of hotels sorted by ratings. The highest-rated hotel displayed is “Nanjing Getaway Meijia Hotel“ (南京歌途·美家酒店). It has a rating of 4.9, which is higher than the other hotels listed. I need to tap on this hotel to proceed with checking the room prices for a comfortable king-size bed.

Plan: 1. Open the Douyin app. -Done 2. Navigate to the group buying page. -Done 2. Tap on the Hotels and Homestays section. -Done 3. Sort by highest rating. -Done 4. Click on the highest rating hotel. 5. Click on the comfortable king bed room and check its price. 6. Task completed.

Action: Tap on the hotel with the highest rating.

Observation: The current screenshot displays details of “Nanjing Getaway Meijia Hotel”. Specific details show that the comfort double room (舒适大床房) is priced at 89 yuan, originally 158 yuan. The user task seems completed as the information requested is displayed on the screen.

Plan: 1. Open the Douyin app. -Done 2. Navigate to the group buying page. -Done 2. Tap on the Hotels and Homestays section. -Done 3. Sort by highest rating. -Done 4. Click on the highest rating hotel. -Done 5. Click on the comfortable king bed room and check its price. 5. Task completed.

Action: End the task as the requested information is visible on the screen

tap tap

## Action History: a0:t−1

## Previous Thought: tt−1

## Current Screenshot: ot

## Answer: call_api(Douyin,open) Answer: tap(308,69) Answer: tap(693,202)

Answer: tap(427,653) Answer: tap(183,315) Answer: tap(460,227) Answer: finish()

**图 2:MagicGUI 的演示案例研究,用于检查舒适的大床房的价格。**

![图 2](articles/a52/images/a52-003.png)

各种开源移动 GUI 数据集,包括 OS-ATLAS (Wu et al., 2024c)、AMEX (Chai et al., 2024)、GUIAct ( Chen et al., 2024a)、AndroidControl (Li et al., 2024b) 和 GUI-Odyssey (Lu et al., 2024a),该数据集建立 了一个基础里程碑,以确保卓越的准确性和泛化性能我们的模型同时出现在 HONOR 移动设备和开 源排行榜中。

• 感知和基础能力:为了增强GUI代理模型在多样化和复杂的应用程序布局中的感知和基础能力,我 们策划了五种核心类型的训练数据,每种类型都解决了GUI理解和交互的一个关键方面:(1)元素 引用,为UI元素建立了严格的分类系统,可以精确识别元素类型; (2)元素落地,重点关注交互 任务所必需的UI元素的准确定位; (3)元素描述,通过将多个特征维度整合到全面的元素描述中 来增强智能体的整体理解; (4) 屏幕标题,使代理能够生成整个 GUI 屏幕的连贯描述; (5) 屏幕VQ A,通过回答屏幕问题增强互动理解。

• 全面统一的动作空间:为了模拟移动设备上的人类交互,我们设计了一个适用于不同移动平台的全 面统一的动作空间。除了点击、滚动、文本输入、导航返回、导航首页、长按、完成等基本操作外 ,我们还融入了更复杂的交互操作,包括等待、输入、接管、拖动、调用 API、屏幕截图、长屏幕 截图和无应答操作。这种全面、统一的动作空间增强了高级用户任务的指令跟踪和执行能力,显着 提高了模型在移动设备上的适用性。

• 面向规划的推理:对于高级代理任务,我们在每个推理步骤中集成了面向规划的推理机制。具体来 说,模型观察环境,细化元计划,并选择后续行动。为了保持效率并防止上下文过长,环境仅限于 当前 GUI 上下文、历史操作跟踪和先前的计划。因此,我们的模型在动态 GUI 环境中实现了更高的 任务级一致性和更准确的决策。

• 迭代两阶段训练过程:我们为 MagicGUI 模型设计了一个两阶段训练过程,以平衡专有 Magic-RICH 数据集的准确性与开源数据集的泛化。具体来说,(1)持续预训练(CPT)增强核心感知、落地和 导航能力; (2) 强化微调(RFT)通过在统一的动作空间中引入空间增强的复合奖励函数,提高了跨 不同数据集的鲁棒性和泛化性。此外,我们还开发了静态和动态数据过滤方法,以消除不相关或低 价值的样本。

## • 竞争性能:我们在广泛采用的开源基准测试中评估 MagicGUI 模型的引用、接地和 GUI 代理功能。 此外,我们还引入了支持中文和本机应用程序的专有 Magic-RICH 数据集。 MagicGUI 在所有基准 测试中始终如一地实现卓越的性能,在不同场景中展现出强大的泛化能力。

## 3

[Source page 4]

## 2 相关工作

最近的GUI代理研究遵循三个主要范式:(1)依赖商业模型的提示驱动GUI代理模型(例如AppAgent), (2)专门从事基础任务和GUI代理任务的基于监督微调的GUI代理模型(例如CogAgent),以及(3)优化 动作策略的基于强化微调的GUI代理模型(例如DigiRL)。虽然 OS-Atlas 和 UI-TARS 等作品可以推进推理 ,但它们仍然受到狭窄的操作空间和静态数据偏差的限制。

## 2.1 提示驱动的 GUI 代理模型

高性能多模态大型语言模型(MLLM)的进步,例如 QwenVL(Wang 等人,2024c;Bai 等人,2025)和 Int ernVL 系列(Chen 等人,2024b,c),为解决图形用户界面(GUI)任务铺平了新的途径。最近,基于 ML LM 的 GUI 代理框架引起了广泛关注。研究人员通过将视觉感知与语言理解相结合,增强了 GUI 代理在设 备控制、任务执行和界面理解方面的能力。 AppAgent (Zhang et al., 2025a) 和 Mobile-Agent (Wang et al., 2024 a) 利用 GPT 等通用商业模型进行 GUI 任务规划和预测。然而,这些代理仍然严重依赖即时工程来处理复杂 的任务。此外,他们很难有效地解决具有挑战性和专门的 GUI 任务。

## 2.2 基于监督微调的 GUI 代理模型

对于更特定领域的 GUI 代理模型,一些研究开发了端到端模型来解决接地问题(Cheng 等人,2024b;Hong 等人,2024;Gou 等人,2025)和 GUI 代理任务(Yang 等人,2024b;Lin 等人,2025;Wu 等人,2024c; Qin 等人,2025),集成基本的感知、推理和执行能力。这些方法主要是数据驱动的,并通过一般视觉问答 (VQA)、基础或指令级 GUI 数据集上的监督微调 (SFT) 进行训练。具体来说,SeeClick(Cheng et al., 2024b )引入了 GUI 接地预训练策略,并随后建立了第一个现实的 GUI 接地基准 ScreenSpot。此外,CogAgent(H ong et al., 2024)通过结合新颖的高分辨率跨模块来管理不同的图像分辨率,增强了原始 CogVLM 模型(Wa ng et al., 2024e)。然而,这些模型仅限于基础任务,不适用于真实移动设备上的 GUI 代理操作。

此外,UGround (Gou et al., 2025) 和 Aria-UI (Yang et al., 2024b) 引入了一个指令规划器,它使用 GPT-4 生成 特定动作,然后训练一个视觉基础模型,该模型能够准确地将 GUI 元素的各种引用表达式映射到坐标以执 行 GUI 代理任务。除此之外,一些研究将动作训练与基础任务结合起来。例如,OS-Atlas(Wu et al., 2024c )以三种不同的模式运行,包括接地模式、动作模式和代理模式,以适应不同的任务要求。 UI-TARS (Qin e t al., 2025) 将深思熟虑的 system-2 推理纳入多步骤决策中,并综合正负推理示例来训练 SFT 和 DPO 模型。 然而,这些方法严重依赖于数据集有限的 SFT 训练过程,从而限制了它们在不同评估基准和真实移动设备 上的泛化性和适用性。

## 2.3 基于强化微调的GUI代理模型

基于规则的强化微调,之前已被 OpenAI o1 (Jaech et al., 2024) 和 DeepSeek-R1 (Guo et al., 2025) 验证,在自然 逻辑谜题 (Xie et al., 2025)、数学推理 (Shao et al., 2024; Liu et al., 2025b) 和代码生成 (Dou et al., 2025b) 领域表 现出了卓越的泛化性能。等,2024)。随后,VLM-R1 (Shen et al., 2025) 和 Visual-RFT (Liu et al., 2025c) 通 过设计基于规则的并交交集 (IoU) 奖励函数,将该训练框架扩展为涵盖一般视觉语言任务,包括指代表达理 解、对象检测和推理基础。

对于移动 GUI 任务,DigiRL (Bai et al., 2024) 和 DistRL (Wang et al., 2024d) 收集移动模拟中的在线轨迹,并 采用另一个大型视觉语言模型 (VLM) 来评估当前任务是否完成作为奖励信号。因此,这些模型在训练过程 中需要增加交互和推理时间,从而导致效率降低。随着更大量的静态 GUI 数据集的出现(Cheng et al., 2024b ; Li et al., 2025; Chai et al., 2024; Chen et al., 2024a; Li et al., 2024b; Lu et al., 2024a),在此类静态数据集上展 示训练过程并在真实移动设备上进一步部署已成为主流。

例如,ReachAgent(Wu et al., 2025b)将高级任务分解为页面到达和操作子任务。然而,它需要输入XML文 档和GUI页面的屏幕截图,这使得它在实际设备上的广泛应用变得复杂。其他原生 GUI 代理模型,UI-R1 (L u et al., 2025) 和 GUI-G1 (Zhou et al., 2025),

4

[Source page 5]

## Stage I: GUI Continue Pre-training

## Stage II: Reinforcement Fine-tuning

CPT Ref Model RFT Policy Model

## Dual Filtering GRPO Sampling

## KL Divergence

Spatially Enhanced Composite Reward Function Policy Gradient Optimization

Please identify the UI component at the location of the mobile screen capture <box1>

Please provide a brief description of the area indicated by the coordinates <box2>

This is a shopping cart button . Clicking it allows you to view the items added to the cart.

What is the price of the Deer Antler Mushroom Stir-fried Meat Rice Bowl from Nonggengji

This is a screenshot of the Meituan app, featuring sections for different �������������������

Observation: To navigate back to the previous page, the user can click the back arrow. Since a back arrow is located in the upper left corner, the user can simply click this arrow to return to the prior page.

user instruction: ��������������������������������� please provide the appropriate function call to execute this command.

Given the task: "Search for dumplings in Meituan Waimai Pinhao Fan," please call the correct functions step by step according to the requirements to complete the navigation task.

Observation: This screenshot depicts the homepage of the Meituan app, where multiple functional sections are displayed at the top of the interface, including Takeout, Desserts & Beverages, and Pinhao Fan. At present, there is no predefined executable task plan, it is necessary to develop a detailed plan based on the user's task instructions and proceed with the initial action. The first step involves tapping to enter the Pinhao Fan section on the screen, making the use of the tap function appropriate. Plan: 1. Tap the Pinhao Fan button. 2. tap the search bar and text dumpling. 3. tap the search button. Action: tap(307,304)

## Foundational Pre-training Annealing

## Ground Truth: tap(60<x<120, 90<y<150)

## Action: tap(10,10) Action: tap(20,20) Action: tap(30,30)

## Action: tap(130,10) Action: tap(140,20) Action: tap(150,30)

## Action: tap(10,10) Action: tap(20,20) Action: tap(30,30)

## Action: tap(70,120) Action: tap(80,120) Action: tap(90,120)

## Action: tap(75,95) Action: tap(85,95) Action: tap(95,95)

## Action: tap(70,120) Action: tap(80,120) Action: tap(90,120)

仅专注于低级 GUI 基础任务,而 GUI-R1 (Luo et al., 2025) 和 InfiGUI-R1 (Liu et al., 2025a) 能够解决复杂的低 级和高级 GUI 代理任务。然而,这些方法直接在 Qwen2.5-VL 模型(Bai et al., 2025)上应用 GRPO/RLOO 强化学习算法,没有冷启动训练过程,不可避免地导致特定 GUI 任务中的性能不理想或不太准确。此外, 这些原生 GUI 代理模型专注于动作空间有限的静态数据集,无法表示移动设备中更复杂的用户交互操作。

## 3 方法论

在本节中,我们将介绍 MagicGUI,这是一种端到端 GUI 代理模型,旨在自主管理低级和高级 GUI 任务。 MagicGUI 接收当前 GUI 屏幕截图和用户查询作为输入,在必要时生成有效的操作和接地位置。整体训练框 架如图 3 所示,分为两个阶段: 第一阶段:继续预训练(CPT)(详见 3.1 节),其中包括在大型且多样化 的数据集上训练基础模型,然后使用平衡且高质量的数据集进行退火阶段;第二阶段:强化微调(RFT)( 详见3.2节),旨在进一步增强模型的鲁棒性和泛化能力。

**图 3:MagicGUI 框架概述。**

![图 3](articles/a52/images/a52-004.png)

## 3.1 继续预训练

## 持续预训练阶段由两个阶段组成:对大规模以 GUI 为中心的数据进行基础预训练,以获得一般感知和基础 能力;对高质量样本进行退火训练,以细化对齐并减少噪声。此过程为模型提供了广泛的覆盖范围和对 GUI 交互的特定任务的理解。

## 3.1.1 数据格式

继Qwen2-VL之后,我们使用<image>作为图像占位符,并添加< |vision_start| >和< |vision_end| >来标记 图像特征序列边界。训练数据采用ChatML格式,其中< |im_start| >和< |im_end| >表示每个话语。此外 ,受 Qwen3 (Yang et al., 2025a) 的启发,我们引入 < think > 和 < /think > 来控制输出中的推理过程。

## 继续预训练的数据格式

## <|im_start|>user <|vision_start|> {图片} <|vision_end|> {查询}<|im_end|>. <|im_start|>system <think> {思考} </think> {回答}<|im_end|>.

## 5

[Source page 6]

## 3.1.2 基础预训练

我们采用 Qwen-VL (Bai et al., 2025) 系列模型作为基础模型,并使用包含约 10 亿代币的 GUI 数据进一步训 练它们。我们解冻视觉编码器并动态调整输入视觉编码器的图像分辨率,从而增强模型对 GUI 图像的感知 能力。在整个基础预训练阶段,该模型已针对一般知识和 GUI 相关知识进行了全面预训练,并利用线性预 热和衰减时间表来保持训练稳定性。

对于低级导航(步骤级操作)任务,我们的模型根据给定的步骤级指令和对设备屏幕的观察来预测最佳操作 。这个过程可以被格式化为:

action = V LM(instruction, observation). (1)

对于高级 GUI 任务,我们的模型用于迭代观察屏幕截图并在整个任务序列的每个时间步生成相应的操作。 这个顺序过程可以描述为

an = V LM(task, a0:n−1, o0:n−1, on). (2)

其中 task 表示 GUI 任务的高级指令,a0:n−1 和 o0:n−1 分别表示时间步 n 之前的过去操作和历史观察(设备 屏幕截图)的序列。 on对应于步骤n的屏幕观察,an表示模型需要预测的动作。为了确保高效的训练和推理 ,我们专门使用历史动作作为模型输入,在模型性能和训练成本之间取得平衡。因此,我们的 GUI 导航任 务的优化目标被重新表述为:

an = V LM(task, a0:n−1, on). (3)

此外,我们发现模型经常难以为某些具有挑战性的任务生成正确的导航计划和行动,因此我们将面向计划的 推理训练纳入基础预训练阶段。深度推理可以显着提高这些任务的性能。而且,在基础预训练阶段整合GUI 推理数据,为后续强化微调中导航推理能力的发展奠定了坚实的基础。 GUI导航任务的优化目标重新表述为 :

tn, an = V LM(task, a0:n−1, t0:n−1, on). (4)

在方程(4)中,t0:n−1表示模型在时间步n之前产生的推理信息,而tn表示当前时间步n的推理文本。

我们的模型在 CPT 阶段的优化目标的损失函数公式可以正式表示为:

Loss = −1 N

N �

i=1

V �

j=1 yijlog(pij), (5)

其中 N 是序列长度,V 是词汇量大小,yij 是位置 i 处真实类的 one-hot 编码,pij 是位置 i 处类 j 的预测概率 。

## 3.1.3 退火

对少量高质量数据进行退火可以提高模型在关键任务中的性能(Li et al., 2024a; Grattafiori et al., 2024)。与 基础预训练阶段相比,我们的退火采用了有限的高质量数据,并将学习率降低了50%,以促进更稳定和更精 确的参数优化,从而进一步提高MagicGUI的整体性能。

我们从基础预训练阶段开始,就按照任务类型精心采样数据,通过人工采样和质量检查,总共选出了 35 万 个高质量样本。我们重新平衡训练数据集中的任务分布,并增加 GUI 相关数据的比例,以提高模型在 GUI 代理任务上的性能,同时保持其一般功能。对于 GUI 代理任务,我们还通过对稀有 UI 元素和操作数据进行 上采样来应用数据增强策略,以确保长尾导航任务的稳健性能。退火影响的评估表明基础预训练模型的性能 平均提高了 1.0%。

## 3.2 强化微调

我们将 GUI 代理任务建模为有限范围马尔可夫决策过程 (MDP) M = {S, A, P, R, μ0, H},其中 S 表示包含 屏幕截图和用户查询的状态空间,A 表示 GUI 代理的有限词汇标记空间,以表示有效的 GUI 操作和基础位 置。状态转换函数 P : S × A × S → [0, 1]

6

[Source page 7]

1 荣誉机密

**图 4:空间增强的复合奖励函数的图示。**

![图 4](articles/a52/images/a52-005.png)

定义在给定选定操作的情况下转换到后续状态的概率。 R :S × A →R 是基于规则的奖励函数,指示 GUI 操作在完成任务时的有效性和准确性。 μ0表示初始状态的分布,它在不同的移动设备或静态数据集上有所不 同。 H 表示每个任务的情节的有限范围。对于低级任务,H = 1和S表示屏幕截图和逐步指令的状态空间, 而对于高级任务,H > 1和S表示屏幕截图和任务描述的状态空间。在每个时间步骤t,GUI代理观察状态 st ∈S,根据学习到的策略πRL(at|st选择动作at ∈A; θt) 并得出基于规则的奖励 rt ∈R。通过上述训练过 程,GUI 代理的初始策略是 πCPT(at|st)。最终,智能体的目标是找到一种有效的策略来最大化预期回报(v1 5)。

## 3.2.1 统一行动空间中空间增强的复合奖励函数

基于规则的奖励函数已经过 OpenAI o1 (Jaech et al., 2024) 和 DeepSeek-R1 (Guo et al., 2025) 的验证。在我们的 GUI 代理任务中,准确的动作类型、文本输入内容和接地位置是解析有效可执行动作的三个关键方面。如图 4 所示,我们的基于规则的空间增强奖励函数由以下三个部分组成:

R = Rformat + Racc + Rdist. (6)

格式奖励。 Rformat = +1 如果响应格式正确;否则,Rformat = −1。对于快速推理条件,格式用于评估 动作为 ActionType(coordinate : (x, y), content)。 ActionType代表基本的动作操作,坐标表示操作位置, 内容包括文本输入或滚动方向(如果需要)。对于面向计划的推理格式的条件,响应必须生成所需的 HTM L 标记,如 <think>...</think> 和 <answer> ... </answer>。

准确率奖励。如果输出动作类型、坐标和内容与真实情况一致,则准确度奖励 Racc = +2;否则,Racc = − 2。对于动作类型,输出必须与基本事实严格相同。对于坐标(x, y),由于开源数据集仅包含地面实况坐标 (xc, yc),因此我们定义一个以(xc, yc)为中心的边界圆R,最大相对半径rmax设置为屏幕截图尺寸的14 %。该设计与开源基准中的评估一致(Wu et al., 2024c;Qin et al., 2025)。如果输出坐标 (x, y) 落在边界圆 R 内,则认为该坐标与地面实况对齐。

7

[Source page 8]

对于拖动动作,考虑到有效拖动空间有限,我们将距离限制为最大屏幕截图尺寸的 7.5%。此外,对于某些 操作,包括滚动和调用 api 来打开/终止应用程序,输出内容也必须与真实值严格一致。相反,对于文本输入 动作,我们计算预测文本和真实值 (gt) 之间的 F1 分数,如果 F 1 > 0.5 则认为文本正确。表1提供了所有动 作的准确度奖励的详细信息,其中dist(·, ·)函数表示两点的欧几里德距离。

**表 1:统一动作空间中准确度奖励 Racc = +2 的附加条件。**

## Action Description Conditions for Racc = +2

Tap Click at coordinate (x, y) dist([x, y], [xc, yc]) ≤14% Scroll Scroll at coordinate (x, y) with direction up / down / left / right dist([x, y], [xc, yc]) ≤ 14% and direction = gt[direction] Text Input Type text at coordinate (x, y) dist([x, y], [xc, yc]) ≤ 14% and F1(text, gt[text]) > 0.5 Navigation Back Adb command to go back to the previous page – Navigation Home Adb command to go to the home screen of the mobile – Long Press Long Press at coordinate (x, y) dist([x, y], [xc, yc]) ≤14% Finish Indicate that navigate task has been completed – Wait wait for several seconds – Enter Adb command to press enter – Takeover Request user takeover – Drag Drag from coordinate (x1, y1) to coordinate (x2, y2) dist([x1, y1], [x1c, y1c]) ≤7.5% and dist([x2, y2], [x2c, y2c]) ≤7.5% Call API Adb command to open/kill app app = gt[app] and open/kill = gt[operation] Screenshot Adb command to screenshot – Long Screenshot Adb command to long screenshot –

距离奖励。开源数据集中的测试数据通常仅提供单个坐标的基本事实,并且缺乏实际的边界框或边界圆。此 外,这些数据集中的文本和图标组件的大小与我们的 Honor 移动设备上的不同。单独应用基于具有上限相对 半径 rmax 的边界圆的准确性奖励可能会导致开源移动 GUI 数据集上的性能不佳。因此,我们另外设计了一 个距离奖励来惩罚预测坐标(x, y)和地面真实坐标(xc, yc)之间的偏差。在我们的实验中,我们分析了距 离奖励对专有数据集和开源数据集的影响。距离奖励Rdist定义如下:

Rdist = �−2 ∗ � (x −xc)2 + (y −yc)2/rmax, if Racc = +2 0, if Racc = −2 . (7)

## 3.2.2 算法:DF-GRPO

对于GUI代理任务,我们提出了双过滤组相对策略优化(DF-GRPO)算法,该算法按照上述CPT过程过滤不 相关或无价值的训练数据,包括静态过滤和动态过滤。具体来说,给定包含屏幕截图和用户查询的当前状态 s,我们的模型为每个状态 s 生成一组响应 {oi}G i=1。随后,通过基于规则的奖励函数对每个响应进行评估, 如{ri}G i=1。 DF-GRPO优化策略πθ(a|s)的总体目标定义如下:

G �

i=1

## 1 |oi|

|oi| �

l=1

�

min �πθ(oi,l|s, oi,<l) πθold(oi,l|s, oi,<l)Ai, clip �πθ(oi,l|s, oi,<l) πθold(oi,l|s, oi,<l), 1 −ε, 1 + ε � Ai � −βDKL(πθ∥πref)

��

s.t. 0 < ���{ri | ri > 0} ���< G and 0 < ���{ri | ri < 0} ���< G, (8)

8

[Source page 9]

在哪里

Ai = ri −mean({r1, r2, ..., rG}) std({r1, r2, ..., rG}) , DKL(πθ∥πref) = πref(oi|s) πθ(oi|s) −log πref(oi|s) πθ(oi|s) −1. (9)

平均值和标准差分别代表奖励组的平均值和标准差。此外,参考CPT策略的KL散度保证了强化学习过程中的 稳定学习。

我们首先实施静态过滤策略来提高训练数据的质量。这种方法删除了训练样本,其中 CPT 模型在所有生成 的响应中始终产生完全正确或完全错误的预测。静态过滤消除了无助于有效强化学习的冗余或误导性样本, 使模型能够专注于更具挑战性和信息量更大的样本。

在静态过滤之后,我们设计了一种动态过滤机制,以确保 GRPO 中的学习更加稳定和高效,如等式(8)中 的约束 0 < |{ri | ri > 0}| < G 和 0 < |{ri | ri < 0}| < G 所反映的那样。例如,在一项困难的 GUI 代理任务 中,当前策略输出一组响应,所有响应的格式均正确,但坐标或内容不准确 (ri = −1, ∀i ∈ [G])。每个响应 的优势Ai等于0,而原始DF-GRPO的目标降级为参考CPT策略的KL惩罚。在这种情况下,强化学习策略将朝 着无意义且低效的方向优化,导致训练不稳定。在所有奖励 ri ≥ 1 的简单任务的情况下,奖励根据到地面真 实坐标 (xc, yc) 的距离而有所不同。在这种情况下进行优化可能会导致过度拟合,因为存在一些包含错误注 释的低质量训练数据。静态和动态过滤共同形成了一个全面的双重过滤框架,可以平衡训练稳定性和效率, 最终导致更强大和更通用的 GUI 代理策略。

## 4 GUI 数据管道:用于以 GUI 为中心的多模式数据集构建的高质量可扩展管道

大规模的高质量 GUI 数据构建仍然是一个根本瓶颈。大多数可用数据集(即 WidgetCaption(Li 等人,2020 )、GUIAct(Chen 等人,2024a)、AndroidControl(Li 等人,2024b))的多样性有限且覆盖范围过时。有 效的多模式训练所需的规模使得手动注释变得不可行,同时在大量数据中保持语义一致性和交互多样性仍然 具有挑战性。

为了应对这些挑战,我们引入了 GUI 数据管道——一个可扩展的高质量框架,用于构建大规模以 GUI 为中 心的多模式数据集。它由四个阶段组成:(1) 原始数据收集,(2) 数据预处理,(3) 分层任务注释,(4) 通过自 动质量监控进行数据细化。使用此管道,我们构建了迄今为止最大、最多样化的 GUI 数据集,涵盖广泛的应 用程序和交互任务。

## 4.1 原始数据收集

我们从三个来源收集数据:开源存储库、自动爬行和手动收集,涵盖 GUI 页面中的 UI 元素和导航操作序列 。大量应用程序的自动爬取保证了GUI数据的多样性,而长尾UI元素和导航动作的手动收集有助于维护平衡 的GUI数据集。

## 4.1.1 开源存储库

作为数据收集过程的一部分,我们整合了来自多个现有开源 GUI 数据集的数据,包括 RICO、Screen2Vec、 MultiApp 和 MoTIF 等。这些数据集提供了 GUI 结构、交互类型和注释形式的各种示例,有助于我们的数据 集在屏幕布局、应用程序域和操作粒度方面的整体多样性。

然而,尽管它们很有价值,但大多数开源数据集都存在一些局限性。许多已经过时,反映了旧的界面设计和 交互范例。一些数据集表现出不明确或不一致的注释标准,特别是对于引用表达式或分层语义。其他人则狭 隘地关注特定领域(例如,仅限移动设备或填写表格的任务),导致对实际应用场景的覆盖范围有限。为了 克服这些限制,我们通过大规模爬行进一步增强和统一收集到的数据。

## 4.1.2 自动爬取

除了开源数据集之外,我们还执行大规模自动爬行,从现实世界的移动应用程序中收集多样化且最新的 GUI 数据。我们的抓取策略由两个互补的部分组成。

9

[Source page 10]

为了降低隐私风险,所有自动数据收集都是使用专门为此目的创建的专用预注册帐户进行的。这些账户不包 含任何个人用户数据,并且与真实用户环境隔离。此设计可确保原始收集的数据中不会出现个人身份信息 (P II) 或敏感用户内容。

面向广覆盖的数据收集我们基于Android UI自动化工具(例如UIAutomator 2)开发了一个自动化收集平台, 该平台对每个应用程序的界面进行深度遍历以收集面向广覆盖的数据。该系统系统地探索所有可访问的页面 并记录屏幕截图及其相应的 XML UI 层次结构,并以结构化格式存储它们。此过程可以全面覆盖应用程序中 的静态 GUI 状态和元素布局。

平衡的元素和操作类别数据收集为了有效捕获不同的用户交互,我们开发了一个名为云真实设备平台的软硬 件协同优化框架,该框架旨在收集各种常用移动应用程序的单步操作数据。如图5所示,云真设备平台连接 多台手机,集中管理各设备的任务分配和状态重置,并负责动作命令生成和手机屏幕操作之间的调度。我们 的数据收集工作流程包括以下四个步骤:

• 应用程序预元数据收集。真正的智能手机连接到云真实设备平台,该平台提供用于控制和数据捕获 的可编程接口。对于每个固定应用程序,我们首先收集预元数据,包括当前屏幕截图和相应的 XML 文件。 • 指令和行动的生成。接下来,应用程序元数据被发送到生成模型模块。我们利用基于 VLM 的模型 模块根据当前屏幕截图和 XML 信息为 UI 元素生成适当的操作指令。我们提高了长尾UI元素的采样 比例,并增加了长尾动作类别生成指令的比例,以保证动作指令的均衡分布。然后,我们使用多模 态大语言模型来生成这些指令的相应动作。

• 应用程序后元数据收集。该指令和动作随后被发送回云真设备平台。手机会自动执行该操作。收集 执行后的后元数据,包括屏幕截图和 XML,以供下一步使用。

• 数据存储。最后,我们使用鉴别器来评估数据样本的保留情况。判别器会根据前元数据和后元数据 来估计该动作是否达到了手机上的指令意图。每个保存的样本都包含前元数据、后元数据、指令及 其相应的动作,支持动作层面的扎根多模态学习。

**图 5:单步操作数据的自动注释。**

![图 5](articles/a52/images/a52-006.png)

## 4.1.3 手动采集

为了提高罕见情况的覆盖率,我们手动收集 GUI 样本的目标子集,重点关注难以通过自动爬行捕获的极端 情况。其中包括带有动态嵌套弹出窗口的屏幕

10

[Source page 11]

渲染的元素、语义模糊的布局以及非标准交互模式(例如长按或仅滑动操作)。注释者手动记录屏幕截图、 XML 层次结构以及对齐的指令或操作。

## 4.2 数据预处理

在大规模数据收集之后,我们执行一系列预处理步骤以提高数据质量和一致性。这包括噪声数据过滤、重复 数据删除以及 UI 元素和操作的统一类别定义,确保为下游多模式学习提供干净且标准化的数据集。

## 4.2.1 噪声数据过滤

为了在下游处理之前提高数据质量,我们应用了结合基于规则和基于模型的方法的两阶段噪声过滤策略。这 些方法共同提供了一种强大的机制,用于减少收集数据中的标签噪声和结构错误。

基于规则的过滤我们设计了一组启发式规则来消除具有明显结构或语义错误的样本。其中包括屏幕截图丢失 或损坏的 GUI 页面、不完整或格式错误的 XML 层次结构、无效或重复的元素属性(例如,缺少边界或未定 义的类名)以及不平衡或空的元素树。我们还过滤掉具有异常稀疏或密集结构的屏幕(例如,少于 2 个或多 于 100 个可见元素),因为这些通常对应于非信息状态,例如启动页面或空白过渡。此外,我们丢弃包含与 实际元素布局相矛盾的空间表达式的引用指令,或具有不一致的动作类型标签的动作样本。

基于模型的过滤 除了基于规则的启发式方法之外,我们还利用开源 MLLM(例如 Qwen2.5-VL)和闭源模型 的 API 为生成的样本分配语义质量分数。这些模型评估指令、布局和操作之间的一致性。对齐分数低或预测 不明确的样本将被丢弃。

## 4.2.2 重复数据过滤

为了减少冗余,我们对静态和动态样本执行重复数据过滤。对于屏幕截图,我们应用基于感知哈希的比较来 识别视觉上相同或接近相同的图像。对于 XML 结构,我们使用标准化字符串表示来比较布局树,以检测结 构重复。此外,对于指令-动作对,我们计算基于嵌入的语义相似性以删除重复或释义的实例。此步骤有效 地消除了过多的重复,并有助于保持数据集的多样性和信息量。

## 4.2.3 UI元素和Act的统一类别定义 离子

根据现有研究,我们对训练数据中的 UI 元素和操作应用统一的类别定义,以保持样本之间的语义一致性。

统一元素类别开源小部件数据集中缺乏标准化的 UI 元素分类主要源于对应用程序 XML 文件的依赖,这些 文件在元素标签中经常出现不一致的情况。为了解决这个问题,我们放弃了 XML 定义的分类,并开发了一 种基于视觉和功能属性的新颖分类法,包括背景属性、边框特征、OCR 和交互行为。该方法可以系统地定 义二十种UI元素类型,分为两组,基本元素包括文本、图标、按钮、输入字段、开关、选择框、页面指示器 、图像和滑块,容器元素包括选项区域、滚动选择器、多滚动选择器、日期选择器、导航栏、弹出窗口、滑 块容器、进度条、广告、通知和地图。表 2 中提供了有关 UI 元素的更多详细信息。

统一动作空间我们的工作系统地解决了不同移动平台(包括直板式手机、翻盖手机和平板电脑)之间原子交 互手势的标准化问题。所提出的动作空间不仅包含基本操作(点击、滚动、文本输入、导航返回、导航主页 、长按、完成),还引入了七种罕见的操作(等待、输入、接管、拖动、调用 API、屏幕截图、长屏幕截图 ),这些操作在当前开源数据集中仍然不足,但对于全面的交互建模至关重要。动作类别及其详细描述如上 述表 1 所示。

我们分解并合并了开源数据集中存在的动作,以确保开源数据和内部数据之间动作空间的一致性。例如,开 源数据中的“搜索”操作被分解为两个不同的操作:文本和输入。此外。我们引入接管操作,以促进授权和 验证场景中的无缝人工干预。解决网络异常等挑战

11

[Source page 12]

**表 2:UI 元素类别**

Fundamental Description Container Description

Text Display textual information or use for click Opiton Area Area containing multiple homoge-neous functional UI elements

Icon Abstract graphic or symbol for dis-play or click Scroll Picker Scroll to select internal options

Button Combination of text and icon for click Multi-scroll Picker Combination of multiple scroll picker

Input Field Area for entering text Date Picker Area of selectable days of a month

Switch Click to toggle ON and OFF states Navigation Bar Area containing multiple navigation sections, can be scrolled

Select Box Click to toggle selection or deselec-tion Pop-up Window Window popping up from and over-laying the main page

Page Indicator Indicate the current page and enable rapid swipe to specified page Advertisement Display advertisements or promo-tional information

Image Larger graphic showing detailed in-formation Progress Bar Show progress, most can be dragged

Slider Button on slider track, dragging to adjust corresponding info Slider Container Area containing slider and slider track

Notification System or app notifications popping up and disappearing automatically

Map Show map, can be dragged and scrolled

以及任务执行过程中遇到的倒计时广告,我们还融入了等待动作,增强了整个流程的稳健性和可靠性。

## 4.3 层次任务标注

作为为基础 GUI 理解提供结构化监督的一种手段,我们设计了一个分层注释框架来反映交互式代理的决策 过程。它由三个层次组成:(1)感知和基础,将UI元素与文本参考对齐; (2)动作预测,选择可执行操作; (3)推理,对指令和动作之间的推理步骤进行建模。这种结构有利于细粒度的多模式训练并支持更可解释的 代理行为。

## 4.3.1 感知与基础任务注释

鉴于GUI任务的有效执行不仅需要精确的元素级感知以实现准确定位,还需要全面的全局场景理解以对屏幕 截图进行整体解释,我们的框架引入了五个专门设计用于以下目的的核心任务:

元素引用。不同类别的 UI 元素表现出不同的交互模式,开源数据经常遇到元素类型缺失或元素定义冲突等 问题。为了解决这个问题,我们为 UI 元素类别建立了严格且基于视觉的定义和分类系统。我们开发了一个 元素分类模型((Lu et al., 2024b))来准确识别元素类型,例如图标、按钮、弹出窗口、滑块和滚动选择 器。此外,集成了 PaddleOCR 以在这些元素内部或周围执行文本识别。此外,我们设计了一个自动化模块 来生成每个元素的基本含义和功能。因此,获得的数据集详细说明了每个元素的类型、基本含义和周围的 O CR 文本,使代理能够更好地感知页面布局并准确地区分各种 UI 元素。

元件接地。本地化能力对于执行 GUI 任务至关重要,尤其是点击、文本输入和拖动等操作。对 XML 文件进 行批量解析和过滤以提取广泛的元素坐标。此外,通过合并通过对象检测预标记和生成的长尾数据来丰富数 据集

12

[Source page 13]

手动验证。随后,利用开源模型(例如Qwen2-VL(Wang等人,2024c)和UI-TARS(Qin等人,2025))来 合成接地数据集。为了帮助这些模型准确定位和感知,采用标记集方法(Yang et al., 2023)来标记这些元素 在图像中的位置。为了保证生成数据的多样性和丰富性,参考Ferret-UI(You et al., 2024),精心设计了绝对 定位、相对定位、序数关系、功能性、语义等多种视角的提示模板(Lin et al., 2025)。

元素描述。无论是在引用任务还是基础任务中,每个任务数据通常仅包含有关 UI 元素的有限观察信息。为 了增强智能体对UI元素的全面感知,更好地捕捉不同维度特征之间的内在关系,集成了元素类别、颜色、形 状、空间位置和元素功能等多个维度的信息,以构建更完整的UI元素描述数据集。具体来说,空间位置包括 屏幕截图中元素的绝对位置和相对位置,而功能是指潜在的用户意图以及通过与屏幕交互可以实现的功能。 采用基于规则和基于模型的方法的组合来评估生成的描述的多个维度,丢弃置信度较低的数据。此外,开源 模型需要根据这些描述来预测 UI 元素的空间位置,然后将其与真实情况进行比较,以进一步消除低质量数 据。

屏幕标题。构建屏幕字幕任务的目的是使代理能够通过捕获各个元素和页面层次结构之间的复杂关系来全面 理解整个 GUI 屏幕。此功能有助于减轻代理在屏幕理解过程中的幻觉,促进不同屏幕的区分,并识别不同 页面上相同元素的变化。这个想法来源于文章“From the Least to the Most”(Cheng et al., 2024a),并采用 自下而上的方法来构建页面描述。最初,生成页面内所有单个元素的描述。随后,利用页面的层次结构信息 ,这些描述逐渐被逐层集成,最终产生整个页面的全面且连贯的表示。

屏幕 VQA。 VQA是一种可以被用户直接感知和交互的能力。虽然基础模型具有 VQA 功能,但大量的操作 或辅助数据可能会削弱模型对屏幕上问答信息的理解。为了应对这一挑战,采用即时工程,通过多步骤过程 从移动终端视觉问答领域的开源模型(例如 UI-TARS 和 Qwen2-VL)中提取知识。这些数据包括每个应用 程序内独特的经验知识和相对位置关系,以及相关的负面示例数据。具体来说,为了保持模型拒绝回答 VQ A 问题的能力,在此过程中根据图像中相关信息的存在生成相应的无法回答的问题。上述VQA数据均经过多 个模型的反复答题和语义评估,保证问答的准确性和逻辑一致性。数据的原始图像主要来源于国内各种流行 的应用程序,保证了用户在这些软件平台上的流畅的问答体验。

## 4.3.2 动作任务注释

该模型针对四种类型的动作相关任务进行训练:低级动作、中级动作、高级动作和状态转换动作。这些任务 的设计难度不断增加,使模型能够逐步深入、更全面地了解 GUI 环境中的用户交互。

低级行动。此任务中的查询由直接与当前界面上的可见 UI 元素交互的简单指令组成,例如“单击搜索按钮 ”或“将音乐进度条拖到末尾”。通过集成从基础和 VQA 等辅助任务中获取的 UI 组件知识,该模型在指 令理解和动作执行之间实现了更好的一致性和对齐。基于 Qwen2-VL-7B(Wang 等人,2024c)的指令生成 模型经过进一步微调,可生成以当前页面和真实操作为条件的低级指令。此外,如第 4.1.3 节所述,数据集 通过手动注释指令进行了增强,以确保对罕见操作的充分覆盖。

中级行动。中级指令比低级指令更复杂,因为它们通常需要更深入地了解当前的 UI 元素。例如,诸如“我 想检查我的奖励”之类的查询可能不对应于当前页面上直接可见的“奖励”组件,而是需要浏览“我的”或 “菜单”等菜单。这些任务进一步增强了模型的导航能力。为了生成此类指令,系统会使用思想链 (CoT) 推 理来提示模型,比较操作前后的页面,以识别仅出现在操作后页面上的新信息。然后根据这些差异生成中级 指令。观察表明,未经专门训练的模型在处理动作前和动作后页面时,通常会难以进行长上下文推理,这常 常会导致幻觉。因此,高质量

13

[Source page 14]

使用GPT-4o合成数据,并微调中级指令生成模型,以实现准确性和效率之间的良好平衡。

高级别行动。此任务中的查询代表通常需要一系列操作才能完成的用户级目标,如 AMEX(Chai 等人,202 4)、GUIAct(Chen 等人,2024a)、AndroidControl(Li 等人,2024b)和 GUI-Odyssey(Lu 等人,2024a) 等作品中所演示的那样。 MagicGUI 模型使用手动注释的动作轨迹和精选的开源轨迹进行训练,确保动作空 间在不同数据集之间良好对齐。

状态过渡行动。为了进一步增强模型对页面转换的理解,采用了类似于 UITARS (Qin et al., 2025) 和 MobileV LM (Wu et al., 2024a) 的设置。具体来说,该模型呈现两个连续的页面,并且需要预测从前一页导航到当前页 面的操作。这种方法使模型能够更好地捕获 UI 状态和相应用户操作之间的关系。

## 4.3.3 将推理纳入行动任务

虽然动作注释提供直接监督,但它们通常省略了桥接自然语言指令和可执行动作所需的中间推理。为了解决 这一差距,我们将推理过程纳入到操作任务中,使模型能够更好地推断意图并使操作与 GUI 上下文保持一 致。

用于增强推理的拒绝采样。基于统一动作空间内的大规模开源和自我收集的动作数据,我们采用拒绝采样( Guo et al., 2025)来系统地生成推理轨迹。通过利用具有GUI推理能力的VLM(例如UI-TARS(Qin等人,20 25)和Qwen2.5VL(Bai等人,2025)),我们对动作选择的思维过程进行重复采样,并将采样的动作与真 实动作标签进行定量比较,以计算采样成功率。通过对成功率施加阈值,我们能够过滤和整理大规模、高质 量的动作推理实例数据集。

以计划为导向的推理。在高级任务场景中,推理在使模型能够跨扩展的动作序列做出连贯且准确的决策方面 发挥着至关重要的作用。先前的工作证明了将推理集成到大语言模型 (LLM) 决策中的好处。例如,ReAct 框架将推理和行动交织在一起以实现交互式代理(Yao 等人,2023)。此外,最近的进展强调了关键推理成 分的重要性,例如自我反思和高效任务执行规划(Shinn et al., 2023; Dagan et al., 2023; Shen & Yang, 2025) 。

受这些见解的激励,我们设计推理数据,将这些原则纳入 GUI 任务执行的上下文中,采用面向规划的推理 格式,其中每个推理步骤同时涉及规划和行动执行。具体来说,在每一步中,模型都会观察环境信息,包括 当前的 GUI 页面、操作历史记录和当前计划,以生成更新的计划以及要执行的下一个操作。

钍推理过程包括两个互补的部分 s:

• 计划制定和调整:根据当前情况更新或确认计划。 • 动作执行:根据计划确定并执行下一步的动作。

该设计通过将计划更新和行动决策集成在同一推理步骤中,平衡了准确计划的需求和执行效率。

## 4.4 数据细化

尽管带注释的数据集提供了坚实的基础,但仍需要进一步细化以确保培训有效性。我们特别关注两个关键方 面:数据选择(过滤和平衡样本以增强跨任务和屏幕场景的覆盖范围)和数据混合策略(根据任务类别和图 像分辨率控制训练批次的组成)。这些改进增强了整体数据分布,并帮助模型推广到不同的 GUI 环境。

## 4.4.1 数据选择

我们采用一种名为 NovelSelect(Yang 等人,2025b)的贪婪且面向多样性的数据选择策略来迭代选择最“新 颖”的样本并创建多样化的训练数据集。考虑到样本间距离和信息密度不均匀,NovelSelect 定义了新样本 x 相对于现有数据集 Z 的“新颖性”:

v(x) = �

xj∈Z w(x, xj)α · σ(xj)β · d(x, xj), (10)

14

[Source page 15]

其中,w(x, xj) 定义为从 x 到 Z 中所有点的距离排序列表中 xj 排名的函数,σ(xj) 是反映到 xj 的 K 最近邻 的平均距离的密度因子,d(·, ·) 提供样本嵌入之间的距离。 α和β是超参数,分别设置为1.0和0.5。

在我们的工作中,我们将 NovelSelect 从纯文本方法转向多模式数据集。我们通过连接图像和相应文本的嵌 入来计算样本的嵌入。利用多模态数据的组合嵌入来计算目标数据集中每个样本的“新颖性”分数。在每次 迭代中,得分最高的样本被选入Z。这个过程一直持续到数据预算耗尽为止。通过这种方法,我们仅使用 50 % 的数据就获得了与使用完整数据集进行训练相同的性能。

## 4.4.2 数据混合

数据混合沿着两个维度进行:基于任务的类别混合和基于图像的基于分辨率的混合。这种方法有助于保持训 练批次中功能和视觉复杂性的平衡分布。

基于类别的数据混合开源和专有数据的混合会显着影响训练效率和模型性能(Ye et al., 2024;Dong et al., 20 23;Liu et al., 2024;Zhang et al., 2024b),特别是在平衡特定领域知识的注入和一般知识的保留至关重要的 场景中。基于不同数据类别对自身的影响远大于其他类别的影响(Zhang et al., 2024b),我们采用一种简单 而有效的实验方法来确定不同数据类别的适当混合比例。首先,我们将 GUI 相关任务分为五类:小部件理 解(基础和引用)、小部件相关的 VQA、单步操作、信息提取和字幕。对于每个数据类别,我们逐渐增加 训练数据量,直到模型在该特定类别中达到我们的预期性能。最后,我们根据前面步骤中确定的数据量混合 不同的数据类别来训练我们的最终模型。

基于分辨率的数据混合 在训练多模态模型时,通常会施加最大分辨率限制(Wang 等人,2024c)。鉴于我 们的大部分专有数据都包含高分辨率的移动屏幕截图,而现实世界的应用程序可能会遇到不同分辨率的图像 ,因此模型必须学会跨不同分辨率有效地执行任务。为了解决这个问题,我们采用动态分辨率训练策略。具 体来说,对于每个训练批次,最大分辨率值 max_pixels 是从正态分布中随机采样的。随后,该批次中的每个 图像都会被随机分配一个最终分辨率 training_pixels,该分辨率不超过 max_pixels。 training_pixels 的分布旨 在遵循一般数据集中观察到的像素分布。最后,模型在各种 max_pixels 设置下进行训练,以确定最终的动态 分辨率方案。

## 4.5 数据统计

经过低质量数据过滤以及数据类别和分辨率多样性的比例调整等处理后,持续预训练(CPT)使用的数据总 量为780万条,其中内部数据310万条,开源通用数据280万条,开源GUI导航数据190万条。此外,强化微调 (RFT) 仅针对 GUI 导航操作数据的子集进行训练。在我们的内部数据中,元素引用数据、元素基础数据、元 素描述、屏幕标题数据、屏幕VQA数据和导航动作数据分别占17.2%、24.1%、10.2%、23%、11.8%和13.7% 。

## 5 实验

我们将MagicGUI与各种基线进行比较,包括GPT-4o、Gemini-2.0-flash等商业模型,以及Qwen系列模型Qwen 2-VL-7B(Wang等人,2024c)Qwen2.5-VL(7B和32B)(Bai等人,2025)、UI-TARS(Qin等人,2025) 系列模型等学术模型UI-TARS-7B 和 UI-TARS-1.5-7B、MiMo 模型 MiMo-VL-7B(小米,2025)和 AgentCP M-GUI(Zhang 等人,2025b)。我们的 MagicGUI 的训练细节列于表 3。此外,我们在附录 A 中研究了 Mag icGUI 中显式推理的效果。

## 5.1 测试数据集

我们使用一系列测试数据集(包括开源和专有数据集)来评估 MagicGUI 的功能。数据集分为两个主要组: 感知和 GUI 代理,如表 4 所示。

洞察力。感知能力通常通过视觉问答 (VQA) 和基础进行评估。开源 VQA 基准 ScreenQA-short (Hsiao 等人, 2024) 评估网络结构理解和移动

15

[Source page 16]

**表 3:MagicGUI 模型的训练参数。**

## Parameter Default Value Description

max_prompt_length 8192 Maximum prompt length max_new_token 2048 Maximum completion length max_pixels 602112 Maximum pixels num_train_epochs 1 Number of training epochs weight_decay 0.1 Weight decay coefficient adam_beta1 0.9 Adam optimizer beta1 parameter adam_beta2 0.95 Adam optimizer beta2 parameter max_grad_norm 0.5 Maximum gradient norm for clipping lr_scheduler_type cosine Learning rate scheduler type bf16 True Use bfloat16 precision

Continue Pre-training (CPT) num_gpus 64 Number of GPUs (8 machines × 8 GPUs) per_device_train_batch_size 2 Training batch size per device gradient_accumulation_steps 4 Gradient accumulation steps foundational_learning_rate 2e-5 Learning rate of Foundational Pre-training annealing_learning_rate 1e-5 Learning rate of Annealing

Reinforcement Fine-tuning (RFT) num_gpus 32 Number of GPUs (4 machines × 8 GPUs) per_device_train_batch_size 8 Training batch size per device gradient_accumulation_steps 1 Gradient accumulation steps learning_rate 1e-6 Learning rate of actor policy num_generations 8 Number of generations in DF-GRPO temperature 0.9 Temperature parameter for generations in DF-GRPO top_p 0.96 Cumulative probability threshold for generation top_k 20 Number of top tokens filtered by highest probability

通过 QA 任务筛选内容理解。对于接地能力,我们关注两个开源基准:ScreenSpot v2 (Wu et al., 2024c) 和 Os-Atlas-mobile (Wu et al., 2024c)。这些基准评估了理解和本地化 GUI 中元素的能力,所有注释都提供 UI 边 界框。他们评估跨移动、桌面和 Web 平台的 GUI 基础。鉴于我们主要关注模型在移动设备(包括手机和平 板电脑)上的性能,我们提取了移动平台的相关测试数据。

图形用户界面代理。为了评估 MagicGUI 的终极 GUI 代理能力,我们在两个开源基准测试上进行了实验: AndroidControl (Li 等人,2024b) 和 GUI-Odyssey (Lu 等人,2024a)。 AndroidControl 评估移动环境中的规划 和操作执行能力。该数据集包含两个任务类别:(1) 需要 GUI 代理模型自主多步骤规划和执行的高级任务, 以及 (2) 涉及逐步指令的低级任务。 GUI-Odyssey 是移动界面中跨应用程序导航的专门基准,其特点是复杂 的工作流程,平均每个任务超过 15 个步骤。

此外,我们还发现了这两个开源测试数据集中的三个重大缺陷。首先,国内的应用程序与国际市场的应用程 序存在很大差异,但Android Control和GUI Odyssey都是基于国际市场的应用程序。其次,这些数据集仅通过 坐标点而不是边界框来表示 UI 控件的真实位置,这使得评估模型的推断结果是否真正准确变得复杂化。例 如,在 GUI-Odyssey 中,坐标点之间的距离阈值小于屏幕截图宽度的 14%

16

[Source page 17]

**表 4:所有测试数据集的信息。**

Data Set Name Test Capability Items Language

Perception Capability ScreenQA-short (Hsiao et al., 2024) GUI VQA 8427 EN ScreenSpot v2 mobile (Wu et al., 2024c) GUI grounding 501 EN Os-Atlas-mobile (Wu et al., 2024c) GUI grounding 503 EN

GUI Agent Capability Android Control (Li et al., 2024b) High-level and Low-level tasks 7836 EN GUI-Odyssey (Lu et al., 2024a) High-level task 22927 EN Magic-RICH (self-build) Low-level task 4000 CN

**表 5:供参考基准。我们报告了各种 GUI 代理模型的平均分数。用于接地基准。我们报告边界框内输出点的 准确性。粗体和下划线表示最好和第二好的结果。**

Agent Models ScreenQA-short ScreenSpot v2 mobile Os-Atlas-mobile

Closed-source Models GPT-4o (Hurst et al., 2024) 90.3 10.6 4.6 Gemini 2.0 (Pichai et al., 2024) 90.4 10.6 5.8

Open-source Models InternVL-2-8B (Chen et al., 2024c) 88.4 4.2 2.4 Qwen2-VL-7B (Wang et al., 2024c) 92.6 70.7 27.2 Qwen2.5-VL-7B (Bai et al., 2025) 92.1 56.1 26.6 UI-TARS-7B (Qin et al., 2025) 95.4 88.6 82.5 UI-TARS-1.5-7B (Seed, 2025) 93.0 85.8 79.3

MagicGUI-CPT 94.6 90.2 95.2

用于评估模型推断基础的正确性。最后,这些数据集是在理想条件下构建的,导致对特殊场景的覆盖不足。

因此,我们根据真实使用场景构建了Magic-RICH测试数据集,包括例程、指令、复杂和处理异常场景。该 数据集涵盖了17个类别、150多个国内市场热门应用,每个子集包含1000个样本。此外,我们还结合了特殊 操作,例如屏幕截图和长屏幕截图,这些操作在以前的数据集中没有涵盖。常规包括从实际导航任务中提取 的高频操作,而指令与复杂的区别主要在于提问方式。直接、简单的提问方法被分类在指令数据集中,而相 对更复杂的问题(逻辑思维、图形判断、意向指令等)则被放置在复杂数据集中。针对异常场景,我们定义 了非交互、已完成、加载等条件,并进行有针对性的数据采集,以有效评估模型在实际应用中的能力。

## 5.2 感知能力

对于VQA任务的评估,我们根据答案的完整性和合理性相应的判断标准建立了五个级别。我们利用 Qwen2.5 -7B-Instruct(Yang 等人,2024a)模型以少量的方式进行评估,其中模板包含三个不同的推理结果和每个级 别的基本事实。对于有多个答案的问题,我们选择最高分作为该问题的最终得分。根据实验结果,MagicGU I-CPT 的性能可与最先进的 UI-TARS 相媲美。具体来说,它的平均得分为 94.6,如表 5 所示。这一结果反映 了 MagicGUI-CPT 在高精度和全面性地理解和解释 UI 组件方面的熟练程度的提高。

17

[Source page 18]

**表 6:Magic-RICH 数据集上的性能比较。我们报告动作类型 (Type)、接地 (Grd) 和步骤成功率 (SR) 的准确 性。粗体和下划线表示最好和第二好的结果。**

Agent Models Routine Instruction Complex Handling

Type Grd SR Type Grd SR Type Grd SR Exception

Closed-source Models GPT-4o (Hurst et al., 2024) 49.3 16.7 4.6 56.6 13.5 19.8 49.0 14.6 7.4 85.1 Gemini 2.0 (Pichai et al., 2024) 89.2 49.4 34.7 84.1 54.2 51.4 83.3 50.3 42.0 73.7

Open-source Models InternVL-2-8B (Chen et al., 2024c) 30.1 2.8 1.3 37.1 4.0 15.8 17.1 6.0 1.3 70.8 Qwen2-VL-7B (Wang et al., 2024c) 71.7 41.0 28.1 73.6 43.9 41.5 65.6 28.7 21.2 68.3 Qwen2.5-VL-7B (Bai et al., 2025) 94.3 92.6 76.3 89.3 95.7 83.6 86.6 69.6 60.0 67.0 UI-TARS-7B (Qin et al., 2025) 83.5 84.9 73.3 76.6 85.6 69.8 91.4 69.1 67.0 3.6 UI-TARS-1.5-7B (Seed, 2025) 85.6 96.2 81.5 78.6 92.1 72.2 94.7 74.3 71.1 1.0 MiMo-VL-7B-SFT (Xiaomi, 2025) 93.0 77.9 65.3 89.7 85.7 75.4 89.1 80.1 71.0 57.0 AgentCPM-GUI (Zhang et al., 2025b) 84.3 92.2 75.1 70.4 80.7 56.0 72.3 54.6 39.4 2.4

MagicGUI-CPT 98.5 98.5 97.2 95.5 96.3 92.9 88.5 82.3 72.9 93.2 MagicGUI-RFT 99.7 97.5 97.5 97.2 95.6 94.0 92.1 80.4 74.1 92.1

关于接地能力,有多种指标可用于评估,包括两个中心点之间的距离、并交交集 (IoU) 以及边界框内的点包 含情况。考虑到代理在实际 GUI 应用程序中需要与可选择的 UI 元素进行交互,我们最终选择边界框内的点 包含作为评估接地能力的标准。此外,对于仅输出边界框的模型,我们使用边界框的中心点进行评估。

如表 5 所示,MagicGUI-CPT 在移动平台上准确定位边界框中的 UI 元素方面表现出卓越的能力,在 ScreenS pot v2 mobile 和 Os-Atlas-mobile 中分别实现了 90.2% 和 95.2% 的准确度。这种性能强调了模型在不同数据集 上的稳健性和泛化性。采用边界框中包含点作为评估指标符合实际应用需求,进一步验证了MagicGUI-CPT 在现实世界GUI基础任务中的有效性。

## 5.3 GUI代理能力

为了全面评估 MagicGUI Agent 的功能,我们的评估主要集中在 Magic-RICH 数据集以及开源基准测试上。 Magic-RICH 数据集专门针对中文环境和业务相关场景而设计,确保与目标 HONOR 移动设备的相关性和适 用性。在这个基准测试中,我们设计了一个统一的评估提示模板,除了UI-TARS和AgentCPM-GUI,它们使 用自己的提示,如附录B所示。

MagicGUI 代理与 Magic-RICH 数据集上的其他基线之间的性能比较如表 6 所示。对于每个子集,我们报告 动作类型准确度 (Type)、接地准确度 (Grd) 和步骤成功率 (SR),其中 Type 仅评估动作类型的准确度,Grd 评 估接地准确度,SR 还考虑所有参数。 MagicGUI-RFT 在例程、指令和复杂子集上分别实现了约 97.5%、94.0 % 和 74.1% 的最高 SR。我们观察到 RFT 可能会降低 CPT 在处理异常子集上的性能;我们怀疑这是增强泛 化性能的代价,这可能会混淆某些正常和异常的例子。此外,我们的空间增强复合奖励函数仅考虑具有正确 动作类型的样本的坐标准确性,以防止奖励黑客现象。因此,RFT 的整体接地能力在指标上表现出下降,同 时实现了较高的 SR。

为了评估 MagicGUI 的泛化性能,我们在开源基准测试上进行了一系列全面的实验:AndroidControl 和 GUI-Odyssey。具体来说,AndroidControl基准测试包括AndroidControl-Low和AndroidControl-High两个版本,其中 AndroidControl-Low提供步骤级指令,而AndroidControl-High仅包含任务级查询,这对GUI代理模型提出了更 大的挑战。

18

[Source page 19]

**表 7:开源 AndroidControl 和 GUI-Odyssey 数据集的性能比较。我们报告动作类型准确性(Type)和步骤成 功率(SR)。粗体和下划线表示最好和第二好的结果。 *OS-Atlas 在 GUI-Odyssey 基准测试上使用不同的训 练/测试分割,不能直接比较。**

Agent Models AC-Low AC-High GUI-Odyssey

Type SR Type SR Type SR

Closed-source Models GPT-4o (Hurst et al., 2024) -19.5 -20.8 -20.4 Gemini 2.0 (Pichai et al., 2024) -28.5 -60.2 -3.3 Claude 2.0 (Anthropic, 2024) -28.5 -12.5 60.9 -

Open-source Models Qwen2-VL-7B (Wang et al., 2024c) 55.7 36.2 45.8 21.2 58.6 13.3 Qwen2.5-VL-7B (Bai et al., 2025) 94.1 85.0 75.1 62.9 59.5 46.3 Aguvis-7B (Xu et al., 2024) 93.9 89.4 65.6 54.2 26.7 13.5 OS-Atlas-7B (Wu et al., 2024c) 73.0 67.3 70.4 56.5 91.8* 76.8* UI-TARS-7B (Qin et al., 2025) 95.2 91.8 81.6 74.4 86.1 67.9 AgentCPM-GUI (Zhang et al., 2025b) 94.4 90.2 77.7 69.2 90.9 75.0

MagicGUI-CPT 94.5 86.7 84.6 73.1 90.4 73.5 MagicGUI-RFT 97.2 93.5 84.7 76.3 89.7 74.3

我们遵循 AgentCPM-GUI(Zhang 等人,2025b)以确保不同基线之间的公平比较,并注意到 OS-Atlas 在 GU I-Odyssey 基准上采用了不同的训练/测试划分。鉴于我们的点击和文本输入动作包含坐标位置信息,其逻辑 与开源基准的逻辑不一致,因此我们在评估过程中调整了这两个动作的标准。此外,对于 Navigate back 动 作,我们的模型可能会直接输出点击动作来点击屏幕上的后退箭头,并且相关的检测标准也进行了修改。如 表 7 所示,MagicGUI-RFT 在 AndroidControl-Low 和 AndroidControl-High 基准测试中分别实现了约 93.5% 和 76.3% 的最高步进成功率 (SR)。在GUI-Odyssey基准测试中,MagicGUI-RFT的性能可与最先进的AgentCPM-GUI相媲美,体现了MagicGUI卓越的泛化性能。

## 6 未来的工作

目前的模型主要依靠CPT强大的低级运算精度和RFT带来的泛化改进,在Magic-RICH基准上表现强劲。然而 ,由于我们的训练数据集中高级中文应用任务的可用性有限,我们将逐步建立构建这些训练和测试数据的管 道,并且这项工作不断改进。此外,我们将专注于为荣耀移动设备开发更通用、更高效的商业应用。将考虑 以下几个方面。

综合多式联运模型。未来的研究将致力于开发一种更全面、更统一的多模态模型,集成文本、图像、语音和 视频输入,以增强模型对复杂多模态数据的理解和推理能力。此外,研究不同模态之间更有效的交互和融合 机制将提高模型在现实场景中的泛化性和适用性。

用户交互。增强模型与用户的交互能力,特别是在理解和响应 GUI 中的自然语言或语音指令方面,代表了 一个有前途的方向。未来的研究可能会探索更灵活、更自然的交互方法,包括多轮对话、主动澄清查询和个 性化交互策略,以提高用户体验和任务执行准确性。

记忆和个性化。未来的研究可以研究纳入长期记忆机制,使模型能够保留用户偏好、历史操作和上下文信息 ,从而促进个性化任务执行和推荐。此外,动态内存更新和管理技术可以支持跨不同用户任务和场景的持续 学习和适应。

19

[Source page 20]

边云协作。考虑到移动设备的计算限制,未来的工作可能会研究边缘云协作的架构,动态分配计算任务并优 化资源利用率。这种方法可以增强实时响应能力和隐私保护,同时确保复杂的长水平任务的高效执行。

工具调用和 MCP 服务。探索模型调用外部工具和模型上下文协议(MCP)服务的能力是另一个关键方向。 这包括集成 HONOR Native 代理和第三方 API、自动化脚本执行以及实现跨平台数据交换,以扩展模型的功 能能力并增强其在实际应用中的实际灵活性。

## 7 结论

本文介绍了 MagicGUI,这是一个基础移动 GUI 代理,旨在解决现实 GUI 环境中的感知、基础和推理问题。 我们引入 GUI 数据管道来构建迄今为止最大、最多样化的以 GUI 为中心的多模态数据集,并提出了一个涵 盖感知和交互任务的统一注释框架。我们的两阶段训练范例可以在各种基准上实现稳健且通用的学习。这些 进步共同支持附录C中演示的系统级使用场景。在未来的工作中,我们的目标是通过多轮用户交互能力、更 丰富的多模式输入、用户个性化以及通过工具调用和边云协作支持实际部署来扩展MagicGUI。

## 参考

人为的。介绍计算机使用、新的克劳德 3.5 十四行诗和克劳德 3.5 俳句。,2024 年。URL https://www. anthro pic.com/news/3-5-models-and-computer-use,2024。

白浩、周逸飞、潘嘉仪、Mert Cemri、Alane Suhr、Sergey Levine 和 Aviral Kumar。 Digirl:通过自主强化学 习在野外训练设备控制代理。 Advances in Neural Information Processing Systems (NeurIPS),37:12461–12495 ,2024。

白帅,陈克勤,刘学静,王家林,葛文斌,宋思波,党凯,王鹏,王世杰,唐军,等。 Qwen2.5-vl技术报告 。 arXiv preprint arXiv:2502.13923,2025 年。

柴宇翔、黄思源、牛亚哲、肖韩、刘亮、张定宇、高鹏、任帅和李红生。 Amex:用于移动 GUI 代理的 And roid 多注释博览会数据集。 arXiv preprint arXiv:2407.17490,2024 年。

陈文通,崔俊波,胡金一,秦雨佳,方俊杰,赵越,王崇义,刘俊,陈桂荣,霍玉鹏,等。 Guicourse:从 通用视觉语言模型到多功能 GUI 代理。 arXiv preprint arXiv:2406.11317,2024a。

陈喆,王伟云,田浩,叶胜龙,高张伟,崔二飞,童文文,胡孔志,罗家鹏,马正,等。我们离 gpt-4v 还 有多远?通过开源套件缩小与商业多式联运模型的差距。 Science China Information Sciences,67(12):22010 1,2024b。

陈喆,吴建南,王文海,苏伟杰,陈果,星森,钟慕彦,张庆龙,朱喜洲,卢乐伟,等。 Internvl:扩大视 觉基础模型并调整通用视觉语言任务。 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),第 24185–24198 页,2024c。程传 奇、关健、吴伟、严睿。从最少到最多:通过数据合成构建即插即用的视觉推理器。 arXiv preprint arXiv:2406.19934,2024a。程侃志、孙秋实、褚友刚、徐方志、李彦涛、张建兵和吴志勇。 Se eclick:利用高级可视化 GUI 代理的 GUI 基础。 arXiv preprint arXiv:2401.10935,2024b。戈蒂埃·达根、弗兰 克·凯勒和亚历克斯·拉斯卡里德斯。法学硕士动态规划,2023 年。URL https://arxiv.org/abs/2308.06391。董官 廷、袁宏毅、陆克明、李成鹏、薛明峰、刘大一恒、王伟、郑源、周昌和周景仁。大型语言模型的能力如何 受到监督微调数据组合的影响。 arXiv preprint arXiv:2310.05492,2023。窦诗涵,刘岩,贾浩翔,周恩宇, 熊力茂,单俊杰,黄彩爽,王晓,范晓然,席志恒,等。 Stepcoder:通过编译器反馈的强化学习来改进代码 生成。 Proceedings of the Annual Meeting of the Association for Computational Linguistics (ACL),第 4571–4585 页,2024 年。Boyu Gou、Ruohan Wang、Boyuan Cheng、Yanan Xie、Cheng Chang、Yiheng Shu、Huan Sun 和 Yu Su。像人类一样浏览数字世界:GUI 代理的通用视觉基础。在 International Conference on Learning Representations (ICLR),2025 年。

20

[Source page 21]

Aaron Grattafiori、Abhimanyu Dubey、Abhinav Jauhri、Abhinav Pandey、Abhishek Kadian、Ahmad Al-Dahle 、Aiesha Letman、Akhil Mathur、Alan Schelten、Alex Vaughan 等。骆驼 3 群模型。 arXiv preprint arXiv:2407.21783,2024。顾书豪,张嘉陵,周思远,余凯文,邢兆虎,王良栋,曹周,贾金涛 ,张卓一,王逸轩,等。 Infinity-mm:利用大规模和高质量的指令数据扩展多模式性能。 arXiv preprint arXiv:2410.18558,2024。郭大亚,杨德建,张浩伟,宋俊晓,张若宇,徐润鑫,朱启浩,马 世荣,王培毅,毕晓,等。 Deepseek-r1:通过强化学习激励 llms 的推理能力。 arXiv preprint arXiv:2501.12948,2025。洪文一,王维涵,吕青松,徐家政,于文猛,季俊辉,王岩,王子涵,董宇晓, 丁明,等。 Cogagent:GUI 代理的可视化语言模型。 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR),第 14281–14290 页,2024 年。Yu-Chung Hsiao、Fedir Zubach、Maria Wang 和 Jindong Chen。 Screenqa:移动应用屏幕截图上的大规模问答对,2024 年。Aaron Hurst、Adam Lere r、Adam P Goucher、Adam Perelman、Aditya Ramesh、Aidan Clark、AJ Ostrow、Akila Welihinda、Alan Haye s、Alec Radford 等。 Gpt-4o系统卡。 arXiv preprint arXiv:2410.21276,2024。Aaron Jaech、Adam Kalai、Ada m Lerer、Adam Richardson、Ahmed El-Kishky、Aiden Low、Alec Helyar、Aleksander Madry、Alex Beutel、A lex Carney 等。 Openai o1系统卡。 arXiv preprint arXiv:2412.16720,2024。Jeffrey Li、Alex Fang、Georgios S myrnis、Maor Ivgi、Matt Jordan、Samir Yitzhak Gadre、Hritik Bansal、Etash Guha、Sedrick Scott Keh、Kushal Arora 等。 Datacomp-lm:寻找下一代语言模型训练集。 Advances in Neural Information Processing Systems (NeurIPS),37:14200–14282,2024a。

李开新、孟紫阳、林宏展、罗紫阳、田雨辰、马晶、黄志勇和蔡达成。 Screenspot-pro:Gui 接地,适合专业 高分辨率计算机使用。 arXiv preprint arXiv:2504.07981,2025 年。

李伟、William E Bishop、Alice Li、Christopher Rawles、Folawiyo Campbell-Ajala、Divya Tyamagundlu 和 Ori ana Riva。关于数据规模对 ui 控制代理的影响。 Advances in Neural Information Processing Systems (NeurIPS),3 7:92130–92154,2024b。李杨、李刚、何鲁恒、郑静洁、李红、关志伟。小部件标题:为移动用户界面元 素生成自然语言描述。 arXiv preprint arXiv:2010.04295,2020。

林庆红、李林杰、高迪飞、杨正源、吴世伟、白泽辰、雷斯坦伟贤、王丽娟和迈克郑寿。 Showui:一种 GU I 视觉代理的视觉-语言-动作模型。 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) ,第 19498–19508 页,2025 年。

刘谦、郑晓森、Niklas Muennighoff、曾光涛、窦龙旭、庞天宇、蒋静和林敏。 Regmix:数据混合作为语言 模型预训练的回归。 arXiv preprint arXiv:2407.01492,2024 年。

刘宇航、李鹏翔、谢丛凯、胡泽伟、韩晓天、张胜宇、杨红霞和吴飞。 Infigui- r1:将多模式 GUI 代理从反 应性参与者推进到深思熟虑的推理者。 arXiv preprint arXiv:2504.14239,2025a。刘志远、张雨婷、刘锋、张 昌旺、孙英和王军。 Othink-mr1:通过动态强化学习激发多模态广义推理能力。 arXiv preprint arXiv:2503.16081,2025b。刘子宇、孙泽一、臧宇航、董晓毅、曹宇航、段浩东、林大华和王 佳琪。 Visual-rft:视觉强化微调。 arXiv preprint arXiv:2503.01785,2025c。陆全峰、邵文琪、刘子涛、孟凡 庆、李博轩、陈伯通、黄思源、张凯鹏、乔宇和罗平。 Gui odyssey:移动设备上跨应用程序 GUI 导航的综 合数据集。 arXiv preprint arXiv:2406.08451,2024a。路亚东、杨建伟、沉叶龙和艾哈迈德·阿瓦达拉。 Omnip arser 用于基于纯视觉的 GUI 代理。 arXiv preprint arXiv:2408.00203,2024b。路正熙、柴宇翔、郭亚轩、尹 希、刘亮、王浩、肖韩、任帅、熊关敬和李红生。 Ui-r1:通过强化学习增强 GUI 代理的动作预测。 arXiv preprint arXiv:2503.21620,2025。罗润,王璐,何万伟,夏晓波。 Gui-r1:用于 GUI 代理的通用 r1 风 格视觉语言动作模型。 arXiv preprint arXiv:2504.10458,2025 年。

21

[Source page 22]

Dang Nguyen、Jian Chen、Yu Wang、Gang Wu、Namyong Park、Zhengmian Hu、Hanjia Lyu、Junda Wu、Ry an Aponte、Yu Xia 等。桂特代理:一项调查。 arXiv preprint arXiv:2412.13501,2024 年。Sundar Pichai、D Hassabis 和 K Kavukcuoglu。介绍Gemini 2.0:2024年代理时代的新人工智能模型。Yujiaqin、YiningYe、Junj ieFang、HaomingWang、ShihaoLiang、ShizuoTian、JundaZhang、JiahaoLi、YunxinLi、ShijueHuang等人。 Ui -tars:开创了与本机代理的自动化 GUI 交互。 arXiv preprint arXiv:2501.12326,2025 年。约翰内斯·施奈德、 克里斯蒂安·梅斯克和波琳·库斯。基础模型:人工智能的新范式。 Business & Information Systems Engineering ,66(2):221–231,2024。字节跳动种子。 Ui-tars-1.5。 https://seed-tars.com/1.5, 2025. 邵志宏、王培宜、朱 启浩、徐润鑫、宋俊晓、毕晓、张浩伟、张明川、李玉坤、吴宇等。 Deepseekmath:在开放语言模型中突破 数学推理的极限。 arXiv preprint arXiv:2402.03300,2024。沉浩战,刘鹏,李景城,方春欣,马一波,廖佳 佳,沉巧丽,张子伦,赵康佳,张倩倩,等。 Vlm-r1:一种稳定且可推广的 r1 式大型视觉语言模型。 arXiv preprint arXiv:2504.07615,2025。沉敏杰和杨启凯。从思想到机器:manus ai 作为完全自主的数字代理 的崛起,2025 年。URL https://arxiv.org/abs/2505.02024。诺亚·辛恩、费德里科·卡萨诺、爱德华·伯曼、阿什 温·戈皮纳特、卡蒂克·纳拉西姆汉和姚舜宇。反思:具有言语强化学习的语言代理,2023 年。URL https://arx iv.org/abs/2303.11366。

王俊阳、徐海洋、叶家博、严明、沉伟周、张吉、黄飞和桑吉涛。移动代理:具有视觉感知的自主多模式移 动设备代理。 arXiv preprint arXiv:2401.16158,2024a。

王雷,马陈,冯雪阳,张泽宇,杨浩,张景森,陈志远,唐家凯,陈旭,林彦凯,等。基于大语言模型的自 治代理的调查。 Frontiers of Computer Science,18(6):186345,2024b。

王鹏、白帅、谭思南、王士杰、范志浩、白金泽、陈克勤、刘学静、王家林、葛文斌、范杨、党凯、杜孟飞 、任宣成、门锐、刘大一恒、周常、周景仁和林俊阳。 Qwen2-vl:增强视觉语言模型在任何分辨率下对世 界的感知。 arXiv preprint arXiv:2409.12191,2024c。

王太一、吴志浩、刘建恒、郝建业、王军和邵昆。 Distrl:用于设备上控制代理的异步分布式强化学习框架 。 arXiv preprint arXiv:2410.14803,2024d。

王伟瀚、吕青松、余文梦、洪文一、季琪、王彦、季俊辉、杨卓毅、赵雷、宋熙轩等。 Cogvlm:预训练语 言模型的视觉专家。 Advances in Neural Information Processing Systems (NeurIPS),37:121475–121499,2024 e。王小强和刘邦。 Oscar:通过状态感知推理和重新规划来控制操作系统。 arXiv preprint arXiv:2410.18963 ,2024。吴鹏浩,马胜男,王波,余嘉恒,卢乐伟,刘子伟。 Gui-reflection:为多模式 GUI 模型提供自我反 射行为。 arXiv preprint arXiv:2506.08012,2025a。吴勤卓、徐伟凯、刘伟、谭涛、刘剑锋、李安、栾建、王 斌和尚硕。 Mobilevlm:一种视觉语言模型,用于更好地理解 UI 内和 UI 间,2024a。网址 https://arxiv.org/ab s/2409。 14818.吴勤卓,刘伟,栾建,王斌。 Reachagent:通过页面到达和操作增强移动代理。 arXiv preprint arXiv:2502.02955,2025b。吴志勇、韩成成、丁子辰、翁振民、刘周勉泽、姚舜宇、余涛和孔 令鹏。 Os-copilot:走向自我完善的多面手计算机代理。 arXiv preprint arXiv:2402.07456,2024b。吴志勇, 吴振宇,徐方志,王一安,孙秋实,贾成友,程侃志,丁子辰,陈立恒,梁浦浦,等。 Os-atlas:通用 GUI 代理的基础操作模型。 arXiv preprint arXiv:2410.23218,2024c。夏春秋、邓银林、索伦·邓恩和张令明。无代 理:揭秘基于 llm 的软件工程代理。 arXiv preprint arXiv:2407.01489,2024。LLM-核心团队小米。 Mimo-vl 技术报告,2025 年。URL https://arxiv.org/abs/2506.03569。

22

[Source page 23]

谢天、高子天、任庆南、罗浩明、洪雨倩、戴布莱恩、周乔伊、邱凯、吴志荣和罗冲。 Logic-rl:通过基于 规则的强化学习释放 llm 推理。 arXiv preprint arXiv:2502.14768,2025 年。

谢天宝,张丹阳,陈继轩,李晓川,赵思恒,曹瑞生,Toh J Hua,周军成,Dongchan Shin,Fangyu Lei,等 。 Osworld:对真实计算机环境中开放式任务的多模式代理进行基准测试。 Advances in Neural Information Processing Systems,37:52040–52094,2024 年。

徐逸恒、王泽坤、王俊丽、卢敦杰、谢天宝、Amrita Saha、Doyen Sahoo、陶宇和蔡明熊。 Aguvis:用于自 主 GUI 交互的统一纯视觉代理。 arXiv preprint arXiv:2412.04454,2024 年。

安阳、杨宝松、张北辰、惠斌元、郑波、余博文、李成远、刘大一恒、黄飞、魏浩然、林焕、杨建、涂建宏 、张建伟、杨建新、杨家喜、周静仁、林俊阳、党凯、卢克明、包克勤、杨克新、余乐、李美、薛明峰、张 培、朱勤、门锐、林润吉、李天浩、夏廷宇、任兴章、任宣成、杨帆、杨苏、张益昌、万宇、刘玉琼、崔泽 宇、张振如和邱子涵。 Qwen2.5技术报告。 arXiv preprint arXiv:2412.15115,2024a。

安阳、李安峰、杨宝松、张北辰、惠斌源、郑博、余博文、高昌、黄承恩、吕晨旭、郑楚杰、刘大一恒、周 范、黄飞、胡峰、葛浩然、魏浩然、林焕、唐家龙、杨建、涂建红、张建伟、杨建新、杨家喜、周静、周静 仁、林俊阳、党凯、包克勤、可欣杨、余乐、邓良浩、李美、薛明峰、李明泽、张培、王鹏、朱勤、门瑞、 高瑞泽、刘世轩、罗双、李天浩、唐天一、殷文标、任兴章、王新宇、张新宇、任宣成、杨帆、苏扬、张宜 昌、张英儿、万宇、刘玉琼、王泽坤、崔泽宇、张振如、周志鹏、邱子涵. Qwen3 技术报告,2025a。网址 ht tps://arxiv.org/abs/2505.09388。

杨建伟,张浩,李峰,邹雪艳,李春元,高剑峰。设置标记提示在 gpt-4v 中释放出非凡的视觉基础。 arXiv preprint arXiv:2310.11441,2023 年。

杨宇豪、王悦、李东旭、罗紫阳、陈北、黄超和李俊楠。 Aria-ui:GUI 指令的视觉基础。 arXiv preprint arXiv:2412.16256,2024b。

杨宇明,杨楠,叶俊杰,窦诗涵,王晓,李硕,吕慧杰,吴明奇,桂涛,张琪,等。测量指令调整的数据多 样性:系统分析和可靠的指标。 arXiv preprint arXiv:2502.17184,2025b。

姚舜宇、赵杰弗里、余殿、杜南、伊扎克·沙夫兰、卡蒂克·纳拉西姆汉和曹元。 React:在语言模型中协同推 理和行动,2023 年。URL https://arxiv.org/abs/2210.03629。

叶家胜、刘培举、孙天翔、詹军、周云华和邱西鹏。数据混合法则:通过预测语言建模性能来优化数据混合 。 arXiv preprint arXiv:2403.16952,2024 年。

Keen You、张浩天、Eldon Schoop、Floris Weers、Amanda Swearngin、Jeffrey Nichols、Yinfei Yang 和 Zhe G an。 Ferret-ui:基于多模式 LLMS 的移动 ui 理解。 European Conference on Computer Vision (ECCV),第 240 -255 页。施普林格,2024。

张超云、李立群、何士林、张旭、乔波、斯勤、马明华、康宇、林庆伟、Saravan Rajmohan 等。 Ufo:一个 以 ui 为中心的 Windows 操作系统交互代理。 arXiv preprint arXiv:2402.07939,2024a。

张驰、赵阳、刘家轩、李燕达、韩玉成、陈鑫、黄泽标、付斌和余刚。 Appagent:作为智能手机用户的多模 式代理。 Proceedings of the CHI conference on Human Factors in Computing Systems (CHI),第 1-20 页,2025a 。

张浩天、高明飞、甘哲、Philipp Dufter、Nina Wenzel、Forrest Huang、Dhruti Shah、杜宪志、Bowen 张、Ya nghao Li 等。嗯1。图 5:多模式 llm 微调的方法、分析和见解。 arXiv preprint arXiv:2409.20566,2024b。

张忠,路亚西,付一坤,霍玉鹏,杨慎之,吴业赛,韩斯,丛欣,陈浩天,林彦凯,等。 Agentcpm-gui:构 建具有强化微调的移动使用代理。 arXiv preprint arXiv:2506.01391,2025b。

周雨琪,戴孙浩,王帅,周凯文,贾庆林,等。 Gui-g1:了解 GUI 代理中视觉基础的类似 r1-zero 的训练。 arXiv preprint arXiv:2505.15810,2025 年。

23

[Source page 24]

100.00%

CPT-full-act CPT-half-act-think CPT-full-act-think Direct Spatial Indirect

## 推理消融

基本点击操作的推理。为了研究显式推理在基本 GUI 操作中的效果,我们重点关注单步单击操作,它代表 了最基本、最频繁的用户交互类型。该实验旨在评估模型处理复杂用户界面信息并在不同指令风格下做出准 确决策的能力。我们从 Magic-RICH 测试数据集中采样了一个子集,如第 5.1 节所述,仅包含点击操作。该 子集涵盖了三类查询:直接指令、间接指令和空间指令,其中直接指令源自直接描述场景,后两者来自复杂 描述场景。

我们首先准备了一个基础模型(CPT-no-act),仅根据辅助数据(例如 VQA 和接地数据)进行训练,没有 明确的动作监督,遵循第 3.1 节中的 CPT 训练设置。接下来,我们构建了一个由 30k 个样本组成的动作数据 集,包括中等级别和状态转换动作。按照前面描述的推理数据合成方法,我们生成了一个数据集,其中一半 的样本都用明确的逐步推理轨迹进行了注释。我们使用这个推理增强子集来训练模型 CPT-half-act-think。随 后,我们通过对剩余一半数据应用 DF-GRPO 训练来进一步改进模型,得到 CPT-full-act-think。为了进行比 较,我们还使用相同的总共 30k 动作数据训练了一个模型 (CPT-full-act),而没有任何推理痕迹。应该注意的 是,单步动作的推理轨迹通常包括对给定指令的分析和当前 GUI 界面的详细描述。

实验结果。如图 6 所示,显式推理带来了显着的改进。值得注意的是,CPT-half-act-think 仅使用一半带有推 理轨迹注释的数据进行训练,在间接和空间指令上已经超越了完全监督的 CPT-full-act,同时在直接指令上 实现了可比的性能。此外,在推理增强模型上应用强化学习训练后,性能进一步增强,特别是对于间接指令 和空间指令。具体来说,直接指令的准确率从 93.1% 提高到 95.1%,空间指令的准确率从 69.4% 提高到 81.5 %,间接指令的准确率从 59.3% 提高到 73.6%。这些结果表明,注入显式推理能力与 RL 优化相结合,可以 大大提高模型在基本 GUI 操作任务上的泛化性和鲁棒性。特别是,思维增强模型在涉及空间和间接指令的 挑战性案例中表现出明显的优势。

**图 6:不同训练设置的直接、空间和间接指令的消融结果。**

![图 6](articles/a52/images/a52-007.png)

24

[Source page 25]

## B 提示模板

B.1 MagicGUI

MagicGUI: A Unified Prompt Template

System Message

你是一个手机移动助手。

User

已知用户在界面<image>,提出了要求: [user_request]

你认为合理的单步操作是什么?除了函数调用之外,你不能输出任何其他内容。你可以调用以下函 数来控制智能手机:

UI基础操作: 1.tap(x,y)该函数用于在智能手机屏幕上点击特定点,坐标x 和y 表示待点击控件中心位置。 2.scroll(x,y,direction) 该函数用于从起始坐标(x,y) 开始在智能手机屏幕上滑动操作,direction为手指 滑动的方向,可以是"up"、"down"、"left" 或"right"。 3.text(x,y,text_input) 该函数用于在智能手机屏幕上输入指定的文本text_input。坐标x 和y 表示待点 击控件的中心位置。

手机按键操作: 4.navigate_back() 该函数用于返回智能手机的上一个屏幕。 5.navigate_home() 该函数用于返回手机的home screen。

其他操作: 6.long_press(x,y) 该函数用于在智能手机屏幕上的特定点执行长按操作。坐标x 和y 表示待点击控 件的中心位置。 7.wait() 该函数表示在当前页面等候。 8.enter() 该函数表示按下enter键。 9.take_over(message) 该函数用于提示用户接管智能手机,其中message 是提示用户接管手机的原 因。如果原因不确定,请填写“请您接管当前界面”。 10.drag(x1,y1,x2,y2) 该函数执行一个对起始和终点敏感的拖动操作,表示手指从点(x1,y1)拖到 点(x2,y2)。常见的场景包括滑块拖动、滚动选择器拖动和图片裁剪。 11.screen_shot() 该函数用于截图。 12.long_screen_shot() 该函数用于长截图。 13.call_api(api_name,operation) 对指定的APP进行操作。api_name是API的名称。operation可以选 择open或者kill。例如,call_api(Amazon, open)意味着打开亚马逊APP。 如果你发现当前指令无法在当前页面上执行,你需要输出no_answer()。如果你发现当前指令已完 成,你需要输出action_completed()。 [current_screenshot]

Assistant

[thought_and_action]

B.2 UI-TARS

UI-TARS提示模板

系统消息

你是一个有用的助手。

25

[Source page 26]

用户

您是 GUI 代理。您将获得一项任务和您的操作历史记录以及屏幕截图。您需要执行下一步操作才能 完成任务。

输出格式

想法: 。 。 。行动 : 。 。 。

行动空间 click(start_box='<|box_start|>(x1,y1)<|box_end|>') long_press(start_box='<|box_start|>(x1,y1)<|box_end|>', t ime='') type(content='') #如果要提交输入,请在末尾使用“\n”的内容。滚动(方向='向下或向上或向右 或向左') open_app(app_name='') 拖动(start_box='<|box_start|>(x1,y1)<|box_end|>', end_box='<|box_start |>(x2,y2)<|box_end|>') press_back() press_home() no_answer() wait() action_completed() # 在内容部分使 用转义字符 '、" 和 \n,以确保我们能够解析正常的 python 字符串格式的内容。 finish() # 无论成功还 是失败,都提交任务。

笔记 - 在思想部分使用英语。 - 在思想部分用一句话总结你的下一步行动(及其目标 元素)。

使用说明 [用户请求]

助手

想法:[low_lew_instruction] 行动:

B.3 AgentCPM-GUI

AgentCPM-GUI Prompt Template

System Message

你是一个手机移动助手。

User

# Role 你是一名熟悉安卓系统触屏GUI操作的智能体,将根据用户的问题,分析当前界面的GUI元素和布 局,生成相应的操作。

# Task 针对用户问题,根据输入的当前屏幕截图,输出下一步的操作。

# Rule - 以紧凑JSON格式输出

26

[Source page 27]

- 输出操作必须遵循Schema约束

# Schema { "type":"object", "description":"执行操作并决定当前任务状态", "additionalProperties":false, "required": ["thought"], "properties": {"thought": {"type":"string","description":"智能体的思维过程"}, "POINT":{"ref":"/defs/Location","description":"点击屏幕上的指定位置"}, "to": {"description":"移动,组合手势参数", "oneOf": [{"enum["up","down","left","right"], "description":"从当前点出发,执行滑动手势操作,方向包括向上、向下、向左、向右"}, {"ref":"/defs/Location","description":"移动到某个位置"}]}, "duration":"type":"integer","description":"动作执行的时间或等待时间,毫秒", "minimum":0,"default":200, "PRESS":{"type":"string", "description":"触发特殊按键,HOME为回到主页按钮,BACK为返回按钮,ENTER为回车按钮", "enum":["HOME","BACK","ENTER"]}, "TYPE":"type":"string","description":"输入文本", "STATUS":{"type":"string", "description":"当前任务的状态。 特殊情况:satisfied, 无需操作;impossible, 任务无法完成; interrupt,任务中断; need_feedback,需要用户反馈;", "enum":["continue","finish","satisfied","impossible","interrupt","need_feedback"],"default":"continue"}}, "defs":"Location":{"type":"array", "description":"坐标为相对于屏幕左上角位原点的相对位置,并且按照宽高比例缩放 到0~1000,数组第一个元素为横坐标x,第二个元素为纵坐标y", "items":"type":"integer","minimum":0,"maximum":1000,"minItems":2,"maxItems":2} } [current_screenshot]

Assistant

[thought_and_action]

## C 系统级用法

如图7所示,在实际业务场景中,我们的MagicGUI模型在系统层面的应用有以下三种方式:

• 单步导航。我们从知识库中检索单步操作指令,随后使用 MagicGUI 执行这些指令,并迭代地重复 此过程以实现用户的目标,如图 8 所示。

• 使用知识库 (KB) 进行任务导航。我们根据导航任务从知识库中检索相关的导航计划来指导模型完成 任务。在导航过程的每个步骤中,模型都会通过考虑移动设备上执行操作的历史记录和当前屏幕状 态来动态调整导航计划,从而确定该步骤要执行的精确操作。通过迭代细化导航计划以及与设备当 前屏幕的交互,模型逐步完成用户的任务,如图 9 所示。

• 没有知识库 (KB) 的任务导航。没有知识库的系统级使用与有知识库的系统级使用类似,主要区别 是缺少用于任务导航初始化的知识库导航计划,如图 10 所示。

27

[Source page 28]

## Single-step Navigation Task Navigation with Knowledge Base Task Navigation without Knowledge Base

## MagicGUI System-level Usage

## Search for Honor 400 on Taobao

## 1. open the Taobao app

## KB: Knowledge Base

## 2. type honor 400 in the search bar KB

## text(224,70,honor 400)

## 3. click the search button KB

## Search for Honor 400 on Taobao

Observe screenshot 1 Plan: 1、open the Taobao app 2、type honor 400 in the search bar 3、press enter key to search Step 1 action: callapi( taobao,open)

Observe screenshot 2 Plan: 1、open the Taobao app 2、type honor 400 in the search bar 3、tap the search button Step 2 action: text(224,70,honor 400)

Observe screenshot 3 Plan: 1、open the Taobao app 2、type honor 400 in the search bar 3、tap the search button Step 3 action: tap(944,72)

## Search for Honor 400 on Taobao

Observe screenshot 1 Plan: 1、open the Taobao app 2、type honor 400 in the search bar 3、press enter key to search Step 1 action: callapi( taobao,open)

Observe screenshot 2 Plan: 1、open the Taobao app 2、type honor 400 in the search bar 3、tap the search button Step 2 action: text(224,70,honor 400)

Observe screenshot 3 Plan: 1、open the Taobao app 2、type honor 400 in the search bar 3、tap the search button Step 3 action: tap(944,72)

Please help me view the

## items I have favorited in the

## past three months on Vipshop.

## Single-step instruction

## Open the Vipshop app.

## call api(Vipshop,open)

## KB: Knowledge Base

## Single-step instruction

## Single-step instruction

## Click the Favorite button.

## Single-step instruction

## Scroll the filter bar to

call api Single-step instruction

## Click the drop-down

## arrow of the Favorite

## Single-step instruction

## items favorited within

## the last three months.

## Step-by-step action instruction guidance retrieved from knowledge base

**图 7:系统级使用案例。**

![图 7](articles/a52/images/a52-008.png)

**图 8:单步导航的演示案例。**

![图 8](articles/a52/images/a52-009.png)

## 28

[Source page 29]

## Coarse-grained task plan retrieved from knowledge base

## Task: Please help me search for ������������and play the first video search result.

Observation: This is a short video playback page. At the top of the page, there are a back arrow, a search icon, and a video section navigation bar. At the bottom, there is a ������������������������������������������������������ current page, I need to adjust the existing plan (from KB) and make it more detailed. And the first step I need to preform is to click the search icon and type �������������

Plan: ����������������������������������������������� 2. Click the search button . 3. Filter out non-video search results. 4. Play the first video. 5. Task completed.

Observation: The image shows the list of high-frequency search suggestions that appear after entering ��������������������������������������������������� task and the navigate plan, I only need to search �������������������������������������������

Plan: ����������������������������������������������� 2. Click the search button . 3. Filter out non-video search results. 4. Play the first video. 5. Task completed.

Navigation plan retrieved from KB: 1. Search for ������������. 2. Filter out non-video search results. 3. Play the first video result.

## KB: Knowledge Base

Observation: The current screenshot shows the search results of the securities. At the top of the page, there are buttons for filtering the results by categories such as Videos (视频), Consultations (咨询), and Images (图片). According to the task, I need to select the first video search result. Therefore, the next step is to click the Video button to filter the search results.

Plan: 1. Click the search icon and type ������������� 2. Click the search button. 3. Click the Video button to filter the search results. 4. Play the first video. 5. Task completed.

Observation: This screenshot shows the video search results for securities. The ����������������������������������� knowledge of the securities ����������������������CrusoeH. ������������������������������������ is to click this video.

Plan: 1. Click the search icon and type ������������� 2. Click the search button. 3. Click the Video button to filter the search results. 4. Play the first video. 5. Task completed.

Observation: This screenshot is playing a video titled ����������������������������������� ���������������are able to favorite, comment, bookmark and share the video. According to the operation history, it appears that I have already ���������������������������

Plan: 1. Click the search icon and type ������������� 2. Click the search button. 3. Click the Video button to filter the search results. 4. Play the first video. 5. Task completed.

## Autonomous task execution without knowledge injection

## Please help me safely clear the

## cache of the Baidu app.

Observation: The current screenshot shows the mobile home screen, comprising five functional modules: Popular Services (热门服务), Shopping (购物), Daily Videos (每日视频), Mini Games (小游戏), and Search & Discover (搜索发现). At the bottom, there are icons such as Phone, Messaging, Browser, and Camera. I need to formulate a plan based on the user's task. Since, the Baidu app is not directly accessible from this screenshot, I need to use the API call to initiate it.

Plan: 1. Open Baidu app. ���������������������������������� 3. Click on Cache Clear button. 4. Task completed

Observation: The current screenshot shows the Baidu ������������������������������������� at the top, recommended articles in the middle, and a bottom navigation bar with options like Baidu (百度), Video (视频), AI , Messages (消息), and My Profile (我的). According to the plan, the next step is to tap on the My profile button.

Plan: 1. Open Baidu app. ���������������������������������� 3. Click on Cache Clear button. 4. Task completed

Observation: This is the My Profile (我的) page of the Baidu app. On this page, users have access to functionalities such as Favorites (收藏), History (历史), Bookshelf (书架), File Download (文件下 载), Orders (订单), Wallet (钱包), Cloud Drive (网盘) and Cache Clear (清理缓存). According to the task plan, the subsequent step is to touch the Cache Clear button.

Plan: 1. Open Baidu app. ���������������������������������� 3. Click on Cache Clear button. 4. Task completed

Observation: ������������������������������ ����������������������������������� Clean (放心清理) button in the middle. So, the next step is to tap the Safe Clean button. Updating �����������������������������������

Plan: 1. Open Baidu app. ���������������������������������� 3. Click on Cache Clear button. 4. Click on the Safe Clean button 5. Task completed

Observation: The current screenshot shows that the cache has been successfully ����������������������������������� to be completed.

Plan: 1. Open Baidu app. ���������������������������������� 3. Click on Cache Clear button. 4. Click on the Safe Clean button 5. Task completed

**图 9:使用知识库进行任务导航的演示案例。**

![图 9](articles/a52/images/a52-010.png)

**图 10:无知识库任务导航的演示案例。**

![图 10](articles/a52/images/a52-002.png)

## 29
