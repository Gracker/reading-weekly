本书编者补译（AI 辅助）

以下只补译这份中文简报中出现的英文，不是所链接文章的全文翻译；评论属于赵俊民，被引作者各自保留。

第 1 项：「智能操作系统：让 AI 智能体更好地帮助 Android 应用」。所谓应用生态范式转移，是从吸引用户打开应用，转为成功完成用户任务，帮助用户更快做完更多事情；相关基础能力用于弥合现有应用与智能体应用、个性化助手之间的差距。AppFunctions 为应用赋能；智能 UI 自动化为智能体应用赋能。后一短语本身不能证明已经能够自动生成交互式页面。

第 2 项题名：「深入内部：Android 17 的无锁 MessageQueue」。第 3 项题名：「我做出了快两倍的词法分析器，随后发现 I/O 才是真正瓶颈」。其引文：运行 dart pub get 时下载的是 tar.gz 归档，而非单个文件，原因包括：1. HTTP 请求更少，每个包一次请求，取代数百次请求；2. 节省带宽，下载体积缩小约 6—7 倍；3. 解压更快，顺序写入优于随机写入；4. 减少系统调用开销，服务器要提供的文件更少，客户端要写入的文件也更少；5. 原子性，一个包要么完整下载，要么没有下载，不会处于部分完成的状态。这些是被引文章在其语境内的说明，不是所有传输过程的通用保证。

第 4 项题名：「不停自旋：请别这样」。spin lock 为「自旋锁」。第 5 项题名：「条条道路通向 IPC：重新思考 CPU 效能设计」。Latency 为延迟；Occupation 为占用时间，原文已逐项解释；Initiation Interval 为启动间隔。

第 6 项题名：「什么是 Transformer 模型？」引文：「如果想赶上 AI 的下一波大浪，就抓住 Transformer。」Self-Attention Finds Meaning 为「自注意力发现含义」。第 7 项为 microGPT 实现。第 8 项题名：「解放代码评审」；review agent 为「代码评审智能体」。

第 9 项题名：「它揭示了软件未来的什么？」引文：「实现已有抽象，与发明新抽象并不相同。我在这份实现中没有看到新颖之处。CCC 没有发明新的架构，也没有探索陌生的设计空间。相反，它复现的结构与数十年编译器工程积累的共识惊人相近：结构正确、形式熟悉，并建立在充分理解的技术之上。」后续引文：「稀缺的技能转为选择恰当的抽象、定义有意义的问题，以及设计人类和 AI 可以共同演进的系统。随着 AI 系统放大结构良好的知识、同时使缺少文档的系统付出代价，架构文档已经成为基础设施。」

第 10 项题名：「软件架构是如何形成的？」What is Software Architecture 为「什么是软件架构？」引自 Grady Booch：「架构代表塑造系统的重要设计决策；重要性的尺度是变更成本。」其后说明：「模块化是我们应对有限理性（Herbert Simon）以及限制团队认知负荷（《Team Topologies》，Skelton 与 Pais）的一种方式。」边界问题包括什么在里面、什么在外面、什么跨越边界、什么在边界之间流动，以及取舍；它在塑造内部的同时也重塑外部。架构师的关键属性是设计、解决难题和权衡取舍的能力。

图 01 原图转写与补译：Priority/High/Medium/Low/Time 分别是优先级、高、中、低、时间。Task H/M/L 为任务 H/M/L。L locks：L 加锁；H tries to take lock, but blocked by L：H 尝试取锁，却被 L 阻塞；M interrupts L, delaying H：M 打断 L，延迟了 H；L releases：L 释放锁；H is unblocked：H 解除阻塞。时间向右推进，竖虚线对齐任务切换；图中没有时长刻度，不据色块宽度计算等待时间。

图 03 原图转写与补译：Structure and Behavior（结构与行为）；Posit structure（提出结构假设）；Explore behavior（探索行为）；Revise structure（修订结构）；What is it made (up) of?（它由什么构成？）；How will this work?（它将如何运作？）；How does this contribute to/inhibit desired properties?（这如何促进或阻碍期望的属性？）。图以画板、节点和连线示意提出结构、探索行为并修订结构的过程，节点内部没有可辨文字。

图 02 原图转写与补译："All architecture is design but not all design is architecture. Architecture represents the significant design decisions that shape a system, where significant is measured by cost of change." ——Grady Booch, blog post, March 2, 2006。译文：「所有架构都是设计，但并非所有设计都是架构。架构代表塑造系统的重要设计决策，而重要性的尺度是变更成本。」出处标为 Grady Booch 的博客文章，2006 年 3 月 2 日。
