# 编者说明

## 版本与来源

- arXiv 页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 所收 PDF 无 arXiv 戳；arXiv 只有 v1（2025-08-02）。作者 Wei Liu、Linqiang Guo、Yi Wen Heng、Chenglin Li、Tse-Hsun (Peter) Chen（Concordia SPEAR lab）、Ahmed E. Hassan（Queen's）。本包未与 arXiv v1 做字节比对。
- 5 张图、1 个算法、6 张表（罗马数字 TABLE I 到 VI）均已截取，表文件名按罗马数字转成阿拉伯数字（`table-1.png` = TABLE I）。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG，自动裁切合并或漏掉的本轮手动重裁（见各篇）。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 文本与读图的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：64 个应用、128 个视频、2,458 个交互、交互检测 P 0.96 / R 0.93 / F1 0.94、响应时间 92% 零帧误差、95% 在 3 帧内、MAE 33 ms、完成时间 86% 零帧误差、89% 在 6 帧内、MAE 198 ms、阈值分类 96.8/96.3 与 88.1/90.6、单帧约 30 ms、5 秒 60fps 约 9 秒、录制开销 Δ16 ms 与 Δ51 ms、11% 交互完成时间误差超 100 ms，均能在正文或表中找到。逐格数值见读图转写。
- 精读「Precision=96.8%, Recall=96.3%」对应响应时间 >100 ms 的阈值分类，不是测量精度本身；精读已写明语境。
- 「可执行映射」四条（CI 回归、SLA 阈值、scrcpy、多帧率）是精读者自己的建议，论文没有这些表述。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 1（录屏帧序列示意）、图 4（工具界面截图）未做读图转写，保留原图。

**fig-3.png**（PDF 第 5 页；图片 SHA-256 `e6b4d748136c142b2bbae7736c03302c53d39100d925c1c47e92bd9bf17eb20d`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、可见文字转写

以下按图中从左到右、从上到下的顺序转写。手机截图内过小、无法可靠辨认的文字标为 `[unclear]`。

### 左侧面板 A

- `Record`
- 手机录屏截图中：
  - `ibisPaint`
  - `[unclear]`
- `Screencast`
- 面板标题（原图分行）：
  ```text
  A. Capturing Video Screencasts
  ```

### 中间面板 B

图标下方标题（原图分行）：

```text
B. Segmenting
Screencast into User
Interactions
```

### 用户交互截图

截图内可辨认的文字：

```text
Back
Back
ibisPaint
ibisPaint
it
Illustrations (Fan Art)
[unclear]
```

截图下方：

```text
User Interaction
```

**说明：**截图顶部状态栏、网页导航文字、作品缩略图及底部广告中还包含极小文字，但无法逐字可靠辨认，均为 `[unclear]`。

### 右侧面板 C

图标下方标题（原图分行）：

```text
C. Locating
Keyframes for GUI
Responsiveness
```

### 最右侧输出列表

原图以一对方括号括起，内容为：

```text
[
Response frame,
Finish frame,
Response time,
Finish time,
Operation type
]
```

### 图注

```text
Fig. 3: The overall architecture of MobileGUIPerf.
```

## 二、图的结构说明

- 全图是一个**从左向右的流程图**，没有坐标轴、刻度或数据表格。
- **A 面板**位于左侧，用矩形边框圈起：
  - 左边是手机及手指触摸图标；
  - 中间是一支向右的空心箭头，上方标注 `Record`；
  - 右边是手机录屏截图，叠加圆形播放图标，下方标注 `Screencast`。
- A 面板通过向右箭头连接到 **B 面板**：
  - B 使用带播放符号的视频窗口与剪刀图标，表示将录屏切分为用户交互片段。
- B 面板再通过向右箭头连接到一张**用户交互截图**，下方标注 `User Interaction`。
- 用户交互截图通过向右箭头连接到 **C 面板**：
  - C 使用叠放图片与放大镜图标，表示定位用于 GUI 响应性分析的关键帧。
- C 面板通过最后一支向右箭头连接到右侧的**方括号输出列表**，列出响应帧、完成帧、响应时间、完成时间与操作类型。
- 图注位于整幅流程图的下方中央。

</details>

**fig-5.png**（PDF 第 6 页；图片 SHA-256 `68b422b1cbf2b832fca151797f27deb797b6da657a8a5747d20e6abf5f4a7930`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 逐字转写

### 图内文字与数字

**纵向类别标签（自上而下）：**
- `Response Time`
- `Finish Time`

**箱体上的数值标签（自上而下）：**
- `105 ms`
- `482 ms`

**横坐标刻度（从左到右）：**
- `0`
- `250`
- `500`
- `750`
- `1000`
- `1250`
- `1500`
- `1750`
- `2000`

### 图注（保留原文及换行）

```text
Fig. 5: Distribution of GUI responsiveness times (ms). The
median response time is 105 ms, and the median finish time
is 482 ms.
```

## 图的结构说明

- 图由**上方的单个绘图面板**和**下方的图注**组成。
- 绘图面板展示两组水平方向的箱线图：
  - 上方为 `Response Time`，箱体呈蓝色，标注 `105 ms`。
  - 下方为 `Finish Time`，箱体呈橙色，标注 `482 ms`。
- 两组箱线图均有箱体、中位数竖线及水平方向的须线，须线端部有短竖线。
- 横坐标从 `0` 到 `2000`，刻度间隔为 `250`，背景有对应的浅灰色竖向网格线。图内没有单独的横坐标轴标题；图注以 `(ms)` 标明时间单位。
- 无节点、箭头或单独的图例。

</details>

**table-1.png**（PDF 第 2 页；图片 SHA-256 `385358d7fab73380d4d0df59a385ba04eaa9a66674c7dd9cd5b0f133bda97708`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 全部可见文字转写

**标题：**  
TABLE I: GUI responsiveness metrics.

**表格（逐行逐列）：**

| GUI responsiveness | Definition |
|---|---|
| Response time | Duration from user input to the **first** visible GUI frame update. |
| Finish time | Duration from user input to the **final** GUI frame update. |

**单元格中的原始换行：**

- 第 1 行，第 2 列：
  ```text
  Duration from user input to the first visible GUI
  frame update.
  ```
- 第 2 行，第 2 列：
  ```text
  Duration from user input to the final GUI frame
  update.
  ```

### 图的结构说明

- 这是一张两列表格，上方居中放置标题“TABLE I: GUI responsiveness metrics.”。
- 表格包含一行表头和两行数据：
  - 左列为 GUI 响应性指标名称。
  - 右列为对应定义。
- 表格共有四条横线：顶线、表头下方横线、两条数据行之间的横线以及底线；无竖向分隔线。
- 定义中的 **first** 和 **final** 使用粗体。
- 图中没有节点、箭头、坐标轴、刻度或图例。

</details>

**table-2.png**（PDF 第 7 页；图片 SHA-256 `2cc4cd1cd94f34c9b40be2d695aa57c456ef80f7a2821a7ff478d3f375da7706`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 全部可见文字转写

**表题：**
```text
TABLE II: Accuracy of MobileGUIPerf in identifying user
interactions.
```

**表格（按行列转写）：**

| Precision | Recall | F1-Score |
|---|---|---|
| 0.96 | 0.93 | 0.94 |

### 图表结构说明

- 这是一张三列、含一行表头和一行数据的表格。
- 三列表头从左到右依次为 `Precision`、`Recall`、`F1-Score`，对应数值分别为 `0.96`、`0.93`、`0.94`。
- 表题位于表格上方，分为两行。
- 表格使用三条横线：顶部横线、表头与数据之间的分隔线、底部横线；没有竖向分隔线。
- 图中没有节点、箭头、坐标轴、刻度或图例。

</details>

**table-3.png**（PDF 第 7 页；图片 SHA-256 `6ca6bd6ac3276511f2c34fc2411b466e9516352af868d71a6447acad262fc84d`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

**表题：**

TABLE III: Mean absolute differences between the measured  
and actual *response time* of successfully identified interactions.

### (a) Frame-level differences

| MAE (#frames) | =0 | ≤1 | ≤2 | ≤3 | >3 |
|---|---|---|---|---|---|
| 1.2 | 92% | 93% | 94% | 95% | 5% |

### (b) Millisecond-level differences

| MAE (ms) | =0 ms | ≤17 ms | ≤33 ms | ≤50 ms | >50 ms |
|---|---|---|---|---|---|
| 33 | 92% | 93% | 93% | 94% | 6% |

## 图表结构说明

- 这是一个表格，顶部为两行英文表题，其中“response time”为斜体。
- 表格由上下排列的两个子表组成：
  - 上方 **(a) Frame-level differences**：帧级差异。
  - 下方 **(b) Millisecond-level differences**：毫秒级差异。
- 每个子表均有 **6 列、1 行列标题和 1 行数据**；第一列列出 MAE，其余五列列出不同差异条件及其百分比。
- 各子表的顶部、列标题与数据之间、底部有横线，列间有短竖线分隔。
- 图中没有节点、箭头、坐标轴或图例。

</details>

**table-4.png**（PDF 第 8 页；图片 SHA-256 `2a4954d235df51a3807a37c702d6c1915ce9a3f36e69ac9221aa9f4ee571c2eb`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

**表题：**

TABLE IV: Mean absolute differences between the measured  
and actual *finish time* of successfully identified interactions.

### (a) Frame-level differences

| MAE (#frames) | =0 | ≤1 | ≤3 | ≤6 | >6 |
|---|---|---|---|---|---|
| 5.2 | 86% | 87% | 87% | 89% | 11% |

### (b) Millisecond-level differences

| MAE (ms) | =0 ms | ≤17 ms | ≤50 ms | ≤100 ms | >100 ms |
|---|---|---|---|---|---|
| 198 | 86% | 86% | 87% | 88% | 12% |

## 结构说明

- 图片为一张表格，顶部是两行英文表题，编号为 **TABLE IV**；其中 *finish time* 使用斜体。
- 表格上下分为两个面板：
  - 上方面板 **(a) Frame-level differences**，表示帧级差异。
  - 下方面板 **(b) Millisecond-level differences**，表示毫秒级差异。
- 每个面板均为 **6 列、2 行**（一行表头、一行数据），面板标题居中且加粗。
- 每个面板都有顶部横线、表头与数据之间的横线及底部横线；列间以短竖线分隔。
- 图中没有节点、箭头、坐标轴或图例。

</details>

**table-5.png**（PDF 第 9 页；图片 SHA-256 `aeb3d84520800622ff757dc1182edef1cbdd7e6916b9f0e47fed781ab2474aae`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

**TABLE V: Response time and finish time measurement accuracy across 32 app categories. App categories are sorted by the proportion of interactions with response time errors ≤3 frames (left) and finish time errors ≤6 frames (right).**

### 左半部分

**Response Time Accuracy (Sorted by ≤3 frames)**

| App Category | =0 | ≤3 | App Category | =0 | ≤3 |
|---|---:|---:|---|---:|---:|
| Books & Reference | 100.0 | 100.0 | Tools | 94.3 | 94.3 |
| Education | 100.0 | 100.0 | Social | 90.4 | 94.2 |
| Travel & Local | 95.9 | 100.0 | Lifestyle | 93.9 | 93.9 |
| Shopping | 97.9 | 99.0 | Entertainment | 92.4 | 93.7 |
| Events | 95.1 | 98.8 | News & Magazines | 91.4 | 93.1 |
| Productivity | 97.5 | 98.8 | Photography | 90.5 | 92.9 |
| Beauty | 98.2 | 98.2 | Art & Design | 87.3 | 92.1 |
| Communication | 96.0 | 97.3 | Sports | 86.7 | 91.7 |
| Libraries & Demo | 97.3 | 97.3 | Personalization | 91.1 | 91.1 |
| Business | 95.7 | 96.8 | Medical | 81.5 | 90.2 |
| Music & Audio | 94.7 | 96.5 | House & Home | 86.7 | 90.0 |
| Finance | 95.3 | 96.3 | Comics | 88.6 | 89.9 |
| Parenting | 96.2 | 96.2 | Weather | 84.8 | 89.1 |
| Dating | 94.7 | 96.0 | Food & Drink | 79.5 | 88.5 |
| Auto & Vehicles | 93.4 | 95.1 | Health & Fitness | 85.1 | 87.8 |
| Maps & Navigation | 90.8 | 94.7 | Video Players & Editors | 87.5 | 87.5 |

**Avg Response Time Accuracy: 92.2% (=0-frame), 94.4% (≤3 frames)**

### 右半部分

**Finish Time Accuracy (Sorted by ≤6 frames)**

| App Category | =0 | ≤6 | App Category | =0 | ≤6 |
|---|---:|---:|---|---:|---:|
| Productivity | 92.5 | 96.2 | Food & Drink | 84.6 | 88.5 |
| Tools | 94.3 | 96.2 | Photography | 84.5 | 88.1 |
| Lifestyle | 95.1 | 95.1 | News & Magazines | 79.3 | 87.9 |
| Education | 92.6 | 94.7 | Travel & Local | 85.7 | 87.8 |
| Events | 91.5 | 93.9 | Comics | 84.8 | 87.3 |
| Shopping | 89.6 | 93.8 | Weather | 84.8 | 87.0 |
| Finance | 93.5 | 93.5 | Auto & Vehicles | 86.9 | 86.9 |
| Maps & Navigation | 93.4 | 93.4 | Personalization | 82.2 | 86.7 |
| Parenting | 92.5 | 92.5 | Sports | 81.7 | 86.7 |
| Communication | 90.7 | 92.0 | Libraries & Demo | 79.1 | 82.7 |
| Books & Reference | 88.7 | 91.9 | Social | 82.7 | 82.7 |
| Entertainment | 89.9 | 91.1 | Video Players & Editors | 75.0 | 81.2 |
| Dating | 85.3 | 90.7 | Health & Fitness | 77.0 | 81.1 |
| Medical | 85.9 | 90.2 | Beauty | 64.3 | 75.0 |
| Music & Audio | 84.2 | 89.5 | House & Home | 70.0 | 75.0 |
| Business | 88.2 | 89.2 | Art & Design | 69.8 | 74.6 |

**Avg Finish Time Accuracy: 85.0% (=0-frame), 88.2% (≤6 frames)**

## 表格结构说明

- 图中是一张横向排布的表格，顶部为编号 **TABLE V** 及两行表题说明。
- 表格分为左右两个主面板，中间用双竖线分隔：
  - 左侧为 **Response Time Accuracy**，按误差 **≤3 frames** 的准确率排序。
  - 右侧为 **Finish Time Accuracy**，按误差 **≤6 frames** 的准确率排序。
- 每个主面板内均有两组并排的三列表格，每组列名依次为 **App Category、=0、≤3（或 ≤6）**。两组之间以单竖线分隔。
- 每组有16行类别数据，因此每个主面板共列出32个应用类别。排序顺序为先读左组自上而下，再读右组自上而下。
- 表格顶部、列标题下方、数据区底部及整表底部有横线；数据行之间没有逐行横线。
- 最底部是一行汇总，左右分别列出平均响应时间准确率和平均完成时间准确率，中间仍以双竖线分隔。
- 图中没有节点、箭头、坐标轴、刻度或图例。

</details>

**table-6.png**（PDF 第 9 页；图片 SHA-256 `ecf5ae55d2122de32cc631d4e5e8107f8eb398e65e918c570f55dbfc3650cb70`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 逐字转写

**表题：**
```text
TABLE VI: Detection results of MobileGUIPerf for unrespon-
sive interactions under fixed thresholds.
```

**表格（按行列转写）：**

| Metric | Threshold<br>(ms) | Interaction<br>Count | Precision<br>(%) | Recall<br>(%) | F1-score<br>(%) |
|---|---|---|---|---|---|
| Response Time | > 100 | 1299 | 96.8 | 96.3 | 96.5 |
| Finish Time | > 1000 | 508 | 88.1 | 90.6 | 89.3 |

## 结构说明

- 图中是一张表格，编号为 **TABLE VI**，表题位于表格上方，分为两行；单词 “unresponsive” 在行末以连字符断开。
- 表格共有 **6 列**，包括一行表头及两行数据。
- 表头依次为：指标、阈值、交互次数、精确率、召回率和 F1 分数；其中后五列表头分两行显示，阈值单位为毫秒，后三项单位为百分比。
- 表格顶部、表头下方和底部有横线；各列之间有竖向分隔线，无左右外边框，两行数据之间没有横线。
- 图中没有节点、箭头、坐标轴或图例。

</details>

**algo-1.png**（PDF 第 4 页；图片 SHA-256 `ef0b0d8e4a90a23a5ae33299895caa5d328f080ca2e863330dfc7acbc737115b`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

### 左栏

```text
leaving a gap in capturing user-perceived responsiveness—
precisely the focus of our work.

IV. APPROACH

We propose MobileGUIPerf, an automated framework de-
veloped in collaboration with Company A, to measure GUI
responsiveness from the end-user perspective by analyzing
mobile screencasts. MobileGUIPerf supports large-scale app
testing pipelines by computing the response and finish time for
each user interaction without requiring source code or instru-
mentation. As illustrated in Figure 3, MobileGUIPerf consists
of three main components: (1) capturing video screencasts, (2)
segmentation of screencast into user interactions, and (3) locat-
ing keyframes for GUI responsiveness. Algorithm 1 shows the
specific steps and design details of MobileGUIPerf. The frame-
work leverages computer vision techniques to identify user
interactions and locate keyframes that indicate the response
and finish of user interactions. Importantly, MobileGUIPerf
operates without access to source code or instrumentation,
making it suitable for black-box testing and scalable perfor-
mance analysis.

A. Capturing Video Screencasts

Since video recording can introduce performance overhead,
we minimize this impact by using the open-source tool scr-
cpy [36], which captures the device’s screen via efficient video
streaming. Compared to the system’s built-in recorder, scrcpy
introduces significantly lower CPU usage and latency, enabling
a more realistic reflection of the app’s actual performance.
Scrcpy works by streaming the device’s screen content over
USB to a host machine, where the video is encoded and
recorded. This process offloads the processing from the mo-
bile device to external machines, thereby reducing runtime
overhead. We record screencasts at the device’s full frame
rate (typically 60 FPS) to ensure that all visual changes are
preserved with high temporal precision. A higher frame rate
reduces the interval between consecutive frames (around 16.6
ms), capturing fine-grained visual transitions and enabling
more accurate measurement of responsiveness. Once recorded,
the screencasts are saved as video files for subsequent offline
analysis.
```

### 右栏上部：算法框

以下用下标形式呈现原图数学符号；缩进对应算法的层级。无行号的续行保留为续行。

```text
Algorithm 1: MobileGUIPerf: Measuring GUI Re-
sponsiveness from Screencasts.

Input: Screencast video V recorded at f FPS
Output: List of user interactions ℐ with response and
        finish times

 1  Step 1: Frame Extraction
 2  Extract all frames ℱ = {f₁, f₂, ..., fₙ} from V with
    timestamps.
 3  Step 2: Tap Indicator Detection
 4  Use Faster R-CNN to detect tap indicators in each
    frame.
 5  Group frames into segments S = {s₁, s₂, ..., sₘ}
    based on tap indicator intervals.
 6  Step 3: User Interaction Classification
 7  foreach segment sᵢ ∈ S do
 8      Track centroid of tap indicator across frames in sᵢ;
 9      if indicator is static then
10          typeᵢ ← Tap;
11      else
12          typeᵢ ← Swipe;
13  Step 4: Keyframe Detection (Per Interaction)
14  foreach segment sᵢ ∈ S do
15      Compute frame-to-frame visual similarity scores;
16      Apply Isolation Forest to detect outlier frames;
17      Identify response frame f_resp and finish frame
        f_fin based on visual change points;
18      Compute:
          • Response time: RTᵢ = t(f_resp) − t(f_start)
          • Finish time: FTᵢ = t(f_fin) − t(f_start)
        Store interaction ℐᵢ = ⟨f_start, RTᵢ, FTᵢ, typeᵢ⟩
19  return ℐ = {ℐ₁, ℐ₂, ..., ℐₘ}
```

### 右栏下部

```text
B. Segmenting Screencast into User Interactions

To analyze GUI responsiveness at the level of individual ac-
tions, MobileGUIPerf segments each screencast into separate
user interactions, i.e., sequences of frames that correspond
to a single user action. This stage consists of two steps:
identifying user interaction boundaries and inferring the type
```

## 图的结构说明

- **整体布局**：这是论文页面的双栏截图，并非坐标图或数据表。左栏是正文，右栏上部为算法框，右栏下部继续正文。
- **左栏结构**：
  - 顶部为上一段正文的两行结尾。
  - 随后是居中的章节标题“IV. APPROACH”。
  - 其下是一段方法概述。
  - 再下方是斜体小节标题“A. Capturing Video Screencasts”及对应正文。
- **算法框结构**：
  - 顶部、标题下方和底部各有一条横线。
  - 标题为“Algorithm 1: MobileGUIPerf: Measuring GUI Responsiveness from Screencasts.”，分两行显示。
  - 标题下先列出 **Input** 和 **Output**，再列出编号 **1–19** 的算法步骤。
  - 算法分四部分：帧提取、点击指示器检测、用户交互分类，以及每次交互的关键帧检测。
  - `foreach` 与 `if/else` 块通过缩进和左侧竖向连接线表示嵌套层级。
  - 第18行后的计算内容含两个圆点项目，分别给出响应时间和完成时间公式。
  - `←` 是赋值箭头，出现在 `typeᵢ ← Tap` 与 `typeᵢ ← Swipe` 中；不存在连接节点的流程箭头。
- **右栏下部结构**：算法框下方为斜体小节标题“B. Segmenting Screencast into User Interactions”及正文；正文在截图底部截断，最后可见单词为“type”。
- **其他**：图中没有坐标轴、刻度、图例或流程图节点。

</details>

**fig-2.png**（PDF 第 4 页；图片 SHA-256 `6d8c02bc5a1c85d89a66a92ce100355e321d069a3dad2ce57528a12b8814c76c`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

以下按图中区域转写。由于图内手机截图尺寸很小，部分状态栏、广告及缩略图文字无法逐字辨认，均以 `[unclear]` 标注，不作推测补全。

## 一、图下方的帧标签与分段标注

从左到右：

- \(f_1\)
- \(f_2\)
- \(f_3\)
- \(f_4\)
- \(f_5\)
- \(f_{\ldots}\)
- \(f_n\)
- \(f_{n+1}\)

中间省略符号：

```text
...
```

下方括线标签：

```text
user interaction
```

## 二、手机截图内可见文字

### 1. \(f_1\)、\(f_2\)、\(f_3\)、\(f_4\)：应用首页

四幅画面大体重复，能辨认的文字包括：

```text
ibisPaint
My Gallery
Collection
Online Gallery
Daily Ranking
```

每日排行缩略图上方可见的数字，按每幅截图内从左到右排列为：

```text
2    3    4    5
```

缩略图下方的小字：

```text
[unclear]
```

底部广告可辨认的片段：

```text
Get your FREE
[unclear]
PURD[unclear]
GLOBAL
```

其余广告小字：

```text
[unclear]
```

状态栏内有多处微小数字、字母及图标，其中可见时间样式的数字，但无法可靠逐字确认：

```text
[unclear]
```

说明：\(f_4\) 右侧已出现浏览器区域，左侧首页内容也有裁切。

### 2. \(f_4\) 右侧至 \(f_5\)：浏览器加载画面

顶部浏览器栏可辨认：

```text
Back
ibisPaint - Draw and Paint App
https
```

其余地址文字：

```text
[unclear]
```

底部广告：

```text
You want to remove the Ads?
The canvas will be wider.
```

其中按钮文字：

```text
[unclear]
```

状态栏文字：

```text
[unclear]
```

### 3. \(f_n\)、\(f_{n+1}\)：网页内容

两幅截图显示相同网页的相近画面。

顶部浏览器栏：

```text
Back
ibisPaint - Draw and Paint App
https
```

地址其余部分：

```text
[unclear]
```

网页顶部标志文字：

```text
ibisPaint
[unclear]
```

网页分区标题：

```text
Illustrations (Original)
View the Illustrations (Original) rankings
Illustrations (Fan Art)
```

导航栏的小字：

```text
[unclear]
```

底部广告：

```text
Need a New Printer?
Genuine Workplace?
[unclear]
```

注：该广告第二行字形较小，无法确认是否完整、准确，应按 `[unclear]` 处理。

状态栏及其他微小文字：

```text
[unclear]
```

## 三、图注完整转写

> Fig. 2: Illustration of user interaction segmentation. The tap indicator (shown at \(f_1\), \(f_2\), \(f_3\), and \(f_{n+1}\)) is marked as green rectangle. The first user interaction starts at frame \(f_1\) and ends at frame \(f_n\). The next interaction starts at frame \(f_{n+1}\).

## 四、图的结构说明

- 这是一幅**按时间从左到右排列的手机屏幕帧序列图**，不是表格，没有坐标轴或坐标轴刻度。
- 左侧连续排列 \(f_1\) 至 \(f_5\) 五个帧画面；中间以粗黑省略号表示省略的若干帧；右侧排列 \(f_n\) 和 \(f_{n+1}\)。
- 前几帧显示 ibisPaint 首页，随后进入浏览器加载画面，最后显示包含插画缩略图的网页。
- 图注指出：\(f_1\)、\(f_2\)、\(f_3\) 和 \(f_{n+1}\) 中的点击指示器以**绿色矩形**标出。
- 从 \(f_1\) 下方到 \(f_n\) 下方有一条横向括线，中部下方写有 `user interaction`，表示一次用户交互覆盖的帧范围。
- \(f_{n+1}\) 位于该括线范围之外，表示下一次用户交互开始。
- 图中没有连接节点的方向箭头。

</details>
