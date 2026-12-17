# 循环入门（Claude Code）

![封面](articles/a30/images/a30-001.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 循环入门
>
> Claude Code 中不同类型的循环及何时使用
>
> goal
>
> stop condition（停止条件）

现在有很多关于「设计循环」而不是给你的编码 agent 写提示的讨论。如果你在 X 上花点时间想弄清楚循环到底是什么，会遇到好几种不同的答案。

在 Claude Code 团队，我们把**循环定义为 agent 反复执行工作周期，直到满足某个停止条件**。我们按以下几点对循环分类：

- 如何触发
- 如何停止
- 使用哪个 Claude Code 原语
- 每类循环最适合什么任务。

下面会介绍主要的循环类型、各自何时使用，以及如何在控制 token 用量的同时保持代码质量。并非所有任务都需要复杂的循环；从最简单的方案开始，有选择地使用这些模式。

---

### **回合式循环（Turn-based loops）**

![image-01](articles/a30/images/a30-002.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 采取行动
>
> 你的提示
>
> 收集上下文
>
> 验证工作
>
> 回复
>
> 当 Claude 判断任务完成——或尝试预算用尽——时退出。

- **触发方式**：用户的一条提示。
- **停止条件**：Claude 判断任务已完成，或需要更多上下文。
- **最适合**：不属于固定流程或定时安排的较短任务。
- **控制用量的办法**：写出具体的提示，并用 skills 改进验证，以减少回合数。**‍**

你发出的每一条提示都会开启一个手动循环，由你指挥每一回合。Claude 收集上下文、采取行动、检查自己的工作，必要时重复，然后回复。我们把这叫作 agentic loop（智能体循环）。

例如，让 Claude 做一个点赞按钮。它会读你的代码、做出修改、运行测试，然后交回一个它*认为*能用的东西。接着你手动检查，并写下一条提示。

你可以把手动步骤写成一个 SKILL.md，让 Claude 能端到端地检查自己的更多工作，从而改进验证环节。这个 SKILL.md 应当包含一些工具或连接器，让 Claude 能*看到*、*测量*或*操作*结果。检查越量化，Claude 就越容易自我验证。

例如，你可以在 SKILL.md 文件里这样写：

```markdown
--- 
name: verify-frontend-change 
description: Verify any UI change end-to-end before declaring it done. 
--- 

# Verifying frontend changes 
Never report a UI change as complete based on a successful edit alone. Verify it the way a human reviewer would: 

1. Start the dev server and open the edited page in the browser. 

2. Interact with the change directly. For a new control (button, input, toggle): click it, confirm the expected state change, and screenshot before/after. 

3. Check the browser console: zero new errors or warnings. 

4. Use the Chrome Devtools MCP, run a performance trace and audit Core Web Vitals.

If any step fails, fix the issue and rerun from step 1 — do not hand back partially verified work.
```

---

### **目标式循环（/goal）**

![image-02](articles/a30/images/a30-003.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> /goal get the homepage Lighthouse score to 90 or above, stop after 5 tries
>
> 试图停下
>
> Claude 处理任务
>
> 评估模型检查你的条件
>
> 循环结束：目标达成，或达到回合上限
>
> 条件未满足——被送回继续工作

- **触发方式**：实时手动发一条提示。
- **停止条件**：目标达成，或达到最大回合数。
- **最适合**：有可验证退出条件的任务。
- **控制用量的办法**：设定明确的完成标准并写清回合上限，例如「试 5 次就停」。

有时一个回合不够，尤其是更复杂的任务。agent 在能反复迭代时表现更好。通过 /goal 定义「完成是什么样子」，你可以延长 Claude 持续迭代的时间。

当你定义了成功标准，Claude 就不必自己判断什么算「足够好」而提前结束循环。每次 Claude 想停下时，一个评估模型会检查你的条件，把它送回继续工作，直到目标达成或达到你设定的回合数。

这就是为什么确定性的标准如此有效，比如通过的测试数量，或达到某个分数阈值。

例如：

```bash
/goal get the homepage Lighthouse score to 90 or above, stop after 5 tries.

```

---

### **定时式循环（/loop 与 /schedule）**

- **触发方式**：指定的时间间隔。
- **停止条件**：你取消它，或工作完成（PR 合并了，队列空了）。
- **最适合**：周期性工作，或与外部环境、系统对接。
- **控制用量的办法**：把间隔设长一些，或根据事件而不是时间来响应。

有些 agentic 工作是周期性的：任务不变，只有输入在变。比如每天早上总结 Slack 消息。另一些工作依赖外部系统，与外部系统对接的简单办法就是按间隔去检查并响应变化。例如一个可能收到代码评审或 CI 失败的 PR。

对这类工作，你可以用 `/loop` 让 Claude 按间隔重复运行一条提示。例如：

```bash
/loop 5m check my PR, address review comments, and fix failing CI

```

`/loop` 运行在你自己的电脑上，所以关掉电脑它就停。你可以用 `/schedule` 创建一个例程，把这个循环移到云端。

---

### **主动式循环（Proactive loops）**

![image-03](articles/a30/images/a30-004.jpg)

**图中文字转写（本书编者 AI 读图并中译，非作者正文，未经人工逐字校对）：**

> 在云端运行——笔记本开不开都一样
>
> 触发 /schedule 监视 Slack 或 GitHub 的 bug 报告
>
> 你决定合并什么
>
> ←
>
> 评审：第二个 agent 评审后通知你
>
> 运行直到你把它关掉
>
> 目标 + 检查：主 agent 循环直到验证 skill 通过
>
> 开一个 PR

- **触发方式**：某个事件或日程，实时不需要人在场。
- **停止条件**：每个任务在目标达成时退出。例程本身一直运行到你把它关掉。
- **最适合**：周期性、定义明确的工作流：bug 报告、issue 分诊、迁移、依赖升级等。
- **控制用量的办法**：把例程路由到更小更快的模型，把最强的模型留给需要判断的场合。

把上面的原语与 Claude Code 的其他功能（如 **auto mode** 和 **dynamic workflows**（研究预览））组合起来，就能构成一个用于长时间工作的循环。

例如，要处理不断到来的反馈，你可以用：

1. **`/schedule`**（研究预览）运行一个例程，检查新报告；
2. **`/goal`** 定义完成是什么样子，并用 **skills** 记录如何验证；
3. **Dynamic workflows** 编排各个 agent，对每份报告做分诊、修复并评审修复；
4. **Auto mode** 让例程运行时不中断地申请许可。

组合起来，一条提示可以写成这样：

```bash
/schedule every hour: check the project-feedback channel for bug reports. /goal: don't stop until every report found this run is triaged, actioned, and responded to. When fixing a bug, use a workflow to explore three solutions in parallel worktrees and have a judge adversarially review them.
```

---

### **保持代码质量**

循环产出的质量取决于它周围的系统。设计系统时：

- **保持代码库本身干净**：Claude 会遵循你代码库中已有的模式和约定。
- **给 Claude 一个验证自己工作的办法**：用 [skills](https://code.claude.com/docs/en/skills) 把对你和团队而言「好」的标准写下来。
- **让文档易于获取**：框架和库的文档里有最新的最佳实践。
- **用第二个 agent 做代码评审**：上下文新鲜的评审者偏见更少，也不受主 agent 推理的影响。你可以用内置的 `/code-review` skill，或用于 GitHub 的 [Code Review](https://code.claude.com/docs/en/code-review)。

当某个具体结果不达标时，不要只修那一个具体问题，试着把它写进系统，让以后所有迭代都受益。

---

### **管理 token 用量**

为控制 token 用量，循环应当有清晰的边界：

- **为任务选择合适的原语和模型**：较小的任务不需要多个 agent 或循环。有些任务可以用更便宜、更快的模型。
- **定义清晰的完成与停止标准**：把「完成是什么样子」写具体，让 Claude 能更快得出解法（但不要太快）。
- **大规模运行前先试跑**：dynamic workflows 能生成数百个 agent。先用一小部分工作估算用量。
- **确定性工作用脚本**：运行脚本比让模型一步步推理性地做更便宜。例如一个 PDF skill 可以带一个填表脚本，让 Claude 每次都去运行，而不必重新推导代码。
- **不要比需要的更频繁运行例程**：把间隔与所关注对象变化的频率匹配起来。
- **查看用量**：`/usage` 命令按 skills、子 agent 和 MCP 分解近期用量；不带参数的 `/goal` 显示回合数和到目前为止的 token 用量；`/workflows` 显示每个 agent 的 token 用量，你随时可以停掉某个 agent。

---

### **上手指南**

总结一下：

| **循环**  | **你交出去的东西** | **何时使用**  | **用什么**  |
| --- | --- | --- | --- |
|  回合式 | 检查环节  |  你在探索或决策时 |  自定义的验证 skill |
|   目标式 |  停止条件 |  你知道完成是什么样子 |  `/goal` |
|  定时式 |  触发器 | 工作在项目之外按日程发生  |  `/loop`、`/schedule` |
|  主动式 | 提示词  |  工作是周期性且定义明确的 |  以上全部，加上 dynamic workflows |

要开始用循环，看看你已经在做的工作。挑一个你正是瓶颈的任务，问自己能交出哪一部分：你能写出验证检查吗？目标足够清晰吗？工作是否按日程到达？

有了想法之后就跑起循环，观察结果——比如它在哪卡住、在哪做得过头——并且不要害怕反复调整。

更多信息请阅读 Claude Code 文档中关于[并行运行 agent](https://code.claude.com/docs/en/agents) 的页面，以及 [loop](https://code.claude.com/docs/en/goal)、[schedule](https://code.claude.com/docs/en/routines)、[goal](https://code.claude.com/docs/en/goal) 和 [dynamic workflows](https://code.claude.com/docs/en/workflows#orchestrate-subagents-at-scale-with-dynamic-workflows) 页面。

*本文作者：* @delba_oliveira
