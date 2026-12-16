
[Source page 1]

MCP-Flow:帮助 LLM 代理掌握真实世界、多样化和可扩展的 MCP 工 具

王文浩3,1 *牛沛志4徐兆1陈兆宇1杜建1†杜亚欣2庞祥和2黄克端2王彦峰2严强1陈思 恒2† 1TikTok 2上海交通大学3浙江大学4伊利诺伊大学厄巴纳-香槟

抽象的

大型语言模型(LLM)越来越依赖外部工 具来执行复杂、现实的任务,但它们利用 快速扩展的模型上下文协议(MCP)生态 系统的能力仍然有限。现有的 MCP 研究涵 盖的服务器很少,依赖于昂贵的手动管理 ,并且缺乏培训支持,阻碍了实际部署的 进展。为了克服这些限制,我们引入了 M CP-Flow,这是一种自动化 Web 代理驱动 的管道,用于大规模服务器发现、数据合 成和模型训练。 MCP-Flow 从 1166 个服务 器和 11536 个工具收集和过滤数据,产生 6 8733 个高质量的指令函数调用对和 6439 个 轨迹,在规模和多样性方面远远超过了之 前的工作。大量实验证明了 MCP-Flow 在 推动卓越的 MCP 工具选择、函数调用生成 和增强的代理任务性能方面的有效性,从 而为提高 LLM 代理在现实 MCP 环境中的 熟练程度奠定了可扩展的基础。 MCP-Flow 可在 https://github.com/wwh0411/MCP-Flow 上公开获取。

## 1 简介

近年来,由于需要大型语言模型(LLM)执行 纯语言生成之外的复杂、现实的任务,使用工 具的代理的发展迅速加速(Shen,2024;Yan 等,2025)。该领域的一个关键里程碑是模型 上下文协议(MCP),该框架旨在以统一的方 式增强模型与各种外部工具的交互(Anthropic ,2024b)。与具有固定接口和有限灵活性的 传统 API 不同,MCP 提供动态的上下文感知 环境,允许 LLM 代理适应异构服务器和不断 发展的功能(Yin 等人,2025;Mo 等人,202 5)。

*Work done during Wenhao’s internship at TikTok.

MCP 的集成为使用工具的智能体带来了广 泛的机遇和紧迫的挑战,刺激了旨在评估 MC P 使用模型熟练程度的研究和基准的激增。经 验证据(Luo et al., 2025b;Liu et al., 2025)表 明,即使是最先进的(SOTA)LLM代理也很 难充分利用MCP工具,这强调需要更全面的框 架和共同努力来提高他们对现实世界MCP环境 的掌握。障碍在于现实世界 MCP 服务器的复 杂性、多样性和快速扩散与当前法学硕士利用 它们的能力有限之间的差距。

解决这一差距不仅需要改进评估,还需要培 训资源,将模型暴露给现实的 MCP 场景。然 而,目前还没有大规模、高质量的数据集来满 足这一关键要求,并且现有的 MCP 研究尚未 迈出数据构建的必要步骤。正如表 1 所总结的 ,它们表现出几个显着的局限性:(1)大多 数仅依赖于少量服务器(≤ 20)和工具,导致 覆盖范围、多样性和可扩展性有限; (2)它们 主要依赖于劳动密集型的人类数据收集,无法 跟上开源项目的快速增长和新的MCP服务器的 不断出现; (3) 现有的 MCP 框架不提供培训 支持,因此无法将基准结果转化为法学硕士的 切实改进。

为了解决数据集缺失的问题,本文旨在介绍 一种从大量 MCP 服务器自动构建高质量数据 集的方法,从而促进 LLM 代理更有效地利用 现实世界和不断扩展的 MCP 工具。也就是说 ,构建这样一个自动化训练框架并非易事,因 为仍然存在几个挑战:(1)每个 MCP 服务器 都维护自己的

a rX

iv

.A

A p

[Source page 2]

存储库和文档。如何实现大规模自动化数据采 集,同时支持动态更新? (2)数千台服务器 配置,如何保证统一生成高质量、多样化的数 据集? (3) 如何有效利用所得数据集来增强封 闭式和开放式模型的 MCP 能力,甚至支持复 杂的代理任务?

为了应对这些挑战,我们提出了 MCP-Flow ,这是一个全面的管道、数据和模型套件,可 以自动从现实世界、多样化且不断扩展的 MC P 服务器构建数据集,从而促进 LLM 代理更 有效地利用 MCP 工具。 MCP-Flow 包含两个 关键组件:服务器发现和数据合成。具体来说 ,我们首先引入一种新颖的基于网络代理的自 动收集管道。基于 Smitery 等 MCP 市场(参见 表 18)聚合了大量服务器的贡献,我们的方法 利用 Web 代理来自动发现和获取服务器。这 种实现简化了对新平台的适应,并且只需要增 量更新,从而适应现实世界服务器的不断出现 。

其次,我们提出了一个可扩展的数据合成管 道,它包括两个主要阶段:数据生成和数据过 滤。我们采用基于工具信息的几次生成方法, 因此产生指令和相应的真实工具标签。为了确 保指令的特异性和多样性,我们结合了槽填充 修订和 WizardLM 进化,分别用有效值填充每 个所需的参数槽并重写指令以增加难度并促进 推理(Xu 等人,2023)。经过基于多个标准 的严格过滤后,我们获得了包含 1,166 个服务 器和 11,536 个工具的数据集,超过了之前所有 工作的总和规模,其中 356 个服务器产生了有 效的响应和轨迹。总的来说,生成的数据集包 含 68733 个指令函数调用对和 6,439 个适合训 练的轨迹。

三种通用方法展示了 MCP-Flow 数据集如何 使 LLM 代理能够最大限度地利用 MCP 工具: (1)训练 LLM(特别是小规模模型)以显着 提高他们在现实世界中 MCP 工具的使用能力 ; (2)建立一个检索数据库,可以增强MCP 工具使用中的闭源模型; (3) 作为评估的游乐 场-

评估 MCP 服务器和工具本身,而不是仅仅关 注模型性能。 我们对来自六个 MCP 市场的数据进行了广 泛的实验,将 MCP-Flow 与 10+ 强大的法学硕 士和最新基线进行比较。这些模型在涵盖见过 和未见场景的三个测试分组上进行评估,并在 标准代理基准 GAIA 上进行进一步评估(Mial on 等人,2023)。结果表明:(1)当代SOT A模型在现实世界的MCP工具使用中仍然表现 出次优的性能,并且随着候选工具数量的增加 ,其有效性进一步恶化。 (2) 尽管尺寸要小得 多,但我们训练有素的 MCP-Flow 模型在工具 选择和函数调用格式方面始终优于 SOTA 模型 。 (3)通过从 MCP-Flow 中检索示例,GPT-4o(OpenAI,2024)等封闭式模型可以进一步 提高其 MCP 工具利用率。 (4) 通过替换初始工 具调用,MCP-Flow 甚至提高了代理在多轮、 复杂任务上的性能,同时降低了推理成本。 (5 ) 收集到的服务器对于相同的任务表现出不同 的特征和不同的质量; MCP-Flow 为未来系统 比较 MCP 服务器和工具的研究奠定了基础。 总之,我们的贡献如下:

1. 我们提出 MCP-Flow,一种网络代理驱动的 自动化管道,能够构建适应现实世界、多样化 且不断扩展的 MCP 服务器的数据集。

2. 我们发布了一个大规模、高质量的数据集, 支持训练、评估和检索增强,从而增强 MCP 使用的封闭式和开放式模型。

3. 我们提供紧凑、微调的LLM系列;大量实验 验证了 MCP-Flow 在 MCP 工具选择和格式化 以及促进代理任务方面的价值。

## 2 相关工作

## 2.1 基于API的数据集和基准

法学硕士与外部工具的集成已成为将模型功能 扩展到其固有知识之外的关键研究方向。用于 工具学习的数据是通过自动合成数据生成或依 赖真实世界的 API 来收集的。包括 APIGen(L iu 等人,2024b)和 ToolACE(Liu 等人,202 4a)在内的综合数据生成方法通过自动化框架 解决数据稀缺问题。如何-

[Source page 3]

**表 1:LLM 工具使用的代表性数据集和基准的比较。与当代 MCP 研究相比,MCP-Flow 覆盖了更多数量 的 MCP 服务器,为新上传的服务器提供了自动化管道,并支持模型训练。**

然而,它们始终面临着现实世界适用性的根本 问题,因为人工构建的交互可能无法捕获真实 的工具使用复杂性和生产环境中遇到的错误模 式。 ToolLLM(Qin 等人,2023)通过结合来 自 RapidAPI Hub 的现实世界 API,通过基于 深度优先搜索的方法引入规划算法,显着扩展 了范围。尽管基于 API 的数据集取得了显着进 展,但当前的研究仍然面临严重的局限性,因 为 REST API 通常不稳定并且缺乏标准化协议 。随着MCP的蓬勃发展,研究工作越来越关注 统一且可靠的MCP工具而不是传统的API,旨 在弥合现有数据集和实际MCP场景之间的差距 。

## 2.2 基于 MCP 的数据集和基准

随着其日益成熟和广泛采用,MCP 现在为模 型训练、评估和实际部署提供了广泛的机会( Hasan 等人,2025)。虽然 MCP 的激增和成 功激发了相当大的研究兴趣,但当前的方法仍 然遇到三个关键限制:(1)大多数研究仍然 依赖于少量手动管理的 MCP 服务器集合。例 如,MCPTool-Bench++ (Fan 等人,2025) 报告 了 4,000 台服务器,但仅在 12 台服务器上进行 了实验。同样,MCP-Zero(Fei 等人,2025) 率先使用来自 MCP 官方网站的 308 台服务器 进行 MCP 工具发现,但它仅在

**图 1:管道概览。 MCP-Flow 首先从各个市场自动 发现服务器,然后进行可扩展的数据合成(多样化 的生成 + 严格过滤)。**

![图 1](articles/a50/images/a50-001.png)

简单的基于位置的检索任务,无需用户查询或 指令跟踪上下文。 (2)当前的服务器收集很 大程度上依赖于人类的努力(Luo et al., 2025a; Mo et al., 2025)或人类策划的爬行代码(Lin e t al., 2025)。目前尚不存在自动化管道来跟上 社区中发布的 MCP 服务器数量快速增长的步 伐。 (3)尽管即使在 SOTA 模型中也暴露出 性能局限性,但当前的基准(Liu et al., 2025; L uo et al., 2025b)仅充当评估平台,未能解决训 练数据稀缺的关键挑战,该挑战从根本上限制 了 MCP 环境中法学硕士的有效性。

与之前的工作相比,我们提出了一种基于代 理的管道,它可以自动收集新更新的服务器并 构建具有真实世界、多样化和可扩展的 MCP 服务器的高质量数据集。

[Source page 4]

19.5%

2246

9.3%

1068

13.6%

1572

9.3%

1069

7.2%

832

40.2%

4634

115

23.4% 273

11.4% 133

9.9% 115 9.6% 112

8.6% 100

35.7% 416

17

Servers: 1,166

Tools: 11,536

Smithery MCP.so

Glama PulseMCP PipeDream

MCPHub Manual MCPHub Manual

60

40

20

0

20

40

60

80

D

im

io n

2

Instruction Embeddings (TSNE)

Smithery Glama MCP.so PulseMCP MCPHub PipeDream

MCP.so

PulseMCP

MCPHub

Pi peDream

Marketplace

Web Search & Data

Browser Automation

Map & Weather

Finance

File System

Communication

Developer Tools

Database

Art & Entertainment

Miscellaneous

20

40

60

80

(a) Server & Tool Distributions (b) Instruction Diversity (c) Category Distributions

**图 2:数据集统计。 (a) MCP-Flow 包含来自六个不同市场的 MCP 服务器和工具的大规模集合。 (b) 指令 嵌入的 T-SNE 可视化(每个市场 1,000 个随机样本)显示了数据集的多样性。 (c) 每个 MCP 服务器被分 为十个类别之一,其分布反映了市场之间的异质性。**

![图 2](articles/a50/images/a50-010.png)

## 3 MCP 流

在本节中,我们介绍 MCP-Flow 的自动化数据 构建管道,该管道从基于 Web 代理的服务器 和工具收集(第 3.1 节)开始,然后是可扩展 的数据合成,包括两个阶段:数据生成(第 3. 2 节)和数据过滤(第 3.3 节)。我们还在表 7 中提供了样本计数的统计分析;图2中的数据 分布和多样性;以及一个代表性示例,说明了 图 3 中构建的数据集的所有组件。

## 3.1 自动化MCP服务器和工具集合

在第一阶段,我们从不同的来源和端点收集大 量 MCP 服务器。我们收集的规模超过了之前 所有 MCP 相关研究的总和。

Web 代理自动服务器爬行。为了适应 MCP 服 务器的快速增长,我们提出了一个主要由网络 代理驱动的自动收集管道。具体来说,我们采 用 Playwright(一种与 MCP 兼容的网络代理) 来系统地导航广泛使用的 MCP 市场和网站。 此实现确保及时适应修改和新添加的服务器。 该过程如图 10 所示,效率分析见 B.6 节。

在人工定义的工作流程中,代理自动导航到 目标服务器的专用页面,并通过页面快照检索 其配置文件(JSON 格式)。我们的管道支持 各种平台,Smithery、Glama、MCP.so、MCP Hub、PipeDream 和 PulseMCP (DeepNLP)。原 则上,这种基于代理的方法是适用的

任何结构良好、人工修改最少的网站。与传统 的网络爬虫不同,传统的网络爬虫通常需要针 对每个网站的 HTML 结构定制详细的解析逻 辑,我们的方法使用高级指令进行操作,避免 了低级代码依赖。这种设计不仅提供跨平台通 用性,而且还简化了对未来市场的适应并提高 了灵活性。重要的是,在我们大规模的爬取和 预处理之后,研究人员只需要对新发布的服务 器增量执行管道,而不是重新启动整个过程。 这种设计极大地减少了时间和计算成本。

服务器重复数据删除。一些流行的服务器出现 在多个网站上(例如,所有受支持的端点上的 context7)。因此,即使服务器以不同的名称 、接口和配置列出,也有必要执行重复数据删 除。在深入研究服务器间差异后,我们得出的 结论是,区分服务器的最可靠标准不是它们的 名称或提供商,而是工具描述。如果两个服务 器共享相同的工具描述列表,我们将它们视为 同一实体。

本地部署和工具收集。使用收集到的配置,我 们通过 MCP 客户端在本地部署服务器。对于 基于标准输入/输出 (stdio) 的服务器,部署是 通过 npm 和 uvx 处理的,而使用服务器发送事 件 (SSE) 的服务器则通过其 URL 连接。客户 端实现建立在流行的存储库 dolphin-mcp 之上 。对于每个成功部署的服务器,我们提取其工 具信息,

[Source page 5]

## Evolved Instruction

Craft a singular visual depiction illustrating a serene rural landscape defined by untouched emerald-green meadows, a vibrant cerulean sky, and a picturesque, weathered timber-built cottage, ensuring the inclusion of subtle wildlife elements such as birds or deer seamlessly integrated into the scene.

## Tool Information

Name: GenerateImageUrl Description: Generate an image URL from a text prompt. Schema: Prompt (Str, Required)

## Tool Response

Content: https://image.pollinations.ai/ prompt/A%20serene%20rural %20landscape... Server Config

Name: mcpollinations Comand: npx Args: ["-y", "@smithery/cli@latest", "run", "@pinkpixel-dev/mcpollinations", "--key", "Smithery_Key", "--profile", "Smithery_Profile"]

## Revised Instruction

Produce a unique image portraying a serene countryside scene with pristine green fields, a clear blue sky, and a small wooden cottage, by providing this text prompt.

## Function Call

Name: GenerateImageUrl Arguments: Prompt="Craft a singular visual depiction..."

## Initial Instruction

Produce a unique image portraying a serene countryside scene by providing a concise text prompt.

## Server Information

Name: MCPollinations Multimodal Server Description: Generate images, text, and audio from prompts effortlessly. Leverage the Pollinations APIs to enhance your AI assistants with multimodal capabilities...

## Final Response

Content: Here is the visual depiction of a serene rural landscape you requested: ![Serene Rural Landscape] (https://image.pollinations.ai/ prompt/A%20serene%20rural%...

This image captures the essence of untouched meadows, a beautiful sky, and a charming cottage with wildlife elements included.

## Trajectory

Trajectory = 1. Evolved Instruction (after filtration) + 2. Function Call + 3. Tool Response + ... 4. Final Response

**图 3:使用 Smithery 的 MCPollinations Multimodal Server 的数据示例。第一列的收集如第 3.1 节所述,其 余数据如第 3.2 节所述。服务器返回一个链接到上面显示的图像的 URL。请注意,所有 1,166 个服务器 都有相应的工具信息和生成的函数调用,但并非所有服务器都会产生有效的工具响应。**

![图 3](articles/a50/images/a50-011.png)

包括工具名称、描述和参数(输入模式)。某 些服务器需要 API 密钥或专有软件,因此由于 其敏感性和部署限制而被排除在外。尽管如此 ,我们强调对此类个性化服务器的研究是未来 工作的一个有趣方向,如附录 A 中所述。

## 3.2 大规模数据综合

## 在第二阶段,我们通过真实函数调用生成不同 的指令,并收集工具响应以形成轨迹。附录 D 和 E.1 中提供了详细信息和提示。

少镜头一代。为了构建具有固有真实标签的数 据集,我们从工具的角度开始生成。我们的重 点是多样性;因此,对于每个工具,模型都会 根据人类策划的示例生成五个不同的指令,所 有这些指令都需要使用目标工具。

槽填充修订版。接下来,为了增强指令细节并 确保指定所有工具所需的输入参数,我们采用 槽填充过程。该工具所需的每个参数都被视为 一个槽。如果原始查询中未提供槽,则会自动 生成有效值。然后修改查询以包含这些新参数 以提高流畅性。槽填充后,某些指令可能仍包 含占位符。然后,我们应用专门的正则表达式 规则(§D.3)来检测此类字符串,并将其替换 为从本地系统中预先收集的候选字符串。

WizardLM 进化。为了进一步提高指令复杂性 和多样性,我们采用了Xu等人提出的进化方法 。 (2023)。该过程为每个查询随机选择一个 演化方向,例如具体化或推理。我们将进化深 度设置为2以平衡发电成本和输出质量。经过 演化,我们获得了大规模的具有高度多样性和 复杂性的工具专用指令集。然后按照第 3.3 节 所述过滤指令。

函数调用生成。给定真实值工具、其输入模式 和相应的指令,我们提示 GPT-4o 生成形式化 的函数调用。对于 GPT-4o 等强大模型来说, 这一代非常简单,因为它不涉及干扰因素。通 过 3.3 节中的额外过滤,可以基本上确保生成 的函数调用的正确性。

工具响应集合。基于函数调用,我们通过本地 客户端与 MCP 服务器通信来收集工具响应。 然后,助理模型总结这些结果并生成最终响应 。通过整合所有组件,我们获得完整的轨迹。

## 3.3 严格的数据过滤

嵌入相似性过滤。我们结合使用基于规则和基 于法学硕士的测量来过滤指令。特别是,一些 原始指令与工具描述过于相似,这是不希望的 ,因为这样的查询使得工具选择变得微不足道 。为了解决这个问题,

[Source page 6]

Category Backbone Model Seen Test Unseen Tool Unseen Server Tool Param AST Tool Param AST Tool Param AST

## Large Models (> 10B) through Azure API

Closed-Ended

GPT-4o 88.6 68.2 58.8 85.0 71.4 62.0 81.4 55.6 50.8 GPT-4.1 77.6 61.4 52.2 71.8 62.8 54.8 70.8 51.4 45.4 Claude-4-Sonnet 85.8 68.6 56.6 83.0 74.4 63.6 72.6 56.0 48.4 Gemini-2.5-Pro 54.2 42.8 36.8 55.4 50.6 42.4 49.6 38.0 32.2

Open-Ended DeepSeek-V3 84.2 67.2 58.8 82.0 70.8 59.8 77.6 55.6 48.8 Kimi-K2 85.6 68.0 55.0 82.4 73.0 60.2 74.4 53.0 47.4

## Small Models (≤10B) through Local Deployment

General Model with Reasoning

Qwen3-0.6B 59.2 44.6 35.4 62.6 46.6 34.0 59.2 45.6 38.2 Qwen3-4B 79.6 66.2 57.8 81.8 75.4 65.4 74.8 55.2 46.8 Qwen3-8B 83.6 69.6 59.6 86.0 76.4 65.6 76.4 57.2 48.2 Llama3.1-8B 75.8 55.0 32.4 74.0 53.6 33.8 74.8 55.8 33.2

Tool-Specialized Groq-8B-Tool-Use 39.4 22.8 20.6 45.6 26.2 23.6 42.6 22.8 15.8 ToolACE-8B 89.4 49.8 45.6 83.4 49.0 44.4 88.4 51.8 46.0

MCPToolBench++ Qwen3-0.6B 76.4 57.0 47.4 80.2 57.2 47.0 70.0 46.4 35.8 Qwen3-4B 91.4 77.2 62.2 91.6 76.0 63.0 80.4 57.2 47.6

MCP-Flow-(Ours)

Qwen3-0.6B 96.8 87.2 75.4 98.2 86.8 75.2 98.4 70.6 58.0 Qwen3-4B 99.2 91.8 81.2 98.6 91.4 78.2 98.4 72.2 59.8 Llama3.1-8B 98.6 91.0 81.6 99.0 91.2 77.6 99.4 77.0 65.2

**表 2:使用 10 种工具对不同模型的 MCP 工具选择和格式化功能进行比较。 MCP-Flow 模型实现了最佳 性能,尤其是较小的模型尺寸,而 SOTA LLM(例如 Claude-4-Sonnet)即使在这种简单的设置下也表现 出次优性能。**

## 我们计算指令-描述嵌入相似度。我们根据经 验设置阈值 0.8,并丢弃超过该值的指令。 B.2 节提供了嵌入细节。

工具调用过滤。我们通过指示 GPT-4o 和 Deep Seek-V3 (DeepSeek-AI, 2024) 从标记工具和两 个随机采样的候选工具中选择正确的工具,进 一步确保真实工具标签的可靠性。在此简化设 置下,两个模型均无法识别预期工具的指令将 被丢弃。指令删除可忽略不计,确认了工具注 释的可靠性。

质量分数过滤。为了评估指令和函数调用的质 量,我们采用了 DeepSeek-V3,这是一种与我 们用于生成的 GPT-4o 不同的 SOTA 推理模型 。正如 LiveMCPBench 之前所指出的,DeepSe ek-V3 与人类注释者取得了很强的一致性,因 此可以作为一个很好的判断模型。我们丢弃质 量分数低于 6/10 阈值的指令和函数调用。附 录 E.1 中提供了评估提示。

## 4 次实验 (More in Appendix B)

## 在本节中,我们在工具选择方面评估 MCP-Flo w 套件中的微调模型

Model Tool Param AST

GPT-4o 72.3 66.9 53.8 Claude-4-Sonnet 68.3 63.3 51.6 Qwen3-4B 61.7 59.8 49.0 Llama3.1-8B 39.8 37.7 23.5 Groq-8B-Tool-Use 2.9 1.4 1.3 ToolACE-8B 60.9 51.9 35.9 MCP-Flow-Qwen-0.6B 64.7 63.4 51.6 MCP-Flow-Qwen-4B 81.7 82.1 67.0

**表 3:MCP 利用率与比表 2 更大的工具集(即 100 个工具)的比较。我们报告了三个测试分组的平均 性能。**

化和格式化功能(第 4.1 节)。我们进一步评 估了 MCP-Flow 在增强函数调用生成(第 4.2 节)和复杂代理任务(第 4.3 节)的不可训练 模型方面的有效性。消融研究见 4.4 节。补充 实验,包括服务器评估,附在附录 B 中。

模型和基线。为了证明我们的数据集的实用性 ,我们比较了各种 SOTA 模型和最新的 MCP 数据集。该模型套件包括封闭式模型(包括 G PT-4o、Claude-4-Sonnet)、开放式推理模型( 如 Qwen3-8B(Team,2025)、Llama3.1-8B( Meta,2024))以及工具专用模型(如 ToolA CE-8B(Liu 等人,2024a))。我们还比较

[Source page 7]

**图 4:比较使用和不使用 MCP-Flow 检索增强样本 的 API 模型性能。**

![图 4](articles/a50/images/a50-012.png)

通过在我们的数据集和其他数据集(例如 MC PToolBench++ (Fan 等人,2025))上微调模型 来调整数据集。 数据分割。为了确保公平比较并避免数据污染 ,我们将数据集分为四个部分。对于每个市场 ,我们以 12:1 的比例随机分割服务器,将保 留的部分指定为看不见的服务器子集。在剩余 的(已见过的)服务器中,我们以 11:1 的比 例拆分工具,将保留的部分指定为未见过的工 具子集。剩余样本按 10:1 的比例分为训练集 和可见测试子集。此过程产生 6 个市场 × 4 个 分割 = 24 个子集。

训练配置。我们基于 LLaMA-Factory (Zheng et al., 2024) 的实现,采用 LoRA 微调 (Hu et al., 2 022)。在大多数实验中,我们将训练工具大小 设置为 10,并从看到的工具池中随机采样候选 工具,以形成每个指令函数调用对的训练集。 如果没有另外提及,我们会在训练一个时期后 测试模型,以防止过度拟合。附录 C.1 中提供 了关键参数和环境详细信息。

评估指标。继之前的工作之后,我们报告了基 于规则的指标和法学硕士作为法官的指标。具 体来说,为了评估模型使用工具生成函数调用 的能力,我们计算工具准确性(表示为Tool) (Fei et al., 2025;Yuan et al., 2024),它衡量 模型的工具选择能力;以及参数准确性(表示 为 Param)(Han et al., 2025);和抽象语法树 (AST)(Patil et al., 2025),它严格测量生成 的函数调用格式。另外,我们采用GPT-4o作为 判断模型

Backbone Method SR (Gain) WS (Gain)

Qwen3 -4B Base 10.68 1.88 MCP-Flow 21.36 (+100%) 2.01 (–7%)

GPT-4o Base 29.13 3.07 MCP-Flow 33.98 (+17%) 1.92 (+32%)

Claude-4 -Sonnet Base 55.34 6.01 MCP-Flow 57.28 (+4%) 5.29 (+12%)

**表 4:GAIA 的评估结果。加权步长(WS)是使用 测试模型和 Qwen3-4B 的代币价格作为权重来计算 的。使用 MCP-Flow 生成初始函数调用可以在具有 不同功能的模型之间产生一致的改进,并有助于降 低总体成本。**

计算第 4.3 节中实验的任务成功率 (SR)。我们 还报告效率指标,量化代理完成所请求任务所 需的平均步骤数。附录 C.2 提供了评估详细信 息。

## 4.1 培养小型法学硕士

工具选择和格式设置。 MCP-Flow 的第一个用 途是训练小型模型,以掌握真实 MCP 服务器 上的工具选择和格式化功能。任务是,给定用 户查询或指令以及候选 MCP 工具列表,模型 直接生成既遵循 MCP 协议又正确处理用户请 求的函数调用。我们对三个不同大小的骨干模 型(即 Qwen3-0.6B、Qwen3-4B 和 Llama3.1-8 B)进行了微调,以适应不同的性能效率权衡 。模型在所有训练子集上进行了微调。

SOTA 法学硕士的不良表现。如表 2 和表 3 所 示,当前的 SOTA LLM 包括 Claude-4-Sonnet (Anthropic,2024a)和 GPT-4o(OpenAI,20 24)在现实世界的 MCP 工具上的 AST 准确率 仍然低于 60%。当候选工具尺寸非常大(即 1 00)时,结果会更差,Groq-8B-Tool-Use 只能 达到 3% 的精度。

MCP-Flow 的卓越性能和更小的模型尺寸。相 比之下,MCP-Flow 在不同的 MCP 市场上实 现了最佳的工具选择和格式化准确性。即使使 用非常小的模型进行调整,输出也可以匹配或 优于更大的竞争对手,如 Claude-4 和 DeepSee k-V3。其他 MCP 数据集(MCPToolBench++ )虽然具有可比的数据质量,但规模和覆盖范 围有限,因此改进非常有限。

[Source page 8]

Seen Test

Unseen Tool

Unseen Server Seen Test

Unseen Tool

Unseen Server

Seen Test

Unseen Tool

Unseen Server SeenTest

Unseen Tool

Unseen Server

Glama MCP.so

PulseNLP MCPHub

Claude-4-Sonnet Groq-8B-Tool-Use GPT-4o ToolACE-8B MCP-Flow (0.6B) MCP-Flow (4B) 10 20 30 40 Test

10

20

30

40

T ra

in

T: 98.6 P: 90.2 A: 79.6

T: 97.0 P: 89.0 A: 77.2

T: 96.2 P: 88.2 A: 78.2

T: 92.6 P: 83.8 A: 72.6

T: 98.8 P: 90.0 A: 79.0

T: 96.6 P: 89.4 A: 78.4

T: 97.2 P: 89.4 A: 78.0

T: 95.0 P: 86.8 A: 74.8

T: 99.2 P: 90.8 A: 77.2

T: 97.2 P: 88.6 A: 76.2

T: 97.8 P: 89.4 A: 77.6

T: 95.0 P: 87.0 A: 75.2

T: 99.2 P: 91.6 A: 79.4

T: 96.8 P: 88.6 A: 77.4

T: 97.0 P: 88.0 A: 77.0

T: 95.8 P: 87.6 A: 77.2

Ablation on Tool Size

60

65

70

75

80

85

90

95

100

o n

Sm

) MCP-Flow

MCP-Flow

MCP-Flow

MCPToolBench++

MCPToolBench++

GPT-4o

GPT-4o

GPT-4o

Performance with Data Size Scaling

MCPToolBench++

Tool Para AST

(a) AST across Marketplaces (b) Tool Size Ablation (c) Scaling Law on Qwen3-4B

**图 5:消融结果。 (a) 四个平台在三个测试分支上的模型比较。 MCP-Flow 模型明显优于以前的 SOTA 模 型。 (b) (x, y) 模型使用工具尺寸 y 进行训练并使用工具尺寸 x 进行测试。颜色深浅代表 Tool 度量,而框 的宽度和高度分别代表 Param 和 AST。 (c) MCP-Flow 比 MCPToolBench++ 转换后的训练版本具有更大的 规模,并为工具使用训练提供更好的实用性。**

![图 5](articles/a50/images/a50-013.png)

域外泛化。 (1) 由于 MCP 服务器之间的内在 差异,unseen- server 子集更难,因为几乎所有 模型在从 seen-test 切换到 unseen-server 时都会 表现出性能下降。相反,unseen-tool 子集与 seen-test 共享服务器,从而获得相似的性能。 (2)经过微调的MCP-Flow模型在unseen-tool 和unseen-server上表现出良好的泛化能力,并 在骨干模型上取得了显着的改进。 (3) 在传统 API 上训练的工具专用模型在现实世界的 MCP 评估中仍然存在不足。特别是,Groq-8B-Tool-Use 经常预测 “I can’t help”,这很大程度上削 弱了它的性能。

## 4.2 检索增强大型法学硕士

对于无法直接微调的大型封闭式模型,我们构 建的数据集通过免训练蒸馏仍然证明非常有用 ,可用作检索数据库。

检索增强函数调用。与传统的检索增强生成( RAG)范例类似,在收到用户指令后,我们首 先从数据库中检索 5 个语义最相似的数据样本 的 top-k ( 集,并将它们附加到系统提示符中 ,从而增强模型生成准确函数调用的能力。训 练指令数据库是使用 Sentence-Transformers 生 成的嵌入构建的(详细信息参见附录 C.2)。 检索是通过 Faiss-GPU 实现的,采用余弦相似 度作为排名指标。

如图附录中的图 4 和图 7 所示:(1) 合并检 索到的函数调用示例可以持续提高模型性能, 这强调了我们数据集的持续价值。 (2) 我们观 察到 Claude-4-Sonnet 比 GPT-4o 表现出更大的 增益,可能反映了其更强的推理能力; (3) 尽 管包含了召回样本,这些大型模型相对于 MC P-Flow 仍然表现不佳,特别是在 unseen-server 测试集上。这一发现证实了微调的小规模模型 对于 MCP 函数调用生成的有用性。

## 4.3 增强 LLM 代理在代理任务上的能力

盖亚基准。 GAIA(Mialon 等人,2023)是一 个具有挑战性的代理基准,需要多步骤的网络 搜索和正确使用外部工具才能成功完成每个测 试用例。我们通过生成代理的初始函数调用, 然后允许代理基于此起点继续进行,来演示 M CP-Flow 的第三个用例。详细信息将在 C.3 节 中讨论。

从表 4 中我们得出结论:(1)增强的工具 调用倾向:在我们的实验中,我们观察到虽然 GAIA 任务非常具有挑战性,但 Qwen3 和 GP T-4o 等模型通常抵制调用外部工具,而是尝试 仅根据其内部知识生成答案。然而,这种内部 知识可能已经过时或不完整,从而引入幻觉。 相比之下,使用我们的模型生成初始函数调用 有助于减轻对工具使用的阻力并指导代理

[Source page 9]

走上更有效的工具交互之路。 (2) 减少对不可 用服务器的干扰:利用我们预先构建的数据库 ,我们可以过滤掉不可用的服务器,从而最大 限度地减少浪费的尝试并减少任务失败。 (3) 这些因素解释了用 MCP-Flow 替换昂贵的封闭 式模型或较弱的开源模型时观察到的性能改进 和成本降低。

## 4.4 消融研究

在本节中,我们进行进一步的消融实验,以探 索工具使用培训的重要方面。实验设置遵循第 4.1 节,更多结果显示在附录 B.4 中。

跨市场比较。如图 5.a 所示:(1)在所有平台 上,MCP-Flows 始终优于所有基线模型,这与 表 2 中报告的结果一致。(2)MCPHub 和 Gla ma 数据集比 Smithery 数据集更具挑战性,可 能是因为包含了不太知名的服务器。由于法学 硕士接触互联网的机会有限,此类工具更难以 预测。 (3) 尽管各个市场之间存在微小差异, 但这些差异不足以构成严重的数据异质性。这 可以归因于以下事实:所有市场都聚合了大规 模且多样化的 MCP 服务器,从而产生了广泛 可比的数据分布(也反映在图 2.b 和图 6 中所 示的分散嵌入中)。

候选工具尺寸的消融。我们进行实验来研究工 具大小(即候选工具的数量)对模型训练和测 试的影响。评估是在 seen-test 分割上进行的。 如图 5.b 所示:(1)使用更多候选工具的测试 集上模型性能会下降,这与预期一致,因为更 多的工具会增加任务难度并可能引入干扰。 ( 2)使用更大尺寸的工具训练的模型更加稳健 ,并且在使用更多候选工具进行评估时表现更 好。

尺度法则分析。图 5.c 生动地说明了模型性能 随着数据大小的扩展而提高。在这三个指标中 ,Tool 准确率很快达到了稳定水平,接近 100 %,而 AST 指标仍然显示出进一步改进的潜力 。与MCP-ToolBench++相比,我们构建的数据 集不仅

Metric Seen Test Unseen Tool Unseen Server

Correctness (↑) 99.00 96.00 97.25 Correlation (↓) 2.00 2.50 2.00

**表 5:人工注释结果 (%)。**

提供更好的实用性,因为模型改进得更快,但 也包含更大的规模。这两个优势共同使 MCP-Flow 成为目前训练法学硕士掌握实际 MCP 工 具的最有效的数据集。

## 4.5 噪声分析

为了评估标签质量和任务有效性,我们对 300 个随机采样的实例(每个测试分组 100 个)进 行了人工注释研究,每个样本由两名注释者独 立审查。我们评估了两个指标:Correctness ( 真实工具是否是 10 个候选工具中的最佳选择) 和 Correlation 误差(工具的使用是否确实是该 任务所必需的)。如表 5 所示,结果平均正确 性超过 96%,噪声最小 (≤2.5%),证实我们的 数据构建和过滤管道有效地确保了高质量、可 靠的基准。

## 5 结论

在这项工作中,我们介绍了 MCP-Flow,这是 一个自动化管道、数据集和模型套件,旨在增 强 LLM 代理对现实世界和快速发展的 MCP 服 务器和工具的利用。 MCP-Flow 自动化来自各 种 MCP 市场的 Web 代理驱动的服务器发现和 可扩展的数据合成,生成包含 60k+ 样本、涵 盖 1,166 个服务器和 11,536 个工具的高质量数 据集。我们进一步开发紧凑的微调模型和检索 增强框架,显着增强 LLM 在 MCP 工具选择、 函数调用格式化和多轮代理任务方面的能力。 标准基准上的大量实验表明,MCP-Flow 始终 优于 SOTA 模型和最新数据集,以较低的推理 成本提供卓越的有效性。除了模型训练和代理 增强之外,MCP-Flow 还为 MCP 服务器和工 具的多维度评估奠定了基础,揭示了它们的异 构性和质量变化。

我们相信 MCP-Flow 为当前 LLM 代理人推 进现实世界的 MCP 工具功能奠定了坚实的基 础,并为未来的研究开辟了有希望的途径。

[Source page 10]

## 局限性

尽管 MCP-Flow 提供了大规模、高质量的数据 集,其中包含广泛的现实世界 MCP 服务器, 但与现实世界服务器提供商相关的固有不确定 性和可变性给数据集的长期可靠性带来了不小 的挑战。具体来说,某些服务器可能由于连接 或配置问题而无法产生有效响应,而其他服务 器可能会随着时间的推移而出现功能退化或被 弃用。这一限制代表了对 MCP-Flow 可持续性 的基本担忧,并构成了影响所有 MCP 相关和 现实世界工具调用研究的普遍挑战。

除了可靠性问题之外,合成任务与现实世界 用户行为的混乱、不可预测性之间仍然存在固 有的差距,这是任何合成数据生成管道都不可 避免的限制。此外,MCP-Flow 目前优先考虑 单轮工具调用数据,这可能无法完全反映多轮 代理工作流程的需求,多轮代理工作流程需要 迭代推理和上下文感知决策而不是扩展交互。

## 道德声明

伦理。这项研究的重点是构建一个大规模的高 质量数据集,以促进 LLM 代理利用现实世界 中多样化且持续扩展的 MCP 服务器和工具。 这些数据是从官方市场和网站获得的,使用法 学硕士或先前发布的数据集的重新处理版本进 行合成,并正确引用了所有来源和基准。这项 工作中没有发现任何歧视、偏见或公平问题。 所有收集到的信息都以 JSON 格式存储在本地 ,这样未来的研究就可以在不连接第三方服务 器的情况下进行,从而避免引入外部威胁或安 全风险。此外,我们的模型仅生成函数调用, 预计不会产生潜在有害的内容。

再现性。为了确保可重复性,我们在第 4 节和 附录 C 中提供了所有实验设置和详细信息。数 据集构建过程及其统计数据在第 3 节和附录 D 和 E.1 中描述。数据集的示例如图 3 以及表 19 和 20 所示。我们发布了

## 所有数据、源代码和模型检查点位于 https://git hub.com/wwh0411/MCP-Flow。

## 参考

人为的。 2024a。介绍克劳德 4。 https://www. anthr opic.com/news/claude-4。访问时间:2025 年 7 月。

人为的。 2024b。介绍模型上下文协议。在线的。 访问时间:2025 年 9 月 19 日。

DeepSeek-AI。 2024.Deepseek-v3 技术报告。 Preprint,arXiv:2412.19437。

杜亚欣、张元硕、杨希源、周一凡、王成、邹公仪 、庞祥和、王文浩、陈梦兰、唐硕、李志宇、熊飞 宇和陈思恒。 2025.Infomosaic-bench:评估工具增 强代理中的多源信息搜索。 Preprint,arXiv:2510. 02271。

Shiqing Fan、Xichen Ding、Liang Zhang 和 Linjian Mo。2025。MCPToolBench++:大规模 AI 代理模 型上下文协议 MCP 工具使用基准。 Preprint,arXi v:2508.07575。

项飞、郑夏武、郝峰。 2025. MCP- Zero:从头开 始为 LLM 代理构建主动工具链。 Preprint,arXiv :2506.01056。

高宣奇、谢思怡、翟娟、马世清、沉超。 2025.MC P-RADAR:评估大型语言模型中工具使用能力的 多维基准。 Preprint,arXiv:2505.16700。

韩寒,朱同,张翔,吴孟松,熊浩,陈文亮。 202 5. NesTools:用于评估大型语言模型嵌套工具学习 能力的数据集。 Preprint,arXiv:2410.11805。

Mohammed Mehedi Hasan、Hao Li、Emad Fallahzad eh、Gopi Krishnan Rajbahadur、Bram Adams 和 Ah med E. Hassan。 2025. 模型上下文协议 (mcp) 概览 :研究 mcp 服务器的安全性和可维护性。 Preprint ,arXiv:2506.13538。

Edward J Hu、Yelong Shen、Phillip Wallis、Zeyuan Allen-Zhu、Yuanzhi Li、Shean Wang、Lu Wang 和 Weizhu Chen。 2022. LoRA:大型语言模型的低秩 适应。在International Conference on Learning Representations中。

Woosuk Kwon、Zhuohan Li、Siyuan Zhuang、Ying Shen、Lianmin Cheng、Codyhao Yu、Joseph E. Gon zalez、Hao Zhu 和 Ion Stoica。 2023.使用 pagedatte ntion 的大型语言模型的高效内存管理。在 Proceedings of the ACM SIGOPS 29th Symposium on Operating Systems Principles中。

[Source page 11]

李晓西、金家杰、董冠廷、钱宏进、朱玉涛、吴永 康、文继荣和窦志成。 2025. Webthinker:为大型 推理模型提供深入的研究能力。 CoRR,abs/2504.2 1776。

连树全,刘俊成,陈亚哲,陈玉红,李慧。 2026. Swe-agile:用于有效管理动态推理上下文的软件代 理框架。 Preprint,arXiv:2604.11716。

林志伟、阮伯南、刘家豪、赵伟博。 2025. 用于模 型上下文协议生态系统和安全分析的大规模可进化 数据集。 arXiv preprint arXiv:2506.23474。

刘伟文、黄旭、曾兴山、郝新龙、于帅、李德勋、 王帅、甘伟南、刘正英、于元庆、王泽中、王玉贤 、吴宁、侯玉太、王斌、吴楚涵、王新智、刘勇、 王亚生等 8 人。 2024a。 ToolACE:赢得LLM函数 调用的积分。 Preprint,arXiv:2409.00920。

刘志伟、邱杰琳、王世宇、张建国、刘祖新、Rosh an Ram、陈浩林、姚伟然、王欢、Shelby Heinecke 、Silvio Savarese 和 Caiming Xiong。 2025. MCPEv al:针对 AI 代理模型的基于 MCP 的自动深度评估 。 Preprint,arXiv:2507.12806。

Zuxin Liu、Thai Hoang、Jianguo Zhang、Ming Zhu 、Tian Lan、Shirley Kokane、Juntao Tan、Weiran Yao、Zhiwei Liu、Yihao Feng、Rithesh Murthy、Li ang-wei Yang、Silvio Savarese、Juan Carlos Niebles 、Huan Wang、Shelby Heinecke 和 Caiming Xiong 。 2024b。 APIGen:用于生成可验证和多样化函 数调用数据集的自动化管道。 Preprint,arXiv:24 06.18518。

罗志玲、史晓蓉、林轩瑞、高金阳。 2025a。 mcp 服务器评估报告。 arXiv preprint arXiv:2504.11094 。

Ziyang Luo、Zhiqi Shen、Wenzhuo Yang、Zirui Zha o、Prathyusha Jwalapuram、Amrita Saha、Doyen Sa hoo、Silvio Savarese、Caiming Xiong 和 Junnan Li 。 2025b。 MCP-Universe:使用真实世界模型上下 文协议服务器对大型语言模型进行基准测试。 Preprint,arXiv:2508.14704。

利兰·麦金尼斯、约翰·希利和詹姆斯·梅尔维尔。 20 18.Umap:用于降维的均匀流形逼近和投影。 arXiv preprint arXiv:1802.03426。

人工智能元。 2024 年。推出 Meta llama 3:迄今为 止最强大的公开可用的 llm。 Meta AI,2(5):6。

格雷瓜尔·米隆、克莱门汀·傅里叶、克雷格·斯威夫 特、托马斯·沃尔夫、扬·勒昆和托马斯·夏洛姆。 20 23. Gaia:通用人工智能助手的基准。 Preprint,ar Xiv:2311.12983。

莫国照、钟文亮、陈家伟、陈宣囊、路耀杰、林宏 宇、何本、韩先培、孙乐。 2025.LiveMCPBench: 代理可以驾驭 MCP 工具的海洋吗? Preprint,arXi v:2508.01780。开放人工智能。 2024.Gpt-4o 系统 卡。 Preprint,arXiv:2410.21276。 Shishir G. Patil 、Huanzhi Mao、Fanjia Yan、Charlie Cheng-Jie Ji、 Vishnu Suresh、Ion Stoica 和 Joseph E. Gonzalez。 2 025.伯克利函数调用排行榜(BFCL):从工具使 用到大型语言模型的代理评估。在 Forty-Second International Conference on Machine Learning中。卡尔·皮尔逊. 1901.在最接近空间点系 统的直线和平面上。 Philosophical Magazine,2(1 1):559–572。秦雨佳、梁世豪、叶一宁、朱昆仑 、颜兰、陆雅熙、林彦凯、丛欣、唐相如、钱比尔 、赵思涵、洪劳伦、田润初、谢若冰、周杰、马克 ·格斯坦、李大海、刘志远和孙茂松。 2023. ToolLL M:促进大型语言模型掌握 16000+ 现实世界 API 。 Preprint,arXiv:2307.16789。 Jie Ren、Samya m Rajbhandari、Reza Yazdani Aminabadi、Olatunji Ruwase、Shuangyan Yang、Minjia Zhang、Dong Li 和 Yuxiong He。 2021 年。{零卸载}:大众化{十亿 规模}模型训练。在 2021 USENIX Annual Technical Conference (USENIX ATC 21),第 551-564 页。沉永亮、宋凯 涛、谭旭、张文琪、任侃、袁思宇、卢伟明、李东 升和庄跃亭。 2024.TaskBench:任务自动化大型语 言模型的基准测试。 Advances in Neural Information Processing Systems, 37:4540-4574。沉卓成. 2024.法学硕士与工具:一 项调查。 Preprint,arXiv:2409.18807。宋浩、沉 一鸣、罗文轩、郭磊鑫、陈婷、王嘉水、李贝贝、 张晓松和陈嘉驰。 2025.超越协议:揭示模型上下 文协议生态系统中的攻击向量。 Preprint,arXiv: 2506.02040。奎文队。 2025.Qwen3技术报告。 Preprint,arXiv:2505.09388。劳伦斯·范德马滕和 杰弗里·辛顿。 2008。使用 t-sne 可视化数据。 Journal of Machine Learning Research,9:2579-26 05。王文浩、梁晓宇、叶锐、柴静宜、陈思恒、王 艳峰。 2024. KnowledgeSG:通过服务器知识蒸馏 生成保护隐私的合成文本。 Proceed-ings of the 2024 Conference on Empirical Methods in Natural Language Processing,第 7677-7695 页, 美国佛罗里达州迈阿密。计算语言学协会。

[Source page 12]

王文浩、于子杰、叶锐、张建清、刘广义、刘亮、 陈思恒和王艳峰。 2025a。 FedMABench:在分散 的异构用户数据上对移动 GUI 代理进行基准测试 。 Proceedings of the 2025 Conference on Empiri-cal Methods in Natural Language Processing,第 263 87-26408 页,中国苏州。计算语言学协会。

王文浩、袁梦莹、于子杰、刘广义、叶锐、金田、 陈思恒、王艳峰。 2025b。 Mobilea3gent:使用来 自不同用户的去中心化自源数据来训练移动 GUI 代理。 Preprint,arXiv:2502.02982。

吴嘉龙、李百轩、方润南、尹文标、张立文、陶正 伟、张定初、奚泽坤、付刚、蒋勇、谢鹏军、黄飞 和周静仁。 2025.Webdancer:迈向自主信息寻求机 构。 Preprint,arXiv:2505.22648。

吴孟松,朱同,韩寒,谭传源,张翔,陈文亮。 2 024. Seal- Tools:用于代理调优和详细基准的自指 导工具学习数据集。 Preprint,arXiv:2405.08355 。

徐灿、孙庆丰、郑凯、耿秀波、赵璞、冯家占、陶 重阳、林庆伟和蒋大新。 2023.WizardLM:使大型 预训练语言模型能够遵循复杂的指令。在 The Twelfth International Conference on Learning Representations中。

严云鹤、王世和、杜家军、杨业轩、单宇轩、邱启 辰、贾贤庆、王欣格、袁鑫、韩旭、毛琴、陈印晓 、彭陈、王尚光和徐孟伟。 2025. MCPWorld:API 、GUI 和混合计算机使用代理的统一基准测试平台 。 Preprint,arXiv:2506.07672。

Shunyu Yao、Noah Shinn、Pedram Razavi 和 Karthi k Narasimhan。 2024. $τ $-bench:现实世界中工具-代理-用户交互的基准。 Preprint,arXiv:2406.120 45。

Ming Yin、Dinghan Shen、Silei Xu、Jianbing Han 、Sixun Dong、Mian Chang、Yebowen Hu、Shujian Liu、Simin Ma、Song Wang、Sathish Reddy Indurth i、Xun Wang、Yiran Chen 和 Kaiqiang Song。 2025 .LiveMCP-101:在具有挑战性的查询上对支持 MC P 的代理进行压力测试和诊断。 Preprint,arXiv: 2508.15760。

袁思宇、宋凯涛、陈江杰、谭旭、沉永亮、阚仁、 李东升、杨德清。 2024. EASYTOOL:通过简洁的 工具指令增强基于 LLM 的代理。 Preprint,arXiv :2401.06201。

张新宇、徐慧宇、巴中杰、王志博、洪袁、刘健、 秦展和任奎。 2024 年。

PrivacyAsst:在工具中保护用户隐私——使用大 型语言模型代理。 IEEE Trans-actions on Dependable and Secure Computing,第 1 -16 页。

郑耀伟、张日冲、张俊豪、叶彦涵、罗哲彦、冯张 驰、马永强。 2024. Llamafactory:100+语言模型 的统一高效微调。在Proceedings of the 62nd Annual Meeting of the Association for Compu-tational Linguistics (Volume 3: System Demonstra-tions),泰国曼谷。计算语言学协会。

## A 挑战和未来方向

覆盖 API 所需或特定于软件的 MCP 服务器。 依赖于特定软件环境或需要 API 密钥的 MCP 服务器代表了自动化 MCP 数据构建的两个最 重大挑战。某些软件包的部署和配置可能非常 复杂,即使是经验丰富的开发人员也需要大量 的手动工作。此外,不同服务器提供商获取和 应用 API 密钥的过程差异很大,因此很难标准 化或完全自动化该过程。

基于 MCP-Flow 的自动化数据构建管道,未 来的工作可以将覆盖范围扩展到这两种类型的 服务器,从而使法学硕士能够掌握更多样化的 现实世界 MCP 服务器。

对抗性 MCP 服务器的检测。 MCP 服务器的可 信度提出了严峻的挑战,因为敌对行为者可能 会恶意上传或更新公共市场上的服务器(Zhan g 等人,2024 年;Wang 等人,2024 年;Song 等人,2025 年)。此类对抗性服务器可以注入 误导性信息,利用工具接口中的漏洞,或返回 故意操纵的输出以误导下游代理。检测这些恶 意行为本身就很困难,因为 MCP 服务器通常 在功能上与良性服务器相似,并且可能仅在特 定触发条件下才表现出恶意活动。此外,缺乏 标准化的审计协议和对服务器更新的来源跟踪 不足进一步加剧了不可信执行环境的风险。

据我们所知,当前的 MCP 市场没有实施明 确的机制来检测上传到其平台的潜在恶意或有 害服务器。未来的工作可能会探索 MCP-Flow 中演示的实践所提供的攻击和防御策略。

[Source page 13]

Server name Performance Capability Efficiency Popularity SR Quality Feature Coverage Time(s) Token Monthly Call

Weather API Server 76.9 3.27 3 5 2.40 35.2 2,400 Weather Service 46.2 2.82 1 5 2.66 11.0 1,802 Weather360 Server 76.9 3.92 5 5 2.62 7538.4 2,189 Weather Server 23.1 3.25 2 1 2.13 6596.2 2,849 Weather Forecast Server 84.6 3.45 5 5 2.21 225.6 5,292 United States Weather 38.5 4.25 6 1 1.93 372.0 67,400

**表6:MCP服务器气象任务的多维度评估。截至 2025 年 9 月 16 日,Smithery 记录了每月的工具调用。尽 管所有服务器都针对相同的任务,但它们在响应质量、能力覆盖范围和效率方面有所不同。例如,美国 天气服务器平衡响应真实性和令牌长度,但仅限于美国,而天气 API 服务器提供全球覆盖。 Weather360 Server 提供全面的分析,但其较长的响应可能会增加多轮交互中不必要的成本和延迟。**

Type Count

Server 1166 Tool 11536

Train 52169 Seen Test 5216 Unseen Tool 5249 Unseen Server 6099

Trajectory 6439

**表 7:服务器、工具、函数调用和轨迹的数据集统 计。**

MCP 服务器和工具的评估。在我们的调查和 实验过程中,我们观察到当前最先进的代理( 例如 GPT、Claude)在工具选择方面表现相当 ,而这些工具具有明显不同的目的。然而,在 具有相似功能的工具之间进行选择仍然具有挑 战性,因为法学硕士代理主要依赖于工具描述 ,而这可能无法准确反映工具的真实质量或可 靠性。虽然我们在目前的工作中没有解决这个 挑战,但 MCP-Flow 提供了一个数据平台,可 以系统地研究这个问题。正如B.1节进一步讨 论的,我们大规模收集MCP服务器和系统化数 据建设为未来探索这一研究方向奠定了坚实的 基础。

有前途的方向包括(1)创建统一的基准测 试数据集,跨具有相似功能的多个工具测试相 同的任务; (2) 设计自动化压力测试或基于场 景的评估,以捕获不同工作负载下的稳定性、 可靠性和延迟; (3)引入更丰富、更标准化的 元数据模式,例如结构化能力声明

或性能概况,以减少工具描述中的歧义; (4 )利用强化学习(RL)或多代理比较策略根据 观察到的性能而不是静态描述对工具进行动态 排名。这些努力将使工具选择更加准确,提高 透明度,并最终提高 MCP 生态系统的有效性 。

## B 补充实验和结果

B.1 MCP 服务器的评估

天气领域案例研究。除了培训法学硕士以提高 工具利用率之外,MCP-Flow 还为功能相似的 MCP 服务器的系统评估建立了数据基础。为 了展示这种能力,我们以天气任务为案例研究 ,对六种不同的天气相关MCP服务器进行多维 度的比较分析。

请注意,通过 MCP-Flow 执行的大规模爬行 ,我们收集的服务器可以通过大量候选服务器 和工具支持广泛的任务评估。例如,我们有大 约 20 台服务器专门用于天气任务,为服务器 评估提供了一个综合的平台。

我们使用 MCP-Flow 生成的指令(如第 3.2 节中所述),并从所有测试服务器的池中随机 抽取 13 个测试指令,以避免对任何特定服务 器的偏见。随后,我们部署 GPT-4o(OpenAI ,2024)作为执行代理和评估法官。代理尝试 使用测试的 MCP 服务器的可用资源来解析每 个构造的指令。

[Source page 14]

0.6 0.4 0.2 0.0 0.2 0.4 Dimension 1

0.4

0.2

0.0

0.2

0.4

0.6

D

im

io n

2

Instruction Embeddings (PCA)

Smithery Glama MCP.so PulseMCP MCPHub PipeDream

4

2

0

2

4

6

D

im

io n

2

Instruction Embeddings (UMAP)

Smithery Glama MCP.so PulseMCP MCPHub PipeDream

Alpaca LiveMCP Bench MCPTool Bench++ MCP -Flow

85

86

87

88

89

90

91

D

ity

87.88

90.01 89.74

90.43

0

2

4

6

8

10

12

14

70 12

1157

Instruction Diversity & Server Count

Diversity Server Count

(a) PCA Embeddings (b) UMAP Embeddings (c) Average Cosine Distance

**图 6:指令多样性的可视化。在不同的降维技术中,MCP-Flow 展示了指令的高度多样性。与其他 MCP 数据集和基准相比,MCP-Flow 表现出卓越的数据规模和多样性(通过 MCP 服务器数量和平均余弦距离 来衡量)。**

![图 6](articles/a50/images/a50-014.png)

工具,而判断部分则评估响应的质量和有效性 。 E.1 节提供了判断提示。

多维度评估。我们从四个关键维度评估每台 MCP 服务器,捕获其整体有效性和可用性。

1.性能涵盖查询成功率,缩写为SR,它衡量接 收有效响应的指令的百分比,以及Quality,定 义为成功回答查询的平均分数。评分机制采用 0-5 分制:未能引起任何有效响应的指令将获 得 0 分,而成功的响应则根据全面性、准确性 和实用性进行从 1 到 5 的评分。因此,Quality 代表所有非零分数的平均值;

2. 能力评估两个方面:Feature代表可用功能的 数量; Coverage 衡量地理适用性,从 1 到 5 分,其中 1 表示特定于国家/地区的功能,5 表 示全球覆盖范围;

3. 效率衡量时间消耗和代币使用情况。 Time是 指平均响应延迟(以秒为单位),Token表示 生成的输出令牌的平均数量;

4. 受欢迎程度反映了现实世界的采用情况,通 过托管平台上的 Monthly Call 频率来衡量。

Dataset Quality Diversity Complexity

ToolACE 7.86 90.39 0.44 MCPToolBench++ 6.57 89.74 -LiveMCPBench 8.55 90.01 -MCP-Flow 8.47 90.43 0.56

**表8:1000个随机样本的代表性数据集的定量评估 结果比较。**

MCP 服务器之间的特征和性能各不相同。如 表 6 所示,功能相似的天气 MCP 服务器之间 存在显着的性能差异。天气预报服务器取得了 最高的成功率 (84.6%),而美国天气则展现了 卓越的响应质量(平均质量 4.25)和功能丰富 度(6 分)。值得注意的是,Feature 丰富度分 数与平均 Quality 密切相关,验证了这样的假 设:具有更全面和复杂的工具生态系统的 MC P 服务器往往会提供更高质量的响应

美国天气 MCP 尽管每月使用量最高(67,40 0 次调用),但成功率中等(38.5%),表明 受欢迎程度和技术性能可能存在差异。不同服 务器之间的受欢迎程度和技术性能指标之间的 差异凸显了影响用户采用的复杂因素,包括部 署的便捷性、文档质量和超出纯技术能力的生 态系统支持。这些发现强调了系统评估框架对 于 MCP 选择和生态系统改善的重要性。

[Source page 15]

40

55

70

85 78.4 +3.2 74.0 +3.2

77.6 +5.4

56.8 +3.4 59.8 +2.2 47.2 +4.4 48.8 +4.4

56.6 +1.4 40.2 +3.2

Tool Param AST w/o w MCP-Flow

Seen Test Unseen Tool Unseen Server

40

55

70

85

82.0 +3.4 76.6 +2.4

78.4 +4.2

59.4 +5.0 60.2 +2.0 45.0 +3.0

50.6 +4.4

55.6 +2.4

38.4 +3.8

o n

G

lam

a

(%

)

Model Tool Param AST

GPT-4o-Mini 69.4 66.5 52.8 DeepSeek-V3 64.7 62.3 49.8 Kimi-K2 65.7 62.7 49.6 Qwen3-0.6B 23.5 23.1 18.3 MCPToolBench++ (0.6B) 26.7 24.4 19.7 MCPToolBench++ (4B) 58.7 56.4 42.6 MCP-Flow (Llama-8B) 64.3 62.6 51.1 MCP-Flow (Qwen-4B) 81.7 82.1 67.0

**表 9:非常大的刀具尺寸(即 100)上的 MCP 使用能力 比较。我们报告了三个测试分组的平均表现。 图 7:比较使用和不使用 MCP-Flow 检索 增强样本的 API 模型性能。**

B.2 定量数据评估

我们从三个维度评估数据集质量:质量,使用 DeepSeek-V3 评分(过滤指令低于 6/10);多 样性,通过指令嵌入之间的成对余弦距离来衡 量;复杂度,计算为指令和工具描述之间的语 义相似度。如表 8 所示,与 ToolACE(Liu 等 人,2024a)、MCPToolBench++ 和 LiveMCPB ench(Mo 等人,2025)等现有基线相比,MC P-FLOW 始终如一地实现了卓越的质量和多样 性,同时保持了较高的复杂性。

嵌入可视化。我们使用多种降维技术来可视化 指令嵌入,包括PCA(主成分分析)、t-SNE (t分布随机邻域嵌入)和UMAP(统一流形逼 近和投影),以全面展示MCP-Flow数据集的 多样性。具体来说,PCA(Pearson,1901)是 一种线性方法,可识别捕获数据中最大方差的 方向(主成分),提供嵌入分布的直接全局视 图。相比之下,t-SNE(van der Maaten 和 Hint on,2008)是一种非线性技术,擅长保留局部 结构并揭示高维数据中的细粒度簇。 UMAP( McInnes et al., 2018)结合了线性和非线性方法 的优点,保持局部和全局结构,同时在大规模 嵌入方面具有计算效率。

图 B.2.a 和 B.2.b 中的结果表明嵌入在整个 空间中无处不在,突出了指令的多样性。

Model Multi-Turn Single Turn

Non-live Live

Claude-4.5-Sonnet 61.37 88.65 81.13 GPT-4.1 38.88 82.79 69.95 GPT-5.2 28.12 81.85 70.39 Qwen3-30B 30.00 85.77 77.94 Deepseek-V3.2 44.88 85.52 76.02 ToolACE-2-8B 38.38 87.10 77.42 TOUCAN-7B 22.62 78.52 74.50 MCP-Flow-Qwen3-4B 31.38 85.58 78.09

**表 10:BFCL V3 多匝和单匝场景的实验结果。**

平均余弦距离。我们还通过测量指令嵌入之间 的成对余弦距离来定量计算多样性。我们从 M CP-Flow 和每个基线中随机抽取 1,000 个样本 。如图 6.c 所示,MCP-Flow 实现了与 LiveMC P-Bench 中的人工编写指令相当的多样性(Mo 等人,2025),这表明我们的自动生成管道可 以生成在多样性方面匹配甚至超越人工数据的 指令。

B.3 训练、RAG 和代理任务的补充实验

工具选择和格式设置。与表 3 中的设置一致, 其他模型的进一步结果详见表 9。

检索增强函数调用。图 7 提供了与图 4 相同的 实验设置下其他模型的附加结果。

BFCL 基准。我们纳入了额外的评估,以评估 在 BFCL V3 (Patil) 上使用 MCP-Flow 调整的模 型的通用性

[Source page 16]

60

65

70

75

80

85

90

95

100

o n

Sm

To o

l (%

) Auto-MCP

Auto-MCP

Auto-MCP

MCPToolBench++

MCPToolBench++

GPT-4o

GPT-4o

GPT-4o

Performance with Data Size Scaling

MCPToolBench++

Tool Para AST

50

60

70

80

90

100

o n

G

lam

a

) MCP-Flow

MCP-Flow

MCP-Flow

MCPToolBench++

MCPToolBench++

GPT-4o

GPT-4o

GPT-4o

Performance with Data Size Scaling

MCPToolBench++

Tool Para AST

40

50

60

70

80

90

100

o n

G

lam

a

) MCP-Flow

MCP-Flow

MCP-Flow

MCPToolBench++

MCPToolBench++

GPT-4o

GPT-4o

GPT-4o

Performance with Data Size Scaling

MCPToolBench++

Tool Para AST

(a) Tool across Marketplaces (b) Param across Marketplaces

**图 8:比较不同市场中不同模型的补充结果。 AST 结果如图 5 所示,此处显示了其余两个指标。请注意 ,各图中径向轴的最大值不同。这些结果进一步证明了 MCP-Flow 与其他基线相比的有效性。**

![图 8](articles/a50/images/a50-016.png)

(a) Smithery Unseen-Tool (b) Glama Seen-Test (c) Glama Unseen-Server

**图 9:缩放定律分析的补充结果。**

![图 9](articles/a50/images/a50-017.png)

et al., 2025),一个流行且严格的工具调用基 准。比较模型的基准结果直接引用自官方排行 榜。表 10 中的结果表明,MCP-Flow 的数据质 量可以有效地转换为未见过的外部数据,并很 好地推广到多轮场景。

B.4 补充消融研究

跨市场比较。我们以雷达图的形式提供额外的 可视化(图 8),说明跨市场绩效比较的其他 指标。详细的数值结果在 B.5 节中给出。

尺度法则分析。对于标度律分析,进一步的结 果如图 9 所示。这些图表显示的结果与第 4.4 节中得出的结论一致。与 MCPToolBench++ (F an et al., 2025) 相比,目前唯一可以转化为训练 的 MCP 成果

MCP-Flow 能够提供更高的数据质量和更大的 数据量。值得注意的是,MCPTool-Bench++ 作 者没有使用这些样本进行模型训练,而仅专注 于评估。这凸显了 MCP-Flow 作为唯一能够将 MCP 服务器的实践知识提炼为 LLM 的数据集 的价值。

B.5 MCP 工具选择及各市场格式实验

在本节中,我们提供了涵盖几乎所有市场和模 型的详细实验结果,完整的结果总结在表11、 表12和表13中。这些发现重申了第4.1节中讨论 的主要结论:使用MCP-Flow训练小规模模型 可以有效增强其利用现实世界MCP工具的能力 。

通过比较相同模型在不同平台和测试集上的 性能,我们

[Source page 17]

Category Backbone Model Seen Test Unseen Tool Unseen Server Tool Param AST Tool Param AST Tool Param AST

## Large Models (> 10B) through Azure API

Closed-Ended

GPT-4o 83.6 59.4 51.8 82.2 64.2 60.6 85.6 51.6 42.6 GPT-4o-Mini 83.6 60.6 50.4 78.6 61.4 57.2 81.6 46.2 39.2 GPT-4.1 71.8 52.8 44.2 66.4 56.0 50.6 72.6 47.8 39.0 Claude-4-Sonnet 78.2 59.0 50.2 76.4 61.2 57.4 74.0 47.4 39.6

Open-Ended DeepSeek-V3 78.4 56.8 48.8 74.0 59.8 56.6 77.6 47.2 40.2 Kimi-K2 82.0 59.4 50.6 76.6 60.2 55.6 78.4 45.0 38.4

## Small Models (≤10B) through Local Deployment

General Model with Reasoning

Qwen3-0.6B 59.4 40.4 33.0 55.4 34.4 26.6 64.2 39.0 33.2 Qwen3-4B 84.0 64.2 54.8 78.4 67.4 56.2 78.2 55.0 45.4 Llama3.1-8B 70.2 42.6 27.2 68.8 43.8 30.6 66.2 37.2 20.2

Tool-Specialized Groq-8B-Tool-Use 32.6 18.0 15.8 30.6 18.2 14.8 27.0 13.4 11.4 ToolACE-8B 80.0 40.2 36.6 75.4 41.0 36.8 76.2 28.6 24.8

MCPToolBench++ Qwen3-0.6B 78.6 50.6 39.6 74.6 50.8 40.4 73.4 52.2 34.8 Qwen3-4B 90.0 65.6 52.8 89.6 71.8 58.8 84.4 60.4 44.4

MCP-Flow (Ours)

Qwen3-0.6B 98.2 81.6 68.0 96.0 79.4 66.2 97.6 80.8 66.6 Qwen3-4B 98.6 85.8 72.0 98.6 85.8 71.2 98.0 84.2 73.0 Llama3.1-8B 98.6 84.6 71.2 97.8 85.6 73.2 98.0 83.0 72.0

**表 11:对来自 Glama 市场的子集的评估。每个模型都在 Seen-Test、Unseen-Tool 和 Unseen Server 测试分 割上进行评估,并具有 Tool 选择准确性、Param 格式准确性和 AST 指标。**

还确定了扩展我们之前分析的其他观察结果和 新见解:(1)MCPToolBench++的性能:我们 注意到,在MCP.so上评估时,在MCPToolBen ch++上训练的模型比其他市场表现相对更好。 我们将此归因于 MCPToolBench++ 主要由 MC P.so 的服务器组成,从而导致数据特征更接近 。 (2) Glama Unseen- Server 分割的难度:这种 分割似乎最具挑战性,因为大多数模型表现不 佳。例如,Groq-8B-Tool-Use 的工具选择准确 度仅为 27.0%。 (3)基于API的大型模型面临的 挑战:与具有推理能力的小型模型相比,它们 在MCP.so上取得的结果特别差。我们的调查显 示,MCP.so 的一些服务器缺乏严格遵守工具 调用的 OpenAI API 协议的正式工具描述,这 导致频繁执行失败。这就提出了一个关于 LL M 代理在与不太正式化的 MCP 工具交互时的 稳健性的重要问题。

## B.6 效率分析

为了评估MCP-Flow的自动MCP服务器收集管 道的计算效率,我们对基于GUI代理(Wang等 人,2025b,a)的爬行过程中的资源和时间消 耗进行了全面分析。这

## 分析提供了对大规模 MCP 服务器发现的实际 成本和可扩展性考虑因素的见解。

使用 Smithery 作为所有市场的代表示例,我 们跟踪每个 MCP 服务器收集尝试的代币消耗 和执行时间。具体来说,对于收集过程中的每 个助理回合,我们都会记录 GPT-4o 模型的输 入和输出令牌使用情况,包括系统提示、用户 指令和之前的工具交互。我们还记录了每个 M CP 服务器详细页面抓取从启动到完成的挂钟 时间。对于每次 MCP 收集尝试,所有轮次的 输入和输出令牌都会被聚合,最终的指标表示 对成功生成 MCP 配置的所有 MCP 尝试计算出 的平均值。

**表 14 中总结的实验结果表明,新更新的服 务器的集合具有成本效益。例如,爬取 100 台 最新服务器的成本约为 2 美元。我们重申,在 我们大规模收集的基础上,未来的工作只需要 进行增量爬取,而不需要重新收集整个市场。**

[Source page 18]

Category Backbone Model Seen Test Unseen Tool Unseen Server Tool Param AST Tool Param AST Tool Param AST

## Large Models (> 10B) through API

Closed-Ended GPT-4o 76.6 56.0 50.8 82.6 65.6 59.8 80.0 71.0 60.8 GPT-4o-Mini 75.4 55.0 46.6 81.8 66.4 58.4 85.0 73.4 60.6 Claude-4-Sonnet 72.6 57.4 48.0 80.6 64.6 58.2 72.2 65.8 55.0

Open-Ended DeepSeek-V3 77.0 59.8 51.6 83.2 65.0 60.8 83.4 72.2 62.2 Kimi-K2 77.0 59.6 50.8 81.0 64.4 57.2 74.6 66.2 56.4

## Small Models (≤10B) through Local Deployment

General Model with Reasoning

Qwen3-0.6B 59.8 42.2 35.4 59.0 42.4 39.0 63.0 44.8 36.6 Qwen3-4B 85.8 68.4 57.2 87.2 72.0 62.2 81.8 72.0 59.6 Llama3.1-8B 74.4 69.5 44.1 73.2 69.6 45.8 71.0 63.3 38.6

Tool-Specialized Groq-8B-Tool-Use 37.0 24.8 20.6 39.4 28.8 27.0 40.8 28.2 24.0 ToolACE-8B 84.4 49.0 44.8 84.2 56.4 53.6 79.4 58.0 53.2

MCPToolBench++ Qwen3-0.6B 78.0 53.4 42.8 85.8 64.6 52.6 79.8 63.8 48.4 Qwen3-4B 91.6 68.8 54.2 94.8 78.2 66.0 91.2 78.8 62.6

MCP-Flow (Ours)

Qwen3-0.6B 97.2 80.8 65.8 99.0 87.4 77.6 95.0 80.2 66.0 Qwen3-4B 99.0 85.8 72.4 99.0 88.0 78.2 98.8 89.6 72.2 Llama3.1-8B 99.2 84.8 72.0 99.4 88.2 78.0 97.2 87.6 72.2

**表 12:对来自 MCP.so 市场的子集的评估。每个模型都在 Seen-Test、Unseen-Tool 和 Unseen Server 上进 行评估,具有 Tool 选择精度、Param 格式精度和 AST 指标。**

## C 实验细节

在本节中,我们提供有关实验的详细信息,包 括参数、设置和指标。训练和推理细节在 C.1 节中介绍。评估详情参见 C.2 节。 C.3 节介绍 了与 GAIA 基准相关的详细信息。

## C.1 训练和推理细节

培训框架和参数。我们采用 LLaMA-Factory (Z heng et al., 2024) 来微调我们的本地模型,因为 它被广泛使用并支持最新模型系列的训练,包 括 Qwen3 和 Llama3。对于较小的模型,我们 采用 LoRA 微调(Hu et al., 2022),因为它具 有卓越的资源效率。

为了进一步减少 GPU 内存消耗,我们利用 DeepSpeed(Ren 等人,2021),将零冗余优 化器(ZeRO)阶段设置为 0,遵循 LLaMA-Fa ctory 的实现。表 15 总结了其他关键训练参数 。

## 推理参数。我们采用 vLLM(Kwon 等人,202 3)来加速推理并在单个 H100 GPU 上部署本 地模型。其他参数如表 16 所示。

## 在 4.1 节中,对于 Qwen 基础模型,我们采 用非思考模板来确保公平比较,因为所有模型 都在没有额外的情况下进行评估

## 推理技巧。在 4.1 节中,所有模型都使用思维 模板进行评估,因为评估是在具有挑战性的代 理基准上进行的。

型号版本。如表 17 所示,为了可重复性和公 平比较,我们提供了模型的详细描述。所有基 于API的模型都通过微软的Azure平台1访问, 而相对较小的开源模型则从Hugging Face下载 。

环境与资源。对于 MCP 客户端和服务器部署 ,工具响应是在使用 Node.js 的 macOS 环境中 获得的。我们配置了当前工作空间目录的路径 。所有训练和评估实验均在配备 8 个 NVIDIA H100-SXM-80GB GPU 的 Linux 服务器上进行 。

## 在完整的函数调用数据集上训练 Qwen3-4B 模型两个 epoch 需要在 2 个 GPU 上大约 12 小 时。

## C.2 评估详情

工具选择和格式设置的指标。对于工具选择和 格式评估,我们在代表性的先前工作之后采用 了三个越来越严格的指标(Wu et al., 2024;Sh en et al.,

1https://azure.microsoft.com/en-us/pricing/ details/cognitive-services/openai-service/

[Source page 19]

Category Backbone Model Seen Test Unseen Tool Unseen Server Tool Param AST Tool Param AST Tool Param AST

## Large Models (> 10B) through API

Closed-Ended

GPT-4o 84.8 56.0 49.0 86.4 57.2 44.0 80.2 49.6 44.2 GPT-4o-Mini 81.0 51.4 44.2 83.2 59.6 44.0 76.4 52.6 41.8 Claude-4-Sonnet 81.4 58.8 49.8 80.6 56.0 44.0 83.0 56.0 47.6

Open-Ended DeepSeek-V3 80.4 53.2 46.8 87.4 58.0 44.0 74.8 52.2 41.0 Kimi-K2 78.4 54.2 46.6 83.4 56.4 43.2 70.3 47.7 40.6

## Small Models (≤10B) through Local Deployment

General Model with Reasoning

Qwen3-0.6B 71.4 43.4 24.8 74.8 51.6 20.6 71.2 46.8 28.8 Qwen3-4B 81.8 59.2 49.6 86.2 62.6 47.6 76.2 56.0 42.4 Llama3.1-8B 70.4 43.4 24.8 73.4 50.4 21.4 68.6 44.0 27.8

Tool-Specialized Groq-8B-Tool-Use 32.8 23.2 20.4 34.6 22.2 16.6 34.8 21.0 15.2 ToolACE-8B 78.4 37.2 34.4 80.8 33.8 30.2 71.6 38.4 31.8

MCPToolBench++ Qwen3-0.6B 84.4 57.2 41.0 83.4 55.2 33.2 79.2 53.6 34.6 Qwen3-4B 92.2 62.8 46.0 93.6 65.0 38.0 90.6 68.4 44.8

MCP-Flow (Ours)

Qwen3-0.6B 96.2 80.0 66.8 97.4 80.6 59.6 94.0 75.6 59.6 Qwen3-4B 98.0 80.8 68.6 98.2 86.2 68.8 97.0 81.4 64.6 Llama3.1-8B 98.0 83.2 71.6 97.8 87.2 68.2 97.4 82.0 65.6

**表 13:对来自 MCPhub 市场的子集的评估。每个模型都在 Seen-Test、Unseen-Tool 和 Unseen Server 测试 分割上进行评估,并具有 Tool 选择准确性、Param 格式准确性和 AST 指标。**

## Efficiency Metric Average Value per Server

Input Tokens 97,827 Output Tokens 414.39 Execution Time (s) 42.17 Price (US cent ¢) 24.87

**表 14:Smithery 自动化 MCP 服务器收集的效率指 标。平均值是根据生成 MCP 服务器配置的成功收 集尝试计算的。**

## 2024;刘等人,2024a;帕蒂尔等人,2025; 高等人,2025; Lian 等人,2026)。

## 1.工具选择准确性(Tool):该指标通过计算 预测工具名称与真实工具名称匹配的百分比来 衡量工具选择的正确性。

2. 参数格式准确性(Param):该指标评估模 型生成格式正确的工具参数的能力。每个预测 的参数名称都会与相应的真实参数进行递归比 较,而不需要位置对齐。评估遵循全有或全无 的规则:如果任何真实参数不匹配,则整个预 测被认为是不正确的。这可确保模型识别所有 必需的参数,无论顺序如何。

3. 抽象语法树 (AST):AST 源自 BFCL (Patil et al., 2025)。据作者称,该指标与实际执行结果 表现出很强的一致性。如果函数名称完全匹配 并且所有参数值都在各自允许的范围内,则函 数调用被视为正确。有关 AST 匹配规则的更 多详细信息,请参阅 Patil 等人。 (2025)。

## 用于评估 MCP 服务器的指标。

1.查询成功率:衡量获得非零分数的查询的百 分比,作为MCP功能稳健性和普遍适用性的指 标。较高的成功率表明 MCP 可以有效处理更 广泛的天气相关查询。

## 2. 平均表现:计算所有成功查询的平均分,反 映 MCP 正确运行时响应的专业质量和有效性 。

3. 功能丰富度:评估每个 MCP 工具生态系统 的全面性和复杂性。对于此评估,我们采用比 较评分方法,将 MCP 中的每个单独工具与我 们数据集中所有天气 MCP 中功能相似的工具 进行评估。每个工具根据两个主要指标获得 1-5 分的分数

[Source page 20]

Parameter Value Parameter Value

## Optimization

Device Number 2 Batch Size 2 Gradient Accumulation Steps 8 Learning Rate 5e-5 LR Scheduler Type cosine Warmup Ratio 0.1

## Data

Preprocessing Workers 16 Dataloader Workers 4 D-type BF16 Max Length (Input+Output) 8192

## Efficiency

LoRA Rank 16 LoRA Alpha 32 DeepSpeed Stage 0 Load in 8bit False

**表 15:有关优化、数据和效率的关键训练参数。**

Parameter Value Parameter Value

## Generation

Do Sample True Temperature 0.7 Top P 0.8 Max Tokens (Output) 4096

## vLLM

Max Length (Input+Output) 32768 Enforce Eager True

## 选项卡 le 16:有关数据生成和计算的关键推理参数 d vLLM。

标准:(1)其功能的详细程度和粒度,以 及(2)其适用性和用例覆盖范围的广度。 提供基本天气信息检索的工具得分较低,而 提供多地点预报、历史数据分析或专门气象 计算等高级功能的工具得分较高。每个 MC P 的最终功能丰富度分数代表了其所有组成 工具的分数总和,提供了服务器整体功能深 度和多功能性的定量衡量标准。

4.效率指标:我们测量平均执行时间来评估每 个MCP的计算响应能力,而平均输出令牌指标 则量化与每次交互相关的通信开销和资源消耗 。这些效率指标对于生产部署尤其重要,其中 延迟和成本考虑因素会严重影响用户体验和系 统可扩展性。

5. 每月工具调用:通过测量用户与其各自托管 平台上的每个 MCP 交互的频率来捕获现实世 界的采用模式。该指标可作为社区接受度和实 际效用的代理,

## 因为用户偏好模式通常反映了不同 MCP 实 现的感知价值和可靠性。

指令多样性和嵌入细节。我们使用 python 包 S entence-Transformers2 来计算指令嵌入。该设 置应用于 3.3 节中的相似性过滤、4.2 节中的检 索增强以及 B.2 节中的指令多样性分析。对于 过滤和检索,我们采用广泛使用的模型 mxbai-embed-large-v13,而 all-MiniLM-L6-v24 用于多 样性计算。

## 为了确保可重复性,我们提供了一个简洁的 代码片段,说明如何计算嵌入相似度:

from sklearn.metrics.pairwise import cosine_similarity model = SentenceTransformer(model_path , device="cuda", trust_remote_code= True) embeddings_1 = model.encode(sentence1 , max_length =512, task="text -matching" )

2https://github.com/UKPLab/ sentence-transformers 3https://huggingface.co/mixedbread-ai/ mxbai-embed-large-v1 4https://huggingface.co/ sentence-transformers/all-MiniLM-L6-v2

[Source page 21]

Azure API Local Deployment Model Name Version Model Name Hugging Face URL

GPT-4o gpt-4o-2024-11-20 Qwen3-0.6B Qwen/Qwen3-0.6B GPT-4o-Mini gpt-4o-mini-2024-07-18 Qwen3-4B Qwen/Qwen3-4B Gemini-2.5-Pro gemini-2.5-pro Qwen3-8B Qwen/Qwen3-8B Claude-4-Sonnet claude-4-sonnet Llama3.1-8B meta-llama/Llama-3.1-8B-Instruct DeepSeek-V3 deepseek-v3-0324 Groq-8B-Tool-Use Groq/Llama-3-Groq-8B-Tool-Use Kimi-K2 kimi-k2-0905-preview ToolACE-8B Team-ACE/ToolACE-8B

**表 17:实验中使用的模型。提供了有关 API 模型版本和本地部署模型的特定 Hugging Face URL 的详细 信息。**

embeddings_2 = 模型。编码(句子2,max_length =512 ,任务=“文本匹配”)相似度= cosine_similarity([em beddings_1],[embeddings_2])

C.3 GAIA 基准详细信息

设置。对于 GAIA 基准评估,我们精心挑选了 几个强大的网络搜索 MCP 工具,包括使用 Ser per API 的 Google 搜索、Jina Web Parser 和 Fir ecrawl。

遵循代理研究的常见做法(Wu et al., 2025; Li et al., 2025),我们采用 Pass@1 指标进行评 估。所有实验均在纯文本验证子集5上进行, 该子集包含 103 个问题。为了确保公平比较并 最大限度地减少工具异质性产生的潜在混杂影 响,我们在实验期间禁用 Firecrawl。我们还将 最大执行步骤数限制为 10,这一限制在实践中 很少达到。此外,为了防止网络解析中多轮上 下文的过度积累,我们在后续处理之前使用 G PT-4.1-nano 来总结检索到的内容。为了防止代 理利用简单的捷径,例如直接查询与 GAIA 相 关的答案,我们采用了关键字过滤机制,从搜 索输入中删除包括“GAIA”和“HuggingFace ”在内的术语,同时仍然允许一般的外部资源 访问。

指标。对于GAIA基准上的模型评估,我们采 用官方的成功率指标来评估性能,并使用两个 附加指标:步数和加权步数来评估效率。

1. 成功率 (SR):SR 使用 LLM 作为法官的方法 计算,比较

5https://github.com/sunnynexus/WebThinker/ blob/main/data/GAIA/dev.json

特工的最终答案带有真实标签。评估提示在 ??中提供。具体来说,我们使用GPT-4o作为 判断模型。对于第三个标签 partially correct ,判断模型不确定正确性,我们手动验证答 案中是否包含真实标签。例如,“INT.THE CASTLE - DAY”的答案被认为对于基本事 实“THE CASTLE”是正确的,即使 GPT-4 o 注释:“The model’s an-swer includes additional detail (’INT.’ and ’-DAY’) that is not part of the ground truth an-swer (’THE CASTLE’). While the core location is correct, the format does not exactly match the ground truth.”

2. 步骤数:该指标直接计算轨迹中辅助消息的 平均数量。它考虑了没有语义内容的函数调用 、直接文本响应、中间推理步骤和最终答案。

3.加权步数(WS):由于我们调整的函数调用 模型比典型的LLM代理小得多,因此使用MCP -Flow来启动函数调用大大降低了成本。我们使 用 API 输入代币价格差作为权重因子来计算加 权步数。 MCP-Flow的模型价格以Qwen3-4B官 方定价为准(https://help.aliyun.com/zh/model-st udio/models?

spm=a2ty02.30268951.d_model-market.17。 7 1dc74a1GUEilx#2c9c4628c9yyd),我们假 设汇率为 7 人民币兑 1 美元进行估算。 6

## D 数据集构建细节

在本节中,我们利用所描述的服务器集合,详 细介绍了 MCP-Flow 的自动化数据构建管道的 实现

[Source page 22]

D.1 节中提供的内容和 D.2 节中提供的市场介 绍。

D.1 自动化服务器和工具集合详细信息

**图 10:Web 代理自动服务 器爬行的过程,更多详细 信息请参见附录 D。**

![图 10](articles/a50/images/a50-002.png)

网络代理。对于 S mithery、MCPHub 、Glama、MCP.so 和 PipeDream,服 务器收集过程遵循 基本统一的过程。 我们使用基于 Play wright MCP7 的 We b 代理来 (1) 导航 到主页,(2) 收集 所有列出的服务器 信息(包括名称、 描述和 ID),(3) 单击每个服务器条 目,(4) 使用工具 快照功能捕获信息 并以 JSON 格式从 当前页面提取 MC P 服务器配置,以 及 (5) 进入下一页 并重复步骤 (2)-(4) 。

Glama 的不同之处在于它不提供列出所有服 务器的单一主页。相反,它的主页允许重复单 击“加载更多”,这只会产生大约 30 台服务 器,这个数量不足以满足我们的目的。因此, 我们通过使用查询关键字(例如 https://glama.a i/mcp/servers?query= a&sort=github-stargazers% 3Adesc)导航到多个搜索结果页面来调整我们 的方法,并收集这些页面上列出的所有服务器 。为了优先考虑最受欢迎的服务器,我们按 G itHub 星数对结果进行排序。

对于 MCPHub,为了最大限度地提高效率, 我们选择了主页 https://mcphub.com/online-host ed-servers,其中列出了通过 MCPHub 端点托 管的所有服务器。这些服务器

7https://github.com/microsoft/playwright-mcp

与平台上的许多其他配置不同,通常会提供显 式的服务器配置。

对于MCP.so,为了提高效率并避免冗余爬取 ,我们直接利用MCPCorpus(Lin et al., 2025) 中预爬取的服务器信息,并补充额外的工具信 息来生成函数调用。

Python SDK。 MCP-Marketplace8 实现了一个 p ython SDK,它提供了直接的 post-get 方法来获 取服务器信息。我们的代码片段如下:

import mcp_marketplace as mcpm

# Select data source mcpm.set_endpoint("deepnlp")

# Query MCP Marketplace result_q = mcpm.search(mode="list", page_id=0, count_per_page =100)

# Extract information for item in result_q["items"]: item_id = item["id"] item_name = item["content_name"] item_description = item["description "] item_url = item["detail_url"]

我们注意到代理方法也适用于这两个端点。我 们使用Python SDK作为一种更便宜的方法,因 为我们爬取了10,000台服务器并进行过滤。

对于PipeDream来说,困难在于几乎所有来 自该端点的服务器都需要个性化的API密钥来 进行部署,正如我们之前阐述的那样,这对于 自动化收集来说是非常困难的。然而,经过一 些挖掘和交叉比较,我们发现PipeDream在相 应页面上展示了几乎所有服务器的工具信息, 并且每个服务器都链接到PipeDream官方存储 库上的GitHub目录。例如,https://github.com/P ipedreamHQ/pipedream/tree/master/components/n otion

包含 Notion Server 的信息。每个工具在“/acti ons”下都有一个单独的目录。每个工具都有 一个js文件,指定其名称、描述和参数。基于 这一发现,我们实现了一个爬虫代理,从整个 网站收集服务器和工具信息,获得大约 1,500 台服务器,并筛选出 100 个最受欢迎的服务器 。

8https://pypi.org/project/mcp-marketplace/

[Source page 23]

Icon Marketplace Home Page Server Host Server Count

Smithery smithery.ai � 6859

Glama glama.ai/mcp/servers � 9361

MCP.so mcp.so � 16563

MCPHub mcphub.com � 27793

PulseMCP pulsemcp.com/servers � 6073

DeepNLP deepnlp.org/store/mcp-server � 11k+

PipeDream mcp.pipedream.com � 2877

**表 18:本文中使用的所有市场的列表。在主要论文中,我们将 PulseMCP 和 DeepNLP 视为相同的市场来 源,因为 Python SDK 收集方法支持两者。 Server Host 指示市场是否自行托管任何 MCP 服务器并提供对 它们的代理访问。服务器数量截至 2025 年 9 月 16 日记录。**

Instruction Test Purpose

What’s the current temperature at 40.7128,-74.0060? Temperature query with coordinates

Are there any active weather alerts near 29.7604,-95.3698? Weather alerts query with coordinates

Show current weather alerts for TX. Weather alerts query by state abbreviation

Provide current weather conditions at -12.0464,-77.0428. General weather conditions with coordinates

What is the current weather in Gweru, Zimbabwe? Weather query by city and country name

**表 19:用于评估天气相关 MCP 服务器的质量和功能的测试指令示例,如第 B.1 节中所述。**

D.2 市场介绍

我们简要介绍了我们使用的六个市场。

1. Smithery9 是一个新兴平台,它通过模型上 下文协议 (MCP) 将外部服务集成到大型语言 模型和自治代理中进行标准化。它通过提供集 中式注册表、开发工具链和托管基础设施来降 低部署和维护成本,从而提高可重用性和互操 作性。然而,它的采用还需要仔细关注安全性 、隐私和版本控制。

2. Glama 是一个为 MCP 服务器、客户端和工 具提供发现、索引和连接的平台。它使用户能 够通过多种传输以及 API 网关或聊天 UI 搜索 、比较和访问数千个 MCP 服务器。服务器按 照安全性、兼容性和可用性等维度进行排名, 帮助用户选择合适的服务器。

9https://smithery.ai/

3. MCP.so是一个社区驱动的平台,收集和组织 第三方MCP服务器。它作为一个中央目录,用 户可以在其中发现、共享和了解可用于 AI 应 用程序的各种 MCP 服务器。

4.MCPHub 是用于发现、测试和集成模型上下 文协议 (MCP) 服务器的中央平台。它允许人 工智能助手安全地连接外部数据源和工具,将 其功能扩展到训练数据之外。用户可以浏览详 细的服务器文档,在在线检查器中测试服务器 ,并将它们无缝集成到他们的应用程序中。

5. PipeDream 提供专用 MCP 服务器,通过标 准化接口集成了数千个应用程序和预构建工具 。它允许大型语言模型和 AI 助手安全地调用 外部 API 并使用托管 OAuth 和加密凭证存储 执行实际任务。此设置简化了身份验证和交互 模式,实现了可扩展、安全且符合协议的

[Source page 24]

## Algorithm 1 Automated MCP Server Collection from Marketplaces

## Require: Marketplace URLs: M = {M1, M2, ..., Mk} Ensure: Deduplicated server configurations S and tool information T

1: Initialize empty sets: Sraw ←∅, S ←∅, T ←∅

2: for each marketplace Mi ∈M do

3: Initialize Playwright web agent

4: Navigate to marketplace homepage Mi 5: while more pages available do

6: Extract server list from current page using MCP List Collection Prompt

7: for each server s in server list do

8: Navigate to server detail page

9: Extract JSON configuration using Server Configuration Extraction Prompt

10: Sraw ←Sraw ∪{s}

11: end for

12: Navigate to next page

13: end while

14: end for

15: // Server Deduplication

16: for each server si ∈Sraw do

17: Extract tool descriptions Di from si 18: if ∄sj ∈S such that Di = Dj then

19: S ←S ∪{si}

20: end if

21: end for

22: // Local Deployment and Tool Collection

23: for each server s ∈S do

24: Deploy server locally using MCP client (npm/uvx for stdio, URL for SSE)

25: Extract tool information: name, description, input schema

26: T ←T ∪{tools from s}

27: Mark server as unavailable and continue

28: end for

29: return S, T

获得广泛的服务。

D.3 数据生成细节

槽填充修订版。作为 3.2 节中概述的正则表达 式规则的一部分,我们检测三种类型的占位符 :文件名、URL 和目录。对于文件名,我们根 据扩展名将占位符替换为有效的本地文件。对 于 URL,我们将其替换为从 GitHub10 收集的 真实示例。对于目录,我们将它们规范化为本 地工作目录的绝对路径。

为了保持匿名并保护作者的隐私,我们替换 所有本地文件名和直接

10https://gist.github.com/bejaneps/ ba8d8eed85b0c289a05c750b3d825f61# file-websites-csv

具有特定占位符的历史记录,并提供简单的代 码,允许其他研究人员用定制的输入替换它们 。

## E 提示和示例

E.1 提示模板

[Source page 25]

## Prompt 1: MCP Server List Collection Prompt

Use the tool Playwright to obtain the information about listed mcp servers in a json format from the given url. A mcp server is a tool that can be used to interact with the system, such as “Exa Search”, “xxx MCP Server”. The mcp server name is usually contained in the “heading”. The description of the mcp server is usually contained in the “paragraph” near the “heading”.

Url: {url}&page={page}

Only need to return the json data, no other text. Only need the names and descriptions of the mcp servers. Prefer browser_snapshot than browser_evaluate.

**图 11:跨市场页面自动发现 MCP 服务器的提示。该提示指示 Web 代理从市场列表中系统地收集服务器 名称和描述,支持第 3.1 节中描述的大规模服务器收集。**

![图 11](articles/a50/images/a50-003.png)

使用Playwright工具获取给定mcp服务器的json数据。您需要按照以下步骤操作: 1. 打开浏览器:{url}&page={page} 2. 单击相应的 mcp 服务器 {mcp_name}。 3. 点击新 页面右侧的“JSON”按钮。 4. 单击弹出的“连接”按钮。 5. 从当前页面获取指定 如何安装 mcp 服务器的 json 数据。只需要返回包含“mcpServers”和“command” 的json数据。更喜欢 browser_snapshot 而不是 browser_evaluate。不要点击“生成 UR L”按钮!

**图 12:提示从 Smithery 市场提取 MCP 服务器配置文件。此提示引导 Web 代理完成访问和检索各个服务 器的 JSON 配置数据所需的特定导航步骤,作为自动服务器收集管道的一部分。**

![图 12](articles/a50/images/a50-004.png)

[Source page 26]

Name Marketplace Category Description

Youtube Transcript Smithery Art & Entertain-ment Retrieve transcripts of YouTube videos.

Gen-PDF Server Smithery File System Generate professional PDF documents from markdown content with customizable styling options including dark mode and advanced page settings. Convert any github flavored markdown to high-quality PDFs using the Gen-PDF API.

YGO Chinese Card Database Smithery Database Provide fast and easy access to Chinese Yu-Gi-Oh! card information and images through keyword search and ID queries. Integrate seamlessly with your applications to retrieve detailed card data and visuals. Support both stdio and Streamable HTTP modes for flexible deploy-ment.

ESA MCP Server Glama Web Search & Data API through the Model Context Protocol, supporting article search and retrieval with a compliant MCP inter-face.

Deepwiki MCP Server Glama Developer Tools An MCP server that fetches and converts Deepwiki docu-mentation into Markdown, allowing users to crawl pages from deepwiki.

code-runner-mcp MCP.so Developer Tools Run JavaScript/Python code in a secure sandbox with support for **any package import**."

Get My Location MCP.so Map & Weather Get My Location is a location acquisition server that retrieves the precise current location of the user through browser authorization, integrating with weather and map services for enhanced functionality.

Crypto Price & Market Analysis MCP Server MCP.so Finance A Model Context Protocol (MCP) server that provides comprehensive cryptocurrency analysis using the Coin-Cap API. This server offers real-time price data, market analysis, and historical trends through an easy-to-use interface.

browser-scraper MCPHub Browser Au-tomation The browser-scraper MCP is designed to facilitate web scraping using a browser, providing content in Mark-down format.

google-news-search MCPHub Web Search & Data Aigeon AI Google News Search is a Python-based server application designed to interact with the Google News search engine via the SerpApi.

AutoBlogger PipeDream Art & Entertain-ment Automatically create and publish posts Set it up once and then redirect your focus to more important tasks.

Todoist PipeDream File System Todoist is a delightfully simple yet powerful task planner and to-do list app.

travel-planner Manual Map & Weather A Travel Planner Model Context Protocol (MCP) server implementation for interacting with Google Maps and travel planning services. This server enables LLMs to perform travel-related tasks such as location search, place details lookup, and travel time calculations.

**表 20:示例 MCP 服务器的列表。我们提供有关服务器名称、相应 URL、源市场和描述的详细信息。**

[Source page 27]

## Prompt 3: Tool-based Instruction Generation Prompt

You are given a specific tool from a mcp server. You need to generate an instruction which requires to utilize this tool. Each instruction needs to use exactly {number} tools belong to the mcp server.

## Input - **MCP Server information**: [MCP Server Name] {mcp_name} [MCP Server Description] {mcp_description} - **Tool information**: [Tool Name] {tool_name} [Tool Description] {tool_description} [Tool Schema] {tool_schema}

## Requirement The instruction should not directly include the name of the mcp server or the name of the tools. The instruction must not look similar to the tool description. Make sure The tool and instruction in your output are aligned. Try to improvise and return 5 instruction candidates.

## Output Format [Instruction1] <your generated instruction> [Instruction2] <your generated instruction> [Instruction3] <your generated instruction> [Instruction4] <your generated instruction>

[Instruction5] <your generated instruction>

**图 13:提示生成基于工具的小样本指令。此提示确保指令自然地制定,而无需直接提及工具名称,如第 3.2 节的基于工具的小样本生成阶段中所述。**

![图 13](articles/a50/images/a50-005.png)

[Source page 28]

You are an expert at identifying missing but necessary details. You will be provided with a tool’s parameters and a user query. Your task is to supplement any missing information required by the tool in the user query.

If the query lacks required details, retrieve them from the provided environmental con-text. Then, revise the user query by adding the appropriate missing details. Ensure that your revisions are realistic and reasonable.

## Requirements 1. Be realistic and authentic, stick to the given environmental context if given. 2. For not included details in the environmental context, like place, date and institutions, etc, try to use real-world names; if they don’t affect the common knowledge, you can create as you wish.

— Now you need to generate a revised query based on the information below.

### Input - **MCP Server information**: [MCP Server Name] {mcp_name} [MCP Server Description] {mcp_description} - **Tool information**: [Tool Name] {tool_name} [Tool Description] {tool_description} [Tool Schema] {tool_schema} - **User Query**: {query}

**图 14:提示进行第 3.2 节中的槽填充修订以补充缺失的工具参数。**

![图 14](articles/a50/images/a50-006.png)

[Source page 29]

我希望你充当即时重写员。您的目标是将给定的提示重写为更复杂的版本,以使那些著 名的 AI 系统(例如 chatgpt 和 GPT4)更难处理。但重写的提示必须是合理的,必须是 人类能够理解和响应的。你的重写不能省略#The Give Prompt#:中的表格和代码等非文本 部分。另外,请不要省略#The Give Prompt#中的输入。您应该使用以下方法使给定的提 示复杂化:{}您应该尽量不要让 #Rewriting Prompt# 变得冗长,#Rewriting Prompt# 只能 在 #The Given Prompt# 中添加 10 到 20 个单词。 #重写提示#中不允许出现‘#给定提示# ’、‘#重写提示#’、‘给定提示’和‘重写提示’

**图 15:提示 3.2 节中的 WizardLM 演变以增加查询复杂性和多样性。**

![图 15](articles/a50/images/a50-007.png)

您是信息检索和查询优化方面的专家。您的任务是评估以下查询的质量:

评估查询时,请考虑: 1. **清晰度** – 查询是否明确且易于理解? 2. **特异性** – 它是否包含 足够的细节来检索相关结果? 3. **相关性** – 是否可能产生与用户意图 一致的结果? 4. **完整性** – 它是否提供了所有必要的背景或约束?

**图 16:提示信息 r 基于 LLM 的生成指令质量过滤,如 ela 第 3.3 节中硼酸化。**

![图 16](articles/a50/images/a50-008.png)

[Source page 30]

## Prompt 7: Weather MCP Quality Assessment Prompt

You are an expert evaluator. Given a user query and multiple answers from different MCPs, score each answer on a 0-5 scale.

Scoring Criteria: - 0: Answer is irrelevant, unhelpful, or “I don’t know” - 1: Answer is barely relevant but provides minimal useful information - 2: Answer is somewhat relevant and provides basic information - 3: Answer is relevant and provides good information - 4: Answer is very relevant and provides detailed, useful information - 5: Answer is excellent, comprehensive, and directly addresses the query perfectly

Respond with a JSON object mapping MCP names to scores (0-5 integers only): {“MCP Name”: score, ...}

**Figure 17: Prompt for weather MCP quality assessment using a 0-5 point scale, as discuessed in Section B.1.**

![Figure 17](articles/a50/images/a50-009.png)
