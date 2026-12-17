# Android性能分析全景图

目录

\---[性能系列文章1](https://zhuanlan.zhihu.com/p/1925158846122402087?share_code=1s3DLi4OXG4uo&utm_psn=1926375698228019696)

最近在梳理Android上性能分析相关技术，包括性能指标，测量方法，性能分析，可视化和数据格式等内容。读了一些Google文章，总结概况一下Android系统提供的相关技术，便于后面深度学习和参考。

现在Android性能分析能力及其演进越来越统一易用，熟悉下面工具的原理，使用，定制，扩展对接到内部dfx系统中非常重要。

**[eBPF](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=eBPF&zhida_source=entity)+perfetto+[simpleperf](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=simpleperf&zhida_source=entity)+statsd**

尤其eBPF和[Perfetto](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=Perfetto&zhida_source=entity)是非常现代化技术手段，需要每个人深刻理解和掌握。

## 1 总体

![](articles/a82/images/a82-001.jpg)

## 2 Measure&Metric

### **2.1 App startup time指标**，
cold start，warm start，hot start

-   time to initial display (TTID)：the time it takes to display the first frame
-   time to fully drawn (TTFD)：it takes for the app to become fully interactive

![](articles/a82/images/a82-002.jpg)

![](articles/a82/images/a82-003.jpg)

### **2.2 Rendering指标**
frames per second (fps)：

Scroll jank
Transitions that aren’t smooth

### **2.3 Performance Score**

![](articles/a82/images/a82-004.jpg)

动态分数：应用启动时间和渲染指标

静态指标：构建时间，启动时间

### **2.4 测量库**

**[Jankstats API](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=Jankstats+API&zhida_source=entity)：**

[](https://link.zhihu.com/?target=https%3A//mp.weixin.qq.com/s/aKYFMrEn6j7tzLDN0MFIpQ)

[](https://link.zhihu.com/?target=https%3A//developer.android.com/topic/performance/jankstats)

**[FrameMetric API](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=FrameMetric+API&zhida_source=entity)：**

[](https://link.zhihu.com/?target=https%3A//developer.android.com/reference/android/view/FrameMetrics)

**Firebase Performance Monitoring：**

[](https://link.zhihu.com/?target=https%3A//firebase.google.com/docs/perf-mon%3Fhl%3Dzh-cn)

**ADB测量帧率方法：**

1.  [adb shell dumpsys SurfaceFlinger](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=adb+shell+dumpsys+SurfaceFlinger&zhida_source=entity) --timestats -clear -enable
2.  adb shell dumpsys SurfaceFlinger --timestats -dump
3.  adb shell dumpsys SurfaceFlinger --timestats -disable

## 3 Trace API

### **3.1 atrace api**

[](https://link.zhihu.com/?target=https%3A//developer.android.com/reference/android/os/Trace)

### **3.2 perfetto trace**

[](https://link.zhihu.com/?target=https%3A//perfetto.dev/docs/instrumentation/tracing-sdk)

### **3.3 ProfilingManager API**

[](https://link.zhihu.com/?target=https%3A//developer.android.com/reference/android/os/ProfilingManager)

### **3.4 MethodTracing**

[](https://link.zhihu.com/?target=https%3A//developer.android.com/reference/android/os/Debug)

## 5 数据格式

### **5.1 Trace Event JSON**

[](https://link.zhihu.com/?target=https%3A//docs.google.com/document/d/1CvAClvFfyA5R-PhYUmn5OOQtYMH4h6I0nSsKchNAySU/preview%3Ftab%3Dt.0%23heading%3Dh.yr4qxyxotyw)

按照Timeline可以直接被Perfetto UI展示。一个应用的例子是把strace输出转成Perfetto格式工具

[](https://link.zhihu.com/?target=https%3A//github.com/zhaojunmin/strace-perfetto)

### **5.2 perf.data**

linux perf工具和android simpleperf工具输出的文件，可以被Perfetto，Firefox Profiler等工具分析。

[](https://link.zhihu.com/?target=https%3A//lwn.net/Articles/644919/)

### **5.3 [Perfetto Protobuf](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=Perfetto+Protobuf&zhida_source=entity)**

[](https://link.zhihu.com/?target=https%3A//perfetto.dev/docs/reference/trace-packet-proto)

## 6 性能可视化

### **6.1 [Timeline图](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=Timeline%E5%9B%BE&zhida_source=entity)**

![](articles/a82/images/a82-005.jpg)

### **6.2 [火焰图](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=%E7%81%AB%E7%84%B0%E5%9B%BE&zhida_source=entity)**

![](articles/a82/images/a82-006.jpg)

-   KDAB Hotspot：[https://github.com/KDAB/hotspot](https://link.zhihu.com/?target=https%3A//github.com/KDAB/hotspot)
-   Netflix Flamescope：[https://github.com/Netflix/flamescope](https://link.zhihu.com/?target=https%3A//github.com/Netflix/flamescope)
-   Brendan Gregg的火焰图：[https://www.brendangregg.com/flamegraphs.html](https://link.zhihu.com/?target=https%3A//www.brendangregg.com/flamegraphs.html)
-   [USENIX\_ATC2017\_flamegraphs.pdf](https://link.zhihu.com/?target=https%3A//www.brendangregg.com/Slides/USENIX_ATC2017_flamegraphs/)

### **6.3 [Call Graph](https://zhida.zhihu.com/search?content_id=258237960&content_type=Article&match_order=1&q=Call+Graph&zhida_source=entity)**

[https://developer.android.com/studio/profile?hl=zh-cn](https://link.zhihu.com/?target=https%3A//developer.android.com/studio/profile%3Fhl%3Dzh-cn)

[https://developer.android.com/studio/profile/inspect-traces](https://link.zhihu.com/?target=https%3A//developer.android.com/studio/profile/inspect-traces)

![](articles/a82/images/a82-007.jpg)

### **6.4 统计图**

[](https://link.zhihu.com/?target=https%3A//www.geeksforgeeks.org/maths/histogram/)

![](articles/a82/images/a82-008.jpg)

### 6.5 box plots图

[https://stefan-marr.de/2024/06/5-reasons-for-box-plots-as-default/](https://link.zhihu.com/?target=https%3A//stefan-marr.de/2024/06/5-reasons-for-box-plots-as-default/)

挺好的一种性能度量图，性能比较不仅要考虑平均数，也要考虑分布，如中位数，长尾分布等。

![](articles/a82/images/a82-009.jpg)

来自上述网站

## 7 参考资料

《Performance Analysis and Tuning on Modern CPUs》

图书地址：[https://github.com/dendibakh/perf-book](https://link.zhihu.com/?target=https%3A//github.com/dendibakh/perf-book)

![](articles/a82/images/a82-010.jpg)

[](https://link.zhihu.com/?target=https%3A//profilerpedia.markhansen.co.nz/formats/)

[](https://link.zhihu.com/?target=https%3A//androidperformance.com/2022/01/07/Techniques-Philosophy-and-Tools-for-Android-Performance-Optimization/)

[](https://link.zhihu.com/?target=https%3A//thume.ca/2023/12/02/tracing-methods/)

[](https://link.zhihu.com/?target=https%3A//developer.android.com/quality/technical)

[](https://link.zhihu.com/?target=https%3A//source.android.com/docs/core/perf/)

[](https://link.zhihu.com/?target=https%3A//developer.android.com/studio/profile)
