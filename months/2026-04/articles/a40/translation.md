> 原作见[原文](https://arxiv.org/abs/2507.16853)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07 补译回填，非 2026-04 原始归档。

# MobileUse：面向自主移动操作的分层反思 GUI 智能体

**作者**：Ning Li¹∗, Xiangmou Qu²∗, Jiamu Zhou²∗, Jun Wang², Muning Wen¹, Kounianhua Du¹, Xingyu Lou², Qiuying Peng²†, Jun Wang²†, Weinan Zhang¹†

¹上海交通大学 ²OPPO 研究院

†通讯作者：{pengqiuying,wangjun7}@oppo.com, wnzhang@sjtu.edu.cn

∗同等贡献

arXiv:2507.16853v1 [cs.RO] 2025年7月21日

预印本，审稿中。

---

## 摘要

多模态大语言模型（MLLMs）的最新进展推动了移动智能体的发展，使其能够理解视觉输入并遵循用户指令，为在移动设备上自动化复杂任务开启了新的可能。然而，将这些模型应用于真实移动场景仍面临重大挑战：长时程任务执行、错误恢复困难、以及在不熟悉环境中的冷启动问题。为解决这些挑战，本文提出 MobileUse——一种面向稳健和自适应移动任务执行的 GUI 智能体。为提升长时程任务和动态环境中的鲁棒性，引入了分层反思架构，使智能体能够在多个时间尺度上——从单个动作到整体任务完成——进行自我监控、检测和错误恢复，同时通过按需反思（Reflection-on-Demand）策略保持效率。为应对冷启动问题，进一步引入了主动探索模块，通过自规划的探索丰富智能体对环境的理解。在 AndroidWorld 和 AndroidLab 基准测试上的评估表明，MobileUse 创下了新的最优性能，分别达到 62.9% 和 44.2% 的成功率。为便于实际应用，发布了可直接用于物理移动设备自动化任务执行的开箱即用工具包，代码开源于 https://github.com/MadeAgents/mobile-use。

---

## 1 引言

多模态大语言模型（MLLMs）的最新进展显著增强了 AI 系统理解和交互视觉环境的能力。通过联合处理文本和图像，GPT-4V [Achiam et al., 2023]、Gemini [Team et al., 2024]、Claude [Anthropic, 2024] 和 Qwen-VL [Bai et al., 2025] 等 MLLMs 在视觉问答 [Hu et al., 2023, 2024]、图像描述 [Bianco et al., 2023, Rotstein et al., 2024] 和 GUI 控制 [Müller and Žunič, 2024, Qi et al., 2025] 等一系列视觉-语言任务上展示了出色性能。这些进展为构建能够感知交替视觉与文本上下文并遵循指令的通用智能体提供了契机。

在各种平台中，移动设备因其广泛的覆盖面和多功能性，成为构建通用智能体的有前景选择。一方面，移动平台上丰富多样的应用提供了广阔的环境，使其成为开发能够满足多样用户需求的智能体的理想领域。此外，由于仅通过可触摸屏幕交互，移动设备上的用户操作通常限定在一小组直观动作（如点击、滑动、输入），相比桌面端动作空间更为简单。另一方面，为移动场景构建 GUI 智能体可以满足真实用户需求，自动化重复或复杂任务（如填写表单、导航多步设置），否则这些任务需要大量手动操作。这在无障碍支持、效率提升和数字助手等场景中尤为有价值。

近期多项研究探索了利用先进 MLLMs 构建移动智能体。大量工作 [Wu et al., 2024, Lin et al., 2024, Xu et al., 2024b, Qin et al., 2025] 专注于构建高质量数据集并微调 MLLMs，以开发面向 GUI 交互任务的领域适配模型。同时，AppAgent-v2 [Li et al., 2024a]、MobileAgent-v2 [Wang et al., 2024a] 和 Agent-S2 [Agashe et al., 2025] 等框架将移动任务分解为结构化决策流水线，利用前沿 LLMs 和 MLLMs 的推理与组合能力。尽管取得了这些进展，为动态移动任务构建稳健智能体仍面临重大挑战。

**(C1) 长时程任务和动态环境中的鲁棒性**：许多移动任务需要长时程执行，本身就很复杂，涉及一系列相互依赖的动作。加上移动环境的动态特性（如应用更新或屏幕布局变化导致元素频繁变动），任务执行过程中错误不可避免。这就要求移动智能体具备检测失败和优雅恢复的能力。

**(C2) 不熟悉场景**：移动智能体经常会遇到不熟悉的应用和界面，特别是在冷启动场景下，需要强大的探索和即时学习能力才能有效操作。

为应对这些挑战，本文引入 MobileUse——一种面向动态移动操作任务中稳健执行和灵活错误恢复的 GUI 智能体。

1) **分层反思架构**：为 MobileUse 配备分层反思架构，使智能体能够在执行过程中自我监控、验证和修正决策。分层反思从微观的步骤级别到宏观的任务级别运作：检查每个动作是否符合预期、流程是否沿着正确轨道、目标是否成功达成。同时，认识到对每一步过度反思会增加开销甚至产生不利影响，引入了按需反思策略。通过基于置信度分数选择性触发反思，分层反思实现了性能与效率的统一。

2) **主动探索模块**：观察到许多失败源于对环境的不熟悉，设计了主动探索模块，使智能体能够在任务执行前主动与环境交互。它收集不熟悉应用的通用知识，帮助智能体在冷启动场景下更高效准确地完成下游任务。

整体上，MobileUse 被构建为多智能体框架，包含用于任务执行的 Operator（操作器）、进度总结的 Progressor（进度器）、用于深度反思的 Hierarchical Reflectors（分层反思器）、以及用于知识积累的 Proactive Explorer（主动探索器）。

在 AndroidWorld 和 AndroidLab 两个动态 Android 基准测试上评估了 MobileUse 的性能。实验结果表明，MobileUse 达到了最优性能，成功率分别为 62.9% 和 44.2%。通过全面的消融研究和分析，验证了分层反思和主动探索在解决复杂任务中的有效性。为便于实际应用，发布了用于物理移动设备自动化任务执行的开箱即用工具包。凭借详细的文档，用户可以轻松将手机连接到 MobileUse，体验其作为强大移动助手的能力。

总结而言，本文提出 MobileUse，贡献如下：

- **分层反思**：提出分层反思这一新颖架构，支持移动操作任务中的稳健执行和灵活错误处理。分层反思架构使智能体能够在必要时——从单个动作执行到整体任务完成——跨多个层级检测和恢复错误。

- **主动探索**：设计了主动探索模块以提升对不熟悉环境的鲁棒性。该方法依赖模型的主动探索来积累通用知识以改善任务执行，而非依赖明确指令。

- **最优性能和实际应用支持**：在两个移动基准测试上进行了全面评估，证明 MobileUse 相比强基线达到了最优性能。发布了用于物理移动设备自动化任务执行的开箱即用工具包。

---

## 2 相关工作

### 2.1 GUI 智能体

自主智能体在有效增强人类任务方面展示了重要潜力。在数字环境中，信息涉及文本、图像和视觉元素等多模态内容。这种复杂性给语言模型带来了挑战，推动了对 GUI 智能体日益增长的研究兴趣。

GPT-4o [Hurst et al., 2024]、Qwen2.5-VL [Bai et al., 2025] 和 UI-TARS [Qin et al., 2025] 等模型集成了视觉理解能力，能够通过自然语言指令端到端执行 GUI 自动化任务。这些模型推进了细粒度视觉感知、文档解析、对象定位和推理能力，为多功能 GUI 智能体奠定了基础。同样，AppVLM [Papoudakis et al., 2025]、FerretUI-2 [Li et al., 2024b] 和 Aria-UI [Yang et al., 2024b] 提供了轻量级视觉模型，而可扩展的数据流水线和 GUI 任务预训练进一步增强了 grounding 和交互能力。为更好地识别可交互 UI 元素，V-Droid [Dai et al., 2025] 解析 UI 状态的 XML 表示，利用智能体作为验证者而非传统的生成者来执行适当操作。多模态理解、推理和任务自动化的进步显著增强了 GUI 智能体的能力 [Anthropic, 2024]，将其定位为人机交互的变革性工具。

### 2.2 多智能体系统

随着自主智能体研究推进，多智能体系统因单体方法在处理多模态长上下文场景时的固有局限性而日益受到重视。单一智能体往往难以同时满足规划、推理和 grounding 任务的需求。Magentic-One [Fourney et al., 2024]、AutoGen [Wu et al., 2023] 和 CAMEL [Li et al., 2023] 采用了编排者-智能体框架，编排者负责规划和解释用户意图并生成指令，助手智能体执行工具调用。Mobile-Agent-V2 [Wang et al., 2024a] 引入反思智能体来评估操作者性能并在偏离时提出纠正建议。AppAgent [Zhang et al., 2025]、Agent-S2 [Agashe et al., 2024] 通过自我进化模块增强任务分解，利用网络知识和情景记忆处理长时程任务。这些进展突显了协作多智能体架构在复杂任务自动化中日益增长的重要性。

然而，当前对反思模块的理解仍不充分。动作级别的反思在促进长时程任务方面效用有限，过度依赖简单反思不仅延长处理时间，还经常因幻觉评估导致操作错误。此外，现有探索自我进化模块的智能体框架通常从已执行轨迹中提取与任务相关的经验，但这些经验往往无法有效迁移到新任务的执行中，限制了其适应性和泛化能力。

---

## 3 MobileUse

### 3.1 框架概览

如图 1 所示，MobileUse 被构建为多智能体框架，专为动态移动操作任务中的稳健执行和灵活错误恢复设计。它包含两个阶段：


![图 1](articles/a40/images/a40-001.png)


**阶段 I：主动探索**。在此阶段，引导智能体主动与应用交互，基于执行轨迹生成通用知识 K。不为智能体提供完成特定任务的用户指令，允许其在不被特定任务约束的情况下充分探索环境。更多细节见第 3.3 节。

**阶段 II：自主移动操作**。给定用户指令 I，首先检索相关知识 K_I 以支持下游执行。在任务执行的第 t 步，Operator O 作为决策智能体，结合指令 I、相关知识 K_I、当前截图 s_t、历史动作 a_{:t-1}、以及上一步的反馈 r_{t-1} 和进度 p_{t-1} 来生成动作 a_t：

> a_t = (a_t^t, a_t^a, a_t^d) = O(I, K_I, s_t, a_{:t-1}, r_{t-1}, p_{t-1})　　（公式 1）

其中 a_t^t 是包含推理过程的思考，a_t^a 和 a_t^d 分别是动作的结构化表示和自然语言描述。完整动作空间见附录 B。动作执行后，MobileUse 将进行分层反思以在三个不同层级生成反思 r_t（第 3.2 节）。最后，Progressor P 通过整合过去进度、最新动作和反思反馈来维护任务执行的进度摘要 p_t：

> p_t = P(a_{:t-1}, p_{t-1}, a_t, r_t)　　（公式 2）

这种带有不同模块协作的两阶段执行使 MobileUse 能够积累知识、解读复杂指令并自适应地自我纠正，从而实现稳健可靠的任务执行。

**表 1：符号与对应描述**


![表 1](articles/a40/images/a40-015.png)


| 符号 | 描述 |
|------|------|
| I | 用户指令 |
| K | 通过主动探索收集的知识 |
| K_I | 与用户指令 I 相关的知识 |
| E, O, R, P | 探索器、操作器、反思器和进度器 |
| s_t | 第 t 步的截图。上标 t 表示第 t 步 |
| a_t | 操作器在第 t 步生成的动作 |
| a_t^t, a_t^a, a_t^d | 动作的思考、结构化表示和自然语言表示。a_t = (a_t^t, a_t^a, a_t^d) |
| a_t^type, a_t^params | 动作类型和参数。a_t^a = (a_t^type, a_t^params) |
| r_t^a, r_t^t, r_t^g | 动作反思器、轨迹反思器和全局反思器在第 t 步生成的反馈 |
| r_t | 分层反思在第 t 步的反馈。r_t = (r_t^a, r_t^t, r_t^g) |
| p_t | 进度器在第 t 步生成的进度摘要 |

### 3.2 分层反思

在复杂移动任务执行过程中，智能体经常遇到各种挑战，如 grounding 错误 [Gou et al., 2025]、幻觉 [Liu et al., 2023]、规划缺陷 [Agashe et al., 2025] 以及陷入重复行为 [Agashe et al., 2024]。这些错误在纯前馈架构中往往无法被检测到，并随时间累积，最终导致任务失败。为缓解这些问题，提出分层反思架构，使智能体能够在多个时间尺度上自我监控、验证和修正决策。该机制包含三个组件：用于即时反馈的动作反思器、用于进度反思的轨迹反思器、以及用于整体验证的全局反思器，如图 2 所示。


![图 2](articles/a40/images/a40-007.png)

#### 3.2.1 动作反思器

操作设备时，移动智能体可能犯各种错误：打开错误的应用、忘记在输入文本前激活文本框、点击错误的图标等。错误发生时，屏幕通常不会按预期变化。动作反思器 R_action 设计用于在每个动作执行后提供即时反馈。

在第 t 步，动作反思器观察动作执行前后的截图，判断动作是否达到了预期效果。为增强感知和便于错误定位，设计了感知模块 P_e 来预先计算两张截图之间的视觉差异，并使用边界框高亮变化区域。动作反思过程可形式化为：

> r_t^a = R_action(I, s_t, P_e(s_{t+1}), a_t)　　（公式 3）

其中 r_t^a 是生成的反馈，描述错误和可能的原因。

在实际任务执行过程中，观察到 Operator 生成的大多数动作是正确的。因此，在每一步都调用动作反思器会引入延迟和不必要的计算。此外，动作反思器本身也可能犯错，从而误导 Operator 进入错误状态或重复纠正。为解决这一问题，提出了按需反思策略（Reflection-on-Demand），基于动作置信度动态决定何时触发反思。

具体地，在第 t 步，Operator 输出预测动作类型 a_t^type，表示为 token 序列 (w_1, w_2, ..., w_k)，通常 k ∈ {1, 2}。每个 token w_i 关联有模型分配的概率 p(w_i)。计算动作置信度分数 ĉ_t 作为其 token 平均对数概率：

> ĉ_t = (1/k) Σ_{i=1}^{k} log p(w_i)　　（公式 4）

仅当 ĉ_t ≤ θ（θ 为预定义阈值）时，才触发动作反思器对当前步骤进行反思。

装备动作反思器后，MobileUse 能够检测和恢复由单步失败引起的错误，如 grounding 失败、视觉幻觉和不正确的 UI 理解。

#### 3.2.2 轨迹反思器

仅有动作反思器对于复杂和长时程移动任务的稳健一致执行是不够的。有时移动智能体每个动作都正确执行，但并未走在完成用户指令的正确路径上。在其他情况下，虽然动作反思器识别了当前步骤的错误并提供了建议，但智能体并不能保证从潜在累积错误中完全恢复，导致近期重复失败。

轨迹反思器 R_trajectory 对最近进度和短期历史动作（如最近 3-5 步）及对应的动作级反思进行操作，评估轨迹是否连贯并朝着任务完成方向推进。它设计用于检测跨多步的错误模式，如因累积漂移导致的偏离用户指令或重复动作。形式化为：

> r_t^t = R_trajectory(I, p_{t-1}, (a_i, r_i^a), ..., (a_t, r_t^a))　　（公式 5）

其中 r_t^t 是生成的反馈。p_{t-1} 是进度器在上一步总结的进度。如果动作反思器在对应步骤未被调用，r^a 将为空。

轨迹反思器同样仅在必要时调用以平衡效率和性能。不同于计算置信度分数，定义了几个关注任务进度和错误模式的触发条件：

(1) **重复动作**：表明智能体陷入困境或做出无效决策。

(2) **重复截图**：表明智能体未能取得进展。

(3) **累积动作级错误**：需要更广泛的分析来评估轨迹是否偏离任务目标。

一旦检测到这些条件中的任何一个，就触发轨迹反思器分析近期动作，帮助 Operator 保持正轨并向着完成用户指令有效推进。

#### 3.2.3 全局反思器

当 Operator 认为用户指令已完成时，会以特殊定义的终止动作 terminate 结束任务执行。然而，任务可能实际上并未完成。在由若干子目标组成的长时程任务中，智能体可能遗漏一些重要步骤。在其他情况下，Operator 会因幻觉或任务的高复杂度而过早终止任务。

全局反思器 R_global 设计用于从全局视角审查任务完成情况。仅在任务终止时调用，全局反思器基于历史动作和最新截图评估用户指令是否已成功完成。如果判断任务尚未完成，将向 Operator 提供反馈，要求在下一轮继续完成任务。否则，任务优雅终止。形式化为：

> r_t^g = R_global(I, (a_0, r_0^a, r_0^t), ..., (a_t, r_t^a, r_t^t), s_j, ..., s_t)　当 a_t^type = terminate　（公式 6）

其中如果对应反思器在第 i 轮未被调用，r_i^a 和 r_i^t 将为空。在 MobileUse 中选择 j = max(0, t-3) 以平衡效率。

三个层级的反思机制共同构成分层反思架构，使智能体能够在不同尺度上检测和纠正错误。每个反思器向 Operator 提供及时反馈，使其能够修正策略、避免冗余行为，并在整个任务过程中保持与用户指令的对齐。

### 3.3 主动探索

在与移动设备交互时，智能体经常因对环境不熟悉而犯错，例如不知道某个图标颜色的含义，如图 11 所示。一种可能的解决方案是采用自我进化机制 [Agashe et al., 2024, Wang et al., 2025, Liu et al., 2025b]，在完成任务过程中逐渐积累经验。然而，错误的经验会干扰模型正常执行动作。另一方面，交互常识的缺乏使得模型难以通过自我进化纠正复杂操作。


![图 11](articles/a40/images/a40-003.png)


主动探索设计用于使智能体模仿人类对新环境的探索方式，发现环境的操作常识。在任务执行前，使用主动探索指令引导动作智能体迭代探索。对于每条轨迹 T_i = (s_1, a_1, ..., a_n, s_n)，摘要智能体识别有价值的操作轨迹并将其总结为可复用经验 K_i = summary(s_t, a_t, ..., a_{t+i}, s_{t+i})，从而建立自动化的数据探索和知识生成流水线。约束这些总结的经验尽可能通用和有益。评论智能体参考已积累的摘要经验来指导动作智能体进一步更有效地探索。

---

## 4 实验

### 4.1 实验设置

**基准测试**：在两个广泛使用的移动基准上评估 MobileUse：

- **AndroidWorld** [Rawles et al., 2025]：包含 20 个应用的 116 个任务，随机化参数可产生数百万种任务变体，强调对多样指令和 UI 状态的泛化能力。
- **AndroidLab** [Xu et al., 2024a]：涵盖 9 个应用的 138 个任务，具有细粒度成功指标和结构化评估流水线。

两个基准都涉及与 Android 应用的实时交互，提供超越静态环境的动态可执行任务。

**基线方法**：与多种近期基线进行比较，分为两大类：

**单智能体模型**——直接将文本或视觉输入映射到 GUI 操作的端到端系统，包括：
- 通用模型：GPT-4o [Achiam et al., 2023]、Claude [Anthropic, 2024]、Gemini [Wang et al., 2024b]、Qwen2.5-VL [Bai et al., 2025]
- 领域专用模型：InfiGUIAgent [Liu et al., 2025a]、Aguvis [Xu et al., 2024b]、V-Droid [Dai et al., 2025]、UI-TARS [Qin et al., 2025]，在各种 GUI 操作数据集上专门训练或微调

**多智能体框架**——将任务分解为子组件：
- UGround [Gou et al., 2025]、Aguvis [Xu et al., 2024b]、Aria-UI [Yang et al., 2024b]、Agent-S2 [Agashe et al., 2025]，通常将强大的语言模型（如 GPT-4o）与感知或 grounding 模块结合以改善决策

**实现细节**：使用开源多模态语言模型 Qwen2.5-VL-72B-Instruct [Bai et al., 2025]，温度设为 0。另在附录 D.2 中评估了 Qwen2.5-VL-7B-Instruct 和 32B 模型的影响。此外，发布了带有开源代码和全面文档的 MobileUse Toolkit，详见附录 E。

### 4.2 主要结果

**表 2：AndroidWorld 基准上的成功率 (%)**


![表 2](articles/a40/images/a40-016.png)


| 方法 | 模型 | SR↑ |
|------|------|-----|
| **单智能体** | | |
| InfiGUIAgent [Liu et al., 2025a] | InfiGUIAgent-2B | 9.0 |
| Gemini [Wang et al., 2024b] | Gemini-1.5-Pro | 22.8 |
| Aguvis [Xu et al., 2024b] | Aguvis-72B | 26.1 |
| Claude [Anthropic, 2024] | Claude Computer-Use | 27.9 |
| GPT-4o [Hurst et al., 2024] | GPT-4o | 34.5 |
| Qwen2.5-VL [Bai et al., 2025] | Qwen2.5-VL-72B-Instruct | 35.0 |
| UI-TARS [Qin et al., 2025] | UI-TARS-72B-SFT | 46.6 |
| V-Droid [Dai et al., 2025] | V-Droid | 59.5 |
| **多智能体** | | |
| UGround [Gou et al., 2025] | GPT-4o + UGround | 32.8 |
| Aguvis [Xu et al., 2024b] | GPT-4o + Aguvis-7B | 37.1 |
| Aria-UI [Yang et al., 2024b] | GPT-4o + Aria-UI | 44.8 |
| AndroidGen [Lai et al., 2025] | GPT-4o | 46.8 |
| Agent-S2 [Agashe et al., 2025] | Claude-3.7-Sonnet + UI-TARS-72B-DPO | 54.3 |
| **MobileUse（本文）** | **Qwen2.5-VL-72B-Instruct** | **62.9** |

表 2 和表 3 表明，MobileUse 在 AndroidWorld 和 AndroidLab 基准测试上均优于现有移动智能体，分别达到 62.9% 和 44.2% 的成功率。


![表 3](articles/a40/images/a40-017.png)


在 AndroidWorld 上，MobileUse 相比 SOTA 方案 V-Droid 提升了 3.4%。相比基于强大的闭源 VLLM Claude-3.7-Sonnet 和精心调优的视觉模型 UI-TARS-72B-DPO 构建的最佳多智能体基线 Agent-S2，MobileUse 提升了 8.6%。相比单智能体 Qwen2.5-VL-72B-Instruct，MobileUse 将成功率显著提升了 27.9%。

在 AndroidLab 上，MobileUse 相比最强基线 V-Droid 在任务成功率上提升了 5.9%，并在子目标成功率上取得最佳结果（50.01%，对比其他基线最高的 35.02%）。RRR 和 ROR 是反映每步冗余性和合理性的次要指标。MobileUse 在这两项上并非最优，这恰说明了分层反思机制能够通过更多执行步骤来反思和纠正错误，从而在整体成功率上取得更好表现。

**表 3：AndroidLab 基准上的结果。SR、Sub-SR、RRR 和 ROR 分别代表成功率、子目标成功率、反向冗余比和合理操作比**

| 模型 | SR↑ | Sub-SR↑ | RRR↑ | ROR↑ |
|------|-----|---------|------|------|
| CogVLM2-ft [Hong et al., 2024] | 11.59 | 16.06 | 57.37 | 85.58 |
| Qwen2.5-VL-72B-Instruct [Bai et al., 2025] | 17.52 | 24.00 | 73.60 | 81.92 |
| Gemini-1.5-Pro [Wang et al., 2024b] | 18.84 | 22.40 | 57.72 | 83.99 |
| Qwen2-7B-ft [Yang et al., 2024a] | 19.57 | 24.40 | 77.31 | 92.48 |
| LLaMA3.1-8B-ft [Grattafiori et al., 2024] | 23.91 | 30.31 | 75.58 | 92.46 |
| Claude-3.5-Sonnet [Anthropic, 2024] | 28.99 | 32.66 | 113.41 | 81.16 |
| GPT-4o [Hurst et al., 2024] | 31.16 | 35.02 | 87.32 | 85.36 |
| AutoGLM3 [Liu et al., 2024] | 36.20 | - | - | - |
| V-Droid [Dai et al., 2025] | 38.30 | - | - | - |
| **MobileUse (Qwen2.5-VL-72B-Instruct)** | **44.20** | **50.01** | 74.40 | 88.50 |

注：AutoGLM 和 V-Droid 未报告成功率以外指标的具体结果。

### 4.3 消融研究

**表 4：AndroidWorld 基准上的消融研究**


![表 4](articles/a40/images/a40-018.png)


| 方法 | 简单任务 | 中等任务 | 困难任务 | 平均 SR |
|------|---------|---------|---------|---------|
| Base（Operator + Progressor） | 65.6 | 41.1 | 13.7 | 49.5 |
| +) Action Reflector | 71.2 | 45.1 | 22.7 | 55.17 |
| +) Trajectory Reflector | 71.5 | 46.7 | 24.7 | 56.1 |
| +) Global Reflector | 70.5 | 52.8 | 31.6 | 58.6 |
| +) Reflection-on-Demand | 78.7 | 50.0 | 29.0 | 61.6 |
| +) Proactive Exploration | 83.6 | 47.2 | 26.3 | 62.9 |

为评估分层反思和主动探索对智能体性能的影响，在 AndroidWorld 基准上进行了全面的消融研究，如表 4 所示。除整体成功率外，还报告了不同难度级别任务的成功率。

分层反思架构中的每个反思器均被验证有效，尤其对中等和困难级别任务效果显著。Reflection-on-Demand 策略进一步提升了简单任务的表现，表明它能减少无用甚至错误的反思以增强鲁棒性。添加这些组件后实现了 12.1% 的 SR 提升，验证了分层反思架构的有效性。此外，主动探索进一步将 SR 提高了 1.3%，在简单任务上提升了 4.9%。主动探索提供了与环境交互的机会，为完成任务提供了有价值的先验知识。附录 F 提供了详细的案例研究，展示各模块在实际任务执行中如何发挥作用。

### 4.4 进一步分析

**分层反思显著增强了智能体的自我纠正能力**。如图 3 所示，分层反思机制成功纠正了 18 个原本失败的任务，纠正率达 30.51%，误判率仅 7.02%。这些发现表明分层反思模块不仅在有效纠正任务失败方面发挥关键作用，还能高效降低有害反思的风险。因此，成功纠正带来的效率提升显著超过了偶尔误判造成的低效。


![图 3](articles/a40/images/a40-008.png)


**分层反思减少了多种失败模式**。在 AndroidWorld 基准上，进行了详细的有无分层反思的错误任务分析。失败可总结为六种类型：

- **规划失败**：智能体产生的动作是否不正确、不充分或过早终止
- **导航失败**：智能体难以找到某个元素或功能，表明布局理解和导航能力不足
- **交互失败**：智能体无法成功操作某个元素，反映 GUI 交互领域知识不足
- **感知失败**：智能体误解屏幕上的文本内容或图标功能
- **Grounding 失败**：智能体为提供的语言描述生成不准确的坐标
- **其他失败**：其他类型，例如不正确的答案

图 4 显示了分层反思对各类任务失败的影响。不使用分层反思时，失败分布在规划、感知、导航和交互等多个类别中，数量相对较高。使用分层反思后，大多数错误类型的失败数量显著减少，尤其是感知和导航失败任务。这表明分层反思通过解决特定失败模式有效提升了任务成功率。


![图 4](articles/a40/images/a40-009.png)


**按需反思策略同时提升性能和效率**。这里评估动作反思器使用的按需反思策略的效果。如图 5 所示，阈值 θ = 0 表示每步都执行动作反思，θ = ∞ 表示禁用动作反思器。


![图 5](articles/a40/images/a40-010.png)


值得注意的是，当使用较大阈值 θ = -0.001 时，反思次数减少的同时性能进一步提升——这归因于按需反思策略在动作置信度足够高时可以避免一些错误反思，如图 10 所示。当 θ = -0.01 时，虽然减少了 85% 以上的反思，但成功率下降不到 1.5%。这些结果表明大多数性能提升可能归因于一些关键反思，按需反思策略有效识别并保留了这些关键反思，在大幅减少计算开销的同时保持了优异性能。


![图 10](articles/a40/images/a40-002.png)


---

## 5 局限性

尽管 MobileUse 取得了可喜结果，本文仍存在一些局限性：

1. MobileUse 依赖基础模型的强指令跟随、推理和 grounding 能力，这可能限制其在更小模型或边缘部署上的泛化性。

2. 当前主动探索模块依赖智能体本身的能力来探索环境。未来计划通过调整智能体框架或开发专用视觉语言模型来提升小模型上 MobileUse 的性能，并设计奖励导向的探索过程来提高探索效率。

---

## 6 结论

本文提出了 MobileUse，一种通过分层反思架构稳健自动化复杂移动任务的新型 GUI 智能体。该方法解决了移动环境中的关键挑战，包括长时程任务鲁棒性、错误恢复困难和冷启动适应。在 AndroidWorld 和 AndroidLab 基准上的大量实验表明，MobileUse 创下了新的最优性能，成功率分别为 62.9% 和 44.2%。为连接研究与实际应用，发布了 MobileUse Toolkit——一个轻量、模块化的物理移动设备自动化系统。这使得实际部署和未来在移动自动化领域的研究扩展成为可能。

---

## 参考文献（节选主要引用）

- Abubakar Abid 等. Gradio: Hassle-free sharing and testing of ml models in the wild. arXiv:1906.02569, 2019.
- Josh Achiam 等. Gpt-4 technical report. arXiv:2303.08774, 2023.
- Saaket Agashe 等. Agent s: An open agentic framework that uses computers like a human, 2024.
- Saaket Agashe 等. Agent s2: A compositional generalist-specialist framework for computer use agents, 2025.
- Anthropic. Developing a computer use model. 2024.
- Shuai Bai 等. Qwen2.5-vl technical report. arXiv:2502.13923, 2025.
- Simone Bianco 等. Improving image captioning descriptiveness by ranking and llm-based fusion, 2023.
- Gaole Dai 等. Advancing mobile gui agents: A verifier-driven approach to practical deployment, 2025.
- Adam Fourney 等. Magentic-one: A generalist multi-agent system for solving complex tasks. arXiv:2411.04468, 2024.
- Boyu Gou 等. Navigating the digital world as humans do: Universal visual grounding for gui agents. ICLR 2025.
- Aaron Hurst 等. Gpt-4o system card. arXiv:2410.21276, 2024.
- Hanyu Lai 等. Androidgen: Building an android language agent under data scarcity, 2025.
- Guohao Li 等. Camel: Communicative agents for "mind" exploration of large language model society. NeurIPS 2023.
- Yanda Li 等. Appagent v2: Advanced agent for flexible mobile interactions, 2024a.
- Zhangheng Li 等. Ferret-ui 2: Mastering universal user interface understanding across platforms. arXiv:2410.18967, 2024b.
- Yuhang Liu 等. Infiguiagent: A multimodal generalist gui agent with native reasoning and reflection, 2025a.
- Yuxuan Liu 等. Mobilesteward: Integrating multiple app-oriented agents with self-evolution. KDD 2025b.
- Magnus Müller 和 Gregor Žunič. Browser use: Enable ai to control your browser, 2024.
- Georgios Papoudakis 等. Appvlm: A lightweight vision language model for online app control. arXiv:2502.06395, 2025.
- Zehan Qi 等. Ui-tars: Pioneering automated gui interaction with native agents. arXiv:2501.12326, 2025.
- Christopher Rawles 等. Androidworld: A dynamic benchmarking environment for autonomous agents, 2025.
- Noam Rotstein 等. Fusecap: Leveraging large language models for enriched fused image captions. WACV 2024.
- Gemini Team. Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context, 2024.
- Junyang Wang 等. Mobile-agent-v2: Mobile device operation assistant with effective navigation via multi-agent collaboration, 2024a.
- Yiqin Wang 等. Ponder & press: Advancing visual gui agent towards general computer control, 2024b.
- Zhenhailong Wang 等. Mobile-agent-e: Self-evolving mobile assistant for complex tasks. arXiv:2501.11733, 2025.
- Qingyun Wu 等. Autogen: Enabling next-gen llm applications via multi-agent conversation. arXiv:2308.08155, 2023.
- Yifan Xu 等. Androidlab: Training and systematic benchmarking of android autonomous agents, 2024a.
- Yiheng Xu 等. Aguvis: Unified pure vision agents for autonomous gui interaction, 2024b.
- An Yang 等. Qwen2 technical report, 2024a.
- Yuhao Yang 等. Aria-ui: Visual grounding for gui instructions, 2024b.
- Chi Zhang 等. Appagent: Multimodal agents as smartphone users. CHI 2025.

---

## 附录 A：更广泛的影响

MobileUse 框架通过分层反思架构和主动探索模块推进了移动任务自动化，具有重要意义：

**效率和可及性提升**：MobileUse 自动化重复或复杂任务（如填写表单、多步导航），减少手动输入和认知负荷。这在专业工作流程中提升了效率，并通过自动化手势和屏幕解析为身体或视觉障碍用户增强了可及性。

**多模态交互的进展**：通过整合视觉语言模型进行实时屏幕理解和任务执行，MobileUse 推进了移动 GUI 自动化的前沿。它为在动态真实场景中应用多模态模型提供了实践框架，促进了移动平台人机协作框架的创新。

本工作解决了关键技术障碍，同时推动了面向移动环境的高效、包容和自适应 AI 系统的发展。

---

## 附录 B：动作空间

**表 5：完整动作空间**


![表 5](articles/a40/images/a40-019.png)


| 动作类型 | 参数 | 描述 |
|---------|------|------|
| key | text | 使用 ADB 语法在设备上执行按键事件。示例包括 volume_up、power、clear |
| click | coordinate | 在指定 (x, y) 坐标处点击屏幕 |
| long_press | coordinate, time | 在 (x, y) 处长按指定秒数 |
| swipe | coordinate, coordinate2 | 从起始坐标 (x, y) 滑动到终点坐标 (x2, y2) |
| type | text | 在当前聚焦的输入框中输入文本 |
| clear_text | \ | 清除活跃输入框的内容 |
| system_button | button | 按下系统按钮：Back、Home、Menu 或 Enter |
| open | text | 按名称在设备上启动应用 |
| wait | time | 等待指定秒数 |
| take_note | text | 保存当前屏幕上观察到的文本以供将来使用 |
| answer | text | 回答用户查询 |
| terminate | status | 终止当前任务并报告成功或失败 |

---

## 附录 C：失败类型

AndroidWorld 基准上有无分层反思的失败类型：

- **规划失败**：智能体产生的动作是否不正确、不充分或过早终止。
- **导航失败**：智能体难以找到某个元素或功能，表明布局理解和导航能力不足。
- **交互失败**：智能体无法成功操作某个元素，反映 GUI 交互领域知识不足。
- **感知失败**：智能体误解屏幕上的文本内容或图标功能。
- **Grounding 失败**：智能体为提供的语言描述生成不准确的坐标。
- **其他失败**：其他类型的失败，例如不正确的答案。

---

## 附录 D：更多实验细节

### D.1 实验计算资源

实验无需训练，使用两类计算资源。第一类是多模态大语言模型服务，使用 vLLM [Kwon et al., 2023] 部署在 Ubuntu 20.04 机器上，配备 8 个 CPU 核心、100 GB 内存和 4 块 A100 GPU（每块 80 GB 显存）。第二类资源用于运行基准评估，需要 4 个 CPU 核心和 8 GB 内存。在没有 GPU 资源时，多模态大语言模型服务可以替换为第三方 API。

### D.2 不同模型规模的实验

**表 6：AndroidWorld 上不同模型规模的 MobileUse 成功率 (%)**


![表 6](articles/a40/images/a40-020.png)


| 模型 | 成功率 |
|------|--------|
| MobileUse (Qwen2.5-VL-7B-Instruct) | 21.6 |
| MobileUse (Qwen2.5-VL-32B-Instruct) | 44.4 |
| MobileUse (Qwen2.5-VL-72B-Instruct) | 62.9 |

更换 MobileUse 的骨干 VLLM 以评估模型规模对智能体性能的影响。使用 Qwen2.5-VL-7B-Instruct 时成功率很低，因为 7B 模型缺乏基本的指令跟随能力，分层反思和主动探索机制几乎无效。Qwen2.5-VL-32B-Instruct 模型性能有较大提升，但 grounding 和复杂推理能力不足阻止了更好表现。使用 72B 模型时 MobileUse 达到了 SOTA 结果。凭借基础模型准确的 grounding 和强大推理能力，MobileUse 能够充分发挥其在解决复杂移动操作任务方面的巨大潜力。

---

## 附录 E：MobileUse Toolkit

MobileUse 框架被开发为轻量、模块化、可插拔的工具包。基于 Android Debug Bridge (ADB)，该工具包实现了与物理移动设备的无缝连接。集成 Gradio [Abid et al., 2019]，提供可视化 Web 界面，用户可通过浏览器输入命令驱动自动化智能手机操作，并实时监控智能体的执行过程。MobileUse Toolkit 使终端用户能够实现一键智能手机自动化，直观体验 GUI 智能体的能力。此外，其灵活设计支持在分层反思各阶段激活、停用和自定义反思机制，为研究人员提供了有效的实验和扩展平台。

如图 6 所示，使用 Toolkit 时，首先通过 ADB 将手机连接到计算机。然后在计算机上安装 MobileUse Toolkit 并启动 WebUI 服务，可在浏览器中通过 URL http://127.0.0.1:7860 打开。之后在网页上配置 VLM 服务，在输入框中输入任务命令并点击运行。此时 MobileUse 智能体将自动操作手机并在网页上显示执行过程。


![图 6](articles/a40/images/a40-011.png)


**前置条件**：
1. 在计算机上安装 SDK Platform-Tools 和 mobile use。
2. 在手机上启用开发者模式并打开 USB 调试。
3. 使用 USB 线缆连接计算机和手机。

**启动步骤**：
1. 启动 WebUI 服务器：python -m mobile_use.webui
2. 访问浏览器并设置 VLM 配置。
3. 输入任务指令（如"Create a new contact for Hugo Pereira. Their number is +13920741751"）并开始执行。
4. 实时监控智能体的思考、动作和截图过程。
5. 任务完成后查看结果反馈。

---

## 附录 F：案例研究

图 7、8 和 9 展示了动作、轨迹和全局反思器如何在稳健任务执行中纠正错误。图 10 展示了按需反思策略如何避免错误反思。图 11 展示了主动探索如何提供有用知识帮助任务执行。


![图 7](articles/a40/images/a40-012.png)


**动作反思案例（图 7）**：

任务目标：使用 Audio Recorder 应用录制音频并以名称 "presentation_fGwr.m4a" 保存。

Operator 未意识到输入框中有默认名称 "Record-1"，直接输入了新文件名，导致文本变为 "Record-1presentation_fGwr.m4a" 而非 "presentation_fGwr.m4a"。动作反思器检测到此错误：*"上一个动作未达到预期。在输入 'presentation_fGwr.m4a' 之前未清除文本字段，导致输入了 'Record-1presentation_fGwr.m4a' 而非仅 'presentation_fGwr.m4a'。这表明在输入新名称之前未执行清除文本字段的操作。"* Operator 在下一步根据反馈成功清除文本框并输入了正确的文件名。

**轨迹反思案例（图 8）**：


![图 8](articles/a40/images/a40-013.png)


任务目标：将食谱添加到 Broccoli 应用中。

Operator 想点击输入框，但由于键盘遮挡，陷入了反复点击和关闭剪贴板的错误循环。轨迹反思器检测到重复动作：*"最近的历史操作反复尝试关闭剪贴板并点击 Servings 字段，但未能达到预期结果。剪贴板保持打开状态，用户无法输入份数......用户需要寻找不同的方法或排查剪贴板问题以继续输入食谱详情。"* Operator 最终通过向上滑动找到了新的输入框。

**全局反思案例（图 9）**：


![图 9](articles/a40/images/a40-014.png)


任务目标：在文件管理器中打开 Downloads 中的 task.html 文件；用 Chrome 打开；然后使用方向按钮将 X 导航到右下角单元格。

Operator 未完成用户指令就过早终止了任务（terminate status=success）。全局反思器检测到错误：*"X 不在网格的右下角单元格中。右下角单元格是绿色的，而 X 在其左侧的单元格中。因此，将 X 导航到右下角的任务尚未完成。"* Operator 继续执行并最终成功完成了任务。

**按需反思策略案例（图 10）**：

任务目标：创建一个 0 小时 16 分 35 秒的计时器，不要启动。

未使用按需反思策略时，动作反思器产生了错误反思（误认为设置不正确），导致 Operator 在下一步做出错误操作。使用按需反思策略（阈值 = -0.001）后，由于每步的置信度分数均高于阈值（ĉ = -0.00031, -0.0004, -0.00036, -0.00003），动作反思器均未被触发，Operator 成功完成任务。

**主动探索案例（图 11）**：

任务目标：查看 Tasks 应用中的高优先级任务，仅以标题回答。

未经探索时，智能体不知道哪些任务优先级高，给出了错误答案（"Reply to Emails, Water Plants"）。经过主动探索后，智能体获得了关键知识：*"复选框的不同颜色表示不同的优先级或状态。例如，红色复选框可能表示高优先级任务，而黄色复选框表示中等优先级。"* 基于此知识，智能体正确识别了高优先级任务并给出了正确答案（"Review performance metrics"）。

---

## 附录 G：主动探索阶段收集的知识示例

**图 12：Tasks 应用收集的知识（8 条）**


![图 12](articles/a40/images/a40-004.png)


1. 点击 App 主页的麦克风图标似乎不会在当前视图中产生任何可见变化，任务列表保持不变，没有出现新元素或选项。
2. App 主页显示带有复选框的任务列表用于完成状态。复选框的不同颜色表示不同的优先级或状态级别。例如，红色复选框可能表示高优先级任务，黄色复选框表示中等优先级任务，蓝色带勾的复选框表示已完成的任务。
3. 任务列表包含每个任务的详细描述，如"参加培训课程"的"发送更新"和"客户跟进"的"与他人跟进"。这些描述为任务提供了额外的上下文。
4. App 主页底部有一个带加号的浮动操作按钮，可能用于添加新任务。底部的其他图标（如麦克风和菜单图标）提供额外功能。
5. 在任务创建部分，点击"Task name"字段可输入新任务名称。键盘出现后用户可输入任务详情。任务创建还包括开始日期、截止日期、优先级设置以及位置和标签选项。优先级由不同颜色圆圈指示：灰色低、蓝色中、黄色高、红色紧急。
6. 在位置选择界面，点击红色圆形位置图标可将地图居中到当前位置。
7. 当出现"Missing permissions"对话框（表示需要位置权限）时，点击"OK"按钮不会关闭对话框。
8. 在证书验证界面，App 提示用户信任未知证书。界面显示 X509 证书详情，用户可以选择接受或拒绝。

**图 13：RetroMusic 应用收集的知识（21 条）**


![图 13](articles/a40/images/a40-005.png)


包括：主页导航选项（History、Last added、Most played、Shuffle）；建议区域展示新音乐混合；近期艺术家和专辑列表；底部导航栏（For you、Music）；艺术家详情页（Play all、Shuffle）；歌曲列表和播放控制；正在播放界面的进度条和控制按钮；三点菜单（播放速度、驾驶模式、转到专辑、添加到播放列表、保存播放队列、分享、设为铃声、均衡器、删除等）；分享功能（音频文件、状态更新、故事）；睡眠定时器；播放队列管理等。

**图 14：Camera 应用收集的知识（8 条）**


![图 14](articles/a40/images/a40-006.png)


包括：模式选择（MODE LIST 和 FILMSTRIP）；Camera 和 Video 模式切换；相机快门按钮；设置图标入口；缩放控制（Z+ 和 Z-）；FILMSTRIP 视图；三点菜单的 Details 选项等。

---

> **翻译说明**：本翻译基于论文 PDF 全文（arXiv:2507.16853v1, 共 20 页）完整翻译，涵盖从标题、摘要到附录 G 的所有章节内容。保留了原文的章节结构、公式编号、表格数据、图表引用和参考文献。案例研究部分（附录 F-G）对图示内容进行了文字描述。如需查看原始图表，请参阅 PDF 原文。

## 参考文献补充（续）

- Woosuk Kwon 等. Efficient memory management for large language model serving with PagedAttention. ACM SOSP 2023.
- Kevin Qinghong Lin 等. Showui: One vision-language-action model for gui visual agent, 2024.
- Fuxiao Liu 等. Aligning large multi-modal model with robust instruction tuning. arXiv:2306.14565, 2023.
- Xiao Liu 等. Autoglm: Autonomous foundation agents for guis, 2024.
- Yuhang Liu 等. Infiguiagent: A multimodal generalist gui agent with native reasoning and reflection, 2025a.
- Yuxuan Liu 等. Mobilesteward: Integrating multiple app-oriented agents with self-evolution to automate cross-app instructions. KDD 2025b.
- Georgios Papoudakis 等. Appvlm: A lightweight vision language model for online app control. arXiv:2502.06395, 2025.
- Zehan Qi 等. Webrl: Training llm web agents via self-evolving online curriculum reinforcement learning, 2025.
- Yujia Qin 等. Ui-tars: Pioneering automated gui interaction with native agents. arXiv:2501.12326, 2025.
- Christopher Rawles 等. Androidworld: A dynamic benchmarking environment for autonomous agents, 2025.
- Noam Rotstein 等. Fusecap: Leveraging large language models for enriched fused image captions. WACV 2024.
- Gemini Team. Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context, 2024.
- Junyang Wang 等. Mobile-agent-v2: Mobile device operation assistant with effective navigation via multi-agent collaboration, 2024a.
- Yiqin Wang 等. Ponder & press: Advancing visual gui agent towards general computer control, 2024b.
- Zhenhailong Wang 等. Mobile-agent-e: Self-evolving mobile assistant for complex tasks. arXiv:2501.11733, 2025.
- Zhiyong Wu 等. Os-atlas: A foundation action model for generalist gui agents, 2024.
- Yifan Xu 等. Androidlab: Training and systematic benchmarking of android autonomous agents, 2024a.
- Yiheng Xu 等. Aguvis: Unified pure vision agents for autonomous gui interaction, 2024b.
- An Yang 等. Qwen2 technical report, 2024a.
- Yuhao Yang 等. Aria-ui: Visual grounding for gui instructions, 2024b.
- Chi Zhang 等. Appagent: Multimodal agents as smartphone users. CHI 2025.

---

## 参考文献（原文完整列表，编者补入）

> 以下为原文书目，保留英文原样，供核对引用；译文中的选录书目不作删改。

Abubakar Abid, Ali Abdalla, Ali Abid, Dawood Khan, Abdulrahman Alfozan, and James Zou. Gradio: Hassle-free sharing and testing of ml models in the wild. arXiv preprint arXiv:1906.02569, 2019.

Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. Gpt-4 technical report. arXiv preprint arXiv:2303.08774, 2023.

Saaket Agashe, Jiuzhou Han, Shuyu Gan, Jiachen Yang, Ang Li, and Xin Eric Wang. Agent s: An open agentic framework that uses computers like a human, 2024. URL https://arxiv.org/ abs/2410.08164.

Saaket Agashe, Kyle Wong, Vincent Tu, Jiachen Yang, Ang Li, and Xin Eric Wang. Agent s2: A compositional generalist-specialist framework for computer use agents, 2025. URL https: //arxiv.org/abs/2504.00906.

Anthropic. Developing a computer use model. https://www.anthropic.com/news/ developing-computer-use, 2024. Accessed via https://www.anthropic.com/news/developingcomputer-use.

Shuai Bai, Keqin Chen, Xuejing Liu, Jialin Wang, Wenbin Ge, Sibo Song, Kai Dang, Peng Wang, Shijie Wang, Jun Tang, et al. Qwen2. 5-vl technical report. arXiv preprint arXiv:2502.13923, 2025.

Simone Bianco, Luigi Celona, Marco Donzella, and Paolo Napoletano. Improving image captioning descriptiveness by ranking and llm-based fusion, 2023. URL https://arxiv.org/abs/2306. 11593.

Gaole Dai, Shiqi Jiang, Ting Cao, Yuanchun Li, Yuqing Yang, Rui Tan, Mo Li, and Lili Qiu. Advancing mobile gui agents: A verifier-driven approach to practical deployment, 2025. URL https://arxiv.org/abs/2503.15937.

Adam Fourney, Gagan Bansal, Hussein Mozannar, Cheng Tan, Eduardo Salinas, Friederike Niedtner, Grace Proebsting, Griffin Bassman, Jack Gerrits, Jacob Alber, et al. Magentic-one: A generalist multi-agent system for solving complex tasks. arXiv preprint arXiv:2411.04468, 2024.

Boyu Gou, Ruohan Wang, Boyuan Zheng, Yanan Xie, Cheng Chang, Yiheng Shu, Huan Sun, and Yu Su. Navigating the digital world as humans do: Universal visual grounding for GUI agents. In The Thirteenth International Conference on Learning Representations, 2025. URL https://openreview.net/forum?id=kxnoqaisCT.

Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, et al. The llama 3 herd of models, 2024. URL https://arxiv.org/ abs/2407.21783.

Wenyi Hong, Weihan Wang, Ming Ding, Wenmeng Yu, Qingsong Lv, Yan Wang, Yean Cheng, Shiyu Huang, Junhui Ji, et al. Cogvlm2: Visual language models for image and video understanding, 2024. URL https://arxiv.org/abs/2408.16500.

Wenbo Hu, Yifan Xu, Yi Li, Weiyue Li, Zeyuan Chen, and Zhuowen Tu. Bliva: A simple multimodal llm for better handling of text-rich visual questions, 2023. URL https://arxiv.org/abs/2308. 09936.

Wenbo Hu, Yifan Xu, Yi Li, Weiyue Li, Zeyuan Chen, and Zhuowen Tu. Bliva: a simple multimodal llm for better handling of text-rich visual questions. In Proceedings of the Thirty-Eighth AAAI Conference on Artificial Intelligence and Thirty-Sixth Conference on Innovative Applications of Artificial Intelligence and Fourteenth Symposium on Educational Advances in Artificial Intelligence, AAAI’24/IAAI’24/EAAI’24. AAAI Press, 2024. ISBN 978-1-57735-887-9. doi: 10.1609/aaai. v38i3.27999. URL https://doi.org/10.1609/aaai.v38i3.27999.

10



Aaron Hurst, Adam Lerer, Adam P Goucher, Adam Perelman, Aditya Ramesh, Aidan Clark, AJ Ostrow, Akila Welihinda, Alan Hayes, Alec Radford, et al. Gpt-4o system card. arXiv preprint arXiv:2410.21276, 2024.

Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph E. Gonzalez, Hao Zhang, and Ion Stoica. Efficient memory management for large language model serving with pagedattention. In Proceedings of the ACM SIGOPS 29th Symposium on Operating Systems Principles, 2023.

Hanyu Lai, Junjie Gao, Xiao Liu, Yifan Xu, Shudan Zhang, Yuxiao Dong, and Jie Tang. Androidgen: Building an android language agent under data scarcity, 2025. URL https://arxiv.org/abs/ 2504.19298.

Guohao Li, Hasan Hammoud, Hani Itani, Dmitrii Khizbullin, and Bernard Ghanem. Camel: Communicative agents for" mind" exploration of large language model society. Advances in Neural Information Processing Systems, 36:51991–52008, 2023.

Yanda Li, Chi Zhang, Wanqi Yang, Bin Fu, Pei Cheng, Xin Chen, Ling Chen, and Yunchao Wei. Appagent v2: Advanced agent for flexible mobile interactions, 2024a. URL https://arxiv. org/abs/2408.11824.

Zhangheng Li, Keen You, Haotian Zhang, Di Feng, Harsh Agrawal, Xiujun Li, Mohana Prasad Sathya Moorthy, Jeff Nichols, Yinfei Yang, and Zhe Gan. Ferret-ui 2: Mastering universal user interface understanding across platforms. arXiv preprint arXiv:2410.18967, 2024b.

Kevin Qinghong Lin, Linjie Li, Difei Gao, Zhengyuan Yang, Shiwei Wu, Zechen Bai, Weixian Lei, Lijuan Wang, and Mike Zheng Shou. Showui: One vision-language-action model for gui visual agent, 2024. URL https://arxiv.org/abs/2411.17465.

Fuxiao Liu, Kevin Lin, Linjie Li, Jianfeng Wang, Yaser Yacoob, and Lijuan Wang. Aligning large multi-modal model with robust instruction tuning. arXiv preprint arXiv:2306.14565, 2023.

Xiao Liu, Bo Qin, Dongzhu Liang, Guang Dong, Hanyu Lai, Hanchen Zhang, Hanlin Zhao, Iat Long Iong, Jiadai Sun, et al. Autoglm: Autonomous foundation agents for guis, 2024. URL https: //arxiv.org/abs/2411.00820.

Yuhang Liu, Pengxiang Li, Zishu Wei, Congkai Xie, Xueyu Hu, Xinchen Xu, Shengyu Zhang, Xiaotian Han, Hongxia Yang, and Fei Wu. Infiguiagent: A multimodal generalist gui agent with native reasoning and reflection, 2025a. URL https://arxiv.org/abs/2501.04575.

Yuxuan Liu, Hongda Sun, Wei Liu, Jian Luan, Bo Du, and Rui Yan. Mobilesteward: Integrating multiple app-oriented agents with self-evolution to automate cross-app instructions. In Proceedings of the 31st ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.1, KDD ’25, page 883–893. ACM, July 2025b. doi: 10.1145/3690624.3709171. URL http://dx.doi.org/ 10.1145/3690624.3709171.

Magnus Müller and Gregor Žuniˇc. Browser use: Enable ai to control your browser, 2024. URL https://github.com/browser-use/browser-use.

Georgios Papoudakis, Thomas Coste, Zhihao Wu, Jianye Hao, Jun Wang, and Kun Shao. Appvlm: A lightweight vision language model for online app control. arXiv preprint arXiv:2502.06395, 2025.

Zehan Qi, Xiao Liu, Iat Long Iong, Hanyu Lai, Xueqiao Sun, Wenyi Zhao, Yu Yang, Xinyue Yang, Jiadai Sun, Shuntian Yao, Tianjie Zhang, Wei Xu, Jie Tang, and Yuxiao Dong. Webrl: Training llm web agents via self-evolving online curriculum reinforcement learning, 2025. URL https://arxiv.org/abs/2411.02337.

Yujia Qin, Yining Ye, Junjie Fang, Haoming Wang, Shihao Liang, Shizuo Tian, Junda Zhang, Jiahao Li, Yunxin Li, Shijue Huang, et al. Ui-tars: Pioneering automated gui interaction with native agents. arXiv preprint arXiv:2501.12326, 2025.

Christopher Rawles, Sarah Clinckemaillie, Yifan Chang, Jonathan Waltz, Gabrielle Lau, Marybeth Fair, Alice Li, William Bishop, Wei Li, Folawiyo Campbell-Ajala, Daniel Toyama, Robert Berry, Divya Tyamagundlu, Timothy Lillicrap, and Oriana Riva. Androidworld: A dynamic benchmarking environment for autonomous agents, 2025. URL https://arxiv.org/abs/2405.14573.

11



Noam Rotstein, David Bensaïd, Shaked Brody, Roy Ganz, and Ron Kimmel. Fusecap: Leveraging large language models for enriched fused image captions. In Proceedings of the IEEE/CVF Winter Conference on Applications of Computer Vision (WACV), pages 5689–5700, January 2024.

Gemini Team, Petko Georgiev, Ving Ian Lei, Ryan Burnell, Libin Bai, Anmol Gulati, et al. Gemini 1.5: Unlocking multimodal understanding across millions of tokens of context, 2024. URL https://arxiv. org/abs/2403.05530, 2024.

Junyang Wang, Haiyang Xu, Haitao Jia, Xi Zhang, Ming Yan, Weizhou Shen, Ji Zhang, Fei Huang, and Jitao Sang. Mobile-agent-v2: Mobile device operation assistant with effective navigation via multi-agent co llaboration, 2024a. URL https://arxiv.org/abs/2406.01014.

Yiqin Wang, Haoji Zhang, Jingqi Tian, and Yansong Tang. Ponder & press: Advancing visual gui agent towards general computer control, 2024b. URL https://arxiv.org/abs/2412.01268.

Zhenhailong Wang, Haiyang Xu, Junyang Wang, Xi Zhang, Ming Yan, Ji Zhang, Fei Huang, and Heng Ji. Mobile-agent-e: Self-evolving mobile assistant for complex tasks. arXiv preprint arXiv:2501.11733, 2025.

Qingyun Wu, Gagan Bansal, Jieyu Zhang, Yiran Wu, Beibin Li, Erkang Zhu, Li Jiang, Xiaoyun Zhang, Shaokun Zhang, Jiale Liu, et al. Autogen: Enabling next-gen llm applications via multi-agent conversation. arXiv preprint arXiv:2308.08155, 2023.

Zhiyong Wu, Zhenyu Wu, Fangzhi Xu, Yian Wang, Qiushi Sun, Chengyou Jia, Kanzhi Cheng, Zichen Ding, Liheng Chen, Paul Pu Liang, and Yu Qiao. Os-atlas: A foundation action model for generalist gui agents, 2024. URL https://arxiv.org/abs/2410.23218.

Yifan Xu, Xiao Liu, Xueqiao Sun, Siyi Cheng, Hao Yu, Hanyu Lai, Shudan Zhang, Dan Zhang, Jie Tang, and Yuxiao Dong. Androidlab: Training and systematic benchmarking of android autonomous agents, 2024a. URL https://arxiv.org/abs/2410.24024.

Yiheng Xu, Zekun Wang, Junli Wang, Dunjie Lu, Tianbao Xie, Amrita Saha, Doyen Sahoo, Tao Yu, and Caiming Xiong. Aguvis: Unified pure vision agents for autonomous gui interaction, 2024b. URL https://arxiv.org/abs/2412.04454.

An Yang, Baosong Yang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Zhou, Chengpeng Li, Chengyuan Li, Dayiheng Liu, et al. Qwen2 technical report, 2024a. URL https://arxiv. org/abs/2407.10671.

Yuhao Yang, Yue Wang, Dongxu Li, Ziyang Luo, Bei Chen, Chao Huang, and Junnan Li. Aria-ui: Visual grounding for gui instructions, 2024b. URL https://arxiv.org/abs/2412.16256.

Chi Zhang, Zhao Yang, Jiaxuan Liu, Yanda Li, Yucheng Han, Xin Chen, Zebiao Huang, Bin Fu, and Gang Yu. Appagent: Multimodal agents as smartphone users. In Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems, pages 1–20, 2025.

12



A Broader Impacts

The proposed MobileUse framework advances mobile task automation through its hierarchical reflection architecture and proactive exploration module, offering significant positive implications:

Efficiency and Accessibility Gains. MobileUse automates repetitive or complex tasks (e.g., form filling, multi-step navigation), reducing manual input and cognitive load. This improves efficiency in professional workflows and enhances accessibility for users with physical or visual impairments by enabling seamless interaction via automated gestures and screen parsing.

Progress in Multimodal Interaction. By integrating vision-language models for real-time screen understanding and task execution, MobileUse advances the state-of-the-art in mobile GUI automation. It provides a practical framework for applying multimodal models in dynamic real-world scenarios, fostering innovation in human-AI collaboration frameworks for mobile platforms.

This work addresses critical technical barriers while promoting efficient, inclusive, and adaptable AI systems for mobile environments.

B Action Space

Table 5: Action space. Action Type Parameters Description

key text Perform a key event on the device using ADB syntax. Examples include volume_up, power, clear. click coordinate Click the screen at the specified (x, y) coordinate.

long_press coordinate, time Press and hold on the screen at (x, y) for a specified number of seconds.

swipe coordinate, coordinate2 Swipe from the starting coordinate (x, y) to the end coordinate (x2, y2). type text Input text into the currently focused input box. clear_text \ Clear the content of the active input box. system_button button Press a system button: Back, Home, Menu, or Enter. open text Launch an app on the device by name. wait time Wait for a specified number of seconds. take_note text Save observed text on the current screen for future use. answer text Answer the user query.

terminate status Terminate the current task and report whether it was a success or failure.

C Failure Types

The failure types on AndroidWorld benchmark with and without hierarchical reflection.

• Planning failures, whether the agent produces action is incorrect, insufficient, or early termination.

• Navigation failures, where the agent struggles to find a certain element or function, suggesting deficiencies in layout understanding and navigation.

• Interaction failures, where the agent is unable to successfully manipulate an element, reflecting a lack of domain knowledge of GUI interactions.

• Perception failures, where the agent is misunderstanding the text content on the screen or the function of the icon.

13



• Other failures, the other types of failures, for example, incorrect answers.

D More Experimental Details

D.1 Experiments Compute Resources

• Grounding failures, where the agent produces inaccurate coordinates for the language description provided.

Our experiments are training-free and utilize two types of computational resources. The first type is the multi-modal large language model service, which we deploy using vLLM[Kwon et al., 2023] on a machine running Ubuntu 20.04 with 8 CPU cores, 100 GB of memory, and 4 A100 GPUs (each with 80 GB of VRAM). The second type of resource is used for running benchmark evaluations, which require 4 CPU cores and 8 GB of memory. We note that in the absence of GPU resources, the multi-modal large language model service can alternatively be replaced by third-party APIs.

D.2 Experiments on Different Model Size

Table 6: Success Rate (%) of MobileUse with different model sizes on the AndroidWorld benchmark.

MobileUse (Qwen2.5-VL-7B-Instruct) 21.6 MobileUse (Qwen2.5-VL-32B-Instruct) 44.4 MobileUse (Qwen2.5-VL-72B-Instruct) 62.9

Model Success Rate

Here we change the backbone VLLM of MobileUse to assess how model size affects the agent’s performance, as shown in Table 6. When using Qwen2.5-VL-7B-Instruct, the success rate becomes very low. This is because the 7B model lacks the basic instruction-following ability. The hierarchical reflection and proactive exploration mechanism are almost useless with the 7B model. The performance of MobileUse with the Qwen2.5-VL-32B-Instruct model improves a lot. Insufficient grounding and complex reasoning capabilities prevent it from achieving better performance. With the 72B model, MobileUse achieves the SOTA results. With accurate grounding and powerful reasoning ability of the foundation model, MobileUse can realize its huge potential for solving complex mobile operation tasks.

Precondition

1. Install SDK Platform-Tools and mobile use on your computer. 2. Enable developer mode and open USB debugging on your phone. 3. Connect your computer and phone using a USB cable.

Launch and Setting

1. Start WebUI server: python -m mobile_use.webui. 2. Access the browser and setting VLM configuration.

Input and Start: “Create a new contact for Hugo Pereira. Their number is +13920741751” Monitoring: Show the process of the agent in real time(thought、action、screenshot). Task Finished: The contact for Hugo Pereira has been added successfully.

Figure 6: The illustration of MobileUse Toolkit automating mobile phone operations via ADB.

14
