> 原作见[原文](https://arxiv.org/abs/2603.17259)。arXiv 页面只标注非独占分发许可，未标 CC 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07 补译回填，非 2026-04 原始归档。

[Source page 1]

# AppFlow：面向移动与车载系统大型应用冷启动的内存调度
Xiaochen Li  Sicong Liu∗  Bin Guo
西北工业大学  西北工业大学  西北工业大学
xiaochenli@mail.nwpu.edu.cn  scliu@nwpu.edu.cn  guob@nwpu.edu.cn

Yu Ouyang  Fengmin Wu  Yuan Xu
西北大学，中国  西北工业大学  西北工业大学

arXiv:2603.17259v1 [cs.OS] 2026年3月18日
ouyangyu@stumail.nwu.edu.cn  fenny@mail.nwpu.edu.cn  npuyuan@mail.nwpu.edu.cn

Zhiwen Yu
哈尔滨工程大学，
西北工业大学
zhiwenyu@nwpu.edu.cn

摘要  本文提出 AppFlow，一种基于预测的全系统调度器，它集成了选择性文件预加载器、自适应内存回收器和上下文感知进程杀手。该方案在无需修改应用的前提下，实现于 Android 框架和 Linux 内核中。AppFlow 将 GB 级冷启动延迟降低了 66.5%（例如从 2 秒降至 690 毫秒），并在 100 天的测试中维持了 95% 的启动在 1 秒以内，显著提升了响应速度与多任务体验。

GB 级大型应用（如设备端 LLM 和富媒体编辑器）正成为下一代趋势，但其在内存和 I/O 上的高需求，尤其是在多任务场景下，会导致设备回收或杀死进程，从而将温启动应用转变为冷启动。挑战不在于存储这些应用，而在于快速、准确地启动它们。对用户而言，1 秒是可用性悬崖，然而我们的测量显示，86.6% 的 GB 级冷启动超过了这一阈值。此外，Android Vitals 仅将 ≥5 秒标记为慢启动，暴露了巨大的满意度差距。现有优化方案彼此孤立且相互冲突。例如，预加载减少了 I/O 停顿，但消耗了稀缺的内存，且会被回收操作抵消；而回收和杀死进程虽然释放了内存，却牺牲了后台存活率，导致反复的冷重启。我们的关键洞察是：尽管多任务使运行时行为变得复杂，但每个应用的文件访问模式仍然是可预测的。挑战在于利用这种可预测性——即预加载时不耗尽内存，回收时不抵消已取得的收益，以及有选择地杀死进程以保持后台存活率。

CCS 概念
• 以人为中心的计算 → 普适与移动计算；• 计算机系统组织 → 嵌入式系统；可用性；嵌入式软件。

关键词
GB 级大型应用冷启动，移动内存调度器

ACM 引用格式：
Xiaochen Li, Sicong Liu, Bin Guo, Yu Ouyang, Fengmin Wu, Yuan Xu, and Zhiwen Yu. 2026. AppFlow: Memory Scheduling for Cold Launch of Large Apps on Mobile and Vehicle Systems. 收录于第32届移动计算与网络年度国际会议 (MobiCom '26)，2026年10月26–30日，美国德克萨斯州奥斯汀。ACM，纽约，美国，15页。https://doi.org/10.1145/3795866.3796690
1  引言

本作品采用知识共享署名 4.0 国际许可协议进行许可。  
MobiCom '26，美国德克萨斯州奥斯汀  
© 2026 版权归作者/所有者所有。  
ACM ISBN 979-8-4007-2505-0/2026/10  
https://doi.org/10.1145/3795866.3796690  

在移动设备上，GB 级大型应用已成为下一代发展趋势，给内存和 I/O 资源带来了巨大压力。如今流行的应用，例如基于大语言模型（LLM）的助手 [7]、图像到文本生成器 [45]、像 CapCut [4] 这样的富媒体编辑器，以及 TikTok [42] 等流媒体平台，

[来源页 2]  
MobiCom '26，2026 年 10 月 26–30 日，美国德克萨斯州奥斯汀  
李晓晨，刘思聪，郭斌，欧阳宇，吴凤敏，徐源，于志文
像《PUBG Mobile》[32]这样的3D手游，其内存占用动辄达到GB级别，导致系统需要回收或杀死进程，或者按需加载资源[6, 16, 33]。按需加载虽然节省内存，但常常落后于CPU执行，使得文件I/O成为瓶颈，让GB级别的冷启动变得更加缓慢。更关键的是，尽管移动设备资源有限，用户通常还是会同时打开多个任务。例如，Lucy可能同时使用TikTok和RedNote规划旅行，并在后台运行一个设备端的大语言模型（LLM）。这种反复切换会导致频繁的冷启动，打断她的操作流程。雪上加霜的是，LLM瞬时且密集的内存占用可能导致系统终止后台应用，造成碎片化且令人沮丧的多任务体验。在车载系统中，驾驶员会冷启动Google Maps导航或行人检测辅助驾驶等应用，每一秒的延迟都会降低体验，甚至影响驾驶安全。这种常见的多任务场景将内存和I/O推向了极限。

值得注意的是，在Google Play下载量最高的十个应用中，有八个的内存占用现已超过1GB [2, 39]。为了在这种压力下启动一个GB级别的大型应用，操作系统必须通过交换缓存页面[28, 29]或杀死后台进程[1]来回收内存。这两种方式都会牺牲后台应用的响应速度：之前处于热启动状态的应用会退化为冷启动。当Lucy切换回Instagram时，系统必须从存储中重新加载超过1GB的资源，通常会导致超过2秒的卡顿，这已经是用户感知应用冻结或崩溃的1秒可用性阈值[30]的两倍。

至关重要的是，这并非极端情况，而是日常不可避免的现象。现代智能手机通常只保留20个应用常驻内存[14]（在车辆等其他设备上甚至更少），而用户平均安装80多个应用[3]，这意味着有34次启动在设计上就是冷启动。例如，即使只有15个GB级别的应用始终在运行（如TikTok、RedNote），情况也是如此。

• **挑战 #2：** 在不破坏后台应用存活能力或不抵消预加载收益的前提下，为GB级别的冷启动及时回收内存是极其困难的。在实践中，冷启动会阻塞内存分配，甚至阻碍预加载，然而现有的解决方案，如Android的LMK [1]或后续研究[24, 26, 29]，试图通过回收页面[24, 26]或杀死进程[1]来解决这个问题。然而，这两种方法都有缺陷，因为它们将文件支持页面和匿名页面一视同仁，忽略了其不对称的成本[26]。此外，它们本质上是在新应用的响应速度和后台应用的存活能力之间进行权衡，使得问题未能解决。

为了解决这些问题，我们提出了AppFlow，一个在商用移动设备和车载设备上，联合管理预加载、页面回收和进程杀死的系统级调度器。

• **首先。** 我们分析了GB级别应用的启动过程，并识别出一种结构性的I/O不平衡：尽管小文件仅占总大小的3%，但它们通过中断大文件传输和碎片化顺序读取，主导了启动延迟（见第2.2.1节）。基于此，我们设计了一个选择性文件预加载器，用于决定何时、预加载什么以及如何预加载。它在启动前预加载小文件，以最小化内存使用并避免早期卡顿，同时在启动期间以大块数据流式传输大文件，以最大化吞吐量。一个毫秒级的背包求解器进一步为每个应用选择预加载截止点（见第4.1节）。
在移动设备（如 Google Pixel 8）上，RedNote 和 PUBG 等应用中，86.6% 的重启超过了 1 秒的可用性阈值。简而言之，用户每天不可避免地会多次遭遇这些“应用冻结时刻”（例如，在我们 100 天的测试中，每天最多 7 次），这破坏了多任务处理中的无缝启动体验。

尽管付出了大量努力，但在不牺牲后台存活性的前提下降低冷启动延迟，仍然是一个根本性的难题。先前的工作只解决了瓶颈的一个方面：I/O 预加载 [6, 33] 减少了停顿，但消耗了稀缺的 RAM，并且很快被激进的回收所抵消；而内存回收 [24, 29] 释放了空间，但常常驱逐预加载的页面，使 I/O 优化的成果化为乌有。核心困难在于，预加载和回收/杀死是孤立设计的，并且本质上相互冲突。据我们所知，之前没有工作对它们进行联合优化。为了解决这些问题，我们面临两个挑战：

*   **挑战 #1：** 决定何时、预加载什么以及如何预加载，以平衡冷启动延迟与多任务处理，这并非易事。GB 级启动涉及数千次小规模、分散的读取，这些读取会碎片化 I/O，并使 I/O 吞吐量远低于峰值（见第 2.2.1 节）。先前的工作要么预加载所有文件 [20, 21, 31]，这对于 GB 级应用来说是不可行的，因为它

[来源页 3]
AppFlow：移动和车载系统上大型应用的冷启动内存调度  MobiCom '26，2026 年 10 月 26–30 日，美国德克萨斯州奥斯汀

  前十应用内存使用量 (GB)  DRAM 价格/GB ($)  GB 级  …  libUE4.so  PUBG.apk  …

  DRAM 价格/GB ($)
  闪存  libUE4.so  PUBG.apk  闪存
  应用

  GB 级
  10  …
  DRAM  DRAM  libUE4.so  PUBG.apk

  50


  应用百分比 (%)
  冷启动：1679ms  热启动：66ms  温启动：650ms
  5
  0
  2018  2019  2020  2021  2022  2023  2024  2025
  创建应用  停止应用  创建应用
  进程  进程  进程
图 1：过去几年中，Google Play 前十应用中 GB 级应用的占比显著增长， 图 2：GB 级应用启动过程示意图。
同时 DRAM 价格也迅速飙升。
以及 67.9% 更低的内存压力（通过冷启动、温启动、热启动的次数来衡量）


![图 1](articles/a43/images/a43-001.png)



![图 2](articles/a43/images/a43-012.png)


• **第二点。** 我们将文件支持页和匿名页的回收解耦，以利用它们不对称的成本：文件支持页可以以大的连续块快速回收，而匿名页则需要慢速写回（第 2.2.2 节）。利用这一点，AppFlow 集成了一种自适应内存回收器，该回收器在内存压力下优先回收文件支持页，否则切换到匿名页，并标记预加载的数据以防止过早驱逐（见第 4.2 节）。它还包含一个上下文感知的应用杀手，仅移除长时间运行的后台应用（见第 4.3 节）。

我们实现了跨越 Android 框架和 Linux 内核层的 AppFlow，无需修改应用层。我们在三个平台上进行了广泛的评估，包括商用智能手机和车载系统，使用了 60 多个具有不同工作负载的流行应用。与 Android 操作系统和三个最先进的基线相比，AppFlow 将 GB 级冷启动延迟降低了高达 66.5%（例如，2 秒 → 690 毫秒）。与牺牲后台响应能力的先前系统不同，AppFlow 在 100 天的测试中，即使在 1.29 倍更高的并发度下，也能保持 95% 的启动在 1 秒内完成。这些收益来自于 2.35 倍更高的 I/O 吞吐量
启动时间（毫秒）
（内核直接回收次数）。我们的主要贡献总结如下。

2000  用户可接受的延迟阈值

1000

39  41  74  30  164  52  55  103  50  31  150  90  81

• 据我们所知，这是首次联合优化上述指标的工作。
VL 我们  
GB 级冷启动与多任务存活能力。它  
实现了 95% 的启动与重启动达到亚秒级延迟（可用性悬崖）。  

• 我们设计了 AppFlow，一个系统级调度框架，利用可预测的应用访问模式来统一选择性文件预加载、自适应内存回收和上下文感知的进程杀死。  
• 实验表明，与现有最优方案相比，AppFlow 显著降低了 GB 级冷启动延迟，并通过更高的 I/O 吞吐量和更高效的回收提升了后台存活能力。  

图 3：15 款热门 GB 级应用在冷、温、热三种模式下的启动延迟示意图。  


![图 3](articles/a43/images/a43-015.png)


2 背景与动机  

2.1 应用启动过程入门  

快速应用启动对用户体验至关重要 [23, 36, 38, 40]，尤其对于因硬件 I/O 和内存限制而遭受严重冷启动延迟的 GB 级、内存密集型应用（例如手机游戏、LLM 驱动的应用）。我们注意到，先前研究 [30] 表明，超过 1 秒的应用启动延迟是一个可用性悬崖，会导致用户怀疑网络或系统故障。为了系统分析应用启动瓶颈，我们首先总结其基本机制、开销以及底层硬件和操作系统的限制。  

2.1.1 GB 级大型移动应用的趋势  

过去十年中，Google Play 商店中的应用体积显著增长 [39, 44, 46]。前 10 款热门应用中有 8 款超过 1GB [2, 39]，前 100 款应用中约 30% 超过 1GB。这些 GB 级应用主要包括三种类型。i) 设备端 AI 应用，例如 LLM 驱动的助手 [7] 和图像到文本生成器 [45]，它们在本地运行 AI 模型以实现隐私和低延迟推理，从而推高了 RAM 使用量。ii) 富媒体应用，例如视频编辑器 CapCut [4] 和流媒体应用，它们处理大量多媒体数据。  

启动模式各有不同，每种模式给用户的感觉也不同。如图 2 所示，在热启动中，应用已存在于 RAM 中且所有数据就绪，因此几乎瞬间启动。温启动发生在应用进程已被停止但其缓存仍然保留时；其启动速度比热启动慢，但仍相当快 [6]。在冷启动中，内存中没有任何内容，因此系统必须从闪存加载 APK 文件（例如 PUBG.apk）和共享库（例如 libUE4 等）到 DRAM，使其成为最慢的启动方式 [29]。我们在 Pixel 8 智能手机上使用 15 款 GB 级应用在三种模式下进行测试，发现 33% 的冷启动耗时超过 1 秒（见图 3）。  

导致这种延迟的两个主要因素。首先，冷启动会发出数十个 I/O 请求，这些请求争用有限的移动 DRAM 带宽，从而减慢每次读取速度。其次，移动用户通常同时运行多个 GB 级应用（例如视频播放器 TikTok [42] 或基于 LLM 的助手 Google AI Edge Gallery [7]），直到 RAM 满或电池耗尽。为了确保新应用有足够内存，Android/Linux 要么杀死后台进程 [1]，要么回收缓存页面 [11]，从而将潜在的热启动转变为温启动或冷启动。DRAM 价格的持续上涨 [5, 15, 43] 对内存扩展构成了重大限制（见图 1），使得难以增加可保持在活动状态以实现热启动的应用数量。现有研究 [14] 表明，移动设备可以保持约 20 个应用处于活动状态，而典型用户拥有大约
平台如 TikTok [42] 嵌入了高分辨率与多模态输入，导致内存占用膨胀。  
安装 80 个应用后 [3]，75% 的应用会经历冷启动，这凸显了冷启动发生的频率及其影响。  
移动游戏，例如图形密集型游戏《PUBG Mobile》，会加载大型 3D 资源，往往产生巨大的内存占用。  
此外，频繁的多任务切换使得冷启动延迟问题更加突出。例如，如果用户从 TikTok 切换到 Line 再切换回来，只有当两个应用都保留在 RAM 中时才能瞬间加载，否则每次加载都是一次缓慢的冷启动。

2.1.2 GB 级大型应用冷启动问题。移动应用通常以三种模式启动：冷启动、温启动和热启动。

[来源页 4]  
MobiCom '26，2026 年 10 月 26–30 日，美国德克萨斯州奥斯汀  
Xiaochen Li, Sicong Liu, Bin Guo, Yu Ouyang, Fengmin Wu, Yuan Xu, and Zhiwen Yu

图 4：内存可用性对应用启动时间的影响：比较了有 10 个后台应用（可用内存 <1GB）与无后台应用（可用内存 >2GB）时的冷启动延迟。


![图 4](articles/a43/images/a43-016.png)


一些系统 [14, 19, 28] 采用激进的内存管理策略，以最大化热启动应用的数量。  
然而，典型的移动 DRAM 一次只能容纳三个 GB 级应用。为过多的大型应用和后台服务保留状态与缓存会超出此限制。

2.1.3 移动内存管理。高效的内存管理对于在资源受限的移动设备上为新启动的应用确保内存空间（即 DRAM）以及减少 GB 级应用的冷启动延迟至关重要。移动操作系统通常采用两种内存管理策略：i) 内存回收 [26]（丢弃文件支持页和交换页）。

图 5：在 GB 级大型应用启动过程中，小文件（≤128 KB）的访问次数是大文件（>128 KB）的 4.7 倍，但其占用的内存仅为 2.2%。


![图 5](articles/a43/images/a43-017.png)


图 6：I/O 带宽随 I/O 块大小变化。


![图 6](articles/a43/images/a43-018.png)


文件页 1000
大小（MB）
可释放RAM的匿名页面）以及 ii) 进程杀死 [29]（终止后台应用）。0
  C1 C2 C3 C4 C5 C6 C7 C8 C9 C10 C11 C12 C13 C14 C15 C16
  用户工作负载
  具体来说，当空闲RAM低于阈值时，内核的回收进程（kswapd）会执行两阶段清理：i) 丢弃可稍后重新加载的文件支持页面（代码/资源）[40]。ii) 在释放RAM之前将匿名页面交换到闪存 [18, 25, 27]。然而，写入闪存速度较慢。移动设备上有限的I/O带宽总是导致回收滞后于分配，尤其是在高内存压力下。在我们的测试中（图4），在后台有十个应用的情况下启动一个新应用，耗时比无后台应用时长2.2倍，导致86.6%的启动超过1秒。如果由于交换空间有限或内存压力过大，回收和交换无法释放足够的RAM，操作系统将杀死后台进程以回收其整个工作集。虽然这为新应用确保了内存空间，但它迫使被杀死的运行中应用在下次使用时冷启动，降低了用户体验。为了进一步减少冷启动延迟，文件预加载 [31, 33, 47] 是一种正交技术。通过在启动前 [31] 或启动期间 [33] 将关键二进制文件和数据加载到内存中，系统可以将I/O与其他任务重叠，缩短启动时间。然而，在保持后台应用活跃的同时加速内存回收以实现快速冷启动并非易事。

2.2 观察
本小节介绍我们的关键观察，揭示优化机会。

[来源页 5]
AppFlow：面向移动和车载系统大型应用冷启动的内存调度  MobiCom '26，2026年10月26-30日，美国德克萨斯州奥斯汀

  • I/O争用：当回收匿名页面时，
  I/O吞吐量
  750  回收会增加I/O写入流量，与预加载读取竞争。
  500  6.4倍
  (MB/s)
  250

图7：16个代表性用户工作负载中多样化的文件页面大小 [41]。例如，C1是一个订餐场景，通常发生在下午，用户同时启动WhatsApp等社交应用和TikTok等媒体应用。


![图 7](articles/a43/images/a43-019.png)


2.2.1 空闲I/O与热集文件。如上所述，高效的预加载可以隐藏冷启动I/O延迟。为此，我们有三个发现。首先，我们通过实验发现，24个应用中97.2%的冷启动I/O等待涉及可预测的静态数据（例如，UE4 [34] 引擎资源或LLM权重）。关键的是，我们观察到在应用切换期间，79%的DRAM I/O带宽未被使用。这表明存在适合预加载的空闲窗口。其次，我们还对15个GB级应用各进行了十次启动分析，结果显示GB级应用实际上依赖于许多总大小很小的小型热集文件。例如，如图5所示，TikTok [42] 启动过程中访问了1,002个小文件，是大文件数量的7.47倍。而它们仅占用23MB内存，仅是大文件所用内存的4%。第三，增大I/O块大小可提升大文件的吞吐量，但会浪费小文件的带宽；而减小块大小适合小文件，却会限制吞吐量并增加延迟。以结构化的方式调整I/O块大小可以显著提升I/O吞吐量（见图6）。
0
  • 页面回收：在回收文件支持页面时，
  内存充足，无回收  内存不足，主动回收
  内存充足，主动回收  内存不足，无回收
  回收操作可能会驱逐预加载的页面，迫使应用在启动时重新读取它们。
  (a) 预加载 I/O 吞吐量。  (b) I/O 延迟。
  为了量化它们的干扰，我们首先测试了四种内存条件下的 I/O 吞吐量：
图 8：预加载与回收干扰分析。
  (a) 内存回收降低了预加载的吞吐量；
  (b) 回收预加载的文件导致 GB 级应用启动时的 I/O 延迟增加 6.4 倍。
  i) 内存充足，无回收；ii) 内存充足，主动回收；iii) 内存不足，主动回收；以及 iv) 内存不足，无回收（图 8a）。情况 (iv) 的 I/O 吞吐量最差，因为停滞的内存分配导致存储利用率不足。即使在内存充足的情况下，开启回收（情况 ii）仍然会降低吞吐量，因为匿名页面回收产生的写入流量与预加载读取竞争。接下来，我们测量预加载后的额外 I/O 延迟，以量化它们在页面驱逐方面的干扰，分别在内存充足和内存不足的条件下（图 8b）。在内存不足时，启动时的 I/O 延迟增加了 6.4 倍，这表明许多预加载页面在回收过程中被驱逐，不得不重新读取。
  观察：如果没有适当的协调，内存回收和预加载可能会相互抵消各自的收益。这一观察表明，可预测的启动时依赖关系是必要但不充分的。预加载必须与回收协调，以减少争用并避免立即驱逐，这促使需要一个系统级调度器，该调度器 (i) 利用空闲 I/O 窗口，(ii) 在内存限制下优先处理热集文件，以及 (iii) 在不抵消预加载收益的情况下进行回收。


![图 8](articles/a43/images/a43-020.png)


2.2.2 页面类型变化的回收成本。回收成本因页面类型而异。匿名页面回收成本高，因为它们需要向闪存写入 I/O（例如，swap_writepage()），而文件支持页面回收成本低，因为它们可以在不写入的情况下丢弃。现有的回收策略在两者之间均匀交替，但这种交错迫使系统在释放廉价页面之前等待昂贵的写入完成。此外，我们对 16 个典型用户工作负载 [41] 的分析（见图 7）显示，可回收的文件支持页面通常超过 1000 MB，无论社交应用中的非线性增长还是媒体应用中的线性增长。
  观察：不同的页面类型需要不同的回收策略。在高内存压力下首先丢弃文件支持页面可以立即释放内存，避免 I/O 延迟。然后可以在峰值需求过后处理匿名页面回写，确保更快的内存回收。

2.2.3 时间性杀死影响。当内存回收本身无法释放足够的 RAM 时，操作系统的低内存杀手（LMK）可能会终止后台进程以获取内存空间。然而，这种粗暴的方法会引发问题。首先，杀死用户可能很快重新打开的应用会中断工作流程。现有的用户行为研究报告称，92.5% 的应用会在 30 分钟内被重新访问 [41]，然而 LMK 仍然杀死了其中 62% 的高概率应用，导致重复启动，且每次启动都需重新加载。其次，杀死进程本身会消耗 I/O 资源，因为需要将进程的匿名页面换出到闪存，这进一步加剧了内存压力下的 I/O 争用。因此，LMK 虽然能快速释放内存，但会显著损害用户体验，尤其是在用户频繁切换应用的场景下。

3 概述
  3.1 问题形式化
  我们的目标是最小化 GB 级应用的冷启动延迟，同时确保共享相同 I/O 和内存资源的后台应用的重启在 1 秒内完成（一个已知的响应性阈值 [30]），即每个 𝑇𝑖 < 1，以
I/O 与代价高昂的冷启动。其次，移动用户倾向于维持流畅的用户体验。冷启动延迟
用户在不同时段会聚焦于特定应用类别（例如，早
𝑇𝑖𝑐𝑜𝑙𝑑 分解如下：
晨使用效率工具，晚间使用媒体应用）。
  观察：将时间局部性纳入终止决策可以显著减少不必要的进程终止，节省 I/O
并降低用户不适感。
  𝑇𝑖𝑐𝑜𝑙𝑑 = 𝑇𝑖𝐼 /𝑂 + 𝑇𝑖
  𝑐𝑝𝑢
  + 𝑇𝑖𝑎𝑙𝑙𝑜𝑐  (1)
2.2.4 预加载与回收的相互干扰。GB 级应用的冷启动延迟源于两个紧密耦合的瓶颈，
其中 𝑇𝑖𝐼 /𝑂 表示数据从闪存加载到 DRAM 的时间，这是每个应用启动时间的主要组成部分。
即有限的 I/O 带宽拖慢了关键文件的读取，而可用内存不足则同时阻碍了新的内存分配与预加载。
𝑇𝑖
  𝑐𝑝𝑢 是应用初始化时间，𝑇𝑖𝑎𝑙𝑙𝑜𝑐 表示内存分配时间，该时间取决于应用启动时系统的可用内存。
加速冷启动意味着同时加载文件与释放 RAM，然而这两个动作常常相互竞争，削弱彼此的效果。
由于 𝑇𝑖
  𝑐𝑝𝑢 取决于每个应用内部的初始化逻辑，我们无法在系统层面修改，因此我们的目标是减少
这主要来自两个方面：
I/O 与内存延迟。在移动设备上，总

[来源页 6]
MobiCom '26，2026 年 10 月 26–30 日，美国德克萨斯州奥斯汀  李晓晨，刘思聪，郭斌，欧阳宇，吴凤敏，徐源，於志文
### 3.2 解决方案概述

为解决上述棘手问题，我们提出了 AppFlow，一个专为移动设备设计的系统级内存调度框架。如图 9 所示，AppFlow 包含三个紧密耦合的组件，它们在不同粒度和优化维度上运行，即预加载、回收和终止，形成了一个全面的解决方案。具体来说，选择性文件预加载器（文件级）主动利用空闲内存和 I/O 来预加载关键文件页，将冷启动延迟降低高达 55.2%（见第 4.1 节）。当空闲内存不足时，自适应内存回收器（页级）通过以适配实时 I/O 负载的速率回收后台应用程序的干净页，同时标记并跳过刚刚获取的页面以避免浪费性重载，从而保持预加载器的效率（见第 4.2 节）。此外，所提出的回收器具有预加载感知能力，它会特意跳过预加载器刚刚加载的页面，防止代价高昂的重载。当主动裁剪仍然不足时，AppFlow 会激活上下文感知应用终止器（进程级），它超越了 Android 的 LRU 列表。该终止器针对那些重启后内存占用恢复到基线水平的长运行、内存膨胀的应用，避免了重复终止，并在长期测试中将冷启动时间减少了 29.8%（见第 6.6 节）。这些组件共同使 AppFlow 能够在内存压力大和高并发的情况下，保持对 GB 级大型应用的快速启动。正如我们将在第 6 节中展示的，AppFlow 在三类 GB 级大型应用中将冷启动延迟降低了高达 66.5%，同时将后台并发能力提升了 2.6 倍。此外，在为期 100 天的测试中，AppFlow 维持了 95% 的启动在 1 秒内完成，这表明一个协同编排预加载、页面回收和进程终止的系统级内存调度器对于移动设备的响应性至关重要。


![图 9](articles/a43/images/a43-021.png)

### 4 系统设计

#### 4.1 选择性文件预加载器

在 DRAM 受限的移动设备上，现代 GB 级应用在冷启动期间经常因阻塞 I/O 而停滞，例如 CPU 任务等待从闪存读取文件到 DRAM。如第 2.2.1 节所述，预加载可以填补这些间隙，但

内存使用量可以表示为：

∑︁ ∑︁
𝑀 = 𝑀_𝑠𝑦𝑠 + 𝑀_𝑎𝑣𝑎𝑙 + 𝑝𝑖 + 𝑚𝑗 (2)
𝑖 𝑗∈J

其中 𝑀_𝑠𝑦𝑠 是系统使用量（例如，UI 渲染引擎），𝑀_𝑎𝑣𝑎𝑙 是可用于分配的 RAM。𝑝𝑖 是为即将启动的应用 i 预加载的内存。J 是后台应用集合，𝑚𝑗 是每个应用 j ∈ J 占用的内存。假设应用 i 在启动期间必须读取 𝑀𝑖^𝑓𝑖𝑙𝑒 字节的文件并分配 𝑀𝑖^𝑠𝑢𝑚 字节的 RAM。令 𝑣_𝐼/𝑂 为 I/O 吞吐量，𝑣_𝑟𝑒𝑐 为内存回收吞吐量，它们分别取决于 I/O 块大小和可用内存（参考第 2.2 节）。那么两个关键的子延迟变为：

𝑇𝑖^𝐼/𝑂 = (𝑀𝑖^𝑓𝑖𝑙𝑒 − 𝑝𝑖) / 𝑣_𝐼/𝑂 (3)

𝑇𝑖^𝑎𝑙𝑙𝑜𝑐 = 𝑀𝑎𝑥 {(𝑀𝑖^𝑠𝑢𝑚 − 𝑀_𝑎𝑣𝑎𝑙), 0} / 𝑣_𝑟𝑒𝑐 (4)

这里，𝑝𝑖、𝑀_𝑎𝑣𝑎𝑙、𝑣_𝐼/𝑂 和 𝑣_𝑟𝑒𝑐 是我们可调整以改善启动性能的设计变量。我们定义可行设计空间 F 为：

F = {(𝑝𝑖, 𝑀_𝑎𝑣𝑎𝑙, 𝑣_𝐼/𝑂, 𝑣_𝑟𝑒𝑐) | C1, C2} (5)
C1: 𝑀_𝑠𝑦𝑠 + 𝑀_𝑎𝑣𝑎𝑙 + ∑︁ 𝑝𝑖 + ∑︁ 𝑚𝑗 ≤ 𝑀, (6)
𝑖∈I 𝑗∈J
为了避免过度内存使用，我们必须谨慎决定  
C2：𝑇𝑖 + 𝑇𝑖 (𝑝𝑖 , 𝑀 𝑎𝑣𝑎𝑙 ) ≤ 1秒，∀ 𝑖 ∈ 应用集合 J。 (7)  
何时（时机）、预加载哪些文件（内容）以及如何预加载（调整 I/O 块大小）。通过调整这三个维度，我们可以  
将 I/O 与空闲时段重叠。  
合并后的 I/O 与分配延迟为：  

𝑀𝑖  
𝑓 𝑖𝑙𝑒  
− 𝑝𝑖 𝑀𝑎𝑥 {(𝑀𝑖𝑠𝑢𝑚 − 𝑀 𝑎𝑣𝑎𝑙 ), 0}  
𝑎𝑣𝑎𝑙  
𝑇𝑖 (𝑝𝑖 , 𝑀 )= + (8)  
𝑣 𝐼 /𝑂 𝑣𝑟𝑒𝑐  

现有方法的局限性。先前的工作难以在启动速度与内存效率之间取得平衡。首先，启动前的预加载会提前加载所有必需文件[13, 31, 47]，虽然消除了 I/O 延迟，但会导致高内存占用，这在移动设备上通常不可接受。例如，如图 10a 所示，仅预加载三个流行应用——如 PUBG（0.5 GB）、原神（0.43 GB）和 Gemini（1.8 GB）——就需要约 3 GB 内存，而 Pixel 8 手机  


![图 10](articles/a43/images/a43-002.png)


[来源页 7]  
AppFlow：面向移动与车载系统大型应用冷启动的内存调度  MobiCom '26，2026 年 10 月 26–30 日，美国德克萨斯州奥斯汀  

随着内存受限设备上 GB 级应用的普及趋势（见第 2.1.1 节），C1 严格限制了 𝑝𝑖 和 𝑀 𝑎𝑣𝑎𝑙。确保 J 中每个正在运行的应用在这些严格内存限制（C2）下满足亚秒级启动边界，使得对 𝑀 𝑎𝑣𝑎𝑙、𝑣 𝐼 /𝑂 和 𝑣 𝑟𝑒𝑐 的交互式调优变得极具挑战性。
在有限的内存预算下，它预加载所有小文件（<𝑠𝑖，由每个应用 𝑖 决定）以及大文件中频繁访问的热段。这些文件增加的内存开销极小，但能消除高频 I/O 停顿。

• 启动期间，以吞吐量优先。一旦应用启动，该阶段会使用大块大小（≥ 𝑠𝑖）积极加载大文件，以最大化大文件的 I/O 吞吐量。然而，与前台 I/O 的重叠带来了新的挑战，即预加载器与应用本身之间的 I/O 争用。为解决此问题，我们将预加载器作为一个独立的低优先级进程运行，确保它永远不会阻塞或延迟前台 I/O 请求。

选择最优的应用特定截止大小 𝑠𝑖（用于区分小文件（< 𝑠𝑖）和大文件）是必要且具有挑战性的。较大的 𝑠𝑖 会增加预加载内存使用，而较小的 𝑠𝑖 会导致太多小文件未被预加载，从而在启动期间限制 I/O。我们将 𝑠𝑖 的选择视为一个离散优化问题：

arg min 𝑇𝑖𝐼/𝑂 = (𝑀𝑖 − 𝑝𝑖) / 𝑣𝑖𝐼/𝑂,  𝑝𝑖 = 𝑃(𝑠𝑖),  𝑣𝑖𝐼/𝑂 = 𝑉(𝑠𝑖)
s.t.  ∑𝑝𝑖 ≤ 𝑀𝑝

其中 𝑃(𝑠𝑖) 是低于 𝑠𝑖 的文件大小（已预加载），𝑉(𝑠𝑖) 是流式传输剩余文件时达到的 I/O 带宽。𝑃 和 𝑉 都随 𝑠𝑖 增大而增大。由于 I/O 块大小是 2 的幂（即 4KB、8KB 等），我们仅在这些离散大小上分析 𝑃 和 𝑉。我们将该选择建模为多选择背包问题：每个应用在预加载预算 𝑀𝑝（设置为 100MB，见第 6.5.1 节）下选择一个预先计算的 𝑠𝑖。该实例很小，可在 <0.1ms 内求解（见第 6.5.3 节）；我们仅在应用的启动配置文件发生变化时（例如，启动了一个 GB 级的大应用）才重新优化 𝑠_i，因此运行时开销可以忽略不计，且配置保持接近最优。

图 10：不同预加载方法的示意图。

通常只为预加载分配不到 1GB 的内存 [29]。其次，启动期间的预加载通过在运行时按需加载文件来节省内存，但当文件访问落后于 CPU 执行时，仍然会遭受 I/O 瓶颈。如图 10b 所示，由于 R2 和 R3 的 I/O 时间较长，计算步骤 C3 和 C4 被显著延迟。

这些局限性要求一种细粒度的方法，使预加载时机与文件特性对齐。实际上，GB 级应用的启动关键文件包括两种类型：i) 小但频繁访问的文件（例如 <128KB），它们贡献的内存开销极小，但如果未尽早预加载，会导致频繁的随机 I/O。ii) 大且 I/O 带宽密集型的文件（例如 ≥128KB），其加载时间取决于 I/O 带宽。预加载它们可以提升性能，但会消耗大量内存。如第 2.2.1 节所述，在 GB 级应用中，小且频繁访问的文件主导了启动 I/O（占 91%），且其占用空间适中（约占总量的 3%；见图 5）。此外，我们发现 I/O

4.2 自适应内存回收器

即使进行了预加载优化，内存可用性不足仍然可能阻塞启动，特别是在系统必须回收内存才能满足新的分配请求时。
大块文件（即≥128KB）使用大块大小进行预取时，带宽可比小块大小快22.8倍（图6）。基于此，为了在不超出内存限制的前提下降低启动延迟，我们引入了一种基于时间分割、文件与应用类型感知的两阶段预加载策略。其核心思想是：在启动前以小块I/O大小预加载I/O频率密集型文件，从而以最小的内存开销减少延迟关键型阻塞；在启动过程中以大的I/O块大小预加载剩余的大文件，从而在时间约束下最大化I/O效率。具体而言，AppFlow采用了两种互补策略：

• 启动前，频率优先。此阶段专注于在移动内存约束下，尽可能多地加载频率密集型小文件，同时避免预加载效率的下降。

为了解决这一问题，该模块将重点转向减少应用的内存分配时间 \(T_{alloc}\)。如第2.1.2节所述，当可用内存 \(M_{aval}\) 充足时，\(T_{alloc}\) 可以忽略不计。当 \(M_{aval}\) 较低时，启动期间的内存分配请求可能会被阻塞，直到系统回收足够的内存。因此，\(T_{alloc}\) 主要由内存回收速度 \(v_{rec}\) 决定。形式上，这可以近似表示为 \(T_{alloc} = \max\left\{\frac{(M_{sum} - M_{aval})}{v_{rec}}, 0\right\}\)。其中，\(M_{sum}\) 是应用在启动期间的总内存需求。

先前技术概述。基于Android/Linux的移动系统（例如智能手机、可穿戴设备、机器人）依赖于

[来源第8页]
MobiCom '26，2026年10月26–30日，美国德克萨斯州奥斯汀  Xiaochen Li, Sicong Liu, Bin Guo, Yu Ouyang, Fengmin Wu, Yuan Xu, and Zhiwen Yu
DRAM `_alloc_pages_nodemask()` 通过一个简单的计数器轮询（例如每 100ms），我们计算 `n_alloc`，即上一个时间间隔内分配的页面数。  
如果满足 `M_aval < M_F` 且 `n_alloc > N_alloc`，我们将该阶段归类为内存敏感阶段。  
其中，`M_F` 是系统特定的阈值，`N_alloc` 设为 12800（见第 6.5.1 节），`M_aval` 是当前空闲 RAM。一旦检测到内存密集型条件，AppFlow 会切换到效率优先模式，该模式仅回收文件支持页（图 11 中的①）。当压力缓解后，它会切换到重新平衡模式，恢复正常的文件页与匿名页回收比例（图 11 中的②）。最后，AppFlow 回退到标准回收方法（图 11 中的③）。这个全自动、多阶段的控制器开销可忽略不计，且无需修改应用，使其适合实际部署。


![图 11](articles/a43/images/a43-003.png)


**表 1：不同 GB 级大型应用的匿名页与文件支持页内存大小（MB）**


![表 1](articles/a43/images/a43-022.png)


| 类型 | 应用 | 匿名页 | 文件页 | 类型 | 应用 | 匿名页 | 文件页 |
|------|------|--------|--------|------|------|--------|--------|
| 多媒体 | Photoshop | 636 | 379 | 端侧 V/LLM | Qwen2.5 | 307 | 1637 |
| 多媒体 | Snow | 679 | 370 | 端侧 V/LLM | Gemma | 710 | 1925 |
| 多媒体 | RedNote | 778 | 403 | 游戏 | PUBG | 636 | 392 |
| 多媒体 | Tiktok | 616 | 434 | 游戏 | Roblox | 856 | 281 |

内核的后台回收线程 kswapd 在 `M_aval` 较低时释放内存，此时应用启动会被阻塞。kswapd 主要针对两种内存页：文件支持页（从 Flash 映射而来）和匿名页（运行时动态生成）。kswapd 在这两种类型之间均匀交替，尝试释放大致平衡的文件支持页和匿名页。然而，我们观察到，由于它们在回收成本上存在根本性的异质性和不对称性（见第 2.2.2 节），在高内存压力下这种做法的效率很低。如图 11 中的③所示，均匀交替回收使得快速的文件支持页回收被慢速的匿名页处理所阻塞。

### 4.2.1 页面类型感知的内存回收

为了提升内存回收效率，我们将文件支持页和匿名页的回收解耦。在冷启动期间，我们首先通过一个简单的计数器轮询 `DRAM _alloc_pages_nodemask()`（例如每 100ms），计算 `n_alloc`，即上一个时间间隔内分配的页面数。  
如果满足 `M_aval < M_F` 且 `n_alloc > N_alloc`，我们将该阶段归类为内存敏感阶段。  
其中，`M_F` 是系统特定的阈值，`N_alloc` 设为 12800（见第 6.5.1 节），`M_aval` 是当前空闲 RAM。一旦检测到内存密集型条件，AppFlow 会切换到效率优先模式，该模式仅回收文件支持页（图 11 中的①）。当压力缓解后，它会切换到重新平衡模式，恢复正常的文件页与匿名页回收比例（图 11 中的②）。最后，AppFlow 回退到标准回收方法（图 11 中的③）。这个全自动、多阶段的控制器开销可忽略不计，且无需修改应用，使其适合实际部署。

### 4.2.2 预加载感知的页面保留

在启动期间仅回收文件支持页可能会在使用前驱逐预加载的数据。为了将这些页面保留在 RAM 中直到应用实际使用它们，我们引入了一种预加载感知的保留策略，该策略对两个预加载阶段区别对待。关键思想是每个预加载阶段有不同的保留需求。启动前获取的文件数量少，只需要短暂的驻留；我们通过每十秒轻触这些页面来保持其活跃，每次扫描耗时约 10 毫秒，仅增加 0.1% 的开销。一旦 GB 级大型应用变为活跃状态，这些页面将从未来的扫描中移除，并可以被回收。相比之下，启动期间获取的文件数量要多得多，使得周期性扫描成本过高。因此，我们在内存回收路径 `shrink_page_list` 中运行一个预加载文件检查。如果某个页面映射到预加载的文件，回收器会跳过它并将其标记为活跃，以避免重新扫描。选择性文件预加载器通过 `/proc` 发布预加载文件列表，并在应用启动完成后清除该列表。结果，预加载的页面会保留在 DRAM 中，直到启动完成。
仅声明文件支持页，可在应用完成后立即释放内存，且不会过早被换出，无需额外 I/O 或 CPU 开销，从而提升 𝑣 rec 并降低分配延迟 𝑇 alloc。然而，我们观察到，由于大多数 GB 级大型应用平均产生的匿名页数量是文件支持页的 1.92 倍（见表 1），仅优先回收文件页会导致回收饥饿，即只有匿名页残留，分配陷入停滞。

因此，我们引入了一种自适应的、基于页面类型的策略，该策略根据运行时压力切换模式：i) 在高压力阶段（例如冷启动），AppFlow 仅回收文件支持页以获得最大速度；ii) 否则，回收匿名页以提前清理代价高昂的区域，应对未来的突发需求。关键挑战在于，无需应用修改或开发者输入即可检测到高压力窗口。

我们利用内核的页面分配率作为一个有效、低开销且与应用无关的信号。通过检测该信号，AppFlow 能够识别高压力窗口。

[来源页 9]
AppFlow：移动与车载系统上大型应用冷启动的内存调度  MobiCom '26，2026 年 10 月 26–30 日，美国德克萨斯州奥斯汀

算法 1 展示了该流程。每 100 毫秒，AppFlow 读取 𝑛 alloc 和 𝑀 𝑎𝑣𝑎𝑙，然后选择仅文件页回收或完全回收策略（第 4 行）。在文件支持页回收期间，AppFlow 避免回收预加载的页面（第 5 行）。一旦文件支持页回收完成，将调用匿名页回收器以重新平衡页面类型比例（第 6 行）。正如我们将在第 6.4.2 节中展示的，这种自适应方案能够实现快速内存回收和平衡的长期回收，防止匿名页堆积并避免饥饿，从而减少启动延迟和冷启动的频率。

4.3  上下文感知的进程杀手

即使采用了自适应页面回收（第 4.2 节），当系统中仅剩匿名页时，有时仍不得不诉诸进程杀死。

算法 1 自适应内存回收器

1: 初始化：阈值 𝑀𝐹, 𝑁 alloc；每 100 毫秒更新
2: 背景膨胀与短期近因。具体来说，我们发现长时间运行的应用（例如社交媒体应用）其内存占用相比基线状态（即启动后立即、任何运行时缓存之前的最小内存使用量）增长 30∼50%，但在重新启动时会恢复到基线状态，因为进程会清除所有累积的缓存和临时分配。通过利用这种膨胀与重置现象，AppFlow 优先从这些应用中回收内存，以获取大量且可靠的内存。相反，最近使用的应用具有高重用概率和较高的内存占用。与其根据启发式规则杀死它们，不如推迟终止，以避免大的内存分配。

更差情况  更好情况

内存占用
可用内存  当前
内存占用  
当前由重新启动带来的内存占用。如图 12b 所示，AppFlow  
可用内存  
根据净释放内存指标 Δ𝑀 = 𝑀 当前 −  
低内存杀死  𝑀 重新启动 来排序杀死操作，确保每次杀死都能最大化持久内存回  
重新启动  低内存杀死  
重新启动  
收，同时不惩罚稳定应用。对于近期应用，它  
应用运行时间  应用运行时间  
切换到基于近期性的延迟处理，将预加载与回收空闲阶段重叠。  
(a) 杀死近期使用应用  (b) 杀死长期运行应用  
正如我们将在第 6.4.2 节中展示的，  
图 12：不同杀死方法的示意图。  
这种两阶段策略减少了 30% 的杀死事件，在激进的内存回收与无缝交互之间取得平衡。
仅剩匿名页面。两种常见场景会导致有问题的匿名页面主导地位，迫使系统采用低效的回退方案。


![图 12](articles/a43/images/a43-004.png)


• 突发分配。在大量、重复的分配过程中（例如，LLM 推理），系统会推迟匿名页面的写入（比丢弃文件页慢 5 倍），导致匿名页面累积。在我们对三类应用轨迹的分析中（第 4.2 节），匿名页与文件页的峰值比例为 1.92:1，这耗尽了文件页，只剩下匿名页可供回收。
• 回收容量限制。匿名页面回收本身存在上限，要么受限于交换分区大小（例如，Pixel 8 上的 2GB），要么受限于 zRAM 容量（DRAM 的 25∼30%）。一旦达到此上限，匿名页面回收就会停滞，系统会回退到丢弃文件页，直至文件页耗尽并触发进程杀死。

这些场景是不可避免的，因为匿名页面会随着应用活动而增长。因此，一个智能的杀手必须同时考虑当前的页面类型失衡和回收容量限制，以避免不必要的终止，并保持性能和稳定性。

内核 LMK 的局限性。当仅剩匿名页面时，Android/Linux 会调用低内存杀手（LMK），按后台到前台顺序终止应用。如第 2.2.3 节所述，每次杀死都会强制进行一次完整的冷启动，对于像 PUBG [32] 这样的应用，通常需要超过 2 秒，然后立即重新产生内存压力（例如，释放 1200MB，但重新启动时需要 1100MB，如图 12a 所示），使系统陷入杀死-重启循环。这是因为 LMK 的盲目选择忽略了应用的重新启动成本、重新访问可能性以及净内存收益。

[来源页 10]
MobiCom '26, 2026 年 10 月 26–30 日，美国德克萨斯州奥斯汀  李晓晨，刘思聪，郭斌，欧阳宇，吴凤敏，徐源，和於志文

5 实现

我们在 Android（最广泛使用的移动操作系统之一）上实现了 AppFlow。Android 操作系统通常分为三层：应用层、Android 框架和 Linux 内核。AppFlow 是一种跨越 Android 框架和 Linux 内核的内存管理机制。它不对应用层进行任何修改，使得 GB 级应用无需任何代码更改即可受益于其加速。具体来说，选择性文件预加载器和上下文感知进程杀手修改了 1,672 行 Android 框架代码以控制预加载和进程杀死，而自适应内存回收器修改了 1,107 行 Linux 内核代码以管理内存回收。由于自适应内存回收器必须避免回收由选择性文件预加载器预加载的文件，这两个模块通过 /proc 文件系统进行通信。

6 实验

6.1 实验设置

平台。我们在两款商用智能手机（Google Pixel 7 和 Pixel 8）以及一个由树莓派 4B 处理计算的车载系统上原型实现了 AppFlow，所有设备均运行最新的 Android 15 操作系统 [9]。为了模拟内存受限的低端移动设备，我们通过修改 arm64_memblock_init() 将两款智能手机的可见 DRAM 分别调整为 6GB 和 8GB。车载系统的默认 DRAM 为 4GB。

任务和工作负载。我们使用真实的 100 天轨迹和模拟工作负载来评估 AppFlow。真实的 100 天数据集 AppFlow-100D 涵盖了工作日，

Android 操作系统  Acclaim  Paralfetch  Acclaim+Paralfetch  AppFlow

2500  低工作负载
启动时间（毫秒）
覆盖了周末和节假日，涉及超过60个应用（例如TikTok、WhatsApp、相机）以及10000多次多任务切换，从而代表了典型用户负载。为了收集AppFlow-100D，我们开发了一个在后台持续运行的无头Android应用。它利用UsageStatsManager记录应用使用序列，持续100天后自动终止，并提供一个面向用户的仪表盘，允许参与者在上传前查看记录。严格隐私保护措施已实施：数据在本地最小化，仅保留元数据（包名、时间戳、内存状态），同时严格排除所有个人身份信息和应用内容。数据收集完成后，我们在同一设备上回放应用切换记录以评估AppFlow。模拟负载包括数个GB级应用（例如Gemma、TikTok、Roblox等）和15个低内存应用（例如ChatGPT、Instagram、Zoom等）。在每次测试中，选择一个GB级应用在三种场景下进行冷启动：（i）五个低内存应用（低负载），（ii）十五个低内存应用（中负载），以及（iii）十五个低内存应用加上一个GB级应用（高负载）。

启动时间（毫秒）
低负载
中负载
高负载
（a）在Pixel8-8GB上：低、中、高负载

启动时间（毫秒）
低负载
中负载
高负载
（b）在Pixel8-8GB上：低、中、高负载
两个GB级应用（高负载）。为确保背景工作负载的一致性，我们首先终止所有后台应用并清除文件缓存。接着，我们使用自动化脚本启动负载生成应用并将其置于后台。负载建立后，我们执行`am start -W`命令启动目标应用并测量其启动时间。

**基线方案。** 为确保评估的全面性和公平性，我们选取了四种代表性基线方案，覆盖预加载与回收策略的设计空间：

*   **Android OS [9]**：不进行任何预加载的内存回收方案。这提供了基础的系统基线。
*   **Paralfetch [33]**：一种最先进的预加载方法，通过调度I/O序列将小块合并为大块来提升启动速度。
*   **Acclaim [26]**：一种最先进的回收方法，通过增大批处理大小来加速内存回收，从而减少高负载条件下冷启动的频率和延迟。
*   **Acclaim + Paralfetch**：结合上述两种最先进技术。据我们所知，目前尚无联合优化方案，此基线展示了简单组合的局限性。

**评估指标。** 我们使用以下指标评估AppFlow：(i) 用户感知指标，即通过adb命令[8]捕获的GB级应用冷启动延迟和频率；(ii) 中间指标，即通过logcat[10]或内核钩子获取的I/O吞吐量和内存压力事件（直接回收、LMK），以同时捕获用户体验和系统行为。

### 6.2 GB级应用冷启动性能

我们在两种配置（即6GB和8GB内存限制的Google Pixel 8设备）上，针对三种工作负载（即第6.1节所述的低、中、高负载），测试了八款GB级应用（包括基于LLM的Qwen2.5-2.0GB、基于VLM的Gemma-2.6GB、TikTok-1.1GB、Snow-1.1GB、PUBG-1.2GB等）在四种基线方案和AppFlow下的冷启动时间。图13展示了结果。首先，在所有设备配置、工作负载和GB级应用下，AppFlow的平均冷启动延迟比原生Android缩短33.7%至43.6%。其次，即使在低负载下，AppFlow也优于最先进的预加载基线Paralfetch，通过为GB级启动维持更高的I/O吞吐量，平均降低冷启动延迟29.2%，如图13a所示。第三，AppFlow在内存压力下仍保持优势，在内存受限的Pixel 8（6GB）高负载场景下，启动延迟降低高达57%（图13b）。第四，简单地将预加载与回收结合可能导致性能下降；例如，Paralfetch + Acclaim使Gemma的启动速度比


![图 13](articles/a43/images/a43-005.png)


[来源页 11]
AppFlow：面向移动与车载系统大型应用冷启动的内存调度  MobiCom '26，2026年10月26-30日，美国德克萨斯州奥斯汀

  Android OS  Acclaim  Paralfetch  Acclaim+Paralfetch  AppFlow  Android OS  Acclaim  AppFlow
  冷重启次数  重启时间  直接回收次数  LMK次数  平均启动时间


  启动时间 (ms)
  冷重启
  800

  平均重启

  直接回收次数  LMK次数
  10
  600  200
  100  1000
  次数  时间 (ms)
  400
  5
  200
  100
  0  0
  0  0
  Pixel 7 (6G)  Pixel 7 (8G)  Pixel 7 (6G)  Pixel 7 (8G)  0  0  0
图14：17个应用的多任务性能：冷启动重载次数（左）与平均重载时间（右）。


![图 14](articles/a43/images/a43-006.png)


图16：内存压力缓解对比：内核直接回收次数（左）、LMK事件数（中）与平均启动延迟（右）。


![图 16](articles/a43/images/a43-008.png)


I/O吞吐量（MB/s）
  游戏：PUBG  1500  多媒体：TikTok  2000  本地大模型：Qwen 2.5
  600
  1000
  Android OS  w/ AMR  w/ SFP  w/ CPK  AppFlow
  400
  1000  GB级应用启动时间  冷启动重载次数

  启动时间（毫秒）
  AppFlow：972毫秒  AppFlow：794毫秒  AppFlow：717毫秒

  冷启动重载
  200  Paralfetch：1432毫秒
  500  Paralfetch：946毫秒  Paralfetch：1510毫秒
  10
  0
  Android OS：1689毫秒
  0
  Android OS：1126毫秒
  0
  Android OS：2027毫秒
  1000
  次数
  0  600  1200  1850  0  450  900  1350  0  700  1400  2150
  时间（毫秒）  时间（毫秒）  时间（毫秒）  5

  0  0
图15：三个GB级大型应用（从左至右：PUBG、TikTok、Qwen 2.5）的I/O吞吐量与冷启动延迟。


![图 15](articles/a43/images/a43-007.png)


图17：消融实验：GB级大型应用启动时间（左）与冷启动重载次数（右）。
6.4 理解性能提升


![图 17](articles/a43/images/a43-009.png)


6.4.1 GB级应用启动期间的I/O吞吐量。我们在Google Pixel 8（8GB）设备上，于低工作负载下测量了GB级冷启动过程中的I/O吞吐量，以说明选择性文件预加载器如何加速冷启动（图15）。AppFlow通过一种两阶段、感知文件与应用特性的预加载策略，超越了Android OS [9]和Paralfetch [33]：在启动前预取小文件以减少阻塞，同时在启动过程中以更大的块流式加载大文件，从而最大化I/O效率。在Qwen2.5应用中，其吞吐量分别达到1.92倍和1.58倍，使得各类GB级大型应用的启动速度提升29.4%至64.6%。总结：通过将预加载与文件访问模式对齐，AppFlow为可扩展的冷启动加速提供了一条原则性路径。

6.4.2 GB级应用启动期间的内存回收效率。为了评估AppFlow如何缓解内存压力，我们在Google Pixel 8（6GB）设备上，于高工作负载下测量了GB级应用启动过程中的内核直接回收（DR）、低内存终止（LMK）事件以及平均启动延迟（图16）。与Android OS相比，AppFlow将内核直接回收次数减少了67.9%，从而减少了分配停滞和启动延迟；同时将LMK事件降低了33.7%，使得更多后台应用得以存活。这些收益源于其自适应内存回收器，该回收器通过选择性定位页面来加速回收；以及其上下文感知应用终止器，通过优先终止内存密集型应用来防止重复的LMK事件。总结：通过将细粒度回收与智能应用终止相结合，AppFlow将内存压力转化为高效的资源管理，在GB级工作负载下保持了系统响应能力。

6.3 多任务性能

我们通过在高工作负载下（见第6.1节）对比AppFlow与Android OS [9]、Paralfetch [33]以及Paralfetch+Acclaim在Pixel 7（6/8 GB）上的表现，测试了多任务性能。两个GB级应用（即TikTok-1.1GB、Snow-1.1GB）和15个低内存应用各启动两次，以模拟从其他应用进行多任务切换的场景；在第二次运行时，我们测量了平均重启动延迟和冷重启动次数。图14展示了结果。首先，与Android OS相比，AppFlow通过在应用和页面两个层面快速释放内存，保留了1.85倍更多的后台应用（即从7/17提升至13/17），并将平均启动时间减少了37.6%，从而避免了频繁的LMK事件。其次，AppFlow防止了预加载性能的退化：在Pixel 7（6GB）上，Paralfetch导致的冷重启动次数比Android OS多20%，而AppFlow则减少了60%。这源于预加载引发的内存压力，该压力触发了过度的应用终止。第三，与Paralfetch+Acclaim相比，AppFlow通过保护预加载页面并确保回收的页面不太可能被重新加载，使冷启动次数减少了42.8%。总结：AppFlow在高内存压力下维持了多任务响应能力，减少了重启动开销。

总结。AppFlow在各类设备、工作负载和应用规模下均实现了最低的冷启动延迟，同时避免了简单基线组合的缺陷，展示了其在真实移动系统中的鲁棒性和适用性。

单独使用Paralfetch时，以及在高工作负载下单独使用Acclaim时，性能提升分别为4.8%。AppFlow通过保护预加载页面缓解了这一问题，实现了比两者组合快56.7%的启动速度。

[来源页 12]
MobiCom '26, 2026年10月26–30日，美国德克萨斯州奥斯汀 李晓晨，刘思聪，郭斌，欧阳宇，吴凤民，徐源，于志文

  1200  1500

启动时间（毫秒） 启动时间（毫秒）
  Android OS  AppFlow
启动时间（毫秒）
  1250  Android 15
  1000
  Linux 内核 5.10
  1000  DRAM：4GB  10000
  800  Raspberry Pi 4B

  50MB  100MB  200MB
  750
  6400  12800  25600
  5000

  (a) 预加载大小 𝑀 𝑝  (b) 分配阈值 𝑁 𝑎𝑙𝑙𝑜𝑐  0
  联系人  地图  Spotify  TikTok  Audible

  (a) 车载测试平台  (b) 应用启动性能
  图 18：AppFlow 中超参数的影响。
  Android（非 GB 级）  Android（GB 级）  AppFlow（非 GB 级）  AppFlow（GB 级）
  图 20：AppFlow 的车载性能。


![图 18](articles/a43/images/a43-010.png)



![图 20](articles/a43/images/a43-013.png)



  冷启动次数
  最慢的 5%
  40  Android 延迟  1500

  30  1250
  AppFlow 延迟


  启动时间（毫秒）
  20  1000
  Android 操作系统  AppFlow
  10  750


  后台应用
  文本到文本  图像到文本  文本到图像
  0
  1  2  3  4  5  6  7  8  9  10  11  12  13  14  15
  500  10  9  9
  8
  周


  被 AGI 应用杀死
  3
  1
 图 19：AppFlow 在 100 天测试中的性能。  0
  0 文本到文本  图像到文本  文本到图像
(a) 设备端 AGI    (b) 并发性能  
6.5 微基准测试  
6.5.1 消融实验。我们在 Pixel 8 (6GB) 上评估了 AppFlow 的每个模块，以量化其对冷启动和多任务处理性能的贡献（图 17）。首先，与 Android 操作系统相比，自适应内存回收器 (AMR) 将冷启动次数减少了 60%，尽管启动时间仅下降了 14.7%。其次，选择性文件预加载器 (SFP) 将启动时间缩短了 26.1%，但由于增加了内存压力，冷启动次数增加了 30%。第三，上下文感知进程杀手 (CPK) 通过终止内存密集型进程以防止反复被杀，将冷启动次数降低了 30%。第四，当这三个模块集成在一起时，它们相互补充，在维持 1.85 倍后台应用数量的同时，将冷启动延迟降低了 40.8%。  
6.5.2 超参数设置。我们探索了 AppFlow 中不同的超参数设置。首先，启动前大小 \(M_p\)。这控制了启动前预加载的数据量（第 4.1 节）。如图 18a 所示，\(M_p = 100\) MB 达到了最佳平衡。较小的值无法覆盖关键的小文件（慢 6.5%），而较大的值会浪费内存并增加启动时间的方差。其次，分配阈值 \(N_{alloc}\)。它决定了自适应内存回收器的触发时机（第 4.2 节）。如图 18b 所示，\(N_{alloc} = 12800\) 产生了最佳结果；较大的阈值会延迟回收，并导致启动期间速度下降高达 19.9%。  


![图 19](articles/a43/images/a43-011.png)


6.5.3 额外开销分析。尽管有诸多好处，AppFlow 引入了两种额外开销，即用于启动前预加载的内存和用于计算预加载大小的 CPU 时间。首先，内存。预加载上限为 100 MB（在 4 GB 设备上小于 DRAM 的 5%），并且这些页面在内存压力下会被回收，因此不会影响性能。其次，CPU 时间。预加载大小计算是轻量级的（每次启动 <1 毫秒），并且与 I/O 操作重叠，因此对启动延迟的影响可以忽略不计。  

图 21：AGI 工作负载下的性能。  
6.6 案例研究  
为了验证 AppFlow 的实用性和通用性，我们在不同场景下进行了真实世界的案例研究。  
100 天多任务处理。在日常使用中，用户习惯性地在社交、生产力和媒体应用之间每天切换数十次，这造成了持续的内存压力，启动延迟的每一秒都会影响感知到的响应速度。为了捕捉这一点，我们在 Google Pixel 8 (8G) 上测试了 60 多个真实应用启动的 100 天轨迹，比较了 Android 操作系统和 AppFlow。如图 19 所示，GB 级应用占用户经历的所有冷启动的 75.7%。AppFlow 将平均冷启动延迟降低了 23%，并将 GB 级冷重启次数减少了 31.6%，展示了 AppFlow 在日常多任务处理中持续、长期的收益。例如，在第三周，当用户正在进行旅行规划任务时，Android 系统触发了 TikTok 和 Rednote 的冷启动，导致频繁卡顿。相比之下，使用 AppFlow，这些应用是热启动的，确保了流畅的用户体验。  
车载系统。当驾驶员启动汽车时，信息娱乐系统随点火启动，清除所有进程，并强制导航或音乐等应用冷启动，使得冷启动延迟直接可感知。我们在比亚迪海豹汽车上部署了最新的 Android OS 15 和 AppFlow，该车配备了一个 4 GB 内存的 Raspberry Pi 4B（比典型智能手机小），由车辆点火直接供电（图 20a），确保每次启动都是真正的冷启动。然后我们测量了五个流行应用的冷启动延迟，例如 TikTok-1.1GB [42]（图 20b）。
仅在GB级大型应用状态变更时才会触发（间隔数分钟）；即便同时运行60个应用，计算耗时仍低于0.1毫秒，在实际场景中同样可忽略不计。


![图 21](articles/a43/images/a43-014.png)


与Android原生系统相比，AppFlow将冷启动延迟降低了53.4%（从4.3秒降至2.0秒）。这充分证明了在资源受限的汽车环境中，该方案具有显著优势。

[来源页 13]
AppFlow：面向移动与车载系统大型应用冷启动的内存调度方案  MobiCom '26，2026年10月26–30日，美国德克萨斯州奥斯汀
系统响应能力直接影响用户体验画像。AppFlow 采用按需启动策略，但更进一步：它选择性预加载文件以在适度内存开销下提升启动速度，同时与内存回收机制无缝协作。

7.3 移动内存回收
当空闲 RAM 低于阈值时触发内存回收[35]。先前工作遵循两个方向：决定回收什么/何时回收（例如 Acclaim [26] 优先回收后台应用[12, 48]）以及缩短回收耗时（例如 SWAM 在 DRAM 中压缩页面而非写入闪存[14, 24, 29]）。我们的工作则聚焦于预加载感知的目标选择，因为驱逐错误页面会抵消预加载的收益。

8 结论
为应对受限内存和 I/O 环境下 GB 级大型移动应用日益增长的冷启动延迟，AppFlow 旨在保证前台和后台启动均在 1 秒内完成。它通过三个协调模块实现这一目标：面向延迟关键文件的**选择性文件预加载器**、保护预加载数据的**自适应内存回收器**，以及**上下文感知应用杀手**。三者协同减少卡顿、高效回收内存并维持多任务能力。评估表明，AppFlow 显著降低冷启动延迟，即使在重负载下也能将重启动控制在 1 秒内。在 100 天日常追踪、车载系统及新兴端侧 AGI 场景中，AppFlow 持续降低延迟并防止冷重启动，展现出在多样化真实场景中的鲁棒性。虽然 AppFlow 对小型、低 I/O 应用（如日历）的增益有限，但未引入回归。未来，端侧应用（尤其是本地 AI 代理）将持续增长。
稀缺的 I/O 和内存资源 [6, 40]。AppFlow 是首个在 DRAM 容量因价格上涨而受限的情况下，能够加速 GB 级冷启动并同时保留后台存活性的方案，其核心在于紧密耦合预加载、回收和应用杀死机制。在此场景下，AppFlow 能够很好地应对日益突出的 I/O 延迟瓶颈。未来工作中，我们将引入用户行为预测，将预加载和回收从应用级细化到活动级，从而进一步加速启动。

7.2 移动设备上的预加载

根据预加载时机，预加载可分为启动前预加载 [20, 21, 31] 和启动中预加载 [6, 16, 33] 两类。启动前方案会预测用户下一个将打开的应用，并将其工作集预置到 RAM 中 [20, 21, 31]。例如，MAPLE [17] 利用用户上下文提示大语言模型进行预测，但其 52% 的命中率意味着每次预测失败都会浪费数百兆字节内存，且冷启动延迟毫无改善，这对于 GB 级大型应用而言是不可接受的权衡。启动中方案则完全跳过预测。一旦用户点击图标，这些方案会利用空闲 I/O 带宽流式传输应用所需的页面 [6, 16, 33]。识别这些页面是可靠的，例如 Paralfetch [33] 通过离线方式覆盖了其中 97.2% 的页面。

[来源页 14]

MobiCom '26，2026年10月26–30日，美国德克萨斯州奥斯汀  Xiaochen Li, Sicong Liu, Bin Guo, Yu Ouyang, Fengmin Wu, Yuan Xu, and Zhiwen Yu

9 致谢

本工作得到了国家重点研发计划（No.2024YFB4505502）、国家杰出青年科学基金（62025205）以及国家自然科学基金（62522215, 62532009, 62472354）的部分资助。
参考文献

[1] Android 开源项目. 2025. 低内存杀手守护进程 (Low memory killer daemon). https://source.android.com/docs/core/perf/lmkd 访问日期: 2025-07-25.

[2] AppMagic. 2025. 实时商店排名 - AppMagic. https://appmagic.rocks/top-charts/live-store-rankings 访问日期: 2025-07-27.

[3] BuildFire. 2021. 移动应用下载统计与使用统计 (2025). https://buildfire.com/app-statistics/ 访问日期: 2025-06-29.

[4] CapCut. 2025. CapCut 视频编辑器. https://www.capcut.com/. 访问日期: 2025-07-29.

[5] James Carbone. 2022. DRAM 价格上涨将放缓. 电子采购 (Electronics Sourcing). https://electronics-sourcing.com/2022/05/12/dram-price-increases-will-ease 访问日期: 2025-07-27.

[6] Shaleen Garg, Jian Zhang, Rekha Pitchumani, Manish Parashar, Bing Xie, 和 Sudarsun Kannan. 2024. Crossprefetch: 面向现代存储加速 I/O 预取. 载于第 29 届 ACM 编程语言与操作系统架构支持国际会议论文集, 第 1 卷. 102–116.

[7] Google AI Edge. 2025. Google AI Edge Gallery: 展示设备端 ML/GenAI 用例的图库. https://github.com/google-ai-edge/gallery 访问日期: 2025-07-25.

[8] Google Android 开发者. 2025. Android 调试桥 (adb). https://developer.android.com/tools/adb. 访问日期: 2025-08-01.

[9] Google Android 开发者. 2025. Android15 — 关于 Android 平台版本 15. https://developer.android.com/about/versions/15. 访问日期: 2025-08-01.

[10] Google Android 开发者. 2025. Logcat | Android 开发者. https://developer.android.com/tools/logcat. 访问日期: 2025-08-01.

[11] Mel Gorman. 2004. 理解 Linux 虚拟内存管理器 (Understanding the Linux virtual memory manager). 第 352 卷. Prentice Hall Upper Saddle River.

[12] 移动操作系统. 载于 2020 年 USENIX 年度技术会议 (USENIX ATC 20). 873–887.

[20] Joohyun Lee, Kyunghan Lee, Euijin Jeong, Jaemin Jo, 和 Ness B Shroff. 2016. 移动系统中的上下文感知应用调度: 用户下一步会做什么和不会做什么?. 载于 2016 年 ACM 国际普适与泛在计算联合会议论文集. 1235–1246.

[21] Joohyun Lee, Kyunghan Lee, Euijin Jeong, Jaemin Jo, 和 Ness B Shroff. 2017. CAS: 交互式移动系统中的上下文感知后台应用调度. IEEE 通信领域选题期刊 35, 5 (2017), 1013–1029.

[22] Changlong Li, Zongwei Zhu, Chao Wang, Fangming Liu, Fei Xu, Edwin H-M Sha, 和 Xuehai Zhou. 2025. Archer: 面向移动设备高速响应的基于页面关联规则感知的自适应内存压缩. 载于第 23 届 USENIX 文件与存储技术会议 (FAST 25). 497–511.

[23] Tong Li, Tong Xia, Huandong Wang, Zhen Tu, Sasu Tarkoma, Zhu Han, 和 Pan Hui. 2022. 智能手机应用使用分析: 数据集、方法与应用. IEEE 通信调查与教程 24, 2 (2022), 937–966.

[24] Wentong Li, Li-Pin Chang, Yu Mao, 和 Liang Shi. 2025. PMR: 通过移动设备上的并行内存回收实现快速应用响应. 载于 2025 年 USENIX 年度技术会议 (USENIX ATC 25). 1569–1584.

[25] Wentong Li, Dingcui Yu, Yunpeng Song, Longfei Luo, 和 Liang Shi. 2024. Elasticzram: 重新审视移动设备上用于交换的 zram. 载于第 61 届 ACM/IEEE 设计自动化会议论文集. 1–6.

[26] Yu Liang, Jinheng Li, Rachata Ausavarungnirun, Riwei Pan, Liang Shi, Tei-Wei Kuo, 和 Chun Jason Xue. 2020. Acclaim: 自适应内存回收以改善 Android 系统中的用户体验. 载于 2020 年 USENIX 年度技术会议 (USENIX ATC 20). 873–887.
[12] Weichao Guo, Kang Chen, Huan Feng, Yongwei Wu, Rui Zhang, 和 Weimin Zheng. 2015. *mars*：通过闪存感知页面交换加速移动应用重新启动. *IEEE Trans. Comput.* 65, 3 (2015), 916–928.

[13] Max Hort, Maria Kechagia, Federica Sarro, 和 Mark Harman. 2021. 移动应用性能优化综述. *IEEE Transactions on Software Engineering* 48, 8 (2021), 2879–2904.

[14] Jiacheng Huang, Yunmo Zhang, Junqiao Qiu, Yu Liang, Rachata Ausavarungnirun, Qingan Li, 和 Chun Jason Xue. 2024. 更多应用，更快热启动：通过前后台感知的GC-Swap协同设计实现移动设备上的快速热启动. 收录于 *第29届ACM国际编程语言与操作系统架构支持会议论文集，第3卷*. 654–670.

[15] Francisco Jeronimo. 2025. 全球内存短缺危机：市场分析及其对2026年智能手机和PC市场的潜在影响. https://www.idc.com/resource-center/blog/global-memory-shortage-crisis-market-analysis-and-the-potential-impact-on-the-smartphone-and-pc-markets-in-2026/. IDC博客（市场与趋势），发布于2025-12-18，访问于2026-01-03.

[16] Yongsoo Joo, Junhee Ryu, Sangsoo Park, 和 Kang G Shin. 2011. FAST：在固态硬盘上快速启动应用. 收录于 *第9届USENIX文件与存储技术会议 (FAST 11)*.

[17] Yonchanok Khaokaew, Hao Xue, 和 Flora D Salim. 2024. Maple：利用大型语言模型嵌入进行移动应用预测. *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies* 8, 1 (2024), 1–25.

[18] Sang-Hoon Kim, Jinkyu Jeong, 和 Jin-Soo Kim. 2017. 面向移动系统的应用感知交换. *ACM Transactions on Embedded Computing Systems (TECS)* 16, 5s (2017), 1–19.

[27] Yu Liang, Riwei Pan, Tianyu Ren, Yufei Cui, Rachata Ausavarungnirun, Xianzhang Chen, Changlong Li, Tei-Wei Kuo, 和 Chun Jason Xue. 2022. CacheSifter：筛选缓存文件以提升移动性能与寿命. 收录于 *第20届USENIX文件与存储技术会议 (FAST 22)*. 445–459.

[28] Yu Liang, Aofeng Shen, Chun Jason Xue, Riwei Pan, Haiyu Mao, Nika Mansouri Ghiasi, Qingcai Jiang, Rakesh Nadig, Lei Li, Rachata Ausavarungnirun, 等. 2025. Ariadne：一种热度感知且大小自适应的压缩交换技术，用于移动设备上的快速应用重新启动和降低CPU使用率. 收录于 *2025年IEEE国际高性能计算机体系结构研讨会 (HPCA)*. IEEE, 1588–1602.

[29] Geunsik Lim, Donghyun Kang, MyungJoo Ham, 和 Young Ik Eom. 2023. Swam：重新审视交换与OOM Killer以改善移动设备上的应用响应性. 收录于 *第29届年度国际移动计算与网络会议论文集*. 1–15.

[30] Jakob Nielsen. 1994. *可用性工程*. Morgan Kaufmann.

[31] Abhinav Parate, Matthias Böhmer, David Chu, Deepak Ganesan, 和 Benjamin M Marlin. 2013. 面向移动电话上更快应用访问的实用预测与预取. 收录于 *2013年ACM国际普适计算联合会议论文集*. 275–284.

[32] PUBG Corporation. [n. d.]. PUBG Mobile 官方网站. https://www.pubgmobile.com/en-US/home.shtml. 访问于：2025-08-05.

[33] Junhee Ryu, Dongeun Lee, Kang G Shin, 和 Kyungtae Kang. 2023. 个人计算/通信设备上的快速应用启动. 收录于 *第21届USENIX文件与存储技术会议 (FAST 23)*. 425–440.
[19] Niel Lebeck, Arvind Krishnamurthy, Henry M Levy, and Irene Zhang.  [34] Andrew Sanders. 2016. An introduction to Unreal engine 4. AK Pe-
  2020. End the senseless killing: Improving memory management for  ters/CRC Press.

[来源页 15]
AppFlow: 面向移动与车载系统大型应用冷启动的内存调度  MobiCom '26, 2026年10月26–30日, 美国德克萨斯州奥斯汀


[35] Mohit Saxena and Michael M Swift. 2010. {FlashVM}: Virtual Memory  information retrieval. 2357–2366.
  Management on Flash. 收录于 2010 USENIX Annual Technical Conference  [42] TikTok. 2025. TikTok - Make Your Day. https://www.tiktok.com/
  (USENIX ATC 10).  访问日期: 2025-07-25.
[36] Zhihao Shen, Kang Yang, Wan Du, Xi Zhao, and Jianhua Zou. 2019.  [43] TrendForce. 2025. DRAM spot price trends. TrendForce DRAM Price
  DeepAPP: A deep reinforcement learning framework for mobile apTrends (DRAM Spot Price). https://www.trendforce.com/price/dram/
  plication usage prediction. 收录于 Proceedings of the 17th Conference on  dram_spot 最后更新: 2025-07-25 访问日期: 2025-07-27.
  Embedded Networked Sensor Systems. 153–165.  [44] u/DeckerSU 等人. 2019. What normal memory footprint for
[37] ShiftHackZ. 2025. Stable-Diffusion-Android: Stable Diffusion AI Client  an Android app? https://www.reddit.com/r/androiddev/comments/
  (Android). https://github.com/ShiftHackZ/Stable-Diffusion-Android.  atfccg/what_normal_memory_footprint_for_an_android_app/ 访
  访问日期: 2025-09-01.  问日期: 2025-07-27.
[38] Choonsung Shin, Jin-Hyuk Hong, and Anind K Dey. 2012. Under-  [45] Whitespace Global. 2025. Collective AI: Secure Offline AI Assistant.
  standing and prediction of mobile application usage for smart phones.  Apple App Store (US). https://apps.apple.com/us/app/collective-ai/
  收录于 proceedings of the 2012 ACM conference on ubiquitous computing.  id6608983600 版本 1.3.0 (2025-10-02). 访问日期: 2026-01-13.
  173–182.  [46] Wikipedia contributors. 2025. Android version history – Wikipedia.
[39] Hadlee Simons. 2025. How much RAM does your phone really need in  https://en.wikipedia.org/wiki/Android_version_history. https://en.
  2025? https://www.androidauthority.com/how-much-ram-do-i-needwikipedia.org/wiki/Android_version_history 访问日期: 2025-07-27.
  phone-3086661/. 访问日期: 2025-07-27.  [47] Tingxin Yan, David Chu, Deepak Ganesan, Aman Kansal, and Jie Liu.
[40] Sam Son, Seung Yul Lee, Yunho Jin, Jonghyun Bae, Jinkyu Jeong,  2012. Fast app launching for mobile devices using predictive user
  Tae Jun Ham, Jae W Lee, and Hongil Yoon. 2021. {ASAP}: Fast mobile  context. 收录于 Proceedings of the 10th international conference on Mobile
  application switch via adaptive prepaging. 收录于 2021 USENIX Annual  systems, applications, and services. 113–126.
  Technical Conference (USENIX ATC 21). 365–380.  [48] Xiao Zhu, Duo Liu, Kan Zhong, Jinting Ren, and Tao Li. 2017.
[41] Yuan Tian, Ke Zhou, Mounia Lalmas, and Dan Pelleg. 2020. IdentifySmartSwap: High-performance and user experience friendly swapping
  ing tasks from mobile app usage patterns. 收录于 Proceedings of the 43rd  in mobile systems. 收录于 Proceedings of the 54th Annual Design Automation
  international ACM SIGIR conference on research and development in  Conference 2017. 1–6.

## 参考文献（原文完整列表，编者补入）

> 以下为原文书目，保留英文原样，供核对引用；译文中的选录书目不作删改。

[1] Android Open Source Project. 2025. Low memory killer daemon. https://source.android.com/docs/core/perf/lmkd Accessed: 2025-07- 25. [2] AppMagic. 2025. Live Store Rankings - AppMagic. https://appmagic. rocks/top-charts/live-store-rankings. Accessed: 2025-07-27. [3] BuildFire. 2021. Mobile App Download Statistics & Usage Statistics (2025). https://buildfire.com/app-statistics/ Accessed: 2025-06-29. [4] CapCut. 2025. CapCut Video Editor. https://www.capcut.com/. Accessed: 2025-07-29. [5] James Carbone. 2022. DRAM price increases will ease. Electronics Sourcing. https://electronics-sourcing.com/2022/05/12/dram-priceincreases-will-ease Accessed: 2025-07-27. [6] Shaleen Garg, Jian Zhang, Rekha Pitchumani, Manish Parashar, Bing Xie, and Sudarsun Kannan. 2024. Crossprefetch: Accelerating i/o prefetching for modern storage. In Proceedings of the 29th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 1. 102–116. [7] Google AI Edge. 2025. Google AI Edge Gallery: A gallery that showcases on-device ML/GenAI use cases. https://github.com/google-aiedge/gallery Accessed: 2025-07-25. [8] Google Android Developers. 2025. Android Debug Bridge (adb). https: //developer.android.com/tools/adb. Accessed: 2025-08-01. [9] Google Android Developers. 2025. Android15 — About the Android platform version 15. https://developer.android.com/about/versions/15. Accessed: 2025-08-01. [10] Google Android Developers. 2025. Logcat | Android Developers. https: //developer.android.com/tools/logcat. Accessed: 2025-08-01. [11] Mel Gorman. 2004. Understanding the Linux virtual memory manager. Vol. 352. Prentice Hall Upper Saddle River. [12] Weichao Guo, Kang Chen, Huan Feng, Yongwei Wu, Rui Zhang, and Weimin Zheng. 2015. 𝑚𝑎𝑟𝑠: Mobile application relaunching speed-up through flash-aware page swapping. IEEE Trans. Comput. 65, 3 (2015), 916–928. [13] Max Hort, Maria Kechagia, Federica Sarro, and Mark Harman. 2021. A survey of performance optimization for mobile applications. IEEE Transactions on Software Engineering 48, 8 (2021), 2879–2904. [14] Jiacheng Huang, Yunmo Zhang, Junqiao Qiu, Yu Liang, Rachata Ausavarungnirun, Qingan Li, and Chun Jason Xue. 2024. More Apps, Faster Hot-Launch on Mobile Devices via Fore/Background-aware GC-Swap Co-design. In Proceedings of the 29th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 3. 654–670. [15] Francisco Jeronimo. 2025. Global Memory Shortage Crisis: Market Analysis and the Potential Impact on the Smartphone and PC Markets in 2026. https://www.idc.com/resource-center/blog/global-memoryshortage-crisis-market-analysis-and-the-potential-impact-on-thesmartphone-and-pc-markets-in-2026/. IDC Blog (Markets and Trends), published 2025-12-18, accessed 2026-01-03. [16] Yongsoo Joo, Junhee Ryu, Sangsoo Park, and Kang G Shin. 2011. {FAST}: Quick application launch on {Solid-State} drives. In 9th USENIX Conference on File and Storage Technologies (FAST 11). [17] Yonchanok Khaokaew, Hao Xue, and Flora D Salim. 2024. Maple: Mobile app prediction leveraging large language model embeddings. Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies 8, 1 (2024), 1–25. [18] Sang-Hoon Kim, Jinkyu Jeong, and Jin-Soo Kim. 2017. Applicationaware swapping for mobile systems. ACM Transactions on Embedded Computing Systems (TECS) 16, 5s (2017), 1–19. [19] Niel Lebeck, Arvind Krishnamurthy, Henry M Levy, and Irene Zhang. 2020. End the senseless killing: Improving memory management for

mobile operating systems. In 2020 USENIX Annual Technical Conference (USENIX ATC 20). 873–887. [20] Joohyun Lee, Kyunghan Lee, Euijin Jeong, Jaemin Jo, and Ness B Shroff. 2016. Context-aware application scheduling in mobile systems: What will users do and not do next?. In Proceedings of the 2016 ACM International Joint Conference on Pervasive and Ubiquitous Computing. 1235–1246. [21] Joohyun Lee, Kyunghan Lee, Euijin Jeong, Jaemin Jo, and Ness B Shroff. 2017. CAS: Context-aware background application scheduling in interactive mobile systems. IEEE Journal on Selected Areas in Communications 35, 5 (2017), 1013–1029. [22] Changlong Li, Zongwei Zhu, Chao Wang, Fangming Liu, Fei Xu, Edwin H-M Sha, and Xuehai Zhou. 2025. Archer: Adaptive Memory Compression with {Page-Association-Rule} Awareness for {High-Speed} Response of Mobile Devices. In 23rd USENIX Conference on File and Storage Technologies (FAST 25). 497–511. [23] Tong Li, Tong Xia, Huandong Wang, Zhen Tu, Sasu Tarkoma, Zhu Han, and Pan Hui. 2022. Smartphone app usage analysis: datasets, methods, and applications. IEEE Communications Surveys & Tutorials 24, 2 (2022), 937–966. [24] Wentong Li, Li-Pin Chang, Yu Mao, and Liang Shi. 2025. {PMR}: Fast Application Response via Parallel Memory Reclaim on Mobile Devices. In 2025 USENIX Annual Technical Conference (USENIX ATC 25). 1569–1584. [25] Wentong Li, Dingcui Yu, Yunpeng Song, Longfei Luo, and Liang Shi. 2024. Elasticzram: Revisiting zram for swapping on mobile devices. In Proceedings of the 61st ACM/IEEE Design Automation Conference. 1–6. [26] Yu Liang, Jinheng Li, Rachata Ausavarungnirun, Riwei Pan, Liang Shi, Tei-Wei Kuo, and Chun Jason Xue. 2020. Acclaim: Adaptive memory reclaim to improve user experience in android systems. In 2020 USENIX Annual Technical Conference (USENIX ATC 20). 897–910. [27] Yu Liang, Riwei Pan, Tianyu Ren, Yufei Cui, Rachata Ausavarungnirun, Xianzhang Chen, Changlong Li, Tei-Wei Kuo, and Chun Jason Xue. 2022. {CacheSifter}: Sifting cache files for boosted mobile performance and lifetime. In 20th USENIX Conference on File and Storage Technologies (FAST 22). 445–459. [28] Yu Liang, Aofeng Shen, Chun Jason Xue, Riwei Pan, Haiyu Mao, Nika Mansouri Ghiasi, Qingcai Jiang, Rakesh Nadig, Lei Li, Rachata Ausavarungnirun, et al. 2025. Ariadne: A hotness-aware and sizeadaptive compressed swap technique for fast application relaunch and reduced cpu usage on mobile devices. In 2025 IEEE International Symposium on High Performance Computer Architecture (HPCA). IEEE, 1588–1602. [29] Geunsik Lim, Donghyun Kang, MyungJoo Ham, and Young Ik Eom. 2023. Swam: Revisiting swap and oomk for improving application responsiveness on mobile devices. In Proceedings of the 29th Annual International Conference on Mobile Computing and Networking. 1–15. [30] Jakob Nielsen. 1994. Usability engineering. Morgan Kaufmann. [31] Abhinav Parate, Matthias Böhmer, David Chu, Deepak Ganesan, and Benjamin M Marlin. 2013. Practical prediction and prefetch for faster access to applications on mobile phones. In Proceedings of the 2013 ACM international joint conference on Pervasive and ubiquitous computing. 275–284. [32] PUBG Corporation. [n. d.]. PUBG Mobile Official Website. https: //www.pubgmobile.com/en-US/home.shtml. Accessed: 2025-08-05. [33] Junhee Ryu, Dongeun Lee, Kang G Shin, and Kyungtae Kang. 2023. Fast Application Launch on Personal {Computing/Communication} Devices. In 21st USENIX Conference on File and Storage Technologies (FAST 23). 425–440. [34] Andrew Sanders. 2016. An introduction to Unreal engine 4. AK Peters/CRC Press.



AppFlow: Memory Scheduling for Cold Launch of Large Apps on Mobile and Vehicle Systems MobiCom ’26, October 26–30, 2026, Austin, TX, USA

[35] Mohit Saxena and Michael M Swift. 2010. {FlashVM}: Virtual Memory Management on Flash. In 2010 USENIX Annual Technical Conference (USENIX ATC 10). [36] Zhihao Shen, Kang Yang, Wan Du, Xi Zhao, and Jianhua Zou. 2019. DeepAPP: A deep reinforcement learning framework for mobile application usage prediction. In Proceedings of the 17th Conference on Embedded Networked Sensor Systems. 153–165. [37] ShiftHackZ. 2025. Stable-Diffusion-Android: Stable Diffusion AI Client (Android). https://github.com/ShiftHackZ/Stable-Diffusion-Android. Accessed: 2025-09-01. [38] Choonsung Shin, Jin-Hyuk Hong, and Anind K Dey. 2012. Understanding and prediction of mobile application usage for smart phones. In proceedings of the 2012 ACM conference on ubiquitous computing. 173–182. [39] Hadlee Simons. 2025. How much RAM does your phone really need in 2025? https://www.androidauthority.com/how-much-ram-do-i-needphone-3086661/. Accessed: 2025-07-27. [40] Sam Son, Seung Yul Lee, Yunho Jin, Jonghyun Bae, Jinkyu Jeong, Tae Jun Ham, Jae W Lee, and Hongil Yoon. 2021. {ASAP}: Fast mobile application switch via adaptive prepaging. In 2021 USENIX Annual Technical Conference (USENIX ATC 21). 365–380. [41] Yuan Tian, Ke Zhou, Mounia Lalmas, and Dan Pelleg. 2020. Identifying tasks from mobile app usage patterns. In Proceedings of the 43rd international ACM SIGIR conference on research and development in

information retrieval. 2357–2366. [42] TikTok. 2025. TikTok - Make Your Day. https://www.tiktok.com/ Accessed: 2025-07-25. [43] TrendForce. 2025. DRAM spot price trends. TrendForce DRAM Price Trends (DRAM Spot Price). https://www.trendforce.com/price/dram/ dram_spot Last update: 2025-07-25 Accessed: 2025-07-27. [44] u/DeckerSU and others. 2019. What normal memory footprint for an Android app? https://www.reddit.com/r/androiddev/comments/ atfccg/what_normal_memory_footprint_for_an_android_app/ Accessed: 2025-07-27. [45] Whitespace Global. 2025. Collective AI: Secure Offline AI Assistant. Apple App Store (US). https://apps.apple.com/us/app/collective-ai/ id6608983600 Version 1.3.0 (2025-10-02). Accessed: 2026-01-13. [46] Wikipedia contributors. 2025. Android version history – Wikipedia. https://en.wikipedia.org/wiki/Android_version_history. https://en. wikipedia.org/wiki/Android_version_history Accessed: 2025-07-27. [47] Tingxin Yan, David Chu, Deepak Ganesan, Aman Kansal, and Jie Liu. 2012. Fast app launching for mobile devices using predictive user context. In Proceedings of the 10th international conference on Mobile systems, applications, and services. 113–126. [48] Xiao Zhu, Duo Liu, Kan Zhong, Jinting Ren, and Tao Li. 2017. SmartSwap: High-performance and user experience friendly swapping in mobile systems. In Proceedings of the 54th Annual Design Automation Conference 2017. 1–6.
