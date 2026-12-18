# JDK 27 G1/Parallel/Serial GC 变更

OpenJDK 28 发布在即，我想是时候再谈一次 HotSpot 虚拟机中 OpenJDK 的 stop-the-world 收集器的有趣变更了。

JDK 27 中 GC 子组件已解决/已关闭变更的完整列表在[这里](https://bugs.openjdk.org/issues/?jql=project%20%3D%20JDK%20AND%20status%20%3D%20Resolved%20AND%20fixVersion%20%3D%20%2227%22%20AND%20component%20%3D%20hotspot%20AND%20Subcomponent%20%3D%20gc%20ORDER%20BY%20summary%20ASC%2C%20status%20DESC)，总计约 350 项变更。

这个原始数量与上一个版本相当；和那时类似，这些数字可能略有虚高，因为 GC 代码中有相当不寻常数量的重构与清理。其中特别的一处，是把我们用来表示跨线程共享变量的惯用法，从使用 `volatile` 并在其上调用相应的 `AtomicAccess` 方法，替换为使用 [JDK-8367013](https://bugs.openjdk.org/browse/JDK-8367013) 引入的 `Atomic<T>`，让这些用法更明确。其他值得注意的重构还包括 G1 状态机清理（其中有一些[非常非常旧](https://bugs.openjdk.org/browse/JDK-8080226)的清理）以及其他代码改进。这些大约占全部变更的一半。

大约另外 35% 的变更涉及缺陷修复以及通用的正确性和健壮性改进。剩下部分则是 HotSpot 的 STW 收集器的新增或实质性修订的行为与特性——这正是本文接下来要深入探讨的部分 :)

这些变更中还夹杂着为 [JEP 401：值对象（预览）](https://openjdk.org/jeps/401)所做的基础设施工作，比如为值对象适配对象迭代器和立即回收。

## G1 GC

本次发布中影响最大的变更大概是 [JEP 523：让 G1 在所有环境中成为默认垃圾收集器](https://openjdk.org/jeps/523)。如果命令行上没有显式指定任何垃圾收集算法，G1 现在是默认收集器。没有例外，任何情况下默认都不再是 Serial GC（除非你的 OpenJDK 发行版不包含 G1）。我们认为 G1 很符合默认收集器的定位，而根据晦涩的环境条件去选择别的东西，负担多于好处。吞吐量、内存占用和延迟特性一直在逐步逼近 Serial GC，尤其是在过去几个发布版本中，所以我们觉得是时候切换开关了。

如果你观察到明显的差异，仍可以用 `-XX:+UseSerialGC` 选项选择 Serial GC，以获得纯粹、未变的 Serial GC。显然在某些情况下，针对你的应用画像，Serial GC 是更好的选择——G1 并非在所有地方都是最好的，但我们认为它肯定是最适合作为起点的。

除了这项变更之外，还有几项其他变更：

-   G1 不再在 Full GC 之后依据（任意的）`-XX:MinHeapFreeRatio` 和 `-XX:MaxHeapFreeRatio` 百分比来调整堆大小，也就是说，它们的默认值已被设定为不影响常规的、基于其他启发式的尺寸调整（例如垃圾收集器 CPU 使用量相对于应用 CPU 使用量的比例）。[JDK-8238686](https://bugs.openjdk.org/browse/JDK-8238686) 将它们的默认值分别设为 `0` 和 `100` 百分比，此前分别为 `40` 和 `70`。

    原来的默认值导致这一启发式与诸如基于 CPU 使用量的其他启发式相互冲突，造成不必要的 Java 堆大小修改；当一次全堆垃圾收集缩小了堆，而其他启发式几乎立刻又撤销这些改动时，就会引发性能问题。

    除此之外，这些标志的功能保持不变。

-   并发标记的自适应启动得到改进，对不利条件更具抵抗力，这些条件此前会导致不必要的持续并发工作（[JDK-8379846](https://bugs.openjdk.org/browse/JDK-8379846)、[JDK-8381006](https://bugs.openjdk.org/browse/JDK-8381006)）。

-   此前，实际上可以被回收的巨型对象会被弱引用（例如 `java.lang.ref.Reference` 实例）无意中保持存活，已由 [JDK-8378331](https://bugs.openjdk.org/browse/JDK-8378331) 和 [JDK-8378336](https://bugs.openjdk.org/browse/JDK-8378336) 修复。

-   较小的可观察变化包括：G1 Cleanup 暂停不再更新 `MemoryPoolMXBean.getCollectionUsage()`，因为它们不改变 Java 堆，见 [JDK-8386332](https://bugs.openjdk.org/browse/JDK-8386332)。[JDK-8373894](https://bugs.openjdk.org/browse/JDK-8373894)：此前找不到足够空间进行拷贝的垃圾收集未计入垃圾收集器 CPU 使用量，将这类收集计入后可改善堆大小决策。

## Parallel GC

Parallel GC 有一些值得注意的缺陷修复，可能提升性能：

-   自适应晋升阈值决定一个对象可以在年轻代中停留多少次年轻代收集。此前，该阈值往往只增不减，极少下降。这意味着持续偏高的阈值会让较老的对象占据大部分幸存者空间，空间填满时迫使较年轻的对象提前晋升。借助 [JDK-8380590](https://bugs.openjdk.org/browse/JDK-8380590)，该阈值也可以下降，让存活更久的对象更早晋升，同时把很可能很快死亡的较年轻对象保留在年轻代中。

-   Parallel GC 现在能正确扩展 Java 堆：当反复的大分配导致数千次 Full GC，而尽管有足够余量 Java 堆却未增长时，见 [JDK-8377561](https://bugs.openjdk.org/browse/JDK-8377561)。

## Serial GC

没有值得注意的 Serial GC 专属变更——除了在某些情况下不再是默认收集器。

## 所有收集器

所有收集器都有一些有趣的变更：

-   TLAB 尺寸调整现在能更好地处理创建大量短生命周期、少量分配线程的应用。这避免把 TLAB 设得过大而浪费大量空间，从而增加收集次数，见 [JDK-8381834](https://bugs.openjdk.org/browse/JDK-8381834)。

-   [JDK-8372348](https://bugs.openjdk.org/browse/JDK-8372348) 改进了字符串去重日志和 JFR 事件。日志增加了“new unknown”字符串，并给出更有意义的汇总字节数。

## 下一步

我们的重点仍放在自动堆大小调整上，改进对内存管理各个方面的控制，让 G1 能更智能地响应外部条件和用户意图。

## 感谢……

……照例感谢每一位为又一个 JDK 发布做出贡献的人。最后，随着一些重大重构（`Atomic<T>`）完成，可以有更多时间处理其他事项。期待在下一个——或许更大的——发布中与你相见 :)

_Thomas_
