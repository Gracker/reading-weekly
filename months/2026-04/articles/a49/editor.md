# 编者说明

## 版本与来源

- arXiv 页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 所收 PDF 为 arXiv:2503.20786v1（PDF 页脚日期 March 27, 2025；arXiv v1 提交于 2025-03-26 UTC），34 页技术报告，与 arXiv 最新版一致。作者 Sondos Mahmoud Bsharat、Mukul Ranjan、Aidar Myrzakhan、Jiacheng Liu、Bowei Guo、Shengkun Tang、Zhuang Liu、Yuanzhi Li、Zhiqiang Shen。
- 18 张图、10 张表均已截取。Table 10 跨 p26 到 p29 四页，续页单独截为 `table-10-cont1/2/3.png`，在译文中紧随表 10 之后。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：16,186 题 / 80 领域 / Pro 子集 9,497 题、MMLU 57 领域 15,573 题、MMLU-Pro 14 领域 12,102 题、5.8% 多选题答案经三模型交叉验证、Nemotron-Mini-4B 35.1% vs MMLU 56.8%、Qwen2.5-3B 68.1% vs 65.4%、Phi-3.5-mini 68.7% vs 63.7%、Llama-3.2-3B 50.2%、mobile-friendliness 5.88 / 3.13 / 3.00、<10B 模型选项顺序方差 >10%，均能在正文找到。
- 精读写「Table 2 列出了约 10 个模型」：Table 2 实际列出 11 个 Mobile-Friendly 模型与 11 个 General-Purpose 模型共 22 个；正文图 13、18 的图注写七个语言模型（指另一组对比）。精读「约 10 个」不准确。
- 精读「Qwen2.5-3B-Instruct 以 68.1% 显著领先」是 Mobile-Friendly 组内的最高分；Table 2 的 General-Purpose 组有 Gemma-2-9b-it 75.0、Qwen2.5-7B 74.9 更高，论文摘要原话也是「the highest-performing model」指移动友好组。
- 精读局限 2 指出论文没有给出延迟/能耗/内存的具体数值表，与正文一致（论文只把这些列为评测维度）。
- 「对 Android 性能优化的启示」一节是精读者的引申。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 2、4 到 10、12 到 18 与 Table 3 到 10 未逐格转写；图 5 到 7、Table 5 到 7 为样题卡片，Table 8 为层级结构表。

**fig-3.png**（PDF 第 6 页；图片 SHA-256 `dc7b2b174b0d4fd10e520481cda61725e97a663f01917201c9d0e7e65bd5d4dd`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、图中全部可见文字转写

以下按版面区域整理；原图中的换行尽量保留。图中没有坐标轴、坐标轴刻度或独立图例。

### 左上：Step 1

```text
Step 1

Fields
Selections
```

### 左侧面板：Step 2

```text
Step 2

Question Generation
and Refinement

Questions
Generation

Prompt
Refining

Manual
Verification
(10 % Random
Samples)

Questions
relevant to
the selected
fields

No

Yes
```

### 中间面板：Step 3

```text
Step 3

Generation of Ground Truth and Options

Manual
Verification
(10 % Random
Samples)

Choices are
longer than or
equal to the
ground truth

Incorrect Options
Generation

Ground Truth
Generation

No

Yes

Total MCQ
Questions
```

中间面板下方、进入 Step 4 之前：

```text
Total
Questions
```

### 右上虚线框

```text
Filtered
Questions

Questions with
Single-correct
Ground Truth

Update the
ground truth
by voting

Questions with
Multi-correct
Ground Truth

Update the
ground truth
by voting

Remove questions
where all three
models have
different answers

VOTE

Evaluate three
large-scale
models

GPT-4o

Claude-3.5

Gemini-2.0
```

### 右下面板：Step 4

```text
Question
Duplication
Processing

Identifying
Single and
Multi-Correct
MCQs

Manual
Verification
(10 % Random
Samples)

Question Filtering and Refinement of Single
and Multi-Choice Ground Truth

Step 4
```

最右侧数据库图标下方：

```text
Mobile-
MMLU
```

### 底部图注

```text
Figure 3. Data construction pipeline for Mobile-MMLU, where the left subfigure (Step 2)
illustrates handling ground truth and multiple-choice questions (MCQs), and the right subfigure
(Step 4) demonstrates handling multi-correct situations. The whole process includes field
selection, question structuring, and iterative verification for mobile-relevant questions.
```

## 二、图的结构说明

整图是一张数据构建流程图，由左上方的 Step 1、左侧 Step 2、中部 Step 3、右下方 Step 4，以及右上方的虚线细化处理框组成。主要处理节点用矩形表示，判断节点用菱形表示，数据集合用文档或数据库图标表示；黑色、灰色箭头连接各阶段，红色文字用于阶段标题和部分判断分支。

### 1. Step 1：领域选择
- 位于左上方，包含文档与放大镜图标，下面标注“Fields Selections”。
- 向下的箭头进入 Step 2 中的“Questions Generation”。

### 2. Step 2：问题生成与改进
- 位于左侧浅灰色不规则边框面板内。
- 主流程从“Questions Generation”向下连接“Manual Verification (10 % Random Samples)”，再向下进入菱形判断节点“Questions relevant to the selected fields”。
- 菱形左侧的“No”分支向左绕行，经过“Prompt Refining”，再回到“Questions Generation”。
- 菱形右侧的“Yes”分支通向面板外的“Total Questions”图标。
- “Prompt Refining”旁有红色循环箭头图形。

### 3. Step 3：标准答案与选项生成
- 位于中间浅灰色不规则边框面板内。
- “Total Questions”通过向上的连线进入“Ground Truth Generation”，随后向上连接“Incorrect Options Generation”，再向上连接“Manual Verification (10 % Random Samples)”。
- 人工验证节点经上方折线箭头进入菱形判断节点“Choices are longer than or equal to the ground truth”。
- 判断节点的“No”分支返回“Incorrect Options Generation”。
- “Yes”分支向右、再向下连接“Total MCQ Questions”数据库图标。
- 人工验证与判断节点之间有红色循环箭头图形。

### 4. Step 4：过滤、去重与验证
- 位于右下方的横向浅灰色面板内。
- 从“Total MCQ Questions”向下进入“Question Duplication Processing”。
- 随后从左到右依次连接：
  1. “Identifying Single and Multi-Correct MCQs”；
  2. “Manual Verification (10 % Random Samples)”。
- 最右侧连到面板外的蓝色数据库图标“Mobile-MMLU”。
- 面板底部以红字给出该阶段标题，左下方有“Step 4”标签。

### 5. 右上虚线框：模型评估与投票更新
- 下部左侧是“Evaluate three large-scale models”，右侧是带圆角虚线边框的模型列表，包括 GPT-4o、Claude-3.5、Gemini-2.0，并配有图标。
- 灰色虚线箭头从下方 Step 4 区域向上进入模型评估流程，再向上连接“Remove questions where all three models have different answers”。
- 删除不一致问题后，继续向上到“Filtered Questions”数据库图标。
- 从该图标分出两条黑色箭头，分别指向：
  - “Questions with Single-correct Ground Truth”；
  - “Questions with Multi-correct Ground Truth”。
- 这两个节点各自向右连接一个“Update the ground truth by voting”粉红色节点。
- 删除问题节点旁有投票箱图标，其上可见“VOTE”；两个投票更新节点旁各有一个圆形靶心样式图标。

</details>

**table-2.png**（PDF 第 15 页；图片 SHA-256 `71e8de78965106fb463a559666d6ab7e26e05add210041088c8909bda886968f`；路由 openai-codex / gpt-6.1-sol；自动裁切只截到表题，已按表格区域手动重裁）

<details><summary>AI 读图转写（非作者正文）</summary>

| Model | MMLU (0-shot) | MMLU-Pro (0-shot) | Mobile-MMLU (0-shot) | Mobile-MMLU-Pro (0-shot) |
|---|---|---|---|---|
| **Mobile-Friendly Models** | | | | |
| Nemotron-Mini-4B-Instruct | 56.8 | 18.1 | 35.1 | 30.8 |
| Llama-3.2-1B-Instruct | 45.9 | 7.5 | 34.5 | 31.1 |
| Gemma-2-2b-it | 56.8 | 17.2 | 38.9 | 31.2 |
| Falcon3-3B-Instruct | 55.8 | 22.3 | 42.6 | 37.2 |
| Granite-3.1-3b-a800m-instruct | 50.5 | 12.8 | 43.6 | 39.4 |
| Llama-3.2-3B-Instruct | 60.3 | 24.4 | 50.2 | 42.0 |
| Granite-3.1-2b-instruct | 54.3 | 20.2 | 48.1 | 42.2 |
| Qwen2.5-1.5B-Instruct | 60.1 | 19.9 | 49.7 | 43.0 |
| Exaone-3.5-2.4B-Instruct | 58.1 | 25.3 | 53.7 | 47.7 |
| Phi-3.5-mini-instruct | 68.7 | 32.9 | 63.7 | 54.8 |
| Qwen2.5-3B-Instruct | 65.4 | 25.0 | 68.1 | 60.6 |
| **General-Purpose Models** | | | | |
| Olmo-2-1124-7B-Instruct | 59.3 | 18.6 | 49.6 | 42.9 |
| Falcon3-7B-Instruct | 68.0 | 34.3 | 52.4 | 46.8 |
| Falcon3-10B-Instruct | 71.6 | 38.1 | 54.3 | 49.1 |
| Yi-1.5-6B-Chat | 61.8 | 24.4 | 60.5 | 54.7 |
| Llama-3.1-8B-Instruct | 67.9 | 30.7 | 66.9 | 57.1 |
| Granite-3.1-8b-instruct | 64.5 | 28.2 | 60.8 | 57.7 |
| Internlm2_5-7b-chat | 67.7 | 30.4 | 64.3 | 58.6 |
| Ministral-8B-Instruct-2410 | 64.0 | 25.4 | 71.5 | 63.6 |
| Yi-1.5-9B-Chat | 68.3 | 33.1 | 72.7 | 67.7 |
| Qwen2.5-7B-Instruct | 71.7 | 36.5 | 74.9 | 68.4 |
| Gemma-2-9b-it | 71.8 | 31.9 | 75.0 | 69.1 |

</details>

**fig-1.png**（PDF 第 2 页；图片 SHA-256 `faaf2d4902d1ac31c586197779b34d8b671d3664414e915caf4d92ecb77548dc`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、逐字转写

### 左侧面板

**标题：**
```text
Total Topics Across Benchmarks
```

**纵轴标签：**
```text
Value
```

**纵轴刻度（从下到上）：**
```text
0
20
40
60
80
```

**柱顶数字（从左到右）：**
```text
80
80
57
14
```

**图例（从上到下）：**
```text
Mobile-MMLU-Pro
Mobile-MMLU
MMLU
MMLU-Pro
```

**面板下方标签：**
```text
(a) Number of topics across benchmark
```

### 右侧面板

**标题：**
```text
Total Questions Across Benchmarks
```

**纵轴标签：**
```text
Value
```

**纵轴刻度（从下到上）：**
```text
0
2500
5000
7500
10000
12500
15000
17500
```

**柱顶数字（从左到右）：**
```text
16186
15573
12102
9497
```

**图例（从上到下）：**
```text
Mobile-MMLU
MMLU
MMLU-Pro
Mobile-MMLU-Pro
```

**面板下方标签：**
```text
(b) Number of questions across benchmark
```

### 底部图注

以下保留图中可见的换行及行末连字符：

```text
Figure 1. Statistical comparison across benchmarks. Our Mobile-MMLU and Mobile-MMLU-
Pro both maintain comprehensive coverage with 80 topics each, significantly more than MMLU
(57 topics) and MMLU-Pro (14 topics). In terms of question volume, Mobile-MMLU leads
with 16,186 questions, followed by MMLU (15,573), MMLU-Pro (12,102), and Mobile-
MMLU-Pro (9,497). Our full version contains the largest number of questions, designed for
the mobile-centric evaluation of mobile-level LLMs. Oue Pro version has fewer but more
challenging questions, making it ideal for quick testing of strong models.
```

## 二、图的结构说明

- 全图由**左右并排的两个柱状图面板**及下方的图注组成，无节点或箭头。
- **左侧面板 (a)** 比较各基准的主题数量：
  - 从左到右为红色、蓝色、紫色、绿色四根柱，分别对应 Mobile-MMLU-Pro、Mobile-MMLU、MMLU、MMLU-Pro。
  - 柱顶分别标注 `80`、`80`、`57`、`14`。
  - 图例位于面板右上方，纵轴标为 `Value`；横轴没有可见的类别文字或刻度标签。
- **右侧面板 (b)** 比较各基准的问题数量：
  - 从左到右为蓝色、紫色、绿色、红色四根柱，分别对应 Mobile-MMLU、MMLU、MMLU-Pro、Mobile-MMLU-Pro。
  - 柱顶分别标注 `16186`、`15573`、`12102`、`9497`。
  - 图例位于面板右上方，纵轴标为 `Value`；横轴没有可见的类别文字或刻度标签。
- 两个面板各自下方有面板编号和说明；最下方为以 **Figure 1.** 开头的整段图注。

</details>

**table-1.png**（PDF 第 10 页；图片 SHA-256 `fb4514f010c0bdab2e0c42eef7a2d1b1f0764e0351ae67f15482a0cd64904d77`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 逐字转写

**Table 1.** Comparison of Mobile-MMLU and Mobile-MMLU-Pro datasets.

### 结构说明

图中仅可见一行表格标题，横向排列：“Table 1.” 为加粗文字，后接常规字体的英文说明。未显示表格主体、节点、箭头、坐标轴、图例或其他面板。

</details>

**fig-11.png**（PDF 第 17 页；图片 SHA-256 `cef7760a9e93e986cab220685e08724b1555f2c3e83d1a1be8f7af42ba6499e3`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中可见文字转写

### 标题
Model Size vs Standard Benchmark Performance

### 坐标轴
- 纵轴：Benchmark Score (%)
- 纵轴刻度（从下到上）：40、50、60、70
- 横轴：Model Size (Billion Parameters)
- 横轴刻度（从左到右）：2、4、6、8、10

### 左上角图例
Benchmark  
MMLU  
Mobile-MMLU

其中，MMLU 对应蓝色线条，Mobile-MMLU 对应橙色线条。

### 右下角气泡大小图例
Model Size  
2B Parameters  
5B Parameters  
10B Parameters

### 蓝色数据点的文字标签
按模型大小从左到右整理；每一行对应图中一个可见标签：

- Llama-3.2 (1B)
- Qwen-2.5 (1.5B)
- Gemma-2 (2B)
- Qwen-2.5 (3B)
- Phi-3.5 (3.8B)
- Nemotron-4 (4B)
- Yi-1.5 (6B)
- Qwen-2.5 (7B)
- Gemma-2 (9B)
- Llama-3.1 (8B)
- Falcon-3 (10B)

### 橙色数据点的文字标签
按模型大小从左到右整理；每一行对应图中一个可见标签：

- Llama-3.2 (1B)
- Qwen-2.5 (1.5B)
- Gemma-2 (2B)
- Qwen-2.5 (3B)
- Phi-3.5 (3.8B)
- Nemotron-4 (4B)
- Yi-1.5 (6B)
- Qwen-2.5 (7B)
- Llama-3.1 (8B)
- Gemma-2 (9B)
- Falcon-3 (10B)

### 图下方图注
Figure 11. Model Size vs. Performance of Mobile-MMLU and MMLU.

## 图的结构说明

- **面板布局**：整图为单个气泡散点图，没有子面板。顶部为标题，底部为横轴标题和图注。
- **坐标含义**：横轴表示模型大小，单位为十亿参数；纵轴表示基准测试得分，单位为百分比。
- **数据点**：蓝色和橙色圆形气泡分布在绘图区中；气泡大小表示参数规模，右下角用三个灰色圆点示意 2B、5B 和 10B 的大小。
- **线条**：图中有一条蓝色虚线和一条橙色虚线，均从左下方向右上方延伸。绘图区还有浅灰色虚线网格。
- **标签及连接线**：部分气泡带有白底、彩色细边框的模型名称标签。标签与对应气泡之间以同色细线连接，连接线未见箭头。
- **图例位置**：基准测试颜色图例在左上角；模型大小图例在右下角。
- 图中没有代码，也没有另外的流程节点或有向箭头。

</details>
