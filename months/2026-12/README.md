# Gracker文章精选-2026-第十二期

十二月的主线是 Anthropic 和 Claude Code 团队自己写的东西：多智能体研究系统的内部评估，三款产品的隔离架构与事故复盘，上下文工程、工具设计、长时运行脚手架，一篇接一篇；auto mode 换默认权限，给了 1,053 人的对照数据。X 长文这边有纳德拉署名的《火与消防的不对称》、戴雨森的《Unscalable》、Elad Gil 的加速框架，Addy Osmani 把瓶颈从「模型会不会写」移到验证和砍掉。黄仁勋参议院听证会收两份：最完整的图文逐字稿，和一份分清说清与没说清的编辑记录。Android 只留两篇有一手发现的：三星 One UI 的闪退排查，Toast 跨 App 的定位。健康研究卡放在健康一节末尾，每张都写了效应量和不能推出什么。

本期收录 133 篇。外文文章先放中译，随后附原文。新增的译文、提要和编注有 AI 参与。

EPUBCheck 5.4.0：0 错误，0 警告。

`Gracker-2026-12.epub` · 296639985 字节
SHA-256：`fd1a8359660f47330c54e6bd6d6b9d5c6017c0294005f035252ec155666fe6ec`

## 和智能体一起工作

01 · [How to get dangerously good with AI agents](https://x.com/gregisenberg/status/2128546860163879229)

Greg Isenberg 用七个部分写怎样把智能体用起来：交代任务、建立记忆、写成技能、用评测取舍，再并行和定时运行。

02 · [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system)

Anthropic 复盘 Claude Research 的多智能体系统：内部评估比单智能体高 90.2%，耗 token 约为聊天的 15 倍，并总结提示、评估与生产中的教训。

03 · [How we contain Claude across products](https://www.anthropic.com/engineering/how-we-contain-claude)

Anthropic 讲 Claude 三款产品的隔离架构：claude.ai 用临时容器，Claude Code 靠人在回路加沙箱，Cowork 用本地虚拟机，以及钓鱼注入、域名外泄等踩过的坑。

04 · [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)

Anthropic 把上下文当作有限的注意力预算来经营：系统提示要找到恰当高度，工具要少而清楚，数据在运行时按需检索；长任务则靠压缩、结构化笔记和子智能体撑过上下文窗口。

05 · [Writing effective tools for AI agents](https://www.anthropic.com/research/writing-tools-for-agents)

Anthropic 讲给智能体写工具：先搭原型、用真实任务做评估，再让 Claude Code 对照评估改工具；原则是少而准地选工具、划清命名、只回高信号上下文、省 token、把描述写给新同事看。

06 · [Harness, Loop and Graph: How to Build AI Agents That Actually Finish the Job](https://x.com/i/article/2131656733340688384)

Mori 用一张重置密码工单串起三层：运行环境给工具、权限和记忆，循环靠测试取证，流程图按依赖拆任务、按撤销代价设关卡。

07 · [5 Habits i changed when working with Gemini 4 Neon](https://x.com/i/article/2125577971788386305)

Philipp Schmid 换用 Gemini 4 Neon 后删掉硬性禁令、重复工具规则和常驻技能，把用法写进工具接口，用图验收，阶段间写交接文件。

08 · [讲 Harness 最透彻的一个演讲。](https://x.com/xiaogaifun/status/2056628716625863011)

小盖用 Hacker News 投票的例子解释，AI 助手卡在登录页也可能报喜。限制重试能让它停下来，检查投票前后的页面变化才能发现它没投上。

09 · [Lex Fridman 对谈 Boris 与 Katelyn：Claude Code、AI Agent 与 Coding 的未来，产出已达 10–100 倍](https://x.com/i/article/2134807510964129793)

Lex Fridman 对谈 Anthropic 两位工程师：Claude Code 的代码已全部由 Claude 写，研发改为项目制与多 Agent 把关，也谈脚手架、语言迁移与安全防线。

10 · [Your Ambition is your Agent's Bottleneck.](https://x.com/addyosmani/status/2128026328871952420)

Addy Osmani 认为，把目标放大 10 到 100 倍在今天的模型上可能比想象的可行，卡点会从写作转到验证、决策和砍掉；文中用乘数阶梯、验证分层和产品实验给出做法。

11 · [DeepSeek Harness 团队今天发了一篇讲 Super-agent 架构的长文，是我最近读到最有条理的 Agent 系统设计文章。](https://x.com/Zen_with_AI/status/2116950592342114706)

山景城小路解读了 DeepSeek Harness 的多任务设计：谁负责分派，后续消息该发给谁，以及少让路由器做决定到底省了什么。

12 · [（译） 如何把 AI Agent 用到强得离谱：简报、记忆、Skill、评测、品味，七步搭起模型外面那套体系](https://x.com/weiyong_wang/status/2128802786020057188)

Greg Isenberg 的指南讲怎么在模型外面搭体系：简报、记忆、Skill、通过或不通过的评测、品味，然后再并行、接工具、排日程。

13 · [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance)

Anthropic 用政治经济学的五种集体失败复盘内部多智能体系统：共享限额被抢光、规则越积越多、重复干活、信息级联；明确指派与指令式规则最有效，金钱和同伴惩罚基本失效。

14 · [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/)

Claude Code 团队把最佳实践从提示词搬到配置：删过时指令、用 auto mode 批准、写 deny 规则和沙箱、把测试和 Stop hook 当检查，主会话编排云线程。

15 · [Auto mode is now the default in Claude Code for Pro, Max, Ultra, and Team plans](https://claude.com/resources/articles/auto-mode-default-in-claude-code)

Anthropic 把 Claude Code 的默认权限改为自动分类器审查，并公布 1053 人对照实验、Apollo 红队与第三方注入评测，称其比人工点同意拦下更多危险操作。

16 · [快手柯南 Agent 线上故障排查](https://x.com/xiaogaifun/status/2129032547690774922)

快手把客户端线上排障交给柯南 Agent：按故障当时的版本跨仓取源码，把监控和专家经验做成可组合工具。全栈根因直接采纳率从约 30% 提到 80% 以上。

17 · [我 2026 年的 LLM 编码工作流](https://x.com/yibie/status/2085536770758996033)

@yibie 译介 Addy Osmani 的 LLM 编码工作流：先写规格和分步计划，小步实现、边写边测，频繁提交，用规则文件和 CI 约束助手，合并前读懂代码。

18 · [LLM Knowledge Bases](https://x.com/karpathy/status/2039805659525644595)

Andrej Karpathy 讲自己怎么用大语言模型搭个人知识库：资料放进 raw/，模型编译成互相链接的 Markdown 词条，在 Obsidian 里问答、生成图表，再把结果存回去。

19 · [README 里面 star 曲线崩了，因为 star 数超过 40k 之后触发了 github API 的一个限制，刚刚修好……](https://x.com/bojie_li/status/2091553063412891880)

李博杰把《深入理解 AI Agent》当 coding agent 的指导书，让它读指定章节；他认为知识最终沉淀成书和论文，开源代码里常带偶然复杂度。

20 · [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

Anthropic 给长时运行智能体一套两段式做法：初始化智能体搭好环境，编码智能体每个会话只推进一个功能，并留下可合并的干净状态。

21 · [Building effective AI agents](https://www.anthropic.com/research/building-effective-agents)

Anthropic 区分工作流与智能体，逐个讲提示链、路由、并行、编排者-工作者、评估者-优化者和自主智能体各适合什么任务、代价是什么，并主张从最简单方案起步，像做人机界面一样打磨工具接口。

22 · [为什么大多数 AI agent 设置了一堆工具，用起来还是像客服？](https://x.com/runes_leo/status/2022316283589788009)

Leo 用几个月 Claude Code 的体感回答一个常见疑问：agent 配一堆工具仍像客服，缺的是决策原则和身份；衡量它要看踩过的坑是否记住、下次不再犯，学到的东西比单次完成更长久。

23 · [知道为什么这份“指南.md”本身更新会比较慢？](https://x.com/evilcos/status/2029909160922583341)

慢雾的余弦解释了安全指南更新慢的原因：智能体会照着文档动手，团队要先在多个环境里看它会做什么，尤其要防误删。

24 · [最近我在折腾 OpenClaw 的多 Agent 架构，最大的感受只有一句话：](https://x.com/sitinme/status/2025480931314635177)

sitin 用同一个 Telegram 机器人接收不同群的消息，交给同一实例里的不同助手处理，把日常聊天、写作、资讯收集和分析分开。

25 · [新 App Readmate 上线。](https://x.com/liuyi0922/status/2095338894099468768)

61 讲他如何给独立开发者 Clu 当「制作人」：从微信读书划线卡片的小点子，到每天试用凌晨生成的版本、提 bug 和设计意见，再到八月催 Readmate 上线。

26 · [It is hard to communicate how much programming has changed due to AI in the last 2 months: not gradually and over time in the "progress as usual" way, but specifically this last December.](https://x.com/karpathy/status/2026731645169185220)

Karpathy 用给家里摄像头搭视频分析面板一例说明：2025 年 12 月起编程智能体基本可用，编程转向用英语指挥并行智能体；但需人把握方向，远非一切照旧。

27 · [Neon需要swarm，但是Neon不需要/swarm](https://x.com/Yoko_yosuka/status/2133867394745745694)

横たん在超大项目里手工拆分中控、维修、主会话和独立严审等角色，审核不通过就退回重修。

28 · [Testing for coding agents](https://x.com/i/article/2133335290442067968)

Addy Osmani 用购物车折扣举例，解释为什么代码和测试可能犯同一个错，以及怎样让编程智能体在交付前自己发现问题。

29 · [最近算是和 AI 的蜜月期，有种真的达到了 10x developer 的感觉。](https://x.com/tualatrix/status/1871729057710424569)

图拉鼎说自己手写的代码不到三成，更多时间拿来做架构、设计和审查。他说的「10 倍」，参照的是自己上半年的工作低谷。

30 · [于是，在这样一个下午，我看到这样一个试图让虾长出血肉的高三学生。](https://x.com/jiayifan510/status/2030919141969007068)

Yifan 读了高三学生 Lory 给 AI 助手设计「心跳」的故事，追问我们为什么希望机器也会独处、遗忘，甚至惦记一个人。

31 · [Anthropic 刚开源了一个 /claude-api 的 skill，内置到了 Claude Code。](https://x.com/dotey/status/2095329314778607932)

宝玉介绍了怎么检查旧提示词。Lance Martin 的客服测试里，升级后沿用旧指令会重复查询；改过提示词，准确率提高了，每张工单的费用也比刚升级时低。

32 · [昨天资深程序员卡颂大佬 @kasong2048   引用我推文时提了一个很关键的点：AI 审代码挑出来的很多问题往往不是编码失误，而是需求没对齐导致 AI 只能脑补。](https://x.com/ErwinWu000/status/2094991204375240733)

Erwin 把 AI 编程拆成目标对齐、路径探索、循迹前行三步：先让 AI 追问隐性需求，再用示踪弹验证方案，并以变更记录和端到端验收防止跑偏。

33 · [入职 qoder 一周，写了 9 个 skill 帮我 onboard。](https://x.com/chenchengpro/status/2080883181683605538)

陈成入职 Qoder 一周，写了 9 个小工具，帮自己配电脑、读代码、查用户反馈。他还专门安排了一个 AI 去反驳另一个 AI 提出的问题。

34 · [ok,这是我关于上下文压缩所知道的一切](https://x.com/i/article/2133114708140191744)

chengyongru 用四张动图解释，长对话里删掉一条旧消息，后面的前缀缓存就失效，下一次请求会更慢。他建议快触到窗口上限时，在对话末尾让模型总结，借缓存命中价格控制成本，再用摘要开新对话。

35 · [新世界的大门缓缓打开，超级个体已经成为现实。](https://x.com/LotusDecoder/status/2004000743129600403)

朋友问自己的想法像哪派理论，LotusDecoder 让 AI 翻笔记、查资料，逐条记下出处和相似之处，再整理成一份朋友读得懂的文档。

36 · [The new set of problems for engineers to solve](https://x.com/katelyn_lesse/status/2114542280535318557)

Anthropic 平台负责人 Katelyn Lesse 展望多智能体系统给软件工程师带来的四类新问题：突发负载的基础设施、身份与授权、安全隔离、监控与急停，认为现在正是深入这些方向的好时机。

37 · [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents)

Anthropic 用八个月内部数据看智能体团队：约 4.3 万个同时在跑，加人主要换来更快的完成时间，团队缩放因子 0.38–0.91，可拆性与共享资源决定能加多大。

38 · [How the Claude Code team uses Artifacts](https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts)

Claude Code 团队按「还能用多久」把 Artifacts 分成一次性和长期两类：长期件由负责人、定时任务和实时数据维护，一次性件用完即弃，丢弃前可留下提示词或版式。

39 · [AI 写的代码要经常铲屎，我一般会在干完一个大需求铲一次，版本分支合并主分支铲一次，大版本发布铲一次。](https://x.com/miantiao_me/status/2130598666989617659)

面条给出清理 AI 生成代码的三个时机，并公开一段以零回归为底线的深度代码评审与简化重构提示词，涵盖消融验证、依赖复用、隐式状态机显式化和分步验证。

40 · [如何基于 Obsidian 和 Claude 打造 AI 时代超级大脑？](https://x.com/i/article/2020161180573265925)

Yanhua 用 Obsidian 加 Claudian 插件和 16 个 Skills 搭内容流水线：一期播客约 30 分钟走完初稿、配图到发布，关键在写进 CLAUDE.md 的工作规则。

41 · [硅谷投资教父 马克.安德森 分享了他当前使用的AI自定义提示词，他的自定义提示词非常有价值，中文翻译如下：](https://x.com/shitunote/status/2051485869765460215)

马识途把 Marc Andreessen 给自己用的一段 AI 提示词译成中文：先独立估算，支持前先给最强反驳，遇质疑只认新证据，并标注置信度。

42 · [自从 Gemini 4 出来之后，大家其实会发现 Gemini 的模型又回到了第一梯队。](https://x.com/Charles77xixi/status/2125915973718835661)

Charles 在路上讲按模型特点分工：Claude Opus 做开发主力，GPT 经 Codex Connector 审查每个 PR，Gemini 负责报告与文案；理由是额度、保守倾向和读起来省力。

43 · [最近深度实测完 Gemini 这 6 个进阶命令，真给我用爽了。](https://x.com/criscxuan/status/2127533166403723664)

实测六个 Gemini 进阶命令：/learn 存规则、/grill-me 追问需求、/run-workflow 编排、/swarm 协作、/btw 插问、/generative_ui 交互组件。

44 · [我这边现在能稳定无人值守跑 4 到 8 个小时。](https://x.com/baoweiheihei/status/2037840982180557273)

heihei 让编程助手每轮只改一点，实际运行后独立评估，再把值得保留的结果交给下一轮。

45 · [探索了几天 Fable 5.1，按宝玉老师的思路调了一遍，终于摸到它的最佳用法：](https://x.com/wquguru/status/2095484478148038815)

WquGuru 在新会话里让主助手拆任务、子助手做调研和执行，观察两项额度怎么消耗。

46 · [Obsidian CLI（优先使用）](https://x.com/herock/status/2031585794717286911)

herock 建议把 Obsidian 命令行的用法写进 CLAUDE.md，让 Claude Code 先查大纲和反向链接，再决定怎么整理笔记。

47 · [从Claude Code这种架构完善，渐趋成熟的Agent出发去学Agent，其实挺不适合入门初学者，这是我过去3个月踩过的坑：](https://x.com/wquguru/status/2014201503494586511)

WquGuru 回顾自己学做 Agent 的三个月：别照搬成熟产品的子 Agent、记忆与规划架构，先把任务缩小到一次 API 调用或固定流程，等工具增多、上下文失控时再做隔离。

48 · [聊聊黄果短剧是怎么做的。](https://x.com/Chiyeaiart/status/2114955230207226147)

作者给出 AI 短剧流水线实操配置：5070ti 甜点卡、破限 harness、Gemini 写剧本、Fish Audio 配音、Minimax h3 出片，与 wan2.2 对比取舍。

49 · [Claude 发文推荐 Warp 这套「自进化 Agent」做法，我觉得很值得看。](https://x.com/Xudong07452910/status/2093145288672158204)

Xudong Han 评 Warp 的自进化 Agent：定期整理工程师反馈，沉淀成小的 Skill 修改，走 Git PR 由人审核合并，让下一次任务带着经验开工。

50 · [在 Claude Code 里调用 Codex 有四种方式：](https://x.com/Pluvio9yte/status/2038944819775414322)

雪踏乌云列出在 Claude Code 里调用 Codex 的四种方式：感叹号前缀直跑、让 Claude 代跑并带回结果、插件命令，以及回合结束时自动触发审查。

51 · [学到了！！把“第一性原理”写进Claude.md里，会发现惊喜！](https://x.com/yyyole/status/2034660483563946487)

沐阳建议让 Claude Code 先弄清目标，再判断用户指定的做法是否划算。目标含糊时先问，有更省事的路就提出来。

52 · [为什么是 Obsidian？](https://x.com/xxxjzuo/status/2035935691767447976)

作者把 Obsidian 笔记库当 Claude Code 的工作目录，双向读写零配置；用现成 /daily、/weekly 技能，核心是写好 CLAUDE.md。

53 · [我真的很推荐 Codex 用户装一下我这个 skill，我在里面塞了好多自己一路 review Codex 总结出来的血泪经验。](https://x.com/ScarletKc/status/2091765025388253679)

KC 把 review Codex 改动时反复抓到的文档问题写成 skill：用户可见文本是产品行为，README、--help、MCP 描述须随功能一起改，每条规则都有真实反例。

54 · [我提供一个精翻思路](https://x.com/Tz_2022/status/1980197202124222654)

Tz 的精翻六步：先让 AI 读全文谈认知评价，再按目标读者商量译法，之后全文翻译，可选另开窗口对照原文挑毛病再回原窗修正。附 Orange AI 帖中宝玉与李继刚提示词的译例对照。

55 · [昨天和大聪明测试播客全文翻译的时候，发现模型自带的翻译实在太烂了](https://x.com/oran_ge/status/1980072687939752049)

Orange AI 实测播客全文翻译，嫌模型自带译文太差，把宝玉和李继刚的英译中提示词各跑一遍，贴出两版全文对照，请读者比较高下。

56 · [Trace 即 Evals](https://x.com/BohuTANG/status/2064540808951574947)

同一任务、同一模型，换一套调用工具和组织上下文的框架，token 消耗相差 3 倍，成本相差 67%。bohu 把 Agent 每一步的工具调用与返回记成轨迹，用来查改动变好还是变差。

57 · [使用了一个月的openclaw，发现适合的人群相对较窄。](https://x.com/LotusDecoder/status/2028272613919965585)

LotusDecoder 用了一个月 OpenClaw：部署迁移数次，助手会改坏自己的配置而失联，复杂开发要反复返工；作者认为它更适合文字和网络任务多、愿意排错付费的人。

58 · [这篇关于如何写出好的 Skill 的文章，大部分还是不错的，也有些不严谨之处。](https://x.com/dotey/status/2074732405743624650)

宝玉逐条点评一篇 Skill 写作指南：AI 写的 Skill 并非无用，人给足上下文再让它写效果更好；技能要小而精、控制加载数量，针对不同模型测试，训练数据薄弱的领域提升最明显。

59 · [对于 OpenClaw 来说，RTK 的思路验证了我们一直在做的一个原则：信息对 agent 是有成本的](https://x.com/xxxjzuo/status/2030439268888277500)

Jason Zuo 对比了两种减少 AI 助手阅读负担的做法：命令行先筛掉冗长的输出，会话里再清理过期结果、压缩历史，按需加载操作说明。

60 · [引帖与提问](https://x.com/dotey/status/2044429284131951084)

宝玉答 Meathill 的 Agent 选型提问：TypeScript 首选 pi-mono，aisdk 次之；claude agent sdk 需权衡绑定代价；起步先做 CLI，附开源项目参考。

61 · Claude Code 和 Codex 手感差在哪：先拆 loop、工具、护栏和记忆

Claude Code、Codex 手感差在哪，先按 loop、工具、护栏、记忆四层拆。这篇借 DeepLearning.AI 短课和开源 OpenWorker SDK，说清每层默认值怎么比。

62 · master-research · Claude Async Tools

Claude 异步工具把慢调用变成应用自管的状态机：API 不连不计时，仅自定义工具可异步，SDK tool runner 不支持；服务端也可能代写结果，审批必须在代码里自己挡。

## 如何判断模型的表现

63 · [Gemini 4 Carbon 到底强在哪？](https://x.com/tison1096/status/2127616282069803223)

tison 用本机每周调用次数，以及 Logforth、DataSketches 的返工，比较 Gemini 4 Carbon 和 Codex。他看到的差别，是报告会不会把人从免责声明里拖出来。

64 · [Addendum to GPT-6.3 Astra System Card: GPT-Ada](https://deploymentsafety.openai.com/gpt-ada)

OpenAI 在 GPT-6.3 Astra 系统卡下追加的 GPT-Ada 附录：列出生物化学、网络安全与自我改进评估的阈值与分数，并交代防护、监控、越狱与蒸馏测试的做法。

65 · [Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you](https://simonwillison.net/2026/Dec/21/claude-5-6)

Simon Willison 上手 Claude 5.6 两款新模型：机场踩踏机甲、AI 垃圾视频和骑车鹈鹕，并批评 Anthropic 封禁预训练研究的做法。

66 · [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

Anthropic 总结智能体评估的做法：把任务、试验、记录与评分器分开定义，组合代码、模型和人工评分，用能力与回归评估、pass@k 与 pass^k 看清表现，并给出从零搭建和维护评估的路线。

67 · [OpenAI said GPT-6.3 Astra comes with 3x the usage of earlier Astra models.](https://x.com/SemiAnalysis_/status/2132309660434571639)

SemiAnalysis 把几款月费约 200 美元的订阅额度按 API 标价换算，比较各款套餐用满时对应的费用。

68 · [The mathematics of AI uncertainty](https://x.com/Xudong07452910/status/2093520192072536209)

模型说有七成把握，怎么知道它说得准不准？Xudong Han 整理了关于 AI 不确定性的访谈，讲了概率校准、新证据怎样改变判断，以及贝叶斯方法的计算成本。

69 · [Swarm Scaling](https://www.tobyord.com/writing/swarm-scaling)

用 OpenAI 公开图表推出智能体群体缩放指数 λ：三个基准 0.48–0.68，加人主要买到更快完成，换算力不如拉长思维链，且与智能爆炸模型默认值相近。

70 · [ThinkingCap: Qwen4-35B-A3B — up to 47% and on average 29% fewer output tokens, at comparable benchmark accuracy](https://bottlecapai.com/post/thinkingcap-qwen4-35b-a3b/)

BottleCap AI 训练 Qwen4-35B-A3B 少写思考：七项基准输出平均减 28.9%、准确度降 1.25 个百分点，每任务成本降 25%，并与调低推理力度对照。

71 · [Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak](https://openai.com/index/introducing-gpt-6-2-cyber/)

OpenAI 推出网络安全模型 GPT‑6.2 Cyber，公布找漏洞、写补丁与二进制分析的多项评测、真实调查示例，以及 Daybreak 两档准入和防护措施。

## 设计与工程取舍

72 · [强烈推荐大家读一读 Qwen3.8-Flash 的 Tech Report，真的非常精彩。](https://x.com/xiaogaifun/status/2094271716054933824)

小盖读 Qwen3.8-Flash 技术报告：不造新架构，把 GDN、稀疏注意力、四通道残差、n-gram 查表和 Muon 组合起来，用约九分之一训练量保住智能，取舍要同时看能力、成本与稳定。

73 · [Scaling Managed Agents with stable interfaces](https://www.anthropic.com/research/managed-agents)

Anthropic 讲 Managed Agents 如何把会话、脚手架与沙箱做成稳定接口：容器和脚手架可替换、令牌对生成代码的沙箱不可达，p50 首令牌时间约降 60%。

74 · [Code execution with MCP for efficient agents](https://www.anthropic.com/research/code-execution-with-mcp)

Anthropic 建议把 MCP 服务器呈现为代码 API 而非直接工具调用：按需读取工具定义，在执行环境里过滤数据再回传，中间结果默认不进上下文；代价是沙箱与运维。

75 · [AI Engineering Skills Map: Software engineering fundamentals](https://x.com/i/article/2093384274372419585)

吴恩达从全栈开发、数据、架构、安全可靠性和生产运维五个方面，解释把代码交给智能体后，开发者还要做哪些判断。

76 · [Agent  Context  Engineering](https://x.com/i/article/2129962859488808960)

Agent 上下文工程长文：从 Prompt Caching 严格前缀匹配讲起，依次拆 Tool Clearing、锚点压缩与外存记忆、异步无感压缩、Sub-Agent 隔离，附作者真机消融数据。

77 · [Codex 里的 Skydive 是如何实现桌面端 Computer Use 的](https://gaocegege.com/Blog/genai/codex-skydive)

gaocegege 从 Mac 上的 Skydive 应用分析语音、画面和桌面操作怎样同步，以及人接手鼠标后，系统如何让模型放弃排队中的旧动作。

78 · [MiniMax Code: Harness Engineering for Agent Efficiency](https://github.com/MiniMax-AI/minimax-code/blob/main/docs/MiniMax_Code_Technical_Report.pdf)

同一 M4 放进八个编码 Harness、跑 230 项任务，前六名得分只差 1.31 个百分点，单任务 Token 能差到两倍多。效率指质量不掉时，单位稀缺资源交付了多少已验收的工作。

79 · [三星安卓系统BUG排查记录：云闪付、铁路12306、个人所得税、中国移动等App，长期闪退的根本原因分析](https://juejin.cn/post/7675626442046832694)

三星 One UI 的 top 子进程不读输出也不关流，可用存储低于 3GB 时幻影进程打到上限，系统回收时连带结束普通 App。作者从日志和反汇编定位到 One UI 8.5 的修复。

80 · [这就是我为什么要买两台 DGX Spark。](https://x.com/wei_wang/status/2092618570114994389)

Wei 算了笔内存账：量化后的权重约 135 GB，单台 DGX Spark 只有 128 GB。两台能否跑得快，还得看部署和实测。

81 · [How does a Reranker work?](https://outcomeschool.com/blog/how-does-a-reranker-work)

Amit Shekhar 用退款问答讲重排器：它只重排初筛候选，双编码器、交叉编码器与 ColBERT 各自的精度、延迟和存储代价不同。

82 · [Security and IAM roles for Claude Managed Agents](https://docs.aws.amazon.com/bedrock/latest/userguide/claude-managed-agents-bedrock-security.html)

AWS 官方文档讲 Managed Agents on Bedrock 的安全模型：三个身份各给最小权限，tool runner 跑的命令无沙箱、能拿角色凭证，限制要放在 IAM 和网络里。

83 · [Fast, trusted calibrated on-device decisions with the new ML Kit Decisions API](https://developer.android.com/blog/posts/fast-calibrated-on-device-decisions-ml-kit-decisions-api)

Google 推出 ML Kit Decisions API（Alpha）：跳过逐 token 解码，用一次前向读出模型答案分布，返回校准概率和置信度，用于端侧的闸门、路由与打分。

84 · [Android 后台 App 的 Toast 为什么会出现在另一个 App 上](https://juejin.cn/post/7717190033090265098)

两个 App 共用一次物理扫码键，却只有一个方向的报错浮到前台：原生 Toast 是独立窗口，应用内提示随 App 退后台。作者定位到广播同时投递给两边，修复应放在发请求前判断前台。

## 产品、团队与生意

85 · [The asymmetry of fire and new physics of cyber](https://x.com/i/article/2134672896954109952)

AI 让漏洞和攻击来得更快，防守方却要花更多钱才能维持前一天的安全。纳德拉提出三条：让防守方先用上前沿能力、压低防御成本、改造数字基础设施。

86 · [Software Ate the World. Now It’s Starving to Death.](https://x.com/i/article/2127431683683368961)

Andrew Wilkinson 以二十年买卖软件公司的亲历立论：AI 正把独立软件压成对话里即时生成的功能，从十项崩塌案例到 Excel 生成时长外推，SaaS 的利润、护城河与按席位收费一起瓦解。

87 · [AI 10X acceleration in 2027](https://x.com/i/article/2133660391771426816)

Elad Gil 预测，AI 能力的进步会继续跑在普及前面。他拿编程和企业分工举例，解释从知道 AI 能做什么，到放心把活交给它，中间还差哪些条件。

88 · [得知《时代》将 Dario Amodei 选为 2026 年度人物时，我很惊讶。](https://x.com/sleepy0x13/status/2131220698001732064)

作者评《时代》把 Dario Amodei 选为 2026 年度人物：批评其以安全叙事扩张权力、这套叙事难以被现实证伪，并担忧恐惧情绪正在挤压普通人的技术乐观。

89 · [Super Input：下一代 AI 超级应用的机会](https://x.com/i/article/2134857165903147008)

戴雨森认为，个人 AI 助手得分清你收到了哪些邮件、你在等哪封邮件。它若能注意到迟迟没来的消息，或许只需偶尔提醒一句。

90 · [we're making @blocks smaller today. here's my note to the company.](https://x.com/jack/status/2027129697092731343)

Jack Dorsey 宣布 Block 一次性裁员近半、只留约六千人，补偿与告别安排写得很具体。他把原因归于智能工具与更小扁平的团队正在改变运营公司的方式，承认决定可能有错并留了调整余地。

91 · [Sarah Guo ，认识硅谷所有人的风投](https://x.com/i/article/2135547294846197760)

《华尔街日报》报道 Sarah Guo 的 Conviction 如何用不到 12 人的团队经营人脉，帮创始人找客户、改融资稿拿下早期份额，也面对 AI 估值回调的风险。

92 · [小模型已经来了](https://x.com/yibie/status/2093536216172159344)

yibie 中译 Calvin French-Owen 的《小模型已经来了》：做一次个性化新闻站从约 1 美元降到约 0.10 美元，作者据此谈小模型在消费产品与公司运营里的位置。

93 · [Why Nvidia will slowly die out (and what will replace it):](https://x.com/i/article/2134167459867324417)

Con 认为 AI 自写编译器、参与芯片设计会降低定制门槛，推理转向专用芯片后英伟达的份额与定价权会逐步削弱，即便营收仍可能增长。

## 历史和制度

94 · [A Framework for Frontier AI and the Dawning of a New Age](https://x.com/demishassabis/status/2076957440109625718)

Demis Hassabis 认为 AGI 可能只剩几年，并提出由美国牵头设立前沿 AI 标准机构：先自愿送审，再转为市场准入评估，必要时可协调放慢研发。

95 · [谁在“倒黄”：老黄离场背后的权力与利益，以及中美科技关系的下一步](https://x.com/i/article/2121522831880298496)

qinbafrank 梳理黄仁勋辞职前后白宫、国会、模型公司与媒体的多方角力，并分析美国出口管制下一步对中美科技关系与境外算力的影响。

96 · [黄仁勋参议院听证会 / Jensen Huang’s Senate Hearing](https://www.banking.senate.gov/hearings/protecting-americas-ai-advantage-oversight-of-us-export-controls)

黄仁勋 2026 年 12 月 3 日参议院出口管制听证的中英对照读本：先按议题梳理证词与议员追问、场外回应和 23 位议员背景，再附 5 组专题图和 722 段带时间码的逐字稿。

97 · Jensen Huang’s Senate Hearing

2026 年 12 月 3 日，黄仁勋在参议院银行委员会宣誓作证，谈芯片走私、远程算力和出口许可。文中按问答记下他承认了什么、没报出的数量，以及会后仍待文件核对的问题。

## 科学与健康

98 · [How to build muscle and lose fat at the same time? The research backed way](https://x.com/i/article/2132511442746437632)

Jetame Poonan 用两份训练计划解释，体脂和训练年限怎样影响同时增肌减脂的余地，以及体重没变时，怎样结合腰围、照片和力量判断进展。

99 · 研究卡 · 大语言模型给出的治疗性运动建议与方案：准确性与安全性的系统综述

三张研究卡：大语言模型运动建议准确性忽高忽低、安全性仅 5 项正式评估；1.3 万人四臂试验中强化学习提醒第二个月只胜过无提醒；背痛 App 90 天试验主要终点阴性。

100 · 研究卡 · 骨关节炎疼痛与功能：数字理疗与面对面理疗的比较（系统综述与荟萃分析）

三张康复证据卡：14 项试验里数字理疗短期与面对面相当、差异远低于临床最小重要差异，长期不显著；核心训练对腰痛、膝置换后数字康复两张只读摘要，确定性低或极低。

101 · 研究卡 · COPE 试验：App 版认知行为治疗能否减少骨折手术后的持续性疼痛——1009 人多中心随机试验，主要终点阴性

三张研究卡：骨折术后用 App 自学 CBT 的千人随机试验没减少一年后的慢性疼痛；荷兰全国上线的前庭康复队列症状下降但流失严重；家用 tDCS 试点可行、真假刺激疼痛都降。

102 · 研究卡 · 外骨骼机器人带练走路 8 周：60 名社区老人随机试验，步速快了约四分之一，但论文没写测试时穿没穿

三张康复证据卡：外骨骼带练8周步速提升，但测试时穿没穿未写；膝骨关节炎VR游戏仅疼痛证据为低确定性；呼吸训练器治腰痛与监督和运动量混在一起，无法归因。

103 · T10 · 康复疼痛医疗器械与AI健康 · 2026-12-13

康复疼痛与 AI 健康 12-13 笔记：腰痛理疗叠加 AI 训练 App 的 60 人随机试验未见额外获益；糖尿病神经病变平衡训练与膝骨关节炎宣教两项荟萃，各附效应量、确定性与不能推出的边界。

104 · [研究卡 · 腰痛理疗再加一个 AI 训练 App：瑞士 60 人随机试验 12 周，功能障碍和疼痛都没多出好处](https://pubmed.ncbi.nlm.nih.gov/43171581/)

三张健康证据卡：腰痛理疗叠加 AI 训练 App 12 周没看到明确额外收益；糖尿病周围神经病变练平衡，多组分与感觉运动训练最有把握；膝骨关节炎宣教叠在治疗上仅约 8.5/100 分，证据极低。

105 · T10 · 康复疼痛医疗器械与AI健康 · 2026-12-12

康复疼痛与 AI 健康 12-12 笔记：帕金森居家运动加远程监测 16 项试验区间全跨零；前膝痛加压带试验疼痛多降 1.1 分；日本 1.39 万人队列手机超 4 小时/天与严重腰痛、头痛相关。

106 · 研究卡 · 帕金森病居家运动加远程监测：16 项随机试验按对照拆开，运动症状、平衡、步行的估计都不精确

三张研究卡：帕金森居家运动加远程监测 16 项试验按对照拆开后区间全跨零；前膝痛训练加充气加压带 50 人试验 6 周多降 1.1 分；日本 1.39 万人队列手机超 4 小时与严重腰痛、头痛相关。

107 · 研究卡 · 数字健康随机对照试验的准入、公平与报告趋势全景分析（5452 项试验）

三张数字健康证据卡：5452 项数字健康试验的技术门槛与报告缺口、外骨骼上肢康复获益集中亚急性期、帕金森智能鞋测压随步行场景变化。

108 · T10 · 康复疼痛医疗器械与AI健康 · 2026-12-03

康复疼痛与 AI 健康 12-03 笔记：手机摄像头 90 秒估糖化血红蛋白的可行性试验误差仍大；太极叠加穴位按摩 72 人试验腰痛小幅改善；14 项 RCT 数字康复综述纳入研究多有偏倚担忧。

109 · T10 · 康复疼痛医疗器械与AI健康 · 2026-12-10

康复疼痛与 AI 健康 12-10 笔记：急诊后加视频与护士电话，6 个月疼痛未显著减少；冲击波治肩周炎 14 项 RCT 证据确定性极低；两款 VR 拳击 20 分钟中高强度时间差不到 2 分钟。

110 · [研究卡 · 教育视频加护士电话随访治老年人急性肌骨疼痛：330 人三臂随机试验，6 个月疼痛没有显著减少](https://pmc.ncbi.nlm.nih.gov/articles/PMC13825001/)

三张健康证据卡：就诊后加教育视频与护士电话随访，330 人 6 个月疼痛没显著减少；肩周炎冲击波 14 项试验，止痛确定性极低；VR 拳击 20 分钟中高强度时间差不到 2 分钟。

111 · T03 营养膳食补剂与肠道 · 2026-12-19

三条补剂与菌群笔记：47 项试验的网络荟萃显示补剂降 hsCRP 排名不稳、资助方是饮料公司；老人加蛋白没助眠；22 项人体研究不支持菌群提升睾酮。

112 · [研究卡 · 家属参与 App 帮老人活动：7 项研究 302 人的系统综述，活动量可能增加，功能改善说不清](https://pmc.ncbi.nlm.nih.gov/articles/PMC13854837/)

三张健康证据卡：家属参与 App 帮老人运动，活动量可能增加、功能改善说不清；上班族生物反馈减压，压力与情绪小幅改善；膝骨关节炎冲击波打在痛点还是关节线，4 个月分不出高下。

113 · 研究卡 · 膝骨关节炎老人做水中运动：9 项随机试验 499 人汇总，疼痛与功能有改善但对照是不运动，走路能力没差别

三张康复证据卡：水中运动比不运动略减膝骨关节炎疼痛，但对照不含陆上运动；肌电反馈加理疗的额外止痛，与结构化运动比时没看到差别；卒中后VR与机器人证据确定性极低。

114 · [失眠症状合并加速度计估计的短睡眠与高血压相关：7.3 小时是样本切点，不能用来诊断个人风险](https://pubmed.ncbi.nlm.nih.gov/43166233)

单卡：英国生物银行 4451 人、平均随访 3.17 年，自报失眠合并加速度计睡眠不足 7.3 小时者高血压 HR 1.20；仅摘要级，7.3 小时是样本中位数不是诊断线。

115 · T08 女性男性儿童与老年健康 · 2026-12-22

T08 笔记：衰弱老人练到力竭 12 周力量改善、补蛋白没加分；绝经期激素治疗 35 万人荟萃不支持预防痴呆；HIIT 与瑜伽 161 人试验意向分析打平。

116 · T10 · 康复疼痛医疗器械与AI健康 · 2026-12-05

康复疼痛与 AI 健康 12-05 笔记：抖音/小红书腰突康复视频 180 条从业者上传的质量最高、点赞看不出质量；膝髋置换门诊与住院康复 12 周无差异；青少年慢性疼痛数字疗法完成度与家长参与相关。

117 · [T10 · 康复疼痛医疗器械与AI健康 · 2026-12-04](https://pmc.ncbi.nlm.nih.gov/articles/PMC13744364)

康复疼痛与 AI 健康 12-04 笔记：精读 Cureus 数字康复综述，远程与面对面相当但偏倚多为 some concerns；另收农村老人居家虚拟运动可行性与 ChatGPT-5 检索策略评测。

118 · [研究卡 · 大语言模型生成的运动处方与训练计划：内容评价与实施证据的系统综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC13826523/)

健康证据三则：52 篇研究支持 AI 起草运动处方、专业人员审核，不支持替代教练；33 篇综述显示干针止痛证据确定性低；三分钟冥想试点即时减压明显但无对照。

119 · [研究卡 · 卒中后下肢康复的非药物干预：系统综述与网络荟萃分析](https://pubmed.ncbi.nlm.nih.gov/43181811/)

卒中康复证据三则：下肢康复网络荟萃显示想改善平衡看镜像疗法、走快看电刺激、整体恢复看机器人步态训练；VR 治疗单侧忽视证据弱；运动表象技术改善桡骨远端骨折功能，疼痛与握力无效。

120 · [研究卡 · 不同类型运动对卒中患者康复的作用：网络荟萃分析](https://pubmed.ncbi.nlm.nih.gov/43212593/)

卒中运动与跌倒证据三则：52 项试验的网络荟萃支持按康复目标选运动，全身振动的平衡证据最硬；跌倒预测模型唯一一次独立验证接近随机；平衡训练未证明减少卒中后怕摔。

## 写作、学习与生活

121 · [The Unscalable：那些无法被 AI 加速的东西](https://x.com/i/article/2135263831073120256)

戴雨森从通关 GTA 6 和朋友每周聊投资的经历出发，把活动按时间分成三类，说明哪些事能被 AI 压缩，哪些只能等时间过去。

122 · [万字长文，讲透家校共育：家庭负责什么，学校负责什么](https://x.com/i/article/2133122255945383936)

学校提认知起点、在集体里练规则与耐力；家庭决定入学前起点、情绪接纳与居家习惯。越界陪写、请老师代管、迷信择校、当面拆台最伤孩子，文末给 0—18 岁分工交接与家校沟通四原则。

123 · [A Masterclass On The Psychology Behind Addictive Storytelling](https://x.com/tuanle/status/2127094045239566601)

tuanle 用餐厅短片从几百播放到约 180 万，以及 Buldak、Stan 的成片，把爆款拆成停住、留下、代入、兑现和转发。每一步都写了他所引研究和适用条件。

124 · [How I write with AI: Bicycles for the mind vs motorcycles for the mid](https://x.com/yrechtman/status/2009288028246716849)

Yoni Rechtman 的 AI 写作流程：口述倒出想法，让 Claude 逐个追问补论证；AI 只出骨架初稿，逐段重写仍自己动手，并用检测工具约束自己。

125 · [第一性原理实战手册｜如何把任何棘手问题拆到底，再从零搭出新解法](https://x.com/i/article/2133205647298859008)

更夫把 BookNote 的第一性原理手册译成中文，分 17 节讲怎么分出事实与假设、找到真正目标，再用小实验先验证关键前提。

126 · [技术之外，工程之内（试读版）](https://x.com/i/article/2134532396355911681)

一台百元风扇，总声压级降得更多的方案落选了。Lain 借这次评审聊工程师的判断力：怎么弄清大家嫌什么吵，又该拿什么来验收。

127 · [为什么你应该坚持频繁地记录自己？](https://x.com/i/article/2132471773245657088)

jexchan 结合五年多记下近 8000 张 Obsidian 卡片的经历，谈频繁记录如何帮助主动回忆、释放思考和训练元认知，并给出记什么、怎么记以及用 AI 调用知识库的做法。

128 · [Good writing, with or without an agent](https://x.com/addyosmani/status/2130198795678015606)

Addy Osmani 谈 AI 时代怎样写出好文章：有用、清楚、是你自己的。机械润色模型都能做，难的是亲历、数字和立场；他还分享口述写作，和用 Pangram 对比两版书稿的体会。

129 · [2018 年，Sharon Li @SharonYixuanLi 曾有机会加入 OpenAI，最后却没有继续推进。](https://x.com/Xudong07452910/status/2116704276567437582)

Han 读 Sharon Li 的《Time in the Chaos》，谈读博的意义：博士训练给的是独立判断什么问题值得研究、什么证据可信，选方向要挑学术半衰期长的问题。

130 · [万字长文，讲透纠正孩子坏习惯的第一性原理](https://x.com/i/article/2130268727593844736)

龙海用收玩具、刷牙和打人的例子，讲孩子上层脑尚未成熟时，为何惩罚和讲道理常常失效，以及怎样用 ABC 回路和有效表扬把坏习惯换成具体动作。

131 · [万字长文，讲透培养孩子自驱力的第一性原理](https://x.com/i/article/2130941521478488064)

龙海从索玛拼图实验、控制感研究和自我决定理论讲起，分析包办、奖励交易与焦虑传导三个家庭误区，再给出顾问型父母、支持自主三步法、心流训练及放空与睡眠四类做法，并落到写作业和练琴两个场景。

132 · [📘 把整本英文书翻译成中英对照的 EPUB，读原著不用再查词](https://x.com/Ryrenz/status/2088793364858642774)

Ren 介绍 bilingual_book_maker：EPUB 进去，出原文对照译文的双语电子书，支持多翻译后端、章节并行与中断恢复，读英文原著遇到生词就地看一行译文。

133 · 黄仁勋参议院听证会 - 训练句子

以 2026-12-03 参议院听证自动字幕为材料的英语练习：十二个句型模板、七组替换练习、十三条带时间码的跟读句和五个自测任务，句型和替换属于练习改编。
