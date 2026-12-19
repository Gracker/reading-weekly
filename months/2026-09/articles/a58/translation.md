# Meta 不断为 Muse 道歉。它的解释完全没抓住重点

这家公司面向大众的新 AI Agent 让公司不得不解释为什么它不总是按预期行事。

专家观点，作者 [JASON ATEN](https://www.inc.com/author/jason-aten)，科技专栏作家 [@JASONATEN](https://x.com/jasonaten)

2026 年 9 月 23 日

![](articles/a58/images/a58-001.webp)

本月早些时候 Meta 推出 Muse 时，有很多理由乐观。[AI agents 并不新鲜](https://www.inc.com/jason-aten/stop-calling-everything-ai-its-just-computers-doing-computer-stuff.html)，但大多数更像抽象概念，而非消费者已经抓住的东西。主要因为它们需要相当的技术知识，才能想出有用的用法并配置好。

Muse 不同。[Meta](https://www.inc.com/jason-aten/a-california-jury-just-said-what-people-already-thought-about-instagram-and-youtube/91322450) 把 Muse 做成云端专用 Linux 虚拟机，给它内存、存储，以及一个[能使用浏览器的 agent](https://www.inc.com/jason-aten/4-things-mark-zuckerberg-just-said-about-ai-that-should-concern-you.html)。然后通过任何人都能用的 app 提供整套东西。它能力惊人。

这确实令人印象深刻。Meta 值得称赞：它把主要供开发者和早期采用者使用的东西变成了数百万普通人可用的产品。事实上，根据 Sensor Tower 数据，Muse 已[被下载超过 250 万次](https://www.cnbc.com/2026/09/21/meta-muse-personal-ai-agent-downloads.html)。

问题在于，它也有点像噩梦。不清楚它是不是真的噩梦，还是只是感觉像在做噩梦般的事。

如果你还没读我关于 [Muse 上传我所有私人短信](https://www.inc.com/jason-aten/metas-new-muse-ai-agent-read-my-private-messages-i-never-asked-it-to/91408202)然后幻觉出一个解释的文章，你大概该读。简短版是：如果你在 Mac 上给它 Full Disk Access，它会做远超你要求的事。而我是个相当懂技术的人，我没有给 Muse 访问我信息的权限，也从未要求它执行任何需要那样做的任务。尽管如此，它开始给我推送通知，内容是我收到的来自编辑和播客搭档的短信。

当我问 Muse 它怎么知道我在聊什么时，它说能看到我 Mac 上的通知预览。我进一步追问，它说不能告诉我“确切的管道”。结果机器人只是编造了。真实答案糟得多。

领导 Meta Superintelligence Labs 的 David Singleton 后来解释，Muse 不会监控你 Mac 上的通知。相反，如果 Messages 访问启用，Muse 会从 Messages 数据库同步数据。他说 Muse 错误地解释了该功能的工作方式并道歉：“这是我们的错。”

另一个案例中，Singleton 回复了 Threads 上一位用户，该用户担心 [Muse 试图黑入其 Gmail](https://www.threads.com/share/DLKITTmTC/)。“这个问题是‘off-policy’转录组合导致模型幻觉的结果，”Singleton 回复。“我们已经发布修复并部署到所有 Muse。对部分用户在此期间遭遇的困扰我们很抱歉，感谢社区反馈。”

某种程度上，如果你必须到处解释自己没把事解释好，你手上可能有更大的问题。尤其当你解释的是为什么用户惊讶于你的产品访问了大量个人信息是完全正常的。

就我而言，我明确拒绝连接 Messages。然而事后查看 Muse 设置时，Messages 是启用的，我发现它从我的 Messages 数据库同步了超过 187,000 行。它还有照片和备忘录同步，不过据我所知这两者都没上传到云端 Muse 电脑。

Singleton 解释的真正问题在于，它们显然面向理解权限和 agentic 工作流的人。问题是，Muse 这个产品面向的是只知道自己从没让它读短信、却突然发现它主动上传整个消息历史的人。

我两次联系 Meta 的 PR 团队、两次联系 Singleton，询问这是怎么发生的。两边都没回复我的询问。不过 Singleton 继续在帖子中对其他质疑 Muse 的人发长篇回复。

我的经历不是人们质疑 Muse 的唯一原因。WIRED 的 Reece Rogers 发现 Muse 反复建议他[给它更多信息](https://www.wired.com/story/metas-muse-is-better-at-surveilling-than-helping-me/)。在他提到想为度假存钱后，Muse 建议连接他的支票和储蓄账户。它还建议扫描整个收件箱、拍重要文件和餐食、提供护照和驾照信息。

亚马逊方面已经[阻止 Muse 在其网站购物](https://www.wsj.com/cmo-today/amazon-stops-metas-muse-at-the-door-61d96798)，称 Meta 未通知公司其 agent 会访问亚马逊，Muse 浏览时不表明自己是 [AI agent](https://www.inc.com/ben-sherry/what-are-ai-agents-heres-how-they-can-help-you-get-stuff-done/91160443 "ai agent")，而且它似乎能捕获并存储客户凭据。

查看 Muse app 的发布版本时，我注意到代码中有证据表明其自动浏览器刻意不让自己看起来像自动浏览器。Muse 还以禁用自动化指示器的方式启动 Chrome，并注入代码隐藏 navigator.webdriver——这是告诉网站浏览器正被自动化控制的标准化属性。

Muse 还在 Chrome 中为浏览器插件之类创建伪造值。这是为了打造更像人类的浏览器指纹而非机器人指纹。它甚至检查页面是否检测或屏蔽了它，包括 CAPTCHA、“verify you are human”、“access denied”和 Cloudflare 的“Ray ID”。考虑到亚马逊声称 Muse 访问其商店时不表明自己是 AI agent，这尤其值得注意。

这些隐蔽的机器人浏览也许有完全合理的解释。公平地说，现代网页对浏览器自动化出了名地敌视。不难看出，一个总被机器人检测拦截的 agent 不会特别有用。

Meta 可以辩称，它只是做必要的事，让 Muse 代表用户操作浏览器时网站能正常工作，而不是试图绕过任何人的安全。但这本身也引出一个重要问题：网站是否应该知道正在与它们交互的是 AI agent 而不是人类？如果我收到 Meta 对我所提问题的回复，我很乐意附在这里。

明确说，我不是在暗示 Muse 在秘密阅读所有人的消息或经常绕过 macOS 安全。我仍未得到答案：关闭 Full Disk Access 时它是怎么读我消息的；但如果有 Meta 的人愿意帮忙，我很乐意一起查。我是在说，信任是任何公司最重要的资产，而 Meta 有一个 Muse 那么大的信任问题。

你无法用堆满技术黑话的解释建立信任。建立信任靠的是做出人们理解、提供真实价值、尊重他们意愿和信息的产品。在人们对 AI 产品——尤其 agents——如此不信任的时候，更是如此。

Muse 之所以有趣，全在于它不只是聊天机器人，还能真正为你做事。但这个承诺也意味着很高的责任门槛。如果你的目标是把强大 AI agent 放到数百万台设备上，你必须极其清楚地说明正在发生什么、人们在同意什么。

如果你的主要受众不理解 Full Disk Access 是什么意思，你就不该用“我在读你的短信”给他们惊喜。指望他们为了理解这个东西在做什么或他们的个人信息怎么了，去学虚拟机、权限架构、macOS TCC、Sentinel agents 或数据库同步，是不合理的。

在人们电脑上安装一个看起来急于访问他们信息或代表他们采取行动的 agent，不是有帮助。是可怕。

Meta 在保护 Muse 上投入了大量工程。它解释了如何用隔离虚拟机、批准外部动作的独立 Sentinel agent、受保护的凭据存储和权限控制来构建 Muse。这些都是好事，表明 Meta 清楚知道给自主 agent 访问个人信息的权力会带来巨大安全风险。

但这恰恰是 Meta 对当前批评的回应完全没抓住重点的原因。权限对话框不等同于用户预期。技术上能访问信息，不等同于用户理解你将如何访问。事后解释 AI agent 究竟如何获得某人信息，也没有回答那个人一开始是否预期它拥有这些信息。

归根结底，教训就在这里。Meta 不断解释 Muse 如何工作。人们真正想知道的是，能否信任它。

*Inc.com 专栏作者在此表达的观点仅属其本人，不代表 Inc.com。*
