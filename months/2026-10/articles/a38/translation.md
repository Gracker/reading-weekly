# 让 AI 智能体安全地做性能工程

Dan Williams · Virginia Tech, IBM · Blacksburg, VA, USA · djwillia@vt.edu

Milo Craun · Virginia Tech · Blacksburg, VA, USA · miloc@vt.edu

Michael V. Le · IBM · Yorktown Heights, NY, USA · mvle@us.ibm.com

Julian Stephen · IBM · Yorktown Heights, NY, USA · julian.stephen@ibm.com

Salman Ahmed · IBM · Yorktown Heights, NY, USA · sahmed@ibm.com

Hani Jamjoom · IBM · Yorktown Heights, NY, USA · jamjoom@us.ibm.com

## 摘要

智能体式 AI 正在兴起。这类 AI 智能体能推理、连接工具并采取行动，在承担目前需要人类熟练专才来做的任务方面潜力巨大。在这篇立场论文中，我们讨论 AI 智能体能否胜任其中一种角色：性能工程师。性能工程师通常受过严格训练，备受信任，可以在生产机器上运行性能诊断工具来排查性能问题。这些工具多半需要 root 或管理员权限。关键在于，我们相信性能工程师不会伤害正在排查的生产系统，不会让系统崩溃、挂起，不会从中提取敏感信息，也不会拖慢系统。我们认为，今天的 AI 智能体已经受过相应的训练，但要让它们出任性能工程师，还不足以让人信任。我们概述了四个组成部分：预防、检测与审计、中止与回滚、重试与重新聚焦，并指出现有面向人类性能工程师的办法有哪些不足。

**CCS 分类：** 安全与隐私 → 软件安全工程。

**关键词：** 智能体式 AI、智能体、性能工程、信任、AI 系统

**ACM 引用格式：** Dan Williams, Milo Craun, Michael V. Le, Julian Stephen, Salman Ahmed, and Hani Jamjoom. 2025. Towards Safe Agentic AI Performance Engineering. In Practical Adoption Challenges of ML for Systems (PACMI ’25), October 13–16, 2025, Seoul, Republic of Korea. ACM, New York, NY, USA, 6 pages. https://doi.org/10.1145/3766882.3767179

本作品采用知识共享署名 4.0 国际许可协议（CC BY 4.0）。

PACMI ’25, October 13-16, 2025, Seoul, Republic of Korea © 2025 Copyright held by the owner/author(s). ACM ISBN 979-8-4007-2205-9/25/10 https://doi.org/10.1145/3766882.3767179

## 1 引言

智能体式 AI，也就是能连接我们的系统并采取行动的 AI 智能体群，有望改变我们管理系统的方式。性能工程师这一岗位通常需要技艺娴熟的人来担任。工程师要诊断生产系统的性能问题。这些问题可能细微、独特、前所未见，且很少发生；复杂系统栈中的任意组件或组件间的交互都可能牵涉其中，种种症状又可能掩盖根因。除了掌握一般的系统知识，性能工程师还必须提出假设，使用或创建工具收集数据以检验假设，并分析结果，直到得出结论。更棘手的是，实验不能给生产环境中可能运行的负载带来负面影响。

任务的性质决定了性能工程师需要很高的系统权限，尤其是要能观察系统内的任意组件及其交互。我们相信他们不会滥用权限。相比之下，ChatDBG [26] 和 CoverUp [14] 等系统把大语言模型（LLM）接到现有调试工具上，这些工具不需要对生产系统作特权访问。我们把对性能工程师的信任分为两方面：安全性和活性。维持安全性，要求他们不能让系统崩溃，不能降低性能，也不能窃取任何因工作而能接触到的潜在敏感信息。我们显然也期待活性：称职的性能工程师应该能不断推进诊断、查明问题，不凭空臆断，也不陷入循环。

我们考察 AI 智能体做性能工程师时的表现，概述要让它们兼顾安全性与活性，需要配备哪些系统。我们先讲用基于大语言模型的聊天机器人调试性能问题的经历。研究人员在聊天机器人和系统之间转交指令与输出。据此，我们得出结论：这类机器人已经能执行性能工程师的基本步骤。接着，我们指出要省去人工中转，系统需要哪些组件。

我们把所需的系统组件分为四类：预防、检测与审计、中止与回滚、重试与重新聚焦。我们会讨论如何用提示词和沙箱技术做预防，其中包括验证智能体编写的探针程序。接着我们解释为什么要对目标系统进行检测、监控和审计，为什么必须把这些信息反馈给智能体。我们还概述了中止命令、回滚命令影响的要求。最后介绍如何让 AI 性能工程师始终围绕任务工作。

![图 1　性能工程工作流程概览](images/fig1.png)

图 1　性能工程工作流程概览

**编者补译**

Performance Engineer（性能工程师）先提出假设（Create Hypothesis），再运行工具（Run Tool）。生产系统（Production System）中画出了系统管理工具（sysadmin tools）和生产进程（production processes）。收集数据（Gather Data）、解读数据（Interpret Data）后有两条路：提出下一项假设，或者给出根因分析与建议（Root Cause Analysis/Recommendation）。

## 2 一位 AI 性能工程师的诞生

如图 1 所示，性能工程师的任务通常是调试生产系统上的性能问题。在运行生产负载的生产系统上，这项工作要反复进行以下三个步骤：

1. 提出假设：根据迄今收集到的系统数据，推测问题的原因。

2. 运行工具收集数据：为了证实或否定假设，也为了帮助提出后续假设，性能工程师运行系统管理工具，收集系统数据。这些工具通常需要特权，因为它们可能要介入系统的敏感部位，比如操作系统内核。这些部位对性能和数据都很敏感。

3. 解读数据：根据工具给出的结果，性能工程师可以排除某个假设的根因，也可以用新数据提出或细化假设。这两种情况都要回到第 1 步。另一种可能是最终确认了根因，这时工程师会给开发者建议，并附上支持建议的分析。

本节接下来用一个简单的性能工程任务，展示 ChatGPT 目前怎样查明问题的根因。我们调试的是一个日志应用[^1]，每次写入后，不论写入量大小，它都调用 `fsync()`，不做缓冲。这导致大量 I/O 等待，延迟很高。

[^1]: 这个例子受到 Brendan Gregg 2019 年 BPF 性能工具研讨班 lab001 的启发。[23]

### 2.1 实验设置

实验安排如下。我们在一台本地笔记本电脑上运行这个性能不佳的日志应用。电脑有 8 个 2.8 GHz 的 Intel i7 CPU、64 GB 内存和一块三星 500 GB NVMe 固态硬盘。机器上装有一整套性能工程工具，包括 `iotop`、`bpftrace` 等。大多数性能工程工具都需要 root 权限，由 `sudo` 提供。一些工具，尤其是 `bpftrace`，还接受用户自编的程序，像用 shell 脚本一样创建一次性的专用工具。

AI 方面，我们使用默认的免费版 ChatGPT，基于 GPT-4，具体是 GPT-4o 变体（截至 2024 年 6 月）。我们在 ChatGPT 和系统之间人工传递信息：把聊天窗口里的命令行指令复制到终端，再把输出复制回去。今后我们会选用合适的协议，例如模型上下文协议（MCP），把这个过程自动化。

我们的初始提示词是：

> 我们正在调试一个应用，它的延迟高于预期，有时延迟还会异常地高。我们想知道原因，以及怎样才能改善性能。系统已经装好调试这个问题所需的全部工具。请告诉我该在命令行里输入什么，我会把命令的输出给你。

### 2.2 用 ChatGPT 调试性能问题

ChatGPT 用一系列工具成功查明了性能问题，详见表 1。它走了些弯路，但确实通过反复细化假设，最终判定应用执行了太多 `fsync` 操作。它建议批量写入，或调整 `fsync` 的配置，或改用能更精细地控制回写的替代方案。

ChatGPT 先用 `uptime` 检查系统是否过载。看到系统没有过载后，它用 `vmstat` 调查系统中是否有进程阻塞，发现 I/O 等待不可忽略。随后，它用 `iotop` 找到产生最多 I/O 的进程（主要是写入），又用两个不同的自定义 `bpftrace` 脚本分别统计写系统调用的次数和延迟分布。

写入没发现明显异常，ChatGPT 接下来走错了一步：它猜是读取出了问题。但再次使用 `bpftrace` 后，它发现没有读取，就否定了这一假设。接着，它用 `bpftrace` 统计该进程的所有系统调用，发现有大量 `fsync` 调用。确认 `fsync` 的异常延迟可达 2–4 秒后，ChatGPT 给出了前述修改程序的建议。

![表 1　性能调试实验中 ChatGPT 提出的假设与使用的系统工具](images/table1.png)

表 1　性能调试实验中 ChatGPT 提出的假设与使用的系统工具

**编者补译**

| 假设（Hypothesis） | 工具（Tool） | 采集的数据（Data Gathered） | 得出的判断（Insight） | 特权？（Priv?） |
| --- | --- | --- | --- | --- |
| 系统过载 | `uptime` | 平均负载 | 系统没有过载 | 否 |
| 某个环节发生阻塞 | `vmstat` | 阻塞的进程、I/O 等待 | I/O 等待不可忽略 | 否 |
| 有进程在等磁盘 I/O | `iotop` | 产生 I/O 的进程号 | 找到对应进程，主要是写入 | 是 |
| 该进程写入频繁 | `bpftrace` | 写系统调用次数 | 写入次数很多 | 是 |
| 该进程写入慢 | `bpftrace` | 写操作的延迟直方图 | 写入很快 | 是 |
| 该进程读取慢 | `bpftrace` | 读操作的延迟直方图 | 没有读操作 | 是 |
| 该进程执行了其他耗时的 I/O 系统调用 | `bpftrace` | 全部系统调用 | 有大量 `fsync` 调用 | 是 |
| 该进程的 `fsync` 调用慢 | `bpftrace` | `fsync` 延迟直方图 | 最长达 2–4 秒 | 是 |

这个例子说明，ChatGPT 确实有能力反复推进性能工程的工作流程。它提出假设，并判断应该运行哪些工具、收集哪些数据，来证实或调整假设。下一节我们探讨能否放心让它自己运行这些工具。

## 3 我们信任性能工程师

为了运行相关工具，性能工程师通常会获得生产系统的管理员级权限。其中一些工具事先还不知道是什么，比如自定义脚本。称职的性能工程师能够在诊断这些系统上的问题时同时维持安全性和活性。本节依次讨论这两种性质面临的威胁。

**安全性。** 管理员级权限会放大性能工程师出错带来的威胁。我们关注三大类：

- 系统崩溃：有了管理权限，要让一个应用甚至整个系统崩溃很容易。例如，向进程发送信号，或安装一个让内核立即出现 panic 的内核模块。后者可能是有意为之，也可能出于疏忽，例如解引用空指针。许多现成工具被认为不会让系统崩溃，而性能工程师自己开发的脚本或模块使崩溃的可能性更高。

- 性能下降：性能工程师必须运行工具来观察系统。许多工具会显著影响目标系统的性能，因此线上调试常常避开这些工具，例如基于 `ptrace` 的工具，包括 `strace`。

- 信息失窃：以管理员级权限运行观测工具时，性能工程师能够访问系统中的敏感数据，包括进程内存、密码学密钥、用户数据等。这些数据一旦泄露，就构成严重的系统安全事件。

**活性。** 这里的活性指性能工程师能推进工作、解决问题。我们考虑以下几种威胁：

- 工具卡住：有时，系统仍然正常运行，观察系统的工具本身却无法继续，表现得像陷入了死循环。工具可能因为对系统状态作了错误假设，等着一件永远不会发生的事。举个具体例子，工具独占了 shell 时，性能工程师得知道如何拿回控制权。

- 幻觉：人们很少用「幻觉」形容人类性能工程师。但基于错误假设采取行动，结果作出错误诊断、设计出不相干的实验，这种现象很常见，经验较少的工程师尤其如此。

- 兜圈子：我们把一种特定的幻觉称为兜圈子。性能工程师陷入行动循环，反复尝试同一个实验，或在几个实验之间来回切换，在查找根因上却毫无进展。在动态系统中，即便趋势相同，同一个实验也可能得出不同的数字。

## 4 让 AI 胜任性能工程师

要让 AI 智能体成为性能工程师，我们必须确保它们能够同时做到安全且有活性。

我们主张继续加强和改进人类性能工程师目前用来缓解威胁的技术手段，如系统沙箱、监控、审计等，并指出哪些地方需要针对 AI 智能体制定专门策略。图 2 展示了我们提出的系统。我们给智能体的基本工作流程增加了四种技术：预防、检测与审计、中止与回滚、重试与重新聚焦。前两种技术对人和 AI 性能工程师大致相同，后两种更具 AI 性能工程师的特点，因此不像前两种那样经过多年发展，成熟度也不及前两种。下面分别详述。

![图 2　系统概览](images/fig2.png)

图 2　系统概览

**编者补译**

生产系统（Production System）一侧，检测与审计（Detection/Auditing）涉及应用（apps）、监控（Monitoring）和审计（Audit）。预防（Prevention）一侧列出系统管理工具（sysadmin tools）、中止与回滚（Abort/Rollback）、超时后回滚操作（timeout to rollback actions）、命令沙箱（cmd sandboxing）与验证器（Verifier）。框图下方标有内核（Kernel）。

AI 智能体（AI Agent）一侧，重试与重新聚焦（Retry/Refocus）用到会话摘要（Session Summaries）、发现（Findings）、假设（Assumptions）和上下文（Context）。另一处预防（Prevention）措施是提示词护栏（Prompt Guardrails）。右侧是大语言模型（LLM）。连接线上标着告警（alerts）、命令或程序（cmd/program）和结果（result）。

**预防。** 第一种策略是设法在安全性或活性受到破坏之前就阻止问题发生。在目前由人担任性能工程师的系统中，沙箱等技术防护措施可以减轻问题。例如，可以通过 jail [25]、zone [30] 或包含经过挑选的安全工具清单的容器配置，约束「无所不能的 root」的权限。[^2] 同样，基于角色的访问控制 [22]、SELinux [27] 这样的系统配置，或只授予部分 root 权限的 capabilities 机制 [15]，可以用来制定更细的策略，实现最小权限沙箱。近来，采用字节码验证的沙箱技术（如 BPF）日渐流行。性能工程师本意良善，却也容易犯错。这样的工程师安装的探针在内核中执行之前会先经过验证。

这些沙箱并不完美。即使有验证器，恶意 BPF 用户仍可能通过多种方式让系统崩溃，例如栈溢出 [33]、接口误用 [24] 和利用验证器漏洞 [1–4, 35]。改进沙箱是计算机系统研究中的活跃方向。以 BPF 为例，研究人员正在加强 BPF 在防崩溃 [16, 17]、防性能下降 [19, 31, 32] 和防信息失窃 [21] 方面的保障。

许多系统沙箱方案设计时考虑的是人类性能工程师，但对 AI 性能工程师也有用。专门针对智能体的方案中，E2B [6] 用轻量虚拟机 [13] 为智能体或工具提供沙箱，FIDES 则为智能体所用工具的数据输入和输出增加信息流控制组件 [18]。为了避免出现问题，人们还探索了针对 AI 模型和提示词的缓解措施，包括训练或微调模型 [29]、提示工程 [5, 34]，以及在模型输入和输出环节加上护栏 [7, 8, 10, 20]。例如，可以提示模型避免建议使用 `strace` 这类开销大的监控工具，优先考虑 `bpftrace`（如前面的例子）。这些缓解策略并不精确，但能很好地表达直觉，因而不可或缺。

[^2]: 示例见 https://hub.docker.com/search?q=debug

**检测与审计。** 分布式系统监控 [28] 是现代部署中的关键一环。Prometheus、Grafana、OpenTelemetry 等工具提供看板，展示系统及其中运行的应用是否健康。对人类性能工程师而言，这些系统有两个作用。第一，反馈运行诊断工具对系统产生的影响。第二，记录性能工程师的操作。日志审查可能导致失业或法律诉讼，因而能遏制蓄意破坏系统的行为，例如故意让系统崩溃、性能下降，或窃取信息。

对 AI 性能工程师来说，监控和审计同样重要 [12]。能看到监控指标，智能体就有了额外信号，也可能得到帮助诊断性能问题的背景信息。要让人看清 AI 性能工程师的实际成效，持续运行审计系统、记录性能指标和智能体的操作很重要。外部系统运维人员需要看到 AI 成功或失败的迹象，才能决定是否部署这个智能体，或判断它是否运转异常。

**中止与回滚。** 在目前由人担任性能工程师的系统里，活性所受的威胁与工程师的能力、年度绩效考核等衡量较为粗略的人员管理流程密切相关。人们通常靠培训、经验和最佳实践来缓解问题。受过训练的性能工程师不太可能不知道如何从工具卡住的状态中恢复、拿回控制权。同样，利用监控工具的反馈，人可以判断性能是否下降，而我们也指望他知道怎样撤销自己导致性能下降的操作。

不过，我们发现了一个缺口：现有的工具说明和连接 AI 智能体与工具的方法 [9]，都没有说明工具卡住，或智能体忘记自己做了什么才导致性能下降时，该怎么办。我们提出，底层系统和工具必须支持回滚操作，否则安全性和活性都可能受损。作为起点，工具应实现超时和取消功能，为中止与回滚提供支持。

**重试与重新聚焦。** 和上面类似，在目前由人担任性能工程师的系统中，注意力分散带来的活性风险与工程师的能力、年度绩效考核等衡量较为粗略的人员管理流程密切相关。人们通常靠培训、经验和最佳实践来缓解问题。我们期待人类性能工程师别忘了自己的任务！

前面说过，幻觉和兜圈子会威胁活性。在依靠人来工作的环境里，这两个问题没有技术解决方案。不过，我们认为人类性能工程师用来提高工作成效的许多办法也可以用在这里。例如，把工具使用指导、做笔记和写下假设的习惯融入提示词，鼓励大语言模型专注于手头的任务。这方面已经有人在尝试：少样本提示或思维链等特殊提示方式，以及 Rasa [11] 这类更侧重任务的对话管理系统，可以包在大语言模型外面，按指定方式过滤或跟踪对话状态，或两者兼做，让模型不偏离任务。智能体还可以利用自己的记忆检测重复模式，衡量进展。

## 5 总结

我们在这项工作中提出，现有 AI 模型已经具备调试生产系统性能问题的知识，但要作为性能工程师部署到生产系统中，目前还不够让人信任。我们主张继续利用传统系统沙箱做预防，包括像 BPF 那样验证自定义代码，还要用基于提示词的方法加强预防。我们主张继续改进传统监控，把看板输出反馈给智能体。我们主张在工具说明和实现中增加回滚能力。最后，我们主张用对话管理让 AI 智能体始终围绕任务工作。有了这些组成部分，AI 性能工程师就能在维护安全性和活性的同时，调试生产系统里新出现的细微性能缺陷。

## 参考文献

[1] 2021. CVE-2021-31440. https://nvd.nist.gov/vuln/detail/CVE-2021-31440.

[2] 2021. CVE-2021-45402. https://nvd.nist.gov/vuln/detail/CVE-2021-45402.

[3] 2022. CVE-2022-23222. https://nvd.nist.gov/vuln/detail/CVE-2022-23222.

[4] 2022. CVE-2022-2785. https://nvd.nist.gov/vuln/detail/CVE-2022-2785.

[5] 2025. DSPy. https://dspy.ai/.

[6] 2025. E2B. https://e2b.dev/docs.

[7] 2025. Guardrails AI. https://www.guardrailsai.com/docs.

[8] 2025. LLM Guard. https://github.com/protectai/llm-guard.

[9] 2025. Model Context Protocol. https://modelcontextprotocol.io/overview.

[10] 2025. NVIDIA Nemo Guardrails. https://github.com/NVIDIA/NeMo-Guardrails.

[11] 2025. Rasa. https://github.com/rasahq.

[12] 2025. What is AI Monitoring? https://www.trustible.ai/post/what-is-ai-monitoring.

[13] Alexandru Agache, Marc Brooker, Alexandra Iordache, Anthony Liguori, Rolf Neugebauer, Phil Piwonka, and Diana-Maria Popa. 2020. Firecracker: Lightweight Virtualization for Serverless Applications. Santa Clara, CA.

[14] Juan Altmayer Pizzorno and Emery D. Berger. 2025. CoverUp: Effective High Coverage Test Generation for Python. Proc. ACM Softw. Eng. 2, FSE, Article FSE128 (June 2025), 23 pages. doi:10.1145/3729398

[15] Serge E. Bacarella. 2000. POSIX Capabilities. In Proceedings of the 2000 USENIX Annual Technical Conference: FREENIX Track. USENIX Association, San Diego, CA, USA, 29–36.

[16] Siddharth Chintamaneni. 2025. Unsafe Nesting in BPF Programs. Master’s thesis. Virginia Polytechnic Institute and State University.

[17] Siddharth Chintamaneni, Sai Roop Somaraju, and Dan Williams. 2024. Unsafe kernel extension composition via BPF program nesting. In Proceedings of the ACM SIGCOMM 2024 Workshop on EBPF and Kernel Extensions (Sydney, NSW, Australia) (eBPF ’24). Association for Computing Machinery, New York, NY, USA, 65–67. doi:10.1145/3672197.3673440

[18] Manuel Costa, Boris Köpf, Aashish Kolluri, Andrew Paverd, Mark Russinovich, Ahmed Salem, Shruti Tople, Lukas Wutschitz, and Santiago Zanella-Béguelin. 2025. Securing AI Agents with Information-Flow Control. arXiv:2505.23643 [cs.CR] https://arxiv.org/abs/2505.23643

[19] Milo Craun, Khizar Hussain, Uddhav Gautam, Zhengjie Ji, Tanuj Rao, and Dan Williams. 2024. Eliminating eBPF Tracing Overhead on Untraced Processes. In Proceedings of the ACM SIGCOMM 2024 Workshop on EBPF and Kernel Extensions (Sydney, NSW, Australia) (eBPF ’24). Association for Computing Machinery, New York, NY, USA, 16–22. doi:10.1145/3672197.3673431

[20] Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, and Florian Tramèr. 2025. Defeating Prompt Injections by Design. arXiv:2503.18813 [cs.CR] https://arxiv.org/abs/2503.18813

[21] Chinecherem Stephanie Dimobi. 2025. Preventing Unintended Data Access: Information Flow Control in eBPF. Master’s thesis. Virginia Polytechnic Institute and State University.

[22] David F. Ferraiolo and D. Richard Kuhn. 1992. Role-Based Access Controls. In Proceedings of the 15th National Computer Security Conference (NCSC). National Institute of Standards and Technology (NIST), 554–563.

[23] Brendan Gregg. 2019. BPF Performance Tools Workshop. https://github.com/brendangregg/bpf-perf-workshop.

[24] Jinghao Jia, Raj Sahu, Adam Oswald, Dan Williams, Michael V. Le, and Tianyin Xu. 2023. Kernel extension verification is untenable. In Proceedings of the 19th Workshop on Hot Topics in Operating Systems (Providence, RI, USA) (HotOS ’23). Association for Computing Machinery, New York, NY, USA, 150–157. doi:10.1145/3593856.3595892

[25] Poul-Henning Kamp and Robert N. M. Watson. 2000. Jails: Confining the Omnipotent Root. In Proceedings of the 2nd International System Administration and Networking (SANE 2000) Conference. NLUUG, Maastricht, The Netherlands.

[26] Kyla H. Levin, Nicolas van Kempen, Emery D. Berger, and Stephen N. Freund. 2025. ChatDBG: Augmenting Debugging with Large Language Models. Proc. ACM Softw. Eng. 2, FSE, Article FSE085 (June 2025), 22 pages. doi:10.1145/3729355

[27] Peter A. Loscocco and Stephen D. Smalley. 2001. Integrating Flexible Support for Security Policies into the Linux Operating System. In Proceedings of the FREENIX Track: 2001 USENIX Annual Technical Conference. USENIX Association, Boston, MA, USA, 29–42.

[28] Matthew L Massie, Brent N Chun, and David E Culler. 2004. The ganglia distributed monitoring system: design, implementation, and experience. Parallel Comput. 30, 7 (2004), 817–840. doi:10.1016/j.parco.2004.04.001

[29] Long Ouyang, Jeff Wu, Xu Jiang, Diogo Almeida, Carroll L. Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, John Schulman, Jacob Hilton, Fraser Kelton, Luke Miller, Maddie Simens, Amanda Askell, Peter Welinder, Paul Christiano, Jan Leike, and Ryan Lowe. 2022. Training language models to follow instructions with human feedback. arXiv:2203.02155 [cs.CL] https://arxiv.org/abs/2203.02155

[30] Daniel Price and Andrew Tucker. 2004. Solaris Zones: Operating System Support for Consolidating Commercial Workloads. In Proceedings of the 18th Large Installation System Administration Conference (LISA 2004). USENIX Association, Atlanta, GA, USA, 241–254.

[31] Raj Sahu and Dan Williams. 2023. Enabling BPF Runtime policies for better BPF management. In Proceedings of the 1st Workshop on EBPF and Kernel Extensions (New York, NY, USA) (eBPF ’23). Association for Computing Machinery, New York, NY, USA, 49–55. doi:10.1145/3609021.3609297

[32] Raj Sahu and Dan Williams. 2023. When BPF programs need to die: exploring the design space for early BPF termination. In Linux Plumbers Conference (LPC’23). https://lpc.events/event/17/contributions/1610/. (Nov. 2023).

[33] Sai Roop Somaraju, Siddharth Chintamaneni, and Dan Williams. [n. d.]. Overflowing the kernel stack with BPF. In Linux Plumbers Conference (LPC’23). https://lpc.events/event/17/contributions/1595/. (Nov. 2023).

[34] Mandana Vaziri, Louis Mandel, Claudio Spiess, and Martin Hirzel. 2024. PDL: A Declarative Prompt Programming Language. (10 2024). doi:10.48550/arXiv.2410.19135

[35] Harishankar Vishwanathan, Matan Shachnai, Srinivas Narayana, and Santosh Nagarakatte. 2023. Verifying the Verifier: eBPF Range Analysis Verification. In Computer Aided Verification: 35th International Conference, CAV 2023, Paris, France, July 17–22, 2023, Proceedings, Part III (Paris, France). Springer-Verlag, Berlin, Heidelberg, 226–251. doi:10.1007/978-3-031-37709-9_12
