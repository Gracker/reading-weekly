# 安卓17版本上google引入了无锁消息队？老版本MessageQueue的锁解密剖析

## 背景：

这两天学员朋友们在vip群都在讨论google官方发布的blog：安卓17版本上google引入了无锁消息队，提升手机流畅度的文章。

原文地址（可能国内无法访问）：

https://android-developers.googleblog.com/2026/02/under-hood-android-17s-lock-free.html

谷歌在2026年宣布，安卓17系统将通过引入DeliQueue系统显著提升手机的流畅度，减少用户在日常操作中遇到的卡顿和滑动不流畅问题。新系统的核心改进在于优化了MessageQueue的内存锁定机制，从而缩短了软件线程之间的等待时间。 

![Android 17 DeliQueue scheduler reducing missed frames in the UI frame timeline](images/01.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：ANDROID；17；公众号 · 千里马学框架。此图是 Android 17 主题装饰，不是帧时间轴或性能结果；原网页 alt 描述与实际画面不符，不能据 alt 编造 DeliQueue 调度图。

</details>

## 原来MessageQueue锁的核心痛点：

底层原理:Android17 的无锁消息队 

Under the hood: Android 17's lock-free MessageQueue

![在这里插入图片描述](images/02.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

问题：锁竞争和优先级反转

旧版消息队列（MessageQueue）是一个优先级队列，由单个锁保护。如果后台线程在主线程执行队列维护时发送消息，则后台线程会阻塞主线程。

当两个或多个线程竞争使用同一个锁时，这称为锁争用。这种争用会导致优先级反转，进而造成用户界面卡顿和其他性能问题。

当高优先级线程（例如 UI 线程）需要等待低优先级线程时，就会发生优先级反转。请考虑以下序列：

1. 一个优先级较低的后台线程获取MessageQueue锁，以便发布它所完成的工作结果。
2. 中等优先级线程变为可运行状态，内核调度器为其分配 CPU 时间，抢占低优先级线程。
3. 高优先级UI 线程完成当前任务后尝试从队列中读取数据，但由于低优先级线程持有锁而被阻塞。

低优先级线程阻塞了 UI 线程，而中等优先级的工作又进一步延迟了 UI 线程。

图示标签：Priority（优先级）；High、Medium、Low（高、中、低）；Task L、Task H、Task M、Task H；L locks；H tries to take lock, but blocked by L；M interrupts L, delaying H；L releases；H is unblocked；Time。水印：公众号 · 千里马学框架。

图意说明（本次补写）：L 获取锁后，H 因等待该锁而阻塞，M 抢占 L 会间接延长 H 的等待；L 释放后 H 解除阻塞。图中没有耗时刻度，不能算出延迟，也不能视为一次实测。截图首段的中文因果表达不够清楚，后续编号序列才明确列出了谁持锁、谁等待。

</details>

**学员提出疑问：**

请问具体MessageQueue中的锁具体在哪里体现的呢？马哥方便贴出一下相关的源码么，只是看到文章写的MessageQueue有锁竞争，但是没注意看哪里有锁，还有MessageQueue应该也还有native代码吧，也有锁么？

![在这里插入图片描述](images/03.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写（合并换行）：请问具体MessageQueue中的锁具体在哪里体现的呢？ 马哥方便贴出一下相关的源码么，只是看到文章写的MessageQueue有锁竞争，但是没注意看哪里有锁，还有MessageQueue应该也还有native代码吧，也有锁么？


</details>

下面来带大家剖析一下MessageQueue的相关锁到底在哪里，对相关源码进行剖析。

## MessageQueue的java部分锁lock展示：

正常java端进行发送消息，都是只需要有一个Handler调用sendMessage方法就可以，不管任何线程都可以调用Handler的sendMessage方法进行消息发送。

frameworks/base/core/java/android/os/Handler.java

```java
    /**
     * Pushes a message onto the end of the message queue after all pending messages
     * before the current time. It will be received in {@link #handleMessage},
     * in the thread attached to this handler.
     *  
     * @return Returns true if the message was successfully placed in to the 
     *         message queue.  Returns false on failure, usually because the
     *         looper processing the message queue is exiting.
     */
    public final boolean sendMessage(@NonNull Message msg) {
        return sendMessageDelayed(msg, 0);
    }
```

注意：post消息其实也是最后调用到了sendMessage相关方法

```java
    /**
     * Causes the Runnable r to be added to the message queue.
     * The runnable will be run on the thread to which this handler is 
     * attached. 
     *  
     * @param r The Runnable that will be executed.
     * 
     * @return Returns true if the Runnable was successfully placed in to the 
     *         message queue.  Returns false on failure, usually because the
     *         looper processing the message queue is exiting.
     */
    public final boolean post(@NonNull Runnable r) {
       return  sendMessageDelayed(getPostMessage(r), 0);
    }
```

这里会调用到sendMessageDelayed

```java
    public final boolean sendMessageDelayed(@NonNull Message msg, long delayMillis) {
        if (delayMillis < 0) {
            delayMillis = 0;
        }
        return sendMessageAtTime(msg, SystemClock.uptimeMillis() + delayMillis);
    }
```

这里又会调用到sendMessageAtTime方法

```java
    public boolean sendMessageAtTime(@NonNull Message msg, long uptimeMillis) {
        MessageQueue queue = mQueue;

        return enqueueMessage(queue, msg, uptimeMillis);//调用到enqueueMessage
    }
```

再看看enqueueMessage方法

```java
    private boolean enqueueMessage(@NonNull MessageQueue queue, @NonNull Message msg,
            long uptimeMillis) {
        msg.target = this;
        msg.workSourceUid = ThreadLocalWorkSource.getUid();

        if (mAsynchronous) {
            msg.setAsynchronous(true);
        }
        return queue.enqueueMessage(msg, uptimeMillis);//这里最后调用到MessageQueue的enqueueMessage方法
    }
```

再看看MessageQueue的enqueueMessage方法：

frameworks/base/core/java/android/os/MessageQueue.java

```java
boolean enqueueMessage(Message msg, long when) {
        if (msg.target == null) {
            thrownew IllegalArgumentException("Message must have a target.");
        }

        synchronized (this) {//这里是锁
       

            msg.markInUse();
            msg.when = when;
            Message p = mMessages;
            boolean needWake;
            if (p == null || when == 0 || when < p.when) {
                // New head, wake up the event queue if blocked.
                msg.next = p;
                mMessages = msg;
                needWake = mBlocked;
            } else {
                // Inserted within the middle of the queue.  Usually we don't have to wake
                // up the event queue unless there is a barrier at the head of the queue
                // and the message is the earliest asynchronous message in the queue.
                needWake = mBlocked && p.target == null && msg.isAsynchronous();
                Message prev;
                for (;;) {
                    prev = p;
                    p = p.next;
                    if (p == null || when < p.when) {
                        break;
                    }
                    if (needWake && p.isAsynchronous()) {
                        needWake = false;
                    }
                }
                msg.next = p; // invariant: p == prev.next
                prev.next = msg;
            }

            // We can assume mPtr != 0 because mQuitting is false.
            if (needWake) {
                nativeWake(mPtr);
            }
        }
        returntrue;
    }
```

## MessageQueue的native部分锁lock展示：

看看native层面如何发送Message

![在这里插入图片描述](images/04.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写（源码截图；红色下划线为标注，不属于代码）：

```cpp
sp<Looper> mLooper = new Looper(true);//构建Looper对象
sp<LooperThread> mLooperThread = new LooperThread(mLooper.get());//使用该Looper构建对应的Thread
mLooperThread->run("LooperThreadTest");//让Thread运行, 让Looper进行循环

//-------------------开始使用自带Message进行消息传递，也就是使用的fd其实是Looper自带的mWakeEventFd
sp<MyMessageHandler> handler = new MyMessageHandler();
printf("[Thread=%d] sendMessage message.what=%d \n", gettid(), 1);
mLooper->sendMessage(handler, Message(1));//主线程发送消息
sleep(1);
```

水印：公众号 · 千里马学框架。注释的横线经原图局部放大核对为 19 条；截图未展示类定义，不能把它当作完整可编译程序。

</details>

可以看到主要调用是sendMessage方法 system/core/libutils/Looper.cpp

```cpp
void Looper::sendMessage(const sp<MessageHandler>& handler, const Message& message) {
    nsecs_t now = systemTime(SYSTEM_TIME_MONOTONIC);
    sendMessageAtTime(now, handler, message);
}
```

在看看sendMessageAtTime方法

```cpp
void Looper::sendMessageAtTime(nsecs_t uptime, const sp<MessageHandler>& handler,
        const Message& message) {
    size_t i = 0;
    { // acquire lock
        AutoMutex _l(mLock);//这里也有一个锁保护

        size_t messageCount = mMessageEnvelopes.size();
        while (i < messageCount && uptime >= mMessageEnvelopes.itemAt(i).uptime) {
            i += 1;
        }

        MessageEnvelope messageEnvelope(uptime, handler, message);
        mMessageEnvelopes.insertAt(messageEnvelope, i, 1);

        // Optimization: If the Looper is currently sending a message, then we can skip
        // the call to wake() because the next thing the Looper will do after processing
        // messages is to decide when the next wakeup time should be.  In fact, it does
        // not even matter whether this code is running on the Looper thread.
        if (mSendingMessage) {
            return;
        }
    } // release lock

    // Wake the poll loop only when we enqueue a new message at the head.
    if (i == 0) {
        wake();
    }
}
```

可以看到在 Looper::sendMessageAtTime方法中对mMessageEnvelopes进行操作时候都是有lock进行保护的。

更多vip免费系统开发经典大厂面试题库获取，课程优惠购买成为vip学员进入vip群，积极讨论各种行业难点痛点疑难问题，答疑服务等。

请联系马哥微信：

![图片](images/05.webp)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：千里马学框架。中央为天空与建筑头像，主体为公开课程联系二维码。

</details>

目前所有专题课程如下：

1、经典fw的入门到精通实战八件套专题

![图片](images/06.webp)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

Android Framework入门到精通系列课程-千里马

基础专题合集：入门专题；实战专题；跨进程通讯专题；Input专题。

进阶专题合集：WMS/AMS深入开发专题；车载多屏互动实战专题；分屏pip自由窗口专题；Hal+Perfetto+SurfaceFlinger专题。

新课专题：车载手机互联高性能投屏专题；WMS新特性ShellTransition专题。

上到下依次变难。

马哥本人微信号：androidframework007

水印可见「号 · 千里马学框架」，部分被课程框和联系框遮挡，不补被挡的装饰文字。

</details>

详细课表：

[Android Framework开发rom实战合集课表/车载车机手机高级系统开发工程必会技能](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247484186&idx=1&sn=328a6efaf16b78b1029b3595be03268b)

2、新专题投屏实战专题

[车机手机投屏开发入门到精通实战课](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247486293&idx=1&sn=143ba7f76494d64c3e5ff3a1a42c5f24)

3、aosp15之wms过渡动画ShellTransition实战专题

[新课预告：ShellTransition项目实战专题aosp15版本](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247488592&idx=1&sn=a73ebf3db0ec19ba0395e6d3b0033ade)

4、安卓音频Audio子系统实战专题

[开学第一课：安卓音频框架Audio子系统实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247491623&idx=1&sn=02024a0adb7cec35f176dd6c70dd44f8)

5、车机手机三分屏实战专题

[2026第一课：安卓14-1车机手机三分屏实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247493265&idx=1&sn=ab2702442f609b7517443e144f4e9240)


<!-- recovery-editor-note:start -->
## 阅读校核说明（本次补写，非原作者正文）

原站同版 DOM 的代码中，`throw` 与 `new`、`return` 与 `true` 位于相邻着色 span 但中间没有空格，因此上面的来源留档保留 `thrownew`、`returntrue`。这不是可直接编译的 Java 写法；不能靠猜测改写作者原文，再声称恢复出了原版代码。正文八个代码块的换行、缩进与词序均从原站 `pre/code`、`br` 读取，未用 reader 压成的一长行替代。

独立核对 AOSP `android-14.0.0_r1`：[MessageQueue.java](https://android.googlesource.com/platform/frameworks/base/+/android-14.0.0_r1/core/java/android/os/MessageQueue.java) 的相应写法是 `throw new IllegalArgumentException(...)` 与 `return true;`。AOSP 的完整方法还含消息使用状态、队列退出等检查；文章选择的节选没有这些段落，不把本文节选冒充完整方法，也不自行补进来源正文。

Java `MessageQueue.enqueueMessage` 用 `synchronized (this)` 保护 `mMessages` 链表。[native Looper.cpp](https://android.googlesource.com/platform/system/core/+/android-14.0.0_r1/libutils/Looper.cpp) 则在 `Looper::sendMessageAtTime` 里用 `AutoMutex _l(mLock)` 保护 `mMessageEnvelopes`。这是不同的消息容器；Java Handler 的消息不会因为一次 `nativeWake` 就变成 native 容器里的那种 Message。本文只定位旧版锁，并未展开 Android 17 DeliQueue 的新算法，也未提供独立测量结果。
<!-- recovery-editor-note:end -->
