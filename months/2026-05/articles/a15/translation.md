# 我认为 Anthropic 和 OpenAI 已经找到了产品市场匹配

2026 年 5 月 27 日

Anthropic [被强烈传闻](https://techcrunch.com/2026/05/20/anthropic-says-its-about-to-have-its-first-profitable-quarter/)即将迎来第一个盈利的季度。也有[传闻流传](https://www.theinformation.com/newsletters/applied-ai/uber-cto-shows-claude-code-can-blow-ai-budgets)，说一些公司对员工使用大模型带来的账单之高感到意外。我认为这是因为 OpenAI 和 Anthropic 都找到了产品市场匹配（product-market fit）。

- [企业客户现在按 API 价格付费](https://simonwillison.net/2026/May/27/product-market-fit/#enterprise-customers-are-now-paying-api-prices)
- [我认为他们找到了产品市场匹配](https://simonwillison.net/2026/May/27/product-market-fit/#i-think-they-ve-found-product-market-fit)
- [而且他们正在扩招](https://simonwillison.net/2026/May/27/product-market-fit/#and-they-re-ramping-up)
- [围绕这件事的"AI 失败"故事相当单薄](https://simonwillison.net/2026/May/27/product-market-fit/#the-ai-failure-stories-around-this-are-pretty-thin)
- [我们也知道各家实验室花了很多钱](https://simonwillison.net/2026/May/27/product-market-fit/#we-also-know-the-labs-are-spending-a-lot)
- [API 收入正变得不那么重要](https://simonwillison.net/2026/May/27/product-market-fit/#api-revenue-is-becoming-less-important)
- [四月是一个新的拐点](https://simonwillison.net/2026/May/27/product-market-fit/#april-is-a-new-inflection-point)

#### 企业客户现在按 API 价格付费

我目前订阅 Anthropic 每月 100 美元的 Max 套餐和 OpenAI 每月 100 美元的 Pro 套餐。如果你重度使用编码代理，这些套餐简直划算得不可思议。我刚在笔记本上跑了 [ccusage](https://github.com/ryoppippi/ccusage) 工具，估算如果我按 API token 付费，过去 30 天会花多少：

- Anthropic Claude Code：1,199.79 美元
- OpenAI Codex：980.37 美元

也就是说，花 200 美元用到了价值 2,180.16 美元的 token——相当不错！我算是这些工具的中度偏重度用户，但我肯定没有一天 24 小时都在跑代理。

我原本以为大量使用代理的公司也拿到了类似的折扣。结果我发现我在这件事上*错得不能再错*。

我没能追查到确切日期，但在过去六个月里的某个时点，Anthropic 把他们的 Enterprise 套餐（最初在 [2025 年 8 月是"Claude 席位包含足够一个典型工作日使用的额度"](https://www.anthropic.com/news/claude-code-on-team-and-enterprise)）改成了每月每席位 20 美元加按用量计的 API 价格。The Information 关于这次变动的[报道](https://www.theinformation.com/articles/anthropic-changes-pricing-bill-firms-based-ai-use-amid-compute-crunch)日期是 2026 年 4 月 14 日，但其中引述 Anthropic 一位发言人称价格变动发生在 2025 年 11 月。现有客户是在续约时才发现这个变化的。

OpenAI 在 4 月做了类似的价格调整。[Codex 价目卡](https://help.openai.com/en/articles/20001106-codex-rate-card)（[Internet Archive 副本](https://web.archive.org/web/20260519062438/https://help.openai.com/en/articles/20001106-codex-rate-card)）目前写着：

> **注**：2026 年 4 月 2 日，我们更新了 Codex 定价，改为对齐 API token 用量，而不是按消息计费。此变更适用于新的和现有的 Plus、Pro、ChatGPT Business 以及新的 ChatGPT Enterprise 套餐。
>
> 2026 年 4 月 23 日，我们对所有现有的 ChatGPT Enterprise 套餐也做了这一更新，包括 Edu、Health、Gov 和 ChatGPT for Teachers。

这有点难解读，因为他们用"credit"（点数）报价，但据我所知，这些点数成本与那些模型列出的 API token 成本完全对应。

总而言之，截至 2026 年 4 月，OpenAI Codex 和 Anthropic Claude Code/Cowork 的"企业"成本与公开的 API 价格相同。

GPT-5.5（4 月 23 日发布）的 API 价格是 GPT-5.4 的 2 倍。Opus 4.7（4 月 16 日）算上他们的新分词器，价格[约为](https://simonwillison.net/2026/Apr/20/claude-token-counts/) Opus 4.6 的 1.4 倍。

所以 4 月里，两家领先的模型公司都发布了 API 价格更高的新前沿模型，*而且*两家现在都有措施把企业客户（他们往往签一年的合同）锁定在这些 API 价格上，而不是之前的极端折扣。

#### 我认为他们找到了产品市场匹配

为什么突然在定价上动作这么激进？Anthropic 和 OpenAI 都在筹备 IPO，但我怀疑这里有个更重要的因素：我认为他们终于找到了产品市场匹配，就是 Claude Code/Cowork 和 Codex 所代表的编码/通用代理产品。

像 ChatGPT 这样的工具人气极高，但这种高人气难以转化为收入。今年 2 月 [OpenAI 夸口](https://finance.yahoo.com/news/chatgpt-almost-1-billion-weekly-212157499.html)说 ChatGPT 每周活跃用户超过 9 亿，但其中只有 5000 万——5.6%——是付费的消费者订阅者。

每人每月收 10–20 美元是个还行的生意，但你需要 10 到 20 亿订阅者留存四年，才能覆盖[一万亿美元的基础设施投入](https://openai.com/global-affairs/seizing-the-ai-opportunity/)。

而企业每月每用户花 200 美元以上，能让你快得多地到达那里——而且如前所述，作为一个重度用户，我在每家供应商那里的 API 成本已经约每月 1,000 美元了。

编码代理真的改变了一切。这些工具烧掉的 token *多得多*，但也正在迅速成为收入极高的专业人士日常工作的主力工具。目前这主要还是软件工程师，但编码代理是一种能自动化任何"你在电脑上敲命令就能做的事"的工具……所以它们显然适用于范围宽得多的熟练知识工作者。

正如我在[本站详细讨论过的](https://simonwillison.net/tags/november-2025-inflection/)，2025 年 11 月发布的那些模型让代理变得真正有用了。我们已经有六个月来适应这个想法——难怪公司们开始为这项技术花真金白银了。

你或许可以说，ChatGPT 在 2023 年 2 月成为[史上增长最快的消费级应用](https://www.reuters.com/technology/chatgpt-sets-record-fastest-growing-user-base-analyst-note-2023-02-01/)时就已经实现了产品市场匹配……但那时候它肯定没赚到什么真钱。编码代理加上企业定价，标志着这些公司开始赚到*非常*真实的收入。也许甚至够开始覆盖成本了！

#### 而且他们正在扩招

作为企业代理代表这些公司实现了产品市场匹配的进一步证据，看看他们的在招职位。

OpenAI 现在有 [703 个在招职位](https://openai.com/careers/search/)，我大致把其中 229 个（32.6%）归为与企业销售和支持相关——客户经理、"Go To Market"、"前向部署工程师"之类。

Anthropic 有 [390 个在招职位](https://www.anthropic.com/careers/jobs)，其中 105 个（26.9%）在我看来很"企业范"。

颇为讽刺也有趣的是，这些 AI 实验室选了一个对人力需求如此之大的商业模式——企业销售合同没有一大群人是不会自己签下来的！

（这个分析我是用 Claude Code 抓取他们的招聘网站，然后让它用 Datasette 的 [JSON API](https://docs.datasette.io/en/latest/json_api.html) 把数据灌进 Datasette Cloud，再用 [Datasette Agent](https://agent.datasette.io/) 做分析，[导出在这里](https://gist.github.com/simonw/5632d208d76b3c8b34f1fdbaf69eb1b8#agent-4)。吃自己的狗粮！）

#### 围绕这件事的"AI 失败"故事相当单薄

我开始挖这件事，是因为看到[越来越多的](https://news.ycombinator.com/item?id=48287025#48287219)说法，称大公司在拉警报，说他们的 AI 使用成本涨得太高了。

这些说法里被引用最多的那些，在我看来相当被夸大了。

讨论最多的是 Uber，依据是[这篇报道](https://www.theinformation.com/newsletters/applied-ai/uber-cto-shows-claude-code-can-blow-ai-budgets)，其中 CTO Praveen Neppalli Naga 表示 Uber"在 2026 年才过了几个月就花光了全年 AI 预算"，主要归功于 Claude Code。

考虑到 Claude Code 是在 11 月才*真正*变好的，2025 年定下的预算没能预测到 2026 年这个工具的需求，我觉得一点也不奇怪！

Uber 这个故事又被 Uber 的 COO Andrew Macdonald 在 Rapid Response 播客上的评论进一步助推了。我找出了[那段内容](https://www.youtube.com/watch?v=y_mQ6xLcKyc&t=1616s)，里面其实没什么。Andrew 是这么说的：

> 但你有时候会去跟你的资深工程负责人聊，然后说，好吧，上季度我们有 25% 的代码提交是通过 Claude Code 的，有多少原本被砍掉的项目因为这些生产力提升而被移到线上来了？
>
> 这个联系目前还不存在，对吧？我想隐含地可能有更多东西被交付了。但要从这些数字中的一个画出一条线，说"好，现在我们实际上多产出了 25% 有用的面向消费者的功能"——很难。这条线很难画。
>
> [...] 所以如果你实际上没法画出一条直接的线，说明你给用户交付了多少有用的功能和特性，那么这笔交易就更难被证明合理。

不知怎的，这段片段变成了这样的标题：[Uber 的 COO 说，为"堆 token"花的钱越来越难证明合理](https://www.businessinsider.com/uber-coo-andrew-macdonald-ai-token-spending-harder-justify-2026-5)，因为关于 AI 失败的故事有着巨大的市场。

***2026 年 5 月 29 日更新**：根据 [Madison Mills 的建议](https://x.com/MadisonMills22/status/2060343512936186240)，我修改了上面的引文，加上了最后那段以"更难被证明合理"结尾的话——之前我引用的部分停在"很难画"。这里是来自 MacWhisper 的[完整未删节文字稿](https://gist.github.com/simonw/59096a338c82f6f95e40e3d7c7b5bad9)。*

围绕这件事另一个流行的说法是[微软开始取消 Claude Code 许可证](https://www.theverge.com/tech/930447/microsoft-claude-code-discontinued-notepad)，表面上是鼓励自家工程师转而吃自己狗粮去用 Copilot CLI 代理——但 The Verge 的记者 Tom Warren 说，"消息人士告诉我，这个决定同时也是财务上的"，触发点是微软财年 6 月 30 日结束。

我认为这两个故事都支持我的"产品市场匹配"假说。我听过的最好的定价建议是：你的客户应该*倒吸一口凉气*，然后说"行"。Uber 的预算超支和微软的席位取消，看起来就是这种效应在现实中的体现。

#### 我们也知道各家实验室花了很多钱

各大 AI 实验室在训练和推理上都要花掉数十亿美元。可信的数字很难拿到，但我们确实得到了一个关于规模的重要提示，说来奇怪，来自最近的 [SpaceX S-1](https://www.sec.gov/Archives/edgar/data/1181412/000162828026036936/spaceexplorationtechnologi.htm)：

> [...] 2026 年 5 月，我们与 **Anthropic PBC**（"Anthropic"）——一家 AI 研发公益公司——签订了**云服务协议**，涉及**使用 COLOSSUS 和 COLOSSUS II 的计算容量**。根据这些协议，客户**同意每月向我们支付 12.5 亿美元**，直至 2029 年 5 月 [...]

[Anthropic 的公告](https://www.anthropic.com/news/higher-limits-spacex)说，这笔交易意味着他们可以"提高 Claude Code 和 Claude API 的使用上限"，这强烈暗示 Colossus 是被用于推理，而不是模型训练。

Anthropic 已经从其他供应商那里获得了大量算力。他们愿意为仅仅*一个*供应商的额外容量每月花 12.5 亿美元，这暗示了这些推理预算已经变得有多庞大。

#### API 收入正变得不那么重要

过去两年我的印象是，OpenAI 的收入更多来自订阅，而 Anthropic 的收入更多来自 API。

Anthropic 的 API 收入历史上相当依赖少数几个大 API 客户——[2025 年 8 月的这篇 VentureBeat 报道](https://venturebeat.com/ai/anthropic-revenue-tied-to-two-customers-as-ai-pricing-war-threatens-margins)引述"知情人士"称，光是 Cursor 和 GitHub Copilot 就占了该公司当时 40 亿美元收入中的 12 亿。

如今 Anthropic 被传闻在[第二季度达到 109 亿美元](https://www.wsj.com/tech/ai/mind-blowing-growth-is-about-to-propel-anthropic-into-its-first-profitable-quarter-7edbf2f4)，甚至可能首次实现经营盈利。

这种向企业市场的转向表明，实验室们意识到真正的钱在于绕过中间商。Anthropic 的 Claude Code 直接与 Cursor 和 Copilot 竞争。难怪 Cursor 在[投资自己的模型](https://cursor.com/blog/composer-2)！

#### 四月是一个新的拐点

我把 2025 年 11 月称为[十一月拐点](https://simonwillison.net/tags/november-2025-inflection/)，因为那是 GPT-5.1 和 Opus 4.5 加上各自编码代理的 harness 之后变得*好用*的时候——好用到我们花了过去六个月去适应那些能够可靠完成有用工作的代理系统。

我认为 2026 年 4 月是一个新的拐点，这件事在收入上的含义开始落地，受益的是前沿 AI 实验室，同时对大公司的预算产生了实质影响。

等即将到来的 Anthropic 和 OpenAI 的 IPO 的 S-1 文件给我们一些真实的、经审计的数字时，我们就能确切知道这个时刻到底有多真实。
