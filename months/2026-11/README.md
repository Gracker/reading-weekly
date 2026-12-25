# Gracker文章精选-2026-第十一期

十一月以 X 长文为主线。Claude Code 团队讲怎么收敛一夜五十轮的审查回放，Uber 公开一个月一百万次技能调用之后的三层治理，Addy Osmani 把「验证也可以被缴械」拆成几个能随手用的自检问题，Anthropic 用宝可梦一局里记错洞口方位的例子讲智能体记忆怎么纠错。调研稿只收核对出矛盾或边界的那部分，核对表和索引不进。Android 留五篇有一手发现的：三份 ANR Trace 各自能证明到哪一步，SM8850 没有小核为什么 Raster 只剩两个核，五家 ROM 同时崩溃的 Provider 顺序。泛健康晨报收 25 篇，每篇的可读处在它拦住了哪句宣传式结论，集中在健康一节末尾。

本期收录 108 篇。外文文章先放中译，随后附原文。新增的译文、提要和编注有 AI 参与。

EPUBCheck 5.4.0：0 错误，0 警告。

`Gracker-2026-11.epub` · 96215158 字节
SHA-256：`4d7c66e2c9a884ea1af87293098bf26a901b733741ccae639864dd3e83b7a0c9`

## 和智能体一起工作

01 · 调研 · Claude Code settings.local.json 密钥落盘

Apiiro：GitHub 公开 104,185 份 Claude Code settings.local.json，1,122 份含真实密钥。「不再询问」把整条含密命令写成 allow 规则落盘。

02 · [从业务的视角去了解 super agent 解决了什么问题](https://x.com/I_am_oil_oil/status/2117853453791940821)

全站测试要跑十分钟，为什么新要求还得等？欧呦解读 DeepSeek 的设计，用同一个测试比较整轮排队、两步之间插话和后台运行，说明什么时候需要停掉旧任务。

03 · [毫无保留地分享一下，我是如何让Claude、GPT和Gemini完美协同的。](https://x.com/Khazix0918/status/2124680457623425334)

卡兹克按性格给三家模型分工：Claude 居中听需求、拆任务、验收，Gemini 独立出方案并改文案，GPT 写后端、做审查。财法助手连退三轮后，他只拦能说清触发路径的严重问题，两轮不过就自己拍板。

04 · [用 Fable 5.2 当顾问绕开周限额的实测](https://x.com/mylifcc/status/2124669510430974129)

mylifcc 的 X 帖转述「Fable 当顾问不耗周限额」的技巧，所链 Reddit 评论区多是反证；paddo.dev 实测：顾问调用不动 Fable 周表，但整段上下文计入套餐限额。

05 · [Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku](https://claude.dev/blog/which-claude-model-should-you-build-with)

选模型要算做完一件任务的总花费。Addy Osmani 用缓存读价和长提示分档说明，哪些阅读可以拆给小模型，哪些判断仍该留在主模型。

06 · 2026-11-18 调研 · Code Mode 文档上线

Code Mode 文档上线后：终端里批调工具，开关只认用户环境变量，与 Chrome、computer use 互斥。自动审查看不见运行时的值，文档没有 37%，本机未做对照。

07 · OpenAI 公开怎么管 OpenClaw 类持久 agent：公司里超过 500 个后台实例

OpenAI 把持久 agent 当成会改配置的承包商，拆开可信配置面和不可信执行面，用沙箱、凭证代理和第二模型过滤支撑 500 多个后台实例。复制时，环境变量排除令牌盖不住文件里的凭据。

08 · Claude Code verification 证据环与 iOS 模拟器 · 深度调研

并行 agent 的上限是能不能交出可核对证据。端到端防单测和实现共享误解，性质测试防示例盲区，差分测试防迁移时的静默漂移。检查规则要放在本次改动够不着的路径。

09 · [OpenAI 的性能工厂如何让 ChatGPT 保持快速响应](https://openai.com/zh-Hans-CN/index/how-openai-performance-factory-keeps-chatgpt-fast)

告警不再只贴进 Slack。OpenAI 用另一轮 Codex 质疑诊断，100 项里 70 项被评为准确。工程师决定是否合并；部署后若没回到基线，就重新排查。

10 · [AI 会干掉 React Native 吗？](https://juejin.cn/post/7700822035409928246)

Shopify 回到 Swift 和 Kotlin。RockByte 记下 12 周只指 Shop，主应用当时还在迁。分开写的成本下降了。运行速度不是切换理由。逻辑可在命令行快验，界面仍要实测。

11 · [Why Am I So Tired If AI Is Doing All the Work?](https://terriblesoftware.org/2026/11/11/why-am-i-so-tired-if-ai-is-doing-all-the-work/)

两小时后打开代码差异，刚看出眉目又被另一路打断，上下文得重来。作者建议把复核算进工期，积压先收几件，再决定接不接新的。

12 · 调研 · Codex 0.171 默认 Sol 与 TUI workspace

Codex 0.171 把目录默认模型改为 gpt-6.2-sol，TUI workspace 默认开；核对表把显式 model、沙箱 workspace-write 和本地 /rc 分开。

13 · 2026-11-11 调研 · Cursor Projects multiplayer 共享板与按人计费

Cursor Projects 多人版里任务板和 Context 共享，个人 store 与私聊仍按人计费；别人 agent 的消息按不信任输入进只读侧聊，分享要 team 与 3.26.13。

14 · 调研 · AI Studio Android 全栈 Firestore 与上架边界

核对表梳理 AI Studio Android 全栈能力：自动开 Firestore、Auth 与 App Check，三种安装路径，并钉住官博与文档关于账号要求的矛盾。

15 · 调研 · Code Mode 云提供商与 331

Claude Code 2.1.331 起，Bedrock、Agent Platform、Foundry 等云提供商的终端会话可开 Code Mode；文档列出账号条件，并写明不能经转发层。

16 · 调研 · Mika Android Phone Agent

核对表梳理开源手机代理 Mika：手机 APK 内的 agent 用后台虚拟屏操作 App，模型自备，默认询问模式只在下单付款前先问，作者未真机安装。

17 · 调研 · Gemini 4 Neon 与 Orchestrator 选型

Neon 上线后的选型核对：接口 1M 与 Antigravity 不超过 512K 分列，企业档没有 Orchestrator。价格和榜分摘自官博与文档，本机未跑对照。

18 · Claude Code 2.1.330：企业 Admin 登录后，设置和模型请求听谁的

Claude Code 2.1.330 起可登录企业 Admin Console 组织。草稿理清 settings 优先级、两条企业下发路径，以及本机已有 managed 设置时控制台被忽略的前提。

19 · [External sandboxes for coding agents](https://simonwillison.net/2026/Nov/17/external-sandboxes-for-coding-agents)

Simon Willison 把编码代理留在沙箱外，只让待执行的代码进沙箱。三套实现共用本地接口，并用允许名单和占位令牌把密钥留在主机上。

20 · [Super-agent 设计探索：迈向更自主的 Agent 系统](https://mp.weixin.qq.com/s/zoS7GlReWPhfCjENGxXCdg)

四种方案各跑五次，用计时工具模拟编码。提示优先委派仍有一次主会话自己做。双层调度的回复耗时更稳定；去掉直通，耗时相近，路由决策多约三成，读缓存的 token 多约 37%。

21 · [How I Built the Most AI-Pilled Company in the World](https://x.com/jsnnsa/status/2115623382721126826)

Spawn 的 AI 评委查到旧答复就据此裁决，注明出处。问题问错了就退回，碰到没先例的判断就等人。人指出它判错了哪里，下次它还能读到。

22 · [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory)

两款模型各玩一局宝可梦，记得少的那款拿了更多徽章。另做数据库问答时，限定只记失败，两款 Opus 都丢掉了记忆带来的大部分提升。游戏里，Claude 还靠回查会话记录纠正了记反的方位。

## 如何判断模型的表现

23 · [姚顺雨清华姚班分享文字稿笔记](https://x.com/hocyzon/status/2123289962728833347)

幻觉工程师整理了姚顺雨面向姚班分享的 22 条笔记。从小规模实验的局限到团队怎么分配资源，贯穿其中的问题是：哪些结果值得据此做决定？

24 · Claude Code 任务 framing：变慢、超时与 sabotage 措辞

同一套 Claude Code 只改任务说法，初轮 kernel 质量落差被传得很宽；加样后质量差收到约 7%，置信区间含零，步数和耗时上升仍在。1200 秒超时帽会把没做完的会话算进头条里的质量差。

25 · [不推荐任何人用 GPT-6.x Sol 来写代码](https://zhuanlan.zhihu.com/p/2108201810620171211)

同一基线、四个隔离环境跑 TagTag 两步验收，四路都通过。作者读代码后认为 GPT-6.2 Sol 把两步焊进表和状态机，6.1 还写死测试群名；隔离更严，不等于好接手。

26 · [Are vibe-coded games making me a substance dualist?](https://rakhim.exotext.com/are-vibe-coded-games-making-me-a-substance-dualist)

玩起画面挑不出大毛病的《Saltline》，Rakhim 仍觉得操作和声音没有人味。他也承认，做得好的 AI 画面，自己可能根本没留意。

27 · [Report from the Vatican](https://garymarcus.substack.com/p/report-from-the-vatican)

Gary Marcus 记下梵蒂冈一场会。教皇把 AI 的用途、人格和武器交回给人的选择。他自己用编造法律引用的例子说明，预测得像，不等于听得懂指令。

28 · [GPT-6.2 Astra and GPT-6.2 Sol](https://simonwillison.net/2026/Nov/17/gpt62-astra-and-sol)

Simon Willison 用同一段扬克斯机甲动画试了 GPT-6.2 Astra 和 Sol，两版变形都不够好。文中列了价格，并记下模型中途追问看不懂的内部文件名。

29 · OpenAI 发了 GPT-6 Cyber：能力分、越界分，谁能调用，三行分开读

GPT‑6 Cyber 发布时要分开读三行：ExploitGym 能力分、Honeypot 越界率、Daybreak 调用门。这篇草稿逐行核对官方数字，并写明榜单和战役数字都是 OpenAI 自报。

30 · [Pluralistic: Separable (03 Nov 2026)](https://pluralistic.net/2026/11/03/nobody-is-home/)

有了留声机，听见演奏也未必有乐手在场。多克托罗从陶哲轩与 ChatGPT 的对话里看谁出题、谁定方向，又借七桥问题追问：解出一道题，能给后来人留下什么方法？

31 · [How Uber Evals 1 Million Agent Skill Invocations a Month](https://x.com/UberEng/status/2125008806249930999)

Uber 的智能体单月调用 Skill 超过 100 万次。两个并发会话共用临时文件，改乱了彼此的拉取请求。团队让智能体上报这类故障，再把报告变成回归测试。

32 · [How the Claude Code team does code review](https://x.com/addyosmani/status/2114604912520921136)

两个智能体一个改代码，一个审代码，一夜来回了五十多轮。Claude Code 团队追查每轮报出的问题何时引入，据此调整复审范围，并用过去的事故检验审查效果。

33 · [Critical thinking when agents do the work](https://x.com/addyosmani/status/2117512471930167377)

向智能体提问前，先写下自己的猜测。测试通过后，再问它证明了什么、漏了什么。Addy Osmani 用这两个习惯提醒开发者，交付后仍得自己解释当时的选择。

34 · [My Least Favorite Example in Software Engineering](https://buttondown.com/hillelwayne/archive/my-least-favorite-example-in-software-engineering)

Hillel Wayne 说，列表反转两次能讲清属性测试，却很难让人想到自己的项目该测什么。他举了两个例子：怎么操作网页都不该报 500，连续调用 API 也不能破坏数据模型的不变量。

35 · [The U.S. Census Bureau and “Super Intelligence”](https://simonwillison.net/2026/Nov/2/census-bureau-super-intelligence)

美国雇员至少 250 人的企业中，2025 年 9 月约 12% 用 AI 生产商品或提供服务。改问任一经营职能后，2026 年 2 月约 30% 答是。两者不能直接比较。

## 设计与工程取舍

36 · [Paul Christiano – We could be 12 months away from AIs that can overthrow the government](https://www.dwarkesh.com/p/paul-christiano-2)

保罗把一年内出现超智能和能否接管拆开。不减速时，他估计前者约三分之一；接管风险更接近一成，全速且不做会明显拖慢的预防，还要更高。他主张在权重和算法被拿走前，先停预训练和强化学习的算法进展。

37 · [Flutter 官方表示：AI 时代代码越来越容易写，为什么还要一套代码库？](https://juejin.cn/post/7699414277584797734)

结账重试后，旧请求才返回。假如一端丢弃它，另一端照样写回，两端各自通过测试也可能显示不同结果。恋猫de小郭用这个例子解释维护两套代码要多验什么。

38 · [我把 0.6B 大模型塞进安卓手机：596 秒到 10 秒](https://juejin.cn/post/7702408998457344026)

张益达Yida 把记账模型的输出从七个字段减到四个，手机复用引擎后每张图耗时 8.4 到 11 秒。可删掉区分实付和单价的提示后，复测 30 张截图，有一笔从 14.5 元记成了 10 元。

39 · [Making a Website in 2026](https://blog.jim-nielsen.com/2026/making-websites-in-2026)

给网站加个留言墙，谁来选数据库？Jim Nielsen 从 Pete 的建站经历谈起，追问工具为何推荐某家服务，又为何只告诉用户扣了几点，却不直接显示花了多少钱。

40 · [Glue work is still harmful in the age of AI](https://seangoedecke.com/glue-work-is-still-harmful-in-the-age-of-ai)

没人读的例行报告可以交给大模型，问进度、回同事消息还得自己写。Sean Goedecke 谈工程师该在什么时候主动补位，又该让哪些流程就此失灵。

41 · [Audience capture](https://seangoedecke.com/audience-capture)

浏览量涨了，认真读文章的人却可能悄悄离开。Sean Goedecke 对照自己爱写的冷门文章和引来热议的行业感慨，解释为什么还得靠寥寥几封来信判断有没有打动读者。

42 · [Qwen 3.8 27B on my laptop can interpret model weights, too](https://simonwillison.net/2026/Nov/3/qwen-can-interpret-model-weights)

Simon Willison 让笔记本上的 Qwen 不用工具，凭权重猜游戏。它认出了吃豆人、Pong 和打砖块，却把 Freeway 也猜成了吃豆人。

43 · [The AI fatfinger economy has come for my receipts app](https://pluralistic.net/2026/11/04/genius-scan-is-neither)

给收据改名时，Cory Doctorow 习惯点一下「x」清空日期和时间。原位换成 AI 广告入口后，他得按 16 次退格键，还凭肌肉记忆点出了约 100 次广告。

44 · [LLMs are not superhuman at reading and writing neural network weights](https://seangoedecke.com/llms-are-not-superhuman-at-reading-and-writing-neural-network-weights)

Astra 看权重猜游戏时，输入通道有标签。改 Qwen 时，它能用 Python，修的是长输出陷入循环的问题。作者认为，这两项结果还不足以证明它做研究比人强。

45 · [Just a little AI resistance, as a treat](https://shkspr.mobi/blog/2026/11/just-a-little-ai-resistance-as-a-treat)

Terence Eden 报告了日历邀请的格式错误。两封回信都说已转交，第二封却特意感谢他指出了哪里出错、怎么修。这个细节让他觉得，总算有人读过他的诊断了。

46 · 2026-11-03 调研 · OpenAI Pando

OpenAI 公开 monorepo 的 Git 服务端 Pando：按分支因果一致地写、packfile-uri 发下载链，数字均为厂商自报；读多分支没有全仓快照，社区样本称瓶颈在阅读与语义错误。

47 · 调研 · Kitesurf 开源 agent 浏览器

Kitesurf 开源后的主张与证据分层：官方称 CPU 和内存省 3 到 7 倍，墙钟慢 1.7 到 1.8 倍；classmethod 单次对照 9 题答对 8 题；自建要 Access 鉴权。

48 · [让人类交出方向盘：特斯拉FSD十三年的冒险、争议与进化](https://www.youtube.com/watch?v=2pZ9Gl7qVUo)

硅谷 101 请前特斯拉和 Waymo 工程师讲 FSD 十三年：拆雷达后，平面框表达不了挖掘机臂下能不能过，三维占用要靠自动标注和少量采集车补真值。

49 · [Running the full server-side Datasette Python app in the browser with service workers and Pyodide](https://simonwillison.net/2026/Nov/17/datasette-lite)

Simon Willison 重写了浏览器里的 Datasette：服务工作线程按会话前缀把请求送回对应实例，多个标签页才不会共用一个环境。旧版把 HTML 塞进页面，脚本跑不起来。

50 · [Flutter Android 性能修复：8 个大核的手机，Raster 居然只跑在 2 个核上？](https://juejin.cn/post/7703474285394657318)

SM8850 没有传统小核，Flutter 按最高频率把六个性能核当成效率核，Raster 只剩两个超大核。突发帧常在频率爬上去之前结束。放开后，详情页中位数从 1.48 毫秒降到 1.24 毫秒。

51 · [流式回复结尾的那一下闪：逐帧定位 Compose 聊天列表的三处布局跳动](https://juejin.cn/post/7699427841725726771)

流式回复结尾约 200 毫秒里有三次下跳。切块停在单独的等号或减号上，上一行会被升成标题；落库换 id 会清空块级公式；未闭合公式按源码显示，闭合后更矮。修法都是让中间态只往上推。

52 · [主线程明明是空闲的，为什么仍然 ANR？3 个真实 Trace 的证据链复盘](https://juejin.cn/post/7674103602086264875)

三份线上 Trace 把已确认的触发、采样时状态和还缺的因果拆开。没有焦点窗口，可以确认输入超时；Reason 丢了，就只能写证据不足；栈顶的监控入口也不能单独升为根因。

53 · [Examples are the best documentation](https://rakhim.exotext.com/examples-are-the-best-documentation)

Rakhim 写，人在项目之间跳着查文档，一个带结果的短例往往就够，正式参考却先要人记住参数符号。他拿 Python 的 max 作例，并指向 Clojure 社区把相关函数的例子放在同一页。

54 · 调研·GPT-Live + Decisions + WebMCP 语音店拼装

OpenAI 语音店账单与工具边界：GPT-Live 按分钟计 Active/Standby，后端另计；Decisions 按输入 token 计、不收输出费；WebMCP 页内工具限桌面内置浏览器。

55 · 2026-11-13 调研 · Claude Code 2.1.323

Claude Code 2.1.323 当天，对外叙事是 Code Mode，升级时更常碰到插件版本区间硬挡，以及不认识的模型被按 1M 假设。当天文档仍是 404，笔记没有编开关步骤。

56 · [Stacked diffs with Maiao](https://entropicthoughts.com/stacked-diffs-with-maiao)

kqr 用两张提交图说明，堆在同一分支上的独立改动看起来会像互相依赖。git 能否干净摘取，也不能单独证明有没有依赖。Maiao 把由此产生的 pull request 手续收成一条命令。

57 · [How do you implement a random-access database when you don't have random-access external storage?](https://devblogs.microsoft.com/oldnewthing/20261103-00)

Raymond Chen 写 Apple \]\[ 电话簿在只有磁带时如何存数据：程序不能控制走带，就把号码写入自己的 DATA 语句，保存程序即保存数据，两次装带并成一次。

58 · [同一个 App，五种手机五种死法：2026 年 Android 五大 ROM 兼容的 8 个真实坑](https://juejin.cn/post/7708649352419852339)

作者以健康南京 App 在五家国产手机新系统上同时崩溃为起点，复盘后台保活、推送、悬浮窗、WebView、隐私审核、商店资质 8 个坑的机制和处理，落点是把坑沉淀成检测和流程。

59 · [反编译后只剩 2 个类：一次自研 DEX 壳加固的完整复盘](https://juejin.cn/post/7711653850549354547)

一个组件化 Android 应用自研 DEX 壳的复盘：DEX、SO、H5 整体加密，启动时还原，记下 ClassLoader 替换兜底、多进程还原加锁、ARouter 缓存预写六个坑与能力边界。

## 产品、团队与生意

60 · 2026-11-08 调研 · 强制 agent 一年后与审查瓶颈

强制 agent 约一年后，产量和审查要拆开看：新开合并请求的合并率约 62.7%，低于基线 86.1%，审查时长 +56.1%。写码劳动下降，审查劳动上升。3 倍仓库标明是个案。

61 · [The NVIDIA Bubble](https://wheresyoured.at/the-nvidia-bubble)

Ed Zitron 用英伟达给客户注资、回租芯片和兜底租约的交易，说明芯片订单可以和终端需求分开。黄仁勋离开后，这套做法是否还能继续，是他要追问的事。

62 · [Goodhart's Law, but We Already Spent All Our Money](https://idiallo.com/blog/we-spent-all-our-money-goodharts-law)

Ibrahim Diallo 记录公司四年里的四次 AI 培训：禁止、谨慎使用、比赛谁用得多，最后限制 token。他认为花出去的钱正在被当成 AI 重要的证据。

63 · [10 Years on Mastodon](https://shkspr.mobi/blog/2026/11/10-years-on-mastodon)

Terence Eden 写在 Mastodon 的 10 年。开放接口让他能自己写交互软件；他仍缺限制回复，以及屏蔽后把回复从帖串拿掉。人一多，垃圾也多，合适规模他自己不知道。

64 · [Jensen's Bizarre Adventure](https://wheresyoured.at/jensens-bizarre-adventure)

Ed Zitron 把英伟达的收入地理口径、过手公司和出口调查串起来，质疑对中国零收入的说法。私生活不能证明个人动机。

65 · [Running Dry](https://wheresyoured.at/running-dry)

Ed Zitron 对照 OpenAI 新一轮 110 亿美元融资和算力开支，并拆开 Anthropic 招股书里的现金、短期投资，以及义务表没有列入的承诺。

66 · [AI 泡沫破裂的前夜](https://x.com/oran_ge/status/2116337749171360048)

AI 概念股大跌之际，作者追问 AI 除替代岗位外还创造了什么增量价值。他用蓝莓降价、搜索截流、字节把大部分现金投入 AI 基建等例子，推演供给激增与中间环节消失如何压缩收入。

67 · [写在美股回落前，“估值教父”拆解美股真相和他的仓位选择](https://x.com/MrPingChecks/status/2111622218744823819)

达摩达兰复盘 2026 年 9 月后的美股：AI 资本开支一边推高整体盈利，一边压低自由现金流和股东回报；隐含股权风险溢价跌破 4% 意味着什么，投资者面对这场 AI 豪赌有四种站位。

68 · [中国LLM讨论纪要](https://mp.weixin.qq.com/s?__biz=Mzg3OTg3NTY1OA%3D%3D&mid=2247492486&idx=1&sn=871f27cecf739a57fc03f9369963f9d0)

一份买方关于国产大模型的讨论纪要：反蒸馏抬高追赶成本，RSI 后算力将取代研究员成为瓶颈，闭源降价挤压国产提价逻辑，并谈到智谱路线、Bedrock 分成和 AI 制药的分歧。

69 · [【🎧News English - AI 泡沫要破了嗎？】城堡投資執行長格里芬：AI近乎肯定正處於泡沫之中｜人工智能革命不代表所有公司能賺錢｜2000年網路泡沫的啟示｜AI時代機遇與危機｜英語｜新聞練習](https://www.youtube.com/watch?v=SdJSfKNaro4)

Ken Griffin 在 Citadel 年会谈 AI：博士级研究从四到六周缩到数小时，研究叙事靠人、交易最自动化；GPU 过剩与使用寿命动摇投资假设，泡沫常与科技革命相伴。

70 · [“It Gives Great Demo”](https://blog.jim-nielsen.com/2026/it-gives-great-demo)

Jim Nielsen 借乔布斯谈触摸屏笔记本的旧视频：演示很好看，用久了胳膊会酸。他的判断是，演示让人注意到产品，好产品却常常让人忘记它还在，人也有靠演示过活的。

71 · [Bad ideas that aren't bad anymore](https://devonestes.com/bad-ideas-that-arent-bad-anymore)

等同事审完代码成了瓶颈。埃斯蒂斯的团队试了约一个月：Claude 提交改动，工单负责人审核。CI 通过、Greptile 没发现问题，负责人也有把握才合并。

72 · [Fast and slow ways to improve your reputation](https://www.seangoedecke.com/how-to-get-assigned-interesting-work/)

经理怕项目搞砸，常把机会留给信得过的人，其他人就更难积累经验。你可以靠一件件小事赢得信任，也可以冒险自己找项目做。想靠同事的认可早点接手重要项目，得有个能识才、肯说真话的团队。

## 历史和制度

73 · [后 AI 时代最重要的问题](https://mp.weixin.qq.com/s?__biz=MzY4MjUyNDUzOA%3D%3D&mid=2247483682&idx=1&sn=43f7fec0c876ef263c318214d917572d)

冯骥认为，同行把效率翻倍、报价砍半之后，用不用 AI 就不再是个人选择。他拿《GTA6》和生成式小游戏对照，说创作门槛降了，分发和算力仍把人挤在中间。他主张按人分红。

74 · [Pluralistic: Formalities (31 Oct 2026)](https://pluralistic.net/2026/10/31/burn-berne)

Cory Doctorow 用电话簿和俳句说明，版权保的是人的创作，不保苦力，也不保机器生成的成品。公司若还想独占，就得自己把 AI 产出和人工修改登记清楚。

75 · [The EU should go big and hard over border IT failure](https://pluralistic.net/2026/11/10/worst-of-all-worlds)

申根出入境系统拖到 2025 年 10 月才上线，预算翻倍，边检仍经常停用。Cory Doctorow 问：诉讼不公开，公众怎么判断是谁没把系统做成。

76 · [My Empire of Sunshine and Roses](https://geohot.github.io//blog/jekyll/update/2026/11/18/my-empire-of-sunshine-and-roses.html)

George Hotz 用反事实衡量改变世界。他问办公室为何还在，又问 10 倍花费换两倍速度、100 倍换三倍速度值不值。他希望公平市场和许多独立中心。

77 · [Prove you are not a child](https://idiallo.com/blog/prove-you-are-not-a-child)

Ibrahim Diallo 赞成限制儿童使用社交媒体，同时反对上传证件或向系统报年龄。他写道，要自证并非儿童的是成人，数据一过线就有泄漏可能。

78 · [Revisiting Leander v Sweden and Big Brother Watch](https://berthub.eu/articles/posts/revisiting-leander-and-big-brother)

Bert Hubert 重读 Leander 与 Big Brother Watch：1987 年锁着的瑞典纸档已被视为干预。他认为 2026 年只采集、只存储的泄露风险大得多，口头说小心已经不够。

79 · [Autodoxing](https://pluralistic.net/2026/11/02/agony-verification)

要认出谁是未成年人，就得先给所有人建身份记录。Cory Doctorow 顺着保护孩子这个目的往下推，说明采集范围怎样越扩越大。

80 · [Pluralistic: Remembrance of proteins past (17 Nov 2026)](https://pluralistic.net/2026/11/17/mississippi-gosh-darn)

Cory Doctorow 从密西西比参议员「蛋白质有很多种」写到链式 CPI：更便宜的替代被当成没有损失，用来压低福利和税级调整。他认为定性偏好被写成了事实。

81 · [Enshittifiers groom us for scammers](https://pluralistic.net/2026/11/18/malice-v-incompetence)

银行催你马上装陌生应用，你照卡背面的号码打回去核实，却只听到机器人胡说八道。多克托罗追问：正规机构天天让人破例，骗子的要求听起来还能有多离谱？

82 · [We need more goat sacrifices](https://experimental-history.com/p/we-need-more-goat-sacrifices)

阿肯色州给医保加了工作要求，参保人数下降，就业没增加。纽约大学医学院免学费后，申请量涨了 47%，生源和专业选择变了吗？马斯特罗扬尼追问：项目开始前，谁说清了怎样才算成功？

## 科学与健康

83 · 泛健康晨报 2026-11-19

健康焦虑线上干预综述纳入16项研究2581人，主要效果只取6项随机试验585人；核心症状有改善信号，一般焦虑抑郁未见明确改善，主结局证据确定性低。

84 · 泛健康晨报 2026-11-06

替尔泊肽涨价前后的用药变化与百日咳疫苗有效性两项研究，分别说明一年减重百分比只覆盖有随访记录的人，接种后仍发病的个例回答不了人群保护。

85 · 泛健康晨报 2026-11-09

瑜伽试验的整体结果与坚持者分析、过敏原阳性不等于临床过敏、健康应用写着随机对照试验时仍要看对照与测法，三项研究各自给出边界。

86 · 泛健康晨报 2026-11-14

自然路线与城市路线各走一次，21项研究未见一致额外的短期心率、血压收益；比较对象是两类户外路线，没有不活动对照，心理恢复与长期预防仍未回答。

87 · 泛健康晨报 2026-11-15

43名65–85岁健康老人补充8周omega-3藻油，一次离心伸膝训练后的力量恢复未显示更好；逐时点力量差异不足以断言有害，血液指标也要看组间比较。

88 · 泛健康晨报 2026-11-21

行为方案与减重药的比较不是随机、照护者睡眠分析只用了试验基线、PCOS 与哮喘的比值比不能读成个人发病率，三项研究讲的是设计边界。

89 · 泛健康晨报 · 2026-11-28

泛健康晨报 11-28：22 名老人 7 天素食与杂食的肌肉蛋白合成率无检出差别；60 人慢阻肺康复四周多走 18 米，未达预设 26 米门槛；单日饮食分数约三分之一变异来自人与人之间。

90 · 泛健康晨报 2026-11-07

一篇叙述性综述梳理太极与失眠：关键数字来自往年香港试验，太极对不干预与对CBT-I是两个不同比较，第三个月与第十五个月的结果要分开看，不能混成两者相同。

91 · 泛健康晨报 2026-11-08

自选组间休息没有额外增肌，固定约 2 分钟省下的是时间，且没比过其他时长。衰弱者力量信号确定性低，日常功能仍不确定。睡眠评分较差与肥胖同在，不能读成睡好就能抵消肥胖。

92 · 泛健康晨报 2026-11-10

植物蛋白与乳清尚不能认定等效、断食期间加补蛋白和亮氨酸未见额外改善、地中海饮食的炎症指标要分阶段看，三项研究各有前提。

93 · 泛健康晨报 2026-11-11

三篇观察研究：浙江老人当季流感疫苗估算保护约四成六但区间很宽；1型糖尿病低血糖后一小时内反应与注意可能变慢；北京儿童水痘接种与更少的儿童带状疱疹相关，均不能照作个人安排。

94 · 泛健康晨报 2026-11-12

颈痛理疗之外加训练，6 周后疼痛和功能改善更多，但每次多 20 分钟，参与者知道分组，分析的是完成者。两种训练只在屈肌耐力上分出差别，试验是事后注册。

95 · 泛健康晨报 2026-11-16

等热量零食换成西瓜四周未检出体重体脂改善，TMAO等血指标变化属探索性且资助方为西瓜推广组织；三十八万人的洁牙与心血管事件是观察关联，作者明确说不确立因果，不能据此改预防安排。

96 · 泛健康晨报 2026-11-17

三十二人小试验没检出RIR与RPE两种训练自评谁更准，两法相近也可能一起偏离真实剩余次数；绝经后女性快速发力训练的髋部骨密度差值很小且无骨折结局，不能断言哪种练法占优。

97 · 泛健康晨报 2026-11-18

24 名有经验男性的 8 周试验没有确认深蹲和跳跃谁先更好。没检出差别，还不能当成两种安排等效。12 人的短时试验里，冥想和主动休息没有显出比安静休息更稳的额外好处。

98 · 泛健康晨报 2026-11-20

运动与失眠、呼吸暂停的综述只纳入 5 项试验共 187 人，情绪和睡眠改善不能直接证明呼吸暂停已减少。产后疼痛综述的 22 篇报告对应 21 项研究，康复效果合并只有 2 项试验，确定性极低。

99 · 泛健康晨报 2026-11-22

一项约1.5万人的观察性队列未发现MIND饮食与更低死亡风险的清楚关联，调整生活条件后关联不再明确；另一项调查提醒，超重老人仍有约四分之一符合肌少症标准。

100 · 泛健康晨报 · 2026-11-25

泛健康晨报 11-25：青少年田径饮食综述只有 3 个独立样本，问卷高分不能证明吃够了；24 人实验显示超低尼古丁香烟仍引起短时心率与血管指标变化，不能据此说与普通烟危害相同。

101 · 泛健康晨报 · 2026-11-26

泛健康晨报 11-26：草本减肥综述分开看效果、安全和配方：苦橙辛弗林未检出明确减重却升高血压，提取物研究不能当日常饮茶，短视频到伤害的证据只有一例会议病例。

102 · 泛健康晨报 2026-11-27

重度睡眠呼吸暂停居家调试呼吸机的观察研究里两组起点不同，退出率差异不能全归因于地点；肿瘤治疗后自评与现场活动测试仅弱相关，两类信息要一起说清楚，不能据此判定谁恢复更快。

103 · 泛健康晨报 2026-11-29

一项汇总18篇系统综述的分析发现，抗阻训练体重变化不一致而腰围改善较稳定，去掉低质量综述后部分血糖血压结论不稳，综述质量评级不等于效果已经确定。

104 · 泛健康晨报 2026-11-30

一项在线调查中，374名自报失眠并服用助眠药的人按卧床时长分四组，卧床不超过6小时者服药到上床间隔更长，四组失眠严重程度未见差别，不能据此调整服药时间。

105 · 泛健康晨报 2026-11-05

一项随机试验显示，十二周监督抗阻训练改善社区老年人吸气和呼气肌力量，骨骼肌质量没有显著组间差异；医院血糖仪错记患者属操作问题；舌肌训练装置还在招募，没有结果。

106 · 泛健康晨报 2026-11-23

82人随机试验中，12周正念减压加常规干预在更年期失眠的睡眠与情绪自评上改善更多，摘要未给组间差值；另则多囊与哮喘综述只显示观察关联。

107 · 泛健康晨报 · 2026-11-24

泛健康晨报 11-24：75 名青少年的 8 天观察发现床上屏幕使用在模型中解释了部分坏心情与晚睡的关系；1042 名老年门诊患者的漏尿与步速、握力、营养风险同时出现，门诊比例不能当成社区患病率。

## 写作、学习与生活

108 · [20 years of blogging](https://www.gilesthomas.com/2026/11/20-years-of-blogging)

写技术博客二十年，Giles Thomas 回看从自动备份到大语言模型的系列文章，聊起为什么他喜欢边做项目边写，也聊到多年后仍有人搜到的旧帖。
