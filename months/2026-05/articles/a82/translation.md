
[Source page 1]

Ariadne:一种热感知和大小自适应压缩交换技术,可快速重新启动应用程 序并减少移动设备上的 CPU 使用率

梁宇§沉傲峰§薛春 ‡潘日伟†毛海宇 ¶尼卡·曼苏里·吉亚西§

青察 我江S拉克什·纳迪格§雷力†拉查塔·奥萨瓦伦尼伦*⋆穆罕默德·萨德罗萨达蒂§奥努尔·穆特鲁§

§ETH Zürich ‡MBZUAI †City University of Hong Kong ¶King’s College London S University of Science and Technology of China ⋆MangoBoost

As the memory demands of individual mobile applications continue to grow and the number of concurrently running ap-plications increases, available memory on mobile devices is becoming increasingly scarce. When memory pressure is high, current mobile systems use a RAM-based compressed swap scheme (called ZRAM) to compress unused execution-related data (called anonymous data in Linux) in main memory. This approach avoids swapping data to secondary storage (NAND flash memory) or terminating applications, thereby achieving shorter application relaunch latency. In this paper, we observe that the state-of-the-art ZRAM scheme prolongs relaunch latency and wastes CPU time be-cause it does 不是 differentiate between hot and cold data or leverage different compression chunk sizes and data locality. We make three new observations. First, anonymous data has different levels of hotness. Hot data, used during application relaunch, is usually similar between consecutive relaunches. Second, when compressing the same amount of anonymous data, small-size compression is very fast, while large-size com-pression achieves a better compression ratio. Third, there is locality in data access during application relaunch. Based on these observations, we propose a hotness-aware and size-adaptive compressed swap scheme, Ariadne, for mobile devices to mitigate relaunch latency and reduce CPU usage. Ari-adne incorporates three key techniques. First, a low-overhead hotness-aware data organization scheme aims to quickly iden-tify the hotness of anonymous data without significant overhead. Second, a size-adaptive compression scheme uses different com-pression chunk sizes based on the data’s hotness level to ensure fast decompression of hot and warm data. Third, a proactive decompression scheme predicts the next set of data to be used and decompresses it in advance, reducing the impact of data swapping back into main memory during application relaunch. We implement and evaluate Ariadne on a commercial smart-phone, Google Pixel 7 with the latest Android 14. Our ex-perimental evaluation results show that, on average, Ariadne reduces application relaunch latency by 50% and decreases the CPU usage of compression and decompression procedures by 15% compared to the state-of-the-art compressed swap scheme for mobile devices.

一、简介 移动设备是我们日常生活中不可或缺的一部分,用户经常 重新启动和运行各种应用程序以满足

*This work was done before the author joined MangoBoost.

他们的多样化需求[1-3]。为了满足用户对无缝、快速应用 程序重新启动的期望,移动系统在主内存中保留所有与执 行相关的数据(在 Linux [4] 中称为 anonymous data),例 如堆栈和堆。这种做法称为 keeping applications alive in the background [1, 5–8],可以 更快地重新启动。然而,这也导致每个应用程序对主存储 器容量的要求很高。

随着移动应用程序对内存容量的需求不断增长以及同时 运行的应用程序数量的增加,可用内存正成为移动设备上 日益稀缺的资源 [1, 7–9]。当内存容量压力较大时,当前 的移动系统使用称为 ZRAM [10, 11]) 的 RAM-based compressed swap scheme ( 将未使用的匿名数据压缩到称 为 zpool [12] 的特定内存区域,而不是直接将数据交换到 辅助存储(即 NAND 闪存)中。这种方法实现了更短的 应用程序重新启动延迟,因为解压缩比将数据从辅助存储 交换到主内存并重新启动终止的应用程序要快得多。

我们观察到,由于两个主要原因,最先进的 ZRAM 方案 仍然会延长重新启动延迟并浪费 CPU 时间。首先,它不 区分冷热数据,导致频繁且不必要的压缩和解压。即使有 足够的可用内存空间,系统也可能会在应用程序处于后台 时压缩热数据,并在返回前台时解压缩热数据。不必要的 压缩和解压不仅会延长应用程序的重新启动时间,还会浪 费 CPU 资源。其次,它没有利用不同的压缩块大小和数 据局部性,导致应用程序重新启动期间压缩和解压缩时间 较长。由于用户通常每天在应用程序之间切换超过 100 次 [3],这些频繁的长延迟重新启动可能会对移动设备上的整 体用户体验产生负面影响 [13-25]。

这项工作的目标是最大限度地减少应用程序重新启动延 迟并减少浪费的 CPU 使用率,同时最大限度地增加实时 后台应用程序的数量以增强用户体验。为了实现这一目标 ,我们描述了真实现代手机(即 Google Pixel 7 [26])上使 用的真实移动应用程序的匿名数据。我们的实验表征产生 了三个新的观察结果。首先,我们将匿名数据分为三类: i)热数据,在重新启动期间使用并影响重新启动延迟; ii ) 热数据,可能在应用程序重新启动后执行期间使用;

1

a rX

iv

.O S

[Source page 2]

iii) 冷数据,通常不再使用。我们观察到,连续重新启动 之间的热数据通常是相似的。其次,当压缩相同数量的匿 名数据时,小尺寸压缩(将数据压缩为较小的块)速度非 常快,而大尺寸压缩可以实现更好的压缩比。第三,在应 用程序重新启动期间交换匿名数据时,zpool 中的数据访 问存在局部性,这意味着数据往往存储在 zpool 中连续或 附近的内存位置中。因此,我们可以预测重新启动开始时 要使用的下一组数据。

基于这些观察,我们为移动设备提出了一种新的热感知 和大小自适应压缩交换方案,称为 Ariadne,它包含三个 关键技术:首先,低开销的热感知数据组织方案旨在分离 热数据和冷数据。 Ariadne 尝试在主内存中维护热数据和 压缩的温数据,同时将压缩的冷数据交换到辅助存储。其 次,大小自适应压缩方案利用不同的压缩块大小。它对识 别出的热数据和温数据使用小尺寸压缩以确保快速重新启 动和执行,同时对冷数据使用大尺寸压缩以实现高压缩比 。第三,主动解压缩方案可以预测下一组要使用的数据, 并提前对这些数据执行解压缩,进一步减轻数据换回主内 存和解压缩延迟对应用程序重新启动的负面影响。

我们在带有最新 Android 14 操作系统 [27] 的商用智能 手机 Google Pixel 7 [26] 上实现并评估了 Ariadne。我们使 用 30 多种常用并发运行移动应用程序的组合来测试 Ariad ne。我们的实验评估结果表明,与最先进的移动设备压缩 交换方案相比,Ariadne 平均将应用程序重新启动延迟降 低了 50%,并将压缩和解压缩过程的 CPU 使用率降低了 15%。

这项工作做出了以下主要贡献: • 我们是第一个定量展示移动系统中最先进的压缩交换方 案的低效率的人,强调其较长的应用程序重新启动延迟 和较高的 CPU 使用率,并确定这些问题的根本原因。

• 我们从真实的移动应用程序中得出了三个新的观察结果 。首先,应用程序重新启动期间使用的数据在连续重新 启动之间通常是相似的。其次,当压缩相同数量的匿名 数据时,小尺寸压缩速度非常快,而大尺寸压缩则实现 更好的压缩比。第三,在应用程序重新启动期间交换匿 名数据时,数据访问存在局部性。

• 我们为移动设备提出了一种新的热点感知和大小自适应 压缩交换方案 Ariadne。该方案结合了三个关键技术: 低开销热度识别、大小自适应压缩以及主动和预测解压 缩。

• 我们在具有尖端技术的真实智能手机上评估 Ariadne

安卓操作系统。我们的评估结果表明,我们的解决方案 在应用程序重新启动延迟和 CPU 使用率方面都超越了 最先进的技术。为了促进移动压缩交换技术的设计和优 化的进一步研究,我们在 https://github.com/CMU-SAFA RI/Ariadne 上开源了我们的实现。

2. 背景和动机 与通用服务器相比,移动设备具有独特的功能,例如更少 的前台应用程序、更小的 DRAM 和闪存容量以及有限的 功率预算。然而,移动系统,尤其是 Android [28],是建 立在 Linux 内核 [29] 之上的,最初是为服务器设计的。因 此,Android 系统中的许多现有方案 [1,7,9,30] 与移动工作 负载不太匹配,导致性能不佳、设备寿命缩短 [31-34] 以 及能耗增加 [35]。本节重点介绍低效的 ZRAM 方案 [10, 11 ] 对 Android 系统的不利影响,特别关注应用程序重新启 动延迟和能源效率。

2.1.应用程序启动和执行 我们首先简要描述移动应用程序启动过程,然后解释如何 使应用程序在移动系统中保持活动状态。

移动应用程序启动。应用程序启动延迟是用于评估移动设 备上的用户体验的关键指标之一[7, 13–16]。它直接反映了 系统的响应能力和流畅度,因为更快的启动时间有助于更 即时和无缝的用户体验。应用程序启动有两种类型: cold launch 和 hot launch。冷启动应用程序涉及两个主要 步骤:i) 为应用程序创建一个或多个进程,ii) 将应用程序 的数据读入主内存。相反,热启动意味着从后台启动应用 程序,因此不需要创建进程,因为应用程序的进程已经在 后台运行。之前的工作 [32] 显示进程创建占总冷启动延迟 的 94%。许多研究[1,7,8]表明热启动比冷启动快得多,从 而改善用户体验。让应用程序在后台保持活动状态可以实 现重新启动应用程序的热启动,从而减少重新启动延迟。

保持移动应用程序的活力。为了确定如何使应用程序保持 活动状态,我们首先分析其执行情况。移动应用程序执行 通常会生成两种类型的内存页:file-backed pages 和 anonymous pages。 File-backed pages直接对应于辅助存储 器(例如NAND闪存)中存储的文件。当系统遇到可用主 内存不足时,它会释放(即回收)内存页面以适应新的请 求。系统将回收的 file-backed page 中的数据写回辅助存储 。相比之下,anonymous pages do not对应于辅助存储中的 任何特定文件,但包含与进程执行相关的数据,例如堆栈 和堆信息(称为anonymous data)。当系统回收 anonymous

2

[Source page 3]

page,它删除anonymous data,导致相应进程终止。因此 ,为了使应用程序保持活动状态,必须将其 anonymous data 保留在主内存中。为了评估保持大量应用 程序运行的可行性,我们测量了 Google Pixel 7 上五个常 用应用程序的 anonymous data 体积(请参阅第 5 节中的实 验设置详细信息)。我们在两个时间点收集每个应用程序 的数据:启动后 10 秒和 5 分钟。结果如表 1 所示,得出 两个主要观察结果。

**表 1:五个应用程序的匿名数据量(以 MB 为单位),其中“G Earth”指的是 Google 地球。**

Time Youtube Twitter Firefox GEarth BangDream

10s 177 182 560 273 326 5mins 358 273 716 429 821

首先,每个应用程序都会生成大量匿名数据,高达 821 MB。其次,随着应用程序的继续运行,匿名数据量会增 加。我们得出的结论是,每个应用程序在执行期间都会生 成大量匿名数据。因此,移动系统需要大量的主内存来保 持所有应用程序的运行。然而,由于成本和功耗的限制, 移动设备的主内存容量通常受到限制,在中低端智能手机 中从 1 GB 到 8 GB [36]。这些智能手机上用于应用程序的 可用内存通常是有限的,并且仅允许适度数量的应用程序 在后台同时运行[1, 8]。

## 2.2. Android 内存交换方案

为了让更多应用程序在 DRAM 容量有限的移动设备上保 持活动状态,flash memory-based swap schemes 被用来通 过将不活动的 anonymous pages 重新定位到闪存存储中的 特定区域(即闪存交换空间)来扩展可用内存空间[32,33, 37-43]。这些 flash memory-based swap schemes 有两个主要 问题。首先,它们增加了闪存存储的写入次数,加速了闪 存单元的磨损[44],从而缩短了移动设备的整体寿命[31,3 2,45]。其次,与直接从主内存读取重新启动数据相比,将 数据从闪存存储交换到主内存会增加应用程序重新启动延 迟 [8, 33],从而对用户体验产生负面影响。

尖端的压缩交换方案。为了解决 flash memory-based swap schemes的问题,尖端移动设备 通常使用基于RAM的压缩交换方案(称为ZRAM)[10,11,4 2,43,46-49]。在 ZRAM 下,系统压缩未使用的匿名数据并 将其存储在 DRAM 中名为 zpool 的专用区域中。当系统重 新启动应用程序时,会将zpool [12]中的相应数据解压回主 内存,以方便应用程序重新启动。图 1 说明了使用 ZRAM 时压缩和解压缩的数据移动。

多个应用程序(即 A、B、C、D、E 和 F)同时运行并 不断生成匿名页面。当可用内存不足时,系统会识别

**图 1:在 Android 系统中使用 ZRAM 时压缩和解压缩的数据移 动流程。 Ai(例如,A1,A2)表示应用程序的未压缩匿名页面 。块B2&C4指的是包括页B2和C4的压缩数据的压缩块。**

![图 1](articles/a82/images/a82-001.png)

并将一组最近最少使用(LRU [50])的数据页(图 1 中的 页 A1、B2、C4 和 A2,其中不同的字母代表不同的应用 程序)移动到主机 CPU 或加速器进行压缩➊。系统将压 缩数据存储在 4KB 内存块中[51]。接下来,它将压缩数据 (块A1&B2和C4&A2)写回DRAM➋中的zpool。当用户 启动应用程序(例如A)时,系统将与应用程序A相关的 压缩块(块A1&B2和C4&A2)从zpool读取到主机CPU➌ 并解压缩。系统将解压后的页面A1和A2写回主内存,以 方便应用程序A重新启动➍。最后,系统合并未使用的压 缩数据并将块B2&C4写回到zpool➎。因此,由 ZRAM 导 致的压缩和解压缩过程可能会导致高成本的数据移动,如 [35]中所量化。

ZRAM 带写回(ZSWAP)。对于ZRAM,当zpool空间不 足时,系统会删除一些不活动的压缩数据,可能导致应用 程序终止。 ZSWAP 通过使用闪存存储作为额外的交换空 间来扩展 ZRAM。当zpool满时,系统将一些压缩数据写入 基于闪存的交换空间。虽然ZSWAP增加了实时后台应用程 序的数量,但它也会延长应用程序重新启动延迟,因为在 应用程序重新启动期间需要从闪存换入一些数据并解压缩 。一家主要工业供应商 [52] 报告称,仅启用 ZSWAP 可能 会导致应用程序重新启动延迟增加 6 倍。由于重新启动延 迟很长,多个供应商(例如 Google [26, 53] 和 Samsung [5 4])可能会启用 not ZSWAP。因此,最先进的压缩交换方 案是图 1 中所示的 ZRAM。

## 2.3.动机

我们描述了现代移动设备中使用的最先进的压缩交换方案 ZRAM 的主要问题。 ZRAM’s 对性能的影响。为了定量证明 ZRAM 对商用移 动设备性能的影响,我们评估了热启动(即重新启动)延 迟。我们选择应用程序重新启动延迟有两个原因。首先, ZRAM 直接影响应用程序重新启动延迟,因为

3

[Source page 4]

它需要解压缩应用程序重新启动所需的匿名页面。其次, 重新启动在用户的日常生活中频繁发生(每天超过 100 次 [3]),这使其成为评估性能的关键指标[7]。如果系统响 应在 100 毫秒内发生,用户通常会认为系统响应是瞬时的 [55]。图 2 显示了 Google Pixel 7 上三种不同交换方案下五 个常用应用程序的应用程序重新启动延迟:1) DRAM,其 中系统直接从 DRAM 读取所有应用程序数据(乐观假设 DRAM 足够大以承载所有此类数据),即没有交换。 2) ZRAM,其中 i) 一些应用程序数据直接从 DRAM 读取,因 为它是未压缩存储的; ii)大多数应用程序数据在解压缩 后从 DRAM 中读取,因为它以压缩形式存储在 zpool 中。 当主存不足时,解压还可能触发按需压缩操作,因为系统 必须首先压缩其他数据,为主存中的解压数据释放空间。 3) SWAP,系统在重新启动期间将数据从基于闪存的交换 空间读取到主内存中。它不涉及压缩或解压缩。

**图 2:不同内存交换方案下的应用程序重新启动延迟。**

![图 2](articles/a82/images/a82-008.png)

根据结果,我们观察到 ZRAM 优于基于闪存的 SWAP 方 案,但与直接从 DRAM 读取数据而不进行任何压缩或解 压缩相比,压缩和解压缩延迟仍然使应用程序重新启动延 迟平均延长 2.1×。

观察 1:The state-of-the-art compressed swap scheme for mobile devices can lead to long application relaunch la-tencies due to long latencies of on-demand compression and decompression. 为了避免这些延迟,一些供应商,例如谷歌[54],通过 主动和定期压缩数据[26]来积极释放内存。虽然这种方法 降低了 ZRAM 中按需压缩和解压缩的频率(如图 2 所示) ,但它也增加了 CPU 使用率。

ZRAM’s 对CPU使用率的影响。为了演示 ZRAM 对 CPU 使 用率的影响,我们评估了不同内存交换方案下内存回收过 程的 CPU 使用率。我们运行与图 2 相同的应用程序组合 ,在不同的交换方案下触发内存交换总共 60 秒(详细信 息请参见第 5 节),并使用系统分析工具 Perfetto [56] 收 集内存回收线程的 CPU 使用情况。我们对每个交换方案 测试五次,并计算每个交换方案的平均 CPU 时间。图 3 显示了 Google Pixel 7 上不同交换方案中回收线程(即 kswapd 线程)的 CPU 使用率:1)DRAM,其中没有 anonymous data 的交换方案,因此 CPU 使用率包括用于 将 file-backed 页面写回的 CPU 时间

闪存。 2) ZRAM,其中结果还包括压缩 anonymous data 的 CPU 使用率。但是,不包括解压过程,因为 Perfetto 只能 跟踪专用线程(例如回收线程)的 CPU 使用情况,并且 此类线程不处理解压。因此,ZRAM 的 CPU 使用率实际 上比我们在这里报告的要高。 3) SWAP,收集CPU使用率 ,同时系统通过将其写入闪存来回收anonymous data(这 种使用率可能较低,因为当数据写入存储设备时,CPU通 常会让给其他进程)。

**图 3:不同交换方案中内存回收过程(即 kswapd)的 CPU 使用 情况。**

![图 3](articles/a82/images/a82-009.png)

根据结果,我们观察到,与 DRAM 相比,ZRAM 内存 回收的 CPU 使用率平均增加了 2.6×,与 SWAP 相比平均 增加了 2.0×。尽管在测试场景中,内存回收的CPU使用 率仅占总CPU使用率的一小部分,但在繁重的工作负载下 ,它可能会变得严重,因此降低移动设备的CPU使用率至 关重要[57-60]。值得注意的是,应用程序和系统的内存占 用预计未来将会增长,例如,随着新兴的生成人工智能( GenAI)模型[61-63]和增强现实(AR)游戏[64-67]的兴起 。因此,ZRAM 用于压缩和解压缩的 CPU 使用率预计会 增加,因为内存容量仍将受到成本和功耗的限制。

我们还评估了 Google Pixel 7 在上述三种交换方案下在 两种使用场景下的总能耗:轻工作负载(在 10 个应用程 序之间切换(第 5 节中描述),中间有 1 秒的间歇时间) 和重工作负载(顺序启动 10 个应用程序,没有任何间歇 时间)。我们使用 Power Rails [68] 收集 60 秒的能耗。该 测试重复五次,我们在表 2 中报告了平均结果。结果表明 ,与 DRAM 相比,ZRAM 在轻工作负载下使能耗增加了 1 2.2%,在重工作负载下增加了 19.5%。

**表 2:三种互换方案下的能源消耗。**

Workload DRAM ZRAM SWAP

Light Energy (J) 178.8 200.7 179.4 Normalized 1.000 1.122 1.003 Heavy Energy (J) 231.8 277.0 235.8 Normalized 1.000 1.195 1.017

观察 2:The state-of-the-art compressed swap scheme for mobile devices consumes significant CPU time and energy.

对 ZRAM 压缩的数据进行分析。为了确定由 ZRAM 引起 的长时间重新启动延迟和高 CPU 使用率的根本原因,我 们对交换的数据进行了分析。我们通过按压缩顺序对所有 压缩数据进行排序来分析交换过程

4

[Source page 5]

图古尔e 4:压缩数据各部分中热、温、冷数据的比例。我们按照压缩顺序对所有压缩数据进行排序 时间然后将其分成十等份(X轴)。第 0 部分中的数据最先被压缩,第 8 部分中的数据最后被压缩。

时间,然后将它们分成十个大小相等的部分。第0部分的 数据首先被压缩。为了最大程度地减少交换,冷数据 should 需要提前换出(即压缩)(例如,在第 0 和 1 部分 中),而热数据则要稍后换出(例如,在第 8 和 9 部分中 )。 图4展示了各部分热、温、冷数据的比例。结果表明, 移动系统在交换/压缩数据时确实not考虑数据的热度。例 如,交换数据的第一部分(即,部分0)包括all应用程序 的大量热数据。这是因为系统仍然依赖 LRU 方案 [50] 来 选择要交换的数据,即使 LRU 方案可能 not 对性能有用 ,特别是当应用程序经常切换时。

观察 3:Compressing data without distinguishing be-tween hot and cold data is the primary cause of long relaunch latency and high CPU usage, as it leads to frequent compression and decompression. 概括。我们根据经验观察到,最先进的 ZRAM 方案会延长 应用程序重新启动延迟并消耗大量 CPU 时间,因为 not 在压缩数据时会考虑热度,从而导致不必要的压缩和解压 缩操作。之前有许多工作 [6-8, 69] 专注于优化移动设备基 于闪存的交换方案。然而,大多数现代Android系统(例 如[26,53,54])采用ZRAM方案[10,11,48]而不是基于闪存的 交换方案,因为它具有更好的性能。现有的工作没有专门 旨在通过优化移动设备上的压缩交换方案来减少重新启动 时间和 CPU 使用率。

## 2.4.我们的目标

我们这项工作的目标是为移动设备设计一种新的压缩交换 方案,最大限度地减少应用程序重新启动延迟和 CPU 使 用率,同时最大限度地增加实时应用程序的数量,以增强 用户体验。这样做需要减少压缩和解压缩的频率和延迟。 我们预计实现目标将面临两个挑战。首先,我们希望最大 限度地减少压缩和解压缩频率,同时保持高效的内存利用 率。其次,我们希望减少压缩和解压缩延迟,而不会对压 缩率产生负面影响。

为了应对这些挑战,我们对移动工作负载进行了分析, 目的是发现为移动设备设计更高效的压缩交换方案的新机 会。

## 3. 对移动工作负载的新见解

我们分析了 Google Pixel 7 上移动工作负载的 anonymous data(有关实验设置和方法,请参阅第 5 节) 。我们的分析结果揭示了三个主要的新见解。见解 1: Hot data that is used during application relaunch is usually similar between consecutive relaunches.

正如第 1 节中所讨论的,我们将 anonymous data 分为三 个热度级别。分离热数据和冷数据并以不同的方式处理压 缩和解压缩可以通过最大限度地减少不必要的压缩、解压 缩和交换来减少重新启动延迟和 CPU 使用率。为了更好 地分离热数据和冷数据,我们的分析器会在应用程序重新 启动期间收集所有数据。每个应用程序都会重新启动五次 ,我们会为每次重新启动收集热、温和冷数据。图 5 显示 了应用程序的两次连续重新启动之间相同热数据的百分比 (即 Hot Data Similarity)以及先前重新启动中的热数据 在稍后重新启动中重用的比例(即 Reused Data)。热数 据相似度的计算方法是将两次重新启动之间相同的热数据 量除以第二次重新启动期间使用的热数据总量。重用数据 表示第一次重新启动的热数据在第二次重新启动的热数据 和温数据集中所占的百分比。

**图 5:跨不同应用程序两次连续重新启动应用程序之间的 Hot Data Similarity 和 Reused Data。**

![图 5](articles/a82/images/a82-011.png)

根据评估结果,我们提出两点观察。首先,应用程序连 续两次重新启动之间的平均值Hot Data Similarity为70%, 表明应用程序连续两次重新启动之间的热点数据总体相似 。大Hot Data Similarity的存在是因为应用程序的连续重新 启动通常涉及启动相同的活动并加载相同的界面(例如应 用程序的徽标、用户界面)和其他状态信息(例如游戏的 状态和用户的状态)。其次,平均Reused Data为98%,表 明一次重新启动的热数据很有可能成为下一次重新启动的 热数据或温数据。

5

[Source page 6]

因此,我们设计的第一个关键思想是仅使用最近重新启 动的信息来识别热数据,并根据其识别的热度来管理数据 ,以减少不必要的压缩和解压缩。实现第一个关键思想有 两个挑战:1)如何以低开销(例如 CPU 时间和能耗)动 态识别数据热度? 2)我们如何根据不同的热度有效地处 理数据,特别是在主内存中保持未压缩、在 DRAM 中压 缩或将其交换到基于闪存的交换空间?为了有效解决这两 个挑战,我们利用了另外两个新见解(见解 2 和 3),我 们接下来将对此进行解释。

见解 2:When compressing the same amount of data, a small-size compression approach (i.e., compressing data in small chunks) is much faster than a large-size compression approach at the cost of lowering compression ratio. 压缩算法通常将整个应用程序数据划分为多个块并单独 压缩每个块[70-72]。这些块可以是几千字节或更大(即, large-size compression)或多个字节到几千字节的数据( 即,small-size compression)。

当压缩相同量的数据时,大尺寸压缩比小尺寸压缩实现 更高的压缩比,因为它在更广泛的数据范围内利用冗余[7 3]。然而,由于影响压缩算法延迟的多个相互冲突的因素 ,大尺寸压缩是否会导致更长或更短的执行时间是显而易 见的。例如,大尺寸压缩可以更好地利用内存带宽(由于 加载大块数据),但同时会占用更大的内存,这可能会对 缓存性能产生负面影响 [74, 75]。为了更好地理解这种权 衡,我们使用移动应用程序的 anonymous data 测量不同块 大小(从 128B 到 128KB)的压缩率和延迟。我们使用 A ndroid 系统中的默认压缩算法 LZO [71] 和 LZ4 [70],从第 2 节中包含的实际应用程序中压缩 576 MB 的 anonymous data。

图 6 显示了不同压缩块大小的压缩延迟 (CompTime)、解 压缩延迟 (DecompTime) 和压缩比 (CompRatio)。压缩和解 压缩延迟表示压缩和解压缩总计 576 MB 所需的时间。压 缩率是指原始数据大小与压缩数据大小的比率,从而量化 使用压缩算法减少了多少数据大小。

**图 6:各种压缩块大小下的压缩延迟、解压缩延迟和压缩率。 X 轴表示压缩块大小。 “128B”表示每次操作压缩 128 字节数据 (即 4KB 页将通过 32 次操作压缩)。**

![图 6](articles/a82/images/a82-012.png)

我们提出两个关键观察结果。首先,随着压缩块大小从 128B 增加到 128KB,压缩比从 1.7 增加到 3.9。其次,对 于评估的移动 anonymous data 工作负载,小尺寸压缩速度 明显更快。例如,与 LZ4 和 LZO 压缩算法使用 128KB 压 缩块大小相比,使用 128B 压缩块大小的压缩延迟分别快 59.2× 和 41.8×。更快的小尺寸压缩的主要原因是我们评 估的移动工作负载(例如 Twitter、YouTube 和 Firefox) 中的数据粒度更细(参见第 5 节)。 anonymous page包含 多种类型的数据块,相似类型的数据聚集在一个小区域( 例如128B或512B)内,这提高了小尺寸压缩的效率。1

因此,我们设计的第二个关键思想是根据数据的热度级 别采用不同的压缩块大小。例如,我们使用更大的压缩块 大小来压缩冷数据,以实现更好的压缩比,而不用担心缓 慢的解压延迟,因为冷数据不太可能被再次读取。另一方 面,对于热数据,我们使用较小的压缩块大小来减少解压 缩延迟。有效实现这一想法的挑战在于正确识别数据的热 度级别。数据热度级别的不准确识别可能会造成延迟和内 存容量开销。为了减轻识别不准确的损失,我们引入了一 种新的见解(见解 3),我们将在接下来进行解释。

见解 3:There is locality in the address space (i.e., sector numbers) in zpool when swapping anonymous data into main memory during application relaunch. 为了减轻不准确识别数据热度级别的损失,我们的目标 是通过提前解压和交换即将使用的数据来隐藏解压延迟和 将数据交换到主内存(称为交换)的延迟。为了有效地做 到这一点,我们需要预测下一组要使用的数据。我们评估 访问 zpool 中压缩页面的空间局部性。为此,我们测量访 问 N consecutive pages ((即在 zpool) 中物理相邻的页面) 的概率。表 3 报告了每个评估的应用程序访问 zpool 中的 two 或 four consecutive pages 的概率。

**表 3:每个评估的应用程序访问 zpool 中的两个或四个 consecutive pages 的概率。**

Youtube Twitter Firefox GoogleEarth BangDream

2 0.86 0.81 0.69 0.77 0.61 4 0.72 0.61 0.43 0.54 0.33

我们提出两个关键观察结果。首先,在应用程序重新启 动期间交换 anony- mous data 时,大多数应用程序都会在 zpool 中表现出数据访问的局部性。例如,YouTube 访问 两个 consecutive pages 的概率为 86%。这意味着,如果我 们预解压缩并预交换当前正在访问的页面的下一页,

1To foster further research in the design and optimization of mo-bile compressed swap techniques, we open-source our implementations at https://github.com/CMU-SAFARI/Ariadne.

6

[Source page 7]

预交换页面有 86% 的机会很快被应用程序使用。其次, 在各种应用程序中访问四个 consecutive pages 的概率明显 低于访问两个 con- secutive pages (17%-46%)。因此,预解 压缩紧接着的三个页面可能会因为将要使用的页面 not 而 污染主存储器。

因此,我们设计的第三个关键思想是预测下一组要使用 的数据并对其进行预解压缩,减少将数据交换回主内存的 影响以及解压缩延迟对应用程序重新启动的影响。有两个 与实现此想法相关的设计决策:1)应预解压缩多少数据 ? 2)什么时候应该进行预减压?我们的设计解决了这些 决定,如第 4 节所述。

概括。通过分析现代移动工作负载,我们发现了三个新的 见解。首先,连续应用程序重新启动之间的热数据通常是 相似的。其次,小尺寸压缩/解压缩速度快,而大尺寸压 缩可以获得更好的压缩比。第三,在应用程序重新启动期 间交换 anonymous data 时,zpool 中的数据访问存在局部 性。这些新见解引出了三个关键想法:热点感知数据组织 、大小自适应压缩和预解压,正如我们在第 4 节中讨论的 那样。

4.阿里阿德涅设计 4.1.设计概述 我们提出了 Ariadne,这是一种适用于移动设备的新压缩 交换方案,可减少应用程序重新启动延迟和 CPU 使用率 ,同时增加实时应用程序的数量以增强用户体验。 Ariadn e 的关键思想是通过根据数据的热度级别利用不同的压缩 块大小来减少压缩、解压缩、换入和换出操作的频率和延 迟,同时还根据数据局部性特征执行推测解压缩。

**图 7:Ariadne 的设计概述。 Ariadne 融合了三种关键技术:Hotn essOrg、AdaptiveComp 和 PreDecomp。它涉及zpool和基于闪存 的交换空间管理。块是指主存中的数据页。颜色代表数据页的 热度:红色(热)、橙色(暖)、蓝色(冷)。**

![图 7](articles/a82/images/a82-013.png)

Ariadne 的数据存储架构。图 7 展示了 Ariadne 的概述。 我们用颜色来表示数据页的热度级别:红色代表热数据, 橙色代表暖数据,蓝色代表冷数据。在Android系统中, 正在运行的应用程序的anonymous data可以存储在主存、 zpool或闪存中

基于内存的交换空间。主内存的访问延迟最低,而基于闪 存的交换空间的访问延迟最高。因此,系统通常会优先将 anonymous data 存储在主内存中以获得最佳性能。当主存 容量有限时,系统使用ZRAM方案将最近最少使用(LRU [ 50])数据压缩为zpool。基于闪存的交换空间作为主存扩 展,用于在主存空间不足时存储从zpool换出的压缩数据。 Ariadne选择换出compressed数据,这会导致对闪存的写入 更小,存储空间消耗更低。然而,这种设计选择可能会因 解压缩而增加读取延迟。我们主要通过将冷数据(不太可 能被再次读取)写入闪存交换空间来降低产生此类延迟的 可能性。

Ariadne 的关键机制。基于上述数据存储架构,Ariadne融 合了三种技术:首先,Ariadne使用一种低开销、热度感知 的数据组织机制,称为HotnessOrg,来确定数据热度,并 相应地将不同热度级别的数据维护在单独的内存页列表中 。 HotnessOrg 的目标是减少压缩/解压缩和换入/换出操作 的频率。为了实现这一目标,Ariadne 的目标是在主内存 中维护未压缩的热数据,将热数据压缩为 zpool,并将压 缩的冷数据交换到基于闪存的交换空间(参见第 4.2 节) 。其次,Ariadne 启用了一种称为 AdaptiveComp 的大小自 适应压缩机制,以利用不同压缩块大小的优势。 Adaptive Comp 的目标是通过对已识别的热数据使用小尺寸压缩块 和对冷数据使用大尺寸压缩块来实现较短的重新启动延迟 和良好的压缩比(请参见第 4.3 节)。第三,Ariadne 不是 依赖于应用程序重新启动期间的按需解压缩或数据交换操 作,而是采用了一种称为 PreDecomp 的 proactive and predictive decompression (i.e. pre-decompression) 机制,该机制利用数据局部性来主动确定 压缩和交换的最佳数据和时间。 PreDecomp 的目标是减轻 读取延迟对用户体验的负面影响(参见第 4.4 节)。我们 还考虑了 Ariadne 与不同压缩算法和内存管理优化的兼容 性(参见第 4.5 节)。

4.2.低开销的热点感知数据组织 我们提出了一种热感知数据组织机制,称为 HotnessOrg, 它建立在基于 LRU 的内存管理之上。 HotnessOrg 旨在通 过有效分离热、温、冷数据来提高压缩效率。挑战在于如 何在低内存容量和CPU开销的情况下动态、准确地识别数 据热度。具体来说,HotnessOrg包含两个方面:应用内的 数据组织和应用间的数据组织,如图8所示。

在应用程序内。应用程序内的数据组织涉及三个组件:热 度初始化、热度更新和数据驱逐。 HotnessOrg 分离了所 有匿名-

7

[Source page 8]

**图 8:热点感知数据组织 (HotnessOrg)。块是指主存中的数据页 。颜色代表数据页的热度:红色(热)、橙色(暖)、蓝色( 冷)。**

![图 8](articles/a82/images/a82-014.png)

将应用程序的大量数据放入三个 LRU 列表(热、温和冷 ),而不是典型的两个列表(默认情况下处于活动状态和 非活动状态 [29, 76])。首先,对于热度初始化,当系统 第一次启动应用程序时,系统会将启动期间使用的一定量 的数据添加到热列表(即,在主存中存储热数据的LRU列 表)。为了减少开销,我们在重新启动期间分析每个应用 程序的数据使用情况,以确定热门列表的 initial 大小(即 数据量)。此大小的分析过程与图 5 中所示的数据所使用 的分析过程相同。这种分析之所以有效,是因为: i) 每次 重新启动应用程序时,热数据量保持相似,如我们收集的 跟踪和先前工作 [7] 中的结果所示; ii) Ariadne 在应用程 序重新启动和执行期间自适应更新热点列表。然后,系统 将应用程序执行过程中产生的其他数据添加到冷列表中。 如果应用程序在执行过程中访问冷列表中的数据,系统会 将数据移动到热列表中。将数据从冷列表移动到暖列表类 似于默认的 Android 系统,将数据从非活动列表移动到活 动列表。此初始化过程不会产生额外的开销。

其次,对于热更新(即根据访问模式在热列表、温列表 和冷列表之间移动数据),在重新启动应用程序后,系统 将热列表中的所有旧数据移动到热列表,并将本次重新启 动的数据添加到热列表中。这确保了最近重新启动的热门 数据位于热门列表中。第三,对于数据逐出,系统首先从 应用程序的冷列表中选择数据进行压缩。如果所有应用程 序的所有冷数据都被压缩,它将开始压缩热列表中的数据 ,最后(如果绝对必要)压缩热数据。当zpool空间不足以 存储所有压缩数据时,系统会按照确保冷数据首先换出的 策略将一些压缩数据写入基于闪存的交换空间。

跨应用程序。对于跨应用程序的数据组织,我们有两个策 略。首先,我们继续使用LRU策略来管理基于LRU的应用 程序列表。应用程序根据最近访问页面的访问时间添加到 LRU 列表中(应用程序的驱逐顺序为 A、C、B,如图 8 所示)。其次,我们优先将主内存(DRAM)容量用于前 台应用程序。该策略与 Linux 内核中启用的 mem_cgroup 函数 [77] 兼容。

所有数据组织任务仅涉及LRU列表操作,而不需要物理 移动数据,类似于基线系统。与基线系统相比,仅将旧的 热数据添加到暖列表中是额外的 LRU 操作。因此,Hotne ssOrg 是一种低开销的数据组织机制。

总之,HotnessOrg 可以有效地识别和利用数据热度。通 过在应用程序重新启动和执行期间利用数据访问模式,H otnessOrg 可以有效地识别数据热度并以最小的开销对其 进行管理。

4.3.高效的尺寸自适应压缩 我们提出了一种高效的大小自适应内存压缩机制,称为 A daptiveComp,它允许根据数据热度使用不同的压缩块大 小来压缩数据。

根据数据压缩的数据热度自适应大小。用于压缩的大尺寸 块(即大尺寸压缩)在当前移动系统中并不常用,原因有 两个。首先,大尺寸压缩往往会增加数据移动、计算开销 和能耗,因为大数据块可能涉及更多未使用的数据,这些 数据可能在主机 CPU 和 DRAM 之间冗余传输,如图 1 所 示。其次,根据第 3 节中的见解 2,使用大尺寸压缩时, 压缩和解压缩延迟会更长。 AdaptiveComp 通过利用 Hotn essOrg 支持的冷热数据分离来解决这些问题(参见第 4.2 节)。 Ariadne 对 cold 数据利用大尺寸压缩来实现良好的 压缩比。使用大块仅压缩冷数据可以减轻使用大块的性能 损失,因为冷数据不太可能被重用。相反,AdaptiveComp 对热数据和温数据使用小尺寸压缩,以实现更好的重新启 动延迟和执行性能。因此,AdaptiveComp 可以利用不同 的压缩块大小,而不会产生典型的损失。图 9 比较了 ZRAM 与 AdaptiveComp 中给定压缩页面的解压缩过程。 我们以解压缩为例来解释 AdaptiveComp 的工作流程,因 为与 ZRAM 中使用的基线压缩机制相比,它更好地说明了 我们设计的缺点和好处。

对于基准一页(即 4KB)压缩块大小(见图 9(a)) ,当用户启动应用程序 A 时,系统从 zpool 读取与 A 相关 的压缩块(块 A1&B2 和 C4&A2)到主机 CPU ➊ 并解压 缩。系统将解压后的页面A1和A2写回主存(DRAM)以 方便应用程序A的启动➋。最后,系统合并未使用的压缩 数据,并将块B2&C4写回到zpool➌。当解压块 A1&B2 时 ,B2 被解压为 not,因为系统使用一页压缩块大小,这意 味着页 A1 和 B2 被单独压缩。

相比之下,Ariadne 中的解压过程与默认的 ZRAM 中的 解压过程有两个主要方面的不同:首先,Ariadne 的 Hotne ssOrg 根据其热度级别来组织数据,这与使用 LRU 策略的 默认 ZRAM 不同。因此,主存和 zpool 中的数据布局都使 用

8

[Source page 9]

**图 9:高效尺寸自适应压缩(AdaptiveComp)的解压过程。颜色 代表数据页的热度:红色(热)、橙色(暖)、蓝色(冷)。 zpool 中的数据布局在基线 ZRAM 方案和 Ariadne 之间有所不同 ,因为它们采用不同的数据组织策略。**

![图 9](articles/a82/images/a82-015.png)

Ariadne 与 ZRAM 中的有很大不同。例如,当用户启动应 用程序A时,重新启动所需的热数据位于主内存中。

其次,Ariadne 根据数据热度级别执行压缩操作。例如 ,大尺寸压缩针对不太可能再次访问的冷数据。为了说明 大尺寸压缩的优点和潜在缺点,我们在图 9(b)中展示 了使用 Ariadne 进行大尺寸解压缩的最坏情况(即需要对 使用大尺寸压缩的数据进行解压缩)。最坏的情况是冷数 据被错误预测,并且需要在压缩后使用。此时,当系统从 zpool读取A相关的压缩块(A1&A2和A3&A4)到主机CP U并解压时➀。通过利用大尺寸压缩策略,系统将A1和A2 页面一起解压缩,以及A3和A4页面一起解压缩。解压后 ,系统将所有四个解压页写回 DRAM ➁ 的主存空间,以 方便应用程序 A 重新启动。因此,当以大粒度压缩数据时 ,系统会完全解压缩压缩块(例如,A1&A2和A3&A4) ,即使应用程序只需要一小部分块。如果不一起访问解压 缩的页面,这可能会导致 CPU 时间和内存容量的浪费。

通过利用 HotnessOrg 提供的基于热度级别的数据分离 ,Ariadne 实现了高效的大小自适应压缩机制 AdaptiveCo mp。 AdaptiveComp 允许使用单个压缩操作处理多个冷数 据页,同时避免一次压缩大量数据的缺点。因此,Ariadne 通过利用 HotnessOrg 和 AdaptiveComp 显着降低了数据压 缩和解压缩操作的频率,从而降低了应用程序重新启动延 迟和 CPU 使用率。为了进一步减轻解压缩延迟对应用程 序重新启动的影响,我们建议通过提前解压缩即将使用的 数据来隐藏此延迟,我们将在下面对此进行解释。

4.4.主动和预测性减压 我们提出了一种主动解压机制,称为Pre-Decomp(即预解 压),在读取之前高效主动地执行解压操作,从而减少解 压延迟对读取延迟的负面影响。挑战在于准确预测最佳数 据和解压缩时间,同时最大限度地减少 CPU 和内存容量 开销。

快速预测要解压缩的数据。根据第 3 节中的见解 3,在应 用程序重新启动期间换入 anonymous data 时,zpool 中的 数据访问存在局部性。 HotnessOrg 以高局部性组织和维 护所有热数据和温数据。因此,PreDecomp 可以使用 Hotn essOrg 组织的数据布局准确预测下一个解压数据。例如, 当需要压缩页面时,其后续页面也会被主动预解压缩。由 于访问两个consecutive pages的概率很高(见表3),因此 我们一次仅预解压一页压缩页,在确保高精度的同时最大 限度地减少存储预解压数据所需的内存容量开销。

轻量级预减压方法。为了支持预解压缩,Ariadne 在主内 存中维护一个缓冲区来存储预解压缩的数据。当缓冲区满 时,它采用先进先出的策略。缓冲区大小越大,压缩数据 在主内存中使用之前可以存储的时间就越长。例如,如果 缓冲区大小只有一页,则系统应立即使用预解压缩的数据 。否则,数据将被再次压缩。

总之,PreDecomp 利用数据访问模式来确定执行解压缩 和交换的最佳时间和数据。通过这样做,PreDecomp 有效 地执行预解压缩操作,以减少读取延迟,从而增强用户体 验。

4.5. Ariadne 与其他技术的兼容性 s 我们讨论 Ariadne 与:i)不同的压缩算法和 ii)其他内存 管理方案(例如内存分配和内存回收方案)的兼容性。

压缩算法。对于系统来说,支持多种压缩算法以满足不同 的目标是很有价值的。因此,确保与一系列压缩算法的兼 容性非常重要。 Ariadne 与各种压缩算法兼容,例如 LZO [71]、LZ4 [70] 和 base-delta 压缩 [78, 79]。 Ariadne 继承 了 ZRAM 的接口,天然支持不同的压缩算法,例如 LZO 和 LZ4 之间的切换。压缩算法可能需要稍微修改接口,以 通过调整压缩块大小来支持 AdaptiveComp。

对其他内存管理方案的影响。 Ariadne 与各种基线内存管 理算法兼容,例如现代系统中使用的默认内存分配和内存 回收技术。 Ariadne 确实会影响内存分配过程,因为内存 分配仅在可用内存空间上运行,而 Ariadne 则专注于组织 数据。然而,Ariadne 会影响内存回收方案。具体来说, 在移动系统中,

9

[Source page 10]

内存回收方案根据 LRU 策略选择要回收的数据(称为受 害者数据)。相比之下,Ariadne 的内存回收方案使用我 们的热感知数据组织方案(HotnessOrg)来选择受害者数 据,通过优先回收冷数据来提高回收效率。 Ariadne 还与 交换方案优化兼容,例如 MARS [34]、FlashVM [80]、Fle et [8] 和 SmartSwap [33],因为 Ariadne 是它们的补充。

## 5. 评价方法

实验平台。我们在真实的商用智能手机 Google Pixel 7 [26 ] 上实现并评估了 Ariadne,该智能手机配备最新的 Andro id 14 操作系统 [27]。我们在表 4 中列出了详细的实际系 统配置。

**表 4:实验平台配置。**

Name System Memory & Storage

CPU: 8 cores 12GB DRAM Google 2x 2.85 GHz Cortex-X1 [81] & Pixel 7 2x 2.35 GHz Cortex-A78 [82] & 128GB flash 4x 1.8 GHz Cortex-A55 [83] Android: 14; Linux 5.10.157 [27] UFS3.1

工作负载。我们通过 MonkeyRunner [84] 执行十个流行的 应用程序(Twitter、YouTube、TikTok、Edge、Firefox、 Google Earth、Google Maps、BangDream、Angry Birds 和 TwitchTV)来收集移动工作负载跟踪。2使用移动工作负 载跟踪使我们的方法和结果具有可重复性,而不是运行针 对每个不同测试执行不同操作的实际应用程序。我们将收 集的痕迹用于洞察分析和最终评估结果。例如,我们使用 跟踪中收集的页面数据作为最先进的 ZRAM 方案和 Ariadn e 的压缩和解压缩算法的输入。这使我们能够重复且一致 地比较它们的压缩延迟、解压缩延迟和压缩率。跟踪由页 帧号 (PFN)、ZRAM 扇区、源应用程序号 (UID) 以及需要 压缩、换入或换出的页数据组成。我们创建 ten 跟踪。我 们创建每条轨迹的过程如下。首先,对于每个跟踪,我们 从十个应用程序中选择一个目标应用程序来启动和执行。 其次,我们将目标应用程序置于后台并启动其他九个应用 程序。为了捕获各种使用场景的更多信息,我们以不同的 顺序启动九个应用程序,为每个目标应用程序创建多个( 例如三个)不同的使用场景。第三,我们重新启动目标应 用程序以收集其重新启动信息。

为了防止每次跟踪创建过程中的干扰并确保我们方法的 可重复性,我们对每个跟踪收集执行以下三个操作:i) 在重新启动智能手机之前关闭所有应用程序并清除其缓存 文件,以消除旧缓存文件的影响,ii)重新启动智能手机 后,我们再次清理缓存以消除主内存中潜在缓冲数据的影 响,以及iii)我们使用相同的用户帐户和相同的应用程序

2Recent studies [9, 31] show that mobile users often run more than eight applications concurrently.

通过 MonkeyRunner [84] 使用自动测试脚本执行相同的活 动序列,以避免人为偏见。 为了促进移动压缩交换技术的设计和优化的进一步研究 ,我们在 https://github.com/CMU-SAFARI/Ariadne 上开源 了所有源代码、跟踪和脚本。

评估方案。我们评估两种压缩交换方案:1)ZRAM [10,11, 48,49],这是现代 Android 系统中使用的最先进的压缩交 换方案。 ZRAM 采用最近最少使用(LRU)[50] 作为选 择要压缩的数据的默认策略。使用LRU,系统选择最近最 少使用的页面进行压缩。现代 Android 系统通过根据相关 应用程序对数据进行分组来优化内存页面组织。该解决方 案仅支持单页大小(即 4KB)压缩,以避免潜在的惩罚( 如第 4.3 节所述),并且 not 允许根据系统需要解压缩数 据 before ,避免内存容量浪费和不必要的 CPU 使用(如 果不使用解压缩的数据)。

2)不同版本的Ariadne,这是我们提出的压缩交换方案。 我们在不同配置下评估Ariadne,其参数如表5所示。S代表 zpool的大小,设置为3GB。该参数决定了 zpool 中可以存 储的压缩页面的最大数量,从而以两种方式影响用户体验 :1) zpool 的大小影响 NAND 闪存的写入次数及其整体寿 命,2) 它影响与重新启动相关的数据放置,从而影响应用 程序重新启动延迟。 SmallSize、MediumSize和LargeSize分 别表示热列表、暖列表和冷列表的压缩块大小。它们充当 压缩算法的输入,并影响压缩率和压缩延迟。我们将这些 大小配置表示为 SmallSize-MediumSize-LargeSize (,例如 ,第 6 节中每个版本的 Ariadne 为 1K-2K-16K)。

**表 5:Ariadne 使用的参数摘要。**

Parameter Description Setting (B)

S Size of ZRAM partition 3G SmallSize Compression chunk size for hot list 256,512,1K MediumSize Compression chunk size for warm list 2K,4K LargeSize Compression chunk size for cold list 16K,32K

在应用程序重新启动期间,系统将所有与启动相关的数 据提取到主内存中。在最佳情况下,所有数据都驻留在主 存储器 (DRAM) 中。在其他场景中,我们考虑两种情况: i) hot 列表中的数据位于主内存中,而其他数据位于 ZRAM 或基于闪存的交换空间中,以及 ii) 所有数据都需 要从 ZRAM 或基于闪存的交换空间中读取。第一个场景将 热门列表数据排除在压缩和解压缩操作之外,第二个场景 对所有列表中的数据应用压缩和解压缩。我们将这两种场 景缩写为EHL(排除热门列表)和AL(所有列表)。评 估指标。我们使用三组主要指标来评估 Ariadne。首先, 我们评估 Ariadne 对影响用户体验的因素(包括应用程序 重新启动)的影响

10

[Source page 11]

由于压缩和解压缩而产生的延迟和 CPU 使用率。其次, 我们分析辅助指标,包括压缩/解压延迟、压缩率以及数 据热度级别识别的准确性和覆盖率。第三,我们分析与完 整 Ariadne 实现相关的内存容量和 CPU 使用情况(不仅仅 是压缩/解压缩)。

## 六、评价结果

我们评估了 Ariadne 与最先进的 ZRAM 相比的有效性。 6. 1 节展示了 Ariadne 对现代移动设备用户体验的总体影响 。 6.2 节通过提出辅助指标分析了 Ariadne 关键技术的有 效性。 6.3 节提供了关于压缩块大小配置的敏感性研究。 6.4 节研究了与我们完整的 Ariadne 实现相关的内存容量和 CPU 使用情况。

## 6.1.对用户体验的影响

有两个指标会显着影响移动设备上的用户体验:i)应用 程序重新启动延迟 [1, 8] 和 ii)CPU 使用率,这直接影响 电池使用率 [85]。 应用程序重新启动延迟。图 10 显示了不同压缩交换方案 (即具有不同配置的 ZRAM 和 Ariadne)下评估的应用程 序的应用程序重新启动延迟。我们在真实的智能手机 Goo gle Pixel 7 [26] 上实现了 Ariadne,运行 Android 14 操作系 统 [27]。我们分别使用 ZRAM 方案和 Ariadne 在智能手机 上执行根据不同数据组织策略(即基线 ZRAM 中的 LRU 和 Ariadne 中的 HotnessOrg)收集的跟踪。为了演示应用 程序重新启动的最佳可能(最佳)延迟的下限,我们还在 称为 DRAM 的理想场景下评估应用程序重新启动延迟, 其中系统直接从 DRAM 读取 all 应用程序数据(乐观假设 DRAM 足够大以托管所有此类数据),即没有交换开销 。 x 轴表示评估的应用程序,y 轴表示其重新启动延迟。 为了便于阅读,我们报告了五个随机选择的应用程序(共 10 个)的结果。3

**Figure 10: Application relaunch latency.**

![Figure 10](articles/a82/images/a82-002.png)

我们提出两个关键观察结果。首先,Ariadne 的所有版 本(即不同配置)都减少了重新启动延迟

3We present the same applications for Figures 10–13 and Figure 15. We release the results for all applications in our GitHub repository [86] and the appendices of the extended version of the paper [87].

与 ZRAM 相比,平均提高了 50% 左右。我们相信 Ariadne 通过减少用户在各种应用程序之间高频切换(例如,>每 天 100 次 [3])时的重新启动延迟来增强用户体验。其次 ,所有 Ariadne 配置的重新启动延迟都在乐观 DRAM 配置 的 10% 以内。这表明 Ariadne 有效地隐藏了由于主内存中 的压缩交换而导致的大部分延迟。第三,对于给定的相同 尺寸配置,EHL 和 AL 之间的性能差异可以忽略不计。例 如,YouTube 在 Ariadne-AL-1K-2K-16K 和 Ariadne-EHL-1K-2K-16K 下的重新启动延迟分别为 73 毫 秒和 75 毫秒。这是因为 Ariadne 根据数据的热度级别智能 地适应不同的压缩块大小。我们的结论是,Ariadne 有效 地减少了应用程序重新启动延迟,从而显着增强了用户体 验。

CPU 使用率。图 11 显示了不同版本的 Ariadne 的压缩和 解压缩过程的 CPU 使用情况,并使用基线 ZRAM 方案将 这些过程的 CPU 使用情况标准化。

我们提出三个关键观察结果。首先,对于生成更多热数 据的应用程序,所有带有 EHL 的 Ariadne 版本都显着降低 了压缩和解压缩期间的 CPU 使用率。例如,采用 EHL 的 Ariadne 将 YouTube 的 CPU 使用率降低了 25%,将 Twitte r 的 CPU 使用率降低了 30%。其次,采用 AL 的 Ariadne 使用较小尺寸的压缩(例如 256B-2K-32K)实现了与采用 EHL 的 Ariadne 类似的 CPU 使用率。第三,对于产生较 少热数据4的应用程序,例如 BangDream,使用 EHL 与使 用 AL 相比,CPU 使用率增加了约 3%。这是因为使用更 大的大小压缩更多的数据。不过,由于温数据和冷数据的 访问频率低于热数据,Ariadne 可以通过降低压缩和解压 缩操作的频率来有效抵消大尺寸压缩带来的 CPU 开销。

总体而言,与最先进的 ZRAM 相比,Ariadne 在所有配 置中平均 CPU 使用率降低了约 15%。我们得出的结论是 ,与基线 ZRAM 方案相比,Ariadne 显着降低了 CPU 使用 率,这强调了 HotnessOrg 和 AdaptiveComp 的有效性。

**图 11:不同版本 Ariadne 之间压缩和解压缩过程的标准化 CPU 使用率,标准化为 ZRAM 下这些过程的 CPU 使用率。**

![图 11](articles/a82/images/a82-003.png)

4We report the proportion of data at different hotness levels from traces in our GitHub repository [86] and the appendices of the extended version of the paper [87].

11

[Source page 12]

## 6.2.阿里阿德涅的分析

为了研究 Ariadne 关键技术的有效性,我们通过四个关键 辅助指标研究了 Ariadne 如何影响重新启动延迟和 CPU 使用率:i)压缩和解压延迟,ii)压缩率,iii)应用程序 重新启动的热数据识别的准确性和覆盖范围。

压缩和解压延迟。图 12 显示了评估的应用程序中的数据 压缩和解压缩延迟。我们评估了 Google Pixel 7 支持的 LZ O [71] 压缩算法。x 轴代表评估的应用程序,y 轴显示来 自其踪迹的数据的压缩和解压缩延迟。

**图 12:使用不同压缩交换方案(即不同版本的 Ariadne 和 ZRAM)的压缩和解压缩延迟。**

![图 12](articles/a82/images/a82-004.png)

我们提出两个关键观察结果。首先,Ariadne 的所有版 本都显着减少了解压延迟。例如,与基线 ZRAM 方案相比 ,配置 1K-2K-16K 的 Ariadne 将 YouTube 和 Twitter 的解 压延迟减少了约 60%,将 BangDream 的解压延迟减少了 约 90%。这是因为 Ariadne 对经常解压的数据(即热数据 和温数据)使用快速、小尺寸的压缩,从而实现快速解压 。其次,除 BangDream 之外的所有应用程序的压缩延迟 也都减少了。对于 YouTube 和 Twitter,配置为 1K-2K-16K 的 Ariadne-EHL 将压缩延迟减少了 20%。这种 减少主要是由于对冷数据使用了大尺寸压缩并减少了对热 数据的压缩操作。我们得出的结论是,Ariadne 显着减少 了各种应用程序的解压缩延迟,从而减少了应用程序重新 启动延迟。

压缩比。图13展示了使用不同压缩交换方案时不同应用的 数据压缩率。我们提出两个观察结果。首先,具有大小配 置 1K-4K-16K 的 Ariadne-EHL 始终为每个应用程序提供 比 ZRAM 更好的压缩比。这是因为较大的压缩块大小会 在所有数据热度级别上带来更好的压缩比(正如我们在第 3 节中讨论的)。其次,Ariadne-AL 使用较小的压缩块大 小(即 512B-2k-16K)实现了与 ZRAM 类似的压缩比。这 是因为我们选择尺寸配置来平衡压缩之间的权衡

解压延迟和压缩比。我们得出的结论是,与基线 ZRAM 方案相比,Ariadne 提供了相当甚至更好的压缩比,这可 以对应用程序重新启动延迟和闪存寿命产生积极影响。

**图 13:不同压缩交换方案下的压缩率。值越高越好。**

![图 13](articles/a82/images/a82-005.png)

热点数据识别的准确性和覆盖率。图 14 显示了所有评估 的应用程序的热点数据识别的 Coverage 和 Accuracy。 Coverage是指应用重新启动时正确预测的数据的百分比, Ac- curacy表示下次将使用的热门列表中的数据的百分比 ,包括重新启动和执行期间使用的数据。我们提出两个关 键观察结果。首先,Ariadne 的热数据 Coverage 平均约为 70%。当热数据被错误地分类为温数据或冷数据时,它会 被压缩为更大的大小,这可能会导致更长的解压延迟(更 多详细信息请参见第 6.3 节)。其次,热点数据识别率 Accuracy约为92%。这意味着我们的预测会因将热列表中 的所有数据存储在主内存中而受到较小的惩罚,因为 92% 的存储热数据将在下一次应用程序重新启动或执行中使用 。

**图 14:Ariadne 的热点数据识别方法针对不同应用的覆盖率和准 确性。**

![图 14](articles/a82/images/a82-006.png)

6.3.敏感性研究 我们分析了 Ariadne 中压缩块大小对压缩/解压缩延迟和压 缩率的敏感性。我们评估了两个示例配置,以说明大小配 置对图 15 中的压缩和解压缩延迟以及压缩比的影响。x 轴代表所有三个图中的目标应用程序。 y 轴分别显示来自 目标应用程序跟踪的数据的 (a) 压缩延迟、(b) 解压缩延迟 和 (c) 压缩率。

我们提出两个观察结果。首先,为不同热度级别的数据 选择不合适的压缩块大小会增加压缩和解压缩延迟或降低 压缩率。其次,使用非常大的

12

[Source page 13]

**图 15:敏感性研究:ZRAM、Ariadne-、AL-1K-4K-64K 和 Ariadne-AL-256-1K-4K 下的压缩延迟 (a)、解压缩延迟 (b) 和压 缩比 (c)。**

![图 15](articles/a82/images/a82-007.png)

冷数据的压缩块大小可以提高压缩率,而不会带来较长的 解压缩延迟。然而,如果数据分析不准确,它也会带来潜 在性能损失的重大风险。如果热数据或温数据被错误分类 为冷数据,则会使用更大的块大小对其进行压缩,从而导 致解压延迟更长,并且在应用程序重新启动期间的用户体 验更差。因此,即使对于冷数据,我们也避免使用过大的 块大小(例如,≥ 64K)。

## 6.4.开销分析

我们分析了所有三种技术的内存容量和 CPU 开销:Hotne ssOrg、AdaptiveComp 和 PreDecomp。首先,HotnessOrg 无需物理移动数据即可实现热度感知数据组织。相反,它 在压缩期间通过对 LRU 列表进行操作,采用新的数据选 择策略。该策略不会影响应用程序执行、重新启动延迟或 能耗,因为它只涉及 LRU 列表上的操作,从而在基线 ZR AM 系统上稍微增加它们。具体来说,Ariadne 增加了 LR U 列表操作,以便在重新启动新应用程序时将之前应用程 序的部分热数据移动到暖列表中。由于 LRU 列表操作比 交换 [5, 33] 快得多(例如 100× [88]),因此开销可以忽 略不计。其次,如果 AdaptiveComp 将不同时间使用的数 据压缩在一起,则可能会引入内存容量和 CPU 开销,如 第 4.3 节中所述。因此,热数据和温数据没有开销,因为 我们对它们使用小尺寸(即小于一页)压缩,确保所有解 压缩的数据将一起使用。冷数据的开销可以忽略不计,因 为由于识别精度高,冷数据不太可能被再次访问,如图14 所示。第三,如果预解压的预测不准确,PreDecomp可能 会导致内存容量开销和能耗增加。为了最大限度地减少此 类开销,我们仅预解压缩一页,确保较高的预测精度,如 表3所示。综上所述,Ariadne在计算和内存空间方面的开 销较小。

## 七、相关工作

据我们所知,Ariadne 是第一个根据数据的热度级别利用 不同压缩块大小的工作,同时还根据数据局部性特征执行 推测解压缩,以提高移动设备上压缩交换方案的性能。我 们已经将 Ariadne 与最先进的技术进行了广泛的比较

ZRAM 方案[10]在第6节中。在本节中,我们讨论两大类 的相关工作:基于闪存的交换方案和新兴的基于NVM的 交换方案。

基于闪存的交换方案。之前的几项工作 [6,8, 34, 37, 40, 69, 80, 89–91] 探索使用基于闪存的存储作为主存储器的扩展 。虽然这样做会增加内存容量,但由于写入次数增加,会 缩短闪存的使用寿命。一些先前的工作 [8, 34] 旨在通过减 少 Android 运行时垃圾收集器对页面交换造成的干扰来减 少对闪存的写入。 MARS [34] 跟踪经过运行时垃圾回收 的页面并避免对这些页面进行交换操作。 MARS 还采用 了多种闪存感知技术来加速交换操作。 Fleet [8] 仅对后台 应用程序即将失效的数据执行运行时垃圾收集,以减少对 长生命周期前台应用程序数据的不必要的交换操作。为了 进一步减少交换延迟,SmartSwap [33] 预测最常用的应用 程序,并提前将这些应用程序的数据动态交换到基于闪存 的交换空间。 FlashVM [80]沿着分配、读取和回写页面的 代码路径修改分页系统,以优化存储设备的使用以实现快 速交换。基于闪存的交换方案通常侧重于通过数据过滤或 高效的页面回写机制最大限度地减少闪存写入或加速交换 操作。相比之下,Ariadne 的关键思想是通过根据数据的 热度级别利用不同的压缩块大小来减少压缩、解压缩、换 入和换出操作的频率和延迟,同时还根据数据局部性特征 执行推测解压缩。 Ariadne 可以与这些先前基于闪存的交 换方案相结合。

一些基于 ZSWAP 的工作[5,92,93]旨在利用主存压缩方 案(例如,ZRAM)[10,11,48,49]和基于闪存的交换空间来 减少对闪存的写入。 ZSWAP [5,92,93] 的关键思想是首先 将页面移动到 zpool,然后将它们移出到辅助存储以容纳 新传入的页面。 ZSWAP 已并入 Ariadne(参见第 4 节)。

ZSWAP、ezswap [5] 的优化具有两个关键功能:1)压缩 匿名数据和文件数据,2)估计压缩率以有选择地决定压 缩哪个页面。第一个功能可以与 Ariadne 结合使用。虽然 第二个可以提高 zpool 效率,但它是以额外的压缩延迟为 代价的,并且可能会影响应用程序重新启动延迟。我们的 评估显示ezswap的压缩比估计开销占总压缩延迟的16.7% 。 Ariadne 通过对热数据和冷数据使用不同的压缩块大小 来避免高开销的压缩比估计。

新兴的基于 NVM 的交换方案。之前的几项工作 [32,33,38, 39,41–43,94] 研究了如何有效地为移动设备启用基于交换 的 NVM。这些工作旨在通过分离冷热数据并有效利用硬 件功能来提高交换方案的性能。例如,

13

[Source page 14]

CAUSE [38] 为移动设备引入了一种混合内存架构,可以 根据数据的重要性智能地分配 DRAM 或 NVM。另外两项 先前的工作 [39, 41] 利用 Android 设备的基于 NVM 的交 换空间,利用冷热数据管理来有效处理 DRAM 和 NVM 之间的交换。这些工作没有利用不同数据热度或关键性的 移动工作负载的压缩延迟和压缩率之间的权衡。 Ariadne 是对这些新兴的基于 NVM 的交换方案的补充。

八、结论 用于管理移动设备上有限主内存容量的最先进的压缩交换 方案会导致应用程序重新启动延迟延长和 CPU 使用率较 高。为了解决这个问题,我们为移动设备引入了一种新的 压缩交换方案,称为 Ariadne。 Ariadne 根据数据的热度级 别利用不同的压缩块大小,同时还根据数据局部性特征执 行推测解压缩,以提高压缩交换方案的性能。我们在具有 尖端 Android 操作系统的真实商用智能手机上实施和评估 Ariadne。我们的实验评估结果表明,Ariadne 在应用程序 重新启动延迟和 CPU 使用率方面都超越了最先进的交换 方案。

致谢 我们感谢 HPCA 2025 的匿名审稿人提供的令人鼓舞的反 馈。我们感谢 SAFARI 研究小组成员提供了激励性的智力 环境和反馈。我们感谢谷歌、华为、英特尔和微软等行业 合作伙伴的慷慨捐赠。这项工作得到了半导体研究公司 (S RC)、ETH 未来计算实验室 (EFCL) 和新兴智能系统人工 智能芯片中心 (ACCESS) 的部分支持。

## 参考

[1] N. Lebeck、A. Krishnamurthy、H. M. Levy 和 I. Zhu,“结束无意义的杀戮: 改进移动操作系统的内存管理”,USENIX ATC,2020 年。 [2] FinacesOnline,“2 024 年全球智能手机和移动电话用户数量:人口统计、统计数据、预测”,https://f inancesonline.com/ number-of-smartphone-users-worldwide/,2024 年。[3] T. Deng、 S. Kanthawala、J.Meng、W.Peng、A.Kononova、Q.Hao、Q.Zhang 和 P.David,“ 通过日志跟踪和自我报告测量智能手机使用情况和任务切换”, Mobile Media & Communication,2019 年。[4] Linux 基金会,“Linux 概念概述” , https://www.kernel.org/doc/html/latest/admin-guide/mm/concepts.html#anonymous-memory,2024 年。[5] J. Kim、C. Kim 和 E. Seo,“ezswap:移动设备的增强型压 缩交换方案”,IEEE Access,2019 年。[6] S. Bergman、N. Cassel、M. Bjørling 和 M. Silberstein, “ZNSwap:取消阻止您的交换”,USENIX ATC,2022 年,第 1-1 8 页。 [7] S. Son、S. Y. Lee、Y. Jin、J. Bae、J. Jeong、T. J. Ham、J. W. Lee 和 H. Yoon,“ASAP:通过自适应预分页实现快速移动应用程序切换”,载于 USENIX ATC,2021 年。 [8] J. Huang、Y. 张、J. Qiu、Y. Liang、R. Ausavarungniru n、Q. Li 和 C. J. Xu,“更多应用程序,通过前/后台感知 GC 交换协同设计在移动 设备上实现更快的热启动”,ASPLOS,2024 年。 [9] Y. Liang、J. Li、R. Ausavaru ngnirun、R. Pan、L. Shi、T.-W. Kuo 和 C. J. Xu,“Acclaim:自适应内存回收以改 善 Android 系统中的用户体验”,USENIX ATC,2020 年。[10] N. Gupta,“ZRA M:基于压缩 RAM 的块设备。Linux 基金会,旧金山,加利福尼亚州,美国。[在 线]”,https://www.kernel.org/doc/Documentation/blockdev/zram.txt,2021 年。

[11] M. K. Johnson,“块设备驱动程序简介。Linux 基金会,Linux Journal [在线]” ,https://www.linuxjournal.com/article/2890,1995。 [12] Linux Patch,“Zoop 补丁 :ZRAM 使用通用 Zpool 接口。[在线]”,2019 年, https://patchwork.kernel.org/pr oject/linux-mm/patch/20191010232030。 af6444879413e76a780cd27e@gmail.com/#22 936275。 [13] C. Shin, J.-H。 Hong 和 A. K. Dey,“智能手机移动应用程序使用情 况的理解和预测”,UbiComp,2012 年。 [14] P. Leroux、K. Roobroeck、B. Dhoedt 、P. Demeester 和 F. De Turck,“通过基于情境的学习预测移动应用程序使用情况 ”,JAISE,2013 年。 [15] Z. Shen、K. Yang、W. Du、X.Zhao 和 J.Zou,“Deepap p:用于移动应用程序使用情况预测的深度强化学习框架”,SenSys,2019 年。[16 ] M. Matsumoto、R. Kiyohara、H. Fukui、M. Numao 和 S. Kurihara,“手机操作上 下文感知接口的提议”,INSS,2008 年。[17] R. Baeza-Yates、D. Jiang、F. Silvestr i 和 B. Harrison,“预测您将要使用的下一个应用程序”,WSDM,2015 年。 [18] N. Natarajan、D. Shin 和 I. S. Dhillon,“您下一步将使用哪个应用程序?与交互上 下文的协同过滤”,RecSys,2013 年。 [19] A. Parate、M. Böhmer、D. Chu、D. Ga nesan 和 B. M. Marlin,“在手机上更快地访问应用程序的实用预测和预取”,载于 UbiComp,2013 年。 [20] Y. Wang、X. Liu、D. Chu 和 Y. Liu,“EarlyBird:通过 内容偏好挖掘和使用模式分析对社交网络源进行移动预取”,载于 UbiComp MobiHoc,2015。[21] J. Lee、K. Lee、E. Jeong、J. Jo 和 N. B. Shroff,“CAS:交 互式移动系统中的上下文感知后台应用程序调度”,IEEE Journal on Selected Areas in Communications,2017。[22] K. Zhu、X. He、B. Shang、L. Zhang、A. Patta vina et al.,“你的系统有多危险?智能手机?具有隐私保护的应用程序使用建议, ”MIS,2016 年。[23] I. Shklovski、S.D. Mainwaring、H. H. Skúladóttir 和 H. Borgth orsson,“应用程序空间中的泄漏和令人毛骨悚然:隐私和移动应用程序使用的看 法”,SIGCHI,2014 年。[24] K. Martin 和 K. Shilton, “将移动应用程序隐私置 于上下文中:对移动设备用户隐私期望的实证研究”,The Information Society,20 16 年。[25] D. Chu、A. Kansal 和 J. Liu,“使用预测用户上下文快速启动移动设备 应用程序”,ACM MobiSys,2012 年。[26] Google,“Google Pixel 7 简介”, http s://en.wikipedia.org/wiki/Pixel_7,2022。[27] Android,“Android 14 发行说明”,h ttps://developer.android.com/about/versions/14

, 2023 年。[28] C. Newsroom,“Google 的 Android 成为世界领先的智能手机平 台。” https://www.canalys.com/newsroom/google [29]“Linux 内核档案。” https:// www.kernel.org/。 [30] 梁勇,潘瑞,杜雅娟,付成,施丽,T.-W. Kuo 和 C. Xu, “移动设备上的预读效率:观察、表征和优化”,IEEE TC,2020 年。 [31] Y. Lia ng、R. Pan、T. Ren、Y. Cui、R. Ausavarungnirun、X. Chen、C. Li、T.-W. Kuo 和 C. J. Xu,“CacheSifter:筛选缓存文件以提高移动性能和使用寿命”,FAST,202 2 年。[32] D. Liu、K.zhong、X. Zhu、Y. Li、L. Long 和 Z. Shao,“用于构建高性 能移动设备的基于非易失性内存的页面交换”,IEEE TC,2017 年。[33] X. Zhu、 D. Liu、K.zhong、J. Ren 和 T. Li,“SmartSwap:移动系统中的高性能和用户体验 友好的交换”,DAC,2017。 [34] W.Guo、K.Chen、H.Feng、Y.Wu、R.Zhang 和 W.Zheng,“MARS:通过 Flash 感知页面交换加快移动应用程序重新启动速度” ,IEEE TC, 2015 年。[35] A. Boroumand、S. Ghose、Y. Kim、R. Ausavarungnirun 、E. Shiu、R. Thakur、D. Kim、A. Kuusela、A. Knies、P. Ranganathan et al.,“消 费类设备的 Google 工作负载:缓解数据移动瓶颈”,ASPLOS,2018 年。[36] C. L i, Y. Liang, R. Ausavarungnirun, Z. Zhu, L. Shi, 和 C. J. Xu,“ICE:在资源有限的移 动设备上协作内存和进程管理以实现用户体验”,载于 EuroSys,2023 年。 [37] X . Zhu、D. Liu、L. Liang、K.zhong、L. Long、M. Qiu、Z. Shao 和 E. H.-M. Sha,“ 使用 SwapBench 重新审视移动系统中的交换”,FGCS,2017 年。[38] Y. Kim、M . Imani、S. Patil 和 T. S. Rosing,“原因:移动设备使用非易失性内存的关键应用 程序使用感知内存系统”,ICCAD,2015 年。[39] K.zhong、D.Liu、L.Long、J.Re n, Y. Li 和 E. H.-M. Sha,“通过移动设备中的代码迁移构建 NVRAM 感知交换” ,TPDS,2017。[40] J. Kim 和 H. Bahn,“智能手机 I/O 特性分析 - 实现智能手机 中的高效交换”,IEEE Access,2019。[41] J. Kim 和 H. Bahn,“混合和分层交换 架构的比较”在 Android 中使用 NVM,”JSTS,2018 年。[42] G. F. Oliveira、S. Ghose、J. Gómez-Luna、A. Boroumand、A. Savery、S. Rao、S. Qazi、G. Grignou、 R. Thakur、E. Shiu et al.,“利用新兴非易失性内存扩展消费设备的内存容量:一 项实验研究”, arXiv:2111.02325,2021 年。[43] G. F. Oliveira、S. Ghose、J. Góm ez-Luna、A. Boroumand、A. Savery、S. Rao、S. Qazi、G. Grignou、R. Thakur、E. Shiu et al.,“利用新兴非易失性内存扩展消费设备的内存容量:一项实验研究” ,IEEE Access,2023 年。[44] Y. Cai、S. Ghose、E. F. Haratsch、Y. Luo 和 O. Mutl u,“基于闪存的固态驱动器中的错误表征、缓解和恢复”,Proceedings of the IEEE,2017 年。

## 14

[Source page 15]

[45] Y. Luo、Y. Cai、S. Ghose、J. Choi 和 O. Mutlu,“WARM:通过写入热度感 知保留管理提高 NAND 闪存寿命”,MSST,2015 年。 [46] Android,“进程间的 内存分配过程”,https://developer.android.com/topic/performance/memory-manageme nt,2023 年。 [47] Apple,“iOS内存深度探究”,2018 年,https://developer.apple. com/videos/play/wwdc2018/416//。 [48] Linux 基金会,“内核内存压缩”,2013 年 ,https://lwn.net/Articles/545244/。 [49] Linux 基金会,“3.14 合并窗口第 3 部分” ,2014 年,https://lwn.net/Articles/583681/。 [50] Linux 基金会,“Linux 内核中最 近最少使用 (LRU) 算法”,https://www.kernel.org/doc/Documentation/vm/zswap.txt ,2021。 [51] N. Gupta,“Zram 读写单元”,https://www.kernel.org/doc/Document ation/blockdev/zram.txt,2024。 [52] “OPPO智能手机”https://www.oppo.com/cn/s martphones/。 [53] Google,“Google Pixel 5 简介”,https://en.wikipedia.org/wiki/P ixel_5,2020。 [54] 三星社区,“智能手机 Galaxy S 中的 ZRAM 是什么”,https:/ /r2.community.samsung.com/t5/Galaxy-S/What-is-Z-RAM/td-p/10787922。 [55] N. Jak ob,“响应时间:三个重要限制”,https://www.nngroup.com/articles/response-time s-3-important-limits/,1993。 [56] Android,“Perfetto - 系统分析、应用程序跟踪和 跟踪分析”,https://perfetto.dev/,2023。 [57] K.zhong、D.Liu、L.Liang、X.Zhu 、L. Long、Y. Wang 和 E. H.-M. Sha,“智能手机节能内存分页”,IEEE TCAD, 2015。[58] M. Hort、M. Kechagia、F. Sarro 和 M. Harman,“移动应用程序性能优 化调查”,TSE,2021。[59] Y.-C.张,W.-M。陈,P.-C。修,Y.-Y。林和T.-W。 Kuo,“Lsim:移动图形应用的超轻量级相似性测量”,DAC,2019。 [60] D. T. Nguyen、G. Zhou、X. Qi、G. Peng、J. Zhao、T. Nguyen 和 D. Le,“存储感知智 能手机节能”,UbiComp,2013。 [61] W. Yin、M. Xu、Y. Li 和X. Liu,“LLM 作为移动设备上的系统服务”,arXiv preprint arXiv:2403.11805,2024 年。[62] A. Karapantelakis、P. Alizadeh、A. Alabassi、K. Dey 和 A. Nikou,“移动网络中的生 成式 AI:一项调查”,Annals of Telecommunications,2024 年。 [63] H. Wen、Y. Li、G. Liu、S. Zhu、T. Yu、T. J.-J。 Li、S. Jiang、Y. Liu、Y. Zhang 和 Y. Liu,“ 授权法学硕士使用智能手机实现智能任务自动化”, arXiv preprint arXiv:2308.15272,2023 年。 [64] M. Yavuz、E. Çorbac�o ̆glu、A. N. B a ̧so ̆glu、T. U. Daim 和 A. Shaygan,“增强现实技术采用:案例土耳其的移动应用 程序”,Technology in Society,2021 年。[65] K. Perera、A. Gamage、M. Jawahir、 G. Dias 和 K. Sandaruwan,“增强现实支持心理和生理急性压力的自助干预”, FTC,2021 年。[66] S. Criollo-C, D. Abad-Vásquez、M. Martic-Nieto、F. A. Velásqu ez-G、J.-L。 Pérez- Medina 和 S. Luján-Mora,“通过工程教育中的增强现实移动 应用程序实现新的学习体验”,Applied Sciences,2021 年。 [67] H. F. Hanafi、M. H. Abd Wahab、K.-T。 Wong, A. Z. Selamat、M. H. M. Adnan 和 F. H. Naning,“ 移动增强现实洗手 (MARHw):指导社区改善洗手效果以对抗 COVID-19 疾病的移 动应用程序”,IJIE,2020 年。[68] Android,“Power Rails”,https://developer.a ndroid.com/studio/profile/power-profiler,2021 年。 [69] C. Li、L. Shi、Y. Liang 和 C. J. Xu,“SEAL:移动设备的用户体验感知两级交换”,IEEE TCAD,2020。 [7 0] K. Lee,“LZ4 压缩和改善启动时间”,https://events.static.linuxfound.org/sites/e vents/files/lcjpcojp13_klee.pdf, 2013年。

[71] M. F. Oberhumer,“LZO 实时数据压缩库”,https://www. oberhumer.com/ope nsource/lzo/,2017。 [72] Y. Mao,Y. Cui,T.-W。 Kuo 和 C. J. Xu,“Trace:基 于快速 Transformer 的通用无损压缩器”,WWW,2022 年。 [73] M. Mahoney,“ 大型文本压缩基准”,https://www.mattmahoney.net/dc/text.html,2011 年。 [74] V. Young、S. Karyappa 和 M. K. Qureshi,“CRAM:基于硬件的高效内存压缩以增强 带宽”,arXiv preprint arXiv:1807.07685,2018。[75] D. R. Carvalho 和 A. Seznec ,“了解缓存压缩”,TACO,2021。[76] Linux 文档,“页帧回收”。 [在线的] 。可用:https://www.kernel.org/doc/gorman/html/understand/understand013.html [77] Linux 基金会,“内存 Cgroup 文档”,https://www.kernel.org/doc/Documentation/cg roup-v1/memory.txt,2013。 [78] G. Pekhimenko、V. Seshadri、O. Mutlu、P. B. Gib bons、M. A. Kozuch 和 T. C. Mowry,“Base-delta-immediate Compression:片上缓 存的实用数据压缩”,PACT,2012。 [79] G. Pekhimenko、V. Seshadri、Y. Kim、 H. Xin、O. Mutlu、P. B. Gibbons、M. A. Kozuch 和 T. C. Mowry,“线性压缩页面 :A低复杂性、低延迟主内存压缩框架”,in MICRO,2013 年。[80] M. Saxena 和 M. M. Swift,“FlashVM:闪存上的虚拟内存管理”,USENIX ATC,2010 年。[81 ] P. Dempsey,“消费者技术评论。拆解:小米 MiII 智能手机”, Engineering & Technology,2021 年。 [82] A. Al-Shaikh、A. Shaheen、M. R. Al-Mo usa、K. Alqawasmi、A. S. Al Sherideh 和 H. Khattab,“64 位 ARM 处理器性能的 比较研究”。 JIMT,2023。[83] H. Seo、P. Sanal、A. Jalali 和 R. Azarderakhsh,“ 64 位 ARM Cortex-A 处理器上 SIKE Round 2 的优化实现”, IEEE Transactions on Circuits and Systems I: Regular Papers,2020。[84] Android, “Monkeyrunner 工具”,https://developer.android.com/studio/test/monkeyrunner, 2 021. [85] P. K. D. Pramanik、N. Sinhababu、B. Mukherjee、S. Padmanaban、A. Mait y、B. K. Upadhyaya、J. B. Holm-Nielsen 和 P. Choudhury,“功耗分析、测量、管 理和问题:智能手机电池和能源使用的最新回顾”,IEEE Access, 2019.[86]“Ari adne GitHub 存储库”,https://github.com/CMU-SAFARI/Ariadne,2025。[87]Y.Lia ng、A.Shen、C.J.Xue、R.Pan、H.Mao、N.M.Ghiasi、Q.Jiang、R.Nadig、L.Li、R. Ausavarungnirun、M.Sadrosadati 和 O.Mutlu, “Ariadne:一种热感知和大小自适 应压缩交换技术,用于快速应用程序重新启动并减少移动设备上的 CPU 使用率” ,arXiv,2025 年。[88] PHISON 博客,“带和不带 DRAM 的 SSD 之间的重要差 异”,2024 年。[在线]。可用:https://phisonblog.com/dram-or-not-the-difference- Be tween-dram-and-dram-less-ssds-and-why-it-matters/ [89] S.-H. Kim、J. Jeong 和 J.-S。 Kim,“移动系统的应用程序感知交换”,TECS,2017 年。[90]“什么是 RAM Pl us 以及如何使用它?” 2022 年,https://www.samsung.com/sg/support/mobile-device s/what-is-ram-plus-and-how-to-use-it/。 [91]《如何使用小米虚拟内存为你的设备提 速?》 2022,https://xiaomiui. net/如何使用-xiaomi-virtual-ram-to-speed-up-your-devi ce-31416/. [92] S.Jennings,“ZSWAP 是用于交换页的轻量级压缩缓存”,https://w ww.kernel.org/doc/Documentation/vm/zswap.txt。 [93] J. Han、S. Kim、S. Lee、J. Le e 和 S. J. Kim,“基于每进程回收的混合交换方案,提高 Android 智能手机的性能 ”,IEEE Access,2018。 [94] K.zhong,T. Wang,X. Zhu,L. Long,D. Liu,W. Liu,Z. Shao 和 E. H.-M. Sha,“通过非易失性内存构建高性能智能手机:交换方 法”,EMSOFT,2014 年。

## 15
