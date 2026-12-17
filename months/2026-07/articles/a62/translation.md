# 为代码使用大页的性能收益

![](articles/a62/images/a62-001.png)

**目录：**

-   回顾内存页
-   大页既能用于数据，也能用于代码
-   例子：加速 Clang 编译
    -   基线
    -   方案一：把代码段对齐到 2MB 边界
    -   配置目标机器
    -   运行重新链接后的二进制
    -   方案二：在运行时重新映射代码段
    -   基准测试
-   结语

------------------------------------------------------------------------

很多人知道用大页（Huge Pages）存放数据有性能收益，但没多少人知道大页也能用于代码。本文展示：如果把 clang 编译器的代码段分配到大页上，它的源码编译速度能提升 5%。如果你觉得这点收益不值得费这个劲，我想说，各大云服务商对能优化出来的每一个 1% 都很在意，因为那会转化为巨大的成本节省。再说了，凭什么把性能留在桌上不要？

不过在进入正题之前，我觉得有必要先给读者简单回顾一下内存页（Memory Pages）的知识。如果你已经熟悉这些，尽管跳过这段；如果觉得太无聊，就扫一眼。我会尽量简短，保证。

## 回顾内存页

![](articles/a62/images/a62-002.png)

**虚拟地址**。应用程序操作的是虚拟地址，它有两个用途：1）保护；2）有效的物理内存管理。内存被切成页，x86 上默认页大小是 4KB，ARM 上是 16KB。于是每个地址都可以拆成「页的地址 + 页内偏移」。以 4KB 页为例，最右边 52 位是页地址，最左边 12 位是页内偏移。你只需要转换页地址（前 52 位），因为页内偏移不变。

**地址转换**。由于用户态应用不知道物理地址，硬件需要把虚拟地址转成物理地址才能访问内存中的数据。内核维护页表，里面存着从虚拟页到物理页的地址映射。如果没有硬件对这种转换的支持，那每次做 load 或 store 你都得：1）中断进程，2）内核处理该中断，3）中断服务例程「走」页表取回转换结果。那样就是 10000+ 个周期，当然无法忍受。

**TLB**。好消息是页表的改动相对不频繁，所以把最常用的一些缓存到硬件里是个好主意。这种缓存在几乎所有现代 CPU 里都有，叫 TLB（Translation Lookaside Buffer，旁路转换缓冲），保存最近的转换结果。它是有层次的：L1 ITLB（指令）、L1 DTLB（数据），接着是 L2 STLB（Shared，指令与数据共用）。在现代笔记本处理器上，L1 能放几百条最近的转换^1^，L2 能放几千条。在 x86 默认 4KB 页大小下，TLB 里的每一条目就是一个 4KB 页的映射。这样算下来，L1 TLB 能覆盖最多 1MB 内存，L2 覆盖最多 10 MB。

**页表遍历（Page Walk）**。L2 STLB 覆盖 10MB 内存空间，听起来对很多应用应该够了吧？但想想 TLB 未命中时会发生什么。好吧，你不需要中断进程，那对性能太糟了。你看，这个问题太重要，硬件这回又替你兜住了。页表的格式是由硬件规定的，操作系统必须遵循。因为硬件知道页表的格式，它就能自己去找转换结果，不用唤醒内核。这个机制叫「HW page walker」（硬件页表遍历器），在 TLB 缓存未命中时，它会在内部完成整个页表遍历，也就是发出所有必要的操作去找出所需的地址转换。这快得多，但页表遍历仍然非常昂贵。

## 大页既能用于数据，也能用于代码

如引言所说，人们通常把大页用于数据。任何对大块内存区域做随机访问的算法，都很容易遭遇 TLB 未命中。例子很多：大数组里的二分查找、大哈希表、直方图类算法等等。原因很简单：页大小相对很小（4KB），你下一次要访问的页很可能不在 TLB 缓存里。

怎么解决？当然是用大页，还能是什么？在 x86 上，除了默认的 4KB 页，你还可以分配 2MB 和 1GB 的页。我帮你算一下：一个 2MB 页能覆盖的空间，等于 512 个默认 4KB 页。而且你猜怎么着，TLB 缓存里需要的转换条目更少了。这不会彻底消除 TLB 未命中，但大幅提高了 TLB 命中的机会。我知道你可能很想知道怎么开始用大页，但我不想重复别人。何况好文章那么多。[这篇](https://rigtorp.se/hugepages/)和[那篇](https://mazzo.li/posts/check-huge-page.html)是我最喜欢的。我们最近一次 Performance Tuning Challenge 里也有例子（[Youtube](https://youtu.be/R_yX0XjdSBY?t=4571)、[幻灯片](https://docs.google.com/presentation/d/16M90It8nOK-Oiy7j9Kw27o9boLFwr6GFy55XFVzaAVA/edit#slide=id.gf46e3bea08_0_131) 第 19 页）。

如果你还跟着我，我今天想讲的是把应用的代码段映射到 Huge Pages 上。我看到很多人谈大页用于 `malloc`、`mmap` 等等。但同样的问题不只对数据存在，对指令也存在。这却不太受关注。咱们来补上这一块！

## 例子：加速 Clang 编译

我用来演示的例子是众所周知的 Clang 编译器，它的性能轮廓非常平，也就是里面没有明显的热点。相反，很多函数各占总执行时间的 1-2%。Linux 上静态构建的 clang 二进制，代码段约 60MB，装不进 L2 STLB。这种情况下很可能发生的是：多个热函数散布在这 60MB 内存空间各处，极少共享同一个 4KB 内存页。当它们开始频繁互相调用时，就开始争抢 ITLB 里的转换条目。由于 L2 STLB 的空间有限，这可能成为严重瓶颈，下面我会展示。

### 基线

为了展示给代码段使用大页的好处，我用[这里的](https://www.llvm.org/docs/GettingStarted.html)说明从源码构建了最新的 Clang 编译器。我只限于为 x86 目标构建编译器本身：

```
$ cmake -G Ninja -DCMAKE_BUILD_TYPE=Release -DLLVM_ENABLE_PROJECTS="clang" -DLLVM_TARGETS_TO_BUILD=X86 ../llvm
```

为了展示性能问题，我用新构建的编译器编译一个 LLVM 源文件，并收集 ITLB 未命中：

```
$ perf stat -e iTLB-loads,iTLB-load-misses ../llvm-project/build/bin/clang++ -c -O3 <other options> ../llvm-project/llvm/lib/Transforms/Vectorize/LoopVectorize.cpp
  180,759,568      iTLB-loads
   12,068,728      iTLB-load-misses          #    6.68% of all iTLB cache accesses

 15.416281961 seconds time elapsed
```

另外还有个不错的[小脚本](https://github.com/intel/iodlr/tree/master/tools)，构建在 Linux perf 之上，用来估算 CPU 因指令 TLB 未命中而停顿的周期占比。它能让你大致了解解决这个问题能拿到多少潜在加速。

```
$ git clone https://github.com/intel/iodlr.git
$ export PATH=`pwd`/iodlr/tools/:$PATH
$ measure-perf-metric.sh -m itlb_stalls -e ../llvm-project/build/bin/clang++ -c -O3 <other options> ../llvm-project/llvm/lib/Transforms/Vectorize/LoopVectorize.cpp
=================================================
Final itlb_stalls metric
--------------------------------------------------
FORMULA: metric_ITLB_Misses(%) = 100*(a/b)
         where, a=icache_64b.iftag_stall
                b=cycles
=================================================
metric_ITLB_Misses(%)=7.0113070100
```

![](articles/a62/images/a62-003.png)

上面的输出告诉我们，Clang 编译 `LoopVectorize.cpp` 所花周期里，有 7% 浪费在昂贵的页表遍历和填充 TLB 条目上。7% 是个不小的数字，所以确实有改进空间。你还可以给 `measure-perf-metric.sh` 加 `-r` 选项继续分析。它会在 `icache_64b.iftag_stall` 事件上采样，定位 TLB 停顿来自哪里。现在来看看我们能对这些 ITLB 未命中做些什么。

### 方案一：把代码段对齐到 2MB 边界

我们的第一个方案是让加载器/内核把应用的代码段放到预先分配的（显式）Huge Pages 上。关键要求是代码段必须对齐到大页边界，这里就是 2MB。你可能已经猜到了，这需要你重新链接二进制。

下面是把 clang 编译器重建、代码段对齐到 2MB 边界的完整命令行，注意我只加了两个 `-z` 链接选项：

```
$ cmake -G Ninja -DCMAKE_BUILD_TYPE=Release -DLLVM_ENABLE_PROJECTS="clang" -DLLVM_TARGETS_TO_BUILD=X86 ../llvm -DCMAKE_CXX_LINK_FLAGS="-Wl,-zcommon-page-size=2097152 -Wl,-zmax-page-size=2097152"
$ ninja -j `nproc` clang
```

做完之后就能看到生成的 ELF 二进制的差别：

**基线：** ![](articles/a62/images/a62-004.png)

**对齐到 2MB 边界：** ![](articles/a62/images/a62-005.png)

修改后的情况里，`PROGBITS` 段从偏移 `0xe00000` 开始，等于 14MB，是 2MB 的倍数。而基线里，`.init` 段紧跟在 `.rela.plt` 段之后，没加多少填充字节。注意 `.text` 段的大小没变——是同一份功能代码，只是偏移变了。

明显的缺点是二进制变大了。我的例子里 `clang-16` 可执行文件从 111MB 涨到 114MB。由于 ITLB 未命中问题通常出现在大型应用上，多出 2-4MB 的填充可能影响不大，但值得记住。

### 配置目标机器

重新链接二进制之后，我们需要重新配置将要使用这个「改进版」clang 编译器的机器。你应该做这几步：

```
$ sudo apt install libhugetlbfs-bin
$ sudo hugeadm --create-global-mounts
$ sudo hugeadm --pool-pages-min 2M:128
```

注意我用的是 [libhugetlbfs](https://github.com/libhugetlbfs/libhugetlbfs)，可惜它已不再积极维护了。好消息是大部分事你可以手动做，比如 `sudo hugeadm --pool-pages-min 2M:128` 命令在底层大概就是 `echo 128 | sudo tee /proc/sys/vm/nr_hugepages`。`--create-global-mounts` 也一样。详情看这个 Linux 内核[文档页](https://www.kernel.org/doc/Documentation/vm/hugetlbpage.txt)。

「为什么是 128 个大页？」你会问。嗯，clang 可执行文件代码段大小是 `0x3b6b7a4`（见上面），大约 60MB。我承认本可以少分配点，但我的系统有 16GB 内存……一旦我预留了 128 个**显式**大页，内存使用量从 0.9Gb 跳到 1.15G。那块空间对不使用大页的其他应用就不可用了。你也可以运行下面命令看分配显式大页的效果：

```
$ watch -n1 "cat /proc/meminfo  | grep huge -i"
AnonHugePages:      2048 kB
ShmemHugePages:        0 kB
FileHugePages:         0 kB
HugePages_Total:     128    <== 128 个大页已分配
HugePages_Free:      128
HugePages_Rsvd:        0
HugePages_Surp:        0
Hugepagesize:       2048 kB
Hugetlb:          262144 kB <== 占用 256MB 空间
```

### 运行重新链接后的二进制

好，大页分配好了，来跑这个二进制：

```
$ hugectl --text ../llvm-project/build_huge/bin/clang++ -c -O3 <other options> ../llvm-project/llvm/lib/Transforms/Vectorize/LoopVectorize.cpp
```

注意我在命令前加了 `hugectl --text`，按说明，它是「请求重新映射程序的 text 段」。我不宣称完全理解与之相关的所有机制。同样，如果有人能帮忙解释二进制、加载器和内核之间的所有交互，我会很高兴。

如果想省掉 `hugectl`，可以在 ELF 头里设一个特殊的位。这个位决定 text 段是否默认由大页支撑。data 段也有同样的位。翻转这个开关的方法如下：

```
$ hugeedit --text ../llvm-project/build_huge/bin/clang-16
Segment 2 0x0 - 0xc55758 () default is BASE pages
Segment 3 0xe00000 - 0x496cae1 (TEXT) default is HUGE pages   <==
Segment 4 0x4a00000 - 0x59502b0 () default is BASE pages
Segment 5 0x5c04960 - 0x6095ef8 (DATA) default is BASE pages
```

现在我可以直接运行 `../llvm-project/build_huge/bin/clang-16`，不必再用 `hugectl --text` 在运行时控制它。这一步也可以在构建编译器时完成。

我知道你等着看结果。来了……

```
$ perf stat -e iTLB-loads,iTLB-load-misses ../llvm-project/build_huge/bin/clang++ -c -O3 <other options> ../llvm-project/llvm/lib/Transforms/Vectorize/LoopVectorize.cpp
   46,838,084      iTLB-loads
    1,627,038      iTLB-load-misses          #    3.47% of all iTLB cache accesses

 14.701666694 seconds time elapsed
```

与基线相比，iTLB 未命中少了 7 倍（12M -> 1.6M），编译时间快了 5%（15.4s -> 14.7s）。可以看到我们没完全消除 iTLB 未命中，仍有 1.6M，占总停顿周期的 4.1%（基线是 7%）。

判断应用代码是否由大页支撑的一个好指标是看 `/proc/meminfo`。在我的例子里，观察到该进程用了 30 个大页，足够支撑 clang 编译器整个代码段。

```
$ watch -n1 "cat /proc/meminfo  | grep huge -i"
HugePages_Total:     128
HugePages_Free:       98 <== 30 个大页正在使用
```

### 方案二：在运行时重新映射代码段

我最近发现了另一种做法，同样的事但不需要重新编译应用。听着有意思吗？我试的时候很惊讶。

有一个 [iodlr](https://github.com/intel/iodlr.git) 库，可以自动把代码从默认页*重新映射*到大页上。最简单的用法是构建 `liblppreload.so` 库，在运行应用时预加载它。例如：

```
$ cd iodlr/large_page-c
$ make -f Makefile.preload
$ sudo cp liblppreload.so /usr/lib64/
$ LD_PRELOAD=/usr/lib64/liblppreload.so ../llvm-project/build/bin/clang++ -c -O3 <other options> ../llvm-project/llvm/lib/Transforms/Vectorize/LoopVectorize.cpp
```

结果与上一个方法难以区分：iTLB 未命中数差不多，运行时间也一样。挺酷！它的好处是，即使你拿不到源码，也能加速已有的应用。我没测重新映射本身的开销^2^，但我倾向于认为它不大。我没有深挖 `liblppreload.so` 的实现，如果你有兴趣可以看看[代码](https://github.com/intel/iodlr/tree/master/large_page-c)，不算大。

`liblppreload.so` 库既支持显式大页（EHP）也支持透明大页（THP）。默认用 THP，所以必须启用它们（`/sys/kernel/mm/transparent_hugepage/enabled` 应为 `always` 或 `madvise`）。同样可以看 `/proc/meminfo` 确认 THP 是否在用：

```
$ watch -n1 "cat /proc/meminfo  | grep huge -i"
AnonHugePages:     61440 kB     <== 30 个透明大页正在使用
HugePages_Total:     128
HugePages_Free:      128        <== 显式大页未被使用
```

如果想用 EHP，就在命令行前加 `IODLR_USE_EXPLICIT_HP=1`：

```
$ IODLR_USE_EXPLICIT_HP=1 LD_PRELOAD=/usr/lib64/liblppreload.so clang++ <...>
```

不管用显式还是透明大页，这个方法**都不需要你重新编译应用**。在你拿不到源码时尤其有用。

最后，如果你想免去应用使用者预加载 `liblppreload.so` 的麻烦，也可以把它集成进应用代码，在启动时自动重新映射代码段（[完整示例](https://github.com/intel/iodlr/tree/master/large_page-c/example)）：

```
#include "large_page.h"
int main() {
  map_status status;
  bool is_enabled;
  status = IsLargePagesEnabled(&is_enabled);
  if (status == map_ok && is_enabled) {
    status = MapStaticCodeToLargePages();
    if (status == map_ok) {
      // code section remapped
    }
  }
  // ...
}
```

### 基准测试

为了放心，我把两个方案（2MB 对齐和 iodlr 库）对着基线做了基准测试。基准测试的做法是：构建三个不同的 clang 编译器，用它们各自从源码构建 clang（即自举）。我测量编译整个代码库的总时间，也测量 iTLB 未命中。我的基准测试命令行是^3^：

```
$ perf stat -e iTLB-loads,iTLB-load-misses -- ninja -j `nproc` clang
```

![](articles/a62/images/a62-006.png) ![](articles/a62/images/a62-007.png)

那么如你所见，使用大页让较新的 Clang 编译器的编译时间大约快了 5%。方案二（iodlr 版）比方案一快，我得说对此我没有好的解释，可能只是测量误差。

## 结语

嘿，抱歉文章这么长，要讲的确实多。希望它激发了你对给代码用大页的兴趣，尤其是如果你在维护一个大型代码库。想进一步阅读，我推荐[这篇论文](https://www.intel.com/content/www/us/en/developer/articles/technical/runtime-performance-optimization-blueprint-intel-architecture-optimization-with-large-code.html)「Runtime Performance Optimization Blueprint: Intel® Architecture Optimization with Large Code Pages」，它对我帮助很大。

说到缺点，我要指出把 `.text` 重新映射到大页不是免费的，需要额外执行时间。对运行时间短的程序可能反而是害。还记得那句箴言吗？*Always Measure*（永远要测量）。另一点是透明大页（Transparent Huge Pages），它有非确定性的分配延迟和内存碎片问题。原因是要在运行时满足一个大页分配请求，Linux 内核得找到一段连续的 2MB。找不到就得整理页面，导致分配延迟明显变长。相比之下，显式大页是预先分配好的，不会有这类问题。

顺便，对付 iTLB 未命中的另一个办法是对你的应用做 [BOLT](https://github.com/llvm/llvm-project/tree/main/bolt#readme)。除其他作用外，它很可能把所有热函数聚到一起，这应该也能大幅缓解 iTLB 瓶颈。不过我认为大页是更根本的解法，因为它不依赖程序的特定行为。作为双重证明，你可以试过 BOLT 之后再上大页，看还有没有收益。

我所有实验都是在 Linux 上做的，那 Windows^4^ 或 Mac 呢？答案是我不知道是否可行，我也没试过。我找到过一些关于用大页存数据的文章，但没找到用于代码的。如果有人能提供更多见解，我会很感激。

合上本文这个「大页」之前的最后几句……如果你读的时候在想，2022 年了默认 4KB 页是不是小得不合理，嘿，咱们别捅开这一大堆麻烦。就让我把这篇[文章](https://www.sigarch.org/larger-pages/)指给你，作者是一位业内专家，他更详细地探讨了这个话题。

**脚注：**

1.

    这只是给你个直觉，不是精确数字——你很容易就能搜到。有一件事要提：通常 L1 ITLB 和 L1 DTLB 的条目数不同。例如最新 Intel Golden Cove 核心的 ITLB 有 256 个条目，DTLB 有 96 个。↩︎

2.

    我不确定用 `LD_DEBUG=statistics` 时能不能看到。如果你知道怎么测这个开销，请在评论区告诉我。↩︎

3.

    理想情况下我想至少跑 3 次，但哥们……在我的机器上编译整个 clang 代码库要一个小时左右，也许下次吧。↩︎

4.

    要在 Windows 上用大页，需要启用 `SeLockMemoryPrivilege` 安全[策略](https://docs.microsoft.com/en-us/windows/security/threat-protection/security-policy-settings/lock-pages-in-memory) 并使用 `VirtualAlloc` API。↩︎
