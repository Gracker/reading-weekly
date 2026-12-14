# OpenClaw + Codex/ClaudeCode 智能体团队：一个人的开发团队［完整配置］

作者：Elvis Sun（@elvissun）


![原文封面](images/cover.jpg)

> 原图转写中译（非原生正文）：Sentry 错误日志、支持工单、我、会议笔记连到 OpenClaw；右侧连接 Obsidian、记忆、技能、邮件、生产数据库（读取）。OpenClaw 分派到 Codex Agent 1、2、3、`...`、Claude Code Agent 1、Gemini Agent 1；随后进入 `Github CI/CD (Lint -> typecheck -> tests -> e2e -> AI reviewers x3)`，即代码规范检查→类型检查→测试→端到端测试→三个 AI 审查者。`Pass?` 判断不通过（No）则回到 OpenClaw，通过（Yes）则 `Notify Telegram`。旁注为每 10 分钟运行一次 cron，署名 `X: @elvissun`。图中只列资源类别，没有展示真实邮件或客户记录。

我已经不再直接使用 Codex 或 Claude Code 了。

我用 OpenClaw 作为编排层。我的编排智能体 Zoe 会启动其他智能体，为它们写提示词，为每个任务挑选合适的模型，监控进度，并在 PR 可以合并时通过 Telegram 提醒我。

过去四周的一些实际情况：

- 一天 94 次提交。那是我产出最多的一天：开了三场客户电话会议，一次编辑器都没打开。平时平均一天大约 50 次提交。
- 30 分钟内完成 7 个 PR。从想法到上线非常快，因为编码和验证大多已经自动化。
- 提交 → 月度经常性收入（MRR）：我把这套方法用于自己正在开发的一个真正的 B2B SaaS，再配合创始人亲自销售，多数功能请求能当天交付。速度能把潜在客户转成付费客户。

![原文贡献热力图](images/image-02.jpg)

> 原图转写中译（非原生正文）：标题 `4,143 contributions in the last year`，即过去一年 4,143 次贡献；右上为 `Contribution settings`。可见月份依次为 Mar、Apr、May、Jun、Jul、Aug、Sep、Oct、Nov、Dec；星期标签 Mon、Wed、Fri。悬浮提示 `62 contributions on February 1st.`，即 2 月 1 日有 62 次贡献，提示未写年份。底部 `Learn how we count contributions`，图例 Less → 深浅色块 → More；右侧年份 2026 被选中，其后为 2025、2024、2023、2022。Jan、Feb 月份标签被提示框遮挡，不补写。贡献次数不能直接等同于代码提交次数。

1 月之前：只用 CC/codex｜1 月之后：由 OpenClaw 编排 CC/codex。

我的 Git 历史看起来像是刚雇了一个开发团队。实际上，还是我一个人，只是从管理 Claude Code，变成管理一个 OpenClaw 智能体，再由它管理一群 Claude Code 和 Codex 智能体。

成功率：几乎所有中小任务，系统都能一次完成，不需要任何干预。

费用：Claude 每月约 100 美元，Codex 每月约 90 美元；但你可以从 20 美元起步。

为什么这比直接使用 Codex 或 Claude Code 更好？

> Codex 和 Claude Code 对你的业务几乎没有上下文。

它们能看到代码，却看不到你业务的全貌。

OpenClaw 改变了这个局面。它作为你与所有智能体之间的编排层，把我的全部业务上下文——客户数据、会议记录、过去的决策、哪些办法有效、哪些失败了——保存在 Obsidian vault 里，再把这些历史背景转换成给每个编码智能体的精确提示词。编码智能体专注代码，编排者则把握较高层面的策略。

从整体上看，系统是这样工作的：

![原文智能体编排流程图](images/image-03.jpg)

> 原图转写中译（非原生正文）：顶部四项为 `Sentry Error Logs`（Sentry 错误日志）、`Support Tickets`（支持工单）、`Me`（我）、`Meeting notes`（会议笔记），均指向 `OpenClaw`。右侧连接五项：`Obsidian`、`Memory`（记忆）、`Skills`（技能）、`Emails`（邮件）、`Prod DB (read)`（生产数据库，读取）；这些右侧线条没有清晰箭头，不补成单向数据流。
>
> OpenClaw 向下连接 `Codex Agent 1`、`Codex Agent 2`、`Codex Agent 3`、`...`、`Claude Code Agent 1`、`Gemini Agent 1`，再连接长框 `Github CI/CD (Lint -> typecheck -> tests -> e2e -> AI reviewers x3)`。长框指向菱形 `Pass?`；`No` 回路返回 OpenClaw，`Yes` 指向 `Notify Telegram`。判断区旁注 `Cron job every 10 minutes`（每 10 分钟执行一次 cron），右下署名 `X: @elvissun`。这是工作流示意，不是实测结果。

上周，Stripe 写到了他们的后台智能体系统「Minions」：由中心编排层支撑、并行工作的编码智能体。我不经意间做出了同样的东西，只不过它在我本地的 Mac mini 上运行。

在讲怎么配置之前，你应该先明白，为什么需要一个智能体编排者。

## 为什么一个 AI 无法两头兼顾

上下文窗口是零和的。你必须选择放什么进去。

把它塞满代码，就没空间放业务背景；把它塞满客户历史，就没空间放代码库。这正是两层系统有效的原因：每个 AI 只装入它需要的内容。

OpenClaw 和 Codex 的上下文差别很大：

![原文上下文对比图](images/image-04.png)

> 原图转写中译（非原生正文）：标题 `# Context Window Comparison`，即上下文窗口比较。下表逐项覆盖图中左右两列，没有容量、百分比或其他数值比较。

| 分区 | ZOE（编排者） | CODEX（编码智能体） |
| --- | --- | --- |
| 第一组 | BUSINESS CONTEXT：客户 CRM、会议笔记、竞品情报、谁在付费 | AGENTS.md：仓库约定、代码风格指南 |
| 第二组 | SKILLS：营销、研究、写作、网页搜索 | ENGINEERING DOCS：设计文档、功能规格、API schema |
| 第三组 | MEMORY SYSTEM：`MEMORY.md`、每日笔记、过去的决策 | CODEBASE：`src/components/`、`src/lib/`、类型定义、测试模式 |
| 框底注记 | `(minimal code)`：极少代码 | `(just task prompt)`：仅任务提示词 |
| GOOD AT：擅长 | 理解为什么、客户优先事项、研究与分析、编写提示词 | 理解代码库、遵循约定、编写正确代码、运行测试 |
| BAD AT：不擅长 | 编写真正的代码、文件结构、代码约定 | 理解事情为何重要、确定功能优先级、长期记忆 |

分工靠的是上下文的差别，模型本身不必不同。

## 完整的八步工作流

我用上周的一个真实例子走一遍。

步骤 1：客户请求 → 与 Zoe 一起确定范围

我和一家代理机构的客户通了电话。他们希望在团队内复用已经设置好的配置。

通话后，我和 Zoe 讨论了这个需求。所有会议记录都会自动同步到我的 Obsidian vault，所以我根本不必重新解释。我们一起确定了功能范围，最后决定做一个模板系统，让他们可以保存和编辑现有配置。

接着 Zoe 会做三件事：

1. 立即补充额度，先让客户恢复使用——她有管理 API 的访问权限。
2. 从生产数据库提取客户配置——她有生产数据库的只读权限，我的 Codex 智能体永远不会有——取得客户现有设置，再把它们放进提示词。
3. 启动一个 Codex 智能体，交给它包含全部相关上下文的详细提示词。

步骤 2：启动智能体

每个智能体都有自己的 worktree（隔离分支）和 tmux 会话：

```bash
# Create worktree + spawn agent
git worktree add ../feat-custom-templates -b feat/custom-templates origin/main
cd ../feat-custom-templates && pnpm install

tmux new-session -d -s "codex-templates" \
  -c "/Users/elvis/Documents/GitHub/medialyst-worktrees/feat-custom-templates" \
  "$HOME/.codex-agent/run-agent.sh templates gpt-5.3-codex high"
```

智能体在 tmux 会话里运行，通过脚本完整记录终端日志。

我们这样启动智能体：

```bash
# Codex
codex --model gpt-5.3-codex \
  -c "model_reasoning_effort=high" \
  --dangerously-bypass-approvals-and-sandbox \
  "Your prompt here"

# Claude Code  
claude --model claude-opus-4.5 \
  --dangerously-skip-permissions \
  -p "Your prompt here"
```

我以前用 `codex exec` 或 `claude -p`，最近换成了 tmux。

tmux 好用得多，因为能在任务进行中改变方向，这一点很有用。智能体走偏了？不用把它停掉：

```bash
# Wrong approach:
tmux send-keys -t codex-templates "Stop. Focus on the API layer first, not the UI." Enter

# Needs more context:
tmux send-keys -t codex-templates "The schema is in src/types/template.ts. Use that." Enter
```

任务记录在 `.clawdbot/active-tasks.json` 中：

```json
{
  "id": "feat-custom-templates",
  "tmuxSession": "codex-templates",
  "agent": "codex",
  "description": "Custom email templates for agency customer",
  "repo": "medialyst",
  "worktree": "feat-custom-templates",
  "branch": "feat/custom-templates",
  "startedAt": 1740268800000,
  "status": "running",
  "notifyOnComplete": true
}
```

完成后，记录会更新，写入 PR 编号和检查结果。第五步再细说。

```json
{
  "status": "done",
  "pr": 341,
  "completedAt": 1740275400000,
  "checks": {
    "prCreated": true,
    "ciPassed": true,
    "claudeReviewPassed": true,
    "geminiReviewPassed": true
  },
  "note": "All checks passed. Ready to merge."
}
```

步骤 3：循环监控

一个 cron 任务每 10 分钟运行一次，照看所有智能体。它差不多相当于改进版的 Ralph Loop，后面会继续讲。

但它不会直接轮询智能体，那样成本太高。它会运行一个脚本，读取 JSON 任务登记表，再执行检查：

```bash
.clawdbot/check-agents.sh
```

这个脚本完全是确定性的，而且非常省 token：

- 检查 tmux 会话是否还活着。
- 检查跟踪分支上有没有打开的 PR。
- 通过 gh CLI 检查 CI 状态。
- 如果 CI 失败，或出现严重的审查意见，自动重启失败的智能体，最多尝试三次。
- 只有需要人工注意时才提醒。

我不用盯着终端，系统会告诉我什么时候该看。

步骤 4：智能体创建 PR

智能体会提交代码、推送，再用 `gh pr create --fill` 创建 PR。这时我不会收到通知，因为只有一个 PR，并不算完成。

完成的定义如下，让智能体知道这一点非常重要：

- PR 已创建。
- 分支已与 main 同步，没有合并冲突。
- CI 通过，包括 lint、类型检查、单元测试和 E2E。
- Codex 审查通过。
- Claude Code 审查通过。
- Gemini 审查通过。
- 涉及 UI 修改时附有截图。

步骤 5：自动代码审查

每个 PR 都会交给三个 AI 模型审查。它们擅长发现的问题不一样：

- Codex 审查者：特别擅长边界情况，审查最细，能抓出逻辑错误、遗漏的错误处理和竞态条件。误报率很低。
- Gemini Code Assist 审查者：免费，而且非常有用。能发现其他智能体漏掉的安全问题、扩展性问题，还会给具体修复建议，值得直接装上。
- Claude Code 审查者：多数时候没什么用，往往过于谨慎。很多「可以考虑再加……」的建议通常都是过度设计。除非标为 critical，我基本都跳过。它很少自己找到严重问题，但可以验证其他审查者指出的内容。

三个审查者都会直接在 PR 上发表评论。

步骤 6：自动测试

我们的 CI 流水线会跑大量自动化测试：

- Lint 和 TypeScript 检查。
- 单元测试。
- E2E 测试。
- 在与生产环境一致的预览环境里运行 Playwright 测试。

上周，我加了一条新规则：PR 只要改了 UI，就必须在描述里放一张截图，否则 CI 失败。这大幅缩短了审查时间，我不用点进预览环境，就能直接看到改了什么。

步骤 7：人工审查

到了这里，我才收到 Telegram 通知：「PR #341 可以审查了。」

这时：

- CI 已通过。
- 三个 AI 审查者已经批准代码。
- 截图展示了 UI 改动。
- 所有边界情况都记录在审查评论里。

我的审查需要 5 到 10 分钟。很多 PR 我没读代码就合并了，截图已经能提供我需要的信息。

步骤 8：合并

PR 合并。每天另有一个 cron 任务清理孤立的 worktree 和任务登记 JSON。

## Ralph Loop V2

这本质上就是 Ralph Loop 的改进版。

Ralph Loop 会从记忆中提取上下文、生成输出、评估结果、保存经验。但多数实现每轮都运行同一个提示词。提炼的经验能改善后续检索，提示词本身却不变。

我们的系统不同。智能体失败时，Zoe 不会拿同一个提示词直接重启它。她会结合完整业务背景研究失败原因，想办法让任务继续：

- 上下文用尽？「只关注这三个文件。」
- 方向错了？「停下。客户想要的是 X，不是 Y。这是他们在会议里的原话。」
- 需要更多说明？「这是客户的邮件，以及他们公司的业务介绍。」

Zoe 会一直照看智能体直到完成。她有其他智能体没有的上下文：客户历史、会议记录、过去试过什么、为什么失败。每次重试时，她都会利用这些背景写出更合适的提示词。

她也不会只等我分派任务，而是主动找工作：

- 早晨：扫描 Sentry → 发现四个新错误 → 启动四个智能体排查修复。
- 会议后：扫描会议笔记 → 标出客户提到的三个功能请求 → 启动三个 Codex 智能体。
- 晚上：扫描 Git 日志 → 启动 Claude Code 更新 changelog 和客户文档。

我和客户通话后去散个步，回来就看到 Telegram：「7 个 PR 可以审查了，三个新功能、四个 bug 修复。」

智能体成功时，有效的做法会被记下来。「这个提示词结构适合计费功能。」「Codex 需要提前拿到类型定义。」「始终附上测试文件路径。」

奖励信号是：CI 通过，三个代码审查都通过，最后由人合并。任何失败都会触发循环。随着时间推移，Zoe 会记住什么真正交付了，提示词也会写得更好。

## 选择合适的智能体

不同编码智能体的能力并不一样，简单说一下：

Codex 是我的主力。后端逻辑、复杂 bug、跨文件重构，以及任何需要结合整个代码库推理的工作，都交给它。它慢一点，但更仔细。我 90% 的任务用它。

Claude Code 更快，也更擅长前端。它遇到的权限问题更少，很适合做 Git 操作。我过去在日常工作中更常用它，但如今 Codex 5.3 确实更好、更快。

Gemini 的特别之处是设计感。想做漂亮的 UI 时，我会先让 Gemini 生成 HTML/CSS 规格，再交给 Claude Code，在我们的组件系统里实现。Gemini 设计，Claude 构建。

Zoe 会为每项任务选合适的智能体，并在它们之间转交输出。计费系统 bug 交给 Codex；按钮样式修复交给 Claude Code；新的仪表盘设计从 Gemini 开始。

## 如何配置

把整篇文章复制给 OpenClaw，对它说：「为我的代码库实现这套智能体团队配置。」

它会阅读架构、创建脚本、建立目录结构、配置 cron 监控。10 分钟搞定。

我没有什么课程要卖给你。

## 没人预料到的瓶颈

我现在遇到的上限是内存。

每个智能体都需要自己的 worktree，每个 worktree 都要有自己的 `node_modules`。每个智能体都要构建、做类型检查、跑测试。五个智能体同时运行，就意味着五个并行的 TypeScript 编译器、五个测试运行器，以及五套加载进内存的依赖。

我的 16 GB Mac Mini 开到四五个智能体就开始动用交换空间了，而且还得碰运气，祈祷它们不会同时构建。

所以，我买了一台 128 GB 内存的 Mac Studio M4 Max，花了 3,500 美元，用来支撑这套系统。它会在 3 月底送到，到时候我会分享值不值得。

## 接下来：一个人的百万美元公司

从 2026 年开始，我们会看到大量一个人的百万美元公司。懂得如何构建递归自我改进智能体的人，能获得很大的能力放大。

它看起来会是这样：AI 编排者成为你的延伸，就像 Zoe 对我那样，把工作分派给负责不同业务职能的专门智能体。工程、客户支持、运营、营销，每个智能体都专注于自己擅长的事。你则保持高度专注和完整控制。

下一代创业者不会为了完成一个人配合合适系统就能做的事，雇十个人。他们会像这样做：保持小规模、快速推进、每天交付。

现在有太多 AI 生成的垃圾内容，太多围绕智能体和「任务控制中心」的炒作，实际上什么有用的东西都没做出来。演示很漂亮，却没有现实收益。

我想做点相反的事：少一些炒作，多记录建立真实企业的过程。有真正的客户、真实的收入、实际部署到生产环境的提交，也有真实的损失。

我在做什么？Agentic PR——一家只有我一个人的公司，挑战企业公关领域的老牌公司。我们用智能体帮助初创公司获得媒体报道，不必每月支付 1 万美元顾问费。

如果你想看看我能把它做多远，就继续关注。
