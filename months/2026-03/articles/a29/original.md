# 让OpenClaw帮你盯109个信息源，每天自动出日报

![](images/a29-001.png)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

图 01 可见文字转写

📰 今日 AI 新闻快报  
2026-03-01

🔥 OpenAI 与五角大楼达成协议，在机密网络中部署 AI 模型  
来源：Bloomberg / New York Times | 时间：23小时前  
在特朗普下令联邦机构停止使用 Anthropic 的 AI 技术后数小时，OpenAI CEO Sam Altman 宣布与美国国防部达成协议。  
链接：https://www.bloomberg.com/news/articles/2026-02-28/openai-reaches-agreement-with-pentagon-to-deploy-ai-models

🔥 AI 已经升级，但没有任何护栏  
来源：CNBC | 时间：13小时前  
CNBC 深度报道 AI 驱动的市场崩盘、政治斗争，以及这场比任何人都能监管的更快的竞赛。  
链接：https://www.cnbc.com/2026/02/28/ai-selloff-politics-agents.html

🔥 改变一切的一周  
来源：CNN / Yahoo Finance | 时间：18小时前  
科技界本周掀起巨浪，从宣布大规模裁员到重新点燃让投资者惊慌的颠覆性恐惧。  
链接：https://www.cnn.com/2026/02/28/business/ai-week-anthropic-nvidia-block

⚡ 特朗普下令联邦机构立即停止使用 Anthropic AI  
来源：The Guardian | 时间：24小时前  
特朗普总统周五表示，他将指示所有联邦机构"立即停止"使用 Anthropic 的人工智能技术。  
链接：https://www.theguardian.com/us-news/2026/feb/27/trump-news-at-a-glance-latest-today

💡 Nvidia 计划推出新芯片加速 AI 处理  
来源：CNA / WSJ | 时间：22小时前  
Nvidia 计划推出一款新处理器，旨在帮助 OpenAI 和其他客户构建更快、更高效的 AI 系统。  
链接：https://www.channelnewsasia.com/business/nvidia-plans-new-chip-speed-ai-processing-wsj-reports-5959981

📊 AI 采用差距：为什么阿联酋和新加坡领先所有人  
来源：CNBC | 时间：4小时前  
视频报道探讨为什么这两个国家在 AI 采用方面遥遥领先。  
链接：https://www.cnbc.com/video/2026/02/28/the-ai-adoption-gap-why-two-unlikely-countries-are-racing-ahead.html

⚠️ AI 儿童剥削危机已经到来  
来源：NBC News | 时间：14小时前  
人工智能的快速发展使得不法分子比以往任何时候都更容易创建儿童性虐待材料。  
链接：https://www.nbcnews.com/tech/security/ai-child-exploitation-crisis-rcna259409

💼 FactSet 的 AI 推进：与 Claude 和 Kepler Cheuvreux 合作  
来源：Simply Wall St | 时间：6分钟前  
FactSet 推进其 AI 战略，与 Claude 和 Kepler Cheuvreux 合作，但面临估值折扣。  
链接：https://simplywall.st/stocks/us/diversified-financials/nyse-fds/factset-research-systems/news/factsets-ai-push-with-claude  
-and-kepler-cheuvreux-meets-valu

右下方灰色水印可辨文字：  
公众号 · 硅基思维



图中文字是资讯管线的公开输出示例，未据此核验各条新闻。末条 FactSet 链接受水印重叠，只保留可见的 `valu` 片段，不猜完整地址。AI＝人工智能，CEO＝首席执行官；Bloomberg＝彭博，New York Times＝《纽约时报》，Yahoo Finance＝雅虎财经，The Guardian＝《卫报》，WSJ＝《华尔街日报》，CNA＝亚洲新闻台，NBC News＝美国全国广播公司新闻；其余公司和媒体名称保留原名。
<!-- book-editor-convergence:end -->

今天分享一个在GitHub上看到的OpenClaw Skill，叫Multi-Source Tech News Digest，用一句自然语言就能搭起一条自动化的科技资讯管线，每天早上给你推送一份筛选过的科技日报。

先说痛点。

搞技术的人都有这个毛病，信息焦虑。你想跟上AI和开源的动态，得刷Hacker News，刷推特，盯着一堆GitHub仓库的Release，偶尔还得去MIT Tech Review之类的地方看看正经研究。一圈刷下来，半小时没了，而且你大概率刷了一堆重复的，真正有价值的反而漏了。

市面上不是没有RSS工具，Feedly、Inoreader都能用，但它们只解决了"聚合"这一步。你还是得自己判断哪些值得看，哪些是水文。推特上的KOL动态它们又管不了，GitHub Release更是另一个世界。信息来源越多，手动管理的成本就越高。

这个用例的思路是用OpenClaw的Skill把这件事彻底自动化。它搭了一条四层的数据管线：

第一层，RSS订阅，46个源。OpenAI官方博客、Hacker News、MIT Tech Review这些主流的科技媒体都在里面，覆盖面够宽。

第二层，推特KOL监控，44个账号。Karpathy、Sam Altman、Vitalik Buterin这种级别的，他们发的东西基本就是行业风向标。很多重磅消息和洞察，最先出现在推特上而不是正式文章里。

第三层，GitHub Release追踪，19个仓库。vLLM、LangChain、Ollama、Dify这些热门项目，有新版本发布直接抓过来。搞开发的都知道，很多框架的更新日志里藏着真正影响你工作的东西，但你不可能天天去翻每个项目的Release页面。

第四层，网络搜索，4个主题搜索。通过Brave Search API做关键词搜索，兜底那些不在前三层覆盖范围内的信息。

这四层加起来，109个信息源。一个人手动盯这些东西，不眠不休也不现实。

但聚合只是第一步，真正有意思的是它的评分机制。

所有抓回来的内容先做标题去重，避免同一条新闻从不同渠道重复出现。然后每条内容会被打分：优先来源加3分，多个来源都报道了加5分，时效性好加2分，互动量高加1分。最后按分数排序，高分的排前面。

说白了，这套评分逻辑就是在模拟一个资深编辑的判断：多家媒体同时报道的事大概率是真正的大新闻，权威来源比小博客靠谱，新鲜事比旧闻重要，大家都在讨论的内容值得关注。

处理完之后，日报可以发到Discord频道、邮箱或者Telegram，你选一个顺手的就行，我是用的飞书。

安装Skill用一句话：

"Install tech-news-digest from ClawHub. Set up a daily tech digest at 9am to Discord #tech-news channel."

想加自己的信息源也是一句话：

"Add these to my tech digest sources: RSS: https://xxx.com/feed, Twitter: @xxx, GitHub: my-org/my-framework"

想临时生成一份也行："Generate a tech digest for the past 24 hours and send it here."

全程自然语言，不用写代码，不用配yaml，不用折腾webhook。

可选的环境变量有三个：推特API的Token、Brave搜索的API Key、GitHub Token。推特Token是用来抓KOL动态的，Brave Key是给搜索层用的，GitHub Token是为了提高API请求频率上限。不配也能跑，只是部分数据层会受限。

这个用例让我觉得有意思的地方在于它的设计思路。

它没有试图做一个"万能信息助手"，而是把"追踪科技动态"这一个具体场景拆成了明确的四层，每层的数据源数量、评分权重都是精心设计过的。这种把复杂问题拆成清晰管线的方法，其实在软件架构里特别常见，但用到AI Agent的Skill设计上，还是头一次见到有人做得这么清楚。

而且它是开源的，你可以在这个基础上改。觉得46个RSS源不够？加。觉得哪个KOL不值得关注？删。评分规则想调？改权重就行。框架给你搭好了，内容你自己定。

如果你也有信息焦虑，或者每天花大量时间手动刷各种科技资讯，可以试试这个方案。把筛选和聚合的活交给AI，你只负责看结果和做判断。信息消费这件事，该自动化的早就该自动化了。

项目地址：https://github.com/hesamsheikh/awesome-openclaw-usecases/blob/main/usecases/multi-source-tech-news-digest.md

**往期文章**

**[Anthropic官方手把手教你构建Skill](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484878&idx=1&sn=a4d789b340a592b24dd44370c5ef6586&scene=21#wechat_redirect)**

**[你的小龙虾太无聊了，给它注入有趣的灵魂](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484871&idx=1&sn=9f6d0e6072dd8ed0b23fd5d8e38dff44&scene=21#wechat_redirect)**

**[美国人搞了个网站让AI雇人跑腿，说出来你可能不信，其实国内早就跑通了](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484864&idx=1&sn=0e6ac7e9b7c98c287fd2d7afff093650&scene=21#wechat_redirect)**

**[Clawdbot 让 Mac Mini 卖断货，但我劝你先别买](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484851&idx=1&sn=75b645a27a66920affbe2693505b818a&scene=21#wechat_redirect)**

**[这辈子没打过这么富裕的仗，Google Antigravity额度根本用不完](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484841&idx=1&sn=d3000c5b9d18e19503662c436a48df87&scene=21#wechat_redirect)**

**[Figma 还没学会，现在又出了个 Pencil，设计师和前端又要死一次了](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484827&idx=1&sn=9e29bf8ec5d905913913b900a1039d6f&scene=21#wechat_redirect)**

**[AI编程工具的"应用商店"来了，Vercel这步棋下得漂亮](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484813&idx=1&sn=4db0a4a038b05a10cdd96a4255f60df8&scene=21#wechat_redirect)**

**[用 AI 写代码，界面丑得像一个模子刻出来的？这个Skill治好了我的强迫症](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484804&idx=1&sn=046ac54cb95207029647499515477235&scene=21#wechat_redirect)**

**[1 个工具干翻 17 个：这个 MCP 让 AI 操作浏览器省 80% 的 Token](https://mp.weixin.qq.com/s?__biz=MzU3MjQ5MDEzNw==&mid=2247484799&idx=1&sn=a8b4df8e5835301d300aa28e8f707558&scene=21#wechat_redirect)**


