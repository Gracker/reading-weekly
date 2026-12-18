# Agent Plugins 可移植包边界

## 执行摘要

- 本次产出文件：`/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-07-调研-AgentPlugins可移植包边界.md`
- 配套材料包：[[DeepResearch/2026-08-07-morning-AgentPlugins-TeamMemory-SkillEntropy-研究材料/master-research]]
- 关键发现：Agent Plugins 1.0 只标准化 package boundary：`plugin.json`、`skills/`、`mcp.json`、客户端命名空间。
- 主要 takeaway：可以立刻做一个 Hermes skill 的只读打包实验，但不能把它宣传成完整 agent 互通或供应链安全方案。


Agent Plugins 1.0 解决的是一个很窄、但很实际的问题：同一份 Skill 和 MCP 配置，过去要为不同 agent 客户端改目录、改 manifest、改发现路径。现在它们有了一个共同的包边界。

这个边界很小。小是它的优点，也是写内容时最容易误判的地方。

## 1. 1.0 标准化了什么

Vercel 和 AAIF/TSC 两份材料给出的共同结构是：

```text
my-plugin/
├── plugin.json
├── skills/
│   └── summarize/
│       ├── SKILL.md
│       ├── scripts/
│       └── references/
├── mcp.json
└── com.example.client/
```

重点看三处：

- `plugin.json`：最小 manifest，只需要 schema 和 name 即可让客户端识别这个包。
- `skills/`：保存 Agent Skills 的原生结构，包含 `SKILL.md`、脚本和参考材料。
- `mcp.json`：保存 MCP server 配置，让工具连接信息跟 Skill 一起移动。

客户端专属能力放在反向域名目录里。其他客户端可以忽略它，不会破坏共同包结构。

## 2. 它没有标准化什么

1.0 不负责这些东西：

- 插件市场、registry、安装、更新。
- 权限申请、用户确认、沙箱策略、UI 表达。
- 发布者身份、来源证明、签名、组织策略。
- hooks、commands、自定义 agents、客户端内部工作流。

这条边界要写清楚。否则很容易把「包格式标准」写成「agent 运行时标准」。前者今天已经可用；后者还没发生。

## 3. 对 Hermes / Codex / Cursor 工作流的意义

对本地 AI 工作流，Agent Plugins 的价值在于把能力资产从「某个客户端的私有目录」里拿出来，变成一个可复制的包。最小实验可以这样做：

1. 选一个无密钥、只读的 Hermes skill。
2. 把 `SKILL.md`、`references/`、脚本放进 `skills/<skill-name>/`。
3. 如果有只读 MCP server，把配置放进 `mcp.json`，但不要写入真实密钥。
4. 把 Hermes 侧特有配置放进 `com.nousresearch.hermes/`，不要伪装成标准字段。
5. 用兼容客户端加载，记录哪些内容能被识别，哪些内容被忽略。

这个实验的目标不是跑通生产，而是找边界：哪些知识可以跨客户端移动，哪些能力仍绑定在客户端。

## 4. 内容判断

可写角度：

- 「Agent Plugins 是 Skills + MCP 的包边界，不是新 MCP。」
- 「技能可移植之前，先承认权限和信任仍属于客户端。」
- 「把一个 Hermes skill 打成 Agent Plugin，会卡在私有上下文、密钥和 hooks 三处。」

不建议写成：

- 「所有 agent 客户端终于互通」。目前只是兼容客户端可识别共同结构。
- 「插件安全问题解决了」。签名、来源证明、沙箱和组织策略都不在 1.0 内。
- 「AGENTS.md 已被标准化」。1.0 没有把项目上下文文件纳入 portable contract。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-06-X-Hot-Brief_AgentPlugins-GPT56Sol-TeamMemory]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-06-X-seeds_AgentPlugins-GPT56Sol-TeamMemory]]
- Vercel: https://vercel.com/blog/introducing-agent-plugins
- AAIF/TSC: https://aaif.io/blog/from-skills-and-tools-to-portable-agent-plugins
- OpenAI Devs: https://x.com/OpenAIDevs/status/2085398373511918022
