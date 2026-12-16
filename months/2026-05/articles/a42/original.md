# SPEC CPU2026 首次全面特性分析：更大的指令cache压力

SPEC CPU 2026，特性分析，更大的前端和指令cache压力

---

上篇推文发出后，有朋友问CPU2026对分支预测单元BPU的压力有何变化？正好网上找到了一篇相关论文《SPEC CPU2026: Characterization, Representativeness, and Cross-Suite Comparison》。

它对SPEC CPU2026进行了首次全面的特性分析，基于现代主流的CPU进行profiling得到底层微架构数据，并对CPU2017和CPU2026进行了详细的比较。

研究者也同时比较了CPU2026与生产型评估测试集DCPerf，MLPerf之间的负载特性差异。DCPerf是Meta开发并开源的现代数据中心应用Benchmark，MLPerf为AI应用的benchmark。

论文也首次揭示SPEC CPU2026同一个测试集里的不同benchmark之间的相似度，并总结了4个分组int_rate, fp_rate, int_speed, fp_speed的代表性benchmark子集。比如int_rate有14个benchmark，其中*750.sealcrypto_r, 735.gem5_r, 721.gcc_r, 708.sqlite_r* 这4个benchmark基本上能覆盖int_rate测试集，准确率高达99.9%，这个非常利于体系结构的研究。

![](articles/a42/images/a42-001.png)

论文对page size，THP设置，内存分配器malloc，硬件prefetcher，编译器对SPEC CPU2026跑分的影响也进行了研究。这些也是CPU大厂对SPEC CPU跑分进行优化的关键点，特别是编译器。除此之外作者也评估了ISA和SoC互联对SPEC CPU的影响。

**++CPU2026++** **++与++** **++CPU2017++** **++及++** **++DCPerf/++** **++MLPerf++** **++特性++**

利用compute (non-load/store/branch)指令比例，vector指令比例，cache miss，TLB miss和branch misprediction等指标对SPEC CPU26 和SPEC CPU17 进行了横向对比，以下是基于Intel Sapphire Rapids Platinum 8468的数据。

![](articles/a42/images/a42-002.png)

值得注意的是SPEC CPU17 中branch MPKI高的505.mcf_r 和541.leela_r和cache miss高的505.mcf_r已经在SPEC CPU26 中剔除。

总的来说，与SPEC CPU17 相比SPEC CPU26 表现出显著更高的L1指令cache 和前端压力，但更少的branch missprediction。删除了少数离群测试例比如mcf，扩大了微架构的覆盖范围。然而，SPEC CPU26 仍未能达到生产导向型DCPerf 在指令footprint及TLB的压力，而MLPerf 在向量指令和数据cache方面压力更大。

**L1** **指令缓存(L1 icache)**

相比SPEC CPU17，SPEC CPU26 显著增加了L1 指令缓存压力，尤其是在整数(INT) 工作负载中，但仍未达到DCPerf 的极端水平。在整数吞吐率(INT Rate) 中，所有工作负载的L1I$ MPKI 几何平均值从SPEC CPU17 到CPU26 增长了2.53 倍，但仍远低于DCPerf。在浮点吞吐率(FP Rate) 中，SPEC CPU26 的L1I$ MPKI 也比SPEC CPU17 增加了3.26 倍，但依然低于DCPerf。

**L2** **缓存(L2 cache)**

L2缓存的行为在两个SPEC CPU17和CPU26 之间变化不大。SPEC CPU26 INT 相比SPEC CPU17 INT 适度增加了L2$ MPKI（2.47 对比2.14，约1.15 倍），而SPEC CPU26 FP 与SPEC CPU17 FP 相比几乎没有变化（4.41 对比4.37）。两者均远低于DCPerf 和MLPerf，这表明L2缓存压力仍然是生产导向型测试套件与SPEC 之间存在差异的一个关键维度。

**分支预测(Branch)**

相比SPEC CPU17，SPEC CPU26 降低了branch miss，尤其是在整数工作负载中。SPEC CPU26 INT 将分支MPKI 从3.11 降低到1.44（即SPEC CPU17 的0.46 倍），同样低于DCPerf，但仍高于MLPerf。SPEC CPU26 FP 也略微降低了分支MPKI。总体而言，SPEC CPU26 受branch miss-prediction的主导程度低于其前身。

**L1 iTLB**

相比SPEC CPU17，SPEC CPU26 显著增加了L1 iTLB 的压力。在INT Rate 中，L1 iTLB MPMI 从1.97 上升到4.10 (2.08 倍); 在FP Rate 中，从1.03 上升到1.61 (1.56 倍)。然而，两者仍远低于DCPerf和MLPerf。

**L1 dTLB**

SPEC CPU26也增加了L1 dTLB 的压力。在INT Rate 中，dTLB MPMI 从49.32 上升到61.23 (1.24 倍)。在FP Rate 中，L1 dTLB MPMI 从10.25 上升到16.98 (1.66 倍)。因此，SPEC CPU26 比SPEC CPU17 捕捉到了更多的dTLB 压力，尤其是在整数工作负载中。

**++编译器++** **++(Compiler)++**

SPEC CPU26中的部分程序对编译器优化比SPEC CPU17更敏感，这主要体现在指令计数的变化上，比如gcc-15 将706.stockfish_r 的指令计数降低了多达3 倍。

![](articles/a42/images/a42-003.png)

**++总结++**

SPEC CPU2026相对于SPEC CPU2017 通过增加指令量和内存占用扩大了覆盖范围，同时将压力转移到了现代系统中至关重要的瓶颈上——尤其是更高的指令缓存压力。

研究者建议，未来进行架构优化研究时，应将 **SPEC CPU2026** 与特定领域的测试套件（如DCPerf/MLPerf）结合使用，以同时捕捉通用CPU 行为和专门的生产工作负载。

最后感谢论文第一作者Dr. Li对本推文的Review，他提供了宝贵的修改建议。

![](articles/a42/images/a42-004.png)

论文链接

https://arxiv.org/abs/2605.03713
