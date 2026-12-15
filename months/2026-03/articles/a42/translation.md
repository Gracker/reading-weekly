# Ariadne：按数据热度调整压缩粒度，加快移动设备上应用的重新打开并降低 CPU 使用率

Yu Liang§ Aofeng Shen§ Chun Jason Xue ‡ Riwei Pan† Haiyu Mao ¶ Nika Mansouri Ghiasi§  
Qingcai Jiang𝒮 Rakesh Nadig§ Lei Li† Rachata Ausavarungnirun\*⋆ Mohammad Sadrosadati§ Onur Mutlu§

§ 苏黎世联邦理工学院　‡ 穆罕默德·本·扎耶德人工智能大学　† 香港城市大学　¶ 伦敦国王学院  
𝒮 中国科学技术大学　⋆ MangoBoost

arXiv:2502.12826v1 [cs.OS] 18 Feb 2025

\* 本工作完成于该作者加入 MangoBoost 之前。

*本书编者借助 AI 补译并校订。书目按论文原文保留。本文的应用重新打开指在后台进程仍存活时把应用切回前台。*

单个移动应用的内存需求持续增长，同时运行的应用也越来越多，移动设备上的可用内存日益稀缺。内存压力大时，现有移动系统采用基于 RAM 的压缩交换方案（称为 ZRAM），在主存中压缩暂时不用的、与执行相关的数据（Linux 称之为匿名数据）。这样可以避免把数据换到二级存储（NAND 闪存）或终止应用，缩短重新打开应用的时间。

我们观察到，目前先进的 ZRAM 方案由于不区分冷热数据，也未利用不同的压缩块大小和数据局部性，会延长重新打开应用的时间并浪费 CPU 时间。我们有三个新发现。第一，匿名数据的热度有高低。重新打开应用时用到的热数据，在相邻两次打开时通常相似。第二，压缩等量匿名数据时，小块压缩很快，大块压缩则能获得更高的压缩比。第三，重新打开应用时，数据访问具有局部性。

基于这些观察，我们提出 Ariadne。这是一种适用于移动设备的压缩交换方案，能感知热度、自适应调整大小，旨在缩短重新打开应用的时延，降低 CPU 使用率。Ariadne 包含三项关键技术。第一，用低开销的数据组织方案快速识别匿名数据的热度，不引入显著开销。第二，根据数据热度自适应选取不同的压缩块大小，保证热数据和温数据能快速解压。第三，主动解压方案预测接下来会用到的那批数据，提前解压，以减轻重新打开应用时将数据换回主存造成的影响。

我们在商用智能手机 Google Pixel 7（搭载最新 Android 14）上实现并评估了 Ariadne。实验评估结果表明，与移动设备上先进的压缩交换方案相比，Ariadne 平均将应用重新打开延迟降低了 50%，并将压缩和解压缩过程的 CPU 使用率降低了 15%。

## 1. 引言

移动设备已经融入日常生活。为满足不同需求，用户会频繁地重新打开、运行各种应用 [1–3]。用户希望这一过程顺畅而迅速，因此移动系统会把栈和堆等所有与执行相关的数据（Linux 中的匿名数据 [4]）保留在主存中。这种做法称为后台保活 [1,5–8]，能加快应用重新打开的速度，但也使每个应用都需要相当大的主存容量。

随着移动应用对内存容量的需求不断增长，以及同时运行的应用数量增加，可用内存正成为移动设备上日益稀缺的资源[1, 7–9]。当内存容量压力较高时，当前移动系统使用基于RAM的压缩交换方案（称为ZRAM[10, 11]），将未使用的匿名数据压缩到特定的内存区域（称为zpool[12]），而不是直接将数据交换到二级存储（即NAND闪存）。这种方法实现了更短的应用重新打开延迟，因为解压缩比从二级存储交换数据到主存并重新打开已终止的应用要快得多。

我们观察到，先进的ZRAM方案仍然会延长重新打开延迟并浪费CPU时间，主要原因有两个。首先，它不区分热数据和冷数据，导致频繁且不必要的压缩和解压缩。当应用处于后台时，系统可能会压缩热数据，而在应用被切换到前台时再解压缩，即使有足够的内存空间可用。这种不必要的压缩和解压缩不仅延长了应用重新打开时间，还浪费了CPU资源。其次，它没有利用不同的压缩块大小和数据局部性，导致应用重新打开期间的压缩和解压缩时间较长。用户每天通常切换应用超过 100 次 [3]，频繁而漫长的等待可能损害移动设备的整体使用体验 [13–25]。

本工作的目标是在尽可能多地保持后台应用存活的同时，尽量缩短重新打开应用的时延，减少 CPU 浪费，改善用户体验。为此，我们在一部真实的现代手机（Google Pixel 7 [26]）上分析了实际应用产生的匿名数据。实验揭示了三点新发现。第一，我们把匿名数据分为三类。热数据在应用重新打开时使用，影响打开时延。温数据可能在应用重新打开后运行时用到。冷数据通常不会再被使用。我们观察到，热数据在连续重新打开之间通常是相似的。其次，在压缩相同数量的匿名数据时，小尺寸压缩（即以更小的数据块进行压缩）速度非常快，而大尺寸压缩则能获得更好的压缩比。第三，在应用重新打开期间换入匿名数据时，zpool 中的数据访问存在局部性，这意味着数据倾向于存储在 zpool 中连续或邻近的内存位置。因此，我们可以在重新打开开始时预测接下来将要使用的数据集。

基于这些观察，我们提出了一种新的、面向移动设备的、具有热度感知和尺寸自适应能力的压缩交换方案，称为 Ariadne。该方案融合了三种关键技术：首先，一种低开销的热度感知数据组织方案，旨在分离热数据和冷数据。Ariadne 尝试将热数据和压缩后的温数据保留在主存中，同时将压缩后的冷数据交换到二级存储。其次，一种尺寸自适应压缩方案，利用了不同压缩块大小的优势。它对识别出的热数据和温数据使用小尺寸压缩以确保快速重新打开和执行，而对冷数据使用大尺寸压缩以实现高压缩比。第三，一种主动解压缩方案，用于预测接下来将要使用的数据集，并提前对这些数据进行解压缩，从而进一步减轻数据换回主存以及解压缩延迟对应用重新打开的负面影响。

我们在搭载最新 Android 14 操作系统 [27] 的商用智能手机 Google Pixel 7 [26] 上实现并评估了 Ariadne。我们使用超过 30 种常用并发运行移动应用的组合对 Ariadne 进行了测试。实验结果表明，与移动设备上当前先进的压缩交换方案相比，Ariadne 平均将重新打开应用的时延缩短 50%，把压缩和解压过程的 CPU 使用率降低 15%。

本文的主要贡献如下。

- 我们首次量化了现有先进压缩交换方案在移动系统中的低效率，指出其重新打开应用的时延长、CPU 使用率高，并找出根源。
- 我们从真实移动应用中得到三个新发现。相邻两次重新打开应用时，用到的数据通常相似。压缩等量匿名数据时，小块压缩很快，大块压缩的压缩比更高。重新打开应用换入匿名数据时，访问具有局部性。
- 我们提出面向移动设备的新型压缩交换方案 Ariadne。它能感知热度、自适应调整大小，包含三项关键技术，即低开销热度识别、自适应调整压缩粒度，以及主动预测并解压。
- 我们在一部运行前沿 Android 操作系统的真实智能手机上评估 Ariadne。结果表明，我们的方案在应用重新打开时延和 CPU 使用率上都优于现有先进方案。为推动移动压缩交换技术设计与优化的研究，我们开放了实现代码 https://github.com/CMU-SAFARI/Ariadne 。

## 2. 背景与动机

与通用服务器相比，移动设备具有独特的特点，例如前台应用较少、DRAM 和闪存容量较小以及功耗预算受限。然而，移动系统，尤其是 Android [28]，是构建在最初为服务器设计的 Linux 内核 [29] 之上的。因此，Android 系统中的许多现有方案 [1, 7, 9, 30] 与移动工作负载并不完全匹配，导致性能欠佳、设备寿命缩短 [31–34] 以及能耗增加 [35]。本节重点阐述低效的 ZRAM 方案 [10, 11] 对 Android 系统的不利影响，尤其关注应用重新打开延迟和能效。

### 2.1. 应用启动与执行

我们首先简要描述移动应用的启动过程，然后解释如何在移动系统中保持应用存活。

移动应用启动。应用启动延迟是评估移动设备用户体验的关键指标之一 [7, 13–16]。它直接反映了系统的响应速度和流畅度，因为更快的启动时间有助于带来更即时、更无缝的用户体验。应用启动分为两种类型：冷启动和热启动。

冷启动一个应用涉及两个主要步骤：i) 为应用创建一个或多个进程，以及 ii) 将应用数据读入主存。

相比之下，热启动意味着从后台启动应用，因此不需要创建进程，因为应用的进程已经在后台运行。先前的工作 [32] 表明，进程创建占冷启动总延迟的 94%。许多研究 [1,7,8] 表明，热启动比冷启动快得多，从而改善了用户体验。让应用在后台保持存活状态，可以在重新打开应用时实现热启动，从而降低重新打开延迟。

保持移动应用存活。为了确定如何保持应用存活，我们首先分析其执行过程。移动应用的执行通常会产生两种类型的内存页：文件支持页和匿名页。文件支持页直接对应于存储在二级存储（例如 NAND 闪存）中的文件。当系统遇到可用主存不足时，它会释放（即回收）内存页以容纳新的请求。系统将回收的文件支持页中的数据写回二级存储。相比之下，匿名页不对应于二级存储中的任何特定文件，而是包含与进程执行相关的数据，例如栈和堆信息（称为匿名数据）。当系统回收一个匿名页时，它会删除匿名数据，导致相应进程终止。因此，为了保持应用存活，必须将其匿名数据保留在主存中。为了评估保持大量应用存活的可行性，我们测量了 Google Pixel 7 上五个常用应用的匿名数据量（实验设置详见第 5 节）。我们在两个时间点收集了每个应用的数据：启动后 10 秒和 5 分钟。结果如表 1 所示，由此得出两个主要观察结论。

表 1：五个应用的匿名数据量（单位：MB），其中“GEarth”指 Google Earth。

| 时间 | Youtube | Twitter | Firefox | GEarth | BangDream |
| --- | --- | --- | --- | --- | --- |
| 10 秒 | 177 | 182 | 560 | 273 | 326 |
| 5 分钟 | 358 | 273 | 716 | 429 | 821 |

第一，每个应用都会产生大量匿名数据，最多达 821 MB。第二，随着应用持续运行，匿名数据量不断增加。我们得出结论：每个应用在执行过程中都会产生大量匿名数据。因此，移动系统需要大量主存来保持所有应用存活。然而，由于成本和功耗限制，移动设备的主存容量通常有限，低端/中端智能手机的容量范围从 1 GB 到 8 GB [36]。这些智能手机上可供应用使用的可用内存通常有限，只允许中等数量的应用在后台并发运行 [1, 8]。

### 2.2. Android 内存交换方案

为了在 DRAM 容量有限的移动设备上保持更多应用存活，采用了基于闪存的交换方案，通过将不活跃的匿名页面迁移到闪存存储中的特定区域（即闪存交换空间）来扩展可用内存空间 [32, 33, 37–43]。这些基于闪存的交换方案存在两个主要问题。首先，它们增加了对闪存存储的写入次数，加速了闪存单元的磨损 [44]，从而缩短了移动设备的整体使用寿命 [31, 32, 45]。其次，与直接从主存读取重新打开时所需的数据相比，从闪存存储将数据交换回主存可能增加应用重新打开延迟 [8, 33]，对用户体验产生负面影响。

**前沿压缩交换方案。** 为了解决基于闪存的交换方案的问题，前沿移动设备通常采用基于 RAM 的压缩交换方案（称为 ZRAM）[10, 11, 42, 43, 46–49]。在 ZRAM 下，系统压缩未使用的匿名数据，并将其存储在DRAM中一个名为zpool的专用区域。当系统重新打开应用程序时，它会从zpool[12]中将相应数据解压回主存，以加速应用程序的重新打开。图1展示了使用ZRAM时压缩与解压的数据流动过程。

多个应用程序（例如A、B、C、D、E和F）同时运行并持续生成匿名页面。当可用内存不足时，系统识别出一组最近最少使用（LRU [50]）的数据页（图 1 中的 A1、B2、C4 和 A2，不同字母代表不同应用），并将其移动到主机 CPU 或加速器进行压缩 ❶。系统将压缩后的数据存储在 4KB 的内存块中 [51]。接着，它将压缩后的数据（块 A1&B2 和 C4&A2）写回 DRAM 中的 zpool ❷。当用户启动一个应用（例如 A）时，系统从 zpool 读取与应用 A 相关的压缩块（块 A1&B2 和 C4&A2）到主机 CPU ❸ 并进行解压缩。系统将解压缩后的页面 A1 和 A2 写回主存，以促进应用 A 的重新打开 ❹。最后，系统合并未使用的压缩数据，并将块 B2&C4 写回 zpool ❺。因此，ZRAM 导致的压缩和解压缩过程可能会引发高成本的数据移动，文献 [35] 对此做了量化。

**带写回的 ZRAM（ZSWAP）。** 使用 ZRAM 时，当 zpool 空间不足，系统会删除一些不活跃的压缩数据，这可能导致应用终止。ZSWAP 通过使用闪存存储作为额外的交换空间来扩展 ZRAM。当 zpool 已满时，系统会将一些压缩数据写入基于闪存的交换空间。虽然 ZSWAP 增加了存活后台应用的数量，但它也可能延长应用重新打开延迟，因为在应用重新打开期间，部分数据需要从闪存换入并进行解压缩。一家主要的行业供应商 [52] 报告称，仅仅启用 ZSWAP 就可能导致应用重新打开延迟升至 6 倍。由于如此长的重新打开时延，多家供应商（例如 Google [26, 53] 和 Samsung [54]）可能不会启用 ZSWAP。因此，先进的压缩交换方案是图 1 所示的 ZRAM。

![Figure 1](images/a42-001.png)

图 1：在 Android 系统中使用 ZRAM 时，压缩与解压缩的数据移动流程。Ai（例如 A1、A2）表示应用的未压缩匿名页面。块 B2&C4 指包含页面 B2 和 C4 压缩数据的压缩块。

> 本书编者补译图中内容　主存与 Zpool 以虚线分开，页和压缩块均为 4kB。Ⅰ 压缩，主机取 A1、B2、C4、A2 并写入压缩池。Ⅱ 解压，启动 A 后 A1、A2 回主存，B2、C4 合成一块。D5 仍在主存，E3、F6 留在压缩池中。箭头 ❶ 至 ❺ 见正文。

### 2.3. 动机

我们描述了当前移动设备中使用的先进压缩交换方案ZRAM存在的主要问题。

ZRAM对性能的影响。为了定量证明ZRAM对商用移动设备性能的影响，我们评估了热启动（即重新打开）延迟。选择应用程序重新打开延迟作为评估指标有两个原因。首先，ZRAM直接影响应用程序的重新打开延迟，因为它需要解压重新打开应用所需的匿名页。第二，日常生活中用户经常重新打开应用（每天超过 100 次 [3]），这使得重新打开时延成为评估性能的重要指标 [7]。用户通常会把 100 ms 以内的系统响应视为即时响应 [55]。图 2 展示了 Google Pixel 7 上五种常用应用在三种不同交换方案下的重新打开时延。

1. DRAM。系统直接从 DRAM 读取应用的全部数据，乐观地假设 DRAM 足以容纳这些数据，即没有交换。
2. ZRAM。部分应用数据以未压缩形式保存在 DRAM 中，可直接读取。大部分应用数据压缩后存放在 zpool 中，需要解压后从 DRAM 读取。主存不足时，解压还可能触发按需压缩，因为系统必须先压缩其他数据，为解压后的数据腾出主存空间。
3. SWAP。重新打开应用时，系统将数据从闪存交换空间读入主存。这个过程不涉及压缩或解压。

![Figure 2](images/a42-005.png)

图2：不同内存交换方案下的应用重新打开延迟。

> 本书编者补译图中内容　Youtube、Twitter、Firefox、GoogleEarth、BangDream 和平均值（AVG）依次排列。纵轴为应用重新打开时延，0 至 800 ms，每格 200 ms。蓝色、粉色和黄色分别为 DRAM、ZRAM、SWAP。

基于结果，我们观察到，与基于闪存的SWAP方案相比，ZRAM表现更优，但与直接从DRAM读取数据（无需任何压缩或解压）相比，压缩和解压延迟仍使应用重新打开延迟平均达到后者的 2.1 倍。

观察 1　按需压缩和解压耗时较长，可能使移动设备上当前先进的压缩交换方案出现较长的应用重新打开时延。

为了避免这些延迟，一些供应商，例如 Google [54]，通过主动且周期性地压缩数据来激进地释放内存 [26]。虽然这种方法减少了 ZRAM 中按需压缩和解压缩的频率（如图 2 所示），但它也增加了 CPU 使用率。

ZRAM 对 CPU 使用率的影响。为了展示 ZRAM 对 CPU 使用率的影响，我们评估了不同内存交换方案下内存回收过程的 CPU 使用率。我们运行与图 2 相同的应用程序组合，以在不同交换方案下（详见第 5 节）触发总共 60 秒的内存交换，并使用系统性能分析工具 Perfetto [56] 收集内存回收线程的 CPU 使用率。我们对每种交换方案测试五次，并计算各方案的平均 CPU 时间。图 3 显示了 Google Pixel 7 上不同交换方案下回收线程（即 kswapd 线程）的 CPU 使用率：1) DRAM，其中匿名数据没有交换方案，因此 CPU 使用率包括将文件支持页面写回闪存所消耗的 CPU 时间。2) ZRAM，其结果还包括用于压缩匿名数据的CPU使用情况。然而，解压过程并未包含在内，因为Perfetto只能跟踪专用线程（例如回收线程）的CPU使用，而解压并非由此类线程处理。因此，ZRAM的实际CPU使用率高于我们此处报告的数据。3) SWAP，其CPU使用率是在系统通过将匿名数据写入闪存来回收这些数据时收集的（此类使用率可能较低，因为当数据写入存储设备时，CPU通常会让出给其他进程）。

![Figure 3](images/a42-006.png)

图 3　不同交换方案下内存回收过程（kswapd）的 CPU 用时。

> 本书编者补译图中内容　自上而下为 DRAM、ZRAM、SWAP。横轴 CPU 使用量按秒计，刻度为 0、2、4、6。

基于结果，我们观察到，ZRAM 内存回收的 CPU 用时平均为 DRAM 的 2.6 倍、SWAP 的 2.0 倍。尽管在测试场景中，内存回收的CPU使用率仅占总CPU使用率的一小部分，但在高负载下可能会变得严重，因此降低移动设备的CPU使用率至关重要[57-60]。值得注意的是，随着新兴生成式人工智能（GenAI）模型[61-63]和增强现实（AR）游戏[64-67]的兴起，应用和系统的内存占用预计在未来会增长。因此，由于内存容量仍将受成本和功耗限制，ZRAM用于压缩和解压的CPU使用率预计会增加。

我们还评估了Google Pixel 7在上述三种交换方案下，在两种使用场景中的总能耗：轻负载场景（在十个应用（第5节中描述）之间切换，切换间隔时间为1秒）和重负载场景（连续启动十个应用，中间不留间隔）。我们使用 Power Rails [68] 收集了 60 秒内的能耗。该测试重复五次，我们在表 2 中报告了平均结果。结果表明，与 DRAM 相比，ZRAM 在轻负载下能耗增加 12.2%，在繁重负载下能耗增加 19.5%。

表 2：三种交换方案下的能耗。

| 工作负载 |  | DRAM | ZRAM | SWAP |
| --- | --- | --- | --- | --- |
| 轻 | 能耗（J） | 178.8 | 200.7 | 179.4 |
|  | 归一化 | 1.000 | 1.122 | 1.003 |
| 重 | 能耗（J） | 231.8 | 277.0 | 235.8 |
|  | 归一化 | 1.000 | 1.195 | 1.017 |

观察 2：用于移动设备的先进的压缩交换方案消耗了大量的 CPU 时间和能量。

ZRAM 压缩数据的分析。为了确定 ZRAM 导致应用重新打开时延长和高 CPU 使用率的根本原因，我们对交换出的数据进行了性能分析。我们按压缩时间顺序排列全部压缩数据，然后将它们分成十个大小相等的部分。第 0 部分的数据首先被压缩。为了最小化交换，冷数据应该更早地被换出（即压缩）（例如在第 0 和第 1 部分），而热数据则更晚（例如在第 8 和第 9 部分）。

![Figure 4](images/a42-007.png)

图 4：压缩数据各部分中热、温、冷数据的比例。我们按压缩时间顺序对所有压缩数据进行排序，然后将其分成十个相等的部分（X 轴）。第 0 部分的数据是最先被压缩的，第 8 部分的数据是最后被压缩的。

> 本书编者补译图中内容　Youtube、Twitter、Firefox、GoogleEarth、BangDream 各有 0 至 9 十组，纵轴为全部数据中的占比（0% 至 100%，每格 20 个百分点）。蓝色是冷数据，橙色是温数据，红色是热数据。

图 4 显示了每个部分中热、温、冷数据的比例。结果表明，移动系统在交换/压缩数据时并未考虑数据的热度。例如，对于所有应用，被交换数据的第一个部分（即第 0 部分）都包含了大量的热数据。这是因为系统仍然依赖 LRU 方案 [50] 来选择要交换的数据，尽管 LRU 方案可能对性能没有帮助，尤其是在应用频繁切换时。

观察 3：在压缩数据时不区分热数据和冷数据，是导致重新打开延迟长和 CPU 使用率高的主要原因，因为它导致了频繁的压缩和解压缩。

总结。我们通过经验观察到，先进的 ZRAM 方案延长了应用重新打开延迟并消耗了大量 CPU 时间，因为它在压缩数据时没有考虑热度，导致了不必要的压缩和解压缩操作。已有许多先前的工作 [6–8, 69] 专注于优化移动设备上基于闪存的交换方案。然而，大多数现代 Android 系统（例如 [26, 53, 54]）由于性能更好，采用了 ZRAM 方案 [10, 11, 48] 而非基于闪存的交换方案。目前没有现有工作专门旨在通过优化移动设备上的压缩交换方案来减少重新打开时间和 CPU 使用率。

### 2.4. 我们的目标

本工作的目标是设计一种适用于移动设备的新型压缩交换方案，该方案能够最小化应用重新打开延迟和CPU使用率，同时最大化活跃应用数量以提升用户体验。实现这一目标需要降低压缩与解压缩的频率和延迟。我们预计实现目标面临两大挑战：第一，在保持高效内存利用率的同时，尽可能降低压缩与解压缩频率。第二，在不影响压缩比的前提下，减少压缩与解压缩的延迟。

为应对这些挑战，我们对移动工作负载进行剖析，旨在发现设计更高效移动设备压缩交换方案的新机遇。

## 3. 移动工作负载的新见解

我们分析了 Google Pixel 7 上移动工作负载的匿名数据（实验设置和方法见第 5 节）。我们的分析结果揭示了三个主要的新见解。

见解 1：应用重新打开期间使用的热数据，在连续的重新打开之间通常是相似的。

如第 1 节所述，我们将匿名数据分为三个热度级别。分离热数据和冷数据，并对它们进行不同的压缩和解压缩处理，可以通过最小化不必要的压缩、解压缩和交换来减少重新打开延迟和 CPU 使用率。为了更好地分离热数据和冷数据，我们的分析器收集了应用重新打开期间的所有数据。每个应用被重新打开五次，我们收集每次重新打开的热、温、冷数据。图 5 显示了应用两次连续重新打开之间相同热数据的百分比（即热数据相似度），以及前一次重新打开中的热数据在后一次重新打开中被复用的比例（即复用数据）。热数据相似度通过将两次重新打开之间相同热数据的数量除以后一次重新打开期间使用的总热数据来计算。复用数据表示第一次重新打开中的热数据出现在第二次重新打开的热数据和温数据集中的百分比。

![Figure 5](images/a42-008.png)

图5：不同应用两次连续重新打开之间的热数据相似性与重用数据。

> 本书编者补译图中内容　Youtube、Twitter、Firefox、GoogleEarth、BangDream 和平均值依次排列。蓝色为热数据相似度，粉色为复用数据占比。纵轴从 0% 至 100%，每格 20 个百分点。

基于评估结果，我们得出两点观察。首先，应用两次连续重新打开之间的平均热数据相似性为70%，这表明应用在连续两次重新打开时，热数据通常具有较高相似性。这种高相似性源于连续重新打开通常涉及启动相同的活动、加载相同的界面（例如应用Logo、用户界面）以及其他状态信息（例如游戏状态和用户状态）。其次，平均重用数据为98%，这意味着一次重新打开中的热数据极有可能成为后续重新打开中的热数据或温数据。

因此，我们设计的第一个关键思想是仅利用最近一次重新打开的信息来识别热数据，并根据识别出的热度管理数据，以减少不必要的压缩和解压缩。实现这一关键思想面临两个挑战：1）如何以低开销（例如 CPU 时间和能耗）动态识别数据热度？2）如何根据不同的热度级别有效处理数据，具体而言，是将其在主存中保持未压缩状态、在 DRAM 中压缩，还是换入基于闪存的交换空间？

为了有效应对这两个挑战，我们利用了接下来要解释的另外两个新见解（见解 2 和 3）。

**见解 2：** 在压缩相同数据量时，小尺寸压缩方法（即以小块压缩数据）比大尺寸压缩方法快得多，但代价是压缩比会下降。

压缩算法通常将整个应用程序数据划分为多个块，并分别压缩每个块 [70–72]。这些块可以是数 KB 或更大（即大尺寸压缩），也可以是几个字节到几 KB 的数据（即小尺寸压缩）。

在压缩相同数据量时，大尺寸压缩比小尺寸压缩能获得更高的压缩比，因为它利用了更广泛数据范围内的冗余性 [73]。然而，大尺寸压缩是导致执行时间更长还是更短并不明显，因为存在多个相互冲突的因素影响压缩算法延迟。例如，大尺寸压缩能更好地利用内存带宽（由于加载了大块数据），但同时具有更大的内存占用，这可能会降低缓存性能[74, 75]。为了更好地理解这一权衡，我们使用移动应用的匿名数据，测量了不同块大小（从128B到128KB）下的压缩比和延迟。我们采用Android系统中默认的压缩算法LZO[71]和LZ4[70]，对第2节所述真实应用的576 MB匿名数据进行压缩。

图6展示了不同压缩块大小下的压缩延迟（CompTime）、解压缩延迟（DecompTime）和压缩比（CompRatio）。压缩和解压缩延迟表示压缩和解压缩总计576 MB数据所需的时间。压缩比指原始数据大小与压缩后数据大小的比值，用于量化压缩算法对数据大小的缩减程度。

![Figure 6](images/a42-009.png)

图6：不同压缩块大小下的压缩延迟、解压缩延迟和压缩比。X轴表示压缩块大小。"128B"表示每次操作压缩128字节数据（即一个4KB页面将通过32次操作完成压缩）。

> 本书编者补译图中内容　LZ4、LZO 两组的横轴均为 128B、256B、512B、1KB、2KB、4KB、8KB、16KB、32KB、64KB、128KB。蓝柱为压缩时间，黄柱为解压时间，左轴从 0 到 800 ms，间隔 200 ms。方点折线为压缩比，右轴从 0 到 5，每格 1。

我们有两个关键观察结果。首先，随着压缩块大小从 128B 增加到 128KB，压缩比从 1.7 提升到 3.9。其次，对于评估的移动匿名数据工作负载，小尺寸压缩明显更快。例如，使用 128B 压缩块大小的压缩延迟，对于 LZ4 和 LZO 压缩算法，分别比使用 128KB 压缩块大小快 59.2 倍和 41.8 倍。小尺寸压缩更快的主要原因是，在我们评估的移动工作负载（如 Twitter、YouTube 和 Firefox，见第 5 节）中，数据粒度更细。一个匿名页面包含多种类型的数据块，并且相似类型的数据聚集在一个小区域（例如 128B 或 512B）内，这提高了小尺寸压缩的效率¹。

¹为了促进移动压缩交换技术设计与优化的进一步研究，我们在 https://github.com/CMU-SAFARI/Ariadne 开源了我们的实现。

因此，我们设计的第二个关键思想是根据数据的热度级别采用不同的压缩块大小。例如，我们使用较大的压缩块大小压缩冷数据，以获得更好的压缩比，同时无需担心解压缩延迟较慢，因为冷数据不太可能被再次读取。另一方面，对于热数据，我们使用较小的压缩块大小来减少解压缩延迟。有效实现这一思想的挑战在于正确识别数据的热度级别。对数据热度级别的不准确识别会带来延迟和内存容量开销。为了减轻不准确识别带来的惩罚，我们引入了一个新见解（见解 3），接下来将对此进行解释。

**见解 3：** 在应用程序重新打开期间将匿名数据换入主存时，zpool 中的地址空间（即扇区号）存在局部性。

为了减轻不准确识别数据热度等级带来的惩罚，我们旨在通过提前解压缩和换入即将使用的数据，来隐藏解压缩延迟以及将数据换入主存（称为swap-in）的延迟。为此，我们需要预测接下来要使用的数据集合。我们评估了zpool中压缩页访问的空间局部性。具体来说，我们测量了访问N个连续页（即zpool中物理相邻的页）的概率。表3报告了每个评估应用在zpool中访问两个或四个连续页的概率。

表3：每个评估应用在zpool中访问两个或四个连续页的概率

|  | Youtube | Twitter | Firefox | GoogleEarth | BangDream |
| --- | --- | --- | --- | --- | --- |
| 2 | 0.86 | 0.81 | 0.69 | 0.77 | 0.61 |
| 4 | 0.72 | 0.61 | 0.43 | 0.54 | 0.33 |

我们得出两个关键观察结果。首先，在应用重新打开期间换入匿名数据时，大多数应用在zpool中表现出数据访问的局部性。例如，YouTube访问两个连续页的概率为86%。这意味着，如果我们预先解压缩并预先换入当前正在访问页面的紧邻下一页，那么预交换的页面有 86% 的概率很快会被应用程序使用。其次，访问四个连续页面的概率显著低于访问两个连续页面的概率（在各种应用程序中低 17%-46%）。因此，预解压紧随其后的三个页面可能让无用页占据主存。

因此，我们设计的第三个关键思想是预测接下来要使用的数据集并预先解压它们，从而减少将数据交换回主存以及解压延迟对应用程序重新打开的影响。实现这一想法涉及两个设计决策：1）应该预解压多少数据？2）应该在何时进行预解压？我们的设计解决了这些决策，如第 4 节所述。

总结。通过分析现代移动工作负载，我们揭示了三个新见解。首先，在连续的应用重新打开之间，热数据通常是相似的。其次，小尺寸的压缩/解压缩速度很快，而大尺寸的压缩能获得更好的压缩比。第三，在应用重新打开期间换入匿名数据时，zpool 中的数据访问存在局部性。这些新见解引出了三个关键思想：热度感知的数据组织、大小自适应的压缩以及预解压，我们将在第 4 节中讨论。

## 4. Ariadne 设计

### 4.1. 设计概述

我们提出了 Ariadne，一种用于移动设备的新型压缩交换方案，它能够减少应用程序重新打开延迟和 CPU 使用率，同时增加活跃应用程序的数量，从而增强用户体验。Ariadne 的关键思想是减少压缩、解压缩、换入和换出的频率及延迟，具体做法是根据数据热度选择不同的压缩块大小，同时依据数据局部性进行推测性解压。

![Figure 7](images/a42-002.png)

图 7　Ariadne 设计概览。Ariadne 结合 HotnessOrg、AdaptiveComp 和 PreDecomp 三项技术，涉及 zpool 与闪存交换空间的管理。方块代表主存中的数据页，红、橙、蓝分别表示热、温、冷。

> 本书编者补译图中内容　DRAM 中有主存与 Zpool。LRU 链表从 A4、C2、B3、A5、A3、C4 到 A2，按热度分组后，C 组从热到冷为 C2、C1、C3 和 C4，A 组为 A4 和 A6、A5 和 A3、A2 和 A1。自适应压缩后的页可换出到闪存交换空间，反向箭头表示不太可能发生的换入和预解压，窄块为压缩页。

**Ariadne 的数据存储架构。** 图 7 展示了 Ariadne 的整体设计。我们用红、橙、蓝三色分别表示热、温、冷数据页。在 Android 系统中，运行中应用的匿名数据可以保存在主存、zpool 或闪存交换空间。主存的访问延迟最低，而基于闪存的交换空间访问延迟最高。因此，系统通常优先将匿名数据存储在主存中以获得最佳性能。当主存容量有限时，系统使用 ZRAM 方案将最近最少使用（LRU [50]）的数据压缩到 zpool 中。基于闪存的交换空间作为主存的扩展，用于存储从 zpool 换出的压缩数据，此时主存空间不足。Ariadne 选择换出压缩数据，这会导致对闪存的写入量更小，存储空间消耗也更低。然而，这种设计选择可能会因解压缩而增加读取延迟。我们主要通过将冷数据（即不太可能再次被读取的数据）写入闪存交换空间来降低产生此类延迟的概率。

Ariadne 的关键机制。基于上述数据存储架构，Ariadne 融合了三种技术：首先，Ariadne 使用一种低开销、热度感知的数据组织机制，称为 HotnessOrg，用于确定数据热度，并据此将不同热度的数据维护在独立的内存页面列表中。HotnessOrg 的目标是减少压缩/解压缩以及换入/换出操作的频率。为实现此目标，Ariadne 旨在将未压缩的热数据保留在主存中，将温数据压缩到 zpool 中，并将压缩后的冷数据换出到基于闪存的交换空间（见第 4.2 节）。其次，Ariadne 启用了一种大小自适应的压缩机制，称为 AdaptiveComp，以利用不同压缩块大小的优势。AdaptiveComp 的目标是通过对识别出的温数据使用小尺寸压缩块，对冷数据使用大尺寸压缩块，同时实现较短的重新打开时延和较高的压缩比（见第 4.3 节）。第三，Ariadne并非在应用重新打开时依赖按需解压缩或数据换入操作，而是采用一种主动且具有预测性的解压缩（即预解压缩）机制，称为PreDecomp。该机制利用数据局部性，主动确定最佳的压缩和交换数据及其时机。PreDecomp的目标是减轻读取延迟对用户体验的负面影响（详见第4.4节）。我们还考虑了Ariadne与不同压缩算法及内存管理优化的兼容性（详见第4.5节）。

### 4.2. 低开销的热度感知数据组织

我们提出了一种热度感知数据组织机制，称为HotnessOrg，它建立在基于LRU的内存管理之上。HotnessOrg旨在通过高效分离热数据、温数据和冷数据来提高压缩效率。其挑战在于如何在低内存容量和低CPU开销的情况下，动态且准确地识别数据热度。具体来说，HotnessOrg涵盖两个方面：应用内部的数据组织和应用之间的数据组织，如图8所示。

**应用内部。** 应用内部的数据组织包括三个组成部分：热度初始化、热度更新和数据驱逐。HotnessOrg 将应用程序的匿名数据组织成三个 LRU 列表（热、温、冷），而不是典型的两个列表（默认情况下为活跃和非活跃 [29, 76]）。首先，对于热度初始化，当系统首次启动应用程序时，系统会将启动过程中使用的特定数据量添加到热列表（即主存中存储热数据的 LRU 列表）。为了降低开销，我们分析各应用重新打开时的数据使用情况，以确定热列表的初始大小（即数据量）。该大小的分析过程与图 5 所示数据的分析过程相同。这种分析之所以有效，是因为：i) 每次重新打开应用程序时，热数据量保持相似，如我们收集的跟踪记录和先前工作中的结果所示 [7]。ii) Ariadne 在应用程序重新打开和执行期间自适应地更新热列表。然后，系统将应用程序执行期间生成的其他数据添加到冷列表。如果应用程序在执行期间访问了冷列表中的数据，系统会将该数据移动到温列表。将数据从冷列表移动到温列表类似于默认的 Android 系统，后者将数据从非活跃列表移动到活跃列表。此初始化过程不会产生额外开销。

其次，对于热度更新（即根据访问模式在热、温、冷列表之间移动数据），在重新打开应用程序后，系统会将热列表中的所有旧数据移动到温列表，并将此次重新打开产生的数据添加到热列表。这确保了来自最近一次重新打开的热数据都在热列表中。第三，在数据驱逐方面，系统首先从应用的冷列表中选择数据进行压缩。如果所有应用的所有冷数据都已压缩，则开始从温列表中压缩数据，最后（在绝对必要时）压缩热数据。当 zpool 空间不足以存储所有压缩数据时，系统会按照确保冷数据优先换出的策略，将部分压缩数据写入基于闪存的交换空间。

**跨应用策略。** 对于跨应用的数据组织，我们采用两种策略。首先，继续使用 LRU 策略来管理基于 LRU 的应用列表。应用根据其最近访问页面的访问时间被添加到 LRU 列表中（如图 8 所示，应用的驱逐顺序为 A、C、B）。其次，优先将主存（DRAM）容量用于前台应用。此策略与 Linux 内核中可启用的 mem_cgroup 功能 [77] 兼容。

所有数据组织任务仅涉及LRU列表操作，无需实际移动数据，这与基线系统类似。与基线系统相比，仅将旧的热数据添加到温列表是一项额外的LRU操作。因此，HotnessOrg是一种低开销的数据组织机制。

总之，HotnessOrg高效地识别和利用了数据热度。通过利用应用重新打开和执行期间的数据访问模式，HotnessOrg能够以最小的开销高效识别数据热度并进行管理。

![Figure 8](images/a42-003.png)

图 8：热度感知数据组织（HotnessOrg）。块指主存中的数据页。颜色代表数据页的热度：红色（热）、橙色（温）、蓝色（冷）。  

> 本书编者补译图中内容　主存中的页依次为 A4、C2、B3、A5、A3、C4、A2、B1、C1、A6、A1、C3、B2 等。先按应用分组，再在应用内按热度重排。A 组热页 A4、A6，温页 A5、A3，冷页 A2、A1。B 组热页 B1，冷页 B2、B3。C 组热页 C2，温页 C1，冷页 C3、C4。应用间按 LRU 组织的列表为 B → C → A，正文所说的驱逐从 A 开始。

### 4.3 高效的自适应大小压缩

我们提出了一种高效的自适应大小内存压缩机制，称为 AdaptiveComp，它允许根据数据热度使用不同的压缩块大小来压缩数据。

根据数据热度自适应调整压缩大小。当前移动系统中通常不采用大块压缩（即大尺寸压缩），原因有二。首先，大尺寸压缩往往会增加数据移动、计算开销和能耗，因为大数据块可能包含更多未使用的数据，这些数据会在主机 CPU 和 DRAM 之间冗余传输，如图 1 所示。其次，根据我们在第 3 节中的洞察 2，使用大尺寸压缩时，压缩和解压缩延迟更长。AdaptiveComp 通过利用 HotnessOrg（见第 4.2 节）支持的热数据和冷数据分离来解决这些问题。Ariadne 对冷数据采用大尺寸压缩，以实现良好的压缩比。仅使用大块压缩冷数据可以减轻使用大块带来的性能损失，因为冷数据不太可能被重用。相反，AdaptiveComp 对热数据和温数据采用小尺寸压缩，以获得更好的重新打开延迟和执行性能。因此，AdaptiveComp 可以利用不同压缩块大小的优势，而无需承担其典型的性能损失。图 9 比较了 ZRAM 与 AdaptiveComp 中给定压缩页的解压缩过程。我们以解压缩为例来解释 AdaptiveComp 的工作流程，因为它能更好地说明与 ZRAM 中基线压缩机制相比，我们设计的代价与好处。

对于基线的一页（即 4KB）压缩块大小（见图 9(a)），当用户启动应用 A 时，系统从 zpool 读取与 A 相关的压缩块（块 A1&B2 和 C4&A2）到主机 CPU ❶ 并解压它们。系统将解压后的页面 A1 和 A2 写回主存（DRAM）以加速应用 A 的启动 ❷。最后，系统合并未使用的压缩数据，并将块 B2&C4 写回 zpool ❸。在解压块 A1&B2 时，B2 不会被解压，因为系统使用一页压缩块大小，这意味着页面 A1 和 B2 是分别压缩的。

相比之下，Ariadne 中的解压过程与默认 ZRAM 有两个主要区别：首先，Ariadne 的 HotnessOrg 根据数据的热度级别组织数据，这与使用 LRU 策略的默认 ZRAM 不同。因此，使用 Ariadne 时，主存和 zpool 中的数据布局与 ZRAM 显著不同。例如，用户启动应用 A 时，重新打开所需的热数据已在主存。

其次，Ariadne 基于数据热度级别执行压缩操作。例如，大尺寸压缩目标针对不太可能再次访问的冷数据。为了说明大尺寸压缩的益处和潜在缺点，我们在图 9 (b) 中展示了使用 Ariadne 进行大尺寸解压缩的最坏情况（即需要解压缩使用大尺寸压缩的数据）。当冷数据被错误预测，并且在被压缩后稍后需要使用它时，就会发生最坏情况。在这种情况下，系统从 zpool 读取与 A 相关的压缩块（A1&A2 和 A3&A4）到主机 CPU 并对其进行解压缩 ①。通过利用大尺寸压缩策略，系统将页面 A1 和 A2 一起解压缩，A3 和 A4 也一起解压缩。解压缩后，系统将所有四个解压缩后的页面写回 DRAM ② 的主存空间，以支持应用 A 的重新打开。因此，当以较大粒度压缩数据时，即使应用只需要压缩块（例如 A1&A2 和 A3&A4）的一小部分，系统也会完整地解压缩这些块。如果解压缩后的页面没有被一起访问，这可能导致 CPU 时间和内存容量的浪费。

通过利用 HotnessOrg 提供的基于热度的数据分离，Ariadne 实现了一种高效的尺寸自适应压缩机制 AdaptiveComp。AdaptiveComp 允许使用单次压缩操作处理多个冷数据页面，同时避免了一次性压缩大量数据的缺点。因此，Ariadne 通过利用 HotnessOrg 和 AdaptiveComp 显著减少了数据压缩和解压缩操作的频率，从而降低了应用重新打开的延迟和 CPU 使用率。为了进一步减轻解压缩延迟对应用重新打开的影响，我们提出通过提前解压缩即将使用的数据来隐藏此延迟，接下来将对此进行说明。

![Figure 9](images/a42-004.png)

图 9：高效大小自适应压缩（AdaptiveComp）的解压缩过程。颜色代表数据页的热度：红色（热）、橙色（温）、蓝色（冷）。由于 ZRAM 和 Ariadne 采用不同的数据组织策略，zpool 中的数据布局在基线 ZRAM 方案和 Ariadne 之间有所不同。

> 本书编者补译图中内容　虚线分隔主存与 Zpool，页、块均为 4kB。主机解压，启动 A。（a）默认 ZRAM 按单页处理，A1、A2 回到主存，B2 与 C4 重组。（b）Ariadne 自适应粒度的最坏情形，A1 到 A4 全部解压回主存。两图的 D5 都在主存，E3、F6 在 Zpool。

### 4.4. 主动与预测性解压缩

我们提出了一种主动解压缩机制，称为 PreDecomp（即预解压缩），以在读取之前高效、主动地执行解压缩操作，从而减少解压缩延迟对读取延迟的负面影响。其挑战在于准确预测最佳的解压缩数据和时机，同时最小化 CPU 和内存容量开销。

**待解压缩数据的快速预测。** 根据第 3 节中的洞察 3，在应用重新打开期间换入匿名数据时，zpool 中的数据访问具有局部性。HotnessOrg 组织并维护所有具有高局部性的热数据和温数据。因此，PreDecomp 可以利用 HotnessOrg 组织的数据布局来准确预测下一个需要解压缩的数据。例如，当需要一个压缩页面时，其后续页面也会被主动预解压缩。由于连续访问两个页面的概率很高（见表 3），我们每次只预解压缩一个压缩页面，从而在确保高准确性的同时，最小化存储预解压缩数据所需的内存容量开销。

**轻量级预解压缩方法。** 为支持预解压缩，Ariadne 在主存中维护一个缓冲区来存储预解压缩的数据。当缓冲区满时，它采用先进先出策略。缓冲区越大，压缩数据在被用于主存之前可以存储的时间就越长。例如，如果缓冲区大小只有一个页面，系统应立即使用预解压缩的数据。否则，数据将被再次压缩。

总之，PreDecomp 利用数据访问模式来确定执行解压缩和换入的最佳时机和数据。通过这种方式，PreDecomp 高效地执行预解压缩操作以缓解读取延迟，从而提升用户体验。

### 4.5. Ariadne 与其他技术的兼容性

我们讨论 Ariadne 与以下内容的兼容性：i) 不同的压缩算法，以及 ii) 其他内存管理方案（例如，内存分配和内存回收方案）。

压缩算法。系统支持多种压缩算法以满足不同目标是非常有价值的。因此，确保与一系列压缩算法的兼容性很重要。Ariadne 兼容多种压缩算法，例如 LZO [71]、LZ4 [70] 和基值差分压缩 [78, 79]。Ariadne 天然支持不同的压缩算法，例如在 LZO 和 LZ4 之间切换，因为它继承了 ZRAM 的接口。压缩算法可能需要通过调整压缩块大小来对接口进行轻微修改，以支持 AdaptiveComp。

对其他内存管理方案的影响。Ariadne 与各种基线内存管理算法兼容，例如现代系统中使用的默认内存分配和内存回收技术。Ariadne 不会影响内存分配过程，因为内存分配仅对可用内存空间进行操作，而 Ariadne 专注于组织数据。然而，Ariadne 会影响内存回收方案。具体来说，在移动系统中，内存回收方案基于 LRU 策略选择待回收的数据（称为受害者数据）。相比之下，Ariadne 的内存回收方案利用我们提出的热度感知数据组织方案（HotnessOrg）来选择受害者数据，通过优先回收冷数据来提升回收效率。Ariadne 也与交换方案优化（如 MARS [34]、FlashVM [80]、Fleet [8] 和 SmartSwap [33]）兼容，因为 Ariadne 与这些方案是互补的。

## 5. 评估方法

实验平台。我们在真实的商用智能手机 Google Pixel 7 [26] 上实现并评估了 Ariadne，该手机搭载最新的 Android 14 操作系统 [27]。表 4 列出了详细的真实系统配置。

表 4：实验平台配置。

| 名称 | 系统 | 内存与存储 |
| --- | --- | --- |
| Google Pixel 7 | CPU: 8 核, 2x 2.85 GHz Cortex-X1 [81] & 2x 2.35 GHz Cortex-A78 [82] & 4x 1.8 GHz Cortex-A55 [83]. Android: 14， Linux 5.10.157 [27] | 12GB DRAM, 128GB 闪存, UFS3.1 |

工作负载。我们通过 MonkeyRunner [84] 运行十款流行应用（Twitter、YouTube、TikTok、Edge、Firefox、Google Earth、Google Maps、BangDream、Angry Birds 和 TwitchTV）来收集移动工作负载轨迹²。使用移动工作负载轨迹使我们的方法和结果具有可重复性，而运行真实应用则会在每次不同测试中产生不同的执行结果。我们将收集到的轨迹用于洞察分析和最终评估结果。例如，我们将轨迹中收集的页面数据作为压缩和解压缩算法的输入，用于先进的 ZRAM 方案和 Ariadne。这样便能以一致且可复现的方式比较压缩时延、解压时延和压缩比。每条轨迹包含页帧号（PFN）、ZRAM 扇区、来源应用编号（UID），以及需要压缩、换入或换出的页面数据。我们共创建十条轨迹。

每条轨迹的采集步骤如下。

1. 从十个应用中选一个作为目标，启动并运行它。
2. 将目标应用切到后台，启动其余九个应用。为收集不同使用情景下的更多信息，我们改变这九个应用的启动顺序，为每个目标应用构造多种（例如三种）使用情景。
3. 重新打开目标应用，收集这次打开的相关信息。

为避免干扰并保证方法可复现，每次采集轨迹时都做三件事。其一，重启手机前关闭全部应用并清除其缓存文件，消除旧缓存文件的影响。其二，重启手机后再次清除缓存，排除主存中可能残留的缓冲数据的影响。其三，使用相同的应用和用户账号，通过 MonkeyRunner [84] 自动测试脚本执行相同的操作序列，避免人为偏差。

为了促进移动压缩交换技术设计与优化方面的进一步研究，我们在 https://github.com/CMU-SAFARI/Ariadne 上开源了所有源代码、轨迹和脚本。

评估方案。我们评估两种压缩交换方案。

1) ZRAM [10, 11, 48, 49]，这是现代 Android 系统中使用的先进压缩交换方案。ZRAM 采用最近最少使用（LRU）[50] 作为选择待压缩数据的默认策略。使用 LRU 时，系统会选择最近最少使用的页面进行压缩。现代 Android 系统通过基于关联应用对数据进行分组来优化内存页面组织。该方案仅支持单页面大小（即 4KB）的压缩，以避免潜在的性能损失（如第 4.3 节所述），并且不允许在系统需要之前解压数据，从而避免内存容量浪费和未使用解压数据时不必要的 CPU 使用。

2) Ariadne 的不同版本，这是我们提出的压缩交换方案。我们在不同配置下评估 Ariadne，其参数如表 5 所示。S 表示 zpool 的大小，设置为 3GB。该参数决定了 zpool 中可存储的最大压缩页面数，从而以两种方式影响用户体验：1) zpool 的大小影响对 NAND 闪存的写入次数及其整体寿命。2) 它影响与重新打开相关的数据放置，从而影响应用重新打开延迟。SmallSize、MediumSize 和 LargeSize 分别表示热列表、温列表和冷列表的压缩块大小。它们作为压缩算法的输入，影响压缩比和压缩时延。第 6 节中，每个 Ariadne 版本的配置都按 SmallSize-MediumSize-LargeSize 记述，例如 1K-2K-16K。

² 近期研究[9, 31]表明，移动用户通常同时运行超过八个应用程序。

表5：Ariadne使用的参数汇总。

| 参数 | 说明 | 设置（B） |
| --- | --- | --- |
| S | ZRAM 分区大小 | 3G |
| SmallSize | 热列表的压缩块大小 | 256,512,1K |
| MediumSize | 温列表的压缩块大小 | 2K,4K |
| LargeSize | 冷列表的压缩块大小 | 16K,32K |

在应用程序重新打开期间，系统会将所有与启动相关的数据加载到主存中。在最佳情况下，所有数据都驻留在主存（DRAM）中。在其他场景中，我们考虑两种情形。第一，热列表的数据位于主存，其他数据位于 ZRAM 或闪存交换空间。第二，所有数据均需从 ZRAM 或闪存交换空间读出。前者不对热列表的数据执行压缩、解压，后者则对所有列表的数据执行这两种操作。我们分别简称这两种情形为 EHL（排除热列表）和 AL（全部列表）。

**评估指标。** 我们用三组主要指标评价 Ariadne。首先评估 Ariadne 对用户体验相关因素的影响，包括应用重新打开的时延，以及压缩和解压占用的 CPU。其次，我们分析了辅助指标，包括压缩/解压延迟、压缩比，以及数据热度级别识别的准确率和覆盖率。第三，我们分析了与完整 Ariadne 实现（不仅仅是压缩/解压）相关的内存容量和 CPU 使用率。

## 6. 评估结果

我们评估了 Ariadne 相较于当前先进的 ZRAM 的有效性。第 6.1 节展示了 Ariadne 对现代移动设备用户体验的整体影响。第 6.2 节通过呈现辅助指标，分析了 Ariadne 关键技术的有效性。第 6.3 节提供了关于压缩块大小配置的敏感性研究。第 6.4 节研究了与完整 Ariadne 实现相关的内存容量和 CPU 使用率。

### 6.1. 对用户体验的影响

有两个指标显著影响移动设备的用户体验：i) 应用重新打开延迟 [1, 8] 和 ii) CPU 使用率，后者直接影响电池续航 [85]。

**应用重新打开延迟。** 图 10 展示了在不同压缩交换方案（即 ZRAM 和具有不同配置的 Ariadne）下，各应用重新打开时的延迟。我们在真实的智能手机 Google Pixel 7 [26] 上实现了 Ariadne，该手机运行 Android 14 操作系统 [27]。我们分别在手机上使用 ZRAM 方案和 Ariadne，执行了在不同数据组织策略（即基线 ZRAM 中的 LRU 和 Ariadne 中的 HotnessOrg）下收集的轨迹。为了展示应用重新打开时延在最优条件下的下界，我们还在一种理想场景（称为 DRAM）下测量了应用重新打开延迟。在该场景中，系统直接从 DRAM 读取所有应用数据（乐观假设 DRAM 足够大，能够容纳所有此类数据），即不存在交换开销。x 轴表示被评估的应用，y 轴表示其重新打开延迟。为了便于阅读，我们报告了从 10 个应用中随机选取的 5 个应用的结果³。

![Figure 10](images/a42-010.png)

图 10：应用重新打开延迟。

> 本书编者补译图中内容　横轴是 Youtube、Twitter、Firefox、GoogleEarth、BangDream。纵轴为应用重新打开时延，0 到 300 ms，每格 50 ms。各组首柱为 ZRAM，末柱为 DRAM。EHL（排除热列表）和 AL（全部列表）各有四种 Ariadne 配置，依次为 512B-2K-16K、1K-2K-16K、1K-4K-16K、256B-2K-32K。

³ 图 10 至 13 及图 15 展示相同的应用。所有应用的结果都公布在我们的 GitHub 仓库 [86] 和论文扩展版附录 [87] 中。

我们有两个关键观察。首先，与 ZRAM 相比，Ariadne 的所有版本（不同配置）都使应用重新打开时延平均缩短约 50%。我们认为，Ariadne 通过减少用户在高频（例如，每天超过 100 次 [3]）切换各种应用时的重新打开延迟，从而提升了用户体验。其次，所有 Ariadne 配置下的重新打开延迟与乐观 DRAM 配置的时延相差都在 10% 以内。这表明 Ariadne 有效地隐藏了主存中压缩交换带来的大部分延迟。第三，在给定相同大小的配置下，EHL 和 AL 之间的性能差异可以忽略不计。例如，在 Ariadne-AL-1K-2K-16K 和 Ariadne-EHL-1K-2K-16K 配置下，YouTube 的重新打开延迟分别为 73 毫秒和 75 毫秒。这是因为 Ariadne 会根据数据的热度级别智能地适应不同的压缩块大小。我们得出结论，Ariadne 有效地降低了应用重新打开延迟，从而显著提升了用户体验。

**CPU 使用率。** 图 11 展示了不同版本 Ariadne 在压缩和解压过程中的 CPU 使用率，这些数据已相对于基线 ZRAM 方案的 CPU 使用率进行了归一化处理。

我们有三项关键发现。首先，所有采用 EHL 的 Ariadne 版本，对于产生更多热数据的应用，都能显著降低压缩和解压过程中的 CPU 使用率。例如，采用 EHL 的 Ariadne 使 YouTube 的 CPU 使用率降低了 25%，Twitter 降低了 30%。其次，采用 AL 并使用较小尺寸压缩（例如 256B-2K-32K）的 Ariadne，其 CPU 使用率与采用 EHL 的 Ariadne 相近。第三，对于产生较少热数据⁴ 的应用，例如 BangDream，采用 EHL 相比 AL 的 CPU 使用率增加了约 3%。这是因为更多的数据使用了更大的尺寸进行压缩。然而，由于温数据和冷数据的访问频率较低，Ariadne 可以通过降低压缩和解压操作的频率，有效抵消大块压缩带来的 CPU 开销。

总体来看，与当前先进的 ZRAM 相比，Ariadne 在全部配置上的 CPU 使用量平均降低约 15%。我们据此认为，Ariadne 与基线 ZRAM 相比显著减少了 CPU 使用量，凸显了 HotnessOrg 和 AdaptiveComp 的效果。

![Figure 11](images/a42-011.png)

图 11：Ariadne 不同版本下压缩和解压缩过程的归一化 CPU 使用率，归一化基准为 ZRAM 下这些过程的 CPU 使用率。

> 本书编者补译图中内容　横轴是 Youtube、Twitter、Firefox、GoogleEarth、BangDream。纵轴为归一化 CPU 时间，0 至 1.2，每格 0.2。EHL（排除热列表）和 AL（全部列表）各有四种 Ariadne 配置，依次为 512B-2K-16K、1K-2K-16K、1K-4K-16K、256B-2K-32K。

⁴ 我们在 GitHub 仓库 [86] 与论文扩展版附录 [87] 中报告了轨迹中各热度级别的数据占比。

### 6.2. Ariadne 的关键技术分析

为了研究 Ariadne 关键技术的有效性，我们通过四个关键辅助指标来考察 Ariadne 如何影响应用重新打开延迟和 CPU 使用率：i) 压缩与解压缩延迟，ii) 压缩比，iii) 应用重新打开时热数据识别的准确率和覆盖率。

压缩与解压缩延迟。图 12 显示了评估应用中数据的压缩和解压缩延迟。我们评估了 Google Pixel 7 支持的 LZO [71] 压缩算法。x 轴代表被评估的应用，y 轴显示其跟踪数据中数据的压缩和解压缩延迟。

![Figure 12](images/a42-012.png)

图 12：使用不同压缩交换方案（即不同版本的 Ariadne 和 ZRAM）时的压缩和解压缩延迟。

> 本书编者补译图中内容　横轴是 Youtube、Twitter、Firefox、GoogleEarth、BangDream。上图压缩时延 0 至 600 ms，每格 100 ms。下图解压时延 0 至 30 ms，每格 5 ms。各组首柱为 ZRAM。EHL（排除热列表）和 AL（全部列表）各有四种 Ariadne 配置，依次为 512B-2K-16K、1K-2K-16K、1K-4K-16K、256B-2K-32K。

我们有两个关键发现。首先，所有版本的 Ariadne 都显著降低了解压缩延迟。例如，与基线 ZRAM 方案相比，采用 1K-2K-16K 配置的 Ariadne 将 YouTube 和 Twitter 的解压缩延迟降低了约 60%，将 BangDream 的解压缩延迟降低了约 90%。这是因为 Ariadne 对频繁解压缩的数据（即热数据和温数据）使用快速、小尺寸的压缩，从而实现了快速解压缩。其次，除 BangDream 外，所有应用的压缩延迟也都有所降低。对于 YouTube 和 Twitter，采用 1K-2K-16K 配置的 Ariadne-EHL 将压缩延迟降低了 20%。这种降低主要归因于对冷数据使用大尺寸压缩，以及减少了热数据上的压缩操作。我们得出结论，Ariadne 显著降低了各种应用的解压缩延迟，这反过来又降低了应用重新打开延迟。

**压缩比。** 图 13 给出了不同应用的数据在不同压缩交换方案下的压缩比。我们有两个观察。第一，采用 1K-4K-16K 的 Ariadne-EHL 在每个应用上都比 ZRAM 有更好的压缩比。这是因为对于各个热度级别的数据，更大的压缩块都能带来更高的压缩比（如第 3 节所述）。第二，采用较小压缩块（512B-2k-16K）的 Ariadne-AL 与 ZRAM 的压缩比接近，因为我们选择配置时兼顾了压缩时延、解压时延和压缩比。我们得出结论，与基线 ZRAM 方案相比，Ariadne 提供了相当甚至更好的压缩比，这可以对应用重新打开延迟和闪存寿命产生积极影响。

![Figure 13](images/a42-013.png)

图 13：不同压缩交换方案下的压缩比。数值越高越好。

> 本书编者补译图中内容　横轴是 Youtube、Twitter、Firefox、GoogleEarth、BangDream。纵轴为压缩比，0 至 5，每格 1。各组首柱为 ZRAM。EHL（排除热列表）和 AL（全部列表）各有四种 Ariadne 配置，依次为 512B-2K-16K、1K-2K-16K、1K-4K-16K、256B-2K-32K。

热数据识别的准确率和覆盖率。图 14 显示了所有被评估应用中热数据识别的覆盖率和准确率。覆盖率指的是应用重新打开时正确预测数据的百分比，而准确率则表示热列表中将要在下次被使用的数据百分比，包括在重新打开和执行期间使用的数据。我们有两个关键发现。首先，Ariadne 对热数据的覆盖率平均约为 70%。当热数据被错误地归类为温数据或冷数据时，它会被以更大的尺寸压缩，这可能导致更长的解压缩延迟（详见第 6.3 节）。其次，热数据识别的准确率约为 92%。这意味着我们的预测为将所有数据存储在主存的热列表中带来了很小的代价，因为 92% 的已存储热数据将在下一次应用重新打开或执行中被使用。

![Figure 14](images/a42-014.png)

图 14：Ariadne 热数据识别方法在不同应用上的覆盖率和准确率。

> 本书编者补译图中内容　横轴依次是 Youtube、Twitter、Firefox、GoogleEarth、BangDream、TikTok、GoogleMaps、Edge、AngryBird、TwitchTV 及平均值（AVG）。蓝柱为覆盖率，粉柱为准确率。纵轴为 0% 到 100%，每格 20 个百分点。

### 6.3. 敏感性研究

我们分析了压缩块大小对 Ariadne 中压缩/解压缩延迟和压缩比的影响。我们评估了两个示例配置来说明压缩块配置对压缩、解压时延及压缩比的影响，见图 15。图15的x轴代表所有三个子图中针对的应用。y轴分别显示：(a) 压缩延迟，(b) 解压延迟，以及(c) 来自目标应用轨迹数据的压缩比。

我们有两个发现。首先，为不同热度的数据选择不合适的压缩块大小，要么会增加压缩和解压延迟，要么会降低压缩比。其次，对于冷数据，使用非常大的压缩块可以在不增加解压缩延迟代价的情况下提高压缩比。然而，如果数据剖析不准确，这也可能带来显著的性能损失风险。如果热数据或温数据被错误分类为冷数据，它们将使用更大的块大小进行压缩，导致更长的解压缩延迟，并在应用程序重新打开时带来更差的用户体验。因此，即使对于冷数据，我们也避免使用过大的块大小（例如，≥ 64K）。

![Figure 15](images/a42-015.png)

图15：ZRAM、Ariadne-AL-1K-4K-64K和Ariadne-AL-256-1K-4K方案下压缩延迟(a)、解压缩延迟(b)和压缩比(c)的敏感性研究。

> 本书编者补译图中内容　三图均依次列 Youtube、Twitter、Firefox、GoogleEarth、BangDream，蓝色为 ZRAM，橙色为 1K-4K-64K，黄色为 256-1K-4K。（a）压缩时延 0 至 600 ms，每格 100 ms。（b）解压时延 0 至 30 ms，每格 5 ms。（c）压缩比 0 至 5，每格 1。

### 6.4. 开销分析

我们分析了所有三种技术（HotnessOrg、AdaptiveComp和PreDecomp）的内存容量和CPU开销。首先，HotnessOrg实现了热度感知的数据组织，而无需实际移动数据。相反，它通过在压缩时操作LRU列表来采用一种新的数据选择策略。此策略不影响应用程序执行、重新打开延迟或能耗，因为它仅涉及对LRU列表的操作，与基准ZRAM系统相比，仅略微增加了这些操作。具体来说，当重新打开一个新应用程序时，Ariadne会增加LRU列表操作，将先前应用程序的部分热数据移动到温数据列表中。由于LRU列表操作比交换[5,33]快得多（例如，快100倍[88]），因此其开销可以忽略不计。

其次，如果 AdaptiveComp 将在不同时刻使用的数据压缩到一起，就可能带来内存容量与 CPU 开销，如第 4.3 节所述。因此，对于热数据和温数据，我们使用小尺寸（即小于一个页面）压缩，确保所有解压后的数据将被一起使用，从而不会产生开销。由于冷数据识别准确率高（如图 14 所示），其再次被访问的可能性很低，因此冷数据上的开销可以忽略不计。第三，如果预解压的预测不准确，PreDecomp 可能会导致内存容量开销和能耗增加。为了最小化这些开销，我们只预解压一个页面，从而确保高预测准确率，如表 3 所示。总之，Ariadne 在计算和内存空间方面的开销很小。

## 7. 相关工作

据我们所知，Ariadne 是首个根据数据的热度级别采用不同压缩块大小，同时基于数据局部性特征执行推测性解压，以提升移动设备上压缩交换方案性能的工作。第 6 节已将 Ariadne 与先进的 ZRAM 方案 [10] 做了充分比较。本节我们将相关工作分为两大类进行讨论：基于闪存的交换方案和新兴的基于非易失性内存（NVM）的交换方案。

**基于闪存的交换方案。** 多项先前工作[6,8,34,37,40,69,80,89–91]探索了将基于闪存的存储用作主存的扩展。虽然这样做增加了内存容量，但由于写入次数增加，也缩短了闪存的寿命。一些先前工作[8,34]旨在通过减少Android运行时垃圾回收器对页面交换造成的干扰来减少对闪存的写入。MARS[34]跟踪经历过运行时垃圾回收的页面，并避免对这些页面执行交换操作。MARS还采用了多种闪存感知技术来加速交换操作。Fleet[8]仅对后台应用程序中即将失效的数据执行运行时垃圾回收，以减少对长生命周期前台应用程序数据的不必要交换操作。为了进一步降低交换延迟，SmartSwap[33]预测最不常用的应用程序，并提前将这些应用程序的数据动态交换到基于闪存的交换空间。FlashVM[80]修改了页面分配、读取和写回路径上的分页系统，以优化存储设备的使用，实现快速交换。基于闪存的交换方案通常侧重于通过数据过滤或高效的页面写回机制来最小化闪存写入或加速交换操作。相比之下，Ariadne的核心思想是通过根据数据的热度级别使用不同的压缩块大小，同时基于数据局部性特征执行推测性解压缩，来降低压缩、解压缩、换入和换出操作的频率和延迟。Ariadne可以与这些先前的基于闪存的交换方案结合使用。

几项基于ZSWAP的工作[5,92,93]旨在同时利用主存压缩方案（例如ZRAM）[10,11,48,49] 和闪存交换空间来减少闪存写入。ZSWAP [5, 92, 93] 的核心思想是先将页面移入 zpool，随后将其换出到二级存储，容纳新进来的页面。Ariadne 已整合 ZSWAP（见第 4 节）。

ZSWAP 的一个优化方案 ezswap [5] 有两个关键特性：1) 同时压缩匿名数据和文件数据，以及 2) 估算压缩比以有选择地决定压缩哪个页面。第一个特性可以与 Ariadne 结合使用。虽然第二个特性可以提高 zpool 的效率，但其代价是额外的压缩延迟，并可能影响应用重新打开的延迟。我们的评估显示，ezswap 的压缩比估算开销占压缩总延迟的比例高达 16.7%。Ariadne 通过为热数据和冷数据使用不同的压缩块大小，避免了高开销的压缩比估算。

新兴的基于 NVM 的交换方案。先前的一些工作 [32,33,38,39,41–43,94] 研究了如何为移动设备高效地启用基于交换的 NVM。这些工作旨在通过分离热数据和冷数据，并有效利用硬件特性来提升交换方案的性能。例如，CAUSE [38] 提出了一种针对移动设备的混合内存架构，该架构根据数据的关键性，智能地在 DRAM 或 NVM 之间进行分配。另外两项先前的工作 [39, 41] 为 Android 设备使用了基于 NVM 的交换空间，利用冷热数据管理来高效处理 DRAM 与 NVM 之间的交换。这些工作并未利用压缩延迟与压缩比之间的权衡来应对具有不同数据热度或关键性的移动工作负载。Ariadne 是对这些新兴的基于 NVM 的交换方案的补充。

## 8. 结论

用于管理移动设备上有限主存容量的最先进压缩交换方案，会导致应用重新打开耗时增加和 CPU 使用率升高。为了解决这个问题，我们为移动设备引入了一种新的压缩交换方案，称为 Ariadne。Ariadne 根据数据的热度级别采用不同的压缩块大小，同时基于数据局部性特征执行推测性解压缩，以提升压缩交换方案的性能。我们在一个运行先进的 Android 操作系统的真实商用智能手机上实现并评估了 Ariadne。我们的实验评估结果表明，Ariadne 在应用重新打开延迟和 CPU 使用率两方面均超越了先进的交换方案。

## 致谢

我们感谢 HPCA 2025 的匿名审稿人给予的鼓励性反馈。我们感谢 SAFARI 研究组成员提供了激励人心的学术环境与反馈。我们感谢来自工业合作伙伴的慷慨捐赠，包括 Google、华为、英特尔和微软。本研究部分得到了半导体研究公司 (SRC)、ETH 未来计算实验室 (EFCL) 以及新兴智能系统 AI 芯片中心 (ACCESS) 的支持。

## 参考文献

[1] N. Lebeck, A. Krishnamurthy, H. M. Levy, and I. Zhang, “End the Senseless Killing: Improving Memory Management for Mobile Operating Systems,” in USENIX ATC, 2020.

[2] FinacesOnline, “Number of Smartphone and Mobile Phone Users Worldwide in 2024: Demographics, Statistics, Predictions,” https://financesonline.com/number-of-smartphone-users-worldwide/, 2024.

[3] T. Deng, S. Kanthawala, J. Meng, W. Peng, A. Kononova, Q. Hao, Q. Zhang, and P. David, “Measuring Smartphone Usage and Task Switching with Log Tracking and Self-Reports,” Mobile Media & Communication, 2019.

[4] Linux Foundation, “Concepts Overview of Linux,” https://www.kernel.org/doc/html/latest/admin-guide/mm/concepts.html#anonymous-memory, 2024.

[5] J. Kim, C. Kim, and E. Seo, “ezswap: Enhanced compressed swap scheme for mobile devices,” IEEE Access, 2019.

[6] S. Bergman, N. Cassel, M. Bjørling, and M. Silberstein, “ZNSwap:un-Block your Swap,” in USENIX ATC, 2022, pp. 1–18.

[7] S. Son, S. Y. Lee, Y. Jin, J. Bae, J. Jeong, T. J. Ham, J. W. Lee, and H. Yoon, “ASAP: Fast Mobile Application Switch via Adaptive Prepaging,” in USENIX ATC, 2021.

[8] J. Huang, Y. Zhang, J. Qiu, Y. Liang, R. Ausavarungnirun, Q. Li, and C. J. Xue, “More Apps, Faster Hot-Launch on Mobile Devices via Fore/Background-Aware GC-Swap Co-design,” in ASPLOS, 2024.

[9] Y. Liang, J. Li, R. Ausavarungnirun, R. Pan, L. Shi, T.-W. Kuo, and C. J. Xue, “Acclaim: Adaptive Memory Reclaim to Improve User Experience in Android Systems,” in USENIX ATC, 2020.

[10] N. Gupta, “ZRAM: Compressed RAM Based Block Devices. Linux Foundation, San Francisco, CA, USA. [Online],” https://www.kernel.org/doc/Documentation/blockdev/zram.txt, 2021.

[11] M. K. Johnson, “An Introduction to Block Device Drivers. Linux Foundation, Linux Journal [Online],” https://www.linuxjournal.com/article/2890, 1995.

[12] Linux Patch, “Zoop Patch: ZRAM Use Common Zpool Interface. [online],” 2019, https://patchwork.kernel.org/project/linux-mm/patch/20191010232030.af6444879413e76a780cd27e@gmail.com/#22936275.

[13] C. Shin, J.-H. Hong, and A. K. Dey, “Understanding and Prediction of Mobile Application Usage for Smart Phones,” in UbiComp, 2012.

[14] P. Leroux, K. Roobroeck, B. Dhoedt, P. Demeester, and F. De Turck, “Mobile Application Usage Prediction through Context-Based Learning,” JAISE, 2013.

[15] Z. Shen, K. Yang, W. Du, X. Zhao, and J. Zou, “Deepapp: A Deep Reinforcement Learning Framework for Mobile Application Usage Prediction,” in SenSys, 2019.

[16] M. Matsumoto, R. Kiyohara, H. Fukui, M. Numao, and S. Kurihara, “Proposition of the Context-Aware Interface for Cellular Phone Operations,” in INSS, 2008.

[17] R. Baeza-Yates, D. Jiang, F. Silvestri, and B. Harrison, “Predicting The Next App That You Are Going To Use,” in WSDM, 2015.

[18] N. Natarajan, D. Shin, and I. S. Dhillon, “Which APP will You Use Next? Collaborative Filtering with Interactional Context,” in RecSys, 2013.

[19] A. Parate, M. Böhmer, D. Chu, D. Ganesan, and B. M. Marlin, “Practical Prediction and Prefetch for Faster Access to Applications on Mobile Phones,” in UbiComp, 2013.

[20] Y. Wang, X. Liu, D. Chu, and Y. Liu, “EarlyBird: Mobile Prefetching of Social Network Feeds via Content Preference Mining and Usage Pattern Analysis,” in MobiHoc, 2015.

[21] J. Lee, K. Lee, E. Jeong, J. Jo, and N. B. Shroff, “CAS: Context-Aware Background Application Scheduling in Interactive Mobile Systems,” IEEE Journal on Selected Areas in Communications, 2017.

[22] K. Zhu, X. He, B. Xiang, L. Zhang, A. Pattavina et al., “How Dangerous Are Your Smartphones? App Usage Recommendation with Privacy Preserving,” MIS, 2016.

[23] I. Shklovski, S. D. Mainwaring, H. H. Skúladóttir, and H. Borgthorsson, “Leakiness and Creepiness in App Space: Perceptions of Privacy and Mobile App Use,” in SIGCHI, 2014.

[24] K. Martin and K. Shilton, “Putting Mobile Application Privacy in Context: An Empirical Study of User Privacy Expectations for Mobile Devices,” The Information Society, 2016.

[25] D. Chu, A. Kansal, and J. Liu, “Fast App Launching for Mobile Devices Using Predictive User Context,” in ACM MobiSys, 2012.

[26] Google, “Google Pixel 7 Introduction,” https://en.wikipedia.org/wiki/Pixel_7, 2022.

[27] Android, “Android 14 Release Notes,” https://developer.android.com/about/versions/14, 2023.

[28] C. Newsroom, “Google’s Android Becomes the World’s Leading Smartphone Platform.” https://www.canalys.com/newsroom/google

[29] “The linux kernel archives.” https://www.kernel.org/.

[30] Y. Liang, R. Pan, D. Yajuan, C. Fu, L. Shi, T.-W. Kuo, and C. Xue, “Read-Ahead Efficiency on Mobile Devices: Observation, Characterization, and Optimization,” IEEE TC, 2020.

[31] Y. Liang, R. Pan, T. Ren, Y. Cui, R. Ausavarungnirun, X. Chen, C. Li, T.-W. Kuo, and C. J. Xue, “CacheSifter: Sifting Cache Files for Boosted Mobile Performance and Lifetime,” in FAST, 2022.

[32] D. Liu, K. Zhong, X. Zhu, Y. Li, L. Long, and Z. Shao, “Non-Volatile Memory based Page Swapping for Building High-Performance Mobile Devices,” IEEE TC, 2017.

[33] X. Zhu, D. Liu, K. Zhong, J. Ren, and T. Li, “SmartSwap: High-Performance and User Experience Friendly Swapping in Mobile Systems,” in DAC, 2017.

[34] W. Guo, K. Chen, H. Feng, Y. Wu, R. Zhang, and W. Zheng, “MARS: Mobile Application Relaunching Speed-up through Flash-Aware Page Swapping,” IEEE TC, 2015.

[35] A. Boroumand, S. Ghose, Y. Kim, R. Ausavarungnirun, E. Shiu, R. Thakur, D. Kim, A. Kuusela, A. Knies, P. Ranganathan et al., “Google Workloads for Consumer Devices: Mitigating Data Movement Bottlenecks,” in ASPLOS, 2018.

[36] C. Li, Y. Liang, R. Ausavarungnirun, Z. Zhu, L. Shi, and C. J. Xue, “ICE: Collaborating Memory and Process Management for User Experience on Resource-Limited Mobile Devices,” in EuroSys, 2023.

[37] X. Zhu, D. Liu, L. Liang, K. Zhong, L. Long, M. Qiu, Z. Shao, and E. H.-M. Sha, “Revisiting Swapping in Mobile Systems with SwapBench,” FGCS, 2017.

[38] Y. Kim, M. Imani, S. Patil, and T. S. Rosing, “CAUSE: Critical Application Usage-Aware Memory System Using Non-Volatile Memory for Mobile Devices,” in ICCAD, 2015.

[39] K. Zhong, D. Liu, L. Long, J. Ren, Y. Li, and E. H.-M. Sha, “Building NVRAM-Aware Swapping through Code Migration in Mobile Devices,” TPDS, 2017.

[40] J. Kim and H. Bahn, “Analysis of Smartphone I/O Characteristics—Toward Efficient Swap in a Smartphone,” IEEE Access, 2019.

[41] J. Kim and H. Bahn, “Comparison of Hybrid and Hierarchical Swap Architectures in Android by Using NVM,” JSTS, 2018.

[42] G. F. Oliveira, S. Ghose, J. Gómez-Luna, A. Boroumand, A. Savery, S. Rao, S. Qazi, G. Grignou, R. Thakur, E. Shiu et al., “Extending Memory Capacity in Consumer Devices with Emerging Non-Volatile Memory: An Experimental Study,” arXiv:2111.02325, 2021.

[43] G. F. Oliveira, S. Ghose, J. Gómez-Luna, A. Boroumand, A. Savery, S. Rao, S. Qazi, G. Grignou, R. Thakur, E. Shiu et al., “Extending Memory Capacity in Consumer Devices with Emerging Non-Volatile Memory: An Experimental Study,” IEEE Access, 2023.

[44] Y. Cai, S. Ghose, E. F. Haratsch, Y. Luo, and O. Mutlu, “Error Characterization, Mitigation, and Recovery in Flash Memory-Based Solid-State Drives,” Proceedings of the IEEE, 2017.

[45] Y. Luo, Y. Cai, S. Ghose, J. Choi, and O. Mutlu, “WARM: Improving NAND Flash Memory Lifetime with Write-Hotness Aware Retention Management,” in MSST, 2015.

[46] Android, “Memory Allocation Procedure Among Processes,” https://developer.android.com/topic/performance/memory-management, 2023.

[47] Apple, “iOS Memory Deep Dive,” 2018, https://developer.apple.com/videos/play/wwdc2018/416//.

[48] Linux Foundation, “In-kernel Memory Compression,” 2013, https://lwn.net/Articles/545244/.

[49] Linux Foundation, “3.14 Merge Window Part 3,” 2014, https://lwn.net/Articles/583681/.

[50] Linux Foundation, “Least-Recently-Used (LRU) Algorithm in Linux Kernel,” https://www.kernel.org/doc/Documentation/vm/zswap.txt, 2021.

[51] N. Gupta, “Zram Read and Write Unit,” https://www.kernel.org/doc/Documentation/blockdev/zram.txt, 2024.

[52] “OPPO Smartphones,” https://www.oppo.com/cn/smartphones/.

[53] Google, “Google Pixel 5 Introduction,” https://en.wikipedia.org/wiki/Pixel_5, 2020.

[54] Samsung Community, “What is ZRAM in Smartphone Galaxy S,” https://r2.community.samsung.com/t5/Galaxy-S/What-is-Z-RAM/td-p/10787922.

[55] N. Jakob, “Response Times: The Three Important Limits,” https://www.nngroup.com/articles/response-times-3-important-limits/, 1993.

[56] Android, “Perfetto - System Profiling, App Tracing and Trace Analysis,” https://perfetto.dev/, 2023.

[57] K. Zhong, D. Liu, L. Liang, X. Zhu, L. Long, Y. Wang, and E. H.-M. Sha, “Energy-Efficient in-Memory Paging for Smartphones,” IEEE TCAD, 2015.

[58] M. Hort, M. Kechagia, F. Sarro, and M. Harman, “A Survey of Performance Optimization for Mobile Applications,” TSE, 2021.

[59] Y.-C. Chang, W.-M. Chen, P.-C. Hsiu, Y.-Y. Lin, and T.-W. Kuo, “Lsim: Ultra Lightweight Similarity Measurement for Mobile Graphics Applications,” in DAC, 2019.

[60] D. T. Nguyen, G. Zhou, X. Qi, G. Peng, J. Zhao, T. Nguyen, and D. Le, “Storage-Aware Smartphone Energy Savings,” in UbiComp, 2013.

[61] W. Yin, M. Xu, Y. Li, and X. Liu, “LLM as a System Service on Mobile Devices,” arXiv preprint arXiv:2403.11805, 2024.

[62] A. Karapantelakis, P. Alizadeh, A. Alabassi, K. Dey, and A. Nikou, “Generative AI in Mobile Networks: A Survey,” Annals of Telecommunications, 2024.

[63] H. Wen, Y. Li, G. Liu, S. Zhao, T. Yu, T. J.-J. Li, S. Jiang, Y. Liu, Y. Zhang, and Y. Liu, “Empowering LLM to Use Smartphone for Intelligent Task Automation,” arXiv preprint arXiv:2308.15272, 2023.

[64] M. Yavuz, E. Çorbacıoğlu, A. N. Başoğlu, T. U. Daim, and A. Shaygan, “Augmented Reality Technology Adoption: Case of a Mobile Application in Turkey,” Technology in Society, 2021.

[65] K. Perera, A. Gamage, M. Jawahir, G. Dias, and K. Sandaruwan, “Augmented Reality Supported Self-help Interventions for Psychological and Physiological Acute Stress,” in FTC, 2021.

[66] S. Criollo-C, D. Abad-Vásquez, M. Martic-Nieto, F. A. Velásquez-G, J.-L. Pérez-Medina, and S. Luján-Mora, “Towards a New Learning Experience through a Mobile Application with Augmented Reality in Engineering Education,” Applied Sciences, 2021.

[67] H. F. Hanafi, M. H. Abd Wahab, K.-T. Wong, A. Z. Selamat, M. H. M. Adnan, and F. H. Naning, “Mobile Augmented Reality Hand Wash (MARHw): Mobile Application to Guide Community to Ameliorate Handwashing Effectiveness to Oppose COVID-19 Disease,” IJIE, 2020.

[68] Android, “Power Rails,” https://developer.android.com/studio/profile/power-profiler, 2021.

[69] C. Li, L. Shi, Y. Liang, and C. J. Xue, “SEAL: User Experience-Aware Two-Level Swap for Mobile Devices,” IEEE TCAD, 2020.

[70] K. Lee, “”LZ4 Compression and Improving Boot Time,” https://events.static.linuxfound.org/sites/events/files/lcjpcojp13_klee.pdf, 2013.

[71] M. F. Oberhumer, “LZO Real-time Data Compression Library,” https://www.oberhumer.com/opensource/lzo/, 2017.

[72] Y. Mao, Y. Cui, T.-W. Kuo, and C. J. Xue, “Trace: A Fast Transformer-Based General-Purpose Lossless Compressor,” in WWW, 2022.

[73] M. Mahoney, “Large Text Compression Benchmark,” https://www.mattmahoney.net/dc/text.html, 2011.

[74] V. Young, S. Kariyappa, and M. K. Qureshi, “CRAM: Efficient Hardware-Based Memory Compression for Bandwidth Enhancement,” arXiv preprint arXiv:1807.07685, 2018.

[75] D. R. Carvalho and A. Seznec, “Understanding Cache Compression,” TACO, 2021.

[76] Linux Documents, “Page Frame Reclamation.” [Online]. Available: https://www.kernel.org/doc/gorman/html/understand/understand013.html

[77] Linux Foundation, “Memory Cgroup Documentation,” https://www.kernel.org/doc/Documentation/cgroup-v1/memory.txt, 2013.

[78] G. Pekhimenko, V. Seshadri, O. Mutlu, P. B. Gibbons, M. A. Kozuch, and T. C. Mowry, “Base-delta-immediate Compression: Practical Data Compression for On-Chip Caches,” in PACT, 2012.

[79] G. Pekhimenko, V. Seshadri, Y. Kim, H. Xin, O. Mutlu, P. B. Gibbons, M. A. Kozuch, and T. C. Mowry, “Linearly Compressed Pages: A Low-Complexity, Low-Latency Main Memory Compression Framework,” in in MICRO, 2013.

[80] M. Saxena and M. M. Swift, “FlashVM: Virtual Memory Management on Flash,” in USENIX ATC, 2010.

[81] P. Dempsey, “Reviews-Consumer Technology. The Teardown: Xiaomi MiII smartphone,” Engineering & Technology, 2021.

[82] A. Al-Shaikh, A. Shaheen, M. R. Al-Mousa, K. Alqawasmi, A. S. Al Sherideh, and H. Khattab, “A Comparative Study on the Performance of 64-bit ARM Processors.” JIMT, 2023.

[83] H. Seo, P. Sanal, A. Jalali, and R. Azarderakhsh, “Optimized Implementation of SIKE Round 2 on 64-bit ARM Cortex-A Processors,” IEEE Transactions on Circuits and Systems I: Regular Papers, 2020.

[84] Android, “Monkeyrunner Tool,” https://developer.android.com/studio/test/monkeyrunner, 2021.

[85] P. K. D. Pramanik, N. Sinhababu, B. Mukherjee, S. Padmanaban, A. Maity, B. K. Upadhyaya, J. B. Holm-Nielsen, and P. Choudhury, “Power Consumption Analysis, Measurement, Management, and Issues: A State-of-the-art Review of Smartphone Battery and Energy Usage,” IEEE Access, 2019.

[86] “Ariadne GitHub Repository,” https://github.com/CMU-SAFARI/Ariadne, 2025.

[87] Y. Liang, A. Shen, C. J. Xue, R. Pan, H. Mao, N. M. Ghiasi, Q. Jiang, R. Nadig, L. Li, R. Ausavarungnirun, M. Sadrosadati, and O. Mutlu, “Ariadne: A Hotness-Aware and Size-Adaptive Compressed Swap Technique for Fast Application Relaunch and Reduced CPU Usage on Mobile Devices,” in arXiv, 2025.

[88] PHISON Blog, “Important Differences Between SSDs with and without DRAM,” 2024. [Online]. Available: https://phisonblog.com/dram-or-not-the-difference-between-dram-and-dram-less-ssds-and-why-it-matters/

[89] S.-H. Kim, J. Jeong, and J.-S. Kim, “Application-Aware Swapping for Mobile Systems,” TECS, 2017.

[90] “What is RAM Plus and How to Use It?” 2022, https://www.samsung.com/sg/support/mobile-devices/what-is-ram-plus-and-how-to-use-it/.

[91] “How to Use Xiaomi Virtual RAM to Speed Up Your Device?” 2022, https://xiaomiui.net/how-to-use-xiaomi-virtual-ram-to-speed-up-your-device-31416/.

[92] S.Jennings, “ZSWAP is a Lightweight Compressed Cache for Swap Pages,” https://www.kernel.org/doc/Documentation/vm/zswap.txt.

[93] J. Han, S. Kim, S. Lee, J. Lee, and S. J. Kim, “A Hybrid Swapping Scheme Based On Per-Process Reclaim for Performance Improvement of Android Smartphones,” IEEE Access, 2018.

[94] K. Zhong, T. Wang, X. Zhu, L. Long, D. Liu, W. Liu, Z. Shao, and E. H.-M. Sha, “Building High-Performance Smartphones Via Non-Volatile Memory: The Swap Approach,” in EMSOFT, 2014.
