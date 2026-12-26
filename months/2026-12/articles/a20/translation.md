# 长时运行智能体的有效约束框架（Effective harnesses for long-running agents）

![](images/00-cover.jpg)

随着 AI 智能体（agent）变得更强，开发者越来越多地让它们承担复杂任务，这些任务需要持续数小时、甚至数天的工作。然而，如何让智能体跨多个上下文窗口（context window）持续取得进展，仍然是一个开放问题。

长时运行智能体（long-running agent）的核心挑战在于，它们必须在离散的会话中工作，而每个新会话开始时，对之前发生的事情没有任何记忆。想象一个由轮班工程师负责的软件项目：每位新到的工程师都不记得上一班发生了什么。因为上下文窗口有限，也因为大多数复杂项目无法在单个窗口内完成，智能体需要一种办法来弥合各次编码会话之间的缺口。

我们开发了一套由两部分组成的解决方案，使 [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) 能够跨许多上下文窗口有效工作：一个**初始化智能体（initializer agent）**在首次运行时搭建环境，一个**编码智能体（coding agent）**负责在每个会话中取得增量进展，同时为下一个会话留下清晰的产物（artifact）。你可以在配套的 [quickstart](https://github.com/anthropics/claude-quickstarts/tree/main/autonomous-coding) 中找到代码示例。

## 长时运行智能体问题（The long-running agent problem）

Claude Agent SDK 是一个强大的通用智能体约束框架（harness），擅长编码，也擅长其他需要模型使用工具来收集上下文、制定计划并执行的任务。它具备上下文管理能力，例如压缩（compaction），使智能体能够在不耗尽上下文窗口的情况下处理一项任务。理论上，有了这套设置，智能体应当有可能在任意长的时间内持续做有用的工作。

然而，压缩并不充分。开箱即用时，即便是像 Opus 4.5 这样的前沿编码模型，在 Claude Agent SDK 上跨多个上下文窗口循环运行，如果只给它一个高层提示，例如「构建一个 [claude.ai](http://claude.ai/) 的克隆」，也达不到做出生产质量 Web 应用的程度。

Claude 的失败表现为两种模式。第一种，智能体倾向于一次做太多——本质上是试图一次性做完（one-shot）整个应用。这常常导致模型在实现中途用尽上下文，让下一个会话面对一个只实现了一半、又没有文档记录的功能。智能体随后不得不猜测发生了什么，并花大量时间试图让基础应用重新工作。即便有压缩，这种情况仍会发生，因为压缩并不总是把完全清晰的指令传给下一个智能体。

第二种失败模式往往出现在项目较晚的阶段。一些功能已经建成之后，后来的一个智能体实例会四处看看，看到已经有了进展，就宣布这项工作已经完成。

这把问题分成两部分。第一，我们需要搭建一个初始环境，为给定提示所要求的*全部*功能打下基础，从而使智能体能够逐步、逐个功能地工作。第二，我们应该提示每个智能体朝目标取得增量进展，同时在会话结束时把环境留在干净状态（clean state）。我们所说的「干净状态」，是指适合合并到主分支的那种代码：没有重大缺陷，代码有序且文档良好；总体上，一位开发者可以轻松开始做一项新功能，而不必先清理一份无关的烂摊子。

在内部实验中，我们用一套由两部分组成的方案来应对这些问题：

1. 初始化智能体：最早的那次智能体会话使用专门的提示，要求模型搭建初始环境：一个 `init.sh` 脚本、一个记录各智能体已做工作的 claude-progress.txt 文件，以及一次展示新增了哪些文件的初始 git commit。
2. 编码智能体：之后的每一次会话都要求模型取得增量进展，然后留下结构化更新。[^1]

这里的关键洞察，是找到一种办法，让智能体在以全新的上下文窗口起步时，能迅速理解工作所处的状态。这是靠 claude-progress.txt 文件与 git 历史一起完成的。这些做法的灵感，来自知道高效的软件工程师每天会做什么。

## 环境管理（Environment management）

在更新后的 [Claude 4 提示指南（Claude 4 prompting guide）](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices#multi-context-window-workflows) 中，我们分享了多上下文窗口工作流（multi-context window workflow）的一些最佳实践，其中包括一种约束框架结构：对「最早的那个上下文窗口使用一份不同的提示」。这份「不同的提示」要求初始化智能体搭建环境，放入未来的编码智能体要有效工作所需要的全部必要上下文。在这里，我们对这类环境的若干关键组成部分做更深入的展开。

### 功能清单（Feature list）

为了应对智能体一次性做完整应用、或过早认为项目已经完成的问题，我们提示初始化智能体写一份全面的功能需求文件，把用户的初始提示展开。在 [claude.ai](http://claude.ai/) 克隆示例中，这意味着超过 200 个功能，例如「用户可以打开一个新对话，输入一条查询，按下回车，并看到一条 AI 回复」。这些功能最初全部标记为「失败（failing）」，这样后来的编码智能体就能对完整功能长什么样有一份清晰的轮廓。

```
{
    "category": "functional",
    "description": "New chat button creates a fresh conversation",
    "steps": [
      "Navigate to main interface",
      "Click the 'New Chat' button",
      "Verify a new conversation is created",
      "Check that chat area shows welcome state",
      "Verify conversation appears in sidebar"
    ],
    "passes": false
  }
```

示例字符串译文：description 为「New Chat 按钮会创建一段新的对话」；steps 依次为「进入主界面」「点击 ‘New Chat’ 按钮」「确认已创建一段新对话」「检查聊天区域显示的是欢迎状态」「确认该对话出现在侧边栏」；passes 为 false。

我们提示编码智能体只通过更改 passes 字段的状态来编辑这个文件，并使用措辞很强的指令，例如「删除或编辑测试是不可接受的，因为这可能导致功能缺失或有缺陷」。经过一些实验之后，我们最终选用 JSON 来做这件事，因为与 Markdown 文件相比，模型不那么容易不恰当地更改或覆盖 JSON 文件。

### 增量进展（Incremental progress）

有了这套初始环境脚手架之后，下一轮的编码智能体被要求一次只做一个功能。后来发现，这种增量做法对于应对智能体一次做太多的倾向至关重要。

一旦开始按增量方式工作，模型在做出代码变更之后把环境留在干净状态，仍然必不可少。在我们的实验中，我们发现，引出这种行为的最好办法，是要求模型用带描述的 commit message 把进展提交到 git，并在进度文件（progress file）里写下进展摘要。这让模型可以用 git 回退糟糕的代码变更，并恢复代码库的可工作状态。

这些做法也提高了效率，因为它们去掉了这样一种必要：智能体不得不猜测发生了什么，并把时间花在试图让基础应用重新工作上。

### 测试（Testing）

我们观察到的最后一个主要失败模式，是 Claude 倾向于在没有适当测试的情况下，把一个功能标记为完成。在没有明确提示时，Claude 往往会做出代码变更，甚至用单元测试、或针对开发服务器的 `curl` 命令来做测试，但会没能认识到该功能在端到端（end-to-end）上并不工作。

在构建 Web 应用的情况下，一旦被明确提示去使用浏览器自动化工具、并像人类用户那样做全部测试，Claude 在端到端验证功能方面大多做得不错。

![Claude 通过 Puppeteer MCP 服务器测试 claude.ai 克隆时截取的屏幕截图。](images/01.gif)

Claude 通过 Puppeteer MCP 服务器测试 claude.ai 克隆时截取的屏幕截图。

图译：动图为 5 帧、15 秒的屏幕录制，画面是 claude.ai 克隆应用的界面：左侧是会话列表（Search conversations、New Chat、Python Programming Assistan… 等），顶部模型选择器显示「Claude 3.5 Sonnet」，欢迎页写着「Welcome to Claude」「Start a conversation or choose an example below to get started」，下面有 Write Code、Create Content、Get Ideas、Analyze & Plan 四张示例卡片；随后在输入框发送「Write a simple Python function to calculate fibonacci numbers」（写一个计算斐波那契数的简单 Python 函数），模型给出代码和 Notes 列表。

为 Claude 提供这类测试工具，显著改善了表现，因为智能体能够识别并修复那些单从代码上看并不明显的缺陷。

一些问题仍然存在，例如 Claude 的视觉能力有局限，浏览器自动化工具也有局限，因此很难识别每一种缺陷。举例来说，Claude 无法通过 Puppeteer MCP 看到浏览器原生的 alert 模态框（alert modal），依赖这些模态框的功能因此往往更容易出缺陷。

## 迅速进入状态（Getting up to speed）

有了上面所有这些之后，每个编码智能体都会被提示走完一系列步骤来摸清方位，其中有些相当基础，但仍然有帮助：

1. *运行 `pwd`，看看你正在哪个目录里工作。你只能编辑这个目录中的文件。*
2. *阅读 git 日志和进度文件，以便迅速了解最近在做的工作。*
3. *阅读功能清单文件，选择一个尚未完成、优先级最高的功能来做。*

这种方法在每个会话里为 Claude 节省一些 token，因为它不必自己弄清楚如何测试代码。让初始化智能体写一个可以启动开发服务器的 init.sh 脚本，然后在实现新功能之前先跑一遍基本的端到端测试，也会有帮助。

在 claude.ai 克隆这个例子里，这意味着智能体总是先启动本地开发服务器，并用 Puppeteer MCP 开始一段新对话、发送一条消息、再收到一条回复。这确保 Claude 能够迅速识别应用是否被留在了损坏状态，并立刻修复任何已有缺陷。如果智能体反过来先去实现一个新功能，它很可能会把问题弄得更糟。

在这些安排之下，一个典型会话会以下面这些助手消息开始：

```
[Assistant] I'll start by getting my bearings and understanding the current state of the project.
[Tool Use] <bash - pwd>
[Tool Use] <read - claude-progress.txt>
[Tool Use] <read - feature_list.json>
[Assistant] Let me check the git log to see recent work.
[Tool Use] <bash - git log --oneline -20>
[Assistant] Now let me check if there's an init.sh script to restart the servers.
<Starts the development server>
[Assistant] Excellent! Now let me navigate to the application and verify that some fundamental features are still working.
<Tests basic functionality>
[Assistant] Based on my verification testing, I can see that the fundamental functionality is working well. The core chat features, theme switching, conversation loading, and error handling are all functioning correctly. Now let me review the tests.json file more comprehensively to understand what needs to be implemented next.
<Starts work on a new feature>
```

会话文字译文：

```
[Assistant] 我先摸清方位，了解项目的当前状态。
[Tool Use] <bash - pwd>
[Tool Use] <read - claude-progress.txt>
[Tool Use] <read - feature_list.json>
[Assistant] 让我查看 git 日志，看看最近的工作。
[Tool Use] <bash - git log --oneline -20>
[Assistant] 现在让我检查是否有 init.sh 脚本可以重启服务器。
<启动开发服务器>
[Assistant] 很好！现在让我打开应用，验证一些基础功能是否仍在工作。
<测试基础功能>
[Assistant] 根据我的验证测试，基础功能工作良好。核心聊天功能、主题切换、对话加载和错误处理都在正常运行。现在让我更全面地查看 tests.json 文件，弄清下一步需要实现什么。
<开始做一个新功能>
```

## 智能体失败模式与解决方案（Agent failure modes and solutions）

| 问题 | 初始化智能体的行为 | 编码智能体的行为 |
| --- | --- | --- |
| Claude 过早宣布整个项目已经完成。 | 建立功能清单文件：根据输入规格，建立一份结构化的 JSON 文件，列出一系列端到端的功能描述。 | 会话开始时阅读功能清单文件。选择一个功能开始着手。 |
| Claude 把环境留在带有缺陷或进展未记录的状态。 | 写入初始 git 仓库和进度笔记文件。 | 会话开始时阅读进度笔记文件和 git commit 日志，并在开发服务器上跑一次基本测试，以抓住任何未记录的缺陷。会话结束时写一次 git commit 和进度更新。 |
| Claude 过早把功能标记为已完成。 | 建立功能清单文件。 | 自行验证所有功能。只有在仔细测试之后，才把功能标记为「通过（passing）」。 |
| Claude 不得不花时间弄清如何运行这个应用。 | 编写一个能运行开发服务器的 `init.sh` 脚本。 | 会话开始时阅读 `init.sh`。 |

概括长时运行 AI 智能体中四种常见失败模式及其解决方案。

## 未来工作（Future work）

这项研究展示了长时运行智能体约束框架中的一套可能方案，使模型能够跨许多上下文窗口取得增量进展。然而，仍然存在开放问题。

最值得注意的是，目前仍不清楚：是单一的、通用的编码智能体在各种上下文中表现最好，还是通过多智能体架构（multi-agent architecture）可以取得更好的表现。看起来有道理的是，专门化的智能体——例如测试智能体、质量保证智能体（quality assurance agent）或代码清理智能体——有可能在软件开发生命周期的各个子任务上做得更好。

此外，这个演示是为全栈（full-stack）Web 应用开发而优化的。一个未来方向，是把这些发现推广到其他领域。这些经验中的一部分或全部，有可能应用到例如科学研究或金融建模（financial modeling）所需要的那类长时运行智能体任务上。

## 脚注（Footnotes）

[^1]: 这里把它们称为不同的智能体，只是因为它们最初的用户提示不同；系统提示、工具集合和整体智能体约束框架在其他方面完全相同。

## 致谢（Acknowledgments）

撰稿：Justin Young。特别感谢 David Hershey、Prithvi Rajasakeran、Jeremy Hadfield、Naia Bouscal、Michael Tingley、Jesse Mu、Jake Eaton、Marius Buleandara、Maggie Vo、Pedram Navid、Nadine Yasser 和 Alex Notov 的贡献。

这项工作凝聚了 Anthropic 多个团队的共同努力，正是他们让 Claude 能安全地进行长时程自主软件工程，尤其是 code RL 与 Claude Code 团队。有兴趣贡献的候选人欢迎通过 [anthropic.com/careers](http://anthropic.com/careers) 申请。
