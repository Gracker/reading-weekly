# 内存明明还有，进程却突然卡住了：Direct Reclaim 与 kswapd 的收债时刻

内存明明还有，进程却突然卡住了：Direct Reclaim 与 kswapd 的收债时刻
你的服务平时好好

你的服务平时好好的，某天下午突然集体抖动：malloc() 偶尔慢出几百毫秒，请求 P99 直接翻倍。看监控，内存并没有耗尽，free 里还躺着好几个 GB。

机器没坏，流量也没暴涨。真正发生的事情是：**后台负责回收内存的 kswapd 没跟上，你的业务线程被迫在分配路径上自己动手收债了。**

这就是 Direct Reclaim——Linux 内存管理里"延迟兑现"最狠的一次集中清算。

> 这个系列一直在讲：接口先返回，成本以后才兑现。而回收（reclaim）恰好相反——**平时谁都不急着还，等内存水位真正逼近红线时，正在分配的那个线程当场买单。**
>
**先给结论：本文按"内核为什么不立刻回收 → kswapd 如何按水位后台收债 → 什么情况下收债会落到业务线程头上（Direct Reclaim）→ 怎么观测和缓解"这条链展开。判断一次卡顿是不是回收引起的，先分清三层：当前水位在哪个区间、是后台还是前台在回收、回收扫描的是什么类型的页。**

本文聚焦：内存水位的三条线 · kswapd 的工作循环 · Direct Reclaim 的触发条件 · vmstat 里该看哪几个计数器 · 为什么"内存还有很多"不等于"分配很快" · 与前面几篇（Lazy Allocation、zram、free、TLB）的关系。

*** ** * ** ***

## 一、内核为什么从不立刻回收内存

**本章结论：回收是昂贵的、全局的、可能伤错人的操作，内核默认先攒着，把成本留给后台线程在便宜时刻摊薄。**

先建立一个直觉：内存里的页不是垃圾，大部分都是"有用的缓存"——Page Cache、slab、匿名页。回收意味着要做判断：

```text
这个页能回收吗？
  ├─ Page Cache 干净页 → 直接丢，下次重新读盘
  ├─ Page Cache 脏页   → 先回写磁盘，再丢
  ├─ 匿名页            → 先换出到 swap/zram
  └─ slab / 内核对象   → 走 shrinker 回调
```

每一步判断都要遍历 LRU 链表、试锁、可能触发 I/O。如果每次 malloc() 都顺手做回收，分配路径的延迟就完全不可控了。

所以内核的策略和整个系列一模一样：**能不做就不做，非做不可时才做，而且优先让别人（后台线程）做。**

| 机制 | 平时做什么 | 成本何时兑现 |
|---|---|---|
| Lazy Allocation（第①篇） | 只给虚拟地址 | 首次访问时的缺页中断 |
| free()（第⑥篇） | 还给分配器 | 分配器攒够后才还给内核 |
| 页回收（本篇） | 什么都不做，让水位自己涨 | 触线后 kswapd 或业务线程收债 |

回收对象的生命周期是：**被使用 → 进入 LRU → 变冷（inactive）→ 被扫描 → 被回写或换出 → 页框归还给 Buddy** 。前四步都在后台悄悄进行，只有最后一步才是"可用内存"真正变多的时刻。

## 二、kswapd：按水位线上班的后台收债员

**本章结论：kswapd 不主动干活，它由三条水位线驱动——低于 low 才醒来，回收到 high 才睡。**

每个 NUMA node 有一个 kswapd 内核线程（mm/vmscan.c 中的 kswapd()）。它的心智模型可以用三条水位线讲清：

```text
pages 充足
─────────────────── high   ← kswapd 回收到这里就睡
        回收目标区
─────────────────── low    ← 跌破这里唤醒 kswapd
        后台收债区
─────────────────── min
   ↑ 跌破这里，分配线程自己收债
        危险区（Direct Reclaim）
═══════════════════ 0
```

- **分配后剩余高于 low** ：什么都不做，alloc_pages() 走快路径直接返回。
- **跌破 low** ：分配本身仍然成功，但顺手唤醒 kswapd，让它在后台把水位推回 high。
- **跌破 min** ：快路径分配失败，当前线程进入慢路径——**自己执行回收** ，这就是 Direct Reclaim。

![](articles/a92/images/a92-001.png) *图1：水位在 low~min 之间时后台收债、业务无感知；跌破 min 后由分配线程亲自买单。*

查看当前水位（单位：页数，×4KB 得字节数）：

```bash
grep -A5 "Node 0" /proc/zoneinfo | \
  grep -E "min|low|high"
```

关键点是第二条：**唤醒 kswapd 不等于分配变慢** 。水位在 low 和 min 之间时，业务无感知——这正是内核想要的：收债发生在后台，账单不寄给正在干活的人。

| 水位区间 | 分配路径行为 | 谁在收债 | 业务是否感知 |
|---|---|---|---|
| 高于 low | 快路径直接返回 | 没人 | 无 |
| low ~ min | 分配成功，唤醒 kswapd | 后台线程 | 基本无 |
| 低于 min | 进入 Direct Reclaim | **分配线程自己** | **直接卡顿** |

## 三、Direct Reclaim：账单寄给了正在分配的人

**本章结论：当 kswapd 的回收速度追不上分配速度，水位跌破 min，正在调用 alloc_pages() 的线程会亲自执行页扫描和回收，把全局内存压力变成自己的延迟尖刺。**

Direct Reclaim 发生在 __alloc_pages_slowpath()（mm/page_alloc.c）里：快路径拿不到页，线程进入 __alloc_pages_direct_reclaim()，调用 try_to_free_pages()，进而进入 shrink_node() 做真正的 LRU 扫描。

```text
业务线程: alloc_pages()
    │
    ▼ 快路径（水位 ok）
  返回页框 ✅
    │
    ▼ 水位 < min，快路径失败
  __alloc_pages_slowpath()
    │
    ▼
  try_to_free_pages()     ← 业务线程开始收债
    │  扫描 LRU、试锁、
    │  可能等待回写 I/O
    ▼
  收到页 → 返回（晚了几十~几百 ms）
  收不到 → 可能走向 OOM
```

一次 Direct Reclaim 为什么慢，取决于它扫到了什么：

| 扫描到的页 | 回收代价 | 延迟量级 |
|---|---|---|
| 干净 Page Cache | 直接丢弃 | 微秒级 |
| 脏 Page Cache | 触发或等待回写 I/O | 毫秒级起 |
| 匿名页 | 换出到 swap/zram（第⑤篇） | 毫秒级，zram 也要付 CPU |
| slab 大对象 | 走 shrinker，视实现而定 | 不确定 |

![](articles/a92/images/a92-002.png) *图2：页框从使用中到归还 Buddy 的完整生命周期——只有归还成功，"可用内存"才真正变多。*

最要命的组合是：**水位跌破 min + 大量脏页 + 磁盘慢** 。此时 Direct Reclaim 不止要扫描，还要在 wait_on_page_writeback() 上等 I/O 完成——几百毫秒的卡顿就是这么来的。

还有一个隐蔽放大器：**多线程同时分配时，大家一起进 Direct Reclaim** 。本来就紧张的系统，所有业务线程同时停下手头工作去收债，形成"集体抖动"。

## 四、观测：先确认是谁在收债，再看债是什么

**本章结论：判断卡顿是否与回收有关，只需对照三个计数器：allocstall（前台收债次数）、pgscan/kswapd（后台扫描量）、pgsteal（实际回收量）。**

### 4.1 前台还是后台

```bash
# 每秒采样一次，看这三列
vmstat 1
# 关注列：
#   si/so   swap 换入/换出
# 更关键的计数器：
grep -E "allocstall|pgsteal" /proc/vmstat
grep -E "pgscan_kswapd|pgscan_direct" /proc/vmstat
```

| 计数器 | 含义 | 异常信号 |
|---|---|---|
| pgscan_kswapd | kswapd 扫描的页数 | 高但稳定 → 后台收债正常进行 |
| pgscan_direct | Direct Reclaim 扫描的页数 | **持续增长 → 业务线程在收债** |
| allocstall | 进入 Direct Reclaim 的次数 | **非零且增长 → 前台卡顿元凶** |
| pgsteal_* | 实际回收成功的页数 | pgscan 高而 pgsteal 低 → 扫描效率差，压力真实存在 |

经验判断：pgscan_direct 持续上涨 = 后台追不上，前台在买单。如果同时 pgsteal/pgscan 比值很低，说明页都很"难收"（脏页多、匿名页多），每一次收债都更贵。

### 4.2 债是什么类型

```bash
# 看 inactive/active 里匿名页和文件页的分布
grep -E "Inactive|Active|Dirty|Writeback" \
  /proc/meminfo
```

- Dirty / Writeback 高 + pgscan_direct 涨 → 收债卡在回写上，查磁盘。
- 匿名页 Inactive(anon) 占比大 + 有 swap → 收债在换出，查 zram/swap 延迟（接第⑤篇）。
- 文件页为主、Dirty 低 → 回收本身便宜，卡顿更可能来自扫描量大而非 I/O 等待。

### 4.3 常见缓解手段

| 手段 | 作用点 | 代价 |
|---|---|---|
| 调大 vm.min_free_kbytes | 抬高水位，给 kswapd 更多提前量 | 常驻预留更多内存 |
| 调大 watermark_scale_factor | 拉大 low~min 间距，更早唤醒 kswapd | 同上 |
| 降低 vm.swappiness | 少回收匿名页，倾向回收文件页 | 匿名页压力大时 OOM 更早 |
| 减少突发分配 | 削峰，避免多线程同时进慢路径 | 需要改业务 |
| cgroup 内存限额 | 把回收压力限制在容器内 | 限额内仍会 Direct Reclaim |

**没有免费的午餐：抬高水位换来的平滑，代价是常驻可用内存变少。** 这又是系列的同一笔账——只是把"何时付"换成了"付多少预留"。

## 五、把前几篇串起来：一笔延迟的账，最后在收债时刻结清

**本章结论：前面每一篇推迟的成本，最终都可能汇聚到页回收这条路上；Direct Reclaim 是这些延迟成本的集中清算点。**

| 篇 | 当时推迟了什么 | 收债时刻如何兑现 |
|---|---|---|
| ① malloc() | 物理页分配 | 缺页中断需要页框，水位低就得先回收 |
| ⑤ zram | 物理内存压力 | 收债时匿名页压缩换出，付出 CPU 与延迟 |
| ⑥ free() | 物理页归还内核 | 分配器不还，水位照样涨，回收照样来 |
| ⑧ unlink() | 磁盘块回收 | 删掉的文件页仍是脏页，收债时还得回写 |
| ⑨ close() | 持久化提交 | 没收的脏页让 Direct Reclaim 更慢 |
| 深水区① RCU | 旧对象释放 | Grace Period 未结束，slab 也收不动 |

一条完整的链路：**分配先爽快（①）→ 释放不还内核（⑥）→ 缓存和脏页堆积（③④⑧⑨）→ 水位跌破 min → 某个倒霉线程在 alloc_pages() 里当场收债。**

**全文方法总结：先分清"谁在收债"（kswapd 还是业务线程），再看"债是什么"（干净页、脏页还是匿名页），最后决定是抬高水位、削峰，还是去修上游的堆积。** 今天就可以做的第一步：在机器上跑 grep -E "allocstall|pgscan_direct" /proc/vmstat，隔一分钟再看一次——如果这两个数字在涨，说明你的业务线程正在替内核收债。

## 系列回顾

| 篇 | 标题 | 核心反直觉点 |
|---|---|---|
| ① | 你以为 malloc 分配了内存，操作系统其实在糊弄你^\[1\]^ malloc() | 先给虚拟地址，物理页以后才兑现 |
| ② | fork() 之后内存翻倍了？一文搞懂 Linux 写时复制 fork() | 返回了，但复制还没发生 |
| ③ | write() 返回成功，数据却还没落盘^\[2\]^ | 数据先进入 Page Cache，落盘发生在以后 |
| ④ | 你读 1MB，内核已把 2MB 悄悄取回来了^\[3\]^ | 内核会提前准备读路径，把 I/O 放到更便宜的时刻 |
| ⑤ | 用内存做的"磁盘"：zram 的身份游戏^\[4\]^ | 先压缩冷页，购买更多不必立刻 OOM 的时间 |
| ⑥ | free() 已经调用了，进程内存为什么一 MB 都没降？^\[5\]^ free() | 先归还分配器，物理页以后才可能归还内核 |
| ⑦ | send() 返回成功，为什么对方可能一个字节都没收到？^\[6\]^ send() | 先把数据交给本地内核，真正网络交付以后才继续兑现 |
| ⑧ | unlink() 成功了，磁盘空间为什么还没回来？^\[7\]^ unlink() | 先删掉名字，真正空间回收要等最后一个引用消失 |
| ⑨ | close() 都返回了，为什么还不能保证数据安全？^\[8\]^ close() | 先释放 FD，真正的数据安全还要等持久化提交 |
| 深水区 1 | RCU：读者零开销，写者延迟释放^\[9\]^ | 更新先完成，旧对象回收等 Grace Period |
| 深水区 2 | 内存明明还有，进程却突然卡住了（本文） | 平时不收债，跌破水位由分配线程当场买单 |

## 源码与文档参考

| 类别 | 机制 / 符号 | 参考源码或文档 | 用途 |
|---|---|---|---|
| Linux mainline | 三条水位线与唤醒逻辑 | mm/page_alloc.c^\[10\]^（zone_watermark_fast() / __alloc_pages_slowpath()） | 支撑水位区间与快/慢路径的划分 |
| Linux mainline | kswapd() 主循环 | mm/vmscan.c^\[11\]^ | 支撑后台收债"跌破 low 醒来、到 high 睡"的描述 |
| Linux mainline | try_to_free_pages() / shrink_node() | mm/vmscan.c^\[12\]^ | 支撑 Direct Reclaim 的扫描与回收路径 |
| Linux 文档 | 水位调节参数 | Documentation/admin-guide/sysctl/vm.rst^\[13\]^ | 支撑 min_free_kbytes、watermark_scale_factor、swappiness 的语义 |
| man-pages | proc(5) 的 /proc/vmstat | man7.org proc_vmstat^\[14\]^ | 支撑 allocstall、pgscan_*、pgsteal_* 计数器含义 |

### 引用链接

[10]mm/page_alloc.c: *https://elixir.bootlin.com/linux/latest/source/mm/page_alloc.c*

[11]mm/vmscan.c: *https://elixir.bootlin.com/linux/latest/source/mm/vmscan.c*

[12]mm/vmscan.c: *https://elixir.bootlin.com/linux/latest/source/mm/vmscan.c*

[13]Documentation/admin-guide/sysctl/vm.rst: *https://www.kernel.org/doc/html/latest/admin-guide/sysctl/vm.html*

[14]man7.org proc_vmstat: *https://man7.org/linux/man-pages/man5/proc_vmstat.5.html*
