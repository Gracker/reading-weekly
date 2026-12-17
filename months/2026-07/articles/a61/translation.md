# strace，哇，好多系统调用

![](articles/a61/images/a61-001.jpg)

不认真考虑后果、不先试过替代方案，我是不敢在生产环境里跑 strace(1) 的。strace 是个了不起的工具，这大家都知道（而且不断有人重新发现）；但远没那么广为人知的是，它现在是——而且一直都是——危险的。

strace 是 Linux 的系统调用跟踪器。它目前用的是古老而晦涩的 ptrace()（进程跟踪）调试接口，其工作方式相当粗暴：每遇到一个系统调用就暂停目标进程，好让调试器读取状态。而且要做两次：系统调用开始时一次，结束时一次。

这意味着每个系统调用，strace 要暂停你的应用两次，并且每次都在应用和 strace 之间做上下文切换。就像给你的应用装了红绿灯。

> BUGS：被跟踪的进程会变慢。

某些情况下这无所谓。你的应用可能本来就已经彻底坏了，或者你是在测试环境里跑，速度不是问题。在生产环境里，你要格外小心，想清楚后果（比如：这会不会让目标因超过延迟阈值而被切走？）。更好的做法是找替代方案先试，比如 Linux 的 [perf_events](http://www.brendangregg.com/perf.html)。

## 开销

strace 的性能开销跟它所观测的系统调用速率相关。为了给个上限，这里做一个简单的、最坏情况的测试：

```
$ dd if=/dev/zero of=/dev/null bs=1 count=500k
512000+0 records in
512000+0 records out
512000 bytes (512 kB) copied, 0.103851 s, 4.9 MB/s
```

这用了 0.103851 秒。

现在加上 strace（这里我跟踪的是一个从不被调用的系统调用 accept()，但开销照样要付）：

```
$ strace -eaccept dd if=/dev/zero of=/dev/null bs=1 count=500k
512000+0 records in
512000+0 records out
512000 bytes (512 kB) copied, 45.9599 s, 11.1 kB/s
```

**慢了 442 倍**。这是最坏情况，因为 dd(1) 是以最快速度在发起系统调用。

## 好用的 strace 单行命令

```
# 让目标命令变慢，并打印每个系统调用的细节：
strace command

# 让目标 PID 变慢，并打印每个系统调用的细节：
strace -p PID

# 让目标 PID 及其新创建的子进程变慢，打印系统调用细节：
strace -fp PID

# 让目标 PID 变慢并记录系统调用，最后打印汇总：
strace -cp PID

# 让目标 PID 变慢，只打印 open() 系统调用：
strace -eopen -p PID

# 让目标 PID 变慢，只打印 open() 和 stat() 系统调用：
strace -eopen,stat -p PID

# 让目标 PID 变慢，只打印 connect() 和 accept() 系统调用：
strace -econnect,accept -p PID

# 让目标命令变慢，看它启动了哪些其他程序（也把它们变慢！）：
strace -qfeexecve command

# 让目标 PID 变慢，打印系统调用耗时（精度被扭曲的微秒级）：
strace -ttt -p PID

# 让目标 PID 变慢，打印系统调用持续时间（精度被扭曲的微秒级）：
strace -T -p PID
```

## 如何学 strace

要读懂 strace 输出，有很多可学的。下面两步能让你掌握关键的系统调用。

## 1. 学关键系统调用

你应该知道下面这 12 个关键系统调用各自做什么，你会经常在 strace 输出里看到它们。测测你的知识！这 12 个你知道几个？把鼠标悬停上去看答案。

| 系统调用 | 作用 |
|---|---|
| read | 从文件描述符（文件、套接字）读取字节 |
| write | 从文件描述符（文件、套接字）写入字节 |
| open | 打开一个文件（返回文件描述符） |
| close | 关闭文件描述符 |
| fork | 创建新进程（当前进程被 fork） |
| exec | 执行一个新程序 |
| connect | 连接到网络主机 |
| accept | 接受一个网络连接 |
| stat | 读取文件统计信息 |
| ioctl | 设置 I/O 属性，或其他杂项功能 |
| mmap | 把文件映射到进程的内存地址空间 |
| brk | 扩展堆指针 |

Click here to reveal all. 每个系统调用都有 man 手册页，所以如果你在命令行上，补一补记忆应该只需要几秒钟。

这些系统调用都有变体，所以你可能会看到 "execve" 对应 "exec"，"pread" 与 "read" 并存。这些也应该都有 man 手册页。

## 2. 一个简单的 strace 例子

你可以拿一些基本命令来练习和学习 strace：ls(1)、sleep(1)、ssh(1) 等等。

咱们先把著名的 ls -l 拿来做第一个例子。我们列 /etc，这样文件够多，输出也基本是你预期的（列出文件），而不是程序的启动与初始化。

输出开头是程序初始化：

```
$ strace ls -l /etc
execve("/bin/ls", ["ls", "-l", "/etc"], [/* 35 vars */]) = 0
brk(0)                                  = 0x9a5000
mmap(NULL, 4096, PROT_READ|PROT_WRITE, MAP_PRIVATE|MAP_ANONYMOUS, -1, 0) = 0x7f9336828000
access("/etc/ld.so.preload", R_OK)      = -1 ENOENT (No such file or directory)
open("/etc/ld.so.cache", O_RDONLY|O_CLOEXEC) = 3
fstat(3, {st_mode=S_IFREG|0644, st_size=19218, ...}) = 0
mmap(NULL, 19218, PROT_READ, MAP_PRIVATE, 3, 0) = 0x7f9336823000
close(3)                                = 0
[...]
```

execve() 变体用来运行 /bin/ls，然后加载库。会有多组，每组以 open() 一个 /lib\* 位置开始，以 close() 结束。

作为读取单行的例子：看那行 open()，再看 open(2) 的 man 手册页。手册页把这个系统调用概括为：

```
       int open(const char *pathname, int flags);
       int open(const char *pathname, int flags, mode_t mode);
```

它还详细解释了这些参数以及返回值。所以，我们的 "pathname" 是 "/etc/ld.so.cache"，flags 是 O_RDONLY\|O_CLOEXEC。它返回了 3，一个文件描述符，供后续其他系统调用使用。

输出的后面，真正的动作开始了：

```
openat(AT_FDCWD, "/etc", O_RDONLY|O_NONBLOCK|O_DIRECTORY|O_CLOEXEC) = 3
getdents(3, /* 169 entries */, 32768)   = 5280
lstat("/etc/motd", {st_mode=S_IFLNK|0777, st_size=25, ...}) = 0
lgetxattr("/etc/motd", "security.selinux", 0x9b58f0, 255) = -1 ENODATA (No data available)
readlink("/etc/motd", "/var/lib/update-motd/motd", 26) = 25
lstat("/etc/gdbinit.d", {st_mode=S_IFDIR|0755, st_size=4096, ...}) = 0
lgetxattr("/etc/gdbinit.d", "security.selinux", 0x9b5950, 255) = -1 ENODATA (No data available)
getxattr("/etc/gdbinit.d", "system.posix_acl_access", 0x0, 0) = -1 ENODATA (No data available)
getxattr("/etc/gdbinit.d", "system.posix_acl_default", 0x0, 0) = -1 ENODATA (No data available)
[...]
```

这里打开了 /etc 并读取目录项（getdents()），然后对每个文件调用 lstat()（stat() 的一个变体）以及两个扩展属性变体：lgetxattr() 和 getxattr()。getxattr() 被调用了两次，每个命名空间一次：看它的第二个参数。

收集完这些文件信息之后，ls(1) 开始排序并打印：

    clock_gettime(CLOCK_REALTIME, {1399855888, 841769117}) = 0
    write(1, "drwxr-xr-x  4 root root    4096 "..., 50drwxr-xr-x  4 root root    4096 Dec 10 23:47 acpi
    ) = 50
    stat("/etc/localtime", {st_mode=S_IFREG|0644, st_size=118, ...}) = 0
    write(1, "-rw-r--r--  1 root root      16 "..., 53-rw-r--r--  1 root root      16 Dec 10 23:48 adjtime
    ) = 53
    stat("/etc/localtime", {st_mode=S_IFREG|0644, st_size=118, ...}) = 0
    write(1, "-rw-r--r--  1 root root    1512 "..., 53-rw-r--r--  1 root root    1512 Jan 12  2010 aliases
    ) = 53
    stat("/etc/localtime", {st_mode=S_IFREG|0644, st_size=118, ...}) = 0
    write(1, "-rw-r-----  1 root smmsp  12288 "..., 56-rw-r-----  1 root smmsp  12288 Dec 10 23:47 aliases.db
    ) = 56
    stat("/etc/localtime", {st_mode=S_IFREG|0644, st_size=118, ...}) = 0
    write(1, "drwxr-xr-x  2 root root    4096 "..., 58drwxr-xr-x  2 root root    4096 Apr 25 20:47 alternatives
    ) = 58
    [...]

输出有点乱，因为 ls -l 和 strace 在往同一个终端写。write() 系统调用为每个文件打印一行输出，而且……

WTF？？为什么 ls(1) 对*每一行输出*都要对 /etc/localtime 跑一次 stat()？

## 给 ls(1) 做性能调优

上网一搜（再往下我就该去看 ls(1) 的源码了）就解释了这里看到的[问题](http://stackoverflow.com/questions/4554271/how-to-avoid-excessive-stat-etc-localtime-calls-in-strftime-on-linux)：我的 TZ 环境变量没设。设上之后，那些 stat() /etc/localtime 调用就消失了。

就这么个简单例子，我刚找到了一个性能收益。哦，呃，我当然本来就是这么设计的！

想办法让 ls(1) 跑得足够久，好做性能测量：

```
$ time ls -l `perl -e 'print "/etc " x 1000'` >/dev/null

real    0m3.562s
user    0m1.004s
sys 0m2.464s
```

加上修复之后：

```
$ time TZ=US/Pacific ls -l `perl -e 'print "/etc " x 1000'` >/dev/null

real    0m2.753s
user    0m0.804s
sys 0m1.868s
```

我刚刚**把性能提升了 23%**（2.753s 对 3.562s）。不错。（不过别因为找到并去掉 stat() 就太兴奋，它们是很快的系统调用，收益通常没这么高。）

这是个好例子，说明 strace 擅长识别哪类性能问题：所施加负载层面的问题。虽然我们是靠 strace 东摸西摸发现的，但遵循性能方法论同样能找到：针对系统调用的 [workload characterization](http://www.slideshare.net/brendangregg/velocity-stoptheguessing2013/32)（工作负载刻画）。

由于它会严重扭曲时间测量（虽然它有个 "-O overhead" 选项和启发式方法来尝试补偿），strace 不太擅长确定涉及延迟的性能问题。在系统调用接口之外它也用处不大，比如性能问题出在内核或应用更深处时。

## 与高级跟踪器相比

比较当前版本的 strace（比如 4.8 版）与当前版本的 perf_events/ktap/SystemTap/LTTng/dtrace4linux（以 2014 年为准）。

优点：

-   strace 简单。只管系统调用。POSIX 命令行接口。
-   对每类系统调用自动给出有意义的输出。你不必自己写代码。
-   到处都有，成熟。

缺点：

-   警告：可能造成显著、有时*巨大*的性能开销，最坏情况下让目标应用慢 100 倍以上。这不仅可能让它不适合生产使用，任何计时信息也可能被扭曲到具有误导性。
-   不能同时跟踪多个进程（被跟随的子进程除外）。
-   可见性局限于系统调用接口。

还有一个可能的缺点：过去 strace 有过 bug，会让目标进程或其跟随的子进程停在 STOP 状态（例如[这里](https://bugzilla.redhat.com/show_bug.cgi?id=590172)、[这里](http://lethargy.org/%7Ejesus/writes/beware-of-strace)）。这可能导致严重的生产故障，因为应用会在运行中被冻住。如果你立刻意识到并修好（杀掉 strace，再对进程 kill -CONT），也许能避免严重故障。不过根据你敲 kill 命令有多快，你可能还是造成了一批延迟达数秒的请求（离群值）。

如果你想写篇博客说 strace 多牛、展示它的使用案例，那很好，但请把上面那条「警告」抄上。

## 你知道吗？

-   strace 在法国被禁，被归类为破解工具（它可以跟踪明文 I/O）。
-   strace 设计上运行在系统调用层，这也叫它的「测试深度」。
-   在最新的开发版（12.1）里，strace 有个彩蛋：加 "-VV" 会以打印 "DIVE! DIVE!" 开始跟踪，并在 /dev/audio 上播放 aah-WOO-gah 警报。
-   第一台 strace 陈列在圣何塞的计算机历史博物馆。它造于 1961 年，用绕线电路和磁芯内存做成，每秒能跟踪多达 12 个系统调用。钣金外壳里有四个座位：给军医、副驾驶和他们的两位秘书。它能在系统调用深度下潜最多 9 小时。
-   1963 年，Digital Electronics 发布了更便宜的双座版 strace，大受欢迎。
-   最大的 strace 是苏联的「Tacti-call」级，能在系统调用深度停留 120 天以上，最大编制 160 人。它核动力，有 4 个前部、2 个后部信号管，每管通常装 9 型信号。
-   旧金山湾底有好几千台没用上的 strace，它们本来是给始终没发生的 Y2K 问题准备的，于是被凿沉了。
-   罕见的总统专机「strace one」是高级型号，据传能运行在系统调用深度之下，但规格保密。
-   在 2013 年最严重的一次 Twitter 故障中，工程师被迫把 strace 下潜到压溃深度（也叫「坍塌深度」）。他们在那个深度活了下来并找到了根因，但随后被 fail whale（失败鲸）吃掉了。

## 更多关于 strace

因为下面这些看起来没有开销警告，我给这些链接加了个确认框：

-   [The Magic of Strace](http://chadfowler.com/blog/2014/01/26/the-magic-of-strace/)（2014）
-   [Debugging obscure Postgres problems with strace](http://blog.endpoint.com/2013/06/debugging-obscure-postgres-problems.html)（2013）
-   [Using strace to Debug Stuck Celery Tasks](http://www.caktusgroup.com/blog/2013/10/30/using-strace-debug-stuck-celery-tasks/)（2013）
-   [Diagnosing Magento speed issues with strace](https://www.iweb-hosting.co.uk/blog/diagnosing-magento-speed-issues-with-strace.html)（2012）
-   [Strace -- The Sysadmin's Microscope](https://blogs.oracle.com/ksplice/entry/strace_the_sysadmin_s_microscope)（2010）
-   [strace: for fun, profit, and debugging.](http://timetobleed.com/hello-world/)（2008）
-   [Introducing strace - a System call tracing and Signal reporting tool](http://linuxgazette.net/148/saha.html)（2008）
-   [5 simple ways to troubleshoot using Strace](http://www.hokstad.com/5-simple-ways-to-troubleshoot-using-strace)（2008）

这些有用，因为它们展示了真实问题的案例，并按各位作者的关注领域和专长给出了应用 strace 的不同视角。

如果你想深入了解 strace 内部和 ptrace()，我推荐：

-   [Write Yourself an Strace in 70 Lines of Code](https://blog.nelhage.com/2010/08/write-yourself-an-strace-in-70-lines-of-code/)

## strace 之外

![](articles/a61/images/a61-002.png)

关于 strace(1)、tcpdump(8) 和 top(1) 的文章很多，但关于更难的 Linux 可观测性工具和框架的很少，比如 ltrace（库函数跟踪）、perf_events、tracepoints、kprobes、uprobes 等。我在 [SCaLE12x 主题演讲](http://www.youtube.com/watch?v=6TYC5h4yz1o)里开玩笑说过这一点，当时展示了一张只由 top、strace 和 tcpdump 组成的[简化版](http://www.slideshare.net/brendangregg/what-linux-can-learn-from-solaris-performance-and-viceversa/101) Linux 内部结构图！

strace 的可见范围有限：（可插桩的那部分）系统调用接口。右边那张 Linux 性能可观测性工具图展示了 strace 与其他工具的范围对比。当然，从系统调用请求可以推断出很多内核活动，但还有大量区域你无法直接看到。翻翻那张图，看看还有哪些工具能让你走出 strace。

我通常跳过 strace，直接去用这些别的工具，比如 perf（[perf_events](http://www.brendangregg.com/perf.html)）或其他在开发中的 Linux 动态跟踪器。它们给我更深的可见性、更低的开销和可定制的输出。不过有时最快的路就是直接把 strace 拉起来，开销可接受我就会用。

## strace 的未来

strace(1) 是个了不起的工具，但当前版本（用 ptrace()）会让目标严重变慢。要清楚 strace 带来的开销，并考虑 Linux 上使用更低成本缓冲跟踪的其他替代品。包括 perf_events、sysdig、ktap 和 SystemTap。它们中很多还允许自定义内核汇总，进一步降低开销。

Linux 3.7 引入了 [perf trace](http://www.brendangregg.com/perf.html#More)，这是 perf_events 的一个带缓冲的、类 strace 子命令，作为「[strace 的替代品](http://kernelnewbies.org/Linux_3.7#head-5f16e5d3f07c2a1601c98f4b81e522c12f6cae7b)」推出。还有 [sysdig](http://www.sysdig.org/)，允许自定义过滤和输出。将来 strace 有可能变成其中一个的包装器，那样我关于开销的所有警告就过时了（但这不代表开销可以忽视！）。
