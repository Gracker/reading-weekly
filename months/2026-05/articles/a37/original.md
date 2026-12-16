# ltrace 工作原理分析

基于 ltrace 0.7.3 源代码分析 ltrace 工作原理分析

## 一、概述

我们在前面的文章 [Linux 库函数跟踪利器：ltrace](https://mp.weixin.qq.com/s?__biz=MzkzMTk4OTIwNg==&mid=2247485661&idx=1&sn=315c219f801561635d96ec8eb13e5524&scene=21#wechat_redirect) 中介绍了 ltrace 的用法。ltrace 能拦截并记录目标进程对共享库函数的调用，显示每次调用的函数名、参数和返回值。与 strace（跟踪系统调用）不同，ltrace 专注于用户空间的动态链接库调用。本文基于 ltrace 0.7.3 源代码来分析一下 ltrace 的工作原理。

**核心原理一句话：** ltrace 利用 Linux ptrace 系统调用附加到目标进程，在 PLT（Procedure Link Table）表项中插入 INT3 断点，当目标进程调用共享库函数时触发断点，ltrace 读取寄存器/栈获取参数和返回值并输出，然后恢复目标进程继续执行。

支撑这一原理的五个关键子系统：

![](articles/a37/images/a37-001.png)

*** ** * ** ***

## 二、ptrace 进程控制

ltrace 的全部能力建立在 Linux ptrace 系统调用之上。核心文件在 sysdeps/linux-gnu/trace.c。

### 2.1 三种启动方式

**方式一：启动新进程（ltrace ./program）**

![](articles/a37/images/a37-002.jpg)

关键代码位于 libltrace.c:101-159，execute_program() 负责 fork + exec，open_program() 解析 ELF 文件，trace_set_options() 设置 ptrace 选项。

**方式二：附加到运行中进程（ltrace -p PID）**

调用 ptrace(PTRACE_ATTACH, pid) 向目标进程发送 SIGSTOP，等待其停止后即可开始跟踪。

**方式三：跟踪已存在的进程树**

通过遍历 /proc/pid/task/ 目录发现所有线程。

### 2.2 跟踪选项

![](articles/a37/images/a37-003.jpg)

### 这些选项使 ltrace 能够监控多进程/多线程程序的完整生命周期。

### 2.3 内存读写

umovebytes()（trace.c:1177-1208）是所有内存读取的基础。它通过循环调用 ptrace(PTRACE_PEEKTEXT) 每次读取一个机器字长（4 或 8 字节），将目标进程的任意内存数据复制到 ltrace 自己的地址空间。

![](articles/a37/images/a37-004.jpg)

*** ** * ** ***

## 三、断点机制

### 3.1 为什么断点放在 PLT 表

当程序调用 printf(...) 时，实际上并非直接跳转到 libc 中的 printf 实现。而是：

1. 程序调用 printf@plt（PLT 中的一个桩函数）
2. PLT 桩第一次调用时触发动态链接器解析符号地址
3. 后续调用直接跳转到已解析的地址

ltrace 在 PLT 入口放置断点，这样就可以拦截**所有** 对共享库函数的调用。这是 ltrace 与 gdb 在函数入口打断点最本质的区别——ltrace 的断点不在函数体，而在 PLT 表项。

### 3.2 断点数据结构

![](articles/a37/images/a37-005.jpg)

### 3.3 断点的启用与禁用

x86/x86-64 上，断点指令是单字节的 0xCC（INT3）：

![](articles/a37/images/a37-006.jpg)

**启用断点（arch_enable_breakpoint, breakpoint.c:40-78）：**

1. 用 PTRACE_PEEKTEXT 读取目标地址处的原始指令
2. 保存原始字节到 sbp->orig_value
3. 将第一个字节替换为 0xCC
4. 用 PTRACE_POKETEXT 写回

**禁用断点（arch_disable_breakpoint, breakpoint.c:92-127）：**

1. 读取目标地址处当前指令
2. 将之前保存的原始字节写回

### 3.4 入口断点：钩住程序启动

ltrace 在程序的入口点 _start 处设置一个特殊的 entry_breakpoint（breakpoints.c:332-420）。当程序刚启动、动态链接器完成初始化后，_start 处的断点被命中。此时 ltrace 调用 linkmap_init() 钩入动态链接器的调试接口，然后才开始正常的 PLT 断点跟踪。这确保了程序启动期间加载的所有共享库都能被 ltrace 发现。

*** ** * ** ***

## 四、PLT 符号解析

### 4.1 ELF 解析流程

ltrace 使用 libelf 解析 ELF 文件。核心代码在 ltrace-elf.c。

**解析主可执行文件（ltelf_read_main_binary）：**

1. 打开 ELF 文件
2. 读取 .dynsym（动态符号表）——包含所有需要动态链接的符号
3. 读取 .rela.plt（PLT 重定位表）——记录每个动态符号在 PLT 中的位置
4. 为每个 PLT 条目创建 library_symbol 结构体

**解析共享库（ltelf_read_library）：**   
与主可执行文件类似，为 DSO 的每个导出符号创建记录。

### 4.2 PLT 地址计算

x86-64 上，PLT 入口地址通过以下公式计算（sysdeps/linux-gnu/x86/plt.c:27-29）：

![](articles/a37/images/a37-007.jpg)

每个 PLT 表项占 16 字节（两条指令：一条跳转和一个 push+ljmup 序列）。第 0 项保留给动态链接器，所以符号 n 的地址 = plt_base + (n+1)*16。

### 4.3 配置文件中的符号原型

ltrace 通过配置文件 etc/ltrace.conf 提供已知函数的参数类型信息。例如：

![](articles/a37/images/a37-008.jpg)

对于配置文件中没有的函数，ltrace 使用默认原型（4 个 long 参数，返回值 long），见 output.c:build_default_prototype()。

类型系统支持：void、int、uint、long、ulong、char、short、float、double、指针、结构体、数组等（type.h:29-67）。

*** ** * ** ***

## 五、动态链接器集成

这是 ltrace 最精巧的部分之一。因为程序可能在运行期间通过 dlopen() 加载新的共享库，ltrace 需要能够发现这些库。

### 5.1 钩入 r_debug 调试接口

Linux 动态链接器（ld.so）维护一个 struct r_debug 结构体，其地址存储在 .dynamic 段的 DT_DEBUG 条目中。该结构体中的 r_brk 字段是一个地址——当链接器修改链接映射（加载/卸载库）时，会执行该地址处的一条指令。默认情况下这个地址是空的（无操作），ltrace 在这里放置一个断点来获得通知。

初始化流程（proc.c:606-637）：

![](articles/a37/images/a37-009.jpg)

### 5.2 遍历 link_map 链

动态链接器用 link_map 链表维护所有已加载的共享库。每个节点包含库的加载地址（l_addr）、路径名（l_name）和 .dynamic 段地址（l_ld）。

crawl_linkmap()（proc.c:472-551）遍历这条链：

1. 从 dbg->r_map 获取链表头
2. 对每个节点：
- 用 umovebytes() 读取 link_map 结构体（从远程进程内存）
- 用 umovebytes() 读取库路径名
- 过滤掉主可执行文件、VDSO、已处理的库
- 调用 ltelf_read_library() 解析库的 ELF，获取 PLT 符号
- 调用 proc_add_library() 将库添加到进程的库列表中

### 5.3 运行时 dlopen 检测

当程序调用 dlopen 时：

1. 动态链接器加载新库，更新 link_map
2. 设置 r_state = RT_ADD
3. 调用 r_brk 地址处的指令
4. ltrace 在 r_brk 处的断点被命中
5. rdebug_bp_on_hit() 回调检查 r_state == RT_CONSISTENT 后调用 crawl_linkmap()
6. 新库的 PLT 符号被加入，后续对该库函数的调用就能被拦截

*** ** * ** ***

## 六、事件循环架构

ltrace 采用事件驱动架构，主循环非常简洁（libltrace.c:188-195）：

![](articles/a37/images/a37-010.jpg)

### 6.1 事件生成（next_event）

next_event()（sysdeps/linux-gnu/events.c:137-338）是整个系统的驱动者：

1. **检查延迟事件队列** ——在单步执行期间排队的事件优先处理
2. **调用 waitpid(-1, &status, __WALL)** ——阻塞等待任何被跟踪进程的状态变化（__WALL 确保包括所有线程）
3. **分类事件类型：**

![](articles/a37/images/a37-011.png)

**区分系统调用和断点：** x86-64 上使用 syscall_p() 函数（sysdeps/linux-gnu/x86/trace.c:78-109），通过 PTRACE_PEEKUSER 读取 orig_rax，判断是否处于系统调用路径。

### 6.2 事件分发（handle_event）

handle_event()（handle_event.c:82-190）是一个大的 switch 语句：

![](articles/a37/images/a37-012.jpg)

### 6.3 事件处理器回调

每个进程可以注册可选的事件处理器。最典型的应用场景：

- **ltrace 退出处理** ：当收到 SIGINT/SIGTERM 时，安装 ltrace_exiting_handler，停止所有线程，禁用所有断点，通过 PTRACE_DETACH 分离
- **vfork 处理** ：安装 process_vfork_handler，等待父子进程正确分离

*** ** * ** ***

## 七、库函数调用的完整拦截流程

这是 ltrace 最关键的执行路径。以下追踪一次 printf("hello") 调用从被拦截到输出的全过程。

### 7.1 函数调用阶段

![](articles/a37/images/a37-013.jpg)

### 7.2 函数返回阶段

![](articles/a37/images/a37-014.jpg)

### 7.3 调用栈的作用

调用栈是 ltrace 区分"函数调用"和"函数返回"的核心数据结构。每个条目记录：

![](articles/a37/images/a37-015.jpg)

当断点命中时：

- **调用栈中找不到匹配的 return_addr** → 这是一个新的函数调用，压栈 + 在返回地址设断点
- **调用栈中找到了匹配的 return_addr** → 这是一个函数返回，弹栈 + 输出返回值

这自然地处理了嵌套调用和递归调用。

*** ** * ** ***

## 八、参数和返回值的提取

### 8.1 x86-64 System V ABI 参数传递规则

x86-64 平台上，参数按照 System V ABI 规则传递（sysdeps/linux-gnu/x86/fetch.c）：

![](articles/a37/images/a37-016.png)

**返回值：** %rax（及 %rdx 用于 128 位返回值）。

### 8.2 x86-64 参数分类算法

ltrace 实现了一套简化版的 ABI 参数分类逻辑（fetch.c:435-545），用于处理结构体类型参数：

- **INTEGER 类** ：放入通用寄存器
- **SSE 类** ：放入 xmm 寄存器
- **MEMORY 类** ：放入栈
- **X87 类** ：x87 栈

这确保了即使对于复杂类型（嵌套结构体等），ltrace 也能正确读取。

### 8.3 值的延迟提取

ltrace 采用"延迟提取"策略。参数首先存储为 VAL_LOC_INFERIOR（只记录在被跟踪进程中的地址），只有当真正需要格式化输出时，才通过 value_reify() 使用 umovebytes() 将数据复制到 ltrace 本地。这种设计避免了不必要的内存读取。

*** ** * ** ***

## 九、输出格式化系统

### 9.1 output_left —— 函数调用输出

output_left()（output.c:429-501）负责输出函数调用的左半部分：

![](articles/a37/images/a37-017.jpg)

关键步骤：

1. 输出时间戳（如果启用 -t）
2. 输出 PID（如果启用 -p，多进程模式）
3. 按调用嵌套深度缩进
4. 输出库名和函数名（C++ 名可选 demangle）
5. 根据符号原型依次提取并格式化每个参数（使用 lens 格式化策略）

### 9.2 output_right —— 返回值输出

output_right()（output.c:503-629）负责输出函数调用的右半部分：

![](articles/a37/images/a37-018.jpg)

### 9.3 Lens 格式化策略

Lens 是 ltrace 的格式化策略系统（lens_default.h:27-51），每种类型可以附加不同的显示格式：

![](articles/a37/images/a37-019.png)

Lens 可以通过配置文件绑定到特定函数参数。

*** ** * ** ***

## 十、多线程/多进程处理

### 10.1 线程组模型

ltrace 用 struct Process 代表一个任务（线程），所有同属一个线程组的任务共享一个 leader process。leader 维护共享状态：

- 断点字典（所有线程共享相同的断点表）
- 库列表
- 调用栈

### 10.2 单步执行中的线程协调

在单步越过断点时，必须确保没有其他线程能观察到断点指令。ltrace 的解决方法（trace.h:57-103）：

![](articles/a37/images/a37-020.jpg)

这是一个状态机，跟踪每个线程在单步协议中的进度。

### 10.3 fork/clone 跟踪

由于设置 PTRACE_O_TRACEFORK/TRACECLONE，当目标进程调用 fork() 或 pthread_create() 时，ltrace 会收到 EVENT_CLONE 事件。handle_clone()（handle_event.c:255）为新进程/线程创建 Process 结构体，初始化其断点，并将其加入跟踪。

*** ** * ** ***

## 十一、架构可移植性

ltrace 通过抽象后端接口（backend.h）支持多种 CPU 架构：

![](articles/a37/images/a37-021.png)

每种架构需要实现的接口：

- get/set_instruction_pointer() —— 读写指令指针
- get_stack_pointer() / get_return_addr() —— 读取栈信息
- arch_fetch_arg_init/next/retval() —— 参数和返回值提取（按 ABI）
- arch_plt_sym_val() —— PLT 地址计算
- arch_enable/disable_breakpoint() —— 断点管理
- syscall_p() —— 系统调用检测

*** ** * ** ***

## 十二、总结

ltrace 的工作流程可以概括为以下步骤：

1. **启动阶段** ：通过 ptrace 附加到目标进程，解析 ELF 文件获取 PLT 符号表
2. **钩入链接器** ：在 _start 设置入口断点，命中后通过 DT_DEBUG 找到 r_debug，在 r_brk 放置断点以监控运行时库加载
3. **设置断点** ：在每个 PLT 入口放置 INT3 断点
4. **事件循环** ：waitpid 等待，收到 SIGTRAP 后分类处理
5. **函数调用** ：读取寄存器获取参数，将函数信息压入调用栈，在返回地址放置断点，输出调用信息
6. **函数返回** ：读取寄存器获取返回值，弹出调用栈，删除返回地址断点，输出返回值
7. **动态库跟踪** ：当 r_brk 断点命中时，遍历 link_map 链发现新加载的库

ltrace 的设计体现了几个精妙之处：

- **PLT 断点而非函数体断点** —— 自然覆盖所有动态调用，无需在数十万个函数入口设断点
- **调用栈 + 返回地址断点** —— 优雅地区分函数调用和返回
- **r_brk 钩子** —— 无需轮询即可实时感知新库加载
- **事件驱动架构** —— 统一的事件模型处理所有 ptrace 事件
- **ABI 级别的参数提取** —— 实现了完整的 x86-64 参数分类算法
