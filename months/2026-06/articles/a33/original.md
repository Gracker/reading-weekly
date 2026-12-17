# 更好的处理major page faults

本文来源：https://lwn.net/Articles/1073071/原文作者：Jonathan Cor

本文来源：https://lwn.net/Articles/1073071/

原文作者：Jonathan Corbet

如下由chatgpt翻译完成。

当一个进程试图访问一个当前不在 RAM 中的页面时，就会发生一次**主缺页异常（major page fault）** 。处理这类缺页通常需要进行 **I/O** 操作，因此可能耗费较长时间。当多个共享同一地址空间的线程同时产生缺页异常时，在等待 I/O 完成期间可能会出现严重的锁竞争。

在 2026 年的Linux Storage, Filesystem, Memory Management, and BPF Summit内存管理专题讨论中，Barry Song 主持了一场会议，希望再次寻找这一问题的长期解决方案。

Song 首先介绍说，几年前已经引入了 **per-VMA lock（每个 VMA 的锁）** 。这项工作将大量缺页处理逻辑从进程级别的 mmap_lock 转移到了虚拟内存区域（VMA）级别的锁上，以减轻 mmap_lock 的竞争压力。

但是，当处理缺页需要发起 I/O 时，内核会先释放 VMA 锁；等 I/O 完成后，再持有 mmap_lock 重新执行一次缺页处理流程（retry）。这样会造成严重的 mmap_lock 竞争，导致大量线程被阻塞。

Song 希望找到降低这种竞争的方法，并提出了几个可选方案。

第一个方案是：
> I/O 完成后，不再持有 mmap_lock 重新执行缺页处理，而是继续使用 VMA 锁进行重试。

他已经发布了一组实现该思路的 patch。

不过，他也指出，这会进一步增加缺页处理路径的复杂度。

*** ** * ** ***

另一个方案是：
> 完全移除 retry 逻辑，在等待 I/O 期间始终持有 VMA 锁。

Lorenzo Stoakes 认为这种方法同样会增加复杂度。

Shakeel Butt 询问新增复杂度究竟有多严重。

Matthew Wilcox 回答说，情况或许不会变得糟糕太多，但当前的缺页处理代码本身已经过于复杂了。

他提出了第三种可能：
> 只对匿名页（anonymous pages）采用 Song 提出的"在 VMA 锁下重试"的方案。

因为匿名页场景下实现起来相对简单。

*** ** * ** ***

Ryan Roberts 认为，当前的 retry 标志（即缺页处理返回值中的 VM_FAULT_RETRY）覆盖了太多情况。

这个标志主要是为了兼容那些无法在 VMA 锁环境下工作的代码，因此重试时不得不退回到 mmap_lock。

Suren Baghdasaryan 表示：
> retry 的本质含义是"当前操作暂时无法在 VMA 锁下完成"。

因此，也许应该增加一个新的标志，专门表示：
> "请在 VMA 锁下重试"。

随后 Butt 询问 Song：
> 他观察到的 mmap_lock 竞争问题主要发生在匿名页还是文件页？

Song 回答：
> 问题主要出现在文件页（file-backed pages）上。

*** ** * ** ***

随后 Song 再次回到"完全删除 retry"这一方案。

他说：
> 从技术上讲是可行的。

但这可能引入 **优先级反转（priority inversion）** 问题。

在 Android 中，不同线程具有不同优先级。

一种可能的场景是：

```
  
    低优先级线程
        ↓
    持有 mmap_lock
        ↓
    等待 I/O

    高优先级 UI 线程
        ↓
    需要 mmap_lock
        ↓
    被阻塞

 
```

这样就会造成用户可见的界面卡顿。

Wilcox 认为真正的问题是：
> 持有 VMA 锁等待 I/O 的线程。

但 Song 指出：
> 即使高优先级线程访问的是完全不同的 VMA，也可能受到影响。

经过一番讨论后，与会者基本达成共识：
> 优先级反转确实是一个真实存在的问题。

*** ** * ** ***

最后，Song 提出了几个进一步讨论的方向。

第一个问题是：
> 匿名页和文件页是否应该采用不同策略？

对于匿名页而言：

- page fault
- VMA 修改操作（例如 mprotect()）

是有可能并发执行的。

而文件页一侧，也许在充分理解并解决优先级反转问题后，可以考虑彻底移除 retry 逻辑。

*** ** * ** ***

随后他提出另一种场景：

多个线程同时缺页到同一批页面。

当前流程往往会竞争：

* mmap_lock
- folio lock

但实际上缺页处理程序可以先检查 folio 是否已经是最新状态（up-to-date）。

如果已经 up-to-date：

```
  
    说明：
    某个线程已经完成了 I/O

    那么：
    无需再次 retry

 
```

从而减少竞争。

*** ** * ** ***

最后一个问题是：
> 内核是否应该默认在 VMA 锁下进行 retry？

只有在明确知道必须使用 mmap_lock 的情况下才退回去。

Baghdasaryan 再次提议：
> 新增一个 retry 标志，用于明确表示应当保持 VMA 锁进行重试。

*** ** * ** ***

会议最后，

Vlastimil Babka 建议 Song：
> 将这些不同方案都实现并测试，看看实际效果如何。

*** ** * ** ***

### 这篇讨论的核心矛盾

其实可以概括成一句话：

```
  
    major fault
        ↓
    需要 I/O
        ↓
    VMA lock 无法长期持有
        ↓
    退回 mmap_lock retry
        ↓
    产生 mmap_lock 竞争

 
```

而 Barry 提出的几个方案本质上都在探索：

```
  
    如何避免I/O 完成后重新拿 mmap_lock;因为在 Android 等多线程应用中，mmap_lock的竞争已经成为 major page fault 路径上的一个明显瓶颈。

 
```
