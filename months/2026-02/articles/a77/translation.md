# Superpowers（中文翻译）


# Superpowers

Superpowers 为编程智能体提供一套完整的软件开发工作流。它以可组合的「技能」为基础，再通过一些初始指令，确保智能体真正使用这些技能。

## 如何工作

从你启动编程智能体的那一刻，工作流就开始了。一旦发现你要构建某个东西，它会先停下来，询问你究竟想做什么，不会立刻动手写代码。

从对话中梳理出规格后，它会分成较短的片段展示，让你有机会真正读懂。

设计获得你确认后，智能体会制定实现计划。计划要清楚到一个热情高涨、品味糟糕、缺乏判断、不了解项目背景、还不爱测试的初级工程师也能照着做。它强调真正的红／绿测试驱动开发（TDD）、YAGNI（You Aren't Gonna Need It，不做尚无需要的功能）和 DRY（避免重复）。

接下来，你说「开始」，它就启动 subagent-driven-development 流程，由智能体逐项处理工程任务，检查、审查产出，然后继续推进。Claude 能连续自主工作几个小时，同时不偏离你们制定的计划，这种情况并不少见。

还有更多细节，但这就是系统的核心。技能会自动触发，你无需做特殊操作。你的编程智能体就这样有了 Superpowers。

## 赞助

如果 Superpowers 帮你做出了能赚钱的东西，而你也愿意支持，我会非常感谢你考虑[赞助我的开源工作](https://github.com/sponsors/obra)。

谢谢！

- Jesse

## 安装

注意：不同平台的安装方式不同。Claude Code 和 Cursor 内置插件市场，Codex 和 OpenCode 则需要手动设置。

### Claude Code（通过插件市场）

先在 Claude Code 中注册市场：

```bash
/plugin marketplace add obra/superpowers-marketplace
```

然后从这个市场安装插件：

```bash
/plugin install superpowers@superpowers-marketplace
```

### Cursor（通过插件市场）

在 Cursor Agent 聊天窗口中从市场安装：

```text
/plugin-add superpowers
```

### Codex

告诉 Codex：

```
Fetch and follow instructions from https://raw.githubusercontent.com/obra/superpowers/refs/heads/main/.codex/INSTALL.md
```

详细文档：[docs/README.codex.md](https://github.com/obra/superpowers/blob/a0b9ecce2b25aa7d703138f17650540c2e8b2cde/docs/README.codex.md)

### OpenCode

告诉 OpenCode：

```
Fetch and follow instructions from https://raw.githubusercontent.com/obra/superpowers/refs/heads/main/.opencode/INSTALL.md
```

详细文档：[docs/README.opencode.md](https://github.com/obra/superpowers/blob/a0b9ecce2b25aa7d703138f17650540c2e8b2cde/docs/README.opencode.md)

### 验证安装

在所用平台新开会话，提出一个应当触发技能的请求，例如「帮我规划这个功能」或「一起排查这个问题」。智能体应当自动调用相应的 Superpowers 技能。

## 基本工作流

1. brainstorming：写代码前触发。通过提问完善粗略想法，探索不同方案，分段展示设计供你确认，并保存设计文档。

2. using-git-worktrees：设计获批后触发。在新分支上建立隔离工作区，运行项目初始化，验证测试基线正常。

3. writing-plans：设计已获批时触发。把工作拆成每项 2 至 5 分钟的小任务，每项都有确切的文件路径、完整代码和验证步骤。

4. subagent-driven-development 或 executing-plans：有计划后触发。每项任务分派一个新的子智能体，进行两阶段审查：先看是否符合规格，再看代码质量；也可以分批执行，在检查点由人确认。

5. test-driven-development：实现时触发。强制执行「红—绿—重构」：先写会失败的测试，确认失败，再写最少的代码，确认通过，然后提交。先于测试写出的代码会被删除。

6. requesting-code-review：任务之间触发。对照计划进行审查，按严重程度报告问题；严重问题会阻止继续推进。

7. finishing-a-development-branch：任务完成时触发。验证测试，提供合并、发起 PR、保留、丢弃等选项，并清理 worktree。

智能体在执行任何任务前都会检查相关技能。这些是强制工作流。

## 包含什么

### 技能库

测试
- test-driven-development：红—绿—重构循环，包含测试反模式参考。

调试
- systematic-debugging：四阶段根因排查流程，包含根因追踪、纵深防御和条件式等待技术。
- verification-before-completion：确认问题确实修好了。

协作
- brainstorming：通过苏格拉底式提问完善设计。
- writing-plans：详细的实现计划。
- executing-plans：带检查点的分批执行。
- dispatching-parallel-agents：并行子智能体工作流。
- requesting-code-review：审查前检查清单。
- receiving-code-review：回应审查反馈。
- using-git-worktrees：并行开发分支。
- finishing-a-development-branch：合并／PR 决策流程。
- subagent-driven-development：通过规格符合性与代码质量两阶段审查快速迭代。

元技能
- writing-skills：按最佳实践创建新技能，包含测试方法。
- using-superpowers：技能系统入门。

## 理念

- 测试驱动开发：始终先写测试。
- 系统化优先：依靠流程，减少猜测。
- 降低复杂度：把简单作为首要目标。
- 证据优先：宣布成功前先验证。

延伸阅读：[Superpowers for Claude Code](https://blog.fsck.com/2025/10/09/superpowers/)

## 贡献

技能直接保存在这个仓库里。贡献步骤如下：

1. Fork 仓库。
2. 为你的技能创建分支。
3. 遵循 writing-skills 技能来创建、测试新技能。
4. 提交 PR。

完整指南见 skills/writing-skills/SKILL.md。

## 更新

更新插件时，技能也会自动更新：

```bash
/plugin update superpowers
```

## 许可证

MIT License，详情见 LICENSE 文件。

## 支持

- Issues：https://github.com/obra/superpowers/issues
- Marketplace：https://github.com/obra/superpowers-marketplace
