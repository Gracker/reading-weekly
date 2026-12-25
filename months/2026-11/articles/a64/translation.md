# 黄仁勋的奇妙冒险

> 本篇为 AI 辅助译文。否定、条件和数字照作者原文保留。图中文字只译画面上能读清的部分。

如果你喜欢这篇文章，应该订阅我的付费通讯。订阅链接：[一年 70 美元](https://edzitronswheresyouredatghostio.outpost.pub/public/promo-subscription/w1KX6aWthd?ref=wheresyoured.at)，[一季 18 美元](https://edzitronswheresyouredatghostio.outpost.pub/public/promo-subscription/pJMqFLQQw0?ref=wheresyoured.at)，或[一月 7 美元](https://edzitronswheresyouredatghostio.outpost.pub/public/promo-subscription/iT6Np52ZmU?ref=wheresyoured.at)。

作为回报，你会收到一份周更的付费通讯，专门深挖 AI 泡沫的财务。过去几个月，我发过 AI 债务世界的[上](https://www.wheresyoured.at/premium-the-haters-guide-to-ai-debt-part-1/)[下](https://www.wheresyoured.at/premium-the-haters-guide-to-ai-debt-part-2/)篇指南，分析过[生成式 AI 对全球经济那说不清的影响](https://www.wheresyoured.at/premium-how-has-ai-changed-the-economy/)，也深挖过 AI 基础设施里最大的玩家，比如英伟达（[上](https://www.wheresyoured.at/the-haters-guide-to-nvidia/)[下](https://www.wheresyoured.at/premium-the-haters-guide-to-nvidia-part-2/)）和甲骨文（[上](https://www.wheresyoured.at/haters-guide-oracle/)[下](https://www.wheresyoured.at/premium-the-haters-guide-to-oracle-part-2/)），写过私人信贷在[给 AI 数据中心融资](https://www.wheresyoured.at/hatersguide-privatecredit/)里扮演的角色，以及[私募股权在一连串软件收购失败之后，如何加倍押注 AI 泡沫](https://www.wheresyoured.at/hatersguide-pe/)。

周五的付费通讯会接着讲这个故事。关于英伟达、Megaspeed，以及 AI GPU 非法流入中国，我们有很多话要说。你不会想错过。

想联系我，尤其是如果你手里有 Anthropic、OpenAI 或 AI 泡沫里其他公司的猛料，请在 Signal 上找我，号码是 ezitron.76。我在彭博终端上也能通过 IB 联系。

* * *

> 人的本性就是一次又一次自我毁灭
> 我有消息，信使已经死了
> 淹死在一片没人读的笔记海里
> [Queens of the Stone Age - Run Away From The Mob](https://www.youtube.com/watch?v=D3pjTpmNo3Q&ref=wheresyoured.at)

你大概已经读到了：[英伟达 CEO 黄仁勋承认，与一个看来像中国间谍的人有过婚外情，对方叫 Alice Huang](https://www.nbcnews.com/tech/tech-news/nvidia-ceo-jensen-huang-investigation-rcna608148?ref=wheresyoured.at)（与他没有亲属关系），是一家叫 Megaspeed 的公司的 CEO，也用 Huang Le 这个名字。

Megaspeed 远不是家喻户晓的名字（不过[更早的通讯里提到过](https://www.wheresyoured.at/the-ai-industry-is-lying-to-you/)）。按 Culper Research 的说法，它是[英伟达最大的东南亚客户。Culper 今年 5 月宣布做空这家公司，理由是它认为英伟达对中国大陆的间接销售占了收入的很大一块。](https://x.com/CulperResearch/status/2054623962122912041?a=8AG5bmPK5VKnJkd8JJU&s=20&ref=wheresyoured.at)

Culper Research 那份出色的做空报告，大量篇幅都在讲 Megaspeed。这家公司来历古怪，新加坡办公室几乎是空的，却不知怎么在很短时间里买了数十亿美元的 GPU。我后面会写到，它还有一个和某家中国 neocloud 几乎一样的网站，那家中国公司声称自己有多个装了先进英伟达芯片的数据中心。

这些被揭开，就在英伟达发言人否认相关指控、并把这段关系称为「[完全正常，也并不罕见](https://www.bloomberg.com/news/articles/2026-10-29/nvidia-ceo-says-ties-to-company-under-spying-probe-were-normal?ref=wheresyoured.at)」的几天之后。[《纽约时报》的一篇报道](https://www.nytimes.com/2026/10/29/us/politics/nvidia-china-jensen-huang-trump.html?eafs_enabled=false&ref=wheresyoured.at)称，（黄仁勋）Huang 曾被（Alice）Huang 锁定为目标。特朗普总统大约一年前就听过这件事的简报，但没有采取行动。我引用原话：他「……一直不愿打乱英伟达的芯片销售，这些销售正在推动经济和股市。」

[按《华尔街日报》](http://wsj.com/tech/the-chinese-woman-at-the-center-of-a-spy-probe-after-an-affair-with-jensen-huang-7bb406d2?ref=wheresyoured.at)，商务部从 2024 年末起就把 Megaspeed 当作潜在的芯片走私者在查。案子交到司法部之后停了下来（这点我后面会写）。

按《日报》的说法，目的看来是说服黄仁勋动用他在美国政治权力最高层的影响力，让他们放宽芯片出口限制。不过我今天要论证的是，计划的另一部分是利用他，把受制裁的 GPU 直接输送到中国，不管华盛顿的政策变不变。

《日报》写道：

> 黄仁勋长期以来主张，美国应该放宽限制向中国销售其芯片的规则。他说，这会让北京继续依赖美国芯片，也帮英伟达赚到对美国人有利的收入，而不是刺激中国走向自给自足。

黄仁勋现在已经承认了婚外情，但他没提自己大约在 2025 年 10 月雇了一家以处理性丑闻闻名的公关公司（[据《连线》](https://www.wired.com/story/nvidia-ceo-jensen-huang-hired-a-pr-firm-known-for-handling-sex-scandals-last-year/?ref=wheresyoured.at)）：

> 在周日的备忘录里，黄仁勋写道：「致我的妻子和家人：我爱你们。我知道一句道歉消不了我做过的事。我希望我们的家庭能够愈合，也希望假以时日，我能赢回你们的信任。」

另外，英伟达启动了一项「[由独立董事委员会进行、并有外部独立律师协助的独立调查](https://nvidianews.nvidia.com/news/statement-from-nvidia-board-of-directors?ref=wheresyoured.at)」，但表示「没有理由认为国家安全或英伟达的机密受到了损害。」

我马上要解释的是，英伟达的「调查」分量很轻。

我前面提过，Where’s Your Ed At 的老读者在 3 月就听过一点[Megaspeed 的怪事](https://www.wheresyoured.at/the-ai-industry-is-lying-to-you/)。[据彭博](https://archive.ph/f3Id1?ref=wheresyoured.at) 2025 年 12 月的报道，这是一家总部在新加坡的机构，「一度默默无闻的中国游戏企业分拆公司，演变成了东南亚最大的英伟达芯片买家」，并且表现出一些古怪迹象，让人觉得它可能在为中国当幌子。

按彭博的说法，Megaspeed 进口的货物「价值超过其 2023 年现金余额的一千倍」，其中三分之二是英伟达的产品。

就我能拼起来的情况而言——文章后面会写得更细——Megaspeed 原本是一家[在新加坡注册的移动应用开发商，叫 7Road International](https://www.reuters.com/world/china/what-we-know-about-megaspeed-singapore-based-customer-nvidia-2026-11-10/?ref=wheresyoured.at)。Huang Le Limited 收购它之后，它在 2023 年 3 月更名为 Megaspeed，Alice Huang 成为董事总经理。后来它成立了一家叫 SpeedMatrix 的子公司，[不知怎么买到了大约 48 亿美元的英伟达 GPU](https://www.scmp.com/week-asia/politics/article/3373840/singapore-firm-megaspeed-back-spotlight-over-nvidia-scandal-china-chip-allegations?module=top_story&pgtype=subsection&ref=wheresyoured.at)。

> **旁注：** 这多少是简化。Megaspeed、Speedmatrix 和那张子公司网的实际结构，复杂是故意的。周五我们会深挖 Megaspeed 那段古怪、而且极其不干净的历史。

[据《海峡时报》](https://www.straitstimes.com/business/megaspeed-singapore-firm-at-centre-of-us-chip-probe-goes-dark?ref=wheresyoured.at)，Megaspeed 在新加坡租着昂贵的办公空间，实际上几乎没人上班。

调查后来更怪了。彭博试图追踪英伟达告诉美国政府放在特定场地的那些电路板，结果发现，装在各块 GPU 上的电路板大多不见了。

美国政府自己对不上这些板子。英伟达的一项调查则确认，板子在另一个英伟达看过的仓库里。

> 数据中心不是英伟达参观过的唯一一类 Megaspeed 设施。Megaspeed 价值 24 亿美元的 Bianca 板——用来安装英伟达顶配 GB200 和 GB300 半导体的电路板——绝大多数，在英伟达向华盛顿描述的那些场地里对不上。彭博问起这些产品之后，这位芯片制造商去了另外的 Megaspeed 仓库。一名英伟达官员说，并确认 Bianca 板在那里。
> 此人拒绝说明在库里看到的数量，也拒绝说明这些芯片——半年多以前进口的——会在何时何地投入使用。一名英伟达发言人说：「建设数据中心是一个复杂过程，要花很多个月，涉及很多供应商、承包商和审批。」
> ……
> 被问到其余的 Blackwell 芯片时，一名英伟达官员说，公司去了另外的 Megaspeed 仓库，看到了更早进口的硬件，并确认它没有被转运到中国。但此人拒绝说明，英伟达在库里清点的部件数量，是否对得上彭博分析马来西亚海关记录后得出的未交代数量。Megaspeed 没有回答多次询问：这些处理器在哪里、打算怎么用，以及它的设施总体情况。

哦，好吧，你这么说那就这么着吧！也谢谢你专门说明，你确认这些电路板——不知为什么从整颗芯片上拆了下来！——没有被运到中国。不需要再给我们任何进一步的信息！

彭博还认定一家叫 Shanghai Shuoyao 的中国公司，网站和投资者演示文稿与 Megaspeed 近乎一样。在 Megaspeed 的版本里，公司讲了若干位于「东南亚东部」、但没有点名的「特定区域计算集群」。

在 Shanghai Shuoyao 的网站版本里，这些集群在中国，具体是北京、上海、深圳和芜湖。

[![集群地图对照](images/01-clusters.png)](https://storage.ghost.io/c/24/d8/24d8fcec-dfba-4f40-a467-823d2941ae46/content/images/2026/11/data-src-image-982ebb5f-48c2-4bbe-b478-274dc0b22896.png)

图中能读清的文字：标题是 Significant Overlap（显著重叠）。上半 Shanghai Shuoyao 的英文框为：Malaysia Computing Cluster No. 1、No. 2，Singapore Point of Presence (PoP)，Beijing Computing Cluster，Wuhu Computing Cluster，Indonesia Computing Cluster No. 1、No. 2，Shenzhen Computing Cluster，Shanghai Computing Cluster。下半 Megaspeed 的英文框为：Johor, Malaysia Computing Cluster No. 1、No. 2，Singapore Point of Presence (PoP)，Specific Area Computing Cluster No. 1，Jakarta, Indonesia Computing Cluster No. 1、No. 2，以及 Five computing clusters under construction（五个计算集群在建）。右侧中文统计能读清的三行是：大客户市场占比 90%+；在建 5 个算力集群，合计订单 10 万卡+；已交付服务器数量 3000 台+。统计框下面还有更小的字，地图上的小字中文也看不清，这里不补。来源行写的是：Shanghai Shuoyao 的地图来自该公司官方微信；彭博用营业执照注册号与中国企业登记记录核对，确认了这个账号。Megaspeed 的材料是该公司 2024 年流传、并由彭博取得的演示文稿。

按彭博：

> 其中一个项目，仔细看，实体布局与 Megaspeed 演示文稿里的图片有实质差别。另一个对得上：一座上海数据中心，官方媒体说过它将成为中国最大的。它叫长三角项目，租户包括中国市值最高的公司腾讯控股。（腾讯发言人说：「我们的数据中心运营完全遵守所有适用法律法规。」）
> 与此同时，Shanghai Shuoyao 的网站几乎是 Megaspeed 子品牌 Lumina 页面的复刻，连 Megaspeed 的名字都出现在 Shanghai Shuoyao 的源代码里。两者的主要区别，除了语言，就是展示的英伟达产品不同。（截至发表时，Lumina 的网站看来已经下线，Shanghai Shuoyao 也不再提及英伟达。Shanghai Shuoyao 没有回应多次置评请求。）

这就把我们带到了神秘的 Huang 女士。她看来会按公司不同，分别使用 Huang Le、Alice Huang 和 Huang Xiaole。我 3 月写过：

> 彭博挖下去之后，事情怪得多了。其中包括一个叫「Huang」的女人，她可能既是 Megaspeed 的 CEO，也是一家叫 Shanghai Hexi 的关联公司的 CEO，而 Shanghai Hexi 又为长三角项目所有……她还在 2024 年台北的一场活动上被拍到坐在黄仁勋旁边。

[![高管身份对照](images/02-taipei.png)](https://storage.ghost.io/c/24/d8/24d8fcec-dfba-4f40-a467-823d2941ae46/content/images/2026/11/data-src-image-ace432a2-9deb-4b0c-82d2-ac1245a26857.png)

图中文字：标题是 Megaspeed's Mysterious Executive（Megaspeed 身份不明的高管）。左侧说明：LinkedIn 资料把照片标为 Huang Xiaole，并称她是 Megaspeed 的 CEO。右侧说明：Huang Le，见于 2016 年 Shanghai Hexi 官方微信的公司高管名单。下方照片说明：Alice Wong，出现在黄仁勋去年出席的一场台北会议活动上。收录该照片的 LinkedIn 帖把 Wong 列为 Megaspeed 的董事长。来源行写的是：被标为 Huang Xiaole 的 LinkedIn 资料、伊利诺伊州 NetThunder 的 LinkedIn 帖，以及 Shanghai Hexi 的官方微信。彭博用营业执照注册号与中国企业登记里 Shanghai Hexi 的记录核对，确认了这个微信账号。

[一些](https://x.com/vivilinsv/status/2119619365285109786?a=8NFs0Ty3XMTVwdCUppQ&s=20&ref=wheresyoured.at) [推特](https://x.com/HouseOfVanity88/status/2119642998212571138?a=mpTFTGGGxGZ-htM1O0o&s=20&ref=wheresyoured.at) [用户](https://x.com/India_Affairs26/status/2119671428266209360?a=IXGjOsGhDCfv18xaHGE&s=20&ref=wheresyoured.at)挖出了黄仁勋和 Alice Huang（再说一次，没有亲属关系）的照片和视频，但[没有一张比这张更要命](https://x.com/santoulang/status/2119687521076748654?s=46&ref=wheresyoured.at)：

[![会议照片](images/03-arm.png)](https://storage.ghost.io/c/24/d8/24d8fcec-dfba-4f40-a467-823d2941ae46/content/images/2026/11/data-src-image-2e478dad-5735-458a-930f-39db391e3470.png)

整条手臂横过背部，绕到脖子上。自信的笑。哦对，他们就是搞上了。

说真的，我真希望 3 月就看见这张照片。女士们，如果你们看见另一个女人用这种方式把手臂绕到一个男人背上，你就处在危险区了。

我们不能说死。看来 Huang 女士在把芯片转运到中国，可能运到多个中国数据中心，其中至少有一个由腾讯付钱。黄仁勋可能知道这件事，字面上知道，也是《圣经》那种「知道」。按《纽约时报》的 Trip Mickle 昨晚在 CNN 上的说法，[Alice 几分钟内就能把黄仁勋召来](https://x.com/OutFrontCNN/status/2119995001962926563?a=nXIVDtpDfKMdGwEHr6w&s=20&ref=wheresyoured.at)。

而且看来英伟达既知道这段 Huang 的私情，又卖力阻挡美国政府进一步调查 Megaspeed，全都是为了维持一段明显违反美国商务部出口限制的关系。

所以，就我能拼起来的情况，Megaspeed 看来是通过一家叫 Speedmatrix 的马来西亚子公司运转的。外面关于这家公司的材料很少。

再说，如果你还需要更多证据说明有问题：Alice Huang 在 2025 年年中也被新加坡警方拘留过，看来是 Megaspeed 调查的一部分。[据彭博](https://archive.ph/f3Id1?ref=wheresyoured.at#selection-1665.6-1668.0)：

> 知情人士说，新加坡警方几个月前拘留了创办 Megaspeed 的女人 Huang Le。意思是她被带去问话。还有一人补充说，她被限制离开新加坡。其中一人说，Huang Le 目前不在押，正在协助警方调查 Megaspeed。
> 警方拒绝对询问 Huang Le 一事置评，也没有详述对 Megaspeed 的总体调查。公司拒绝对 Huang Le 被拘留置评。彭博未能直接联系上 Huang Le，包括多次前往她登记的香港地址，试图向在场的人要到她的联系方式，也没有联系上。

如果你在想英伟达知不知道这些，你会震惊地听到：它知道，而且为此纠缠美国商务部，过程中还把一项对 Megaspeed 的调查弄死了。[据《纽约时报》](https://www.nytimes.com/2026/11/09/business/economy/nvidia-megaspeed-investigation-huang.html?eafs_enabled=false&ref=wheresyoured.at)，美国商务部去年晚些时候对 Megaspeed 的调查已经「深入进行了好几个月」，却在收到英伟达总法律顾问的一封邮件之后，「突然被移交司法部」：

> 办理案子的商务部探员与公司代表谈论涉及该公司的问题，并不必然罕见。罕见的是这封信的内容。英伟达总法律顾问 Tim Teter 说，该部高级官员 Jeff Kessler 已经允许英伟达就这个案子主动联系。
> 探员们感到警惕，因为英伟达搬出了他们的上级 Kessler 的名字，而 Kessler 是由特朗普总统提名担任这一职务的。现任和前任政府官员以及其他知情者说，一些人认为 Kessler 与英伟达的互动违反了政府程序，并可能污染了这个案子。

[据彭博](https://www.bloomberg.com/news/articles/2026-11-09/nvidia-intervened-in-us-probe-of-megaspeed-chip-smuggling?srnd=undefined&ref=wheresyoured.at)，英伟达利用它在特朗普政府里的影响力，「捂住」了 Kessler 那个调查 Megaspeed 的团队，而且专门想知道 Alice Huang 被新加坡当局拘留的事。

> 知情人士说，2025 年夏末，英伟达的 Tim Teter 打电话给商务部副部长 Jeffrey Kessler，询问 Megaspeed 调查。Kessler 负责美国芯片出口限制。
> 这些人士说，Teter 具体想知道的是，Kessler 的工业与安全局是否参与了新加坡政府不久前拘留 Megaspeed 高管 Alice Huang 的行动。新加坡警方把 Alice 带去问话，并限制她出境。这些人士说，工业与安全局没有参与那次行动。他们因事项敏感而要求匿名。

哇！多么彻底、彻头彻尾的腐败。我当然希望，股市上最大那家公司的总法律顾问，没有以某种方式干预一项调查……

> 不清楚 Teter 是否就本机构对 Megaspeed 的调查向 Kessler 提出过具体请求。这项调查与新加坡的调查是分开的。但在随后几周里，工业与安全局的工作人员调查这家公司的能力被捂住了，包括一项命令：凡是向英伟达提出的请求，都要经 Kessler 转，或者外联要先得到他的批准。这些人士说，这是极不寻常的一步，而且至今仍是这家芯片制造商独有的。他们还被告知，对外沟通中不要提及 Megaspeed 或该公司的马来西亚子公司 Speedmatrix。
> 与此同时，一些人士说，Teter 直接联系了该机构的工作人员，包括要求与其中一人见面。那名工业与安全局雇员拒绝了会面。Teter 回应说，他不明白自己的请求为什么被拒，因为 Kessler 已经允许他与工业与安全局的雇员沟通。不清楚 Teter 到底想和这些人讨论什么。

所以，好吧，大家没问题，这里没什么怪事。发生的全部事情就是：英伟达利用它在美国政府里的影响力，压下了对一家极可能在把受制裁的英伟达 GPU 输送到中国的公司的调查。非常正常。

不必多说，加利福尼亚州律师协会应该坐下和 Tim Teter 谈谈这整件事，尤其是考虑到[《金融时报》](https://www.ft.com/content/cbabf2da-2079-4b69-88e3-0ba84cf8d6fd?syn-25a6b1a6=1&ref=wheresyoured.at)的下述报道：联邦调查局当时正在调查 Huang 的婚外情。

> 知情人士说，就在上周，英伟达总法律顾问 Tim Teter 还在公司内部坚持说，婚外情的说法不准确。
> 这些人士说，Teter 称，关于美国政府备忘录的消息来源，是些「跟黄仁勋有仇要报」的人。
> 这些人士说，Teter 说：「他们在洗色情八卦。」

我没有直接搬出[加利福尼亚州律师协会关于对他人作真实陈述的 Rule 4.1](https://www.sdcba.org/?pg=Ethics-in-Brief-2018-09-10&ref=wheresyoured.at)，唯一的原因是不清楚 Teter 这些话是在哪里说的。尽管如此，这仍然非常难看。

不管怎样，让我们把这个骗局有多明目张胆说清楚。[据《金融时报》](https://www.ft.com/content/5d8c1e1d-6ce0-4eb4-9f5c-722fa5c4841d?syn-25a6b1a6=1&ref=wheresyoured.at)，Alice Huang 为一座数据中心筹集了数亿美元资金，承诺她在 2025 年初「弄到 GPU 没有问题」。不，[她指的不是华为的 Ascend 芯片](https://www.wsj.com/tech/ai/huawei-readies-new-chip-to-challenge-nvidia-surmounting-u-s-sanctions-e108187a?eafs_enabled=false&ref=wheresyoured.at)：

> 处于英伟达间谍丑闻中心的这个女人，向中国的投资者推销一笔 AI 芯片交易，夸耀自己能弄到这家美国公司抢手的 GPU，以及她与中国科技巨头阿里巴巴的商业关系。
> 听过这笔交易的两名投资者说，2025 年初，Alice Huang 和她的商业伙伴 Kang Wei 为一座价值数亿美元的东南亚数据中心项目寻求投资。
> 在场的一名投资者说，两人把「弄到 GPU 没有问题」说成这笔交易的关键支柱，并把阿里巴巴称为该项目的客户。

按《金融时报》看过的文件，Megaspeed 通过一家在新加坡的子公司 Apex Enterprise Solutions，向阿里巴巴借了钱。

Megaspeed 拿整个业务作抵押，阿里巴巴成了它最大的客户……英伟达最初就是这样被介绍给 Megaspeed 的：

> 作为协议的一部分，Speedmatrix 把整个业务抵押给这笔贷款。整个 2024 年，Megaspeed 的资产负债表从 3300 万美元增长到 30 亿美元，其中很大一部分来自子公司的交易。
> 两名知情人士说，阿里巴巴从一开始就是 Megaspeed 东南亚云服务的锚点客户，并且一直是最大客户。其中一人补充说，英伟达第一次见 Megaspeed 讨论可能的采购，是因为这家公司出示了与阿里巴巴的租赁合同。

多奇怪！这家看来走私了英伟达 GPU 的公司，最大客户也是中国最大的科技集团。

这段关系在[Culper 的做空报告](https://culperresearch.com/wp-content/uploads/2026/05/Culper_NVDA_5-13-2026.pdf?ref=wheresyoured.at)里也有讨论。着重号是我加的（第 3 页）：

> **英伟达 CEO 黄仁勋不仅为 Megaspeed 背书，而且似乎真的在每一步都和 Megaspeed 走在一起，同时与 Megaspeed 的 Alice Huang——一名中国公民——保持着一种让人不舒服的密切关系。** 他第一次被看到和 Alice Huang 一起聚会是在 2024 年 6 月，同一个月 Apex／阿里巴巴的抵押被提交。**随后他在 2025 年 5 月于台湾与 Alice Huang 共进晚餐，就在美国贸易限制的消息传出几周之后。** 最后，据一名现任 Megaspeed 员工说，**黄仁勋「每隔几个月」就会去与 Megaspeed 有关的数据中心，「每一次」去，都有阿里巴巴的代表陪同。** 这名 Megaspeed 员工**把他们与黄仁勋的关系描述为「非常密切」，印证了另一名前英伟达员工向我们提出的说法：许多英伟达员工在想，是不是有一层特殊关系。** 同一名员工补充说，与公开报道的另一种暗示相反，Alice Huang「实际上仍然是我们的老板。」

## Culper 指控：英伟达 2026 财年约 432 亿美元收入来自中国，尽管有人声称收入是「零」；而且英伟达运给 Megaspeed 的 GPU，比它告诉政府的多 5 万颗

我打算在本周的付费通讯里把这一点写得更细。这里必须直接点出 Culper Research 对英伟达做空报告里的一项大指控：[它 2026 财年 20% 的收入来自中国](https://x.com/CulperResearch/status/2054623876286398541?a=0BkWOnRId1qZZ0MOd-Q&s=20&ref=wheresyoured.at)，大约 431.8 亿美元。[据彭博](https://www.bloomberg.com/news/articles/2026-11-09/alice-huang-suspected-china-spy-spent-years-in-nvidia-s-orbit?ref=wheresyoured.at)，Megaspeed 进口的 GPU 也比英伟达原先向美国政府报告的多 5 万颗。

我信任 Culper 的报道，而且认为每个人都需要真正消化这意味着什么。

1. 这意味着，股市上最大那家公司 20% 的收入来自对中国的非法销售。
2. 就算这只对了一半——鉴于你今天读到的其他一切，我相信它——这笔收入要么正在消失，要么早就没了，取决于英伟达有多蠢。
3. 按这套操作的规模，有人会进监狱，是合理的假设。
4. 同样合理的假设是，正如 Culper 的消息源所说，Megaspeed 只是冰山一角，因为它的订单加起来只有大约 48 亿美元。

这是极其糟糕的局面。我老实说，真希望自己更早、更用力地敲过这件事。英伟达应该站到国会听证席上。应该上电视。应该有人被逮捕，在一群等候的记者和摄像机面前，羞辱地被押进法院。

不管怎样，Culper 直接指控这笔收入正在消失：

> 2026 年 3 月，司法部起诉了三名与超微电脑（SMCI）有关的人，包括联合创始人 Wally Liaw，罪名是涉嫌经由一个只被标为「Company-1」的东南亚过手实体，把 25 亿美元的英伟达服务器走私进中国。几天前，彭博报道「Company-1」是 OBON Corp.（「OBON」，也就是 One Belt One Network）。我们同意这个结论。不过我们认为故事远不止这些。我们相信 OBON 与 Megaspeed 有关联。用我们交谈过的一名前英伟达高层的话说：「Megaspeed 只是冰山一角。」2026 年 3 月的起诉指控，单单一条通道（超微到 OBON）就有 25 亿美元的走私。我们的研究认为，这条通道只是许多条中的一条。这是一套复杂、分布很广的操作，还涉及更多英伟达 OEM、合作伙伴和中间人。

# 英伟达是一家不可信任的公司，用从不干净到完全非法的交易灌大收入

所以，很容易把这个故事的两块捏在一起——中国的美人计，以及她与 Megaspeed 那显而易见的关联——然后错过故事里最明显的部分：**英伟达用向一个看来是中国大陆客户过手实体的销售，把盈利灌大了不止 48 亿美元。**

而这只是一家公司。真实规模可能大得多。如前所述，Culper Research 认为，流向中国客户的设备总量占该公司 2026 财年收入的 20%。

除了被结结实实收拾一顿之外，黄仁勋——以及英伟达内部包括总法律顾问在内的协作者——还蓄意、反复违反了[美国商务法](https://aihub.squirepattonboggs.com/2022/11/bis-implements-new-chinese-supercomputer-and-semiconductor-manufacturing-export-controls/?ref=wheresyoured.at)。

笑黄仁勋的奇妙冒险固然有趣，但很清楚的是，两个 Huang 合作，靠违法获利，一切都服务于英伟达的永续增长。

同样明摆着的是，获取或购买英伟达 Blackwell 芯片的，不是只有这一家中国公司（或其他受制裁国家的公司）。

早在 2023 年 11 月，[JustDario](https://x.com/DarioCpx/status/1730459082786762809?ref=wheresyoured.at) 整理过英伟达「[精英合作伙伴](https://www.nvidia.com/en-us/about-nvidia/partners/?ref=wheresyoured.at)」的一份名单。英伟达称这些公司「代表与公司最深的合作层级」。名单里有多个不同的「[幽灵分销商](https://x.com/dariocpx/status/1730136771462328753?s=46&t=Hz7-qku8ZNVPw6L9nBJOZA&ref=wheresyoured.at)」，比如 FongCon Co Ltd，看来是在台湾一家酒店楼上的公寓里经营的；还有[一个俄罗斯的「优选合作伙伴」，地址通向某种令人发毛的棚屋](https://x.com/dariocpx/status/1730244150287598003?s=46&t=Hz7-qku8ZNVPw6L9nBJOZA&ref=wheresyoured.at)。

> **旁注：** 说一点「优选合作伙伴」能买多少。[《The Information》报道](https://www.theinformation.com/articles/jensen-huangs-yearslong-ties-alice-huang-enabled-nvidia-chip-sales-china?rc=kz8jh3&ref=wheresyoured.at)，Century Litong 这家中国公司——曾在某个时点由 **Alice Huang 的姐妹 Huang Yu** 经营，并与 Megaspeed 有直接联系——是帮助把 75 亿美元芯片送进中国的公司「迷宫」的一部分，其中包括卖给 Megaspeed 的设备。

这个故事和[《纽约时报》最近的报道](http://nytimes.com/2026/11/07/business/economy/nvidia-chips-chinese-firms.html?eafs_enabled=false&ref=wheresyoured.at)放在一起很别扭：美国商务部批准了向几家可能存在、也可能不存在的公司销售 GPU：

> New Matrix 通过了那次审查。但《纽约时报》最近的核查发现，在中国境内，几乎没有证据表明这家公司真的存在，这就引出了一个问题：中国这边，公司背后是谁。
> 网上只能找到关于 New Matrix 的零星信息。它是 17 个月前成立的。在 New Matrix 列为地址的那栋楼，公司名录里没有这家公司。附近工业园的物业管理处，一名接待员和一名经理都说，他们没有这家公司的记录。

早在 2024 年 8 月，[《The Information》报道](https://www.theinformation.com/articles/nvidia-ai-chip-smuggling-to-china-becomes-an-industry?rc=kz8jh3&ref=wheresyoured.at)，中国一家电器公司通过马来西亚的空壳公司，买到了 1.2 亿美元明确禁止销售的英伟达 H100 GPU，做法和 Megaspeed 处理芯片的方式很像。

2025 年 8 月，[GamersNexus 的 Steve Burke 做了一条出色的视频，讲走私英伟达 GPU 的黑市](https://www.youtube.com/watch?v=1H3xQaf7BFI&ref=wheresyoured.at)，详细解释了两件事：弄到这些芯片有多容易，以及英伟达看来为阻止这件事做了多么少。我喜欢 Steve，认为他是我们这一代最伟大的记者之一。但我也认为，根据这条视频，没法论证美国政府或英伟达不知道这个问题，或者没有能力解决它。

2025 年 11 月 20 日，英伟达 2026 财年第三季度财报发布后的第二天，[路透报道](https://www.reuters.com/world/us/alleged-ai-chip-smuggling-china-leads-us-calls-chip-tracking-2025-11-20/?ref=wheresyoured.at)，美国司法部正在起诉四个人，「……参与一项向中国非法出口英伟达 AI 芯片的计划。」

那份财报有一个激动人心的新内容。[据 Kakashii](https://x.com/kakashiii111/status/1991270226932187637?ref=wheresyoured.at)，黄仁勋和英伟达改了报告收入的方式，从按销售发生地报告收入，改成按公司的账单地点报告：

[![地理收入披露](images/04-billing.png)](https://storage.ghost.io/c/24/d8/24d8fcec-dfba-4f40-a467-823d2941ae46/content/images/2026/11/data-src-image-d42060a1-f37c-4989-aee1-e9adc97f736a.png)

图中文字。红色标题、日期和箭头是后加批注，不是报表原文。单位均为百万美元。红色标题：The Art of Accounting by Nvidia（英伟达的会计艺术）。

上方表没有写明是账单地还是总部地。列是截至 2024-10-27、2023-10-29 的三个月，以及截至这两个日期的九个月。Revenue：美国 14800、6302、41318、14730；新加坡 7697、2702、17356、4506；中国（含香港）5416、4030、11574、8360；台湾 5153、4333、15266、8968；其他国家 2016、753、5652、2255；合计 35082、18120、91166、38819。表下有一句被截断的话，大意是把直接向英伟达购买产品的客户称为直接客户，例如附加板制造商、分销商、ODM、OEM 和系统集成商。后文被截断，不补。

红色批注 February 27, 2025 指向中间表。表头写明 Geographic Revenue based upon Customer Billing Location（按客户账单地点划分的地理收入）。年度截至 2025-01-26、2024-01-28、2023-01-29。美国 61257、26966、8292；新加坡 (1) 23684、6831、2288；台湾 20573、13405、6986；中国（含香港）17108、10306、5785；其他 7875、3414、3623；合计 130497、60922、26974。新加坡后面的脚注 (1) 正文不在这张图里，不猜。

红色批注 November 20, 2025 指向下方。搜索框里是 Singapore，结果 0/0，旁有 @Kakashiii111。中间还有一张调节表：分部经营利润 38267、23583、92567、62088；股份支付费用 (1655)、(1252)、(4753)、(3416)；未分配经营费用 (515)、(307)、(1375)、(816)；收购相关及其他成本 (87)、(155)、(351)、(437)；利息收入 624、472、1732、1275；利息费用 (61)、(61)、(186)、(186)；其他收入净额 1363、36、3418、301；合并税前利润 37936、22316、91052、58809。列是截至 2025-10-26、2024-10-27 的三个月和九个月。

口径说明原文：收入的地理区域按客户总部所在地划分。终端客户和发货地点可能不同于客户的总部所在地。

下方地理表写明 Geographic Revenue based upon Customer Headquarters Location (1)（按客户总部所在地划分的地理收入）。同一组日期。美国 39177、19620、97759、53873；台湾 (2) 13751、6188、30301、17364；中国（含香港）2973、8142、16617、17230；其他 1105、1132、3134、2699；合计 57006、35082、147811、91166。这张表没有新加坡行。

脚注 (1)：以前，地理区域收入按客户账单地点报告。该地点常常只是客户的集中开票地点，即便产品几乎总是运往别处。我们认为，改成按客户总部所在地列收入，能更好地表现收入的地理分布。前期信息已按这一变更重述。脚注 (2)：在 2026 财年第三季度，我们估计，来自总部在台湾的客户的数据中心收入中，86% 归属于位于美国和欧洲的终端客户。Europe 之后是否还有文字，图底被截，看不清。

这意味着，英伟达现在可以，比如说，把 GPU 卖给一家账单地址在美国或台湾的公司，芯片实际上却去了新加坡，或者中国，或者他妈的月球。基本上每一个商业和财经记者都错过了这一点。

# 3 月因 GPU 走私被捕的超微创始人，把 GPU 卖给了一个与 Megaspeed 有关联的实体；而且「Megaspeed 只是冰山一角」

然后是超微（AI 服务器的主要供应商）创始人 Wally Liaw 那个明显、明目张胆、毫无羞耻的案子。他（[我 3 月也讨论过](https://www.wheresyoured.at/the-ai-industry-is-lying-to-you/#:~:text=any%20of%20this%3F-,Jensen%2C%20How%20Do%20All%20These%20NVIDIA%20GPUs%20Keep%20Getting%20To%20China%3F,-Last%20week%20also)）和几名共谋者一起被捕，[罪名是向中国出售数亿美元的 GPU](https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence?ref=wheresyoured.at)。他们用吹风机（[据 Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/super-micro-employees-accused-of-smuggling-usd2-5-billion-worth-of-nvidia-hardware-to-china-perps-used-a-hairdryer-to-move-serial-numbers-between-real-hardware-and-thousands-of-dummy-servers?ref=wheresyoured.at)）把序列号从真服务器转移到假服务器上，以对付政府检查员。

Liaw 既非常、非常不干净，又和英伟达、黄仁勋以及更大的 AI 产业联系很深。

我 3 月写过：

> Liaw 是超微的联合创始人之一。[他先前在 2018 年的一场会计丑闻中辞职](https://hindenburgresearch.com/smci/?ref=wheresyoured.at#:~:text=Key%20Rehire%20%231%3A%20Wally%20Liaw%2C%20Super%20Micro%E2%80%99s%20Co%2DFounder%20And%20Former%20Senior%20Vice%20President%20Of%20International%20Sales%20During%20The%20Accounting%20Scandal%2C%20Resigned%20In%20January%202018)。那场丑闻里，超微交不出年报。后来（按[Hindenburg Research 那份出色的报告](https://hindenburgresearch.com/smci/?ref=wheresyoured.at)）他[在 2021 年被重新聘为顾问](https://www.bamsec.com/filing/137536523000044/1?cik=1375365&hl=4259:4387&hl_id=4kpvuafile&ref=wheresyoured.at)，并**在 2023 年回到董事会，**[**据一份已提交的 8-K**](https://www.bamsec.com/filing/137536523000044/1?cik=1375365&hl=2283:2334&hl_id=vyqnpb08lx&ref=wheresyoured.at)**。**
> 被捕前几天，[Liaw 还在英伟达的 GTC 大会上招摇](https://x.com/edzitron/status/2034999589674103097?s=20&ref=wheresyoured.at)，往冰槽里倒说不出名字的液体，站在离英伟达 CEO 黄仁勋两个人的位置。Liaw [还被看到在 LinkedIn 上祝贺 Lambda 的 CEO 任命了新 CFO](https://x.com/edzitron/status/2035001000747024458?s=20&ref=wheresyoured.at)，并且（与超微 CEO Charles Liang 一起，后者没有被捕，也没有被起诉）[与 Crusoe（正在建设 OpenAI 阿比林数据中心的公司）CEO Chase Lochmiller 握手](https://x.com/edzitron/status/2035003840877973539?s=20&ref=wheresyoured.at)。

被捕前几天，Wally 在英伟达 GTC 2026 大会上和超微团队合影。黄仁勋和 CEO Charles Liang 在不到两英尺外握手。

[![GTC 合影](images/05-gtc.jpg)](https://storage.ghost.io/c/24/d8/24d8fcec-dfba-4f40-a467-823d2941ae46/content/images/2026/11/data-src-image-43ec5433-12f9-44e2-a89c-1a229f9da030.jpeg)

图中能读清的叠加标注是 Jensen、Wally、Supermicro CEO Charles Liang。背景招牌能读清 DELTA，以及 AI Workstations & Desktop AI。胸牌和挂绳上有字，读不清，不补。这些人名是叠在照片上的标注。

这里之后什么都没发生，完全离谱。超微继续做它的生意，尽管一名联合创始人、董事会成员被司法部逮捕，罪名是向中国人卖芯片。想象一下这发生在戴尔！想象一下[埃森哲前 CEO Bill Green](https://www.dell.com/en-us/learn/our-company/lp/who-we-are/bill-green?ref=wheresyoured.at)——戴尔董事会成员——偷偷用吹风机把序列号从戴尔服务器上移走，好卖到中国！我们会有一场他妈的媒体风暴！那会是巨大的丑闻！

超微丑闻和 Megaspeed 丑闻之间还有直接联系。[据 Culper 的做空报告](http://culperresearch.com/wp-content/uploads/2026/05/Culper_NVDA_5-13-2026.pdf?ref=wheresyoured.at)，着重号是我加的：

> 2026 年 3 月，司法部起诉了三名与超微电脑（SMCI）有关的人，包括联合创始人 Wally Liaw，罪名是涉嫌经由一个只被标为「Company-1」的东南亚过手实体，把 25 亿美元的英伟达服务器走私进中国。几天前，彭博报道「Company-1」是 OBON Corp.（「OBON」，也就是 One Belt One Network）。我们同意这个结论。
> 不过我们认为故事远不止这些。**我们相信 OBON 与 Megaspeed 有关联。用我们交谈过的一名前英伟达高层的话说：「Megaspeed 只是冰山一角。」** 2026 年 3 月的起诉指控
> 单单一条通道（超微到 OBON）就有 25 亿美元的走私。我们的研究认为，这条通道只是许多条中的一条。这是一套复杂、分布很广的操作，还涉及更多英伟达 OEM、合作伙伴和中间人。

昨晚晚些时候，[彭博还报道](https://www.bloomberg.com/news/articles/2026-11-10/moonshot-rents-nvidia-s-top-ai-chips-in-china-documents-show?taid=6af2a92cc6e52100017b3cdb&utm_campaign=trueanthem&utm_content=business&utm_medium=social&utm_source=twitter)，中国 AI 实验室 Moonshot 根据他们审阅的在线文件，租用了 32 台配备 B300 GPU 的超微服务器，全部位于中国。

彭博的话，着重号是我加的：

> 这些在线备案把服务器估值为 4.32 亿元人民币（6480 万美元），并称它们位于中国。这可能违反美国规则：没有明确许可，不得向该国销售。**彭博新闻未能确定是否取得了许可。Moonshot 对文件的准确性提出异议。彭博新闻联系该公司置评之后，文件里不再有提及 Moonshot 的内容。**

超微的服务器怎么还在不断进入中国？我还以为我们已经逮捕了 Wally Liaw！

* * *

这些 GPU 走私故事已经存在多年，在任何关于英伟达抛物线式增长的报道里却完全不被提及。尽管非常清楚的是，那增长里并非微不足道的一部分，正流经对中国的非法销售。[《纽约时报》在 2025 年 10 月报道了 Megaspeed 和 Alice Huang](http://nytimes.com/2025/10/09/technology/nvidia-chips-china-megaspeed.html?eafs_enabled=false&ref=wheresyoured.at)，其中包括 Megaspeed 收到受限制 H800 芯片的确定证据。

[![货运记录](images/06-h800.png)](https://storage.ghost.io/c/24/d8/24d8fcec-dfba-4f40-a467-823d2941ae46/content/images/2026/11/data-src-image-e0e22c82-a6a9-47d7-bfe3-cb3db6ba2525.png)

图中文字。标题：近 20 亿美元的 AI 设备。导语：Speedmatrix 在 2024 年 6 月至 2025 年 6 月之间收到 200 多票受限的英伟达技术，这些技术被禁止运往中国。单据字段能读清的有：日期 2024-06-27；出口方 AIVRES SYSTEMS INC；进口方 SPEEDMATRIX SDN BHD；出口地址 615 N KING RD, SAN JOSE, CA 95133, UNITED STATES；进口地址 19B, JALAN TAPAH, OFF JALAN GOH HOCK HUAT, 41400 KLANG, SELANGOR MALAYSIA；HS Code 8471809000；产品 KAYTUS HJBOGMODEL : SA6688-B7-A0-F0-L0 (H800 80G MODULES*1/3.84TB NVM，这一行在 NVM 处被截，后续不补；原产国 UNITED STATES；目的国 MALAYSIA；装货港 LOS ANGELES - CA；卸货港 KUALA LUMPUR；重量 9297.5 KG；数量 120 UNT；House B/L W20202410610613；Master B/L 栏名可见，数值看不清；Data Type B/L；运输方式 AIR；价值（美元）25416423。橙色框：在这票 2024 年 6 月来自 Aivres 的货运里，Speedmatrix 进口了价值 2540 万美元、装有英伟达 H800 芯片的服务器。来源：ImportGenius By The New York Times。这一票的目的地栏写的是马来西亚，不是中国。「不得运往中国」只出现在导语里。

然而，在《时报》对[英伟达 2025 年（日历年）第四季度](https://www.nytimes.com/2025/11/19/technology/nvidia-earnings.html?eafs_enabled=false&ref=wheresyoured.at)、[2026 年第一季度](https://www.nytimes.com/2026/02/25/technology/nvidia-earnings.html?eafs_enabled=false&ref=wheresyoured.at)和[2026 年第二季度财报](https://www.nytimes.com/2026/08/26/technology/nvidia-profit-ai-doubles-earnings.html?eafs_enabled=false&ref=wheresyoured.at)的报道里，这位「灰衣女士」（《纽约时报》）完全不提走私故事。如果说有什么的话，它还在主动抵消自己的报道。

我引用它对[2025 年第四季度](https://www.nytimes.com/2025/11/19/technology/nvidia-earnings.html?eafs_enabled=false&ref=wheresyoured.at)财报的报道。作者是 Tripp Mickle，他是 Megaspeed 那篇报道的四名记者之一：

> 公司的销售仍在增长，尽管它仍然被挡住，不能向中国销售。北京不鼓励中国公司购买英伟达的芯片，阻碍了它进入世界最大的半导体市场。黄先生一直在向特朗普总统呼吁，批准向中国销售英伟达最新系列芯片，并鼓励北京允许公司购买。

显然，一个有说服力地论证英伟达事实上正在向中国卖芯片的故事，与一场更大的讨论无关：英伟达没有从向中国卖芯片中赚到任何钱。

> **旁注：** 我不是在指控他有什么不当行为。Tripp 是优秀的记者，挖出了最初的 Megaspeed 故事，也报道英伟达多年，包括本文开头引的那篇。作为机构的《时报》，应该在每一个财报周期都把这个故事提出来，当作悬在英伟达收入上方的巨大问号和风暴云。它没有这样做，是更大范围内给黄仁勋和英伟达擦亮的一部分，也是持续未能向有权者问责。
> 这只能在机构层面修好。记者应该被编辑授权，也被编辑鼓起勇气，每一次都写进这些细节。每一家报道英伟达的商业和科技媒体都应该提及中国走私操作，尤其是《时报》。它在这件事上做过如此重要、如此有历史意义的报道。

对英伟达庞大的[循环融资操作](https://www.wheresyoured.at/premium-ais-circular-psychosis/)那些半心半意的批评，大多除了给一场最终合法的骗局做营销之外，什么也没做成。他们把它框成一种「[潜在脆弱性](https://www.nytimes.com/2026/08/14/business/ai-tech-profits.html?eafs_enabled=false&ref=wheresyoured.at)」，除此之外只是「[不寻常](https://www.nytimes.com/interactive/2025/10/31/technology/openai-fundraising-deals.html?ref=wheresyoured.at)」，却从没有真正说出：「这是坏事，而且这是一个迹象，说明英伟达拼命要制造更多收入，好向投资者展示永续增长。」

英伟达给[它的客户](https://www.wheresyoured.at/premium-the-haters-guide-to-circular-financing-part-one/#why-isn%E2%80%99t-the-market-scared-of-circular-financing-and-why-nvidia-has-a-giant-mountain-to-climb)出资，给[客户的第三方算力伙伴](https://www.reuters.com/technology/nvidia-invests-2-billion-coreweave-expands-partnership-2026-01-26/?ref=wheresyoured.at)出资，给[客户的数据中心租约](https://www.wheresyoured.at/premium-the-haters-guide-to-circular-financing-part-one/#nvidia-is-inventing-new-kinds-of-circular-financing-every-single-day)出资，给客户的[客户](https://www.cnbc.com/2026/03/04/nvidia-huang-openai-investment.html?ref=wheresyoured.at)（以及[竞争对手](https://www.reuters.com/technology/anthropic-commits-30-billion-microsoft-azure-compute-2025-11-18/?ref=wheresyoured.at)）出资，给客户的客户的[租约](https://www.wsj.com/tech/ai/anthropic-signs-35-billion-cloud-deal-backed-by-nvidia-f12622f1?eafs_enabled=false&ref=wheresyoured.at)出资，给[客户的芯片](https://x.com/edzitron/status/2112674465129832755?ref=wheresyoured.at)出资，给[客户的房东](https://www.reuters.com/business/nvidia-invest-up-3-billion-lancium-information-reports-2026-08-08/?ref=wheresyoured.at)出资，给[濒死的客户](https://www.wsj.com/tech/ai/nvidia-is-spending-6-billion-to-build-a-powerful-u-s-alternative-to-chinese-ai-c51c38cc?eafs_enabled=false&ref=wheresyoured.at)出资，给[濒死的客户的客户](https://www.theinformation.com/articles/nvidia-discusses-perplexity-investment-30-billion-plus-valuation-considered-tech-licensing-deal?rc=kz8jh3&ref=wheresyoured.at)出资，也给[没有它的钱就简直付不起算力的客户的客户](https://www.reuters.com/legal/transactional/nvidia-invest-5-billion-ilya-sutskevers-ai-startup-source-says-2026-07-27/?ref=wheresyoured.at)[出资](https://finance.yahoo.com/technology/ai/articles/thinking-machines-lab-seeks-40b-022414055.html?ref=wheresyoured.at)。这不是问题。只要它是「合法的」，就全都「光明正大」，即便明摆着英伟达已经部署了超过 1000 亿美元（[据《The Information》](https://www.theinformation.com/articles/nvidias-100-billion-dealmaking-juggernaut-will-go-next?rc=kz8jh3&ref=wheresyoured.at)），用来让这个产业浮在水面上，确保每个人都有理由、也有办法购买和／或租出它的 GPU。

英伟达是一家咄咄逼人、毫不羞耻的不干净公司。为了维持增长，它做了一切必要的事。它把大约一半的 2026 财年收入部署出去，堵住生态里的洞，好让所有人忽略一个可怕的细节：**除了黄仁勋，买英伟达 GPU 对任何人都是一笔糟糕的交易。** 如果不是这样，超大规模云厂商会为它们大约 1.4 万亿美元资本开支带来的惊人、真实收入大声叫好。如果不是这样，[CoreWeave 就不会是一颗不断膨胀的定时炸弹](https://www.wheresyoured.at/core-incompetency/)，大约每两个月就需要几十亿美元；它也不必把数十亿交给 [IREN](https://www.reuters.com/business/nvidia-invest-up-21-billion-iren-part-ai-data-center-deal-2026-05-07/?ref=wheresyoured.at)、[Firmus](https://www.reuters.com/technology/firmus-nearly-doubles-valuation-over-105-billion-4-months-with-nvidia-backed-2026-08-07/?ref=wheresyoured.at)、[Nscale](https://finance.yahoo.com/news/nscale-secures-700-million-nvidia-160655685.html?ref=wheresyoured.at)、[Lambda](https://www.reuters.com/technology/nvidia-backed-lambda-targets-4-billion-raise-ahead-planned-ipo-wsj-reports-2026-10-06/?ref=wheresyoured.at) 和其他每一家 neocloud，让它们去买它的芯片；也不必同意从 [Firmus](https://www.reuters.com/world/asia-pacific/australias-firmus-technologies-strikes-ai-access-deal-with-nvidia-2026-06-28/?ref=wheresyoured.at)、[Lambda](https://www.theinformation.com/articles/nvidia-quietly-boosts-cloud-ally-1-5-billion-deal-rent-ai-chips?rc=kz8jh3&ref=wheresyoured.at)、[CoreWeave](https://www.theinformation.com/briefings/coreweave-inks-6-3-billion-deal-rent-chips-back-nvidia?rc=kz8jh3&ref=wheresyoured.at) 把这些芯片租回来，或者[为 Nscale 与 Anthropic 的租约兜底](https://www.wsj.com/tech/ai/anthropic-signs-35-billion-cloud-deal-backed-by-nvidia-f12622f1?eafs_enabled=false&ref=wheresyoured.at)。

这些是一家公司的行动：它积极操纵市场，在金融法的边缘运作，知道只要数字继续往上走，而且他，嗯，实际上没有违法，媒体和市场就会支持黄仁勋说的任何话。

还有，记住：英伟达也爱撒谎。去年公司[声称已经出货 600 万颗 Blackwell 芯片](https://finance.yahoo.com/news/michael-burry-asks-photos-warehoused-223107967.html?ref=wheresyoured.at)，尽管任何与其实际收入的对照都会显示这不可能。最后发现，英伟达改了「GPU」的定义。据 Benzinga：

> 值得注意的是，英伟达 10 月在 GTC DC 展示的柱状图，反映的是 2025 日历年出货的 600 万个 GPU 裸片。
> 幻灯片脚注指出，Blackwell 和 Rubin 架构每颗芯片使用两个 GPU 裸片。因此，虽然出货了 600 万个 GPU 裸片，完整的 GPU 封装总数是 300 万个。

任何人如果说这「不是撒谎」，因为「英伟达在某处有一条脚注」，就好像[媒体不会把 600 万这个数字当成福音来报道](https://www.cnbc.com/2026/09/17/nvidia-huang-ai-chip-guidance.html?ref=wheresyoured.at#:~:text=Nvidia%20doesn%E2%80%99t%20disclose%20the%20number%20of%20chips%20it%20sells%20in%20total.%20Its%20best%2Dknown%20products%20are%20its%20data%20center%20graphics%20processing%20units%2C%20or%20GPUs%2C%20such%20as%20its%20Blackwell%20and%20Rubin%20chips.%20Last%20fall%2C%20Huang%20said%20that%20Nvidia%20had%20shipped%206%20million%20Blackwell%20GPUs%20in%20four%20quarters.)，而公司也没有努力去纠正他们。它知道，脑子不好使的分析师和没主见的散户会读到那个又大又漂亮的数字，然后说：「哇，黄仁勋是最棒的！」

然后还有[赤裸裸的谎言](https://x.com/TommyThornton/status/2119798258705015160?ref=wheresyoured.at)。据 Thomas Thornton，是关于英伟达实际上没有从中国获得收入。

[![中国收入表述](images/07-china-revenue.png)](https://storage.ghost.io/c/24/d8/24d8fcec-dfba-4f40-a467-823d2941ae46/content/images/2026/11/data-src-image-13049cc2-0221-456f-a1f9-80fc44fda5e4.png)

图中文字。表头是 Date 与 Statement / context。

2025 年 6 月 12 日：黄仁勋告诉 CNN，英伟达的预测将不再包括中国市场。他把任何重新开放都描述成潜在的上行红利。

2025 年 8 月 27 日：英伟达 CFO 确认，H20 收入被排除在第三财季指引之外。如果地缘政治问题得到解决，潜在的中国销售被估计为 20 亿至 50 亿美元。

2025 年 10 月 6 日：在 Citadel Securities 的会议上，黄仁勋说，英伟达在中国先进 AI 加速器市场的份额从大约 95% 降到了零。公司在预测中假设没有中国收入。

2025 年 11 月 19 日：英伟达第三财季业绩电话会重申，650 亿美元的第四财季收入指引中，没有假设中国数据中心计算收入。

2026 年 2 月 25 日：英伟达把中国数据中心计算收入排除在 780 亿美元的 2027 财年第一季度展望之外。

2026 年 5 月 21 日：管理层再次确认，尽管 H20 出口许可已被批准，中国数据中心计算收入仍被排除在指引之外。

2026 年 8 月 26 日：英伟达重申，由于地缘政治不确定性持续，其前瞻展望中不包含中国数据中心计算收入。

[如 Transformer 的 Shakeel Hashim 所指出的](https://x.com/ShakeelHashim/status/2119530657265147907?a=B3K5_MOnajio9JRlZHs&s=20&ref=wheresyoured.at)，英伟达发言人反复就 Megaspeed 的情况撒谎。这是一贯做法。毕竟，很少有人有兴趣或勇气真正反驳他们的叙事。**Megaspeed 的故事在彭博和《纽约时报》的报道之外，静静躺了一年多。[Culver 的做空报告](https://www.bloomberg.com/news/articles/2026-11-09/spy-themed-short-seller-bet-on-nvidia-s-china-problem-months-ago?ref=wheresyoured.at)也是如此。我会在本周的付费通讯里挖得更深。**

当你不去反驳有权者，就会发生这种事。主流新闻业没能向英伟达问责，没能警告投资者风险，没能推动有权者把事情说清，没能直接谈论这家公司运转方式里那些操纵性的、可疑的、甚至完全不正当的部分。这一切都打着永续增长和更大的[腐烂经济](https://www.wheresyoured.at/the-rot-economy/)的旗号。

任何用「客观」这个词来辩护的做法都极其怯懦。对我描述的任何一件事，你都可以用「据称」，或者「可疑」，或者「故意把事情说糊」（obfuscative）这类词。它们是客观陈述，因为英伟达的行为可疑，并且费了很大力气误导公众对其增长的看法：既包括它与中国空壳公司的往来，也包括有多少收入来自那些实际上把英伟达自己的钱交还回去的 neocloud。

## 中国已经有英伟达芯片。唯一的问题是价值多少个十亿

大家大谈「中国获得强大 AI 的危险」，也他妈的可笑。这已经发生了！中国有英伟达 GPU！他们拥有这些芯片已经很多年了！

[《The Information》2025 年 12 月报道](http://theinformation.com/articles/deepseek-using-banned-nvidia-chips-race-build-next-model?rc=kz8jh3&ref=wheresyoured.at)，DeepSeek 用 Blackwell GPU 训练了它的最新模型！这已经持续多年，被多次报道，细节详尽。不知怎么，在发现黄仁勋有过婚外情之前，这些对英伟达的财报或对整个世界都不相关。

去掉「中国政府」和「黄仁勋在卧室里发出的无论什么声音」，**几乎整个 Megaspeed 故事都已经被彻底报道过了！** 全都在外面！更糟的是，有媒体成员说这不是大事！[Culver 的做空报告在 2026 年 5 月出来](https://x.com/CulperResearch/status/2054623784452120917?ref=wheresyoured.at)，以艰苦的细节解释了到底在发生什么，[包括阿里巴巴／Apex 那笔交易！](https://x.com/CulperResearch/status/2054624217572753679?a=klHbL_6bib0e0QmKOt8&s=20&ref=wheresyoured.at)

每个人都想把这做成一个局部故事：一个好色的 CEO，和一个阴险的中国间谍。它实际上是一场协调的、多层的、把美国出口管制做脏的共谋。如果不是间谍这个角度，它很可能被完全忽略。把发生的一切写出来之后，整家媒体错过这件事的程度变得令人警惕地清楚，因为大部分信息是旧的。

我也几乎看不到讨论：英伟达有多少收入是通过这些非法销售产生的。[我先前写过](https://www.wheresyoured.at/ai-had-better-work-out/#:~:text=NVIDIA%20already%20has%20its%20own%20revenue%20concentration%20problem%20%E2%80%94%2044%25%20of%20its%20first%20half%20FY2027%20revenues%20came%20from%20three%20customers%2C%20and%20in%20Q2%20FY2027%2C%2070%25%20of%20its%20accounts%20receivables%20were%20from%20three%20customers%2C%20with%2016%25%20of%20its%20revenues%20coming%20from%20one.%20One.%20How%20is%20this%20not%20more%20worrying%20to%20people%3F)：

> 英伟达自己就有收入集中问题。2027 财年上半年 44% 的收入来自三个客户。2027 财年第二季度，70% 的应收账款来自三个客户，16% 的收入来自一个。一个。这为什么不让人更担心？

这些会不会全都是光明正大的美国企业？当然可能！但英伟达故意把 GPU 销售的最终目的地说糊，现在让它那些含糊的收入披露成了国家安全问题（取决于你怎么看大语言模型）。没法论证英伟达没有通过一张代理和空壳公司的网向中国卖 GPU。现在真正的问题只剩：多少，卖给谁，什么时候。

# 黄仁勋和 Alice 到底发生了什么？

我不指望特朗普政府会对此做很多事。不过鉴于这件事里的「中国」，以及英伟达的行为有多肆无忌惮，也许我会被证明是错的。

不管怎样，必须问一句：黄仁勋为什么把自己的生活炸了？

[《华尔街日报》报道](https://www.wsj.com/tech/the-chinese-woman-at-the-center-of-a-spy-probe-after-an-affair-with-jensen-huang-7bb406d2?ref=wheresyoured.at)，他在「2024 年初」的一场英伟达活动上遇见 Alice Huang——很可能是指 2024 年 3 月的 GTC——然后在 2024 年 6 月的台北国际电脑展上再次见面：

> 两人后来在 2024 年 6 月的台北国际电脑展上见面。据英伟达商业伙伴 NetThunder 发在 LinkedIn 上的一张照片，他们与技嘉科技的高管一起出现在一场聚会上。技嘉开发和销售装有英伟达芯片的服务器。
> 2025 年 5 月，Alice 在访问台湾期间，被看到在一群科技高管中，与黄仁勋在当地一家餐厅用餐。视频和照片拍到两人互相轻吻脸颊，离开时上了同一辆车。

Alice Huang——一家几乎不存在的「新加坡」neocloud 的 CEO——在聚会上坐在英伟达 CEO 和技嘉（英伟达的巨大合作伙伴）高管旁边。这件事本身就表明他们的亲近，而且（我猜）是黄仁勋试图打动她。

每个男人在某个时点都拼命爱上过一个女孩，并在试图打动她时做过了头。虽然每个人都会试着把这单纯框成生意和性，我提出一种非常、非常不同的看法：黄仁勋真的喜欢这个女人。我敢说，我认为她让他快乐。

[一般的](https://en.wikipedia.org/wiki/Jensen_Huang?ref=wheresyoured.at)[黄仁勋](https://images.wsj.net/im-81272087?width=700&height=466&ref=wheresyoured.at)[照片](https://image.cnbcfm.com/api/v1/image/108447194-1792682505441-108447194-1792682412759-gettyimages-2301328017-2s4a6117_3tcndrih.jpg?v=1792682514&w=750&h=422&vtcrop=y&ref=wheresyoured.at)[有](https://image.cnbcfm.com/api/v1/image/107376496-17085531892023-05-29t061324z_1126856613_rc2381avm3md_rtrmadp_0_nvidia-taiwan.jpeg?v=1710517476&w=720&h=405&ref=wheresyoured.at)[一种](https://s.yimg.com/lo/mysterio/api/81d59b51d1ee6797f0e26a0f464caf8e873d9f98898993c4244538be3e9b1c19/lightyear_networkapi/resizefit_w960%3Bquality_80%3Bformat_webp/https%3A%2F%2Fmedia.zenfs.com%2Fen%2Fla_times_articles_853%2Ffce248a457192cbae287cee85452f69c.jpg?ref=wheresyoured.at)[冷](https://image.cnbcfm.com/api/v1/image/108416313-1792099132044-gettyimages-2299644955-AFP_D3B329K.jpeg?v=1793222589&w=1200&h=1200&ref=wheresyoured.at)[峻](https://images.axios.com/8DKXq9H8OIIqaXt6k-hBsdw-vso=/0x0:3488x1962/1920x1080/2026/11/08/1794167280601.jpeg?ref=wheresyoured.at)。而且，我不愿意这么说，他和妻子 Lori 一起被拍到时，[看起来](https://people.com/thmb/R05HI3yBGvD6m6ulgrVRq9PBQEs=/4000x0/filters:no_upscale\\(\\):max_bytes\\(150000\\):strip_icc\\(\\):focal\\(501x302:503x304\\)/nvidia-jensen-huang-lori-huang-breakthrough-prize-072426-659afa32c4e542808def4c838b0a3019.jpg?ref=wheresyoured.at)[并不特别快乐](https://i.insider.com/6af173578f37e8e0b5bab3bb?width=700&ref=wheresyoured.at)。Lori 是一个受害者：一个好色、贪婪的男人被世界上最明显的美人计套住了。即使在对 Dwarkesh Patel 明显恼火、说[他（黄仁勋）不是「一个醒来就是失败者的人」](https://www.youtube.com/shorts/o3DGK2-mIs0?ref=wheresyoured.at)的时候——同时还在强调英伟达应该把 GPU 运到中国——黄仁勋仍然相对面无表情。

现在，看看他在 Alice Huang 旁边时的脸：

[![会议照片](images/08-smile.png)](https://storage.ghost.io/c/24/d8/24d8fcec-dfba-4f40-a467-823d2941ae46/content/images/2026/11/data-src-image-b88a22be-5e92-4c34-b56c-594dba2b2a4a.png)

这个又大又强、有权势的男人，我敢说，在傻乎乎地爱上一个后来被发现是中国间谍的人之后，在做他自己。黄仁勋可能知道这件事，也可能不知道。为了这篇文章，我看了多得吓人的黄仁勋照片，找不到他看起来这么快乐的其他例子。

而且，像许多有权势的男人一样，黄仁勋是个他妈的懦夫，不肯做那件该做的事：要么在出轨之前切断这段关系，要么先提出离婚再这么做。我不是在原谅他做过的任何事。但一次又一次，男人们拒绝做艰难的决定，转而选择一连串不断复利的、容易却危险的选择，最后在自己脸上炸开。

大多数人会用性和一场更大的骗局来描述这段关系，他们也许确实是对的。也许存在一个世界：黄仁勋从「费曼式」地和一个外国特工上床里找到一种刺激，同时帮她获取价值数十亿美元的 GPU。也许他完全不知道，但那会让他成为活着的最蠢的男人之一。

我认为现实更悲哀一点。黄仁勋对 Alice 有（或曾经有）真感情，她让他感到活着。他和其他那么多男人一样，选择一个接一个地做出愚蠢决定来打动她，干出了现代社会里最糟糕的一些操作安全例子（我指的是反复和她一起被拍照、被录像，还有把价值数十亿美元的 GPU 卖给她）。

这个男人身家 1500 亿美元，很可能会被[女装的兔八哥](https://www.youtube.com/watch?v=Lpg-w2W1-GI&ref=wheresyoured.at)骗到。

# 黄仁勋是个失败者，英伟达应该解雇他

[尽管他声称自己醒来不是失败者](https://www.youtube.com/shorts/27ILu_7plKM?ref=wheresyoured.at)，那么多钱和权力也保护不了这个男人的心，或者那话儿。看来黄仁勋的并行处理也不足以阻止阴险的中国人设下历史上最明显的美人计。

多少钱、多少权力，都挡不住一个缺乏安全感的男人拒绝为自己的感情或挫败负责。黄仁勋相信，他可以按自己想要的任何条件得到自己想要的任何东西。走在那条线上，他被烧到了。他以为自己聪明到能跑赢后果。他不在乎妻子，不在乎公司，不在乎国家安全，除了他对 Huang 女士（Alice）做的或和她一起做的，其实什么都不在乎。

而且像每一个又大又蠢的混蛋一样，他以为永远不会有坏事发生，没人会发现，英伟达把客户地点说糊的方式会把他的私情和 Megaspeed 的销售藏住。当 Megaspeed 曝光时，我敢打赌，他以为媒体和特朗普政府会干脆放着不管。直到 Alice Huang 被揭露是中国特工之前，这确实是真的。

在某些方面他是对的。我反复说过，Megaspeed 的故事已经被公开知道一年多了。2025 年末，彭博和《纽约时报》都以详尽细节解释过。[我自己在 2026 年 3 月的报道](https://www.wheresyoured.at/the-ai-industry-is-lying-to-you/#:~:text=Huang%2C%20didn%E2%80%99t%20know.-,This,-also%20isn%E2%80%99t%20even)和[Culper 5 月的做空报告](https://x.com/CulperResearch/status/2054623784452120917?ref=wheresyoured.at)也写过。妈的，[2026 年 10 月 28 日我和 Jon Stewart 的访谈，七分钟处我就提到了 Megaspeed](https://youtu.be/3sDzlv-VI2U?si=zG2KjawZjtu9Spi-&t=421&ref=wheresyoured.at)。直到 Huang 女士为中国情报机构工作的消息爆出之前，屁事都没发生。

媒体高兴地继续报道英伟达发给随便哪家 AI 公司和 neocloud 的每一笔十亿美元刺激，却一次都不提那件明显、明目张胆、在光天化日之下进行、并且有长篇报道、有图片、有证据的 GPU 走私操作。主要因为英伟达拒绝承认。

即便现在，黄仁勋的脏生意已经摊在所有人面前，在我能找到的任何访谈里，英伟达仍未讨论 Megaspeed 本身，也没被问到。[Jim Cramer](https://www.cnbc.com/video/2026/08/26/watch-jim-cramers-full-interview-with-nvidia-ceo-jensen-huang.html?ref=wheresyoured.at)、[Emily Chiang](https://x.com/edzitron/status/2119620729721258400?ref=wheresyoured.at)，以及其他任何坐在黄仁勋面前却没有直接问这件事的人，都应该感到羞耻。

> **旁注：** 我要补充，《时报》和彭博都还盯着这个故事。彭博的 Ian King 尤其有长期反驳这家公司的记录。
> 尽管如此，我认为主流媒体的绝大部分一直在积极给英伟达的形象梳妆。现在有人愿意开始问这家公司难看的问题，唯一的原因是现在这么问是安全的。

任何试图声称这与英伟达整体业务「无关」的人，都是他妈的冤大头。我们有有力证据表明，英伟达一直在用中国走私操作灌大收入，而且这样做了多年。公司最高层很可能知道。

在一个理智的社会里，在 AI 泡沫之外，这本应导致黄仁勋和总法律顾问 Tim Teter 立即辞职。

让我们把一件事说清楚。黄仁勋不是一个「[了不起的人](https://www.businessinsider.com/nvidia-investigation-jensen-huang-affair-smart-people-2026-11?ref=wheresyoured.at)」。他是骗子，很可能是个恶棍，是操纵者。基于我读过的所有报道，他现在就该戴上手铐。黄仁勋的行为像个懦夫和失败者。他做的事简直糟糕透顶：出于国家安全的原因，出于它有多肆无忌惮，也出于他给家人、尤其是结婚 40 年的妻子带来了多少难堪和羞辱。

在谈到黄仁勋很可能违反了美国关于向中国销售英伟达 GPU 的制裁之前，这已经是一件极其差劲的事。他不是「好人」，也不是「一个好的人」。他是一只可怕、贪婪的蟾蜍，太好色，也太贪。他想要性，他想卖更多 GPU，然后他把这两件事并行跑起来，「Grace Blackwell 式」。

结婚几十年后再和另一个女人上床，不是「失误」。把数十亿美元的 GPU 卖给那个女人的公司，不是「失误」。反复让公关人员撒谎，不是失误。用总法律顾问去恐吓商务部，让它对你明显的恶行移开目光，也不是失误。

除了其他一切之外，黄仁勋是「身为男人意味着什么」的一个真正令人难堪的例子。作为美国股市上最大公司的 CEO，也作为整个 AI 泡沫的基石，他要做的只是继续卖 GPU，以及干脆把一些 GPU 卖给 Alice Huang，不要弄上那些乱七八糟的浪漫。但他那毫无价值、怯懦、意志薄弱的屁股控制不住自己。

如果你是一个男人，因为对 AI 产业或对男人总体的忠诚，觉得必须为黄仁勋辩护，你就是个巨大的失败者，而且有佃农的心态。

科技产业应该直接拒绝黄仁勋这种意志薄弱、道德腐败的失败者。作为世界上最富有、最有权势的人之一，我们应该在法律上和社会上，以能想象到的最高标准要求英伟达的 CEO。这包括因为他让妻子、家庭、公司和国家难堪而把他钉上十字架。

从循环融资，到不忠，到谎言，到恐吓，到上述一切他妈的肆无忌惮，黄仁勋做的每件事都令人厌恶，也应该被这样对待。

还有，别忘了[他在超大规模云厂商需要之前好几个月，就把价值数十亿美元的 GPU 强塞给他们](https://www.wheresyoured.at/ai-had-better-work-out/#we-already-have-an-oversupply-of-gpus-with-amazon-warehousing-billions-of-dollars-of-gpus-%E2%80%9Cwith-no-clear-forecasted-path%E2%80%9D-for-them-to-be-installed)，[结果大幅推高了内存和所有消费电子的价格](https://www.wheresyoured.at/premium-the-haters-guide-to-the-memory-crisis/)。这一切都是为了给英伟达制造永续增长。这是真正可怕、不道德的行为：为了让一家公司达到季度收入预期，让数十亿人的生活变差。为这种做法辩护的人，也有佃农的心智，并且全身心地渴望封建领主那种虐待式的控制。

英伟达应该立即解雇黄仁勋，连同它的总法律顾问。美国政府应该立即对 Megaspeed 及所有关联对手方、以及英伟达内部任何监督过走私操作的人，启动刑事调查。证券交易委员会应该彻底调查英伟达的收入确认标准。美国政府应该制定监管标准，让它的这些手法成为非法。

如果你不同意，你就是在主张腐败和欺诈的人以任何代价获利。黄仁勋这样的男人，是科技产业令人厌恶的原因。在它清除这些道德上令人反感的蠢货之前，我们整个社会都会受苦。

* * *

如果你喜欢这篇文章，应该订阅我的付费通讯。订阅链接：[一年 70 美元](https://edzitronswheresyouredatghostio.outpost.pub/public/promo-subscription/w1KX6aWthd?ref=wheresyoured.at)，[一季 18 美元](https://edzitronswheresyouredatghostio.outpost.pub/public/promo-subscription/pJMqFLQQw0?ref=wheresyoured.at)，或[一月 7 美元](https://edzitronswheresyouredatghostio.outpost.pub/public/promo-subscription/iT6Np52ZmU?ref=wheresyoured.at)。

周五的付费通讯会接着讲这个故事。关于英伟达、Megaspeed，以及 AI GPU 非法流入中国，我们有很多话要说。你不会想错过。

想联系我，尤其是如果你手里有 Anthropic、OpenAI 或 AI 泡沫里其他公司的猛料，请在 Signal 上找我，号码是 ezitron.76。我在彭博终端上也能通过 IB 联系。
