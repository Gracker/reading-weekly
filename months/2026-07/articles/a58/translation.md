# 使用 Linux perf 精确计时机器代码

我最近很有写作的兴致，所以在这个感觉的驱动下，我决定分享另一个我经常使用的相当有用的技术。今天我将展示如何利用 Intel [LBR](https://easyperf.net/blog/2018/06/08/Advanced-profiling-topics-PEBS-and-LBR)（Last Branch Record，最后分支记录）功能来对代码块进行基于周期的计时。精确地知道执行一定数量的汇编指令需要多少周期，这该有多棒！想知道怎么做吗？继续读下去你就会学到。先给你看看期望的报告：

```
0000000000400618   movb  $0x0, (%rbp,%rdx,1)
000000000040061d   add $0x1, %rdx
0000000000400621   cmp $0xc800000, %rdx
0000000000400628   jnz 0x400618

# 5 cycles
```

**这有多酷！**

这只是任意一段代码片段，给你展示你在本文中能看到什么。它显示了一个给定基本块（basic block）的精确周期数：块中的 4 条指令在 5 个周期内执行完毕。

我发现查看这些数字并尝试理解为什么得到它们非常有教育意义。这对改善你对 CPU 工作方式的心智模型大有帮助。

感谢 Andi Kleen 向我展示了这项技术。

## LBR 回顾

实现这一功能的底层 CPU 功能叫 LBR（Last Branch Record）。我之前写过[关于 LBR 的文章](https://easyperf.net/blog/2018/06/08/Advanced-profiling-topics-PEBS-and-LBR)，如果你想了解它是什么，建议你去看看。

LBR 用于跟踪程序的控制流。该功能使用 MSR（Model Specific Register，模型特定寄存器）来存储最近执行的分支历史。我们为什么对分支这么感兴趣？因为这是我们确定程序控制流的方式。由于分支总是基本块的最后指令，且基本块中的所有指令保证只执行一次，我们可以只关注分支。使用这种控制流统计，我们可以确定程序的最热路径。这有时被称为 Hyper Block。

传统上，LBR 条目[^1]有两个重要组件：`FROM_IP` 和 `TO_IP`，分别是分支的源地址和目标地址。如果收集足够长的源-目标对历史，我们就能展开程序的控制流。

从 Haswell 开始，我们已经能知道分支是否被预测。从 Skylake 开始，LBR 条目中增加了额外的 `LBR_INFO`[^2] 组件，其中包含 `Cycle Count` 字段：

> Cycle Count — 自上次更新 LBR 栈以来经过的核心时钟周期数。

有了这个新字段，我们不仅能获取分支历史，还能获得两次 taken branch 之间以周期为单位的精确计时。太棒了！但请注意，它只从 Skylake 开始工作。另外你需要不太旧的 perf 版本（我的是 4.15.18）。

## 使用 Linux perf 获取周期计数

首先，要使用此功能，LBR 必须启用：

```bash
$ dmesg | grep -i lbr
[    0.228149] Performance Events: PEBS fmt3+, 32-deep LBR, Skylake events, full-width counters, Intel PMU driver.
```

为了演示这个技术的实用性，我使用了之前关于 [Top-Down Analysis methodology](https://easyperf.net/blog/2019/02/09/Top-Down-performance-analysis-methodology) 文章中的例子。代码有一个循环，包含随机加载操作，通常会在 L3 cache 中未命中并访问主内存：

```cpp
#include <random>

extern "C" { void foo(char* a, int n); }

const int _200MB = 1024*1024*200;

int main() {
  char* a = (char*)malloc(_200MB); // 200 MB buffer
  for (int i = 0; i < _200MB; i++) {
    a[i] = 0;
  }

  std::default_random_engine generator;
  std::uniform_int_distribution<int> distribution(1, _200MB);

  for (int i = 0; i < 10000000; i++) {
    int random_int = distribution(generator);
    foo(a, random_int);
  }

  free(a);
  return 0;
}
```

函数 `foo` 用汇编实现：

```asm
foo:
# 一些无关的工作：1KB 的 NOP 指令

# 访问 DRAM 的加载
mov     rax, QWORD [rdi + rsi]
# 引入依赖链
mov     rax, QWORD [rdi + rax]

xor rax, rax
ret
```

收集 LBR 数据：

```bash
$ ~/perf record -b -e cycles ./a.out
[ perf record: Captured and wrote 3.024 MB perf.data (3864 samples) ]
```

解码数据（需要 [xed](https://github.com/intelxed/xed) — Intel X86 Encoder Decoder）：

```bash
$ ~/perf script -F +brstackinsn  | ../xed -F insn: -A -64 > dump.txt
```

在 dump.txt 中查找包含 `ret` 指令的分支记录：

```asm
0000000000400e00    movq  (%rdi,%rsi,1), %rax
0000000000400e04    movq  (%rdi,%rax,1), %rax
0000000000400e08    xor %rax, %rax
0000000000400e0b    retq                            # PRED 266 cycles 0.49 IPC
```

**酷！** 但这只是一个片段。每个样本我们还捕获了整个 LBR 栈，可能包含多条我们感兴趣的分支记录：

```bash
$ grep "0000000000400e0b" dump.txt | grep "cycles" -c
20536
```

注意我们有 3864 个样本，但 20536 条 LBR 记录。平均每个样本有大约 5 条我们感兴趣的 LBR 记录。

## 应用：估算预取窗口

让我们看看能用这个计时信息做什么。让我们收集这个 `RET` 指令的所有计时。创建 CSV 文件并绘图：

![延迟分布图](articles/a58/images/a58-001.png)

*如何阅读此图*：此图显示我们获得特定延迟的次数。一方面我们不希望有高延迟，另一方面我们希望尽可能多的样本有低延迟。

![](articles/a58/images/a58-002.png)

为了估算预取窗口，我移除了两个加载并再次收集 LBR 样本。我发现 99% 的时间函数 `foo` 在 32 个周期内执行[^3]。这很容易证明，因为执行受 Retiring 限制。在 Skylake 上，我们每周期可以退休 4 条指令。在 1KB 的 8 字节 NOP 中，我们有 `2^10 / 8 = 2^7` 条指令。因此它在 `2^7 / 4 = 32` 个周期内执行。

**所以，这告诉我们预取窗口是 32 个周期。**

插入 prefetch hint（预取提示）并绘制延迟：

```cpp
for (int i = 0; i < 100000000; i++) {
    int random_int = distribution(generator);
    __builtin_prefetch(a + random_int, 0, 1);  // 新增
    foo(a, random_int);
}
```

![优化后的延迟分布图](articles/a58/images/a58-003.png)

可以看到，我们降低了约 300 周期处的峰值，并将两个峰值向左移动（朝更低延迟方向）。还要注意 32 周期延迟的橙色点，频率约为 3000 次。这意味着由于 cache miss 导致的浪费周期大大减少了。

**就这样。希望你觉得有用！祝你好运使用这个强大的功能！**

---

[^1]: 参见 https://software.intel.com/sites/default/files/managed/7c/f1/253669-sdm-vol-3b.pdf，第 "17.4.8 LBR Stack" 章

[^2]: 参见 https://software.intel.com/sites/default/files/managed/7c/f1/253669-sdm-vol-3b.pdf，第 "17.12.1 MSR\_LBR\_INFO\_x MSR" 章

[^3]: 函数 `foo` 是单基本块函数，所以基本块和整个函数的计时相同。
