# 阅读事故复盘

我喜欢读事故复盘（postmortem）。它们有教育意义，但又不像大多数教育性文档，它们讲述的是一个有趣的故事。我在 Google 和 Microsoft 都花了不少时间阅读事故复盘。我还没有对最常见严重故障的成因做过任何形式的分析（目前还没有），但确实有那么一些复盘模式，我一遍又一遍地反复看到。

### 错误处理

正确地编写错误处理代码很难。错误处理代码里的 bug 是*严重*问题的主要成因之一。这意味着出现"连锁 bug"——即一个错误触发了有 bug 的错误处理代码——的概率，并不是各个错误独立概率的简单相乘。级联失效导致严重宕机是很常见的事。从某种意义上说，这一点是显而易见的——大家普遍认为错误处理很难。我跟别人提起这件事时，他们会告诉我：不成比例的大量严重复盘都源自糟糕的错误处理，以及错误被反复错误处理而引发的级联失效，这有多明显。但尽管这件事"显而易见"，却还没有明显到让足够的测试和静态分析投入去确保错误处理真正可靠。

关于这一点，Ding Yuan 等人有一篇很棒的论文和演讲：[Simple Testing Can Prevent Most Critical Failures: An Analysis of Production Failures in Distributed Data-Intensive Systems](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan)。这篇论文基本名副其实。作者将严重故障（critical failure）定义为能让整个集群宕机或导致数据损坏的问题，然后分析了 Cassandra、HBase、HDFS、MapReduce 和 Redis 中的几百个 bug，找出了 48 个严重故障。接着他们研究这些故障的成因，发现大多数 bug 都源于糟糕的错误处理。其中 92% 的故障实际上来自那些被错误处理的错误。

![Graphic of previous paragraph](articles/a07/images/a07-001.webp)

进一步细分的话，25% 的 bug 来自直接忽略错误，8% 来自捕获了错误的异常，2% 来自未完成的 TODO，另有 23% 属于“易于检测”一类——其定义是：非致命错误的错误处理逻辑错到连最简单的语句覆盖测试或开发人员更仔细的代码审查都能发现这些 bug。顺便说一句，这也是我不介意 Go 风格错误处理的原因之一，尽管常见的抱怨是错误检查代码会弄乱主代码路径。如果你在意构建健壮的系统，错误检查代码就是主代码！

[完整论文](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-yuan.pdf)里还有不少精彩内容，我在这里大多不会展开。例如，他们解释了 [Jepsen](https://aphyr.com/tags/jepsen) 出乎寻常的有效性（98% 的严重故障可以在 3 节点集群中复现）。他们还深入研究了有多大比例的故障是非确定性的（样本中的 26%），以及非确定性的成因，并构建了一个静态分析工具，能够捕捉许多常见的由错误引发的故障。

### 配置

据我所见，配置变更（而非代码 bug）是最常见的、导致极其严重宕机事故的原因。当我查阅公开可得的事后复盘报告（postmortem）时，搜索“global outage postmortem”返回的结果中约 50% 的宕机是由配置变更引起的。公开可得的事后复盘报告并不是所有宕机事故的代表性样本，但对复盘报告数据库的随机抽样同样表明，配置变更在极端严重的宕机事故中占了不成比例的高比例。和错误处理一样，我经常被告知“配置变更很危险”是显而易见的，但显而易见的还有另一面：大多数公司并不像测试代码变更那样去测试和分阶段（staging）发布配置变更。

除非在极端紧急情况下，有风险的代码变更基本上绝不会同时推送到所有机器，因为那样可能让整个公司的服务宕机。但每家公司似乎都不得不吃一堑才长一智：看似无害的配置变更同样可能造成全公司范围的服务中断。例如，2014 年 11 月那次臭名昭著的 Azure 故障就是这么引起的。我不是故意挑微软的毛病；他们的主要竞争对手也因为类似原因发生过严重故障，而且大家都已经建立了流程来降低这类故障再次发生的风险。

我也不是故意针对大型云公司。要说的话，那边的情况比大多数创业公司都要好，哪怕是资金非常充裕的那些。据我所知，大多数"独角兽"创业公司并没有一个像样的测试/预发布环境，让他们能够测试有风险的配置变更。我能理解其中的原因——搭一个好的 QA 环境很难，要让它足够贴近生产环境、能真正测试配置变更更是难上加难，而且就像不系安全带开车一样，绝大多数时候什么坏事都不会发生。如果我得自己动手做一条安全带才能开车，我可能也不会系安全带。话又说回来，如果不开安全带开车像改配置一样可怕，我倒可能会认真考虑一下。

[早在 1985 年，Jim Gray 就观察到](http://research.microsoft.com/en-us/um/people/gray/papers/TandemTR85.7_WhyDoComputersStop.pdf)："操作员动作、系统配置和系统维护是故障的主要来源——占 42%"。自那以后，各种研究也得出了类似的结果。例如，[Rabkin 和 Katz](http://asrabkin.bitbucket.org/papers/software12.pdf) 发现了以下故障原因：

![Causes in decreasing order: misconfig, bug, operational, system, user, install, hardware](articles/a07/images/a07-002.webp)

### 硬件

机器的几乎每个部件都可能出故障。许多部件还可能导致数据损坏，而且损坏率往往远高于标称值。例如，[Schroeder, Pinherio, 和 Weber](http://research.google.com/pubs/pub35162.html) 发现 DRAM 的错误率比标称值差了一个数量级以上。静默错误的数量多得惊人，这其实在 Google 还没改用 ECC RAM 之前就给他们造成过问题。即便有错误检测硬件，事情也可能出错；依赖[以太网校验和来防止错误是不安全的](http://noahdavids.org/self_published/CRC_and_checksum.html)，我个人就见过格式错误的报包被当作有效包通过。在大规模场景下，如果你指望硬件检查能捕获硬件数据损坏，你遇到的未检出错误会比预想的更多。

针对故障部件的故障转移本身也可能失败。[这次 AWS 故障讲述了一个典型的故事](https://aws.amazon.com/message/67457/)。尽管采取了听起来合理的措施定期测试发电机电源故障转移流程，但当一场风暴切断了电力供应，而一组备用发电机在加载时未能正确供电时，AWS East 的相当一部分还是宕机了。

### 人

这一节或许应该叫流程错误而不是人为错误，因为我认为让人类处于可能意外引发灾难性故障的位置，本身就是一个流程缺陷。人们普遍接受的一点是：如果你在运行大规模系统，就必须拥有对硬件故障足够健壮的系统。只要算一算机器多久死一次，就很明显：对硬件故障不健壮的系统不可能可靠。但人类比机器更容易犯错。别误会，我喜欢人类，我的一些最好的朋友就是人类。但如果你反复把一个人放在可能引发灾难性故障的位置上，灾难迟早会发生。然而，下面这种模式至今仍然相当常见：

> 哦，我们马上要做一个有风险的操作了！好，那让大家在执行这个危险操作时非常非常小心。糟糕！我们现在全局宕机了。

以“因为这是一次高风险操作，所以采用了 foobar 高风险协议”开头的复盘（postmortem）非常普遍，以至于我现在把那些为防范人为风险而额外增加的人工操作步骤视为一种运维异味（ops smell）。常见的协议包括让多个人观看或确认操作，或者让运维人员随时待命以防灾难发生。这些都是合理的做法，也能在一定程度上降低风险，但在我读过的很多复盘报告中，自动化本可以大幅降低风险，甚至完全消除风险。有很多案例中，故障之所以发生，是因为期望某个人完美地执行一系列指令，而这个人没有做到。这正是程序擅长的事情！另一些案例中，则期望人去执行人工错误检查。这类事情有时更难自动化，收益也不那么明显（因为人可能会发现程序遗漏的错误情形），但在我见过的大多数情况下，把这类事情自动化仍然是净收益。

![Causes in decreasing order: human error, system failure, out of IPs, natural disaster](articles/a07/images/a07-003.webp)

在 IDC 的一项调查中，受访者将人为错误票选为数据中心里最令人头疼的问题成因。

我觉得有意思的一点是，人为错误在公开复盘报告中出现的比例似乎偏低。据我了解，Google 和微软的自动化程度都远高于大多数公司，所以我预期他们的复盘数据库中人为错误导致的故障占比应该比我看到的公开复盘报告更低，但事实恰恰相反。我的猜测是，当根因是由有风险的手动流程引发的人为错误时，公司更不愿意撰写公开复盘报告。另一种乍看合理的解释是，技术的改进实际上提高了由人为因素导致问题的比例——这在某些行业确实如此，比如航空业。但我怀疑在这里并非如此，因为很多公司仍在进行大量的手动操作，不过如果无法拿到多家公司的复盘数据库，就无法确切判断。如果任何公司希望让这类分析（以及其他分析）得以进行（可以做匿名化处理），请联系我。

### 监控 / 告警

缺乏恰当的监控从来不是问题的唯一原因，但往往是一个重要的促成因素。与人为错误一样，这类问题在公开的事后复盘（postmortem）中似乎也未被充分呈现。当我与其他公司的人谈论他们最严重的事故边缘事件（near disaster）时，其中有相当大一部分源于没有建立起合适类型的告警。他们通常靠某种运维英雄主义才避免了足以需要写公开复盘的重大灾难，但英雄主义不是一个可扩展的解决方案。

有时，这些事故边缘事件是由隐蔽的编码 bug 导致的，这可以理解。但更常见的是，它们源于明摆着的流程 bug，比如对一整类故障没有明确的升级路径（escalation path），导致错误的团队调试问题花了半天时间；或者没有备份值班（backup on-call），导致当值班人员（不可避免地）没有注意到出了问题时，系统丢失或损坏数据长达数小时才有人发现。

[2003 年美加大停电](https://en.wikipedia.org/wiki/Northeast_blackout_of_2003)就是一个很好的例子。它本可以只是一次轻微的故障，甚至只是一次轻微的服务降级，但（除其他原因外）一系列被错过的告警使它成为了有史以来最严重的停电事故之一。

### 还不是结论

这里本该是结论的位置，但在写出某种结论或行动号召之前，我真的很想先做一些认真的数据分析。我应该寻找什么？我还应该考虑哪些其他主要的常见错误类别？这些不是反问句，我是真的想听听大家认为我还应该思考哪些类别。[欢迎在这里联系我](https://twitter.com/danluu)。我也在尝试收集[公开的事后复盘](https://github.com/danluu/post-mortems)。

总有一天，我会认真去做那份系统的分析，但即使不去通读并归类成千上万份事故复盘，光是读了这一大堆复盘之后，我在某些事情上的做法大概也会有所不同。我会在代码评审中把相对更多的时间花在错误和错误处理代码上，把相对更少的时间花在正常路径（happy path）上。我还会花更多时间去检查并努力说服人们修复那些“显而易见”的流程问题。

这些故障模式中让我觉得有点奇怪的一件事是：当我和其他人聊起我的发现时，至少有一个人对我说，我发现的每一个流程问题都是显而易见的。但这些“显而易见”的问题仍然造成了大量故障。有一个例子，有人对我说我讲的这些内容显而易见，而几乎在同一时刻，他们公司的一项价值数十亿美元的服务正在经历全球性宕机，原因恰恰就是我们正在谈论的那件事。一件事显而易见，并不意味着它就有人在做。

### 其他资料

Richard Cook 的 [How Complex Systems Fail](http://web.mit.edu/2.75/resources/random/How%20Complex%20Systems%20Fail.pdf) 采用了一种更通用的视角；他的工作启发了 [The Checklist Manifesto](http://www.amazon.com/gp/product/0312430000/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=0312430000&linkCode=as2&tag=abroaview-20&linkId=2VKSNUT3M4W7KUMR)，而这本书挽救过生命。

Allspaw 和 Robbin 的 [Web Operations: Keeping the Data on Time](http://www.amazon.com/gp/product/1449377440/ref=as_li_qf_sp_asin_il_tl?ie=UTF8&camp=1789&creative=9325&creativeASIN=1449377440&linkCode=as2&tag=abroaview-20&linkId=U7MG5A2J6OLQG627) 在 Web 应用的语境下讨论了这类问题。Allspaw 还写了一篇不错的文章，介绍了[来自其他领域的一些相关文献](http://www.kitchensoap.com/2011/04/07/resilience-engineering-part-i/)。

在离我的本行稍微近一些的领域里，对故障成因的研究有着很长的历史。其中一些代表作包括 [Jim Gray 的 Why Do Computers Stop and What Can Be Done About It?](http://www.hpl.hp.com/techreports/tandem/TR-85.7.pdf)（1985）、[Oppenheimer 等人的 Why Do Internet Services Fail, and What Can Be Done About It?](https://www.usenix.org/legacy/event/usits03/tech/full_papers/oppenheimer/oppenheimer_html/)（2003）、Nagaraja 等人的 Understanding and Dealing with Operator Mistakes in Internet Services（2004）、[Barroso 等人的 The Datacenter as a Computer](http://www.morganclaypool.com/doi/abs/10.2200/S00516ED2V01Y201306CAC024)（2009）的一部分，以及 [Rabkin 和 Katz 的 How Hadoop Clusters Break](http://asrabkin.bitbucket.org/papers/software12.pdf)（2013），还有 [Xu 等人的 Do Not Blame Users for Misconfigurations](http://cseweb.ucsd.edu/~tixu/papers/sosp13.pdf)。

同样有着悠久历史的还有对飞机可靠性的研究，[流程如何在几十年间演变的这段历史](https://en.wikipedia.org/wiki/Reliability-centered_maintenance)非常引人入胜，不过我不确定该如何把这些经验推广开来。

顺带一提，我觉得很有意思的一点是，挤出额外的正常运行时间和可靠性竟如此困难。1974 年，[Ritchie 和 Thompson](http://web.eecs.umich.edu/~prabal/teaching/eecs582-w13/readings/ritchie74unix.pdf) 写到过一个"成本低至 40,000 美元"、正常运行时间达 98% 的系统。十年后，Jim Gray 把 99.6% 的正常运行时间当作相当不错的基准。如今我们可以做得远比这更好，但要做到这一点所需的复杂程度却令人咋舌。

#### 致谢

感谢 Leah Hanson、Anonymous、Marek Majkowski、Nat Welch、Joe Wilder 和 Julia Hansbrough 对本文草稿提出意见。Anonymous，如果你不想再保持匿名，可以在 Zulip 上给我发消息。给想记比分的人：其中三位来自 Google，一位来自 Cloudflare，还有一位匿名评论者。我随时欢迎评论/批评，但尤其欢迎来自规模较小公司的人的意见。我的这些印象能否推广到更普遍的情况？

感谢 gwern 和 Dan Reif 接受这一邀请，并在这篇文章中发现了一些 bug。
