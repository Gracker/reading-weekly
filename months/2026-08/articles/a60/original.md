# Introducing Gemini 3.7 Flash

*Tulsee Doshi — Senior Director, Product Management, on behalf of the Gemini team · 2026-08-13 · 11 min read*

![Gemini 3.7 Flash 标题图](articles/a60/images/a60-001.webp)

Today, we’re building on the progress of our widely used Flash series by introducing Gemini 3.7 Flash, our most intelligent workhorse model yet for coding and agents.

This release comes just three weeks after [Gemini 3.6 Flash](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-6-flash-3-5-flash-lite-3-5-flash-cyber/), and is a direct result of developer feedback and algorithmic innovations that we look forward to bringing to future models. 3.7 Flash delivers substantial improvements across software engineering, knowledge work, and web development workflows — with an introductory price of half the original 3.6 Flash cost per million tokens.

## Better intelligence for complex workflows

![原页基准图表：生产级代码质量](articles/a60/images/a60-002.webp)

![原页基准图表：长程软件工程](articles/a60/images/a60-003.webp)

![原页基准图表：Web 开发](articles/a60/images/a60-004.webp)

![原页基准图表：Expert PDF 文档理解](articles/a60/images/a60-005.webp)

![原页基准图表：企业级工作流自动化](articles/a60/images/a60-006.webp)

3.7 Flash shows strong gains over 3.6 Flash in coding tasks like debugging and issue resolution. It also achieves higher first-pass code accuracy and has improved performance in generating production-ready code as seen in [FrontierCode 1.1 Main](https://cognition.com/frontiercode) (43.6% vs 34.4%) and [DeepSWE v1.1](https://deepswe.datacurve.ai/) (65.3% vs 49.0%).

In web development, 3.7 Flash generates more functional layouts and feature-complete apps in fewer prompts. For UI generation, the model shows high design adherence and parity based on a reference input, whether it’s a screenshot, an image, or a full design system. It outperforms 3.6 Flash on Arena.ai’s [WebDev Arena](https://arena.ai/leaderboard/code/webdev) with an Elo score of 1588 vs 1538.

For knowledge-dense fields like finance, law, and biosciences, 3.7 Flash delivers improved reasoning and accuracy. It significantly outperforms 3.6 Flash on the GDP.pdf benchmark (34.0% vs 22.0%), an eval for testing a model’s ability to process complex documents. It also surpasses 3.6 Flash in [AutomationBench](https://zapier.com/blog/introducing-automationbench/), demonstrating it can more effectively complete real-world business workflows (30.4% vs 17.0%).

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

From a simple text prompt to a fully playable 3D game. We used Gemini 3.7 Flash combined with Nano Banana to dynamically generate characters, items, and textures in real-time.

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

Stunning, interactive landing pages generated in a single shot. We used Gemini 3.7 Flash to orchestrate sub-agents, using Gemini Omni to create smooth, interactive parallax components.

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

A robotics model getting trained with Gemini 3.7 Flash using multimodal understanding in a 3 agent graph loop that helps the robot learn faster.

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

From a static PDF to an interactive data story. Watch how complex annual reports are transformed into engaging web experiences complete with live charts and aggregated insights.

## Better developer experience and price

Gemini 3.7 Flash delivers a noticeably improved developer experience over 3.6 Flash. It better adapts to roadblocks, clarifies intent when needed, and follows instructions with greater fidelity. It thinks more diligently, putting in more effort into multi-step planning and tool calls. A more disciplined execution means less manual oversight and fewer retries across engineering workflows.

3.7 Flash is available through the end of the year at an introductory price  of $0.75/1M input tokens and $3.75/1M output tokens. This price combined with the enhanced model performance enables developers and customers to scale production-ready agents cost effectively.

![性能与成本对比图](articles/a60/images/a60-007.webp)

Early customer feedback is highlighting 3.7 Flash’s performance and precision, achieving results that are significantly better than 3.6 Flash at a low cost.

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

## Improving Gemini Spark with 3.7 Flash

Gemini Spark, available to Google AI Pro and Ultra subscribers in over [160 countries](https://support.google.com/gemini/answer/17094507?hl=en&co=GENIE.Platform%3DAndroid&sjid=2353166824601345951-NA#:~:text=Available%20wherever%20Gemini%20Apps%20are%20supported%2C%20except%20in%20the%20European%20Economic%20Area%2C%20Nigeria%2C%20Switzerland%2C%20and%20the%20United%20Kingdom), will be using Gemini 3.7 Flash starting today. We launched Spark at I/O as your personal AI agent that runs 24/7, taking action on your behalf while under your direction. This model update makes Spark more efficient for knowledge work with improved tool use for Google Workspace apps, delivering improved accuracy and output quality for complex, multi-skill workflows.

（原页此处为嵌入视频，未随剪藏保存，未本地化。）

With 3.7 Flash, Gemini Spark can turn ideas into action more efficiently by consolidating files, drafting emails, and updating status documents.

## Built with safety in mind

We continually work to improve the coverage and robustness of [Frontier Safety safeguards](https://deepmind.google/frontier-safety/). Gemini 3.7 Flash is shipping with updated safeguards against misuse in the domains of Chemical, Biological, Radiological, and Nuclear (CBRN) and cyber offense, while enabling beneficial use cases, in accordance with [our approach to bioresilience](https://deepmind.google/blog/our-approach-to-bioresilience/) and our [cyber program](https://deepmind.google/blog/introducing-gemini-3-5-flash-cyber/).

For more information, see the 3.7 Flash [model card](https://deepmind.google/models/model-cards/gemini-3-7-flash).

## Try it today

-   **Developers**: Explore agent-first workflows in [Google Antigravity](https://antigravity.google/) or start building today in the Gemini API via [Google AI Studio](https://ai.dev/prompts/new_chat?model=gemini-3.7-flash) and [Android Studio](https://developer.android.com/studio). Get started with our [developer guide](https://ai.google.dev/gemini-api/docs/latest-model).

-   **Enterprises**: Access 3.7 Flash in [Gemini Enterprise Agent Platform](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/gemini-3.7-flash) and the [Gemini Enterprise](https://cloud.google.com/gemini-enterprise?e=48754805) app.

-   **Individuals**: Available via Spark, your 24/7 personal agent in the Gemini app for Google AI Pro and Ultra subscribers in [supported countries](https://support.google.com/gemini/answer/17094507?hl=en&co=GENIE.Platform%3DAndroid&sjid=2353166824601345951-NA#:~:text=Available%20wherever%20Gemini%20Apps%20are%20supported%2C%20except%20in%20the%20European%20Economic%20Area%2C%20Nigeria%2C%20Switzerland%2C%20and%20the%20United%20Kingdom).

## Detailed benchmarks

（原页此处为 11 张客户引言图：Box、Browser Use、Cartwheel、emergent、Harvey、Hebbia、LangChain、Nunu.ai、Open Code、Pydantic、Stanford Department of Biology。）

![Gemini 3.7 Flash 详细基准表](articles/a60/images/a60-019.webp)

](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-3-7-flash__evals__benchmarks-table__2x.original.png)
