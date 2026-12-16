
[Source page 1]

## SWAM:重新审视 Swap 和 OOMK 以提高移动设备 上的应用程序响应能力

## Geunsik Lim1、Donhyun Kang2、MyungJoo Ham3 和 Young Ik Eom4 {leemgs,yieom}@skku.edu,donghyun@gachon.ac.kr,{geunsik.lim,myungjoo.ham}@samsung.com

## 1,4Dept. of Electrical and Computer Engineering 4College of Computing and Informatics

## 1,3Samsung Research 2Dept. of Computer Engineering

## 1,4Sungkyunkwan University 2Gachon University 1,3Samsung Electronics South Korea

抽象的 移动设备上现有的内存回收策略可能不再有效,因为它 们会对正在运行的应用程序的响应时间产生负面影响。 在本文中,我们提出了 SWAM,一种新的集成内存管理 技术,它弥补了移动设备中交换和终止机制的缺点,并 提高了应用程序的响应能力。 SWAM 由以下部分组成 :(1) 自适应交换,在动态管理交换空间的同时自适应地 执行内存或存储设备的交换;(2) OOM Cleaner,回收交 换空间中的共享对象页面以确保可用内存和存储空间;( 3) EOOM Killer,在最坏的情况下终止进程,同时优先 考虑初始化成本最低的应用程序作为受害者进程。实验 结果表明,与传统方案相比,SWAM 显着减少了 OOM K 杀死的应用程序数量(降低了 6.5 倍),并提高了应 用程序启动时间(快了 36%)和响应时间(快了 41%) 。

## CCS 概念 • 以人为本的计算 → 移动设备。关键词

内存管理、页面回收、交换、OOMK

ACM参考格式: Geunsik Lim1、Donhyun Kang2、MyungJoo Ham3 和 Young Ik Eom4。 2023.SWAM:重新审视 Swap 和 OOMK 以提高移动 设备上的应用程序响应能力。在第 29 届移动计算和网络国际 会议 (ACM

Permission to make digital or hard copies of all or part of this work for personal or classroom use is granted without fee provided that copies are not made or distributed for profit or commercial advantage and that copies bear this notice and the full citation on the first page. Copyrights for components of this work owned by others than ACM must be honored. Abstracting with credit is permitted. To copy otherwise, or republish, to post on servers or to redistribute to lists, requires prior specific permission and/or a fee. Request permissions from permissions@acm.org. ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain © 2023 Association for Computing Machinery. ACM ISBN 978-1-4503-9990-6/23/10...$15.00 https://doi.org/10.1145/3570361.3592518

**图 1:移动设备上的内存回收设施。 OOMK/LMK 自 2008 年 启用。ZRAM 和 Swap 分别自 2014 年和 2016 年启用。灰色条 纹条表示当 ZRAM 和 Swap 都启用时,如果有可用的 ZRAM 空间,则不会激活交换操作。自 2018 年起,LMK 已被 LMK D 取代。该表指的是 OOM 分数、内存阈值和可被 LMKD 杀 死的应用程序的组名称。**

![图 1](articles/a74/images/a74-001.png)

MobiCom ’23),2023 年 10 月 2 日至 6 日,西班牙马德里。 ACM,美国纽约州纽约市,15 页。 https://doi.org/10.1145/357 0361.3592518

1 简介 如今,由于通用计算系统中的内存容量可能无法适应当 代应用程序的内存消耗趋势,因此内存短缺是一个众所 周知的因素,会对整体系统性能产生负面影响。例如, 服务器环境中的深度学习或云服务需要大量内存才能对 大量数据同时执行内存密集型操作,而此类应用程序通 常在其操作需要峰值内存空间时揭示内存短缺问题。同 时,在移动设备中,内存短缺问题可能更加严重,因为 (1)驻留在内存中的应用程序数量随着时间的推移而 增加,(2)可用物理内存空间无法轻松扩展以缓解问 题。人们已经做出了许多努力[8,15,16,22,32,43,44,46,55, 64,71]来缓解移动环境中的这个问题。图 1 显示了移动 设备中内存管理技术的最新历史。如图所示

a rX

iv

## .O S

Ju n

[Source page 2]

ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain Geunsik Lim1, Donghyun Kang2, MyungJoo Ham3, and Young Ik Eom4

图 1,自 2008 年以来,移动设备上的操作系统一直采用 两种类型的机制:交换和终止 [6, 13, 25, 35, 40, 52, 56–5 9, 67]。在移动设备中,当内存利用率达到60%左右时, ZRAM/Swap通过将进程占用的一些内存页移动到内存或 存储设备上的交换区域来确保可用内存空间[4,7,15,45,63 ,71]。然而,当进程重新访问换出的页面时,这些方法 会对应用程序响应时间产生负面影响。将数据重新加载 到内存中需要额外的时间。如果内存利用率接近 80% 或 90%,Low Memory Killer Daemon (LMKD) 和 Out-of-Me mory Killer (OOMK) 就会开始杀死应用程序以立即回收 大量内存空间 [10, 34];但是,当用户重新启动被 LMK D/OOMK 杀死的应用程序时,它也会受到启动时间缓慢 的影响 [65]。请注意,应用程序响应/启动时间非常重要 ,因为它直接影响每个设备专用于每个用户的移动环境 中的用户体验1。因此,应该重新审视和改革传统的内存 管理方案(例如 Swap 和 OOMK)以有效地解决这个问 题。

在本文中,我们提出了 SWAM,它通过三个关键组件 有效地协调传统的交换和杀死方案。 (1)为了有效地 处理交换并最终减少应用程序的响应时间,自适应交换 动态调整交换空间并提供两个独立的交换路径:在内存 上执行交换的快速路径和在底层存储设备上执行交换的 慢速路径。 (2)为了确保SWAM的可用交换空间,OO M Cleaner优先回收包含每个应用程序的共享对象(.so) 文件内容的换出的SO页面(在本文中我们称之为交换清 理)。 (3)为了减少应用程序启动时间,EOOM Killer基 于传统OOMK的机制运行,通过获取重新启动时间的提 示,有效地杀死正在运行的应用程序中重新启动时间较 短的应用程序。

为了进行评估,我们在占据全球市场 83.8%(5.3 / 63 亿,2021)的 Android 移动设备 [17] 中实施了 SWAM [ 3, 36],并进行了多次实验来确认 SWAM 的有效性。我 们的评估结果明确表明,SWAM 通过在多种内存压力场 景下优雅地选择受害应用程序,保证了正在运行的应用 程序的可用内存空间和快速响应时间。特别是,在具有 8 GB RAM [31] 的移动设备上进行的实验中,SWAM 显 着减少了 OOMK 杀死的应用程序数量高达 6.5 倍,并提 高了应用程序启动时间(快了 36%)和应用程序响应时 间(41%)

1User experience refers to the overall experience of perception, reaction, and behavior that users feel and think while using the products and services.

更快),与传统方案相比。综上所述,本文的主要贡献 如下。 (1)我们首先研究传统操作系统的Swap和OOMK如何 保护可用内存空间,并分析其内存空间回收机制的副作 用(§2和§3)。

(2)基于我们的观察,我们引入了一种新颖的移动感 知内存管理方案 SWAM,并详细描述了 SWAM 如何补 充传统交换和终止机制的缺点(§4)。 (3)我们使用 最先进的移动设备上的各种移动工作负载对 SWAM 进 行全面评估,并将 SWAM 与现有策略(包括 NAND-sw ap、ZRAM 和 ZRAM/NAND-swap)进行比较(§5)。

2 背景 一般情况下,当新分配的内存空间不足时,Linux 内核 会回收页面(按照匿名页面、缓冲区、dentry、inode、 进程的顺序)。在 Linux 中,内核交换守护进程 (KSW APD) [8, 71] 负责回收应用程序正在使用的内存区域( 即页面)。 KSWAPD 周期性唤醒,当使用的内存空间 量超过预定义的阈值时,它开始内存空间回收。尽管 K SWAPD 做出了努力,如果可用内存空间仍然不足,内 核不可避免地会运行 OOMK,扫描受害进程并杀死它们 以回收属于它们的整个内存空间。同时,由于移动设备 硬件资源有限,Android平台比Linux内核采用和利用了 更多的回收步骤;每个步骤按照 ZRAM、Swap、LMKD 和 OOMK 的顺序触发(见图 1)。在本节中,我们将讨 论内存管理方法的更多细节,将它们分类为交换和终止 方案。

2.1 不杀死进程 交换是一种虚拟内存机制,可通过压缩 RAM 和/或存储 设备扩展可用内存空间。在本节中,我们将详细介绍 R AM 级交换和存储级交换及其优缺点。

RAM 类交换:Linux 有 ZSwap 和 ZRAM,它们将最近 未使用的页面迁移到专用 RAM 区域 [2,5,11,34,41,50,66] 。 ZSwap 和 ZRAM 的相同之处在于,它们都会压缩受 害者页面并将其存储在 DRAM 的一部分(即交换区域 )中,以减少交换的 I/O 开销,而 ZSwap 也支持交换到 存储设备上。

早期,由于基于 NAND 的移动存储介质(例如 eMM C 和 SD 卡)的硬件限制(即有限的寿命和容量),移 动平台采用 ZRAM; ZRAM 仅在 DRAM 上使用交换区 域,而在底层存储设备中不使用交换区域。在Android平 台中,ActivityManager[19]保存了一个列表

[Source page 3]

SWAM:重新审视 Swap 和 OOMK 以提高移动 设备上的应用程序响应能力 ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain

**图 2:移动设备上 DRAM (1 GB) 价格、DRAM 大小以及 DR AM 交换空间量的趋势**

![图 2](articles/a74/images/a74-006.png)

不太可能运行但比其他线程消耗更多内存空间的线程, 以便 ZRAM 可以更有效地选择受害者页面。当物理内存 空间不足时,ZRAM会将ActivityManager识别出的线程 的牺牲页面压缩传输到内存中的交换区中。此外,如果 ZRAM 无法按时获得所需的可用空间,Android 应用程 序框架(例如 onTrimMemory [18])会通知不断消耗越 来越多内存空间的应用程序,以减少其内存使用量。最 新的 ZRAM(Linux 4.14 或更高版本)支持存储级交换 ,以将存储设备用作后备存储,如 ZSwap [11, 34]。

存储级交换:各种类型的系统都使用存储级交换,因为 存储介质的成本通常低于 DRAM [41,45,71]。由于存储 设备中的交换空间可以模拟为内存空间,因此这种方法 在某些进程临时请求大量内存空间的系统中特别有用[12 ]。经过存储技术的一系列创新,NAND闪存正在成为更 加经济实惠、性能更高的存储介质。例如,嵌入式通用 闪存存储 (eUFS) 3.1 (2020) 的读取吞吐量为 2,100 MB/s ,写入吞吐量为 1,200 MB/s,分别比嵌入式多媒体卡 (e MMC) 5.0 (2015) 快 8 倍和 12 倍[1, 61]。随着存储设备 性能的提高,移动平台自 2016 年起开始采用存储级交 换 [6, 35, 56–59, 67]。请注意,在超额配置和磨损均衡 技术的帮助下,NAND 闪存存储设备稳健性的提高也使 得存储级交换也能够在移动设备中采用。

2.2 杀死进程 在移动平台上,Linux 内核可以通过杀死低优先级进程 来保护内存空间。在本节中,我们将详细介绍用户模式 LMKD 和内核模式 OOMK。 当可用内存空间小于预定义阈值时,LMKD 根据应用 程序的 OOM 分数 [13, 25] 杀死用户进程(见图 1)。当 LMKD 无法确保足够的内存空间时,Linux 内核会触发 OOMK。 OOMK 依次终止运行

(a) 交换 (b) 内存 (c) SO-符号 (d) XML-UI 图 3:传统交换和 终止操作对 4 个源(例如交换、内存、SO 和 XML)造成的 3 种性能影响(即响应时间、内存使用、初始化延迟)

基于以下启发式的过程 [10, 46]。 (1) 通过计算分配给每 个候选进程的内存空间量来识别具有大量页面的候选进 程。 (2)然后,它从候选进程中排除以下进程:以批 处理方式长时间运行的进程、fork几个子进程的进程、 具有root权限的进程、访问硬件资源的进程以及Init/Syst emd(PID 1)。 (3)最后,它从剩余的候选进程中一一 杀死优先级最低的进程,直到获得足够的内存空间。

请注意,移动设备中的大多数应用程序都采用服务器-客户端模型,每个应用程序都以客户端模式运行,向远 程服务器发送和接收数据以提供其服务[43]。因此,由 L MKD 或 OOMK 引起的终止操作可能会对用户体验产生 可容忍的影响,因为每个应用程序都可以稍后通过连接 到其服务器来恢复其状态。

3 观察 图2说明了移动设备中内存技术在价格和容量方面的趋 势;随着时间的推移,价格暴跌,而容量却呈爆炸式增 长[1,6,57,58]。不幸的是,当今的移动设备尽管拥有丰 富的 DRAM 容量,但仍然需要上述的内存回收操作。 其背后的原因是移动环境中的应用程序开发范式已经从 小内存消耗转向大内存消耗;现代应用程序需要越来越 多的存储空间。此外,用户通常会执行应用程序(例如 视频/音频播放器、互联网和社交媒体)并使用它们,直 到重新启动或电池耗尽为止。因此,即使有大量的 DRA M 空间,内存短缺问题仍然存在。在交换和终止方案的 基础上,移动平台的内存管理策略已被广泛研究。但不 幸的是,他们几乎没有关注资源调度可能对移动系统产 生负面影响的副作用。

本节我们介绍三种主要的性能影响并进行相关说明

[Source page 4]

ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain Geunsik Lim1, Donghyun Kang2, MyungJoo Ham3, and Young Ik Eom4

影响。为了深入研究传统交换和终止操作的行为,我们 在使用 dumpstate、dumpsys 和 adb 命令收集原始数据的 同时进行了各种评估。首先,我们对四款流行的商用移 动设备(例如三星 Galaxy S9+、S10、S20 和 S21 [62]) 在制造商的初始状态进行了评估,以了解内存短缺问题 造成的开销。图 3 显示了在四种商用移动设备上测得的 平均性能影响。当启动步骤中可用内存空间不足时,我 们测量了应用程序的响应时间(图3(a))和应用程序 的总内存使用量(图3(b))。接下来,我们通过运行 [26] 中排名靠前的代表性应用程序来测量 SO 符号查找 (图 3(c))和 XML 处理(图 3(d))产生的延迟。我们 首先针对15个排名靠前的代表性应用程序[26]来保证评 估的可靠性,因为根据SO的设计结构和XML-UI的操作 模式,评估结果可能会有所不同。据我们所知,GOT 输 入和符号查找的成本很大程度上取决于 SO 文件的设计 结构。因此,对于SO符号查找实验(图3(c)),我们 另外选择了45个应用程序[26]来研究更广泛的应用程序 。总之,我们的目标是大约 60 个应用程序,因为根据 S O 文件的设计结构,GOT 条目和符号查找的创建成本是 不同的,图 3(c) 显示了我们的平均测试结果。最后,我 们基于 15 个密集使用 UI 界面的代表性应用程序研究了 XML-UI 操作模式(图 3(d))。

3.1 响应时间延迟 为了快速响应,移动设备的用户通常倾向于将启动的应 用程序保留在内存中,直到重新启动或电池耗尽,即使 这些应用程序不经常使用。这一趋势表明,随着活动应 用程序数量随着时间的推移而增加,内存空间可能会逐 渐耗尽。如果内存空间不足以让新的应用程序开始执行 ,平台会触发交换操作,智能处理内存不足问题。在这 种情况下,交换操作会对正在运行的应用程序的响应时 间产生负面影响。有趣的是,在启动步骤之后可能会立 即发生相同的现象,因为平台会在后台同时启动许多应 用程序。为了验证我们的直觉,我们使用 dumpsys 和 ad b 命令研究了交换操作对响应时间的影响[18]。

图3(a)展示了第一次换出操作后运行的应用程序的响 应时间如何波动的评估结果;响应时间是在完成引导序 列并启动后测量的

**图4:SO文件的符号查找过程 应用程序。如图3(a)所示,当应用程序遇到第一次换 出操作时,响应时间平均增加1.9倍。同时,如果由于应 用程序的内存消耗较高而导致交换区已满,则响应时间 会增加3.1倍;此外,它最终可能会触发 OOMK 操作以 确保可用的内存空间。**

![图 4](articles/a74/images/a74-007.png)

观察1:交换对响应时间的影响不可忽视,有效的交 换机制在现代移动设备中更为重要。

3.2 内存空间消耗 众所周知,Android平台允许运行一组后台应用程序来处 理自己的功能(例如通知、网络通信、I/O操作、位置信 息传输和数据收集)[14,27,28,37,43,70]。此类后台应用 程序可能会对运行的前台应用程序的响应时间造成负面 影响,因为它们在启动后占用大量内存空间[16],并可 能导致频繁的内存回收。为了证实我们的直觉,我们使 用 dumpstate 命令测量了后台应用程序将消耗多少内存 空间。

图 3(b) 显示了移动设备上运行的后台应用程序的内存 使用量。如图所示,后台应用程序在不与用户进行任何 交互的情况下运行,分配了大约 31% 的总内存空间(总 共 8 GB 中的 2.46 GB)。然而,这种内存空间消耗会导 致两个问题,因为它会频繁触发内存回收操作。首先, 当用户在前台运行应用程序时,内存回收引起的延迟可 能会加剧启动时间和响应时间。请注意,随着时间的推 移,此类干扰变得越来越频繁,用户可能会觉得他们的 应用程序无法正常工作。其次,如果通过 OOMK 回收后 台应用程序占用的内存空间以确保可用内存空间,则可 能会因后台功能的缺失而对平台服务产生严重影响。因 此,在不终止后台应用程序的情况下确保内存空间非常 重要。

观察 2:需要高效的内存空间管理,不仅要支持良好 的用户体验,还要跟上平台服务的步伐。

[Source page 5]

SWAM: Revisiting Swap and OOMK for Improving Application Responsiveness on Mobile Devices ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain

3.3 SO符号查找成本 在Android中,原生SO(共享对象,.so)文件[21]通过 在应用程序之间共享SO文件的内存空间来帮助节省内 存资源。在本节中,我们首先描述如何处理 SO 文件, 以了解共享 SO 符号所产生的成本。

图 4 显示了应用程序如何在内存空间中查找 SO 文件 的符号。应用程序通常不会在自己的.text区域中包含SO 文件的符号,以便这些符号的内存空间可以在应用程序 之间共享;因此,应用程序必须使用符号表来保存运行 时符号的所有内存地址。如图 4 所示,为了节省内存空 间,该平台采用惰性绑定策略 [47],延迟过程链接表 (P LT) 或全局偏移表 (GOT) 中条目的创建,直到访问符号 表中的 SO 符号之一。当一个符号被最初访问时,链接 器和加载器[47]开始扫描所有符号,以便在PLT和GOT 中创建条目。为了确认 SO 文件查找过程所消耗的时间 ,我们测量了初始访问期间每个步骤的延迟,发现符号 查找 ( 3 、 4 ) 和 GOT 条目生成 ( 5 ) 分别占用了总 SO 符 号查找时间的 65% 和 35%(见图 3(c))。

现在,让我们观察一下有多少 SO 文件实际上在应用 程序之间共享。为了我们的观察,我们调查了[26]中提 到的 60 个排名靠前的移动应用程序中使用的 SO 文件。 令人惊讶的是,我们发现,在 60 个应用程序中,只有 5 个应用程序(8%)正在共享一些 SO 文件。换句话说, 大多数应用程序 (92%) 从不与其他应用程序共享其 SO 符号文件,尽管它们在访问未加载到内存空间或交换到 交换空间的 SO 页面时会产生 SO 查找成本。在我们的 实验中,这些非共享 SO 页占据了总内存空间的 36%。

观察 3:考虑到 SO 符号查找成本不可忽略,而大多 数应用程序不共享 SO 文件,因此首先选择哪种类型的 SO 文件作为换出或内存回收的受害者非常重要。

3.4 XML处理成本 Android 应用程序通常包括 Java 字节码和资源文件(例 如,drawable、raw、XML、字体等)。 Android资产打 包工具(AAPT)[20]将资源文件捆绑到资源包中。此时 ,AAPT 执行 XML 文件中描述的转换过程(例如,动 画矢量绘图文件和 XML 布局属性)。当应用程序框架 从 XML 文件 [24] 创建视图层次结构以加载相应的应用 程序时,它会即时使用已编译的 XML 文件。因此,涉 及具有深层且多样化子集的视图层次结构的复杂 XML 文件会显着恶化应用程序负载

**图 5:在具有 NAND 交换的系统中启动应用程序的 SO 符号 查找和 XML 处理成本**

![图 5](articles/a74/images/a74-008.png)

时间。我们通过测量 [26] 中 15 个排名最高的应用程序 在启动时的 XML-UI 转换延迟来观察 XML 处理成本。 图 3(d) 展示了我们的评估结果。令人惊讶的是,应用程 序框架平均消耗大约 12% 的 XML-UI 转换时间来从编 译的 XML 文件解释启动应用程序的 UI 布局。同时,O penGL ES在绘制GUI界面时,平均花费88%的时间将X ML数据写入GPU内存。

观察 4:在现代移动设备中,XML 处理成本不再可以忽 略不计,因为现在移动应用程序的 XML 文件往往变得 更加复杂。 3.5 SO-Symbol 查找和 XML 处理对应用程序启 动时间的影响 为了清楚地了解观察 3(§3.3) 和 4(§3.4)中提到的成本,我们测量了应用 程序的启动时间,其中包括 SO-Symbol 查找和 XML-UI 转换时间。如图 5 所示,每个应用程 序的延迟各不相同,因为每个应用程序的组成 不同;随着应用程序中符号或 XML 标记数量 的增加,启动应用程序需要更多时间。例如, Cookie Run 需要很长时间进行 SO-Symbol Loo kup(包括符号搜索和 PLT/GOT 条目创建), 因为它需要链接大量 SO 文件(即 SO 页面中 的符号)来启动游戏。但是,Twitter 在应用程 序中显示的时间最短,因为它仅使用两个动态 SO 文件。有趣的是,XML-UI 转换的结果与 上面的结果略有不同。 TikTok 和 WhatsApp 的 SO-Symbol 查找时间很短,但转换时间却很长 。我们还探讨了 SO 文件和 XML-UI 处理如何 影响应用程序响应/启动时间。这两种成本是影 响应用程序响应时间的唯一因素。另一方面, 在应用程序启动时间的情况下,还有其他因素 (例如进程初始化、用户环境设置、用户布局 初始化和更新检查)可以探索,但我们在分析 评估结果时确认它们可以忽略不计。

这些观察和实验结果激励我们探索 SWAM 的设计。

[Source page 6]

ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain Geunsik Lim1, Donghyun Kang2, MyungJoo Ham3, and Young Ik Eom4

**图6:SWAM系统概览 4 移动感知 SWAM 为了减轻开销,同时保留现有方案(ZRAM、Swap、L MKD 和 OOMK)的优势,我们为现代移动设备提出了 一种新的内存监控和管理方案 SWAM。 SWAM的设计 目标是(1)通过协调ZRAM和Swap机制的行为来减少 应用程序的启动时间和响应时间,(2)根据进程属性 和访问模式有效回收应用程序占用的内存空间,以及( 3)尽可能推迟杀死应用程序,同时借助启动时间估计 对其进行优化。为了在进一步介绍之前介绍一下 SWAM 的概念,图 6 显示了 SWAM 的架构概述,它由 Adaptiv e Swap、OOM Cleaner 和 EOOM Killer 组成。如图所示 ,自适应交换同时处理 zram-out/swap-out 过程,以实现 效率和更好的性能,不仅基于 SO 页面,还基于普通页 面的特征(见蓝线)。 OOM Cleaner 可以确保足够的可 用空间用于交换操作,而无需终止应用程序(请参见绿 线)。最后,EOOM Killer 会根据启动成本管理器的提 示识别可以快速重新启动的受害应用程序,并在最坏的 情况下将其杀死(参见红线)。**

![图 6](articles/a74/images/a74-009.png)

4.1 自适应交换 正如§3.3中提到的,大多数移动应用程序很少与其他应 用程序共享它们的SO页面,并且现有的交换机制[12]没 有考虑这样的内部特征。然而,跨应用程序共享的 SO 页面上的信息可以为确定内存中的受害者页面的交换机 制提供优化机会。 SWAM 利用这样的机会并优先考虑 非共享 SO 页面进行换出。

动态交换分配器:与传统交换机制不同,自适应交换可 以动态调整存储级交换空间的容量,以便让应用程序的 数据尽可能长时间地保留在交换空间中。此外,它还可 以推迟传统的OOMK操作,

它终止内存回收申请,因为只有当交换空间量最终不足 时才会触发;通过自适应交换,我们可以适当地、动态 地调整交换空间的大小。自适应交换使文件系统能够按 需分配交换空间。如果应用程序需要比可用内存空间更 多的内存空间,自适应交换会扫描内存中现有的 SO 页 ,并将 SO 页中的数据移动到普通文件系统中新创建的 文件中(我们称之为 swam 文件)。之后,自适应交换 使用普通文件操作(例如 read()、write() 和 unlink())来 处理文件中容纳的交换空间。

此外,自适应交换使用严格的优先级策略来仔细选择 受害者 SO 页面进行换出。根据SO页面的访问或引用历 史,每个SO页面的优先级可以分为以下四类,这将用于 确定将来不太可能被重用的受害者SO页面; (1)最近 (在预定义的时间间隔内)未被访问的SO页面,(2) 引用计数小于预定义阈值的SO页面,其中引用计数表示 共享SO页面的进程数量,(3)已被换出但现在通过换 入操作加载到内存中的SO页面,以及(4)最后,在剩 余的SO页面中,使用较大内存空间的SO页面。同时, 如果换出后发生页面错误,Adaptive Swap会对相应的sw am文件发出换入操作,并在一系列换入操作导致文件变 空时触发unlink()操作。最后,如果将内存中的所有 SO 页交换到 swam 文件后仍无法获得足够的内存空间,则 Adaptive Swap 会开始扫描正常页面(例如堆、堆栈和 共享内存),即使它们具有较高的访问频率,并以与上 述相同的方式将其交换出。

联合ZRAM和交换机制:在某些情况下,自适应交换中 的操作可能成为性能瓶颈,因为它们使用文件系统和底 层存储设备之间的存储接口。为了解决这个问题,Adap tive Swap 提供了两种独立的交换路径:(1)(传统) 慢速路径,使用基于 Swap 机制的存储设备作为 SWAM 区域;(2)(加速)快速路径,使用具有 ZRAM 机制 的内存作为 ZRAM 区域。慢速路径是在动态交换分配器 上设计的,其中底层存储设备中交换空间的容量可以动 态调整。同时,由于即使是最快的存储设备(例如,eU FS和eMMC)也比DRAM内存慢,因此通过遵循ZRAM 的设计原则来实现快速路径以保证短延迟。

当可用内存空间不足时,Adaptive Swap通过以下方式 确定内存回收的交换路径:

[Source page 7]

SWAM: Revisiting Swap and OOMK for Improving Application Responsiveness on Mobile Devices ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain

检查受害者页面上的信息。首先,如果某个 SO 页面被 选为要换出的受害者,自适应交换会计算有多少应用程 序共享该 SO 页面,然后在没有共享的情况下(例如应 用程序的 SO 页面)通过慢速路径触发换出操作。否则 ,它会打开快速路径以将受害者 SO 页面(例如,平台 的 SO 页面)换出(即 zram-out)到内存中。其次,如 果选择正常页面之一作为受害者,则它会识别拥有该页 面的应用程序是否对响应时间要求严格。如果制造商提 前将应用程序标记为时间关键型,则受害者页面将通过 快速路径换出到内存中。否则,页面将通过慢速路径换 出。请注意,自适应交换首先选择 SO 页面作为要换出 的受害者,直到处理内存中的整个 SO 页面,因此,普 通页面很少被换出。这种优先级分配背后的原因是自适 应交换是基于§3.3中提到的观察而设计的。

启用快速换出:在传统换出机制中,增加或减少 unmap( ) 操作的单元大小并未被视为积极或消极因素;现有的 交换机制都使用固定粒度的单位大小。不幸的是,较小 的单元大小可能会对换出时间产生不利影响,因为它增 加了由于高优先级操作的干扰而延迟内存回收的可能性[ 54]。特别是,在回收大量内存空间时可能存在不可忽略 的延迟。为了适应更具适应性的换出,我们提出了一种 新的取消映射策略,该策略通过动态修改 unmap() 操作 的单元大小来实现快速内存回收。为了进一步了解

算法 1:内存取消映射以加速换出

## 1 unmap( ): begin 2 mem_unmap_unit = /proc/vm/dyn_unmap_sz; 1

## 3 Try mutex lock;

## 4 while memory region is not unmapped do

## 5 Task is uninterruptible (wait for completion);

## 6 Unmap (mem_unmap_unit); 2

## 7 Task is interruptible;

## 8 if a higher priority task exists 3 then

## 9 Get CPU resources;

## 10 Run a scheduler (a higher priority task); 4

## 11 end

## 12 end

## 13 Do mutex unlock;

## 14 end

对于我们的策略,我们在算法 1 中给出了它的伪代码。 我们采用 /proc 接口来快速传输和即时修改 unmap 机制 的单元大小(即 mem_unmap_unit)( 1 )。单元大小 被传递给 unmap() 操作以重置未换出的虚拟页 ( 2 ) 的映 射信息。接下来我们检查是否存在更高优先级的进程(

3),如果有,则检查其中一个进程

现有的较高优先级进程将立即得到服务(4)。由于 unm ap() 的粒度可以在运行时调整,因此可以通过最小化检 查操作( 3 )的数量来提高换出操作的响应时间。例如 ,假设换出进程尝试释放大约 100 MB 的内存空间。使 用固定粒度 unmap() 的传统方法在固定粒度为 32 KB 的 情况下,应执行最多 3,200 次验证较高优先级进程 ( 3 ) 是否存在的操作。另一方面,通过提前将取消映射粒度 设置为 4 MB,我们的策略仅触发操作 (3) 最多 25 次。 当然,随着粒度的增加,unmap() 操作可能需要更多时 间才能完成。不过,我们认为这种延迟对高优先级进程 的调度影响不大,因为它们可以调度到其他CPU核心上 。

4.2 OOM 清理器 SWAM 应该管理内存和存储设备中的交换空间以协助自 适应交换。为了精细地管理交换空间,我们设计了 OO M Cleaner,它由共享对象(SO)擦除器和空闲交换出 页(ISOP)擦除器组成。 SO Eraser 和 ISOP Eraser 具有 回收交换空间的相同目标,但它们有不同的目标和策略 。首先,SO Eraser 以内存上的 SO 页为目标,因此其回 收操作会尽可能延迟,以允许应用程序快速访问 SO 符 号。同时,ISOP Eraser 旨在回收 swam 文件,以最大程 度地减少在交换空间中创建可用空间的过程中涉及的延 迟,并提前确保存储设备中的可用空间。因此,ISOP Er aser 会定期运行以删除存储设备中容纳的 swam 文件。 请注意,OOM Cleaner 与现有的查杀机制是正交的,因 为它通过利用我们观察到的页面(例如非共享 SO 页面 )的特征来仅回收与 SO 页面相关的交换空间(即交换 清理),而不是立即释放应用程序的所有内存空间。 O OM Cleaner按照访问计数和共享计数的顺序选择受害者 SO页面进行换出;访问次数是主要标准,共享次数是决 定性因素。如果选择诸如堆、堆栈和共享内存之类的匿 名页面而不是 SO 页面作为受害者页面,则用户响应时 间可能会受到负面影响,因为应用程序更频繁地访问这 些页面。

SO 擦除器:如果即使启用了自适应交换,可用内存空 间也不足,OOM Cleaner 就会开始扫描驻留在 ZRAM 空 间中的 SO 页面,并回收系统中应用程序共享最少的 SO 页面。请注意,交换清理(回收 SO 页占用的 ZRAM 空 间)非常简单

[Source page 8]

ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain Geunsik Lim1, Donghyun Kang2, MyungJoo Ham3, and Young Ik Eom4

并且比上述传统的换出方法更便宜,因为它不需要额外 的 I/O 操作。不幸的是,如果应用程序调用属于已回收 的 SO 页的符号之一,则会产生构建 PLT 和 GOT 条目 的开销,如第 3.3 节中所述,以便页错误处理程序可以 重新加载 SO 页。

ISOP Eraser:由于SWAM区域与ZRAM区域不同,可以 动态扩展,因此不需要使用“最少共享”策略删除SO页 面。相反,ISOP Eraser 会删除长时间未换入的 SO 页, 以最大限度地减少 SWAM 区域的空间浪费。为了避免 在 SWAM 区域中保留不可访问的 swam 文件,我们设 计了 ISOP Eraser,当存储设备的容量不足或文件长时间 不使用且预先设置阈值的换入操作时,它会删除存储设 备中(按 LRU 顺序)包含 SO 页(即交换清理)的 swa m 文件。为此,ISOP Eraser 以预定义的间隔定期运行, 当可用存储空间量低于预定义的阈值时,可以将间隔调 整为更短的间隔。

4.3 EOOM 杀手 内存空间压力不仅会对用户体验(例如启动时间和响应 时间)产生不利影响,还会对硬件资源(例如 CPU 周 期、存储设备和电源)的使用产生不利影响。在这种情 况下,消除一些正在运行的应用程序可能是通过立即回 收大量内存空间来减轻压力的最佳策略,即使这需要很 长的重建时间来分配内存空间并再次加载应用程序的相 关数据[23,25,40,68]。为了追求这一原则,EOOM Killer 继承了移动设备上传统 OOMK 的功能。与 OOMK 一样 ,尽管运行了 Adaptive Swap 和 OOM Cleaner,但当可 用内存空间不足时,EOOM Killer 最终还是会发挥作用 ;当然,OOM Cleaner 和 EOOM Killer 的操作可以重叠 。为了扩展 OOMK 中选择受害者的过程,EOOM Killer 利用 SO 符号查找和 XML-UI 转换的重新启动成本,该 成本通过用户和内核空间之间的通信通道(例如 /proc 接口)传递。由于重新启动成本根据应用程序的组成而 有很大差异,因此它是通过组合首次启动应用程序时获 得的 SO-Symbol Lookup Estimator 和 XML-UI Conversio n Estimator 的结果来确定的。

SO-符号查找估计器:根据我们在§3.3中的观察,流行的 应用程序大多包含SO文件[21],这会产生额外的SO符号 搜索开销以构造PLT和GOT。我们可以改进

根据开销选择受害者应用程序的过程;也就是说,我们 可以通过计算此类运行时开销的成本来确定哪个应用程 序需要更多时间来重新启动。例如,如果应用程序需要 相对较长的重新启动时间,EOOM Killer 会给予其尽可 能长时间驻留在内存中的积极机会。 SO 符号查找成本 可以通过以下等式估算:

Ts= Lookuptimeforasymbol

Tr= Timetorelocateamemoryaddressofasymbol

Tl= LoadingtimeofanSOfile

T= ( ∑︁

foreachsymbol (Ts+Tr)) +Tl

这里,T是总的符号查找延迟;随着查找符号数量的增 加,总符号查找花费更多时间。

XML-UI Conversion Estimator:EOOM Killer 尽最大努力 选择受害者,同时尽量减少对用户体验的影响。随着应 用程序的用户界面变得更加复杂,XML处理成本增加, EOOM Killer是减少XML-UI转换开销的补充方法之一; 我们在 §3.4 中的观察得出了这个结论。估算器监视加载 阶段的 XML 处理成本:(1) 更改 UI 布局所需的时间和 ( 2) 在屏幕上呈现内容所需的时间。该成本提供了有关哪 个应用程序会导致更多开销以及查找成本的提示。

5 评价 在本节中,我们使用流行的移动应用程序来评估 SWA M,以便回答以下研究问题:(RQ1)SWAM 中的每项 工作如何帮助处理可用内存空间以及(RQ2)SWAM 在 现代移动设备上的整体表现如何?

5.1 实验设置 在我们的实验中,我们以Android平台为目标,因为它是 广泛使用的移动平台之一,其内存短缺问题对用户体验 产生不利影响,因为设备是专用于用户的,设备中的前 台应用程序直接与用户通信。然而,SWAM 的三个主要 组件构建在 Linux 内核和原生 C/C++ SO 库之上,因此 它们完全兼容并轻松移植到其他 Linux 发行版。

硬件和软件:我们在Linux内核版本5.10和Android开源 项目(AOSP)12中实现了SWAM的原型[17, 30];总共 添加或修改了 7,250 行代码 [51]。我们还使用了经常使 用的现实世界应用程序(来自 Google Play [26] 的前 15 个应用程序,如表 1 所示)。交换和杀死方法的行为很 大程度上取决于

[Source page 9]

SWAM: Revisiting Swap and OOMK for Improving Application Responsiveness on Mobile Devices ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain

表 1:应用程序和自动用户交互 Category Foreground applications Auto user inputs Media Youtube, Netflix, Podcast Watch videos Messaging Facebook, Twitter, TikTok, Browse and read posts Skype, WhatsApp, Viber News BBC News, NewYork Times Browse and read articles Game CookieRun, AngryBird Play a stage Internet Chrome, Firefox Browse and read posts

* 后台应用程序:媒体(Pinterest、Jellyfin、Kodi、Spotify)、消息传 递(Instagram、Telegram、Discord、Snapchat)、笔记管理器(Evern ote、Notion、OneNote、Colornote)、旅行(Airbnb、Rentalcars、Sky scanner)、办公(Dropbox、TeraBox、OneDrive、GoogleDrive)、游 戏(Candy Crush Saga、Clash of Clans、Subway Surers)和新闻(Goo gle News、 Reddit、Flipboard)。

因此,为了研究 SWAM 对有限硬件资源可能产生的影 响,我们在最先进的高端移动设备(即 Google Pixel 6) 和模拟的低端移动设备上进行了评估。该高端设备配备 八核ARM CPU、8 GB内存和128 GB eUFS 3.1存储设备 。我们将 SWAM 与已启用原始 LMKD/OOMK 的两个基 线进行了比较; (1) ZRAM,具有 1 GB 内存用于交换空 间和用于压缩(解)压缩的 lz4 算法 [9],以及 (2) NAN D 交换,在底层存储设备上保留 3 GB 交换分区。对于 低端设备[60]的实验,我们使用相同的高端设备,但将 其CPU、内存和eUFS存储资源分别限制为四核、4 GB和 64 GB;在本例中,ZRAM 的基线配置调整为 512 MB, NAND 交换的交换分区调整为 2 GB。我们还修改了 Lin ux 内核的多核调度程序和内存布局中的约 20 行代码, 使 Google Pixel 6 设备能够作为系统资源有限的低端设 备运行。

方法:为了公平比较,我们选择了表1中提到的广泛使 用的移动应用程序,并按照以下四个步骤在低端和高端 移动设备上进行实验:(1)我们在设备上安装预先选 择的40个应用程序(15个实际应用程序和25个后台应用 程序)来开始每个实验。 (2)我们通过执行内存操作来设 置初始测试环境,消耗256MB,带来内存压力情况。 (3 ) 我们使用 adb 和 logcat 命令收集评估结果,同时使用 UI Automator 执行自动化测试,该 UI Automator 基于脚 本模拟用户的 UI 操作。我们每天执行 1.5 小时相同的自 动化测试(即步骤 3),连续 4 周没有重新启动过程。 ( 4)最后,我们重新启动设备以消除之前实验的任何影响 ,并重置用户配置设置,包括通知、后台数据限制和权 限限制。请注意,每当更改评估配置(即 NAND 交换、 ZRAM、ZRAM/NAND 交换和 SWAM)时,我们都会 重复评估步骤 2-4。

Figure 7: The average amount of free memory space 为了模仿移动用户进行真实评估,我们参考了SIMFO RM的高级用户文档[38]2;该文档涵盖了用户的应用程 序偏好和使用模式(例如,手机上安装的应用程序的平 均数量及其平均每日使用模式)。据我们所知,众所周 知,SIMFORM 对移动和消费电子领域的模式提供了良 好的指导。我们根据参考文献[39]第2节“每天约1小时4 3分钟”的描述,将测试时间设置为1.5小时;测试时间 设置保守,以明确确认 SWAM 的好处。根据参考文献[ 39]第1节中“一个普通人的手机上安装了40个应用程序 ”的描述,我们安装了15个前台应用程序和25个后台应 用程序,这些应用程序在Google Play商店的流行应用程 序类别中排名较高[26]。此时,我们在移动设备上进行 了1.5小时的自动化测试,然后每天将设备置于空闲状态 。即使在空闲状态,应用程序也会消耗内存空间,因为 它们会定期在后台运行,如第 3.2 节(内存空间消耗) 中所述。因此,随着时间的推移,一些应用程序可能必 须被终止以回收内存。

5.2 各组件的贡献 首先,为了了解 SWAM 每个组件的影响,我们进行了 简单的实验,可以找出每个组件在低端移动设备上的有 效性。自适应交换:首先,我们确认仅启用自适应交换 可以确保多少可用内存空间。图 7 跟踪了四种交换机制 的可用内存空间量:NAND 交换、ZRAM、ZRAM/NA MD 交换和自适应交换。有趣的是,我们可以看到,ZR AM ( a ) 在第 3rd 天、NAND 交换 ( b ) 在第 7th 天以及 Z RAM/NAND-swap ( c ) 在第 9th 天平均可用内存空间显 着减少。这些趋势意味着应用程序会快速消耗可用内存 空间,并且可能会对移动设备的性能产生负面影响。另 一方面,自适应交换保证稳定的可用内存空间,平均至 少 600 MB。这种不同的结果来自于这样一个事实:自 适应交换通过动态调整底层存储设备中的交换空间来优 雅地利用慢速路径的好处。

2Unfortunately, normal users cannot view this document. So, we cite the publicly accessible document [39].

[Source page 10]

ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain Geunsik Lim1, Donghyun Kang2, MyungJoo Ham3, and Young Ik Eom4

**图8:OOM Cleaner回收的SO页面数量**

![图 8](articles/a74/images/a74-011.png)

因此,我们还测量了存储利用率,以验证动态创建和删 除了多少 swam 文件来支持自适应交换中的慢速路径。 结果发现,在64GB存储设备上,交换空间的峰值使用 量最多达到6.2GB。

OOM Cleaner:由于OOM Cleaner是保护SWAM交换空 间的辅助组件,因此可以通过传统的交换机制来启用它 。为了清楚地了解 OOM Cleaner 的有效性,我们将 OO M Cleaner 与四种交换机制中的每一种一起应用。图 8 显示了 OOM Cleaner 回收的 SO 页总量。为了评估NAN D-swap,我们修改了ISOP Eraser,以便以SO page而不 是swam文件的粒度定期回收交换空间; NAND 交换以 页为单位处理换入/换出。正如预期的那样,与其他机制 相比,ZRAM 回收 SO 页的效率较低,因为它在存储设 备中没有交换空间。换句话说,ZRAM只能回收SO Eras er按需分配在内存中的SO页,因此与其他方案相比,其 回收的机会较小。同时,ZRAM/NAND-swap 表现出比 ZRAM 或 NAND-swap 更好的适应性,因为 SO Eraser 和 ISOP Eraser 分别独立回收内存和存储设备上的交换 空间。在这种情况下,当NAND-swap的固定交换空间量 不足时,SO页可以被ISOP Eraser回收。与传统交换方案 相比,带有自适应交换的 OOM Cleaner 实现了最高效率 ;这是因为 ISOP Eraser 比 NAND 交换有更多机会保护 交换空间,因为 swam 文件可以通过自适应交换动态创 建。请注意,swam 文件是由 Adaptive Swap 创建的,并 由 ISOP Eraser 的后台操作删除。

EOOM Killer:现在,让我们将 EOOM Killer 添加到四 种交换机制中,看看应用程序可以继续运行多长时间而 不被终止。图 9 绘制了每个应用程序被 LMKD/OOMK 和 EOOM Killer 强制终止的次数。在此图中,每个条形 上的数字表示每个应用程序在运行实验期间被终止并重 新启动的次数。正如预期的那样,EOOM Killer 对每种 交换机制的所有应用程序的终止次数都有贡献。例如, Cookie Run 的终止数量在 NAND-swap 中从 18 个减少到 11 个,在 NAND-swap 中从 23 个减少到 16 个。

**图 9:LMKD/OOMK(上图)和 EOOM Killer(下图)的击杀 数**

![图 9](articles/a74/images/a74-012.png)

ZRAM,ZRAM/NAND 交换中从 13 个增至 8 个,自适 应交换中从 4 个增至 3 个。 如图 9 所示,与 OOMK 相比,EOOM Killer 杀死的前 台应用程序更少。然而,这并不意味着另一个进程被强 行杀死。如果EOOM Killer在内存极度短缺的情况下不 得不杀死一个应用程序来回收内存,它只是更喜欢杀死 启动时间短的应用程序;在我们的实验中,被杀死的应 用程序主要是后台应用程序。这是因为,与前台应用程 序不同,后台应用程序不需要 GUI 操作和用户配置设置 来进行用户交互。

同时,与其他交换机制相比,Adaptive Swap 很少触 发 LMKD/OOMK 或 EOOM Killer,因为它稳定地保证 了应用程序的可用内存空间,如图 7 所示。此外,EOO M Killer 与 Adaptive Swap 结合使用时,记录了所有应用 程序的最低终止次数。例如,考虑到受害者选择时昂贵 的重新启动时间,它仅杀死 Cookie Run 3 次。我们相信 这些积极影响可以带来更高水平的用户体验。

5.3 综合评价 本节描述集成测试的实验结果。 SWAM 与三种代表性 解决方案进行了比较:NAND-swap、ZRAM 和 ZRAM/ NAND-swap。 为了清楚地衡量每个组件的有效性,我们在每个组件 触发点的代码中注入了 logcat 命令,该命令会打印出系 统的日志消息,包括内存跟踪,并使用 Android 调试桥 (ADB)将移动设备与终端机连接起来。然后,我们进 行评估测试,同时通过 ADB 即时收集每个组件单独生 成的原始数据。换句话说,§5.3.1(被杀死的应用程序 数量)和§5.3.2(应用程序启动时间和响应时间)中提 到的评估结果是基于从最终集成测试中收集的原始数据 。此外,我们还进行了额外的实验

[Source page 11]

SWAM: Revisiting Swap and OOMK for Improving Application Responsiveness on Mobile Devices ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain

**图10:低端(上图)和高端(下图)移动设备上累积的OOM K数量**

![图 10](articles/a74/images/a74-002.png)

我们分别开启每个组件来独立收集消息,不受其他组件 的干扰。

5.3.1 被强制杀掉的应用数量 我们对 LMKD/OOMK 操作的执行次数进行了实验,看 看 SWAM 对强制终止正在运行的应用程序的频率有多 大的提高,而不管用户的意图。图 10 显示了我们在低 端和高端设备上使用交互场景的实验结果。在此场景中 ,通过启动表1中列出的应用程序并模拟持续1.5小时的 密集用户输入来进行自动用户输入测试;某些进程可能 会由于内存压力而终止,无论它们在测试期间的行为如 何。我们第二天重新启动了被杀死的应用程序,以清楚 地了解每天有多少进程被频繁杀死。当然,由于后台服 务和幸存的应用程序会在剩余的 22.5 小时内消耗内存空 间,因此可能会对可用内存空间产生负面影响。

在此图中,ZRAM 崩溃,在低端设备 ( A ) 上 12th 天后 和在高端设备 ( B ) 上 19th 天后失去其优势。其背后的原 因是内存上的交换空间已满,因此 LMKD/OOMK 会运 行以积极确保足够的内存空间。同时采用 ZRAM 和 NA ND 交换机制的 ZRAM/NAND 交换显示出类似于 SWA M 的稳定模式,但随着时间的推移,它逐渐增加了被 L MKD/OOMK 杀死的应用程序数量。同时,SWAM 显示 了一种理想的模式,在低端和高端设备中,回收内存空 间的终止操作分别要到 9th 天 ( C ) 和 13th 天 ( D ) 才会出 现。在 SWAM 中,4 周内只有 2 个应用程序(在高端设 备上)和 6 个应用程序(在低端设备上)被 EOOM Kill er 杀死。为了更好地理解贡献,我们对 SWAM 每个组 件的效果进行了与单元测试中相同的分析。我们发现 S WAM 的改进来自 Adaptive Swap (61%)、OOM Cleaner ( 36%、SO

**图 11:低端(上图)和高端(下图)移动设备上应用程序的 启动时间**

![图 11](articles/a74/images/a74-003.png)

Eraser 27% + ISOP Eraser 9%) 和 EOOM Killer (3%),这 是通过分析每个 SWAM 组件对内存空间安全的贡献而 获得的。 5.3.2 应用性能 SWAM 的最终目标是确保用户和移动设备之间的快速交 互。为了显示 SWAM 对延迟的贡献,我们评估了应用 程序启动时间和响应时间,这些时间是根据用户与每个 应用程序的交互来测量的。

应用程序启动时间:我们观察了 SWAM 在高端和低端 设备上减少了多少应用程序的启动时间。一般来说,启 动过程由数据加载、缓存、初始化等一系列步骤组成; 我们已经在第 3.5 节中研究了一些初始化成本(即 SO 符号查找和 XML-UI 转换)。图 11 显示了启动每个应 用程序所花费的总时间。传统方法根据内存容量(即高 端和低端)显示不同的结果。然而,SWAM 在两种设备 上生成相似的结果,因为它通过提前释放多余的空间来 有效地确保足够的可用内存空间来启动应用程序。换句 话说,SWAM 可以减少启动应用程序时的换入/换出操 作次数。如图 11 所示,与两个基准和 ZRAM/NAND 交 换相比,SWAM 将启动时间缩短了 38%(在低端设备 上)和 36%(在高端设备上)。这种增强是 SWAM 三 个组件有效协调的结果,特别是通过两个重要因素来实 现。一是OOM Cleaner通过提前释放不太可能被使用或 共享的空间来确保足够的可用内存空间来启动应用程序 。这一优势有助于加快启动时需要大量内存的应用程序 的启动时间,并减少一系列启动过程中所需的交换操作 数量。例如,在 Netflix 上,需要大约 604 MB 内存才能 启动,与低端设备上的 ZRAM/NAND 交换相比,SWA M 将其启动时间缩短了 29%。另一个是,

[Source page 12]

ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain Geunsik Lim1, Donghyun Kang2, MyungJoo Ham3, and Young Ik Eom4

**图 12:低端(上图)和高端(下图)移动设备上应用程序的 平均响应时间**

![图 12](articles/a74/images/a74-004.png)

由于 SWAM 允许快速换出,因此启动过程很少会在回 收大量内存空间的交换操作过程中中断。最后,我们还 获得了每个 SWAM 组件对应用程序启动时间的贡献: Adaptive Swap (53%)、OOM Cleaner (39%、SO Eraser 3 4% + ISOP Eraser 5%) 和 EOOM Killer (8%)。

应用程序响应时间:响应时间可能直接取决于应用程序 是否被杀死,因为它可能涉及上述启动时间。图 12 显 示了使用上述交互场景时 15 个流行应用程序的平均响 应时间。图中,SWAM 在所有应用中都有值得注意的响 应时间;它是最有效的方法,因为与两个基准和 ZRAM/ NAND 交换相比,它使应用程序响应时间减少了 44%( 在低端设备上)和 41%(在高端设备上)。这个令人吃 惊的结果是可以实现的,因为流行的应用程序很少被选 择用于与实际交互场景的空间回收。因此,应用程序几 乎在任何时候都可以立即对用户做出反应。因此,SWA M 在某些应用程序中的性能超过 NAND-swap 两倍,包 括 YouTube、Skype、TikTok、WhatsApp、Viber、Cook ie Run 和 Angry Bird。为了详细了解改进情况,我们还 跟踪了 SWAM 各个组件对响应时间的贡献,发现它来 自 Adaptive Swap (43%)、OOM Cleaner (51%、SO Eraser 38% + ISOP Eraser 13%) 和 EOOM Killer (6%)。

最后,为了确认开销,我们通过与现有系统进行详细比 较来分析 SWAM 的额外行为。然后,我们发现 SWAM 显示出非常小的开销,这些开销来自于 Adaptive Swap 中存储类交换的额外 I/O 操作(慢 1%)、OOM Cleaner 中删除 SO 页的额外操作(慢 3%),以及估计 SO-Sym bol 查找和 XML-UI 处理执行时间的辅助成本(慢 2%) 。

**图 13:ZRAM(上图)和 NAND 交换(下图)上使用的交换 空间。橙色数字显示 SO Eraser 和 ISOP Eraser 缩小了多少交换 空间。**

![图 13](articles/a74/images/a74-005.png)

但是,我们认为这是可以忽略不计的,并且 SWAM 的 性能优势(应用程序响应时间加快 41%)掩盖了开销。

6 讨论 SWAM 通过增加或减少可用交换空间量来动态调整文件 系统中的交换空间。不幸的是,SWAM 有一个内在的限 制,阻止用户使用 swam 文件消耗的存储空间。当 swa m 文件占用的空间量增加时,此问题可能会导致用户和 SWAM 之间出现新的空间竞争。例如,由于存储设备的 峰值利用率,文件系统可能不允许动态交换分配器添加 新的 swam 文件。但是,SWAM 试图通过编排其三个组 件的功能,在实际场景中提供适量的可用存储空间。图 13 描绘了 SO Eraser 和 ISOP Eraser 回收的交换空间量; 当使用的交换空间量超过 ZRAM 容量或在一定时间内 未使用 swam 文件时,它们会回收交换空间。考虑到移 动设备的硬件特性,可以调整两种配置(即ZRAM容量 和时间段),并且它们可以由制造商定义。我们简单的 实验结果表明 SWAM 可以安全地节省内存和存储消耗 ; SO Eraser 和 ISOP Eraser 分别将交换空间大小减少了 0.48 GB 和 1.63 GB。理论上,SWAM 可能会消耗大量 存储空间来确保内存上的可用空间。然而,如图 13 所 示,我们认为这在现实情况中不太可能发生,因为 SW AM 通过提前使用 ISOP Eraser 释放存储空间来系统地降 低上述问题的可能性。

大多数移动应用程序通过使用共享内存空间的 SO 页 来节省内存空间。因此,如果应用程序的设计没有 SO 页,则可能会严重浪费内存资源。然而,即使在应用程 序不使用 SO 页面的情况下,我们也相信 SWAM 的某 些组件(即动态交换分配器、快速交换器)

[Source page 13]

SWAM: Revisiting Swap and OOMK for Improving Application Responsiveness on Mobile Devices ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain

自适应交换的交换模块和 EOOM Killer)仍然很有价值 。此外,当应用程序之间共享越来越多的 SO 页面时, SWAM 变得更加重要和高效,因为通过将大多数共享 S O 页面保留在内存中来减少换入/换出的数量。

7 相关工作 本节讨论与我们的工作相关的交换(例如 RAM、NVR AM 和 NAND 闪存)和终止策略。 内存。如前所述,基于 RAM 的交换机制是加速交换操 作的常用方法之一。 ZRAM [66]和Zswap [11]被设计为 使用DRAM作为交换空间而不是存储设备来加速交换操 作。此外,它们通过压缩要换出的页面并以压缩格式存 储它们,有效地节省了可用的交换空间。为了进一步保 护可用内存空间,ezswap [41]不仅允许交换匿名页面, 还允许交换映射到文件的页面。

非易失性存储器。 NVRAM(例如,PRAM、RRAM 和 STT-MRAM)因其具有短延迟、低功耗和高密度等积极 特性而被认为适合交换设备。与 SWAM 不同,K.Zhong [69] 提出了一种基于 NVRAM 的交换技术来实现快速交 换。然而,由于 NVRAM 与 NAND 闪存相比存在容量 问题,由于其较高的制造成本,用 NVRAM 替代 NAND 闪存的成本仍然要高得多。因此,业界仍在采用基于 N AND 闪存的交换设备,同时在必要时使用压缩内存作 为交换缓存 [6,11,57,58]。

NAND闪存。为了有效交换可以保持 NAND 闪存设备上 正在运行的应用程序的状态,人们已经做出了许多努力 。闪存感知 Linux Swap [53] 控制 I/O 模式以缓解闪存存 储设备的耐用性问题。 Marvin [46]修改了Android运行时 (ART),做出了一系列努力来选择长期未使用的页面 作为受害者。同时,SmartSwap[71]预测哪些应用程序将 来不会被使用,并在换出阶段回收属于应用程序的页面 。

杀戮技术。传统的低内存杀手根据受害进程的优先级和 所拥有的页面数量来识别受害进程。 Android LMKD [13 ,25,48,68]利用应用程序的OOM分数来强制杀死用户空间 中的一些进程。 SmartLMK[42]和POA[65]向操作系统提 供一些统计数据和应用程序使用模式,指示应用程序激 活的启动时间和频率,以便操作系统能够有效地识别和 消除受害进程。如果尽管运行 LMKD 操作,可用内存 空间仍然不足,则会通过其启发式策略触发 OOMK [10] ,以避免系统关闭。然而,

LMKD/OOMK 方法会强行关闭用户应用程序,而不管 用户的意图如何,从而激怒了移动设备用户。

为了防止内核模式杀手强制终止进程,混合交换[33] 和SEAL[49]提供了基于ZRAM和NAND交换的两级交换 技术。然而,这些解决方案集中于应用程序启动时间, 而不解决应用程序响应时间或动态交换空间问题。

同时,Android 12中建议的应用程序休眠[29]具有与S WAM类似的机制,它可以从某些应用程序中取出内存 空间。但是,与 SWAM 不同的是,它侧重于暂停已闲 置很长时间的休眠应用程序。另一方面,SWAM 尝试 通过回收最近执行的应用程序的 SO 页来保护可用内存 空间,而无需挂起应用程序(请参阅§4)。因此,SWA M和App休眠可能针对不同的应用程序,我们相信两者 可以协同运行。

传统的研究集中在预处理技术上,这些技术应该提前执 行以优化移动平台上的应用程序性能。另一方面,我们 的工作通过连续组合交换和终止操作来加速应用程序启 动时间和响应时间,以在移动设备上实现细粒度和高效 的内存管理。

8 结论 我们仔细地重新审视移动平台中的传统内存管理技术。 我们强调了独立运行的传统交换和杀死机制的结构局限 性,并提出了一种最先进的内存管理技术来补充传统方 案。为了即使在移动设备内存不足的情况下也能提高应 用程序的响应能力,我们不仅通过尝试仅消除长时间不 活动的 SO 页面来保留进程状态,而且还大大降低了换 入/换出的频率。因此,即使移动设备面临内存压力,它 也可以比传统方案提供更快的应用程序启动时间(快36 %)和更快的响应时间(快41%),这对用户体验产生 了显着的积极影响。

致谢 我们感谢匿名审稿人、牧羊人、Jonggyu Park、Seungkeu n Lee、Jaewon Kim、Chanwoo Choi、Inki Dae、HyoYou ng Kim、Dongseob Park 和 Heekuk Lee 的富有洞察力的 评论和反馈。这项工作得到了韩国政府 (MSIT) (No. NR F-2022R1F1A1070065) 和三星研究院质量工具实验室 (N o. RAJ0123ZZ-25RF) 资助的 NRF 赠款的部分支持。

[Source page 14]

ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain Geunsik Lim1, Donghyun Kang2, MyungJoo Ham3, and Young Ik Eom4

参考 [1]集邦科技旗下DRAMeXchange事业部。 https://www.dramexchange. com,2022 年(2023 年 1 月 18 日访问)。 [2] A. Alhammad 和 R. Pell izzoni。在实时系统中用内核换取内存带宽。实时和嵌入式技术与应 用研讨会 (RTAS’16) 论文集,第 1-11 页,奥地利维也纳,2016 年。 IEEE。 [3] 银行Mycell。世界上有多少部智能手机? https://www. bank mycell.com/blog/how-many-phones-are-in-the-world,2022 年(2023 年 1 月 18 日访问)。 [4] M. Bjørling、J. Axboe、D. Nellans 和 P. Bonnet 。 Linux 块 IO:在多核系统上引入多队列 SSD 访问。国际系统和存 储会议记录 (SYSTOR’13),第 1-10 页,以色列海法,2013 年。USE NIX。 [5] D. Casini、A. Biondi、G. Nelissen 和 G. Buttazzo。分区调度 下并行实时任务的整体内存争用分析。实时和嵌入式技术与应用研讨 会 (RTAS’20) 论文集,第 239-252 页,澳大利亚悉尼,2020 年。IEE E。 [6]A.中央。三星 Galaxy S21 手机获得了您几乎不需要的内存提升 。 https://www.androidcentral.com/samsung-galaxy-s21-ram-plus-update ,2022 年(2023 年 1 月 18 日访问)。 [7] R. Cervera、T. Cortes 和 Y. Becerra。通过交换压缩提高应用程序性能。年度技术会议记录 (ATC ’99),第 1-12 页,美国加利福尼亚州蒙特雷,1999 年。USENIX。 [ 8] X. Chen, E. H.-M.沙,W. Jiang,Q. Zhuge,J. Chen,J.qin,和 Y. Ze ng。混合 DRAM-NVM 系统的高效交换机制的设计。国际嵌入式软件 会议记录 (EMSOFT’16),第 1-10 页,美国宾夕法尼亚州匹兹堡,20 16 年。ACM。 [9] L.社区。 LZ4 - 极快的压缩。 https://github。 com/l z4/lz4,2022 年(2023 年 1 月 18 日访问)。 [10] J.科贝特。另一个 O OM 杀手重写。 https://lwn.net/Articles/391222/,2010 年(2023 年 1 月 18 日访问)。 [11] J.科贝特。 Zswap:压缩交换缓存。 https://lwn.net/ Articles/528817/,2012 年(2023 年 1 月 18 日访问)。 [12] J.科贝特 。重新考虑交换。 https://lwn.net/Articles/690079/,2016 年(2023 年 1 月 18 日访问)。 [13] J.科贝特。用户空间低内存杀手守护进程。 http s://lwn.net/Articles/511731/,2016 年(2023 年 1 月 18 日访问)。 [14] M. D. Corner、B. N. Levine、O. Ismail 和 A. Upreti。基于广告的衡量 :70 亿移动设备的平台。移动计算和网络国际会议记录 (Mobicom’1 7),第 435–447 页,美国犹他州 Snowbird,2017 年。ACM。 [15] S. Desireddy 和 D. R. Pathireddy。通过避免重复的换出页面来优化内核内 交换内存。微电子、计算和通信国际会议记录 (MicroCom’16),第 1-4 页,印度杜尔加普尔,2016 年。IEEE。 [16] S. Elmalaki、L. Wanner 和 M. Srivastava。 CAreDroid:Android 上下文感知应用程序的适配框 架。移动计算和网络国际会议记录 (Mobicom’15),第 386-399 页, 法国巴黎,2015 年。ACM。 [17] 谷歌。 Android 开源项目 (AOSP)。 https://source.android。 com,2008 年(2023 年 1 月 18 日访问)。 [18 ] 谷歌。安卓开发者。 https://developer.android.com,2012 年(2023 年 1 月 18 日访问)。 [19] 谷歌。 Android 开发人员:活动管理器。 http s://开发者. android.com/reference/android/app/ActivityManager,2012 年 (2023 年 1 月 18 日访问)。 [20]谷歌。 Android 开发人员:AAPT2 (Android 资产打包工具)。 https://developer.android.com/studio/comm and-line/aapt2,2013 年(2023 年 1 月 18 日访问)。

[21] 谷歌。 Android 本机开发套件 (NDK)。 https://开发者. android.com /ndk/,2015 年(2023 年 1 月 18 日访问)。 [22]谷歌。进程间的内存 分配。 https://developer.android.com/topic/performance/memory-manage ment,2016 年(2023 年 1 月 18 日访问)。 [23]谷歌。 Android 开发 者:应用程序启动时间。 https://开发者. android.com/topic/performance /vitals/launch-time,2018 年(2023 年 1 月 18 日访问)。 [24]谷歌。 A ndroid 开发人员:使用层次结构查看器分析您的布局。 https://develop er.android.com/studio/profile/hierarchy-viewer,2018 年(2023 年 1 月 1 8 日访问)。 [25]谷歌。 Android 低内存杀手守护进程 (LMKD)。 http s://source.android.com/devices/tech/perf/lmkd,2019(2023 年 1 月 18 日 访问)。 [26]谷歌。 Google Play 上的 Android 应用。 https://play.goog le.com/store/apps/,2022 年(2023 年 1 月 18 日访问)。 [27]谷歌。 A ndroid 开发者:通知。 https://developer.android。 com/guide/topics/ui/n otifiers/notifications,2022 年(2023 年 1 月 18 日访问)。 [28]谷歌。 Android 开发者:服务。 https://developer.android.com/guide/component s/services,2022 年(2023 年 1 月 18 日访问)。 [29]谷歌。应用程序 休眠。 https://source.android.com/devices/tech/perf/hiber,2022 年(202 3 年 1 月 18 日访问)。 [30]谷歌。 Nexus 和 Pixel 设备的工厂映像。 https://developers.google.com/android/images,2022 年(2023 年 1 月 18 日访问)。 [31]谷歌。谷歌 Pixel6。 https://store.google.com/category/p hones,2022 年(2023 年 1 月 18 日访问)。 [32] S.S. Hahn、S. Lee、 I. Yee、D. Ryu 和 J. Kim。 Fasttrack:前台应用程序感知 I/O 管理,用 于改善 Android 智能手机的用户体验。年度技术会议记录 (ATC’18) ,第 15-28 页,美国马萨诸塞州波士顿,2018 年。USENIX。 [33] J. Han、S. Kim、S. Lee、J. Lee 和 S. J. Kim。一种基于每进程回收的混 合交换方案,用于提高 Android 智能手机的性能。 IEEE Access,6:5 6099–56108,2018。 [34] J. Huang、M. K. Qureshi 和 K. Schwan。 Lin ux 内存管理的演化研究,以获取乐趣和利润。年度技术会议记录 (AT C’16),第 465-478 页,美国科罗拉多州丹佛,2016 年。USENIX。 [ 35] 华为.华为开源发布中心。 https://消费者。 huawei.com/en/opensour ce/,2013 年(2023 年 1 月 18 日访问)。 [36] 国际数据公司。智能手 机市场份额。 https://www.idc.com/promo/smartphone-market-share,20 22 年(2023 年 1 月 18 日访问)。 [37] S. Ioannidis、A. Chaintreau 和 L. Massoulié。通过移动社交网络分发内容更新。 ACM SIGMOBILE Mob。计算。交流。修订版,13:44–47, 2009。 [38] M. Kataria。 2021 年应用程序使用统计数据会让您大吃一惊(私人网页)。 https://www .simform.com/contact/,2022 年(2023 年 1 月 18 日访问)。 [39] M.卡 塔里亚。 2021 年应用程序使用统计数据会让您大吃一惊(公共网页 )。 https://www.simform.com/blog/the-state-of-mobile-app-usage/,202 2 年(2023 年 1 月 18 日访问)。 [40] J. Kim 和 H. Bahn。通过选择性 支持交换和终止来维护智能手机的应用程序上下文。 IEEE Access,8 :85140–85153,2020。[41] J. Kim、C. Kim 和 E. Seo。 Ezswap:针 对移动设备的增强型压缩交换方案。 IEEE Access,7:139678–13969 1,2019。[42] S.-H。 Kim, J. Jeong, J.-S。金和 S.Maeng。 SmartLMK :一种用于改善用户感知的应用程序启动时间的内存回收方案。 AC M 翻译。嵌入。计算。系统。 (TECS), 15(3):1–25, 2016。 [43] N. Klug man、V. Jacome、M. Clark、M. Podolsky、P. Pannuto、N. Jackson、A. S. Nassor、C. Wolfram、D. Callaway、J. Taneja 和 P. Dutta。

[Source page 15]

SWAM: Revisiting Swap and OOMK for Improving Application Responsiveness on Mobile Devices ACM Mobicom ’23, October 2–6, 2023, Madrid, Spain

经验:Android 拒绝从其主要用例中解放出来。移动计算和网络 国际会议记录 (Mobicom’18),第 540-556 页,印度新德里,2018 年 。ACM。 [44] J.F.黑濑。研究以移动为中心的世界中的挑战和机遇。 摘自国际移动计算和网络会议 (Mobicom’15) 的会议记录,第 290 页 ,法国巴黎,2015 年。ACM。 [45] O. Kwon 和 K. Koh。采用 NAND 闪存的便携式消费电子产品的交换空间管理技术。 IEEE 传输。消耗 。电子。 (TCE), 56(3):1524–1531, 2010。 [46] N. Lebeck、A. Krishnam urthy、H. M. Levy 和 I. 张。结束无意义的杀戮:改进移动操作系统的 内存管理。年度技术会议记录 (ATC’20),第 873-887 页。 USENIX ,2020。[47]J.R.莱文。链接器和加载器。摩根·考夫曼,1999。[48] C. Li、J. Bao 和 H. Wang。使用强化学习优化移动设备的低内存杀手。 国际无线通信和移动计算会议论文集 (IWCMC’17),第 2169-2174 页 ,西班牙巴伦西亚,2017 年。IEEE。 [49] 李成,石立,梁勇,薛成 杰。 SEAL:移动设备的用户体验感知两级交换。 IEEE 传输。计算 机辅助设计积分。电路系统,39(11):4102–4114, 2020。 [50] G. Li,W . Chen,Y. Xiang。 Zweilous:一种解耦且灵活的内存管理框架。 AC M 翻译。计算。 (TC),2020。 [51] G. Lim。游泳。 https://mobile-s wam.github.io/,2023 年(2023 年 1 月 18 日访问)。 [52] G. Lim、C. Min 和 Y. I. Eom。用于增强移动平台中应用程序性能的虚拟内存分区 。 IEEE 传输。消耗。电子。 (TCE), 59(4):786–794, 2013。 [53] M. Li n 和 S. Chen。用于便携式消费电子产品的闪存感知 Linux 交换系统。 IEEE 传输。消耗。电子。 (TCE), 58(2):419–427, 2012。 [54] M. Nasri 和 B. B. Brandenburg。非抢占式调度的精确且可持续的分析。实时系 统研讨会论文集 (RTSS’17),第 12-23 页,法国巴黎,2017 年。IEE E。 [55] D. T. Nguyen,G. Zhou,G. Xing,X. Qi,Z. Ha,G. Peng, 和 Q. Yang。通过读/写隔离减少智能手机应用程序延迟。移动系统、 应用程序和服务年度国际会议记录 (MobiSys’15),第 287-300 页,意 大利佛罗伦萨,2015 年。ACM。 [56] 反对派. Oppo 开源发布中心。 https://github.com/oppo-source/,2014 年(2023 年 1 月 18 日访问)。 [ 57] OPPO.推出 RAM 扩展功能(Oppo 澳大利亚)。 https://support.op po.com/au/answer/?aid=2033453,2019(2023 年 1 月 18 日访问)。

[58] 萨姆移动。 RAM Plus:三星的额外 RAM 功能将出现在更多手机 上,包括中端手机和旗舰手机。 https://www.sammobile。 com/news/sa msung-galaxy-a52s-5g-virtual-plus-feature/,2022 年(2023 年 1 月 18 日访问)。 [59] 三星.三星开源发布中心。 https://开源。 samsung.com /,2012 年(2023 年 1 月 18 日访问)。 [60] 三星.银河A12。 https://w ww.samsung.com/africa_en/smartphones/galaxy-a/galaxy-a12-black-64gb-sm-a125fzkgxfe/,2022 年(2023 年 1 月 18 日访问)。 [61] 三星.三星 开始批量生产用于旗舰智能手机的最快存储。 https://news.samsung.co m/global/samsung-开始量产-of-the-fastest-storage-for-flagship-智能手机 ,2022 年(2023 年 1 月 18 日访问)。 [62] 三星.三星 Galaxy S。https ://www.samsung.com/us/mobile/phones/galaxy-s/,2023 年(2023 年 1 月 18 日访问)。 [63] M.萨克塞纳和M.M.斯威夫特。 FlashVM:闪存 上的虚拟内存管理。年度技术会议记录 (ATC’10),第 1-14 页,美国 马萨诸塞州波士顿,2010 年。USENIX。 [64] S. Son、S. Y. Lee、Y. Ji n、J. Bae、J. Jeong、T. J. Ham、J. W. Lee 和 H. Yoon。 ASAP:通过 自适应预分页快速移动应用程序切换。年度技术会议记录 (ATC’21) ,第 365-380 页,2021 年。 [65] W. Song、Y. Kim、H. Kim、J. Lim 和 J. Kim。 Android 智能手机的个性化优化。 ACM 翻译。嵌入。计 算。系统,13(2s):1–25, 2014。 [66] L. Torvalds。兹拉姆。 https://ww w.kernel.org/doc/Documentation/blockdev/zram.txt,2022 年(2023 年 1 月 18 日访问)。 [67] 小米.小米开源发布中心。 https://xiaomi.github.i o/,2014 年(2023 年 1 月 18 日访问)。 [68] T. Yan、D. Chu、D. Ga nesan、A. Kansal 和 J. Liu。使用预测用户上下文为移动设备快速启动 应用程序。移动系统、应用程序和服务国际会议记录 (MobiSys’12) ,第 113–126 页,美国纽约州纽约市,2012 年。ACM。 [69] 钟凯, 王天,朱旭,龙龙,刘东,刘伟,邵子,沙 E.H.-M.。通过非易失性 存储器构建高性能智能手机:交换方法。嵌入式软件国际会议记录 (E MSOFT’14),第 1-10 页,印度北方邦,2014 年。ACM。 [70] 周鹏 ,李明,沉刚。免费使用:立即了解您的手机态度。移动计算和网络 国际会议记录 (Mobicom’14),第 605-616 页,美国夏威夷毛伊岛,2 014 年。ACM。 [71] 朱X.,刘东,钟K.,任建,李T.。 Smartswap: 移动系统中的高性能和用户体验友好的交换。年度设计自动化会议 (D AC’17) 论文集,第 1-6 页,美国德克萨斯州奥斯汀,2017 年。ACM 。
