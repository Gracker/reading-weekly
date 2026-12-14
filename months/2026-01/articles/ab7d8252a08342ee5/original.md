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

按照官方建议在Activity的create和destory中加入方法既可以：![](images/img_001.png)



**原图转写与说明（归档补充，非作者正文）**


图中展示 MainActivity.onCreate 内开始记录方法轨迹。context、assetPath、tracePath、zoneId 是 IDE 参数提示，不属于 Java 实参源码；画幅底部的后续方法不补写。

## Screenshot description

A dark-themed Android/Java code editor shows part of `MainActivity`, including activity initialization, a floating action button click listener, audio playback, method tracing, and the beginning of a method that sets an Android audio UID. A blue highlight marks the closing line of the click listener. A red hand-drawn underline emphasizes the method-tracing statement.

This appears to be a **technical code example**, not a display of private personal data. A Chinese public-account watermark is visible at the lower right. No commercial course offer, explicit advertisement, QR code, or direct contact information is visible.

## Visible code transcription

The labels `context:`, `assetPath:`, `tracePath:`, and `zoneId:` are editor parameter hints, rather than literal Java source code. They are retained below in brackets to distinguish them.

```java
public class MainActivity extends AppCompatActivity {

    Bitmap bitmap = null;
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        Toolbar toolbar = findViewById(R.id.toolbar);
        setSupportActionBar(toolbar);

        FloatingActionButton fab = findViewById(R.id.fab);
        fab.setOnClickListener((view) -> {
                AudioPlayer audioPlayer = new AudioPlayer();
                audioPlayer.init([context:] MainActivity.this);
                audioPlayer.playPcmFromAssets([context:] MainActivity.this, [assetPath:] "output.pcm");
                getAudioRecordConfig();

        });
       // setZoneIdForUid();
        Debug.startMethodTracing([tracePath:] "sample");
    }
    void setZoneIdForUid() {

        CarAudioManagerReflection.setZoneIdForUid([context:] this, Process.myUid(), [zoneId:] 1);
```

The last line is at the bottom edge of the screenshot; no subsequent code is visible.

## Other visible text

Watermark:

```text
公众号 · 千里马学框架
```

This identifies a Chinese public account (“千里马学框架”); it is not accompanied by a visible account ID, phone number, URL, or QR code.


![](images/img_002.png)



**原图转写与说明（归档补充，非作者正文）**


onDestroy 中先调用 super.onDestroy()，再调用 Debug.stopMethodTracing() 停止记录。

### Source code
```java
@Override
protected void onDestroy() {
    super.onDestroy();
    Debug.stopMethodTracing();
}
```

### Other visible text
- Watermark: `公众号 · 千里马学框架`

### IDE hints and visual annotations
- Code-folding controls and vertical scope guides appear in the left gutter; these are IDE elements, not source code.
- A red hand-drawn underline appears beneath `Debug.stopMethodTracing();`; it is an annotation, not code.
- No line numbers or textual IDE hints are visible.

### Readability and context
- No visible text is unreadable or cut off.
- This appears to be a public technical example of Java/Android code, rather than a private record. The watermark suggests educational content, though its provenance cannot be confirmed from the image alone.


只要上面简单的2行代码，既可以在系统的sdcard上面的目录生成对应的trace文件

![](images/img_003.png)



**原图转写与说明（归档补充，非作者正文）**


Device File Explorer 为设备文件浏览器；图示 Nexus_5X_API_25、Android 7.1.1 模拟器的外部应用目录，sample_log.trace 为示例轨迹文件，大小 54 KB。Name、Permissions、Date、Size 分别表示名称、权限、日期和大小。界面本来截断的包名不补全。

## Type of material
A technical IDE example showing Android’s **Device File Explorer**, rather than a private personal record. No source-code editor or source code is visible; the text consists of IDE labels and filesystem metadata.

## IDE labels
- `Device File Explorer`
- `Emulator Nexus_5X_API_25 Android 7.1.1, API 25`
- Column headings: `Name`, `Permissions`, `Date`, `Size`

## Filesystem listing
Indentation below reflects the visible directory tree. `[cut off]` indicates text clipped by the interface; it is not completed.

| Name | Permissions | Date | Size |
|---|---|---|---|
| `root` | `drwx------` | `2017-01-04 16:43` | `0 B` |
| `sbin` | `drwxr-x---` | `1969-12-31 16:00` | `0 B` |
| `sdcard` | `lrwxrwxrwx` | `1969-12-31 16:00` | `21 B` |
| ↳ `Alarms` | `drwxrwx--x` | `2017-04-03 09:55` | `4 KB` |
| ↳ `Android` | `drwxrwx--x` | `2017-04-03 09:56` | `4 KB` |
| 　↳ `data` | `drwxrwx--x` | `2017-04-06 15:51` | `4 KB` |
| 　　↳ `com.example.android.dis` [cut off] | `drwxrwx--x` | `2017-05-31 10:12` | `4 KB` |
| 　　　↳ `cache` | `drwxrwx--x` | `2017-04-06 15:51` | `4 KB` |
| 　　　↳ `files` | `drwxrwx--x` | `2017-05-31 10:12` | `4 KB` |
| 　　　　↳ `sample_log.trace` | `-rw-rw----` | `2017-05-31 10:12` | `54 KB` |
| 　　↳ `com.google.android.apps` [cut off] | `drwxrwx--x` | `2017-04-03 09:56` | `4 KB` |
| 　　↳ `com.google.android.gms` | `drwxrwx--x` | `2017-04-03 09:57` | `4 KB` |
| 　　↳ `com.google.android.goog` [cut off] | `drwxrwx--x` | `2017-04-06 12:14` | `4 KB` |
| ↳ `DCIM` | `drwxrwx--x` | `2017-05-04 13:53` | `4 KB` |
| ↳ `Download` | `drwxrwx--x` | `2017-04-03 09:55` | `4 KB` |
| ↳ `Movies` | `drwxrwx--x` | `2017-04-03 09:55` | `4 KB` |

## Other visible text and unreadable areas
- Bottom-right watermark: `公众号：千里马学框架`
- The watermark overlaps portions of the `Movies` row.
- At the very bottom edge, fragments of another row are visible, but its text is **unreadable and cut off**.
- The three package names marked `[cut off]` are clipped at the right edge of the Name column.
- No IDE code hints, inline annotations, or source code are visible.


然后大家只需要使用adb pull这个trace文件进行分析既可以。

    adb pull path-on-device/sample.trace ~/Downloads/

## AS导入trace文件分析

在AS中的工具栏： Run → Profiler![](images/img_004.png)



**原图转写与说明（归档补充，非作者正文）**


Profiler 为性能分析器；Java Method Recording 为 Java 方法记录；Threads 为线程。导入的 sample.trace 显示没有 CPU 使用率数据；Top Down、Flame Chart、Bottom Up 对应自顶向下、火焰图、自底向上。截断的线程名及右侧信息不补全。

## Source code
No source code is visible. The image shows a profiler interface, with Chinese instructional annotations.

## IDE/interface text

**Top tabs**
- `Profiler`
- `sample.trace`

**Left session panel**
- `SESSIONS`
- `+` (toolbar icon)
- `上午11:29`
- `sample.trace`
- `Java Method Recording`

**CPU timeline**
- `CPU Usage`
- `No CPU usage data available for this imported trace`
- Timeline labels:
  - `00.000`
  - `01.000`
  - `02.000`
  - `03.000`
  - `04.000`
  - `05.000`
  - `06.000`

**Thread panel**
- `Threads (11)`
- `<native thread ...` — truncated by the interface
- `binder:7398_3`
- `<native thread ...` — truncated by the interface
- `<native thread ...` — truncated by the interface
- `RenderThread`
- `main`

**Right analysis panel**
- `Analysis`
- `All threads`
- `main`
- `Top Down`
- `Flame Chart`
- `Bottom Up`
- `Match` — cut off at the right image edge; no continuation transcribed
- `No data available for the sele` — cut off at the right image edge; no continuation transcribed

The search field is empty. Information, search, expand/collapse, and menu icons are interface controls, not source code or IDE code hints.

## Added annotations and watermark
- `点击导入trace文件`
- `出现对应的trace`
- `公众号·千里马学框架`

Red arrows and a red circle highlight the import control and the trace session.

## Unreadable or cut-off areas
- Three native-thread names are truncated as shown above; their hidden portions cannot be read.
- The right-edge checkbox label and no-data message are cut off as noted above.
- No other visible text appears unreadable.

## Public example or private record?
This appears to be a **public technical tutorial/example**, based on the instructional annotations and public-account watermark. It contains a profiler trace session, but no clearly identifiable private personal record is visible.


这里可以点击具体线程进行查看对应方法的调用和耗时百分比![](images/img_005.png)



**原图转写与说明（归档补充，非作者正文）**


Wall Clock Time 指经过的实际时间；Self 指方法自身耗时，Children 指子调用耗时。表格列头部分已截断，不自行补出单位；Self (µs) 的 µs 是微秒。保留百分比与数字，不把单张示例截图当独立性能测试。方法名的截断和水印遮挡另记缺口。

## Context

This appears to be a **public/general technical example**: an Android CPU-profiler call tree showing framework methods and timing measurements. No identifiable private record is visible. Its actual provenance cannot be determined from the image alone.

## IDE labels and controls

- `06.000` — upper-left timeline label
- `Top Down` — partially clipped at the top
- `Flame Chart` — partially clipped at the top
- `Bottom Up` — partially clipped at the top
- Empty search field with search icon
- `Match Case` — checkbox
- `Regex` — checkbox
- `Wall Clock Time` — dropdown

Column headers, as visibly truncated:

```text
Name
Total (...
%
Self (µs)
%
Childre...
%
```

## Source code versus IDE information

**No source-code editor is visible.** The method names below are profiler call-tree labels, not source-code lines. The timing values, percentages, method icons (`m`), selection highlight, and expansion triangles are **IDE/profiler information**.

Names are frequently clipped by the left image edge or the column boundary. `[clipped]` below explicitly marks these areas; text has not been completed.

## Visible profiler table

Columns: **Name | Total | % | Self (µs) | % | Children | %**

```text
[clipped] (android.os.Looper)
    | 521,390 | 8.07 | 32  | 0.00 | 521,358 | 8.07

[clipped]pOnce() (android.os.Looper)
    | 521,358 | 8.07 | 775 | 0.01 | 520,583 | 8.06

[clipped]ispatchMessage() (android.os.Handler)
    | 515,452 | 7.98 | 52  | 0.00 | 515,400 | 7.98

handleCallback() (android.os.Handler)
    | 259,925 | 4.02 | 70  | 0.00 | 259,855 | 4.02

run() (android.view.Choreographer$Fr[clipped]
    | 230,119 | 3.56 | 12  | 0.00 | 230,107 | 3.56

doFrame() (android.view.Choreogra[clipped]
    | 230,107 | 3.56 | 155 | 0.00 | 229,952 | 3.56

doCallbacks() (android.view.Chor[clipped]
    | 229,033 | 3.55 | 103 | 0.00 | 228,930 | 3.54

run() (android.view.Choreogra[clipped]
    | 228,842 | 3.54 | 27  | 0.00 | 228,815 | 3.54

run() (android.view.Chore[clipped]
    | 228,705 | 3.54 | 19  | 0.00 | 228,686 | 3.54

setInCallback() (android.vie[clipped]
    | 96 | 0.00 | 60 | 0.00 | 36 | 0.00

getFrameTimeNanos() (anc[clipped]
    | 11 | 0.00 | 8 | 0.00 | 3 | 0.00

-$$Nest$fgetVSYNC_CALL[clipped]
    | 3 | 0.00 | 3 | 0.00 | 0 | 0.00

traceEnd() (android.os.Trace)
    | 29 | 0.00 | 20 | 0.00 | 9 | 0.00

extractDueCallbacksLocked()
    | 17 | 0.00 | 17 | 0.00 | 0 | 0.00

traceBegin() (android.os.Trace[clipped]
    | 16 | 0.00 | 7 | 0.00 | 9 | 0.00

nanoTime() (java.lang.System)
    | 12 | 0.00 | 12 | 0.00 | 0 | 0.00

-$$Nest$fgetmFrameTimeNan[clipped]
    | 9 | 0.00 | 9 | 0.00 | 0 | 0.00

recycleCallbackLocked() (andr[clipped]
    | 5 | 0.00 | 5 | 0.00 | 0 | 0.00
```

### Bottom-edge partial row

Only the upper portions of this row are visible:

```text
update() (android.view.Choreogr[clipped]
| 376 | 0.01 | 376 | 0.01 | 0 | 0.00
```

**Unreadable area:** the rest of this row and anything below it are cut off by the bottom image edge. The method text in this partial row is less certain because of that clipping.

## Other visible text

Lower-right watermark, overlapping the table:

```text
公众号·千里马学框架
```

A WeChat-style icon appears beside it.

**Unreadable areas:** tiny text fragments immediately beneath the table header are vertically clipped and cannot be reliably transcribed. Some lower-right table content is overlapped by the watermark.


这样可以通过这个图一目了然哪个方法耗时百分比最多。

也可以看到对应的调用堆栈火焰图
![](images/img_006.png)



**原图转写与说明（归档补充，非作者正文）**


火焰图按调用栈显示框架方法；底层可见 Looper.loop、ActivityThread.main 等。小格的大量标签在原始截图内已缩略或被水印挡住，未能逐字核清，不能据源码补全。

## Context

This is a screenshot of a CPU profiling interface displaying flame charts. It contains technical runtime information, not visible source code. Whether it comes from a public technical example or a private profiling session cannot be determined from the image. No clearly identifiable personal record is visible.

Many frame labels are deliberately truncated by the interface. Those truncations are preserved below; missing text is not completed.

## Interface labels and numbers

- `No CPU usage data available for this imported trace` — partially clipped at the top edge.
- Timeline:
  - `00.000`
  - `01.000`
  - `02.000`
  - `03.000`
  - `04.000`
  - `05.000`
  - `06.000`
- Tabs:
  - `Top Down`
  - `Flame Chart`
  - `Bottom Up`
- Search/filter controls:
  - `Match Case`
  - `Regex`
  - `Wall Clock Time`
- Thread/tree label: `main`

## Left-hand chart labels

Top to bottom:

```text
run
invoke
main
loop
l...    l...
d...
h...
e...    r...
e...
```

The remaining narrow colored cells have **unreadable or absent text**.

## Right-hand flame chart

### Readable lower stack labels

These are profiler frame labels, **not source code or IDE inline hints**:

```text
a.v.V.performTraversals
a.v.ViewRootImpl.doTraversal
a.v.V.run
a.v.C.run
a.v.C.run
a.v.Choreographer.doCallbacks
a.v.Choreographer.doFrame
a.v.C.run
android.os.Handler.handleCallback
android.os.Handler.dispatchMessage
android.os.Looper.loopOnce
android.os.Looper.loop
android.app.ActivityThread.main
java.lang.reflect.Method.invoke
com.android.internal.os.RuntimeInit$MethodAndArgsCaller.run
main
```

Adjacent readable labels include:

```text
setVi...
addView
addView
handleResumeActi...
a.a.s.R.execute
a.a.s.A.execute
a.a.s.T.executeLifecycleItem
a.a.s.T.executeTransactionItems
a.a.s.TransactionExecutor.execute
a.a.A.handleMessage
```

Two narrow cells beside the lower stack show:

```text
p...
r...
```

### Upper and middle frame labels

Numerous labels repeat across small cells. Visible truncated strings include:

```text
me...
on...
d...
per...
l...
r...
in...
init
<i...
cr...
en...
infla...
onc...
perf...
mov...
addA...
execu...
remo...
execP...
dispat...
getSe...
getSy...
getAu...
isRela...
onActi...
onRes...
callAct...
onStart
perfor...
handle...
cycleTo...
```

Additional visible labels:

```text
<init>
create...
```

**Unreadable areas:** Many of the smallest upper and middle flame-chart cells contain text too small or too compressed to distinguish reliably. Several labels are also partially covered by neighboring frame boundaries.

### Far-right thread stack

Visible truncated labels include:

```text
r...
r...
r...
<i...
<i...
cr...
cr...
on...
per...
exec...
```

Bottom labels:

```text
<native thread without managed pe...
binder:7398_3
```

The far-right stack’s small upper cells are **unreadable**.

## Watermark / overlay

A translucent overlay across the lower-right chart reads:

```text
公众号 · 千里马学框架
```

An icon appears before the text. The overlay obscures portions of the underlying profiler labels; those obscured portions are **unreadable**.

## Source code versus tooling

- **Source code:** None visible.
- **IDE hints:** No identifiable inline code hints are visible.
- **Tool-generated information:** Tabs, timeline numbers, controls, thread names, and method/frame labels are profiler UI output.


 在这里插入图片描述

## dmtracedump的使用

使用dmtracedump对trace文件进行转换

    dmtracedump -g sample.png sample.trace

转换后有如下图片，这个图片其实就是对trace文件的堆栈调用进行了图形展示

![](images/img_007.png)



**原图转写与说明（归档补充，非作者正文）**


生成的示例文件 sample.png 为 2.0 MB，sample.trace 为 3.2 MB；时间字段为截图中的文件时间，不用于推定原文发表时间。

The image shows a two-row file listing, not source code or an IDE.

| Row | Filename | Size | Time |
|---|---|---|---|
| 1 | `sample.png` | `2.0 MB` | `11 : 36` |
| 2 | `sample.trace` | `3.2 MB` | `11 : 28` |

- **Source code:** None visible.
- **IDE hints:** None visible.
- **Other visual elements:** An image-file icon beside `sample.png`, a document-file icon beside `sample.trace`, and an orange highlight across the second row.
- **Unreadable areas:** None.
- **Public example or private record:** Cannot be determined from the image. It shows file metadata, with no visible indication of whether it is public or private.


打开图片可以看到如下详细的堆栈

![](images/img_008.png)



**原图转写与说明（归档补充，非作者正文）**


调用图展示 handleResumeActivity 到 performResumeActivity、Activity.performResume、Instrumentation.callActivityOnResume 等框架调用。括号内数值保持原图，不在缺少图例时自行定义各数值的意义；画幅边缘截断的相邻节点不补写。

## Image type

A technical call-graph diagram showing Android framework method calls. It appears to be a public technical example rather than a private record; no personal information is visible.

## Fully visible diagram labels

Transcribed from top to bottom:

```text
[22] android.app.ActivityThread.handleResumeActivity (137, 0, 1)
[28] android.app.ActivityThread.performResumeActivity (67, 0, 1)
[29] android.app.Activity.performResume (67, 0, 1)
[43] android.app.Instrumentation.callActivityOnResume (62, 0, 1)
[44] androidx.fragment.app.FragmentActivity.onResume (62, 0, 1)
[46] android.app.Activity.onResume (62, 0, 1)
[48] android.view.autofill.AutofillClientController.onActivityResumed (62, 0, 1)
[47] android.view.autofill.AutofillClientController.isRelayoutFixEnabled (62, 0, 3)
[673] android.view.InsetsController.calculateControllableTypes (1, 0, 2)
[709] android.view.InsetsState.calculateUncontrollableInsetsFromFrame (1, 0, 2)
```

## Partially visible / cut-off labels

The following labels meet the image edges. Missing text is not completed.

**Right edge, top to bottom:**

```text
[244] a
```
[Remaining text cut off at right edge.]

```text
[246]
```
[Remaining text cut off at right edge.]

```text
[466] an
```
[Remaining text cut off at right edge.]

```text
[49] android.view
```
[Remaining text cut off at right edge.]

```text
[38] an
```
[Remaining text cut off at right edge.]

**Bottom-left label:**

```text
241] android.util.SparseArray.valueAt (0, 0, 257)
```
[Beginning of label clipped at left edge; any preceding characters are unreadable.]

## Other visible text

Bottom-right watermark:

```text
公众号 · 千里马学框架
```

## Source code versus IDE hints

- **Source code:** No source-code listing is visible. The method names above are diagram labels.
- **IDE hints:** None visible.
- **Other graphics:** Rectangular node borders and directed connecting arrows. Several connecting lines continue beyond the image edges.


其实这个图片内容相当的大，完全可以也拿来做一些源码分析的堆栈调用分析等，这样也不要频繁打印堆栈方式。

更多安卓framework相关干货详细课表：

[Android Framework开发rom实战合集课表/车载车机手机高级系统开发工程必会技能](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484186&idx=1&sn=328a6efaf16b78b1029b3595be03268b#wechat_redirect)

[重大消息：车载AAOS系统实现三分屏二分屏课程实战专题](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493281&idx=1&sn=28785d330eb3c89b030e5c68680538e7#wechat_redirect)

课程优惠购买成为vip学员进入vip群，积极讨论各种行业难点痛点疑难问题，请联系马哥微信

![](images/img_009.webp)



**原图转写与说明（归档补充，非作者正文）**


图中仅能辨出「千里马学框架」水印。它紧接原文「课程优惠购买……请联系马哥微信」之后，故作为作者公开招生联系图保留；二维码未解码，不能声称已验证其账号归属、有效期或内部内容。

**Visible text:**  
千里马学框架

**Layout:**  
- A large black-and-white QR code fills nearly the entire square image, with a narrow white outer margin.
- Large square positioning markers appear at the top-left, top-right, and bottom-left.
- A small rounded-square photograph is embedded in the center, showing a blue sky with clouds above buildings.
- At the bottom-right, a white WeChat-style overlapping speech-bubble icon appears beside the Chinese text, over the QR code.

**Classification:** This is a QR-code image. No visible text establishes whether it is a public commercial advertisement or a private conversation/record.

**QR code’s stated purpose:** No explicit purpose is visibly stated. The code has not been decoded.


![](images/img_010.webp)



**原图转写与说明（归档补充，非作者正文）**


课程目录标题是「Android Framework入门到精通系列课程-千里马」，包含基础、进阶、新课专题，底部公开标明课程微信联系号。它是同一公开文章的招生推广素材，不是收藏者私人账号页或私人对话。

## Visible text transcription

**Title**
```text
Android Framework入门到精通系列课程-千里马
```

**Upper group, labeled on the left**
```text
基础专题合集
```
Boxes, top to bottom:
```text
入门专题
实战专题
跨进程通讯专题
Input专题
```

**Middle group, labeled on the left**
```text
进阶专题合集
```
Boxes, top to bottom:
```text
WMS/AMS深入开发专题
车载多屏互动实战专题
分屏pip自由窗口专题
Hal+Perfetto+SurfaceFlinger专题
```

**Text beneath the downward arrow on the right**
```text
上到下依
次变难
```

**Lower group, labeled on the left**
```text
新课专题
```
Boxes, top to bottom:
```text
车载手机互联高性能投屏专题
WMS新特性ShellTransition专题
```

**Red text in the bottom-right bordered box**
```text
马哥本人微信号：
androidframework007
```

**Faint, partially obscured watermark text**

The clearly readable portion near the lower-middle right is:
```text
千里马学框架
```
Other watermark text is obscured or too faint to transcribe completely.

## Layout

- A vertically arranged course-topic diagram on a white background with a faint square grid.
- A large black title runs across the top.
- Ten pastel-colored rounded rectangles form a central vertical column.
- Braces to the left divide the rectangles into three labeled groups: four basic topics, four advanced topics, and two new-course topics.
- A long outlined downward arrow appears on the right, with the two-line difficulty text underneath.
- Faint gray watermark text appears toward the lower-right area.
- A white, black-bordered contact box with red text overlaps the bottom-right portion of the diagram.

## Classification

This is **public-facing promotional material for a course**, rather than a private conversation or private record. It lists course topics and provides a WeChat contact.

**No QR code is visible.**

