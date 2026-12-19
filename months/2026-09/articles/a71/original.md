# 深度调研：Meta Muse 为什么火，和 Codex、Claude、Hermes 差在哪

## 执行摘要

- **Muse 是 Meta 面向日常事务的个人代理**：每位用户有一台受控的云端电脑，代理能在授权后连接应用、浏览网页、处理长期目标，并在部分敏感动作前请求批准。Muse Spark 是模型；Muse Code 是另一款终端编程代理。[1][2][3][4]
- **早期热度可证，长期效果未证**：第三方机构对 9 月 24 日前后累计下载的估算落在约 230 万至 430 万之间；有单日日活和记者完成部分任务的记录，尚无可靠公开的长期留存、付费转化或跨任务成功率。[10][11][12]
- 对已有 Hermes 加 Codex/Claude 工作流的人，Muse 最值得观察的是面向普通用户的服务封装、Meta 的分发与连接器、云端权限设计。它目前未在中国大陆宣布开放，本次没有可用地区账号的端到端实测。眼镜、Charm、Confidential VM 等还要按公布与交付分别看。[3][7][8]
- 研究材料：本次资料包；其中有产品、热度、竞品三份研究和 42 份来源摘录，同一网页在不同子题中可能重复。产品状态核查到 2026 年 9 月 29 日。
- 成图与归档：![执行路径](articles/a71/images/a71-002.png)、![代理对比](articles/a71/images/a71-001.png) 均为已验收的 1024×1536 PNG。Obsidian 发布包在 `调研/2026-09-29-meta-muse-ai/`，包含研究材料、成图过程和发布清单。

## Muse 是一套产品，名字相近的东西分属不同层

Meta 9 月 8 日发布的 Muse，让用户像发消息一样交代任务。官方示例包括整理邮件和日历、订餐、比价、填表、与商家沟通，以及把几个月的目标拆成可继续执行的计划。用户关掉 App 后，任务仍可在后台推进；代理遇到需确认的操作再来询问。官方把它称作 personal AI agent，入口包括独立 App、网页和 WhatsApp，之后又推出 Mac 版。[1][2][8]

几个相近名称需要分清：

| 名称 | 它是什么 | 与这次热议的关系 |
|---|---|---|
| **Muse** | 面向个人的代理产品，含聊天界面、长期目标、云端电脑、连接器与审批 | 本文主角。[1][2] |
| **Muse Spark 1.3** | Meta 的模型家族当前版本之一，负责推理、工具调用等 | 模型性能不能直接代表 Muse 完成真实任务的成功率。[3][4] |
| **Muse Code** | 在终端和代码仓库中工作的编程代理 | 与 Codex、Claude Code 属于更接近的比较对象；8 月 31 日已退出 beta。[5] |
| **Muse Glimmer** | Meta 另行发布的开放权重本地代理模型 | 可供开发者自建系统；个人 Muse 的专属云 VM 不等于本地 Glimmer。[6] |
| **Meta AI** | Meta 原有的聊天、多模态助手 | 可用 Muse 系列模型，但不能据此认定具有 Muse 的整套常驻代理能力。[4] |

还有一个小的时间陷阱：个人 Muse 首发公告只写美国；Meta 的 9 月 24 日法语 Connect 材料称当时已在美国、加拿大、墨西哥可用。中国大陆没有查到官方开放声明。Muse Code 官方三档每月 5、15、50 美元是**编程代理**的订阅，不能套在个人 Muse 上。个人 Muse 官方公开材料只确认有免费额度和付费选项；媒体报道过每月 20、100 美元，但本次没有读到可核验的个人账户结算页。[1][5][8][9]

## 它怎样从一句话走到实际操作

Muse 的产品设计围绕一条长期主对话展开。用户可以连续交代多项事务，也能另开 side chat；Goals 记录目标和进展，Ideas 根据已获授权的上下文提出建议，活动日志与记忆文件让人查看代理做过什么、记住了什么。Mac 版能在获得本机权限后读取文件以及 Messages、Calendar、Notes 等，这一层本机访问与云端 VM 的隔离要分别评估。[2][8]

按 Meta 的技术说明，Muse 的核心代理位于每人专属 Linux VM 内的 `systemd-nspawn` 运行容器。VM 提供浏览器、文件系统、终端和持久存储；代理能写小工具，调度子代理或定时任务。凭证服务、内建连接器执行和名为 Sentinel 的授权服务放在代理容器外。代理要通过连接器读写外部服务或访问网络，Sentinel 根据用户规则允许、拒绝或要求批准。需要人工确认时，客户端的审批卡直接把决定交给 Sentinel，而不是让模型在聊天里自行声称获得了许可。[2][3]

![](articles/a71/images/a71-002.png)

这套设计解释了 Muse 与普通聊天助手的体验差别：目标可以跨会话推进，代理有真实浏览器和执行环境，结果既可能是一封待发邮件，也可能是表格、文档或购物步骤。它也有清楚的代价：想让代理完成跨应用任务，就要给连接器、浏览器或 Mac 客户端相应权限。Meta 说邮件可分读与写、付款可用一次性卡、真实密码不会交给主代理；这些是厂商公布的架构与合同，不能替代独立安全审计。[1][2][3]

“Secure VM”也没有实现 Meta 对全部数据的零访问。Meta 明说推理和遥测需要有限数据离开 VM，在运维、安全或支持情形仍可能访问用户资料；对话与工具轨迹默认可能在处理个人识别信息后用于训练，用户可选择退出。官方称对话和 VM 数据不直接给广告系统，但代理访问商家或 Marketplace 的行为仍可能间接影响广告。宣称由用户独持密钥、连 Meta 也无法读的 **Confidential VM**，截至本次核查仍是计划中的能力。[1][3]

## 为什么在两周里迅速走红

这个热度有可核的规模，却还不能写成“已赢得长期使用”。Appfigures 估计截至 9 月 18 日约 110 万安装；TechCrunch 在 9 月 25 日引用三家市调机构对相近时点的估算，Sensor Tower 超过 340 万、Apptopia 约 430 万、Appfigures 约 230 万。机构模型不同，不能择最高值当官方用户数。Apptopia 还估计首发第 12 天美国移动端单日日活约 64.2 万；这至少指向有人打开 App 使用，却不是一周或一个月后继续使用的留存率。[10][11][12]

| 观察到的量 | 能说明什么 | 仍不能说明什么 |
|---|---|---|
| 美国应用商店登顶、数百万级下载估算 | Muse 在首发期被大量看见并安装。[10][12] | 多少人持续授权、反复交给它任务。 |
| 单日移动日活约 64.2 万的第三方估算 | 有相当规模的当日打开行为。[11] | 网页、WhatsApp 去重后总活跃与 D30 留存。 |
| Connect 后单日日活估算增加 27% | 发布会前后使用出现短期上升。[12] | 这 27% 全由发布会造成，或会保持数月。 |
| Appfigures 首 11 天 App 净收入约 2.7 万美元的估算 | 早期直接 App 付费仍小。[10] | 完整营收、购物佣金和今后转化。 |

产品主张很容易讲给普通人听：让代理帮忙查优惠、处理邮件、取消订阅、安排行程，比讲模型榜单或工具协议更直观。Muse 自带免费入口；Meta 又能在 Facebook、Instagram 等已有产品里给它推广位。Sensor Tower 经 TechCrunch 报道，Muse 上线次日开始获得 Meta 内部推广，十天内成为其监测到的自有推广重点；同时也有外部投放。报道提及广告只占某一口径下 6% 的展示量，但分母和安装归因不完整，不能据此推断其余 94% 的下载全靠自然口碑。[1][12]

Meta 还把看不见的后台工作做成容易传播的界面：可命名的角色、活动状态、主动建议，以及“省了多少钱”的社交话题。Alexandr Wang 高频转发使用案例；9 月 23 日 Connect 再展示眼镜、实时头像、语音、更多连接器和便携的 Muse Charm，把 App 变成连续几周的新闻。这里有现实功能，也有未来时：眼镜支持写的是未来几个月，Charm 尚未给出可购买日期，部分新合作连接器仍在加入途中。[2][7][12]

独立上手给出比广告更窄的结论。记者验证了邮件上下文提取、草稿和部分提醒任务；Tom’s Guide 用 Muse 推荐的七种购物提示测试，其中三种得到其认可的交易，其余没有可信结果或没有结果。这些都是小样本体验，既不能计算总体成功率，也足以提醒人们：一次漂亮的演示与可重复托付的服务之间还有距离。[13][14]

## 与 Codex、Claude、Hermes 该怎样比较

把四者排成一个“谁最强”的模型榜单会漏掉核心差别。Muse 个人代理处理的默认空间是生活应用、个人目标和云端常驻电脑；Codex 的默认交付是代码 diff、测试与 PR。Claude 既指模型和消费者 App，也包含正在逐步合并 Chat/Cowork 能力的知识工作入口和单独的 Claude Code。Hermes Agent 是用户自行部署、选择模型与连接器的开放源码运行框架。[15][16][17]

| 产品面 | 默认交给它的工作 | 任务在哪里执行 | 谁配置长期运行与权限 |
|---|---|---|---|
| **Muse 个人代理** | 邮件、安排、购物、个人目标及跨应用事务 | Meta 管理的每人专属云 VM；Mac 客户端另有本机操作面 | Meta 做好界面、连接器和 Sentinel；用户逐项授权。[1][3] |
| **Codex** | 仓库开发、调试、审查、可核的代码改动 | 本地开发环境或逐任务云环境；桌面可用 Git worktree | 开发者配置项目、沙箱、审批和计划任务。[15] |
| **Claude app / Cowork** | 调研、文件、连接应用与一般知识工作 | 云端后台任务；获授权时也能操作用户桌面 | Anthropic 提供连接器、记忆和任务界面；功能随计划与灰度变化。[16] |
| **Claude Code** | 代码仓库内的编辑、命令、Git/CI 工作 | 本地终端、IDE、桌面及远程/云端环境 | 开发者用工具权限、shell 沙箱、项目指令和插件配置。[16] |
| **Hermes Agent** | 自定义常驻代理、消息渠道、定时工作，也能调用编码工具 | 用户选择的本机、容器、VPS 或远程沙箱 | 用户选模型、工具、记忆、Gateway、cron 与隔离方式。[17] |

![](articles/a71/images/a71-001.png)

因此，“Muse 会记住你、后台办事，其他产品只会问答”已经不准确。Claude app/Cowork 有记忆、连接器、云端计划任务和逐步开放的电脑操作；Codex 有本地或云端的项目任务、计划任务与可选记忆；Hermes 能通过消息网关、文件记忆和 cron 长期运行。区别是各家把这些能力放在哪个产品、默认接触哪类数据、给用户多少部署自由，以及审批是否由独立于主代理的执行组件裁决。Claude 的新 Chat/Cowork 一体体验仍在渐进推出，不能假定所有账号都一样。[3][15][16][17]

如果专门比较编程，把 **Muse Code、Codex、Claude Code** 放在同一轮任务里更合理。Muse Code 在 8 月底结束 beta，可在仓库里规划、修改、验证并调用子代理；9 月版还加入跨会话消息、workflow、rewind 与 SDK 预览。Codex 和 Claude Code 已有各自的本地/云端开发、沙箱、项目指令与扩展方式。这份研究没有用同一个仓库、同一任务、同等预算跑三家，因此不宣称其中一家代码质量或速度胜出。Muse Spark 的模型分数也不能替代这样的端到端比较。[5][15][16]

Hermes 与 Muse 在“常驻个人代理”上更接近，所有权却不同。Hermes 的 MIT 代码可自己托管，能换模型与推理提供方、选择消息平台、脚本、技能和终端后端；维护、权限隔离、第三方连接器和费用也由部署者承担。Hermes 官方默认 `local` 终端直接在宿主机执行，没有 Muse 那种每人专属 VM 加 Sentinel 的现成合同。反过来，本地部署也不自动保证隐私：如果 Hermes 调云模型、连接外部服务或把状态送往远程沙箱，数据仍会离开本机。[3][17]

这几种产品的取舍可以落到一件具体事：电脑关机以后，谁仍替你盯邮件、日程或商家回复？Muse 把云端电脑和消费服务连接器一起交付；Claude 的云端任务也能继续运行，但本机电脑操作仍需设备开着；Codex 的云任务按项目和仓库组织；Hermes 则取决于自托管网关放在哪台机器、有没有设定定时任务。Meta 9 月 28 日提出面向企业提供 Muse agent、Muse API 和 Muse Code，但公告没有证明这三者已经共用记忆、权限或一份可购买的企业合同。评价“能不能替代现有工作流”，还得看具体任务在谁的机器上执行、接入了哪些应用、失败后谁来修。[15][16][17][23]

## 高权限代理的难题仍在产品外壳里

Muse 的安全说明有实在的工程细节，但外部事件提醒人们看批准是否符合自己的预期。Inc 作者 Jason Aten 报告，自己未预期 Muse Mac 同步私人 Messages 数据，Muse 给出的“只看通知预览”解释与他之后查到的数据库同步记录不符；文中的 187,462 是数据库行号，不能说成同步了 18 万条消息。Meta 工程负责人对授权设置有另一种解释，本次没有复现账户状态。Patrick Wardle 还发现 Mac 客户端的本地漏洞；Ars 报道 Meta 之后表示已热修复，本次没有独立验证补丁。[18][19]

另一个边界是“代理替你做事”并不总由模型独自完成。Reuters 根据 Meta 内部帖子报道，部分电话代办的员工内测曾让真人承接通话，Meta 因告知不足暂时回滚，并表示公开推出前要完善。这件事只涉及该电话功能的试验。Marketplace 分享卖家地址的 9 月个案目前也主要来自当事人自述和截图，Meta 表示调查；现有材料不能判定它具体越过了哪项已设权限。Amazon 则确认阻止 Muse 代购，说明商家政策也会决定代理能否执行。[20][21][22]

截至 9 月 29 日，个人 Muse 在支持地区值得拿具体任务试验，却不适合仅凭演示就交出全部邮箱、财务、消息和本机权限。一个有信息量的试法是先用可撤销的只读连接器与邮件草稿任务，检查代理如何解释数据来源、活动日志是否覆盖每一步、审批卡实际拦住哪些写操作，再决定是否扩大授权。这套检查同样适用于 Claude 的电脑操作、Codex 的本机命令以及自行部署的 Hermes。对当前在中国大陆的使用者，官方地区开放与真实账号可用性是第一道现实条件。[3][8][15][16][17]

如果把代理接进固定工作流程，还要看服务能否持续运行：第三方网站可能拒绝自动操作，云端任务未必能碰到本机文件，连接器权限撤销后历史任务是否停下也需要实测。Muse 替用户承担云电脑维护，Hermes 把部署位置和故障处理留给用户；这笔交换只有放进同一项重复任务、记录成功次数、人工接手次数和成本，才能算清楚。[2][15][16][17][22]

## 参考资料

1. [Meta：Introducing Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)，2026-09-08。**一手，厂商产品声明。**
2. [Meta：How We Designed Muse](https://introducing.muse.ai/)，2026-09。**一手，产品设计。**
3. [Meta AI Research：How We Built Safety Into Muse](https://research.meta.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse)，2026-09-08。**一手，厂商安全架构与隐私边界。**
4. [Meta AI Research：Muse Spark 1.3](https://research.meta.ai/blog/introducing-muse-spark-1-3)，2026-09-02。**一手，模型。**
5. [Meta Developers：Muse Code New Plans and Features](https://dev.meta.ai/resources/blog/muse-code-new-plans-and-features)；[Muse Code 订阅](https://dev.meta.ai/help/subscriptions/what-is-a-muse-code-subscription)，2026-08-31 起。**一手，编程代理。**
6. [Meta AI Research：Muse Glimmer](https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model)，2026-08-10。**一手，开放权重模型。**
7. [Meta：Connect 2026 公告](https://about.fb.com/news/2026/09/the-biggest-news-from-connect-2026/)，2026-09-24。**一手，已公布和将推出的功能。**
8. [Meta：Connect 法语地区说明](https://about.fb.com/fr/news/2026/09/meta-connect-2026-meta-annonce-de-nouvelles-lunettes-ia-des-nouveautes-pour-muse-et-les-meta-vr-glasses/)；[拉美西语 Mac 说明](https://about.fb.com/ltam/news/2026/09/todo-lo-que-anunciamos-en-meta-connect-2026/)，2026-09-23/24。**一手，地区与桌面功能。**
9. [Axios：Muse 价格与隐私](https://www.axios.com/2026/09/25/meta-ai-muse-privacy)，2026-09-25。**二手，个人付费档报道。**
10. [Appfigures：Muse 安装与收入估算](https://appfigures.com/resources/insights/meta-finally-gets-serious-about-ai-muse-million-downloads)，2026-09。**数据方一手估算。**
11. [TechCrunch：Apptopia 首 12 天数据](https://techcrunch.com/2026/09/21/metas-muse-is-outpacing-chatgpts-early-mobile-launch/)，2026-09-21。**媒体引用市调数据。**
12. [TechCrunch：三机构下载估算与 Meta 推广](https://techcrunch.com/2026/09/25/meta-is-putting-its-muscle-behind-muse-as-the-ai-app-takes-off/)，2026-09-25。**媒体采访市调机构。**
13. [TechRadar：Muse 的购物与邮件实测](https://www.techradar.com/ai-platforms-assistants/i-tried-metas-new-muse-ai-agent-its-incredibly-useful-but-handing-it-my-digital-life-felt-deeply-uncomfortable)，2026-09-14。**记者小样本上手。**
14. [Tom’s Guide：七种购物提示实测](https://www.tomsguide.com/ai/i-tried-turning-metas-muse-ai-into-my-personal-shopper-only-3-of-7-prompts-actually-worked)，2026-09-26。**记者小样本上手。**
15. [OpenAI：Codex cloud](https://learn.chatgpt.com/codex/cloud)、[automations](https://learn.chatgpt.com/codex/automations)、[记忆](https://learn.chatgpt.com/codex/customization/memories)、[sandboxing](https://learn.chatgpt.com/codex/sandboxing)。**一手，Codex 当前能力。**
16. [Anthropic：Claude Chat/Cowork 合并](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude)、[计划任务](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)、[记忆](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)、[桌面操作](https://support.claude.com/en/articles/14128542-let-claude-use-your-computer-in-cowork)、[Claude Code](https://code.claude.com/docs/en/overview)。**一手，按计划灰度。**
17. [Nous Research：Hermes Agent 源码](https://github.com/NousResearch/hermes-agent)、[架构](https://hermes-agent.nousresearch.com/docs/developer-guide/architecture)、[配置](https://hermes-agent.nousresearch.com/docs/user-guide/configuration/)、[记忆](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)、[cron](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron)、[安全](https://hermes-agent.nousresearch.com/docs/user-guide/security)。**一手，官方仓库与文档。**
18. [Inc：Jason Aten 的 Messages 个案](https://www.inc.com/jason-aten/metas-new-muse-ai-agent-read-my-private-messages-i-never-asked-it-to/91408202)，2026-09-19。**当事人原始报告，未由本研究复现。**
19. [Ars Technica：Mac 客户端漏洞与 Meta 热修复说法](https://arstechnica.com/security/2026/09/muse-metas-extraordinarily-privileged-ai-assistant-has-a-serious-0-day/)，2026-09-21。**研究者采访。**
20. [Reuters：Muse 电话真人承接内测](https://au.marketscreener.com/news/meta-testing-a-human-concierge-for-its-new-personal-ai-agent-muse-ce785ad8de8cf025)，2026-09-22。**查阅内部帖子并获 Meta 回应。**
21. [Android Authority：Marketplace 用户自述](https://www.androidauthority.com/meta-muse-ai-privacy-issues-3715963/)，2026-09-28。**未经独立复现的个案。**
22. [GeekWire：Amazon 阻挡 Muse 代购](https://www.geekwire.com/2026/amazon-blocks-metas-muse-ai-assistant-in-new-standoff-over-agentic-shopping/)，2026-09-20。**商家采访。**
23. [Meta：Launching Meta Enterprise Platform](https://about.fb.com/news/2026/09/launching-meta-enterprise-platform/)，2026-09-28。**一手，企业方向声明。**

本报告只检视公开材料与本地既有笔记，没有在支持地区注册 Muse 账号，也没有以同一组任务实际跑 Muse、Codex、Claude 和 Hermes。模型榜单、安全承诺和几次记者体验不能补上这个缺口。
