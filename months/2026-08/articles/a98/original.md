# 安卓性能绝版：Android卡顿掉帧问题分析之实战篇1-流程执行异常

安卓性能绝版：Android卡顿掉帧问题分析之实战篇1-流程执行异常

## 背景：

今天偶然想要回去看看老东家努比亚技术团队的性能优化实战文章，发现在简书上还找不到了，还好以前有进行相关的备份，这里再次分享出这个 "Android卡顿掉帧问题分析之实战篇" 干货文章，以防后续丢失彻底绝版，这里感谢老东家老同事的干货输出。

文章来源：简书 - Android卡顿掉帧问题分析之实战篇 （目前已经删除）

文章结构

1 流程执行异常

    1.1 system_server引起应用卡顿
    1.2 Input事件处理引起卡顿
    1.3 应用UI线程耗时引起卡顿
    1.4 SurfaceFlinger耗时引起卡顿

下面开始原版文章第一部分：

从系统工程师的总体角度来看，造成卡顿等性能问题的原因总体上大致分为三个大类：一类是**流程执行异常** ；二是**系统负载异常** ；三是**编译问题** 引起。

*** ** * ** ***

## 1 流程执行异常

在前文 Android 卡顿掉帧问题分析之原理篇的内容中，我们以滑动场景为例完整的分析了 Android 应用上帧显示的全流程（默认开启硬件绘制加速条件下）。下面我们用一张图来看看这个流程上可能引起卡顿、反应延迟等性能问题的点。![](articles/a98/images/a98-001.png)

!jank_reason.jpg

从上图可以看出，在 Android 应用上帧显示的各个流程上都可能出现问题导致出现卡顿、反应延迟等性能问题。下面我们分类来分析一下各个流程上可能的引起卡顿等性能问题的点。

### 1.1 system_server引起应用卡顿

**一、理论分析**

框架 system_server 进程内部的各个核心服务 AMS、WMS、PKMS 等，都有各自的对象锁和工作线程，各个服务运行时相互之间存在交互，可能出现某个线程持锁执行耗时操作而其它线程陷入长时间锁等待的情况。某些情况下当系统框架负载过重或流程出现异常情况下，其工作线程之间相互等锁的现象会非常严重。如果此时应用 App 的 UI 线程中有 Binder 请求，而系统框架内部处理请求的实现又恰好需要持锁，就可能间接导致应用 App 的 UI 线程阻塞在 Binder 请求，而引起 App 应用的卡顿问题。

**二、典型案例分析**

**问题描述** ：设备刚开机时，桌面左右滑动出现卡顿。

**问题分析** ：结合 Systrace 工具分析问题原因如下：![](articles/a98/images/a98-002.png)

!launcher_jank.jpg

从以上问题 Systrace 的分析可以看出，出现桌面滑动卡顿的原因是：

- 桌面应用的 UI 线程（tid:4927）中通过 Binder 请求访问框架 PKMS 服务的 getActivityInfo 接口查询 Activity 的相关信息时出现长时间阻塞；
- 而框架 PKMS 服务中处理此 Binder 请求的线程（tid:5271）逻辑需要持锁执行，而当前此锁对象的"锁池"中至少已经有 7 个线程都已经在等待这把锁，所以此线程进入锁对象的"锁池"中阻塞等待锁释放；
- 而此时持有该锁的线程为框架的 android.bg 工作线程（tid:2608），此线程中正持锁执行 IO 写磁盘等耗时操作，且线程的优先级较低，在刚开机阶段系统整体负载比较重的场景下，抢不到 CPU 执行时间片而长时间处于 Runnable 状态，导致运行时间较长。

**三、优化思路**

针对此类 system_server 内部的各种锁等待或流程异常导致的性能问题。Google 在历年的 Android 版本上也在不断针对优化，**通过优化流程尽量的减少流程中不必要的持锁或减小持锁范围** 。例如在 Android P 上推出的 LockFreeAnimation 无锁窗口动画，就实现了无需持有 WMS 锁播放窗口动画，从而极大减少窗口动画卡顿的概率；Android 12 上在 PackageManager 中，引入只读快照减少了 92% 的锁争用。另外各大手机厂商也会在自家的 ROM 系统上针对这种情况对框架作出持续的优化，**通过分析持锁等待的关系，找到问题源头的当前持锁线程，利用一些空间换时间的缓存方案或优化 CPU、IO 等资源的调度与分配，减少线程的持锁的时长，从而改善其它线程锁等待的时长** 。

### 1.2 Input事件处理引起卡顿

**一、理论分析**

从前面 Android 卡顿掉帧问题分析之原理篇文章中的分析我们知道，屏幕驱动上报的 Input 事件要经过框架的 InputReader 和 InputDispatcher 线程的读取与分发，然后通过 Socket 发送到应用进程中，再经过界面 View 控件树的层层分发后消费处理。这个过程中任意一个流程出现阻塞就能造成用户的触控操作得不到及时的响应，出现用户感知的系统反应延迟或卡顿现象。

**二、典型案例分析**

**问题描述** ：微博应用界面手势滑动退出时，界面卡住几秒钟才有反应。

**问题分析** ：结合 Systrace 工具分析问题原因如下：![](articles/a98/images/a98-003.png)

!input_jank.jpg

从以上问题 Systrace 的分析可以看出，退出应用界面时出现卡住几秒的原因：

- 首先看 Systrace 上 system_server 进程中标识 Input 事件分发的 "iq" 和 "oq" 队列的信息，可以看到框架 InputDispatcher 对事件的分发处理没有出现阻塞或漏报等异常情况；
- 从微博应用对应的 "wq" 队列可以看到，应用进程一直有没有完成处理消费的 Input 事件，说明问题在微博应用进程侧；
- 看 Systrace 上微博应用侧的信息，可以看到应用 UI 线程很长一段的 deliverInputEvent 的 tag（大概持续 2.5 秒左右），且 "aq：ime" 队列中显示有持续很长一段时间的事件处理逻辑。说明应该是在应用进程 UI 线程中判断 Input 事件类型为返回键的 Key 事件，所以先交给输入法应用进行处理，但是输入法进程一直没有完成处理，导致应用 UI 线程一直处于等待状态无法及时处理此 Input 事件，说明问题出现在输入法应用侧；
- 然后我们用 ps 命令查看当前输入法进程信息，发现输入法进程（pid：5897）当前的状态为 "D"，说明处于进程"冻结"的休眠状态，结合 Systrace 上显示的输入法进程的主线程信息显示，发现其确实是一直处于 Sleeping 状态。**所以此问题出现的原因就是因为输入法进程被异常"冻结"导致的** 。和负责维护进程"冻结"功能的同事沟通并分析日志后发现，问题的原因是用户安装并设置了新的输入法应用，进程"冻结"模块没有成功识别，将其认定为普通后台进程所以进行了"冻结"从而导致了异常。

到此还剩一个疑问就是为什么输入法进程都被"冻结"而休眠了，应用 UI 线程在等待 2.5 秒后还是能继续往下处理 Input 事件，并成功退出应用 Activity 界面呢？原因就是应用 UI 线程进入等待输入法处理 Input 事件时会设置一个超时，这个时长就是 2.5 秒，如果超时后输入法进程还是没有处理完，就会强行结束等待的逻辑，由应用 UI 线程继续往下处理 Input 事件。相关源码如下所示：

```java
/*frameworks/base/core/java/android/view/inputmethod/InputMethodManager.java*/

/**
 * Timeout in milliseconds for delivering a key to an IME.
 */
static final long INPUT_METHOD_NOT_RESPONDING_TIMEOUT = 2500;

// Must be called on the main looper
int sendInputEventOnMainLooperLocked(PendingEvent p) {
    if (mCurChannel != null) {
        ...
        if (mCurSender.sendInputEvent(seq, event)) {
            ...
            Message msg = mH.obtainMessage(MSG_TIMEOUT_INPUT_EVENT, seq, 0, p);
            msg.setAsynchronous(true);
            mH.sendMessageDelayed(msg, INPUT_METHOD_NOT_RESPONDING_TIMEOUT); // 1. 处理Input事件时设置一个2500ms的超时检查
            return DISPATCH_IN_PROGRESS;
        }
        ...
    }
    return DISPATCH_NOT_HANDLED;
}

case MSG_TIMEOUT_INPUT_EVENT: {
    finishedInputEvent(msg.arg1, false, true); // 2. 时间到之后如果输入法还是没有完成Input事件处理，则强行结束输入法对事件的处理逻辑
    return;
}
```

**三、优化思路**

对用户触控事件的响应速度直接关系到用户对交互设备性能体验的感知，所以一直以来都是系统性能优化工作的重中之重。多年来谷歌，包括 SOC 厂商都有针对系统 Input 事件的处理流程作出优化，以提升触控响应速度。例如高通基线上在 2018 年左右就有一笔提交，优化应用进程侧的 Input 事件处理流程，大概思路就是识别应用 UI 线程中收到第一个 ACTION_DOWN 的 Touch 事件后，调用 sendMessageAtFrontOfQueue 接口在应用 UI 线程的消息队列的最前面插入一帧 doFrame 绘制任务，这样界面不用等待下一个 Vsync 的信号的到来就能直接上帧显示，从而减少整个 Input 触控事件的响应延迟。从 Systrace 上表现如下图所示：![](articles/a98/images/a98-004.png)

!OPTS_INPUT.png

国内各大手机厂商也有各自的优化方案。比如硬件上采用触控采样率更高的屏幕，屏幕触控采样率达到 240HZ 甚至 480HZ。再比如监控到触控事件后提升 CPU 主频，提升触控事件处理相关线程和渲染线程的优先级等方式，从而优化事件触控响应速度。而对于应用 APP 开发者来说，需要做的就是避免在 Input 触控事件的分发处理流程中执行耗时操作，以免引起触控延迟或卡顿等性能问题。

### 1.3 应用UI线程耗时引起卡顿

**一、理论分析**

这部分逻辑主要由应用 APP 开发者控制。根据前文 Android 卡顿掉帧问题分析之原理篇中的分析可知，UI 线程耗时过长必然会导致 Vsync 周期内应用上帧出现超时。特别是屏幕高刷时代的到来，留给应用 UI 线程处理上帧任务的时长越来越短。例如 120HZ 的高刷屏幕配上，一个 Vsync 信号周期已经缩短到 8ms 左右。这要求应用 APP 开发者能写出更加高性能质量的代码。应用 UI 线程耗时引起的卡顿往往涉及的因素比较多，下面列举一些常见原因：

- **UI 线程消息队列中存在除 doFrame 绘制任务外的其它耗时任务** ，导致 Vsync 信号到来后，无法及时触发 UI 线程执行 doFrame 绘制上帧任务，而导致掉帧。例如界面布局 XML 文件的 inflate 解析，如果界面布局文件比较复杂，就会有大量的 IO 与反射等耗时操作。又或者 UI 线程中有 decodeBitmap 解析大图片的耗时操作。
- **UI 帧的 doFrame 绘制任务处理耗时过长导致掉帧** 。最常见的问题就是应用界面布局存在过度绘制，导致 measure/layout/draw 任务的计算复杂度成倍上升。再比如应用界面布局中的部分 View 控件层面如果关闭了硬件绘制加速，就会触发 View#buildDrawingCache 的耗时操作，从而导致整个 draw 动作耗时过长而引起掉帧。
- **UI 线程存在大量的阻塞等待导致上帧超时** 。UI 线程陷入阻塞等待，常见的原因就是跨进程的 Binder 调用阻塞和进程内的同步锁竞争等待。还有一类情况就是频繁的 GC 内存回收引起（一般为进程内存抖动或内存泄露引起）。

**二、典型案例分析**

**问题描述** ：三方应用书旗小说界面上下滑动严重掉帧卡顿。

**问题分析** ：结合 Systrace 工具分析问题原因如下：![](articles/a98/images/a98-005.png)

!buildDrawingCache_jank.png

从 Systrace 上可以看到，应用 UI 线程上帧的 doFrame 流程中主要耗时点在 buildDrawingCache 的流程上。下面我们结合源码来看看什么情况下 draw 流程中会出现 buildDrawingCache 的动作：

```java
/*frameworks/base/core/java/android/view/View.java*/

public RenderNode updateDisplayListIfDirty() {
    ...
    if (layerType == LAYER_TYPE_SOFTWARE) { // 判断View的layerType为LAYER_TYPE_SOFTWARE，也就是关闭了硬件绘制加速，执行buildDrawingCache
        buildDrawingCache(true);
        ...
    } else {
        ...
        draw(canvas); // 走硬件绘制加速的流程
        ...
    }
    ...
}
```

从代码可以看出当判断某个 View 控件的 layerType 为 LAYER_TYPE_SOFTWARE，也就是关闭了硬件绘制加速的情况下，就会触发走到 buildDrawingCache 的耗时逻辑中。所以此问题就是由于书旗小说应用的界面布局中一个名为 OriWebViewEx 的 View 控件关闭了硬件绘制加速导致。

**问题描述** ：Twitter 应用界面上下滑动严重掉帧卡顿。

**问题分析** ：结合 Systrace 工具分析问题原因如下：![](articles/a98/images/a98-006.png)

!app block.png

从 Systrace 上可以看到，三方应用 Twitter 出现掉帧的主要原因是：其 UI 线程中存在大量耗时的 inflate 解析 xml 布局文件的操作，且出现问题时 UI 线程已经持续 Running 到 CPU 5 大核心上但是还是出现严重的上帧超时。

**三、优化思路**

**针对应用 UI 线程耗时引起卡顿的问题，原则就是尽量减轻 UI 线程的负担** 。针对不同的引起问题原因，常见的优化思路大致如下：

- **异步处理** ：各种耗时操作尽量放到子线程异步处理。比如使用 View 的异步线程 inflate 方案；decodeBitmap 加载图片的耗时操作移到子线程统一处理等。
- **逻辑优化** ：必须要在主线程执行的逻辑应尽量优化，减少计算频次，避免重复计算。比如采用约束布局解决嵌套过多的问题，避免过度绘制；优化应用的内存占用，避免内存泄露、内存抖动等问题，从而减少 GC 触发的次数；优化内部代码逻辑，尽量减少主线程陷入同步锁竞争等待的状态；原则上不要主动去关闭硬件绘制加速。
- **流程复用** ：能复用的逻辑尽量复用，以避免多次调用产生的性能开销。比如 ListView 的 Adapter 中实现 View 的复用，减少 View 的 inflate 执行次数。另外 UI 线程中 Binder 请求框架查询一些系统信息，能够一次查完就不要分多次执行。且查询结果应尽量缓存在内存中实现复用，避免多次反复的查询造成主线程频繁陷入 Binder 阻塞等待。

### 1.4 SurfaceFlinger耗时引起卡顿

**一、理论分析**

从前文的分析可以知道，SurfaceFlinger 在 Android 系统的整个图形显示系统中是起到一个承上、启下的作用，负责收集不同应用进程 Surface 的绘制缓存数据进行的合成，然后发送到显示设备。所以，如果 SurfaceFlinger 的处理流程上出现耗时或阻塞，必然会导致整个应用的上帧显示的流程出现超时而掉帧。特别是随着屏幕高刷时代的到来，Vsync 周期不断缩短，留给 SurfaceFlinger 处理的时间也越来越短，对 SurfaceFlinger 的性能提出了更高的要求。这也是谷歌、SOC 厂商包括各大手机厂商做系统性能优化的重点。

**二、典型案例分析**

**问题描述** ：设置 120HZ 高刷模式下，手机录屏、投屏场景下出现帧率下降。

**问题分析** ：结合 Systrace 工具分析问题原因如下：![](articles/a98/images/a98-007.png)

!sf_block.png

从 Systrace 上可以看到，开启录屏或投屏后，部分 Layer 需要采用效率更低的 GPU 合成方式（主要是因为高通平台 HWC 不支持回写），SurfaceFlinger 的主线程中需要实现 drawLayers 的动作，还需要将图层数据写入到 MediaCodec 缓存中，总体负载较高，导致在 8ms（120HZ 高刷模式下）内无法完成一帧数据的处理而出现帧率下降的问题。

**三、优化思路**

针对 SurfaceFlinger 引起的性能卡顿问题，常见的优化思路有：

- 谷歌通过 cpuset 的配置，默认场景下 SurfaceFlinger 只能使用 4 个 CPU 小核心运行；部分厂商会在投屏或录屏等负载比较重的场景下放开这个限制，让 SurfaceFlinger 进程能跑到 CPU 大核心上。
- 部分厂商在开启录屏的情况下，会锁定屏幕刷新率最高不超过 60HZ，以减轻 SurfaceFlinger 进程的压力。
- Android 12 上，谷歌就将各个应用对应的 BufferQueue 的管理工作移动到应用进程侧处理，以减轻 SurfaceFlinger 进程的负载。

学习fw和性能相关知识有啥疑问，请记得联系马哥本人或者在马哥vip群中进行讨论

更多vip干货独享知识，及面试定制指导上岸fw工程师服务，课程优惠购买成为vip学员进入vip群，积极讨论各种行业难点痛点疑难问题，答疑服务等。

请联系马哥微信：



[Android Framework开发rom实战合集课表/车载车机手机高级系统开发工程必会技能](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484186&idx=1&sn=328a6efaf16b78b1029b3595be03268b&scene=21#wechat_redirect)

[重大消息：Hal+perfetto-systrace+SurfaceFlinger合集新专题发布](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484600&idx=1&sn=93e94d1d122e2064dab0e9c80a538559&scene=21#wechat_redirect)

[重大消息：ShellTransition项目实战专题aosp15版本首发优惠获取](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247488639&idx=1&sn=4087a02af36442176c621451011b67fe&scene=21#wechat_redirect)

[开学第一课：安卓音频框架Audio子系统实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247491623&idx=1&sn=02024a0adb7cec35f176dd6c70dd44f8&scene=21#wechat_redirect)

[2026第一课：安卓14-1车机手机三分屏实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493265&idx=1&sn=ab2702442f609b7517443e144f4e9240&scene=21#wechat_redirect)
