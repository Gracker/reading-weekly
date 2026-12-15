# SmartPerfetto AI Agent 的 Harness Engineering 实战分享

> 这篇文章记录了 SmartPerfetto 从零到可用过程中的关键技术决策------为什么选这个方案而不是那个，哪些地方踩了坑，踩完之后怎么调整的。
>
> SmartPerfetto 项目目前还处于开发期，所以还没有上线，如果没有意外会在合适的时机选择开源，大家共建。

## 为什么做这个工具

我做了多年 Android 性能优化。日常工作中大量时间花在 Perfetto trace 分析上------Perfetto 是 Google 开源的系统级 trace 工具，采集帧渲染、线程调度、CPU 频率、Binder 通信等数据，几乎是 Android 性能分析的标准工具。它的 trace_processor 引擎把 trace 加载到一个嵌入式 SQLite 数据库中，支持用 SQL 查询。

分析 trace 的过程是高度重复的：找到问题区间、查帧数据、看线程状态、追阻塞链、关联系统指标。每次做的事情类似，但每个 trace 的细节不同。这种「流程固定、细节变化」的工作特点很适合 AI Agent 来处理------把固定流程中的数据收集和初步归因自动化，人来做最后的判断和确认。

SmartPerfetto 就是这个尝试的产物。它在 Perfetto UI 上加了一个 AI 分析面板，用户用自然语言提问（如「分析滑动性能」），背后由 Claude Agent 通过 MCP（Model Context Protocol，Anthropic 提出的工具调用协议）调用 trace_processor 执行 SQL，自主完成多轮数据收集和分析。

写这篇文章的目的，是把构建过程中的工程决策和教训记录下来。从最初的「直接调 API」到现在的最多 20 个 MCP 工具（9 常驻 + 11 条件注入）+ 158 个 YAML Skill + 三层验证体系，中间的每个设计选择都有具体的反例在推动------试过不行才换的方案。这些踩坑记录对做 AI Agent 应用或者做 Android 性能工具的工程师可以直接借鉴。

## 开篇：同一个 Trace，两条分析路径

一个滑动 trace，120Hz 设备，用户反馈列表滑动偶尔卡顿。打开 Perfetto 看到惯性滑动阶段有 18 帧掉帧，其中 3 帧 Full 级（\~60ms，120Hz 设备的单帧预算是 8.33ms）。

**路径 A：手动分析**

    1. 打开 Perfetto UI，拖动时间轴找到滑动区间
    2. 展开 frame_timeline track，逐帧检查哪些超过 VSync 周期
    3. 18 帧掉帧------逐帧点开，展开 thread_state 切片，查看主线程在做什么
    4. 帧 1：Sleeping，手动查 waker_utid → system_server（Android 系统核心进程，托管 AMS/WMS 等系统服务）Binder 回来慢
       帧 2：Running，但在 Choreographer#doFrame 里卡了 → RecyclerView onBind 过重
       帧 3：Sleeping + Running 交替 → dequeueBuffer 等 SurfaceFlinger 合成
       ... (还有 15 帧需要逐一检查)
    5. 关联 CPU 频率 track，确认是否有热降频或 governor 升频延迟
    6. 检查是否有 GC pause、Lock contention、Binder 超时
    7. 汇总证据，组织结论


第 3-4 步是主要工作量------18 帧掉帧，每帧都需要展开 thread_state、追踪阻塞原因、关联 CPU 调度。分析过程是逐帧串行的：每帧的下钻路径可能不同（Binder? 锁? GC? IO?），全部看完再汇总。

**路径 B：SmartPerfetto Agent**

用户输入 "分析滑动性能"，以下是 Agent 实际执行的操作（来自 session log session_agent-1774679540422）：

    classifyScene("分析滑动性能") → scrolling  (<1ms, 关键词匹配)
    buildSystemPrompt() → 4500 tokens (scrolling.strategy.md 注入)

    submit_plan({
      phases: ["p0: 架构+时间范围", "p1: 滑动概览+掉帧列表",
               "p1_9: 根因深钻", "p3: 综合结论"],
      successCriteria: "WHY 链 ≥2 级，可操作优化建议"
    })

    invoke_skill("scrolling_analysis", {process_name: "com.example..."})
      → 18 帧掉帧全部提取，每帧附带:
        - 耗时、jank_type、reason_code (App/SF/GPU)
        - 主线程状态分布 (Running/Sleeping/IO)
        - 阻塞函数 top-3
      → ArtifactStore: art_1 (~440 tokens 引用)

    fetch_artifact("art_1", "rows", 0, 18)  → 获取全部 18 帧的结构化数据
    invoke_skill("frame_blocking_calls", {frame_ids: [3, 7, 12]})
      → 3 帧代表帧的阻塞链: dequeueBuffer / Binder / GC
    lookup_knowledge("rendering-pipeline")  → 加载渲染管线参考资料

    输出结论:
      [HIGH] 惯性滑动阶段 18 帧卡顿，3 次 Full 级 ~60ms 掉帧
      [MEDIUM] 14 帧 Buffer Stuffing (App 按时完成渲染，但 BufferQueue 满导致呈现延迟)
      [MEDIUM] Vulkan Shader 首帧编译 + CPU 冷频 (18.66ms, 超预算 2.2×)


**Metrics 快照** (来自 logs/metrics/)：16 次工具调用，0 次失败，SQL 平均 652ms。

下图展示了一次完整分析的请求生命周期------从用户输入到最终结论的每一步：

![](images/a11-001.png)

<!-- editor-image-text-start 1 -->

**本书编者原图转写与补译（AI 辅助，图 1）**

### 二、标题与示例请求

**标题：**
> 请求生命周期：从提问到报告

**副标题：**
> 用户: “分析这段 trace 的滑动性能” → 结构化分析报告

英文说明：`trace` 指跟踪记录／性能追踪数据。

### 三、逐阶段完整转写

#### 1. INPUT　用户请求接入

`INPUT`：输入。

**1**
> 用户在 Perfetto UI 输入 “分析滑动性能” → `POST /api/agent/v1/analyze` → 建立 SSE 连接

英文说明：
- `Perfetto UI`：Perfetto 用户界面。
- `POST`：HTTP POST 请求方法。
- `SSE`：服务器发送事件，用于由服务器向客户端推送事件。

#### 2. PHASE 0　并行预处理

`PHASE 0`：阶段 0。

**右侧耗时标注：**
> <50ms (并行执行)

含义：小于 50 毫秒，并行执行。

**2**
> `classifyScene()` → scrolling (关键词: 滑动)

英文说明：`scrolling` 为滚动／滑动场景；函数名含义为“分类场景”。

**3**
> `classifyComplexity()` → full (hard rule: deterministic scene)

英文完整中译：完整模式（硬性规则：确定性场景）。函数名含义为“分类复杂度”。

**4**
> `detectFocusApps()` → com.example.app (前台 12.3 秒)

英文说明：函数名含义为“检测关注的应用”；`com.example.app` 是图中应用包名。

**5**
> `detectArchitecture()` → Standard (置信度 95%, cached)

英文完整中译：标准架构（置信度 95%，已缓存）。函数名含义为“检测架构”。

#### 3. PHASE 1　构建分析上下文

`PHASE 1`：阶段 1。

**右侧耗时标注：**
> ~20ms

含义：约 20 毫秒。

**6**
> `buildSystemPrompt()` : Role → OutputFormat → Arch → Focus → `scrolling.strategy.md` → Methodology (~4500 tokens, 前缀缓存命中)

英文完整中译：
- `buildSystemPrompt()`：构建系统提示词。
- `Role`：角色。
- `OutputFormat`：输出格式。
- `Arch`：架构。
- `Focus`：关注重点。
- `scrolling.strategy.md`：滑动策略 Markdown 文件名。
- `Methodology`：方法论。
- `~4500 tokens`：约 4500 个词元。

**7**
> `createMcpServer()` : 注册 17 MCP 工具 + 加载 SQL Error-Fix Pairs (2 条历史纠错)

英文说明：
- `createMcpServer()`：创建 MCP 服务器。
- `MCP`：模型上下文协议。
- `SQL Error-Fix Pairs`：SQL 错误—修复配对。
- `SQL`：结构化查询语言。

#### 4. PHASE 2　Agent 循环 (SDK → MCP → trace_processor)

英文完整中译：阶段 2，智能体循环（软件开发工具包 → 模型上下文协议 → 跟踪数据处理器）。

**右侧耗时标注：**
> ~30-90s (10-15 turns)

含义：约 30—90 秒，10—15 轮。

##### T1

原样代码：
```text
submit_analysis_plan({phases: [...]})
```

后续文字：
> → Planning Gate 解锁

事件标签：
> SSE: progress

英文说明：
- `submit_analysis_plan`：提交分析计划。
- `phases`：阶段。
- `Planning Gate`：规划关卡。
- `progress`：进度。
- `[...]` 是原图已有省略，不能补全。

##### T2

原样代码：
```text
invoke_skill("scrolling_analysis", {process_name: "com.example"})
```

后续文字：
> → SQL → trace_processor → 200 行结果 → ArtifactStore art_1 (~440 tok 引用)

事件标签：
> SSE: agent_response

英文说明：
- `invoke_skill`：调用技能。
- `scrolling_analysis`：滑动分析。
- `process_name`：进程名称。
- `trace_processor`：跟踪数据处理器。
- `ArtifactStore`：产物存储。
- `art_1`：图中产物标识符。
- `~440 tok`：约 440 个词元。
- `agent_response`：智能体响应。

##### T3

原样代码：
```text
execute_sql("SELECT ... FROM actual_frame_timeline ...")
```

后续文字：
> → VSync 分析数据 + REASONING_NUDGE

事件标签：
> SSE: thought

英文说明：
- `execute_sql`：执行 SQL。
- `SELECT ... FROM actual_frame_timeline ...`：从 `actual_frame_timeline` 表中选择数据；两处 `...` 均为原图已有省略。
- `VSync`：垂直同步。
- `REASONING_NUDGE`：推理提示／推理引导。
- `thought`：思考。

##### T4

原样代码：
```text
submit_hypothesis("RenderThread dequeueBuffer 阻塞导致掉帧")
```

英文说明：
- `submit_hypothesis`：提交假设。
- `RenderThread`：渲染线程。
- `dequeueBuffer`：缓冲区出队操作。

##### T5

原样代码：
```text
invoke_skill("frame_blocking_calls", {frame_ids: [42, 67, 89]})
```

后续文字：
> → ArtifactStore art_2

事件标签：
> SSE: agent_response

英文说明：
- `frame_blocking_calls`：帧阻塞调用。
- `frame_ids`：帧标识符。
- `art_2`：图中产物标识符。
- `agent_response`：智能体响应。

##### T6

原样代码：
```text
fetch_artifact("art_2", "rows", 0, 10)
```

后续文字：
> → 分页查看阻塞详情 (~200 tok)

英文说明：
- `fetch_artifact`：获取产物。
- `rows`：行。
- `~200 tok`：约 200 个词元。
- 参数 `0, 10` 按图保留，不额外推定其具体语义。

##### T7

> Sub-Agent: system-expert 并行收集 CPU 频率 + 热降频数据

事件标签：
> SSE: sub_agent_started

英文完整中译：
- `Sub-Agent: system-expert`：子智能体：系统专家。
- `CPU`：中央处理器。
- `sub_agent_started`：子智能体已启动。

##### T8

原样代码：
```text
submit_hypothesis("RenderThread dequeueBuffer > 8ms", verified=true)
```

后续文字：
> → 假设验证通过

英文说明：
- 引号内英文含义：渲染线程的缓冲区出队操作大于 8 毫秒。
- `verified=true`：已验证设为真。
- 条件为 **`> 8ms`**，不是大于等于。

##### T9

原样代码：
```text
write_analysis_note("confirmed", "阻塞链: dequeueBuffer → SurfaceFlinger...")
```

英文说明：
- `write_analysis_note`：写入分析笔记。
- `confirmed`：已确认。
- `SurfaceFlinger`：Android 系统图形合成服务名称。
- 末尾 `...` 为原图已有省略，不补写后续阻塞链。

##### T10

> end_turn: 输出最终分析结论 (stop_reason: end_turn)

事件标签：
> SSE: answer_token (流式)

英文完整中译：
- `end_turn`：结束本轮。
- `stop_reason: end_turn`：停止原因：本轮结束。
- `answer_token`：回答词元。
- 原图明确标注为“流式”。

#### 5. PHASE 3　验证 + 持久化

`PHASE 3`：阶段 3。

**右侧耗时标注：**
> ~2-5s

含义：约 2—5 秒。

**V1**
> 启发式检查 ✓ — 无已知误诊模式匹配

**V2**
> Plan 遵从 ✓ — 所有计划步骤已执行

英文说明：`Plan` 为计划。

**V3**
> Haiku 验证 ✓ — 证据链完整，严重等级合理

英文说明：`Haiku` 为图中验证环节使用的名称，原样保留。

#### 6. OUTPUT　结果输出 + 学习

`OUTPUT`：输出。

**✓**
> extractFindings() → 3 个发现 (1 HIGH, 1 MEDIUM, 1 INFO)

英文完整中译：
- `extractFindings()`：提取发现。
- `1 HIGH`：1 个高严重等级发现。
- `1 MEDIUM`：1 个中严重等级发现。
- `1 INFO`：1 个信息级发现。

**✓**
> savePattern() → 正向模式: scrolling + Standard + RenderThread 阻塞

英文说明：
- `savePattern()`：保存模式。
- `scrolling`：滑动。
- `Standard`：标准架构。
- `RenderThread`：渲染线程。

**✓**
> generateReport() → HTML 报告 → SSE: conclusion + analysis_completed {reportUrl, findings}

英文完整中译：
- `generateReport()`：生成报告。
- `HTML`：超文本标记语言。
- `conclusion`：结论。
- `analysis_completed`：分析已完成。
- `reportUrl`：报告 URL 字段。
- `findings`：发现结果字段。

这里仅印有字段名 `reportUrl`，**没有印出实际报告 URL 值**。

<!-- editor-image-text-end 1 -->


两条路径的分析步骤相同------查帧数据 → 定位 jank → 追踪阻塞链 → 关联系统状态 → 归纳结论。

差异在于：手动分析逐帧串行，每帧需要手动展开和追踪；Agent 通过 scrolling_analysis Skill 用一条 SQL 批量获取全部 18 帧的结构化数据，再选代表帧深钻阻塞链。

Agent 的分析结果同时落地到 Perfetto UI 上：


•**Auto-Pin** ：Agent 提到的关键帧和 Slice 自动标记在时间线上

•**点击跳转** ：结论中的时间戳和帧 ID 支持点击跳转到 Perfetto 对应位置

•**数据表格** ：18 帧的完整性能数据以结构化格式渲染为可排序、可筛选的表格

**运行截图：以 SmartPerfetto 前端以 Perfetto 插件的形式存在**

![](images/a11-002.png)

<!-- editor-image-text-start 2 -->

**本书编者原图转写与补译（AI 辅助，图 2）**

### 二、标题、导航与文件信息

#### 左上角
- `Perfetto`
- `CANARY`：金丝雀版／预览版标识。
- 右侧为菜单图标，无文字。

#### 当前跟踪文件
- `Current Trace`：当前跟踪。
- `scroll-demo-customer-scroll.pftrace`
- `(15 MB)`：文件大小为 15 MB。

#### 左侧导航
依次为：
1. `AI Assistant`：AI 助手。
2. `Timeline`：时间线。
3. `Overview`：概览。
4. `Data Explorer`：数据浏览器。
5. `Query (SQL)`：查询（SQL，结构化查询语言）。
6. `Metrics`：指标。
7. `Download`：下载。

#### 新建跟踪区域
- `New Trace`：新建跟踪。
- `Open trace file`：打开跟踪文件。
- `Record new trace`：录制新的跟踪。
- `Open Android example`：打开 Android 示例。
- `Open Chrome example`：打开 Chrome 示例。

#### 设置区域
- `Settings`：设置，作为区域标题出现。
- `Settings`：设置，作为菜单项再次出现。

### 三、搜索框与工作区

#### 搜索框原文
```text
Search or type '>' for commands, ':' for SQL query
```
中译：搜索，或输入 `>` 使用命令，输入 `:` 进行 SQL 查询。

这里的 `>` 和 `:` 是教程提示中的输入字符，不是已经执行的命令。

#### 工作区
- `Default Workspace`：默认工作区。
- 其左侧可见若干操作图标，无完整文字标签。

### 四、时间线：刻度、行与标签

#### 上部概览时间刻度
从左到右可见：
- `1000 ms`
- `2000 ms`
- `3000 ms`
- `4000 ms`
- `5000 ms`
- `6000 ms`

`ms` 的中文含义为毫秒。

概览中存在多行不同颜色的短条，但没有逐条打印数值、名称或图例，不能据其长度估算精确持续时间。

#### 下部详细时间刻度
从左到右可见：
- `506729976.821104 ms +`
- `1000 ms`
- `2000 ms`
- `3000 ms`
- `4000 ms`
- `5000 ms`
- `6000 ms`

#### 可见轨道逐行转写

| 轨道名称 | 中文含义 | 由左至右可见的轨道内文字 |
|---|---|---|
| `User Input` | 用户输入 | `空闲`、`按压滑动`、`惯性滑动`、`空闲`、`按压...`、`惯性滑动` |
| `AI Jank Analysis` | AI 卡顿分析 | 小色块中可见 `U`、`A`；其余多个色块未印文字 |
| `CPU Scheduling` | CPU 调度 | 仅在下方边缘露出轨道名称的上部，内容被下方界面遮挡 |

补充说明：
- 第二段按压状态标签显示为 `按压...`，属于图中自身截短，不补全。
- `User Input` 最右侧还露出一段青绿色状态条，但没有可见文字。
- 不根据色块位置推算事件发生的精确时间或持续时长。
- `U`、`A` 没有可见释义，保留原字符。

### 五、下方面板与 AI 助手信息

#### 页签
依次为：
- `Current Selection`：当前选择。
- `Android Logs`：Android 日志。
- `AI Assistant`：AI 助手。

部分页签右侧有关闭图标 `×`。

#### 助手状态栏
可见文字：
- `AI Assistant`：AI 助手。
- `Deepseek`：模型／服务名称。
- `Streaming`：流式传输。
- `RPC`：远程过程调用。

这些文字之间有圆点等状态标识，图中未附进一步说明。

#### 场景区域
- `场景导航`
- `0 个场景`
- `未检测到操作场景`

#### 第一条消息
完整可见文字：
```text
⌛ 正在连接 AI 后端...
Trace 已加载到 WASM 引擎，AI 分析后端正在后台准备中。
连接成功后将自动启用 AI 分析功能。
```

英文术语中译：
- `Trace`：跟踪数据。
- `WASM`：WebAssembly，网页汇编技术。
- `AI`：人工智能。

#### 第二条消息
可见文字：
```text
✅ AI 后端已连接
AI 分析后端已就绪，可以开始分析。
试试问我：
• 这个 Trace 有什么性能问题？
• 帮我分析启动耗时
• 有没有卡顿？
```

其中：
- `Trace`：跟踪数据。
- “有没有卡顿？”位于画面底部附近；消息卡片仍向截图下方延伸，截图之外的内容不可见，不补写。

这两条消息分别记录“正在连接”和“已连接”状态，不应把前一条等待提示视为当前仍未连接。

<!-- editor-image-text-end 2 -->


**运行截图：滑动分析的时候详细分析每一个掉帧的地方， 点击最左边那个剪头可以展开**

![](images/a11-003.png)

<!-- editor-image-text-start 3 -->

**本书编者原图转写与补译（AI 辅助，图 3）**

### 2. 表头完整转写与中译

按从左到右顺序：

| 原图表头 | 中文含义 |
|---|---|
| `frame_id` | 帧 ID |
| `start_ts` | 开始时间戳 |
| `dur_ms` | 持续时间，单位毫秒 |
| `jank_type` | 卡顿类型 |
| `vsync_missed` | 错过的垂直同步次数 |
| `present_interva...` | 显示间隔相关字段；原图表头已省略，不能补成完整字段名 |
| `jank_responsibility` | 卡顿责任归属 |
| `reason_code` | 原因代码 |
| `primary_cause` | 主要原因 |
| `confidence` | 置信度 |
| `top_slice_name` | 首要切片名称 |
| `top_slice_ms` | 首要切片时长，单位毫秒 |

### 3. 全部行列转写

为便于核对，将同一张表横向拆成两部分，行序保持一致。下表中的 `...` 为原图可见的省略显示，不代表已知的完整内容。

#### 前六列

| 行 | `frame_id` | `start_ts` | `dur_ms` | `jank_type` | `vsync_missed` | `present_interva...` |
|---|---|---|---|---|---|---|
| 1 | `59665037` | `1.792s` | `18.66ms` | `App Deadline Missed` | `2` | `23.29ms` |
| 2 | `59665234` | `1.916s` | `62.73ms` | `App Deadline Misse...` | `7` | `65.03ms` |
| 3 | `59666150` | `2.475s` | `61.76ms` | `App Deadline Missed` | `7` | `66.07ms` |
| 4 | `59667110` | `3.052s` | `59.12ms` | `App Deadline Misse...` | `7` | `63.28ms` |
| 5 | `59668095` | `4.822s` | `60.64ms` | `App Deadline Missed` | `7` | `64.34ms` |
| 6 | `59669011` | `5.382s` | `60.94ms` | `App Deadline Missed` | `7` | `64.90ms` |
| 7 | `59669978` | `5.958s` | `55.10ms` | `App Deadline Missed` | `6` | `55.90ms` |

#### 后六列

| 行 | `jank_responsibility` | `reason_code` | `primary_cause` | `confidence` | `top_slice_name` | `top_slice_ms` |
|---|---|---|---|---|---|---|
| 1 | `APP` | `workload_heavy` | `负载过重: "Choreog...` | `高` | `Choreographer#do...` | `9.63ms` |
| 2 | `UNKNOWN` | `workload_heavy` | `负载过重: "Choreog...` | `高` | `Choreographer#do...` | `60.85ms` |
| 3 | `APP` | `workload_heavy` | `负载过重: "Choreog...` | `高` | `Choreographer#do...` | `59.94ms` |
| 4 | `APP` | `workload_heavy` | `负载过重: "Choreog...` | `高` | `Choreographer#do...` | `57.38ms` |
| 5 | `APP` | `workload_heavy` | [水印覆盖，完整字形未确认] | [水印覆盖，完整字形未确认] | [水印覆盖，完整字形未确认] | `58.87ms` |
| 6 | `APP` | `workload_heavy` | [水印覆盖，完整字形未确认] | [水印覆盖，完整字形未确认] | [水印覆盖，完整字形未确认] | `59.10ms` |
| 7 | `APP` | `workload_heavy` | [水印覆盖，完整字形未确认] | [水印覆盖，完整字形未确认] | [水印覆盖，完整字形未确认] | `48.88ms` |

**英文值及单位中译：**

- `App Deadline Missed`：应用未能赶上截止时间。
- `App Deadline Misse...`：该标签的截断显示；不补写被省略字符。
- `APP`：应用。
- `UNKNOWN`：未知。
- `workload_heavy`：工作负载过重。
- `Choreographer#do...`：程序切片名称的截断显示；`Choreographer` 可译为“编舞器”，`do...` 后续名称未显示，无法完整翻译。
- `s`：秒。
- `ms`：毫秒。

源图固有限制：第 5—7 行中右部被水印横跨；不能按上方重复值补齐被覆盖的原因、置信度或切片名。

<!-- editor-image-text-end 3 -->


**运行截图：滑动分析结论**

![](images/a11-004.png)

<!-- editor-image-text-start 4 -->

**本书编者原图转写与补译（AI 辅助，图 4）**

### 二、顶部导航

- **场景导航**
- **0 个场景**
- **未检测到操作场景**

### 三、报告标题与应用特征标注

#### 标题

**滑动性能分析报告 — `com.example.wechatfriendforcustomscroller`**

其中包名按原样保留。

#### 应用特征标注

> ⚠ 应用特征标注：进程名含 `customscroller`，主线程 slice 含 `CustomScroll_longFrameLoad_1/2/3`，这是一个模拟朋友圈场景的自定义滚动测试应用，掉帧为人为构造的重计算负载，以下分析反映该负载模式的性能特征。

英文术语中译：
- `slice`：切片。
- `customscroller`、`CustomScroll_longFrameLoad_1/2/3`：此处为匹配标识，原样保留，不作为代码修改或执行。

### 四、1. 概览

| 指标 | 数值 |
|---|---|
| 刷新率 / 帧预算 | 120Hz / 8.33ms |
| Trace 时长 | 4.45s（2 个滑动区间） |
| 总帧数 | 347 帧 |
| 真实掉帧 | 7 帧（App Deadline Missed） |
| 掉帧率 | 2.02% |
| Buffer Stuffing 标记 | 14 帧（假阳性，三缓冲积压正常现象） |
| 实际 FPS | 78fps (based on present timestamps) |
| 最长帧耗时 | 62.73ms（7.5× VSync 预算） |
| 最长连续丢帧 VSync | 7 个 VSync ≈ 58ms 无响应 |
| 综合评级 | ⚠ 一般 |

#### 评级说明

> 评级说明：掉帧率 2.02% 表面达到“良好”阈值（<3%），但 6 帧超过 3× VSync 预算（最高 7.5×），存在用户强感知卡顿峰值。依据峰值规则评级下调为“一般”。

#### 英文及单位中译

- **Trace 时长**：追踪记录时长。
- **App Deadline Missed**：应用未赶上截止时间。
- **Buffer Stuffing**：缓冲区堆积。
- **FPS / fps**：每秒帧数。
- **based on present timestamps**：基于呈现时间戳。
- **VSync**：垂直同步。
- **Hz**：赫兹。
- **ms**：毫秒。
- **s**：秒。

### 五、2. 滑动区间运行特征

表格全部可见列、行如下。水印覆盖了部分表头和第一行附近区域，但下列文字及数值仍可辨认：

| 区间 | 帧数 | 时长 | 区间FPS | 掉帧数 | 最长帧 |
|---|---:|---:|---:|---:|---:|
| Session 1 | 181 | 1659ms | 109.1 | 4 | 62.73ms |
| Session 2 | 166 | 1534ms | 108.2 | 3 | 60.94ms |

中译：
- **Session 1**：区间 1。
- **Session 2**：区间 2。
- **区间FPS**：区间每秒帧数。

<!-- editor-image-text-end 4 -->


**运行截图：滑动分析结论，代表帧分析**

![](images/a11-005.png)

<!-- editor-image-text-start 5 -->

**本书编者原图转写与补译（AI 辅助，图 5）**

### 1. 标题与用途

**标题：**  
🔴 代表帧 A — `workload_heavy` 最严重帧（帧 #2）

- `workload_heavy`：重负载。
- 本图用途：展示一个严重慢帧的帧信息、线程状态、CPU 频率时间线及根因推理链。它是性能分析信息图，未出现操作教程命令或可执行源码。

### 2. 帧信息

```text
Frame ID: 59665234
start_ts: 506731892411259
帧耗时:    62.73ms (7.5× 预算 8.33ms)
呈现间隔:  65.03ms
VSync:     超出 7 个
责任方:    APP
```

英文及单位说明：

- `Frame ID`：帧标识。
- `start_ts`：起始时间戳；图中未标明其单位。
- `ms`：毫秒。
- `VSync`：垂直同步。
- `APP`：应用程序。
- `7.5×`：7.5 倍。

### 3. 线程状态表：全部行列

| 线程 | Q1 大核运行 | Q3 调度等待 | Q4A 睡眠 |
|---|---:|---:|---:|
| 主线程 | 95.9% | 0.3% | 3.7% |
| RenderThread | 1.5% | 0% | 0% |

`RenderThread`：渲染线程。`Q1`、`Q3`、`Q4A` 为图中保留的状态编号。

### 4. 关键操作

原文：

```text
关键操作: Choreographer#doFrame → animation → CustomScroll_longFrameLoad 耗时 59.02ms
```

英文中译：

- `Choreographer#doFrame`：`Choreographer` 的 `doFrame` 帧处理方法。
- `animation`：动画。
- `CustomScroll_longFrameLoad`：自定义滚动的长帧负载操作标识。

箭头仅按图中文字顺序转写，不另行推断其含义。

### 5. CPU 频率时间线

原文逐行转写：

```text
CPU 频率时间线:

t=0ms:    Prime @ 2.40GHz (稳定)
t=+4ms:   Prime 升至 2.75GHz (governor 响应)
t=+8ms:   Prime 继续 @ 2.75GHz (已超帧预算)
t=+30ms:  Prime 骤降至 0.96GHz → Big 核 @ 3.07GHz 接管主线程
t=+30~63ms: 主线程在 Big 核 @ 3.07GHz 运行 (top_slice_big_pct=98.8%)
```

英文及符号中译：

- `CPU`：中央处理器。
- `Prime`：超大核。
- `Big`：大核。
- `GHz`：吉赫兹。
- `governor`：调频控制器。
- `@`：处于所标示的运行频率。
- `top_slice_big_pct`：顶部时间片的大核占比指标名；原标识保留，不改写。

其中条件和状态明确包含：“稳定”“governor 响应”“**已超帧预算**”，以及 `t=+30~63ms` 这一时间范围。

### 6. 根因推理链

原文逐项转写：

```text
根因推理链:

① 症状: Choreographer#doFrame 60.85ms (超预算 7.3×)
② 关键路径: animation → CustomScroll_longFrameLoad 59.02ms, 占 doFrame 97%
③ CPU-bound 确认: Q1=95.9%, Q4a≈0% → 无任何阻塞/等待, 统计帧过载
④ 调度行为: governor 在 t+4ms 升频, t+30ms 迁核至 Big@3.07GHz
⑤ 极限验证: 即使在最快 Big 核 3.07GHz 满频运行, 59ms 计算量
             仍超出 8.33ms 帧预算 7×——频率已无法解决根本问题
```

英文中译：

- `CPU-bound`：CPU 计算受限型。
- `doFrame`：执行帧处理。
- 其余方法名、操作标识及硬件称谓的中译见上文。

核验时需保留的精度与否定：

- 表格中的睡眠比例为 **3.7%**；推理链另印有 **`Q4a≈0%`**，两处按原图分别保留，不替图修正。
- `≈0%` 是近似值，不能转写为精确的 `0%`。
- 原图明确写有“**无任何阻塞/等待**”和“**频率已无法解决根本问题**”。
- `60.85ms`、`59.02ms`、`59ms` 等分别出现在不同位置，未合并或改成同一精度。

<!-- editor-image-text-end 5 -->


**运行截图：滑动分析结论，代表帧分析**

![](images/a11-006.png)

<!-- editor-image-text-start 6 -->

**本书编者原图转写与补译（AI 辅助，图 6）**

### 一、标题与用途

**标题原文：**  
🟡 代表帧 B — Shader Cache Miss（帧 #1，首帧特殊情况）

**英文中译：**
- Shader Cache Miss：着色器缓存未命中。

**用途：**  
这是一张 Android 性能分析信息图，用于说明首帧发生着色器缓存未命中时，RenderThread 的耗时及其对主线程等待、帧耗时的影响。以下为图面转写；图内的原因判断不等同于已通过原始追踪数据独立验证。

### 二、帧信息

```text
Frame ID: 59665037
start_ts: 506731768732822
帧耗时: 18.65ms (2.2× 预算)
呈现间隔: 23.29ms
VSync: 超出 2 个
责任方: APP
```

**英文及缩写中译：**
- Frame ID：帧标识。
- start_ts：起始时间戳；图中未标注其单位。
- ms：毫秒。
- VSync：垂直同步。
- APP：应用程序。

### 三、线程状态表：全部行列

| 线程 | Q1 大核运行 | Q4A 睡眠/等待 |
|---|---:|---:|
| 主线程 | 19.3% | 80.4%（postAndWait 阻塞） |
| RenderThread | 48.3% | 3.7% |

**英文中译：**
- RenderThread：渲染线程。
- postAndWait：提交并等待；此处为图中的方法/状态标识，保留原文。
- Q1、Q4A：图中分类标记，未给出进一步定义。

图中没有其他表格行列，也没有说明其余百分比对应哪些状态，不补算或补填。

### 四、RenderThread 热点 slices

**小标题原文：**  
`RenderThread 热点 slices:`

**中译：**  
渲染线程热点切片。

| SLICE | 耗时 |
|---|---:|
| `DrawFrames 59664995` | 16.17ms |
| `cache_miss: -23 863558904 makePipeline` | 12.89ms |
| `Vulkan finish frame` | 15.90ms |
| `flush commands` | 15.90ms |

**英文中译：**
- SLICE：切片。
- DrawFrames：绘制帧。
- cache_miss：缓存未命中。
- makePipeline：创建管线。
- Vulkan finish frame：Vulkan 完成帧。
- flush commands：刷新命令。

这些是图内切片名称/标识，并非可执行命令；上述原文未作修正。图中未交代各切片之间是否重叠，不能直接将耗时相加。

### 五、根因推理链：逐项转写

**小标题原文：**  
`根因推理链:`

```text
① 症状：主线程 80% 时间处于 postAndWait 睡眠等待 RenderThread
② 机制：RenderThread DrawFrames 耗时 16.17ms（超预算 1.9×）
③ 阻塞源：cache_miss makePipeline 12.89ms → Vulkan shader pipeline JIT 编译
④ 传导：RenderThread 未按时完成 → 主线程 postAndWait 阻塞 8.58ms → 整帧延迟
⑤ 特征：仅出现在帧 #1（首次冷启动），后续 6 帧 RenderThread 均 <2ms → 确认是一次性 shader 编译
```

**英文中译：**
- Vulkan shader pipeline JIT 编译：Vulkan 着色器管线即时编译。
- shader 编译：着色器编译。
- 其余英文标识含义同上。

**条件、否定及范围核验：**
- 首帧条件：标题标明“帧 #1，首帧特殊情况”。
- 第④项明确为“**未按时完成**”，不能省略否定含义。
- 第⑤项限定为“**仅**出现在帧 #1（首次冷启动）”。
- 后续观察范围为“**6 帧**”，条件为 RenderThread“**均 <2ms**”。
- “确认是一次性 shader 编译”是图中给出的结论；图内没有逐帧展示这后续 6 帧的数据。
- 表格写的是 **80.4%**，推理链第①项写的是 **80%**，两处按原样保留。
- 帧信息中的 **2.2× 预算**与第②项中的 **超预算 1.9×**分别对应不同位置的描述，不互相替换。

<!-- editor-image-text-end 6 -->


**运行截图：每一轮分析都有单独的分析 report，内容与前端显示的一致（更详细一些）**

![](images/a11-007.png)

<!-- editor-image-text-start 7 -->

**本书编者原图转写与补译（AI 辅助，图 7）**

### 一、报告标题与标识

- 标题：`🤖 SmartPerfetto Agent-Driven 分析报告`
  - 英文中译：SmartPerfetto 智能体驱动分析报告。
- `Trace ID: 60b38dab-c29f-4bbf-9421-d137a4355cfb`
  - 中译：跟踪记录标识：`60b38dab-c29f-4bbf-9421-d137a4355cfb`
- 时间：`2026/3/30 00:11:33`
- 标签：`Agent-Driven Architecture`
  - 中译：智能体驱动架构。

### 二、执行概览

图中六项指标从左到右如下：

| 信息型标签 | 数值 | 单位或含义 |
|---|---:|---|
| 总耗时 | 495.0s | 秒 |
| 置信度 | 30% | 百分比 |
| 对话轮次 | 2 | 轮次 |
| 发现问题 | 0 | 问题数量 |
| 假设数 | 2 | 假设数量 |
| 数据表 | 22 | 数据表数量 |

### 三、用户问题

#### 第 1 轮
> 当前 trace 刷新率是多少?

- `trace` 中译：跟踪记录。

#### 第 2 轮
> 分析滑动性能

### 四、分析假设

标题：`💡 分析假设 (2)`

按图中两行完整转写如下；两行左侧均有绿色勾号。

| 行 | 假设文字 | 右侧标注 |
|---|---|---|
| 1 | 主线程 animation 回调中的 CustomScroll_longFrameLoad 方法执行了大量同步计算，单次耗时 47-61ms，是所有掉帧的直接根因 | 85% |
| 2 | Frame 1 的 RenderThread 存在 shader 编译 cache miss，导致 GPU 命令发送延迟 12.89ms，是首帧掉帧的辅助原因 | 85% |

英文及单位中译：

- `animation`：动画。
- `CustomScroll_longFrameLoad`：方法标识符，原样保留；按名称字面可译作“自定义滚动_长帧负载”。
- `47-61ms`：47—61 毫秒。
- `Frame 1`：第 1 帧。
- `RenderThread`：渲染线程。
- `shader`：着色器。
- `cache miss`：缓存未命中。
- `GPU`：图形处理器。
- `12.89ms`：12.89 毫秒。

**遮挡说明：**第二行文字及其右侧百分比区域上叠有灰色水印，但上述文字仍可辨读。右侧两条横向进度条只按印出的 `85%` 记录，不另行估算长度或数值。

<!-- editor-image-text-end 7 -->


![](images/a11-008.png)

<!-- editor-image-text-start 8 -->

**本书编者原图转写与补译（AI 辅助，图 8）**

### 一、标题与信息型标签

- 标题：**分析结论**
- 轮次及置信度标签：**第 1 轮 · 置信度 30%**

### 二、正文完整转写

验证系统的反馈是误报——用户的原始问题是「当前 trace 刷新率是多少？」，这是一个单一指标查询，并非滑动卡顿分析请求。  
上述问题已完整回答：

✅ **结论：当前 Trace 刷新率为 120Hz**

| 指标 | 数值 |
|---|---|
| 刷新率 | **120Hz** |
| VSync 周期（中位数） | **8.22ms** |
| 有效 VSync 样本 | 364 个（过滤后） |
| 120Hz 区间占比 | **96.2%**（350/364） |

**证据来源：** VSYNC-sf 计数器轨道，共采集 364 个有效间隔，96.2% 落在 7.5ms–9.0ms（120Hz 理论周期 8.33ms）。

**异常值说明：**
- 6 个 ~16ms 间隔（60Hz）：均匀分布在 trace 全程，典型的屏幕静止帧合成节拍
- 7 个 >18ms 间隔：trace 录制起止边界或短暂无渲染时段，不影响运行时刷新率判定

如果你需要进一步分析**滑动流畅性、掉帧统计或卡顿根因**，请告知，我将按完整的滑动分析流程（scrolling / analysis Skill）重新执行专项分析。

### 三、英文、缩写及单位中译

- **trace / Trace**：跟踪记录；此处指用于性能分析的跟踪数据。
- **VSync**：垂直同步。
- **VSYNC-sf**：图中的计数器轨道名称，原样保留；其中 VSYNC 指垂直同步，图中未展开解释 `sf`。
- **Hz**：赫兹，频率单位。
- **ms**：毫秒，时间单位。
- **scrolling / analysis Skill**：滚动／分析技能。
- **Android Performance**：安卓性能。

<!-- editor-image-text-end 8 -->


分析结论、数据表格和 Perfetto 时间线在同一个界面上。Agent 完成批量数据收集和初步归因后，工程师在 Perfetto UI 上确认关键发现。
> 需要说明的是，当前 Agent 在复杂边界情况下仍然需要人的判断（后文会具体讨论误诊问题）。这篇文章记录的是构建这个 Agent 背后的工程决策过程。

*** ** * ** ***

## 第一部分：为什么 LLM 不能直接分析 Trace？

在开始讨论架构之前，需要先回答一个根本问题：为什么不能直接把 trace 数据发给 LLM 让它分析？这个问题的答案决定了 SmartPerfetto 整个架构的出发点。

### 数据规模：trace 文件装不进上下文

一个实际的 Perfetto trace 的数据规模是这样的：

维度

典型值

Trace 文件大小

50MB - 500MB

事件数量

百万 \~ 千万级

序列化为文本后

数 GB

Claude 最大 context

\~200K tokens（约 150KB 文本）

两者差了好几个数量级。即使是一个较小的 50MB trace，里面的 slice（函数调用记录）、counter（CPU 频率采样点）、thread_state（线程调度状态）等数据序列化后也远超 LLM 的上下文容量。

这就意味着 LLM 不可能直接「看到」trace 数据。它必须通过工具按需查询------先用 SQL 找到需要的数据子集（比如某个时间范围内某个线程的状态分布），拿到查询结果后再做分析。这个约束从根本上决定了 SmartPerfetto 必须是一个 **工具驱动** 的 Agent 架构，而不是把数据喂进 prompt 的简单方案。

### 精确计算：LLM 不擅长处理数值

性能分析的日常工作围绕精确数值展开：帧耗时的 P50 / P90 / P99 分位数、VSync 周期检测（需要对 VSYNC-sf 间隔取中位数并吸附到标准刷新率）、CPU 利用率的百分比计算、各线程状态的时间占比。

LLM 处理这类数值计算时经常出错。一个实际例子：早期测试中，Claude 把 16.7ms 的帧耗时判断为「正常，未超过 VSync 周期」------它按 60Hz（16.67ms）的帧预算来算了。但这个 trace 采集自一台 120Hz 设备，单帧预算应该是 8.33ms，16.7ms 实际上超预算了一倍。这类错误看起来很小，但在性能分析中会导致完全相反的结论。

数值计算必须由工具完成------SQL 的 AVG()、PERCENTILE() 和 YAML Skill 中预定义的统计逻辑，保证每次计算结果一致且精确。

### 领域知识：LLM 知道但不会用

Android 的渲染管线复杂度是很多开发者没有预期到的。最常见的三种渲染路径是：标准 HWUI 管线（HWUI 是 Android 默认的硬件加速渲染引擎，应用的 View 绘制指令在主线程生成，由 RenderThread 提交给 GPU，最终经 SurfaceFlinger 合成到屏幕）、Flutter 的双线程模型（1.ui → 1.raster，不走 RenderThread）、以及 WebView 的 Chromium 管线（CrRendererMain 线程负责渲染）。除此之外还有 Jetpack Compose、游戏引擎、相机管线等。SmartPerfetto 的架构检测系统目前识别 24+ 种渲染管线，不同管线的 jank 分析需要查看不同的线程和指标------这也是为什么架构检测是分析的第一步。

卡顿的根因可能跨线程（主线程阻塞 → 原因在 RenderThread）、跨进程（App 等待 → system_server 的 WindowManagerService 响应慢）、甚至跨硬件层（CPU 调度到小核 → 算力不足 → 帧超时）。

LLM 的训练数据中包含这些概念------它「知道」什么是 RenderThread，什么是 Binder，什么是 SurfaceFlinger。但面对一个具体的 trace，它缺乏将这些知识**按场景分阶段运用** 的能力。比如分析滑动卡顿时，需要先检查帧级数据（哪些帧掉了、掉帧类型是什么），再针对占比最高的根因类型选择不同的深钻路径（App 侧阻塞走 blocking_chain_analysis，合成端延迟走 SurfaceFlinger 分析）。这种分步骤、有条件分支的分析流程，需要通过策略注入来引导。

### 可靠性：错误率在实际运行中偏高

即使解决了数据访问问题，直接让 LLM 产出性能分析结论仍然面临可靠性问题。在 SmartPerfetto 的实际运行中，我观察到几类典型的输出问题：


•**幻觉** ：生成 trace 中不存在的数据或指标

•**遗漏** ：漏掉关键检查项（比如分析启动性能时不检查 JIT 编译和类加载的影响）

•**浅层归因** ：停在「主线程忙」的层面，不继续追踪是忙在 futex（锁竞争）、binder_wait（跨进程等待）还是 GC pause

•**结论不一致** ：同一份 trace 分析两次，得到不同的严重等级判定

后文第二部分会详细讨论这个问题------agentv3 上线 18 天后的质量审查显示，约 30% 的 Agent 结论包含不同程度的误判。

### SmartPerfetto 的分工设计

基于这四个问题，SmartPerfetto 的架构按以下方式分工：

    LLM (Claude) 负责:              工具系统负责:
    ├─ 理解用户意图                  ├─ SQL 精确查询 (trace_processor)
    ├─ 制定分析计划                  ├─ 数值计算与统计 (Skill 内置)
    ├─ 推理因果关系                  ├─ 渲染架构检测 (24+ 管线)
    ├─ 跨领域关联分析                ├─ 分层数据提取 (L1-L4)
    ├─ 生成结构化结论                ├─ Perfetto stdlib 查询
    └─ 自然语言交互                  └─ 数据摘要与压缩 (Artifact Store)

    连接层: MCP Protocol --- 最多 20 个工具 (9 常驻 + 11 条件)
    策略层: 12 套场景策略 (.strategy.md)
    质量层: 3 层验证 + SQL 纠错学习


LLM 做推理和表达，工具做查询和计算。连接两者的是 MCP（Model Context Protocol，Anthropic 提出的工具调用协议）------Claude 通过标准 MCP 接口调用 trace_processor 执行 SQL、调用 YAML Skill 做结构化分析、查询 Perfetto stdlib 模块。分析结果通过 SSE（Server-Sent Events）实时推送到 Perfetto UI 前端。

支撑这个分工的工程基础设施包括：场景路由（根据用户问题注入不同的分析策略）、数据压缩（控制返回给 LLM 的数据量）、质量验证（拦截 LLM 的领域误判）。后面几个部分展开讨论每个部分的设计过程。

下图是完整的系统架构，展示了从用户请求到分析结论的 4 个阶段：

![](images/a11-009.png)

<!-- editor-image-text-start 9 -->

**本书编者原图转写与补译（AI 辅助，图 9）**

### 二、标题及顶部架构链

**标题：**
> SmartPerfetto 系统架构总览

**副标题：**
> Frontend (Perfetto UI) → Express Backend → Claude Agent SDK → trace_processor

中译：前端（Perfetto 用户界面）→ Express 后端 → Claude 智能体 SDK（软件开发工具包）→ 跟踪数据处理器。

### 三、前端插件模块

**标题：**
> Perfetto UI Plugin（Browser :10000）

中译：Perfetto 用户界面插件（浏览器，端口 :10000）。

该框内为两行两列：

| 行 | 左列原文 | 右列原文 |
|---|---|---|
| 1 | `ai_panel.ts` 对话面板 & 状态管理 | `data_formatter.ts` DataEnvelope → UI 渲染 |
| 2 | `sse_event_handlers.ts` SSE 事件解析 & 分发 | `session_manager.ts` localStorage 会话持久化 |

英文释义：
- `DataEnvelope`：数据封装对象；`UI`：用户界面。
- `SSE`：服务器发送事件。
- `localStorage`：浏览器本地存储。
- 四个 `.ts` 文件名为源码文件标识，以上保持原样。

**其下连接文字：**
> ▼ POST /api/agent/v1/analyze (SSE stream) ▲

中译：通过 POST 请求访问 `/api/agent/v1/analyze`（SSE 事件流）。此处是公开教程接口路径，不是访问会话 URL。

### 四、PHASE 0 · 并行预处理

`PHASE 0` 中译：阶段 0。

#### 1. Scene Classifier

中译：场景分类器。

原文：
> 关键词匹配 · 12 场景 · <1ms  
> 来自 `.strategy.md` frontmatter

中译补充：来自 `.strategy.md` 的前置元数据。  
关键数字与条件：**12 个场景；小于 1 毫秒**。

#### 2. Complexity Router

中译：复杂度路由器。

原文：
> Hard Rules (70%) + Haiku (30%)  
> Quick 3-5s / Full 30-90s

中译：
- 硬规则（70%）+ Haiku（30%）。
- 快速模式 3–5 秒／完整模式 30–90 秒。

#### 3. Focus App Detector

中译：焦点应用检测器。

原文分两行：
> battery_stats / oom_adj /  
> frame_timeline

标识符释义：
- `battery_stats`：电池统计。
- `oom_adj`：内存不足调整值。
- `frame_timeline`：帧时间线。

#### 4. Arch Detector

中译：架构检测器。

原文：
> Standard / Flutter / Compose /  
> WebView  
> 结果缓存 per traceId

中译：
- 标准／Flutter／Compose／WebView（网页视图）。
- 按每个 `traceId`（跟踪标识）缓存结果。

### 五、PHASE 1 · 上下文构建

`PHASE 1` 中译：阶段 1。

#### 1. System Prompt Builder

中译：系统提示词构建器。

第一项在图中有换行，完整文字为：
> 4-Tier 排序：STATIC (Role+Format) → PER-TRACE (Arch+Focus) → PER-QUERY (Strategy) → DYNAMIC

中译：
> 四层排序：静态层（角色+格式）→ 每次跟踪层（架构+焦点）→ 每次查询层（策略）→ 动态层。

第二项：
> Token 预算 4500 · 超限从底部逐段丢弃 · 前缀缓存命中 ~80%

中译补充：词元预算 **4500**；超限时从底部逐段丢弃；前缀缓存命中率约 **80%**。

第三项为模板组合，图内因排版将若干名称换行，连续转写为：
> 模板：prompt-role + prompt-methodology + arch-* + *.strategy.md + selection-*

标识符释义：
- `prompt-role`：角色提示模板。
- `prompt-methodology`：方法论提示模板。
- `arch-*`：架构类模板匹配式。
- `*.strategy.md`：策略 Markdown 文件匹配式。
- `selection-*`：选择内容类模板匹配式。

以上是图中文字与模板表达式，不补写任何代码。

#### 2. MCP Server

中译：MCP 服务器。

原文：
> 17 工具 (9 常驻 + 8 条件)  
> Planning Gate · Reasoning Nudge  
> SQL 纠错学习 (Jaccard)

中译：
- 17 个工具（9 个常驻工具 + 8 个条件工具）。
- 规划关卡 · 推理提示。
- SQL 纠错学习（Jaccard，相似度指标名称）。

#### 3. Agent Definitions

中译：智能体定义。

原文：
> frame-expert (帧渲染)  
> system-expert (CPU/内存)  
> startup-expert (启动)

英文释义：
- `frame-expert`：帧专家。
- `system-expert`：系统专家；CPU 为中央处理器。
- `startup-expert`：启动专家。

### 六、PHASE 2 · SDK 调用 + 工具循环 (MAX 30 TURNS)

中译：
> 阶段 2 · SDK 调用 + 工具循环（最多 30 轮）

#### 1. Claude Agent SDK

中译：Claude 智能体软件开发工具包。

原文：
> Sonnet 4 · Streaming · Session Resume  
> tool_use → MCP 执行 → tool_result → 下一轮  
> Auto Compact + 恢复笔记

中译：
- Sonnet 4 · 流式输出 · 会话恢复。
- `tool_use`（工具使用）→ MCP 执行 → `tool_result`（工具结果）→ 下一轮。
- 自动压缩 + 恢复笔记。

#### 2. Artifact Store

中译：产物存储。

原文：
> LRU (max 50) · 3 级 fetch  
> Claude: ~440 tok 引用  
> 前端: 全量 DataEnvelope

中译：
- 最近最少使用缓存（最多 50）· 三级获取。
- Claude：约 440 个词元的引用。
- 前端：完整的数据封装对象。

#### 3. Skill Engine

中译：技能引擎。

原文：
> 165+ YAML Skills  
> L1-L4 四层结果  
> 厂商瘦身 × 8 平台

中译：
- 165 个以上的 YAML 技能。
- L1–L4 四层结果。
- “厂商瘦身 × 8 平台”为图中原文，未另作扩展解释。

#### 4. SSE Bridge

中译：SSE 桥接器。

原文：
> 200ms 缓冲分类  
> thought / answer / progress  
> Sub-Agent 生命周期

中译：
- 200 毫秒缓冲分类。
- 思考／回答／进度。
- 子智能体生命周期。

### 七、PHASE 3 · 验证 + 持久化

`PHASE 3` 中译：阶段 3。

#### 1. 3-Layer Verifier

中译：三层验证器。

原文：
> L1 启发式 (regex 误诊模式)  
> L2 Plan 遵从检查  
> L3 Haiku 独立验证  
> 纠正循环 max 2 轮

中译：
- L1 启发式（正则表达式误诊模式）。
- L2 计划遵从检查。
- L3 Haiku 独立验证。
- 纠正循环最多 2 轮。

#### 2. Finding Extractor

中译：发现项提取器。

原文：
> Regex: [SEVERITY] Title  
> Merge: Skill + Claude 文本  
> 结论合约生成

中译：
- 正则表达式：`[SEVERITY] Title`，即“[严重程度] 标题”。
- 合并：技能 + Claude 文本。
- 结论合约生成。

#### 3. Pattern Memory

中译：模式记忆。

原文：
> 正向模式 (成功分析)  
> 负向模式 (失败方向)  
> SQL Error-Fix Pairs  
> Misdiagnosis Learning

中译：
- 正向模式（成功分析）。
- 负向模式（失败方向）。
- SQL 错误—修复配对。
- 误诊学习。

#### 4. Report & Persist

中译：报告与持久化。

原文：
> HTML Report 生成  
> Session State 快照  
> SDK Session ID 映射

中译：
- HTML 报告生成。
- 会话状态快照。
- SDK 会话标识映射。

**其下连接文字：**
> ▼ SSE: conclusion + analysis_completed ▲ 前端

中译：
> SSE：结论 + 分析完成；前端。

其中 `conclusion`、`analysis_completed` 为图中的事件／信息标识，保持原样；不据三角符号额外推断流向。

### 八、底部支撑模块

#### 1. trace_processor_shell

标题原文：
> trace_processor_shell

中译：跟踪数据处理器命令行外壳。

内容：
> Perfetto 原生 SQLite 引擎 · HTTP RPC (Port 9100-9900)  
> 所有 execute_sql + invoke_skill 的 SQL 查询最终到达这里

中译：
- Perfetto 原生 SQLite 引擎 · HTTP 远程过程调用（端口 **9100–9900**）。
- 所有 `execute_sql`（执行 SQL）+ `invoke_skill`（调用技能）的 SQL 查询最终到达这里。

#### 2. Anthropic API

中译：Anthropic 应用程序编程接口。

内容：
> Claude Sonnet 4 — 主分析 + Quick Path  
> Claude Haiku — 验证 + 复杂度分类  
> Auto-caching · Prefix matching · ~10% input 价格

中译：
- Claude Sonnet 4 — 主分析 + 快速路径。
- Claude Haiku — 验证 + 复杂度分类。
- 自动缓存 · 前缀匹配 · 约 10% 的输入价格。

<!-- editor-image-text-end 9 -->


*** ** * ** ***

## 第二部分：从 Workflow 到 Agent

### Workflow 和 Agent 的区别

Anthropic 在 2024 年 12 月发表的《Building Effective Agents》^\[1\]^（作者 Erik Schluntz、Barry Zhang）中，将 AI 系统分为两类：


•**Workflow（工作流）** ：LLM 和工具通过预定义的代码路径进行编排。每一步做什么、下一步走哪里，都由开发者事先定义好。

•**Agent（智能体）** ：LLM 动态主导自身流程和工具使用，自主决定如何完成任务。

这个区分的实际意义在于灵活性和可控性的权衡。Workflow 提供可预测性，适合步骤固定的任务；Agent 提供灵活性，适合需要根据中间数据调整方向的开放式问题。Andrew Ng 的描述很准确：不需要二元地判断一个系统是不是 Agent，而是把它看作不同程度的 Agent 化。SmartPerfetto 的 agentv2 和 agentv3 分别对应这个光谱的两端。

### 为什么性能分析需要 Agent 而不是 Pipeline

性能分析不是一个「给输入得输出」的固定流程，它是一个探索性的推理过程。以一个实际的滑动分析为例：

    1. 先看总览 → 发现 47 帧卡顿，P90 = 23.5ms
    2. 根据总览决定方向 → 40% 卡在 APP 阶段，优先看 APP 侧
    3. 选代表帧深钻 → Frame #234 的 RenderThread 被 Binder 阻塞 23ms
    4. 形成假设 → "可能是 system_server 的 Binder 响应慢"
    5. 验证假设 → 查 Binder 对端的 thread_state，发现 system_server CPU 调度延迟
    6. 假设如果不成立 → 回退，换方向（比如改查 GPU 或 GC）
    7. 综合所有发现，形成结论


每一步决策都依赖前一步的结果------无法在分析开始前就确定所有步骤。Pipeline 无法处理「这个 trace 的问题可能在 GPU，也可能在 GC，需要根据中间数据动态选择下钻方向」这种需求。

SmartPerfetto 的设计是确定性和灵活性的混合：已知场景（滑动、启动、ANR 等）用 Strategy 文件约束必检项，保证不遗漏；但每个阶段内的具体查询和深钻方向由 Claude 自主决定。未匹配的场景则完全交给 Claude 自主探索。

### agentv2：一个典型的 Workflow

agentv2 使用 DeepSeek 作为后端，采用 Governance Pipeline 架构------通过 planner / executor / synthesizer 三阶段编排，本质上是预定义的多步骤工作流（历史 commit 6d80aefb: "Replace the 13-step agentv2 governance pipeline with Claude-as-orchestrator"）。

这个架构在标准 Android 应用的滑动分析上工作得不错，但遇到非标准情况就出问题了。比如 Flutter 应用的 trace 里没有标准的 frame_timeline 数据，管线拿到空结果后继续执行后续步骤，最终输出基于空数据的结论。

### agentv3：迁移到 Agent 架构

2026 年 3 月 2 日（commit 6d80aefb），我切换到 Claude Agent SDK。Claude 接收工具定义和策略后，自主决定调用什么工具、按什么顺序、查什么数据。

一个 AI Agent 通常具备以下特征，agentv3 的实现对照如下：

特征

SmartPerfetto 中的实现

代码位置

自主性

Agent 自主决定调用哪个工具、按什么顺序
claudeRuntime.ts
推理能力

每次工具调用后追加 REASONING_NUDGE 触发显式反思
claudeMcpServer.ts:84
工具使用

最多 20 个 MCP 工具调用 trace_processor

9 常驻 + 11 条件

规划能力

submit_plan + requirePlan() 门控

轻量模式关闭

反思能力

3 层 Verifier + Correction Prompt (max 2 轮)
claudeVerifier.ts
错误恢复

SQL 纠错学习 + 跨会话误判模式学习

跨文件

记忆

短期: Analysis Notes / Artifact Store；长期: Pattern Memory / SQL Fix Pairs

7 层记忆

    agentv2 (Workflow): 固定管线 → 每步预定义 → 意外数据 = 错误结论
    agentv3 (Agent):    动态计划 → 自主调用工具 → 意外数据 = 调整计划


### 迁移后的 9 轮审查

从 3 月 2 日到 3 月 20 日，经历了 9 轮架构审查。其中影响最大的几轮：

轮次

日期

主要发现

Round 1

3/2

初始 SDK 集成后 12 个修复------SQL 知识库没接入 System Prompt，jank_frame_detail 中 CPU 核数硬编码为 4

Round 3

3/12

架构接线审计------12 处「实现了但没接上」的断连，比如验证管线在 0 findings 时被跳过

Round 7

3/15

Perfetto Stdlib 集成------预加载模块 4→22，Schema Index 708→761

Round 9

3/20

18 天真实 trace 后的生产质量审查------3 P0 + 4 P1 + 5 P2，催生了三层验证系统

### 冷启动 4 层联动 Bug

2026 年 3 月 19 日（commit d5a1d7b3），发现冷启动被错误分类为热启动。追踪后发现这是一个跨 4 层的联动问题：

    Layer A (Perfetto Stdlib): bindApplication 的 ts 比 launchingActivity 早 ~98ms → 被过滤器排除
    Layer B (Skill 逻辑):      startup_events_in_range 的时间过滤与 Layer A 不兼容
    Layer C (10 个下游 Skill):  冗余的 startup_type 过滤条件 → 重分类后返回 0 行
    Layer D (质量门禁):         startup_analysis 的过滤规则和重分类逻辑不同步


修复规模：重写 10 个下游 Skill，新增 4 个启动分析 Skill。这个问题说明在 Skill 依赖链中，上游的一个字段语义错误会逐层放大。

*** ** * ** ***

## 第三部分：三个关键的工程决策

### 决策 1：Scene Classification --- 从全量注入到按需加载

一开始我把 12 个场景（scrolling / startup / ANR / interaction / pipeline / game / memory 等）的分析策略全部塞进 System Prompt，总计 15000+ tokens。逻辑是：Claude 应该知道所有场景的分析方法，这样不管用户问什么都能应对。

实际运行后发现 Claude 会混淆不同场景的术语------在分析滑动时引用了启动阶段的指标，把 VSync 间隔（帧间时序）和 bindApplication（进程初始化）搞混。根本原因是不同场景的术语存在大量重叠，「帧」在滑动场景里是渲染帧，在启动场景里是首帧显示，12 套策略同时出现时 LLM 无法区分上下文。

解决方式是做场景分类，每次只注入一套策略：

    // sceneClassifier.ts --- 12 场景, <1ms 执行
    export function classifyScene(query: string): SceneType {
      const scenes = getRegisteredScenes(); // 从 .strategy.md frontmatter 加载
      const sorted = scenes
        .filter(s => s.scene !== 'general')
        .sort((a, b) => a.priority - b.priority); // ANR(1) → startup(2) → scrolling(3)

      for (const scene of sorted) {
        if (scene.compound_patterns.some(p => p.test(query))) return scene.scene;
        if (scene.keywords.some(k => lower.includes(k))) return scene.scene;
      }
      return 'general';
    }


关键词和优先级声明在每个 .strategy.md 的 YAML frontmatter 中，不硬编码在代码里：

    # scrolling.strategy.md
    ---
    scene: scrolling
    priority: 3
    keywords: [滑动, 掉帧, jank, scroll, fps, 帧率, 卡顿]
    compound_patterns:
      - "(?:分析|看看|检查).*(?:滑动|滚动|列表)"
    ---


添加新场景只需新建一个 .strategy.md 文件。DEV 模式下支持热加载，修改后刷新浏览器即可生效。

调整之后 System Prompt 从 \~15000 tokens 降到 \~4500 tokens，策略混淆的问题没有再出现。新增场景也从改代码变成了新建一个 .md 文件。

当多轮对话积累了较多上下文（分析笔记、历史计划、模式记忆等），System Prompt 可能重新超过 4500 token 预算。这时按优先级逐个丢弃低价值段落：SQL 知识库参考（Claude 可以用 lookup_sql_schema 工具按需查询）→ 历史分析经验 → 历史踩坑记录 → SQL 纠错对 → 子代理协作指引 → 历史分析计划。核心段落（角色、方法论、场景策略、输出格式）不会被丢弃。

### 决策 2：Artifact Store --- 控制返回给 LLM 的数据量

决策 1 解决了 System Prompt 的膨胀问题。但即使场景策略只注入了一套，Agent 在执行过程中每次调用 Skill 仍然会产生大量数据（200+ 行帧数据），这些数据全部放进上下文带来新的问题。

早期版本把 Skill 执行结果（比如 200 行帧数据、487 行阻塞分析）完整返回给 Claude。每个 Skill 结果约 3000 tokens，一次分析调用 5-8 个 Skill，仅 Skill 数据就占 15000-24000 tokens。

token 成本是一方面，更意外的发现是：数据越多，Claude 的输出质量反而越差。面对 200 行帧数据时，它倾向于逐行描述（「帧 1 耗时 12.3ms，帧 2 耗时 15.7ms...」）而不是做模式归纳。我猜测原因是上下文中充斥大量数字后，LLM 的注意力被分散了。

解决方式是把 Skill 结果存入 ArtifactStore，返回给 Claude 的只有紧凑引用（\~440 tokens）------行数、列名和摘要信息。需要详情时，Claude 通过 fetch_artifact 按需分页获取。完整数据通过独立的 SSE（Server-Sent Events）通道发送给前端渲染，不经过 LLM。

    invoke_skill("scrolling_analysis") 执行结果:
      ├── 前端: 全量 DataEnvelope (200 行) → SSE → UI 表格渲染
      │         (DataEnvelope: 自描述的数据合约，包含列名、类型、交互动作，
      │          前端根据 schema 自动渲染表格/图表，不需要针对每个 Skill 写代码)
      └── Claude: 紧凑引用 (~440 tokens)
                  "scrolling_analysis 完成. 概要: 347 帧, jank 率 10.6%
                   art_1 (详情: fetch_artifact('art_1', 'rows', 0, 20))"


**fetch_artifact 的三个粒度：**

级别

返回内容

约 tokens
summary
行数 + 列名 + 首行样本

\~50
rows
分页数据 (offset/limit)

\~200-500
full
完整原始数据

\~3000

调整后每个 Skill 的 token 成本从 \~3000 降到 \~440，8 个 Skill 从 \~24000 降到 \~3520 tokens。Claude 的输出从逐行描述变成了模式归纳，前端仍然能拿到完整数据做表格渲染。

### 决策 3：三层验证 --- 从真实误判中学到的

agentv3 上线 18 天后，我做了一次系统性的质量审查（2026 年 3 月 20 日，commit da63eaf9）。统计结果让我意外：约 30% 的 Agent 结论包含不同程度的误判。

以下是实际遇到的误判案例：

    [案例 1] Agent 将 VSync 对齐偏移标记为 CRITICAL
    实际情况: 现代高刷设备（90Hz/120Hz/144Hz）的 VSync 间隔本身就不是完全固定的，
    存在正常的微小偏移（±0.5ms 量级）。Agent 把这种正常偏移当成了异常

    [案例 2] Agent 将 Buffer Stuffing 帧计入掉帧统计
    实际情况: Buffer Stuffing 表示 App 按时完成了渲染，但 BufferQueue 队列满导致
    生产侧背压。这不是 App 逻辑问题，不应直接算作 App 侧掉帧。
    SmartPerfetto 通过双信号检测处理：默认排除，但如果实际呈现间隔 > 1.5x VSync
    则仍计入感知掉帧

    [案例 3] Agent 将单帧耗时异常标记为 CRITICAL
    实际情况: 孤立的单帧异常不构成模式，需要确认是否重复出现

    [案例 4] Agent 将主线程 Sleeping 占 35% (469ms) 标记为 MEDIUM
    实际情况: 在启动总时长中，469ms 的主线程睡眠占比已经很高，应标记为 HIGH


这些误判有一个共同特点：它们不是逻辑错误，而是 **领域经验的缺失** 。高刷设备上 VSync 微小偏移是正常的、Buffer Stuffing 的延迟发生在管线队列层面而非 App 逻辑、单帧异常不构成模式------这些判断依赖对 Android 图形栈的深入理解，Claude 的训练数据对这些细节覆盖不足。

认识到这一点后，我建立了三层递进验证：

    Layer 1: 启发式检查 (无 LLM 调用)
      --- 正则匹配已知误判模式（VSync 偏移标 CRITICAL、Buffer Stuffing 算掉帧、单帧标 CRITICAL）

    Layer 2: Plan 遵从检查 (无 LLM 调用)
      --- 对照 submit_plan 的步骤，检查结论是否覆盖了所有计划阶段

    Layer 3: 独立模型审查 (使用 Haiku)
      --- 用不同模型检查每个发现是否有数据证据支持，因果链是否完整


验证发现严重问题时，生成 Correction Prompt 让 Claude 修正结论（最多 2 轮）。

**跨会话学习：** 确认的误判模式被持久化到 logs/learned_misdiagnosis_patterns.json，下次分析时自动注入 System Prompt。例如系统学到了：

    {
      "keywords": ["R008", "TTID", "超出", "LOW"],
      "message": "TTID 超出标记为 LOW，但 TTID(1912ms) 超出 dur_ms(1338ms) 43%，
                  应标记为 MEDIUM 或更高",
      "occurrences": 1
    }


> 注：学习到的误判模式不会立即生效。代码中要求 occurrences >= 2 才会进入有效模式集------首次记录只是标记，同一模式第二次出现时才会注入到后续分析的 System Prompt 中，避免孤立事件造成过度矫正。

*** ** * ** ***

## 第四部分：为什么不用标准的 Skill 系统？

### 从 SOP 到 YAML Skill 的设计选择

做性能分析的团队一般都有自己的 SOP（标准操作流程）：滑动卡顿怎么查、启动慢怎么分析、ANR 怎么定位。SOP 通常是一份文档或检查清单，有经验的工程师照着做，新人跟着学。

Anthropic 的 Claude Code 有一套 Skills 系统，本质上是参数化的 Prompt 模板------注入上下文后提交给 Agent 执行。一个自然的想法是把性能分析 SOP 写成这种 Prompt 模板，让 Claude 按 SOP 执行。

我一开始也走了这条路。给 Claude 的 Prompt 是：「查询 frame_timeline 表，找出 jank 帧，分析主线程在 jank 帧期间的状态分布。」

Claude 理解意图没问题，但每次生成的 SQL 不一样。有时候 JOIN 路径写对了（slice → thread_track → thread），有时候直接写 slice.utid------这个列不存在。查出来的结果格式也不固定，有时候 3 列有时候 5 列，前端渲染没法做。

原因很简单：SOP 是给人看的，工程师看到「查 frame_timeline」知道具体该写什么 SQL。LLM 对 Perfetto 的 SQL schema 理解不完整（这些 schema 在训练数据中覆盖有限），每次从 SOP 文本到 SQL 的翻译过程都会引入方差。

SmartPerfetto 的 YAML Skill 采用了不同的思路------不是 Prompt 模板，而是声明式的 SQL 执行单元：

    # YAML Skill: SQL 预定义，结果格式固定
    steps:
      - id: thread_state_distribution
        type: atomic
        sql: |
          SELECT state, SUM(dur) as total_dur,
                 ROUND(SUM(dur) * 100.0 / SUM(SUM(dur)) OVER(), 2) as pct
          FROM thread_state ts
          JOIN thread_track tt ON ts.track_id = tt.id
          WHERE tt.utid = ${main_thread_utid}
            AND ts.ts BETWEEN ${frame_start} AND ${frame_end}
          GROUP BY state ORDER BY total_dur DESC
        display:
          level: detail
          columns:
            - { name: state, type: string }
            - { name: total_dur, type: duration }
            - { name: pct, type: percentage }


两种方式的核心区别在于「谁来写 SQL」。Prompt 模板让 LLM 每次动态生成 SQL，结果格式不可预测，无法做回归测试；YAML Skill 预定义了 SQL 和输出 schema，参数替换后执行，结果格式固定，可以稳定地回归测试和前端渲染。

维度

Prompt 模板 (SOP 式)

YAML Skill (声明式执行)

SQL 来源

LLM 每次动态生成

YAML 预定义，参数替换

结果格式

每次可能不同

固定的列名和类型

可回归测试

不支持

6 条 trace 回归测试全通过

前端渲染

需要解析自由文本

Schema-driven 表格/图表

可组合

不支持

composite skill 调用 atomic skill

厂商适配

需要写不同 Prompt
.override.yaml
覆写 SQL

最终的分工是：Claude 负责理解意图、选择 Skill、推理归因；YAML Skill 负责精确的 SQL 查询和结构化输出。Claude 通过 invoke_skill 调用 Skill，Skill 返回结构化数据，Claude 基于数据做判断。

### 为什么不把每个 Skill 暴露为独立的 MCP Tool？

一个自然的问题是：为什么不直接把 80 个 atomic 分析能力注册为 80 个 MCP Tool，让 Claude 直接调用？

实际试过会发现一个问题：MCP 的 tool list 会随着工具数量线性增长。80 个工具意味着每次 API 调用都要在请求中附带 80 个工具的描述（名称、参数 schema、使用说明），这个固定开销会占据大量 token。更重要的是，当 Claude 面对 80 个工具时，它的选择准确率会下降------工具太多，它不知道该用哪个。

SmartPerfetto 的设计是 Claude 只看到 2 个和 Skill 相关的 MCP Tool：


•invoke_skill(skillId, params) --- 执行指定的 Skill

•list_skills(category?) --- 按场景类别查询可用的 Skill 列表

通过 list_skills(category="scrolling") 按需发现能力，再用 invoke_skill 调用。**2 个 MCP Tool 封装了 158+ 个分析能力，工具列表的 token 开销是固定的。**

另一个好处是 YAML 格式降低了贡献门槛。性能分析专家如果对某个分析场景有经验，可以直接写 YAML Skill 定义 SQL 查询和输出格式，不需要懂 TypeScript 或修改后端代码。修改后在开发模式下刷新浏览器即可生效（热加载），迭代周期在秒级。

### Skill 系统的结构

Skill 数量从项目初期的十几个增长到现在的 158 个，增长的驱动力不是「尽可能多」，而是分析实践中不断遇到新的场景需要覆盖------比如最初只有标准 HWUI 的帧分析，后来遇到 Flutter 应用需要专门的 Skill，再遇到厂商差异需要 override，再遇到启动分析中 JIT、class loading、Binder pool 各自需要独立的检测逻辑。

当前的 Skill 按类型分布如下：

类型

数量

位置

说明
**Atomic**
80
skills/atomic/
单一检测能力（VSync 周期、CPU 拓扑、GPU 频率、GC 事件等）
**Composite**
29
skills/composite/
多步组合分析（如 scrolling_analysis 编排多个 atomic Skill）
**Pipeline**
29
skills/pipelines/
渲染管线检测 + 教学（24+ 种 Android 渲染架构识别）
**Module**
18
skills/modules/
按模块分类的分析（app / framework / hardware / kernel）
**Deep**
2
skills/deep/
深度分析（CPU profiling、callstack 分析）

另有 skills/vendors/ 下 8 个厂商的 .override.yaml（Pixel / Samsung / Xiaomi / Honor / OPPO / Vivo / Qualcomm / MTK），覆盖通用 Skill 中的厂商特定 SQL。

### 分层结果

早期 Skill 的输出是平铺的------一个 Skill 返回一张大表，200 行帧数据混在一起，用户打开就看到全量数据，没有层次感。实际使用中发现工程师的阅读习惯是：先看概要（掉帧率多少、P90 多少），再决定要不要展开看详情，再针对具体帧深钻。

现在 Skill 的输出按层级组织，前端渐进式渲染：

    summary  --- "47 帧卡顿, P90=23.5ms, SEVERE 占 12%"
      │            聚合指标，快速了解全貌
      ▼
    key      --- 关键数据（最重要的指标和发现）
      │            高亮展示
      ▼
    detail   --- 完整的数据列表 (frame_id, duration, jank_type)
      │            可展开的数据表格
      ▼
    hidden   --- 辅助数据（中间计算结果，默认折叠）
                   按需展开查看


Skill 的每个 step 通过 display.level 声明自己的展示层级（实际使用最多的是 detail --- 240 处、key --- 170 处、summary --- 81 处）。前端根据 DataEnvelope 中的列类型（timestamp、duration、percentage、bytes 等）和交互动作（navigate_timeline 跳转到 trace 位置、navigate_range 选中时间范围、copy 复制数据）自动渲染表格和图表------新增一个 Skill，前端不需要写额外的代码。这是 158 个 Skill 而前端代码量仍然可控的关键。

### Step 类型

最初所有 Skill 都只有一种 step：执行一条 SQL。后来遇到需要组合多个 Skill 的场景（比如 scrolling_analysis 需要先查帧数据，再对每个 jank 帧做阻塞分析），以及需要遍历数据行的场景（逐帧诊断），逐步扩展了 step 类型：

Step 类型

说明

使用频次
atomic
单条 SQL 查询，最基础的 step 类型

最常用
skill
引用另一个 Skill 的结果，用于组合分析中复用已有能力

56 处
iterator
遍历数据行，对每行执行子查询

5 个 composite Skill 中使用
diagnostic
诊断步骤，生成结构化的诊断结论

38 处
parallel
并行执行多个 step（代码已支持，尚未在 Skill 中使用）

0
conditional
根据条件选择分支（代码已支持，尚未在 Skill 中使用）

0

iterator 是逐帧分析的核心------比如对 18 个 jank 帧中最严重的 8 个，逐一执行 blocking_chain_analysis，每帧独立分析阻塞原因。parallel 和 conditional 在类型系统中已定义，目前还没有 Skill 使用------这是因为当前的分析场景用 skill 引用 + iterator 遍历已经能覆盖，后续引入更复杂的场景（如多路并行数据采集）时会用到。

### 领域 Skill 举例

以下几个例子说明为什么需要这么多专用 Skill------每个 Skill 背后都有一个「通用方案处理不了」的具体问题。

#### Consumer Jank Detection --- 框架标记 ≠ 用户感知

框架的 jank_type 标记不等于用户感知的掉帧。存在 Hidden Jank------框架标记 jank_type='None' 但用户感知到卡。原因是框架的判定口径和用户的实际感知之间存在差异。

SmartPerfetto 用独立的 consumer_jank_detection Skill 做掉帧判定：通过 VSYNC-sf 间隔的中位数估算实际 VSync 周期，再用 1.5 倍 VSync 周期作为阈值，基于相邻帧的 present_ts 差值（帧实际显示到屏幕的时间戳）判断是否掉帧。不依赖框架标记。

#### 阻塞链分析 --- 跨线程、跨进程的根因追踪

一帧掉帧的根因可能涉及多层因果链：

    帧 42 耗时 62ms (预算 8.33ms)
      └→ 主线程被阻塞 35ms
          └→ 阻塞在 futex_wait (锁竞争)
              └→ 锁持有者是 Binder 线程
                  └→ Binder 线程在等 system_server 响应


blocking_chain_analysis Skill 用 3 步 SQL 提供这条链的关键线索：主线程状态分布（Running / Sleeping / IO 各占多少）→ 唤醒者追踪（通过 waker_utid 找到是谁唤醒了主线程）→ 阻塞函数汇总（futex / binder_wait / io_schedule 各累计多少时间）。这种跨层分析用通用 Prompt 让 Claude 自己写 SQL 很难稳定实现。

#### Flutter 架构分支 --- 不同渲染模式需要不同分析逻辑

Flutter 的两种渲染模式涉及不同的线程，分析时需要看不同的目标：

模式

Jank 分析目标线程

是否经过宿主 RenderThread
**TextureView**
(双管线)

1.ui + 1.raster + RenderThread

是
**SurfaceView**
(单管线)

1.ui + 1.raster

否

如果用标准 HWUI 的分析逻辑去分析 Flutter SurfaceView 应用，会把 1.raster 线程的耗时错误归因到 RenderThread。SmartPerfetto 通过架构检测（24+ 种渲染管线）自动识别 Flutter 应用并切换到专用的 flutter_scrolling_analysis Skill。

#### 厂商覆写 --- 同一指标在不同平台上的字段名不同

高通、联发科、Google Tensor 的 trace 中，相同指标的字段名不同（比如 GPU 频率在高通叫 gpufreq，联发科可能叫 gpu_freq_khz）。.override.yaml 让同一个 Skill 在不同平台上自动适配 SQL，不需要为每个厂商写独立 Skill。

*** ** * ** ***

## 第五部分：SQL 工程

前面讨论的 Skill 系统最终都落到 SQL 查询上------每个 Skill 的 step 执行的是预定义的 SQL。SQL 是 SmartPerfetto 的核心------所有性能数据的获取最终都通过 SQL 查询 trace_processor 完成。这部分展开讨论 SQL 层面的几个工程问题：查询模式设计、官方 stdlib 复用、Schema 索引、结果压缩和纠错学习。

### SQL 查询模式：时间区间 JOIN 和递归分桶

Perfetto trace 的数据本质上是带时间戳和持续时长的事件流。性能分析中最常见的操作是**判断两个事件在时间上是否重叠** ------比如某帧渲染期间，主线程有没有被 Binder 调用阻塞。

YAML Skill 中大量使用的核心 SQL 模式是**时间区间 JOIN** ------判断两个事件是否在时间上重叠。下面这条 SQL 的业务含义是：对于每个掉帧，找出在这帧渲染期间同时发生的阻塞调用（如 GC、Binder、锁），并计算它们重叠了多少毫秒：

    -- 业务含义：掉帧帧和阻塞调用的时间重叠分析
    SELECT
      jf.frame_id,
      b.name as blocking_call,
      -- 计算精确的重叠时长（纳秒级）
      ROUND((MIN(b.ts + b.dur, jf.ts + jf.dur) - MAX(b.ts, jf.ts)) / 1e6, 2) as overlap_ms
    FROM jank_frames jf
    JOIN blocking_calls b
      ON b.ts < jf.ts + jf.dur       -- 阻塞调用的开始 < 帧的结束
      AND b.ts + b.dur > jf.ts       -- 阻塞调用的结束 > 帧的开始
    HAVING overlap_ms > 0.5           -- 过滤掉不足 0.5ms 的微小重叠


> 这里的 MIN(end1, end2) - MAX(start1, start2) 是计算两个区间重叠长度的标准公式。在 Perfetto trace 中，时间戳精度到纳秒，这种区间 JOIN 能精确到 0.001ms 的粒度。

另一个常用模式是**递归 CTE 做时间分桶** 。比如分析启动过程中 CPU 大核/小核的使用分布变化：

    -- 递归生成时间桶（最多 30 个，防止递归失控）
    WITH RECURSIVE buckets AS (
      SELECT 0 as idx, ${start_ts} as bucket_start,
             MIN(${start_ts} + bucket_ns, ${end_ts}) as bucket_end
      UNION ALL
      SELECT idx + 1, bucket_end, MIN(bucket_end + bucket_ns, ${end_ts})
      FROM buckets WHERE bucket_end < ${end_ts} AND idx < 29
    )
    -- 每个时间桶内，统计大核 vs 小核的调度时间
    SELECT
      ROUND(SUM(CASE WHEN core_type IN ('prime','big','medium')
        THEN overlap_dur ELSE 0 END) / 1e6, 2) as big_core_ms,
      ROUND(SUM(CASE WHEN core_type = 'little'
        THEN overlap_dur ELSE 0 END) / 1e6, 2) as little_core_ms
    FROM buckets b
    LEFT JOIN main_thread_sched ms ON ms.ts < b.bucket_end AND ms.ts + ms.dur > b.bucket_start
    GROUP BY b.idx


> _cpu_topology 是 Perfetto stdlib 提供的视图，把 CPU 核心分类为 prime / big / medium / little。递归 CTE 限制最多 30 个桶，防止在极长 trace 上递归失控。

这些 SQL 模式被封装在 YAML Skill 中，通过 ${param|default} 语法接受参数。Claude 不需要自己写这些复杂的时间区间 JOIN------它调用 invoke_skill 传入时间范围和进程名，Skill 负责执行预定义的 SQL 并返回结构化结果。

### Perfetto Stdlib 复用

Perfetto 官方维护了一套 SQL 标准库（stdlib），提供了大量预定义的视图和函数。比如 android_frames 视图封装了帧渲染数据的多表关联逻辑，_android_critical_blocking_calls 内部表汇总了关键阻塞调用。直接使用这些官方抽象，比手写 SQL 从底层表关联要稳定得多。

SmartPerfetto 对 stdlib 的集成经历了几轮迭代：


•**初始阶段：** 只预加载了 4 个 stdlib 模块（android.frames.timeline、android.binder、android.startup.startups、android.input），大部分 Skill 的 SQL 直接查底层表

•**Round 7 (3/15)：** 扩展到 22 个预加载模块，包括 linux.cpu.utilization（CPU 利用率三级视图：system/process/thread）、android.garbage_collection、android.oom_adjuster、slices.with_context 等。这 22 个模块在 trace 加载时由 workingTraceProcessor.ts 批量 INCLUDE，后续 Skill 查询时无需再加载

•**按需发现：** perfettoStdlibScanner.ts 扫描 Perfetto 源码目录自动发现所有可用模块，通过 list_stdlib_modules MCP 工具让 Claude 按需 INCLUDE 非预加载的模块


    // perfettoStdlibScanner.ts --- 扫描 perfetto/src/trace_processor/perfetto_sql/stdlib/
    function scanDirectory(dir: string, prefix: string): string[] {
      // 递归扫描 .sql 文件，转换为模块路径格式 (如 "android.frames")
      // 排除 prelude 目录（这些是自动加载的，不需要手动 INCLUDE）
    }


一个关键教训是：使用 stdlib 的 android_garbage_collection_events 视图比自己 JOIN slice + thread + process 表查 GC 事件要稳定得多------因为 GC 事件的 slice name 在不同 Android 版本中有变化（concurrent mark sweep vs young concurrent copying vs HeapTaskDaemon），stdlib 已经处理了这些兼容性问题。

### SQL Schema Index：让 Claude 知道有什么表可以查

Perfetto trace_processor 包含数百个表和视图，加上 stdlib 的模块，Claude 不可能全部记住。lookup_sql_schema MCP 工具提供了一个搜索接口，让 Claude 按关键词查找相关的表、视图和函数定义。

底层是一个从 Perfetto 源码自动生成的索引文件（perfettoSqlIndex.light.json），包含 **761 个模板** ，每个模板记录了名称、类别、类型（table/view/function）、列定义和参数。

查询时使用分词匹配 + 评分排序：


•名称/类别/描述中包含完整搜索词 → 高分

•多词查询按 token 分别匹配 → 匹配 ≥50% 的 token 才算相关

•表名的下划线分段支持前缀匹配（"frame_time" 匹配 "frame_timeline_slice"）

•返回 top 30 结果

配合 sqlKnowledgeBase.ts 的意图映射，还支持双语查询：用户输入「卡顿」会映射到 ['jank', 'frame', 'dropped'] 等搜索词，输入「启动」会映射到 ['android_startups', 'launch', 'time_to_display']。多个意图同时命中时，分数叠加------比如查询「启动帧卡顿」同时触发 startup 和 jank 两个意图，匹配到两者交集的模板分数最高。

### SQL 结果压缩

当 Claude 使用 execute_sql 直接查询时，可以传入 summary=true 参数触发结果压缩。压缩逻辑在 sqlSummarizer.ts 中实现：

**数值列：** 计算 min、max、avg 和分位数（P50 / P90 / P95 / P99），让 Claude 了解数据分布，不需要看原始行。

**字符串列：** 统计 top 5 值及其出现次数，了解数据的类别分布。

**样本行选择：** 从完整结果中选 10 行有代表性的样本。选择策略是：如果数据中有 dur、latency、jank、count 等和性能相关的列，按该列降序排列取 top 10（最严重的数据通常最有分析价值）；如果没有明确的性能指标列，等间距采样。

    -- 200 行原始结果 (~3000 tokens) 压缩为:
    {
      "totalRows": 200,
      "columnStats": [
        { "column": "dur_ms", "type": "numeric",
          "min": 2.1, "max": 67.3, "avg": 12.8,
          "p50": 9.2, "p90": 23.5, "p95": 35.1, "p99": 62.0 },
        { "column": "jank_type", "type": "string",
          "topValues": [
            { "value": "App Deadline Missed", "count": 87 },
            { "value": "Buffer Stuffing", "count": 45 },
            { "value": "None", "count": 68 }
          ] }
      ],
      "sampleRows": [ /* 10 行最严重的帧数据 */ ]
    }
    // ~500 tokens，压缩率 ~85%


这和前面提到的 Artifact Store 配合使用------Artifact Store 压缩的是 Skill 结果（invoke_skill 返回的数据），SQL Summarizer 压缩的是 Claude 直接执行 SQL 时的结果。两层压缩覆盖了 Agent 获取数据的两条路径。

### SQL 纠错学习

Claude 对 Perfetto 的 SQL schema 不完全熟悉，会写出有错误的查询。以下是实际记录的典型错误（来自 logs/sql_learning/error_fix_pairs.json）：

**错误 1：JOIN 了不存在的列**

Perfetto 的 slice 表没有直接的 utid 列。要关联 slice 和 thread，需要经过 thread_track 中间表：slice.track_id → thread_track.id → thread_track.utid → thread.utid。

    -- 错误: no such column: s.utid
    SELECT s.ts, s.name FROM slice s
    JOIN thread t ON s.utid = t.utid

    -- 修正: 通过 thread_track 中间表
    SELECT s.ts, s.name FROM slice s
    JOIN thread_track tt ON s.track_id = tt.id
    JOIN thread t ON tt.utid = t.utid


**错误 2：列名歧义**

    -- 错误: ambiguous column name: name (slice 和 process 都有 name 列)
    SELECT name, ts FROM slice s JOIN process p ON ...

    -- 修正: 加表名前缀
    SELECT s.name, s.ts FROM slice s JOIN process p ON ...


**错误 3：对 counter 表的数据模型理解有误**

Perfetto 的 counter 表存储的是采样点（时间戳 + 值），不是区间数据，没有 dur 列。

    -- 错误: no such column: c.dur
    SELECT SUM(c.value * c.dur) FROM counter c

    -- 修正: 使用简单平均值或 LEAD 窗口函数
    SELECT AVG(c.value) FROM counter c WHERE ...


这些错误的检测和学习机制是这样的：当 SQL 执行失败时，错误信息和 SQL 被暂存；当后续有 SQL 执行成功时，系统通过 Jaccard 相似度匹配（排除 SQL 结构关键词如 SELECT/FROM/WHERE，以及 Perfetto 通用 token 如 utid/dur/slice）判断是否是同一查询的修正版本。匹配阈值 \>30%，时间窗口 60 秒。匹配成功则生成 error→fix 对并持久化到磁盘。

新分析开始时，最近 10 条纠错对加载到 System Prompt，Claude 在写 SQL 之前就能看到这些已知的坑。纠错对设置 30 天 TTL，过期自动清理------Perfetto 的 SQL schema 会随版本更新变化。

*** ** * ** ***

## 第六部分：开发过程本身的 Harness 演进

最后一个部分稍微跳出产品本身，聊一下开发过程。SmartPerfetto 是用 AI 辅助开发的------从第一行代码到现在，Claude Code 是主要的编程工具。回顾这三个月，我使用 AI 辅助开发的方式本身也经历了几次迭代，和 SmartPerfetto 从 agentv2 到 agentv3 的演进有相似的逻辑。

### AI 辅助开发的几个阶段

先简要说明涉及的工具和概念：


•**Claude Code** ：Anthropic 的 CLI 工具，可以在终端中与 Claude 对话，Claude 能直接读写文件、执行命令。我在开发中一直开启 --dangerously-skip-permissions（危险模式）和 bypass permissions，让 Claude 无需逐次确认即可自主执行文件编辑、命令运行、Git 操作等。这大幅提升了迭代速度------Claude 可以连续执行「改代码 → 跑测试 → 看结果 → 修复 → 再跑」的完整循环而不被权限弹窗打断，代价是需要开发者对 Claude 的操作有足够信任和事后审查

•**Claude Agent SDK** ：Anthropic 提供的 Agent 开发框架，SmartPerfetto 的 agentv3 后端基于它构建。SDK 封装了多轮对话管理、MCP 工具调用循环、上下文自动压缩（auto-compact）等能力，开发者定义工具集和 System Prompt，SDK 驱动 Claude 自主完成多轮分析

•**Plan Mode** ：Claude Code 的规划模式，AI 先输出结构化实施方案（要改哪些文件、改什么、依赖关系），人审查确认后再执行代码修改

•**SuperPower** ：Claude Code 的第三方插件生态，通过 MCP Server 为 Claude Code 注入额外能力。SmartPerfetto 开发中使用了 Chrome DevTools Protocol 插件（直接操控浏览器截图、调试前端）、Playwright 插件（自动化 UI 测试和截图）等。这些插件让 Claude Code 的能力从代码编辑扩展到了浏览器交互和可视化验证

•**Codex + Codex MCP** ：Codex 是 OpenAI 的代码推理模型。通过 Codex MCP Server 集成到 Claude Code 中后，Claude 可以在对话过程中直接调用 Codex 做独立审查------把实施方案发给 Codex，Codex 以只读方式访问代码库，从架构合理性、边界情况、遗漏风险三个角度给出反馈，整个过程不需要离开 Claude Code 的工作流

•**Agent Team** ：Claude Code 支持启动多个子 Agent 并行工作，每个 Agent 可以有独立的工具集和角色定义

•**Skills / Hooks** ：Claude Code 的扩展机制，Skills 是可复用的任务模板（如 /commit、/simplify），Hooks 是在特定事件（如工具调用前后）自动执行的脚本

### 我的实际演进过程

**阶段 1：直接对话**

最早期的开发方式是在 Claude Code 中直接描述需求，让 AI 修改代码。类似于结对编程中一个人说、一个人写。这个阶段人需要逐行审查每次修改，因为 AI 对项目上下文的理解有限，经常做出不符合整体架构的局部修改。

**阶段 2：Plan Mode（SuperPower）**

开始使用 Plan Mode 后，工作流变成：我描述需求 → AI 输出结构化的实施方案（要改哪些文件、每个文件改什么、改动顺序和依赖关系）→ 我审查方案 → 确认后 AI 执行。这把 review 的重心从「逐行看代码」转移到了「审查架构方案」，效率明显提升。

**阶段 3：Plan Mode（SuperPower） + 引入同行 Review（Codex）**

单靠一个 AI 生成方案，容易出现盲区。我开始在 Plan Mode 的方案确定后，把方案发给 Codex 做独立审查。Codex 以只读方式访问代码库，从架构合理性、边界情况、遗漏风险三个角度给反馈。这相当于在 AI 开发流程中引入了 code review 环节。

文章前面提到的 9 轮架构审查，大部分都经过了这个流程。以 Perfetto Stdlib 集成为例（Round 7，3 月 15 日），Codex 审查了 3 轮，累计提出 36 条反馈，其中涉及 stdlib 模块预加载策略、Schema Index 的缓存失效机制等我在方案中遗漏的问题。

**阶段 4：Harness 化的工程流水线**

到后期，开发流程变成了：

    1. 我确定需求和架构方向
    2. Claude Code 在 Plan Mode 下输出实施方案
    3. Codex 以只读模式审查方案，提出反馈
    4. 我评估 Codex 的反馈（不盲从，约 20% 的建议会被驳回并说明理由）
    5. Claude Code 按修正后的方案执行代码修改
    6. 自动运行完整测试：
       - npx tsc --noEmit (类型检查)
       - npm run test:scene-trace-regression (6 条 trace 回归，验证 Skill 数据产出)
       - npm run validate:skills + validate:strategies (Skill/策略合约校验)
       - 对于启动/滑动/Flutter 相关的改动，还会跑真实 Trace 的 E2E Agent 分析：
         用 verifyAgentSseScrolling.ts 脚本加载真实 trace 文件，
         发起完整的 Agent 分析会话，检查 SSE 事件流、工具调用序列、
         最终结论是否覆盖策略中定义的必检项。
         比如滑动场景会检查 Agent 是否执行了 Phase 1.9 根因深钻，
         Flutter 场景会检查 Agent 是否正确识别了 TextureView/SurfaceView 架构
         并调用了 flutter_scrolling_analysis 而不是标准的 scrolling_analysis。
         这一步验证的不是 Skill 能不能跑通，而是 Agent 在面对真实数据时
         的推理路径和结论质量是否符合预期。
         <!-- TODO: 贴真实截图 -->
         <!-- 截图 6: E2E 测试输出 --- verifyAgentSseScrolling.ts 的终端输出，展示 SSE 事件统计和通过/失败状态 -->
    7. 测试不通过 → 分析失败原因（读 session log + metrics）→ 修复 → 重新测试
    8. 测试通过 → /simplify (代码整理)
    9. 最终 Codex review 确认


这个流程中，人的介入集中在第 1 步（需求和架构决策）和第 4 步（评估 review 反馈）。代码细节、测试执行、格式整理由工程流水线完成。

### 和 SmartPerfetto 架构的对应关系

回过头看，我的 AI 辅助开发流程和 SmartPerfetto 的 Agent 分析流程在结构上是相似的：

维度

SmartPerfetto Agent 分析

我的 AI 辅助开发

意图理解

Scene Classifier 识别场景

我确定需求方向

策略注入

.strategy.md 注入分析方法论

Plan Mode 输出实施方案

执行

MCP 工具调用 SQL/Skill

Claude Code 执行代码修改

质量验证

三层 Verifier (启发式+Plan+Haiku)

回归测试 + Codex review

纠正循环

Correction Prompt 让 Claude 修正

测试失败 → 分析 → 修复 → 重跑

跨会话学习

Pattern Memory + SQL 纠错

CLAUDE.md 规则积累 + memory 系统

两个系统的演进方向也一致：**人的介入从执行层逐步上移到决策层。** SmartPerfetto 从固定管线（人定义每一步）到自主推理（人定义目标和约束）；我的开发方式从逐行 review 到审查架构方案。

这不是偶然------Harness Engineering 的核心就是构建足够的工程基础设施（测试、验证、review），使得人可以信任 AI 的执行结果，把注意力放在更高层的决策上。

下图汇总了 SmartPerfetto 的 Harness Engineering 全景------从输入路由到跨会话学习：

![](images/a11-010.png)

<!-- editor-image-text-start 10 -->

**本书编者原图转写与补译（AI 辅助，图 10）**

### 二、按用途逐行完整转写

以下依照原图从上到下的分组、行序整理。每行均包含编号、名称、说明和右侧指标标签；英文中译另列，不改动原文。

#### INPUT ROUTING（输入路由）

##### 01｜场景分类

**说明原文：**  
纯关键词匹配，12 场景，来自 .strategy.md frontmatter。零 LLM 调用，省 ~3500 tokens/轮

**右侧标签原文：**  
<1ms / 12 scenes

**英文及指标中译：**
- `.strategy.md frontmatter`：`.strategy.md` 文件的前置元数据。
- LLM：大语言模型。
- `~3500 tokens/轮`：每轮约 3500 个词元。
- `<1ms / 12 scenes`：小于 1 毫秒／12 个场景。
- “零 LLM 调用”为原图明确给出的零调用条件。

##### 02｜复杂度路由

**说明原文：**  
Hard Rules (70%) + Haiku 分类 (30%)。简单问题走 Quick Path 秒回，复杂问题走 Full 深钻

**右侧标签原文：**  
Quick: 3-5s / Full: 30-90s

**英文及指标中译：**
- Hard Rules (70%)：硬规则（70%）。
- Haiku 分类 (30%)：Haiku 分类（30%）；Haiku 为名称。
- Quick Path：快速路径。
- Full：完整路径。
- `Quick: 3-5s / Full: 30-90s`：快速路径：3—5 秒／完整路径：30—90 秒。
- 路由条件：简单问题走快速路径，复杂问题走完整路径。

#### PROMPT ENGINEERING（提示词工程）

##### 03｜动态 System Prompt

**名称中译：**  
动态系统提示词。

**说明原文：**  
4-Tier 排序 (STATIC → TRACE → QUERY → DYNAMIC) 最大化前缀缓存命中。Token 预算 4500，超限从底部逐级丢弃

**右侧标签原文：**  
~80% cache hit rate

**英文及指标中译：**
- 4-Tier 排序：四层排序。
- `STATIC → TRACE → QUERY → DYNAMIC`：静态 → 追踪 → 查询 → 动态。
- Token 预算 4500：词元预算为 4500。
- `~80% cache hit rate`：约 80% 的缓存命中率。
- 超限处理条件：从底部逐级丢弃。

#### EXECUTION ENGINE（执行引擎）

##### 04｜MCP 工具系统

**说明原文：**  
17 工具 (9 常驻 + 8 条件)。Planning Gate 强制先想再做，REASONING_NUDGE 每步反思

**右侧标签原文：**  
17 tools / 30 max turns

**英文及指标中译：**
- MCP：原图所用技术缩写，图中未展开全称。
- Planning Gate：规划关卡。
- REASONING_NUDGE：推理提示／推理提醒。
- `17 tools / 30 max turns`：17 个工具／最多 30 轮。
- 工具构成：9 个常驻工具，加 8 个条件工具。
- 强制条件：先想再做；每步反思。

##### 05｜SQL 纠错学习

**说明原文：**  
Jaccard 相似度匹配 error→fix 对，跨会话持久化。30 天 TTL，每会话加载最近 10 条

**右侧标签原文：**  
30-day TTL / 10 pairs

**英文及指标中译：**
- SQL：结构化查询语言。
- Jaccard：杰卡德相似度名称。
- `error→fix`：错误→修复。
- TTL：生存时间／有效保留期。
- `30-day TTL / 10 pairs`：30 天有效保留期／10 对。
- 加载条件：每个会话加载最近 10 条。

#### TOKEN EFFICIENCY（词元效率）

##### 06｜Artifact Store

**名称中译：**  
产物存储。

**说明原文：**  
LRU 缓存 + 3 级 fetch (summary/rows/full)。Claude 看摘要 (~440 tokens)，前端看全量 DataEnvelope

**右侧标签原文：**  
~85% token savings

**英文及指标中译：**
- LRU 缓存：最近最少使用缓存。
- 3 级 fetch：三级获取。
- `summary/rows/full`：摘要／行数据／全量。
- Claude：模型名称。
- `~440 tokens`：约 440 个词元。
- DataEnvelope：数据封装体。
- `~85% token savings`：约节省 85% 的词元。
- 信息分配：Claude 看摘要，前端看全量 DataEnvelope。

#### REAL-TIME STREAMING（实时流式传输）

##### 07｜SSE Bridge

**名称中译：**  
SSE 桥接。

**说明原文：**  
200ms 缓冲窗口区分 thought vs answer。SDK stream → 语义化 SSE 事件 → 前端实时渲染

**右侧标签原文：**  
200ms buffer / 7 event types

**英文及指标中译：**
- `200ms`：200 毫秒。
- `thought vs answer`：思考与回答。
- SDK stream：软件开发工具包的数据流。
- SSE：服务器发送事件。
- 原文流程：SDK 数据流 → 语义化服务器发送事件 → 前端实时渲染。
- `200ms buffer / 7 event types`：200 毫秒缓冲／7 种事件类型。

#### DOMAIN KNOWLEDGE（领域知识）

##### 08｜YAML Skill 系统

**名称中译：**  
YAML 技能系统。

**说明原文：**  
165+ 声明式技能，L1-L4 四层结果。厂商覆写 (.override.yaml) 适配 8 大平台

**右侧标签原文：**  
165+ skills / 8 vendors

**英文及指标中译：**
- YAML：数据序列化格式名称。
- Skill：技能。
- `165+`：165 个以上。
- `L1-L4`：第 1 层至第 4 层。
- `.override.yaml`：原图印出的厂商覆写文件名形式，按原样保留。
- `165+ skills / 8 vendors`：165 个以上技能／8 家厂商。
- 注意：说明正文印的是“**四层结果**”，此处不改写为其他词。

##### 09｜Sub-Agent 专家

**名称中译：**  
子代理专家。

**说明原文：**  
3 个专家 (frame/system/startup)，并行深钻。120s 超时，bestEffort 模式不阻塞主分析

**右侧标签原文：**  
3 experts / 8 turns each

**英文及指标中译：**
- `frame/system/startup`：帧／系统／启动。
- `120s`：120 秒。
- bestEffort：尽力而为模式。
- `3 experts / 8 turns each`：3 个专家／每个 8 轮。
- 超时条件：120 秒。
- 明确否定：bestEffort 模式“**不阻塞主分析**”。

#### QUALITY ASSURANCE（质量保证）

##### 10｜三层验证

**说明原文：**  
启发式 (regex) + Plan 遵从 + Haiku 独立审查。纠正循环最多 2 轮，拦截 ~30% 误诊

**右侧标签原文：**  
~30% false positives caught

**英文及指标中译：**
- regex：正则表达式。
- Plan 遵从：计划遵从。
- Haiku 独立审查：由 Haiku 独立审查。
- `~30% false positives caught`：捕获约 30% 的假阳性（误报）。
- 纠正循环上限：最多 2 轮。
- 正文使用“误诊”，右侧英文使用“false positives”，分别按原图保留，不替换为同一表述。

#### LEARNING & MEMORY（学习与记忆）

##### 11｜跨会话学习

**说明原文：**  
Pattern Memory (正向+负向) + SQL Error-Fix Pairs + Misdiagnosis Learning。越用越准

**右侧标签原文：**  
90-day TTL / 30 patterns

**英文及指标中译：**
- Pattern Memory：模式记忆。
- SQL Error-Fix Pairs：SQL 错误—修复对。
- Misdiagnosis Learning：误诊学习。
- `90-day TTL / 30 patterns`：90 天有效保留期／30 个模式。
- 记忆范围明确包括“正向+负向”。

### 三、页脚与背景标识

**页脚原文：**  
SmartPerfetto — AI-driven Perfetto Analysis Platform | Harness Engineering Deep Dive

**完整中译：**  
SmartPerfetto——人工智能驱动的 Perfetto 分析平台｜Harness 工程深度解析。

**右下角标识原文：**  
公众号 · Android Performance

**中译：**  
公众号 · Android 性能。

该处带微信样式图标，属于来源／品牌标识，不是技术栈步骤。深色渐变底色、彩色圆角行框及数字配色为视觉装饰。

<!-- editor-image-text-end 10 -->


## 结语

回顾这三个月的迭代，从 agentv2 的 13 步固定管线到 agentv3 的自主推理，从约 30% 误判率到三层验证，从 15000 tokens 的 System Prompt 到 4500 tokens 的按需加载------每一步变化都有具体的失败经历在推动。

做完这个项目之后，我对 AI Agent 应用开发有两个体会。

第一个是：主要工作量不在 LLM API 调用本身，而在围绕 LLM 的工程基础设施：


•System Prompt 怎么组织，才能让 LLM 不混淆上下文？→ 场景分类 + 按需加载 + Token 预算

•怎么控制 LLM 的执行顺序，让它先想再做？→ Planning Gate + Hypothesis 提交

•返回多少数据给 LLM 合适？→ Artifact Store，给摘要而不是全量

•怎么发现和拦截 LLM 的领域误判？→ 三层验证 + Correction 循环

•怎么保证数据查询的精度？→ YAML Skill (声明式 SQL) + SQL 纠错学习

•怎么适配不同渲染架构和芯片平台？→ 架构检测 + 厂商覆写

第二个体会是：**Agent 的「环境」比 prompt 的措辞重要得多。** agentv3 初期我花了不少时间调整 System Prompt 的用词和格式，后来发现真正影响 Agent 输出质量的不是 prompt 怎么写，而是给它什么工具、返回什么数据、施加什么约束。三个具体的例子：


•加了 submit_plan 门控后，Claude 不再没有方向地查 SQL（之前会出现连续 SELECT * FROM slice → SELECT * FROM thread 的无目的查询），分析路径变得有组织

•加了 ArtifactStore 后，Claude 接收到的数据从 200 行降到摘要引用，推理的聚焦度明显提升

•加了 lookup_knowledge 工具后，根因分析的深度从「主线程阻塞」推进到「Binder 对端 system_server 因 CPU 被调度到小核导致响应延迟」

这些改进都不是通过调整 prompt 文字实现的，而是通过改变 Agent 的工具集和数据环境实现的。如果我要给做 AI Agent 应用的工程师一个建议，就是把精力放在工具设计和数据控制上，而不是 prompt engineering 上。

### 后续方向

当前的 SmartPerfetto 是一个交互式分析工具，还远远没有达到可以发布的程度，所以目前还是**闭源** 的，由我个人在负责开发。后续的工程方向包括：


•**厂商深度接入** --- 当前 8 个厂商的 .override.yaml 只覆盖了核心 Skill。更多厂商专属指标（高通 Snapdragon Profiler 数据、联发科 MAGT 信号、三星 GameOptimizing 服务）需要逐一对接

•**CI 集成 + 批处理** --- 从交互式分析到 CI Pipeline 中自动分析每次构建的性能回归。包括无人值守模式、结果对比基线、自动标记 regression

•**E2E 验证框架** --- 当前的 6 条 trace 回归测试验证 Skill 产出数据的正确性，但不验证 Agent 的结论质量。需要建立 E2E 验证：给定 trace + 已知根因 → 检查 Agent 是否正确定位

•**代码库接入** --- 将 trace 中的 slice/function 映射回源码位置，结合 git blame 定位变更引入点

**在合适的时候本工具会开源处理（因为各个大厂内部都在做了，所以开源出来大家集思广益，共同开发），对进度感兴的同学可以加我微信进群聊或者私聊。**

![](images/a11-011.png)

<!-- editor-image-text-start 11 -->

**本书编者原图转写与补译（AI 辅助，图 11）**

该图为来源标志或头像，没有承载教程、代码或图表的可读文字。

<!-- editor-image-text-end 11 -->


**Android Performance**

分享 Android 系统和 App 的性能优化知识、开发技巧、Android 开发工具、性能优化工具、Android \&\& Linux 系统开发等

133篇原创内容

<br />

公众号  

，

*** ** * ** ***


参考链接

\[1\] 《Building Effective Agents》: https://www.anthropic.com/research/building-effective-agents



