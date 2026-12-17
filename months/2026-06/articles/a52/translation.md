# Linux 内核中的 eBPF 运行时

# Linux 内核中的 eBPF 运行时

Bolaji Gbadamosi
卡尔斯塔德大学    Luigi Leonardi
比萨大学    Tobias Pulls
卡尔斯塔德大学    Toke Høiland-Jørgensen
红帽公司    Simone Ferlin-Reiter
红帽公司    Simo Sorce
红帽公司    Anna Brunström
卡尔斯塔德大学

（2024年8月）

###### 摘要

扩展伯克利数据包过滤器（eBPF）是一种运行时，允许用户将程序加载到操作系统（OS）内核（如 Linux 或 Windows）中，并在指定的内核钩子处安全高效地执行这些程序。每个程序都会通过一个验证器，该验证器会推理执行的安全保证。在内核中托管一个安全的虚拟机运行时，使其具有动态可编程性。与绕过或完全替换内核的流行方法不同，eBPF 为用户提供了灵活性，可以动态修改内核、快速实验和迭代，并部署解决方案以满足其特定工作负载需求，同时与内核协同工作。

在本文中，我们首次全面描述了 Linux 内核中 eBPF 运行时的设计与实现。我们认为，如今的 eBPF 为内核提供了一个成熟且安全的编程环境。自诞生以来，它已被广泛采用，并且越来越多地不仅用于扩展内核，还用于编程内核的整个组件，同时保持其运行时完整性。我们概述了它为实际生产使用提供的显著优势，并说明了当前的使用案例。最后，我们指出了其关键挑战，并讨论了可能的未来方向。

## 1 引言

像 Linux 这样的现代单体操作系统被设计为通用型，服务于广泛的用户。它们定义了必要的抽象，以安全高效地多路复用和共享硬件资源。因此，它们的设计选择在影响应用程序的性能、可扩展性和安全性方面起着关键作用。

显然，Linux 内核的单体设计选择确实带来了代价，例如由于组件紧密耦合而导致的复杂性和维护挑战增加、来自更大攻击面的更高安全风险 \\]，以及在资源受限环境中可扩展性和灵活性的降低。

由于这些挑战，绕过或替换操作系统内核的方法得到了发展。内核绕过解决方案 \, , \] 和库操作系统 \\] 允许针对特定工作负载定制整个操作系统栈，从而带来显著的性能提升。然而，这些解决方案可能通过完全控制硬件来抑制资源多路复用。它们还可能要求重写应用程序逻辑，并放弃操作系统的传统优势，如安全性和隔离模型。

管理大量机器集群的用户非常关心如何从硬件中提取最大性能和利用率，同时在其生产工作负载上运行经过实战检验的操作系统内核（如 Linux），以减轻维护负担。理想情况下，他们希望在性能上能与先前方法相媲美，同时不放弃他们熟悉的性能监控、管理和运维工具。

为此，另一个方向是探索针对特定工作负载定制内核机制与策略，这可以带来显著的性能提升。然而，在 Linux 上实现这一点绝非易事。它涉及修改内核代码，并将特定于工作负载的内核变更部署到大量机器上，由于目标应用的多样性以及频繁内核重新部署的复杂性，这在规模化场景下是不切实际的。已有多个研究项目探索更安全的内核扩展方式。例如，VINO（虚拟集成网络操作系统）\\] 和 SPIN \\] 允许用户通过自定义函数来定制内核；SPIN 使用 Modula-3 语言编写，以确保动态加载的模块安全且高效。另一方面，VINO 主要关注如何通过内部的故障隔离技术安全地组合扩展。而 TockOS（Tock 操作系统）\\] 是一个较新的项目，它使用 Rust 来提升嵌入式系统微内核设计的安全性和可靠性。与这些通常需要新运行环境或调整的系统不同，eBPF（扩展的伯克利包过滤器）允许直接在 Linux 和 Windows 等宏内核中实现动态编程能力。与 VINO、SPIN 和 TockOS 等项目相比，这种集成使得 eBPF 能够在不改变内核结构的情况下开发安全增强功能。eBPF 于内核 3.18（2014 年 12 月发布）中引入，作为一个安全的可编程虚拟机，运行在性能优越的内核运行时之上。它允许用户编写程序并将其加载到内核中，然后挂载到指定的钩子上开始执行。为确保安全，每个程序在加载时都会由验证器进行静态检查。为确保性能，所有程序都会通过即时编译（JIT）转换为本地机器指令。

本质上，eBPF 使 Linux 内核能够在运行时动态编程，同时保持其运行时完整性不受影响。然而，迄今为止，从其初始发布到本文所基于的版本 6.7（2024 年 1 月发布），尚无对 Linux 内核中 eBPF 设计与实现的完整描述。因此，通过本文，我们做出以下贡献：

-   • 对 Linux 内核中 eBPF 运行时（直至版本 6.7）的设计与实现进行了全面描述。
-   • 对 eBPF 的安全属性进行了详尽刻画（）。
-   • 识别了 eBPF 当前设计中的局限性和关键挑战（）。

本文其余部分组织如下。 介绍背景， 概述 eBPF 程序。在  中，我们阐述了 eBPF 的高级编程与执行模型。我们在 、、、 中讨论了 eBPF 程序验证过程中涉及的四个主要阶段。然后，我们在  中介绍了一些用例，在  中讨论了挑战，并在  中总结全文。

为简洁起见，本文其余部分使用“eBPF”指代 Linux 运行时，这与 Linux 内核社区的常见用法一致。

## 2 背景与设计原则

近年来，出于性能、安全性和可观测性的目标，Linux 内核定制已成为不同领域的普遍需求。过去二十年，Linux 定制已从边缘考虑演变为关键需求，以使内核行为与各种操作要求保持一致。

### 2.1 内核定制的挑战

开发者在需要对 Linux 内核进行直接修改时，常常会遇到重大障碍。以下是一些关键挑战。

#### 修改内核

Linux 在编译时和运行时都提供了大量配置选项 \, \]。然而，这些选项并不能从根本上解决性能瓶颈，也无法提供对内核行为的洞察。它们适用于调整现有内核策略的参数，但不足以表达新的策略。

在这种情况下，如果需要对内核进行定制，开发者就需要修改内核代码和/或编写内核模块。然而，这会使测试和调试变更变得更加困难。对内核进行复杂的修改需要深入了解其复杂的代码库，从而带来巨大的维护负担。除非这些修改被内核社区接受，否则由于内核 API 不稳定，在内核升级时还需要进行向前移植。代码中任何未被捕获的 bug 都可能导致**系统崩溃**，并使生产服务器宕机，这直接意味着停机时间和收入损失。

#### 部署内核变更

无论变更多么微小，在一组服务器上部署内核变更都是一个漫长的过程 \\]。用新内核替换正在运行的内核会中断机器上承载的工作负载，因为这些工作负载必须被停止。然后，机器必须启动到新内核，并重新初始化所有服务。这个循环对于存在冷启动且需要较长预热时间的工作负载尤其有害。完成所有这些步骤后，还需要进行广泛的测试阶段来测试和验证这些变更，同时修复任何检测到的回归问题。对于每个接收内核更新的服务器，都必须重复此过程，这使得整个过程成本高昂，并且将新内核部署到整个服务器集群的总时间需要数周或数月。

### 2.2 替代方案及其局限性

如  所述，开发者在修改内核时会面临复杂性。我们讨论了一些替代方法，这些方法虽然能带来性能提升，但也存在局限性和维护挑战。

#### 完全绕过或替换内核

尽管内核旁路框架和针对特定工作负载优化的库操作系统在性能方面很有吸引力，但它们也有自身的缺点。内核旁路解决方案需要完全控制硬件，并在忙等待中浪费 CPU 周期。库操作系统是为特定工作负载量身定制的，需要修改代码以适应不同的需求。此外，这两种方法都使得两个工作负载难以或无法共存并共享硬件资源，这对某些用户来说是不可接受的。最后，它们需要重写应用程序逻辑，这是一个重大的维护负担。

eBPF 通过允许在运行时安全、动态地高效定制 Linux 内核来实现这些需求，从而降低了修改内核时引入内核 bug 的风险，并加快了开发和部署速度。在 eBPF 引入之前，内核中有多个特定领域的基于寄存器的虚拟机，用于网络子系统中的专用场景 \\]，但它们都不是为通用目的而设计的¹¹¹（与普遍接受的误解不同，eBPF 的设计并_没有_受到经典 BPF 的影响 \, \]，选择这个名称只是为了便于熟悉 \\]）。

### 2.3 设计原则

我们现在概述 eBPF 持续发展和演进背后的关键设计原则。

#### 安全且动态的操作系统定制

在内核中托管一个安全高效的虚拟机运行时，可以动态地定制内核，实现与现有内核代码相似的性能，同时确保在任何情况下都不会损害内核的完整性。针对一个具有受限环境的安全虚拟机进行编程，可以降低修改内核的门槛。与直接修改内核或内核模块相比，安全性的保证使得将这些程序部署到内核时更有信心，从而降低了引入可能导致服务中断的内核 bug 的风险。

#### 快速部署与升级

修改内核并将其部署到大量服务器集群的成本非常高，因为机器重启会带来终止和重新初始化工作负载的开销。在运行时动态地将程序加载到内核中，可以在不中断任何服务的情况下实现跨集群的快速部署。同时，通过在运行时卸载和重新加载程序，修复 bug 以及根据收集的遥测数据反馈进行迭代会变得更快。这极大地简化了部署，加速了测试和验证内核变更的反馈循环，并加快了开发速度。

#### 与内核的集成

当程序挂载到内核以引入替代行为时，它们应能安全地与现有内核状态交互，并在需要时对其进行操作。同时，若程序无处理必要，应可选择回退到现有内核处理流程。这为用户提供了一种灵活的模型：在需要时可以利用现有内核实现，而无需在程序中重新实现类似代码。

## 3 概述

![参见图注](articles/a52/images/a52-001.png)

图1：eBPF关键组件概览及其基于文献\\]的关联关系。

eBPF被定义为一种支持eBPF指令集\\]的抽象虚拟机。该虚拟机包含11个寄存器和一个固定大小的栈。eBPF程序在Linux内核提供的受限虚拟机环境中运行。eBPF指令集是一套小巧但功能丰富的64位指令集合。这些指令提供了广泛的功能，使eBPF程序能够在内核空间中高效执行各种任务\\]。该指令集支持算术运算（如加法、减法、乘法）和位运算（如AND、OR、XOR）。此外，它还支持加载/存储指令、包含条件跳转和无条件跳转的跳转指令（用于改变程序流程），以及函数调用和退出指令。该指令集还包含专为安全内存访问和修改设计的原子操作，确保并发访问不会导致数据不一致或损坏。

### 3.1 eBPF运行时

eBPF运行时是将抽象虚拟机及相关实体映射到其他操作系统或硬件平台所需的一组必要组件。对于Linux内核而言，内核中的eBPF子系统实现了eBPF运行时，并定义了与之交互的系统调用接口。下面，我们介绍构成eBPF生态系统的关键组件，如图1所示。

#### eBPF字节码

eBPF字节码被定义为eBPF指令的有限序列。eBPF虚拟机执行使用eBPF字节码编码的eBPF程序。每个程序由一个或多个子程序（简称subprog）组成，这些子程序是类似于函数的独立字节码单元。程序执行从主子程序开始。

#### eBPF用户空间加载器

eBPF拥有丰富的用户空间加载器生态系统，例如BCC\\]、Bptrace\\]和libbpf\\]。这些加载器通过BPF\_PROG\_LOAD系统调用将eBPF字节码加载到内核中，将程序挂载到相关钩子，并管理相应的映射\\]。加载成功后返回一个文件描述符，代表已加载的程序，可用于将程序挂载到特定的内核钩子。本文的讨论和阐述将围绕LLVM工具链、其C前端和libbpf展开，这些工具仍然是最流行且功能最丰富的参考实现²²²这些工具是现代开发环境（尤其是强调性能的系统编程和应用）中流行的标准工具。

#### eBPF验证器

验证器是eBPF系统中的关键组件，它在字节码被内核接受之前对其进行检查，确保与eBPF相关的安全属性，并保证在任何情况下加载程序都不会影响内核的完整性和安全性。

#### eBPF即时编译器和解释器

验证过程完成后，程序通过即时编译器编译为本地机器指令。内核随后为加载的程序分配一个文件描述符，简化了将其挂载到内核中各种执行钩子的过程。在JIT被禁用或不受支持的情况下，eBPF解释器负责执行程序，实时动态解码和执行字节码。

![参见图注](articles/a52/images/a52-002.png)

图2：此图描述了eBPF对象在内核中的生命周期，包括内核内表示、与文件描述符的交互，以及在_bpffs_文件系统中固定（pinning）的作用\\]。

#### eBPF钩子

eBPF 程序的流程由事件决定，当内核或应用程序遇到特定的钩子点时，这些事件会被执行。这些预定义的钩子点位于内核中的不同位置，涵盖广泛的事件，包括系统调用、函数入口和出口、网络套接字、跟踪点等。根据其附加类型和/或程序类型，程序会被附加到其应运行的钩子上。如果预定义的钩子不满足需求，开发者可以创建自定义的钩子点，称为内核探针（kprobe）或用户探针（uprobe）。这些探针使得 eBPF 程序能够附加到内核或用户应用程序中的几乎任何位置。

#### eBPF 程序类型

BPF\_PROG\_TYPE 是对 eBPF 程序的分类，决定了其功能、输入参数、可执行的操作以及在内核中的附加点。每种程序类型都有定义其行为和与系统交互的特性。例如，套接字过滤器程序类型 BPF\_PROG\_TYPE\_SOCKET\_FILTER 旨在在套接字层面检查和管理网络数据包。开发者可以在这些程序中设计自定义逻辑，根据需要分析和修改传入和传出的数据包。相反，跟踪程序类型 BPF\_PROG\_TYPE\_TRACING 能够监控内核事件，并提供有关系统运行的有价值信息。这些类型的程序及其附加类型在内核代码库中定义，并作为创建满足不同需求的 eBPF 程序的蓝图。

#### eBPF 辅助函数

eBPF 辅助函数是 eBPF 程序可访问的专用函数，使其能够与系统及其执行上下文交互。这些辅助函数支持诸如打印调试消息、检索系统启动时间、操作网络数据包以及与 eBPF 映射交互等任务。每种 eBPF 程序类型可以访问这些辅助函数的一个特定子集，该子集根据其上下文和需求定制。关于 bpf 辅助函数的详细信息，请参阅内核提供的文档 \\]。

#### eBPF 映射

eBPF 映射是某种类型的抽象数据结构，例如数组或哈希映射，用于促进用户空间与内核之间的数据交换。在 eBPF 虚拟机内运行的程序可以通过平台特定的加载指令访问一个或多个映射。

### 3.2 eBPF 对象及其生命周期

每个 eBPF 对象在内核中都有一个用于管理 eBPF 程序的表示，并通过文件描述符暴露给用户空间。eBPF 对象的生命周期与文件描述符的生命周期绑定 \\]。一旦与 eBPF 对象对应的最后一个文件描述符被释放，其在内核中的状态也会被释放。为了在进程生命周期之外实现持久化，内核允许将这些文件描述符固定在一个名为 _bpffs_ 的特殊伪文件系统上。每次固定操作都会对 eBPF 对象增加一个引用，从而延长其生命周期。

#### eBPF 程序

这些对象代表实际加载到内核中的程序。在 eBPF 验证器验证并即时编译（JIT）程序，并创建其内核表示后，bpf 系统调用的 BPF\_PROG\_LOAD 命令会返回一个代表该程序的文件描述符。加载完成后，程序即可附加到指定的内核钩子上。

#### eBPF 映射

创建 eBPF 程序时，映射通过 bpf 系统调用的 BPF\_MAP\_CREATE 命令定义，该命令返回一个文件描述符。此描述符在 eBPF 程序中的伪加载指令中用于引用映射。验证器在程序验证期间将文件描述符解析为内核中的实际映射对象，并将伪加载指令的目标寄存器视为程序中的 eBPF 映射指针。

#### eBPF 链接

eBPF 链接在确保 eBPF 探针的生命周期超过触发它的应用程序生命周期方面起着关键作用。eBPF 链接通过 bpf 系统调用的 BPF\_LINK\_CREATE 命令创建。该链接使开发者能够间接地将 eBPF 程序附加到内核钩子上，提供比常规直接附加方法更灵活和可持续的方式 \\]。与直接附加到钩子不同，创建 eBPF 链接将程序附加的生命周期绑定到文件描述符上，从而简化了程序引用的管理，并即使加载它的应用程序意外终止也能保持探针运行 \\]。与 eBPF 链接关联的文件描述符控制其生命周期。当最后一个文件描述符关闭时，链接会将其程序从内核钩子上分离，从而允许资源清理。只有链接的所有者才能分离或更新它，这确保了系统完整性并防止未经授权的修改 \\]。

#### BTF

BTF 对象代表已从用户空间提交到内核的 eBPF 程序或映射的 BTF 类型信息，以便验证器在其验证过程中将这些类型信息与程序或映射关联起来。对于内核及其模块而言，这些对象会在启动时以及任何内核模块加载时自动创建。我们在中详细阐述了 BTF 如何助力实现其他几种用例。

### 3.3 eBPF 指令集

eBPF 指令集是围绕 eBPF 虚拟机定义的。它支持两种指令编码（64 位和 128 位）、通用指令（如算术、跳转、调用、加载和存储），并通过定义良好的调用约定来寻址 11 个 64 位寄存器（r0\-r10），其中 r10 是只读的，指向栈顶。关于指令集和调用约定的完整正式描述，请参考 eBPF 指令集规范 \\]。

指令集设计中使用的一个关键原则是保持与实际硬件指令集架构（ISA）的近乎等价性，这简化了解释器和 JIT 的实现。此外，这种近乎等价性允许优化编译器后端生成性能接近原生编译程序的 eBPF 汇编代码。这是因为 JIT 可以将 eBPF 指令主要按一对一映射转换为本地机器指令，而无需引入任何额外的处理转换的插桩。

将指令集与 Linux 内核中的 eBPF 运行时解耦的优势之一，是能够在操作系统之外使用它。eBPF ISA 可以直接由硬件支持 \\]，也可以转换为硬件的目标架构。这对计算硬件也具有巨大潜力，因为 eBPF 运行时可以控制并决定是否执行卸载，而针对某个钩子的程序可以以透明的方式编写。Kicinski 等人 \, \] 演示了将 XDP 钩子 \\] 的 eBPF 程序卸载到可编程网卡，而 Lukken 等人 \\] 则探索了其在计算存储设备上的应用。

### 3.4 BPF 类型格式

BPF 类型格式，简称 BTF，是一种专门为 eBPF 设计的调试信息格式。它由编译器在编译内核或 eBPF 程序时生成。除了 C 类型信息外，它还包含函数原型信息、类型和声明的自定义注解（这些注解对 eBPF 验证器具有上下文相关的含义），以及用于更好内省和调试的源代码信息。关于元数据格式的正式描述，请参考 BTF 文档 \\]。

采用新的调试信息格式有双重好处。首先，内核使用的现有调试信息格式 DWARF（使用任意记录格式进行调试）\\]，如果嵌入到内核映像中，会在内存消耗方面产生巨大开销。这意味着始终发布带有调试信息（eBPF 验证器可用其来丰富静态分析）的内核是不可行的。其次，为了更好地内省和分析 eBPF 程序及映射，它们需要提供自己的调试信息，以便验证器检查。这意味着需要将复杂的 DWARF 调试信息解析代码引入内核，出于维护和安全原因，这是不可取的。

BTF 解决了所有这些担忧。由于其紧凑的表示形式，对于编译器生成的同一内核映像，DWARF 和 BTF 调试信息的内存消耗存在一个数量级的差异 \\]。这主要归功于 Nakryiko 等人 \\] 设计的激进去重算法，该算法减少了 BTF 的内存占用。

反过来，这使得 BTF 可以始终随内核和 eBPF 程序一起发布，验证器严重依赖它来执行静态分析。由于其更简单的表示形式，BTF 处理速度也更快，这一点至关重要，因为内核、任何已加载的内核模块以及所有提供 BTF 信息的 eBPF 程序和映射，都会在运行时创建内核内的表示。

我们现在通过其主要用例来说明 BTF 的优势。

#### 验证

BTF 的主要消费者是 eBPF 验证器。它使用内核的 BTF 信息来强制 eBPF 程序对其可访问的内核指针进行类型安全（）检查。验证器将使用 BTF 内省类型信息，以确定对象的大小并检查结构类型的成员。

#### 注解

BTF 可以为函数和变量的类型及声明携带自定义注解。这些注解用于为内核或程序中的类型附加上下文相关的语义 \\]，以辅助验证过程 \\]。

#### 调试

在 eBPF 程序和映射中使用 BTF，可以实现更好的内省和可调试性。在分析程序时，验证器可以将源代码和行信息打印到其日志中，这在程序因用户输出而被拒绝时非常有用。它还允许用源代码信息来注解 eBPF 字节码和 JIT 编译后的代码。对于 eBPF 映射，通过从 BTF 中识别数据类型，可以使其数据转储具有结构性。

#### 一次编译到处运行（CO-RE）

CO-RE 是一组用于 eBPF 程序的重定位操作的统称。这些操作通过编码对结构体类型成员、命名枚举常量值和命名内核配置选项的内存访问的符号引用，使编译后的程序更具可移植性。所有这些重定位操作在加载程序时由验证器或 libbpf 解析。这种动态解析确保了 eBPF 程序能够适应不同的内核版本和架构，而无需重新编译。

## 4 工作流程

![参见标题](articles/a52/images/a52-003.png)

图 3：基于 \, \] 的 eBPF 程序工作流程图。

在本节中，我们将阐述 eBPF 的高级编程和执行模型。 展示了从开始到结束编写和执行我们选定示例的 eBPF 程序所涉及的完整流程。

用户通常从步骤  开始，使用高级编程语言编写 eBPF 程序。在我们的示例中，我们考虑  中为 XDP 钩子 \\] 编写的 C 程序，该程序在网络设备驱动层，在网络栈处理网络数据包之前，对其进行调用。类型为 `struct xdp_md` 的 `ctx` 参数表示程序可以访问的原始网络数据包。`data` 和 `data_end` 指针变量分别指向网络数据包数据区域的起始位置和末尾之后的位置。使用比较 `data` 和 `data_end` 的条件分支来确保有足够的空间可用，从而保证对数据包数据的内存访问是安全的。

[⬇（原文此处为 data-URI 链接，EPUB 中转纯文本注记）

SEC("xdp")

int bpf\_program(struct xdp\_md \*ctx)

{

void \*data\_end \= (void \*)(long)ctx\->data\_end;

void \*data \= (void \*)(long)ctx\->data;

struct ethhdr \*eth \= data;

if (eth + 1 < data\_end) {

if (eth\->h\_proto \== bpf\_htons(ETH\_P\_IP)) {

struct iphdr \*iph \= (void \*)(eth + 1);

if (iph + 1 < data\_end && iph\->protocol \== IPPROTO\_UDP)

return XDP\_DROP;

}

}

return XDP\_PASS;

}

列表 1：一个用于 XDP 钩子的示例 BPF 程序，它会丢弃所有传入的 IPv4 UDP 流量。

下一步  涉及使用 LLVM 工具链的 clang 编译器将此 C 程序编译成目标文件。编译目标选择为 `bpf`，这指示编译器使用 eBPF 后端为生成的目标文件输出二进制代码。

步骤  涉及处理生成的目标文件，并通过 `bpf(2)` \\] 系统调用将其中编码的程序提交给内核进行加载。在我们的示例中，我们使用 `bpftool` 用户空间工具，该工具内部使用 `libbpf` 库来执行程序加载。一旦目标文件被处理且程序被提取出来，步骤  就使用 `bpf(2)` 系统调用的 `BPF_PROG_LOAD` 命令将其提交给内核，这会调用 eBPF 验证器。

然后，eBPF 验证器对程序进行验证，以判断其在内核中执行是否安全。如果验证器无法确定程序的安全性，它会拒绝该程序并向用户空间返回错误。否则，一个成功验证的程序会被 JIT 编译，并且一个对应于该 eBPF 程序的文件描述符会被返回给用户空间。

一旦用户空间获得了该程序的文件描述符，就可以将其挂载到网络设备的 XDP 钩子上。在我们的示例中，网络设备为 eth0，步骤  涉及调用 bpf(2) 系统调用的 BPF\_LINK\_CREATE 命令，以将程序挂载到网络设备上。如果命令的所有参数都有效，内核会返回一个与 eBPF 链接对应的文件描述符给用户空间。

此时，eBPF 程序已挂载到 eth0 网络接口上，并拒绝所有发往该接口的 IPv4 UDP 流量。该程序会在内核网络设备驱动程序接收到每个原始网络数据包时被调用，并对其进行处理。其余流量则正常通过内核的网络协议栈。

在步骤  中，一旦用户空间应用程序关闭了 eBPF 链接的文件描述符，程序就会从网络接口上卸载。随后在步骤  中关闭 eBPF 程序的文件描述符时，内核将释放其占用的资源，例如代码所占用的内存。

## 5 eBPF 程序的安全性

程序安全性是 eBPF 程序的一个关键方面，确保它们能够正确且安全地执行，而不会损害 Linux 内核的稳定性和安全性。在 eBPF 程序的上下文中，程序安全性指的是一组必须满足的属性，以保护内核的运行时完整性，并维护 eBPF 程序将要执行的内核上下文的不变性。违反任何这些安全属性的程序在加载到内核时都应被拒绝。

### 5.1 安全属性

我们现在根据 BPF 验证器代码及相关文档 \, \] 对每个安全属性进行分类和讨论。

-   •

    内存安全性：对于程序可访问的所有内存区域，验证器努力保证不会发生越界访问、无效或任意内存访问，以及释放后使用错误。验证器对程序可访问的所有内存区域执行精确的边界跟踪，并检查所有访问是否在边界内。任何已分配的内存区域在释放后都不能再被访问。任意值不能用作内存访问的指针。

-   •

    类型安全性：验证器精确了解指向程序可访问内存区域的每个寄存器的类型。它跟踪栈上对象的类型。这一过程有助于避免由类型混淆引起的错误，并确保不同类型的程序能够使用各种工具而不会破坏内核内存。验证器还利用 BTF（）来捕获关于内核和 eBPF 程序类型及代码的基本信息。BTF 有助于识别 eBPF 内核数据结构，并确保聚合类型（如结构体）不会被超出其允许范围访问。

-   •

    资源安全性：验证器检查程序在退出时是否没有留下任何残留资源。这意味着程序必须使用适当的辅助函数释放所有已分配的内存、已获取的锁以及内核对象的引用计数。

-   •

    信息泄露安全性：eBPF 验证器通过分析可能引用内核内存的指针来禁止任何内核信息泄露，旨在防止任何信息泄露到用户可访问的内存区域。它对所有可能指向内核内存的指针执行彻底的逃逸分析 \\]，确保它们不会逃逸到用户空间可访问的内存区域。此外，它还会拒绝任何读取栈上未初始化区域的尝试。

-   •

    数据竞争自由：验证器旨在确保程序对内核状态的访问没有数据竞争。它强制要求任何对内核状态的操作都必须通过实现适当同步的辅助函数进行。然而，验证器不会诊断程序自身拥有的内存（例如 eBPF 映射的值）访问中的数据竞争，因为这不会影响内核的运行时完整性。

-   •

    终止性：验证器对程序所有路径上将要探索的最大指令数设置了一个限制，称为指令复杂度限制，旨在确保所有程序都能终止。如果程序在此限制内未能在所有路径上证明其终止性，验证器将拒绝它。这可能是由于无限循环、未证明终止性的无界循环，或者仅仅是因为程序过大。

-   •

    死锁自由：验证器旨在确保程序没有死锁。根据定义，死锁需要两个并行执行的程序以相反的顺序持有两个锁。为了实现死锁自由，验证器简单地禁止在程序的任何时刻同时持有超过一个锁。

维护执行上下文不变性：验证器检查程序是否维护了内核中执行上下文的所有不变性。换句话说，程序的执行不得违反现有内核代码的不变性和假设。每当引入对新内核钩子的支持时，这些信息都会被编码到验证器中。

通过界定这些安全属性，我们定义了验证器对 eBPF 程序强制执行的当前技术水平。然而，必须认识到这些标准并非一成不变；相反，这是一项持续进行的工作，旨在保护内核中 eBPF 程序的完整性和安全性，并将随着生态系统的变化和新方法的探索而定期更新，以反映该领域的动态特性。

### 5.2 eBPF 验证器

为了强制执行安全属性（），eBPF 验证器扮演着重要角色。eBPF 验证器是 eBPF 程序的静态分析器。当程序加载到内核中时，它会被调用，其任务是确保程序在内核上下文中执行是_安全_的。一旦确定安全，验证器就会将字节码提交给 JIT 编译，在那里它被转换为原生机器指令。然后，程序可以附加到许多可用的内核钩子之一，开始执行。

验证器在 eBPF 字节码级别对程序执行静态分析。它可以访问程序的 BTF（）调试信息，这些信息是在从高级语言编译到 eBPF 字节码期间生成的。这种在 eBPF 字节码和 BTF 上操作的设计选择使得 eBPF 验证器可用于用多种高级语言编写的程序。

程序的验证涉及四个主要阶段，如图  所示。第一阶段验证程序的控制流图（）。第二阶段对程序执行详尽的符号执行，以确保其是_安全_的（）。此后，第三阶段在程序提交给最后一个阶段的即时编译器（）之前，执行优化和转换（）。以下各节描述了验证器的各个阶段，解释了验证器如何强制执行安全属性。

![参见标题](articles/a52/images/a52-004.png)

图 4：eBPF 验证过程的四个主要阶段

## 6 控制流图的验证

验证器首先分析程序的控制流图（CFG）。CFG 中的指令表示为节点，不同形式的控制流表示为边。除第一条指令外，所有指令都至少有一条传入的控制流边。除 EXIT 外，所有指令也有一条传出的直通控制流边，指向下一条指令。对于无条件 JUMP 指令，直通边指向它们跳转到的指令。对于 CALL 和条件 JUMP 指令，有一条额外的传出_分支_控制流边指向分支目标。对于 CALL 指令，分支控制流边指向被调用者的第一条指令。对于条件 JUMP 指令，它指向其分支目标指令（当条件为真时）。

验证器使用深度优先搜索算法遍历程序的 CFG（）。这使其能够标记所有可达指令以及用于访问它们的控制流边。仅完成遍历就足以通过检查指令是否未被访问来检测程序中任何不可达的指令。此外，在遍历 CFG 时，它会跟踪状态剪枝点。

验证器检查以下属性，并拒绝不符合这些属性的程序：

-   •

    确保没有无限循环或具有无法静态确定的复杂终止条件的循环。

-   •

    确保程序中不存在不可达的指令。

-   •

    确保所有子程序以 EXIT 或 JUMP 指令结束，即不会自动直通到下一个子程序。

#### 状态剪枝。

验证器对 eBPF 程序执行精确的符号执行（详见）。然而，当存在多个分支条件导致需要探索多条路径时，这种方法可能非常昂贵。不同的状态约束、寄存器和栈的符号值与具体值必须在不同的验证器状态中维护。因此，路径爆炸问题也转化为了状态爆炸问题。由于验证算法的复杂度限制涉及所有可能路径中探索的指令，更大更复杂的程序会更容易触及这个限制。

为了缓解这类可扩展性问题，eBPF 验证器实现了状态剪枝方法，借鉴了 Boonstoppel 等人 \\] 的 RWSet 分析技术中的思想。这包括在探索程序时，通过检测变量的**活跃性**来剪枝冗余的路径遍历。其思想是在当前程序状态与已经探索过的、经过程序中同一点的程序状态之间，建立程序副作用方面的等价性。在这种状态等价性检查中，验证器会跳过那些在后续基本块中未使用的变量。这些剪枝点就是程序中的指令，每当验证器在探索路径时遇到它们，就会存储这些点的状态并进行等价性比较。

程序会被标注上剪枝点，验证器的当前状态将在这些点被保存。之后，当验证器在探索另一条路径时到达同一个剪枝点，它会遍历那些已经完整探索过的检查点状态，并将当前状态与它们进行比较。

这样做的目的是建立状态等价性，这一属性考虑的是：给定一个已经验证为安全的旧检查点状态，从程序安全性的角度来看，它是否可以认为与当前状态等价。如果该属性成立，那么验证器就无需继续探索当前路径，因为从这个点开始的程序，对于一个等价的验证器状态而言，已经被验证为安全。否则，验证器会继续探索当前路径，直到下一个剪枝点，在那里重复此步骤，或者遇到 BPF_EXIT 指令。

## 7 符号执行

验证器的第二遍遍历对 eBPF 字节码进行符号执行。为了确保安全性（如前文所定义），验证器必须穷尽地探索程序中所有可行的路径，并精确地跟踪控制流中每一点上的栈状态（字节级粒度）和程序寄存器状态。注意，第一遍遍历（）已经确保了 CFG 中的所有点都是可达的。

符号执行中的状态跟踪，对于每条被探索的路径，以三元组 (S^={stmt},σ,π) 的形式定义。{stmt} 表示在符号执行当前路径时访问过的指令列表。σ 是一个符号存储，它将**程序变量**（此处指 eBPF 寄存器和栈）映射到符号值或具体值，并跟踪相关的类型信息。最后，π 表示路径状态，它包含了在路径探索过程中维护的额外状态信息。在 eBPF 的上下文中，这些条件维护了路径探索期间收集的数据流信息。例如，π 维护了精度标记，以了解哪些变量需要被精确跟踪（）、程序中的锁持有区域。除了在所有路径上跟踪这个三元组之外，验证器还会缓存状态 (σ,π)，方法是在第一遍遍历（）中计算出的剪枝点处对它们进行检查点保存。在 eBPF 验证器符号执行遍的上下文中，我们称之为验证器状态。

验证器从程序的第一条指令开始路径探索，通过设置符号存储来启动。在初始状态下，只有寄存器 r1 有值。它持有一个指向上下文对象的指针，每个程序在内核中被调用时都会收到这个对象；所有其他寄存器为空，栈未初始化。上下文指针所指向对象的内部结构取决于程序类型。此后，验证器开始逐条指令地符号执行程序，并持续更新验证器状态。

当验证器遇到条件跳转指令时，它首先尝试基于符号存储 σ 中操作数寄存器的值来预测将走哪个分支。如果无法预测分支条件的求值结果，验证器会通过将当前验证器状态分叉为两个来拆分探索路径。然后它继续探索分支中的一条路径，并将另一条路径加入工作列表以供后续探索。每条路径探索中的验证器状态都会根据分支条件的真值赋值包含关于程序状态的额外信息。操作数寄存器的符号值将被更新以获得更高的精度。

不幸的是，对于包含循环等分支结构的程序，需要探索的路径数量呈指数级增长，从而引发路径爆炸。为了保持验证任务的可处理性，验证器采用了一种称为状态剪枝的方法，以减少需要探索的路径数量。正如我们在中讨论的，这又回到了验证器在 CFG 验证阶段标记的剪枝点。现在我们详细讨论符号执行所需的各个组成部分。

### 7.1 符号状态

验证器状态中的符号存储 σ 跟踪关于寄存器和栈状态的以下信息：

-   •

    它跟踪寄存器中的值或栈中的数据（按字节粒度）是标量还是指针。

-   •

    对于标量，验证器跟踪精确的整数边界。这意味着验证器不会基于访问某个语句来过度近似范围。

-   •

    对于指针，验证器跟踪其指向的对象类型、指针在可访问内存区域中的偏移量，以及解引用该指针有效的长度。

验证器中的路径状态 π 在每个剪枝点跟踪以下信息：

-   •

    活跃性跟踪：验证器就地执行活跃变量分析，反向传播哪些寄存器是活跃的。

-   •

    标量精度：除了活跃性之外，验证器还跟踪在需要精度跟踪的上下文中（如跳转目标和辅助函数调用）后续使用的标量值。持有活跃但无需精确的标量值的寄存器也有助于剪枝冗余的路径探索。

-   •

    资源跟踪：π 还跟踪资源，如已分配的内存区域、引用计数和程序中特定部分持有的自旋锁，以确保它们在程序终止前及时释放。它支持管理各种机制，包括锁跟踪与同步、内核对象引用管理以及内存分配与释放。

-   •

    指针对齐：验证器检查寄存器类型和指针的对齐方式，以防止因可变偏移量导致的内存访问对齐错误。它审查单次操作中从内存读取或写入的数据量。此外，它还强制对栈指针进行对齐检查，因为这依赖于对栈溢出的跟踪。任何未对齐的栈访问都可能导致溢出寄存器的损坏，从而带来潜在的利用威胁。

### 7.2 指令模拟

eBPF 指令集定义了所有指令类型、其预期的操作数和预期行为。所有指令都被编码为验证器中的转移函数，该函数接受初始状态 Ŝ₀ 并返回新状态 Ŝ₁。如果任何模拟的转移导致错误，则验证失败。

现在我们讨论验证器中每个指令类别的建模方式。

#### 算术运算

在操作码有效的情况下，该函数会进一步检查源操作数和目标操作数的有效性，确保用作源操作数的寄存器可读，且用作目标操作数的寄存器可写。如果源寄存器和目标寄存器都有效，则会处理涉及指针和标量的算术运算，并为所有 _32/64 位_ ALU 操作计算新的有符号和无符号边界，但 BPF_END、BPF_NEG 和 BPF_MOV 操作除外，详见。

#### 加载与存储指令

存储指令有两种操作模式。BPF_STX 类接受一个寄存器操作数，其值将被存储；而 BPF_ST 使用立即数作为源操作数。目标操作数始终是一个寄存器，其类型为指向内存区域的指针。虽然每种指针类型的处理方式不同，但总体上它们都共享一些高级属性。首先，执行存储的实际偏移量是通过累加存储指令中指定的偏移量和与目标寄存器关联的符号或具体偏移值来形成的。

#### 值跟踪

值追踪（Value tracking）通过分析寄存器与栈槽（stack slot）的值并施加约束，确保 eBPF 程序中内存操作的安全性与正确性。每个寄存器的状态都会被仔细观测，并根据其内容分配特定类型。例如，若寄存器尚未被写入，其类型为 NOT\_INIT；若持有非指针的标量值，则为 SCALAR\_VALUE。当存在指针时，它们会被归类为 PTR\_TO\_CTX 或 PTR\_TO\_MAP\_VALUE 等多种类型。此外，指针可进行算术运算，从而产生固定或可变偏移量。验证器会追踪这些偏移量，并相应调整其最小值和最大值。对寄存器类型与指针偏移量的这种洞察，确保 eBPF 程序中的内存访问限定在指定区域内，并符合安全约束。

#### 数值抽象域（Numerical Abstract Domain）

Tnum 是一种抽象区间，用于近似表示变量可能存储的值集合。eBPF 验证器利用它来检查读写操作期间内存使用的有效性。Tnum 是一个 64 位值，带有一个掩码，用于指示可能的取值范围。在 tnum 的二进制表示中，每个比特位可被设置为 1、0 或未知 \\]，分别表示精确值、已知范围或未知范围。验证器还使用区间抽象（interval abstraction）来追踪寄存器常量，以确定每个寄存器在任意时刻的最小和最大可能值。通过分析这些数据，验证器可以检测潜在的内存越界访问，并防止其在程序执行期间发生。关于验证器数值抽象域的完整形式化描述（包括其正确性与最优性的证明），请参考 Vishwanathan 等人的工作 \\]。

#### 条件跳转与无条件跳转

在 eBPF 架构中，跳转分为无条件跳转和条件跳转两类。无条件跳转通过在当前指令位置加上一个固定偏移量，将程序计数器移动到新指令处。该偏移量可正可负，从而支持向前或向后跳转，只要跳转范围在程序边界内且避免循环即可。

条件跳转则依赖于运行时条件，该条件涉及对某些变量或寄存器的求值。若条件求值为真，程序计数器会按特定偏移量调整，以到达新指令；若条件为假，则继续执行下一条顺序指令。因此，无条件跳转基于固定偏移量遵循预定路径，而条件跳转则根据所评估条件是否满足来调整路径 \\]。

#### 函数调用

不同类型的 eBPF 程序可访问不同的函数集合，这反映了它们特定的使用场景。eBPF 程序中的函数调用扩展了其功能。为确保安全，验证器会执行严格检查，保证函数以有效参数被调用。此过程包括检查用于函数参数的寄存器（如 r1 - r5）是否与预期类型匹配，仅允许调用已知函数，并禁止函数调用与动态链接 \\]。

在函数内部临时使用的寄存器（称为调用者保存寄存器或易失寄存器）在函数调用后无需保留其值。因此，若调用者后续需要这些值，则需自行保存。相反，被调用者保存的寄存器 r6 - r9 必须在函数调用前后保持其值不变。验证器的符号执行过程确保这些规则得到遵守，从而增强函数调用的安全性。

验证器会检查程序状态是否具有足够的精度，以证明无需进一步展开。这指的是准确捕获证明程序安全性所必需的关键状态部分。当达到精度要求时，意味着验证器对程序状态（尤其是影响安全敏感操作的方面）有了稳定且详细的理解。在这种情况下，诸如循环展开等进一步操作便不再必要。展开通常用于探究程序的不同可能行为，但若验证器已获得足够信息来确保安全，则可跳过此过程。

### 7.3 循环

验证器主要支持两种形式的循环。第一种是程序内边界已知的循环。第二种是验证器遇到边界未知的循环。

#### 有界循环（Bounded Loops）

有界循环的验证通过展开循环来完成。验证器会持续展开，直到穷尽所有迭代，或达到指令复杂度上限。因此，不会出现因展开到固定边界（可能小于实际边界）而引发的问题，验证器也无需担心因未探索剩余迭代而丢失精度。

#### 无界循环（Unbounded Loops）

在验证器中，无界循环的验证依赖于特殊的辅助函数。通常，这仅受 bpf\_iter 辅助函数支持，这些函数用于初始化迭代器对象、从迭代器获取下一个元素并销毁它。典型的设置是在循环前后分别初始化和销毁迭代器对象，并使用返回下一个元素的辅助函数的返回值来继续循环迭代。验证器知道该辅助函数最终会返回一个终止迭代的元素，因此无需自行证明循环的终止。

此时，唯一相关的属性是确保验证器能够精确追踪程序状态，即使此类循环体已执行了未知次数。由于展开到固定界限存在局限性（可能发生提前终止展开），验证器采用状态剪枝逻辑来判定当前状态已具备足够的精度，从而证明无需进一步展开。直到此类无界循环的展开过程收敛，并在检查循环条件（以决定是跳出还是继续迭代）的位置执行状态剪枝之前，验证器会持续探索。如果循环在达到指令复杂度限制前仍未收敛，则程序被拒绝。

由于验证器依赖状态剪枝来建立代表无界循环体不同迭代的验证器状态之间的等价性，它需要知道哪些寄存器和栈槽位实际需要精度，以增加收敛的可能性。为此，验证器在首次遇到循环条件时，会先对剩余程序进行深度优先探索。一旦它完成一次循环后的程序探索，所有精度和活跃性标记都会被传播到相关剪枝点的检查点状态中。这使得验证器能够更积极地执行状态剪枝以实现收敛。

#### 路径爆炸

当循环体简单时，上述两种循环处理方式都很有效。然而，当循环体包含分支时，验证器会遇到困难。对于每个这样的分支，当验证器展开循环体时，它必须分叉状态以跟随分支条件的两条路径。如果其中一条路径导致循环终止，它将在每次迭代中继续探索程序的其余部分。当循环体内存在分支条件时，状态数量呈指数级增长，并且剪枝机会通常会被错过，因为每个状态都需要特定寄存器和栈槽位的精度，而这些对于不同路径而言是不同的。这是当前验证器的一个主要限制，一旦达到指令复杂度限制，它就会在路径爆炸下直接放弃。

### 7.4 资源管理

验证器的资源管理逻辑负责追踪为特定验证器状态创建的符号资源，并确保在探索的路径终止时这些资源已被销毁。简单来说，这意味着一个 eBPF 辅助函数可以负责在验证器状态中获取引用，而另一个 eBPF 辅助函数则负责释放它。这被映射到多个更高级的获取-释放模式，例如获取和释放内核对象的引用计数、分配和释放内存、获取和放弃对象的所有权。将验证器级别的引用映射到 eBPF 辅助函数返回的值，可以强制要求在程序退出前释放所有已获取的资源。每个引用的唯一标识符会在调用引用获取型 eBPF 辅助函数后附加到寄存器 r0 上。然后，相同的指针值作为参数传递给引用释放型 eBPF 辅助函数，该函数会释放与该标识符对应的引用状态。验证器实现了对这些引用的精确追踪，并在遇到 BPF\_EXIT 指令后发现存在未释放的引用状态时发出警告。在这些资源中，验证器会追踪持有的自旋锁，并确保避免死锁。目前，每个程序一次只能持有一个自旋锁，并且必须在程序结束前释放同一个锁。通过确保每个程序一次只持有一个 eBPF 自旋锁，也消除了死锁的可能性。在验证器状态中，验证器会为持有给定 eBPF 自旋锁的内存区域关联一个唯一标识符，并记住该标识符。必须将指向同一内存区域的指针传递给解锁函数，以释放验证器状态中的自旋锁，从而确保加锁和解锁调用之间没有不匹配。

## 8 验证后优化

对 eBPF 程序完成符号执行并通过安全判定后，每个程序还会经历一系列验证后优化与修正，作为程序优化与修正阶段的一部分。本节将讨论这些内容。

### 8.1 死代码消除

在符号执行过程中，当验证器能通过分析程序数据流确定某个条件分支永远不会被执行时，它不会探索条件跳转指令中未被选中的分支。每条至少被模拟过一次的指令都会被标记为"已见"。因此，一旦验证器能断定某条指令在运行时永远不可达，就可以安全地从程序中消除这些死指令。

程序中的某些条件可能直到验证阶段才能被解析（例如，程序加载时内核的配置选项值）。因此，由于 eBPF 验证器拥有更丰富的数据流信息，它能比编译器更激进地消除程序中的死代码。验证器充分利用了这一优化机会，主要目的是提升 eBPF 程序在不同内核版本间的可移植性（针对不同版本或配置采用不同代码路径），并减少始终不被执行的分支和条件跳转带来的运行时开销。对于运行在内核延迟关键路径上的程序（例如 XDP），由于纳秒级的执行要求 \\]，死代码消除对于节省宝贵的 CPU 周期至关重要，同时还能保留程序中在加载时解析的条件回退能力。

### 8.2 内联与指令重写

在某些情况下，直接调用的开销会逐渐累积。当底层操作的工作量极小，以至于调用函数来完成该操作的开销反而高于直接执行指令时，就会出现这种情况。这也适用于对时序敏感的操作，例如 bpf\_jiffies64 辅助函数。然而，eBPF 辅助函数也用于强制 API 使用规范和程序上下文不变性。验证器不允许程序直接操作内核数据结构。在这种情况下，它会透明地替换辅助函数调用指令，并替换为一组实现等效功能的 eBPF 汇编指令。这种技术常用于映射访问。在程序验证期间，验证器能静态地知道程序有权访问哪些 eBPF 映射对象。因此，当程序调用操作这些映射的 eBPF 辅助函数（例如 bpf\_map\_lookup\_elem、bpf\_map\_update\_elem 和 bpf\_map\_delete\_elem）时，验证器通过在验证期间知道映射的类型，可以透明地将这些 eBPF 辅助函数对映射操作的间接调用，转换为对底层映射实现的直接调用。

![参见说明](articles/a52/images/a52-005.png)

图 5：展示 eBPF 指令翻译为本地机器码的过程概览

## 9 即时编译

在完成验证后优化之后，所有 eBPF 程序在启用执行前都会经过即时编译（JIT）转换为本地机器指令。JIT 编译器利用 eBPF ISA 与硬件 ISA 之间的紧密等价性，将 eBPF 指令直接翻译为底层机器指令。编译过程对每个子程序分别进行，可分为如图  所示的四个主要步骤：

-   •

    镜像分配：估算 JIT 镜像的大小，并分配内存用于写入翻译后的本地机器指令。

-   •

    生成序言：生成内核安全调用 eBPF 程序所需的代码。这包括保存帧指针并将被调用者保存的寄存器压入栈中。

-   •

    生成主体：生成将每条 eBPF 指令翻译为本地机器指令的代码。对于持有不可信指针的寄存器上的加载指令，会进行特殊处理。JIT 编译器会准备一个以指令为索引的异常表，运行时任何因无效访问导致的页错误，都会通过查找此表自动解决，模拟加载零值内存，从而避免内核崩溃。

-   •

    生成尾声：生成撤销序言的代码，即恢复帧指针并从栈中弹出被调用者保存的寄存器。作为安全措施，最终的 JIT 镜像会被设置为只读，以防止后续修改内存。

当启用额外加固时\\]，JIT 编译器会采用**常量盲化**作为缓解措施。对于每条使用立即数作为操作数的指令，该立即数会与一个随机常量进行异或运算，然后移入 JIT 专用的内部 eBPF 寄存器（rAX）。随后，rAX 再次与同一常量进行异或运算\, \]，而原指令在翻译时会被修改为使用 rAX 寄存器作为操作数。这会改变翻译后生成的 JIT 映像中的立即数值，使所有 JIT 喷射攻击尝试失效\\]。

## 10 使用场景

我们阐述 eBPF 在 Linux 内核内外服务的各种使用场景。

### 10.1 网络

我们现在重点介绍 eBPF 程序在网络领域实现的若干关键功能，通过 Linux 内核中可定制的钩子，使开发者能够实现高性能任务、确保灵活性并提升效率。

-   •

    XDP 与 TC：针对 XDP\\] 和 TC 钩子\, , \] 的程序通过绕过内核网络栈执行高性能网络包处理，同时仍能访问其状态。这包括以高速率丢弃数据包以缓解 DDoS 攻击\, \]、负载均衡、实现网络功能\\]、将流量重定向到不同 CPU 或网络设备，或直接重写并传输数据包而无需经过内核。

-   •

    Socket 查找：此钩子允许程序选择接收发往本地交付的网络数据包的套接字\, \]。这使得可以将来自任意 IP 地址和端口对的数据流导向单个套接字，而无需为每个地址端口对使用单独的套接字，从而影响套接字查找的可扩展性。

-   •

    Socket Reuseport：此钩子允许程序从绑定到同一 IP 地址和端口的一组重用套接字中选择一个。通过 eBPF 的可编程性可以实现更明智的选择，例如优先考虑 NUMA 局部性、套接字之间的连接迁移\\]，或基于数据包内的内容进行选择。

-   •

    控制组：控制组钩子允许程序逻辑上绑定到容器上下文。入口和出口钩子允许过滤流量。出口钩子还允许通过设置数据包的最早离开时间\\]来限制出站带宽。还存在用于控制路径操作的其他钩子。针对 bind、connect、sendmsg、getsockname、getpeername 系统调用的钩子允许实施策略并操作用户空间传入的本地或远程地址。针对 setsockopt 和 getsockopt 的钩子允许根据所需策略更改和设置额外的套接字选项\\]。

-   •

    用户级协议：ULP 钩子（也称为 SK\_MSG）允许在套接字发生 sendmsg 或 sendfile 操作时调用 eBPF 程序。这些程序用于对正在发送的每个消息的有效载荷实施策略\\]。与 kTLS\\] 配合使用时，即使对于加密流量，也能提供 ULP 层策略的透明实施\\]。

-   •

    拥塞控制：eBPF 程序可以注册为 TCP 拥塞控制操作的回调函数\\]，从而在生产环境中实现更快的实验、数据收集以及自定义拥塞控制算法的迭代。

-   •

    Socket 操作：这些钩子允许将 eBPF 程序附加到 TCP 套接字的状态转换事件，例如监听、连接、主动连接与被动连接建立、TCP 头部选项\, \]。它允许使用对端地址动态选择套接字选项和拥塞控制设置、重传超时时间、最大确认延迟超时时间，并操作 TCP 头部选项。

### 10.2 性能分析

应用程序使用附加到 perf 事件的 eBPF 程序从硬件性能计数器收集数据，并捕获内核和用户空间的堆栈跟踪。由于其低开销，eBPF 被用于多个持续性能分析应用\\]，而不会显著降低工作负载性能。

### 10.3 跟踪

通过附加在函数入口和出口处执行的 eBPF 程序，可以跟踪内核函数和跟踪点。这些程序可以访问内核函数或跟踪点的所有参数。低开销的插桩（由于运行时代码修改以发出对程序的直接调用）使得即使对于高性能生产工作负载，运行时跟踪也变得切实可行。大量工具利用此功能执行运行时数据收集、性能分析以及内核子系统的性能剖析\, \]。

### 10.4 安全

LSM BPF 子系统 \, \] 允许将 eBPF 程序挂载到内核中的 LSM 钩子上。可编程的 LSM 钩子支持实施安全策略和系统审计。对象本地存储映射 \\] 用于将策略特定数据与作为 LSM 钩子主体的内核对象（例如 cgroups、inode、套接字等）关联起来。此外，LSM BPF 程序可以挂载到 cgroup 上下文中，以将策略范围限制在该 cgroup 内 \\]。这些能力使 LSM BPF 成为灵活构建更高级安全框架的基本构建模块 \\]。

### 10.5 新兴应用

下面列出了一些新兴的应用和创新，其中 eBPF 被用于扩展 Linux 内核中传统用例之外的功能。

-   •

    设备驱动：HID-BPF 框架 \\] 允许使用 eBPF 程序实现 HID 设备驱动的部分功能，以过滤事件、在不修改内核的情况下修复驱动问题，并注入额外的输入事件。

-   •

    调度：ghOSt 调度器 \\] 尝试通过使用 eBPF 在共享内存上通信调度事件，将调度委托给用户空间应用程序。SCHED-EXT \, \] 采用了不同的方法，完全在 eBPF 程序中将调度逻辑实现为 Linux 调度器的同步回调。

-   •

    存储：XRP \, \] 通过将 eBPF 程序挂载到 NVMe 驱动层来加速存储应用程序。这些程序随后直接发起读操作，绕过内核的存储栈，同时保持文件系统状态同步。

## 11 挑战

在本节中，我们重点关注 eBPF 当前设计所面临的各种挑战。

### 11.1 可用性

处理将 eBPF 程序连接到 Linux 内核中挂载点的复杂性可能颇具挑战。理解各种可用的钩子点、判断它们对特定任务的适用性，以及将 eBPF 程序与它们无缝集成，都需要对内核细节和 eBPF 方法论有深刻的理解 \\]。

此外，详尽文档和用户友好开发工具的匮乏加剧了这些可用性障碍。开发者常常难以找到相关的资源和指导，这阻碍了他们在 eBPF 开发工作中的进展和效率。而且，不同内核版本之间的兼容性和稳定性也存在问题。内核 API 或钩子位置的变更可能会破坏 eBPF 程序的行为，迫使开发者不断调整代码以保持兼容性。这种持续的调整引入了不必要的复杂性和开销 \\]。

### 11.2 验证器的可扩展性

一个更具可扩展性的验证器直接转化为 eBPF 能力的增强，因为更多有效的程序可以通过它。当前验证器的静态分析理论不足以处理路径爆炸的极端悲观情况。对循环的可扩展处理对于提高程序的表现力也至关重要。除了展开之外，还需要进一步探索诸如循环不变分析 \\] 或摘要等技术。

### 11.3 验证器的正确性

eBPF 的安全保证依赖于验证器实现的正确性和可靠性。eBPF 验证器作为决定程序是否可安全执行的最终仲裁者，本身也带来了一系列问题。首先，验证器在分析过程中不能过于保守，因为这会导致大量有效且安全的程序被拒绝。其次，验证算法理想情况下应在固定时间内终止，而不会在程序的符号执行过程中突破复杂性限制。

在实践中，验证器可以使用前面  中描述的算法在很大程度上最小化这些棘手问题的影响。验证算法中的任何逻辑错误、因急于进行冗余路径剪枝而未能考虑未探索路径中的不安全程序行为，或未能正确捕获和强制执行内核特定不变量，都会直接导致不安全或恶意的 eBPF 程序通过验证器，从而破坏 eBPF 强大的安全保证。验证器代码库的复杂性和庞大体积，加上每个内核版本中为满足不断增长的用例需求而进行的高频率更改，使得维护验证逻辑的正确性对 eBPF 开发者来说成为一项日益艰巨的任务。

### 11.4 形式化验证

目前尚未对验证器及其安全保障是否完备进行过全面的正式研究。这仍然是一个开放的研究问题，同时由于验证器支持大量特性，也是一项艰巨的任务。每个内核版本中对验证器代码库的高频修改进一步加剧了难度 \\]。

尽管如此，目前已有一些有前景的尝试。Vishwanathan 等人 \\] 对验证器的数值抽象域（）进行了形式化规约，并提供了可靠性和最优性证明。该工作的一部分已被 Linux 内核采纳 \\]。Bhat 等人 \\] 创建了一个自动化形式验证框架，该框架根据描述正确性不变量的规约，验证范围分析逻辑（）的 C 语言实现的正确性。Nelson 等人 \\] 创建了 Serval 框架，为 eBPF 指令集生成了一个自动化验证器。Nelson 等人 \\] 还应用自动化证明技术，通过构建 JIT 正确性规约来验证 eBPF 的 JIT 实现。

### 11.5 安全性

从过去报告的漏洞中，eBPF 错误影响内核安全、完整性和安全性，进而影响系统其余部分的关键性是不言而喻的，这些漏洞反复将其滥用在非特权模式下作为强大的利用向量 \\]。因此，eBPF 开发者选择默认禁用非特权模式 \\]，即使显式启用，也极其严格地限制，以减少内核暴露给不受信任且可能恶意用户的攻击面。因此，如今的 eBPF 在很大程度上仅在可信用户模型下有用。

在 Linux 5.8 中引入的 CAP\_BPF 旨在将 BPF 功能与更广泛的 CAP\_SYS\_ADMIN 能力分离。总体思路是，拥有此能力的用户能够（除其他外）创建 bpf 映射或加载 SK\_REUSEPORT 程序。然而，加载网络和跟踪程序仍然分别需要 CAP\_NET\_ADMIN 和 CAP\_PERFMON 等能力，这突显了在某些 eBPF 操作中持续需要提升权限。

改进 eBPF 验证器和 JIT 实现的正确性保证，除其他外，可能允许放宽对非特权模式下 eBPF 程序的限制，使 eBPF 对更多不需要特权的用例更有用 \\]。

### 11.6 代码复用

eBPF 程序中的代码复用是一把双刃剑，因为一方面有 CO-RE，如  ‣ 3.4 BPF 类型格式 ‣ 3 概述 ‣ Linux 内核中的 eBPF 运行时") 所述，它允许通过在加载时修复数据结构的内存偏移量，在不同的 Linux 版本上使用相同的编译程序。另一方面，尽管 eBPF 程序中允许函数调用，但不支持静态或动态库。这意味着存在于不同源文件中的两个或多个程序可能需要重新实现相同的函数。

## 12 结论

我们考察了 Linux 内核中 eBPF 子系统内不同组件的运行机制，重点关注其提供安全保障的目标，并分析了这些目标的当前实现。我们讨论了 eBPF 生态系统中的各种组件如何协同工作，以实现用户用来提高系统性能、实现可观测性、安全性和监控基础设施，以及构建高性能网络应用的增强能力。我们讨论了关于 eBPF 当前方向和未来进展的挑战，以及呈现出的开放研究问题。

eBPF 自引入 Linux 内核以来已被广泛采用。它仍在积极开发中。虽然其设计以安全、灵活性和性能为重点，但推动 eBPF 持续演进的主要动力是内核内外部的用户。

更重要的是，我们展示了 eBPF 如何使用户能够重新思考传统的操作系统设计。它允许用户相对轻松且自信地对核心内核子系统进行根本性更改，并以在像 Linux 这样流行的操作系统内核中以前不切实际的方式快速创新。

## 致谢

特别感谢 Kumar Kartikeya Dwivedi，他在启动本文工作及早期撰写过程中发挥了关键作用，但遗憾的是未能参与本稿件的最终准备阶段。本研究由红帽研究（Red Hat Research）在 [https://research.redhat.com/blog/research\_project/security-and-safety-of-linux-systems-in-a-bpf-powered-hybrid-user-space-kernel-world/](https://research.redhat.com/blog/research_project/security-and-safety-of-linux-systems-in-a-bpf-powered-hybrid-user-space-kernel-world/) 项目中资助完成。

## 参考文献

-   \[1\] 10 Developer Challenges Related to eBPF. [https://www.emaallstars.com/ebpf-developer-challenges.html](https://www.emaallstars.com/ebpf-developer-challenges.html). 访问日期：2024-06-09.
-   \[2\] Advanced Network Policy. [https://cilium.io/use-cases/network-policy/](https://cilium.io/use-cases/network-policy/). 访问日期：2024-09-06.
-   \[3\] bpf-helpers(7) — Linux manual page. [https://man7.org/linux/man-pages/man7/bpf-helpers.7.html](https://man7.org/linux/man-pages/man7/bpf-helpers.7.html). 访问日期：2024-06-09.
-   \[4\] BPF maps — The Linux Kernel documentation. [https://www.kernel.org/doc/html/latest/bpf/maps.html](https://www.kernel.org/doc/html/latest/bpf/maps.html). 访问日期：2024-09-06.
-   \[5\] BPF sk\_lookup program — The Linux Kernel documentation. [https://www.kernel.org/doc/html/latest/bpf/prog\_sk\_lookup.html](https://www.kernel.org/doc/html/latest/bpf/prog_sk_lookup.html). 访问日期：2024-09-06.
-   \[6\] BPF Type Format (BTF). [https://docs.kernel.org/bpf/btf.html](https://docs.kernel.org/bpf/btf.html). 访问日期：2024-09-06.
-   \[7\] Classic BPF vs eBPF. [https://docs.kernel.org/bpf/classic\_vs\_extended.html](https://docs.kernel.org/bpf/classic_vs_extended.html). 访问日期：2024-09-06.
-   \[8\] Control Groups. [https://docs.kernel.org/admin-guide/cgroup-v1/cgroups.html](https://docs.kernel.org/admin-guide/cgroup-v1/cgroups.html). 访问日期：2024-09-06.
-   \[9\] HID-BPF — The Linux Kernel documentation. [https://docs.kernel.org/hid/hid-bpf.html](https://docs.kernel.org/hid/hid-bpf.html). 访问日期：2024-09-06.
-   \[10\] It’s crowded in here! [https://blog.cloudflare.com/its-crowded-in-here/](https://blog.cloudflare.com/its-crowded-in-here/). 访问日期：2024-09-06.
-   \[11\] Kconfig. [https://www.kernel.org/doc/html/latest/kbuild/kconfig-language.html](https://www.kernel.org/doc/html/latest/kbuild/kconfig-language.html). 访问日期：2024-09-06.
-   \[12\] Kernel operations structures in BPF \[LWN.net\]. [https://lwn.net/Articles/811631/](https://lwn.net/Articles/811631/). 访问日期：2024-09-06.
-   \[13\] Kernel TLS offload. [https://docs.kernel.org/networking/tls-offload.html](https://docs.kernel.org/networking/tls-offload.html). 访问日期：2024-06-09.
-   \[14\] KRSI — the other BPF security module \[LWN.net\]. [https://lwn.net/Articles/808048/](https://lwn.net/Articles/808048/). 访问日期：2024-09-06.
-   \[15\] libbpf Overview. [https://docs.kernel.org/bpf/libbpf/libbpf\_overview.html](https://docs.kernel.org/bpf/libbpf/libbpf_overview.html). 访问日期：2024-06-09.
-   \[16\] LSM BPF Programs — The Linux Kernel documentation. [https://docs.kernel.org/bpf/prog\_lsm.html](https://docs.kernel.org/bpf/prog_lsm.html). 访问日期：2024-09-06.
-   \[17\] net, sched: add clsact qdisc \[LWN.net\]. [https://lwn.net/Articles/671458/](https://lwn.net/Articles/671458/). 访问日期：2024-09-06.
-   \[18\] Replacing HTB with EDT and BPF. [https://netdevconf.info//0x14/pub/papers/55/0x14-paper55-talk-paper.pdf](https://netdevconf.info//0x14/pub/papers/55/0x14-paper55-talk-paper.pdf). 访问日期：2024-06-09.
-   \[19\] sysctl. [https://www.kernel.org/doc/Documentation/sysctl/kernel.txt](https://www.kernel.org/doc/Documentation/sysctl/kernel.txt). 访问日期：2024-09-06.
-   \[20\] The extensible scheduler class \[LWN.net\]. [https://lwn.net/Articles/922405/](https://lwn.net/Articles/922405/). 访问日期：2024-09-06.
-   \[21\] Unlocking network performance with xdp and ebpf. [https://medium.com/@kcl17/unlocking-network-performance-with-xdp-and-ebpf-67c712128025](https://medium.com/@kcl17/unlocking-network-performance-with-xdp-and-ebpf-67c712128025). 访问日期：2024-06-09.
-   \[22\] The untold story of BPF | Kernel Recipes 2022. [https://kernel-recipes.org/en/2022/talks/the-untold-story-of-bpf/](https://kernel-recipes.org/en/2022/talks/the-untold-story-of-bpf/), 2022. 访问日期：2024-09-06.
-   \[23\] bpf-next git commit 05924717ac70. [https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=05924717ac70](https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=05924717ac70), 2023. 访问日期：2024-09-06.
-   \[24\] ebpf documentation - loader & verification architecture. [https://ebpf.io/static/1a1bb6f1e64b1ad5597f57dc17cf1350/6515f/go.png](https://ebpf.io/static/1a1bb6f1e64b1ad5597f57dc17cf1350/6515f/go.png), 2024. 访问日期：2024-06-09.
-   \[25\] Linux kernel - ebpf runtime. [https://ebpf.io/infrastructure/](https://ebpf.io/infrastructure/), 2024. 访问日期：2024-06-09.
-   \[26\] Alexei, S. bpf: introduce function calls. [https://lwn.net/Articles/741773/](https://lwn.net/Articles/741773/). 访问日期：2024-06-09.
-   \[27\] Andrii, N. Add support for cgroup bpf\_link. [https://lore.kernel.org/bpf/CAEf4Bzbt\_aVR5HyW\_MuYvxT1fMBKD3xZOw3rEuHtj1i\_T8NO\_g@mail.gmail.com/T/](https://lore.kernel.org/bpf/CAEf4Bzbt_aVR5HyW_MuYvxT1fMBKD3xZOw3rEuHtj1i_T8NO_g@mail.gmail.com/T/). 访问日期：2024-06-09.
-   \[28\] Andrii, N. Introduce pinnable bpf\_link kernel abstraction. [https://lore.kernel.org/bpf/87h7z7t620.fsf@toke.dk/T/](https://lore.kernel.org/bpf/87h7z7t620.fsf@toke.dk/T/), 2020. 访问日期：2024-06-09.

-   \[29\] Athanasakis, M., Athanasopoulos, E., Polychronakis, M., Portokalidis, G., and Ioannidis, S. 魔鬼藏在常量中：绕过浏览器 JIT 引擎的防御。NDSS, 2015.
-   \[30\] Authors, C. BPF 架构 - 对象固定。https://docs.cilium.io/en/latest/bpf/architecture/#object-pinning, 2024. 访问时间：2024-06-09.
-   \[31\] Authors, C. eBPF 数据路径介绍。https://docs.cilium.io/en/stable/network/ebpf/intro/, 2024. 访问时间：2024-06-09.
-   \[32\] Bavendiek, S. 基于复杂度度量的 Linux 内核攻击面分析。https://www.ndss-symposium.org/wp-content/uploads/2017/09/03\_2\_0.pdf, 2021年4月. 访问时间：2024-06-09.
-   \[33\] Berlakovich, F., Neugschwandtner, M., and Barany, G. 看，没有常量：GraalVM 中的实用常量盲化。第十五届欧洲系统安全研讨会论文集, 2022, pp. 36–42.
-   \[34\] Bershad, B. N., Savage, S., Pardyak, P., Sirer, E. G., Fiuczynski, M. E., Becker, D., Chambers, C., and Eggers, S. SPIN 操作系统中的可扩展性、安全性与性能。第十五届 ACM 操作系统原理研讨会论文集, 1995, pp. 267–283.
-   \[35\] Bertin, G. XDP 实践：将 XDP 集成到 DDoS 缓解管道中。Linux 网络技术会议, Netdev, 2017, 第2卷, The NetDev Society, pp. 1–5.
-   \[36\] Bertrone, M., Miano, S., Risso, F., and Tumolo, M. 使用 eBPF iptables 加速 Linux 安全。ACM SIGCOMM 2018 会议海报与演示论文集, 纽约, NY, USA, 2018, SIGCOMM '18, 美国计算机协会.
-   \[37\] Bhat, S., and Shacham, H. Linux 内核 eBPF 验证器范围分析的形式化验证.
-   \[38\] Boonstoppel, P., Cadar, C., and Engler, D. RWset：在基于约束的测试生成中攻击路径爆炸。理论与软件实践会议论文集，第14届工具与算法构建与分析国际会议, 柏林, 海德堡, 2008, TACAS'08/ETAPS'08, Springer-Verlag, p. 351–366.
-   \[39\] Borkmann, D. 使用 tc 的 cls bpf 实现高级可编程性与最新更新。Proc. NetDev 1, 2016. 东京, 日本.
-   \[40\] Borkmann, D. 使用 cls bpf 实现 tc 分类器完全可编程。Proceedings of netdev 1, 2016. 塞维利亚, 西班牙.
-   \[41\] Borkmann, D., and Fastabend, J. 结合 kTLS 与 BPF 实现内省与策略执行。Linux Plumbers 会议, 2018, 第18卷.
-   \[42\] Cilium. BPF 架构。https://docs.cilium.io/en/latest/bpf/architecture/. 访问时间：2024-06-09.
-   \[43\] Corbet, J. 将 eBPF 程序附加到套接字 \[LWN.net\]。https://lwn.net/Articles/625224/, 2014. 访问时间：2024-06-09.
-   \[44\] Culic, I., Vochescu, A., and Radovici, A. 基于 Rust 的嵌入式设备安全操作系统的低延迟优化。Sensors 22, 22, 2022, 8700.
-   \[45\] Fastabend, J. bpf，有界循环支持进行中 \[LWN.net\]。https://lwn.net/Articles/756284/. 访问时间：2024-09-06.
-   \[46\] Findlay, W., Somayaji, A., and Barrera, D. BPFbox：使用 eBPF 实现简单精确的进程隔离。2020 年 ACM SIGSAC 云计算安全研讨会论文集, 纽约, NY, USA, 2020, CCSW'20, 美国计算机协会, pp. 91–103.
-   \[47\] Fomichev, S. bpf：cgroup\_sock lsm 风格 \[LWN.net\]。https://lwn.net/Articles/896911/, 2022. 访问时间：2024-05-21.
-   \[48\] Frassetto, T., Gens, D., Liebchen, C., and Sadeghi, A.-R. JITGuard：使用 SGX 强化即时编译器。pp. 2405–2419. 达拉斯, TX, USA.
-   \[49\] Gregg, B. bpftrace 全面介绍。https://www.brendangregg.com/blog/2019-08-19/bpftrace.html, 2019. 访问时间：2024-09-06.
-   \[50\] Høiland-Jørgensen, T., Brouer, J. D., Borkmann, D., Fastabend, J., Herbert, T., Ahern, D., and Miller, D. 快速数据路径：操作系统内核中的快速可编程数据包处理。第14届新兴网络实验与技术国际会议论文集, 纽约, NY, USA, 2018, CoNEXT '18, 美国计算机协会, pp. 54–66.
-   \[51\] Humphries, J. T., Natu, N., Chaugule, A., Weisse, O., Rhoden, B., Don, J., Rizzo, L., Rombakh, O., Turner, P., and Kozyrakis, C. ghost：Linux 调度的快速灵活用户空间委托。ACM SIGOPS 第28届操作系统原理研讨会论文集, 德国, 2021, pp. 588–604.
-   \[52\] Huo, T. Re: \[patchset rfc\] sched: 实现 BPF 可扩展调度器类 - tejun heo。https://lore.kernel.org/bpf/Y5pM0ralEr6coT25@slm.duckdns.org/, 2022. 访问时间：2024-09-06.

-   \[53\] Intel. Introduction to the Storage Performance Development Kit (SPDK). [https://software.intel.com/content/www/us/en/develop/articles/introduction-to-the-storage-performance-development-kit-spdk.html](https://software.intel.com/content/www/us/en/develop/articles/introduction-to-the-storage-performance-development-kit-spdk.html), 2016. 访问日期：2024-09-06.
-   \[54\] iovisor. GitHub - bcc reference guide. [https://github.com/iovisor/bcc/blob/master/docs/reference\_guide.md](https://github.com/iovisor/bcc/blob/master/docs/reference_guide.md). 访问日期：2024-06-09.
-   \[55\] iovisor. GitHub - bpf compiler collection. [https://github.com/iovisor/bcc](https://github.com/iovisor/bcc). 访问日期：2024-06-09.
-   \[56\] iovisor. GitHub - bpftrace. [https://github.com/bpftrace/bpftrace](https://github.com/bpftrace/bpftrace). 访问日期：2024-06-09.
-   \[57\] kernel development community, T. Seccomp BPF (SECure COMPuting with filters). [https://docs.kernel.org/userspace-api/seccomp\_filter.html](https://docs.kernel.org/userspace-api/seccomp_filter.html). 访问日期：2024-01-12.
-   \[58\] kernel Devs, L. Bpf syscall man. [https://man7.org/linux/man-pages/man2/bpf.2.html](https://man7.org/linux/man-pages/man2/bpf.2.html). 访问日期：2024-06-09.
-   \[59\] Kicinski, J., and Viljoen, N. eBPF Hardware Offload to SmartNICs: cls bpf and XDP. Proceedings of netdev 1 (2016). Tokyo, Japan.
-   \[60\] Kicinski, J., and Viljoen, N. Comprehensive XDP off‌load-handling the edge cases. Proceedings of netdev 1 (2017). Seoul, Korea.
-   \[61\] Lameter, C. An overview of non-uniform memory access. Commun. ACM 56, 9 (sep 2013), 59–54.
-   \[62\] LINGUAGLOSSA, D. ebpf offensive capabilities – get ready for next-gen malware. [https://sysdig.com/blog/ebpf-offensive-capabilities/](https://sysdig.com/blog/ebpf-offensive-capabilities/), 2023. 访问日期：2023-05-08.
-   \[63\] Lukken, C., Frascaria, G., and Trivedi, A. ZCSD: a Computational Storage Device over Zoned Namespaces (ZNS) SSDs. arXiv preprint arXiv:2112.00142 (2021).
-   \[64\] Matan, L. The good, bad, and compromisable aspects of Linux eBPF. [https://pentera.io/blog/the-good-bad-and-compromisable-aspects-of-linux-ebpf/](https://pentera.io/blog/the-good-bad-and-compromisable-aspects-of-linux-ebpf/), 2022. 访问日期：2024-06-09.
-   \[65\] McCanne, S., and Jacobson, V. The BSD Packet Filter: A New Architecture for User-level Packet Capture. In USENIX winter (1993), vol. 46. San Diego, CA.
-   \[66\] Miano, S., Doriguzzi-Corin, R., Risso, F., Siracusa, D., and Sommese, R. Introducing smartnics in server-based data plane processing: The ddos mitigation use case. IEEE Access 7 (2019), 107161–107170.
-   \[67\] Miano, S., Risso, F., Bernal, M. V., Bertrone, M., and Lu, Y. A framework for ebpf-based network functions in an era of microservices. IEEE Transactions on Network and Service Management 18, 1 (2021), 133–151.
-   \[68\] Michael J., E. Introduction to the DWARF Debugging Format? [https://dwarfstd.org/doc/Debugging%20using%20DWARF-2012.pdf](https://dwarfstd.org/doc/Debugging%20using%20DWARF-2012.pdf), 2012. \[访问日期：2024-05-14\].
-   \[69\] Nakryiko, A. BTF deduplication and Linux kernel BTF. [https://nakryiko.com/posts/btf-dedup/](https://nakryiko.com/posts/btf-dedup/), 2018. 访问日期：2024-09-06.
-   \[70\] Nelson, L., Bornholt, J., Gu, R., Baumann, A., Torlak, E., and Wang, X. Scaling Symbolic Evaluation for Automated Verification of Systems Code with Serval. In Proceedings of the 27th ACM Symposium on Operating Systems Principles (New York, NY, USA, 2019), SOSP ’19, Association for Computing Machinery, p. 225–242.
-   \[71\] Nelson, L., Geffen, J. V., Torlak, E., and Wang, X. Specification and verification in the field: Applying formal methods to BPF just-in-time compilers in the Linux kernel. In 14th USENIX Symposium on Operating Systems Design and Implementation (OSDI 20) (Nov. 2020), USENIX Association, pp. 41–61.
-   \[72\] Organization, L. K. bpf: Disallow unprivileged bpf by default. [https://lore.kernel.org/bpf/20211027233943.kehyrdbibp2d2u4c@gupta-dev2.localdomain/T/](https://lore.kernel.org/bpf/20211027233943.kehyrdbibp2d2u4c@gupta-dev2.localdomain/T/), 2021. 访问日期：2023-05-24.
-   \[73\] Organization, L. K. eBPF Instruction Set Specification, v1.0. [https://docs.kernel.org/bpf/instruction-set.html](https://docs.kernel.org/bpf/instruction-set.html), 2023. 访问日期：2024-09-06.
-   \[74\] Organization, L. K. eBPF Syscall. [https://docs.kernel.org/userspace-api/ebpf/syscall.html](https://docs.kernel.org/userspace-api/ebpf/syscall.html), 2023. 访问日期：2024-06-09.
-   \[75\] Organization, L. K. eBPF verifier. [https://docs.kernel.org/bpf/verifier.html](https://docs.kernel.org/bpf/verifier.html), 2023. 访问日期：2024-06-09.
-   \[76\] Organization, L. K. verifier.c bpf kernel - kernel/git/torvalds/linux.git. [https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/verifier.c](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/verifier.c), 2023. 访问日期：2023-05-24.

-   \[77\] Ousterhout, A., Fried, J., Behrens, J., Belay, A., and Balakrishnan, H. Shenango: 实现延迟敏感型数据中心工作负载的高CPU效率。载于第16届USENIX网络化系统设计与实现研讨会（NSDI 19）（2019年），第361–378页。
-   \[78\] Park, Y. G., and Goldberg, B. 列表上的逃逸分析。SIGPLAN Not. 27, 7（1992年7月），第116–127页。
-   \[79\] Paul, M. RCU究竟是什么？[https://lwn.net/Articles/773605/](https://lwn.net/Articles/773605/)，2017年。访问日期：2024-09-06。
-   \[80\] Prinz, R. GitHub - rprinz08/hBPF：硬件中的eBPF — github.com。[https://github.com/rprinz08/hBPF](https://github.com/rprinz08/hBPF)。访问日期：2024-09-06。
-   \[81\] Projects, T. L. F. DPDK。[https://www.dpdk.org/](https://www.dpdk.org/)，2021年。访问日期：2024-09-06。
-   \[82\] Rice, L. 学习eBPF。"O'Reilly Media, Inc."，2023年。
-   \[83\] Samsung. 在eBPF中强化恶意代码——内核自我保护分析：理解安全性与性能影响。[https://samsung.github.io/kspp-study/bpf.html](https://samsung.github.io/kspp-study/bpf.html)，2020年。访问日期：2024-06-09。
-   \[84\] Small, C. A., and Seltzer, M. I. Vino：操作系统与数据库研究的集成平台。马萨诸塞州剑桥02138。
-   \[85\] Tejun, H. sched：实现BPF可扩展调度器类。[https://lwn.net/Articles/916290/](https://lwn.net/Articles/916290/)，2022年。访问日期：2024-09-06。
-   \[86\] Traiaia, K. 第002期 | 使用eBPF编程内核。[https://www.kerno.io/blog/programming-the-kernel-with-ebpf](https://www.kerno.io/blog/programming-the-kernel-with-ebpf)，2023年。访问日期：2024-01-12。
-   \[87\] Vernet, D. BPF中的长生命周期内核指针 \[LWN.net\]。[https://lwn.net/Articles/900749/](https://lwn.net/Articles/900749/)，2022年。访问日期：2023-06-09。
-   \[88\] Vishwanathan, H., Shachnai, M., Narayana, S., and Nagarakatte, S. 使用三态数进行可靠、精确且快速的抽象解释。载于第20届IEEE/ACM国际代码生成与优化研讨会论文集（2022年），CGO '22。
-   \[89\] Zhang, I., Raybuck, A., Patel, P., Olynyk, K., Nelson, J., Leija, O. S. N., Martinez, A., Liu, J., Simpson, A. K., Jayakar, S., Penna, P. H., Demoulin, M., Choudhury, P., and Badam, A. 面向微秒级数据中心系统的Demikernel数据路径操作系统架构。载于ACM SIGOPS第28届操作系统原理研讨会论文集（美国纽约州纽约市，2021年），SOSP '21，美国计算机协会，第195–211页。
-   \[90\] Zhong, Y., Li, H., Wu, Y. J., Zarkadas, I., Tao, J., Mesterhazy, E., Makris, M., Yang, J., Tai, A., Stutsman, R., 等. XRP：基于eBPF的内核内存储函数。载于第16届USENIX操作系统设计与实现研讨会（OSDI 22）（美国加利福尼亚州卡尔斯巴德，2022年），第375–393页。
-   \[91\] Zhong, Y., Wang, H., Wu, Y. J., Cidon, A., Stutsman, R., Tai, A., and Yang, J. 面向存储的BPF：一种受外内核启发的方法。载于操作系统热点主题研讨会论文集（美国密歇根州安娜堡，2021年），第128–135页。
-   \[92\] Zohari, A. eBPF性能分析：洞察系统的关键。[https://www.groundcover.com/ebpf/ebpf-profiling](https://www.groundcover.com/ebpf/ebpf-profiling)，2023年。访问日期：2024-01-12。

## 附录 A eBPF 操作

表  列出了常见的 eBPF 操作及其描述 \\]。

表 1: eBPF 操作列表

| 操作 | 描述 |
| --- | --- |
| BPF\_ALU\_ADD | 两个寄存器相加 |
| BPF\_ALU\_SUB | 两个寄存器相减 |
| BPF\_ALU\_MUL | 两个寄存器相乘 |
| BPF\_ALU\_DIV | 两个寄存器相除 |
| BPF\_ALU\_MOD | 两个寄存器取模 |
| BPF\_ALU\_OR | 两个寄存器按位或 |
| BPF\_ALU\_AND | 两个寄存器按位与 |
| BPF\_ALU\_LSH | 寄存器左移 |
| BPF\_ALU\_RSH | 寄存器右移 |
| BPF\_ALU\_NEG | 寄存器值取反 |
| BPF\_ALU\_XOR | 两个寄存器按位异或 |
| BPF\_ALU\_MOV | 将一个寄存器的值移动到另一个寄存器 |
| BPF\_ALU\_ARSH | 寄存器算术右移 |
| BPF\_ALU\_END | ALU 操作结束标记 |
| BPF\_JMP\_JEQ | 相等则跳转 |
| BPF\_JMP\_JNE | 不相等则跳转 |
| BPF\_JMP\_JA | 无条件跳转 |
| BPF\_JMP\_JGT | 大于则跳转 |
| BPF\_JMP\_JGE | 大于或等于则跳转 |
| BPF\_JMP\_JLT | 小于则跳转 |
| BPF\_JMP\_JLE | 小于或等于则跳转 |
| BPF\_JMP\_JSET | 与立即数按位与结果为真则跳转 |
| BPF\_JMP\_CALL | 调用函数 |
| BPF\_JMP\_EXIT | 终止执行 |
| BPF\_JMP\_ALU64 | 执行 64 位算术运算并跳转 |
| BPF\_JMP\_X | 保留供将来使用 |
| BPF\_JMP\_ADD | 将偏移量加到寄存器 |
| BPF\_JMP\_MUL | 将寄存器乘以缩放因子 |
| BPF\_JMP\_NEG | 寄存器取反 |
| BPF\_JMP\_AND | 与寄存器按位与 |
| BPF\_JMP\_OR | 与寄存器按位或 |
| BPF\_JMP\_XOR | 与寄存器按位异或 |
| BPF\_JMP\_MOV | 将寄存器移动到另一个寄存器 |
| BPF\_JMP\_ARSH | 寄存器算术右移 |
| BPF\_JMP\_END | JMP 操作结束标记 |
| BPF\_STX | 存储到内存 |
| BPF\_LDX | 从内存加载 |
| BPF\_ST | 存储值 |
| BPF\_LD | 加载值 |

## 附录 B 控制流图

![参见说明](articles/a52/images/a52-006.png)

图 6：该流程图展示了 eBPF 验证器中用于验证控制流图（CFG）的 check\_cfg()\\] 函数。该函数首先初始化一个栈（S）并标记第一个节点。通过深度优先搜索（DFS），它遍历节点（t）并扫描边（e）。根据遍历状态，边被分类为树边、回边和前向/交叉边。该函数确保所有节点都被遍历，并检查是否存在不可达指令。
