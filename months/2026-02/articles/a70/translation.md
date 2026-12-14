# Pi：OpenClaw 内部的极简智能体

作者：Armin Ronacher


这周，除非你完全与世隔绝，否则应该注意到了：我的朋友 Peter 的一个项目[在互联网上火了](https://en.wikipedia.org/wiki/OpenClaw)。它换过好几个名字，最新的叫 [OpenClaw](https://openclaw.ai/)。你在新闻里看到的名字，也可能是 ClawdBot 或 MoltBot，取决于读到报道的时间。它是一个接入你所选通信渠道、[直接运行代码](https://lucumr.pocoo.org/2025/7/3/tools/)的智能体。

你可能不太熟悉的是，OpenClaw 底层用的是一个叫 [Pi](https://github.com/badlogic/pi-mono/) 的小型编码智能体。而 Pi 恰好是我目前几乎唯一在用的编码智能体。过去几周，我越来越像在替它卖力吆喝。最近讲过一次相关演讲后，我才意识到，自己还没在博客上写过 Pi。所以我想交代一下，为什么我如此着迷于它，以及它与 OpenClaw 有什么关系。

Pi 的作者是 [Mario Zechner](https://mariozechner.at/)。Peter 追求的是「带点疯狂的科幻感」[^1]，Mario 则很务实。两人的路数不同，但 OpenClaw 和 Pi 都遵循同一个想法：大语言模型（LLM）很擅长编写和运行代码，那就顺着这个优势去做。我觉得这并非巧合，因为去年正是 Peter 让我和 Mario 迷上了这个想法，以及智能体。

## Pi 是什么？

Pi 是一个编码智能体。这样的智能体已经有很多了。说实话，现在你随便选一个现成产品，大概都能体验到让智能体参与编程是什么感觉。我在博客的评测里肯定过 AMP。其中一个让我很有共鸣的原因是：AMP 真像是一群已经沉迷智能体编程、也试过好几种做法并摸索出哪些有效的人做出来的产品，而不只是给它套一个花哨的界面。

Pi 吸引我，主要有两个原因：

- 首先，它的核心非常小。在我知道的智能体里，它的系统提示词最短，而且只有四个工具：Read、Write、Edit、Bash。
- 其次，它用一套扩展系统弥补了核心的精简。扩展还可以把状态持久化到会话中，这一点非常强大。

还有一点额外的好处：Pi 本身就是一款写得很好的软件。它不闪屏，不占用很多内存，不会莫名其妙出故障，很可靠。作者对放进软件里的每一件东西都很用心。

Pi 同时也是一组小组件，你可以在上面构建自己的智能体。OpenClaw 就是这么做出来的；我自己的小 Telegram 机器人，以及 Mario 的 [mom](https://github.com/badlogic/pi-mono/tree/main/packages/mom)，也都如此。如果你想做一个连接到某种渠道的智能体，把 Pi 自己和 mom 指给它看，它就能替你变出一个来。

## Pi 没有哪些东西

要理解 Pi 有什么，更重要的是理解它没有什么、为什么没有，以及更重要的：为什么以后也不会有。最显眼的缺项是 MCP 支持。Pi 本身不支持 MCP。你当然可以为此写一个扩展，也可以像 OpenClaw 那样使用 [mcporter](https://github.com/steipete/mcporter)。mcporter 会通过命令行接口或 TypeScript 绑定暴露 MCP 调用；你的智能体也许能拿它做点事情。也可能不行，我也不知道 :)

这并不是偷懒漏做，而是 Pi 的工作理念决定的。Pi 的整个想法是：如果你希望智能体做一件它还不会做的事，不必先去下载一个扩展、一个 skill 或类似的东西。你可以让智能体自己扩展。它鼓励的正是编写代码、运行代码。

这并不意味着不能下载扩展，Pi 完全支持这么做。只是，除了直接下载别人的扩展，你也可以把一个已有扩展指给智能体看，对它说：照着那边那个做，但按我的喜好改这几处。

## 为了让智能体构建智能体而设计

看看 Pi，以及建立在它之上的 OpenClaw，就会发现软件可以像黏土一样被塑造。这对底层架构提出了一些要求，也带来了一些必须纳入核心设计的约束。

例如，Pi 底层的 AI SDK 在设计上允许一个会话包含来自不同模型提供商的多种消息。它知道会话在不同提供商之间的可移植性有限，因此不会过度依赖某一家独有、无法迁移到别家的功能。

其次，除了模型消息，它还会在会话文件里保存自定义消息。扩展可以用它们存储状态，系统本身也可以用来保存完全不发给 AI、或者只发其中一部分的信息。

因为有了这套机制，扩展状态又可以持久化到磁盘，Pi 就内置了热重载：智能体可以写代码、重新加载、测试，反复循环，直到扩展真正能用。它还附带了文档和示例，供智能体用来扩展自身。更棒的是，Pi 中的会话是树状的。你可以在会话内分支和跳转，这带来了很多有意思的机会。比如，临时岔出去修一个坏掉的智能体工具，不必消耗主会话的上下文。工具修好后，我可以把会话退回先前的位置，Pi 会总结另一个分支里发生过什么。

这些设计很重要。想想 MCP 的工作方式：对于大多数模型提供商，MCP 工具和其他供 LLM 调用的工具一样，需要在会话开始时加载到系统上下文，或者其中的工具区。这样一来，想完整重载工具的行为，却又不让整个缓存失效、不让 AI 搞混先前调用与现在调用的差异，就变得非常困难，甚至不可能。

## 放在上下文之外的工具

Pi 扩展可以注册供 LLM 调用的工具，我偶尔会觉得这很有用。比如，虽然我批评过 Beads 的实现方式，但我确实觉得，让智能体能够使用待办清单是一件很有价值的事。我自己就在用一个专供智能体使用的、本地运行的 issue 跟踪器，它也是我让智能体自己写出来的。由于我希望智能体也能管理待办事项，所以在这个场景下，我给它加了一个工具，没有做成 CLI。我觉得，这样的形式与问题规模相称。它也是目前唯一额外加载到我上下文里的工具。

不过，我给智能体加的东西，大多数都是 skill 或 TUI（终端用户界面）扩展，用来改善我的使用体验。除了斜杠命令，Pi 的扩展还可以直接在终端中渲染自定义 TUI 组件：加载动画、进度条、交互式文件选择器、数据表格、预览面板。这个 TUI 很灵活，Mario 甚至证明了[可以在里面运行 Doom](https://x.com/badlogicgames/status/2008702661093454039)。这不实用，但既然 Doom 都能跑，做个有用的仪表盘或调试界面当然也不在话下。

我想挑几个自己的扩展，让你看看能做什么。你可以原样使用它们，但真正想鼓励的是：把其中一个指给你的智能体看，再随你心意修改。

### [`/answer`](https://github.com/mitsuhiko/agent-stuff/blob/main/extensions/answer.ts)

我[不用 plan mode](https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode/)。我鼓励智能体提问，并与它来回讨论，这样很有效。但我不喜欢给智能体一个提问工具后出现的那种结构化问答对话框。我更喜欢它自然地写文字，穿插解释和图示。

问题在于，直接夹在回复里逐个回答问题，很容易乱。所以 `/answer` 会读取智能体的上一条回复，提取所有问题，再把它们整理到一个好用的输入框里。

![展示提问对话框的 /answer 扩展](images/pi-answer.png)

> 原图转写中译（非原生正文）：窗口标题为 `π - lucumr`。助手第 3 题：「你希望支持的最低 Python 版本是什么？」解释是：它会写入 `pyproject.toml` 的 `requires-python`，决定可用的语言特性，例如 `match` 语句需要 3.10+，较新的类型标注语法需要 3.9+；支持旧版本能覆盖更多用户，但会限制现代语法，新版本则让代码更简洁、受众范围更小。随后写着：「告诉我答案，我就为你搭建项目骨架！」
>
> 面板为 `Questions (1/3)`，三个进度点中第一个高亮。当前问题：「项目名称是什么？」说明：「这会成为目录名、包名，以及用户 `pip install` 的名称。以后再改就得更新各处导入，所以最好一开始就想好。」当前答案输入为 `test-project`，末尾仍有光标；图中未显示第 2 题及最低版本的答案。
>
> 快捷键：`Tab/Enter` 下一题；`Shift+Tab` 上一题；`Shift+Enter` 换行；`Esc` 取消。底栏为 `~/Development/lucumr (main)`；状态原样为 `↑20 ↓595 R4.7k W5.0k $0.049 2.7%/200k (auto)`；模型为 `(anthropic) claude-opus-4-5 • medium`。这是输入中的示例，不能据此认定项目已经创建。

### [`/todos`](https://github.com/mitsuhiko/agent-stuff/blob/main/extensions/todos.ts)

虽然我批评 [Beads](https://github.com/steveyegge/beads) 的实现，但让智能体有一份待办清单，确实有用。`/todos` 命令会展示 `.pi/todos` 中以 Markdown 文件保存的全部事项。我和智能体都能修改它们，会话还可以认领任务，把任务标为进行中。

<iframe width="100%" style="aspect-ratio: 16/9" src="https://www.youtube.com/embed/ZcKbzxziA5k" frameborder="0" allowfullscreen></iframe>

原文此处嵌入的 `/todos` 演示视频：https://www.youtube.com/watch?v=ZcKbzxziA5k

### [`/review`](https://github.com/mitsuhiko/agent-stuff/blob/main/extensions/review.ts)

随着越来越多的代码由智能体编写，连智能体都没先审过的半成品就直接扔给人看，实在没什么道理。Pi 的会话是树状的，所以我可以分出一个全新的审查上下文，取得审查发现后，再回到主会话修复。

![展示审查预设选项的 /review 扩展](images/pi-review.png)

> 原图转写中译（非原生正文）：窗口标题 `π - elwing`。顶部依次列出 `~/Development/agent-stuff/pi-extensions/review.ts`、`~/Development/agent-stuff/pi-extensions/todos.ts`、`~/Development/agent-stuff/pi-extensions/uv.ts`、`~/Development/agent-stuff/pi-extensions/whimsical.ts`；主题区为 `[Themes]` → `user` → `~/Development/agent-stuff/pi-themes/nightowl.json`。
>
> 菜单标题：「选择审查预设」。全部五项依次为：审查一次提交；审查一个拉取请求（GitHub PR）；与基准分支比较审查（local，本地，当前选中）；审查未提交的改动；自定义审查指令。提示为「按 Enter 确认，按 Esc 返回」。工作目录是 `~/Development/elwing (main)`，状态为 `0.0%/200k (auto)`，模型为 `(anthropic) claude-opus-4-5 • medium`。这里只显示预设选择，没有显示审查结果。

这个界面参考了 Codex，可以方便地审查提交、diff、未提交改动或者远程 PR。提示词会关注我在意的事情，因此我能得到想要的提醒，比如我要求它指出新加的依赖。

### [`/control`](https://github.com/mitsuhiko/agent-stuff/blob/main/extensions/control.ts)

这是一个我在实验、但还没有日常使用的扩展。它让一个 Pi 智能体给另一个发送提示词。这是个没有复杂编排的简单多智能体系统，很适合做实验。

### [`/files`](https://github.com/mitsuhiko/agent-stuff/blob/main/extensions/files.ts)

它会列出会话里所有改过或引用过的文件。你可以在 Finder 中显示它们，在 VS Code 中比较差异，用快速查看预览，或在提示词里引用。`shift+ctrl+r` 可以快速查看最近提到的文件，智能体生成 PDF 时尤其方便。

其他人也写了扩展，比如 [Nico 的 subagent 扩展](https://github.com/nicobailon/pi-subagents)，还有 [interactive-shell](https://www.npmjs.com/package/pi-interactive-shell)，后者允许 Pi 在一个可观察的 TUI 覆盖层里，自主操作交互式 CLI。

## 构建软件的软件

这些只是你能用智能体做什么的一些想法。重点在于：这些东西没有一样是我亲手写的，都是智能体照我的要求做出来的。我叫 Pi 写一个扩展，它就写了。没有 MCP，没有社区 skill，什么都没有。别误会，我用了大量 skill，但都是我的铁疙瘩亲手打造的，不是从哪里下载的。例如，我已经把用于浏览器自动化的所有 CLI 或 MCP，全部换成了一个[直接使用 CDP 的 skill](https://github.com/mitsuhiko/agent-stuff/blob/main/skills/web-browser/SKILL.md)。其他方案也能用，也并不差；只是这样做很简单、很自然。智能体自己维护自己的功能。

我的智能体有[不少 skill](https://github.com/mitsuhiko/agent-stuff/tree/main/skills)。很重要的一点是，不需要的我就扔掉。例如，我给它做了一个 skill，用来读取其他工程师分享的 Pi 会话，这对代码审查很有帮助。还有一个 skill，帮助它按我的要求写提交说明、执行提交，以及更新 changelog。这些原本都是斜杠命令，我正在把它们迁成 skill，看看效果能不能一样好。我还有一个 skill，希望能帮助 Pi 使用 `uv` 而非 `pip`；同时，我也加了一个自定义扩展，拦截对 `pip` 和 `python` 的调用，把它们重定向到 `uv`。

与 Pi 这样极简的智能体一起工作，让我着迷的一部分原因，是它让你真正体验到「使用能构建更多软件的软件」这个想法。把它推到极致，就是去掉界面和输出，再把它接到聊天里。这正是 OpenClaw 在做的事。看着它惊人的增长，我越来越觉得，这会以某种形式成为我们的未来。

[^1]: https://x.com/steipete/status/2017313990548865292
