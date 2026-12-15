> 本书中译由 AI 辅助完成。原图保留英文，图内文字另列补译。文末书目沿用原文。

![Figure Tencent Hunyuan](images/a40-011.png)

2026-03-26

# UI-Voyager，一种从失败经验中学习的自进化 GUI 智能体

Zichuan Lin∗†, Feiyu Liu∗, Yijun Yang∗, Jiafei Lyu∗, Yiming Gao∗, Yicheng Liu∗, Zhicong Lu  
Yangbin Yu, Mingyu Yang, Junyou Li, Deheng Ye‡, Jie Jiang‡

lzcthu12@gmail.com, ydyl1991@gmail.com, zeus@tencent.com  
腾讯混元  
代码与模型见 github.com/ui-voyager/ui-voyager

∗ 同等贡献。† 项目负责人。‡ 通讯作者。

arXiv:2603.24533v1 [cs.LG] 25 Mar 2026

## 摘要

随着多模态大语言模型（MLLM）的发展，自主操作移动图形用户界面（GUI）的智能体日益受到关注。不过，现有方法从失败轨迹中学习的效率仍然不高。在步骤多、奖励稀疏的 GUI 任务中，也难以判断各步对成败的贡献。为此，我们提出一种新的两阶段自进化移动 GUI 智能体 UI-Voyager。第一阶段采用拒绝微调（RFT），让数据与模型在完全自主的循环中持续共同进化。第二阶段引入组相对自蒸馏（GRSD），在成组采样的轨迹中找出关键分叉点，利用成功轨迹构造密集的逐步监督，纠正失败轨迹。AndroidWorld 上的大量实验表明，我们的 4B 模型首次尝试成功率（Pass@1）达 81.0%，超过许多近期基线和人类水平。消融实验和案例研究进一步验证了 GRSD 的有效性。我们的方法让移动 GUI 自动化在效率、自我进化能力和性能上迈出了一大步，且无需昂贵的人工数据标注。

![Figure 1](images/a40-002.png)

图 1　各 GUI 智能体在 AndroidWorld 上的表现。我们的 UI-Voyager（4B）首次尝试成功率达 81.0%，超过了参数更多的模型和已报告的人类水平。

> 本书编者补译（图内文字）　横轴为参数量，单位十亿（B），刻度从 2 到 256，逐次翻倍。纵轴为成功率（%）。粉色虚线为人类水平 80%，星形为 UI-Voyager，各模型具体数值见表 2。

## 1 引言

让智能系统自主操作手机等数字设备，是人们长期追求的目标，也一直很难实现。早期的一些智能体，如苹果的 Siri 和微软的 Cortana，只能完成部分预设操作或简单操作。近几年，多模态大语言模型（MLLM）(Bai et al., 2025b,a; Team et al., 2025; Guo et al., 2025b; Yang et al., 2025b; Cao et al., 2025; Lin et al., 2025b) 迅速发展，GUI 智能体 (Deng et al., 2024; Wang et al., 2024a; Chen et al., 2025b,a; Lu et al., 2025) 成为很有前景的研究方向。人们希望构建像人一样的通用智能体，能完全自主地感知、理解图形界面，规划、推理并操作界面。

在各类 GUI 场景中，移动界面颇有代表性，也格外棘手 (Rawles et al., 2025; Chai et al., 2025b)。屏幕布局多样且可个性化，交互方式丰富（如点击、滑动、打开各种应用和输入文字），能看到的上下文有限，状态也在动态变化。手机在日常生活中越来越重要，研究移动 GUI 智能体既有必要也有意义。已有许多工作把强大的 MLLM 集成到手机上，以构建能力出众的移动 GUI 智能体 (Xu et al., 2025; Ye et al., 2025a; Shi et al., 2025; Dai et al., 2025; Kang et al., 2026)，也已有实际应用，例如让豆包操作手机、用千问点外卖。通用 GUI 智能体虽取得很大进展，面向移动端的智能体仍有两个问题。

1. 从失败轨迹中学习的效率低。在移动交互中，失败轨迹占智能体经历的很大一部分，困难任务尤其如此。常规训练往往没有充分利用它们，降低了数据利用率。
2. 奖励稀疏时，现有强化学习（RL）算法很难明确分配信用。移动 GUI 交互只按整条轨迹给出成功或失败的粗粒度奖励，智能体无法辨认具体哪一步引起失败，因而难以稳定地优化策略。

针对这些挑战，我们提出 UI-Voyager，用两阶段的自进化优化流程训练这一新型 GUI 智能体。第一阶段采用拒绝微调（RFT），无需人工标注，迭代地收集、筛选和改进 GUI 交互轨迹，让训练数据和模型能力自动共同进化。后一阶段用组相对自蒸馏（GRSD）缓解长程 GUI 任务中严重的信用分配问题。GRSD 在成组采样的轨迹中找出共享状态（分叉点），提取成功轨迹中的密集逐步信号，监督失败轨迹。这用精确的自蒸馏学习信号有效替代了稀疏的整轨迹奖励，复用了失败轨迹，也缓解了信用分配问题。

为验证 UI-Voyager 框架，我们在 AndroidWorld (Rawles et al., 2025) 基准上做了实验。它有 116 个多样化任务，评测流程易用，涵盖大量真实应用，复杂度各异。实验表明，我们的 4B 模型 Pass@1 成功率达 81.0%，在 AndroidWorld 任务上超过所有基线方法和已报告的人类水平。进一步的消融实验和案例研究确认了 UI-Voyager 核心组件的关键作用。具体而言，我们展示了分叉点检测如何工作，并通过与 GRPO 等方法比较，说明 GRSD 的效果。这些结果清楚表明，UI-Voyager 有效缓解了学习效率低和信用分配困难的问题，向能力更强的 GUI 智能体迈出了实质性的一步。

## 2 相关工作

### 2.1 交互环境

许多研究者在大规模静态数据集上训练 GUI 智能体。这些数据集包含从真实应用或网页环境收集的大量交互数据 (Deng et al., 2023; Rawles et al., 2023; Cheng et al., 2024; Deng et al., 2024; Gao et al., 2024; Wang et al., 2024a; Chen et al., 2025b; Sun et al., 2025; Chen et al., 2025a; Lu et al., 2025; Chai et al., 2025a)，使智能体能学到动作定位、图标功能、任务分解等通用 GUI 知识。但静态数据训练限制了智能体应对难以预料的界面行为和通过试错学习的能力。另一条研究路线注重在交互环境中训练和评估 GUI 智能体，常见环境包括电脑桌面或手机的图形界面，执行动作可以改变环境状态 (Nguyen et al., 2025)。面向网页浏览的环境很多 (Shi et al., 2017; Liu et al., 2018; Mialon et al., 2023; Zhang et al., 2026c)，如 WebShop (Yao et al., 2022)、WebArena (Zhou et al., 2024)、VisualWebArena (Koh et al., 2024)、WorkArena (Drouin et al., 2024)、WebChoreArena (Miyai et al., 2025) 等。OSWorld (Xie et al., 2024, 2025b)、WindowsAgentArena (Bonatti et al., 2024)、AgentStudio (Zheng et al., 2024b) 等环境面向通用计算机操作。移动领域也有许多现成的基准，包括 Mobile-Env (Zhang et al., 2023) 和 MobileWorld (Kong et al., 2025)。成功完成任务后，交互环境可以提供奖励信号 (Abramson et al., 2022; Ruan et al., 2024; Tian et al., 2025)。本文聚焦 AndroidWorld (Rawles et al., 2025)，它有 116 个多样化、可编程的任务，复杂度和最优交互步数各异，对评估 GUI 智能体的表现构成了挑战。

### 2.2 交互式智能体

以往研究常在强化学习（RL）中关注交互式智能体。智能体与环境（例如游戏 (Brockman et al., 2016; Tassa et al., 2018; Wei et al., 2022a, 2025a,b) 和具身场景 (Puig et al., 2018; Savva et al., 2019; Yang et al., 2024)）交互并优化策略 (Yang et al., 2019; Lin et al., 2018, 2020, 2021; Lyu et al., 2022, 2024a,b)。早期开发界面操作智能体的尝试主要用 RL 或行为克隆模拟鼠标点击等交互 (Shvo et al., 2021; Gur et al., 2021; Humphreys et al., 2022)。随着 ChatGPT (Achiam et al., 2023)、DeepSeek-R1 (Guo et al., 2025a)、Qwen (Yang et al., 2025a; Wang et al., 2024b; Bai et al., 2025b) 和 Gemini (Team et al., 2023) 等基础模型发展，现有大语言模型（LLM）和大型视觉语言模型（LVLM）在意图理解、多模态推理和 GUI 理解方面带来了重大突破 (Wei et al., 2022b; You et al., 2024; Li et al., 2024; Hong et al., 2024; Zhang et al., 2025c; Lin et al., 2025a; Liu et al., 2026)。如今人们广泛用这些高性能模型做规划，或直接针对下游任务微调视觉语言模型（VLM），以构建强大的 GUI 智能体 (Xie et al., 2025a; Gu et al., 2025; Luo et al., 2025; Zhou et al., 2025c; Ye et al., 2025b; Zeng et al., 2025; Huang et al., 2025; Wanyan et al., 2025)。研究者正在积极探索许多场景中的交互式 GUI 智能体，包括手机 (Yan et al., 2023; Bishop et al., 2024; Zhang & Zhang, 2024; Dai et al., 2025; Kang et al., 2026)、桌面操作系统 (Wu et al., 2024; Zhang et al., 2025b,a; Xie et al., 2024; Hu et al., 2025; Zhang et al., 2026b) 和桌面网页 (Zheng et al., 2024a; Koh et al., 2024; Cheng et al., 2024; Song et al., 2025; Cai et al., 2025; Wei et al., 2025c)。本文的重点在于为 AndroidWorld 构建强大的开源交互式智能体，让它能高效完成步骤多、复杂度高的任务。

为解决长程 GUI 任务固有的信用分配问题 (Lu et al., 2026)，近期研究（如 EvoCUA (Xue et al., 2026)）找出关键分叉点，借助外部 VLM 合成纠正轨迹，用于直接偏好优化 (Rafailov et al., 2023)。针对这些关键分叉点，我们提出基于 SSIM 的轻量组内检测方法，无需外部模型就能定位分歧状态。我们提出的组相对自蒸馏（GRSD）机制直接将同组成功轨迹的正确动作蒸馏到失败轨迹的历史上下文中，使策略得到稳健改进。

## 3 方法

![Figure 2](images/a40-003.png)

图 2　针对移动 GUI 任务训练 UI-Voyager 的完整流程。两个阶段都反复迭代。第一阶段为拒绝微调（RFT），基础策略生成多条轨迹，规则验证器筛选出高质量样本，用于监督微调。第二阶段为组相对自蒸馏（GRSD），用 SSIM 匹配找出成功与失败两组轨迹间的“分叉点”，纠正错误动作，再用混合数据训练，进一步改进策略 $\pi_m$。

> 本书编者补译（图内文字）　左侧为移动操作系统环境、观测和任务“录一段音频并保存”。上排用基础或上轮策略 $\pi_t$ 为每个请求生成 $k$ 条轨迹。验证后丢弃未通过者，用训练样本做 RFT，得到 $\pi_{t+1}$，令 $t=t+1$。下排把上轮策略 $\pi_m$ 生成的 $\tau_1$ 至 $\tau_G$ 交给验证器。图中前两条成功，第 3 条及第 $G$ 条失败。在 $s_i^+$ 与 $s_j^-$ 间做 SSIM 匹配，用 $a_i^+$ 自我纠正。混合样本经监督微调得到 $\pi_{m+1}$，令 $m=m+1$。

### 3.1 概览

下面全面介绍 UI-Voyager，包括任务形式化、状态空间、动作空间和智能体架构。

**任务形式化**　我们把 GUI 任务中的交互建模为元组 $(\mathcal S,\mathcal O,\mathcal A,\mathcal T)$ 定义的部分可观测马尔可夫决策过程（POMDP）。$\mathcal S$ 表示底层状态，观测空间 $\mathcal O$ 融合了屏幕截图和语言指令 $\mathcal I$。动作空间 $\mathcal A$ 涵盖点击、滑动、键入等常见移动界面交互，见表 1。状态转移为 $\mathcal T:\mathcal S\times\mathcal A\to\mathcal S$。在第 $t$ 步，智能体决定下一动作 $a_t=\pi(\mathcal I,o_t,\mathcal H_t)$。其中 $\mathcal I$ 是任务指令，$o_t$ 是当前观测，$\mathcal H_t=(a_{t-h},o_{t-h},...,a_{t-1},o_{t-1})$ 表示窗口大小为 $h$ 的历史动作与观测上下文。一个可持久使用的规则验证器判断任务是否完成，它通过 Android 调试桥（adb 命令）检查应用状态，给出经过塑形的标量奖励 $\mathcal R:\mathcal S\times\mathcal A\to\mathbb R$。

| 动作代码 | 说明 |
| --- | --- |
| `click(x,y)` | 点击坐标 (x,y) |
| `long_press(x,y)` | 长按坐标 (x,y) |
| `swipe(x,y,x’,y’)` | 从 (x,y) 滑到 (x’,y’) |
| `open_app(app_name)` | 按名称打开应用 |
| `input_text(text)` | 键入文本 |
| `keyboard_enter()` | 按键盘上的回车键 |
| `navigate_back()` | 按系统返回键 |
| `navigate_home()` | 按系统主屏幕键 |
| `wait()` | 等待或不操作（也用于不支持的动作） |
| `status(goal_status)` | 以给定状态结束这一回合，例如 success（成功） |
| `answer(text)` | 返回最终答案文本 |

表 1　AndroidWorld (Rawles et al., 2025) 预定义的动作空间。

**智能体架构**　如图 2 所示，UI-Voyager 采取两阶段自进化优化流程。（1）拒绝微调（RFT）进行多轮拒绝采样，基于规则的验证器筛选先前策略生成的轨迹，收集优质训练样本以迭代更新模型。（2）组相对自蒸馏（GRSD）利用分叉点检测找出正确与错误轨迹组的差异，让模型从自我纠正后的状态转移中学习，稳健地改进策略。

### 3.2 拒绝微调

与近期研究 (Yan et al., 2025b; Zhou et al., 2025a) 类似，我们采用闭环自进化训练流程，让训练数据与模型能力相互促进，从而提升 GUI 智能体的表现。该流程有两个主要模块，分别负责轨迹生成和拒绝采样。

**轨迹生成**　为了给监督微调（SFT）及随后的 GRSD 提供多样而新颖的任务轨迹，我们设计了种子任务生成器。它扰动原始任务模板的关键参数，如时间约束、数量和文件实体，从而合成新任务。人工标注耗费人力且难以扩大规模，我们因此依靠 GUI 智能体自动合成轨迹。将 GUI 环境中的自动执行与任务生成器结合，就能以高吞吐量生成多样的轨迹。这种闭环方式让模型改进和优质数据合成互相促进、循环发展。

**拒绝采样**　生成多样的原始轨迹后，我们用拒绝采样机制精选出高保真的 SFT 数据集。只保留“成功”的轨迹，即达到预定义目标或通过任务完成验证器检查的轨迹。这一严格筛选过程确保轨迹结构完整、各步动作正确，得到经过精炼的优质 SFT 语料。

**迭代训练**　首轮迭代中，我们部署不同规模的 Qwen3-VL 系列模型，充当生成轨迹的 GUI 智能体，以 Qwen3-VL-4B-Instruct 作为 SFT 的基础模型。此后每轮由上一轮模型担任智能体生成新轨迹，经过拒绝采样筛选，再用所得优质样本微调下一轮模型。值得注意的是，每轮都使用种子任务生成器新生成的任务，以保持新颖性、防止过拟合。

**实证结果**　这种自进化方式让数据质量与模型能力相互促进。实验显示，经过三轮迭代，Pass@1 从 37% 大幅提升至 73%，所有 Pass@K 指标均有提升。

### 3.3 组相对自蒸馏

在智能体多轮强化学习训练中，自然会考虑采用组相对策略优化（GRPO）(Shao et al., 2024) 或近端策略优化（PPO）(Schulman et al., 2017)。针对每个任务 $q$，GRPO 采样一组响应 $\{o_i\}_{i=1}^G$，通过最大化下式优化策略。

$$
\mathcal J_{GRPO}=\mathbb E_{q,o_i}\left[\frac{1}{\sum_{i=1}^G |o_i|}\sum_{i=1}^G\sum_{t=1}^{|o_i|}\min\left(r_{i,t}(\theta)\hat A_{i,t},\operatorname{clip}\left(r_{i,t}(\theta),1-\epsilon_{\rm low},1+\epsilon_{\rm high}\right)\hat A_{i,t}\right)\right],\tag{1}
$$

![Figure 3](images/a40-004.png)

图 3　分叉点检测策略示意。给定同一任务的一条成功轨迹 $\tau^+$ 和一条失败轨迹 $\tau^-$，分叉点检测在失败轨迹中寻找这样的步骤，屏幕状态与成功轨迹中的某一步匹配（$\mathrm{SAME}(o_i^+,o_j^-)$），后续动作却引起分歧（$\mathrm{DIVERGE}(i,j)$）。这说明失败轨迹在这里采取的动作偏离了成功轨迹。详见第 3.3.1 节。

> 本书编者补译（图内文字）　绿色圆点为观测，橙色为分叉点。两条路径的支出录入页均显示 Stationery（文具）41.85 美元，时间为 2023 年 10 月 15 日下午 3 时 34 分。上方成功路径在第 i 步往 Note（备注）栏输入 Urgent（紧急），下方失败路径在第 j 步滑动浏览。成功后主页显示 10 月 15 至 22 日收入 0 美元、支出 489.23 美元，最近记录还有车辆保养 447.38 美元。虚框中的分叉点同时满足观测相同和转移分歧两个条件。

其中，$r_{i,t}(\theta)=\frac{\pi_\theta(o_{i,t}|q,o_{i,<t})}{\pi_{\theta_{old}}(o_{i,t}|q,o_{i,<t})}$ 为词元级重要性采样比率，$\hat A_{i,t}=\frac{R^{(i)}-\operatorname{mean}(\{R^{(i)}\}_{i=1}^G)}{\operatorname{std}(\{R^{(i)}\}_{i=1}^G)}$ 为归一化优势。GRPO 依赖组内统计量估计优势，PPO 无需为每个任务采样多条轨迹。PPO 用价值网络估计价值函数，通常采用广义优势估计（GAE）(Schulman et al., 2015) 来提高优势函数估计的准确性、降低方差。PPO 的目标定义如下。

$$
\mathcal J_{PPO}=\mathbb E_{q,o}\left[\frac{1}{|o|}\sum_{t=1}^{|o|}\min\left(r_t(\theta)\hat A_t^{GAE},\operatorname{clip}\left(r_t(\theta),1-\epsilon,1+\epsilon\right)\hat A_t^{GAE}\right)\right],\tag{2}
$$

其中，$r_t(\theta)=\frac{\pi_\theta(o_t|q,o_{<t})}{\pi_{\theta_{old}}(o_t|q,o_{<t})}$ 为重要性采样比率，$\hat A_t^{GAE}$ 是 GAE 估计的优势。

然而，将 GRPO/PPO 用于多轮、长程 GUI 智能体训练会遇到一个基本难题，即信用分配。奖励 $R_{\rm base}$ 只在轨迹层面给出，成功得 1，失败得 0，同一条轨迹内每个词元的优势 $\hat A_{i,t}$ 相同。智能体收不到任何信号来判断是哪一步导致失败、那一步本该怎么做。对最多有 30 个交互步骤的任务，整条轨迹的奖励让学习效率极低。第 5 步做错一个动作就可能让整条 30 步的轨迹得到零奖励，其余 29 个正确动作也得不到任何肯定。

**关键观察**　对同一任务成组采样时，G 条轨迹往往在某些步骤访问相同的屏幕状态，随后动作不同，走向也随之分开。这些分叉点对应智能体看到同样的观测却做出不同决定的时刻，正适合提供逐步纠正监督。关键在于同组的成功轨迹可以充当失败轨迹的教师。只要认出两者在哪里状态相同、如何分歧，就能提取精确到词元的监督，无需任何外部标注，见图 3。

我们把这一思路形式化为组相对自蒸馏（GRSD）。从每组 G 条采样轨迹中选最短的成功轨迹作“教师”，通过监督微调，将它在分叉点的正确动作蒸馏给失败的“学生”轨迹。这样就把稀疏的整轨迹反馈转为密集的逐步监督，模型可以有针对性地自我纠正。与近期同策略蒸馏（OPD）的各种变体 (Lu & Lab, 2025; Zhang et al., 2026a; Zhao et al., 2026; Xiong et al., 2026) 相比，GRSD 采用更简洁实用的学习方式，无需显式的教师策略，通过 SFT 巧妙地从自己生成的成功轨迹中蒸馏知识。

#### 3.3.1 分叉点检测

现在说明如何从成对轨迹中提取逐步监督。给定同一任务的一条成功轨迹 $\tau^+=\{(o_0^+,a_0^+),\ldots,(o^+_{T^+},a^+_{T^+})\}$ 和一条失败轨迹 $\tau^-=\{(o_0^-,a_0^-),\ldots,(o^-_{T^-},a^-_{T^-})\}$，其中 $o_t$ 为屏幕观测（截图），$a_t$ 为第 $t$ 步执行的动作。我们的目标是找出分叉点，也就是失败轨迹中智能体观察到的屏幕状态与成功轨迹的某一步相同，却选择了不同且最终证明错误的动作的那些步骤。

**跨轨迹状态匹配**　我们定义观测等价函数，判断两张截图是否呈现相同的屏幕状态。原则上可以用预训练视觉编码器算出视觉嵌入间的余弦相似度，我们选择了更实用的结构相似性指数（SSIM）(Brunet et al., 2011)。为加快计算，先从每张截图裁去固定高度的状态栏，缩成低分辨率缩略图，再转为灰度图。计算开销较大的 SSIM 之前，先用均值哈希快速筛掉差别明显的图像对（哈希相似度低于 0.80）。

$$
\mathrm{SAME}(o_a,o_b)=\mathbb 1[\mathrm{SSIM}(\phi(o_a),\phi(o_b))\geq\theta],\tag{3}
$$

其中 $\phi(\cdot)$ 表示裁切、缩放、转灰度的预处理流程，$\theta$ 是相似度阈值。

**转移对齐**　为失败步骤 $j$ 匹配教师步骤之前，先检查转移是否对齐。若存在成功步骤 $i$，使 $\mathrm{SAME}(o_i^+,o_j^-)$ 和 $\mathrm{SAME}(o_{i+1}^+,o_{j+1}^-)$ 同时成立，就认为两条轨迹的前缀已对齐。此时跳过失败步骤 $j$，并把所有后续失败步骤 $j^\prime>j$ 能匹配的成功步骤最小索引推进到 $i_{\min}\leftarrow i+1$。

**选择教师步骤**　对于剩余的每个失败步骤 $j$，从满足 $i\ge i_{\min}$ 的成功步骤中寻找最佳教师步骤。它须同时满足两个条件，（1）观测等价，即 $\mathrm{SAME}(o_i^+,o_j^-)$ 成立，（2）转移出现分歧，定义见式（4）。

$$
\mathrm{DIVERGE}(i,j)=\begin{cases}\mathbf{true}&\text{若 }i=T^+\text{ 或 }j=T^-\\\mathbf{true}&\text{若 }\mathrm{SSIM}(\phi(o^+_{i+1}),\phi(o^-_{j+1}))<\theta\\\mathbf{false}&\text{其余情况}\end{cases}\tag{4}
$$

若两条轨迹都还有下一步，且产生的观测几乎相同，就认为两个动作的效果相同，丢弃这对没有信息量的样本。

在所有合格的候选教师步骤 $\mathcal C(j)$ 中，选取 SSIM 分数最高的一步。若分数相同，优先选成功步骤索引最小的一步。

$$
i^*(j)=\underset{i\in\mathcal C(j)}{\arg\max}\left(\mathrm{SSIM}(\phi(o_i^+),\phi(o_j^-)),-i\right).\tag{5}
$$

有一项至关重要的单调性约束。一旦失败步骤 $j$ 匹配到成功步骤 $i^*(j)$，其后任何失败步骤 $j^\prime>j$ 都只能匹配 $i\ge i^*(j)$ 的成功步骤。这让两条轨迹的时序保持一致，防止靠后的失败步骤异常地映射到更早的成功步骤。每个失败步骤至多匹配一个成功步骤，但同一个成功步骤可以给多个失败步骤当教师。

图 3 概括了分叉点检测。请注意，这套机制还可扩展到纯语言场景。例如当观测 $o$ 为文本时，可以去掉 $\phi(\cdot)$，直接计算 $\mathrm{SIM}(o_i^+,o_j^-)$，其中 $\mathrm{SIM}(\cdot,\cdot)$ 是相似度量。算法 1 总结了分叉点检测机制。

#### 3.3.2 逐步自蒸馏

对每个检测出的分叉点 $(j,i^*(j))$，我们构造一个训练样本。保留失败轨迹的提示（包括第 $j$ 步的历史上下文），把响应换成成功轨迹在第 $i^*(j)$ 步的响应。

$$
\mathbf{x}_j^{\rm train}=\left[\begin{array}{c|c}\underbrace{\mathrm{prompt}_j^-}_{\text{失败上下文中的提示}}&\underbrace{\mathrm{response}_{i^*(j)}^+}_{\text{正确动作}}\end{array}\right].\tag{6}
$$

训练目标采用标准自回归下一词元预测损失，只在响应的词元上计算。

$$
\mathcal L_{\rm GRSD}=-\frac{1}{|\mathcal D|}\sum_{\mathbf{x}\in\mathcal D}\frac{1}{T_{\mathbf{x}}}\sum_{t=1}^{T_{\mathbf{x}}}\log\pi_\theta(y_t\mid s_1,\ldots,s_{P_{\mathbf{x}}},y_{<t}),\tag{7}
$$

其中 $\mathcal D$ 是所构造样本的集合，$s_{1:P_\mathbf{x}}$ 是提示词元，$y_{1:T_\mathbf{x}}$ 是响应词元，$P_\mathbf{x}$ 和 $T_\mathbf{x}$ 分别是提示和响应的长度。

![Algorithm 1 · Fork Point Detection](images/a40-001.png)

**算法 1　分叉点检测**

输入为成功轨迹 $\tau^+$、失败轨迹 $\tau^-$、阈值 $\theta$。输出为分叉点集合 $\mathcal M$。

1. 令 $\mathcal M\leftarrow\varnothing$，$i_{\min}\leftarrow 0$。
2. 对 $j=0$ 到 $T^-$ 逐次执行第 3 至 11 行。
3. 若存在 $i\ge i_{\min}$，使 $\mathrm{SAME}(o_i^+,o_j^-)$ 与 $\mathrm{SAME}(o_{i+1}^+,o_{j+1}^-)$ 同时成立，执行第 4、5 行。
4. 令 $i_{\min}\leftarrow i+1$（转移对齐）。
5. 继续下一轮。
6. 令 $\mathcal C(j)\leftarrow\{i\ge i_{\min}\mid\mathrm{SAME}(o_i^+,o_j^-)\land\mathrm{DIVERGE}(i,j)\}$。
7. 若 $\mathcal C(j)=\varnothing$，执行第 8 行。
8. 继续下一轮。
9. 令 $i^*(j)\leftarrow\arg\max_{i\in\mathcal C(j)}(\mathrm{SSIM}(\phi(o_i^+),\phi(o_j^-)),-i)$（选择教师步骤）。
10. 令 $\mathcal M\leftarrow\mathcal M\cup\{(j,i^*(j))\}$。
11. 令 $i_{\min}\leftarrow i^*(j)$。
12. 返回 $\mathcal M$。

在实验中，我们将 GRSD 作为唯一的训练目标，取代 GRPO 和 PPO。这反映了我们的认识，对于复杂的多步 GUI 任务，从同组成功轨迹中进行精确的逐步自蒸馏，比凭稀疏奖励估计整条轨迹的优势更有效。

## 4 实验

### 4.1 实验设置

**实现细节**　UI-Voyager 以 Qwen3-VL-4B-Instruct (Bai et al., 2025a) 为骨干。我们在常用的移动 GUI 基准 AndroidWorld (Rawles et al., 2025) 上评估，它包含 116 个多样化任务，涉及真实移动应用，复杂度各异。AndroidWorld 提供随机化初始化参数，替换任务中预定义的可替换部分并改变设备初始状态，就能生成大量奖励可验证的训练任务。训练时，我们沿用 MobileRL (Xu et al., 2025) 的做法，使用 AndroidWorld 中包含 7000 多个任务的训练集。

**基线**　我们既选用闭源也选用开源的智能体和模型，包括 Qwen-VL 系列 (Bai et al., 2025a)、UI-Tars (Qin et al., 2025; Seed, 2025b)、MAI-UI (Zhou et al., 2025a)、Step-GUI (Yan et al., 2025b)、MobileAgent (Xu et al., 2026; Ye et al., 2025b)、Seed-VL 系列 (Guo et al., 2025b; Seed, 2025a)、Gemini (DeepMind, 2025)、UI-Venus (Gu et al., 2025; Gao et al., 2026)、ScaleCUA (Liu et al., 2025)。

### 4.2 主要结果

我们报告首次尝试成功率（pass@1），与众多基线模型比较，包括通用 VLM（如 Qwen3-VL 系列）、专用 GUI 智能体（如 UI-Tars、GUI-Owl、Step-GUI、MAI-UI、UI-Venus）和大规模专有模型（如 Gemini-2.5-Pro、Seed1.8）。

如表 2 所示，UI-Voyager（4B）在 AndroidWorld 上的成功率达 81.0%，超过所有基线方法和已报告的 80.0% 人类水平。值得注意的是，我们只用了 4B 参数，与规模大得多的 MAI-UI-235B-A22B（76.7%）、UI-Tars-2（73.3%）和 Qwen3-VL-235B-A22B（63.7%）相比，效率更高。即使与规模相近的模型相比，我们的方法也大幅超过 Step-GUI-4B（63.9%）和 Qwen3-VL-4B（45.3%），体现出训练框架的有效性。为保证结果可复现，我们报告 UI-Voyager 在任务参数随机化条件下独立运行 64 次的平均成功率，基线结果则来自此前的论文。

这些结果表明，UI-Voyager 依靠分叉点检测和自蒸馏机制，有效应对了长程 GUI 智能体学习中的信用分配难题，使紧凑的 4B 模型在 AndroidWorld 上取得了更好的表现。

| 模型 | 参数量 | 成功率 |
| --- | --- | --- |
| 基线 |  |  |
| Qwen3-VL-2B (Bai et al., 2025a) | 2B | 36.4 |
| MAI-UI-2B (Zhou et al., 2025b) | 2B | 49.1 |
| ScaleCUA-3B (Liu et al., 2025) | 3B | 23.7 |
| Ferret-UI Lite-3B (Yang et al., 2025c) | 3B | 28.0 |
| Qwen3-VL-4B (Bai et al., 2025a) | 4B | 45.3 |
| Step-GUI-4B (Yan et al., 2025b) | 4B | 63.9 |
| UI-Tars-7B (Qin et al., 2025) | 7B | 33.0 |
| UI-Tars-1.5-7B (Seed, 2025b) | 7B | 30.0 |
| UI-Venus-7B (Gu et al., 2025) | 7B | 49.1 |
| GUI-Owl-7B (Ye et al., 2025b) | 7B | 66.4 |
| Step-GUI-8B (Yan et al., 2025a) | 8B | 67.7 |
| Qwen3-VL-8B (Bai et al., 2025a) | 8B | 47.6 |
| MAI-UI-8B (Zhou et al., 2025b) | 8B | 70.7 |
| Step-GUI-8B (Yan et al., 2025b) | 8B | 67.7 |
| GUI-Owl-1.5-8B-Thinking (Xu et al., 2026) | 8B | 71.6 |
| UI-Venus-1.5-30B-A3B (Gao et al., 2026) | 30B | <u>77.6</u> |
| Qwen3-VL-32B (Bai et al., 2025a) | 32B | 57.3 |
| MAI-UI-32B (Zhou et al., 2025b) | 32B | 73.3 |
| UI-Tars-SFT-72B (Qin et al., 2025) | 72B | 46.6 |
| UI-Venus-72B (Gu et al., 2025) | 72B | 65.9 |
| Seed1.5-VL (Guo et al., 2025b) | - | 62.1 |
| UI-Tars-2 (Wang et al., 2025) | 230B | 73.3 |
| Qwen3-VL-235B-A22B (Bai et al., 2025a) | 235B | 63.7 |
| UI-Tars-1.5 (Seed, 2025b) | - | 64.2 |
| Gemini-2.5-Pro (DeepMind, 2025) | - | 69.7 |
| Seed1.8 (Seed, 2025a) | - | 70.7 |
| MAI-UI-235B-A22B (Zhou et al., 2025b) | 235B | 76.7 |
| 人类 (Rawles et al., 2025) | - | 80.0 |
| 本文 |  |  |
| **UI-Voyager** | 4B | **81.0** |

表 2　AndroidWorld 基准上的性能比较。最优结果用粗体标出，次优结果加下划线。UI-Voyager 的成功率为 81.0%，超过所有基线方法和已报告的 80.0% 人类水平。我们的模型只用 4B 参数就取得了更好的成绩，相对于大得多的模型展现出很高的效率。为保证可复现性，我们报告 64 个随机种子下的平均成功率，基线结果来自此前的论文。

![Figure 4](images/a40-005.png)

图 4　RFT 显著提升了智能体的表现。左图为四轮 RFT 迭代中 Pass@K 的变化。随着模型自我进化，Pass@1 和 Pass@k 均持续改善。我们选用第三轮 RFT 的检查点（Pass@1=73.2%）继续训练。右图为从 Qwen3-VL-4B-Instruct 初始化的 GRPO 和 PPO 训练曲线。结果表明，直接在 Qwen3-VL-4B-Instruct 模型上用强化学习算法，收益很小，样本利用率很低。

> 本书编者补译（图内文字）　左图横轴 K 依次为 1、4、8、16、24、32、48、64，纵轴为 Pass@K 成功率（30% 至 100%），比较 Qwen3-VL-4B-Ins 和 RFT 第 1 至 4 轮。右图横轴为从头训练的步数（0 至 175，每格 25 步），纵轴为成功率（30% 至 80%）。蓝色方块为 GRPO，橙色三角为 PPO，红色虚线为 RFT。

### 4.3 分析

本节给出 UI-Voyager 算法组件的案例研究，包括分叉点检测和自我纠正样本。这些分析可以提供更多线索，帮助深入理解我们提出的 UI-Voyager 框架为何有效。

![Figure 5](images/a40-006.png)

图 5　BrowserMaze 任务上的分叉点检测示例。失败与成功轨迹在第 12 步（分叉点）的屏幕状态相同。失败轨迹采取无效的“向右”动作（被墙挡住），成功轨迹采取正确的“向下”动作。分叉点检测机制识别出这一分歧，用成功轨迹的正确动作监督失败轨迹的这个关键步骤。

> 本书编者补译（图内文字）　用户要求为“在文件管理器的“下载”目录打开 task.html 文件，出现提示时选择用 Chrome 打开。然后用方向按钮将 X 移到右下角的格子。”两行均沿时间箭头展示第 0、1、11、12、13、19 步。上排的红框表示点按 Right（向右），最终失败。下排的黄框表示点按 Down（向下），最终成功。另两个方向键为 Up（向上）、Left（向左）。

**拒绝微调**　迭代优化时，RFT 能稳健、持续地改善智能体表现。图 4 左侧显示，四轮 RFT 后 Qwen3-VL-4B-Instruct 的 Pass@1 与 Pass@k 均大幅提高。持续而稳定的进步尤其能说明自进化过程的效果。图 4 右侧给出了直接用 Qwen3-VL-4B-Instruct 初始化的 GRPO 和 PPO 训练曲线。这两种强化学习方法性能提升缓慢，大约要 175 步才能达到一轮 RFT 的水平（64.0%）。这说明从基础模型直接做可验证奖励强化学习（RLVR）训练效率很低，也凸显了用 RFT 可靠初始化的重要性。它为掌握复杂长程智能体任务提供了必要的“热启动”。我们采用第三轮迭代所得模型（Pass@1 = 73.2%）作为后续智能体多轮强化学习训练（GRPO 和 PPO）及我们提出的 GRSD 的基础。

**分叉点检测**　为了直观验证分叉点检测机制的功能和实际价值，我们将 AndroidWorld 中两个典型任务 BrowserMaze 和 SystemBluetoothTurnOff 的成功、失败轨迹可视化，分别见图 5 和图 6。这些图捕捉了两类轨迹发生分歧的关键时刻，直接展示我们的方法如何认出共同的屏幕状态，并在关键状态下纠正错误动作。

具体来看，在 BrowserMaze 任务（图 5）中，失败和成功轨迹第 12 步（分叉点）的屏幕状态完全相同。失败轨迹中的智能体误点“向右”按钮。右侧有墙，这一动作无效，导致任务失败。成功轨迹在第 12 步正确选择“向下”，最终完成任务。识别出这个分叉点（第 12 步）后，我们的方法从成功轨迹提取正确动作，恰好在这一步监督失败轨迹。这给智能体执行此类长程导航任务提供了有效指导，让它避开无效移动，进而提高任务成功率。

另一个有意思的现象是，分叉点既可能在中间状态，也可能就在初始状态。在 SystemBluetoothTurnOff 任务（图 6）中，分叉点发生在第 0 步，两条轨迹从相同的主屏幕出发。失败轨迹错误地打算通过上滑打开设置应用，成功轨迹则下滑展开通知栏，进入快捷设置。分叉点检测把最初出现分歧的动作单独找出来，在起步阶段就能提供有价值的纠正。注意，这项任务要求智能体先打开蓝牙，再将其关闭（蓝牙默认关闭）。这些例子说明，无论是有效地从失败轨迹中学习，还是为移动 GUI 智能体训练提供密集的逐步监督，分叉点检测机制都很有必要。

![Figure 6](images/a40-007.png)

图 6　SystemBluetoothTurnOff 任务的分叉点检测示例。分叉点发生在第 0 步（初始状态），两条轨迹都从相同的主屏幕开始。失败轨迹错误地尝试上滑打开设置应用，成功轨迹则下滑打开通知栏并进入快捷设置。分叉点检测发现了最初的分歧，从第一步就提供纠正监督。

> 本书编者补译（图内文字）　用户要求为“关闭蓝牙”。两行都给出第 0 至 5 步。上排上滑，依次显示应用列表、设置、已连接的设备、连接偏好设置、蓝牙，结果为失败。下排从屏幕顶部下滑，快捷设置里蓝牙按钮的底色交替变化，结果为成功。

**自我纠正样本**　下面展示 UI-Voyager 如何在这些分叉点自我纠正。以 BrowserMaze 为例，图 5 给出了成功和失败轨迹。分叉发生在第 12 步，两条轨迹的屏幕状态相同，选择的动作却不同。图 7 展示如何构造自我纠正样本。在失败轨迹中，智能体错误地推断“要到右下角的格子，我得继续把 X 向右移，然后向下”，于是点按“向右”。这一步被墙挡住，动作无效。成功轨迹中的推断正确，认为“接下来合理的一步是把 X 向下移，朝右下角靠近”，并采取了“向下”的动作。我们提取正确的思考过程、执行的动作和工具调用过程，构造自我纠正样本，把失败轨迹转成高质量的监督数据。移动 GUI 智能体因而能有效地从失败经历中学习，改进决策能力，无需昂贵的人工标注。

**与强化学习方法比较**　我们对比了 GRSD 与 GRPO、PPO 的表现，结果见图 8。尽管各方法都从同一个成功率为 73.2% 的 RFT 模型起步，GRSD 将成功率大幅提高到 81%，GRPO 和 PPO 却进展缓慢，最终在 76% 附近趋于平稳。两项局限导致标准强化学习基线与 GRSD 的表现相差很大。第一，长程 GUI 智能体任务缺少有效的信用分配机制，因而很难识别关键决策步骤。第二，这些方法难以从失败轨迹中提取能直接指导行动的经验以迅速改进。GRSD 借助精确的分叉点检测锁定决定性动作，再通过自蒸馏迅速纠错，由此实现高效的自我进化。

![Figure 7](images/a40-008.png)

图 7　自我纠正样本示意。失败和成功轨迹的第 12 步（分叉点）屏幕状态相同。失败轨迹的推理有误（“我得继续把 X 向右移，然后向下”），错误地采取了“向右”动作。成功轨迹的推理合理（“接下来合理的一步是把 X 向下移，朝右下角靠近”），正确地采取了“向下”动作。分叉点检测识别出这种分歧，使我们可以构造自我纠正样本，将失败轨迹转为高质量的监督数据。

**图 7 编者补译 · 失败轨迹（分叉点）第 12 步**

```text
[用户提示]
用户要求　在文件管理器的“下载”目录打开 task.html 文件，出现提示时选择用 Chrome 打开。然后用方向按钮将 X 移到右下角的格子。

任务进度（你在当前设备上已做过以下操作）
第 1 步　从屏幕底部上滑，打开应用抽屉，找到文件管理器。
⋯
第 9 步　点按“No thanks（不用了）”，拒绝同步并继续。
第 10 步　点按 task.html 文件将其打开。
第 11 步　点按“Just once（仅此一次）”，用 Chrome 打开 task.html 文件。
第 12 步　点按“向右”按钮，把 X 向右移一格。

当前截图　<image>

请分析当前截图和历史记录，生成下一步。

[动作（助手响应）]
思考　目标是把 X 移到右下角的格子。现在 X 在左上角，向右箭头已用过一次。要到右下角的格子，我得继续把 X 向右移，然后向下。
动作　点按“向右”按钮，把 X 向右移一格。
<tool_call>
{"name": "mobile_use", "arguments": {"action": "click", 
"coordinate": [444, 362]}}
</tool_call>
```

**图 7 编者补译 · 成功轨迹（分叉点）第 12 步**

```text
[用户提示]
用户要求　在文件管理器的“下载”目录打开 task.html 文件，出现提示时选择用 Chrome 打开。然后用方向按钮将 X 移到右下角的格子。

任务进度（你在当前设备上已做过以下操作）
第 1 步　从屏幕底部上滑，打开应用抽屉，找到文件管理器。
⋯
第 9 步　点按 task.html 文件将其打开。
第 10 步　点按“Just once（仅此一次）”，用 Chrome 打开 task.html 文件。
第 11 步　点按“向右”按钮，把 X 向右移一格。
第 12 步　点按“向右”按钮，把 X 向右移一格。

当前截图　<image>

请分析当前截图和历史记录，生成下一步。

[动作（助手响应）]
思考　目标是把 X 移到右下角的格子。现在 X 在左上角，向右箭头已用过两次。接下来合理的一步是把 X 向下移，朝右下角靠近。
动作　点按“向下”按钮，把 X 向下移一格。
<tool_call>
{"name": "mobile_use", "arguments": {"action": "click", 
"coordinate": [188, 366]}}
</tool_call>
```

**图 7 编者补译 · 自我纠正后的失败轨迹（分叉点）第 12 步**

```text
[用户提示]
用户要求　在文件管理器的“下载”目录打开 task.html 文件，出现提示时选择用 Chrome 打开。然后用方向按钮将 X 移到右下角的格子。

任务进度（你在当前设备上已做过以下操作）
第 1 步　从屏幕底部上滑，打开应用抽屉，找到文件管理器。
⋯
第 9 步　点按“No thanks（不用了）”，拒绝同步并继续。
第 10 步　点按 task.html 文件将其打开。
第 11 步　点按“Just once（仅此一次）”，用 Chrome 打开 task.html 文件。
第 12 步　点按“向右”按钮，把 X 向右移一格。

当前截图　<image>

请分析当前截图和历史记录，生成下一步。

[动作（助手响应）]
思考　目标是把 X 移到右下角的格子。现在 X 在左上角，向右箭头已用过两次。接下来合理的一步是把 X 向下移，朝右下角靠近。
动作　点按“向下”按钮，把 X 向下移一格。
<tool_call>
{"name": "mobile_use", "arguments": {"action": "click", 
"coordinate": [188, 366]}}
</tool_call>
```

![Figure 8](images/a40-009.png)

图 8　GRSD、GRPO 和 PPO 的训练表现对比。各方法均从成功率 73.2% 的同一 RFT 模型起步。GRSD 将智能体的 Pass@1 提升到 81%（左图），GRPO 和 PPO 的进展较慢，停留在约 76%（右图）。结果表明，相比标准强化学习基线，GRSD 的分叉点检测和自我纠正机制让学习更有效。

> 本书编者补译（图内文字）　左图比较 RFT 模型与 GRSD 第 1、2 轮，横轴 K 与图 4 相同，纵轴为 Pass@K 成功率（70% 至 90%）。右图横轴为从 RFT 起步的训练步数（0 至 200，每格 25 步），纵轴为成功率（72% 至 82%）。蓝色方块为 GRPO，橙色三角为 PPO，红色虚线为本文的 GRSD。

**GRSD 的效果**　为考察 GRSD 能否有效利用失败轨迹，我们选择了基线 RFT 模型成功率最低的十项代表性任务。如图 9 所示，PPO 和 GRPO 在这些困难任务上都很难取得显著进步。停滞主要归因于探索时成功样本稀少，以及在关键决策点缺少可靠的信用分配和纠错机制。GRSD 则从失败轨迹中识别关键决策时刻，通过自蒸馏利用相应的成功轨迹。该方法大幅提高了这些原本表现较差的任务的成功率，表明即使环境奖励稀疏，它也能高效地自我进化。

## 5 讨论

**实时执行与基于 SSIM 的匹配**　正如 AndroidEnv (Toyama et al., 2021) 所述，移动 GUI 交互本质上是异步的。观测以设备决定的帧率连续传来，动作执行有不可忽视的延迟，智能体决策时操作系统也在持续变化。这种实时特性主要从两方面影响基于 SSIM 的分叉点检测。其一是时间错位。两条轨迹可能对应同一个逻辑界面状态，捕获时刻却稍有不同（如在播放动画、键盘切换或加载期间），这可能降低 SSIM，导致漏配。其二是短暂的视觉干扰。光标闪烁、短时提示、进度指示和时钟更新等动态界面元素可以改变局部像素却不改变语义状态，给高、低 SSIM 的图像对都带来噪声。因此，在流式观测下，SSIM 应被视为表征状态等价性的一种有力但不完美的替代指标。

![Figure 9](images/a40-010.png)

图 9　GRSD、GRPO 和 PPO 在十项有代表性的低成功率任务上的表现对比。GRSD 在每项任务上都获得最高成功率，显著优于 PPO 和 GRPO。由于成功样本少、缺乏有效的信用分配机制，PPO 和 GRPO 很难取得实质性进步。结果说明，即使环境奖励稀疏，GRSD 也能高效地从失败轨迹中学习。

> 本书编者补译（图内文字）　困难任务成功率比较。纵轴为成功率（0.0 至 1.0，间隔 0.2）。每组从左到右为 RFT、PPO、GRPO、GRSD。横轴依次为删除重复食谱 2、复制到系统剪贴板、录音并指定文件名、指定日期已完成的任务、用 VLC 建两个播放列表、运动记录器某日活动、运动记录器某时段指定类别总距离、用 Retro 建播放列表、某日到期任务、按条件删除多份食谱。

**对 GRSD 实践的启示**　一个可行的方向是在匹配时明确考虑时间，减少对单帧比较的依赖。具体而言，可以在一个短时间窗口内做匹配，保留最好的候选，必要时对相邻步骤增加时间平滑约束，无需将失败帧与成功帧一一配对。还可以遮蔽变化大的界面区域（例如状态栏、弹出的键盘、暂时覆盖的浮层），把 SSIM 与轻量结构信号（如 OCR 或布局词元、无障碍树线索）结合，进一步降低噪声。这样既能保持效率，又能提高抵御异步执行所致伪影的能力。从离线轨迹转向实时部署时，这一点尤为重要。

**动作空间有限**　另一项实际局限来自 AndroidWorld 预定义的动作空间（表 1）。点击、滑动、键入和导航等高层动作原语让数据生成与验证易于处理，却省去了 AndroidEnv (Toyama et al., 2021) 强调的底层触控动态。在后者中，原始交互是连续的，由操作系统异步解释。这层抽象降低了探索难度、提高了训练稳定性，却也可能低估现实中手势持续时间、轨迹形状、松手时机和执行噪声所导致的失败。因此，在受限动作空间内训练的策略迁移到控制粒度更细或动作封装不同的环境中时，稳健性可能下降。一个有希望的方向是分层动作建模，保留高层动作来高效利用样本学习，再在后训练中引入底层手势和扰动，提高迁移的稳健性。

## 6 结论

我们研究了移动 GUI 智能体训练中的两个关键难题，即从失败轨迹中学习效率低，以及奖励稀疏时信用分配不明确。为此，我们提出 UI-Voyager，用拒绝微调（RFT）和组相对自蒸馏（GRSD）组成的两阶段自进化框架训练。RFT 让数据和模型自动共同进化，GRSD 则通过分叉点检测从成功轨迹中获取密集的逐步监督。在 AndroidWorld 的 116 个任务上，实验表明，我们的 4B 模型在这 116 个任务上的 pass@1 成功率达 81.0%，超过所有基线（包括规模更大的模型）和人类水平。消融实验和案例研究验证了核心设计的有效性。今后值得探索的方向包括将 UI-Voyager 框架扩展到其他 GUI 任务（本研究仅考虑 AndroidWorld），研究更具适应性的推理和自我纠正机制，以及进一步提高移动 GUI 智能体在真实场景中的效率和稳健性。

## 参考文献

Josh Abramson, Arun Ahuja, Federico Carnevale, Petko Georgiev, Alex Goldin, Alden Hung, Jessica Landon, Timothy Lillicrap, Alistair Muldal, Blake Richards, et al. Evaluating multimodal interactive agents. arXiv preprint arXiv:2205.13274, 2022.

Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. Gpt-4 technical report. arXiv preprint arXiv:2303.08774, 2023.

Shuai Bai, Yuxuan Cai, Ruizhe Chen, Keqin Chen, Xiong-Hui Chen, Zesen Cheng, Lianghao Deng, Wei Ding, Rongyao Fang, Chang Gao, Chunjiang Ge, Wenbin Ge, Zhifang Guo, Qidong Huang, Qidong Huang, Fei Huang, Binyuan Hui, Shutong Jiang, Zhaohai Li, Mingsheng Li, Mei Li, Kaixin Li, Zicheng Lin, Junyang Lin, Xuejing Liu, Jiawei Liu, Chenglong Liu, Yang Liu, Dayiheng Liu, Shixuan Liu, Dunjie Lu, Ruilin Luo, Chenxu Lv, Rui Men, Li Ying Meng, Xuancheng Ren, Xin yi Ren, Sibo Song, Yu chen Sun, Jun Tang, Jianhong Tu, Jianqiang Wan, Peng Wang, Pengfei Wang, Qiuyue Wang, Yuxuan Wang, Tianbao Xie, Yihe Xu, Haiyang Xu, Jin Xu, Zhibo Yang, Mingkun Yang, Jianxin Yang, An Yang, Bowen Yu, Fei Zhang, Hang Zhang, Xi Zhang, Botao Zheng, Humen Zhong, Jingren Zhou, Fanxi Zhou, Jingren Zhou, Yuanzhi Zhu, and Keming Zhu. Qwen3-vl technical report. ArXiv, abs/2511.21631, 2025a.

Shuai Bai, Keqin Chen, Xuejing Liu, Jialin Wang, Wenbin Ge, Sibo Song, Kai Dang, Peng Wang, Shijie Wang, Jun Tang, et al. Qwen2. 5-vl technical report. arXiv preprint arXiv:2502.13923, 2025b.

William E Bishop, Alice Li, Christopher Rawles, and Oriana Riva. Latent state estimation helps ui agents to reason. arXiv preprint arXiv:2405.11120, 2024.

Rogerio Bonatti, Dan Zhao, Francesco Bonacci, Dillon Dupont, Sara Abdali, Yinheng Li, Yadong Lu, Justin Wagle, Kazuhito Koishida, Arthur Bucker, et al. Windows agent arena: Evaluating multi-modal os agents at scale. arXiv preprint arXiv:2409.08264, 2024.

Greg Brockman, Vicki Cheung, Ludwig Pettersson, Jonas Schneider, John Schulman, Jie Tang, and Wojciech Zaremba. Openai gym. arXiv preprint arXiv:1606.01540, 2016.

Dominique Brunet, Edward R Vrscay, and Zhou Wang. On the mathematical properties of the structural similarity index. IEEE Transactions on Image Processing, 21(4):1488–1499, 2011.

Hongru Cai, Yongqi Li, Wenjie Wang, Fengbin Zhu, Xiaoyu Shen, Wenjie Li, and Tat-Seng Chua. Large language models empowered personalized web agents. In Proceedings of the ACM on Web Conference 2025, pp. 198–215, 2025.

Siyu Cao, Hangting Chen, Peng Chen, Yiji Cheng, Yutao Cui, Xinchi Deng, Yi Dong, K. Gong, Tianpeng Gu, Xiusen Gu, Tiankai Hang, Duojun Huang, Jie Jiang, Zhengkai Jiang, Weijie Kong, Changlin Li, Donghao Li, Junzhe Li, Xin Li, Yang Li, Zhenxi Li, Zhimin Li, Jiaxin Lin, Linus, Lu-Hao Liu, Shu Liu, Songtao Liu, Yu Liu, Yuhong Liu, Yanxin Long, Fanbin Lu, Qinglin Lu, Yuyan Peng, Yuanbo Peng, Xiang-Yu Shen, Yi-Ping Shi, Jiale Tao, Yang-Dan Tao, Qianhui Tian, Pengfei Wan, Chunyu Wang, Kai Wang, Lei Wang, Linqing Wang, Lucas Wang, Qixun Wang, Weiyang Wang, Hao Wen, Bing Wu, Jianbing Wu, Yue Wu, Senhao Xie, Fangzhou Yang, Miles Yang, Xiaofeng Yang, Xuan Yang, Zhantao Yang, Jingmiao Yu, Zhengang Yuan, Chao Zhang, Jianwei Zhang, Pei pei Zhang, Shixiong Zhang, Tao Zhang, Weigang Zhang, Yepeng Zhang, Yingfang Zhang, Zihao Zhang, Zijian Zhang, Penghao Zhao, Zhiyuan Zhao, Xuefei Zhe, Jian-Xiang Zhu, and Zhao Zhong. Hunyuanimage 3.0 technical report. ArXiv, abs/2509.23951, 2025.

Yuxiang Chai, Siyuan Huang, Yazhe Niu, Han Xiao, Liang Liu, Guozhi Wang, Dingyu Zhang, Shuai Ren, and Hongsheng Li. Amex: Android multi-annotation expo dataset for mobile gui agents. In Findings of the Association for Computational Linguistics: ACL 2025, pp. 2138–2156, 2025a.

Yuxiang Chai, Shunye Tang, Han Xiao, Weifeng Lin, Liang Liu, Hanhao Li, Jiayu Zhang, Pengxiang Zhao, Guangyi Liu, Rongduo Han, Guozhi Wang, Shuai Ren, Siyuan Huang, and Hongsheng Li. A3: Android agent arena for mobile GUI agents, 2025b. URL https://openreview.net/forum?id=zE2tVigoub.

Dongping Chen, Yue Huang, Siyuan Wu, Jingyu Tang, Huichi Zhou, Qihui Zhang, Zhigang He, Yilin Bai, Chujie Gao, Liuyi Chen, Yiqiang Li, Chenlong Wang, Yue Yu, Tianshuo Zhou, Zhen Li, Yi Gui, Yao Wan, Pan Zhou, Jianfeng Gao, and Lichao Sun. GUI-world: A video benchmark and dataset for multimodal GUI-oriented understanding. In The Thirteenth International Conference on Learning Representations, 2025a. URL https://openreview.net/forum?id=QarKTT5brZ.

Wentong Chen, Junbo Cui, Jinyi Hu, Yujia Qin, Junjie Fang, Yue Zhao, Chongyi Wang, Jun Liu, Guirong Chen, Yupeng Huo, et al. Guicourse: From general vision language model to versatile gui agent. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 21936–21959, 2025b.

Kanzhi Cheng, Qiushi Sun, Yougang Chu, Fangzhi Xu, Li YanTao, Jianbing Zhang, and Zhiyong Wu. Seeclick: Harnessing gui grounding for advanced visual gui agents. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 9313–9332, 2024.

Gaole Dai, Shiqi Jiang, Ting Cao, Yuanchun Li, Yuqing Yang, Rui Tan, Mo Li, and Lili Qiu. Advancing mobile gui agents: A verifier-driven approach to practical deployment. arXiv preprint arXiv:2503.15937, 2025.

Google DeepMind. Gemini 2.5 pro. https://deepmind.google/models/gemini/pro/, 2025.

Xiang Deng, Yu Gu, Boyuan Zheng, Shijie Chen, Samuel Stevens, Boshi Wang, Huan Sun, and Yu Su. Mind2web: Towards a generalist agent for the web. In Thirty-seventh Conference on Neural Information Processing Systems Datasets and Benchmarks Track, 2023. URL https://openreview.net/forum?id=kiYqbO3wqw.

Yang Deng, Xuan Zhang, Wenxuan Zhang, Yifei Yuan, See Kiong Ng, and Tat-Seng Chua. On the multi-turn instruction following for conversational web agents. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 8795–8812, 2024.

Alexandre Drouin, Maxime Gasse, Massimo Caccia, Issam H. Laradji, Manuel Del Verme, Tom Marty, David Vazquez, Nicolas Chapados, and Alexandre Lacoste. WorkArena: How capable are web agents at solving common knowledge work tasks? In Proceedings of the 41st International Conference on Machine Learning, volume 235 of Proceedings of Machine Learning Research, pp. 11642–11662. PMLR, 21–27 Jul 2024. URL https://proceedings.mlr.press/v235/drouin24a.html.

Changlong Gao, Zhangxuan Gu, Yulin Liu, Xinyu Qiu, Shuheng Shen, Yue Wen, Tianyu Xia, Zhenyu Xu, Zhengwen Zeng, Beitong Zhou, et al. Ui-venus-1.5 technical report. arXiv preprint arXiv:2602.09082, 2026.

Longxi Gao, Li Zhang, Shihe Wang, Shangguang Wang, Yuanchun Li, and Mengwei Xu. Mobileviews: A large-scale mobile gui dataset. arXiv preprint arXiv:2409.14337, 2024.

Zhangxuan Gu, Zhengwen Zeng, Zhenyu Xu, Xingran Zhou, Shuheng Shen, Yunfei Liu, Beitong Zhou, Changhua Meng, Tianyu Xia, Weizhi Chen, et al. Ui-venus technical report: Building high-performance ui agents with rft. arXiv preprint arXiv:2508.10833, 2025.

Daya Guo, Dejian Yang, Haowei Zhang, Junxiao Song, Peiyi Wang, Qihao Zhu, Runxin Xu, Ruoyu Zhang, Shirong Ma, Xiao Bi, et al. Deepseek-r1 incentivizes reasoning in llms through reinforcement learning. Nature, 645 (8081):633–638, 2025a.

Dong Guo, Faming Wu, Feida Zhu, Fuxing Leng, Guang Shi, Haobin Chen, Haoqi Fan, Jian Wang, Jianyu Jiang, Jiawei Wang, Jingji Chen, Jingjia Huang, Kang Lei, Liping Yuan, Lishu Luo, Pengfei Liu, Qinghao Ye, Rui Qian, Shen Yan, Shixiong Zhao, Shuai Peng, Shuangye Li, Sihang Yuan, Si-Ming Wu, Tianheng Cheng, Weiwei Liu, Wenqian Wang, Xianhan Zeng, Xiao Liu, Xiaobo Qin, Xiaohan Ding, Xiaojun Xiao, Xiaoying Zhang, Xuanwei Zhang, Xuehan Xiong, Yanghua Peng, Yangrui Chen, Yanwei Li, Ya-Fang Hu, Yi Lin, Yi Chun Hu, Yiyuan Zhang, Youbin Wu, Yu Li, Yudong Liu, Yueming Ling, Yujia Qin, Zanbo Wang, Zhi. He, Aoxue Zhang, Bairen Yi, Ben Ben Liao, Can Huang, Can Zhang, Chaorui Deng, Chaoyi Deng, Cheng Lin, Chengbo Yuan, Chenggang Li, Chenhui Gou, Chenwei Lou, Chengzhi Wei, Chundian Liu, Chunyuan Li, Deyao Zhu, Donghong Zhong, Feng Li, Feng Zhang, Gang Wu, Guodong Li, Guo zhen Xiao, Haibin Lin, Haihua Yang, Haoming Wang, Heng Ji, Hongxiang Hao, Hui Shen, Huixia Li, Jiahao Li, Jialong Wu, Jianhua Zhu, Jianpeng Jiao, Jiashi Feng, Jiaze Chen, Jianhui Duan, Jihao Liu, Jin Zeng, Jingqun Tang, Jingyu Sun, Joya Chen, Jun Long, Junda Feng, Junfeng Zhan, Junjie Fang, Ju Lu, Kai Hua, Kai Liu, Kai Shen, Kai-Hua Zhang, Ke Shen, Ke Wang, Keyu Pan, Kun Zhang, Kunchang Li, Lanxin Li, Lei Li, Lei Shi, Li Han, Liang Xiang, Liangqiang Chen, Lin Chen, Lin Li, Lin Yan, Liying Chi, Longxiang Liu, Meng-Han Du, Mingxuan Wang, Ningxin Pan, Peibin Chen, Pengfei Chen, Pengfei Wu, Qing yun Yuan, Qi Shuai, Qi Tao, Ren Kui Zheng, Renrui Zhang, Ru Zhang, Rui Wang, Rui Yang, Rui Zhao, Shaoqiang Xu, Shihao Liang, Shi feng Yan, Shu Zhong, Shuai Cao, Shuangzhi Wu, Shufan Liu, Shu-Huan Chang, Songhua Cai, Tenglong Ao, Tian-Yi Yang, Tingting Zhang, Wanjun Zhong, Wei Jia, Wei Weng, Weihao Yu, Wenhao Huang, Wenjia Zhu, Wenli Yang, Wenzhi Wang, Xiang Long, Xian gang Yin, Xiao Li, Xiaolei Zhu, Xiaoying Jia, Xijin Zhang, Xin Liu, Xincheng Zhang, Xinyu Yang, Xiongcai Luo, Xiuli Chen, Xuantong Zhong, Xuefeng Xiao, Xujing Li, Yan Wu, Ya-Feng Wen, Yi-Mei Du, Yihao Zhang, Yining Ye, Yong-Xu Wu, Yu Liu, Yuanhang Yue, Yufeng Zhou, Yufeng Yuan, Yuhang Xu, Yuhong Yang, Yun Zhang, Yu-Qing Fang, Yuntao Li, Yurui Ren, Yuwen Xiong, Zehua Hong, Zehua Wang, Ze-Bang Sun, Zeyu Wang, Zhao Cai, Zhaoyue Zha, Zhecheng An, Zhehui Zhao, Zheng Xu, Zhipeng Chen, Zhiyong Wu, Zhuofan Zheng, Zihao Wang, Zilong Huang, Ziyu Zhu, and Zuquan Song. Seed1.5-vl technical report. ArXiv, abs/2505.07062, 2025b.

Izzeddin Gur, Natasha Jaques, Yingjie Miao, Jongwook Choi, Manoj Tiwari, Honglak Lee, and Aleksandra Faust. Environment generation for zero-shot compositional reinforcement learning. In A. Beygelzimer, Y. Dauphin, P. Liang, and J. Wortman Vaughan (eds.), Advances in Neural Information Processing Systems, 2021. URL https://openreview.net/forum?id=CeByDMy0YTL.

Wenyi Hong, Weihan Wang, Ming Ding, Wenmeng Yu, Qingsong Lv, Yan Wang, Yean Cheng, Shiyu Huang, Junhui Ji, Zhao Xue, et al. Cogvlm2: Visual language models for image and video understanding. arXiv preprint arXiv:2408.16500, 2024.

Xueyu Hu, Tao Xiong, Biao Yi, Zishu Wei, Ruixuan Xiao, Yurun Chen, Jiasheng Ye, Meiling Tao, Xiangxin Zhou, Ziyu Zhao, et al. Os agents: A survey on mllm-based agents for general computing devices use. arXiv preprint arXiv:2508.04482, 2025.

Zhiyuan Huang, Ziming Cheng, Junting Pan, Zhaohui Hou, and Mingjie Zhan. Spiritsight agent: Advanced gui agent with one look. In Proceedings of the Computer Vision and Pattern Recognition Conference, pp. 29490–29500, 2025.

Peter C. Humphreys, David Raposo, Tobias Pohlen, Gregory Thornton, Rachita Chhaparia, Alistair Muldal, Josh Abramson, Petko Georgiev, Alex Goldin, Adam Santoro, and Timothy P. Lillicrap. A data-driven approach for learning to control computers. In International Conference on Machine Learning, 2022.

Linjia Kang, Zhimin Wang, Yongkang Zhang, Duo Wu, Jinghe Wang, Ming Ma, Haopeng Yan, and Zhi Wang. Learning with challenges: Adaptive difficulty-aware data generation for mobile gui agent training. arXiv preprint arXiv:2601.22781, 2026.

Jing Yu Koh, Robert Lo, Lawrence Jang, Vikram Duvvur, Ming Lim, Po-Yu Huang, Graham Neubig, Shuyan Zhou, Russ Salakhutdinov, and Daniel Fried. Visualwebarena: Evaluating multimodal agents on realistic visual web tasks. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 881–905, 2024.

Quyu Kong, Xu Zhang, Zhenyu Yang, Nolan Gao, Chen Liu, Panrong Tong, Chenglin Cai, Hanzhang Zhou, Jianan Zhang, Liangyu Chen, et al. Mobileworld: Benchmarking autonomous mobile agents in agent-user interactive and mcp-augmented environments. arXiv preprint arXiv:2512.19432, 2025.

Zhangheng Li, Keen You, Haotian Zhang, Di Feng, Harsh Agrawal, Xiujun Li, Mohana Prasad Sathya Moorthy, Jeff Nichols, Yinfei Yang, and Zhe Gan. Ferret-ui 2: Mastering universal user interface understanding across platforms. arXiv preprint arXiv:2410.18967, 2024.

Kevin Qinghong Lin, Linjie Li, Difei Gao, Zhengyuan Yang, Shiwei Wu, Zechen Bai, Stan Weixian Lei, Lijuan Wang, and Mike Zheng Shou. Showui: One vision-language-action model for gui visual agent. In Proceedings of the Computer Vision and Pattern Recognition Conference, pp. 19498–19508, 2025a.

Zichuan Lin, Tianqi Zhao, Guangwen Yang, and Lintao Zhang. Episodic memory deep q-networks. arXiv preprint arXiv:1805.07603, 2018.

Zichuan Lin, Garrett Thomas, Guangwen Yang, and Tengyu Ma. Model-based adversarial meta-reinforcement learning. Advances in Neural Information Processing Systems, 33:10161–10173, 2020.

Zichuan Lin, Junyou Li, Jianing Shi, Deheng Ye, Qiang Fu, and Wei Yang. Juewu-mc: Playing minecraft with sample-efficient hierarchical reinforcement learning. arXiv preprint arXiv:2112.04907, 2021.

Zichuan Lin, Yicheng Liu, Yang Yang, Lvfang Tao, and Deheng Ye. Adaptvision: Efficient vision-language models via adaptive visual acquisition. arXiv preprint arXiv:2512.03794, 2025b.

Thomas F Liu, Mark Craft, Jason Situ, Ersin Yumer, Radomir Mech, and Ranjitha Kumar. Learning design semantics for mobile apps. In Proceedings of the 31st Annual ACM Symposium on User Interface Software and Technology, pp. 569–579, 2018.

Yuliang Liu, Biao Yang, Qiang Liu, Zhang Li, Zhiyin Ma, Shuo Zhang, and Xiang Bai. Textmonkey: An ocr-free large multimodal model for understanding document. IEEE Transactions on Pattern Analysis and Machine Intelligence, 2026.

Zhaoyang Liu, JingJing Xie, Zichen Ding, Zehao Li, Bowen Yang, Zhenyu Wu, Xuehui Wang, Qiushi Sun, Shi Liu, Weiyun Wang, et al. Scalecua: Scaling open-source computer use agents with cross-platform data. arXiv preprint arXiv:2509.15221, 2025.

Kevin Lu and Thinking Machines Lab. On-policy distillation. Thinking Machines Lab: Connectionism, 2025. doi: 10.64434/tml.20251026. https://thinkingmachines.ai/blog/on-policy-distillation.

Quanfeng Lu, Wenqi Shao, Zitao Liu, Lingxiao Du, Fanqing Meng, Boxuan Li, Botong Chen, Siyuan Huang, Kaipeng Zhang, and Ping Luo. Guiodyssey: A comprehensive dataset for cross-app gui navigation on mobile devices. In Proceedings of the IEEE/CVF International Conference on Computer Vision, pp. 22404–22414, 2025.

Zhicong Lu, Zichuan Lin, Wei Jia, Changyuan Tian, Deheng Ye, Peiguang Li, Li Jin, Nayu Liu, Guangluan Xu, and Wei Feng. Hisr: Hindsight information modulated segmental process rewards for multi-turn agentic reinforcement learning. arXiv preprint arXiv:2603.18683, 2026.

Run Luo, Lu Wang, Wanwei He, Longze Chen, Jiaming Li, and Xiaobo Xia. Gui-r1: A generalist r1-style vision-language action model for gui agents. arXiv preprint arXiv:2504.10458, 2025.

Jiafei Lyu, Xiaoteng Ma, Jiangpeng Yan, and Xiu Li. Efficient continuous control with double actors and regularized critics. In Proceedings of the AAAI Conference on Artificial Intelligence, volume 36, pp. 7655–7663, 2022.

Jiafei Lyu, Le Wan, Xiu Li, and Zongqing Lu. Off-policy rl algorithms can be sample-efficient for continuous control via sample multiple reuse. Information Sciences, 666:120371, 2024a.

Jiafei Lyu, Kang Xu, Jiacheng Xu, Jing-Wen Yang, Zongzhang Zhang, Chenjia Bai, Zongqing Lu, Xiu Li, et al. Odrl: A benchmark for off-dynamics reinforcement learning. Advances in Neural Information Processing Systems, 37: 59859–59911, 2024b.

Grégoire Mialon, Clémentine Fourrier, Thomas Wolf, Yann LeCun, and Thomas Scialom. Gaia: a benchmark for general ai assistants. In The Twelfth International Conference on Learning Representations, 2023.

Atsuyuki Miyai, Zaiying Zhao, Kazuki Egashira, Atsuki Sato, Tatsumi Sunada, Shota Onohara, Hiromasa Yamanishi, Mashiro Toyooka, Kunato Nishina, Ryoma Maeda, et al. Webchorearena: Evaluating web browsing agents on realistic tedious web tasks. arXiv preprint arXiv:2506.01952, 2025.

Dang Nguyen, Jian Chen, Yu Wang, Gang Wu, Namyong Park, Zhengmian Hu, Hanjia Lyu, Junda Wu, Ryan Aponte, Yu Xia, et al. Gui agents: A survey. In Findings of the Association for Computational Linguistics: ACL 2025, pp. 22522–22538, 2025.

Xavier Puig, Kevin Ra, Marko Boben, Jiaman Li, Tingwu Wang, Sanja Fidler, and Antonio Torralba. Virtualhome: Simulating household activities via programs. In Proceedings of the IEEE conference on computer vision and pattern recognition, pp. 8494–8502, 2018.

Yujia Qin, Yining Ye, Junjie Fang, Haoming Wang, Shihao Liang, Shizuo Tian, Junda Zhang, Jiahao Li, Yunxin Li, Shijue Huang, et al. Ui-tars: Pioneering automated gui interaction with native agents. arXiv preprint arXiv:2501.12326, 2025.

Rafael Rafailov, Archit Sharma, Eric Mitchell, Christopher D Manning, Stefano Ermon, and Chelsea Finn. Direct preference optimization: Your language model is secretly a reward model. Advances in neural information processing systems, 36:53728–53741, 2023.

Christopher Rawles, Alice Li, Daniel Rodriguez, Oriana Riva, and Timothy Lillicrap. Androidinthewild: A large-scale dataset for android device control. Advances in Neural Information Processing Systems, 36:59708–59728, 2023.

Christopher Rawles, Sarah Clinckemaillie, Yifan Chang, Jonathan Waltz, Gabrielle Lau, Marybeth Fair, Alice Li, William E Bishop, Wei Li, Folawiyo Campbell-Ajala, Daniel Kenji Toyama, Robert James Berry, Divya Tyamagundlu, Timothy P Lillicrap, and Oriana Riva. Androidworld: A dynamic benchmarking environment for autonomous agents. In The Thirteenth International Conference on Learning Representations, 2025. URL https://openreview.net/forum?id=il5yUQsrjC.

Yangjun Ruan, Honghua Dong, Andrew Wang, Silviu Pitis, Yongchao Zhou, Jimmy Ba, Yann Dubois, Chris J. Maddison, and Tatsunori Hashimoto. Identifying the risks of LM agents with an LM-emulated sandbox. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=GEcwtMk1uA.

Manolis Savva, Abhishek Kadian, Oleksandr Maksymets, Yili Zhao, Erik Wijmans, Bhavana Jain, Julian Straub, Jia Liu, Vladlen Koltun, Jitendra Malik, et al. Habitat: A platform for embodied ai research. In Proceedings of the IEEE/CVF international conference on computer vision, pp. 9339–9347, 2019.

John Schulman, Philipp Moritz, Sergey Levine, Michael Jordan, and Pieter Abbeel. High-dimensional continuous control using generalized advantage estimation. arXiv preprint arXiv:1506.02438, 2015.

John Schulman, Filip Wolski, Prafulla Dhariwal, Alec Radford, and Oleg Klimov. Proximal policy optimization algorithms. arXiv preprint arXiv:1707.06347, 2017.

ByteDance Seed. Seed1.8. https://seed.bytedance.com/en/seed1_8, 2025a.

ByteDance Seed. Ui-tars-1.5. https://seed-tars.com/1.5, 2025b.

Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu, Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan Zhang, YK Li, Yang Wu, et al. Deepseekmath: Pushing the limits of mathematical reasoning in open language models. arXiv preprint arXiv:2402.03300, 2024.

Tianlin Shi, Andrej Karpathy, Linxi Fan, Jonathan Hernandez, and Percy Liang. World of bits: An open-domain platform for web-based agents. In International Conference on Machine Learning, pp. 3135–3144. PMLR, 2017.

Yucheng Shi, Wenhao Yu, Zaitang Li, Yonglin Wang, Hongming Zhang, Ninghao Liu, Haitao Mi, and Dong Yu. Mobilegui-rl: Advancing mobile gui agent through reinforcement learning in online environment. ArXiv, abs/2507.05720, 2025.

Maayan Shvo, Zhiming Hu, Rodrigo Toro Icarte, Iqbal Mohomed, Allan D Jepson, and Sheila A McIlraith. Appbuddy: Learning to accomplish tasks in mobile apps via reinforcement learning. In Canadian AI, volume 1, pp. 2, 2021.

Yueqi Song, Frank F Xu, Shuyan Zhou, and Graham Neubig. Beyond browsing: Api-based web agents. In Findings of the Association for Computational Linguistics: ACL 2025, pp. 11066–11085, 2025.

Yuchen Sun, Shanhui Zhao, Tao Yu, Hao Wen, Samith Va, Mengwei Xu, Yuanchun Li, and Chongyang Zhang. Gui-xplore: Empowering generalizable gui agents with one exploration. In Proceedings of the Computer Vision and Pattern Recognition Conference, pp. 19477–19486, 2025.

Yuval Tassa, Yotam Doron, Alistair Muldal, Tom Erez, Yazhe Li, Diego de Las Casas, David Budden, Abbas Abdolmaleki, Josh Merel, Andrew Lefrancq, et al. Deepmind control suite. arXiv preprint arXiv:1801.00690, 2018.

Gemini Team, Rohan Anil, Sebastian Borgeaud, Jean-Baptiste Alayrac, Jiahui Yu, Radu Soricut, Johan Schalkwyk, Andrew M Dai, Anja Hauth, Katie Millican, et al. Gemini: a family of highly capable multimodal models. arXiv preprint arXiv:2312.11805, 2023.

Kimi Team, Angang Du, Bohong Yin, Bowei Xing, Bowen Qu, Bowen Wang, Cheng Chen, Chenlin Zhang, Chenzhuang Du, Chu Wei, Congcong Wang, Dehao Zhang, Dikang Du, Dongliang Wang, Enming Yuan, Enzhe Lu, Fang Li, Flood Sung, Guangda Wei, Guokun Lai, Han Zhu, Hao Ding, Hao-Xing Hu, Hao Yang, Hao Zhang, Haoning Wu, Haotian Yao, Haoyu Lu, Heng Wang, Hongcheng Gao, Huabin Zheng, Jiaming Li, Jianling Su, Jianzhou Wang, Jiaqi Deng, Jiezhong Qiu, Jin Xie, Jinhong Wang, Jingyuan Liu, Junjie Yan, Kun Ouyang, Liang Chen, Lin Sui, Long Yu, Mengfan Dong, Meng Dong, Nuo Xu, Peng Cheng, Qizheng Gu, Runjie Zhou, Shaowei Liu, Sihan Cao, Tao Yu, Tianhui Song, Tongtong Bai, Wei Song, Weiran He, Weixiao Huang, Weixin Xu, Xiao feng Yuan, Xingcheng Yao, Xingzhe Wu, Xinxing Zu, Xinyu Zhou, Xinyuan Wang, Y. Charles, Yan-Qing Zhong, Yang Li, Yan-Ni Hu, Yanru Chen, Ye-Jia Wang, Yibo Liu, Yibo Miao, Yidao Qin, Yimin Chen, Yiping Bao, Yiqin Wang, Yongsheng Kang, Yuan-Qing Liu, Yulun Du, Yuxin Wu, Yuzhi Wang, Yuzi Yan, Zaida Zhou, Zhaowei Li, Zhejun Jiang, Zheng Zhang, Zhilin Yang, Zhiqi Huang, Zihao Huang, Zijia Zhao, and Ziwei Chen. Kimi-vl technical report. ArXiv, abs/2504.07491, 2025.

Shulin Tian, Ziniu Zhang, Liang-Yu Chen, and Ziwei Liu. Mmina: Benchmarking multihop multimodal internet agents. In Findings of the Association for Computational Linguistics: ACL 2025, pp. 13682–13697, 2025.

Daniel Toyama, Philippe Hamel, Anita Gergely, Gheorghe Comanici, Amelia Glaese, Zafarali Ahmed, Tyler Jackson, Shibl Mourad, and Doina Precup. Androidenv: A reinforcement learning platform for android. arXiv preprint arXiv:2105.13231, 2021.

Haoming Wang, Haoyang Zou, Huatong Song, Jiazhan Feng, Junjie Fang, Junting Lu, Longxiang Liu, Qinyu Luo, Shihao Liang, Shijue Huang, et al. Ui-tars-2 technical report: Advancing gui agent with multi-turn reinforcement learning. arXiv preprint arXiv:2509.02544, 2025.

Ke Wang, Tianyu Xia, Zhangxuan Gu, Yi Zhao, Shuheng Shen, Changhua Meng, Weiqiang Wang, and Ke Xu. E-ant: A large-scale dataset for efficient automatic gui navigation. arXiv preprint arXiv:2406.14250, 2024a.

Peng Wang, Shuai Bai, Sinan Tan, Shijie Wang, Zhihao Fan, Jinze Bai, Keqin Chen, Xuejing Liu, Jialin Wang, Wenbin Ge, et al. Qwen2-vl: Enhancing vision-language model’s perception of the world at any resolution. arXiv preprint arXiv:2409.12191, 2024b.

Yuyang Wanyan, Xi Zhang, Haiyang Xu, Haowei Liu, Junyang Wang, Jiabo Ye, Yutong Kou, Ming Yan, Fei Huang, Xiaoshan Yang, et al. Look before you leap: A gui-critic-r1 model for pre-operative error diagnosis in gui automation. arXiv preprint arXiv:2506.04614, 2025.

Hua Wei, Jingxiao Chen, Xiyang Ji, Hongyang Qin, Minwen Deng, Siqin Li, Liang Wang, Weinan Zhang, Yong Yu, Liu Linc, et al. Honor of kings arena: an environment for generalization in competitive reinforcement learning. Advances in Neural Information Processing Systems, 35:11881–11892, 2022a.

Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al. Chain-of-thought prompting elicits reasoning in large language models. Advances in neural information processing systems, 35:24824–24837, 2022b.

Tong Wei, Yijun Yang, Junliang Xing, Yuanchun Shi, Zongqing Lu, and Deheng Ye. Gtr: Guided thought reinforcement prevents thought collapse in rl-based vlm agent training. In Proceedings of the IEEE/CVF International Conference on Computer Vision, pp. 18855–18865, 2025a.

Tong Wei, Yijun Yang, Changhao Zhang, Junliang Xing, Yuanchun Shi, Zongqing Lu, and Deheng Ye. Gtr-turbo: Merged checkpoint is secretly a free teacher for agentic vlm training. arXiv preprint arXiv:2512.13043, 2025b.

Zhepei Wei, Wenlin Yao, Yao Liu, Weizhi Zhang, Qin Lu, Liang Qiu, Changlong Yu, Puyang Xu, Chao Zhang, Bing Yin, et al. Webagent-r1: Training web agents via end-to-end multi-turn reinforcement learning. arXiv preprint arXiv:2505.16421, 2025c.

Zhiyong Wu, Chengcheng Han, Zichen Ding, Zhenmin Weng, Zhoumianze Liu, Shunyu Yao, Tao Yu, and Lingpeng Kong. Os-copilot: Towards generalist computer agents with self-improvement. ArXiv, abs/2402.07456, 2024.

Bin Xie, Rui Shao, Gongwei Chen, Kaiwen Zhou, Yinchuan Li, Jie Liu, Min Zhang, and Liqiang Nie. Gui-explorer: Autonomous exploration and mining of transition-aware knowledge for gui agent. arXiv preprint arXiv:2505.16827, 2025a.

Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao, Ruisheng Cao, Toh J Hua, Zhoujun Cheng, Dongchan Shin, Fangyu Lei, et al. Osworld: Benchmarking multimodal agents for open-ended tasks in real computer environments. Advances in Neural Information Processing Systems, 37:52040–52094, 2024.

Tianbao Xie, Jiaqi Deng, Xiaochuan Li, Junlin Yang, Haoyuan Wu, Jixuan Chen, Wenjing Hu, Xinyuan Wang, Yuhui Xu, Zekun Wang, et al. Scaling computer-use grounding via user interface decomposition and synthesis. arXiv preprint arXiv:2505.13227, 2025b.

Jing Xiong, Hui Shen, Shansan Gong, Yuxin Cheng, Jianghan Shen, Chaofan Tao, Haochen Tan, Haoli Bai, Lifeng Shang, and Ngai Wong. Ovd: On-policy verbal distillation. ArXiv, abs/2601.21968, 2026.

Haiyang Xu, Xi Zhang, Haowei Liu, Junyang Wang, Zhaozai Zhu, Shengjie Zhou, Xuhao Hu, Feiyu Gao, Junjie Cao, Zihua Wang, et al. Mobile-agent-v3. 5: Multi-platform fundamental gui agents. arXiv preprint arXiv:2602.16855, 2026.

Yifan Xu, Xiao Liu, Xinghan Liu, Jiaqi Fu, Hanchen Zhang, Bohao Jing, Shudan Zhang, Yuting Wang, Wenyi Zhao, and Yuxiao Dong. Mobilerl: Online agentic reinforcement learning for mobile gui agents. ArXiv, abs/2509.18119, 2025.

Taofeng Xue, Chong Peng, Mianqiu Huang, Linsen Guo, Tiancheng Han, Haozhe Wang, Jianing Wang, Xiaocheng Zhang, Xin Yang, Dengchang Zhao, et al. Evocua: Evolving computer use agents via learning from scalable synthetic experience. arXiv preprint arXiv:2601.15876, 2026.

An Yan, Zhengyuan Yang, Wanrong Zhu, Kevin Lin, Linjie Li, Jianfeng Wang, Jianwei Yang, Yiwu Zhong, Julian McAuley, Jianfeng Gao, et al. Gpt-4v in wonderland: Large multimodal models for zero-shot smartphone gui navigation. arXiv preprint arXiv:2311.07562, 2023.

Haolong Yan, Jia Wang, Xin Huang, Yeqing Shen, Ziyang Meng, Zhimin Fan, Kaijun Tan, Jin Gao, Lieyu Shi, Mi Yang, et al. Step-gui technical report. arXiv preprint arXiv:2512.15431, 2025a.

Haolong Yan, Jia Wang, Xin Huang, Yeqing Shen, Ziyang Meng, Zhimin Fan, Kaijun Tan, Jin Gao, Lieyu Shi, Mi Jung Yang, Shi Qiang Yang, Zhirui Wang, Brian Li, Kang An, Chenyang Li, Lei Lei, Meng Duan, Dan Liang, Guodong Liu, Hang Cheng, Hao Wu, Jie Dong, Junhao Huang, Mei Chen, Renjie Yu, Shun Hang Li, Xu Zhou, Yiting Dai, Yineng Deng, Ying-Long Liang, Ze-Wei Chen, Wen Sun, Chen Yan, Chun Xu, Dong Li, Feng Xiao, Guanghao Fan, Guopeng Li, Guozhen Peng, Hongbing Li, Hang Li, Hongming Chen, Jin-Sheng Xie, Jianyong Li, Jingyang Zhang, Jiajun Ren, Jiayu Yuan, Jia-Yi Yin, Kai Cao, Liang Zhao, Liguo Tan, Li-Min Shi, Mengqiang Ren, Min Xu, Manjiao Liu, Mao Luo, Ming Wan, Na Wang, Nan Wu, Ning Wang, Peiyao Ma, Qingzhou Zhang, Qiao Wang, Qi Zeng, Qiong Gao, Qiongyao Li, Shangwu Zhong, Shu-Tao Gao, Shao-Hua Liu, Shisi Gao, Shuang Luo, Xing-Guang Liu, Xiao-Juan Liu, Xi Hou, Xin Liu, Xu Feng, Xuedan Cai, Xuan Wen, Xian-Ying Zhu, Xin Liang, Xin Zhou, Yifan Sui, Ying Zhao, Yukang Shi, Yun-Xia Xu, Yuqing Zeng, Yixun Zhang, Zejia Weng, Zhonghao Yan, Zhiguo Huang, Zhuoyu Wang, Zihan Yan, Zheng Ge, Jing Li, Yibo Zhu, Binxing Jiao, Xiangyu Zhang, and Daxin Jiang. Step-gui technical report. ArXiv, abs/2512.15431, 2025b.

An Yang, Anfeng Li, Baosong Yang, Beichen Zhang, Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao, Chengen Huang, Chenxu Lv, et al. Qwen3 technical report. arXiv preprint arXiv:2505.09388, 2025a.

Derek Yang, Li Zhao, Zichuan Lin, Tao Qin, Jiang Bian, and Tie-Yan Liu. Fully parameterized quantile function for distributional reinforcement learning. Advances in neural information processing systems, 32, 2019.

Ling Yang, Ye Tian, Bowen Li, Xinchen Zhang, Ke Shen, Yunhai Tong, and Mengdi Wang. Mmada: Multimodal large diffusion language models. ArXiv, abs/2505.15809, 2025b.

Yijun Yang, Tianyi Zhou, Kanxue Li, Dapeng Tao, Lusong Li, Li Shen, Xiaodong He, Jing Jiang, and Yuhui Shi. Embodied multi-modal agent trained by an llm from a parallel textworld. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition, pp. 26275–26285, 2024.

Zhen Yang, Zi-Yi Dou, Di Feng, Forrest Huang, Anh Nguyen, Keen You, Omar Attia, Yuhao Yang, Michael Feng, Haotian Zhang, et al. Ferret-ui lite: Lessons from building small on-device gui agents. arXiv preprint arXiv:2509.26539, 2025c.

Shunyu Yao, Howard Chen, John Yang, and Karthik Narasimhan. Webshop: Towards scalable real-world web interaction with grounded language agents. Advances in Neural Information Processing Systems, 35:20744–20757, 2022.

Jiabo Ye, Xi Zhang, Haiyang Xu, Haowei Liu, Junyang Wang, Zhaoqing Zhu, Ziwei Zheng, Feiyu Gao, Junjie Cao, Zhengxi Lu, Jitong Liao, Qi Zheng, Fei Huang, Jingren Zhou, and Ming Yan. Mobile-agent-v3: Fundamental agents for gui automation. ArXiv, abs/2508.15144, 2025a.

Jiabo Ye, Xi Zhang, Haiyang Xu, Haowei Liu, Junyang Wang, Zhaoqing Zhu, Ziwei Zheng, Feiyu Gao, Junjie Cao, Zhengxi Lu, et al. Mobile-agent-v3: Fundamental agents for gui automation. arXiv preprint arXiv:2508.15144, 2025b.

Keen You, Haotian Zhang, Eldon Schoop, Floris Weers, Amanda Swearngin, Jeffrey Nichols, Yinfei Yang, and Zhe Gan. Ferret-ui: Grounded mobile ui understanding with multimodal llms. In European Conference on Computer Vision, pp. 240–255. Springer, 2024.

Zhixiong Zeng, Jing Huang, Liming Zheng, Wenkang Han, Yufeng Zhong, Lei Chen, Longrong Yang, Yingjie Chu, Yuzhi He, and Lin Ma. Uitron: Foundational gui agent with advanced perception and planning. arXiv preprint arXiv:2508.21767, 2025.

Chaoyun Zhang, He Huang, Chiming Ni, Jian Mu, Si Qin, Shilin He, Lu Wang, Fangkai Yang, Pu Zhao, Chao Du, et al. Ufo2: The desktop agentos. arXiv preprint arXiv:2504.14603, 2025a.

Chaoyun Zhang, Liqun Li, Shilin He, Xu Zhang, Bo Qiao, Si Qin, Minghua Ma, Yu Kang, Qingwei Lin, Saravan Rajmohan, et al. Ufo: A ui-focused agent for windows os interaction. In Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), pp. 597–622, 2025b.

Danyang Zhang, Zhennan Shen, Rui Xie, Situo Zhang, Tianbao Xie, Zihan Zhao, Siyuan Chen, Lu Chen, Hongshen Xu, Ruisheng Cao, et al. Mobile-env: Building qualified evaluation benchmarks for llm-gui interaction. arXiv preprint arXiv:2305.08144, 2023.

Di Zhang, Jingdi Lei, Junxian Li, Xunzhi Wang, Yujie Liu, Zonglin Yang, Jiatong Li, Weida Wang, Suorong Yang, Jianbo Wu, et al. Critic-v: Vlm critics help catch vlm errors in multimodal reasoning. In Proceedings of the Computer Vision and Pattern Recognition Conference, pp. 9050–9061, 2025c.

Dongxu Zhang, Zhichao Yang, Sepehr Janghorbani, Jun Han, Andrew Ressler, Qian Qian, Gregory D. Lyng, Sanjit Singh Batra, and Robert E. Tillman. Fast and effective on-policy distillation from reasoning prefixes. ArXiv, abs/2602.15260, 2026a.

Wenqi Zhang, Yulin Shen, Changyue Jiang, Jiarun Dai, Geng Hong, and Xudong Pan. Mirrorguard: Toward secure computer-use agents via simulation-to-real reasoning correction. arXiv preprint arXiv:2601.12822, 2026b.

Zhuosheng Zhang and Aston Zhang. You only look at screens: Multimodal chain-of-action agents. In Findings of the Association for Computational Linguistics: ACL 2024, pp. 3132–3149, 2024.

Ziyun Zhang, Zezhou Wang, Xiaoyi Zhang, Zongyu Guo, Jiahao Li, Bin Li, and Yan Lu. Infiniteweb: Scalable web environment synthesis for gui agent training. arXiv preprint arXiv:2601.04126, 2026c.

Siyan Zhao, Zhihui Xie, Mengchen Liu, Jing Huang, Guan Pang, Feiyu Chen, and Aditya Grover. Self-distilled reasoner: On-policy self-distillation for large language models. ArXiv, abs/2601.18734, 2026.

Boyuan Zheng, Boyu Gou, Jihyung Kil, Huan Sun, and Yu Su. Gpt-4v (ision) is a generalist web agent, if grounded. arXiv preprint arXiv:2401.01614, 2024a.

Longtao Zheng, Zhiyuan Huang, Zhenghai Xue, Xinrun Wang, Bo An, and Shuicheng Yan. Agentstudio: A toolkit for building general virtual agents. arXiv preprint arXiv:2403.17918, 2024b.

Hanzhang Zhou, Xu Zhang, Panrong Tong, Jianan Zhang, Liangyu Chen, Quyu Kong, Chenglin Cai, Chen Liu, Yue Wang, Jingren Zhou, and Steven Hoi. Mai-ui technical report: Real-world centric foundation gui agents. ArXiv, abs/2512.22047, 2025a.

Hanzhang Zhou, Xu Zhang, Panrong Tong, Jianan Zhang, Liangyu Chen, Quyu Kong, Chenglin Cai, Chen Liu, Yue Wang, Jingren Zhou, et al. Mai-ui technical report: Real-world centric foundation gui agents. arXiv preprint arXiv:2512.22047, 2025b.

Shuyan Zhou, Frank F. Xu, Hao Zhu, Xuhui Zhou, Robert Lo, Abishek Sridhar, Xianyi Cheng, Tianyue Ou, Yonatan Bisk, Daniel Fried, Uri Alon, and Graham Neubig. Webarena: A realistic web environment for building autonomous agents. In The Twelfth International Conference on Learning Representations, 2024. URL https://openreview.net/forum?id=oKn9c6ytLx.

Yuqi Zhou, Sunhao Dai, Shuai Wang, Kaiwen Zhou, Qinglin Jia, and Jun Xu. Gui-g1: Understanding r1-zero-like training for visual grounding in gui agents. arXiv preprint arXiv:2505.15810, 2025c.
