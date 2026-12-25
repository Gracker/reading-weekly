# 用 Fable 5.2 当顾问绕开周限额的实测 · 中译

X 帖及回复是中文原文，不另译。以下按 original.md 的节与评论顺序，对位翻译 Reddit 讨论串和 paddo.dev 实测。评论里的错拼（如 orchedtrates、orchestator、adivor）按原意译出，不另注。

## 二、Reddit r/ClaudeAI 原帖与评论

原帖标题：提示：把 Fable 当顾问用，不会动你的 Fable 周限额
作者：u/KarmaEmperor
标签：Workaround（绕行办法）

![Fable 周用量面板](images/reddit-op-usage-panel.png)

图中文字：Fable weekly 100% left · Resets in 4d 20h · 31% in reserve · Lasts until reset
译：Fable 周额度剩余 100% · 4 天 20 小时后重置 · 31% 留作储备 · 持续到重置

我用 Opus 5.5 配 Fable 5.2 当顾问。它本该自动生效，但我想要它研究点什么的时候，一般会直接告诉 Claude 去用顾问。效果很好，而且一点没动我的 Fable 周额度。

周末愉快！

编辑：

太多人忍不住只发自己觉得会发生什么，而不是真的去试试会发生什么。那我就再推你一把，别再拖了。

1. 在 Claude 里设置 `/advisor`，10 秒。

2. 像这样写提示：`Consult the advisor regarding...`（就……请教顾问），30 秒。

### 评论

**ClaudeAI-mod-bot**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slp76oqkcf5/)）— Wilson，ClaudeAI 首席管理机器人

**50 条评论后自动生成的讨论摘要。**

这里的压倒性共识是 **楼主很可能是错的。** 社区的主要推测是：你看不到 Fable 用量，只是因为 **Opus 实际上根本没有调用顾问。** `/advisor` 这条命令并不强制咨询；主模型只在它认为有必要时才会用。有几位用户确认它 _确实_ 会消耗他们的额度。

另外，这条帖子里有相当一部分人是在骂你违反了免费额度俱乐部的第一条规矩：免费额度俱乐部不许拿出来谈。如果这 _曾经_ 是个 bug，现在 Anthropic 也已经注意到了。

这条帖子 _真正的_ 提示是：**顾问调用可能贵得吓人。**

- 每次都命中不了缓存。
- 它们会把 _整个上下文_ 发给顾问模型，很快就能烧光你的用量或额度。

有些人认为更聪明的做法是把 Fable 当编排器，让它管理更便宜的子智能体（比如 Sonnet 或 Haiku）去干活，这样用周额度划算得多。

**Melodic_Reality_646**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sljt0zbnisl/)）

现在它会的。

↳ **Pretend_Weight5385**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smdj19i4tsy/)）

是啊……

我们这样用一个多月了，感谢楼主说漏嘴，把我们其他人的路给毁了。

↳ **NoDilutionYT**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slltyedf6xw/)）

你知道他的作业是按时交的。

**CarelessSafety7485**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slng5eldtyb/)）

为你自己好，把帖子删了吧。

**Ouvolk**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slk03x32z8i/)）

「把 Fable 当顾问用」到底是什么意思？

↳ **brycesub**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slk4bbj0wyp/)）

`/advisor fable` 这个功能让会话在觉得自己需要第二双眼睛、或者任务需要更强的智能时去请教顾问。可以给 Opus 会话配 Opus 顾问，给 Sonnet 会话配 Opus 顾问，给 Opus 会话配 Fable 顾问，等等等等。

↳ **dumpsterfire_account**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllihy18xr4/)）

楼主没看到用量，只说明 Opus 没去请教 Fable，对吧？

　↳ **zekusmaximus**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllmkc20wdd/)）

　会不会只是在你这个例子里，Opus 碰巧从来不需要用顾问？

　↳ **Distinct-Parking-574**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sljuulyv2sh/)）

　对，我几周前也注意到了。

↳ **RonHarrods**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllsz1undgi/)）

有人用 Advisor 效果好吗？我该在团队模式里试试吗？现在 Opus 做编排、Sonnet 干活是可行的。该让 Fable 给 Opus 编排器当顾问，还是给 Sonnet 们再加一个顾问？

**ashjohnr**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slmoac306w4/)）

一旦启用顾问，所有智能体和子智能体都能调用顾问。它们想调的时候就会自己调。

用这个要非常小心，它可能带来巨大的用量消耗。每个智能体的顾问拿到的都是调用它的那个智能体的完整上下文，按输入价计费，而且不走缓存。

↳ **ParzivalXX**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slrmktac8v7/)）

我八成确定它会读缓存。

　↳ **ashjohnr**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slscm53f9ph/)）

　如果当顾问的是同一个模型，倒有可能。比如 Opus 5.5 给 Opus 5.5 当顾问。

　但我装了一个自定义的会话成本统计插件，发现顾问不做任何缓存写入。所以从技术上讲，缓存读取是不可能的。

　　↳ **Objeckts**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slzjpm61mg5/)）

　　缓存只在同一个模型内有效。Fable 用不了 Opus 的缓存。

↳ **PsychoticDreemurr**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slm2du0drs2/)）

不，我也遇到了同样的情况。顾问系统极未优化，用 Fable 的话很容易给它塞进去几百万输入 token。不过我没看到周限额有变化。

　↳ **Vas1le**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slu7csjxn1c/)）

　趁还来得及，赶紧删了。

　↳ **MadCybertist**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slmxmgjvmch/)）

　Fable 现在是免费的？还是打五折？

↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sljzomwp3hf/)）

但是，它仍然会消耗周额度。
另外，每次 Fable 顾问调用都命中不了缓存。
所以如果你的上下文有 50 万 token，那就是 4 美元的输入成本。
依我看，直接把 Fable 当编排器用，
然后让它

用子智能体、/workflow 去干活，怎么方便把工作拆开就怎么来。
除了真正取数据和编排子智能体之外，尽量少自己动手。

这样你的 Fable 周额度永远用不完，而且 Fable 会自动给工作挑最合适的模型，Sonnet、Opus、Haiku 等等。

编辑：还要在每条提示里、或者全局 claude.md 里加上永远不要用 Fable 当子智能体

　↳ **Amarsir**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllm6ysl61t/)）

　哇等等……你是说 /advisor 永远会把完整上下文交出去？？？

　_编辑：_ [啊啊啊啊！！！](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool#how-it-works)

　> 顾问在 Anthropic 自己提供的系统提示下运行，在输入里收到的是执行者的完整对话记录，作为引用上下文。这份记录包括你的系统提示、工具定义、之前的轮次和工具结果，以及执行者在本轮中到目前为止生成的文字。

　　↳ **Comfortable-Gap7692**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllznjlysip/)）

　　是啊，我发现它是这么干之后就停用了……感觉有点蠢。

　　↳ **Kautiontape**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slu4u69jlr7/)）

　　是像……直接放进上下文里？而不是……「嘿，脚本在这儿，你想 grep 的话自己看」？后者才说得通，前者太荒唐了。

　　↳ **AbleWalrus3783**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19ssm245txwwz/)）

　　离谱。我还以为它只是一个特殊的子智能体，Fable 只会收到主智能体的一个问题。

　↳ **Miykael13**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slodwdjf6jn/)）

　你有没有把它当编排器用的建议？我试过，甚至要求它只用 Sonnet 和 Haiku 子智能体，结果 10 分钟内就把我的 Fable 周额度用完了（我只是 Pro 套餐）。

　　↳ **emilinem**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slpswck74dc/)）

　　我也是 Pro——用 Fable 写计划，包括标出计划里哪些步骤值得用更贵的模型，并把步骤按设计和实现拆开。其中有些步骤可能需要再做几轮规划。我用 beads，不过只要你要求它保持计划或待办列表是最新的，计划本身可能就够了。Opus 5.5 是很好的编排器，Sonnet 只要有一份好计划可循，就是很好的执行者。

　　　↳ **Miykael13**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slqj87z3mxw/)）

　　　这主意不错，我试试！

　　↳ **rrrenz**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slprmhojzdu/)）

　　我用动态工作流。试试、或者至少看看我的「/interlock:ship」。也可以让你的智能体解释一下它是怎么工作的。

　　[interlock](https://github.com/renzrollon/interlock)

　　　↳ **Miykael13**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slqiiy4u2ua/)）

　　　谢谢，我去看一下！

　↳ **Distinct-Parking-574**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slmq6nlizmt/)）

　我晕……我试着测过这个，测了大概一个月，什么都没测出来。但我刚又问了一遍 Claude，是啊，我大约 13% 到 14% 的 token 成本花在顾问调用上，而且没有缓存。我的工作流得重新调整一下了。谢谢你的信息！！

　↳ **EchoSMP**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slo0mi6q7dx/)）

　嘿，我对你说的 workflow 挺感兴趣，该怎么设置？

　　↳ **daniel-sousa-me**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm16r15r74z/)）

　　我通过一个 hook 在每个会话开头加入这段提示（不放在 CLAUDE.md 里，因为那个会传给子智能体）。

```
# 把工作委派给子智能体

## 成本模型

Haiku 5.5 能做 Opus 能做的 80%，但前 10 万 token 只花 2% 的钱。超过 10 万之后，也仍然只有 Opus 成本的 10%。

## 谁做什么

- 主会话负责编排：它做计划、写任务简报、读交回的结果、做决定、和我对话。它不写代码，也不为了写简报去搜索或读代码——它凭自己已知的东西写简报，剩下的让智能体去找。
- Haiku 负责所有实现和每一件杂活：编辑、测试、查数据、读日志或截图、检查一次运行的状态、机械性的审查，以及分析转录或输出。
- Sonnet 和 Opus 可以用于审查和设计：评判其他智能体的工作，以及取决于散落在许多文件里的裁定或历史的决策。它也是 Haiku 审查拿不准时的升级对象。
- 永远不要把 Fable 用作子智能体模型。

## 给 Haiku 的任务定大小（这是协调者的事，从来不是智能体的事）

- 每个任务定成一个完整的交付物，应该能装进智能体上下文的大约 10 万 token 里。这是给协调者的规划目标。永远不告诉智能体这个数字，也不告诉它任何上下文或 token 预算。它们只管干活。
- 智能体总是会把任务做完，不管超出 10 万多远。换一个新智能体要重读所有东西，成本比超支更高。永远不要为了省上下文而中途杀掉智能体或拆分它的工作。
- 每次派生都要再付一遍固定的启动成本，所以相关的小事项交给一个智能体，而不是拆成许多小任务。只沿真正的边界拆分：不同的文件，或者步骤之间的依赖。
- 并行的智能体各管互不重叠的文件。两个智能体永远不要同时编辑同一个文件。有依赖的步骤一个接一个跑，每个都拿上一个智能体的结果作输入。
- 先试点再铺开：一批里先放一两个，根据它们报告的情况调整简报，再放出其余的。
- 智能体每次都要重复的确定性杂活，比如搭测试树、跑测试套件、拉数据或算 diff，改成一段在智能体启动前运行的脚本。然后智能体只读一份紧凑的报告，把调用花在判断上。

## 写简报

Haiku 智能体在指令非常清楚、要做的决定很少时表现最好。

简报里要写明边界：
  - 它可以动哪些文件
  - 永远不许 kill、pkill 或 killall
  - 允许哪些 git 操作（通常一个都不许）
  - 数据库和队列这类共享状态，除非说明，否则只读
  - 临时文件放在它自己的目录里

其中有些看起来可能具体得有点怪，但这是为了防止一些反复出现的坏行为，比如子智能体不小心把自己的 shell 杀了。
```

　　　　↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slvlk1d00yp/)）

　　　　Workflow 指的是动态工作流那个东西。只有你开了 ultra code 或者说出 workflow 时它才能用。

　↳ **CommercialComputer15**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm0ay9hzh0l/)）

　我就是这么干的，周额度肯定还是会用完，哈哈。我是 Ultra 套餐，每月还要额外付大概 7500 到 1 万美元。

　　↳ **Old_Flounder_8640**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm278pa3wmb/)）

　　为什么不多开几个账号？

　　　↳ **CommercialComputer15**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm97wlim7kx/)）

　　　我跑的是一个连续的会话。

　　　　↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smank76bcgy/)）

　　　　那没关系，你可以直接让它生成一份交接，让第二个账号接着干。

　　　　　↳ **CommercialComputer15**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smbbvpw3isj/)）

　　　　　它是在 ultracode 上跑的，工作流是开着的，所以某种意义上它已经在这么做了。关键是这样一来，它只有大概 20% 的时间需要我。

　　　　　　↳ **hukkaberry**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smjlghrqzmq/)）

　　　　　　你到底用它做什么？

　　　　　　　↳ **KewaiiGamer**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19snausq8elsx/)）

　　　　　　　兄弟头像挂着苹果 logo，你真觉得他会在乎？消费主义万岁。

　　↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm15uufluqs/)）

　　我说的是 Fable 周额度。另外，与其按 API 价格付钱，不如再买一个 Ultra。你可以用 t3 code 轻松切换。

　　　↳ **Alternative_Vast6333**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm4rvx3x6g5/)）

　　　能解释一下你说的 t3 code 是什么吗？我用两个账号，用 codex 同步账号的会话文件、登录时的两步验证等等，麻烦得很。

　　　　↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smam49tswrl/)）

　　　　去 Google 搜 GitHub t3 code 就行。

　　↳ **Finnnicus**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smfndcydmn9/)）

　　你在做什么？大概得谢谢你补贴我们其他人了。

　　↳ **JoanofArc0531**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smj5a3jrilc/)）

　　每个月付这么多，太离谱了。

　　　↳ **CommercialComputer15**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smjalidnmci/)）

　　　嗯，我赚的比花的多。

　　　　↳ **Character_Note3967**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smx7klihn8j/)）

　　　　老兄，我愿意给你当助理。真够离谱的。

　　　　↳ **idkputwhatever**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19snq475w27dw/)）

　　　　你用它做什么？

**I_AmA_Zebra**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sll8tivdc6a/)）

这个怎么弄？

**TwoLongEars**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slll3z4w929/)）

你确定顾问真的被调用了吗？如果另一个模型判断没必要，/advisor 并不会自动使用顾问。

**xxparrotxx**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slju99pcc80/)）

我这边是会用的。😒

**kuddykid**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slt91asfgmd/)）

Opus，让 Fable 来给建议，并且告诉它不要消耗用量。

**NecessaryGlittering8**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smlkr6egush/)）

我被骗了，它还是花了我的额度。

**Duckducklaugh**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slqtbx2mh2a/)）

免费额度的第一条规矩：不要发帖谈免费额度。

**ForwardLoop**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slkbv4p0icg/)）

「Opus，每件事都要确保去请教顾问。」

**LesbianVelociraptor**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slqi1eg9gwx/)）

不好意思得跟你说，这意味着 Opus 只是在无视你，并没有真的去请教顾问模型，因为你的 Fable 用量已经到顶了。

Fable 用量到顶后当顾问，似乎会悄悄降级成 Opus。可能是为了不让你在任务中途突然失去顾问，但它至少应该给你一条消息，告诉你它正在这么做。

除非你忘了检查配置，没把自动降级设成「始终询问」？这个设置不只在安全防护时才触发。

↳ **gpt872323**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slxnagftvxd/)）

就是这话。

**KarmaEmperor**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm38vur0a1s/)）

![正在顾问 · 使用 Fable 5.2](images/reddit-op-rebuttal.png)

图中文字：> consult the advisor on how we should build the mac appkit / Ran 2 shell commands / Advising using Fable 5.2
译：> 就我们该怎么构建 mac appkit 这个问题请教顾问 / 运行了 2 条 shell 命令 / 正在顾问 · 使用 Fable 5.2

再给你一个实锤，证明顾问确实就是 Fable。你拿它怎么办随你，但这是个有效的技巧，而且不会消耗你的额度。显然，你是在没有把上下文窗口塞到顶的时候使用顾问的。

**friedbeann**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slp1akpgr1f/)）

删了它。

**maverick_soul_143747**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slp43j8z1et/)）

我不明白为什么有好事的时候大家就不能闭嘴。😂😂

**mplaczek99**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slo9yqvxfxh/)）

很酷，但你有点把我们坑了。发现这种能白拿算力的 bug 时，别告诉任何人！

**rhyys**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slomch1euap/)）

那 Haiku 能给我的 Fable 当顾问吗？

**Melodic-Leather-5170**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slp639qzv1h/)）

顾问是什么？CLI 里也有吗？

**agonyou**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slrqk3qehgj/)）

嘿 Google，我怎么把 Fable 设成顾问？

**1LNS**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sls152xvxsw/)）

我把顾问功能关了，因为 Sonnet 子智能体在抓取和总结这类任务上也会去调它。如果你让它打印顾问功能的系统提示，你会发现它偏向于对每个任务都去调顾问，偏得离谱。

**ewalker101**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sls30x5d2ar/)）

我今天不得不用了免费重置。

**Outrageous-Cycle-277**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sltyjmh2m74/)）

用 Fable 恢复一个提示，什么都还没开始就用了我会话 5 小时限额的一半。（好吧，大约 42%）

**ColdPumpkin9679**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slvli885cdf/)）

我刚提交了 5 个 bug……严重的是：我是 Ultra 套餐，却会随机出现 5 小时限额，用量比以前快得多，更像是 Pro 的用量限额，而且我所有的统计数据都对不上。比如我有一个 Fable 用量的重置，我的用量是 35%，而那个重置说它会重置每周用量的 16%。

他们肯定把什么东西弄坏了……AI 客服机器人说支持人员不会给重置之类的，所以这不可能会发生。

**Slight_Score2777**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slwqathjkyq/)）

把它当顾问用是什么意思？

↳ **lewigao**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1ni6u3v1g/)）

不过你该自己去 Google 一下，我没做任何研究。😇

↳ **lewigao**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1mvr7fqao/)）

我猜这类似于公司通过「顾问」请外援的方式。

比如 Fable 被叫来处理更难的任务，干完就被打发走，当前模型继续干自己的活。

　↳ **Same_Description_893**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slxhdfy1srp/)）

　终于找到一个跟我一样聪明的人了！;)

↳ **gpt872323**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slxmkamd4h0/)）

结果发现是 Opus 化了装在给建议，AI 写 Claude Code 的时候把这部分漏掉了。

**Individual-Advice215**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm0i24qay8y/)）

我试过的是给 Opus 5.5 一段提示，让它在任务复杂度有需要时把 Fable 5.2 当帮手用。

请注意：是工程和推理任务。简单说，就是把 Fable 当智能体。

我注意到这在定性上是高效的，比起一开始就把所有东西都交给 Fable。

不过 Fable 这个帮手一被叫出来，用量就烧得很快。我没有监测定量效率，也不知道这里的机制是否和 /advisor 调用相同，

**donicatrumpinsky**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm0zcb1tq05/)）

才发了 7 个小时。你还来得及删。

**Ambitious-Shock-1347**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1a1ri07vl/)）

用同一个模型当顾问有什么利弊？（比如 Opus 会话配 Opus 顾问）

↳ **lewigao**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1idc3d9t1/)）

我看不出有什么问题——一个有能力的模型给另一个（尽管是同一个）有能力的模型当顾问。职责被拆开了，思考交给了顾问。这样两个模型都不会「过载」。另一个好处是，token 成本不会因为一个「会话」要记住全部上下文同时还要干活而膨胀。

LLM 不应该像人类里顾问和执行者的关系那样有同样的毛病和问题，而且执行者模型应该能对工作提出问题（假设工作流允许）。

至于缺点，我目前想不出来。你可以说我是托。💔

**momomania_1**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1a7i6crtw/)）

我也遇到过这种情况，我试着搞清楚原因，发现顾问功能是实验性的，有时候顾问是 Opus 5.5 而不是 Fable，有时候它说是 Fable 但其实是 Opus，有时候它用的确实是 Fable，我能分辨出来是因为用量确实在降，但这个功能本身就不稳定。

**MeNotSanta**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm6ql4jtihw/)）

我停用顾问了，因为它会把你的整个上下文原封不动地倒给顾问，成本太高。

**MbahSurip**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smi9y6aceed/)）

每次请教顾问，它都会读完整段对话。

这部分用量会计入你的套餐限额，叠加在主模型的用量之上。Fable 顾问则可能改为计到用量额度（usage credits）上。

**Adex77**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smk46oiwogy/)）

这不管用！它还是在消耗你的 Fable 周限额。

**Electronic_Start_694**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smn3jgsrg0x/)）

技术上可能说得不对，但我可以说，在获准想怎么用 Fable 就怎么用之后，如果你实际上是这样用的，你会没事的。

真正浪费 token 的是把它当执行者用。

**Lyuseefur**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19snkpvi7cxyd/)）

按 Claude 文档，顾问用的是 API。

**Inside_Ad8867**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sp1a2rmkh5u/)）

你让 Fable 当顾问的提示是什么？我该怎么开始用这个选项？

**DevelopmentSudden461**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sln9nyohxwk/)）

白痴……

**Expensive-Editor8851**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slkmzsuxhph/)）

有意思，我没法把 Fable 5.2 设成顾问，只能选 5.1。🤨

**Different-Society126**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slxfrvgjmqp/)）

真是个蠢货。他们现在要把它修掉了。

## 三、paddo.dev 实测（2026-11-16）

Fable 用完了，顾问却没有：Claude Code 的 Fable 顾问与 Code Mode 实测

paddo.dev · 2026-11-16
https://paddo.dev/blog/fable-ran-out-advisor-didnt/

这周我有三个账号的 Fable 都用完了。Fable 是我想用来干难活的模型，它有自己单独的周用量表。

然后这条技巧火了：

> 提示：把 Fable 当顾问用，不会动你的 Fable 周限额
> — @akshdeeps_001 在 X 上

排在最前的回复说：「不对，它是从你的周额度里扣的。」没人贴数字。所以我测了一下。

### 顾问是什么

顾问是 Claude Code 的一个实验性功能。你的主模型负责干活。在关键时刻，比如它确定计划之前、某个错误反复出现的时候，或者它宣布任务完成之前，它会向一个更强的模型征求意见。

顾问每次调用都会读整段对话，不走缓存。所以每次调用在 token 上都很贵。问题在于花的是谁的 token。

### 测试

测试 1：一个 Fable 已用 100% 的账号。
 额外用量是关着的，所以什么都没法计费。我用 `--advisor fable` 跑 Opus 5.5，强制触发一次顾问调用。它成功了。API 记录显示 `claude-fable-5-2`，41,571 个输入 token。

测试 2：一个新账号，看量表会不会动。

之前：
 Fable 周用量 6%。

花掉的：
 在 21.8 万 token 的上下文上做了 10 次 Fable 顾问调用。218 万个未命中缓存的输入 token，6.7 万输出。

之后：
 Fable 周用量 6%。

对照：
 一小时前，直接使用 Fable 让同一个量表从 3% 动到了 6%。那是 400 万 token，大部分命中缓存，所以成本和顾问那次花费差不多。

所以顾问那笔花费本该让量表动大约 3 个点。它动了 0。

### 怎么用

把 Opus 设为主模型，Fable 设为顾问：

`/advisor fable`

这会把 `advisorModel` 存进你的用户设置。Opus 跑日常轮次。Fable 检查计划和收尾。

这条技巧说的是 Fable 那块表，不是你的全部预算。文档是这么写的：

> 订阅套餐：顾问用量计入你套餐的用量限额
> — Claude Code 文档，advisor tool

不是免费，只是换了一块表

顾问仍然要花你的钱。可以认为它消耗的是全模型周限额，而且每次调用都重读整段对话。你换来的是：Fable 那块表到 100% 之后，难的决定仍然交给 Fable。

### 另一个杠杆：Code Mode

Claude Code 2.1.325 还带了 Code Mode，默认关闭。模型每一轮不再一次只调一个工具，而是写一段 JavaScript 一次发起多次调用，然后只返回它需要读的内容。

一年前我自己做过一个粗糙版本：把 MCP 工具当代码 API 用，省了 96% 的上下文。现在它是内置功能了。

我在一个有 297 篇文章的仓库上跑了四个任务，每个任务分别开关 Code Mode 各跑一次。Opus 5.5，顾问关闭。每个答案都正确，两种模式下的编辑也完全一样。

| 任务 | 调用次数（开 / 关） | 输入 token（开 / 关） |
| --- | --- | --- |
| 找出 297 篇文章里的坏链接 | 3 / 6 | 11.4 万 / 39.3 万 |
| 删除未使用的 import | 3 / 6 | 11.4 万 / 33.8 万 |
| 按外链数排前 5 的文章 | 2 / 2 | 7.5 万 / 10.9 万 |
| 从一个文件里读一个日期 | 2 / 2 | 7.5 万 / 10.9 万 |

多步骤工作省得最多。
 找坏链接那个任务用两段脚本做了大约 600 次工具调用。输入 token 最多能少到三分之一。

哪怕只查一行也能省大约 30%。
 Code Mode 的起始上下文是 3.7 万 token，而不是 5.4 万。

速度差不多。
 时间花在模型上，不在工具调用上。

### Code Mode 的代价

不支持 Chrome、计算机使用和 Remote Control。

不支持 `-p`。
 它只在交互式终端里生效。我的无头基准脚本用不了它。

不支持智能体团队。
 开着团队时它不会启动。

会话被锁定在它上面。
 一个 Code Mode 会话只能在 Code Mode 开启时恢复。

在设置的 `env` 里加上 `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` 打开它。

### 结论

Fable 用完之后，你还有两个杠杆。Code Mode 能把每个 token 榨得更干。Fable 顾问能让你在量表说不行之后，仍然把难的决定交给 Fable。

两个都打开。

原文：https://paddo.dev/blog/fable-ran-out-advisor-didnt/

### 页面分享摘要

这周我有三个账号的 Fable 都用完了。
然后一条技巧火了：把 Fable 当顾问用，不会动你的 Fable 周限额。有条回复说这是错的。所以我测了一下。

在一个 Fable 用到 100% 的账号上，Fable 顾问仍然能用。在一个新账号上，10 次顾问调用花掉了 220 万 Fable token。Fable 量表停在 6%。一小时前，差不多等量的 Fable 直接使用让它动了 3 个点。

所以这条技巧成立：把 Opus 设为主模型，Fable 设为顾问。

另一个新杠杆是 Code Mode，Claude 写 JavaScript 来一次发起多次工具调用。在我的基准里它少用了 30% 到 70% 的输入 token，答案相同。
