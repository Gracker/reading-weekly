# 编者说明

## 版本与来源

- arXiv 页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 所收 PDF 首页带 arXiv 戳「2512.19432v3 [cs.CL] 30 Dec 2025」，与 arXiv 当前最新版一致（arXiv 只列出 v3）。作者 13 人：Quyu Kong、Xu Zhang（共同一作）、Zhenyu Yang、Nolan Gao、Chen Liu、Panrong Tong、Chenglin Cai、Hanzhang Zhou、Jianan Zhang、Liangyu Chen、Zhidan Liu、Steven Hoi、Yue Wang；单位 Tongyi Lab（阿里巴巴）、HKUST(GZ)、佛罗里达大学。PDF 页眉日期为 2026-01-01。
- 12 张图、8 张表均已截取。附录的图 6 到 12 为整页手机截图示例，自动裁切曾把同页两图（图 6/图 7）或图注合并，本轮按图注位置手动重裁。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG，自动裁切合并或漏掉的本轮手动重裁（见各篇）。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 文本与读图的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：201 个任务、20 个应用、平均 27.8 步对 AndroidWorld 14.3 步、跨应用任务 62.2% 对 9.5%、45 个用户交互任务（22.4%）、40 个 MCP 任务（19.9%）、AndroidWorld 90%+、GPT-5+UI-Ins-7B 总体 51.7%（GUI 54.0%、交互 62.2%、MCP 51.6%）、Gemini-3-Pro 46.3%、Claude-4.5-Sonnet 43.8%、Doubao 20.9%、Qwen3-VL 9.5%、平均步数 24.2/27.8/26.6、用户查询 0.36/1.11/0.76、UIQ 0.19/0.40/0.25、MCP 调用 2.63/2.23/1.91、10% 任务依赖应用回调，均能在正文或 Table 5 到 7 找到。逐格数值见下方读图转写。
- 精读写「集成了 5 个 MCP 服务器共 64 个工具，包括高德地图、GitHub、JinaAI、StockStar 和 arXiv」：正文列出的服务器为 Amap、GitHub、Jina AI、StockStar、arXiv，名称译法不同、所指一致；「64 个工具」与 Table 3 读图转写一致（Amap Maps 15、GitHub 26、Jina AI 3、Stockstar 16、arXiv 4，合计 64）。
- 精读「发表时间 2025-12-22」是 arXiv 首版提交日（citation_date）；所收 v3 的提交日为 2025-12-30。
- 「对 Android 性能优化的启示」一节是精读者的引申，不是论文内容。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 2（任务类型示意）与附录图 6 到 12（手机截图示例）、Table 2（动作空间）、Table 4（示例任务）、Table 8（应用与任务数）未做读图转写，保留原图与译文图注。

**table-5.png**（PDF 第 10 页；图片 SHA-256 `51ac111eb7108b613c84f40e37790b8c648c9c24aa05357d5b821b23ee0c9307`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 逐字转写

**Table 5: Key statistics in MobileWorld.**

| Statistic | Number |
|---|---|
| Total tasks | 201 (100%) |
| *Category Breakdown* | |
| – GUI-Only Tasks | 116 (57.7%) |
| – Agent-User Int. Tasks | 45 (22.4%) |
| – MCP-Aug. Tasks | 40 (19.9%) |
| *App Complexity* | |
| – Single App Tasks | 76 (37.8%) |
| – Two Apps Tasks | 100 (49.8%) |
| – ≥ Three Apps Tasks | 25 (12.4%) |
| *Evaluation Mode* | |
| – App Callbacks | 10 (5.0%) |
| – Textual Matching | 22 (10.9%) |
| – Storage Inspection | 74 (36.8%) |
| – DB Verification | 95 (47.3%) |
| Total MCP Servers | 5 |
| Total MCP Tools | 64 |

### 结构说明

- 图中是一张两列表格，标题位于表格上方。
- 左列为 **Statistic**，列出统计项目；右列为 **Number**，列出数量及百分比。
- 表头使用粗体；三个分组标题 **Category Breakdown**、**App Complexity**、**Evaluation Mode** 使用斜体，右侧单元格为空。
- 各分组下的具体项目以短横线“–”开头。
- 表格以横线划分表头、总任务数、三个统计分组以及末尾的两项汇总；没有竖直分隔线。
- 无节点、箭头、坐标轴、刻度或图例。

</details>

**table-6.png**（PDF 第 13 页；图片 SHA-256 `ae465659314f22d00660d6f6eda2aab8e92204c7ebcd77d163bfacf076dda073`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部文字转写

Table 6: Success rate (%) comparison of state-of-the-art mobile GUI agent models on MobileWorld under maximum 50 steps. We report overall SR and breakdown by task category: GUI-Only tasks, agent-user interaction tasks, and MCP-augmented tasks. The number of tasks is indicated in the corresponding column. **Bold** indicates the best result and underline indicates the second best.

以下保留表中粗体与下划线；类别为原图中的合并单元格，此处在该类别首行写出，其余行留空。

| Category | Model | Overall | GUI-Only (116) | User-Int. (45) | MCP (40) |
|---|---|---:|---:|---:|---:|
| *Agentic Framework* | Claude-4.5-Sonnet + UI-Ins-7B | <u>43.8</u> | 47.8 | <u>37.8</u> | <u>50.0</u> |
| | Gemini-3-Pro + UI-Ins-7B | 46.3 | **55.6** | 24.4 | 48.6 |
| | GPT-5 + UI-Ins-7B | **51.7** | <u>54.0</u> | **62.2** | **51.6** |
| *End-to-End Model* | GUI-Owl-7B | 4.5 | 7.7 | - | - |
| | GUI-Owl-32B | 5.5 | 8.5 | - | - |
| | UI-Venus-7B | 5.5 | 8.5 | - | - |
| | UI-Venus-72B | 10.4 | <u>16.4</u> | - | - |
| | Qwen3-VL-8B | 5.5 | 9.4 | 0.0 | 0.0 |
| | Qwen3-VL-32B | 9.0 | 11.9 | <u>6.7</u> | <u>2.7</u> |
| | Qwen3-VL-235B-A22B | 9.5 | 12.8 | 4.4 | **5.4** |
| | GELab-Zero-4B | <u>10.9</u> | 16.1 | <u>6.7</u> | - |
| | Doubao-1.5-UI-TARS | **20.9** | **26.3** | **32.4** | - |

## 图表结构说明

- 图片由上方的表题及说明文字、下方的一张表格组成，没有节点、箭头、坐标轴或独立图例。
- 表格共 **6 列**，从左到右为类别、模型、总体成功率，以及三种任务类别的成功率。
- 数据分为上下两个区块，中间以横线分隔：
  - **Agentic Framework**：3 行模型数据；类别文字分两行显示，采用斜体，纵向居中。
  - **End-to-End Model**：9 行模型数据；类别文字同样分两行显示，采用斜体，纵向居中。
- 表头上方、表头下方、两类别之间及表格底部有横线；Model 与 Overall 之间、Overall 与 GUI-Only (116) 之间有竖向分隔线。
- 表题说明：粗体表示最佳结果，下划线表示次佳结果。表中另有短横线“-”作为部分单元格内容。

</details>

**table-7.png**（PDF 第 14 页；图片 SHA-256 `dedefea549bda64fa136d8ec72db4ad55e653e856ccbaf320715d57584bb1dec`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 表题及说明原文

Table 7: Detailed metrics comparison on MobileWorld under maximum 50 steps. We report Success Rate  
(SR), Average Completion Steps (Steps), Average User Queries (Queries), User Interaction Quality (UIQ),  
and Average MCP Calls (MCP). **Bold** indicates the best result and <u>underline</u> indicates the second best.

## 表格逐格转写

以下以 **粗体** 和 <u>下划线</u>保留图中的数值强调格式。类别名称在原图中为跨行合并单元格；此处在该类别首行填写，其余行留空。

| Category | Model | SR (%) | Steps | Queries | UIQ | MCP |
|---|---|---:|---:|---:|---:|---:|
| *Agentic Framework* | Claude-4.5-Sonnet + UI-Ins-7B | <u>43.8</u> | <u>26.6</u> | <u>0.76</u> | <u>0.25</u> | 1.91 |
| | Gemini-3-Pro + UI-Ins-7B | 46.3 | **24.2** | 0.36 | 0.19 | **2.63** |
| | GPT-5 + UI-Ins-7B | **51.7** | 27.8 | **1.11** | **0.40** | <u>2.23</u> |
| *End-to-End Model* | GUI-Owl-7B | 4.5 | <u>20.6</u> | - | - | - |
| | GUI-Owl-32B | 5.5 | 24.0 | - | - | - |
| | UI-Venus-7B | 5.5 | 26.7 | - | - | - |
| | UI-Venus-72B | 10.4 | 34.2 | - | - | - |
| | Qwen3-VL-8B | 5.5 | 24.8 | 0.04 | 0.00 | 2.32 |
| | Qwen3-VL-32B | 9.0 | 27.1 | 0.00 | 0.00 | 3.84 |
| | Qwen3-VL-235B-A22B | 9.5 | 26.9 | 0.00 | 0.00 | 2.38 |
| | GELab-Zero-4B | 10.9 | 29.9 | 0.37 | 0.02 | - |
| | Doubao-1.5-UI-TARS | 20.9 | 20.9 | 1.22 | 0.13 | - |

## 结构说明

- 这是一张单面板表格，上方为三行表题与指标说明，下方为数据表。
- 表格共 **7 列**：Category、Model、SR (%)、Steps、Queries、UIQ、MCP；共有 **12 行模型数据**。
- Category 列包含两个斜体、跨行居中的类别：
  - “Agentic Framework”分两行显示，覆盖前 3 行模型。
  - “End-to-End Model”分两行显示，覆盖后 9 行模型。
- 表格有顶线、表头下横线、两个类别之间的分隔横线及底线。Model 与 SR (%) 之间、SR (%) 与 Steps 之间有竖向分隔线。
- 表中没有节点、箭头、坐标轴或图例。粗体和下划线的含义由表题末句说明；上表按图中实际格式保留。

</details>

**table-1.png**（PDF 第 4 页；图片 SHA-256 `814ae5439e1db7507b6a75d227adc6167d82a02e22750a226895c7a46d0fc3cf`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

### 表题与说明

```text
Table 1: Comparison of online Mobile GUI Agent Benchmarks. MobileWorld uniquely enables deter-
ministic evaluation even for applications requiring backends (e.g., messaging) by utilizing self-hosted
environments. We also introduce novel task paradigms: agent-user interaction and Model Context
Protocol (MCP) augmentation. Backend-Req. Apps: Environment includes third-party apps requiring
external backend authentication. (✓ = Supported, ✗ = Not Supported).
```

### 表格（按行列逐格转写）

表头中的换行以 `<br>` 表示。

| Benchmark | #Apps | #Tasks | Agent-User<br>Int. Tasks | MCP-Aug.<br>Tasks | Backend-Req.<br>Apps | Deterministic<br>Evaluation |
|---|---:|---:|:---:|:---:|:---:|:---:|
| AndroidArena | 16 | 221 | ✗ | ✗ | ✓ | ✗ |
| A3 | 20 | 201 | ✗ | ✗ | ✓ | ✗ |
| Pro-Bench | 34 | 200 | ✗ | ✗ | ✓ | ✗ |
| AndroidDaily | 48 | 235 | ✗ | ✗ | ✓ | ✗ |
| SPA-Bench | 66 | 340 | ✗ | ✗ | ✓ | ✗ |
| MobileAgentBench | 10 | 100 | ✗ | ✗ | ✗ | ✓ |
| AndroidLab | 9 | 138 | ✗ | ✗ | ✗ | ✓ |
| AndroidWorld | 20 | 116 | ✗ | ✗ | ✗ | ✓ |
| **MobileWorld (Ours)** | **20** | **201** | **✓** | **✓** | **✓** | **✓** |

## 结构说明

- 图中是一张比较表，无节点、箭头、坐标轴或多面板布局。
- 上方为表题和说明文字，下方为表格。
- 表格共 **7 列**，包含 **1 行表头、9 行数据**。
- 第一列为基准名称，第二、三列分别为应用数量和任务数量，后四列使用勾叉标记支持情况。
- **✓ 为绿色，✗ 为红色**；上方说明文字中的勾叉为黑色。
- 表格没有竖向网格线，仅以横线标示顶部、表头下缘、分组边界和底部。
- 数据分为三组：前五行、中间三行，以及最后的 `MobileWorld (Ours)` 一行。
- 最后一行采用浅灰色背景，名称及数字加粗，以突出本文方法。

</details>

**table-3.png**（PDF 第 8 页；图片 SHA-256 `acbd3f6bac746bf8c11ebbc5d3139ffb93aabf979516387f2a1e7f996856e28e`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 表题转写

Table 3: MCP tools integrated in MobileWorld. These tools provide advanced capabilities beyond standard GUI operations, enabling agents to complete complex cross-domain tasks.

### 表格逐格转写

以下保留单元格内的原文、换行及行末连字符。

| MCP Server | # Tools | Description |
|---|---|---|
| Amap Maps | 15 | Provides comprehensive geospatial services including geocoding, reverse<br>geocoding, IP location, weather queries, and multi-modal route planning<br>(cycling, walking, driving, public transit). Supports distance measure-<br>ment and location-based search (keyword, nearby, and detail queries). |
| GitHub | 26 | Official GitHub integration offering advanced automation and interaction<br>capabilities for developers. Enables repository querying, commit history<br>retrieval, issue tracking, and code analysis. |
| Jina AI | 3 | Document processing and search capabilities powered by Jina AI, sup-<br>porting multi-modal content analysis and retrieval tasks. |
| Stockstar | 16 | Financial intelligence service providing comprehensive data for A-share<br>and Hong Kong stocks. Includes fundamental data, derived metrics,<br>financial analysis, and business model evaluation. |
| arXiv | 4 | Academic paper search and retrieval from the arXiv repository, enabling<br>agents to access and process scholarly literature. |

### 结构说明

- 图中是一张表格，上方为两行表题。
- 表格共 **3 列、1 行表头、5 行数据**：
  - 第一列为 **MCP Server**，列出服务名称。
  - 第二列为 **# Tools**，列出工具数量。
  - 第三列为 **Description**，给出对应服务的描述，列宽最大。
- 表头为粗体；服务名称与描述左对齐，工具数量居中排列。
- 表格使用横线标示顶部、表头下方、各数据行之间及底部，没有竖向分隔线。
- 图中没有节点、箭头、坐标轴、刻度、图例或多面板布局。

</details>

**fig-3.png**（PDF 第 7 页；图片 SHA-256 `ceb96470354c4234985a397f1d9f02a171a353a88b047b73a8f19aab4db52300`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、图中可见文字转写

以下按区域及大致从上到下、从左到右的顺序转写；换行尽量保留原图形式。

### 1. 左侧主机区域

```text
Host Machine
```

虚线框内：

```text
Task
Instruction
```

```text
LLM-
Simulated User
Agent
```

虚线框下方、连接箭头旁：

```text
init
```

```text
interaction
```

中部节点：

```text
GUI Agent
```

分支判断区域：

```text
Yes
MCP Tools
No
```

两条分支上的节点：

```text
MCP Call
```

```text
GUI Action
```

下方两个节点：

```text
MCP Client
```

```text
Client
```

左下方独立圆角框内：

```text
MCP Servers
```

该节点右侧可见标识文字：

```text
arXiv
...
```

从 `MCP Client` 向下连接 `MCP Servers` 的箭头旁，文字竖排：

```text
HTTP
```

从 `Client` 通向右侧环境的连线旁，文字竖排：

```text
HTTP
```

### 2. 右侧 Docker 环境区域

顶部标题：

```text
MobileWorld Docker Environment
```

顶部横向节点：

```text
Mobile Env API Server
```

其下两个控制器：

```text
ADB Controller
```

```text
Eval Controller
```

ADB 控制器与手机画面之间的箭头旁：

```text
Get Screenshot
```

```text
Action Exec
```

手机画面左侧，文字竖排：

```text
Android Emulator
```

手机屏幕内可辨识的应用名称：

```text
MobileWorld
OpenBoard
Mail
Files
Clock
Maps
Calendar
Camera
Music
Gallery
```

手机屏幕内其他微小文字及状态栏内容：

```text
[unclear]
```

手机下方箭头旁：

```text
persist
```

数据库节点：

```text
APP Database
```

数据库通向任务评估区域的连线旁，文字竖排：

```text
Query
```

评估控制器下方箭头旁：

```text
Get Score
```

右侧评估区域标题：

```text
Task Evaluation
```

内部四个节点，自上而下：

```text
Textual Answering Verification
```

```text
Backend Database Verification
```

```text
Local Storage Inspection
```

```text
Application Callbacks
```

### 3. 图下注释

```text
Figure 3: The system architecture of MobileWorld consists of two main components. Left: the host
machine is where GUI agents receive task instructions and optionally interact with users for clarification,
then choose between GUI actions or MCP tool calls to complete tasks. Right: the docker environment
contains an isolated Android ecosystem with emulators, self-hosted app backends, and an evaluator that
verifies task completion through text matching, backend database, local storage, and app callbacks.
```

## 二、图的结构说明

- **整体布局**：左右两个主要面板。左侧为 `Host Machine`，右侧为 `MobileWorld Docker Environment`。左侧主机面板下方另有一个独立圆角框，放置 `MCP Servers` 及相关服务图标。
- **左侧主机面板**：
  - 顶部虚线框内，左边是文件形状的 `Task Instruction`，右边是机器人图标及 `LLM-Simulated User Agent` 标签。
  - `Task Instruction` 通过标注 `init` 的向下箭头连接 `GUI Agent`。
  - 用户代理与 `GUI Agent` 之间为标注 `interaction` 的双向连接。
  - `GUI Agent` 向下指向菱形判断节点 `MCP Tools`。
  - 菱形左分支标注 `Yes`，经 `MCP Call` 向下连接 `MCP Client`；右分支标注 `No`，经 `GUI Action` 向下连接 `Client`。
  - `MCP Client` 通过标注 `HTTP` 的向下箭头连接底部的 `MCP Servers`。
  - `Client` 与右侧 `Mobile Env API Server` 之间由绕行连线连接，标注 `HTTP`，两端均有箭头。
- **右侧 Docker 环境面板**：
  - 顶部标题左侧有 Docker 图标。
  - 顶部横向长条为 `Mobile Env API Server`。
  - 下一行左侧为 `ADB Controller`，右侧为 `Eval Controller`。
  - API 服务器与 ADB 控制器之间有双向箭头；评估控制器向上连接 API 服务器。
  - ADB 控制器下方为手机截图，即 Android 模拟器。手机与控制器之间有两条方向相反的箭头，分别标注 `Get Screenshot` 和 `Action Exec`。
  - 手机通过标注 `persist` 的向下箭头连接圆柱形 `APP Database`。
  - 数据库右侧有一条标注 `Query` 的折线箭头，指向 `Task Evaluation` 区域。
  - `Task Evaluation` 是浅紫色大圆角框，内部自上而下排列四个白色圆角节点，分别对应文本回答验证、后端数据库验证、本地存储检查和应用回调。
  - 任务评估区域向上通过标注 `Get Score` 的箭头连接 `Eval Controller`。
- **其他**：图中没有坐标轴、刻度或独立图例；底部为整幅图的英文图注。

</details>

**fig-1.png**（PDF 第 2 页；图片 SHA-256 `def06cfcb5f9049ec7b9f4e608e80386d21b8bfcf56309bc0e1cc6bf387a92b7`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

### 图例
- AndroidWorld
- MobileWorld

### 左侧面板

顶部文字（橙色斜体）：
- Harder Tasks
- More Steps
- More Cross Apps

各组数据与标签（从左至右）：

| 类别标签 | AndroidWorld（灰色柱） | MobileWorld（浅紫色纹理柱） |
|---|---:|---:|
| SOTA Accuracy | 90+ | 51.7 |
| Avg. Steps | 14.3 | 27.8 |
| Cross-Apps<br>Tasks (%) | 9.5 | 62.2 |

### 右侧面板

各组数据、差值标注及模型标签（从左至右）：

| 模型标签（保留图中换行） | AndroidWorld（灰色柱） | 中间差值标注 | MobileWorld（浅紫色柱） |
|---|---:|---:|---:|
| Qwen3-VL<br>-235B-A22B | 63.7 | -54.2 | 9.5 |
| GeLab-Zero 4B | 63.9 | -53.0 | 10.9 |
| UI-Tars-1.5 | 64.2 | -43.3 | 20.9 |
| UI-Venus-72B | 65.9 | -55.5 | 10.4 |
| GUI-Owl-7B | 66.3 | -61.8 | 4.5 |

### 图注

Figure 1: Compared to AndroidWorld, MobileWorld exhibits lower SOTA success rates, longer task  
horizons, more cross-application tasks, and sharp performance drops for recent models.

## 二、图的结构说明

- **整体布局**：上方中央为两个颜色方块及对应图例；下方主体由左右两个并列柱状图面板组成，底部是两行英文图注。图中未显示纵轴刻度或纵轴标题。
- **左侧面板**：
  - 包含三组双柱，依次比较 `SOTA Accuracy`、`Avg. Steps` 和 `Cross-Apps Tasks (%)`。
  - 灰色柱表示 AndroidWorld，浅紫色纹理柱表示 MobileWorld；数值均标在各柱上方。
  - 第一组两柱之间有一个灰色向下箭头，上方写有 `Harder Tasks`。
  - 第二组两柱之间有一个浅紫色向上箭头，上方写有 `More Steps`。
  - 第三组两柱之间有一个浅紫色向上箭头，上方写有 `More Cross Apps`。
  - 浅紫色柱采用不同纹理：前两组为斜线纹理，第三组为点状纹理。
- **右侧面板**：
  - 包含五组双柱，分别对应表中五个模型。
  - 每组左侧为较高的灰色 AndroidWorld 柱，右侧为较低的浅紫色 MobileWorld 柱，各柱顶部均有数值。
  - 每根灰色柱的上部嵌有一个模型图标，图标内无可明确转写的文字。
  - 每组两柱之间均有浅灰色虚线向下箭头及短横线，用于标示下降幅度；差值数字以浅紫色置于箭头附近。
- 图中没有节点连接网络或流程图式连线。

</details>

**fig-4.png**（PDF 第 10 页；图片 SHA-256 `8f8072cbc4ce13239c82eb147c2326540bdfb618540406a4164f35a9fd9dca12`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中全部可见文字

### 横向条形图（自上而下）

| 类别标签 | 条形末端数字 |
|---|---:|
| Communication & Messaging | 108 |
| Productivity & Organization | 76 |
| Social Platforms | 41 |
| MCP Services | 40 |
| Browser & Media | 26 |
| E-commerce | 16 |
| System & Settings | 10 |
| Navigation & Maps | 10 |

### 横坐标

- 轴标题：`Number of Tasks`
- 刻度（从左至右）：`0`、`25`、`50`、`75`、`100`

### 图注（保留可见换行与断词）

```text
Figure 4: Scenario Distribution. The benchmark predomi-
nantly features third-party applications (95%), with sys-
tem apps comprising the remaining 5% of tasks.
```

## 图的结构说明

- 图像上方为一个单面板横向条形图，下方为三行图注。
- 纵向排列八个类别，类别名称位于左侧；各条形从横坐标的零点向右延伸。
- 条形从上到下依次缩短，最后两条长度相同；颜色由上方的深紫色逐渐过渡到下方的浅紫色。
- 每个条形右端外侧均标有对应的任务数量。
- 横坐标位于图底部，标题为“Number of Tasks”；纵坐标未显示单独的轴标题。
- 图中没有图例、节点或箭头。

</details>

**fig-5.png**（PDF 第 15 页；图片 SHA-256 `d373c12b1fb76e47b536e457a653155cbcb7d51dac42c6ef0924987ccce81a06`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中全部可见文字

### 图例
- AndroidWorld
- (avg=14.3)
- MobileWorld
- (avg=27.8)

### 坐标轴
- 纵轴标签：`Number of Tasks`
- 横轴标签：`Completion Steps (50 max steps)`
- 横轴刻度（从左到右）：`0`、`10`、`20`、`30`、`40`、`50`
- 纵轴未显示数字刻度。

### 图内标注
```text
+13.5
steps
```

### 图注
```text
Figure 5: Comparison of completion steps between
AndroidWorld and MobileWorld.
```

## 图的结构说明

- 图中只有一个绘图面板，为两组半透明紫色填充的平滑分布曲线叠加图。
- 横轴表示完成步数，纵轴表示任务数量。
- **AndroidWorld** 对应浅紫色曲线及填充区域，主要峰值位于横轴约 7 步处。
- **MobileWorld** 对应较深紫色曲线及填充区域，左侧主要峰值位于约 13 步处，右端接近 50 步处再次升高。
- 图中有两条竖直虚线：左侧为浅紫色，右侧为深紫色，分别对应图例中给出的平均值 `14.3` 和 `27.8`。
- 两条竖直虚线之间有一条水平双向箭头，其上方分两行标注 `+13.5` 和 `steps`。
- 图例位于绘图区右上方，带边框，按上下两项列出两组名称与平均值。
- 图注位于图下方，分两行。

</details>
