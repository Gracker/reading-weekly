# 编者说明

## 版本与来源

- arXiv 页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 所收 PDF 为 arXiv:2503.04003v3（2026-01-27），与 arXiv 最新版一致（v1 2025-03-06，v2 2026-01-24）。首页标注 AST 2026（International Conference on Automation of Software Test），DOI 10.1145/3793654.3793745。作者 Moshood Fakorede、Umar Farooq（路易斯安那州立大学）。
- 4 张图、2 张表、1 个算法均已截取。原译稿正文没有引用图 3（清单 2 缺失回调的对比），本包在 §3.1 讨论回调缺失的段落后补入原图并加编注。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：350 万应用 / 2 亿多兼容车辆 / 363 款支持 Android Auto（截至 2025 年 3 月）、98 个 issue / 14 个仓库、媒体播放 59（60.2%）/ UI 31（31.6%）/ 语音 8（8.2%）、31 个应用 650 万行代码、27 处违规 vs Lint 2 处（13 倍）、无假阳性无假阴性（正文 §5 原话「27 issues with no false positives or false negatives」，精读「零漏报」有出处）、4.2 秒 vs 11.1 秒（2 倍）、14 个被确认 / 8 个已修复合并 / 1 到 4 周、37 款声称支持的应用，均能在正文找到。
- 精读「可执行映射」提到 App Startup / Jetpack Startup，是精读者自己的关联，不是论文内容。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 1（Android Auto 问题示例截图）与算法 1（伪代码）未逐字转写。

**fig-2.png**（PDF 第 2 页；图片 SHA-256 `3832d12df8238aa5892307be88fa42cecf092c9914807d2b712fa3ce53d8817c`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中可见文字转写

### 上方面板
```text
Class: MediaBrowserService

dummyMain()

onGetRoot()

onCreate()

onLoadChildren()
```

### 下方面板
```text
Class: MediaSessionCallback

<init>()

onPlay()

onPause()

onStop()

onPlayFrom
MediaId()

onPlayFrom
Search()
```

其中，`onPlayFromMediaId()` 与 `onPlayFromSearch()` 在节点内分为两行显示，上面按图中换行转写。

### 右侧组件与箭头标签
从上到下：
```text
invokes
Host UI request

invokes
Voice/Assistant

invokes
Host Events
```

### 图例
```text
Edges in ICFG
New edges in CCFG
```

### 图注
```text
Figure 2: Car Control Flow Graph (CCFG) for Android Auto
media apps. Nodes and arrows in black represent standard
ICFG code paths; gray nodes indicate required callbacks for
UI compliance, and yellow nodes indicate required callbacks
for media or voice compliance. Green arrows illustrate host-
driven edges added in the CCFG: the Host UI request invokes
UI callbacks (onGetRoot(), onLoadChildren()), while Host
Events and Voice/Assistant components invoke the required
media and voice command callbacks (onPlay(), onPause(),
onStop(), onPlayFromMediaId(), and onPlayFromSearch()).
```

## 图的结构说明

- **整体布局**：左侧为上下排列的两个矩形类面板；右侧为三个组件框及箭头说明，下方为两项图例。整图底部是图注，无坐标轴或刻度。
- **上方面板 `Class: MediaBrowserService`**：
  - 顶部中央为白色椭圆节点 `dummyMain()`。
  - 下方从左到右依次为黄色节点 `onGetRoot()`、白色节点 `onCreate()`、黄色节点 `onLoadChildren()`。
  - `dummyMain()` 以绿色箭头分别连接 `onGetRoot()` 和 `onLoadChildren()`，以黑色箭头连接 `onCreate()`。
- **下方面板 `Class: MediaSessionCallback`**：
  - 顶部中央为白色椭圆节点 `<init>()`；上方面板的 `onCreate()` 通过向下的黑色箭头连接它。
  - 其下分布五个灰色椭圆节点：左侧 `onPlay()`，左下 `onPause()`，中下 `onStop()`，右下 `onPlayFromMediaId()`，右侧 `onPlayFromSearch()`。
  - `<init>()` 通过绿色箭头分别连接这些回调节点。
  - `onPlayFromSearch()` 节点另有绿色轮廓。
- **右侧组件**：
  - 从上到下为黄色圆角框 `Host UI request`、带绿色边框的灰色圆角框 `Voice/Assistant`、灰色圆角框 `Host Events`。
  - 三个框左侧各有一条向右指向框的浅灰色箭头，上方均标注 `invokes`。
- **图例**：
  - 黑色箭头对应 `Edges in ICFG`。
  - 绿色箭头对应 `New edges in CCFG`。

</details>

**fig-4.png**（PDF 第 6 页；图片 SHA-256 `e3c69464ed250fe0419c9e9a2936ec58f433dc19cffce2c3867d5c5c8fcaed95`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、图中可见文字转写

### 左侧输入
```text
APK
Android Auto
App
```

### 配置分析区域

代码框：
```xml
<application>
...
<meta-data
android:name="com.google.android
.gms.car.application"
android:resource="@xml/app_desc"
/>
...
</application>
```

代码框下方：
```text
AndroidManifest.xml
```

右侧文件名与省略标记：
```text
app_desc.xml
more.xml
....
...
```

区域下方：
```text
Configuration Analysis
```

### 中间特征与元数据区域
```text
Android Auto features
& Metadata
```

文件图标：
```text
DEX
```

### 静态分析区域

框内上部：
```text
Car-Control Flow Graph
```

框内下部：
```text
– Media Playback Checker
– User Interface Checker
– Voice Command Checker
```

区域下方：
```text
Static Analysis
```

### 右侧输出
```text
Android Auto
Compliance Results
```

### 图注
```text
Figure 4: Overview of AutoComply: the process starts from configuration analysis to extract Android Auto features and
metadata, followed by static analysis, and generating Android Auto compliance results.
```

其中，图注中的 “AutoComply” 使用小型大写字母样式。

## 二、图的结构说明

- 整体是从左向右排列的流程图，无坐标轴、刻度或独立图例。
- **最左侧**是带 Android 标志和“APK”文字的文件图标，下方标注“Android Auto App”。
- 一条粗灰色右箭头从 APK 指向 **Configuration Analysis** 区域。
  - 该区域由一个大矩形框包围。
  - 左侧内嵌代码框，显示 `AndroidManifest.xml` 中的配置片段。
  - 从代码框附近引出两条深色弯箭头，分别指向右侧的 `app_desc.xml` 和 `more.xml`；其下还有绿色省略点。
- 配置分析区域经粗灰色右箭头连接到中间的**剪贴板图标**，下方标注“Android Auto features & Metadata”。
- APK 还通过一条跨越图上方的深色长弧形箭头连接到 **DEX 文件图标**。
- **静态分析框**位于中右部：
  - DEX 图标通过较短的粗灰色右箭头进入框的上半部分。
  - 特征与元数据剪贴板通过另一条粗灰色右箭头进入框的下半部分。
  - 框内以水平线分为上下两区，上区是“Car-Control Flow Graph”，并有黑色向下箭头指向下区。
  - 下区列出三个 Checker。
  - 框下方标注“Static Analysis”。
- 静态分析框通过粗灰色右箭头连接到最右侧的**结果剪贴板图标**；图标内有一个叉号和三个勾号，下方标注“Android Auto Compliance Results”。
- 整张图的底部是一条两行排布的加粗图注。

</details>

**table-1.png**（PDF 第 4 页；图片 SHA-256 `3f74f536a2fe407944979732efcad3c8a8f5063652e8be468cc3855bd6b2d273`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

以下按“顶部表格 → 左栏正文 → 右栏正文”的顺序转写。保留图中可见的英文、数字、代码及行末断词；底部正文在图片边缘处截断。

### 顶部表格

**Table 1: Android Auto Issue Types and Root Causes.**

| Type | Root Cause | Issue Example | Issue Description |
|---|---|---|---|
| T1: Media Playback | Incomplete callback implementation | AntennaPod #2380 | After completing a podcast episode, the app displays the episode list instead of showing information about the next podcast being played. |
|  | State management errors | Vinyl Music Player #348 | The app crashes when a song is liked using Android Auto. |
| T2: User Interface | Missing callbacks | Harmony-Music #111 | No user interface displayed in Android Auto. |
|  | Incorrect hierarchy structure | Podcini #57 | The Android Auto UI has been broken for several releases. |
| T3: Voice Commands | Missing intent filter | Ultrasonic #827 | App fails to support all required voice commands, such as not switching to the requested audio track when a voice command is issued. |
|  | Unimplemented callback | Vinyl Music Player #376 | Required voice commands not supported, such as failing to start the requested track after recognizing the command. |

### 左栏正文

**Root Causes.** As shown in Table 1, media playback violations stem  
from two primary root causes. First, *incomplete callback implemen-*  
*tation* occurs when developers implement basic playback callbacks  
(`onPlay()`, `onPause()`) but omit others (`onSkipToNext()`, `onSkip-`  
`ToPrevious()`, `onStop()`). This partial implementation works on  
phones where users interact with on-screen buttons, but fails in ve-  
hicles where all controls must work through callbacks. Second, *state*  
*management errors* occur when callbacks fail to properly update  
playback state (playing, paused, stopped) or metadata (current track,  
duration), causing the vehicle display to show incorrect information  
or become unresponsive.  
**Why This is Auto-Specific.** In standard Android apps, playback  
controls are typically triggered by onClick listeners attached to  
UI buttons. In Android Auto, the vehicle system invokes callbacks  
even without the app’s UI being visible, requiring a fundamentally  
different implementation pattern.

*2.3.2　T2: User Interface Violations (31.6%).* UI violations involve in-  
correct or missing implementation of `MediaBrowserService` call-  
backs that populate the vehicle’s display with browsable content  
hierarchies.

#### 左栏浅色圆角框

**Platform-Specific Requirement for User Interface:** Android  
Auto requires apps to implement `MediaBrowserService` callbacks  
(`onGetRoot()`, `onLoadChildren()`) that return structured content hi-  
erarchies. The vehicle system invokes these callbacks to build the User  
Interface, apps cannot directly control when or how their content  
appears.

#### 左栏圆角框下方

**Root Causes.** Table 1 identifies two root causes for UI violations.  
*Missing callbacks* occur when apps declare MediaBrowserService  
but fail to implement `onGetRoot()` or `onLoadChildren()`, result-  
ing in blank screens. *Incorrect hierarchy structure* happens when  
apps implement callbacks but return improperly structured Medi-  
aItem objects (missing required metadata, incorrect flags, or invalid  
parent-child relationships), causing rendering failures or navigation  
errors.  
**Why This is Auto-Specific.** Standard Android apps control UI  
rendering through Activities and direct view manipulation  
(`findViewById()` and `setContentView()`). Android Auto inverts  
this model: apps must describe their content structure through  
callbacks, and the vehicle system decides when and how to render  
it. This inverted control model is unique to Android Auto.

*2.3.3　T3: Voice Command Violations (8.2%).* Voice command viola-  
tions involve missing or incorrect handling of voice action intents  
necessary for hands-free operation.

### 右栏正文

#### 右栏顶部浅色圆角框

**Platform-Specific Requirement to avoid Distraction:** Android Auto  
requires apps to handle `MEDIA_PLAY_FROM_SEARCH` intents and imple-  
ment `onPlayFromSearch()` callback to enable Google Assistant voice  
commands which is mandatory for safety compliance.

#### 圆角框下方正文

**Root Causes.** As detailed in Table 1, voice command violations  
have two primary causes. *Missing intent filters* occur when apps fail  
to declare the `MEDIA_PLAY_FROM_SEARCH` intent filter in their man-  
ifest, preventing Google Assistant from routing voice commands to  
the app. *Unimplemented callbacks* happen when apps declare the  
intent filter but don’t implement `onPlayFromSearch()`, causing  
voice commands to be silently ignored.  
**Why This is Auto-Specific.** Voice command integration is op-  
tional for standard Android apps but mandatory for Android Auto  
due to safety requirements: Drivers must be able to control apps  
without looking at or touching the screen.

### 2.4　Discussion and Implications

#### 黑色边框浅色文本框

**Answer to RQ1:** Our study reveals that Android Auto compli-  
ance violations fall into three categories corresponding to the  
platform’s core requirements: media playback control (60.2%), UI  
content provision (31.6%), and voice command handling (8.2%).  
These violations mostly stem from Android Auto’s inverted  
control model, where the vehicle system, not the app, initiates  
callbacks to render UI and handle user interactions.

#### 文本框下方正文

**Comprehensiveness of Categories.** Our three categories map di-  
rectly to Android Auto’s documented compliance requirements [8]:  
T1 corresponds to MediaSession callback requirements, T2 corre-  
sponds to MediaBrowser hierarchy requirements, and T3 corre-  
sponds to voice action requirements. This mapping suggests our  
taxonomy captures the platform’s fundamental compliance dimen-  
sions. While additional edge cases may exist, these three categories  
represent the mandatory requirements all Android Auto media apps  
must satisfy.  
**Toward Automated Detection.** Our analysis of 98 Android Auto  
violations reveals recurring patterns with similar fixes across apps.  
For example, the missing `onGetRoot()` and `onLoadChildren()` UI  
callbacks (Section 3) appears in multiple repositories with identical  
solutions. This recurrence, combined with evidence of develop-  
ers referencing fixes from other apps, suggests that compliance  
knowledge can be generalized and automated. Table 1 shows that  
violations cluster around three core requirements with identifiable  
root causes. We systematically extracted compliance checking rules  
from these violations and designed AutoComply, targeting An-  
droid Auto-specific patterns: missing MediaSession callbacks (T1),

[图片至此截断；“AutoComply”在原图中使用小型大写字形。]

## 二、结构说明

- **整体布局**：这是一张论文页面截图，上部为横跨页面宽度的表格，下部为左右双栏正文，并非节点—箭头式流程图。
- **表格结构**：
  - 标题居中放在表格上方。
  - 共四列：`Type`、`Root Cause`、`Issue Example`、`Issue Description`。
  - 分为 T1、T2、T3 三组，每组列出两种根因及对应问题示例、描述。
  - 类别文字采用斜体；表头为粗体。
  - 使用横线划分表头、类别组和表格底部，没有可见竖向网格线。
- **左栏**：
  - 先呈现媒体播放问题的根因及 Auto 特殊性说明。
  - 接着是 `2.3.2` 用户界面违规小节，中间有一个浅色圆角框，说明用户界面的平台专属要求。
  - 下方继续给出根因与 Auto 特殊性说明。
  - 栏底开始 `2.3.3` 语音命令违规小节。
- **右栏**：
  - 顶部是浅色圆角框，说明避免分心的平台专属要求。
  - 随后为语音命令违规的根因与 Auto 特殊性说明。
  - 中部出现较大的粗体标题 `2.4 Discussion and Implications`。
  - 标题下有黑色矩形边框文本框，以 `Answer to RQ1:` 开头。
  - 框下是类别完备性与自动化检测的讨论，最后一段在图片底部被截断。
- **节点、箭头、坐标轴与图例**：图中没有节点、箭头、坐标轴、坐标刻度或图例。

</details>

**table-2.png**（PDF 第 8 页；图片 SHA-256 `f24bceec1904f9f6c9e4fbad84ee5bb04db841c7199266665b6426fd25373df1`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、逐字转写

### 表题

Table 2: Detailed static analysis results when Android Lint and AutoComply applied on selected Android Auto apps. Stars:  
Number of GitHub stars; Downloads: Downloads on Google Play; KLOC: Source code size (thousands of lines); Commit: Latest  
commit hash; TP: True Positives; FP: False Positives; Time(s): Analysis time in seconds.

### 表格

（原图中 AutoComply 使用小型大写字形；下表以文字形式呈现。表中“–”为原图可见的横线。）

| # | Repository | Stars | Downloads | KLOC | Commit | Android Lint TP | Android Lint FP | Android Lint Time | AutoComply TP | AutoComply FP | AutoComply Time |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | anandnet/Harmony-Music [1] | 1.4K | – | 35 | ff91d19 | 0 | 0 | 1 | 3 | 0 | 1 |
| 2 | antoinepirlot/Satunes [2] | 38 | – | 138.8 | 24e3933 | 0 | 0 | 1 | 2 | 0 | 18 |
| 3 | DJDoubleD/refreezer [9] | 433 | 49K | 34.7 | aecf242 | 0 | 0 | 1 | 1 | 0 | 4 |
| 4 | gokadzev/Musify [15] | 2.4K | 467K | 9.5 | f524674 | 0 | 0 | 1 | 3 | 0 | 2 |
| 5 | jellyfin/jellyfin-android [20] | 1.7K | 1M+ | 158.9 | 7886df9 | 0 | 0 | 140 | 2 | 0 | 7 |
| 6 | KRTirtho/spotube [21] | 33.9K | – | 68.2 | 8c1337d | 0 | 0 | 1 | 3 | 0 | 2 |
| 7 | LISTEN-moe/android-app [25] | 258 | – | 90.4 | 4194aeb | 0 | 0 | 30 | 2 | 0 | 3 |
| 8 | namidaco/namida [32] | 2.9K | 289K | 92.9 | 675dc79 | 0 | 0 | 1 | 2 | 0 | 3 |
| 9 | nextcloud/news-android [33] | 705 | 5K+ | 223.5 | 9636d61 | 0 | 0 | 18 | 1 | 0 | 5 |
| 10 | nt4f04uNd/sweyer [34] | 209 | – | 27.5 | e5abe5a | 0 | 0 | 1 | 3 | 0 | 2 |
| 11 | OxygenCobalt/Auxio [35] | 2.3K | – | 47.9 | fce77ec | 1 | 0 | 198 | 1 | 0 | 6 |
| 12 | quran/quran_android [36] | 2.1K | 50M+ | 58.2 | f5bd3dc | 0 | 0 | 138 | 1 | 0 | 6 |
| 13 | Simple-Music-Player [40] | 1.3K | – | 215.3 | 498086a | 0 | 0 | 64 | 1 | 0 | 8 |
| 14 | sosauce/CuteMusic [41] | 363 | 4K | 30.4 | 97bb20b | 1 | 0 | 119 | 1 | 0 | 2 |
| 15 | timusus/Shuttle2 [42] | 208 | – | 295.5 | 6fd520f | 0 | 0 | 315 | 1 | 0 | 21 |
| **Total Issues / Geomean Time (s)** | | | | | | **2** | **0** | **11.1** | **27** | **0** | **4.2** |

### 表格下方左栏正文

```text
that (i) have commits after January 2024 (i.e., actively-maintained),
(ii) have at least 30 stars and are not forks, (iii) have a public issue
tracking system (for submitting issue reports). Finally, we manually
filtered the results for duplicates, library repositories, and plugins.
    This dataset, Corpus-G, consists of 31 Android Auto apps with
a total of 6.5 million lines of code. The availability of source code
enables a direct comparison between AutoComply and Android
Lint [16], facilitating a comprehensive assessment of their detection
capabilities. The collected apps differ in functionality, size, and com-
plexity, providing a well-rounded sample for analyzing compliance
challenges in Android Auto development.
    Android Lint [16] is a static analysis tool provided by Google to
detect potential issues in Android apps. It includes basic compliance
checks for Android Auto, primarily focusing on media playback
compliance. In our evaluation, we used Android Lint as a baseline
to compare its issue detection capabilities against AutoComply,
highlighting differences in coverage and accuracy.
    Our experiments were conducted on an Apple MacBook Pro
equipped with Intel Core i7 2.7 GHz Quad-Core processors and
16GB of memory, reflecting a typical system configuration acces-
sible to most app developers. For testing on a physical device, we
utilized a Google Pixel 7a running Android 14.0.
```

### 左栏小节标题及正文

```text
5.2    RQ2: Effectiveness of AutoComply

To evaluate the applicability of AutoComply, we applied it to Corpus-
G, a dataset of 31 open-source Android Auto apps spanning diverse
categories. The objective was to assess whether AutoComply could
effectively detect compliance issues across various real-world apps
and remain computationally efficient for large scale analysis. Our
analysis identified 27 compliance issues across 15 apps, spanning
media playback, UI constraints, and voice command handling. These
findings demonstrate that Android Auto compliance challenges are
common even in actively maintained apps. The geometric mean
analysis time per app was 4.2 seconds, showing that AutoCom-
ply can efficiently analyze apps of varying complexity without
significant overhead.
    The evaluation followed a two-step process. First, we performed
static analysis on the selected apps to identify potential compliance
```

### 右栏正文

```text
violations. Next, we tested these apps in a real vehicle to verify the
detected issues in a real execution environment.
    All identified issues were manually validated, confirming their
impact on app behavior. As discussed later in this paper, the verified
issues were also reported to developers, reinforcing the practical
relevance of AutoComply. This evaluation examines the tool’s
ability to detect Auto compliance violations accurately while mini-
mizing incorrect detections. The results are summarized in Table 2,
under the AutoComply columns.
Issue Detection Accuracy. Across the evaluated apps, AutoCom-
ply correctly identified 27 compliance issues without reporting any
false positives or missing any expected violations. The absence of
false negatives shows that the tool successfully captures all relevant
compliance issues, while the lack of false positives indicates that
its detections are highly reliable. These results highlight Auto-
Comply’s strong detection capabilities, providing developers with
precise and actionable findings.
Discussion. As mentioned previously, cross-platform apps may
implement Android Auto functionality differently, requiring addi-
tional support in AutoComply to handle such variations. Similarly,
apps incorporating C/C++ may introduce compliance-related logic
outside the primary Java/Kotlin codebase, necessitating further
enhancements. While AutoComply performs exceptionally well
for Java/Kotlin-based Android Auto apps, its applicability to multi-
language projects requires further evaluation. Many modern An-
droid Auto apps integrate JavaScript (e.g., React-Native), Dart (i.e.
Flutter) for functionalities such as UI rendering or media playback.
Since AutoComply primarily analyzes Java/Kotlin code, it may not
detect compliance-related logic implemented in other languages,
potentially leading to false positives in hybrid apps.
```

### 右下角方框内文字

```text
Answer to RQ2: AutoComply achieves high accuracy in de-
tecting Android Auto compliance issues, correctly identifying
27 issues with no false positives or false negatives.
These results demonstrate that AutoComply provides reliable
checks on real-world Android Auto apps.
```

## 二、结构说明

- **顶部为跨双栏的表格**：表题位于最上方，分三行；下方为 Table 2。
- **表格采用两层表头**：
  - 左侧依次为 `#`、`Repository`、`Stars`、`Downloads`、`KLOC`、`Commit`。
  - 右侧分为 `Android Lint` 和 `AutoComply` 两个分组，每组下设 `TP`、`FP`、`Time` 三列。
  - 表体包含编号 1–15 的应用记录，最底部为加粗的 `Total Issues / Geomean Time (s)` 汇总行。
  - 表格使用横线划分表头、表体及汇总行，没有纵向网格线。
- **表格下方为双栏论文正文**：
  - 左栏先展示前文延续内容，随后出现加粗小节标题 `5.2 RQ2: Effectiveness of AutoComply`。
  - 左栏末尾的句子接续到右栏顶部。
  - 右栏包含加粗段首标签 `Issue Detection Accuracy.` 和 `Discussion.`。
- **右下角为独立结论框**：黑色边框、浅灰底，段首 `Answer to RQ2:` 加粗。
- 本图没有流程节点、箭头、坐标轴、刻度或图例，也没有代码块；上述代码块仅用于保留转写文字的原始换行。

</details>

**fig-3.png**（PDF 第 5 页；图片 SHA-256 `64ca27d7af731dbd9673e6bd7d2a8844b442545f5a5e67ada46578c69d07be71`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 逐字转写

```text
1  public class MusicService
2      extends MediaBrowserServiceCompat {
3
4      @Override
5      public void onCreate() {
6          super.onCreate();
7          // MediaSession initialization
8      }
9
10     // NEW: Host-invoked callbacks
11     @Override
12     public BrowserRoot onGetRoot(...) {
13         if (isValidAutoClient(...)) {
14             return new BrowserRoot(
15                 MEDIA_ROOT_ID, null);
16         }
17         return new BrowserRoot(
18             EMPTY_ROOT_ID, null);
19     }
20
21     @Override
22     public void onLoadChildren(...) {
23         ...
24         result.sendResult(mediaItems);
25     }
26 }
```

代码框下方文字（保留可见换行）：

```text
Code 3: Corrected implementation
Figure 3: Comparison showing the missing callbacks (list-
ing 2) that cause UI failures and their correct implementation
(listing 3) that enables proper Android Auto rendering.
```

### 图的结构说明

- 图片为单个代码面板，无节点、箭头、坐标轴或图例。
- 上部为浅绿色背景、绿色细边框的代码框，左侧标有第 1–26 行的行号；部分两位数行号的左缘受到图片边界裁切。
- 代码展示 `MusicService` 类，包含 `onCreate()`、`onGetRoot(...)` 和 `onLoadChildren(...)` 三个方法。关键字使用粗体，注释使用灰色文字。
- 代码框下方居中显示粗体标题“Code 3: Corrected implementation”。
- 最下方为三行粗体图注，以“Figure 3:”开头。

</details>
