
[Source page 1]

GraphFlow:一种可正式验证的可视化工作流程架构,可实现可靠的 代理 AI 自动化

德鲁里·H·莫里斯·V·路易斯·瓦莱斯,MBA Reza Hosseini Ghomi,医学博士,MSE

MedFlow, Inc.

## 2026 年 1 月 16 日

抽象的

GraphFlow 是一种可视化工作流程系统,旨在提高多步骤关键任务流程中代理 AI 自动化 的可靠性。在这些工作流程中,小错误会迅速复合:在独立步骤的理想模型下,每步可靠 性为 90% 的十步流程只有 35% 的时间成功完成。现有的工作流平台提供持久的执行和可 观察性,但提供很少的语义正确性保证,并且代理系统在推理时进行计划,使得行为对即 时变化敏感并且难以审计。 GraphFlow 旨在通过将工作流图视为可执行规范、定义数据 范围、执行语义和监控的单个工件来缩小这一差距。在编译时,指定一类受限制的图表来 生成可重用的自动化,其合同(先决条件、后置条件和组合义务)需要在进入共享库之前 进行校对检查。 在运行时,持久引擎将结果记录在仅附加事件日志中,并可以在系统边 界强制执行契约,支持重播、重试和审核。 泳道使信任边界变得明确,将经过验证的逻 辑与外部系统、人类判断和人工智能决策分开。三个临床中心为期一年的试点执行了 8,72 8 个队列注册工作流程,在没有经过验证的核心子系统的早期原型下,完成率为 97.08%( 观察到的故障仅限于外部集成)。 这里描述的正式语义和经过验证的准入已被指定并且 正在积极开发中。对已验证核心的评估保留给后续论文。

一、简介 代理人工智能工作流程在多步骤流程中存在高错误率,其中错误会跨步骤复合。在步骤故障独立且每步 骤可靠性相同的理想化模型下,每步骤可靠性为 90% 的 10 步工作流程的整体可靠性约为 35%(自 0.910 ≈0.35 起),这意味着大约 65% 的工作流程会失败。 为了在同一模型下达到 90% 的整体可靠性 ,每个步骤的可靠性必须约为 99%(自 0.9910 ≈0.90 起)。这些假设在实践中很少完全成立:真实的 工作流程表现出相关的故障(共享上游中断)和缓解行为(重试、人工回退),因此端到端速率可能比 iid 界限预测的更差或更好。定性的观点是:每步的小错误率在较长的工作流程中迅速累积,使得传统 方法不足以满足关键任务应用程序的需要。 图流是

[Source page 2]

旨在通过将规划转变为图表和合同,然后在具有可审计跟踪的持久语义下执行这些图表来提高代理可靠 性。

这个问题在关键任务领域非常严重。医疗保健领域备受瞩目的部署一再证明,在基准测试中表现良好 的人工智能系统一旦与真实的临床工作流程集成,就会失败:IBM Watson for Oncology 在大量投资后未 能实现有意义的临床部署,MD Anderson 因集成问题和与真实临床数据不一致而终止了其旗舰合作伙伴 关系 [1], [2]。 更广泛地说,Raji 等人。 文档表明,许多已部署的人工智能系统根本无法在受控环境之 外工作,跨案例研究制定了功能故障分类法,并认为功能的举证责任应由部署者而不是用户承担[3]。特 别是在医疗人工智能领域,信任取决于安全开发、验证和操作的专业知识。已部署系统的故障可能会削 弱公众对技术和采用该技术的机构的信心 [4]。 最近对大型语言模型的评估强化了这种担忧:在癌症神 话基准测试中,该基准测试包含错误预设的患者问题,法学硕士经常无法纠正危险的误解,

使得它们在无人监督的临床使用中不可靠[5]。医疗保健聊天机器人尤其需要仔细关注人机交互设计和透 明度,而不仅仅是模型准确性 [6]。 相同类别的故障、遗留系统集成、数据质量差距以及自动化和人工 步骤之间的不一致假设,在客户服务、制造和物流部署中反复出现[3],并在航空公司聊天机器人错误信 息等事件中公开出现,当法庭要求承运人对其聊天机器人的错误退款声明负责时,这些事件产生了法律 责任[7]。

这些失败表明,代理人工智能工作流程需要额外的验证、监控和集成功能,才能在关键任务部署中安 全运行,其中准确性至关重要,错误可能会造成严重后果。一个基本问题是许多代理工作流程是不确定 的:给定相同的输入,由于人工智能模型的可变性,它们可能会产生不同的输出,

导致不一致或随机决策。 这种非决定论使得验证, 调试和可靠性保证极其困难。 确定性提高了可重复性和调试能力,但它本身并不意味着语义正确性或 领域有效性。 传统的低代码平台在运行时验证工作流程,在关键领域部署人工智能生成的工作流程时 会产生额外的风险。

对于代理人工智能来说,可靠性差距通常是规划差距。智能体必须从自然语言中推断出多步骤过程、 选择工具、排序操作并从故障中恢复,使行为对提示变化、模型随机性和隐含假设敏感。 在 GraphFlo w 中,代理操作仅限于创作、选择、参数化和启动预先批准的工作流程,而执行则由工作流程运行时执 行。这将代理工作从临时工具调用规划转变为工作流创作和调用:代理提出或选择图表,绑定队列和参 数,并在图表的语义下启动执行。

GraphFlow 的架构通过三个相互关联的支柱将人类专业知识和人工智能驱动的自动化联系起来。核心 见解是人类和人工智能具有互补的优势:人类擅长战略判断、上下文理解以及注意到系统级别的错误, 而现代模型擅长在大型数据集中进行模式密集型转换、综合和异常检测[8]、[9]、[10]。 在实践中,许 多人机交互系统仍然会失败,因为它们助长了自动化偏见,即人们过度信任机器输出并脱离严格审查[11 ]、[12]。 GraphFlow 旨在让人类处于正确层的循环中:人类通过检查图表、契约和边界来验证意图、范 围和流程结构,而运行时则确定性地执行这些图表并生成可审计的跟踪。

[Source page 3]

GraphFlow 植根于系统思维:当责任和假设隐含时,可靠性故障通常源于工具、团队和交接之间的边 界。通过泳道(运行时、外部系统、人工智能和人类)明确职责,工作流程可以作为端到端系统而不是 孤立步骤的集合进行审查[13]。

1.1.两种执行模式一览 GraphFlow 支持两种执行模式,在本文中进行了区分:

• 已验证核心(编译时)。一类受限制的非循环和顺序图表,经过验证的节点仅限于用于静态推理 的通道。这些编译成可重用的自动化,其契约(前置条件、后置条件、组合义务)必须在自动化 被允许进入共享库之前进行校对检查。

• 耐用的运行时间。完整的生产图可能包括长时间运行的行为、重试、等待和受控周期(例如,从 决策回到较早步骤的重试循环)。这些在持久引擎下执行,该引擎在仅附加事件日志中记录非确 定性结果,支持确定性重播和可选的边界运行时合同执行。

已验证的核心是运行时可以执行的子集:每个已验证的核心自动化也可以在持久引擎下运行,但只有非 循环的顺序图才有资格获得已验证的核心准入。本文中的示例都进行了相应的标记,以便读者一眼就能 看出它们说明的是哪种模式。附录 D 中给出了两种模式的完整语义。

1.2.相关工作 GraphFlow 建立在工作流编排、持久执行、形式化方法和流程建模方面的大量先前工作的基础上。本节 概述了本文的背景,然后说明 GraphFlow 添加了哪些内容。

1.2.1.现有技术 耐用的执行引擎。诸如 Temporal [14] 之类的系统将工作流视为针对仅附加事件日志运行的代码,因此 工作流通过从日志中确定性地重播来承受重新启动、重试和长时间等待。持久执行产生可重复性和操作 稳健性,但其本身并不能为给定域建立语义正确性。

工作流程参考模型和模式。工作流管理联盟参考模型 [15] 和工作流模式目录 [16] 定义了控制流词汇( 序列、并行拆分、

延迟选择、异常处理)在现代引擎中反复出现。这些仍然是工作流运行时必须支持的有用分类。

云状态机和 DAG 调度程序。 AWS Step Functions [17] 提供具有内置重试、超时和错误处理功能的托 管状态机服务。 Apache Airflow [18] 推广了用于预定数据管道的有向无环图 (DAG) 模式,并具有强大的 测试和监控生态系统。两者的目标都是操作执行而不是形式验证。

BPMN 和企业流程建模。 BPMN 2.0 [19] 和 Camunda [20] 等引擎为业务流程提供了标准化的图形表示 法,广泛应用于受监管的行业,因为图表可供领域专家和工程师阅读。 BPMN 强调治理和可审计性, 但不产生机器可检查的正确性证明。

合同和携带证明的代码。 霍尔逻辑[21]引入了前置条件、后置条件、 和组合推理作为证明程序正确性的基础。 携带证明的代码 [22] 将此模式扩展到移动代码,将机器可检 查的证明附加到编译的工件上,以便

[Source page 4]

消费者可以在不信任生产者的情况下验证它们。 GraphFlow 在其自动化中应用了相同的模式:每个自动 化都承担着证明义务,在进入共享库之前必须履行这些义务。

代理人工智能可靠性。 最近的工作强调了多步骤代理工作流程的复合错误率[23]。对人类与人工智能 交互的研究表明,当审阅者脱离时,自动化偏见和过度信任会侵蚀人机交互的保障措施 [11]、[12]。

1.2.2.定位 我们并不声称在持久执行、重试、计时器、人机循环步骤或可视化工作流建模方面具有新颖性。 Graph Flow 的贡献是将图表视为可执行规范,生成可审查的工件和机器可检查的证明义务,使工作流程同时 可操作和可验证。

具体来说,GraphFlow 的贡献是:

• 图即规范:工作流结构、执行语义、 和监控,减少图表代码漂移。 • 两种正确性保证模式:可重用自动化的编译时验证, 以及通过具有确定性重放的持久执行来执行运行时强制。 • 生成的工件:适用于标准工程工作流程的可审查、版本化代码和测试,支持代码审查以及与现有 开发实践的集成。

• 证明工件:每个自动化的机器可检查的证明义务,由证明助理验证,确保正确性声明得到正式验 证的支持。

• 契约优先组合:requires/ensures 和组合检查作为一流的工作流程构造,从而实现经过验证的自 动化的安全重用和组合。

• 代理工作流基础:工作流是代理选择和执行的一流可执行工件,通过将流程结构转移到图表、合 同和持久语义中来减少提示级别的可变性。

GraphFlow 与现有工作流系统的不同之处主要在于什么被视为权威、什么被验证以及如何对边界假设进 行建模。它以三种方式移动比较轴:

• 带有证明的工作流自动化 [22]:图表的受限子集编译成可重用的工作流自动化,具有显式的

requires/ensures、生成的代码和测试以及机器可检查的证明义务,这些义务在进入自动化库之前 必须满足。

• 合同检查组合:组合被视为编译时正确性问题, 其中后置条件必须暗示下游先决条件,从而能够在保留假设的情况下进行重用,而不是非正式的 切换。

• 显式边界建模:泳道充当与验证相关的元数据,标记哪些节点有资格进行编译时推理,以及哪些 交互是外部或人类假设,需要接受运行时执行和审核。形式上,泳道由从图节点到泳道的标记函 数 λ: V→L 表示(参见附录 D.3)。

[Source page 5]

比较表

System Execution Verification Temporal [14] Durable replay Reproducibility + durability AWS Step Functions [17] Managed state machine Operational guarantees Apache Airflow [18] Scheduled DAG runs Testing/monitoring culture BPMN engines [19], [20] Token-flow/state Governance + auditability GraphFlow (this paper) Verified generation + durable runtime Formal specifications + formal verification

确定性的重播和持久性提供了可重复性和强大的操作行为。 形式验证提供与规范相关的语义保证(契 约、语义和证明义务)。 GraphFlow 将它们视为互补:确定性支持调试和可审计性,而验证则支持正确 性声明。

1.3. GraphFlow 的三大支柱 GraphFlow 的架构通过三个相互关联的支柱来解决可靠性问题,每个支柱都可以防止代理 AI 工作流程 中的特定故障模式。

1.3.1.同类群组搜索 群组搜索通过选择可审计的数据范围来修复执行边界。数据湖架构支持基于图形的搜索,使用包含和排 除标准(具有/不具有特定标签的实体)来识别与工作流程标准匹配的精确群组。这种基于标签的方法 通过使群组选择变得明确、可审计和可审查来降低在错误数据集上执行的风险。对于代理人工智能来说 ,这将数据范围选择从隐式提示转变为可以审查和监控的可重用定义。

直观上,队列只是“与查询匹配的资源集”,例如“2025 财年计划但尚未完成的所有销售报告”。下 面的形式主义命名了这些部分,以便我们可以准确地推理它们。

群组 Θ 是对租户资源范围 Ξ 进行查询的结果。查询 Q∈Q 是一对 (ρ, Φ),选择与一组过滤器 Φ 匹配 的给定资源类型 ρ(从类型集 ΣΞ 中提取)的资源,并通过评估函数 q 评估群组 Θ ⊆Ξ:

Q= (ρ, Φ), q: Q→Θ, Θ ⊆Ξ

下面是用 GraphFlow 语言 (GFL) 编写的示例,GFL 是我们用于定义核心结构的基于文本的语言:

query "Sales Reports Pending": description: | Pending sales reports for FY 2025

resource-type: :report ext-type: "SalesReport"

filters: - with: :scheduled - without: :completed - field: :date1 operator: :gte

[Source page 6]

value: "2025-01-01" - field: :date1 operator: :lt value: "2026-01-01"

1.3.2.正式自动化 形式自动化在形式语义下执行工作流程图,将其编译为可重用的自动化,并具有经过验证的合同和检查 的组合。确定性重放支持再现性,但正确性来自契约和验证。

直观上,GraphFlow 图是一个有向图,其节点是工作流程步骤(任务、决策、 外部调用等),其边缘是顺序或控制流转换,并用元数据进行注释,例如泳道分配、节点类型和操作绑 定。编译器将满足结构限制(符合验证者资格的通道中的非循环、顺序、经过验证的节点)的图转换为 具有机器检查合约的可重用自动化。下面的符号命名了这些部分。

编译器C︀将可编译图D(从允许集Dc绘制)映射到自动化A。每个图都包含一个具有节点 V 和边 E 的 有向图 G= (V, E),以及用于泳道、节点类型、布局和操作绑定的元数据分配 μ 的元组。正式定义见 附录D.3:

A= C︀(D), D∈Dc, D= (G, μ), G= (V, E)

GraphFlow 运行时中的可执行工件是图表 D、集成 I 和自动化 A:

X= D∪I∪A

触发器 K= (⨀, Ω) 将可执行工件 ⨀∈X 与绑定 Ω 配对,绑定 Ω 的源队列是 Θ,其调用目标是图表 D (即 Ωsource = Θ 和 Ωcalls = D)。触发器为队列中的每个成员 ξ 调用其目标:

∀ξ∈Θ : calls(⨀)

下面是用 GFL 编写的运行时模式图的示例。请注意第 4 行 (:no--> 1) 决策中的后沿,该后沿将被拒绝 的报告路由回开头。具有此类循环的图在持久运行时下执行,但不符合编译时验证核心准入的条件,这 需要非循环性(请参阅“验证模型”)。附录 A 中提供了一个适合验证的较小非循环示例。

diagram [blueprint] "Sales Report Submission Process": description: | Process for submitting sales reports

swimlanes: - "Sales" - "COO" - "Accounting"

model: 1. [task] "Fill out Sales report" @sales --> 2: action: calls: (:submit-report) 2. [report] "Sales Report" @sales --> 3:

[Source page 7]

ext-type: "SalesReport" 3. [meeting] "Review Report" @accounting --> 4: assigned: [:coo, :sales] action: calls: (:schedule-meeting) 4. [decision] "Approve?" @coo :yes--> 5 :no--> 1: action: calls: (:request-approval { .yes: (:eq $.submitted :approved) }) 5. [task] "Submit to accounting" @accounting: action: calls: (:send-email)

## 附录 A 中提供了经过验证的核心合格(非循环、顺序)图表的完整 GFL 示例,其中包含合约和数学属 性。

1.3.3.操作仪表板 操作仪表板通过可视化验证和监控结果,提供人在环验证和响应。仪表板监控跨群组的图表执行状态, 并使用相同的群组搜索功能进行监控,创建一个闭环系统,其中群组识别、执行和监控共享相同的底层 数据模型。

## 指标随着时间的推移聚合查询结果:

## M= (Q, ⊕), ⊕∈ΣM

## 其中 M 按计划计算 ⊕ 和 ΣM= {count, sum, avg}。

## 下面是用 GFL 编写的示例:

metric "Sales Reports Count": description: | Count of pending Sales reports over time

query: :sales-reports-pending aggregation: :count

## 图表即规范模型通过共享符号统一了三个支柱:

K → source Q→ cohort Θ → calls D → monitor M

## 触发器 K 具有源查询 Q,用于识别同类群组 Θ,为每个 ξ∈Θ 调用图表 D,指标 M 通过相同的查询基 础设施监控同一同类群组。

## 1.4.系统架构 GraphFlow 将规范、验证、执行和用户交互分离为不同的组件,以保持编译时保证和运行时持久性独立 。

术语: • 正式规范 = GFL 语义 + 合约 • 正式验证 = 图书馆入场的校对义务 • 持久执行 = 事件日志重放 + 操作执行

[Source page 8]

1.5.验证模型:编译时和运行时保证 GraphFlow 将编译时验证与运行时执行分开。正式的自动化提供经过验证的组件,可供队列搜索和操作 仪表板重复使用。保证是通过编译时验证的内容与运行时强制执行的内容来定义的:

经验证的核心自动化(编译时验证):非循环和顺序图的受限子集,其经过验证的节点位于用于静态 推理的通道中。这些编译成可重用的自动化,具有明确的 requires/ensures、生成的代码和测试以及在 进入自动化库之前必须接受的证明义务。每个承认的自动化都根据正式语义和规定的行动假设对其声明 的合同进行正式验证(附录 D)。

持久的运行时工作流程(运行时强制):完整的生产图可能包括长时间运行的行为、重试、等待和受 控周期。 这些在持久引擎下执行,该引擎在仅附加事件日志中记录不确定性结果,并且在启用时可以 在边界强制执行合同。 当工作流逻辑使用的所有非确定性结果都记录在事件日志中时,GraphFlow 保 证确定性重放。 重播从日志中读取而不是咨询不确定的来源。

这些模式之间的边界在图中通过泳道是明确的:进入 "external"、"human" 或 "AI" 通道的节点被视为 效果边界,其结果是记录用于重放的假设,并可选地由运行时防护进行验证。外部 API、人类决策和人 工智能决策通过显式合约和幂等协议(如果可用)建模为假设。 在整篇论文中,我们将这些称为正确 性保证的两种模式:编译时验证的核心和运行时强制的保证。对于代理自动化,这两种模式区分代理可 以安全调用的可重用、规范支持的功能(经过验证的核心自动化)和由于与有效系统和人类判断交互而 需要显式监视和治理的工作流。

1.5.1.保证 GraphFlow 的保证是相对于显式合约和形式语义的语义保证,而不是重播的正确性。

担保(范围): • 编译时(库准入):工作流自动化语义的契约健全性(附录 D)。 组合兼容性(后置条件意味着 下游先决条件)。

结构上的可接受性(例如,拒绝循环)。经过验证的核心准入需要经过验证的车道分配、结构限 制和可接受的证明义务。

• 运行时(持久执行):固定初始状态 + 事件日志的确定性重播(附录 D)。 在规定的幂等性假 设下重试安全性。 合约和不变量的可选边界守卫。

非目标:确定性提高了可审计性,但并不意味着领域真相。外部系统、人工智能和人类判断仍然是假设 。

1.6.人在环和边界建模 GraphFlow 使人类责任变得明确而不是隐含。泳道将每个节点分类为运行时、外部系统、人工智能或人 类,这决定了 (1) 可以验证哪些内容,(2) 必须记录哪些内容以供重播,以及 (3) 需要批准或检查点的位 置。这使判断保持在正确的层:人类验证意图并批准边界操作,而运行时则执行

[Source page 9]

确定性地绘制图表并生成可审计的跟踪。 升级是一流的行为(暂停/批准/路由),因此失败或违反合 同成为可审查的事件,而不是无声的漂移。

1.7.设计 以下部分详细介绍了核心技术组件和执行模型。

1.7.1.代理循环 我们在迭代决策过程的标准意义上使用“代理”,该过程观察系统、维护内部状态并选择操作。让st表 示步骤t的环境状态。代理接收观察值ot= Obs(st)并维护内部记忆状态mt。给定 (ot, mt),代理根据策 略 π 选择操作 at:

at= π(ot, mt)

执行 at 后,环境转换到新状态 st+1 并且代理更新内存:

mt+1 = U(mt, ot, at)

在 GraphFlow 中,代理的操作针对工作流程工件进行操作,而不是针对任意工具调用序列。 在每一回合,代理可以 (1) 从存储库检索相关蓝图,(2) 提出新图表或有界编辑,(3) 绑定队列和参数, 以及 (4) 启动运行(一次性)或部署计划/后台自动化。节点的执行由 GraphFlow 运行时在所选图表下执 行。除非图中有明确的 AI 节点,否则不会调用代理来决定下一步。

at∈{retrieve, author, edit, bind, launch, deploy}

因此,控制流是由所选图表定义的,而不确定性仅限于明确的边界节点(外部系统、人工智能和人类判 断),其结果被记录以供审计和重放。

1.7.2.代理模式:创作与调用 GraphFlow 在两种模式下使用相同的代理循环。 在创作模式下,代理的行为就像顾问:它帮助起草或 完善图表,建议预先批准的自动化,并帮助定义安全操作所需的队列和仪表板检查。在调用模式下,代 理将自然语言请求解析为现有批准的图表、绑定参数并启动一次性运行。在这两种模式下,代理的自由 都仅限于存储库支持的工作流程和有限的编辑。运行时引擎执行工作流。

1.7.3。代理集成:流程选择与流程综合 GraphFlow 旨在作为在集成密集型领域中运行的代理系统的经过验证的执行框架。关键的转变是代理不 会临时综合工作流程。反而,

他们选择现有图表或提出有界修改、绑定输入并在正式语义下执行。 这通过稳定控制流、隔离显式边 界的不确定性以及生成适合审计和人工审查的可重播执行跟踪来减少行为差异。

1.7.4。图式规范架构 可视化图表是执行规范:生成的工件和持久的运行时行为是从它机械地派生出来的。

该架构旨在减少漂移并提高可审查性:

[Source page 10]

• 生成的工件是从图表中机械地导出的。 • 对于长时间运行的实例,运行时直接执行图语义。 • 人类将图表视为一流的工件,而不是仅仅依赖人工智能生成的工作流程结构。

1.7.4.1。规范工件和执行模式 GraphFlow 支持两种执行路径,均由相同的图定义驱动。 这些执行路径与“验证模型”中描述的正确 性保证模式(编译时验证与运行时强制)正交:

• 代码生成:对于成为经过验证的自动化的图表,GraphFlow 生成成为可部署执行工件的代码(和 证明义务)。该图仍然是事实的来源。对行为的任何更改都需要从更新的图表中重新生成工件。

• 持久运行时执行:对于长时间运行的实例(包括运行时周期、重试和检查点),运行时引擎使用 事件日志执行图语义。该模式优先考虑持久性和可观察性,而不是最小的运行时占用空间。

1.7.4.2。部署模式 GraphFlow 可以通过两种主要方式部署:

• 本地部署(小规模):作为小规模工作流程和验证的开发人员工具,在本地运行和迭代图表。

• 云部署(大规模):将 GraphFlow 作为具有持久执行、操作仪表板和租户/工作空间隔离的多租户 服务运行。

图是配备有分配函数(附录D)的有向图G= (V, E),例如泳道分配λ: V→L。泳道是语义分类(例如 ,运行时、外部系统、人类),用于确定验证资格和审计要求。已验证通道中的节点由验证者解释,而 边界通道中的节点被视为有效步骤,其结果被记录以供重放,并且可以由运行时守卫进行验证。

执行语义是在图表的图形结构上定义的。

节点类型(运行时·编译时): • 任务 − 工作项·本地计算 • 会议−协调·外部系统调用 • 报告 − 信息工件·内存中值 • 对象 − 物理实体/材料·持久存储 • 决策 − 决策点·条件分支 • 队列 − 有序队列 · 迭代/循环 • 里程碑 − 阶段标记 · 返回/最终输出 • wait − 延迟/中断 · 延迟/事件监听器 • 图 − 运行另一个图 · 模块调用

节点可能包含用于分解/迭代的子图(嵌套模型)。所有节点都被分配到确定验证资格和责任的泳道。

边缘类型: • 顺序流 − 至 • 控制流 − 是,否,也许

运行时确定性由事件日志提供(参见“验证模型”)。

[Source page 11]

由于图表是权威的执行规范,因此生成的代码和运行时行为与可视化模型保持机械同步。这随着时间 的推移保留了可审查性,并允许人类和自动化工具使用相同的工件来推理工作流行为(请参阅附录 C 的 可视化示例)。

1.7.5。可扩展性和执行 验证成本随图大小和谓词复杂性而变化。 启用后,验证检查将占主导地位。 运行时成本主要由外部 I/ O 和事件日志增长(大致与执行的步骤成正比)决定。 实际限制由 CI 超时和内存预算设置。 大型部 署需要背压(并发和速率限制)和可观察性。 运行时提供仅附加事件日志、检查点、重试和确定性重 放,通过幂等键跳过先前执行的效果。

1.8.代理创作、调用和信任边界 在代理环境中,GraphFlow 将自主权限制在可审查的工作流模型中。代理不会生成任意的工具调用序列 ,而是选择现有的工作流程图(或提出有界编辑),提供队列输入和阈值等参数,并在图的语义下执行 它。不确定性仅限于代表外部系统、人类判断或显式人工智能决策节点的显式边界节点。控制流保持稳 定、可审计和可重播。

对于一次性请求(例如,“向客户 X 发送提案”),代理会将请求与批准的图表相匹配,填写所需参 数,然后启动单次运行。由此产生的执行是持久的、经过审计的和可重播的,具有与预定自动化相同的 操作保证。

GraphFlow 将人工智能视为不受信任的助手:它可能会提出图表和合同,但进入自动化库需要机械检 查(以及启用时的证明)。编译时验证的核心和运行时强制保证之间的边界在“验证模型”中定义。

1.8.1.什么是有保证的(什么是没有保证的) GraphFlow 最强有力的主张是相对于显式规范(契约 + 形式语义)的语义保证,而不是重播的正确性。

保证的范围在“验证模型”中定义,并在附录 D 中正式规定。编译时保证仅适用于库中允许的经过验 证的核心自动化。运行时保证适用于具有确定性重播和可选边界防护的持久执行。外部系统,

人工智能和人类决策仍然保留记录以供审计和重播的假设。

1.8.2.形式化模型和 AI 创作 附录 D 给出了涵盖上述主张的正式语义和定理陈述。本文的高级保证陈述应被解读为“相对于所陈述 的语义和假设的正确性”,而不是关于外部系统、人工智能或人类决策的正确性的主张。

• AI 可能会提出:图结构、requires/ensures、不变量、边界防护和重构。

• 系统必须进行机械验证:解析和输入、验证核心可受理性、合同和组合义务,以及(启用时)承 认的自动化的证明辅助检查义务。

[Source page 12]

• 人类仍然负责:意图验证、合约的域正确性以及有关启用运行时检查、批准和部署的操作选择, 因此不正确的提案会在编译时被拒绝,或者因显式违反合约而失败。

1.9.测试和运营保证 • 验证为已验证的核心建立与形式语义和声明契约相关的属性。

• 基于属性的测试在大输入空间上练习可执行语义,补充了实际覆盖率和回归阻力的证明[24]。

• 监控和仪表板验证实时队列的分布期望、数据新鲜度和运行时不变量,支持人在环监督,而不将 人类判断视为可证明的步骤。

对于关键任务部署,这种组合是实用的:证明限制了经过验证的核心,重放和日志使执行可重现,并且 监控捕获违反现实世界假设的情况。

1.10.故障模式和限制 GraphFlow 提高了可靠性,但关键任务部署必须考虑工作流语义之外的故障模式。

• 糟糕的规范:不正确或不完整的合同可能会产生对于该领域来说是错误的“已验证”行为。

• 数据质量和陈旧性:不正确或陈旧的数据可以推动正确的执行而不是错误的事实。 • 外部集成行为:部分失败、不一致的第三方语义和非幂等端点可能违反假设。

• 人为决策错误:批准可能是错误的。必须设计升级和审查政策来管理这种风险。

GraphFlow 的设计通过显式边界建模、审计跟踪、运行时防护和操作控制来减轻(但并未消除)这些风 险。

1.11.安全与信任模型 GraphFlow 的设计采取保守的态度来实现关键任务自动化。该架构的目标是与 NIST SP 800-53(中等基 线)控制系列保持一致,作为设计参考 25。

信任边界:

• 用户/UI:不受信任的输入。更改经过身份验证、授权和审核。 • AI助手:不可信。仅产生建议。 • 生成器 + 验证程序:可信构建步骤。仅当检查(以及证明,启用时)通过时才发出工件。

• 运行时引擎:值得信赖,可以强制实施隔离、持久性和审计日志记录。 • 外部系统:不受信任。被视为假设并可选择在运行时进行保护。

核心运营假设:

• 跨存储和执行强制执行租户/工作区隔离。 • 秘密在运行时在最低权限上下文中解析,并且不会嵌入到生成的工件中。

[Source page 13]

• 生成的工件被视为供应链输入:经过审查、版本化和可重复地重新生成。

1.12.评估计划 本文重点讨论架构和验证范围。我们使用两种互补的方法来评估 GraphFlow:(1)来自生产试点的经 验证据(经验评估)和(2)针对经过充分验证的系统的前瞻性测量计划(评估计划)。

• 预防的错误类别:违反合同行为变成明显的失败。成分不匹配在进入自动化库之前会被拒绝。已 验证核心限制可防止不受支持的结构被“意外验证”。

• 成本模型:编译时成本随图大小和谓词复杂性而变化。启用后,证明检查是主要成本。运行时开 销主要由启用的保护评估决定,并且相对于外部 I/O 而言通常很小。

• 可扩展性测量:编译时检查时间与图表大小、验证检查时间与义务大小、运行时吞吐量与群组大 小、事件日志增长与执行步骤、代表性工作流程的重播性能。

1.13。实证评估 本节报告了早期 GraphFlow 原型为期一年的试点部署的观察结果, 评估图表规范方法在实际临床工作流程中的可行性。该试点在实践中展示了持久执行、明确的边界建模 和故障定位。部署的工作流程在附录 B 中的 GFL 中进行了重构,并在附录 C 中给出了相应的可视化图 表。

1.13.1.部署环境 该试点项目于 2025 年 1 月至 2025 年 12 月在三个匿名临床中心运行,每个中心在不同的组织和工作流 程条件下运行:

• 诊所 α(远程医疗实践):在整个研究期间(2025 年 1 月至 12 月)活跃。 • 诊所 β(家庭医学诊所):于 2025 年 10 月开业。 • 诊所 γ(大型多部门医疗保健组织内的单一临床地点):于 2025 年 10 月投入使用。

所有工作流程均与生产电子健康记录 (EHR) 系统集成。 该试点项目使用了队列注册模型,其中登记在 诊所活跃队列中的每位患者都恰好绑定到一个工作流程运行(请参阅“队列搜索”)。在整个部署期间 ,登记了 8,728 名不同的患者,产生了 8,728 次不同的工作流程运行。患者和运行之间的一对一映射是 有意设计的,而不是巧合。每个报告的运行都使用初始 EHR 订单创建调用作为其检测完成门。 下游临 床行动和有条件的后续订单在操作上存在,但在此指标中不被计为额外的完成门。

1.13.2.工作量总结 在所有站点和活动期间,系统执行了 8,728 次工作流运行(8,473 次完成,255 次出错),每次运行的总 完成率为 97.08%(错误率为 2.92%)。我们在此评估中报告了三个相关但不同的比率:

• 每名患者入组:8,728 名患者,每名患者生成一次工作流程运行。 • 每次运行完成率:97.08%,达到最终完成状态的工作流运行比例。

[Source page 14]

• 每个边界的成功率:单独地,仪表化 EHR 订单创建边界在 97.08% 的尝试中成功完成。 每次报告 的运行都包含一次这样的门控 EHR 订单创建尝试,因此每次运行的完成和每个边界的成功在构造 上在数字上是相同的。这不应被理解为声称所有下游临床或 EHR 交互都具有相同的成功率。这些 步骤并未完全作为原型中的 GraphFlow 完成门进行检测。

由于部署周期较长,诊所 α 占执行的大部分。由于入职较晚,诊所 β 和 γ 贡献的总执行量较少,但诊 所 γ 由于组织规模和授权复杂性而表现出较高的每期执行量。诊所 γ 较低的成功率反映了多部门组织中 相同的授权复杂性,这将在“失败分析”中进一步讨论。

失败通过持久执行引擎统一记录,并代表达到错误状态的执行。

1.13.3。执行概要

Clinic Period Completed Errored Success Clinic α Jan−Dec 6,914 73 98.96% Clinic β Oct−Dec 102 0 100.00% Clinic γ Oct−Dec 1,457 182 88.90% Total − 8,473 255 97.08%

1.13.4.边界可靠性和多步失效 简介描述了多步骤工作流程中的复合失败效应。试点数据提供了对代表性外部系统边界可靠性的经验估 计:EHR 订单创建在 97.08% 的尝试中成功完成。 这从经验上证明了理想化 0.910 示例中所引入的复合 论证以实际观察到的每边界速率为基础。尽管此评估并未为护理路径中的每个步骤提供端到端节点级遥 测,但这种边界可靠性足以说明错误如何在多步骤代理工作流程中累积。

作为说明性上限,假设工作流需要 k 个边界调用,其失败是独立的并且与每次调用成功概率 p 相同地 分布。那么预期的端到端成功规模为 p^k。在此假设和观察到的边界成功率 (p = 0.9708) 下,具有 5 个此 类调用的工作流的预期成功率约为 86%,而具有 10 个调用的工作流的预期成功率约为 74%。真实的临 床工作流程很少满足严格的独立性和相同的每次调用可靠性:给定边界的故障通常是相关的(共享上游 中断、每个诊所的授权差距)或减轻的(重试、人工回退),因此实际的复合率可能比 iid 模型预测的 更差或更好。定性的观点是:每步的小错误率在较长的工作流程中迅速累积,将故障定位到明确的边界 是防止无效假设在步骤之间悄然传播的先决条件。

1.13.5。故障分析 观察到的故障绝大多数归因于外部系统行为,而不是工作流控制逻辑。常见原因包括授权失败(例如, 提供商缺乏在特定部门内下订单的权限)和上游数据完整性问题(例如重复或删除的患者记录)。

[Source page 15]

这些故障发生在明确的外部系统边界处,并被记录在执行日志中。没有失败归因于不正确的图结构或 执行语义。

1.13.6。解释和限制 该试点项目反映了早期的 GraphFlow 原型,该原型早于本文所述的正式规范和验证框架。 工作流程自 动化是从图表生成的,但证明义务、形式语义和经过验证的组合尚未实现。

因此,这些结果应解释为以下证据:

1. 将图表视为现实世界、多租户临床工作流程中的可执行规范的实用性。 2. 持久执行和事件记录在 系统边界本地化故障方面的有效性。 3. 代理工作流程中的可靠性失败往往源于外部集成和组织约束 ,而不是内部控制流程。

已部署的护理路径中的几个步骤(包括临床医生操作和后台标记作业)已在操作上执行,但未记录为 G raphFlow 节点级事件。因此,报告的成功率和失败率仅反映仪器化的外部集成边界,而不是完整的端到 端临床过程。然而,这些观察结果强调了可靠性故障在实践中实际出现的地方:在明确的系统和组织边 界处。

未来的实证评估将衡量经过验证的核心对端到端可靠性的影响, 部署合同检查的生成和组合后的验证成本和运营开销。总之,这些结果强化了本文的核心可靠性论点: 即使是适度的每边界故障率也会显着削弱多步骤工作流程的整体成功,从而激发了对明确规范、验证和 持久执行的需求。

2. 现状和路线图 本文描述了目前存在的 GraphFlow 架构:具有部分实现的运行时的指定设计、已部署的临床试验以及正 在积极开发的正式验证框架。以下部分详细介绍了已实施、指定和即将推出的内容。

2.1.今天实施 • GraphFlow 语言 (GFL),用于创作图表、查询、指标和触发器。 • 具有仅附加事件日志、确定性重播、重试和幂等执行的持久运行时执行。

• 由相同查询基础设施支持的群组搜索和操作仪表板。 • 运行时基于泳道的边界建模,外部、人类和人工智能边界的结果记录为审计质量事件。

• 为期一年的多租户临床试点,其结果在“实证评估”中报告。

2.2.已指定且正在积极开发中 • 编译时子集的形式语义(附录 D)。 • requires/ensures 沿图边缘的合同检查和组合义务。 • 经过验证的核心自动化的验证检查准入。 • 从可接受的图表中发出代码和证明义务的生成器。 • 履行义务的证明协助整合。

[Source page 16]

2.3.即将推出 • 计划于 2026 年在试点地点生产部署经过验证的核心。 • 端到端实证评估,将经过验证的核心自动化与本文中测量的未经验证的原型进行比较。

• 验证时间、校对成本和运行时开销的可扩展性测量,作为图表大小和谓词复杂性的函数。

• 包含这些实证结果的后续论文。

因此,本文中的正确性主张应被理解为关于架构及其形式语义的主张,而不是关于生产部署的经过验证 的核心的经验主张。 这里报告的试点数字反映了预验证原型,应被解释为图表规范和持久执行层实用 性的证据,而不是尚未投入生产的验证层的证据。

三、结论 GraphFlow 通过将规划从临时工具调用序列转变为具有明确范围、语义和假设的图表即规范工件,提高 了代理自动化的可靠性。正式规范(GFL 语义和契约)可以验证可重用自动化的生成,

因此,代理主要从存储库中选择和参数化预先批准的流程,而不是即时合成多步骤计划。

在运行时,持久执行提供确定性重放和可审计跟踪,而泳道通过将经过验证的逻辑与外部、人类和人 工智能判断分开,使信任边界变得明确。这使人类处于正确的位置,将不确定性定位在清晰的边界节点 ,并将可靠性转变为基于明确规范、可检查假设和持久执行的工程学科。

## 4. 参考文献

## 4.1.外部参考

参考书目 [1] C. Schmidt,“MD Anderson 与 IBM Watson 决裂,提出有关肿瘤学人工智能的问题”, JNCI: Journal of the National Cancer Institute,卷。 109,没有。 5,p。 djx113,2017,doi:10.1093/j nci/djx113。 [2] E. Strickland,“IBM Watson 在人工智能医疗保健方面如何过度承诺和兑现不足”。 [ 在线的]。 可用:https://spectrum.ieee.org/how-ibm-watson-overpromised-and-underdelivered-on-ai-health-car e [3] I. D. Raji、I. E. Kumar、A. Horowitz 和 A. D. Selbst,“AI 功能的谬误”,arXiv preprint arXiv:2206.09511,2022 年,[在线]。 网址:https://arxiv.org/abs/2206.09511 [4] T. P. Quinn、M. Senadeera、S. Jacobs、S. Coghlan 和 V. Le,“信任与医疗人工智能:我们面临的挑战以及克服这些挑战 所需的专业知识”,arXiv preprint arXiv:2008.07734,2020 年,[在线]。 可用:https://arxiv.org/abs/20 08.07734 [5] W. B. Zhu et al.,“癌症神话:利用错误预设评估针对患者问题的大型语言模型”, arXiv preprint arXiv:2504.11373,2025 年,[在线]。 可用:https://arxiv。组织/abs/2504.11373

[Source page 17]

[6] M. Jovanovi�、M. Baez 和 F. Casati,“聊天机器人作为对话式医疗服务”,arXiv preprint arXiv:2011.03969,2020 年,[在线]。 可用:https://arxiv.org/abs/2011.03969 [7] C. C. Rivers, “莫法特诉加拿大航空公司”。 [在线的]。可用:https://canlii.ca/t/k2spq [8] M. Mitchell, Artificial Intelligence: A Guide for Thinking Humans。 Farrar, Straus, Giroux, 2019。 [9] F. Chollet,“ 论智力的测量”,arXiv preprint arXiv:1911.01547,2019,[在线]。 可用:https://arxiv.org/abs/1911.0 1547 [10] Apple 机器学习研究,“思维的幻觉:通过问题复杂性的视角理解推理模型的优点和局限性。 ” [在线的]。可用:https://machinelearning.apple.com/research/illusion-of-thinking [11] R. Parasuraman 和 V. Riley,“人类与自动化:使用、误用、废弃、滥用”,Human Factors,卷。 39,没有。 2,第 230–2 53 页,1997 年,doi:10.1518/001872097778543886。 [12] S. Amershi et al.,“人机交互指南”,载于 Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems,ACM,2 019 年,第 1-13 页。 DOI:10.1145/3290605.3300233。 [13] W.E.戴明, The New Economics for Industry, Government, Education。麻省理工学院出版社,1993 年。[14]“时 间:持久执行。” [在线的]。可用:https://docs.temporal.io/temporal [15] D. Hollingsworth,“工作流管理 联盟:工作流参考模型”,技术报告 TC0-3,1995 年。[在线]。 可用:https://wfmc.org/wp-content/uploa ds/2022/09/tc003v 11.pdf [16] W. M. P. van der Aalst、A. H. M. ter Hofstede、B. Kiepuszewski 和 A. P. Barro s,“工作流程模式”,Distributed and Parallel Databases,卷。 14、没有。 1,第 5-51 页,2003 年 ,doi:10.1023/A:1022883727209。 [17]“AWS Step Functions”。 [在线的]。可用:https://aws.amazon. com/step-functions/ [18]“Apache Airflow”。 [在线的]。可用:https://airflow.apache.org/ [19]“业务流程 模型和符号 (BPMN) 2.0 版。” [在线的]。可用:https://www. omg.org/spec/BPMN/2.0/ [20]“Camunda 平 台。” [在线的]。可用:https://camunda.com/ [21] C. A. R. Hoare,“计算机编程的公理基础”, Communications of the ACM,卷。 12、没有。 10,第 576–583 页,1969 年,doi:10.1145/363235.363 259。 [22] G. C. Necula,“携带证明代码”,Proceedings of the 24th ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (POPL),ACM,1997 年,第 106-119 页。 号 码:10.1145/263699.263712。 [23] M. Kleppmann,“预测:人工智能将使形式验证成为主流。” [在线 的]。可用:https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html [24] K. Claessen 和 J. Hughe s,“QuickCheck:用于 Haskell 程序随机测试的轻量级工具”, Proceedings of the 2000 ACM SIGPLAN International Conference on Functional Programming (ICFP),ACM,2000 年,第 268-279 页。 doi:10.1145/351240.351266。

[Source page 18]

[25] National Institute of Standards and Technology, “Security and Privacy Controls for Information Systems and Organizations,” technical report NIST Special Publication 800-53 Revision 5, 2020. doi: 10.6028/NIST.SP.800-53r5.

[Source page 19]

## 附录 A:GraphFlow 语言示例 以下是一个 GFL 示例,演示了具有数学属性的形式验证:

# GraphFlow Language (GFL) Example - Minimal Non-Trivial Verified Workflow # Demonstrates verification, composition, and assumptions

diagram [blueprint] :calculate-sum-of-squares-bounded "Calculate Sum of Squares (Bounded)": description: | Calculates the sum of squares for two values: a2 + b2. Demonstrates formal verification with contracts, branching, and an explicit assumption boundary.

swimlanes: - "System": width: 2

inputs: { .a: :number .b: :number }

outputs: { .sum: :number }

# Preconditions requires: - (:ne $.a null) - (:ne $.b null)

# Postconditions ensures: - (:gte $.return.sum 0)

properties: - (:is-deterministic $.return.sum) - (:is-total) - (:is-commutative $.a $.b)

variables: $.aSquared: 0 $.bSquared: 0

model: 1. [task] "Square a" @system --> 3: action: calls: (:multiply { .a: $.a .b: $.a }) assigns: $.aSquared ensures: (:gte $.aSquared 0)

2. [task] "Square b" @system --> 3: action: calls: (:multiply { .a: $.b .b: $.b }) assigns: $.bSquared ensures: (:gte $.bSquared 0)

3. [milestone] "Sum Squares" @system --> 4: requires: (:and (:ne $.aSquared null) (:ne $.bSquared null)) action: calls: (:add { .a: $.aSquared .b: $.bSquared }) assigns: $.sum ensures: (:gte $.sum 0)

4. [decision] "Is sum within bound?" @system :yes--> 5a :no--> 5b: action: calls: (:condition { .yes: (:lte $.sum 1000) })

[Source page 20]

5a. [milestone] "Return Result" @system: action: calls: (:return { .sum: $.sum }) ensures: (:lte $.return.sum 1000)

5b. [milestone] "Reject Unbounded Sum" @system: action: calls: (:throw "Sum exceeds allowed bound") # Explicit assumption boundary: properties: - (:assumed-boundary)

[Source page 21]

## 附录 B:认知测试护理途径 本附录将认知测试护理路径介绍为 2025 年试点中部署的工作流程的 GFL 重建(参见“实证评估”)。

# GraphFlow Language (GFL) - Cognitive Testing Care Pathway # # GFL reconstruction of the 2025 pilot workflow, demonstrating GraphFlow's three pillars: # cohort search, workflow automation, and operational dashboards.

# Pillar I - Cohort Search trigger "Cognitive Testing for Eligible Patients": trigger-type: :diagram description: "Enroll the eligible patients into the Cognitive Testing Care Pathway" active: true auto-start: true schedule: interval: :daily source: query: :cognitive-screening-eligible repeat: interval: :yearly calls: :cognitive-testing-care-pathway assignment: - (:assign-swimlane-contact { .swimlane: :patient .contactId: $.id }) - (:assign-swimlane-contact-by-ext-id { .swimlane: :provider .extId: $.extData.usualProviderId })

query "Cognitive Screening Eligible": description: "Look for patients with upcoming appointments eligible for a cognitive screening" resource-type: :contact ext-type: "Patient" filters: - with: :upcoming-appointment - with: :over-60 - without: :cognitive-screening-completed

# Pillar II - Formal Automation diagram "Cognitive Testing Care Pathway": description: "Test patients for cognitive impairment" swimlanes: - "Patient" - "Staff" - "Provider" - "MedFlow" - "EHR" model: 1. [task] "Order Cognitive Screening" @medflow --> 2: assigned: [:staff, :ehr] action: calls: (:create-lab-order { .orderType: "OTHER" .labOrder: "Cognitive Screening" .patientId: $.swimlanes.patient.contact.ext-id .orderingProviderId: $.swimlanes.provider.contact.ext-id }) assigns: $.order ensures: (:ne $.order null) 2. [task] "Complete Cognitive Screening" @patient --> 3: description: "Patient is able to complete this at home before their appointment" action: calls: (:send-text { .template: "cognitive-screening" .orderId: $.order.id .contact: $.swimlanes.patient.contact }) 3. [wait] "Cognitive Screening Result" @medflow --> 4: assigned: [:ehr] action: calls: (:await-with-tag { .resource: $.swimlanes.patient.contact .filters: - with: :cognitive-screening-completed }) 4. [decision] "Further testing recommended?" @provider :yes --> 5: action:

[Source page 22]

calls: (:condition { .yes: (:with-tag $.swimlanes.patient.contact :cognitive-screening-positive) }) 5. [task] "Order Cognitive Assessment" @medflow --> 6: assigned: [:staff, :ehr] action: calls: (:create-lab-order { .orderType: "OTHER" .labOrder: "Cognitive Assessment" .patientId: $.swimlanes.patient.contact.ext-id .orderingProviderId: $.swimlanes.provider.contact.ext-id }) 6. [meeting] "Proctor Cognitive Assessment" @staff --> 7: assigned: [:patient] action: calls: :next 7. [wait] "Cognitive Assessment Result" @medflow --> 8: assigned: [:staff, :ehr] action: calls: (:await-with-tag { .resource: $.swimlanes.patient.contact .filters: - with: :cognitive-assessment-completed }) 8. [decision] "Care Plan recommended?" @provider :yes --> 9: action: calls: (:condition { .yes: (:with-tag $.swimlanes.patient.contact :cognitive-assessment-positive) }) 9. [task] "Order Cognitive Care Plan" @medflow: action: calls: (:create-lab-order { .orderType: "OTHER" .labOrder: "Cognitive Care Plan" .patientId: $.swimlanes.patient.contact.ext-id .orderingProviderId: $.swimlanes.provider.contact.ext-id })

# Pillar III - Operational Dashboards query "Cognitive Screening Ordered": resource-type: :contact ext-type: "Patient" filters: - with: :cognitive-screening-ordered

query "Cognitive Screening Completed": resource-type: :contact ext-type: "Patient" filters: - with: :cognitive-screening-completed

metric "Cognitive Screening Ordered": description: "Daily count of how many screenings have been ordered" query: :cognitive-screening-ordered aggregation: :count schedule: interval: :daily

metric "Cognitive Screening Completed": description: "Daily count of how many screenings are completed" query: :cognitive-screening-completed aggregation: :count schedule: interval: :daily

[Source page 23]

附录 C:可视化工作流程示例 本附录提供了 2025 年试点中部署的认知测试护理路径的可视化表示(参见“实证评估”)。

**图 1:认知 为患者、工作人员、提供者、MedFlow 提供带泳道的主动测试护理路径 和电子病历。**

![图 1](articles/a67/images/a67-001.png)

[Source page 24]

附录 D:形式语义和定理陈述 本附录定义了陈述和解释 GraphFlow 正确性保证所需的形式语义。本文中的所有权利要求均与这些语义和本文所述的明确假设有关。

GraphFlow 使用两种不同但相关的语义:

• 编译时(代码生成):编译器允许并接受静态验证的受限图表类。 • 运行时(持久执行):基于事件日志的执行模型,支持重试、重放和长时间运行的工作流程。

D.1 正式状态 工作流执行状态被建模为从变量到值的有限映射 :

• σ: Var →Val表示工作流状态,包括输入、中间变量和输出。 • 里程碑或返回原语将最终结果写入 σreturn。

为了持久执行,运行时状态还包括事件日志:

• σR= (σ, l)其中 l 是事件 e 的仅附加序列。

D.2 核心工件 定义以下集合:

• V:节点目录(独立节点)。 • D∈D: 图表。 • I∈I: 集成。 • A∈A:工作流程自动化。 • X= D∪I∪A:GraphFlow 运行时中的可执行工件。 • P∈P:联系人(人)。

D.3 图结构 图被定义为具有关联元数据的有向图:

• 图:G= (V, E) 其中: � V⊆V 是图节点的有限 集。 � n∈V 表示图中的节点。 � n∈V 表示目录 (独立)节点。 � E⊆V× ΣE× V 是标记的边关 系。 � ΣE= {to, yes, no, maybe}

• 图表:D= (G, μ),其中 μ 是分配函数的元组: � λ: V→L 将每个节点分配给泳道(泳 道)所有者。 – Lc⊆L 指定符合验证者资格的(核心)通道。 – λassigned : V⇀2L 可选择 为节点分配额外的泳道。 � τ: V→ΣV 分配节点类型。 – ΣV= {task, meeting, report, object, decision, queue, wait, milestone, diagram} � π: V→(R× R) 分配布局坐标。 � α: V⇀A 可选择将节点与自动化操作关联起来。 � w: V⇀(R× R) 可选择分配成本/时间权重。 � δ: V⇀D 可选择指定子图。 � ψ: L⇀P 可选择将联系人分配给泳道。

令 D 为所有格式良好的图的集合。令 Dc⊆D 为编译器可接受的图的子集(非循环且无分叉并行性)。

D.4 编译时语义(大步) 编译将可接受的图表映射到可执行工件:

C︀: Dc→A∪I

让X= C︀(D)为D∈Dc。编译时的图执行由大步求值关系定义:⟨D, σ⟩⇒σ′

这意味着从初始状态 σ 执行图 D 会产生最终状态 σ′。

编译后的工件根据其源图执行:

⟨X, σ⟩⇒σ′ ⟺⟨D, σ⟩⇒σ′

组合义务沿着边 (u, s, v) ∈E 生成,其中 s∈ΣE:对于从节点 u 到节点 v 的任何边,u 的后置条件必须隐含 v 的前提条件。形式上,对于所有边 (u, s, v) ∈E 和所有状态 σ′:

∀σ′ : Ensuresu(σ′) ⇒Requiresv(σ′)

这确保了顺序组合保留了跨节点边界的正确性假设。

D.5 运行时语义(小步) 运行时执行被建模为发出事件的小步转换关系 s:

⟨n, (σ, l)⟩→(σ′, l+ e)

分配给验证者不合格通道的节点代表效果边界。正式:

[Source page 25]

• 如果是 λ(n) ∉Lc,则 n 的执行会从外部源(外部系统、人工智能或人类判断)获取其结果。 • 观察到的结果必须记录为附加到事件日志 l 的事件 e。 • 重放参考 l,而不是重新评估边界效应。

此要求确保固定初始状态和事件日志的确定性重播。

D.6 合同 正确性是相对于显式契约而言的。

每个节点或图可以声明谓词:

• Requiresn(σ)——前提条件。 • Ensuresn(σ′)— 后置条件。

谓词是工作流状态的确定性表达式,并且仅针对其语义在编译时模型中定义的节点进行解释。 边界节点未被证明是正确的。他们的结果被视为记录的假设 。

D.7 定理 以下定理为 GraphFlow 的正确性主张提供了正式基础。

定理 1(编译工件的契约健全性:部分正确性)。认为:

• 已编译的工件 X 是根据图表 D 和 X= C︀(D) 生成的。 • 所有引用的操作都是确定性的并满足其声明的契约。 • 验证者接受所有为 X 生成的证明义务。

然后,对于所有工作流程状态 σ:

如果 RequiresX(σ) 成立且 ⟨X, σ⟩⇒σ′ 成立,则 EnsuresX(σ′) 成立。

钍建立了部分正确性。终止需要单独的假设或 p 屋顶。

定理 2(确定性重播:运行时)。认为:

• 所有影响控制流的不确定结果都记录在事件日志 l 中。 • Replay 读取 l 的结果,而不是咨询外部来源。

那么重放对于固定的初始状态 σ0 和事件日志 l 是确定性的。
