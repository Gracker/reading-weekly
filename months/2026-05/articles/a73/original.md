
[Source page 1]

## WOOTdroid: Whole-system Online On-device Tracing for Android

Simon Althaus1, Nikolaos Alexopoulos2, Max Mühlhäuser1, Christian Reuter1, and Ephraim Zimmer1

1 Technical University of Darmstadt, Darmstadt, Germany {althaus,reuter,zimmer}@peasec.tu-darmstadt.de, max@tk.tu-darmstadt.de 2 Athens University of Economics and Business, Athens, Greece alexopoulos@aueb.gr

Abstract. System auditing on Android faces two problems. First, ex-isting syscall tracers lose events under load, silently overwriting entries faster than a user space reader can drain them. Second, security-relevant application behavior is mediated through Binder, Android’s kernel IPC mechanism, and is therefore hidden from the syscall layer. The Binder parcels that the kernel does see carry no method names or typed ar-guments, a disconnect between low-level events and high-level behavior known as the semantic gap. Existing approaches address the semantic gap either by modifying the Android platform, making them difficult to adjust to OS updates, or by instrumenting the traced application in user space, which sophisticated adversaries can evade by bypassing the instrumented framework APIs. We present WOOTdroid, a design and prototype for on-device tracing on stock Android that addresses both problems without OS modification or application instrumentation. WDSys, an eBPF port of eAudit-style syscall auditing, runs on current Android with at most 3.6% Geekbench overhead and traces 33% more syscalls than ftrace. WDBind captures Binder parcels in the kernel and decodes them out-of-process against a framework signature table extracted via Java reflection. We demonstrate WOOTdroid on Pixel 9 devices running Android 16 with an end-to-end case study reconstructing ten security-relevant Binder transactions.

## 1 Introduction

Major steps have been taken to improve the security of the Android platform in the last fifteen years. A significant strand of research has focused on mal-ware detection [1, 2, 3, 4], in order to detect and remove potentially harmful applications (apps) from app stores before they can be installed on user devices. Android’s permission model has progressively improved [5, 6], offering more fine-grained configuration options, thus reducing the adverse effects of malicious or curious apps that make it into user devices. Furthermore, Android’s application sandbox has progressively offered stricter isolation between apps [5], e.g., via Linux kernel security modules (SELinux) and seccomp, mitigating the impact

## arXiv:2604.27830v1 [cs.CR] 30 Apr 2026

[Source page 2]

2 Althaus et al.

of exploitable vulnerabilities in any given app. Despite this significant progress in security mechanisms, history has shown that adversaries can still successfully compromise Android devices [7], bypassing all existing protections.

System auditing is the primary method for mitigating such attacks, either via live detection and response, or via post-mortem analysis. For non-mobile devices, e.g., desktop or cloud systems, recent research has shown how logging and analyzing (via provenance tracking) system calls (syscalls) and other system-proximal functions can facilitate powerful threat mitigation mechanisms [8, 9]. While Android shares some commonalities with Linux-based non-mobile devices, the peculiarities of mobile devices and the challenges that come with adapting such an auditing approach for Android have to be addressed: (1) Limited system resources – Common desktop or cloud-based approaches, like the Linux Audit System (auditd) [10], heavily rely on large storage space and high computing power. Limited availability of both aspects reduces either the overall system performance and responsiveness while monitoring, or the efficacy of the auditing and tracing approaches themselves due to a significant loss of monitoring events. (2) The semantic gap problem – Android’s sandboxed architecture prevents apps from directly utilizing kernel functionalities and system resources, which would be monitorable on the kernel-level. Instead, apps are forced to heavily utilize Android’s uniquely provided Inter-Process Communication (IPC) mechanism called Binder in order to employ functionalities and resources from other apps and specialized system processes. This IPC mechanism conceals the semantics of app operations and keeps them unobservable from the kernel-level [8].

Due to these challenges, auditing specifically for mobile devices has received considerably less attention. While approaches, such as Clearscope [11], have been shown to be highly effective in intrusion detection tasks, they have critical design limitations. Most importantly, they require extensive manual modifications to the OS, making them especially difficult to adjust to OS updates and other device models, resulting in them being quickly outdated and undeployable on modern devices. Other less invasive approaches [12, 13], rely on user-space instrumentation of application programming interface (API) calls to overcome the semantic gap problem, making them detectable and evadable by reasonably capable attackers who can completely circumvent them (see our motivational example in Section 3).

To overcome these limitations, we present an adaptable design, called WOOT-droid, that can efficiently trace system events in Android without requiring system modifications nor user space instrumentation of APIs calls, while enabling accurate common analysis via sufficient semantic information. Our design con-sists of two modules: WOOTdroid-Syscall (WDSys) to efficiently trace syscalls, and WOOTdroid-Binder (WDBind) to extract relevant information from Binder transactions and reconstruct the semantics of API calls. Both modules rely on extended Berkeley Packet Filter (eBPF) to transparently trace events and extract relevant data fields without requiring modifications to the operating system. To efficiently trace syscalls, we adapt recent advances in efficient auditing for Linux hosts (eAudit [8]) to the Android domain. To reconstruct the semantics of app behaviors, we build on Binder analysis techniques from the malware

[Source page 3]

WOOTdroid 3

analysis domain that rely on Virtual Machine Introspection or modifications to the Android kernel [14, 15], and adapt them to work on unmodified devices via eBPF. Contributions. Our main contributions are the following: WDSys: We demonstrate that eAudit-style syscall auditing can be ported to stock Android devices. We identify and work around the Android-specific eBPF challenges that have prevented this class of tools from running on recent Android versions, and we show that the resulting tracer imposes at most 3.6% overhead on Geekbench while outperforming related work on syscall-trace completeness across the top 100 Google Play apps. WDBind: We demonstrate that application behavior semantics can be recovered without modifying the OS or instrumenting the traced application. WDBind captures Binder transaction buffers in the kernel at the syscall entry point with eBPF, and performs method-name resolution and typed-argument decoding using a framework method signature table extracted ahead of time via Java reflection. The vantage point, i.e., kernel capture of the finished parcel overcomes limitations of prior user space hooking approaches, as we illustrate in Section 3. We present an end-to-end case study reconstructing ten security-relevant behaviors, including the SMS send of our motivating example.

## 2 Background and Related Work

## 2.1 Background

Extended Berkeley Packet Filter: The extended Berkeley Packet Filter (eBPF) is an instruction set architecture that enables programs to run sandboxed in a privileged context, for example, the operating system (OS) kernel. Such eBPF programs can be attached to specific events, called hook points. When an application (or system) passes these hook points, the eBPF program is invoked. Tracepoints are out-of-the-box stable hook points that are guaranteed to remain in newer kernels. The more customizable kprobes and uprobes allow defining hooks in almost any kernel or application instructions, with the drawback of requiring rebuilding the affected applications or the whole kernel. Additionally, defining kprobes and uprobes is somewhat unstable, because the function names and instructions they are defined for are not guaranteed to remain consistent across application and kernel updates. In more detail, an eBPF program is a restricted C program which is compiled to eBPF bytecode. The bytecode is then attached to its hook point using the bpf syscall. Writing of eBPF programs is made easier through libraries like BPF Compiler Collection (BCC) that support a variety of small and carefully designed helper functions to ease eBPF development while maintaining the stability of eBPF programs. An important aspect of eBPF is the verifier, which validates each program before attaching it to its hook point. This verifier assures that eBPF programs are safe to run and do not crash. In contrast to the classical programming of, for example, kernel drivers or modules, this significantly improves the stability of new kernel functionalities [16, 17]. Binder

[Source page 4]

4 Althaus et al.

IPC: In Android, IPCs and Remote Procedure Calls (RPCs) are facilitated by a mechanism called Binder in a client-server fashion. As an example, the LocationManager provides access to information from the LocationManager-Service as a service to other apps. To advertise which activities and services an app or manager provides and which parameters are expected when invoked, the service usually is defined and described by the Android Interface Definition Language (AIDL). The exchange of messages for requesting a service and de-livering the response is invoked by a specific ioctl syscall and handled by the Binder driver. The communication is split up into transactions with transaction codes to indicate the method being called. Binder’s tasks include locating the service process, delivering serialized (marshaled) messages from one process to the other using an BINDER_WRITE_READ ioctl syscall, and also delivering objects like file descriptors. Furthermore, Binder also provides information about the sender identity (Process Identifier (PID) and User Identifier (UID)) and death notifications, i.e., to indicate that a process has terminated. Objects are serialized and deserialized as Parcel objects for transport via Binder transactions [18, 19].

eAudit: We adapt a state-of-the-art eBPF-based tracing approach from the domain of x86 Linux hosts called eAudit [8] for use in Android devices. Capturing of syscalls in eAudit is done by the data capturing kernel component eCap, while two user space components perform the logging (eLog) and parsing (eParse) tasks. eCap attaches tracepoints to trace typical provenance syscalls. For syscalls generally, the entry and exit can be traced separately with different hooks. The former provides arguments, while the latter provides the respective return value. eCap additionally utilizes a very compact data encoding format that encodes events into one byte and reduces granularity when logging timestamps. For capturing, per-CPU buffers (message caches) are used and once filled up, events are stored into a special eBPF data structure called ring buffers, which allows passing them on to eLog for subsequent processing, releasing resources for eCap’s capturing tasks. This buffer design and additionally tuning of runtime parameters of eCap makes it highly performant and minimizes the time window, which could be used by malicious processes to tamper with the data captured by eAudit. Additionally, in eAudit syscalls are prioritized based on their relevance for exploits and privilege escalation.

## 2.2 Related Work

Existing approaches for runtime auditing on Android devices either require extensive OS modifications, making them quickly and severely outdated and impractical, or are based on user-space instrumentation within the sandboxed vicinity of the very apps and targets, that are being monitored, making them detectable and evadable. In the remainder of this section, we provide more details on related approaches. Auditing and Provenance Tracking on real smartphones: The few provenance tracking approaches that exist for Android, either rely on significant modifications of the Android system or have a significant impact on the overall

[Source page 5]

WOOTdroid 5

system performance. Auditd of the Linux Audit System has been ported to Android by Husted et al. [20] as AuditDAndroid, which, in addition to the need of modifying the Android system, still inherits auditd’s general performance problem [8] and does not capture sufficient semantic information. ClearScope [11] is a byte-level provenance tracking approach developed for DARPA by MIT researchers, incorporating and improving taint tracking approaches [21, 22] to capture very detailed execution traces. However, ClearScope heavily instruments the whole system, including modifications to the Android system, and relies on external servers to handle provenance storage. binder-trace [12] is a tool specifically tailored to capture and parse Binder events. However, it relies on instrumenting Android apps and injecting custom function code into these apps in user space using the dynamic instrumentation toolkit Frida, thus making it detectable and evadable. Additionally, starting with Android 16, the availability of AOSP source code is uncertain [23], which breaks the way structures of captured Binder events are determined [24]. Indeed, while development is quite active, the last Android version for which required struct definitions are provided is Android 14. BPFRoid [13] is one of the few eBPF-based tracing approaches for Android. eBPF is used to trace Android API calls, native library calls, syscalls and kernel functions. However, for tracing Android API functions, uprobes are used (userspace instrumentation), which makes it detectable and evadable by applications under investigation. Additionally, the parameters of API calls are not traced, which reduces important information captured. It has been shown that the tracing of BPFRoid incurs significant data loss and runtime overhead, especially under load [8]. Finally, btrace [25] is a sparsely documented tool that traces binder transactions by hooking a kprobe into binder_transaction. However, it only parses the buffer to determine the interface token and method name, not considering method call parameters.

Semantic Reconstruction: CopperDroid [14] reconstructs Android app be-havior based on syscalls. Syscalls are recorded using Virtual Machine Intro-spection (VMI), limiting the applicability of this approach to emulators only. Additionally, CopperDroid needs an off-device Oracle that receives encoded An-droid Binder, i.e., IPC and RPC, communication data and method signature to derive decoded parameters and encased semantics. This off-device Oracle prevents the online on-device tracing and analysis of apps while they are running. Despite its limitations, techniques employed in CopperDroid to parse Binder buffers are used by WOOTdroid, adapted to run in eBPF. Nisi et al. [26] investigated how to derive higher-level API utilization on Android just by tracing low-level syscalls, addressing parts of the semantic gap problem. However, the authors discovered significant challenges and obstacles. Additionally, Android Binder events have not been considered. SliceDroid, proposed by Alexopoulos et al. [27], investigates the possibilities of reconstructing the semantics and behavior of apps from tracing kernel events. This work shows that only coarse-grained information can be reconstructed (e.g. which device was accessed) without considering the internals of Android’s IPC.

[Source page 6]

6 Althaus et al.

## 3 Motivating Example

To make the challenges concrete and to illustrate why both of WOOTdroid’s contributions are necessary, we consider a recurring task in Android auditing and provenance tracking: producing a faithful record of an SMS send performed by an application on the device. SMS has been a frequent target of malicious and privacy-invasive behavior on Android, ranging from premium-rate toll fraud to the exfiltration of authentication codes intercepted from the notification channel [28, 29]. A useful audit record for such behavior should identify which application sent a message, to which destination address, and with which content, in a form suitable for subsequent analysis. We use this task to expose two shortcomings of existing tracing approaches that WOOTdroid addresses, and we return to it as a case study in Sect. 5.

**Fig. 1. Two paths for sending an SMS via Binder and three instrumentation vantage points. Left: a benign app uses the Android SDK, passing through the framework and libbinder. Right: an evasive app constructs the parcel in native code [30] and calls ioctl directly, bypassing the framework. Both paths produce identical bytes at the ioctl boundary. BPFroid’s [13] eBPF uprobes on framework API methods and binder-trace’s [12] Frida hooks in libbinder instrument the left path only and are absent on the right. WDBind captures both paths at the kernel boundary.**

![Fig. 1](articles/a73/images/a73-001.png)

The semantic gap at the syscall layer: A syscall-only tracer, such as a port of auditd or a straightforward application of ftrace, observes an SMS send as a sequence of generic operations—an ioctl(BINDER_WRITE_READ) on a file descriptor pointing to /dev/binder, preceded and followed by unrelated reads and writes. None of these events carries the destination number, the message body, or the name of the Android API being invoked; the payload is a

[Source page 7]

WOOTdroid 7

binary Parcel buffer whose layout is determined by the Android framework’s ISms.sendTextForSubscriber interface description, not by any information visible in the syscall arguments. Existing work addresses this semantic gap in one of several ways, each with a limitation WOOTdroid aims to avoid. ClearScope [11] is implemented as a custom build of the Android operating system, both a modified runtime and an instrumented copy of the platform code, and is therefore not deployable on a stock smartphone, which precludes the use case WOOTdroid targets. CopperDroid [14] relies on Virtual Machine Introspection and decodes parcels off-device in a separate oracle, precluding on-device online analysis. SliceDroid [27] recovers only coarse-grained information such as which device node was accessed, without identifying the invoked method or its arguments. Binder-trace [12] and BPFroid [13] rely on userspace instrumentation of the target application with Frida and eBPF uprobes respectively.

The latter two approaches, in particular, are fragile in the presence of an application that is aware of being traced. To illustrate the problem, consider the example of Fig. 1. A hypothetical Android application is distributed through a third-party store as a PDF reader. Its outer Application Package (APK) contains only benign rendering code and defeats static scanning; the behavior of interest is delivered post-install as a native shared library, a dropper ar-chitecture that recent threat-intelligence reporting identifies as the dominant delivery pattern for SMS-abusing Android malware observed in 2025 [28]. The payload performs anti-instrumentation checks on startup and terminates if Frida, Xposed, or common userland hooking frameworks are detected, a technique documented in the WeddingCake packer observed in thousands of Chamois-family samples [31] and common in contemporary Android crypters [29]. When such an application eventually sends an SMS, it does so through a code path chosen specifically to avoid user space instrumentation: rather than calling android.telephony.SmsManager, which would route through framework.jar, JNI, and libbinder.so, the native library opens /dev/binder directly, mar-shals the parcel for ISms.sendTextForSubscriber in its own address space, and issues ioctl(BINDER_WRITE_READ) with a hand-constructed transaction. This technique has been publicly demonstrated with proof-of-concept code that rewrites an Android application entirely in native code and invokes Android framework services through direct Binder transactions rather than through libbinder [30]; it requires no privileges beyond those of an ordinary app. A Frida-based tracer such as binder-trace observes nothing in this scenario, for two independent reasons: the process does not link libbinder and therefore exposes no hook points in that library, and the anti-instrumentation check terminates the payload if Frida is attached at all. Similarly, a uprobe-based tracer such as BPFroid also observes nothing, as the application does not utilize the APIs of the Android framework.

We emphasize that this scenario is hypothetical; we have not evaluated WOOTdroid against a specific evasive sample. It is included to make explicit a limitation of user space-instrumenting tracers that applies in principle to any application aware of its environment. The broader design point is that on-device,

[Source page 8]

8 Althaus et al.

semantically complete reconstruction of Binder transactions should not depend on instrumentation that the traced application can reach. WOOTdroid observes the parcel as the kernel copies it on transaction delivery, a vantage point below any user space hook.

Event loss in syscall tracing: The second shortcoming is independent of the semantic gap and affects the syscall channel directly. The operations that commonly surround a Binder transaction in a realistic audit scenario, i.e. the openat that materializes a payload, the connect or sendto that reaches a remote endpoint, are syscalls whose arguments are meaningful at the kernel level, provided the tracer delivers them reliably. In practice, tracing pipelines based on ftrace rely on per-CPU ring buffers drained by a user space reader, and when events are produced faster than the reader can drain them, older entries are silently overwritten. For auditing this is a correctness concern rather than a performance concern: a single missed connect breaks the causal chain from a suspicious payload fetch to its destination. Sekar et al. [8] demonstrate this limitation on Linux hosts and propose an eBPF-based tracer that substantially reduces event loss under load. Whether a similar approach is viable on Android, given the platform’s restrictions on eBPF and its different workload characteristics, is an open question that WOOTdroid answers in the affirmative.

What a complete audit record requires: An audit system aiming to capture the SMS scenario faithfully must therefore address both shortcomings simultaneously. It must observe the Binder transaction at a vantage point where the parcel is available and decode it semantically, so that the record names the API being invoked and its arguments. It must also observe the surrounding syscall activity without dropping events under load, so that the record is complete. Existing approaches address at most one of these requirements: user space Binder tracers recover semantics but leave the syscall channel to separate, unreliable tooling; syscall-based provenance systems recover the syscall channel but stop at the Binder ioctl. WOOTdroid combines both, at the kernel level and without user space instrumentation of target apps, which is the central claim of this paper and the basis for the design we present in Sect. 4.

## 4 Approach: WOOTdroid

WOOTdroid comprises a user-space component for trace configuration and col-lecting the necessary method mappings, and two eBPF components that jointly implement the main tracing logic, as shown in Fig. 2. In the following, we present more details on our approach. Specifically, we present WDSys, the syscall logging component (Sect. 4.1), and WDBind, which parses Binder transactions and re-constructs IPC calls including their parameters (Sect. 4.2). In the end, we cover details of our implementation (Sect. 4.3).

[Source page 9]

**Fig. 2. Architecture of WOOTdroid. Applications run unmodified. Two eBPF pro-grams in the kernel (WDSys and WDBind) attach to the raw_syscalls tracepoint and emit events through a perf ring buffer to a separate userspace consumer process. The consumer formats syscall log entries (WDSys) and resolves method names and typed arguments for captured Binder transactions (WDBind), using a signature table extracted ahead of time via Java reflection. The resulting audit log interleaves syscall-level events with semantically decoded Binder calls.**

![Fig. 2](articles/a73/images/a73-002.png)

## 4.1 System call Tracing (WDSys)

WDSys adapts the state-of-the-art eAudit approach (see Sect. 2.1) for use in An-droid devices. Adapting eAudit to Android is not trivial, as it requires overcoming several challenges, described below.

**Table 1. Comparison of syscalls traced (a) by both eAudit [8, Table 1] on x86_64 architectures and WDSys on arm64 architectures, (b) only with x86_64/eAudit but not arm64/WDSys, and (c) only with arm64/WDSys but not x86_64/eAudit.**

accept accept4 bind chdir chmod clone clone3 close creat dup dup2 dup3 execve execveat exit exit_group fchdir fchmod fchmodat fcntl finit_module fork ftruncate getpeername init_module kill link linkat mkdir mkdirat mknod mknodat mmap mprotect open openat pipe pipe2 pread pread64 preadv preadv2 ptrace pwrite pwrite64 pwritev pwritev2 read readv recvfrom recvmmsg recvmsg rename renameat renameat2 rmdir sendmmsg sendmsg sendto setfsgid setfsuid setgid setregid setresgid setresuid setreuid setuid socket socketpair splice symlink symlinkat tee tgkill tkill truncate unlink unlinkat vfork vmsplice write writev

Tracepoint Availability: Individual syscall tracepoints are unavailable on recent Android OS smartphones.3 Therefore, WOOTdroid uses the raw sys_-enter and sys_exit tracepoints of the group raw_syscalls. Modifications to eCap were made such that specific operations per syscall are executed based on switching between the syscall id of sys_enter for the enter of syscalls and sys_exit upon the return of syscalls. Additionally, structs for each of the syscalls were designed in order to be able to utilize the functionalities of the rest of eCap without heavy modification.

3 We specifically tested Google Pixel 7 and 9.

[Source page 10]

10 Althaus et al.

Complexity: Since using raw syscall tracepoints increases the complexity of the eBPF program, we additionally had to split tracing logic across multiple programs, chained via tail calls, in order to circumvent stack limitations of the eBPF verifier. To achieve this, we created a program array with entries to link to individual programs. We cross-compiled eAudit for Android using Extended Android Tools, which required some additional modifications. For example some imports caused errors on Android—instead we hard coded constants.

Architectural Differences: Architectural difference between desktop x86_64 and mobile arm64, meant that we needed to trace different syscalls than eAudit did for desktop. Tab. 1 shows the list of traced syscalls and the architectural differences. While eAudit for desktop x86_64 traces 814 syscalls, WDSys for mobile arm64 only needs to trace 64 syscalls, since 19 syscalls being traced on x86_64 are not available on arm64. Instead two additional newer syscalls are added and traced, resulting in a total of 64 syscalls being traced by WDSys.

## 4.2 Binder Tracing (WDBind)

In order to overcome the semantic gap problem commonly encountered when solely relying on syscall logs, our approach additionally parses the ioctl syscall buffer contents to record Binder transaction details. Our approach adapts to eBPF and integrates into the eAudit design, established Binder tracing and parsing logic [12, 14, 25], facilitating practical on-device API invocation reconstruction without user space instrumentation. An overview of how WDBind works is shown in Fig. 3. 0 Beforehand, we obtain a method signature table extracted using Java reflection directly from the Android framework. 1 WDBind attaches an eBPF tracepoint to capture syscalls. 2 We parse and filter syscalls to only consider ioctl syscalls with the BINDER_WRITE_READ command code. 3 Through multiple structures we extract the contained Binder parcels, interface token, and method code for Binder transactions as indicated by the BC_TRANSACTION Binder command. Data on these transactions is passed from the eBPF program in kernel space to the WOOTdroid user space consumer, which consumes the events for further processing. 4 Subsequently, The WOOTdroid consumer resolves the interface and code of transaction events to a typed signature containing information about the arguments of the specific API call, by consulting the previously extracted signature table. 5 Finally, we are able to parse the parcel bytes using the previous information on argument types. In the following, we provide more details on each step.

0 Offline Method Mapping: In order to understand buffer content, we need a way to gather information about the specific method called and its parameters. Similar to btrace [25], we extract a Java signature table from codes to method names offline from the device for all possible classes and interfaces. Additionally, we derive details about the parameters per methods. In particular, we use a

4 eAudit actually reports only 80 syscalls being traced in Table 1 [8]. This is likely because eAudit also traces the fcntl syscall, but only dup operations are considered.

[Source page 11]

**Fig. 3. Overview of WDBind with Binder transaction parsing of SMS send example.**

![Fig. 3](articles/a73/images/a73-003.png)

companion app that is run offline before any tracing to dump this table. At the same time, we obtain a list of such classes by enumerating running system services on the device in question. Specifically, using Java reflection, we obtain the specific $Stub class for a interface in question. We iterate over the declared fields of the class, whereby the index corresponds to the code argument contained in Binder transactions. We find the corresponding method names of each index by using BinderTransaction-NameResolver’s getMethodName() and match them with the actual method of the class. Once we found it, we can then enumerate the arguments and their types of the method using getParameterTypes() and build the Java signature table.

1 Tracepoint & 2 Filter: In order to capture Binder transactions, our eBPF program in the kernel first captures ioctl syscalls by tracing the eBPF raw_syscalls tracepoint and filtering out all other occurring syscalls. The workflow is based upon the mechanisms employed by the Android system to parse Binder transactions as performed by binder_ioctl_write_read() [32], but following this in eBPF. This means, we are mainly interested in tracing the BINDER_WRITE_READ command code (see Sect. 2.1).

3 Parcel Extract: For each such encountered ioctl, our eBPF program parses the write of the binder_write_read structure passed as argument to the syscall. Following that, we iterate over commands contained in the buffers. Here we focus on BC_TRANSACTION commands. Following each command in the buffer is their associated data content. We are especially interested in BC_TRANSACTION commands, for which associated data is provided as a binder_transaction_-data structure. This structure in turn also contains a buffer containing different Binder objects, In the most common case of BC_TRANSACTION, the buffer contains

[Source page 12]

12 Althaus et al.

a parcel expressing a method call. The beginning of the buffer contains 12 bytes of header information that we skip while parsing, followed by the length of the interface token (4 bytes), a string of the interface token (16 bytes) and parameters of the method call. In other cases, this might include arbitrary flat binder objects that we further parse. After successful capturing of Binder transactions in eBPF kernel space, these events are passed to the WOOTdroid user space consumer.

4 Method Lookup: For each Binder transaction event, the WD consumer in user space receives the interface token, code and buffer content. For a full list of our event record see Appendix A.2. Using the token and code, we can fetch the corresponding method signature from the mapping of the initial offline step, thus obtaining method name, and details about the parameters including types.

5 Typed Decode: Subsequently, this information enables us to parse the remainder of the Parcel’s data and obtain complete information on a specific Binder transaction. We iteratively parse each parameter depending on its data type and advancing our pointer on the buffer by each type’s size: Primitives, i.e., int, boolean, double, or long are simply read according to their size (4 or 8 bytes). java.lang.String are handled according to Parcel.writeString(), meaning WDBind reads the prefixed length first, followed by a UTF-16LE encoded string, a null terminator, and padding. More complex, flat Binder objects are correctly recognized and their data contained in the Parcel parsed. We employ a simple heuristic to differentiate between objects like IBinder written via writeStrongBinder() vs. objects like PendingIntent written via writeTypedObject(). The latter necessitates an additional check beforehand for a nullness marker, to indicate whether an object will follow or simply a null value was passed. An example for such a transaction being captured and parsed by WOOTdroid is provided in Fig. 3. Benefits: In general, we make sure to adjust for potential byte alignment after each parameter. Usually parsing of parcel data would be guided by the offset buffer contained in the transaction, however, due to complexity limitations with eBPF, as later described, we opted for our proposed approach. While we do recognize and parse primitive and flat Binder objects, we do not follow file descriptor or pointer references and do not resolve higher levels of indirection currently. However, in contrast to related works, we do so without relying on an external Oracle like CopperDroid [14] does. Additionally, we also do not rely on previously generated structs generated from the Android source code like [12], but instead obtain the ground truth directly from the device in question.

## 4.3 Implementation Details

Extended Berkeley Packet Filter on Android: Since Android is based on Linux, it supports and uses eBPF [33], for example, for the networking daemon (netd), power estimate calculation based on CPU statistics and GPU memory profiling. However, the function range out of the box is limited since access to eBPF is heavily restricted using SELinux and Android’s BPF loader, the types of eBPF programs are limited, user space tooling is missing, and deployment

[Source page 13]

WOOTdroid 13

is difficult while passing device integrity checks by Google. Especially older smartphones, Android versions, and corresponding kernel versions lack basic features necessary to easily and efficiently run eBPF programs. Using efficient perf ring buffers in WOOTdroid necessitates a rather new kernel version as this feature is only supported since Linux 5.8 kernel. This means that at minimum Google Pixel 6 [34] is required, since previous Pixels only support up to kernel 4.19 officially. To run eBPF programs, we use the BCC [35] Python library. To set up an environment on Android, we utilize the "Extended Android Tools"[36] which provide capabilities to cross-compile common Linux tools for Android, including BCC and Python. Alternative approaches [37, 38] also exist and work by deploying a chroot-like environment on top of the normal Android Debug Bridge (adb) shell. eBPF Features: In order to fulfill eBPF complexity requirements for WDBind, we make use of tail calls, hash maps, and the perf ring buffer: We again split functionality across multiple chained tail calls to reset stack limitations. We save encountered results and addresses into hash maps for subsequent processing across tail calls. We use a perf ring buffer [39] to output events back to our user space event consumer. Additionally, buffer reads are split up in chunks for larger reads, meaning multiple eBPF events might be passed to the user space, where they are stitched together again. Memory Access: Starting with Android 13, supported smartphones like Google’s Pixel 8 [40] and newer will use Arm Memory Tagging Extension (MTE) [41] to protect against memory safety bugs. As such, user space memory read operations with eBPF on recent Android versions require a sparsely documented workaround in order to be able to access user memory correctly. Because WDBind needs to read user space memory for extracting parcel data, for such addresses a bitwise AND with 0xffffffffff is calculated. Deployment and Rooting: Tracing with eBPF commonly requires privileged access, which is why the smartphones used for evaluation are using stock An-droid with the only exception of being rooted, meaning the boot partition was modified using Magisk[42] in order to provide the common su binary to access superuser privileges. Alternative solutions exist like pre-loading the eBPF code of our approach into the system eBPF startup programs [33]. But these would require either a modification of the Android system or a custom kernel with particular configuration options. Adding our approach to the Android system and automatically loading it upon boot is possible and would be the ideal and preferred solution. However, this is only realistically and transparently feasible, and has been done already, in the role of a phone manufacturer that can sign the system images correctly [43].

## 5 Evaluation

We stipulate the following research question, which will be answered through the evaluation of our approach:

[Source page 14]

14 Althaus et al.

RQ1 What performance impact does our tracing with WDSys have on the mobile system in comparison to other approaches? (Sect. 5.2) RQ2 How complete is the information we are able to trace with WDSys in comparison to other approaches? (Sect. 5.3) RQ3 Can WDBind reconstruct security-relevant application behaviors? (Sect. 5.4)

**Table 2. Overview of evaluation experiments.**

## RQ Approach App under Test

RQ1: Performance A1 WDSys vs. A2 ftrace Geekbench RQ2: Completeness A1 WDSys & A2 ftrace Top 100 GPlay Apps RQ3: Case Study WDBind Whole-system

## 5.1 Overview and Setup

To bridge the semantic gap problem, WOOTdroid enables two-fold trace collection, capturing syscall logs and Binder transactions logs, by running WDSys and WDBind. We compare WDSys results with the equivalent syscall approach from related works, namely the general-purpose Linux-specific approach for syscall tracing called ftrace, to answer RQ1 and RQ2, while providing a case study on WDBind’s reconstruction capabilities. We exclude BPFroid [13] and AuditDOnAndroid [20] since we were not able to run them on recent Android versions. In summary, Tab. 2 shows an overview of experiments we run for evaluating our WOOTdroid approach. We run experiments on two Google Pixel 9 smartphones, running Android 16, rooted using Magisk.5 We automate the execution of applications depending on their use case, as described in the following sections for RQ1 and RQ2 each. Further details on the deployment of eBPF were already covered in Sect. 4.3. Workflow: To run our evaluation, we created a framework that enables automa-tion and reproducibility:

1. Device Setup: flashing different Android stock images for Pixel smartphone, rooting these with Magisk. 2. Approach Setup: creation of executable archives for BCC and eAudit for Android using cross-compilation and necessary modifications. 3. Tracers: Automation for setup, configuration, execution, and log fetching. 4. Applications: Support the gathering and execution of different kinds of application and instrumentation strategies.

5 For the reason why rooting is necessary in our setting and what is needed to avoid it, please refer to the end of Sect. 4.3.

[Source page 15]

WOOTdroid 15

5. Experiments: Scripting and configuration for the execution of different experiments, entailing a set of tracers, a set of applications and automated app interaction. 6. Scenarios: (a) Executing common performance benchmark apps, capturing metrics and evaluation thereof. (b) Executing apps from the Google Play store with automated app interaction, and behavior analysis by investigating differences in completeness of tracer logs.

## 5.2 RQ1: Performance

To validate our requirements and answer our research questions, we run multiple experiments to measure performance impact of the logging approaches. We define performance impact by measuring system performance as judged by benchmarks and comparing this baseline to executions with specific logging approaches enabled. Performance Benchmarks: Similar to the work of Lin et al. [44], we run the Geekbench suite [45] to measure CPU performance and repeat experiments ten times to produce reliable results. Benchmarks execution is automated using AndroidViewClient [46]. Geekbench includes scores for single-core and multi-core performance, and GPU performance scores. Higher scores mean better performance.

**Table 3. Tracing overhead of WDSys and ftrace (Geekbench6 scores).**

## Bench. Baseline Tracer w/Tracing Overhead

Single Core 1487.2 A1 WDSys 1433 3.6% 1487.2 A2 ftrace 1399.1 5.9%

Multi Core 3651.4 A1 WDSys 3618 0.9% 3651.4 A2 ftrace 3545.6 2.9%

Performance Results: Tab. 3 summarizes the benchmark results of our baseline, WDSys, and the compared approach ftrace. Tracing with WDSys incurs only minimal runtime overhead of 3.6% and 0.9% on Geekbench6. In comparison, ftrace has a slightly higher overhead of 5.9% and 2.9%. Therefore, WDSys is 2-2.3% more efficient in terms of performance than ftrace. While we also measured the impact of tracing on the GPU benchmarks, we do not report them in further details, since the overhead is negligible, making up at most 0.5% difference in scores. This is to be expected since tracing is typically performed using the processor and not utilizing the GPU.

## 5.3 RQ2: Completeness

We showcase the utility of understanding application behavior by investigating the execution of multiple Android applications. Here, we compare the completeness of

[Source page 16]

16 Althaus et al.

produced logs of different approaches to ours. For this, we run logging approaches on the same device in parallel to capture the same behavior. We create a dataset of the most used 100 applications from the Google Play store and run each app while stimulating interaction using Android’s UI/Application Exerciser Monkey [47], injecting 1000 inputs at an interval of 500ms. While we acknowledge that its use does not provide complete coverage of apps behavior, similar to other works [26], we select Monkey for this purpose, since high coverage of apps behavior is not relevant to the goals of this study.

App Dataset: To create our dataset, we first query the Google Play store for the top 100 free apps across all categories using google-play-scraper [48]. We then download the APKs of these apps from the Google Play store using apkeep [49]. Here, also split APKs [50] are considered and downloaded. This is necessary because APKs of applications nowadays are usually split in order to reduce their size and create specific configurations for different device configurations, i.e., screen density, architecture, or Application Binary Interface (ABI). For an overview of the applications contained in our dataset, refer to Appendix A.4.

Execution: To evaluate the completeness of our syscall (audit) tracing, we activate tracing of the two syscall auditing approaches A1 WDSys and A2 ftrace in parallel. Since they trace the whole-system, we make sure to ignore relevant pids related to the other tracer execution. We do so by first starting A2 to obtain its pids, then starting A1 and passing A2’s pids to ignore, and finally update A2 to ignore A1’s pids as well. To cover a wide range of executions, we execute each app of our GPlay dataset with Monkey. Each application run produces two logs of A1 and A2 respectively. We compare both logs for each application run and investigate the completeness of contained syscall events in both.

Log Normalization: Before we can compare events between the two tracers, we need to normalize both logs into a common format. Of particular note is the timestamp of syscall events, since WDSys uses absolute timestamps and ftrace uses timestamps relative to the boot time. Because ftrace logs syscall enter and exit events separately and WDSys logs them jointly, we combine matching enter-exit events. Further normalization steps included additional pre-processing like filtering tracers’ pids and harmonizing data representations.

Event Matching: Since unique identifiers for syscall events are not available from the tracers’ logs, we apply an algorithm to match syscall events between the two tracers. Matching of events is performed by matching the tgid or pid, syscall id and syscall arguments, as follows: For each syscall event in A2’s log (ftrace), we look for a matching event with the same syscall and pid in A1’s log (WDSys) that has not yet been matched. Based on the specific syscall, we then compare and look for the first event where the remaining arguments of the particular syscall match. We only consider the time frame where both tracers are actively logging since they are started sequentially, as described previously. For calculating the initial timestamp offset between the two tracers, we look for the first matching mmap syscall following an execve syscall. Additionally, we ignore clone syscalls since there is no way to distinctively match them.

[Source page 17]

WOOTdroid 17

Completeness Metric: Once matching of events is completed, we gather statistics about the completeness of both tracers, by comparing the matching and non-matching events of the tracers with each other. Of particular interest is the ratio of unique events of one tracer in comparison to all observed events of both tracers. We define this unique event rate (UER) in percentage as our completeness metric to evaluate the performance of WDSys since it expresses how much more one tracer is able to capture compared to the other. Consider an example of a total of 100 events captured by both tracers (union). If tracer A has a UER of 0.5 and tracer B has a UER of 0.1, this means that A captured 50 unique events that B did not capture and B captured 10 unique events that A did not capture. In total, A captured 90 events and B captured 50 events.

**Fig. 4. Unique event rates (UER) of WDSys and ftrace across 100 application runs.**

![Fig. 4](articles/a73/images/a73-004.png)

Completeness Results: Fig. 4 shows the completeness metric of both tracers for each application run. Complete results are provided in Appendix A.4. UER for WDSys ranges from 31.81% to 46.37%, while ftrace only achieves a UER between 1.94% and 15.68%. The mean UER for WDSys is 37.75% with a standard deviation of 2.92%. In contrast, the mean UER of ftrace is 4.27% with a standard deviation of 1.94%. We can clearly see that WDSys outperforms ftrace, since WDSys systematically observes significantly more unique events. Specifically, WDSys on average captures 33.48% (37.75-4.27) more events than ftrace.

## 5.4 RQ3: Binder Case Study

In the following, we present a case study on the reconstruction of Binder transac-tions pertaining to Android framework method calls using our WDBind approach.

Based on SuSi [51], we selected ten framework methods of security-relevant behaviors for our case study, covering different categories. These examples of

[Source page 18]

18 Althaus et al.

**Table 4. Binder Case Study.**

## Class Method Parameters

ISms sendTextFor Subscriber [2, null, null, "057623690820", "", "ABC", ..., 0x5c27edfc88bdfc8b] ITelephony getDeviceIdsForUid [10180] ITelephony isEmergencyNumber ["123456789", 1]

IPackageM. getPackageInfo ["com.google.android.apps.turbo", 512, 0] IPackageM. getApplicationInfo ["com.google.android.dialer", 268436480, 0] IPackageM. getPackageUid ["com.google.android.gms", 0, 0] IPackageM. getInstallerPackage Name "com.google.android.apps.messaging"

IActivityM. checkPermissionFor Device ["android.permission.READ_CALL_LOG", 23376, 10180, 0]

INotificationM. cancelNotification WithTag ["com.google.android.youtube", "com.google.android.youtube", null, 1005, 0] IAccountM. getAccountsAsUser ["com.google", 0, "com.google.android.gms"]

IPC calls and our (abbreviated) produced audit record are shown in Tab. 4. The corresponding traces were collected by manually interacting with different apps on the phone, including the Messages, Phone, and YouTube app. These methods are important because they reveal sensitive information related to phone calls (ITelephony class) and information about installed apps including data on their usage patterns like permission use (IPackageManager.*). Observability into which accounts an app enumerates (IAccountManager.getAccountsAsUser) or which notification apps clear (INotificationManager) are relevant events our approach captures. Especially considering our motivational example of a potential evasive app (Sect. 3), WOOTdroid enables checking whether such calls are circumvented by using native code and not visible to common approaches relying on API call tracing. Looking at the checkPermissionForDevice trace example, we can observe that READ_CALL_LOG permission was requested by the Phone app (as indicated by pid 23376 and uid 10180). From the isEmergencyNumber call we can correctly identify that the phone number 123456789 was called. SMS Send Example: Coming back to our motivating example (Sect. 3), when an application performs an SMS send via ISms.sendTextForSubscriber, we observe the audit record of Fig. 5. For the full details on the buffer of this Binder transaction, refer to Appendix A.3. We see that WDBind correctly reconstructs primitive data types like int, boolean, and long. Additionally, it handles flat Binder objects like PendingIntent when reading the parcel data. PendingIntent is

[Source page 19]

WOOTdroid 19

passed as BINDER_TYPE_HANDLE and written via writeTypedObject(). Also, WDBind correctly recognizes and handles the resulting nullness marker present in this case, while recognizing other interfaces like IBinder that are written directly via writeStrongBinder() without any markers.

**Fig. 5. Audit record produced by WDBind for an SMS send. The record includes the calling process identity, the resolved method name and typed arguments**

![Fig. 5](articles/a73/images/a73-005.png)

## 6 Discussion and Conclusion

## 6.1 Discussion

Kernel vantage point as a design principle: WOOTdroid demonstrates that capturing Binder transactions at the ioctl boundary provides semantic reconstruction comparable to user-space hooking, without the evasion surface those hooks introduce. The parcel bytes must pass through the kernel regardless of how they were constructed, making the approach inherently robust to application-level anti-instrumentation, a property that holds even as evasion techniques in Android malware grow more sophisticated. Practical viability of eBPF on Android: Our experience porting eAudit to Android reveals that while eBPF is nominally supported, significant Android-specific effort is needed to work around missing per-syscall tracepoints, limited BPF loader program types, MTE address masking, and the absence of standard user-space tooling such as BCC. While general eBPF challenges like verifier stack limits also apply, the combination of these Android-specific restrictions makes deploying custom eBPF programs considerably harder than on desktop Linux. These obstacles represent a practical barrier for security researchers. We hope that publishing our solution lowers this barrier for future Android eBPF tooling. Completeness metric and residual event loss: The UER results show WDSys consistently captures substantially more unique events than ftrace across all tested apps, with low variance, validating eAudit’s design for mobile environ-ments. However, ftrace’s non-zero UER (mean 4.27%) indicates that WDSys also misses some events, which is noteworthy given that the underlying approach eAu-dit is specifically designed to minimize event loss. Our completeness experiment setup can be used for further research on tracer evaluation and design. Signature table coverage and maintainability: Because our method map-ping is extracted via Java reflection directly from the device, it automatically

[Source page 20]

20 Althaus et al.

adapts to any Android version without requiring AOSP source access. However, the signature table only covers AIDL-defined interfaces exposed through system services; vendor-specific or dynamically registered interfaces are left for future work. Complementarity of WDSys and WDBind: Our two modules address orthogonal gaps in existing auditing: WDSys ensures the syscall record is complete, while WDBind ensures it is semantically meaningful. The interleaved audit log WOOTdroid produces is, to our knowledge, the first to combine both properties on unmodified Android.

## 6.2 Limitations and Future Work

Requires root: On current Android devices, root user access is required to deploy eBPF programs, which is usually not available by default. Tools such as Magisk [42] can be used to root a wide range of devices. In the future, the ability to deploy the necessary eBPF tracing scripts could be offered by the Android system, as part of standard tracing utilities. Complex parameter types: The current implementation of WDBind is limited to reconstructing method call parameters with primitive data types, Strings and some initial more complex Binder types in parcel data of Binder transactions. It does not resolve these references further, does not handle Binder objects with file descriptors or pointers, and does not handle transaction replies. Although primitive types and rudimentary support for more complex Binder types already cover a wide range of useful method calls, as shown in our case study, we intend to include such functionality in future iterations of the system. Binder completeness and performance: As stated initially, we only provided an end-to-end case study of reconstruction security-relevant behaviors, including our motivating example. While a fair comparison with user space-based frida tracing approaches is difficult and not straightforward, we already prepared the integration of other such Binder tracing approaches into our workflow. A full systematic evaluation of the completeness and performance overhead of WDBind reconstruction is, therefore, left as future work.

## 6.3 Conclusion

We highlighted common limitations of existing system auditing approaches on Android. In particular, popular syscall tracers tend to lose events under load and Android-specific solutions rely on userspace hooks that are easy to detect and evade. With WOOTdroid, we showed that security-relevant semantic information can be collected from kernel hooks on unmodified devices. Our contributions can assist investigations into evasive apps behavior, but can also serve as the basis for live intrusion detection and response systems.

Acknowledgments. This research work was supported by the German Research Foundation (DFG) under grant number 251805230 (GRK 2050) and the National Research Center for Applied Cybersecurity ATHENE. ATHENE is funded jointly by the German Federal Ministry of Research, Technology and Space and the Hessian Ministry of Science and Research, Arts and Culture.

[Source page 21]

WOOTdroid 21

## References

[1] K. A. Talha et al. “APK Auditor: Permission-based Android Malware Detection System”. en. In: Digital Investigation 13 (June 2015), pp. 1–14. issn: 17422876. doi: 10.1016/j.diin.2015.01.001. [2] A. Mahindru and A. Sangal. “FSDroid:- A Feature Selection Technique to Detect Malware from Android Using Machine Learning Techniques”. In: Multimedia Tools and Applications 80.9 (2021), pp. 13271–13323. issn: 1380-7501. doi: 10.1007/s11042-020-10367-w. PMID: 33462535. [3] A. Mahindru et al. “PermDroid a Framework Developed Using Proposed Feature Selection Approach and Machine Learning Techniques for An-droid Malware Detection”. en. In: Scientific Reports 14.1 (May 10, 2024), p. 10724. issn: 2045-2322. doi: 10.1038/s41598-024-60982-y. [4] D. Kshirsagar and P. Agrawal. “A Study of Feature Selection Methods for Android Malware Detection”. In: Journal of Information and Opti-mization Sciences 43.8 (Nov. 17, 2022), pp. 2111–2120. issn: 0252-2667. doi: 10.1080/02522667.2022.2133218. [5] R. Mayrhofer et al. “The Android Platform Security Model”. In: ACM Trans. Priv. Secur. 24.3 (2021), 19:1–19:35. doi: 10.1145/3448609. url: https://doi.org/10.1145/3448609. [6] G. S. Tuncay. “Android Permissions: Evolution, Attacks, and Best Prac-tices”. In: IEEE Security and Privacy 22.6 (Nov. 1, 2024), pp. 40–49. issn: 1540-7993. doi: 10.1109/MSEC.2024.3461629. [7] P. Arntz. Android Threats Rise Sharply, with Mobile Malware Jumping by 151% since Start of Year. en. Malwarebytes. June 30, 2025. url: htt ps://www.malwarebytes.com/blog/news/2025/06/android-threats-rise-sharply-with-mobile-malware-jumping-by-151-since-start-of-year (visited on 09/09/2025). [8] R. Sekar et al. “eAUDIT: A Fast, Scalable and Deployable Audit Data Collection System”. In: 2024 IEEE Symposium on Security and Pri-vacy (SP). Los Alamitos, CA, USA: IEEE Computer Society, May 2024, pp. 90–90. doi: 10.1109/SP54263.2024.00087. [9] M. A. Inam et al. “SoK: History Is a Vast Early Warning System: Au-diting the Provenance of System Intrusions”. In: 44th IEEE Symposium on Security and Privacy, SP 2023, San Francisco, CA, USA, May 21-25, 2023. IEEE, 2023, pp. 2620–2638. doi: 10.1109/SP46215.2023. 10179405. [10] Auditd(8): Audit Daemon - Linux Man Page. url: https://linux.die. net/man/8/auditd (visited on 04/17/2026). [11] M. Gordon et al. ClearScope: Full Stack Provenance Graph Generation for Transparent Computing on Mobile Devices. Final Technical Report AFRL-RY-WP-TR-2020-0013. DTIC Accession Number: AD1103275. Air Force Research Laboratory, Sensors Directorate, Wright-Patterson AFB OH, July 2020. url: https://apps.dtic.mil/sti/citations/ AD1103275.

[Source page 22]

22 Althaus et al.

[12] Foundryzero/Binder-Trace. Foundry Zero, Sept. 17, 2025. url: https: //github.com/foundryzero/binder-trace (visited on 09/19/2025). [13] Y. Agman and D. Hendler. “BPFroid: Robust Real Time Android Mal-ware Detection Framework”. In: CoRR abs/2105.14344 (2021). arXiv: 2105.14344. [14] K. Tam et al. “CopperDroid: Automatic Reconstruction of Android Mal-ware Behaviors”. In: 22nd Annual Network and Distributed System Se-curity Symposium, NDSS 2015, San Diego, California, USA, February 8-11, 2015. The Internet Society, 2015. [15] A. Ruggia et al. “Unmasking the Veiled: A Comprehensive Analysis of Android Evasive Malware”. In: Proceedings of the 19th ACM Asia Conference on Computer and Communications Security. ASIA CCS ’24. New York, NY, USA: Association for Computing Machinery, July 1, 2024, pp. 383–398. isbn: 979-8-4007-0482-6. doi: 10.1145/3634737. 3637658. [16] T. Warren. Major Windows BSOD Issue Hits Banks, Airlines, and TV Broadcasters. https://www.theverge.com/2024/7/19/24201717/ windows- bsod- crowdstrike- outage- issue. July 2024. (Visited on 10/20/2025). [17] No More Blue Fridays. https://www.brendangregg.com/blog/2024-07-22/no-more-blue-fridays.html. (Visited on 10/20/2025). [18] J. Levin. Power User’s View. 2nd edition. Vol. 1. Android Internals. New Jersey: Technologeeks Press, 2021. isbn: 978-0-9910555-4-8. [19] J. Levin. Developer’s View. Vol. 2. Android Internals. New Jersey: Tech-nologeeks Press, 2022. isbn: 978-0-9910555-4-8. [20] N. Husted et al. “Android Provenance: Diagnosing Device Disorders”. In: 5th Workshop on the Theory and Practice of Provenance, TaPP’13, Lombard, IL, USA, April 2-3, 2013. Ed. by A. Meliou and V. Tannen. USENIX Association, 2013. [21] W. Enck et al. “TaintDroid: an information flow tracking system for real-time privacy monitoring on smartphones”. In: Commun. ACM 57.3 (2014), pp. 99–106. doi: 10.1145/2494522. url: https://doi.org/10. 1145/2494522. [22] M. Sun et al. “TaintART: A Practical Multi-level Information-Flow Tracking System for Android RunTime”. In: Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Secu-rity, Vienna, Austria, October 24-28, 2016. Ed. by E. R. Weippl et al. ACM, 2016, pp. 331–342. doi: 10.1145/2976749.2978343. url: https: //doi.org/10.1145/2976749.2978343. [23] R. Whitwam. Google makes Android development private, will continue open source releases. https://arstechnica.com/gadgets/2025/03/ google-makes-android-development-private-will-continue-open-source-releases/. Mar. 2025. (Visited on 11/12/2025).

[Source page 23]

WOOTdroid 23

[24] F. Z. Ltd. Binder Tracing Part 2 - Extracting and Parsing the data. htt ps://foundryzero.co.uk/2022/11/14/binder-tracing-part-2.html. Nov. 2022. (Visited on 11/12/2025). [25] NULL. Null-Luo/Btrace. Oct. 14, 2025. url: https://github.com/ null-luo/btrace (visited on 10/16/2025). [26] D. Nisi et al. “Exploring Syscall-Based Semantics Reconstruction of An-droid Applications”. In: 22nd International Symposium on Research in Attacks, Intrusions and Defenses, RAID 2019, Chaoyang District, Bei-jing, China, September 23-25, 2019. USENIX Association, 2019, pp. 517– 531. [27] N. Alexopoulos et al. SliceDroid: Towards Reconstructing Android Ap-plication I/O Behaviors from Kernel Traces. Zenodo, Aug. 2025. doi: 10.5281/zenodo.16745322. [28] A. Anarkulov et al. Choose Your Fighter: A New Stage in the Evolution of Android SMS Stealers in Uzbekistan. Group-IB. Dec. 19, 2025. url: https://www.group-ib.com/blog/mobile-malware-uzbekistan/ (visited on 04/13/2026). [29] A. Ruggia et al. “The Dark Side of Native Code on Android”. In: ACM Transactions on Privacy and Security 28.2 (Feb. 2025), 13:1–13:33. doi: 10.1145/3712308. url: https://doi.org/10.1145/3712308. [30] L. Kirk. “Beyond Java: Obfuscating Android Apps with Purely Native Code”. In: Troopers Security Conference (Troopers23). Slides available at https://troopers.de/downloads/troopers23/TR23_BeyondJava.pdf; proof-of-concept code at https://github.com/LaurieWired/AndroidPurelyNative_-Troopers23. Heidelberg, Germany, June 2023. url: https://troopers. de/troopers23/talks/qm7nnk/ (visited on 04/13/2026). [31] M. Stone. “Unpacking the Packed Unpacker: Reversing an Android Anti-Analysis Native Library”. In: Proceedings of the 28th Virus Bulletin In-ternational Conference (VB2018). Montreal, Canada: Virus Bulletin Ltd., Oct. 2018. url: https://www.virusbulletin.com/uploads/pdf/ magazine/2018/VB2018-Stone.pdf (visited on 04/13/2026). [32] Binder.c - Android Code Search. url: https://cs.android.com/ android/kernel/superproject/+/common-android-mainline:common/ drivers/android/binder.c;l=5647?q=binder_ioctl_write_read&sq= (visited on 04/17/2026). [33] Extend the Kernel with eBPF. Android Open Source Project. url: htt ps://source.android.com/docs/core/architecture/kernel/bpf (visited on 04/17/2026). [34] Build Pixel Kernels. Android Open Source Project. url: https : / / source.android.com/docs/setup/build/building-pixel-kernels (visited on 04/17/2026). [35] Iovisor/Bcc. IO Visor Project, Apr. 16, 2026. url: https://github. com/iovisor/bcc (visited on 04/17/2026).

[Source page 24]

24 Althaus et al.

[36] Facebookexperimental/ExtendedAndroidTools. Meta Experimental, Apr. 10, 2026. url: https://github.com/facebookexperimental/ExtendedAnd roidTools (visited on 04/17/2026). [37] Joel. Joelagnel/Adeb. Jan. 1, 2026. url: https://github.com/joelagne l/adeb (visited on 04/17/2026). [38] weishu. Tiann/Eadb. Apr. 10, 2026. url: https://github.com/tiann/ eadb (visited on 04/17/2026). [39] BPF Ring Buffer — The Linux Kernel Documentation. url: https: //www.kernel.org/doc/html/next/bpf/ringbuf.html (visited on 04/17/2026). [40] Arm Memory Tagging Extension (MTE) | Android NDK. Android Devel-opers. url: https://developer.android.com/ndk/guides/arm-mte (visited on 04/17/2026). [41] Arm Memory Tagging Extension. Android Open Source Project. url: https : / / source . android . com / docs / security / test / memory -safety/arm-mte (visited on 04/17/2026). [42] J. Wu. Topjohnwu/Magisk. Apr. 17, 2026. url: https://github.com/ topjohnwu/Magisk (visited on 04/17/2026). [43] J. Zheng et al. “Rethinking Process Management for Interactive Mobile Systems”. In: Proceedings of the 30th Annual International Conference on Mobile Computing and Networking, ACM MobiCom 2024, Washing-ton D.C., DC, USA, November 18-22, 2024. Ed. by W. Shi et al. ACM, 2024, pp. 215–229. doi: 10.1145/3636534.3649357. [44] Y. Lin et al. “Peep With A Mirror: Breaking The Integrity of Android App Sandboxing via Unprivileged Cache Side Channel”. In: 33rd USENIX Security Symposium, USENIX Security 2024, Philadelphia, PA, USA, August 14-16, 2024. Ed. by D. Balzarotti and W. Xu. USENIX As-sociation, 2024. url: https : / / www . usenix . org / conference / usenixsecurity24/presentation/lin-yan. [45] Geekbench 6 - Cross-Platform Benchmark. url: https://www.geekbenc h.com/ (visited on 04/17/2026). [46] D. T. Milano. Dtmilano/AndroidViewClient. Apr. 13, 2026. url: https: //github.com/dtmilano/AndroidViewClient (visited on 04/17/2026). [47] UI/Application Exerciser Monkey | Android Studio. Android Developers. url: https://developer.android.com/studio/test/other-testing-tools/monkey (visited on 04/17/2026). [48] F. Olano. Facundoolano/Google-Play-Scraper. Apr. 15, 2026. url: https: //github.com/facundoolano/google- play- scraper (visited on 04/17/2026). [49] EFForg/Apkeep. Electronic Frontier Foundation, Apr. 16, 2026. url: https://github.com/EFForg/apkeep (visited on 04/17/2026). [50] Build Multiple APKs | Android Studio. Android Developers. url: https: //developer.android.com/build/configure-apk-splits (visited on 04/17/2026).

[Source page 25]

WOOTdroid 25

[51] S. Rasthofer et al. “A Machine-learning Approach for Classifying and Categorizing Android Sources and Sinks”. In: 21st Annual Network and Distributed System Security Symposium, NDSS 2014, San Diego, Califor-nia, USA, February 23-26, 2014. The Internet Society, 2014. url: https: //www.ndss-symposium.org/ndss2014/machine-learning-approach-classifying-and-categorizing-android-sources-and-sinks.

## A Appendix

## A.1 Background: Android Sandbox & the Semantic Gap Problem

Resources on Android are separated through multiple mechanisms, which Google refers to as Application Sandbox6. One such mechanism is the user ID-based discretionary access control. Hereby, each application is assigned a unique user ID such that apps cannot interact with each other and have limited access, based on plain and simple user separation of processes and file permissions. Additionally, another such mechanism called SELinux enforces mandatory access control to further isolate the system from apps and apps across user boundaries. SELinux runs in a special mode such that anything not explicitly allowed is denied. This sandbox paradigm spawns another specialty of the Android system. Since apps are strictly isolated from the system and from each other, they can only use certain functionalities and get certain information through other more privileged apps or specifically provided system interfaces. In order to facilitate this exchange of information and communication between sandboxed applications Android (a) runs different service managers with more privileged access to information like the location. Apps need to communicate with each other and with such managers to utilize other apps activities or access privileged system information via a specifically provided IPC and RPC mechanism. And (b) additionally, Android provides high-level APIs for common activities and tasks, like networking or accessing user’s information databases. As a result, the semantics of app activities remain at a higher level and do not pass through to the lower syscall level. In other words, monitoring syscalls only captures standard activities of standard processes, that actually perform those activities substitutionally for other apps. The activities’ root dependencies, as well as their intentions and contexts, remain hidden to the system level, which is referred to as the semantic gap problem [26].

## A.2 Approach: WDBind Event Record

In the following, we provide details on the attributes of the event record for Binder transactions events as traced by WDBind.

6 https://source.android.com/docs/security/app-sandbox

[Source page 26]

26 Althaus et al.

**Table 5. Information obtained and logged per Binder transaction, whereby "logged" attributes are passed to user space and "obtained" attributes are only processed in kernel space.**

## Category Attributes Logged Attributes Obtained

Process ts, pid, uid gid, comm ioctl fd, cmd, arg Binder write read write_size, read_size, binder_cmd Binder transaction code, target flags, data_size handle, sender pid, offset_-size Parcel details interface (token), (method) code, method name, recon-structed parameters Raw data (transaction) buffer

## A.3 Evaluation: Binder Case Study: Additional Materials

In the following, we provide the full buffer of the studied SMS send transaction:

raw_buffer: 00 00 00 80 | ff ff ff ff # header 54 53 59 53 # header 23 00 00 00 # interface token length 63 00 6f 00 | 6d 00 2e 00 # start interface token str 61 00 6e 00 | 64 00 72 00 6f 00 69 00 | 64 00 2e 00 69 00 6e 00 | 74 00 65 00 72 00 6e 00 | 61 00 6c 00 2e 00 74 00 | 65 00 6c 00 65 00 70 00 | 68 00 6f 00 6e 00 79 00 | 2e 00 49 00 53 00 6d 00 | 73 00 00 00 # end interface token str

02 00 00 00 # arg1: int subId = 2 ff ff ff ff # arg2: Str callingPackage = null ff ff ff ff # arg3: callingAttributionTag=null 0c 00 00 00 # arg4: (len 12) 30 00 35 00 | 37 00 36 00 # arg4: destAddr = "057623690820" 32 00 33 00 | 36 00 39 00 # arg4 30 00 38 00 | 32 00 30 00 # arg4 00 00 00 00 # arg4 00 00 00 00 | 00 00 00 00 # arg5: scAddr = "" (len 0) 03 00 00 00 # arg6: (len 3) 41 00 42 00 | 43 00 00 00 # arg6: String text = "ABC" # arg7: PendingIntent sentIntent

[Source page 27]

WOOTdroid 27

01 00 00 00 # arg7: non-null marker 85 2a 68 73 # arg7: fbo type 13 00 00 00 # arg7: fbo flags 77 00 00 00 | 00 00 00 00 # arg7: fbo handle 00 00 00 00 | 00 00 00 00 # arg7: fbo cookie 0c 00 00 00 # arg7: fbo stability footer 00 00 00 00 # arg8: P.I. deliveryIntent = null 01 00 00 00 # arg9: bool persist... = true 5c 27 ed fc | 88 bd fc 8b #arg10: long messageId

## A.4 Evaluation: Full Completeness Results

In the following, we provide the completeness metric calculated for all applications from the top 100 Google Play Store app dataset used for our evaluation.

[Source page 28]

28 Althaus et al.

**Table 6. Full completeness results for dataset (top).**

# Category App Package FT WD

1 Auto & Vehicles de.kba.ikfz 3.65 37.72 2 Productivity com.openai.chatgpt GPlay Err. 3 Auto & Vehicles de.fahrzeugschein.app 5.08 40.78 4 Shopping com.einnovation.temu 3.45 46.37 5 Social com.instagram.android 4.46 40.37 6 Video Players & Editors com.lemon.lvoverseas 11.85 39.16 7 Social com.zhiliaoapp.musically 7.81 39.55 8 Libraries & Demo com.governikus.ausweisapp2 2.83 40.66 9 Shopping de.cellular.ottohybrid 3.5 34.88 10 Communication com.whatsapp 3.41 37.45 11 Productivity de.dhl.paket 5.12 35.34 12 Communication org.telegram.messenger Decode Err. 13 Entertainment com.ss.android.ugc.tiktok.pro 7.93 38.21 14 Shopping de.payback.client.android GPlay Err. 15 Productivity pdf.pdfreader.viewer.editor.free 3.85 33.13 16 Medical shop.shop_apotheke.com.shopapotheke 3.6 36.19 17 Productivity com.google.android.apps.bard 2.88 32.86 18 Business jump.readpdf.com GPlay Err. 19 Finance com.google.android.apps.walletnfcrel 3.14 33.53 20 Communication com.snapchat.android 3.9 38.73 21 Tools com.google.android.apps.authenticator2 4.58 38.26 22 Art & Design com.canva.editor 4.9 33.38 23 Medical fr.doctolib.www 5.37 43.8 24 Food & Drink de.edeka.genuss 3.19 35.22 25 Shopping com.lidl.eci.lidlplus 3.72 36.11 26 Shopping fr.vinted 3.13 35.74 27 Shopping com.myklarnamobile 3.15 40.76 28 Tools com.gamma.scan 1.84 38.09 29 Tools app.jumpjumpvpn.jumpjumpvpn 2.9 38.66 30 Lifestyle com.pinterest 3.42 37.05 31 Entertainment com.newleaf.app.android.victor 3.11 38.37 32 Shopping com.zzkko 3.43 36.18 33 Social com.newsclapper.video 4.84 40.6 34 Finance com.paypal.android.p2pmobile 3.56 41.84 35 Finance com.starfinanz.mobile.android.pushtan Monkey Err. 36 Shopping de.idealo.android 4.57 38.0 37 Shopping de.fabrik19.globus 3.86 35.44 38 Productivity com.teacapps.barcodescanner GPlay Err. 39 Education com.duolingo 3.29 37.66 40 Tools com.sec.android.easyMover 3.57 38.11 41 Shopping com.ebay.kleinanzeigen 5.78 39.08 42 Communication com.whatsapp.w4b 3.81 34.76 43 Food & Drink de.rewe.app.mobile 2.9 37.11 44 Entertainment de.prosiebensat1digital.seventv 4.84 37.91 45 Finance de.check24.check24 2.91 34.49 46 Finance com.starfinanz.smob.android.sfinanzstatus 2.94 41.4 47 Maps & Navigation com.ubercab 3.99 38.97 48 Productivity ai.x.grok GPlay Err. 49 Productivity com.nect.app.prod 3.9 40.18 50 Shopping com.kaufland.Kaufland 9.72 36.55

[Source page 29]

WOOTdroid 29

**Table 7. Full completeness results for dataset (bottom).**

51 Entertainment com.amazon.avod.thirdpartyclient 3.53 38.48 52 Shopping com.valuephone.vpnetto 5.34 40.72 53 Lifestyle de.rossmann.app.android 4.28 37.64 54 Shopping com.amazon.mShop.android.shopping 3.45 37.47 55 Productivity com.adobe.reader 4.26 39.79 56 Food & Drink com.app.tgtg 4.06 36.64 57 Tools com.google.android.apps.translate 3.88 37.52 58 Shopping com.alibaba.aliexpresshd 4.37 38.81 59 Business com.microsoft.teams 3.39 33.14 60 Business com.azure.authenticator 3.94 37.05 61 Shopping de.dm.meindm.android 5.84 36.75 62 Social com.facebook.katana 5.23 40.77 63 Productivity com.pdfviewer.prodoc 3.69 35.89 64 Productivity com.alldocumentexplor.ade 4.53 34.78 65 Tools com.cleanertool.box 3.22 33.93 66 Social com.instagram.barcelona 4.72 40.46 67 Communication com.imo.android.imoim 5.48 36.96 68 Communication de.telekom.android.customercenter 2.54 41.0 69 Education com.solocode.anton 15.68 34.6 70 Entertainment de.rtli.tvnow 3.12 32.32 71 Entertainment com.netflix.mediaclient Decode Err. 72 Communication com.facebook.orca 4.47 44.32 73 Communication com.discord 3.44 39.78 74 Tools com.scannerreader.qrcode.creatorfree 3.31 31.81 75 Health & Fitness de.aoksystems.amg 3.2 34.59 76 Shopping com.ingka.ikea.app 3.43 38.55 77 Productivity open.chat.gpt.aichat.bot.free.app 2.77 31.91 78 Business reader.pdfreader.com GPlay Err. 79 Communication org.mozilla.firefox 3.37 44.98 80 Business us.zoom.videomeetings 2.94 38.42 81 Shopping com.ebay.mobile 4.56 37.01 82 Shopping com.nintendo.znej 3.99 37.1 83 Lifestyle com.point4more.ios.tak.user.prod GPlay Err. 84 Travel & Local net.easypark.android 3.99 37.53 85 Shopping com.bonial.kaufda 4.92 34.59 86 Communication org.thoughtcrime.securesms 2.77 37.17 87 Shopping at.helloagain.muellerde 4.06 42.19 88 Music & Audio com.spotify.music 3.74 36.64 89 Shopping com.action.consumerapp 6.55 38.37 90 Entertainment com.storymatrix.drama GPlay Err. 91 Shopping com.media.markt 4.43 41.54 92 Communication com.truecaller 4.21 35.59 93 Finance de.deutschepost.postident GPlay Err. 94 Finance de.fiduciagad.securego.vr Monkey Err. 95 Entertainment com.dramawave.app 3.08 40.8 96 Entertainment com.disney.disneyplus 4.66 36.47 97 Entertainment tv.twitch.android.app 2.92 37.5 98 News & Magazines com.twitter.android 3.66 38.84 99 Business drive.readpdf.com GPlay Err. 100 Music & Audio com.suno.android GPlay Err.
