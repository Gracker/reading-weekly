# Under the hood: Android 17’s lock-free MessageQueue

17 February 2026

![页首图](images/a54-001.png)

<!-- editor-image-text-start 1 -->

**本书编者原图转写与补译（AI 辅助，图 1）**

原图为无文字的示意插画，中心使用 `{ }` 图标。

<!-- editor-image-text-end 1 -->


In Android 17, apps targeting SDK 37 or higher will receive a new implementation of MessageQueue where the implementation is lock-free. The new implementation improves performance and reduces missed frames, but may break clients that reflect on MessageQueue private fields and methods. To learn more about the behavior change and how you can mitigate impact, [check out the MessageQueue behavior change documentation](http://developer.android.com/about/versions/17/changes/messagequeue). This technical blog post provides an overview of the MessageQueue rearchitecture and how you can analyze lock contention issues using Perfetto.

The [Looper](https://developer.android.com/reference/android/os/Looper) drives the UI thread of every Android application. It pulls work from a [MessageQueue](https://developer.android.com/reference/android/os/MessageQueue), dispatches it to a [Handler](https://developer.android.com/reference/android/os/Handler), and repeats. For two decades, MessageQueue used a single monitor lock (i.e. a synchronized code block) to protect its state.

Android 17 introduces a significant update to this component: a lock-free implementation named DeliQueue.

This post explains how locks affect UI performance, how to analyze these issues with Perfetto, and the specific algorithms and optimizations used to improve the Android main thread.

## The problem: Lock Contention and Priority Inversion

The legacy MessageQueue functioned as a priority queue protected by a single lock. If a background thread posts a message while the main thread performs queue maintenance, the background thread blocks the main thread.

When two or more threads are competing for exclusive use of the same lock, this is called Lock contention. This contention can cause Priority Inversion, leading to UI jank and other performance problems.

Priority inversion can happen when a high-priority thread (like the UI thread) is made to wait for a low-priority thread. Consider this sequence:

A low priority background thread acquires the MessageQueue lock to post the result of work that it did.

A medium priority thread becomes runnable and the Kernel's scheduler allocates it CPU time, preempting the low priority thread.

The high priority UI thread finishes its current task and attempts to read from the queue, but is blocked because the low priority thread holds the lock.

The low-priority thread blocks the UI thread, and the medium-priority work delays it further.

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


## Analyzing contention with Perfetto

You can diagnose these issues using [Perfetto](https://perfetto.dev/). In a standard trace, a thread blocked on a monitor lock enters the sleeping state, and Perfetto shows a slice indicating the lock owner.

When you query trace data, look for slices named “monitor contention with …” followed by the name of the thread that owns the lock and the code site where the lock was acquired.

### Case study: Launcher jank

To illustrate, let’s analyze a trace where a user experienced jank while navigating home on a Pixel phone immediately after taking a photo in the camera app. Below we see a screenshot of Perfetto showing the events leading up to the missed frame:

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


Symptom: The Launcher main thread missed its frame deadline. It blocked for 18ms, which exceeds the 16ms deadline required for 60Hz rendering.

Diagnosis: Perfetto showed the main thread blocked on the MessageQueue lock. A “BackgroundExecutor” thread owned the lock.

Root Cause: The BackgroundExecutor runs at [Process.THREAD_PRIORITY_BACKGROUND](https://developer.android.com/reference/android/os/Process#THREAD_PRIORITY_BACKGROUND) (very low priority). It performed a non-urgent task (checking [app usage limits](https://www.android.com/digital-wellbeing/)). Simultaneously, medium priority threads were using CPU time to process data from the camera. The OS scheduler preempted the BackgroundExecutor thread to run the camera threads.

This sequence caused the Launcher’s UI thread (high priority) to become indirectly blocked by the camera worker thread (medium priority), which was keeping the Launcher’s background thread (low priority) from releasing the lock.

### Querying traces with PerfettoSQL

You can use [PerfettoSQL](https://perfetto.dev/docs/analysis/perfetto-sql-getting-started) to [query trace data](https://perfetto.dev/docs/analysis/batch-trace-processor) for specific patterns. This is useful if you have a large bank of traces from user devices or tests, and you’re searching for specific traces that demonstrate a problem.

For example, this query finds MessageQueue contention coincident with dropped frames (jank):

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

In this more complex example, join trace data that spans multiple tables to identify MessageQueue contention during app startup:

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

You can use your favorite LLM to write PerfettoSQL queries to find other patterns.

At Google, we use [BigTrace](https://perfetto.dev/docs/deployment/deploying-bigtrace-on-a-single-machine) to run PerfettoSQL queries across millions of traces. In doing so, we confirmed that what we saw anecdotally was, in fact, a systemic issue. The data revealed that MessageQueue lock contention impacts users across the entire ecosystem, substantiating the need for a fundamental architectural change.

## Solution: lock-free concurrency

We addressed the MessageQueue contention problem by implementing a lock-free data structure, using atomic memory operations rather than exclusive locks to synchronize access to shared state. A data structure or algorithm is lock-free if at least one thread can always make progress regardless of the scheduling behavior of the other threads. This property is generally hard to achieve, and is [usually not worth pursuing for most code](https://abseil.io/docs/cpp/atomic_danger).

### The atomic primitives

Lock-free software often relies on atomic Read-Modify-Write primitives that the hardware provides.

On older generation ARM64 CPUs, atomics used a Load-Link/Store-Conditional (LL/SC) loop. The CPU loads a value and marks the address. If another thread writes to that address, the store fails, and the loop retries. Because the threads can keep trying and succeed without waiting for another thread, this operation is lock-free.

```asm
ARM64 LL/SC loop example
retry:
    ldxr    x0, [x1]        // Load exclusive from address x1 to x0
    add     x0, x0, #1      // Increment value by 1
    stxr    w2, x0, [x1]    // Store exclusive.
                            // w2 gets 0 on success, 1 on failure
    cbnz    w2, retry       // If w2 is non-zero (failed), branch to retr
```

([view in Compiler Explorer](https://godbolt.org/z/GPs9GeGhG))

Newer ARM architectures (ARMv8.1) support Large System Extensions (LSE) which include instructions in the form of Compare-And-Swap (CAS) or Load-And-Add (demonstrated below). In Android 17 we added support to the Android Runtime (ART) compiler to detect when LSE is supported and emit optimized instructions:

```asm
/ ARMv8.1 LSE atomic example
ldadd   x0, x1, [x2]    // Atomic load-add.
                        // Faster, no loop required.
```

In our benchmarks, high-contention code that uses CAS achieves a ~3x speedup over the LL/SC variant.

The Java programming language offers atomic primitives via [java.util.concurrent.atomic](https://developer.android.com/reference/java/util/concurrent/atomic/package-summary) that rely on these and other specialized CPU instructions.

## The Data Structure: DeliQueue

To remove lock contention from MessageQueue, our engineers designed a novel data structure called DeliQueue. DeliQueue separates Message insertion from Message processing:

The list of Messages (Treiber stack): A lock-free stack. Any thread can push new Messages here without contention.

The priority queue (Min-heap): A heap of Messages to handle, exclusively owned by the Looper thread (hence no synchronization or locks are needed to access).

### Enqueue: pushing to a Treiber stack

The list of Messages is kept in a Treiber stack [1], a lock-free stack that uses a CAS loop to update the head pointer.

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

Source code based on Java Concurrency in Practice [2], [available online](https://jcip.net/listings/ConcurrentStack.java) and released to the public domain

Any producer can push new Messages to the stack at any time. This is like pulling a ticket at a deli counter - your number is determined by when you showed up, but the order you get your food in doesn't have to match. Because it's a linked stack, every Message is a sub-stack - you can see what the Message queue was like at any point in time by tracking the head and iterating forwards - you won't see any new Messages pushed on top, even if they're being added during your traversal.

### Dequeue: bulk transfer to a min-heap

To find the next Message to handle, the Looper processes new Messages from the Treiber stack by walking the stack starting from the top and iterating until it finds the last Message that it previously processed. As the Looper traverses down the stack, it inserts Messages into the deadline-ordered min-heap. Since the Looper exclusively owns the heap, it orders and processes Messages without locks or atomics.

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


In walking down the stack, the Looper also creates links from stacked Messages back to their predecessors, thus forming a doubly-linked list. Creating the linked list is safe because links pointing down the stack are added via the Treiber stack algorithm with CAS, and links up the stack are only ever read and modified by the Looper thread. These back links are then used to remove Messages from arbitrary points in the stack in O(1) time.

This design provides *O*(1) insertion for producers (threads posting work to the queue) and amortized *O*(log N) processing for the consumer (the Looper).

Using a min-heap to order Messages also addresses a fundamental flaw in the legacy MessageQueue, where Messages were kept in a singly-linked list (rooted at the top). In the legacy implementation, removal from the head was *O*(1), but insertion had a worst case of *O(N)* – scaling poorly for overloaded queues! Conversely, insertion to and removal from the min-heap scale logarithmically, delivering competitive average performance but really excelling in tail latencies.

| | Legacy (locked) MessageQueue | DeliQueue |
|---|---|---|
| Insert | O(N) | O(1) for calling thread O(logN) for Looper thread |
| Remove from head | O(1) | O(logN) |

In the legacy queue implementation, producers and the consumer used a lock to coordinate exclusive access to the underlying singly-linked list. In DeliQueue, the Treiber stack handles concurrent access, and the single consumer handles ordering its work queue.

### Removal: consistency via tombstones

DeliQueue is a hybrid data structure, joining a lock-free Treiber stack with a single-threaded min-heap. Keeping these two structures in sync without a global lock presents a unique challenge: a message might be physically present in the stack but logically removed from the queue.

To solve this, DeliQueue uses a technique called “tombstoning.” Each Message tracks its position in the stack via the backwards and forwards pointers, its index in the heap’s array, and a boolean flag indicating whether it has been removed. When a Message is ready to run, the Looper thread will CAS its removed flag, then remove it from the heap and stack.

When another thread needs to remove a Message, it doesn't immediately extract it from the data structure. Instead, it performs the following steps:

Logical removal: the thread uses a CAS to atomically set the Message’s removal flag from false to true. The Message remains in the data structure as evidence of its pending removal, a so-called “tombstone”. Once a Message is flagged for removal, DeliQueue treats it as if it no longer exists in the queue whenever it’s found.

Deferred cleanup: The actual removal from the data structure is the responsibility of the Looper thread, and is deferred until later. Rather than modifying the stack or heap, the remover thread adds the Message to another lock-free freelist stack.

Structural removal: Only the Looper can interact with the heap or remove elements from the stack. When it wakes up, it clears the freelist and processes the Messages it contained. Each Message is then unlinked from the stack and removed from the heap.

This approach keeps all management of the heap single-threaded. It minimizes the number of concurrent operations and memory barriers required, making the critical path faster and simpler.

### Traversal

Most concurrency APIs, such as Future in the Java standard library, or Kotlin’s Job and Deferred, include a mechanism to cancel work before it completes. An instance of one of these classes matches 1:1 with a unit of underlying work, and calling cancel on an object cancels the specific operations associated with them.

Today’s Android devices have multi-core CPUs and concurrent, generational garbage collection. But when Android was first developed, it was too expensive to allocate one object for each unit of work. Consequently, Android’s Handler supports cancellation via numerous overloads of removeMessages - rather than removing a specific Message, it removes all Messages that match the specified criteria. In practice, this requires iterating through all Messages inserted before removeMessages was called and removing the ones that match.

When iterating forward, a thread only requires one ordered atomic operation, to read the current head of the stack. After that, ordinary field reads are used to find the next Message. If the Looper thread modifies the next fields while removing Messages, the Looper’s write and another thread’s read are unsynchronized - this is a data race. Normally, a data race is a serious bug that can cause huge problems in your app - leaks, infinite loops, crashes, freezes, and more. However, under certain narrow conditions, data races can be benign within the Java Memory Model. Suppose we start with a stack of:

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


We perform an atomic read of the head, and see A. A’s next pointer points to B. At the same time as we process B, the looper might remove B and C, by updating A to point to C and then D.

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


Even though B and C are logically removed, B retains its next pointer to C, and C to D. The reading thread continues traversing through the detached removed nodes and eventually rejoins the live stack at D.

By designing DeliQueue to handle races between traversal and removal, we allow for safe, lock-free iteration.

### Quitting: Native refcount

Looper is backed by a native allocation that must be manually freed once the Looper has quit. If some other thread is adding Messages while the Looper is quitting, it could use the native allocation after it’s freed, a memory safety violation. We prevent this using a tagged refcount, where one bit of the atomic is used to indicate whether the Looper is quitting.

Before using the native allocation, a thread reads the refcount atomic. If the quitting bit is set, it returns that the Looper is quitting and the native allocation must not be used. If not, it attempts a CAS to increment the number of active threads using the native allocation. After doing what it needs to, it decrements the count. If the quitting bit was set after its increment but before the decrement, and the count is now zero, then it wakes up the Looper thread.

When the Looper thread is ready to quit, it uses CAS to set the quitting bit in the atomic. If the refcount was 0, it can proceed to free its native allocation. Otherwise, it parks itself, knowing that it will be woken up when the last user of the native allocation decrements the refcount. This approach does mean that the Looper thread waits for the progress of other threads, but only when it’s quitting. That only happens once and is not performance sensitive, and it keeps the other code for using the native allocation fully lock-free.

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


There’s a lot of other tricks and complexity in the implementation. You can learn more about DeliQueue by reviewing the source code.

## Optimization: branchless programming

While developing and testing DeliQueue, the team ran many benchmarks and carefully profiled the new code. One issue identified using the [simpleperf tool](https://developer.android.com/ndk/guides/simpleperf) was pipeline flushes caused by the Message comparator code.

A standard comparator uses conditional jumps, with the condition for deciding which Message comes first simplified below:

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

This code compiles to conditional jumps (b.le and cbnz instructions). When the CPU encounters a conditional branch, it can’t know whether the branch is taken until the condition is computed, so it doesn’t know which instruction to read next, and has to guess, using a technique called branch prediction. In a case like binary search, the branch direction will be unpredictably different at each step, so it’s likely that half the predictions will be wrong. Branch prediction is often ineffective in searching and sorting algorithms (such as the one used in a min-heap), because the cost of guessing wrong is larger than the improvement from guessing correctly. When the branch predictor guesses wrong, it must throw away the work it did after assuming the predicted value, and start again from the path that was actually taken - this is called a pipeline flush.

To find this issue, we profiled our benchmarks using the branch-misses performance counter, which records stack traces where the branch predictor guesses wrong. We then visualized the results with [Google pprof](https://github.com/google/pprof), as shown below:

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


Recall that the original MessageQueue code used a singly-linked list for the ordered queue. Insertion would traverse the list in sorted order as a linear search, stopping at the first element that’s past the point of insertion and linking the new Message ahead of it. Removal from the head simply required unlinking the head. Whereas DeliQueue uses a min-heap, where mutations require reordering some elements (sifting up or down) with logarithmic complexity in a balanced data structure, where any comparison has an even chance of directing the traversal to a left child or to a right child. The new algorithm is asymptotically faster, but exposes a new bottleneck as the search code stalls on branch misses half the time.

Realizing that branch misses were slowing down our heap code, we optimized the code using branch-free programming:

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

To understand the optimization, [disassemble the two examples in Compiler Explorer](https://godbolt.org/z/bvGh7aadG) and use [LLVM-MCA](https://llvm.org/docs/CommandGuide/llvm-mca.html), a CPU simulator that can generate an [estimated timeline of CPU cycles](https://godbolt.org/z/EYxn6MasE).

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

Note the one conditional branch, b.le, which avoids comparing the insertSeq fields if the result is already known from comparing the when fields.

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

Here, the branchless implementation takes fewer cycles and instructions than even the shortest path through the branchy code - it’s better in all cases. The faster implementation plus the elimination of mispredicted branches resulted in a 5x improvement in some of our benchmarks!

However, this technique is not always applicable. Branchless approaches generally require doing work that will be thrown away, and if the branch is predictable most of the time, that wasted work can slow your code down. In addition, removing a branch often introduces a data dependency. Modern CPUs execute multiple operations per cycle, but they can’t execute an instruction until its inputs from a previous instruction are ready. In contrast, a CPU can speculate about data in branches, and work ahead if a branch is predicted correctly.

### Testing and Validation

Validating the correctness of lock-free algorithms is notoriously difficult!

In addition to standard unit tests for continuous validation during development, we also wrote rigorous stress tests to verify queue invariants and to attempt to induce data races if they existed. In our test labs we could run millions of test instances on emulated devices and on real hardware.

With [Java ThreadSanitizer](https://github.com/google/java-thread-sanitizer) (JTSan) instrumentation, we could use the same tests to also detect some data races in our code. JTSan did not find any problematic data races in DeliQueue, but - surprisingly -actually detected two concurrency bugs in the Robolectric framework, which we promptly fixed.

To improve our debugging capabilities, we built new analysis tools. Below is an example showing an issue in Android platform code where one thread is overloading another thread with Messages, causing a large backlog, visible in Perfetto thanks to the MessageQueue instrumentation feature that we added.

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


To enable MessageQueue tracing in the system_server process, include the following in your Perfetto configuration:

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

## Impact

DeliQueue improves system and app performance by eliminating locks from MessageQueue.

Synthetic benchmarks: multi-threaded insertions into busy queues is up to 5,000x faster than the legacy MessageQueue, thanks to improved concurrency (the Treiber stack) and faster insertions (the min-heap).

In Perfetto traces acquired from internal beta testers, we see a reduction of 15% in app main thread time spent in lock contention.

On the same test devices, the reduced lock contention leads to significant improvements to the user experience, such as:

-4% missed frames in apps.

-7.7% missed frames in System UI and Launcher interactions.

-9.1% in time from app startup to the first frame drawn, at the 95%ile.

### Next steps

DeliQueue is rolling out to apps in Android 17. App developers should review preparing your app for the new lock-free MessageQueue on the Android Developers blog to learn how to test their apps.

### References

[1] Treiber, R.K., 1986. Systems programming: Coping with parallelism. International Business Machines Incorporated, Thomas J. Watson Research Center.

[2] Goetz, B., Peierls, T., Bloch, J., Bowbeer, J., Holmes, D., & Lea, D. (2006). Java Concurrency in Practice. Addison-Wesley Professional.
