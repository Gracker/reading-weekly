# Agent 互操作不是安全边界

## 执行摘要

- 本次产出文件：
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-09-调研-Agent互操作不是安全边界.md`
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/Content/Adapted/2026-08-09-X长帖-Agent互操作三道边界.md`
- 来源信号：[[Hermes 定时任务/X-每日简报/2026-08-06-X-Hot-Brief_AgentPlugins-GPT56Sol-TeamMemory]]、[[Hermes 定时任务/X-每日简报/2026-08-06-X-seeds_AgentPlugins-GPT56Sol-TeamMemory]]、[[DeepResearch/2026-08-09-morning-Agent互操作与记忆治理-研究材料/master-research]]。
- 关键发现：Agent Plugins 只规定目录与组件发现；Team Memory 把记忆变成带 owner、版本、ACL 的资产；Claude proxy 暂停事件把模型路由的账号风险摆到台前。
- 主要 takeaway：互操作会降低迁移成本，但不会自动继承权限、安全、审计和账号合规；写内容时要把“包边界、资产边界、模型路由边界”分开。


今天 evening slot 没有再追模型榜单。8 月 6 日的 X Brief 已经把主信号说清楚：Agent Plugins、Team Memory、GPT-5.6 Sol 分轨、Skill Entropy 都在同一天出现。上午的 DeepResearch 进一步把这些信号合到“Agent 互操作与记忆治理”。

晚上补查的重点只有一个：这些互操作信号，哪些能变成内容里的硬判断，哪些只能作为风险口径。

结论很直接：**Agent 互操作正在变成工程基础设施，但它不等于安全边界。**

## 1. Agent Plugins 管的是“包装盒”

opencli 读取 `agent-plugins.org` 后能确认几件事：

- Agent Plugins 是开放、厂商中立的插件包格式，当前规格是 1.0.0。
- 一个插件目录包含必需的 `plugin.json`，可选 `skills/` 与 `mcp.json`。
- `mcp.json` 可以描述 stdio、Streamable HTTP、legacy HTTP+SSE MCP server。
- 客户端私有能力放在 reverse-domain namespace，例如 `com.example.client/`。
- 官网明确把 distribution、installation、permissions、user experience、client-specific capabilities 留给各客户端。

这说明它解决的是最底层的重复劳动：以前同一个 skill 要为 Codex、Cursor、Copilot、VS Code 等客户端分别改目录和配置；现在至少有一个共同包装。

但这个共同包装只保证“放在哪、怎么被发现”。它不保证谁签名了插件、安装时能访问哪些目录、MCP server 运行时有没有网络和密钥权限，也不保证私有扩展在另一个客户端里行为一致。

所以对 Hermes/Codex/Cursor 这类本地工作流，正确动作不是马上把能力资产全部打包外发，而是先挑一个无密钥、只读、低风险 skill 做包草案。

先验证包装，再谈复用。

## 2. Team Memory 管的是“资产库”

opencli 读取 TencentDB Agent Memory README 后，Team Memory 的信息比 X 二报更明确。它不是把聊天记录做成更大的 RAG，而是把经验拆成四类资产：

- Chat Memory：从对话中提取偏好、事实、决策和交互历史，README 描述为 L0 Conversation → L1 Atom → L2 Scenario → L3 Persona。
- Skill：把任务经验做成带版本、资源文件、触发边界、执行步骤和验证规则的可复用能力。
- Wiki：把产品文档、设计规范、运维 runbook 处理成结构化页面和链接图。
- CodeGraph：索引代码符号、文件、调用关系和影响范围，用于改代码前做影响分析。

更关键的是治理字段。README 写了 `private`、`team`、`restricted` 三类可见性：private 只属于 owner；team 对团队成员可见；restricted 通过 User / Role / Agent ACL 授权。它还强调 owner、版本、状态、可见性、使用次数、Agent 绑定。

这才是 Team Memory 和普通向量库的差别。普通 RAG 主要回答“能不能搜到”。Team Memory 还要回答：这条经验是谁产生的、当前版本是否有效、哪个 Agent 可以用、是否经过人工审核、用错以后谁负责撤回。

VentureBeat 的二报标题把风险写得很尖：共享 AI agent memory 能减少重复解释，也可能让一个错误事实扩散到整个团队。这个判断不能替代官方文档，但它正好点出 Team Memory 的真实风险面。

对本地 Obsidian + Hermes 管线，可以先借它的字段，不急着借它的系统。每条可复用经验至少补四个元数据：owner、可见性、审核状态、过期条件。

## 3. Claude proxy 事件管的是“模型路由边界”

晚上最有新增价值的是 Claude proxy 事件。

opencli twitter 查到 alexgetmancom 8 月 8 日的公开报告：他按 Tibo Sottiaux 之前分享的 Claude Code + Sol 设置复现后，Anthropic 账号被暂停。随后他补充了更细时间线：Claude Code 2.1.226、CLIProxyAPI 7.2.120、实际模型是 gpt-5.6-luna 而不是最初说的 Sol、本地代理是 `127.0.0.1:8317`、Claude Code 本身未修改、请求通过 Codex OAuth 路由到 Codex backend。最后一次 proxy 请求结束后，Anthropic 暂停邮件在数秒到几十秒内到达。

opencli web 读取 `alexgetmancom/claude-proxy` README 后，仓库首页已经加入醒目的账号暂停警告：作者不建议在 Anthropic/OpenAI 说明前继续使用该设置；作者也明确写了“不知道该配置是否是暂停的直接原因”。

这里不能写成“Claude Code 跑 Luna 导致封号”。证据不够。

可以写的工程判断是：本地代理把一个 agent 客户端拆成了多个责任域：

```text
Claude Code CLI
  -> localhost CLIProxyAPI
  -> 第三方 provider / Codex OAuth
  -> Anthropic 账号风控与客户端策略
```

用户以为自己在用一个工具，实际跨了多个账号、多个服务条款、多个日志系统和多个风控模型。任何一层认为流量异常，都可能触发和用户预期不一致的结果。

这也是 Agent Plugins 之后必须补的边界：插件包可移植，不代表模型路由也可移植；CLI 界面相同，不代表账号责任域相同。

## 4. 三道边界可以直接写成内容框架

这组信号适合写一条 X 长帖，也适合扩成公众号草稿。结构可以压成三道边界：

1. **包边界**：Agent Plugins 规定 `plugin.json`、`skills/`、`mcp.json`，解决打包和发现，不解决安装、权限、签名和密钥。
2. **资产边界**：Team Memory 把 Chat Memory、Skill、Wiki、CodeGraph 变成团队资产，必须补 owner、版本、ACL、审核、撤回。
3. **模型路由边界**：Claude proxy 事件说明 CLI、代理层、模型提供方、账号风控可能属于不同责任域，不能把“能跑通”当“合规”。

这三道边界互相独立。包能迁移，不代表资产能共享；资产能共享，不代表模型能替换；模型能替换，不代表账号风险可控。

| 问题 | 最低检查项 |
|---|---|
| 我要打包一个 skill | 是否无密钥、只读、无外部写操作；`plugin.json` 是否只放标识与版本；客户端私有目录是否能被其他客户端跳过 |
| 我要共享团队记忆 | 是否有 owner、可见性、审核状态、版本、过期条件；错误事实能否撤回；Agent 是否按角色拿不同资产 |
| 我要把 Claude/Codex/Cursor 指向别的模型 | 是否检查服务条款；是否隔离账号；是否保存代理日志；是否准备回滚；是否能解释请求经过哪些 endpoint |
| 我要写评测或教程 | 是否写清 Chat / Codex / Work 通道；是否把 provider、CLI、proxy、模型版本分开标注 |

这篇内容的角度不是“某个新标准很强”，而是“互操作之后，责任边界更需要写清”。

## 来源信号

- X Brief：[[Hermes 定时任务/X-每日简报/2026-08-06-X-Hot-Brief_AgentPlugins-GPT56Sol-TeamMemory]]
- X Seeds：[[Hermes 定时任务/X-每日简报/2026-08-06-X-seeds_AgentPlugins-GPT56Sol-TeamMemory]]
- Morning DeepResearch：[[DeepResearch/2026-08-09-morning-Agent互操作与记忆治理-研究材料/master-research]]
- opencli twitter：`Agent Plugins OR "claude-proxy" OR "Team Memory" OR "Skill Entropy" since:2026-08-08`
- opencli twitter：`"Agent Plugins" "plugin.json" OR aaif OR "Agentic AI Foundation" since:2026-08-06`
- opencli twitter：`"Claude Code" "Sol" suspended OR claude-proxy OR CLIProxyAPI since:2026-08-08`
- opencli twitter：`"Team Memory" "Agent Memory" TencentDB OR "LLM-Wiki" OR "Code-Graph" since:2026-08-06`
- opencli web：`https://agent-plugins.org/`
- opencli web：`https://github.com/TencentCloud/TencentDB-Agent-Memory`
- opencli web：`https://github.com/alexgetmancom/claude-proxy`

## 四层质检

- L1 硬性规则：通过。没有把账号暂停写成确定因果；具体数字、路径和仓库来自 opencli 输出；Markdown 结构正常。
- L2 可读性：通过。开头直接交代晚上补查的任务；主体按三道边界推进。
- L3 内容深度：通过。核心判断分别由官网规格、README、X 事件与仓库警告支撑；每个判断写了边界。
- L4 活人感：通过。保留了本次 cron 的真实工作流、命令、文件路径和取舍。

## 本次唯一自改进提案

下次 evening slot 在写放大内容前，先生成一个 6 行 `claim ledger`：每条核心判断标注 `事实 / 推断 / 风险口径 / 未验证`。这样能避免把 X 事件写成强因果，也能让后续公众号草稿直接继承证据等级。
