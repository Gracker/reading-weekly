# Gracker文章精选-2026-第十期

Thorsten Ball 让编程助手一次提出四种性能猜想，再逐一验证。Brendan Gregg 则追问了一个更小的问题：系统开了透明大页，究竟有多少内存用上了它？模型再查一遍，报出的数字是 4%。

这两篇隔了几章。想从一次完整的排查读起，可以先翻到「排查性能问题」。想看看任务交出去之后还要操哪些心，就从第一篇往下读。

本期收录 100 篇。外文文章先放中译，随后附原文。新增的译文、提要和编注有 AI 参与。

本期收录 100 篇。外文先放中译，后面附原文。新增的译文、提要和编注有 AI 参与。

这一版替换 2026-12-21 那份两篇预览。旧 Release `2026-10` 仍指向预览，不移动。

EPUBCheck 5.4.0：0 错误，0 警告。

`Gracker-2026-10-r2.epub` · 82274899 字节
SHA-256：`a20e60aea7350cef2d58243188e619472eb76060537d7c04a6bfb79de88ba768`


## 和智能体一起工作

01 · [How I work with Agents](https://x.com/thorstenball/status/2114386050638336082)

Thorsten Ball 建议让智能体一次提出四种性能猜想，逐一验证。想知道团队写的文档有没有用，他还给出了一个分组盲测的办法。

02 · [协作 Loop 协议（Claude Code ⇄ Grok Bot）](https://github.com/sit-in/awesome-grokbot-playbooks/blob/17bcfab2a67ea68ab07a4d6b09f9f40c38e11a63/.collab/LOOP.md)

Grok Bot 搜集候选，Claude Code 核实后合并中英文目录。协议约定了双方怎样交接、连续几轮没新消息就停，以及哪些操作必须由人批准。

03 · [完全重写了一版给GPT-6 Astra用的AGENT.md，个人用了一会以后感觉良好：](https://x.com/Khazix0918/status/2096125440893329685)

数字生命卡兹克分享了自用的编程助手规则，写明何时提问、何时扩大测试，以及哪些任务适合拆给其他助手。

04 · [下午体验了一下 Opus 5.5，那个曾经超牛逼的 Opus 又回来了，从文字表达，到逻辑深度和速度都非常不错！](https://x.com/indigox/status/2102614532552094112)

indigo 介绍了怎样把长任务交给 AI：事先说清完成标准和需要停下来的情况，执行中保留清单，验收时先看还有哪些决定得自己拿主意。

05 · [Personal Agent 大战：Dots、Muse、Instinct 各自走到了哪一步](https://x.com/oran_ge/status/2108013105162985561)

学校发来的邮件，Dots 能在开学前提醒家长签字。只发在公众号的文章，助手却搜不到。几位嘉宾还聊到，歸藏怎样让原本只能看小字的 ESP32 设备开口回答。

06 · [如何使用 AI 写技术文章一：我的写作流程](https://mp.weixin.qq.com/s?__biz=Mzg3OTYwMjcxMA%3D%3D&mid=2247489307&idx=1&sn=63d57c24cf121a26a88c0ca939cc9d1e)

Tecvan 让 AI 每次只问一个问题，直到他能用一句话决定哪些材料该删。初稿写完，他再让另一个智能体对照来源逐条核查包名、命令和数据。

07 · [We'll be spending a lot more time trying to understand the outputs of language models](https://x.com/karpathy/status/2105819303471976479)

为了读懂模型的回答，Karpathy 试过让它按航空维修文档的英语规范来写，嫌太严就只要求做到八成。他还建议让模型画图、做交互网页，甚至为一个问题单做讲解视频。

08 · [用 ASD-STE100 重写 AI 生成的交接文档（@Alinsees 推文 + 评论区）](https://x.com/Alinsees/status/2113489592439681204)

@Alinsees 让 AI 重写中文交接文档，每条指令只写一个动作，把已完成、待办、未核实和已知问题分开。有人追问，他贴出了简化版提示词。

09 · [Getting good at AI takes time and practice](https://seangoedecke.com/getting-good-at-ai-takes-time-and-practice/)

Sean Goedecke 起初为配置 MCP 服务器犯愁，后来才想到让 Copilot 自己装。从分派任务到审查代码里多出来的锁，他谈了哪些判断得靠反复练习。

10 · [You can just ask AI to do things](https://seangoedecke.com/you-can-just-ask-ai-to-do-things)

Sean Goedecke 让智能体在早上 6 点查未读消息和日志，部署后每小时看一次指标。他仍亲自读消息、审代码、定设计。智能体列出二十件事，他常常一件也不挑。

11 · [The Brain Sandwich](https://terriblesoftware.org/2026/10/02/the-brain-sandwich/)

Emily 把实现交给 AI，自己守住前后两步：动手前先读懂问题，送审前看完改动，能给同事解释清楚改了什么、为什么改。

12 · [Software's centaur age may last decades](https://seangoedecke.com/softwares-centaur-age-may-last-decades)

编程智能体能独自干活了，为什么还要工程师把关？Sean Goedecke 从代码审查谈到技术取舍，又拿国际象棋和针织业作对照，解释人机搭档占上风的日子可能还有几十年。

13 · [One Small Bug](https://nesbitt.io/2026/10/23/one-small-bug.html)

发票页只缺一个导出按钮。Andrew Nesbitt 笔下，用户一路按 y，智能体从修分页忙到关停生产环境。等它撤销自己的 14 次提交，最后一行又不见了。


## 动手做一个试试

14 · [The October inflection point for vibe game development](https://simonwillison.net/2026/Oct/28/vibe-game-development/)

Simon Willison 一次就做出了自己爱玩的找不同游戏。换成奇幻冒险，他得反复试玩，找出任务卡在哪儿。种南瓜的游戏让模型忙了近两天，他还是嫌播种时机太难算。

15 · [Tool: Tree Appreciator](https://simonwillison.net/2026/Oct/14/tree-appreciator)

Simon Willison 在 iPhone 上用 Claude 聊天模式做了款找不同游戏。他贴出提示词，讲了模型花的 3 小时 7 分钟，也展示了两棵枫树间那几处小差别。

16 · [Battle Drones - a vibe coded RTS with audio-based multiplayer](https://simonwillison.net/2026/Oct/20/battledrones/)

怎么让即时战略游戏好玩起来？Simon Willison 写下自己的尝试：Claude 模拟上千场对战，调整兵种平衡。他自己设计了群岛地图，想夺岛就得用运兵机。

17 · [Tool: Chirp Pong](https://simonwillison.net/2026/Oct/15/chirp-pong/)

两部手机靠近，能靠声音同步球赛吗？Simon Willison 把这个要求写进 Claude Code 的提示里，做了个静态网页游戏。初试看来能行。

18 · [Building a multiplayer game world with autonomous Fable](https://simonwillison.net/2026/Oct/29/how-i-built-the-most-ai-pilled-company-in-the-world)

Willison 在 Spawn 里骑龙绕城堡飞了一圈。他转述 Sansbury 团队如何每小时上线、出错时局部回滚，也问了个问题：换成出错代价更高的软件，这套做法还行得通吗？

19 · [A new feature for my blog, built using my voice](https://simonwillison.net/2026/Oct/9/built-using-my-voice)

Simon Willison 边做饭边口述需求，隔着厨房看预览，半小时做出了博客通讯索引的大部分功能。审代码时，他又花了半小时敲键盘，让 Codex 改用 API 导入私有仓库里的月报。

20 · [记账 App 我装了删、删了装，最后自己写了一个：本地语音识别 + R8 踩坑复盘](https://juejin.cn/post/7695732727549526056)

为少点几下屏幕，作者做了个语音记账 App。录音留在手机上，文字交给云端分类。他追查了发布版独有的闪退，也发现恢复备份后，302 条记录变成了 604 条。

21 · [Meta 分享怎么用 AI 迁移 Compose 项目不烧心](https://juejin.cn/post/7692485970524373026)

聊天列表滚了几下，置顶标记怎么跑到了另一行？恋猫de小郭借 Instagram Direct 的迁移案例，解释为什么他更愿意改组件能读写的状态，少给 AI 加几条规则。

22 · [Shopify 回应为什么从 RN 回到原生，为什么不用 KMP ？](https://juejin.cn/post/7691207444283113506)

iOS 修了一个边界问题，Android 怎么跟上？恋猫de小郭用 Shopify 的迁移举例，解释同一位开发者如何用共享测试、同状态截图和埋点比对，检查智能体写出的两套原生代码。

23 · [我怎么给手机 GUI Agent 做双通道感知：无障碍树为主，投屏像素兜底](https://juejin.cn/post/7692336657548263458)

自绘界面有 8 个节点，却看不出哪个是按钮。vilya 用一台手机测试智能体读屏，查到两种容易误判的故障：转场时还读不到新窗口，截图时又把每行末尾的填充当成了像素。

24 · [How to Train Your Robot](https://www.construction-physics.com/p/how-to-train-your-robot)

一句话能切出多个训练样本，机器人倒水的动作却得先录下来。Brian Potter 比较遥操作、仿真和真人示范的得失，追问教会机器人一项本领和让它举一反三，各要多少数据。


## 怎样知道模型做对了

25 · [从零开始理解上下文压缩（How Compaction Works in Pi）【译】](https://x.com/i/article/2106559618654908417)

对话快装不下时，Pi 会把较早的消息写成交接简报。哪些内容原样留下？为什么近期消息一字没变，下一次请求也可能用不上旧缓存？

26 · [Making agents fast - what I've learnt over the last 12 months](https://martinalderson.com/posts/making-agents-fast)

Martin Alderson 举了个例子：推理速度翻倍，任务活跃时间却只从 60 秒降到 48 秒。他还会查启动 shell 花了多久，虚拟机恢复后多久才发起下一次推理请求。

27 · [Research: Qwen3.8 27B addition in words](https://simonwillison.net/2026/Oct/4/qwen38-addition-in-words)

用英文单词写出加法答案，格式对了，数就对吗？Simon Willison 在本地关闭推理跑了 5,070 题，数值正确率只有 23.57%。开启中等推理后，每格只测一题，169 题答对 167 题。

28 · [Introducing Kimi K3.1 Pro](https://simonwillison.net/2026/Oct/23/kimi-k31-pro)

Simon Willison 用三档推理强度让 Kimi K3.1 Pro 和 K3 画骑车的鹈鹕。新模型开到最高档，脚踩上了踏板，两条腿却在车架同一侧。

29 · [Our approach to EU text provenance rules](https://openai.com/index/eu-text-provenance)

一段文字没检出水印，能证明是人写的吗？OpenAI 公布了分题材、长度和编辑程度的测试结果。对 400 个 token 的文本，换掉四分之一的词，检出率从约 92% 降到 17%。

30 · [What TLA+ can and can't check](https://buttondown.com/hillelwayne/archive/what-tla-can-and-cant-check)

怎样证明游戏有办法通关，或手机开了省电模式就不会更费电？Hillel Wayne 用这两个例子说明，拿 TLA+ 检查 AI 写的代码前，得先看想验证的性质能否直接写进规约。

31 · [Is sandboxing sufficient to contain rogue agents?](https://blog.cryptographyengineering.com/2026/09/30/is-sandboxing-sufficient-to-contain-rogue-agents)

智能体没离开沙箱，也可能听错人的话。Matthew Green 从训练事故谈到 Muse 的权限设计，追问共享信息里的指令传到下一个智能体时，谁来判断发令者有没有权限。

32 · [Claude Haiku 5.5](https://simonwillison.net/2026/Oct/7/claude-haiku-5-5)

同一条长提示，Haiku 5.5 比 4.5 多算约四分之一的 token。Willison 对照两家的阶梯价，觉得任务超过 10 万 token 后，Luna 看起来划算得多。

33 · [Why do OpenAI's GPT-2 weights beat mine? Part five: data quality](https://www.gilesthomas.com/2026/10/why-do-openai-gpt2-weights-beat-mine-5-data-quality)

Giles Thomas 换了四种训练数据，追查自己的模型为何输给 GPT-2。清除测试集污染后，两款模型的测试损失都略有改善，指令微调得分却一升一降。

34 · [Fun with low-rank vocab matrices (and a bonus test loss reduction?)](https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices)

同样省下约 3,200 万个参数，Giles Thomas 的小模型只压缩输入嵌入时，测试损失下降；只压缩输出头时，损失上升。输入端只试了两个随机种子，其中一次的改善可能只是噪声。

35 · [RMSNorm](https://www.gilesthomas.com/2026/10/rmsnorm)

Giles Thomas 训练小型 GPT-2 模型时，手写的 RMSNorm 比 LayerNorm 快约 2.5%。换用 PyTorch 内置实现，两者都快了约一成，彼此却只差约 0.5%。


## 排查性能问题

36 · [On "AI Brendans" or "Virtual Brendans"](https://www.brendangregg.com/blog/2025-11-28/ai-virtual-brendans.html)

火焰图能帮 AI 认出老问题，但遇到从未见过的故障呢？Brendan Gregg 回忆他在 Intel 接手支持自动调优产品的经历，解释为何企业自用可能比按实例收费更可行。

37 · [Performance Tools and Prompts](https://lpc.events/event/20/contributions/2450/attachments/1996/4522/LPC2026_PerformanceToolsAndPrompts.pdf)

Codex 说大页已启用，Brendan Gregg 追问覆盖了多少内存，答案只有 4%。他用八组提示词演示怎样查性能问题，也展示了工具开销和评分方法会怎样影响判断。

38 · [Towards Safe Agentic AI Performance Engineering](https://doi.org/10.1145/3766882.3767179)

研究人员手动转交命令和输出，GPT-4o 逐步查出日志程序频繁调用 fsync。作者据此讨论，要让智能体独自排查线上故障，工具还得提供哪些保护。

39 · [Performance Analysis Methodology](https://www.brendangregg.com/methodology.html)

一次测试没能排除某个组件的嫌疑，下一步怎么办？Brendan Gregg 区分了「没排除」和「说不准」，还讲了怎样拆分延迟、估算修复收益，以及什么时候该停手。

40 · [The USE Method](https://www.brendangregg.com/usemethod.html)

监控显示 CPU 利用率没超过 80%，客户却遇到了排队延迟。Brendan Gregg 从五分钟平均值漏掉的几秒满载讲起，说明如何逐项检查资源，把测不到的指标也列出来。

41 · [ClickHouse Will Let You Be Wrong at Scale](https://matduggan.com/clickhouse-will-let-you-be-wrong-at-scale/)

Mat Duggan 给每天约 20 亿行防火墙日志做仪表盘。一次改排序键后，查询看似快了 10.8 倍。他把新旧表都放到本地 NVMe 上再测，差别消失了。

42 · [AI Flame Graphs](https://www.brendangregg.com/blog/2024-10-29/ai-flame-graphs.html)

两条 GPU 指令占了约 27% 的停顿样本，能省下多少时间？Brendan Gregg 讲述团队怎样把指令追到 Python 调用栈，以及只采停顿会漏掉什么。

43 · [Linux Crisis Tools](https://www.brendangregg.com/blog/2024-03-24/linux-crisis-tools.html)

故障发生后才装诊断工具，可能还没装完，流量就切走了。Brendan Gregg 把自己踩过的坑串成一场虚构的故障，解释哪些工具值得预装进 Linux 服务器镜像。

44 · [端侧推理排查实录：为什么我的手机跑 LLM 比别人慢 80 倍](https://juejin.cn/post/7694506513244241935)

Pixel 4 上，改完编译选项，提示词处理时间从 114 秒降到 45 秒，生成速度却仍是每秒 0.5 个 token。Pingred 写下查错经过，也解释了为什么先发第一版。

45 · [端侧推理排查（二）：线程在大核、CPU 满频，为什么还是慢？](https://juejin.cn/post/7694882064270016527)

读者说换个启动方式，线程就可能跑到小核。Pingred 在 Pixel 4 上反复抽样，又换了调频策略，生成速度从每秒 0.5 个 token 升到 0.6 个。慢在哪里，他还没查清。

46 · [Kernel Lock Contention Hotspots Causing Frame Drops on Android Mainline](https://lpc.events/event/20/contributions/2565/attachments/1990/4576/LPC2026_Kernel_Lock_Contention.pdf)

一帧画晚了，怎么判断时间花在了等锁上？小米团队把帧时间线和内核事件对齐，分析缺页、内存压缩和 Binder 分配缓冲区时的三种阻塞。

47 · [Software is slow because of bad design, not slow languages](https://seangoedecke.com/software-is-slow-because-of-bad-design-not-slow-languages)

换成 C，网站就能快几十倍吗？Sean Goedecke 从自己看过的 Ruby 火焰图和分词器测试谈起，解释何时该减少查询，何时才值得换语言重写一小段代码。


## 人、工作与回报

48 · [程序员如何获取财富](https://x.com/Charles77xixi/status/2077345943213818302)

做 Kubernetes 二次开发时，作者原想靠上游贡献证明自己。试过之后，他重新算了一笔时间账：技术深度、协作信誉和业余兴趣，哪一项更值得投入？

49 · [Why I joined OpenAI](https://www.brendangregg.com/blog/2026-02-07/why-i-joined-openai.html)

理发师拿 ChatGPT 聊朋友旅行的城市，养蜂人用它处理文书。Brendan Gregg 讲了这些偶遇和 26 次面试与会谈，如何帮他想清楚要为谁做性能优化、跟谁一起做。

50 · [Writing is no longer proof of work](https://seangoedecke.com/writing-is-no-longer-proof-of-work/)

经理交出一份详尽的进度报告，可能连里面的事都没想过。Sean Goedecke 用汇报、工单和咨询报告解释，大模型如何动摇公司靠文档判断员工做过什么的惯例。

51 · [Laypeople support technical fields for technology, not art](https://seangoedecke.com/laypeople-support-technical-fields-for-technology-not-art/)

说编程是艺术，就能说服雇主放弃大模型吗？Sean Goedecke 用装修厨房和流水别墅打比方，追问工程师的创作乐趣究竟能给用户带来什么。

52 · [Elegance and intelligence are anticorrelated](https://seangoedecke.com/elegance-and-intelligence-are-anticorrelated)

有些高手能在脑子里跑完十几步代码，反倒不急着把设计理顺。Sean Goedecke 猜想，人的记忆和算力有限，或许正好逼着我们找出更巧的办法。

53 · [Don't anthropomorphize big tech companies](https://seangoedecke.com/dont-anthropomorphize-big-tech-companies)

忙了几个月的项目无人喝彩，花一刻钟写的小工具却大受赞赏。肖恩·古德克用这笔不对称的回报解释，为什么揣摩公司的好恶和逐条照着晋升指南做都可能误事。

54 · [Claude, don’t touch my lump](https://www.experimental-history.com/p/claude-dont-touch-my-lump)

老鼠有了牛奶才想要吸管。马斯特罗扬尼借一本童书解释，为什么人很难预见技术会催生哪些工作。他也追问，光看职位描述，能看出一个人每天到底干了些什么吗？

55 · [AI is driving a boom in modestly successful software projects](https://www.seangoedecke.com/ai-is-driving-a-boom-in-modestly-successful-software/)

NVDA 新插件里，下载过千次的数量翻了一番还多，过万次的却没变。Sean Goedecke 比较了多个平台的新项目，想弄清用 AI 写代码流行后，多出来的软件都有谁在用。

56 · [聊聊A16Z这两份AI报告，以及一些反常识的真相。](https://x.com/Khazix0918/status/2107297777583825359)

问一次周末去哪儿玩，和每天交给 AI 几百个任务，都算「用过」。Khazix0918 对照两份 a16z 报告，从订阅支出、企业披露和算力需求看人们把 AI 用到了什么程度。

57 · [Scattered thoughts on how doing math feels these days](https://dynomight.net/math)

AI 几分钟就能做完过去几小时的推导，为什么做数学只快了约一半？dynomight 写下他怎样跟 AI 争论、拆分引理，有时连原本要证明的界也能收紧。


## AI 的账怎么算

58 · [We’re going to need default hard budget caps on pretty much everything](https://simonwillison.net/2026/Oct/3/default-hard-budget-caps)

半夜收到超支邮件，醒来账单又多了几千美元，怎么办？Simon Willison 主张按量计费服务默认到额即停，愿意承担超支的人再主动解除上限。

59 · [The AI margin collapse is gathering pace](https://martinalderson.com/posts/ai-margin-collapse-gathering-pace)

智能体跑一次要花多少钱？Martin Alderson 算了两笔用量不同的账，解释读缓存的单价怎样改变模型的价格排名，又追问旗舰模型的训练费还能靠多少客户分摊。

60 · [OpenAI and Anthropic cut their LLM prices by up to 80% within a few months. Why?](https://minimaxir.com/2026/10/cheap-llms/)

模型降价，客户会多花钱吗？Max Woolf 把每月 100 美元的订阅降到了 20 美元。他对照 29 家推理服务商的竞争，算了算缓存命中率怎样改变账单。

61 · [How the AI boom might really end: 5 scenarios](https://martinalderson.com/posts/how-the-ai-boom-might-really-end)

AI 越来越好用，投钱建机房、训练模型的人就一定赚得更多吗？Martin Alderson 推演了五种可能，解释为何推理降价可能挤压模型厂商的利润，却让芯片需求继续增长。

62 · [AI Had Better Work Out](https://wheresyoured.at/ai-had-better-work-out)

亚马逊提前接收 GPU 机架，部分机房却还没电可用。Ed Zitron 从这笔先付出去的钱追到租算力的模型公司，再追到靠风投补贴用户的初创公司，问谁能长期付得起账单。

63 · [GitHub Octoverse 2026](https://simonwillison.net/2026/Oct/28/github-octoverse-2026/)

GitHub 每月合并的拉取请求在不到一年里增至原来的三倍。Simon Willison 还摘出报告里一个细节：仓库说明里提到「可直接替换」，就可能计入互操作统计。

64 · [Agents vs ecommerce](https://pluralistic.net/2026/10/28/principle-agent-problem)

买家想一眼看清总价，商家却把费用拆开，等你快下单时才逐项亮出来。Cory Doctorow 认为，靠价格不透明赚钱的平台有理由拦住替买家比价的 AI 代理。

65 · [Adversarial interoperability is a team sport](https://pluralistic.net/2026/10/21/brittle-individualism)

AI 能帮人救活停产的设备，可让一台打印机用上通用墨水，离养活一家墨盒厂还有多远？Cory Doctorow 谈替代产品怎样才能吸引投资、接受公开检查。

66 · [Will Generative AI do more harm than good?](https://garymarcus.substack.com/p/will-generative-ai-do-more-harm-than)

写代码的朋友省了力，整个社会也赚了吗？Gary Marcus 对照网络安全警报和科技巨头以外企业的利润率，怀疑生成式 AI 迄今得不偿失。

67 · [A rising tide raises all rents](https://jyn.dev/rising-tide-raises-rents/)

AI 让五个人能干五百人的活，省下的钱归谁？jyn 从房租和电脑维修授权谈起，设想用地价税与现金流税把收益分给所有人，也算了房主一时交不起税怎么办。


## 产品的寿命

68 · [The Inside Story of Why Apple Finally Brought a Touch Display to the Mac](https://www.wired.com/story/the-inside-story-of-why-apple-finally-brought-a-touch-display-to-the-mac)

苹果曾认定菜单栏没法同时照顾鼠标和手指。Steven Levy 拿旧访谈追问，看了菜单项随手指展开的演示，也听苹果硬件主管解释，为什么手指要碰屏幕，散热就得重新设计。

69 · [Prestructured WYSIWYG](https://daringfireball.net/2026/10/prestructured_wysiwyg)

为什么备忘录让你选标题和小标题，却把选字体的地方藏得那么深？John Gruber 拿 Mac 和 iPhone 上的同一条笔记做对照，解释少几个选项能省下哪些麻烦。

70 · [Celebrating SIM Cards](https://blog.jim-nielsen.com/2026/celebrating-sim-cards/)

Jim Nielsen 帮母亲换手机，连没信号时要找谁都想好了。装上旧 SIM 卡，打个电话，发条短信，事情就办完了。他这才发现，自己有多不习惯一切照常运转。

71 · [Initial Thoughts on This Week’s New Apple TV 4K (4th Generation) and HomePod Mini 2](https://daringfireball.net/2026/10/thoughts_on_new_apple_tv_4k_and_homepod_mini_2)

家里的音箱已经能听见 Siri 指令，电视盒子再加麦克风有多大用？Gruber 算了一笔账：一台 Apple TV 配两只小音箱，换成新款从 350 美元涨到了 600 美元。

72 · [Real Artists Ship, Tesla Edition](https://daringfireball.net/2026/10/real_artists_ship_tesla_edition)

特斯拉让 Roadster 在空中翻腾，离交车就近了一步吗？John Gruber 拿九年前的订金和如今能在商店买到的星链作对照，解释自己为什么两头都不押。

73 · [The Rise and Fall of the Plasma Screen](https://construction-physics.com/p/the-rise-and-fall-of-the-plasma-screen)

等离子屏能「记住」画面，正好替早期教学终端省下昂贵的存储器。Brian Potter 追溯了存储器降价和液晶屏改良如何先后削弱这项技术的优势。

74 · [NixOS is making me less afraid ](https://entropicthoughts.com/nixos-is-making-me-less-afraid)

换手机丢了已读记录，kqr 却一直不愿自建 RSS 服务。用 NixOS 配好 FreshRSS 后，他讲起自己终于敢试新软件的原因：哪天服务器坏了，不用再凭记忆重装。

75 · [“Getting off the Modernization Treadmill”](https://blog.jim-nielsen.com/2026/talk-notes-modernization-treadmill)

福利申请在网上等了几个月，网友却建议去窗口找人。Jim Nielsen 记下 Alexander Petros 的建议：把关掉 JavaScript 也能办成事写进项目要求。

76 · [Deno is joining Cloudflare](https://simonwillison.net/2026/Oct/9/deno-is-joining-cloudflare)

Ryan Dahl 说，兼容 Node 让 Deno 越来越像 Node，再做一遍意义有限。Simon Willison 惦记的却是一个具体差别：能不能只让脚本访问指定的主机。

77 · [An Ion Storm!, Part 1: The Ascent to Gamer Paradise](https://www.filfre.net/2026/10/an-ion-storm-part-1-the-gamers-penthouse/)

口号是「设计第一」，为什么三款游戏都得等新引擎？吉米·马赫追溯 Ion Storm 的交期、预付款和股东僵局，也写到坚持另设办公室的《杀出重围》团队。

78 · [Extremely brief history of PDP computers](https://entropicthoughts.com/history-of-pdp-computers)

Unix 得在小机器上支持分时，Emacs 却有大把硬件资源可用。kqr 顺着 PDP 各机型的价格和性能，追问雇主的预算怎样影响了程序员的设计习惯。


## 权力与日常生活

79 · [Robert Caro – The master biographer reflects at 91](https://dwarkesh.com/p/robert-caro)

卡罗从竞选经费申请上的一句批语追问约翰逊如何用钱，也讲摩西怎样绕过修路的阻力。《权力掮客》删掉了 35 万词，那些没写进书的历史，后来的人还能去哪里找？

80 · [What I learned about power from LBJ and Robert Moses](https://dwarkesh.com/p/lessons-in-power)

债券还清就该解散的桥梁管理局，怎么能一直修下去？帕特尔重读卡罗的传记，追踪摩西如何借新债延续权力，也看约翰逊怎样用一座水坝换来民权法案所需的票。

81 · [现代土耳其是个很有意思的国家](https://x.com/WildeWongza9i/status/2112918402482495806)

共同的语言能把怎样的历史串在一起？作者从奥斯曼帝国解体谈起，用草原政权的更替和今天土耳其的外交选择，质疑一条直线式的民族谱系。

82 · [Seven years from China](https://world.hey.com/dhh/seven-years-from-china-a63b03cc)

阔别七年后，David Heinemeier Hansson 从去上海赛道途中的出租车写到北京的汽车生产线，也谈到一周访问和名人待遇会怎样影响自己眼中的中国。

83 · [Pluralistic: Thwarted (09 Oct 2026) – Pluralistic: Daily links from Cory Doctorow](https://pluralistic.net/2026/10/09/impunitism/)

罚单开得再多，富豪都付得起，邻居拿什么制止他撒坚果招来鼠群？多克托罗从芝加哥的这场纠纷讲到企业并购和 AI 投资，追问谁还有能力说「不」。

84 · [Lobbying](https://geohot.github.io/blog/jekyll/update/2026/10/10/lobbying.html)

政客收了谁的钱，钱花在哪儿，卸任后又给谁当顾问？geohot 假装向外国人解释美国的游说制度，越解释越急着撇清它和贿赂的关系。

85 · [Pluralistic: Scrutinized (05 Oct 2026) – Pluralistic: Daily links from Cory Doctorow](https://pluralistic.net/2026/10/05/pervert-glasses)

脸盲的 Cory Doctorow 也想让眼镜帮他认人。可一旦陌生人能随手拍下你的失态、查出姓名，再发给所有人看，谁还敢自在地试错？他想起女儿发现自己被注视时，突然停下了手里的事。

86 · [Pluralistic: Economic probabilities for our grandchildren (03 Oct 2026)](https://pluralistic.net/2026/10/03/full-employment/)

海堤、铁路和住房都等着人去建，铜和电却流向了数据中心。科里·多克托罗回看战后的「和平红利」，追问气候危机中的重建能否也让几代人有活干、过得好。

87 · [20 Minutes of Political Debate, Brought to You by Commercial Breaks](https://idiallo.com/byte-size/20-minutes-of-political-debate)

电视辩论掐着表，播客里又常常没人追问。Ibrahim Diallo 想让两位候选人坐下来轮流辩上几小时。可要是论点只撑得住 15 秒，谁肯拿选情冒险？


## 从一个细节追下去

88 · [A Typography Geek Pointed Out Something About The Space Shuttle Discovery And Now I Can’t Unsee It](https://theautopian.com/a-typography-geek-pointed-out-something-about-the-space-shuttle-discovery-and-now-i-cant-unsee-it)

「发现号」右舷的 Discovery 有个字母倒了。Jason Torchinsky 翻出旧照，对照 NASA 手册和两侧机名，教人从「s」上下两半的宽窄认出它。

89 · [Concert Review: London Voices](https://shkspr.mobi/blog/2026/10/concert-review-london-voices-video-games-go-choral/)

教堂里回声太大，Terence Eden 连关手机的通知都听不清。可一听 London Voices 无伴奏唱起游戏配乐，他又喜欢上了这片回声。

90 · [Deus ex machina](https://blog.coredump.cx/p/deus-ex-machina)

如果宇宙是一场计算机模拟，唯物主义者为什么在意谁在运行它？lcamtuf 先拆解三种证明上帝存在的论证，再追问模拟世界的创造者和神有什么分别。

91 · [Monoliths and Lagrange Points](https://johndcook.com/blog/2026/10/16/monoliths-and-lagrange-points)

电影里的黑石碑离木卫一有多远？John 发现自己被示意图误导了。按公里算，木卫一比地球更靠近各自的 L1 点；按各自的轨道尺度算，远近却倒了过来。

92 · [A New Kind of Chemistry](https://construction-physics.com/p/a-new-kind-of-chemistry)

医用同位素按剂算，电费占不了多少。若要按吨生产，账就得重算。Brian Potter 比较几种生产方式，解释聚变若能同时供能，可能怎样改变同位素的成本。

93 · [The Unbalanced Group Theorem](https://johndcook.com/blog/2026/10/28/the-unbalanced-group-theorem)

为什么一项关于有限单群分类的工作，论文题目却是《不平衡群定理》？John 从旧证明里一条有反例的断言讲起，解释群在什么条件下算「不平衡」。

94 · [The support case of a customer who said that all they could see was a black screen](https://devblogs.microsoft.com/oldnewthing/20261029-00/?p=112808)

按住电源键强制关机时，Windows 会抢在断电前记录屏幕是否全黑。Raymond Chen 讲了一桩老工单：客户把窗口底色和文字都调成了黑色。

95 · [Flutter 的文字为什么比 SwiftUI 更细？问题主要在 Skia 的 256 项查找表里](https://juejin.cn/post/7698709811564068915)

同样用 SF Pro，Flutter 的字为什么看着更细，一行却更宽？恋猫de小郭沿着 iOS 的绘制过程，把笔画边缘的灰度变化和字距差异分开追到了源头。


## 工程里的意外

96 · [Radxa's Q8B has 2x the performance and expansion of the Pi 5](https://jeffgeerling.com/blog/2026/radxa-q8b-double-pi-5)

同是 8 GB，Q8B 和树莓派 5 价格差不多。Jeff Geerling 测出 Q8B 多核快了一倍多，却没能用通用镜像启动安装。光等这块板子到货，他就等了三个月。

97 · [Signing and Attestations Across Package Registries](https://nesbitt.io/2026/10/30/signing-and-attestations-across-package-registries.html)

恶意版本也能带着有效证明发布。Andrew Nesbitt 从 Ultralytics 事件讲起，逐家查了包仓库签的是什么、证据存在哪里，以及安装时客户端默认会查什么。

98 · [Trust Stores Are Dependencies Too](https://nesbitt.io/2026/10/21/trust-stores-are-dependencies-too.html)

系统删掉了一个根证书，应用还会信任它吗？Andrew Nesbitt 检查了 29 个自带证书包的软件包，发现其中 26 个仍带有 Mozilla 已移除、有效期尚未结束的根证书。

99 · [Compatibility of 4KB Applications on Large Page-Sized Systems](https://lpc.events/event/20/contributions/2630/attachments/2041/4583/Compatibility%20of%204KB%20Applications%20on%20Large%20Page-Sized%20Systems.pdf)

旧应用按 4 KB 分页，内核却用 16 KB。Google 团队让进程各用各的页大小，随后在文件末尾、应用重启和 CPU 唤醒时遇到了哪些问题？

100 · [LPC2026: 16KB内核栈太大，动态内核栈的可行途径？](https://mp.weixin.qq.com/s/1IlV_xkMoSbHFcz4WNBrXw)

8 KB 内核栈能通过 Android 兼容性测试，为什么一做内存压力测试就溢出？独树居士在会场听到的解释是，分配和回收共用一个栈。把回收交给另一条线程，又该怎么算回收量？
