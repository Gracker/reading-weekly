# Agent 能力资产控制面：包边界、资产状态、阶段证据

## 执行摘要

- 本次产出文件：
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-07-调研-Agent能力资产控制面.md`
  - `/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/Content/Adapted/2026-08-07-X长帖-Agent能力资产控制面.md`
- 来源信号：[[Hermes 定时任务/X-每日简报/2026-08-06-X-Hot-Brief_AgentPlugins-GPT56Sol-TeamMemory]] · [[Hermes 定时任务/X-每日简报/2026-08-06-X-seeds_AgentPlugins-GPT56Sol-TeamMemory]] · morning 三篇调研笔记。
- 关键发现：Agent Plugins 解决「包怎么搬」；Team Memory 解决「经验怎么管」；Skill Entropy 解决「失败怎么定位」。三者合在一起，是 agent 能力资产的控制面问题。
- 主要 takeaway：后续不宜只写「更强 agent」。更可操作的写法是：能力资产必须有包边界、资产状态、阶段证据。
- 本次任务自改进点：已把 opencli 失败与成功的 web read 都写进「opencli 使用记录」，避免只留下成功材料。


8 月 7 日晚间继续接 morning 的 Agent Plugins、Team Memory、Skill Entropy 三条线。opencli 补搜后，新增的 Google 开发者博客与 `agent-plugins.org` 页面把 Agent Plugins 的边界说得更清楚：它是一个很小的目录规范，不处理安装、权限、沙箱和分发。

这反而让三条线更容易合并成一个框架。

agent 工程要进入长期使用，不能只靠一次任务里的模型表现。它需要把能力当成资产管理：能打包、能授权、能过期、能复盘失败位置。

## 1. Agent Plugins：资产的包边界

Agent Plugins 1.0 的关键不是「所有客户端已经互通」，而是给 Skills 与 MCP server 一个共同外壳。官方页面给出的结构很克制：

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

重点看三个位置：

- `plugin.json`：只识别插件与规范版本，不能把组件内联进去，也不能配置任意发现路径。
- `skills/` 与 `mcp.json`：分别承载 Agent Skills 与 MCP server 配置；一个组件失败，不应该拖垮另一个无关组件。
- 反向域名目录：给客户端专属能力留出口，比如 hooks、commands、自定义 agents；不认识该目录的客户端可以忽略。

Google 开发者博客里有一句工程味很重的判断：问题不在 Skill 或 MCP 本身，而在包它们的 manifest。过去每个客户端有自己的目录布局和顶层元数据，作者要维护多份包装层，组件本身没变，外壳却漂移。

所以，Agent Plugins 的短期价值很具体：减少同一份 Skill/MCP 在多个客户端之间的包装层分叉。

它不解决这些问题：

| 不在 1.0 范围内 | 为什么不能混写 |
|---|---|
| 安装机制 | IDE、CLI、企业平台的安装体验差异很大 |
| 权限模型 | 读文件、联网、执行命令的审批应由客户端负责 |
| 沙箱与签名 | 包格式不能证明供应链可信 |
| 市场与分发 | 发现、目录、下载是另一层协议 |
| hooks / commands / custom agents | 可以放进客户端命名空间，不属于通用内核 |

对 Hermes/Obsidian 工作流，最小验证不是「接入全部客户端」。先选一个无密钥的只读 skill，把 `SKILL.md`、`references/`、脚本放进 `skills/<name>/`，再把本地专属说明放进 `com.nousresearch.hermes/`。这个实验只回答一个问题：哪些文件是真正可移动资产，哪些能力仍绑定在当前客户端。

## 2. Team Memory：资产的状态字段

Team Memory 2.0 的信号不该只写成「团队共享记忆」。共享不是重点，控制面才是重点。

morning 已确认它把资产拆成 Chat Memory、Skill、LLM-Wiki、CodeGraph，并管理 owner、version、status、visibility、usage、agent binding。这些字段说明产品关注的不是「能否检索」，而是「谁拥有、哪个版本有效、谁能读、哪个 Agent 可以装备」。

这和个人 Obsidian 的问题是同构的。个人笔记可以靠人工习惯判断可信度；团队级 agent 记忆必须把可信度写成字段，否则错误事实会被稳定复用。

可以把共享记忆拆成五道闸：

| 闸口 | 最少字段 | 失败样子 |
|---|---|---|
| 写入闸 | source、sensitivity、raw_ref | 把临时猜测保存成事实 |
| 晋升闸 | reviewer、version、status | 未核验对话变成团队 Skill |
| 权限闸 | visibility、role、agent_binding | 无关 Agent 读到不该读的项目上下文 |
| 冲突闸 | owner、validated_at、conflict_ref | 两条相反记忆同时生效 |
| 过期闸 | expires、code_commit、usage | 旧代码关系继续指导新任务 |

如果要把 Obsidian 模拟成 Team Memory，先别急着接复杂服务。可以给高价值笔记补 5 个字段：

```yaml
asset_owner: chris
asset_status: draft|verified|deprecated
asset_scope: personal|team|agent-specific
asset_source: x-brief|manual|repo|trace
asset_expires: 2026-09-30|null
```

这不会让系统立刻变聪明，但会减少下一轮 agent 把旧材料当当前事实使用的概率。

## 3. Skill Entropy：资产的阶段证据

Skill Entropy 论文把长程任务的难点放在「技能切换」。arXiv HTML 与 GitHub 摘要显示，Skill2-Bench 覆盖 558 个技能、9 个领域；论文报告 8 个前沿模型和 4 个开源 thinking model 在高熵任务上性能下降，同一技能放进跨技能任务后准确率会下降约 4% 到 13%。

这条线对 coding agent 的价值不是复述论文数字，而是借它改日志。

真实任务不是一个技能：读需求、检索文件、修改代码、跑测试、诊断失败、写总结，每一步都可能切换失败。最终 pass/fail 只能告诉结果，不能告诉 agent 卡在哪次转换。

晚间可直接采用 morning 的 `phase_transition_log` 提案，把每次任务记录成小表：

```text
timestamp | phase_from | phase_to | trigger | evidence | result
21:08 | search | archive | opencli returned official docs | agent-plugins.org saved | success
21:14 | archive | write | morning master + new docs | draft outline changed | success
21:28 | write | quality_gate | L1 scan | no banned phrase | success
```

这样下一次复盘时，不只看「有没有交付」。要看从搜索到归档、从归档到写作、从写作到质检，有没有跳步。

## 4. 三条线合成一个控制面

把三条线放在一起，可以得到一个更稳的 agent 工程框架：

| 层 | 解决的问题 | 本周信号 | 本地动作 |
|---|---|---|---|
| 包边界 | 能力怎么跨客户端移动 | Agent Plugins 1.0 | 打包一个只读 Hermes skill |
| 状态字段 | 经验怎么被授权和更新 | Team Memory 2.0 | 给高价值笔记补 owner/status/scope |
| 阶段证据 | 长任务失败怎么定位 | Skill Entropy | 为 cron 与 coding 任务记录 phase transition |

这个框架的好处是可执行。它不要求等下一个模型发布，也不要求马上迁移工具栈。今天就能做三件小事：

1. 选一个只读 skill，整理出 Agent Plugin 目录，标注哪些字段不能标准化。
2. 选 10 篇高复用 Obsidian 笔记，补资产状态字段。
3. 让下一次 DeepResearch 在 `master-research.md` 末尾写 `phase_transition_log`。

到这里，文章角度也清楚了：不要把 Agent Plugins、Team Memory、Skill Entropy 写成三条新闻。它们可以合成一篇更有工程感的稿子：**agent 能力资产需要控制面**。

## opencli 使用记录

opencli 是本次第一网络入口，未使用 xurl。

| 类型 | 命令意图 | 结果 |
|---|---|---|
| twitter search | `Agent Plugins / agent-plugins / Agentic AI Foundation since:2026-08-06` | 找到 OpenAI Devs 官方帖、Vercel/AAIF 二报与中文图解转述 |
| twitter search | `Team Memory / TencentDB Agent Memory since:2026-08-06` | 找到 TencentAI_News 官方帖与中文二报，未新增比 README 更强的一手信息 |
| twitter search | `Skill Entropy / Skill2-Bench since:2026-08-06` | 找到作者帖、Ling Yang 帖、Xudong 中文解释与 akhaliq 转发 |
| google search | `Agent Plugins 1.0 specification plugin.json skills mcp.json` | 找到 Google 开发者博客、agent-plugins.org、GitHub spec、AAIF 页面 |
| google search | `Skill Entropy Skill2-Bench arXiv GitHub` | 找到 arXiv、GitHub、HF papers |
| web read | `https://agent-plugins.org/` | 成功保存到 `/Users/chris/web-articles/Agent_Plugins/Agent_Plugins.md` |
| web read | Google 开发者博客 | 成功保存到 `/Users/chris/web-articles/Agent_Plugins_package_your_skills,_tools,_and_more/Agent_Plugins_package_your_skills,_tools,_and_more.md` |
| web read | arXiv HTML | 首次超时；后续本地已出现保存文件，采用可检索片段，不把未完整精读的数学细节写成结论 |

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-06-X-Hot-Brief_AgentPlugins-GPT56Sol-TeamMemory]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-06-X-seeds_AgentPlugins-GPT56Sol-TeamMemory]]
- Morning master: [[DeepResearch/2026-08-07-morning-AgentPlugins-TeamMemory-SkillEntropy-研究材料/master-research]]
- Morning notes: [[调研/2026-08-07-调研-AgentPlugins可移植包边界]] · [[调研/2026-08-07-调研-TeamMemory共享记忆五道闸]] · [[调研/2026-08-07-调研-SkillEntropy与Agent阶段切换]]
- Agent Plugins official: https://agent-plugins.org/ · https://developers.googleblog.com/agent-plugins-package-your-skills-tools-and-more/ · https://github.com/agentplugins/agent-plugins-spec
- Team Memory: https://x.com/TencentAI_News/status/2085272380759581092 · https://github.com/TencentCloud/TencentDB-Agent-Memory
- Skill Entropy: https://arxiv.org/abs/2608.05139 · https://github.com/Gen-Verse/Skill-Entropy-RL · https://x.com/yinghui_he_/status/2085410575463723464

## 四层质检自查

- L1：未发现禁用词、空泛开头、未来源化数字；Markdown 表格与代码块闭合。
- L2：开头从本次晚间跟进切入；每节只解决一个问题；表格承担横向比较。
- L3：核心判断均来自 morning 材料、opencli 搜索、官方页面与 arXiv/GitHub 摘要；未写本机未跑的安装结论。
- L4：保留 cron 执行痕迹、路径、命令、失败记录；不是只复述新闻。
