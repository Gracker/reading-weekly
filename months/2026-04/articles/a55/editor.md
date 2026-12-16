# 编者说明

## 版本与来源

- arXiv 页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 所收 PDF 为 ACM 模板（会议名仍是占位符「Conference'17, July 2017, Washington, DC, USA」），无 arXiv 戳；arXiv 只有 v1（2025-05-05），作者 8 人（Ekaterina Shemetova 等，圣彼得堡大学、PDMI RAS、ITMO 等）。本包未与 arXiv v1 做字节比对。
- 2 张图、4 个代码清单（Listing 1 到 4）、4 张表均已截取。自动裁切把清单命名成 table-1 到 3，本包已改回 listing-1 到 3；Listing 4 的清单号与标题分两行排版，自动识别漏掉，本轮手动补裁（第 4 页）。Table 2 与 Table 3 同栏相邻，`table-3.png` 的裁片上沿带进了 Table 2，内容不缺。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG，自动裁切合并或漏掉的本轮手动重裁（见各篇）。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 文本与读图的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：cJSON 152 个函数、44 个分配函数、Codestral 22B、Codestral + post-filtering precision 0.933 / recall 0.583、DeepSeek-R1-70B 0.714 / 0.625（PF 行）与 0.574（无过滤行）、Table 3 的 cjson 24 对 1、libsolv 88 对 2、Table 4 的 CodeQL 5→10 个 bug 与警告 139→653、Cooddy 5→10 与 86→391，均能在正文或表中找到。逐格数值见读图转写。
- 精读「提升 100%」是按 Table 4 的 5→10 推算，正文未直接写百分比；「post-filtering 可将标注函数数量减少约 20-25%」与 Table 2 的 # 列（40→31、54→42、43→32）一致。
- 原文缺陷记录：正文与表题把 Cooddy 写作「Cooddy」，Table 4 第二组标题拼成「Coddy」，是作者笔误，未改。精读「Infer（Facebook 开源工具）」：Table 1 列了 Infer 的基线结果，但 LAMeD 注解实验只在 CodeQL 与 Cooddy 上做。
- 「对 Android 性能优化工作的启示」一节是精读者的引申，不是论文内容。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 1（注解示例）与 Listing 3（libsolv 泄漏代码）为代码截图，未逐字转写；代码在正文与译文中有对应文本。

**fig-2.png**（PDF 第 4 页；图片 SHA-256 `15d0dae32af86bee108bc20d1807261cdef78b4048c30c3a8f6986d4f5e21573`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

### 顶部与连线标签

- `For all functions in the codebase`
- `Call`
  `graph`
- `Building`
- `Repository`
- `Analyzer`
- `Adding to the config`
- `For all functions in the codebase`

### 左侧面板：Function

左侧竖排标签：

- `source`
- `context frame`

代码与文字（按可见换行转写）：

```c
void *
foobar(size_t len)
{
  void *r =
  malloc(len ? len : 1);
  if (!r)
    solv_oom(0, len);
  return r;
}
```

下方分隔区域：

```text
foobar
```

再下方分隔区域：

```text
...
```

面板下方标题：

```text
Function
```

### 中间面板：Prompt

```text
Memorize the code:

void *
foobar(size_t len)
{
  void *r =
  malloc(len ?
         len :
         1);
  if (!r)
    solv_oom(0, len);
...
...
```

面板下方标题：

```text
Prompt
```

### 中间模型节点

```text
LLM
```

### 右侧中间面板：LLM's output

```json
{
 "allocated_variables":
   ["r"],
 "deallocated_variables":
   [],
 "arguments":
   ["len"],
 "returning_variable":
   ["r"]
 }
```

面板下方标题：

```text
LLM's output
```

### 最右侧面板：Annotations list

```text
{
 ...
 "foobar": {
   "return":
      ["AllocSource"],
   "param1":
      [],
 },
 ...
}
```

面板下方标题：

```text
Annotations list
```

### 图注

```text
Figure 2: The proposed LLM-enhanced memory leak detection pipeline.
```

## 图的结构说明

- **主体从左至右排列**：`Function` → `Prompt` → 脑形图标 `LLM` → `LLM's output` → `Annotations list`。相邻部分由向右的箭头连接。
- 四个主要内容面板都画成**右上角折角的纸张形状**：
  - `Function` 面板内部有一条竖向分隔线，以及两条横向虚线，将源代码、`foobar` 和省略号分成不同区域；左侧分别标有竖排的 `source` 与 `context frame`。
  - `Prompt` 面板包含提示语及代码。
  - `LLM's output` 面板展示结构化输出。
  - `Annotations list` 面板展示注释配置内容。
- **顶部中间**是圆柱体形的 `Repository`，其左侧通过标有 `Building` 的虚线箭头连接至十字形的 `Call graph` 节点。
- 从 `Call graph` 左侧延伸出的虚线路径，标有 `For all functions in the codebase`，绕至左下方，箭头指向 `Function` 的上下文区域。
- `Repository` 底部另有一条实线路径，向下再向左延伸，标有另一处 `For all functions in the codebase`，随后向下转折，箭头指向 `Function` 的源代码区域。
- **右上角**为带放大镜图标的 `Analyzer` 方框。`Annotations list` 顶部有一条向上的箭头指向它，旁边标注 `Adding to the config`。
- 图中没有坐标轴、坐标轴刻度或独立图例。

</details>

**listing-1.png**（PDF 第 3 页；图片 SHA-256 `57344ac7a74637d33da359822d58f7f248bd11b3a6387cf359d8e62a3e0518de`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 可见文字转写

### 顶部页眉左侧
```text
LAMeD: LLM-Generated Annotations for Memory Leak Detection
```

### 顶部页眉右侧
```text
Conference’17, July 2017, Washington, DC, USA
```

### 左栏正文
以下保留图中可见的分行及行末连字符；最后一行下部被图片边缘截断：

```text
Inspired by advances in natural language processing, where hu-
man annotation is increasingly supplemented by generative mod-
els [3, 42, 43, 50], we propose to leverage LLMs trained on public
source code (see Section 6 and surveys [36, 70]) to generate custom
```

### 右栏标题
```text
Listing 1: Prompt template for annotation generation. {code}
is the source code of the function and {func_name} is its name
(without arguments).
```

## 图的结构说明

- 这是一张学术论文页面的局部截图，采用**左右双栏布局**，并非节点关系图或数据表格。
- 页面顶部有两处页眉：左侧为论文标题，右侧为会议名称、时间与地点。
- 左栏是论文正文段落，共露出四行，第四行底部被截断。
- 右栏是加粗的 **Listing 1** 标题及说明，共三行，其中包含占位符 `{code}` 和 `{func_name}`。
- 右栏标题下方露出一个矩形框的上边线及部分侧边线，框内内容未出现在截图中。
- 图中没有可见的节点、箭头、坐标轴、刻度或图例。

</details>

**listing-2.png**（PDF 第 3 页；图片 SHA-256 `578c80c263bd982dfb56c00d00190d3ad049e38ee408a1f0058536657bb715d2`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 可见文字转写

图像顶部有一行被裁切的文字，可见内容为：

```text
(without arguments).
```

上方矩形框内的文字如下（保留可见换行）：

```text
You are a C developer. Your task is to answer the following
questions about a code snippet.
Which variables contain pointers to the memory allocated in
function {func_name}? Put the answer in the "allocated_variables"
field.
Which variables contain pointers to the memory deallocated in
function {func_name}? Put the answer in the "deallocated_variables"
field.
Return the final answer as a short JSON object.

# code
{code}
```

矩形框下方的粗体说明文字如下（保留可见换行）：

```text
Listing 2: Prompt template for an additional check; {source}
is the source code of the function and its callees, {func_name},
name of the function, {structure}, name of the structure
passed by reference, {variable_name}, name of the argument.
```

## 图的结构说明

- 这是一幅论文中的提示词模板截图，并非数据图表。
- 顶部有一行被图像边界裁切的文字。
- 主体为一个细黑线矩形框，框内使用等宽字体，包含任务说明、两个关于内存分配与释放的提问、JSON 输出要求，以及 `# code` 和 `{code}` 占位符。
- 矩形框下方是四行粗体图注，以 **Listing 2:** 开头，解释模板中的占位符。
- 图像最底部还露出另一个矩形框的上边线及两侧边线的一小部分，未显示其中的文字。
- 图中没有节点、箭头、坐标轴、刻度或图例。

</details>

**listing-4.png**（PDF 第 4 页；图片 SHA-256 `6ae93a78d139fea8ffa2c322f2287e607c67c5c1abd370db0158f7cf099c0a4d`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 图题文字

```text
Listing 4: A sample Cooddy annotation for the
solv_chksum_create function from libsolv, which hints
that the returned value should be deallocated.
```

### 代码及行号

```text
1   "solv_chksum_create(solv_chksum_create)": [
2     [
3       "AllocSource::1"
4     ],
5     []
6   ]
```

### 图的结构说明

- 上方为三行图题，以粗体排印，其中 “Cooddy” 为斜体。
- 下方为一个带细线矩形边框的代码框，共六行代码；行号 `1`—`6` 位于边框左侧，与各行代码对应。
- 代码通过方括号和缩进呈现嵌套结构：外层列表内包含一个带字符串 `"AllocSource::1"` 的列表，以及一个空列表 `[]`。
- 图中没有节点、箭头、坐标轴、刻度或图例，也没有多面板布局。

</details>

**table-1.png**（PDF 第 5 页；图片 SHA-256 `09ed834a1679ab88d586f09049b0538a902677f2fc80d1d557365cc6d9b5dfdb`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

以下按页面布局转写：先左栏，再右栏。保留原文中的换行断词；上标脚注用 `<sup>…</sup>` 表示。

### 左栏

```text
here we present our attempt to overcome this problem and evaluate
the proposed approach from different perspectives. We construct
datasets that would allow to study several aspects of LLM-enhanced
static analysis targeted at memory leak detection.

Manually annotated cJSON library. Five authors of this paper
labeled 30+ methods of the open source cJSON library each with
indicators whether the function’s arguments or returned values
should or should not be annotated as allocating or deallocating mem-
ory. Note that annotation guidelines cannot be complete (otherwise
this task would be easy to solve via formal rule-based methods);
annotators were instructed to choose functions that are used in
the project as constructor/destructor-like functions and carefully
analyze their usage: if a function allocates memory that should be
deallocated separately, then the function is labeled as an allocating
function.
Initial manual annotations were reviewed, and especially am-
biguous cases were resolved by an expert annotator (one of the
authors). The resulting dataset corresponds to the latest version
of the cJSON repository’s master branch,¹⁴ and comprises 152
functions, each optionally annotated with the tags AllocSource
or FreeSink. None of the functions have both tags, 44 functions
were marked as performing memory allocation (AllocSource), 11
as performing deallocation (FreeSink), and the remaining 97 func-
tions were left unlabeled. The purpose of this annotation scheme
is to check whether LAMeD can find all allocating/deallocating
functions. Also, it is important not to mark redundant functions
since this may lead to a lot of false positives in the analysis. We use
this manually labeled dataset to compare different LLM models and
context settings. The best configuration in terms of precision/recall
was then used to generate annotations for static code analysis tools
on our real-life memory leak dataset described below.

Real-life memory leak dataset. To evaluate the approach on real-
world memory leaks, we selected several C projects from the Di-
verseVul [15] vulnerabilities dataset based on two criteria: easy
compilation in modern environments (without complex setups in-
volving outdated dependencies) and documented resolved memory
leak issues available on GitHub. For each selected case, we have
manually chosen memory leaks (“target bugs”) that have been re-
ported, confirmed, and fixed by developers. Each memory leak is
associated with its own “fixing” commit, and the repository state
corresponding to the parent commit was included to the dataset.
Project-specific statistics are summarized in Table 1. The table
shows the average number of functions per repository (computed
with Joern), the number of target bugs for each project (one bug
corresponds to one version of the repository), and results of the
analyzers (CodeQL, Cooddy, Infer) without any customization on
the dataset. While reliably quantifying false-positive rates of mem-
ory leak detectors is challenging in such a scenario—additional,
unrelated memory issues may exist—this dataset allows to verify
if a detector can identify known memory leaks. Moreover, real-
world memory-related bugs typically represent more challenging
detection scenarios.
```

左栏底部脚注：

```text
¹⁴https://github.com/DaveGamble/cJSON/tree/12c4bf1986c288950a3d06da757109a6aa1ece38.
```

### 右栏顶部：表题与表格

**Table 1: Real life memory leaks dataset and analyzer results.**

表头分两层，其中“# of target bugs found”跨 CodeQL、Cooddy、Infer 三列。按逐行逐格转写如下：

| Project | # of functions | # of target bugs | # of target bugs found：CodeQL | # of target bugs found：Cooddy | # of target bugs found：Infer |
|---|---:|---:|---:|---:|---:|
| cjson | 152 | 6 | 0 | 0 | 0 |
| curl | 2250 | 14 | 2 | 1 | 0 |
| libsolv | 1513 | 5 | 0 | 1 | 1 |
| libtiff | 1103 | 9 | 2 | 3 | 1 |
| libxml2 | 2695 | 4 | 0 | 0 | 0 |
| rabbitmq-c | 274 | 2 | 1 | 0 | 0 |
| libssh2 | 473 | 3 | 0 | 0 | 0 |
| Total | 8460 | 43 | 5 | 5 | 2 |

原图表头的换行：

```text
             # of         # of target     # of target bugs found
Project      functions    bugs            CodeQL  Cooddy  Infer
```

### 右栏：章节标题与正文

```text
5.2    Annotation Quality

5.2.1    cJSON Results. To compare LLM-based annotations, we used
the manually annotated cJSON library (Section 5.1.2). We tested
three LLMs: Codestral [2], Qwen2.5-Coder-32B [37] and DeepSeekR1-
70B [30]¹⁵. In our experiments, these models provided responses
that were properly structured (as JSON) and were consistent across
different queries; meanwhile, the content quality of those responses
was also significantly ahead of their alternatives. Apart from that,
we prioritized working with models that could be deployed and
queried offline in a local network, since processing proprietary code
via an external service may not be feasible for projects with security
restrictions.
On this step, we evaluate of the impact of additional context
and filtering on the LLMs’ performance in the task of annotation
generation. The metrics were calculated based on the manual label-
ing, and the resulting comparison is shown in Table 2. We count
as a true positive (TP) a function that was annotated and correctly
marked in terms of whether it allocates or deallocates. A function
is considered to be a false positive (FP) if it was annotated with
a different label. The false negative cases (FN) are functions that
were not annotated with LLM (had an empty label set) but were
annotated in the ground truth dataset. We computed the Precision
and Recall metrics as follows:
```

公式：

\[
\mathrm{Precision}=\frac{\mathrm{TP}}{\mathrm{TP}+\mathrm{FP}},
\qquad
\mathrm{Recall}=\frac{\mathrm{TP}}{\mathrm{TP}+\mathrm{FN}}.
\tag{1}
\]

```text
In our comparison, we considered different configurations: func-
tions provided in prompts enriched with called functions (callees)
as context and without; moreover, we tested how post-filtering af-
fects the results. Based on the comparison, models provide different
total numbers of generated annotations; DeepSeek-R1-70B tends to
generate more than others. Thus, it expectedly delivers the highest
recall value 0.646 and the lowest precision value 0.574. Post-filtering
allows to decrease the total number of annotated functions by about
20-25% and noticeably increase precision for every run. Besides,
additional context worked differently for the models, and it was
only with Qwen2.5-Coder-32B that adding the context increased the
precision.
The model with the largest number of parameters, DeepSeek-R1-
70B, did not provide the better results in comparison, which can
```

右栏底部脚注：

```text
¹⁵Llama distillation of the R1 model available at https://huggingface.co/deepseek-
ai/DeepSeek-R1-Distill-Llama-70B
```

## 二、图的结构说明

- 这是一张**双栏学术论文页面截图**，不是节点—箭头关系图。
- **左栏**为连续正文，包括前文的结尾、“Manually annotated cJSON library.”和“Real-life memory leak dataset.”两个段落主题；底部有脚注 14。
- **右栏顶部**为 Table 1：
  - 共 **6 个数据列**：项目、函数数、目标缺陷数，以及三个分析器发现的目标缺陷数。
  - 表头有两层，“# of target bugs found”是后三列的共同分组标题。
  - 有 **7 行项目数据**和 **1 行 Total 汇总数据**。
  - 表格采用横线分隔，无竖向网格线；Total 行为粗体。
- **右栏中下部**为“5.2 Annotation Quality”和“5.2.1 cJSON Results.”正文，中间有居中的 Precision、Recall 公式，公式编号“(1)”位于右侧。
- 页面底部左右分别有脚注分隔短横线。
- 图中**没有节点、箭头、坐标轴、坐标刻度或图例**。

</details>

**table-2.png**（PDF 第 6 页；图片 SHA-256 `6ab8bbfd3ff62c6b0c57780b4a4e6d6ec74dbbc3d5bb2f2d9ad6cf34ce752be3`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

### 表题

```text
Table 2: LLM-based annotations on cJSON: true positives (TP),
false positives (FP), false negatives (FN), precision and recall;
CE — context-enriched, PF — post-filtered, # — total annota-
tions generated.
```

### 表格

原表中模型名称仅出现在各组首行，后续行对应单元格为空；下表保留这一形式。粗体也按图中呈现保留。

| Model | CE | PF | TP | FP | FN | Prec | Rec | # |
|---|---|---|---|---|---|---|---|---|
| DeepSeek-R1-70B | — | — | 31 | 23 | 17 | 0.574 | **0.646** | 54 |
| | — | ✓ | 30 | 12 | 18 | 0.714 | 0.625 | 42 |
| | ✓ | — | 29 | 23 | 18 | 0.558 | 0.617 | 52 |
| | ✓ | ✓ | 28 | 13 | 19 | 0.683 | 0.596 | 41 |
| Codestral | — | — | 28 | 12 | 20 | 0.7 | 0.583 | 40 |
| | — | ✓ | 28 | 2 | 20 | **0.933** | 0.583 | 31 |
| | ✓ | — | 23 | 14 | 24 | 0.622 | 0.489 | 37 |
| | ✓ | ✓ | 22 | 6 | 25 | 0.786 | 0.468 | 28 |
| Qwen2.5-Coder-32B | — | — | 31 | 12 | 16 | 0.721 | 0.66 | 43 |
| | — | ✓ | 29 | 3 | 18 | 0.906 | 0.617 | 32 |
| | ✓ | — | 28 | 10 | 20 | 0.737 | 0.583 | 38 |
| | ✓ | ✓ | 27 | 2 | 21 | 0.931 | 0.562 | 29 |

## 结构说明

- 图中为一张表格，上方是四行表题，下方为数据表。
- 表格共 **9列**：`Model`、`CE`、`PF`、`TP`、`FP`、`FN`、`Prec`、`Rec`、`#`。
- 数据共 **12行**，按模型分为三组，每组四行：
  1. `DeepSeek-R1-70B`
  2. `Codestral`
  3. `Qwen2.5-Coder-32B`
- 每组的四行分别对应 CE、PF 两列的四种符号组合：`— / —`、`— / ✓`、`✓ / —`、`✓ / ✓`。
- 表格使用横线标出顶部、表头下方、模型组之间及底部，没有竖向分隔线。
- `0.646` 和 `0.933` 为粗体数值。
- 图中没有节点、箭头、坐标轴、刻度或独立图例，也没有多面板布局。

</details>

**table-3.png**（PDF 第 6 页；图片 SHA-256 `805adc38f35fa4bc97414f8ed6228c036624f1ccb2714cace7d869eb065b34e2`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

### 左栏上方：Table 2

**Table 2: LLM-based annotations on cJSON: true positives (TP), false positives (FP), false negatives (FN), precision and recall; CE — context-enriched, PF — post-filtered, # — total annotations generated.**

| Model | CE | PF | TP | FP | FN | Prec | Rec | # |
|---|---|---|---|---|---|---|---|---|
| DeepSeek-R1-70B | − | − | 31 | 23 | 17 | 0.574 | **0.646** | 54 |
|  | − | ✓ | 30 | 12 | 18 | 0.714 | 0.625 | 42 |
|  | ✓ | − | 29 | 23 | 18 | 0.558 | 0.617 | 52 |
|  | ✓ | ✓ | 28 | 13 | 19 | 0.683 | 0.596 | 41 |
| Codestral | − | − | 28 | 12 | 20 | 0.7 | 0.583 | 40 |
|  | − | ✓ | 28 | 2 | 20 | **0.933** | 0.583 | 31 |
|  | ✓ | − | 23 | 14 | 24 | 0.622 | 0.489 | 37 |
|  | ✓ | ✓ | 22 | 6 | 25 | 0.786 | 0.468 | 28 |
| Qwen2.5-Coder-32B | − | − | 31 | 12 | 16 | 0.721 | 0.66 | 43 |
|  | − | ✓ | 29 | 3 | 18 | 0.906 | 0.617 | 32 |
|  | ✓ | − | 28 | 10 | 20 | 0.737 | 0.583 | 38 |
|  | ✓ | ✓ | 27 | 2 | 21 | 0.931 | 0.562 | 29 |

### 左栏正文

be connected with the code-related training of two other models.  
The results for *Codestral* and *Qwen2.5-Coder* are close in average  
for the task, but *Codestral* has fewer parameters (22B) and is thus  
faster during inference, which may be important for large-scale  
use cases of LLM-based annotations. For this reason, we chose to  
perform real-life memory leak detection quality estimation with  
the *Codestral* model with post-filtering.

*5.2.2　CodeQL heuristic vs. LAMeD annotations.* CodeQL has its  
own heuristic *HeuristicAllocationFunctionByName*¹⁶ for recognizing  
additional allocation functions. According to the documentation,  
it requires that (1) the word alloc appears in the function name,  
(2) the function returns a pointer type, and (3) there is be a unique  
parameter of unsigned integer type.

We have generated annotations with *CodeQL* for projects from  
our real-life dataset and checked the intersection sizes with LAMeD-  
generated annotations. The resulting comparison is shown in Ta-  
ble 3. The second and third column show the average number of  
generated annotations per project by LAMeD and *CodeQL* respec-  
tively, the column “A_LAMeD ∩ A_CodeQL” shows the average number  
of common annotations in LAMeD and *CodeQL* generated sets. The  
number of LAMeD-generated annotations significantly exceeds  
the number of *CodeQL* heuristic annotations on all projects since  
*CodeQL* uses only one heuristic (such as function naming and signa-  
ture) while LAMeD can consider a large variety of cases. For most  
projects, LAMeD was able to find all allocation functions that were  
found by *CodeQL*, but in the case of cJSON and libxml2, LAMeD  
was not able to recognize some “low-level” allocation functions  
such as cJSON_malloc and myMallocFunc, seemingly due to the  
fact that those functions do not directly contain variables that hold  
pointers to allocated memory. At the same time, *CodeQL* annotated  
them correctly based on the name and signature.

### 左栏底部脚注

¹⁶https://github.com/github/codeql/blob/631ccdf380d12ae0d4720d2e9e1c32be6bca1693/  
cpp/ql/lib/semmle/code/cpp/models/implementations/Allocation.qll#L365

---

### 右栏上方：Table 3

**Table 3: CodeQL vs. LAMeD annotation sets.**

| Project | LAMeD | CodeQL | \(A_{\mathrm{LAMeD}} \cap A_{\mathrm{CodeQL}}\) |
|---|---|---|---|
| cjson | 24 | 1 | 0 |
| curl | 117 | 1 | 1 |
| libsolv | 88 | 2 | 2 |
| libtiff | 18 | 0 | 0 |
| libxml2 | 91 | 7 | 0 |
| rabbitmq-c | 10 | 1 | 1 |
| libssh2 | 27 | 3 | 1 |

### 右栏正文

**5.3　Real-Life Memory Leak Detection Quality**

To check the impact of generated annotations on real memory  
leak detection by static code analyzers, we consider two important  
characteristics: the *number of target bugs found* and the *number of*  
*analyzer warnings* (with and without annotations).

We have generated annotations for each repository in our real-  
life bug dataset; then, *CodeQL* and *Cooddy* were configured with  
generated annotations and run separately on each repository. Then  
we manually checked reports considering target files containing the  
target bug to confirm that the analyzer has found the bug. *CodeQL*  
uses its own annotations, generated by *HeuristicAllocationFunction-*  
*ByName* in both (no annotation/annotation settings). Also, *CodeQL*  
custom memory models use allocation functions in the assumption  
that the memory is always allocated to the returned value, so the  
LAMeD-generated annotation without this property were removed  
from consideration. *Cooddy* allows fine-grained configuration con-  
sidering variables to which memory is allocated to, so we used the  
full set of annotations with it.

The results of *CodeQL* and *Cooddy* are shown in Table 4. LAMeD-  
generated annotations help increase the number of found bugs in  
different projects for both *Cooddy* and *CodeQL*. Interestingly, no  
bug was found in libxml2 despite the large number of annotations.  
The number of analyzer warnings with annotations increased sig-  
nificantly compared to the “without annotations” setting for both  
analyzers. It is easy to see a direct relationship between the number  
of annotations and number of warnings. Note also that some sets  
of annotations are more effective than others, e.g., cjson, libtiff,  
libssh2 annotations do not lead to a huge number of warnings  
but help find more bugs compared to the “no annotations” settings.

**5.4　Discussion**

Combining the semantic understanding of LLMs with reliabil-  
ity of formal code analysis is an important and promising area of the  
research. Usually, formal methods are used to check the quality of  
LLM-generated code; our LAMeD approach works in the opposite  
direction, utilizing LLMs to improve the coverage and efficiency of  
a formal code analyzer.

We chose *Codestral* as a backbone model for LAMeD based on  
annotated cJSON library functions and carried out a number of ex-  
periments on a real-life dataset as shown above. Few-shot prompt-  
ing allows to increase the quality of LLM predictions on the target  
dataset. In this work, we focused on zero-shot prompts to compare  
results across different repositories without the impact of examples  
from specific ones. We have arrived at the following conclusions.

## 二、图的结构说明

- 这是一张论文页面截图，整体为**左右双栏布局**，并非节点—箭头流程图；没有坐标轴、坐标刻度或图例。
- **左栏顶部为表2**：
  - 表题位于表格上方，分为四行。
  - 表格共9列，依次为 Model、CE、PF、TP、FP、FN、Prec、Rec、#。
  - 数据按三个模型分组，每组4行；模型名称只在该组首行出现，其余对应单元格留空。
  - 表格使用水平线区分表头、模型组和底部边界，没有竖向网格线。
  - 数值 **0.646** 和 **0.933** 以粗体显示。
- **左栏表格下方**为正文，随后是小节“5.2.2 CodeQL heuristic vs. LAMeD annotations.”；最底部以短横线隔开脚注16及其链接。
- **右栏顶部为表3**：
  - 表题在表格上方。
  - 表格共4列、7行项目数据；最后一列表头为两个注释集合的交集表达式。
  - 仅有表顶线、表头下横线和表底线，没有竖线。
- **右栏表格下方**依次为“5.3 Real-Life Memory Leak Detection Quality”和“5.4 Discussion”两个小节及其正文。
- 图中没有可见的节点、连接箭头或独立子面板编号。

</details>

**table-4.png**（PDF 第 7 页；图片 SHA-256 `90b9d711bece70837352ac8b40c932652526e9271e484d10ada0fce3e7f79daf`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图的结构说明

图片是一页双栏排版的学术论文内容，没有节点、箭头、坐标轴或图例。

- **左栏上方**：表 4，包含标题、三级表头及两个分组（CodeQL、Coddy）。表格共 6 列；两个分组分别列出 7 个项目和 1 行 Total。表格以横线区隔表头、分组和合计，没有竖线。
- **左栏下方**：正文段落；最后一段延续到右栏顶部。
- **右栏顶部**：承接左栏末尾的正文。
- **右栏中下部**：第 6 节“Related Work”、第 6.1 节“Memory Leak Detection before LLMs”，以及第 6.1.1、6.1.2 小节。右栏底部文字在图片边缘截断。

## 全部可见文字转写

### 表格标题

**Table 4: CodeQL and Coddy memory real leak detection results with and without LAMeD-generated annotations.**

### 表格

表头层级如下：

| Project | Avg. annot. | Target bugs found |  | Avg. analyzer warnings |  |
|---|---|---|---|---|---|
|  |  | no ann. | ann. | no ann. | ann. |

**CodeQL**

| Project | Avg. annot. | Target bugs found — no ann. | Target bugs found — ann. | Avg. analyzer warnings — no ann. | Avg. analyzer warnings — ann. |
|---|---:|---:|---:|---:|---:|
| cjson | 24 | 0 | 1 | 0 | 29 |
| curl | 117 | 2 | 3 | 13 | 222 |
| libsolv | 88 | 0 | 1 | 28 | 158 |
| libtiff | 18 | 2 | 2 | 65 | 83 |
| libxml2 | 91 | 0 | 0 | 5 | 118 |
| rabbitmq-c | 10 | 1 | 1 | 13 | 8 |
| libssh2 | 27 | 0 | 2 | 15 | 35 |
| **Total** | **375** | **5** | **10** | **139** | **653** |

**Coddy**

| Project | Avg. annot. | Target bugs found — no ann. | Target bugs found — ann. | Avg. analyzer warnings — no ann. | Avg. analyzer warnings — ann. |
|---|---:|---:|---:|---:|---:|
| cjson | 24 | 0 | 3 | 0 | 9 |
| curl | 137 | 1 | 2 | 47 | 102 |
| libsolv | 103 | 1 | 1 | 13 | 115 |
| libtiff | 24 | 3 | 4 | 13 | 26 |
| libxml2 | 120 | 0 | 0 | 8 | 114 |
| rabbitmq-c | 10 | 0 | 0 | 1 | 4 |
| libssh2 | 53 | 0 | 0 | 4 | 21 |
| **Total** | **471** | **5** | **10** | **86** | **391** |

### 左栏正文（保留可见换行与行末连字符）

```text
First, we wanted to find out whether LLM prompting can be
used as an aid or a replacement for a security specialist annotating
sources and sinks for memory allocation-related processes in code.
According to the manually annotated cJSON library, we can con-
clude that LLMs provide adequate precision and allow for making
annotations more efficient since expert help will be needed less.
    Based on a comparison of LLM-generated and an analyzer’s
heuristic-based annotations, such as CodeQL, we can answer RQ1:
we have found that LLMs allow to annotate more complex functions
based on the context such as solv_chksum_create, while they can
ignore allocation functions such as cJSON_malloc, which can be
labeled by simple name and signature-based heuristics.
    As for the impact of the annotations on the memory leak detec-
tion quality (RQ2), the total number of detected bugs not previously
found by the tool has increased on average. Given that our approach
is arguably straightforward, this inspires optimism.
    It is important to note, however, that the extensive number of
annotated function marked by LLM may increase the number of
found bugs but the price to pay for that is high: the number of
analyzer warnings can increase drastically (RQ3). In practice, it can
be a problem for large codebases: modern static analyzers suffer
from a high rate of false positives by default without any specific
annotations/configuration. The growth in the number of warnings
```

### 右栏顶部正文（承接左栏）

```text
used both for separate memory allocation (creates some object that
should be destructed by its deallocation function) and for allocation
as a part of more complicated structure (e.g., the allocated object
is added to a queue-like object, then deallocated together with it
by queue destructor). In the first case, object allocation requires its
own deallocation, while in the second case it does not. Importantly,
in cases with a large number of annotated functions an analyzer’s
performance may get worse depending on the analyzer architecture.
However, we believe that there is an effective tradeoff between
the number and completeness of the annotated functions and the
memory leak detection effectiveness.
```

### 右栏章节及正文

**6　Related Work**

```text
In this section, we review research relevant to our study, starting
with traditional, non-neural approaches to automated memory leak
detection—covering both binary and source code analysis methods—
and then surveying work that leverages large language models
(LLMs) in source code analysis.
```

**6.1　Memory Leak Detection before LLMs**

下文中，¹⁷、¹⁸、¹⁹、²⁰、²¹、²² 为原图上标数字。

```text
6.1.1   Binary Analysis. Binary analysis tools for memory manage-
ment are essential for languages and environments where unused
memory cleanup (garbage collection) might not happen automat-
ically. The most popular memory analysis tool for C/C++ is Val-
grind [51], which can run the code in a “controllable” debugger-like
environment and help identify memory leaks, uninitialized mem-
ory use, and invalid memory access among other issues. Valgrind’s
dynamic analysis is especially valuable in cases when the memory
leak has already somehow revealed itself or for proactive memory
testing during the development process. However, these scenarios
are not in the focus of our study; our primary goal is “scanning”
the whole codebase for potential problems. Other notable binary
analyzers include Dr. Memory¹⁷ [8], PurifyPlus¹⁸, Insure++¹⁹, In-
tel Inspector²⁰, and others. Binary analysis can employ statistical
methods such as PCA [45] and other machine learning techniques
to uncover anomalies in memory access patterns [29, 47]. Address-
Sanitizer [57] (integrated into GCC and Clang; LeakSanitizer is
integrated into AddressSanitizer) works at the level of source code
and needs to be enabled during compilation. Electric Fence²¹ rep-
resents another example of binary analysis; it hooks into memory
allocation calls but does not annotate the binary itself; one could call
it a runtime memory protection tool. Recently, attempts have been
made to combine binary analysis with LLMs, e.g., the ChatWithBi-
nary tool²², but this field is still at its infancy.

6.1.2   Source code Analysis. Tools from this class work directly
with the project’s code and do not require runtime execution of the
programmed logic. These tools are more suitable for a broad scan of
the project for memory-related problems, e.g. as a part of a standard
continuous integration pipeline, and hence are more relevant for the
```

（图片在最后一行之后截断。）

</details>
