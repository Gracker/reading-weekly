# 深度调研：perfetto-mcp

**调研时间：** 2026-04-15 18:09 GMT+8
**调研耗时：** 约 35 分钟
**调研人：** OpenClaw SubAgent
**本地知识库命中：** `memory/2026-02-24-0621.md`（Perfetto multi-trace 调研）、`Android-Internal-Wiki/src/part3-tools/ch13-perfetto/02-trace-capture.md`、`Android-Internal-Wiki/src/part3-tools/ch14-other-tools/02-simpleperf.md`、多篇 SmartPerfetto 相关论文精读笔记

---

## 摘要

perfetto-mcp 是 antarikshc 开源的一个 MCP（Model Context Protocol）Server，通过 FastMCP 框架封装 Perfetto TraceProcessor Python API，将自然语言转换为 SQL 分析工具。本质是一个参数化 SQL 模板的薄封装层——核心资产不是算法，而是 12 个工具的 docstring 和 `Perfetto-MCP-Concepts.md` 这套显式写给 LLM 的分析知识。

> **编者注（内部决策/配置隔离）**：以下内容为原作者结合自身项目与本地环境做出的判断，属内部调研决策记录，不作为本书的公开结论或通用建议。原文保留在此仅供对照。

**对 Gracker 的核心结论：** perfetto-mcp 不值得直接依赖，但极其值得借鉴其"把方法论封装成 MCP 工具"的包装思路。真正高 ROI 的动作是借鉴 perfetto-mcp 的设计，将 AIW / SmartPerfetto 沉淀的经验构建为 SmartPerfetto MCP，直接服务 Claude Code / Codex / Cursor 工作流。

---

## 目录

1. 背景与问题定义
2. 项目概述
3. 技术架构解析
4. 核心资产：LLM 专属知识层
5. 工具设计与实现模式
6. 版本元数据不一致性问题
7. 能力边界与局限性
8. 对 Gracker 的可执行建议
9. 关键发现
10. 参考资料

---

## 1. 背景与问题定义

> **编者注（内部决策/配置隔离）**：以下内容为原作者结合自身项目与本地环境做出的判断，属内部调研决策记录，不作为本书的公开结论或通用建议。原文保留在此仅供对照。

### 1.1 本地知识基础

本次调研并非从零开始。Gracker 在 2026-02-24 已对 Perfetto multi-trace 功能做过深度调研，结论是：单 trace 同采（`linux.ftrace` + `linux.perf`）适合因果闭环，多文件同开适合补充火焰图和交叉验证。[1]

同时，Android-Internal-Wiki 已系统性沉淀 Perfetto Trace Capture（§13.2）、simpleperf（§14.2）等章节，构成 Android 性能分析的方法论基础。SmartPerfetto 相关的多篇论文精读（性能问题对比研究[2]、CoTools 冻结LLM工具学习[3]）也已梳理出工具化 Trace 分析的场景和优先级。

### 1.2 本次调研的真正问题

本次调研的问题不是"perfetto-mcp 做了什么"，而是：**它值不值得 Gracker 纳入工作流，以及它能给 SmartPerfetto 发展带来什么启示。**

这个问题的答案必须从源码层面回答，而不是读 README 的功能列表。

---

## 2. 项目概述

### 2.1 基本信息

| 属性 | 值 |
|------|-----|
| GitHub | [antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp) |
| License | Apache 2.0 |
| pyproject.toml 版本 | **0.1.4** [4] |
| `__init__.py` 版本 | **0.1.0** [5]（版本不一致）|
| pyproject.toml requires-python | `>=3.10` [4] |
| README.md Python 前置条件 | **Python 3.13+** [6]（与 pyproject 不一致）|
| 核心依赖 | `mcp[cli]>=1.12.1`, `perfetto>=0.14.0`, `protobuf<5` [4] |

### 2.2 支持的 LLM 客户端

README 明确列出四家集成方式，通过 `uvx perfetto-mcp` 暴露 MCP server [6]：

- **Cursor**：通过 `~/.cursor/mcp.json` 配置，支持 Deep Link 安装
- **Claude Code**：`claude mcp add perfetto-mcp --scope user` 或修改 `~/claude.json`
- **VS Code**：`.vscode/mcp.json` 或 MCP: Add Server 命令，Copilot Chat Agent 模式可用
- **Codex**：`~/.codex/config.toml` 配置段

所有工具均要求两个强制参数：`trace_path`（Perfetto trace 文件绝对路径）和 `process_name`（目标进程名）。[6]

---

## 3. 技术架构解析

### 3.1 整体架构

perfetto-mcp 的架构是一个典型的 FastMCP 薄封装层，共 5 层：

```
┌─────────────────────────────────────────┐
│  LLM Client (Cursor/Claude Code/...)  │  ← 自然语言输入
├─────────────────────────────────────────┤
│  MCP Protocol (uvx perfetto-mcp)       │  ← NL → 工具选择
├─────────────────────────────────────────┤
│  FastMCP Server (server.py, 649行)     │  ← 12个工具注册
├─────────────────────────────────────────┤
│  BaseTool (base.py, 170行)             │  ← 连接管理 + JSON envelope
├─────────────────────────────────────────┤
│  ConnectionManager (connection_manager, 177行) │  ← 单trace持久连接
├─────────────────────────────────────────┤
│  TraceProcessor Python API              │  ← perfetto>=0.14.0
└─────────────────────────────────────────┘
```

`server.py` 创建 `FastMCP("Perfetto MCP")`，初始化 `ConnectionManager`，实例化 12 个 Tool 类，通过 `@mcp.tool()` 逐一注册。[7]

### 3.2 连接管理层（ConnectionManager）

`connection_manager.py` 的设计是整个架构的核心工程决策之一：**单 trace 持久连接**[8]。

```python
class ConnectionManager:
    def __init__(self):
        self._current_trace_path: Optional[str] = None
        self._current_connection: Optional[TraceProcessor] = None
        self._lock = threading.Lock()  # 线程安全
        self._trace_processor_bin_path = self._read_trace_processor_bin_path()
```

关键设计决策：

1. **相同路径复用**：当 `get_connection(trace_path)` 被调用且路径与当前相同时，直接返回现有连接，避免重复初始化开销
2. **自动重连**：在 `base.py` 的 `execute_with_connection` 中实现错误检测 + 自动重连逻辑 [9]
3. **本地 binary 可选**：`PERFETTO_MCP_TRACE_PROCESSOR_BIN_PATH` 环境变量允许离线场景指定本地 `trace_processor_shell` 路径 [8]
4. **连接超时**：`load_timeout=30` 秒 [8]

### 3.3 基础工具类（BaseTool）

`base.py` 最重要的两个设计：

**A. 统一 JSON Envelope**

所有工具返回值统一封装为 JSON Envelope，不直接暴露原始 SQL 结果：

```python
def _make_envelope(self, *, trace_path, process_name, success, result, error):
    return {
        "processName": process_name or "not-specified",
        "tracePath": trace_path,
        "success": success,
        "error": error,
        "result": result or {},
    }
```

这个设计让 LLM 每次调用都能获得一致的结构化响应，降低解析成本。[9]

**B. 自动重连机制**

```python
def execute_with_connection(self, trace_path, operation):
    try:
        tp = self.connection_manager.get_connection(trace_path)
        return operation(tp)
    except (ConnectionError, Exception) as e:
        if self._should_retry_on_error(e):
            tp = self.connection_manager._reconnect(trace_path)
            return operation(tp)
        raise e
```

### 3.4 12 个工具清单

| 工具名 | 功能域 | SQL 查询数 | SQL token 数 |
|--------|--------|-----------|-------------|
| `find_slices` | Slice 探索 | 3 | 11 |
| `execute_sql_query` | 自由 SQL | 1 | 2 |
| `detect_anrs` | ANR 检测 | 1 | 4 |
| `anr_root_cause_analyzer` | ANR 根因 | 4 | 8 |
| `cpu_utilization_profiler` | CPU 利用率 | 3 | 7 |
| `detect_jank_frames` | 帧检测 | 2 | 12 |
| `frame_performance_summary` | 帧性能汇总 | 1 | 5 |
| `memory_leak_detector` | 内存泄漏 | 2 | 7 |
| `heap_dominator_tree_analyzer` | 堆分析 | 2 | 16 |
| `thread_contention_analyzer` | 线程竞争 | 7 | 26 |
| `binder_transaction_profiler` | Binder 事务 | 2 | 15 |
| `main_thread_hotspot_slices` | 主线程热点 | 2 | 6 |

注：SQL 查询数 / token 数通过 AST 分析各工具文件中的 `tp.query()` 调用和 SQL 关键字计数。[10]

### 3.5 MCP 资源层

除 12 个工具外，项目还注册了两个 MCP Resource：

- `resource://perfetto-mcp/concepts`：指向 `docs/Perfetto-MCP-Concepts.md`，通过 `importlib.resources` 从打包文件中读取，dev 模式 fallback 到源码目录
- `resource://perfetto-docs/trace-analysis-getting-started`：指向官方 Perfetto 文档 URL

`pyproject.toml` 中有一行关键配置 [4]：

```toml
[tool.hatch.build.targets.wheel.force-include]
"docs/Perfetto-MCP-Concepts.md" = "perfetto_mcp/docs/Perfetto-MCP-Concepts.md"
```

这意味着 `Perfetto-MCP-Concepts.md` 不是 README 式的文档，而是**被强制打包进 wheel 分发的 LLM 专属知识文件**。

---

## 4. 核心资产：LLM 专属知识层

### 4.1 工具 docstring 是核心资产

通过 AST 分析 `server.py` 中 12 个工具函数的 docstring，得到以下数据：

| 工具 | docstring 字符数 | docstring 行数 |
|------|----------------|--------------|
| `thread_contention_analyzer` | 2803 | 57 |
| `detect_anrs` | 2130 | 41 |
| `anr_root_cause_analyzer` | 1765 | 33 |
| `binder_transaction_profiler` | 1733 | 39 |
| `execute_sql_query` | 1658 | 32 |
| `memory_leak_detector` | 1521 | 36 |
| `heap_dominator_tree_analyzer` | 1496 | 38 |
| `cpu_utilization_profiler` | 1378 | 30 |
| `frame_performance_summary` | 1347 | 31 |
| `detect_jank_frames` | 1317 | 32 |
| `find_slices` | 1049 | 21 |
| `main_thread_hotspot_slices` | 740 | 15 |
| **合计** | **18,937** | — |

`server.py` 总字符数 28,987，工具 docstring 占了约 **65%**。换言之，这个项目的真正代码量远小于其面向 LLM 的知识量。[7]

### 4.2 Perfetto-MCP-Concepts.md

`docs/Perfetto-MCP-Concepts.md` 共 329 行、14,739 字符，分为以下章节 [11]：

- **Architecture & Data Model**：Slices、Counters、Thread States、Flows、Track Hierarchy
- **Essential SQL Tables & Queries**：核心表（slice、thread_state、sched_slice、android_anrs 等）+ 示例 SQL
- **Mental Model**：面向 LLM 的 Perfetto 整体思维模型
- **ANR Deep Dive**：检测流程、Thread States 解释、常见 ANR 模式
- **Performance Analysis Patterns**：帧生产管线、Jank 检测、内存压力指标
- **System Components Analysis**：system_server 服务、Binder IPC 分析
- **Systematic Analysis Methodology**：初始评估 checklist、ANR/Jank/Memory 调查工作流
- **Repeatable analysis workflow**：8 步可复现分析流程
- **Quick triage checklist (for the LLM)**：面向 LLM 的快速分诊问题清单
- **ANR Timeout Reference** + **Frame Timing Targets**：量化参考表

这是**显式为 LLM 写的分析知识库**，不是 API 文档。例如"Quick triage checklist (for the LLM)"章节标题直接说明其目标读者是 LLM 而非人类。

### 4.3 docstring 内容结构

每个工具 docstring 并非简单描述参数，而是包含：

1. **USE THIS WHEN**：何时应该调用此工具
2. **PROVIDES / CAPABILITIES**：工具输出什么
3. **PARAMETERS**：完整参数说明（含类型、默认值、合法值）
4. **OUTPUT**：返回结构（含 JSON 字段解释）
5. **INTERPRETATION**：如何解读结果
6. **NEXT STEPS / FOLLOW-UP**：后续工具建议
7. **LIMITATIONS / NOTES**：能力边界和 fallback 说明

以 `detect_anrs` docstring 为例（约 2130 字符），包含 ANR 类型超时参考表、GC 压力分析逻辑、多 ANR 系统性问题判断。[12]

### 4.4 "NL → SQL" 的本质

README 声称"Natural Language → SQL"，但源码分析揭示了更准确的路径：

```
NL → MCP tool selection → Python SQL template / direct SQL execution
```

`find_slices` 的实现是典型例证：通过 Python 动态拼接 SQL（`WHERE` 子句 + `WITH CTE` + `GROUP BY`），配合 `quantile(dur, 0.5)` PerfettoSQL 扩展函数，参数化生成 SQL 后交 TraceProcessor 执行。[13]

真正的"NL → SQL 翻译"发生在**外部 LLM 客户端**（Claude Code/Cursor）根据 docstring 理解工具能力后，选择合适的工具并组织参数。perfetto-mcp 本身不包含任何 LLM 推理逻辑。

---

## 5. 工具设计与实现模式

### 5.1 参数化 SQL 模板模式

以 `find_slices` 为代表，展示完整实现风格：

```python
# 动态 WHERE 子句构建
clauses.append(f"UPPER(s.name) LIKE UPPER('%{safe_pattern}%')")
if process_name:
    clauses.append(f"UPPER(p.name) LIKE UPPER('{proc_like}')")
if main_thread_only:
    clauses.append("th.is_main_thread = 1")

# CTE 拼接 SQL
base_cte = (
    "WITH slice_rows AS ("
    "  SELECT s.id, s.ts, s.dur, s.depth, s.category, s.track_id, s.name AS slice_name,
"
    "         tr.name AS track_name,
"
    "         th.name AS thread_name, th.tid, th.is_main_thread,
"
    "         p.name AS process_name, p.pid
"
    "  FROM slice s
"
    "  JOIN track tr ON s.track_id = tr.id
"
    "  LEFT JOIN thread_track ttr ON s.track_id = ttr.id
"
    "  LEFT JOIN thread th ON ttr.utid = th.utid
"
    f"  {where_sql}
"
    ")
"
)
```

所有工具都遵循：参数验证 → SQL 模板拼接 → `tp.query()` 执行 → 结果格式化返回的模式。[13]

### 5.2 Fallback 模式

`find_slices` 实现了优雅的 percentile fallback：

```python
try:
    for row in tp.query(agg_with_percentiles):
        aggregates.append(_collect_aggs(row))
except Exception as e:
    if "no such function" in msg and "quantile" in msg:
        notes.append("Percentile functions unavailable; p50/p90/p99 set to null")
    # Fallback without percentiles
    for row in tp.query(agg_fallback):
        aggregates.append(_collect_aggs(row))
```

当 TraceProcessor 版本不支持 `quantile()` 时，自动降级到不含百分位的聚合查询。[13]

### 5.3 `INCLUDE PERFETTO MODULE` 高级用法

`thread_contention_analyzer` 使用了 PerfettoSQL 的标准库模块：

```sql
INCLUDE PERFETTO MODULE android.monitor_contention;

WITH events AS (
  SELECT * FROM android_monitor_contention WHERE ...
)
SELECT blocked_thread_name, blocking_thread_name, short_blocking_method_name,
       COUNT(*) as contention_count, SUM(dur)/1e6 as total_blocked_ms, ...
FROM events GROUP BY ...
```

当 `android.monitor_contention` 数据不可用时，自动回退到基于 `thread_state` 的调度推断逻辑。[14]

### 5.4 `execute_sql_query` 的安全设计

自由 SQL 工具使用_guardrail_模式限制查询规模：

```python
# query_helpers.py
DEFAULT_MAX_SCRIPT_BYTES = 1_000_000   # 1MB
DEFAULT_MAX_STATEMENTS = 200            # 最多 200 条语句

def is_valid_perfetto_sql(sql_script, *, max_bytes, max_statements):
    # 超过限制则拒绝
    if size_bytes > max_bytes:
        return False, f"SQL script exceeds max size"
    if count > max_statements:
        return False, f"SQL script has {count} statements"
    return True, None
```

同时注释明确写道："Execute the script as-is (no automatic LIMIT)"[15]——这是一个有意的设计决策，复杂分析场景不应被 LIMIT 截断。

---

## 6. 版本元数据不一致性问题

### 6.1 三处版本冲突

| 文件 | 属性 | 值 |
|------|------|-----|
| `pyproject.toml` | project version | **0.1.4** [4] |
| `src/perfetto_mcp/__init__.py` | `__version__` | **0.1.0** [5] |
| `README.md` | Python 前置条件 | **Python 3.13+** [6] |
| `pyproject.toml` | requires-python | **>=3.10** [4] |

**影响：** `pip install perfetto-mcp` 不会报 Python 版本错误（因为 >=3.10），但 README 引导用户安装 3.13+，造成潜在的用户困惑。

---

## 7. 能力边界与局限性

### 7.1 单 trace 是核心限制

`ConnectionManager` 只维护一个 `_current_connection`，即**同时只能分析一个 trace 文件**。[8]这意味着：

- 无法同时对比两个版本的启动性能 trace
- 无法做跨机多 trace 对比分析
- 批量回归测试场景需要串行切换路径

这与 Gracker 2026-02-24 调研得出的"多 trace 对比"需求形成直接矛盾。[1]

### 7.2 多 trace 对比能力的根本缺失

项目没有：
- `trace_paths` 参数（多文件路径）
- Trace comparison / diff 功能
- 批量回归测试接口
- 厂商定制问题适配框架

Perfetto UI 的 multi-trace 功能在项目层面没有对应的 MCP 工具封装。[1]

### 7.3 对资深工程师价值有限

对于已掌握 Perfetto SQL 的工程师：
- `execute_sql_query` 提供了完全手写 SQL 的出口
- 12 个预置工具的功能等同于 SQL 模板合集
- 新手需要的手把手引导（docstring + concepts.md），对有经验者反而是噪声

### 7.4 工程成熟度

项目处于早期阶段（版本 0.1.x），工程上存在：
- 版本号不同步（元数据不一致）
- Python 版本声明矛盾
- 缺少对 android.heapprofd 的专项工具（只有 `memory_leak_detector` 和 `heap_dominator_tree_analyzer` 两个通用工具）

---

> **编者注（内部决策/配置隔离）**：以下内容为原作者面向自身环境与本地配置做出的选型、实施或落地判断，属于内部调研决策记录，不作为本书的公开结论或通用建议。原文保留在此仅供对照。

## 8. 对 Gracker 的可执行建议

### 8.1 不建议直接依赖 perfetto-mcp

理由按优先级排列：

1. **单 trace 限制**与 Gracker 的多 trace 对比需求不匹配
2. **版本元数据混乱**表明项目工程成熟度不足以支撑生产级依赖
3. **12 个工具本质是 SQL 模板**，Gracker 已有 AIW 的方法论积累，可以构建更贴合自身场景的工具集

### 8.2 借鉴 perfetto-mcp 的核心思路（高优先级）

**可复制的设计模式：**

**A. docstring 即工具说明书**

perfetto-mcp 的 12 个工具 docstring 平均 1578 字符，内容包含使用时机、参数说明、输出格式、解读指南和后续步骤。这套格式可以直接迁移到 SmartPerfetto 工具开发中。

**B. `Perfetto-MCP-Concepts.md` 的 LLM 知识库模式**

"显式给 LLM 写文档"的思路值得直接借鉴。SmartPerfetto 可以维护一份 `SmartPerfetto-MCP-Concepts.md`，包含：
- Android 性能问题的 Trace 诊断思维模型
- ANR / Jank / 内存 / 启动 / 功耗的 8 步调查工作流
- Gracker 沉淀的 Trace 案例经验（来自 AIW §7.4 典型场景分析）
- Perfetto SQL 常用模板

**C. JSON Envelope 统一响应格式**

BaseTool 的 Envelope 模式（`success` + `error` + `result` 三字段）是一个可复用的 LLM 友好响应规范。

**D. Fallback 降级设计**

`find_slices` 的 percentile fallback 和 `thread_contention_analyzer` 的 monitor_contention → scheduler 降级逻辑，展示了如何在保持单一工具接口的同时处理数据可用性问题。

### 8.3 SmartPerfetto MCP 路线图建议

结合 Gracker 的 AIW 积累（§13.2 Trace 抓取 + §14.2 simpleperf）和 perfetto-mcp 的可借鉴点，建议分阶段构建：

**第一阶段（1-2 周，可执行）：**
- 将 AIW 中已验证的 Trace 分析 SQL 模板封装为 5-8 个 MCP 工具
- 参考 perfetto-mcp 的 docstring 格式，写面向 LLM 的工具说明
- 优先覆盖：ANR 分析（复用 §9.6 Notification 性能与 ANR）、Jank 帧检测、启动阶段分析

**第二阶段（1 个月）：**
- 引入多 trace 对比能力（超越 perfetto-mcp 的单 trace 限制）
- 构建 SmartPerfetto-MCP-Concepts.md，整合 AIW 全部场景章节的方法论
- 对接 Claude Code / Codex，实现"上传 trace → AI 自动分析 → 输出报告"闭环

**第三阶段（长期）：**
- 工具化沉淀：每解决一个真实性能问题，将方法论固化为 MCP 工具
- 形成 Gracker 专属的工具库，差异化于 perfetto-mcp 的通用方案

---

## 9. 关键发现

**1. perfetto-mcp 的核心资产是面向 LLM 的知识，而非代码算法。**

12 个工具 docstring（18,937 字符）+ `Perfetto-MCP-Concepts.md`（14,739 字符）= 33,676 字符的 LLM 专属知识，而 `server.py` 总共只有 28,987 字符。项目把大部分工程投入放在了"如何让 LLM 理解 Perfetto"而非"如何实现新的分析算法"上。[7][11]

**2. NL → SQL 的真实路径是"NL → MCP tool selection → Python SQL template"。**

perfetto-mcp 自身不包含任何 NL 理解或 SQL 生成逻辑。真正的推理发生在外部 LLM 客户端根据工具 docstring 选择工具、构造参数后，由 Python 动态拼接参数化 SQL 模板并执行。[7][13]

**3. 单 trace 持久连接是其核心架构决策，也是核心能力边界。**

`ConnectionManager` 只维护一个 trace 连接，不支持多文件对比。这使 perfetto-mcp 非常适合单 trace triage 场景，但无法支持 Gracker 2026-02-24 调研指出的多 trace 对比和回归测试需求。[1][8]

**4. 项目处于早期阶段（0.1.x），版本元数据存在三处不一致。**

`__init__.py` 版本 0.1.0 vs pyproject.toml 0.1.4 vs README 要求 Python 3.13+ vs pyproject.toml requires-python >=3.10。这表明项目尚未建立规范的版本发布流程，不适合作为稳定生产依赖。[4][5][6]

**5. 对 Gracker 真正高价值的，是借鉴其"把方法论封装成 MCP 工具"的包装思路。**

AIW（Android-Internal-Wiki）已积累大量性能分析方法论，SmartPerfetto 论文验证了工具化 Trace 分析的需求。perfetto-mcp 证明了"docstring + LLM 知识库 + 参数化 SQL 模板"这一组合的可行性。Gracker 应当构建自己的 MCP 工具集，而不是依赖这个通用但不贴合自身场景的项目。[2][3]

---

## 10. 参考资料

[1] [memory/2026-02-24 Perfetto multi-trace 调研](memory/2026-02-24-0621.md) — 本地：Gracker 历史调研记录，明确单 trace 同采 vs 多文件同开的适用边界 [本地]

[2] [论文精读：Android-性能问题对比研究 03-精读.md](Obsidian/论文/Android-2026-03-09-性能问题对比研究/03-精读.md) — 本地：验证了 SmartPerfetto 价值定位，指出 63.41% 问题缺乏工具 [本地]

[3] [论文精读：CoTools冻结LLM工具学习 03-精读.md](Obsidian/论文/AI-2026-03-13-CoTools冻结LLM工具学习/03-精读.md) — 本地：SmartPerfetto 工具池设计思路，CoTools 的工具选择机制可借鉴 [本地]

[4] [pyproject.toml — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/pyproject.toml) — 一手：项目版本 0.1.4，requires-python >=3.10，强制打包 concepts.md 到 wheel [源码]

[5] [src/perfetto_mcp/__init__.py — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/src/perfetto_mcp/__init__.py) — 一手：版本 0.1.0，与 pyproject.toml 不一致 [源码]

[6] [README.md — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/README.md) — 一手：支持 Cursor/Claude Code/VS Code/Codex，要求 Python 3.13+ [源码]

[7] [src/perfetto_mcp/server.py — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/src/perfetto_mcp/server.py) — 一手：649 行，FastMCP 实例化 12 个工具，docstring 共 18,937 字符 [源码]

[8] [src/perfetto_mcp/connection_manager.py — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/src/perfetto_mcp/connection_manager.py) — 一手：单 trace 持久连接，PERFETTO_MCP_TRACE_PROCESSOR_BIN_PATH 支持，30s load_timeout [源码]

[9] [src/perfetto_mcp/tools/base.py — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/src/perfetto_mcp/tools/base.py) — 一手：BaseTool 的 execute_with_connection + run_formatted JSON Envelope 统一响应模式 [源码]

[10] AST 分析结果（本地脚本执行）：12 个工具的 `tp.query()` 调用计数和 SQL token 统计 — 一手

[11] [docs/Perfetto-MCP-Concepts.md — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/docs/Perfetto-MCP-Concepts.md) — 一手：329 行、14,739 字符，显式面向 LLM 的 Perfetto 分析知识库 [源码]

[12] [src/perfetto_mcp/tools/anr_detection.py — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/src/perfetto_mcp/tools/anr_detection.py) — 一手：detect_anrs 工具，docstring 2130 字符，含 ANR 超时参考表 [源码]

[13] [src/perfetto_mcp/tools/find_slices.py — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/src/perfetto_mcp/tools/find_slices.py) — 一手：参数化 SQL 模板拼接、quantile() fallback 模式、CTE 复杂查询 [源码]

[14] [src/perfetto_mcp/tools/thread_contention_analyzer.py — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/src/perfetto_mcp/tools/thread_contention_analyzer.py) — 一手：INCLUDE PERFETTO MODULE android.monitor_contention + scheduler 降级双模式 [源码]

[15] [src/perfetto_mcp/tools/sql_query.py — antarikshc/perfetto-mcp](https://github.com/antarikshc/perfetto-mcp/blob/main/src/perfetto_mcp/tools/sql_query.py) — 一手：execute_sql_query 不自动加 LIMIT，guardrail 限制查询规模 [源码]

[16] [Perfetto SQL Syntax — perfetto.dev](https://perfetto.dev/docs/analysis/perfetto-sql-syntax) — 官方：PerfettoSQL 基于 SQLite，扩展支持 CREATE PERFETTO FUNCTION/MODULE/INDEX/VIEW [官方文档]

[17] [Trace Processor Python API — perfetto.dev](https://perfetto.dev/docs/analysis/trace-processor-python) — 官方：TraceProcessor(trace=path) 初始化方式，支持本地 binary 指定 [官方文档]

[18] [CPU profiling with linux.perf — perfetto.dev](https://perfetto.dev/docs/getting-started/cpu-profiling) — 官方：linux.perf 数据源配置，simpleperf 作为备选方案 [官方文档]

[19] [Android-Internal-Wiki/src/part3-tools/ch13-perfetto/02-trace-capture.md](02-trace-capture.md) — 本地：AIW §13.2 Trace 抓取方法论基础，覆盖 record_android_trace / TraceConfig / atrace categories [本地]

[20] [Android-Internal-Wiki/src/part3-tools/ch14-other-tools/02-simpleperf.md](02-simpleperf.md) — 本地：AIW §14.2 simpleperf 工作原理、采样类型、火焰图生成 [本地]
