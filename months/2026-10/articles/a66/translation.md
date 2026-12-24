# 生成式 AI 会弊大于利吗？

### 眼下看，情况不太妙。

[Gary Marcus](https://substack.com/@garymarcus)

2026 年 10 月 25 日

2023 年 3 月初，我和 Keith Teare 在 Open to Debate 组织的一场辩论上交锋，辩题是 ChatGPT 会不会弊大于利。我常想起这个问题，几乎天天都想。

眼下，要论生成式 AI 的_弊端_，一桩桩数下来，分量相当重。未经本人同意就用深度伪造制作的色情内容，日益猖獗的钓鱼诈骗，大规模散布的虚假信息，人们把思考拱手让给机器，政府对大语言模型潜移默化的影响给民主带来的威胁，更别提拿生成式 AI 监控人了。还有那么多知识产权遭窃给艺术家和作家带来的影响，以及整个就业市场可能遭受的冲击（所幸到目前为止，后者比一些人预想的要小）。

接着，黑客攻击铺天盖地袭来，有人把这段日子叫作“黑色十月”。

[![](images/46.jpeg)](https://substackcdn.com/image/fetch/$s_!abiX!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F24009919-6a50-499d-8324-1a93ea5f6b4e_1183x1080.png)

> 图中帖子（@ChatGPTGoneWild）：突发消息，这可能是网络安全史上最糟糕的 48 小时。有人称之为“黑色十月”。几乎每小时都有新事件，放在平常年份，哪一件都能排进年度大事。过去 48 小时足以定义这一年的事件有：
>
> PHP2Shell：约七成网站使用的软件出了漏洞。多国政府让网站下线。eMudhra：用来验证网站真伪的主密钥遭破解，据称其中一把就是数字 4。加州：自 2023 年以来公立学校所有学生的资料遭窃，包括残障情况。Railway：数百万开发者使用的托管平台遭黑客窃取客户密钥。Zeabur：321,810 个账户失守，公司即将关闭。
>
> LiteLLM：每天下载 340 万次的 AI 工具被植入窃密程序。GitLab：自 2014 年起的所有版本都存在最高严重级别的漏洞。Cairn：犯罪分子用 AI 黑客工具侵入一百多家公司。Ahold Delhaize：旗下有 Food Lion 和 Stop & Shop 的这家公司遭黑客攻击，服务下线。Onamae：日本多达 26,739 台客户服务器被植入恶意软件。

Paul Kedrosky 刚给这场风暴起了个名字，叫 [The Hackening](https://paulkedrosky.com/the-hackening-has-begun/)。

[![](images/54.png)](https://substackcdn.com/image/fetch/$s_!utVx!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F7f214260-8162-4f0f-8678-27f6427ddfff_904x764.png)

> 图中文字：AI 系统越发能干，发现并利用软件漏洞的速度之快、规模之大，以前简直难以想象。全世界在用的软件数量庞大，其中许多年久失修，彼此又紧密相连，很容易遭到攻击。我们正在进入一段技术极不稳定的时期，系统性的薄弱环节随处可见。有人管这叫 The Hackening。
>
> 例子比比皆是。洛杉矶港最近报告说，如今一个月遭遇的网络攻击，比 2020 年以前一整年还多。

Salesforce 首席执行官 Marc Benioff 转发了 Anthropic 的 Jason Clinton 那条让人心里发沉的推文，说这是“红色警报”。我觉得两人都说得对。（不过话说回来，Clinton 认为这段苦日子也许只会持续一两年。）

[Marc Benioff @Benioff](https://x.com/benioff/status/2113407312866197954?s=61)

> Jason 完全说对了。红色警报。🚨
>
> Jason D. Clinton 🔸 @JasonDClinton
>
> 过去四天已经够糟了，可在好转之前，局面还会糟糕得多。安全负责人们，别白白浪费一场危机。请马上去找董事会求援。先把基础工作做好，别拿这笔钱去搞 AI。（我们得撑过大约 18 个月。）
>
> 2026 年 10 月 23 日上午 7:09 · 84.4 万次浏览 · 89 条回复 · 159 次转发 · 2,010 个赞

§

那么好处呢？值得冒这么多风险吗？阿波罗全球管理公司首席经济学家 Torsten Slok 有时对这项技术颇为乐观。他刚刚给出了一番毫不留情的分析：[许多当初让我们满怀期待的好处，根本就没出现](https://substack.com/redirect/2b7dde97-42c3-4c76-80cd-9c9cc1b6bd99?j=eyJ1IjoiMzVkcWsifQ.yi9LRR8jupnvTggCpXFOSyuOPrUzk4sHp0jppt5ve78)：

[![](images/88.jpeg)](https://substackcdn.com/image/fetch/$s_!S0Nf!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F08003006-fcf9-476d-854d-9439ae8665b5_2398x1354.png)

> 图中文字：阿波罗《每日火花》，宏观经济指标与趋势，2026 年 10 月 24 日。合伙人兼首席经济学家 Torsten Slok：《科技业以外，尚未看到 AI 带来回报的迹象》。
>
> 尽管投入巨大、炒作铺天盖地，美国科技业以外的企业从 AI 得到的财务回报为零。七大科技巨头的人均营收在上升，标普 500 其余 493 家则持平（见下方第一张图）。利润率也是七巨头上升、其余 493 家持平（第二张图）。依然看不出 AI 在加快生产率增长（第三张图）。既然利润没有改善，美国主流企业正在缩减投入，开始把 token 开支当成侵蚀利润率的成本，不再指望它带来增长。
>
> 有风投支持的企业在 token 上花的钱越来越多，可美国主流企业用不上最新模型，也不愿付费。只要智能体 AI 和 token 开支还局限在经济中的一小块，AI 对宏观经济的影响就很有限（第四、第五张图）。

全文见[这里](https://substack.com/redirect/2b7dde97-42c3-4c76-80cd-9c9cc1b6bd99?j=eyJ1IjoiMzVkcWsifQ.yi9LRR8jupnvTggCpXFOSyuOPrUzk4sHp0jppt5ve78)。

事情还没到盖棺定论的时候。我身边确实有朋友从生成式 AI 受益良多（主要用来写代码），但就目前来看，要说它给整个社会带来的损失大于收益，并不难找到理由。

它还有可能拖垮整个经济。

系好安全带！前面要颠簸了。

顺带一提：[周二](https://x.com/opentodebateorg/status/2110492383867719699?s=61)我会回到 Open to Debate，在巴尔的摩和 Cathy O’Neil 搭档。没有公开直播，不过剪辑版以后会在 YouTube 和多家 NPR 成员电台播出，包括 WNYC。
