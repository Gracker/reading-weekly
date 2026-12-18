# Sol Advisor（中文译文）

**Sol / High 掌管全局。它会在调用任务工具之前声明一条带风险门控的路由，默认保持 solo，并且只在确实能改善交付时才使用一个辅助。**

Sol Advisor 是一套只面向 Codex 的工作流，按能力路由来交付软件。你提供目标和约束；Sol 负责计划、实现或委派、验证与验收。

## 深入了解

我写 [**Attention Heads**](https://attentionheads.substack.com/?utm_source=github&utm_medium=readme&utm_campaign=sol-advisor)——关于 AI、认知与智能体工程的深度、有证据支撑的写作。**Agentic Engineering Field Notes** 系列是我发表「如何使用 AI」这一实践技艺的地方。[订阅](https://attentionheads.substack.com/subscribe?utm_source=github&utm_medium=readme&utm_campaign=sol-advisor)可让新文章直接送到你的收件箱。

## 快速开始

你需要一个较新的 Codex CLI，或启用了插件的 ChatGPT 桌面应用；主会话使用 GPT-5.6 Sol / High；需要原生自定义 Agent 支持；以及 jq。只有在所选路由发生委派时，才需要 GPT-5.6 Luna / Max 或 Terra / High 的访问权限。

~~~sh
codex plugin marketplace add DannyMac180/sol-advisor --ref main
codex plugin add sol-advisor@sol-advisor
plugin_dir="$(codex plugin list --json | jq -r '.installed[] | select(.pluginId == "sol-advisor@sol-advisor") | .source.path')" && test -n "$plugin_dir" && test "$plugin_dir" != null && test -d "$plugin_dir" && test -f "$plugin_dir/scripts/install-agents.sh" && sh "$plugin_dir/scripts/install-agents.sh"
~~~

配套安装器会在安装后校验全部三个角色文件是否与预期完全一致。它是失败即关闭（fail-closed）的：被修改、不安全、非普通文件、符号链接、未知或内容不一致的文件都会原样保留、不做改动。它不会编辑 Codex 配置。安装完成后请新开一个 Codex 任务，以便发现原生角色。

在新任务中使用这一条 prompt：

~~~text
Use $sol-advisor:orchestration to build this feature and verify it. Declare the selective route before task tools.
~~~

## 你要做什么

把结果、约束以及任何重要的仓库上下文交给 Sol。你不需要自己选择或管理通道；Sol 会记录路由，并负责验证与验收。

## 路由

| 模式 | 何时使用 | 交付方式 |
|---|---|---|
| `solo` | 默认；风险可控。 | 根任务负责计划、实现、测试与自我审查。 |
| `delegate` | 一份完整的规格更适合由单个实现者执行。 | 有界工作用 Luna / Max，判断负担重或高风险的工作用 Terra / High；根任务负责验证。 |
| `audit` | 独立的最终审查比委派更重要。 | 根任务实现；由一个全新的只读 Sol / High 审查。 |
| `full` | 明确的大范围或高风险例外。 | 一个选定的实现者、根任务验证，再加一个全新的 Sol / High 审查。 |

Solo 是默认。默认最多只用一个辅助；`full` 是明确的例外。Sol 会在第一次调用任务工具之前发出一条 `SELECTIVE ROUTE` 声明，写明模式和简要的风险理由。它只有在观察到新的风险、足以证明升级合理时才能升级，并且绝不会悄悄降级。

## 自动发生的事

Sol / High 把架构、任务分解、路由选择、父任务验证、升级决策与验收都留在主任务里。辅助工作是替代根任务的工作，而不是重复它。根任务会检查完整 diff，并重新运行所要求的检查。当所选路由包含审查时，一个全新的 Sol / High 审查者会返回 ship、fix-first 或 rethink；任何修复都需要一次新的审查。

## 更新

更新市场插件，重新安装配套角色，然后新开一个任务：

~~~sh
codex plugin marketplace upgrade sol-advisor
codex plugin add sol-advisor@sol-advisor
plugin_dir="$(codex plugin list --json | jq -r '.installed[] | select(.pluginId == "sol-advisor@sol-advisor") | .source.path')" && test -n "$plugin_dir" && test "$plugin_dir" != null && test -d "$plugin_dir" && test -f "$plugin_dir/scripts/install-agents.sh" && sh "$plugin_dir/scripts/install-agents.sh"
~~~

关于 spawn、运行时证据、沙箱、安装器与维护者验证的精确细节，请阅读进阶原生操作。
本地开发时，把这份 checkout 作为 marketplace 安装：

~~~sh
cd /absolute/path/to/sol-advisor
codex plugin marketplace add /absolute/path/to/sol-advisor
codex plugin add sol-advisor@sol-advisor
~~~
