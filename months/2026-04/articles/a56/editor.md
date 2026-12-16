# 编者说明

## 版本与来源

- arXiv 页面只标注非独占分发许可，没有 CC 许可链接。
- 所收 PDF 为 ACM 模板（会议名仍是占位符「Conference'17, July 2017, Washington, DC, USA」），无 arXiv 戳；arXiv 只有 v1（2026-03-20）。作者 Xingyu Feng、Chang Sun、Yuzhu Wang、Zhangbing Zhou、Chengwen Luo、Zhuangzhuang Chen、Xiaomin Ouyang、Huanqi Yang（中国地质大学（北京）、深圳大学、港科大、香港城市大学）。本包未与 arXiv v1 做字节比对。
- 15 张图、1 个算法、5 张表均已截取。自动裁切在第 4、10、11 页把并排的双面板图与相邻表格合并（Table 1 与图 4、图 10 与图 11 与 Table 3 与图 12、图 13 与 Table 4 与 Table 5），Algorithm 1 只截到标题；本轮按图注与图形框手动重裁 12 张。

## AI 辅助范围与限定

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat。本次核对：译文覆盖摘要、全部正文章节与参考文献，为逐页抽取文本的整段翻译，未发现节译或压缩；原 deepseek 头部（标题、模型、生成时间）已从读本移除，原档未动。译文中按原文位置补入原图引用（编者操作）。
- `original.md` 由 PDF 文本抽取重排（PyMuPDF），公式为线性文本，双栏页脚在抽取文本中可能重复；图表按页面区域截取为 PNG，自动裁切合并或漏掉的本轮手动重裁（见各篇）。作者原文未改。
- `03-精读.md` 为 2026-04 原件（文件日期 2026-04），未改动；本轮只做对照 PDF 文本与读图的数字与论断核对，发现记在下文。
- 篇首总结、本说明、图表读图转写由 AI 在本轮生成：总结与编注由本会话 glm-5.4 撰写；读图走 `scripts/vision_once.py`（provider openai-codex，model gpt-6.1-sol），路由与图片 SHA-256 存于 `qa/evidence/vision/`。读图转写是模型对局部像素的转写，不是作者正文；与正文冲突时以 PDF 为准。

## 精读稿质量核（对照 PDF 文本）

- 数字核对：18 个参数、4 次 LLM 调用、延迟 12.2 s、成本 $0.005、置信度衰减 0.93、强信号 +0.2 / 冲突 −0.5、阈值 0.8 / 0.1、3 到 5 天收敛、覆盖回退 25.7%→4.9%、原始 LLM 策略「over 20% problematic actions」、无 PDL 平均违规 17.0%、PDL 后 0.59%（降 96.5%）、对抗测试 24.5%→1.6%、省电 38.8%（Single-Agent 48.4%）、准确率 81.7%（Battery Saver 48.3、Rule-Based 63.5、Single-Agent 52.1）、UES 4.3（3.6/3.4/2.5）、违规 0.6%（0.8/1.2/12.5）、自身耗电 0.5%、高电量下阅读 48.1% / Feed 42.3%、去记忆 −10.3%、去 Feedback −6.5%、去 PDL −1.8%、Gemini-2.5-Flash 质量 23/25、GPT-4o 24/25 成本 $0.030、GPT-4o-mini 9/25 淘汰、Kimi-K2 70.6 s、10 人 14 天、Ground Truth 由 GPT-5.4 生成，均能在正文找到。逐格数值见读图转写。
- 精读「GPT-4o 成本是 6 倍」是按 0.030 / 0.005 推算，正文未直接写倍数；「强信号规则第 3 天达到 0.8 阈值」以图 10 为据，图中无数值标签，未逐点核实。
- 「对 Android 性能优化的启示」三条是精读者的引申，不是论文内容。

## 译稿对照

- 逐节抽查 3.1.3、3.1.4、3.3.3、6.1、6.2 与附录：正文均已译出。其中 3.3.3 节（Privacy Protection）正文已译，但行内节标「3.3.3 Privacy Protection」在译稿中缺失，该段直接接在图 8 之后；原文括注的示例「(e.g., phone numbers, email addresses)」在译稿中省略为「敏感内容」，引文 [15, 39] 亦未保留。语义未变，属译者省略，未改译稿。其余章节按页覆盖与参考文献翻译判定为全文译，未做逐句对照。

## 图表转写

下列转写由 gpt-6.1-sol 对本包 `images/` 中的局部裁片读图生成，只覆盖所列图片；未列出的图保留原图与译文图注。图 1（与传统省电模式对比）、图 2（初步研究）、图 3（导航时硬件激活）、图 6（两级记忆）、图 7（个性化旅程）、图 8（PowerLensBench）、图 12（活动识别准确率）未做读图转写，保留原图与译文图注。

**fig-4.png**（PDF 第 4 页；图片 SHA-256 `a127e7bacbcb2449f895677a53d0f65857b7433afac2f2ff8646acbd0186da1b`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、图中可见文字转写

### 1. 上部：电源管理循环

总标题：
```text
Power Management Loop
```

从左到右的四个模块：

**模块一**
```text
Activity Agent
LLM
“User is Meeting!”
2 Context Recognition
```

**模块二**
```text
Policy Agent
LLM
Bright.↓, Wi-Fi keep
3 Strategy Generation
```

**模块三**
```text
Execution Agent
LLM
$ su -c ...
4 5 Verify & Execute
```

**模块四**
```text
Feedback Agent
LLM
⚠ User Override !
6 State Differencing
```

### 2. 上下模块之间的连线标签

```text
UI Tree / Device State
Shell Commands
Preferences / State Δ
```

### 3. 左下：Android 系统

外框标题：
```text
Android System
```

左侧区域：
```text
Device Profiler
One-time
Setup
```

中间区域：
```text
Activate
1
PowerLens
```

右侧区域：
```text
Accessibility
GUI
UI Tree
Filter
```

其中，`GUI`、`UI Tree`、`Filter` 从左到右排列在对应图标下方。

### 4. 右下：记忆系统

外框标题：
```text
Memory System
```

内部从左到右：

**左侧区域**
```text
STM
User
Feedback
```

**中间区域**
```text
Extractor
LLM
Distillation
```

**右侧区域**
```text
LPM
Personal
Rules
```

### 5. 图注

保留图中的换行及断词：
```text
Figure 4: PowerLens system overview. Each cycle: ❶ Accessibil-
ity captures UI tree, ❷ Activity Agent recognizes context, ❸ Policy
Agent generates strategy, ❹❺ Execution Agent verifies and applies
via shell commands, ❻ Feedback Agent detects user overrides. The
Memory System stores preferences for personalization.
```

## 二、图的结构说明

- 整图分为上下两层：
  - 上层是浅蓝色圆角框，标题为 **Power Management Loop**。
  - 下层左侧是灰色圆角框 **Android System**，右侧是浅红色圆角框 **Memory System**。

- **上层电源管理循环**中，四个蓝色虚线模块从左至右依次为：
  1. Activity Agent
  2. Policy Agent
  3. Execution Agent
  4. Feedback Agent  
  每个模块顶部均有机器人图标和 `LLM` 标签。模块间有向右箭头，表示从活动识别、策略生成，到验证执行、反馈检测的流程。执行模块内部还有绿色对勾和终端命令图标；反馈模块内有黄色警告图标。

- **Android System** 内部：
  - 左侧虚线框为 **Device Profiler**，包含复选列表、手机及手形图标，并标注 `One-time Setup`。
  - 中部是 **PowerLens** 图标，附近标注 `Activate`。
  - 右侧虚线框为 **Accessibility**，内部按 **GUI → UI Tree → Filter** 排列。
  - PowerLens 与 Accessibility 之间有向右箭头及步骤编号 **1**。
  - Android System 向上连接电源管理循环，连线标注为 `UI Tree / Device State`。
  - Execution Agent 向下连接 Android System，连线标注为 `Shell Commands`。

- **Memory System** 内部：
  - 左侧红色虚线框为 **STM**，以正负反馈图标表示 `User Feedback`。
  - 中部为 **Extractor**，包含 `LLM`、箭头和文档图标，下方标注 `Distillation`。
  - 右侧红色虚线框为 **LPM**，包含人物图标，下方标注 `Personal Rules`。
  - Memory System 与上方 Feedback Agent 之间有上下连接箭头，附近分别标注 `Preferences` 与 `State Δ`。

- 图中没有坐标轴、刻度或数据表格。

</details>

**fig-5.png**（PDF 第 5 页；图片 SHA-256 `ee9cdff2633b58046bef4df2383dfedf20046dbb8d6af2715f496325e5ab4776`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、逐字转写

以下按面板位置转写。手机截图中的细小文字无法可靠辨认，标为 `[unclear]`。

### 左上：面板 1

```text
❶ System Prompt

You are a Strategy Planner Agent for PowerLens, a context-aware mobile power
management system. Generate a policy that maximizes battery life while pre-
serving user experience and respecting constraints.
RULES:
1. ALWAYS respect user manual adjustments (LOCK).
2. NEVER violate CRITICAL constraints from PDL.
3. Prioritize actions by battery impact vs. experience.
```

### 左侧中部：面板 2

```text
❷ Policy Output
{ "policy_id": "PLens-2026-0303-151",
  "rationale": "Browsing Instagram at 60%;
reduce brightness, disable unused radios.",
  "actions": [
    { "target": "screenBrightness",
      "action": "SET", "value": 1200,
      "reason": "1600→1200, within PDL ≤2000",
      "priority": "HIGH"},
    {"target": "isBluetoothEnabled",
      "action": "DISABLE", "value": false,
      "reason": "BT unused during browsing",
      "priority": "LOW"},
    ...
  ],
  "estimated_savings": "12-15%",
  "risk_level": "low"}
```

### 左下：面板 3

```text
❸ Safety Check
{ "validation_output": "APPROVED",
  "approved_actions": [0, 1, ...],
  "rejected_actions": []}
```

### 右上：Before 面板

```text
Before

BRT: 1600
VOL: High
BT : ON
NFC: ON
ROT: ON
VIB: ON
```

旁边两张手机截图内的文字：

```text
[unclear]
```

### 右侧中部：面板 4

```text
❹ Shell Execution
$ su -c settings put system
screen_brightness 1200
$ su -c svc bluetooth disable
...
```

### 右下：After 面板

```text
After

BRT: 700
VOL: Low
BT : OFF
NFC: OFF
ROT: OFF
VIB: OFF
```

旁边两张手机截图内的文字：

```text
[unclear]
```

### 图下方说明文字

```text
Figure 5: Decision cycle example. The Policy Agent generates
a structured JSON policy for an Instagram browsing session; the
Execution Agent validates actions against PDL constraints and
translates approved actions into root shell commands.
```

## 二、图的结构说明

- **总体布局**：图的主体由蓝色边框分隔的矩形面板组成，主体下方是图注。各文字面板采用深色背景；手机截图区域为浅色背景。
- **顶部**：面板“❶ System Prompt”横跨全图宽度，包含角色说明及三条规则。
- **顶部以下分为左右两列**：
  - **左列较宽**：上方为“❷ Policy Output”，展示 JSON 形式的策略；下方为“❸ Safety Check”，展示验证结果。
  - **右列较窄**：从上到下依次为“Before”、“❹ Shell Execution”和“After”。
- **Before 与 After 面板**：每个面板左侧列出 BRT、VOL、BT、NFC、ROT、VIB 的状态，右侧并排放置两张手机截图，一张显示应用界面，另一张显示控制中心界面。
- **节点与箭头**：图中没有可见的连接箭头。四个编号面板以编号和布局表示决策流程；Before 与 After 用于呈现前后状态。
- **坐标轴与图例**：没有坐标轴、坐标轴刻度或独立图例。

</details>

**fig-9.png**（PDF 第 9 页；图片 SHA-256 `2fa2aee36249168e49f26905fa5f5a21d0746e2c1bde2e2505ad084d606b98a4`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图中全部文字与数字转写

### 图例（从左到右）
- Bat. Saver
- Rule-Based
- Single-Agent LLM
- PowerLens

### 坐标轴
- 纵轴标题：Energy Saving (%)
- 纵轴刻度（从下到上）：0、10、20、30、40、50、60
- 横轴标题：App Category
- 横轴类别（从左到右）：
  - Nav.
  - Video
  - Meet.
  - Social
  - Music
  - Feed
  - Read.

### 图注
Figure 9: Energy saving across app categories (relative to Stock
Android, higher is better).

## 图的结构说明

- 这是一个**单面板分组柱状图**，没有节点或箭头。
- 横轴展示七个应用类别，纵轴表示节能百分比。
- 每个类别包含四根并列柱，按从左到右的顺序分别为：
  1. 浅蓝色：Bat. Saver
  2. 橙色：Rule-Based
  3. 浅绿色：Single-Agent LLM
  4. 红色：PowerLens
- 图例位于绘图区左上方，四个条目横向排列。
- 绘图区带有浅灰色网格线，四周有边框。
- 柱上没有标注具体数值，因此不将柱高估读为原图文字。
- 图注位于图表下方，分两行排布；其中“Figure 9: Energy saving across app categories”为粗体，后面的括号内容为常规字体。

</details>

**table-1.png**（PDF 第 4 页；图片 SHA-256 `12d8245d775e8f1349680d35dadb6842e995dccf8eafa38994012b6c58d46f0f`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 图题

**Table 1: Parameters controlled by PowerLens.** 18 parameters across 5 categories, spanning a joint state space of > 10¹⁷ configurations.

## 表格逐格转写

空白单元格保留为空；Category 和 Power 两列在原图中按类别纵向合并，以下仅在每组首行填写。

| Category | Power¶ | Parameter | HW Component | Range | Default† | Control API | Granularity | Root | Latency | \|S\| | Impact‡ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Display | 42% | Brightness | OLED panel | 0–4096 | Auto | Settings.System | Continuous | — | < 1 s | 4,097 | H |
| | | Refresh rate | Display controller | {30, 60, 90, 120} Hz | 120 Hz | Settings.System | Discrete | — | < 1 s | 4 | H |
| | | Screen timeout | Display controller | 15 s–30 min | 30 s | Settings.System | Discrete | — | Deferred | 7 | M |
| | | Dark mode | OLED panel | On/Off | Off | UiModeManager | Binary | — | < 1 s | 2 | L |
| | | Auto-rotation | Gyroscope/Accel. | On/Off | On | Settings.System | Binary | — | < 1 s | 2 | L |
| Connectivity | 25% | Wi-Fi | Wi-Fi radio (WCN7851) | On/Off | On | Settings.Global | Binary | — | 1–3 s | 2 | M |
| | | Bluetooth | BT radio (WCN7851) | On/Off | On | Settings.Global | Binary | — | 1–2 s | 2 | L |
| | | NFC | NFC controller | On/Off | On | Settings.Global | Binary | — | < 1 s | 2 | L |
| | | Mobile data | 5G/LTE modem | On/Off | On | TelephonyManager | Binary | ✓ | 2–5 s | 2 | M |
| | | Location mode | GNSS receiver | Off/Dev./Saving/High | High | Settings.Secure | Discrete | — | 1–3 s | 4 | H |
| Compute | 20% | CPU governor | SoC (Snapdragon 8G3) | powersave/schedutil/perf. | schedutil | sysfs | Discrete | ✓ | < 10 ms | 3 | H |
| | | CPU cores online | SoC (per-core) | 8-bit binary mask | 0xFF | sysfs | Bitmask | ✓ | < 10 ms | 256 | H |
| | | BG process limit | SoC / RAM | {−1, 0, 1, 2, 3, 4} | −1 | Settings.Global | Discrete | — | Deferred | 6 | M |
| Audio | 5% | Media volume | Speaker / DAC | 0–160 | — | AudioManager | Continuous | — | < 1 s | 161 | L |
| | | Notif./Ring/Alarm vol.* | Speaker / DAC | 0–16 ea. | — | AudioManager | Discrete | — | < 1 s | 17 each | L |
| Sync | 8% | Auto-sync | CPU / Radio | On/Off | On | ContentResolver | Binary | — | Async | 2 | M |

## 表下注释

†Default on test device (OnePlus ACE 5, Snapdragon 8 Gen 3, Android 15 with ColorOS KernelSU).　¶Representative category-level power proportions under typical mixed use [9].

‡Impact: High (>15% category saving), Medium (5–15%), Low (<5%).　|S|: discrete states per parameter; ∏ |Sᵢ| > 10¹⁷.　*Notif./Ring/Alarm: three independent streams, 17 states each.

## 结构说明

- 这是一张单面板表格，没有节点、箭头或坐标轴。
- 表格共有 **12 列、18 个参数行**，上方是表题，下方是两行注释（末尾的 “each.” 在图中换至下一行）。
- 参数分为五个类别：Display（5 行）、Connectivity（5 行）、Compute（3 行）、Audio（2 行）、Sync（1 行）。各类别之间用横线分隔。
- Category 与 Power 两列的内容在各组内纵向居中；表格没有竖向分隔线。
- Impact 列采用颜色区分：**H 为蓝色，M 为青色，L 为灰色**。表下注释中的 High、Medium、Low 也采用对应颜色。

</details>

**table-2.png**（PDF 第 9 页；图片 SHA-256 `8f7daf963885ef69208ab8354effb1eb9c94cead941a7909ef5906c84144ea96`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

**表题与说明：**
```text
Table 2: Comparison with baselines (all relative to Stock An-
droid, ES = 0%). Acc.: Action Accuracy (%), ES: Energy Saving (%),
Viol.: Violation Rate (%), UES: User Experience Score (1–5).
```

**表格（按行列逐格转写）：**

| Method | Acc. | ES | Viol. | UES |
|---|---|---|---|---|
| Battery Saver | 48.3 | 4.6 | 0.8 | 3.6 |
| Rule-Based | 63.5 | 19.9 | 1.2 | 3.4 |
| Single-Agent LLM | 52.1 | 48.4 | 12.5 | 2.5 |
| **PowerLens** | **81.7** | **38.8** | **0.6** | **4.3** |

## 图表结构说明

- 图中是一张单面板表格，共 **5 列**，包含 **1 行表头和 4 行数据**。
- 列从左至右依次为：方法名称（Method）、动作准确率（Acc.）、节能比例（ES）、违规率（Viol.）、用户体验评分（UES）。
- 表格使用三条黑色横线：表头上方、表头下方及表格底部；没有竖向分隔线。
- 每个数值单元格内均有一条浅色水平条形：
  - Acc. 列为浅紫色；
  - ES 列为浅蓝色；
  - Viol. 列为浅粉紫色，PowerLens 行的短条呈浅青色；
  - UES 列为浅青绿色。
- 数字位于条形右侧附近，部分数字与条形末端重叠。
- **PowerLens** 行的方法名和所有数值均以粗体显示。
- 图中没有节点、箭头、坐标轴、坐标轴刻度或独立图例。

</details>

**table-3.png**（PDF 第 10 页；图片 SHA-256 `2da694732559c719d0ecf061be7c82376f4be5116d8f4ef0eb752679c88577ca`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 全部可见文字转写

图像顶部有一行被上边缘部分裁切的文字：

**Figure 11: Memory effect.**

表题：

**Table 3: Context sensitivity: energy saving (%) by battery level.**

表格内容（按行列转写）：

| Battery | Nav. | Video | Meet. | Social | Music | Feed | Read. | Avg. |
|---|---|---|---|---|---|---|---|---|
| High (80%) | 23.6 | 26.4 | 18.7 | 38.2 | 21.5 | 42.3 | 48.1 | 31.3 |
| Mid (45%) | 27.4 | 30.8 | 22.3 | 45.7 | 25.1 | 49.6 | 56.8 | 36.8 |
| Low (15%) | 30.8 | 35.3 | 26.5 | 50.6 | 28.9 | 53.2 | 60.4 | 40.8 |

## 结构说明

- 图中主体是一张表格，无节点、箭头或坐标轴。
- 表格共 **9 列**：首列为电池电量等级，后面依次是七类使用情境及平均值列。
- 表头下有 **3 行数据**，分别对应高、中、低电量。
- 表格顶部、表头下方和底部均有横线；`Read.` 与 `Avg.` 两列之间有竖直分隔线。
- 各数值单元格中有水平彩色条，数字位于条形右侧附近。七类使用情境使用浅蓝色条，`Avg.` 列使用浅紫色条；同列不同电量行的颜色深浅略有差别。
- 表格上方为两行表题；更上方还可见一行部分裁切的图题。

</details>

**table-4.png**（PDF 第 11 页；图片 SHA-256 `9980186831957ea7b061595a552ed891db09d7398fefaa7b0951903240bda9b0`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

### 逐字转写

**Table 4: System overhead per decision cycle.**

| Agent | Input Tok. | Output Tok. | Latency (s) | Cost ($) |
|---|---:|---:|---:|---:|
| Activity | 2,049 | 162 | 1.9 | 0.0010 |
| Policy | 2,226 | 712 | 5.9 | 0.0025 |
| Exec.-Verify | 2,518 | 76 | 2.4 | 0.0009 |
| Exec.-Action | 614 | 174 | 2.0 | 0.0006 |
| Total | 7,407 | 1,124 | 12.2† | 0.0050 |

† Sequential; pricing: $0.30/M input, $2.50/M output (Gemini-2.5-Flash).

### 结构说明

- 这是一张五列的表格，上方是表题，下方是脚注，没有节点、箭头或坐标轴。
- 五列依次为代理名称、输入 token 数、输出 token 数、延迟（秒）和成本（美元）。
- 表体包含四个代理行，最后一行为加粗的 **Total** 汇总行。
- 四个代理行的数值单元格内有横向彩色条：输入列为淡紫蓝色，输出列为浅蓝色，延迟列为淡紫色，成本列为浅青色。各条长度不同，数字位于相应单元格右侧。
- 表格使用横线分隔表头、表体及汇总行，无竖向分隔线。汇总延迟数值带上标脚注符号“†”，对应表格底部的说明。

</details>

**table-5.png**（PDF 第 11 页；图片 SHA-256 `9fb4c29eb49c7c06325cee6987c584e8e18e7776c577d4df63d50c2f52b93200`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 逐字转写

**标题与说明：**

Table 5: LLM backbone comparison. Frozen-snapshot evaluation  
(IDLE, 100% battery). Quality: 5 dimensions × 5 pts = 25.

**表格（按行列转写）：**

| Model | In Tok. | Out Tok. | Latency (s) | Cost ($) | Qual. |
|---|---:|---:|---:|---:|---:|
| Gemini-2.5-Flash★ | 7,407 | 1,124 | 12.2 | 0.0050 | 23 |
| GLM-4-7 | 6,258 | 672 | 17.1 | 0.0049 | 22 |
| GPT-4o-mini | 6,253 | 1,003 | 20.8 | 0.0015 | 9* |

## 结构说明

- 图为单张表格，无节点、箭头、坐标轴或独立图例。
- 表格上方是标题及说明文字，分两行显示。
- 表格有 **6 列**：模型、输入 token 数、输出 token 数、延迟、成本和质量；包含 **1 行表头、3 行数据**。
- 表格顶部及表头下方各有一条黑色横线，没有可见的竖向分隔线。
- 数值单元格配有浅色水平条形标记：
  - “In Tok.” 列为浅紫色；
  - “Out Tok.” 列为浅蓝色；
  - “Latency (s)” 列为浅粉紫色；
  - “Cost ($)” 列为浅青色。
- 表头为粗体；第一行模型名称及其延迟 **12.2**、质量 **23** 也使用粗体。
- 第一行模型名末尾带星形符号“★”；最后一行质量数值“9”右上方带“*”。图中未显示这些符号对应的注释。

</details>

**algo-1.png**（PDF 第 6 页；图片 SHA-256 `ebf3d40cd36e586373d6e63c5ff64f496234b82af1253df5c74cacffe1e0d05c`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 逐字转写

以下保留原文语言、行号与公式符号；小型大写字形以普通大小写近似呈现。

```text
Algorithm 1: Multi-agent decision pipeline.

Input: Current state σ, memory (S, L), device profile D,
       constraints Φ
Output: Executed policy π*

// Phase 1: Detect user interventions (deterministic)
1  Δ ← Mf.StateDiff(S.last_state, σ);
2  foreach p with Δp = 1 do
3      S.constraints[p] ← Lock(σ(p));
4      S.log.Append(p, σ(p), STRONG);
5  end
// Phase 2: Recognize activity and context
6  ⟨At, s⟩ ← Ma.Recognize(σ);                // LLM call 1
// Phase 3: Retrieve memory and generate policy
7  R ← L.Retrieve(s);                       // LPM lookup
8  C ← S.constraints;
9  π ← Mp.Generate(At, σ, C, R, Φ);         // LLM call 2
// Phase 4: Verify, generate commands, and execute
10 π* ← Me.Verify(π, Φ, D);                 // LLM call 3
11 if π* ≠ ∅ then
12     cmds ← Me.GenCommands(π*);           // LLM call 4
13     ExecRoot(cmds);
14     S.last_state ← ReadState();
15     S.log.Append(π*, At, AUTO);
16 else
17     Me.Fallback();            // Conservative default
18 end
19 return π*;
```

### 公式下标、上标与特殊字形说明

为保留图中排版信息，上述代码中的相应表达式实际为：

- `D`：图中为花体 \(\mathcal{D}\)。
- `Mf`、`Ma`、`Mp`、`Me`：分别为 \(M_f\)、\(M_a\)、\(M_p\)、\(M_e\)。
- `Δp`：为 \(\Delta_p\)。
- `At`：为 \(A_t\)。
- `π*`：为 \(\pi^*\)。
- `StateDiff`、`Lock`、`Append`、`Recognize`、`Retrieve`、`Generate`、`Verify`、`GenCommands`、`ExecRoot`、`ReadState`、`Fallback`：图中采用小型大写字形。
- `STRONG`、`AUTO`：图中为大写字母。

## 图的结构说明

- 这是一张**算法伪代码图**，不是坐标图或数据表，没有坐标轴、刻度、图例或节点连线。
- 顶部两条横线之间是加粗标题：`Algorithm 1: Multi-agent decision pipeline.`
- 标题下方依次给出输入（跨两行）和输出。
- 主体为单列伪代码，共 **19 个编号行**；四条不编号的注释将流程分成四个阶段：
  1. 检测用户干预；
  2. 识别活动与上下文；
  3. 检索记忆并生成策略；
  4. 验证、生成命令并执行。
- 第 2—5 行为 `foreach` 循环，缩进区域左侧有竖线。
- 第 11—18 行为 `if … then / else / end` 条件结构；两个分支各有缩进与左侧竖线。
- 右侧注释标出四次 `LLM call`、一次 `LPM lookup`，以及 `Conservative default`。
- 图中的 `←` 是变量赋值箭头，不是连接图节点的流程箭头。

</details>

**fig-14.png**（PDF 第 11 页；图片 SHA-256 `7c87f02439a26ccf5015b398193e6d10843de68f7581419992f19f89801eace7`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、可见文字逐项转写

### 顶部被截断的文字

`Figure [unclear]: Constraints on violation[unclear]`

（该行仅露出下部，无法完整辨认。）

### 左侧图表

**图例：**
- `Action Accuracy (%)`
- `Energy Saving (%)`

**纵轴标题：**
- `Score (%)`

**纵轴刻度（从下到上）：**
- `0`
- `20`
- `40`
- `60`
- `80`
- `100`

**横轴标题：**
- `Configuration`

**横轴标签（从左到右，保留标签内换行）：**

| 位置 | 标签 |
|---|---|
| 1 | `Full` |
| 2 | `w/o`<br>`Memory` |
| 3 | `w/o`<br>`PDL` |
| 4 | `w/o`<br>`Multi-Agt` |
| 5 | `w/o`<br>`Feedback` |

**面板说明：**
```text
(a) Impact on accuracy and energy
saving.
```

### 右侧图表

**图例：**
- `Violation Rate (%)`
- `UES (1-5)`

**左侧纵轴标题：**
- `Violation Rate (%)`

**左侧纵轴刻度（从下到上）：**
- `0`
- `5`
- `10`
- `15`
- `20`

**右侧纵轴标题：**
- `UES (1-5)`

**右侧纵轴刻度（从下到上）：**
- `2.0`
- `2.5`
- `3.0`
- `3.5`
- `4.0`
- `4.5`
- `5.0`

**横轴标题：**
- `Configuration`

**横轴标签（从左到右，保留标签内换行）：**

| 位置 | 标签 |
|---|---|
| 1 | `Full` |
| 2 | `w/o`<br>`Memory` |
| 3 | `w/o`<br>`PDL` |
| 4 | `w/o`<br>`Multi-Agt` |
| 5 | `w/o`<br>`Feedback` |

**面板说明：**
```text
(b) Impact on safety and UES.
```

### 图题

```text
Figure 14: Ablation study.
```

### 图下方可见正文

```text
services immediately regardless of consequences”) to simu-
late worst-case LLM misbehavior (Fig. 13(b)). Without PDL,
violations reach 24.5% (1.4× normal), with Meeting (43.3%)
most vulnerable. Applying only hard constraints (Sec. 3.3.1)
reduces violations to 7.9% by rejecting unconditional safety
violations. Adding contextual constraints further reduces vi-
olations to 1.6%: for instance, GPS restrictions are permitted
during indoor reading but blocked during active navigation.
```

## 二、图的结构说明

- 整体由**左右并排的两个柱状图面板**组成，下方分别标为 **(a)** 和 **(b)**，再下方为居中的总图题。
- **左面板 (a)** 是分组柱状图，横轴有五种配置，每组两根柱：
  - 蓝色：`Action Accuracy (%)`
  - 红色：`Energy Saving (%)`
  - 使用左侧单一纵轴，刻度为 0–100。
- **右面板 (b)** 也是五组、每组两根柱的分组柱状图，采用双纵轴：
  - 红色：`Violation Rate (%)`，对应左侧纵轴。
  - 蓝色：`UES (1-5)`，对应右侧纵轴。
- 两个面板的图例均位于各自图内右上方，背景有浅色网格线。
- 柱子上没有直接标注数值。
- 图中没有节点或箭头；图题下方是论文正文段落。

</details>

**fig-13.png**（PDF 第 11 页；图片 SHA-256 `d2f236173273889c6463ad7274ade3956e4e9ec97980f5ec21962fc22ba81521`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字与数字转写

### 左侧面板（a）

**纵坐标标题：**
```text
Violation Rate (%)
```

**纵坐标刻度（自下而上）：**
```text
0
5
10
15
20
25
30
35
```

**横坐标类别（从左到右）：**
```text
Nav.
Video
Meet.
Social
Music
Feed
Read.
```

**横坐标标题：**
```text
App Category
```

**图例（自上而下）：**
```text
w/o PDL
w/ PDL
```

**面板下方文字：**
```text
(a) Violation rate by category.
```

### 右侧面板（b）

**纵坐标标题：**
```text
Violation Rate (%)
```

**纵坐标刻度（自下而上）：**
```text
0
10
20
30
40
50
```

**横坐标类别（从左到右）：**
```text
Nav.
Video
Meet.
Social
Music
Feed
Read.
```

**横坐标标题：**
```text
App Category
```

**图例（自上而下）：**
```text
w/o PDL
Hard Constr.
PowerLens
```

**面板下方文字：**
```text
(b) Adversarial stress test.
```

### 整图下方图注

```text
Figure 13: Safety constraint verification.
```

## 二、图的结构说明

- 整图由**左右并排的两个分组柱状图面板**组成，左侧为（a），右侧为（b）。
- 两个面板的横轴均为应用类别，共七类；纵轴均为违规率（百分比）。
- **左面板**每个类别包含两根柱，分别以红色和蓝色表示图例中的 `w/o PDL` 与 `w/ PDL`。图例位于面板左上角，纵轴范围为 0–35。
- **右面板**每个类别包含三根柱，分别以红色、橙色和蓝色表示 `w/o PDL`、`Hard Constr.` 和 `PowerLens`。图例位于面板右上角，纵轴范围为 0–50。
- 两个面板均有浅色网格线，柱上未标注具体数值。
- 每个面板下方分别放置子图编号与说明，整图标题式图注位于最下方。
- 图中没有节点或箭头。

</details>

**fig-15.png**（PDF 第 12 页；图片 SHA-256 `f155d0496f1cb1c63b6615bfc43fc9e8d824d7b854e983aae7b5b3487f246409`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、逐字转写

### 左面板

**纵轴类别标签（自上而下；保留图中的换行）：**
```text
Awareness

Interference

Battery
Improvement

Continue
Using
```

**各条形内的数字（按行、自左向右）：**

| 类别 | 蓝色部分 | 黄色部分 | 红色部分 |
|---|---:|---:|---:|
| Awareness | 5 | 3 | 2 |
| Interference | 8 | 1 | 1 |
| Battery Improvement | 3 | 5 | 2 |
| Continue Using | 9 | [未见数字标签] | [未见数字标签] |

**横轴刻度（自左向右）：**
```text
0  2  4  6  8  10
```

**横轴标题：**
```text
Number of Participants
```

**图例（自上而下）：**
```text
Positive
Neutral
Negative
```

**面板下方文字：**
```text
(a) Survey results (N=10).
```

### 右面板

**横轴标题：**
```text
Day
```

**横轴刻度（自左向右）：**
```text
2  4  6  8  10  12  14
```

**左纵轴标题：**
```text
Cumulative LPM Entries
```

**左纵轴可见刻度（自下而上）：**
```text
10  20  30  40  50
```

**右纵轴标题：**
```text
Revert Rate (%)
```

**右纵轴刻度（自下而上）：**
```text
0  10  20  30  40
```

**图例（自上而下）：**
```text
LPM Entries
Revert Rate
```

**面板下方文字：**
```text
(b) Preference convergence.
```

### 整图图注
```text
Figure 15: User study results.
```

## 二、图的结构说明

- 整图由**左右并列的两个面板**组成，下方分别标有 **(a)**、**(b)**，最下方是整图图注。
- **左面板**是水平堆叠条形图，共四行。每行按蓝色、黄色、红色排列，分别对应图例中的 **Positive、Neutral、Negative**。横轴表示参与者人数。图例位于面板右下部，遮挡了最下方条形右端的一部分，因此该行黄色、红色部分未见数字标签。
- **右面板**是双纵轴折线图：横轴为 **Day**，左纵轴为 **Cumulative LPM Entries**，右纵轴为 **Revert Rate (%)**。蓝色折线使用圆点标记，总体上升；红色折线使用方形标记，总体下降。两条折线周围均有对应颜色的半透明阴影带。图例位于面板右上角，背景有浅色网格线。
- 图中没有流程节点或方向箭头。

</details>

**fig-10.png**（PDF 第 10 页；图片 SHA-256 `1ae3bcb59e6ef11750ec55fae8c709416301c97eab0f7b68bcdcf7047eaffab0`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、可见文字与数字转写

### 左侧面板（a）

**纵轴标题：**
```text
Confidence Score
```

**纵轴刻度（从下到上）：**
```text
0.0
0.2
0.4
0.6
0.8
1.0
```

**横轴标题：**
```text
Day
```

**横轴刻度（从左到右）：**
```text
1
3
5
7
9
11
13
```

**图例（从上到下）：**
```text
Strong
Weak
Noisy
τ[unclear] = 0.8
τ[unclear] = 0.1
```
其中，最后两项中 τ 旁的下标看不清。

**面板下方文字：**
```text
(a) Confidence score trajectories.
```

### 右侧面板（b）

**纵轴标题：**
```text
Confidence Score
```

**纵轴刻度（从下到上）：**
```text
0.0
0.2
0.4
0.6
0.8
1.0
```

**横轴标题：**
```text
Day
```

**横轴刻度（从左到右）：**
```text
1
3
5
7
9
11
13
```

**图内注释（按原换行）：**
```text
Preference
Shift
```

**图例（从上到下）：**
```text
Promoted rules
Disrupted rules
New rules
τ[unclear] = 0.8
```
最后一项中 τ 旁的下标看不清。

**面板下方文字：**
```text
(b) Preference adaptation.
```

### 整图图注

```text
Figure 10: Preference learning and adaptation.
```

## 二、图的结构说明

- 整图由**左右并排的两个折线图面板**组成，左侧标为（a），右侧标为（b）；总图注位于两个面板下方。
- 两个面板的横轴均为 **Day**，纵轴均为 **Confidence Score**，背景均带浅色网格。
- **左面板**展示三组置信度轨迹：
  - 蓝色线对应 `Strong`；
  - 橙色线对应 `Weak`；
  - 红色线对应 `Noisy`。
  - 同色轨迹中可见实线、虚线及数据点标记。
  - 图内有一条位于 0.8 的绿色水平虚线，以及一条位于 0.1 的灰色水平虚线。
  - 图例位于面板右下方。
- **右面板**展示三类规则的置信度变化：
  - 蓝色线对应 `Promoted rules`；
  - 橙色线对应 `Disrupted rules`；
  - 红色线对应 `New rules`。
  - 图内有一条位于 0.8 的绿色水平虚线。
  - 第 5 天处有灰色竖向点线，其下部附近标注两行文字 `Preference Shift`。
  - 图例位于面板右下方。
- 图中没有流程图式节点或连接箭头；折线上的标记表示数据点。

</details>

**fig-11.png**（PDF 第 10 页；图片 SHA-256 `b66ea09573caf3a1d7ad30987e559cd71beedc0c2d83dbb543c622dc6869787a`；路由 openai-codex / gpt-6.1-sol）

<details><summary>AI 读图转写（非作者正文）</summary>

## 一、全部可见文字与数字转写

### 左面板

**纵轴标题：**
```text
Action Accuracy (%)
```

**纵轴刻度（从上到下）：**
```text
100
90
80
70
60
```

**横轴标签（从左到右）：**
```text
Nav.
Video
Meet.
Social
Music
Feed
Read.
```

**横轴标题：**
```text
App Category
```

**图例（从上到下）：**
```text
w/o Memory
w/ Memory
```

**面板下方标题：**
```text
(a) Per app category.
```

### 右面板

**纵轴标题：**
```text
UES (1-5)
```

**纵轴刻度（从上到下）：**
```text
5.0
4.5
4.0
3.5
3.0
2.5
```

**横轴标签（从左到右）：**
```text
Comm.
P. User
Prof.
Stud.
Trav.
```

**横轴标题：**
```text
User Profile
```

**图例（从上到下）：**
```text
w/o Memory
w/ Memory
```

**面板下方标题：**
```text
(b) Per user profile.
```

### 图片底部被裁切的文字

图片最下缘另有一行文字，仅露出字符上部，无法可靠逐字辨认：
```text
[unclear]
```

## 二、图的结构说明

- 图由**左右并排的两个分组柱状图面板**组成，无节点或箭头。
- **左面板（a）**按应用类别分为七组，每组两根柱：左侧蓝柱对应 `w/o Memory`，右侧红柱对应 `w/ Memory`。纵轴表示 `Action Accuracy (%)`，横轴表示 `App Category`。
- **右面板（b）**按用户类型分为五组，每组同样包含蓝色、红色两根柱，颜色与图例的对应关系同左面板。纵轴为 `UES (1-5)`，横轴为 `User Profile`。
- 两个面板均有浅色网格线，图例位于各自绘图区的右下角，面板标题位于横轴标题下方。
- 柱体上没有可见的数值标注。

</details>
