# GitHub - KDAB/hotspot：用于性能分析的 Linux perf GUI

![](articles/a89/images/a89-001.png)

# Hotspot —— 用于性能分析的 Linux perf 图形界面

这个项目是 [KDAB](https://www.kdab.com/) 的研发成果，目标是做一个独立的性能数据 GUI。第一阶段的目标是围绕 Linux perf 提供类似 KCachegrind 的界面。往后我们希望在这个框架下支持多种其他性能数据格式。

## 目录

-   
    -   
    -   
    -   
-   
    -   
    -   
    -   
-   
-   
    -   
    -   
    -   
    -   
    -   
    -   
-   
    -   
    -   
    -   
    -   
    -   
-   
-   

## 截图

下面是一些展示 Hotspot 最重要功能的截图：

### 可视化数据

Hotspot 的核心功能是把 `perf.data` 文件图形化展示出来。

![hotspot 摘要页](articles/a89/images/a89-003.png)

![hotspot 火焰图页](articles/a89/images/a89-004.png)

注意：内联函数的边框比非内联函数更深。

![hotspot off-CPU 分析](articles/a89/images/a89-005.png)

![hotspot 调用者-被调用者页](articles/a89/images/a89-006.png)

![hotspot 自底向上页](articles/a89/images/a89-007.png)

![hotspot 自顶向下页](articles/a89/images/a89-008.png)

![hotspot 停靠窗口布局](articles/a89/images/a89-009.png)

### 时间线

时间线支持按时间、进程或线程过滤结果，各个数据视图会随之更新。

![按时间过滤的 hotspot 时间线](articles/a89/images/a89-010.png)

![按线程或进程过滤的 hotspot 时间线](articles/a89/images/a89-011.png)

![时间线过滤应用于火焰图](articles/a89/images/a89-012.png)

### 录制数据

你也可以从 Hotspot 里启动 `perf`，对新启动的应用做性能分析，或附加到正在运行的进程上。不过请留意。

![hotspot 启动应用](articles/a89/images/a89-013.png)

![hotspot 附加到进程](articles/a89/images/a89-014.png)

## 获取 Hotspot

_注意：Hotspot 尚未在所有 Linux 发行版中打包。如果不在打包列表中，或者你想用最新版本，请使用 AppImage，它能直接在大多数较新的 Linux 发行版上运行。_

### Gentoo

Hotspot 的 ebuild 可从我们的 overlay 获取（[https://github.com/KDAB/kdab-overlay](https://github.com/KDAB/kdab-overlay)）。

### 通过包管理器

![打包状态](articles/a89/images/a89-002.svg)

### 适用于所有 Linux 发行版：AppImage

你可以前往[最新发布页](https://github.com/KDAB/hotspot/releases/latest)，或者[持续构建](https://github.com/KDAB/hotspot/releases/tag/continuous)。两种情况下都能在 "Assets" 下找到可下载的 AppImage。若是最新发布版的 AppImage，先解包，再赋予可执行权限并运行。

请使用最新构建以获取最新版本。如果它不能工作，请报告 bug 并尝试最新的稳定版。

_注意：你的系统库或偏好设置不会被改动。如果想移除 Hotspot，直接删除下载的文件即可。关于 AppImage 的更多信息见[这里](https://appimage.org/)。_

调试 AppImage 的方法见 [HACKING](https://github.com/KDAB/hotspot/blob/master/HACKING.md#debugging-the-appimage)。

## 构建 Hotspot

从源码构建可以拿到最新最好的版本，但需要确保所有依赖都已就绪。大多数用户可能更应该通过发行版的包管理器安装 Hotspot，或使用 。

所有想为 Hotspot 做贡献或不想用 AppImage 而要使用最新版本的人，详细说明见 [HACKING](https://github.com/KDAB/hotspot/blob/master/HACKING.md#table-of-contents)。

## 使用

### 常规用法

首先用 `perf` 录制一些数据。为了拿到回溯，需要启用 dwarf 调用图模式：

```shell
perf record --call-graph dwarf <your application>
...
[ perf record: Woken up 58 times to write data ]
[ perf record: Captured and wrote 14.874 MB perf.data (1865 samples) ]
```

接下来，如果同一台机器上有 Hotspot，直接启动它即可。它会自动打开当前目录下的 `perf.data`（类似 `perf report`）。

或者，也可以在命令行指定数据文件的路径：

```shell
hotspot /path/to/perf.data
```

### 命令行选项

视需要，你可以给 Hotspot 传入额外的命令行选项。这样就能一次性设置 GUI 中 "Settings" 下的配置项，也可以把 Linux perf 数据文件转换成更小、可移植的 perfdata 格式（详见）。所有命令行选项可用 `--help` 查看：

```
Usage: hotspot [options] [files...]
Linux perf GUI for performance analysis.

Options:
  -h, --help               Displays help on commandline options.
  --help-all               Displays help including Qt specific options.
  -v, --version            Displays version information.
  --sysroot <path>         Path to sysroot which is used to find libraries.
  --kallsyms <path>        Path to kallsyms file which is used to resolve
                           kernel symbols.
  --debugPaths <paths>     Colon separated list of paths that contain debug
                           information. These paths are relative to the
                           executable and not to the current working directory.
  --extraLibPaths <paths>  Colon separated list of extra paths to find
                           libraries.
  --appPath <path>         Path to folder containing the application executable
                           and libraries.
  --sourcePaths <paths>    Colon separated list of search paths for the source
                           code.
  --arch <path>            Architecture to use for unwinding.
  --exportTo <path>        Path to .perfparser output file to which the input
                           data should be exported. A single input file has to
                           be given too.
  --perf-binary <path>     Path to the perf binary.
  --objdump-binary <path>  Path to the objdump binary.

Arguments:
  files                    Optional input files to open on startup, i.e.
                           perf.data files.
```

### Off-CPU 剖析

Hotspot 支持一种非常强大的等待时间分析方法，即 off-CPU 剖析。该分析基于 Linux 调度器中的内核 tracepoint。通过录制这些数据，我们可以得到线程没有运行在 CPU 上、而是处于 off-CPU 状态的时间差。原因可能有很多种，都可以用这种技术找到：

-   同步 I/O，例如通过 `read()` 或 `write()`
-   缺页，例如访问通过 `mmap()` 映射的文件数据时
-   调用 `nanosleep()` 或 `yield()`
-   通过 `futex()` 等的锁竞争
-   抢占
-   可能还有很多其他原因

借助调度器里的内核 tracepoint，开销相当可控，只有进程真正被换出时才付出代价。最值得注意的是，例如互斥锁操作能直接在用户态完成时，我们并不会付出代价。

要在 Hotspot 中做 off-CPU 分析，需要用一条非常特定的命令录制数据：

```shell
perf record \
    -e cycles \                             # on-CPU profiling
    -e sched:sched_switch --switch-events \ # off-CPU profiling
    --sample-cpu \                          # track on which core code is executed
    -m 8M \                                 # reduce chance of event loss
    --aio -z \                              # reduce disk-I/O overhead and data size
    --call-graph dwarf \                    # we definitely want backtraces
    <your application>
```

也可以在 Hotspot 集成的录制页面里勾选 off-CPU 选项。

分析过程中，你可以在 on-CPU 数据的 "cycles" 开销视图与等待时间分析的 "off-CPU time" 开销视图之间切换。通常你会想交替查看两者，例如找出代码中可能需要进一步并行化的位置（另见[阿姆达尔定律](https://en.wikipedia.org/wiki/Amdahl%27s_law)）。

"sched:sched_switch" 的开销也会显示出来。不过在我看来它没那么有用，因为它只表示调度切换的次数。两次切换之间的时间长度往往更让我感兴趣——这正是 "off-CPU time" 指标展示的内容。

### 嵌入式系统

如果你在嵌入式系统上录制，通常会在开发机上用 Hotspot 分析数据。为此请确保 sysroot 中包含回溯所需的调试信息（见下文）。然后在嵌入式系统上录制：

```shell
embedded$ perf record --call-graph dwarf <your application>
...
[ perf record: Woken up 58 times to write data ]
[ perf record: Captured and wrote 14.874 MB perf.data (1865 samples) ]
embedded$ cp /proc/kallsyms /tmp/kallsyms # make pseudo-file a real file
```

嵌入式机器与主机平台不同也没关系。在主机上执行以下步骤即可分析：

```shell
host$ scp embedded:perf.data embedded:/tmp/kallsyms .
host$ hotspot --sysroot /path/to/sysroot --kallsyms kallsyms \
              perf.data
```

如果你手动部署的应用路径不在 sysroot 内，改用这条命令：

```shell
host$ hotspot --sysroot /path/to/sysroot --kallsyms kallsyms --appPath /path/to/app \
              perf.data
```

如果应用还使用了 sysroot 和 appPath 之外的库：

```shell
host$ hotspot --sysroot /path/to/sysroot --kallsyms kallsyms --appPath /path/to/app \
              --extraLibPaths /path/to/lib1:/path/to/lib2:... \
              perf.data
```

最坏情况下，如果你还使用了非标准路径下的分离调试文件：

```shell
host$ hotspot --sysroot /path/to/sysroot --kallsyms kallsyms --appPath /path/to/app \
              --extraLibPaths /path/to/lib1:/path/to/lib2:... \
              --debugPaths /path/to/debug1:/path/to/debug2:... \
              perf.data
```

### 导入导出

`perf.data` 文件格式不是自包含的。分析它需要能访问被分析进程的可执行文件和库，以及调试符号。这让跨机器共享文件变得很麻烦，例如请同事帮忙排查性能问题，或提交 bug 报告时。

Hotspot 允许把分析过的数据导出为完全自包含的文件。该功能在菜单 "File > Save As" 中。数据会保存为自包含的 `*.perfparser` 文件。要重新导入 Hotspot，直接打开该文件代替原始 `perf.data` 即可。

另一种方式是用命令行导出（无需 GUI，因此也适用于自动化构建），使用 `--exportTo` 选项。

**注意：** 该文件格式目前还_不_稳定。也就是说，某个版本导出的数据只能用同一版本读回。随着时间允许，这个问题未来会解决。

### tracepoints

Hotspot 目前在时间线上只显示 tracepoint 的名称。

![hotspot tracepoints](articles/a89/images/a89-015.png)

### 反汇编器

![hotspot 反汇编器页](articles/a89/images/a89-016.png)

Hotspot 内置反汇编器，可以显示每条指令的开销。反汇编器用颜色标示哪些汇编行对应哪行源码。点击某一行，另一个视图会跳到对应位置，便于导航。双击可以跟进函数调用。在源码视图中可以按 Ctrl+F 或点击搜索图标打开搜索窗口。

如果源码位于不同目录，可以用 `--sourcePaths` 或设置项告诉反汇编器去哪里搜索源码。

### Rust v0 Mangling

支持 Rust 的 v0 mangling 方案需要 rust demangling 库。可以从[这里](https://github.com/rust-lang/rustc-demangle)获取，或者通过系统包管理器安装，例如 [Fedora](https://packages.fedoraproject.org/pkgs/rust-rustc-demangle-capi/librustc_demangle) 上的 `librustc_demangle`。

由于大量折叠，部分信息可能被隐藏。可以在 `view` 菜单中关闭折叠来展开被折叠的部分：

![hotspot 视图折叠](articles/a89/images/a89-017.png)

## 已知问题

如果以上功能出问题，输出还不如 `perf report` 好用，请在 [GitHub 上报告 issue](https://github.com/KDAB/hotspot/issues)。此外还有一些人们可能踩到的已知问题：

### 损坏的回溯

展开调用栈生成回溯是一门黑魔法，可能在很多环节出错。Hotspot 依赖 `perfparser`（见下文），后者又依赖 elfutils 的 `libdw` 来展开栈。大多数时候效果不错，但仍可能出错。最常见的情况是：

-   `perf.data` 引用的 ELF 文件（可执行文件或库）缺失
    -   可通过以下命令行参数告诉 Hotspot 到哪里找 ELF 文件：
        -   `--debugPaths <paths>`：分离调试文件位于非标准位置时使用
        -   `--extraLibPaths <paths>`：录制后库被移动到其他位置时使用
        -   `--appPath <paths>`：相当于上面两项的组合，会递归遍历路径查找调试文件和库
        -   `--sysroot <path>`：分析在嵌入式平台录制的数据文件时使用
-   ELF 文件缺少调试信息
    -   安装发行版提供的调试包
    -   或用 "release with debug" 模式编译，即用类似 `-O2 -g` 的参数调用编译器，然后重新执行 `perf record`
    -   如果上述两项都不可行，例如库是闭源的、由第三方厂商提供，可能会幸运地碰上库仍包含 frame pointer。如果这样，可以尝试用当前 git master 构建 elfutils（需要提交 a55df2c1，应属于 0.170）。该版本的 elfutils 在调试信息缺失时会尝试回退到 frame pointer 展开。
-   调用栈太深
    -   默认情况下 `perf record` 只复制一部分栈到数据文件。很深的调用栈可能在中途被截断，进而导致 Hotspot 的自顶向下调用树（Top-Down 视图或火焰图）出问题。可以尝试增大栈转储大小：

        ```
        perf record --call-graph dwarf,32768
        ```

        注意这会显著增大 `perf.data` 文件体积，请谨慎使用。另见 `man perf record`。

    -   某些场景下递归函数调用就是无法展开。另见 [#93](https://github.com/KDAB/hotspot/issues/93)

### debuginfod

Hotspot 支持通过 [debuginfod](https://sourceware.org/elfutils/Debuginfod.html) 下载调试符号。可以在设置中添加下载 URL，或用环境变量 `DEBUGINFOD_URLS` 启动 Hotspot 来启用。

### 缺失的功能

与 `perf report` 相比，Hotspot 缺少很多功能。有些未来计划解决，另一些可能永远不会实现。目前 Hotspot 中_不_可用的功能包括：

-   表格列目前是硬编码的，用户可能想改成显示按进程或线程的开销等。已经加入了基本的 group-by 功能，但类似 WPA 的灵活列布局目前不打算做。
-   许多高级功能不支持，例如 `--itrace`、`--mem-mode`、`--branch-stack` 和 `--branch-history`

### 无超级用户权限时用 perf 录制

用 `sudo` 或以 `root` 用户启动 Hotspot **不是**好主意。参见 [Editing Files As Root](https://blog.martin-graesslin.com/blog/2017/02/editing-files-as-root/) 一文。另见相关的[issue #83](https://github.com/KDAB/hotspot/issues/83)。

但没有超级用户权限时，使用 Hotspot 的录制功能可能遇到如下错误：

```
You may not have permission to collect stats.
Consider tweaking /proc/sys/kernel/perf_event_paranoid:
  -1 - Not paranoid at all
   0 - Disallow raw tracepoint access for unpriv
   1 - Disallow cpu events for unpriv
   2 - Disallow kernel profiling for unpriv
```

为了绕过这个限制，Hotspot 可以自己用提升后的权限来运行 perf。

### 导出文件格式

当前导出的数据格式只能被同一版本的 Hotspot 读回，这使与其他可视化工具的互操作几乎不可能。这是已知问题，未来会改进。最值得注意的是，计划支持导出到 Web 查看器，例如 [perfetto](https://perfetto.dev/) 或 [Mozilla profiler](https://profiler.firefox.com/)，但尚未实现。欢迎提交补丁！

## Qt Creator

本项目利用了 The Qt Company 为 Qt Creator IDE 编写的优秀工具 `perfparser`。如果你已经在使用 Qt Creator，也可以考虑其集成的 [CPU Usage Analyzer](https://doc.qt.io/qtcreator/creator-cpu-usage-analyzer.html)。

## 许可

Hotspot 以 GPL v2+ 许可发布。详情见 [LICENSE.GPL.txt](https://github.com/KDAB/hotspot/blob/master/LICENSE.GPL.txt)，如果对许可条件有不清楚之处，可联系 info@kdab.com。
