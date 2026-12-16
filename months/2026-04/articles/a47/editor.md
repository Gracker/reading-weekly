# 编者说明

## 版本与来源

- arXiv 页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 所收 PDF 为 arXiv:2512.21555v1（2025-12-25），与 arXiv 最新版一致。作者 Qi Hu、Jiangchao Liu、Xin Yu、Lin Zhang、Edward Jiang（ByteDance）。
- PDF 为 ACM 模板，会议名仍是占位符「Conference'17」与「ACM ISBN 978-1-4503-XXXX-X」，正文没有写明发表会议。精读末尾「字节跳动团队发表于 ACM Conference」只是从模板推断。
- 12 张图、3 张表均已截取；图 1 到 12 多为代码、栈与流程示意。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：A/B 实验 p 值正文为 0.615817 与 0.551651（精读四舍五入为 0.616、0.552）、1,200 场景回归、覆盖 98% 日活 ROM、通过率 99.9%、每日影响 40,000 用户、三小时定位、RelativeLayout 每帧 measure 3 次、month-long 实验、冷启动 +6.5ms / Frida +130.3ms、热启动 +35.3ms / +3.4ms、单次调用 <0.01ms、Android 5.0 到 15+、摘要 <7ms，均能在正文找到。Table 1 到 3 的逐格数值见下方读图转写。
- 精读「消融实验：禁用定向注入后冷启动从 ~6.5ms 增至 ~418ms（64 倍）、CPU 从 <1% 升至 ~37%；禁用自适应后单次调用从 <0.01ms 升至 ~0.13ms（13 倍）」对应 Table 3，数值以读图转写为准。
- **精读 RQ2 表格热启动一行数值对调**：Table 2 原文为热启动 XTrace **+3.4ms**、Frida **+35.3ms**；精读写成 XTrace +35.3ms、Frida +3.4ms。冷启动一行（XTrace +6.5ms、Frida +130.3ms）正确。未改精读原件。
- 「可执行映射」中提到 Flutter window.onDraw、「高爷」等，是精读者个人的工作映射与口吻，不是论文内容。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 2 到 5、7、9 到 12 为代码片段、栈示意与配置截图，未逐字转写；代码与配置在正文与译文中有对应文本。

**fig-8.png**（PDF 第 6 页；图片 SHA-256 `e1a97965ae5d5554f1bdb55f70ada8cadf315ce7f064b7c95ecd5037c72b9466`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中全部可见文字转写

### 顶部标题
```text
XTrace Framework
Virtual Machine
```

### 左侧面板
小标题：
```text
Framework initialization
```

自上而下各节点文字：
```text
Hook
`Trace::EnableMethodTracing`
in ART Trace to our proxy
method
```

```text
Hook `Trace::MethodEntered`
in ART Trace to our proxy
method
```

```text
Enable the system's tracing
```

```text
Set up the XTrace interceptor
```

```text
XTrace interceptor
```

### 中间面板
小标题：
```text
Perform method tracing
```

自上而下各节点文字：
```text
Java Method
```

```text
Retrieve the `ArtMethod`
pointer for the target
method
```

```text
Select appropriate
redirection stub based
on compilation state.
```

### 右侧面板
自上而下各节点文字：
```text
ART Virtual Machine
```

```text
ART Instrumentation
```

```text
ART Trace
```

```text
MethodEnteredProxy
```

```text
Invoke the XTrace
interceptor through JNI
```

### 图注
```text
Figure 8: Implementation Architecture of XTrace
```

## 图的结构说明

- 图整体分为三列，以两条竖向虚线分隔：
  - 左列为 **Framework initialization**。
  - 中列为 **Perform method tracing**。
  - 右列为 **Virtual Machine**。
- 左列与中列共同属于顶部标示的 **XTrace Framework**。
- 浅黄色圆角节点有三个：左列底部的 **XTrace interceptor**、中列顶部的 **Java Method**、右列顶部的 **ART Virtual Machine**。其余流程节点为白底矩形。

### 箭头与连接关系
- 左列通过实线向下箭头依次连接五个节点：
  1. Hook `Trace::EnableMethodTracing` …
  2. Hook `Trace::MethodEntered` …
  3. Enable the system's tracing
  4. Set up the XTrace interceptor
  5. XTrace interceptor
- 中列通过实线向下箭头连接：
  - **Java Method**
  - **Retrieve the `ArtMethod` pointer for the target method**
  - **Select appropriate redirection stub based on compilation state.**
- 中列最后一个节点右侧引出一条点状折线箭头，连接至右列的 **ART Instrumentation**。
- 左列第二个 Hook 节点右侧引出一条点状折线，先向下、再向右，最终以箭头连接至 **MethodEnteredProxy**。
- 右列通过实线向下箭头依次连接：
  - **ART Virtual Machine**
  - **ART Instrumentation**
  - **ART Trace**
  - **MethodEnteredProxy**
  - **Invoke the XTrace interceptor through JNI**
- 右列最下方节点的底部引出实线，向下后沿图底部向左折返，最终向上以箭头连接到左列底部的 **XTrace interceptor**。

图中没有坐标轴、刻度或独立图例。

</details>

**fig-6.png**（PDF 第 5 页；图片 SHA-256 `dc0c012e2bab798590e2163820be4d730ea567ce533e67919ac643f2c932d3c9`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

### 左图

**顶部栏目标题（从左至右）：**
- `Art Trace`
- `Art Instrumentation`
- `ClassLinker&Visitor`

**Art Trace 栏（从上至下）：**
- `Trace::Start`
- `Create 'the_trace_'`

**Art Instrumentation 栏（从上至下）：**
- `AddListener`
- `EnableMethodTracing`
- `UpdateStubs`
- `InstallStubsForClass`
- `InstallStubsForMethod`

**ClassLinker&Visitor 栏（从上至下，保留框内换行）：**
- `VisitClasses`
- ```
  VisitClassLoaderClassesVisit
  or#Visit
  ```
- `ClassTable#Visit`
- ```
  InstallStubsClassVisitor#ope
  rator
  ```

**图注：**
> Figure 6: Workflow of the Global Stub Installation

### 右图

**顶部栏目标题（从左至右）：**
- `Art Trace`
- `Art Instrumentation`
- `XTrace Optimization Strategy`

**Art Trace 栏（从上至下）：**
- `Trace::Start`
- `Create 'the_trace_'`

**Art Instrumentation 栏（从上至下）：**
- `AddListener`
- `EnableMethodTracing`
- `UpdateStubs`
- `InstallStubsForClass`
- `InstallStubsForMethod`

**XTrace Optimization Strategy 栏（从上至下）：**
- `Targeted Injection-Based Tracing`
- `Adaptive Stub Redirection`

**图注（保留换行）：**
> Figure 7: Native vs. XTrace: A high-precision bypass of the  
> global instrumentation flow.

## 二、图的结构说明

### 左图：Figure 6

- 左图分为三个纵向栏目，栏目之间用两条竖直虚线分隔。
- 左栏包含一个浅黄色圆角节点 `Trace::Start`，以及其下方的矩形节点 `Create 'the_trace_'`。
- 中栏由上至下排列五个矩形节点。
- 右栏由上至下排列四个矩形节点。
- 箭头连接顺序为：
  1. `Trace::Start` 向下指向 `Create 'the_trace_'`。
  2. `Create 'the_trace_'` 经折线向右连接 `AddListener`。
  3. `AddListener` 向下连接 `EnableMethodTracing`。
  4. `EnableMethodTracing` 向下连接 `UpdateStubs`。
  5. `UpdateStubs` 经向右、向上的折线连接右栏的 `VisitClasses`。
  6. 右栏四个节点依次向下连接。
  7. 右栏最下方的 `InstallStubsClassVisitor#operator` 节点向左连接中栏的 `InstallStubsForClass`。
  8. `InstallStubsForClass` 向下连接 `InstallStubsForMethod`。
- 图注位于左图底部。

### 右图：Figure 7

- 右图横向分为三个栏目，没有竖直分隔线。
- 左栏为浅黄色圆角节点 `Trace::Start` 和下方矩形节点 `Create 'the_trace_'`，两者以向下箭头连接。
- `Create 'the_trace_'` 经折线向右连接中栏顶部的 `AddListener`，后者向下连接 `EnableMethodTracing`。
- 中栏下半部依次排列 `UpdateStubs`、`InstallStubsForClass`、`InstallStubsForMethod`，三个节点以向下实线箭头连接。
- `EnableMethodTracing` 下方有两条分支：
  - 一条虚线折向左，再向下指向 `UpdateStubs`；该路径旁标有红色叉号。
  - 一条实线向右延伸，再向下指向右栏的 `Adaptive Stub Redirection`；该路径上标有绿色圆形勾号。
- 右栏上方的 `Targeted Injection-Based Tracing` 通过虚线折线向左指向 `EnableMethodTracing`。
- 右栏下方的 `Adaptive Stub Redirection` 通过虚线折线向左指向 `InstallStubsForMethod`。
- 图注位于右图底部，共两行。

两图均无坐标轴、坐标刻度或独立图例。

</details>

**table-1.png**（PDF 第 9 页；图片 SHA-256 `faa87b27565dc1a509ebd0d6c96206f109639811789fde5d8954fcd614830c72`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

**Table 1: Impact Analysis of XTrace on Online Stability**

| Metric | Control Group<br>(≈54M Users) | Experiment Group<br>(≈54M Users) | Relative<br>Change | 95% Confidence<br>Interval | p-Value | Non-Inferiority<br>Margin & Conclusion |
|---|---|---|---|---|---|---|
| Crash User Rate | 0.018490% | 0.018501% | +0.0595% | [-1.191%, 0.1464%] | 0.615817 | Pass (δ = +0.5%) |
| ANR Rate | 0.025480% | 0.025510% | +0.1177% | [-0.2117%, 0.1265%] | 0.551651 | Pass (δ = +0.8%) |

## 图表结构说明

- 这是一张表格，标题位于表格上方居中位置。
- 表格共 **7 列、3 行**，其中第一行为表头，后两行为数据。
- 从左至右，各列分别表示：指标、对照组、实验组、相对变化、95% 置信区间、p 值、非劣效界值与结论。
- 表头使用粗体，部分表头分为两行；各单元格之间以横线和竖线分隔。
- 第一列指标名称左对齐，其余数据基本居中排列。
- 图中没有节点、箭头、坐标轴、刻度、图例或多面板布局。

</details>

**table-2.png**（PDF 第 9 页；图片 SHA-256 `82ef0499f4d27e5e50fba7488764f4896601c45962cf68b30137d0f1dedd90fc`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

以下按页面阅读顺序转写：先左栏，再右栏。保留原文中的换行断词。

### 左栏

**Table 2: Startup Time Overhead: XTrace vs. Frida (Unit: ms)**

| Startup Type | Baseline-No XTrace<br>(Mean ± Std) | XTrace<br>(Mean ± Std) | Frida<br>(Mean ± Std) |
|---|---|---|---|
| Cold Startup | 450.2 ± 25.1 | 456.7 ± 25.9 (+6.5ms) | 580.5 ± 45.2 (+130.3ms) |
| Hot Startup | 180.5 ± 10.3 | 183.9 ± 10.8 (+3.4ms) | 215.8 ± 18.5 (+35.3ms) |

To quantify the impact of XTrace’s core mechanisms, we con-  
ducted an ablation study comparing the full implementation against  
two degraded versions:

- XTrace-Global: Targeted injection was disabled, forcing global  
  tracing.
- XTrace-Interpreter: The adaptive mechanism was disabled,  
  forcing all calls through the interpreter stub.

The results, as presented in Table 3, confirm that both mecha-  
nisms are critical for performance. Targeted injection is essential  
for minimizing static overhead. Disabling it (i.e., XTrace-Global)  
resulted in a prohibitive ~64x increase in startup time (from ~6.5ms  
to ~418.0ms) and a substantial rise in CPU usage to ~37.1%.

The adaptive stub is crucial for runtime efficiency. Disabling it  
(i.e., XTrace-Interpreter) had no impact on startup but increased  
per-call latency by more than 13x (i.e., from <0.01ms to ~0.13ms),  
which is critical when tracing frequently called methods.

In conclusion, both core optimization mechanisms are critical to  
XTrace’s performance, yielding significant advantages over main-  
stream frameworks like Frida and confirming its viability as a  
production-grade diagnostic tool.

**Table 3: Ablation Study of XTrace’s Core Mechanisms**

| Metrics | XTrace (Full)<br>*(Baseline)* | XTrace-Global<br>(w/o Targeted Injection) | XTrace-Interpreter<br>(w/o Adaptive Stub) |
|---|---|---|---|
| Cold Startup Delay | ~6.5ms | ~418.0ms<br>(~64x increase) | ~8.0ms<br>(No impact) |
| CPU Increase | < 1.0% | ~37.1%<br>(Significant increase) | ~1.5%<br>(Slight increase) |
| Per-Call Latency | <0.01ms | ~0.03ms<br>(No impact) | ~0.13ms<br>(>13x increase) |

**4.3　RQ3: Practical Effectiveness**

To answer RQ3, we systematically evaluate XTrace’s practical ef-  
fectiveness from two distinct problem domains: stability and per-  
formance optimization. As described in the Section 2, XTrace has  
already demonstrated its pivotal role in the stability domain by lo-  
cating and fixing a critical online crash (affecting over 40,000 users  
daily). Therefore, to further demonstrate its breadth of applicability,  
this section focuses on the latter, illustrating its capabilities in UI  
performance optimization through an in-depth case study.

### 右栏

*Problem background & limitations of existing tools:* Users once  
reported significant jank while scrolling through a video feed in  
an app from ByteDance. We first used Perfetto [14], an industry-  
leading system-wide tracing tool, for analysis. Although Perfetto’s  
timeline clearly revealed that *Choreographer.doFrame* frequently  
exceeded the 16.6ms budget and that the bottleneck was in the *mea-*  
*sure* phase (one of the three phases in *View* drawing). This exposed  
its fundamental limitations in precise attribution. These limitations  
stem from its design: first, it relies on static, pre-instrumented tra-  
cepoints (e.g., ‘ATRACE_BEGIN’) and cannot dynamically trace  
arbitrary Java methods, causing the call chain to break at the appli-  
cation logic layer. Second, it cannot automatically correlate high-  
level events (like the start of a frame) with low-level function calls  
(like a specific *View* instance’s *measure* call), nor can it quantify the  
call frequency of a particular instance. Consequently, while Perfetto  
could confirm the symptom, it could not pinpoint the illness, that  
is, which specific component in the complex view hierarchy was  
causing the unnecessary redraw overhead and for what reason.

*XTrace methodology & key findings:* To overcome these limita-  
tions, we deployed XTrace. Leveraging its ART instrumentation-  
based dynamic tracing capabilities, we simultaneously targeted  
and traced both the high-level frame-drawing event *FrameDis-*  
*playEventListener.run* and the low-level layout calculation function  
*View.measure*. XTrace’s results provided two key insights unattain-  
able with traditional tools:

(1) XTrace captured and presented the complete Java call stack  
　　for every *measure* call that occurred within the lifecycle of a  
　　*FrameDisplayEventListener.run* event. This revealed an un-  
　　broken causal path from the top-level business logic down to  
　　the multiple low-level *measure* calls, bridging the analytical  
　　gap left by traditional tools.

(2) It further precisely attributed these redundant calls to the  
　　same *RelativeLayout* instance and quantified its call frequency  
　　as 3 times per frame.

These two insights collectively pointed to multiple redraws of a  
specific component as the root cause.

With this decisive evidence from XTrace, which included the  
complete causal chain and instance information, the development  
team quickly identified a layout constraint conflict and fixed it  
within half a day. In the subsequent A/B testing, the treatment  
group’s UI frame drop rate decreased by a significant 25.95%, with  
a tangible improvement in scrolling smoothness.

In summary, these two cases (including the one from Section 2)  
collectively demonstrate that XTrace is highly effective in prac-  
tice at diagnosing and resolving complex multithreading and per-  
formance issues. Its technical advantages translate directly into

## 图的结构说明

- 这是一页**双栏排版的学术论文截图**，包含两张表格及正文，不是节点—箭头式流程图。
- **左栏顶部为 Table 2**：标题在表格上方。表格为 **4 列、3 行（含表头）**，首列是启动类型，其余三列分别是 Baseline-No XTrace、XTrace 和 Frida；数据行分为 Cold Startup 与 Hot Startup。
- **左栏中部为消融实验正文**，其中包含两个项目符号条目。
- **左栏下部为 Table 3**：标题在表格上方。表格为 **4 列、4 行（含表头）**，首列为指标，其余三列为完整版本及两种消融版本；三个指标依次为 Cold Startup Delay、CPU Increase、Per-Call Latency。
- **左栏底部**是章节标题“4.3 RQ3: Practical Effectiveness”及其正文。
- **右栏**全部为正文，包含两个斜体引导标题，以及编号为“(1)”和“(2)”的两项发现。
- 图中**没有节点、箭头、坐标轴、刻度或图例**。右栏最后一句在截图底部截断，转写止于可见的“into”。

</details>

**table-3.png**（PDF 第 9 页；图片 SHA-256 `2fe7c830eea4233afba3b4d562a6bfffb3f90753c176cd02b1e686982331810f`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

### 左栏顶部表格

**Table 3: Ablation Study of XTrace’s Core Mechanisms**

| Metrics | XTrace (Full)<br>(*Baseline*) | XTrace-Global<br>(w/o Targeted Injection) | XTrace-Interpreter<br>(w/o Adaptive Stub) |
|---|---|---|---|
| Cold Startup Delay | ~6.5ms | ~418.0ms<br>(~64x increase) | ~8.0ms<br>(No impact) |
| CPU Increase | < 1.0% | ~37.1%<br>(Significant increase) | ~1.5%<br>(Slight increase) |
| Per-Call Latency | <0.01ms | ~0.03ms<br>(No impact) | ~0.13ms<br>(>13x increase) |

### 左栏正文

```text
4.3    RQ3: Practical Effectiveness

To answer RQ3, we systematically evaluate XTrace’s practical ef-
fectiveness from two distinct problem domains: stability and per-
formance optimization. As described in the Section 2, XTrace has
already demonstrated its pivotal role in the stability domain by lo-
cating and fixing a critical online crash (affecting over 40,000 users
daily). Therefore, to further demonstrate its breadth of applicability,
this section focuses on the latter, illustrating its capabilities in UI
performance optimization through an in-depth case study.
```

### 右栏正文

```text
FrameDisplayEventListener.run event. This revealed an un-
broken causal path from the top-level business logic down to
the multiple low-level measure calls, bridging the analytical
gap left by traditional tools.
(2) It further precisely attributed the redundant calls to the
same RelativeLayout instance and quantified its call frequency
as 3 times per frame.

These two insights collectively pointed to multiple redraws of a
specific component as the root cause.
    With this decisive evidence from XTrace, which included the
complete causal chain and instance information, the development
team quickly identified a layout constraint conflict and fixed it
within half a day. In the subsequent A/B testing, the treatment
group’s UI frame drop rate decreased by a significant 25.95%, with
a tangible improvement in scrolling smoothness.
    In summary, these two cases (including the one from Section 2)
collectively demonstrate that XTrace is highly effective in prac-
tice at diagnosing and resolving complex multithreading and per-
formance issues. Its technical advantages translate directly into
```

其中，右栏的 `FrameDisplayEventListener.run`、`measure` 和 `RelativeLayout` 为斜体。右栏首句承接截图上方未显示的内容，末句在截图底部截断；以上仅转写可见部分。

## 结构说明

- 图片是论文页面的**双栏排版截取**。
- **左栏上部**为表 3，标题置于表格上方。表格有 **4 列、4 行**（含一行表头），使用横线和竖线划分单元格。
  - 第一列为指标名称。
  - 后三列依次为完整 XTrace 基线、去除定向注入的 XTrace-Global、去除自适应桩的 XTrace-Interpreter。
  - 三个数据行分别对应冷启动延迟、CPU 增量和单次调用延迟。
- **左栏下部**为章节标题“4.3 RQ3: Practical Effectiveness”及一段正文。
- **右栏**全部为正文：顶部是承接前文的段落和编号为“(2)”的条目，其后是三个段落，最后一个段落未完整显示。
- 图中**没有节点、箭头、坐标轴、刻度或图例**。

</details>

**fig-1.png**（PDF 第 3 页；图片 SHA-256 `ab1fb07d904caae6ab8d73983d9cd0496bf6410b202b642eda424b6feefaeb71`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 逐字转写

```text
java.lang.UnsupportedOperationException: Tried to obtain display from a Context not associated with one. Only visual Contexts (such as
    ↪ Activity or one created with Context#createWindowContext) are associated with displays ...
   at android.app.ContextImpl.getDisplay(ContextImpl.java:3166)
   at android.content.ContextWrapper.getDisplay(ContextWrapper.java:1209)
   // ... (omitted intermediate framework calls) ...
   at androidx.window.extensions.layout.WindowLayoutComponentImpl.onDisplayFeaturesChanged(WindowLayoutComponentImpl.java:250)
   // ... (omitted intermediate framework calls) ...
   at android.os.Handler.dispatchMessage(Handler.java:99)
```

图注：

```text
Figure 1: Ghost Crash Stacks
```

### 图的结构说明

- 图的上部是一个细黑色矩形边框，内部以等宽字体展示异常信息与调用栈，共八行。
- 第一行是异常类型及异常说明，第二行继续该说明；第二行开头有一个红色的弯折向右箭头。
- 两行 `// ... (omitted intermediate framework calls) ...` 为绿色，其余调用栈文字为黑色。
- 矩形框下方居中排列加粗图注 `Figure 1: Ghost Crash Stacks`。
- 图中没有坐标轴、刻度、图例或节点连接图，也没有多面板布局。

</details>
