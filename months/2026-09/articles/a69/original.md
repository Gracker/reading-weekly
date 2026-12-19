# Muse 与 dots：持续个人代理的运行、授权与记忆对比

## 执行摘要

- Muse 与 dots 都把长期目标、持久云端计算环境、应用连接和动作规则做成个人代理服务；dots 还能协调 Work/Codex，并沿用 ChatGPT 的授权插件与记忆。
- 主动研究的权限、记忆可修改性和停止后台工作方式存在明确差异；现有证据支持比较产品合同，不能判定长期成功率或安全赢家。
- 完整研究材料包含补研、来源卡及图像中间文件。两张严格2:3 Gracker图分别为Muse审批机制与Muse/dots对照。公众号新版已创建草稿，回执另存本地；没有正式发表。

Meta 的 Muse 上线三周，已经有数百万次下载。北京时间 9 月 30 日，OpenAI 也在 DevDay 上推出了 [dots](https://openai.com/index/introducing-dots/)。两者都想让 AI 长期替人做事：记住目标，连接应用，聊天结束后继续工作，遇到需要批准的动作再来找人。

这类产品的用处，藏在那些需要反复交代的事务里。每周查一次账单有没有异常，盯着某件商品降价，替一趟旅行持续补全安排。单次回答容易做出来；目标过了几天还记不记得，登录和文件还在不在，发邮件前有没有越过授权，才决定它能不能日常使用。Muse 和 dots 在这些地方有不少相似之处，区别也比模型名字更具体。

## 视觉摘要

![](articles/a69/images/a69-002.png)
![](articles/a69/images/a69-001.png)

## 聊天结束了，事情还在继续

Muse 和 dots 都给代理提供了自己的云端电脑。

按 [Meta 的产品说明](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)，Muse 能读获授权的邮件和日历，查网页、填表、准备旅行安排，用户关闭 App 后仍可推进任务。每位用户有专属的 Linux 虚拟机，里面有浏览器、终端、文件和持续保存的任务状态。[Muse 的设计说明](https://introducing.muse.ai/)还写到，它可以按日程或事件继续工作，必要时写小工具、找子代理帮忙。

dots 的[计算环境文档](https://learn.chatgpt.com/docs/dots/computers-and-apps)也写得很具体：dot 有自己的云电脑，文件、软件和浏览器会话能在多次使用之间保留。本机上的登录不会自动传过去，云浏览器需要单独登录；电脑关机后，云端工作仍能继续。OpenAI 没有在这些页面里公开与 Muse 相同粒度的虚拟机隔离实现，暂时不能据此比较两家的底层安全强弱。

模型和产品也要分开看。Muse 由 Muse Spark 驱动，dots 由 GPT-6 Astra 驱动；持续任务、云电脑、记忆、插件和审批，都是模型之外的产品组成。把一次问答的分数拿来排名，覆盖不了它们处理一整件事务的过程。

本机访问则是另外一项授权。Muse 的 Mac 客户端可能接触本地文件、Messages 等数据；dot 也可以单独连接用户电脑，但需要授权，且本机工作受联网和 App 运行状态约束。云电脑能持续在线，本机权限仍要逐项处理。

## Muse 的几百万次下载，从哪里来

Muse 把找优惠、处理邮件、安排日程这些任务放在了普通用户面前。无需先部署代理、选模型或维护服务器，免费入口也降低了尝试成本。Facebook、Instagram 上的推广又给它带来了现成流量。

[TechCrunch 汇总的三家机构估算](https://techcrunch.com/2026/09/25/meta-is-putting-its-muscle-behind-muse-as-the-ai-app-takes-off/)显示，到 9 月 24 日前后，Muse 累计下载约为 230 万至 430 万。机构使用不同估算模型，这个范围说明首发传播很快，尚不能回答一个月后还剩多少人继续用。[另一组报道](https://techcrunch.com/2026/09/21/metas-muse-is-outpacing-chatgpts-early-mobile-launch/)提到，Muse 上线次日就获得了 Meta 自家平台的推广位。

Muse 的名字、角色、活动状态和主动建议，让后台任务变成容易展示的体验。Connect 发布会又加上眼镜、实时形象和 Charm 设备的预告，给它带来第二轮曝光。不过，[Meta 公告](https://about.fb.com/news/2026/09/the-biggest-news-from-connect-2026/)对部分硬件仍用未来时态，发布会展示不能算作实际使用量。

实际任务质量已有参差。[TechRadar 的记者试用](https://www.techradar.com/ai-platforms-assistants/i-tried-metas-new-muse-ai-agent-its-incredibly-useful-but-handing-it-my-digital-life-felt-deeply-uncomfortable)中，Muse 找到了待处理的电力公司邮件并起草回复，购物任务则停在 Amazon 登录前。这是一个人的试用，能展示成功和中断各发生在哪一步，不能换算成总体完成率。

9 月 29 日，Meta 又推出 [Muse for Small Business](https://about.fb.com/news/2026/09/introducing-muse-small-business/)，加入 Shopify、Stripe、QuickBooks、Canva、Slack 等工具，以及 Facebook Pages、Instagram 专业账户和广告账户。查异常支出、草拟营销内容也进入了 Muse 的任务范围。到这里，用「Muse 管生活、OpenAI 管工作」来分工，已经解释不全两家的产品。

## 用过 Codex 的人，dots 多做了什么

Muse 的主要入口是自己的 App、网页和 WhatsApp；dots 从 ChatGPT 现有的使用关系开始。[OpenAI 的安全 FAQ](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)明确，dot 可以使用用户已经在 ChatGPT、Work、Codex 中连接的插件，沿用已授予的权限，并接收 ChatGPT 的记忆和近期对话上下文。

这会减少重新接应用、重新交代背景的步骤，也让权限管理跨越了几个产品。同一个插件允许读什么、改什么，会影响 dot 能做的事；发布页提到的四千多个可连接应用，只表示生态覆盖，具体账户仍要安装、连接和授权。

dots 还能把较长的工作交给 Work，把代码任务交给 Codex。[任务与记忆文档](https://learn.chatgpt.com/docs/dots/tasks-and-memory)写到，它可以并行安排后台代理，创建或继续相关任务，并选择要传入哪些上下文。委派后的工作有自己的对话，用户能够打开查看。

它也能判断何时暂停、何时醒来继续跟进。固定周期的工作仍要保存日程；仅仅连上 Slack，并不自动等于持续监控每条消息。

对已经用 Codex 的人，dots 增加的是跨任务的协调：它可以保留长期目标，再把其中一段工作交给编程代理。Claude 的消费者产品、Hermes 也已有持续任务与应用连接能力；Hermes 则把部署位置、模型和运维留给使用者。[Claude 的定时任务说明](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork)和 [Hermes 项目](https://github.com/NousResearch/hermes-agent)都能找到相应机制。持续运行本身已有先例，两家这次更直接地把计算环境、个人数据和交互做成现成服务。

## 发出去之前，谁来拦一下

邮件和网页里的内容，可能含有诱导代理泄露资料或执行额外操作的指令。代理能读这些内容，也能调用工具，因此行动权需要在模型之外受到约束。

Muse 的 [Sentinel](https://research.meta.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse)负责连接器动作和网络出口：按规则放行、拒绝，或通过独立的审批卡询问用户。真实凭证保存在隔离区域，主代理通常拿到替代凭证。它支持有范围的授权，允许已批准的任务继续推进；发邮件、购买等动作仍受相应规则限制。

![Muse 的任务执行与审批路径](articles/a69/images/a69-002.png)

*Muse 的云端任务与 Sentinel 审批，依据 Meta 官方架构说明。*

dots 则组合使用插件权限、用户自定义规则、Auto-review 和安全监控。Auto-review 会检查部分计划动作是否符合用户指令和规则，例如邮件收件人和正文；有些动作需要用户确认，有些可以在具体的提前授权范围内执行。用户设置不能取消核心安全要求。

它对主动研究另加了一道限制：研究工具可以读取获授权的资料、保存私密笔记，却不能直接发消息、修改插件内容或操作浏览器和电脑。研究后发现该做什么，后续行动仍要按通常的行动规则执行。用户已经授权、在后台持续推进的任务，也受这些规则约束。

![Muse 与 dots 的五处差异](articles/a69/images/a69-001.png)

*按两家公开文档比较电脑、任务、审批、记忆与首发门槛；不代表同任务实测。*

两家都公开承认代理仍会出错。OpenAI 的[系统卡](https://deploymentsafety.openai.com/gpt-6-astra)披露了 dots 的模拟攻击评估，也保留了已知漏洞和长任务中越出原定范围的问题；Meta 同样说明提示注入尚未解决。这些资料有助于检查设计，尚不足以给出两者现实使用中的安全排名。

## 它记住的事，用户还改得动吗

长期代理会积累个人资料，记忆能否修正，会影响后续每一次任务。

Muse 的设计文档展示了可编辑的记忆文件。dots 当前的[控制文档](https://learn.chatgpt.com/docs/dots/controls)和 FAQ 则明确，dot 自有记忆暂时不能逐条查看、修改或删除；删除 dot 才会清除它自身保留的上下文。关闭 ChatGPT Memory 或断开插件，会停止后续分享或访问，已经读入的内容仍可能保留；分享进 ChatGPT Memory 的信息还要在那边单独管理。

这两种记忆也都不能代表全部数据。代理生成的文件、应用里的记录、浏览器会话，各有自己的保留方式。暂停 dot 也不等于所有工作一起停止：已委派的任务和保存的计划，要分别处理。

Meta 说 Muse 的交互和工具轨迹默认可能在清洗个人信息后用于训练，用户可退出；当前 Secure VM 也未承诺 Meta 完全无法访问数据。按 [OpenAI 的数据说明](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)，dots 的个人计划遵循模型改进设置，Business、Enterprise 等组织计划默认不用于训练；主动研究笔记不直接用于训练，但若进入符合训练条件的对话或任务，仍按对应设置处理。云端有一台「自己的电脑」，不会自动让这些数据只留在用户手里。

已有使用争议也能说明为什么需要这些入口。[Inc 作者 Jason Aten 记录](https://www.inc.com/jason-aten/metas-new-muse-ai-agent-read-my-private-messages-i-never-asked-it-to/91408202)，Muse Mac 同步 Messages 的行为超出了他的预期；Meta 对其授权设置有不同说法，公开材料不足以还原账户每个开关的状态。持续代理的权限解释、活动记录和撤销方式，会直接影响用户是否敢继续使用。

试用门槛也不同。Muse 为大部分日常需求提供免费入口；按 [dots 入门说明](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)，符合条件的 Pro、Business Premium 用户随计划获得首个 dot，无额外费用；Enterprise 用户需要管理员开启 Beta。dot 对话不占 ChatGPT 对话限额，委派给 Work、Codex 的工作仍计入对应额度。官方公布首月有扩展工作额度，没有承诺长期无限运行。完整开放地区与中国区账号使用情况，本次未完成实测核验。

Muse 已经靠免费入口、日常事务和 Meta 的分发渠道吸引了一轮用户；dots 把 ChatGPT 积累的上下文与 Work、Codex 的执行能力接到了同一个持续代理上。两家都还缺少同条件、长时间的公开任务对照。要判断哪一个更适合日常使用，还得看同一项每周事务连续执行几次后，在哪一步需要人接手，以及停止授权时能否把任务和记忆处理清楚。

*资料截至北京时间 2026 年 9 月 30 日。功能和安全机制按厂商官方说明引用；下载量为第三方估算，记者试用与厂商评估均保留各自样本范围。本文没有完成 Muse 与 dots 的同任务实测。*
