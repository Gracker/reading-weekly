# .claude/ 文件夹剖析

> Akshay Pachaar 著。以下为本书编者借助 AI 完成的全文中译，对应所保存的 2026 年 3 月 27 日修订版，并非 3 月 23 日收藏时的原貌。代码、配置与目录树保留作者字面，紧随其后的中文释义属于编者补译。行为保证仍是作者表述，适用边界见编者说明。

![文章封面](images/a100-005.jpg)

**编者补译：文章封面。** “Everything inside your .claude folder / and how to actually use it” 意为「你的 .claude 文件夹里的所有内容，以及如何真正使用它」。标签 `CLAUDE.md`、`commands/`、`skills/`、`rules/`、`agents/` 分别为指令文件、命令、技能、规则、智能体目录，下方文件夹标为 `.claude/`；标签通过无箭头的虚线关联到文件夹。人物说 “I never knew this existed”，即「我以前从来不知道这个东西存在」。

一份完整指南：介绍 CLAUDE.md、自定义命令、技能、智能体和权限，以及如何正确配置它们。

---

大多数 Claude Code 用户把 .claude 文件夹当成黑盒。他们知道它存在，也见过它出现在项目根目录，却从没打开过，更别说理解里面每个文件的作用。

这错过了一个机会。

.claude 文件夹是控制 Claude 在项目中如何行事的中枢。它保存你的指令、自定义命令、权限规则，甚至 Claude 跨会话的记忆。理解哪些东西放在哪里、为什么这么放之后，你就能配置 Claude Code，让它按照团队需要的方式工作。

本指南会带你看完整个文件夹的构成：从每天使用的文件，到设置一次就可以不再操心的文件。

# 两个文件夹，不是一个

深入之前，有一点值得先知道：实际上有两个 .claude 目录，而不是一个。

第一个在项目内，第二个在你的主目录里：

![图](images/a100-001.jpg)

**编者补译：正文图 1（项目配置与个人配置）。**

左侧路径 `your-project/.claude/`，下列条目按图排列：`settings.json`、`commands/`、`CLAUDE.md`。对话框 “The whole team shares this” 为「整个团队共享这些内容」；“committed to git” 为「提交到 git」；“team config” 为「团队配置」。

右侧路径 `~/.claude/`，条目依次为 `CLAUDE.md`、`projects/`、`commands/`。“Only you see this” 为「只有你能看到这些内容」；“never committed” 为「从不提交」；“personal config” 为「个人配置」。中间为双向箭头，“same tool, different scope” 为「同一个工具，不同的作用范围」。底部 “Two folders. One for the team, one for you. Both load on every session.” 为「两个文件夹，一个供团队使用，一个供你自己使用。每次会话都会加载两者」。

项目级文件夹保存团队配置。你把它提交到 git，团队里的每个人就能得到相同的规则、自定义命令和权限策略。

全局的 ~/.claude/ 文件夹保存个人偏好，以及会话历史、自动记忆等本机状态。

# CLAUDE.md：Claude 的使用说明书

这是整套系统中最重要的文件。启动 Claude Code 会话时，它首先读取的就是 CLAUDE.md；它会把内容直接载入系统提示词，并在整个对话中记住这些内容。

简单说，你在 CLAUDE.md 里写什么，Claude 就会照做。

如果你要求 Claude 总是先写测试再写实现，它就会这么做。如果你说「处理错误时绝不要使用 console.log，始终使用自定义 logger 模块」，它每次都会遵守。

最常见的做法，是在项目根目录放一个 CLAUDE.md。你也可以在 ~/.claude/CLAUDE.md 中放适用于所有项目的全局偏好，甚至在子目录里放针对特定文件夹的规则。Claude 会读取所有这些文件，并把它们合并起来。

CLAUDE.md 里到底该写什么？

多数人不是写太多，就是写太少。下面这些内容比较有效。

## 要写：

- 构建、测试和 lint 命令，例如 npm run test、make build。
- 关键架构决策，例如「我们使用 Turborepo 管理 monorepo」。
- 不明显的注意事项，例如「TypeScript 严格模式已开启，未使用的变量会报错」。
- 导入约定、命名模式、错误处理风格。
- 主要模块的文件和文件夹结构。

## 不要写：

- 应该放进 linter 或格式化工具配置的内容。
- 已经可以通过链接提供的完整文档。
- 长篇解释理论的段落。

把 CLAUDE.md 控制在 200 行以内。文件再长，就会占用过多上下文，Claude 对指令的遵循程度也确实会下降。

下面是一个精简但有效的示例：

```plaintext
# Project: Acme API

## Commands
npm run dev          # Start dev server
npm run test         # Run tests (Jest)
npm run lint         # ESLint + Prettier check
npm run build        # Production build

## Architecture
- Express REST API, Node 20
- PostgreSQL via Prisma ORM
- All handlers live in src/handlers/
- Shared types in src/types/

## Conventions
- Use zod for request validation in every handler
- Return shape is always { data, error }
- Never expose stack traces to the client
- Use the logger module, not console.log

## Watch out for
- Tests use a real local DB, not mocks. Run `npm run db:test:reset` first
- Strict TypeScript: no unused imports, ever

```

> **编者补译：示例中的英文说明。** 项目名是 Acme API。Commands 为「命令」：启动开发服务器；运行 Jest 测试；检查 ESLint 与 Prettier；生产构建。Architecture 为「架构」：Express REST API、Node 20；通过 Prisma ORM 使用 PostgreSQL；所有处理器在 `src/handlers/`；共享类型在 `src/types/`。Conventions 为「约定」：每个处理器都用 zod 校验请求；返回结构始终为 `{ data, error }`；绝不向客户端暴露堆栈；使用 logger 模块而非 console.log。Watch out for 为「注意」：测试使用真正的本地数据库而非 mock，先运行 `npm run db:test:reset`；严格 TypeScript，不允许任何未使用的导入。

这大约二十行。它让 Claude 得到在代码库中高效工作所需的信息，不必不断追问。

# 用 CLAUDE.local.md 做个人覆盖

有时，你的某个偏好只属于自己，并不适用于全队。例如你喜欢另一种测试运行器，或想让 Claude 总按特定模式打开文件。

在项目根目录创建 CLAUDE.local.md。Claude 会把它与主 CLAUDE.md 一起读取；它会自动被 git 忽略，因此你的个人调整不会进入仓库。

![图](images/a100-002.jpg)

**编者补译：正文图 2（加载层次示意）。**

标题 “CLAUDE.md Loading Order” 为「CLAUDE.md 加载顺序」；“higher = wins in a conflict” 为「越靠上，在冲突中越优先」；左侧 priority（优先级）箭头向上。图中自上而下四层：

| 原文标签 | 中文释义 |
|---|---|
| CLAUDE.local.md / your personal project tweaks, gitignored | 个人项目调整，被 git 忽略 |
| ./CLAUDE.md (project root) / team instructions, committed to git | 项目根目录中的团队指令，提交到 git |
| ~/.claude/CLAUDE.md / your global preferences | 全局偏好 |
| Managed Policy (org-wide) / IT-deployed, cannot be overridden | 组织范围的托管策略，由 IT 部署，不能被覆盖 |

三条层间向下虚线箭头均写 “loaded on top of”，即「加载在下一层之上」。右侧 “all layers combine” 为「所有层合并」，“merged at session start” 为「会话开始时合并」，汇入 System Prompt（系统提示词）；人物说 “Claude sees all of it”，即「Claude 能看到全部内容」。图中既把上层画成冲突优先，又把底层托管策略写成不能覆盖；这处张力按图保留，不能用它推导完整的权限或指令覆盖规则。

# rules/ 文件夹：可扩展的模块化指令

CLAUDE.md 用在单个项目上很好。但团队壮大后，你可能会得到一个三百行的 CLAUDE.md，没人维护，人人忽略。

rules/ 文件夹解决这个问题。

.claude/rules/ 里的每个 Markdown 文件，都会自动与 CLAUDE.md 一起加载。你可以按关注点拆分指令，而不是维护一个巨大文件：

```plaintext
.claude/rules/
├── code-style.md
├── testing.md
├── api-conventions.md
└── security.md

```

每个文件保持专注，也容易更新。负责 API 约定的人编辑 api-conventions.md，负责测试标准的人编辑 testing.md，彼此不会踩到对方的工作。

真正有用的是按路径限定的规则。给规则文件加一段 YAML frontmatter，它就只在 Claude 处理匹配文件时生效：

```markdown
---
paths:
  - "src/api/**/*.ts"
  - "src/handlers/**/*.ts"
---
# API Design Rules

- All handlers return { data, error } shape
- Use zod for request body validation
- Never expose internal error details to clients
```

> **编者补译：配置中的英文指令。** API Design Rules 为「API 设计规则」：所有处理器返回 `{ data, error }` 结构；使用 zod 校验请求体；绝不向客户端暴露内部错误细节。`paths` 中的两个模式按原样保留。

Claude 编辑 React 组件时不会加载这个文件，只有处理 src/api/ 或 src/handlers/ 中的内容时才会加载。没有 paths 字段的规则会无条件在每次会话中加载。

当 CLAUDE.md 开始显得拥挤时，这就是合适的模式。

# hooks 系统：确定性控制 Claude 的行为

CLAUDE.md 指令很好，但它们只是建议。Claude 大多数时候会遵守，却不会每次都遵守。你不能依赖语言模型始终运行 linter、绝不执行危险命令，或每次完成工作都通知你。

Hooks 让这些行为变得确定。它们是事件处理器，会在 Claude 工作流的特定节点自动触发。你的 shell 脚本每次都会运行，没有例外。

![图](images/a100-004.jpg)

**编者补译：正文图 3（Hooks 生命周期）。**

标题为 “Claude Hooks Lifecycle”，即「Claude 钩子生命周期」。两行副说明原文为：

> Claude Code hooks intercept intercept tool calls at two checkpoints, before and after tool execution.
>
> A reg with a security gate that can block dangerous actions and a formatter clean up output automatically.

中译：「Claude Code 钩子在两个检查点拦截、拦截工具调用，即工具执行之前和之后。一个 reg，带有能阻止危险操作的安全关卡，以及自动清理输出的格式化程序。」原图确实重复了 intercept，第二行的 reg 原样保留、含义未明，不替作者补成另一个词。下面是主要流程及退出码：

| 图中文字 | 中译 |
|---|---|
| Claude Generates a Tool Call | Claude 生成一个工具调用 |
| Claude decided to run a command | Claude 决定运行一条命令 |
| Claude / run: rm -rf / | Claude / 运行：rm -rf /（仅为原图危险命令示例，未执行） |
| tool call generated | 已生成工具调用 |
| PreToolUse Hook / (The Security Gate) | 工具使用前钩子 / 安全关卡 |
| bash-firewall.sh / </> | 脚本文件名 / 代码文件图标 |
| exit 2: BLOCKED | 退出码 2：已阻断 |
| stderr sent to Claude to self-correct | 标准错误发给 Claude，供其自行纠正 |
| exit 0: proceed | 退出码 0：继续 |
| fires before the tool runs | 工具运行前触发 |
| Tool Executes / Tool Runs / >_ | 工具执行 / 工具运行 / 终端提示符 |
| tool finished | 工具已完成 |
| PostToolUse Hook / (The Formatter) | 工具使用后钩子 / 格式化程序 |
| npx prettier --write | 原样保留格式化命令 |
| Clean Output | 整洁的输出 |
| fires after the tool succeeds | 工具成功之后触发 |
| The Three Exit Codes | 三种退出码 |
| exit 0 / success, continue | 退出码 0：成功，继续 |
| exit 1 / error, but continues anyway | 退出码 1：出错，但仍继续 |
| common mistake: using this for security | 常见错误：将退出码 1 用于安全防护 |
| exit 2 / BLOCKS execution | 退出码 2：阻断执行 |
| the only one that enforces | 唯一会强制执行的那个 |

图中调用向右进入 PreToolUse 区域，再分为阻断和放行；工具完成向右指向 PostToolUse。放行长箭头直接画向 Clean Output，未画成依次穿过 Tool Runs，不能据此改变前后触发含义。退出码说明及「成功之后」均按图翻译，不把图示推广为所有事件上的无条件阻断保证。

所有 hook 配置都放在 settings.json 的 hooks 键下。Claude Code 在会话开始时对配置取快照，在事件触发时通过标准输入接收 JSON 载荷，并用退出码决定接下来发生什么。最重要的一点是：退出码 2 是唯一会阻断执行的退出码。退出码 0 表示成功，退出码 1 表示错误但不阻断，退出码 2 表示停止一切，并把标准错误输出发给 Claude，供它自行纠正。安全 hook 最常见的错误，就是使用退出码 1：只记录错误，什么也不阻止。

```plaintext
.claude/
├── settings.json              # hooks config lives here, under the "hooks" key
└── hooks/                     # your hook scripts (convention, not required)
    ├── bash-firewall.sh       # PreToolUse: blocks dangerous commands
    ├── auto-format.sh         # PostToolUse: runs formatter on edited files
    └── enforce-tests.sh       # Stop: ensures tests pass before finishing
```

> **编者补译：目录树注释。** hooks 配置在 settings.json 的 `hooks` 键下；hooks/ 是存放自有 hook 脚本的约定位置，并非强制要求。bash-firewall.sh 在 PreToolUse 阶段阻止危险命令；auto-format.sh 在 PostToolUse 阶段格式化已编辑文件；enforce-tests.sh 在 Stop 阶段确保完成前测试通过。

最常用的事件有：PreToolUse，在任何工具运行前触发，充当安全关卡；PostToolUse，在工具成功后触发，适合格式化和 lint；Stop，在 Claude 完成时触发，可用于「测试必须通过」等质量门；UserPromptSubmit，在你按回车提交时触发，用于校验提示词；Notification，用于桌面提醒；SessionStart/SessionEnd，用于注入上下文及清理。对于工具事件，可以用 matcher 正则字段缩小触发 hook 的工具范围。`"Write|Edit|MultiEdit"` 匹配文件修改，`"Bash"` 匹配 shell 命令，省略则匹配全部。

典型的 hooks 配置如下：自动格式化 Claude 修改过的每个文件，并阻止危险的 bash 命令：

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.tool_input.file_path' | xargs npx prettier --write 2>/dev/null"
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/bash-firewall.sh" }
        ]
      }
    ]
  }
}
```

bash 防火墙脚本从标准输入读取命令，检查是否符合 rm -rf /、git push --force main、DROP TABLE 等危险模式；如有匹配，就用退出码 2 阻止执行。

Stop hook 同样有用。运行 npm test、失败时退出码为 2 的脚本，会阻止 Claude 宣布「完成」，直到测试套件全部通过。一个陷阱是：始终检查 JSON 载荷中的 stop_hook_active 标记。不检查的话，hook 阻止 Claude，Claude 重试，hook 再次阻止，最终形成死循环。第二次尝试时要允许 Claude 停下来。

桌面通知方面，在 ~/.claude/settings.json 里配置 Notification hook，连接 osascript（macOS）或 notify-send（Linux），就能用于所有项目。

还有几点要注意。Hooks 不会在会话中途热重载。PostToolUse 无法撤销任何东西，因为工具已经运行；如果要阻止操作，用 PreToolUse。子智能体的操作也会递归触发 hooks。Hooks 以你的完整用户权限执行，没有沙箱，因此始终给 shell 变量加引号，校验 JSON 输入，并用绝对路径引用脚本。

# skills/ 文件夹：按需复用的工作流

技能是 Claude 能依据上下文自行调用的工作流：任务与技能描述匹配时，它就会调用。技能会留意对话，在合适时机行动。

每个技能在自己的子目录里，有一个 SKILL.md 文件：

```markdown
.claude/skills/
├── security-review/
│   ├── SKILL.md
│   └── DETAILED_GUIDE.md
└── deploy/
    ├── SKILL.md
    └── templates/
        └── release-notes.md

```

SKILL.md 通过 YAML frontmatter 描述何时使用：

```markdown
---
name: security-review
description: Comprehensive security audit. Use when reviewing code for
  vulnerabilities, before deployments, or when the user mentions security.
allowed-tools: Read, Grep, Glob
---
Analyze the codebase for security vulnerabilities:

1. SQL injection and XSS risks
2. Exposed credentials or secrets
3. Insecure configurations
4. Authentication and authorization gaps

Report findings with severity ratings and specific remediation steps.
Reference @DETAILED_GUIDE.md for our security standards.
```

> **编者补译：技能示例的英文。** `security-review` 的描述为「全面安全审计。在审查代码漏洞、部署之前，或用户提到安全时使用」。允许的工具为 Read、Grep、Glob。正文要求分析代码库中的安全漏洞：1. SQL 注入和 XSS 风险；2. 暴露的凭据或秘密；3. 不安全的配置；4. 身份认证与授权缺口。报告发现时给出严重程度评级及具体修复步骤，并参考 `@DETAILED_GUIDE.md` 中的安全标准。

当你说「审查这个 PR 的安全问题」，Claude 会读到描述、识别匹配，并自动调用技能。你也可以用 /security-review 显式调用。

它与命令的关键区别是：技能可以一起打包支持文件。上面的 @DETAILED_GUIDE.md 引用，会拉入与 SKILL.md 放在一起的详细文档。命令是单文件，技能则是一个包。

个人技能放在 ~/.claude/skills/，可用于所有项目。

# agents/ 文件夹：专业化的子智能体角色

任务复杂到值得交给专门角色时，你可以在 .claude/agents/ 中定义子智能体角色。每个智能体是一个 Markdown 文件，有自己的系统提示词、工具权限和模型偏好：

```plaintext
.claude/agents/
├── code-reviewer.md
└── security-auditor.md
```

code-reviewer.md 的示例如下：

```markdown
---
name: code-reviewer
description: Expert code reviewer. Use PROACTIVELY when reviewing PRs,
  checking for bugs, or validating implementations before merging.
model: sonnet
tools: Read, Grep, Glob
---
You are a senior code reviewer with a focus on correctness and maintainability.

When reviewing code:
- Flag bugs, not just style issues
- Suggest specific fixes, not vague improvements
- Check for edge cases and error handling gaps
- Note performance concerns only when they matter at scale
```

> **编者补译：子智能体示例的英文。** `code-reviewer` 的描述为「专业代码审查员。审查 PR、检查 bug 或在合并前验证实现时，要主动使用」。模型为 sonnet，工具为 Read、Grep、Glob。正文为「你是一名专注于正确性和可维护性的高级代码审查员」。审查要求：标出 bug，不只是风格问题；给出具体修复建议，而非笼统改进；检查边界情况与错误处理缺口；只在规模扩大后确实重要时指出性能问题。

Claude 需要代码审查时，就会在独立上下文窗口里派生这个智能体。它完成工作、压缩发现，然后汇报。主会话不会被数千 token 的中间探索填满。

tools 字段限制智能体能做什么。安全审计员只需要 Read、Grep、Glob，不该写文件。这种限制是有意设计的，值得明确写出。

model 字段让你为聚焦的任务使用更便宜、更快的模型。Haiku 很适合大多数只读探索，把 Sonnet 和 Opus 留给真正需要它们的工作。

个人智能体放在 ~/.claude/agents/，可用于所有项目。

![图](images/a100-003.jpg)

**编者补译：正文图 4（子智能体上下文）。**

| 图中文字 | 中译 |
|---|---|
| Main Agent / context window filling up / developer | 主智能体 / 上下文窗口正在填满 / 开发者 |
| spawns subagent with task | 派生子智能体并分配任务 |
| “here’s your job: review this code” | 「这是你的任务：审查这段代码」 |
| model: haiku or sonnet | 模型：haiku 或 sonnet |
| one cycle / parent context stays clean | 一个循环 / 父上下文保持干净 |
| Subagent: code-reviewer / fresh context window | 子智能体：代码审查员 / 全新上下文窗口 |
| only sees: system prompt + this task / fully isolated | 只看到系统提示词与这项任务 / 完全隔离 |
| returns compressed findings / Result | 返回压缩后的发现 / 结果 |
| all the exploration stays inside the subagent | 全部探索留在子智能体内部 |
| only the answer comes back | 只有答案返回 |
| without subagents / context pollution | 没有子智能体时 / 上下文污染 |
| The subagent absorbs all the messy exploration. The main agent only gets the answer. | 子智能体吸收所有杂乱探索，主智能体只得到答案。 |

大弯箭头由主智能体向下派发任务，再由结果向上返回；中间环形箭头表示一个循环。图中没有上下文百分比，也没有写达到某个阈值就自动派生。

# settings.json：权限与项目配置

.claude/ 中的 settings.json 控制 Claude 可以做什么、不可以做什么。Hooks 也放在这里；你还会在这里定义 Claude 能运行哪些工具、能读哪些文件，以及执行某些命令前是否需要询问。

完整文件如下：

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(npm run *)",
      "Bash(git status)",
      "Bash(git diff *)",
      "Read",
      "Write",
      "Edit"
    ],
    "deny": [
      "Bash(rm -rf *)",
      "Bash(curl *)",
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}

```

## 各部分的作用

$schema 这一行在 VS Code 或 Cursor 中启用自动补全及行内校验。始终写上它。

allow 列表包含 Claude 无须确认即可运行的命令。多数项目的合适 allow 列表包括：

- Bash(npm run *) 或 Bash(make *)，让 Claude 自由运行你的脚本。
- Bash(git *)，用于只读 git 命令。
- Read、Write、Edit、Glob、Grep，用于文件操作。

deny 列表包含完全禁止的命令，不管什么情况都不能运行。合理的 deny 列表会禁止：

- rm -rf 等破坏性 shell 命令。
- curl 等直接访问网络的命令。
- .env 及 secrets/ 中的敏感文件。

如果某项既不在 allow，也不在 deny，Claude 就会先询问再继续。这种中间地带是有意保留的：你不必提前预料每条可能的命令，也能有一道安全网。

## 用 settings.local.json 做个人覆盖

思路与 CLAUDE.local.md 一样。对于不想提交的权限调整，创建 .claude/settings.local.json。它会自动被 git 忽略。

# 全局 ~/.claude/ 文件夹

你不常直接操作这个文件夹，但知道它装了什么很有用。

~/.claude/CLAUDE.md 会在所有项目的每次 Claude Code 会话中加载。这里适合放个人编程原则、偏好的风格，或不管在哪个仓库都希望 Claude 记住的事情。

~/.claude/projects/ 为每个项目保存会话记录与自动记忆。Claude Code 工作时，会自动给自己记录笔记：发现的命令、观察到的模式、架构理解。这些内容跨会话持久存在，你可以用 /memory 浏览、编辑。

~/.claude/commands/ 和 ~/.claude/skills/ 保存所有项目都能使用的个人命令与技能。

一般不必手动管理它们。但当 Claude 好像「记得」你从没告诉过它的事，或你想清空某个项目的自动记忆、重新开始时，知道它们存在就很方便。

## 全貌

这些内容合在一起如下：

```plaintext
your-project/
├── CLAUDE.md                  # Team instructions (committed)
├── CLAUDE.local.md            # Your personal overrides (gitignored)
│
└── .claude/
    ├── settings.json          # Permissions, hooks, config (committed)
    ├── settings.local.json    # Personal permission overrides (gitignored)
    │
    ├── hooks/                 # Hook scripts referenced by settings.json
    │   ├── bash-firewall.sh   # PreToolUse: block dangerous commands
    │   ├── auto-format.sh     # PostToolUse: format files after edits
    │   └── enforce-tests.sh   # Stop: ensure tests pass before finishing
    │
    ├── rules/                 # Modular instruction files
    │   ├── code-style.md
    │   ├── testing.md
    │   └── api-conventions.md
    │
    ├── skills/                # Auto-invoked workflows
    │   ├── security-review/
    │   │   └── SKILL.md
    │   └── deploy/
    │       └── SKILL.md
    │
    └── agents/                # Specialized subagent personas
        ├── code-reviewer.md
        └── security-auditor.md

~/.claude/
├── CLAUDE.md                  # Your global instructions
├── settings.json              # Your global settings + hooks
├── skills/                    # Your personal skills (all projects)
├── agents/                    # Your personal agents (all projects)
└── projects/                  # Session history + auto-memory
```

> **编者补译：总目录树的英文注释。** CLAUDE.md 是提交进仓库的团队指令，CLAUDE.local.md 是被 git 忽略的个人覆盖。settings.json 保存提交进仓库的权限、hooks 与配置；settings.local.json 是不提交的个人权限覆盖。hooks/ 保存 settings.json 引用的脚本，三个脚本分别在工具运行前阻止危险命令、在编辑后格式化文件、在停止前确保测试通过。rules/ 保存模块化指令文件；skills/ 保存自动调用的工作流；agents/ 保存专业化子智能体角色。全局目录中的 CLAUDE.md 是全局指令，settings.json 是全局设置及 hooks，skills/ 是所有项目共用的个人技能，agents/ 是个人智能体，projects/ 是会话历史及自动记忆。树中的路径、文件名和顺序未作更改。

# 一个实用的起步配置

如果你从零开始，可以按下面的顺序做。

第 1 步：在 Claude Code 中运行 /init。它会读取项目，生成起步用的 CLAUDE.md。编辑它，只留下必要内容。

第 2 步：添加 .claude/settings.json，写入适合技术栈的 allow/deny 规则。至少允许你的运行命令，禁止读取 .env。

第 3 步：为最常做的工作流创建一两个命令。代码审查、修复 issue 都是不错的起点。

第 4 步：项目扩大、CLAUDE.md 越来越拥挤时，把指令拆到 .claude/rules/ 中；适合按路径限定的，就限定路径。

第 5 步：添加 ~/.claude/CLAUDE.md，写个人偏好。例如「始终先写类型，再写实现」，或「相比面向类的写法，更偏好函数式模式」。

对于 95% 的项目，你真正需要的就这些。有值得打包复用的复杂工作流时，再引入技能和智能体。

## 关键认识

.claude 文件夹实际上是一套协议，用来告诉 Claude：你是谁、项目做什么、它应该遵循什么规则。定义得越清楚，你花在纠正 Claude 上的时间就越少，它做有用工作的时间就越多。

CLAUDE.md 是杠杆作用最大的文件。先把它做好，其他都是优化。

从小处开始，边用边完善，把它当成项目里的其他基础设施：一旦配置得当，就能每天带来回报。

---

到这里就结束了！

如果你喜欢这篇文章，

可以来找我 → @akshay_pachaar ✔️

我每天分享 AI、机器学习及 vibe coding 的教程和见解。
