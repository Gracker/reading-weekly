# 一位第三世界嵌入式工程师回应《RISC-V：他们本该早知道》

![一位第三世界嵌入式工程师回应《RISC-V：他们本该早知道》](articles/a32/images/a32-001.jpg)

2026-08-16 · RISC-V 文章

Dmitry Grinberg 发表了一篇长文，解释他为什么不喜欢 RISC-V，原文在这里：[RISC-V: They Should Have Known Better - Dmitry.GR](https://dmitry.gr/?r=06.%20Thoughts&proj=12.%20RV)。文章上了 Hacker News 首页，也在 Lobsters 上引发了一场不错的争论。这是近期针对这一架构最有分量的批评。虽然我把整套技术栈从 STM32 和 ARM 换到了 RISC-V，一年前还为此做了个视频 [Goodbye STM32 ARM – Meet the CH32 RISC-V Chips That Replaced It!](https://www.youtube.com/watch?v=dAyygPmpspc)，但读完之后我有一部分是很愤怒的，因为他说的很多话看起来带着偏见。

听着，我不打算替 ISA 委员会辩护，RISC-V International 连他们那座金色高塔的会员都没让我进。就架构本身而言，压缩指令集的存储偏移确实很怪，Zicsr 也确实不该是一个你得记得去要的独立扩展，这些坑我全踩过，还写了一本大约完成了 80% 的书，讲的就是在 CH32V003 上踩这些坑——那正是他提到的“RV32E”那一类芯片。

也许我该说明自己是在哪里写作，因为这决定了他这场争论里哪些部分在我看来重要。

我在特立尼达和多巴哥工作，那是委内瑞拉外海的一个小岛国。我想买一块开发板时，不是点一下就次日达，而是要先查卖家到底发不发货到这里、海关会怎么处理（如果最后能到手的话）、折算成特立尼达和多巴哥元一共多少钱。Digikey、Mouser 或任何欧美厂商的“免运费”对我不适用。别人买的芯片免运费，我要为一块一美元的芯片付 60 到 200 美元的运费。事实上，一家知名 PCB 公司曾联系我谈赞助，最后仅因为发货到我的位置就拒绝了我。看这里：

![](articles/a32/images/a32-002.png)

我想教的学生处境一样，尼日利亚、孟加拉国以及所有行业写博客时想不到的地方的学生也一样。从这个位置看，一毛钱的芯片和一美元的芯片之间的差别不是一个可以四舍五入的误差，也不是一段你可以略过、直接进入有趣的编码讨论的细节。它决定的是一个 30 人的班级能不能人手一块芯片，还是 30 个人围着一块演示板看，甚至一块都没有。指令集优雅不优雅，是硬件已经摆到你桌上之后才有资格在意的事。硬件能不能到你桌上，排在前面。所以文章里大多数人滑过去的那一段，在我看来恰恰是最重要的一段。

Grinberg 漏掉的是：RISC-V 为“世界”之外的另外 99% 留出了空间（在这个圈子里，“世界”主要指美国和欧洲），而这跟架构无关。

## 他推导出需求，最后落在 RV32EC

在中断算术之前，在对编码的抱怨之前，他做了一件很仔细的事：他先问，一颗廉价微控制器内核到底是干什么用的。他的回答是，它待在一颗更大的芯片里，戳寄存器、配置硬件模块，用在“MP3 播放器、SD 卡、U 盘”里。真正的工作由周围的定制硅完成。由此他推出这种内核需要什么：低中断延迟、小的裸片面积、好的代码密度，因为代码放在 ROM 或 SRAM 里，两者按字节算都很贵；不要硬件除法器，也许连乘法器都不用，因为不做多少算术；不要特权级隔离，因为那里从不运行不受信任的东西。

然后他自己写下了一句：

> “但是，”你可能会说，“你刚才描述的不就是 RV32IC（或者 RV32EC）吗！”

而更早的时候，他说得很直白：

> 我百分之百确定，RISC-V 最终会拿下廉价到不能再廉价的单次使用微控制器市场。

于是这个月最可信的 RISC-V 批评者坐下来，从第一性原理推导出一颗廉价微控制器内核应该是什么样，得出了十美分芯片所实现的那套指令集，并声明这个细分市场将属于 RISC-V。

他推导出了这颗芯片存在的理由，然后用文章剩下的篇幅生它的气。

这近乎讽刺。

他的争点在于这个结果是不是“应得的”。这是个真问题，我也理解他为什么在意。但这个问题不影响任何一个正在决定拿什么来学的人，因为芯片反正在货架上。

## 我真正强烈反对的地方

他的核心论点在文章开头第一条，比任何编码上的抱怨都大：

> 简单说，高端 CPU 需要的东西，和一颗省成本的小微控制器内核需要的东西，是截然相反的。

他由此得出结论：没有单一 ISA 能同时服务两端，RISC-V 的粉丝是在自欺欺人。理论上，这个前提是对的。但结论不成立，我可以拿此刻摆在桌上的三个东西来说明为什么。

**CH32V003。** 这就是那颗廉价的“RV32EC”：16 个寄存器，没有乘法器，没有除法器，只有机器模式，2KB SRAM，16KB flash，十美分，正是他指定的那颗内核。我用它出过两个产品，一个是带 ToF 传感器、LED 和 AirTag 的垃圾桶监测器，另一个是给客户做的农业产品，到点开关一扇门。它也很适合当一次性器件用，我在口哨开关里展示过这一点：[Clap Switch Is Dead. Here's the RISC-V Powered Whistle Switch!](https://www.youtube.com/watch?v=MNGxA21-kT4)，在我看来它是替换掉价格虚高、已经过时的 Arduino 的最佳器件：[Did Arduino Q Ruin Arduino? - Here's how to Switch to RISC-V with the CH32V003](https://www.youtube.com/watch?v=GJJV-RBiFDg&t=365s)。

**CH32H417。** 一颗双核 MCU，性价比无敌，属于 MCU 里偏高端的一端。它有一颗 400 MHz 的 QingKe V5F 和一颗 144 MHz 的 V3F，896KB SRAM，960KB flash；USB 3.2 Gen1 带集成的 5 Gbps 收发器，100M 以太网 MAC 和 PHY，一个 SerDes 隔离收发器，500 MB/s 高速接口，SDMMC、摄像头接口、显示控制器、图形加速器等等。我在它上面跑起了一个浏览器：[I Built a Web Browser on a RISC-V Microcontroller (No Linux)](https://www.youtube.com/watch?v=jj8A8WJguXc)；用它做基于量子熵的 GAN 猫图生成：[Schrödinger's De/Motivational Quantum Cat: GAN Image Generation on CH32 RISC-V Microcontroller](https://www.youtube.com/watch?v=yjWKd108WVo&t=1s)；还在 150KB 内存以内做了实时人脸识别：[Real Time Facial Recognition on The Edge With CH32H417 RISC-V MCU](https://www.youtube.com/watch?v=d6_rkVJkZG0&t=1s)。我手头还有一堆项目在跑，这些只是来得及录下来发出来的。

**Baochip。** 一颗 VexRISC-V 加 MMU，围绕一套从硅片到操作系统都开放的栈构建：[Baochip-1x: A Mostly-Open, 22nm SoC for High Assurance Applications « bunnie's blog](https://www.bunniestudios.com/blog/2026/baochip-1x-a-mostly-open-22nm-soc-for-high-assurance-applications/)，运行 [betrusted-io/xous-core: The Xous microkernel](https://github.com/betrusted-io/xous-core)——由传奇硬件黑客“bunnie”黄设计的一个带真正进程隔离的 Rust 微内核。特权隔离，正是他说廉价端不需要、因此也得不到的东西。除了 Xous，它还支持 seL4（[vk2seb/bao1x-seL4: seL4 port to baochip-1x](https://github.com/vk2seb/bao1x-seL4)）和 Linux（[pkoscik/baochip-linux: An attempt to boot mainline Linux on a stock Dabao board](https://github.com/pkoscik/baochip-linux)）。我为这颗芯片写了裸机 C SDK：[ArmstrongSubero/dabao-sdk: Bare metal C SDK for the Baochip-1x RISC-V SoC](https://github.com/ArmstrongSubero/dabao-sdk)，它当然也是今年 DEFCON 34 徽章里的那颗芯片：[The New Defcon Badges Pack a Unique Open Source Chip That Doubles as a Security Key | WIRED](https://www.wired.com/story/defcon-34-badge-baochip-andrew-bunnie-huang/)。

我还可以举我为一美元级的 ESP32C3（RISC-V）写的 NES 模拟器：[NES Emulator on $1 ESP32-C3 RISC-V Microcontroller](https://www.youtube.com/watch?v=uwq_g719CPY&t=14s)，或者拿 Orange Pi RV2 折腾 Linux：[OrangePi RV2 5 Minute Unboxing and Setup | RISC-V Ubuntu Linux](https://www.youtube.com/watch?v=8ZvWWQYzQiw)，5 分钟装好，从开机那天起一直跑到现在。

重点是我还能继续列举当前在售 RISC-V 器件有多多样、多容易买到，但那就太跑题了。

我列这些链接是想说：这些器件都基于同一套基础指令集，而我在不到一年、整个栈花费不到 100 美元的条件下掌握了它们全部，从一次性硅片到 PC 级别——当然，不含数据中心算力。

含运费不到 100 美元，我用一种架构探索了一整条纵向栈。受 AI 热潮影响 OrangePi RV2 现在涨价了，但发布时 30 美元还包邮。大约 7 美元我买到 50 颗 CH32V003 加一个调试器；CH32H417 开发板在 analog lamb 上卖 20 美元，用的还是 CH32V003 那同一个便宜（且官方）的调试器；Baochip Dabao 开发板（我为此写了本书，看这里：[The Dabao Book - Payhip](https://payhip.com/b/EwSZv)）我买的时候在 Crowd Supply 上 9.50 美元，买两块加运费花了我 35 美元，总共不到 100 美元。而单是一个 ARM 的调试器，Segger J-Link 就要大约 600 美元——算了，就当 100 美元吧，再加 100 美元运费，大约 200 美元我只能拿到一个 EDU 版 J-Link，没有任何芯片或开发板。真棒。

回到 RISC-V。这些器件的基础指令集都一样，意味着同样的寄存器模型、同样的调用约定、同样的工具链。扩展确实不同，但我在十美分的 CH32V003 上写汇编学到的东西，到其他任何一个上都仍然成立：双核 MCU、跑 Linux 的单板机，或者运行新操作系统的定制安全芯片。我的技能可迁移程度到了这个地步——每一种我在几小时内就能把工具链搭好，专心写应用，调试时也像在家一样。我需要的全部就是 ISA 手册和一个 C 编译器。

现在算算另一边同样的旅程。先不管 x86-64 那个双寡头、专利雷区和几千美元的调试探头，就看 ARM。

相当于 CH32V003 的是 Cortex-M0，属于 ARMv6-M，比如 STM32F030；往上走是 Cortex-M7，ARMv7-M；要在一颗器件上拿到 MMU 跑 Linux、seL4 和 Xous，你就得看 ARMv8-A 之类的应用处理器。这些是 ARM 的不同 profile，特权、异常和系统模型差别很大，往上走要重新学的东西远比“打开另一个 RISC-V 扩展”多。相信我，这些我都用过。

而在这个区间的顶端，差距甚至不是学习曲线的问题。没有任何一颗 Cortex-M 微控制器集成 USB 3.0 SuperSpeed PHY。最接近的双核 ARM 器件是 STM32H747，芯片不错，但没有这个。你需要 USB 3.0 就得彻底离开微控制器类别：i.MX 8 或 RK3xxx，也就是 Cortex-A。你要 MMU、Linux、DDR、PMIC，还有一块不能只画两层的板子。或者你留着 M7，外加一颗桥接芯片。

H417 开发板大约 20 美元。H747 用 TFBGA240 封装，原厂交期二十周，光是芯片就差不多这个价，而且你还没东西可插；Mouser 下单要你先做身份验证，Digikey 也曾因买家的所在地和姓名拒绝订单，知名 YouTuber Hussein Ali（NorthridgeFix）就描述过：[Starlink Repair - Digi-key refused my order.](https://www.youtube.com/watch?v=C1oqFmtatEk)。哦，发货到我的位置还要 60 到 100 多美元。我可以在 WCH 官方 AliExpress 店直接买 H417，包邮，也不用做那些验证手续。我们还没开始聊带 MMU 的 Cortex-A 器件，也没聊它们的调试工具和生态碎片化。

## 这条边界不是技术划出来的

下面这一点最直接地拆掉了他的框架，而且跟编码毫无关系。他把小内核和大内核之间的差距当成架构事实，是需求对立自然产生的结果。在 ARM 芯片上，这不是架构事实，而是一条**产品**边界，由授权来执行。有人试过往 Cortex-M 上加 MMU 吗？物理上的取舍是真实的，区别在于：用 RISC-V 时，ISA 的所有者不替你决定这条边界必须画在哪。你想在 ARM 上用虚拟内存，就得授权一颗 Cortex-A，那是另一个内核家族、另一个 profile、另一次谈判、另一笔版税。没有渐进的路，只有一堵墙，墙那边站着一个销售团队。

对比 Baochip 发生的事。RISC-V 特权规范把主管模式和 Sv32 分页定义为实现可选项。VexRISC-V 是开放内核，有人给它加了 MMU；bunnie 围绕它造了一颗芯片，在上面跑带真正进程隔离的微内核。而我，在特立尼达——一个名字在 ISA 圈子里都没人提起的国家——可以低成本地玩它，还能教给这个地区的其他人。

自由就是这个样子。

没人去申请许可，没人签过什么，没有人按出货量交版税，任何人都能一直学到硅片所基于的 RTL。所以当 Grinberg 在文章里把特权隔离列为廉价端不需要、因此也得不到的东西时，他描述的其实是 ARM 产品分层的属性，却把它归给了指令集设计。在 RISC-V 里，这只是特权规范里的一个复选框：在十美分的器件上你关掉它，因为不想为它花面积；需要时打开，底下的指令集两边都一样。

这才是两个生态真正的差别，也是为什么“一个 ISA 不能服务两端”这句话，看你站哪边，读起来不一样。一边，两端由物理和成本隔开；另一边，两端由物理、成本，还有一纸合同隔开。

## 他所说的碎片化

收尾前我想回应他对碎片化的立场。他说扩展机制让标准碎片化，这没错。Zcb 从 C 里拆出去很烦，Zicsr 不在基础里默认包含也很烦。厂商添加私有中断硬件确实让事情更碎，我把 NuttX 移植到 CH32V307 时亲身领教过（[Porting Apache NuttX RTOS to the WCH CH32V307: A Deep Dive into the PFIC and Everything That Went Wrong](https://rvembedded.com/blog_post/3/)）。

但这个机制正是他自己开头那个问题的答案。一套指令集能既待在十美分、16 个寄存器的器件里，又待在跑受保护多进程操作系统的芯片里，原因恰恰是小的那颗不背大的那颗的包袱。中间没有一颗两边都伺候得不好的折中内核——而那正是“需求截然相反”通常会逼出来的东西。碎片化和可扩展性是同一个属性，你没法只要一个不要另一个；这个取舍是否值得，可以争论，我不认为答案显然。

我确实认为他在重要的那一点上说对了，而且对的方式恰好有利于他批评的东西。RISC-V 不会因为编码优雅而拿下廉价微控制器市场。它会因为器件只要十美分、因为往上的梯子都是同一套指令集而拿下它。它会去那里，是因为第三世界国家的一名嵌入式工程师可以点亮一颗廉价 LED，看见硅片里的晶体管（[Infra-Red, In Situ (IRIS) Inspection of Silicon « bunnie's blog](https://www.bunniestudios.com/blog/2023/infra-red-in-situ-iris-inspection-of-silicon/)），花一杯咖啡的钱就拿到 50 颗芯片加调试器和免费开发工具，还包邮。也意味着世界级工程师可以把 MMU 设计进那些守门人永远不会给授权的芯片里。

他写这会发生，“不是由于它的 ISA 设计，而是尽管有它”，语气带着一点指责。从这里读，那不是指责。靠价格和可获得性取胜不是低级的胜利，它决定谁能在房间里。一种架构以十美分一颗、开放工具链、不用谈判授权的姿态来到我的国家，让嵌入式系统进入了一群人的能力范围——他们原本只能看着别人的演示板，消费别人的产品，永远匹配不上别人手里的东西。这就是自由、开放的力量，也是最真实意义上的民主。

这是个比优雅更好的理由。我还想告诉 Grinberg 先生：他在文章里随手抛出的“特权”这个词，也取决于你站在世界的哪里。

就说到这。

* * *

_阿姆斯特朗·苏贝罗（Armstrong Subero）是嵌入式系统工程师，在 Apress/Springer 出版过书。他在特立尼达和多巴哥构建 [Rovari](https://rvembedded.com/) RISC-V 教育平台。_
