# GLM-5.3-Flash：前沿智能，Flash 级成本

2026-08-26 · 研究

我们推出 GLM-5.3-Flash，它是 GLM-5 系列中首个原生多模态模型。总参数 320B，激活参数仅 18B，在各项基准与真实工作负载上超过 GLM-5.2，价格只有十分之一，同时在编程与 agentic 基准上接近 Claude Opus 4.8。

GLM-5.3-Flash 相对 GLM-5 做了若干架构改进。我们首次引入结合稀疏注意力与线性注意力的混合架构，大幅降低长上下文的服务成本，同时保持精确的长上下文能力。它还采用了流形约束超连接（Manifold-Constrained Hyper-Connections，mHC）来进一步提升扩展效率。配合我们最新的 30T token 多模态预训练语料，这些改动让 GLM-5.3-Flash 用更少算力产出更多智能。

发布前，我们以 `ox-alpha` 的匿名身份在 OpenCode 与 OpenRouter 上测试 GLM-5.3-Flash 以收集用户反馈。它很快成为当周最热的模型——而这些流量全部跑在国产 AI 芯片上。

![ox-alpha（GLM-5.3-Flash 匿名测试版）登顶 OpenRouter 用量榜，标题为「ox-alpha is the #1 model on OpenRouter」](articles/a53/images/a53-001.png)

![OpenCode 模型用量榜（Top Models. Usage of models across OpenCode.），ox-alpha 以 43T token 居首](articles/a53/images/a53-002.png)

## Flash 成本下的竞争力

GLM-5.3-Flash 把 Artificial Analysis Intelligence Index v4.1.1 的帕累托前沿往前推：得分 57，单个任务成本仅 $0.045（折扣价）——这样的智能水平过去大概要花 10 倍的成本才能拿到。这使它成为大量工作负载极具竞争力的默认选择。

![Artificial Analysis Intelligence Index v4.1.1 的成本-智能前沿](articles/a53/images/a53-003.png)

在六项编程与 agentic 基准上，GLM-5.3-Flash 稳定超过 GLM-5.2，且常常大幅领先——DeepSWE v1.1 上 63.4 对 46.2，AutomationBench 上 48.8 对 26.2——整体上接近 Claude Opus 4.8。

![六项编程与 Agentic 基准对比](articles/a53/images/a53-004.png)

在我们自研的编程评测上也是如此：在 Z.ai Code Bench v1.0（在 Claude Code 2.1.207 中运行）上，GLM-5.3-Flash 在每个 effort 档位都明显超过 GLM-5.2，在最大 effort 下几乎追平 Claude Opus 4.8（29.0 对 29.5）。

![Z.ai Code Bench v1.0 各 effort 档位对比](articles/a53/images/a53-005.png)

## 为极致效率而设计的架构

![GLM-5.3-Flash 架构示意](articles/a53/images/a53-006.png)

与 GLM-4.5 系列相比，GLM-5.3-Flash 是专门为超低成本推理设计的。总参数量相近（320B 对 355B），但激活参数（18B 对 32B）和层数（45 对 92）都几乎减半。

为了把长上下文场景下的注意力开销压到最低，我们采用结合线性注意力与稀疏注意力的混合架构。线性注意力通过状态建模捕捉局部依赖，稀疏注意力通过轻量索引器检索相关的全局上下文。为了进一步降低 1M token 上下文长度下索引器的延迟与内存开销，我们引入 IndexPool，通过加权池化把四个索引器键向量压缩成一个。

为说明架构的效率，我们把 GLM-5.3-Flash 的单 token 计算量与 KV cache 大小同 GLM-5.3 以及另外两个近期开源模型 DeepSeek-V4-Flash、Kimi-K3 作对比。为在不同规模间公平比较，我们计算每个头每层的注意力计算量以及每层的平均 KV cache 大小（BF16）。与 GLM-5.3 相比，GLM-5.3-Flash 的注意力计算量与 KV cache 大小分别降低 3.0 倍与 4.4 倍。GLM-5.3-Flash 的注意力计算量在所有对比模型中最低。KV cache 大小仍略大于 Kimi-K3 与 DeepSeek-V4-Flash，还有改进空间。

整体架构改进加上优化后的预训练语料，让 GLM-5.3-Flash 用更少算力产出更多智能。下表给出 GLM-5.3-Flash 基座模型的评测结果，与我们此前的基座模型及 DeepSeek-V4-Flash-Base 对比。结果显示 GLM-5.3-Flash-Base 整体优于 GLM-4.5-Base，并在多数基准上与 GLM-5-Base 保持竞争力。

| 基准 | GLM-4.5-Base | GLM-5-Base | DeepSeek-V4-Flash-Base | GLM-5.3-Flash-Base |
| --- | --- | --- | --- | --- |
| 激活参数 | 32B | 40B | 13B | 18B |
| 总参数 | 355B | 744B | 284B | 320B |
| MMLU | 86.1 | 88.3 | 88.5 | 88.1 |
| BBH | 86.2 | 87.4 | 84.9 | 86.6 |
| HellaSwag | 87.1 | 88.1 | 85.3 | 87.1 |
| LiveCodeBench-Base | 28.1 | 34.4 | 29.9 | 37.6 |
| SimpleQA | 30.0 | 36.0 | 31.2 | 33.5 |

（DeepSeek-V4-Flash-Base 的结果用我们内部评测框架得到，以消除实现差异）

## 编程回路中的视觉智能

视觉编程不只是处理图像。它扩展了编程能触达的边界。对于前端开发、游戏开发、3D 仿真这类任务，最终产出不只是代码，而是一个界面、一次交互，或一个由用户亲身体验的世界。许多失败只有在渲染、交互或试玩中才浮现。CUA 进一步把编程从可编程系统扩展到可见、可交互的环境。因此视觉需要原生地融入模型，让它自己决定何时观察，并用视觉反馈指导后续动作。

我们为视觉编程开发了数据合成管线，重点在自我视觉判断与测试时改进。由此产生的轨迹要求模型与环境交互、检查自己的产出并迭代改进。对前端编程，我们还探索了带环境反馈的强化学习，并通过基于真实用户流程的 agent 式验证来强化 GUI 判断。这把验证从功能正确性扩展到渲染与交互后的成品。

**代码让模型构建和改变世界。视觉让它进入人们看得到、用得着的世界。**

![带布局问题的初始版本（Initial Version with Layout Issues）](articles/a53/images/a53-007.jpg)

*Initial Version with Layout Issues*

![视觉自校验后的版本（After Visual Self-Verification）](articles/a53/images/a53-008.jpg)

*After Visual Self-Verification*

## 不止于编程——工作中的伙伴

编程能力是智能知识工作的重要基础，而视觉智能把这些能力扩展到更广的专业任务上。相当一部分专业活动涉及解读异构的视觉与结构化信息，包括文档、表格、演示文稿、仪表盘、界面和会议材料。

视觉智能让模型能对文本、视觉与结构上下文做联合推理，从而把能力扩展到以代码为中心的环境之外。用户不必再把工作环境显式翻译成文字指令，模型可以直接解读与任务相关的产物并识别相关信息。它还能对照视觉上下文与预期结果评估自己的输出，从而更有效地自我验证与改进——包括对呈现质量和美感的判断更强。

这些能力在下面的专业工作流示例中尤为明显。

（示例区标题：Eight Planets of the Solar System；2026 Hospitality Responsibility Report）

## 在国产 AI 芯片上大规模服务

过去一周，我们在一套大规模国产 AI 芯片集群上服务 GLM-5.3-Flash，配有高带宽互连和针对底层硬件优化的服务栈。

为克服单颗芯片算力与内存容量相对有限的问题，我们在 SGLang 之上为这套架构构建了专用推理引擎。值得一提的是，这项工作得到了我们基于 GLM-5.3 的基础设施 agent 的加速——它协助工程师开发和优化 kernel、诊断性能瓶颈、改进服务栈，形成一个反馈环：模型帮助优化服务这个模型自身的系统。

这些芯片主要受限于内存容量与带宽，在支持高达一百万 token 的上下文长度时尤为明显。这需要激进的内存优化，包括针对底层架构定制的「以计算换带宽」和「以通信换带宽」技术。我们的服务栈组合了面向线性注意力与 LM head 的节点内张量并行、ReplaySSM、W8A8 量化、INT8/FP8/BF16 混合 cache 量化，以及 Layer Split。

在集群规模上，我们的生产级 EPD（Encode–Prefill–Decode）分离架构把多模态编码、提示词预填充和逐 token 解码分到独立调度、独立扩展的 worker 池里，从而在数万颗国产加速器上高效可靠地服务。

与同一硬件上的初始基线相比，我们端到端服务性能提升 3 倍，硬件效率与单 token 成本达到与主流 NVIDIA GPU 相当的水平。这说明国产芯片能够经济高效地支撑前沿模型的大规模推理。

## 结论

GLM-5.3-Flash 说明前沿智能不必以「前沿」的价格换来。这不是任何单一技巧的结果，而是三层共同作用：一个用更少算力给出更强能力的架构、更丰富的多模态预训练语料，以及和推理硬件协同设计的基础设施。我们正在把这一配方放大到更大的模型——GLM-5.3-Flash 推动了性价比前沿，而构建它的经验已经在塑造我们的下一代前沿模型。

## 开始使用 GLM-5.3-Flash

我们已向所有 GLM Coding Plan 用户开放 GLM-5.3-Flash。GLM-5.3-Flash 给你 **3 倍** 于 GLM-5.3 的可用额度。在 [z.ai/subscribe](https://z.ai/subscribe) 试用 **GLM-5.3-Flash**。

在 [ZCode](https://zcode.z.ai/) 中结合 **Browser Use** 与 **Computer Use** 释放 GLM-5.3-Flash 的多模态能力：agent 点击浏览网页并做视觉验证，也能操作你的桌面应用。

GLM-5.3-Flash 的模型权重已在 [HuggingFace](https://huggingface.co/zai-org/GLM-5.3-Flash) 公开。本地部署方面，GLM-5.3-Flash 目前支持 SGLang、vLLM 与 TokenSpeed 等推理框架，其他框架即将就绪。

| 基准 | GLM-5.3-Flash | GLM-5.2 | DeepSeek-V4-Vision-Exp | Opus 4.8 | GPT-5.6 Terra | Gemini 3.7 Flash |
| --- | --- | --- | --- | --- | --- | --- |
| **编程** |  |  |  |  |  |  |
| Terminal Bench 2.1 | 84.3 | 81.0 | 83.9 | 85.0 | 87.4 | 85.8 |
| DeepSWE v1.1 | 63.4 | 46.2 | 59.3 | 58.0 | 69.6 | 65.3 |
| NL2Repo | 56.3 | 48.9 | 57.7 | 69.7 | - | - |
| **Agentic** |  |  |  |  |  |  |
| Toolathlon Verified | 78.4 | 59.9 | 75.9 | 76.2 | 74.9 | - |
| AutomationBench v1.0.6 | 48.8 | 26.2 | 38.8 | 41.0 | 37.2 | 52.3 |
| Agents' Last Exam | 26.3 | 20.4 | 27.3 | 27.0 | 28.0 | - |
| HLE w/ Tools | 55.3 | 54.7 | 55.1 | 57.9 | - | - |
| GDPval-AA v2 | 1773 | 1504 | 1675 | 1582 | 1571 | 1527 |
| **视觉** |  |  |  |  |  |  |
| OfficeQA Pro | 62.4 | - | 57.9 | 48.9 | - | - |
| CharXiv Reasoning w/ Tools | 89.4 | - | 80.4 | 89.9 | 88.0 | 88.7 |
| Chartography w/ Tools | 78.0 | - | 64.3 | 75.0 | 68.0 | 65.0 |
| BabyVision | 53.4 | - | 35.1 | 46.8 | 61.6 | 70.9 |
| MVbench | 77.8 | - | 69.4 | 67.1 | 75.0 | 82.2 |
| MMVU | 80.5 | - | 72.7 | 67.4 | 75.8 | 82.3 |

## 脚注

- **HLE w/ tools（全量集）**：评测使用采样参数 `temperature=1.0` 与 `top_p=0.95`，最大生成长度 `163,840` token。评测在最大 300,000 token 的上下文长度下进行，采用上下文管理策略。评判模型使用 GPT-5.6-luna（medium）。
- **NL2Repo**：NL2Repo 的评测使用 temperature=1.0、top\_p=1.0、max\_new\_tokens=64k，上下文 1M。为防止作弊，我们使用基于规则与基于 LLM 的判定来阻止恶意行为（如未授权的 pip 或 curl 操作）。
- **DeepSWE**：我们使用 mini-swe-agent harness 运行 DeepSWE，`temperature=0.95`、`top_p=1.0`、`timeout=6h`，上下文 400K。
- **Terminal-Bench 2.1**：我们在 Claude Code 2.1.207 中评测，temperature=1.0、top\_p=1、max\_new\_tokens=65536，超时 6h。
- **Agent's Last Exam**：ALE 按官方评测协议、使用 Claude Code harness 评测（reasoning effort=max，上下文 1M，最大输出 64K）。Tool Search 已关闭，结果由官方 ALE 评分器给出。
- **Toolathlon Verified**：所有结果通过官方评测服务获得，报告 3 次独立运行平均的 pass@1。
- **AutomationBench**：我们在 AutomationBench **v1.0.6** 上评测，包含对 [PR #13](https://github.com/zapier/AutomationBench/pull/13) 引入的 `null` 类型处理问题的修复。
- **GDPval-AA v2**：模型由 Artificial Analysis 评测。
- **BabyVision**：使用 temperature=1.0、top\_p=0.95，最大上下文 164K token。我们把输入图片缩放为短边至少 1.5K 像素，与其他基线一致。
- **OfficeQA Pro**：我们在不提供内嵌文本访问的情况下，在 Treasury Bulletin PDF 语料上评测 agent。使用 temperature=1.0、top\_p=0.95，最大上下文 512K token。
- **CharXiv Reasoning**：使用 temperature=1.0、top\_p=0.95，最大上下文 256K token。
- **Chartography**：使用 temperature=1.0、top\_p=0.95，最大上下文 256K token。
- **MVBench 与 MMVU**：使用 temperature=1.0、top\_p=0.95，最大上下文 256K token。对原生接受视频输入的模型（如 Gemini 3.7 Flash），我们直接输入原始视频评测；对不支持视频输入的模型，我们采用默认 1 fps 抽帧策略。若抽帧总数超过 API 的最大限制，我们在整段视频上均匀采样到该最大帧数。
