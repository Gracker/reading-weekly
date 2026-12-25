# 用 Fable 5.2 当顾问绕开周限额的实测

本档由三部分组成，作者与原址各不相同：一是 @mylifcc 2026-11-23 的 X 帖及其回复（中文）；二是帖中所链的 r/ClaudeAI 讨论串（英文，u/KarmaEmperor 发帖，含评论区）；三是归档时一并存下的 paddo.dev 实测（英文，2026-11-16）。

## 一、X 帖：@mylifcc（2026-11-23 01:01 UTC）

https://x.com/mylifcc/status/2124669510430974129

重度刷 Claude Code 怕把 Fable 5.2 那点金贵的周限额（Weekly Quota）秒烧光的人，可以试试 r/ClaudeAI 上刚实测出来的卡位技巧：

日常主模型照常挂 Opus 5.5 干脏活累活，然后用 /advisor 把顾问模型设成 Fable 5.2。遇到真正卡壳的架构抉择或诡异 Bug 时，在提示词里点名让主模型去请教顾问（Consult the advisor regarding...）。

多位重度用户对表后台用量面板确认：通过 /advisor 间接触发的 Fable 5.2 推理，目前在统计上对 Fable 5.2 的周限额消耗是 0%。

唯一要注意的坑：别等当前会话上下文快塞满时再喊 Advisor，长上下文一把灌过去还是容易触发单次速率限制，在干净窗口里早点调最稳。

### 回复

[@nyxvoid92](https://x.com/nyxvoid92/status/2124711385972216160)（2026-11-23 03:47 UTC）：@mylifcc 我也很好奇為什麼是0

[@XT9493](https://x.com/XT9493/status/2124670436462170364)（2026-11-23 01:04 UTC）：@mylifcc 这招挺实用。额度不够用就换着来

[@mylifcc](https://x.com/mylifcc/status/2124669511496348155)（2026-11-23 01:01 UTC）：r/ClaudeAI 实测原帖与用量面板对比图：
https://t.co/DgJ5XNK6SC
（链接指向 https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/psa_using_fable_as_an_advisor_doesnt_touch_your/ ）

## 二、Reddit r/ClaudeAI 原帖与评论（英文）

原帖标题：PSA: Using Fable as an advisor doesn’t touch your Fable weekly limit
作者：u/KarmaEmperor
标签：Workaround
链接：https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/psa_using_fable_as_an_advisor_doesnt_touch_your/

![Fable weekly usage panel](images/reddit-op-usage-panel.png)

I use Opus 5.5 with Fable 5.2 as the advisor. It should work automatically but I tend to actually tell Claude to use the advisor when I want something researched. Works a treat and does not draw anything from my weekly Fable quota.

Happy weekend!

Edit:

Since too many feel the urge to just post what they think will happen, instead of actually trying what happens, I will give you one more little nudge to stop procrastination.

1. Setup `/advisor` in Claude, 10 seconds.

2. Write the prompt like this: `Consult the advisor regarding...` 30 seconds.

### Comments

**ClaudeAI-mod-bot**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slp76oqkcf5/)）— Wilson, lead ClaudeAI modbot

**TL;DR of the discussion generated automatically after 50 comments.**

So, the overwhelming consensus here is that **OP is likely wrong.** The community's main theory is that you're not seeing Fable usage simply because **Opus isn't actually calling the advisor.** The `/advisor` command doesn't force a consultation; the primary model only uses it if it thinks it's necessary. A few users confirmed it _does_ use their quota.

Also, a solid chunk of this thread is just people yelling at you for breaking the first rule of Free Quota Club: you don't talk about Free Quota Club. If it _was_ a bug, it's on Anthropic's radar now.

The _real_ PSA from this thread is that **advisor calls can be incredibly expensive.**

- They are always a cache miss.
- They send the _entire context_ to the advisor model, which can burn through your usage/credits fast.

The smarter play, according to some, is to use Fable as an orchestrator to manage cheaper sub-agents (like Sonnet or Haiku) for tasks, which is a much more cost-effective way to use your weekly quota.

**Melodic_Reality_646**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sljt0zbnisl/)）

And now it will.

↳ **Pretend_Weight5385**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smdj19i4tsy/)）

Yes...

We've been using it for over a month like this, thank you OP for ruining it for the rest of us by spilling the beans.

↳ **NoDilutionYT**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slltyedf6xw/)）

You know his homework came in on time.

**CarelessSafety7485**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slng5eldtyb/)）

Take this post down for your own good.

**Ouvolk**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slk03x32z8i/)）

what does "using fable as advisor" mean exactly?

↳ **brycesub**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slk4bbj0wyp/)）

`/advisor fable` is a feature that will allow an session to consult an advisor if it think it needs a second set of eyes or more intelligence for the task. You can have an Opus advisor for an Opus session, an Opus advisor for a Sonnet session, a Fable advisor for an Opus session, etc etc.

↳ **dumpsterfire_account**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllihy18xr4/)）

OP showing no usage just means opus didn’t consult fable, right?

　↳ **zekusmaximus**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllmkc20wdd/)）

　Could it be opus might just never have had to use the advisor in your case?

　↳ **Distinct-Parking-574**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sljuulyv2sh/)）

　yup I noticed that as well a few weeks ago.

↳ **RonHarrods**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllsz1undgi/)）

Does Advisor work well for anyone? Should I try it in teams? Opus orchedtrates and the sonnets work. Should fable advice the opus orchestrator. Or should the sonnets get an additional advisor

**ashjohnr**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slmoac306w4/)）

One you enable advisor, all agents and sub agents can call the advisor. They call the advisor on their own when they feel like it.

Be very careful using this, it can lead to massive usage drain. The advisor for each agent is given the full context of the agent calling it at input price, and it is not cached.

↳ **ParzivalXX**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slrmktac8v7/)）

I'm 80% sure it is reading from cache

　↳ **ashjohnr**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slscm53f9ph/)）

　It could be if it's the same model acting as the advisor. Like Opus 5.5 advising Opus 5.5.

　But I set up a custom session cost mod, and I noticed advisors don't do any cache writes. So, a cache read is technically not possible.

　　↳ **Objeckts**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slzjpm61mg5/)）

　　Caching only works within the same model. Fable can't use an Opus cache.

↳ **PsychoticDreemurr**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slm2du0drs2/)）

No, I've been experiencing this too. The advisor system is extremely unoptimized so using fable can easily give it millions of input tokens. Haven't seen a change in my weekly limit, though.

　↳ **Vas1le**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slu7csjxn1c/)）

　Delete this while you can

　↳ **MadCybertist**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slmxmgjvmch/)）

　It’s Fable free right now? Or 50% off?

↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sljzomwp3hf/)）

But, it still draws from weekly quota.
Also, every fable advisor call is a cache miss.
so if you are 500k context that's 4$ input cost.
Imo, just use fable as orchestrator
and just tell it to

use sub-agents /workflow to do the work, whatever makes it easy to break this work up.
Minimize work you do yourself outside of actually getting the data and orchestrating the subagents.

You will never run out of fable weekly with this and the fable will automatically use the best model sonnet opus haiku etc. for the work

edit: also add it in every prompt or in global claude.md to never use fable subagents

　↳ **Amarsir**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllm6ysl61t/)）

　Woah hang on ... are you saying /advisor always hands off the full context???

　_Edit:_ [Aaaaaahhhh!!!](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool#how-it-works)

　> The advisor runs under its own Anthropic-supplied system prompt and receives the executor’s full transcript as quoted context in its input. That transcript includes your system prompt, the tool definitions, the prior turns and tool results, and the text the executor has produced so far in this turn.

　　↳ **Comfortable-Gap7692**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sllznjlysip/)）

　　Yep I stopped using when I found out it does that.. it seems kinda dumb

　　↳ **Kautiontape**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slu4u69jlr7/)）

　　Receives like ... in context? Not like... "hey, here's the script if you'd like to grep it"? The latter would make sense, the former is absurd.

　　↳ **AbleWalrus3783**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19ssm245txwwz/)）

　　Insane. I thought it was only a special subagent where fable only received a question from main agent.

　↳ **Miykael13**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slodwdjf6jn/)）

　Do you have advice to use it as an orchestrator? I tried this, even asked it to only use Sonnet and Haiku subagents, and within 10 mins it used my weekly fable quota (I’m only on pro)

　　↳ **emilinem**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slpswck74dc/)）

　　I'm on pro too - use Fable to write a plan, including noting which steps of the plan are worth using which more expensive models and splitting the steps by design and implementation parts. Some of those steps may involve more planning sessions. I use beads but the plan itself might be enough if you give instructions to keep the plan/todo list up to date. Opus 5.5 is a great orchestator and Sonnet is a good implementor when it has a good plan to follow.

　　　↳ **Miykael13**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slqj87z3mxw/)）

　　　That’s a good idea, I’ll give that a shot!

　　↳ **rrrenz**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slprmhojzdu/)）

　　I use dynamic workflows. Try or at least check my “/interlock:ship”. Or maybe ask your agent to explain how it works.

　　[interlock](https://github.com/renzrollon/interlock)

　　　↳ **Miykael13**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slqiiy4u2ua/)）

　　　Thank you I’ll take a look!

　↳ **Distinct-Parking-574**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slmq6nlizmt/)）

　well damn... I tried to measure this about a month and came up empty. But I just asked Claude again and, yeah about 13 to 14% of my token cost is in advisor calls and no cache. this will take some restructuring for my work flow. Thanks for the info!!

　↳ **EchoSMP**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slo0mi6q7dx/)）

　Hey im interested in your comment regarding workflow, how to set it up?

　　↳ **daniel-sousa-me**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm16r15r74z/)）

　　I include this prompt in the beginning of every session through a hook (not on CLAUDE.md because that's passed on to the subagents)

```
# Delegating work to subagents

## Cost model

Haiku 5.5 can do 80% of what Opus does, but for the first 100k tokens it only costs 2%. Above 100k it's still only 10% of the Opus cost.

## Who does what

- The main session orchestrates: it plans, briefs, reads hand-backs, decides, and talks to me. It writes no code and does not search or read code to plan a brief — it briefs from what it knows and has an agent find the rest.
- Haiku does all implementation and every small chore: edits, tests, data lookups, log or screenshot reads, checking a run's state, mechanical review passes, and analysis of transcripts or outputs.
- Sonnet and Opus may be used for reviews and designs: judging other agents' work, and decisions that turn on rulings or history scattered across many files. It is also the escalation target when a Haiku review is unsure.
- Never use Fable as a subagent model.

## Sizing a Haiku task (the coordinator's job, never the agent's)

- Size each task to one coherent deliverable that should fit in about 100k tokens of the agent's context. This is a planning target for the coordinator. Agents are never told about it, or about any context or token budget. They just do their work.
- An agent always finishes its task, however far past 100k it goes. A replacement agent re-reads everything andcosts more than the overrun. Never kill an agent or split its work mid-task to save context.
- Each spawn pays the fixed start again, so related small items go to one agent rather than many tiny ones. Split only along real boundaries: separate files, or a dependency between steps.
- Parallel agents own disjoint files. Two agents never edit the same file at once. Dependent steps run one after another, each fed the previous agent's result.
- Pilot before fan-out: launch one or two of a batch, adapt the brief from what they report, then launch the rest.
- Deterministic plumbing that agents repeat every time,such as building test trees, running suites, pulling data or computing diffs, becomes a script that runs beforethe agent starts. The agent then reads one compact report and spends its calls on judgement.

## Writing the brief

A Haiku agent works best when it has very clear instructions and few decisions to make

Include boundaries in the brief:
  - which files it may touch
  - no kill, pkill or killall, ever
  - which git operations are allowed (usually none)
  - shared state such as databases and queues is read-only unless stated
  - scratch goes in its own directory

Some of it may seem oddly specific, but it's to prevent some recurring bad behaviours like the subagent accidentally killing its own shell
```

　　　　↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slvlk1d00yp/)）

　　　　Workflow is the dynamic workflow thing. It can only use it when you turn on ultra code or say workflow.

　↳ **CommercialComputer15**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm0ay9hzh0l/)）

　I do this and def run out of weekly lol. I’m on ultra and pay about 7.5-10k usd on top monthly

　　↳ **Old_Flounder_8640**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm278pa3wmb/)）

　　Why not multiple accounts?

　　　↳ **CommercialComputer15**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm97wlim7kx/)）

　　　I am running a continuous session

　　　　↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smank76bcgy/)）

　　　　That doesn’t matter you can just ask it to generate a handoff and have the 2nd account continue

　　　　　↳ **CommercialComputer15**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smbbvpw3isj/)）

　　　　　It runs on ultracode with workflows enabled so it already does that in a way. And the point is that this way it only needs me for like 20% of the time

　　　　　　↳ **hukkaberry**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smjlghrqzmq/)）

　　　　　　What exactly are you using it for?

　　　　　　　↳ **KewaiiGamer**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19snausq8elsx/)）

　　　　　　　bro has an apple logo you really think he cares? consumerism ftw

　　↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm15uufluqs/)）

　　I was talking about fable weekly. Also, get another ultra instead of paying api prices. You can use t3 code to easily switch.

　　　↳ **Alternative_Vast6333**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm4rvx3x6g5/)）

　　　Could you explain what you mean by t3 code? I use two accounts and it’s a big hassle using codex to sync the account session files, 2FA on login, etc.

　　　　↳ **Frequent-Goal4901**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smam49tswrl/)）

　　　　Just Google GitHub t3 code.

　　↳ **Finnnicus**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smfndcydmn9/)）

　　what are you building? thanks for subsidizing the rest of us I guess

　　↳ **JoanofArc0531**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smj5a3jrilc/)）

　　Insane you are paying that much each month.

　　　↳ **CommercialComputer15**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smjalidnmci/)）

　　　Well I earn more than what it costs

　　　　↳ **Character_Note3967**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smx7klihn8j/)）

　　　　Man id be your assistant. Dang thats wild

　　　　↳ **idkputwhatever**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19snq475w27dw/)）

　　　　What do you do with it?

**I_AmA_Zebra**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sll8tivdc6a/)）

How do you do this

**TwoLongEars**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slll3z4w929/)）

are you sure that the advisor is actually being used? /advisor doesn't automatically use the advisor if the other model reasons that it's unnecessary.

**xxparrotxx**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slju99pcc80/)）

It does mine. 😒

**kuddykid**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slt91asfgmd/)）

Opus tell Fable to advise and tell it not to consume usage

**NecessaryGlittering8**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smlkr6egush/)）

I got scammed, it still spent my quota

**Duckducklaugh**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slqtbx2mh2a/)）

First rule of free quota: you do not post about free quota.

**ForwardLoop**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slkbv4p0icg/)）

"Opus, make sure to consult the advisor on everything."

**LesbianVelociraptor**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slqi1eg9gwx/)）

Hate to break it to you, that means Opus is just ignoring you and not actually consulting the advisor model because you're at your Fable usage.

Fable at your usage limit as an advisor seems to silently degrade to Opus. Likely so you don't suddenly lose your Advisor in the middle of a task, but it should still give you a message letting you know that it is doing so.

Unless you forgot to check your configs and did not set the auto downgrading to "always ask", maybe? It doesn't only trigger on safeguards.

↳ **gpt872323**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slxnagftvxd/)）

This

**KarmaEmperor**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm38vur0a1s/)）

![Advising using Fable 5.2](images/reddit-op-rebuttal.png)

And to actually give you some more proof that the advisor actually is Fable. Do with this what you like, but it's a tip that works and does not drain your quota. Obviously you are using the advisor when you have not mega-maxxed out your context window.

**friedbeann**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slp1akpgr1f/)）

Delete this

**maverick_soul_143747**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slp43j8z1et/)）

I dont know why people can just keep quiet when something nice is there 😂😂

**mplaczek99**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slo9yqvxfxh/)）

Very cool, but you kinda fucked us. When you find a bug like this one where you get free compute. DONT TELL ANYONE!

**rhyys**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slomch1euap/)）

But can Haiku advise my fable?

**Melodic-Leather-5170**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slp639qzv1h/)）

what is an advisor? is that in the cli too?

**agonyou**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slrqk3qehgj/)）

Hey Google, How do I make fable an advisor?

**1LNS**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sls152xvxsw/)）

I turned off the advisor function because Sonnet subagents were calling for it on fetch and summarize tasks. If you ask it to print the system prompt for the advisor function, it’s ridiculously weighted towards calling the advisor for every task.

**ewalker101**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sls30x5d2ar/)）

I had to use my free reset today.

**Outrageous-Cycle-277**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sltyjmh2m74/)）

Resuming a prompt with Fable just used half my 5-hour session limit before starting anything. (well ~42%)

**ColdPumpkin9679**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slvli885cdf/)）

I've just lodged 5 bugs... The critical ones are I'm on an ultra plan and I have 5 hour limits randomly, my usage is much faster than it used to. It's more in line with pro usage limits, and all my stat's don't line up. E.g. I have a reset for fable usage my usage was 35% the reset said it will reset 16% of the weekly usage.

They have definitely broken something.... the AI chat bot says no resets are given by support staff etc there's no way for that to happen.

**Slight_Score2777**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slwqathjkyq/)）

What does using it as an advisor mean?

↳ **lewigao**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1ni6u3v1g/)）

you should google it though, I didn't do any research 😇

↳ **lewigao**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1mvr7fqao/)）

I'm assuming it's akin to the way a company calls in outside help through "consultants".

e.g. Fable gets called in for harder tasks and sent away once it's done. and the current model continues with its work.

　↳ **Same_Description_893**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slxhdfy1srp/)）

　Finally found someone as intelligent as me! ;)

↳ **gpt872323**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slxmkamd4h0/)）

Only to find out it was opus that was giving advice in disguise the AI missed coding that part fully in claude code.

**Individual-Advice215**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm0i24qay8y/)）

What I experimented is a prompt to Opus 5.5 to use FAble 5.2 as a helper when the complexity of the task requires it.

Pls. note: engineering and reasoning tasks. In a few words, Fable as an agent.

I noticed that it is qualitatively efficient, in lieu of delivering everything to Fable from the beginning.

Usage burns away fast when Fable the helper is summoned, though. I did not monitor the quantitative efficiency and do not know whether the mechanism is the same as the /advisor call,

**donicatrumpinsky**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm0zcb1tq05/)）

Only 7 hours old. You can still delete this.

**Ambitious-Shock-1347**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1a1ri07vl/)）

Pros and cons of using same model as advisor? (for instance an Opus session with an Opus advisor)

↳ **lewigao**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1idc3d9t1/)）

I don't see anything wrong --- capable model advising another (albeit, the same) capable model. The responsibilities are split up and thinking is deferred to the advisor. So neither model gets "overwhelmed". Another good thing is the token cost not getting bloated with just one "session" having to keep track of all the context and work together.

LLMs shouldn't suffer from the same vices/problems as human advisor-worker relationships suffer from, plus the worker model should be able to raise problems with the work (assuming the workflow allows for that).

As for negatives, I can't think of any atm. You could say I'm a shill 💔

**momomania_1**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm1a7i6crtw/)）

I have experienced this as well i tried to understand why and found out that the advisor feature is experimental and sometimes the advisor is opus 5.5 not fable sometimes it says fable but its opus sometimes it used fable and i could tell because the usage did drain but the feature itself is unstable

**MeNotSanta**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sm6ql4jtihw/)）

I stopped using advisor because it dumps your entire context verbatim to the advisor and it costs too much

**MbahSurip**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smi9y6aceed/)）

Each time the advisor is asked, it reads the full conversation.

That usage counts toward your plan limits, on top of the main model’s usage. A Fable advisor may bill to usage credits instead.

**Adex77**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smk46oiwogy/)）

This is not working! It's still using your weekly fable limit.

**Electronic_Start_694**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19smn3jgsrg0x/)）

Might be wrong technically but I can say after getting green lit to try and use fable as much as I want that if you functionally use it this way you’ll be fine.

It’s really using it as an executor that is a total waste of tokens.

**Lyuseefur**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19snkpvi7cxyd/)）

Advisor uses the api as per Claude docs

**Inside_Ad8867**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sp1a2rmkh5u/)）

What is ur prompt so that fable is the adivor how should a start this option

**DevelopmentSudden461**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19sln9nyohxwk/)）

Idiot….

**Expensive-Editor8851**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slkmzsuxhph/)）

funny thing, i cant use fable 5.2 as an advisor, only 5.1 🤨

**Different-Society126**（[链接](https://www.reddit.com/r/ClaudeAI/comments/1xvnq0t/comment/19slxfrvgjmqp/)）

Fucking idiot. They are going to fix it now

## 三、paddo.dev 实测（2026-11-16）

Fable Ran Out. The Advisor Didn't: Claude Code's Fable Advisor and Code Mode, Tested

paddo.dev · 16-NOV-26
https://paddo.dev/blog/fable-ran-out-advisor-didnt/

I ran out of Fable on three accounts this week. Fable is the model I want for the hard parts, and it has its own weekly meter.

Then this tip went viral:

> PSA: Using Fable as an advisor doesn't touch your Fable weekly limit
> — @akshdeeps_001 on X

The top reply said: “No, it’s deducted from your weekly.” Nobody posted numbers. So I tested it.

### What the Advisor Is

The advisor is an experimental Claude Code feature. Your main model does the work. At key moments, such as before it commits to a plan, when an error keeps coming back, or before it calls a task done, it asks a stronger model for advice.

The advisor reads the whole conversation on every call, with no cache. So each call is expensive in tokens. The question is whose tokens.

### The Test

Test 1: an account with Fable at 100% used.
 Extra usage was off, so nothing could bill. I ran Opus 5.5 with `--advisor fable` and forced one advisor call. It worked. The API record shows `claude-fable-5-2`, 41,571 input tokens.

Test 2: a fresh account, to see if the meter moves.

Before:
 Fable weekly at 6%.

The spend:
 ten Fable advisor calls on a 218K-token context. 2.18 million uncached input tokens, 67K output.

After:
 Fable weekly at 6%.

Calibration:
 an hour earlier, direct Fable use moved the same meter from 3% to 6%. That was 4 million tokens, mostly cached, so it cost about the same as the advisor spend.

So the advisor spend should have moved the meter about 3 points. It moved 0.

### How to Use It

Run Opus as your main model and set Fable as the advisor:

`/advisor fable`

That saves `advisorModel` to your user settings. Opus does the routine turns. Fable checks the plan and the finish.

The tip is about the Fable meter, not your whole budget. The docs say so:

> Subscription plans: advisor usage counts toward your plan’s usage limits
> — Claude Code docs, advisor tool

Not free, just a different meter

The advisor still costs you. Assume it draws on the all-models weekly limit, and each call re-reads the whole conversation. What you get is Fable on the hard decisions after the Fable meter hits 100%.

### The Other Lever: Code Mode

Claude Code 2.1.325 also ships Code Mode, off by default. Instead of one tool call per model turn, Claude writes JavaScript that makes many calls at once, then returns only what it needs to read.

I built a rough version of this a year ago: MCP tools as code APIs, for 96% less context. Now it is built in.

I ran four tasks on a 297-post repo, each with Code Mode on and off. Opus 5.5, advisor off. Every answer was correct, and the edits were identical in both modes.

| Task | Calls (on / off) | Input tokens (on / off) |
| --- | --- | --- |
| Find broken links in 297 posts | 3 / 6 | 114K / 393K |
| Remove unused imports | 3 / 6 | 114K / 338K |
| Top 5 posts by external links | 2 / 2 | 75K / 109K |
| Read one date from one file | 2 / 2 | 75K / 109K |

Multi-step work saves the most.
 The broken-links task made about 600 tool calls in two scripts. Up to 3x fewer input tokens.

Even a one-line lookup saves about 30%.
 Code Mode starts with a 37K-token context instead of 54K.

Speed was about the same.
 The time is in the model, not the tool calls.

### What Code Mode Costs You

No Chrome, computer use or Remote Control.

No `-p`.
 It works only in the interactive terminal. My headless bench scripts can’t use it.

No agent teams.
 It won’t start while they are on.

Sessions are locked to it.
 A Code Mode session resumes only with Code Mode on.

Turn it on with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` in your settings `env`.

### The Takeaway

When Fable runs out, you still have two levers. Code Mode stretches every token. The Fable advisor keeps Fable on the hard decisions after the meter says no.

Turn both on.

Read more: https://paddo.dev/blog/fable-ran-out-advisor-didnt/

### 页面分享摘要

I ran out of Fable on three accounts this week.
Then a tip went viral: using Fable as an advisor doesn't touch your Fable weekly limit. A reply said it was wrong. So I tested it.

On an account at 100% Fable, the Fable advisor still worked. On a fresh account, ten advisor calls spent 2.2 million Fable tokens. The Fable meter stayed at 6%. An hour earlier, a similar amount of direct Fable use moved it 3 points.

So the tip holds: run Opus as the main model and set Fable as the advisor.

The other new lever is Code Mode, where Claude writes JavaScript to make many tool calls at once. In my bench it used 30% to 70% fewer input tokens, with the same answers.
