# 源码调研：BufferQueue dequeueBuffer() 阻塞与唤醒机制

📅 2026-04-15 | AIW · 每日源码调研

## 盲区来源
- **关联章节**：§2.13 图形缓冲区管理、§2.5 MainThread 与 RenderThread 协作、§7.2 卡顿分析方法论
- **重要程度**：高
- **原始描述**：dequeueBuffer() 在所有 slot 被占用时会阻塞 producer 线程。AOSP 使用 mDequeueCondition（ConditionVariable）实现等待/唤醒。消费者 releaseBuffer() 后通过 mDequeueCondition.notify_all() 唤醒等待的 producer。这个机制直接关联 RenderThread 卡在 dequeueBuffer() 的根因分析，当前章节完全缺失。

## 核心发现

BufferQueue 的 dequeueBuffer() 阻塞本质是**同步模式下的条件变量等待**。Producer 线程在 `waitForFreeSlotThenRelock()` 中通过 `mDequeueCondition.wait_for()` 或 `mDequeueCondition.wait()` 主动阻塞，直到 Consumer 侧调用 `releaseBuffer()` → `mDequeueCondition.notify_all()` 唤醒。

阻塞触发的精确条件是：**dequeuedCount >= mMaxDequeuedBufferCount**（默认 1）。Jank 场景下，SurfaceFlinger/HWC 持有 Buffer 时间变长，导致 releaseBuffer 延迟，进而导致 mFreeBuffers 为空，Producer 线程在 RenderThread 上等待——这就是"RenderThread 卡在 dequeueBuffer"的根因。

## 源码分析

### 1. 阻塞入口：waitForFreeSlotThenRelock()

**源码位置**：`frameworks/native/libs/gui/BufferQueueProducer.cpp`，行 297–399

**关键调用链**：

```
dequeueBuffer() [l426]
  └─> waitForFreeSlotThenRelock(FreeSlotCaller::Dequeue, ...) [l297]
        ├─> 遍历 mActiveBuffers，统计 dequeuedCount / acquiredCount
        ├─> 检查 dequeuedCount >= mMaxDequeuedBufferCount → return INVALID_OPERATION
        ├─> 查找 free slot（getFreeBufferLocked / getFreeSlotLocked）
        ├─> found == INVALID_SLOT || tooManyBuffers → tryAgain = true
        └─> tryAgain == true 时进入等待：
              ├─ mDequeueBufferCannotBlock || mAsyncMode → return WOULD_BLOCK
              ├─ mDequeueTimeout >= 0 → mDequeueCondition.wait_for(..., timeout) → TIMED_OUT
              └─ mDequeueTimeout < 0  → mDequeueCondition.wait(lock)  [l398]
```

**关键代码段**（waitForFreeSlotThenRelock 等待逻辑）：

```cpp
// frameworks/native/libs/gui/BufferQueueProducer.cpp, 行 385–399
#if COM_ANDROID_GRAPHICS_LIBGUI_FLAGS(BUFFER_RELEASE_CHANNEL)
            if (status_t status = waitForBufferRelease(lock, mDequeueTimeout);
                status == TIMED_OUT) {
                return TIMED_OUT;
            }
#else
            if (mDequeueTimeout >= 0) {
                std::cv_status result = mCore->mDequeueCondition.wait_for(lock,
                        std::chrono::nanoseconds(mDequeueTimeout));
                if (result == std::cv_status::timeout) {
                    return TIMED_OUT;
                }
            } else {
                mCore->mDequeueCondition.wait(lock);
            }
#endif
```

**两个阻塞条件的具体语义**：

- **条件一（mMaxDequeuedBufferCount）**：Producer 不允许 dequeue 超过此数量的 Buffer。默认值为 1，即最多只有 1 个 Buffer 处于 DEQUEUED 状态。超过此限制直接返回 `INVALID_OPERATION`（在非阻塞模式下返回 `WOULD_BLOCK`）。
- **条件二（tooManyBuffers）**：`mQueue.size() > maxBufferCount`。当 Consumer 来不及消费、队列积压时，Producer 也必须等待，防止内存溢出。

### 2. 唤醒出口：releaseBuffer() 与 notify_all()

**源码位置**：`frameworks/native/libs/gui/BufferQueueConsumer.cpp`，行 480–591

Consumer 释放 Buffer 时的完整调用链：

```
releaseBuffer(slot, frameNumber, releaseFence, ...) [l480]
  ├─> 检查 frameNumber 一致性（STALE_BUFFER_SLOT if mismatch）
  ├─> 检查 slot 状态必须是 ACQUIRED（否则 BAD_VALUE）
  ├─> mSlots[slot].mFence = releaseFence          [l534]
  ├─> mSlots[slot].mBufferState.release()          [l535]
  │     → BufferState.mAcquireCount--（ACQUIRED → FREE）
  ├─> mCore->mActiveBuffers.erase(slot)
  ├─> mCore->mFreeBuffers.push_back(slot)         [l542]
  ├─> 有 listener 时触发 onBufferReleased() 回调
  └─> 唤醒等待的 Producer：
#if COM_ANDROID_GRAPHICS_LIBGUI_FLAGS(BUFFER_RELEASE_CHANNEL)
        mCore->notifyBufferReleased();              [l566]
#else
        mCore->mDequeueCondition.notify_all();      [l568]
#endif
```

**关键代码段**（releaseBuffer 末尾的 notify_all）：

```cpp
// frameworks/native/libs/gui/BufferQueueConsumer.cpp, 行 565–591
        if (mCore->mBufferReleasedCbEnabled) {
            listener = mCore->mConnectedProducerListener;
        }
        BQ_LOGV("releaseBuffer: releasing slot %d", slot);

#if COM_ANDROID_GRAPHICS_LIBGUI_FLAGS(BUFFER_RELEASE_CHANNEL)
        mCore->notifyBufferReleased();
#else
        mCore->mDequeueCondition.notify_all();
#endif

        VALIDATE_CONSISTENCY();
    } // Autolock scope

    // Call back without lock held
    if (listener != nullptr) {
        listener->onBufferReleased();
    }
```

### 3. mDequeueCondition 的定义与语义

**源码位置**：`frameworks/native/libs/gui/include/gui/BufferQueueCore.h`，行 302–304

```cpp
// mDequeueCondition is a condition variable used for dequeueBuffer in
// synchronous mode.
mutable std::condition_variable mDequeueCondition;
```

关键约束（来自 BufferQueueCore.h 行 291–302 注释）：

> "mDequeueCondition must be broadcast whenever mMaxDequeuedBufferCount, mMaxAcquiredBufferCount, mMaxBufferCount, mAsyncMode, or mDequeueBufferCannotBlock changes."

这意味着 notify_all 的触发点不止 releaseBuffer 一个：

| 触发点 | 代码位置 | 触发条件 |
|--------|----------|----------|
| `releaseBuffer()` | BQC l568 / BQC l307 | Consumer 归还 Buffer 到 FREE 状态 |
| `notifyBufferReleased()` | BQC l566 | BUFFER_RELEASE_CHANNEL 路径，间接触发 |
| `setMaxDequeuedBufferCount()` | BQP l692 | mMaxDequeuedBufferCount 缩小（delta < 0） |
| `setAsyncMode()` | BQP | async 模式切换 |

### 4. BufferState 状态机与计数约束

**源码位置**：`frameworks/native/libs/gui/include/gui/BufferSlot.h`，行 34–102

Buffer 有 4 种互斥状态：

```
         | mShared | mDequeueCount | mQueueCount | mAcquireCount |
FREE     |  false  |       0       |      0       |       0       |
DEQUEUED |  false  |       1       |      0       |       0       |
QUEUED   |  false  |       0       |      1       |       0       |
ACQUIRED |  false  |       0       |      0       |       1       |
```

**mMaxDequeuedBufferCount 默认值为 1**（BufferQueueCore.cpp 构造函数初始化，行 131）。这意味着：默认情况下，如果 Producer 已经 dequeue 了 1 个 Buffer 且尚未 queue 回去，第二次 dequeueBuffer 调用就会触发等待。

### 5. Fence 在 dequeue/queue 中的角色

**源码位置**：`frameworks/native/libs/gui/BufferQueueProducer.cpp`，行 630–636

dequeueBuffer 向 Producer 返回上一个 Consumer 留下的 release fence：

```cpp
// BufferQueueProducer.cpp, 行 630–636
        *outFence = (mCore->mSharedBufferMode &&
                mCore->mSharedBufferSlot == found) ?
                Fence::NO_FENCE : mSlots[found].mFence;
#if !COM_ANDROID_GRAPHICS_LIBGUI_FLAGS(BQ_GL_FENCE_CLEANUP)
        mSlots[found].mEglFence = EGL_NO_SYNC_KHR;
#endif
        mSlots[found].mFence = Fence::NO_FENCE;  // 清空旧 fence
```

**语义**：Producer 在拿到 Buffer 后、写入新内容前，**必须等待 `outFence` signal**，确保上一个 Consumer（SurfaceFlinger/HWC）已经完成对这块内存的访问。如果上一帧的 release fence 还没 signal，说明 GPU/HWC 还在读这块内存，直接写入会导致数据竞争。

release fence 的来源：由 Consumer（SurfaceFlinger）在 `releaseBuffer()` 时传入（`BufferQueueConsumer.cpp` 行 480 参数 `releaseFence`），通常是 GPU/HWC 完成的信号。

## 版本差异

**Android 14 引入 BUFFER_RELEASE_CHANNEL 路径**（COM_ANDROID_GRAPHICS_LIBGUI_FLAGS 编译标志）：

- 旧路径（默认）：直接调用 `mDequeueCondition.notify_all()`
- 新路径：调用 `mCore->notifyBufferReleased()`，触发 Producer 侧的 `IProducerListener.onBufferReleased()` 回调，Producer 可以主动管理 Buffer 释放时机，减少不必要的内核 condition variable 唤醒

**Android 12+ async mode 默认启用**：`mAsyncMode` 为 true 时，`dequeueBuffer` 在队列满时返回 `WOULD_BLOCK` 而非阻塞——这是视频/游戏等低延迟场景的优化。

## 性能影响

### RenderThread 卡在 dequeueBuffer 的根因建模

```
正常帧：
RenderThread.dequeueBuffer() → GPU 渲染 → queueBuffer()
                                    ↑
SurfaceFlinger 正常节奏：acquireBuffer() → 合成 → releaseBuffer() 
                                                     → mDequeueCondition.notify_all()
                                                     → RenderThread 被 unblock

Jank 帧：
SurfaceFlinger/HWC 合成耗时 > 16ms
  → releaseBuffer() 延迟
  → mFreeBuffers 为空（所有 Buffer 在 DEQUEUED 或 ACQUIRED 状态）
  → RenderThread.dequeueBuffer() 调用 waitForFreeSlotThenRelock()
  → mDequeueCondition.wait(lock) 阻塞
  → 本帧无法渲染，后续帧也延迟
```

**关键指标**：
- `dequeuedCount` 达到 `mMaxDequeuedBufferCount`（默认 1）→ 触发 dequeue 阻塞
- `mDequeueTimeout >= 0`（默认 -1，即无限等待）→ 不会 TIMED_OUT，会一直等到 releaseBuffer
- 双缓冲（2 个 BufferSlot）时：Producer 可以同时持有 1 个正在渲染的 + 1 个正在显示的，第 3 帧才会阻塞

### Perfetto 观测点

| track / event | 含义 | 定位方式 |
|---------------|------|----------|
| `SurfaceFlinger` 主线程 slice `releaseBuffer` | Consumer 释放 Buffer 的耗时 | 看到 releaseBuffer 耗时长 |
| `RenderThread` 主线程 slice `dequeueBuffer` | Producer 等待 Buffer 的耗时 | 看到 dequeueBuffer 阻塞 |
| `dEQHj...` 或 `message payload` 中的 wait 事件 | condition_variable 等待时长 | 量化阻塞时间 |
| BufferSlot 状态 track（若有） | 当前 Buffer 数量和状态 | 确认是否达到上限 |

## 源码文件索引

| 文件路径 | 关键内容 | 版本 |
|----------|---------|------|
| `frameworks/native/libs/gui/BufferQueueProducer.cpp` | dequeueBuffer()、waitForFreeSlotThenRelock() | android-main |
| `frameworks/native/libs/gui/BufferQueueConsumer.cpp` | releaseBuffer()、mDequeueCondition.notify_all() | android-main |
| `frameworks/native/libs/gui/include/gui/BufferQueueCore.h` | mDequeueCondition、mMaxDequeuedBufferCount 定义 | android-main |
| `frameworks/native/libs/gui/include/gui/BufferSlot.h` | BufferState 状态机、isDequeued/isAcquired | android-main |
| `frameworks/native/libs/gui/BufferQueueCore.cpp` | BufferQueueCore 构造函数、notify_all 调用点 | android-main |

## 信息源

1. [AOSP BufferQueueProducer.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/libs/gui/BufferQueueProducer.cpp) — dequeueBuffer 阻塞入口源码 **[一手：源码]**
2. [AOSP BufferQueueConsumer.cpp](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/libs/gui/BufferQueueConsumer.cpp) — releaseBuffer 唤醒链路源码 **[一手：源码]**
3. [AOSP BufferQueueCore.h](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/libs/gui/include/gui/BufferQueueCore.h) — mDequeueCondition 定义与约束注释 **[一手：源码]**
4. [AOSP BufferSlot.h](https://android.googlesource.com/platform/frameworks/native/+/refs/heads/main/libs/gui/include/gui/BufferSlot.h) — BufferState 状态机定义 **[一手：源码]**
5. [source.android.com: Graphics architecture](https://source.android.com/docs/core/graphics/arch-bq-gralloc) — BufferQueue 在 Android 图形架构中的角色 **[一手：官方文档]**

## 未验证/待深入

- `notifyBufferReleased()` 的完整实现链（BUFFER_RELEASE_CHANNEL 路径），需要进一步抓取 BufferQueueCore.cpp 中该方法的源码
- Perfetto 中 condition_variable 等待的具体 atrace 事件名称（可能需要实测 trace 验证）
- Jank 场景下 RenderThread 被 unblock 后，是否会立即继续渲染，还是需要等待下一帧 VSync
