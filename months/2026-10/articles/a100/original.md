# LPC2026: 16KB内核栈太大，动态内核栈的可行途径？

原创 独树居士

_2026年10月6日 14:25_ _捷克_

LPC2026正在布拉格火热召开中，第一天，遇到了很多新老朋友。国内也有不少公司的不少人过来。

![图 1](images/01.png)

> 编者图译（AI 辅助）· [图 1 原图](https://mmbiz.qpic.cn/sz_mmbiz_png/N0VDHMX3yiaJ02y3ViaMbdG2gYa73MssPSGnwC7UHJdCPEIUU1gibUfCcNB2aDjedwKN2w3u4CKPwU20kPPJp22DHicYHkd3jCyIJzXrib5mYaicg/640?wx_fmt=png&from=appmsg#imgIndex=0)：欢迎参加 2026 年 Linux Plumbers 大会！10 月 5 至 7 日，捷克布拉格。请从这里进入（2 号主入口）。

在10月5日下午的MM mc上，Will Deacon阐述了他对ARM64动态内核栈的理解以及他和Google在此方面的工作。

当前的Android生态上，用户态有大量的threads，每个thread在内核态对应的stack大小是16KB。而这个16KB很有可能是过量的，比如绝大多数的场景下，内核可能只需要用到8KB，但是基于简单和安全的设计，16KB是一个安全的大值，让各种场景都有足够的stack，但是这种设计也会产生较多的内存浪费：

![图 2](images/02.png)

> 编者图译（AI 辅助）· [图 2 原图](https://mmbiz.qpic.cn/mmbiz_png/N0VDHMX3yiaLphMIBTMDLZso3IXDLVgHdLsu3ia9KZKdgIzINTbYgYV6rXiahOvNBmVDnPXH4JEShXiaXrYjlCMdtGvcFa6ccWt5EH6Q0ZyMcvY/640?wx_fmt=png&from=appmsg#imgIndex=1)：每个任务独占 16 KB 内核栈，内存常驻，对齐要求也偏高。Android 有两三千个系统线程，另有数千个用户线程。设备空闲时也可能有超过 5000 个线程，负载上来后，内核栈约占 100 MiB。云端也有同样的问题：数百万个线程，全机群闲置的栈页合计可达 PB 级。栈空间常常用不满，可一旦溢出，后果就很严重。旁边的安全标志写着「正确堆放」。

当前，部分Android vendors通过强行hack Android内核实现动态内核栈（注意这部分工作无法透过Android hooks来完成）：

![图 3](images/03.png)

> 编者图译（AI 辅助）· [图 3 原图](https://mmbiz.qpic.cn/mmbiz_png/N0VDHMX3yiaIR9PpoEEV9C2v0WmoPeicPJUvCK7ia1gwOZZrhDarJCKpmlMsneicVwkperF28d3J8krmzLrLbxc6uHVvwbWUljKBHQyoiaUjyZNQ/640?wx_fmt=png&from=appmsg#imgIndex=2)：Android 有数十亿台活跃设备，近来逐渐统一采用通用内核映像，优先向上游提交改动，厂商通过钩子定制。许多厂商在内核主线之外实现了触发缺页异常时分配内存的动态栈。改动太大，厂商钩子做不到；有些情形下可能不够可靠，各家还得长期各自维护。Android 当时尚无替代方案。

其实现方法是，借用kernel stack是Virtually mapped stacks的特点，缺省只映射4KB的物理地址，在stack overflow的fault里面，执行分配，将stack逐步扩展（虚拟地址找到对应的物理页，类似针对userspace内存的page fault的时候分配和映射）。此方法最早由Pasha提出，后面Linus Walleij进行了rebase并port到arm64:

![图 4](images/04.png)

> 编者图译（AI 辅助）· [图 4 原图](https://mmbiz.qpic.cn/mmbiz_png/N0VDHMX3yiaKYMibYd7MKrXTaUjfERl4xoBibebTJIjBy4C0n6meIKvICf2B7Te2kicrXtA3iatHwSCkcyTdDsibOib3tpPZsYCkubChv6MlMR4kH8/640?wx_fmt=png&from=appmsg#imgIndex=3)：Linus Walleij 在 `b4/aarch64-dynamic-kernel-stacks-v7.1-rc1` 分支上，把 Pasha 的系列补丁移到新的代码基线上，并移植到 arm64。

Will Deacon对这种方法的robust存疑。所以探寻不同的解决方法。在这个探索过程中，Google首先measure了Android的case，发现其实绝大多数场景下8KB真地是够了(包括CTS/VTS等)，真正的问题发生了内存压力测试MemoryPressureTest引发的direct reclaim场景：

![图 5](images/05.png)

> 编者图译（AI 辅助）· [图 5 原图](https://mmbiz.qpic.cn/mmbiz_png/N0VDHMX3yiaJw3uDtXIDgsuNUj6S5VDkde2n1NINoFY8W8Jwj8fecbhKBl4Y5iavgQLicy4DeicxiclRF257B9rwK5uGNdCqOdcMOEhdZV2oUQ7E/640?wx_fmt=png&from=appmsg#imgIndex=4)：「8 KB 应该谁都够用了吧？」在 QEMU 中用 Debian 编译内核、Android 提交前后的测试以及 CTS/VTS 都通过了，内存压力测试却失败了。表中列出各档栈大小的问题：4 KB 在启动探测驱动时崩溃；8 KB 在高压下直接回收内存时溢出；当时的虚拟映射栈不支持 12 KB；16 KB 则利用率低。右侧调用栈显示，缺页、分配和回收之后还有换出写入、中断和调度跟踪。

direct reclaim可以认为是2个工作的叠加：引发direct reclaim的工作路径本身需要stack；direct reclaim自己也是一个复杂的工作，需要stack。所以2个工作在同样一个调用stack发生，引发8KB以上stack的overflow。

譬如：

![图 6](images/06.png)

> 编者图译（AI 辅助）· [图 6 原图](https://mmbiz.qpic.cn/mmbiz_png/N0VDHMX3yiaKumVMwyiaxIuVXqAGDJo2MTUn9qBCqebxYdjWzCNhkneurfbVVWmQEBONkOEnEuYrHT2oXYQsXUcbXuVohpgCtxJFlPM7XEh98/640?wx_fmt=png&from=appmsg#imgIndex=5)：「直接回收频频出现」。从下往上读这段调用栈：`handle_mm_fault` 处理缺页，分配内存走到 `__alloc_pages_slowpath`，再由 `try_to_free_pages` 发起回收。逐出内存页时，`swap_writepage` 又走到了同步写入路径，调用 `submit_bio_wait` 等待块设备请求完成。

上述overflow的调用栈涉及到多个软件实体：

![图 7](images/07.png)

> 编者图译（AI 辅助）· [图 7 原图](https://mmbiz.qpic.cn/sz_mmbiz_png/N0VDHMX3yiaIzMGDQ63gB8qfvly5RrEQfcHZ4ibFUNVU1LWF1L81bMFJHOYfJat5KjftY1UDsoNl9V8XaA4kSgbIgRdibhQyp7RhlbIlAOJL5k/640?wx_fmt=png&from=appmsg#imgIndex=6)：处理缺页 → 分配内存 → 直接回收 → 多代最近最少使用算法（MGLRU）选页淘汰 → 写入交换区 → `submit_bio_wait()` → 调度 → 栈溢出。

既然fault-based的动态stack扩展不被看好，Will Deacon和Suren必须探索其他可行的路径。Suren的一个探索是，把direct reclaim移动到一个单独的worker线程，这样两个工作需要的stack分离，每个8KB就足够了。

![图 8](images/08.png)

> 编者图译（AI 辅助）· [图 8 原图](https://mmbiz.qpic.cn/sz_mmbiz_png/N0VDHMX3yiaJicKNiaC3DvHLGB5WtVtk7ibGpGoF1FP9uUPL0ftJCzIX0Fcib4qtia3UnUrvvK43JVDowzqLVvmbtYMZ4jr2XK4fA3Ul7tH2Pwicxs/640?wx_fmt=png&from=appmsg#imgIndex=7)：Suren 的补丁（`[PATCH 1/1] mm/vmscan`）把直接回收函数 `do_try_to_free_pages()` 移到工作线程执行。这样一来，8 KB 栈又可以考虑了。

当然，此工作可能也潜在有复杂性问题，比如direct reclaim的回收计数怎么正确地统计。

Will在探索的另外一个方案是，让kernel stack的大小可以通过启动内核的cmdline来配置（而不是在编译时候就决定），为此，他已经发送了2个patchset：

![图 9](images/09.png)

> 编者图译（AI 辅助）· [图 9 原图](https://mmbiz.qpic.cn/sz_mmbiz_png/N0VDHMX3yiaLGk6dbt1sA4XtUVjjIK97KqjMlibGa2vTCtrZNL2QdlGU2q9GGutoD68ic4FD62CCjYmCJibKAsicD3vvWuL4JXvniaaXiajuUUo5WY/640?wx_fmt=png&from=appmsg#imgIndex=8)：第一组（`[PATCH v2 00/21]`，Will Deacon）：arm64 将溢出栈指针放入 `SP_EL1`，内核栈指针放入 `SP_EL0`，用独立异常栈统一处理栈溢出。第二组（`[RFC PATCH 00/15]`，Mostafa）：提议允许在启动命令行设置 arm64 内核栈大小，并支持 12 KB 栈。

第一个patchset是准备工作（让EL1的exception处理拥有独立的exception stack），让stack overflow的处理得到简化，从而支撑第2个patchset的通过cmdline传入stack size的工作，比如可以启动内核时候传入12KB stack。

在会上，多人提议一个可行的方案或许是，在内核进入direct reclaim等已知可能需要超过8KB stack的场景（Matthew也提到XFS的实现过程中也用了单独异步线程避免stack overflow），进行annotate，保证populate到1个16KB的stack。

![图 10](images/10.png)

> 编者图译（AI 辅助）· [图 10 原图](https://mmbiz.qpic.cn/sz_mmbiz_png/N0VDHMX3yiaI80KkbdiajRz7lKiaF5fdlTNG478jmRLx0ru06geNU2ggcmmqMbibmFGldibHgvWniaZMw2B08bYNBicSjgibiaLqA1V8KWt7HrLpM3ng/640?wx_fmt=png&from=appmsg#imgIndex=9)：当前任务使用普通的 8 KB 栈 → `stack_needs_16k()` 标明需要更大的栈 → 切到 16 KB 栈 → 直接回收 → 切回原栈。

目前，比较值得期待的是Suren的单独的worker thread是否可以工作，如果可以工作，不失为短期的一个最简实现。看起来完善的upstream解决之路还稍微有点遥远。

（2026年10月6日完成于布拉格，早晨8:23分）
