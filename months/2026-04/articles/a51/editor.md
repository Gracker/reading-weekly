# 编者说明

## 版本与来源

- arXiv 页面只标注非独占分发许可，没有 CC 许可链接。
- 输入清单写 arxiv 与 canonical_url 为空。本轮按题名与作者检索到 arXiv:2512.18517v1（2025-12-20，IEEE 版式），作者 Babangida Bappah、Lauren G Bristol、Lamine Noureddine、Sideeq Bello、Umar Farooq、Aisha Ali-Gombe（路易斯安那州立大学），与所收 PDF 首页一致；source.json 已补入该 URL。所收 PDF 由 macOS Preview 生成（14 页），未与 arXiv v1 做字节比对。
- 网络检索另见 DOI 10.1109/RAID67961.2025.00040（RAID 2025），PDF 正文未标注会议，此 DOI 未从原件核实，仅供父代理参考。
- 表用罗马数字（TABLE I、II），图用 Fig. 1 到 3，均已截取。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：Android 9 到 14 / 四种架构、73.2% 存活成员至少一次偏移变化（摘要与结论）、89.60% / 6.37% / 3.66% 三类修改占比（§IV，与 73.2% 口径不同，精读区分正确）、34 个关键结构体、Thread 结构体 2584 → 6768 字节（162%）、符号数 15,698 → 19,115（22%）、跨架构差异 <0.1%、偏移序列 512→464→456→480→576→584、Android 10 的 355 次修改，均能在正文找到。
- 精读「1,067 次修改」「36%」「48%」「200MB」「177MB → 89MB」「DWARF 5」「影响分数 0.9」等可在正文或 TABLE I/II 找到，逐格以读图转写为准。
- 精读局限 2「当前最新稳定版已是 Android 16」、局限 3、4 对论文「未实现原型」「未测开销」的批评，是精读者的评注。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。Fig. 3（跨组件影响分析）为热力/柱状示意，未逐格转写。

**fig-1.png**（PDF 第 5 页；图片 SHA-256 `84d7789f95c21de7317afdfa5beefeb072d4ecb4eff6540af93d3a59ffeaa637`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中全部可见文字转写

### 左侧输入框
```text
AOSP
V9-V14
```

### 数据收集部分
顶部标题：
```text
Data collection
```

上方节点：
```text
AOSP Built
get-built libart.so
```

中间节点：
```text
Symbols Extraction
get Structures Info
```

下方节点：
```text
Structure
Repository
```

### 分析部分
顶部标题：
```text
Analysis
```

上方节点：
```text
Macro-Level
Version
Architecture Impact
Size Evolution
Symbol Count.
```

下方节点：
```text
Micro-Level
Members changes.
Offset Modification.
Structure Removal.
```

### 右侧影响分析节点
```text
Impact Analysis
Thread-enumeration
Heap
Object Recovery
```

### 右下方建议节点
```text
Recommendations
```

### 图注
```text
Fig. 1: Study Framework for Analyzing the Evolution of Android Runtime (ART) Structures and their Impact on Memory
Forensic Methodologies
```

## 图的结构说明

- 整体为**从左向右推进的流程图**，没有坐标轴、刻度或图例。
- 最左侧是一个浅红色矩形输入节点，内写 `AOSP / V9-V14`，通过空心右箭头连接到数据收集部分。
- **Data collection**：浅橙色竖向大框，内部有三个自上而下排列的白色矩形节点：
  1. `AOSP Built / get-built libart.so`
  2. `Symbols Extraction / get Structures Info`
  3. `Structure / Repository`
  
  上下相邻节点之间各有一根黑色向下实心箭头。数据收集大框右侧有一根空心右箭头，指向分析部分。
- **Analysis**：浅黄色竖向大框，内部有两个上下排列的白色矩形节点：上方为 `Macro-Level`，下方为 `Micro-Level`；两者之间没有可见箭头。
- 分析部分右侧的一根空心右箭头指向浅蓝色的 **Impact Analysis** 矩形节点。
- **Impact Analysis** 下方通过一根空心向下箭头连接到浅绿色的 **Recommendations** 矩形节点。
- 图注位于整幅流程图下方，分为两行。

</details>

**table-1.png**（PDF 第 6 页；图片 SHA-256 `3dce28b6cf5d11c65f20b3c5a88e1819b976cdde2dddb0ebd73a2933ebe0e172`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

```text
TABLE I: Evolution of ART Library Across Android Versions

RQ1: Changes in Binary Size: Our analysis of the ART
binary characteristics shows significant fluctuations in size
across versions. The binary size shows notable variation,
peaking in Android 11 at approximately 200MB for x86_64
architecture - a 36% increase from Android 10, as shown
in Table I(a). This substantial growth suggests a significant
expansion in runtime capabilities and features during this
period. However, we observe a dramatic shift in Android 13,
where the library size shrinks by approximately 48% compared
to Android 12 across all architectures (e.g., from 177MB for
12 to 89MB in 13 on ARM64). Using readelf, we examined
the binaries and found that the debug sections for Android 13
and 14 are encoded with DWARF 5, in contrast to DWARF 4
used in Android 9 through 12. Although the actual reduction
in binary size can vary depending on different compiler flags,
the amount of debug information, and optimization settings,
DWARF 5 in general produces smaller and more efficiently
parsed binaries especially in large, complex applications. In the
next research question we explore the actual symbol growth
across the different versions.
RQ2: Changes in Debugging Symbols: To better profile
the ART library, this research question examines debugging
symbol size as an additional metric. We evaluate how archi-
tecture and Android version influence the size of debugging
symbols. Specifically, given the significant reduction in binary
size and the new DWARF 5 encoding between Android 12 and
13/14 across all architectures, how does this impact the size
of symbols present in the binary?
The data in Table I shows that symbol count increases
almost linearly from Android version 9 to 14 across all
architectures, with a slight dip in Android 13. Notably, this
growth occurs despite a significant reduction in binary size
for Android 13 and 14, highlighting the efficiency of DWARF
5 in encoding rich debug information with a smaller footprint.
```

## 结构说明

- 图片是论文页面的单栏文字截取，顶部为表题：`TABLE I: Evolution of ART Library Across Android Versions`。**截图未显示表格本体**，没有可见的行列、表格数据、坐标轴、刻度或图例。
- 表题下方留有空白，随后是正文：
  - 第一部分以粗斜体 `RQ1:` 开头，后接斜体标题 `Changes in Binary Size:`，其余为正文；其中 `readelf` 为粗体。
  - 第二部分以粗斜体 `RQ2:` 开头，后接斜体标题 `Changes in Debugging Symbols:`，随后是研究问题段落及解释段落。
- 正文中的两处表号 `I` 分别位于 `Table I(a)` 和 `Table I` 内，均有红色细矩形框标注。
- 图中没有节点、箭头或多面板布局。

</details>

**table-2.png**（PDF 第 8 页；图片 SHA-256 `bcb36a3bfdd93bc6b8498684b99dabbc6419ba717b760c8c34426d1d396d4312`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

### 顶部标题

TABLE II: Structural Changes Analysis Across Android Versions

### 左栏（自上而下）

region. This strategy helps detect garbage collection (GC)
bugs earlier by reducing immediate region reuse. However,
cyclic region allocation also introduces the potential for
memory fragmentation at the region level. To mitigate this,
the feature is enabled only in debug mode, ensuring it can be
tested and validated without adversely affecting production
environments. These changes highlight a broader shift in
Android from version 10 onward toward enhanced memory
management and debugging capabilities. The structural
updates supporting these features, particularly in memory
allocation and garbage collection, significantly contributed to
the observed offset changes in runtime data structures during
this transition. For tools that rely on symbol-based analysis,
such as DroidScraper, these changes in symbol structure
composition and layout not only require updates to symbol
definitions, but also necessitate substantial modifications to
the underlying codebase in order to support Android 10 and
later versions.

RQ4: In-Depth ART Core Structural Evolution: The
Android Runtime environment relies heavily on three
fundamental structures: Runtime, Thread, and Heap. These
structures are critical for forensic analysis as they control
process execution, thread management, and memory allocation
- key aspects needed to reconstruct the system state from the
memory image. Our analysis examines both the absolute size
changes of these structures and their internal reorganization
patterns. The size evolution is particularly significant as
it reflects the addition of new capabilities and changes in
how the runtime manages system resources. A structure’s
growth often indicates new functionality or enhanced features,
while periods of size stability suggest architectural maturity.
Our size evolution analysis reveals distinct growth patterns
reflecting the changing roles and maturity of these structures.
As shown in Figure 2, the Thread structure demonstrates the
most dramatic growth, expanding from 2584 bytes in Android
9 to 6768 bytes in Android 10, a 162% increase. However,
this data structure seems to have stabilized since then. On
the other hand, the Runtime structure demonstrates the
most variable growth over time, expanding and/or shrinking
with each new version release. This variability reflects the
continuous changes in runtime management capabilities and

### 右栏（自上而下）

optimization features across versions. Overall, the Heap
structure had the most consistent pattern and size across
all the six versions analyzed, signifying the maturity of its
design. Our in-depth analysis of the Thread structure across
Android versions 9 and 10 reveals that Android 10 introduced
a new member, interpreter_cache_, which alone occupies
more than 4,000 bytes of memory. This thread-local cache is
designed for fast access and supports arbitrary pointer-sized
key-value pairs, with the value’s interpretation depending on
the key[39], thereby providing significant enhancement to the
runtime execution efficiency for interpreted code.

The big leap for the Runtime structure was from Android 11
to 12, showing a 62.7% increase. The newly added members
include -boot_class_path_checksums_, com-
pat_framework_, monitor_timeout_enable_,
monitor_timeout_ns_, is_profileable_,
madvise_willneed_vdex_filesize_, mad-
vise_willneed_odex_filesize_, madvise_-
willneed_art_filesize_, deny_art_apex_-
data_files_, force_java_zygote_fork_loop_,
perfetto_javaheapprof_enabled_, metrics_-
1680, metrics_reporter_, apex_versions_,
and app_info_.

Some of these new members are for compatibility behavior
management in the new Android Compatibility Framework.
Others are for runtime advice on the expected use of vdex,
odex, or art in the near future, security access control for
untrustworthy files, and other runtime metrics.

To analyze the distribution and intensity of internal changes,
we developed an impact score ranging from 0 to 1.0, where
higher scores indicate more significant structural modifica-
tions. This score considers three factors: the percentage of
members affected by offset changes, the ratio of new or
removed members to total members, and the magnitude of size
changes relative to the original structure size. For instance, a
score of 0.9 indicates that nearly all members were affected by
changes, while a score of 0.3 suggests more localized modi-
fications. The heat map visualization in Figure 3 uses these
impact scores to illustrate change patterns across versions.
For the Runtime structure, the high impact score (0.9) during

## 结构说明

- 图片是论文页面的局部，采用**左右双栏正文布局**，不是可见的节点关系图或数据表。
- 顶部居中有标题“TABLE II: Structural Changes Analysis Across Android Versions”，但图片中**没有显示对应表格的行列、边框或数据单元格**。
- 左栏上部是上一段的续文，以“region.”开头；中部另起研究问题小节，“RQ4:”为加粗斜体，后面的“In-Depth ART Core Structural Evolution:”为斜体。
- 左栏末句延续到右栏顶部，右栏随后依次为 Runtime 新增成员说明、成员用途说明、影响分数说明。
- 新增成员名称使用等宽字体，多处在行尾断开；上面转写保留了可见的换行及连字符。
- “DroidScraper”为粗体。
- 左栏“Figure 2”中的数字 **2** 外有红色细框；右栏“Figure 3”中的数字 **3** 外有红色细框；引用 **[39]** 中的 **39** 外有绿色细框。
- 图中没有节点、箭头、坐标轴、刻度、图例或独立面板。底部文字被图片边界截断。

</details>

**fig-2.png**（PDF 第 9 页；图片 SHA-256 `dd65bd286b1ddf4c574901ffbac3040b2b122147ed89f01cbbe3856a6ccc1b83`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中全部可见文字

### 坐标轴标题
- 纵轴：`Structure Size (bytes)`
- 横轴：`Android Version`

### 横轴刻度标签（从左到右）
- `Android 9`
- `Android 10`
- `Android 11`
- `Android 12`
- `Android 13`
- `Android 14`

### 纵轴刻度标签（从下到上）
- `2000`
- `3000`
- `4000`
- `5000`
- `6000`
- `7000`

### 图例（从上到下）
- `Runtime Structure`
- `Thread Structure`
- `Heap Structure`

### 蓝色折线旁的数字标签（从左到右）
- `1576`
- `1488`
- `1544`
- `2512`
- `2608`
- `3016`

### 黄色注释框

左上方：
```text
Thread Restructuring
(+162%)
```

中部：
```text
Major Runtime Expansion
(+62.7%)
```

### 图注
```text
Fig. 2: Evolution of Core Structure Sizes in Android Runtime
```

## 图的结构说明

- 这是一张**单面板折线图**，横轴为 Android 版本，纵轴为结构大小，单位为字节。绘图区内有浅灰色虚线网格。
- 图中共有三条折线，每条线在六个 Android 版本处各有一个数据节点：
  - **蓝色折线、圆形节点**：`Runtime Structure`。从 Android 9 到 Android 10 略降，之后上升，其中 Android 11 到 Android 12 的上升较明显。六个节点上方均标有数值。
  - **红色折线、方形节点**：`Thread Structure`。从 Android 9 到 Android 10 大幅上升，之后基本保持平稳。
  - **绿色折线、三角形节点**：`Heap Structure`。整体缓慢上升。
- 图例位于绘图区右侧，三个图例项竖向排列。
- 左上方的黄色圆角注释框部分伸出绘图区左边界；黑色箭头指向 Android 10 对应的红色方形节点。
- 中部偏右的黄色圆角注释框位于蓝色折线上方；黑色箭头指向 Android 12 对应的蓝色圆形节点。
- 横轴版本标签倾斜排列；图注位于整张图的底部。

</details>
