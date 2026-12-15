阅读边界（本书编者，AI 辅助）

Treiber Stack 的单次成功入栈只更新有限指针，但并发竞争时 CAS 循环可能反复失败；文中的 O(1) 不能理解为每个线程都获得固定时间上限或 wait-free 保证。

LSE 的「约 3 倍」是原作者对特定高竞争比较的表述，不能换算成整台设备或应用的性能提升。mMessages 的变化要放在启用新队列实现的条件下理解；原文随后也列出关闭兼容性开关的方式。测试框架最低版本与兼容开关属于当时版本建议，未在设备上执行验证。


### 封面转写与补译（本书编者，AI 辅助）

封面写有「Android 17 重写了 MessageQueue」「二十年来第一次：从 synchronized 到 Lock-Free」「锁等待导致的实测丢帧」「新架构的消息投递复 度」「ARMv8.1 LSE 下 CAS 提速」。其中「复」与「度」之间的字形无法辨认，保留空缺，不补成已核文字；三个色块中未见可读数值。

左侧为 `synchronized / mMessages / BEFORE`；中间为 `Treiber Stack / CAS push O(1)`；右侧为 `Min-Heap / Looper only`；下方为 `DeliQueue AFTER`。底部为 `SDK 37 | DeliQueue | Treiber Stack + Min-Heap`，署名「掘金技术社区 @ 黄林晴」。BEFORE、AFTER 分别意为「改造前」「改造后」；Lock-Free 指无锁，CAS push 指以比较并交换操作入栈，Min-Heap 指最小堆，Looper only 指仅由 Looper 使用。synchronized 和 mMessages 保留为代码标识符；Treiber Stack 是算法名称，LSE 是 ARM 原子指令扩展。O(1) 的并发限制见上文编注。

本书保留原页面实际引用的 1080×720、q75 WebP；它是页面展示版本，不冒称上传原始 PNG。未取得上传原件，不能证明上述缺字来自压缩还是原设计。原图无另行可读数值，正文的性能表仍须按自身测试口径阅读。
