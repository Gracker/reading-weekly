# DeltaBox：用毫秒级沙箱检查点/回滚扩展有状态 AI Agent

Yunpeng Dong1, Jingkai He1,2, Yuze Hou1, Dong Du1,2✉, Zhonghu Xu3, Si Yu3, Yubin Xia1,2, Haibo Chen1,2
1上海交通大学并行与分布式系统研究所
2教育部领域操作系统工程研究中心，中国
3华为技术有限公司

###### 摘要

基于 LLM 的 AI Agent 需要高频的状态探索（例如测试时的树搜索与强化学习），依赖对完整沙箱状态的快速检查点与回滚（C/R），这些状态包括文件与进程状态（如内存、上下文等）。现有机制会复制整个状态，每次 C/R 需要数百毫秒到数秒的延迟，严重制约深度搜索与大规模扇出。

本文观察到 AI Agent 的后续检查点高度相似。因此沙箱不应完整复制，而应_只复制相邻检查点之间的变化_（核心洞察）。但受限于操作系统缺乏支持，实现这一想法并不简单。本文提出一种新的操作系统级抽象 _DeltaState_，通过两个协同设计的 OS 机制，为 AI Agent 实现基于变化的 transactional C/R。其一，_DeltaFS_ 把文件状态组织成分层结构，在检查点时动态冻结可写层并插入新层，把文件更新降为写时复制，回滚则简化为一次层切换，从而实现基于变化的文件系统 C/R。其二，_DeltaCR_ 使用增量转储实现基于变化的进程状态 C/R，并通过绕过传统流程、直接从冻结的模板进程 fork() 来加速回滚。在此之上我们给出 DeltaBox，一个通过上述两个新机制达到毫秒级 C/R 的新型 Agent 沙箱。在 SWE-bench 与 RL 微基准上的评测显示，DeltaBox 的检查点与回滚延迟均为毫秒级（分别为 14 ms 与 5 ms），使 Agent 在固定时间预算内能探索远多于以往的节点。

###### 关键词

AI Agent, 沙箱, 检查点/恢复, Overlayfs, CRIU, 写时复制, 状态管理

11通信作者：Dong Du (dd_nirvana@sjtu.edu.cn)。

## 1. 引言

基于 LLM 的 AI Agent 已成为自动化复杂软件工程任务的主要途径。从自动代码修复（swebench）到网页导航（webarena），这类 Agent 迭代地生成动作（yao2023reactsynergizingreasoningacting），在安全的沙箱环境中执行（e2b），观察结果并改进策略。近期提升 Agent 能力的一个趋势是测试时计算扩展（snell2024scaling）：最先进的 Agent 通过系统化的树搜索（例如蒙特卡洛树搜索（lats）或 Best-of-N 采样）投入额外的推理计算，探索多条候选路径，用真实执行反馈加以验证，并从失败中回退。

然而，把树搜索应用于有状态的 OS 级环境会造成严重的基础设施瓶颈。在早期基于文本的任务（如 HotPotQA）中，回滚近乎零成本，只需截断提示历史。相反，在更复杂的 Agent 任务中（zhang2025mobiagentsystematicframeworkcustomizable; openclaw），Agent 的动作可能产生不可逆的副作用。以编码 Agent 为例：rm 删除文件，pip install 改变依赖树，sed 重写源代码。因此_回滚_与_分叉_都需要对完整沙箱状态做快速检查点与回滚（脚注：本文中 rollback 与 restore 互换使用。二者同义，rollback 偏向 Agent 视角，restore 指底层沙箱机制）。

沙箱状态包含两个紧密耦合的维度：持久化的文件系统状态（如工作目录、已安装的包）与易失的进程状态（如进程内存、Python 解释器堆、已打开的文件描述符等）。两者必须被联合捕获与恢复，以免出现状态分歧或上下文丢失。

随着现代推理模型（o1 级模型（openai-o1）、DeepSeek-R1（deepseek-r1））出现，快速 C/R 变得更加迫切。这类模型把搜索内化进更长的思维链，但仍在每个推理步骤通过工具调用变体执行代码，尝试不同的依赖安装、运行测试套件、回退失败的补丁。执行引导的采样把推理预算分配到大量并行候选轨迹上（bon-scaling; snell2024scaling），每条轨迹往往需要一个隔离的沙箱克隆。在每条轨迹内部，迭代的调试-测试循环（生成补丁 → 运行测试 → 分析失败 → 修订 → 重复）需要细粒度的中间检查点。这带来二维的扩展挑战：横向扩展（大量并行轨迹，每条都需要快速的初始克隆）与纵向深度（每条轨迹内部的搜索树，需要中间状态的检查点/恢复）。

除测试时推理之外，用强化学习（RL）训练 Agent 策略（10.1145/3779212.3790172; shao2024deepseekmathpushinglimitsmathematical; NEURIPS2025_a4277440）已成为另一处基础设施压力点。每个 RL 训练步都要针对沙箱发起一批 k 次 rollout，用奖励模型打分并更新策略；生产系统必须每个训练步反复拆除并重建 k 个_独立_沙箱，每个都处于已知良好的热启动状态（同一测试台快照，预装同一工具链）。目前部署的做法要么为每个起始状态提交一个 Docker 层、每次 rollout 运行一个新容器（延迟由容器启动与镜像拉取主导），要么每次 rollout 对 microVM 做快照并恢复（延迟由 guest 内存预触碰与设备重挂主导）。两者每次分叉都处于数百毫秒到数秒的量级；当 k 达到数十到上百时，分叉延迟直接限制了训练吞吐。

现有系统把文件系统与进程内存分开管理，通常通过把整个状态复制成检查点镜像来实现 C/R。完整复制虽然适合以冷启动恢复为优先的场景（如无服务器计算：faasnap; catalyzer; reap; 10.5555/3767901.3767929），但对在关键路径上需要高频检查点的 AI Agent 来说慢得无法接受。已有工作面临两个主要挑战：

挑战 1：Agent 检查点延迟高。此前的沙箱通常只针对恢复做优化而不针对检查点，例如在无服务器计算中（10.1145/3694715.3695966; 10.5555/3767901.3767929; catalyzer; 10.1145/3503222.3507732; 280716; 10.1145/3617232.3624871; 10.1145/3694715.3695967; 10.1145/3694715.3695947; 10.1145/3694715.3695966），检查点发生在离线阶段，通常是单次成本，而恢复才直接影响冷启动延迟。因此，当前 Agent 沙箱系统承受着很高的检查点延迟。例如 E2B 每 1 GiB 内存暂停沙箱约需 4 秒（e2b-checkpoint）。其他方案如 CRIU（criu）对数 GiB 的进程占用需要数秒；Docker commit 在层变化不小的情况下也要数秒；VM 级快照（如 Firecracker（firecracker））则带来数百毫秒到数秒的延迟（faasnap）。这些延迟严重阻碍深度搜索与大规模 RL 扇出。

挑战 2：持久化文件状态缺乏高效的 C/R。如何高效地检查点与恢复 Agent 沙箱的文件系统状态是一个显著挑战。现有系统通常采用文件复制，延迟很高。Docker commit、git stash/branch 以及 VM 级快照（firecracker）在此场景下都很慢。

本文观察到 AI Agent 负载中的后续检查点高度相似，步骤之间只有少量增量变化（例如几个新文件或被修改的内存页）。因此我们认为，沙箱不应复制整个状态，而应_只复制相邻检查点之间的变化_（核心洞察）。

为此我们提出 DeltaBox，一个面向有状态 AI Agent 的高效、OS 级可回滚沙箱。DeltaBox 通过新的 OS 抽象 DeltaState 实现毫秒级检查点/回滚，该抽象把文件系统与进程内存视为一对以事务方式、基于变化管理的状态。为支撑 DeltaState，我们在 DeltaBox 中引入两个协同设计的 OS 机制：

- DeltaFS（文件系统状态管理，见 §4.1）：DeltaFS 实现基于变化的文件系统 C/R。受 OverlayFS 启发，DeltaFS 把文件状态组织成不同层，上层覆盖下层。它在 OverlayFS 之上引入运行时热层切换：动态冻结当前可写层以保留历史状态，并在不卸载的情况下插入新的可写层。基于每 inode 世代计数器的_惰性切换_机制可透明地把活动文件描述符跨检查点边界重定向。文件更新降为文件级 CoW，恢复则变成一次简单的层切换。

- DeltaCR（进程状态管理，见 §4.2）：DeltaCR 实现与每次 DeltaFS 切换耦合的、基于变化的内存 C/R。每次检查点时它_同时_执行一次增量 CRIU 转储（用于持久化）和一次创建模板的 fork()（用于毫秒级恢复），两项开销都隐藏在 LLM 的 I/O 窗口内。一个有界的模板池配合 LRU 淘汰来限制内存占用；被淘汰的模板会透明地回退到 CRIU 慢路径，只影响恢复延迟，不影响正确性。后台 async-warm 线程与被恢复的 Agent 并发运行，把恢复后可写内存区域（如 Python 堆）的 CoW 缺页处理移出关键路径。

我们把 DeltaFS 实现为独立的 Linux 文件系统，把 DeltaCR 实现为 CRIU 的扩展，并把这两个关键组件集成进 DeltaBox——一个基于 Firecracker microVM 的 Agent 沙箱。端到端评测显示，一次耦合检查点平均约 14 ms 完成，而通过模板 fork 的重复恢复在 SWE-bench 负载上 P95 不超过 6 ms。在 SWE-bench MCTS 负载上，DeltaBox 把状态管理开销从耦合文件系统基线的轨迹时间 47–77% 降到 3–6%，使 Agent 能探索更多搜索节点。

本文的贡献如下：

- 我们阐明了 AI Agent 沙箱的 C/R 瓶颈，指出完整状态复制对树搜索与 RL 负载慢得无法接受，并提出基于变化的 DeltaState 管理这一核心洞察。
- 我们设计 DeltaFS，一个运行时可重配置的 overlayfs 扩展，支持免卸载的层切换与惰性文件描述符重定向。
- 我们设计 DeltaCR，一个把增量转储、热模板 fork() 恢复与异步热页预热（async-warm）结合的进程 C/R 系统。
- 我们在 SWE-bench 与 RL 扇出微基准上对 DeltaBox 做了充分评测，展示 C/R 延迟有一个数量级的降低。

## 2. 背景与动机

表 1. AI Agent 沙箱状态管理方法对比。DeltaBox 通过仅复制相邻检查点之间的变化，同时提供文件系统与进程状态的耦合检查点/恢复。

| 方法 | 检查点延迟 | 恢复延迟 | 写放大 | 文件系统状态 | 进程状态 | 任意回滚 | Agent 透明 |
|---|---|---|---|---|---|---|---|
| Git stash/branch | 100 ms–1 s | 100 ms–1 s | 低 | ✓ | ✗ | ✓ | ✗ |
| shutil.copytree | 100 ms–10 s | 100 ms–10 s | O(dir) | ✓ | ✗ | ✓ | ✗ |
| Docker commit + restart | 50 ms–10 s | 1–10 s | O(layer) | ✓ | ✗ | ✓ | ✗ |
| Btrfs/LVM snapshot | 10–100 ms | 10–100 ms | 低 | ✓ | ✗ | ✓ | ✗ |
| Firecracker VM snapshot（faasnap） | 200 ms–2 s | 120–700 ms | O(VM) | ✓ | ✓ | ✓ | ✓ |
| LangGraph Checkpointer | <<1 ms | <<1 ms | — | ✗ | 逻辑状态† | ✓ | ✗ |
| DSec（deepseek-v4）‡ | —‡ | WAL 重放 | O(log) | ✗ | ✗ | ✗ | ✓ |
| CubeSandbox（cubesandbox）§ | 148–226 ms§ | <<60 ms∥ | O(VM) | ✗ | ✗ | ✗ | ✓ |
| DeltaBox（本文） | 14.57 ms | 5.14 ms¶ | O(4KB) | ✓ | ✓ | ✓ | ✓ |

†只保存 Python 图的逻辑状态，无法撤销 OS 级副作用。 ‡DSec（deepseek-v4）通过对缓存输出做 WAL 重放来恢复；延迟与重放深度成正比。 §检查点经 cloud-hypervisor（CubeSandbox 的 VMM）测得：pause + snapshot + resume，512 MB VM，256 MB 脏页；范围 148–226 ms，中位数 154 ms（5 次）。 ∥公布的 <<60 ms 是冷启动延迟，而非事件级快照回滚；后者在 CubeSandbox 的路线图中。§6.2.1 通过底层 VMM + dm-snapshot 近似该计划机制。 ¶快路径：5.14 ms（文件系统切换 1.66 ms ∥ 模板 fork 3.75 ms）。慢路径（CRIU lazy-pages）：8.04 ms（文件系统切换 1.66 ms ∥ CRIU 恢复 7.25 ms）。均为 SWE-bench 负载上的均值；组件拆分见表 4。

### 2.1. AI Agent 的搜索策略

现代基于 LLM 的 Agent 采用树结构的搜索策略来解决复杂任务。在 SWE-bench 基准（swebench）中，Agent 诊断真实开源项目（如 Django、Pandas、SymPy）中的缺陷并给出正确补丁。其他基准如 OSWorld（osworld）、AgentBench（agentbench）和 WebArena（webarena）则在需要与环境交互的桌面自动化、数据库操作与网页导航任务上评测 Agent。

MCTS 与 LATS。现代 Agent 已不再局限于单条线性生成（图 1），而广泛采用系统化的搜索策略来探索复杂任务的状态空间。MCTS 是经典的树搜索范式，通过选择、扩展、评估与回传做决策。语言 Agent 树搜索（LATS）（lats）把 MCTS 适配到 LLM Agent 领域：由 UCT 引导的选择找出最有希望的扩展节点，Agent 在该节点生成多个候选动作并逐个在沙箱中执行。把该范式应用于有状态的 OS 级环境（而非 LATS 最初评测的、回滚零成本的文本任务）时，_分叉_与_回滚_必须成为真正的 OS 级 C/R 操作，并且必须在毫秒级完成，以免打断 LLM 的推理节奏。

![图 1](articles/a50/images/a50-001.png)

图 1. SWE-bench Verified 上的通过率。(a) 三个编码模型上线性 ReAct 与 MCTS 的对比。(b) 三个开源权重模型族上基础模型与 RL 训练模型的对比。

Best-of-N（BoN）与执行引导的采样。BoN 从同一初始状态发起 N 条独立的解题轨迹，并通过评估模型选出最好的一条。近期工作对并行推理样本的分配做了优化（bon-scaling），而更广义的测试时扩展带来了很大的采样预算（snell2024scaling）；Agent 排行榜也越来越多地配合每条轨迹一个沙箱，执行代码并观察测试结果。这产生了_横向_扩展需求：把初始沙箱状态克隆成 N 个并行实例，总开销为 t_checkpoint + N × t_clone，其中 t_clone 必须趋近于零。

然而，横向的 BoN 并不能消除对细粒度 C/R 的需求，它只是以代价把这一需求绕开。在每条轨迹内部，Agent 执行迭代的调试-测试循环，每一步都会改变沙箱状态。当一次调试尝试失败时，理想的做法是回到尝试前的状态——一个该轨迹独有的中间检查点，而不是 BoN 的初始克隆。

但今天没有任何主流 Agent 系统提供这种能力。SWE-agent（sweagent）用 Git stash 做文件级版本管理，但丢弃进程状态。OpenHands（openhands）、Aider（aider）等榜单系统线性执行轨迹，除了从头重启之外没有回滚手段。当一次尝试在轨迹中途失败时，唯一的选择是继续在已损坏的状态上运行，或者彻底放弃该轨迹并重新采样。从初始状态重放代价高昂：延迟随轨迹深度线性增长，而且 LLM 响应与工具输出的非确定性意味着重放可能偏离原路径。我们观察到，缺少快速的中间状态 C/R 并非有意为之的设计选择，而是一种_能力缺口_：系统之所以回避深度搜索，恰恰是因为这套基础设施尚不存在。

测试时计算与迭代改进。近期转向测试时计算扩展（snell2024scaling）加剧了这一缺口。推理模型（o1（openai-o1）、DeepSeek-R1（deepseek-r1））通过更长的思维链在推理时投入更多计算。它们的工具调用变体在每个推理步骤执行代码，形成每条轨迹 5–20 次的紧密_迭代调试-测试循环_。每次迭代都会改变沙箱（如编辑文件、安装包、运行进程），从失败中回退需要恢复尝试前的状态，而当前没有一个沙箱平台能高效提供这一能力。结果是现有系统压缩了搜索深度：要么运行无回滚的线性轨迹，要么依赖带独立重启的粗粒度 BoN，白白丢掉了大量计算预算。

DeltaBox（本文提出的新 Agent 沙箱系统）正是为填补这一缺口而设计，它支持把_外层 BoN_（初始沙箱的横向克隆）与_内层迭代改进_（每条轨迹内的纵向检查点/回滚）结合起来的工作流，要求在两种不同粒度上都具备快速 C/R，而现有基础设施做不到。

### 2.2. Agent 沙箱

Agent 沙箱与其他系统级沙箱（如 Docker 容器、Firecracker（reap; firecracker）、gVisor（catalyzer）等（sock; seuss; faasnap; sabre））一样，提供隔离且（通常）自包含的环境，可用于：(1) 运行一个独立的 Agent；或 (2) 由 Agent 用来执行在原生主机上可能有危险的工具或代码。本文除非必要，不区分这两种用法。

因此，Agent 沙箱状态是_二维的_：每个搜索树节点对应一个_联合的_（文件系统、内存）状态，必须原子地保存与恢复。

文件系统状态。Agent 的工作目录（例如一个包含数十万文件的已克隆 Git 仓库）构成文件系统状态。Agent 的每个动作（编辑源代码、运行 pip install、修改配置文件）都会改变这一状态。

进程状态。Agent 进程在内存中维护状态，包括 LLM 对话历史、已解析的工具输出、中间变量以及打开的文件描述符。回滚时丢失这些状态，会迫使 Agent 从初始状态重放整个动作历史，增加与搜索深度成正比的延迟，并产生冗余的 LLM API 调用。

为何必须耦合。若只回滚文件系统状态（不回滚进程内存），Agent 进程会继续持有过时的内存上下文；它“记得”磁盘上已不存在的修改。反之，若只恢复进程状态（不回滚文件系统），Agent 操作的是另一条搜索分支上的文件。任何一种不匹配都会破坏正确树搜索所需的确定性。我们的实验也确认（§6），只回滚文件系统而不恢复 CRIU 内存会产生可观察的语义不一致。

### 2.3. 现有方法的局限

表 1 从两个维度总结了现有沙箱状态管理方法的特性。

基于 Git 的方法。SWE-Agent（sweagent）用 Git stash 与分支操作做文件系统版本管理。Git 对文本文件提供语义化版本管理，但无法捕获二进制文件、已安装的包或进程状态。

文件级复制与 Docker commit。朴素文件复制（如 shutil.copytree）与 Docker commit 都能提供文件系统快照，但都不保留进程内存。Agent 必须重启并重放其完整历史。

Firecracker VM 快照。Firecracker（firecracker）是面向 microVM 的轻量 VMM。其 snapshot/restore 在 VM 粒度捕获完整 guest 状态，跟踪的是 guest 物理内存（如脏页）而不是单个应用进程。快照粒度是整个 VM：监视器观察所有 guest 物理页，包括内核页表更新、slab 分配器活动与后台守护进程的内存，其中大部分与 Agent 的实际状态无关。我们在 §6 把 Firecracker 的快照 API 作为基线；与进程级 DeltaCR 的定量对比见表 2 中的 Firecracker Diff 列。

LangGraph 逻辑检查点。LangGraph（langgraph）通过序列化 Python 图状态（消息列表、节点输出、累积变量）提供应用级检查点。这非常快（<<1 ms），但_无法撤销物理副作用_：一条修改了文件的 sed 命令不会因恢复图检查点而被撤销。DeltaBox 与 LangGraph 是互补而非竞争关系（§4.4）。

![图 2](articles/a50/images/a50-002.png)

图 2. 设计总览。DeltaBox 利用基于 diff 的检查点/恢复（即 deltaCheckpoint 与 deltaRestore）实现毫秒级检查点/回滚。Agent 应用可以完全运行在沙箱内，也可以用沙箱执行一组工具，并借助 DeltaBox 的 C/R 能力在需要时及时回滚。

### 2.4. 设计需求

基于以上分析，我们为高效的 Agent 沙箱确定了四项关键需求：

1. R1 低于 100 ms 的耦合检查点/恢复。文件系统状态与进程状态必须在该预算内联合保存/恢复。
2. R2 写放大与实际变化成正比。存储开销必须随 Agent 的实际修改量而非工作目录大小增长。
3. R3 O(1) 任意回滚。支持以（近乎）常数时间回滚到任意历史检查点。
4. R4 Agent 透明。耦合检查点/恢复对 Agent 应大体不可见，即无需改代码、无需强制重启、无上下文丢失。

## 3. 系统概述

本文提出 DeltaBox，一个满足上述四项需求的新型 Agent 沙箱。

### 3.1. 核心洞察

我们观察到，AI Agent 负载中后续的检查点高度相似，步与步之间只有少量增量变化（例如几个新文件或被修改的内存页）。因此，要实现高效的检查点与回滚，沙箱不应复制整个状态，而应只复制相邻检查点之间的变化。

图 2 勾勒了遵循该核心洞察的 DeltaBox 端到端工作流。在 Agent 生命周期的每一轮 LLM 往返中，StateManager 并发地发出一次 deltaCheckpoint，只捕获并持久化该步产生的耦合（内存、文件系统）状态的_增量_。回滚由 deltaRestore 实现：系统首先一次性把 OverlayFS 层栈切换到目标状态，然后通过 fork 一个热模板（命中时）或重放增量 CRIU 镜像链（未命中时）重建目标进程内存，从而恢复该步精确的（内存、文件系统）视图。该图也展示了 DeltaBox 支持的两种使用模式，二者共享同一套原语：Agent 可以_完全运行在_沙箱内，使每一步都自动受 C/R 保护；也可以由宿主机侧的 Agent 把沙箱_当作工具执行器_来驱动，对单个工具调用产生的不需要的副作用调用 deltaRestore 予以撤销（§4.4）。

### 3.2. 系统架构

DeltaBox 采用四层架构来管理检查点、实现高效的检查点与回滚，如图 3 所示。DeltaBox 坚持一条核心性质：每个检查点都是一对一致的（文件系统、内存）状态，且 DeltaBox 只跟踪相邻检查点之间的状态_增量_。StateManager 协调这两个维度以保证原子性。

![图 3](articles/a50/images/a50-003.png)

图 3. DeltaBox 架构。StateManager 协调 DeltaFS（第 2 层，文件系统状态）与 DeltaCR（第 3 层，进程状态），在每个搜索树节点上维护一致的（文件系统、内存）状态对。底层存储（第 1 层）提供真实的存储功能；采用带 reflink 的 XFS 更好，可实现块级 CoW 并消除写放大。

第 1 层：底层存储。所有 DeltaFS 层都位于一个真实文件系统之上，例如 DeltaBox 原型中带 reflink 的 XFS。当 DeltaFS 执行 copy-up 时，XFS 通过 reflink 创建共享块引用而不复制数据，把物理块分配推迟到真正写入的时刻（4 KB 粒度）。

第 2 层：DeltaFS（文件系统状态管理）。DeltaFS 是在 Linux overlayfs 基础上扩展出的新文件系统层。其关键能力是 overlay 层栈的_运行时可重配置_，即 DeltaBox 可以在运行时插入或移除 overlay 层，而这在 Linux overlayfs 中是不允许的（§4.1）。惰性切换机制负责处理跨检查点边界打开的文件（图 4）。

第 3 层：DeltaCR（进程状态管理）。作为 DeltaFS 的对称对应物，DeltaCR 在 CRIU 之上提供进程级检查点/恢复（§4.2）。检查点时，DeltaCR _同时_执行一次到 tmpfs 的异步 CRIU 增量转储和一次创建模板的 fork()，使每个节点以近乎零的边际成本同时获得一份持久镜像和一个冻结模板（两者合计延迟被隐藏在 LLM I/O 窗口内）。恢复时，DeltaCR 对模板执行 fork()（低毫秒级）；若模板已被逐出有界池，则回退到 CRIU lazy-pages 恢复（约 8 ms）。后台 _async-warm_ 线程与被恢复的 Agent 并发运行，遍历子进程的匿名可写 VMA，把 CoW 缺页处理移出 Agent 的关键路径。DeltaBox 还采用自适应优化（语义感知跳过、链管理、垃圾回收）来降低长时搜索中的开销。

StateManager（协调层）。StateManager 实现为双层架构：宿主机侧的 _Sandbox Controller_ 负责全局协调，客户机侧的 _Guest State Daemon_（GSD）负责本地执行（§4.4）。Sandbox Controller 维护一棵与搜索树同构的全局快照索引树。每个节点存储：(a) 快照 ID；(b) CRIU 转储目录路径；(c) overlayfs 层栈配置（upper + lower 路径）；(d) 元数据（父节点 ID、创建时间戳、分支状态）。GSD 在 VM 内部完整执行下述耦合检查点/恢复序列，关键路径上无需宿主机参与。

### 3.3. 耦合的 deltaCheckpoint 流程

先给出 DeltaBox 中检查点的整体流程。

1. （Agent 的）搜索策略向 StateManager 发出检查点请求；Sandbox Controller 将其分发给目标 VM 的 GSD。
2. DeltaCR：GSD 把一次增量 CRIU 转储提交到单工作线程的后台线程池。CRIU 在入口处短暂地对 Agent 发 SIGSTOP，把转储写入 tmpfs，完成后对 Agent 发 SIGCONT。GSD 不阻塞等待转储，立即进入下一步。
3. DeltaFS：GSD 在调用线程上同步发出一次 DeltaFS ioctl。内核原子地完成：(a) 把当前 FS 的 upper 层保存为新的只读 lower；(b) 装入一个全新的 upper；(c) 递增 checkpoint_gen（细节见 §4.1）；(d) 使可能的缓存失效（如目录缓存）。
4. DeltaCR（模板创建）。GSD 等待转储完成，然后向 Agent 的控制 FIFO 写入 fork 请求。Agent 在某个静止点执行 fork()：父进程自挂起成为_模板_，子进程成为新的活动 Agent。若有界模板池（N_tpl 个条目）已满，则逐出最近最少使用的模板（SIGKILL）；被逐出的节点仍保留其检查点镜像，供慢路径恢复使用。
5. StateManager 注册该检查点：{ID, CRIU 转储路径, 层配置, 模板 PID（若有）}。

状态一致性。在检查点 k 捕获的（文件系统、内存）对是一致的，因为第 2 步中 CRIU 内部的 SIGSTOP 屏障在同一个瞬间冻结了文件 I/O 与内存修改，随后的转储精确反映该瞬间。第 3 步的 ioctl 只重配 overlay 层栈指针（不触碰文件内容），而被重命名的原 upper 层作为新的只读 lower 把数据保留在磁盘上，因此检查点 k 的文件系统镜像与内存镜像的时间戳一致。

推理遮蔽的检查点（inference-masked checkpointing）。对 AI Agent 做检查点通常发生在关键状态转换时（luo2025agentlightningtrainai），例如到达里程碑、调用 LLM 或执行工具。这带来一个关键优化机会：在 Agent 等待 LLM 响应期间做检查点，系统就能有效隐藏 C/R 延迟。我们称之为_推理遮蔽的检查点_。主要挑战是在检查点期间保持与远端 LLM 的活动网络连接。DeltaBox 通过把 HTTPS 连接隔离在单独的 Network Proxy Daemon 中来解决（§4.2）。当 CRIU 转储 Agent 进程时，LLM 请求照常进行。由于 Agent 的 SIGSTOP 窗口极短（约 15 ms），很容易落在 LLM 的响应时间内，从而把检查点开销遮蔽掉。

### 3.4. 耦合的 deltaRestore 流程

DeltaBox 的恢复流程如下：

1. （Agent 的）搜索策略向 StateManager 发出针对某个历史检查点的恢复请求；Sandbox Controller 将其分发给 GSD。
2. GSD 杀掉当前 Agent 进程（SIGKILL）。
3. DeltaFS：ioctl 把 overlay 层栈切换到目标检查点的配置，恢复精确的文件系统状态。
4. DeltaCR（快路径）：若目标检查点的冻结模板仍存活，对其 fork()。后台 async-warm 线程与被恢复的 Agent 并发运行，触碰热区内存页，把它们的 CoW 缺页处理移出关键路径。
   DeltaCR（慢路径）：若模板已被 GC，CRIU lazy-pages 恢复从转储镜像创建进程，并采用热页优先的急切预取。
5. Agent 从原检查点之后的那条指令继续执行，对回滚毫无感知；其内存视图与文件系统视图都是一致的。

## 4. 详细设计

本节给出 DeltaBox 的详细设计。

### 4.1. DeltaFS：面向 Agent 的动态 Overlay 文件系统

![图 4](articles/a50/images/a50-004.png)

图 4. DeltaFS 架构。(a) 传统 overlayfs 为应用准备一个可写的 upper 层文件系统，并维护一个只读的 lower 层文件系统，后者基本包含沙箱镜像中的全部内容。(b) DeltaFS 把这一思想扩展为动态 overlay：当 Agent 完成一步任务、需要做检查点时，DeltaFS 不复制所有文件，而是在现有层之上插入新的可写层，并把现有的可写层冻结为只读状态，后续所有更新都以写时复制方式落到新的 upper 层。于是检查点操作就只是一次层插入，回滚则是一组层移除操作。

标准 Linux overlayfs 在挂载时冻结其层栈；修改它需要 umount/mount，这要求没有任何进程在该挂载点下持有打开的文件，还要冲刷 dentry 与 inode 缓存，每次循环耗时数十毫秒；当 MCTS 发出数百到数千次检查点时，这是不可接受的。

运行时层切换。DeltaBox 扩展 overlayfs 内核模块，新增一个自定义 ioctl，可在_不卸载_的情况下重配层栈。该 ioctl 接受挂载选项格式的配置字符串（lowerdir=..,upperdir=..,workdir=..），分四步执行。第一步，解析选项字符串并解析新层的路径。第二步，为每个路径分配一个私有挂载克隆，用于构建新的层数组。第三步，执行原子交换：通过 release 一致的存储发布新数组，递增每文件系统的 checkpoint_gen 计数器（图 4b 中的红色标注），并使过期的 dentry 与 inode 缓存失效。最后，把旧层数组的清理推迟到两个检查点之后，依靠挂载引用计数保护仍在内核中、正在访问打开的后端文件的读者。

用户态控制器在发出 ioctl _之前_先把当前 upper 目录重命名为新的只读 lower，因此关键路径上只出现元数据操作；ioctl 还会把降级的 upper 拼接为最顶层的 lower，保留对检查点之前已 copy-up 的文件的访问。

打开文件的惰性切换。在检查点之前打开的文件（或 mmap 区域）在热切换后仍持有过期的 inode 元数据，因为它们缓存的 upper-dentry 指针指向已被降级的 upper。每文件系统的世代计数器（checkpoint_gen）解决了这个问题。每个 inode 缓存它上次解析时的世代号。在写路径上，内核对这个缓存世代号与当前文件系统世代号做比较：若一致（快路径），操作直接进行；若不一致（慢路径），内核针对新的层栈重新解析该 inode，必要时通过 copy-up 分配一个新的 upper 文件。随后在每 inode 互斥锁保护下原子地更新该 inode 的世代号与后端 dentry。

同一 dentry 的并发 copy-up 会竞争：第二个线程看到 EEXIST。我们通过比较现有 upper 文件的后端挂载与当前 overlay upper 来区分：若相同，说明该 upper 是同世代的并发 copy-up 创建的，直接复用；否则它是检查点之前的过期 upper，将其清除，使 copy-up 在新的 upper 层上重新开始。

XFS reflink。DeltaFS 可以使用大多数文件系统作为后端存储，但 DeltaBox 特意选用开启 reflink 的 XFS 来约束每次检查点的写放大。Overlayfs 的 copy-up 使用 vfs_clone_file_range，在开启 reflink 的 XFS 上这会按引用克隆 extent。因此一个 upper 文件在被显式覆写之前与其源文件共享全部物理块。当热切换通过 rename(2) 降级 upper 层时，文件的 extent 映射被保留下来，意味着被降级的文件带着完好的 reflink 边进入新的 lower 链。由于 reflink 可传递复合，一个跨 N 个检查点都未被修改的 extent 只占一个物理块，由全部 N 个世代共享。保留 extent 映射至关重要：它使大文件的写放大平台被限制在一个有界常数内，与文件大小无关（§6.3.2）。若没有这一性质，写放大将随检查点数量线性增长。

### 4.2. DeltaCR：基于 diff 的检查点/恢复

DeltaCR 管理每个检查点的进程（内存）维度。它构建在 CRIU（criu）之上：CRIU 通过 soft-dirty 页跟踪提供增量转储，通过 userfaultfd 提供 lazy-pages 恢复。DeltaCR 引入三个关键机制：(i) 一条_热模板_快路径，把已检查点的进程保留为冻结模板，从而可通过 OS 级 fork() 实现低毫秒级恢复；(ii) 一个 GSD 侧的 async-warm 线程，与恢复后的 Agent 并发运行，吸收其匿名可写页上的 CoW 缺页（§4.2.2）；(iii) 一个 Network Proxy Daemon，把 LLM I/O 与 Agent 地址空间解耦，确保模板始终可安全 fork（§4.2.3）。图 5 总结了这些组件与两条恢复路径。

![图 5](articles/a50/images/a50-005.png)

图 5. DeltaCR 架构。检查点同时创建一条 CRIU 镜像链和一个冻结模板。恢复在模板命中时走快路径，未命中时走 CRIU 镜像链；NPD 把外部 I/O 保持在 Agent 路径之外。

DeltaCR 控制器把活动 Agent 检查点为一条 CRIU 镜像链和一个冻结模板池条目。恢复在模板池命中时使用模板，未命中时使用 CRIU 镜像链，并由一个 sidecar 负责 LLM 网络代理。

双路径检查点。在每次检查点上，DeltaCR 同时执行一次异步 CRIU 增量转储和一次创建模板的 fork()。CRIU 转储提供用于崩溃恢复与慢路径恢复的持久镜像，冻结模板则通过 fork() 支持低毫秒级快路径恢复。合计执行时间（转储约 10 ms，fork 3–4 ms）完全被隐藏在 LLM 推理窗口内（推理遮蔽的检查点，§3.3），因此每个搜索树节点都以近乎零的边际关键路径成本同时获得持久镜像与冻结模板。

有界模板池。为控制内存开销，冻结模板存放于大小可配置（上限 N_tpl）的有界池中。新模板超出上限时，DeltaBox 逐出 LRU 条目。由于被逐出节点的 CRIU 转储镜像仍安全地留在磁盘上，今后针对该节点的恢复会透明地回退到 CRIU lazy-pages 慢路径（约 8 ms，表 4）。

#### 4.2.1. 模板池与基于 fork 的恢复

快路径恢复机制依赖一个_模板池_，它维护一个冻结（已 SIGSTOP）进程的注册表，每个进程以特定快照 ID 为键。

检查点流程。在检查点 k 期间，DeltaCR 执行一次到 tmpfs 的 CRIU 增量转储，作为崩溃恢复与冷路径恢复的持久兜底。CRIU 的 --leave-running 模式内部只在该次转储期间对 Agent 发 SIGSTOP，完成后即恢复，因此 Agent 进程得以安全继续。同时，GSD 向 Agent 的控制 FIFO 写入 fork 请求；Agent 在其下一个静止点（没有在途系统调用、没有写到一半的文件）处理该请求并就地 fork。父进程 SIGSTOP 并作为 _template_k_ 注册到池中；子进程作为新的活动 Agent 回到主循环。页表被复制，但物理内存不被复制（写时复制）；模板与子进程起初共享所有页。

快路径恢复（模板命中）。当搜索策略请求恢复到检查点 k 且 _template_k_ 仍存活时，GSD 杀掉当前活动的 Agent，然后发出 DeltaFS ioctl 把 overlayfs 层栈还原到检查点 k 的精确配置。接着 DeltaCR 对 _template_k_ 执行一次 fork()，产生新的子进程 P″。P″ 被 SIGCONT 唤醒，从原检查点之后的那条指令继续执行，内存与文件系统状态均一致。与 P″ 的执行并发，一个后台 async-warm 线程（§4.2.2）遍历子进程的热区页，把它们的 CoW 缺页处理移出关键路径。无论进程的_常驻内存集（RSS）_多大，这种基于 fork() 的恢复都在低毫秒级完成，因为内核只复制页表本身，不复制内存内容。与会捕获所有线程的 CRIU 转储不同，fork() 只复制调用线程。通过在静止点从 Agent 自身的主循环发起 fork，DeltaBox 避免了多线程 fork 隐患——被外部 SIGSTOP 冻在互斥锁中途的线程可能让子进程死锁。

慢路径恢复（模板未命中）。若 _template_k_ 已被垃圾回收，DeltaCR 回退到 CRIU lazy-pages 恢复路径。CRIU 重建进程骨架，把所有匿名 VMA 注册到 userfaultfd 并恢复进程，按需从 tmpfs 转储镜像中换入页面。为了压缩关键路径延迟，后台 async-warm 线程（§4.2.2）在关键路径之外预取热区页。恢复后的进程稳定后，它会被冻结并重新注入模板池，用于后续的快路径恢复。

模板生命周期。模板池把快照 ID 映射到冻结进程的 PID，其生存期由搜索树中的可达性决定。当搜索策略剪掉一棵子树时，垃圾回收器自动移除对应条目并对其模板发 SIGKILL。

#### 4.2.2. Async-warm

fork() 之后，模板与活动子进程通过写时复制（CoW）共享所有页。子进程对任一共享页的首次写入都会触发一次同步的内核态缺页来处理物理复制，耗时数微秒。在一个典型的 Python Agent（RSS 约 50 MB）中，这些页里有相当比例会在恢复后的第一轮内被写入；若不加以管理，由此产生的 CoW 缺页会把延迟散布到 Agent 的关键路径上。

为吸收这部分开销，DeltaCR 引入一个 _GSD 侧 async-warm 线程_。该线程在 GSD 内而非 Agent 内创建，使 Agent 在后续检查点中保持严格的单线程，并运行在另一个 CPU 上、不占用 Agent 的关键路径。fork() 之后，GSD 立即启动 async-warm 线程，它与恢复后的子进程并发遍历子进程的匿名可写 VMA（位于 /proc/[pid]/mem）。对每一页，线程先读一个字节再写回该字节。先读保证写回后内容位级不变，而写则强制内核执行 CoW 物理复制，把该页在 P″ 地址空间中私有化。

async-warm 完全在后台运行：它已私有化的页在 Agent 之后写入时不会缺页；尚未处理到的页走正常 CoW 路径，因此最坏情况下退化为普通 CoW（相比不做 warm 的基线没有任何额外惩罚）。对那些恢复后工作存在一段不可忽略空闲窗口的 Agent，async-warm 会在其堆写入高峰之前完成，把大部分 CoW 缺页移出关键路径；残余缺页数量的定量分析见 §6.3.1。

#### 4.2.3. 借助 NPD 在检查点期间实现可复用 I/O

基于 fork() 的恢复面临一个关键挑战：要保证冻结模板的地址空间中不含长期存活的外部状态，例如活动的网络线程。然而 Python 中的标准 LLM SDK（如 openai、anthropic）会创建后台 HTTP/2 连接池与 ThreadPoolExecutor 工作线程，违反这一要求。对含有这些线程的模板做 fork 会导致致命问题：keep-alive TCP 套接字以半开文件描述符的形式残留，连接池状态分叉，被冻在握手中途的线程会永久死锁父模板。

为解决这一点，DeltaBox 把所有 LLM API 流量经由驻留在同一沙箱内的专用 _Network Proxy Daemon_（NPD）转发，从而把 LLM API I/O 与 Agent 地址空间解耦。Agent 进程从不直接链接上游 SDK，而是通过原子 FIFO 令牌与共享内存映射目录与 NPD 通信。由于 NPD 是完全独立的进程，它既不在 CRIU 转储范围内，也不在模板 fork() 范围内。因此被制为模板的 Agent 只需面对自己那组短生命周期线程，不含持久套接字状态。检查点期间只有 Agent 被冻结，NPD 继续异步接收并缓冲 API 响应，确保检查点延迟被隐藏在在途的 LLM 推理时间之下。基于 fork() 的恢复时，新子进程直接从模板继承 FIFO 描述符，无需任何重连协议即可透明地恢复通信。DeltaBox 目前不支持网络 I/O 回滚，因为那可能带来外部副作用。

### 4.3. StateManager 耦合协议

StateManager 协调整个系统以维持一条严格不变式：_每个保存的状态都是一对一致的（文件系统、内存）状态_。

一致性协议与失败处理。一致性依赖在检查点与恢复期间紧密同步这两个原语。检查点时，异步 CRIU 转储与同步 DeltaFS ioctl 观察到的都是同一个 SIGSTOP 静止瞬间，从而保证持久化的内存镜像与冻结的 upper 层匹配。恢复时，ioctl 在_新_ Agent 进程恢复运行_之前_切换文件系统层栈，保证 Agent 从不在不匹配的文件上执行。若 CRIU 转储失败（例如因资源不兼容），StateManager 会妥善中止：回滚文件系统 ioctl 并向搜索策略报告错误，避免出现任何不一致的半成品状态。

值-时间测试隔离。搜索框架常通过运行测试来评估状态（如 SWE-Search（swe-search）），这会生成不想要的副作用，如 \_\_pycache\_\_ 或临时文件。在无状态沙箱环境中，这些副作用靠丢弃沙箱自然隔离。由于 DeltaBox 运行在有状态、进程内环境中，StateManager 直接用 C/R 原语显式提供隔离：执行测试前先取一个测试前检查点；Agent 读到测试结果后，StateManager 无条件恢复到该测试前检查点。因为 Agent 在等待测试观测期间处于静止，从测试前状态恢复并注入结果，就模拟出了一次无副作用的执行。

### 4.4. 兼容性与部署模型

与 Agent 框架的兼容性。DeltaBox 设计为对 LangGraph（langgraph）、LangChain（langchain）等应用级 Agent 框架的补充。LangGraph 的 Checkpointer 之类的工具序列化的是逻辑 Python 状态（消息列表、节点输出），从根本上无法撤销被修改的文件、已安装的包等 OS 级物理副作用。DeltaBox 通过提供所需的物理状态管理层来填补这一缺口。我们以两种集成模式向这些框架暴露 DeltaBox：一种是透明适配器，包装框架原生的 checkpoint saver 以自动触发 OS 级 C/R；另一种是显式工具节点，让开发者自行控制何时捕获 OS 级快照。

部署模型。为在全局搜索可扩展性与低延迟本地操作之间取得平衡，DeltaBox 采用 Host–Guest 协作架构。StateManager 相应拆分：宿主机上的 Sandbox Controller 管理全局协调与快照索引树，各客户机 VM 内的 GSD 负责本地 C/R 执行。系统依靠 Firecracker（firecracker）microVM 实现严格的硬件级隔离，每个 VM 运行定制的 Linux 6.8 内核，内建集成 DeltaFS 模块与 DeltaCR 原语。

## 5. 实现

为实现 DeltaBox，我们实现两个关键模块——DeltaFS（文件系统状态）与 DeltaCR（进程状态），由 StateManager 协调，并以 Firecracker（firecracker）microVM 作为基础沙箱系统。DeltaBox 中的关键优化同样适用于基于容器的沙箱系统（例如为 Docker 容器部署 DeltaFS）或其他基于 VM 的系统。DeltaFS 基于 Linux 6.8 的 overlayfs 模块，DeltaCR 则编排 CRIU、模板池与 async-warm 线程。

### 5.1. DeltaFS：Overlayfs 内核模块

检查点 ioctl 实现了 §4.1 中描述的四阶段流程。每个新层获得一个私有挂载克隆，以免与外部挂载引用产生别名。层数组指针在自旋锁保护下原子交换；旧数组在一个 RCU 宽限期后被释放。交换之后，所有已缓存的目录项都被标记为在下次访问时重新验证，确保不会再从缓存中拿到过期的 upper 引用。

惰性文件切换拦截写路径。在世代不匹配时，它在每 inode 互斥锁保护下针对新的层栈重新解析 inode。并发 copy-up 竞争（两个线程创建同一个 upper 文件）通过比较挂载命名空间身份来处理：若该 upper 已由同一命名空间中的并发 copy-up 创建，则直接复用。

### 5.2. DeltaCR 用户态守护进程

模板池。池把快照 ID 映射到冻结进程的 PID。检查点时，CRIU 转储完成后，GSD 向控制 FIFO 写入 fork 请求。Agent 在其主循环的下一个静止点取出该请求并就地调用 fork()；父进程自挂起（SIGSTOP）并注册为模板，子进程作为新的活动 Agent 回到主循环。这样机制保持多线程安全，且对 Agent 应用代码透明。

快路径恢复。执行 restore(target_id) 时，若目标存在模板，GSD 向模板发信号，由它 fork 出新的子进程。随后 GSD 针对该子进程的 PID 启动 async-warm 线程。

Async-warm 线程。async-warm 线程在恢复时遍历新子进程的匿名可写 VMA，通过 /proc/[pid]/mem 对每页先读后写一个字节，在保持页内容位级不变的同时成批触发 CoW 缺页。该线程在 GSD 进程内、另一个 CPU 上运行，与恢复后的子进程并发推进。

慢路径恢复（CRIU 兜底）。模板不可用时，DeltaCR 调用 CRIU 的 lazy-pages 恢复模式，它用 userfaultfd 支撑的页创建进程骨架。随后 async-warm 线程与恢复后的 Agent 并发地从 tmpfs 转储镜像预取 Agent 的可写页。恢复稳定后，进程被冻结并加入模板池。DeltaCR 的贡献叠加在现有 CRIU 原语（增量转储、lazy-pages、userfaultfd、soft-dirty）之上：双路径检查点与耦合到 DeltaFS 层转换的 LRU 模板池，并保留 CRIU lazy-pages 作为透明兜底。

Network Proxy Daemon（NPD）。NPD 代替 Agent 运行 LLM SDK 客户端，通过一对 FIFO（request 与 notify）以及一个共享的请求/响应文件目录向 Agent 暴露控制面。Agent 进程从不直接 import 这些 SDK，因此其地址空间中永远不含 SDK 侧的工作线程或连接池，模板的残留线程集合保持有界且可 fork。NPD 还会在检查点冻结期间缓冲在途响应，并在基于 fork 的恢复之后重新配对 Agent 侧套接字。

语义分类器。一个轻量的基于规则的分类器检查 Agent 的下一个动作。匹配只读模式（grep、cat、find、ls、git diff、python -m pytest --collect-only）的命令走轻量跳过路径。

垃圾回收器。后台线程周期性地扫描快照索引树中的已剪枝子树。对每个已剪枝节点，它对该模板进程（若有）发 SIGKILL，删除 CRIU 镜像目录，并移除对应的 overlayfs 层目录。增量转储父链上任何存活后代的祖先被惰性保留：若仍有保留节点引用某已剪枝节点，则该节点暂不释放，直到链不再需要它才回收。

快照存储布局。每个 microVM 把 CRIU 转储放在 tmpfs 中，把 overlayfs 的 upper 目录放在 XFS 格式的 rootfs 块设备上，reflink CoW 在块粒度上在此生效（图 4）。

#### 5.2.1. MCTS 感知的垃圾回收

快照存储随存活树节点数增长，因此任何长时搜索都需要某种形式的垃圾回收。与线性、best-of-K、beam 或 DFS 搜索（其选择是单调的，节点一旦丢弃就不再访问）不同，MCTS 可能重新选择任何此前已扩展的非终止节点——只要其 Q 值随后因后代回溯传播而上升。有界模板池（§4.2）能从容应对：把模板逐出池并不删除该节点的 CRIU 转储镜像，因此 UCT 重新选中被逐出节点时只会回退到 CRIU lazy-pages 慢路径（约 8 ms），而不会失败。所以模板逐出只影响恢复的_延迟_，从不会影响_正确性_。剩下要操心的 GC 问题是_快照存储_：真正不可达节点的 CRIU 转储目录与 overlayfs 层目录仍应回收。任何基于最近使用或访问次数的存储 GC 策略对 MCTS 而言从构造上就是不安全的：逐出某节点的转储镜像后，它的 Q 值与访问计数仍留在搜索树里，UCT 随后重新选中同一节点，恢复会以 “Unknown ID” 错误失败，而由于该次中止的迭代不增加访问次数，UCT 在之后的每次迭代都会再次选中同一节点，直到预算耗尽。

我们提出一条_可达性感知_的保留规则，把 GC 与搜索算法自身的选样语义耦合起来。每轮 GC 时，控制器计算 MCTS 可达状态 ID 集合（恰好是 UCT 选择规则仍可能返回的节点：非终止、未失败、非重复、尚未耗尽扩展预算且其子节点尚未达到奖励阈值的节点），再加上作为判别器最终补丁候选而保留的终止节点。控制器保留这个集合以及 CRIU --prev-images-dir 链上的每一个祖先，其余一律逐出。该规则从构造上就是安全的：被丢弃的只有搜索算法自身已宣告不可达的节点。

### 5.3. 与 Agent 框架的集成

我们为 LangGraph（langgraph）提供两个集成适配器：

(a) 透明 Checkpointer。一个实现 LangGraph BaseCheckpointSaver 接口的 Python 类。其 put() 方法调用 StateManager.checkpoint()，在写入图状态检查点的同时创建一个耦合的 OS 级快照；其 get() 方法调用 StateManager.restore() 同时回滚物理状态与逻辑状态。

(b) 工具包装。把 DeltaBox 的检查点/恢复暴露为 LangGraph 工具节点。Agent 或搜索策略可以把 sandbox_checkpoint 与 sandbox_restore 作为显式图动作调用，从而精细控制何时创建 OS 级快照。

## 6. 评测

### 6.1. 实验设置

硬件。所有实验都运行在一台 14 核 x86 CPU、32 GB 内存的服务器上。RL 训练扇出（图 8b–c）另外使用一个单节点 4 GPU 集群（每卡 96 GB）；当 B≥16 时，T_train 通过 FSDP 在所有四张 GPU 上做权重分片，因为 B=16、序列长度 768 时单 GPU 的激活内存就超过 96 GB。每个沙箱实例（基于 Firecracker microVM 的 DeltaBox）配置 4 个 vCPU、4 GB 内存和一个 XFS rootfs 块设备。

负载。我们聚焦从 SWE-bench Verified 中挑选的四类代表性_主要负载_，覆盖主要的 MCTS 轨迹形态：

- Django（胖进程）：一个 Web 框架修复任务。工作目录中等（约 358 MB），但进程状态复杂（大量已打开的文件描述符、已加载模块）。
- SymPy（读密集探索）：一个符号计算修复任务，其 MCTS 轨迹以只读检查类动作（grep、cat、测试发现）为主；按形态划分的轻量跳过测量见 §6.3.3。
- Astropy / Xarray（科学计算栈）：两个科学计算修复任务，带有大量基于 NumPy 的 import 面，工作目录不大。它们呈现相同的 MCTS 轨迹形态（进程状态占主导）。

更大范围的扫描还覆盖最多 10 个 SWE-bench Verified 仓库（为写放大与生产 MCTS 研究新增 Flask、Matplotlib、scikit-learn、pytest、pylint、Sphinx）；每个实验的覆盖范围见相应图注。

基线。

- copytree+replay：文件系统状态用 shutil.copytree 复制测试台目录；进程状态通过重新执行记录下的 EditCode 命令恢复（不重新调用 LLM；这些命令已持久化在轨迹中）。
- docker+replay：文件系统状态用 docker commit（每个检查点一个新镜像层，恢复时从提交的镜像 docker stop/rm/run）；进程状态通过在恢复的容器内重新执行记录下的 EditCode 命令恢复。
- Firecracker+dm-snapshot：通过 Firecracker 内置的 pause+dump 机制做 VM 级内存快照，并配一个 dm-snapshot CoW 层管理文件系统状态。表 2 同时报告 Firecracker 的 Full 与 Diff 两种模式。
- CRIU+File copy（shutil.copytree）：文件系统状态用 shutil.copytree；进程状态用 CRIU 对 Agent 进程转储与恢复。
- CRIU+Docker commit：文件系统状态用 docker commit；进程状态用 CRIU 对特权容器内的 Agent 进程转储与恢复。

### 6.2. 端到端性能

DeltaBox 的耦合检查点/恢复原语旨在服务两类截然不同的多迭代 Agent 负载：(i) 推理时的 MCTS 搜索，每次树扩展在父节点检查点、在新叶节点恢复；(ii) RL 训练扇出，每个训练步从一个热模板 fork 出 N 个并行 rollout 沙箱。两者都高频压测这个每次事件的单次原语。

#### 6.2.1. MCTS 搜索吞吐

我们刻画每种沙箱方案给 MCTS 搜索带来的每次迭代阻塞开销，并用一个端到端轨迹重放实验来印证表 2 的重放基准数字。

表 2. SWE-bench MCTS 轨迹上每次事件的均值阻塞时间（ms）。_ck/rs_ = 检查点/恢复；列名按 _进程恢复+文件系统恢复_ 的组合命名（基线定义见 §6.1）。DeltaBox 各列按分类器拆分：_LW_ = 纯读动作（整个检查点被跳过）；_std_ = 修改文件的动作（完整增量 CRIU 转储）；恢复侧按目标检查点的标签同样拆分。

| 工作负载 | replay+cp ck | replay+cp rs | replay+dk ck | replay+dk rs | FC-Full+dm ck | FC-Full+dm rs | FC-Diff+dm ck | FC-Diff+dm rs | CRIU+cp ck | CRIU+cp rs | CRIU+dk ck | CRIU+dk rs | DeltaBox LW ck | LW rs | std ck | std rs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Django | 379.6 | 516.2 | 48.7 | 1346.0 | 9463.4 | 251.3 | 478.7 | 1334.4 | 390.4 | 512.2 | 160.9 | 1383.7 | 2.1 | 21.5 | 14.9 | 4.7 |
| Astropy | 133.4 | 280.8 | 51.7 | 1368.3 | 7696.5 | 237.2 | 475.4 | 1490.3 | 383.8 | 532.9 | 176.3 | 1326.9 | 2.2 | 27.5 | 15.0 | 4.9 |
| SymPy | 112.2 | 152.7 | 49.6 | 1357.7 | 8579.8 | 249.1 | 531.2 | 1449.3 | 118.6 | 145.7 | 147.6 | 1374.4 | 1.6 | 24.2 | 13.8 | 5.9 |

表 2 把每次事件的延迟分解为检查点与恢复两个阶段。DeltaBox 的 std 检查点主要由一次异步增量 CRIU 转储构成，它被 LLM 推理所遮蔽（§4.2）；LW 检查点进一步缩小，因为纯读命令不会弄脏 upper 层。std 路径还会在检查点时创建一个热模板（Agent 自我 fork，父进程 SIGSTOP 成为该快照的冻结模板，子进程成为新的活动 Agent），因此后续恢复到该快照时直接从模板 fork，而无需重放一次完整的 CRIU 恢复（§4.2）。_恢复_位于 Agent 真正的关键路径上：在它返回之前，下一个 MCTS 迭代无法开始，而 DeltaBox 无论分类器标签如何都把恢复保持在毫秒量级。记录-重放类基线（replay+cp、replay+dk）用廉价的每次事件检查点换取了高出几个数量级的重加载-重放恢复；DeltaBox 反转了这一取舍：异步隐藏转储成本，并把关键路径上的恢复保持在毫秒级。

copytree 的恢复开销主要来自对测试台的 rmtree+copytree（各形态均值 153–516 ms），随已安装体积增长；检查点也要付出同样的单向复制代价，速率相近。docker commit 的检查点在各负载下都稳定在约 49–52 ms，因为其成本主要来自 docker daemon 的层元数据提交（与镜像内容无关）；其约 1.35 s 的恢复则在每次回滚时都要付出完整的容器拆除与重启代价，与脏状态多少无关。Firecracker Diff 在检查点只捕获自上次快照以来被弄脏的页（均值 475–531 ms），却把合并工作推给了恢复：每次恢复都需要先物化一份基础镜像的稀疏拷贝，再沿 MCTS 祖先链叠加 diff（在 100 次迭代轨迹中祖先链平均深度 4–10 时，均值 1.33–1.49 s）。

DeltaBox 的恢复成本按分类器路径拆分：标准标签只付出与模板 fork() 并发的 OverlayFS 层切换（均值 44–66 ms）；轻量父节点的情况还要遍历对称的 ovl_lazy_read_refresh 链。热模板池的交互与慢路径回退在 §6.3.3 讨论。Firecracker Diff 的恢复是 DeltaBox 的 139–325 倍，原型基线也处于相似量级（表 2）。

端到端地看，DeltaBox 显著降低了沙箱操作在 Agent 执行流中的开销：只有 OverlayFS sink ioctl（几毫秒；std 检查点的 CRIU 转储是异步的，隐藏在 1–9 s 的 LLM 推理窗口之下，§4.2）加上恢复延迟（5–25 ms），每次迭代合计约 10–30 ms。基线没有等效的推理遮蔽手段，其每次事件延迟完整落在关键路径上。图 6 绘出了表 2 对应事件的 CDF：在整个区间上，DeltaBox 的分布都位于各后端左侧 1–3 个数量级，且在尾部也没有交叉。当 LLM 往返时间降到秒级时，这些节省变得具有决定性（图 7）：在 MiMo-V2.5-Pro 约 20 s/次的调用下，状态管理开销只占总时间的一小部分，但在更快的推理速率下它将占据主导。

我们把五条 Qwen3-Coder-30B 的 MCTS 轨迹（LLM 往返中位数约 2 s，每条 100 次扩展 / 49 次回滚）端到端地重放于三种耦合状态管理后端：DeltaBox、Firecracker Diff 配 dm-snapshot 做文件系统回滚（FC-Diff+dm），以及 cloud-hypervisor 配 dm-snapshot（CHV+dm；我们以此近似 CubeSandbox（cubesandbox）规划中的事件级回滚，因为其开源版本尚未发布该能力）。为消除分类器带来的任何优势，我们在禁用 LW 分类器的情况下运行 DeltaBox（每个事件都强制走标准的 CRIU + overlay-sink 路径），与基线所提供的事件语义一致。图 7 把每个实例的耗时归一化到纯 LLM 下界：DeltaBox 稳定在 1.03–1.06×，FC-Diff+dm 达到 1.87–3.84×，CHV+dm 为 2.62–4.29×。在两个耦合文件系统基线上，状态管理占用总时间的 47–77%，而 DeltaBox 仅为 3–6%。

![图 6](articles/a50/images/a50-006.png)

图 6. 每次事件阻塞时间的 CDF，汇总了表 2 背后的 9 次轨迹重放（3 个负载 × 3 次重复）：(a) 检查点；(b) 恢复。DeltaBox 的分布相对每个耦合后端向左移动 1–3 个数量级，且该差距保持到尾部（在任意百分位都没有事件类别交叉）。

![图 7](articles/a50/images/a50-007.png)

图 7. 五个 SWE-bench Verified 实例上 100 次迭代 MCTS 轨迹（Qwen3-Coder-30B）的端到端时间，按实例归一化到纯 LLM 下界（1.0× = 纯 LLM 往返时间之和）。FC-Diff+dm 与 CHV+dm 各自把 VMM 与 dm-snapshot 配对以实现文件系统耦合；FC-Diff+dm 的链合并只沿 MCTS 祖先路径展开。CubeSandbox 近似方式的理由见 §6.2.1。

#### 6.2.2. Fork 原语吞吐

DeltaBox 的一个动机性负载是 RL 训练：每个训练步由一个热模板派生出 N 个并行子进程。我们从两个层面刻画 fork 原语的扩展行为：(i) 单机上的裸内核 fork() 成本（无 VM、无 overlayfs、无 CRIU），用于确定上限；(ii) 包含每子进程文件系统隔离与进程状态恢复的基底级扇出延迟，并与三种耦合基线比较。

| N | p50 (ms) | p99 (ms) | forks/s | RSS (MB) |
|---|---|---|---|---|
| 1 | 0.57 | 0.61 | 1419.2 | 9.4 |
| 4 | 0.78 | 1.31 | 999.7 | 42.3 |
| 16 | 1.67 | 4.67 | 519.8 | 169.8 |
| 64 | 5.47 | 14.74 | 165.9 | 679.4 |

表 3. 跨 18 条 SWE-bench MCTS 轨迹的 fork 扇出延迟与占用扫描（Qwen3-Coder-30B 与 MiMo V2.5-Pro，Django、SymPy、Xarray 三种形态各 ×3；每条轨迹重复 5 次）。供体 = DeltaBox 的 agent.py（仅标准库），父进程堆中载入真实轨迹，父进程 RSS 约 15 MB（LLM 客户端已通过 NPD 解耦，§4.2）。数值为 18 条轨迹的中位数；所有 (N, 指标) 下轨迹间 IQR < 20%。_forks/s_：N 除以总扇出时间。_RSS_：所有 N 个子进程的 /proc/<pid>/statm 常驻页合计（CoW 共享页对每个子进程各计一次）。

在所扫描的 N 范围内，fork 的 p50 随扇出宽度亚线性增长（N=1 时的 0.57 ms 到 N=64 时的 5.5 ms）；fork() 时的内核页表复制是主要成本。尾延迟约为 p50 的 3 倍，在最大扇出时偶见慢路径 fork（N=64 时 p99 = 14.7 ms）。每个子进程的常驻集约 11 MB，在所有 N 下都稳定：子进程继承父进程的 CoW 共享页，因此总占用线性增长（N 从 1 到 64 时为 9.4→679.4 MB）；在 N=16 时做的一次写敏感性测试（每个子进程弄脏一块 100 MB 的匿名缓冲区）显示每子进程常驻量恰好增加 100 MB，这确认空闲子进程仍以 CoW 共享为主，物理内存压力取决于每子进程的写工作集，而非父模板的大小。因此在我们目标规模下，fork 原语不是 RL 训练扇出的瓶颈。

基底级扇出成本。上面的 fork 原语扫描（表 3）只隔离了内核 fork()；生产环境中的树状 RL 扇出还要为每子进程的文件系统隔离付费，并且在未捕获进程状态的基线上，还要_重放_ K 个 pre-fork 的 Agent 动作来把进程状态重建到分支点等价的状态。图 8(a) 把比较扩展到五种基底：DeltaBox 的批量 fork-from-template（拓扑 A，单个 VM 内含 N 个子进程）、copytree+replay、docker commit+replay、Firecracker 全量快照恢复（拓扑 B，N 个独立容器/VM，各自重放 K 个动作），以及 CubeSandbox。

![图 8](articles/a50/images/a50-008.png)

图 8. RL 训练扇出特征，同一 GPU 集群上 5 种基底。(a) 单 GPU 上的 1:N 扇出延迟（144 MB 的人造匿名父模板；K=10 个 pre-fork 动作 × 每个 5 MB 中间状态；重复 5 次）。此处的父进程比表 3 中测得的 DeltaBox 真实 agent.py（约 15 MB）更大，因此该面板压测的是基底原语，而非 DeltaBox 生产环境下的父进程 RSS。(b) 单 GPU 上三个 Qwen 模型的 T_gen（批量 vLLM，256→512 tokens，重复 3 次），以及一个 Qwen2.5-7B LoRA-r16 前向+反向的 T_train（bf16、梯度检查点，重复 5 次）；B∈{1,4} 用单 GPU，B∈{16,64} 用 4 GPU（FSDP，见 §6.1）。(c) Qwen2.5-7B 在 N∈{16,64} 时的同步 GPU 利用率 (T_gen+T_train)/(sandbox+T_gen+T_train)，由 (a) 与 (b) 直接计算。

在整个测量区间内，DeltaBox 比每一种拓扑 B 基线都快一个数量级或更多（图 8(a)）。面对两个基于 VM 的基线，差距在 N=64 时收窄：Firecracker 的 lazy-mmap 恢复在 N 个并行进程之间摊销得不错，而 CubeSandbox 的多步恢复 API（spawn、等待套接字、轮询 vm.info 至就绪、vm.resume）在竞争下会累积每实例延迟。拓扑 A 的结构性优势在于：全部 N 个子进程通过写时复制共享内核页与 overlayfs lower 层，因此内存与文件系统基底成本随 N 亚线性增长。

图 8(a) 中的基底扇出延迟会直接转化为 on-policy RL 训练中的 GPU 空闲时间。我们用 vLLM（vllm）批量离线推理测量 T_gen（256→512 tokens，B=N 个并发 rollout）：Qwen3-4B 为 1.21–3.21 s，Qwen2.5-7B-Instruct 为 1.63–3.29 s，Qwen3-14B 为 3.03–6.48 s，覆盖 N=1–64（图 8(b)）。我们还测量了一个 Qwen2.5-7B LoRA 前向+反向（rank 16、bf16、梯度检查点）的 T_train：单 GPU 上 B=1,4 时为 0.22, 0.79 s；4 GPU 上使用 FSDP 时 B=16,64（每 GPU 微批 4，梯度累积 1 与 4）为 1.14, 4.51 s（图 8(b)）。从 B=16 起就需要多 GPU，因为序列长度 768 时的单 GPU 激活已超过 96 GB。4 GPU 的每 token 成本为 0.093 ms/token-instance，比单 GPU 每 token 成本（B=4 时为 0.258 ms）快 2.77 倍，这要归功于数据并行的计算并行，是生产级 RL 训练的现实工作点。

同步模式下，step = sandbox + T_gen + T_train，GPU util = (T_gen + T_train)/step。我们在单 GPU 上用 5 步完整同步循环（真实 copytree + vLLM + LoRA 前向/反向）端到端验证了这一公式：实测 GPU 忙碌比例为 26.2%，模型预测为 26.5%，相差 0.32 个百分点，且分阶段利用率与模型吻合（沙箱/生成/训练分别为 0.5%/73%/99%）。在 7B 模型、N∈{16,64} 时（图 8(c)），DeltaBox 达到接近饱和的 GPU 利用率，而 copytree/docker 明显偏低；N=64 时差距进一步拉大，因为更快的多 GPU 训练放大了沙箱成本的相对占比。

生产级框架（verl（verl）的 fully_async、OpenRLHF（openrlhf））通过把训练器与采样器解耦来弥补同步差距，代价是_陈旧度_（verl 阈值 < 1）。在多 GPU 的 T_train 下，训练器足够快，以至于在 N=16 时_全部五种基底_都超过了陈旧度阈值：总陈旧度为 DeltaBox 1.61、Firecracker 1.80、CubeSandbox 1.98、copytree 3.25、docker 3.11，DeltaBox 最接近阈值。N=64 时更长的 T_train = 4.51 s 把 DeltaBox（陈旧度 0.75）与 Firecracker（0.80）拉回阈值之下；CubeSandbox 的 1.11 略微超标；copytree（2.40）与 docker（2.21）明显超限。

### 6.3. 扩展研究

#### 6.3.1. 检查点/恢复延迟

表 4 给出详细的延迟拆分，展示在真实负载（SWE-bench）下 DeltaBox 各组件的成本。

检查点延迟。每步检查点成本主要由增量 CRIU 转储加串行的模板 fork 尾部构成；DeltaFS ioctl 并发运行，是两者中较小的一项（表 4）。

恢复延迟。快路径上模板 fork() 占主导（随 Agent RSS 通过页表 CoW 线性增长），DeltaFS ioctl 重叠在 fork 窗口内；慢路径只在首次恢复或 GC 逐出后使用（表 4）。

随文件系统脏量的扩展。在每次事件 1–128 MB 的 urandom 填充（不可压缩）脏数据下（图 9；受控微基准，因为真实的 swe-search 编辑聚集在 ≤100 KB），DeltaBox-std 检查点只轻微增长，DeltaBox-LW 保持平稳。三个语义对等的基线按机制分化：copytree+CRIU 在检查点侧上升，因为线性 copytree 在大尺寸下占主导；FC-Diff 在检查点侧平稳（无论脏量多少都要写出整个 VM 内存镜像），在恢复侧随 Diff 链合并且单调变长而增长；CubeSandbox 每个事件都写完整 VM 镜像，因此两侧都高。DeltaFS 的 delta sink 与 DeltaCR 由控制器管理的增量 CRIU 链（§4.2）把延迟与文件系统脏量、累积链长两者都解耦。

![图 9](articles/a50/images/a50-009.png)

图 9. 每次事件 ckpt/恢复 延迟随每次事件 upper 层脏量的变化，5 种耦合状态后端（受控微基准；每种尺寸 1 次预热 + 3 次重复；80 MB 的 Python 进程；FC-Diff 与 CubeSandbox 使用 2 GB VM）。五个后端都同时捕获文件系统状态与进程状态，以便与 DeltaBox 语义对等。

Async-warm 的成本。async-warm 作用于两条恢复路径：在常见的快路径上，它在模板 fork() 之后预先支付 CoW 缺页；在慢路径上，它与 CRIU 从 tmpfs 转储镜像经 userfaultfd 换入页面并行。下面刻画快路径，因为它是主导情形；慢路径沿用同样的空闲窗口吸收逻辑。DeltaBox 基于 fork 的恢复之所以快，正是因为只复制页表：新子进程立即在仍与模板共享的页上运行，关键路径上没有物理内存复制。另一面是每一页都是 CoW 共享的，因此若不干预，Agent 对每个热页的首次写入都会在关键路径上触发一次同步 CoW 缺页，在恢复后的那一轮里累积出数百微秒的延迟。async-warm 从关键路径之外的 GSD 守护线程预先支付这些缺页，使 Agent 之后的写入发现页面已私有。图 10 验证了在现实的 LLM 空闲窗口下，惰性 CoW 恢复不会累积 fork 后的缺页债务。

表 4. DeltaBox 组件延迟拆分，SWE-bench Astropy/Django/SymPy 的均值（各负载方差 ≤4%）。快路径是常见情形；慢路径在模板被逐出时运行。

| 组件 | ck | rs（快路径） | rs（慢路径） |
|---|---|---|---|
| DeltaFS 层切换（ioctl） | 1.12 | 1.66† | 1.66† |
| DeltaCR 增量转储 + fork | 13.45∥ | — | — |
| DeltaCR 模板 fork（单独） | — | 3.75† | — |
| DeltaCR CRIU 恢复（单独） | — | — | 7.25† |
| 热页 async-warm | — | 异步‡ | 异步‡ |
| Agent 感知到的阻塞 | 𝟎∥ | 5.14§ | 8.04§ |

†ioctl 与 fork/CRIU 并发执行；Agent 感知到的阻塞为并行各分量的最大值。 ‡异步页面预热，Agent 不会感知：快路径上由 GSD 线程在 fork() 之后预先触碰热区以吸收 CoW 缺页；慢路径上由 CRIU 的 lazy-pages 守护进程与恢复后的 Agent 并发处理剩余缺页（图 10，§4.2）。 §恢复总耗时比并行分量的最大值多 0.5–2.2 ms，原因是调度与分发开销。 ∥检查点期间 Agent 已经阻塞在 LLM 推理上；沙箱本地 OS 工作的 14.57 ms（ioctl+增量转储+fork）通过 Network Proxy Daemon 与这个窗口重叠（§4.2），除 LLM 等待外对 Agent 造成的可感知阻塞为零。

比较。在耦合后端的比较中，DeltaBox 的快路径恢复是唯一达到毫秒级的点（表 4、表 2）：它只转储 Agent 的私有页而非整个 VM 镜像，并避免了回滚时的容器重启。

![图 10](articles/a50/images/a50-010.png)

图 10. 每次事件的 CoW 缺页吸收量与恢复后空闲窗口的关系（50 次 swe-search MCTS 恢复事件）。阴影带：来自 2,311 次 LLM 驱动的恢复事件的 p1–p99 空闲区间。

#### 6.3.2. 写放大

我们对真实的 swe-search Agent 编辑（尺寸 1–256 KB）测量每次编辑的_copy-up 字节数_（重新物化到 upper 层的文件数据）与_物理 I/O 字节数_（写入的 loopback 扇区，含日志与元数据），覆盖 ext4、XFS 与 XFS+reflink 三种配置。

reflink 在 copy-up 上的节省随文件大小增长；不带 reflink 的 XFS 没有任何优势。图 11(a) 显示 ext4 与不带 reflink 的 XFS 在每个分箱上都重合：修改已有文件时两者都做整文件重拷，因此每次编辑的 copy-up 随文件大小线性增长。感知 reflink 的 copy-up 与 lower 层共享 extent；只有部分写入真正弄脏的那些 4 KB 块计入被复制的字节，因此 reflink 曲线位于无 reflink 曲线之下，但斜率相同。该收益随文件大小的增长比渐进的块共享模型预测的要温和，因为真实编辑很少落在文件末尾附近——那里 reflink 前缀本该最大。

物理 I/O 的减少来自 XFS 元数据效率与 reflink 两方面。图 11(b) 显示，在小文件上 XFS 更轻的元数据记账占主导（1–8 KB 时从 132 KB 降到 26 KB，reflink 贡献很小），而在大文件上 reflink 的块共享占主导（128–256 KB 时从 315 KB 降到 141 KB）。两种机制在编辑尺寸范围内互补。

![图 11](articles/a50/images/a50-011.png)

图 11. 每次编辑的 copy-up 字节数 (a) 与物理 I/O 字节数 (b) 随被编辑文件大小的变化（双对数）；三种文件系统配置下的真实 SWE-bench Agent 编辑，按分箱取中位数。阴影带标出典型的 Agent 编辑范围。ext4 与不带 reflink 的 XFS 在 (a) 上重合：copy-up 收益完全来自 reflink，而不是 XFS。

#### 6.3.3. 自适应优化的效果

轻量跳过比例。在跨 9 个 SWE-bench Verified 仓库的 87 次生产 MCTS 运行中（共 1,689 个检查点事件），语义分类器把那些 Agent 动作既不修改进程内存也不写入 upper 层的整个检查点省去。9 个仓库合并后的加权平均跳过比例为 62.0%。LW 省去的主要收益是降低 VM 内 tmpfs 快照存储的 RAM 压力，而不是检查点延迟——因为标准路径上的 CRIU 转储是异步的，已被 LLM 推理遮蔽（§6.2.1）；当某个事件_确实_阻塞在 Agent 关键路径上时，LW 只节省表 2 所记录的毫秒级 ioctl 跳过余量。

![图 12](articles/a50/images/a50-012.png)

图 12. 87 次 MCTS 运行、9 个 SWE-bench Verified 仓库共 1,689 个检查点事件的每次事件检查点延迟。_Adaptive_：纯读命令（_LW_，蓝色；n=1047）跳过转储；修改文件系统的命令（_std_，橙色；n=642）走完整增量转储。_Standard_（灰色虚线）：同样的事件强制走 std 路径；62.0% 的事件落向 LW 峰。

GC 效果。在一个中等分支因子与深度的压力测试中，GC 机制在每个剪枝事件回收快照存储。GC 异步运行，不给活动检查点路径增加可观测延迟。不做 GC 时累积存储单调增长；做 GC 时存储有界，并与存活分支数成正比。

#### 6.3.4. 累积存储开销

对存在 GB 级缓存文件的工作负载，轻量跳过与 XFS reflink 的组合被设计用来相对于整文件复制基线降低累积快照占用；图 11(a) 量化了 100 KB 每文件尺度下的每快照 copy-up 节省，(b) 展示了由此带来的设备物理写入减少。在 9 条 SWE-bench MCTS 轨迹上（按 agent.py 控制器大小配置的 Python 进程、用真实 criu dump 重放），可达性感知 GC（§5.2.1）把 DeltaBox 的轨迹末尾转储存储相对于保留每个检查点减少 46–63%（图 13）。

![图 13](articles/a50/images/a50-013.png)

图 13. 9 个 SWE-bench 实例（每种形态 3 个，取平均）的轨迹末尾 CRIU 转储存储，按匹配 Mode A 占用的 5 MB Python 进程用真实 criu dump 重放。比较对象：可达性感知 GC（§5.2.1）与保留每个检查点。

## 7. 相关工作

Agent 沙箱。近期的 Agent 沙箱（cubesandbox；daytona；e2b；zeroboot；ftsandbox）主要优化隔离与启动延迟，但只提供粗粒度的回滚。Daytona 的 OCI 工作区（daytona）使用 Docker 层提交，丢失活的进程状态。E2B（e2b）使用 Firecracker microVM 与预热模板，改善了隔离，但仍保留 VM 粒度的快照成本。ZeroBoot（zeroboot）用 KVM 级 CoW 内存把 VM 克隆推进了一步，但每个分支仍是一个完整的 VM，共享一个块设备，带有内核级脏状态，且无法为同一 VM 内的多条轨迹提供独立回滚。Yan 的容错沙箱（ftsandbox）朝事务化的 Agent 执行迈进，但其基于工具拦截与用户态 CoW 模拟的文件系统回滚只能达到秒级检查点，且没有耦合的内存快照。DeltaBox 把沙箱抽象保持得足够轻量，以容纳单个 VM 内的许多分支，同时为有状态 Agent 的搜索与训练负载提供几十毫秒级的文件系统-内存耦合检查点/恢复。

面向无服务器计算的沙箱。无服务器系统早已优化沙箱复用、冷启动与快照恢复，但其复用单元是一次函数调用，而不是一条长生命周期 Agent 轨迹内部的回滚点。TrEnv-X（trenv-x）使用由 CXL 或 RDMA 内存池支撑的 OS 级内存模板，在多次调用之间复用沙箱；更早的冷启动系统则为短生命周期函数加速进程创建、语言运行时初始化或恢复后的缺页处理（catalyzer；seuss；sock；reap；faasnap；spice）；Spice（spice）进一步用 Overlay VMA 把恢复路径上的缺页处理移入内核。这些技术与 DeltaBox 正交：无服务器实例通常恢复一个计算镜像后处理一个请求，而 DeltaBox 在一个任务内部反复下行与回溯。

检查点优化。现有检查点系统（10.1145/3698038.3698510；557874；10.1145/2814576.2814802；470583；10.1145/3477132.3483563；10.5555/1267411.1267429）提供了重要的构建模块，但都没有提供有状态 Agent 所需的耦合、细粒度回滚接口。CRIU（criu）支持进程级检查点/恢复，是 DeltaCR 增量转储路径的基础；DMTCP（dmtcp）面向透明分布式检查点，而非基于 Linux soft-dirty 的高频 Agent 快照。Firecracker（firecracker）与 Sabre（sabre）恢复整个 VM，对单个 VM 内部隔离的分支而言过于粗糙。Btrfs（btrfs）与 ZFS（zfs）的文件系统快照提供块级 CoW，但需要不同的存储栈；EROFS（erofs）提供只读 overlay 层，却不能替代可写的 upperdir。DeltaFS 则是在 XFS reflink 之上热切换 overlayfs 层。应用层上，LangGraph（langgraph）与 LangChain（langchain）检查点的是逻辑 Agent 状态，无法撤销已执行命令的效果。

## 8. 结论

我们提出 DeltaBox，一个 OS 级可回滚沙箱，旨在加速测试时树搜索与强化学习等 AI Agent 负载。认识到后续 Agent 状态高度相似，DeltaBox 摒弃完整状态复制，转而采用基于 diff 的检查点与恢复。为此，DeltaFS 实现了动态、免卸载的 overlayfs 层切换以支持文件系统 C/R，DeltaCR 则利用增量转储与热模板 fork 实现内存 C/R。

## 参考文献

> 说明：参考文献条目保留英文原文，未翻译，按原文顺序照录如下（正文中以上标式键名或（作者, 年份）形式引用）。

-   (1)
-   Jimenez et al. (2024) Carlos E Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik Narasimhan. 2024. SWE-bench: Can Language Models Resolve Real-world Github Issues?. In _International Conference on Learning Representations_, B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun (Eds.), Vol. 2024. 54107–54157. [https://proceedings.iclr.cc/paper\_files/paper/2024/file/edac78c3e300629acfe6cbe9ca88fb84-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2024/file/edac78c3e300629acfe6cbe9ca88fb84-Paper-Conference.pdf)
-   Zhou et al. (2024) Shuyan Zhou, Frank F Xu, Hao Zhu, Xuhui Zhou, Robert Lo, Abishek Sridhar, Xianyi Cheng, Tianyue Ou, Yonatan Bisk, Daniel Fried, Uri Alon, and Graham Neubig. 2024. WebArena: A Realistic Web Environment for Building Autonomous Agents. In _International Conference on Learning Representations_, B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun (Eds.), Vol. 2024. 15585–15606. [https://proceedings.iclr.cc/paper\_files/paper/2024/file/4410c0711e9154a7a2d26f9b3816d1ef-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2024/file/4410c0711e9154a7a2d26f9b3816d1ef-Paper-Conference.pdf)
-   Yao et al. (2023) Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. 2023. ReAct: Synergizing Reasoning and Acting in Language Models. arXiv:2210.03629 \[cs.CL\] [https://arxiv.org/abs/2210.03629](https://arxiv.org/abs/2210.03629)
-   E2B (2024) E2B. 2024. E2B: The Enterprise AI Agent Cloud. [https://e2b.dev](https://e2b.dev/).
-   Snell et al. (2025) Charlie Snell, Jaehoon Lee, Kelvin Xu, and Aviral Kumar. 2025. Scaling LLM Test-Time Compute Optimally Can be More Effective than Scaling Parameters for Reasoning. In _International Conference on Learning Representations_, Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu (Eds.), Vol. 2025. 10131–10165. [https://proceedings.iclr.cc/paper\_files/paper/2025/file/1b623663fd9b874366f3ce019fdfdd44-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2025/file/1b623663fd9b874366f3ce019fdfdd44-Paper-Conference.pdf)
-   Zhou et al. (2024) Andy Zhou, Kai Yan, Michal Shlapentokh-Rothman, Haohan Wang, and Yu-Xiong Wang. 2024. Language agent tree search unifies reasoning, acting, and planning in language models. In _Proceedings of the 41st International Conference on Machine Learning_ (Vienna, Austria) _(ICML’24)_. JMLR.org, Article 2572, 23 pages.
-   Zhang et al. (2025) Cheng Zhang, Erhu Feng, Xi Zhao, Yisheng Zhao, Wangbo Gong, Jiahui Sun, Dong Du, Zhichao Hua, Yubin Xia, and Haibo Chen. 2025. MobiAgent: A Systematic Framework for Customizable Mobile Agents. arXiv:2509.00531 \[cs.MA\] [https://arxiv.org/abs/2509.00531](https://arxiv.org/abs/2509.00531)
-   The OpenClaw Project (2026) The OpenClaw Project. 2026. openclaw/openclaw: Your own personal AI assistant. Any OS. Any Platform. The lobster way. [https://github.com/openclaw/openclaw](https://github.com/openclaw/openclaw).
-   OpenAI (2024) OpenAI. 2024. OpenAI o1 System Card. arXiv:2412.16720 \[cs.AI\] [https://arxiv.org/abs/2412.16720](https://arxiv.org/abs/2412.16720)
-   DeepSeek-AI (2025) DeepSeek-AI. 2025. DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning. arXiv:2501.12948 \[cs.AI\] [https://arxiv.org/abs/2501.12948](https://arxiv.org/abs/2501.12948)
-   Brown et al. (2024) Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré, and Azalia Mirhoseini. 2024. Large Language Monkeys: Scaling Inference Compute with Repeated Sampling. arXiv:2407.21787 \[cs.LG\] [https://arxiv.org/abs/2407.21787](https://arxiv.org/abs/2407.21787)
-   He et al. (2026) Jingkai He, Tianjian Li, Erhu Feng, Dong Du, Qian Liu, Tao Liu, Yubin Xia, and Haibo Chen. 2026. History Doesn’t Repeat Itself but Rollouts Rhyme: Accelerating Reinforcement Learning with RhymeRL. In _Proceedings of the 31st ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 2_ (USA) _(ASPLOS ’26)_. Association for Computing Machinery, New York, NY, USA, 929–945. [https://doi.org/10.1145/3779212.3790172](https://doi.org/10.1145/3779212.3790172)
-   Shao et al. (2024) Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, Y. K. Li, Y. Wu, and Daya Guo. 2024. DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models. arXiv:2402.03300 \[cs.CL\] [https://arxiv.org/abs/2402.03300](https://arxiv.org/abs/2402.03300)
-   Yu et al. (2025) Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan, Xiaochen Zuo, Yu Yue, Weinan Dai, Tiantian Fan, Gaohong Liu, juncai liu, LingJun Liu, Xin Liu, Haibin Lin, Zhiqi Lin, Bole Ma, Guangming Sheng, Yuxuan Tong, Chi Zhang, Mofan Zhang, Ru Zhang, Wang Zhang, Hang Zhu, Jinhua Zhu, Jiaze Chen, Jiangjie Chen, Chengyi Wang, Hongli Yu, Yuxuan Song, Xiangpeng Wei, Hao Zhou, Jingjing Liu, Wei-Ying Ma, Ya-Qin Zhang, Lin Yan, Yonghui Wu, and Mingxuan Wang. 2025. DAPO: An Open-Source LLM Reinforcement Learning System at Scale. In _Advances in Neural Information Processing Systems_, D. Belgrave, C. Zhang, H. Lin, R. Pascanu, P. Koniusz, M. Ghassemi, and N. Chen (Eds.), Vol. 38. Curran Associates, Inc., 113222–113244. [https://proceedings.neurips.cc/paper\_files/paper/2025/file/a4277440d50f1f15d2cb4c14f7e0c0d2-Paper-Conference.pdf](https://proceedings.neurips.cc/paper_files/paper/2025/file/a4277440d50f1f15d2cb4c14f7e0c0d2-Paper-Conference.pdf)
-   Ao et al. (2022) Lixiang Ao, George Porter, and Geoffrey M. Voelker. 2022. FaaSnap: FaaS made fast using snapshot-based VMs. In _Proceedings of the Seventeenth European Conference on Computer Systems_ (Rennes, France) _(EuroSys ’22)_. Association for Computing Machinery, New York, NY, USA, 730–746. [https://doi.org/10.1145/3492321.3524270](https://doi.org/10.1145/3492321.3524270)
-   Du et al. (2020) Dong Du, Tianyi Yu, Yubin Xia, Binyu Zang, Guanglu Yan, Chenggang Qin, Qixuan Wu, and Haibo Chen. 2020. Catalyzer: Sub-millisecond Startup for Serverless Computing with Initialization-less Booting. In _Proceedings of the Twenty-Fifth International Conference on Architectural Support for Programming Languages and Operating Systems_ (Lausanne, Switzerland) _(ASPLOS ’20)_. Association for Computing Machinery, New York, NY, USA, 467–481. [https://doi.org/10.1145/3373376.3378512](https://doi.org/10.1145/3373376.3378512)
-   Ustiugov et al. (2021) Dmitrii Ustiugov, Plamen Petrov, Marios Kogias, Edouard Bugnion, and Boris Grot. 2021. Benchmarking, analysis, and optimization of serverless function snapshots. In _Proceedings of the 26th ACM International Conference on Architectural Support for Programming Languages and Operating Systems_ (Virtual, USA) _(ASPLOS ’21)_. Association for Computing Machinery, New York, NY, USA, 559–572. [https://doi.org/10.1145/3445814.3446714](https://doi.org/10.1145/3445814.3446714)
-   Chai et al. (2025) Xiaohu Chai, Tianyu Zhou, Keyang Hu, Jianfeng Tan, Tiwei Bie, Anqi Shen, Dawei Shen, Qi Xing, Shun Song, Tongkai Yang, Le Gao, Feng Yu, Zhengyu He, Dong Du, Yubin Xia, Kang Chen, and Yu Chen. 2025. Fork in the road: reflections and optimizations for cold start latency in production serverless systems. In _Proceedings of the 19th USENIX Conference on Operating Systems Design and Implementation_ (Boston, MA, USA) _(OSDI ’25)_. USENIX Association, USA, Article 28, 20 pages.
-   Cvetković et al. (2024) Lazar Cvetković, François Costa, Mihajlo Djokic, Michal Friedman, and Ana Klimovic. 2024. Dirigent: Lightweight Serverless Orchestration. In _Proceedings of the ACM SIGOPS 30th Symposium on Operating Systems Principles_ (Austin, TX, USA) _(SOSP ’24)_. Association for Computing Machinery, New York, NY, USA, 369–384. [https://doi.org/10.1145/3694715.3695966](https://doi.org/10.1145/3694715.3695966)
-   Du et al. (2022) Dong Du, Qingyuan Liu, Xueqiang Jiang, Yubin Xia, Binyu Zang, and Haibo Chen. 2022. Serverless computing on heterogeneous computers. In _Proceedings of the 27th ACM International Conference on Architectural Support for Programming Languages and Operating Systems_ (Lausanne, Switzerland) _(ASPLOS ’22)_. Association for Computing Machinery, New York, NY, USA, 797–813. [https://doi.org/10.1145/3503222.3507732](https://doi.org/10.1145/3503222.3507732)
-   Li et al. (2022) Zijun Li, Jiagan Cheng, Quan Chen, Eryu Guan, Zizheng Bian, Yi Tao, Bin Zha, Qiang Wang, Weidong Han, and Minyi Guo. 2022. RunD: A Lightweight Secure Container Runtime for High-density Deployment and High-concurrency Startup in Serverless Computing. In _2022 USENIX Annual Technical Conference (USENIX ATC 22)_. USENIX Association, Carlsbad, CA, 53–68. [https://www.usenix.org/conference/atc22/presentation/li-zijun-rund](https://www.usenix.org/conference/atc22/presentation/li-zijun-rund)
-   Yu et al. (2024) Hanfei Yu, Rohan Basu Roy, Christian Fontenot, Devesh Tiwari, Jian Li, Hong Zhang, Hao Wang, and Seung-Jong Park. 2024. RainbowCake: Mitigating Cold-starts in Serverless with Layer-wise Container Caching and Sharing. In _Proceedings of the 29th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 1_ (La Jolla, CA, USA) _(ASPLOS ’24)_. Association for Computing Machinery, New York, NY, USA, 335–350. [https://doi.org/10.1145/3617232.3624871](https://doi.org/10.1145/3617232.3624871)
-   Huang et al. (2024) Jialiang Huang, MingXing Zhang, Teng Ma, Zheng Liu, Sixing Lin, Kang Chen, Jinlei Jiang, Xia Liao, Yingdi Shan, Ning Zhang, Mengting Lu, Tao Ma, Haifeng Gong, and YongWei Wu. 2024. TrEnv: Transparently Share Serverless Execution Environments Across Different Functions and Nodes. In _Proceedings of the ACM SIGOPS 30th Symposium on Operating Systems Principles_ (Austin, TX, USA) _(SOSP ’24)_. Association for Computing Machinery, New York, NY, USA, 421–437. [https://doi.org/10.1145/3694715.3695967](https://doi.org/10.1145/3694715.3695967)
-   Szekely et al. (2024) Ariel Szekely, Adam Belay, Robert Morris, and M. Frans Kaashoek. 2024. Unifying serverless and microservice workloads with SigmaOS. In _Proceedings of the ACM SIGOPS 30th Symposium on Operating Systems Principles_ (Austin, TX, USA) _(SOSP ’24)_. Association for Computing Machinery, New York, NY, USA, 385–402. [https://doi.org/10.1145/3694715.3695947](https://doi.org/10.1145/3694715.3695947)
-   E2B (2026) E2B. 2026. E2B Sandbox persistence. [https://e2b.dev/docs/sandbox/persistence](https://e2b.dev/docs/sandbox/persistence).
-   The CRIU Project (2011) The CRIU Project. 2011. CRIU: Checkpoint/Restore In Userspace. [https://criu.org](https://criu.org/).
-   Agache et al. (2020) Alexandru Agache, Marc Brooker, Andreea Florescu, Alexandra Iordache, Anthony Liguori, Rolf Neugebauer, Phil Piwonka, and Diana-Maria Popa. 2020. Firecracker: lightweight virtualization for serverless applications. In _Proceedings of the 17th Usenix Conference on Networked Systems Design and Implementation_ (Santa Clara, CA, USA) _(NSDI’20)_. USENIX Association, USA, 419–434.
-   DeepSeek-AI (2026) DeepSeek-AI. 2026. _DeepSeek-V4 Technical Report_. Technical Report. DeepSeek-AI. [https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/DeepSeek\_V4.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/blob/main/DeepSeek_V4.pdf)
-   Tencent Cloud (2026) Tencent Cloud. 2026. CubeSandbox. [https://github.com/TencentCloud/CubeSandbox](https://github.com/TencentCloud/CubeSandbox).
-   Xie et al. (2024) Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao, Toh Jing Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, Yitao Liu, Yiheng Xu, Shuyan Zhou, Silvio Savarese, Caiming Xiong, Victor Zhong, and Tao Yu. 2024. OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments. In _Advances in Neural Information Processing Systems_, A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (Eds.), Vol. 37. Curran Associates, Inc., 52040–52094. [https://doi.org/10.52202/079017-1650](https://doi.org/10.52202/079017-1650)
-   Liu et al. (2024) Xiao Liu, Hao Yu, Hanchen Zhang, Yifan Xu, Xuanyu Lei, Hanyu Lai, Yu Gu, Hangliang Ding, Kaiwen Men, Kejuan Yang, Shudan Zhang, Xiang Deng, Aohan Zeng, Zhengxiao Du, Chenhui Zhang, Sheng Shen, Tianjun Zhang, Yu Su, Huan Sun, Minlie Huang, Yuxiao Dong, and Jie Tang. 2024. AgentBench: Evaluating LLMs as Agents. In _International Conference on Learning Representations_, B. Kim, Y. Yue, S. Chaudhuri, K. Fragkiadaki, M. Khan, and Y. Sun (Eds.), Vol. 2024. 52989–53046. [https://proceedings.iclr.cc/paper\_files/paper/2024/file/e9df36b21ff4ee211a8b71ee8b7e9f57-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2024/file/e9df36b21ff4ee211a8b71ee8b7e9f57-Paper-Conference.pdf)
-   Yang et al. (2024) John Yang, Carlos Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press. 2024. SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering. In _Advances in Neural Information Processing Systems_, A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet, J. Tomczak, and C. Zhang (Eds.), Vol. 37. Curran Associates, Inc., 50528–50652. [https://doi.org/10.52202/079017-1601](https://doi.org/10.52202/079017-1601)
-   Wang et al. (2025) Xingyao Wang, Boxuan Li, Yufan Song, Frank F Xu, Xiangru Tang, Mingchen Zhuge, Jiayi Pan, Yueqi Song, Bowen Li, Jaskirat Singh, Hoang Tran, Fuqiang Li, Ren Ma, Mingzhang Zheng, Bill Qian, Daniel Shao, Niklas Muennighoff, Yizhe Zhang, Binyuan Hui, Junyang Lin, Robert Brennan, Hao Peng, Heng Ji, and Graham Neubig. 2025. OpenHands: An Open Platform for AI Software Developers as Generalist Agents. In _International Conference on Learning Representations_, Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu (Eds.), Vol. 2025. 65882–65919. [https://proceedings.iclr.cc/paper\_files/paper/2025/file/a4b6ad6b48850c0c331d1259fc66a69c-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2025/file/a4b6ad6b48850c0c331d1259fc66a69c-Paper-Conference.pdf)
-   Gauthier (2023) Paul Gauthier. 2023. Aider: AI Pair Programming in Your Terminal. [https://aider.chat/](https://aider.chat/).
-   Oakes et al. (2018) Edward Oakes, Leon Yang, Dennis Zhou, Kevin Houck, Tyler Harter, Andrea Arpaci-Dusseau, and Remzi Arpaci-Dusseau. 2018. SOCK: Rapid Task Provisioning with Serverless-Optimized Containers. In _2018 USENIX Annual Technical Conference (ATC)_. USENIX Association, 57–70. [https://www.usenix.org/conference/atc18/presentation/oakes](https://www.usenix.org/conference/atc18/presentation/oakes)
-   Cadden et al. (2020) James Cadden, Thomas Unger, Yara Awad, Han Dong, Orran Krieger, and Jonathan Appavoo. 2020. SEUSS: skip redundant paths to make serverless fast. In _Proceedings of the Fifteenth European Conference on Computer Systems_ (Heraklion, Greece) _(EuroSys ’20)_. Association for Computing Machinery, New York, NY, USA, Article 32, 15 pages. [https://doi.org/10.1145/3342195.3392698](https://doi.org/10.1145/3342195.3392698)
-   Lazarev et al. (2024) Nikita Lazarev, Varun Gohil, James Tsai, Andy Anderson, Bhushan Chitlur, Zhiru Zhang, and Christina Delimitrou. 2024. Sabre: hardware-accelerated snapshot compression for serverless MicroVMs. In _Proceedings of the 18th USENIX Conference on Operating Systems Design and Implementation_ (Santa Clara, CA, USA) _(OSDI’24)_. USENIX Association, USA, Article 1, 18 pages.
-   LangChain, Inc. (2024) LangChain, Inc. 2024. LangGraph: Building Stateful, Multi-Actor Applications with LLMs. [https://github.com/langchain-ai/langgraph](https://github.com/langchain-ai/langgraph).
-   Luo et al. (2025) Xufang Luo, Yuge Zhang, Zhiyuan He, Zilong Wang, Siyun Zhao, Dongsheng Li, Luna K. Qiu, and Yuqing Yang. 2025. Agent Lightning: Train ANY AI Agents with Reinforcement Learning. arXiv:2508.03680 \[cs.AI\] [https://arxiv.org/abs/2508.03680](https://arxiv.org/abs/2508.03680)
-   Antoniades et al. (2025) Antonis Antoniades, Albert Örwall, Kexun Zhang, Yuxi Xie, Anirudh Goyal, and William Wang. 2025. SWE-Search: Enhancing Software Agents with Monte Carlo Tree Search and Iterative Refinement. In _International Conference on Learning Representations_, Y. Yue, A. Garg, N. Peng, F. Sha, and R. Yu (Eds.), Vol. 2025. 64485–64515. [https://proceedings.iclr.cc/paper\_files/paper/2025/file/a1e6783e4d739196cad3336f12d402bf-Paper-Conference.pdf](https://proceedings.iclr.cc/paper_files/paper/2025/file/a1e6783e4d739196cad3336f12d402bf-Paper-Conference.pdf)
-   LangChain, Inc. (2022) LangChain, Inc. 2022. LangChain: Building Applications with LLMs through Composability. [https://github.com/langchain-ai/langchain](https://github.com/langchain-ai/langchain).
-   Kwon et al. (2023) Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E. Gonzalez, Hao Zhang, and Ion Stoica. 2023. Efficient Memory Management for Large Language Model Serving with PagedAttention. In _Proceedings of the ACM SIGOPS 29th Symposium on Operating Systems Principles_ _(SOSP ’23)_.
-   Sheng et al. (2025) Guangming Sheng, Chi Zhang, Zilingfeng Ye, Xibin Wu, Wang Zhang, Ru Zhang, Yanghua Peng, Haibin Lin, and Chuan Wu. 2025. HybridFlow: A Flexible and Efficient RLHF Framework. In _Proceedings of the Twentieth European Conference on Computer Systems_ _(EuroSys ’25)_.
-   Hu et al. (2024) Jian Hu, Xibin Wu, Zilin Zhu, Xianyu, Weixun Wang, Dehao Zhang, and Yu Cao. 2024. OpenRLHF: An Easy-to-use, Scalable and High-performance RLHF Framework. arXiv:2405.11143 \[cs.AI\] [https://arxiv.org/abs/2405.11143](https://arxiv.org/abs/2405.11143)
-   Daytona (2024) Daytona. 2024. Daytona. [https://daytona.io](https://daytona.io/).
-   ZeroBoot (2026) ZeroBoot. 2026. ZeroBoot: Sub-millisecond VM Sandboxes for AI Agents via Copy-on-Write Forking. [https://github.com/zerobootdev/zeroboot](https://github.com/zerobootdev/zeroboot).
-   Yan (2025) Boyang Yan. 2025. Fault-Tolerant Sandboxing for AI Coding Agents: A Transactional Approach to Safe Autonomous Execution. arXiv:2512.12806 \[cs.AI\] [https://arxiv.org/abs/2512.12806](https://arxiv.org/abs/2512.12806)
-   Huang et al. (2026) Jialiang Huang, Teng Ma, Zheng Liu, Sixing Lin, Kang Chen, Jinlei Jiang, Xia Liao, Yingdi Shan, Yongwei Wu, Ning Zhang, Mengting Lu, Tao Ma, Haifeng Gong, and Mingxing Zhang. 2026. TrEnv-X: Transparently Share Serverless Execution Environments Across Different Functions and Nodes. _ACM Transactions on Computer Systems_ (March 2026). [https://doi.org/10.1145/3805475](https://doi.org/10.1145/3805475)
-   Holmes et al. (2025) Ben Holmes, Baltasar Dinis, Lana Honcharuk, Joshua Fried, and Adam Belay. 2025. Taming Serverless Cold Starts Through OS Co-Design. arXiv:2509.14292 \[cs.OS\] [https://arxiv.org/abs/2509.14292](https://arxiv.org/abs/2509.14292)
-   Yang et al. (2024) Yanning Yang, Dong Du, Haitao Song, and Yubin Xia. 2024. On-demand and Parallel Checkpoint/Restore for GPU Applications. In _Proceedings of the 2024 ACM Symposium on Cloud Computing_ (Redmond, WA, USA) _(SoCC ’24)_. Association for Computing Machinery, New York, NY, USA, 415–433. [https://doi.org/10.1145/3698038.3698510](https://doi.org/10.1145/3698038.3698510)
-   Tullmann et al. (1996) P. Tullmann, J. Lepreau, B. Ford, and M. Hibler. 1996. User-level checkpointing through exportable kernel state. In _Proceedings of the Fifth International Workshop on Object-Orientation in Operation Systems_. 85–88. [https://doi.org/10.1109/IWOOOS.1996.557874](https://doi.org/10.1109/IWOOOS.1996.557874)
-   Vogt et al. (2015) Dirk Vogt, Armando Miraglia, Georgios Portokalidis, Herbert Bos, Andy Tanenbaum, and Cristiano Giuffrida. 2015. Speculative Memory Checkpointing. In _Proceedings of the 16th Annual Middleware Conference_ (Vancouver, BC, Canada) _(Middleware ’15)_. Association for Computing Machinery, New York, NY, USA, 197–209. [https://doi.org/10.1145/2814576.2814802](https://doi.org/10.1145/2814576.2814802)
-   Dearle and Hulse (1995) A. Dearle and D. Hulse. 1995. On page-based optimistic process checkpointing. In _Proceedings of International Workshop on Object Orientation in Operating Systems_. 24–32. [https://doi.org/10.1109/IWOOS.1995.470583](https://doi.org/10.1109/IWOOS.1995.470583)
-   Tsalapatis et al. (2021) Emil Tsalapatis, Ryan Hancock, Tavian Barnes, and Ali José Mashtizadeh. 2021. The Aurora Single Level Store Operating System. In _Proceedings of the ACM SIGOPS 28th Symposium on Operating Systems Principles_ (Virtual Event, Germany) _(SOSP ’21)_. Association for Computing Machinery, New York, NY, USA, 788–803. [https://doi.org/10.1145/3477132.3483563](https://doi.org/10.1145/3477132.3483563)
-   Plank et al. (1995) James S. Plank, Micah Beck, Gerry Kingsley, and Kai Li. 1995. Libckpt: transparent checkpointing under Unix. In _Proceedings of the USENIX 1995 Technical Conference Proceedings_ (New Orleans, Louisiana) _(TCON’95)_. USENIX Association, USA, 18.
-   Ansel et al. (2009) Jason Ansel, Kapil Arya, and Gene Cooperman. 2009. DMTCP: Transparent checkpointing for cluster computations and the desktop. In _Proceedings of the 2009 IEEE International Symposium on Parallel and Distributed Processing_ _(IPDPS ’09)_. IEEE Computer Society, USA, 1–12. [https://doi.org/10.1109/IPDPS.2009.5161063](https://doi.org/10.1109/IPDPS.2009.5161063)
-   The Btrfs Project (2009) The Btrfs Project. 2009. Btrfs Documentation. [https://btrfs.readthedocs.io](https://btrfs.readthedocs.io/).
-   OpenZFS (2013) OpenZFS. 2013. OpenZFS Documentation. [https://openzfs.github.io/openzfs-docs/](https://openzfs.github.io/openzfs-docs/).
-   Linux Kernel Project (2018) Linux Kernel Project. 2018. EROFS: Enhanced Read-Only File System. [https://erofs.docs.kernel.org](https://erofs.docs.kernel.org/).
