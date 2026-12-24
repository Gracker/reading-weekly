## Claude Haiku 5.5

2026 年 10 月 7 日

如[先前预告](https://simonwillison.net/2026/Sep/28/claude-sonnet-5-5/)，Anthropic 推出了速度快、价格低的新模型：[Claude Haiku 5.5 登场](https://www.anthropic.com/claude-haiku-5-5)。

上一代 Haiku 4.5 已经明显跟不上了。它是[将近一年前](https://simonwillison.net/2025/Oct/15/claude-haiku-45/)发布的，每百万输入 token 收 1 美元，每百万输出 token 收 5 美元。即便在当时也算贵的，足足是 OpenAI 上个月发布的 [GPT-6 Luna](https://simonwillison.net/2026/Sep/22/opus-and-sol-and-luna/#gpt-6-sol-and-luna-are-half-the-price-of-their-gpt-5-6-equivalents) 的 10 倍。

在 10 万 token 以内，新 Haiku 和 GPT-6 Luna 的价格完全一样，每百万输入、输出 token 分别收 0.10 和 0.50 美元。超过 10 万 token，价格就涨到原来的 5 倍，分别为 0.50 和 2.50 美元。Luna 到 27.2 万 token 也会涨价，但只涨到 0.20 和 0.75 美元。

Haiku 5.5 还换了个对用户不那么划算的分词器。我用自己做的 [Claude Token Counter](https://tools.simonwillison.net/claude-token-counter) 一看，同一条长提示，Haiku 5.5 算出的 token 数约为 Haiku 4.5 的 1.25 倍。这也算变相涨价了。

如果你的任务能控制在 10 万 token 以内，Haiku 和 Luna 同价，公布的基准测试分数还更高。超过 10 万 token，Luna 看起来就划算得多了。

[最新版 llm-anthropic](https://github.com/simonw/llm-anthropic/releases/tag/0.30) 终于解决了一个麻烦：我不用每出一个新模型就发一版插件了。我是这样测试新模型的：

```
llm install -U llm-anthropic
llm anthropic refresh
llm -m claude-haiku-5.5 "Generate an SVG of a pelican riding a bicycle" -o thinking_effort low
```

#### 鹈鹕 [#](https://simonwillison.net/2026/Oct/7/claude-haiku-5-5/#pelicans)

这里是 [low、medium、high、xhigh 和 max 五档画出的鹈鹕](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F485dfa24b4efa1267ee2d0911594fb81)。新 Haiku 不允许关闭推理，默认用 `medium`。只要高于 `low`，我拿到的图里自行车架就画得挺好。[低档那只鹈鹕](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F485dfa24b4efa1267ee2d0911594fb81#response)花了 0.0936 美分，用时 7 秒。

下面这只用 `max` 档画的鹈鹕（[推理记录](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F485dfa24b4efa1267ee2d0911594fb81#reasoning-3)开头就是「这是那道经典的鹈鹕骑自行车 SVG 测试题……」）花了 5 分 9 秒才生成，可我也只花了 [3.3826 美分](https://www.llm-prices.com/#it=27&ot=67647&sel=claude-haiku-5.5)：

![扁平矢量画：戴红帽的白鹈鹕骑着深灰色自行车，从左向右穿过绿草地。橙色长腿踩着橙色踏板，灰翅膀前伸握住弯车把，黄橙色的大嘴和鼓起的橙色喉囊朝前。身后有白色速度线，渐变蓝天上有一轮带淡淡光晕的黄太阳和两朵白云。](images/haiku-5.5-max.webp)

（既然从推理记录看得出它认得这道测试题，那就来看看这道：[生成一幅 SVG，画一只穿着渔网连裤袜的犰狳在火星上乱穿马路，用 xhigh 档](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F375ae4f2bb68999976b8da50548c788d#response)。我还拿同一道题试了[最近的其他几个模型](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F18c9f7fc3b3705cf88514cb9170ec246)。[这道题的来历见这里](https://news.ycombinator.com/item?id=49977979#49982139)。）

对比一下，这是我[一年前](https://simonwillison.net/2025/Oct/15/claude-haiku-45/)让 Haiku 4.5 画的鹈鹕（花了 [0.7583 美分](https://www.llm-prices.com/#it=18&ot=1513&ic=1&oc=5)，Haiku 4.5 不支持调节推理档位）。它画鹈鹕可真是_糟透了_：

![Haiku 4.5 的描述：一幅俏皮的插画，圆滚滚的浅褐色小鸟长着粉色的嘴、橙色的腿，骑着自行车，背景是蓝天绿草。](images/claude-haiku-4.5-pelican.jpg)

#### 还有一份给订户的丰厚 API 额度 [#](https://simonwillison.net/2026/Oct/7/claude-haiku-5-5/#api-credits)

除了 Haiku 5.5，Anthropic 今天还宣布将 Sonnet 5.5 读取缓存的价格减半。他们也给订阅套餐加了 API 额度：

> 第二，本周我们会给**所有 Max 和 Team 订户发放新的月度 API 额度，供大家在 Claude Platform 上使用**。Max 5x 用户每月有 100 美元，Max 20x 用户有 200 美元，Team 订户最多有 500 美元，由团队用户共享。

领取起来简单得让人开心：打开[设置 → 账单](https://claude.ai/new#settings/billing)，选好每月接收额度的 API 组织就行：

![设置对话框，右上角有关闭按钮。分枝植物图标旁是 Max 套餐和 API 额度。](images/claude-credits.webp)

图中文字：设置。常规、账户、隐私、账单（已选）、用量、功能、记忆、设计系统（标签只显示到「Design sys」）。Max 套餐，用量为 Pro 的 20 倍。订阅将于 2026 年 11 月 2 日自动续订。调整套餐。API 额度（新）：你的 Max 20x 套餐每月含 200 美元 API 额度。关联一个 API 组织即可开始领取额度。关联组织。

API 额度恰好抵得上订阅费。这可真大方，订户用起 API 来容易多了。Anthropic 还允许你关掉 API 自动充值，这样一来，「余额用完时，API 请求就会停止」。要是你打算用光这笔 API 额度，又[不想收到账单时吓一跳](https://simonwillison.net/2026/Oct/3/default-hard-budget-caps/)，这正合你意。

注意，每月的额度[不会结转](https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-and-team-plans#h_dfc1659cee)，用不完就作废了。

OpenAI 仍然允许你用 Codex 订阅来满足个人的 API 调用需求。对大量使用 API 的人来说，那样更划算。这回的新额度方案至少缩小了一点差距。

发布于 [2026 年 10 月 7 日](https://simonwillison.net/2026/Oct/7/)晚 8:56 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅我的通讯](https://simonwillison.net/about/#subscribe)。
