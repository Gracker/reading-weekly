# 推出 Gemini 3.7 Flash

*Tulsee Doshi —— 产品管理高级总监，代表 Gemini 团队 · 2026-08-13 · 阅读时长 11 分钟*

![Gemini 3.7 Flash 标题图](articles/a60/images/a60-001.webp)

今天，我们在被广泛使用的 Flash 系列已有的进展之上，推出 Gemini 3.7 Flash——它是我们迄今面向编程与 agent 最聪明的「主力」模型。

这次发布距 [Gemini 3.6 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/) 才三周，是开发者反馈与算法创新的直接结果，我们期待把这些创新带到后续模型上。3.7 Flash 在软件工程、知识工作和 Web 开发流程上都有实质提升——引入期定价为每百万 token 仅为 3.6 Flash 原价的一半。

## 为复杂工作流带来更强的智能

![原页基准图表：生产级代码质量](articles/a60/images/a60-002.webp)

![原页基准图表：长程软件工程](articles/a60/images/a60-003.webp)

![原页基准图表：Web 开发](articles/a60/images/a60-004.webp)

![原页基准图表：Expert PDF 文档理解](articles/a60/images/a60-005.webp)

![原页基准图表：企业级工作流自动化](articles/a60/images/a60-006.webp)

3.7 Flash 在调试、问题定位这类编程任务上比 3.6 Flash 有明显进步。它的一次通过率更高，生成可用于生产的代码的能力也有所提升，见 [FrontierCode 1.1 Main](https://cognition.com/frontiercode)（43.6% 对 34.4%）与 [DeepSWE v1.1](https://deepswe.datacurve.ai/)（65.3% 对 49.0%）。

在 Web 开发方面，3.7 Flash 用更少的提示词就能生成更可用的布局与功能更完整的应用。在 UI 生成上，无论是截图、图片还是整套设计系统作为参考输入，模型都表现出较高的设计遵循度与一致性。它在 Arena.ai 的 [WebDev Arena](https://arena.ai/leaderboard/code/webdev) 上超过 3.6 Flash，Elo 为 1588 对 1538。

在金融、法律、生物科学这类知识密集的领域，3.7 Flash 的推理与准确性都有提升。在用于测试模型处理复杂文档能力的 GDP.pdf 基准上，它明显超过 3.6 Flash（34.0% 对 22.0%）；在 [AutomationBench](https://zapier.com/blog/introducing-automationbench/) 上也胜过 3.6 Flash，说明它能更有效地完成真实业务工作流（30.4% 对 17.0%）。

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

从一句简单的文本提示词到一个可完整游玩的 3D 游戏。我们用 Gemini 3.7 Flash 配合 Nano Banana 实时动态生成角色、道具与贴图。

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

一次成型的、漂亮的交互式落地页。我们用 Gemini 3.7 Flash 编排子 agent，用 Gemini Omni 生成平滑的交互式视差组件。

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

一个机器人模型在 3 个 agent 构成的图环里用 Gemini 3.7 Flash 做多模态理解的训练，帮助机器人学得更快。

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

从静态 PDF 到交互式数据故事。看复杂的年度报告如何被转换成带实时图表与聚合洞察的网页体验。

## 更好的开发者体验与价格

Gemini 3.7 Flash 的开发者体验比 3.6 Flash 有明显改进。它更善于应对卡点，需要时能澄清意图，也更忠实地遵循指令。它思考得更卖力，在多步规划与工具调用上投入更多。执行更有纪律，意味着工程流程中更少的人工盯守与更少的重试。

3.7 Flash 在年底前以引入期价格提供：每百万输入 token $0.75，每百万输出 token $3.75。这个价格加上增强的模型性能，让开发者和客户能高性价比地规模化部署可用于生产的 agent。

![性能与成本对比图](articles/a60/images/a60-007.webp)

早期客户反馈肯定了 3.7 Flash 的性能与精度，在低成本下取得了明显优于 3.6 Flash 的结果。

![客户引言：Box](articles/a60/images/a60-008.webp)

![客户引言：Browser Use](articles/a60/images/a60-009.webp)

![客户引言：Cartwheel](articles/a60/images/a60-010.webp)

![客户引言：emergent](articles/a60/images/a60-011.webp)

![客户引言：Harvey](articles/a60/images/a60-012.webp)

![客户引言：Hebbia](articles/a60/images/a60-013.webp)

![客户引言：LangChain](articles/a60/images/a60-014.webp)

![客户引言：Nunu.ai](articles/a60/images/a60-015.webp)

![客户引言：Open Code](articles/a60/images/a60-016.webp)

![客户引言：Pydantic](articles/a60/images/a60-017.webp)

![客户引言：Stanford Department of Biology](articles/a60/images/a60-018.webp)

## 用 3.7 Flash 改进 Gemini Spark

Gemini Spark 现已在超过 [160 个国家](https://support.google.com/gemini/answer/17094507?hl=en&co=GENIE.Platform%3DAndroid&sjid=2353166824601345951-NA#:~:text=Available%20wherever%20Gemini%20Apps%20are%20supported%2C%20except%20in%20the%20European%20Economic%20Area%2C%20Nigeria%2C%20Switzerland%2C%20and%20the%20United%20Kingdom)向 Google AI Pro 和 Ultra 订阅者提供，从今天起将改用 Gemini 3.7 Flash。我们在 I/O 上发布了 Spark，它是你的个人 AI agent，7×24 在你的指挥下替你行动。这次模型更新让 Spark 在知识工作上更高效，改进了对 Google Workspace 应用的调用，为复杂的多技能工作流带来更高的准确性和输出质量。

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

有了 3.7 Flash，Gemini Spark 能更高效地把想法变成行动：汇总文件、起草邮件、更新状态文档。

## 安全方面的考量

我们持续改进 [Frontier Safety 防护](https://deepmind.google/frontier-safety/)的覆盖面与稳健性。Gemini 3.7 Flash 随附针对化学、生物、放射性、核（CBRN）与网络攻击领域滥用的更新防护，同时按我们的[生物韧性思路](https://deepmind.google/blog/our-approach-to-bioresilience/)与[网络安全项目](https://deepmind.google/blog/introducing-gemini-3-5-flash-cyber/)保留有益的用例。

更多信息见 3.7 Flash 的[模型卡](https://deepmind.google/models/model-cards/gemini-3-7-flash)。

## 立即体验

-   **开发者**：在 [Google Antigravity](https://antigravity.google/) 里探索 agent 优先的工作流，或今天就通过 [Google AI Studio](https://ai.dev/prompts/new_chat?model=gemini-3.7-flash) 与 [Android Studio](https://developer.android.com/studio) 在 Gemini API 上开始构建。可以从[开发者指南](https://ai.google.dev/gemini-api/docs/latest-model)入手。

-   **企业**：在 [Gemini Enterprise Agent Platform](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3.7-flash) 与 [Gemini Enterprise](https://cloud.google.com/gemini-enterprise?e=48754805) 应用中使用 3.7 Flash。

-   **个人**：在[支持的国家](https://support.google.com/gemini/answer/17094507?hl=en&co=GENIE.Platform%3DAndroid&sjid=2353166824601345951-NA#:~:text=Available%20wherever%20Gemini%20Apps%20are%20supported%2C%20except%20in%20the%20European%20Economic%20Area%2C%20Nigeria%2C%20Switzerland%2C%20and%20the%20United%20Kingdom)通过 Gemini 应用里的 7×24 个人 agent Spark 使用，面向 Google AI Pro 和 Ultra 订阅者。

## 详细基准

![Gemini 3.7 Flash 详细基准表](articles/a60/images/a60-019.webp)
