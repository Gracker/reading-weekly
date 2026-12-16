# Linux 内核调试工具“白龙马”，显著提高工作效率

> 以下内容来自腾讯工程师aurelianliu

导语：新增加内存踩踏（内存地址被踩）调试工具（第二章介绍方法，第八章介绍其命令）。本工具可以轻松调试内核不同领域，可以辅助深入了解linux内核，研究内核过程的实现。 定位交互者，通过与内核交互，如同“寻尘”般进行系统性洞察与精准拆解，解决内核难题。 并畅想与ai agent 沙箱容器的关系。经过测试，该工具系统负载影响更小（1个点以内），数据更准确，支持范围更广。查内核各领域普遍的问题，性能问题、稳定性问题，显著提高解决问题的效率。

为了助力业务，解决业务各类问题，TencentOS团队开发了一款易用的轻量工具，通过与内核交互，如同“寻尘”般进行系统性洞察与精准拆解，做到测试性能更准确、查看问题更高效、部署线上更轻量，为用户提供丰富的 IO、CPU、mem等调试诊断功能，并且有防crash技术，增强了模块安全。

## 一、 整体介绍

框架

![](articles/a17/images/a17-001.jpg)

子领域功能

![](articles/a17/images/a17-002.jpg)

下面详细展开os_stat部分

**当前支持性能调试、性能监控、稳定性调试几大领域。**

部署工具后，可查看：（详细命令参考第八章）

（1）某多个内核函数、函数之间的时延等性能，包括函数直接running时延与running时延加上阻塞的时延

例如： t-ops os_stat -f vfs_read -1 submit_bio -s 100 -fg 7 -de 5 -o 0

（2）查看系统整体性能状态

t-ops interaction system system_performance

或者

t-ops os_stat -fg 2 -de 1

（3）查看热点链路

t-ops interaction system hot_path xxx

或者

t-ops os_stat -d /data/tkernel4 -f vfs_read -fg 0 -ht 0 -de 5 -o 0 -ft 1

（4）已知领域问题检测

t-ops interaction io scene_io xxx

t-ops interaction net scene_net xxx

t-ops interaction mem scan_memory_allocate

（5）稳定性新问题维护

（6）参数自动调优

t-ops os_stat -fg 3 -de 5

（7）可以通过libpbf与uprobe调试用户态代码

（8）通过ptrace注入代码到某一个在运行的用户进程

（9）参数值、查看lbr分支记录信息

（10）调试内存踩踏

可以调试内存踩踏。

t-ops interaction mem trampling_scan [delay] [cpumask]

t-ops interaction mem trampling_scan 5 [0-3]

防crash支持

（1）支持了内存保护，自研代码部分的内存均做保护，防止踩踏非自研代码内存

（2）当工具自研代码部分出现空指针，非法访问等crash等问题时，不会发生crash，系统会disable模块后，会继续运行正常代码，增强了模块安全能力。

目录结构

**os_stat与cpu、fs、healthcheck、io、kernel-tools、mem、net、manage组成了功能全景。os_stat作为内核模块，可以提供内核全景级别的支持，其他几个模块基于eBPF、开源工具等开发，相互之间功能独立。**

**tencentos-tools**

├ ─ ─ **completions**
├ ─ ─ **ops** 主工作目录，分了cpu、fs、healthcheck、interaction、io、kernel-tools、mem、net、os_stat、show、system子目录
│ ├ ─ ─ cpu 主要提供cpu相关的功能，例如中断、调度相关
│ ├ ─ ─ fs fs相关、文件系统修复、文件生命周期管理、预读等
│ ├ ─ ─ healthcheck 系统健康检查
│ ├ ─ ─ **interaction** 易于操作的交互接口，从子目录可以看出，是其他大部分功能的封装
│ │ ├ ─ ─ cpu 对上级cpu目录功能的shell封装
│ │ ├ ─ ─ fs 对上级fs目录功能的shell封装
│ │ ├ ─ ─ io 对上级os_stat目录、io目录功能的shell封装
│ │ ├ ─ ─ mem 对上级os_stat目录、mem目录功能的shell封装
│ │ ├ ─ ─ net 对上级os_stat目录、net目录功能的shell封装
│ │ └ ─ ─ system 对上级os_stat目录、system目录功能的shell封装，系统整体性能、多函数性能、多函数之间性能、信号等
│ ├ ─ ─ io 提供部分io功能
│ ├ ─ ─ kernel-tools 提供部分原生内核工具支持
│ ├ ─ ─ mem 内存泄漏、内存分配、虚拟内存统计等部分功能
│ ├ ─ ─ net 网络部分功能
│ ├ ─ ─ **os_stat** 主功能模块，包括os_stat、参数自动优化、ptrace、查看参数、uprobe、用户态功能
│ │ ├ ─ ─ **os_stat** 提供内核全景跟踪，包括io、fs、内存、调度、中断、网络、syscall等各个领域
│ │ ├ ─ ─ os_stat_paremter 参数自动调优
│ │ ├ ─ ─ os_stat_ptrace ptrace相关支持研究
│ │ ├ ─ ─ os_stat_show_parameter 取得内核函数的参数值
│ │ ├ ─ ─ os_stat_uprobe uprobe相关的支持
│ │ └ ─ ─ **os_stat_user** 用户态主要功能，与os_stat配合，完成内核模块的初始化、配置、数据获取与解析、存储等。
│ ├ ─ ─ show 输出当前支持的所有功能
│ ├ ─ ─ system 部分系统功能的支持
├ ─ ─ **sys-manage** 命令发现

## 二、 os_stat功能

工具主要具备两个功能：性能调优与稳定性维护，分为用户态和内核态两部分。整体结构如下图：

![](articles/a17/images/a17-003.jpg)

框图左边：

用户态通过echo proc接口或者c语言接口，来配置参数、完成函数hook，例如模块初始化时会对性能底座基本函数hook，检测系统性能时，会调用system_function_hook来完成系统级组合的hook，可以通过ftrace_patch_init对待跟踪的多个函数进行hook。支持同时hook多个函数或者变量。

框图右边：

假设hook vfs_read，左边hook完成后，右侧应用执行系统调用read，陷入内核后，如果是检测性能，会根据配置参数经过性能底座，调用stat_func_enter/stat_func_exit、并且统计block时间stat_time_stat/stat_time_finish来计数函数running时延、函数包括阻塞的整体时延。

如果是诊断是否已知问题，则执行功能底座经验沉淀部分即可，例如检测内存中预分配的block数是否已经达到free的block数一半了，超过一半会触发回写，提供iops：t-ops interaction io scene_io freeblock_is_enough_ornot

如果调试新问题，可以采用临时调试层，应用执行系统调用read，陷入内核后，执行vfs_read，会执行print_before_xx->scene_before->do_scene_template_before/do_scene_template_after，查看函数入口及返回情况；执行do_scene->do_template_scene，查看函数任意行。临时调试问题，需要在before/after添加调试信息；查看函数任意行，需要把函数copy到do_template_scene，加调试信息。

**与eBPF区别及联系**

![](articles/a17/images/a17-004.jpg)

os_stat的性能比eBPF明显好，并且可以查看函数任意行（需要做支持）。

**自动化性能调优**

在用户态中，**stat.sh 是整体的控制部分，负责拉起整个测试，**可以首先取得整体性能数据，包括 syscall、data abort 等。具体实现如下图 :

基本功能模块：

![](articles/a17/images/a17-005.jpg)

流程图：

![](articles/a17/images/a17-006.jpg)

自动化扫描函数性能，需要有一个函数的树状图，当前通过 cflow 提供。cflow 扫描 Linux 内核源码目录，形成函数调用关系树。函数树有比较清晰的函数层级，父子函数关系。

stat.sh 会根据函数树逐级扫描。首先扫描第一个函数也就是入口函数，取得性能后，再逐个扫描子函数一级，并且取得函数性能数据。扫描完成后，根据统计的性能数据，如果找到了热点，则继续继续扫描热点函数的子函数，即下一级 level。如果没有找到热点函数，例如本级函数很多无法 hook，那就需要继续扫描本级无法 hook 的所有函数的子函数，进一步协助找到热点函数。

如果扫描到某一个函数，可以 hook 成功，并且有有效数据，则记录到有效数据。如果没有有效数据或者无法 hook，则记录到无效数据函数表，供本级找不到有小函数时的本级无效函数全部扫描。

对于指针或者特殊函数，需要通过内核模块取得指针函数对应的实际函数，从而 hook 实际函数来完成数据监控。

另外当指针或者特殊函数为热点时，由于之前 cflow 还不确定这点，之前的函数树是没有其子函数级别的。因此需要通过 cflow 再次扫描此函数树桩图。

## **内存踩踏debug方法介绍**

### I. 内存踩踏场景

（1）常见现象，系统随机crash，应用随机退出等

（2）内存踩踏，访问非法地址，即访问不属于自己的地址，破坏别的进程数据，导致程序异常甚至系统crash。

（3）踩内存情形，包括：

•内存访问越界

•数组访问越界、字符串操作越界等

•非法指针

•空指针、使用已释放指针、指针类型转换错误等

•栈溢出

•多次读写数据不加锁保护、多线程使用现场不安全函数等

### II. debug内存踩踏核心思想

![](articles/a17/images/a17-007.jpg)

1.用户上下文：

用户一般运行在进程、线程、中断上下文、虚拟化、sgx等环境，踩踏内存应该发生在某一个上下文，需要找到上下文，然后类似折半查找，找到发送踩踏的函数。

2.踩踏地址：

一般同一个镜像，踩踏会概率性的重复踩踏同一个变量或者地址，需要先明确这个地址；

3.定位上下文：

（1）在进程/线程上下文调度入口__schedule()进入与退出的地方查看上述地址是否变化，如果变化，则可能是本进程本次运行踩踏内存

（2）在中断、软中断入口查看上述地址是否变化，如果变化，则可能是本次中断软中断执行期间踩踏内存

（3）尽量确认上述真正踩踏内存地方，如果不容易确认，则多个入口同时跟踪

（4）通过折半查找，确认本次上下文执行的函数，逐渐缩小范围，直到找到内存踩踏的地方

### III. 常见观察入口

__schedule() do_irq()、idt entries等

### IV. 作用与效果

举一个内存踩踏例子：

有一年发布新品，卖点视频通话（当时还比较牛），但是视频通话经常随机crash。
首先用户态查了很久，甚至更换了java 虚拟机，由于是内核问题，所以用户态没有找到原因。
然后我们用上述介绍的方法解决了这个问题。
根本原因是：
编解码从只有dma访问，增加了cpu访问，就是驱动也可以读写访问相关地址；
但是给dma的地址，是reserved，其page结构是被释放了， 当cpu访问的时候，隐藏在中间有地址转换为page的操作，并且更新了page结构一个bit，这就会随机引起用户态视频app crash，但是操作系统一直正常运行。

## io子工具介绍

命令参考第八章2.5节：`t-ops interaction io scene_io io_diagnosis`

![](articles/a17/images/a17-008.jpg)

I.通过上图可以看到，scene场景特别支持的功能：

只有用户态的interaction接口部分与最底层的scene*文件的函数是对应，架构其他部分对函数无感知。

每一个子工具都是通过interaction接口子工具指定，对应最底层scene*指定的函数。

II.非scene场景的功能，例如系统性能、函数性能、函数间的时延、热点链路等，只需要在interaction接口指定函数，底层均无需感知。

III.用户态执行命令，实际是执行tencentos-tools/ops/interaction/io/scene_io/io_diagnosis/ops-run,

命令执行完成后，自动通过get_data.py对执行结果进行解析：

![](articles/a17/images/a17-009.png)

第1和第2输出了各段的结果，第1段是fs侧的时延，第2段是block与驱动的时延。

第1，说了fs侧的问题，写可能因为更新元数据，遇到了置位BH_Shadow的bh，而被jbd2阻塞，阻塞时延1020274898cycle

"jbd2 wakes process, whoes write may blocked is in BH_Shadow: min:1 max:1020274898 avg:4981434.4195121955"

第2部分：显示了block各段的时延

第3部分：指示了本次测试的结果：

第3部分第一行：“Error, max above :"waked for ext4 write":1741255937”，说明io链路，出现在fs侧

第二行：同时显示了当时记录的详细信息，例如指示了，是卡在do_get_write_access函数。

对应上图从test_func1()->io_scene_meta_before_1唤醒，到test_func()->io_scene_meta_before被唤醒的时延

第4部分warning，只是了dirty block数太多，free太少，如果free小于dirty 2倍时，用户态写数据时，会变成直接落盘，增高iops，增加用户态写时延。

对应上图test_func13()。

总结：

本例中能够直接看到函数在do_get_write_access，或者直接报了 warning。
如果函数是一个上层的函数，例如ext4_file_write_iter消耗了时延，需要进一步查看是消耗在这个函数的哪一行时延，可以采用第四章方式，进一步定制工具。查的结论后，可以把结论沉淀到工具，下一次直接执行工具，来检查是否此处问题。

## 三、底层功能介绍

整体模块如下图：

![](articles/a17/images/a17-010.jpg)

工具在接口层提供了两类接口，命令行接口、易读的类人机交互接口。

第三方诊断函数，提供了carrier模版，每一个函数均通过carrier来承载。对于性能相关代码基本稳定成熟，一般不需要额外改动，只需要在用户态交互接口操作函数即可。性能相关的调试，需要性能准确底座支持。

对于稳定性维护与调试，可以通过定位函数执行流程关键节点来把控。

当前支持3大体系:

1.稳定性问题维护体系，可以在通用模块调试问题

2.基于时延的性能体系

3.基于基础子功能性能体系与稳定性维护体系

（1）当前链路执行时，系统周边相关联的数据

（2）实现内核基础性能，需要抽象基本的子功能单位

（3）基础性能之上搭建丰富功能，例如一次io流程、一次网络收发等work的处理

基于时延的性能体系

如何添加一个性能调试子领域功能：

![](articles/a17/images/a17-011.jpg)

举例：

函数式编程：修改（1）确定跟踪的函数名，（2）修改carrier模版，添加规则

![](articles/a17/images/a17-012.jpg)

**基于基础子功能的性能体系与稳定性维护体系**

![](articles/a17/images/a17-013.jpg)

## 添加子工具

添加一个子工具，可以方便的对接到当前工具架构上。只需要修改橙色部分即可。

![](articles/a17/images/a17-014.jpg)

上图是一个interaction接口与底层工具的简略关系图。

![](articles/a17/images/a17-015.jpg)

**hook函数信息介绍**

只需要参考橙色部分，其他不用修改。

第一个hook方式，有两种方式，优先第一类，也是后面举例的场景。

（1）只需要添加*before、*after接口挂载到scene_layer层，使用简单，before和after之间可以传递有限信息，例如返回值。

（2）可以增加整体函数接口，把接口挂到scene_layer层。这样的好处是，函数前后可以看到各类信息，不用特别传递。

本方式，在函数前后添加调试信息，然后通过get_one_func_body获取到函数原生地址，在函数中间调用执行即可。

第二个hook方式，是把函数体全部copy过来，可以参考第四章第4节易用性。可以逐行调试函数。

此类方式容易遇到全局变量，子函数等。 解决办法是：

（1）通过get_one_var、get_var取得函数变量地址。

（2）通过get_one_func，取得子函数地址。

例子：tencentos-tools/ops/os_stat/os_stat/io_scene/check_mounts.c，

工具命令：t-ops interaction io scene_io check_ns_mounts 这个命令传递了要hook的函数，并且在用户态启动配置、数据trace与传递。

**I.确认跟踪函数。**

查看mounts是否挂载数量过多，需要查看ns空间mounts和pending mounts，确认跟踪两个函数：

```
static char functions[][32] = { "commit_tree", "count_mounts", };
//static void commit_tree(struct mount *mnt)
//int count_mounts(struct mnt_namespace *ns, struct mount *mnt)
```

commit_tree查看挂载时mounts的数量、pending的数量，只需要在函数前查看即可，其参数mnt的信息，包括

1.查看挂载点：mnt->mnt_mountpoint->d_iname,

2.查看ns命名空间mounts数量：mnt->mnt_parent->mnt_ns->mounts

3.查看ns命名空间mounts pending的数量：mnt->mnt_parent->mnt_ns->pending_mounts

确定commit_tree是trace的第一个函数，只需要函数前查看，按照上图方式1，**增加*before接口：io_scene_mounts_before()**。

count_mounts接口，这个是挂载的时候报挂载失败的接口，需要查看**函数执行前后**ns->mounts和ns->pending_mounts值，

作为trace的第二个函数，按照上图方式1，**增加*before接口和*after接口：**io_scene_meta_before_1和io_scene_meta_after_1接口。

**第一个函数：commit_tree -> io_scene_mounts_before()。**

**第二个函数：count_mounts -> io_scene_meta_before_1()和io_scene_meta_after_1()**

**II.挂载到中间层**

把io_scene_mounts_before、io_scene_meta_before_1和io_scene_meta_after_1挂载到scene_layer.c/io_scene.c中对应的接口即对接到了整天框架。

**III.输出调试信息**

在这几个接口增加调试信息，可以保存到文件或者输出到终端。

1.保存到文件

（1）调试信息通过**store_info**接口存储到内存；

（2）用户态shell添加命令即可，例如：

t-ops os_stat -f **commit_tree** -1 **count_mounts****-n 2** -fg 10 -sc 68 -de $delay

其中-f -1 -2 ... -10可以指定多个函数，-n指定函数数量， -sc 68 保持不变，-de 时延；

如果指定要trace全局变量，只需要继续指定，例如count_mounts函数中有全局变量：sysctl_mount_max，

只需要顺序添加 -**2 sysctl_mount_max**，-n 说明函数数量，不需要变化。

t-ops os_stat -f **commit_tree** -1 **count_mounts** -**2 sysctl_mount_max****-n 2** -fg 10 -sc 68 -de $delay

在函数中通过get_one_var(“**sysctl_mount_max**”)或者get_var(order)就可以取得变量**sysctl_mount_max**的地址。

（3）增加interaction接口，方便使用：

tencentos-tools/ops/interaction/io/scene_io/check_ns_mounts/ops-run，把第四步命令添加到这个文件

（4）然后使用t-ops interaction io scene_io check_ns_mounts 就可以了

（5）/var/log/t-ops/os_stat.log查看调试信息。

2. printk输出到终端。

可以参考第四章的方式，第四章更侧重临时调试方式，本章更侧重沉淀工具的方式。

`t-ops os_stat -fcommit_tree``count_mounts``-n 2``-fg 10 -sc 100 -de 5`
dmesg即可查看调试信息，前提是调试信息通过pr_info等输出。

## 四、稳定性维护

1、基本步骤

如果要定位一个问题，可以直接查某一个函数，也可以根据疑点逐步查各层函数，如何方便的查一个函数：

例如需要跟踪 static int __send_signal(int sig, struct kernel_siginfo *info, struct task_struct *t, enum pid_type type, bool force)

① 修改函数模版：scene_template.c：do_scene_template_before()

● 在函数 do_scene_template_before 直接取要检查的信息，例如

● struct kernel_siginfo *info = (struct kernel_siginfo *)arg2;从而取得了 info 信息，从而可以打印需要的信息。

② 编译 ko: make -C /usr/src/kernels/http://5.4.xxx/ M=`pwd` modules 内核版本需要与服务器内核版本一致

③ ko 签名：编译好的 ko 可能需要签名（根据服务器版本来定）并且安装

④ 使能 ko，并且 hook 函数：

● echo “__send_signal” > /proc/sys/os_aware/ ftrace_hook_function

● 函数 hook 成功后，就可以通过 dmesg 查看在do_scene_template_before 添加的打印信息

2、举例

① 修改scene_template.c

```
git diff scene_template.c
diff --git a/ops/os_stat/os_stat/scene_template.c b/ops/os_stat/os_stat/scene_template.c
index f7e7dcc..f69a574 100644
--- a/ops/os_stat/os_stat/scene_template.c
+++ b/ops/os_stat/os_stat/scene_template.c
@@ -58,6 +58,17 @@ unsigned long do_scene_template_before(unsigned long arg1, unsigned long arg2, u
        */
        if (strstr(get_one_func_name(name), functions[0])) {
                /*add more debug info*/
+               /* 准备hook__send_signal : static int __send_signal(int sig,
+               * struct kernel_siginfo *info, struct task_struct *t, enum
+               * pid_type type, bool force), 需要查看第二个参数info是哪一个
+               * 信号, 第二个参数对应arg2,因此需要取得arg2
+               */
+               struct kernel_siginfo *info = (struct kernel_siginfo *)arg2;
+
+               /* 简单示意打印信号 */
+               if (info > SEND_SIG_PRIV)
+                          pr_info("%s, %d, %d", __func__, __LINE__, info->si_signo);
+
        }
        if (strstr(get_one_func_name(name), functions[1])) {
                /*add more debug info*/
```

② 编译驱动：

`make -C /usr/src/kernels/5.4.241-1-tlinux4-0017.10/ M=`pwd` modules`

如果需要，把 os_aware.ko 上传到签名网页签名

```
# insmod os_aware.ko
#echo 1 > > /proc/sys/os_aware/enable
   #echo __send_signal > /proc/sys/os_aware/ftrace_hook_function
```

③ 打印输出：patch 打印了函数名：test_func、76 行、以及信号 17

```
# dmesg -c
[  951.112251] os_aware: test_func, 76, 17
```

## 五、性能调试

用户态自动化扫描工具：(是性能调试工具，需要配合内核态模块化工具使用)

1、insmod os_aware.ko

2、执行用户态工具，通过t-ops命令:

t-ops os_stat linux_dir function flags hot delay block

（1）单点使用:t-ops os_stat -f vfs_read -1 submit_bio -s 100 -fg 7 -de 5 -o 0

t-ops interaction system function_performance vfs_read

（2）查看热点链路：t-ops interaction system hot_path xxx

(3) 查看整体性能： t-ops interaction system system_performance

3、单点使用：例如单点使用: 跟踪vfs_read的性能数据，同时输出了syscall和缺页异常等综合信息:

（1）查单个函数性能

```
#t-ops interaction system function_performance vfs_read
func:vfs_read(), num: 4729, ave latency: 3393(ns)
```

（2）查看热点链路

t-ops interaction system hot_path vfs_read

![](articles/a17/images/a17-016.jpg)

（3）查看整体性能

t-ops interaction system system_performance

![](articles/a17/images/a17-017.jpg)

## 六、小结

os_stat_blongm 工具为服务器的日常运维提供了便利和有效的支持。未来，计划对工具进行功能完善与体验优化：增加自动调优功能，根据不同 benchmark 及当前工具内核级性能统计，输出性能最优参数；实现领域定制，一键式查看某一个子领域整体性能。

1.测试性能更准确

基于ndelay函数，当设置函数delay 10ns、100ns、200ns 时，看看“白龙马”与bcc测试的准确度

![](articles/a17/images/a17-018.jpg)

(3) 查看整体性能： t-ops interaction system system_performance

2.对系统影响更小

基于fio 4k进行测试，每次测试30s，轮换测试，即测试上述项之一30s，测试原生30s； 测试1000次以上，总共测试大于30*1000s，取平均值

（1）监控1个函数，对比：部署工具：不部署工具，性能影响0.5%；

部署工具：2024.5MB/s，不部署工具：2034.1MB/s

（2）四个没有调用关系有互相唤醒关系的函数，部署工具：不部署工具，性能影响0.5%；

部署工具：2016.0MB/s，不部署工具：2027.5MB/s)，

3.效率提升

（1）沉淀的工具直接使用

（2）新开发工具，有三大体系支持，快速开发，直接部署服务器（服务器不重启）调试。
