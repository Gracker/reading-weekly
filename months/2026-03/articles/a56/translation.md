# 一直自旋？求你别这样！

> 本书编者借助 AI 翻译。代码内的英文注释和演示步骤另附中译。

![illustration](images/a56-001.webp)

![illustration](images/a56-002.webp)

## 引言

不到一年，我已经在第三个项目里遇到自旋循环引发的问题。跟自旋的线程打了这么多年交道，说实在的，我给别人挖过坑，自己也掉进去过。

同样的毛病一再出现，我看烦了。通常这就足够让我写篇博客，希望有人读完，能少犯点前人犯过的错。

关于自旋锁的种种问题，已经有不少人写过了[^1][^2][^3][^4][^5][^6]。这类文章大概永远不嫌多。有人讲速度，有人讲公平性，还有几篇谈到优先级反转、NUMA，偶尔也有人指出代码本身就错了。

如果这串文章还没让你相信，自旋锁一用起来就可能失控，最好改用操作系统提供的原语，那就接着读。我会讲讲自己实现自旋锁时**不该**做什么。注意，我说的是**不该**。再说一遍，今天你*很可能*根本就不该用自旋锁。

真要用的话……请务必、务必、**务必**清楚自己在做什么。（*先透露一下，它总会挑你最意想不到的时候回来咬你一口。*）

本文讨论一般意义上的自旋循环。至于种类繁多的加锁算法[^5]，那是另一个话题。

## 一把坏掉的自旋锁

从最基本的场景说起。你想自己写一把自旋锁。

> 🤪 “简单啊！一个布尔值，再加上 `lock` 和 `unlock` 两个函数就行。”

嗯……

*为了演示，这里用 int 代替 bool。你可能想拿它做点更复杂的事，比如存储线程 ID 之类的元数据。还有不少代码严格说来没有实现自旋锁，它们会修改指针等别的内容。*

```
class BrokenSpinLock
{
    // Using int32_t instead of bool on purpose, don't mind it.
    int32_t isLocked = 0;
public:
    void lock()
    {
        while (isLocked != 0) // (1)
        {
            // Loop again until not locked anymore
        }
                            // (2)
        isLocked = 1;       // (3)
    }                       // (4)

    void unlock()
    {
        isLocked = 0;
    }
};
```

写过多线程程序的人一眼就能看出问题。多个线程尝试用这把锁时，读到的 `isLocked` 值可能无效，所以代码缺乏线程安全性（*理论上，前提是这颗 CPU 可能在一个机器字的读写中发生撕裂*）。更糟的是，即使不发生撕裂，竞争条件也可能突然冒出来。

假设两个线程恰好同时调用 `lock`。

```
(1) ThreadA: Sees `isLocked == 0` | ThreadB: Sees `isLocked == 0` 
(2) ThreadA: Leaves the loop      | ThreadB: Leaves the loop       
(3) ThreadA: Writes 1 to isLocked | ThreadB: Writes 1 to isLocked 
```

现在两个线程都以为自己成功拿到了锁！

有些人或许听说过一种颇有吸引力的东西，叫作原子（`atomic`）变量或原子操作。

极度简化地说，原子操作保证其他线程看不到操作进行到一半的中间状态，因而不会发生竞争条件（*仅就那些具体操作和内存而言*）。

> 💡 `atomic` 源自希腊语 `atomos`，意思是“不可分割之物”。原子操作用起来却可能跟核能一样危险，也一样难掌握。

把 `isLocked` 换成原子版本 `std::atomic<int>`。数据本身的竞争消失了，可把 `isLocked` 设为 `1` 的线程是否就是现在的持锁者，我们依旧无从得知。好在现在可以原子地做一次[交换](https://en.cppreference.com/w/cpp/atomic/atomic/exchange.html)，问题就解决了！

我们把写入新值和取出旧值放在同一个原子操作里，省去先检查锁状态、再写入这两个分开的步骤。旧值为 `0`，就说明这次确实是我们上了锁。否则读到的是 `1`。要么在我们尝试前锁就有人拿着，要么别的线程抢先完成了交换。

```
void lock()
{
    while (isLocked.exchange(1) != 0) {}
}
```

再演一遍。即使两个线程同时执行交换，原子性也保证其中一个先完成，比如线程 **B**。

```
ThreadA: `isLocked.exchange(1)` | ThreadB: `isLocked.exchange(1)` 
ThreadA: Writes 1, sees 1       | ThreadB: Writes 1, sees 0       
ThreadA: Writes 1, sees 1       | ThreadB: Now owns the lock!
ThreadA: ...                    | ThreadB: ... 
ThreadA: ...                    | ThreadB: `unlock()`, writes 0 
ThreadA: Writes 1, sees 0       | ThreadB: ... 
ThreadA: Now owns the lock!     | ThreadB: ... 
```

好，这把自旋锁能用了。不过，离大功告成还远着呢。

> 💡 用 CPU 的术语讲，读写内存分别叫作加载（load）和存储（store）。

## 把 CPU 烧得滚烫的自旋锁

你大概看出来了，这把锁会一直空转……循环体里什么也没有。

> 🤪 “好啊，这样就能更快地去抢锁了。”

嗯，前提是你想把 CPU 烧热。CPU 不知道你只是在等待，没做什么有用的工作，所以可能一直维持高频。现代 CPU 能调整核心频率来省电，顺带让核心有效降温。这么空转显然不合意，尤其是在移动设备和嵌入式设备上。

还没说服你，还是说你不在乎地球？（真不像话！）至少想想用户的电费吧。还是没用？如果我说，空转甚至可能比在循环里做点事更慢呢？

想象一下，许多线程同时争抢这把锁。赢家只能有一个。更糟的是，这种写法每次都要写内存，CPU 各个核心之间还得同步这些写入！

英特尔《优化参考手册》[^3] **11.4.2** 节这样写道。

> 在采用超标量推测执行引擎的现代微处理器上，这种循环会让自旋线程同时发出多个读请求。它们通常乱序执行，每个读请求都会获配缓冲资源。当工作线程写入一个正在加载的位置时，处理器一旦检测到写入，就必须保证不违反内存顺序。要维持尚未完成的内存操作的次序，处理器必然要付出高昂代价，所有线程都会受到影响。

新一代 CPU 核心众多，有时还采用 NUMA 内存架构，问题只会越来越严重。

> 英特尔 Core Solo 和 Core Duo 处理器也会付出这个代价。不过，跟英特尔 Xeon 相比，这点代价很小。在 Xeon 上，退出循环的性能损失要严重约 25 倍。

如果你还需要证据……打开 SMT（超线程）后，情况更糟。

> 在支持英特尔超线程技术的处理器上，自旋等待循环可能占去相当大的一部分执行带宽。一个逻辑处理器执行这样的循环，可能会严重影响另一个逻辑处理器的性能。

希望现在已经引起了你的注意。下面说说如何~~解决~~缓解问题。

要想少“打扰”邻居，最好~~避免使用自旋循环~~告诉 CPU 你正在自旋，等待内存变化的通知！在 x86 CPU 上可以用 [PAUSE](https://www.felixcloutier.com/x86/pause) 指令。它就是为这种场景设计的！

> 在自旋等待循环中插入一条 `PAUSE` 指令，可以避免退出循环的性能损失。别看名字叫“暂停”，它能提高性能。它在循环中引入少许延迟，让内存读请求以合适的速率发出，这样就能立即检测到对同步变量的任何写入，避免因违反内存顺序而产生长时间延迟。

可以通过编译器内建函数在代码中使用这条指令。

```
void cpu_pause()
{
#if defined(__i386__) || defined(__x86_64__) || defined(_M_IX86) || defined(_M_X64)
    _mm_pause();
#elif defined(__arm__) || defined(__aarch64__) || defined(_M_ARM) || defined(_M_ARM64) || defined(_M_ARM64EC)
    __yield();
#else
    #error "unknown instruction set"
#endif
}

void lock()
{
    while (isLocked.exchange(1) != 0)
    {
        cpu_pause();
    }
}
```

## 等得不够久的自旋锁

前面提到过，新一代 CPU 有更多核心、多个核心复合体，或者采用 NUMA 架构，跨核心同步数据的代价随之上升。多个核心争着做原子存储，我们得想办法减少这种冲突。传统做法是*退避*，每尝试加锁一次，就增加执行 `PAUSE` 的次数。

最常见的做法是指数退避，英特尔优化手册 2.7.4 节也推荐这种做法。

```
void lock()
{
    const int maxPauses = 64; // MAX_BACKOFF
    int nbPauses = 1;
    while (isLocked.exchange(1) != 0)
    {
        for (int i = 0; i<nbPauses; i++)
            cpu_pause();
        // Multiply the number of pauses by 2 until we reach the max backoff count.
        nbPauses = nbPauses < maxPauses ? nbPauses * 2 : nbPauses;
    }
}
```

英特尔提到过这一点。

> 每次把 `PAUSE` 指令的条数翻倍，直到达到某个需要调校的上限 `MAX_BACKOFF`。

我们再用 `rdtsc` 掺入一点随机性，把让步的部分重构成一个方便替换的结构。

```
struct Yielder
{
    static const int maxPauses = 64; // MAX_BACKOFF
    int nbPauses = 1;
    void do_yield()
    {
        // jitter is in the range of [0;nbPauses-1].
        // We can use bitwise AND since nbPauses is a power of 2.
        const int jitter = static_cast<int>(__rdtsc() & (nbPauses - 1));
        // So subtracting we get a value between [1;nbPauses]
        const int nbPausesThisLoop = nbPauses - jitter;
        for (int i = 0; i < nbPausesThisLoop; i++) 
            cpu_pause();
        // Multiply the number of pauses by 2 until we reach the max backoff count.
        nbPauses = nbPauses < maxPauses ? nbPauses * 2 : nbPauses;
    }
}

void lock()
{
    Yielder yielder;
    while (isLocked.exchange(1) != 0)
    {
        yielder.do_yield();
    }
}
```

## 等得过久的自旋锁

还记得上面提到 `MAX_BACKOFF` 需要调校吗？你最好针对实际要用的那款 CPU 来调。

下表列出实测的 `PAUSE` 耗时[^7]，单位为周期。

| Sandy Bridge | Ivy Bridge | Haswell | Broadwell | Skylake | Kaby Lake | Coffee Lake | Cannon Lake | Cascade Lake | Ice Lake | Rocket Lake | Alder Lake-P | Tremont | Alder Lake-E | AMD Zen+ | AMD Zen2 | AMD Zen3 | AMD Zen4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11.00 | 10.00 | 9.00 | 9.00 | 140.00 | 140.00 | 152.50 | 157.00 | 40.00 | 138.20 | 138.20 | 160.17 | 176.00 | 61.80 | 3.00 | 65.00 | 65.00 | 65.00 |

问题就在这里。架构不同，每条 `PAUSE` 占用的周期数可能相差十倍以上。

早期 CPU 的 `PAUSE` 往往很短，英特尔约 **10** 个周期，AMD 约 **3** 个。换到*新*架构，英特尔要 **100–160** 个周期，AMD 约 **60** 个周期。以后差异也许还会扩大！

最新的英特尔《优化参考手册》[^3] 2.7.4 节也写进了这一点。

> 在前几代微架构中，`PAUSE` 指令的延迟约为 10 个周期。在 Skylake 客户端微架构中，延迟已经拉长到多达 140 个周期。

怎么办？还是听英特尔的，按 CPU 周期限制 `PAUSE` 循环的时长，别光数循环次数。

```
static inline bool before(uint64_t a, uint64_t b)
{
    return ((int64_t)b - (int64_t)a) > 0;
}
void pollDelay(uint32_t clocks)
{
    uint64_t endTime = _rdtsc()+ clocks;
    for (; before(_rdtsc(), endTime); )
        cpu_pause();
}
```

> 由于 `PAUSE` 延迟大幅增加，对其延迟敏感的工作负载会损失一些性能。

> ［……］

> 请注意，Skylake 客户端微架构的 `RDTSC` 指令按机器保证的 P1 频率计数，与处理器当前时钟无关（见 INVARIANT TSC 属性）。因此，启用英特尔® 睿频加速时，延迟保持不变，这段时间里本来可以执行的指令数却会改变。

来实现一下。

```
struct Yielder
{
    static const int maxPauses = 64; // MAX_BACKOFF
    int nbPauses = 1;
    
    const int maxCycles = /*Some value*/;
    
    void do_yield()
    {
        uint64_t beginTSC = __rdtsc();
        uint64_t endTSC = beginTSC + maxCycles; // Max duration of the yield
        // jitter is in the range of [0;nbPauses-1].
        // We can use bitwise AND since nbPauses is a power of 2.
        const int jitter = static_cast<int>(beginTSC & (nbPauses - 1));
        // So subtracting we get a value between [1;nbPauses]
        const int nbPausesThisLoop = nbPauses - jitter;
        for (int i = 0; i < nbPausesThisLoop && before(__rdtsc(), endTSC); i++) 
            cpu_pause();
        // Multiply the number of pauses by 2 until we reach the max backoff count.
        nbPauses = nbPauses < maxPauses ? nbPauses * 2 : nbPauses;
    }
}

void lock()
{
    Yielder yield;
    while (isLocked.exchange(1) != 0)
    {
        yield.do_yield();
    }
}
```

这种办法有两个主要好处。

- 用 `TSC` 周期定义 `PAUSE` 循环的最长时长。在多数现代 CPU 上，这与核心实际频率以及 `PAUSE` 本身的时长无关。
- 如果操作系统恰好在循环中途抢占线程，重新调度它时只要已经超时，线程就会停止让步。否则，线程醒来后可能多执行一些本可省掉的 `PAUSE`。

你会发现，指数退避依然用简单的计数器来实现。这样就不必计算单条 `PAUSE` 的耗时（*要算这个，就得去掉随机抖动*）。

不过 `maxCycles` 还得选个值。这也完全靠经验，需要调校。可以先假定上下文切换耗时约 3 微秒。具体系统和切换过程不同，时间有长有短，数量级应该差不多。

于是，时钟为 3.2 GHz 时，每微秒大概对应 3200 个 TSC 周期。TSC 还有一个常见频率是 2.5 GHz。估得显然不准，但拿来做 PC 上的默认值还不错。即使往坏了想，跟真值很可能也就相差两倍，总好过 `PAUSE` 耗时差十倍！

我说的只是默认值。最好还是从操作系统取得真值，或自己测量。可惜 Linux 和 Windows 没有正式公开 TSC 校准值，所以最好对照系统高分辨率时钟测量 TSC。尽量异步做这件事（拜托，别在应用启动时占住主线程）。

```
// Please, do this asynchronously and not during your main thread init
// Otherwise you will make your application boot longer for nothing!
// Note there are more accurate ways to do this, but we do not need a very high precision nor accuracy.
// You may also split this function in two and do some meaningful amount of work instead of sleeping.
uint64_t MeasureCyclesPerUs()
{
    const auto clockBefore = std::chrono::high_resolution_clock::now();
    const uint64_t cyclesBefore = __rdtsc();
    std::this_thread::sleep_for(std::chrono::microseconds{10});
    const auto clockAfter = std::chrono::high_resolution_clock::now();
    const uint64_t cyclesAfter = __rdtsc();
    const auto clockDelta = clockAfter - clockBefore;
    const uint64_t cyclesDelta = cyclesAfter - cyclesBefore;
    const uint64_t cyclesPerUs = (1000 * cyclesDelta) / std::chrono::nanoseconds(clockDelta).count();
    return cyclesPerUs;
}
```

> 💡 Windows 其实在内核共享数据偏移 `0x2D6` 的位置，以 [`CyclesPerYield`](https://ntdoc.m417z.com/kuser_shared_data) 的形式“公开”了这个值。同步原语内部用它来确定发出多少条 `PAUSE` 指令。除非代码会校验和处理这个值，否则我不建议依赖这些内部细节。

## 用了太多屏障的自旋锁

我们刚才只是略提了原子操作。其实所有原子操作都接受一个可选参数，叫作[内存序](https://en.cppreference.com/w/cpp/atomic/memory_order.html)。整场演讲都可以只讲这一个话题，它也不好懂，这里就不展开了。

有一点你得知道，省略这个参数就等于使用 `std::memory_order_seq_cst`（顺序一致），它施加的限制最多。在一些平台上，它甚至可能借助内存屏障刷新缓存！前面的例子可以改用获取和释放语义来写。

```
void lock()
{
    Yielder yield;
    while (isLocked.exchange(1, std::memory_order_acquire) != 0)
    {
        yield.do_yield();
    }
}

void unlock()
{
    isLocked.store(0, std::memory_order_release);
}
```

在我的 x64 机器上使用指数退避，结果如下。

| 锁类型 | 无竞争（次/秒） | 有竞争（次/秒） |
|---|---|---|
| ExpBackoff+SeqCst | 313M | 55.3M |
| ExpBackoff+AcqRel | 612M | 58.7M |
| ExpBackoff+Acquire | 652M | 65.3M |

可以在 [Compiler Explorer 示例](https://godbolt.org/z/GjEEWPsj8) 里查看生成的各种汇编代码。

<a id="load-ports"></a>

## 挤满加载端口的自旋锁

自旋锁应该足够快，否则用普通系统锁就行了。我们用随机抖动和指数退避减轻了核心之间的同步负担，但在有竞争时，还可以进一步减少维护缓存一致性[^8]的通信量。许多人以前都讲过这个问题[^9][^10][^11]，再提醒一次也无妨。

别在循环里反复做*测试并置位*（Test-And-Set，作者也称它为 Compare-And-Swap）。优先考虑把单独的*测试*与*测试并置位*结合起来！前面用的*加载并测试*（Load-And-Test，也就是 Exchange）操作也适用。

所以，别这么写。

```
void lock()
{
    Yielder yield;
    while (isLocked.exchange(1, std::memory_order_acquire) != 0)
    {
        yield.do_yield();
    }
}
```

可以这样写。

```
void lock()
{
    Yielder yield;
    // Actually start by an exchange, we assume the lock is not already taken
    // This is because the main use case of a spinlock is when there's no contention!
    while (isLocked.exchange(1, std::memory_order_acquire) != 0)
    {
        // To avoid locking the cache line with a write access, always only read before attempting the writes
        do {
            yield.do_yield(); // Yield while we fail to obtain the lock.
        } while (isLocked.load(std::memory_order_relaxed) != 0);
    }
}
```

## 没处理优先级反转的自旋锁

优先级反转是使用自旋锁时可能碰到、也确实会碰到的最糟糕的问题之一。偏偏受影响最大的就是最需要自旋锁的那些平台，比如嵌入式系统、实时操作系统等。来看事情是怎么发生的。

1. **低优先级线程**拿到自旋锁。
2. **高优先级线程**尝试拿锁，开始自旋。
3. 操作系统调度器抢占低优先级线程，让另一个中、高优先级线程运行（只要优先级高于“低”就行）。
4. 所有核心都被优先级更高的线程占用，**低优先级线程**无处可跑。
5. 高优先级线程一直自旋，白白消耗 CPU 周期。

> 🤪 “用 `std::this_thread::yield()` 呢？”

嗯，你在多个系统上试过吗？好吧，陪你试试。

```
struct Yielder
{
    void do_yield_expo_and_jitter()
    {
        // Same as before, exponential backoff and jitter
    }

    void do_yield()
    {
        do_yield_expo_and_jitter();
        if (nbPauses >= maxPauses)
        {
            std::this_thread::yield(); // Yield thread back to the OS
            nbPauses = 1;
        }
    }
}
```

达到最大迭代次数时，线程把时间片交还操作系统，让其他线程有机会得到调度。Windows 上用 [SwitchToThread](https://github.com/microsoft/STL/blob/cbe2ee99caf122555a305d18f69e57c75b3fe5ec/stl/src/cthread.cpp#L86)，Linux 上用 `sched_yield`。

实际上，这样做有时能解决问题，因为操作系统有机会调度其他线程，包括那个**低优先级线程**。可它没有义务这样做！有些实现可能因为刚让步的线程优先级更高，马上又调度它运行。

你也许见过 Windows 上用 `Sleep(0)` 的实现。它比 `SwitchToThread` 好一点。按[文档](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-switchtothread?redirectedfrom=MSDN)[^12]的说法，后者只能让给当前核心上已经就绪的线程。普通 Linux 调度器也是如此[^13]。然而，`Sleep(0)` 过去[^14]只能让给优先级**相同或更高**的线程。在实时版本的操作系统上，今天**依然如此**，比如嵌入式设备或游戏主机。按这里的情形，要让实时内核有机会调度任意线程，无论 Windows 还是 Linux，都得让线程睡上一段非零的时间……这显然是我们想避免的！

因此，.NET 运行时团队想出的[办法](https://github.com/dotnet/runtime/blob/379d100b3cc18394064a276d7610e88a2aa09b6f/src/libraries/System.Private.CoreLib/src/System/Threading/SpinWait.cs#L183-L192)是先用 `SwitchToThread`，再用 `Sleep(0)`，最后用 `Sleep(1)`！

```
// We prefer to call Thread.Yield first, triggering a SwitchToThread. This
// unfortunately doesn't consider all runnable threads on all OS SKUs. In
// some cases, it may only consult the runnable threads whose ideal processor
// is the one currently executing code. Thus we occasionally issue a call to
// Sleep(0), which considers all runnable threads at equal priority. Even this
// is insufficient since we may be spin waiting for lower priority threads to
// execute; we therefore must call Sleep(1) once in a while too, which considers
// all runnable threads, regardless of ideal processor and priority, but may
// remove the thread from the scheduler's queue for 10+ms, if the system is
// configured to use the (default) coarse-grained system timer.
```

## 唤醒了无关线程的自旋锁

好了，代价是可能要睡眠，好歹处理了优先级反转。

> 🤪 “发版吧！”

求你了，千万别……是的，你*很可能*避开了最坏的情况（*活锁*），可这样真的行吗？

先停一下。假设我们最多只让出过时间片。

你大概也猜到了，活锁只说中了一半（*这套路是不是已经很熟悉了？*）。即使所有线程优先级一样，问题也可能发生！（*没错，我就知道你想靠取消优先级来省事。*）想想下面这个场景。

- 一台四核机器。
- 四个高优先级线程 **A、B、C、D**（*你的线程池*）。
- 另有四个高优先级线程 **X、Y、W、Z**（*归第三方管，真讨厌。拜托各位库作者别擅自创建线程，谢谢！*）。
- 线程 **A** 拿到锁。
- 线程 **B、C、D** 自旋，尝试拿锁。

这时各个核心上运行的是以下线程。

| 核心 0 | 核心 1 | 核心 2 | 核心 3 |
|---|---|---|---|
| 线程 A | 线程 B | 线程 C | 线程 D |

- 调度器让线程 **X** 运行（**A** 不知怎么让出了时间片，仍持有锁）。

| 核心 0 | 核心 1 | 核心 2 | 核心 3 |
|---|---|---|---|
| 线程 X | 线程 B | 线程 C | 线程 D |

- 线程 **B** 让步，**Y** 得到调度。

| 核心 0 | 核心 1 | 核心 2 | 核心 3 |
|---|---|---|---|
| 线程 X | 线程 Y | 线程 C | 线程 D |

- 线程 **Y** 让步，**B** 再次得到调度。**C** 和 **D** 分别让给 **W** 和 **Z**。

| 核心 0 | 核心 1 | 核心 2 | 核心 3 |
|---|---|---|---|
| 线程 X | 线程 B | 线程 W | 线程 Z |

我还可以这样一直排下去。线程 **A** 也许会再被调度，也许不会！这取决于调度器的内部实现。尤其要注意，让步可能只能让给当前核心上就绪的线程[^12][^13]。写本文时，这正是 [Address Sanitizer](https://github.com/google/sanitizers/issues/614) 的一个已知问题！

哦，即使 **A** 得到了调度，线程间反复切换可能已经耗掉了大量时间。这就是典型的锁护送（lock convoy）[^15]，Linus Torvalds 在这几处也大致点到了这个问题[^4][^16][^13]。

> 还有，在自旋锁上空转时，随手加几次 `sched_yield()` 调用也帮不上什么忙。大家把时间片全让给了不相干的进程，很容易引发调度风暴。

所以，简单地把所有线程设成同一优先级，或者让线程睡眠，都不够好。看看还能做什么。

## 会跟操作系统沟通的自旋锁

在循环里自旋，归根结底是盼着事情赶快办完，好让线程继续执行。

可这样让出时间片会破坏内核的许多启发式判断。内核不知道你的真正意图，可能把你进程以外的什么线程都调度一遍，也可能什么都不调度。更糟的是，它可能降低线程优先级，把线程移到频率更低的核心上。等到锁释放、线程被唤醒时，本来可能获得的优先级提升也没了……

这显然不是我们想要的。要是有办法告诉操作系统我们想干什么就好了……

Linux 引入 [futex](https://www.man7.org/linux/man-pages/man2/futex.2.html) API 时做的正是这件事！既然我们在循环里等某个值变化，直接通知操作系统就好，剩下的交给它。Windows 也提供了 [WaitOnAddress](https://learn.microsoft.com/en-us/windows/win32/api/synchapi/nf-synchapi-waitonaddress) API。下面就用它演示。

```
void do_yield(int32_t* address, int32_t comparisonValue, uint32_t timeoutMs)
{
    do_yield_expo_and_jitter();
    if (nbPauses >= maxPauses)
    {
        // The thread will stay asleep while the value at the given address doesn't change and `WakeByAddressSingle`/`WakeByAddressAll` isn't called.
        // We might have a spurious wakeup though, so the value needs to be checked afterward, which we already do since we spin.
        WaitOnAddress(address, &comparisonValue, sizeof(comparisonValue), timeoutMs);
        nbPauses = 1;
    }
}
void lock()
{
    Yielder yield;
    while (isLocked.exchange(1, std::memory_order_acquire) != 0)
    {
        do {
            yield.do_yield(&isLocked, 1 /*while locked*/ , 1 /*ms*/);
        } while (isLocked.load(std::memory_order_relaxed) != 0);
    }
}
void unlock()
{
    isLocked = 0;
    WakeByAddressSingle(&isLocked); // Notify a potential thread waiting, if any.
}
```

Windows 的 `WaitOnAddress` 在发起系统调用之前，内部会先迭代一次。Linux 的 futex API 则是直接的系统调用。这就是为什么我们先自旋片刻才调用 `WaitOnAddress`。

这样，各平台上就能用相似的自旋策略，行为也会更一致。

> 💡 你或许注意到了，即使没有其他线程在等，我们最终也总会调用 `WakeByAddressSingle`。这在 Windows 上还没那么慢，Linux 上相应的操作却很慢，因为会产生系统调用。为了避免这点，通常会额外记录一些状态，比如有多少线程已经停下来等待。

> 🤪 “等等！标准最近不是加了 `std::atomic_wait` 吗？”

对！如果各家从一开始就实现得当（*更重要的是，各家实现都采取一致的做法*），本来就应该用它。可实际情况并非如此……[^17]

- `libc++`（clang）[过去](https://github.com/llvm/llvm-project/blob/46db8d822ecdf36a714de5e1acf187736a3af5d1/libcxx/include/__atomic/atomic_sync.h#L56)在调用 `futex` 前会做指数退避，期间**让出线程**。至少在 2025 年 1 月[修了这个问题](https://github.com/llvm/llvm-project/commit/699f19605579f25083152a9ad21e14c2751d5d66)，不过指数退避还在。
- 在我看来，MSVC STL 从第一个版本起就[做对了](https://github.com/microsoft/STL/blob/cbe2ee99caf122555a305d18f69e57c75b3fe5ec/stl/inc/atomic#L449)™，几乎直接交给操作系统。干得好！
- `libstdc++`（GCC）[也一样](https://github.com/gcc-mirror/gcc/blob/c65fdb6b03d9146ee9a1ffcfcbc689b004b2b463/libstdc%2B%2B-v3/include/bits/atomic_wait.h#L298)！

所以，用它时可能自带指数退避，也可能没有。站在实现者的角度，两种做法其实都有道理（*你预期 `std::atomic_wait` 的使用者会配合自己的退避策略，还是直接把它当条件变量？*）。可同一份代码换个实现就表现不同，终究是个麻烦。

到头来，跟用 `std` 库时常遇到的情形一样，想跨平台又想自己掌控行为，最好直接使用操作系统的原语。

> 前面说过，Windows 的 `WaitOnAddress` 发起系统调用前会先自旋一次。进程启动时，加载器在 `LdrpInitializeProcess` 里计算 `PAUSE` 的时长，存入 `ntdll.dll!RtlpWaitOnAddressSpinCycleCount`。

## 不公平的自旋锁

有些加锁算法有个毛病，它们可能不公平。在有竞争时，其他线程如果总是快一点，某个线程就可能永远拿不到锁。

文章已经很长了，这里就提个醒，请你信我一回。你可能见过一些“票号锁”，试图改善公平性。纸上看起来挺好，实际效果却没那么好。

算法复杂，运行起来更慢。前面还提到过，只有操作系统真正清楚怎样调度更合适。想用类似 `futex` 的 API 时，你最后得唤醒所有可能在等的线程，没法只叫醒你想要的那个。所以，公平性还是请交给操作系统的原语。（*即使没有这些原语，随机抖动加指数退避也可能比票号锁表现好！*）

## 碰上伪共享的自旋锁

再来一点 CPU 架构知识。即使写入不同的变量，它们也可能共用同一条缓存行！只要在同一条缓存行上做原子操作，哪怕地址不同，性能也会很差。可以强制变量对齐，或在 `struct` 中加入填充来解决。伪共享也叫破坏性干扰，所以标准里有了 [`std::hardware_destructive_interference_size`](https://en.cppreference.com/w/cpp/thread/hardware_destructive_interference_size.html) 这个值！

```
alignas(std::hardware_destructive_interference_size) MyLock lock1;
alignas(std::hardware_destructive_interference_size) MyLock lock2;
```

但它并非万灵药！

避开了伪共享，也可能更快填满 TLB 和一级缓存，导致缓存更频繁地颠簸。

甚至还可能遇到缓存分组冲突（bank conflict）。只有部分 CPU 有这个问题，但别指望厂商总能避开。英特尔《优化参考手册》3.6.1.3 节这样讲。

> “在 Sandy Bridge 微架构中，一级数据缓存的内部组织方式可能会表现出［……］”
>
> “一级数据缓存的分组冲突问题不适用于 Haswell 微架构。”
>
> “在 Golden Cove 微架构中，当多个加载操作访问［……］时，分组冲突常常发生。”
>
> 💡 也就是说，这个问题曾经存在，后来修好了，之后又换了副面孔回来。

好在随机抖动加指数退避能**缓解**这些问题，可这些问题也在变得更严重（*读到这里，你应该已经很烦这套“是的，可是”了。这正是我写本文的用意*）。

> 只要有可能，就应避免在紧密循环中反复读取同一个内存位置，也应避免使用多次加载操作。

真要解决它，唯一的办法是……调用 futex 之类的操作系统原语，让线程真正停下来等！还要像[前面](#load-ports)建议的那样，避免在每轮循环里多次加载。

## 专用指令呢？

> 🤪 “我读到过 `MWAIT` 和 `TPAUSE`。”

也许你应该再往下读一读，因为这些是特权指令！不过，它们的确很像 futex 的等待和唤醒，实在诱人。公平地说，AMD 确实提供了一组用户态可用的替代指令 `monitorx` 和 `mwaitx`！

`mwaitx` 的一个好处是，可以告诉 CPU 等待给定的 TSC 计数，无需自己循环！硬件支持时，可以用它取代 `_mm_pause` 循环。Windows 的 `WaitOnAddress`、`AcquireSRWLockExclusive` 等加锁原语内部就会这样做！这个“API”用起来更简单（*提供一个表示唤醒时刻的时间戳即可*），还能省电！[^18][^19]

只是别用它等*太久*。你没有明确地把执行权交还操作系统，其他线程本来可以做的工作依然会被耽搁。

> 💡 `mwaitx` 可能发生虚假唤醒。这里倒没关系，反正我们会继续自旋，再试一次！

## 结语

你会发现我几乎没提 ARM。我对这个架构经验不足，能给的建议只有一条，想取得过得去的性能，就要选用恰当的内存序。

读到这里，请容我再说一遍。在多数（几乎全部）情况下，你甚至都不该需要操心锁的性能。最好的锁，就是你用不上的那把锁。

再引一段 Linus 的话[^4]。

> 千万、千万别觉得自己聪明到能写出自己的加锁例程了。因为你很可能做不到（这里的“你”当然也包括我自己。几十年来，我们一直在调校内核里的各种锁。从简单的测试并置位，到票号锁，再到高效利用缓存行的排队锁，一路都试过了。即便是知道自己在做什么的人，往往也得犯好几次错）。
>
> 为什么你能找到跨越几十年的加锁研究论文？这是有原因的。真的。这件事很难。

如果听了这么多警告，你还是要自己写，至少请遵循最佳实践，尤其要满足自旋锁能高效工作的几个前提。

- 竞争很少。
- 临界区（持锁期间所做的工作）非常小。注意，多少才算“小”，会随争锁的线程数而变化。
- 告诉操作系统你在做什么（`futex`、`WaitOnAddress` 等）。

## 附赠清单！

下面是我碰巧遇到过的一些项目和库，它们现在或曾经踩过这些坑。

- [RPMalloc](https://github.com/mjansson/rpmalloc/blob/feb43aee0d4dcca9fd91b3dd54311c34c6cc6187/rpmalloc/rpmalloc.c#L284) 让我忍不住写了这篇牢骚。我们在游戏主机上有个依赖用到了它，引发了活锁。它在循环里每次只做一次 CPU 让步。性能不好，在使用实时调度器的嵌入式平台上根本没法用（意思是会出故障）。
- [OpenBSD 的 libc](https://github.com/openbsd/src/blob/2a75873a967dc6c5bd16ad89b9dbf8713041be1b/lib/libc/thread/rthread.c#L167-L180) 直接调用操作系统的线程 `yield`。
- [Glibc](https://www.gnu.org/software/libc/) 默认直接进入 `futex`。
    - 默认互斥锁是[“简单”型](https://github.com/bminor/glibc/blob/f9e61cd446d45016e20b6fe85ab87364ebdbec1b/nptl/pthread_mutex_lock.c#L87)，只检查一次值就直接交给操作系统。
    - [`PTHREAD_MUTEX_ADAPTIVE_NP`](https://github.com/bminor/glibc/blob/f9e61cd446d45016e20b6fe85ab87364ebdbec1b/nptl/pthread_mutex_lock.c#L117) 总体不错！自旋次数默认固定，可以通过 [`glibc.pthread.mutex_spin_count`](https://github.com/bminor/glibc/commit/6310e6be9b7c322d56a45729b3ebcd22e26dd0c2) 调整。
- [英特尔 TBB](https://github.com/uxlfoundation/oneTBB)
    - [`tbb::spinlock`](https://github.com/uxlfoundation/oneTBB/blob/0cd32ab10a84eabf780bb699b17430deb028c0a4/include/oneapi/tbb/spin_mutex.h#L74) 用简单退避，让步 16 次。
    - `tbb::mutex` 先用[固定次数](https://github.com/uxlfoundation/oneTBB/blob/0cd32ab10a84eabf780bb699b17430deb028c0a4/include/oneapi/tbb/detail/_utils.h#L123-L133)的纯 `_mm_pause` 退避，再用线程让步退避。随后在 Linux 上[用 futex 等待](https://github.com/uxlfoundation/oneTBB/blob/0cd32ab10a84eabf780bb699b17430deb028c0a4/include/oneapi/tbb/detail/_waitable_atomic.h#L60-L70)，在其他平台用普通信号量。
- [WebKit](https://github.com/WebKit/WebKit/)
    - CAS 失败时调用操作系统的[线程让步](https://github.com/WebKit/WebKit/blob/202580d81145c23c273cc4d3a82dae062c449321/Source/WTF/wtf/LockAlgorithmInlines.h#L60)（`SwitchToThread` 或 `sched_yield`）。
    - [自旋次数写死在代码里](https://github.com/WebKit/WebKit/blob/77b3be1d7a731a6280de28e4637392c8ec4f7fb2/Source/WTF/wtf/LockAlgorithmInlines.h#L43)。
    - [这里](https://github.com/WebKit/WebKit/blob/77b3be1d7a731a6280de28e4637392c8ec4f7fb2/Source/WTF/wtf/WordLock.cpp#L62)又写了一遍。
    - [这里](https://github.com/WebKit/WebKit/blob/77b3be1d7a731a6280de28e4637392c8ec4f7fb2/Source/bmalloc/bmalloc/Mutex.cpp#L57)也一样。
    - 他们明明还有[基准测试](https://github.com/WebKit/WebKit/blob/a05334f6848b4433928b4a0b5120e6a765a55f69/Source/WTF/benchmarks/ToyLocks.h)，速度和公平性都测！
- [AddressSanitizer（ASAN）](https://github.com/google/sanitizers/wiki/AddressSanitizer)
    - [问题记录](https://github.com/google/sanitizers/issues/614)显示，使用实时调度器时可能发生活锁。
    - [实现代码](https://github.com/llvm/llvm-project/blob/23e35bd43cf18ee479e6d5df08189db4591c403c/compiler-rt/lib/sanitizer_common/sanitizer_mutex.cpp#L19-L29)。
    - 在 Linux 上用 [sched_yield](https://github.com/llvm/llvm-project/blob/23e35bd43cf18ee479e6d5df08189db4591c403c/compiler-rt/lib/sanitizer_common/sanitizer_linux.cpp#L595) 让步，在 Windows 上用 [`Sleep(0)`](https://github.com/llvm/llvm-project/blob/23e35bd43cf18ee479e6d5df08189db4591c403c/compiler-rt/lib/sanitizer_common/sanitizer_win.cpp#L847)。
- [.NET](https://github.com/dotnet/runtime) 运行时仍然用 [`Sleep`](https://github.com/dotnet/runtime/blob/9202b4c14523718f5bcbf14025d5286cbf738f70/src/libraries/System.Private.CoreLib/src/System/Threading/SpinWait.cs#L195-L210)，没用 WaitOnAddress。
- 还有很多……

## 脚注

[^1]: [测量互斥锁、自旋锁，以及 Linux 调度器究竟有多糟](https://probablydance.com/2019/12/30/measuring-mutexes-spinlocks-and-how-bad-the-linux-scheduler-really-is/) - Malte Skarupke

[^2]: [自旋锁有害论](https://matklad.github.io/2020/01/02/spinlocks-considered-harmful.html) - matklad

[^3]: [英特尔® 64 和 IA-32 架构优化参考手册](https://www.intel.com/content/www/us/en/developer/articles/technical/intel64-and-ia32-architectures-optimization.html)

[^4]: [Linus Torvalds 谈自旋锁](https://www.realworldtech.com/forum/?threadid=189711&curpostid=189723) (1) - Real World Technologies Forum

[^5]: [加锁、解锁，就这些吗？软件系统中锁的实证分析](https://hal.science/hal-02084060/file/journal.pdf) - Rachid Guerraoui, Hugo Guiroux, Renaud Lachaize, Vivien Quéma, Vasileios Trigonakis. ACM Transactions on Computer Systems, 2019, pp.1-149.

[^6]: [自旋锁有害论，以及不得不用时该怎么写](https://web.archive.org/web/20240925152810/https://www.intel.com/content/www/us/en/developer/articles/technical/spin-locks-considered-harmful.html) - Intel (经由互联网档案馆)

[^7]: [uops.info 的 PAUSE 数据表](https://uops.info/table.html?cb_ADLE=on&cb_ADLP=on&cb_BDW=on&cb_CFL=on&cb_CLX=on&cb_CNL=on&cb_HSW=on&cb_ICL=on&cb_IVB=on&cb_KBL=on&cb_RKL=on&cb_SKL=on&cb_SNB=on&cb_TRM=on&cb_ZEN2=on&cb_ZEN3=on&cb_ZEN4=on&cb_ZENp=on&cb_base=on&cb_measurements=on&cb_others=on&cb_sse=on&cb_tp=on&checkbox=on&search=PAUSE)

[^8]: [缓存一致性入门](https://fgiesen.wordpress.com/2014/07/07/cache-coherency/) - Fabian Giesen

[^9]: [AMD Ryzen 处理器软件优化（GDC 2024）](https://gpuopen.com/download/GDC2024_AMD_Ryzen_Processor_Software_Optimization.pdf) - Ken Mitchell

[^10]: [AMD RYZEN™ CPU 优化（GDC 2018）](https://gpuopen.com/download/gdc_2018_sponsored_optimizing_for_ryzen.pdf) - Ken Mitchell & Elliot Kim

[^11]: [在 C++ 中正确实现自旋锁](https://rigtorp.se/spinlock/) - Erik Rigtorp

[^12]: [SwitchToThread 文档](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-switchtothread?redirectedfrom=MSDN) - Microsoft

[^13]: [Linus Torvalds 谈自旋锁](https://www.realworldtech.com/forum/?threadid=189711&curpostid=189837) (3) - Real World Technologies Forum

[^14]: [睡眠与让步](https://learn.microsoft.com/en-us/archive/blogs/khen1234/sleeping-vs-yielding) - Ken Henderson

[^15]: [锁护送完全指南](https://davekilian.com/lock-convoys.html) - Dave Kilian

[^16]: [Linus Torvalds 谈自旋锁](https://www.realworldtech.com/forum/?threadid=189711&curpostid=189752) (2) - Real World Technologies Forum

[^17]: [实现原子等待和通知](https://blog.bearcats.nl/atomic-wait/) - Blat Blatnik

[^18]: [SpecialK 自动使用 mwaitx 的提交](https://github.com/SpecialKO/SpecialK/commit/5b55f447eb4d3ab839f73255bd9f6aa5ade20aeb) - Andon M. Coleman

[^19]: [x86 处理器用户空间空闲状态指令分析](https://dl.acm.org/doi/pdf/10.1145/3676151.3719370) - Malte-Christian Kuns, Hannes Tröpgen, Robert Schöne. ICPE ‘25: 第 16 届 ACM/SPEC 性能工程国际会议论文集, 2025, pp.232-239.

## 本书编者补译的代码注释与演示步骤

以下按正文中代码块出现的顺序编号。中译借助 AI 完成。

- 第 1 块。有意用 int32_t 代替 bool，不必在意。继续循环，直到锁被释放。括号里的数字与下一段的步骤相对应。
- 第 2 块。第 1 步，A 和 B 都看见 `isLocked == 0`。第 2 步，两者都退出循环。第 3 步，两者都向 isLocked 写入 1。
- 第 4 块。A、B 各做一次交换。A 写入 1，读回 1。B 写入 1，读回 0。A 再写 1，又读回 1，这时 B 已经持锁。中间若干步省略。B 调用 unlock，写入 0。随后 A 写入 1，读回 0，轮到 A 持锁。
- 第 5 块。预处理器报错信息意为“未知指令集”。
- 第 6、7、9 块。MAX_BACKOFF 表示退避上限。每轮把暂停次数翻倍，直到达到上限。第 7、9 块的随机抖动量落在闭区间 [0, nbPauses − 1]。nbPauses 是 2 的幂，所以能按位与。减去抖动量后，结果介于 1 和 nbPauses 之间，包含两个端点。第 9 块中 Some value 是待填的值，endTSC 所在行的注释指让步最长持续时间。
- 第 10 块。请异步完成测量，别放进主线程的初始化流程，否则徒增应用启动时间。还有更准确的测量办法，不过这里对精度和准确度的要求都不高。也可以把函数拆成两部分，在两次采样之间做一定量的实际工作，代替睡眠。
- 第 13 块。一开始直接交换，假设锁尚未被占用，因为自旋锁的主要使用场景是没有竞争。为避免写访问锁住缓存行，再尝试写入前只读。拿不到锁就继续让步。
- 第 14 块。沿用前面的指数退避和随机抖动。把执行权交还给操作系统。
- 第 15 块。我们优先调用 Thread.Yield，触发 SwitchToThread。遗憾的是，并非所有操作系统版本都会考虑全部可运行线程。有时它只检查理想处理器恰好是当前处理器的那些可运行线程。所以偶尔还要调用 Sleep(0)，以考虑所有同优先级的可运行线程。这仍然不够，因为我们自旋时可能正等着低优先级线程运行。于是隔一阵还得调用 Sleep(1)。它会考虑所有可运行线程，不论理想处理器和优先级。但系统若配置为使用默认的粗粒度系统计时器，线程可能会从调度器队列里消失 10 毫秒甚至更久。
- 第 16 块。指定地址的值没有变化，且无人调用 WakeByAddressSingle 或 WakeByAddressAll 时，线程会持续休眠。不过可能有虚假唤醒，所以之后要再检查一次值。这里的自旋已经做了这项检查。两个参数旁的注释分别表示“锁仍被占用时”和“毫秒”。最后一行通知一个可能在等待的线程（如果有）。
