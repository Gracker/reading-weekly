# 该用哪款 Claude 来做产品？Fable、Opus、Sonnet 还是 Haiku

选哪款 Claude、它们各花多少钱、以及怎么一起用。

- 作者：Addy Osmani（Member of Technical Staff）
- 发表：2026-11-09
- 原文：https://claude.dev/blog/which-claude-model-should-you-build-with/

当前 Claude 产品线有四款正式开放（generally available）模型：Claude Haiku 5.5、Claude Sonnet 5.5、Claude Opus 5.5 和 Claude Fable 5.2。Claude Mythos 5.2 是我们在网络安全和生命科学研究上最强的模型，通过验证项目提供。

如果你在 Claude Platform 上做产品，或在 Claude Code 里工作，可能会想日常任务该用哪款。这篇文章回答这个问题，以及该怎么看这些取舍。

[视频：同一张小巷照片，分别由 Claude Haiku 5.5、Sonnet 5.5、Opus 5.5 和 Fable 5.2 用代码渲染。每张图都是模型写的 Python 程序，再调用它自己写的绘图引擎，从第一层画到完成。演示：Lance Martin。](images/v1.mp4) —— 一张夜间窄巷照片，旁边是 Haiku 5.5、Sonnet 5.5、Opus 5.5 和 Fable 5.2 用代码画出的四版，从第一层叠到完成。

> 画面补译（编者）：左边是 Lance Martin 拍的夜巷。四款模型分别写出 Python 程序，调用各自编写的绘图引擎数千次。从底色、墙面、道路和店铺，到招牌、暗部和细节，最后一排展示成图。

## 先说结论

大多数工作应从 Opus 5.5 的默认推理投入档位（effort） `medium` 开始。

它成为 Claude Code 默认模型是有原因的。输入和输出 token 单价是 Fable 5.2 的一半，也是我们建议大多数编程和知识工作的起点。

然后：

- 往下调到 Sonnet 5.5：范围清楚的日常工作，比如修 bug、按规格说明 做功能。有清晰的规格说明 不等于该用 Sonnet。迁移或性能优化也可以有清晰的规格说明，难度仍可能需要 Opus 5.5；重大项目可能需要 Fable 5.2。
- 再往下调到 Haiku 5.5：最简单的高吞吐工作，如分类、路由、抽取。Haiku 5.5 也适合给更大模型做辅助工作的子智能体。
- 往上调到 Claude Fable 5.2：编程、金融和科学里最难的技术项目。Opus 5.5 在 `high` 仍不够时，或长时间无人值守运行时，也往上调。

换模型之前，先调 effort。它对成本和能力都是更细的旋钮。过了 `high`，再升一档 effort 的花费可能相当于换更大模型，所以要在自己的任务上两边都比。已经过了 `high`，就测上一档模型、用更低 effort。反过来，降一档 effort 也可能用更低费率拿到结果。

更高 effort 适合模型需要想更久、多调工具、或更认真自检。它也会加延迟。把 effort 调高，不会给模型它没有的知识或技能。要弥补这种差距，仍得换更大的模型。

## 按任务选起点

| 任务 | 起始模型 | 起始 effort | 原因 |
| --- | --- | --- | --- |
| 日常工程和调试。跨多个 PR 的功能工作 | Opus 5.5 | `medium`（默认），然后 `high` | 日常任务上成本和能力的平衡。 |
| 分类、路由、打标签，以及高吞吐抽取 | Haiku 5.5 | `medium`（默认） | 这一代里成本和延迟最低。 |
| 搜文件、读日志或做摘要的子智能体 | Haiku 5.5 或 Sonnet 5.5 | 该模型的默认档 | 错了容易看出来，判断仍由主模型做。 |
| 聊天和交互会话 | Sonnet 5.5（简单、量大的聊天可用 Haiku 5.5） | `low` 或 `medium` | Sonnet 5.5 快，尤其在 `low` 或 `medium`。 |
| 范围清楚的编程，如修 bug、功能迭代、按规格说明 干活 | Sonnet 5.5 | `medium`，更难的任务再 `high` | 范围清楚的任务它能扛，token 单价大约是 Opus 5.5 的一半。 |
| 日常文档、幻灯片和表格 | Sonnet 5.5 | `high`（默认；Claude Code 里是 `medium`） | 迭代快，对设计也敏感。复杂财务模型，或从大量材料整理出来的文档，从 Opus 5.5 开始。 |
| 反复跑的智能体任务，如调查、审查、起草 | Sonnet 5.5 | `medium` | 定义清楚、反复做的任务，很少需要更大模型。 |
| 操作计算机或频繁处理图像 | Opus 5.5 | `medium` | 智能体要反复查看大量截图和图像，连续执行很多步。Opus 5.5 就是为这类长任务设计的。 |
| 大重构和迁移、架构规划，以及带领许多子智能体 | Fable 5.2 | `medium`，然后 `high`（API 默认是 `high`） | 它是 Anthropic 在技术方向上最强的正式开放模型。 |
| 深度研究，以及科学或量化分析 | Fable 5.2 | `medium`，然后 `high`（API 默认是 `high`） | 它为编程、金融和科学里最难的技术项目而建。 |
| 还拿不准 | Opus 5.5 | `medium`（默认） | Claude Code 在 Pro、Max、Ultra、Team、Enterprise 和 Anthropic API 上默认用它，平台文档也把它写成起点。 |

## 四款模型并排看

| | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 | Fable 5.2 |
| --- | --- | --- | --- | --- |
| **面向** | 高吞吐、对成本敏感的任务 | 范围清楚的任务上，快速且够用的帮手 | 复杂编程和知识工作的日常主力 | 最具挑战性、最开放的技术工作 |
| **相对延迟** | 最快 | 快 | 中等 | 中等 |
| **输入 / 输出，每百万 token** | 提示不超过 100K token 时 $0.10 / $0.50，超过 100K 时 $0.50 / $2.50 | $2 / $10 | $4 / $20 | $8 / $40 |
| **缓存读取，每百万 token** | 不超过 100K 为 $0.01，超过 100K 为 $0.05 | $0.10 | $0.20 | $0.20 |
| **上下文窗口** | 1M token | 1M token | 1M token | 1M token |
| **最大输出** | 128K token | 128K token | 128K token | 128K token |
| **API 上的 thinking** | 自适应，默认开，可以关掉 | 自适应，默认开；`between_tools` 跳过开头的思考 | 自适应，始终开 | 自适应，始终开 |
| **API 默认 effort**（Claude Code 可能不同；`/effort status` 看你这边） | `medium` | `high`（Claude Code 里是 `medium`） | `medium` | `high`（Claude Code 里是 `medium`） |
| **Fast mode** | 无 | 无 | 有 | 有 |

价格是 Claude API 标价。基准结果见 [Fable 5.2 页面](https://www.anthropic.com/claude/fable)。

[视频：Claude Fable 5.2、Opus 5.5、Sonnet 5.5 和 Haiku 5.5 各自做同一个作品集站点，并排展示。演示：Addy Osmani。](images/v2.mp4) —— 四款模型做出的四个作品集站点，并排展示。

> 画面补译（编者）：四栏依次是 Fable 的 Lumen Atlas、Opus 的 Parcel & Co、Sonnet 的 Ostinato 和 Haiku 的 Almanac。页面滚动时，可以对照首页、作品、服务、项目流程和联系方式的排版。

## 取舍

选择更大的模型，通常意味着愿意多等一会儿，换取更强的能力。选模型时，主要得权衡以下几件事。

### 能力和「做完一件任务」的成本

一般来说，更大模型每 token 更贵、能力更强，但成本和能力的取舍在「单次任务」层面并不总成立。

更高的 token 单价，不等于更高的单次任务花费，也不等于更好的结果。我们在 [Spending your effort](https://claude.dev/blog/spending-your-effort/) 里写过：Anthropic 自己跑 Terminal-Bench 3.0，上一版 Fable 5.1 在 `max` 得 58.0%；Opus 5.5 在 `high` 得 58.9%，token 大约一半。

最难的工作上，价差可能缩小。FrontierCode 2.0 上，Fable 5.2 在 `high` 的分数和 Opus 5.5 在 `max` 大致持平（45.3% 对 45.5%），单次任务花费大约一半。所以在难任务上，把 Opus 5.5 往 `high` 以上拧之前，先测 Fable 5.2。日常工作仍从 Opus 5.5 的 `medium` 起步。基准见 [发布博文](https://www.anthropic.com/claude-fable-and-mythos-5-2)。

不过，Claude Platform 的 [成本和智力测量](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) 也写出了小模型的边界。它们通常适合高吞吐、输出可核对的工作，不太适合长智能体循环。

比较两款模型时，既要算典型任务的费用，也要算最难的任务要花多少钱，因为后者往往占了大头。在一项包含 20 道题的搜索基准测试中，光是两道题就占了总费用的 43%。

[视频：Fable 5.2 演示游戏引擎如何搭一个世界。它把同一个 3D 场景画成十六种样子，从线框和像素画到光线追踪，并为每种技法打标签。演示：Dan Fein。](images/v3.mp4) —— 湖边 3D 场景被重画成十六种渲染风格，从线框、像素画到光线追踪。

> 画面补译（编者）：游戏怎样画出一个世界？先把空间中的点连成三角形，填色时近处遮住远处。按朝向给每个面着色。像素画只用少量像素和颜色；增加细节则把三角形从数千个增加到数百万个，让明暗在面内平滑过渡。卡通渲染用分阶明暗和墨线。给形体贴图，只改光照也能模拟凹凸。从太阳的视角计算阴影，让受遮挡的角落更暗，从现有画面取样生成倒影。光线追踪从眼睛向每个像素发出射线，通往太阳的射线受阻就形成阴影，水面反射的射线用来找倒影。射线少时颗粒明显，增加射线后画面更干净。游戏可以混用三角形填充和光线追踪，还可以表现物体反射回来的光。成图后再加镜头模糊、辉光和调色。

### 延迟对准确度

更快的配置更早结束，也可能漏得更多。选模型和 effort 之前，先想清楚人能等多久。如果有人在线等回复，从 Sonnet 5.5 的 `low` 或 `medium` 开始。

下一代模型常常比上一代更快。Fable 5.2 生成输出最多比 Fable 5.1 快 30%。Sonnet 5.5 比 Sonnet 5 快 30%。

effort 档和延迟大致相关。要判断多出来的准确度值不值额外延迟。例如在 SWE-bench Pro 上，Opus 5.5 的 `medium` 大约低 2.5 分，花费大约是 `high` 的 70%。`low` 大约低 8 分，花费大约是三分之一。`xhigh` 大约高 1.4 分，花费大约是 `high` 的 2.5 倍。

往往给模型一条自检的路，比改 effort 更省钱，也少加延迟。模型对某项任务不够用时，按这个顺序：

1. 确认模型能核对自己的工作：测试、构建，或调用接口的脚本。
2. 把 effort 升一档。
3. 换上一档模型，从比你在小模型上用过的更低的 effort 开始。

如果结果能自动核对，就全部先跑低档，只把失败的再跑高档。同一份 SWE-bench Pro 子集上，Opus 5.5 用 `low`、失败再跑 `high`，大约通过 97% 的任务，每题大约 $0.17；全部 `high` 是 95.3%、每题 $0.29。

如果要同一款模型回得更快，可以花钱买速度，而不必放弃能力。Claude API 上，Opus 5.5 和 Fable 5.2 都提供 [fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode)，输出更快，收费也更高。

### 上下文对成本

这一代每款模型都是 1M token 上下文。大上下文能帮模型做完任务，但每一轮都要付钱，因为每一轮都会把上下文再送一遍。话虽如此，[长运行里大部分输入会按缓存读取计费](https://claude.com/blog/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)。

Opus 5.5 的缓存读取是每百万 token $0.20，Sonnet 5.5 是 $0.10。Fable 5.2 也是 $0.20，所以在大量命中缓存的长任务中，Fable 和 Opus 的差距落到未缓存输入和输出上，那里 Fable 每 token 贵一倍。

在 [What a task costs on Opus 5.5](https://claude.dev/blog/what-a-task-costs-on-opus-5-5/) 里，一轮缓存读取在 150K token 上下文大约 $0.03；20K 时大约 $0.004。

由此得出的一点是：主模型越大，就越要精简主模型的上下文。把贵模型的上下文留给决策，大段材料的阅读交给更便宜的子智能体。

Haiku 5.5 是唯一按提示长度分档计价的模型。提示不超过 100K token 走低档，超过 100K 走五倍费率。长提示那一档仍然是 Sonnet 5.5 单价的四分之一。所以 Haiku 5.5 在短提示上最划算，输入单价大约是 Sonnet 5.5 的二十分之一。

每次调用都需要长提示时，拿 Haiku 5.5 和 Sonnet 5.5 比「做完一件任务」的花费，别只看标价。

## 混用模型

[视频：一个项目，四款模型，各干一类活。Claude Fable 5.2 把在线商店从 JavaScript 迁到 TypeScript，Opus 5.5 做包月订阅。Sonnet 5.5 写产品页，Haiku 5.5 给顾客消息分类。Fable 5.2 的新代码进来后，Opus 5.5 才开始做功能。演示：Dan Fein。](images/v4.mp4) —— 四款模型同时搭一家线上咖啡店：Fable 5.2 把代码迁到 TypeScript，Opus 5.5 做订阅，Sonnet 5.5 写产品页，Haiku 5.5 给顾客消息分类。

> 画面补译（编者）：商店重新上线：三路先开工，Fable 迁移 19 个文件，Sonnet 写 24 个商品页，Haiku 把 480 条消息分给账单、配送、退货和紧急事务等团队。Opus 等新版代码交接后再做月订，测试栏最终显示 63/63。示例商品单买 16 美元，月订九折，14.40 美元。

### 在自然断点切换

提示缓存属于写出它的那款模型。在新模型上的第一轮，整段对话都要付缓存写入价。要把那一轮变小，在 Claude Code 里先跑 `/compact`，或开一个新会话、带一份短书面计划。在 API 上，用到目前为止的工作摘要打开新模型的对话，不要塞完整历史。

每个 thinking 块会记下产出它的模型，每款模型只读一部分其他模型的块。在 Claude API 和 Google Cloud 上的 Claude Models（Google managed）里，Opus 5.5 能读 Sonnet 5.5 和 Haiku 5.5 的 thinking 块。Sonnet 5.5 能读 Haiku 5.5 的。Fable 5.2 能读 Opus 5.5、Sonnet 5.5 和 Haiku 5.5 的。在 Claude API 上，Fable 5.1 能读 Opus 5.5 的。

往下一档切，会丢掉先前的推理，因为模型从不读比它更高一档的块。其他方向的切换也可能丢掉。新模型读不了先前模型的 thinking 块时，API 会丢掉这些块，请求仍会成功。新模型接着在没有那段推理的情况下干活。

[Preserved thinking](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking) 列出了每一种情况。从 Fable 5.2 切到任何其他正式开放模型，都会丢掉它的推理。

### 把子智能体放到更小的模型上

子智能体跑在自己的上下文窗口里，交回一份摘要。它的 token 按它所跑模型的费率计费。在 Claude Code 里，在子智能体定义里写 `model: haiku` 或 `model: sonnet`。环境变量 `CLAUDE_CODE_SUBAGENT_MODEL` 给没有指定模型的子智能体设默认。

把下面存成 `.claude/agents/log-reader.md`：

```markdown
---
name: log-reader
description: Reads test output and logs, and reports each failing case. Use after a test run.
tools: Read, Grep, Glob, Bash
model: haiku
---

Read the logs you're given. For each failure, report the file, the test name and the first error line. Don't edit any files.
```

> 示例说明（编者译）：测试后读取输出和日志，逐个报告失败用例的文件、测试名和第一行错误信息。不要编辑任何文件。

让小模型做「错了也容易看出来」的活，比如找文件、跑测试、读日志。代码修改和判断留在主模型。小模型读错一次搜索结果，主模型就会打开错误文件，并在那上面花 token。

[视频：用户请求显示一个图层，比如高程、骑行路线、雾或温度。Opus 5.5 规划工作，并行的 Haiku 5.5 子智能体在同一张地图上画各自的一块。温度是示意，雾也只画出大致效果，不代表天气预报。地图数据 © OpenStreetMap contributors；高程来自 USGS 3DEP lidar。演示：Lance Martin。](images/v5.mp4) —— 旧金山 Presidio 的地图。输入高程、骑行路线、雾和温度后，侧栏列出一组 Haiku 5.5 子智能体，各自把那一块画到地图上。

> 画面补译（编者）：先显示高程，再画骑行路线、雾和温度。侧栏显示各分区从思考到交回结果的过程。后半段请求变为「给我画出公园」：Opus 用约 9.6 秒交出 28 项计划，Haiku 最多同时画 12 项，完成数从 0 走到 28。画面为加速回放，计时包括排队和动画，不能据此比较模型速度。

当前版本的 Claude Code 里，内置 Explore 子智能体跑的是你这次会话的模型，而不再总是 Haiku。在 Claude API 上，那个模型上限是 Opus。要把探索保持便宜，自己定义一个名叫 `Explore`、`model: haiku` 的子智能体。可以用 `ANTHROPIC_DEFAULT_HAIKU_MODEL` 钉死 `haiku` 别名指向哪款。

在 Anthropic API 上，`haiku` 别名现在解析到 Haiku 5.5，需要 Claude Code v2.1.293 或更高。在 Amazon Bedrock、Google Cloud、Microsoft Foundry 和 AWS 上的 Claude Platform，它仍解析到 Haiku 4.5。细节见 Claude Code 的 [模型配置](https://code.claude.com/docs/en/model-config) 文档。

Claude Code 还有 `opusplan` 别名：在 plan mode 里用 Opus 做计划，然后用 Sonnet 执行。这会把代码修改放到 Sonnet 上。上面的建议方向相反：代码修改留在主模型，小模型只做「错了也容易看出来」的活。把 `opusplan` 做成默认之前，先在自己的任务上测。

### 遇到难题时请教顾问模型

[advisor 工具](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool)（beta）把更快、更便宜的执行模型和更强的顾问模型配在一起。执行模型跑任务，中途可以问顾问。大部分 token 按执行模型的费率计费。顾问只在它补上执行模型缺的能力、且执行模型真的来问时才帮忙；effort 低时，它问得更少。

可能划算的地方：大多数轮次都是常规动作的智能体工作。平台成本指南偏谨慎：顾问表里的四组配对，没有一组明显胜过「只有执行模型」；顾问只有在执行模型来问时才帮得上。先测执行模型的咨询率。再核对你的执行模型接受哪些顾问。例如 Sonnet 5.5 执行模型接受 Fable 5.2、Opus 5.5、Opus 5 和 Sonnet 5.5；Fable 5.2 执行模型只接受 Fable 5.2 或 Mythos 5.2。

帮助很小的地方：其中一组是 Opus 5.5 执行模型在 `high`，配 Fable 5.1 顾问，跑内部编程基准。得分 90.1%，每次尝试 $2.92。比单独的 Opus 5.5 `high` 高 1.7 分，花费约为原来的 2.1 倍。这个提升幅度接近重复测试时的随机波动，调高 effort 大概也能取得相近的提升。

### 把批量工作交给成本更低的执行智能体

前面说的子智能体负责辅助工作，主模型始终掌握任务的来龙去脉。这里要处理的工作量超过了单个上下文窗口的容量。由顶级模型牵头拆分任务，交给多个成本更低的执行智能体并行处理，最后汇总结果。在一项内部缺陷查找测试中，源代码约有 2200 万 token。由 Opus 5.5 牵头，最多同时调动 25 个 Sonnet 5.5 执行智能体，与单独使用默认 effort 的 Opus 5.5 相比，费用约低三分之一，得分大致相当。

在 Claude Platform 上，Claude Managed Agents 的 [多智能体编排](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) 给你一个协调智能体和一组执行智能体。一条依赖链，或本来就装得进一个上下文窗口的工作，跳过它。那种情况下，规划和合并的成本高过省下来的钱。[什么时候把子智能体折回主智能体循环](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop) 讨论什么时候一条智能体循环比一队子智能体更合适。

## 迁移前先核对兼容性

选模型主要是能力和成本问题，但你不能总是只改模型名、别的都不动。当前每款模型都支持工具使用和图像输入，但从一款迁到另一款之前，仍有差异要测。

- **Fable 5.2 把 preserved thinking 扩到每个 API 账号。** 如果 Fable 5.2 某个 thinking 块前面的任何东西变了，包括系统提示、工具或更早的消息，API 会用 400 拒绝请求，除非你选择丢掉受影响的 thinking。如果请求是经 Claude Code、Claude Agent SDK 或 Claude Managed Agents 组出来的，不用改。如果是你自己的代码在改历史，保持只追加，切换前先测。
- **Thinking。** Opus 5.5 和 Fable 5.2 始终开启思考，关掉 thinking 的请求会报错。Sonnet 5.5 默认开启思考，`between_tools` 把 thinking 限制在工具调用之间的空隙。Haiku 5.5 默认开启思考，在 `high` 及以下可以关掉。对所有这些模型，按 `type` 读内容块，因为响应可能以 thinking 块开头。
- **强制用工具。** Sonnet 5.5、Opus 5.5 和 Fable 5.2 上，`tool_choice` 为 `any` 或 `tool` 会返回 400。发送 `auto`，把工具标成 `strict: true`，并在提示里写清何时用它。
- **计算机使用。** Opus 5.5、Sonnet 5.5、Haiku 5.5 和 Fable 5.2 只通过 Claude API 和 Google Cloud 上 Claude Models（Google managed）的 `computer_toolset_20260801` 工具集支持计算机使用。
- **Haiku 4.5 到 Haiku 5.5。** 用 effort 档替换 `budget_tokens`；丢掉非默认的 `temperature`、`top_p` 和 `top_k`，否则返回 400。让 `messages` 以用户轮结束，因为用一条最终 assistant 轮让模型续写也会返回 400。
- **安全回退。** Opus 5.5、Sonnet 5.5 和 Fable 5.2 会跑安全分类器，最常标出网络安全和生物学内容。在 Claude Code 里，被标出的请求可能在更旧的模型上重跑，会话记录里会告诉你是哪一款。Fable 5.2 沿用 Fable 5.1 的回退模型。被标出的网络安全请求回退到 Opus 4.8，生物学请求回退到 Opus 5。

如果一个系统跑好几款模型，按其中最严的那款来组每一条请求：历史只追加，发送 `tool_choice: auto` 加 strict 工具，按 `type` 读内容块，提示和工具描述要写得足够准确，让最倾向于按字面意思理解的模型也能看懂。然后某一步可以上调或下调一档，而不改代码。路由规则很简单时，比如每类步骤固定一款模型，让代码选模型，别再问模型该选谁。

## 用自己的工作来测

上文提到的 SWE-bench Pro 和 Terminal-Bench 等公开成绩能帮你选个起点。做决定之前，再拿自己的任务测试候选模型。

1. 抽一批真实任务。给每一道写验收，比如测试通过、工单关闭，或正确的行数。
2. 每款候选模型跑两到三个 effort 档，各自独立会话，避免共享缓存。从每条响应的 `usage` 字段记下做完该任务的花费。
3. 把每种配置的得分和开销画在同一张图上。只有多模型方案优于图上每一种单模型配置，才保留它。
4. 正式切换前，先让胜出的方案在一小部分真实流量上做影子测试。

在 Claude Code 里做快速核对：用 `/model` 把待办里的一项任务在两款模型上各跑一遍，比较 `/usage` 报的数字。

## 延伸阅读

- [Building with Claude Sonnet 5.5](https://claude.dev/blog/building-with-claude-sonnet-5-5/)：什么时候选 Sonnet 而不是 Opus，以及定价、迁移和调参。
- [Getting the most out of Opus 5.5 in Claude and Claude Code](https://claude.dev/blog/getting-the-most-out-of-opus-5-5/)：给 Opus 5.5 写提示，以及怎么驾驭长运行。
- [What a task costs on Opus 5.5](https://claude.dev/blog/what-a-task-costs-on-opus-5-5/)：给 effort、选模型和子智能体定价。
- Claude 博客上的 [choosing the best Claude model for your use case](https://claude.com/blog/claude-models-explained-choosing-the-best-model-for-your-use-case) 和 [picking a model and effort level in Claude Code](https://claude.com/blog/claude-model-and-effort-level-in-claude-code) 写得更细。
- 文档见 [Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)、[Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)、[Effort](https://platform.claude.com/docs/en/build-with-claude/effort)，以及 Claude Code 的 [模型配置](https://code.claude.com/docs/en/model-config) 和 [子智能体](https://code.claude.com/docs/en/sub-agents)。
