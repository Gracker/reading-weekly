# 2026-01

这一期是 2026 年 1 月可以公开的成稿。两篇来源还不完整，没有放进来。一篇图里的细字没有读全，正文已收入。

## 1. 聊聊2026年Android开发会是什么样

作者结合近两年变化预测 2026 年 Android 趋势：端侧大模型与 Studio AI 助手、KMP 和 Flutter 跨平台、鸿蒙 NEXT 带来的双生态维护，以及隐私、性能与架构演进，并给出技术储备建议。
陆业聪 · 2026-01-01 · 技术文章
https://juejin.cn/post/7589903499599347766

## 2. How I use Obsidian

Steph Ango 介绍自己的 Obsidian 工作流：少用文件夹，以链接、属性和模板组织笔记，再通过分层回顾与随机重访整理想法。
Steph Ango · Cubox
https://stephango.com/vault

## 3. 翻译：代码日趋廉价，软件依然昂贵

Chris Gregori 讨论 AI 编码如何催生个人与一次性软件，并分析维护、边界条件、架构和产品分发仍需付出的成本。
宝玉（译）；Chris Gregori（原作者） · 2026-01-14T00:14:04.381000+00:00 · Cubox
https://x.com/dotey/status/2011230297283584136

## 4. 2025 年终醒悟，AI 让我误以为自己很强，未来程序员的转型之路

作者复盘一年用 AI 写代码的体验：五分钟做出动画带来的能力错觉、技能退化的焦虑，以及转向用 CLAUDE.md、工程文档和 skills 约束 AI 产出、靠规划确认来控制代码质量的工作流。
恋猫de小郭 · 2025-12-26 · 技术文章
https://juejin.cn/post/7587845752681807935

## 5. Promoting AI agents

DHH 根据实际编程经历，讨论智能体如何借助终端、测试和工具参与开发，以及人工审阅、代码质量和适用场景带来的限制。
David Heinemeier Hansson · 2026-01-07 · Cubox
https://world.hey.com/dhh/promoting-ai-agents-3ee04945

## 6. 使用Perfetto进行流畅度分析

从采集 Trace、阅读 CPU 与线程轨道入手，介绍 Perfetto 的标记、VSync 与 Buffer 分析、自定义埋点和日志联查，附采集脚本及配置。
zhangxingchao · 2025-03-23T15:18:23.000Z · Cubox
https://juejin.cn/post/7484456544223920180

## 7. 10万人都在用的 top10 skills，我帮你试了

作者把 skills.sh 安装量最高的 10 个 Claude Skills 全部装上实测，逐个说明用途、实际效果和值不值得装，并附安装命令与选择 Skills 的建议。
程序员码歌 · 2026-02-10 · 技术文章
https://juejin.cn/post/7604757482005053503

## 8. Android17 为什么重写 MessageQueue

介绍 Android 17 用无锁的 DeliQueue 替换 synchronized 保护的 MessageQueue：老架构的锁竞争问题，Treiber 栈加最小堆的新实现，以及对反射私有字段的 App 的影响。
黄林晴 · 2026-03-03 · 技术文章
https://juejin.cn/post/7612812060795093002

## 9. Claude Code 2.1 发布：一口气更新了80多个功能特性

介绍 Claude Code 2.1 的 Skills 热重载、语言设置、自动续写、MCP 动态工具更新和 Vim 操作，并给出配置、升级方法及日志泄露检查建议。
Cubox
https://mp.weixin.qq.com/s?__biz=Mzg2OTA1OTAxNA%3D%3D&mid=2247487828&idx=1&sn=034951b9b8e19a685149754b8d3c21cb

## 10. Demystifying evals for AI agents

Anthropic 说明如何评估 AI 智能体：定义任务与成功标准，组合代码、模型和人工评分，核验真实结果，并用重复试验、执行记录和持续维护提高评测可信度。
Mikaela Grace、Jeremy Hadfield、Rodrigo Olivares、Jiri De Jonghe · 2026-01-09 · Cubox
https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

## 11. 一个好的开发可能用不好 AI

作者借 Addy Osmani 的 spec 写作指南讨论好的开发为什么反而用不好 AI：AI 像实习生，开发者要当好经理，写清目标、边界和验收标准，并在代码所有权上保持动手。
RockByte · 2026-01-30 · 技术文章
https://juejin.cn/post/7600665529112150016

## 12. 2026年了，Android开发该如何调试布局

对比 iOS 的 Lookin，介绍新版 Android Studio 的 Layout Inspector：元素定位、3D 视角和隐藏元素，以及开源工具 AYA 查看绝对位置、抓取任意 App 布局的优势。
锅拌饭 · 2026-01-19 · 技术文章
https://juejin.cn/post/7596710680897863686

## 13. Sam Altman 与开发者的一小时：GPT-5 搞砸了、招聘放缓、以及 2026 年最担心的事

整理 Sam Altman 在开发者 Town Hall 的 23 个问答，涵盖编码成本、Agent 的任务验证与权限风险、模型取舍、创业分发及招聘变化。
宝玉 AI（公众号） · Cubox
https://mp.weixin.qq.com/s?__biz=Mzk1NzgxMjQ0OA%3D%3D&mid=2247492537&idx=1&sn=6d7033b1f9d94c9b77977840e039d4c1

## 14. Luban 2：简洁高效的Android图片压缩库

介绍 Luban 的 Kotlin 重构版 Luban 2：仿微信朋友圈的图片压缩策略，按分辨率分档决定目标尺寸与压缩质量，附与微信的对比数据和 DSL、扩展函数、Java 三种调用方式。
郑梓斌 · 2026-01-07 · 技术文章
https://juejin.cn/post/7592241336290033715

## 15. 一篇OSDI2025性能优化论文

介绍 OSDI 2025 的串行性能优化研究，围绕移除、替换与重排三项原则展示批处理、缓存等方法，并提及用于提供优化建议的 SysGPT。
Cubox
https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484591&idx=1&sn=8a5805d788f9872a1633ad79e69e01fc

## 16. Android 17 有什么需要适配的？2026 Android 禁止侧载又是什么？

梳理 Android 17 适配文档里值得提前关注的变更：明文流量、隐式 URI 授权、后台音频、DeliQueue、loopback 权限、证书透明度、大屏限制，并讨论开发者认证对侧载的影响。
恋猫de小郭 · 2026-02-25 · 技术文章
https://juejin.cn/post/7610233341305389099

## 17. 2026 AI First 系列（一）：从助手到智能体——代理工程时代的到来

介绍智能体的工具调用、工作流与自主决策分工，以及通过场景测试、运行追踪和评估持续改进系统的方法。
wquguru
https://youmind.com/s/Q8qqsFCOAdt2sU

## 18. 什么 AI 写 Android 最好用？官方做了一个基准测试排名

解读谷歌 Android Bench 评测大模型写 Android 代码的机制：Docker 隔离、过滤测试文件、fail_to_pass、抗 flaky 重试等，以及 Gemini 3.1 Pro 领先结论的局限。
恋猫de小郭 · 2026-03-09 · 技术文章
https://juejin.cn/post/7614897667961143347

## 19. Android Studio Panda 1 正式版来了：JDK 终于不用手动配了，内存泄漏也有原生方案了

介绍 Android Studio Panda 1 稳定版的主要更新：Gradle 自动检测下载 JDK、LeakCanary 分析接入 Profiler、Gemini 建项目升依赖修崩溃、Compose 预览截图测试等。
黄林晴 · 2026-02-11 · 技术文章
https://juejin.cn/post/7605097326727266350

## 20. 在国内，做技术的人为啥很难坐稳领导岗位？

从技术人员转向管理的经历出发，讨论岗位竞争、精力分配和处理不确定性的难点，并提出关注业务价值、整体方向与团队成长的建议。

https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484539&idx=1&sn=b64dba08f19d4b8585b8bda1190d5ed2

## 21. 这两天重度使用 opencode 后引发的一些关于 agent 的感想

作者复盘用 OpenCode 与多模型 Agent 实现 SQL 层的经历，讨论上下文组织、持续执行循环、人工介入界面，以及沙箱和测试环境对工程推进的影响。
Cubox
https://mp.weixin.qq.com/s?__biz=MzI3MjI4Njk0Ng%3D%3D&mid=2247484638&idx=1&sn=3c7b54613484607418bc8758b4468c22

## 22. 火爆全网的Skills，看这一篇就够了！

Claude Agent Skills 入门教程：Skill 由元数据、行动指南和资源文件组成，靠渐进式披露节省上下文；讲清与 MCP 的分工，演示 Cursor 和 Claude Code 的安装使用与自建 Skill。
程序员码歌 · 2026-02-01 · 技术文章
https://juejin.cn/post/7601077290682286132

## 23. 性能优化提效：App冷启动优化测试干货分享（一）

介绍用 logcat、am start -W 与高速摄像测量冷启动，并提供批量启动、重复采样和统计耗时的脚本及配置示例。
千里马
https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247493306&idx=1&sn=46cab1550029a92ad4df67270aab7a64

## 24. RenderDoc 分析王者荣耀游戏

以《王者荣耀》的抓帧画面演示 RenderDoc 操作：查看顶点与管线、定位 Shader 资源、打开源码，并修改着色器观察渲染效果。
haha视界（公众号） · Cubox
https://mp.weixin.qq.com/s?__biz=MzA3MjMwMDIzNg%3D%3D&mid=2649081714&idx=1&sn=a34a6b4dac1ee39f1a137b187e4a98e1

## 25. Android  shader cache 进一步优化

讨论 Android Shader 缓存的细化方向：结合编译与加载耗时、进程和场景选择缓存对象，利用渲染线程空闲时间预编译，并调整容量与淘汰策略。
haha视界（公众号） · Cubox
https://mp.weixin.qq.com/s?__biz=MzA3MjMwMDIzNg%3D%3D&mid=2649081720&idx=1&sn=78f3750467f4d1b68f68315c0526189f

## 26. “Hello World”程序的工作原理：从编译到执行

沿着 Hello World 程序解释预处理、编译、汇编、链接四个阶段，以及命令输入后代码和数据在磁盘、内存、处理器与显示设备间的流动。
半栈科学
https://mp.weixin.qq.com/s?__biz=MzI3NzY4OTEzMA%3D%3D&mid=2247488829&idx=1&sn=07f30eb753a879e326785a7dc3cce67e

## 27. Claude Code 免翻上手教程，以及改用 GLM 指南

老冯的 Claude Code 国内使用教程：把 CC 看作驾驶舱、大模型看作发动机，用他的镜像脚本免翻墙安装，再把后端换成 GLM 4.7 以约十分之一成本使用，并演示挂载联网搜索等 MCP 能力。
Vonng（老冯） · 2026-01-04 · Cubox
https://vonng.com/db/claude-code-intro/

## 28. TraceView被淘汰的安卓性能优化神器

介绍已废弃的 TraceView 仍有的用处：Debug.startMethodTracing 生成 trace 文件，在 AS Profiler 看方法耗时和火焰图，用 dmtracedump 导出堆栈图辅助源码分析。
未知（微信公众号） · Cubox
https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493604&idx=1&sn=17de7c72a88ba674fbe294e31bbccded

## 29. make things happen

围绕人才密度、组织协作成本与业务复杂度，讨论如何通过招聘标准、精简团队、组织解耦和明确战略，让团队持续创造价值。
2024-02-01
https://mp.weixin.qq.com/s?__biz=MzAxNDE0MjA2OQ%3D%3D&mid=2650423216&idx=1&sn=cdc67f2bbb1b71f2941d0b6d4a987eb4

## 30. LPC2025-Android MC主题

作者记录 LPC2025 Android Microconference 的议题：eBPF 统一 Android 遥测与资源统计、可信虚拟机 ramdump 调试、16KB 页对齐的兼容加载与 ELF 修补，附论文链接。
未知（知乎专栏作者） · 2026-01-12 · Cubox
https://zhuanlan.zhihu.com/p/1992900930669127264

## 31. 远程工作半年复盘：爽是真的，代价也是真的

作者复盘半年远程工作，介绍早会、任务板和线下碰面的协作方式，也记录省去通勤、旅居办公带来的自由，以及工作边界模糊、同事疏离和运动减少的代价。
混口饭吃卓富贵 · 2026-01-14 · Cubox
https://mp.weixin.qq.com/s/pa1vGPIJ_ruK8a2vaTiztg

## 32. How agents can use filesystems for context engineering

LangChain 博客讲文件系统对智能体上下文工程的价值：把大块工具结果卸载到文件，把计划和子智能体的发现写进文件，用 glob 和 grep 找冷门信息，并让智能体更新自己的指令。
Nick Huang（LangChain） · 2025-11-21 · Cubox
https://blog.langchain.com/how-agents-can-use-filesystems-for-context-engineering/

## 33. perfetto 多 trace 分析方法示例

示例将同设备同期的两份 trace 合并到 Perfetto，结合 simpleperf 采样、火焰图和 Binder 流向，追查 GraphicBuffer 分配路径。
haha视界 · 2026-01-31 · Cubox
https://mp.weixin.qq.com/s?__biz=MzA3MjMwMDIzNg%3D%3D&mid=2649081730&idx=1&sn=0fe104e8ebd7e1957baf87e4d8258c96

## 34. 构建软件的心理表征

将心理表征用于软件理解，梳理架构、概念、流程、空间关系、决策、历史演化、关注点与模式等视角，说明如何借助文字和图像组织知识。
赵俊民 · 2026-01-16
https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484618&idx=1&sn=79a4134af2610a1854ef1a59ff5583b6

## 35. 《蒸汽、钢铁与无限心智》（Steam, Steel, and Infinite Minds）

Ivan Zhao 借钢铁、蒸汽机和城市扩张，讨论 AI 对知识工作、组织及经济的影响，指出上下文整合与结果验证是智能体扩大应用的前提。
懂行（转载与编译） · 2026-01-21 · Cubox
https://mp.weixin.qq.com/s?__biz=Mzg4NDA2MjIwOQ%3D%3D&mid=2247488050&idx=1&sn=129f84dc0628eeca2da305bafe7a6a82

