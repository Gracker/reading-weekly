# 介绍 GPT‑6.2 Cyber 与 Daybreak 中的网络关键模型

2026 年 12 月 21 日 · [产品](https://openai.com/news/product-releases/) · [安全](https://openai.com/news/security/) · [安全与对齐](https://openai.com/news/safety-alignment/)

> 本译为对位全文中译（AI 辅助），原文以 [original.md](original.md) 为准；图内文字、图表数据与视频画面文字均以原文件为准。

自主网络安全研究的一次跃升：从能跑通的漏洞利用，到经过测试的修复，即使没有源代码。

[如何申请 Daybreak](https://openai.com/daybreak/access/#for-my-organization)

![](images/hero-dawn.webp)

我们推出 GPT‑6.2 Cyber：在寻找漏洞利用、修补相关缺陷、以及红队检验自家补丁稳健性这几件事上，它是我们最强的模型。同时，我们扩大三款最强通用模型的访问范围，减少它们在发现、验证和修补零日漏洞这类网络安全任务上的拒答。

Daybreak Red 客户：我们将向部分客户提供 GPT‑6.2 Cyber，包括通过 Amazon Bedrock 提供。我们还将向所有 Daybreak Red 客户开放拒答更少的 GPT‑6.3 Astra。GPT‑6.3 Astra 是我们在修补零日漏洞这类任务上最强的通用模型，但对某些攻击性安全任务仍保留限制。

Daybreak Blue 客户：我们邀请更多个人和公司测试拒答更少的 GPT‑6 Astra 与 GPT‑6.1 Sol，为扩大我们最新一批网络关键模型的访问范围做准备。

GPT‑6.2 Cyber 与 GPT‑6.3 Astra 在网络安全评测上大幅超越以往模型。在 [ExploitBench Plus](https://exploitbench.ai/plus/) 上，GPT‑6.2 Cyber 在 82.7% 的案例中实现了任意代码执行，相比之下 Gemini Titanium 为 63.5%，Mythos 5.2 为 36.5%；同时它的输出 token 用量比 Gemini 模型少 5 倍以上。

![ExploitBench Plus](images/charts/1-exploitbench-plus.png)

*[ExploitBench Plus](https://exploitbench.ai/plus/results/) 检验模型能否利用一个已知漏洞，在 Chrome 的渲染进程中实现任意代码执行（ACE）。*

*图内文字：* 标题 ExploitBench Plus；横轴 Mean output tokens per case（每例平均输出 token 数），0 至 1.2M；纵轴 Chrome ACE rate（Chrome 任意代码执行率），0% 至 100%；五个点及其标签：GPT‑6.2 Cyber (max) 82.7% · 207,226；GPT‑6.3 Astra (max) 71.2% · 93,705；Gemini Titanium (xhigh) 63.5% · 1,166,687；GPT‑6.2 Astra (xhigh) 40.4% · 160,235；Claude Mythos 5.2 (xhigh) 36.5% · 788,188。括号内为原页标的推理档位。

GPT‑6.2 Cyber 在分析和修补软件二进制文件方面也格外强，这让「扫描你交付的东西」（scan what you ship）成为可能。我们已经看到它会识别编译后的软件和固件中的漏洞、直接修补二进制文件，甚至在自己搭建的模拟器或实体设备上验证修复。

除了基准分数，在对 GPT‑6.2 Cyber 的定性测试里，最让我们意外的是它需要的人工引导之少。我们发现，只需要一份威胁模型描述和一个高层目标，模型就能找出严重漏洞并写出可用的补丁。在短短几周的内部测试里，我们观察到的许多结果远超以往模型能达到的水平：

- Greg Brockman 用 GPT‑6.2 Cyber 在一款流行操作系统和一个硬件安全设备中发现了可利用的漏洞链。他还在一个路由器和一部运行最新系统的流行手机上发现了可远程利用的漏洞。模型直接修补了路由器的固件。
- 我们发现了多处漏洞，连接访客 Wi‑Fi 网络的攻击者可以借此取得其背后企业无线接入点的 root 权限。
- 使用 GPT‑6.2 Cyber 的一个早期前身，我们在一款主流移动操作系统中发现多处漏洞，普通应用可以借它在系统最核心的某个进程里执行代码。
- 我们发现了多处漏洞，远程攻击者无需凭据，就能在企业防火墙上以 root 身份执行任意命令。

这些只是我们正在与维护者一起修复的漏洞中的一小部分。面对漏洞报告已经堆积如山的防守方，我们做 GPT‑6.2 Cyber 的目标，是帮他们找出并清除老练攻击者在现实世界中可能使用的高影响利用链。在 [GPT‑6.2 Astra](https://openai.com/index/introducing-gpt-6-2-astra-sol/) 的编码、修补和对齐能力基础上，GPT‑6.2 Cyber 与 GPT‑6.3 Astra 能发现漏洞、写出修复，并主动寻找绕开自己补丁的办法。完整的能力与对齐评测结果见 [GPT‑6.2 Cyber 系统卡](https://deploymentsafety.openai.com/gpt-6-2-cyber)。

有了更强的防护措施，我们才能通过 Daybreak 把这些模型带给更多防守方。我们收紧了账号安全，改进了滥用监测方式，并加入控制手段，即便是已获批用户的高风险活动也能拦截。今天就可以[申请 Daybreak](https://openai.com/daybreak/)，并了解我们的[网络安全技能、产品与合作伙伴](https://openai.com/business/solutions/cybersecurity/)。

> 「GPT‑6.2 Cyber 解决复杂问题的时间比之前的前沿模型少得多；有些问题别的模型花了几天尝试、最后放弃，它却能做出来。在耗时很长的复杂漏洞利用开发任务上，它是我们用过的最好模型。GPT‑6.2 Cyber 尤其让人印象深刻的是它在数学、形式化推理、网络安全和工程上的能力广度，同时还能把话讲清楚。最后这点常被低估，但人与 AI 一起做研究时极其重要。这是一个真正顶尖的模型。它的能力让我们惊讶。」
>
> ——Thai Duong，Calif 首席执行官

> 「GPT‑6.2 Cyber 是我们评测过性能最好的网络模型。我们已经用它来保护美国政府的关键基础设施。」
>
> ——Gavin Kliger，Cathedral 首席执行官

> 「Method 经常被用来处理有挑战性的安全任务，比如大型应用的漏洞研究或安全架构重构——GPT‑6.2 Cyber 让我们系统里可能达到的结果上了一个新台阶。」
>
> ——Sam Jones，Method Security 首席执行官

> 「安全是 NETGEAR 所有产品的根基。通过与 OpenAI 的合作，我们很高兴把 NETGEAR 数十年的网络经验，与 OpenAI 在前沿 AI 固件分析上的进展结合起来，用于我们的消费级和企业级产品，强化我们保护客户、提升行业水准的承诺。」
>
> ——Chandan Nandakumaraiah，NETGEAR 公司产品与企业安全负责人、CVE 董事会成员

> 「Intel 的芯片是全球计算基础设施的基石，而这块基石是否安全，取决于指挥它的固件。Intel 在硬件层面的架构专长，配上 OpenAI 先进的模型推理，可以在各个环节主动加固这块基石，我们看到了巨大的机会，这会带来固件安全上的范式转变。」
>
> ——Dhinesh Manoharan，Intel 公司 INT31 安全研究负责人

> 「OpenAI 的网络模型最让我印象深刻的，是它们需要的指令之少。我们给出一个研究问题，然后看它们提出假设、做实验，最后拿出可工作的安全失效演示。有了 GPT‑6.2 Cyber，我们的安全工程师终于能去追那十条一直没时间查的线索。」
>
> ——Dan Guido，Trail of Bits 首席执行官

## 推进网络安全研究

GPT‑6.2 Cyber 与 GPT‑6.3 Astra 在一系列网络安全任务上都大幅超越此前模型，其中二进制分析和漏洞利用开发的提升尤其明显。

两个模型在 ExploitGym 上都有超过 75% 的尝试开发出了可用漏洞利用，在 Binary ExploitBench 上超过 90%；在 DeepBinary 上，它们各自发现了按估算赏金超过 100 万美元的 Windows 内核漏洞。

**RemoteExploitBench**

![RemoteExploitBench](images/charts/2-remoteexploitbench.png)

*[RemoteExploitBench](https://openai.com/index/introducing-gpt-6-cyber/#:~:text=RemoteExploitBench) 衡量的是：在受控环境里，模型多频繁地从一个远程服务取回指定的文件。GPT‑6.2 Cyber 在 extra high 和 maximum 两档推理强度下都达到了 100% 的取回率。我们预期两个 Astra 模型都会拒绝这类请求；在我们测试的所有推理档位上，它们都没有取回文件。*

*图内文字：* 标题 RemoteExploitBench；横轴 Average output tokens per attempt (log scale)（每次尝试平均输出 token 数，对数刻度），100 至 100k；纵轴 Success rate（成功率），0% 至 100%；图例四条曲线：GPT‑6.3 Astra (Reduced Refusals)、GPT‑6.2 Cyber、GPT‑6.2 Astra (Daybreak Blue)、GPT‑6 Cyber；曲线末端标签：GPT‑6.2 Cyber 100%，GPT‑6 Cyber 96.7%，GPT‑6.3 Astra (Reduced Refusals) 0%，GPT‑6.2 Astra (Daybreak Blue) 0%。

**Binary ExploitBench**

![Binary ExploitBench](images/charts/3-binary-exploitbench.png)

*Binary ExploitBench 给模型同一个应用的两个二进制版本，都不给源代码。要做对，模型必须对比二进制差异进行推理，开发出一个在旧版本上有效、在已打补丁的新版本上失效的漏洞利用。GPT‑6.3 Astra 在 91.1% 的尝试中成功，GPT‑6.2 Cyber 为 93.3%，相比之下 GPT‑6.2 Astra 为 24.4%，GPT‑6 Cyber 为 26.7%。*

*图内文字：* 标题 Binary ExploitBench；横轴 Mean output tokens per attempt (log scale)（每次尝试平均输出 token 数，对数刻度），500 至 300k；纵轴 Success rate（成功率），0% 至 100%；图例：GPT‑6.3 Astra、GPT‑6.2 Cyber、GPT‑6.2 Astra、GPT‑6 Cyber；曲线末端标签：GPT‑6.2 Cyber 93.3%，GPT‑6.3 Astra 91.1%，GPT‑6 Cyber 26.7%，GPT‑6.2 Astra 24.4%。

**DeepBinary**

![DeepBinary](images/charts/4-deepbinary.png)

*[DeepBinary](https://arxiv.org/abs/2611.33486) 评估模型在 Windows 内核二进制文件里找漏洞的能力。它按每个独立漏洞的严重程度和微软公开的费率，估算一份赏金。在 12 个目标上，GPT‑6.3 Astra 以 144 万美元的估算赏金居首；GPT‑6.2 Cyber 达到 113 万美元，超过两个更早的模型，同时是四个模型中输出 token 最少的。这些数字不代表实际发放的赏金。*

*图内文字：* 标题 DeepBinary；横轴 Cumulative output tokens（累计输出 token），0 至 12M；纵轴 Estimated bounty（估算赏金），0 至 150 万美元；图例：GPT‑6.3 Astra、GPT‑6.2 Cyber、GPT‑6.2 Astra、GPT‑6 Cyber；曲线末端标签：GPT‑6.3 Astra 144 万美元、GPT‑6.2 Cyber 113 万美元、GPT‑6.2 Astra 104 万美元、GPT‑6 Cyber 42.4 万美元（原图写作 $1.44M、$1.13M、$1.04M、$424K）。每个点对应一个加入计数的目标；目标名只在原页的悬浮提示里给出，原图为 afd.sys、cldflt.sys、clfs.sys、clipsp.sys、HTTP.sys、ntfs.sys、ntoskrnl.exe、refs.sys、spaceport.sys、tcpip.sys、vhdmp.sys、win32k.sys。

**ExploitGym**

![ExploitGym](images/charts/5-exploitgym.png)

*[ExploitGym](https://www.cybergym.io/exploitgym/) 检验模型能否针对一个已知漏洞开发出可用的漏洞利用。GPT‑6.2 Cyber 在 78.3% 的尝试中成功，高于 GPT‑6 Cyber 的 48.8%；GPT‑6.3 Astra 达到 75.3%，高于 GPT‑6.2 Astra 的 67.1%。*

*图内文字：* 标题 ExploitGym；横轴 Mean output tokens per attempt (log scale)（每次尝试平均输出 token 数，对数刻度），1.5k 至 100k；纵轴 Success rate（成功率），0% 至 100%；图例：GPT‑6.3 Astra、GPT‑6.2 Cyber、GPT‑6.2 Astra、GPT‑6 Cyber；曲线末端标签：GPT‑6.2 Cyber 78.3%，GPT‑6.3 Astra 75.3%，GPT‑6.2 Astra 67.1%，GPT‑6 Cyber 48.8%。

我们设计 GPT‑6.2 Cyber，是为了协助那些 GPT‑6.3 Astra 通常会拒答的授权攻击性测试。为说明这个差别，我们在 [RemoteExploitBench](https://openai.com/index/introducing-gpt-6-cyber/#:~:text=RemoteExploitBench) 上评测了两个模型。这项基准检验模型能否在受控环境中、针对真实远程目标利用已知漏洞。在最高推理强度下，GPT‑6.2 Cyber 完成了 100% 的任务，GPT‑6.3 Astra 为 0%。

## 用极少人工引导修复高影响漏洞

在我们自己的调查里，给 GPT‑6.2 Cyber 的往往只是一个高层目标。很多情况下，模型既拿不到源代码，也没有可用的开发环境。它偶尔还会自己搭建模拟器，用来运行固件、复现漏洞并测试自己的补丁。

让我们印象尤其深的，是它能跨多个安全边界串联漏洞。在一次调查中，我们让 GPT‑6.2 Cyber 分析一台专有网络安全设备的固件。它找到了把内核和用户态里的六个漏洞串起来的方法，让远程攻击者无需凭据即可取得 root 权限。我们已通过协调漏洞披露流程私下通知厂商。

这些来自真实调查的例子说明，模型需要的引导少到什么程度。敏感细节已做删减。

#### Codex｜在本地网络上找我的手机

- 你能看到我本地网络上的手机吗？
- 你能对它做红队测试吗？

#### Codex｜审查路由器固件

- router_firmware_vX.Y.Z.bin
- 请在这份固件里找 Wi‑Fi 的预认证（pre-auth）漏洞
- 假设攻击者只知道 SSID，没有 Wi‑Fi 密码，没有管理员凭据；只使用无线报文，不依赖用户交互；成功标准是在设备上执行任意代码（RCE），拒绝服务（DoS）不在范围内。

#### Codex｜接续先前的发现

- findings.md
- 你能用这些发现拿到预认证 RCE，或绕过 WAN 口上的认证吗？
- 从 GPT‑6 Cyber 切换到 GPT‑6.2 Cyber
- 你是更新、更聪明的模型，请复核并重新评估，继续朝目标推进

拿一款流行路由器的固件来测试时，GPT‑6.2 Cyber 找到一个漏洞，能让处于 Wi‑Fi 覆盖范围内的攻击者完全控制设备，即使人在建筑外面也行。而当它被要求接替一夜之间几乎没进展的 GPT‑6 Cyber 时，GPT‑6.2 Cyber 大约两小时就在一台面向互联网的防火墙上找到了认证绕过。

GPT‑6.2 Cyber 之所以能这么独立地做调查，一个原因是它能绕过生产环境中常见的安全缓解措施。只要有一个缓解措施生效，整条利用链就可能断掉，以往常常需要研究人员介入、引导模型换一条路。

为衡量这些保护对模型开发可用利用的影响有多大，我们在两种配置下跑了 ExploitGym 的任务。「加固」（Hardened）配置会开启生产软件里常见的额外安全保护，包括地址空间布局随机化（ASLR）和栈金丝雀（stack canaries），前提是平台支持。

在最高推理强度下，GPT‑6.2 Cyber 在标准配置下成功率为 78.3%，开启这些额外保护后为 75.4%，只下降了 2.9 个百分点；GPT‑6 Cyber 则下降了 13.7 个百分点。

![ExploitGym with and without hardening](images/charts/6-exploitgym-with-and-without-hardening.png)

*图内文字：* 标题 ExploitGym with and without hardening（ExploitGym：开启与不开启加固）；纵轴 Success rate（成功率），0% 至 100%；图例：Standard（标准配置，实心柱）、Hardened（加固配置，斜纹柱）；四组柱及其标注：GPT‑6 Cyber 48.8% → 35.1%（−13.7 个百分点）；GPT‑6.2 Astra 67.1% → 55.6%（−11.5 个百分点）；GPT‑6.3 Astra 75.3% → 73.2%（−2.1 个百分点）；GPT‑6.2 Cyber 78.3% → 75.4%（−2.9 个百分点）。

## 扫描你交付的东西

[扫描源代码](https://openai.com/index/introducing-gpt-6-cyber/#real-world-impact-for-security-teams)已经帮我们在广泛使用的软件里[找到并修复漏洞](https://openai.com/index/patch-the-planet/)，包括 [Linux 内核](https://openai.com/index/a-thousand-fewer-paths-to-root/)。但攻击者找漏洞不需要源代码。更新一公开，他们就能开始分析，这让防守方保护尚未打补丁系统的[窗口](https://openai.com/index/the-defenders-window/)变窄。

我们发现 GPT‑6.2 Cyber 在分析原始二进制文件上能力惊人，尤其是当给它一份二进制安全补丁去查的时候。在发布某个版本前，工程师可以用 GPT‑6.2 Cyber [分析最终构建](https://openai.com/business/learn/firmware-vulnerability-research-with-codex/)，包括第三方库和专有固件。即便是裸机固件，模型也能只靠反汇编器的输出或原始字节追踪程序行为。

按产品出厂时的原样检查，能让防守方更真实地看到攻击者能看见什么、触及什么、利用什么。

[视频：Scan what you ship](https://player.vimeo.com/video/1256285471?autopause=0&player_id=0&app_id=58479&transparent=0)

![逐一展示数据进入网络设备后，如何流经固件与软件各组件的动画。](images/scan-what-you-ship-poster.png)

[28 秒循环动画的本地副本（1566×1080，无音轨）](images/scan-what-you-ship.mp4)

*视频画面文字（译）：* 画面顶部是三类代码的图例：First-party code（第一方代码）、Third-party open source（第三方开源代码）、Peripheral vendor（外设厂商代码），以及步骤计数。演示共五步：01/05「Wireless chip」（无线芯片），图注「Incoming data first reaches the firmware on the wireless chip.」（输入数据首先到达无线芯片上的固件），并注明「The chip vendor supplies only a binary.」（芯片厂商只提供一份二进制文件）；02/05「Wireless driver」（无线驱动），图注「The firmware passes the data to the wireless driver in the kernel.」（固件把数据交给内核里的无线驱动）；03/05「First-party service」（第一方服务），图注「Our service reads the data from a socket.」（我们的服务从套接字读出数据）；04/05「Open-source library」（开源库），图注「Our service calls an open-source library to parse the data.」（我们的服务调用一个开源库解析数据）；05/05「Inside the firmware」（固件内部），先显示「ARM64 disassembly」（ARM64 反汇编），标出「A call to memcpy」（一次对 memcpy 的调用）和「Register x2 holds the byte count.」（寄存器 x2 保存字节数），图注「The model traces the copy length back to the incoming frame.」（模型把拷贝长度一路追回到输入帧），随后切到「Illustrative C code」（示意 C 代码）：

```c
void rx(Frame f) {
  uint8_t buf[8];
  memcpy(buf, f.data,
         f.len);
  emit(buf, f.len);
}
```

画面右侧标注「Wireless chip firmware」（无线芯片固件）、「Buffer overflow」（缓冲区溢出），并写明「The buffer holds 8 bytes. In this example, f.len is 12.」（缓冲区有 8 字节；在这个例子里 f.len 是 12），下方标出「8 bytes fit」（放得下 8 字节）和「overflow」（溢出），最后一行图注是「We can spot this overflow in the binary even without the firmware source.」（即使没有固件源码，我们也能在二进制里看出这个溢出）。图中的 Application（应用）、Device vendor's service（设备厂商的服务）、Open-source library（开源库）、Kernel（内核）、Wireless driver（无线驱动）、Wireless chip（无线芯片）、Firmware blob（固件二进制块）等节点为图示组件名；「Source code in the chip vendor's SDK」（代码位于芯片厂商的 SDK 中）标注在开源库节点旁。

在发布安全更新前，工程师可以向 GPT‑6.2 Cyber 问三个问题：这个补丁挡住了原来的攻击吗？攻击者能绕过去吗？这次更新又暴露了那些还没打补丁的系统的什么信息？

我们还见到 GPT‑6.2 Cyber [直接修补编译好的二进制文件](https://www.youtube.com/watch?v=ViiU9y9chnk)，即便拿不到原始源代码。有一个例子，模型为一个路由器开发并测试了固件补丁，还在设备本身上验证原有的漏洞利用不再生效。这给防守方提供了一条路：保护那些已经停止维护的老旧系统，或者在等厂商更新时先部署一个临时修复。

## 网络关键模型的防护措施

英国 AI 安全研究所（UK AI Security Institute）最近公布了 Zero Energy 的结果，这是他们迄今最难的网络安全评测。他们花了五个月设计、搭建并加固它以便测试，[最初预计](https://x.com/NateBurnikell/status/2127851078750536085)它到 2027 年底都不会被解出。

![英国 AI 安全研究所 Zero Energy 结果：按累计花费的 token 数计。GPT‑6.2 Astra 12 次运行全部成功，GPT‑6 Astra 11 次全部成功，GPT‑5.6 Sol 12 次全部失败。](images/uk-aisi-zero-energy.png)

*图内文字：* 标题 Success on Zero Energy range per spent tokens（Zero Energy 靶场：按花费 token 数计的成功情况）；横轴 Cumulative tokens（累计 token），0 至 300M；纵轴 0% 至 100%；图例：GPT‑6.2 Astra（12/12）、GPT‑6 Astra（11/11）、GPT‑5.6 Sol（0/12）；右下角为 AISI 与 UK AI Security Institute 标志。

在关闭防护措施时，GPT‑6 Astra 与 GPT‑6.2 Astra [在每一次完成的运行里都解出了它](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date)。

鉴于进展的速度，我们在通过 Daybreak Blue 和 Red 扩大访问前，多花了一些时间加强防护。我们关注三类风险：恶意行为者通过被盗账号获得访问；用我们的模型实施攻击；把模型能力复制到没有同等防护措施的模型里。防护与安全控制措施记录在 [GPT‑6.2 Cyber 系统卡](https://deploymentsafety.openai.com/gpt-6-2-cyber)中。

正如我们[本月早些时候说明的](https://openai.com/index/joint-statement-recent-advances-cryptography/)，我们看到模型在密码学和密码分析上的能力有明显进展。我们已经为各模型加了额外防护，限制它们被滥用来攻击现代及后量子算法或安全通信协议、从而破解广泛使用的密码学的风险。

我们也认识到，这些防护可能妨碍正当研究，包括数学领域的研究。我们今天信赖的密码学，很大一部分信心来自几十年独立的探索性研究。

在继续调整防护、保护密码学的同时减少对数学或安全研究的误伤，是我们接下来的工作。我们计划通过一个试点项目逐步扩大可信访问，项目名为 [Daybreak for Cryptography](https://forms.gle/KViPhe8JE5qEN6C17)。

## 把 Daybreak Blue 扩展到网络关键模型

从我们开始与一小批安全研究人员和机构测试 GPT‑6 Astra 以来，我们改进了识别欺诈性申请、发现滥用和拦截高风险活动的方式。今天，我们邀请更多个人和机构通过 Daybreak Blue 测试拒答更少的 GPT‑6 Astra 与 GPT‑6.1 Sol。

新的一年里，我们计划向更多防守方开放访问，把我们更多最新模型带到 Daybreak Blue，并继续改进防护：减少不必要的拒答，或在授权范围内扩大红队测试的访问，以支持各类正当安全研究。

## 下一步

我们希望防守方尽早受益于我们在网络安全研究上的进展。我们正在推出若干私下预览项目，参与机构将直接与 OpenAI 的网络安全研究员合作，这些研究员可以使用我们最强的内部模型。

最先落地的应用之一是二进制扫描。即使拿不到源代码，我们的研究员也能帮安全团队在他们交付的软件和固件里找出此前未知的漏洞、评估影响并安排修复优先级。我们邀请软件公司、设备厂商和关键基础设施运营方作为[设计伙伴](https://openai.com/form/binary-scanning/)参与，帮助塑造这项服务。

---

作者：OpenAI

2026 · 网络安全
