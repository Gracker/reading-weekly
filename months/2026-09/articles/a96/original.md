# 重学安卓高版本SurfaceFlinger出现app/appSf/sf剖析及疑问解答

背景：前2年马哥在互联网开荒这块vsync的知识，有分享过这篇VSYNC-app/VSYNC-appS

## 背景：

前2年马哥在互联网开荒这块vsync的知识分享，有分享过这篇VSYNC-app/VSYNC-appSf/VSYNC-sf剖析剖析的文章。也是得到了广大网友的一致好评，同时也有的网友提出了一些疑问，这些疑问最经典要属"为啥要有这个app层面来使用这个sf的vsync呢？有啥意义?"

今天带大家来重温这一篇经典文章，也顺便把原来的疑问进行解答。

同时欢迎各位深入这块vsync同学一起讨论哈，大胆在评论区或者微信说出你的理解。

## 问题背景：

了解surfaceflinger的vsync同学都可能知道vsync属于一个节拍器，主要用来控制有节奏的渲染，不至于会产生什么画面撕裂等现象。 一般vsync都有会有2部分： app部分vsync，控制各个app可以有节奏的上帧 surfaceflinger部分vsync,控制surfaceflinger的一个合成画面送显示的节奏。

上面2部分其实大家了解vsync都知道，但是近期再看android 13的surfaceflinger trace时候发现有如下情况：

**老版本**   

systrace查看发现老版本其实只有app和sf的VSYNC情况![](articles/a96/images/a96-001.png)

**新版本**   

systrace出现了3个，多了一个VSYNC-appSf：![](articles/a96/images/a96-002.png)

这个地方就有学员朋友在群里问这个问题，刚好我近期也在修炼surfaceflinger相关，针对这个问题，其实大部分人我估计态度都是忽略哈，，网上也基本找不到答案，哪怕问人也很难问到哈。 那么这个VSYNC-appSf到底是啥，为啥老版本没有新版本会有这个？这个就是本blog要讲解的重点 。

## 线索追踪及官方解释

在对appSf的修改进行git log追踪时候发现有如下一个commit，这个commit有专门写明原因哈：

**appSf产生原因，官方解释：**

```text
SurfaceFlinger: decouple EventThread from SF wakeup

    Today we have two instances of EventThread:
    1. 'app' - used to wake up Choreographer clients
    2. 'sf' - used to wake up SF mian thead *and*
              Choreographer clients that uses sf instance

    Now this creates an ambiguity when trying to reason about the expected
    vsync time and deadline of 'sf' EventThread:
     - SF wakes up sfWorkDuration before a vsync and targets that vsync
     - Choreographer users wakes up with SF main thread but targets the
       vsync that happens after the next SF wakeup.

    To resolve this ambiguity we are decoupling SF wakeup from 'sf'
    EventThread. This means that Choreographer clients that uses 'sf'
    instance will keep using the EventThread but SF will be waking up
    directly by a callback with VSyncDispatch. This allows us to correct
    the expected vsync and deadline for both.

    Test: Interacting with the device and observe systraces
    Test: new unit test added to SF suite
    Bug: 166302754

    Change-Id: I76d154029b4bc1902198074c33d38ff030c4601b
```

不过比较遗憾哈，全是英文的，这个要看懂可能不难哈，但是要完全领悟贯通那就要很了解surfaceflinger的vsync了。不然那就只能停留在字面意思啦，根本无法理解精华。 下面马哥带大家来理解一下吧，都把相关翻译写下来啦，不一定全对哈。**带马哥注释理解**

```text
SurfaceFlinger: decouple EventThread from SF wakeup
//标题就是把EventThread分离出sf，大概意思就是不想让EventThread管sf相关vsync

  Today we have two instances of EventThread:
  //这个是解释修改前的现状和背景，目前有两个EventThread实例，一个app一个sf
  1. 'app' - used to wake up Choreographer clients //app的EventThread属于用来唤醒app端
  2. 'sf' - used to wake up SF mian thead *and*
            Choreographer clients that uses sf instance
 //sf的EventThread有2个责任，一个是自己来唤醒Sf的主线程，另一个也是关键一点，有对应的clients端也需要使用

 //下面讲述修改背景，本质就是说sf的EventThread因为有2个责任，一个是自己sf的唤醒，一个是client端唤醒，二者共用情况，可能会有时候排查vsync会有模棱两可的情况，即没办法准确确认vsync问题原因
  Now this creates an ambiguity when trying to reason about the expected
  vsync time and deadline of 'sf' EventThread:
   - SF wakes up sfWorkDuration before a vsync and targets that vsync
   - Choreographer users wakes up with SF main thread but targets the
     vsync that happens after the next SF wakeup.
  //为了解决这类可能导致模棱两可的情况，那么就需要吧sf的EventThread进行相关的分离，sf原本负责的2个功能拆开，把sf自己唤醒自己的转移到了直接让VSyncDispatch进行callback调用，另一个对于client端的功能就保留在EventThread中，这样就不会造成上面的模棱两可疑惑。也就是我们看到的会多了一个appSf
  To resolve this ambiguity we are decoupling SF wakeup from 'sf'
  EventThread. This means that Choreographer clients that uses 'sf'
  instance will keep using the EventThread but SF will be waking up
  directly by a callback with VSyncDispatch. This allows us to correct
  the expected vsync and deadline for both.

  Test: Interacting with the device and observe systraces
  Test: new unit test added to SF suite
  Bug: 166302754

  Change-Id: I76d154029b4bc1902198074c33d38ff030c4601b
```

总结一下： 简单说就是吧以前的sf的EventTread功能中，自己唤醒触发vsync的部分移除EventTread，让VSyncDispatch直接进行（后面有机会讲解vsync再深入分析），不在使用EventThread来搞对于的sf的vsync了。 但是sf还有一个功能就是对待客户端的，这个部分保留在EventTread中，变成我们看到的appSf

哈其实你是不是有点懂又还是没彻底领悟，特别是为啥sf还有两个功能？以前不是说了只是来产生sf的vsync么？正常哈，因为上面的结论其实都是相当于一个结论哈，要彻底理解还需要其他相关的补充哈。

## 千里马实战解读理解appSf

理解sf为啥会有两个功能，以前不是只有一个产生sf端的vsync么? 我们注意看看人家的解释哈：

```text
1. 'app' - used to wake up Choreographer clients
2. 'sf' - used to wake up SF mian thead *and*
          Choreographer clients that uses sf instance
```

sf另一个功能是 Choreographer clients 需要使用这个sf的EventThread,这里应该是大家最不可以理解的地方。这里看看上面的app也是用的Choreographer clients ，表面意识就是Choreographer的客户端，其实就是各个需要上帧的应用的Choreographer客户端。 那么这里说的 Choreographer clients that uses sf instance，难道是sf的也有对于的客户端吗？Choreographer也有直接指定sf这个EventTread线程的？哈哈其实确实有的具体可以看以下代码：

```java
private Choreographer(Looper looper, int vsyncSource) {
    mLooper = looper;
    mHandler = new FrameHandler(looper);
    mDisplayEventReceiver = USE_VSYNC
            ? new FrameDisplayEventReceiver(looper, vsyncSource)
            : null;
    mLastFrameTimeNanos = Long.MIN_VALUE;

    mFrameIntervalNanos = (long)(1000000000 / getRefreshRate());

    mCallbackQueues = new CallbackQueue[CALLBACK_LAST + 1];
    for (int i = 0; i <= CALLBACK_LAST; i++) {
        mCallbackQueues[i] = new CallbackQueue();
    }
    // b/68769804: For low FPS experiments.
    setFPSDivisor(SystemProperties.getInt(ThreadedRenderer.DEBUG_FPS_DIVISOR, 1));
}
```

大家注意没有这个Choreographer构造时候就有个vsyncSource，这个是不是大家都没有注意过哈，它到底有哪些值呢？

```java
/**
   * When retrieving vsync events, this specifies that the vsync event should happen at the normal
   * vsync-app tick.
   * <p>
   * Needs to be kept in sync with frameworks/native/include/gui/ISurfaceComposer.h
   */
  public static final int VSYNC_SOURCE_APP = 0;

  /**
   * When retrieving vsync events, this specifies that the vsync event should happen whenever
   * Surface Flinger is processing a frame.
   * <p>
   * Needs to be kept in sync with frameworks/native/include/gui/ISurfaceComposer.h
   */
  public static final int VSYNC_SOURCE_SURFACE_FLINGER = 1;
```

可以看到有两个 一个最常见的的app 另一个就是sf的 sf这个，也就是app端可以指定vsync是跟随surfaceflinger的合成vsync的，所以这里也就是被叫做Choreographer clients ，这里大家就可以理解了吧，具体有没有谁使用呢？ 可以看看有谁使用Choreographer getSfInstance方法:![](articles/a96/images/a96-003.png)

可以看到还是有一些场景就是使用的sf的vsync，自然使用vsync就会涉及到回调获取vsync和请求vsync。所以这里就是上面的说的client可能会使用相关的sf vsync情况，sf自身也有请求获取情况，所以这个两个业务混一起了，那确实有时候一些问题就不好排查了。

## 结合systrace验证

1、确定是不是真的有有clinet链接到了sf的EventThread 这个其实可以通过相关的dumpsys SurfaceFlinger来实现，看看是否appSf是否有对于的connection，不过比较遗憾哈，默认的dumpsys并没有吧appSf的EventThread打印，只打印了app的EventTread，所以这里就需要我们修改一下相关dumpsys如下：

```diff
test@test:~/nx563j_xiaomi/frameworks/native/services$ git diff surfaceflinger/SurfaceFlinger.cpp
diff --git a/services/surfaceflinger/SurfaceFlinger.cpp b/services/surfaceflinger/SurfaceFlinger.cpp
index b1b31bbd76..04f5b63dc0 100644
--- a/services/surfaceflinger/SurfaceFlinger.cpp
+++ b/services/surfaceflinger/SurfaceFlinger.cpp
@@ -5180,6 +5180,7 @@ void SurfaceFlinger::dumpVSync(std::string& result) const {
                   mDebugDisplayModeSetByBackdoor ? "yes" : "no");

     mScheduler->dump(mAppConnectionHandle, result);
+    mScheduler->dump(mSfConnectionHandle, result);//加入一行吧appSf相关EventTread信息也打一下
     mScheduler->dumpVsync(result);
     StringAppendF(&result, "mHWCVsyncPendingState=%s mLastHWCVsyncState=%s\n",
                   to_string(mHWCVsyncPendingState).c_str(), to_string(mLastHWCVsyncState).c_str());
```

结果如下：

```text
app: state=Idle VSyncState={displayId=0, count=548}//正常只有这个打印
  pending events (count=0):
  connections (count=16):
    Connection{0x747b86b730, VSyncRequest::None,1000}
    Connection{0x747b879e30, VSyncRequest::None,1000}
    Connection{0x747b86ffd0, VSyncRequest::None,1000}
    Connection{0x747b8784d0, VSyncRequest::None,1000}
    Connection{0x747b86c1b0, VSyncRequest::None,10110}
    Connection{0x747b8856d0, VSyncRequest::None,10110}
    Connection{0x747b882db0, VSyncRequest::None,10110}
    Connection{0x747b87fd90, VSyncRequest::None,10110}
    Connection{0x747b8839f0, VSyncRequest::None,10111}
    Connection{0x747b883bb0, VSyncRequest::None,1000}
    Connection{0x747b8728f0, VSyncRequest::None,1000}
    Connection{0x747b870350, VSyncRequest::None,10111}
    Connection{0x747b882870, VSyncRequest::None,10142}
    Connection{0x747b880570, VSyncRequest::None,10144}
    Connection{0x747b871150, VSyncRequest::None,10144}
    Connection{0x747b86da30, VSyncRequest::None,10141}
appSf: state=Idle VSyncState={displayId=0, count=165}//额外加上这个打印
  pending events (count=0):
  connections (count=4)://client链接数量
    Connection{0x747b86ca70, VSyncRequest::None,1000}
    Connection{0x747b8833d0, VSyncRequest::None,1000}
    Connection{0x747b877190, VSyncRequest::None,1000}
    Connection{0x747b87cc90, VSyncRequest::None,10110}
VsyncController:
```

发现确实appSf也有4个链接，uid 1000是system和10110 是systemui

**结合trace打印查看appSf相关的：**

回想一下app端如果要请求vsync时候最后是跨进程调用到了如下代码：

frameworks/native/services/surfaceflinger/Scheduler/EventThread.cpp

```java
binder::Status EventThreadConnection::requestNextVsync() {
    ATRACE_CALL();
    mEventThread->requestNextVsync(this);
    return binder::Status::ok();
}
```

这里trace中只有个方法的输出，这里可以添加一下，用来区分app还是appSf的EventTread，修改如下：

```diff
 std::string toString(const DisplayEventReceiver::Event& event) {
@@ -194,7 +194,10 @@ binder::Status EventThreadConnection::setVsyncRate(int rate) {

 binder::Status EventThreadConnection::requestNextVsync() {
     ATRACE_CALL();
+    ATRACE_BEGIN(((impl::EventThread*)mEventThread)->toNameString());//主要线程名字打出到Trace中
+    ALOGE(" EventThreadConnection::requestNextVsync() threadName %s calluid %d",((impl::EventThread*)mEventThread)->toNameString(),(int)mOwnerUid);
     mEventThread->requestNextVsync(this);
+        ATRACE_END();
     return binder::Status::ok();
 }
```

然后再看trace情况如下： 看sf的clinet端请求vsync![](articles/a96/images/a96-004.png)这里因为tag太小做个标记方便寻找 下面来看具体的apSf的vsync到来
![](articles/a96/images/a96-005.png) 在这里插入图片描述

## 为啥应用层面要用sf的vsync？

要解答这个问题就需要看是谁提交的这个commit，谁引入的这个sf的vsync到app层面。 具体如下：

        
```text
commit 34a0cdb98eb5561774ea4e7b3b602aad80c4a3cc
Author: Jorim Jaggi <jjaggi@google.com>
Date:   Thu Jun 8 15:40:38 2017 -0700

    Properly run window animations at vsync-sf (1/2)

    - Add new Choreographer instance that runs on vsync-sf
    - Use this new Choreographer for WindowAnimator, and remove all
    the hacks around it

    Test: Open apps and close apps, notice no stutter
    Test: Screen zoom animations
    Test: go/wm-smoke
    Bug: 36631902
    Change-Id: I988ae25645effc3ac20efa7cb9b68f23444da0d0
```

在这个 commit 之前，WindowAnimator 用的是和普通应用 UI 一样的 ‌VSync-app 节拍‌的 Choreographer。这就导致了一个严重的时序错位：

时序错位问题

```text
VSync-app  ───●──────────────●──────────────●───
               ↓ 动画计算        ↓
              WMS计算动画值
              提交Transaction给SF
                                  ↓
VSync-sf   ──────────●──────────────●──────────
                      ↓ 合成           ↓ 合成
                     SF合成当前帧      SF合成下一帧
```

WindowAnimator 在 VSync-app 触发时计算动画进度，更新窗口的 transform/alpha 等属性，通过 Transaction 提交给 SurfaceFlinger。 但 SurfaceFlinger 要等到 ‌下一个 VSync-sf‌ 才会去处理这些 Transaction 并执行合成。 动画的"计算时间基准"是 VSync-app，但"实际生效时间"是 VSync-sf，两者之间有一个‌固定的相位差‌。

‌动画的计算时钟和合成显示时钟完全统一了‌：

```text
VSync-sf   ───●──────────────●──────────────●───
               ↓ 动画计算+合成    ↓ 动画计算+合成
              WMS计算动画值        WMS计算动画值
              提交Transaction      提交Transaction
              SF合成并显示当前帧    SF合成并显示下一帧
```

WindowAnimator 在 VSync-sf 时刻计算动画进度，算出的 transform 值可以‌在同一个 VSync-sf 周期内‌就被 SurfaceFlinger 当帧合成并显示。 动画进度和屏幕刷新‌严格同频同相‌，不存在相位差，也就不存在因为相位差波动导致的卡顿。 窗口动画本来就是由 SurfaceFlinger 的合成操作"执行"的，驱动它的节拍就应该是合成器的节拍，而不是应用绘制的节拍------这是‌概念上的正本清源‌。

关于这块app使用vsync -sf其实安卓版本一直有修改完善，下面是一些记录有兴趣可以去看看发展历史：

34a0cdb98eb5 Properly run window animations at vsync-sf (1/2)

d6d6de6da4c7 Schedule window animations at vsync-sf

3f9e823d960e Fix multi-window drag jank if vsync-app is before vsync-sf am: dbe6fdb05b am: 876b9150c9

相关fw，sf和性能课程优惠获取方式及相关试看资料获取

[Android Framework开发rom实战合集课表/车载车机手机高级系统开发工程必会技能](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484186&idx=1&sn=328a6efaf16b78b1029b3595be03268b&scene=21#wechat_redirect)

[重大消息：Hal+perfetto-systrace+SurfaceFlinger合集新专题发布](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484600&idx=1&sn=93e94d1d122e2064dab0e9c80a538559&scene=21#wechat_redirect)

性能优化课程详细课表：

[安卓系统性能优化高级实战开发专题发布啦](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247495662&idx=1&sn=034d778503708ba2213f7690d5c07b9a&scene=21#wechat_redirect)

性能优化部分成果展示：

[为什么性能优化是必学课？这些优化成果就是答案](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247495676&idx=1&sn=b325f1a8eb3609b21c32d8c20029fe63&scene=21#wechat_redirect)

请联系马哥微信：



更多fw开发和性能优化vip干货独享知识讨论，面试题讨论，及面试定制指导上岸fw工程师服务，课程优惠购买成为vip学员进入vip群，积极讨论各种行业难点痛点疑难问题，答疑服务等。
