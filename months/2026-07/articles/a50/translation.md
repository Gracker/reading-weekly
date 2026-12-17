# 我最喜欢的所有跟踪工具：eBPF、QEMU、Perfetto、我自建的新工具等等

有没有想过用更多不同的方式去理解程序里在发生什么？本文整理了我用过的大量跟踪方法，可用于各种不同类型的问题。跟踪是我长期以来的兴趣（也是工作），所以其中有些内容对任何读者来说都是新颖有趣的。我可以用文中的两个新工具来担保这一点——这两个工具是我自己做的，此前从未分享过（注意找 *Tooling drop!* 标记）。

在我看来，跟踪的关键部分是：收集系统中发生事件的带时间戳数据，然后最好在时间线 UI 里把数据可视化，而不是只给一份文本日志。首先，我会讲我最喜欢的几种把跟踪数据轻松放进漂亮时间线 UI 的方法，因为这是一项超能力，能让所有其他跟踪工具变得更有意思。然后我会讲获取这些数据的各种方式，从插桩、二进制补丁到处理器硬件特性，应有尽有。

我还会给出一个真实例子：把 eBPF 跟踪与 Perfetto 可视化结合起来，借助几个巧妙的技巧，在庞大的 trace 中诊断尾延迟问题。请留意「eBPF Example」一节。

**注：** 我正在为 Anthropic 的加速器优化团队招人！详情见。

# 轻松把数据可视化到跟踪时间线上

把事件数据放进好看、可缩放的时间线 UI，比大多数人想的要容易得多。下面是我最常用、也最喜欢的方法，几分钟内就能从打日志走到可视化：

```
# from:
print("%d: %s %d" % (event_name, timestamp, duration))
# to:
with open('trace.json','w') as f:
  f.print("[")
  f.print('{"name": "%s", "ts": %d, "dur": %d, "cat": "hi", "ph": "X", "pid": 1, "tid": 1, "args": {}}\n' %
    (event_name, timestamp, duration))
  f.print("]") # this closing ] isn't actually required
```

这就是 [Chromium Event JSON Format](https://docs.google.com/document/d/1CvAClvFfyA5R-PhYUmn5OOQtYMH4h6I0nSsKchNAySU/preview) 的威力。它是一种超级简单的 JSON 格式，支持多种事件类型，也被很多 profile 可视化工具支持。

生成的跟踪文件可以在 Google 的 Perfetto trace 查看器里打开：访问 [https://ui.perfetto.dev/](https://ui.perfetto.dev/)；或者在较老的 Catapult 查看器里打开：在 Chrome 里访问 `chrome://tracing`（对某些 trace 来说它更好用）。你可以[打开 Perfetto](https://ui.perfetto.dev/)，点侧栏里的「Open Chrome Example」来把玩界面。下面截图展示了一个带参数标注和 flow 事件箭头的事件：

![Perfetto 截图](articles/a50/images/a50-001.png)

我和同事在工作中经常这么干，不到一小时就能给新的数据源搞出 trace 可视化，并加入我们不断增长的跟踪工具集。我们有一个 Python 工具，能把 trace 文件变成可点击、永久保存的内网链接，方便在 Slack 里发给同事。搭建起来很容易：编译一份 Perfetto 并上传到你自己控制的文件服务器，把 trace 文件放到服务器上，再用 Perfetto 的 `?url=` 参数生成链接。我们还会把简单的 JSON 载入 Pandas dataframe，写自定义的 trace 分析脚本。

我喜欢 Perfetto 的一点是它用 WebAssembly，能扩展到大约 Catapult 10 倍的事件量（不过会变卡）；再大的 trace 还有原生后端这条退路。它的 [SQL 查询功能](https://perfetto.dev/docs/analysis/common-queries)还能让你用任意谓词在 UI 里查找并标注事件，包括处理 trace 栈的[专用 SQL 函数](https://perfetto.dev/docs/analysis/stdlib-docs)。

**UI 提示**：在 Perfetto 里按 `?` 查看快捷键。我用 `WASD` 和 `CTRL+scroll` 来移动。

### 高级格式：Fuchsia Trace Format

Chromium JSON 格式会产生巨大的文件，对大 trace 来说非常慢，因为它要为每个事件重复字段名和字符串值。Perfetto 还支持 [Fuchsia Trace Format (FTF)](https://fuchsia.dev/fuchsia-src/reference/tracing/trace-format)，这是一种简单的紧凑二进制格式，规范文档写得极好，很容易上手生成二进制 trace。它支持字符串 interning 以避免重复事件名，围绕 64 字节字设计，并支持时钟基准，这样你可以直接写时间戳计数器，让 UI 算出真实时间。

我在 Jane Street 工作时[用它把插桩事件直接以 FTF 写进缓冲区](https://github.com/janestreet/tracing/blob/master/zero/writer.ml)，每个 span 不到 10ns（要不是 OCaml 的限制，本来能接近 4ns）。

### 高级格式：Perfetto Protobuf

另一种同样紧凑、且支持更多特性的格式是 [Perfetto 原生 Protobuf trace 格式](https://github.com/google/perfetto/blob/master/protos/perfetto/trace/perfetto_trace.proto)。它的文档只写在 proto 文件的注释里，稍微难弄明白一点，但如果你有 protobuf 库，生成起来可能更容易。它能用到 Perfetto 的高级特性，比如在 trace 里包含调用栈采样，这是其他格式做不到的。写入速度比 FTF 慢，不过 Perfetto 有一个 [ProtoZero](https://perfetto.dev/docs/design-docs/protozero) 库能稍微提速。

但这件事真的很容易做错，我不得不反复翻 Perfetto 源码来搞清「info and stats」标签页里的错误码。最大的坑是：每个 packet 都要设 `trusted_packet_sequence_id`，每个轨道都要有 `TrackDescriptor`，第一个 packet 要设置 `sequence_flags=SEQ_INCREMENTAl_STATE_CLEARED`。

### 其他工具

其他不错的 trace 可视化工具还有 [Speedscope](https://github.com/jlfwong/speedscope)，它更适合 profile 与 trace 可视化的混合场景；[pprof](https://github.com/google/pprof) 用于纯 profile 调用图可视化；[Rerun](https://www.rerun.io/) 用于多模态 3D 可视化。我不太喜欢但某些部分还不错的有 [Trace Compass](https://eclipse.dev/tracecompass/) 和 [Firefox Profiler](https://profiler.firefox.com/docs/#/)。

# 跟踪方法

现在来看看各种不同的跟踪方法！我先从一些冷门又有趣的底层方法讲起，但我保证后面会讲到更通用的方法。

## 硬件断点

很久以来，处理器就一直支持**硬件断点寄存器**：你可以填入少量内存地址，当其中任何一个被访问或执行时，处理器就会中断自己。

### perf 与 perftrace

Linux 通过 `ptrace` 暴露这一功能，也通过 [`perf_event_open` 系统调用](https://man7.org/linux/man-pages/man2/perf_event_open.2.html)和 [`perf record` 命令](https://man7.org/linux/man-pages/man1/perf-record.1.html)暴露。你可以像这样记录一个进程：`perf record -e \mem:0x1000/8:rwx my_command`，再用 `perf script` 查看结果。每次断点命中大约有 3us 的开销。

*Tooling drop!* 我写了一个[叫 perftrace 的小 Python 库](https://github.com/trishume/perftrace)，带一个 C stub，调用 `perf_event_open` 系统调用，在断点命中时记录时间戳和寄存器值。

它目前只支持执行断点，但你也可以对任意内存的读或写下断点，[改一下代码很容易做到](https://github.com/trishume/perftrace/blob/d074e65bf71e8af10335164111969f96263d283a/perftrace.c#L61)。硬件断点几乎是细粒度观察某个特定内存地址被访问的唯一方法，而且不会给不碰这块内存的代码增加开销。

### GDB 脚本

除了手动使用，你还可以用 GDB 的 Python 脚本接口自动完成「用调试器断点跟踪程序执行」的过程。它比 perf 断点慢，但能在命中断点时检查和修改内存。[GEF](https://github.com/hugsy/gef) 是 GDB 的一个扩展，除了整体上更好用，还给 Python API 增加了一堆便利工具。

*Tooling drop!* [这里有一个我用 GEF 写的 GDB 脚本示例，演示了如何操纵、跟踪和检查一个程序](https://gist.github.com/trishume/fe3b3b90a7e524c976ecb98053bb7f86)

## Intel Processor Trace

[Intel Processor Trace](https://easyperf.net/blog/2019/08/23/Intel-Processor-Trace) 是自 Skylake 起 Intel 芯片上的一项硬件技术，可以通过记录足够重建控制流的信息，以极紧凑的格式记录*处理器执行的每一条指令*，还带有细粒度时序信息。它的开销极低，因为由硬件完成，写入绕过缓存，唯一的开销是占用约 1GB/s 的主存带宽。在我测试过的大多数程序基准上，我都没观察到明显开销。

你可以用 [`perf`](https://man7.org/linux/man-pages/man1/perf-intel-pt.1.html)、[`lldb`](https://lldb.llvm.org/use/intel_pt.html) 和 [`gdb`](https://easyperf.net/blog/2019/08/30/Intel-PT-part2) 获取某段记录区域内执行过的汇编指令转储。

### magic-trace

然而汇编级 trace 对大多数人没什么用，所以我在 Jane Street 时和实习生 Chris Lambert 一起做了 [magic-trace](https://github.com/janestreet/magic-trace)。它会生成 trace 文件（使用上文说的 FTF 和 Perfetto），把程序执行中的*每一次函数调用*可视化。Jane Street 大方地开源了它，任何人都能用！后来它还被扩展为支持跟踪进入内核。我写过[一篇博文讲它的工作原理，发在 Jane Street 技术博客上](https://blog.janestreet.com/magic-trace/)。

![magic-trace 演示](articles/a50/images/a50-002.gif)

Processor Trace 可以记录到环形缓冲区，`magic-trace` 利用前面提到的硬件断点特性，让你在某个能标志你想观察的事件的函数被调用时，或程序结束时，触发抓取最近 10ms 的数据。这让它在很多场景下都非常好用：

-   调试罕见的尾延迟事件：在某个操作耗时异常长之后加一个触发函数调用，然后把 magic-trace 挂在生产环境里。因为它捕获一切，你永远不会因为日志不够而查不出慢在哪。
-   日常性能分析：完整的 trace 时间线有时比采样 profiler 的可视化更好解读，尤其是它能区分「一百万次对函数的快速调用」和「一次慢调用」。
    -   有些系统一直只用采样 profiler 分析，第一次对它跑 magic-trace，常常会发现很多函数的调用次数比预期多，或者出现在没预料到的位置。
-   调试崩溃：当程序以你不理解的原因崩溃时，直接用 magic-trace 跑它，看看崩溃前的每一次函数调用，往往不用加日志或开调试器就能弄明白为什么崩了！

如果你想按需修改 magic-trace，它是开源的 OCaml 项目。如果你更喜欢 Rust 而不是 OCaml，有人做了一个简单的 Rust 移植版，叫 [perf2perfetto](https://github.com/michoecho/perf2perfetto)。

遗憾的是，很多使用兼容 Intel 硬件的虚拟机不支持 Processor Trace。去跟你的云厂商抱怨，让他们在 hypervisor 里加上支持；或者试试裸金属实例！

## 基于插桩的跟踪剖析器

大多数人（尤其是游戏行业）用来获得类似 magic-trace 收益的，是带自定义 UI 的低开销插桩剖析器。插桩式 trace 的一大优势是它们能包含控制流之外的数据信息——把函数参数放进 trace，对弄清发生了什么可能是关键。这类工具通常还支持纳入其他数据源，比如操作系统调度信息、CPU 采样和 GPU 跟踪数据。下面是我最喜欢的这类工具及其优缺点：

### [Tracy](https://github.com/wolfpld/tracy)

![Tracy 截图](articles/a50/images/a50-003.png)

-   跨平台，包括不错的 Linux 采样与调度捕获
-   开销仅 2ns/span，支持数亿事件级别的超大 trace
-   界面非常好用且快，功能丰富（看 readme 里的[演示](https://www.youtube.com/watch?v=30wpRpHTTag)[视频](https://www.youtube.com/watch?v=_hU7vw00MZ4)）
-   把 CPU 采样与详细的源码、汇编分析集成在一起
-   很流行，所以有 Rust、Zig 等非 C++ 语言的绑定：[Rust](https://docs.rs/tracing-tracy/latest/tracing_tracy/)、[Zig](https://github.com/nektro/zig-tracy)。
-   缺点：事件只支持单个字符串/数值参数
-   缺点：时间线在把小事件折叠成波浪线方面过于激进（[见此文](https://thume.ca/2021/03/14/iforests/)）

### [Optick](https://github.com/bombomby/optick)

![Optick 截图](articles/a50/images/a50-004.jpg)

-   跨平台，功能多，界面很漂亮
-   每个事件支持多个具名参数
-   缺点：对非游戏应用来说不够完善
-   缺点：采样集成只在 Windows 上有效

### [Perfetto](https://perfetto.dev/docs/instrumentation/tracing-sdk)

-   Perfetto UI 不错，事件能带参数和 flow 箭头
-   能与其他 Perfetto 数据源（如操作系统事件和采样）集成
-   缺点：开启跟踪时开销较高，约 600ns/span
-   缺点：UI 撑不住上面两个程序那么大的 trace

### 其他程序

还有不少类似的小程序，一般自带插桩库和自己的 WebGL profile 查看器，通常更轻量、也更容易集成。比如 [Spall](https://gravitymoth.com/spall/spall-web.html)、[microprofile](https://github.com/jonasmr/microprofile)、[Remotery](https://github.com/Celtoys/Remotery)、[Puffin（Rust 原生）](https://github.com/EmbarkStudios/puffin)、[gpuviz](https://github.com/mikesart/gpuvis)。还必须提一下[我为 Jane Street 写的 OCaml 跟踪插桩库](https://github.com/janestreet/tracing)，借助类似 C++ 库的编译期宏，开销低于 10ns/span。

## eBPF

如果你想用 Linux 内核来跟踪，这里有了一位新选手，而且很棒。eBPF 子系统允许你把复杂程序挂到内核里各种各样的点上，并高效地把数据送回用户态；它基本上涵盖了 ftrace、kprobes 等所有传统设施，所以这里就不讲它们了。

可以跟踪的东西包括：系统调用、内核各处低开销的 tracepoint、硬件性能计数器、任意内核函数调用，以及用户态代码里的任意断点或函数调用/返回。合起来，你几乎能看到系统里（内核态和用户态）的任何东西。

你通常用 C 写 BPF 程序，但也有可能更顺手的工具包，比如 [Zig](https://github.com/tw4452852/zbpf) 和 [Rust](https://aya-rs.dev/) 的。

[eBPF 的用法有](https://ebpf.io/applications/)一大堆，这里讲我最喜欢的一些。其他不会细讲的有 [Wachy](https://rubrikinc.github.io/wachy/) 和 [retsnoop](https://github.com/anakryiko/retsnoop)。

### BCC：eBPF 的易用 Python API

[BPF Compiler Collection (BCC)](https://github.com/iovisor/bcc) 是一个库，带非常好的 Python 绑定，能从 C 源码编译 eBPF 程序、注入它们并取回数据。它有个很棒的特性：你可以写一个 C struct 来保存要记录的事件数据，它会解析该 struct 并暴露出来，让你在 Python 里访问这些字段。看[这个系统调用跟踪示例有多简单](https://github.com/iovisor/bcc/blob/master/examples/ringbuf/ringbuf_output.py)。

我很喜欢用 Python 的全部能力来控制跟踪脚本。BCC 脚本经常用 Python 字符串模板对 C 做编译期元编程，拼出想要的确切 probe 脚本，再在 Python 里做数据后处理，把结果漂亮地呈现出来。

### bpftrace：简洁的 eBPF 跟踪 DSL

如果你想要一种更简洁、dtrace 风格的写法来构造跟踪程序，看看 [bpftrace](https://github.com/iovisor/bpftrace)。它能写这样的单行命令：

```
# Files opened by process
bpftrace -e 'tracepoint:syscalls:sys_enter_open { printf("%s %s\n", comm, str(args->filename)); }'

# Count LLC cache misses by process name and PID (uses PMCs):
bpftrace -e 'hardware:cache-misses:1000000 { @[comm, pid] = count(); }'
```

### ply：更简单的 bpftrace

如果你想要类似 bpftrace 但更简单、更快、不依赖 LLVM 的东西，看看 [ply](https://wkz.github.io/ply/)。

```
# Which processes are receiving errors when reading from the VFS?
ply 'kretprobe:vfs_read if (retval < 0) { @[pid, comm, retval] = count(); }'
```

## eBPF 示例：Anthropic 基于 Perfetto 的 packet 与用户事件跟踪

在 Anthropic 工作时，我想分析某段网络代码的尾延迟，于是用 BCC 挂到低开销的内核探针点上，把每个 packet 的信息都跟踪进环形缓冲区。我甚至能带上从 packet 头和 NIC 队列信息里取出的字段，全程每秒 100 万个 packet 且没有明显开销。

### 在 eBPF 中以低开销跟踪用户态事件的技巧

我想把 packet 与 Python 程序的用户态事件关联起来，于是用了一个有趣的技巧：找一个有提前返回错误路径、且在多数语言里都有绑定的系统调用，然后跟踪那些带特定参数、必然出错的调用。我跟踪的是 `faccessat2` 系统调用，在 Python 里写 `os.access(event_name, -932, dir_fd=-event_type)`，其中 `event_type` 是 start、stop、instant 事件的枚举，这样就能把 span 记进 Perfetto trace。开销约为 700ns/事件，和 Perfetto 整套用户态 C++ 插桩差不多同一量级，其中很大一部分是 Python 调用开销。`os.access` 特别好用，因为系统调用出错时不会像其他多数系统调用包装那样抛 Python 异常而产生开销。

### 如何用 BCC 的 C helper 更快地处理事件

每秒 100 万个 packet 带来一个问题：面对罕见的尾延迟事件，我的 trace 很快变得巨大，让 Perfetto 卡顿。我只想保留某次用户态发送事件耗时过长之前一小段时间的数据。通常你会用一个会被打快照的环形缓冲区，这在 eBPF 里也能实现。但我不想自己实现 ringbuf，而现成的又不支持环绕覆盖。于是我改用内部的 `_open_ring_buffer` 函数，把一个 ctypes C 函数（而不是 Python 函数）注册为 ringbuffer 回调，写了一个高效的 C 回调，在把数据交给 Python 之前先过滤掉尾延迟事件附近的 packet。

### Perfetto 可视化的好处

我用了带字符串 interning 的 Perfetto Protobuf 格式，把 trace 大小压到每个 packet 几个字节。

有了生成的 trace，我就能用 Perfetto 的 SQL 支持，查询某个进程启动后某次发送事件是否超过指定时间阈值。下面截图展示了一次很长的发送事件，同时某个队列上的 packet 开始以更大的间隔被限速发出，其中还用了折线图轨道：

![Perfetto Packet Trace](articles/a50/images/a50-005.png)

我觉得有点离谱的是：我们有一大堆各自为战、基本靠文本的 BPF 工具，却没有一个框架能把各种系统事件都放进 trace UI，还能轻松脚本化你自己的新事件。用时间线 UI 调查这类问题实在容易太多了。我在 Anthropic 开始做这个框架，但只花了一周，因为做完 packet 延迟调查后我有优先级更高的事要做。

## 二进制插桩

当你给用户态程序插桩，内核断点的开销太高，而又拿不到源码（也许是在做逆向）时，就该用二进制插桩了。

### bpftime：基于 eBPF 的二进制插桩

一个容易上手、也恰好承上启下的东西是 [bpftime](https://github.com/eunomia-bpf/bpftime)：它拿你现有的带用户态探针的 eBPF 程序，通过打补丁让 BPF 程序直接在进程内运行，而不是每次付出 3us 的内核中断开销，从而快得多。

### E9Patch

对 x86 上更复杂的二进制打补丁，可以看 [E9Patch](https://github.com/GJDuck/e9patch)。

在某些架构上打补丁非常简单：把要跟踪的指令替换成跳转到一段「trampoline」代码（里面是你的插桩），再执行原指令并跳回来。

在 x86 上就难得多，因为指令长度可变：如果你直接用一条跳转盖住目标指令，有时会出问题，因为可能有别的指令正好跳到你这条更长的跳转踩掉的指令上。

人们发明了各种巧妙技巧绕过这些问题，包括「instruction punning」：把补丁代码放在同时也合法的 x86 nop 或 trap 指令地址上。E9Patch 实现了非常高级的这类技巧，基本保证补丁总能成功。

它带一个 API，还带一个叫 [E9Tool](https://github.com/GJDuck/e9patch/blob/master/doc/e9tool-user-guide.md) 的工具，可以用命令行打补丁：

```
# print all jump instructions in the xterm binary
$ e9tool -M jmp -P print xterm
jz 0x4064d5
jz 0x452c36
...
```

### Frida

另一种绕开静态补丁难题的办法（当你必须保守地考虑未知跳转可能被补丁弄乱时），是动态二进制插桩：基本上就是操纵程序的执行。JIT 虚拟机（如 Rosetta 和 QEMU）就是靠这种技术在运行时重新编译你的程序。

[Frida](https://frida.re/) 把这种极其强大的技术以通用的方式暴露出来，你可以用 Javascript 通过它的「Stalker」接口写脚本，把 JS 代码片段挂到某段代码上，或在汇编执行时改写它。它也支持更常规的打补丁，不过在 x86 上不如 E9Patch 好使。

## LD\_PRELOAD

如果你只想跟踪动态库（比如 libc）里的某个函数，可以用 `LD_PRELOAD` 注入你自己的库，替换任何你想要的函数。你可以用 `dlsym(RTLD_NEXT, "fn_name")` 拿到旧实现再包一层。做法见[这篇教程](https://axcheron.github.io/playing-with-ld_preload/)。

## 分布式跟踪

分布式跟踪是指：在请求上附加特殊 header，跨不同服务进行跟踪，并把所有时序数据送回 trace 服务器。流行的方案有 [OpenTelemetry](https://opentelemetry.io/)（有很多实现和 UI）和 [Zipkin](https://zipkin.io/)。

还有一些很酷的新方案，比如 [Odigos](https://odigos.io/)，用 eBPF 在完全不做插桩的情况下加上分布式跟踪支持。

## 采样剖析器

采样剖析器会周期性地采集程序完整调用栈的样本。典型的剖析器 UI 没有我认为属于「跟踪」的时间轴，但有些 UI 有。比如 [Speedscope](https://github.com/jlfwong/speedscope) 接受多种剖析器数据格式，并能带时间轴可视化；[Samply](https://github.com/mstange/samply) 是个易用的剖析器，用的是 Firefox Profiler UI，也有时间线视图。

[py-spy](https://github.com/benfred/py-spy) 和 [rbspy](https://rbspy.github.io/) 用的一种巧妙采样方法，是通过 [`process_vm_readv` 系统调用](https://man7.org/linux/man-pages/man2/process_vm_readv.2.html)在不中断进程的情况下读取其内存。如果像解释器那样，进程把当前在做什么的信息存在内存里，这种方法就能让你零开销地跟踪目标进程。你甚至可以把这招用于低开销的原生程序插桩：搭一个小栈数据结构，压入/弹出 span 名或其他上下文信息的指针，然后在需要时用 eBPF 或 `process_vm_readv` 从另一个程序采样它。

## QEMU 插桩

当其他所有跟踪工具都失效时，有时你得退回到工具箱里最强大的那个：完整模拟，并钩住 QEMU 的 JIT 编译器。理论上这能让你跟踪和修补控制流*和*内存，覆盖用户态与内核，包括快照和恢复，跨多种架构和操作系统。

不过真做起来可不是胆小的人能碰的，相关工具也才刚刚有点雏形。

### Cannoli

[Cannoli](https://github.com/MarginResearch/cannoli) 是给 qemu-user 用的跟踪引擎（所以不涉及内核），它给 QEMU 打补丁，把执行和内存事件记录到一个高性能环形缓冲区，由你编译的 Rust 扩展读取。它把跟随 trace 的负载分摊到多个核上，从而实现极低开销的跟踪，代价是不能修改执行。

用起来有点麻烦，目前得自己编译 QEMU 和 Cannoli；它还算是个原型，我以前在 CTF 里用它时经常要给它加新功能。

### QEMU TCG Plugins

QEMU 最近为它的 TCG JIT [加了插件支持](https://www.qemu.org/docs/master/devel/tcg-plugins.html)。和 Cannoli 一样，目前是只读的，而且可能比 Cannoli 慢，但它能在 qemu-system 模式下工作，暴露的功能也略有不同。

### usercorn

我朋友有一个老项目叫 [usercorn](https://github.com/lunixbochs/usercorn)，基本已经年久失修，但它能用 QEMU 跟踪程序，并用 Lua 脚本和各种花哨的 trace 分析来剖析它们。有人（也许最终是他自己）理论上可以复活它，并重基到 QEMU TCG 插件之类的东西上。

# 结论：如果你喜欢这些，也许你会喜欢我在 Anthropic 的团队

如果你看到了底部，并且喜欢这些各式各样的跟踪策略，你可能也会对我的团队感兴趣！

我领导 [Anthropic](https://www.anthropic.com/) 的性能优化团队（我们造的是世界领先的大语言模型之一，也非常关注如何让未来更强大的模型对世界产生好的影响）。我们会做 GPU、TPU 和 Trainium 上的加速器 kernel 优化。TPU 和 Trainium 有意思在于它们是更简单的架构，优化更像一个数周期的谜题，而且它们也有[很棒的跟踪工具](https://awsdocs-neuron.readthedocs-hosted.com/en/latest/tools/neuron-sys-tools/neuron-profile-user-guide.html)。几乎没人了解这些新架构，所以我们目前正在招有其他底层优化经验、愿意学习的高潜力人才。

我打算让我们做大量优化工作，形式类似编译器那种在 IR 上跑的变换 pass，但更简单，因为可以针对我们要优化的 ML 架构定制。这些 pass 会以类似的方式跨机器、机器内以及芯片内并行化架构。我们还与一支了不起的 ML 研究团队紧密合作，一起做实验，共同设计同时针对 ML 与硬件性能优化的架构。

Anthropic 最近获得了约 60 亿美元的融资承诺，并大举投入算力。我们目前约有 5 名性能专家，每个人都在帮助我们做出有趣能力的模型、服务于对齐研究和政策团队方面贡献巨大。

AI 现在仍然缺很多东西，但进步快得惊人。我很难说未来十年的进步不会带来在几乎所有工作上都不亚于我们的 AI——那将是史上最大的事件。Anthropic 特别多的人是出于真心关心这件事能否走好而加入的。我认为我们拥有世界上最好的对齐、可解释性研究和 AI 政策团队，而我个人在这里做性能优化，是因为我认为这是发挥我的比较优势、帮助其余努力在 AI 继续以这个速度发展时导向对世界有利的最佳方式。

如果你也想在这项我认为是这十年最重要的技术上做有趣的底层优化，并想聊聊：给我发邮件 tristan@anthropic.com，附上你做过的最令人印象深刻的底层或性能相关工作的链接或一段介绍。也欢迎看看[我其他的](https://thume.ca/2023/01/02/one-machine-twitter/)[性能](https://thume.ca/2021/03/14/iforests/)[文章](https://thume.ca/2022/05/15/latency-testing-streaming/)。
