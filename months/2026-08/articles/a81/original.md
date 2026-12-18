# Agent 插件与模型路由边界

## 执行摘要

- 本次产出文件：`/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-09-调研-Agent插件与模型路由边界.md`
- 关联材料包：[[DeepResearch/2026-08-09-morning-Agent互操作与记忆治理-研究材料/master-research]]
- 关键发现：Agent Plugins 定义 `plugin.json`、`skills/`、`mcp.json`；官网明确安装、权限、分发、客户端体验仍由客户端控制。
- 新增风险信号：`claude-proxy` 作者称复现 Claude Code + GPT-5.6 Sol 代理模型配置后账号被暂停，但 README 明确写着因果未确认。
- 主要 takeaway：跨客户端互操作可以推进，安全与合规不能跟着“目录标准化”一起默认成立。


Agent Plugins 1.0.0 值得看，但它不是“agent 生态终于统一”的大结论。更准确的说法是：它给 Skills 和 MCP server 一个共同包装方式，让不同客户端至少知道去哪里找组件。

官网给的最小结构很清楚：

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
    └── hooks/
```

重点看前三项。`plugin.json` 识别插件和目标规范版本，`skills/` 放 Agent Skills，`mcp.json` 描述 MCP servers。客户端私有行为放 reverse-domain namespace，其他客户端可以跳过。

这解决的是“包边界”。

## 标准故意没有管的部分

Agent Plugins 官网把边界写得很直：分发、安装、权限、用户体验、客户端私有能力仍由客户端自己控制。这个取舍合理，因为这些东西很难在第一版里统一。

但这也意味着内容里不能把它写成安全方案。一个插件目录能被发现，不代表它被签名；能加载 MCP，不代表密钥隔离已经有统一规范；能放客户端扩展，不代表不同客户端执行行为一致。

对本地工作流，比较稳的动作是：

- 把已有无密钥 skill 整理成 plugin 草案，先验证目录结构，不接生产账号。
- `mcp.json` 里先只放本地只读工具，不放云端密钥。
- 在 `README` 或 `AGENTS.md` 旁边写清楚客户端支持范围：ChatGPT / Codex / Cursor / Copilot / VS Code 哪些只是宣称兼容，哪些本机跑过。

## Claude proxy 事件说明了另一条边界

8 月 8 日的新信号是 `claude-proxy`。作者公开说自己复现 Tibo Sottiaux 分享的 Claude Code + GPT-5.6 Sol 配置后，Anthropic 账号被暂停，并已申诉。仓库 README 已加入警告：不建议使用该配置，直到 Anthropic/OpenAI 澄清；同时明确“不知道该配置是否是直接原因”。

这句话必须保留。否则就会把个人报告写成平台政策。

从工程角度看，`claude-proxy` 的结构更有信息量：Claude Code CLI 不修改，本地 `127.0.0.1:8317` 的 CLIProxyAPI 接请求，再把推理转给其他 provider。用户体验像 Claude Code，但推理账单、模型能力、账号风控、服务条款可能已经分属不同系统。

## 一张边界表

| 层 | 解决什么 | 不解决什么 | 本地动作 |
|---|---|---|---|
| Agent Plugins 包格式 | 组件目录、manifest、Skills/MCP 发现位置 | 签名、密钥、安装、权限 | 先打包无密钥只读 skill |
| 客户端 CLI | 工具界面、命令、权限提示、项目上下文读取 | 模型提供方政策、代理层合规 | 记录实际 endpoint 和环境变量 |
| 模型路由代理 | 把请求转给其他 provider | 原客户端账号风控与 ToS 解释 | 只在隔离账号和测试仓验证 |
| 运行时权限 | 文件、网络、命令、密钥接触面 | 跨客户端行为一致 | 实验前写权限表，实验后写风险结论 |

## 可写成短帖的判断

Agent Plugins 可以让能力包更容易搬家，但不能让风险一起消失。插件目录、CLI 外壳、模型 endpoint、账号系统是四件事。越是跨客户端组合，越要把这四件事拆开记录。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-06-X-Hot-Brief_AgentPlugins-GPT56Sol-TeamMemory]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-06-X-seeds_AgentPlugins-GPT56Sol-TeamMemory]]
- opencli：`opencli browser research extract https://agent-plugins.org/`
- opencli：`opencli twitter thread 2086092971024253117 --format json`
- opencli：`opencli browser research5 extract https://github.com/alexgetmancom/claude-proxy`

## 四层质检

- L1：传闻边界已标注；未把账号暂停写成确定因果。
- L2：从具体标准和具体事件切入，结构按包边界、模型路由边界推进。
- L3：表格把结论落到本地动作。
- L4：语气是工程复盘，不是热点搬运。
