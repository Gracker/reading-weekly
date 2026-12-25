# GPT‑6.2 Astra 与 GPT‑6.2 Sol

2026 年 11 月 17 日，链接日志

**[GPT‑6.2 Astra 与 GPT‑6.2 Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)**。OpenAI：

> 我们推出 GPT‑6.2 Astra，面向你最难项目的新前沿模型，以及 GPT‑6.2 Sol，面向日常工作的高效、通用模型。

API 里的名字是 `gpt-6.2-astra` 和 `gpt-6.2-sol`。我发布了支持这两个新模型的 [LLM 0.38](https://llm.datasette.io/en/stable/changelog.html#v0-38)。

6.2 Astra 的价格是 6 Astra 的 80%：输入每百万 token 8 美元，输出 40 美元，和 Claude Fable 5.2 一样（Fable 5.2 也是前代的 80%）。6 Astra 和 Fable 5 都是 10 美元 / 50 美元。缓存价的折扣更大：旧模型每百万 1 美元，新的是 0.40 美元。对跑得比较久的代理会话，这是好消息。

GPT-6.2 Sol 仍是 2 美元 / 10 美元，和 6.1 Sol、6 Sol 相同，是 GPT-5.6 Sol（4 美元 / 20 美元）的一半。

鹈鹕在这里：[GPT-6.2 Sol](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2Fa940cc2750162ac9edf0ddf881067b83)，[GPT-6.2 Astra](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2Ffe836e13c90c00233c9e9e499a941805)。6.2 Astra 的 max 鹈鹕是这样：

![自行车不错，鹈鹕也不错。一只翅膀搭在车把上，还带着手指；另一只翅膀在身后。脚在车架正确的一侧。渐变好看。喉囊和钩状的喙都清楚。](images/astra-6-2-max.webp)

[完整对照网格在这里](https://static.simonwillison.net/static/2026/openai-pelicans-november-2026.html)。high、xhigh、max 的鹈鹕，和先前的 Sol、Astra 放在一起是这样：

![四个模型、三种力度下的鹈鹕骑自行车对照。](images/gpt-6-2-grid.webp)

十二张淡彩比较四个模型在三种力度下画鹈鹕骑自行车。十二张都认得出鹈鹕和自行车。最清楚的差别在羽毛细节，以及这只鸟掌舵、蹬车有多像那么回事。gpt-6.2-astra 的 Max 最细（88.71 美分），羽毛有层次，红围巾向后飘，一只翅膀搭在车把上。Xhigh（17.70 美分）加了一顶绿帽子，海边背景还在。High（11.55 美分）简化了羽毛，骑行姿势仍然清楚。gpt-6.2-sol 在 Max（13.69 美分）和 Xhigh（6.74 美分）都有说得过去的蹬车姿势，一只脚比另一只高，一只翅膀向前伸。High（2.41 美分）时鸟坐得更低，车把更难分辨。gpt-6-astra 的 Max（63.21 美分）给了鸟一只长翅膀，顺着车把的弧度。Xhigh（33.85 美分）两腿弯曲，踩在踏板上。High（18.37 美分）一条腿几乎垂直向下，姿势显得更僵。gpt-6.1-sol 在 Max（13.48 美分）和 Xhigh（5.39 美分）用的几乎是同一只长脖子的鸟，翅膀搭在车把上。High（3.66 美分）时鸟把翅膀收在身边，看上去像在放手骑。

图中从左到右四列是 gpt-6.2-astra、gpt-6.2-sol、gpt-6-astra、gpt-6.1-sol，标价为每百万 token 输入 8 美元 / 输出 40 美元、2 / 10、10 / 50、2 / 10。三行力度是 MAX、XHIGH、HIGH。各格美分价格见上段。

我还用最近这条基准提示，在 Codex CLI 里以 Ultra 力度跑了这两个模型：

> `Make a three js animation where yonkers stands up as a big mech (cool stand up motion) and stomps around manhattan and queens and Brooklyn, use openstreetmap mapping data`

做一段 three.js 动画：扬克斯站起来，变成一台大型机甲（站起来的动作要酷），在曼哈顿、皇后区和布鲁克林踩来踩去，使用 OpenStreetMap 的地图数据。

[Sol 在这里](https://static.simonwillison.net/static/2026/yonkers-gpt-6.2-sol-ultra/index.html)，[Astra 在这里](https://static.simonwillison.net/static/2026/yonkers-gpt-6.2-astra-ultra/index.html)。两版都没有把扬克斯变形成大型机甲这件事做得够好，至少跟 [Claude Fable 5.2](https://tools.simonwillison.net/yonkers-rises)、[Gemini 4 Carbon](https://static.simonwillison.net/static/2026/yonkers-mech-standalone.html) 比起来不够。

这段视频把 Astra 和 Sol 的动画同时播出来：

<video src="images/yonkers-astra-sol-20s-largest.mp4" controls poster="images/yonkers-astra-sol-20s.webp"></video>

画面上下分屏。上方标着 GPT-6.2 Astra，下方标着 GPT-6.2 Sol。片头和约 19 秒处两个标签都在。2 秒处，上方是小型机甲和一块地图，下方是更大的灰色机甲，肩上有建筑。署名是 OpenFreeMap、OpenMapTiles 和 OpenStreetMap 贡献者。

这段视频是我在 Codex 桌面应用里用 GPT-6.2 Astra（Ultra）生成的，提示是：

> `https://static.simonwillison.net/static/2026/yonkers-gpt-6.2-astra-ultra/index.html and https://static.simonwillison.net/static/2026/yonkers-gpt-6.2-sol-ultra/index.html  are two videos of the same thing by two different models`

> `I need a video of the first 10 seconds where the top half of the video plays the first and the bottom half plays the second`

> `I need an overlaid label of "GPT-6.2 Astra" on the top half and "GPT-6.2 Sol" on the bottom half. These labels should be tastefully positioned.`

> `Make the video square and 2000x2000 pixels`

这两个链接是两个模型做的同一件事的两段视频。我要前 10 秒：上半播第一段，下半播第二段。上半叠上「GPT-6.2 Astra」，下半叠上「GPT-6.2 Sol」，标签位置要得体。视频做成正方形，2000×2000 像素。

后来又说：

> `OK make it 20s`

好，改成 20 秒。

[导出的对话记录在这里](https://gist.github.com/simonw/6b44c588a1321b60799dbbfd13db6d23)。

眼下围绕这些新模型的议论不一。Astra 6.2 在各项基准上还没有 Fable 5.2 那么高，我也看到一些抱怨，说它的说话方式会让人摸不着头脑。Theo Browne 的[评论](https://twitter.com/theo/status/2122760447103484410)是他在发布前写给 OpenAI 的反馈信，里面有个有用的例子：

> 这个模型做长任务时，能拉起很多子代理，也管得挺好。接着它会突然问你一些古怪的内部实现细节，那种废话你在任何情况下都不可能看懂，更不可能拿主意。
>
> 我发了「/goal make a new level for Outer Wilds」。两小时后，它「卡住」了，因为它想问我：「r24 的 reviewer 是把片段写到 24_g521.mp4，还是 24_p11.mp4？」

发布于 [2026 年 11 月 17 日](https://simonwillison.net/2026/Nov/17/) 晚上 10:38。
