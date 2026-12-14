# Paper摘要：基于强化学习的AI Agent调整内核configuration选项

本文对如下Paper进行简单摘要:

https://arxiv.org/pdf/2508.12551

![Image](images/01.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

OS-R1: Agentic Operating System Kernel Tuning with Reinforcement Learning

Hongyu Lin（1,2*）, Yuchen Li（1,2*）, Haoran Luo（3†）, Kaichun Yao（2）, Libo Zhang（2）, Mingjie Xing（2†）, Yanjun Wu（1,2）

1 University of Chinese Academy of Sciences, China
2 Institute of Software, Chinese Academy of Sciences, China
3 Nanyang Technological University, Singapore

{hongyu2021, liyuchen2021, mingjie}@iscas.ac.cn, haoran.luo@ieee.org

编者阅读注（AI 辅助）：题名意为「OS-R1：使用强化学习的智能体式操作系统内核调优」。星号与匕首符号的脚注未在截图内显示，不能自行补成共同一作或通讯作者。本文作者是独树居士，以上名单属于被介绍的论文。

</details>

论文 **《OS-R1: Agentic Operating System Kernel Tuning with Reinforcement Learning》**提出了：用 AI agent 自动完成 Linux 内核的超过18000个configurations选项的合理配置。

### 为什么要用 AI 调内核的configurations？

Linux 内核参数多达18000个，且不同工作负载对configurations需求可能有差异。

## OS-R1 的核心：是一个 Agent

![Image](images/02.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

Tuning Target: Improve the system Memory throughput
Think: How does CONFIG_A affect target?
Knowledge: CONFIG_A affects target by changing the cache size to optimize memory...

节点：Agent；Tool；Kernel Space；Tuned Config；Performance。图内性能差符号：Δp。

箭头：目标框 —Input→ Agent；Kernel Space —Input→ Agent；Agent —Tool→ Tool；Tool —Response→ Agent；Agent —Answer→ Tuned Config；Tuned Config —Test→ Performance；Performance —Reward→ Agent。

阅读译注：目标是提高系统内存吞吐量；智能体询问 CONFIG_A 怎样影响目标，知识框示例提到改变缓存大小。输入、工具调用、响应、答案、测试和奖励构成闭环。图中省略号本来就存在，未提供具体配置值、测量值或奖励公式。

</details>


> **观察系统 → 推理该改什么 → 生成合法配置 → 应用 → 跑 workload → 评估 → 学习**

### OS-R1 最重要的设计：Rule-Guided Agent

Agent 的决策受到三类规则强约束：

| 规则类型 | 作用 |
| --- | --- |
| 合法性规则 | 参数存在、可写、值合法 |
| 结构规则 | 输出格式正确、不冲突 |
| 启发式规则 | 避免明显无意义的探索 |

两阶段训练：

![Image](images/03.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写（图 4；占位符与省略号按图保留）：

Ground Truth；Dataset；CFG；Configuration Groups。

Warm-up Phase／Reasoning：

```text
<think>: First, let's analyze the given configuration ...
<tool>: How do [CFG-A, CFG-B] affect TARGET?
<think>: The knowledge given by knowledge tool shows ...
<answer>: CFG-A = "Yes"; CFG-B = "No"
```

Knowledge Tool：Input；Candidate Configurations；Query KB；Output；Configuration knowledge:；CFG-A has positive effect [原图接省略点，点数不作确定转写]；CFG-B isn't recommended。

R1 Response：CFG-A=Yes（绿）、CFG-B=No（粉）；Reward；Score；GRPO；Agent。Ground Truth 与 R1 Response 均指向 Reward，Score 经 GRPO 回到 Agent。

Exploration Phase：Agent → Reasoning → R1 Response。Reasoning 与 Tool 双向连接。R1 Response 内为 CFG-C=Yes、CFG-D=No、CFG-E=No、CFG-F=Yes，后有省略点。LLM As A Judge 区的两个示例框：

```text
If I set the value of
the CFG-C to ..., how
much impact will ...

It may increase
performance
by reducing ...
```

其后为 Reward → Score → GRPO → Agent 的回路。

Config Generation：Kernel Space —Iterate top level configs→ CFG-A、CFG-B、…、CFG-N；Assignment → Agent；结果是 CFG-A=yes、CFG-B=no、…、CFG-N=yes。启用的 A、N 分别连向 CFG-A-A、CFG-A-B、CFG-N-A、CFG-N-B，中间标 Iterate next level configs；再经 Agent 与省略部分生成 Config File。图中没有画出 CFG-B=no 到子项的连线。

Figure 4: Overview of the OS-R1 framework: Warm-up Phase focuses on improving the agent’s reasoning standardization and answer accuracy, while Exploration Phase focuses on enhancing the agent’s system performance awareness. The trained agent can then generate a complete config file to finish kernel tuning.

图注中译：OS-R1 框架概览：预热阶段着重提高智能体推理的规范性和答案准确性；探索阶段着重增强智能体对系统性能的感知。训练后的智能体随后可生成完整配置文件，完成内核调优。

阅读译注：图中的推理、工具、奖励、评分和配置层级是框架示意。may 保留「可能」；图内没有给出奖励函数、GRPO 更新公式或实测收益，不把流程图当作这些结果的证据。

</details>

- **Warm-up 阶段**：学规则、学格式、学内核基本语义

- **Exploration 阶段**：在安全边界内探索最优配置

数据集建设：
OS-R1先打造了一个高质量训练数据集，先让AI学会“什么是合理调参”，再去探索性能极限。

调优目标集中在核心内核模块（CPU调度、内存管理、文件系统等），这些模块不同工作负载需求差异大，AI必须懂得针对具体任务关注哪些参数，怎么调整才有效。

![Refer to caption](images/04.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

Workflow：Target Sets；Target 1: Reduce CPU scheduling latency ...；Target 2: Reduce the memory latency ...；Target N: ...；+ Kernel Space。

Raw Data Collection：ubuntu；Official Kernel Config；History Tuning Data；Expert Knowledge；Workloads Benchmark。资料汇总后 → Human Verification → Config File Sets（Config File 1、Config File 2、…、Config File N）。图中从 Config File 1 扇出到 Configuration Groups：Bool Type Groups、Menu Type Groups、Choice Type Groups、Value Type Groups；组集合向下指 Dataset。

Examples：

```text
Group 1: SMP, NUMACHIP, ...
type: Bool
question: I want to reduce the memory latency
candidates: [SMP, NUMACHIP]
answer: {SMP="yes", NUMACHIP="no"}
Group 2 ...

Group 1: NUMA, SME, ...
type: Menu
question: I want to reduce the memory latency
candidates: [NUMA, SME, MTRR]
answer: [NUMA, MTRR]
Group 2 ...

Group 1: MPSC, MK8, ...
type: Choice
question: I want to reduce the memory latency
candidates: [MPSC, MK8, MCORE]
answer: {MPSC}
Group 2 ...
```

各 Group 2 中的小参数框仅有省略点，Value 示例也未展开。

阅读译注：目标示例分别是降低 CPU 调度延迟和内存延迟。四类资料来自官方内核配置、历史调优、专家知识与工作负载基准；先人工核验，再形成配置文件集合、类型组和数据集。右侧三条问题相同，都是希望降低内存延迟。图中答案的花括号、方括号写法不同，不将其改成统一 JSON，也不据这些示例断言通用的参数调优结论。

</details>

OS-R1 的数据集构建流程是：
1️⃣ 先确定要优化的目标（比如 CPU、内存、I/O 等）；
2️⃣ 收集来自官方配置、历史数据、专家经验和实际测试的内核配置文件；
3️⃣ 经过专家验证后，把文件里的参数按依赖关系和功能关联拆分、统一格式化，形成多个小“配置组”；
4️⃣ 这些配置组就组成了训练数据集，供强化学习模型学习如何自动调优内核。

OS-R1采用了**“分层且基于参数间依赖关系的分组策略”**，也就是：

- 先找出参数间的功能和依赖关联，比如某些参数必须同时配置，或者某些配置有父子关系；

- 把这些相关参数聚合成一个“配置组”（configuration group），形成小而结构清晰的训练单元。

配置组结构简单明了,每组包含几个参数，参数类型可能是：

- “开/关”（布尔值）

- 选一个选项

- 填写具体数值

![Image](images/05.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

Example of a Configuration Group

```text
"type": Bool | Choice | Menu | Value
"candidate": CFG | [CFG-A, CFG-B, ...]
  "question": "Tuning Target"
  "answer": schema depends on <type>
```

阅读译注：这是配置组结构示例，包含类型、候选项、调优目标与答案；答案格式依类型而定。图中没有外层花括号、行末逗号或具体配置数值，不能擅自补成可执行的配置文件。

</details>

AI要回答的是：

> 在当前任务目标下（如提升内存性能），这组参数哪些要开，哪些要关，值选多少合适？

形成“问题 + 备选答案 + 正确答案”的训练样本结构，方便学习。

## 最终，OS-R1团队造出了一个包含**3000多个配置样本**的数据集，覆盖了多种调优目标。每条配置都保证了：

- **能编译通过**

- **能正常启动系统**

这保证了训练时AI不会学到“垃圾配置”，也减少了训练中的崩溃风险。

调优结果：

对典型的Nginx, PostgreSQL、Redis提高性能：

![Image](images/06.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写（分组柱状图，非原始测量表）：

横轴 Application：Nginx、PostgreSQL、Redis。纵轴 Performance Improvement (%)，刻度 0、10、20、30、40、50、60。

| 应用 | 图例原文 | 性能提升（图中标值） |
| --- | --- | --- |
| Nginx | Nginx - Time/Req | 34.1% |
| Nginx | Nginx - Transfer | 51.8% |
| Nginx | Nginx - Conn | 33.0% |
| PostgreSQL | PostgreSQL - Latency | 8.6% |
| PostgreSQL | PostgreSQL - TPS | 9.4% |
| PostgreSQL | PostgreSQL - Trans | 9.4% |
| Redis | Redis - PING | 3.8% |
| Redis | Redis - LPUSH | 2.5% |
| Redis | Redis - GET | 1.5% |

阅读注：九根柱均有百分比标签，无误差线、样本量、对照配置或统计显著性标记。图中未展开 Transfer、Conn、Trans 的口径；百分比不是毫秒或绝对吞吐量。仅记录中文作者所附图，不宣称已与论文全部实验结果核准。

</details>

### OS-R1：亮点与现实局限


OS-R1 的亮点很明显——它用强化学习 agent 模拟内核调优工程师的工作流程，把复杂的 Kconfig 配置关系抽象成可训练的数据集，让 AI 学会“合法调参 + 避免盲目探索 + 分阶段训练”。

从技术角度看，这确实很酷：模型能理解参数依赖、自动生成可编译内核配置，甚至在多种工作负载上学习到优化策略。但现实情况就稍微尴尬了：

- **Kconfig 配置通常只在编译内核时设定**，实际生产环境很少为了调优去重新编译整个内核；

- 云厂商和企业更多依赖 **sysctl、cgroups、模块化调优** 来实时优化性能；

- 也就是说，OS-R1 训练出来的 agent，更像是在一个“可控实验环境”里学会了调内核的规则，而不是真正可以随时在生产环境直接操作的工具。

总结来说，OS-R1 的意义在于**展示了 AI 在超大参数空间中学习内核依赖关系的能力,但是严重脱离了工程实际**。如果想落地到实际系统，需要把思路迁移到 **运行时可调参数** 上。
