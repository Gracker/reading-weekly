# 编者说明

## 版本与来源

- arXiv 页面只标注非独占分发许可，没有 CC 许可链接。
- 所收 PDF 为 arXiv:2511.23213v2（2026-01-20，ACM 版式，DOI 占位 10.1145/nnnnnnn.nnnnnnn），署名 Samuele Doria、Eleonora Losiouk（帕多瓦大学）。
- arXiv 最新为 v3（2026-07-17），已改题为「GAPS: Targeted Execution of Android Apps via Static Path Reconstruction」，作者扩为 5 人（增加 Alexander Pilgun、Jordan Samhi、Jacques Klein）。本包按本地 v2 整理，标题与作者以 v2 为准；v3 未收。
- 正文没有编号的 Figure，只有 3 个代码清单（Listing 1 到 3）、4 个算法（Algorithm 1 到 4）与 1 个对比表（Table 1），均已截取。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 主数字核对：88.24% / 4.27 秒 / 57.44%（AndroTest）、278.9 秒 / 62.03% / 59.86%（Google Play Top 50）、APE 12.82% / GoalExplorer 9.69% / Guardian 17.12%、FlowDroid 58.81% / DroidReach 9.48%、56 个开源应用、FlowDroid 730GB 内存 + 24 小时仍失败、对比工具 5 分钟超时（GAPS 动态阶段 00:03:15），均能在摘要、Table 1 与 §7 找到。
- **精读「消融实验」一节无出处**：精读写「去除数据流分析后静态路径识别率从 88.24% 降至 76.47%；去除 GUI 事件解析后动态触达率从 57.44% 降至 23.71%」。全文没有消融实验章节，76.47 与 23.71 两个数字在 PDF 文本中不存在（正文出现的其他百分比为 9.3%、87.8%、81.8%、34.39%，语境不同）。读精读时请把这一条视为未核实内容；本包未改精读原件。
- 精读对 Compose 不支持、Framework 隐式边、混淆、BOOT_COMPLETED 入口等局限的转述与 §8 Limitations 一致；「对 Android 性能优化的启示」一节是精读者自己的映射，不是论文内容。
- 原文缺陷记录：ACM 引用格式行的 DOI 与文章号为占位符（nnnnnnn.nnnnnnn），是预印本版式未更新所致。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。算法 1、3、4 为伪代码，未做读图转写，保留原图与译文中的算法标题。

**table-1.png**（PDF 第 17 页；图片 SHA-256 `6520ef185415939ecf9b5d9e3e4d1de27b8d11295fda45609e366d6c93f62a6b`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

```text
Table 1. Comparison of GAPS with static and dynamic analysis tools. For static tools, the reachability refers
to the number of target methods for which a path has been statically generated. For dynamic tools, the
reachability refers to the number of target methods executed at runtime.
```

| Tool | Reachability (%) | Avg. Analysis Time |
|---|---|---|
| *Static Analysis Tools* | | |
| DroidReach | 9.48% | 23.46 seconds |
| FlowDroid | 58.81% | 35.06 seconds |
| **GAPS (static)** | **88.24%** | **4.27 seconds** |
| *Dynamic Interaction Tools* | | |
| GoalExplorer | 9.69% | 00:05:00 (Timeout) |
| APE | 12.82% | 00:05:00 (Timeout) |
| Guardian | 17.12% | 00:05:00 (Timeout) |
| **GAPS (dynamic)** | **57.44%** | **00:03:15** |

## 图表结构说明

- 这是一张表格，上方为三行英文表题及说明，下方为表格主体。
- 表格共三列，依次是工具名称（`Tool`）、可达率（`Reachability (%)`）和平均分析时间（`Avg. Analysis Time`）。
- 表格分为上下两个分组：
  - 上半部分为斜体居中的 `Static Analysis Tools`，包含三行工具数据。
  - 下半部分为斜体居中的 `Dynamic Interaction Tools`，包含四行工具数据。
- 两个分组标题均横跨三列。表头及两行 GAPS 数据使用粗体。
- 表格以水平线划分表头、分组标题和数据区域，没有竖直分隔线。
- 图中没有节点、箭头、坐标轴、刻度或图例。

</details>

**listing-1.png**（PDF 第 9 页；图片 SHA-256 `d52f0e6e4f12817b45314c7148121a9725d947131ed449c9b8f0e9fd5f0445b3`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 全部可见文字与代码

```java
class MainActivity extends AppCompatActivity {
    Button buttonMain = findViewById(button_main);

    public void onStart() {
        registerReceiver(new AccessReceiver(), new IntentFilter(``com.example.
    SET_ACCESS''));
        buttonMain.setOnClickListener((view) -> {
            Intent myIntent = new Intent(MainActivity.this, ActivityA.class);
            startActivity(myIntent);
        });
    }
}
```

图下注释：

> Listing 1. The MainActivity starts ActivityA and registers AccessReceiver.

### 图的结构说明

- 图中只有一个代码面板，没有节点图、坐标轴、刻度或图例。
- 上方代码区域为浅灰色背景，以白色水平线分隔各行；代码采用等宽字体，部分关键字及引号以粉红色显示。
- `registerReceiver` 语句在图中分为两行显示：第一行结束于 `com.example.`，下一行从 `SET_ACCESS` 开始。
- 代码中的 `->` 是监听器表达式中的箭头符号，不是连接图形节点的箭头。
- 代码面板下方居中放置编号及说明文字。其中 `MainActivity`、`ActivityA` 和 `AccessReceiver` 使用斜体。

</details>

**listing-2.png**（PDF 第 9 页；图片 SHA-256 `41e298cd4e6da81e96b748f2531cce465dfbaea62c58496adb149b8f10035a22`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 图中全部可见文字

```java
class ActivityA extends AppCompatActivity {
    Button buttonA = findViewById(button_a);
    public static boolean access = false;

    public void onStart() {
        buttonA.setOnClickListener((view) -> {
            if(access == true){
                target_method();
            }
        });
    }
}
```

图下方标题：

> Listing 2. ActivityA contains the invocation to target_method.

### 图的结构说明

- 图中只有一个代码面板，上方为 Java 代码，下方居中放置标题。
- 代码区域采用浅灰色背景，各行之间有白色横向分隔线；代码按层级缩进。
- `class`、`extends`、`public`、`static`、`boolean`、`false`、`void`、`if`、`true` 等词以粉红色显示，其余代码主要为黑色。
- 标题中的 `ActivityA` 使用斜体。
- 没有图形节点、连接箭头、坐标轴、刻度或图例；代码中的 `->` 是代码字符。

</details>

**algo-2.png**（PDF 第 13 页；图片 SHA-256 `803491da60a29eda1dd67312656236b4f291e85c4fbcd2b46c798221fcbb3241`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

```text
Algorithm 2: Partial call graph generation

Input: target_method: Target method
Output: result_paths: Set of paths inter-procedurally reconstructed

1  result_paths ← set()
2  nodes_queue ← queue()
3  nodes_queue.add(target_method)
4  seen_nodes ← set()
5  cg ← graph()
6  foreach current_node ∈ nodes_queue do
7      if current_node ∈ seen_nodes then
8          continue
9      end
10     new_nodes ← find_new_nodes(current_node)
11     current_node ← add_new_nodes(new_nodes, cg, nodes_queue)
12     seen_nodes.add(current_node)
13 end
14 result_paths ← dfs_visit(cg, target_method)
15 foreach path ∈ result_paths do
16     conditional_paths ← find_conditional_paths(path)
17     path ← merge_paths(path, conditional_paths)
18     path ← find_GUI_elements(path)
19 end
20 return result_paths
```

## 图的结构说明

- 这是一张**算法伪代码图**，采用单面板、从上到下的布局，没有坐标轴、刻度、图例或流程图节点。
- 顶部标题为“Algorithm 2: Partial call graph generation”。标题上方、标题下方以及整张算法底部各有一条横线。
- 标题下方依次列出 **Input** 和 **Output**，随后是左侧带行号的第 1—20 行伪代码。
- 代码通过缩进和竖直细线表示嵌套结构：
  - 第 6—13 行为第一个 `foreach` 循环；其循环体左侧有竖线。
  - 第 7—9 行为循环内的 `if` 条件结构；第 8 行 `continue` 进一步缩进，并有较短的竖线标示。
  - 第 15—19 行为第二个 `foreach` 循环；第 16—18 行是其循环体，左侧有竖线。
- 图中的 `←` 是代码赋值符号，`∈` 是集合成员关系符号，并非连接节点的箭头。
- `Input`、`Output`、`foreach`、`if`、`then`、`do`、`continue`、`end`、`return` 等使用粗体；部分变量使用斜体。

</details>
