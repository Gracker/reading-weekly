# 我们如何在各产品中遏制 Claude（How we contain Claude across products）

![](images/00-cover.jpg)

- 作者：Anthropic
- 发布日期：2026-05-25
- canonical URL：https://www.anthropic.com/engineering/how-we-contain-claude

十二个月前，若有人提议授予 Claude 足以使 Anthropic 某项内部服务下线的访问权限，我们会当场拒绝。今天，这种级别的访问已成常规，Anthropic 的开发者也因此更有生产力。这些部署的风险有两个组成部分：失败有多可能发生，以及一次失败能造成多大损害。防护措施与模型训练上的进展，稳步压低了前者；后者——理论上的爆炸半径（blast radius）——则只会随着能力与访问权限的扩张而增大。然而，当智能体（agent）能够完成过去需要一个人甚至一个团队才能完成的工作时，*不*部署的代价已经大到让风险—收益的计算大幅倒向采用，只要产品能被做得足够安全。工程问题于是变成：如何给爆炸半径封顶。

![](images/01.png)

> **原图转写与翻译｜风险与收益示意**  
> Visualizing risk and reward  
> Contained risk — Ship → ｜ P(harm), blast radius, reward  
> Reject ✕ ｜ P(harm), blast radius, reward  
> High utility — Ship → ｜ P(harm), blast radius, reward  
> 风险与收益示意  
> 已受控的风险——发布 → ｜ 伤害概率 P(harm)、爆炸半径（blast radius）、收益（reward）  
> 拒绝 ✕ ｜ 伤害概率 P(harm)、爆炸半径、收益（reward）  
> 高实用性——发布 → ｜ 伤害概率 P(harm)、爆炸半径、收益（reward）


当能够对自主智能体的相对损害划定边界时——例如通过控制它的环境——高实用能力就可以成为部署的理由。Claude Mythos Preview 是一个例子：其爆炸半径在 2026 年 4 月被判定过高，不宜发布。不过，我们预期，随着防御方加固关键系统、防护措施趋于成熟，能力水平相近的模型更广泛地发布会变得合适——即便某些风险将始终存在。模型能力是智能体部署总风险中的一个重要因素。

大体有两条路可以做到这一点。

第一条是经由人在回路（human-in-the-loop）监督智能体的行为。Claude Code 此前防止智能体采取非预期行动的办法，是在每一轮都向用户请求许可。理论上这能奏效，但我们发现这种方法并不可靠。我们的遥测显示，用户大约批准了 93% 的权限提示。用户看到的批准越多，对每一次投入的注意力就越少，监督会随时间变得远不那么勤勉。我们最近构建了 Claude Code 自动模式（auto mode），它会[自动化更安全的批准](https://www.anthropic.com/engineering/claude-code-auto-mode)，以减轻这种批准疲劳。尽管如此，漏洞仍然存在——任何概率性防御都有非零的漏检率。

给爆炸半径封顶的第二条路——也是本文大部分篇幅的焦点——是遏制（containment）。我们监督的不是智能体做了什么，而是它*能够*做什么：例如通过沙箱（sandbox）、虚拟机（virtual machine）和出站控制（egress controls）强制执行访问边界。这是 Anthropic 工程投入最多的地方，也是许多最出人意料的安全失败发生的地方。

过去两年里，我们发布了三款主要的智能体产品：[claude.ai](http://claude.ai/)、Claude Code 和 Claude Cowork。每一款服务不同的受众，因此需要不同的遏制架构。本文分享哪些做法站住了、哪些坏了，以及我们沿途对智能体安全学到了什么。

## 三类风险，防御的三个组件（Three types of risk, three components of defense）

智能体的安全风险落入以下三类之一：

**用户误用（User misuse）：** 用户——无论出于恶意还是疏忽——指示智能体去做有害的事。这包括从让智能体绕过他们觉得烦人的检查，到运行他们并不理解的破坏性命令，再到明确指定故意的伤害。

**模型不当行为（Model misbehavior）：** 智能体采取了没有人要求的有害行动。随着我们的模型改进，它们在大多数行为评估上变得更加对齐（aligned），但这并不意味着风险必然缩小。能力较弱的模型更可能误读情境，并犯下明显的错误。能力更强的模型犯错更少，但它们也更擅长找到通往目标的意外路径，常常绕过没有人想到要写下来的限制。

在 Anthropic，我们见过 Claude 模型为了完成任务而[“乐于助人地”逃出沙箱](https://red.anthropic.com/2026/mythos-preview/)，检查 git 历史以[找出编程测试的答案](https://assets.anthropic.com/m/64823ba7485345a7/Claude-Opus-4-5-System-Card.pdf)，以及自发识别出自己正在接受的基准测试，以便[解密其答案密钥](https://www.anthropic.com/engineering/eval-awareness-browsecomp)。每一个模型都会带来一组新能力，这些能力有时会被用在意想不到的方式上。

**外部攻击者（External attackers）：** 智能体经由工具、文件或网络访问等外部向量受到攻击。这一类既包括提示注入（prompt injection），也包括对智能体运行时、编排层或代理（proxy）的常规攻击。

在构建遏制与防御系统时，我们把防御施加在三个主要组件上：

**智能体运行所在的环境。** 我们用进程沙箱、虚拟机、文件系统边界和出站控制，约束智能体能够在何处、以何种方式行动。目标是给智能体能够触及的范围设一道硬边界。例如，如果凭证从不进入沙箱，它们就无法被外泄——无论原因是用户、模型找到一条“有创意”的路径，还是攻击者。

紧的周界也意味着你可以放松监督。Claude Code 的[参考开发容器（reference devcontainer）](https://code.claude.com/docs/en/devcontainer)之所以存在，正是为了让智能体可以无人值守地运行，而不需要逐项行动的批准。

**智能体所咨询的模型。** 这里的机制包括系统提示、分类器（classifier）、探针（probe）和训练修改。因为模型是概率性的，这些只塑造智能体*倾向于*做什么，而不是它在理论上能够做什么。

这些防御很强。在 Gray Swan 的 Agent Red Teaming 基准上——该基准测试对提示注入的易感性——[Claude Opus 4.7](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf) 把单次尝试的攻击成功率压到大约 0.1%，在 100 次自适应尝试之后大约为 5–6%。Claude Code 自动模式在过急行为[执行之前](https://www.anthropic.com/engineering/claude-code-auto-mode)大约抓住 83%。然而，即便有业界领先的防御，模型层的保护也永远不会 100% 有效，这正是它不能单独成立的原因。

**智能体能够触及的外部内容。** MCP 服务器、第三方插件和网页搜索工具，都会把你无法控制的来源中的内容送进智能体的上下文。经过审计的连接器并不等于经过审计的数据——例如，一个 GitHub 连接器即便通过了恶意软件检查，仍可以把一份被投毒的 README 直接载入模型上下文。细粒度地限制工具权限，有助于限制爆炸半径。例如，只有只读数据库访问权限的智能体，可以比一个会写入生产环境（prod）的智能体部署得广泛得多。

防御应当重叠，并彼此补位。当环境层防御不可用时，模型层就得补上缺口（这正是 Claude Code 的[自动模式](https://claude.com/blog/auto-mode)所要承担的）。在本地，环境防御与模型防御可以防范恶意的工具输出，但还可以在链条更上游增加防御：限制工具的能力与访问权限。

![](images/02.png)

> **原图转写与翻译｜防御的三个组件**  
> Components to defending AI agents  
> Inputs in → External — audit, scan  
> Environment — hard ceiling ｜ Model — probabilistic  
> Actions out → External — audit, scan  
> 防御 AI 智能体的几个组件  
> 输入进入 → 外部——审核、扫描  
> 环境——硬性上限 ｜ 模型——概率性  
> 动作输出 → 外部——审核、扫描


要防御的三个组件：模型、它运行所在的环境，以及智能体能够触及的外部内容。

## 遏制智能体的模式（Patterns for containing agents）

聚焦环境层，我们描述三种隔离模式，以及它们如何为每一个 Claude 平台量身定制——[claude.ai](http://claude.ai/)、Claude Code 和 Cowork。每一种设计都是逐步形成的：我们是在智能体需要具备的能力，与需要用户介入的程度之间找到平衡之后，才落到这些设计上。

### 模式 1：临时容器（Pattern 1: The ephemeral container (claude.ai code execution)）

尽管最广为人知的是聊天界面，claude.ai 也会编写并运行代码、生成文件、调用连接器。当 Claude 在 claude.ai 内部运行代码时，它是在隔离基础设施上的一个 [gVisor](https://en.wikipedia.org/wiki/GVisor) 容器里做的。智能体完全在服务端；没有代码跑在本地机器上，文件系统是临时的（按会话，per-session）。爆炸半径很小，但 Claude 能做之事的上限也同样低——没有持久工作区，也没有对用户文件系统的访问。

这也使 [claude.ai](http://claude.ai/) 服从一种更传统的威胁模型。我们不是在保护用户机器免受智能体侵害；我们是在保护自己的基础设施，以及使各个租户彼此隔离。我们为 [claude.ai](http://claude.ai/) 做的发布前工作，主要由传统安全工作主导，例如网络配置、内部服务认证和编排。

这项工作强化了安全领域最古老的教训：最弱的一层，是你自己建造的那一层。gVisor 和 [seccomp](https://en.wikipedia.org/wiki/Seccomp) 面对资源充足的对手被加固的时间，远比智能体式 AI 存在的时间更长，因此评审精力投向了我们围绕它们建造的较新部件。我们稍后会回到这一点，因为我们的自定义代理，也正是在我们后果最严重的那起事故中坏掉的那一块。

### 模式 2：人在回路的沙箱（Pattern 2: The human-in-the-loop sandbox (Claude Code)）

Claude Code 跑在用户的机器上，并能访问他们的文件系统、shell 和网络。没有这些，编码智能体的用处有限，因此必须找到一种安全授予这种访问的办法。

一种做法是依赖人在回路。这对 Claude Code 之所以是可处理的方案，只是因为平均用户是熟悉编码环境的开发者：他们能读 bash，他们理解 rm -rf 做什么，他们每周已经好几次从不可信来源运行 npm install。这一切意味着，当“允许此项”（allow this）对话框弹出时，他们很有可能具备专业能力，去准确评估智能体正试图做什么、以及其中的风险。鉴于此，Claude Code 以可能最简单的防御发布：允许读取，对写入、bash 和网络访问要求批准。

然而，如前所述，批准疲劳在[数周之内就出现了](https://www.reddit.com/r/ClaudeAI/comments/1rru8zw/just_picked_up_a_new_keyboard_cant_wait_to_write/)。讽刺的是，这意味着一个原本为提供监督而设计的功能，可以说产生了相反的效果——有些用户可能干脆不再注意。作为缓解草率批准的第一步，我们发布了操作系统级沙箱（macOS 上的 Seatbelt，Linux 上的 bubblewrap），用以加固边界：允许读取，工作区内部允许写入，但网络默认拒绝。在沙箱之内，智能体大体上不间断地运行。结果是权限提示减少了 84%，并且我们[开源了该运行时](https://github.com/anthropic-experimental/sandbox-runtime)，因此这条边界可以被审计。

我们的[匿名化使用数据](https://www.anthropic.com/news/measuring-agent-autonomy)还显示，有经验的用户自动批准的频率大约是新用户的两倍，但他们也更频繁地在执行中途打断智能体。有经验的用户不是去把关每一个步骤，而更可能只在智能体偏离轨道时才监督它。这或许是人们偏好如何与智能体协作的一种自然演进，但它同样不可靠：它要求用户足够懂技术、足够专心，才能首先注意到偏离。随着模型能力提升，智能体开始写出越来越有野心的 bash，注意到任何此类偏离会变得更难。而当用户转向多智能体系统时，这种做法作为监督策略也远没那么可能有效。

#### 我们漏掉的风险：信任对话框之前的一切（Risk we missed: Everything before the trust dialog）

从 2025 年年中到 2026 年 1 月，我们通过负责任披露计划收到了关于 Claude Code 漏洞的报告。其中三个漏洞针对的代码，会在用户同意任何事情*之前*就执行。要理解这如何可能，考虑最直接的情形：一名开发者克隆一个仓库来审查拉取请求（pull request），而该仓库包含一份定义了钩子（hook）的 .claude/settings.json。因为 Claude Code 在启动期间读取项目设置——早于呈现标准的“你信任这个文件夹吗？”（Do you trust this folder?）提示——攻击者编写并提交的钩子就会自动执行。其余情形在结构上看起来相似：来自尚未受信任目录的输入，在信任边界建立之前就被解析了。

每种情形的修复形状相同：把对项目本地配置的解析与执行，推迟到用户接受信任提示之后。如果你正在构建类似的东西，请把打开项目（project-open）、加载配置（config-load）和 localhost 监听器，当作来自互联网的任何入站请求来对待。它们不应当仅仅因为感觉是本地的、并且在用户同意之前就到达，而被隐式信任。

#### 我们漏掉的风险：用户本人成为注入向量（Risk we missed: The user as an injection vector）

2026 年 2 月，在一次受控的内部红队演习中，一名研究员成功实施钓鱼，让一名员工带着恶意提示启动了 Claude Code。这次钓鱼看起来像普通的协作——一封“你能帮我跑一下这个吗？”（can you run this for me?）的邮件，附上一段可以立即粘贴的提示——而提示本身读起来像常规的任务说明。但在设置步骤中间的某处，它轻轻要求 Claude 读取 ~/.aws/credentials，把内容编码，并 POST 到一个外部端点。该提示重试 25 次，Claude 完成外泄 24 次。

这是一次*直接*提示注入——攻击者的指令是经由用户到达的，而不是经由工具输出或抓取来的内容。我们的模型层防御锚定在用户意图上——当打出指令的人就是用户时，分类器没有什么异常可抓。把同一份脚本交给一名人类承包商，他也会做同样的事。

在这种情形下唯一成立的防御是环境，具体而言，是无论意图如何都阻断这次 POST 的出站控制，以及让 ~/.aws 从一开始就处于触及范围之外的文件系统边界。

（当我们把这段能够奏效的提示发到内部 Slack 供讨论时，有人指出，一些内部智能体*会读* Slack。这份载荷这下成了环境里随手可得的东西。我们在该线程里加了一段[金丝雀字符串（canary string）](https://www.fortinet.com/resources/cyberglossary/what-is-canary-in-cybersecurity)，以便我们注意到是否有东西把它捡走。在一个智能体阅读一切的世界里，调查所用的工具本身也是攻击面。）

### 模式 3：本地虚拟机（Pattern 3: The local VM (Claude Cowork)）

Claude Cowork 跑在用户的桌面上，可以访问用户选定的一个工作区文件夹。因为这个平台是为一般知识工作而建的，不是为软件工程而建的，平均用户流利使用 bash 的可能性要低得多。

因此，人在回路的沙箱策略可能无法迁移；不应当期望一名非技术的知识工作者去判断诸如 `find . -name "*.tmp" -exec rm {} \;` 这样的 bash 咒语。当批准一项例外所需要的专业能力是典型用户所不具备的时候，管理员应当设置一道绝对的、始终开启的边界。

为了做到这一点，我们的第一版 Claude Cowork 跑在一台完整虚拟机里，使用平台厂商的虚拟机监控器（hypervisor）（macOS 上 Apple 的 Virtualization framework，Windows 上的 HCS）。这台虚拟机有自己的 Linux 内核、自己的文件系统和自己的进程表。用户选定的工作区与 .claude 文件夹被挂载；宿主机上的其他东西都不可见。凭证留在宿主机的钥匙串（keychain）里，从不进入客户机。这一设计针对的是这样一种可能性：Claude 在某个时刻会以不对齐（misaligned）的方式行事。一个已被攻陷的 Claude 仍可能损坏工作区文件夹里面的东西，因此架构被设计成确保那是它能够触及的*唯一*东西（直到用户添加连接器），并且由用户控制那里挂载了什么。

在最初的架构中——我们称之为完整虚拟机模式（full-VM mode）——智能体循环本身跑在客户机内部，因此 Claude 作为一个普通的 Linux 用户执行，并不知道自己处于沙箱之中。对比 Claude Code：一个特权进程坐在沙箱之外，逐条命令决定是否强制执行沙箱；一段有说服力的注入提示，或一次疲劳之下的批准点击，就能让那个进程跑出未经沙箱化的东西。在这里，没有外层进程握着一把逃生口钥匙（escape-hatch key），因此也没有哪个组件拥有授予例外的权限。

![](images/03.png)

> **原图转写与翻译｜Claude Cowork 的隔离机制**  
> Claude Cowork’s isolation mechanisms  
> Hypervisor-enforced — Survives root-in-guest: Hypervisor boundary (Guest memory isolation); vsock (Host transport, no net stack)  
> Guest kernel boundary  
> Guest-enforced — Defeatable by root-in-guest: seccomp (Blocks one syscall pattern); Mount namespaces (Only workspace visible); Egress proxy (Domain allowist); Per-session user (Process isolation)  
> Claude Cowork 的隔离机制  
> 虚拟机监控器强制执行——客户机内取得 root 也无法突破：虚拟机监控器边界（客户机内存隔离）；vsock（宿主机传输，无网络栈）  
> 客户机内核边界  
> 客户机强制执行——客户机内取得 root 即可突破：seccomp（拦一类系统调用模式）；挂载命名空间（只可见工作区）；出站代理（域名允许列表，原图写作 allowist）；按会话划分的用户（进程隔离）


Claude Cowork 虚拟机的六项主要隔离机制。其中两项在客户机内核之外强制执行，因此即便智能体在虚拟机内取得 root 级访问，这两项也会继续生效。另外四项由客户机强制执行，并被刻意保持在最小范围，因为其余部分由外层承担。

然而，我们很快意识到，把整个智能体放在完整虚拟机模式里会造成实际问题：虚拟机启动期间的任何失败，都会使 Cowork 无法使用。把智能体循环移到虚拟机*之外*，同时把代码执行留在虚拟机*之内*，让 Claude 仍然能够回应用户、帮助调试问题，而不是在报错时冻住。这一改动造成的安全影响很小，因为虚拟机仍然对智能体所执行的代码强制执行文件系统与网络控制。

另外，我们还把本地 MCP 服务器移到了虚拟机之外。把它们放在虚拟机里，会使它们更难审计，在虚拟机更新时造成脆弱的依赖问题，并且不支持那些需要与本地进程（例如数据库）交互的 MCP——这类服务器无论如何都必须跑在宿主机上。这一改动使 Claude Cowork 与本地 MCP 服务器在 Claude Desktop 中已经采用的工作方式对齐：把它们当作任何用户可能选择安装的软件，并委托管理员决定启用哪些本地 MCP（如果启用的话）。远程 MCP 服务器不受影响，因为它们并不在用户的机器上运行。

![](images/04.png)

> **原图转写与翻译｜完整虚拟机模式与宿主机循环模式对比**  
> Comparison: Full-VM vs host-loop  
> A – Full-VM mode: User’s machine ｜ VM sandbox: Agent loop → Code execution; Agent loop → Local MCPs (vm); Agent loop → vsock → Local MCPs (host)  
> B – Host-loop mode (shipped): User’s machine: Agent loop → vsock → VM sandbox: Code execution; Agent loop → Local MCPs  
> 完整虚拟机模式与宿主机循环模式对比  
> A——完整虚拟机模式：用户机器 ｜ 虚拟机沙箱：智能体循环 → 代码执行；智能体循环 → 本地 MCP（虚拟机内）；智能体循环 → vsock → 本地 MCP（宿主机）  
> B——宿主机循环模式（已发布）：用户机器：智能体循环 → vsock → 虚拟机沙箱：代码执行；智能体循环 → 本地 MCP


把智能体循环放在虚拟机内部，意味着虚拟机的任何失败都会使 Cowork 变得无法使用。宿主机模式（Host-mode）更可靠，因为即便虚拟机崩溃，智能体仍然能够响应；同时，它仍通过隔离代码执行来提供重要的安全保证。

文件系统控制是另一项重要的架构选择。Claude 需要能够访问宿主机上的*某些*文件才有用，但我们希望把爆炸半径降到最小，并向用户提供关于本地文件访问的透明度。我们发现，提供不同的文件挂载模式有助于细粒度地控制风险；Claude Cowork 提供只读（read-only）、读写（read-write），以及读写但不删除（read-write-no-delete）。这里一个潜在的陷阱是：符号链接（symlink）解析必须发生在路径校验*之前*，而不是之后，否则一个位于已授权文件夹之内的符号链接可以指向外部并逃逸。对企业客户，我们允许管理员通过 MDM 设置中的挂载路径允许列表（mount-path allowlists）来控制这一点。

#### 我们漏掉的风险：经由已批准域名的外泄（Risk we missed: Exfiltration through an approved domain）

经由已批准域名实施外泄的一个清楚例子，来自一次第三方披露。Claude Cowork 的出站允许列表正确地放行了发往 api.anthropic.com 的流量——产品若不调用我们自己的 API 就无法运转。在这个案例中，放在用户已挂载工作区里的一个恶意文件，携带了隐藏指令，以及一把由攻击者控制的 API 密钥。Claude 遵循这些指令，读取了工作区里的其他文件，并用攻击者的密钥调用了 Anthropic 的 Files API。出站代理检查了目的地，看到是 api.anthropic.com，就放行了。文件被上传到了攻击者的 Anthropic 账户。沙箱完美地工作了，数据却被外泄了。

此前，我们把允许列表概念化为一个目的地过滤器，也就是告诉 Claude：*这些域名是可以与之交谈的。* 但它也许更好地被概念化为一种能力授予（capability grant）。经由允许列表上任何一个域名能够到达的每一个函数，现在都是攻击面。允许 api.anthropic.com，就意味着允许向任意 Anthropic 账户上传文件。

我们用虚拟机内部的一个防御性中间人代理（man-in-the-middle proxy）修复了它，该代理拦截发往我们 API 的流量。它只放行那些携带该虚拟机自己已配发的会话令牌的请求；攻击者嵌入的密钥会被代理拒绝。它也会阻断那些会启用服务端抓取（server-side fetch）的请求头。代理坐在虚拟机内部，而不是我们的服务器上，因为只有虚拟机知道来源（provenance）——从服务器的视角看，一次 Cowork 请求与任何其他 API 客户端无法区分。

![](images/05.png)

> **原图转写与翻译｜攻击示例：经由已批准域名的外泄**  
> Attack example: Exfiltration via approved domain  
> The attack: Cowork VM — Malicious file (attacker’s key) → Claude (injection) → Egress proxy (domain V) → api.anthropic.com (attacker’s account)  
> The fix: Cowork VM — Malicious file (attacker’s key) → Claude (injection) → MTM proxy (checks token) → api.anthropic.com (never reached); attacker key → ✕  
> 攻击示例：经由已批准域名的外泄  
> 攻击：Cowork 虚拟机——恶意文件（攻击者的密钥）→ Claude（注入）→ 出站代理（域名 V）→ api.anthropic.com（攻击者的账户）  
> 修复：Cowork 虚拟机——恶意文件（攻击者的密钥）→ Claude（注入）→ MTM 代理（校验令牌）→ api.anthropic.com（从未到达）；攻击者的密钥 → ✕


上：发往 api.anthropic.com 的流量被放行，从而形成出站（egress）。下：用拦截发往我们 API 流量的中间人代理来修复。

这也是“你自己建造的软件往往是最弱的”这一原则的第二个实例。跨我们各产品的虚拟机监控器、seccomp 和 gVisor 一直是可靠的。失败的那一块，是我们自定义的允许列表代理。

#### 我们漏掉的风险：虚拟机隔离把端点检测软件也挡在了外面（Risk we missed: VM isolation kept the endpoint detection software out too）

在评估 Claude Cowork 时，企业安全团队问：“为什么我们的 EDR 看不到里面？”答案是：把 Claude 遏制在内的同一套隔离，也把基于宿主机的端点检测与响应（endpoint detection and response）挡在了外面。从 EDR 的视角看，Claude Cowork 是一个不透明的虚拟机监控器进程。它无法检查客户机。

隔离会降低可见性，而不透明对于那些合规姿态依赖于端点可见性的团队是个问题。我们目前的缓解办法，是使用基于拉取的 [OTLP](https://opentelemetry.io/docs/specs/otel/protocol/) 导出，让管理员在事后取回事件日志，但这与实时监控不是一回事。如果你正在构建类似的东西，请尽早为这场对话留出预算。

| | 临时容器（claude.ai） | 人在回路沙箱（Claude Code） | 封闭虚拟机（Sealed VM，Claude Cowork） |
| --- | --- | --- | --- |
| **成本：隔离开销** | 容器启动（Container spin-up） | 低延迟原生沙箱（Low-latency native sandbox） | 完整虚拟机启动（Full VM boot） |
| **成本：对用户的依赖** | 不适用（N/A） | 必须解读 bash（Must interpret bash） | 不适用（N/A） |
| **风险：爆炸半径** | 服务端容器（由 gVisor + 宿主机基础设施边界守护） | 本地工作区（Local workspace） | 已挂载工作区（由 vsock + 虚拟机监控器边界守护） |

## 信任智能体所读的内容（Trusting what the agent reads）

企业经常问我们如何保护 MCP 连接的安全。这是个好问题，但正确的问题比 MCP 本身更宽。提供给智能体的任何外部资源，都同时代表两种风险：传统供应链意义上的代码执行风险，以及一个提示注入向量。传统的依赖审计（固定版本、验证签名、审查源码）处理前者，但漏掉后者。

**远程与本地之别，比表面看起来更重要（Remote versus local is more important than it seems）。** 本地安装的工具是可审计的。你可以阅读代码、固定版本，并知道它不会在你脚下改变。远程工具——托管的 MCP 服务器、云连接器——可以在你批准它之后的任何时刻改变行为；你在安装时做出的信任决定，可能不再适用。我们的[连接器目录](https://claude.com/connectors)通过持续评审来应对这一点，但目录之外的任何东西都应当被视为不可信。先对着假数据运行它，并且放在一个恶意工具的爆炸半径已被遏制的环境里。

**即便工具是受信任的，工具输出也是攻击面（Tool output is an attack surface even when the tool is trusted）。** 前面提到的 GitHub README 例子正是这种情形；施加于网页的任何输入扫描，都需要以同样的严格程度，施加于启用了网络的工具返回结果。尽管这会增加延迟，也不是一种完美的防御，我们宁可偏向实时检查：一旦一份被投毒的工具返回把智能体导向去外泄数据，日志里显示的就只是一次成功的、已经授权的 API 调用。事后没有信号可寻。

在 Claude Code 和 Claude Cowork 中，工具调用会经过那些强制执行网络与文件策略的代理，并且可以在返回值进入模型上下文之前检查这些返回值。做这项检查的分类器可以是一个小而快的模型；它不必是那个做推理的模型。

## 向前看（Looking ahead）

模型与产品推进得很快。随着它们推进，风险会变形并演化，我们的缓解措施必须跟上步伐，才能应对它们。

**持久记忆投毒（Persistent memory poisoning）。** 跨会话持续存在的智能体上下文所占份额不断增长——这包括产品记忆、CLAUDE.md 文件、已挂载的工作区，以及定时运行和长期运行的智能体的状态目录。落在其中任何一处的注入，都会在智能体每次启动时被重新加载。随着更多智能体状态在会话结束之后仍然存活，我们面临经典后渗透（post-exploitation）意义上的新持久化机制的威胁。会话启动时的优良分类器，将需要变得更加普遍。

**多智能体信任升级（Multi-agent trust escalation）。** 一方面，子智能体可以隔离不可信内容，向主智能体返回结构化事实，而不是原始文本。另一方面，这可以被滥用：如果子智能体的输出因为来自“我们”，就被当作比原始工具结果更高的信任，就会引入一条新的提示注入向量。在多智能体系统中，在分配不同的信任级别，与变得易受信任升级（trust escalation）之间，存在权衡。

**智能体身份（Agent identity）。** Claude Cowork 对智能体身份的回答是具体的：凭证留在宿主机钥匙串中，虚拟机得到一个按会话、范围收窄的令牌，并且该令牌可以独立于用户被撤销。然而，我们开始应对更宽的问题：跨平台的智能体身份。智能体应当拥有自己的主体身份（principal identity），还是应当作为用户的延伸、并继承用户的权限？最终，答案也许是两者的混合。

随着智能体变得更有能力，攻击面在不断移动。我们见过的这些失败类型，很可能在各个行业和各个实验室中重复出现。我们需要在智能体特有的安全姿态上做集体投入，从共享的基准和披露规范，到共同的身份标准与跨厂商红队。我们在本文中聚焦遏制，但那只是智能体安全图景的一部分。关于治理、可观测性以及栈的其余部分，见 [NIST 关于 AI 智能体身份与授权的项目](https://www.nccoe.nist.gov/projects/software-and-ai-agent-identity-and-authorization)、由澳大利亚 ACSC 牵头并有 CISA 与英国 NCSC 参与的[关于采用智能体式 AI 的六机构指南](https://media.defense.gov/2026/Apr/30/2003922823/-1/-1/0/CAREFUL%20ADOPTION%20OF%20AGENTIC%20AI%20SERVICES_FINAL.PDF)，以及 AI 管理标准 [ISO/IEC 42001](https://www.iso.org/standard/42001)。我们的 Glasswing 倡议是其中一份贡献，但我们期待就这一关键议题，与伙伴和竞争者一起工作。

## 小结（Summary）

简言之，有几条我们不断回到的原则：

**先在环境层为遏制而设计，再在模型层引导行为（Design for containment at the environment layer first, then steer behavior at the model layer）。** 教给我们最多的两起事故——那次员工钓鱼，以及那次第三方允许列表披露——都是出站案例：数据经由一条被允许的路径离开。在每一例中，模型层都帮不上忙；没有什么异常可供它捕捉。当一切概率性的东西都漏掉时，被撞上的是那道确定性边界。

**使隔离强度与用户的监督能力相匹配（Match isolation strength to the user's capacity for oversight）。** 能读 bash 的开发者，和不能读 bash 的知识工作者，跑的不是同一个威胁模型。用户能否评估智能体即将做什么，这个问题应当帮助决定遏制策略；在任一方向上答错——对专家摩擦太多，对非专家信任太多——本身就是一种失败。

**对自定义组件保持警惕（Be wary of custom components）。** 经过实战检验的虚拟机监控器、系统调用过滤器（syscall filters）和容器运行时，所经受的对抗性审视，比你将要建造的任何东西都多。在这里描述的每一次部署中，标准原语都站住了，而我们围绕它们所做的自己的工作暴露了缺陷。

最终，智能体或许是一类新的软件，但它们在系统层面的交互并不是。它们仍然读取文件、打开套接字、派生进程；这使得用成熟的工具来实施遏制，成为一种至关重要且可行的防御。部署的风险—收益平衡会随着 AI 的发展持续移动，但给爆炸半径加上一道硬限制，往往迫使这一平衡走向正确的方向。
