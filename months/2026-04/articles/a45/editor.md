# 编者说明

## 版本与来源

- arXiv 页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 所收 PDF 为 arXiv:2502.04202v1（2025-02-06），与 arXiv 最新版一致；arXiv 只有 v1。作者 Wei Liu、Feng Lin、Linqiang Guo、Tse-Hsun (Peter) Chen（Concordia）、Ahmed E. Hassan（Queen's）。
- 6 张图与 1 张表（TABLE I）均已截取。原译稿正文没有引用 TABLE I，本包在 §IV 有效性讨论前按原文位置补入原图并加编注。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：Table I 三类卡顿的精确率/召回率/F1（掉帧 0.92/0.98/0.95，长加载 0.91/0.96/0.93，冻结 0.91/0.95/0.93）、平均精确率 0.91 召回率 0.96、一分钟 60fps 录屏 3,600 帧、100ms 阈值、录屏响应时间差异 10ms 以内、5 位用户体验专家标注，均能在正文找到。
- 精读把三类卡顿的根因分别写成「渲染过慢、资源加载慢、UI 线程阻塞」，并写「滚动中的卡顿优先级更高」；这些是精读对论文排序维度与动机的概括，正文措辞更保守，阅读时以 §III 为准。
- 「对 Android 性能优化工作的启示」提到 Perfetto FrameTimeline 等，是精读者自己的工具映射，不是论文内容。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 1（录屏帧序列示意）、图 5（占位符示例截图）、图 6（界面示意）为示例或截图类图，未逐字转写。

**fig-3.png**（PDF 第 5 页；图片 SHA-256 `7ed0e525d1eb87a38c8a7ff93575a9727f1c8a4290e4a80b1a2639aaea2fe8f9`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 可见文字转写

### 主流程（从左至右）
- `Record`
- `Screencast`
- `GUI Lag`
- `Detector`

手机录屏缩略图内含多行微小文字，但当前分辨率下无法可靠辨认，标为：
- `[unclear]`

### 右侧表格
表格上方标题：
- `GUI lags`

表头从左至右：
- 第一列表头为空
- `screencast`
- `type`
- `f_start`（`start` 为下标）
- `f_end`（`end` 为下标）
- `duration`

第一列各行：
- `1`
- `2`
- `...`

其余可见单元格为空。

### 图注
`Fig. 3: The overall architecture of GUIWatcher.`

## 图的结构说明

- 图为横向流程图，整体从左向右排列。
- 最左边缘可见一小段被裁切的黑色圆角边框，内部内容未显示。
- 左侧有标注为 `Record` 的蓝色右向箭头，指向一张竖直的手机录屏缩略图。
- 缩略图上方标注 `Screencast`；缩略图中央叠有黑色圆圈与向右的播放三角形。
- 缩略图右侧的蓝色箭头指向矩形节点，节点内分两行写着 `GUI Lag` 和 `Detector`。
- 检测器右侧再以蓝色右向箭头连接到 `GUI lags` 表格。
- 表格采用深蓝色表头、浅蓝灰色数据行与白色网格线；包含六列，显示三行数据位置，第一列依次为 `1`、`2`、`...`。
- 表格右边缘还有一个被画面裁切的右向箭头局部。
- 深蓝色虚线用于分隔流程区域：录屏区域右侧有竖向虚线，检测器区域左侧另有竖向虚线；图的下部还有横向虚线边界。
- 底部居中为图注。本图没有可见的坐标轴、坐标轴刻度或独立图例。

</details>

**fig-2.png**（PDF 第 3 页；图片 SHA-256 `104a5aaff965187393ea958cb68fe349f2cf4a6ba55395c9e2333bc674ae92d8`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

以下按图中位置转写。左侧正文有部分文字被图像边缘裁切；截图内部的微小文字多数无法可靠辨认，均标为 `[unclear]`，不作补全。

## 一、顶部帧序列及图注

从左到右依次为：

```text
f₁
PTS = 0ms

f₂
PTS = 16ms

f₃
PTS = 33ms

f₄
PTS = 50ms

f₅
PTS = 66ms

f₆
PTS = 83ms

f₇
PTS = 100ms

f₈
PTS = 116ms

f₉
PTS = 133ms
```

图注：

```text
Fig. 1: A sequence of frames in a recorded screencast, with each frame annotated by index (e.g, f₁) and PTS.
```

## 二、左侧正文

以下保留图中可见的断行与行末连字符。各行左端被裁掉的部分不作补全。

```text
[unclear]eencast is also recorded at 60 FPS, with approximately
[unclear]illiseconds [23] between consecutive frames. Therefore,
[unclear]ast playbacks reflect what users see on the mobile
[unclear] and analyzing the screencast can help identify per-
[unclear]ce issues (e.g., lags) that occur during app usage.
[unclear]re 1 illustrates a screencast composed of 9 frames, each
[unclear]ed with a timestamp indicating its Presentation Time
(PTS). For example, frame 1 (f₁) is shown at timestamp
[unclear] followed by frame 2 (f₂) at timestamp 16 ms, and so
[unclear]ating a seamless transition that users perceive as smooth
[unclear]tion performance. However, if these transitions are not
[unclear]d smoothly, they can result in noticeable GUI lags.
```

斜体小节标题：

```text
[unclear]ee Types of GUI Lags that Indicate Possible Perfor-
[unclear] Issues
```

后续正文：

```text
[unclear]ur collaboration with Company A, we uncovered three
[unclear] types of GUI lags that significantly impacted the user
[unclear]nce: janky frames, long loading frames, and frozen
[unclear]. These performance issues reflect GUI lags and neg-
[unclear] impact user-perceived app quality. Every GUI lag is
[unclear]ed as an interval [f_start, f_end], where f_start and f_end
[unclear] the start and end frame indices of the lag within
[unclear]eencast (i.e., a sequence of frames). For the lag to
[unclear]eptible to end-users, the frames before and after the
[unclear] need to exhibit continuous transition, which allows
[unclear]e perceive the lag in the transition frames. Below, we
[unclear]e the three types of GUI lags that we studied.
[unclear]anky Frames: Mobile OSes like Android render the UI
```

## 三、右侧图 2

### 面板 (a)

该面板上排有六张手机页面截图。下方标签从左到右为：

```text
f₁
PTS = 0ms

f₂
PTS = 16ms

f₃
PTS = 66ms

f₄
PTS = 83ms
```

其中第三、第四张截图下方没有可见的帧编号与时间标签。

截图内能够辨认的文字片段包括：

```text
TEXAS NEWS
Top Stories
Popular
Add
your own
feed
OK, let's
[unclear]
```

其余截图内新闻标题、导航文字、状态栏数字及提示文字：`[unclear]`。

面板说明：

```text
(a) Janky frames between [f₂, f₃]
```

### 面板 (b)

六张手机页面截图下方，从左到右为：

```text
f₁
f₂
f₃
f₄
f₅
f₆
```

截图中的商品图片、价格、按钮和底部导航文字可见，但文字及数字无法可靠逐字辨认：

```text
[unclear]
```

面板说明：

```text
(b) Long loading frames between [f₂, f₄]
```

### 面板 (c)

六张新闻页面截图下方，从左到右为：

```text
f₁
f₂
f₃
f₄
f₅
f₆
```

第一张截图中可辨认的标题与署名：

```text
Brownsville: Driver charged
after eight migrants killed
in Texas

By Bernd Debusmann Jr
BBC News
```

其他截图中也显示该新闻页面的部分标题和正文；受字号限制，其余文字与状态栏内容为：

```text
[unclear]
```

面板说明：

```text
(c) Frozen frames between [f₂, f₄]
```

图 2 总图注：

```text
Fig. 2: Three types of GUI lags.
```

## 四、图的结构说明

- **整体布局**：图像顶部是图 1 的九帧标签及图注；下方为左右两栏，左栏是论文正文，右栏是图 2。
- **图 1**：九个帧位置横向排列，编号由 \(f_1\) 至 \(f_9\)，每个编号下面标注对应的 PTS。截图上边缘只保留了各帧的一小段黑色横边。
- **图 2**：由 **(a)、(b)、(c) 三个纵向堆叠的面板**构成，每个面板包含六张横向排列的手机截图。
  - **(a)** 展示新闻应用页面序列；中间第三、第四张截图带虚线边框。六张截图中仅四张下方标有帧编号和 PTS。
  - **(b)** 展示购物页面序列；前部为商品图，中间多张截图下半部分为浅灰加载区域，后部出现商品细节图。
  - **(c)** 展示新闻文章页面序列，各帧呈现文章不同位置或相近页面内容。
- 图中没有可见的连接箭头、节点连接关系、坐标轴、坐标刻度或独立图例；各截图依靠从左至右的排列及帧编号表达时间顺序。

</details>

**table-1.png**（PDF 第 7 页；图片 SHA-256 `51fbbafc4ecf18178316d0f68c663a2aa11b010fa77843d1f30a60d22c59a238`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

```text
TABLE I: Results of GUIWatcher in detecting performance
GUI lags across different lag types.

Lag type                 Precision    Recall    F1-Score
Janky frames                 0.92      0.98        0.95
Long Loading frames          0.91      0.96        0.93
Frozen frames                0.91      0.95        0.93
Average Across Types         0.91      0.96        0.94

• Recall is the fraction of correctly identified GUI lags out
  of the total number of actual GUI lags. It is defined as:
```

\[
Recall=\frac{\#Correctly\ Identified\ GUI\ lags}{\#Actual\ GUI\ lags}
\qquad (2)
\]

```text
• The F1-score is the harmonic mean of precision and
  recall:
```

\[
F_1=2\times\frac{Precision\times Recall}{Precision+Recall}
\qquad (3)
\]

```text
   Table I presents the results of detecting GUI performance
lags using GUIWatcher, demonstrating its high level of accu-
racy in detecting these lags. The precision for detecting the
three types of GUI lags ranges from 0.91 to 0.92, while recall
ranges from 0.95 to 0.98, and the F1-score ranges from 0.93
to 0.95. Overall, GUIWatcher achieves high average precision
of 0.91 and recall of 0.96 across all lag types.
   Even though GUIWatcher achieves high precision and re-
call, there are still some missed or incorrectly detected cases.
Hence, we conduct further analysis on such cases. We found
that certain factors contribute to these inaccuracies. Primarily,
our approach uses a threshold of 100 milliseconds based on
prior HCI studies [14, 15] to determine the shortest duration
that users can typically perceive a lag caused by janky frames.
While this threshold works well in most scenarios, it is still
possible to lead to missed detection or false positives. For
example, janky frames with a duration under 100 milliseconds
may still be perceptible when they occur in scenarios with
frequent or complex screen changes, such as during video
playback or fast-paced animations. In these cases, even slight
irregularities become noticeable to users, but GUIWatcher may
not flag them due to the short duration. Similarly, certain long
loading frames and frozen frames that exceed the thresholds
might not be detected as high-severity issues when users
have context-specific expectations of delay, such as when
waiting for large media files or complex images to load. In
these instances, users anticipate the delay, which reduces their
perception of it as a performance issue, yet GUIWatcher might
flag it as a severe lag based on the duration alone. This
analysis indicates that to further improve detection accuracy,
GUIWatcher needs to go beyond a simple time threshold
and incorporate additional factors such as the type of user
interaction, the visual prominence of the lagging element,
and the expected behavior of certain app functionalities. By
integrating these contextual cues, GUIWatcher can more ef-
fectively capture the GUI lags that are most likely to affect
user satisfaction.
```

## 结构说明

- 图片是论文页面的单栏截取，上部为 **TABLE I**，下部为指标定义、公式和正文段落。
- 表格为 **4 列**：`Lag type`、`Precision`、`Recall`、`F1-Score`；包含三类卡顿数据以及一行 `Average Across Types`。
- 表格采用横线分隔：顶部横线、表头下横线、平均值行上横线及底部横线；没有竖向网格线。
- 表格下方有两个圆点项目，分别定义 **Recall** 和 **F1-score**；关键词加粗，公式单独居中排列，编号 `(2)`、`(3)` 位于右侧。
- 公式下方为两段正文。
- 图中没有节点、箭头、多面板布局、坐标轴、刻度或图例。

</details>

**fig-4.png**（PDF 第 5 页；图片 SHA-256 `2eeb2423fa6ef3e90ca0e1b13ec066685a70f67f8f15b91e11741f27a1cfeeaf`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

以下按图中区域逐项转写。截图右侧存在裁切，裁切处仅记录实际可见文字；手机屏幕内无法辨认的小字标为 `[unclear]`。

## 一、上方：GUIWatcher 总体架构图

### 可见文字与表格

从左到右：

- `APK`
- `Record`
- `Screencast`
- `GUI Lag`
- `Detector`
- `GUI lags`

“GUI lags”下方表格：

|  | screencast | type | f_start | f_end | duration |
|---|---|---|---|---|---|
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| ... |  |  |  |  |  |

其中，表头的 `f_start`、`f_end` 使用数学斜体及下标形式，即 \(f_{start}\)、\(f_{end}\)。

录屏缩略图内部：
- `[unclear]`

图注：
> Fig. 3: The overall architecture of GUIWatcher.

### 结构说明

- 左侧为带有安卓图标的 APK 文件节点。
- 蓝色右箭头连接 APK 与手机节点。
- 手机右侧有标注 `Record` 的蓝色右箭头，指向 `Screencast` 录屏缩略图。
- 录屏缩略图中央叠加播放按钮。
- 录屏通过蓝色右箭头连接 `GUI Lag Detector` 矩形节点。
- 检测器再通过蓝色右箭头指向 `GUI lags` 表格。
- 表格右侧还有一个被截图边缘截断的右箭头。
- APK、手机和录屏区域，以及检测器和表格区域，分别位于蓝色虚线边框内；边框上部超出截图。

## 二、左下：GUI lag 检测示意图

### 全部可辨认文字与标签

上方标题：
> frames in a screencast

第一排手机截图下方，从左到右：
> \(f_1\)　\(f_2\)　\(f_3\)　\(f_4\)　\(f_5\)　\(f_6\)　\(f_7\)

纵轴标签：
> similarity

第二排截图左侧：
> static frames

第二排手机截图下方，从左到右：
> \(f_2\)　\(f_3\)　\(f_4\)　\(f_5\)　\(f_6\)

模型旁：
> fine-tuned YOLO model

底部三个框及其说明，从左到右：

**左框**
> Janky Frames

框下：
> any interval > 100ms

**中框**
> Long Loading Frames

框下两行：
> presence of placeholder  
> total duration > 1s

**右框**
> Frozen Frames

框下两行：
> absence of placeholder  
> total duration > 100ms

各手机截图内的小字：
> [unclear]

图注：
> Fig. 4: An illustration of GUI lag detection.

### 坐标轴与结构说明

- 顶部横向排列七帧手机截图，标为 \(f_1\) 至 \(f_7\)。
- 截图下方有一条蓝色水平双向箭头，无数值刻度。
- 下方左侧为蓝色竖直双向箭头，标注 `similarity`；轴上有短刻度，但没有可见数字。
- 中间黑色曲线先上升、进入较平坦的平台，再下降。
- 平台区域叠加红色虚线矩形框。
- 顶部帧序列通过蓝色向下箭头指向平台框；平台框下方另有蓝色向下箭头，指向第二排静态帧。
- 第二排为五帧截图，标为 \(f_2\) 至 \(f_6\)。
- 静态帧通过向下箭头连接一个神经网络示意图，旁边标注 `fine-tuned YOLO model`。
- 模型下方的蓝色连线分成三路，分别指向 `Janky Frames`、`Long Loading Frames`、`Frozen Frames` 三个矩形框。

## 三、右侧：手机截图示例及局部正文

### 左侧手机截图中可辨认文字

> 14:00  
> Home  
> Because you visited this community before  
> r/GooglePixel [unclear]  
> Join  
> Pixel Tablet will be available on June 20  
> [unclear]  
> 309  
> 216  
> 38  
> Popular near you  
> r/madridistas24 [unclear]  
> Join  
> June  
> [unclear]  
> Signed in as u/[unclear]  
> [unclear]

### 右侧手机截图中可辨认文字

> 14:00  
> r/youtube  
> [unclear]  
> are green onions a crime??  
> 446  
> 222  
> 48  
> Add a comment

其余细小文字、图标旁文字及被右边界截断部分：
> [unclear]

### 被裁切的图注

> Fig. 5: Examples of fr[unclear]

### 右下角正文

以下按截图中的可见行转写；每行右端均有不同程度裁切：

```text
dataset of images by collec[unclear]
(i.e., images) and manually[unclear]
we fine-tune the pre-train[unclear]
dataset. YOLO is a comp[unclear]
model pre-trained with ima[unclear]
ImageNet [30]. However, it[unclear]
context information about [unclear]
process optimizes the mode[unclear]
data, enabling it to accurate[unclear]
of placeholders in images.
model and find that it ach[unclear]
detecting the placeholders.
```

### 结构说明

- 右侧有两个并列的竖屏手机界面示例，均显示大面积空白内容区及加载指示图标。
- 左侧截图完整可见，右侧截图被画面右边缘截断。
- 两张截图下方是 `Fig. 5` 图注，但图注后半部分被裁切。
- 图注下方为论文正文段落，右侧各行均延伸到截图之外。

</details>
