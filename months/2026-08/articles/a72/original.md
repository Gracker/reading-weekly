# Gemini Robotics 2：把机器人“大脑”拆成三层 Agent 执行栈

## 执行摘要

- 本次产出：`/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-03-调研-GeminiRobotics2三层Agent分层.md`
- 配套放大稿：[[Content/Adapted/2026-08-03-X长帖-GeminiRobotics2三层Agent分层]]
- 来源种子：[[Hermes 定时任务/X-每日简报/2026-07-30-X-seeds_Luna降价-GeminiRobotics2-Cursor云Agent]] 第 3 条
- 关键发现：Gemini Robotics 2 不是单模型叙事，官方明确拆成 VLA、ER 2、On-Device 2；ER 2 已可通过 Gemini API / AI Studio 使用，VLA 与 On-Device 2 仍面向 early-access / Trusted Tester。
- 主要 takeaway：这条信号最适合写成「物理 Agent 的三层执行栈」，映射到软件 Agent 的 planner、tool runtime、local executor；不要写成机器人已经全能。


## 来源信号

- X Brief：[[Hermes 定时任务/X-每日简报/2026-07-30-X-Hot-Brief_Luna降价-GeminiRobotics2-Cursor云Agent]]
- X Seeds：[[Hermes 定时任务/X-每日简报/2026-07-30-X-seeds_Luna降价-GeminiRobotics2-Cursor云Agent]]
- 官方总览：DeepMind blog《Gemini Robotics 2 brings whole body intelligence to robots》，2026-07-30，Carolina Parada
- 官方 ER 2 开发者文：Google blog《Introducing Gemini Robotics ER 2》，2026-07-30，Steven Hansen / Peng Xu
- Model Card：Gemini Robotics ER 2、Gemini Robotics On-Device 2
- X 信号：@GoogleDeepMind `2082844162928381956`；@GoogleAI `2082844740446253125`
- 本轮 opencli 工作目录：`/tmp/gracker-evening-2026-08-03/`

## 1. 先把官方结构钉住

DeepMind 这次发布的关键不在“一个脑控制所有机器人”这句宣传，而在官方把系统拆成了三类模型：

| 层 | 官方对象 | 输入 / 输出 | 可用状态 | 对软件 Agent 的映射 |
|---|---|---|---|---|
| 高层推理 | Gemini Robotics ER 2 | 文本、图像、视频、音频；输出文本、计划、tool call | Google AI Studio / Gemini API 可用；Enterprise Agent Platform 私测 | planner / orchestrator：观察状态、拆步骤、调工具、判断是否完成 |
| 动作执行 | Gemini Robotics 2 VLA | 视觉 + 语言到 motor control | early-access partners | executor：把意图转成动作序列 |
| 本地执行 | Gemini Robotics On-Device 2 | 文本、图像、proprioception；输出机器人动作数值 | Trusted Tester | local runtime：低延迟、离线、贴近硬件约束 |

这张表是写内容时最稳的骨架。官方数字也支持这个拆法：ER 2 的 model card 写明它基于 Gemini 3.5 Flash，支持最高 128K 上下文和 64K 输出；On-Device 2 的 model card 写明它基于 on-device Gemma 模型，输出是机器人动作数值，只给 Trusted Tester。

短结论：它更像一个 Agent 系统，而不是一个单体模型。

## 2. ER 2 的价值是“进度理解”，不是只会规划

GoogleAI 的 X 长帖把 ER 2 的职责写得很直：观察环境、推理动作、协调 VLA、跟踪进度直到任务完成。开发者文补了两组硬指标：

- progress classification：把视频帧分到 0-20%、20-40%、40-60%、60-80%、80-100% 五档，ER 2 达到 57.4% accuracy。
- moment finding：定位关键事件发生的准确视频帧，ER 2 达到 91.3% accuracy，平均时间距离 0.96 秒；官方还说它以更低计算成本达到 4 倍执行速度。

这两个指标比“机器人会走路”更适合写给 Agent 读者。软件 Agent 也缺同一件事：它不是不会生成下一步，而是经常不知道“上一步到底完成到哪了”。

对照到 coding agent：

- progress classification 对应任务进度估计：测试跑到哪、PR review 剩几项、环境准备是否卡住。
- moment finding 对应关键事件定位：哪次构建开始失败、哪次权限变更引入风险、哪一步工具调用后状态变脏。
- self-correct 对应 retry / rollback：不是重新跑全流程，而是知道从哪一步恢复。

写作时可以用一句话压住：**长任务 Agent 的难点不是“想出下一步”，而是连续判断上一小步是否真的生效。**

## 3. VLA 是动作脑，On-Device 是低延迟执行面

Gemini Robotics 2 VLA 负责把视觉和语言输入转成 motor control。官方展示的能力覆盖 Apollo 2 humanoid、Franka Duo、不同手型与 gripper。总览 blog 给了任务成功率切片：

| 任务组 | 平台 / 手型 | 官方展示数字 |
|---|---|---|
| whole-body manipulation | Apollo 2 + Inspire hands | 桌面拾取 68.4%，地面拾取 45.7%，层架拾取 76.3% |
| multi-finger dexterity | Apollo 2 + SharpaWave hands | 拧灯泡 36%，拧开灯泡 92%，系垃圾袋 44%，簸箕 32%，Ziplock 40% |
| gripper dexterity | Franka Duo | pick/place 74.2%，tool kitting 78.9%，精密插入 89.6% |

这些数字最有用的地方是“能力不均匀”。同一个系统能把“拧开灯泡”做到 92%，但“拧灯泡”只有 36%。这能直接防止文章滑成 demo 幻觉。

On-Device 2 则回答另一类问题：没有网络、不能接受远端延迟、或硬件差异很大时怎么办。官方总览写到：On-Device 2 能在几小时数据、通常少于 200 个样本下适配新的 bi-arm robot embodiment。Model Card 也写得更保守：它适合 standing bi-arm manipulation，对 mobile platforms 或 whole-body control 的风险不在当前范围内。

这就是边界。On-Device 2 可以作为 Android / 端侧 AI 的类比材料，但不能直接写成“手机上也能跑同级机器人大脑”。

## 4. 和软件 Agent 的三层对照

更适合 Gracker 读者的表达不是机器人新闻，而是执行栈对照：

```text
软件 Agent：
  planner / manager  -> tool runtime / executor -> local sandbox / device

Gemini Robotics 2：
  ER 2               -> VLA                -> On-Device 2 / low-level controllers
```

对应关系：

- ER 2 处理语义、空间、时间、任务状态和 tool orchestration；软件 Agent 里这是主 agent / planner 的工作。
- VLA 把高层意图变成动作；软件 Agent 里这是工具执行、代码修改、浏览器操作、shell 命令。
- On-Device 2 处理贴近硬件的低延迟执行；软件 Agent 里对应本地 sandbox、设备端 runtime、离线策略。
- low-level controllers 仍要做碰撞规避、平衡、力控和功能安全；软件 Agent 里对应权限、回滚、测试、安全扫描。

这套对照的好处是把“机器人很酷”改成“Agent 系统为什么必须分层”。不同层的失败模式不同：planner 误判任务、executor 动作不稳、本地执行超时或过热、安全层拒绝动作。混在一起讨论只会得到空泛结论。

## 5. Android + AI 的可迁移点

这条信号对 Android 方向的价值不在复现机器人，而在端侧执行面怎么定义：

1. **低延迟不是体验词，是安全词**  
   机器人任务里，ER 2 接 Gemini Live API 是为了降低“停下来思考”的断裂。Android 上做端侧 Agent，也要区分 UI 响应延迟、工具调用延迟、模型推理延迟和系统调度延迟。

2. **端侧适配要写样本口径**  
   官方给 On-Device 2 的说法是几小时、少于 200 examples、bi-arm embodiment。迁移到手机时，也要写清：机型、SoC、传感器、权限、后台限制、热状态，而不是只写“端侧可行”。

3. **安全不只靠大模型拒答**  
   On-Device model card 明确建议分层安全：ER 负责高层语义安全，低层控制器负责碰撞规避、平衡、力控，硬件层还要功能安全。Android Agent 也类似：模型判断高风险动作，系统权限与 sandbox 才是最后一道门。

4. **进度识别可以成为 Agent 评测项**  
   coding agent 评测常盯最终 PR 是否通过。ER 2 的 progress classification / moment finding 提醒：应该评测 agent 能否识别“任务刚完成 40%”“失败点发生在第几步”。这比单看最终答案更接近长任务。

## 6. 可以放大的内容角度

### X 长帖

标题建议：`Gemini Robotics 2 最该看的不是机器人，是三层 Agent 栈`。

结构：
- 开头一句：这不是“一个脑控制所有机器人”，而是 ER 2 / VLA / On-Device 2 三层分工。
- 中段用表格对照软件 Agent。
- 重点讲 progress classification 和 moment finding。
- 结尾压边界：VLA/On-Device 仍是 early access，成功率分布不均匀。

### 公众号草稿

标题建议：`机器人也在分层：从 Gemini Robotics 2 看 Agent 执行栈`。

可分 5 节：
1. 官方三层结构
2. ER 2 为什么盯进度
3. VLA 与 On-Device 的职责
4. 软件 Agent 对照
5. Android 端侧可以借什么

### 信息图

适合画一张白板架构图：左侧软件 Agent，右侧 Gemini Robotics 2，中间连三条对应关系；底部放“不要漏掉边界”：API 可用状态、任务成功率不均匀、安全分层。

## 7. 待补动作

- [ ] 读 Gemini Robotics 2 Safety PDF，单独整理 ASIMOV-Agentic 的评测口径。
- [ ] 拉 Google robotics-samples 的 `gemini_robotics_er.ipynb`，只读 API 调用形态，不假装连真实机器人。
- [ ] 如果后续写 Android 端侧稿，补一张“端侧 Agent 延迟预算表”：模型、工具、UI、权限、热状态分别计时。

## 边界

- 本笔记基于官方 blog、model card 与 X 信号；没有调用 Gemini Robotics ER 2 API。
- 没有机器人硬件复现；所有成功率来自官方展示页面。
- On-Device 2 目前是 Trusted Tester，不能当作公开可部署模型写。
- 机器人三层与软件 Agent 是工程类比，不代表组件完全等价。

## opencli 使用记录

```text
opencli twitter search '"Gemini Robotics 2" OR "Gemini Robotics ER 2" OR "On-Device 2" since:2026-07-30' -f json --limit 10
opencli twitter thread 2082844162928381956 -f json --limit 20
opencli twitter thread 2082844740446253125 -f json --limit 20
opencli google search --trace retain-on-failure --window background --site-session ephemeral 'site:deepmind.google/blog Gemini Robotics 2 whole body intelligence robots' -f json --limit 5
opencli web read --url 'https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots/' --output /tmp/gracker-evening-2026-08-03/opencli-web --wait 5 -f json
opencli web read --url 'https://deepmind.google/blog/gemini-robotics-er-2-powering-robotics-with-video-understanding-task-orchestration-and-multi-robot-collaboration' --output /tmp/gracker-evening-2026-08-03/opencli-web --wait 5 -f json
opencli web read --url 'https://deepmind.google/models/model-cards/gemini-robotics-er-2/' --output /tmp/gracker-evening-2026-08-03/opencli-web --wait 5 -f json
opencli web read --url 'https://deepmind.google/models/model-cards/gemini-robotics-on-device-2/' --output /tmp/gracker-evening-2026-08-03/opencli-web --wait 5 -f json
```

Google search 前两次普通导航失败，已按 opencli 提示用 `--trace retain-on-failure` 重试成功；未使用 xurl。

## 四层质检

**L1 硬性规则**：通过。未使用禁用套话；具体数字均标来源与范围；Markdown 表格、代码块闭合。  
**L2 可读性**：通过。开头直接给结构判断；每节只处理一个问题；长表后接短结论。  
**L3 内容深度**：通过。核心判断由官方三层定义、model card、ER 2 指标和成功率切片支撑；边界清楚。  
**L4 活人感**：通过。写法是工程拆解和内容选题判断，没有新闻稿复述腔。  
**总评**：可进入放大稿；正式公众号前建议补 Safety PDF。
