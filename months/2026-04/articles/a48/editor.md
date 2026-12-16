# 编者说明

## 版本与来源

- arXiv 页面只标注非独占分发许可，没有 CC 许可链接。
- 所收 PDF 为 arXiv:2604.10661v1（2026-04-12），与 arXiv 最新版一致；PDF 首页标注 FORGE '26（IEEE/ACM Third International Conference on AI Foundation Models and Software Engineering，2026-04-12/13，里约热内卢）。作者 Houcine Abdelkader Cherief、Florent Avellaneda、Naouel Moha（UQAM / ÉTS）。
- 9 张图、2 张表均已截取。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：333 个 F-Droid 应用、136 个人工标注、100% LLM 配置 100 个动作覆盖 868 个异味事件（约 Dynamics 三倍）、混合策略对 ≤4 个 Activity 的应用（占 63%）比 100% LLM 提升 25.9%、比 MonkeyRunner 提升 14.4%、12.7% 的异味事件 Dynamics 触发不了而 DynamicsLLM 能、McNemar p=0.000026、mistral-small3.1 24b、Dynamics 召回 53.4%、钢琴应用 3 小时仅 10 个动作，均能在正文找到。
- Table 1 召回率：NLMR 1033/1057（97%）、HMU 154/210（73%）、HP 8/13（61%）、IOD 28%/42%、DW 12%/25%，与正文文本一致；精读引用无误。
- 精读的「可执行映射」中「HashMap 阈值约 100」是精读者引用的 Android 官方建议，论文正文只说「小集合」，未给数字。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 1、3 到 6 为 DroidAgent 流程与代码/日志/trace 片段，图 8、9 为事件覆盖柱状图，未逐格转写。

**fig-2.png**（PDF 第 5 页；图片 SHA-256 `1bd2a2a57e4646d9feeab9362c0697309caf555251b8961ead5a59888fad95a0`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

以下按上、下两个面板及图注排列；保留英文原文及框内换行。

### 上面板

**标题**
```text
Dynamics Method
```

**左侧输入框**
```text
Text based
descriptions of
code smells
```

**步骤框**
```text
Specification
```

**Specification 右侧的三个框（从上到下）**
```text
Properties associated
to code smell to satisfy
```

```text
Events associated to
the code smells
```

```text
App
```

**步骤框**
```text
Processing
```

**Processing 右侧的两个框（从上到下）**
```text
Events located
in the app
```

```text
Scenarios
```

**步骤框**
```text
Execution
```

**Execution 右侧框**
```text
Sequence of
events
encountered
```

**步骤框**
```text
Detection
```

**最右侧输出框**
```text
Detected Code
Smell
```

### 两面板之间的竖向虚线箭头标签

从左到右共有三个，文字均为：
```text
implements
```

### 下面板

**标题**
```text
DynamicsLLM
```

**左侧输入框**
```text
Text based
descriptions of
code smells
```

**步骤框**
```text
Specification
```

**Specification 右侧的三个框（从上到下）**
```text
LTL properties
associated to code
smells
```

```text
Events associated to
code smells
```

```text
APK of the app
```

**步骤框**
```text
Processing
```

**Processing 右侧的三个框（从上到下）**
```text
Code smell-
related events
```

```text
Instrumented APK
```

```text
Input Generators
( Monkey/LLM-
based agents)
```

**步骤框**
```text
Execution
```

**Execution 右侧框**
```text
Execution
traces
```

**步骤框**
```text
Detection
```

**最右侧输出框**
```text
Detected Code
Smell
```

### 图注

```text
Figure 2: The different steps of the DYNAMICS Method and the DYNAMICSLLM Tool. Boxes represent steps, arrows connect the
inputs and outputs of each step, described by dotted boxes. Green dotted boxes highlight new or modified elements compared
to the DYNAMICS tool.
```

注：图注中的 `DYNAMICS` 和 `DYNAMICSLLM` 使用小型大写字形。

## 二、图的结构说明

- **整体布局**：上下排列的两个横向流程面板，各有黑色矩形外框。上面板为 **Dynamics Method**，下面板为 **DynamicsLLM**。标题位于各面板左上角，标题区域右下边缘呈折角。
- **节点样式**：
  - `Specification` 为白底黑边圆角竖框，文字竖向排布。
  - `Processing`、`Execution`、`Detection` 为蓝底白字圆角竖框。
  - 输入、输出及中间数据为浅色底、紫色虚线边框的圆角框。
  - 下面板的 `Code smell-related events` 和 `Input Generators ( Monkey/LLM-based agents)` 为浅绿色底、绿色虚线边框。

### 上面板箭头关系

- `Text based descriptions of code smells` → `Specification`。
- `Specification` 分别指向：
  - `Properties associated to code smell to satisfy`；
  - `Events associated to the code smells`。
- 属性框通过上方长折线连接到 `Detection`。
- 事件框 → `Processing`。
- `App` 通过分支折线分别连接到 `Processing` 和 `Execution`。
- `Processing` → `Events located in the app` → `Execution`。
- `Scenarios` → `Execution`。
- `Execution` → `Sequence of events encountered` → `Detection`。
- `Detection` → `Detected Code Smell`。

### 下面板箭头关系

- `Text based descriptions of code smells` → `Specification`。
- `Specification` 分别指向：
  - `LTL properties associated to code smells`；
  - `Events associated to code smells`。
- LTL 属性框通过上方长折线连接到 `Detection`。
- 事件框和 `APK of the app` 分别连接到 `Processing`。
- `Processing` 分别输出至：
  - `Code smell-related events`；
  - `Instrumented APK`。
- 上述两个框分别连接到 `Execution`。
- `Input Generators ( Monkey/LLM-based agents)` → `Execution`；同时还有一条从 `Execution` 下部向右绕行、再折回输入生成器框的反馈箭头。
- `Execution` → `Execution traces` → `Detection`。
- `Detection` → `Detected Code Smell`。

### 两面板之间的对应关系

下面板的 `Processing`、`Execution`、`Detection` 分别通过向上的竖向虚线箭头，指向上面板中同名步骤；三条箭头旁均标有 `implements`。

图中没有坐标轴、坐标刻度或独立图例。

</details>

**table-1.png**（PDF 第 8 页；图片 SHA-256 `0680feaa7efaf0f5ff2847d4ccb34f032b73b76e09d364e00f1d4f8e5575e8eb`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

### 左侧正文

```text
highest event count with fewer actions, indicating greater coverage
efficiency. Mistral-small3.1 24b also demonstrated competitive
performance, highlighting its capacity to take impactful steps early
in the execution. All of these models were able to pass our Logi-
nApp, except LLaMa3.1 8b, likely because it is not a reasoning
model. We chose the Mistral-small model because our goal was to
use an open-source LLM. Therefore, GPT-4o is included solely as a
baseline for comparison.
```

其中，`Mistral-small3.1 24b` 为粗体。

### 右侧表格标题

```text
Table 1: Recall for code smell detection
```

### 表格内容

| Code Smell | HYBRID | 100% LLM |
|---|---|---|
| DW | 1 / 8 (12%) | 2 / 8 (25%) |
| HP | 8 / 13 (61%) | 8 / 13 (61%) |
| IOD | 2 / 7 (28%) | 3 / 7 (42%) |
| NLMR | 1033 / 1057 (97%) | 1033 / 1057 (97%) |
| HMU | 154 / 210 (73%) | 155 / 210 (73%) |

注：表头 `HYBRID` 在原图中采用小型大写字母样式。

## 二、结构说明

- 图片为左右两部分布局：左侧是论文正文段落，右侧是表格。
- 右侧表格标题位于表格上方，采用粗体。
- 表格包含 **3 列**，依次为 `Code Smell`、`HYBRID` 和 `100% LLM`；表头下方有 **5 行数据**。
- 表格采用三线表形式：表格顶部、表头下方以及表格底部各有一条横线，没有竖向分隔线。
- 图中没有节点、箭头、坐标轴、坐标轴刻度或图例。

</details>

**fig-7.png**（PDF 第 8 页；图片 SHA-256 `ab0cf6c95894654ded301094d4a005700a3a306cf16ba4406ccacff08a2d29aa`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中全部可见文字与数字

### 图例
```text
Experience
cogito 14b
deepseek r1 tc 14b
llama3.1 8b
qwen3 30b
qwen2.5 14b
mistral-small3.1 24b
GPT-4o
qwen2.5 32b
```

### 坐标轴标题与刻度

纵轴标题：
```text
Number of events
```

纵轴刻度（从下到上）：
```text
0
50
100
150
200
250
```

横轴标题：
```text
Actions
```

横轴主刻度（从左到右）：
```text
10⁰
10¹
10²
```

横轴还绘有未标注数字的次刻度。

### 图注
```text
Figure 7: Number of code smell-related events covered by
each model. The dotted line indicates that the timeout was
reached for certain executions.
```

## 图的结构说明

- 图由一个折线图面板和下方的图注组成，没有节点或箭头。
- 横轴为 **Actions**，采用对数刻度；纵轴为 **Number of events**，采用线性刻度。
- 左上角有带边框的图例，标题为 **Experience**。图例中八个模型与曲线颜色对应如下：
  - **cogito 14b**：浅品红色
  - **deepseek r1 tc 14b**：蓝色
  - **llama3.1 8b**：绿色
  - **qwen3 30b**：橙色
  - **qwen2.5 14b**：紫色
  - **mistral-small3.1 24b**：黑色
  - **GPT-4o**：红色
  - **qwen2.5 32b**：青色
- 各条曲线呈阶梯式上升，部分区段为虚线。图注明确说明，虚线表示某些执行达到了超时时限。
- 图注位于面板下方，分三行排版。

</details>

**table-2.png**（PDF 第 10 页；图片 SHA-256 `ccba199c3c6388459d023afaae31a0d2b8d717cdb0bdb303004e19c9990f30f1`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、逐字转写

以下按版面顺序转写：先左栏，再右栏。保留原文中的换行断词；小型大写字体以普通字母形式呈现。

### 左栏：表格及正文

**Table 2: Code Smell-related Events contingency table between  
DynamicsLLM configurations and MonkeyRunner**

|  | In MonkeyRunner | Not in MonkeyRunner |
|---|---:|---:|
| In 100% LLM | 559 | 309 |
| Not in 100% LLM | 213 | 3356 |
| In Hybrid | 578 | 224 |
| Not in Hybrid | 194 | 3441 |

**Why does Dynamics fail to trigger certain code smell-  
related events, even after executing up to 100× and 4× more  
actions than DynamicsLLM using 100% LLM and Hybrid,  
respectively?** This is due to the core random exploration strategy,  
which struggles to reach specific activities and behaviours. In some  
cases, the order of GUI actions is crucial. For example, we created a  
toy app with two activities: the first contains a "Next" button that  
must be clicked 20 times in succession to reach the second activity,  
where the code smell resides. Even after one hour of execution,  
Dynamics failed to access this second activity.

Moreover, semantically meaningful input is essential; it is par-  
ticularly challenging—if not impossible—for random approaches  
to navigate activities such as login and registration, which require  
precise form completion. To further illustrate this limitation, we  
developed an additional mobile application containing Register,  
Login, and Home activities. Consistent with previous results, Dy-  
namics was unable to reach the Home activity, which includes a  
behavioural code smell. In contrast, in both cases, the Dynamic-  
sLLM tool configured with 100% LLM successfully triggered them.

Finally, **what are the limitations of using LLMs in dynamic  
analysis?** Based on our observations, using 100% LLM occasionally  
has difficulty achieving effective test coverage. For example, in a  
piano application with numerous colored buttons, none of the UI  
elements contained textual descriptions. In the absence of such a  
textual context, it became challenging for the model to select ap-  
propriate actions, as its decision-making relies heavily on semantic  
cues; only 10 actions were taken in 3 hours of testing.

In another case, the UI of some applications included a long  
vertical list of widgets, resulting in an overly lengthy description  
that exceeded the model’s input context limit. Consequently, the  
truncated context omitted widgets located further down the list,  
preventing the model from reasoning about those components.

Additionally, interacting with LLMs is time-consuming. Dynam-  
icsLLM fails in some complex tasks. Certain games require iden-  
tifying an object in the UI, and it is limited to only 3 attempts  
within a short time frame. Using LLMs is also resource-consuming.  
This is not a major issue, as ongoing scientific and industrial ef-  
forts are producing more efficient models with lower hardware  
requirements.

*RQ₃:* The LLM-based approach overcomes traditional  
limitations of execution trace generators by produc-  
ing semantically meaningful and logically ordered  
actions. However, its effectiveness is constrained by  
the quality and completeness of the contextual UI  
description.

### 右栏

#### 5.5　Threats to Validity

While this study provides valuable insights into the effectiveness  
of DynamicsLLM for detecting behavioural code smells, several  
threats to validity must be considered:

**Internal Validity.** The inherent randomness of LLMs and Mon-  
keyRunner can influence the results. Since multiple runs with  
different trace-generation strategies can yield varied outcomes, the  
lack of repeated experiments due to time constraints may introduce  
biases in our findings.

**External Validity.** The generalisability of our results to other  
datasets, app types, and platforms is a key concern. Although we  
evaluated DynamicsLLM on 333 apps from the F-DROID dataset,  
which provides a broad range of application types, it may not fully  
reflect the diversity of apps on platforms like the Google Play Store.

**Repeatability Validity.** A strength of this study is the repeatability  
of our results, as all tools and datasets used are open-source and  
publicly available in [5]. DynamicsLLM and Dynamics, along with  
the execution traces and results, are reproducible, allowing future  
researchers and practitioners to validate and extend our findings.

#### 6　Conclusion

In this paper, we present DynamicsLLM, a novel tool that uses LLMs  
to intelligently generate execution traces for detecting behavioural  
code smells in Android mobile applications. Our tool enhances the  
effectiveness of dynamic analysis-based methods by addressing  
issues with traditional trace generators, which typically lead to low  
coverage and a high false negative rate.

We evaluate DynamicsLLM using a set of 333 real-world mobile  
applications to compare its performance with the state-of-the-art  
Dynamics tool. Our results show that, when restricted to a fixed  
number of actions, DynamicsLLM using the 100% LLM approach  
significantly outperforms Dynamics in covering code smell–related  
events. However, when the time limit is set to one hour, our pro-  
posed Hybrid method demonstrates faster and superior coverage,  
particularly for mobile applications containing few activities, while  
achieving competitive coverage for other categories.

Additionally, our results highlighted the potential of LLM-based  
approaches, as DynamicsLLM was able to trigger 12% more code  
smell-related events than Dynamics tool, underscoring the advan-  
tages of intelligent execution trace generation. Integrating LLMs  
can be beneficial for other research challenges involving dynamic  
analysis. This includes mobile application issues such as data race  
detection, fuzz testing, and taint analysis in mobile security and  
extends to other platforms. Although LLMs remain relatively slow,  
the field is advancing rapidly, and faster models requiring fewer  
computational resources are likely to emerge soon.

In conclusion, this work presents a promising avenue for fu-  
ture research. Subsequent efforts could focus on developing faster  
LLM-based methods by integrating them with complementary ap-  
proaches. In particular, Vision-Language Models offer valuable po-  
tential for analyzing non-textual UI elements and improving the  
interpretation of visual feedback.

#### References

[1] Faridah Akinotcho, Lili Wei, and Julia Rubin. 2024. *Mobile Application Coverage:  
　　The 30% Curse and Ways Forward.* Ph. D. Dissertation. University of British  
　　Columbia.

## 二、结构说明

- 图片是学术论文的**双栏页面**，并非节点—箭头流程图。
- **左栏顶部**为 Table 2，标题分两行。表格有三列：第一列为行标签，后两列分别为“In MonkeyRunner”和“Not in MonkeyRunner”。
- 表格有四行数据，分成两组：
  - 第一组为“In 100% LLM”和“Not in 100% LLM”；
  - 第二组为“In Hybrid”和“Not in Hybrid”。
- 表格使用横线区分表头、两组数据及底部，**没有竖向分隔线**。
- **左栏表格下方**是正文，包含两处加粗的问题句；左栏底部有一段缩进的“RQ₃”总结。
- **右栏**从上到下依次为“5.5 Threats to Validity”“6 Conclusion”和“References”。有效性讨论中有三个加粗的段内标题。
- 图中**没有节点、箭头、坐标轴、坐标刻度或图例**。

</details>
