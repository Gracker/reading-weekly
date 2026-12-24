# 几个月里，OpenAI 和 Anthropic 的大模型最高降价 80%。为什么？

先快速过一遍过去几个月里 [OpenAI](https://openai.com/) 和 [Anthropic](https://www.anthropic.com/) 发布重要大语言模型的时间线。下文价格依次是每百万 token 的`输入价 / 输出价 / 缓存读取价`，单位为美元。

<a id="june-26-2026"></a>

### 2026 年 6 月 26 日

OpenAI [发布](https://openai.com/index/previewing-gpt-5-6-sol/)了 GPT-5.6 Sol 和 Luna。Sol 直接接班 GPT 5.5，维持 `$5 / $30 / $0.50` 的原价。Luna 是专门为低成本场景设计的小模型，定价 `$1 / $6 / $0.10`。他们还发布了介于两者之间的 Terra，不过没几个人在意。

<a id="june-30-2026"></a>

### 2026 年 6 月 30 日

Anthropic [发布](https://www.anthropic.com/news/claude-sonnet-5)了 Claude Sonnet 5，说它更接近自家的 Opus 系列，用户评价却有好有坏。值得一提的是，首发价 `$2 / $10 / $0.20` 原本只打算用一阵子，之后要涨。

<a id="july-24-2026"></a>

### 2026 年 7 月 24 日

Anthropic [发布](https://www.anthropic.com/news/claude-opus-5)了 Claude Opus 5。考虑到 Opus 4.5 对编程智能体兴起的[影响](https://minimaxir.com/2026/02/ai-agent-coding/)，这次大版本更新大家等了很久。定价 `$5 / $25 / $0.50`，与 GPT-5.6 Sol 相近。公布的部分跑分居然超过了大得多的 Fable 5，实际用下来，评价就没这么一致了。

<a id="july-30-2026"></a>

### 2026 年 7 月 30 日

OpenAI [宣布](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/) GPT-5.6 Luna 降价 **80%**（？？？），降到 `$0.20 / $1.20 / $0.02`。

![模型与用量图表](images/33.png)

GPT-5.6 Luna 大降价后的模型质量与单任务成本。越靠左上越好。要是 OpenAI 没降这 80%，它就输给 DeepSeek V4 Pro 了。图源：OpenAI。横轴为每项任务的美元成本（对数刻度），纵轴为 Artificial Analysis 智能指数 v4.1 得分。图中称，Luna 只花同等能力模型的一小部分钱就能达到前沿水平。

<a id="august-10-2026"></a>

### 2026 年 8 月 10 日

Anthropic [宣布](https://x.com/claudeai/status/2086891169217122586)，Sonnet 5 临时推出的首发优惠价改为永久定价。

<a id="august-21-2026"></a>

### 2026 年 8 月 21 日

OpenAI [宣布](https://community.openai.com/t/20-price-reduction-for-gpt-5-6-sol-api-codex-credits-and-chatgpt-work/1391726)未来三个月把 GPT-5.6 Sol 降价约 20%（`$4 / $20 / $0.40`）。

<a id="september-1-2026"></a>

### 2026 年 9 月 1 日

Anthropic [发布](https://www.anthropic.com/claude-fable-and-mythos-5-1)了 Fable 5.1，定价 `$10 / $50 / $0.25`。与 6 月发布的 Fable 5（`$10 / $50 / $1`）相比，各项基准成绩全面胜出，缓存读取费还降了 75%。

#### 缓存读取费

用智能体写代码，每一轮都要从缓存里读取之前的整段对话，读缓存占 token 总开销的绝大部分（96% 至 99%）。而且缓存命中率通常在 90% 到 100% 之间，具体取决于推理服务商的基础设施。两者合起来，读缓存降价 75%，用模型的总成本也就跟着降了 70% 到 75%。平常这项费用只在脚注里提一句，影响可真不小！

<a id="september-3-2026"></a>

### 2026 年 9 月 3 日

OpenAI [发布](https://openai.com/index/gpt-6-astra-next-generation-work/)了 GPT-6 Astra，大小和 Fable 5.1 相仿，定价也接近，为 `$10 / $50 / $1`，只是没给那么低的缓存读取价。Astra 的表现确实能跟 Fable 媲美。

<a id="september-22-2026"></a>

### 2026 年 9 月 22 日

OpenAI [发布](https://openai.com/index/introducing-gpt-6-sol-and-luna/)了 GPT-6 Sol，价格低得惊人，`$2 / $10 / $0.20`，比正在限时打折的 GPT-5.6 Sol 输入输出价都低一半！同时发布的 GPT-6 Luna 输入输出价也只有上代的一半（`$0.10 / $0.50 / $0.01`）。

就在同一天，Anthropic [发布](https://www.anthropic.com/claude-opus-5-5)了 Claude Opus 5.5，明说“提供 Opus 5.5 服务所需的算力少于 Opus 5，价格也体现了这一点”。新价格 `$4 / $20 / $0.20` 算下来比 Opus 5 便宜很多。输入输出降价 20%，读缓存降得更多，总成本降了 **40% 至 60%**，模型甚至比 Fable 5.1 还好。（Opus 5.5 我有一肚子话想说，留到另一篇吧。）

<a id="september-29-2026"></a>

### 2026 年 9 月 29 日

结果 GPT-6 Sol 的表现砸了锅。才过一周，OpenAI 就[发布](https://openai.com/index/introducing-gpt-6-1-sol/)了 GPT-6.1 Sol，表现竟能跟 Astra 比肩（我亲自用过，可以证实）。OpenAI 顺手又把缓存价格砍半（`$2 / $10 / $0.10`），跟 Anthropic 一样，读缓存只收输入价的 5%。这个系列累计便宜了 **75%**。

总的看，从 6 月 GPT-5.6 系列发布到现在，这些热门大模型的使用成本直线下跌。一年前我可想不到。通过 [Codex](https://openai.com/codex/) 和 [Claude Code](https://claude.com/product/claude-code) 这类订阅制智能体工具用模型，也能享受降价。更重要的是，看不出它们为了降价在输出质量上偷工减料。

![模型与用量图表](images/69.png)

Vercel 的 AI 模型网关数据也印证了单个 token 越来越便宜，如今只要 2026 年 4 月的 43.3%。可总开销一直在涨，因为模型变好的速度比降价还快！[图源：Vercel](https://vercel.com/blog/ai-gateway-production-index-october-2026)。图中以 2026 年 4 月为 100，到 9 月，用量升至 790.8，支出升至 342.7，单价降至 43.3。

看这条时间线，Anthropic 和 OpenAI 明显你来我往。说两家这几次降价是在回应对方，很合理。不过，要是没点外力，谁会一下把价格砍掉 **80%**？到底怎么回事？

<a id="the-behavioral-economics-of-llms-and-competitor-pricing-pressure"></a>

## 大模型的行为经济学与竞争对手的价格压力

如果每出一个新模型你就拿它跑智能体，大概会发现，除了主观感觉，很难说清它们的区别。去年 11 月智能体用的大模型开始爆发式增长，此后模型越来越像大宗商品。想换个模型跑自己的代码，在 [OpenCode](https://opencode.ai/)、[Zed Agent](https://zed.dev/docs/ai/zed-agent) 这类工具里拨一下开关，或是用 [OpenRouter](https://openrouter.ai/) 换个 API 端点字符串就行，哪还有多少护城河。况且，除了 [Google](https://www.google.com/) 和 [Meta](https://www.meta.com/) 这样的大公司，还有一大群对手能提供[足以替代现有产品的模型](https://en.wikipedia.org/wiki/Substitute_good)，把价格压下来。

说到开放权重模型，再看看 [DeepSeek Flash V4.1](https://openrouter.ai/deepseek/deepseek-v4.1-flash)，最近还出了[更新版 1017](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017)。

![模型与用量图表](images/81.png)

如今想用开放权重模型，大家都会去 OpenRouter。截图取自 2026 年 10 月 24 日。热门榜前五名按 token 用量依次是 DeepSeek V4.1 Flash 1017（30.8 万亿）、DeepSeek V4.1 Flash（18.7 万亿）、MiniMax M3.1 Flash 免费版（13.7 万亿）、GLM 5.3 Flash（12.5 万亿）和 Hy4 preview（8.84 万亿）。

最早的 DeepSeek V4 Flash 0420 于 2026 年 4 月[发布](https://api-docs.deepseek.com/news/news260424/)，凭 `$0.14 / $0.28 / $0.0028` 的价格一下火遍全网，尤其是当时 OpenAI 还没有适合简单任务的小模型。后来发现，关键就在那 `$0.0028`。读缓存只收输入价的 2%，远低于上面 OpenAI 和 Anthropic 的 5% 到 10%，实际用起来比标价看上去还便宜。我猜，7 月 GPT-5.6 Luna 降价 80%，就是冲着这些小型开放权重模型来的。如今新出的 DeepSeek Flash V4.1 1017 跑分大幅领先 DeepSeek Flash V4（得 [45](https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017) 分，按 [Artificial Analysis](https://artificialanalysis.ai/) 指数算，旧版是 [24](https://artificialanalysis.ai/models/deepseek-v4-flash-0420) 分），直接找 DeepSeek 买，价格仍相近，`$0.15 / $0.60 / $0.003`。注意，关键词是“找 DeepSeek 买”。

任何推理服务商都能把自己托管的模型挂到 OpenRouter 上。用户调用 OpenRouter API，请求就会分给其中一家。为了均衡负载，默认哪个可用就发给哪个，开发者也可以在 API 请求里[指定偏好](https://openrouter.ai/docs/guides/routing/provider-selection)，比如“价格最低”。早在 5 月，我就[提过](https://minimaxir.com/2026/05/openrouter-hy3/#llm-economics-in-2026) OpenRouter 上有 13 家不同的服务商托管 DeepSeek V4 Flash。更新后的 1017 版现在有足足 [29 家服务商](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017#providers)。

![模型与用量图表](images/89.png)

DeepSeek V4.1 Flash 1017 的服务商，按缓存读取价排序。截图取自 2026 年 10 月 24 日。表中可比较每百万 token 的输入、输出和缓存读取价，以及延迟和吞吐量。读缓存一项，Decart 折后为 0.00273 美元，DeepInfra 为 0.00294 美元，Cloudflare 和 DeepSeek 均为 0.003 美元。

但要看实际输入成本，也就是把缓存读取价格和命中率放在一起算，许多服务商的价格相差无几。

![模型与用量图表](images/95.png)

各端点的实际成本。[Cloudflare](https://developers.cloudflare.com/workers-ai/)、[DeepInfra](https://deepinfra.com/) 和 DeepSeek 的价差都在 10% 以内。注意，虽然这几家最便宜，合计也只占 token 总量的一小部分。截图取自 2026 年 10 月 24 日。表中依次列出服务商、每百万 token 实际输入和输出价、缓存命中率、一天内的用量份额。DeepSeek、Cloudflare、DeepInfra 三家的实际输入价分别为 0.00800、0.00842、0.00875 美元，命中率为 96.6%、94.4%、95.0%，份额为 28.9%、1.2%、3.6%。

OpenAI 和 Anthropic 得靠更好的模型和开放权重对手拉开差距。目前它们做得不错，尤其是 Opus 5.5，但还得一直做下去，这就是为什么研发要砸几十亿美元。开放权重模型追得很快。就在几天前，[Moonshot AI](https://www.moonshot.ai/) 发布了 [Kimi K3.1 Pro](https://openrouter.ai/moonshotai/kimi-k3.1-pro)，表现接近 Opus 5.5（Kimi 得 [55](https://artificialanalysis.ai/models/kimi-k3-1-pro) 分，Opus 5.5 得 [58](https://artificialanalysis.ai/models/claude-opus-5-5) 分），输入输出只要一半价，读缓存同价（`$2 / $10 / $0.20`）。它的大小和架构与 [Kimi K3](https://openrouter.ai/moonshotai/kimi-k3) 相同，后者已经有二十多家推理服务商托管。所以等 11 月 4 日权重一放出来，预计大多数也会以大致相当的价格支持新版 Kimi K3.1 Pro。值得一提的是，Moonshot AI 自己也加入了降价的热闹，Kimi K3.1 Pro 定价比原先的 Kimi K3（`$3 / $15 / $0.30`）还低。

经常听到高声反对 AI 的人这么说：现在有人故意把 token 价格压低，把大家哄进大模型生态，等价格涨回“一个 token 的真实成本”，免费午餐一结束，AI 鼓吹者就惨了。按这个说法，OpenAI 和 Anthropic 在[亏本引流](https://en.wikipedia.org/wiki/Loss_leader)，就像[2010 年代 Uber 和 Lyft 在网约车行业的做法](https://finance.yahoo.com/news/lyft-adds-more-riders-quarterly-200934413.html)。可跟当年不同，两家公司没形成能独揽整个生态定价权的双寡头，推理行业的门槛也没那么高。只要这么多服务商还能以差不多的价格提供和两家质量相近的模型，切换成本又微乎其微，价格就可能继续往下走。难怪它们都在设法筑起护城河，比如争取[企业客户的长期承诺](https://www.semafor.com/article/08/11/2026/the-gap-is-widening-between-corporate-ai-adopters-and-laggards)，或推出 [OpenAI Dots](https://openai.com/index/introducing-dots/) 和 [Claude Duet](https://claude.com/product/claude-duet) 这样的个人智能助手。

说 token 价格会突然上天，更像是一厢情愿。行为经济学不支持这种说法，过去几个月更好的模型价格大跌的走势也不支持，而且降价的远不止 OpenAI 和 Anthropic。只要规模化运营能让每个 token 的成本低于收入，推理服务商就会互相压价，直到 OpenAI 和 Anthropic 也得跟着降。OpenRouter 上那 29 家服务商没什么理由赔钱跑模型，停掉服务，把算力拿去跑赚钱的模型就好。所谓“一个 token 的真实成本”，说不定最终就落在价格等于边际成本的地方。

说到这儿，OpenAI 和 Anthropic 确实都快上市了，这让降价又多了几个疑点。

<a id="ipo-pumping"></a>

## 给上市造势？

这几次降价的时点很有意思，因为两家都传出即将上市的消息：[OpenAI 在 2027 年，Anthropic 就在一两个月内](https://www.investing.com/news/stock-market-news/exclusiveopenai-seeks-to-accelerate-fundraising-ahead-of-anthropic-ipo-sources-say-4958511)。迄今流出的 [OpenAI](https://arstechnica.com/ai/2026/06/leaked-financial-docs-show-openai-is-losing-billions-of-dollars-a-year/) 和 [Anthropic](https://www.investing.com/news/stock-market-news/exclusiveanthropics-ipo-prospectus-shows-sweeping-ai-vision-surging-costs-4921382) 财务数据都显示，不出所料，两家因为研发和扩规模亏了几十亿美元。不过两份报道都没算上过去几个月智能体调用大模型的爆发式增长。投资人会盯紧这些巨额亏损，要它们拿出扭亏计划。

那为什么要把主要收入来源的价格最多砍掉 80%？要让 S-1 招股书好看，这明明是在反着来！单看推理业务的利润率，情况可能大不相同。有报道说，在一定条件下，每个 token 的利润率[高达 80%](https://news.bloomberglaw.com/artificial-intelligence/anthropic-sees-adjusted-operating-profit-this-quarter-ft-says)。这么大幅度降价之后还剩多少？

就我自己而言，降价确实改变了我在大模型智能体上的消费习惯，不过恐怕不是 OpenAI 和 Anthropic 希望普通客户做的那种改变。GPT-5.6 Sol 还是最强模型时，我每月花 100 美元订 Codex（5 倍额度的 Pro 档），虽然[用量时不时莫名重置](https://minimaxir.com/2026/07/agent-quota-reset/)让我很烦，我还是刚好能用光套餐里的额度。GPT-6.1 Sol 一发布，我发现实际使用成本降了 75%。你猜我干了什么？

![套餐变更确认](images/115.png)

> 确认套餐变更：你的 Pro 100 订阅将保持有效至 2026 年 10 月 7 日，届时转为 ChatGPT Plus，每月 20 美元，从当天开始计费。

同一个模型，同样的额度能干原来 4 倍的活，我就把用量上限调到原来的五分之一。前后差不太多，怎么选还用想吗？

公平地说，跟直接调 API 相比，Claude Code 和 Codex 订阅实在太划算，利润率究竟多少很难说。要是资金紧张，我猜先缩水的会是订阅权益，模型基础定价还得往后排。比如 OpenAI 宣布 GPT-6.1 Sol 的同时，就把 Codex 每月 200 美元那档的[用量额度削减](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers)了 50%，理由是“为了体现我们的模型效率日益提高”。严格说这话没错，但白纸黑字写出来挺逗。

等 Anthropic 的招股书过阵子公开，我可太想看看里面写了什么，尤其是推理业务的利润率。

我也怀疑，OpenAI 和 Anthropic 主动让自家更贵的模型过时，对自己到底有没有好处。Opus 5.5 一个月前发布以来，Fable 5.1 和 GPT-6 Astra 连提都没人提了。Opus 5.5 就有这么好用。

![模型与用量图表](images/125.png)

越靠左上越好。[图源：Anthropic](https://www.anthropic.com/claude-opus-5-5)。Terminal-Bench 4.0 准确率与成本对比：纵轴为得分百分比，横轴为每次尝试的美元成本（对数刻度）。图中比较了 Opus 5.5、Fable 5.1、Opus 5、GPT-6 Astra 和 GPT-5.6 Sol 在不同推理强度下的表现。

我完全预料得到，再过一两周 Fable 5.2 或 GPT-6.1 Astra 就会出来打我的脸。我特别想知道它们打算怎么定价。

往好处想，还有个解释：过去几个月，大模型的基础设施确实进步了。Anthropic 说“提供 Opus 5.5 服务所需的算力少于 Opus 5，价格也体现了这一点”，我信。真要说有什么讽刺的结果，那就是模型用算力更省了，这么多大型数据中心就用不着建了，没准会引发连锁经济危机。不过大概不会走到这一步，毕竟推理只占算力用途的一部分，其他环节还得靠这些数据中心。

总之，这次降价挺奇怪，不过作为用户，我当然没意见！有开放权重模型和第三方推理服务商在，大实验室给模型定价，或是想在生意上耍点别的花招，都得掂量掂量。哪怕 Anthropic 和 OpenAI 上市惨败，两家公司都倒了，大模型和智能体这个行业也不会说没就没。

- **Max Woolf**（@minimaxir）曾在旧金山的 [BuzzFeed](https://www.buzzfeed.com/) 担任高级数据科学家，从事 AI、机器学习工具及开源项目相关工作。Max 的项目由他的 [Patreon](https://www.patreon.com/minimaxir) 赞助者资助。
