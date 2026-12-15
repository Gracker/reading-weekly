# 技术简报（2026第三期）

## 1 \[端侧AI\] The Intelligent OS: Making AI agents more helpful for Android apps

应用生态范式转移( paradigm shift)：shifting from getting users to open your app, to successfully fulfilling their tasks and helping them get more done faster
<https://android-developers.googleblog.com/2026/02/the-intelligent-os-making-ai-agents.html>

android-developers.googleblog.com/2026/02/the-intelligent-os-making-ai-agents.html

如何构建这种新的应用生态，Google目前在进行一些探索和基础能力建设（bridge the gap between your apps and agentic apps and personalized assistants）

* Empowering apps with AppFunctions：AppFunctions是目前Google引入的一种外部agent或者助手调用应用完成任务的新机制

* Enabling agentic apps with intelligent UI automation：自动生成交互式页面

评论：Google的思路目前在三星手机上进行了实验，Google做法在安全和隐私约束下进行尝试，豆包比较激进的策略，很难解决安全和隐私的问题。

## 2 \[性能\] Under the hood: Android 17's lock-free MessageQueue
https://android-developers.googleblog.com/2026/02/under-hood-android-17s-lock-free.html
核心解决问题：消息队列发送和处理优先级反转问题，很久的问题


![](images/a25-001.png)

Google文章是学习性能问题分析和解决的好文章：

* 怎么用perfetto分析锁竞争问题？

* 怎么设计解决性能问题？

评论：新的数据结构设计非常复杂，也看出google费了很大力气去解决这个问题，也侧面证明了Android优化进入深水区。

## 3 \[性能\] I built a 2x faster lexer, then discovered I/O was the real bottleneck
https://modulovalue.com/blog/syscall-overhead-tar-gz-io-performance/
一个很不错的性能分析案例，小文件随机读写性能问题，如何使用压缩格式变成顺序读可以提升很大性能。

When you run dart pub get, you download tar.gz archives, not individual files. The reasons are now obvious:

1. Fewer HTTP requests. One request per package instead of hundreds.

2. Bandwidth savings. 6-7x smaller downloads.

3. Faster extraction. Sequential writes beat random writes.

4. Reduced syscall overhead. Both on the server (fewer files to serve) and the client (fewer files to write).

5. Atomicity. A package is either fully downloaded or not. No partial states.

评论：IO性能问题剖析得很好

## 4 \[性能\] Spinning around: Please don't!
https://www.siliceum.com/en/blog/post/spinning-around/
评论：介绍了实现一个好的spin lock机制要考虑哪些问题，锁太难了，一般人不要尝试去实现。

## 5 \[性能\] All Roads Lead to IPC：重新思考 CPU 效能設計
https://github.com/djiangtw/tech-column-public/blob/main/topics/computer-architecture/01-all-roads-lead-to-ipc.md
Latency（延遲）：一個操作從「開始執行」到「結果可被下一條指令使用」所需的時間（cycle 數）。这件事多久才做完？

Occupation（佔用時間）：同一個功能單元（Functional Unit）在處理一個操作時，被「佔用」多久，才可以接受下一個操作。這也常被稱為 Initiation Interval (II)。這個硬體多久才有空可以接下一份工作？

## 6 \[AI\] What Is a Transformer Model?
https://blogs.nvidia.com/blog/what-is-a-transformer-model/
这句话挺形象：If you want to ride the next big wave in AI, grab a transformer

评论：Self-Attention Finds Meaning

## 7 \[AI\] microGPT实现
https://gist.github.com/karpathy/8627fe009c40f57531cb18360106ce95
评论：最简化的一个gpt实现，如果想学习可以参考。

## 8 \[软件工程\] Liberating Code Review
https://ampcode.com/news/liberating-code-review
评论：review agent

## 9 \[软件工程\] What It Reveals About the Future of Software
https://www.modular.com/blog/the-claude-c-compiler-what-it-reveals-about-the-future-of-software
AI并不发明新的结构，新的抽象，
Implementing known abstractions is not the same as inventing new ones. I see nothing novel in this implementation. CCC didn't invent a new architecture or explore an unfamiliar design space. Instead, it reproduced something strikingly close to the accumulated consensus of decades of compiler engineering: structurally correct, familiar, and grounded in well-understood techniques.

* The scarce skills become choosing the right abstractions, defining meaningful problems, and designing systems that humans and AI can evolve together.

Architecture documentation has become infrastructure as AI systems amplify well-structured knowledge while punishing undocumented systems.

评论：复杂软件项目上各种知识价值，架构设计，concepts，因此软件工程研究知识还是有价值的

10 \[软件工程\] How is Software Architecture Created?

这四篇关于软件架构文章值得读读

* https://www.bredemeyer.com/who.htm

* https://www.bredemeyer.com/whatis.htm

* https://www.bredemeyer.com/why.htm

* https://www.bredemeyer.com/howto.htm

What is Software Architecture?（从动态角度定义的一种）
> "Architecture represents the significant design decisions that shape a system, where significant is measured by cost of change." -- Grady Booch

Modularity is a way we cope with our "bounded rationality" (Herbert Simon) and limit "cognitive load" placed on teams (Team Topologies, Skelton and Pais).

架构设计是确定形状的过程：boundaries (what's in, what's out, what spans, what moves between), and about tradeoffs. It reshapes what is outside, just as it shapes what is inside.

架构师核心能力：.his ability to design, to solve hard problems, make tradeoffs, is a key attribute of the architect

![](images/a25-002.png)

![](images/a25-003.png)
添加图片注释，不超过 140 字（可选）


