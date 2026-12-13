# TraceView被淘汰的安卓性能优化神器

> 作者：未知（微信公众号）　来源：微信公众号　发布：未知
> 原文链接：https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493604&idx=1&sn=17de7c72a88ba674fbe294e31bbccded

---

## 背景：

经常在系统优化时候大家首选工具当然是Perfetto，这个毫无疑问，但是Perfetto使用它来进行一些性能定位和调试时候也是有一些痛点的，比如下面几个场景：

1、很多时候Perfetto抓取的东西都是需要app执行代码中进行写入对应对应Trace.begin方法，如果不写入则无法在Perfetto中展示

2、一些老版本安卓不支持Perfetto

3、没有详细方法堆栈调用展示，经常需要频繁添加埋点方法

那么今天基于上面一些痛点，来介绍一下性能优化工具最开始的老兵工具TraceView，虽然现在as版本上都已经废弃，但是在一些性能优化场景，源码追踪场景TraceView还是有他的优势。

https://developer.android.google.cn/studio/profile/traceview

## Traceview介绍

Traceview 这款工具能够以图形的形式显示轨迹日志。您可以通过使用 Debug 类在代码中插桩以生成此类日志。这种跟踪方法非常精确，因为您可以指定需在代码中开始和停止记录轨迹数据的确切位置。如果您尚未生成此类轨迹日志并将其从连接的设备保存到本地计算机，请参阅通过应用插桩生成轨迹日志。使用 Traceview 检查此类日志有助于您调试应用并分析其性能。

*Traceview 已废弃。如果您使用的是 Android Studio 3.2 或更高版本，应改为使用 CPU 性能分析器来执行以下操作：检查通过使用 Debug 类对应用进行插桩而捕获的 .trace 文件，记录新方法轨迹，保存 .trace 文件，以及检查应用进程的实时 CPU 使用情况。*

## 实战抓取traceview

    // Starts recording a trace log with the name you provide. For example, the
    // following code tells the system to start recording a .trace file to the
    // device with the name "sample.trace".
    Debug.startMethodTracing("sample");
    ...
    // The system begins buffering the generated trace data, until your
    // application calls <code><a href="/reference/android/os/Debug.html#stopMethodTracing()">stopMethodTracing()</a></code>, at which time it writes
    // the buffered data to the output file.
    Debug.stopMethodTracing();

按照官方建议在Activity的create和destory中加入方法既可以：![](images/img_001.png)![](images/img_002.png)只要上面简单的2行代码，既可以在系统的sdcard上面的目录生成对应的trace文件

![](images/img_003.png)然后大家只需要使用adb pull这个trace文件进行分析既可以。

    adb pull path-on-device/sample.trace ~/Downloads/

## AS导入trace文件分析

在AS中的工具栏： Run → Profiler![](images/img_004.png)这里可以点击具体线程进行查看对应方法的调用和耗时百分比![](images/img_005.png)这样可以通过这个图一目了然哪个方法耗时百分比最多。

也可以看到对应的调用堆栈火焰图
![](images/img_006.png) 在这里插入图片描述

## dmtracedump的使用

使用dmtracedump对trace文件进行转换

    dmtracedump -g sample.png sample.trace

转换后有如下图片，这个图片其实就是对trace文件的堆栈调用进行了图形展示

![](images/img_007.png)打开图片可以看到如下详细的堆栈

![](images/img_008.png)其实这个图片内容相当的大，完全可以也拿来做一些源码分析的堆栈调用分析等，这样也不要频繁打印堆栈方式。

更多安卓framework相关干货详细课表：

[Android Framework开发rom实战合集课表/车载车机手机高级系统开发工程必会技能](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484186&idx=1&sn=328a6efaf16b78b1029b3595be03268b&scene=21#wechat_redirect)

[重大消息：车载AAOS系统实现三分屏二分屏课程实战专题](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493281&idx=1&sn=28785d330eb3c89b030e5c68680538e7&scene=21#wechat_redirect)

课程优惠购买成为vip学员进入vip群，积极讨论各种行业难点痛点疑难问题，请联系马哥微信

[原文此处为课程推广二维码图，未收录]

[原文此处为课程推广二维码图，未收录]
