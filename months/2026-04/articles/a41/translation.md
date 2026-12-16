> 原作见[原文](https://arxiv.org/abs/2603.15954)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07 补译回填，非 2026-04 原始归档。

# MobileLLM-Flash：面向移动端延迟优化的设备端大语言模型设计

**作者**：Hanxian Huang\*, Igor Fedorov\*, Andrey Gromov, Bernard Beckerman, Naveen Suda, David Eriksson, Maximilian Balandat, Rylan Conway, Patrick Huber, Chinnadhurai Sankar, Ayushi Dalmia, Zechun Liu, Lemeng Wu, Tarek Elgamal, Adithya Sagar, Vikas Chandra, Raghuraman Krishnamoorthi

**机构**：Meta AI（\* 共同第一作者）

**arXiv**：2603.15954v1 [cs.LG] 2026 年 3 月 16 日

**日期**：2026 年 3 月 18 日

**通讯**：hanxianhuang@meta.com, ifedorov@meta.com

---

![表（原文 p.8）](articles/a41/images/a41-015.png)

> 原文图注（编者按原位置补入）：Table 6 (continued)

## 摘要

实时 AI 体验需要能在资源受限硬件上高效部署的设备端大语言模型（OD-LLM）。最有用的 OD-LLM 能产生接近实时的响应，并具备广泛的硬件兼容性，从而最大化用户覆盖面。本文提出一种基于硬件在环架构搜索的方法，在移动端延迟约束下设计此类模型。该系统适用于工业规模部署：生成的模型无需定制内核即可部署，兼容 Executorch 等标准移动运行时。该方法避免使用专门的注意力机制，转而使用注意力跳过（attention skipping）来加速长上下文处理。

该方法联合优化模型架构（层数、维度）和注意力模式。为高效评估候选模型，将每个候选视为预训练骨干网络的剪枝版本并继承权重，从而以最少的持续预训练实现高精度。利用延迟评估的低成本特性，采用分阶段流程：先学习精确的延迟模型，再搜索延迟和质量的 Pareto 前沿。

最终得到 MobileLLM-Flash——一系列面向高效设备端使用的基础模型（350M、650M、1.4B），支持最长 8k 上下文长度，具备强大的能力。MobileLLM-Flash 在移动 CPU 上实现高达 1.8 倍和 1.6 倍的 prefill 和 decode 加速，质量相当或更优。对 Pareto 前沿设计选择的分析为 OD-LLM 设计提供了可执行的原则。

**图 1**：MobileLLM-Flash 与最先进 OD-LLM 的对比。MobileLLM-Flash 在移动 CPU 上实现高达 1.8×/1.6× 的 prefill/decode 加速，精度优于 LFM2（Amini et al., 2025）。评测细节见第 4.2 节。


![图 1](articles/a41/images/a41-001.png)


---

## 1 引言

在资源受限设备（如手机和智能眼镜）上部署高效的设备端大语言模型（OD-LLM），对于实现实时 AI 体验至关重要。服务于大规模工业级流量的真实设备端 AI 助手有两个显著特征：1）必须接近实时运行，特别强调首 token 延迟（TTFT），因为解码速率通常可以通过将模型输出流式返回给用户来隐藏；2）从运行时角度必须接近通用，避免需要专门内核的复杂构建模块。这些要求确保模型能在多样的软件和硬件栈（Android、iPhone、可穿戴设备）上运行。

![表 6](articles/a41/images/a41-016.png)

实时性要求对 prefill 延迟（进而对 prefill token 数）设置了上限。虽然 4 秒 TTFT 还能提供合理的用户体验，但 10 秒 TTFT 则不能（Nielsen, 1994; Kim et al., 2026）。因此，模型应针对最实用的用例进行优化。研究发现约 2k token 是一个甜蜜点，OD-LLM 既能执行有用任务，又能达到 TTFT ≤ 4 秒（表 6）。

现有的高效 LLM 设计通常优先考虑代理指标（如参数量或每秒浮点运算次数 FLOPs），或专注于服务器端优化（Fu et al., 2025; Gu et al., 2025; Yang et al., 2025b）。然而，这些方法不能充分捕捉真实世界设备端部署中遇到的 practical constraints 和性能瓶颈，留下了基于实证延迟和硬件在环评估的方法论的空白。此外，依赖专门内核进行高效注意力的设计（Gu et al., 2025; Yang et al., 2025c; Dao and Gu, 2024）由于可移植性有限，面临大规模采用的重大障碍。

本文的主要贡献如下：

1. 提出基于硬件在环的、基于剪枝的架构搜索，直接优化移动端 prefill 延迟。这生成了可部署的模型，兼容 Executorch。
2. 引入 MobileLLM-Flash 系列（350M、650M、1.4B），具有紧凑的混合骨干网络，包含跳过注意力和分组查询注意力。在移动 CPU 上实现显著的 prefill 和 decode 加速，无需专门内核即可开箱即用。
3. 分析延迟-精度 Pareto 前沿，得出可指导未来 OD-LLM 开发的可执行设计原则。

---

## 2 相关工作

### OD-LLM 设计与架构搜索

先前的工作如 MobileLLM（Liu et al., 2024）和 MobileLLM-Pro（Huber et al., 2025）实现了参数效率，但其深窄结构（deep-and-thin）通常无法改善设备端延迟。最近的研究包括 Acun et al.（2025）、Gu et al.（2025）、Fu et al.（2025）、Yang et al.（2025b）和 Cowsik et al.（2025）使用架构搜索发现 OD-LLM，但关注参数效率或服务器端 GPU 优化。LFM2（Amini et al., 2025）引入了基于新型 block gated short convolution attention 的边缘优化模型系列，但底层 conv1d 算子在小批量大小或短序列长度下可能表现不佳（Heinecke et al., 2017）。

### 高效注意力替代方案与混合模型

Mamba2（Dao and Gu, 2024）、Gated DeltaNet（Yang et al., 2025c）和 JetBlock（Gu et al., 2025）等亚二次注意力模块面向服务器端 GPU 构建，降低了计算和内存成本，但缺乏设备端运行时支持（如 Executorch）。混合模型如 Jamba（Lenz et al., 2025）、Zamba（Glorioso et al., 2024）、Samba（Ren et al., 2025）、Block-State Transformers（Pilault et al., 2023）、Griffin（De et al., 2024）和 Gated DeltaNet 混合架构（Yang et al., 2025c）结合线性和二次注意力以改善召回和推理，但通常依赖繁琐的手工设计。

本文自动化了混合模型中高效注意力模式的选择，利用运行时支持的机制（如跳过注意力和滑动窗口注意力 SWA），实现更可扩展的开发和最优设计选择。使用亚二次模块的自动搜索也在 LFM2（Amini et al., 2025）中进行，但未采用此类混合结构，可能因为它们在延迟上自动失去的优化内核的缺失。表 1 展示了本文与最相关工作的对比。


![表 1](articles/a41/images/a41-010.png)

### 贝叶斯优化

贝叶斯优化（BO）是一种样本高效的框架，通过代理模型和采集函数平衡探索和利用，来优化昂贵的噪声黑盒函数 f: S → R（Frazier, 2018）。多目标贝叶斯优化（MOBO）扩展 BO 以优化多个目标 f₁, ..., f_M，旨在高效逼近相对于用户指定参考点 r 的 Pareto 前沿。MOBO 利用专门的采集函数，如噪声期望超体积改进（NEHVI），引导搜索向最大化期望超体积改进的解推进（Daulton et al., 2021; Eriksson et al., 2021）。

**表 1**：方法论对比

| 特性 | MobileLLM-Flash | LFM2 | Jet-Nemotron / Nemotron-Flash |
|------|-----------------|------|-------------------------------|
| 直接优化移动 CPU 延迟 | ✓ | ✓ | ✗ |
| 统一架构（形状 + 注意力）搜索 | ✓ | ✗ | ✗ |
| 高效基于剪枝的搜索 | ✓ | ✗ | ✗ |
| 兼容任意硬件/运行时 | ✓ | ✓ | ✗ |

**图 2**：两阶段 OD-LLM 设计概览。通过剪枝预训练模型 a⁰（第 3.3 节），使用 Ax 的贝叶斯优化联合搜索架构和注意力模式。阶段一：采样剪枝架构并在手机上测量延迟，低成本学习延迟模型。阶段二：利用延迟模型高效搜索空间，生成精度-延迟 Pareto 前沿（第 3.4 节）。


![图 2](articles/a41/images/a41-002.png)


---

## 3 延迟感知的 OD-LLM 设计

该方法解决为资源受限设备设计 OD-LLM 的挑战。以最常见的硬件平台为目标，在最小化 prefill 延迟的同时最大化模型质量。图 2 提供了概览。

### 3.1 延迟感知优化

搜索候选架构 a ∈ A，寻找在满足主要延迟指标——prefill 延迟 T_prefill(a) < τ_prefill 约束下最大化模型质量 Q(a) 的配置。阈值 τ_prefill 取决于产品，可能随用例演变而变化；由于事先未知，同时对 Q 和 T_prefill 进行联合优化。

由于延迟改善通常会降低质量（反之亦然），目标是 Pareto 前沿——在不恶化一个目标的情况下无法改善另一个目标的解集。如图 3 所示，该前沿表示目标间的最优权衡集。给定任意 τ_prefill，可从此前沿选择最优点。


![图 3](articles/a41/images/a41-003.png)


**图 3**：延迟-精度 Pareto 前沿示意图。

### 3.2 评估模型配置

为降低搜索成本（相对于 500B token 的完整训练预算），每个候选架构仅训练 2.6B token。经验表明，到约 2.6B token 时架构间的相对排序已能预测完整 500B token 训练后的排序（图 4）。这种早期但具预测性的排序称为"稳定排序"（stable ranking）。由于资源限制，不进行优化器超参数搜索。


![图 4](articles/a41/images/a41-004.png)


强调重点是设备端延迟，这是基于实际考量。虽然总参数量和每 token 总 FLOPs 是重要指标，但它们不能完全决定设备端延迟。为更具体说明，表 2 展示了在 Samsung Galaxy S25 上以 2k 序列长度通过 Executorch 导出的 100 个架构的搜索空间的 Kendall tau 相关系数。可视化见附录 A。


![表 2](articles/a41/images/a41-011.png)


**表 2**：实测 prefill/decode 速度 vs. 参数量/FLOPs 的相关系数

| Kendall tau 相关系数* | prefill | decode |
|----------------------|---------|--------|
| #params vs. 每 token 延迟 | 0.40 | 0.40 |
| FLOPs vs. 每 token 延迟 | 0.46 | 0.55 |

\* 越接近 1，相关性越高。

> **关键洞察 1**：模型参数量和 FLOPs 是延迟的次优代理指标；硬件在环优化对于准确的设备端延迟改善是必要的。

### 3.3 混合架构搜索空间

**基于结构化剪枝的搜索**：不从零训练候选模型，而是通过剪枝较大的预训练模型并继承权重获得候选。方法类似于权重共享方法（Fedorov et al., 2022; Cai et al., 2019; Kusupati et al., 2022），训练成本被分摊。不同之处在于：候选独立训练，不受权重共享方法的归纳偏置影响（权重共享假设所有候选可以以嵌套方式同时训练）。可以将剪枝的预训练模型视为当前架构的更高效数据初始化。

经验观察，从零训练的模型排序与剪枝模型（相同架构、继承权重）在持续预训练（CPT）下的排序一致，20 个候选的 Kendall tau 相关性为 0.74。尽管排序一致，CPT 达到显著更低的损失，比随机初始化更快接近最终收敛值。此外，需要更少的 token 获得稳定的模型排序；如图 4 所示，10k 步建立的候选排序与 120k 步的排序匹配。

**图 4**：剪枝模型损失演变。

剪枝也可视为高效探索架构搜索空间 S 的自然方法。搜索空间由以下参数组成：transformer 层数 d_L、前馈网络（FFN）隐藏维度 d_ffn、残差流维度 d_model 和高效注意力模式 P_attn（即每层 transformer 的注意力类型）。

使用基于激活能量的指标（在小型校准数据集上测量）决定剪枝内容（类似 Fedorov et al., 2024）。具体而言：

- **FFN 指标和模型维度指标**量化平均激活 L2 范数（能量）：
  - FFNMetric = (1/N) Σᵢ ∥xᵢ∥
  - ModelDimMetric = (1/N) Σᵢ ∥LN(xᵢ)∥
- **层指标**通过输入输出激活的余弦相似度捕获功能变换能量（类似 Gromov et al., 2024）：
  - LayerMetric = 1 - (1/N) Σᵢ (⟨xᵢ, xᵢ₊₁⟩ / (∥xᵢ∥ · ∥xᵢ₊₁∥))

其中 xᵢ 是位置 i 的输入向量，N 是总位置数（批量大小 × 序列长度），LN 是 LayerNorm（Ba et al., 2016）。

在 FFNMetric 和 ModelDimMetric 的指导下，将所有解码器层的 FFN 隐藏维度和残差流维度结构化剪枝到相同的目标大小 d_ffn 和 d_model（以块为单位，如 128）。块大小的设置使生成的架构兼容训练后的分组量化（group-wise quantization）。按 LayerMetric 排名所有解码器层，移除贡献最低的层直到剩余 d_L 层。剪枝后，零块和层被移除，剩余架构拼接成紧凑的密集检查点。

> **关键洞察 2**：相比从零训练候选模型，剪枝提供了更高效的数据利用方式来进行架构搜索。

**高效注意力模式**：尽管存在许多高效注意力机制（第 2 节），大多数先前工作面向服务器端 GPU 优化。本文专注于真实的设备端部署，要求每个候选能在 Executorch 等生产级部署栈中编译和基准测试。这确保评估反映移动和边缘设备的实际约束与运营现实。因此，搜索限制在 Executorch 原生支持的高效注意力操作：

1. **跳过注意力**（skip attention）：允许某些层完全跳过注意力计算
2. **全局注意力**（global attention）：标准全序列注意力
3. **滑动窗口注意力**（SWA, Child et al., 2019）：仅关注局部窗口

全局注意力和 SWA 均使用分组查询注意力（grouped query attention）和 QK-Norm。

形式上，架构空间 A 由模型架构和注意力模式 P_attn 组成，其中 P_attn = ⟨p₁, p₂, ..., p_L⟩，pᵢ 指定有 L 层模型中第 i 层 transformer 的注意力类型。使用重要性指标定义形式化算子 Prune(·): S → A。该算子以 s = (d_L, d_ffn, d_model, P_attn) 和校准指标为输入，产生优化激活指标的唯一架构 a ∈ A。搜索空间（约 70B 种可能选项）见表 3。


![表 3](articles/a41/images/a41-012.png)


**表 3**：搜索空间 S

| 参数 | 参数选择 |
|------|--------|
| d_L（层数） | {10, 11, 12, 13, 14, 15, 16} |
| d_ffn（FFN 隐藏维度） | {2048, 2304, 2560, ..., 8192} |
| d_model（残差流维度） | {1024, 1152, 1280, ..., 2048} |
| pᵢ（注意力类型） | {full_attn, SWA, skip_attn} |

### 3.4 优化策略

利用 Ax 平台（Olson et al., 2025）的贝叶斯优化（BO），通过搜索 S 来优化延迟-质量 Pareto 前沿。采用两阶段 BO 方法，利用延迟评估几乎是瞬时的而模型质量需要大量训练资源这一特点。

**阶段一**：密集采样 S 的延迟景观，构建高质量高斯过程（Gaussian Process）代理模型。具体做法是采样大量剪枝架构并在真实手机上测量延迟，无需训练模型。

**阶段二**：优化两个目标（质量和延迟），通过将昂贵的模型质量评估集中在更可能展现有利延迟权衡的区域来加速多目标搜索。使用 NEHVI（噪声期望超体积改进）采集函数，参考点 r 设为损失 0.6 和 prefill 延迟 5 秒，聚焦优于手工调优基线模型的配置。

虽然 HVKG（Daulton et al., 2023）等 BO 方法支持不同评估成本的目标，但本文设定延迟评估基本免费。

### 3.5 OD-LLM 调优原则

通过分析 Pareto 前沿上的最优候选，提炼出以下延迟感知 OD-LLM 设计的效率原则：

**(1) 模型架构**：发现在固定参数量下，更深的模型通常有更低的损失和更高的延迟，而浅宽模型（shallow-and-wide）有更高的损失和更低的延迟。但在足够低的延迟约束下，切换到浅层模型更可取。

如图 5 所示，在 Pareto 前沿曲线上，30 层模型（黄点）以最慢的 prefill 速度达到最佳模型质量，而更浅的架构（深蓝点）在精度-延迟权衡上提供更好的平衡。这与先前工作 Nemotron-Flash（Fu et al., 2025）的观察一致。


![图 5](articles/a41/images/a41-005.png)


**图 5**：不同模型深度的 Pareto 曲线。

> **效率原则 1**：对于设备端部署，浅宽模型比更深模型更好地平衡精度和延迟。

**(2) 注意力模式**：惊讶地发现，延迟引导的搜索始终偏好跳过注意力（skip attention）而非 SWA，表明跳过一个模块比 SWA 提供更好的延迟-质量权衡。SWA 在当前设置下低效的高层解释见附录 B。

此外，观察到连续跳过太多注意力层（经验上超过 3 层）会在固定延迟约束下降低模型质量，甚至在更难的生成任务上损害性能，如表 4 所示。因此，最优注意力模式交替使用跳过注意力和全局注意力块。在最终搜索中加入约束：不包含 3 个或以上连续的高效注意力类型（SWA 或跳过注意力）。


![表 4](articles/a41/images/a41-013.png)


**表 4**：相同延迟/相同架构和跳过注意力数量的候选因连续注意力模式不同而表现不同

| | TQA | NQ | WinoG |
|---|---|---|---|
| 有 >3 连续跳过注意力 | 8.8% | 2.5% | 59.7% |
| 无 >3 连续跳过注意力 | 33.2% | 10.0% | 61.2% |

> **效率原则 2**：跳过注意力比 SWA 更高效；最优模式交替使用跳过注意力和全局注意力，以平衡长程建模和延迟。

---

## 4 MobileLLM-Flash：新一代快速设备端 LLM

### 4.1 实现

基于剪枝的架构搜索实现流程如下：

![表 5](articles/a41/images/a41-014.png)

**(1) 起始检查点**：选择预训练模型初始化搜索。第 3.5 节强调浅架构的优势，因此预训练了 MobileLLM-Pro 1B（Huber et al., 2025）的浅层版本（表 5）作为搜索起点。使用与 MobileLLM-Pro 相同的预训练数据、指令微调（IFT）数据和分词器（202k 词汇量）。

**(2) 校准**：在 600M token 校准集上校准基于激活能量的重要性指标（第 3.3 节）。

**(3) 采样和剪枝**：Ax 每次迭代采样 8 个候选。根据配置剪枝初始模型，应用高效注意力模式并继承权重，创建混合小型密集模型。

**(4) 候选评估**：候选架构训练 2.6B token，用损失衡量模型质量。然后通过 ExecuTorch（v1.1.0）导出模型，在 Samsung Galaxy S25 上以 2k 序列长度测量 prefill 延迟。

**(5) 候选选择和最终训练**：200 次试验后，选择满足特定延迟约束的 Pareto 最优候选。然后对最佳候选进行 500B token 的 CPT（持续预训练），使用 MobileLLM-Pro-Shallow-1.8B 作为教师进行知识蒸馏。

该方法只需轻量级 CPT 而非从零训练：使用的 token 仅为 MobileLLM-Pro 预训练的 35%。最后，模型进行 800B token 的 IFT 以准备下游任务。CPT 期间序列长度设为 2048，SWA 窗口大小设为 256。IFT 期间序列长度设为 8192，使模型能泛化到更长的下游任务。

**表 5**：MobileLLM-Pro 变体和 MobileLLM-Flash 模型架构

| 模型 | 层数 | d_model | d_FFN | H/KV/Hsize | #Attn blocks |
|------|------|---------|-------|------------|-------------|
| MobileLLM-Pro-1B* | 30 | 1280 | 6144 | 20/4/64 | 16 |
| MobileLLM-Pro-Shallow-1.8B | 16 | 2048 | 8192 | 32/8/64 | 16 |
| MobileLLM-Flash-350M* | 12 | 1024 | 4096 | 32/8/64 | 7† |
| MobileLLM-Flash-650M* | 13 | 1280 | 6144 | 32/8/64 | 8† |
| MobileLLM-Flash-1.4B* | 16 | 2048 | 8192 | 32/8/64 | 16 |

† 剩余层跳过注意力。350M 的 full_attn 索引：[0,1,3,6,7,9,11]；650M 的 full_attn 索引：[0,2,3,5,7,8,9,10]。
* 输入嵌入和输出投影共享权重。

### 4.2 实验结果

在推理、检索和知识密集型任务上评估预训练模型：HellaSwag（Zellers et al., 2019）、BoolQ（Clark et al., 2019）、PIQA（Bisk et al., 2019）、SIQA（Sap et al., 2019）、WinoGrande（Sakaguchi et al., 2021）、ARC Easy（Clark et al., 2018）为 0-shot 设置；TriviaQA（Joshi et al., 2017）和 NatQ（Kwiatkowski et al., 2019）为 5-shot；ARC Challenge 为 25-shot。

使用 lm-eval-harness（Gao et al., 2023），TriviaQA/NQ 报告精确匹配率（exact-match rate），其他任务报告字符级准确率（character-level accuracy）。

与 OD-LLM 基线对比：LFM2-350M/700M/1.2B（Amini et al., 2025）、Nemotron-Flash-1B（Fu et al., 2025）、Qwen3-0.6B（Yang et al., 2025a）、Llama3.2-1B（Grattafiori et al., 2024）和 Gemma3-270M/1B（Team et al., 2025），如表 6 所示。MobileLLM-Flash 在所有规模区间均达到最高平均分，确立其为最有能力的设备端模型。

**表 6**：各种设备端规模模型的质量和效率性能对比

| 模型（参数量） | HellaSwag | BoolQ | PIQA | SocialIQA | TQA | NQ | ARC-c | ARC-e | WinoG | 平均↑ | Prefill TTFT(s) 1k/2k/4k ↓ | Decode rate (tok/s) 1k/2k/4k ↑ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemma3 270M | 41.38 | 58.17 | 68.34 | 39.71 | 15.4 | 4.04 | 29.0 | 57.32 | 53.59 | 40.77 | 0.99/3.13/5.64 | 123.71/82.85/52.40 |
| LFM2 350M | 49.00 | 64.37 | 69.48 | 35.01 | 14.97 | 4.96 | 44.54 | 66.04 | 55.96 | 44.92 | 0.84/2.18/4.52 | 147.54/96.90/63.60 |
| **MobileLLM-Flash 350M** | **49.16** | 62.39 | **70.08** | **43.50** | **19.84** | **5.90** | 38.89 | 63.26 | **56.09** | **45.46** | 0.91/2.78/5.33 | **165.56/112.58/95.55** |
| Qwen3 0.6B | 53.80 | 69.39 | 69.86 | 43.14 | 2.41 | 4.32 | 38.57 | 58.08 | 58.88 | 44.27 | 4.63/11.59/25.40 | 44.56/28.67/18.48 |
| LFM2 700M | 45.01 | 71.38 | 71.11 | 37.41 | 22.50 | 6.90 | 49.40 | 74.60 | 58.40 | 48.52 | 2.05/6.01/8.24 | 86.30/53.57/44.36 |
| **MobileLLM-Flash 650M** | **54.60** | 64.77 | **71.82** | **45.45** | **24.49** | **7.56** | 42.58 | 66.55 | **59.35** | **48.57** | **1.62/3.34/8.48** | **96.64/85.35/60.74** |
| Nemotron-Flash 1B | 45.80 | – | 75.41 | – | – | – | 41.47 | 74.83 | 59.67 | – | – | – |
| Gemma3 1B | 62.30 | 63.20 | 73.80 | 48.90 | 39.80 | 9.48 | 38.40 | 73.00 | 58.20 | 51.79 | 3.55/9.29/18.86 | 58.58/43.11/36.29 |
| Llama3.2 1B | 65.69 | 62.51 | 75.14 | 45.60 | 23.81 | 5.48 | 38.28 | 63.47 | 61.09 | 49.01 | 4.51/15.09/26.95 | 39.01/18.13/14.34 |
| LFM2 1.2B | 45.26 | 66.09 | 74.27 | 37.72 | 33.50 | 8.60 | 52.20 | 77.90 | 58.80 | 50.48 | 3.46/8.41/16.88 | 61.14/42.15/29.14 |
| **MobileLLM-Flash 1.4B** | **66.87** | **71.07** | **75.52** | **47.34** | **36.06** | **11.83** | **50.56** | **72.26** | **64.01** | **55.06** | **3.40/9.08/16.50** | **60.52/42.65/34.01** |

**延迟评估方法**：使用 ExecuTorch（v1.1.0）导出模型，通过 XNNPACK 后端针对移动 CPU 优化。所有模型量化为 4-bit 权重（组大小 32）和 8-bit 动态激活，带量化 KV 缓存。Nemotron-Flash-1B 因其自定义 JetBlock 算子不被 ExecuTorch 支持而被排除。

基准测试设备为 Samsung Galaxy S25——搭载 Snapdragon 8 Elite 芯片组的旗舰 Android 手机，8 核 CPU 和 12GB 内存。使用 4 个 CPU 线程在 1k、2k 和 4k 上下文长度下评估模型。报告指标为预热后三次运行的平均值。

结果表明 MobileLLM-Flash 比 LFM2 快 1.8×/1.6× 的 prefill/decode 速度，确立 MobileLLM-Flash 为该规模下最快的 OD-LLM。

模型使用 202k 词汇量。虽然这增加了嵌入参数，但提升了每 token 的信息密度。通过更高效地表示常见词汇，模型编码相同语义内容所需的 token 更少（相比词汇量较小的模型如 32k），从而降低推理成本。

![表 7](articles/a41/images/a41-017.png)

**表 7**：下游任务结果对比

| 模型 | MMLU | MBPP | HumanEval | Open Rewrite | TLDR9+ |
|------|------|------|-----------|-------------|--------|
| Gemma3-1B | 29.90 | 35.20 | 41.50 | – | – |
| Llama3.2-1B | 49.30 | 39.60 | 37.80 | 41.60 | 16.80 |
| MobileLLM-Flash 650M | 35.37 | 33.00 | 45.12 | 46.84 | 14.93 |
| MobileLLM-Flash 1.4B | 47.89 | 35.60 | 46.34 | 40.10 | 16.89 |

在知识（MMLU）、编程（MBPP、HumanEval）、改写（OpenRewrite）和摘要（TLDR9+）任务上评估 IFT 模型（表 7）。所有任务格式化为用户-助手对话，评估最终响应。结果表明 MobileLLM-Flash 达到优越或可比的性能，成为领先的设备端指令微调助手模型。

---

## 5 结论

本文提出 MobileLLM-Flash，通过新颖的两阶段硬件在环架构搜索优化的移动延迟模型系列。通过优先采用浅宽结构和交错跳过注意力模式，以显著的速度提升和强大的基线质量实现了最先进的性能。该方法兼容 Executorch，建立了一个实用、可扩展的框架，无需专门内核即可在边缘设备上提供高效、实时的 AI。

---

## 局限性

由于训练候选架构的高计算成本，贝叶斯优化搜索仅专注于架构参数（深度、宽度、注意力模式）。未通过 Ax 进行训练超参数（如学习率调度、优化器设置）的协同优化。特定架构候选可能通过定制超参数调优达到更高质量，这超出本文研究范围。

为确保即时工业规模可部署性和与 ExecuTorch 等标准运行时的兼容性，本文未探索新型亚二次注意力机制（如第 2 节提到的 SSM 或线性注意力变体），这些机制目前缺乏成熟的运行时支持。随着软件支持成熟，将搜索空间扩展到这些新兴架构是未来工作的方向。

---

## 伦理考量

本文通过关注效率为"绿色 AI"做出贡献。通过优化更低延迟和更小模型大小，MobileLLM-Flash 减少了推理所需的计算能耗。此外，基于剪枝的搜索方法是数据高效的，相比从零训练候选模型，仅需显著更少的训练 token（仅 35%）即可发现最优架构，从而消耗更少的 GPU 能源。

---

## 附录

### 附录 A：效率代理指标

![图 6 / 图 7](articles/a41/images/a41-006.png)

**图 6**：2k 序列长度 TTFT vs. 模型参数量和 FLOPs 的 Kendall Tau 相关性。


![图 6](articles/a41/images/a41-007.png)


**图 7**：1k 序列长度 TTFT vs. 模型参数量和 FLOPs 的 Kendall Tau 相关性。


![图 7](articles/a41/images/a41-008.png)

![图 8 / 图 9](articles/a41/images/a41-009.png)


图 6、图 7、图 8 和图 9 展示了不同上下文长度下实测 prefill/decode 速度 vs. 参数量/FLOPs 的相关系数可视化。

**图 8**：2k 序列长度 decode 延迟 vs. 模型参数量和 FLOPs 的 Kendall Tau 相关性。

**图 9**：1k 序列长度 decode 延迟 vs. 模型参数量和 FLOPs 的 Kendall Tau 相关性。

### 附录 B：SWA 低效的解释

SWA 在当前设置下低效的高层解释如下。

发现 1024 的 prefill chunk 大小产生最低的 TTFT，充分利用了上下文窗口中 token 的并行性。同时，Executorch 将 SWA 约束为大于或等于 prefill chunk 大小，即滑动窗口下界为 1024。因此，当 prefill 2k token 时，只有第二个 chunk 受益于 SWA。

同时，Executorch 中 SWA 的环形缓冲区（ring-buffer）实现需要计算整个注意力矩阵，而非标准注意力计算中仅计算下三角部分。结果是，在 2k prefill、1024 chunk 大小的设置下，SWA 的优势被更慢的注意力计算的缺点所抵消，模型整体达到更差的 TTFT。

---

## 参考文献（主要）

- Acun, B. et al. "Composer: A search framework for hybrid neural architecture design." 2025. arXiv:2510.00379.
- Amini, A. et al. "LFM2 technical report." 2025. arXiv:2511.23404.
- Ba, J.L., Kiros, J.R., Hinton, G.E. "Layer normalization." 2016. arXiv:1607.06450.
- Bisk, Y. et al. "PIQA: Reasoning about physical commonsense in natural language." 2019. arXiv:1911.11641.
- Cai, H. et al. "Once-for-all: Train one network and specialize it for efficient deployment." arXiv:1908.09791, 2019.
- Child, R. et al. "Generating long sequences with sparse transformers." 2019. arXiv:1904.10509.
- Clark, C. et al. "BoolQ: Exploring the surprising difficulty of natural yes/no questions." NAACL 2019.
- Clark, P. et al. "Think you have solved question answering? Try ARC, the AI2 reasoning challenge." 2018. arXiv:1803.05457.
- Cowsik, A., He, T., Gromov, A. "Towards distributed neural architectures." arXiv:2506.22389, 2025.
- Dao, T., Gu, A. "Transformers are SSMs: generalized models and efficient algorithms through structured state space duality." ICML 2024.
- Daulton, S., Balandat, M., Bakshy, E. "Hypervolume knowledge gradient: A lookahead approach for multi-objective Bayesian optimization with partial information." ICML 2023.
- Daulton, S., Balandat, M., Bakshy, E. "Parallel Bayesian optimization of multiple noisy objectives with expected hypervolume improvement." arXiv:2105.08195, 2021.
- De, S. et al. "Griffin: Mixing gated linear recurrences with local attention for efficient language models." 2024. arXiv:2402.19427.
- Eriksson, D. et al. "Latency-aware neural architecture search with multi-objective Bayesian optimization." ICML AutoML Workshop 2021.
- Fedorov, I. et al. "UDC: Unified DNAS for compressible tinyML models for neural processing units." NeurIPS 2022.
- Fedorov, I. et al. "Llama Guard 3-1B-INT4: Compact and efficient safeguard for human-AI conversations." 2024. arXiv:2411.17713.
- Frazier, P.I. "A tutorial on Bayesian optimization." arXiv:1807.02811, 2018.
- Fu, Y. et al. "Nemotron-Flash: Towards latency-optimal hybrid small language models." NeurIPS 2025.
- Gao, L. et al. "A framework for few-shot language model evaluation." 2023.
- Glorioso, P. et al. "Zamba: A compact 7B SSM hybrid model." 2024. arXiv:2405.16712.
- Gromov, A. et al. "The unreasonable ineffectiveness of the deeper layers." arXiv:2403.17887, 2024.
- Gu, Y. et al. "Jet-Nemotron: Efficient language model with post neural architecture search." NeurIPS 2025.
- Heinecke, A. et al. "Understanding the performance of small convolution operations for CNN on Intel architecture." SC17 Poster, 2017.
- Huber, P. et al. "MobileLLM-Pro technical report." 2025. arXiv:2511.06719.
- Joshi, M. et al. "TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension." ACL 2017.
- Kendall, M.G. "A new measure of rank correlation." Biometrika 30(1/2):81-93, 1938.
- Kim, K., Shams, G., Kim, K. "From seconds to sentiments: differential effects of chatbot response latency on customer evaluations." IJHCI 42(1):597-612, 2026.
- Kusupati, A. et al. "Matryoshka representation learning." NeurIPS 2022.
- Kwiatkowski, T. et al. "Natural questions: A benchmark for question answering research." TACL 7:452-466, 2019.
- Lenz, B. et al. "Jamba: Hybrid transformer-mamba language models." ICLR 2025.
- Liu, Z. et al. "MobileLLM: Optimizing sub-billion parameter language models for on-device use cases." arXiv:2402.14905, 2024.
- Nielsen, J. "Usability engineering." Morgan Kaufmann, 1994.
- Olson, M. et al. "Ax: A platform for adaptive experimentation." AutoML 2025.
- Pilault, J. et al. "Block-state transformers." NeurIPS 2023.
- Ren, L. et al. "Samba: Simple hybrid state space models for efficient unlimited context language modeling." ICLR 2025.
- Sakaguchi, K. et al. "WinoGrande: An adversarial Winograd schema challenge at scale." Commun. ACM 64(9):99-106, 2021.
- Sap, M. et al. "Social IQa: Commonsense reasoning about social interactions." EMNLP 2019.
- Gemma Team. "Gemma 3 technical report." 2025. arXiv:2503.19786.
- Yang, A. et al. "Qwen3 technical report." 2025a. arXiv:2505.09388.
- Yang, M. et al. "Zebra-LLaMA: Towards extremely efficient hybrid models." NeurIPS 2025b.
- Yang, S., Kautz, J., Hatamizadeh, A. "Gated delta networks: Improving Mamba2 with delta rule." ICLR 2025c.
- Zellers, R. et al. "HellaSwag: Can a machine really finish your sentence?" ACL 2019.
- Grattafiori, A. et al. "The Llama 3 herd of models." 2024. arXiv:2407.21783.

## 参考文献（原文完整列表，编者补入）

> 以下为原文书目，保留英文原样，供核对引用；译文中的选录书目不作删改。

Bilge Acun, Prasoon Sinha, Newsha Ardalani, Sangmin Bae, Alicia Golden, Chien-Yu Lin, Meghana Madhyastha, Fei Sun, Neeraja J. Yadwadkar, and Carole-Jean Wu. Composer: A search framework for hybrid neural architecture design, 2025. https://arxiv.org/abs/2510.00379.

Alexander Amini, Anna Banaszak, Harold Benoit, Arthur Böök, Tarek Dakhran, Song Duong, Alfred Eng, Fernando Fernandes, Marc Härkönen, Anne Harrington, Ramin Hasani, Saniya Karwa, Yuri Khrustalev, Maxime Labonne, Mathias Lechner, Valentine Lechner, Simon Lee, Zetian Li, Noel Loo, Jacob Marks, Edoardo Mosca, Samuel J. Paech, Paul Pak, Rom N. Parnichkun, Alex Quach, Ryan Rogers, Daniela Rus, Nayan Saxena, Bettina Schlager, Tim Seyde, Jimmy T. H. Smith, Aditya Tadimeti, and Neehal Tumma. Lfm2 technical report, 2025. https://arxiv.org/abs/2511.23404.

Jimmy Lei Ba, Jamie Ryan Kiros, and Geoffrey E. Hinton. Layer normalization, 2016. https://arxiv.org/abs/1607.06450.

Yonatan Bisk, Rowan Zellers, Ronan Le Bras, Jianfeng Gao, and Yejin Choi. Piqa: Reasoning about physical commonsense in natural language, 2019. https://arxiv.org/abs/1911.11641.

Han Cai, Chuang Gan, Tianzhe Wang, Zhekai Zhang, and Song Han. Once-for-all: Train one network and specialize it for efficient deployment. arXiv preprint arXiv:1908.09791, 2019.

Rewon Child, Scott Gray, Alec Radford, and Ilya Sutskever. Generating long sequences with sparse transformers, 2019. https: //arxiv.org/abs/1904.10509.

Christopher Clark, Kenton Lee, Ming-Wei Chang, Tom Kwiatkowski, Michael Collins, and Kristina Toutanova. BoolQ: Exploring the surprising difficulty of natural yes/no questions. In Jill Burstein, Christy Doran, and Thamar Solorio, editors, Proceedings of the 2019 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, Volume 1 (Long and Short Papers), pages 2924–2936, Minneapolis, Minnesota, June 2019. Association for Computational Linguistics. doi: 10.18653/v1/N19-1300. https://aclanthology.org/N19-1300/.

Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa Schoenick, and Oyvind Tafjord. Think you have solved question answering? try arc, the ai2 reasoning challenge, 2018. https://arxiv.org/abs/1803.05457.

Aditya Cowsik, Tianyu He, and Andrey Gromov. Towards distributed neural architectures. arXiv preprint arXiv:2506.22389, 2025.

Tri Dao and Albert Gu. Transformers are ssms: generalized models and efficient algorithms through structured state space duality. In Proceedings of the 41st International Conference on Machine Learning, ICML’24. JMLR.org, 2024.

Sam Daulton, Maximilian Balandat, and Eytan Bakshy. Hypervolume knowledge gradient: A lookahead approach for multi-objective Bayesian optimization with partial information. In Andreas Krause, Emma Brunskill, Kyunghyun Cho, Barbara Engelhardt, Sivan Sabato, and Jonathan Scarlett, editors, Proceedings of the 40th International Conference on Machine Learning, volume 202 of Proceedings of Machine Learning Research, pages 7167–7204. PMLR, 23–29 Jul 2023. https://proceedings.mlr.press/ v202/daulton23a.html.

Samuel Daulton, Maximilian Balandat, and Eytan Bakshy. Parallel bayesian optimization of multiple noisy objectives with expected hypervolume improvement. CoRR, abs/2105.08195, 2021. https://arxiv.org/abs/2105.08195.

Soham De, Samuel L. Smith, Anushan Fernando, Aleksandar Botev, George Cristian-Muraru, Albert Gu, Ruba Haroun, Leonard Berrada, Yutian Chen, Srivatsan Srinivasan, Guillaume Desjardins, Arnaud Doucet, David Budden, Yee Whye Teh, Razvan Pascanu, Nando De Freitas, and Caglar Gulcehre. Griffin: Mixing gated linear recurrences with local attention for efficient language models, 2024. https://arxiv.org/abs/2402.19427.

David Eriksson, Pierce I-Jen Chuang, Samuel Daulton, Peng Xia, Akshat Shrivastava, Arun Babu, Shicong Zhao, Ahmed A Aly, Ganesh Venkatesh, and Maximilian Balandat. Latency-aware neural architecture search with multi-objective bayesian optimization. In 8th ICML Workshop on Automated Machine Learning (AutoML), 2021. https://openreview.net/forum?id=0ciyfd4SvbI.

Igor Fedorov, Ramon Matas, Hokchhay Tann, Chuteng Zhou, Matthew Mattina, and Paul Whatmough. Udc: Unified dnas for compressible tinyml models for neural processing units. Advances in Neural Information Processing Systems, 35:18456–18471, 2022.

Igor Fedorov, Kate Plawiak, Lemeng Wu, Tarek Elgamal, Naveen Suda, Eric Smith, Hongyuan Zhan, Jianfeng Chi, Yuriy Hulovatyy, Kimish Patel, Zechun Liu, Changsheng Zhao, Yangyang Shi, Tijmen Blankevoort, Mahesh Pasupuleti, Bilge Soran, Zacharie Delpierre Coudert, Rachad Alao, Raghuraman Krishnamoorthi, and Vikas Chandra. Llama guard 3-1b-int4: Compact and efficient safeguard for human-ai conversations, 2024. https://arxiv.org/abs/2411.17713.

Peter I Frazier. A tutorial on bayesian optimization. arXiv preprint arXiv:1807.02811, 2018.

9



Yonggan Fu, Xin Dong, Shizhe Diao, Matthijs Van keirsbilck, Hanrong Ye, Wonmin Byeon, Yashaswi Karnati, Lucas Liebenwein, Maksim Khadkevich, Alexander Keller, Jan Kautz, Yingyan Celine Lin, and Pavlo Molchanov. Nemotron-flash: Towards latency-optimal hybrid small language models. In The Thirty-ninth Annual Conference on Neural Information Processing Systems, 2025. https://openreview.net/forum?id=KTDAbnFsQj.

Leo Gao, Jonathan Tow, Baber Abbasi, Stella Biderman, Sid Black, Anthony DiPofi, Charles Foster, Laurence Golding, Jeffrey Hsu, Alain Le Noac’h, Haonan Li, Kyle McDonell, Niklas Muennighoff, Chris Ociepa, Jason Phang, Laria Reynolds, Hailey Schoelkopf, Aviya Skowron, Lintang Sutawika, Eric Tang, Anish Thite, Ben Wang, Kevin Wang, and Andy Zou. A framework for few-shot language model evaluation, 12 2023. https://zenodo.org/records/10256836.

Paolo Glorioso, Quentin Anthony, Yury Tokpanov, James Whittington, Jonathan Pilault, Adam Ibrahim, and Beren Millidge. Zamba: A compact 7b ssm hybrid model, 2024. https://arxiv.org/abs/2405.16712.

Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, Amy Yang, Angela Fan, Anirudh Goyal, Anthony Hartshorn, Aobo Yang, Archi Mitra, Archie Sravankumar, Artem Korenev, Arthur Hinsvark, Arun Rao, Aston Zhang, Aurelien Rodriguez, Austen Gregerson, Ava Spataru, Baptiste Roziere, Bethany Biron, Binh Tang, Bobbie Chern, Charlotte Caucheteux, Chaya Nayak, Chloe Bi, Chris Marra, Chris McConnell, Christian Keller, Christophe Touret, Chunyang Wu, Corinne Wong, Cristian Canton Ferrer, Cyrus Nikolaidis, Damien Allonsius, Daniel Song, Danielle Pintz, Danny Livshits, Danny Wyatt, David Esiobu, Dhruv Choudhary, Dhruv Mahajan, Diego Garcia-Olano, Diego Perino, Dieuwke Hupkes, Egor Lakomkin, Ehab AlBadawy, Elina Lobanova, Emily Dinan, Eric Michael Smith, Filip Radenovic, Francisco Guzmán, Frank Zhang, Gabriel Synnaeve, Gabrielle Lee, Georgia Lewis Anderson, Govind Thattai, Graeme Nail, Gregoire Mialon, Guan Pang, Guillem Cucurell, Hailey Nguyen, Hannah Korevaar, Hu Xu, Hugo Touvron, Iliyan Zarov, Imanol Arrieta Ibarra, Isabel Kloumann, Ishan Misra, Ivan Evtimov, Jack Zhang, Jade Copet, Jaewon Lee, Jan Geffert, Jana Vranes, Jason Park, Jay Mahadeokar, Jeet Shah, Jelmer van der Linde, Jennifer Billock, Jenny Hong, Jenya Lee, Jeremy Fu, Jianfeng Chi, Jianyu Huang, Jiawen Liu, Jie Wang, Jiecao Yu, Joanna Bitton, Joe Spisak, Jongsoo Park, Joseph Rocca, Joshua Johnstun, Joshua Saxe, Junteng Jia, Kalyan Vasuden Alwala, Karthik Prasad, Kartikeya Upasani, Kate Plawiak, Ke Li, Kenneth Heafield, Kevin Stone, Khalid El-Arini, Krithika Iyer, Kshitiz Malik, Kuenley Chiu, Kunal Bhalla, Kushal Lakhotia, Lauren Rantala-Yeary, Laurens van der Maaten, Lawrence Chen, Liang Tan, Liz Jenkins, Louis Martin, Lovish Madaan, Lubo Malo, Lukas Blecher, Lukas Landzaat, Luke de Oliveira, Madeline Muzzi, Mahesh Pasupuleti, Mannat Singh, Manohar Paluri, Marcin Kardas, Maria Tsimpoukelli, Mathew Oldham, Mathieu Rita, Maya Pavlova, Melanie Kambadur, Mike Lewis, Min Si, Mitesh Kumar Singh, Mona Hassan, Naman Goyal, Narjes Torabi, Nikolay Bashlykov, Nikolay Bogoychev, Niladri Chatterji, Ning Zhang, Olivier Duchenne, Onur Çelebi, Patrick Alrassy, Pengchuan Zhang, Pengwei Li, Petar Vasic, Peter Weng, Prajjwal Bhargava, Pratik Dubal, Praveen Krishnan, Punit Singh Koura, Puxin Xu, Qing He, Qingxiao Dong, Ragavan Srinivasan, Raj Ganapathy, Ramon Calderer, Ricardo Silveira Cabral, Robert Stojnic, Roberta Raileanu, Rohan Maheswari, Rohit Girdhar, Rohit Patel, Romain Sauvestre, Ronnie Polidoro, Roshan Sumbaly, Ross Taylor, Ruan Silva, Rui Hou, Rui Wang, Saghar Hosseini, Sahana Chennabasappa, Sanjay Singh, Sean Bell, Seohyun Sonia Kim, Sergey Edunov, Shaoliang Nie, Sharan Narang, Sharath Raparthy, Sheng Shen, Shengye Wan, Shruti Bhosale, Shun Zhang, Simon Vandenhende, Soumya Batra, Spencer Whitman, Sten Sootla, Stephane Collot, Suchin Gururangan, Sydney Borodinsky, Tamar Herman, Tara Fowler, Tarek Sheasha, Thomas Georgiou, Thomas Scialom, Tobias Speckbacher, Todor Mihaylov, Tong Xiao, Ujjwal Karn, Vedanuj Goswami, Vibhor Gupta, Vignesh Ramanathan, Viktor Kerkez, Vincent Gonguet, Virginie Do, Vish Vogeti, Vítor Albiero, Vladan Petrovic, Weiwei Chu, Wenhan Xiong, Wenyin Fu, Whitney Meers, Xavier Martinet, Xiaodong Wang, Xiaofang Wang, Xiaoqing Ellen Tan, Xide Xia, Xinfeng Xie, Xuchao Jia, Xuewei Wang, Yaelle Goldschlag, Yashesh Gaur, Yasmine Babaei, Yi Wen, Yiwen Song, Yuchen Zhang, Yue Li, Yuning Mao, Zacharie Delpierre Coudert, Zheng Yan, Zhengxing Chen, Zoe Papakipos, Aaditya Singh, Aayushi Srivastava, Abha Jain, Adam Kelsey, Adam Shajnfeld, Adithya Gangidi, Adolfo Victoria, Ahuva Goldstand, Ajay Menon, Ajay Sharma, Alex Boesenberg, Alexei Baevski, Allie Feinstein, Amanda Kallet, Amit Sangani, Amos Teo, Anam Yunus, Andrei Lupu, Andres Alvarado, Andrew Caples, Andrew Gu, Andrew Ho, Andrew Poulton, Andrew Ryan, Ankit Ramchandani, Annie Dong, Annie Franco, Anuj Goyal, Aparajita Saraf, Arkabandhu Chowdhury, Ashley Gabriel, Ashwin Bharambe, Assaf Eisenman, Azadeh Yazdan, Beau James, Ben Maurer, Benjamin Leonhardi, Bernie Huang, Beth Loyd, Beto De Paola, Bhargavi Paranjape, Bing Liu, Bo Wu, Boyu Ni, Braden Hancock, Bram Wasti, Brandon Spence, Brani Stojkovic, Brian Gamido, Britt Montalvo, Carl Parker, Carly Burton, Catalina Mejia, Ce Liu, Changhan Wang, Changkyu Kim, Chao Zhou, Chester Hu, Ching-Hsiang Chu, Chris Cai, Chris Tindal, Christoph Feichtenhofer, Cynthia Gao, Damon Civin, Dana Beaty, Daniel Kreymer, Daniel Li, David Adkins, David Xu, Davide Testuggine, Delia David, Devi Parikh, Diana Liskovich, Didem Foss, Dingkang Wang, Duc Le, Dustin Holland, Edward Dowling, Eissa Jamil, Elaine Montgomery, Eleonora Presani, Emily Hahn, Emily Wood, Eric-Tuan Le, Erik Brinkman, Esteban Arcaute, Evan Dunbar, Evan Smothers, Fei Sun, Felix Kreuk, Feng Tian, Filippos Kokkinos, Firat Ozgenel, Francesco Caggioni, Frank Kanayet, Frank Seide, Gabriela Medina Florez, Gabriella Schwarz, Gada Badeer, Georgia Swee, Gil Halpern, Grant Herman, Grigory Sizov, Guangyi, Zhang, Guna Lakshminarayanan, Hakan Inan, Hamid Shojanazeri, Han Zou, Hannah Wang, Hanwen Zha, Haroun Habeeb, Harrison Rudolph, Helen Suk, Henry Aspegren, Hunter Goldman, Hongyuan Zhan, Ibrahim Damlaj, Igor Molybog, Igor Tufanov, Ilias Leontiadis, Irina-Elena Veliche, Itai Gat, Jake Weissman, James Geboski, James Kohli, Janice Lam, Japhet Asher, Jean-Baptiste Gaya, Jeff Marcus, Jeff Tang, Jennifer Chan, Jenny Zhen, Jeremy Reizenstein, Jeremy Teboul, Jessica Zhong, Jian Jin, Jingyi Yang, Joe Cummings, Jon Carvill, Jon Shepard, Jonathan McPhie, Jonathan Torres, Josh Ginsburg, Junjie Wang, Kai Wu, Kam Hou U, Karan Saxena, Kartikay Khandelwal, Katayoun Zand, Kathy Matosich, Kaushik

10



Veeraraghavan, Kelly Michelena, Keqian Li, Kiran Jagadeesh, Kun Huang, Kunal Chawla, Kyle Huang, Lailin Chen, Lakshya Garg, Lavender A, Leandro Silva, Lee Bell, Lei Zhang, Liangpeng Guo, Licheng Yu, Liron Moshkovich, Luca Wehrstedt, Madian Khabsa, Manav Avalani, Manish Bhatt, Martynas Mankus, Matan Hasson, Matthew Lennie, Matthias Reso, Maxim Groshev, Maxim Naumov, Maya Lathi, Meghan Keneally, Miao Liu, Michael L. Seltzer, Michal Valko, Michelle Restrepo, Mihir Patel, Mik Vyatskov, Mikayel Samvelyan, Mike Clark, Mike Macey, Mike Wang, Miquel Jubert Hermoso, Mo Metanat, Mohammad Rastegari, Munish Bansal, Nandhini Santhanam, Natascha Parks, Natasha White, Navyata Bawa, Nayan Singhal, Nick Egebo, Nicolas Usunier, Nikhil Mehta, Nikolay Pavlovich Laptev, Ning Dong, Norman Cheng, Oleg Chernoguz, Olivia Hart, Omkar Salpekar, Ozlem Kalinli, Parkin Kent, Parth Parekh, Paul Saab, Pavan Balaji, Pedro Rittner, Philip Bontrager, Pierre Roux, Piotr Dollar, Polina Zvyagina, Prashant Ratanchandani, Pritish Yuvraj, Qian Liang, Rachad Alao, Rachel Rodriguez, Rafi Ayub, Raghotham Murthy, Raghu Nayani, Rahul Mitra, Rangaprabhu Parthasarathy, Raymond Li, Rebekkah Hogan, Robin Battey, Rocky Wang, Russ Howes, Ruty Rinott, Sachin Mehta, Sachin Siby, Sai Jayesh Bondu, Samyak Datta, Sara Chugh, Sara Hunt, Sargun Dhillon, Sasha Sidorov, Satadru Pan, Saurabh Mahajan, Saurabh Verma, Seiji Yamamoto, Sharadh Ramaswamy, Shaun Lindsay, Shaun Lindsay, Sheng Feng, Shenghao Lin, Shengxin Cindy Zha, Shishir Patil, Shiva Shankar, Shuqiang Zhang, Shuqiang Zhang, Sinong Wang, Sneha Agarwal, Soji Sajuyigbe, Soumith Chintala, Stephanie Max, Stephen Chen, Steve Kehoe, Steve Satterfield, Sudarshan Govindaprasad, Sumit Gupta, Summer Deng, Sungmin Cho, Sunny Virk, Suraj Subramanian, Sy Choudhury, Sydney Goldman, Tal Remez, Tamar Glaser, Tamara Best, Thilo Koehler, Thomas Robinson, Tianhe Li, Tianjun Zhang, Tim Matthews, Timothy Chou, Tzook Shaked, Varun Vontimitta, Victoria Ajayi, Victoria Montanez, Vijai Mohan, Vinay Satish Kumar, Vishal Mangla, Vlad Ionescu, Vlad Poenaru, Vlad Tiberiu Mihailescu, Vladimir Ivanov, Wei Li, Wenchen Wang, Wenwen Jiang, Wes Bouaziz, Will Constable, Xiaocheng Tang, Xiaojian Wu, Xiaolan Wang, Xilun Wu, Xinbo Gao, Yaniv Kleinman, Yanjun Chen, Ye Hu, Ye Jia, Ye Qi, Yenda Li, Yilin Zhang, Ying Zhang, Yossi Adi, Youngjin Nam, Yu, Wang, Yu Zhao, Yuchen Hao, Yundi Qian, Yunlu Li, Yuzi He, Zach Rait, Zachary DeVito, Zef Rosnbrick, Zhaoduo Wen, Zhenyu Yang, Zhiwei Zhao, and Zhiyu Ma. The llama 3 herd of models, 2024. https://arxiv.org/abs/2407.21783.

Andrey Gromov, Kushal Tirumala, Hassan Shapourian, Paolo Glorioso, and Daniel A Roberts. The unreasonable ineffectiveness of the deeper layers. arXiv preprint arXiv:2403.17887, 2024.

Yuxian Gu, Qinghao Hu, Haocheng Xi, Junyu Chen, Shang Yang, Song Han, and Han Cai. Jet-nemotron: Efficient language model with post neural architecture search. In The Thirty-ninth Annual Conference on Neural Information Processing Systems, 2025. https://openreview.net/forum?id=WZQXaTNYEB.

Alexander Heinecke, Evangelos Georganas, Kunal Banerjee, Dhiraj Kalamkar, Narayanan Sundaram, Anand Venkat, Greg Henry, and Hans Pabst. Understanding the performance of small convolution operations for cnn on intel architecture. In Poster in the International Conference for High Performance Computing, Networking, Storage, and Analysis, 2017.

Patrick Huber, Ernie Chang, Wei Wen, Igor Fedorov, Tarek Elgamal, Hanxian Huang, Naveen Suda, Chinnadhurai Sankar, Vish Vogeti, Yanghan Wang, Alex Gladkov, Kai Sheng Tai, Abdelrahman Elogeel, Tarek Hefny, Vikas Chandra, Ahmed Aly, Anuj Kumar, Raghuraman Krishnamoorthi, and Adithya Sagar. Mobilellm-pro technical report, 2025. https://arxiv.org/abs/2511.06719.

Mandar Joshi, Eunsol Choi, Daniel Weld, and Luke Zettlemoyer. TriviaQA: A large scale distantly supervised challenge dataset for reading comprehension. In Regina Barzilay and Min-Yen Kan, editors, Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 1601–1611, Vancouver, Canada, July 2017. Association for Computational Linguistics. doi: 10.18653/v1/P17-1147. https://aclanthology.org/P17-1147/.

M. G. Kendall. A new measure of rank correlation. Biometrika, 30(1/2):81–93, 1938. ISSN 00063444. http://www.jstor.org/ stable/2332226.

Kaeun Kim, Ghazal Shams, and Kawon Kim. From seconds to sentiments: differential effects of chatbot response latency on customer evaluations. International Journal of Human–Computer Interaction, 42(1):597–612, 2026.

Aditya Kusupati, Gantavya Bhatt, Aniket Rege, Matthew Wallingford, Aditya Sinha, Vivek Ramanujan, William Howard-Snyder, Kaifeng Chen, Sham Kakade, Prateek Jain, et al. Matryoshka representation learning. Advances in Neural Information Processing Systems, 35:30233–30249, 2022.

Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur Parikh, Chris Alberti, Danielle Epstein, Illia Polosukhin, Jacob Devlin, Kenton Lee, Kristina Toutanova, Llion Jones, Matthew Kelcey, Ming-Wei Chang, Andrew M. Dai, Jakob Uszkoreit, Quoc Le, and Slav Petrov. Natural questions: A benchmark for question answering research. Transactions of the Association for Computational Linguistics, 7:452–466, 2019. doi: 10.1162/tacl_a_00276. https://aclanthology.org/ Q19-1026/.

Barak Lenz, Opher Lieber, Alan Arazi, Amir Bergman, Avshalom Manevich, Barak Peleg, Ben Aviram, Chen Almagor, Clara Fridman, Dan Padnos, Daniel Gissin, Daniel Jannai, Dor Muhlgay, Dor Zimberg, Edden M. Gerber, Elad Dolev, Eran Krakovsky, Erez Safahi, Erez Schwartz, Gal Cohen, Gal Shachaf, Haim Rozenblum, Hofit Bata, Ido Blass, Inbal Magar, Itay Dalmedigos, Jhonathan Osin, Julie Fadlon, Maria Rozman, Matan Danos, Michael Gokhman, Mor Zusman, Naama Gidron, Nir Ratner, Noam Gat, Noam Rozen, Oded Fried, Ohad Leshno, Omer Antverg, Omri Abend, Or Dagan, Orit Cohavi, Raz Alon, Ro’i Belson, Roi

11



Cohen, Rom Gilad, Roman Glozman, Shahar Lev, Shai Shalev-Shwartz, Shaked Haim Meirom, Tal Delbari, Tal Ness, Tomer Asida, Tom Ben Gal, Tom Braude, Uriya Pumerantz, Josh Cohen, Yonatan Belinkov, Yuval Globerson, Yuval Peleg Levy, and Yoav Shoham. Jamba: Hybrid transformer-mamba language models. In The Thirteenth International Conference on Learning Representations, 2025. https://openreview.net/forum?id=JFPaD7lpBD.

Zechun Liu, Changsheng Zhao, Forrest Iandola, Chen Lai, Yuandong Tian, Igor Fedorov, Yunyang Xiong, Ernie Chang, Yangyang Shi, Raghuraman Krishnamoorthi, et al. Mobilellm: Optimizing sub-billion parameter language models for on-device use cases. arXiv preprint arXiv:2402.14905, 2024.

Jakob Nielsen. Usability engineering. Morgan Kaufmann, 1994.

Miles Olson, Elizabeth Santorella, Louis C. Tiao, Sait Cakmak, David Eriksson, Mia Garrard, Sam Daulton, Maximilian Balandat, Eytan Bakshy, Elena Kashtelyan, Zhiyuan Jerry Lin, Sebastian Ament, Bernard Beckerman, Eric Onofrey, Paschal Igusti, Cristian Lara, Benjamin Letham, Cesar Cardoso, Shiyun Sunny Shen, Andy Chenyuan Lin, and Matthew Grange. Ax: A platform for adaptive experimentation. In AutoML 2025 ABCD Track, 2025. https://openreview.net/forum?id=U1f6wHtG1g.

Jonathan Pilault, Mahan Fathi, Orhan Firat, Christopher Pal, Pierre-Luc Bacon, and Ross Goroshin. Block-state transformers. In Thirty-seventh Conference on Neural Information Processing Systems, 2023. https://openreview.net/forum?id=XRTxIBs2eu.

Liliang Ren, Yang Liu, Yadong Lu, yelong shen, Chen Liang, and Weizhu Chen. Samba: Simple hybrid state space models for efficient unlimited context language modeling. In The Thirteenth International Conference on Learning Representations, 2025. https://openreview.net/forum?id=bIlnpVM4bc.

Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin Choi. Winogrande: an adversarial winograd schema challenge at scale. Commun. ACM, 64(9):99–106, August 2021. ISSN 0001-0782. doi: 10.1145/3474381. https://doi.org/10.1145/ 3474381.

Maarten Sap, Hannah Rashkin, Derek Chen, Ronan Le Bras, and Yejin Choi. Social IQa: Commonsense reasoning about social interactions. In Kentaro Inui, Jing Jiang, Vincent Ng, and Xiaojun Wan, editors, Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), pages 4463–4473, Hong Kong, China, November 2019. Association for Computational Linguistics. doi: 10.18653/v1/D19-1454. https://aclanthology.org/D19-1454/.

Gemma Team, Aishwarya Kamath, Johan Ferret, Shreya Pathak, Nino Vieillard, Ramona Merhej, Sarah Perrin, Tatiana Matejovicova, Alexandre Ramé, Morgane Rivière, Louis Rouillard, Thomas Mesnard, Geoffrey Cideron, Jean bastien Grill, Sabela Ramos, Edouard Yvinec, Michelle Casbon, Etienne Pot, Ivo Penchev, Gaël Liu, Francesco Visin, Kathleen Kenealy, Lucas Beyer, Xiaohai Zhai, Anton Tsitsulin, Robert Busa-Fekete, Alex Feng, Noveen Sachdeva, Benjamin Coleman, Yi Gao, Basil Mustafa, Iain Barr, Emilio Parisotto, David Tian, Matan Eyal, Colin Cherry, Jan-Thorsten Peter, Danila Sinopalnikov, Surya Bhupatiraju, Rishabh Agarwal, Mehran Kazemi, Dan Malkin, Ravin Kumar, David Vilar, Idan Brusilovsky, Jiaming Luo, Andreas Steiner, Abe Friesen, Abhanshu Sharma, Abheesht Sharma, Adi Mayrav Gilady, Adrian Goedeckemeyer, Alaa Saade, Alex Feng, Alexander Kolesnikov, Alexei Bendebury, Alvin Abdagic, Amit Vadi, András György, André Susano Pinto, Anil Das, Ankur Bapna, Antoine Miech, Antoine Yang, Antonia Paterson, Ashish Shenoy, Ayan Chakrabarti, Bilal Piot, Bo Wu, Bobak Shahriari, Bryce Petrini, Charlie Chen, Charline Le Lan, Christopher A. Choquette-Choo, CJ Carey, Cormac Brick, Daniel Deutsch, Danielle Eisenbud, Dee Cattle, Derek Cheng, Dimitris Paparas, Divyashree Shivakumar Sreepathihalli, Doug Reid, Dustin Tran, Dustin Zelle, Eric Noland, Erwin Huizenga, Eugene Kharitonov, Frederick Liu, Gagik Amirkhanyan, Glenn Cameron, Hadi Hashemi, Hanna Klimczak-Pluci´nska, Harman Singh, Harsh Mehta, Harshal Tushar Lehri, Hussein Hazimeh, Ian Ballantyne, Idan Szpektor, Ivan Nardini, Jean Pouget-Abadie, Jetha Chan, Joe Stanton, John Wieting, Jonathan Lai, Jordi Orbay, Joseph Fernandez, Josh Newlan, Ju yeong Ji, Jyotinder Singh, Kat Black, Kathy Yu, Kevin Hui, Kiran Vodrahalli, Klaus Greff, Linhai Qiu, Marcella Valentine, Marina Coelho, Marvin Ritter, Matt Hoffman, Matthew Watson, Mayank Chaturvedi, Michael Moynihan, Min Ma, Nabila Babar, Natasha Noy, Nathan Byrd, Nick Roy, Nikola Momchev, Nilay Chauhan, Noveen Sachdeva, Oskar Bunyan, Pankil Botarda, Paul Caron, Paul Kishan Rubenstein, Phil Culliton, Philipp Schmid, Pier Giuseppe Sessa, Pingmei Xu, Piotr Stanczyk, Pouya Tafti, Rakesh Shivanna, Renjie Wu, Renke Pan, Reza Rokni, Rob Willoughby, Rohith Vallu, Ryan Mullins, Sammy Jerome, Sara Smoot, Sertan Girgin, Shariq Iqbal, Shashir Reddy, Shruti Sheth, Siim Põder, Sijal Bhatnagar, Sindhu Raghuram Panyam, Sivan Eiger, Susan Zhang, Tianqi Liu, Trevor Yacovone, Tyler Liechty, Uday Kalra, Utku Evci, Vedant Misra, Vincent Roseberry, Vlad Feinberg, Vlad Kolesnikov, Woohyun Han, Woosuk Kwon, Xi Chen, Yinlam Chow, Yuvein Zhu, Zichuan Wei, Zoltan Egyed, Victor Cotruta, Minh Giang, Phoebe Kirk, Anand Rao, Kat Black, Nabila Babar, Jessica Lo, Erica Moreira, Luiz Gustavo Martins, Omar Sanseviero, Lucas Gonzalez, Zach Gleicher, Tris Warkentin, Vahab Mirrokni, Evan Senter, Eli Collins, Joelle Barral, Zoubin Ghahramani, Raia Hadsell, Yossi Matias, D. Sculley, Slav Petrov, Noah Fiedel, Noam Shazeer, Oriol Vinyals, Jeff Dean, Demis Hassabis, Koray Kavukcuoglu, Clement Farabet, Elena Buchatskaya, Jean-Baptiste Alayrac, Rohan Anil, Dmitry, Lepikhin, Sebastian Borgeaud, Olivier Bachem, Armand Joulin, Alek Andreev, Cassidy Hardin, Robert Dadashi, and Léonard Hussenot. Gemma 3 technical report, 2025. https://arxiv.org/abs/2503.19786.

An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao, Chengen Huang, Chenxu Lv, Chujie Zheng, Dayiheng Liu, Fan Zhou, Fei Huang, Feng Hu, Hao Ge, Haoran Wei, Huan Lin, Jialong Tang, Jian Yang, Jianhong

12



Tu, Jianwei Zhang, Jianxin Yang, Jiaxi Yang, Jing Zhou, Jingren Zhou, Junyang Lin, Kai Dang, Keqin Bao, Kexin Yang, Le Yu, Lianghao Deng, Mei Li, Mingfeng Xue, Mingze Li, Pei Zhang, Peng Wang, Qin Zhu, Rui Men, Ruize Gao, Shixuan Liu, Shuang Luo, Tianhao Li, Tianyi Tang, Wenbiao Yin, Xingzhang Ren, Xinyu Wang, Xinyu Zhang, Xuancheng Ren, Yang Fan, Yang Su, Yichang Zhang, Yinger Zhang, Yu Wan, Yuqiong Liu, Zekun Wang, Zeyu Cui, Zhenru Zhang, Zhipeng Zhou, and Zihan Qiu. Qwen3 technical report, 2025a. https://arxiv.org/abs/2505.09388.

Mingyu Yang, Mehdi Rezagholizadeh, Guihong Li, Vikram Appia, and Emad Barsoum. Zebra-llama: Towards extremely efficient hybrid models. In The Thirty-ninth Annual Conference on Neural Information Processing Systems, 2025b. https://openreview. net/forum?id=l42UGsdrNn.

Songlin Yang, Jan Kautz, and Ali Hatamizadeh. Gated delta networks: Improving mamba2 with delta rule. In The Thirteenth International Conference on Learning Representations, 2025c. https://openreview.net/forum?id=r8H7xhYPwz.

Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi. HellaSwag: Can a machine really finish your sentence? In Anna Korhonen, David Traum, and Lluís Màrquez, editors, Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics, pages 4791–4800, Florence, Italy, July 2019. Association for Computational Linguistics. doi: 10.18653/v1/P19-1472. https://aclanthology.org/P19-1472/.

13
