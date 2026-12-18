# LittleLearner：教学法控制下的知识暴露中的语言模型

## 和 LittleLearner 对话

托管的 5B 模型，直接在浏览器里运行。如果下方对话没有加载，请[在新标签页打开 ↗](https://zueri-monstro.rufous-hamlet.ts.net/ll-demo-chat/?theme=light)。

## 一个用来研究模型如何获得知识的受控沙箱

现代语言模型是一次性在所有数据上训练的，所以很难判断一项新技能是*学到了*，还是仅仅被*引出*了。我们直接约束训练分布本身：一个过滤到美国小学课程的 880 亿 token 语料，模型在其中从零训练，并配有匹配的未过滤对照组。

数据集

### LittleCurriculum

一个 880 亿 token 的语料，从 FineWeb-Edu 蒸馏而来，经过与共同核心标准（K–5）对齐的五阶段过滤流水线。五年级以上才教的概念、事实和词汇被明确排除。

模型

### LittleLearner

三个规模（0.6B / 1.3B / 5B），在 LittleCurriculum 上从零训练：可对话，且有一条可解释的知识边界。每个都配有匹配的*未过滤*对照组，以便干净地比较。

发现

### 是引出，不是获得

在我们的实验里，扩大规模、SFT+GRPO 后训练以及上下文学习都放大了课程教过的东西，但没有一个能实质性提升范围外的表现，这说明预训练过滤器设定了有效的能力上限。

## 模型检查点

三个规模的 LittleLearner（0.6B / 1.3B / 5B），每个都配有匹配的未过滤对照组，共享其架构、token 数与配方。

**Base**：预训练模型。
**GRPO**：在 MathCAMPS 上后训练的数学专精模型；回答可能表现出偏向数学输出的倾向。
**Chatty**：为通用对话行为调优的变体。

| 规模 | LittleLearner · K–5 | chatty | 匹配对照组 · 未过滤 |
| --- | --- | --- | --- |
| 0.6B | [littlelearner-0.6b-base](https://huggingface.co/littlelearner/littlelearner-0.6b-base) · [littlelearner-0.6b-grpo](https://huggingface.co/littlelearner/littlelearner-0.6b-grpo) | [littlelearner-0.6b-chatty](https://huggingface.co/littlelearner/littlelearner-0.6b-chatty) | [unfiltered-0.6b-base](https://huggingface.co/littlelearner/littlelearner-0.6b-unbounded-base) · [unfiltered-0.6b-grpo](https://huggingface.co/littlelearner/littlelearner-0.6b-unbounded-grpo) |
| 1.3B | [littlelearner-1.3b-base](https://huggingface.co/littlelearner/littlelearner-1.3b-base) · [littlelearner-1.3b-grpo](https://huggingface.co/littlelearner/littlelearner-1.3b-grpo) | [littlelearner-1.3b-chatty](https://huggingface.co/littlelearner/littlelearner-1.3b-chatty) | [unfiltered-1.3b-base](https://huggingface.co/littlelearner/littlelearner-1.3b-unbounded-base) · [unfiltered-1.3b-grpo](https://huggingface.co/littlelearner/littlelearner-1.3b-unbounded-grpo) |
| 5B | [littlelearner-5b-base](https://huggingface.co/littlelearner/littlelearner-5b-base) · [littlelearner-5b-grpo](https://huggingface.co/littlelearner/littlelearner-5b-grpo) | [littlelearner-5b-chatty](https://huggingface.co/littlelearner/littlelearner-5b-chatty) | [unfiltered-5b-base](https://huggingface.co/littlelearner/littlelearner-5b-unbounded-base) · [unfiltered-5b-grpo](https://huggingface.co/littlelearner/littlelearner-5b-unbounded-grpo) |

## 能力留在课程之内

标准的干预手段能把模型推过其预训练数据教给它的范围吗？在边界受实验控制的情况下，我们可以干净地提出这个问题。在我们的实验里，每种干预都放大了范围内的能力；没有一种能实质性提升范围外的表现。

扩大规模　后训练　上下文学习

### 扩大规模

扩大模型规模能提升模型在其受控知识暴露范围内的表现，并小幅延伸到同一学习轨迹上的问题，但对需要暴露范围之外更高级能力的问题几乎没有改善。

按年级的 MathCAMPS 准确率，横轴为模型规模

幼儿园　六年级　八年级

### 后训练

通过 GRPO 做后训练能显著提升范围内的 K–5 能力，但无法恢复超出 K–5 的范围外能力，即使用范围外的数据来训练也一样。

后训练放大的是 K–5，而不是超 K–5 的差距

LittleLearner / little 数据　未过滤数据

### 上下文学习

在我们测试的提示下，上下文学习并不能为我们训练出的 5B LittleLearner 解锁 K–5 之外的新推理能力。

按提示条件的准确率

K–5　超 K–5

## 你想教它什么？

因为 LittleLearner 的训练暴露是被明确指定的，行为与表征上的变化可以直接和引入的概念对应。我们感到兴奋的三个方向：

01

强化学习与发现

### 强化学习能创造能力吗？

先验被限制在 K–5，因此在强化学习下涌现的能力可以归因于强化学习过程本身。这是对奖励驱动式发现的一个可操作的代理任务。

02

持续学习

### 观察一个概念被学会

引入负数，测量样本效率、保持与干扰。或者在边界附近做探测：它会回答、拒答，还是编造？

03

教育科学

### 机器学习者与儿童学习者

明确的暴露范围让受控的人机比较成为可能。模型和孩子学习分数是否需要相似的暴露？还是在应用题上犯相似的错误？

＋

轮到你了

### 带上你自己的问题

已知的边界会把你的想法变成干净的实验！

## 如果你觉得这项工作有用

请引用我们的论文：

```bibtex
@misc{littlelearner2026,
      title={{LittleLearner}: Language Models Under Pedagogically-Controlled Knowledge Exposure},
      author={Fanfei Li and Jana Zeller and Manuel Prada-Corral and Thaddäus Wiedemer and Prasanna Mayilvahanan and Ryan Cotterell and Wieland Brendel},
      year={2026},
      eprint={2608.13545},
      archivePrefix={arXiv},
      primaryClass={cs.CL},
      url={https://arxiv.org/abs/2608.13545}
}
```
