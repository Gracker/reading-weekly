# 编者说明

## 版本与来源

- arXiv 页面标注 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
- 所收 PDF 为 arXiv:2604.14943v1（2026-04-16，ACM 版式），与 arXiv 最新版一致。作者 Sinan Wang、Qi Zhang、Jiacheng Li、Lili Wei、Yida Tao、Yepang Liu（SUSTech / HKUST / Maryland / McGill）。原目录 `metadata.json` 记为 EASE 2026，DOI 字段仍是占位符。
- 输入清单写 `metadata_json: false`，但原目录实际存在 `metadata.json`（2026-06-22 由补全任务写入），清单该项不准确。
- 译稿头部写「PDF 抽取页数：18」，实际 PDF 为 12 页；头部元数据与原件不符，正文翻译覆盖 12 页。
- 8 张图、6 张表均已截取。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：TXT 列表 API-level 31 类数 4742 → 3133（-33.9%）、方法 40,578 → 27,635（少 15,688）、96.1% 被标 removed 的 API 仍在源码中、9 台设备、Samsung A53 255 个非 AAL 字段 / 813 个方法、CSV 独有类 81.6% / 字段 85.6% / 方法 81.3%、AIDL 90 / Protocol Buffers 16 / C++ 9 / JDK 32 / 第三方 81、四表共有类 3,177/29,032、字段 20,331/193,357、方法 25,815/281,872、移除 1,807 类、78.1% 来自 JDK 或 org.*、CSV 方法 281K 中 784 个（0.28%）无法反射、两台 Samsung 仅 41 个共同缺失、17,759 个应用（4,046 / 12,968 / 745）、52.8% 字段 / 73.0% 方法来自共有核心 API、反射使用 89.5% / 48.3% / 39.6%，均能在正文找到。
- **精读写「覆盖 Android 8.0（API 28）到 Android 13（API 33）」有误**：正文为「Android 9 (API-level 28)」，Android 8.0 是 API 26。研究范围应为 Android 9 到 13（API 28 到 33）。
- 精读局限 1 写「未涉及 Android 15（API 34）」：Android 15 是 API 35，API 34 是 Android 14。这是精读评注中的口误，正文未提 Android 15。
- 「可执行映射」提到 PSDroid、RAPID、AppEvolve 与冷启动优化，是精读者的引申。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 1 到 5、8 为反编译代码与文件片段截图，Table 1、4、5 未逐格转写。

**fig-6.png**（PDF 第 5 页；图片 SHA-256 `8d25435223e310ec66ef59ed23de5859c98d9f091dec5439352b6f175265b7d4`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

### 页眉

```text
Towards Understanding Android APIs: Official Lists, Vendor Customizations, and Real-World Usage
EASE 2026, 9–12 June, 2026, Glasgow, Scotland, United Kingdom
```

### 左侧图中文字与标签

```text
RQ1: AAL Demographics
JAR
XML
RQ2: AAL Inconsistency
TXT
CSV
RQ3: API Existence
APK
RQ4: API Usage
```

### 图注

```text
Figure 6: Research questions of our empirical study
```

### 右侧正文

以下保留图中可见的换行与行末连字符；最后一行之后的内容已超出图片范围。

```text
The data is present in Table 2. Each row shows the name of the
release branch for the given API-level, and the numbers of three
types of APIs in the four AALs, respectively.
    Table 2 shows that the numbers of APIs are mostly increasing
during the evolution of the Android platform. For the CSV list, at
API-level 29, the number of three APIs increased by more than
double. This is because, at API-level 28, the CSV list only contained
blocked APIs under three restriction levels. However, starting from
API-level 29, this list was expanded to include all bytecode gener-
ated from the entire Android framework codebase, including public
```

## 图的结构说明

- **整体布局**：左侧为研究问题示意图，右侧为论文正文；顶部有论文标题和会议信息。示意图下方为 Figure 6 图注。
- **中央虚线框**：蓝色虚线圆角矩形内有四个卷轴状文件节点，以二行二列排列：
  - 左上：`JAR`
  - 右上：`XML`
  - 左下：`TXT`
  - 右下：`CSV`
- **框内标签**：
  - 顶部为 `RQ1: AAL Demographics`。
  - 两行节点之间为 `RQ2: AAL Inconsistency`。
- **框内箭头**：四个文件节点之间以灰色虚线双向箭头连接，包括两条水平连接、两条竖直连接及两条对角连接；部分线段被中央的 RQ2 标签遮挡。
- **左侧图标与箭头**：虚线框左侧为三个重叠的手机图标，前方手机屏幕内有 Android 机器人图形。虚线框与手机之间有一支向左的空心箭头，下方标签为 `RQ3: API Existence`。
- **右侧图标与箭头**：虚线框右侧为带 Android 图形及 `APK` 字样的文件图标。APK 图标与虚线框之间有一支向左、指向虚线框的空心箭头，下方标签为 `RQ4: API Usage`。
- 图中没有坐标轴、刻度或独立图例。

</details>

**table-2.png**（PDF 第 6 页；图片 SHA-256 `11ebb6f6d372636b1d2b1934ebee951d74afc80f7e997709860357377debf42a`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 逐字转写

**Table 2: Numbers of Java API in each AAL**

<table>
<thead>
<tr><th></th><th></th><th colspan="4">#Class</th><th colspan="4">#Field</th><th colspan="4">#Method</th></tr>
<tr><th>Branch Name</th><th>API</th><th>JAR</th><th>XML</th><th>TXT</th><th>CSV</th><th>JAR</th><th>XML</th><th>TXT</th><th>CSV</th><th>JAR</th><th>XML</th><th>TXT</th><th>CSV</th></tr>
</thead>
<tbody>
<tr><td>pie-release</td><td>28</td><td>4,332</td><td>4,332</td><td>4,330</td><td>10,465</td><td>22,395</td><td>22,395</td><td>22,389</td><td>70,742</td><td>44,014</td><td>35,144</td><td>38,772</td><td>63,361</td></tr>
<tr><td>android10-release</td><td>29</td><td>4,530</td><td>4,526</td><td>4,526</td><td>20,013</td><td>23,396</td><td>23,396</td><td>23,396</td><td>144,518↑</td><td>46,242</td><td>36,931</td><td>40,389</td><td>205,333↑</td></tr>
<tr><td>android11-release</td><td>30</td><td>4,746</td><td>4,831</td><td>4,742</td><td>22,407</td><td>25,144</td><td>25,175</td><td>25,144</td><td>155,610</td><td>48,101</td><td>38,888</td><td>41,988</td><td>228,343</td></tr>
<tr><td>android12-release</td><td>31</td><td>5,069</td><td>5,127</td><td>3,133↓</td><td>26,661</td><td>26,492</td><td>26,512</td><td>20,254↓</td><td>179,158</td><td>50,508</td><td>40,578</td><td>27,635↓</td><td>262,447</td></tr>
<tr><td>android12L-release</td><td>32</td><td>5,075</td><td>5,133</td><td>3,139</td><td>26,847</td><td>26,545</td><td>26,565</td><td>20,307</td><td>180,796</td><td>50,550</td><td>40,603</td><td>27,662</td><td>264,074</td></tr>
<tr><td>android13-release</td><td>33</td><td>5,276</td><td>5,334</td><td>3,197</td><td>28,906</td><td>27,868</td><td>27,888</td><td>20,669</td><td>193,357</td><td>52,716</td><td>42,371</td><td>28,178</td><td>281,872</td></tr>
</tbody>
</table>

The ↓ symbol indicates the number of API decreases compared to the previous API-level, while ↑ means it increases by more than twice.

## 结构说明

- 这是一张单面板表格，标题位于顶部居中。
- 表格共 **14 列、6 行数据**。前两列为 `Branch Name` 和 `API`；其余列分为 `#Class`、`#Field`、`#Method` 三组，每组均包含 `JAR`、`XML`、`TXT`、`CSV` 四列。
- 表格采用横线分隔：顶部和底部有横线，表头与数据之间有横线，三个分组标题下各有一条短横线；无竖向网格线。
- **绿色向上箭头 ↑** 出现在 `android10-release` 行的 `#Field → CSV` 和 `#Method → CSV` 数值后。
- **红色向下箭头 ↓** 出现在 `android12-release` 行三个分组的 `TXT` 数值后。
- 底部有一行英文注释，其中 ↓ 为红色，↑ 为绿色。
- 图中没有节点、连接箭头、坐标轴或坐标轴刻度；上述箭头仅为数值变化标记。

</details>

**fig-7.png**（PDF 第 6 页；图片 SHA-256 `e9987e546c35dc553f93bb5cfa73eb5064a3939acf5d19b7c519b222f4a6e172`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、可见文字逐字转写

### 左侧表格

标题：

**Table 3: Changes of API numbers in TXT lists**

表格内容（用两行表头保留原图的分组关系）：

|  | #Class |  | #Field |  | #Method |  |
|---|---:|---:|---:|---:|---:|---:|
|  | + | − | + | − | + | − |
| 28 → 29 | 196 | 0 | 1,028 | 21 | 2,009 | 392 |
| 29 → 30 | 216 | 0 | 1,756 | 8 | 1,599 | 0 |
| 30 → 31 | 198 | 1,807 | 1,150 | 6,040 | 1,335 | 15,688 |
| 31 → 32 | 6 | 0 | 53 | 0 | 27 | 0 |
| 32 → 33 | 128 | 70 | 980 | 618 | 1,085 | 569 |

### 右侧图例

从左至右：

- JAR
- XML
- TXT
- CSV

对应色块依次为紫色、蓝色、绿色、浅黄色。

### 右侧三个面板

以下按各面板内数字的大致空间位置分行转写；分行仅用于呈现位置，不代表数据分组。

#### 面板 (a)

图中数字：

```text
          62                 0
                    0
     40                           0
           20              0
 4                                  23694
                   3177
        0                      0
              0         2035
                   0
```

面板标签：

**(a) class (total=29032)**

#### 面板 (b)

图中数字：

```text
          20                 0
                    0
    321                           0
           338             0
 0                                  166148
                   20331
        0                      0
              0         6878
                   0
```

面板标签：

**(b) field (total=194036)**

#### 面板 (c)

图中数字：

```text
          374                0
                    0
      6                           0
           12              0
 936                                230117
                   25815
        7                      0
            2344        16164
                   7432
```

面板标签：

**(c) method (total=283207)**

### 右侧图题

**Figure 7: API differences between each AALs (API-level 33)**

## 二、图的结构说明

- 整张图片采用左右布局：左侧是 **Table 3**，右侧是 **Figure 7**。
- 左侧表格：
  - 最左列是 API 级别之间的变化区间，共五行，从 `28 → 29` 到 `32 → 33`。
  - 右侧分为 `#Class`、`#Field`、`#Method` 三组，每组再分为 `+` 和 `−` 两列。
  - 表格使用横线及分组表头下划线，没有竖向分隔线。
- 右侧图：
  - 顶部有一条共用图例，标识 `JAR`、`XML`、`TXT`、`CSV`。
  - 下方三个面板横向排列，依次为 `(a) class`、`(b) field`、`(c) method`。
  - 每个面板均为四个半透明彩色椭圆相互交叠构成的维恩图；不同独立区域及交集区域内标有数字。
  - 每个面板下方标注名称与 `total` 数值，整组图的标题位于底部。
- 图中没有坐标轴、坐标轴刻度或节点连接箭头；箭头仅出现在左侧表格的 API 级别变化区间中。

</details>

**table-6.png**（PDF 第 9 页；图片 SHA-256 `330a38ba1080b0c681e75ca26ad6e0e79a5c408cccc052826766a3aa84ccffba`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

### 左栏：表格

**Table 6: Android API usages in the app datasets**

<table>
<tr><th></th><th></th><th colspan="2">direct call</th><th colspan="2">extra call</th><th colspan="2">reflect call</th></tr>
<tr><th>Dataset</th><th>#APK</th><th>#API</th><th>#APK</th><th>#API</th><th>#APK</th><th>#API</th><th>#APK</th></tr>
<tr><td>F-Droid</td><td>4,046</td><td>24,973</td><td>4,046</td><td>128,233</td><td>3,332</td><td>487</td><td>1,601</td></tr>
<tr><td>Google Play</td><td>12,968</td><td>28,200</td><td>12,968</td><td>712,932</td><td>12,719</td><td>1,556</td><td>11,609</td></tr>
<tr><td>Malware</td><td>745</td><td>11,854</td><td>745</td><td>12,129</td><td>629</td><td>230</td><td>360</td></tr>
</table>

“#API” stands for all the used APIs (i.e., fields plus methods); “#APK” is the  
number of APKs that use certain calls of API.

### 左栏：表格下方正文

• **Android malware.** Malware can exhibit distinguishable API  
usages to normal apps [47]. Here we directly used the sample of  
1,238 malicious apps collected by Cao et al. [18].

For the collected apps, we discarded those that have not invoked  
Android APIs or cannot be analyzed by AAL-Analyzer (e.g., ob-  
fuscated APKs [41]). After app exclusion, 4,046 open-source apps,  
12,968 commercial apps, and 745 malicious apps remain. In total,  
17,759 real Android apps built up our experimental dataset.

*3.6.3 Result.* Table 6 shows the overall API usages, categorized

### 右栏：顶部正文

had intersections with the non-AAL APIs that were discovered on  
our experimental devices in RQ3 (Table 5). As a result, we found  
callsites of three non-AAL APIs in F-Droid apps, and 78 callsites  
in Google Play apps. For example, an open-source app, App Man-  
ager [14], utilizes the field MIUI_OP_START to check whether a file  
operation can be performed on the MIUI system.

### 右栏：上方框内文字

***Finding 10:*** Extra API calls are mostly for Support and AndroidX  
APIs. Apps from F-Droid and Google Play also contain usages of  
vendor-customized APIs.

### 右栏：两框之间正文

In our collected apps, 1,601 (39.6%) F-Droid apps contain reflec-  
tion calls. This percentage is less than that in Google Play apps  
(89.5%) and Malware (48.3%). By comparing to the CSV file, we  
found that only 12 reflection call APIs in F-Droid are public, while  
in Google Play apps and Malware, the numbers are 35 and 11, re-  
spectively. This implies that most reflection API calls in real-world  
apps are targeting non-SDK interfaces (i.e., non-public APIs).

### 右栏：下方框内文字

***Finding 11:*** Commercial apps and malware are more likely to  
use reflection calls to non-SDK interfaces than open-source apps.

## 图表结构说明

- 图片为论文页面的**双栏布局**，没有节点、箭头、坐标轴或图例。
- **左栏顶部**是 Table 6，标题位于表格上方。表格采用横线分隔，无竖向网格线。
  - 共八列：`Dataset`、一个独立的 `#APK` 列，以及三组各含 `#API`、`#APK` 两列的分组表头。
  - 三个分组依次是 `direct call`、`extra call`、`reflect call`。
  - 数据行依次为 `F-Droid`、`Google Play`、`Malware`。
  - 表格下方有两行注释。
- **左栏中下部**是正文，包括以圆点开头的 **Android malware.** 段落、数据集筛选说明，以及底部仅显示一行的 `3.6.3 Result.` 小节开头。
- **右栏**自上而下依次是正文、`Finding 10` 提示框、正文、`Finding 11` 提示框。
  - 两个提示框均为浅灰底、深灰色圆角边框。
  - `Finding 10:` 与 `Finding 11:` 使用加粗斜体。
- 图片底部截断了后续页面内容；以上仅转写当前可见文字。

</details>

**table-3.png**（PDF 第 6 页；图片 SHA-256 `91127a364c2859569bc36dc7ceeb1168b390972b34dc59ea6196e3c7094a37c8`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字转写

### 左侧表格

**Table 3: Changes of API numbers in TXT lists**

|  | #Class |  | #Field |  | #Method |  |
|---|---:|---:|---:|---:|---:|---:|
|  | + | − | + | − | + | − |
| 28 → 29 | 196 | 0 | 1,028 | 21 | 2,009 | 392 |
| 29 → 30 | 216 | 0 | 1,756 | 8 | 1,599 | 0 |
| 30 → 31 | 198 | 1,807 | 1,150 | 6,040 | 1,335 | 15,688 |
| 31 → 32 | 6 | 0 | 53 | 0 | 27 | 0 |
| 32 → 33 | 128 | 70 | 980 | 618 | 1,085 | 569 |

### 右侧图例

从左到右：

- JAR
- XML
- TXT
- CSV

对应色块依次为紫色、蓝色、绿色、黄色。

### 右侧三个维恩图

以下按各数字在图中的大致位置逐行转写；同一行从左到右排列，不表示集合归属。

#### 面板 (a)

```text
        62           0
              0
    40                    0
          20        0
4                              23694
              3177
       0                 0
          0       2035
              0
```

面板标签：

```text
(a) class (total=29032)
```

#### 面板 (b)

```text
        20           0
              0
   321                    0
         338        0
0                              166148
              20331
       0                 0
          0       6878
              0
```

面板标签：

```text
(b) field (total=194036)
```

#### 面板 (c)

```text
        374          0
              0
     6                    0
          12        0
936                            230117
              25815
       7                 0
         2344     16164
              7432
```

面板标签：

```text
(c) method (total=283207)
```

### 右侧图题

```text
Figure 7: API differences between each AALs (API-level 33)
```

## 二、结构说明

- 整张图片为**左右并列布局**：
  - 左侧是 Table 3。
  - 右侧是 Figure 7，包含顶部图例、中间三个并排的维恩图，以及底部图题。
- **表格结构**：
  - 最左列列出五组版本变化：`28 → 29` 至 `32 → 33`。
  - 右侧有三个分组表头：`#Class`、`#Field`、`#Method`。
  - 每组下各有 `+` 和 `−` 两个子列。
  - 表格以横线分隔表头与数据，没有竖向网格线。
- **维恩图结构**：
  - 三个面板从左到右分别为 `(a) class`、`(b) field`、`(c) method`。
  - 每个面板由四个半透明、相互交叠的椭圆构成，分别对应图例中的 JAR、XML、TXT、CSV。
  - 紫色椭圆主要位于左侧，蓝色椭圆偏左上，绿色椭圆偏右上，黄色椭圆偏右下。
  - 各非交叠区域和交叠区域内标注数字。
  - 图中没有坐标轴、坐标轴刻度、节点连线或方向箭头；箭头符号仅出现在左侧表格的版本变化列中。

</details>
