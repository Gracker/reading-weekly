# 什么是 Transformer 模型？

如果你想赶上 AI 的下一波大浪，那就抓住 Transformer 吧。

它们不是电视里那些能变形的玩具机器人，也不是电线杆上那些垃圾桶大小的变压器。

## **那么，什么是 Transformer 模型？**

Transformer 模型是一种神经网络，它通过追踪序列数据中各元素之间的关系，例如这句话中词语之间的关系，来学习上下文，进而理解含义。

Transformer 模型运用一套不断发展的数学技术，称为注意力或自注意力，来识别序列中即使相距很远的数据元素彼此影响和依赖的微妙方式。

Transformer 最早在 Google 的[一篇 2017 年论文](https://arxiv.org/abs/1706.03762)中被描述，是迄今发明的最新、最强大的模型类别之一。它们正在推动机器学习领域的一波进步，有人将其称为 Transformer AI。

斯坦福大学的研究人员在[一篇 2021 年 8 月的论文](https://arxiv.org/pdf/2108.07258.pdf)中将 Transformer 称为“基础模型”，因为他们认为这些模型正在推动 AI 的范式转变。他们写道：“过去几年，基础模型庞大的规模和广泛的应用范围，拓展了我们对可能性的想象。”

## **Transformer 模型能做什么？**

Transformer 正在以近乎实时的速度翻译文本和语音，让不同语言背景以及有听力障碍的参与者都能参与会议和课堂。

它们正在帮助研究人员理解 DNA 中的基因链和蛋白质中的氨基酸链，从而加快药物设计。

![斯坦福大学论文将 Transformer 模型称为基础模型](images/a57-004.jpg)

> **原图信息中译（编者据图整理，非作者正文）**
>
> ### 左侧：数据
> ```text
> 数据
>
> 文本
>
> 图像
>
> 语音
>
> 结构化
> 数据
>
> 三维信号
> ```
>
> ### 中间：训练、模型与适配
> ```text
> 训练
>
> 基础
> 模型
>
> 适配
> ```
>
> ### 右侧：任务
> ```text
> 任务
>
> 问题
> 回答
>
> 情感
> 分析
>
> 信息
> 抽取
>
> 图像
> 描述
>
> 物体
> 识别
>
> 指令
> 遵循
> ```
>
> ### 装饰性符号
>
> - `?`：问号，表示提问。
> - `×` 形地图标记：图形标记，无需翻译。

<!-- end-archived-image-transcription -->

Transformer 有时也被称为基础模型，目前已在利用多种数据源的众多应用中投入使用。

Transformer 可以检测趋势和异常，以防范欺诈、简化制造流程、提供在线推荐或改善医疗服务。

人们每次使用 Google 或 Microsoft Bing 搜索时，都在使用 Transformer。

## **Transformer AI 的良性循环**

任何使用序列化文本、图像或视频数据的应用，都可以考虑采用 Transformer 模型。

这使这些模型能够乘上 Transformer AI 良性循环的东风。利用大型数据集创建的 Transformer 能做出准确的预测，从而推动其得到更广泛的使用，产生更多数据，而这些数据又可用于创建更好的模型。

![斯坦福大学论文称，Transformer 模型预示着 Transformer AI 时代的到来](images/a57-008.jpg)

> **原图信息中译（编者据图整理，非作者正文）**
>
> **信息用途：** 该图对比机器学习、深度学习和基础模型，展示各阶段涌现的内容以及趋于同质化的内容。
>
> | 行 | 左侧标签 | 机器学习 | 深度学习 | 基础模型 |
> |---|---|---|---|---|
> | 标题 | | 机器学习 | 深度学习 | 基础模型 |
> | 蓝色文字 | ……的涌现 | “如何” | 特征 | 功能 |
> | 红色文字 | ……的同质化 | 学习算法 | 架构 | 模型 |
>
> **图形与背景：** 三个相互重叠的彩色区域、区域上方的插图，以及下方一条指向右侧的长箭头。其中没有其他可见的信息性文字，也没有装饰性或背景文字。
>
> **裁切或字形不清情况：** 未发现被裁切或无法辨认的信息性文字。图中没有可见的公式、单位、脚注、代码、除 **“如何”** 之外的引文或来源署名。

<!-- end-archived-image-transcription -->

斯坦福大学的研究人员表示，Transformer 标志着 AI 发展的下一个阶段，也就是一些人所说的 Transformer AI 时代。

“Transformer 让自监督学习成为可能，AI 也随之跃升至曲速，”NVIDIA 创始人兼首席执行官 Jensen Huang 在[本周的主题演讲](https://youtu.be/39ubNuxnrK8?t=771)中说道，该演讲于 GTC 大会举行。

## **Transformer 正在取代 CNN、RNN**

在许多情况下，Transformer 正在取代卷积神经网络和循环神经网络（CNN 和 RNN），而就在五年前，它们还是最流行的深度学习模型类型。

事实上，过去两年发布在 [arXiv](https://arxiv.org/) 上的 AI 论文中，有 70% 提到了 Transformer。与[一项 2017 年的 IEEE 研究](https://www.researchgate.net/publication/336267803_Comprehensive_Review_of_Artificial_Neural_Network_Applications_to_Pattern_Recognition)相比，这是一个根本性的转变；那项研究报告称，RNN 和 CNN 是最受欢迎的模式识别模型。

## **无需标签，性能更强**

在 Transformer 出现之前，用户必须使用大型标注数据集来训练神经网络，而制作这些数据集既昂贵又耗时。通过以数学方式找出元素之间的模式，Transformer 消除了这种需求，使网络和企业数据库中数以万亿计的图像以及PB 级的文本数据都能得到利用。

此外，Transformer 所使用的数学方法很适合并行处理，因此这些模型可以快速运行。

如今，Transformer 在 [SuperGLUE](https://super.gluebenchmark.com/leaderboard/) 等热门性能排行榜上占据主导地位，SuperGLUE 是一项[于 2019 年开发](https://arxiv.org/abs/1905.00537)的语言处理系统基准测试。

## **Transformer 如何关注信息**

与大多数神经网络一样，Transformer 模型基本上由处理数据的大型编码器/解码器模块构成。

对这些模块所做的一些细微但关键的增补（如下图所示），赋予了 Transformer 独特的强大能力。

![Transformer 模型与自注意力示例](images/a57-006.jpg)

> **原图信息中译（编者据图整理，非作者正文）**
>
> ### 左侧绿色标注
> ```text
> 多头注意力
> ```
>
> ### 中央解码器及其输出端（从上到下）
> ```text
> Softmax
>
> 线性层
>
> 相加与归一化
>
> 前馈
> 网络
>
> 相加与归一化
>
> 带掩码的
> 多头
> 注意力
>
> 相加与归一化
>
> 带掩码的
> 多头
> 注意力
>
> 解码器层
> ```
>
> 解码器左侧的重复次数标记：
> ```text
> N 次
> ```
>
> ### 右侧编码器（从上到下）
> ```text
> 相加与归一化
>
> 前馈
> 网络
>
> 相加与归一化
>
> 多头
> 注意力
>
> 编码器层
> ```
>
> 编码器右侧的重复次数标记：
> ```text
> N 次
> ```
>
> ### 右侧红色标注
> ```text
> 自注意力
> ```
>
> ### 底部位置编码与输入、输出
> 中央文字：
> ```text
> 位置
> 编码
> ```
>
> 两个圆形加法节点：
> ```text
> +
> +
> ```
>
> 左侧：
> ```text
> 输出
> 嵌入
>
> 目标（已移位）
> ```
>
> 右侧：
> ```text
> 输入
> 嵌入
>
> 输入
> ```

<!-- end-archived-image-transcription -->

这张展示内部机制的图出自 Aidan Gomez 的一次演讲。他是那篇于 2017 年定义 Transformer 的论文的八位合著者之一。

Transformer 使用位置编码器为进出网络的数据元素添加标记。注意力单元会追踪这些标记，计算出一种代数映射，表示每个元素与其他元素之间的关系。

注意力查询通常通过计算一个方程矩阵来并行执行，这就是所谓的多头注意力。

借助这些工具，计算机可以看到人类所看到的同样的模式。

## **自注意力发现含义**

例如，在这句话中：

_她把水从水壶倒进杯子，直到它满了。_

我们知道“它”指的是杯子，而在这句话中：

_她把水从水壶倒进杯子，直到它空了。_

我们知道“它”指的是水壶。

“含义源于事物之间的关系，而自注意力是一种学习关系的通用方式，”Ashish Vaswani 说道。他曾是 Google Brain 的高级研究科学家，并领导了那篇具有开创意义的 2017 年论文的研究工作。

“机器翻译是验证自注意力的一个好载体，因为它需要处理词语之间的短距离和长距离关系，”Vaswani 说。

“现在我们看到，自注意力是一种强大而灵活的学习工具，”他补充道。

## **Transformer 名称的由来**

注意力对 Transformer 如此关键，以至于 Google 的研究人员差点就用这个词来命名他们在 2017 年提出的模型。只是差点。

“Attention Net 听起来不太带劲，”Vaswani 说，他从 2011 年开始研究神经网络。

团队的高级软件工程师 Jakob Uszkoreit 想出了 Transformer 这个名字。

“我的理由是，我们在变换表征，不过那只是在玩文字游戏，”Vaswani 说。

## **Transformer 的诞生**

在提交给 2017 年 NeurIPS 会议的论文中，Google 团队介绍了他们的 Transformer，以及它在机器翻译中创下的准确率纪录。

得益于一整套技术，他们仅用八块 NVIDIA GPU，就在 3.5 天内完成了模型训练，所花的时间和成本只是此前模型训练的一小部分。他们使用包含多达十亿个词对的数据集来训练模型。

“在论文提交截止日期之前，我们进行了为期三个月的高强度冲刺，”Aidan Gomez 回忆道。他在 2017 年是 Google 的实习生，参与了这项工作。

“提交论文的那天晚上，Ashish 和我在 Google 熬了个通宵，”他说。“我在一间小会议室里睡了几个小时，有人一大早来上班，开门时撞到了我的头，把我叫醒了，正好赶上提交论文。”

这次“唤醒”的意义可不止一层。

“Ashish 那晚告诉我，他确信这会是一件大事，会改变整个局面。我当时并不信服，觉得这只会让某个基准测试的成绩略有提升，但事实证明，他说得太对了，”Gomez 说。他现在是初创公司 [Cohere](https://cohere.ai/) 的首席执行官，该公司正在提供基于 Transformer 的语言处理服务。

## **机器学习的重要时刻**

Vaswani 还记得，看到结果超越 Facebook 团队使用 CNN 发表的类似研究成果时，自己有多么兴奋。

“我能看出，这很可能会成为机器学习领域的一个重要时刻，”他说。

一年后，Google 的另一个团队尝试使用 Transformer，从正向和反向两个方向处理文本序列。这有助于捕捉词语之间更多的关系，提高了模型理解句子含义的能力。

他们的来自 Transformer 的双向编码器表征（[BERT](https://arxiv.org/pdf/1810.04805.pdf)）模型创下了 11 项新纪录，并成为 Google 搜索背后算法的一部分。

短短几周内，世界各地的研究人员就开始[改造 BERT](https://blogs.nvidia.com/blog/bert-ai-german-swedish/)，将其用于多种语言和行业的应用场景，“因为文本是企业拥有的最常见数据类型之一，”拥有 20 年机器学习研究经验的 Anders Arpteg 说。

## **让 Transformer 投入应用**

很快，Transformer 模型就被改造用于科学和医疗保健领域。

位于伦敦的 DeepMind 使用一种名为 AlphaFold2 的 Transformer，推进了人们对生命基石——蛋白质的理解，[最近一篇《自然》文章](https://www.nature.com/articles/s41586-021-03819-2)介绍了这项工作。它像处理文本字符串一样处理氨基酸链，在描述蛋白质如何折叠方面树立了新的标杆，这项工作可能加快药物发现。

阿斯利康和 NVIDIA 开发了 [MegaMolBART](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/clara/models/megamolbart)，这是一种专为药物发现打造的 Transformer。它是这家制药公司 MolBART Transformer 的一个版本，使用 NVIDIA 用于构建大规模 Transformer 模型的 [Megatron](https://github.com/NVIDIA/Megatron-LM) 框架，在一个庞大的无标签化合物数据库上进行训练。

## **读取分子与医疗记录**

“正如 AI 语言模型能够学习句子中词语之间的关系一样，我们的目标是，让基于分子结构数据训练的神经网络能够学习真实世界分子中原子之间的关系，”阿斯利康分子 AI、发现科学与研发负责人 Ola Engkvist 在[去年宣布](https://blogs.nvidia.com/blog/ai-drug-discovery-astrazeneca-university-florida-health/)这项工作时说。

[https://youtu.be/wBgpMf\_KQVw](https://youtu.be/wBgpMf_KQVw)

另外，[佛罗里达大学](http://www.ufl.edu/)的学术医疗中心与 [NVIDIA](https://www.nvidia.com/en-us/) 研究人员合作，创建了 [GatorTron](https://ufhealth.org/news/2021/university-florida-health-nvidia-develop-artificial-intelligence-model-hasten-clinical)。这个 Transformer 模型旨在从海量临床数据中提取洞见，以加快医学研究。

## **Transformer 不断壮大**

在这一过程中，研究人员发现，规模更大的 Transformer 表现更好。

例如，慕尼黑工业大学 [Rostlab 实验室](https://www.rostlab.org/)的研究人员使用[自然语言处理来理解蛋白质](https://blogs.nvidia.com/blog/ai-reads-proteins-covid/)。该实验室帮助开拓了 AI 与生物学交叉领域的研究。在 18 个月内，他们从使用拥有 9000 万个参数的 RNN，发展到使用拥有 5.67 亿个参数的 Transformer 模型。

![用于蛋白质分析的 Transformer 模型](images/a57-005.jpg)

> **原图信息中译（编者据图整理，非作者正文）**
>
> ### 结构标签
>
> | 原文 | 中文 |
> |---|---|
> | HIS 129 | 组氨酸 129 |
> | CYS 112 | 半胱氨酸 112 |
> | CYS 107 | 半胱氨酸 107 |
> | HIS 125 | 组氨酸 125 |
>
> ### 界面控件
>
> ```text
> 层：5
> ```
>
> ### 两列序列的中文对应
>
> 单字母残基代码的中文对应如下；`[CLS]` 和 `[SEP]` 是特殊标记，分别译作“分类标记”和“分隔标记”，完整单字母残基序列见本节原图及英文原文的对应转写。
>
> | 左列 | 右列 |
> |---|---|
> | [CLS]（分类标记） | [CLS]（分类标记） |
> | 甲硫氨酸 | 甲硫氨酸 |
> | 谷氨酸 | 谷氨酸 |
> | 精氨酸 | 精氨酸 |
> | 脯氨酸 | 脯氨酸 |
> | 酪氨酸 | 酪氨酸 |
> | 丙氨酸 | 丙氨酸 |
> | 半胱氨酸 | 半胱氨酸 |
> | 脯氨酸 | 脯氨酸 |
> | 缬氨酸 | 缬氨酸 |
> | 谷氨酸 | 谷氨酸 |
> | 丝氨酸 | 丝氨酸 |
> | 半胱氨酸 | 半胱氨酸 |
> | 天冬氨酸 | 天冬氨酸 |
> | 精氨酸 | 精氨酸 |
> | 精氨酸 | 精氨酸 |
> | 苯丙氨酸 | 苯丙氨酸 |
> | 丝氨酸 | 丝氨酸 |
> | 精氨酸 | 精氨酸 |
> | 丝氨酸 | 丝氨酸 |
> | 天冬氨酸 | 天冬氨酸 |
> | 谷氨酸 | 谷氨酸 |
> | 亮氨酸 | 亮氨酸 |
> | 苏氨酸 | 苏氨酸 |
> | 精氨酸 | 精氨酸 |
> | 组氨酸 | 组氨酸 |
> | 异亮氨酸 | 异亮氨酸 |
> | 精氨酸 | 精氨酸 |
> | 异亮氨酸 | 异亮氨酸 |
> | 组氨酸 | 组氨酸 |
> | 苏氨酸 | 苏氨酸 |
> | 甘氨酸 | 甘氨酸 |
> | 谷氨酰胺 | 谷氨酰胺 |
> | 赖氨酸 | 赖氨酸 |
> | [SEP]（分隔标记） | [SEP]（分隔标记） |
>
> 原图层选择控件上缘有固有裁切；可见标签为 Layer: 5，未补画外内容。

<!-- end-archived-image-transcription -->

Rostlab 的研究人员展示了在没有标注样本的情况下训练的语言模型如何捕捉蛋白质序列中的信号。

OpenAI 实验室通过其生成式预训练 Transformer（GPT）证明了规模越大，效果越好。最新版本 [GPT-3](https://openai.com/api/)**，**拥有 1750 亿个参数，而 GPT-2 的参数量为 15 亿。

凭借更大的规模，GPT-3 即使面对未经专门训练的任务，也能回应用户的提问。思科、IBM 和 Salesforce 等公司已经开始使用它。

## **超大规模 Transformer 的故事**

NVIDIA 和微软在 11 月创下新高，宣布推出拥有 5300 亿个参数的 [Megatron-Turing 自然语言生成模型](https://nvidianews.nvidia.com/news/nvidia-brings-large-language-ai-models-to-enterprises-worldwide)（[MT-NLG](https://developer.nvidia.com/blog/using-deepspeed-and-megatron-to-train-megatron-turing-nlg-530b-the-worlds-largest-and-most-powerful-generative-language-model/)）。与它一同亮相的还有新框架 [NVIDIA NeMo Megatron](https://developer.nvidia.com/nvidia-nemo)，旨在让任何企业都能创建自己的十亿级或万亿级参数 Transformer，为定制聊天机器人、个人助理及其他理解语言的 AI 应用提供支持。

MT-NLG 首次公开亮相时，充当了 Toy Jensen 虚拟形象 TJ 的大脑；TJ 在 NVIDIA 的 2021 年 11 月 GTC 大会上发表了部分主题演讲。

“当我们看到 TJ 回答问题——由我们的 CEO 展示我们工作成果的强大能力——那真令人兴奋，”负责领导 NVIDIA 团队训练该模型的 Mostofa Patwary 说。

![Toy Jensen 虚拟形象又名 TJ，使用 Transformer 作为大脑。](images/a57-003.jpg)

> **原图信息中译（编者据图整理，非作者正文）**
>
> TJ 虚拟人物图，没有信息型文字。

<!-- end-archived-image-transcription -->

“Megatron 帮我回答 Jensen 抛给我的所有那些棘手问题，”TJ 在 GTC 2022 上说。

创建这样的模型可不是胆小的人能干的。MT-NLG 使用数千亿个数据元素进行训练，这个过程需要数千个 GPU 持续运行数周。

“训练大型 Transformer 模型既昂贵又耗时，所以如果第一次或第二次尝试没有成功，项目就可能被取消，”Patwary 说。

## **万亿参数 Transformer**

如今，许多 AI 工程师都在研究万亿参数 Transformer 及其应用。

“我们一直在探索这些大模型如何带来更好的应用。我们也会研究它们在哪些方面表现不佳，以便构建更好、更大的模型，”Patwary 说。

为了提供这些模型所需的算力，我们最新的加速器——[NVIDIA H100 Tensor Core GPU](https://www.nvidia.com/en-us/data-center/h100/)——搭载了 [Transformer Engine](https://blogs.nvidia.com/blog/h100-transformer-engine/)，并支持新的 FP8 格式。这既能加快训练速度，又能保持准确性。

凭借这些及其他进展，“Transformer 模型的训练时间可以从数周缩短到数天”，Huang 在 GTC 上说。

**MoE 为 Transformer 带来更多可能**

去年，Google 研究人员介绍了 [Switch Transformer](https://arxiv.org/pdf/2101.03961.pdf)，这是最早的万亿参数模型之一。它利用 AI 稀疏性、复杂的混合专家（MoE）架构及其他进展，提高语言处理性能，并将预训练速度提升至最高 7x。

![Google 的 Switch Transformer 模型](images/a57-002.jpg)

> **原图信息中译（编者据图整理，非作者正文）**
>
> ### 左侧概览
>
> ```text
> y
> 相加 + 归一化
> 切换式 FFN 层
> 相加 + 归一化
> 自注意力
> x
> ```
>
> ### 右侧展开图
>
> 顶部输出标签：
> \[
> y_1 \qquad y_2
> \]
>
> 顶部模块：
> ```text
> 相加 + 归一化
> ```
>
> 浅蓝色框内，左侧 FFN 组（从左至右）：
> ```text
> 前馈网络 1
> 前馈网络 2
> 前馈网络 3
> 前馈网络 4
> ```
>
> 左侧概率标注：
> \[
> \mathrm{p} = 0.65
> \]
>
> 左侧路由器：
> ```text
> 路由器
> ```
>
> 浅蓝色框内，右侧 FFN 组（从左至右）：
> ```text
> 前馈网络 1
> 前馈网络 2
> 前馈网络 3
> 前馈网络 4
> ```
>
> 右侧概率标注：
> \[
> \mathrm{p} = 0.8
> \]
>
> 右侧路由器：
> ```text
> 路由器
> ```
>
> 下方模块（从上至下）：
> ```text
> 相加 + 归一化
> 自注意力
> ```
>
> 底部左侧文字与输入标签：
> ```text
> 位置
> 嵌入
> ```
> \[
> x_1
> \]
> ```text
> 更多
> ```
>
> 底部右侧文字与输入标签：
> ```text
> 位置
> 嵌入
> ```
> \[
> x_2
> \]
> ```text
> 参数
> ```
>
> 底部两个词横向合读为 **“更多参数”（More Parameters）**。
>
> 运算符号保留为：\(\otimes\)、\(\oplus\)，各出现两次。

<!-- end-archived-image-transcription -->

Switch Transformer 的编码器；这是首个参数量高达一万亿的模型。

微软 Azure 则[与 NVIDIA 合作](https://blogs.nvidia.com/blog/microsoft-translator-triton-inference/)，为其 [Translator](https://translator.microsoft.com/) 服务部署了一个 MoE Transformer。

## **应对 Transformer 的挑战**

如今，一些研究人员致力于开发更简单、参数更少的 Transformer，同时实现与最大规模模型相近的性能。

“我看到了基于检索的模型的潜力，对此我超级兴奋，因为它们可能改变发展曲线，”Cohere 的 Gomez 说，并以 DeepMind 的 [Retro 模型](https://deepmind.com/research/publications/2021/improving-language-models-by-retrieving-from-trillions-of-tokens)为例。

基于检索的模型通过向数据库提交查询来学习。“这很酷，因为你可以精挑细选放进那个知识库的内容，”他说。

![Transformer 模型规模随时间的变化](images/a57-007.jpg)

> **原图信息中译（编者据图整理，非作者正文）**
>
> ### 标题
>
> 训练 Transformer 的计算需求
>
> ### 增长趋势说明
>
> 不含 Transformer 的所有 AI 模型：每 2 年增长至 8 倍  
> Transformer AI 模型：每 2 年增长至 275 倍
>
> ### 纵轴标题
>
> 训练计算量（petaFLOPs，单位按原图）
>
> ### 纵轴刻度（从上至下，数字保持原样）
>
> ```text
> 10,000,000,000
> 1,000,000,000
> 100,000,000
> 10,000,000
> 1,000,000
> 100,000
> 10,000
> 1,000
> 100
> ```
>
> ### 横轴刻度（从左至右）
>
> ```text
> 2012年
> 2013年
> 2014年
> 2015年
> 2016年
> 2017年
> 2018年
> 2019年
> 2020年
> 2021年
> 2022年
> ```
>
> ### 模型标签译文
>
> 模型专名保留原文；可直译的名称附中文释义。
>
> | 原文 | 中文翻译 |
> |---|---|
> | AlexNet | AlexNet |
> | Seq2Seq | Seq2Seq（序列到序列） |
> | Resnet | Resnet（残差网络） |
> | VGG-19 | VGG-19 |
> | InceptionV3 | InceptionV3 |
> | ResNeXt | ResNeXt |
> | ELMo | ELMo |
> | Transformer | Transformer（变换器） |
> | GPT-1 | GPT-1 |
> | BERT Large | BERT 大型版 |
> | XLNet | XLNet |
> | Megatron | Megatron |
> | GPT-2 | GPT-2 |
> | Wav2Vec 2.0 | Wav2Vec 2.0 |
> | GPT-3 | GPT-3 |
> | Megatron-Turing / NLG 530B | Megatron-Turing / NLG 530B（5300 亿） |

<!-- end-archived-image-transcription -->

在追求更高性能的竞赛中，Transformer 模型的规模越来越大。

最终目标是“让这些模型像人类一样，仅用极少的数据，就能从现实世界的情境中学习”，Vaswani 说。他如今是一家尚未公开亮相的 AI 初创公司的联合创始人。

他设想，未来的模型会在前期进行更多计算，从而减少所需的数据，并具备更好的方式让用户向它们提供反馈。

“我们的目标是构建能在日常生活中帮助人们的模型，”他在谈到自己的新事业时说。

## **安全、负责任的模型**

其他研究人员正在研究：如果模型放大了错误或有害的语言，如何消除其中的偏见或有害内容。例如，斯坦福大学成立了[基础模型研究中心](https://crfm.stanford.edu/)，以探索这些问题。

“要安全地部署模型，就必须解决这些重要问题，”NVIDIA 研究科学家 Shrimai Prabhumoye 说。她是整个行业中众多从事这一领域研究的人员之一。

“如今，大多数模型会查找特定的词语或短语，但在现实生活中，这些问题可能以微妙的方式显现，所以我们必须考虑完整的语境，”Prabhumoye 补充道。

“这也是 Cohere 最关心的问题之一，”Gomez 说。“如果这些模型会伤害人，就没有人会使用它们，因此，打造最安全、最负责任的模型是最基本的要求。”

## **地平线之外**

Vaswani 设想，在未来，具备自学习能力、由注意力机制驱动的 Transformer 将逐步接近 AI 的圣杯。

“我们有机会实现人们在创造‘通用人工智能’这个术语时所谈到的一些目标，而我觉得这颗指引方向的北极星非常鼓舞人心，”他说。

“我们正处于这样一个时代：神经网络这样的简单方法，正在为我们带来新能力的爆发式涌现。”

![NVIDIA H100 GPU 加速 Transformer 的推理和训练](images/a57-001.jpg)

> **原图信息中译（编者据图整理，非作者正文）**
>
> ### 左图
>
> ```text
> 从 5 天缩短至 19 小时 | 速度提升至 6 倍
> 训练吞吐量
>
> 19 小时
> H100
> 6.3 倍
> A100
> 5 天
> 3.5 倍
>
> 128
> 10000
> 20000
> GPU 数量
>
> GPT-3（1750 亿）
> ```
>
> ### 中图
>
> ```text
> 从 7 天缩短至 20 小时 | 速度提升至 9 倍
> 训练吞吐量
>
> 20 小时
> H100
> 9 倍
> A100
> 7 天
> 6 倍
>
> 128
> 4000
> 8000
> GPU 数量
>
> 混合专家（3950 亿）
> ```
>
> ### 右图
>
> ```text
> 在 1 秒响应时间下达到 30 倍吞吐量
> 推理吞吐量
>
> 16 倍
> 20 倍
> 30 倍
>
> 2 秒
> 1.5 秒
> 1 秒
>
> 延迟
>
> Megatron 5300 亿聊天机器人
> ```
>
> | 延迟 | 柱顶倍数 |
> |---|---|
> | 2 秒 | 16 倍 |
> | 1.5 秒 | 20 倍 |
> | 1 秒 | 30 倍 |
>
> 左图标题为 6X，图内箭头为 6.3X，按原图分别保留。

<!-- end-archived-image-transcription -->

NVIDIA H100 GPU 将显著加速 Transformer 的训练和推理。

_访问 [NVIDIA 技术博客](https://developer.nvidia.com/blog/tag/transformers/)，了解更多有关 Transformer 的信息。_
