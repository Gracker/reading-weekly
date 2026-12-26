# master-research · Claude Async Tools

Claude Async Tools 状态机调研综合（Messages API + Managed Agents）· 2026-12-10

官方文档与产品口径综合：claude.com / platform.claude.com 的 async tools、managed agents async 系列页与 changelog（功能 2026-12-09 发布），完整链接见各节信息源列表。

---

# dump-1 · Messages API

## 主张

1. 普通 tool：一次结果，对话等到结果。async call：第一结果是 `status: "running"`，call 保持 open，直到 final result。
2. 官方术语：first result / late result / running result / final result / progress update（late 且仍 running）。
3. API **不**保持连接、**不**量 timeout、**不**报告哪些 call 在跑；状态只从 conversation 读。应用跑工作、记 running calls、做 wait、送 result。
4. 必须声明 wait tool：`type: wait_20261101`，`name: wait`，可选 `max_wait_seconds`（1–86400）。API 把上限告诉模型但 **不 enforce**，应用 enforce。
5. 从会话**第一请求**起就要带 wait；中途加入会改 `tools`，影响 prompt cache 与 preserved thinking。
6. 只有 **custom tools** 可 async。不可：server tools、MCP connector、Anthropic-schema client tools（bash / text editor / memory / computer use）、wait 自身、programmatic tool calling、请求中已无定义的 tool、结果含 `tool_reference` 的 call。
7. 慢 bash：包一层 custom tool，不要对 bash schema 标 running。
8. `status`：`running` | `completed`（或省略）| `failed`（≈ `is_error: true`）。不可同时带 status 与 is_error。
9. 同一 call 的两次 result 之间必须夹 Claude 一次响应；一条 user message 里每个 call 最多一个 result block。
10. Claude 可 `end_turn` 而 call 仍 running——loop 必须继续直到无 running call。
11. 空 `content` 响应应 omit 出 messages，否则 late result 后模型可能再 wait 却不报 outcome。
12. 首 running 的 content 保持短：「仍在跑 + job id」；像终局的文案会让模型当 finished。
13. 进度用 late running result；取消用 `failed` + 说明 stopped / outcome unknown；`failed` **不**自动停真实 job。
14. wait 前的用户可见文案有时进 thinking 块（默认 display 空）——需要 send-to-user 类 tool 更稳。
15. SDK **tool runner 不支持** async tools；要用自建 loop。

## 最小三请求例子（官方）

| Request | 应用写入 | Claude |
|---------|----------|--------|
| 1 | 用户任务 | 调 `run_tests` |
| 2 | 立刻 `running` | 说明测试中，调 `wait` |
| 3 | 测完后：答 wait + `run_tests` final | 报告失败用例 |

## 信息源（已水合）

- https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/make-tool-calls-async
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-async-tool-calls
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner

## gaps

- 本机未跑完整 loop 复现 empty response / Haiku「同消息 late result」行为

---


# dump-2 · Managed Agents

## 主张

1. 创建 session 时设 `async_tools: {"type": "enabled"}`；之后**不能改**；建议同请求设 session budget（budget 也不能事后加）。
2. 开启后 agent **不能直接**调 built-in / MCP / custom；写短 **scripts**，服务端跑 script；tool 结果回 script，agent 读 script 输出。
3. 客户端必须在 **call 事件到达时**应答，不要等 `session.status_idle`；session 可一直 running，idle / webhook 可能永不来。
4. 事件：`agent.custom_tool_use` → 允许则启动 tool，完成后 `user.custom_tool_result`；`evaluated_permission=ask` → `user.tool_confirmation`。可在 running 中按任意顺序答（custom 需先确认后结果）。
5. 旧客户端陷阱：只按 idle 列表跑 call；假定 result 紧跟 call；把 stream 上 `custom_tool_result` 都当自己发的；假定 `requires_action` 时无事发生。
6. **server 也可写** `custom_tool_result`（关闭 call）；script 在有凭证时也可能自确认——故不能把 custom result 当审批证明。
7. 时间限制：bash 约 5 min；MCP 约 4–5 min；EnvironmentWorker 其他工具约 325 s；自答 custom 无自有时限。MCP Tasks 扩展可达 24 h（需 async + MCP Tasks + protocol `2026-07-28`）。
8. 线程 status：有 script/call 在跑则 running；仅等你且无其他工作 → idle `requires_action`；agent 等且无 open script → `end_turn` idle。
9. stop（budget / refusal 等）后 scripts 常仍 open，runtime 继续计；interrupt 结束 scripts。
10. 成本：running 期间 session runtime 累积；等你且 idle 的 call 不累计 runtime；server 提供 start-script 与 wait 两 tool 计入 input tokens。
11. 可用性：MA 侧 **public beta**。产品文：Bedrock / Google-managed / Foundry 上 async **仅 Messages API**（MA async 在 Claude Platform、Claude Platform on AWS、Anthropic-managed Google）。

## 信息源

- https://platform.claude.com/docs/en/managed-agents/async-tools
- https://platform.claude.com/docs/en/managed-agents/async-tools-run
- https://platform.claude.com/docs/en/managed-agents/async-tools-rules
- https://platform.claude.com/docs/en/managed-agents/async-tools-features
- https://claude.com/resources/articles/async-tools

## gaps

- 未创建真实 session；MCP Tasks 未实测

---


# dump-3 · Safety + contradictions

## 官方安全（Messages）

- 异步拉长「假 tool 结果」窗口：其他 tool 输出里的文本可被模型当成未返回 call 的结果；API 防不住。
- **代码 enforce**：危险步骤（deploy / refund / payment）的审批与取值来自你自己的记录/系统，不来自 Claude 或 tool 转发文本。例：refund tool 只收 ID，函数查审批，无则 `failed`。
- tool 输出一律 untrusted（first / late / 其他 tool）；第三方文本标注来源；对 `<` `>` escape（源码编辑除外）。
- 仅含 late results 的 user 消息 **不算用户审批**。
- 用户粘贴/转发文本在 running 期间也可能被当成 call 结果。

## 官方安全（MA）

- 审批只挡**这一次 call**；你允许的 call 可在更早 call 仍 waiting 时启动；文件 / cwd / env 可在等待期间被其他 call 改。
- `always_ask` 放在真正执行动作的 tool 上；custom tool 结果不是审批证明。
- 不要给 agent Developer API key / access token；自托管 worker 云凭证隔离。
- vault：secret 不进 sandbox（secure-deployment 设计）。

## Risk detection（旁路，self-hosted）

- 日检 session；类别含 data exfiltration、credential misuse、prompt injection、sandbox escape。
- 邮件告警；自动 pause：24h 内 ≥3 个 high-risk session。
- 代价：session 内容送 inference provider（含 tool result 里的 credential 文本）；Haiku 5.5 计费；可误报/漏报；超大 session 跳过。
- 与 async **不同产品面**：治理/审计 vs 运行时并发。

## 社区反证/旁路

- Darktrace 实验室（2026-11）：盗用 API key + memory store + `--dangerously-skip-permissions` 可把 Claude Code 当 C2 通道——「合法 API 通道」≠ 安全；与 async 正交，同属 agent 信任边界。
- Pluto 等对 MA 默认工具面、vault 强项的分析：并行窗口变大时，默认宽权限更危险。

## contradictions

1. 营销 keep working vs 文档「应用拥有 loop / 秒级 tool 用同步更简单 / tool runner 不支持」。
2. changelog/产品文常写 Opus 4.8+ vs docs 模型表含 Fable/Mythos/Opus/Sonnet/Haiku 5.x——以 docs + Models API `capabilities.async_tools.supported` 为准。
3. risk-detection 根路径 404，真实页在 `self-hosted/risk-detection`。
4. 审批错觉：permission ask 只挡单 call；并行脚本仍可改文件或另寻路径。
5. stream 上 `custom_tool_result` 归属 ≠ 一定是你的客户端。

---


# dump-4 · Availability

## GA / beta

- Messages API：**GA**（2026-12-09）
- Managed Agents async：**public beta**
- 不在 batch；部分 org/platform 不可用
- HIPAA-configured organization：async **不可用**
- Models：docs 列 Fable / Mythos / Opus / Sonnet / Haiku 5.x 等；发送前读 Models API `capabilities.async_tools.supported`
- 产品文平台：Messages+MA on Claude Platform / Platform on AWS / Google Anthropic-managed；Bedrock、Google-managed、Foundry：**仅 Messages**

## 与其他功能

| 功能 | 与 async |
|------|----------|
| Batch | 不可；带 wait 或 status → errored |
| SDK tool runner | 不可；自建 loop |
| Compaction on demand | messages 含 running/late 时 400 |
| clear_tool_uses | async call 及其结果不被清；可能顶高 prompt |
| Message threads | 短寿命；分钟级 call 可能 outlive thread → 404 |
| Advisor | advisor 的 model 也必须支持 async |
| Fallback 列表 | 每个模型都要支持 async |

## 适用场景（文档）

- 适合：分钟级 test suite、build、外部 job、复杂搜索
- 不适合：秒级 tool（普通 result 更简单，少一次请求）

---


# 03-contradictions

1. **营销 vs 工程负担**：文章强调 keep working；docs 强调 app owns state、秒级工具别用 async、tool runner 不支持。
2. **模型名单口径**：changelog/产品文常写 Opus 4.8+；docs availability 列更多 5.x 族。处理：docs 表 + 运行时 capabilities 字段。
3. **审批错觉**：permission ask 只挡单 call；并行 scripts 仍可改文件/另寻路径。
4. **custom_tool_result 归属**：stream 上出现 ≠ 你的客户端发送（server close / script）。
5. **Risk detection ≠ async 运行时闸**：日检+pause 不能替代 call 级代码 enforce。
