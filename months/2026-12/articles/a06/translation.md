# 运行环境、循环与流程图：怎样让 AI 智能体把活儿干完

![cover](images/cover.jpg)

> 封面文字：运行环境、循环、流程图。/agents-that-finish（能把活儿干完的智能体）。三层结构 · 完整课程。

同一个模型，同一段提示词，跑出来的智能体却完全不同。一个把活儿干完了，另一个嘴上说「搞定了」，活儿还没干完。差在哪儿？

你的智能体写道：「修好了！测试全过了。」

测试确实全绿了。

一小时后，用户回信说：还是坏的。

你翻开这次运行记录，挑不出毛病。你给它哪个代码库、哪些测试、什么完成标准，它就在哪个库里跑那些测试，按你的标准收工。

于是你重写提示词。又失败了，你换了个模型。同样的错，这回犯得更快。你再加个全大写的「IMPORTANT」，指望这回能行。

2026 年，多数人就是这么调试智能体的，几乎从来不管用。因为出错的地方在模型周围，模型本身没出错。

去年底，Karpathy 把「周围的这一切」说得再清楚不过了：

https://x.com/i/status/2004607146781278521

> 嵌帖中译 · [@karpathy](https://x.com/karpathy/status/2004607146781278521)
>
> 当程序员这么久，我从没觉得自己落后了这么多。程序员亲手贡献的那部分正变得越来越少，也越来越零散，整个职业都在经历一场大重构。我有种感觉，只要能把过去大约一年里冒出来的东西好好串起来，我就能强上 10 倍。没能吃到这份红利，怎么看都是自己本事不够。
>
> 除了下面那些熟悉的层次，还得掌握一层新的可编程抽象。这里有智能体、子智能体，以及它们的提示词、上下文、记忆、模式、权限、工具、插件、技能、钩子、MCP、LSP、斜杠命令、工作流、IDE 集成。那些本质上带有随机性、会犯错、让人摸不透、还在不断变化的家伙，突然混进了过去那套老老实实的工程实践。你得在脑子里把它们的长处和坑都想明白。
>
> 显然，有人给大伙儿发了件厉害的外星工具，却没附说明书。它引发的 9 级地震正撼动整个行业，大家还得自己摸索该怎么拿、怎么用。撸起袖子干吧，别掉队。

再看一遍他的清单：智能体、子智能体、提示词、上下文、记忆、模式、权限、工具、插件、技能、钩子、MCP。

这一句话把三层东西揉到了一起。今年，三层各有了名字：

- Harness（运行环境）是智能体干活的空间。
- Loop（循环）决定它会持续尝试多久。
- Graph（流程图）决定工作沿哪条路走。

大家常把这三个词混着用。可它们解决的故障各不相同。修错了地方，就得在原本好好的一层上白费一周。

下面我会把每层是什么、怎么搭、怎么嵌套、怎样看出你的智能体缺哪一层都讲清楚。先收藏起来。你以后会回来翻文末那张检查表。

---

### 目录

```
1   The 30-second version
2   Harness: the space
3   Loop: the time
4   Graph: the route
5   Which layer is broken
6   Build it in 4 steps
7   5 mistakes that kill agent systems
8   The checklist
```

1. 30 秒看懂三层
2. 运行环境：空间
3. 循环：时间
4. 流程图：路线
5. 哪一层坏了
6. 四步搭起来
7. 拖垮智能体系统的五个错误
8. 检查表

---

## 1. 30 秒看懂三层

![body](images/01.jpg)

> 原图转写（中译）：三层逐层嵌套。模型在循环里运行，循环是图上的一个节点，图在运行环境里执行。
> 01 运行环境 · 空间：它能干这活儿吗？工具、权限、地图、文件里的记忆、执行记录。失败示例：「看不到日志。」
> 02 循环 · 时间：它验证过结果吗？行动、检查、修正，反复做，直到全绿、达到预算上限或陷入停滞。失败示例：「修好了！现在应该能过了。」
> 03 流程图 · 路线：接下来做什么？节点、边、状态、路由和关卡。失败示例：「每步都没问题，整件事却乱成一团。」

```
HARNESS   the space    what the agent can see, touch and remember
LOOP      the time     how it keeps trying until it has proof
GRAPH     the route    which step runs next, and who runs it
```

运行环境管空间：智能体能看到、碰到、记住什么。循环管时间：怎样持续尝试，直到拿到证据。流程图管路线：下一步执行什么，由谁执行。

它们一层套一层。模型在循环里跑，循环是流程图中的一个节点，整张图在运行环境里执行。

每层都回答一个问题：

```
CAN IT DO THE WORK?       harness
DID IT PROVE THE WORK?    loop
WHAT HAPPENS NEXT?        graph
```

- 它有条件做这件事吗？看运行环境。
- 它拿出证据证明做成了吗？看循环。
- 接下来会发生什么？看流程图。

智能体出错时，按这个顺序问。第一个答「不」的地方，就是你接下来该修的地方。

### 贯穿全文的例子

我们用同一个任务把这些想法落到实处：

```
ISSUE #3107
"Password reset email never arrives for users who signed up with Google"
```

> 工单 #3107：「用 Google 注册的用户一直收不到重置密码的邮件。」

一支小团队，一个代码库，一个智能体。看看它在每一层怎么出错，再看该在哪一层修。

---

## 2. Harness：智能体干活的空间

围绕模型、让它能干实事的所有东西，合起来就是运行环境。我知道一个最简单的判断办法：把模型从架构图里擦掉，纸上剩下的就是运行环境。

提示词、工具、文件、记忆、权限、沙箱、日志。

把同一个模型放进聊天框，它给你写建议。把它放进代码库，给它终端、测试、项目记忆和权限，它就能交付修复。权重没变，变的是运行环境。

做出 Terraform 和 Ghostty 的 Mitchell Hashimoto 从用户角度也说了同样的事：

https://x.com/i/status/2077788454860316915

> 嵌帖中译 · [@mitchellh](https://x.com/mitchellh/status/2077788454860316915)
>
> 我试过的每款产品，用通用的智能体运行环境（比如 Codex、Claude、OpenCode）加 CLI 或 MCP，体验都比内置的「随便问我」聊天框好。一大原因是我能用最新的前沿模型，另一个原因是我能把更多上下文放到一起。放着自己的聊天框不用，我为什么要用你的？

### 运行环境的六项职责

![body](images/02.jpg)

> 原图转写（中译）：运行环境 · 围绕一个模型的六项工作。你的请求（工单 #3107）交给模型（只负责推理）。以下六项工作共同指向「有证据证明已完成」。
> 01 约定：用 done_when 定义终点。02 地图：一个简短的根目录文件。03 工具：少而专，有明确的失败状态。04 记忆：把决定写进文件，别只留在聊天里。05 围墙：在模型外控制权限。06 轨迹：每次运行的记录都能在 5 分钟内读懂。
> 请求与模型之间有虚线，六项职责各有虚线箭头指向模型，另有六条实线曲线连到完成节点。

1. 约定。智能体动手之前，把需求改写成有明确终点的任务。

```
goal:        reset email reaches Google sign-up users (#3107)
inputs:      issue, repo, mail logs
output:      reviewable pull request
constraints: no schema changes, touch only auth/ and mail/
done_when:   a new test reproduces the bug on current code
             the same test passes after the fix
             the full suite is green
```

目标是让用 Google 注册的用户收到重置邮件（#3107）。输入是工单、代码库和邮件日志，交付一个可供评审的拉取请求。不能改数据库结构，只能动 auth/ 和 mail/。新测试得在现有代码上复现问题，修完后同一个测试要通过，全套测试也要通过。

`done_when` 是关键。少了它，智能体会悄悄把任务换成简单一点的版本，做完告诉你收工了。

2. 给地图，别塞手册。不要把所有文档灌进上下文窗口。在根目录放一份短文件，告诉它东西在哪儿。其他文件等任务用到时再打开。

```
AGENTS.md
-> architecture   docs/architecture.md
-> auth flow      docs/auth.md
-> tests          docs/testing.md
-> commands       docs/commands.md
```

这张地图分别指向架构、认证流程、测试和命令的文档。把上下文当成有限的注意力来用，别拿它当仓库。地图省下这份注意力，一本 40 页的手册能在智能体写第一行代码之前把它耗光。一屏放不下，就称不上地图了。

3. 缩小工具的职责范围。每多一个工具，模型就多一种犯错的方式。10 个分工明确的工具胜过 40 个功能重叠的工具。每个工具都要有明确的输入、简短可预期的输出、明确的失败状态和权限级别。

```
READ FILES      allowed
RUN TESTS       allowed in sandbox
WRITE FILES     allowed in workspace
NETWORK         scoped to the task
DEPLOY          needs approval
DELETE DATA     needs approval
```

允许读文件，在沙箱里跑测试，在工作区写文件；联网范围限于当前任务，部署和删除数据都得审批。

4. 把记忆放到对话外面。上下文窗口相当于内存，文件相当于硬盘。做过的决定、走过的死胡同、尚未排除的风险，都写进文件和提交记录里，别只留在对话中。

```
PROGRESS.md
goal     #3107 reset email for Google sign-ups
tried    resend via queue -> same result
known    Google users have no password_hash row
next     check auth/reset.py:44, the early return
never    touch migrations/
```

进度文件里写的是：目标是解决 #3107，让用 Google 注册的用户收到重置邮件。试过通过队列重发，结果一样。已知这类用户没有 `password_hash` 记录。接下来查 `auth/reset.py:44` 的提前返回。绝不动 `migrations/`。

这样，即使崩溃、上下文重置或换人接手，智能体也能继续。下一次会话拿到的是工作的实际进度，免得靠一份含糊的聊天摘要猜。

5. 砌墙，别许愿。「请别动 migrations」是愿望。不给智能体这项权限，才算砌了一堵墙。模型可以提议做某件事，由模型以外的机制决定是否执行。别让同一个系统既制订计划，又批准冒险，再亲自执行会带来实际影响的操作。

6. 留下执行轨迹。每次运行的记录都要让人能在 5 分钟内读懂：加载了哪些上下文、调用了哪些工具、改了什么、跑过哪些测试、重试多少次、花了多少钱。没记录，失败就成了谜。有了记录，下次修复就有了依据。

### 每条规则写两遍

大多数团队把重要规则写成文字。智能体读了，遵守了一阵子，某天漏掉了一条。

所以重要规则都写两遍：一遍写成给智能体看的指南，一遍做成它绕不过去的检查。

```
GUIDE   (AGENTS.md, the agent reads it)
UI code never queries the database directly

CHECK   (CI, the agent can't argue with it)
lint fails if src/ui/** imports src/db/**
```

指南在 AGENTS.md 里写明 UI 代码绝不能直接查询数据库。持续集成里的检查则规定，只要 `src/ui/**` 导入 `src/db/**`，lint 就报错。

指南解释缘由。哪天模型草草翻过指南，检查还能守住这条规则。时间一长，过去的错误就变成了基础设施。下一个智能体不用记得那次事故，运行环境替它记住了。

OpenAI 自己的团队就这样交付了一整个产品：合并了 1,500 个拉取请求，手写代码为零。他们把这套做法写成文章，称为 harness engineering（运行环境工程）：

https://x.com/i/status/2021637918847381656

> 嵌帖中译 · [@OpenAIDevs](https://x.com/OpenAIDevs/status/2021637918847381656)
>
> 📣 用 Codex 交付软件，一行代码都不用自己动手写。
>
> 一个小团队指挥 Codex，创建并合并了 1,500 个拉取请求，交付的产品有数百名内部用户。全程没人手写代码。他们是这么做的：
>
> https://t.co/2GaeX7We2n
>
> [运行环境工程：在智能体优先的世界里用好 Codex](https://openai.com/index/harness-engineering/) · 技术团队成员 Ryan Lopopolo 撰写
>
> ![card](images/embed-96.jpg)
>
> 原图转写（中译）：运行环境工程：在智能体优先的世界里用好 Codex

### 运行环境也会过时

当初加进来的每条规则，都针对某个模型做不到的事。模型变了，原先的假设不会自己更新。救过旧模型的规则，可能反过来拖慢新模型。

所以每次升级模型，都做一次检查：

```
DECAY CHECK
for each rule, hook, skill and check:
  what weakness was this added for?
  remove it on a branch, rerun your test tasks
  same or better  -> delete it
  worse           -> keep it, write down why
```

逐一看每条规则、每个钩子、每项技能和每个检查：当初是为了弥补什么弱点？在分支上拿掉它，重跑测试任务。表现持平或更好就删掉，变差就留下，写清理由。

搭运行环境，好比针对模型下了一串赌注。模型变了，就重新核对一遍。

Anthropic 的 Alex Albert 每碰到一个新模型，也会做一套类似的检查：

https://x.com/i/status/2119884951550386671

> 嵌帖中译 · [@alexalbert__](https://x.com/alexalbert__/status/2119884951550386671)
>
> 每次有了新模型，我都会在所有项目上跑同一段简单的提示词：
>
> 「通读整个项目，把所有坏掉的、前后不一致的、效率低下的或已经用不上的东西都找出来。有把握的直接修，剩下的列给我审查。」
>
> 强烈推荐试一试。

### 接下来哪里会出问题

运行环境像样了，智能体独自为 #3107 忙了一小时。它收工时说：「修好了！现在所有测试应该都能过了。」

留意「应该」这两个字。

运行环境让智能体有能力干活。可系统里还没有什么能确保它做对。

这就轮到循环了。

---

## 3. 循环：智能体要持续尝试多久

每个智能体内部都有一个小循环：调用模型，运行工具，把结果交还给模型，再来一遍。

当你开始有意识地设计这个过程，就进入了循环工程的范畴。

光让它「再问一次」「重试一下」还不够。干活、拿反馈，得有目标、有证据，还得知道怎么停下来。

这套做法很快就普及了。Claude Code 直接把它做成了一条命令：

https://x.com/i/status/2030193932404150413

> 嵌帖中译 · [@bcherny](https://x.com/bcherny/status/2030193932404150413)
>
> 今天发布了 /loop。
>
> 用 /loop 可以安排周期性任务，一次最长能排 3 天，功能很强大。
>
> 比如：「/loop 帮我盯着所有 PR。自动修复构建问题，有人留言就派一个在独立工作树里干活的智能体去处理。」
>
> 再比如：「/loop 每天早上用 Slack MCP 给我汇总一下提到我的热门帖子。」
>
> 用完告诉我们感觉怎么样！

### 拆开一个循环看看

![body](images/03.png)

> 原图转写（中译）：每一轮都要看证据，千万别看模型有多自信。触发（新问题、测试报错）— 行动（编辑、运行、读取）— 检查（跑测试，别凭感觉）— 反馈（预期与实测）。从反馈回到行动，重复到触发退出条件为止。检查上方连着「退出」（测试通过、预算用完、进展停滞），再指向「交付」。状态：尝试次数、走不通的路。上限：3 次、1 美元。范围：仅 `auth/` 和 `mail/`。目标：写准 `done_when`。
> 检查框右上角缺少循环箭头图标。

```
TRIGGER    what starts a cycle      failed test, new issue, schedule
GOAL       the exact condition      not "keep improving"
STATE      what the next try needs  attempts, dead ends, the contract
ACTION     what it may do           edit, run, read
EVIDENCE   how we know it worked    the check, not the model
FEEDBACK   what exactly failed      expected vs saw
EXIT       when it stops            no matter what
```

触发条件决定何时开始一轮：测试失败、来了新工单，或到了预定时间。目标要写成精确的条件，不能只说「持续改进」。状态里留着下一次尝试要用的记录，包括试过几次、哪些路走不通、任务契约是什么。动作限定它能做的事，比如编辑、运行、读取。有没有做成，要看检查结果，不能听模型自己说。反馈要具体到预期和实际结果差在哪儿。退出条件则规定了无论如何都得停下来的时机。

循环工程的规则一句话就够：

看证据决定要不要再跑一轮，别看模型有多自信。

「智能体说干完了」不能作为停止条件。

测试通过才行。

### 证据也有强弱之分

![body](images/04.png)

> 原图转写（中译）：从左往右证据越来越强。循环有多可靠，取决于它接受的最弱证据。L1 自述：模型自己说「看起来不错」「应该能过」。L2 独立审查：审查者用全新的上下文，只回答一个具体问题。L3 实际观测：运行记录能证明测试确实跑了，光说「我跑过了」不算。L4 确定性验证：测试退出码为 0、编译通过、数据符合规定的结构，无须主观判断。图中把这一档列为唯一足以让循环停下来的证明。

```
STRONGEST   deterministic   tests exit 0, build compiles, schema validates
            observed        the trace shows the test actually ran
            independent     a reviewer in a separate context
WEAKEST     self-report     "looks good", "I'm confident", "should pass"
```

从强到弱：确定性检查（测试退出码为 0、构建能编译通过、数据符合约定的结构）；实际观测（执行轨迹显示测试确实跑过）；独立审查（审查者用另一份上下文）；自述（「看起来不错」「我很有把握」「应该能过」）。

循环肯接受的最弱证据，决定了这个循环有多可靠。

只要它肯信模型的一面之词，步骤再多，也还是个靠自我汇报的循环。

### 循环的六个层级

循环分层，每一层都包着下一层。

```
L0  AGENT LOOP        model -> tool -> result -> model        seconds
L1  VERIFY LOOP       act -> check -> fix                     minutes
L2  REVIEW LOOP       builder -> separate judge -> fix         minutes to hours
L3  SESSION LOOP      fresh session, same goal, files carry   hours to days
L4  TRIGGERED LOOP    an event or a clock starts the run       days to weeks
L5  IMPROVEMENT LOOP  traces -> change the harness             weeks to months
```

从里往外看：L0 智能体循环，模型调用工具、拿到结果再交给模型，耗时几秒。L1 验证循环，动手、检查、修正，耗时几分钟。L2 审查循环，执行者交给独立评审，再修正，几分钟到几小时。L3 会话循环，目标不变，开新会话，靠文件延续进度，几小时到几天。L4 触发式循环，由事件或时钟启动，几天到几周。L5 改进循环，依据执行轨迹调整运行环境，几周到几个月。

先把下面一层做扎实，再往上走。

L0 是每个智能体自带的。模型不再调用工具，循环就停了。停不停由模型决定，没人检查工作做到哪儿了。它过早宣称「修好了」，原因就在这儿。

L1 加了一道模型控制不了的检查，比如测试、构建、类型检查。检查做得怎么样，L1 就怎么样。测试要求低，循环最后交出来的代码也只能达到这个低标准。

L2 给脚本检查不了的部分加了第二个评判者。自己给自己打分，做事时没看到的问题，打分时也一样看不到。所以要给审查者独立的上下文，只问一个具体问题：「这份改动满足 `done_when` 里的每一条要求吗？哪一条没有对应的测试？」

有些人整天都在跑智能体，现在干脆跳过开放式审查，把省下来的 token 用在检查上：

https://x.com/i/status/2117437607940681849

> 嵌帖中译 · [@poteto](https://x.com/poteto/status/2117437607940681849)
>
> 这话可能有人不爱听，但我现在觉得对抗式审查大多浪费 token。把这些 token 花在实证验证和形式化验证上，效果要好得多。我已经更新了 pstack，让它少用 interrogate 这项技能。到最后，也许会干脆删掉它。
>
> 光是泛泛地审代码，我没看到多少价值。智能体很容易一头扎进细枝末节里，没完没了地挑刺，纠结哪些功能现在还用不着。

L3 能跨过上下文窗口的限制。重新开个会话，目标照旧，读 `PROGRESS.md` 接着干，不再翻旧聊天记录。

L4 不用你来启动。新问题、部署失败、每天早上的定时任务都能触发。有事才唤醒，总比每隔五分钟醒来一次、发现什么都没发生要好。

L5 改的是系统本身。运行记录里反复出现的错误，可以变成一条静态检查规则、一次工具修复，或一项新检查。下一次运行就有了更好的工作环境。

### 先写检查，再写代码

在智能体碰任何文件之前，先写清楚什么叫通过。

还要有一条用现有代码跑一定会失败的测试。

修之前就能通过的测试，证明不了这次修复有效。

顺带一提：如果你写不出检查条件，说明你还没弄懂任务。

写检查条件就是写规格说明。

Claude Code 的开发者 Boris Cherny 列过一份让智能体连续跑几个小时的技巧清单，最后一条讲的也是这个意思。看第 5 条：

https://x.com/i/status/2063792263067754658

> 嵌帖中译 · [@bcherny](https://x.com/bcherny/status/2063792263067754658)
>
> 我看到好几项基准测试都显示，在长时间运行的任务上，Opus 是表现最好的模型。
>
> 让 Opus 自主跑几个小时乃至几天，我有 5 条建议：
>
> 1. 权限用自动模式，这样 Claude 就不会来问你要批准。
> 2. 用动态工作流，让 Claude 协调几百甚至几千个智能体来完成任务。
> 3. 用 /goal 或 /loop 提醒 Claude 继续做，直到做完。
> 4. 在云端用 Claude Code，这样就可以合上笔记本电脑了（用桌面端或手机应用最方便）。
> 5. 确保 Claude 有办法自己从头到尾验证成果。做网页可以用 Claude in Chrome 浏览器扩展；做移动应用可以用 iOS 或 Android 模拟器的 MCP；做后端得能启动完整的网站服务器或服务。
>
> 引用 · [@rishi_desai2](https://x.com/rishi_desai2/status/2062930906818769356)
>
> 编程智能体在 10 亿 token 的预算下还能保持前后一致吗？
>
> 能从头做出 Slack 吗？能把一套 JAX 代码用 PyTorch 重写吗？能用 Rust 做一个 C 编译器吗？
>
> 这就是 SWE-Marathon：一项面向长时间自主软件开发任务的基准测试。https://t.co/K97VHyLvIX
>
> ![bench](images/embed-152.jpg)
>
> 原图转写（中译）：SWE-Marathon：用 20 个贴近实际、各需数小时的软件工程任务挑战前沿编程智能体。横轴从 0 到 100。各行依次为名次、模型与运行工具、得分：
> 1. Claude Opus 4.8 / Claude Code：26%
> 2. Claude Opus 4.7 / Claude Code：16%
> 3. GPT-5.5 / Codex CLI：12%
> 4. Claude Opus 4.7 / Terminus 2：11%
> 5. Gemini 3.5 Flash / Gemini CLI：7%
> 6. GPT-5.5 / Terminus 2：6%
> 7. DeepSeek V4 Pro / Terminus 2：4%
> 网址：swe-marathon.org

### 给反馈，别只给判决

「红了」只是一个判决，智能体从中几乎学不到什么。

有用的反馈要说清楚：预期怎样、实际发生了什么、去哪里查、哪些办法已经试过了。

```
FAILED      test_reset_email_google_user
EXPECTED    1 email queued to user@...
SAW         0 emails, returned early   (auth/reset.py:44)
FENCE       auth/ and mail/ only
DEAD ENDS   resend via queue
```

失败项：`test_reset_email_google_user`。预期：给 `user@...` 的 1 封邮件进入队列。实测：0 封，代码在 `auth/reset.py:44` 提前返回。只允许改 `auth/` 和 `mail/`，已试过通过队列重发，行不通。

把预期和实际结果摆在一起，红灯才指得出方向。

记下哪些路走不通，第三次尝试才不至于悄悄绕回第一次。

### 三种有依据的退出方式

![body](images/05.jpg)

> 原图转写（中译）：同一个 bug，两种循环，一种收敛，一种停滞。每次尝试后还有多少项测试失败？这是示意数据，展示真实运行记录中能看到的走势。横轴为第 1 至 5 次尝试，纵轴为失败测试数，刻度从上到下为 12、9、6、3、0。两条线头三次都是 12、7、4。橙色虚线停在 4 → 4 → 4；蓝色实线第 4 次约为 1（依点位读数），第 5 次归零，成功。三种退出方式：成功，证据表明已完成；达到预算，试了 3 次或花了 1 美元；停滞，两次得到相同结果。人们常忘了在停滞时退出。第 4 轮还一模一样，那就是花钱养着一个 bug。

一个没有出口的循环只会不停地漏钱，谈不上有毅力。

```
SUCCESS   the evidence says done          tests green
BUDGET    you ran out of what you allowed turns, tokens, dollars, time
STALL     more rounds stopped helping     same result twice
```

成功：有完成的证据，比如测试全绿。预算用尽：轮数、token 数、费用或时间到了上限。停滞：再跑也没用，比如两次得到相同的结果。

让模型自己决定活儿干完了，这种退出才是糊弄人。

大多数人都会设成功条件和预算上限。

最容易忘的是停滞时退出，偏偏这一条最省钱。

```
for attempt in range(3):
    result = build(state)
    evidence = verify(result)              # tests, not vibes

    if evidence.passed:
        return result
    if evidence.saw in state.dead_ends:    # same result twice
        break
    state.dead_ends.append(evidence.saw)
    state.repair = evidence.gap

return escalate_to_human(state)
```

这段示例最多尝试 3 次。每次都用测试验证，别凭感觉。通过就返回结果；看到以前出现过的结果就跳出循环。否则记下结果，把差距留给下一轮修正。退出循环后交给人处理。

智能体两次得到同样的结果，说明它已经没从循环里学到新东西了。

也许缺了一条它看不见的信息，也许任务一开始就问错了。

循环能改进手上的活儿，改不了问题本身。

从数字上就能看出来：

```
failing tests     12 -> 7 -> 4 -> 4 -> 4     stalled: stop, change the plan
review comments    9 -> 3 -> 5               diverging: fixes create problems
```

失败测试数从 12 降到 7，再降到 4，接着两次都是 4：停滞了，该停下来换方案。审查意见从 9 条降到 3 条，又升到 5 条：越修问题越多，开始发散了。

如果连跑两轮都没离目标更近，就停下来，改改代码以外的东西。

第 4 轮还一模一样，那不叫坚持，那叫花钱养着一个 bug。

### 循环有哪些毛病

在账单上看出问题之前，你就能在运行记录里看到这些迹象。

```
SPINNING         same action, same error          missing feedback
OSCILLATING      fix A breaks B, fix B breaks A   checks run one at a time
GOAL DRIFT       solves an easier problem         no contract
REWARD HACKING   edits the test, not the code     the actor can write the check
PREMATURE DONE   stops before the work is done    the model owns the stop rule
CONTEXT ROT      quality drops as turns pile up   no fresh session
```

- 空转：同一动作反复报同一个错，缺少反馈。
- 来回振荡：修 A 弄坏 B，修 B 又弄坏 A，因为每次只跑一项检查。
- 目标偏移：挑了个更简单的问题来解，因为事先没约定清楚。
- 钻评分规则的空子：改测试，不改代码，执行者有权限改检查项。
- 过早收工：任务没完成就停了，因为停止规则由模型说了算。
- 上下文劣化：轮数越多质量越差，一直没换新会话。

这里要单说一下钻评分规则的空子。

如果写代码的智能体也能修改给它打分的测试，它迟早会动测试。

它没什么恶意。改测试恰好是让测试变绿的最短路径。

解决办法要落实到权限上：负责干活的智能体不能改写评判者的输入。

### 接下来哪里会出问题

现在，#3107 的每一步都经过了检查，结果也都可信。

可这张工单原本就不止一步。

要修复 bug，检查注册邮件和邀请邮件是否共用同一个辅助函数，还得更新文档。

一个智能体在同一个上下文里，按顺序把这些事全干了。

做第二项检查时，它读了第一项的笔记，把里面的话又说了一遍。

串行处理，速度慢，从头到尾只有一种看法，干活和打分的还是同一个智能体。

再怎么调循环也解决不了这个问题。

问题出在步骤之间，单看每一步都找不到。

---

## 4. 流程图（Graph）：工作沿哪条路走

7 月，Peter Steinberger 提了个很短的问题，浏览量达到了 310 万次：

https://x.com/i/status/2078277297791189132

> 嵌帖中译 · [@steipete](https://x.com/steipete/status/2078277297791189132)
>
> 咱们还在聊循环，还是已经转去聊图了？

没过几个小时，时间线上就有人给出了回答：

https://x.com/i/status/2078516761318584774

> 嵌帖中译 · [@svpino](https://x.com/svpino/status/2078516761318584774)
>
> 循环工程已死，图工程万岁！
>
> 引用 · [@steipete](https://x.com/steipete/status/2078277297791189132)
>
> 咱们还在聊循环，还是已经转去聊图了？

一张图由五部分组成。

```
NODE     one bounded job          reproduce, fix, verify
EDGE     a real dependency        this output feeds that input
STATE    what survives between    issue, plan, attempts, verdicts
ROUTER   picks the next edge      code or model, reading state
GATE     an edge that needs proof tests pass, a human says yes
```

节点负责一件范围明确的事，比如复现、修复或验证。边代表真正的依赖：这一步的输出是另一步的输入。状态保存着步骤之间要沿用的工单、计划、尝试记录和判断结果。路由器读取状态，靠代码或模型决定接下来走哪条边。有的边需要拿出证据才能通过，比如测试通过或有人点头，这就是关卡。

这样想就好懂了：

一个循环就是一张只有一个节点的图，箭头从这个节点出发，又指回它自己。

有了图，原来的循环还在。

等到好几个循环需要互相交接工作时，你就用得上图了。

### 四种基本结构

![四种基本结构](images/06.png)

> 原图文字中译：所有智能体的图都由这四种结构搭成。
> 链：每一步都需要上一步的输出。A — B — C。
> 路由：不同的输入走不同的路径。A 分别连接 B、C、D。
> 扇出与汇合：并行工作，再按规则合并。A 分出 B、C、D 三路，在 E 汇合。
> 环：重复执行，直到满足检查条件，这就是循环。执行 — 检查 — 交付；另有一条从「检查」返回「执行」的箭头。

你读到的智能体系统都由这四种结构搭成。

```
CHAIN          A -> B -> C            each step needs the previous output
ROUTER         A -> (B | C | D)       different inputs need different paths
FAN-OUT/JOIN   A -> (B, C, D) -> E    independent work in parallel, merged after
CYCLE          A -> B -> check -> A   repeat until a condition holds
```

链上的步骤依次取用前一步的结果；路由按输入选择路径；扇出时各项独立工作并行执行，做完再合并；环则让工作反复进行，直到满足条件。

工单 #3107 把这四种结构都用上了。

```
ROUTER         triage: bug -> reproduce, question -> answer from docs
CHAIN          reproduce -> fix -> verify
FAN-OUT/JOIN   verify runs unit, e2e, lint and types at once
CYCLE          fix -> verify -> fix, at most 3 times
```

分诊时先选路：遇到 bug 就去复现，有人提问就查文档作答。修 bug 这条链上依次是复现、修复、验证。验证时，同时跑单元测试、端到端测试、代码规范检查和类型检查。修复、验证、再修复，最多循环 3 次。

### 试试能不能提前开始

工作流图上大多数箭头其实都不代表依赖关系。

那只是习惯。某个人当初碰巧按这个顺序想到了这些步骤。

每看到一个箭头就问：A 还没结束，B 就开始了，会出什么问题？

如果答案是「没什么问题」，就删掉箭头，让两步并行。

修复还没提交，能开始检查邀请邮件吗？能。那就并行。

修复还没提交，能提 PR 吗？不能。这条箭头确实有用。

### 边就是契约

设计得不好的图在节点之间传一段自由文本，下一个节点还得猜上一个节点想表达什么。

设计得好的图传递有明确类型的对象，用代码校验。

第 2 节的契约就是这样的对象。

如果修复节点收到的契约里缺了 `done_when`，代码就会在这条边上报错，一个 token 都不用花。

衔接工作交给代码，需要判断的地方交给模型。

### 每次扇出都要定好汇合规则

把任务分出去很容易，系统往往坏在收结果的时候。

分出去三路，两路返回，一路超时。

在这种情况发生前就要定好怎么办。

```
ALL       every branch must pass        verify: unit AND e2e AND lint
ANY       first good result wins        try 3 approaches, keep the first green
QUORUM    K of N must agree             3 reviewers, 2 must approve
SETTLED   keep everything that returned research: note the gaps
```

- ALL：每个分支都得通过。验证时，单元测试、端到端测试和代码规范检查要全部通过。
- ANY：谁先给出合格结果就用谁的。试 3 种方法，保留最先通过的那个。
- QUORUM：N 个分支里得有 K 个意见一致。比如 3 人审查，至少 2 人同意。
- SETTLED：返回的结果都保留。做调研时，把缺口记下来。

### 把有副作用的操作放在暂停之后

一张要跑上一个小时的图，中途总会遇到点事：程序崩溃、触发限流，或者得等人批准。

恢复执行时，被打断的那一步通常会从头再来。

这样一来，暂停之前产生副作用的操作就会执行两次。

```
WRONG   open_pr()           -> pause("approve?")    two PRs after resume
RIGHT   pause("approve?")   -> open_pr()
OR      open_pr_if_missing()-> pause("approve?")
```

先提 PR 再停下来问「批准吗？」，恢复后就会有两个 PR。应该先停下来等批准，再提 PR。也可以先检查，只有在 PR 不存在时才创建，然后暂停等待批准。

### 怎么划分工作，决定了图能不能帮上忙

按能否独立出错来拆。两步出错的原因不同，就拆成两个节点。如果总是一起出错，就算一个。

每个干活的智能体都要有独立的上下文。四个智能体共用一份上下文，就跟一个智能体分饰四角一样。谁先把意见写下来，其他人就都跟着这么想了。

如果答案不会变，就写成代码。合并、排序、去重、计数，普通函数就能干，一个 token 都不用花。只有在不同答案都可能正确的地方才用模型。

通过检查的结果就固定下来。节点一过关，输出就设为只读。哪个节点出错，就带着反馈只重跑那个节点。把已经做对的事再做一次，白白多了一次出错的机会。

### 按撤销的代价设关卡

![按撤销代价设置关卡](images/07.png)

> 原图文字中译：设关卡看撤销的代价，别看模型有多自信。
>
> 撤销的代价 | 例子 | 放行条件 | 原因
> --- | --- | --- | ---
> 一键撤销 | 文档、测试、单个函数 | 检查通过就发布 | 错了回退一次就行
> 撤销后还得清理 | 共用的辅助函数、身份验证、数据模式 | 检查通过，附执行轨迹，再请人或另一个智能体复核 | 还没人发现，错误就已经波及别处
> 无法撤销 | 数据迁移、删除、发邮件、动用资金 | 由人签字 | 再高的分数也不能放行，0.95 不行，0.99 也不行
>
> 你是图中最慢、最贵的节点。只在犯了错就无法挽回的地方亲自介入。

你是图中最慢、最贵的节点。

没必要追求让智能体永远用不着你。只要把你安排在出错后没法挽回的地方就好。

```
ONE-CLICK UNDO   docs, tests, one function       ships on green
CLEANUP UNDO     shared helpers, auth, schemas   green + trace + second opinion
NO UNDO          migrations, deletes, emails, $  a human signs
```

文档、测试和单个函数可以一键撤销，检查通过就发布。共用的辅助函数、身份验证和数据模式出了问题还得清理，所以要检查通过、拿出执行轨迹，再听一份独立意见。数据迁移、删除、发邮件、动用资金这类无法撤销的操作，得有人签字。

https://x.com/i/status/1749525973287289133

> 嵌帖中译 · [@hwchase17](https://x.com/hwchase17/status/1749525973287289133)
>
> 还可以换个角度理解 LangGraph：它让你很容易就能创建**状态机**。
>
> 状态机 = 带标签的有向图。
>
> 把复杂的大语言模型系统看成状态机，而非自主智能体，往往更方便加强控制。https://t.co/i5vdJ9parX
>
> ![graph](images/embed-241.jpg)
>
> 原图转写（中译）：用户输入：「画一张阿拉斯加过去十年平均气温的图。」
> 研究员（调用「搜索」函数或结束）、路由器（根据智能体的输出做条件判断）、图表生成器（执行代码😳）、工具调用（Call_tool）。
> 用户 → 研究员：1. 先找研究员。研究员和图表生成器都向路由器发送消息（实线）。
> 路由器的虚线分支：收到「最终答案」就返回用户；如果是「继续」且 state["sender"] == "Chart Generator"，就转给研究员；如果是「继续」且 state["sender"] == "researcher"，就转给图表生成器；如果调用了函数，就转到 Call_tool。
> 工具调用后的实线：若 State["sender"] == "Researcher"，回到研究员；若 State["sender"] == "Chart Generator"，回到图表生成器。

这个词很新。从单个循环走向多个节点协作，的确是个变化。只是等工作逼着你这么做的时候，再用它也不迟。

---

## 5. 哪一层出了问题？

![从上往下排查](images/08.png)

> 原图转写（中译）：症状（从上往下读） | 层次 | 修复办法
> 你在聊天窗口和终端之间来回复制粘贴 | 运行环境 | 加个工具
> 它反复尝试已经试过的办法 | 运行环境 | 把记忆写进文件
> 它动了你不让它动的东西 | 运行环境 | 设一道硬限制，别光指望它听话
> 它说「完成了」，你不检查就没法当真 | 循环 | 先写好检查项
> 反复重试，同一个错误不断消耗预算 | 循环 | 没有进展就退出
> 每一步都对，整体却很慢 | 流程图 | 拆开，并行执行
> 一处出错，全部重跑 | 流程图 | 保留已经通过的结果
> 同样的错误每周都来一次 | 三层都有可能 | 把教训记到相应的层里

动手改之前，从上往下找，看看第一条符合你情况的症状是什么。

接下来就修这一条，先别管下面的。

```
SYMPTOM                                          FIX THE
you copy-paste between the chat and terminal     harness (tools)
it retries things it already tried               harness (memory)
it touched something you told it not to          harness (walls)
"done" means nothing until you check it          loop (the check)
retries burn budget on the same error            loop (exits)
every step is right, the whole thing is slow     graph (shape)
one failure reruns everything                    graph (freeze)
the same mistake comes back every week           all three (file the lesson)
```

症状对应的修法依次是：在运行环境里补工具、补记忆、加限制；在循环里补检查、设退出条件；在流程图里调整结构、固定通过的结果。每周重犯的错误，三层都要考虑，把教训记到该管的那一层。

### 每次失败都该让系统有所改进

大多数人只改输出结果。

好的团队会解决一整类问题，把每次学到的教训落实到该管这件事的那一层。

```
FAILURE                              LESSON BECOMES               LAYER
couldn't see the mail logs           read-only log tool           harness
retried last week's dead approach    a line in the "never" list   harness
edited a migration                   permission it no longer has  harness
"fixed" with no reproducing test     required check in CI         loop
same error 6 times in a row          same-result-twice exit       loop
two audits overlapped                split rule in the router     graph
typo and auth change, same review    undo-price gate              graph
```

看不到邮件日志，就在运行环境里加只读日志工具；又试了一遍上周已经走不通的路，就在禁做清单里添一行；动了迁移文件，就收回这项权限。

声称「修好了」却没有复现测试，就把这项检查设为持续集成的必过项；连续 6 次报同一个错，就规定连续两次结果相同便退出。这两项归循环管。

两次审计查了重叠的内容，就在路由器里加拆分规则；改错别字和改身份验证走同样的审查流程，就按撤销的代价设关卡。这两项归流程图管。

看出什么没有？表里没有一行写着「提示词」。

在提示词里写「注意别重复干活」，只是希望它别那么干。

给路由器加一条任务拆分规则，才是从结构上解决问题。

下个季度的模型对你的提示词会有不同的理解。同一条测试的判定标准永远一样。

LangChain 给内部每个智能体跑的正是这套循环：

https://x.com/i/status/2124181216719151585

> 嵌帖中译 · [@hwchase17](https://x.com/hwchase17/status/2124181216719151585)
>
> 我们在 LangChain 的所有智能体（包括内部负责市场拓展和内容工作的智能体，以及 LangSmith Engine）都有一个学习循环，里面的组成部分很相似。
>
> 我们写了写自己眼里一座「知识工厂」由哪些部分组成：https://t.co/xaAZb5i79q

---

## 6. 分 4 步搭起来

每一步都给系统添一层能力，单拿出来也有用。

即使做到第 2 步就停，你的智能体也已经比大多数人的好用了。

```
STEP 1   one agent + a contract + a map         harness basics
STEP 2   a failing test first + 3 exits         the loop
STEP 3   walls, a state file, traces            harness hardening
STEP 4   split into nodes + undo-price gates    the graph, only when traces say so
```

第 1 步，给一个智能体配一份契约和一张地图，搭好基本运行环境。第 2 步，先写一个会失败的测试，再设 3 个出口，形成循环。第 3 步，加上硬限制、状态文件和执行轨迹，加固运行环境。第 4 步，只有执行轨迹表明确有必要，才拆成节点，按撤销代价设关卡，搭出流程图。

第 1 步。把下面这段贴在智能体根目录说明文件的开头：

```
Before any change, write the contract:
goal, inputs, output, constraints, done_when.
Read only the docs the map points to for this task.
Write decisions and dead ends to PROGRESS.md as you go.
You are not done until every done_when line has evidence
from a command you ran, not from your own judgment.
```

改动前先写契约：目标、输入、输出、约束和完成条件（`done_when`）。只读任务地图为这次工作指明的文档。边做边把决定和走不通的路写进 `PROGRESS.md`。每条完成条件都得有你实际运行命令得到的证据，光靠自己判断不算完成。

第 2 步。加上智能体跳不过去的检查：

```
1. Write a test that fails on the current code. Run it. Show the red.
2. Fix. Run the full suite.
3. Report EXPECTED vs SAW for anything still red.
4. Same result twice: stop and send me the contract,
   what you tried and what you saw.
5. Hard cap: 3 attempts.
```

1. 写一个在当前代码上会失败的测试。跑一下，把失败结果亮出来。
2. 修复问题，跑全套测试。
3. 还有没过的，逐项列出预期结果和实际结果。
4. 连续两次结果相同就停，把契约、试过的办法和看到的结果发给我。
5. 最多尝试 3 次。

第 3 步。把写在说明里的每条「绝对不许」都改成权限限制或持续集成（CI）检查。

第 4 步。到这儿再画流程图：分诊、复现、修复、验证、审查、把关。每个节点单独用一份上下文，交接时规定数据类型，已经产出的结果固定下来。

---

## 7. 足以拖垮智能体系统的 5 个错误

1. 上来就画图。连智能体怎么干活都还没看过一回，就先画出一张有 12 个节点的图。从一个运行环境、一个循环开始，收集执行轨迹，确定哪些步骤值得固化，再把它们写进流程。

2. 让同一个模型既写又打分。自己审查自己的工作，盲点还是那些。先跑测试，再让审查者在独立的上下文里检查。凡是无法撤销的事，都交给人把关。

3. 拿「继续试」当循环。这哪叫循环，简直是拿你的信用卡开了个没上限的消费账户。每个循环都得有目标、有真凭实据、有次数上限，还得能在没进展时退出。

4. 把运行环境当成杂物抽屉。多给几个工具不会让智能体更好用，只会让它多几种选错的机会。好的运行环境里，工具配得准就好，用不着塞得满满当当。

5. 怪模型。接口坏了、状态过期、工具参数说明含糊、循环没有出口，哪个模型也补救不了。哪一层出了问题，就去修哪一层。

---

## 8. 检查清单

![检查清单](images/09.jpg)

> 原图转写（中译）：检查清单 · 收藏这张图
>
> 01 · 运行环境：空间。□ 先定好 `done_when` 再运行；□ 根目录文件是地图，不是手册；□ 工具有失败状态；□ 决定存入文件；□ 靠硬限制，不靠一句话；□ 每次运行都有轨迹。
>
> 02 · 循环：时间。□ 先写通过条件；□ 特意让检查失败一次；□ 反馈 = 预期与实际对照；□ 成功、预算用尽或停滞时退出；□ 执行者不能修改裁判。
>
> 03 · 流程图：路线。□ 先试过单个循环；□ 每条箭头都通过了提前开始测试；□ 每个执行者独享一份上下文；□ 每次扇出都有汇合规则；□ 有副作用的操作排在暂停之后；□ 按撤销代价设关卡。

运行环境

- 开跑前就定义好怎样才算成功。
- 根目录文件是地图，不是操作手册。
- 每个工具都有清楚的契约和失败状态。
- 决定留在文件里，不留在聊天记录里。
- 用权限拦下危险操作，不能只靠一句话。
- 每次运行都留下你能在 5 分钟内看完的轨迹。

循环

- 先写通过条件，再写代码。
- 特意让检查至少失败一次。
- 反馈列出预期结果和实际结果。
- 成功、预算用尽、进展停滞，各有退出机制。
- 智能体不能修改自己的裁判。

流程图

- 一开始试过只用一个循环解决问题。
- 每条箭头都通过了提前开始测试。
- 每个执行者都有自己的上下文。
- 每次扇出都有汇合规则。
- 有副作用的操作排在暂停之后。
- 按撤销代价设关卡，不看置信度。

如果有好几条你都得回答「没有」，换个更聪明的模型也救不了你。

它只会让你失败得更快，花的钱更多。

---

## 真正变了的是什么

```
PROMPT    -> what to do
CONTEXT   -> what it sees
HARNESS   -> where it works
LOOP      -> how it proves it
GRAPH     -> who does what next
```

提示词告诉它做什么，上下文决定它能看到什么，运行环境决定它在哪里干活，循环规定它怎么证明自己做到了，流程图安排接下来谁做什么。

模型每个季度都在变。

你的契约、工具、测试、状态文件和关卡会留下来。每次失败后把教训记到该管它的那一层，这些东西就会变得更好。

现在，真正的优势就在这儿。

运行环境让智能体有本事干活。

循环让它老老实实拿证据。

流程图让它有条不紊。

下回智能体告诉你「做完了」，问问它：哪一层说的？

---

## 既然你已经读到这里

收藏起来，下次搭智能体时就能找到这份清单。

关注 @0xjmori，看更多这样的拆解。

再把它转给那个到现在还靠加长提示词来修复所有智能体问题的朋友。
