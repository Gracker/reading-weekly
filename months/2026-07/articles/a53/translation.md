# 代码对齐问题（Code Alignment Issues）

## 引言

给这样一个简单的函数做基准测试有多难？

```cpp
// func.cpp
void benchmark_func(int* a)
{
    for (int i = 0; i < 32; ++i)
        a[i] += 1;
}
```

你只需要把它放进微基准测试中，调用足够多次以获得稳定的结果，然后报告出来就行了，对吧？嗯，是的，我们还可以检查汇编代码以确保没有东西被优化掉。我们也可以收集 profile 数据，确认循环是基准测试中唯一的 hot spot。看起来合理。我们知道我们在测量什么。

假设在你的文件中还有一个函数，你也在对它做基准测试，但与 `benchmark_func` 是分开的，像这样：

```cpp
// func.cpp
void foo(int* a)
{
    for (int i = 0; i < 32; ++i)
        a[i] += 1;
}

void benchmark_func(int* a)
{
    for (int i = 0; i < 32; ++i)
        a[i] += 1;
}
```

有一天你的经理带着从客户那里收到的数据来找你，很不满意。数据当然比你测量的要低 :)。客户只关心 `benchmark_func`，所以他只是把这个函数放进了微基准测试中（文章开头最初版本的那个）。

## 数据

我用最近的 clang（来自 2018.01.13）编译这段代码，使用以下选项：

```
-O2 -march=skylake -fno-unroll-loops 
```

我在 Intel Core i7-6700 Skylake 处理器上运行。

完整代码以及构建脚本在[这里](https://github.com/dendibakh/dendibakh.github.io/tree/master/_posts/code/CodeAlignment)可以找到。注意，你需要 [google benchmark library](https://github.com/google/benchmark) 来编译代码。

以两个函数的情况作为 baseline，只包含 `benchmark_func` 的情况称为 "no_foo"。结果如下：

```
$ ./baseline.sh 
---------------------------------------------------------
Benchmark          CPU   Iterations  Throughput   Clockticks/iter
---------------------------------------------------------
func_bench_median  4 ns  191481954   32.5626GB/s  74.73
$ ./no_foo.sh                     
---------------------------------------------------------
Benchmark          CPU   Iterations  Throughput   Clockticks/iter
---------------------------------------------------------
func_bench_median  4 ns  173214907   29.5699GB/s  84.54
```

我通过将 `benchmark_func` 的总 clockticks 数除以迭代次数来计算 `Clockticks/iter` 指标。

突然间，仅仅因为在 `benchmark_func` 之前删除了 `foo`，性能就下降了约 10%。

## 让我们尝试理解为什么会发生这种情况

先说结论，对于我将展示的所有例子，`benchmark_func` 的生成汇编代码是相同的，唯一的区别是它在二进制文件中的位置和内部循环的对齐。

为了理解这种波动，我们来看 baseline 的反汇编代码：

```asm
$ objdump -d a.out -M intel | grep "<_Z14benchmark_funcPi>:" -A15
00000000004046c0 <_Z14benchmark_funcPi>:
  4046c0:       48 c7 c0 80 ff ff ff    mov    rax,0xffffffffffffff80
  4046c7:       c5 fd 76 c0             vpcmpeqd ymm0,ymm0,ymm0
  4046cb:       0f 1f 44 00 00          nop    DWORD PTR [rax+rax*1+0x0]
  4046d0:       c5 fe 6f 8c 07 80 00    vmovdqu ymm1,YMMWORD PTR [rdi+rax*1+0x80]
  4046d7:       00 00 
  4046d9:       c5 f5 fa c8             vpsubd ymm1,ymm1,ymm0
  4046dd:       c5 fe 7f 8c 07 80 00    vmovdqu YMMWORD PTR [rdi+rax*1+0x80],ymm1
  4046e4:       00 00 
  4046e6:       48 83 c0 20             add    rax,0x20
  4046ea:       75 e4                   jne    4046d0 <_Z14benchmark_funcPi+0x10>
  4046ec:       c5 f8 77                vzeroupper 
  4046ef:       c3                      ret 
```

我们可以看到代码在 i-cache line 边界对齐（`0x406c0 mod 0x40 == 0x0`），这很好。但是我们还需要了解关于 Intel 架构（IA）前端的一些信息。

对于 Skylake 系列，有 MITE（Micro-instruction Translation Engine，微指令翻译引擎），它每个周期获取 16 字节的指令。需要注意的是，这 16 字节始终代表 16B 对齐的窗口，意味着你不能从不同的 16B 对齐窗口中获取指令。获取之后，解码器将这些指令解码为更小的操作序列（uops，micro-operations，微操作）。然后它将它们送入流水线的其余部分。

此外还有另一个硬件单元叫 DSB（Decoded Stream Buffer，解码流缓冲区），本质上是 uops cache（微操作缓存）。如果我们想执行之前已经执行过的东西，首先会查看 DSB。如果命中，我们就不需要从内存中获取，而是直接将已解码的 uops 送入后端。但是 uops 如何进入 DSB 有一些约束，我们稍后会讨论。

在上面的汇编代码中，你可以看到代码被向量化了，循环只有 4 次迭代，这对这个例子很好，因为否则 LSD（Loop Stream Detector，循环流检测器）会发现循环并停止从内存中获取指令。

关于 IA 前端的更多信息可以在 "Intel 64 and IA-32 Architectures Optimization Reference Manual" 中找到。我还想分享我在 Intel 的同事 Zia Ansari 在 2016 年 LLVM 开发者大会上做的[演示](https://www.youtube.com/watch?v=IX16gcX4vDQ&t=1228s)。强烈建议读者现在暂停，去看看至少这个演讲。

## 代码对齐很重要

我想你已经理解我要说什么了。让我展示一下在这两种情况下 `benchmark_func` 是如何放置在代码中的。

baseline：

![baseline 布局](articles/a53/images/a53-001.png)

所有热代码分散在多个 32B 对齐窗口中。

no\_foo：

![no_foo 布局](articles/a53/images/a53-002.png)

所有热代码直接放入一个 32B 对齐窗口中。

表中的粗框代表 32B 对齐窗口，我用黄色高亮了热指令（循环体）。

第一个观察是第二种布局比 baseline 更好，因为所有热代码直接放入一个 32B 对齐窗口中。确实，第二种情况的 DSB miss（DSB_MISS_PS）只有 baseline 的一半（1800M vs 888M），且 DSB-MITE 切换惩罚（DSB2MITE_SWITCHES,PENALTY_CYCLES）恰好为 0（888M vs 0）。但为什么性能反而差了 10%？这可能是我不知道的某个其他架构细节。

我做了几次尝试，通过预测解码后的指令如何在 DSB 中布局来证明某些假设，但我不确定我是否完全正确。我的分析可以在 [DSB layout.pdf](https://github.com/dendibakh/dendibakh.github.io/tree/master/_posts/code/CodeAlignment/DSB_layout.pdf) 中找到。

Profile 和性能计数器没有显示任何异常。但第二种情况比 baseline 更受前端限制（IDQ_UOPS_NOT_DELIVERED,CYCLES_0_UOPS_DELIV 4100M vs 5200M）。

## 让事情更有趣一些

我用显式指定的对齐做了 2 个额外实验：`-mllvm -align-all-functions=5` 和 `-mllvm -align-all-blocks=5`：

```
$ ./aligned_functions.sh 
---------------------------------------------------------
Benchmark          CPU   Iterations   Throughput   Clockticks/iter
---------------------------------------------------------
func_bench_median  3 ns  218294614    36.8538GB/s  63.37
$ ./aligned_blocks.sh            
---------------------------------------------------------
Benchmark          CPU   Iterations  Throughput   Clockticks/iter
---------------------------------------------------------
func_bench_median  3 ns  262104631    44.3106GB/s  46.25
```

通过将 `benchmark_func` 在 32 字节边界对齐，我获得了 +13% 的提升；通过将 `benchmark_func` 内的所有基本块（包括函数开头）在 32 字节边界对齐，我获得了 +36% 的提升。有趣吧？

函数对齐后函数开头的情况与 baseline 没有太大区别：

![函数对齐布局](articles/a53/images/a53-003.png)

与 baseline 情况一样存在 DSB 问题。计数器显示 DSB 利用率更差：DSB_MISS_PS 2600M vs 1800M。但是，前端限制更小：IDQ_UOPS_NOT_DELIVERED,CYCLES_0_UOPS_DELIV 330M vs 4100M。最终真正重要的是我们向量化后端提供解码 uops 的能力如何。

基本块对齐的情况：

![基本块对齐布局](articles/a53/images/a53-004.png)

有良好的 DSB 利用率，并且 uops 未传递给后端的周期数非常低。

## 收集的性能计数器

所有代码以及构建脚本位于[这里](https://github.com/dendibakh/dendibakh.github.io/tree/master/_posts/code/CodeAlignment)。![](articles/a53/images/a53-005.png)

性能计数器说明：

- **FRONTEND_RETIRED.DSB_MISS_PS** — 统计经历了 DSB（Decoded Stream Buffer，解码流缓冲区）未命中的已退役指令。
- **DSB2MITE_SWITCHES.PENALTY_CYCLES** — 统计 DSB 到 MITE 切换的真实惩罚周期。DSB 命中后跟 DSB 未命中最多可能导致 6 个周期没有 uops 传递给 IDQ。大多数情况下，DSB 到传统流水线的切换代价为 0-2 个周期。
- **IDQ.ALL_DSB_CYCLES_4_UOPS** — 统计从 DSB 路径向 Instruction Decode Queue（IDQ，指令解码队列）传递 4 个 uops 的周期数。
- **IDQ.ALL_DSB_CYCLES_ANY_UOPS** — 统计从 DSB 路径向 IDQ 传递任意 uops 的周期数。
- **IDQ_UOPS_NOT_DELIVERED.CORE** — 统计每个线程未传递给 Resource Allocation Table（RAT，资源分配表）的 uops 数。
- **IDQ_UOPS_NOT_DELIVERED.CYCLES_0_UOPS_DELIV.CORE** — 统计每个线程上没有 uops 传递给 RAT 的周期数。

## 注意事项

对于这个特定情况，当增加迭代次数时，比如到 1024，对齐问题就会消失。这时 LSD（Loop Stream Detector，循环流检测器）开始起作用了。它识别到我们在循环中执行相同的指令序列。于是它关闭前端（不再获取指令），直接从 LSD 执行。因此代码如何对齐就不再重要了。

另一个有趣的情况是，使用 gold linker（`-fuse-ld=gold`）时，我收到了 -10% 的性能下降。不是这个 linker 不好，原因再次是代码对齐。

## 为什么不总是对齐？

对齐代码意味着编译器会在你想要对齐的代码前插入 NOP（No Operation，空操作）指令。这增加了二进制文件的大小，如果你在热路径中插入大量 NOP，可能会影响性能。毕竟执行 NOP 不是完全免费的——你需要获取和解码它们。

## 结论

如你所见，即使代码量这么小，事情也可能变得极其复杂。我不是说我们都应该成为所编写硬件的专家，但至少要了解这些问题。不要把第一次测量的值当作最终结果。收集 profile 数据，检查你是否受到了架构性能问题的影响。

---

**更新 2018.01.23：**
- 修正了 MITE 描述（感谢 Travis）。
- 添加了每次迭代的 clockticks 指标。
- 添加了我对 DSB 布局的预测。

**更新 2018.01.27：**
- @fernzeit 在 [Reddit](https://www.reddit.com/r/cpp/comments/7s5rnn/code_alignment_issues/) 上分享了一篇精彩论文 "[Producing Wrong Data Without Doing Anything Obviously Wrong!](http://cis.upenn.edu/%7Ecis501/papers/producing-wrong-data.pdf)"。它展示了链接顺序如何影响性能，甚至 `-O2` 如何可能比 `-O3` 更好。真是个宝贝！
