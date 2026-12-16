
[Source page 1]

## WOOTdroid:Android 的全系统在线设 备跟踪

西蒙·阿尔托斯 (Simon Althaus)1、尼古拉斯·阿莱克索普洛斯 (Nikolaos Alexopoul os)2、马克斯·米尔豪瑟 (Max Mühlhäuser)1、克里斯蒂安·路透 (Christian Reuter)1 和以法莲·齐默 (Ephraim Zimmer)1

1 达姆施塔特工业大学,达姆施塔特,德国 {althaus,reuter,zimmer}@pease c.tu-darmstadt.de, max@tk.tu-darmstadt.de 2 雅典经济与商业大学,希腊雅典 alexopoul os@aueb.gr

抽象的。 Android 上的系统审核面临两个问题。首先,现有的系统调用跟 踪器会在负载下丢失事件,以比用户空间读取器耗尽它们的速度更快地默 默地覆盖条目。其次,与安全相关的应用程序行为是通过 Binder(Android 的内核 IPC 机制)进行调节的,因此对系统调用层是隐藏的。内核确实看 到的 Binder 包不携带方法名称或类型化参数,低级事件和高级行为之间的 脱节称为语义差距。现有的方法要么通过修改 Android 平台来解决语义差 距,使它们难以适应操作系统更新,要么通过在用户空间中检测被跟踪的 应用程序,老练的对手可以通过绕过检测的框架 API 来逃避。

我们推出了 WOOTdroid,这是一种在原生 Android 上进行设备上跟踪的设 计和原型,无需修改操作系统或应用程序即可解决这两个问题。 WDSys 是 eAudit 式系统调用审计的 eBPF 端口,在当前 Android 上运行,Geekben ch 开销最多为 3.6%,跟踪的系统调用比 ftrace 多 33%。 WDBind 捕获内 核中的 Binder 包,并根据通过 Java 反射提取的框架签名表在进程外对它 们进行解码。我们在运行 Android 16 的 Pixel 9 设备上演示了 WOOTdroid ,并通过端到端案例研究重建了十个与安全相关的 Binder 事务。

## 1 简介

过去十五年来,我们采取了重大措施来提高 Android 平台的安全性。一项重要的 研究集中在恶意软件检测上 [1,2,3,4],以便在将潜在有害的应用程序安装到用户 设备上之前从应用程序商店中检测并删除它们。 Android 的权限模型已逐步改进 [5, 6],提供了更细粒度的配置选项,从而减少了进入用户设备的恶意或好奇应 用程序的不利影响。此外,Android 的应用程序沙箱逐渐在应用程序之间提供更 严格的隔离 [5],例如通过 Linux 内核安全模块 (SELinux) 和 seccomp,从而减轻 影响

a rX

iv

## .C R

## A p

[Source page 2]

2 Althaus et al.

任何给定应用程序中可利用的漏洞。尽管安全机制取得了重大进展,但历史表 明,对手仍然可以成功破坏 Android 设备 [7],绕过所有现有的保护措施。

系统审核是减轻此类攻击的主要方法,可以通过实时检测和响应,也可以通 过事后分析。对于非移动设备(例如桌面或云系统),最近的研究表明,记录和 分析(通过来源跟踪)系统调用 (syscall) 和其他邻近系统的功能可以如何促进强 大的威胁缓解机制 [8, 9]。虽然 Android 与基于 Linux 的非移动设备有一些共同 点,但移动设备的特殊性以及为 Android 采用这种审核方法所带来的挑战必须得 到解决:(1)有限的系统资源——常见的桌面或基于云的方法,如 Linux 审核 系统(auditd)[10],严重依赖于大存储空间和高计算能力。这两个方面的有限 可用性会降低监控时的整体系统性能和响应能力,或者由于监控事件的大量丢失 而降低审计和跟踪方法本身的效率。 (2) 语义差距问题——Android 的沙盒架构阻 止应用程序直接利用内核功能和系统资源,而这些功能和系统资源可以在内核级 别进行监控。相反,应用程序被迫大量利用 Android 独特提供的称为 Binder 的进 程间通信 (IPC) 机制,以便利用其他应用程序和专用系统进程的功能和资源。这 种 IPC 机制隐藏了应用程序操作的语义,并使它们无法从内核级别观察到[8]。

由于这些挑战,专门针对移动设备的审核受到的关注要少得多。虽然 Clearsc ope [11] 等方法已被证明在入侵检测任务中非常有效,但它们具有关键的设计局 限性。最重要的是,它们需要对操作系统进行大量的手动修改,这使得它们特别 难以适应操作系统更新和其他设备型号,导致它们很快就过时并且无法在现代设 备上部署。其他侵入性较小的方法 [12, 13] 依靠应用程序编程接口 (API) 调用的 用户空间检测来克服语义差距问题,使它们可以被有相当能力的攻击者检测到并 规避,从而完全规避它们(请参阅第 3 节中的动机示例)。

为了克服这些限制,我们提出了一种名为 WOOT-droid 的适应性设计,它可 以有效地跟踪 Android 中的系统事件,无需系统修改,也不需要 API 调用的用户 空间检测,同时通过足够的语义信息实现准确的通用分析。我们的设计由两个模 块组成:WOOTdroid-Syscall (WDSys),用于有效跟踪系统调用;WOOTdroid-Bi nder (WDBind),用于从 Binder 事务中提取相关信息并重建 API 调用的语义。这 两个模块都依赖扩展的伯克利数据包过滤器 (eBPF) 来透明地跟踪事件并提取相 关数据字段,而无需修改操作系统。为了有效地跟踪系统调用,我们将 Linux 主 机高效审核的最新进展(eAudit [8])应用到 Android 域。为了重建应用程序行为 的语义,我们基于恶意软件的 Binder 分析技术进行构建

[Source page 3]

WOOTdroid 3

分析领域依赖于虚拟机自省或对 Android 内核的修改 [14, 15],并通过 eBPF 调 整它们以在未修改的设备上工作。

贡献。我们的主要贡献如下: WDSys:我们演示了 eAudit 风格的系统调用审核可以移植到普通 Android 设备 上。我们识别并解决了 Android 特定的 eBPF 挑战,这些挑战阻止了此类工具在 最新的 Android 版本上运行,并且我们表明,生成的跟踪器在 Geekbench 上最多 造成 3.6% 的开销,同时在前 100 个 Google Play 应用程序中的系统调用跟踪完 整性方面优于相关工作。

WDBind:我们证明可以在不修改操作系统或检测跟踪应用程序的情况下恢复应 用程序行为语义。 WDBind 使用 eBPF 在系统调用入口点捕获内核中的 Binder 事 务缓冲区,并使用通过 Java 反射提前提取的框架方法签名表执行方法名称解析 和类型参数解码。正如我们在第 3 节中所说明的,优势点(即完成的包裹的内核 捕获)克服了先前用户空间挂钩方法的局限性。我们提出了一个端到端的案例研 究,重建了十个与安全相关的行为,包括我们激励示例的 SMS 发送。

## 2 背景及相关工作

2.1 背景

扩展伯克利数据包过滤器:扩展伯克利数据包过滤器 (eBPF) 是一种指令集架构 ,使程序能够在特权上下文(例如操作系统 (OS) 内核)中运行沙箱。这样的 eB PF 程序可以附加到特定的事件,称为挂钩点。当应用程序(或系统)通过这些 挂钩点时,就会调用 eBPF 程序。跟踪点是开箱即用的稳定挂钩点,保证保留在 较新的内核中。更可定制的 kprobes 和 uprobes 允许在几乎任何内核或应用程序 指令中定义钩子,但缺点是需要重建受影响的应用程序或整个内核。此外,定义 kprobes 和 uprobes 有点不稳定,因为它们定义的函数名称和指令不能保证在应用 程序和内核更新之间保持一致。更详细地说,eBPF 程序是编译为 eBPF 字节码 的受限 C 程序。然后使用 bpf 系统调用将字节码附加到其挂钩点。通过 BPF Co mpiler Collection (BCC) 等库,可以更轻松地编写 eBPF 程序,这些库支持各种小 型且精心设计的辅助函数,以简化 eBPF 开发,同时保持 eBPF 程序的稳定性。 eBPF 的一个重要方面是验证器,它在将每个程序附加到其挂钩点之前对其进行 验证。该验证器可确保 eBPF 程序安全运行并且不会崩溃。与内核驱动程序或模 块等的经典编程相比,这显着提高了新内核功能的稳定性 [16, 17]。活页夹

[Source page 4]

4 Althaus et al.

IPC:在 Android 中,IPC 和远程过程调用 (RPC) 通过称为 Binder 的客户端-服务 器方式的机制来促进。例如,LocationManager 提供对来自 LocationManager-Serv ice 的信息的访问,作为其他应用程序的服务。为了宣传应用程序或管理器提供 哪些活动和服务以及调用时需要哪些参数,服务通常由 Android 接口定义语言 ( AIDL) 定义和描述。请求服务和传递响应的消息交换由特定的 ioctl 系统调用调 用并由 Binder 驱动程序处理。通信被分成事务,事务代码指示正在调用的方法 。 Binder 的任务包括定位服务进程、使用 BINDER_WRITE_READ ioctl 系统调 用将序列化(编组)消息从一个进程传递到另一个进程,以及传递文件描述符等 对象。此外,Binder 还提供有关发送者身份(进程标识符 (PID) 和用户标识符 (U ID))和死亡通知的信息,即表明进程已终止。对象被序列化和反序列化为 Parce l 对象,以便通过 Binder 事务进行传输 [18, 19]。

eAudit:我们采用了 x86 Linux 主机领域最先进的基于 eBPF 的跟踪方法,称为 e Audit [8],用于 Android 设备。 eAudit 中系统调用的捕获由数据捕获内核组件 e Cap 完成,而两个用户空间组件则执行日志记录 (eLog) 和解析 (eParse) 任务。 e Cap 附加跟踪点来跟踪典型的来源系统调用。一般来说,对于系统调用,可以使 用不同的钩子分别跟踪进入和退出。前者提供参数,而后者提供相应的返回值。 eCap 此外还利用一种非常紧凑的数据编码格式,将事件编码为一个字节,并在 记录时间戳时降低粒度。为了捕获,使用每个 CPU 的缓冲区(消息缓存),一 旦填满,事件就会存储到称为环形缓冲区的特殊 eBPF 数据结构中,该结构允许 将它们传递到 eLog 进行后续处理,从而为 eCap 的捕获任务释放资源。这种缓 冲区设计以及对 eCap 运行时参数的额外调整使其具有高性能并最大限度地减少 了时间窗口,恶意进程可以利用该时间窗口来篡改 eAudit 捕获的数据。此外, 在 eAudit 中,系统调用根据其与漏洞利用和权限升级的相关性进行优先级排序 。

2.2 相关工作

Android 设备上现有的运行时审计方法要么需要大量的操作系统修改,这使得它 们很快就严重过时且不切实际,要么基于正在监控的应用程序和目标的沙箱附 近的用户空间检测,使它们可检测和规避。在本节的其余部分中,我们提供有 关相关方法的更多详细信息。

真实智能手机上的审核和来源跟踪:Android 现有的少数来源跟踪方法要么依赖 于 Android 系统的重大修改,要么对整体产生重大影响

[Source page 5]

WOOTdroid 5

系统性能。 Linux 审计系统的 Auditd 已被 Husted 等人移植到 Android 上。 [20] 如AuditDAndroid,除了需要修改Android系统外,仍然继承了auditd的一般性能 问题[8],并且没有捕获足够的语义信息。 ClearScope [11] 是一种由 MIT 研究人 员为 DARPA 开发的字节级来源跟踪方法,结合并改进了污点跟踪方法 [21, 22] 以捕获非常详细的执行跟踪。然而,ClearScope 大量检测整个系统,包括对 And roid 系统的修改,并依赖外部服务器来处理来源存储。 binder-trace [12] 是专门 为捕获和解析 Binder 事件而定制的工具。然而,它依赖于对 Android 应用程序 进行检测,并使用动态检测工具包 Frida 将自定义功能代码注入到用户空间中的 这些应用程序中,从而使其可检测和可规避。此外,从 Android 16 开始,AOSP 源代码的可用性不确定 [23],这破坏了捕获的 Binder 事件结构的确定方式 [24] 。事实上,虽然开发非常活跃,但提供所需结构定义的最后一个 Android 版本是 Android 14。BPFRoid [13] 是 Android 为数不多的基于 eBPF 的跟踪方法之一。 e BPF 用于跟踪 Android API 调用、本机库调用、系统调用和内核函数。然而,为 了跟踪 Android API 函数,使用了 uprobes(用户空间检测),这使得正在调查 的应用程序可以检测到并规避它。此外,不会跟踪 API 调用的参数,这减少了 捕获的重要信息。事实证明,BPFRoid 的跟踪会导致大量数据丢失和运行时开销 ,尤其是在负载情况下 [8]。最后,btrace [25] 是一个文档很少的工具,它通过 将 kprobe 挂接到 binder_transaction 中来跟踪绑定器事务。但是,它仅解析缓冲 区以确定接口令牌和方法名称,而不考虑方法调用参数。

语义重建:CopperDroid [14] 基于系统调用重建 Android 应用程序行为。系统调 用是使用虚拟机自省(VMI)记录的,限制了这种方法仅适用于模拟器。此外, CopperDroid 需要一个设备外 Oracle,用于接收编码的 Android Binder(即 IPC 和 RPC)、通信数据和方法签名,以导出解码的参数和封装的语义。这种设备 外 Oracle 可以防止在应用程序运行时对其进行在线设备上跟踪和分析。尽管有 其局限性,WOOTdroid 使用 CopperDroid 中用于解析 Binder 缓冲区的技术,并 适合在 eBPF 中运行。尼西等人。 [26] 研究了如何仅通过跟踪低级系统调用来在 Android 上获得更高级别的 API 利用率,解决部分语义差距问题。然而,作者发 现了重大的挑战和障碍。此外,Android Binder 事件尚未考虑。 SliceDroid, propo sed by Alexopoulos et al. [27],研究了通过跟踪内核事件重建应用程序的语义和 行为的可能性。这项工作表明,在不考虑 Android IPC 内部结构的情况下,只能 重建粗粒度信息(例如访问了哪个设备)。

[Source page 6]

6 Althaus et al.

## 3 激励例子

为了使挑战具体化并说明为什么 WOOTdroid 的贡献是必要的,我们考虑 Androi d 审核和来源跟踪中的一项重复任务:生成设备上应用程序执行的 SMS 发送的 忠实记录。 SMS 一直是 Android 上恶意和侵犯隐私行为的常见目标,范围从高 费率电话欺诈到从通知通道截获的身份验证代码的泄露 [28, 29]。针对此类行为 的有用审核记录应以适合后续分析的形式识别哪个应用程序发送了消息、发送 到哪个目标地址以及内容。我们使用此任务来揭示 WOOTdroid 所解决的现有跟 踪方法的两个缺点,并在第 2 节中将其作为案例研究返回。 5.

**图 1. 通过 Binder 发送 SMS 的两条路径和三个检测有利点。左:良性应用程序使用 Andr oid SDK,通过框架和 libbinder。右图:规避应用程序用本机代码构建包裹 [30] 并直接调 用 ioctl,绕过框架。两条路径在 ioctl 边界处生成相同的字节。 BPFroid 的 [13] eBPF 对 框架 API 方法进行了升级,而 libbinder 中的 binder-trace [12] Frida 挂钩仅检测左侧路径 ,右侧路径不存在。 WDBind 捕获内核边界的两条路径。**

![图 1](articles/a73/images/a73-001.png)

系统调用层的语义差距:仅系统调用的跟踪器(例如auditd的端口或ftrace的简单 应用程序)将SMS发送观察为一系列通用操作 - 指向/dev/binder的文件描述符上 的ioctl(BINDER_WRITE_READ),前后是不相关的读取和写入。这些事件都 不包含目的地号码、消息正文或正在调用的 Android API 的名称;有效负载是

[Source page 7]

WOOTdroid 7

二进制 Parcel 缓冲区,其布局由 Android 框架的 ISms.sendTextForSubscriber 接口 描述决定,而不是由系统调用参数中可见的任何信息决定。现有的工作通过多种 方式之一解决了这一语义差距,每种方式都有 WOOTdroid 旨在避免的限制。 Cl earScope [11] 是作为 Android 操作系统的自定义构建实现的,既是修改后的运行 时又是平台代码的检测副本,因此不能部署在普通智能手机上,这排除了用例 WOOTdroid 目标。 CopperDroid [14] 依赖于虚拟机自省,并在单独的预言机中 对设备外的包裹进行解码,从而排除了设备上的在线分析。 SliceDroid [27] 仅恢 复粗粒度信息,例如访问了哪个设备节点,而不识别调用的方法或其参数。 Bin der-trace [12] 和 BPFroid [13] 分别依赖于具有 Frida 和 eBPF uprobes 的目标应用 程序的用户空间检测。

尤其是后两种方法在存在意识到被跟踪的应用程序的情况下很脆弱。为了说 明这个问题,请考虑图 1 中的示例。假设的 Android 应用程序通过第三方商店作 为 PDF 阅读器进行分发。其外部应用程序包(APK)仅包含良性渲染代码,并 且无法进行静态扫描;感兴趣的行为在安装后作为本机共享库传递,这是一种滴 管架构,最近的威胁情报报告将其确定为 2025 年观察到的短信滥用 Android 恶 意软件的主要传递模式[28]。有效负载在启动时执行反检测检查,如果检测到 Fr ida、Xposed 或常见的用户空间挂钩框架,则终止,这是在数千个 Chamois 系列 样本中观察到的 WeddingCake 加壳器中记录的一种技术 [31],并且在当代 Andro id 密码器 [29] 中很常见。当这样的应用程序最终发送 SMS 时,它会通过专门选 择的代码路径来避免用户空间检测:本机库直接打开 /dev/binder,在其自己的地 址空间中为 ISms.sendTextForSubscriber 编组包裹,并使用手动构建的事务发出 i octl(BINDER_WRITE_READ),而不是调用 android.telephony.SmsManager(它将 通过 Framework.jar、JNI 和 libbinder.so 进行路由)。该技术已通过概念验证代 码公开演示,该代码完全用本机代码重写 Android 应用程序,并通过直接 Binder 事务而不是通过 libbinder [30] 调用 Android 框架服务;它不需要普通应用程序之 外的特权。基于 Frida 的跟踪器(例如 binder-trace)在这种情况下不会观察到任 何内容,原因有两个:该进程不链接 libbinder,因此不会公开该库中的钩子点; 如果根本附加了 Frida,反检测检查将终止有效负载。同样,基于 uprobe 的跟踪 器(例如 BPFroid)也什么也观察不到,因为应用程序不使用 Android 框架的 AP I。

我们强调,这种情况是假设的;我们尚未针对特定的规避样本评估 WOOTdr oid。包含它是为了明确用户空间检测跟踪器的限制,原则上适用于任何了解其 环境的应用程序。更广泛的设计点是在设备上,

[Source page 8]

8 Althaus et al.

Binder 事务的语义完整重建不应依赖于被跟踪应用程序可以到达的检测。当内 核在事务交付时复制包裹时,WOOTdroid 会观察该包裹,这是任何用户空间挂 钩下方的有利位置。

系统调用跟踪中的事件丢失:第二个缺点与语义间隙无关,直接影响系统调用 通道。在实际审计场景中,通常围绕 Binder 事务的操作(即具体化有效负载的 openat、到达远程端点的 connect 或 sendto)是系统调用,其参数在内核级别有 意义,前提是跟踪器可靠地传递它们。实际上,基于 ftrace 的跟踪管道依赖于由 用户空间读取器耗尽的每个 CPU 环形缓冲区,并且当事件产生的速度快于读取 器耗尽它们的速度时,较旧的条目将被悄悄覆盖。对于审核来说,这是一个正 确性问题,而不是性能问题:单个丢失的连接会破坏从可疑有效负载获取到其 目的地的因果链。塞卡等人。 [8] 在 Linux 主机上演示了这种限制,并提出了一 种基于 eBPF 的跟踪器,可以大大减少负载下的事件丢失。考虑到该平台对 eBP F 的限制及其不同的工作负载特征,类似的方法在 Android 上是否可行是一个悬 而未决的问题,WOOTdroid 给出了肯定的回答。

完整的审计记录需要什么:因此,旨在忠实捕获 SMS 场景的审计系统必须同时 解决这两个缺点。它必须在包可用的有利位置观察 Binder 事务,并对其进行语 义解码,以便记录命名正在调用的 API 及其参数。它还必须观察周围的系统调 用活动,而不会在负载下丢弃事件,以便记录完整。现有方法最多只能满足以下 要求之一:用户空间 Binder 跟踪器恢复语义,但将系统调用通道留给单独的、 不可靠的工具;基于系统调用的起源系统恢复系统调用通道,但在 Binder ioctl 处停止。 WOOTdroid 在内核级别结合了两者,并且无需目标应用程序的用户空 间检测,这是本文的中心主张,也是我们在第 2 节中介绍的设计的基础。 4.

## 4 方法:WOOTdroid

WOOTdroid 包括一个用于跟踪配置和收集必要的方法映射的用户空间组件,以 及两个共同实现主要跟踪逻辑的 eBPF 组件,如图 2 所示。在下面,我们将介绍 我们的方法的更多细节。具体来说,我们介绍了 WDSys、系统调用日志组件( 第 4.1 节)和 WDBind,后者解析 Binder 事务并重建 IPC 调用(包括其参数)( 第 4.2 节)。最后,我们介绍了实现的细节(第 4.3 节)。

[Source page 9]

**图 2. WOOTdroid 的架构。应用程序无需修改即可运行。内核中的两个 eBPF 程序(WDS ys 和 WDBind)附加到 raw_syscalls 跟踪点,并通过 perf 环缓冲区将事件发送到单独的用 户空间消费者进程。消费者使用通过 Java 反射提前提取的签名表来格式化系统调用日志 条目 (WDSys) 并解析捕获的 Binder 事务 (WDBind) 的方法名称和类型化参数。生成的审 核日志将系统调用级事件与语义解码的 Binder 调用交织在一起。**

![图 2](articles/a73/images/a73-002.png)

**表 1. 系统调用的比较 (a) x86_64 架构上的 eAudit [8,表 1] 和 arm64 架构上的 WDSys,( b) 仅使用 x86_64/eAudit,但不使用 arm64/WDSys,以及 (c) 仅使用 arm64/WDSys,而不 使用 x86_64/eAudit。**

接受accept4绑定chdir chmod克隆clone3关闭creat dup dup2 dup3 execve execveat退出exit_gr oup fchdir fchmod fchmodat fcntl finit_module fork ftruncate getpeername init_module杀死链 接linkat mkdir mkdirat mknod mknodat mmap mprotect open openat管道pipe2 pread pread64 p readv preadv2 ptrace pwrite pwrite64 pwritev pwritev2 读取 readv receivevfrom recvmmsg rec vmsg 重命名 重命名 renameat2 rmdir sendmmsg sendmsg sendto setfsgid setfsuid setgid setreg id setresgid setresuid setreuid setuid 套接字套接字对 拼接 符号链接 符号链接at tee tgkill tkil l 截断 取消链接 unlinkat vfork vmsplice 写入写v

跟踪点可用性:单个系统调用跟踪点在最新的 Android 操作系统智能手机上不可 用。3因此,WOOTdroid 使用 raw_syscalls 组的原始 sys_-enter 和 sys_exit 跟踪点 。对 eCap 进行了修改,以便根据系统调用进入时的 sys_enter 的系统调用 ID 和 系统调用返回时的 sys_exit 之间的切换来执行每个系统调用的特定操作。此外, 每个系统调用的结构都是为了能够利用 eCap 其余部分的功能而无需进行大量修 改。

3 We specifically tested Google Pixel 7 and 9.

[Source page 10]

10 Althaus et al.

复杂性:由于使用原始系统调用跟踪点会增加 eBPF 程序的复杂性,因此我们还 必须将跟踪逻辑拆分到多个程序中,并通过尾调用链接起来,以规避 eBPF 验证 器的堆栈限制。为了实现这一目标,我们创建了一个程序数组,其中包含链接 到各个程序的条目。我们使用扩展 Android 工具交叉编译了适用于 Android 的 e Audit,这需要一些额外的修改。例如,某些导入在 Android 上导致了错误—— 相反,我们对常量进行了硬编码。

架构差异:桌面 x86_64 和移动 arm64 之间的架构差异意味着我们需要跟踪与 e Audit 桌面不同的系统调用。标签。图 1 显示了跟踪的系统调用列表和架构差异 。虽然桌面 x86_64 的 eAudit 跟踪 814 系统调用,但移动 arm64 的 WDSys 只需 跟踪 64 个系统调用,因为在 x86_64 上跟踪的 19 个系统调用在 arm64 上不可用 。相反,添加并跟踪了两个额外的较新系统调用,导致 WDSys 总共跟踪了 64 个系统调用。

4.2 绑定器跟踪(WDBind)

为了克服仅依赖系统调用日志时常见的语义间隙问题,我们的方法另外解析 ioct l 系统调用缓冲区内容以记录 Binder 事务详细信息。我们的方法适应 eBPF 并集 成到 eAudit 设计中,建立了 Binder 跟踪和解析逻辑 [12,14,25],促进了实际的设 备上 API 调用重建,而无需用户空间检测。

WDBind 工作原理的概述如图 3 所示。 0 事先,我们直接从 Android 框架中 获取使用 Java 反射提取的方法签名表。 1 WDBind 附加一个 eBPF 跟踪点来捕 获系统调用。 2 我们解析和过滤系统调用,仅考虑使用 BINDER_WRITE_REA D 命令代码的 ioctl 系统调用。 3 通过多个结构,我们提取包含的 Binder 包、接 口令牌和 Binder 事务的方法代码,如 BC_TRANSACTION Binder 命令所示。这 些事务的数据从内核空间中的 eBPF 程序传递到 WOOTdroid 用户空间使用者, 后者使用事件进行进一步处理。 4 随后,WOOTdroid 消费者通过查阅之前提取 的签名表,将交易事件的接口和代码解析为包含有关特定 API 调用的参数信息 的类型化签名。 5 最后,我们能够使用之前的参数类型信息来解析包裹字节。 下面,我们提供每个步骤的更多详细信息。

0 离线方法映射:为了了解缓冲区内容,我们需要一种方法来收集有关调用的特 定方法及其参数的信息。与 btrace [25] 类似,我们从设备中离线提取从代码到方 法名称的 Java 签名表,以获取所有可能的类和接口。此外,我们还得出有关每 个方法的参数的详细信息。特别地,我们使用一个

4 eAudit actually reports only 80 syscalls being traced in Table 1 [8]. This is likely because eAudit also traces the fcntl syscall, but only dup operations are considered.

[Source page 11]

**图 3. WDBind 与 SMS 发送示例的 Binder 事务解析概述。**

![图 3](articles/a73/images/a73-003.png)

在任何跟踪转储此表之前离线运行的配套应用程序。同时,我们通过枚举相关 设备上正在运行的系统服务来获取此类的列表。

具体来说,使用 Java 反射,我们获取相关接口的特定 $Stub 类。我们迭代类 的声明字段,其中索引对应于 Binder 事务中包含的代码参数。我们通过 BinderT ransactionNameResolver 的 getMethodName() 找到每个索引对应的方法名称,并 将其与类的实际方法进行匹配。一旦找到它,我们就可以使用 getParameterTypes () 枚举方法的参数及其类型并构建 Java 签名表。

1 跟踪点和 2 过滤器:为了捕获 Binder 事务,内核中的 eBPF 程序首先通过跟踪 eBPF raw_syscalls 跟踪点并过滤掉所有其他发生的系统调用来捕获 ioctl 系统调 用。该工作流程基于 Android 系统采用的机制来解析 Binder 事务,由binder_ioctl _write_read() [32]执行,但在 eBPF 中遵循这一点。这意味着,我们主要感兴趣 的是跟踪 BINDER_WRITE_READ 命令代码(参见第 2.1 节)。

3 包裹提取:对于每个遇到的 ioctl,我们的 eBPF 程序都会解析作为参数传递给 系统调用的 binder_write_read 结构的写入。接下来,我们迭代缓冲区中包含的命 令。这里我们重点关注BC_TRANSACTION命令。缓冲区中的每个命令后面是其 关联的数据内容。我们对 BC_TRANSACTION 命令特别感兴趣,该命令的关联 数据以 binder_transaction_- 数据结构的形式提供。该结构体又包含一个包含不同 Binder对象的缓冲区,在最常见的BC_TRANSACTION情况下,该缓冲区包含

[Source page 12]

12 Althaus et al.

表达方法调用的包。缓冲区的开头包含我们在解析时跳过的 12 字节标头信息, 后面是接口令牌的长度(4 字节)、接口令牌的字符串(16 字节)和方法调用 的参数。在其他情况下,这可能包括我们进一步解析的任意平面活页夹对象。 在 eBPF 内核空间中成功捕获 Binder 事务后,这些事件将传递给 WOOTdroid 用 户空间使用者。

4 方法查找:对于每个Binder事务事件,用户空间的WD消费者接收接口令牌、 代码和缓冲区内容。有关我们事件记录的完整列表,请参阅附录 A.2。使用令牌 和代码,我们可以从初始离线步骤的映射中获取相应的方法签名,从而获得方 法名称以及有关参数(包括类型)的详细信息。

5 Typed Decode:随后,这些信息使我们能够解析 Parcel 数据的其余部分并获取 有关特定 Binder 事务的完整信息。我们根据参数的数据类型迭代地解析每个参 数,并按每种类型的大小推进缓冲区上的指针:基元,即 int、boolean、double 或 long,只需根据其大小(4 或 8 字节)读取。 java.lang.String 根据 Parcel.write String() 进行处理,这意味着 WDBind 首先读取前缀长度,然后是 UTF-16LE 编 码的字符串、空终止符和填充。

更复杂、扁平的 Binder 对象可以被正确识别,并且它们包含在 Parcel 中的数 据也可以被解析。我们采用简单的启发式方法来区分通过 writeStrongBinder() 编 写的 IBinder 等对象与通过 writeTypedObject() 编写的 PendingIntent 等对象。后 者需要事先对空标记进行额外检查,以指示是否将跟随一个对象或仅传递一个 空值。图 3 提供了 WOOTdroid 捕获和解析此类交易的示例。

优点:一般来说,我们确保在每个参数之后调整潜在的字节对齐。通常,包裹 数据的解析将由事务中包含的偏移缓冲区来指导,但是,由于 eBPF 的复杂性限 制(如稍后所述),我们选择了我们提出的方法。

虽然我们确实识别并解析原始和平面 Binder 对象,但我们不遵循文件描述符 或指针引用,并且当前不解析更高级别的间接寻址。然而,与相关工作相比, 我们这样做并不像 CopperDroid [14] 那样依赖外部 Oracle。此外,我们也不依赖 于之前从 Android 源代码生成的结构(如 [12]),而是直接从相关设备获取基本 事实。

4.3 实施细节

Android 上的扩展 Berkeley 数据包过滤器:由于 Android 基于 Linux,因此它支 持并使用 eBPF [33],例如,对于网络守护程序(netd)、基于 CPU 统计数据和 GPU 内存分析的功耗估计计算。然而,开箱即用的功能范围有限,因为使用 SE Linux 和 Android 的 BPF 加载程序对 eBPF 的访问受到严格限制,eBPF 程序的类 型有限,缺少用户空间工具以及部署

[Source page 13]

WOOTdroid 13

通过 Google 的设备完整性检查是很困难的。特别是较旧的智能手机、Android 版本和相应的内核版本缺乏轻松高效地运行 eBPF 程序所需的基本功能。

在 WOOTdroid 中使用高效的性能环缓冲区需要相当新的内核版本,因为仅 自 Linux 5.8 内核以来才支持此功能。这意味着至少需要 Google Pixel 6 [34],因 为之前的 Pixel 官方仅支持内核 4.19。为了运行 eBPF 程序,我们使用 BCC [35] Python 库。为了在 Android 上建立环境,我们利用“扩展 Android 工具”[36], 它提供了为 Android 交叉编译常见 Linux 工具的功能,包括 BCC 和 Python。还 存在替代方法 [37, 38],它们通过在普通 Android 调试桥 (adb) shell 之上部署类 似 chroot 的环境来工作。

eBPF 功能:为了满足 WDBind 的 eBPF 复杂性要求,我们利用尾部调用、哈希 映射和性能环缓冲区:我们再次将功能拆分为多个链式尾部调用以重置堆栈限 制。我们将遇到的结果和地址保存到哈希映射中,以便后续跨尾调用进行处理 。我们使用 perf 环形缓冲区 [39] 将事件输出回我们的用户空间事件消费者。此 外,缓冲区读取会分成多个块以进行更大的读取,这意味着多个 eBPF 事件可能 会传递到用户空间,并在用户空间中再次缝合在一起。

内存访问:从 Android 13 开始,受支持的智能手机(例如 Google Pixel 8 [40] 及 更新版本)将使用 Arm 内存标记扩展(MTE)[41] 来防止内存安全错误。因此 ,在最近的 Android 版本上使用 eBPF 进行用户空间内存读取操作需要一个稀疏 记录的解决方法,以便能够正确访问用户内存。由于 WDBind 需要读取用户空 间内存来提取包裹数据,因此对于此类地址,将计算与 0xffffffffff 的按位 AND 。

部署和 Root :使用 eBPF 进行跟踪通常需要特权访问,这就是为什么用于评估 的智能手机使用普通 Android 的原因,唯一的例外是 root,这意味着使用 Magisk [42] 修改启动分区,以便提供通用的 su 二进制文件来访问超级用户权限。存在 替代解决方案,例如将我们方法的 eBPF 代码预加载到系统 eBPF 启动程序中 [3 3]。但这些需要修改 Android 系统或具有特定配置选项的自定义内核。将我们的 方法添加到 Android 系统并在启动时自动加载它是可能的,并且将是理想且首选 的解决方案。然而,这只是现实和透明可行的,并且已经以能够正确签署系统 映像的手机制造商的角色完成了[43]。

## 5 评价

我们规定了以下研究问题,将通过评估我们的方法来回答:

[Source page 14]

14 Althaus et al.

RQ1 与其他方法相比,我们使用 WDSys 进行的跟踪对移动系统有什么性能影响 ? (第 5.2 节) RQ2 与其他方法相比,我们能够使用 WDSys 追踪的信息有多完整? (第 5.3 节 ) RQ3 WDBind 能否重建与安全相关的应用程序行为? (第 5.4 节)

**表 2. 评估实验概述。**

## RQ Approach App under Test

RQ1: Performance A1 WDSys vs. A2 ftrace Geekbench RQ2: Completeness A1 WDSys & A2 ftrace Top 100 GPlay Apps RQ3: Case Study WDBind Whole-system

5.1 概述和设置

为了弥补语义差距问题,WOOTdroid 通过运行 WDSys 和 WDBind 启用双重跟 踪收集,捕获系统调用日志和 Binder 事务日志。我们将 WDSys 结果与相关工作 中的等效系统调用方法(即称为 ftrace 的通用 Linux 系统调用跟踪方法)进行比 较,以回答 RQ1 和 RQ2,同时提供有关 WDBind 重建功能的案例研究。我们排 除了 BPFroid [13] 和 AuditDOnAndroid [20],因为我们无法在最新的 Android 版 本上运行它们。总而言之,选项卡。图 2 显示了我们为评估 WOOTdroid 方法而 运行的实验的概述。

我们在两部运行 Android 16 的 Google Pixel 9 智能手机上进行实验,使用 Ma gisk 进行 root。5我们根据应用程序的用例自动执行应用程序,如以下 RQ1 和 R Q2 部分所述。有关 eBPF 部署的更多细节已在第 2 节中介绍。 4.3.

工作流程:为了进行评估,我们创建了一个能够实现自动化和可重复性的框架:

1. 设备设置:为 Pixel 智能手机刷新不同的 Android 库存图像,并使用 Magisk 对其进行 root。 2. 方法设置:使用交叉编译和必要的修改为 Android 的 BCC 和 eAudit 创建可执行档案。 3. 跟踪器:设置、配置、执行和日志获取的自动化。 4. 应用程序:支持不同类型的应用程序和检测策略的收集和执行。

5 For the reason why rooting is necessary in our setting and what is needed to avoid it, please refer to the end of Sect. 4.3.

[Source page 15]

WOOTdroid 15

5. 实验:用于执行不同实验的脚本和配置,需要一组跟踪器、一组应用程序和 自动化应用程序交互。

6. 场景: (a) 执行通用性能基准应用程序,捕获指标并对其进行评估。 (b) 通过 自动应用程序交互执行 Google Play 商店中的应用程序,并通过调查跟踪器日 志完整性的差异进行行为分析。

5.2 RQ1:性能

为了验证我们的要求并回答我们的研究问题,我们运行了多个实验来衡量日志 记录方法的性能影响。我们通过衡量基准判断的系统性能并将该基准与启用特 定日志记录方法的执行情况进行比较来定义性能影响。

性能基准:与 Lin 等人的工作类似。 [44],我们运行 Geekbench 套件 [45] 来测量 CPU 性能并重复实验十次以产生可靠的结果。使用 AndroidViewClient [46] 自动 执行基准测试。 Geekbench 包括单核和多核性能分数以及 GPU 性能分数。分数 越高意味着性能越好。

**表 3. WDSys 和 ftrace 的跟踪开销(Geekbench6 分数)。**

## Bench. Baseline Tracer w/Tracing Overhead

Single Core 1487.2 A1 WDSys 1433 3.6% 1487.2 A2 ftrace 1399.1 5.9%

Multi Core 3651.4 A1 WDSys 3618 0.9% 3651.4 A2 ftrace 3545.6 2.9%

性能结果:选项卡。图 3 总结了我们的基线、WDSys 和比较方法 ftrace 的基准 测试结果。在 Geekbench6 上,使用 WDSys 进行跟踪仅产生 3.6% 和 0.9% 的最 小运行时开销。相比之下,ftrace 的开销略高,分别为 5.9% 和 2.9%。因此,W DSys 在性能方面比 ftrace 高 2-2.3%。虽然我们还测量了跟踪对 GPU 基准测试的 影响,但我们没有更详细地报告它们,因为开销可以忽略不计,最多只能弥补 0. 5% 的分数差异。这是可以预料的,因为跟踪通常是使用处理器而不是 GPU 执 行的。

5.3 RQ2:完整性

我们通过调查多个 Android 应用程序的执行来展示了解应用程序行为的实用性。 这里我们比较一下完整性

[Source page 16]

16 Althaus et al.

生成了与我们不同的方法的日志。为此,我们在同一设备上并行运行日志记录 方法以捕获相同的行为。我们从 Google Play 商店创建了一个包含最常用的 100 个应用程序的数据集,并运行每个应用程序,同时使用 Android 的 UI/Applicatio n Examer Monkey [47] 刺激交互,以 500 毫秒的间隔注入 1000 个输入。虽然我 们承认它的使用并不能提供应用程序行为的完整覆盖,与其他工作类似[26],但 我们为此目的选择 Monkey,因为应用程序行为的高覆盖率与本研究的目标无关 。

应用程序数据集:为了创建我们的数据集,我们首先使用 google-play-scraper [48 ] 在 Google Play 商店中查询所有类别中排名前 100 的免费应用程序。然后,我 们使用 apkeep [49] 从 Google Play 商店下载这些应用程序的 APK。在这里,还考 虑并下载了拆分 APK [50]。这是必要的,因为现在应用程序的 APK 通常会被分 割,以减小其大小并为不同的设备配置(即屏幕密度、架构或应用程序二进制 接口(ABI))创建特定的配置。有关我们数据集中包含的应用程序的概述,请 参阅附录 A.4。

执行:为了评估系统调用(审核)跟踪的完整性,我们并行激活两种系统调用 审核方法 A1 WDSys 和 A2 ftrace 的跟踪。由于它们跟踪整个系统,我们确保忽 略与其他跟踪器执行相关的相关 pid。为此,我们首先启动 A2 来获取其 pid,然 后启动 A1 并传递 A2 的 pid 来忽略,最后更新 A2 以忽略 A1 的 pid。为了涵盖 广泛的执行,我们使用 Monkey 执行 GPlay 数据集的每个应用程序。每个应用程 序运行分别产生两个日志A1和A2。我们比较每个应用程序运行的两个日志,并 调查两个日志中包含的系统调用事件的完整性。

日志规范化:在比较两个跟踪器之间的事件之前,我们需要将两个日志规范化 为通用格式。特别值得注意的是系统调用事件的时间戳,因为 WDSys 使用绝对 时间戳,而 ftrace 使用相对于启动时间的时间戳。由于 ftrace 分别记录系统调用 进入和退出事件,而 WDSys 联合记录它们,因此我们将匹配的进入-退出事件结 合起来。进一步的规范化步骤包括额外的预处理,例如过滤跟踪器的 pid 和协调 数据表示。

事件匹配:由于系统调用事件的唯一标识符无法从跟踪器日志中获得,因此我 们应用一种算法来匹配两个跟踪器之间的系统调用事件。事件的匹配是通过匹配 tgid 或 pid、系统调用 id 和系统调用参数来执行的,如下所示:对于 A2 日志 (ftr ace) 中的每个系统调用事件,我们在 A1 日志 (WDSys) 中查找具有相同系统调用 和 pid 且尚未匹配的匹配事件。然后,根据特定的系统调用,我们比较并查找特 定系统调用的其余参数匹配的第一个事件。我们只考虑两个跟踪器主动记录的时 间范围,因为它们是按顺序启动的,如前所述。为了计算两个跟踪器之间的初始 时间戳偏移量,我们在 execve 系统调用之后查找第一个匹配的 mmap 系统调用 。此外,我们忽略克隆系统调用,因为无法明确匹配它们。

[Source page 17]

WOOTdroid 17

完整性指标:事件匹配完成后,我们通过比较跟踪器的匹配和不匹配事件来收 集有关两个跟踪器完整性的统计数据。特别令人感兴趣的是一种示踪剂的独特 事件与两种示踪剂的所有观察到的事件相比的比率。我们将这一独特事件率 (U ER) 以百分比形式定义为评估 WDSys 性能的完整性指标,因为它表示一个跟踪 器与另一个跟踪器相比能够捕获的数量。考虑一个由两个跟踪器(联合)捕获 的总共 100 个事件的示例。如果跟踪器 A 的 UER 为 0.5,而跟踪器 B 的 UER 为 0.1,则这意味着 A 捕获了 B 未捕获的 50 个唯一事件,B 捕获了 A 未捕获的 10 个唯一事件。总共,A 捕获了 90 个事件,B 捕获了 50 个事件。

**图 4. WDSys 和 ftrace 在 100 次应用程序运行中的独特事件率 (UER)。**

![图 4](articles/a73/images/a73-004.png)

完整性结果:图 4 显示了每次应用程序运行的两个跟踪器的完整性指标。完整 的结果在附录 A.4 中提供。 WDSys 的 UER 范围为 31.81% 至 46.37%,而 ftrace 的 UER 仅达到 1.94% 至 15.68% 之间。 WDSys 的平均 UER 为 37.75%,标准差 为 2.92%。相比之下,ftrace 的平均 UER 为 4.27%,标准差为 1.94%。我们可以 清楚地看到 WDSys 优于 ftrace,因为 WDSys 系统地观察到更多独特的事件。具 体来说,WDSys 平均捕获的事件比 ftrace 多 33.48% (37.75-4.27)。

5.4 RQ3:Binder 案例研究

下面,我们将介绍一个使用 WDBind 方法重建与 Android 框架方法调用相关的 B inder 事务的案例研究。

基于SuSi [51],我们选择了十种安全相关行为的框架方法用于我们的案例研 究,涵盖不同的类别。这些例子

[Source page 18]

**表 4. Binder 案例研究。**

## Class Method Parameters

ISms sendTextFor Subscriber [2, null, null, "057623690820", "", "ABC", ..., 0x5c27edfc88bdfc8b] ITelephony getDeviceIdsForUid [10180] ITelephony isEmergencyNumber ["123456789", 1]

IPackageM. getPackageInfo ["com.google.android.apps.turbo", 512, 0] IPackageM. getApplicationInfo ["com.google.android.dialer", 268436480, 0] IPackageM. getPackageUid ["com.google.android.gms", 0, 0] IPackageM. getInstallerPackage Name "com.google.android.apps.messaging"

IActivityM. checkPermissionFor Device ["android.permission.READ_CALL_LOG", 23376, 10180, 0]

INotificationM. cancelNotification WithTag ["com.google.android.youtube", "com.google.android.youtube", null, 1005, 0] IAccountM. getAccountsAsUser ["com.google", 0, "com.google.android.gms"]

IPC 调用和我们(缩写)生成的审核记录如表 1 所示。 4.通过手动与手机上的不 同应用程序交互来收集相应的痕迹,包括消息、电话和YouTube应用程序。这些 方法很重要,因为它们揭示了与电话呼叫(ITelephony 类)相关的敏感信息以及 有关已安装应用程序的信息,包括有关其使用模式的数据,例如权限使用 (IPack ageManager.*)。应用程序枚举哪些帐户 (IAccountManager.getAccountsAsUser) 或 清除哪些通知应用程序 (INotificationManager) 的可观察性是我们的方法捕获的相 关事件。特别是考虑到我们潜在的规避应用程序的动机示例(第 3 节),WOOT droid 可以检查此类调用是否通过使用本机代码来规避,并且对于依赖 API 调用 跟踪的常见方法不可见。查看 checkPermissionForDevice 跟踪示例,我们可以观 察到 Phone 应用程序请求了 READ_CALL_LOG 权限(如 pid 23376 和 uid 10180 所示)。从 isEmergencyNumber 调用中,我们可以正确识别出拨打的电话号码是 123456789。

SMS 发送示例:回到我们的激励示例(第 3 节),当应用程序通过 ISms.sendTe xtForSubscriber 执行 SMS 发送时,我们观察图 5 的审计记录。有关此 Binder 事 务缓冲区的完整详细信息,请参阅附录 A.3。我们看到 WDBind 正确地重构了 i nt、boolean 和 long 等基本数据类型。此外,它在读取地块数据时处理平面 Bind er 对象,例如 PendingIntent。待处理意图是

[Source page 19]

WOOTdroid 19

作为 BINDER_TYPE_HANDLE 传递并通过 writeTypedObject() 写入。此外,WD Bind 可以正确识别并处理本例中出现的结果空标记,同时识别其他接口(例如 I Binder),这些接口是通过 writeStrongBinder() 直接编写的,无需任何标记。

**图 5. WDBind 为 SMS 发送生成的审核记录。该记录包括调用进程标识、解析的方法名称 和类型化参数**

![图 5](articles/a73/images/a73-005.png)

## 6 讨论与结论

6.1 讨论

内核优势作为设计原则:WOOTdroid 演示了在 ioctl 边界捕获 Binder 事务提供了 与用户空间挂钩相当的语义重建,而没有这些挂钩引入的逃避表面。无论它们是 如何构建的,包裹字节都必须通过内核,这使得该方法本质上对应用程序级反检 测具有鲁棒性,即使 Android 恶意软件中的规避技术变得更加复杂,这一属性仍 然保持不变。

eBPF 在 Android 上的实际可行性:我们将 eAudit 移植到 Android 的经验表明, 虽然名义上支持 eBPF,但需要大量针对 Android 的特定工作来解决缺失的每个 系统调用跟踪点、有限的 BPF 加载程序类型、MTE 地址屏蔽以及缺乏标准用户 空间工具(例如 BCC)的问题。虽然验证程序堆栈限制等一般 eBPF 挑战也适用 ,但这些 Android 特定限制的组合使得部署自定义 eBPF 程序比在桌面 Linux 上 困难得多。这些障碍对安全研究人员来说是一个实际障碍。我们希望发布我们的 解决方案能够降低未来 Android eBPF 工具的障碍。完整性指标和残余事件丢失 :UER 结果显示,在所有测试的应用程序中,WDSys 始终捕获比 ftrace 更多的 独特事件,且方差较低,验证了 eAudit 针对移动环境的设计。然而,ftrace 的非 零 UER(平均 4.27%)表明 WDSys 也错过了一些事件,这一点值得注意,因为 底层方法 eAudit 是专门为最大限度地减少事件丢失而设计的。我们的完整性实 验装置可用于示踪剂评估和设计的进一步研究。

签名表覆盖率和可维护性:因为我们的方法映射是通过 Java 反射直接从设备中 提取的,所以它会自动

[Source page 20]

20 Althaus et al.

适配任何Android版本,无需AOSP源码访问。但签名表仅涵盖AIDL定义的通过 系统服务暴露的接口;特定于供应商或动态注册的接口留待将来工作。

WDSys 和 WDBind 的互补性:我们的两个模块解决了现有审核中的正交差距: WDSys 确保系统调用记录完整,而 WDBind 确保其在语义上有意义。据我们所 知,WOOTdroid 生成的交错审核日志是第一个在未修改的 Android 上结合这两 个属性的日志。

6.2 局限性和未来的工作

需要 root:在当前的 Android 设备上,部署 eBPF 程序需要 root 用户访问权限, 而默认情况下通常不可用。 Magisk [42] 等工具可用于获取各种设备的 root 权限 。将来,Android 系统可以提供部署必要的 eBPF 跟踪脚本的能力,作为标准跟 踪实用程序的一部分。

复杂参数类型:WDBind 目前的实现仅限于使用原始数据类型、字符串以及 Bin der 事务的包裹数据中的一些初始更复杂的 Binder 类型来重构方法调用参数。它 不会进一步解析这些引用,不会处理带有文件描述符或指针的 Binder 对象,并 且不会处理事务回复。尽管原始类型和对更复杂的 Binder 类型的基本支持已经 涵盖了广泛的有用方法调用,如我们的案例研究所示,但我们打算在系统的未 来迭代中包含此类功能。

Binder 完整性和性能:如最初所述,我们仅提供了重建安全相关行为的端到端 案例研究,包括我们的激励示例。虽然与基于用户空间的 frida 跟踪方法进行公 平比较既困难又不简单,但我们已经准备好将其他此类 Binder 跟踪方法集成到 我们的工作流程中。因此,对 WDBind 重建的完整性和性能开销的完整系统评 估留待未来的工作。

6.3 结论

我们强调了 Android 上现有系统审核方法的常见局限性。特别是,流行的系统调 用跟踪器往往会在负载下丢失事件,而 Android 特定的解决方案依赖于易于检测 和规避的用户空间挂钩。通过 WOOTdroid,我们展示了可以从未修改设备上的 内核挂钩收集与安全相关的语义信息。我们的贡献可以帮助调查规避应用程序 的行为,但也可以作为实时入侵检测和响应系统的基础。

致谢。这项研究工作得到了德国研究基金会 (DFG) 的支持,拨款号为 251805230 (GRK 2 050) 和国家应用网络安全研究中心 ATHENE。 ATHENE 由德国联邦研究、技术和空间 部以及黑森州科学和研究、艺术和文化部联合资助。

[Source page 21]

WOOTdroid 21

## 参考

[1] K. A. Talha 等人。 “APK Auditor:基于权限的Android恶意软件检测系统” 。 en.见:数字调查 13(2015 年 6 月),第 1-14 页。 issn:17422876。doi:10 .1016/j.diin.2015.01.001。 [2] A. Mahindru 和 A. Sangal。 “FSDroid:一种使用 机器学习技术检测 Android 恶意软件的特征选择技术”。见:多媒体工具和应 用程序 80.9 (2021),第 13271–13323 页。国际刊号:1380-7501。 doi:10.1007/ s11042-020-10367-w。 PMID:33462535。 [3] A. Mahindru 等人。 “PermDroid 是使用建议的特征选择方法和机器学习技术开发的用于 Android 恶意软件检测 的框架”。 en.见:《科学报告》14.1(2024 年 5 月 10 日),第 14 页。 10724 。ISSN:2045-2322。 DOI:10.1038/s41598-024-60982-y。 [4] D. Kshirsagar 和 P. Agrawal。 “Android恶意软件检测特征选择方法的研究”。见:《信息与优 化科学杂志》43.8(2022 年 11 月 17 日),第 2111-2120 页。国际刊号:0252-2667。 DOI:10.1080/02522667.2022.2133218。 [5] R. Mayrhofer 等人。 “Andr oid 平台安全模型”。在:ACM 翻译。私人。安全。 24.3 (2021), 19:1–19:35。 doi:10.1145/3448609。网址:https://doi.org/10.1145/3448609。 [6]G.S.通凯。 “Android 权限:演变、攻击和最佳实践”。见:IEEE 安全和隐私 22.6(2024 年 11 月 1 日),第 40-49 页。国际刊号:1540-7993。 doi:10.1109/MSEC.202 4.3461629。 [7] P.阿恩茨。 Android 威胁急剧上升,移动恶意软件自年初以来 猛增 151%。 en.恶意软件字节。 2025 年 6 月 30 日。网址:htt ps://www.malwar ebytes.com/blog/news/2025/06/android-threats-rise-sharply-with-mobile-malware-ju mping-by-151-since-start-of-year(于 09/09/2025 访问)。 [8] R. Sekar 等人。 “e AUDIT:快速、可扩展且可部署的审计数据收集系统”。见:2024 年 IEEE 安 全与隐私研讨会 (SP)。美国加利福尼亚州洛斯阿拉米托斯:IEEE 计算机协会, 2024 年 5 月,第 90-90 页。 doi:10.1109/SP54263.2024.00087。 [9] M. A. Inam 等人。 “SoK:历史是一个巨大的预警系统:审计系统入侵的来源”。见:第 44 届 IEEE 安全与隐私研讨会,SP 2023,美国加利福尼亚州旧金山,2023 年 5 月 21-25 日。IEEE,2023,第 2620-2638 页。土井:10。 1109/SP46215。 2023 年。 10179405。

[10] Auditd(8):审核守护进程 - Linux 手册页。网址:https://linux.die。 net/man/8/ auditd(于 2026 年 4 月 17 日访问)。 [11] M.戈登等人。 ClearScope:移动设备上透明计算的全栈起源图生成。最终 技术报告 AFRL-RY-WP-TR-2020-0013。 DTIC 登记号:AD1103275。空军研 究实验室,传感器局,俄亥俄州赖特-帕特森空军基地,2020 年 7 月。网址: https://apps.dtic.mil/sti/itations/ AD1103275。

[Source page 22]

22 Althaus et al.

[12] Foundryzero/Binder-Trace。 Foundry Zero,2025 年 9 月 17 日。url:https://gi thub.com/foundryzero/binder-trace(于 09/19/2025 访问)。 [13] Y.阿格曼和D.亨 德勒。 “BPFroid:强大的实时 Android 恶意软件检测框架”。见:CoRR abs/21 05.14344 (2021)。 arXiv:2105.14344。 [14] K. Tam 等人。 “CopperDroid:Andr oid 恶意软件行为的自动重构”。见:第 22 届年度网络和分布式系统安全研讨 会,NDSS 2015,美国加利福尼亚州圣地亚哥,2015 年 2 月 8-11 日。互联网协 会,2015 年。 [15] A. Ruggia 等。 “揭开面纱:Android 规避恶意软件的全面分 析”。见:第 19 届 ACM 亚洲计算机和通信安全会议论文集。亚洲 CCS '24。美 国纽约州纽约市:计算机协会,2024 年 7 月 1 日,第 383-398 页。国际标准书 号:979-8-4007-0482-6。土井:10。 1145 / 3634737 。 3637658。[16]T.沃伦。主 要的 Windows BSOD 问题影响银行、航空公司和电视广播公司。 https://www.边 缘。 com / 2024 / 7 / 19 / 24201717 / windows - bsod - 人群罢工 - 中断 - 问题。 202 4 年 7 月。(访问日期:2025 年 10 月 20 日)。 [17] 不再有蓝色星期五。 https:/ /www.brendangregg.com/blog/2024-07-22/no-more-blue-fridays.html。 (访问日期 :2025 年 10 月 20 日)。 [18] J.莱文。高级用户的观点。第二版。卷。 1.Androi d 内部结构。新泽西州:Technologeeks Press,2021。isbn:978-0-9910555-4-8。 [19] J.莱文。开发者的观点。卷。 2. Android 内部结构。新泽西州:Technologee ks Press,2022。isbn:978-0-9910555-4-8。 [20] N.Husted 等人。 “Android 起源 :诊断设备故障”。见:第五届起源理论与实践研讨会,TaPP’13,美国伊利 诺伊州伦巴第,2013 年 4 月 2-3 日。作者:A. Meliou 和 V. Tannen。 USENIX 协会,2013 年。[21] W. Enck 等人。 “TaintDroid:一种用于智能手机实时隐私 监控的信息流跟踪系统”。在:社区。 ACM 57.3 (2014),第 99–106 页。 doi: 10.1145/2494522。网址:https://doi.org/10。 1145/2494522。 [22] 孙先生等。 “ TaintART:适用于 Android 运行时的实用多级信息流跟踪系统”。载于:2016 年 ACM SIGSAC 计算机和通信安全会议记录,奥地利维也纳,2016 年 10 月 24-28 日。作者:E. R. Weippl 等人。 ACM,2016 年,第 331-342 页。号码:10.11 45/2976749.2978343。网址:https://doi.org/10.1145/2976749.2978343。 [23] R.惠 特万。谷歌将 Android 开发私有化,并将继续开源发布。 https://arstechnica.com/ gadgets/2025/03/google-makes-android-development-private-will-continue-open-sourc e-releases/。 2025 年 3 月。(访问日期:2025 年 11 月 12 日)。

[Source page 23]

WOOTdroid 23

[24] F. Z. Ltd. Binder 跟踪第 2 部分 - 提取和解析数据。 htt ps://foundryzero.co.uk/2022/11 /14/binder-tracing-part-2.html。 2022 年 11 月。(访问日期:2025 年 11 月 12 日)。 [25] 空。空洛/Btrace。 2025 年 10 月 14 日。网址:https://github。 com/null-luo/btrace(于 10 /16/2025 访问)。 [26] D. Nisi 等人。 “探索基于系统调用的 Android 应用程序语义重构 ”。见:第 22 届攻击、入侵与防御研究国际研讨会,RAID 2019,中国北京市朝阳区, 2019 年 9 月 23-25 日。USENIX Association,2019,第 517-531 页。 [27] N. Alexopoulos 等。 SliceDroid:从内核跟踪重建 Android 应用程序 I/O 行为。 Zenodo,2025 年 8 月。 doi:10.5281/zenodo.16745322。 [28] A.阿纳库洛夫等人。选择你的战士:乌兹别克斯坦 Android 短信窃取者演变的新阶段。 IB组。 2025 年 12 月 19 日。网址:https://www.gro up-ib.com/blog/mobile-malware-uzbekistan/(访问日期:2026 年 4 月 13 日)。 [29] A.鲁 贾等人。 “Android 原生代码的黑暗面”。见:ACM 隐私与安全交易 28.2(2025 年 2 月),13:1–13:33。 doi:10.1145/3712308。网址:https://doi.org/10.1145/3712308。 [30] L.柯克。 “超越 Java:用纯本机代码混淆 Android 应用程序”。见:士兵安全会议 (Tro opers23)。幻灯片可在 https://troopers.de/downloads/troopers23/TR23_BeyondJava.pdf 获取 ;概念验证代码位于 https://github.com/LaurieWired/AndroidPurelyNative_- Troopers23。 德国海德堡,2023 年 6 月。网址:https://troopers。 de/troopers23/talks/qm7nnk/(于 202 6 年 4 月 13 日访问)。 [31] M.斯通。 “解压加壳的解包器:逆向 Android 反分析本机 库”。见:第 28 届病毒通报国际会议论文集 (VB2018)。加拿大蒙特利尔:Virus Bulleti n Ltd.,2018 年 10 月。网址:https://www.病毒公告。 com / uploads / pdf / magazine/2018 /VB2018-Stone.pdf(于2026年4月13日访问)。 [32] Binder.c - Android 代码搜索。 url: ht tps://cs.安卓 。 com / android/kernel/superproject/+/common-android-mainline:common/ driv ers/android/binder.c;l=5647?q=binder_ioctl_write_read&sq= (于 2026 年 4 月 17 日访问过) 。 [33] 使用 eBPF 扩展内核。 Android 开源项目。网址:htt ps://source.android.com/docs/ core/architecture/kernel/bpf(于 04/17/2026 访问)。 [34] 构建像素内核。 Android 开源项 目。网址:https://source.android.com/docs/setup/build/building-pixel-kernels(于 04/17/202 6 访问)。 [35] Iovisor/密件抄送。 IO Visor 项目,2026 年 4 月 16 日。url:https://githu b。 com/iovisor/bcc(于 2026 年 4 月 17 日访问)。

[Source page 24]

24 Althaus et al.

[36] Facebook 实验/扩展 Android 工具。元实验,2026 年 4 月 10 日。网址:https ://github.com/facebookexperimental/ExtendedAnd roidTools(访问日期:2026 年 4 月 17 日)。 [37] 乔尔.乔拉格内尔/阿德布. 2026 年 1 月 1 日。网址:https://githu b.com/joelagne l/adeb(于 04/17/2026 访问)。 [38] 胃术.田恩/Eadb。 2026 年 4 月 10 日。网址:https://github.com/tiann/eadb(访问日期:2026 年 4 月 17 日)。 [39] BPF 环形缓冲区 — Linux 内核文档。网址:https://www.kernel.org/doc/html/n ext/bpf/ringbuf.html(于 2026 年 4 月 17 日访问)。 [40] Arm 内存标记扩展 (MTE ) | Android NDK。 Android 开发人员。网址:https://developer.android.com/ndk/gui des/arm-mte(于 2026 年 4 月 17 日访问)。 [41] Arm 内存标记扩展。 Android 开 源项目。 url: https:// 来源 .安卓 。 com / docs / security / test / memory - safety/arm-mte(于 2026 年 4 月 17 日访问)。 [42] 吴杰。 Topjohnwu/Magisk。 2026 年 4 月 17 日。网址:https://github.com/topjohnwu/Magisk(于 04/17/2026 访问)。 [4 3] J.郑等人。 “重新思考交互式移动系统的流程管理”。载于:第 30 届移动计 算和网络国际年会论文集,ACM MobiCom 2024,美国华盛顿特区,2024 年 11 月 18-22 日。作者:W. Shi 等人。 ACM,2024 年,第 215–229 页。号码:10.11 45/3636534.3649357。 [44] Y.林等人。 “用镜子窥视:通过非特权缓存侧通道破 坏 Android 应用程序沙箱的完整性”。见:第 33 届 USENIX 安全研讨会,USE NIX Security 2024,美国宾夕法尼亚州费城,2024 年 8 月 14-16 日。作者:D. Ba lzarotti 和 W. Xu。 USENIX 协会,2024 年。url:https://www.使用尼克斯。 org/c onference/usenixsecurity24/presentation/lin-yan.org/conference/usenixsecurity24/prese ntation/lin-yan. [45] Geekbench 6 - 跨平台基准测试。网址:https://www.geekbenc h.com/(访问日期:2026 年 4 月 17 日)。 [46]D.T.米兰。 Dtmilano/AndroidView Client。 2026 年 4 月 13 日。网址:https://github.com/dtmilano/AndroidViewClient (于 04/17/2026 访问)。 [47] UI/应用程序练习器 Monkey | Android Studio。安 卓开发者。网址:https://developer.android.com/studio/test/other-testing-tools/monke y(于 2026 年 4 月 17 日访问)。 [48] F.奥拉诺。 Facundoolano/Google-Play-Scra per。 2026 年 4 月 15 日。 url: https://github 。 com / facundoolano / google - play -scraper(于 2026 年 4 月 17 日访问)。 [49] EFForg/Apkeep。电子前沿基金会,2 026 年 4 月 16 日。网址:https://github.com/EFForg/apkeep(访问日期:2026 年 4 月 17 日)。 [50] 构建多个 APK | Android Studio。安卓开发者。网址:https://de veloper.android.com/build/configure-apk-splits(于 04/17/2026 访问)。

[Source page 25]

WOOTdroid 25

[51] S. Rasthofer 等人。 “一种用于对 Android 源和接收器进行分类和分类的机 器学习方法”。见:第 21 届年度网络和分布式系统安全研讨会,NDSS 2014, 美国加利福尼亚州圣地亚哥,2014 年 2 月 23-26 日。互联网协会,2014 年。网 址:https://www.ndss-symposium.org/ndss2014/machine-learning-approach-classifyin g-and-categorizing-android-sources-and-sinks。

## 附录

A.1 背景:Android 沙箱和语义差距问题

Android 上的资源通过多种机制进行分离,Google 将其称为应用程序沙箱6。其 中一种机制是基于用户 ID 的自主访问控制。因此,基于进程和文件权限的简单 用户分离,每个应用程序都被分配了一个唯一的用户 ID,这样应用程序就无法 相互交互并且具有有限的访问权限。此外,另一种名为 SELinux 的机制强制执 行强制访问控制,以进一步将系统与应用程序以及跨用户边界的应用程序隔离 。 SELinux 以特殊模式运行,任何未明确允许的操作都会被拒绝。

这种沙箱范式催生了 Android 系统的另一个特点。由于应用程序与系统以及 彼此之间严格隔离,因此它们只能通过其他更特权的应用程序或专门提供的系 统接口使用某些功能并获取某些信息。为了促进沙盒应用程序之间的信息交换 和通信,Android (a) 运行不同的服务管理器,对位置等信息具有更高的访问权限 。应用程序需要相互通信并与此类管理器通信,以利用其他应用程序活动或通 过专门提供的 IPC 和 RPC 机制访问特权系统信息。 (b) 此外,Android 还为常见 活动和任务提供高级 API,例如网络或访问用户的信息数据库。

因此,应用程序活动的语义保持在较高级别,并且不会传递到较低的系统调 用级别。换句话说,监视系统调用仅捕获标准进程的标准活动,这些标准进程 实际上替代其他应用程序执行这些活动。活动的根依赖关系以及它们的意图和 上下文在系统级别仍然是隐藏的,这被称为语义差距问题[26]。

A.2 方法:WDBind 事件记录

下面,我们提供有关 WDBind 跟踪的 Binder 事务事件的事件记录属性的详细信 息。

6 https://source.android.com/docs/security/app-sandbox

[Source page 26]

**表 5. 每个 Binder 事务获取和记录的信息,其中“记录的”属性被传递到用户空间,而“ 获取的”属性仅在内核空间中处理。**

## Category Attributes Logged Attributes Obtained

Process ts, pid, uid gid, comm ioctl fd, cmd, arg Binder write read write_size, read_size, binder_cmd Binder transaction code, target flags, data_size handle, sender pid, offset_-size Parcel details interface (token), (method) code, method name, recon-structed parameters Raw data (transaction) buffer

A.3 评估:粘合剂案例研究:附加材料

下面,我们提供所研究的 SMS 发送事务的完整缓冲区:

raw_buffer: 00 00 00 80 | ff ff ff ff # header 54 53 59 53 # header 23 00 00 00 # 接口令牌长度 63 00 6f 00 | 6d 00 2e 00 # 起始接口令牌 str 61 00 6e 00 | 64 0 0 72 00 6f 00 69 00 | 64 00 2e 00 69 00 6e 00 | 74 00 65 00 72 00 6e 00 | 61 00 6c 00 2e 00 74 00 | 65 00 6c 00 65 00 70 00 | 68 00 6f 00 6e 00 79 00 | 2e 00 4 9 00 53 00 6d 00 | 73 00 00 00 # 结束接口令牌 str 02 00 00 00 # arg1: int subId = 2 ff ff ff ff # arg2: Str CallingPackage = null ff ff ff ff # arg3: CallingAttributio nTag=null 0c 00 00 00 # arg4: (len 12) 30 00 35 00 | 37 00 36 00 # arg4: destAd dr = "057623690820" 32 00 33 00 | 36 00 39 00 # arg4 30 00 38 00 | 32 00 30 0 0 # arg4 00 00 00 00 # arg4 00 00 00 00 | 00 00 00 00 # arg5: scAddr = "" (len 0 ) 03 00 00 00 # arg6: (len 3) 41 00 42 00 | 43 00 00 00 # arg6: 字符串文本 = "A BC" # arg7: PendingIntent sentIntent

[Source page 27]

WOOTdroid 27

01 00 00 00 # arg7:非空标记 85 2a 68 73 # arg7:fbo 类型 13 00 00 00 # arg 7:fbo 标志 77 00 00 00 | 00 00 00 00 # arg7:fbo 句柄 00 00 00 00 | 00 00 00 00 # arg7: fbo cookie 0c 00 00 00 # arg7: fbo 稳定性页脚 00 00 00 00 # arg 8: P.I. DeliveryIntent = null 01 00 00 00 # arg9: bool persist... = true 5c 27 ed fc | 88 bd fc 8b #arg10: 长消息Id

A.4 评估:完全完整性结果

下面,我们提供了针对用于我们评估的前 100 个 Google Play 商店应用数据集中 的所有应用程序计算的完整性指标。

[Source page 28]

**表 6. 数据集的完整完整性结果(上)。**

# Category App Package FT WD

1 Auto & Vehicles de.kba.ikfz 3.65 37.72 2 Productivity com.openai.chatgpt GPlay Err. 3 Auto & Vehicles de.fahrzeugschein.app 5.08 40.78 4 Shopping com.einnovation.temu 3.45 46.37 5 Social com.instagram.android 4.46 40.37 6 Video Players & Editors com.lemon.lvoverseas 11.85 39.16 7 Social com.zhiliaoapp.musically 7.81 39.55 8 Libraries & Demo com.governikus.ausweisapp2 2.83 40.66 9 Shopping de.cellular.ottohybrid 3.5 34.88 10 Communication com.whatsapp 3.41 37.45 11 Productivity de.dhl.paket 5.12 35.34 12 Communication org.telegram.messenger Decode Err. 13 Entertainment com.ss.android.ugc.tiktok.pro 7.93 38.21 14 Shopping de.payback.client.android GPlay Err. 15 Productivity pdf.pdfreader.viewer.editor.free 3.85 33.13 16 Medical shop.shop_apotheke.com.shopapotheke 3.6 36.19 17 Productivity com.google.android.apps.bard 2.88 32.86 18 Business jump.readpdf.com GPlay Err. 19 Finance com.google.android.apps.walletnfcrel 3.14 33.53 20 Communication com.snapchat.android 3.9 38.73 21 Tools com.google.android.apps.authenticator2 4.58 38.26 22 Art & Design com.canva.editor 4.9 33.38 23 Medical fr.doctolib.www 5.37 43.8 24 Food & Drink de.edeka.genuss 3.19 35.22 25 Shopping com.lidl.eci.lidlplus 3.72 36.11 26 Shopping fr.vinted 3.13 35.74 27 Shopping com.myklarnamobile 3.15 40.76 28 Tools com.gamma.scan 1.84 38.09 29 Tools app.jumpjumpvpn.jumpjumpvpn 2.9 38.66 30 Lifestyle com.pinterest 3.42 37.05 31 Entertainment com.newleaf.app.android.victor 3.11 38.37 32 Shopping com.zzkko 3.43 36.18 33 Social com.newsclapper.video 4.84 40.6 34 Finance com.paypal.android.p2pmobile 3.56 41.84 35 Finance com.starfinanz.mobile.android.pushtan Monkey Err. 36 Shopping de.idealo.android 4.57 38.0 37 Shopping de.fabrik19.globus 3.86 35.44 38 Productivity com.teacapps.barcodescanner GPlay Err. 39 Education com.duolingo 3.29 37.66 40 Tools com.sec.android.easyMover 3.57 38.11 41 Shopping com.ebay.kleinanzeigen 5.78 39.08 42 Communication com.whatsapp.w4b 3.81 34.76 43 Food & Drink de.rewe.app.mobile 2.9 37.11 44 Entertainment de.prosiebensat1digital.seventv 4.84 37.91 45 Finance de.check24.check24 2.91 34.49 46 Finance com.starfinanz.smob.android.sfinanzstatus 2.94 41.4 47 Maps & Navigation com.ubercab 3.99 38.97 48 Productivity ai.x.grok GPlay Err. 49 Productivity com.nect.app.prod 3.9 40.18 50 Shopping com.kaufland.Kaufland 9.72 36.55

[Source page 29]

**表 7. 数据集的完整完整性结果(底部)。**

51 Entertainment com.amazon.avod.thirdpartyclient 3.53 38.48 52 Shopping com.valuephone.vpnetto 5.34 40.72 53 Lifestyle de.rossmann.app.android 4.28 37.64 54 Shopping com.amazon.mShop.android.shopping 3.45 37.47 55 Productivity com.adobe.reader 4.26 39.79 56 Food & Drink com.app.tgtg 4.06 36.64 57 Tools com.google.android.apps.translate 3.88 37.52 58 Shopping com.alibaba.aliexpresshd 4.37 38.81 59 Business com.microsoft.teams 3.39 33.14 60 Business com.azure.authenticator 3.94 37.05 61 Shopping de.dm.meindm.android 5.84 36.75 62 Social com.facebook.katana 5.23 40.77 63 Productivity com.pdfviewer.prodoc 3.69 35.89 64 Productivity com.alldocumentexplor.ade 4.53 34.78 65 Tools com.cleanertool.box 3.22 33.93 66 Social com.instagram.barcelona 4.72 40.46 67 Communication com.imo.android.imoim 5.48 36.96 68 Communication de.telekom.android.customercenter 2.54 41.0 69 Education com.solocode.anton 15.68 34.6 70 Entertainment de.rtli.tvnow 3.12 32.32 71 Entertainment com.netflix.mediaclient Decode Err. 72 Communication com.facebook.orca 4.47 44.32 73 Communication com.discord 3.44 39.78 74 Tools com.scannerreader.qrcode.creatorfree 3.31 31.81 75 Health & Fitness de.aoksystems.amg 3.2 34.59 76 Shopping com.ingka.ikea.app 3.43 38.55 77 Productivity open.chat.gpt.aichat.bot.free.app 2.77 31.91 78 Business reader.pdfreader.com GPlay Err. 79 Communication org.mozilla.firefox 3.37 44.98 80 Business us.zoom.videomeetings 2.94 38.42 81 Shopping com.ebay.mobile 4.56 37.01 82 Shopping com.nintendo.znej 3.99 37.1 83 Lifestyle com.point4more.ios.tak.user.prod GPlay Err. 84 Travel & Local net.easypark.android 3.99 37.53 85 Shopping com.bonial.kaufda 4.92 34.59 86 Communication org.thoughtcrime.securesms 2.77 37.17 87 Shopping at.helloagain.muellerde 4.06 42.19 88 Music & Audio com.spotify.music 3.74 36.64 89 Shopping com.action.consumerapp 6.55 38.37 90 Entertainment com.storymatrix.drama GPlay Err. 91 Shopping com.media.markt 4.43 41.54 92 Communication com.truecaller 4.21 35.59 93 Finance de.deutschepost.postident GPlay Err. 94 Finance de.fiduciagad.securego.vr Monkey Err. 95 Entertainment com.dramawave.app 3.08 40.8 96 Entertainment com.disney.disneyplus 4.66 36.47 97 Entertainment tv.twitch.android.app 2.92 37.5 98 News & Magazines com.twitter.android 3.66 38.84 99 Business drive.readpdf.com GPlay Err. 100 Music & Audio com.suno.android GPlay Err.
