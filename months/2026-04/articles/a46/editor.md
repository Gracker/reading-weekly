# 编者说明

## 版本与来源

- arXiv 页面只标注非独占分发许可，没有 CC 许可链接。
- 所收 PDF 为 arXiv:2604.03438v1（2026-04-03，IEEE 版式），与 arXiv 最新版一致。作者 Hamid Parsazadeh、Taher A. Ghaleb、Safwat Hassan。
- 原文的表用罗马数字（TABLE I 到 VIII），图用 Fig. 1 到 4。Fig. 2、Fig. 3 的图注在抽取文本里没有位于行首，自动裁切漏掉，本包按图像框手动补裁（`images/a46-002.png`、`fig-3.png`）。表文件名按罗马数字转成阿拉伯数字（`table-1.png` = TABLE I）。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：4,518 个仓库、481（10.6%）、Kotlin/Java 13.4%（386/2,886）、C 家族 2.7%（10/365）、单一风格 95.6%（460/481）、Community 52.2%（251）、Custom 31.2%（150）、GMD 3.3%（16）、Third Party 6.7%（32）、434 个仓库中 81.6%（354）从未迁移、47/101 次 Custom→Community 迁移、76.6% 集中在 2020 到 2022、TABLE VII/VIII 的成功率与运行时间、75,053 候选仓库、12,677 个 CI 配置、21,339 个 Gradle 脚本、68 个样本 97.1%、52.7% 边界提交无法标注，均能在正文或表中找到。
- 精读「创新点 8」写「Third Party 成功率仅 32.3%（但 32.3% 是 startup failure）」：TABLE VII 中 Third Party 成功率是 **32.2%**，32.3% 是启动失败率；精读自己的表格写的就是 32.2%，正文这一句是笔误。
- 精读写 Custom「rerun 压力大（13.22% 需重新调度）」：TABLE VIII 中 13.22% 是 **Queue>0**（排队延迟大于零的运行占比），不是 rerun 比例。
- 精读写 Custom 成功率 70.3%「最高」：TABLE VII 中 Community+GMD 为 88.2%（51 次运行），精读表格已列出；「最高」只在三种主要风格之间成立。
- 「对 Android 性能优化工作的启示」一节是精读者的引申。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。Fig. 4（时间切片执行风格分布）与 TABLE II、IV、V、VI（动机标签与分布）未做读图转写，保留原图。

**fig-1.png**（PDF 第 4 页；图片 SHA-256 `a2383f712bab9e88d96526a03493687b85b568b92f6a3dd17e5f970650176cad`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

### 左侧主面板

**Identify CI/CD apps**

按从左到右的顺序，各节点文字如下：

```text
Search for Android
repos (5 Queries)
(75,053 repos)
```

```text
Filter for Apps with
Manifest & Activity
(28,250 repos)
```

```text
Filter for Real-App
(18,102 repos)
```

```text
Filter for Apps with
CI-Config Presence
(4,697 repos)
```

```text
Clone
(4,518 repos:
Workflow YMLs,
All Gradle & Build
+ Local Action &
Referenced
Scripts)
```

### 中间面板

标题：

```text
Detect Instrumentation
Testing in CI Pipeline
```

内部三个框，从上到下：

```text
Inline Commands
```

```text
Local Actions
```

```text
Referenced Scripts
```

### 右侧三个面板

上方面板：

```text
RQ1: Characterize Current
Practices
(Adopters vs Non-adopters)
```

中间面板：

```text
RQ2: Evolution
(What is the change:
patterns & state machine)
```

下方面板：

```text
RQ3: Performance
(Why they change:
Intentions & CI run metrics)
```

### 图注

```text
Fig. 1: Overview of the dataset construction and analysis pipeline.
```

## 二、图的结构说明

- 整张图是一条**从左向右展开的数据集构建与分析流程**，下方居中放置图注；没有坐标轴、坐标轴刻度或图例。
- **最左侧**为 GitHub 图标，一条折线箭头从图标下方向右连接至第一个检索节点。
- **左侧大型浅灰圆角面板**标题为“Identify CI/CD apps”。其内部横向排列五个圆角矩形节点，依次为：
  1. 检索 Android 仓库；
  2. 按 Manifest 与 Activity 筛选；
  3. 筛选 Real-App；
  4. 按 CI 配置是否存在筛选；
  5. Clone。
  
  相邻节点之间均由向右箭头连接。
- **中间浅灰圆角面板**标题为“Detect Instrumentation Testing in CI Pipeline”，由左侧 Clone 节点通过向右箭头连接。面板内部纵向排列三个小圆角矩形框：“Inline Commands”“Local Actions”“Referenced Scripts”。三个框之间没有可见箭头。
- **右侧**纵向排列三个矩形研究问题面板，分别对应 RQ1、RQ2、RQ3。各面板内部靠近左右边缘处均有竖直分隔线。中间检测面板的输出通过分支连线，分别以向右箭头指向这三个研究问题面板。

</details>

**fig-3.png**（PDF 第 7 页；图片 SHA-256 `7e569d4369164c5ca207eb35bf8e0dd4a4043f8bd3a6d8b9ba725af954e5c83c`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 可见文字转写

### 节点标签
- `Custom`
- `Community`
- `Mixed`
- `GMD`
- `ThirdParty`

### 箭头旁的标签
- `p=0.78 (n=47)`
- `p=0.09 (n=1)`
- `p=0.13 (n=8)`
- `p=0.73 (n=8)`
- `p=0.65 (n=13)`
- `p=1.00 (n=3)`
- `p=0.15 (n=3)`
- `p=0.67 (n=2)`
- `p=0.33 (n=1)`

### 图下注释
注释在图片左右边界处被裁切。以下按可见行转写，裁切处用 `[unclear]` 标记：

```text
[unclear]ig. 3: Episode-to-episode state machine of executio[unclear]
[unclear]nvironment evolution (only the top-2 outgoing transitio[unclear]
[unclear]er state are shown for readability). Edge labels: transiti[unclear]
[unclear]robability (p) and count (n).
```

## 图的结构说明

这是一个**单面板的有向状态转换图**，没有坐标轴、刻度或独立图例。

图中有五个蓝色圆形节点，带黑色边框及白色文字：
- **Custom**：左侧。
- **Community**：上方偏中。
- **Mixed**：下方偏中。
- **GMD**：右上方。
- **ThirdParty**：右下方。

节点之间通过粗细不同的黑色有向箭头连接；箭头旁标注 `p` 和 `n`：

| 起点 | 终点 | 箭头标签 |
|---|---|---|
| Custom | Community | `p=0.78 (n=47)` |
| Custom | Mixed | `p=0.09 (n=1)` |
| Mixed | Custom | `p=0.13 (n=8)` |
| Mixed | Community | `p=0.73 (n=8)` |
| Community | Mixed | `p=0.65 (n=13)` |
| GMD | Mixed | `p=1.00 (n=3)` |
| Community | ThirdParty | `p=0.15 (n=3)` |
| ThirdParty | Mixed | `p=0.67 (n=2)` |
| ThirdParty | GMD | `p=0.33 (n=1)` |

其中，**Custom 与 Mixed**之间以及 **Community 与 Mixed**之间各有两条方向相反的弧形箭头；从 **GMD 到 Mixed** 的粗斜线与从 **Community 到 ThirdParty** 的细斜线在图中央偏右处交叉。图下注释位于图的下方，共四行，部分文字被图片边界裁切。

</details>

**table-7.png**（PDF 第 9 页；图片 SHA-256 `c55e7c59a6925c501e8b289ef19d098425e4641525f9e3b45eff85fc9b8d29d8`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

```text
TABLE VII: success rate by environment style. Percentages
are computed over the run counts. “Community+GMD” is a
mixed-style label; this dataset contains no GMD-only runs.

Style             Runs    Success    Failure    Cancelled    Startup
Community       26,054      65.3%      23.4%        10.2%       0.0%
Third Party      3,100      32.2%      34.5%         0.9%      32.3%
Custom             363      70.3%      27.6%         2.2%       0.0%
Community+GMD       51      88.2%      11.8%         0.0%       0.0%

TABLE VIII: Runtime and queuing pressure by environment
style. Runtime summaries are computed over runs with non-
null duration

Style             Median     P95      P99     Queue>0    Q_med (nz)
Community          12.4m     1.6h     7.8h       4.00%          1.5h
Third Party        21.9m     2.1h     6.0h       0.65%          7.0h
Custom             23.1m     1.6h    10.3h      13.22%          3.0h
Community+GMD      13.2m    21.2m    24.4m       0.00%             –
```

注：第二张表最后一列表头中的 `med` 为下标，即 \(Q_{med}\ (nz)\)。

## 图表结构说明

- 图中为上下排列的两张表，没有节点、箭头、坐标轴或图例。
- **上表（TABLE VII）**：
  - 表题及说明位于表格上方，共三行。
  - 表格有六列：`Style`、`Runs`、`Success`、`Failure`、`Cancelled`、`Startup`。
  - 表头下方有四行数据，依次对应 `Community`、`Third Party`、`Custom`、`Community+GMD`。
- **下表（TABLE VIII）**：
  - 表题及说明位于表格上方，共三行，其中 `non-` 与下一行的 `null duration` 跨行连接。
  - 表格有六列：`Style`、`Median`、`P95`、`P99`、`Queue>0`、\(Q_{med}\ (nz)\)。
  - 同样包含上述四种环境风格的数据行。
- 两张表均采用三条横线的布局：表格顶线、表头下方分隔线及表格底线；没有竖向分隔线。第一列文字左对齐，其余列数值右对齐。

</details>

**table-3.png**（PDF 第 6 页；图片 SHA-256 `681060669776fef1e317a8187a55a261838d7cee86aded7d992b36baf8abb906`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 逐字转写

TABLE III: Distribution of execution-environment styles
among CI instrumentation-test adopters (N=481), reported as
Any-use (a repo uses the style in at least one workflow; multi-
label) and Single-style (repos using exactly one style).

| Style | Any-use | Single-style |
|---|---:|---:|
| Community | 251 (52.2%) | 232 (48.2%) |
| Custom | 150 (31.2%) | 141 (29.3%) |
| GMD | 16 ( 3.3%) | 7 ( 1.5%) |
| Third Party | 32 ( 6.7%) | 27 ( 5.6%) |
| Real Device | 2 ( 0.4%) | 2 ( 0.4%) |
| Unclassified | 51 (10.6%) | 51 (10.6%) |
| Mixed-style repos (≥2 styles) | – | 21 (4.4%) |

## 结构说明

- 图片为一张三列表格，上方是表号“TABLE III”和英文表题，表题共四行。
- 三列表头从左到右为 **Style**、**Any-use**、**Single-style**，均使用粗体。
- 主体前六行列出六种执行环境风格；第一列为名称，后两列为数量及括号中的百分比。
- 最后一行是“Mixed-style repos (≥2 styles)”，与前六行之间有一条横线。
- 表格共有四条横线：表头上方、表头下方、最后一行上方及表格底部；没有竖向分隔线。
- 图中没有节点、箭头、坐标轴或图例，也没有多面板布局。

</details>

**table-1.png**（PDF 第 3 页；图片 SHA-256 `805157b87665fde0a55d22cba662c50d6710b09abd8e487cc3ab28d2fdd518d5`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

### 表格标题与内容

```text
TABLE I: CI services and their Path (regular expression)

CI service       Path (regular expression)
GitHub Actions   r’\.github/workflows/.*\.(yml|yaml)\$’
Travis CI        r’\.travis\.yml\$’
CircleCI         r’(\.circleci/config\.yml|circle\.yml)\$’
GitLab CI        r’\.gitlab-ci\.yml\$’
Azure Pipelines  r’azure-pipelines\.yml\$’
AppVeyor         r’(\.appveyor\.yml|appveyor\.yml)\$’
Bitbucket        r’bitbucket-pipelines\.yml\$’
Bitrise          r’bitrise\.yml\$’
Bamboo           r’bamboo\.yml\$’
Codeship         r’codeship-services\.yml\$’
GoCD             r’\.gocd\.yaml\$’
Cirrus           r’\.cirrus\.yml\$’
Wercker          r’wercker\.yaml\$’
Semaphore        r’semaphore\.yml\$’
Codemagic        r’codemagic\.yaml\$’
```

### 表格下方正文

以下按图中可见换行转写，保留行末断词：

```text
Step 5: Cloning final repositories. Following prior ap-
proaches, we shallow-clone each qualifying repository at its
default branch and extract analysis artifacts. In addition to
collecting CI configuration files (hereafter, “YML files”; .yml
.yaml), we also resolve workflow-referenced artifacts that
workflows call indirectly. Concretely, when a workflow refers
to a repository script (e.g., a .sh file) or a local GitHub
Action (e.g., uses: ./...), we locate the referenced file(s)
and store them using their referenced paths. This allows
us to analyze each workflow together with the scripts/local
actions it calls when detecting instrumentation-testing sig-
nals. We also extract Gradle build scripts (*.gradle and
.gradle.kts) for analysis. This completes the pipeline
with 4,518 successful clones, yielding 12,677 CI configuration
files and 21,339 Gradle build scripts.

B. Detecting Instrumentation Testing in CI Pipeline

This section explains how we detect repositories whose CI
workflows execute Android instrumentation tests. Our focus is
CI-layer evidence: workflow YML files and the commands
they execute, including inline commands, referenced scripts,
and local actions.
```

## 二、结构说明

- **整体布局**：单栏、上下排列。上部为表格，下部为论文正文及一个小节标题。
- **表格**：
  - 标题为“TABLE I: CI services and their Path (regular expression)”。
  - 共两列，列名分别为 **CI service** 和 **Path (regular expression)**。
  - 表头下有 15 行 CI 服务及其对应的路径正则表达式。
  - 采用三线表形式：表头上方、表头下方和表格底部各有一条横线；无可见竖向分隔线。
- **正文**：
  - 首段以加粗的“Step 5: Cloning final repositories.”开头。
  - 随后是斜体小节标题“B. Detecting Instrumentation Testing in CI Pipeline”。
  - 小节标题下方有一段正文。
- 图中**没有节点、箭头、坐标轴、刻度、图例或多面板标记**。

</details>
