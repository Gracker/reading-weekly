# 调研：OpenAI DevDay 2026 后的 Agent 平台边界

## 执行摘要

- 本次产出文件：[[调研/2026-09-30-调研-OpenAI-DevDay-Agent平台边界]]、[[Content/Drafts/2026-09-30-公众号草稿-OpenAI-DevDay-Agent平台边界]]、[[DeepResearch/2026-09-30-OpenAI-DevDay-Agent平台-深度调研]]。
- 关键发现：Dots 是前台入口；Agents API public beta 把 Codex harness 托管给开发者；Codex Cloud 与 Security Cloud 把代码任务移到可持续运行的云端；插件扩展与 Sign in with ChatGPT 把第三方工具、身份和订阅额度接到一起。
- 主要 takeaway：工程侧要核的不是产品名，而是运行环境、工具权限、人工批准、日志、用量归属。


## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-09-27-X-Hot-Brief_UNCTAD16k-DevDay-AgentIncidents-Codex159]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-09-27-X-seeds_UNCTAD16k-DevDay-AgentIncidents-Codex159]]

## 研究问题

OpenAI DevDay 2026 后，OpenAI 的 agent 产品面从聊天和 coding 工具扩到哪些运行边界？工程团队在试用 Dots、Agents API、Codex Cloud、插件和 Sign in with ChatGPT 时，需要记录哪些配置。

## 主要资料

- OpenAI DevDay 2026 Recap：20 多项发布；1.2B weekly users；Dots、GPT-6.1 Sol、Ultrafast、Private Intelligence、Codex、Agents API、Plugin extensions、ChatGPT Space、Sign in with ChatGPT、Pro 500、Marketplace。
- OpenAI Introducing the Agents API：public beta；同一套支撑 Codex 的 harness；OpenAI-managed sandbox、自有基础设施、第三方 sandbox；context compaction、tool search、programmatic tool calling、multi-agent；API 本身无额外费用，按 token 和工具付费。
- OpenAI Developer Community 汇总：补齐 Computer Use、Bedrock Managed Agents、Code Review、Codex Security Cloud、Plugin extensions、MCP events、Sign in with ChatGPT、Dots、Pro 500 等入口。
- CNBC DevDay live：现场口径补充 Dots 的 4000+ apps、Slack/Teams/texting、Pro/Business Premium/Enterprise admin 启用；Pro 500、Ultrafast、融资/IPO 评论。

## 内容候选

| 候选 | 可写性 | 取舍 |
|---|---:|---|
| Dots + Agents API + Codex harness 的运行边界 | 高 | 本次主稿。既承接 09-27 seeds，又能服务 coding agent 读者。 |
| GPT-6.1 Sol / Ultrafast / Pro 500 的定价与速度 | 中 | 有数字，但容易写成发布清单；适合短帖。 |
| Plugin extensions / Sign in with ChatGPT 的分发面 | 中 | 可单独写产品生态与订阅额度，不并入主稿。 |
| Codex Cloud 对 Android/系统工程 repo 的权限配置 | 高 | 需要本地实测，后续实践稿更稳。 |

## 事实整理

### Dots

- 官方称 Dots 是 always-on agents，可持续承担工作。
- 可用范围：Pro、Business Premium 的 eligible markets；Enterprise/Edu/Healthcare 由 workspace admin 打开 beta，默认关闭。
- CNBC 现场稿：Dots 由 GPT-6 Astra 驱动，有 cloud computer，可连接 4000+ apps，可在 ChatGPT、Slack、Teams 中使用，texting coming soon。
- 工程边界：长期在线、外部应用、团队对话、管理员开关、审批规则。

### Agents API

- public beta。
- 把 Codex harness 和基础设施开放给开发者。
- 开发者指定 task、model、tools、environment。
- 运行环境：OpenAI-managed sandbox、自有基础设施、合作 sandbox。
- 能力：context compaction、tool search、programmatic tool calling、multi-agent、MCP、自定义 functions、内置 web search。
- 价格：Agents API 本身无额外费用，按 tokens 与 tools 付费。

### Codex

- Codex 可在电脑、手机远程、云端运行。
- Reusable development environments 给团队共享 approved settings and permissions。
- CLI 增加 voice start/steer、`/agents` view、prompt editing、session resume、worktree workflow。
- Code Review 进入 ChatGPT desktop app；自动云端 review 可在离开时运行。
- Codex Security Cloud 可按需或定时扫描 GitHub repositories，检查新 commits，调查 findings、去重、准备 fixes。

### 插件、身份与用量

- Plugin extensions 支持 sidebar home、interactive panels、file viewers。
- Sites 可托管插件；MCP events 可让连接 app 触发 automations。
- Sign in with ChatGPT 支持把计划额度用于 16 个合作伙伴工具，包括 Devin、Notion、Vercel、T3、OpenClaw、Dactyl，并控制每个工具能用多少。
- Pro 500 提供 25× ChatGPT Plus allowance 与 Ultrafast。

## 主稿结论

OpenAI DevDay 2026 的读法应从产品名移到运行边界。Dots 是入口，Agents API 是托管运行时，Codex Cloud 是代码任务的长期环境，插件和 Sign in with ChatGPT 是分发与用量面。工程团队试用前，需要把运行环境、工具权限、人工批准、日志、账单归属写成项目配置。
