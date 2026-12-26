Anthropic 刚开源了一个 /claude-api 的 skill，内置到了 Claude Code。

这个 Skill 的使用场景是帮你优化 Claude API 调用的，针对 Agent 开发或者基于 Claude API 开发，如果你只是 Claude Code 用户，那么不需要管，或者你不是用的 Claude 模型，那效果估计要差一点，但也会有效果。

使用方法很简单，在 Claude Code 里输入 /claude-api 加子命令，就能触发对应的诊断或迁移流程。

它的代码在 GitHub 上公开：https://t.co/C8BfqwkWrA

这个 skill 本身不是一个独立工具，而是一组结构化的参考文档和工作流指令。当 Claude Code 检测到你的项目里 import 了 Anthropic SDK，或者你主动输入 /claude-api，它就会把对应语言（Python、TypeScript、Java、Go、Ruby、C#、PHP 或 cURL）的 API 文档加载到上下文里，让 Claude 在帮你写代码时有准确的 API 知识可用。

支持 8 种语言，覆盖两个开发面：Messages API（常规的请求、流式输出、工具调用、批量处理、提示词缓存等）和 Managed Agents（Anthropic 托管的有状态 Agent，带沙箱环境）。

三个主要的子命令

/claude-api cost-optimize

分析你项目的实际 API 使用情况，按优先级排列省钱建议。它不是给你一份通用清单，而是看你具体的用量模式，逐项提出修改方案，你可以逐条批准或跳过。检查的项目包括缓存配置、Token 冗余、批量处理机会、effort 级别和模型选择。

/claude-api prompt-audit

扫描项目里的提示词和 skill 文件，找出针对当前模型来说已经过时或有问题的写法。比如过度验证（让模型反复确认自己的输出）、多余的强调语句、过时的 few-shot 示例、自相矛盾的规则。产出两样东西：一份审计报告（标出具体文件、行号和问题模式），以及一个修改建议的 diff。

/claude-api migrate

帮你把现有的 Claude API 代码迁移到更新的模型。它会先确认范围（哪些文件需要改），再逐个文件分类，然后按目标模型的 breaking changes 列表逐项处理。比如从 Fable 5 迁移到 Fable 5.1，或从 Opus 4.6 升级到 4.8，涉及的参数变化、废弃字段、新的默认行为，都会在这个流程里覆盖到。

这些命令在 Fable 5.1 发布的背景下尤其有用。Fable 5.1 的提示词缓存价格降了 75%，但你得先确认自己的缓存配置没有问题才能真正省到钱。cost-optimize 就是干这个的。同样，Fable 5.1 在低 effort 下就能达到上一代高 effort 的水平，但如果你的提示词里还塞着大量为旧模型写的验证指令和脚手架，实际效果就打折扣。prompt-audit 帮你清理这些。

除了这三个，还有一个 /claude-api managed-agents-onboard，用于从零搭建一个 Managed Agent，走一个交互式的引导流程。

如果你需要做 Claude 模型 API 的优化，值得试试。

---

附加（翻译自原推）：常见提示词“反模式” (anti-patterns)：

1. 流于形式的“验证仪式” (Verification rituals)。 

诸如“仔细检查你的工作”或“在回答前核对两次”这类指令，往往会被前沿模型从字面上死板理解。这不仅没必要，还会白白浪费你的 tokens。

2. 用力过猛的强调与“详尽感” (Thoroughness and emphasis boosters)。 

“尽可能详尽”、“关键注意：你必须永远……”这类强调语，在指导前沿模型时，反而会导致模型变得异常啰嗦，甚至去执行大量不必要的工具调用。

3. 强制性的流程与“草稿本”脚手架 (Mandatory procedures and scratchpad scaffolds)。 

强制性的固定步骤（比如“在草稿本 (scratchpad) 中一步步思考”）或者思维模板，对于前沿模型来说完全是多此一举。这些人为强加的“脚手架”会与模型原生的推理能力重叠，从而白白消耗掉不必要的词元。

4. 过时的示例 (Stale examples)。 

有些少样本示例 (few-shot examples)（注释：在提示词中提供少量示范例子，以便让模型模仿学习的一种常见技巧） 往往是针对老一代模型常犯的错误来设计的。如果拿这些去教前沿模型，反而会让它在原本很简单、根本不需要复杂思考的任务上，刻意模仿出冗长的推理链条。

5. 自相矛盾的规则 (Contradictory rules)。 

前沿模型在遵循指令方面非常听话。如果你给出的指令本身存在矛盾（例如同时规定“始终在政策范围内退款”和“未经上报绝不退款”），模型会非常实在地去执行这些冲突的规则，最终导致整体表现大打折扣。

6. 过时的配置 (Dated configuration)。 为老一代 Claude 编写的设置（例如手动设置思考预算 (thinking budgets)），在配合新一代模型使用时，可能会直接被 Claude 平台拒绝访问。

随着时间的推移，这些反模式会在你的提示词中不断累积。当你将大语言模型升级到最新版本时，它们就会在暗中悄悄拖累整体性能。这背后的一个常见原因是：前沿模型太擅长遵循指令了，以至于这些糟糕的规则反而会误导它们，让它们把精力花在毫无意义的地方，花费不必要的 Token。

举个真实案例：在一个内部的客户服务基准测试 (benchmark) 中，测试了从 Opus 4.8 升级到 Opus 5 的情况。结果发现，在使用 Opus 5（以及像 Fable 5.1 这样的其他前沿模型）时，那些所谓的“验证仪式”（比如“核对两次”）会让模型重复劳动，浪费大量的 Token。而那些“强调增强语”（比如“尽可能详尽”）则会触发几十次完全没必要的系统搜索。

执行提示词审计 (prompt audits) 可以显著提升大语言模型的性能并降低成本。

---

## 外链预览卡

[skills/skills/claude-api/SKILL.md at main · anthropics/skills](https://t.co/C8BfqwkWrA)

Public repository for Agent Skills. Contribute to anthropics/skills development by creating an account on GitHub.

![主帖末尾的 GitHub 预览卡](images/dotey.jpg)

**原图转写**

anthropics/skills · Public repository for Agent Skills · 19 Contributors · 485 Issues · 147 Discussions · 206k Stars · 24k Forks · AI (logo)

**图中文字中译**

anthropics/skills：Agent Skills 的公开仓库。19 位贡献者，485 个议题，147 条讨论，206k 个星标，24k 个派生仓库。AI 为图标。

## 主帖引用：[RLanceMartin](https://x.com/RLanceMartin/status/2095170001175199771)

i recently added this command to the claude-api skill. run it in Claude Code to fix common prompting "anti-patterns" that can hobble frontier models:

/claude-api prompt-audit
 
patterns include: 

1/Verification rituals. Instructions like "double-check your work” or "verify twice before responding” are often taken literally by frontier models and can waste tokens.

2/ Thoroughness and emphasis boosters. "Be maximally thorough," "CRITICAL: YOU MUST ALWAYS…" can lead to verbosity and extra tool calls when working with frontier models.

3/ Mandatory procedures and scratchpad scaffolds. Fixed step processes (e.g., "think step by step in a scratchpad") or reasoning templates are rituals that frontier models don't need. This scaffolding can stack on top of native reasoning and use unnecessary tokens.

4/ Stale examples. Few-shot examples tuned to an older model's failure modes can teach a frontier model to imitate long reasoning chains on requests that don't need them.

5/ Contradictory rules. Frontier models are better at instruction following. Contradictory instructions ("always refund within policy" vs. "never issue refunds without escalation") can be followed more literally by frontier models, resulting in degraded performance.

6/ Dated configuration. Settings written for an older Claude generation (e.g., manual thinking budgets) can be rejected by the Claude Platform with newer models.

these patterns accumulate in prompts over time, and can quietly degrade performance when upgrading to newer models. a common reason is the frontier models are better at instruction following, so these anti-patterns steer them to spend unnecessary tokens. 

example: i tested a migration from Opus 4.8 to Opus 5 on an internal customer support benchmark. with Opus 5 (and other frontier models like Fable 5.1), verification rituals ("verify twice") use unnecessary tokens by duplicating work. emphasis boosters ("be maximally thorough") become dozens of unneeded searches.

applying prompt audits can improve performance and reduce cost (as shown in example attached and will be sharing a full write-up soon). 

also, the skill is also open source and some of this guidance likely applies generally across frontier models
https://t.co/4rv1lfiDiz

https://t.co/iLbvKfnTH3

![Lance Martin 引帖末尾的客服测试结果](images/quote.jpg)

**原图转写**

Legacy prompt (written for Opus 4.8) → /claude-api prompt-audit → Audited prompt

accuracy: 85%, 90%, 95%, 100% · cost per ticket: 2.0¢, 2.5¢, 3.0¢, 3.5¢, 4.0¢

Opus 4.8 legacy: 2.52¢ · 89.4% → model upgrade → Opus 5 unaudited: 3.43¢ · 91.7% → audit step: +5.3 pts, −0.49¢ → Opus 5 audited: 2.93¢ · 97.0%

**图中文字中译**

为 Opus 4.8 写的旧提示词 → /claude-api prompt-audit → 审查后的提示词。纵轴为准确率，刻度为 85%、90%、95%、100%。横轴为每张工单的成本，刻度为 2.0、2.5、3.0、3.5、4.0 美分。

Opus 4.8 沿用旧提示词：2.52 美分，89.4%。升级到 Opus 5，未经审查：3.43 美分，91.7%。审查提示词后：2.93 美分，97.0%。图中标注审查这一步使准确率提高 5.3 个百分点，成本降低 0.49 美分。

### 引帖中译

我最近给 claude-api 这个技能加了一条命令。在 Claude Code 里运行它，可以修正常见的提示词「反模式」，这些写法会妨碍前沿模型发挥作用：

/claude-api prompt-audit

常见的写法有：

1. 例行公事的检查。前沿模型常会按字面执行「再检查一遍你的工作」「回答前核实两次」之类的指令，这可能白白消耗词元。

2. 过分强调详尽程度或语气。「尽可能详尽」「关键要求：你必须始终……」可能让前沿模型回答得很啰嗦，还会额外调用工具。

3. 强制流程和草稿模板。前沿模型用不着按固定步骤走一遍（例如「在草稿本里一步一步思考」），也用不着套推理模板。这些要求可能和模型本身的推理过程重复，消耗不必要的词元。

4. 过时的示例。为纠正老模型常犯的错误而特意挑的几个例子，可能教会前沿模型在用不着长篇推理的请求上也照着推理一大串。

5. 互相矛盾的规则。前沿模型更善于遵循指令。碰到「只要符合政策就一律退款」和「没有上报就绝不能退款」这样的冲突，它们可能更严格地照字面执行，结果反倒变差。

6. 过时的配置。换用较新的模型时，Claude 平台可能会拒绝为上一代 Claude 写的设置，例如手动指定思考预算。

这些写法会在提示词里越积越多。升级到较新的模型时，它们可能悄悄拖累表现。一个常见原因是前沿模型更听话，这些不良写法就会引导模型花掉本可以省下的词元。

举个例子：我在内部的一组客服基准测试上试了从 Opus 4.8 迁移到 Opus 5。用 Opus 5（以及 Fable 5.1 等其他前沿模型）时，例行检查（「核实两次」）会让模型重复劳动，浪费词元。强调语（「尽可能详尽」）则变成了几十次没必要的搜索。

审查提示词可以改善表现、降低成本（见附图中的例子，我很快会分享完整的文章）。

另外，这个技能也开源了。其中一些建议很可能对各种前沿模型都适用。
https://t.co/4rv1lfiDiz

https://t.co/iLbvKfnTH3

## Lance Martin 引用：[petergyang](https://x.com/petergyang/status/2094987791566622971)

If you're trying out Fable 5.1 I highly recommend running:

/claude-api prompt-audit

on your skills. It finds a bunch of redundancies and rules to remove for the latest models.

Running it for all my skills now.

### 引帖中译

如果你正在试用 Fable 5.1，我强烈建议你对自己的技能运行这条命令：

/claude-api prompt-audit

它能找出不少重复的内容，还有一些换用最新模型后可以删掉的规则。

我现在正给自己所有的技能都跑一遍。
