> 原作见[原文](https://arxiv.org/abs/2511.23213v2)。arXiv 页面只标注非独占分发许可，未标 CC 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07-01 的补译回填（deepseek-chat 生成），非 2026-04 原始归档；03-精读 为 2026-04 原件。

[Source page 1]
注意 GAPS 的差距：弥合 Android 应用中定向动态分析与静态路径重建之间的差距
萨穆埃莱·多里亚，帕多瓦大学，意大利
埃莱奥诺拉·洛西乌克，帕多瓦大学，意大利

在 Android 应用中动态执行特定目标方法仍然是一个关键且未解决的挑战。尽管 GUI 测试取得了显著进展，但当前工具不足以可靠地将执行驱动到特定目标方法。

arXiv:2511.23213v2 [cs.SE] 2026 年 1 月 20 日

为了解决这一挑战，我们提出了 GAPS（基于图的自动化路径合成器），这是首个利用静态、方法引导的调用图重建来指导 Android 应用动态、交互驱动执行的系统。GAPS 在数据流分析的引导下，对调用图进行轻量级反向遍历，以重建到达目标方法的路径。然后将这些路径转换为指导运行时应用探索的指令。

在 AndroTest 基准测试上，GAPS 静态识别了通往 88.24% 目标方法的路径，每个应用平均仅需 4.27 秒，并通过动态分析到达了其中 57.44% 的目标方法。这一性能超越了现有最先进的工具：基于模型的 GUI 测试器 APE 仅到达 12.82%，混合工具 GoalExplorer 到达 9.69%，而基于 LLM 的 Guardian 到达 17.12%。最后，我们将 GAPS 应用于 Google Play 商店中下载量最高的 50 个应用，实现了平均 278.9 秒的静态分析时间，重建了通往 62.03% 目标方法的路径，并通过动态分析到达了其中 59.86% 的目标方法。

ACM 引用格式：
Samuele Doria and Eleonora Losiouk. 2026. Mind the GAPS: Bridging the GAPS between Targeted Dynamic Analysis and Static Path Reconstruction in Android Apps. 1, 1 (January 2026), 21 pages. https://doi.org/10.1145/nnnnnnn.nnnnnnn

1 引言

Android 动态分析是一种在应用运行时检查其行为的方法。它可用于验证安全漏洞、衡量性能以及检测恶意活动。与在不执行应用的情况下检查应用的静态分析互补，动态分析涉及在受控环境（如真实设备、模拟器）中运行应用，同时监控其与系统、网络和其他组件的交互。

尽管某些应用（例如 Android 操作系统服务）可能没有图形用户界面（GUI），但大多数应用需要与可用的 GUI 组件进行交互才能改变其状态。因此，Android 应用的动态分析主要涉及 GUI 测试工具。这种选择本身就带来一个重要限制：此类工具只能到达 GUI 组件内的代码，而无法到达应用内部的任何代码。事实上，证明应用目标方法的可达性仍然是一个开放的研究问题 [11, 35, 52]。

作者联系方式：Samuele Doria, sdoria@math.unipd.it, University of Padua, Padova, Italy; Eleonora Losiouk, eleonora.losiouk@unipd.it, University of Padua, Padova, Italy.
允许为个人或课堂使用复制本作品的全部或部分数字或纸质副本，无需付费，但前提是这些副本不得用于盈利或商业目的，且每份副本首页必须包含此版权声明和完整引用信息。对于本作品中由作者以外的他人拥有的组件，必须尊重其版权。允许在摘要中注明出处。如需以其他方式复制、重新发布、上传到服务器或分发到列表，需事先获得特定许可和/或支付相应费用。请向 permissions@acm.org 发送许可请求。

© 2026 版权归作者/所有者所有。出版权已授权给 ACM。
ACM XXXX-XXXX/2026/1-ART
https://doi.org/10.1145/nnnnnnn.nnnnnnn

, 第 1 卷, 第 1 期, 文章编号 . 出版日期：2026 年 1 月。

[来源页 2]
2  萨穆埃莱·多里亚 和 埃莱奥诺拉·洛西乌克
Android GUI 测试工具的演进经历了多个阶段，每个阶段都采用了日益复杂的方法。最初的工具是伪随机输入生成器，例如 Monkey [20]，它们缺乏对应用语义和 UI 层次结构的理解，因此对于深度功能测试效率低下，但非常有助于发现应用中的浅层随机崩溃。随后，GUI 测试器开始嵌入模型，例如有限状态机，以更好地复现常见的交互场景并最大化探索范围。值得注意的是，APE [21] 是一种模型引导的 GUI 测试工具，先前的研究已认可其在提高代码覆盖率和检测 GUI 相关错误方面的有效性 [1, 48, 49]。一种混合解决方案 GoalExplorer [24] 构建了屏幕转换图 (STG)，以静态映射 Activity 之间的关系，然后使用 Stoat [46] 引导自动交互。机器学习和深度学习技术的出现为 GUI 测试器铺平了道路，使其能够在优化算法 [37] 的引导下自主发现新的测试路径。最后，大型语言模型 (LLM) 的引入使 GUI 测试器能够利用语义和上下文信息来解决与人类执行的任务更紧密对齐的任务。在最近的进展中，Guardian [36] 因利用 LLM 引导 UI 探索而脱颖而出，在任务完成基准测试中展示了具有竞争力的结果。尽管在 Android 自动交互领域有多项贡献 [9, 11, 12, 28, 30, 47]，但迄今为止所做的努力主要受两个目标驱动：要么是提高应用代码覆盖率，要么是替代真实用户完成任务（例如，“向日历应用添加事件”）。

在本文中，我们提出了我们的解决方案，旨在通过以下直觉提供动态方法级可达性：每个目标方法都应通过遍历一条连接应用入口点到该方法的路径来达到。这条路径可以静态预计算，然后用于引导动态分析，直到达到目标方法。

首先，我们评估了为 Android GUI 交互和调用图重建设计的最佳现有工具的性能（即，达到目标方法的能力）。具体来说，我们从 AndroTest [11] 数据集¹ 中的 56 个开源应用中，为每个应用随机选择了 50 个目标方法。AndroTest 是 Android 自动交互领域的标准基准，目前仍被最新技术 [1, 9, 11, 12, 28, 30, 47] 使用。然后，我们测试了所选工具的性能。我们从 GUI 测试器开始，评估它们在每个应用 5 分钟超时内动态达到目标方法的能力，共运行三次：平均而言，Guardian [36] 在相同时间限制内仅能执行 17.12% 的目标方法，而 APE [21] 和 GoalExplorer [24] 分别仅为 12.82% 和 9.69%。在调用图重建方面，我们选择了 FlowDroid [6]（用于此目的的最佳静态分析工具 [39]）和 DroidReach [8]（唯一可用的静态路径重建工具）：FlowDroid 能够生成通向 58.81% 目标方法的路径，DroidReach 则能通向 9.48% 的方法。我们的发现证实了在应用中缺乏用于达到目标方法的静态和动态解决方案。

为此，我们设计了 GAPS（基于图的自动路径合成器），这是一个依赖静态分析来引导动态执行，直到在 Android 应用中达到目标方法的框架。
在静态分析方面，GAPS 通过逆向遍历执行面向目标、上下文敏感的函数调用图构建，而非进行全程序分析，从而将分析范围限制在与给定目标方法相关的程序子集上。它采用数据流分析技术（如指向分析和常量传播），通过从目标方法开始逆向遍历，静态重建部分执行路径、解析条件语句并识别触发型 UI 元素。这些结果被转化为高层交互指令，动态驱动应用执行期望行为。

1 https://github.com/samudoria/GAPS/tree/main/evaluation_data/androtest_results

，第 1 卷，第 1 期，文章编号：Article。出版日期：2026 年 1 月。

[源页面 3]
弥合 GAPS：弥合 Android 应用中目标导向动态分析与静态路径重建之间的鸿沟 3

针对 AndroTest，GAPS 能够为 88.24% 的目标方法生成至少一条路径，并自动遍历这些路径，在运行时到达 57.44% 的目标方法。我们的静态分析模块平均完成时间为 4.27 秒，而动态分析模块从未超过设定的 5 分钟超时。

此外，我们在一个真实世界的安全导向场景中评估了 GAPS：我们运行了一个名为 SPECK [45] 的基于规则的静态分析器，以识别 Google Play 商店中下载量最高的 50 个应用中的潜在漏洞及其对应的方法位置。然后，我们通过 GAPS 评估了这些方法的可达性，为 62.03% 的目标方法生成了路径，平均耗时 278.9 秒，并动态到达了其中 59.86% 的方法。

本文的贡献如下：
• 我们设计了 GAPS，这是一种新颖的方法，利用静态分析来指导动态分析，并确保 Android 应用中方法级别的可达性。我们以开源方式发布了该框架、评估数据和设置2。
• 我们在 AndroTest（用于 Android 应用自动交互的最先进数据集）上评估了 GAPS。GAPS 能够为 88.24% 的目标方法在平均 4.27 秒内生成至少一条路径，并动态到达其中 57.44% 的方法，且从未超过 5 分钟的超时限制。
• 我们在一个真实世界的用例场景中使用了 GAPS，以衡量 Google Play 商店中下载量最高的 50 个应用中潜在易受攻击方法的可达性。平均静态分析时间为 278.9 秒，我们能够为 62.03% 的目标方法静态计算出路径，并动态到达其中 59.86% 的方法。

2 背景
在本节中，我们描述了用于自动与 Android 应用交互以及静态重建其函数调用图的主要方法。
2.1 基于 GUI 的测试输入生成器

动态测试输入生成器（通常称为 GUI 测试器）通过与应用的图形用户界面交互来探索 Android 应用。其核心功能依赖于反复向设备查询当前视图层级结构，该结构以 XML 格式获取，并列出屏幕上所有可交互的 UI 元素，例如按钮、复选框、文本字段和菜单。每个 GUI 测试器都利用这种结构化表示来决定下一步与哪个元素交互。这一决策过程由某种策略引导，该策略可能是伪随机（例如 Monkey [20]）、基于模型（例如 APE [21]）、基于机器学习（例如 ARES [37]）或基于语义（例如 Guardian [36]）。

GUI 测试器通常旨在最大化代码覆盖率或检测与 UI 相关的缺陷。伪随机策略会快速发出事件以进行轻量级测试，而基于模型和基于机器学习的工具则启发式地与 UI 交互，通常由应用状态的内部模型或优化算法引导，并优先考虑交互的广度和新颖性，而非触发特定行为。

基于 LLM 的工具遵循不同的范式。这些系统被赋予高级任务描述（例如“在应用中保存笔记”），并作为智能体运行，通过推理应用界面来完成任务。利用 LLM，它们尝试解释屏幕布局和先前的交互，以规划并执行一系列操作。

尽管取得了这些进展，但 GUI 测试器（无论是面向覆盖率还是目标驱动）在一致且精确地到达应用内方法的能力上存在根本性局限，导致探索效率低下。此外，它们无法到达未嵌入 GUI 组件（例如库方法）中的方法。

2 https://github.com/samudoria/GAPS/

，第 1 卷，第 1 期，文章编号 。出版日期：2026 年 1 月。

[来源页 4]
4  Samuele Doria 和 Eleonora Losiouk
2.2 调用图生成

调用图是静态程序分析的核心构建模块，因为它捕获了应用内部的方法调用关系。在 Android 中，由于平台的事件驱动架构、组件生命周期、组件间通信（ICC）以及反射等动态行为，调用图的构建尤其具有挑战性。

FlowDroid [6] 和 Amandroid [50] 等工具尝试使用上下文敏感和流敏感分析来构建过程间调用图。这些工具计算密集，并且由于对应用的所有边进行穷举探索而面临可扩展性挑战。例如，先前的一项研究 [7] 报告称，即使使用 730GB 内存和 24 小时分析时间，FlowDroid 也无法分析某些应用。此外，已知 Android 调用图存在不完整性，会因未解决的动态行为而导致边缺失或错误 [39]。更具体地说，Android 应用的许多状态变更事件并未在其代码中声明，而是作为 Android 框架的一部分，由框架隐式调用回调方法，例如 `onCreate`、`onClick` [9, 10]。此外，Android 应用由多个相互交互的组件（即 Activity、Service 和 BroadcastReceiver）组成，每个组件都受其自身生命周期管理。精确建模这些生命周期及其转换对于生成有意义的调用图至关重要；然而，这也具有挑战性，因为它们涉及无法静态解析的隐式调用和异步处理器。ICC 引入了进一步的复杂性，因为组件通过发送 Intent 消息进行交互，这些消息动态决定了跨组件的控制流。如果没有对 ICC 进行适当建模，生成的调用图将不完整，并且可能完全遗漏有效的转换 [25]。最后，静态分析还必须考虑条件逻辑：即使入口点和方法之间存在路径，该路径也可能受到条件语句的守卫。

总而言之，这些挑战清楚地表明，为 Android 应用构建完整的调用图不仅资源密集，而且在正确性和精度方面也受到根本性限制 [39]。此外，当分析目标是验证特定方法的可达性时，完整的调用图构建并非总是必要，甚至可能是不期望的。完整的调用图会引入路径爆炸的风险，尤其是在具有深度嵌套生命周期、异步流程和大量库使用的大型应用中。

3 相关工作

在本节中，我们讨论与 GUI 测试器、调用图生成和混合分析相关的当前最新研究。
### 3.1 GUI 测试工具

Android 的自动化 GUI 测试已采用多种技术，但总体目标都是最大化代码覆盖率并发现 UI 缺陷。Android 内置的 Monkey 工具 [20] 是随机 GUI 测试的典型代表。它只需极简配置即可发出伪随机的 UI 和系统事件，因此使用起来极为简便。像 SmartMonkey [22] 和 Dynodroid [28] 这类变体，在 Monkey 的基础上增加了简单启发式规则以减少无效输入。尽管随机测试工具可扩展且易于部署，但它们缺乏对应用状态的感知，往往导致覆盖率浅薄，并反复与相同界面交互。

基于模型的方法会构建显式的 GUI 模型（例如有限状态机或转移图）并进行系统性探索。值得注意的是，APE [21] 通过自适应启发式规则扩展了类似 Monkey 的随机测试，以提升覆盖率和效率。然而，运行时构建的模型往往不完整或不精确；它们无法推理内部逻辑，也不支持 ICC（组件间通信）。

强化学习（RL）已被用于自适应地引导 GUI 探索。ARES [37] 和 Q-Testing [34] 通过奖励新界面和崩溃来训练模型，从而学会优先探索未覆盖的转移路径，逐步提升覆盖率和缺陷发现能力。

根据近期研究 [1, 48, 49]，APE 被认为是性能最佳的 GUI 测试工具之一。在 4.2 节中，我们将 GAPS 与 APE 进行了对比，实验评估表明，APE 仅能到达 12.82% 的目标方法，而 GAPS 达到了 57.44%。

### 3.2 大语言模型 UI 自动化

Android UI 自动化中的一个新兴趋势是依赖大语言模型（LLM）自动与设备屏幕交互，并完成用户指定的任务。GPTDroid [27] 向 LLM 提供来自视图层次结构的额外上下文信息，以及一个维护历史交互知识的功能感知记忆。Autodroid [51] 则引入初始随机 UI 交互，为 LLM 提供上下文信息，从而提升其性能。然而，这种方法对于大型应用既不彻底也不具备可扩展性。VisionTasker [42] 采用了一种不同的方法，利用目标检测模型识别设备截图中 UI 元素。尽管该策略对元素缺失或错位更具鲁棒性，但它受限于当前屏幕显示的内容，无法正确处理动态屏幕（例如游戏）或加载缓慢的应用。Guardian [36] 采用了一种重规划策略，可防止无效或重复选择 GUI 元素。该方法结合状态恢复，使得 Guardian 更有利于应用探索。在 4.2 节中，我们评估了 Guardian 在 AndroTest 应用中到达目标方法的有效性，三次运行的平均可达率仅为 17.12%。
### 3.3 调用图生成

FlowDroid [6] 是一款污点分析工具，通过生成应用的调用图来发现定义源点与汇点之间的隐私及安全泄露。FlowDroid 利用 Soot [43] 构建调用图，并执行流敏感与上下文敏感的分析。然而，FlowDroid 的初始版本并未对 ICC（组件间通信）进行建模，导致调用图构建中一个关键贡献未被处理。这一功能后来通过集成 IccTA [25] 得以引入。类似地，Amandroid [50] 也是一款污点分析工具，它构建过程间调用图，并计算应用组件中所有对象的指向信息。FlowDroid 与 Amandroid 采用数据流分析技术，通过前向遍历方法构建调用图，即在处理过程中访问每一个分支。此外，随着应用复杂度的增加，这种方法已被证明资源消耗巨大 [7]。GAPS 旨在采用更具可扩展性的方法：我们从目标方法调用出发，反向构建部分过程间调用图，以限制处理开销。DroidReach [8] 是唯一已知的路径重建工具。其路径重建技术依赖于使用 Androguard 调用图创建工具 [4] 或 FlowDroid 生成完整的调用图。

在第 4.3 小节中，我们将 GAPS 与 DroidReach 和 FlowDroid 进行对比。在两种对比中，GAPS 的静态分析模块在生成通往目标方法的路径方面，均被证明比其对应工具更快、更有效。此外，它还提供了特定的应用入口点、满足条件语句的执行路径以及相应的 GUI 事件，以指导自动化交互。

, 第 1 卷, 第 1 号, 文章编号 。出版日期：2026 年 1 月。

[来源页 6]
6  Samuele Doria 与 Eleonora Losiouk
3.4 混合分析

Andrubis [26] 是一款专为检测 Android 恶意软件而创建的混合分析工具。Andrubis 的静态分析会检索元信息（例如权限、组件、包名），并检查 Dalvik 字节码以提取 Java 对象和方法的完整列表。随后，动态分析借助先前收集的信息来与已知入口点交互并衡量代码覆盖率，但其最终并不由静态分析期间收集的数据所引导。

AndroPyTool [31] 是另一种结合了静态与动态分析的恶意软件检测工具。它利用 Androguard 提取关键特征（例如包名、权限、操作码、API 调用），并使用 FlowDroid 执行污点分析。样本在沙箱内运行。然而，动态分析并未得到静态分析的辅助；相反，它们在输出中作为独立的贡献被包含。GAPS 旨在利用静态分析信息提供路径敏感的指令并引导自动交互。

Evodroid [29] 提出了一种针对 Android 应用系统测试的进化方法。它构建了一个控制图模型，该模型由 GUI 演练期间使用的代码段组成，以提高覆盖率。相比之下，GAPS 提出了一种有针对性的方法，以到达应用内部的特定方法。此外，Evodroid 的静态分析基于 MoDisco [17]，这要求提供应用的源代码；然而，对于 Google Play 商店中的大多数应用来说，这并非总是可行。GAPS 可以分析任何 APK 和 DEX 文件作为输入，并且不需要源代码即可运行。

LetterBomb [19] 采用混合方法自动为 Android 应用生成漏洞利用，专门针对组件间通信（ICC）漏洞。该方法将基于路径敏感符号执行的静态分析与软件插桩和测试预言相结合，以识别和利用 ICC 接口中的弱点。GAPS 与 LetterBomb 的不同之处在于，它执行静态分析时不依赖符号执行，而符号执行已知计算成本高昂，且对于大型真实世界应用通常不切实际。相反，GAPS 使用轻量级静态方法来重建通往目标方法的路径，然后将它们转换为高级指令以引导 UI 探索。

GoalExplorer [24] 是一个用于 Android 应用自动化、目标驱动探索的混合系统。其核心思想是首先通过结合修改版 FlowDroid [6] 和 BackStage [23] 的结果，对应用的 UI 屏幕及其之间的转换进行静态建模，从而创建一个 STG。然后，该 STG 被用于引导动态探索，使工具能够导航到特定的感兴趣目标，例如一个 Android Activity、一个 API 调用或一个程序语句。在 4.2 小节中，我们将 GoalExplorer 与 GAPS 进行了比较，在三次不同的运行中，它平均仅达到了 9.69% 的目标方法。

4 动机

为了更好地理解现有工具的局限性并评估我们方法的有效性，我们围绕四个研究问题来构建我们的研究：
  • RQ1：GUI 测试器在触发目标方法执行方面的效果如何？
  • RQ2：静态分析在重建通往某个方法的路径方面的效果如何？
  • RQ3：与最先进的方法相比，GAPS 的表现如何？
  • RQ4：GAPS 能否应用于真实世界的应用？
4.1 数据集与实验设置  
针对前三个研究问题（RQ1–RQ3），我们使用了 AndroTest 基准测试中的 56 个应用，并收集了这些应用的最新版本。我们利用 AndroLogs [41] 对这些应用进行插桩，通过记录每次方法执行时的日志来测量方法的可达性。对于每个应用，我们随机选取了一组一致的 50 个目标方法作为测试中需要到达的方法，其中仅有 34.39% 位于 Activity 内部。  

，第 1 卷，第 1 期，文章编号 。出版日期：2026 年 1 月。  

[来源页 7]  
《关注 GAPS：弥合 Android 应用中目标导向动态分析与静态路径重建之间的差距》7  

对于最后一个研究问题（RQ4），我们从 Google Play 商店中选取了下载量最高的前 50 个应用。  
静态分析实验在配备 64 GB 内存、运行 Ubuntu 22.04 的 CloudLab [16] 机器上进行；动态分析则在运行 Android 13 的 x86-64 模拟器上进行，当需要 ARM 架构时，则使用运行 Android 11 的 Pixel 2 设备。  

4.2 RQ1：GUI 测试工具动态执行目标方法的有效性  
为了评估 GUI 测试工具在 Android 应用中动态执行目标方法的有效性，我们选取了 APE（该工具在近期研究中被公认为性能最佳的工具之一 [1, 48, 49]）以及 Guardian（一种基于 LLM 的 UI 探索工具，其表现优于其他任务导向方法 [36]）。我们还与 GoalExplorer [24] 进行了对比，后者是一种混合分析工具，通过静态构建状态转换图（STG）来引导 Stoat [46] 随机 GUI 测试。实验基于 AndroTest 基准测试进行。每个应用独立运行三次，每次执行五分钟。我们为所有竞争工具（包括 GAPS）统一设置了 5 分钟的超时时间，以确保动态分析的高效性。先前的研究 [38, 40] 也采用了相同的阈值。执行过程中，我们收集日志以验证目标方法的动态可达性。为了运行 Guardian，我们要求 LLM 模型“与应用交互以最大化探索范围”。  

针对每个应用的 50 个目标方法集合，在三次运行中，GoalExplorer 平均执行了 9.69% 的方法，APE 执行了 12.82%，而 Guardian 执行了 17.12%。这些结果展示了三种技术在可用性上的差异：APE 能够快速生成 GUI 事件，但在持续构建有助于发现更多隐藏应用代码部分的应用状态方面存在困难。GoalExplorer 利用 STG 来引导 Stoat，当目标 API 被调用时标记相应的 Activity。然而，当目标方法位于第三方库中或涉及控制流条件时，它面临局限性，因为这些情况通常需要比仅仅到达目标 Activity 更复杂的交互。最后，Guardian 利用 LLM 的决策能力，以目标导向的方式系统地与 UI 元素交互，从而能够发现更全面的执行路径。尽管如此，其执行目标方法的平均能力仍然较低，这突显出仅凭语义规划是不够的，还需要更深入的控制流感知能力。  

RQ1：GUI 测试工具动态执行目标方法的有效性
我们的评估凸显了动态交互工具在执行目标方法方面的局限性。APE 和 Guardian 的成功率均较低，在三轮运行中，GoalExplorer 仅达到 9.69%，APE 为 12.82%，Guardian 为 17.12% 的预定义目标方法。这些发现表明，需要一种将动态执行与路径敏感静态引导相结合的混合策略。

4.3 研究问题2：通过静态分析进行路径重建

我们使用 FlowDroid [6] 和 DroidReach [8] 评估了静态分析工具在识别通往目标方法的路径方面的有效性。FlowDroid 是一个成熟的静态分析器，维护活跃，最近被公认为调用图生成方面性能最佳的工具 [39]。另一方面，DroidReach 是唯一可用的、通过利用 AndroGuard [4] 生成的调用图来重建路径的工具，它应用图搜索算法来评估方法的可达性。在我们的设置中，我们通过将入口点限制为仅导出的组件来改进 DroidReach，而原始配置则将清单中声明的所有组件都视为潜在入口点。我们注意到，DroidReach 也支持 FlowDroid 生成的调用图，但依赖于一个过时的版本；因此，我们排除了该选项，并独立运行这些工具以进行比较。我们按照最近的一项比较研究 [39] 的建议，在类层次分析（CHA）配置下使用 FlowDroid，该研究表明，此设置相比其他策略和工具能产生更优的结果。我们原本也打算将 GoalExplorer 纳入静态分析比较中。然而，GoalExplorer 的输出仅限于 STG，它标记了目标 Activity，但并未报告实际找到的目标 API 数量。此外，该工具目前存在 Maven 依赖项损坏的问题，这阻止了我们对其进行定制以生成公平比较所需的统计数据。因此，我们不得不依赖于 2024 年发布的预构建可执行文件，这限制了我们为评估而调整或扩展该工具的能力。

实验使用 AndroTest 基准测试进行。对于每个应用程序，使用了 50 个随机选择的目标方法。执行后，我们检查生成的调用图，并计算目标方法是否包含在静态路径中。我们的结果表明，这两个工具都面临局限性。FlowDroid 仅能为 58.81% 的目标方法生成路径，而 DroidReach 的表现更差，仅为 9.48%。在性能方面，FlowDroid 的平均分析时间为 35.06 秒，而 DroidReach 为 23.46 秒。

重要的是，这两个工具都不处理路径上的条件逻辑，这意味着在评估可达性时，并未验证执行这些路径所需的条件是否实际能够满足。此外，这两个工具使用的入口点要么是人为构造的，要么过于宽泛。更具体地说，FlowDroid 构建了一个合成的 dummyMain 方法来模拟执行，但它没有提供如何驱动它或从中解释路径的指令。DroidReach 通过 AndroGuard，将其自身限制在清单中声明的导出组件。由于 Android 应用程序可以具有编程定义的入口点，这种简化可能导致完全遗漏相关的执行路径。

研究问题2：通过静态分析进行路径重建
静态分析工具难以构建通往大部分目标方法的路径：  
FlowDroid 生成的路径仅能到达 58.81% 的方法，而 DroidReach 仅能到达 9.48%。这些发现表明，当前的调用图生成工具在目标方法可达性方面效果不佳，凸显了需要更聚焦、更目标驱动的方法。

5 设计  
在本节中，我们将提供一个示例，用于解释 GAPS 的工作原理。具体来说，我们首先描述一个示例，说明 GAPS 的静态分析预处理如何工作，以及其输出如何指导自动交互。

5.1 示例  
在此，我们提供一个示例，帮助描述 GAPS 的每个组件。此外，即使是一个简单的示例，也能立即理解通过静态分析生成自动交互指导的复杂性。在我们的示例中，目标是创建一条路径，从应用的某个入口点（例如具有生命周期的 MainActivity）到达 ActivityA 中的 target_method。在代码清单 1 中，当点击相应按钮时（第 6 行），MainActivity 触发 ActivityA 的显示（第 6-9 行）。按钮点击在回调中创建了一个 Intent 消息（第 7 行），并通过 startActivity API 发送（第 8 行）。


![清单 1](articles/a44/images/a44-005.png)


, 第 1 卷, 第 1 期, 文章编号 . 出版日期：2026 年 1 月。

[源页面 9]  
Mind the GAPS：弥合 Android 应用中目标动态分析与静态路径重建之间的差距 9

此外，还注册了一个 BroadcastReceiver 组件（第 5 行），可以通过指定 com.example.SET_ACCESS 动作发送 Intent 消息来联系它。  
1  class MainActivity extends AppCompatActivity {  
2  Button buttonMain = findViewById ( button_main ) ;  
3  
4  public void onStart () {  
5  registerReceiver ( new AccessReceiver () , new IntentFilter (`` com . example .  
  SET_ACCESS ' ')) ;  
6  buttonMain . setOnClickListener (( view ) -> {  
7  Intent myIntent = new Intent ( MainActivity . this , ActivityA . class ) ;  
8  startActivity ( myIntent ) ;  
9  }) ;  
10  }  
11  }  
代码清单 1. MainActivity 启动 ActivityA 并注册 AccessReceiver。

在代码清单 2 中，当点击按钮时（第 6 行），ActivityA 调用 target_method（第 8 行），前提是 onClick 回调中的条件检查（第 7 行）涉及 access 变量，且评估为 true。  
1  class ActivityA extends AppCompatActivity {  
2  Button buttonA = findViewById ( button_a ) ;  
3  public static boolean access = false ;  
4  
5  public void onStart () {  
6  buttonA . setOnClickListener (( view ) -> {  
7  if ( access == true ) {  
8  target_method () ;  
9  }  
10  }) ;  
11  }  
12  }  
代码清单 2. ActivityA 包含对 target_method 的调用。


![清单 2](articles/a44/images/a44-006.png)


最后，在代码清单 3 中，AccessReceiver 类直接控制 target_method 的调用。在被联系时，它将 access 变量设置为 true（第 3 行），从而影响所需的条件语句。  
1 class AccessReceiver extends BroadcastReceiver {  
2  public void onReceive ( Context context , Intent intent ) {  
3  ActivityA . access = true ;  
4  }  
5 }  


![清单 3](articles/a44/images/a44-007.png)


代码清单 3. AccessReceiver 将 access 变量设置为 true。
5.2 概述  
GAPS 中的静态阶段旨在识别并重构从应用入口点通向指定目标方法的可行执行路径，同时提取引导后续动态交互所需的上下文信息。该组件的运作目标是避免构建完整调用图，仅聚焦于与目标相关的路径。  
为描述 GAPS 如何静态分析应用，我们使用以下说明性示例进行阐述。  

, 第 1 卷, 第 1 期, 文章编号 . 出版日期：2026 年 1 月。  

[来源页 10]  
10  Samuele Doria 和 Eleonora Losiouk
在 5.1 小节中进行了描述。目标是合成一个或多个执行计划，引导应用在 ActivityA 中调用 target_method。

第一步是入口点解析。GAPS 通过检查应用清单和组件声明来识别所有外部可调用组件，从而映射应用的 ICC。在此例中，它识别出 MainActivity 和 AccessReceiver 组件，后者通过广播动作 com.example.SET_ACCESS 从应用外部被联系。此过程背后的数据流分析在 5.3 小节中描述。

接下来，GAPS 使用轻量级的上下文敏感分析，在入口点和目标方法之间构建可行路径。对于每条路径，它从目标方法开始执行反向切片，并跟踪相关的控制流转换。更具体地说，通过串联方法调用（包括显式和隐式调用）来构建部分调用图。更多细节在 5.4 小节中提供。在此示例中，它重建了从 target_method() 开始的序列，该方法嵌套在条件分支内，并由 buttonA 图形元素的点击触发。进一步地，ActivityA.onStart 仅通过 startActivity(Intent) 执行，该 Intent 又嵌套在 MainActivity.onStart 中的 buttonMain 点击事件中。

当遇到条件语句时，如清单 2 第 7 行所示，其中 access 必须为 true，GAPS 会分析影响其可满足性的因素。通过结合常量传播和指向分析进行数据流分析，它发现静态字段 ActivityA.access 在 AccessReceiver 的 onReceive 方法中被设置为 true。关键的是，该接收器在 MainActivity.onStart 中注册，并且可以通过发送广播 Intent 从外部调用。此过程在 5.5 小节中进一步描述。为确保 ActivityA 中的条件检查在运行时评估为 true，GAPS 将联系 AccessReceiver 的触发器作为执行计划的一部分。此外，GUI 分析检测到 buttonMain 和 buttonA 都通过点击监听器连接到相关方法调用，因此在执行过程中必须与之交互。GAPS 执行数据流分析以检索 GUI 小部件的标识符。具体来说，它分析小部件对象在代码中如何初始化，追溯其定义以定位对 findViewById 的调用。在我们的示例中，buttonMain 和 buttonA 都通过此类调用赋值，每个函数的参数（即 button_main 和 button_a）被记录为相应 UI 元素的标识符。围绕此过程的设计选择在 5.6 小节中解释。

最后，GAPS 合成一个高级指令序列来指导动态阶段。该计划包括：(i) 发送带有动作 com.example.SET_ACCESS 的广播 Intent 以调用 AccessReceiver，(ii) 在 MainActivity 中点击 ID 为 button_main 的 GUI 元素以启动 ActivityA，以及 (iii) 在 ActivityA 中点击 ID 为 button_a 的 GUI 元素以到达 target_method。该计划还跟踪条件 access == true 必须在最终交互发生时成立。
5.3 映射组件间通信

GAPS 采用一种基于以下理解的策略来映射 ICC：发送 Intent 对象意味着将其作为参数传递给特定的 Android API 调用。主要目标是提取通过 ICC 交换的消息的发送方和接收方信息。这样，导出的组件可以在动态交互期间用作应用程序入口点，无论是显式地（通过完全限定类名）还是隐式地（通过 action 字段）。

如算法 1 所示，GAPS 采取的第一步是静态检索归属于组件的所有 ICC 信息。


![算法 1](articles/a44/images/a44-001.png)


首先，检查输入组件以确定它们是否被导出或与 Intent 过滤器相关联（第 2-9 行），这使得 GAPS 能够识别主 Activity 之外的有效应用程序入口点。接下来，系统分析动态注册的 BroadcastReceiver（第 10 行），例如清单 3 中定义的那个，这些接收器可以通过编程方式创建，因此需要进行数据流分析才能映射。函数 `find_dynamic_receivers`（第 10-12 行）首先定位注册这些组件的代码段，然后应用数据流分析（第 13 行）来提取相关的元数据——具体来说，是类名和关联的 IntentFilter 对象。IntentFilter 定义了调用参数，例如 action，这对于触发相应的接收器至关重要（第 15 行）。此信息用于填充 `icc` 字典，该字典将目标组件映射到它们各自的 action 值或完全限定类名。为了全面建模所有动态可达的组件，GAPS 继续分析涉及组件间通信的路径（第 19-25 行）。这包括检查 Intent 对象的构造（第 20 行）并应用数据流分析来解析它们的目标（第 21 行）。这些已解析的路径被合并到同一个 `icc` 数据结构中（第 23 行），使 GAPS 能够将 ICC 操作与执行流关联起来。

在示例中，MainActivity 使用 `registerReceiver` 方法实例化一个广播接收器，该接收器将接受一个带有“com.example.SET_ACCESS” action 的 Intent，正如相应 IntentFilter 所定义的那样。此外，`startActivity` API 允许启动 ActivityA。

---

**算法 1：ICC 映射**

**输入：** `components`：来自清单和代码的已声明组件
**输出：** `icc`：组件到 Intent action、类名和路径的映射

```
 1 icc ← 空字典
 2 foreach 𝑐𝑜𝑚𝑝 ∈ 𝑐𝑜𝑚𝑝𝑜𝑛𝑒𝑛𝑡𝑠 do
 3   if 𝑖𝑠_𝑒𝑥𝑝𝑜𝑟𝑡𝑒𝑑 (𝑐𝑜𝑚𝑝) then
 4     icc[comp] ← comp.name
 5   end
 6   if ℎ𝑎𝑠_𝑖𝑛𝑡𝑒𝑛𝑡_𝑓𝑖𝑙𝑡𝑒𝑟 (𝑐𝑜𝑚𝑝) then
 7     icc[comp] ← comp.intent_actions
 8   end
 9 end
10 dynamic_receivers ← find_dynamic_receivers()
11 foreach 𝑟𝑒𝑐𝑣 ∈ 𝑑𝑦𝑛𝑎𝑚𝑖𝑐_𝑟𝑒𝑐𝑒𝑖𝑣𝑒𝑟𝑠 do
12   reg_paths ← get_registration_paths(recv)
13   info ← data_flow_analyze(recv, reg_paths)
14   if 𝑖𝑛𝑓𝑜 contains action then
15     icc[recv.class] ← info.action
16   end
17 end
18 icc_paths ← find_icc_related_paths()
19 foreach 𝑝𝑎𝑡ℎ ∈ 𝑖𝑐𝑐_𝑝𝑎𝑡ℎ𝑠 do
20   intent ← analyze_intent(path)
21   target ← data_flow_resolve(intent)
22   if 𝑡𝑎𝑟𝑔𝑒𝑡 is not null then
23     icc[target] ← path
24   end
25 end
26 return 𝑖𝑐𝑐
```
5.4 调用图的逆向生成

GAPS 采用了一种目标导向、需求驱动的调用图构建方法，这与传统的全程序分析（如 Flowdroid 所使用的分析）有所不同。GAPS 并非预先构建完整的调用图，而是从指定的目标方法出发，执行一次有针对性、逆向的遍历。这种遍历既是跨过程的，也是上下文敏感的，仅收集位于通向目标可行路径上的那些方法调用。最终生成的结构是一个部分调用图切片，该切片足以满足可达性分析的需求，同时避免了全局分析的可扩展性瓶颈。GAPS 还集成了数据流分析，以捕获分支条件和控制依赖关系，这些对于重构真实的执行路径以及可操作的入口点和 GUI 事件标识符至关重要。部分调用图生成的伪代码可参见算法 2。


![算法 2](articles/a44/images/a44-002.png)


该过程从目标方法开始，并迭代地逆向遍历其潜在调用者。这是通过使用一个待处理节点队列来实现的（第 2 和 3 行），其中当前正在处理的节点从队列中移除（第 6 行），并通过 `find_new_nodes`（第 10 行）识别其所有静态可发现的调用者。这些新节点被添加到调用图中，并追加到队列中（第 11 行）。当遇到入口点时，它将终止逆向遍历，并且不再添加前驱节点。然后，已处理的节点被添加到 `seen_nodes` 集合中（第 12 行），以避免重复处理并确保终止（第 7 行）。这种逆向扩展会持续进行，直到找不到新节点为止。此时，构建的调用图包含了原始应用调用图的一个切片，该切片专门聚焦于到达目标方法。一旦部分调用图构建完成，GAPS 会调用一次深度优先遍历（`dfs_visit`）（第 14 行），以提取从已知应用入口点到目标方法的所有可行路径。这些路径通过解析条件分支（第 16 和 17 行）以及检测相关的 GUI 元素（第 18 行）得到进一步丰富，这些元素是触发 GUI 事件所必需的。
5.5 链接满足条件语句的路径

在路径重构过程中，如 5.4 节所述，可以分析条件语句并检索满足这些语句的路径。目前，GAPS 支持涉及以下内容的条件语句：(i) 变量、基本类型（例如 int、String、float），(ii) 对象（可与 null 进行比较），(iii) 方法（通过考虑其返回值）。GAPS 结合了指向分析和常量传播来检索相关方及其可能采用的常量值。更具体地说，指向分析是一种静态程序分析技术，用于确定指针或引用变量可能指向的内存位置（对象或变量）集合；而常量传播是一种编译器优化技术，旨在尽可能用常量值替换变量。算法 3 说明了如何使用它们来检索满足条件语句的路径。


![算法 3](articles/a44/images/a44-003.png)


最初，输入中提供了条件语句及其包含的路径。算法首先从条件表达式中提取左操作数和右操作数（分别为 lhs 和 rhs）（1）。对于每个操作数，它执行指向分析以追踪变量或引用在程序中的可能起源点（2 和 3）。然后，这些起源点用于常量传播，该传播计算操作数可能持有的所有可能常量值，以及分配这些值的路径（4 和 5）。一旦获得常量值及其对应的赋值路径，算法就会对所有值组合进行成对比较（7-13）。对于每个组合，它将两个相关的赋值路径与当前路径上下文合并，并验证条件是否可能评估为真（9）。如果在该值对下条件可满足，则将合并后的路径添加到输出列表中

，第 1 卷，第 1 号，文章 。出版日期：2026 年 1 月。

[来源页 13]
注意 GAPS：弥合 Android 应用中目标动态分析与静态路径重构之间的差距
  13


  算法 2：部分调用图生成
  输入：target_method：目标方法
  输出：result_paths：跨过程重构的路径集合
 1 result_paths ← set()
 2 nodes_queue ← queue()
 3 nodes_queue.add(target_method)
 4 seen_nodes ← set()
 5 cg ← graph()
 6 foreach 𝑐𝑢𝑟𝑟𝑒𝑛𝑡_𝑛𝑜𝑑𝑒 ∈ 𝑛𝑜𝑑𝑒𝑠_𝑞𝑢𝑒𝑢𝑒 do
 7  if 𝑐𝑢𝑟𝑟𝑒𝑛𝑡_𝑛𝑜𝑑𝑒 ∈ 𝑠𝑒𝑒𝑛_𝑛𝑜𝑑𝑒𝑠 then
 8  continue
 9  end
10 new_nodes ← find_new_nodes(𝑐𝑢𝑟𝑟𝑒𝑛𝑡_𝑛𝑜𝑑𝑒)
11 current_node ← add_new_nodes(𝑛𝑒𝑤_𝑛𝑜𝑑𝑒𝑠, 𝑐𝑔, 𝑛𝑜𝑑𝑒𝑠_𝑞𝑢𝑒𝑢𝑒)
12 seen_nodes.add(𝑐𝑢𝑟𝑟𝑒𝑛𝑡_𝑛𝑜𝑑𝑒)
13 end
14 result_paths ← dfs_visit(𝑐𝑔, 𝑡𝑎𝑟𝑔𝑒𝑡_𝑚𝑒𝑡ℎ𝑜𝑑)
15 foreach 𝑝𝑎𝑡ℎ ∈ 𝑟𝑒𝑠𝑢𝑙𝑡_𝑝𝑎𝑡ℎ𝑠 do
16  conditional_paths ← find_conditional_paths(𝑝𝑎𝑡ℎ)
17  path ← merge_paths(𝑝𝑎𝑡ℎ, 𝑐𝑜𝑛𝑑𝑖𝑡𝑖𝑜𝑛𝑎𝑙_𝑝𝑎𝑡ℎ𝑠)
18  path ← find_GUI_elements(𝑝𝑎𝑡ℎ)
19 end
20 return 𝑟𝑒𝑠𝑢𝑙𝑡_𝑝𝑎𝑡ℎ𝑠


可行的、条件有效的路径（10-11）。生成的 branch_paths 捕获了所有满足给定条件语句的静态推断控制流路径。

说明性示例包含一个涉及访问变量的条件语句，该语句将被分析以识别将其值设置为 true 的路径。这是通过联系 AccessReceiver 组件实现的。将重构一条单独的路径，并将其前置到主路径之前以重现此过程。
5.6 GUI 事件检索

为了支持引导式动态执行，GAPS 必须识别出应用中负责触发事件处理器的特定 GUI 元素。这使得生成能够精确模拟用户操作的交互计划成为可能。这些 GUI 元素的检索以静态方式执行，并依赖于分层应用的点到分析。算法 4 展示了该过程。


![算法 4](articles/a44/images/a44-004.png)


该过程首先检测 GUI 事件处理器，例如与 `onClick()` 或 `onItemSelected()` 等回调相关联的那些处理器，这些处理器发生在已识别的 Activity 中。GAPS 扫描路径以查找监听器注册，包括对 `setOnClickListener()` 等方法的显式调用。一旦找到处理器，就使用点到分析来解析与该回调关联的 Android 对象实例（第 2 步），例如 `Button`、`MenuItem` 或其他视图元素。在识别出 GUI 对象后，检索涉及该对象的路径（第 3 步），并使用迭代轮次的点到分析来追踪其实例化过程，回溯到常见方法，例如 `findViewById()`。根据此追踪，GAPS 通过分析传递给调用的参数（第 5 步）来提取关联的资源标识符（例如 `button_main`）。此分析的最终结果是一个映射列表，将 Activity 和视图标识符关联起来，代表一个 GUI 事件。这些事件随后被嵌入到高级交互指令中，使动态执行器能够将静态派生的 GUI 元素与实际运行时视图进行匹配。

算法 3：条件语句解析
输入：`cond`：要分析的条件语句
      `path`：包含该条件语句的执行路径
输出：`branch_paths`：用条件结果注释的路径列表
 1 `lhs, rhs ← extract_operands(cond)`
 2 `lhs_points ← points_to_analysis(lhs, path)`
 3 `rhs_points ← points_to_analysis(rhs, path)`
 4 `lhs_vals, lhs_paths ← constant_propagation(lhs_points)`
 5 `rhs_vals, rhs_paths ← constant_propagation(rhs_points)`
 6 `branch_paths ← empty list`
 7 `foreach 𝑣𝑎𝑙_𝑙, 𝑝_𝑙 ∈ (𝑙ℎ𝑠_𝑣𝑎𝑙𝑠, 𝑙ℎ𝑠_𝑝𝑎𝑡ℎ𝑠) do`
 8   `foreach 𝑣𝑎𝑙_𝑟, 𝑝_𝑟 ∈ (𝑟ℎ𝑠_𝑣𝑎𝑙𝑠, 𝑟ℎ𝑠_𝑝𝑎𝑡ℎ𝑠) do`
 9     `if 𝑣𝑒𝑟𝑖 𝑓 𝑦_𝑐𝑜𝑛𝑑𝑖𝑡𝑖𝑜𝑛(𝑣𝑎𝑙_𝑙, 𝑣𝑎𝑙_𝑟, 𝑐𝑜𝑛𝑑) then`
10       `merged_path ← merge_paths(p_l, p_r, path)`
11       `branch_paths.add(merged_path)`
12     `end`
13   `end`
14 `end`
15 `return 𝑏𝑟𝑎𝑛𝑐ℎ_𝑝𝑎𝑡ℎ𝑠`

算法 4：GUI 事件解析
输入：`handler`：GUI 事件处理器方法
      `activity`：发生 GUI 事件的 Activity
      `path`：包含事件注册的执行路径
输出：`gui_bindings`：从 Activity 到资源 ID 的映射
 1 `gui_bindings ← empty list`
 2 `gui_obj ← points_to_analysis(handler, path)`
 3 `gui_obj_paths ← find_paths(gui_obj)`
 4 `foreach 𝑝𝑎𝑡ℎ ∈ 𝑔𝑢𝑖_𝑜𝑏 𝑗_𝑝𝑎𝑡ℎ𝑠 do`
 5   `gui_id ← points_to_analysis(path)`
 6   `gui_bindings.append(activity, gui_id)`
 7 `end`
 8 `return 𝑔𝑢𝑖_𝑏𝑖𝑛𝑑𝑖𝑛𝑔𝑠`

在说明性示例中，此过程允许沿路径检索所需的交互。更具体地说，与 `MainActivity` 中用于启动 `ActivityA` 的 ID `button_main` 相关的 GUI 事件，以及与 `ActivityA` 中 ID `button_a` 相关的 GUI 事件。

6 实现

在本节中，我们将提供关于 GAPS 实现的更多细节，包括调用图生成和路径重建、图形元素 ID 的检索以及自动交互模块。
6.1 调用图生成与路径重建  
GAPS 的核心机制是利用 Androguard [2] Python 库，通过其内置的 AnalyzeAPK 和 AnalyzeDex [3] 函数加载并分析输入的 APK 或 DEX 文件。随后，GAPS 对每个方法的 MethodAnalysis 结构进行分析，以访问其基本块。每个获取的基本块由一系列 smali 指令表示，这是应用字节码的中间表示形式。在内部，GAPS 使用 networkx [33] Python 库来创建和建模图结构。  
接着，我们调用 networkx 库中的 all_shortest_paths [32] 方法，检索连接源节点与入口点的路径。由于隐式流求解仍被视为开放研究问题 [39]，且不在本文讨论范围内，我们引入了 Android 静态分析领域主流工作（如 EdgeMiner [10] 和 Soot [43] 通过其虚拟边 [44]）提供的回调映射。通过这种方式，我们可以找到对应的构造函数或方法初始化器，并部分求解隐式流。数据流分析基于 smali 代码表示进行，该表示提供了严格的基于寄存器的语法，我们已对其建模以适应指向分析与常量传播。例如，在追踪新 Activity 的跳转时，当构造 Intent 时，传递给构造函数的最后一个参数对应目标 Activity，这与 smali 语法中的最后一个寄存器相匹配。这种数据流感知分析对于链接满足条件语句的路径也至关重要。此外，通过常量传播，涉及基本类型变量、对象或方法返回值的条件语句会被转换为常量值比较，以测试其可满足性。

6.2 静态输出与动态引导  
GAPS 使用 Apktool [5] 反编译应用，并在静态分析期间检索 GUI 资源 ID。为了将这些 ID 从 smali 数值表示转换为字面形式，GAPS 查阅 Apktool 生成的 public.xml 文件，其中包含转换映射。GAPS 能够以 JSON 文件形式生成高级指令，这些指令包含可操作的入口点、待交互的图形元素 ID 序列，以及这些元素所在的 Activity 名称。此外，调用序列也会一并包含在内。这些结果有两种用途。首先，它们可以作为静态分析阶段的独立输出：对于每个目标方法，GAPS 列出分析过程中发现的所有路径，以及重建的调用序列和对应的高级交互计划。其次，它们可以直接引导动态分析。在这种情况下，每个计划以可通过 adb 执行的指令开头，用于发送 Intent 并触发静态分析期间发现的正确入口点。随后，计划继续包含 UI 元素 ID 及其出现的 Activity，指定在应用界面上执行的具体操作，以到达目标方法。当条件语句在静态阶段被解析时，相关的调用序列及其关联的高级指令会被前置到计划中，确保在继续 UI 交互之前满足这些条件。
6.3 自动交互

通过静态分析生成的高级指令，允许通过以下方式动态遍历路径：(i) 使用应用的某个入口点，以及 (ii) 与 GUI 进行图形化交互。更具体地说，GAPS 动态模块依赖于 AndroidViewClient [13] Python 库，根据其文字标识符，通过 findViewById [14] 和 touch [15] API 查找图形元素，并随后与之交互。此外，还可以使用动态插桩框架 Frida [18] 对目标方法进行挂钩，并在其执行时获得确认。

上述方法对于在屏幕覆盖层上显示不可预测元素的应用存在一些局限性。例如，许多应用可能会显示动态渲染的内容，或要求输入文本信息。为了解决某些应用 UI 组件的不可预测性，我们将 Guardian [36] 集成到 GAPS 的自动交互模块中：当 GAPS 无法在屏幕上定位到某个 Activity 或控件时，Guardian 会引导与应用的交互，直到该控件和 Activity 都出现，从而使 GAPS 能够在路径引导下恢复其自动交互。这一选择基于第 4.2 节的比较，其中 Guardian 凭借其 LLM 能力，在性能上优于 APE 和 GoalExplorer，这些能力使其能够进行目标驱动的交互规划，并实现更有效的 UI 导航，包括生成文本输入。例如，需要语义规划的应用（如 Yahtzee，其第一屏就必须指定回合数和玩家数）更适合通过像 Guardian 这样基于 LLM 的 UI 交互工具进行探索。我们将 Guardian 作为一个可选组件，可以禁用它，或在未来有更高级的工具可用时进行替换。此外，GAPS 使用记忆功能来保存 Guardian 能够在两个 Activity 之间进行转换时所执行的 GUI 事件序列，从而使 GAPS 能够独立地重现这些步骤。

7 结果

在本节中，我们展示了对 GAPS 进行实验评估的结果。在第 7.1 小节中，我们使用 AndroTest 基准测试，将 GAPS 与具有代表性的静态和动态工具进行比较，评估其静态路径合成和动态引导执行的能力。最后，在第 7.2 小节中，我们通过使用 GAPS 执行由基于规则的静态分析器 SPECK [45] 识别出的可能存在的易受攻击方法，对 50 个真实世界应用进行了案例研究。
7.1  RQ3：GAPS 与现有先进工具的比较

为了评估 GAPS 在静态生成通向目标方法的路径以及动态执行这些路径方面的能力，我们将其与两款静态分析工具（FlowDroid 和 DroidReach）以及三款动态 GUI 测试工具（GoalExplorer、APE 和 Guardian）进行了比较。我们的评估涉及静态和动态两种配置：静态配置衡量 GAPS 能够为其生成路径的方法百分比，而动态配置则衡量实际运行时的方法执行情况。

表 1 从目标方法可达性和平均分析时间两个方面，对静态和动态工具进行了比较分析。GAPS 显著优于这两类工具。其静态模块能够为 88.24% 的方法生成路径。此外，GAPS 的静态分析时间平均比 DroidReach 快 81.8%，比 FlowDroid 快 87.8%。同时，其动态模块在静态预计算路径的引导下，能够执行 57.44% 的目标方法，显著优于 APE 和 Guardian。


![表 1](articles/a44/images/a44-008.png)


平均而言，Guardian 在每个应用中被调用四次，有助于达到 9.3% 的方法。因此，这证实了 GAPS 主要依赖其静态分析模块进行引导，而 Guardian 仅作为回退方案使用。

, Vol. 1, No. 1, Article . 出版日期：2026 年 1 月

[来源页 17]
Mind the GAPS：弥合 Android 应用中目标导向动态分析与静态路径重建之间的鸿沟
  17

表 1. GAPS 与静态及动态分析工具的比较。对于静态工具，可达性指已静态生成路径的目标方法数量。对于动态工具，可达性指运行时已执行的目标方法数量。

  工具  可达性 (%)  平均分析时间
  静态分析工具
  DroidReach  9.48%  23.46 秒
  FlowDroid  58.81%  35.06 秒
  GAPS（静态）  88.24%  4.27 秒
  动态交互工具
  GoalExplorer  9.69%  00:05:00（超时）
  APE  12.82%  00:05:00（超时）
  Guardian  17.12%  00:05:00（超时）
  GAPS（动态）  57.44%  00:03:15

  RQ3：GAPS 与现有先进工具的比较

  GAPS 在分析时间和目标方法可达性方面均优于现有的静态和动态先进工具。其静态阶段能为 88.24% 的目标方法生成路径，平均分析时间为 4.27 秒，而动态执行则触发了 57.44% 的方法。
7.2  RQ4：GAPS 在真实世界应用上的使用情况

为了评估 GAPS 在真实世界应用上的表现，我们将其部署到 2025 年 8 月从 Google Play 商店收集的 50 个下载量最高的应用上（完整应用列表及结果可在我们的仓库³中找到）。需要指出的是，在此场景下，AndroLogs [41] 未能成功重打包这些真实世界应用以添加代码覆盖率反馈。作为替代方案，我们使用了 GAPS 的 Frida 集成来 hook 目标方法，并在它们被执行时记录日志。

GAPS 成功生成了通向 62.03% 目标方法的路径，每个应用的平均分析时间为 278.9 秒（不到 5 分钟）。这一性能凸显了 GAPS 在保持效率的同时，能够扩展到大型复杂应用的能力。与在 AndroTest 基准测试上取得的性能相比，本次表现较低的原因可归因于商业应用中采用的更高复杂度和混淆技术，以及第三方框架的使用，这些因素掩盖了传统的控制流模式。在动态分析过程中，GAPS 成功执行了 59.86% 的目标方法。静态模块与动态模块之间的性能差距源于以下挑战：重建复杂应用状态（例如执行应用内支付）、动态 UI 渲染，以及对特定输入数据的需求。

³ https://github.com/samudoria/GAPS/tree/main/evaluation_data/real_world_apps_results

, Vol. 1, No. 1, Article . 出版日期：2026 年 1 月。

[来源页 18]
18  Samuele Doria 和 Eleonora Losiouk

RQ4：GAPS 在真实世界应用上的使用情况

GAPS 在 50 个 Google Play 商店顶级应用上进行了评估，展示了其在真实场景中的实用性和可扩展性。该工具成功生成了通向 62.03% 目标方法的路径，每个应用的平均分析时间为 278.9 秒（每个应用不到 5 分钟），并动态执行了其中 59.86% 的方法。
7.3 讨论与局限性

尽管 GAPS 在目标方法可达性方面展现出显著改进，但它仍存在一些局限性。

首先，其对静态字节码分析的依赖限制了它在使用 Flutter 或 React Native 等框架构建的应用中的有效性，因为这类应用的逻辑位于传统 Dalvik 代码之外。此外，具有混淆调用图的应用可能导致路径爆炸，并显著拖慢分析时间，真实世界应用的分析时间较长也证明了这一点。路径重建的另一个障碍是库中的死代码，这可能会恶化 GAPS 的性能。最后，已知调用图生成存在不完整性 [39]，这是由未追踪的隐式流引起的。GAPS 使用了与 FlowDroid [6] 和 Soot [43] 相同的回调映射，并包含了 EdgeMiner [10] 生成的映射，但当遇到意外的隐式流时，仍可能遭受不完整性问题。为静态分析工具分析 Android 框架以识别隐式边是一个正交问题，不在本文的研究范围内。我们当前的方法不支持 Jetpack Compose。与基于 XML 的布局不同，Jetpack Compose 直接在 Kotlin 代码中定义 UI 元素，并通过 lambda 而非 OnClickListener 对象附加事件处理程序。此外，UI 状态可以通过重组动态变化。这些差异使得 Jetpack Compose 的数据流分析更加复杂。将静态分析扩展为能够可靠地从 Jetpack Compose 提取 GUI 元素和事件仍然是一个开放的研究问题，我们认为这是未来工作的重要方向。

在某些情况下，即使 GAPS 已经构建了一条静态路径，我们也无法动态执行目标方法。完全遍历一条路径可能需要复杂的交互：Hot Death 和 Yahtzee 是游戏，其中一些随机选择的目标方法只有在赢得游戏后才能到达。最后，大多数应用都有以 Intent 过滤器作为入口点的路径，这些过滤器可能具有权限或由系统拥有（例如 BOOT_COMPLETED），或者可能需要随 Intent 一起传递数据。检索所需的数据参数并自动生成 Intent 是一个与动态分析正交的问题，不在本文的讨论范围内。

尽管存在这些挑战，GAPS 的混合方法在精度和可扩展性之间取得了平衡，为未来的改进提供了实用的基础。

8 结论

在本文中，我们提出了 GAPS，这是一个旨在静态重建路径的框架，用于引导动态分析直至目标方法被执行。在我们的评估中，我们展示了 GAPS 能够为 AndroTest 基准测试中应用的 88.24% 的目标方法重建至少一条路径，并成功遍历其中 57.44% 的路径，平均分析时间为 4.27 秒。相比之下，最先进的工具在静态路径重建和动态方法可达性方面的性能显著较低：GoalExplorer (9.69%)、APE (12.82%)、Guardian (17.12%)、FlowDroid (58.81%)、DroidReach (9.48%)，且分析阶段更长或针对性更弱。另一方面，真实世界应用数据集的结果报告称，GAPS 能够为 62.03% 的目标方法重建路径，每个应用的平均分析时间为 278.9 秒，并动态执行了其中 59.86% 的方法。

, 第 1 卷, 第 1 期, 文章编号 . 出版日期：2026 年 1 月。
[Source page 19]
《Mind the GAPS：弥合 Android 应用中目标导向动态分析与静态路径重建之间的鸿沟》
  19

总体而言，我们可以得出结论：GAPS 能够弥合静态分析与动态分析之间的鸿沟，引导目标导向的应用探索，并解决方法可达性问题。

9  数据可用性
我们已在开源社区⁴ 中发布了 GAPS 的源代码、评估数据及配置。此外，我们还提供了在 AndroTest 基准上复现 GAPS 结果的说明。
参考文献

[1] Faridah Akinotcho, Lili Wei, and Julia Rubin. 2025. 移动应用覆盖率：30% 的诅咒与前进之路. 载于 2025 年 IEEE/ACM 第 47 届国际软件工程大会 (ICSE). IEEE 计算机学会, 679–679.

[2] Androguard. 2025. Androguard. https://github.com/androguard/androguard. 访问日期：2026-01-21.

[3] Androguard. 2025. Androguard - AnalyzeAPK 函数. https://androguard.readthedocs.io/en/latest/intro/gettingstarted.html?highlight=AnalyzeAPK#using-androlyze-and-the-python-api. 访问日期：2026-01-21.

[4] Androguard. 2025. 使用 Androguard 生成调用图. https://androguard.readthedocs.io/en/latest/tools/androcg.html. 访问日期：2026-01-21.

[5] APKTool. 2025. APKTool. https://apktool.org/. 访问日期：2026-01-21.

[6] Steven Arzt, Siegfried Rasthofer, Christian Fritz, Eric Bodden, Alexandre Bartel, Jacques Klein, Yves Le Traon, Damien Octeau, and Patrick McDaniel. 2014. FlowDroid：面向 Android 应用的精确上下文、流、字段、对象敏感及生命周期感知污点分析. ACM SIGPLAN Notices 49, 6 (2014 年 6 月), 259–269. doi:10.1145/2666356.2594299

[7] Vitalii Avdiienko, Konstantin Kuznetsov, Alessandra Gorla, Andreas Zeller, Steven Arzt, Siegfried Rasthofer, and Eric Bodden. 2015. 挖掘应用中敏感数据的异常使用. 1 (2015), 426–436. doi:10.1109/ICSE.2015.61

[8] Luca Borzacchiello, Emilio Coppa, Davide Maiorca, Andrea Columbu, Camil Demetrescu, and Giorgio Giacinto. 2022. 能触及便算：论 Android 应用中原生漏洞的可达性. (2022), 701–722.

[9] Priyanka Bose, Dipanjan Das, Saastha Vasan, Sebastiano Mariani, Ilya Grishchenko, Andrea Continella, Antonio Bianchi, Christopher Kruegel, and Giovanni Vigna. 2023. Columbus：通过系统化回调探索进行 Android 应用测试. (2023), 1381–1392. doi:10.1109/ICSE48619.2023.00121

[10] Yinzhi Cao, Yanick Fratantonio, Antonio Bianchi, Manuel Egele, Christopher Kruegel, Giovanni Vigna, and Yan Chen. 2015. EdgeMiner：自动检测通过 Android 框架的隐式控制流转换. (2015 年 2 月).

[11] Shauvik Roy Choudhary, Alessandra Gorla, and Alessandro Orso. 2015. Android 自动化测试输入生成：我们做到了吗？ (2015), 429–440. doi:10.1109/ASE.2015.89

[12] Zhen Dong, Marcel Böhme, Lucia Cojocaru, and Abhik Roychoudhury. 2020. Android 应用的时间旅行测试. (2020), 481–492. doi:10.1145/3377811.3380402

[13] dtmilano. 2025. AndroidViewClient. https://github.com/dtmilano/AndroidViewClient. 访问日期：2026-01-21.

[14] dtmilano. 2025. AndroidViewClient 库中的 "findViewById" 方法. https://dtmilano.github.io/AndroidViewClient/index.html#com.dtmilano.android.viewclient.ViewClient.findViewById. 访问日期：2026-01-21.

[15] dtmilano. 2025. AndroidViewClient 库中的 "touch" 方法. https://dtmilano.github.io/AndroidViewClient/index.html#com.dtmilano.android.viewclient.View.touch. 访问日期：2026-01-21.

[16] Dmitry Duplyakin, Robert Ricci, Aleksander Maricq, Gary Wong, Jonathon Duerig, Eric Eide, Leigh Stoller, Mike Hibler, David Johnson, Kirk Webb, Aditya Akella, Kuangching Wang, Glenn Ricart, Larry Landweber, Chip Elliott, Michael Zink, Emmanuel Cecchet, Snigdhaswin Kar, and Prabodh Mishra. 2019. CloudLab 的设计与运行. (2019 年 7 月), 1–14. https://www.flux.utah.edu/paper/duplyakin-atc19

[17] Eclipse. 2025. MoDisco. https://eclipse.dev/MoDisco/. 访问日期：2026-01-21.

[18] Frida. 2025. Frida. https://frida.re/. 访问日期：2026-01-21.
[19] Joshua Garcia, Mahmoud Hammad, Negar Ghorbani, 和 Sam Malek. 2017. 自动生成安卓应用的组件间通信利用代码. 载于《2017年第11届软件工程基础联合会议论文集》. 661–671.
[20] Google. 2025. Monkey. https://developer.android.com/studio/test/other-testing-tools/monkey. 访问日期：2026-01-21.
[21] Tianxiao Gu, Chengnian Sun, Xiaoxing Ma, Chun Cao, Chang Xu, Yuan Yao, Qirun Zhang, Jian Lu, 和 Zhendong Su. 2019. 通过模型抽象与精化进行安卓应用的实用GUI测试. (2019), 269–280. doi:10.1109/ICSE.2019.00042
[22] LV Haoyin. 2017. 自动安卓应用GUI测试——一种随机游走方法. (2017), 72–76.
[23] Konstantin Kuznetsov, Vitalii Avdiienko, Alessandra Gorla, 和 Andreas Zeller. 2018. 分析安卓应用的用户界面. 载于《第5届移动软件工程与系统国际会议论文集》. 84–87.
4 https://github.com/samudoria/GAPS/

, 第1卷, 第1期, 文章编号 . 出版日期：2026年1月.

[来源页 20]
20  Samuele Doria 和 Eleonora Losiouk
[24] Duling Lai 和 Julia Rubin. 2019. 面向 Android 应用的目标驱动探索. 载于 2019 年第 34 届 IEEE/ACM 国际自动化软件工程会议 (ASE). IEEE, 115–127.
[25] Li Li, Alexandre Bartel, Tegawendé F. Bissyandé, Jacques Klein, Yves Le Traon, Steven Arzt, Siegfried Rasthofer, Eric Bodden, Damien Octeau 和 Patrick McDaniel. 2015. IccTA：检测 Android 应用中的组件间隐私泄露. 1 (2015), 280–291. doi:10.1109/ICSE.2015.48
[26] Martina Lindorfer, Matthias Neugschwandtner, Lukas Weichselbaum, Yanick Fratantonio, Victor Van Der Veen 和 Christian Platzer. 2014. Andrubis——百万应用之后：当前 Android 恶意软件行为概览. (2014), 3–17.
[27] Zhe Liu, Chunyang Chen, Junjie Wang, Mengzhuo Chen, Boyu Wu, Xing Che, Dandan Wang 和 Qing Wang. 2024. 让大语言模型成为测试专家：通过功能感知决策为移动 GUI 测试带来类人交互. 文章编号 100 (2024), 13 页. doi:10.1145/3597503.3639180
[28] Aravind Machiry, Rohan Tahiliani 和 Mayur Naik. 2013. Dynodroid：Android 应用的输入生成系统. (2013), 224–234. doi:10.1145/2491411.2491450
[29] Riyadh Mahmood, Nariman Mirzaei 和 Sam Malek. 2014. Evodroid：Android 应用的分段进化测试. (2014), 599–609.
[30] Ke Mao, Mark Harman 和 Yue Jia. 2016. Sapienz：Android 应用的多目标自动化测试. (2016), 94–105. doi:10.1145/2931037.2931054
[31] Alejandro Martín, Raúl Lara-Cabrera 和 David Camacho. 2018. 一种用于静态和动态 Android 恶意软件分析的新工具. (2018), 509–516.
[32] NetworkX. 2025. NetworkX 文档中的 "all_shortest_paths" 方法. https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.shortest_paths.generic.all_shortest_paths.html. 访问日期：2026-01-21.
[33] NetworkX. 2025. networkx. https://networkx.org/. 访问日期：2026-01-21.
[34] Minxue Pan, An Huang, Guoxin Wang, Tian Zhang 和 Xuandong Li. 2020. 基于强化学习的好奇心驱动 Android 应用测试. (2020), 153–164.
[35] Amogh Pradeep, Álvaro Feal, Julien Gamba, Ashwin Rao, Martina Lindorfer, Narseo Vallina-Rodriguez 和 David Choffnes. 2022. 并非普通应用：Android 浏览器的大规模隐私分析. (2022). arXiv:2212.03615 [cs.CR] doi:10.56553/popets-2023-0003
[36] Dezhi Ran, Hao Wang, Zihe Song, Mengzhou Wu, Yuan Cao, Ying Zhang, Wei Yang 和 Tao Xie. 2024. Guardian：基于大语言模型的 UI 探索运行时框架. (2024), 958–970. doi:10.1145/3650212.3680334
[37] Andrea Romdhana, Alessio Merlo, Mariano Ceccato 和 Paolo Tonella. 2022. 用于 Android 应用黑盒测试的深度强化学习. ACM 软件工程与方法论汇刊 31, 4, 文章编号 65 (2022 年 7 月), 29 页. doi:10.1145/3502868
[38] Antonio Ruggia, Eleonora Losiouk, Luca Verderame, Mauro Conti 和 Alessio Merlo. 2021. 能重打包就来试试：一种基于 Android 虚拟化的抗重打包方案. 载于第 37 届年度计算机安全应用会议论文集. 970–981.
[39] Jordan Samhi, René Just, Tegawendé F. Bissyandé, Michael D. Ernst 和 Jacques Klein. 2024. Android 静态分析中的调用图健全性. (2024), 945–957. doi:10.1145/3650212.3680333
[40] Jordan Samhi, Marc Miltenberger, Marco Alecci, Steven Arzt, Tegawendé Bissyandé 和 Jacques Klein. 2025. 你有 5 分钟吗？利用运行时信息改进调用图分析. 载于第 33 届 ACM 国际
[41] Jordan Samhi 和 Andreas Zeller。2024 年。AndroLog：Android 插桩与代码覆盖率分析。（2024 年），第 597–601 页。

[42] Yunpeng Song、Yiheng Bian、Yongtao Tang、Guiyu Ma 和 Zhongmin Cai。2024 年。VisionTasker：基于视觉 UI 理解与 LLM 任务规划的移动任务自动化。第 49 条（2024 年），17 页。doi:10.1145/3654777.3676386

[43] Soot。2025 年。Soot。https://soot-oss.github.io/soot/。访问日期：2026-01-21。

[44] Soot。2025 年。Soot 虚拟边。https://github.com/soot-oss/soot/blob/cbea60f0d2a8562f37a34906fa9e3ff7363b5f8d/src/main/resources/virtualedges.xml。访问日期：2026-01-21。

[45] SPRITZ。2025 年。SPECK。https://github.com/SPRITZ-Research-Group/SPECK。访问日期：2026-01-21。

[46] Ting Su、Guozhu Meng、Yuting Chen、Ke Wu、Weiming Yang、Yao Yao、Geguang Pu、Yang Liu 和 Zhendong Su。2017 年。基于引导式随机模型的 Android 应用 GUI 测试。载于《2017 年第 11 届软件工程基础联合会议论文集》，第 245–256 页。

[47] Ting Su、Guozhu Meng、Yuting Chen、Ke Wu、Weiming Yang、Yao Yao、Geguang Pu、Yang Liu 和 Zhendong Su。2017 年。基于引导式随机模型的 Android 应用 GUI 测试。（2017 年），第 245–256 页。doi:10.1145/3106237.3106298

[48] Ting Su、Jue Wang 和 Zhendong Su。2021 年。针对真实世界 Bug 的 Android 自动化 GUI 测试基准。（2021 年），第 119–130 页。

[49] Wenyu Wang、Wing Lam 和 Tao Xie。2021 年。一种提升 Android UI 测试工具有效性的基础设施方法。（2021 年），第 165–176 页。

第 1 卷，第 1 号，第 条。出版日期：2026 年 1 月。

[第 21 页来源]
Mind the GAPS：弥合 Android 应用中目标动态分析与静态路径重建之间的 GAPS
21

[50] Fengguo Wei、Sankardas Roy、Xinming Ou 和 Robby。2018 年。Amandroid：用于 Android 应用安全审查的精确通用组件间数据流分析框架。《ACM 隐私与安全汇刊》第 21 卷，第 3 号，第 14 条（2018 年 4 月），32 页。doi:10.1145/3183575

[51] Hao Wen、Yuanchun Li、Guohong Liu、Shanhui Zhao、Tao Yu、Toby Jia-Jun Li、Shiqi Jiang、Yunhao Liu、Yaqin Zhang 和 Yunxin Liu。2024 年。AutoDroid：基于 LLM 的 Android 任务自动化。（2024 年），第 543–557 页。doi:10.1145/3636534.3649379

[52] Xia Zeng、Dengfeng Li、Wujie Zheng、Fan Xia、Yuetang Deng、Wing Lam、Wei Yang 和 Tao Xie。2016 年。Android 自动化测试输入生成：在工业案例中我们真的做到了吗？（2016 年），第 987–992 页。doi:10.1145/2950290.2983958

第 1 卷，第 1 号，第 条。出版日期：2026 年 1 月。
