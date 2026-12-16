# 编者说明

## 版本与来源

- arXiv 页面只标注非独占分发许可，没有 CC 许可链接。
- 所收 PDF 为 Springer《Empirical Software Engineering》投稿版式（页眉「manuscript No. (will be inserted by the editor)」），无 arXiv 戳；arXiv 只有 v1（2025-04-06），备注「21 pages, 5 figures, conference paper」。作者 Hongliang Liang、Luming Yin、Guohao Wu、Yuxiang Li、Qiuping Yi、Lei Wang（北京邮电大学 TSIS Lab）。本包未与 arXiv v1 做字节比对。
- 5 张图（均为代码片段）、6 张表均已截取。原文图注写成「Fig. 1 A memory leak…」不带冒号，自动识别漏掉 Table 4；另有一处正文句子「…presented in Table 3. The “Consistency” column…」被误当成表注截了一段正文。本轮手动重裁 Table 3、Table 4（均在第 15 页），替换误裁片。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG，自动裁切合并或漏掉的本轮手动重裁（见各篇）。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 文本与读图的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：截至 2024 年 7 月 CVE 超 1,700 个、18 个项目共 70 MLoC（Table 1 合计 70,992 KLoC）、LeakGuard 129 / CSA 44 / Infer 25 / CppCheck 1、OpenSSL 1226 KLoC 26 个、MySQL 5640 KLoC 20 个、Linux 27852 KLoC 1 个、Firefox 14349 KLoC 3 个、「all of which have been confirmed by the respective developers」、Juliet 上 TP 1336 / FP 0 / FN 28 / F1 0.990 对 CSA 0.479、Infer 0.331、SVF 0.395、LLVM 20，均能在正文或 Table 1、Table 2 找到。逐格数值见读图转写。
- 精读「28 个假阴性（2%）」：28 / (1336+28) ≈ 2.05%，是精读者按 Table 2 推算，正文未直接给出该百分比。
- 精读「仅适用于 C/C++」「依赖 LLVM 20」对应论文的 scope 与实现说明；「对 Android 性能优化工作的启示」四条是精读者自己的映射，不是论文内容。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 1、3、4、5 为 OpenSSL、FFmpeg、redis 的代码片段截图，未逐字转写；代码在正文与译文中有对应文本。

**fig-2.png**（PDF 第 6 页；图片 SHA-256 `86155dcca33a66a6ae4fa972d17667598ab897c5fc8bf0b001323b1cdb13e0ef`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中全部可见文字

按从左到右、从上到下的图中位置转写（同一标签中的换行予以保留）：

| 位置 | 原文 |
|---|---|
| 左上输入 | Software<br>Project |
| 左中输入 | Cmake<br>File |
| 左下输入 | Standard<br>MAD<br>Functions |
| 第一个矩形节点 | Preprocessing |
| 第一、第二个节点之间的箭头标签 | Compilation<br>Database |
| 第二个矩形节点 | Modeling MAD<br>Functions |
| 第二、第三个节点之间的箭头标签 | Function<br>Summaries |
| 第三个矩形节点 | Identifying<br>Caller Functions |
| 第三、第四个节点之间的箭头标签 | Caller<br>Functions |
| 第四个矩形节点 | Detecting<br>Memory Leaks |
| 右侧输出 | Bug<br>Report |
| 顶部跨接箭头标签 | Function<br>Summaries |
| 底部图题 | Fig. 2 Overview of LeakGuard |

## 图的结构说明

- 这是一张单面板流程图，顶部有一条横向细线，底部为图题。
- 主流程从左向右排列四个矩形节点：
  1. **Preprocessing**
  2. **Modeling MAD Functions**
  3. **Identifying Caller Functions**
  4. **Detecting Memory Leaks**
- 左侧的 **Software Project** 和 **Cmake File** 两条输入线汇合后，以向右箭头连接 **Preprocessing**。
- **Preprocessing → Modeling MAD Functions** 的箭头标注为 **Compilation Database**。
- **Modeling MAD Functions → Identifying Caller Functions** 的箭头标注为 **Function Summaries**。
- **Identifying Caller Functions → Detecting Memory Leaks** 的箭头标注为 **Caller Functions**。
- **Detecting Memory Leaks** 向右输出至 **Bug Report**。
- 另有一条顶部跨接线，从 **Modeling MAD Functions** 顶部引出，向上、向右延伸，再以向下箭头进入 **Detecting Memory Leaks**，标注为 **Function Summaries**。
- 左下方 **Standard MAD Functions** 的输入线沿底部向右延伸，分别以向上箭头进入 **Modeling MAD Functions** 和 **Identifying Caller Functions**。
- 图中没有坐标轴、刻度、图例或代码。

</details>

**table-1.png**（PDF 第 12 页；图片 SHA-256 `a815f3071fa2bcdf8e25091f4abd182441f8ff6e4650147f1de28bcb01310a9f`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 逐字转写

**Table 1 Memory Leak bugs Detected by LeakGuard, CSA, Infer, and CppCheck**

| Software | Type | Version | KLoC | LeakGuard | CSA | Infer | CppCheck |
|---|---|---|---|---|---|---|---|
| Htop | Utils | 3.3.0 | 32 | 1 | 1 | 0 | 0 |
| Tmux | Utils | 3.4 | 70 | 10 | 1 | 2 | 0 |
| Openssl | Network | 3.3.1 | 1226 | 26 | 6 | 3 | 0 |
| FFmpeg | Video/Audio | 7.0 | 1295 | 4 | 0 | 0 | 0 |
| MySQL | Database | 8.0.39 | 5640 | 20 | 8 | 5 | 0 |
| Blender | Graphics | 3.6.9 | 6321 | 7 | 2 | 0 | 0 |
| Wine | Emulator | 9.3 | 5597 | 6 | 4 | 0 | 1 |
| FireFox | Browser | 112.0.2 | 14349 | 3 | 3 | 2 | 0 |
| nanomq | Messaging | 0.21.10 | 519 | 8 | 2 | 5 | 0 |
| vim | Editor | 9.1.0099 | 414 | 13 | 0 | 0 | 0 |
| redis | Database | 7.2.4 | 204 | 2 | 0 | 0 | 0 |
| PHP | Interpreter | 8.2.19 | 1274 | 4 | 1 | 1 | 0 |
| swoole | Network | 5.1.3 | 138 | 1 | 1 | 1 | 0 |
| icu4c | Internationalization | 75 | 988 | 12 | 8 | 3 | 0 |
| zstd | Compression | 1.5.6 | 94 | 1 | 1 | 0 | 0 |
| FreeRDP | Network | 3.6.3 | 463 | 5 | 2 | 1 | 0 |
| godot | Game Engine | 4.4 | 4516 | 5 | 4 | 2 | 0 |
| Linux Kernel | Operating System | 6.9 | 27852 | 1 | 0 | 0 | 0 |
| Total | - | - | 70992 | 129 | 44 | 25 | 1 |

### 结构说明

图中是一张独立表格，标题位于表格上方。表格共 **8 列**，包含一行表头、18 行软件数据和一行 `Total` 汇总数据。

- 前四列依次为软件名称、类型、版本和代码规模（`KLoC`）。
- 后四列依次为 `LeakGuard`、`CSA`、`Infer`、`CppCheck` 的检测数量。
- 表格无竖向分隔线；表头上方、表头下方、汇总行上方及表格底部有横线。
- 无节点、箭头、坐标轴、刻度、图例或多面板布局。

</details>

**table-2.png**（PDF 第 14 页；图片 SHA-256 `a04d9e93d70a0769cc9094dc14413619406e3962604f847afe7d735194d742a2`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 逐字转写

**表题：**  
Table 2 Testing Results of LeakGuard, CSA, Infer, and SVF on the Juliet Test Suite

| Tool | TP | FP | TN | FN | F1 Score |
|---|---|---|---|---|---|
| LeakGuard | 1336 | 0 | 1364 | 28 | 0.990 |
| CSA | 490 | 192 | 1172 | 874 | 0.479 |
| Infer | 320 | 250 | 1114 | 1044 | 0.331 |
| SVF | 520 | 750 | 614 | 844 | 0.395 |

### 结构说明

图中是一张表格，表题位于顶部，其中“Table 2”为粗体。表格共有 **6 列**，依次为 Tool、TP、FP、TN、FN、F1 Score；表头下方共有 **4 行数据**，分别对应 LeakGuard、CSA、Infer 和 SVF。

表格采用三线表形式：表头上方、表头下方及最后一行下方各有一条横线，无竖向分隔线。图中没有节点、箭头、坐标轴、图例或其他面板。

</details>

**table-3.png**（PDF 第 15 页；图片 SHA-256 `3891c6878660cf60a069d57db21df5d31fcc5cc0d106110bd2e82ca58684287c`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 全部可见文字转写

**Table 3 Comparison of Detection Capabilities Between LeakGuard and SMOKE**

| Software | Type | Version | Consistency | LeakGuard | SMOKE | Exist |
|---|---|---|---|---|---|---|
| bftpd | FTP Server | 4.6 | Yes | 1 | 1 | 1 |
| htop | Utils | 3.3.0 | No | 1 | 1 | 1 |
| Memcached | Caching System | 1.5.4 | Yes | 1 | 1 | 1 |
| caffe | Machine Learning | 1.0 | Yes | 0 | 0 | 0 |
| LAME | Audio Encoding | 3.100 | Yes | 0 | 0 | 0 |
| zlib | Compression | 1.2.13 | Yes | 0 | 0 | 0 |
| tmux | Utils | 3.4 | No | 10 | 7 | 0 |
| httpd | Web Server | 2.4.29 | Yes | 5 | 1 | 5 |
| OpenSSL | Security | 3.3.1 | No | 26 | 4 | 5 |
| FFmpeg | Video/Audio | 7.0 | No | 4 | 0 | 2 |
| Godot | Game Engine | 4.4 | No | 5 | 6 | 0 |
| MySQL | Database | 8.0.39 | No | 20 | 14 | 8 |
| Blender | Graphics | 3.6.9 | No | 7 | 6 | 3 |
| Wine | Emulator | 9.3 | No | 6 | 20 | 4 |
| FireFox | Browser | 112.0.2 | No | 3 | 66 | 0 |
| Total | - | - | - | 82 | - | 23 |

### 结构说明

- 这是一张单独的表格，标题位于表格上方，其中“Table 3”为粗体。
- 表格共 **7 列**，依次为软件名称、类型、版本、一致性，以及 LeakGuard、SMOKE、Exist 三列。
- 表头下有 **15 行软件数据**，最下方为 **Total 汇总行**。
- 表格使用横线分隔：表头上方、表头下方、汇总行上方及表格底部各有横线；没有竖向分隔线。
- 图中没有节点、箭头、坐标轴、刻度、图例或多面板布局。

</details>

**table-4.png**（PDF 第 15 页；图片 SHA-256 `dfc1cbbaab861c747a92db29ecaded139ad19c567c271c4b2100026efadbf0ae`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 全部文字转写

**Table 4** Comparison of Analysis time cost by LeakGuard, CSA, Infer, and CppCheck (seconds)

| Software | CSA | Infer | CppCheck | LeakGuard | LeakGuard-icf |
|---|---:|---:|---:|---:|---:|
| Htop | 46 | 27 | 1 | 84 | 86 |
| Tmux | 274 | 128 | 27 | 209 | 333 |
| Openssl | 437 | 836 | 10 | 1117 | 1185 |
| FFmpeg | 651 | 1416 | 147 | 946 | 1507 |
| MySQL | 65316 | 18404 | 374 | 48204 | 75015 |
| Blender | 17036 | 6838 | 70 | 24664 | 33019 |
| Wine | 1695 | 3495 | 193 | 3530 | 5092 |
| FireFox | 22286 | 14957 | 4977 | 31811 | 37678 |
| nanomq | 64 | 157 | 2 | 141 | 146 |
| vim | 205 | 14498 | 109 | 320 | 419 |
| redis | 87 | 204 | 8 | 288 | 302 |
| PHP | 601 | 559 | 86 | 680 | 928 |
| swoole | 367 | 95 | 1 | 474 | 476 |
| icu4c | 749 | 353 | 31 | 876 | 916 |
| zstd | 162 | 75 | 4 | 118 | 191 |
| FreeRDP | 250 | 588 | 5 | 224 | 356 |
| godot | 51604 | 19762 | 498 | 6691 | 109970 |
| Linux Kernel | 28963 | 3069 | 252 | 14009 | 41874 |
| Total | 190793 | 85461 | 6795 | 134386 | 309493 |
| Average | 10600 | 4748 | 378 | 7466 | 17194 |
| Speedup | 1.42 | 0.64 | 0.05 | 1.00 | 2.30 |

### 结构说明

- 图中是一张单独的表格，标题位于表格上方，编号为 **Table 4**。
- 表格共 **6 列**：首列为软件名称，后五列分别为 CSA、Infer、CppCheck、LeakGuard、LeakGuard-icf 的数值。
- 表头下方有 **18 行软件数据**，其后为 **Total、Average、Speedup** 三行汇总数据。
- 表格使用横线分隔：表头上方、表头下方、Linux Kernel 与 Total 之间，以及 Speedup 下方各有一条横线；没有竖向分隔线。
- 软件名称左对齐，数值右对齐。
- 图中没有节点、箭头、坐标轴、刻度、图例或多面板布局。

</details>

**table-5.png**（PDF 第 17 页；图片 SHA-256 `19b48c57136c113880809df3554c3b849a5a987259d5e1e385dae89209276cae`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 逐字转写

**Table 5 Comparison of Analysis Time Cost by LeakGuard for Different Stages (in seconds)**

| Software | Preprocessing | Modeling MAD Functions | Identifying Caller Functions | Detecting Memory Leaks |
|---|---:|---:|---:|---:|
| Htop | 1 | 39 | 1 | 43 |
| Tmux | 1 | 74 | 1 | 133 |
| Openssl | 29 | 455 | 2 | 631 |
| FFmpeg | 13 | 427 | 3 | 503 |
| MySQL | 411 | 2511 | 10 | 45272 |
| Blender | 665 | 3422 | 13 | 20564 |
| Wine | 581 | 1932 | 19 | 998 |
| FireFox | 1075 | 4925 | 44 | 25767 |
| nanomq | 7 | 46 | 1 | 87 |
| vim | 12 | 93 | 1 | 214 |
| redis | 106 | 57 | 1 | 124 |
| PHP | 34 | 356 | 3 | 287 |
| Swoole | 17 | 99 | 1 | 357 |
| icu4c | 68 | 236 | 1 | 571 |
| zstd | 3 | 11 | 1 | 103 |
| FreeRDP | 12 | 96 | 2 | 114 |
| Godot | 682 | 3515 | 16 | 2478 |
| Linux Kernel | 471 | 6244 | 13 | 7281 |
| Total | 4188 | 24538 | 133 | 105527 |
| Percentage (%) | 3.12% | 18.26% | 0.10% | 78.53% |

### 图表结构说明

- 这是一个单独的表格，无节点、箭头、坐标轴或图例。
- 表格标题位于顶部，其中“Table 5”为粗体。
- 表格共 **5 列**：第一列为软件名称，后四列为不同分析阶段的耗时，单位为秒。
- 表头中的后三列分两行显示，分别为：
  - `Modeling MAD` / `Functions`
  - `Identifying` / `Caller Functions`
  - `Detecting` / `Memory Leaks`
- 表体包含 **18 行软件数据**，底部另有 `Total` 和 `Percentage (%)` 两行汇总。
- 表格没有竖向分隔线；横线分别位于表头上方、表头下方、`Total` 行上方以及表格底部。

</details>

**table-6.png**（PDF 第 18 页；图片 SHA-256 `d4b055bc797fa28154d175f83e9ecc18c25560ab0cd0f2480671df56be85e402`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

**Table 6** Results of customized MAD functions and excluded functions during analysis

| Program | Allocators (LeakGuard) | Deallocators (LeakGuard) | Allocators (Goshawk) | Deallocators (Goshawk) |
|---|---:|---:|---:|---:|
| Htop | 96 | 171 | 32 | 49 |
| Tmux | 406 | 362 | 38 | 95 |
| Openssl | 1445 | 1643 | 1058 | 970 |
| vim | 701 | 835 | 93 | 129 |
| zstd | 96 | 73 | 42 | 56 |
| redis | 339 | 547 | 326 | 170 |
| Total | 3083 | 3631 | 1589 | 1469 |

## 结构说明

- 图中是一张表格，标题位于表格上方，编号为 **Table 6**。
- 表格共 **5 列**，包含一行表头、六行程序数据和一行 **Total** 汇总数据。
- 第一列是程序名称；后四列依次为 LeakGuard 的 Allocators、Deallocators，以及 Goshawk 的 Allocators、Deallocators。
- 后四列表头均分为两行：第一行为函数类别，第二行为括号中的工具名称。
- 表格使用横线分隔：表头上方、表头下方、Total 行上方及表格底部各有一条横线，无竖向分隔线。
- 图中无节点、箭头、坐标轴、刻度或图例。

</details>
