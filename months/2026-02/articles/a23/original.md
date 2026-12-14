# 荣耀在MGLRU内存回收上的发力或恰到好处


MGLRU在社区已经存在一段时间了，作为比传统active/inactive LRU更加先进的回收算法，在Android领域的应用也逐步兴起，但是直接用还是有很多问题需要解决。关于MGLRU的更多细节，可以阅读笔者之前的《[Multi-generational LRU(MGLRU)算法和实现分析](https://mp.weixin.qq.com/s?__biz=Mzk0NzcwMTUwNQ%3D%3D&mid=2247484649&idx=1&sn=629e8a9f5e05366b23feb9c25c93519a)》。

荣耀wangzicheng这次针对5月4-6日即将在克罗地亚举行的LSF/MM/BPF峰会的投稿可以说恰到好处

（该峰会是Linux社区在存储、内存领域、BPF领域最重要、没有之一的峰会，也是未来1-2年社区在这些方向的风向标和编码方向）。

荣耀在投稿中提出了4个问题：

https://lore.kernel.org/linux-mm/CAGsJ_4zatnuLkCJyDe_o_yXmhngpc54kV6b7M3tu6JyvF-ZxDw@mail.gmail.com/

笔者早上起床针对这4个问题进行回复，并增加了第5个问题，记录如下：

### Q1: anon/file imbalance and drop in available memory

### 问题描述（荣耀）：
- 在 Android 上，MGLRU 存在匿名页（anon）和文件页（file）分布不均衡的问题：
  - 匿名页集中在最年轻的 2 个 generation；
  - 文件页分散在多个 generation，且被过度回收；
- 调整`swappiness`和`ANON_ONLY`并不能完全解决；
- 实测在 16GB 设备上，MGLRU 可用内存比传统 LRU 少约 1GB。
- 当前 workaround：Android 用户空间进行 memcg aging（厂商特定方案）。

### Barry Song 回复：
- MGLRU 设计上，当文件和匿名页的 generation 差距≥2 时会同步进展，因此即使`swappiness`很高，也难像传统 LRU 那样积极回收匿名页；
- 可行的 workaround：强制把老的文件 folio 升代，但可能导致文件页在稍年轻代聚集问题；
- 提出思路：anon 和 file 的 generation 是否可以在一定程度上独立进展。

---

### Q2: Hard to control reclaim amount and stopping conditions (memcg)

### 问题描述（荣耀）：
- 在 memcg 回收时，难以控制目标回收量，可能超过预期；
- `kswapd`即使水位线已满足仍继续回收（例如满足高阶或 memcg 分配）；
- `try_to_free_mem_cgroup_pages()`缺乏清晰的 abort 语义；
- 当前 workaround：OEM hook 提前退出或绕过回收。

### Barry Song 回复：
- 高阶页分配（high-order）有趣：vmscan 有时为满足高阶分配而过度回收，甚至回收很多零阶页；
- 高阶页可能已经存在，但回收不能及时释放；
- 指出这是 mem reclaim 的一个系统性问题。

---

### Q3: High reclaim cost and long uninterruptible sleep on lower-end devices

### 问题描述（荣耀）：
- 在低端设备上，回收成本和延迟难以控制；
- `throttle_direct_reclaim`会让任务等待 kswapd，而不是直接回收；
- 多 memcg 的目标 generation 可能可回收页很少，CPU 扫描效率低；
- 观察到任务在`try_to_free_pages()`中处于不可中断睡眠；
- 没有找到有效的解决方法。

### Barry Song 回复：
- 问是否已定位具体代码行，确认 direct reclaim 进入不可中断睡眠的原因（是锁等待还是其他原因）；
- 表示需要深入分析。

---

### Q4: Lack of global hot/cold + priority view with per-app memcg

### 问题描述（荣耀）：
- Android 使用 per-app memcg 模型 + 前台/后台等级控制资源；
- root reclaim 缺乏跨 memcg 的 hot/cold 和优先级视图；
- 前台应用的文件页可能频繁被回收并重新加载，导致明显延迟；
- 当前 workaround：使用 hook 跳过前台应用回收。

### Barry Song 回复：
- 指出 LRU 缺少用户上下文信息（哪应用在前台、后台及停留时长）；
- 强调这不仅是 MGLRU 的问题，传统 active/inactive LRU 也可能遇到类似问题。

---

## Q5，Barry 新增

**Q5: Readahead folios in youngest generation描述（Barry）：**
- MGLRU 将 readahead 页（预读页）放入最年轻的 generation；
- 例如，访问地址 5 时，预读地址 1–16，16 个 folio 都被放到最年轻代；
- 大量未使用的 readahead folio 占据活跃 slot，影响回收性能；
- 解决思路：只将实际访问的页（地址 5）标记为 active，其他页延迟激活。

表格总结：

![img_001.png](images/img_001.png)

> 原图转写：
> 原图为四列五行表，无脚注：
>
> | 问题 | 问题描述 | 当前 workaround | Barry 回复 / 建议 |
> |---|---|---|---|
> | Q1 | Anon/file imbalance，匿名页集中在年轻代，文件页分散且过度回收 | Android 用户空间 memcg aging（厂商特定） | 设计上 MGLRU 文件/匿名页同步进展导致问题；可尝试让 anon/file generation 部分独立进展 |
> | Q2 | 难以控制 memcg 回收量，可能超出目标；abort 语义不清晰 | OEM hooks 提前退出/绕过回收 | 高阶页分配可能导致过度回收；需考虑更明确的回收控制机制 |
> | Q3 | 低端设备回收成本高，CPU 扫描效率低，任务进入不可中断睡眠 | 无有效方案 | 需定位 direct reclaim 进入不可中断睡眠的具体原因（锁等待或其他） |
> | Q4 | 缺乏跨 memcg 的 global hot/cold 和优先级视图；前台应用文件页频繁被回收 | Hook 跳过前台应用回收 | LRU 缺少用户上下文信息；不仅是 MGLRU 问题，active/inactive LRU 也会遇到 |
> | Q5 (Barry 新增) | Readahead 页全部放入年轻代，未使用页占据活跃 slot，影响回收 | 尚未通用解决 | 建议只将实际访问页标记 active，其余页延迟激活以提升回收性能 |

Google Android kernel的老大Suren回复wangzicheng表示希望共同合作解决这些问题的强烈意愿。

最后，荣耀在Linux社区的进取态度值得欣赏。在Linux内核领域的进取没有什么终南捷径，只能一点点踏实去攻克。任何虚无飘渺的概念堆积、预测Linux内核未来的宏大叙事，都毫无意义。因为内核只相信一点一滴地深入撸代码真实解决问题并最终形成社区共识！我们更加不需要堆砌patch的数量，只有一步一个脚印做，让每个脚印都闪闪发光、天日可见、人神共赏，才是立足之道，也是真正的踏实，哪怕只走了10步，也比胡乱堆砌的1000步强。
