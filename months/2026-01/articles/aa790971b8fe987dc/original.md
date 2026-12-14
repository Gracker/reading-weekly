# 一篇OSDI2025性能优化论文

USENIX OSDI '25 的论文：《Principles and Methodologies for Serial Performance Optimization》挺有意思的。

![](images/001.jpg)

# 原图转写与中译：八种串行优化方法

本节为归档补充，不是微信公众号作者原有正文。原图保留不变。按现存原图逐行核对；原图右下角转载水印不承载方法内容，未将水印作为表格数据。

表头：Methodology（方法）；P_rm（移除）、P_rep（替换）、P_ord（重排）；Visualization（示意）；Condition and Strategies（条件与策略）。以下用「—」表示原表无勾选，不表示数值零。大写 X 为图中任务框，小写 x 为条件中的任务参数。epoch 标记对应原始序列前两个任务。

## (a) Original：原始序列

三个原则栏均为空。示意序列 X1 → X2 → X3 → X4 → X5 → X6。

Use below methodologies to reduce overall runtime. 使用下列方法减少总运行时间。

## (b) Batching：批处理

P_rm ✓；P_rep ✓；P_ord ✓。示意 X1 → X3 → X5 → X7，X7 标为 batched（合并批次）。

条件：len(S_before) > len(S_after) AND F(x2) + F(x4) + F(x6) > F(x7)。

- Coalesce duplicate tasks together. 合并重复任务。
- Discard stale tasks at the time of batched request. 处理批量请求时丢弃已过时的任务。
- Maximize spatial and temporal locality. 尽量提高空间与时间局部性。

## (c) Caching：缓存

P_rm —；P_rep ✓；P_ord —。示意 X1 → X2 → X7 → X3 → X′4 → X5 → X′6。storing to cache（写入缓存）指向 X7；fetching from cache（从缓存读取）指向 X′4 与 X′6。

条件：F(x4) + F(x6) > F(x7) + F(x′4) + F(x′6)。

- Introduce new caching layer on top of existing system. 在现有系统之上引入缓存层。
- Modify system to reveal more caching opportunities. 修改系统，发现更多可缓存的机会。
- Develop caching policy to decide what to cache. 制定策略，决定缓存哪些内容。

## (d) Precomputing & Deferring：预计算与延后

这两种方法在原表共用一行。P_rm ✓；P_rep —；P_ord ✓。

上图：x1、x3、x5 move forward (out of epoch)，即提前到 epoch 之外；留下 X2 → X4 → X6。
下图：x1、x5 move backward；x3 removed，即延后 x1、x5，并移除 x3；留下 X2 → X1 → X4 → X6 → X5。

条件：len(S_before) > len(S_after) OR F(x1,x2) > F(x2,x1)。

- Move tasks out of a sequence and use resources in other time. 把任务移出当前序列，使用其他时段的资源。
- Reorder tasks within a sequence and seek for better locality. 在序列内调整任务顺序，寻找更好的局部性。
- Precomputing speculates a task will be required in near future. 预计算假定不久后会需要该任务。
- Precomputing speculates future context. 预计算对未来上下文作出推测。
- Deferring expects the task will be shorter or not used at all. 延后处理期待该任务届时耗时更短，或根本不再需要。
- Deferring creates an opportunity to exploit future contextual advantages such as caching or batching. 延后处理为利用将来的上下文优势创造机会，例如缓存或批处理。

## (e) Relaxation：放宽要求

P_rm ✓；P_rep ✓；P_ord —。示意 X1 → X′2 → X3 → X′4 → X5 → X′6；X′2、X′4、X′6 标为 replaced with shorter task（以耗时更短的任务替换）。

条件：len(S_before) > len(S_after) OR F(xk) > F(x′k)。

- Compromises other properties such as accuracy, consistency or durability. 以准确性、一致性或持久性等其他性质为代价。
- Sampling is a common example of compromising accuracy. 采样是牺牲准确性的常见例子。

## (f) Contextualization：利用上下文

P_rm —；P_rep ✓；P_ord —。示意 X7 → X1 → X′2 → X3 → X′4 → X5 → X′6。collecting data（收集数据）指向 X7；better decision later（稍后作出更好的决策）指向 X′2、X′4、X′6。

条件：F(x2) + F(x4) + F(x6) > F(x7) + F(x′2) + F(x′4) + F(x′6)。

- Collect runtime context and make workload-specific decision. 收集运行时上下文，针对工作负载作决策。
- Analyzing runtime characteristics can be done off the critical path then no need to pay extra cost. 运行时特征分析可在关键路径之外进行，从而不必在关键路径上支付额外成本。

## (g) Hardware specialization：硬件专门化

P_rm —；P_rep ✓；P_ord —。示意 X1 → X2 → X3 → X7 → X′4 → X8 → X5 → X6，其中 X7 与 X8 是 X′4 两侧的窄任务框。execute on different hardware（在不同硬件上执行）指向 X′4；potential software overhead (X7, X8) 指两侧潜在软件开销。

条件：F(x4) > F(x7) + F(x′4) + F(x8)。不能漏去切换硬件的软件开销。

- Decide which tasks to execute on which hardware. 决定各任务在哪种硬件上执行。
- Tailored design for specific hardware. 针对具体硬件定制设计。

## (h) Layering：层次调整

P_rm ✓；P_rep ✓；P_ord ✓。原表分三种方式：

Bypassing（绕过）：len(S_before) > len(S_after)。示意跳过 X4，留下 X1 → X2 → X3 → X5 → X6。

- Skip existing layer and take a fast-path. 跳过现有层，采用快速路径。
- The most common strategy is kernel bypass. 最常见的策略是内核旁路。

Delayering（合并层）：len(S_before) > len(S_after) AND F(x1) + F(x2) > F(x7)。示意 X7 → X8 → X9，X9 标为 merged two tasks（合并两个任务）。

- Merge two tasks into one; singularity approach. 将两个任务合为一个；采用一体化方式。

Decoupling（解耦）：F(x2) > F(x2^1) + F(x2^2)。图注写 X2 and X4 are splitted into two subtasks，X4^1 is bypassed；即拆分 X2 与 X4，并绕过 X4 的第一个子任务。序列 X1 → X2^1 → X2^2 → X3 → X4^2 → X5 → X6。

- Split one task into several fine-grained tasks. 将一个任务拆成多个细粒度任务。
- Enable finer control and loosen dependencies. 支持更细的控制，放松依赖关系。
- Open more opportunities for other methodologies. 为其他优化方法创造更多机会。


该论文旨在为串行性能优化提供一个结构化的理论框架。其主要贡献包括：

1，定义了串行性能优化的三个基本原则。移除 (Removal)，替换 (Replacement)，重排 (Reordering)。

2，八种具体的优化方法论，并验证其完备性。参考上图

3，开发了一个名为 SysGPT 的 AI 模型，将该框架应用于实践，为开发者提供优化建议。
