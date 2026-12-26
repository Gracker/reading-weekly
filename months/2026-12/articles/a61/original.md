# Claude Code 和 Codex 手感差在哪：先拆 loop、工具、护栏和记忆

换模型之后，同一个仓库里 Claude Code、Codex、本地 agent 仍然「一个敢删、一个爱问、一个记性像隔夜」——这种差，很多时候不在权重名，在模型外面那一层循环代码。DeepLearning.AI 短课 *Agent Harness Engineering*，把这层正式叫成 **agent harness**，并用开源 **OpenWorker Harness SDK** 带着搭一个整理 Downloads 的小 agent。

课页写得很直：harness 是包在 LLM 外面的代码，你的程序反复调用模型，让它决定下一步是调工具、做别的动作，还是回话给用户。Andrew Ng 和 Rohit Prasad 一起做的 SDK 就干这件事。课大约 1 小时 3 分钟，入门级，页面更新到 2026-12-07。

课程：https://www.deeplearning.ai/courses/agent-harness-engineering

## 课里在练的四件事

主例子是给乱 Downloads 归类，不是再写一个聊天机器人。工具就几类：列目录、读文件、建子目录、移动文件。课上强调：coding agent 和客服 agent 看起来差很多，**主要差在 instructions 和 tools**，外层循环可以共用。

在这个例子上，课目标拆成三块可核对的能力（课页 “What you'll learn”）：

1. **Loop**：跟着请求 → 响应 → 工具调用走完整理过程。  
2. **Guardrails（护栏）**：挡住敏感文件读取；API key 进模型前打码；移动机密文件前先要你批准。  
3. **Memory（记忆）**：整理偏好问一次，之后复用；并提到其他记忆结构和 **context compaction**（上下文过长时压缩）。

最后一课是 Practice Build：你在环境里用 coding agent 搭 harness，旁边有向导盯进度。The Batch 更早一封信里，本地复现路径也写死了：先装 builder skill，再丢一段具体 prompt。

```bash
npx @openworkerai/openworker-harness-builder --agent claude --project .
```

把 `claude` 换成 `codex` 即可（README 还写了 copilot，以及 Cursor / Gemini CLI / OpenCode / Windsurf 共用的 `.agents/skills` 目录）。信里的示例 prompt 要求：demo 目录里生成样例文件、工具只许碰该目录、建目录和移动前必须人批、界面上能看见每步工具和 loop 状态。

信：https://www.deeplearning.ai/the-batch/how-to-build-an-agent-harness-in-one-prompt/

## OpenWorker 仓库里，SDK 实际承诺什么

仓库在 `andrewyng/openworker`。Harness 文档的定位句是：你做产品体验，它管 agent loop、模型调用、审批和可持久会话。

安装与最小形状（README）：

- `npm install @openworkerai/harness-sdk`
- 启动 harness、挂模型提供方、`createAgent`（instructions、模型、tools，以及 planning / memory / scheduling 开关）、`session.run(...)`

能力表里和课目标能对上的几行：

- 把活干完：model/tool loop、流式、取消、**context compaction**
- 会话扛重启：durable sessions，恢复时不盲目重放不确定动作
- 人控：human approvals、session grants
- 执行边界：guardrails / hooks；可选 **OpenShell** 隔离已配置的 shell/file
- 委派：sub-agents / teams
- 模型：云或本地，**凭证留在应用侧**
- 可观测：可选 turn trace、token、导出到 Langfuse 一类工具

几条开发者约束值得单独记：

- 改 instructions、tools 或 approvals，要换 **新的 agent name**（身份当不可变配置）
- 密钥和持久状态不要放进模型可读文件
- 人批必须是真人决策；你停止盯着屏幕，不等于执行被取消
- 工具结果状态不明时，先核对结果再重试

仓库：https://github.com/andrewyng/openworker  
SDK 文档入口：https://openworker.com/docs/sdk

## 和「厂商 Agent SDK」怎么选，材料里已经有条件

DeepLearning.AI 论坛里，对「OpenAI / Google / Anthropic Agent SDK、A2A 和 OpenWorker 差在哪」有两段清楚答复：厂商 SDK 更偏完整编排（handoff、护栏、tracing 等）；A2A 是 agent 之间的协议；OpenWorker harness 更窄、步骤更透明，适合看清每一步。Mentor 补充：OpenWorker 更强调受控执行环境——权限、人批、沙箱、持久会话、可审计。

这和 README 自己的 **Under active development**、API 演进期暂缓外部 PR 是同一张图的两面：教学和可控性走在前面，不把它宣传成已经定型的生产全家桶。

还有一个容易混的点：**OpenWorker Desktop App 用的是 Python agent 引擎；Harness SDK 是另一套 Rust 引擎。** 读 Desktop 的「治理 / OpenShell」章节时，不要默认每一条都已 1:1 落在 npm SDK 上，以对应文档为准。

## 对照日用 coding agent 时怎么用这四层

不必先宣布谁全面领先。换工具或排障时，按层问四句就够：

**Loop**：有没有硬步数/超时？模型说「做完了」之后，外层会不会继续派活？  
**Tools**：当前会话能碰哪些路径、哪些 MCP、能不能起浏览器？根目录限制写在配置里还是只写在 prompt 里？  
**Guardrails**：危险操作是默认问人、默认放行，还是有不可降级的地板？密钥会不会进上下文？  
**Memory**：跨会话记住的是「用户偏好 / 项目约定」，还是只有当前窗口的压缩摘要？评测或对比分数时，记忆开没开是否写进报告？

本地 agent 若把大量能力放在 skills 和配置、核心 loop 保持瘦，和课里「下层抽象掉、应用只写 instructions 与 tools」是同一方向的工程选择。具体产品默认值以各自文档和设置为准；这里只借用课的坐标系，不把某家 UI 说成 OpenWorker 官方对照表。

## 边界

- 安装命令与能力表来自课页、The Batch 信和仓库 README；file organizer 示例与完整课视频未在本机逐条复跑。  
- GitHub star 等二手传播数字未核对，文中不引用。  
- Practice Build 课内模型配置属于教学环境，不拿来当读者本机的默认模型承诺。  
- 同窗口的 Salesforce Agent Identity（个人代办第三方 agent，2026-12-08 GA）和 Ling-3.2-flash 开源权重，是身份治理与模型发版线，另开笔记即可。

任选一个天天在用的 coding agent，打开权限、审批、记忆相关设置，按 loop、tools、guardrails、memory 各记一行默认值。下次觉得「换模型也救不了」时，先看这四行里哪一行和上周不一样。
