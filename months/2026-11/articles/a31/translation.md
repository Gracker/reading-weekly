# Uber 如何每月评估 100 万次 Agent Skill 调用

译自 UberEng 的 X Article《How Uber Evals 1 Million Agent Skill Invocations a Month》。中译由本书编者校订，图注、图中文字和编注由编者补译、整理，均使用了 AI 辅助。

作者：UberEng
原文：https://x.com/UberEng/status/2125008806249930999
同版博客另核：https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/

# 企业规模下的 Skill

Skill 是一份 Markdown 文件，用来教会 AI agent 把一件事做好，例如创建 pull request、查询指标库，或起草每周销售演示。Skill 是 Uber 软件工厂的基本组成部分之一。Uber 的共享 Skill 市场从 2025 年 10 月的 1 个，在一年内增长到 5000 多个。已有数千人写过 Skill；agent 在单月内调用 Skill 超过 100 万次。

在企业规模下，Skill 的管理、质量、效率和分发会带来许多挑战，也带来机会。这篇文章写给正在全公司推广 agent 的团队。我们分享如何改进 AI 赋能，以及如何让 agent 来帮忙。

## Skill 是什么

Skill 就是工作流，而「企业的原子单位是工作流。」[1] 一份 Skill 包装一条工作流：一份 runbook、一个团队流程，或专家亲手做的一项任务。它可以短到编辑一个 Linear® issue，也可以长到一次完整的根因分析。

磁盘上，Skill 是一个目录。其中的 SKILL.md 包含名称、描述和指令正文。目录里还可以放脚本和参考文件。Agent 分三阶段加载，因此哪怕有几千个 Skill，平时也只为每个 Skill 付出一小段描述：

- 始终加载：名称和描述，大约 100 token。Agent 用描述判断这条 Skill 是否适用。

- 运行时加载：正文，控制在 500 行以内。

- 按需加载：脚本和参考文件，只被需要它们的那一步读取。

![图 1：一个 Skill 文件夹，以及 agent 何时加载其中每一部分。](images/figure-01.png)

图 1｜Skill 的组成。示例目录 `summarize-changes/` 分三层。始终加载的是 `SKILL.md` 里的名称和描述，约 100 个 token。名称为 `summarize-changes`，描述是「总结尚未提交的 Git 改动。用户说『总结我的改动』时使用」。运行时才加载正文，不到 500 行，约 5,000 个 token。第一步获取差异，运行 `git diff --stat && git diff`；第二步概括差异，把相关改动归在一起，标出风险。`scripts/` 和 `references/` 只在用到的步骤读取。

Agent Skills 规范详细描述了这一开放格式。

## 分发 Skill

我们给所有人准备了一个统一存放 Skill 的地方，让它们能在人们使用 agent 的任何环境里轻松加载。实践下来最好的地方是 Git® 仓库，因为版本控制已经给每条 Skill 提供了负责人、评审和历史。

理清混乱：Always-On、Core 和 Domain

目标是让团队容易写 Skill，同时默认提供一套经过挑选的 Skill。为了又快又有质量，我们把市场分成三层；Skill 升级时，质量和效率的要求也跟着提高。升级时会跑我们的评估系统，并做一组质量和有用性检查。

- Domain。任何团队都可以开辟自己的区域。每个区域指定评审人，因此团队在一次同事批准和一次 CI 检查之后就能发布，不必等中央小组。

- Core。被广泛使用的 Skill 会迁到这里。它们经过推荐、测试，由一个团队维护，每次改动都由平台团队评审。

- Always-on。大约 100 个广泛有用的 Skill 对所有人默认开启，所以新员工第一次运行就带着 Skill。它们覆盖 pull request、代码评审、工具访问、数据分析和聊天。

![图 4：三层市场、一个 plugin 里有什么，以及从 pull request 到发布的路径。](images/figure-04.png)

图 4｜市场结构与维护分工。一个 Git 仓库、三层，Skill 向上升级，要求也随之提高。Always-on 给所有人安装：8 个 plugin、大约 100 个 Skill，覆盖 pull request、代码评审、数据和聊天。Core 是推荐层：将近 700 个 Skill，分布在 150 多个 plugin 里，由团队测试和维护。Domain 谁都可以开辟区域：4600 多个 Skill，分布在 120 多个区域，每个区域自己指定评审人。plugin 示例是 data-analyst/，含 plugin.json（名称、版本）、README.md 和 skills/；analyze/ 里有 SKILL.md（头部加步骤）、scripts/（由 agent 运行）和 references/（按需读取），后面还有 run-query/。流程是：01 向某个区域提 pull request；02 CI 检查名称、描述和元数据；03 该区域评审人批准一次；04 合并后，笔记本和网关更新。

每种 Agent 只装一次

支持多种不同 agent 是我们策略的一部分。这是机会，因为人们会选适合任务的 agent。这也是挑战，因为每种 agent 定义和安装 Skill 的方式不同。

我们做了一个叫 aifx 的 CLI，用来启动各类 agent 并保存配置。后来把它扩展成包含 Skill 管理、MCP 调用、可观测性，以及更高级的配置。aifx 处理各平台在 Skill 定义和安装上的差异。人或 agent 运行 `aifx plugin add data-analyst` 安装一组 Skill（称为 plugin），或运行 `aifx skill add analyze` 安装单个 Skill。aifx 把选择记进一份配置文件，并应用到接下来启动的任何 agent。在 Claude Code™、Codex™ 和 OpenCode™ 之间切换的工程师，会带着同一套 Skill。

![图 5：aifx 做什么。一个命令行工具给每个 agent 同一套登录、Skill 和工具。](images/figure-05.png)

图 5｜aifx 的作用。人或 agent 可以运行四条命令：`aifx plugin add data-analyst` 安装一组 Skill；`aifx skill add analyze` 安装一条 Skill；`aifx agent run claude` 带着 Skill 启动 agent；`aifx mcp call <server> <tool>` 调用工具。中间的 aifx 是一个命令行工具，管四件事：身份，agent 和工具共用一次登录；Skill，所有 agent 一份配置；工具，MCP 调用走同一个网关；遥测，每个 agent 里有一条用量 hook。右侧接到三类地方：所有 agent，包括 Claude Code、Codex、OpenCode、Cursor 和托管 agent；Skill 市场，也就是 Git 仓库，每台机器留一份副本；工具网关，一次登录后面有数千个 MCP 工具。

aifx 按层合并配置：公司默认、团队或项目、仓库、工作目录、用户，以及本地覆盖。后面的层只会增加 plugin，从不移除，因此仓库可以声明在其中工作的每个人都需要的 plugin。

![图 6：aifx 合并六层配置，并把结果写进每个 agent 自己的配置。](images/figure-06.png)

图 6｜同一份清单怎样转换成各个智能体的配置。六层配置从下往上叠加，后面的层只能加插件，不能删。① 公司默认配置，来自托管副本或 aifx 内置的默认值；② 小组，可以是一个团队或项目；③ 仓库根目录的 `.aifx/aifx.yaml`；④ 工作目录的 `.aifx/aifx.yaml`，针对单个项目；⑤ 用户的 `~/.aifx.yaml`，通过 `aifx plugin add` 添加；⑥ 用于实验的本地覆盖文件 `.aifx.local.yaml`。`aifx agent run` 合并配置后，分别为 Claude Code、Codex 写入插件和 Skill，为 OpenCode 写入 Skill。本地市场副本在后台刷新。云开发机和 Minion 也用同一套配置。

aifx 为工程师、数据科学家和其他角色管理 persona。它设定默认 Skill 和配置。

![图 7：一个 Skill 仓库供给笔记本上的 agent、托管 agent 和搜索。遥测、评估和 papercut 回到 Skill 负责人那里。](images/figure-07.png)

图 7｜所有智能体共用一个 Skill 仓库。仓库里每个 Skill 有 SKILL.md、脚本和参考文件。Core 由平台团队评审；Domain 有 126 个团队区域，各自有评审人。每个 pull request 都跑 CI，每个 plugin 有版本。aifx CLI 把一份清单翻译成每个 agent 的配置。网关同步在每次合并到主分支时运行。目录有 9 个来源，每 6 小时重建。笔记本上的 agent 是 Claude Code、Codex、OpenCode、Cursor。托管 agent 包括 Minion（后台编码 agent）、Fawkes（自动代码维护）和 uReview（AI 代码评审）。Cortana 负责聊天、网页和 persona。Skill 搜索在会话内部进行。回到负责人的路径是：hook 用量遥测、评估结果、agent 提交的 papercut，以及修复用的 pull request。

## Skill 发现

Skill 有几千个，帮助用户为某条工作流找到合适的 Skill 就很关键。我们有一个 find-skills Skill，能找到并下载高质量 Skill，在特定工作流里运行。为了支持发现，我们用评估和调用次数对 Skill 做了分类和排序，并生成 Skill 质量分。

借助内部 context graph，任何员工都可以问：「给我看同事在用、而我还没用的 Skill。」

![图 8：find-skills 如何为一条 prompt 找到 Skill。](images/figure-08.png)

图 8｜find-skills 怎样找到合适的 Skill。用户输入「查看项目当前进度」，智能体运行 find-skills，把搜索请求发到 Skills MCP 服务器。搜索结果按 Skill 质量和当前会话的上下文排序。找到合适的 Skill 后，就下载到当前工作流里运行。

## 测量 Skill 用量

我们用 OpenTelemetry 在 hooks 里从 agent 收集用量统计。这些 hooks 发送会话开始或工具调用这类事件，因此我们可以记录 Skill 使用及其上下文。当工具是 Skill 时，事件会记录 Skill、版本，以及是 agent 自己选的，还是用户敲了它的命令。事件不携带 prompt 文本，也不携带文件内容。

![图 9：用量事件从 agent 的 hook 到展示 Skill 用量的页面。](images/figure-09.png)

图 9｜从事件钩子到用量页面。Agent hook 在会话开始、每次工具调用和会话结束时运行，后台发送，失败也不会挡住会话。用量事件记录 Skill 及其版本、是 agent 选的还是人敲的、以及模型；明确不带 prompt 文本和文件内容。流水线每 3 小时跑一次，计算每条 Skill 的指标。结果去三处：用量仪表盘（趋势和排行榜）、目录排序（搜索结果顺序）、Skill Workshop 页面（每条 Skill 一页）。页脚写明：Claude Code 和 OpenCode 从 hook 发事件；Codex 的使用从读取 SKILL.md 推断；Cortana 的使用从 trace 推断。

根据这些事件，我们为每条 Skill 计算 12 项指标，其中包括用户数、留存、成本、延迟和错误。作者可以在 Skill Workshop（我们的编写工具）里该 Skill 的页面上看到它们。

![图 10：我们为每条 Skill 测量什么，以及每项测量用来做什么。](images/figure-10.png)

图 10｜每项 Skill 的 12 个指标及用途。① 用量：每日调用次数、用户数和会话数，用来看趋势和新 Skill。② 留存：28 天内至少有 3 天使用的用户，用于推荐。③ 覆盖面：每个插件的用户数、每个团队的调用次数，看各团队采用情况。④ 共同使用：同一会话里调用了哪些 Skill，用来识别跨 Skill 的工作流。⑤ 成本：比较每次调用前后的会话成本，看改动的代价。⑥ 上下文：每次调用新增的输入 token 数，找出哪些 Skill 占满了上下文。⑦ 延迟：实际耗时的中位数和第 90 百分位数，找出慢的 Skill。⑧ 错误：调用 Skill 后工具执行失败的情况，用于给小问题分类。⑨ 工具与模型：Skill 调用的工具和运行它的模型，用来查依赖。⑩ 版本：运行时用到的插件版本，看修复多久能生效。⑪ 智能体：按智能体统计调用次数，方便比较。⑫ 安装：统计添加和删除插件的命令，对照安装和实际使用。

## Skill 质量这场不会结束的仗

Skill 创造的是 agent 工作流，带来的挑战和 agent 本身不同。它们被期望在许多不同上下文里工作，在正确答案需要人类判断的领域里工作，也在许多不同的 agent 环境里工作。我们做了 Skill Workshop（一个 plugin 加 Web 应用），帮助 Skill 作者和用户通过科学方法、系统评估和用户反馈来改进 Skill。

Skill Workshop

Skill 有生命周期。作者写它、测它，再通过市场发布。然后作者根据真实运行情况改进它，直到更好的模型让它变得不再必要，它就退役。Skill Workshop 为每个阶段提供工作流，并为每条 Skill 提供一页，展示用量、成本和质量。

Skill 从一份定义清楚的 spec 开始。模型和 harness 变得很快，我们希望在迭代实现时 Skill 仍能继续工作。spec 保住 Skill 的意图：目标、产出、必须或禁止的工具动作，以及它面向的 agent 和模型。Skill Workshop 从 spec 编译出 SKILL.md 和测试 prompt，并在模型或 agent 变化时重新编译。

![图 11：Skill Workshop 里一条 Skill 的页面，以及三组工作流。](images/figure-11.png)

图 11｜Skill Workshop 为每项 Skill 提供一个页面和三组工作流。`plugin:skill` 页面汇总生产环境的遥测数据：近 90 天的运行次数、用户数，回访用户，延迟（中位数和第 90 百分位数），上下文新增的 token 数，以及百分制质量分。第一组是发现：从真实请求中提取测试用例，找出没有 Skill 能处理的提示词，排查重复和功能重叠的 Skill。第二组是评审：检查结构、准备情况和触发条件，按 42 项检查的通过或失败情况打分，给 Skill 自带的脚本做单元测试，在作者自己的智能体里做本地评估，再模拟工具、选定模型和运行框架做隔离评估。第三组是改进：从执行记录中归纳失败原因，把固定逻辑移入脚本，在模型卡中列出测过的模型和运行框架。新用例和修改都送回评审，评审后通过市场发布。生产环境的执行记录和小问题报告再交给改进组处理。

把 Skill 的常见毛病写成静态检查规则

我们汇总了优秀 Skill 的做法、失败原因、研究论文和模型提示指南，写成一套静态检查规则。每一项都能判定通过或失败。下面几条特别有用：

- 步骤要编号，每步只有一个目标，并且至少有某种软验证方式。

- 每步给出具体命令，并在进入下一步之前检查结果。

- Skill 要有错误恢复部分：一张失败与修复对照表。「再试一次」不算。

评估（Evals）

我们得走出只靠用户主动反馈来判断 Skill 质量的阶段。我们为多种智能体平台建立了几套评估系统，还准备了人工标注的提示词和测试用的运行环境。评估套件的建议配比大约是：5% 用标准用例，固定输入和预期输出，模拟工具响应；80% 用真实提示词，按执行轨迹打分；15% 由作者评判。看轨迹，就是检查智能体有没有按正确的顺序使用合适的 Skill 和工具。

![图 12：评估套件里的 prompt，以及我们测试一次 Skill 改动的三种设置。](images/figure-12.png)

图 12｜评估用的提示词和测试环境。黄金用例占 5%，输入和预期输出固定。真实提示词占 80%，按执行轨迹打分。余下 15% 由作者评判。检验一次改动有三种方式：隔离评估可以模拟工具的返回结果、准备上下文、更换模型和运行框架；本地评估在 Claude Code、Codex、OpenCode 等环境里按作者平时的方式运行；单元测试和静态检查用于脚本和确定性改动。图中只有前两种方式和左边的提示词相连。正文另列了运行评估的三个地方：Minion、AES 和 devpods。

我们在三个地方跑评估：Minion（后台 agent 平台）、AES（托管的 agent sandbox），以及 devpods（远程开发机）。隔离环境能抓住对作者笔记本的依赖。就像每个说「在我机器上能跑」的开发者一样，强制远程环境找出了许多问题。有些 Skill 假定了特定文件路径、缓存文档，或特定操作系统工具。

面对非确定性 LLM，评估仍然一半是艺术、一半是科学。按我们的经验，通过率 70%–90% 的评估，往往比 100% 通过的更有用。答案会变，评判也会变。100% 通过率可能意味着评估没抓住答案里有意义的变化。

判断一次评估运行是否通过，等于判断什么才算重要。措辞必须完全一致吗？哪些变化可以发生、同时不改变含义？Agent 自己往往不能稳定做出这些区分。它们可能盯着无关细节，或在答案格式看起来正确时漏掉一次严重幻觉。

LLM-as-judge 最好有一套人工标注集。Skill 作者必须创建它们、从用户那里收集，并反复打分。这就是我们把评估套件分成黄金集、真实 prompt 和作者用例的原因。

轨迹评估看的是 agent 试图做什么、为什么，不看最终结果。它有没有按预期使用 MCP 或流程？有没有查询那张表、读 Google Doc、检查 context graph？有没有去看错误恢复说明？我们用结果分和轨迹分来评估对 Skill 和工作流的改动。

有时更少更好：消融（Ablation）

做消融测试时，我们在隔离环境下用同一组提示词，试着删掉一些字句，甚至整个 Skill。要衡量整项 Skill 的作用，我们会回放真实提示词，一次用它，一次不用，再让评判者在不知道分组的情况下选出更好的答案。对于常用的 Skill，我们还测了只保留一部分的效果。模型越强，给它更多文字反而可能拖累表现，所以我们也试着精简指令。

在大多数情况下，用上 Skill 能提高会话的成功率，也能降低成本。对智能体自己很难找到或看懂的东西，Skill 帮助最大，比如怎样访问内部文档、怎样查询数据仓库。

## Skill 效率

有了 Skill，我们就能衡量一项任务的成本，所以我们让更多会话用上 Skill。不用 Skill 时，智能体可能试了很多路，还是找错表、得出错误答案，甚至用错工具。用上 Skill，答对的机会更大，也更有效率。我们拿一个查询数据仓库的 Skill 做了消融测试。和使用它的会话相比，不使用它的会话调用工具的次数多了 13%，工具出错次数是前者的 6 倍，耗时长了 31%。带 Skill 的答案在 87% 的比较中胜出。

改进答案的 Skill 也有成本。它的指令、工具调用和结果会进入 agent 的上下文，会话里之后的每一轮都要再为这段上下文付一次钱。我们测量每条 Skill 的成本，并用下面几种办法降低成本。

我们如何测量一条 Skill 的成本

Agent 会累计当前会话到目前为止花了多少，我们的遥测会在周期性快照里上报这个总数。当 agent 调用一条 Skill 时，我们取调用前最后一次上报的总数，和调用后第一次上报的总数，两者相减。差值就是这次调用的成本。我们按天把每条 Skill 的调用加总，再除以调用次数，得到每次调用成本。

这个数字包括模型阅读 Skill、随后的轮次，以及该窗口内的其他工具调用。我们用它看成本花在哪里，并比较一条 Skill 改动前后的差异。

我们怎样降低 Skill 的使用成本

一个中央团队会盯最常用 Skill 的效率，平台负责人对待 Skill 所有权的方式，就像对待 UI 或软件所有权。他们为质量和效率设立 KPI。

- 能用代码就不用 LLM。从不变化的步骤跑在脚本里，这样模型就不必读每个工具定义和每份结果。这就是下面说的 Code Mode。

- 把 Skill 放到更便宜模型的 worker 里跑。Skill 派发一个子 agent，调用方选择它的模型：查找用小模型，关联结果用最强模型。大段工具结果留在 worker 的上下文里，只返回有界摘要，后面的轮次就不用再为它付钱。前后对比中，一条 tracing Skill 的每次调用成本下降 46%。一条部署 Skill 第一周没有下降，所以我们会在改动后逐条测量。

- 在 Skill 加载时跑脚本。当结果很小而且总是需要时，Skill 在加载时运行脚本，把输出放进 prompt，从而少一轮模型调用。一条搜索 Skill 从四轮变成三轮，平均成本下降 32%。

- 把轮询移出主会话。在花费最高的 20 个会话里，通知轮次大约占花费的三分之一。9 月，我们把 pull request 监控 Skill 的轮询挪到更便宜模型上的后台 agent。

Code Mode：能用代码就别用 LLM

对确定性工作，代码更便宜、更好测，结果也更好。我们看到大量 token 花在同一类工具调用上：跑查询并读响应、读和发 Slack® 消息、搜索远程代码、读和发邮件。Agent 其实只要结果，却必须把整件事加载并经过 LLM 和它的上下文窗口，又慢又贵。

LLM 客户端里默认的 MCP 安装让这件事更糟，因为它会把每个工具的完整描述加载进每一次调用。工具超过 100 个时，这些定义在用户还没打字之前就要占 5 万到 7 万 token。

受 Cloudflare Code Mode 启发，我们把这些流程搬进通过网关调用工具的工具脚本。在我们的配置里，这避免了预加载那些工具定义，agent 只读它需要的那部分结果。这些脚本提高了最常用流程的成功率，也改善了延迟和成本。

Code Mode Skill 变成了公司其余 Skill 按名字引用的包，让它们可以依赖这些流程的高质量实现。我们也禁止在 Skill 和 plugin 里放会安装工具服务器的 `.mcp.json` 文件。

![图 14：装好的工具服务器把每个工具定义和每份结果都放进上下文窗口。Code Mode 里，Skill 通过 aifx 和工具网关调用工具，结果写到文件。token 数是我们的估计。](images/figure-14.png)

图 14｜常规工具调用与代码模式的对比。左侧安装了工具服务器：每个工具定义在启动时加载。上下文窗口里有指令、工具定义、对话，以及内联的查询结果。100 多个工具的定义在第一条 prompt 之前就要占 5 万到 7 万 token。工具服务器装在 agent 里，内部工具包括 搜索（search）、数据仓库（warehouse）和开关（flags）。一张宽表上的 50 行查询，大约 140 万 token。右侧 Code Mode：Skill 从命令行调用工具。上下文窗口里是指令、Skill 描述、对话，以及命令和它读过的行，其余留给任务。调用是 `aifx mcp call`，参数是 server、tool、JSON args，经工具网关到内部工具和结果文件；agent 只读它需要的部分。同一查询大约 900 token。图注写明这些 token 数是估计。

## 持续改进，以及 Agent 给自己报 bug

Skill 可能因为一千种原因停止工作。模型升级改变了 agent 读指令的方式，工具改了 flag，或 agent harness 改了运行 Skill 的方式。

Agent 知道一条 Skill、一个工具或一条流程什么时候不工作。当它被要求做某件事、却花了 100 轮在和一个奇怪错误搏斗时，它是有感觉的。它能看见帮助文本列出、工具却拒绝的 flag，退出码为 0 的错误，或本该命中却返回空的查询。

智能体有时能找到变通办法，代价是浪费大量 token，占用宝贵的上下文。我们发现，给智能体配一个始终可用的 Skill，让它随手记下遇到的麻烦或错误，这些记录就能帮我们不断改进。

问题发现

我们把每份小问题报告叫作 papercut。提交报告用的 `log-papercut` 默认开启，每个智能体都能看到，不必等人提醒就可以提交。将来的会话会因此受益，当下出错的会话也能受益：智能体知道工具有时确实会坏，反复碰壁就该留意。它甚至可以去查别人怎样绕过这个问题。

报告会写明 agent 试了什么、期望什么、实际发生了什么，以及怎样能修好。所有报告进同一个仪表盘，按 Skill 分组。

![图 15：agent 在 10 月提交的一份 papercut，已缩短。这些字段用来把相同报告分组，报告本身告诉负责人该修什么。](images/figure-15.png)

图 15｜小问题报告的组成。字段记录卡在哪里，并逐字记下失败。text：search.py 无法列出已落地的改动，`--lifecycle merged` 被静默忽略，返回了 open、draft 和 closed 条目。kind：input。ref：code-review-inbox。signature：返回行里仍标着 OPEN，尽管请求的是 lifecycle=merged。blocked：false。agent：claude-code。报告告诉负责人该修什么。想做的事：列出用户过去 3 天落地的改动。运行的命令：`search.py --author <user> --lifecycle merged --since 3d --limit 50`。期望：Skill 文档把 `--lifecycle` 写成过滤器，却没有列出合法值，所以 merged 看起来像对的。实际：merged 被静默忽略，结果把 open、draft、closed 和 merged 混在一起，并正好停在 50 行，没有提示还有更多。绕法：改用 `--lifecycle done --limit 100`，再从保存的输出里筛 merged。修复建议：加 `--landed`，拒绝未知的 `--lifecycle` 值，并在行数等于 `--limit` 时打印提示。

问题解决

一条 papercut 会被分组、分诊、做根因分析、修复、评估和批准。修复上线后，会测量并检查回归，然后才关单。

三个月里 agent 提交了数千条 papercut。已修复数百条，这些修复改进了工作流，也让它们更省 token。下面是一些有意思的修复：

- Pull request Skill 把 commit message 写到共享临时文件，于是两个并发会话互相改了对方的 pull request。

- 部署 Skill 让 agent 传 epoch 秒，而 API 要的是毫秒。

- 配置查找 Skill 在请求的 key 不存在时，不报错，返回了另一个属性。

- Pull request Skill 在一个没有 CI 的仓库上等待检查，并反复打出同样的 404，直到超时。

人的信号

独立于 agent 自己怎么想，我们对 agent 会话有人工评分。在 Fawkes（Uber 的自动软件维护工厂）里，有代码维护 Skill 会开 pull request。如果一个 pull request 收到评论和多轮修改，或没有被接受，我们就用这些信号改进写出它的 Skill。被卡住的 pull request 会进入评估集。我们在许多领域和 agent 平台上使用同一模式。

# 结论

Skill 把文字变成了动作和结果。随着用量增长、模型变强，我们的重点从写 Skill 转向 Skill 质量和评估。尚未解决的问题是：如何评估那些很少运行、却很重要、又很难评判的工作流。在持续投入的同时，我们正在试验轨迹和 trace 分析、结构化人工标注，以及 Skill 路由。

# TL;DR

- 每种 agent 同一格式、同一个仓库。同一条 Skill 能在笔记本上的 Claude Code™、OpenAI Codex™、OpenCode™ 和 SpaceXSI Cursor® 上跑，也能在我们所有托管 agent 里跑。命令行工具 aifx 为所有智能体平台提供身份、Skill 分发和 MCP 连接。

- Skill 给所有人用，不只给工程师。工程师用它们做根因分析、实验读数等所有事情。其他团队用它们取指标、准备供评审的文档草稿，并帮助客户经理回答商户支持问题。

- 先写 spec。spec.md 记录 Skill 必须产出什么，以及支持哪些 agent 和模型。编写工具 Skill Workshop 从它编译出 SKILL.md 和测试 prompt，这样模型和 agent 变化时 Skill 仍能继续工作。

- 有时更少更好。我们回放真实 prompt，对比有无 Skill，由盲评选出更好答案。模型变强后，有些 Skill 需要改，或退役。

- 根据执行记录改进 Skill。作者在自己的会话里查看真实运行时哪里出了错，把每次失败变成测试用例。

- Agent 给自己报 bug。碰到坏掉的 flag、错误文档或静默错误时，agent 提交一份叫 papercut 的结构化报告，负责人会收到。

## 接下来做什么？

我们接下来在做这些事：

- 对 Skill 做 A/B 测试。我们想大规模 A/B 测试 Skill 里的内容，并对重要 Skill 的改动做 canary。

- 按模型编译 Skill。各个模型的提示指南和建议不断变化，我们发现不同模型家族更适合不同的措辞和 SKILL.md 长度。

- 收集并处理 Skill 运行的 trace。我们将按评估索引会话，记录用户想做什么、发生了什么、有没有碰到麻烦、是否成功。我们会问还能改进什么，以及哪些做得很好、应该分享给更多会话。

- Skill 推荐。我们会告诉用户他们应该使用哪些 Skill。

- 任务路由器。用户想做的任何事都可以问一个入口，由它路由到正确的 agent、Skill 和上下文。

## 致谢

这项工作覆盖 AIFX、Developer Platform、Michelangelo、uReview、Fawkes、Minion、Cortana、Agentic XP 和 Conan AI 团队，以及 Uber 上下数百名在市场中编写并维护 Skill 的工程师。

封面图说明：图片由 ChatGPT 生成。

Anthropic® 是 Anthropic PBC 的注册商标。Claude Code™ 和 Claude® 是 Anthropic, PBC 的商标。

Cloudflare® 是 Cloudflare, Inc. 的注册商标。

Cursor® 是 Anysphere, Inc. 的注册商标。

Git 及 Git 标志是 Software Freedom Conservancy, Inc.（Git 项目的企业托管方）在美国和/或其他国家的注册商标或商标。

Linear 是 Linear Orbit, Inc. 的注册商标。

OpenCode™ 是 Anomaly Innovations, Inc. 的商标。

OpenAI®、OpenAI Codex™ 及其标志是 OpenAI® 的注册商标。

Slack® 是 Slack Technologies, Inc. 的注册商标和服务标志。

所有其他产品名称、标志和品牌归其各自所有者所有。

## 参考文献

1. Shyam Sankar，接受 Ben Thompson 采访，Stratechery，2026 年 10 月 29 日。

## 作者

- Andrew Mager：Mager 是 Uber Frontier Tech Labs 的 Staff Engineer。他做 Software Factory Playbook 和 Uber 的 Skill 平台，帮助产品团队用规格驱动、由 agent 执行的开发更快交付。

- Jason Varbedian：Jason Varbedian 是 Uber Mobility Applied AI 的工程师，做 agent 工作流、评估，以及用 agent 交付产品。

- Uday Kiran Medisetty：Uday Kiran Medisetty 是 Uber 的 VP、Distinguished Engineer，负责工程生产力（agent 编码、AI 调试、代码评审和大规模重构）。他也共同带领全公司的工程社区，塑造 Uber 的架构、文化和标准。

https://www.uber.com/us/en/blog/optimizing-ubers-agent-skills/

## 编注：博客同版多出的图

下面的封面和四张动图来自优步工程博客的同版文章，X 文章正文里没有这五张图。图说由本书编者借助 AI 据动画画面整理。

![博客封面：agent skill 的地图。5K+ agent skills，1M executions / month。](images/cover.png)

封面｜智能体 Skill 全图。一次编写，大规模运行，每轮反馈都用来改进。5,000 多个 Skill，每月执行 100 万次。Skill Workshop 分五步：① 开发：编写 `SKILL.md`，指定负责人，管理版本，放进市场。② 运行：工程师的智能体、托管的智能体，Minion 和 Cortana。③ 测量：用量与留存、成本与延迟、错误与执行记录。④ 评估：结构和行为、有无 Skill 的对照、回归测试。⑤ 改进：小问题报告、根据执行记录修订、由负责人审查修复。实际使用中的反馈就这样变成经过评审的修复。封面统计执行次数，图 3 统计记录到的调用次数，两者都没有给出评估次数。

![博客图 2：agent 市场上的 Skill 数量。](images/blog-figure-02.gif)

博客图 2｜智能体市场里的 Skill 数量。按仓库的 Git 历史在每周末计数。横轴从 11 月到次年 11 月，跨过 2026 年 1 月；纵轴从 0 到 6,000。图上只标了两个点的数值：3 月 22 日为 200+，11 月 1 日为 5,300+。正文说的是从 2025 年 10 月的 1 个增加到一年后的 5,000 多个。

![博客图 3：每月记录到的 Skill 调用量。](images/blog-figure-03.gif)

博客图 3｜所有智能体每月记录到的 Skill 调用次数。图注列出 Claude Code™、OpenCode™、Codex™ 和 Uber 内部智能体，时间为 2026 年 3 月至 10 月。纵轴从 0 到 120 万，每格 20 万。柱上没有标明各月的精确值。

![博客图 13：盲评里带 Skill 的答案赢下的比例，附 95% 区间。](images/blog-figure-13.gif)

博客图 13｜用上 Skill，答案会更好吗？图中给出的是使用 Skill 的答案在盲评中胜出的比例。阴影带表示两次相同运行之间的波动。蓝点表示有帮助：文档下载 91%、内部网站阅读 89%、上下文图查询 87%、数仓查询 87%、聊天搜索 72%、数据分析 67%（临界值，判断取决于噪声带的算法）、知识搜索 64%。灰点表示模型已经吸收了相应能力：聊天阅读 60%、数据集元数据查询 52%、代码搜索 49%、工具发现 48%。横线表示区间，图上未标端点数值。这里取动画完成时的数值。数仓查询与正文都写了 87%，作者没有说明是否来自同一次测量。

![博客图 16：papercut 闭环。两处标了人来做的步骤。](images/blog-figure-16.gif)

博客图 16｜从小麻烦到修复上线。① 智能体在会话中提交问题。② 人工合并同类报告，点击一次将问题升为用例。③ 智能体编写用例，分别在有、无 Skill 时运行，取得基线。④ 智能体起草合并请求，负责人审查并合并。⑤ 测试框架在合并后的版本上重跑用例。⑥ 通过就关单，以后再遇到匹配的问题就重开。虚线从第六步指回第一步，表示问题复发。
