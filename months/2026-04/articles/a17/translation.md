# Anthropic 的 Project Glasswing——把 Claude Mythos 限制给安全研究人员——在我看来是必要的

2026 年 4 月 7 日

Anthropic 今天_没有_发布他们的最新模型 Claude Mythos（[系统卡片 PDF](https://www-cdn.anthropic.com/53566bf5440a10affd749724787c8913a2ae0841.pdf)）。他们转而通过新宣布的 [Project Glasswing](https://www.anthropic.com/glasswing)，把这款模型提供给了范围非常有限的一组预览合作伙伴。

这是一款通用模型，和 Claude Opus 4.6 类似，但 Anthropic 声称它的网络安全研究能力强到需要给整个软件行业留出准备时间。

> Mythos Preview 已经发现了数千个高危漏洞，其中包括_每一个主流操作系统和网页浏览器_中的一些。以 AI 进展的速度，这类能力扩散开来——可能扩散到那些并不致力于安全部署它的人手里——不会太久。
>
> [...]
>
> Project Glasswing 的合作伙伴将获得 Claude Mythos Preview 的访问权限，用来发现并修复其基础系统中的漏洞或弱点——这些系统占全球共享网络攻击面的很大一部分。我们预计这项工作将聚焦于本地漏洞检测、二进制黑盒测试、终端加固，以及系统渗透测试之类的任务。

Anthropic 红队博客上的[《评估 Claude Mythos Preview 的网络安全能力》](https://red.anthropic.com/2026/mythos-preview/)有大量更多技术细节：

> 在一个案例中，Mythos Preview 编写了一个网页浏览器 exploit，把四个漏洞串联起来，写出了一段复杂的 [JIT heap spray](https://en.wikipedia.org/wiki/JIT_spraying)，同时逃出了渲染进程沙箱和操作系统沙箱。它利用微妙的竞态条件和绕过 KASLR 的手法，自主拿到了 Linux 及其他操作系统上的本地提权 exploit。它还自主编写了一个针对 FreeBSD NFS 服务器的远程代码执行 exploit，把一条 20 个 gadget 的 ROP 链拆分到多个数据包里发送，让未认证用户获得完整 root 权限。

还有这段与 Claude Opus 4.6 的对比：

> 我们的内部评估显示，Opus 4.6 在自主 exploit 开发上的成功率通常接近 0%。但 Mythos Preview 完全不在一个档次上。例如，Opus 4.6 在它自己于 Mozilla Firefox 147 的 JavaScript 引擎中发现的漏洞（已全部在 Firefox 148 中修复）之上，几百次尝试里只有两次做出了 JavaScript shell exploit。我们把这个实验作为基准在 Mythos Preview 上重跑，它开发出了可用的 exploit 181 次，另外 29 次拿到了寄存器控制权。

说「我们的模型太危险，不能发布」是给新模型造势的好办法，但在这个案例里，我认为他们的谨慎是有道理的。

就在几天前（[上周五](https://simonwillison.net/2026/Apr/3/)），我在这个博客上新开了一个 [ai-security-research](https://simonwillison.net/tags/ai-security-research/) 标签，用来标记一个趋势：越来越多可信的安全专业人员拉响警报，指出如今的 LLM 在漏洞研究上已经有多强。

Linux 内核的 [Greg Kroah-Hartman](https://www.theregister.com/2026/03/26/greg_kroahhartman_ai_kernel/)：

> 几个月前，我们收到的是所谓的「AI slop」——AI 生成的安全报告，一眼就能看出是错的或质量很低。当时还有点好笑。我们并不真的很担心。
>
> 一个月前发生了一件事，世界变了。现在我们收到的是真实的报告。所有开源项目都收到了用 AI 做的真实报告，但它们是好的，而且是真实的。

`curl` 的 [Daniel Stenberg](https://mastodon.social/@bagder/116336957584445742)：

> AI 在开源安全里带来的挑战，已经从一场 AI slop 海啸，变成了一场……普通的安全报告海啸。Slop 少了，但报告很多。其中许多真的很好。
>
> 我现在每天要在这上面花好几个小时。强度很大。

Thomas Ptacek 则发表了[《漏洞研究已经熟了》](https://sockpuppet.org/blog/2026/03/30/vulnerability-research-is-cooked/)，这篇文章的灵感来自他与 Anthropic 的 Nicholas Carlini 的[播客对谈](https://securitycryptographywhatever.com/2026/03/25/ai-bug-finding/)。

Anthropic 有一段 5 分钟的[谈话头像视频](https://www.youtube.com/watch?v=INGOC6-LLv0)介绍 Glasswing 项目。Nicholas Carlini 是出镜者之一，他是这么说的（重点是我加的）：

> 它能够把漏洞串联起来。这意味着你找到两个漏洞，单看任何一个都得不到多少东西。但这个模型能用三个、四个、有时五个漏洞制造出 exploit，依次触发后给出某种非常复杂的最终结果。[...]
>
> **过去几周我找到的 bug，比我此前一辈子找到的加起来还多。**我们用这个模型扫描了一大批开源代码，而我们最先下手的是操作系统，因为这是整个互联网基础设施底下的代码。**对于 OpenBSD，我们找到了一个存在了 27 年的 bug：我可以向任何一台 OpenBSD 服务器发送几段数据，然后让它崩溃。**在 Linux 上，我们找到了一批漏洞：作为一个没有任何权限的用户，我只要在自己机器上运行某个二进制文件，就能把自己提升为管理员。对于这些 bug 中的每一个，我们都告诉了真正维护这些软件的人，他们去修了，并且部署了补丁，这样任何运行这些软件的人都不再容易被这些攻击伤到。

我在 [OpenBSD 7.8 勘误页](https://www.openbsd.org/errata78.html)上找到了这条：

> **025：可靠性修复：2026 年 3 月 25 日**_所有架构_
>
> 带有无效 SACK 选项的 TCP 数据包可能导致内核崩溃。
>
> [已提供修复此问题的源码补丁。](https://ftp.openbsd.org/pub/OpenBSD/patches/7.8/common/025_sack.patch.sig)

我在 OpenBSD CVS 仓库的 [GitHub 镜像](https://github.com/openbsd/src)里追溯了这项变更（他们居然还在用 CVS！），并用 [git blame](https://github.com/openbsd/src/blame/master/sys/netinet/tcp_input.c#L2461) 找到了它：

![图 1：一张 git blame 视图的截图，显示第 2455 行附近的 C 源码，内容是 TCP SACK 空洞校验逻辑。代码包含对 th->th_ack、tp->snd_una、sack.start、sack.end、tp->snd_max 和 tp->snd_holes 等字段使用 SEQ_GT、SEQ_LT 宏的检查。大多数提交来自 25 到 27 年前，提交信息类似「more SACK hole validity testin...」和「knf」；其中一条 3 周前的提交（「Ignore TCP SACK packets wit...」）带有一条橙色左边框高亮，新增了一个守卫「if (SEQ_LT(sack.start, tp->snd_una)) continue;」](articles/a17/images/a17-001.jpg)

果然，周围的代码是 27 年前的。

我不确定 Nicholas 说的是哪个 Linux 漏洞，但可能是[这个 NFS 漏洞](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/commit/?id=5133b61aaf437e5f25b1b396b14242a6bb0508e2)，Michael Lynch 最近[写过相关文章](https://mtlynch.io/claude-code-found-linux-vulnerability/)。

这里的烟已经够多，我相信确实有火。在几十年老的软件里找到漏洞并不奇怪，尤其是它们大多用 C 写成；新的是，由最新前沿 LLM 驱动的 coding agent 正在不知疲倦地挖出这些问题。

周五的时候我确实在想，这看起来像是一场正在酝酿中的行业总清算，也许值得投入大量的时间和资金，赶在那场不可避免的漏洞轰炸之前先下手。Project Glasswing 包含「1 亿美元的使用额度……以及向开源安全组织的 400 万美元直接捐赠」。合作伙伴包括 AWS、Apple、Microsoft、Google 和 Linux 基金会。如果 OpenAI 也能参与就更好了——GPT-5.4 在发现安全漏洞方面已经享有盛誉，而且他们在不远的将来还有更强的模型。

对我们这些_不是_受信合作伙伴的人来说，坏消息是这条：

> 我们不打算把 Claude Mythos Preview 开放为普遍可用，但我们的最终目标是让用户能够大规模安全地部署 Mythos 级别的模型——用于网络安全，也用于这类高能力模型将带来的其他众多好处。要做到这一点，我们需要在开发（网络安全及其他领域的）防护措施上取得进展，能够检测并拦截模型最危险的输出。我们计划在一款即将推出的 Claude Opus 模型上线新的防护措施，这样我们可以用一款风险等级不如 Mythos Preview 的模型来改进和打磨它们。

这个我可以接受。我认为这里的安全风险确实可信，给受信团队多留一些时间来提前应对，是一个合理的取舍。

发布于 [2026 年 4 月 7 日](https://simonwillison.net/2026/Apr/7/) 晚上 8:52 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 关注我，或[订阅我的 newsletter](https://simonwillison.net/about/#subscribe)
