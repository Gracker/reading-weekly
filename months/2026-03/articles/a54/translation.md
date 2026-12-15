# 深入 Android 17 的无锁 MessageQueue

> 本书编者借助 AI 翻译。

2026 年 2 月 17 日

![页首图](images/a54-001.png)

<!-- editor-image-text-start 1 -->

**本书编者原图转写与补译（AI 辅助，图 1）**

原图为无文字的示意插画，中心使用 `{ }` 图标。

<!-- editor-image-text-end 1 -->


在 Android 17 中，目标 SDK 为 37 或更高版本的应用将使用新版 MessageQueue。新实现采用无锁设计，能提高性能、减少丢帧，但通过反射访问 MessageQueue 私有字段和方法的代码可能会失效。有关行为变化和减轻影响的办法，请参阅 [MessageQueue 行为变更文档](http://developer.android.com/about/versions/17/changes/messagequeue)。这篇技术文章会介绍 MessageQueue 的架构调整，以及如何用 Perfetto 分析锁争用。

每个 Android 应用的 UI 线程都由 [Looper](https://developer.android.com/reference/android/os/Looper) 驱动。它从 [MessageQueue](https://developer.android.com/reference/android/os/MessageQueue) 里取出工作，交给 [Handler](https://developer.android.com/reference/android/os/Handler)，然后重复这个过程。过去二十年里，MessageQueue 一直用一把监视器锁（即一个 synchronized 代码块）保护自身状态。

Android 17 对这个组件做了一项重大更新，引入了名为 DeliQueue 的无锁实现。

我们会解释锁怎样影响 UI 性能，如何用 Perfetto 分析这些问题，以及为了改善 Android 主线程性能，我们具体用了哪些算法和优化手段。

## 锁争用和优先级反转

旧版 MessageQueue 是一个用单把锁保护的优先队列。如果主线程维护队列时，后台线程正在投递消息，后台线程就会阻塞主线程。

两个或更多线程争相独占同一把锁，这就是锁争用。它可能引起优先级反转，导致 UI 卡顿等性能问题。

当高优先级线程（如 UI 线程）不得不等低优先级线程时，就可能发生优先级反转。来看一个例子。

1. 低优先级后台线程获取 MessageQueue 的锁，准备投递工作结果。

2. 中优先级线程进入可运行状态，内核调度器给它分配 CPU 时间，抢占了低优先级线程。

3. 高优先级 UI 线程完成当前任务，试图从队列读取消息，却因为低优先级线程持有锁而受阻。

低优先级线程挡住了 UI 线程，中优先级的工作让它等得更久。

![优先级反转](images/a54-002.png)

<!-- editor-image-text-start 2 -->

**本书编者原图转写与补译（AI 辅助，图 2）**

### 一、标题、坐标及层级标签
- 左上标题：**优先级**（Priority）。
- 左侧从上到下：
  - **高**（High）
  - **中**（Medium）
  - **低**（Low）
- 底部横轴：**时间**（Time）。横轴为一条向右的箭头，无刻度、数字或单位。

### 二、图中内容：从左到右逐项转写
1. **低优先级行**
   - 蓝色矩形内：**任务 L**（Task L）。
   - 其右侧相接的粉色矩形内：一个锁与钥匙图标。
   - 上方文字：**L 加锁**（L locks）。

2. **高优先级行**
   - 淡黄色矩形内：**任务 H**（Task H）。
   - 上方两行文字：**H 尝试获取锁，／但被 L 阻塞**（H tries to take lock, / but blocked by L）。

3. **低优先级行中部**
   - 一个粉色矩形，内部无文字或图标。

4. **中优先级行**
   - 淡绿色矩形内：**任务 M**（Task M）。
   - 上方文字：**M 中断 L，延迟 H**（M interrupts L, delaying H）。

5. **低优先级行右部**
   - 粉色矩形内：一个闭合锁图标。
   - 上方文字：**L 释放锁**（L releases）。

6. **高优先级行右部**
   - 上方文字：**H 解除阻塞**（H is unblocked）。
   - 矩形左侧粉色区内：一个锁与钥匙图标。
   - 与其相接的右侧淡黄色区内：**任务 H**（Task H）。

<!-- editor-image-text-end 2 -->


## 用 Perfetto 分析争用

可以用 [Perfetto](https://perfetto.dev/) 诊断这类问题。在标准跟踪记录中，被监视器锁阻塞的线程会进入睡眠状态。Perfetto 会显示一个时间片，标出持锁的线程。

查询跟踪数据时，找名称以「monitor contention with …」开头的时间片。后面跟着持锁线程的名称，以及获得锁的代码位置。

### 案例：桌面启动器卡顿

举个例子。用户在 Pixel 手机上用相机应用拍完照，立刻回到桌面，遇到了卡顿。我们来分析这次跟踪记录。下方的 Perfetto 截图展示了错过一帧之前发生的事件。

![Launcher跟踪](images/a54-003.png)

<!-- editor-image-text-start 3 -->

**本书编者原图转写与补译（AI 辅助，图 3）**

### 二、顶部时间标尺及工具区

#### 左上角数值
- `4d07:32:17 +`
- `564 544 595`

#### 工具区
- **Pinned tracks**：固定的轨道。
- 可见排序/排列、筛选、下拉及更多菜单图标，无其他可读文字。

#### 时间标尺
从左到右可见：

| 时间 | 下方数值 |
|---|---|
| `09:12:53` | `420 000 000` |
| `09:12:53` | `425 000 000` |
| `09:12:53` | `430 000 000` |
| `09:12:53` | `435 000 000` |
| `09:12:53` | `440 000 000` |
| `09:12:53` | `445 000 000` |
| `09:12:53` | `450 000 000` |

这些下方数值旁未见单位标注。

右上角测量括线标注：
- `3ms 562us 948ns`：3 毫秒 562 微秒 948 纳秒。

### 三、时间轴轨道与事件

#### 轨道名称
1. **Expected Timeline**：预期时间线。
2. **Actual Timeline**：实际时间线。
3. `s.nexusl...cher 18967`，后有 **main thread**：主线程。
4. `s.nexusl...cher 18967`，后有 **main thread**：主线程。

后两项左端受到图像边缘裁切，名称中间还存在界面省略号，不能据此补全。

#### 预期时间线中的绿色条
按可见位置：
- 上层：`53765281`
- 下层左侧：`53765245`
- 下层右侧：`53765317`

#### 实际时间线中的条
- 左侧绿色条：`53765281`
- 右侧粉红色、黑色边框选中条：`53765317`

#### 第一条主线程轨道
从左向右可见：
- **Running**：运行中。
- `R...`：文字已被界面省略，不能完整翻译。
- 若干无文字窄条。
- **Runnable**：可运行。
- `Runni...`：文字已被界面省略。
- 若干无文字窄条。

#### 第二条主线程轨道及嵌套事件

左侧事件簇中可见：
- `android.v...`
- `Choreogra...`
- `anim...`
- `tr...`
- `d...`
- `p`

以上均为短标签或界面截短文字，无法完整转写其原词；代码式标签保留原样。

中间两条长事件：
- `monitor contention with owner BackgroundExecutor (18983) at boolean android.os.MessageQueue.enqueueMessageLegacy(android...`
  - 中译：与所有者 `BackgroundExecutor (18983)` 发生监视器争用，位置为 `boolean android.os.MessageQueue.enqueueMessageLegacy(android...`
  - 末尾为界面截断，源码式方法签名不补全。
- `Lock contention on a monitor lock (owner tid: 18983)`
  - 中译：监视器锁上的锁争用（所有者线程 ID：`18983`）。

右侧事件簇中可见：
- `android.view...`
- `Choreographer...`
- `Chore...`
- `an...`
- `t...`
- `d`
- `p`

这些事件名存在界面省略，不能完整翻译或补全。

#### 可见连线
左右事件簇下方均可见细线，以及青色、粉色的尖角/箭头形标记；中间长条与右侧事件区域在画面上相邻。这里只记录可见形状，不据此推断调用关系或流向。

### 四、当前选择区域

- **Current Selection**：当前选择。
- **Slice 53765317**：切片 `53765317`。
- 同一横行最右端仅露出一个 `C`，其后内容被图像右边缘裁切，无法转写完整标题。

### 五、详情表

**Details**：详情。

| 字段（中文） | 可见值 |
|---|---|
| Name（名称） | `53765317` |
| Category（类别） | `N/A`：不适用 |
| Start time（开始时间） | `09:12:53.449 461 527` |
| Absolute Time（绝对时间） | `2025-04-23T02:21:57.074096927` |
| Duration（持续时间） | `3ms 562us 948ns`，即 3 毫秒 562 微秒 948 纳秒 |
| Process（进程） | `com.google.android.apps.nexuslauncher [18967]` |
| User ID（用户 ID） | `10234` |
| Package name（软件包名称） | `com.google.android.apps.nexuslauncher` |
| Version code（版本代码） | `907` |

表格在图像底部结束，是否还有后续字段不可见。

### 六、后续流表

**Following Flows**：后续流。

| Slice（切片） | Delay（延迟） | 右侧列 |
|---|---|---|
| `53765388`，后有斜向右上链接图标 | `6ms 268us 188ns`，即 6 毫秒 268 微秒 188 纳秒 | `NULL (NULL)`：空值（空值） |

右侧列标题仅可见开头 `Th`，其余被图像右边缘裁切，无法确定完整标题。

### 七、参数表

**Arguments**：参数。

| 字段（中文） | 可见值 |
|---|---|
| Surface frame token（表面帧令牌） | `53765317` |
| Display frame token（显示帧令牌） | `53765388` |
| Layer name（图层名称） | `TX - com.google.android.apps.nexuslauncher/com.google.android.apps.nexuslauncher.NexusLau`，其后被图像右边缘裁切 |
| Present type（呈现类型） | `Late Present`：延迟呈现 |

各字段名后可见小型下拉三角图标。

原图的轨道名和右侧、底部字段存在界面省略及固有裁切，未补写不可见字段。选中帧持续时间 3ms 562us 948ns，不应直接当作正文所述锁阻塞时长。

<!-- editor-image-text-end 3 -->


**症状**　桌面启动器的主线程错过了这一帧的截止时间。它被阻塞了 18 ms，超过了 60 Hz 渲染要求的 16 ms 时限。

**诊断**　Perfetto 显示，主线程在等 MessageQueue 的锁。持锁的是名为 BackgroundExecutor 的线程。

**根因**　BackgroundExecutor 以 [Process.THREAD_PRIORITY_BACKGROUND](https://developer.android.com/reference/android/os/Process#THREAD_PRIORITY_BACKGROUND) 运行，优先级很低。当时它在处理一项并不紧急的任务，检查[应用使用时限](https://www.android.com/digital-wellbeing/)。与此同时，一些中优先级线程在占用 CPU 时间处理相机数据。操作系统调度器抢占了 BackgroundExecutor，让相机线程运行。

于是，相机工作线程（中优先级）迟迟不让桌面启动器的后台线程（低优先级）获得机会释放锁，间接阻塞了启动器的 UI 线程（高优先级）。

### 用 PerfettoSQL 查询跟踪记录

用 [PerfettoSQL](https://perfetto.dev/docs/analysis/perfetto-sql-getting-started) 可以在[跟踪数据中查询](https://perfetto.dev/docs/analysis/batch-trace-processor)特定模式。如果你手头有大量来自用户设备或测试的跟踪记录，想找出其中能说明某个问题的几份，这个方法很有用。

例如，下面的查询用来查找与丢帧（卡顿）同时出现的 MessageQueue 争用。

```sql
INCLUDE PERFETTO MODULE android.monitor_contention;
INCLUDE PERFETTO MODULE android.frames.jank_type;

SELECT
  process_name,
  -- Convert duration from nanoseconds to milliseconds
  SUM(dur) / 1000000 AS sum_dur_ms,
  COUNT(*) AS count_contention
FROM android_monitor_contention
WHERE is_blocked_thread_main
AND short_blocked_method LIKE "%MessageQueue%"
-- Only look at app processes that had jank
AND upid IN (
  SELECT DISTINCT(upid)
  FROM actual_frame_timeline_slice
  WHERE android_is_app_jank_type(jank_type) = TRUE
)
GROUP BY process_name
ORDER BY SUM(dur) DESC;
```

下面的例子更复杂。我们把多张表里的跟踪数据连接起来，找出应用启动期间发生的 MessageQueue 争用。

```sql
INCLUDE PERFETTO MODULE android.monitor_contention;
INCLUDE PERFETTO MODULE android.startup.startups;

-- Join package and process information for startups
DROP VIEW IF EXISTS startups;
CREATE VIEW startups AS
SELECT startup_id, ts, dur, upid
FROM android_startups
JOIN android_startup_processes USING(startup_id);
-- Intersect monitor contention with startups in the same process.
DROP TABLE IF EXISTS monitor_contention_during_startup;
CREATE VIRTUAL TABLE monitor_contention_during_startup
USING SPAN_JOIN(android_monitor_contention PARTITIONED upid, startups PARTITIONED upid);

SELECT
  process_name,
  SUM(dur) / 1000000 AS sum_dur_ms,
  COUNT(*) AS count_contention
FROM monitor_contention_during_startup
WHERE is_blocked_thread_main
AND short_blocked_method LIKE "%MessageQueue%"
GROUP BY process_name
ORDER BY SUM(dur) DESC;
```

还可以让自己喜欢的大语言模型写 PerfettoSQL 查询，寻找其他模式。

在 Google，我们用 [BigTrace](https://perfetto.dev/docs/deployment/deploying-bigtrace-on-a-single-machine) 对数百万份跟踪记录运行 PerfettoSQL 查询。结果证实，我们偶然观察到的现象其实是个系统性问题。数据表明，MessageQueue 锁争用影响了整个生态中的用户，确实有必要从根本上改变架构。

## 用无锁并发解决问题

我们实现了一种无锁数据结构，用原子内存操作取代排他锁，同步对共享状态的访问，解决 MessageQueue 的争用问题。如果不管其他线程如何调度，总有至少一个线程能够继续推进，就称这种数据结构或算法为无锁。这个性质通常很难实现，[对大多数代码来说也不值得追求](https://abseil.io/docs/cpp/atomic_danger)。

### 原子操作原语

无锁软件往往依赖硬件提供的原子读改写原语。

较早几代的 ARM64 CPU 用链接加载／条件存储（LL/SC）循环实现原子操作。CPU 载入一个值，标记对应地址。如果另一个线程写了这个地址，存储就会失败，循环随即重试。线程可以不断尝试直至成功，无须等另一个线程，所以这个操作是无锁的。

```asm
ARM64 LL/SC loop example
retry:
    ldxr    x0, [x1]        // Load exclusive from address x1 to x0
    add     x0, x0, #1      // Increment value by 1
    stxr    w2, x0, [x1]    // Store exclusive.
                            // w2 gets 0 on success, 1 on failure
    cbnz    w2, retry       // If w2 is non-zero (failed), branch to retr
```

([在 Compiler Explorer 中查看](https://godbolt.org/z/GPs9GeGhG))

较新的 ARM 架构（ARMv8.1）支持大系统扩展（LSE），其中有比较并交换（CAS）、加载并相加（下方演示）等指令。在 Android 17 中，我们让 Android 运行时（ART）编译器能够检测硬件是否支持 LSE，并生成优化后的指令。

```asm
/ ARMv8.1 LSE atomic example
ldadd   x0, x1, [x2]    // Atomic load-add.
                        // Faster, no loop required.
```

在我们的基准测试中，争用激烈时，使用 CAS 的代码速度约为 LL/SC 版本的 3 倍。

Java 通过 [java.util.concurrent.atomic](https://developer.android.com/reference/java/util/concurrent/atomic/package-summary) 提供原子操作原语，底层依赖上述指令和其他专门的 CPU 指令。

## DeliQueue 的数据结构

为了消除 MessageQueue 的锁争用，工程师们设计了一种叫 DeliQueue 的新数据结构，把插入消息和处理消息分开。

1. 消息列表是一个无锁的 Treiber 栈。任何线程都可以把新消息压到这里，不会发生争用。

2. 优先队列是一个存放待处理消息的最小堆。只有 Looper 线程持有它，因此访问时无须同步或加锁。

### 入队，压入 Treiber 栈

消息列表保存在 Treiber 栈 [1] 中。这个无锁栈通过 CAS 循环更新栈顶指针。

```java
public class TreiberStack <E> {
    AtomicReference<Node<E>> top =
            new AtomicReference<Node<E>>();
    public void push(E item) {
        Node<E> newHead = new Node<E>(item);
        Node<E> oldHead;
        do {
            oldHead = top.get();
            newHead.next = oldHead;
        } while (!top.compareAndSet(oldHead, newHead));
    }

    public E pop() {
        Node<E> oldHead;
        Node<E> newHead;
        do {
            oldHead = top.get();
            if (oldHead == null) return null;
            newHead = oldHead.next;
        } while (!top.compareAndSet(oldHead, newHead));
        return oldHead.item;
    }
}
```

代码取材于《Java 并发编程实战》[2]，[可在线查看](https://jcip.net/listings/ConcurrentStack.java)，已释入公有领域。

任何生产者都可以随时把新消息压栈。就像在熟食柜台前取号，你拿到几号取决于到达时间，但取餐顺序不一定和排号顺序一致。由于栈用链表实现，从每条消息开始往下看都是一个子栈。记住某一时刻的栈顶并顺着指针遍历，就能看到当时的消息队列。即使遍历期间有新消息入栈，你也不会看到它们。

### 出队，批量移到最小堆

为了找出下一条要处理的消息，Looper 从 Treiber 栈顶往下走，直到遇见上一次已处理的最后一条消息。沿途，它把新消息插入按截止时间排序的最小堆。这个堆归 Looper 独占，它在堆里排序和处理消息时不需要锁，也不用原子操作。

![DeliQueue架构](images/a54-004.png)

<!-- editor-image-text-start 4 -->

**本书编者原图转写与补译（AI 辅助，图 4）**

### 图中正文信息逐项转写（英文完整中译）

#### 左侧区域
- 标题：**并发生产者**
- 上方方框：**线程 A**
- 下方方框：**线程 B**
- 线程 A 与中间栈之间的连线标签：**CAS 压入**（比较并交换压入）
- 线程 B 与中间栈之间的连线标签：**CAS 压入**（比较并交换压入）

#### 中间区域
- 标题：**无锁 Treiber 栈**
- 内部内容：**消息 C -> 消息 B -> 消息 A**
- 通往右侧区域的连线标签：**轮询**

#### 右侧区域
- 顶部标题：**循环器线程（所有者）**
- 第一个方框：**1. 原子交换（取出全部）**
- 第一个方框与圆柱形节点之间的连线标签：**合并**
- 圆柱形节点内：
  - **2. 本地最小堆**
  - **（按时间戳排序）**
- 最右侧方框：**3. 执行**

<!-- editor-image-text-end 4 -->


往栈下方走时，Looper 还会给栈中的消息建立指回前驱的链接，形成双向链表。这样建链是安全的。向下的链接由 Treiber 栈算法用 CAS 添加，向上的链接始终只有 Looper 线程读写。有了这些反向链接，就能在 O(1) 时间内删除栈中任意位置的消息。

这种设计让生产者（往队列投递工作的线程）的插入复杂度为 O(1)，消费者（Looper）的处理复杂度摊还为 O(log N)。

用最小堆给消息排序还解决了旧版 MessageQueue 的一个根本缺陷。原来，消息存在以队首为起点的单向链表里，删除队首是 O(1)，但插入最坏要 O(N)，队列过载后扩展性很差。最小堆的插入和删除耗时都随规模按对数增长，平均性能有竞争力，尾延迟表现尤其好。

| 操作 | 旧版 MessageQueue（加锁） | DeliQueue |
|---|---|---|
| 插入 | O(N) | 调用线程 O(1)，Looper 线程 O(log N) |
| 移除队首 | O(1) | O(log N) |

旧队列靠锁协调生产者和消费者，让它们独占访问底层单向链表。DeliQueue 让 Treiber 栈处理并发访问，唯一的消费者负责给自己的工作队列排序。

### 通过删除标记保持一致

DeliQueue 把无锁 Treiber 栈和单线程最小堆结合起来。没有全局锁，怎样让两者保持同步？一条消息可能还在栈里，逻辑上却已从队列中删除了。

为此，DeliQueue 采用了「墓碑标记」。每条消息都有前向和反向指针记录它在栈中的位置，也记录自己在堆数组里的下标，并用一个布尔标志表示是否已删除。消息即将执行时，Looper 线程会用 CAS 更新删除标志，再把它从堆和栈中移除。

其他线程要删除消息时，不会立即把它从数据结构中取走，而会经过以下几步。

1. **逻辑删除。** 该线程用 CAS 把消息的删除标志从 false 原子地改为 true。消息仍留在数据结构中，表明它正等待移除，这就是所谓的「墓碑」。一旦标记了删除，DeliQueue 再遇到它时，都会当它已经不在队列里。

2. **延后清理。** 真正从数据结构中移除消息由 Looper 线程稍后完成。删除方不改动原来的栈或堆，只把消息压入另一个无锁栈，即待清理列表（freelist）。

3. **从结构中移除。** 只有 Looper 能操作堆或从栈中移除元素。唤醒后，它清空待清理列表，处理其中的消息，逐条从栈中断开链接并从堆里移除。

这样一来，堆的管理全部由单线程完成。所需的并发操作和内存屏障尽可能少，关键路径也更快、更简单。

### 遍历与 Java 内存模型下的良性数据竞争

多数并发 API 都有办法在工作完成前取消它，例如 Java 标准库的 Future，或 Kotlin 的 Job 和 Deferred。这些类的每个实例与底层的一个工作单元一一对应。调用对象的 cancel，就会取消与它关联的特定操作。

现在的 Android 设备有多核 CPU，也有并发分代垃圾回收。但在 Android 开发之初，给每个工作单元分配一个对象代价太高。因此，Android 的 Handler 提供多种重载的 removeMessages 方法来取消工作。它会移除符合指定条件的所有消息，并不限于某一条。实际操作时，要遍历调用 removeMessages 之前插入的所有消息，删掉其中匹配的消息。

向前遍历时，线程只需一次带有内存顺序保证的原子操作，读取当前栈顶。之后，读取普通字段就能找到下一条消息。若 Looper 移除消息时修改了 next 字段，它的写操作和另一个线程的读操作之间没有同步，于是就发生了数据竞争。通常这是很严重的程序错误，可能导致泄漏、死循环、崩溃、卡死等一连串问题。但在少数特定条件下，按 Java 内存模型，这类竞争可以是无害的。假设一开始栈的状态如下图。

![遍历前的栈](images/a54-005.png)

<!-- editor-image-text-start 5 -->

**本书编者原图转写与补译（AI 辅助，图 5）**

图中为横向排列的流程示意，白色背景。

### 可见文字（从左到右）
1. **Head**：头部
2. **Message A**：消息 A
3. **Message B**：消息 B
4. **Message C**：消息 C
5. **Message D**：消息 D

### 可见框与连线
- “头部”位于框外，其右侧有一条绿色向右箭头，连接至“消息 A”框。
- “消息 A”“消息 B”“消息 C”“消息 D”分别位于浅绿色填充、绿色边框的圆角矩形内。
- “消息 A”框与“消息 B”框之间有绿色向右箭头。
- “消息 B”框与“消息 C”框之间有绿色向右箭头。
- “消息 C”框与“消息 D”框之间有绿色向右箭头。

### 其他核查
- 无可见数字、单位、限定或否定文字，无源码或命令。
- 无装饰性背景小字。
- 未见文字遮挡、裁切或无法辨认之处。
- 未见真实凭据、私人身份信息或私密对话。

<!-- editor-image-text-end 5 -->


我们原子地读取栈顶，看到了 A。A 的 next 指针指向 B。在我们处理 B 的同时，Looper 可能会移除 B 和 C，做法是先让 A 指向 C，再指向 D。

![遍历竞态](images/a54-006.png)

<!-- editor-image-text-start 6 -->

**本书编者原图转写与补译（AI 辅助，图 6）**

### 图中全部文字

- 左侧：**头指针**（Head）
- 左上绿色圆角框：**消息 A**（Message A）
- 上方绿色连线旁：
  - **循环器更新 A.next**（Looper updates A.next）
  - **（移除 B 和 C）**（Removes B & C）
  - 其中源码式字段名 `A.next` 原样保留。
- A 与 B 之间的黑色虚线旁：
  - **线程读取**
  - **过期的“next”**
  - 原文合为：Thread reads stale 'next'；其中字段名 `next` 原样保留。
- 中间上方灰色虚线圆角框：**消息 B**（Message B）
- 中间下方灰色虚线圆角框：**消息 C**（Message C）
- C 与 D 之间的黑色虚线旁：
  - **线程重新加入**
  - **当前有效链表**
  - 原文合为：Thread rejoins live list
- 右侧绿色圆角框：**消息 D**（Message D）

<!-- editor-image-text-end 6 -->


B 和 C 虽已被逻辑删除，B 的 next 指针仍然指向 C，C 的仍指向 D。读取线程继续经过这些已经脱离的删除节点，最终在 D 处回到仍然有效的栈上。

DeliQueue 在设计上处理了遍历和移除之间的竞态，因而可以安全地进行无锁迭代。

### 退出时的原生引用计数

Looper 底层有一块原生内存，退出后必须手动释放。如果 Looper 退出的同时还有其他线程在添加消息，其他线程就可能在内存释放后继续使用它，造成内存安全问题。我们用带标记的引用计数来避免这种情况，原子变量的其中一位标记 Looper 是否正在退出。

使用这块原生内存前，线程先读取引用计数的原子变量。如果退出位已置位，就返回 Looper 正在退出的结果，此时不得使用原生内存。否则，它用 CAS 尝试增加正在使用这块内存的活跃线程数。事情做完后再把计数减一。如果在加一之后、减一之前退出位被置位，而此时计数降到零，它就唤醒 Looper 线程。

Looper 线程准备退出时，用 CAS 把原子变量中的退出位置位。如果引用计数原本为 0，就可以释放原生内存。否则它会挂起，等最后一个使用者递减引用计数时唤醒它。这样确实要等其他线程取得进展，但只有退出时才需要等。退出只发生一次，对性能也不敏感。这样，其他使用原生内存的代码就能保持完全无锁。

![退出引用计数](images/a54-007.png)

<!-- editor-image-text-start 7 -->

**本书编者原图转写与补译（AI 辅助，图 7）**

### 一、左侧：原子布局

标题：**原子布局**

表格共两行、两列，逐格如下：

| 行 | 左列 | 右列 |
|---|---|---|
| 第1行 | 第63位（最高有效位，MSB） | 第0—62位 |
| 第2行 | `TEARDOWN_MASK` | 引用计数 |

表格外有灰色虚线矩形边框。

### 二、左侧绿色状态圆

正文：
- **状态：活动**
- `[ 0 | N ]`
- （正常运行）

圆上方两组标签：
1. 工作线程：递减  
   （比较并交换，CAS：N → N-1）
2. 工作线程：递增  
   （比较并交换，CAS：N → N+1）

可见连线：
- 绿色状态圆有两层绿色圆形轮廓。
- 圆上方有两条蓝色弧形回环线，右端各有朝向圆上边缘的箭头。
- 从该圆右侧至中间黄色状态圆左侧，有一条橙色水平线，箭头位于黄色圆一端。

橙色连线上方标签：
- 循环器：`setMptrTeardown`
- （比较并交换，CAS：设置最高有效位，MSB）

### 三、中间黄色状态圆

正文：
- **状态：排空中**
- `[ 1 | N ]`
- （循环器等待中）

圆上方两组标签：
1. 工作线程：递增  
   （失败：返回 false）
2. 工作线程：递减  
   （N → N-1）

可见连线：
- 状态圆为橙色单层轮廓、浅黄色填充。
- 上方有一条蓝色弧形回环线，右端有朝向圆上边缘的箭头。
- 更外侧有一条红色虚线弧形回环线，右端有朝向圆上边缘的箭头。
- 从该圆右侧至右侧红色状态圆左侧，有一条红色水平线，箭头位于红色圆一端。

红色水平连线上方标签：
- 最后一个工作线程递减
- （N 变为 0）
- 向循环器发出信号

### 四、右侧红色状态圆

正文：
- **状态：已终止**
- `[ 1 | 0 ]`
- （可安全销毁）

外观：两层红色圆形轮廓、浅红色填充。

<!-- editor-image-text-end 7 -->


实现里还有许多技巧和复杂细节。想进一步了解 DeliQueue，可以阅读源码。

## 用无分支编程做优化

开发和测试 DeliQueue 时，团队跑了大量基准测试，仔细分析新代码的性能。用 [simpleperf 工具](https://developer.android.com/ndk/guides/simpleperf) 发现的一个问题是，消息比较器的代码会导致流水线清空。

常规比较器用条件跳转来决定哪条消息在前面，下面是简化后的判断逻辑。

```java
static int compareMessages(@NonNull Message m1, @NonNull Message m2) {
    if (m1 == m2) {
        return 0;
    }

    // Primary queue order is by when.
    // Messages with an earlier when should come first in the queue.
    final long whenDiff = m1.when - m2.when;
    if (whenDiff > 0) return 1;
    if (whenDiff < 0) return -1;
    // Secondary queue order is by insert sequence.
    // If two messages were inserted with the same `when`, the one inserted
    // first should come first in the queue.
    final long insertSeqDiff = m1.insertSeq - m2.insertSeq;
    if (insertSeqDiff > 0) return 1;
    if (insertSeqDiff < 0) return -1;

    return 0;
}
```

这段代码会编译成条件跳转（b.le 和 cbnz 指令）。CPU 碰到条件分支时，要等条件算出来才知道跳不跳，因而也不知道下一条该读哪条指令。它只好猜，这项技术叫分支预测。比如二分查找，每一步的分支方向都难以预料，很可能有一半猜错。在搜索和排序算法里（比如最小堆用的算法），分支预测往往效果不佳，因为猜错的代价比猜对的收益大。一旦猜错，CPU 就得把假定预测值正确之后所做的工作全部丢掉，从实际走的那条路径重新开始，这就是流水线清空。

为了找到这个问题，我们用 branch-misses 性能计数器分析基准测试。它会记录分支预测出错处的调用栈。随后我们用 [Google pprof](https://github.com/google/pprof) 把结果画了出来，如下图所示。

![分支预测剖析](images/a54-008.png)

<!-- editor-image-text-start 8 -->

**本书编者原图转写与补译（AI 辅助，图 8）**

### 一、顶部界面文字

从左到右：

- `Flame`：火焰图（当前选中，蓝色下划线）。
- `Graph`：图。
- `Tree`：树。
- `Top-down`：自顶向下。
- `Bottom-up`：自底向上。
- `History`：历史记录（灰色显示）。
- 搜索框：`android.os.Message.co...`（界面已截断，不能补全）。
- `1 found`：找到 1 项。
- 搜索框右侧有关闭图标；最右侧有设置/调整图标。

下一行：

- 左侧漏斗形筛选图标。
- `metric: branch-misses`：指标：分支预测未命中。
- `hide stacks:^android\.app\.Instrumentation\$Instrumentati`：隐藏堆栈：后接所示正则表达式。可见表达式原样为：
  ```text
  ^android\.app\.Instrumentation\$Instrumentati
  ```
  该字段右端紧邻关闭图标，不能确认是否还有未显示内容，不补全。
- `Add pivot or filter...`：添加透视项或筛选条件……
- 右侧关闭图标。

### 二、火焰图逐行转写

这是由不同宽度色块组成的火焰图，并非带有固定列标题的表格。下表按纵向各行、同一行从左至右列出可见文字。函数名、符号名原样保留；`...` 表示图中本来就有的截断显示，不补全。

| 从上到下 | 同一行从左到右的可见内容 |
|---|---|
| 1 | `77,388 (77.05%)` |
| 2 | `__start_thread` |
| 3 | `__pthread_start(void*)` |
| 4 | `Thread::CreateCallbackWithUffdGc`；最右侧 `p...` |
| 5 | `Thread::CreateCallback`；最右侧 `p...` |
| 6 | `ArtMethod::Invoke`；最右侧 `I...` |
| 7 | `art_quick_invoke_stub`；最右侧 `i...` |
| 8 | `HandlerThread.run`；最右侧 `_...` |
| 9 | `Looper.loop`；最右侧 `e...` |
| 10 | `Looper.loopOnce`；最右侧 `e...` |
| 11 | `MessageQueue.next`；`IPCThreadState::clearC...`；`Me...`；最右侧 `e...` |
| 12 | `MessageQueue.nextMessage`；`art_...`；`getuid`；`Me...`；最右侧 `d...` |
| 13 | `MessageStack.removeMessage`；`and...`；`el0t_64_sync`；最右侧 `e...` |
| 14 | `MessageHeap.remove`；`Loo...`；`el0t_64_sync_ha...`；最右侧 `i...` |
| 15 | `MessageHeap.siftDown`；`_...`；`el0_svc`；最右侧 `_...` |
| 16 | `Message.compareMessages`；`Exec...`；`e...`；`do_el0_svc`；最右侧 `_...` |
| 17 | 中部窄列 `e...`；其右侧 `el0_svc_common`；最右侧 `_...` |
| 18 | 中部窄列 `e...`；其右侧 `sy...` |
| 19 | 中部窄列 `d...`；其右侧 `__...` |
| 20 | 中部窄列 `e...`；其右侧 `__...` |

其中：

- `77,388` 为可见数值，括号内为 `77.05%`，图中未另标计数单位。
- `Message.compareMessages` 色块有橙色边框。
- 上表部分窄块只显示极少数字符及省略号；尤其以横线、下划线开头的极窄标签，原图不足以可靠区分下划线的确切数量。已按可辨部分记录，未根据调用关系补写名称。
- 图中没有可见的机制连线或箭头，不据色块排列推测箭头方向。

极窄色块只显示省略后的符号，不能从相邻调用关系猜出完整函数名。

<!-- editor-image-text-end 8 -->


回想旧版 MessageQueue，有序队列由单向链表实现。插入时按顺序线性搜索链表，遇到第一个越过插入位置的元素就停下来，把新消息接到它前面。移除队首只需断开头节点的链接。DeliQueue 用的是最小堆。修改堆时要重排部分元素，让它们上浮或下沉。在平衡的数据结构里，这个操作是对数复杂度，每次比较都有同样的机会往左子节点或右子节点走。新算法在渐近复杂度上更快，却暴露了新的瓶颈。搜索代码有一半的时候会因分支预测失败而停顿。

意识到分支预测失败拖慢了堆操作，我们用无分支编程优化了代码。

```java
// Branchless Logic
static int compareMessages(@NonNull Message m1, @NonNull Message m2) {
    final long when1 = m1.when;
    final long when2 = m2.when;
    final long insertSeq1 = m1.insertSeq;
    final long insertSeq2 = m2.insertSeq;

    // signum returns the sign (-1, 0, 1) of the argument,
    // and is implemented as pure arithmetic:
    // ((num >> 63) | (-num >>> 63))
    final int whenSign = Long.signum(when1 - when2);
    final int insertSeqSign = Long.signum(insertSeq1 - insertSeq2);

    // whenSign takes precedence over insertSeqSign,
    // so the formula below is such that insertSeqSign only matters
    // as a tie-breaker if whenSign is 0.
    return whenSign * 2 + insertSeqSign;
}
```

要理解这项优化，可以[在 Compiler Explorer 里反汇编两个示例](https://godbolt.org/z/bvGh7aadG)，再用 [LLVM-MCA](https://llvm.org/docs/CommandGuide/llvm-mca.html) 分析。这个 CPU 模拟器能生成[预估的 CPU 周期时间线](https://godbolt.org/z/EYxn6MasE)。

```text
The original code:
Index     01234567890123
[0,0]     DeER .    .  .   sub  x0, x2, x3
[0,1]     D=eER.    .  .   cmp  x0, #0
[0,2]     D==eER    .  .   cset w0, ne
[0,3]     .D==eER   .  .   cneg w0, w0, lt
[0,4]     .D===eER  .  .   cmp  w0, #0
[0,5]     .D====eER .  .   b.le #12
[0,6]     . DeE---R .  .   mov  w1, #1
[0,7]     . DeE---R .  .   b    #48
[0,8]     . D==eE-R .  .   tbz  w0, #31, #12
[0,9]     .  DeE--R .  .   mov  w1, #-1
[0,10]    .  DeE--R .  .   b    #36
[0,11]    .  D=eE-R .  .   sub  x0, x4, x5
[0,12]    .   D=eER .  .   cmp  x0, #0
[0,13]    .   D==eER.  .   cset w0, ne
[0,14]    .   D===eER  .   cneg w0, w0, lt
[0,15]    .    D===eER .   cmp  w0, #0
[0,16]    .    D====eER.   csetm        w1, lt
[0,17]    .    D===eE-R.   cmp  w0, #0
[0,18]    .    .D===eER.   csinc        w1, w1, wzr, le
[0,19]    .    .D====eER   mov  x0, x1
[0,20]    .    .DeE----R   ret
```

注意其中的条件分支 b.le。如果比较 when 字段就已经能确定结果，它会跳过 insertSeq 字段的比较。

```text
The branchless code:
Index     012345678
[0,0]     DeER .  .   sub       x0, x2, x3
[0,1]     DeER .  .   sub       x1, x4, x5
[0,2]     D=eER.  .   cmp       x0, #0
[0,3]     .D=eER  .   cset      w0, ne
[0,4]     .D==eER .   cneg      w0, w0, lt
[0,5]     .DeE--R .   cmp       x1, #0
[0,6]     . DeE-R .   cset      w1, ne
[0,7]     . D=eER .   cneg      w1, w1, lt
[0,8]     . D==eeER   add       w0, w1, w0, lsl #1
[0,9]     .  DeE--R   ret
```

在这里，即使和有分支版本的最短路径相比，无分支实现用的周期和指令也更少，各种情况下都更好。实现本身更快，又消除了分支误判，合在一起让部分基准测试的速度达到了原来的 5 倍！

不过，这种技巧并非处处适用。无分支实现一般会做一些结果用不上的工作。如果大部分时候都能猜对分支，这些无用功反会拖慢代码。此外，去掉分支往往会引入数据依赖。现代 CPU 每周期能执行多个操作，但一条指令要等前面指令提供的输入就绪才能执行。遇到分支时，CPU 却可以推测分支中的数据，预测正确时就能提前做些工作。

### 测试与验证

验证无锁算法是否正确，出了名地难！

开发期间，除了用常规单元测试持续验证，我们还编写了严格的压力测试，检查队列的不变量，并设法诱发可能存在的数据竞争。在测试实验室，我们可以在模拟设备和真实硬件上运行数百万个测试实例。

借助 [Java ThreadSanitizer](https://github.com/google/java-thread-sanitizer)（JTSan）插桩，我们还能用同一批测试检测代码中的一部分数据竞争。JTSan 没在 DeliQueue 里发现有问题的数据竞争，却意外查出了 Robolectric 框架里的两个并发错误。我们很快修复了它们。

为了方便调试，我们开发了新的分析工具。下图是 Android 平台代码中的一个例子。一个线程给另一个线程投递了太多消息，造成大量积压。我们给 MessageQueue 增加了插桩功能，因此能在 Perfetto 里看到这个问题。

![消息积压](images/a54-009.png)

<!-- editor-image-text-start 9 -->

**本书编者原图转写与补译（AI 辅助，图 9）**

### 二、顶部与时间轴

#### 顶部左侧
- `00:03:37`
- `903 821 435`
- `+`
- `Default Workspace`：默认工作区

#### 时间轴刻度（从左至右）
各刻度以两行显示：
1. `00:00:16` / `000 000 000`
2. `00:00:16` / `500 000 000`
3. `00:00:17` / `000 000 000`

#### 右上角
- 可见 `17ms 124μs 47…`，即“17 毫秒 124 微秒 47……”。末尾在画面右边界被裁切，不能据此补全。

### 三、轨道标签与数值

按画面从上到下转写：

| 顺序 | 可见标签原文 | 中文说明／相邻数值 |
|---|---|---|
| 1 | `SettingsProvide 1848` | 原样显示，名称未显示为完整的 `SettingsProvider` |
| 2 | `SettingsProvide 1848` | 同上 |
| 3 | `SettingsProvider (1848)` | 相邻数值：`550` |
| 4 | `system_server 1583`；`main thread` | 系统服务器进程；主线程 |
| 5 | `system_server 1583`；`main thread` | 系统服务器进程；主线程 |
| 6 | `main (1583)` | 主线程；相邻数值：`10k`（10 千） |
| 7 | `android.fg 1654` | 技术名称原样保留 |
| 8 | `android.fg 1654` | 技术名称原样保留 |
| 9 | `android.fg (1654)` | 相邻数值：`2k`（2 千） |

#### 轨道内部可辨认文字
- 顶部 `SettingsProvide` 轨道右侧的小绿色事件块：`m...`。
- `system_server` 彩色事件条内可见：
  - `R`
  - `mes...`
  - 多处 `m`
  - 多处 `me...`
  - 多处 `m...`
  - `L`
- `android.fg` 彩色事件条内可见：
  - `m`
  - `c`
- 这些均为图中可见的字母或截短标签；无法仅凭截图确定完整名称，不作补写。
- 右边界处还有被裁切的事件标签，不能完整辨认。

#### 可见连线
- 一条橙色斜线从下方 `android.fg` 轨道约中左部，延伸到上方 `system_server` 轨道靠右的白框事件位置。
- 这里只描述可见连接位置，不据此推断方向或机制。

### 四、下方面板标题

- `Current Selection`：当前选择
- `Android Logs`：Android 日志
- `Slice message_queue_receive`：切片 `message_queue_receive`（消息队列接收）
- 右侧可见 `Context`：上下文；其后内容位于图像右边界之外，未显示。

### 五、详情表：`Details`（详情）

| 字段原文 | 中文 | 可见值 |
|---|---|---|
| `Name` | 名称 | `message_queue_receive`（消息队列接收） |
| `Category` | 类别 | `mq` |
| `Start time` | 开始时间 | `00:00:17.341 982 593` |
| `Absolute Time` | 绝对时间 | `2025-09-25T20:47:06.364117301` |
| `Duration` | 持续时间 | `17ms 124μs 471ns`，即 17 毫秒 124 微秒 471 纳秒 |
| ↳ `Runnable` | 可运行 | `13ms 893μs 798ns (81.13%)`，即 13 毫秒 893 微秒 798 纳秒（81.13%） |
| ↳ `Running` | 正在运行 | `2ms 16μs 561ns (11.78%)`，即 2 毫秒 16 微秒 561 纳秒（11.78%） |
| ↳ `Sleeping` | 休眠 | `1ms 214μs 112ns (7.09%)`，即 1 毫秒 214 微秒 112 纳秒（7.09%） |
| `Thread` | 线程 | `system_server [1583]` |
| `Process` | 进程 | `system_server [1583]` |
| `User ID` | 用户 ID | `1000` |
| `SQL ID` | SQL 标识符 | `slice[439743]` |

### 六、前序流表：`Preceding Flows`（前序流）

全部可见列及唯一可见数据行如下：

| `Slice`（切片） | `Delay`（延迟） | `Thread`（线程） |
|---|---|---|
| `message_queue_send`（消息队列发送），旁有跳转图标 | `1s 508ms 249μs 634ns`，即 1 秒 508 毫秒 249 微秒 634 纳秒 | `android.fg 1654 (system_server 1583)` |

### 七、参数：`Arguments`（参数）

展开组：
- `message_queue`：消息队列

| 参数原文 | 中文 | 可见值 |
|---|---|---|
| `sending_thread_name` | 发送线程名称 | `android.fg` |
| `receiving_thread_name` | 接收线程名称 | `main`（主线程） |
| `message_code` | 消息代码 | `1` |
| `message_delay_ms` | 消息延迟，单位为毫秒 | `0` |

图中没有可辨认的否定性文字；未出现需要执行的源码或命令。

右边界被裁切的标签保持限定；详情表中的完整持续时间与顶端截短标签分别记录。

<!-- editor-image-text-end 9 -->


要在 system_server 进程里启用 MessageQueue 跟踪，把下面的内容加入 Perfetto 配置。

```text
data_sources {
  config {
    name: "track_event"
    target_buffer: 0  # Change this per your buffers configuration
    track_event_config {
      enabled_categories: "mq"
    }
  }
}
```

## 效果

DeliQueue 去掉了 MessageQueue 中的锁，提高了系统和应用的性能。

**合成基准测试。** 得益于并发能力改善（Treiber 栈）和插入提速（最小堆），多个线程往繁忙队列插入消息的速度最高达到旧版 MessageQueue 的 5,000 倍。

在内部测试用户的 Perfetto 跟踪记录中，我们看到应用主线程花在锁争用上的时间减少了 15%。

在同一批测试设备上，锁争用减少后，用户体验也有明显改善。例如，

- 应用丢帧减少 4%。

- 系统界面和桌面启动器交互时，丢帧减少 7.7%。

- 从应用启动到绘制出第一帧，耗时的第 95 百分位数下降了 9.1%。

### 下一步

DeliQueue 正逐步应用到 Android 17 的各个应用。开发者应阅读 Android 开发者博客上关于如何为新的无锁 MessageQueue 做准备的文章，了解测试自己应用的方法。

### 参考文献

[1] Treiber, R.K.（1986）。《系统编程：应对并行性》（Systems programming: Coping with parallelism）。IBM 托马斯·J. 沃森研究中心。

[2] Goetz, B.、Peierls, T.、Bloch, J.、Bowbeer, J.、Holmes, D. 和 Lea, D.（2006）。《Java 并发编程实战》（Java Concurrency in Practice）。Addison-Wesley Professional。
