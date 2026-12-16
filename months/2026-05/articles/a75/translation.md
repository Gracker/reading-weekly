
[Source page 1]

## 本机应用程序与 Web 应用程序:比较 Andro id 应用程序及其 Web 对应应用程序的能耗和 性能

Ruben Horn, Abdellah Lahnaoui, Edgardo Reinoso, Si Cheng Peng, Vadim Isakov, Tanjina Islam, Ivano Malavolta Vrije Universiteit 阿姆斯特丹,荷兰 {r.horn | a.lahnaoui | e.j.reinosocampos | s3.peng | v2.isakov}@student.vu.n l, {t.islam | i.malavolta}@vu.nl

Abstract—Context。许多互联网内容平台(例如 Spotify 和 Y ouTube)通过本机应用程序和网络应用程序提供服务。 尽管这 些应用程序向最终用户提供类似的功能,但使用其本机版本或 Web 版本可能会导致不同程度的能耗和性能。 Goal。 本研究 的目标是实证评估 Android 上互联网内容平台背景下本机和 We b 应用程序的能耗和性能。

Method。 我们选择了 5 个类别的 10 个互联网内容平台。然后 ,我们根据原生版本和Web版本的能耗、网络流量、CPU负载、 内存负载和帧时间来衡量它们; 然后,我们对收集到的措施进 行统计分析并报告我们的结果。

Results。我们确认,本机应用程序消耗的能量明显低于 Web 应 用程序,且影响较大。 Web 应用程序使用更多的 CPU 和内存, 具有统计显着性差异和较大的效应量。 因此,我们得出的结论 是,本机应用程序需要的硬件资源往往比它们的应用程序少。

尽管这些应用程序向最终用户提供类似的功能,但使用其 本机版本或 Web 版本可能会导致不同程度的能耗和性能 。

相应的网络版本。网络流量表现 统计上的显着差异有利于本机应用程序,且影响较小。 我们的 结果不允许我们就帧时间得出任何结论。

Conclusions。 根据我们的结果,我们建议用户尽可能使用本机 应用程序而不是 Web 应用程序访问互联网内容。 此外,本研究 的结果激发了对移动 Web 应用程序和 Android 浏览器运行时资 源使用优化的进一步研究。

一、我NTRODUCTION

近年来,移动设备的市场份额呈爆炸式增长。 2016 年 超过台式电脑,截至 2022 年约占设备的 60% [1]。这使其 成为互联网内容平台的主要目标,其中包括通过互联网提 供信息或服务的任何提供商。许多互联网内容平台(例如 Spotify 和 YouTube)通过本机应用程序和网络应用程序提 供服务。 本机应用程序是安装在目标设备上的独立软件 包,通常与所有静态资源捆绑在一起,而 Web 应用程序 由 HTML 文档、CSS 样式表和用于客户端计算的 JavaScri pt 组成。 Web 应用程序通过 Web 浏览器访问,每次打开 Web 应用程序时都会下载其资源(除非已缓存)。动态内 容在运行时加载,通常通过 HTTP(S) 从远程端点加载。 内容平台有动力通过本机应用程序和 Web 应用程序提供 服务(如图 1 所示),并具有完整或几乎完整的功能对等 ,以便吸引尽可能多的用户。

**图 1:Reddit 原生 Android(左)与 Web 应用(右)**

![图 1](articles/a75/images/a75-001.png)

由于多种因素,例如用户的环保意识、电池寿命的延长 以及有助于提高可用性的感知响应能力,用户可能会被激 励使用其中任何一种。 然而,人们不应该认为这将是一 个普遍的决定,因为值得注意的流行平台在呈现其内容的 类型和方法上差异很大。例如,YouTube 和 TikTok 几乎 只提供视频,而 Facebook、Twitter 和 Reddit 等其他社交 媒体平台则由文本、图像和视频组合而成。 使用此类平 台的一个非常重要的部分是消费它们提供的内容,这可以 通过本机应用程序或相应的移动 Web 应用程序实现。视 频内容比音频播放需要更多的能量和处理能力的观察是微 不足道的。 用户可以根据不同活动的电池寿命差异来推 断这一点。苹果等一些制造商也在设备规格中的不同活动 的预期电池寿命中报告了这一点 [2]。 衡量本机应用程序 和 Web 应用程序之间的性能和能耗差异程度是一个重要 的研究途径。 这个问题的答案可能有助于决定用户应该 考虑任何给定平台的哪个版本。

本研究的目的是比较原生 Android 应用程序和 Web 应用 程序的能耗和性能。为此,我们精选了10个互联网内容

[Source page 2]

跨5个类别的平台。 然后,我们根据原生版本和Web版本 的能耗、网络流量、CPU负载、内存负载和帧时间来衡量 它们; 然后,我们对收集到的措施进行统计分析并报告 我们的结果。

根据我们的结果,我们建议用户通过网络应用程序使用 本机应用程序访问互联网内容,尽可能优化其设备的电池 寿命。维护同一应用程序的两个不同版本(在不同平台的 多个本机应用程序的情况下可能更是如此)需要提供商提 供额外的资源。因此,开发人员可能会对结果感兴趣,以 决定哪种类型的应用程序最适合其特定平台。仅专注于一 种版本可能会让他们降低开发成本。 此外,本研究的结 果将激发对移动 Web 应用程序和 Android 浏览器运行时资 源的优化使用的进一步研究。

二. EXPERIMENT DEFINITION

这项研究的目标是analyze app types for the purpose of evaluation with respect to their energy consumption and performance from the point of view of a user in the context of Internet content platforms on Android。 从目标出发,我们得出以下两个分别关注能源和性能的 研究问题:

RQ1 How does energy consumption vary between native and Web versions of the same app? 在本机和 Web 之间,媒体编解码器、内容(预)获取和 缓存策略或用户界面行为等技术差异可能会影响移动应用 程序的能耗和性能。我们怀疑在实践中,能源消耗和性能 可能存在统计上的显着差异。为了定量地回答这个问题, 应用程序在以典型方式与内容交互时在一定时间内的能耗 以焦耳 (J) 为单位进行测量。典型的用户交互可能因应用 程序而异,具体取决于使用内容所需的输入量。 为了模 拟内容的连续消费,我们提供了自定义输入序列

分别为最大设备容量和内存利用率(以千字节 (kB) 为单 位)的百分比。 刷新率是渲染的两个连续帧之间的时间 ( ns),网络流量是设备发送和接收的字节总量 (B)。 较低 的帧速率可能表明硬件资源利用率或可用性不足,而在类 似的硬件利用率下较高的网络流量可能表明数据处理更有 效。 CPU 和内存利用率都会被测量,因为某些(但不是 全部)内容是严格线性的(视频)。

三. EXPERIMENT PLANNING A. Subjects Selection

为了选择本研究的主题,我们首先从 Tranco 列表 [3] 中 获取访问量最大的前 2000 个完全合格域名的列表,以及 从 Kaggle 数据集 [4] 中获取 Google Play 商店中下载次数 最多的前 2000 个本机应用程序的列表。 接下来,我们使 用不带顶级域的域名和基于每个单词的精确小写字符串比 较的应用程序名称在两个列表之间创建成对匹配,并过滤 掉所有无法匹配的元素。这是必要的,因为有时应用程序 名称包含其他单词。 包名称标识符的匹配未产生正确的 结果,因为一些公司在品牌重塑过程中更改了其应用程序 名称和在 Web 上使用的域,但包名称无法更改。 由此, 我们获得了 170 个无重复域名的列表。每个平台的类别源 自 Google Play 商店中的应用程序类别,并在表 I 中进行 了描述。其他类别(如实用程序或游戏)被排除在外,因 为它们不适合本研究; 由于相应类别中应用程序的功能 多样性、缺乏从远程源动态加载的内容或缺乏 Web 应用 程序版本。为了

表一:选定的内容平台类别

Category Description News Online newspapers, magazines as well as specialized offerings such as in weather, finance, and sport Social media User driven platforms including messaging, (micro-每个内容平台,例如,连续滚动加载 E-Commerce )blogging and image boards Online retail, review, and trading platforms 新闻提要中出现新项目或观看视频时没有输入。 由于本 机版本和 Web 版本之间的内容质量可能有所不同(压缩 、可用分辨率、协议开销),因此我们还测量网络流量。

RQ2 How does performance vary between native and Web versions of the same app?

本机 Android 应用程序主要用 Java 编写,而 Web 应用程 序在浏览器应用程序的 HTML 和 JavaScript 引擎中运行。 这可能会导致计算开销,但与本机应用程序相比,用户界 面组件的性能及其 Web 开发人员的使用甚至可以得到更 优化。对于这个研究问题,我们考虑硬件资源(CPU、内 存)的利用率和用户界面所达到的刷新率以及网络流量。 测量 CPU 利用率

Audio streaming Playback of recordings or live streams Video streaming Playback of recordings or live streams

我们在表一中的每个类别中随机抽取两个项目。 这是通 过生成整个列表的随机排列并对其进行迭代来完成的。 对于每个项目,我们执行以下步骤,直到选择 10 个主题 :

1) 验证 Android 是否存在可比较的本机和 Web 应用程序 2) 根据表 I 确定类别 3) 如果为当前项目的类别选择的项 目少于两个,请选择当前项目(参见表 I)

虽然调查的应用程序数量相当少,但每个类别拥有 多个应用程序可能有助于支持任何调查结果的普遍性。 我们只考虑原生 Android 应用程序和在 Android 版本中运 行的 Web 应用程序

[Source page 3]

Google Chrome 浏览器的限制限制了研究范围。本机版本 和 Web 版本之间的许多默认应用程序设置有所不同,例 如自动播放视频预览和默认分辨率。为了简化实验,我们 考虑默认的应用程序设置,假设它们没有被大多数用户更 改,并且是由开发人员有意识地设置的。 此外,只有可 以通过免费帐户使用而无需提供电话号码且不受区域限制 的应用程序才被认为可以简化实验。使用相似名称的误报 匹配将被手动删除。使用这种方法,我们获得了表二中列 出的以下研究对象。

表二:主题

变量表示性能。 CPU 负载 (c) 和帧时间 (f ) 是连续的, 而内存负载 (m) 和网络流量 (n) 是离散的。 这些变量是使 用 Android Runner 实验框架 [5] 的不同插件捕获的,即框 架本身提供的 batterystats、Android 和 fram- etimes 插件 。 网络流量使用自定义脚本以字节为单位进行测量,该 脚本计算操作系统使用 dumpsys 实用程序 [6] 测量的总流 量的差异。

C. Experimental Hypotheses 让 μdt 表示给定因变量 (d) 和 APP TYPE (t) 的样本平均 值。对于我们的第一个研究问题,零假设是任何本机应用 程序的平均能耗与其对应的 Web 应用程序相同。 因此, 另一种假设是同一应用程序的本机版本和 Web 版本在能 耗方面存在差异。 由于我们不知道本机应用程序是否会 比 Web 应用程序消耗更多或更少的能量,因此我们使用 双边统计测试。

YouTube youtube.com Video streaming H0 : μenative = μeWeb Ha : μenative /= μeWeb (1)

B. Experimental Variables

在以下段落中,我们确定了两个研究问题的自变量和因 变量。 因变量如表三所示。

表 III:因变量

对于第二个研究问题,我们研究了网络流量 (n)、CPU 负 载 (c)、内存负载 (m) 和帧时间 (f ) 所指示的性能。 零假 设是主题的本机版本和 Web 版本之间这四个因变量中任 何一个的均值没有差异。另一种假设指出,存在于

至少有一个变量与本地变量显着不同 Variable Description RQ 和网络版本。 再次强调,我们不做任何事前准备 Energy consumption (e) Energy consumption is measured in Joules (J) as the energy consumed by the mobile device during the experi-ment run

RQ1 假设原生和Web之间差异的符号,因此需要进行双面统计 检验。

Network traffic (n) Amount of data in Bytes (B) sent and RQ2 H0 : μdnative = μdWeb ∀d ∈ {n, c, m, f } (2) received by the mobile device during the experiment run Ha : μd native /= μd Web ∃d ∈ {n, c, m, f }

CPU load (c) Mean relative (%) device CPU uti-RQ2 lization across all cores Memory load (m) Mean (kB) device memory utilization RQ2 D. Experiment Design 我们的实验只有一个因素,导致一个简单的结果 Frame time (f ) Median time in nanoseconds (ns) be-tween two successive frames (We use median as an aggregation measure, since we expect extreme outliers due to apps blocking on the main thread

RQ2 设计。 我们考虑了 5 种不同的类别,如表 I 中所述。此 外,我们有 2 种不同的应用程序类型:本机应用程序和 W eb 应用程序。 最后,对于每个类别,将评估两个主题, 例如该类别中的 YouTube 和 Twitch during certain operations)

对于我们的第一个有关能源消耗的研究问题,我们只有 一个独立的名义变量 APP TYPE。与该变量相对应的因素 的两种可能的处理方法是“本地”和“网络”。 这决定 了用户是否应该与相应内容平台的本机应用程序或 Web 应用程序进行交互。 因此,每次运行 3 分钟的固定长度 都会根据该因素的处理选择具体的应用程序和版本进行模 拟交互。 第一个研究问题的单一因连续变量是设备的能 耗 (e)。

对于我们的第二个研究问题,我们有与第一个研究问题 相同的自变量 APP TYPE 和可能的相应值。 这里多重依 赖

的视频流媒体平台。 因此,实验的总试验次数为 20 次。 此外,总运行时间选择为 3 分钟(180 秒)。 这是一个重 要的长度,可以为我们的测量捕获有意义的数据。 为了 考虑到收集到的能量测量值可能存在的波动并达到更高的 统计功效[7],每个受试者的重复次数为25次,导致所有受 试者总共运行500次。这应该有助于平均我们的结果,从 而减少运行之间微小变化的影响。 冷却过程可确保每次 运行后设备的能耗、电源状态以及温度恢复到环境水平。 为了实现这一点,我们在每次运行后暂停实验执行 30 秒 。

Native app ESPN Web app espn.com Category News The Weather Channel weather.com News LinkedIn linkedin.com Social media Pinterest pinterest.com Social media Coupang coupang.com E-Commerce Shopee shopee.tw E-Commerce SoundCloud soundcloud.com Audio streaming Spotify spotify.com Audio streaming Twitch twitch.tv Video streaming

[Source page 4]

Android Runner 框架还为每次运行增加了 60 秒的框架开 销。最终,考虑到上述所有因素,实验执行的总持续时间 为 37.5 小时。

E. Data Analysis

由于所选指标不可能出现零值或负值,因此任何包含此 类值或缺少任何值的运行都表明执行中出现一些失败。 因此,这些运行不包括在分析中,以避免结果不准确。对 于每个主题,我们确保原生版本和网络版本拥有相同数量 的数据点。我们通过随机选择丢弃额外的运行。对于所有 测试,我们使用标准似然阈值 α = 0.05。 在我们的实验 中,总体是 Google Play 和 Web 上可用的所有对应本机和 Web 应用程序对的集合。从测量中获得每次运行的因变量 后,对它们进行定量分析。

a) Data description and exploration: 通过使用盒抖动 混合图可视化每个因变量和处理的数据来获得初步见解。

b) Testing for normality: 使用 Shapiro-Wilk 检验,我 们确定每个因变量的数据是否在 CATEGORY 的所有值上 服从正态分布。 通过密度图和分位数-分位数 (QQ) 图进 行目视检查。

c) Given normality: 我们通过执行配对 t 检验来调查 所有类别的本机版本和 Web 版本之间的差异。 由于我们 不对残差的符号做出任何事先假设,因此我们执行双尾检 验。如果可以发现显着差异并且可以拒绝假设集 1 中的 H0,我们可以使用 Cohen 的 d 度量来量化效应大小。 获 得的效应大小根据[8]的建议进行解释。

d) Not given normality: 我们使用非参数测试来研究本 机版本和 Web 版本之间的差异。 首先,我们不考虑类别 ,并应用 Wilcoxon 符号秩检验,如果发现统计显着差异 。 在这种情况下,我们从假设集 2 中拒绝 H0。为了量化 效果,我们使用 Cliff 的 delta。我们的解释参考了[9]。

四. 埃XPERIMENT 埃XECUTION

用于实验的代码的复制包可通过匿名存储库 [10] 获得。

A. Preparation

第一步包括下载在第 III 部分中选择作为研究主题的本 机应用程序列表。为此,我们从 Google Play 商店下载相 应的应用程序,并使用 Android 调试桥 (ADB) [11] 提取 A PK 文件。 为了方便起见,在运行实验之前,使用一个简 单的 bash 脚本来安装或卸载所有 APK 文件。 这可以保 证使用正确的应用程序版本(复制包中提供本机应用程序 版本:请参阅第 IV 节),并在实验期间节省时间

因为应用程序在运行之间不会安装和卸载。 此外,通过 首先从设备中删除所有受试者,我们保证他们在实验过程 中将使用默认配置。 Web 应用程序在 Google Chrome 浏 览器应用程序中运行。选择此 Web 浏览器是因为它在移 动设备上拥有最高的市场份额 [12]。 一些互联网内容平 台要求用户进行身份验证才能使用其内容。 由于这是一 个艰难且耗时的自动化过程,并且可能会进一步显示动态 用户界面元素,因此初始设置的一部分包括本机和 Web 应用程序的手动用户身份验证。此时,实验已准备好执行 以下步骤。

B. Setup

接下来,我们描述我们的实验设置,如图 2 所示。实验 使用实验框架 Android Runner [5] 和运行 Android(Go 版 )10 的诺基亚 6.2(型号 TA-1198)进行。这款 2019 年的 入门级智能手机配备 1.8 GHz 八核 Snapdragon 636 CPU、 3 GB 内存和 3500 mAh 电池 [13]。 Android设备(以下简 称设备)通过USB 3连接到运行实验框架的GNU/Linux 5 系统的计算机。 此计算机连接到 230V 墙壁电源并为设备 充电。由于设备的能耗是使用设备的硬件活动和电源配置 文件来估计的,因此在实验过程中电池不会耗尽。 这还 可以防止设备开启任何可能影响实验的节能措施或意外关 闭。 所有测量都是使用内置调试工具在设备本身上进行 的,并通过 ADB 和 systrace 实用程序传输到计算机 [14] 。 使用 ADB,在实验过程中配置设备状态并模拟输入。 这些功能由 Android Runner 框架 [5] 提供,该框架根据相 应的配置文件编排实验。这个配置

**图 2:实验设置(黄色表示 Android 实用程序,蓝色表示**

受试者,绿色表示 Android Runner 框架的组件,红色表示 我们的实验。)

![图 2](articles/a75/images/a75-002.png)

[Source page 5]

进一步指定实验中每个步骤之前和之后要运行的脚本和插 件。 在我们的实验中完全模拟所有受试者的远程资源是 不可行的。 因此,人们可以使用 Wi-Fi 通过互联网定期 访问它们。 在实验执行过程中,我们通过仅连接一台设 备来限制 Wi-Fi 网络的波动,并且始终与 Wi-Fi 路由器保 持相同的距离。 实验前,使用speedtest [15]测得连接速度 为100Mbps。

使用 Android Runner 框架的内置钩子,我们确保设备每 次运行都处于预定义的状态。实验开始时,自定义脚本会 重置设备的状态,其中包括以下步骤:(1) 解锁设备,(2) 启用“保持清醒”,(3) 停止所有正在运行的应用程序,(4 ) 启用飞行模式,但保持 Wi-Fi 启用,(5) 调暗屏幕并将媒 体播放静音。

在每次新运行之前,使用 ADB 关闭上一次运行的应用 程序。 由于某些选定的应用程序需要身份验证并采取措 施防止重复自动登录,因此我们在实验前使用测试帐户登 录,并且在运行之间不清除应用程序数据。 但是,每次 运行后,我们会自动有选择地清理浏览器会话,包括选项 卡和所有缓存数据(保留身份验证所需的 cookie 除外)。 对于本机应用程序的每次运行,我们都会清除相应的应用 程序缓存。

C. Measurement Android Runner 用于启动每个实验。 用于测量因变量的 所有参数均在两个配置文件 config_native.json 和 con-fig_web.json 中指定。这些测量结果由内置的 android、batt erystats 和帧时间插件以及我们自己的自定义网络插件收 集。

表 IV:测量工具和速率 dumpsys

并按照每个应用的 inter- action.py 文件中概述的一组说明 进行操作。 这些指令是 tap、swipe 和 write-text 命令的组 合,目的是复制表 V 中提到的使用场景。由于不可预测的 插页式广告可能会干扰交互,因此我们使用 dns.adguard.c om 作为 DNS,这样可以在不影响应用程序功能的情况下 防止显示广告。此外,每次运行之间有 30 秒的间隔,以 确保它们正确停止而不会产生任何挥之不去的影响。

D. Analysis

R studio [16] 版本 2022.2 和 R [17] 版本 4.1 用于统计测 试和分析,包括 effsize 包 [18]。 使用包 tidyverse [19] 和 qqplotr [20] 将结果可视化。

V.RESULTS

在分析实验结果之前,必须删除所有无效数据。对于相 当一部分运行,网络流量测量为 0 字节。这可能是由于在 分析器读取统计信息之前未更新统计信息所致。 由于该 指标完全独立于所有其他指标,因此我们只需在分析中丢 弃其所有无效值,从而为该指标减少每个受试者的数据点 对数量。 对于 YouTube,可以使用 24 对,对于 Twitch 可以使用 23 对。ESPN 和 Shopee 有 19 个有效对。 Spotif y、The Weather Channel 和 SoundCloud 分别只有 13、12 和 11 对。 对于其余主题(Coupang、LinkedIn、Pinterest ),无需删除无效数据。由于该指标的受试者分布不均匀 ,相应的测量结果可能会出现偏差。

所有指标的描述性统计数据如表六所示。 为了对实验数 据进行初步探索性分析,我们 Measurement Rate Plugin utility 使用可视化所有因变量的测量值

CPU load 10 Hz Android cpuinfo Memory load 10 Hz Android meminfo Energy consumption n/a Batterystats batterystats Frame time 10 Hz Frametimes gfxinfo Network traffic volume n/a Network netstats 表 V:所选平台的自动化使用场景 s

Usage scenario (looped) ESPN Open news article, scroll down, continue with next article The Weather Channel Check hourly forecast, check 10-day fore-casts, check radar LinkedIn Scroll personal feed, scroll jobs Pinterest Scroll posts, open post, go back Coupang Open category, scroll products, open product page, check comments Shopee Open category, scroll products, open product page, check comments SoundCloud Listen to promoted song Spotify Search for a playlist, listen to playlist Twitch Search for channel, watch channel YouTube Search for video, watch video 表 IV 显示了每个插件如何使用本机 Android 实用程序 收集数据。然后启动本机/Web 应用程序

图 3、图 4、图 5、图 6 和图 7 中的各个数据点的抖动叠加 箱线图和密度图。 使用这些数字和表八中相应的图例,我们已经可以对我 们收集的数据进行一些有趣的观察。

a) Energy consumption: 关于能量消耗(见图 3), 我们观察到我们受试者的原生版本具有明显较低的平均值 和明显的非正态分布,与具有较少明显峰值的网络版本相 比,有两个明显的峰值。 虽然 Twitch 的网络版本似乎始 终消耗最多的能量,但它位于原生版本分布中的较低峰值 。相比之下,社交媒体和电子商务应用程序(其位置接近 网络应用程序的平均消耗)可以在本机应用程序的能源消 耗分布的顶部找到。

b) Network traffic volume: 从网络流量来看(见图 4) ,我们观察到 Web 应用程序的平均值略低,标准差更小 。 这在直觉上是合理的,因为开发人员有动力减少

[Source page 6]

2

表 VI:表 III 中描述的分析运行的因变量的描述性统计(*排除无效运行)

Variable e n* c m f e n* c m f Mean 371.1275 39422545 24.22059 238682.8 12205412 567.4365 21956270 35.89417 1756048 13691591 Standard deviation 63.65198 42210598 8.961855 83187.25 7559592 65.85269 37688979 5.890589 139139 9434142 Minimum 261.1512 473403 4.84 82531.12 6387138 435.402 929802 22.57009 1542501 4955741 25% quantile 313.848 2368311 17.6412 174129.6 8823069 517.8576 4249584 32.51875 1661566 7368804 Median 359.9316 23588223 22.77656 226458.9 9610110 559.6747 8828234 35.9775 1697927 9386908 75% quantile 433.115 82428927 30.38618 289301.5 12335778 607.3942 23655925 38.5815 1861976 15314469 Maximum 524.8303 161970231 53.39976 444975 47830370 869.6102 349446077 53.78788 2198063 42525146

Web 应用程序的带宽要求,因为它们通常必须 表 VII:使用 α = 0.05 进行 Shapiro-Wilk 检验的结果

启动时重新下载。 出现明显的双峰, Dependent APP TYPE p-value normal 本机应用程序的分布更加分散。 社交网络的高网络流量 可以通过更高分辨率的预览和自动视频播放来解释。

c) Mean CPU load: 图 5 所示的本机应用程序的平均 CPU 负载分布范围从大约 10% 到大约 50%,看起来像是 两个高度重叠的钟形形状的混合。对于 Web 应用程序, 平均值略高于 35%,并且分布具有三个狭窄的峰值。 新 闻应用程序在低端形成一个峰值,这可能是因为一旦加载 和显示初始内容就不需要太多处理。 音频和视频流呈现 出高于平均值的另一个峰值,这很可能是由于传入媒体的 连续解码所致。

d) Mean memory load: 在图 6 中可以观察到本机应用 程序和 Web 应用程序之间平均内存负载大约 1.52 GB 的 明显差异。这与 [21] 和 [22] 的发现类似。 对于内存开销 的一个可能解释是 Web 应用程序在 Google Chrome 浏览 器应用程序之上运行。 由于浏览器的内存占用会影响测 量结果,因此 Web 应用程序的测量结果可能高于本机版 本的测量结果。对于内存负载较高的其他浏览器,这种影 响可能会更强,如 [23,图 3] 所示。

e) Median frame time: 从图 7 中的密度图来看,本机 应用程序和 Web 应用程序在这个自变量方面似乎没有太 大差异。 唯一一致的异常值是 Twitch Web 应用程序以及 SoundCloud 的本机和 Web 应用程序。 然而,仍然低于 5 0 毫秒,这不足以证明用户会注意到性能下降。

A. Testing for normality 如图 3、图 4、图 5、图 6 和图 7 中的密度图所示,复制 包中可用的 QQ 图(参见第四节)显示,对于所有因变量 ,本机和 Web 应用程序的数据不是正态分布的。 表 VII 中的 Shapiro-Wilk 测试进一步证实了这一点,该测试显示 了本机和 Web 的所有因变量的非正态分布。因此,我们 使用非参数检验进行进一步分析。

B. Hypothesis testing 原生和Web的能耗数据点的分布都不正常,因此,我们 使用

variable Energy consumption native 1.359 × 10−10 no web 3.557 × 10 −8 no

Network traffic native 1.047 × 10 −14 no web 3.373 × 10 −24 no

Mean CPU load native 3.16 × 10 −5 no web 8.012 × 10 −6 no

Mean memory usage native 3.177 × 10 −9 no web 7.228 × 10 −15 no

Median frame time native 9.159 × 10 −24 no web 1.084 × 10 −19 no

Wilcoxon 符号秩检验以确定两个群体是否不同。使用 α = 0.05,我们拒绝 (1) 中的零假设,即基于表 IX 中变量 e 的 p 值,它们是相同的,该值明显小于 α 。

**图 3:能源消耗的箱线图和密度图**

![图 3](articles/a75/images/a75-003.png)

**图 4:使用对数刻度的网络流量箱形图和密度图**

![图 4](articles/a75/images/a75-004.png)

对于与性能相关的非正态分布因变量,我们再次使用带 有 α = 0.05 的 Wilcoxon 符号秩检验。对于除 f 之外的所 有这些,表 IX 中的 p 值都小于 α ,确认了之间的差异

[Source page 7]

## ESPN 天气频道 LinkedIn Pinterest Co ng Shopee SoundCloud Spotify Twitch YouTube •

| | ≤ | | ≤ | | ≤ | |

TABLE VIII: Legend for data points in jitter plots 乌帕

**图 5:平均 CPU 负载的箱线图和密度图**

![图 5](articles/a75/images/a75-005.png)

样品。因此,我们可以拒绝(2)中的零假设,即种群没 有不同。

C. Interpretation of effect size

由于我们专门执行非参数测试,因此我们使用 Cliff 的 d elta 来将本机应用程序和 Web 应用程序之间的任何统计显 着差异量化为 d。 “可忽略”差异由 d < 0.147 表示, “小”差异由 0.147 d < 0.33 表示,“中等”差异由 0.33 d < 0.474 表示,“大”差异由 0.474 d 表示。符号表示 差异的方向,其中负值表示本机的值低于 Web 的值,正 值表示相反。这种解释是由[9]提出的。这些测试的结果也 示于表IX中。

表 IX:使用 α = 0.05 对因变量(其中 e = 能耗、n = 网络 流量、c = CPU 负载、m = 内存负载和 f = 帧时间)进 行 Wilcoxon 符号秩检验,以确定本机和 Web 之间的差异 ,并使用 Cliff 的 delta 来衡量效果大小(遵循 Romano 等 人 [9] 的解释)

Variable p-value Cliff’s delta Effect size RQ e 1.335 × 10 −42 -0.98384 large RQ1 n 5.948 × 10 −9 0.1642591 small RQ2 c 4.435 × 10 −29 -0.72272 large RQ2 m 9.31 × 1 0 −4 3 -1 large RQ 2 f 5.293 × 10 −1 n/a n/a RQ2

使用 Cliff δ 获得的值和上述解释,我们发现两者之间存 在很大差异

**图 7:中值帧时间的箱线图和密度图**

![图 7](articles/a75/images/a75-007.png)

本机和 Web 在能源消耗方面的差异。 对于网络流量 (n),图 4 中使用对数标度来更好地可视化 差异。虽然原生和 Web 的中值存在一个数量级的差异, 但两个样本的总体值范围都在 3 到 4 个数量级之间,并且 中值相当大,位于 107 的两侧,因此差异相对较小。 这 可以通过 Cliff 的 delta 得到证实,它表明存在很小的差异 。 对于 CPU 利用率 (c) 和内存利用率 (m),使用此测量 确定效果很大。后者甚至在图 6 的密度图中没有重叠。由 于 Cliff δ 的最大绝对值为 1.0,因此效果过于极端,无法 通过该指标进行有意义的量化。 由于原生和 Web 之间的 均值存在明显差异,因此我们还计算了内存利用率的 Coh en d,其结果值为 13.23714。根据[8],这也表明效应量很 大。对于帧时间 (f ),我们不计算 Cliff 增量的值,因为基 于其 p 值不存在统计上的显着差异。

所有分布的形状都相当不同,因此,如果分布有很大程度 的重叠,例如网络流量的情况,我们不能根据非参数检验 的结果对总体均值的差异做出任何假设。尽管如此,我们 发现另一个因变量的差异(远远)可以忽略不计。再次转 向上面的箱线图,我们发现四分位数范围不重叠的箱线图 的效应量很大。 这些是图3、图5和图6。这直观地确认了 为它们规定的效应大小。

六. DISCUSSION

基于 Wilcoxon 符号秩检验的 p 值以及使用上一节中的 Cliff delta 获得的相应效应大小,我们继续回答我们的研 究问题。 对于 RQ1,我们得出的结论是,本机应用程序消耗 的能量明显少于 Web 应用程序,且效应量较大。

因此,我们建议最终用户使用本机应用程序而不是 Web 应用程序来访问互联网内容,以优化电池寿命

[Source page 8]

他们的 Android 设备。 然而,由于我们没有考虑应用程 序后台活动,例如(位置)跟踪和推送通知,这些活动大 多是本机应用程序独有的,因此可能存在此规则的例外情 况。 由于本机应用程序和 Web 应用程序的能耗在统计上 存在显着差异,因此这种情况可能只发生在极端情况下。

对于 RQ2,对于大多数表示性能(网络流量、CPU 利 用率和内存利用率)的因变量,p 值明显小于 α 阈值。 Web 应用程序使用更多的 CPU 和内存,具有统计上的显 着差异和较大的效应量。因此,我们得出的结论是,本机 应用程序往往需要比相应的 Web 版本更少的硬件资源。 网络流量表现出统计上显着的差异,有利于本机应用程序 ,且影响较小。由于我们的主题的多样性,这是合理的。 至于帧时间,我们的结果不允许我们得出任何结论。

因此,在考虑性能时,我们还建议用户使用本机应用程 序而不是 Web 应用程序来访问互联网内容。对于开发人 员来说,期望仅根据预期的能耗和性能来选择本机应用程 序和 Web 应用程序可能不太现实。 但是,他们不应出于 获取用户以外的目的提供 Web 应用程序。因此,在 Web 应用程序中仅提供有限的功能,同时致力于开发本机应用 程序并鼓励用户切换到它,这可能是可以接受的。 此外 ,研究人员可以考虑这项实证研究的结果,以激发他们未 来对移动网络应用程序和 Android 浏览器运行时资源的有 效利用的研究。

七. RELATED WORK

奥利维拉等人。 [24] 使用相同的算法,在 33 个基准测 试中比较了在 Android 5 上运行的原生 Java 应用程序和基 于 Apache Cordova 框架(系统 WebView)的 JavaScript 应 用程序的能源效率。 在 26 个案例中,两个基准套件(Ro setta 代码和计算机语言基准游戏)之间,Java 实现平均消 耗的能源是 JavaScript 版本的 1.82 倍和 2.09 倍,但在 5 个 案例中,它消耗的能源和时间是 JavaScript 版本的 1.4 倍 。 他们指出,能源效率和执行时间之间似乎没有相关性 ,并指出只有 Java 可以利用多处理。 JavaScript 似乎在多 个小型计算的情况下更有利。 此外,作者通过使用不同 的调用策略重新实现计算密集型功能,混合了两个开源应 用程序。 他们的实验表明,在某些情况下,这可以带来 显着的改进(能耗减少 35.69 倍),而不会严重影响代码 库的可维护性。 然而,该策略的适用性取决于应用程序 内部的计算量。他们后来发表了一项后续研究,其中还包 括使用 Android NDK [25] 与 C++ 的比较,证明使用 Java 和 C++ 的组合方法重写的应用程序的性能提高了两个数 量级。 我们的研究结果在能源效率方面有利于本机应用 程序,

这与 Oliveira 等人获得的结果不同; 我们推测这两项研 究结果的差异在于 Oliveira 等人。重点关注computation 的 能耗,没有考虑完整的应用程序,包括用户界面。

马等人。 [26] 比较了 12 个不同提供商在 Android 4.2 和 Chrome 40 上提供的 328 种流行服务的本机版本和 Web 版 本,以调查 Web 应用程序的性能是否普遍较低。他们的 实验主要集中在能源消耗和网络方面。马等人。指出,与 通常捆绑静态资源的本机应用程序相比,Web 应用程序发 出的请求通常更大,并且通常需要获取更多资源。 即使 Web应用程序中的某些资源被缓存,它们也会很快过期并 需要重新下载。 这也可能是对我们在这项研究中获得的 结果的解释。 事实上,在 Ma 等人的研究中。 Web 应用 程序的性能往往比本地应用程序更差,但消耗的能源更少 。然而,在 31% 的实验中,Web 应用程序版本提供了更 好的性能。 Web 版本的流量通常较低,缓存对 GET 请求 的影响最大。提供者和变体之间的 TLS(握手开销和加密 )利用率以及每个功能利用率的重新获取量的差异导致了 一些显着的异常值。而 Ma 等人的研究。报告能源消耗和 详细的 Web 请求,它们不包括硬件利用率,也不对研究 主题进行分组或排名,这与我们的研究不同,我们的研究 根据它们提供的内容考虑表 I 中列出的不同类型的应用程 序。 Ma 等人使用的 Android 版本。也比我们在本研究中 使用的旧几代,并且可能无法利用最近的优化。

陈钟朱等人。 [27] 根据 Alexa 排名,研究了互联网上 1 00 个访问量最大的网站中的 21 个网站的性能得分与能耗 之间的相关性。 他们的主要目标是了解 Web 应用程序的 性能如何影响移动设备的能耗。 他们的结果表明,性能 得分较高的 Web 应用程序的能耗显着降低。 我们的主要 目标是了解同一应用程序的本机版本和 Web 版本之间的 能耗和性能差异,而作者则比较了不同 Web 应用程序的 性能和能耗。

科巴兰等人。 [21]比较了跨平台移动开发的不同框架的 能源效率。 作者将框架分为四个不同的主要类别: Web Approach, Hybrid Approach, Interpreted Approach, and Cross-Compiled Approach。他们的主要目标 是根据移动设备实验中执行的某些任务来了解哪些框架消 耗的能量更少。结果显示,Web 和Hybrid Approaches 消耗 的能量最多,Android设备消耗了3.31%和3.03%,而iOS设 备消耗了2.48%和2.5%。这与我们的研究结果是一致的。

梅特里等人。 [22] 比较应用程序和 Web 应用程序的归属

[Source page 9]

在能源消耗和硬件利用率方面,Windows 8.1、iOS 7.0.6 和 Android 4.3 平板电脑上的浏览器、社交网络以及视频 和音乐流的类别。 Metri 等人获得的结果与我们的结果一 致。表明本机应用程序在能源效率方面通常优于其 Web 应用程序,他们将其归因于较高的 CPU 利用率和较低的 内存利用率。他们还在 Windows 上观察到,使用多核可 以加快某些操作的速度,并允许它们在之后休眠更长时间 。 此外,他们观察到硬件组件的唤醒频率会对能源效率 产生负面影响。

八. THREATS TO VALIDITY

内部有效性。 主题选择可能会对有效性产生内部威胁 。 由于截至 2022 年 6 月,我们仅从超过 260 万受试者中 选择了 10 名受试者 [28],因此可能存在一些潜在的歪曲 总体人群的问题。作为缓解措施,我们考虑之前在第 III 节中讨论过的应用程序类别,并为每个类别恰好选择 2 个 应用程序。这确保了科目的多样性。

另一个威胁是浏览器和本机应用程序缓存,它属于成熟 的内部威胁,因为影响会发生在后续运行中。缓存可能会 导致结果不一致,因为浏览器或本机应用程序可能会使用 保存的数据,而不是在后续运行时下载数据。为了减轻这 种潜在威胁,我们在每次运行后清除相应主题或浏览器缓 存的本机应用程序。 因此,使应用程序的行为在运行中 保持一致。

此外,应用程序及其动态内容可能会随着时间的推移而 发生巨大变化。 这意味着重复实验可能不会得到相同的 结果,甚至实验中的结果也可能受到执行时间的影响。为 了缓解这种情况,我们提供了所有本机应用程序的确切构 建号,这些应用程序在研究过程中未更新。 这对于 Web 应用程序和 HTTP 接口来说是不可能的。在实验过程中, 我们没有观察到动态内容类型的变化或 Web 应用程序的 更新。

外部有效性。 首先,该实验仅使用一种浏览器 Google Chrome 进行。浏览器的设计和实现可能有所不同,这些 差异可能会影响本实验中测量的能耗或 CPU 以及内存利 用率等指标。然而,由于 Google Chrome 是 Android 设备 上使用最广泛的浏览器(通常是预装的),过去几年在所 有移动操作系统中占有超过 60% 的市场份额 [12],因此 A ndroid 上没有其他浏览器拥有相对重要的市场份额。因此 ,此次评选具有很强的代表性。

其次,与浏览器威胁类似,我们仅在单个设备上运行此 实验,如第四节所述。 该设备也可能是实验中的一个因 素,它可能会影响结果,因此对于结果的普遍性来说很重 要。由于实验范围有限,我们没有减轻这种威胁。 然而 ,可以合理地假设我们的结果是一个很好的指标

对于一般的当代基于 Android 的智能手机,以诺基亚 6.2 (型号 TA-1198)测试设备为代表。 截至 2022 年 9 月, 运行 Android 版本 10 的操作系统约占所有 Android 手机的 20% [29],该操作系统版本代表了 Android 设备的很大一 部分,可以被视为相关版本的未来下限。 这项研究的未 来重复可能会考虑不同配置下的不同设备。

实验期间与应用程序的模拟交互可能会对有效性产生外 部威胁。 我们的实验仅限于与每个应用程序执行基本交 互的单个静态循环。这种方法可能无法代表应用程序在真 实情况下的使用方式。由于实验范围有限以及其他实际原 因,这种威胁并未被直接缓解。不可能包含某些活动,例 如电子商务结帐和发布内容,因为提供商通过法律和技术 手段积极阻止这种情况。 这些活动需要使用“中间人” 来准确地完全模拟每个远程资源,这绝非易事。 然而, 与仅包含消费通过应用程序提供的内容并因此可以集成到 实验中的活动相比,此类活动不太常见。我们还非常小心 地通过脚本化交互覆盖每个应用程序的主要用例,以尽量 减少这种威胁的潜在影响。

构造有效性。 为了减轻对结构的潜在不充分的操作解 释,我们在实验执行之前先验地定义了我们的结构。 与 实验设计相关的所有细节(目标、研究问题、变量、数据 分析程序)都是在执行实验之前定义的。 我们使用 GQM 方法来定义我们的目标,然后指导我们得出本研究的研究 问题。 假设、因变量和自变量以及处理方法都是在实验 的计划阶段定义的。

结论有效性。 首先,由于我们所选主题的大多数本机 和 Web 应用程序都包含不可预测的插页式广告,因此这 可能会在运行实验时引入一些“不稳定”行为。 为了实 现一致的行为,我们必须使用名为 dns.adguard.com 的外 部服务来缓解此问题,该服务基于域名解析来阻止所有本 机和 Web 应用程序中的广告。 对于某些主题,这并没有 删除所有广告。例如,Pinterest 不使用单独的域来提供广 告。 然而,这被忽略了,因为 Pinterest 上显示的广告的 行为与“正常”帖子类似,因此脚本交互不需要单独处理 它们。 系统范围内的广告拦截需要用户的技术意识和专 业知识,因此可能相当罕见,但是,它的有效性有限,并 且不会以任何重要形式影响应用程序的行为或其功能。

其次,设备设置的变化(例如屏幕亮度或音频播放音量 )可能会影响因变量的测量。作为缓解措施,我们创建了 一个在实验期间执行的自定义脚本

[Source page 10]

设置阶段。该脚本负责处理设备的状态,确保所有设置都 按照第四节中详细描述的那样重置。

第三,对测量可靠性的另一个潜在威胁是用于记录指标 的工具,这是我们实验中因变量的基础。 由于可用和兼 容的分析器的限制,我们无法解决此问题。 Trepn 分析器 [30] 似乎与实验中使用的设备不兼容。因此,所有测量结 果都是使用 Android 设备的内部分析工具获得的,如表 IV 中所述。在分析从测量中获得的数据之前,将对其进行仔 细检查并删除所有无效值,如第 V 节所述。这仅影响指标 网络流量,因此,不依赖该指标来回答我们的研究问题。 相反,根据平均记忆负载拒绝原假设,这描绘了一幅足够 清晰的图景。

此外,仅调查 10 对本机和 Web 应用程序将导致样本非 常小,统计功效较低。 因此,我们执行 25 次重复,总共 产生 500 个数据点来缓解这一威胁。 重复次数是根据移 动(网络)应用程序和可用资源上基于测量的实验的文献 确定的。

由于受试者数量有限及其潜在的巨大异质性,因变量不 太可能呈正态分布。 这导致参数测试不适用。 此外,我 们的非参数检验可能不足以拒绝与总体平均值有关的原假 设。 这可能会导致 1 类错误。 解决这个问题并不简单。 我们对非正态分布的数据使用非参数检验而不是对其进行 转换。 由于效应大小要么非常小,要么非常大,我们可 以自信地对原假设做出声明。

九. CONCLUSIONS

在本文中,我们对原生 Android 应用程序及其 Web 应用 程序的能耗和性能进行了实证分析。 在我们的实验中, 我们选择了 5 个类别的 10 个互联网内容平台,每个类别 有 2 个主题。然后,我们测量其本机版本和 Web 版本的 能耗、网络流量、CPU 负载、内存负载和帧时间。 我们 的结果表明,Web 应用程序比本地应用程序消耗的能量大 约多 53%。根据我们的研究结果,我们得出的结论是,网 络应用程序比本地应用程序消耗更多的能量,并且影响范 围很大。 此外,Web 应用程序使用更多的 CPU 和内存, 具有统计上的显着差异和较大的效应量。 Web 应用程序 的 CPU 利用率比其本机版本高出大约 49%,但标准差略 低。内存利用率的差异很可能归因于 Google Chrome 浏览 器带来的开销。 我们的结果不允许我们就帧时间得出任 何结论。根据我们的发现,我们建议用户使用本机应用程 序而不是他们的应用程序

如果可能,用于访问互联网内容的 Web 对应项。尽管如 此,用户在考虑使用Web或本机应用程序时还应考虑其他 因素,例如:可用存储空间、便利性、已安装本机应用程 序的可用性等。

未来可能的工作包括通过增加每个类别的受试者数量来 扩展实验,以调查基于应用程序类别的测量中观察到的方 差程度。由于网络浏览器的使用可能会对能耗和性能产生 影响,因此在其他网络浏览器上重复该实验将会很有趣。 此外,在 iOS 设备上复制这项研究也很有趣,因为它占据 了 26.98% 的全球市场份额 [31]。 最后,通过调查源代码 、系统 API 调用、使用的编程语言(e.g., 在本机应用程序 中是 Kotlin 与 Java [32])和其他技术方面,深入研究本机 和 Web 移动应用程序之间观察到的差异,这将是很有趣 的。

致谢

该项目已根据 Marie Skodowska-Curie 赠款协议 No 871 342“uDEVOPS”获得了欧盟 Horizon 2020 研究和创新计 划的资助。

参考

[1]“全球桌面、移动和平板电脑市场份额”,https://gs.statcounter.com/pl atform-market-share/desktop-mobile-tablet/worldwide/\#monthly-200901-202 209,在线; 访问时间:2022 年 12 月。[2]“iPhone 13 规格”,https:// www.apple.com/iphone-13/specs/,在线;访问时间:2022 年 12 月。 [3] V. Le Pochat、T. Van Goethem、S. Tajalizadehkhoob、M. Korczyn ́ski 和 W. Joosen,“Tranco:一个以研究为导向的顶级网站,其排名针对操纵 进行了强化”,载于 Proceedings of the 26th Annual Network and Distributed System Security Symposium,序列号。 NDSS 2019,2019 年 2 月。[4] G. Prakash,“Google Play 商店应用程序 - 230 万个+ 应用程序的 Google Play 商店应用程序数据。” 2021。[在线]。可用:{https://www.k aggle.com/datasets/gauthamp10/google-playstore-apps} [5] I. Malavolta, E. M . Grua, C.-Y. Lam、R. de Vries、F. Tan、E. Zielinski、M. Peters 和 L. Kaa ndorp,“在 Android 设备上自动执行基于测量的实验的框架”,参见 35th IEEE/ACM International Conference on Automated Software Engineering Workshops (ASEW ’20)。 ACM,20 20。[在线]。 可用:https://github.com/S2-group/android-runner/blob/maste r/documentation/A_Mobile_2020.pdf [6]“dumpsys”,https://developer.and roid.com/studio/command-line/dumpsys,在线;访问时间:2022 年 12 月 。 [7] O. de Munk、G. L. Scoccia 和 I. Malavolta,“移动网络上基于测量 的实验的最新技术”,Information and Software Technology,卷。 149 ,p。 106944, 2022。[在线]。 可用:https://www.sciencedirect.com/scien ce/article/pii/S095058492200091X [8] J. Cohen, Statistical Power Analysis for the Behavioral Sciences。 劳特利奇,1 988 年 7 月。[在线]。 可用:https://doi.org/10.4324/ 9780203771587 [9] J. Romano、J. Kromrey、J. Coraggio 和 J. Skowronek,“序数水平数据的适 当统计:我们真的应该使用 t 检验和 Cohen’sd 来评估 NSSE 和其他调 查的群体差异吗?”见 annual meeting of the Florida Association of Institutional Research,2006 年,第 1-3 页。

[10]“本研究的复制包”,https://github.com/S2-group/mobilesoft-2023-app-vs-web-android-rep-pkg,在线。 [11]“Android 调试桥 (adb)”,https://developer.android.com/studio/comman d-line/adb,在线;访问时间:2022 年 12 月。

[Source page 11]

[12] “2009 年 1 月至 2022 年 9 月全球移动浏览器市场份额”,https://gs.s tatcounter.com/browser-market-share/mobile/worldwide/\#monthly-200901-2022 09,在线;访问时间:2022 年 12 月。 [13]“技术规格 - 诺基亚 6.2”,http s://www.nokia.com/phones/en_int/nokia-6-2/specs,在线;访问时间:2022 年 12 月。[14]“在命令行上捕获系统跟踪”,https://developer.android。 com/t opic/performance/tracing/command-line,在线; 访问时间:2022 年 12 月。[ 15]“Ookla 速度测试”,https://www.speedtest.net,在线;访问时间:2022 年 12 月。[16] Posit,RStudio: Integrated Development Environment for R ,2022 年。[在线]。可用:https://posit.co/products/open-source/rstudio [17] R 核心团队,R: A Language and Environment for Statistical Computing ,R 统计计算基金会,奥地利维也纳,2022 年。[在线]。可用:https://ww w.R-project.org/ [18] M. Torchiano, effsize: Efficient Effect Size Computation,2020,r 包版本 0.8.1。 [在线的 ]。可用:https://CRAN.R-project.org/package=effsize [19] H. Wickham、M. A verick、J. Bryan、W. Chang、L. D. McGowan、R. François、G. Grolemund 、A. Hayes、L. Henry、J. Hester、M. Kuhn、T. L. Pedersen、E. Miller、S. M. Bache、K. Müller、J. Ooms、D. Robinson、D. P. Seidel、V. Spinu、K. T akahashi、D. Vaughan、C. Wilke、K. Woo 和 H. Yutani,“欢迎来到 tidyver se”,Journal of Open Source Software,卷。 4、没有。 43,p。 1686, 20 19。 [20] A. Almeida、A. Loy 和 H. Hofmann, ggplot2 Compatible Quantile- Quantile Plots in R,2018。[在线]。网址:htt ps://doi.org/10.32614/RJ-2018-051 [21] L. Corbalan、J. Fernandez、A. Cuitiño 、L. Delia、G. Cáseres、P. Thomas 和 P. Pesado,“移动设备的开发框架: 关于能源消耗的比较研究”,参见 Proceedings of the 5th International Conference on Mobile Software Engineering and Systems,系列。 移动软件’18。 美国纽约州纽约市:计算机协会,2018 年,第 14 页。 191-201。 [在线的]。 可用:https://doi.org/10.1145/319723 1.3197242 [22] G. Metri、W. Shi 和 M. Brockmeyer,“移动平台和应用程序 的能源效率比较:定量方法”, Proceedings of the 16th International Workshop on Mobile Computing Systems and Applications,系列。 热移动’15。 美国纽约州纽约市:计算 机协会,2015 年,第 14 页。 39-44。 [在线的]。 可用:https://doi.org/10. 1145/2699343.2699358 [30]“Trepn Profiler 6.0 简介”,https://developer.qual comm.com/blog/introducing-trepn-profiler-60,在线;访问时间:2022 年 12 月。

[23] I. A. Qazi、Z. A. Qazi、T. A. Benson、G. Murtaza、E. Latif、A. Manan 和 A. Tariq,“内存压力下的移动网络浏览”, SIGCOMM Comput. Commun. Rev.,卷。 50,没有。 4,p。 2020 年 10 月 35 日至 48 日。[在线]。可用:https://doi.org/10.1145/3431832.3431837 [ 24] W. Oliveira、W. Torres、F. Castor 和 B. H. Ximenes,“原生还是网络 ?Android 开发模型能耗的初步研究”, 2016 IEEE 23rd International Conference on Software Analysis, Evolution, and Reengineering (SANER),卷。 1,2016 年,第 589 –593 页。 [25] W. Oliveira、R. Oliveira 和 F. Castor,“关于 Android 应用 程序开发方法的能源消耗的研究”,2017 IEEE/ACM 14th International Conference on Mining Software Repositories (MSR),201 7 年,第 42–52 页。 [26] Y. Ma、X. Liu、Y. Liu、Y. Liu 和 G. Huang,“ 两种时尚的故事:Android 上本机应用程序和 Web 应用程序性能的实证研 究”,IEEE Transactions on Mobile Computing,卷。 17、没有。 5,第 9 90–1003 页,2018 年。 [27] K. Chan-Jong-Chu、T. Islam、M. M. Exposito 、S. Sheombar、C. Valladares、O. Philippot、E. M. Grua 和 I. Malavolta, “调查移动网络应用程序性能得分与能耗之间的相关性”,参见 Proceedings of the Evaluation and Assessment in Software Engineering, 系列。 轻松’20。 美国纽约州纽约市:计算机协会,2020 年,第 14 页 190–199。 [在线的]。可用:https://doi.org/10.1145/3383219.3383239 [28] “2009 年 12 月至 2022 年 9 月 Google Play 商店中可用应用程序的数量” ,https://www.statista.com/statistics/266210/number-of-available-applications-in-the-google-play-store/,在线; 访问时间:2022 年 12 月。[29]“2018 年 9 月 - 2022 年 9 月全球移动 Android 版本市场份额”,https://gs.statcou nter.com/android-version-market-share/mobile/worldwide/\#monthly-201809-2 02209,在线; 访问时间:2022 年 12 月。[31]“全球移动操作系统市场 份额”,https://gs。 statcounter.com/os-market-share/mobile/worldwide,在 线; 访问时间:2022 年 12 月。[32] M. Peters、G. L. Scoccia 和 I. Malavo lta,“迁移到 kotlin 如何影响 Android 应用程序的运行时效率?” 载于 21st IEEE International Working Conference on Source Code Analysis and Manipulation (SCAM),2021 年 9 月,第 36-46 页。 [在线的]。可用:http: //www.ivanomalavolta.com/files/papers/SCAM_2021.pdf
