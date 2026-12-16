
[Source page 1]

## 搁置而不是放弃:在不修改 APK 的情况下动态地消除 Android 应用程序的 DEX 和本机方法

Zicheng Zhang Singapore Management University Singapore, Singapore zczhang.2020@phdcs.smu.edu.sg

Jiakun Liu Singapore Management University Singapore, Singapore jkliu@smu.edu.sg

Ferdian Thung Singapore Management University Singapore, Singapore ferdianthung@smu.edu.sg

Haoyu Ma Zhejiang Lab Hangzhou, China hyma@zhejianglab.com

Rui Li Singapore Management University Singapore, Singapore ruili@smu.edu.sg

Yan Naing Tun Singapore Management University Singapore, Singapore yannaingtun@smu.edu.sg

Wei Minn Singapore Management University Singapore, Singapore wei.minn.2023@phdcs.smu.edu.sg

Lwin Khin Shar Singapore Management University Singapore, Singapore lkshar@smu.edu.sg

Shahar Maoz Tel Aviv University Tel Aviv, Israel maoz@cs.tau.ac.il

Eran Toch Tel Aviv University Tel Aviv, Israel erant@tauex.tau.ac.il

David Lo Singapore Management University Singapore, Singapore davidlo@smu.edu.sg

Joshua Wong Singapore Management University Singapore, Singapore josh.onn@gmail.com

Debin Gao Singapore Management University Singapore, Singapore dbgao@smu.edu.sg

Abstract如今的 Android 开发者倾向于包含大量功能来满足 不同的用户需求,这不可避免地导致应用程序臃肿。然而, 通常情况下,这些功能中只有一小部分会被用户频繁使用, 因此臃肿的应用程序会因潜在的漏洞、扩大的攻击面和额外 的资源消耗而付出高昂的代价。特别是在发生严重安全事件 时,用户需要立即阻止存在漏洞的功能。现有的工作提出了 各种代码去膨胀方法来识别和删除可执行组件的特征。然而 ,它们通常涉及文件的静态修改(对于 Android 应用程序, 还涉及 APK 的重新打包),这缺乏用户便利性,更不用说 由于公钥验证和代码完整性检查的妥协而破坏 Android 的安 全模型。

本文介绍了 3DNDroid,一种针对 AnDroid 应用程序中 的 DEX 和 Native 方法的动态 Debloating 方法。 3DNDroid 将非特权管理应用程序与定制的 Android 操作系统结合使用 ,根据静态或动态分析预先生成的去膨胀模式,动态减少应 用程序执行期间不必要的代码加载。它拦截对 debloated 字 节码方法的调用,以防止它们的解释、编译和执行,同时在 代码加载期间对 debloated 本机方法的内存空间进行零填充 。评估表明 3DNDroid 能够在 55 个实际应用程序中消除 187 个 DEX 方法和 30 个本机方法,删除超过 10K 个返回导向 编程 (ROP) 小工具。案例研究证实了其在缓解漏洞方面的有 效性,

性能评估强调了其相对于非膨胀应用程序节省资源的优势。

## Index Terms—Android、去膨胀、动态、AOSP

## 一、简介

当今时代,移动应用程序(App)已成为我们日常 生活中不可或缺的一部分。到 2024 年 3 月,Android 以 70.78% 的市场份额主导全球移动操作系统市场[35] ,为用户提供了数百万个 Android 应用程序。随着 An droid 设备性能和存储能力的进步,应用程序变得越来 越臃肿,开发人员融入了更多功能来满足各种用户需 求。例如,Grab 应用程序 [24] 最初是为打车而设计的 ,但现已发展成为提供食品配送、支付服务、保险购 买等的“超级应用程序”。无论这种添加更多功能的 商业动机如何,研究表明,实际上,典型软件产品中 大约 80% 的功能很少被使用 [47]。然而显然,尽管有 大量未使用的代码,用户仍然必须安装整个“超级应 用程序”。

臃肿的应用程序会带来安全风险,如code not needed by users could still be exploited for code reuse attacks。事实上,研究表明 Android 应用程序的本机 库方法和编译的 DEX 方法都可以用作 ROP 小工具 [5 6]、[62]、[79]。此外,某些漏洞(以 CVE-2024-3287 6 [16] 为例)可能会持续存在

a rX

iv

## .C R

[Source page 2]

使用代码,使应用程序容易通过直接应用程序间代码 调用而被利用[59]。有时,即使需要代码但未主动使 用,用户可能仍然需要在发生严重安全事件时立即对 其进行缩减,例如众所周知的 log4j 库 [1] 的漏洞,该 漏洞允许远程代码执行并影响所有使用其日志记录功 能的应用程序。此外,即使库开发人员修复了漏洞, 应用程序开发人员也可能不会及时更新他们的应用程 序,从而导致它们容易受到攻击。之前的研究 [57]、[ 65]、[81]、[82] 显示,只有约 15% 的库由应用程序开 发人员持续更新。在这种情况下,除了应用程序开发 人员之外,最终用户如果希望继续使用该应用程序, 则需要暂时禁用该应用程序的易受攻击的功能,直到 应用补丁为止。最后,未使用的代码还会消耗额外的 系统资源,例如内存和 CPU 使用率 [52]。

现有作品。为了解决上述问题,现有的工作提出了 各种方法来消除 Android 应用程序的膨胀,以识别和 删除未使用的代码 [68]、[72]、[73]、[76]、[90]、[91] 。虽然看到这些方法依赖静态和/或动态分析来识别要 取消的功能、活动或方法并不奇怪,但我们注意到它 们也主要选择从 APK 中删除目标代码,然后重新打包 并重新打包。这种直接的消胀策略有几个缺点(如表 1 所示):

• 从安全角度来看,修改APK和重新打包的静态去 膨胀方法会损害Android内置的防篡改机制[51]、[ 75]、[95],例如公钥验证[8]和应用程序代码完整 性检查[39]。接受来自未知来源的重新打包的 AP K 还会使最终用户面临潜在的漏洞或恶意软件攻 击 [54]、[92]。

• 缺乏用户便利性。一旦某个组件从应用程序中静 态删除,如果不重建 APK 并重新安装应用程序, 就无法将其恢复。此外,这些方法无法在运行时 修改去膨胀模式(即恢复或删除组件)。

• Android 应用程序可以包含 DEX 代码和本机库( 请参阅§2)。在生成新的 APK 时,现有的方法都 无法有效地同时消减 DEX 和本机库代码。

• 虽然已经实现了 DEX 组件的细粒度去膨胀,但现 有方法通常无法在应用程序的本机代码去膨胀时 应用相同级别的粒度。例如,RedDroid [68]删除 了为与目标设备不同的平台设计的冗余本机库, 但无法在保留库的同时删除特定的本机方法。

此外,即使用户信任重新打包的 APK 的来源,重 新打包和签名过程也并非易事,这给静态反膨胀的可 行性打了一个问号。在一项试点研究中,我们尝试使 用最新版本的工具(即 apktool [7]、zipalign [44] 和 ap ksigner [6])重新打包并退出排名前 200 的 Google Pla y 应用(无需修改)。这

结果显示,其中49个无法重新打包,另外31个重新打 包的APK无法安装或启动1。这表明存在很大一部分商 业应用程序不愿意或无法与现有的静态去膨胀方法兼 容。

我们的工作。在本文中,我们介绍了 3DNDroid, 这是一个后期框架,用于对 AnDroid 应用程序的 DEX 和本机代码进行动态方法级 Debloating,而无需静态 APK 修改。关键思想是启用运行时扩展,并将实际消 除未使用代码的任务移交给 Android 应用程序框架, 从而解决现有静态反膨胀方法的上述局限性。 3DNDr oid 分两个阶段运行。在离线准备阶段,它将用户指定 的偏好集合作为输入,这些偏好涉及给定主题应用程 序不需要的功能,然后利用对应用程序 APK 的静态/ 动态组合分析来生成 debloating schema,它绝对是与 这些不需要的功能相对应的方法列表。每个方法都标 有应用程序的包名称,以防止其他应用程序中同名方 法的干扰。然后,我们进入 3DNDroid 的实际 debloati ng 阶段。在该模式的指导下,3DNDroid 的运行时扩 展可以作为操作系统组件干预主题应用程序的执行, 并防止所有类型的未使用代码加载到其内存空间中。

3DNDroid 使用专用的管理应用程序来配置不同应 用程序的 debloating 模式,并利用 ContentProvider [12] 将它们传输到相应应用程序的 ART 运行时实例。 3D NDroid 确保只有用户可以通过管理应用程序修改 debl oating 架构,而任何其他应用程序都仅限于只读访问 ,从而在管理应用程序和定制 Android 操作系统之间 建立安全的架构传输通道。通过这种方式设计,3DN Droid 不需要对主题应用程序进行静态 APK 修改,使 其具有通用性、高可用性、对最终用户透明,同时与 Android 现有的应用程序安全机制兼容 [8]、[39]。

请注意,Android 使用不同的机制运行应用程序的 DEX 和本机代码。具体来说,DEX 方法通过解释执 行、即时 (JIT) 或提前 (AOT) 编译(参见第 2 节)运 行,使得此类方法的本机可执行文件一旦生成就很难 定位和修改;另一方面,删除或更改此类方法的字节 码将违反 Android 的 DEX 文件完整性验证机制,从而 导致应用程序崩溃。为了应对这些挑战,3DNDroid的 运行时扩展拦截了ART运行时的DEX方法调用过程, 阻止解释器处理指定的DEX方法,从而避免它们的编 译和后续执行。此外,3DNDroid 会冻结 debloated 方 法的方法计数器,以防止它们触发 JIT 或 AOT 编译。

为了使 DEX 代码反膨胀用户友好,

1. The reasons which cause such observation include (but not limited to) incomplete code and/or resources, app self-checking, etc.

[Source page 3]

**表 1:3DNDroid 与现有作品的比较**

表示具有相应的功能或者能够达到要求。 #表示不具备相应的功能或无法达到 要求。

3DNDroid 采用优雅终止策略,将执行 debloated 方法 的尝试重定向到管理应用程序的 Activity,防止意外崩 溃,同时通知用户相关信息。另一方面,消除本机方 法的挑战是防止将目标方法加载到内存中,同时保持 其他方法不变。为此,3DNDroid 的运行时扩展可检测 Android 操作系统的库加载和本机方法调用过程。在 加载本机库的过程中,3DNDroid 会识别要 debloated 方法的偏移量,计算它们的内存地址,然后对这些方 法的主体进行零填充,同时引入返回片段,以便后续 调用这些 debloated 方法不会执行任何操作,只会返回 到调用站点。

为了评估 3DNDroid 的性能,我们收集了包含 55 个实际应用程序的数据集,并对其采用了随机选择的 去膨胀模式。实验表明,3DNDroid 在有意触发的调用 过程中有效地消除了架构涵盖的所有 187 个 DEX 方法 ,同时在随机应用程序执行期间成功地对 30 个本机方 法的代码进行了零填充。进一步的分析表明,3DNDro id 可以通过阻止 DEX 方法编译来减少多达 13,351 个 潜在的 ROP 小工具,并通过取消本机方法来减少 586 个 ROP 小工具。我们还进行了三个案例研究,以证明 3DNDroid 在缓解未使用的 DEX 和本机方法中的漏洞 方面的有效性。最后但并非最不重要的一点是,在通 过 3DNDroid 进行膨胀之后,与运行原始版本相比, 运行应用程序的 CPU 和内存使用量有所减少。

贡献。据我们所知,我们的工作是第一个后期方法 ,可以应对在 Android 应用程序上进行动态方法级反 膨胀的特定挑战。此外,通过特殊配置,3DNDroid 还 可以用于通过直接应用程序间代码调用来防御攻击( 参见第 5.3 节)。此外,3DNDroid 还可以采用基于 e BPF 的实现形式,以便与第三方供应商开发的商业 An droid 系统更容易、更友好地集成(参见第 5.4 节)。 总之,我们的方法有以下贡献:

• 我们为 Android 应用提出了一种新颖的动态反膨 胀方法,该方法无需静态 APK 修改即可进行动态 方法级反膨胀,确保强大的可用性和透明度,同 时与现有的 Android 安全性兼容

模型。

• 我们在应用程序框架级别制定了分而治之的策略 ,以有效地消除 Android 应用程序的 DEX 和本机 方法,同时又不影响其稳健性。

• 我们的提案减少了 13,000 多个潜在的 ROP 小工 具,并减少了实际应用程序未使用代码中的已知 漏洞,同时还减少了系统资源消耗。

纸张结构。本文的其余部分结构如下:第 2 部分介 绍了有关 Android 操作系统的方法调用机制的背景。 第 3 节详细介绍了 3DNDroid 设计,第 4 节对其进行 评估。第 5 节涵盖了道德问题、局限性以及我们方法 的替代实施方式。第 6 节简要比较了我们的工作与相 关研究,我们在第 7 节中得出结论。

## 2. 背景

Android应用程序的代码由DEX代码和本机库代码 组成。 DEX 代码充当 Java 生成的中间代码,需要额 外编译才能执行 Android 操作系统。相比之下,本机 库代码是 C 生成的并且可以直接执行。 Android 操作 系统利用 Android 运行时 (ART) 来管理两种代码类型 中的方法调用,建立执行环境和系统交互。 Android 操作系统为每个应用程序维护一个独立的 ART 实例, 该实例在应用程序启动期间启动。 ART 为应用程序中 的每个方法维护一个 ArtMethod 实例,包括 (1) 指定 方法可执行代码地址的入口点和 (2) 记录调用频率的 计数器。 DEX 和本机库代码采用不同的方法调用机制 :

DEX 方法调用。从Android 7.0开始,ART对DEX 方法采用混合编译机制。最初,DEX 方法的入口直接 指向解释器,并且它们的代码在运行时由该解释器编 译和执行。如果一个方法被频繁调用,它会被即时(J IT)编译器编译为本机代码并存储在内存缓存中[29] ,入口点更新为缓存地址。然而,如果一个 DEX 方法 在前几次运行期间被频繁调用,它将被即时(JIT)编 译器编译为本机代码,存储在内存缓存中[29],并且 该方法的入口点被更新为缓存地址。同时,ART 生成 经常调用的方法的配置文件。这些方法

[Source page 4]

当设备空闲和充电时,将被提前(AOT)编译器编译 为本机代码,编译后的代码存储在 odex 文件中 [11]。 应用程序的后续运行会将编译后的代码加载到内存中 ,将方法的入口点更新为加载的内存地址,以便直接 执行,而无需使用解释器。

本机库方法调用。 Android 允许应用程序合并本机 库(即 so 库),并使用 JNI 从 Java 端调用本机方法 。与 DEX 方法相比,本机方法由可执行指令组成,不 需要解释器。每个本机库方法的初始入口点都是空指 针。首次调用本机方法时,ART 通过搜索加载的本机 库来定位其内存地址,并相应地更新入口点。如果本 机库尚未加载,Android操作系统会在已安装的应用程 序中搜索库文件并将其加载到内存中[33]。应用程序 可以使用 API System.loadLibrary() 从 APK 加载特定的 so 库,然后可以调用库中的本机方法。当加载so库时 ,系统读取库的节头,分配内存空间,并将文件节映 射到相应的内存段。然后,ART 在加载的库中定位目 标本机方法的内存地址并更新其入口点。后续对该本 地方法的调用将直接从更新后的内存地址执行。

## 3.方法设计

在本节中,我们首先陈述一个激励场景,然后是 3 DNDroid 设计中考虑的安全模型和假设。然后,我们 概述了所提出的方法并详细描述了实现。

## 3.1.激励场景和安全模型

激励场景。考虑以下场景:最终用户或组织意识到 广泛安装的应用程序的某些(很少使用)功能由于某 些未修补的漏洞而构成严重的安全威胁,因此寻求暂 时阻止这些功能以减少暴露的攻击面。例如,最终用 户可能不需要日志记录功能,但易受攻击的 log4j 库影 响了许多应用程序 [1],并且开发人员可能不会在短期 内修补这些应用程序。同时,最终用户或组织还希望 保持重新激活被阻止的功能的灵活性(如果其中任何 一个功能成为必需且已修补)。整个过程就像把原料 放在冰箱里而不是扔掉。由于上述限制,现有的静态 消胀解决方案在这种情况下没有什么价值。

安全模型。 3DNDroid 旨在帮助最终用户防御试图 利用未使用代码中的漏洞和 ROP 小工具的非特权对手 ,并使用户能够在严重安全事件期间消除易受攻击的 功能,而所有这些都无需修改 APK 文件。基于这个目 标,我们考虑一种安全模型,其中非特权应用程序的 内存空间

容易受到外部攻击(因此可以使用应用程序膨胀的保 护),而 Android 的应用程序框架和操作系统内核都 被假定为完整且可信。此外,3DNDroid 的设计重点是 在存在 debloating 方案的情况下应用程序组件的运行 时处理。另一方面,基于最终用户的偏好生成这样的 模式可以通过许多现有方法来实现。具体来说,用户 可以使用静态分析[72]、[76]、[90]、[91]和/或动态分 析[73]、[78]、[89]来识别待膨胀代码。对于本机库, 现有的作品(例如 Jucify [83] 和 JN-SAF [93])可以帮 助识别未使用的本机方法。可以用来指导此类分析的 偏好包括(但不限于)使用[73]、权限[91]或活动[72] 等。无论如何,我们强调,作为支持3DNDroid运行的 早期准备工作,代码分析不是我们工作的贡献,因此 被认为超出了本文的范围。

## 3.2.概述

3DNDroid 的整体工作流程如图 1 所示,通常涉及 非特权管理应用程序和 Android 操作系统内置的运行 时扩展模块之间的合作。具体来说,给定主题应用程 序的 debloating 模式(可以通过专用服务器、云数据 库等实用方式提供),3DNDroid 的管理应用程序与位 于 ART 运行时内的运行时扩展模块进行通信,并在启 动时更新特定应用程序的 debloating 配置(参见 ▲) 。然后在运行时,3DNDroid 根据分而治之的策略来实 际删除主题应用程序中未使用的组件:对于 DEX 方法 ,它利用 Android 的混合编译机制,并修改 ART 例程 以拦截方法调用并防止它们被解释器和 JIT/AOT 编译 器编译(参见 ⊚ 和 §3.4);而对于本机库方法,它会 定位要取消膨胀的方法的内存地址,并对相应的内存 空间进行零填充,以在加载本机库期间删除代码(请 参阅⊡和§3.5)。最后,为了保持正确性,每当调用 d ebloated 方法(无论是 DEX 还是本机)时,3DNDroid 都会提供优雅的终止处理(请参阅 ⋆)。这涉及重定 向意外的控制流,第 3.4 节和第 3.5 节对此进行了详细 解释。

## 3.3.管理应用程序设计

如第 2 节中所述,Android 操作系统为每个应用程 序维护一个 ART 实例,该实例管理应用程序执行的 D EX 方法调用。因此,必须使用特定应用程序的去膨 胀模式来配置其相应的 ART 实例才能生效。因此,这 需要一个过程间通信通道,以方便将管理应用程序获 得的不同反膨胀模式传输到操作系统维护的正确的AR T实例,这需要能够方便、高效地动态修改反膨胀模 式,并防止恶意应用程序

[Source page 5]

**图 1:3DNDroid 的整体工作流程。**

![图 1](articles/a77/images/a77-001.png)

通过改变自身或其他应用程序的架构来避免膨胀过程 。 为了建立这个模式传输通道,我们在管理应用程序 中创建一个数据库来存储获得的膨胀模式,并设置一 个 ContentProvider [12] 将存储的条目传输到其他应用 程序的 ART 实例。我们选择ContentProvider而不是文 件系统来进行模式传输有两个原因:(1)ContentProv ider为其他应用程序提供统一的接口,以便轻松访问管 理应用程序提供的数据; (2)由于Android 13及更高 版本开始采用更细粒度的权限来管理应用程序的存储[ 25],任意授予存储访问权限将引入额外的安全问题[4 9],[58]。 ContentProvider 允许我们定义只读权限, 允许其他应用程序访问管理应用程序提供的架构,但 限制它们进行修改(请参见清单 2 中的示例)。在 An droid 中,应用程序的 ART 实例与应用程序本身共享 相同的权限。因此,必须向每个第三方应用程序授予 上述权限,以便该应用程序的 ART 可以对我们的 Con tentProvider 具有只读访问权限,以读取 debloating sch ema。理解这种必要性后,我们检测了 Android 操作系 统的框架,并将 ContentProvider 的权限设置为默认系 统权限 [28],允许在安装过程中自动将其授予每个应 用程序(无需静态 APK 修改)。由于授予的权限是只 读的,并且数据库内容仅由我们的管理应用程序管理 ,因此对用户的安全和隐私不存在潜在风险。

为了应对上述管理应用程序设计,我们修改了 AR T 运行时的例程,使其在启动应用程序时调用我们的 ContentProvider 来读取膨胀模式。这种 ART 定制还可 以方便地更改特定应用程序的去膨胀模式:通过简单 地更新管理应用程序的数据库,应用程序将在重新启 动时根据新模式进行去膨胀;鉴于应用程序的APK没 有被静态修改并且保持完整

在整个过程中,如果新模式撤回了某个方法的 debloati ng 声明,则该方法将在应用程序重新启动时立即生效 。这种去膨胀代码恢复适用于 DEX 和本机代码。

## 3.4.反膨胀 DEX 代码方法

为了消除 DEX 方法的膨胀,3DNDroid 不会从应 用程序中删除 DEX 代码,但会阻止其编译为本机代码 。该策略有效地降低了与此类方法的已编译本机代码 相关的执行和代码重用风险(例如 ROP 攻击)。基于 §2中介绍的DEX方法调用机制,为了安全地防止DEX 方法的编译,应该解决两个问题:

• 阻止所涉及的 DEX 方法传递给解释器;和

• 确保所涉及的方法既不经过 JIT 编译,也不经过 AOT 编译。 如第 2 节中所述,最初,DEX 方法的入口点指向 解释器。基于此,我们在开始解释之前对 ART 进行检 测,以检查方法是否属于去膨胀模式。在这里,我们 利用哈希集来存储去膨胀模式以提高运行性能。被检 测的ART可以获取当前正在运行的应用程序的包名称 。在检查每个方法时,检测的 ART 会验证相应的包名 称是否与当前正在运行的应用程序匹配,以确保将 de bloating 应用于正确的应用程序。当看到“危险信号” 时,检测到的 ART 会拦截方法调用,并通过返回 null 绕过解释器,就像方法主体为空一样,从而阻止进一 步的编译过程并将控制流返回给方法调用者。同时, 给定一个如此不完善的方法,3DNDroid 会重置其 Art Method 实例中的调用计数器(请参阅第 2 节),以避 免触发 JIT/AOT 编译,否则会将其本机可执行代码片 段写入

[Source page 6]

应用程序的 odex 文件。请注意,尽管未生成本机代码 ,但 debloated 方法的入口点保持不变,这意味着同一 方法的后续调用仍将定向到解释器并接受 debloated 检 查。这允许通过从模式中删除去膨胀的方法来恢复它 ,从而让它通过去膨胀检查。在反膨胀过程中,3DN Droid 会过滤掉所有标准 Java 或 Google API,确保所 有反膨胀方法都来自目标应用程序自己的代码。通过 上述过程,3DNDroid 有效地简化了 DEX 方法,而无 需静态重写 DEX 文件。

优雅的终止。虽然 debloated 方法很少使用,但为 了确保用户意外触发这些方法时的用户友好体验,我 们在 3DNDroid 中集成了优雅终止功能,以便一旦调 用 debloated 方法,管理应用程序将收到通知并向用户 呈现信息(例如,通过弹出 AlertDialog 告诉用户由于 debloated 导致某个方法未执行)。具体来说,对于 D EX 方法,一旦根据模式拦截了方法调用,检测后的 A RT 就会启动管理应用程序的通知 Activity,然后将 de bloated 方法传递给解释器并让后者返回 null。请注意 ,此功能是可选的,即 3DNDroid 可以在没有此优雅 终止的情况下执行 debloating 过程。

恢复。要恢复 debloated DEX 方法,用户只需将它 们从 debloating schema 中删除并重新启动应用程序即 可。定制的 ART 将在应用启动时读取新的 schema, 因此某些 DEX 方法的调用将不再被拦截。

## 3.5.揭开本机库方法

除了 DEX 代码之外,应用程序开发人员还广泛使 用本机库来执行低级操作(例如,访问硬件或执行 I/ O 操作)[80] 或执行 CPU 密集型任务(例如,图像处 理和视频编码)[50]、[64]、[87]。如第 2 节中所述, 与 DEX 方法不同,执行本机库方法不需要解释或编译 。因此,仅仅拦截本机库方法的调用是不够的,因为 本机方法代码已经加载到内存中,并且可以被用作小 工具来促进代码重用攻击。此外,在第一次调用本机 方法时,ART 会定位其内存地址(请参阅§2)。但是 ,阻止 ART 获取本机方法的地址会导致应用程序崩溃 ,因为本机方法的入口点最初是空指针。此外,当An droid操作系统加载本机库时,每个部分的起始偏移量 必须与内存页面大小对齐。因此,当同一内存页内存 在多个本机方法时,不可能从库中单独加载每个本机 方法。最后但并非最不重要的一点是,我们还需要避 免修改内核或更改库加载的系统调用;否则,可能会 带来额外的安全风险[63]。

为了解决上述问题并实现本机方法 debloating,而 不必将其修改一直带到 Linux 内核,3DNDroid 策略性 地

在本机库中找到要分配的方法,并通过零填充从内存 中即时删除其代码体。具体来说,在加载包含 debloati ng 模式声明的方法的本机库时,3DNDroid 从库文件 中捕获目标方法的起始和结束偏移量。这是通过解析 so 库的头文件,读取并存储两个名为 dynsym 和 dynstr 的附加头文件来实现的,它们记录了库中所有函数的 偏移量。与 DEX 代码的 debloating 过程类似,3DNDr oid 会验证本机方法的包名称,以确保其与当前运行的 应用程序匹配。按照§2中描述的本机库加载过程,在 系统分配本机库的内存空间后,3DNDroid通过将两个 偏移量添加到分配的内存地址来计算方法的内存空间 。然后,在系统将库文件映射到内存后,3DNDroid 会 定位目标方法的内存空间并将其清零,以从加载的内 容中删除其代码。

由于本机方法反膨胀是在库加载过程中进行的,并 且每个库仅加载一次,因此当应用程序加载本机库时 ,3DNDroid 会检查是否有任何方法属于反膨胀模式, 并从库中反膨胀所有声明的本机方法。

此外,当调用已扩展的本机方法时,3DNDroid 会 插入一条返回指令,将控制流重定向回调用站点。图 2 演示了此过程的示例。由于每个本机方法本质上都 包含返回指令,因此本机方法的最小大小为八个字节 。这保证了插入的返回指令保留在已去膨胀的本机方 法的代码空间内,避免对其他代码段产生任何影响。 完成这些流程后,当调用已精简的本机方法时,ART 仍然可以获取其内存地址并相应地更新其入口点,尽 管其代码已被删除和替换。该方法的后续调用将被定 向到返回指令,而不会导致意外崩溃,从而保持了精 简应用程序的稳健性。

优雅的终止。同样,本机方法的精简也包含在 3D NDroid 的优雅终止处理中。除了这一次,当在 JNI 例 程期间定位已扩展的本机方法的入口点时,检测的 A RT 会启动管理应用程序的通知活动。此外,优雅终止 是独立于插入零填充空间中的返回指令而进行的,即 ,在处理此类去膨胀调用时,替换被调用者代码体的 返回片段在后台自行作用,将控制流重定向回调用者 ,而通知活动由 ART 启动以在前台显示基本信息。

恢复。与 DEX 代码去膨胀一样,用户可以从模式 中删除去膨胀的方法并重新启动应用程序以恢复本机 库方法。应用新架构后,应用程序将正常加载相应的 库,而无需对这些方法进行零填充。

[Source page 7]

target native method zero-filed method inserted return instruction

**图 2:对已精简的本机方法进行零填充并插入返回指 令的示例。**

![图 2](articles/a77/images/a77-002.png)

## 4. 评价

在本节中,我们旨在通过回答以下研究问题来全面 评估 3DNDroid:

RQ1:3DNDroid 能否有效地消除 Android 应用中 的 DEX 和本机方法? RQ2:3DNDroid 膨胀后可 以减少多少潜在的代码重用小工具? RQ3:3DND roid 可以帮助减少应用程序中的漏洞吗? RQ4:使 用 3DNDroid 和不使用 3DNDroid 的 debloating 运 行应用程序的资源消耗有何差异?

## 4.1.实验设置和数据收集

为了回答这些 RQ,我们在具有 8GB RAM 和 256G B 存储空间的 Pixel 7 Pro 上实现了带有 AOSP 13 的 3 DNDroid 原型。所有实验都是在该设备上进行的,我 们将其连接到我们的工作站以收集相应的实验结果, 例如日志和转储文件。为了评估 3DNDroid 在 RQ4 中 的性能,我们将没有 3DNDroid 的原始 AOSP 13 图像 刷新到同一设备,以便在第 4.5 节中进行比较。

架构集合。为了解决 RQ1、2 和 4,我们测试了从 Google Play 收集的 55 个实际应用程序。这些应用程 序是从 AndroidRank [32] 列出的每个类别中排名前 40 的应用程序中随机选择的。由于 3DNDroid 需要一个 反膨胀模式作为输入(即要反膨胀的方法列表),我 们利用最先进的静态反膨胀工具 AutoDebloater [72] 来 为每个应用程序生成模式。在应用收集过程中,所有 未能生成调用图的应用都被排除在外,因为我们无法 获取这些应用对应的架构。

在 55 个应用程序中,有 50 个用于评估 3DNDroid 在 DEX 方法去膨胀方面的有效性(参见第 4.2.1 节) ,其中包括 45 个非商业应用程序和 5 个商业应用程序 。对于非商业应用程序,我们从每个应用程序中随机 选择一个 Activity,并利用 AutoDebloater 对应用程序 的调用图进行前向和后向切片,并获取相关方法作为 debloating schema。在生成架构时,我们避免选择 Mai nActivity 和 SplashActivity 等活动,因为这些活动充当 应用程序入口点,取消它们会阻止应用程序启动。如 果 AutoDebloater 无法为一个应用程序生成架构,我们 会选择另一个应用程序并重复该过程,直到收集到 45 个应用程序,每个应用程序都有一个非空架构。每个 应用程序的膨胀模式

涵盖的方法数量不等,从 1 到 168 种,平均有 24 种方 法。 其他五个应用程序是商业应用程序,包括 Adobe R eader [3]、Airasia [4]、Discord [18]、Homeworkout [26 ] 和 Duolingo [20]。由于防篡改机制,这些商业应用程 序无法被第三方静态修改[51]、[75]、[95],因此只能 使用 3DNDroid 进行扩展。

为了评估 3DNDroid 在消除本机方法方面的有效性 ,我们还从每个类别的前 40 个应用程序中收集了包含 本机库的应用程序,并从中随机选择了 6 个应用程序 (参见第 4.2.2 节)。值得注意的是,其中一个应用程 序 (kha.prog.mikrotik) 也包含在用于 DEX 方法去膨胀 评估的 50 个应用程序中。该应用程序演示了 3DNDroi d 同时消除本机方法和 DEX 方法的能力。与收集 DE X 方法模式不同,AutoDebloater 并不是为生成本机代 码模式而设计的。因此,我们采用了 Jucify [83],这 是一种最先进的工具,可以结合 DEX 代码和 Android 应用程序的本机代码生成调用图,来为这六个应用程 序创建调用图。随后,对于每个应用程序,我们从生 成的调用图中随机选择五个本机方法作为 debloating 模式。

## 4.2.消胀方法的有效性

4.2.1.反膨胀 DEX 方法。由于 3DNDroid 是一种动态 反膨胀工具,无需修改 APK 文件即可运行,因此以前 的作品 [68]、[90] 中常用的指标(例如减少的 APK 大 小和删除的代码行)不适用于 3DNDroid 的评估。为 了评估 3DNDroid 在反膨胀 DEX 方法方面的有效性, 我们运行应用程序并动态监控反膨胀模式中列出的方 法的调用和反膨胀。具体来说,我们使用官方 Androi d 自动测试工具 Monkey [42] 来自动运行应用程序,并 将其 debloating 模式作为输入。对于第 4.1 节中收集的 45 个非商业应用程序中的每一个,Monkey 随机生成 3,600 个事件(例如,触摸、滑动或 Activity 启动), 每两个事件之间有 1 秒的延迟。 20% 的事件涉及启动 Activity,确保 Monkey 涵盖测试应用程序中的各种 Ac tivity。每个应用程序自动执行大约需要一小时。为了 验证 3DNDroid 在架构中消除调用方法的能力,我们 修改 AOSP 以在 logcat 27中记录所有调用的方法和消除的方法。

如第 2 节中所述,频繁调用的方法将记录到配置文 件中,随后编译为本机代码并存储在 odex 文件中。然 而,AOSP 开发者文档 [11] 并没有明确指定要记录在 配置文件中的方法的最小调用次数。为了解决这个问 题,我们运行了两个应用程序一个小时,没有任何 3D NDroid 去膨胀的方法,并检查了调用的方法以及编译 的 odex 文件。结果显示,运行一个小时后,调用方法 的编译后的本机代码出现在应用程序的 odex 文件中。 基于此观察,为了进一步验证 debloated 方法是否未记 录在配置文件中,在使用 Monkey 运行每个应用程序 一小时后,我们触发基于配置文件的方法

[Source page 8]

**图 3:每个应用程序的各种统计信息的计数,包括 debloated schema 中的方法数量、schema 覆盖的调用方法数量**

、3DNDroid debloated 的方法以及相应的 odex 文件中不存在本机代码的方法。

![图 3](articles/a77/images/a77-003.png)

AOT 编译(相关命令如清单 1 所示)并验证编译后的 odex 文件中不存在 debloated 方法的本机代码。

实验结果。由于 Monkey 会生成随机事件来运行应 用程序,因此它不能保证在运行时调用所有 debloated 方法。然而,获取触发每个 debloated 方法的操作跟踪 并非易事。因此,我们主要考虑自动运行时调用的方 法。

Non-commercial apps. 图 3 显示了 45 个非商业应 用程序的不同统计数据的计数,这些统计数据根据每 个应用程序架构内调用的方法数量进行排序。具体来 说,对于每个应用程序,我们分析了架构中的方法( 蓝色条),并通过检查 logcat 评估了测试期间架构中 包含的调用方法(橙色条)。我们还分析了 logcat 以 获取 3DNDroid(绿色条)去膨胀的方法。最后,我们 检查了每个应用程序的 odex 文件,以确认每个 debloat ed 方法都没有本机代码,这意味着这些方法未编译( 红色条)。

由于 Monkey 仅探索每个应用程序模式中的一部分 方法的限制,因此在膨胀模式和调用的方法之间存在 显着的差距。因此,我们采用对数缩放来显示方法计 数,这有助于减轻感知的数量差距,同时保留相对大 小关系。总共,45 个应用程序的膨胀模式包含 1,077 个方法,而仅调用了 162 个方法。五个应用程序在架 构中没有调用的方法,因此在 logcat 中没有显示膨胀 记录。对于其余 40 个应用程序,橙色和绿色条的长度 相同,表明 3DNDroid 成功消除了架构中所有调用的 方法。此外,每个应用程序的蓝色和红色条具有匹配 的长度,这表明膨胀模式中的任何方法都没有被编译 为本机代码。

Commercial apps. 对于§4.1中收集的五个商业应用 程序,它们的体积较大且需要登录,这使得Monkey很 难探索这些应用程序

自动应用程序。为了克服这个限制,我们手动登录并 运行每个应用程序 20 分钟而不进行膨胀,并记录所有 调用的方法。之后,我们为每个应用程序随机选择了 五个调用的方法作为膨胀模式。我们重新安装了每个 应用程序,应用了 debloating 模式,并手动重新运行 应用程序以检查这些方法是否已 debloating。结果表明 ,模式中的所有 25 个 DEX 方法均已成功去膨胀,调 用被 3DNDroid 拦截并重定向到正常终止(如第 3.4 节 中所述)。 上述结果表明,3DNDroid 有效地消除了现实应用 程序中的 DEX 方法,拦截对消除方法的所有调用并防 止它们被编译为本机代码。

4.2.2.消除本机方法。与 DEX 代码去膨胀评估类似, 我们使用 3DNDroid 上的 Monkey 及其相应的架构作 为输入,测试了包含本机库的六个应用程序。在应用 程序运行期间,我们修改后的 AOSP 记录了所有加载 的本机库并在 logcat 中调用了本机方法。与 DEX 代码 不同,本机代码无需编译,直接加载到内存中,简化 了对本机方法代码是否存在的验证。当调用 debloated Native 方法时,我们定制的 Android 操作系统在加载 相应的库后会打印出分配的方法地址的内存内容。此 日志记录过程验证已去膨胀的本机方法的代码是否用 零填充,如第 3.5 节中所述。

如第 3.5 节中所述,当 Android 操作系统加载本机 库时,该库中的 debloating 模式声明的所有方法都会 由 3DNDroid 进行 debloated。为了启动六个应用程序 的库加载过程,我们利用 Monkey 在 3DNDroid 上自 动运行应用程序,并包含 2,000 个随机生成的事件。 对于每个应用程序,我们输入 §4.1 中收集的五个本机 库方法作为 debloating 模式。在运行应用程序时,我 们记录了每个应用程序的 logcat 结果并检查了 debloat ed 方法。

实验结果。对于六个测试的应用程序中的每一个, 所有五个本机方法都已成功消除膨胀,在-

[Source page 9]

**图 4:在本机代码中编译的各种大小的 DEX 方法中发**

现的 ROP 小工具的数量。两条虚线交点的左下部分包 含 90% 的方法。

![图 4](articles/a77/images/a77-004.png)

表明 3DNDroid 成功找到了这些本机方法的内存地址 ,并将其在内存中相应的本机代码进行了零填充。然 而,一个应用程序 (com.nikon.snapbridge.cmru) 在测试 过程中遇到了崩溃,这是由于对应用程序正常操作至 关重要的本机方法的膨胀造成的。由于我们的本机方 法的膨胀模式是随机选择的,因此可以通过获得排除 这些关键方法的更准确的模式来缓解这个问题。尽管 该应用程序遇到了崩溃,但 logcat 结果表明其去膨胀 模式中包含的所有五种方法均已成功去膨胀。此外,3 DNDroid 成功地反膨胀了应用程序 kha.prog.mikrotik 的本机方法,该方法也用于评估 3DNDroid 对 DEX 代 码的反膨胀能力。这一结果证明了 3DNDroid 同时消 除 DEX 和本机方法的能力。

RQ1 的答案:3DNDroid 有效地消除了 55 个实际应 用程序中随机选择的 187 个 DEX 方法和 30 个本机 方法。此外,它可以在同一个应用程序中同时对 D EX 和本机方法进行去膨胀。

## 4.3.减少 ROP 小工具的评估

本文的主要目标之一是减少 Android 应用程序中代 码重用攻击的攻击面,特别关注减轻面向返回编程 (R OP) 攻击。在 ROP 攻击中,攻击者操纵调用堆栈来劫 持程序控制流,然后执行精心选择的已存在于内存中 的机器指令序列(称为“gadget”)。每个小工具都 由 ARM 指令组成,这些指令将特定值加载或存储到 寄存器中或跳转到特定地址来执行。例如,ARM 指令 ldr x30, [sp, #0x18] 将堆栈指针指示的内存位置加上 0x 18 加载数据到 x30 寄存器中。继工作[79]、[88]强调R OP gadget的数量和种类是ROP攻击可行性的直接衡量 标准之后,我们的评估集中在这些指标上。通过 deblo ating DEX 和本机方法,相应的编译代码(ARM 指令 )被从

内存,从而减少可用的 ROP 小工具。为了全面评估 3 DNDroid 在减少 ROP gadget 方面的有效性,我们对 D EX 和原生代码进行了单独的评估。

在已编译的 DEX 方法中搜索 ROP 小工具。对于45 个非商业应用程序,由于只有ARM指令可以用作ROP 小工具,因此我们使用dex2oat [10]将这些应用程序的 所有DEX代码编译为本机代码(即ARM指令)。此过 程为每个目标应用程序生成一个 odex 文件,该文件存 储其所有 DEX 代码和相应的已编译本机代码 [11]。之 后,我们利用 oatdump [37] 解析 odex 文件并提取存储 在 odex 文件中的每个方法的文件偏移量。为了评估 3 DNDroid 去膨胀 DEX 方法后 ROP 小工具的减少情况 ,我们利用第 4.2.1 节中获得的 45 个应用程序(总共 162 个)的去膨胀方法作为目标,并在 odex 文件中找 到它们相应的偏移量。

通过上述准备,我们从编译的 odex 文件中收集了 debloated 方法的 ROP 小工具。我们使用了一种名为 ROPgadgets [40] 的常用工具,它采用伽利略算法 [85] 来搜索 ROP gadget,并输出在输入二进制文件中找到 的所有唯一 ROP gadget。在 odex 文件中搜索小工具时 ,我们指定了一个搜索范围,其中包含每个方法的本 机代码起始和结束偏移量。此规范使 ROPgadgets 能够 仅在每个方法的本机代码中搜索 ROP 小工具。

编译的 DEX 方法的实验结果。总的来说,我们在 162 个方法中识别出了 13,351 个 ROP 小工具,每个方 法平均有 82.4 个小工具。图 4 说明了在不同大小的已 编译 DEX 方法中发现的小工具数量的分布(通过 AR M 指令的数量来衡量)。我们观察到,90% 的方法由 少于 1,504 条指令组成,但可能包含多达 192 个独特 的 ROP 小工具。这凸显了去膨胀 DEX 方法的重要性 ,因为即使是一个小方法也可以包含大量 ROP 小工具 。

为了更好地了解这些 ROP 小工具的严重性,我们 分析了不同长度的小工具的数量,并根据每个小工具 的第一条 ARM 指令对它们进行分类。首先,不同长 度的gadget的分布如图5a所示。我们观察到,超过一 半收集的 ROP gadget(即 7,062 个)包含至少 7 个 AR M 指令。这些小工具由顺序 ARM 指令组成,可以帮 助攻击者制作复杂的攻击负载 [56]、[62]、[79]。

其次,根据 ARM 开发人员的文档 [19] 和之前的研 究 [56]、[79],我们根据 ROP 小工具的第一个 ARM 指令将它们分为四个不同的类别。不同长度的小工具 的分布如图 5a 所示。具体来说,这四类包括算术指令 (对寄存器中的数据执行各种操作)、分支指令(改 变程序的执行流程)、条件和逻辑指令(比较寄存器 中的值并根据比较结果执行条件指令)以及加载和存 储指令(将数据从内存加载到寄存器或将数据从寄存 器存储回内存)。在结果中,我们观察到主要类别

[Source page 10]

**图 5:编译后在 debloated DEX 方法中发现的 ROP 小工具的统计信息。**

![图 5](articles/a77/images/a77-005.png)

的小工具以加载和存储指令开始,占所有小工具的 41 % 以上。这些小工具为攻击者提供了在寄存器和内存 之间加载和存储数据的多种选项。总而言之,3DNDro id 对 DEX 方法的去膨胀显着减少了各种潜在的 ROP 小工具。

在本机方法中搜索 ROP 小工具。应用程序的本机 库方法存储在 so 库中,这是一个 ELF 格式文件 [74] 。由于这些本机方法由 ARM 指令组成,因此我们可 以直接使用 ROPgadgets 在目标本机库中搜索 ROP 小 工具。与我们在第 3.5 节中进行本机方法去膨胀的方 式类似,我们从 so 库的 ELF 标头中获取了每个去膨 胀的本机方法的文件偏移量及其大小。在第 4.2.2 节中 测试的六个应用程序中,使用 ROPgadgets 分析了五个 经过扩展的本机方法。通过指定每个 debloated 方法的 起始和结束偏移量(即起始偏移量加上大小), ROPgadgets 输出 so 文件中所有相应的 ROP 小工具。

本机方法的实验结果。 30 个已精简的本机方法的 平均大小约为 265.6 条 ARM 指令。通过这些方法,我 们总共收集了 586 个 ROP gadget,平均每个方法有 19 .5 个 gadget。与编译的 DEX 方法中发现的小工具类似 ,这些小工具中有一半以上 (298) 包含至少 6 个 ARM 指令。主要类别的小工具 (238) 也以加载和存储指令 开始,约占所有小工具的 40.6%。这些发现表明,在 对 Android 应用程序中的 DEX 和本机方法进行膨胀后 ,3DNDroid 能够显着减少潜在的 ROP 小工具。

RQ2 的答案:3DNDroid 通过消除 DEX 和本机方法 ,减少了编译的 DEX 方法中的 13,351 个潜在 ROP 小工具和本机代码中的 586 个小工具。这种大幅减 少显着减少了 ROP 攻击的攻击面。

## 4.4.漏洞缓解

如第 §1 中所述,3DNDroid 的另一个主要目标是减 少 Android 应用程序中的漏洞。在现实场景中,如果 用户不需要这些功能或者发现特定的应用程序组件遇 到严重的安全事件,并且用户可以使用 3DNDroid 暂 时消除这些易受攻击的方法

等待开发人员发布补丁来修复该漏洞。通过消除特定 的易受攻击的方法,他们可以继续使用该应用程序的 其他功能并缓解漏洞。

为了评估 3DNDroid 在实现这一目标方面的功效, 我们使用公共 CVE 数据库中的已知 CVE 进行了案例 研究 [17]。我们利用 PHunter [94] 和 LibRAR- IAN [50] 的数据集选择了 3 个 DEX 代码漏洞和 1 个本机库漏洞 ,这些数据集分别提供了与 DEX 代码和本机库相关的 CVE 和受影响的应用程序的信息。对于每个 CVE,我 们通过手动检查 CVE 描述并生成 debloating 模式来识 别相应的易受攻击的方法。随后,我们将该架构应用 于 3DNDroid,以消除受每个 CVE 影响的应用程序中 的这些易受攻击的方法。之后,在应用程序启动时, 我们利用 ART 通过 Java 反射直接调用目标应用程序 的每个方法,并检查这些方法是否被 3DNDroid 膨胀 。

案例1:CVE-2019-20444 14。在 4. 1.44 之前的 Netty 库 [23] 版本中,HttpObjectDecoder 类的 splitHeader() 方法不会检查 HTTP 标头是否缺少 冒号,并且不正确的标头可能会被解释为具有错误语 法或无效折叠的单独标头。该漏洞允许攻击者进行 H TTP 走私攻击[67]。应用程序 com.btcontract.wallet( 版本 2.4.27)包含此易受攻击版本的 netty 库以及易受 攻击的方法 splitHeader()。如果用户不需要应用程序的 任何 HTTP 相关功能(例如,浏览网站等),他们可 以使用 3DNDroid 从应用程序 com.btcontract.wallet 中 取消此方法;因此,攻击者无法利用该方法发起HTTP 走私攻击。

案例2:CVE-2020-26939 15。此 C VE 与 Bouncy Castle 库 [22] 1.61 之前版本中的 OAEP 解码器相关。发送在 OAEP 解码器中解密为较短有效 负载的无效密文可能会触发早期异常,从而可能暴露 RSA 私钥详细信息。此漏洞与 OAEPEncoding 类中名 为decodeBlock() 的方法具体相关。使用 3DNDroid 从 受影响的应用程序 com.xabber.android(版本 2.6.6.644 )中删除此方法后,该方法变为 inexe-

[Source page 11]

可切割,防止潜在的私钥暴露。 案例 3:CVE-2024-32876 16。组 织。 schabi.newpipe 是一个用于流式传输 YouTube 视 频的第三方客户端应用程序 [36]。它支持导出和导入 用户配置文件的备份。然而,在0.13.4到0.26.1版本中 ,由于没有对导入的文件进行验证,因此存在一个漏 洞,如果导入了恶意备份文件,则允许执行任意代码 。该漏洞与 BackupRestoreSettingsFragment 类的 impor tDatabase() 方法有关。由于加载备份文件不是该应用 程序的主要功能,因此用户可以利用 3DNDroid 暂时 取消此方法,直到应用程序开发人员发布补丁为止, 而不会影响 YouTube 视频流。

案例 4:CVE-2014-0191 13。该 CVE 与 2.9.2 版本之前的本机库 libxml2.so [31] 中的本 机方法 xmlParserHandlePEReference 相关。该漏洞涉 及加载外部参数实体,无论实体替换或验证设置如何 。这种疏忽使远程攻击者能够通过精心设计的 XML 文档发起拒绝服务 (DOS) 攻击(资源消耗)。应用程 序 com.amazon.kindle(版本 8.29.0.100)容易受到此 漏洞的攻击。使用 3DNDroid 在本机库中消除此本机 方法后,攻击者无法通过精心设计的 XML 文档执行 该方法,从而防止过度消耗系统资源而导致 DOS 攻击 。

RQ3 的答案:四个案例研究表明,3DNDroid 可以 通过消除易受攻击的方法来有效缓解 Android 应用 程序中的漏洞。用户可以利用 3DNDroid 来阻止不 需要的易受攻击的方法,直到补丁发布为止。

## 4.5.绩效评估

跟随唐等人。 [90]的工作中,我们估计了 3DNDroi d 引入的资源开销。具体来说,我们在运行应用程序 时将 3DNDroid 与原始 AOSP 系统的资源消耗进行了 比较。为此,我们利用 Monkey 自动运行第 4.1 节中 收集的 45 个非商业应用程序。在使用 Monkey 运行应 用程序时,我们每分钟使用 adb shell 命令记录它们的 事件跟踪以及 CPU 和内存使用情况。然而,测量资源 使用情况可能会遇到各种意外情况,例如不稳定的网 络。因此,我们需要删除异常数据点。为了实现这一 目标,我们遵循了先前的研究[53]、[69]、[84],并使 用箱线图来删除异常数据点。具体来说,在箱线图中 ,箱体的顶部和底部分别代表数据组的第三(Q3)和 第一(Q1)四分位数,四分位距(IQR)定义为Q3 −Q1。最大值和最小值在箱线图中定义为 Q3+1.5 ×IQR 和 Q1−1.5×IQR。这些最大值和最小值之外 的数据点被视为异常值并从分析中删除。通过比较 3D NDroid 与原始 AOSP 上的应用程序的运行时性能,我 们发现了 3DNDroid 的 debloating 过程在资源使用方面 的差异。

实验结果。图 6 显示了去膨胀应用程序和原始应用 程序消耗的资源(即 CPU 和内存)的比率,其中红色 条代表中值。对于 DEX 代码膨胀,3DNDroid 的 CPU 使用率中位数降低率为 14.2%,内存使用率中位数降 低率为 0.3%。这种减少归因于 3DNDroid 拦截了 debl oated 方法的调用,防止其代码被编译和执行。关于本 机代码膨胀,我们观察到 3DNDroid 的 CPU 使用率中 位数降低率为 28.8%,内存使用率中位数降低率为 0.7 %。 CPU 使用率降低主要是由于 debloated 库方法被 零填充,因此不会被执行。由于我们的零填充过程不 会直接减少内存使用量,因此内存使用量减少主要是 因为 debloated 方法调用的方法没有加载到内存中。

我们还观察到,在某些情况下,使用 3DNDroid 进 行去膨胀的应用程序比不进行去膨胀时消耗的资源略 多。原因之一是 3DNDroid 会检查调用的方法是否属 于 debloating schema,这会在 ART 中引入额外的处理 ,导致比在原始 Android 操作系统上运行应用程序的 资源消耗略高。然而,总的来说,与运行不膨胀的应 用程序相比,3DNDroid 减少了 CPU 消耗和内存使用 。

RQ4 的答案:在 3DNDroid 和原始 AOSP 上运行应 用程序的比较结果表明,使用 3DNDroid 去膨胀应 用程序可以减少 CPU 和内存资源的消耗。

## 5. 讨论

## 5.1.防止潜在的道德问题

3DNDroid 是在未 root 的设备上实现的,所有功能 无需 root 设备即可运行。除了简单的返回指令(第 3. 5 节中描述)之外,3DNDroid 不会将恶意内容注入到 应用程序的代码中。在§4中进行实验时,所有的去膨 胀过程都是在本地应用程序上进行的,没有向应用程 序的服务器发送任何有意的数据或与其他应用程序用 户交互。为了减轻反膨胀过程中的道德问题,我们在 生成反膨胀模式时过滤掉了与安全相关的方法,例如 名称包含加密、密码等关键字的方法。我们还排除了 标准 Java 和 Google API 中的所有方法。因此,3DND roid 不会影响应用程序的安全相关功能。此外,我们 没有修改Android系统的默认SELinux策略[61],所有实 现都遵循默认的SELinux策略以避免引入额外的漏洞。 此外,由于 ContentProvider 的只读权限不是敏感权限 ,因此在安装过程中会向每个应用程序授予该权限。 不过,此权限可以更改为运行时权限,这需要用户同 意才能在应用程序启动时授予。

[Source page 12]

**图 6:去膨胀应用程序与原始应用程序之间的资源(即 CPU 和内存)使用率差异。红色条代表中值。**

![图 6](articles/a77/images/a77-006.png)

## 5.2.局限性

对有效性的威胁。 3DNDroid 利用 Android 的 Cont entProvider 来共享 debloating schema,这可以防止对 手修改 schema 以防止任何应用程序被 debloating。然 而,我们假设输入去膨胀模式来自可信来源。一种可 能的解决方案是为常用应用程序生成模式数据库,并 获得 Android 操作系统和应用程序开发人员的授权。 此外,应用程序可能会尝试通过查询管理应用程序的 ContentProvider 来检测 3DNDroid,并可能通过强制停 止其应用程序来避免膨胀。

尽管 3DNDroid 可以通过从去膨胀模式中删除去膨 胀的 DEX 方法来恢复它,但去膨胀新方法可能会很复 杂。假设有一个方法 m 最初并未包含在膨胀模式中。 应用程序运行一段时间后,m可能已被JIT/AOT编译, 后续对m的调用将定向到编译后的本机代码,不依赖 于解释器。在这种情况下,3DNDroid 无法通过简单地 将其添加到架构并应用新架构来消除此方法 m 的膨胀 。为了消除这个新包含的方法,用户可以重新安装应 用程序或清除应用程序的数据,以在应用更新的消除 模式之前消除生成的本机代码。

由于 3DNDroid 利用与静态反膨胀工具相同的反膨 胀模式,因此静态和动态反膨胀方法都可能遇到相同 的问题,例如缺少反膨胀方法的预期返回值,可能导 致应用程序崩溃。然而,考虑到模式中的方法很少被 使用,这种情况不会经常发生,那些意外的触发将被 重定向到我们的优雅终止(参见§3.4和§3.5)。为了彻 底解决这些问题,有必要提高 debloating schema 的准 确性,但这超出了 3DNDroid 的范围。在本文中,我 们假设 3DNDroid 有一个正确生成的 debloating 模式作 为输入。

本机代码膨胀的潜在风险。在§3.5中,在内存中对 本机代码进行零填充的过程中,我们暂时将内存段设 置为可写和可执行,并在完成本机方法代码的零填充 后立即取消可写权限。尽管我们尽了最大努力,但潜 在攻击者在内存中写入和执行的时间窗口仍然很小。 为了减轻这种风险,一种可能的解决方案是将库代码 映射到一个项目中

可写但不可执行的临时内存空间。之后,我们对每个 目标方法的内存空间进行补零,然后将修改后的内存 内容复制回原来的内存空间,即可执行。在本文中, 我们当前的实现用于演示消除本机方法的概念,我们 计划在未来对其进行完善。

## 5.3.通过直接应用间代码调用防御代码重用攻击

直接应用间代码调用(DICI)是一种基于Java反射 和Android框架提供的特定API方法的机制,允许一个 应用程序调用另一个应用程序的方法。当应用程序 A 调用应用程序 B 的方法时,代码在应用程序 A 的进程 中运行。先前的研究表明,攻击者可以利用 DICI 访问 私人数据并隐藏恶意行为 [59],例如检索 IMEI 号码 或通过调用受害者应用程序的方法发送 SMS 消息。林 等人。引入了一种缓存侧通道攻击,该攻击通过使用 DICI 机制来监视受害者进程中执行的特定于应用程序 的方法来推断用户行为 [71]。 3DNDroid 适用于防御 这些 DICI 攻击。但是,与针对未使用代码的其他代码 重用攻击不同,受害者代码仍可能被受害者应用程序 使用。因此,防御此类攻击需要防止受害者代码被其 他应用程序执行,而受害者应用程序仍然可以运行它 。在这种情况下,3DNDroid 可以配置为特殊的 whitelist 模式,即给定方法列表和受害者应用程序的 包名称,只有受害者应用程序可以运行代码,而所有 其他应用程序对这些方法的所有执行都将被阻止。传 统的静态去膨胀方法[68]、[72]、[73]、[76]、[90]、[9 1]无法实现这一点,因为它们删除了未使用的代码, 因此受害者应用程序本身无法运行该代码。

## 5.4.可能的替代实施

正如第 3 节中介绍的,3DNDroid 是通过定制 AOS P 来实现的,这需要最终用户在其设备上刷新定制的 Android 操作系统。虽然公司或组织统一管理安装了 定制Android操作系统的设备是可行的,但这对于通常 使用不同手机供应商提供的操作系统的个人用户来说 是一个挑战,例如小米的MIUI [34]和三星的One UI [3 8]。

[Source page 13]

这个问题可以通过与手机供应商合作将 3DNDroid 的 功能集成到他们定制的 Android 操作系统中来解决。

由于我们目前没有与操作系统供应商合作,因此我 们探索一种可能的动态 debloating 替代实现,以方便 个人用户使用。我们考虑利用Linux扩展伯克利数据包 过滤器(eBPF)[21],这是一种流行的技术,可以安 全有效地扩展内核功能,而无需更改内核源代码。之 前的工作已将这种 eBPF 技术应用于 Android 系统中, 用于各种目的,例如恶意软件检测(例如 BPFroid [46] )和本机代码分析(例如 NCScope [96])。 Sifter [66] 通过使用 eBPF 监视系统调用来缓解 Android 中安全关 键内核模块中的漏洞。 eBPF 在最新的 Android 设备上 默认启用,但是,现有的工作还没有利用 eBPF 来动 态展开 Android 应用程序。

基于 eBPF 的实现基于自定义的 eBPF 程序,该程 序允许在 Linux 内核内的特权上下文中执行程序。这 些eBPF程序在系统启动时加载,可以动态地将探针插 入到程序中并挂钩函数来执行相应的操作。它可以通 过使用内核探针(kprobe)[30]来挂钩内核指令,或者 通过用户空间探针(uprobe)[43]来挂钩用户空间程序 。此外,eBPF 程序在加载到内存之前会经过内核验证 器的验证,确保程序不会导致系统崩溃或访问无效内 存地址等。可以将 eBPF 程序附加到 uprobes 或 kprobe s 上,并收集有用的内核统计信息、监视和调试。与 修改源代码不同,动态插入探针需要定位相应程序的 具体内存地址和函数偏移量。例如,AOSP的ART模块 被编译为libart.so库,我们需要定位加载的libart.so的 地址以及我们想要监控的函数的偏移量。基于 eBPF 实现的具体想法在附录 A 中详细阐述。

相反,他们只需将 eBPF 程序和相应的 debloating s chema 推送到设备上并重新启动即可激活 eBPF 程序 。然后,膨胀过程就会生效。该 eBPF 解决方案的主 要限制是,用户可能无法在运行时方便地更改 debloati ng 模式,因为 eBPF 程序仅在引导期间加载。我们在 初始阶段就采用了这种替代实施方式,而没有进行广 泛的实验,这种方法将被视为这项工作的未来扩展。

## 6. 相关作品

Android 应用程序中的代码重用攻击。尽管 ROP 攻 击最初是在计算机操作系统上引入的[86],但事实证 明 Android 操作系统也容易受到此类攻击。现有关于 Android 应用程序代码重用攻击的研究主要集中在防 御本机代码重用[79],特别是 Android 应用程序的本机 库和系统库中的代码。此外,高等人。分析了Android 应用程序之间的直接应用程序间代码调用[59],该调 用可以利用来自另一个应用程序的代码来执行恶意攻 击

应用程序。孙等人。 [88]提出了 Blender,它可以自行 随机化应用程序的地址空间布局,以减轻 Android 系 统上绕过 ASLR 保护的风险,使攻击者难以识别和收 集用于利用的小工具。与之前依赖内存地址随机化的 方法不同,我们的方法采用不同的途径来减轻 Androi d 系统中的代码重用攻击,防止 DEX 方法编译并在将 本机库加载到内存时删除本机方法代码。

取消 Android 应用程序。谷歌已经认识到 Android 应用程序精简的重要性,并从开发者的角度提供了解 决方案。例如,谷歌提供了一个静态分析工具,即R8 ,来检测并删除应用程序中未使用的DEX代码和资源[ 41]。此外,Google 允许开发人员使用 App Bundle 格 式,以便仅下载特定设备或功能所需的代码和资源 [2] 。在学术界,研究人员开发了一系列方法来消除 Andr oid 应用程序的膨胀。江等人。基于静态分析去除And roid应用程序的死代码[68]。皮尔贡等人。通过删除测 试期间未执行的代码来精简应用程序[76]。唐等人。 在活动、权限和模块化的粒度上精简应用程序 [90]。 刘等人。开发了一个名为 MiniMon 的基于监视器的框 架,它根据用户的使用情况来缩减应用程序 [73]。童 等人。构建了部分调用图来加速基于权限的应用程序 膨胀[91]。 TaintART [89] 和 NDroid [78] 被提出来动 态跟踪流经 JNI 的敏感信息。与之前的工作不同,我 们的方法在以下方面有所不同:(1)我们执行运行时 应用程序去膨胀,而不是静态修改APK文件,(2)我 们能够在Android应用程序中对本机库方法进行去膨胀 ,而不仅限于DEX代码。

二进制程序的反膨胀。研究人员提出了一系列基于 静态二进制分析来识别要膨胀的代码的方法。例如, 阿加达科斯等人。通过利用调试符号来识别函数边界 、构建库函数调用图以及检测可能被间接调用作为目 标的地址获取函数,删除了未使用的代码[45]。兰兹 伯勒等人。在玩具程序中使用遗传算法来禁用二进制 文件中的功能[70]。钱等人。使用启发式方法识别不 必要的基本块并将其从二进制文件中删除[77]。 Ghaff arinia 和 Hamlen 使用基于训练的类似方法来限制控制 流传输到代码的未经授权的部分 [60]。 DamGate [55] 用门重写二进制文件,以防止执行未使用的功能,这 与我们的论文最相关。正如之前的研究 [48]、[78]、[8 7] 所强调的那样,本机库代码也容易受到恶意行为和 漏洞的影响。 Jucify [83] 统一了 DEX 和本机代码以支 持 Android 应用程序的全面静态分析,可用于识别要 进行膨胀的本机代码。 JN-SAF [93]是一个跨语言静态 分析框架,用于检测Android应用程序中的敏感数据泄 漏,它结合了DEX和本机代码。与他们的方法不同, 我们不修改原生库文件。相反,我们在库加载过程中 选择性地加载本机方法。

[Source page 14]

## 七、结论

在本文中,我们提出了 3DNDroid,这是一个用于 进行动态方法级反膨胀的后期框架,使用户能够在运 行时有选择地反膨胀 Android 应用程序方法。现有的 反膨胀方法侧重于识别要反膨胀的代码,但通过修改 APK 来对应用程序进行反膨胀,3DNDroid 提供了动 态反膨胀过程,可以保留 APK 的完整性。在用户定义 的反膨胀模式的指导下,3DNDroid 拦截目标方法的调 用和执行,并阻止目标代码加载到内存中,涵盖 DEX 和本机方法。我们的评估证明了 3DNDroid 在实际应 用程序中对 DEX 和本机方法进行去膨胀方面的有效性 ,与运行不进行去膨胀的应用程序相比,展示了资源 消耗的减少。此外,通过消除 DEX 和本机方法,3DN Droid 显着减少了潜在的面向返回编程 (ROP) 小工具 ,并减轻了未使用代码中的漏洞,从而缩小了攻击面 。除了修改 AOSP 之外,我们还探索了一种潜在的基 于 eBPF 的 3DNDroid 实现,以便与第三方供应商开发 的商业 Android 操作系统更容易、更友好地集成。未 来,3DNDroid可以应用于更多场景,例如阻止Androi d应用程序中潜在的恶意代码。

## 参考

[1] CVE-2021-44832:Apache log4j2 容易受到远程代码执行 (rce) 攻 击。 https://cve.mitre.org/cgi-bin/cvename.cgi?名称=CVE-2021-4483 2,2021。[2] 关于 Android 应用程序包。 https://developer.android.co m/guide/app-bundle,2024 年访问。[3] Adobe acrobat reader:编辑 p df。 https://play.google.com/store/apps/details?id=com.adobe.reader,2 024 年访问。[4] 亚洲航空:航班和酒店。 https://play.google.com/sto re/apps/details?id=com.airasia.mobile,2024 年访问。 [5] Android 运 行时 (ART) 和 dalvik。 https://source.android.com/docs/core/runtime, 2024 年访问。[6] Apksigner。 https://developer.android.com/tools/apks igner,2024 年访问。[7] Apktool。 https://apktool.org/,2024 年访问 。 [8] 应用程序签名。 https://source.android.com/docs/security/feature s/apksigning,2024 年访问。[9] 仿生。 https://android.googlesource.c om/platform/bionic/,2024 年访问。 [10] dex2oat 的编译选项。 https: //source.android.com/docs/core/runtime/configure#compilation options ,2024 年访问。 [11] 配置 art。 https://source.android.com/docs/core/r untime/configure,2024 年访问。 [12] 内容提供程序基础知识。 http s://developer.android.com/guide/topics/providers/content-provider-basics ,2024 年访问。[13] Cve-2014-0191。 https://www.cve.org/CVEReco rd?id= CVE-2014-0191,于 2024 年访问。[14] Cve-2019-20444。 htt ps://www.cve.org/CVERecord?id= CVE-2019-20444,于 2024 年访问 。[15] Cve-2020-26939。 https://www.cve.org/CVERecord?id= CVE-2 020-26939,于 2024 年访问。[16] Cve-2024-32876。 https://nvd.nist. gov/vuln/detail/CVE-2024-32876,2024 年访问。

[17] CVE 计划。 https://www.cve.org/,2024 年访问。

[18] Discord:交谈、聊天和闲逛。 https://play.google.com/store/apps/ details?id=com.discord,于 2024 年访问。 [19] 面向 ARM 开发人员 的文档。 https://developer.arm.com/documentation/,2024 年访问。[2 0] Duolingo:语言课程。 https://play.google.com/store/apps/details?id =com.duolingo,2024 年访问。[21] ebpf 文档。 https://ebpf.io/what-is -ebpf/,2024 年访问。 [22] Github:bcgit/bc-java。 https://github.com /bcgit/bc-java/commit/930f8b274c4f1f3a46e68b5441f1e7fadb57e8c1,2 024 年访问。 [23] Github:netty/netty。 https://github.com/netty/netty/ commit/a7c18d44b46e02dadfe3da225a06e5091f5f328e,2024 年访问 。 [24] Grab - 出租车和食品配送。 https://play.google.com/store/apps/ details?id=com.grabtaxi.passenger&hl=en US&pli=1,2024 年访问。[2 5] 精细媒体权限。 https://developer.android.com/about/versions/13/be havior-changes-13#capsular-media-permissions,2024 年访问。[26] 家 庭锻炼 - 无设备。 https://play.google.com/store/apps/details?id=home workout.homeworkouts.noequipment,2024 年访问。[27] https://devel oper.android.com/studio/debug/logcat。 https://developer.android.com/st udio/debug/logcat,2024年访问。 [28]实现contentprovider的权限。 h ttps://开发者. android.com/guide/topics/providers/content-provider-creat ing# Implement-permissions,于 2024 年访问。 [29] 实现艺术即时 (ji t) 编译器。 https://source.android。 com/docs/core/runtime/jit-compiler ,2024 年访问。[30] 内核探针 (Kprobes)。 https://www.kernel.org/do c/Documentation/kprobes.txt,2024 年访问。[31] libxml2。 https://gitl ab.gnome.org/GNOME/libxml2/-/commit/ 9cd1c3cfbd32655d60572c0a4 13e017260c854df,2024 年访问。 [32] Android 最受欢迎的 Google P lay 应用程序列表。 https://www.androidrank.org/android-most-popular -google-play-apps,2024 年访问。 [33] 原生 Android 应用的主要组 件。 https://developer.android。 com/ndk/guides/concepts#main Compo nents,2024 年访问。[34] Miui 14。https://www.mi.com/global/miui ,2024 年访问。[35] 全球移动操作系统市场份额。 https://gs. statcou nter.com/os-market-share/mobile/worldwide,2024 年访问。[36] Newp ipe。 https://newpipe.net/,2024 年访问。[37] Oatdump。 https://andr oid.googlesource.com/platform/art/+/kitkat-dev/oatdump/oatdump.cc,2 024 年访问。[38] 一个 ui。 https://samsung.com/us/apps/one-ui,2024 年访问。 [39] 玩诚信和签名服务。 https://developer.android.com/goo gle/play/integrity,2024 年访问。[40] Ropgadget github。 https://githu b.com/JonathanSalwan/ROPgadget,2024 年访问。[41] 缩小、混淆和 优化您的应用 - Android Studio。 https://developer.android.com/build/s hrink-code,2024 年访问。[42] Ui/应用程序练习器猴子。 https://dev eloper.android.com/studio/test/other-testing-tools/monkey,2024 年访 问。 [43] Uprobe-tracer:基于 Uprobe 的事件跟踪文档。 https://ww w.kernel.org/doc/Documentation/trace/uprobetracer.txt,2024 年访问。 [44] Zipalign。 https://developer.android.com/tools/zipalign,2024 年 访问。[45] Ioannis Agadakos、Di Jin、David Williams-King、Vasilei os P. Kemerlis 和 Georgios Portokalidis。 Nibbler:消除二进制共享库 。 Proceedings of the 35th Annual Computer Security Applications Conference,第 70-83 页,美国波多黎各圣胡 安,2019 年 12 月。ACM。

[Source page 15]

[46] Y·阿格曼和 D·亨德勒。 Bpfroid:强大的实时 Android 恶意软件 检测框架。 arxiv 2021。arXiv preprint arXiv:2105.14344。 [47] 阿迪 尔·艾贾兹和卡罗尔·张。软件开发的 80% 规则。 https://www.split.io/ blog/the-80-rule-of-software-development/,2020 年 2 月。 [48] Shahid Alam、Zhengyang Qu、Ryan Riley、Yan Chen 和 Vaibhav Rastogi。 Droidnative:自动化和优化 Android 本机代码恶意软件变体的检测 。 computers & security, 65:230–246, 2017。 [49] Mamdouh Alenezi 和 Iman Almomani。滥用 Android 权限:安全视角。在 2017 IEEE Jordan Conference on Applied Electrical Engineering and Computing Technologies (AEECT),第 1-6 页。 IEEE,2017。

[50] Sumaya Almanee、Arda  ̈Unal、Mathias Payer 和 Joshua Garcia。 图书馆里太安静了:Android 应用程序本机代码安全更新的实证研 究。在 2021 IEEE/ACM 43rd International Conference on Software Engineering (ICSE),第 1347-1359 页。 IEE E,2021。

[51] 斯特凡诺·贝尔拉托和马里亚诺·切卡托。关于在 Android 应用程 序中采用反调试和防篡改保护的大规模研究。 52:102463。

[52] Suparna Bhattacharya、Kanchi Gopinath 和 Mangala Gowri Nanda 。将关注点输入与程序分析相结合以进行膨胀检测。 ACM SIGPLAN Notices,48(10):745–764,2013 年 11 月。

[53] 南希·J·卡特、尼尔·C·施韦特曼和特里·L·基泽。比较两种用于检 测单变量异常值的箱线图方法,并根据样本大小和不对称性进行调 整。 Statistical Methodology,6(6):604–621,2009。

[54]陈晓,李超然,王德瑞,文胜,张军,苏里亚·尼泊尔,向阳, 任奎。 Android HIV:重新打包恶意软件以逃避机器学习检测的研 究。 IEEE Transactions on Information Forensics and Security,15:9 87-1001,2019。

[55]陈玉蓉,田兰,Guru Venkataramani。 DamGate:程序二进制文 件中的动态自适应多功能门控。 Proceedings of the 2017 Workshop on Forming an Ecosystem Around Software Transformation - FEAST ’17,第 23-29 页,美国德 克萨斯州达拉斯,2017 年。ACM Press。 [56] 程跃强,周宗伟,苗 宇,丁旭华,邓罗伯特。 Ropecker:一种通用且实用的防御 rop 攻 击的方法。 2014. [57] 埃里克·德尔、斯文·布吉尔、萨沙·法尔、亚塞 明·阿卡尔和迈克尔·巴克斯。让我更新:Android 上第三方库可更新 性的实证研究。 Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security,第 2187-2200 页,美国德克萨斯州达拉斯,2017 年 10 月。ACM。 [58 ] 艾德丽安·费尔特、伊丽莎白·哈、塞尔吉·埃格曼、阿里尔·哈尼、 埃里卡·钦和大卫·瓦格纳。 Android 权限:用户注意力、理解力和行 为。见Proc. ACM SOUPS,2012。[59] 高军,李丽,孔萍帆,Tega wend ́e F Bissyand ́e,和 Jacques Klein。借用敌人的箭:通过直接应 用间代码调用在 Android 中重用代码的情况。见 Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering,第 939-951 页,2020 年。 [60] Masoud Ghaffa rinia 和 Kevin W. Hamlen。二进制控制流修剪。 Proceedings of the 2019 ACM SIGSAC Conference on Computer and Communications Security,第 1009-1022 页,英 国伦敦,2019 年 11 月。ACM。

[61] 罗伯特·戈夫。 V3spa:用于 selinux 和 seandroid 安全策略的可 视化分析、探索和比较工具。在 2016 IEEE Symposium on Visualization for Cyber Security (VizSec),第 1–8 页。I EEE,2016 年。

[62] Steve Hanna、Ling Huang、Edward Wu、Saung Li、Charles Che n 和 Dawn Song。 Juxtapp:一个可扩展的系统,用于检测 Android 应用程序之间的代码重用。在 Detection of Intrusions and Malware, and Vulnerability Assessment: 9th International Confer-ence, DIMVA 2012, Heraklion, Crete, Greece, July 26-27, 2012, Revised Selected Papers 9,第 62-81 页。施普林格,2013。

[63] 黑夏丽,杜晓江,林珊。 Android 操作系统内核中存在两个漏 洞。在 2013 IEEE International Conference on Communications (ICC),第 6123-6127 页。 IEEE,2013。[64] Yu-Ya ng Hong、Yu-Ping Wang 和 Jie Yin。 NativeProtector:通过隔离和 拦截第三方本机库来保护 Android 应用程序。在 ICT Systems Security and Privacy Protection,第 471 卷,第 337-3 51 页。施普林格国际出版社。 [65] 黄杰,纳塔尼尔·博尔赫斯,斯 文·布吉尔,迈克尔·巴克斯。 Up-To-Crash:评估 Android 上的第三 方库可更新性。 2019 IEEE European Symposium on Security and Privacy (EuroS&P),第 15-30 页,瑞典斯德哥尔摩,2019 年 6 月。IEEE。 [ 66] Hsin-Wei Hung,Yingtong Liu,Ardalan Amiri Sani。 Sifter:通 过减少攻击面来保护 Android 中的安全关键内核模块。 Proceedings of the 28th Annual International Conference on Mobile Computing And Networking,第 623-635 页,20 22 年。

[67] Bahruz Jabiyev、Steven Sprecher、Kaan Onarlioglu 和 Engin Kird a。 T-reqs:使用差异模糊测试的 Http 请求走私。 Proceedings of the 2021 ACM SIGSAC Conference on Computer and Communications Security,第 1805–1820 页,2021 年。

[68] 蒋宇飞,包勤坤,王帅,刘晓,吴丁浩。 RedDroid:基于静态 分析的Android应用程序冗余定制。 2018 IEEE 29th International Sympo-sium on Software Reliability Engineering (ISSRE),第 189-199 页,田 纳西州孟菲斯,2018 年 10 月。IEEE。

[69]蒋宇飞,吴丁浩,刘鹏。 JRed:基于静态分析的程序定制和臃 肿软件缓解。 2016 IEEE 40th Annual Computer Software and Applications Conference (COMPSAC),第 12-21 页,美国佐治亚州亚特兰大,20 16 年 6 月。IEEE。

[70]贾森·兰兹伯勒、斯蒂芬·哈丁和桑尼·福盖特。从软件中删除厨房 水槽。 Proceedings of the Companion Publication of the 2015 Annual Conference on Genetic and Evolutionary Computation,第 833–838 页,西班牙马德里,201 5 年 7 月。ACM。

[71] 林彦,黄之锋,李翔,马浩宇,高德斌。用镜子窥视:通过非 特权缓存侧通道破坏 Android 应用程序沙箱的完整性。在 33rd USENIX Security Symposium (USENIX Security 24),第 2119-21 35 页,2024 年。

[72] 刘家琨,胡星,Ferdian Thung,Shahar Maoz,Eran Toch,Debi n Gau,David Lo。 Autodebloater:自动化 Android 应用程序 debloat er。在 2023 38th IEEE/ACM International Conference on Automated Software Engineering (ASE),第 2090-2093 页。 IEEE 计 算机协会,2023 年。

[73] 刘家琨,张子成,胡星,Ferdian Thung,Shahar Maoz,Debin Gau,Eran Toch,赵志鹏,David Lo。 Minimon:通过基于智能监 控的 debloating 最小化 Android 应用程序。 Proceedings of the IEEE/ACM 46th Interna-tional Conference on Software Engineering,2024 年第 1-13 页。

[74] 鲁宏九. Elf:从程序员的角度来看,1995年。

[75] Alessio Merlo、Antonio Ruggia、Luigi Sciolla 和 Luca Verderame 。 Armand:通过基于本机检测的多模式防篡改来防重新包装。 Pervasive and Mobile Com- puting,76:101443,2021。

[76] 亚历山大·皮尔贡。不要相信我,测试一下我:第 3 方 Android 应用程序的 100% 代码覆盖率。 2020 27th Asia-Pacific Software Engineering Conference (APSEC),第 375-384 页,新加坡,新加坡 ,2020 年 12 月。IEEE。

[77]钱晨雄,胡洪,Mansour Alharthi,Pak Ho Chung,Taesoo Kim ,Wenke Lee。 {RAZOR}:部署后软件膨胀的框架。第 1733–1750 页,2019 年。

[78] 钱晨雄,罗霞浦,邵玉如,陈子升。在 Android 应用程序中跟 踪通过 jni 的信息流。在 Proceedings of the 44th Annual IEEE/IFIP International Confer-ence on Dependable Systems and Networks,第 180-191 页。 IEEE,2 014。

[79] Akshaya Venkateswara Raja、Jehyun Lee 和 Debin Taka。 Androi d 运行时中面向返回的编程威胁。在 2017 15th Annual Conference on Privacy, Security and Trust (PST),第 259-2598 页。 IEEE,2017。

[Source page 16]

[80] 安东尼奥·鲁吉亚、安德里亚·波塞马托、萨维诺·丹布拉、阿莱 西奥·梅洛、西蒙·安佐和达维德·巴尔扎罗蒂。 Android 上本机代码 的阴暗面。 Authorea Preprints,2023。[81]帕斯夸莱·萨尔扎、法比 奥·帕隆巴、达里奥·迪·努奇、安德里亚·德·卢西亚和菲洛梅娜·费鲁 奇。移动应用中的第三方库:开发人员何时、如何以及为何更新它 们。 Empirical Software Engineering,25:2341–2377,2020。[82]帕 斯夸莱·萨尔扎、法比奥·帕隆巴、达里奥·迪·努奇、科斯莫·杜瓦、安 德里亚·德·卢西亚和菲洛梅娜·费鲁奇。开发者是否更新移动应用中 的第三方库? Proceedings of the 26th Conference on Program Comprehension,第 255–265 页,瑞典哥德 堡,2018 年 5 月。ACM。 [83]乔丹·萨姆希、高俊、纳迪亚·达乌迪 、皮埃尔·格劳克斯、亨利·霍耶斯、孙晓宇、凯文·艾利克斯、特加 文德·F·比西安德·雅克·克莱因。 Jucify:朝着增强静态分析的 Androi d 代码统一迈出的一步。 Proceedings of the 44th International Conference on Software Engineering,第 1232–1244 页,2022 年。 [84] Neil C S chwertman、Margaret Ann Owens 和 Robiah Adnan。用于识别异常值 的简单更通用的箱线图方法。 Computational statistics & data analysis,47(1):165–174,2004。[8 5]霍瓦夫·沙哈姆。骨头上无辜肉体的几何形状:没有函数调用的返 回到 libc(在 x86 上)。见 Proceedings of the 14th ACM conference on Computer and communications security,第 552-561 页,2007 年。 [86] Hovav Shacham、Matthew P age、Ben Pfaff、Eu-Jin Goh、Nagendra Modadugu 和 Dan Boneh。关 于地址空间随机化的有效性。见 Proceedings of the 11th ACM conference on Computer and communications security,第 298-307 页,2004 年。 [ 87] 孙孟涛和谭刚。 Nativeguard:保护 Android 应用程序免受第三 方本机库的影响。见 Proceedings of the 2014 ACM conference on Security and privacy in wireless & mobile networks,第 165-176 页,2014 年。 [88] Mingshen Sun、Joh n CS Lui 和 Yajin Zhou。 Blender:Android 应用程序的自随机化地 址空间布局。 Research in Attacks, Intrusions, and Defenses: 19th International Symposium, RAID 2016, Paris, France, September 19-21, 2016, Proceedings 19, 第 457-480 页。施普林格,2016。[89]孙明申,魏涛,约翰·CS·吕。 Taintart:一个实用的 Android 运行时多级信息流跟踪系统。见 Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security,第 331-342 页,2016 年。 [90] Yutian Tang,Hao Zhou,Xiapu Luo,Ting Chen,Haoyu Wang,Zhou Xu 和 Yan Cai。 XDebloat:迈向自动化的面向功能的应用程序 Debloati ng。 IEEE Transactions on Software Engineering,48(11):4501–45 20,2022 年 11 月。[91] Ferdian Thung、Jiakun Liu、Pattarakrit Ratta nukul、Shahar Maoz、Eran Toch、Debin Taka 和 David Lo。为 Andr oid 应用程序实现基于权限的快速膨胀。见 Proceedings of the IEEE/ACM 11th International Conference on Mobile Software Engineering and Systems,第 84-87 页,2024 年。 [92] Ke Tian、Da nfeng Yao、Barbara G Ryder、Gang Tan 和Guo-jun Peng。检测具有 代码异构特征的重新打包的 Android 恶意软件。 IEEE Transactions on Dependable and Secure Computing,17(1):64 –77, 2017。 [93] 魏丰国,林兴伟,欧新明,陈婷,张晓松。 Jn-saf :精确高效的 ndk/jni 感知的跨语言静态分析框架,用于使用本机代 码对 Android 应用程序进行安全审查。见 Proceedings of the 2018 ACM SIGSAC Conference on Computer and Communications Security,第1 137-1150页,2018年。[94]谢子凡,文明,贾浩翔,郭晓晨,黄晓 彤,邹德清,金海。针对 Android 应用程序的代码混淆进行精确、 高效的补丁存在测试。在 Proceedings of the 32nd ACM SIGSOFT International Symposium on Software Testing and Analysis,第 347-359 页,2023 年。

[95] 赵书涵,李永珍,王珍珍,金哲学。 Android应用程序安全保 护机制研究在 2024 4th International Conference on Information Communication and Software Engineering (ICICSE),第 35-38 页。 IEEE,2024。

[96] 周浩,吴硕瀚,罗霞浦,王婷,周亚金,张超,蔡海鹏。 Ncsc ope:Android 应用程序中本机代码的硬件辅助分析器。 Proceedings of the 31st ACM SIGSOFT International Symposium on Software Testing and Analysis,第 629-641 页,2022 年。

## 附录 A. 具体的 eBPF 实现

基于eBPF实现3DNDroid的具体思路如下:

消除架构配置的膨胀。通过使用 eBPF,我们不需 要 ContentProvider 将去膨胀模式传输到 Android 运行 时。相反,eBPF 程序可以直接读取模式文件,从而无 需向每个已安装的应用程序授予访问膨胀模式的额外 权限。我们的管理应用程序仍然可以用于设置和修改 膨胀模式文件。 debloating schema 是与 eBPF 程序分 离的单独文件,即用户可以更改 debloating schema 文 件而不更改 eBPF 程序。然而,由于 eBPF 程序是在 A ndroid 启动期间加载的,一旦用户决定更改 debloating schema,她将需要在修改 schema 文件后重新启动设备 才能使更改生效。

通过 eBPF 去膨胀 DEX 方法。 DEX方法膨胀主要 通过AOSP中的ART模块[5]来实现,该模块在构建系统 映像时被编译到libart.so库中。因此,我们可以通过eB PF在libart.so中添加uprobes来监控方法的调用。如果 受监控的方法属于预先配置的 debloating schema,我 们可以在 eBPF 程序中相应的处理程序中拦截其调用 。

通过 eBPF 进行本机方法 debloating。原生库的方 法debloating主要是通过修改AOSP中的bionic模块[9]来 实现的,该模块在系统映像编译过程中编译成多个so 库。 3DNDroid 的功能在已编译的libc.so (系统调用) 和libdl.so (加载和链接本机库)中实现。通过将探针插 入到这两个库中的相应函数中,我们可以在库加载过 程中对模式中指定的本机方法的目标代码进行零填充 (如第 3.5 节所述)。

优雅终止。基于 eBPF 的实现中的优雅终止可以遵 循第 3.4 节和第 3.5 节中描述的方法。唯一的区别是重 定向到优雅终止是在 eBPF 程序的处理程序中实现的 。

## 附录 B. 相关代码和命令

以下是触发 AOT 编译的命令,该编译根据配置文 件将 DEX 方法编译为本机代码(即 ARM 指令)。

清单 1:基于配置文件的 AOT 编译的命令

1 adb shell cmd packagecompile -m speed-profile < package_name>

下面是定义ContentProvider的只读权限的示例。 Co ntentProvider 的这些属性在应用程序的 Manifest 文件 中定义。其他应用程序需要被授予此权限才能访问此 ContentProvider。

[Source page 17]

清单 2:在 Manifest 文件中定义 ContentProvider 的只 读权限的示例

1 <提供者

2 android:name="com.example.mycp"

3 android:authorities="com.example.mycp"

4 android:导出="true"

5 android:readPermission="com.example.mycp.READ"

6 />
