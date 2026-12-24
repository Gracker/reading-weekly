# Kimi K3.1 Pro 登场

2026 年 10 月 23 日 · 链接博客

**[Kimi K3.1 Pro 登场](https://www.kimi.ai/blog/kimi-k3-1-pro)**（[消息来自 Hacker News](https://news.ycombinator.com/item?id=50212065 "Hacker News")）。Kimi API 今天上线了 Kimi K3.1 Pro。权重还没开放，不过月之暗面承诺「最迟于 2026 年 11 月 4 日公布完整模型权重」。

他们还提供「Highspeed」高速版，速度是普通版的 2 至 3 倍，价格翻倍（输入 token 命中缓存时除外，这部分价格不变）。

按[美元计价](https://platform.kimi.ai/docs/pricing/chat)，每百万 token 输入 2.00 美元，输出 10 美元，跟 GPT-6.1 Sol 一样，是 Claude Opus 5.5 的一半。

按月之暗面自己的基准测试，Kimi 与 Opus 5.5 和 GPT-6 Astra 大致打平，有几项领先，另一些相差不远。

Artificial Analysis [给 Kimi 打了 55 分](https://artificialanalysis.ai/models/kimi-k3-1-pro)，超过 Claude Fable 5.1、GPT-6 Astra 和 Gemini 4 Argon（都是 53 分），仅次于 Claude Opus 5.5（58 分）。

跟前沿模型同场较量，（即将）开放权重的模型还是头一回拿到这么高的分数。

我通过 [Moonshot API](https://platform.kimi.ai/docs/get-your-api-key) 试了试，用的是[llm openai endpoint](https://llm.datasette.io/en/stable/other-models.html#openai-endpoint) 命令。这个命令是我 8 月份加到 [LLM 0.32](https://llm.datasette.io/en/stable/changelog.html#v0-32) 里的：

```
llm openai endpoint \
  https://api.moonshot.ai/v1 \
  --key kimi \
  -m kimi-k3.1-pro \
  "Generate an SVG of a pelican riding a bicycle" \
  --responses \
  -o reasoning_effort low \
  > kimi-k3.1-pro-pelican-low.stdout.txt \
  2> kimi-k3.1-pro-pelican-low.stderr.txt
```

`llm openai endpoint` 可以把提示词发给任何兼容 OpenAI 的端点，但不会记录结果，所以我加了几项，把标准输出和标准错误输出（推理轨迹）分别存下来。

Kimi K3.1 Pro 支持 low、medium 和 max 三档推理强度。这是我分别让它画的[几只鹈鹕](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F9b7181492209387da1d4f53002f26663)。下面这只是 max 档画的：

[![画得挺像样。脚踩着踏板，车架不错，鸟嘴也好看。可两条腿都在车架同一侧。](images/42.png)](https://static.simonwillison.net/static/2026-10-23/image-2.png)

画得挺像样。脚踩着踏板，车架不错，鸟嘴也好看。可两条腿都在车架同一侧。

为了比较，我又用同样的三档推理强度，让 [Kimi K3 重新画了一组鹈鹕](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2Feba9a4283c9e94cbbb5325902a3921a8)。

发表于 [2026 年 10 月 23 日](https://simonwillison.net/2026/Oct/23/) 晚上 7:40
