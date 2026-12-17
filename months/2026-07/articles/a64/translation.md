# 使用 Intel LBR 估算分支概率

**目录：**

-   温习 LBR
-   进入一个真实案例
-   收集分支统计
-   分析虚函数调用与跳转表
-   其他参考

------------------------------------------------------------------------

Intel LBR（Last branch record，最后分支记录）是我最喜欢的 CPU 性能监控特性之一。我之前写过它一个有趣的用法：[这篇博客](https://easyperf.net/blog/2019/04/03/Precise-timing-of-machine-code-with-Linux-perf)讲了怎么不用花哨的代码插桩，就测出一段汇编指令序列的周期数。今天我要写 LBR 另一个我在用的有趣用法。具体来说，有像这样的代码：

```
if (condition)
  // do something
else
  // do something else
```

知道条件为真和为假的时间各占多少会很有意思。为什么我们想知道这个？这是做出更好优化决策所需的关键数据之一。知道条件有 99% 的时间为假，我们最好把条件反过来、把 `else` 分支放在前面^1^。我们还可能想把 `true` 分支单独抽成一个函数^2^。

本文我会展示一种不碰源码就拿到这些数据的办法。你需要的只是一个 Linux 环境，配上不太旧的 Linux perf 工具。

我得说，通常直接对代码插桩（比如用 printf 记录所有条件结果）比用复杂的性能监控特性要简单。手工插桩的测量精度会稍好一点，但差别通常可以忽略。缺点在于插桩会带来更多运行时性能开销，而用 LBR 几乎是免费的。

这看起来插桩法明显胜出，但有些场景下你根本没这个选项。第一个场景是你拿不到应用的源代码。我们在 Intel 就遇到这种情况：人们在 NDA 下工作于客户的应用程序，拿不到该应用的源码。第二个场景是你有源码，但你不知道软件是怎么构建的，或者自己构建不了。

如果你属于上面两种情况之一，那最好读读本文，了解所有可用的选项。

### 温习 LBR

让这一切得以发生的底层 CPU 特性叫 LBR（Last Branch Record）。LBR 用来跟踪程序的控制流。它用 MSR（Model Specific Registers，模型特定寄存器）保存最近发生过的分支历史。为什么我们对分支这么感兴趣？因为这正是我们能够确定程序控制流的方式。由于我们关心的是分支——它们总是一个基本块里的最后几条指令，而基本块内的所有指令保证会执行一次——我们就可以只关注分支。用这些控制流统计，我们能确定程序的哪条路径（基本块链）最热。这条热块链有时也叫超级块（Hyper Block）。

传统上，一个 LBR 条目^3^有两个重要组成部分：`FROM_IP` 和 `TO_IP`，基本上就是分支的源地址和目的地址。如果我们收集足够长的源-目的对历史，就能展开程序的控制流。就像调用栈一样！听起来简单美好，对吧？没那么轻松，但请继续读，结合例子会更清楚。

### 进入一个真实案例

为了展示它的威力，我拿了我[上一期比赛](https://easyperf.net/blog/2019/04/10/Performance-analysis-and-tuning-contest-2)里的例子。这是 [7zip 基准测试](https://github.com/llvm-mirror/test-suite/tree/master/MultiSource/Benchmarks/7zip)，衡量压缩与解压速度。

首先用 [TMAM 流程](https://easyperf.net/blog/2019/02/09/Top-Down-performance-analysis-methodology)跑一下，看看瓶颈在哪里：

```
$ ~/pmu-tools/toplev.py --core S0-C0 -l1 -v --no-desc taskset -c 0 ./7zip-benchmark b
S0-C0    FE             Frontend_Bound:          10.93 +-     0.00 % Slots below
S0-C0    BAD            Bad_Speculation:         41.98 +-     0.00 % Slots       <==
S0-C0    BE             Backend_Bound:           14.29 +-     0.00 % Slots
S0-C0    RET            Retiring:                32.80 +-     0.00 % Slots below
```

好，往下钻到下一层：

```
$ ~/pmu-tools/toplev.py --core S0-C0 -l2 -v --no-desc taskset -c 0 ./7zip-benchmark b
S0-C0    FE             Frontend_Bound:                             13.74 +-     0.00 % Slots below
S0-C0    BAD            Bad_Speculation:                            39.32 +-     0.00 % Slots
S0-C0    BE             Backend_Bound:                              15.61 +-     0.00 % Slots
S0-C0    RET            Retiring:                                   31.28 +-     0.00 % Slots below
S0-C0    FE             Frontend_Bound.Frontend_Latency:             8.48 +-     0.00 % Slots below
S0-C0    FE             Frontend_Bound.Frontend_Bandwidth:           5.28 +-     0.00 % Slots below
S0-C0    BAD            Bad_Speculation.Branch_Mispredicts:         39.29 +-     0.00 % Slots       <==
S0-C0    BAD            Bad_Speculation.Machine_Clears:              0.03 +-     0.00 % Slots below
S0-C0    BE/Mem         Backend_Bound.Memory_Bound:                  7.14 +-     0.00 % Slots below
S0-C0    BE/Core        Backend_Bound.Core_Bound:                    8.47 +-     0.00 % Slots below
S0-C0    RET            Retiring.Base:                              31.15 +-     0.00 % Slots below
S0-C0    RET            Retiring.Microcode_Sequencer:                0.12 +-     0.00 % Slots below
```

我们看到这个应用里有很多分支预测错误。也可以用 perf 统计来确认：

```
$ perf stat ./7zip-benchmark b
        3368666620      branches                  #  362,573 M/sec
         432791583      branch-misses             #   12,85% of all branches
```

下一步是定位代码里分支预测错误最多的确切位置。为什么要这么做，请看我的[自顶向下性能分析方法论](https://easyperf.net/blog/2019/02/09/Top-Down-performance-analysis-methodology)那篇文章。我用 `BR_MISP_RETIRED.ALL_BRANCHES_PS` 精确事件（PEBS）来定位问题触发的确切指令。

```
$ perf record -e cpu/event=0xc5,umask=0x0,name=BR_MISP_RETIRED.ALL_BRANCHES_PS/ppp ./7zip-benchmark b

 % of samples     address        instruction

    0.00 : ┌─┬───> 4edab0:       mov    ecx,ecx
    0.00 : │ │     4edab2:       movzx  eax,WORD PTR [r9+rcx*2]
    4.36 : │ │     4edab7:       cmp    ebp,0xffffff
    0.66 : │ │ ┌── 4edabd:       ja     4edad0
    0.00 : │ │ │   4edabf:       shl    ebp,0x8
    0.00 : │ │ │   4edac2:       shl    r10d,0x8
    0.00 : │ │ │   4edac6:       movzx  edx,BYTE PTR [r8]
    0.00 : │ │ │   4edaca:       inc    r8
    0.00 : │ │ │   4edacd:       or     r10d,edx
    0.00 : │ │ └─> 4edad0:       mov    edx,ebp
    0.00 : │ │     4edad2:       shr    ebp,0xb
    0.00 : │ │     4edad5:       imul   ebp,eax
    0.00 : │ │     4edad8:       mov    esi,r10d
!-> 8.77 : │ │     4edadb:       sub    esi,ebp
!-> 8.74 : │ │ ┌── 4edadd:       jae    4edb00            <== THIS IS OUR BRANCH
    0.00 : │ │ │   4edadf:       mov    edx,0x800         <== TRUE CASE
    0.00 : │ │ │   4edae4:       sub    edx,eax
    0.00 : │ │ │   4edae6:       shr    edx,0x5
    0.00 : │ │ │   4edae9:       add    edx,eax
    0.00 : │ │ │   4edaeb:       mov    WORD PTR [r9+rcx*2],dx
    0.00 : │ │ │   4edaf0:       lea    ecx,[rcx+rcx*1]
    2.03 : │ │ │   4edaf3:       cmp    ecx,0x100
    0.47 : │ └──── 4edaf9:       jb     4edab0
    0.00 : │   │   4edafb:       jmp    4edb26
    0.00 : │   │   4edafd:       nop    DWORD PTR [rax]
    0.00 : │   └─> 4edb00:       sub    edx,ebp           <== FALSE CASE
    0.00 : │       4edb02:       mov    edi,eax
    0.00 : │       4edb04:       shr    edi,0x5
    0.00 : │       4edb07:       sub    eax,edi
    0.00 : │       4edb09:       mov    rdi,QWORD PTR [rsp-0x68]
    0.00 : │       4edb0e:       mov    WORD PTR [r9+rcx*2],ax
    0.00 : │       4edb13:       lea    ecx,[rcx+rcx*1]
    0.00 : │       4edb16:       add    ecx,0x1
    0.00 : │       4edb19:       mov    ebp,edx
    0.00 : │       4edb1b:       mov    r10d,esi
    2.12 : │       4edb1e:       cmp    ecx,0x100
    0.40 : └────── 4edb24:       jb     4edab0
```

好，现在我们知道是哪个分支造成了性能低效。与上面汇编对应的代码片段如下（代码里具体在做什么不太重要）：

```
do {
  ttt = *(prob + symbol);
  if (range < ((UInt32)1 << 24)) {
    range <<= 8;
    code = (code << 8) | (*buf++);
  };
  bound = (range >> 11) * ttt;
  if (code < bound) {               // <== This is mispredicted branch
    range = bound;
    *(prob + symbol) = (UInt16)(ttt + (((1 << 11) - ttt) >> 5));
    symbol = (symbol + symbol);
  } else {
    range -= bound;
    code -= bound;
    *(prob + symbol) = (UInt16)(ttt - (ttt >> 5));
    symbol = (symbol + symbol) + 1;
  }
} while (symbol < 0x100);
```

### 收集分支统计

咱们对这个工作负载做性能剖析，每次采样都收集分支栈。做法可以参考我之前一篇文章里的同样流程：[用 Linux perf 精确测量机器码的时间](https://easyperf.net/blog/2019/04/03/Precise-timing-of-machine-code-with-Linux-perf)。

```
$ ~/perf record -b -e cycles ./7zip-benchmark b
[ perf record: Woken up 68 times to write data ]
[ perf record: Captured and wrote 17.205 MB perf.data (22089 samples) ]
```

现在把收集到的分支栈内容导出来：

```
$ ~/perf script -F brstack &> dump.txt
```

如果看 `dump.txt` 的内容（可能很大），会看到类似这样：

```
0x4edabd/0x4edad0/P/-/-/2  0x4edaf9/0x4edab0/P/-/-/29  0x4edabd/0x4edad0/P/-/-/2  0x4edb24/0x4edab0/P/-/-/23  0x4edadd/0x4edb00/M/-/-/4  0x4edabd/0x4edad0/P/-/-/2  0x4edb24/0x4edab0/P/-/-/24  0x4edadd/0x4edb00/M/-/-/4  0x4edabd/0x4edad0/P/-/-/2  0x4edb24/0x4edab0/P/-/-/23  0x4edadd/0x4edb00/M/-/-/1  0x4edabd/0x4edad0/P/-/-/1  0x4edb24/0x4edab0/P/-/-/3  0x4edadd/0x4edb00/P/-/-/1  0x4edabd/0x4edad0/P/-/-/1  0x4edb24/0x4edab0/P/-/-/3  0x4edadd/0x4edb00/P/-/-/1  0x4edabd/0x4edad0/P/-/-/1  0x4edb24/0x4edab0/P/-/-/3  0x4edadd/0x4edb00/P/-/-/4  0x4edabd/0x4edad0/P/-/-/42  0x4edd16/0x4ed9f0/P/-/-/13  0x4edca1/0x4edcd7/P/-/-/17  0x4edc5f/0x4edc72/P/-/-/2  0x4edc9f/0x4edc40/P/-/-/4  0x4edc5f/0x4edc72/P/-/-/3  0x4edc9f/0x4edc40/P/-/-/3  0x4edc5f/0x4edc72/P/-/-/2  0x4edc9f/0x4edc40/P/-/-/9  0x4edc5f/0x4edc72/P/-/-/4  0x4edc9f/0x4edc40/P/-/-/29  0x4edc5f/0x4edc72/P/-/-/2
```

**这是一个分支栈**，由 32 个 LBR 条目组成。每个条目有 `FROM` 和 `TO` 地址、预测标志（`M`/`P`）以及周期数（每个条目最后一位的那个数字）。条目格式在 perf script 的[规范](http://man7.org/linux/man-pages/man1/perf-script.1.html)里有说明。

为了计算某个分支被走了多少次，我们关心的是 FROM/TO 对。这是个简单的情况，我们只需在 dump 里 grep，用 `FROM` 作为分支指令的地址、`TO` 作为分支的目的地：

```
# 分支被走了多少次：
$ grep "0x4edadd/0x4edb00" dump.txt -o | wc -l
20038
```

知道相反的情况会有点棘手，因为未走的分支不会被 LBR 机制记录。但这个例子里可以做。当 `0x4edadd` 分支未走时，会走 `0x4edaf9` 或 `0x4edafb` 这两个分支之一。

```
# 分支未被走多少次：
$ grep "0x4edaf9/0x4edab0" dump.txt -o | wc -l
17246
$ grep "0x4edafb/0x4edb26" dump.txt -o | wc -l
2475
合计：17246 + 2475 = 19721
```

现在也可以算出这个条件为真/为假的频率：

```
比例：F = 20038 / 39759 = 50.3%
比例：T = 19721 / 39759 = 49.6%
```

这样的数字让我很惊讶，所以我决定手工对代码插桩，把基准测试这一处所有分支结果都记录下来：

```
比例：F = 56953776 / 114025796 = 49.9%
比例：T = 57072020 / 114025796 = 50.0%
```

确实，这个分支为真的概率是 50%。

### 分析虚函数调用与跳转表

这个技术对判断间接分支和间接调用的结果特别有用。间接分支通常来自把 switch 语句转换成跳转表。间接调用常见于 C++ 代码，来自虚函数调用。

我们看一个收集统计、找出哪个虚函数调用次数最多的例子。我们有类 `B`、`C`、`D`，都派生自 `A`。三个类都实现了公共接口 `foo()`（完整源码在我的 [github](https://github.com/dendibakh/dendibakh.github.io/tree/master/_posts/code/BranchProbabilitiesUsingLBR)）：

```
int main() {
  const int min = 0;
  const int max = 9;
  std::default_random_engine generator;
  std::uniform_int_distribution<int> distribution(min,max);

  B b;
  C c;
  D d;
  A* a = nullptr;
  for (int i = 0; i < 100000000; i++) {
    int random_int = distribution(generator);
    if (random_int == 0)
      a = &b; // 10% probability
    else if (random_int < 4)
      a = &c; // 30% probability
    else
      a = &d; // 60% probability
    a->foo(random_int);
  }

  return 0;
}
```

先确认循环里确实有间接调用：

```
$ perf record ./a.out
$ perf annotate --stdio -M intel -l main
    0.00 : ┌─> 4005f0:       lea    rdx,[rsp+0x10]
    0.00 : │   4005f5:       mov    rsi,rsp
    4.63 : │   4005f8:       mov    rdi,rdx
    7.16 : │   4005fb:       call   400720 std::uniform_int_distribution<int>::operator()
    0.00 : │   400600:       test   eax,eax
    7.41 : │   400602:       lea    rdi,[rsp+0x20]
    0.00 : │   400607:       je     400613 <main+0x73>
    0.19 : │   400609:       cmp    eax,0x3
    0.00 : │   40060c:       mov    rdi,r12
   12.86 : │   40060f:       cmovg  rdi,rbp
   28.33 : │   400613:       mov    rdx,QWORD PTR [rdi]
    0.00 : │   400616:       mov    esi,eax
   32.38 : │   400618:       call   QWORD PTR [rdx]       <== this is our virtual call
    0.00 : │   40061a:       sub    ebx,0x1
    7.03 : └─  40061d:       jne    4005f0 <main+0x50>
```

我做了分析文中第一个例子时做的所有步骤（见上面），收集了调用次数：

```
# B::foo() 的调用次数
$ grep "0x400618/0x4008c0" dump.txt -o | wc -l
6041
# C::foo() 的调用次数
$ grep "0x400618/0x4008d0" dump.txt -o | wc -l
18219
# D::foo() 的调用次数：
$ grep "0x400618/0x4008e0" dump.txt -o | wc -l
33914

# 总调用次数：58174
```

算出调用频率，得到的是：

```
B::foo(): 10.3%
C::foo(): 31.3%
D::foo(): 58.3%
```

你看，结果相当准确，离我们的预期不远。

### 其他参考

我推荐看看 Andi Kleen 在 lwn.net 上的文章：[第一部分](https://lwn.net/Articles/680985/)、[第二部分](https://lwn.net/Articles/680996/)。他在里面讲了 LBR 特性其他重要的用法：

1.  收集基本块频率
2.  检测「超级块」^4^
3.  计算分支预测错误
4.  捕获调用图

1.

    例子见[这里](https://easyperf.net/blog/2019/03/27/Machine-code-layout-optimizatoins#basic-block-placement)。↩︎

2.

    例子见[这里](https://easyperf.net/blog/2019/03/27/Machine-code-layout-optimizatoins#function-splitting)。↩︎

3.

    见 https://software.intel.com/sites/default/files/managed/7c/f1/253669-sdm-vol-3b.pdf，章节 "17.4.8 LBR Stack"。↩︎

4.

    超级块有时也叫 Hyper Block。它是一串热基本块，不一定按顺序连续排布在物理地址上，但常常顺序执行（即一个基本块是另一个基本块的后继）。↩︎
