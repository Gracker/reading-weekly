# Gracker文章精选-2026-第一期

排版修订版 r3。收录 35 篇，按内容类型分章；8 篇英文原文附全文中译，135 个原图文件保留在对应位置。篇首中文总结均不超过 100 字。

[下载 EPUB](https://github.com/Gracker/reading-weekly/releases/tag/2026-01-r3)

## 本次修订

r3 保留 r2 的35篇及全部原图，重新整理字号、等宽代码、标题层级、图注与中英混排；有来源证据的阅读层校勘另留差分，原始归档不覆盖。官方 EPUBCheck 5.4.0 零错误、零警告；11项回归与离线三视口重排通过。未做微信读书真机测试。

重新核对来源、译文、原图和公开范围，撤下关键材料无法恢复或本期未确认可公开的篇目。一篇所收版本发表于三月、却被标为一月存档的稿件暂缓归期。

冷启动测试稿保留原作者脚本，篇前列出次数参数和配置开关的实现缺陷，不将其作为已验证可直接使用的工具。技术简报中的补充中译已单独标明编者归属。作者正文和代码不作风格改写。

## 技术

### [“Hello World”程序的工作原理：从编译到执行](articles/aae7dfff11fb85bf0/)
半栈科学沿着 Hello World 程序介绍编译的四个阶段，以及命令输入后代码和数据在磁盘、内存、处理器与显示设备间的流动。

半栈半言 · 2026-01-15 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI3NzY4OTEzMA%3D%3D&mid=2247488829&idx=1&sn=07f30eb753a879e326785a7dc3cce67e

### [Luban 2：简洁高效的Android图片压缩库](articles/a641392aef3c08a19/)
介绍 Luban 的 Kotlin 重构版 Luban 2：仿微信朋友圈的图片压缩策略，按分辨率分档决定目标尺寸与压缩质量，附与微信的对比数据和 DSL、扩展函数、Java 三种调用方式。

郑梓斌 · 2026-01-07 · 技术文章
https://juejin.cn/post/7592241336290033715

### [性能优化提效：App冷启动优化测试干货分享（一）](articles/a984f130458277c7e/)
千里马介绍用 logcat、am start -W 与高速摄像测量冷启动，并附批量测试脚本原例；脚本的参数与配置缺陷见篇前编注。

千里马 · 日期未注明 · Cubox
https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg%3D%3D&mid=2247493306&idx=1&sn=46cab1550029a92ad4df67270aab7a64

### [TraceView被淘汰的安卓性能优化神器](articles/ab7d8252a08342ee5/)
介绍已废弃的 TraceView 仍可用于方法跟踪：用 Debug 生成 trace，在 Android Studio 查看耗时与火焰图，再用 dmtracedump 导出调用图。

未知（微信公众号） · 日期未注明 · Cubox
https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493604&idx=1&sn=17de7c72a88ba674fbe294e31bbccded

### [ANR高级经验分享：No Focused类型ANR详细步骤](articles/a129da14c981a3013/)
应用拿到焦点后，窗口可能还没拿到。千里马对照焦点请求和窗口获得焦点的日志，说明怎样排查无焦点窗口导致的 ANR。

千里马 · 2026-01-27 · Cubox
https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493619&idx=1&sn=ee730077667c2927ed76d5bc0c246f6f

### [Android  shader cache 进一步优化](articles/a03304e7549cfd4e8/)
讨论 Android Shader 缓存的细化方向：结合编译与加载耗时、进程和场景选择缓存对象，利用渲染线程空闲时间预编译，并调整容量与淘汰策略。

haha视界（公众号） · 日期未注明 · Cubox
https://mp.weixin.qq.com/s?__biz=MzA3MjMwMDIzNg%3D%3D&mid=2649081720&idx=1&sn=78f3750467f4d1b68f68315c0526189f

### [CPU 性能和Cache Line | plantegg](articles/a2c867ca508c0b099/)
两个线程各写一个变量，为什么还会互相拖慢？plantegg 用实验说明变量共用缓存行时的开销，也比较了按行和按列遍历矩阵的耗时。

plantegg · 2021-05-16 · Cubox
https://plantegg.github.io/2021/05/16/CPU_Cache_Line%E5%92%8C%E6%80%A7%E8%83%BD

### [构建软件的心理表征](articles/aaddbff3c9a4653eb/)
将心理表征用于软件理解，梳理架构、概念、流程、空间关系、决策、历史演化、关注点与模式等视角，说明如何借助文字和图像组织知识。

赵俊民 · 2026-01-16 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484618&idx=1&sn=79a4134af2610a1854ef1a59ff5583b6

## 论文与会议

### [一篇OSDI2025性能优化论文](articles/aa790971b8fe987dc/)
介绍 OSDI 2025 的串行性能优化研究，围绕移除、替换与重排三项原则展示批处理、缓存等方法，并提及用于提供优化建议的 SysGPT。

思想工匠 · 2026-01-10 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484591&idx=1&sn=8a5805d788f9872a1633ad79e69e01fc

### [LPC2025-Android MC主题](articles/ac9a8af456d89c413/)
作者记录 LPC2025 Android 专场的四组议题：BPF 统计、可信虚拟机转储、16 KB 设备建议及旧 ELF 的兼容加载方案与局限。

赵俊民 · 2026-01-10 · Cubox
https://zhuanlan.zhihu.com/p/1992900930669127264

## AI

### [Demystifying evals for AI agents](articles/a6c790a16de0afd2b/)
Anthropic 说明如何评估 AI 智能体：定义任务与成功标准，组合代码、模型和人工评分，核验真实结果，并用重复试验、执行记录和持续维护提高评测可信度。

Mikaela Grace、Jeremy Hadfield、Rodrigo Olivares、Jiri De Jonghe · 2026-01-09 · Cubox
https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

### [How agents can use filesystems for context engineering](articles/ab9de762f7634dbb8/)
LangChain 博客讲文件系统对智能体上下文工程的价值：把大块工具结果卸载到文件，把计划和子智能体的发现写进文件，用 glob 和 grep 找冷门信息，并让智能体更新自己的指令。

Nick Huang（LangChain） · 2025-11-21 · Cubox
https://blog.langchain.com/how-agents-can-use-filesystems-for-context-engineering/

### [扩展长时间运行的自主编码能力](articles/a3a51db0b307d1fa4/)
数百个编码智能体同时改一个项目，怎样避免彼此等锁？Wilson Lin 介绍 Cursor 团队如何拆分规划、执行和评审，并报告了从零开发浏览器和迁移前端框架的实验结果。

Wilson Lin · 2026-01-14 · Cubox
https://cursor.com/cn/blog/scaling-agents

### [The Complete Guide to Building Agents with the Claude Agent SDK](articles/a2009131298250428/)
Nader Dabit 从代码审查示例介绍 Claude Agent SDK，涵盖工具循环、消息流、结构化输出、权限、子智能体、会话、钩子、MCP 与成本跟踪。

Nader Dabit · 日期未注明 · Cubox
https://x.com/dabit3/status/2009131298250428923

### [GitHub - vercel-labs/agent-browser: Browser automation CLI for AI agents](articles/a401c6af5b51d16a5/)
agent-browser 把网页上的可交互元素列成带编号的快照。智能体用编号点击、填表，页面变化后再取快照，还能用独立会话隔开不同任务。

vercel-labs · 2026-01-13 · Cubox
https://github.com/vercel-labs/agent-browser

### [Welcome to the Machine, a guide to building infra software for AI agents](articles/ab548034416697268/)
Ed Huang 从 TiDB Cloud 上智能体创建数据库的方式谈起，解释为什么短期任务需要熟悉的接口，以及多个任务如何共享底层资源。

Ed Huang · 2025-12-22 · Cubox
https://me.0xffff.me/welcome_to_the_machine.html

### [深度解析：Claude Code Cowork](articles/a03316c15d30e982b/)
lencx 从文件整理任务讲起，比较 Cowork、Claude Code 和 Agent SDK 的使用方式，讨论应用如何限制代理对本地文件的访问。

lencx · 2026-01-13 · Cubox
https://mp.weixin.qq.com/s?__biz=MzIzNjE2NTI3NQ==&mid=2247491350&idx=1&sn=dd3046300378c493810b246656ef33cb

### [如何使用 Claude Code 的每个功能](articles/ae5a3922fd28b626a/)
Shrivu Shankar 介绍了怎样给 Claude Code 写项目说明、清理上下文，以及为什么让主代理自己分派任务。跳过权限确认是他在虚拟机里做个人项目时的做法。

DD · 2025-11-07 · Cubox
https://mp.weixin.qq.com/s?__biz=MzAxODcyNjEzNQ%3D%3D&mid=2247584779&idx=1&sn=6cdcaf5a2f0d482d7dc2cf84dbe43383

### [Claude Code 2.1 发布：一口气更新了80多个功能特性](articles/ab9a9f5277c148ceb/)
作者介绍 Claude Code 2.1 的 Skills 热重载、回复语言、自动续写、MCP 动态更新和 Vim 操作，并给出升级与日志泄露检查建议。

未署名 · 日期未注明 · Cubox
https://mp.weixin.qq.com/s?__biz=Mzg2OTA1OTAxNA%3D%3D&mid=2247487828&idx=1&sn=034951b9b8e19a685149754b8d3c21cb

### [这两天重度使用 opencode 后引发的一些关于 agent 的感想](articles/a6dbd1058a3a3f948/)
作者复盘用 OpenCode 与多模型 Agent 实现 SQL 层的经历，讨论上下文组织、持续执行循环、人工介入界面，以及沙箱和测试环境对工程推进的影响。

未署名 · 日期未注明 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI3MjI4Njk0Ng%3D%3D&mid=2247484638&idx=1&sn=3c7b54613484607418bc8758b4468c22

### [一个好的开发可能用不好 AI](articles/a7e2a66d2f3d145c2/)
RockByte 借 Addy Osmani 的指南讨论如何向 AI 委派开发：写清目标、上下文、边界和验收标准，同时保留理解、调试与维护代码的能力。

RockByte · 2026-01-30 · 技术文章
https://juejin.cn/post/7600665529112150016

### [Promoting AI agents](articles/ab5ce1f10bb62df38/)
DHH 根据实际编程经历，讨论智能体如何借助终端、测试和工具参与开发，以及人工审阅、代码质量和适用场景带来的限制。

David Heinemeier Hansson · 2026-01-07 · Cubox
https://world.hey.com/dhh/promoting-ai-agents-3ee04945

### [2026 AI First 系列（一）：从助手到智能体——代理工程时代的到来](articles/a7e7865db4183d455/)
wquguru 介绍智能体的工具调用、工作流与自主决策分工，以及通过场景测试、运行追踪和评估持续改进系统的方法。

wquguru · 日期未注明 · Cubox
https://youmind.com/s/Q8qqsFCOAdt2sU

### [Sam Altman 与开发者的一小时：GPT-5 搞砸了、招聘放缓、以及 2026 年最担心的事](articles/a0c90ba8a897659d1/)
整理 Sam Altman 在开发者 Town Hall 的 23 个问答，涵盖编码成本、Agent 的任务验证与权限风险、模型取舍、创业分发及招聘变化。

宝玉 AI（公众号） · 日期未注明 · Cubox
https://mp.weixin.qq.com/s?__biz=Mzk1NzgxMjQ0OA%3D%3D&mid=2247492537&idx=1&sn=6d7033b1f9d94c9b77977840e039d4c1

### [技术简报（2026第二期英文）](articles/ad506391739896f84/)
思想工匠选了 14 份英文资料，讨论怎样评测智能体、模型如何调用工具，还梳理了一个 vLLM 内存泄漏案例：排除 Python 和普通堆泄漏后，排查者沿着 mmap 分配追到了通信库。

思想工匠 · 2026-01-28 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484726&idx=1&sn=a67ec8e237cc96e9c63cb38b0c69b5d3

### [AI系统工程技术简报（2026第一期）](articles/aef743491fe7034f1/)
思想工匠在十项导读里讨论了几个工程问题：怎样应对 AI 输出的不确定性，怎样为端侧模型选型，以及如何把代码修改和当时的提示词对应起来。

思想工匠 · 2026-01-16 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484622&idx=1&sn=d62151ff929bf9393fdb1c9ad151bc96

## 工程与职业

### [翻译：代码日趋廉价，软件依然昂贵](articles/afc58c021dd40a285/)
Chris Gregori 讨论 AI 编码如何催生个人与一次性软件，并分析维护、边界条件、架构和产品分发仍需付出的成本。

宝玉（译）；Chris Gregori（原作者） · 2026-01-14T00:14:04.381000+00:00 · Cubox
https://x.com/dotey/status/2011230297283584136

### [给还在大厂工作的朋友 21 条忠告](articles/aa81dd79558c62cc9/)
Addy Osmani 回顾在谷歌工作的 14 年，谈工程师怎样识别用户真正的问题、让团队达成共识，以及为什么做性能优化时，先想想哪些工作可以省掉。池建强译介。

池建强 · 2026-01-08 · Cubox
https://mp.weixin.qq.com/s?__biz=MjM5ODQ2MDIyMA%3D%3D&mid=2650733455&idx=1&sn=0edab895d6a36449b8ce5df323d1578b

### [在国内，做技术的人为啥很难坐稳领导岗位？](articles/a2b1f00060a778dd7/)
作者结合带技术团队的经历，讨论技术人员转向管理时的岗位竞争、精力分配和不确定性，并提出关注业务价值与团队成长的建议。

未署名 · 日期未注明 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484539&idx=1&sn=b64dba08f19d4b8585b8bda1190d5ed2

### [make things happen](articles/a2406c2c8ccd3143b/)
作者围绕人才密度、组织协作成本与业务复杂度，讨论招聘标准、精简团队、组织解耦与明确战略对团队创造价值的影响。

未署名 · 2024-02-01 · Cubox
https://mp.weixin.qq.com/s?__biz=MzAxNDE0MjA2OQ%3D%3D&mid=2650423216&idx=1&sn=cdc67f2bbb1b71f2941d0b6d4a987eb4

### [谈一下宏大叙事能力](articles/a2a0704b846a0c8ad/)
赵俊民以 MagicOS 几代产品为例，谈他眼中的技术愿景如何影响团队方向，又如何与用户体验脱节。他对内部投入、收益和管理动机的判断属于个人观察，未经独立核实。

赵俊民 · 2026-01-05 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI3NDYwMDM4MQ%3D%3D&mid=2247484553&idx=1&sn=56ef5321e089c8d4b9b0a2c060fd267f

### [远程工作半年复盘：爽是真的，代价也是真的](articles/adc9c9854ce2f81be/)
混口饭吃卓富贵复盘半年远程工作，介绍团队协作方式、省去通勤与旅居办公的自由，也记录工作边界模糊、同事疏离和运动减少的代价。

混口饭吃卓富贵 · 2026-01-14 · Cubox
https://mp.weixin.qq.com/s/pa1vGPIJ_ruK8a2vaTiztg

### [2025：生活是个缓慢受锤的过程](articles/a2049fe367db94d14/)
芦半山反思绩效压力如何影响自己处理稳定性问题的判断。追查一次 SIGBUS 时，他借助 AI 把排查范围扩到 Hypervisor，再亲自读源码核对关键逻辑。

芦半山个人 · 2026-01-01 · Cubox
https://mp.weixin.qq.com/s?__biz=MzI4NTk1NzYwNg%3D%3D&mid=2247484025&idx=1&sn=1895ff780a6e169eb56b8be7cb81abea

## 笔记与知识管理

### [How I use Obsidian](articles/a47e9ab5ca52cba18/)
Steph Ango 介绍自己的 Obsidian 工作流：少用文件夹，以链接、属性和模板组织笔记，再通过分层回顾与随机重访整理想法。

Steph Ango · 日期未注明 · Cubox
https://stephango.com/vault

### [About these notes](articles/a07f1314638df84b5/)
Andy Matuschak 把写给自己的工作笔记公开，让读者沿链接看他正在思考的问题。他也解释了为什么有些笔记缺少背景，以及为什么这套研究工具暂时只供自己使用。

Andy Matuschak · 日期未注明 · Cubox
https://notes.andymatuschak.org/About_these_notes

