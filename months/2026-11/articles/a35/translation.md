# 美国人口普查局与“超级智能”

Simon Willison · 2026年11月2日 · [原文](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence/)  
《阅读精选》编者译，AI 辅助。图下的图译和编注由编者补充。

今天我又想起了[《大企业的 AI 采用率呈下降趋势》](https://www.apolloacademy.com/ai-adoption-rate-trending-down-for-large-companies/)。这是阿波罗全球管理公司在 2025 年 9 月制作的一张图。从美国人口普查局收集的数据看，美国企业采用 AI 的步伐似乎放慢了。当时我用这张图[演示了 GPT-5 如何分析数据](https://simonwillison.net/2025/Sep/9/apollo-ai-adoption/)，又拿它[试了试 Claude 新推出的代码解释器](https://simonwillison.net/2025/Sep/9/claude-code-interpreter/#something-much-harder-recreating-the-ai-adoption-chart)。我决定把数据再跑一遍，看看过去一年有什么变化。结果发现，人口普查局也没逃过[第 14434 号行政令](https://www.whitehouse.gov/presidential-actions/2026/09/inaugurating-the-era-of-super-intelligence/)，就是那道愚蠢透顶的“超级智能”行政令。

#### 先看更新后的图 [#](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence/#first-the-updated-chart)

美国人口普查局每两周开展一次[企业趋势与展望调查](https://www.census.gov/hfp/btos/data)（简称 BTOS）。每次从总共 120 万家企业中选出 20 万家发放问卷。受访企业分组轮换，每组称为一个“样本组”，所以每家企业只需每十二周填一次问卷。

最新数据每隔一周在周四上午 10 点公布。

我用最新数据（2026 年 10 月 22 日公布）重画了 AI 采用率图（[GPT-6 Astra Extra High 对话记录](https://chatgpt.com/share/6ae89e86-8658-83e8-85fd-c4ef2d4f3b89?ogimg=plain)）。新版既补上了过去十二个月的数据，也反映了人口普查局对问卷题目的修改：

![按美国企业规模划分的 AI 使用情况。两段曲线之间的阴影标明问法变了，前后不可比。](images/new.png)

> 图译｜美国企业使用 AI 的情况，按企业规模划分。过去两周内报告使用过 AI 的有雇员企业占比，取截至各期的最近六轮调查平均值。按人口普查局 2026 年 10 月 22 日发布的数据更新。横轴标出 2024 至 2026 年各年的 1、4、7、10 月；纵轴从 0% 到 45%，每格 5 个百分点。
>
> 左段：在生产商品或提供服务时使用 AI。2023 年底各组起点在 3% 至 5% 之间，缓慢升至 2025 年 9 月的 7% 至 13%，雇员至少 250 人的企业最高。阴影：2025 年 11 月问题范围扩大，两段数据不可比。右段：在任一经营职能中使用 AI。2026 年 1 月 25 日已有首个六轮均值，到 2 月，各组均高于旧段，随后稳步上升。按图例顺序，各组雇员人数及曲线末值为：250 人及以上 40.7%，100–249 人 33.5%，50–99 人 27.9%，20–49 人 23.8%，10–19 人 22.1%，5–9 人 21.1%，1–4 人 23.3%。
>
> 来源：美国人口普查局企业趋势与展望调查（BTOS）。企业规模按雇员人数划分。方法：取连续六轮调查估计值的算术平均数，两种问法分开计算，不跨断点衔接。与原图一样，日期取调查所指时段的最后一天。最新一期为 2026 年 10 月 4 日（10 月 5 至 18 日收集数据）。新问法下首个六轮均值对应 2026 年 1 月 25 日。空档包括 2025 年政府停摆期，以及问题范围扩大后等到凑齐六次观测所需的时间。图中未显示调查的不确定性。

这里可以[查看大图](https://static.simonwillison.net/static/2026-11-01/5821A414-FAF6-4E61-B037-952C1FD80D39.png)。

对照一下，这是去年的 AI 采用率图（我用 GPT-5 做的版本）：

![较大企业的 AI 采用率开始下降。各规模企业的曲线从 2023 年 11 月延伸到 2025 年 8 月。](images/old.jpg)

> 图译｜APOLLO（阿波罗）。较大企业的 AI 采用率开始下降。按企业规模划分的 AI 采用率。左右纵轴均为百分比，从 2% 到 14%，每格 1 个百分点；横轴逐月标出 2023 年 11 月至 2025 年 8 月。图例按雇员人数分为 250 人及以上、100–249 人、50–99 人、20–49 人、10–19 人、5–9 人和 1–4 人。各组起点在 3% 至 5% 之间，到 2025 年 8 月总体都有上升。250 人及以上组高于其他组，2025 年 7 月在约 14% 处见顶，到 8 月似乎略有回落，降到 12%。另有几条线也开始往下走，但幅度较小。
>
> 编注：上文括号里是作者的原话，所附图片上有 APOLLO 标识。

2025 年 9 月，问到是否在“生产商品或提供服务”时使用 AI，规模最大的企业（雇员至少 250 人）中约有 12% 回答“是”。

换成“任一经营职能”的新问法后，到 2026 年 2 月，同一规模组的大企业中约有 30% 回答“是”，到 2026 年 10 月，这一比例升到了约 40%。

上图的数据来自[这里可以下载的](https://www.census.gov/hfp/btos/data_downloads)“雇员人数分组”（Employment size class）XLSX 文件。这是[我用的文件副本](https://static.simonwillison.net/static/2026/Employment-Size-Class-Nov-1-2026-copy.xlsx)。

你可以查看[发给企业的问卷](https://www.census.gov/hfp/btos/downloads/BTOS%20Content%20V5%20Core%20Round%203,%204.pdf)。这份 PDF 有 346 KB，这是[我当时保存的副本](https://static.simonwillison.net/static/2026/BTOS-Content-V5-Core-Round-3-4.pdf)。

#### 问题的措辞是怎么变的 [#](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence/#the-changing-language-of-the-questions)

如图所示，2025 年 11 月 17 日，人口普查局对问题作了实质性修改。在此之前，问法是这样的（加粗为我所加）：

> In the last two weeks, did this business use Artificial Intelligence (AI) in **producing goods or services**? (Examples of AI: machine learning, natural language processing, virtual agents, voice recognition, etc.)

> 过去两周内，贵企业是否在**生产商品或提供服务**时使用了人工智能（AI）？（人工智能的例子：机器学习、自然语言处理、虚拟助手、语音识别等。）

2025 年 12 月 3 日，[人口普查局宣布](https://www.census.gov/hfp/btos/downloads/AI%20Question%20Wording%20Updates.pdf)对这个问题作了重大修改。新问题是：

> In the last two weeks, did this business use Artificial Intelligence (AI) in **any of its business functions**? (Examples of AI: machine learning, natural language processing, virtual agents, voice recognition, etc.)

> 过去两周内，贵企业是否在**任何一项经营职能中**使用了人工智能（AI）？（人工智能的例子：机器学习、自然语言处理、虚拟助手、语音识别等。）

不再问“生产商品或提供服务”了，现在问的是“在任何一项经营职能中”！这意味着，11 月 17 日前后对这个问题的回答不能直接比较。

#### 从 2026 年 10 月 19 日起，他们问的是超级智能 [#](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence/#from-october-19-2026-they-ask-about-super-intelligence)

我在最新的 XLSX 文件里找修改后的题目，没找到。找到的却是这个：

> In the last two weeks, did this business **use Super Intelligence or SI** (formerly referred to as Artificial Intelligence or AI) in any of its business functions? (Examples of SI use include: SI-powered data analysis; generative SI for marketing, product design, or coding; virtual SI agents for customer service; SI-powered forecasting or pricing; SI-driven computer vision for quality control, etc.)

> 过去两周内，贵企业是否在任何一项经营职能中**使用了超级智能（SI）**（以前称为人工智能或 AI）？（使用 SI 的例子包括：用 SI 分析数据；用生成式 SI 做营销、设计产品或编写代码；用虚拟 SI 客服代理提供客户服务；用 SI 做预测或定价；用 SI 驱动的计算机视觉做质量控制等。）

[BTOS 的介绍页](https://www.census.gov/hfp/btos/about)解释了事情的来由：

> 从 2026 年 10 月 19 日开始的这轮数据收集起，因[第 14434 号行政令](https://www.whitehouse.gov/presidential-actions/2026/09/inaugurating-the-era-of-super-intelligence/)，[问卷措辞](https://www.census.gov/hfp/btos/downloads/BTOS%20Content%20V5%20Core%20Round%203,%204.pdf)作了更新。

目前的数据仍对应问卷里用“人工智能”的旧问法。首批采用“超级智能”这一措辞的调查结果预计周四公布。

#### 这会影响调查吗？ [#](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence/#is-this-going-to-affect-the-survey-)

显然，有个问题还没有答案：这次改措辞会影响调查结果吗？

填问卷的企业上一次见到这道题，还是十二周前，那时叫的还是 AI。希望新说法不会让他们犯糊涂，尤其是问卷还挺贴心，特意写明了“以前称为人工智能或 AI”。

不过，读到“用 SI 分析数据；用生成式 SI 做营销、设计产品或编写代码；用虚拟 SI 客服代理提供客户服务”，我还是忍不住笑了，实在太荒唐了。

发表于 [2026 年 11 月 2 日](https://simonwillison.net/2026/Nov/2/)下午 1:31 · 欢迎在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅我的通讯](https://simonwillison.net/about/#subscribe)。
