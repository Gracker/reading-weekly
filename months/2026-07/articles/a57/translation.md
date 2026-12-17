# 以 2+GB/s 解析 Protobuf：我如何学会爱上 C 中的尾调用

*_[注：本文发表后该领域有若干发展。关于此技术的最新信息，见 [A Tail Calling Interpreter For Python (And Other Updates)](https://blog.reverberate.org/2025/02/10/tail-call-updates.html)。]_*

我刚在 Clang 编译器主分支[落地了一个激动人心的功能](https://reviews.llvm.org/D99517)。使用 `[[clang::musttail]]` 或 `__attribute__((musttail))` 语句属性，你现在可以在 C、C++ 和 Objective-C 中获得有保证的尾调用（tail calls）。

虽然尾调用通常与函数式编程风格相关，我对它们感兴趣纯粹出于性能原因。事实证明，在某些情况下我们可以用尾调用从编译器得到比其他方式更好的代码——至少以当前编译器技术而言——而无需下沉到汇编。

把这一技术应用到 protobuf 解析已产生惊人结果：[我们成功演示了超过 2GB/s 的 protobuf 解析](https://github.com/protocolbuffers/upb/pull/310)，超过先前技术前沿的两倍多。促成这一加速的有多种技术，因此“尾调用 == 2x 加速”是错误的信息。但尾调用是使该加速成为可能的关键部分。

在这篇博文中，我将描述为什么尾调用是如此强大的技术、我们如何将它们应用于 protobuf 解析，以及这一技术如何推广到解释器。我认为很有可能所有用 C 写的主要语言解释器（Python、Ruby、PHP、Lua 等）都可以通过采用这一技术获得显著性能收益。主要缺点是可移植性：目前 `musttail` 是非标准编译器扩展，虽然我希望它能流行，但要传播到你系统的 C 编译器很可能支持它还需要一段时间。话虽如此，在构建时如果你检测到 `musttail` 不可用，可以用可移植性换取一些效率。

# 尾调用基础

尾调用是处于尾位置（tail position）的任何函数调用，即函数返回前执行的最后动作。当*尾调用优化*发生时，编译器为尾调用发出 `jmp` 指令而不是 `call`。这跳过了通常允许被调用者 `g()` 返回到调用者 `f()` 的簿记，比如创建新栈帧或压入返回地址。相反，`f()` 直接跳到 `g()`，就像它是同一函数的一部分，而 `g()` 直接返回给调用 `f()` 的任何函数。这一优化是安全的，因为一旦尾调用开始，`f()` 的栈帧就不再需要，因为不再可能访问 `f()` 的任何局部变量。

虽然这看起来像普通的优化，它有两个非常重要的性质，解锁了我们能写的算法种类中的新可能。第一，在做 n 次连续尾调用时，它把栈内存从 O(n) 降到 O(1)，这很重要，因为栈内存有限，栈溢出会崩溃你的程序。这意味着除非执行这一优化，某些算法实际上写起来不安全。第二，`jmp` 消除了 `call` 的性能开销，使得函数调用可以和其他任何分支一样高效。这两个性质使我们能用尾调用作为 `for` 或 `while` 等正常迭代控制结构的高效替代。

这绝不是新想法，事实上至少可追溯到 1977 年，当时 Guy Steele 写了[一整篇论文](http://dspace.mit.edu/handle/1721.1/5753)，论证过程调用比 `GOTO` 带来更干净的设计，而尾调用优化可以使它们一样快。这是 1975 到 1980 年间写出的[“Lambda Papers”](https://en.wikipedia.org/wiki/History_of_the_Scheme_programming_language#The_Lambda_Papers) 之一，发展了 Lisp 和 Scheme 背后的许多思想。

尾调用优化对 Clang 甚至也不新：像 GCC 和许多其他编译器一样，Clang 已经能够优化尾调用。事实上，我们第一个例子中的 `musttail` 属性完全没有改变编译器输出：Clang 在 `-O2` 下本来就会优化该尾调用。

新的是*保证*。虽然编译器常常成功优化尾调用，但这是尽力而为，不是你可以依赖的东西。特别是，在非优化构建中优化很可能不会发生：

这里尾调用被编译成真正的 `call`，所以我们回到 O(n) 栈空间。这就是为什么我们需要 `musttail`：除非我们能从编译器得到保证——我们的尾调用将*始终*被优化，在所有构建模式中——用尾调用做迭代的算法写起来就不安全。让代码只在启用优化时才工作会是相当严重的限制。

# 解释器循环的麻烦

编译器是不可思议的技术作品，但它们并不完美。LuaJIT 的作者 Mike Pall 决定用汇编而不是 C 写 LuaJIT 2.x 的解释器，他引用这一决定作为解释[为什么 LuaJIT 的解释器如此之快](https://www.reddit.com/r/programming/comments/badl2/luajit_2_beta_3_is_out_support_both_x32_x64/c0lrus0/)的主要因素。他后来更详细地说明了[为什么 C 编译器在解释器主循环上挣扎](http://lua-users.org/lists/lua-l/2011-02/msg00742.html)。他最核心的两点是：

-   函数越大，其控制流越复杂且连通，编译器的寄存器分配器就越难把最重要的数据保留在寄存器中。
-   当快路径和慢路径在同一函数中交织时，慢路径的存在会损害快路径的代码质量。

这些观察与我们优化 protobuf 解析的经验高度吻合。好消息是尾调用可以帮助解决这两个问题。

把解释器循环与 protobuf 解析器比较可能看起来奇怪，但 protobuf 线格式的性质使它们比你预期的更相似。protobuf 线格式是一系列 tag/value 对，其中 tag 包含字段号和线类型。这个 tag 类似于解释器操作码：它告诉我们需要执行什么操作来解析该字段的数据。像解释器操作码一样，protobuf 字段号可以以任何顺序出现，所以我们必须随时准备分发到代码的任何部分。

写这种解析器的自然方式是 `while` 循环包围 `switch` 语句，事实上这基本上自 protobuf 存在以来就是 protobuf 解析的技术前沿。例如，[这里是当前 C++ 版 protobuf 中的一些解析代码](https://github.com/protocolbuffers/protobuf/blob/f763a2a86084371fd0da95f3eeb879c2ff26b06d/src/google/protobuf/descriptor.pb.cc#L2175-L2227)。如果我们以图形方式表示控制流，得到类似这样的东西：

![](articles/a57/images/a57-001.png)

但这不完整，因为几乎在每个阶段都有可能出错的事情。线类型可能错误，或者我们看到一些损坏数据，或者我们只是到达当前缓冲区末尾。所以完整控制流图更像这样。

![](articles/a57/images/a57-002.png)

我们希望尽可能留在快路径（蓝色）上，但当我们碰到困难情况时，必须执行一些回退代码来处理。这些回退路径通常比快路径更大更复杂，触及更多数据，甚至经常对其他函数做非内联调用来处理更复杂的情况。

理论上，这个控制流图加上 profile 应给编译器生成最优代码所需的全部信息。实践中，当函数如此大且连通时，我们常常发现自己在与编译器搏斗。它溢出我们希望保留在寄存器中的重要变量。它提升我们希望围绕回退函数调用做 shrink wrap 的栈帧操作。它合并我们为了分支预测想保持分离的相同代码路径。体验最终感觉像戴着连指手套弹钢琴。

# 用尾调用改进解释器循环

上述分析主要只是对 Mike 关于[解释器主循环观察](http://lua-users.org/lists/lua-l/2011-02/msg00742.html)的重述。但与 Mike 在 LuaJIT 2.x 中下沉到汇编不同，我们发现以尾调用为导向的设计可以给我们所需的控制，从 C 得到近乎最优的代码。我和同事 Gerben Stavenga 一起做这项工作，他提出了设计的大部分。我们的方法类似于 [wasm3 WebAssembly 解释器](https://github.com/wasm3/wasm3) 的设计，后者将此模式描述为[“meta machine”](https://github.com/wasm3/wasm3/blob/main/docs/Interpreter.md#m3-massey-meta-machine)。

我们 2+GB/s protobuf 解析器的代码已提交到 [upb](https://github.com/protocolbuffers/upb)（一个用 C 写的小型 protobuf 库），见 [pull/310](https://github.com/protocolbuffers/upb/pull/310)。虽然它完全可工作并通过所有 protobuf 一致性测试，但尚未在任何地方上线，设计也尚未在 C++ 版 protobuf 中实现。但既然 `musttail` 已在 Clang 中可用（且 [upb 已更新使用它](https://github.com/protocolbuffers/upb/pull/390)），将快速解析器完全产品化的最大障碍之一已被移除。

我们的设计抛弃了单个大解析函数，而是给每个操作自己的小函数。每个函数尾调用序列中的下一个操作。例如这里是解析单个定宽字段的函数。（此代码从 upb 中的实际代码简化；我们的设计有许多细节我在本文中省略，但希望在未来文章中涵盖）。

```
#include <stdint.h>
#include <stddef.h>
#include <string.h>

typedef void *upb_msg;
struct upb_decstate;
typedef struct upb_decstate upb_decstate;

// The standard set of arguments passed to each parsing function.
// Thanks to x86-64 calling conventions, these will be passed in registers.
#define UPB_PARSE_PARAMS                                          \
  upb_decstate *d, const char *ptr, upb_msg *msg, intptr_t table, \
      uint64_t hasbits, uint64_t data
#define UPB_PARSE_ARGS d, ptr, msg, table, hasbits, data

#define UNLIKELY(x) __builtin_expect(x, 0)
#define MUSTTAIL __attribute__((musttail))

const char *fallback(UPB_PARSE_PARAMS);
const char *dispatch(UPB_PARSE_PARAMS);

// Code to parse a 4-byte fixed field that uses a 1-byte tag (field 1-15).
const char *upb_pf32_1bt(UPB_PARSE_PARAMS) {
  // Decode "data", which contains information about this field.
  uint8_t hasbit_index = data >> 24;
  size_t ofs = data >> 48;

  if (UNLIKELY(data & 0xff)) {
    // Wire type mismatch (the dispatch function xor's the expected wire type
    // with the actual wire type, so data & 0xff == 0 indicates a match).
    MUSTTAIL return fallback(UPB_PARSE_ARGS);
  }

  ptr += 1;  // Advance past tag.

  // Store data to message.
  hasbits |= 1ull << hasbit_index;
  memcpy((char*)msg + ofs, ptr, 4);

  ptr += 4;  // Advance past data.

  // Call dispatch function, which will read the next tag and branch to the
  // correct field parser function.
  MUSTTAIL return dispatch(UPB_PARSE_ARGS);
}
```

对如此小而简单的函数，Clang 给我们的代码基本上无法击败。

```asm
upb_pf32_1bt:                           # @upb_pf32_1bt
        mov     rax, r9
        shr     rax, 24
        bts     r8, rax
        test    r9b, r9b
        jne     .LBB0_1
        mov     r10, r9
        shr     r10, 48
        mov     eax, dword ptr [rsi + 1]
        mov     dword ptr [rdx + r10], eax
        add     rsi, 5
        jmp     dispatch                        # TAILCALL
.LBB0_1:
        jmp     fallback                        # TAILCALL
```

注意没有 prologue 或 epilogue，没有寄存器溢出，实际上完全没有使用栈。唯一的出口是两次尾调用的 `jmp`，但不需要任何代码转发参数，因为参数已经坐在正确的寄存器中。我们几乎唯一能希望的改进是对尾调用得到条件跳转 `jne fallback`，而不是 `jne` 后跟 `jmp`。

如果你在看没有符号信息的这段代码反汇编，你没有理由知道这是一个完整函数。它同样可能是更大函数中的一个基本块。而本质上，这正是我们在做的。我们把概念上是大而复杂函数的解释器循环，一块一块地编程，通过尾调用把控制流从一块传到下一块。我们在每个块边界完全控制寄存器分配（好吧，至少对六个寄存器），并且通过为每个函数使用同一组参数，消除了从一次调用到下一次搬移任何值的需要。只要函数足够简单而不溢出那六个寄存器，我们就达到了在所有快路径中把最重要状态保留在寄存器中的目标。

我们可以独立优化每个指令序列，关键的是，编译器也会把每个序列当作独立的，因为它们在独立函数中（必要时我们可以用 `noinline` 阻止内联）。这解决了我们先前描述的问题：回退路径的代码会降低快路径的代码质量。如果把慢路径放在与快路径完全分离的函数中，我们可以保证快路径不受损。我们上面看到的漂亮汇编序列实际上被冻结了，不受我们对解析器其他部分所做任何更改的影响。

如果把这一模式应用到 [Mike 来自 LuaJIT 的例子](https://www.reddit.com/r/programming/comments/badl2/luajit_2_beta_3_is_out_support_both_x32_x64/c0lrus0/)，我们可以或多或少[用只有轻微代码质量缺陷匹配他的手写汇编](https://godbolt.org/z/fd9dv7GGd)：

```
#define PARAMS unsigned RA, void *table, unsigned inst, \
               int *op_p, double *consts, double *regs
#define ARGS RA, table, inst, op_p, consts, regs
typedef void (*op_func)(PARAMS);
void fallback(PARAMS);

#define UNLIKELY(x) __builtin_expect(x, 0)
#define MUSTTAIL __attribute__((musttail))

void ADDVN(PARAMS) {
    op_func *op_table = table;
    unsigned RC = inst & 0xff;
    unsigned RB = (inst >> 8) & 0xff;
    unsigned type;
    memcpy(&type, (char*)&regs[RB] + 4, 4);
    if (UNLIKELY(type > -13)) {
        return fallback(ARGS);
    }
    regs[RA] += consts[RC];
    inst = *op_p++;
    unsigned op = inst & 0xff;
    RA = (inst >> 8) & 0xff;
    inst >>= 16;
    MUSTTAIL return op_tableop;
}
```

得到的汇编是：

```asm
ADDVN:                                  # @ADDVN
        movzx   eax, dh
        cmp     dword ptr [r9 + 8*rax + 4], -12
        jae     .LBB0_1
        movzx   eax, dl
        movsd   xmm0, qword ptr [r8 + 8*rax]    # xmm0 = mem[0],zero
        mov     eax, edi
        addsd   xmm0, qword ptr [r9 + 8*rax]
        movsd   qword ptr [r9 + 8*rax], xmm0
        mov     edx, dword ptr [rcx]
        add     rcx, 4
        movzx   eax, dl
        movzx   edi, dh
        shr     edx, 16
        mov     rax, qword ptr [rsi + 8*rax]
        jmp     rax                             # TAILCALL
.LBB0_1:
        jmp     fallback
```

除了前面提到的 `jne fallback` 问题外，我在这里看到的唯一改进机会是：出于某种原因编译器不想生成 `jmp qword ptr [rsi + 8*rax]`。相反它更喜欢加载到 `rax` 然后跟着 `jmp rax`。这些是轻微的代码生成问题，希望可以在 Clang 中不用太多工作就修复。

# 限制

这一方法最大的注意事项之一是：如果存在任何非尾调用，这些美丽的汇编序列会灾难性地悲观化。任何非尾调用都强制创建栈帧，大量数据溢出到栈上。

```
#define PARAMS unsigned RA, void *table, unsigned inst, \
               int *op_p, double *consts, double *regs
#define ARGS RA, table, inst, op_p, consts, regs
typedef void (*op_func)(PARAMS);
void fallback(PARAMS);

#define UNLIKELY(x) __builtin_expect(x, 0)
#define MUSTTAIL __attribute__((musttail))

void ADDVN(PARAMS) {
    op_func *op_table = table;
    unsigned RC = inst & 0xff;
    unsigned RB = (inst >> 8) & 0xff;
    unsigned type;
    memcpy(&type, (char*)&regs[RB] + 4, 4);
    if (UNLIKELY(type > -13)) {
        // When we leave off "return", things get real bad.
        fallback(ARGS);
    }
    regs[RA] += consts[RC];
    inst = *op_p++;
    unsigned op = inst & 0xff;
    RA = (inst >> 8) & 0xff;
    inst >>= 16;
    MUSTTAIL return op_tableop;
}
```

这导致非常不幸的：

```asm
ADDVN:                                  # @ADDVN
        push    rbp
        push    r15
        push    r14
        push    r13
        push    r12
        push    rbx
        push    rax
        mov     r15, r9
        mov     r14, r8
        mov     rbx, rcx
        mov     r12, rsi
        mov     ebp, edi
        movzx   eax, dh
        cmp     dword ptr [r9 + 8*rax + 4], -12
        jae     .LBB0_1
.LBB0_2:
        movzx   eax, dl
        movsd   xmm0, qword ptr [r14 + 8*rax]   # xmm0 = mem[0],zero
        mov     eax, ebp
        addsd   xmm0, qword ptr [r15 + 8*rax]
        movsd   qword ptr [r15 + 8*rax], xmm0
        mov     edx, dword ptr [rbx]
        add     rbx, 4
        movzx   eax, dl
        movzx   edi, dh
        shr     edx, 16
        mov     rax, qword ptr [r12 + 8*rax]
        mov     rsi, r12
        mov     rcx, rbx
        mov     r8, r14
        mov     r9, r15
        add     rsp, 8
        pop     rbx
        pop     r12
        pop     r13
        pop     r14
        pop     r15
        pop     rbp
        jmp     rax                             # TAILCALL
.LBB0_1:
        mov     edi, ebp
        mov     rsi, r12
        mov     r13d, edx
        mov     rcx, rbx
        mov     r8, r14
        mov     r9, r15
        call    fallback
        mov     edx, r13d
        jmp     .LBB0_2
```

为避免这一点，我们试图遵循只通过内联或尾调用调用其他函数的纪律。如果一个操作有多个可能发生非常规情况且不是错误的点，这可能变得烦人。例如，当我们解析 protobuf 时，快速且常见的情况是 varint 只有一个字节长，但更长的 varint 不是错误。如果回退代码太复杂，内联处理非常规情况可能损害快路径质量。但尾调用到回退函数无法在非常规情况处理后轻松恢复操作，所以回退函数必须能够向前推进并完成操作。这导致代码重复和复杂度。

**[2025-01-27 更新]**：自本文写成以来，通过使用不同调用约定，有了更多解决此问题的方案：

-   [`__attribute__((preserve_most))`](https://clang.llvm.org/docs/AttributeReference.html#preserve-most) 是我们可以用在执行非尾调用的回退函数上的调用约定。`preserve_most` 属性使被调用者负责保留几乎所有寄存器，从而把寄存器溢出成本移到我们希望它在的回退函数上。先前有一个 Clang bug 导致使用此属性时崩溃，但已在 [2023 年修复](https://reviews.llvm.org/D141020)。
-   [`__attribute__((preserve_none))`](https://clang.llvm.org/docs/AttributeReference.html#preserve-none) 是我们可以用在尾调用函数上的调用约定，使它们免于保留任何寄存器的负担。它还用更多寄存器传参，并首先使用传统的 callee-save 寄存器，这在调用使用常规调用约定的回退函数时导致更少的寄存器搬移。

在这两者之间，我认为 `preserve_none` 是更好的选项。它侵入性更小，因为只需加到解释器函数本身，而不是它们可能调用的每个函数（祝你在像 `strlen()` 这样的标准库函数上改调用约定好运）。所以总体而言，我推荐它而不是 `preserve_most`。

另一个主要限制是 `musttail` 不可移植。我非常希望该属性会流行，传播到 GCC、Visual C++ 和其他流行编译器，甚至有朝一日被标准化。但那一天还很远，那么在此期间做什么？

当 `musttail` 不可用时，我们需要为每个概念上的循环迭代至少执行一次真正的 `return`，不带尾调用。我们尚未在 upb 中实现这一回退，但我预期它会涉及一个宏，根据 musttail 的可用性，要么尾调用到 dispatch，要么只是返回。
