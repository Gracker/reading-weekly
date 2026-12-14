# AI系统工程技术简报（2026第一期）

1，[Agent 狂热下的冷思考：AI 产品"死亡之谜" \| OpenAI Codex 负责人万字实录](https://mp.weixin.qq.com/s?__biz=Mzg2NzY0MTkzOQ==&mid=2247494332&idx=1&sn=9f52c41b6d6411730a033da8f54cc7d2#wechat_redirect)

AI 产品与传统软件的本质区别在于"非确定性"。传统软件拥有明确的可预测逻辑，而 AI 产品本质上是在调用概率性的黑盒 API。

痛苦是新的护城河。即技术信息极度透明的今天，简单的方案已无壁垒。真正的护城河在于团队在学习、实现、分析失败并不断校准的过程中积累的实战认知。

你应该从影响较小、人类控制力强的场景切入，摸清当前的各种能力边界，然后再慢慢向更多的自主权和更少的控制权倾斜。这能让你积累信心，了解 AI 在特定问题上的处理上限，再考虑引入更多上下文或工具来改善体验。大家都是从极简结构开始并不断演进的，不要被外界那些复杂的 AI Agent 案例吓到。

2，[Anthropic 工程师深度解读 Skills：AI Agent 的专业进化之路](https://mp.weixin.qq.com/s?__biz=Mzg2NzY0MTkzOQ==&mid=2247494343&idx=1&sn=e37fbbea76d4982aa0256a13ceb261ff#wechat_redirect)

底层核心架构可以极其精简，但扩展性极强。Skills 系统，通过极简的文件格式，解决了 AI Agent 缺乏领域专业知识的核心痛点，并构建了一个开放、可组合、可进化的生态系统。AI 持续学习，让专业经验自由流动，让组织知识的永久沉淀。

![](images/01.jpg)

3，[从极速复制"死了么"APP，看AI编程时代的技术选型](https://mp.weixin.qq.com/s?__biz=MzIzOTU0NTQ0MA==&mid=2247557443&idx=1&sn=4dd073d6e780f146ba10237b403ad754#wechat_redirect)

其实AI友好的技术栈未来是一个趋势，如Rust，类型语言等。

![](images/02.jpg)

4，用第一性原理看Agentic code

[用第一性原理拆解 Agentic Coding：从理论到实操（上）](https://mp.weixin.qq.com/s?__biz=MzkxMTY4NTAyNQ==&mid=2247504237&idx=1&sn=410db2328cf9bc8fdaec36cd68d37f7a#wechat_redirect)

[用第一性原理拆解 Agentic Coding：从理论到实操（下）](https://mp.weixin.qq.com/s?__biz=MzkxMTY4NTAyNQ==&mid=2247504319&idx=1&sn=3787e032c8ba37856b910219dae21677#wechat_redirect)  

这两篇文章值得读几遍，大模型上下文限制和概率性根本问题，导致了很多工程方法探索的价值。

5，[如何画好一张架构图丨终极典藏版](https://mp.weixin.qq.com/s?__biz=MzI2NDU4OTExOQ==&mid=2247693900&idx=1&sn=7e890fd029de9f976146041b57e54b6d#wechat_redirect)

这个可以作为架构学习的资料，也可以理解未来职责分配。横向分层，纵向切分模块。

分层：目的为了解耦。将业务按照层级区分，每个层级为独立的逻辑模块层，每一层专注解决某个领域的问题。下层更抽象，上层更具体 。层级需要有逻辑上的关联，如下层为上层服务或者提供能力支撑。

分模块：是在同一逻辑层中，有哪些独立模块。一个模块代表一个完整的业务或者同类型的业务聚合。每个模块之间相互独立，且模块之间也会存在依赖或者关联。

分功能：在同一个模块内，将独立的功能划分出来，该功能可以代表一个业务入口，简单理解就是一个模块体系中的功能，比较具有代表性，用户比较关注的功能抽象出来。

6，[2026 Android端侧AI落地实战：3步搞定离线大模型部署（附代码+选型指南）](https://mp.weixin.qq.com/s?__biz=MzA3NzMxODEyMQ==&mid=2666467819&idx=1&sn=5ceb6c70fefc27db81726358fba4e5df#wechat_redirect)

端侧AI可以持续关注。端侧AI因"离线可用、隐私安全、响应极速，推理成本"的优势，成为应用差异化竞争的关键。

7，[Flask 之父：传统代码协作工具已经 Out 了](https://mp.weixin.qq.com/s?__biz=MzA4MjEyNTA5Mw==&mid=2652604584&idx=1&sn=6bf7affdf9bd1701cbcab13f17ab2b89#wechat_redirect)

中文标题党，不过内容挺好

代码生成、文件系统、基于解释器的程序化工具调用

1、新型版本控制系统，真希望能看到每一处修改背后对应的提示词。有这个问题的不只是 GitHub，Git 本身也存在缺陷。2，新型代码审核模式，我经常想在 PR 页面写点备注，留给自己的智能体看，但根本没有合适的操作入口3，新型可观测性方案。大多数人都搞不定 eBPF 程序的开发，但现在 LLM 能轻松搞定。，很多可观测性工具都因为 SQL 语言太复杂而避而远之，但 LLM 处理 SQL 的能力，比任何专有查询语言都要强。为了可观测系统要利用llm能力，进行自适应性扩展，AI友好的交互调用。  

8，[微软中国首席技术官韦青：工程师思维的为何、是何与如何](https://mp.weixin.qq.com/s?__biz=MjM5ODI5Njc2MA==&mid=2655934992&idx=2&sn=6b8cb71e32c2fd59d20bbf353af14adb#wechat_redirect)

《用蓝盒子驯服天空》序，这本书正在读。

AI时代下，工程师核心能力应该是什么？其中核心结构化拆解和系统性优化，系统工程在不确定性中找到解决方案，提升从问题解决者到系统调解者的能力。

系统思维就是工程师思维的核心要义。系统工程则是一个视角、一个流程、一门专业，是一种确保系统成功实现的跨学科方法和手段。

工程师需要理解人世间各种由繁到简或者说由具象到抽象，再由简到繁或者说由抽象到具象的具体现象与过程。理论是抽象的，实现是具象的。只有抽象的概念而没有具体的实现是空谈；只有具体的实现而没有理论的升华则是盲目的重复。

9，[从 ReAct 到 Ralph Loop：AI Agent 的持续迭代范式](https://mp.weixin.qq.com/s?__biz=MzUzNzYxNjAzMg==&mid=2247581537&idx=1&sn=1b0e6a9788f3a2562bcc8a12329230a7#wechat_redirect)

Claude Code 社区诞生了一种极简但有效的范式------**Ralph Loop（也称 Ralph Wiggum Loop）** ：

![](images/03.jpg)

![](images/04.jpg)

10，[Cursor内部分享：同时运行数百个Agent写代码的经验！](https://mp.weixin.qq.com/s?__biz=MzIyNjM2MzQyNg==&mid=2247717801&idx=1&sn=819deec0aa6dcb9e1eeb99695b334f56#wechat_redirect)

生成上百万行代码系统，这个系统有人敢用？或者需要一个很安全的沙箱？
