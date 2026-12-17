在 [CppCon 2024](https://zhida.zhihu.com/search?content_id=259390936&content_type=Article&match_order=1&q=CppCon+2024&zhida_source=entity) 上，来自 Optiver 的 David Gross 分享了他在构建超快交易系统方面的经验。他的演讲（《When Nanoseconds Matter: Ultrafast Trading Systems in C++》）深入探讨了实际工程挑战和解决方案。

以下，将分上下两篇来聊聊Optiver的低延迟交易系统设计10原则。

我们都喜欢谈论“赢”。在软件行业，我们常常把“赢”定义为实现一个惊艳的功能，或者用一个巧妙的算法解决一个难题。但在交易领域，游戏规则并非如此。

> 市场没有必胜秘诀，成功的投资是‘少犯错’的游戏——需要你在每一个环节都保持纪律。—— Charles D. Ellis

查尔斯·埃利斯（Charles D. Ellis）对投资的描述，完美地诠释了高频交易的真谛：你不是靠某一次神来之笔赢得比赛，而是靠着在无数个回合中始终如一地“不犯错”来取胜。

今天的讲解，将围绕着一个看似简单却至关重要的数据结构——“[订单簿](https://zhida.zhihu.com/search?content_id=259390936&content_type=Article&match_order=1&q=%E8%AE%A2%E5%8D%95%E7%B0%BF&zhida_source=entity)”（Order Book）展开，边讲边总结出几条我们用纳秒和真金白银换来的“调优原则”。

### 我们的起点：订单簿

订单簿是任何交易系统的核心。它记录了市场上所有买家和卖家的出价，包含**买盘 (Bids)和卖盘 (Asks)**。

这个数据结构面临两大严苛的延迟挑战：

1.  **[算法交易延迟](https://zhida.zhihu.com/search?content_id=259390936&content_type=Article&match_order=1&q=%E7%AE%97%E6%B3%95%E4%BA%A4%E6%98%93%E5%BB%B6%E8%BF%9F&zhida_source=entity)**：你必须以最快的速度处理价格更新，因为你的决策准确性与你获取信息的速度直接相关。
2.  **[系统I/O延迟](https://zhida.zhihu.com/search?content_id=259390936&content_type=Article&match_order=1&q=%E7%B3%BB%E7%BB%9FI%2FO%E5%BB%B6%E8%BF%9F&zhida_source=entity)**：每秒可能有数十万次价格更新涌入你的网卡。如果你的应用程序处理得不够快，网卡缓冲区就会溢出，你会丢失数据，导致系统中断。

我们需要对这个订单簿进行添加、修改、删除操作。一个典型的接口可能长这样：

```text
// 伪代码，实际类型会更复杂
void AddOrder(OrderId orderId, Side side, Price price, Volume volume);
void ModifyOrder(OrderId orderId, Volume newVolume);
void DeleteOrder(OrderId orderId);
```

注意 `DeleteOrder` 和 `ModifyOrder`，它们只通过 `orderId` 操作。这意味着，无论我们用什么数据结构来维护价格的有序性，我们都绕不开哈希表，通过 `orderId` 快速找到订单的详细信息（价格、量等）。

哈希表的话题今天不展开，有无数的文章和演讲讨论它。我们关注的是那个维护价格有序性的核心数据结构。

### 第一次尝试：教科书般的`std::map`

面对“需要一个有序集合”这个问题，C++程序员的肌肉记忆会告诉你：`std::map`。它提供了对数时间复杂度的查找、插入和删除。

```text
std::map<Price, Volume, std::greater<Price>> mBidLevels; // 买盘，价格从高到低
std::map<Price, Volume, std::less<Price>> mAskLevels;    // 卖盘，价格从低到高
```

它的复杂度看起来很棒：`AddOrder` 是 O(logN)，而`ModifyOrder` 和 `DeleteOrder` 因为可以利用哈希表中存储的稳定迭代器，几乎是 O(1) 的。

我们跑一下基准测试，得到的延迟分布图看起来还不错。但这是个谎言。这个测试是在一个“干净”的环境下跑的，内存分配是连续的。如果我们模拟一个更真实的环境，在操作之间随机分配一些内存来“污染”堆，真实的故事就浮现了：(蓝色部分是模拟真实环境的延迟分布)

![](articles/a69/images/a69-001.png)

延迟的中位数从 33ns(黄色) 飙升到 63ns(蓝色)，而且出现了一个巨大的“肥尾”。

为什么？因为 `std::map` 是一个基于节点的容器。每个节点都是一次独立的内存分配，这会导致了几个问题：

1.  **内存碎片化**：频繁的小块内存分配和释放会产生内存碎片。
2.  **缓存局部性差**：节点在内存中是离散存储的，访问相邻元素（逻辑上相邻，如遍历 map）可能需要访问完全不同的内存地址，导致大量的缓存未命中（Cache Miss）。CPU 缓存喜欢连续的数据。
3.  **指针解引用开销**：访问每个节点都需要进行指针解引用，这本身也有开销。

这引出了我们的第一条原则：

> **原则 #1: 大部分时候，你不需要基于节点的容器。**

![](articles/a69/images/a69-002.png)

std::map, `std::list`, `std::set`… 它们在理论上很优雅，但在冰冷的硬件现实面前不堪一击。CPU 从内存中读取数据不是一个字节一个字节地读，而是一块一块地（一个 Cache Line，通常是 64 字节）读。如果你的数据是连续存放的，CPU 就能高效地预取，一切都很快。如果数据是分散的，CPU 就会在漫长的等待内存中浪费生命。

所以，工程师们，特别是关心性能的工程师们，你们的默认武器应该是 `std::vector` （或者类似的连续内存容器），因为它们的数据紧密排列，缓存友好性极佳。。

### 第二次尝试：拥抱连续内存的`std::vector`

好了，我们换用 `std::vector`。我们用 `std::lower_bound` （本质是二分查找）来维持有序性。

```text
// 使用 vector 实现
std::vector<std::pair<Price, Volume>> mBidLevels;
std::vector<std::pair<Price, Volume>> mAskLevels;

template <classT, classCompare>
void AddOrder(T& levels, Price price, Volume volume, Compare comp)
{
    // 使用 lower_bound 进行二分查找 O(logN)
    auto it = std::lower_bound(levels.begin(), levels.end(), price,
        [comp { returncomp(p.first, price); });

    if (it != levels.end() && it->first == price) // 找到现有层级
        it->second += volume; // O(1)
    else// 需要插入新层级
        levels.insert(it, {price, volume}); // O(N)
}
```

这样做，缓存局部性好多了。但我们付出了新的代价：`AddOrder` 在最坏情况下（当插入新价格时）复杂度最坏变成了 O(N)，因为 `vector::insert` 可能需要移动大量元素。

我们再来看延迟分布图：

![](articles/a69/images/a69-003.png)

虽然中位数延迟（34ns绿色）比“真实世界”的 `std::map`（63ns蓝色）好得多，但我们又看到了一个不希望出现的肥尾。这个尾巴从何而来？

要回答这个问题，我们不能只看代码，得看数据。

> **原则 #2: 通过观察数据理解问题。**

![](articles/a69/images/a69-004.png)

一个好的工程师和一个平庸的工程师的区别，往往在于前者会去深入理解问题的领域和数据的真实样貌，而后者只是将问题抽象成一个计算机科学的模板然后套用。

我们分析了真实市场的订单簿更新数据，发现了一个惊人的、但又合情合理的模式：

![](articles/a69/images/a69-005.png)

绝大部分的操作（注意Y轴是对数尺度）都发生在订单簿的“头部”，也就是最优买卖价附近。

我们原始最自然的想法是把最优价格（Best Price）放在 vector 的 `index 0` 位置。这意味着，每一次在顶部发生的价格变动（比如插入一个新价格），我们都在对整个 vector 进行一次代价高昂的内存移动！

解决方案一旦想明白就简单得可笑：把 vector 的顺序反过来。让最佳价格在 vector 的尾部。这样，大部分的插入操作就变成了廉价的 `push_back`。

```text
// 伪代码逻辑
// 以前：bids = {92, 90, 85} -> 最佳价格在头部
// 现在：bids = {85, 90, 92} -> 最佳价格在尾部
// 获取最佳价格时，使用 rbegin() 即可
auto GetBestPrices() const {
    return {mBidLevels.rbegin()->first, mAskLevels.rbegin()->first};
}
```

现在，大多数发生在末尾的插入和删除操作都接近 O(1)（摊销），只有深入订单簿的操作才需要 O(N) 移动，而这些操作相对较少。结果是延迟分布显著改善，长尾消失了。

![](articles/a69/images/a69-006.png)

反转后的vector(橙色，无长尾) vs 原vector(青色)。所以，不要假设，要去观察。理解你的数据是如何变化的，访问模式是怎样的。问题本身往往蕴含着优化的线索。

### 第三次尝试：性能调优应蛇打七寸

现在我们的数据结构在宏观上已经很不错了。要继续优化，我们必须深入到CPU的层面。我们使用 `perf` 工具来分析程序的性能瓶颈。

结果显示，Bad Speculation 占了高达 25% 的比例，这太高了。错误推测通常由[分支预测失败](https://zhida.zhihu.com/search?content_id=259390936&content_type=Article&match_order=1&q=%E5%88%86%E6%94%AF%E9%A2%84%E6%B5%8B%E5%A4%B1%E8%B4%A5&zhida_source=entity)（Branch Misprediction）引起。我们用 `perf record` 进一步定位，发现罪魁祸首正是 `std::lower_bound` 里的二分查找。30%以上的时间花在了两个条件跳转上

![](articles/a69/images/a69-007.png)

CPU 的分支预测器虽然很强大，但它预测不了随机的市场数据。每次比较和跳转，它都在赌博，而且经常赌输。赌输的代价是巨大的，整个流水线需要被清空和重建。

怎么办？如果分支是问题，那就消灭分支。

> **原则 #3: 手工定制（特化）的算法是通往极致性能的关键。**

![](articles/a69/images/a69-008.png)

标准库是你的朋友，但不是你的上帝。对于性能敏感的路径，你必须愿意撸起袖子自己亲自动手，根据你的具体问题和硬件特性，去打磨一个“特制品”。

我们写了一个无分支的二分查找（Branchless Binary Search）。

```text
template <classForwardIt, classT, classCompare>
ForwardIt branchless_lower_bound(ForwardIt first, ForwardIt last, const T& value, Compare comp)
{
    auto length = last - first;
    while (length > 0)
    {
        auto half = length / 2;
        // 关键：用计算代替分支
        // comp(...) 返回 0 或 1，结果要么是 first += 0，要么 first += (length-half)
        first += comp(first[half], value) * (length - half);
        length = half;
    }
    return first;
}
```

它利用了 CMOV（条件移动）指令，用计算的延迟换取了分支预测失败的巨大开销。结果很不错，分支预测失败率大幅下降，IPC（每周期指令数）从 1.4 提升到 1.57。

![](articles/a69/images/a69-009.png)

### 第四次尝试：化繁为简

即使我们用了无分支的二分查找，但其内存访问仍是跳跃的。

![](articles/a69/images/a69-010.png)

所以，故事到这里还没结束。当我们以为这就是最优解时，一个更简单、更“原始”的解决方案给了我们最后一击：**线性搜索（Linear Search）**。

是的，你没看错，那个在算法课上被当作反面教材的 O(N) 算法，在这里击败了所有 O(logN) 的“高级”对手。延迟中位数从 29ns 降到了 22ns。

![](articles/a69/images/a69-011.png)

线性搜索竟然更快，而且延迟分布更窄、更稳定！

这把我们带到了一条最哲学性的原则。

> **原则 #4: 简单是终极的复杂。 (Simplicity is the ultimate sophistication)**

![](articles/a69/images/a69-012.jpg)

为什么 O(N) 的线性搜索会打败 O(logN) 的二分查找？

1.  **缓存和预取**：线性搜索按顺序访问内存，这对 CPU 的缓存（Cache）和数据预取器（Prefetcher）极为友好。数据几乎总是在需要之前就被加载到缓存中了。
2.  **分支极少**：线性搜索的核心循环只有一个简单的比较和递增，几乎没有复杂的分支逻辑。
3.  **常数因子**：对于“足够小”的 N（在现代 CPU 缓存下，这个 N 可能比你想象的要大），O(N) 的极低常数因子可以胜过 O(logN) 的较高常数因子（二分查找每次跳跃访问可能导致缓存未命中）。

所以，不要迷信理论复杂度。简单、可预测的内存访问模式往往比复杂的算法更能发挥硬件的威力。当你发现一个极其简单的方案效果最好时，这通常意味着你触及了问题的本质。拥抱简单。

### 第五次尝试：抠到每一个性能细节

抠到最后的性能细节，则需要像对待有生命的机器一样对待你的硬件。了解它的喜好（连续内存、可预测分支）和厌恶（缓存未命中、分支预测失败、伪共享）。编写代码时，思考它在 CPU 和内存中是如何执行的。

> **原则 #5: 庖丁解牛。 (Mechanical Sympathy)**

![](articles/a69/images/a69-013.png)

“[机械共情](https://zhida.zhihu.com/search?content_id=259390936&content_type=Article&match_order=1&q=%E6%9C%BA%E6%A2%B0%E5%85%B1%E6%83%85&zhida_source=entity)”这个词由 Martin Thompson 推广而来，意味着理解硬件的工作方式，并编写与之和谐共处的代码。不过，我觉得这词的中文直译有些拗口。搜肠刮肚后，脑子里蹦出“庖丁解牛”这个意译成语。嗯，还是中文博大精深。

软件运行在物理硬件上。CPU 有多级缓存、指令流水线、分支预测器、预取器、SIMD 单元等。理解这些硬件特性并利用它们，是实现极致性能的关键。

-   **分支预测 :`[[likely]]` / `[[unlikely]]`**：给编译器提示，帮助它优化分支预测和代码布局。这两个标签就是你递给编译器的小纸条。编译器收到这个暗示后，就会重新安排机器码的布局，把“主干道”（likely 分支）的代码紧挨着放在后面，而把那条“乡间小路”（unlikely 分支）的代码挪到很远的地方。

![](articles/a69/images/a69-014.png)

-   **冷代码分离 (Cold Code Separation)**：将错误处理等不常执行的代码移出关键路径，甚至放到单独的函数中，并标记为 `cold`，使你的核心代码瘦身。可以使用 IIFE（Immediately Invoked Function Expressions），并结合 `noinline` 和 `cold` 属性。就相当于只在主流程里留下一张“紧急情况看这里”的字条，这让你的关键路径变得异常紧凑和高效，CPU 跑起来自然飞快。

![](articles/a69/images/a69-015.png)

-   Lambda, Functor vs std::function：\*\*std::function 像一个万能遥控器，什么都能控制，但代价是每次调用都有间接性能损耗。而一个普通的 lambda 更直接，编译器能一眼看穿并把它内联，消除所有中间环节。

![](articles/a69/images/a69-016.png)

### 总结

从 `std::map` 到 `std::vector`，再到反转它，然后干掉性能瓶颈的分支，最后回归到最简单的线性搜索，以及深入到cpu指令细节。

这段旅程告诉我们，低延迟编程不是一场追求“聪明技巧”的竞赛，而是一场回归本质、充满纪律的修行。

它要求你：

-   **敬畏硬件**，理解缓存和流水线比理解任何复杂算法都重要（原则#1，#5）。
-   **敬畏数据**，让数据驱动你的设计，而不是你的想当然（原则#2）。
-   **敢于动手**，不迷信标准方案，为你的问题量身定制（原则#3）。
-   **拥抱简单**，当一个简单的方案出奇地快时，这通常不是巧合，而是你做对了的标志（原则#4）。

点击**关注**，共同进步

### 参考文档

_\[1\]_[https://optiver.com/working-at-optiver/career-hub/designing-low-latency-cpp-systems/](https://link.zhihu.com/?target=https%3A//optiver.com/working-at-optiver/career-hub/designing-low-latency-cpp-systems/)
