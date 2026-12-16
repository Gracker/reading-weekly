# SPEC CPU2026 负载特性及变化

SPEC CPU2026，测试跑分，负载特性

SPEC.org在发布SPEC CPU2026的同时，也publish一些基于CPU2026的测试跑分，另外也发布了一篇论文讲解CPU2026的由来，以及benchmark的特性。论文好几个作者都是前同事，难怪有些熟悉的感觉。关于跑分和论文参考底下的链接。

**++CPU2026++** **++主要的变化++**

* **CPU2026** 测试集变化。测试集突出多样性（Diversity），可移植（Portability）以及软件的长期性（Longevity）。另外基本的需求要保证确定性（determinism）、可重现性（Reproducibility），以及可移植性。

* 更新了语言标准，采用C18，C++17，以及Fortran 2018

* 新增多copy rate的测试方法，Rolling Round-Robin Rate （RRR）方式

* 两个主要的报告类别

  1）官方合规的评分现在可以用公共云平台上的裸金属实例测试结果来提交，告别了过去"Estimated"的状态。

2）另一个新类别区分了使用vendor编译器和community编译器所获得的结果。

**++CPU2026 Benchmark++** **++集的特性++**

* CPU2026主要是为了处理器计算性能以及相关的cache/memory子系统，尽量避免I/O介入。

* 单benchmark 多个不同的workload，避免通过compiler和hardware优化对特定输入进行加速。一句话：不好crack它了。

  比如729.abc和727.cppcheck即包括core-bound的高IPC workload又包括memory-bound低IPC的workload。

![](articles/a38/images/a38-001.png)

*
  现代负载往往有很大的代码footprint和复杂的控制流，整型benchmark集重点加强了处理器Front-end前端的压力，比如重的指令fetch压力，高的ITLB miss，频繁的branch misprediction。之前的SPEC CPU偏memory-bound。

下面是基于AMD EPYC 9755的SPECrate单copy 的Profiling数据，这是Zen5处理器，8-wide dispatch，理论峰值IPC为8条指令/cycle。

![](articles/a38/images/a38-002.png)

INT RATE:

1)前端和后端stall比较均衡，708.sqlit_r后端压力最大。

2)前端压力大的依次为727.cppcheck_r，753.ns3_r以及714.cpython_r

3)Bad speculation/lost高的为777.zstd_r

FP RATE:

1)普遍压力在后端，尤其是765.roms_r和749.fotonik3d_r

2)但709.cactus_r前端压力大

3)Bad speculation/lost高的为731.astcenc_r

**++参考系统++**

下面是1分的Ampere的eMag参考系统的INT Rate1情况，它包括Energy数据，可以计算能效比。

![](articles/a38/images/a38-003.png)

发现苹果MacBook Pro (16-inch, M5 Pro) 1-copy SPECrate数据，跑分为7.64

![](articles/a38/images/a38-004.png)

**++RRR++** **++测试方法++**

下面是传统的rate测试，以48个copy为例，每个核同时运行相同的benchmark，INT rate有14个，依次运行。

![](articles/a38/images/a38-005.png)

下面是RRR方式，48个核不是同时运行相同的benchmark，但它们依次错开。详见下图。

![](articles/a38/images/a38-006.png)

![](articles/a38/images/a38-007.png)

参考文献及链接

https://arxiv.org/pdf/2605.01575

https://www.spec.org/cpu2026/results/

https://www.spec.org/cpu2026/results/res2026q2/cpu2026-20260210-00003.html
