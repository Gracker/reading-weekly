# What Is a Transformer Model?

If you want to ride the next big wave in AI, grab a transformer.

They’re not the shape-shifting toy robots on TV or the trash-can-sized tubs on telephone poles.

## **So, What’s a Transformer Model?**

A transformer model is a neural network that learns context and thus meaning by tracking relationships in sequential data like the words in this sentence.

Transformer models apply an evolving set of mathematical techniques, called attention or self-attention, to detect subtle ways even distant data elements in a series influence and depend on each other.

First described in [a 2017 paper](https://arxiv.org/abs/1706.03762) from Google, transformers are among the newest and one of the most powerful classes of models invented to date. They’re driving a wave of advances in machine learning some have dubbed transformer AI.

Stanford researchers called transformers “foundation models” in an [August 2021 paper](https://arxiv.org/pdf/2108.07258.pdf) because they see them driving a paradigm shift in AI. The “sheer scale and scope of foundation models over the last few years have stretched our imagination of what is possible,” they wrote.

## **What Can Transformer Models Do?**

Transformers are translating text and speech in near real-time, opening meetings and classrooms to diverse and hearing-impaired attendees.

They’re helping researchers understand the chains of genes in DNA and amino acids in proteins in ways that can speed drug design.

![Transformers models dubbed foundation models in Stanford paper](images/a57-004.jpg)

> **Archived image transcription (editorial, not author prose)**
>
> 以下按图中从左到右、各区域从上到下的顺序排列；保留标签内可见换行。
>
> ### 左侧：数据
> ```text
> Data
>
> Text
>
> Images
>
> Speech
>
> Structured
> Data
>
> 3D Signals
> ```
>
> ### 中间：训练、模型与适配
> ```text
> Training
>
> Foundation
> Model
>
> Adaptation
> ```
>
> ### 右侧：任务
> ```text
> Tasks
>
> Question
> Answering
>
> Sentiment
> Analysis
>
> Information
> Extraction
>
> Image
> Captioning
>
> Object
> Recognition
>
> Instruction
> Following
> ```
>
> ### 装饰性图形中的可见符号
>
> - 问答图标的对话气泡中有一个 `?`。
> - 右下角地图图标中有一个红色 `×` 形标记。
> - 其他图标中的线条、圆点、波形、几何形状等为图形元素，未见其他可辨识的文字、数字或代码。

<!-- end-archived-image-transcription -->

Transformers, sometimes called foundation models, are already being used with many data sources for a host of applications.

Transformers can detect trends and anomalies to prevent fraud, streamline manufacturing, make online recommendations or improve healthcare.

People use transformers every time they search on Google or Microsoft Bing.

## **The Virtuous Cycle of Transformer AI**

Any application using sequential text, image or video data is a candidate for transformer models.

That enables these models to ride a virtuous cycle in transformer AI. Created with large datasets, transformers make accurate predictions that drive their wider use, generating more data that can be used to create even better models.

![Transformer models herald era of transformer AI, says Stanford paper](images/a57-008.jpg)

> **Archived image transcription (editorial, not author prose)**
>
> The text is arranged as follows; the table preserves its visual row and column relationships.
>
> | Row | Left-side label | Machine Learning | Deep Learning | Foundation Models |
> |---|---|---|---|---|
> | Heading | | Machine Learning | Deep<br>Learning | Foundation Models |
> | Blue text | Emergence of... | “how” | features | functionalities |
> | Red text | Homogenization of... | learning algorithms | architectures | models |
>
> The line break in **Deep Learning** is visible in the image. The other headings are on one line.
>
> **Graphics and background:** Three overlapping colored regions, illustrations above the regions, and a long right-pointing arrow beneath them. These contain no additional visible informational text. There is no decorative/background text.
>
> **Cropping or unclear glyphs:** No informational text appears cropped or illegible. No formulas, units, footnotes, code, quotations beyond **“how”**, or attribution are visible.

<!-- end-archived-image-transcription -->

Stanford researchers say transformers mark the next stage of AI’s development, what some call the era of transformer AI.

“Transformers made self-supervised learning possible, and AI jumped to warp speed,” said NVIDIA founder and CEO Jensen Huang in his [keynote address this week](https://youtu.be/39ubNuxnrK8?t=771) at GTC.

## **Transformers Replace CNNs, RNNs**

Transformers are in many cases replacing convolutional and recurrent neural networks (CNNs and RNNs), the most popular types of deep learning models just five years ago.

Indeed, 70 percent of [arXiv](https://arxiv.org/) papers on AI posted in the last two years mention transformers. That’s a radical shift from [a 2017 IEEE study](https://www.researchgate.net/publication/336267803_Comprehensive_Review_of_Artificial_Neural_Network_Applications_to_Pattern_Recognition) that reported RNNs and CNNs were the most popular models for pattern recognition.

## **No Labels, More Performance**

Before transformers arrived, users had to train neural networks with large, labeled datasets that were costly and time-consuming to produce. By finding patterns between elements mathematically, transformers eliminate that need, making available the trillions of images and petabytes of text data on the web and in corporate databases.

In addition, the math that transformers use lends itself to parallel processing, so these models can run fast.

Transformers now dominate popular performance leaderboards like [SuperGLUE](https://super.gluebenchmark.com/leaderboard/), a benchmark [developed in 2019](https://arxiv.org/abs/1905.00537) for language-processing systems.

## **How Transformers Pay Attention**

Like most neural networks, transformer models are basically large encoder/decoder blocks that process data.

Small but strategic additions to these blocks (shown in the diagram below) make transformers uniquely powerful.

![Example of a transformer model and self-attention](images/a57-006.jpg)

> **Archived image transcription (editorial, not author prose)**
>
> 以下按区域列出；模块内的换行予以保留，重复出现的文字分别列出。
>
> ### 左侧绿色标注
> ```text
> Multi-headed Attention
> ```
>
> ### 中央解码器及其输出端（从上到下）
> ```text
> Softmax
>
> Linear
>
> Add & Norm
>
> Feed Forward
> Network
>
> Add & Norm
>
> Masked
> Multi-Head
> Attention
>
> Add & Norm
>
> Masked
> Multi-Head
> Attention
>
> decoder layer
> ```
>
> 解码器左侧的重复次数标记：
> ```text
> Nx
> ```
>
> ### 右侧编码器（从上到下）
> ```text
> Add & Norm
>
> Feed Forward
> Network
>
> Add & Norm
>
> Multi-Head
> Attention
>
> encoder layer
> ```
>
> 编码器右侧的重复次数标记：
> ```text
> Nx
> ```
>
> ### 右侧红色标注
> ```text
> Self-Attention
> ```
>
> ### 底部位置编码与输入、输出
> 中央文字：
> ```text
> Positional
> Encoding
> ```
>
> 两个圆形加法节点中各有一个符号：
> ```text
> +
> +
> ```
>
> 左侧：
> ```text
> Output
> Embedding
>
> targets (shifted)
> ```
>
> 右侧：
> ```text
> Input
> Embedding
>
> inputs
> ```

<!-- end-archived-image-transcription -->

A look under the hood from a presentation by Aidan Gomez, one of eight co-authors of the 2017 paper that defined transformers.

Transformers use positional encoders to tag data elements coming in and out of the network. Attention units follow these tags, calculating a kind of algebraic map of how each element relates to the others.

Attention queries are typically executed in parallel by calculating a matrix of equations in what’s called multi-headed attention.

With these tools, computers can see the same patterns humans see.

## **Self-Attention Finds Meaning**

For example, in the sentence:

_She poured water from the pitcher to the cup until it was full._

We know “it” refers to the cup, while in the sentence:

_She poured water from the pitcher to the cup until it was empty._

We know “it” refers to the pitcher.

“Meaning is a result of relationships between things, and self-attention is a general way of learning relationships,” said Ashish Vaswani, a former senior staff research scientist at Google Brain who led work on the seminal 2017 paper.

“Machine translation was a good vehicle to validate self-attention because you needed short- and long-distance relationships among words,” said Vaswani.

“Now we see self-attention is a powerful, flexible tool for learning,” he added.

## **How Transformers Got Their Name**

Attention is so key to transformers the Google researchers almost used the term as the name for their 2017 model. Almost.

“Attention Net didn’t sound very exciting,” said Vaswani, who started working with neural nets in 2011.

.Jakob Uszkoreit, a senior software engineer on the team, came up with the name Transformer.

“I argued we were transforming representations, but that was just playing semantics,” Vaswani said.

## **The Birth of Transformers**

In the paper for the 2017 NeurIPS conference, the Google team described their transformer and the accuracy records it set for machine translation.

Thanks to a basket of techniques, they trained their model in just 3.5 days on eight NVIDIA GPUs, a small fraction of the time and cost of training prior models. They trained it on datasets with up to a billion pairs of words.

“It was an intense three-month sprint to the paper submission date,” recalled Aidan Gomez, a Google intern in 2017 who contributed to the work.

“The night we were submitting, Ashish and I pulled an all-nighter at Google,” he said. “I caught a couple hours sleep in one of the small conference rooms, and I woke up just in time for the submission when someone coming in early to work opened the door and hit my head.”

It was a wakeup call in more ways than one.

“Ashish told me that night he was convinced this was going to be a huge deal, something game changing. I wasn’t convinced, I thought it would be a modest gain on a benchmark, but it turned out he was very right,” said Gomez, now CEO of startup [Cohere](https://cohere.ai/) that’s providing a language processing service based on transformers.

## **A Moment for Machine Learning**

Vaswani recalls the excitement of seeing the results surpass similar work published by a Facebook team using CNNs.

“I could see this would likely be an important moment in machine learning,” he said.

A year later, another Google team tried processing text sequences both forward and backward with a transformer. That helped capture more relationships among words, improving the model’s ability to understand the meaning of a sentence.

Their Bidirectional Encoder Representations from Transformers ([BERT](https://arxiv.org/pdf/1810.04805.pdf)) model set 11 new records and became part of the algorithm behind Google search.

Within weeks, researchers around the world were [adapting BERT](https://blogs.nvidia.com/blog/bert-ai-german-swedish/) for use cases across many languages and industries “because text is one of the most common data types companies have,” said Anders Arpteg, a 20-year veteran of machine learning research.

## **Putting Transformers to Work**

Soon transformer models were being adapted for science and healthcare.

DeepMind, in London, advanced the understanding of proteins, the building blocks of life, using a transformer called AlphaFold2, described in a [recent Nature article](https://www.nature.com/articles/s41586-021-03819-2). It processed amino acid chains like text strings to set a new watermark for describing how proteins fold, work that could speed drug discovery.

AstraZeneca and NVIDIA developed [MegaMolBART](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/clara/models/megamolbart), a transformer tailored for drug discovery. It’s a version of the pharmaceutical company’s MolBART transformer, trained on a large, unlabeled database of chemical compounds using the NVIDIA [Megatron](https://github.com/NVIDIA/Megatron-LM) framework for building large-scale transformer models.

## **Reading Molecules, Medical Records**

“Just as AI language models can learn the relationships between words in a sentence, our aim is that neural networks trained on molecular structure data will be able to learn the relationships between atoms in real-world molecules,” said Ola Engkvist, head of molecular AI, discovery sciences and R&D at AstraZeneca, when the work was [announced last year](https://blogs.nvidia.com/blog/ai-drug-discovery-astrazeneca-university-florida-health/).

[https://youtu.be/wBgpMf\_KQVw](https://youtu.be/wBgpMf_KQVw)

Separately, the [University of Florida](http://www.ufl.edu/)’s academic health center collaborated with [NVIDIA](https://www.nvidia.com/en-us/) researchers to create [GatorTron](https://ufhealth.org/news/2021/university-florida-health-nvidia-develop-artificial-intelligence-model-hasten-clinical). The transformer model aims to extract insights from massive volumes of clinical data to accelerate medical research.

## **Transformers Grow Up**

Along the way, researchers found larger transformers performed better.

For example, researchers from [the Rostlab](https://www.rostlab.org/) at the Technical University of Munich, which helped pioneer work at the intersection of AI and biology, used [natural-language processing to understand proteins](https://blogs.nvidia.com/blog/ai-reads-proteins-covid/). In 18 months, they graduated from using RNNs with 90 million parameters to transformer models with 567 million parameters.

![Transformer model applied to protein analysis](images/a57-005.jpg)

> **Archived image transcription (editorial, not author prose)**
>
> ### 左侧结构标签
>
> ```text
> HIS 129
> CYS 112
> CYS 107
> HIS 125
> ```
>
> ### 右侧界面控件
>
> ```text
> Layer: 5
> ```
>
> ### 右侧两列序列
>
> 以下按图中从上到下的顺序保留两列及每一行。表头“左列／右列”仅用于说明排列，不是图片中的文字。
>
> | 左列 | 右列 |
> |---|---|
> | [CLS] | [CLS] |
> | M | M |
> | E | E |
> | R | R |
> | P | P |
> | Y | Y |
> | A | A |
> | C | C |
> | P | P |
> | V | V |
> | E | E |
> | S | S |
> | C | C |
> | D | D |
> | R | R |
> | R | R |
> | F | F |
> | S | S |
> | R | R |
> | S | S |
> | D | D |
> | E | E |
> | L | L |
> | T | T |
> | R | R |
> | H | H |
> | I | I |
> | R | R |
> | I | I |
> | H | H |
> | T | T |
> | G | G |
> | Q | Q |
> | K | K |
> | [SEP] | [SEP] |

<!-- end-archived-image-transcription -->

Rostlab researchers show language models trained without labeled samples picking up the signal of a protein sequence.

The OpenAI lab showed bigger is better with its Generative Pretrained Transformer (GPT). The latest version, [GPT-3](https://openai.com/api/)**,** has 175 billion parameters, up from 1.5 billion for GPT-2.

With the extra heft, GPT-3 can respond to a user’s query even on tasks it was not specifically trained to handle. It’s already being used by companies including Cisco, IBM and Salesforce.

## **Tale of a Mega Transformer**

NVIDIA and Microsoft hit a high watermark in November, announcing the [Megatron-Turing Natural Language Generation model](https://nvidianews.nvidia.com/news/nvidia-brings-large-language-ai-models-to-enterprises-worldwide) ([MT-NLG](https://developer.nvidia.com/blog/using-deepspeed-and-megatron-to-train-megatron-turing-nlg-530b-the-worlds-largest-and-most-powerful-generative-language-model/)) with 530 billion parameters. It debuted along with a new framework, [NVIDIA NeMo Megatron](https://developer.nvidia.com/nvidia-nemo), that aims to let any business create its own billion- or trillion-parameter transformers to power custom chatbots, personal assistants and other AI applications that understand language.

MT-NLG had its public debut as the brain for TJ, the Toy Jensen avatar that gave part of the keynote at NVIDIA’s November 2021 GTC.

“When we saw TJ answer questions — the power of our work demonstrated by our CEO — that was exciting,” said Mostofa Patwary, who led the NVIDIA team that trained the model.

![The Toy Jensen avatar aka TJ uses a transformer for a brain.](images/a57-003.jpg)

> **Archived image transcription (editorial, not author prose)**
>
> TJ avatar; no informational text.

<!-- end-archived-image-transcription -->

“Megatron helps me answer all those tough questions Jensen throws at me,” TJ said at GTC 2022.

Creating such models is not for the faint of heart. MT-NLG was trained using hundreds of billions of data elements, a process that required thousands of GPUs running for weeks.

“Training large transformer models is expensive and time-consuming, so if you’re not successful the first or second time, projects might be canceled,” said Patwary.

## **Trillion-Parameter Transformers**

Today, many AI engineers are working on trillion-parameter transformers and applications for them.

“We’re constantly exploring how these big models can deliver better applications. We also investigate in what aspects they fail, so we can build even better and bigger ones,” Patwary said.

To provide the computing muscle those models need, our latest accelerator — the [NVIDIA H100 Tensor Core GPU](https://www.nvidia.com/en-us/data-center/h100/) — packs a [Transformer Engine](https://blogs.nvidia.com/blog/h100-transformer-engine/) and supports a new FP8 format. That speeds training while preserving accuracy.

With those and other advances, “transformer model training can be reduced from weeks to days” said Huang at GTC.

**MoE Means More for Transformers**

Last year, Google researchers described the [Switch Transformer](https://arxiv.org/pdf/2101.03961.pdf), one of the first trillion-parameter models. It uses AI sparsity, a complex mixture-of experts (MoE) architecture and other advances to drive performance gains in language processing and up to 7x increases in pre-training speed.

![Google's Switch Transformer model](images/a57-002.jpg)

> **Archived image transcription (editorial, not author prose)**
>
> 以下按图中区域与从上到下的顺序列出。重复出现的标签均保留。
>
> ### 左侧概览
>
> ```text
> y
> Add + Normalize
> Switching FFN Layer
> Add + Normalize
> Self-Attention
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
> Add + Normalize
> ```
>
> 浅蓝色框内，左侧 FFN 组（从左至右）：
> ```text
> FFN 1
> FFN 2
> FFN 3
> FFN 4
> ```
>
> 左侧概率标注：
> \[
> \mathrm{p} = 0.65
> \]
>
> 左侧路由器：
> ```text
> Router
> ```
>
> 浅蓝色框内，右侧 FFN 组（从左至右）：
> ```text
> FFN 1
> FFN 2
> FFN 3
> FFN 4
> ```
>
> 右侧概率标注：
> \[
> \mathrm{p} = 0.8
> \]
>
> 右侧路由器：
> ```text
> Router
> ```
>
> 下方模块（从上至下）：
> ```text
> Add + Normalize
> Self-Attention
> ```
>
> 底部左侧文字与输入标签：
> ```text
> Positional
> embedding
> ```
> \[
> x_1
> \]
> ```text
> More
> ```
>
> 底部右侧文字与输入标签：
> ```text
> Positional
> embedding
> ```
> \[
> x_2
> \]
> ```text
> Parameters
> ```
>
> ### 图中运算符号
>
> - 两个路由选择后的汇合位置各有一个圆圈乘号：\(\otimes\)。
> - 两个位置嵌入与输入相加的位置各有一个圆圈加号：\(\oplus\)。

<!-- end-archived-image-transcription -->

The encoder for the Switch Transformer, the first model to have up to a trillion parameters.

For its part, Microsoft Azure [worked with NVIDIA](https://blogs.nvidia.com/blog/microsoft-translator-triton-inference/) to implement an MoE transformer for its [Translator](https://translator.microsoft.com/) service.

## **Tackling Transformers’ Challenges**

Now some researchers aim to develop simpler transformers with fewer parameters that deliver performance similar to the largest models.

“I see promise in retrieval-based models that I’m super excited about because they could bend the curve,” said Gomez, of Cohere, noting the [Retro model](https://deepmind.com/research/publications/2021/improving-language-models-by-retrieving-from-trillions-of-tokens) from DeepMind as an example.

Retrieval-based models learn by submitting queries to a database. “It’s cool because you can be choosy about what you put in that knowledge base,” he said.

![Transformer model size over time](images/a57-007.jpg)

> **Archived image transcription (editorial, not author prose)**
>
> ### 标题
>
> Computational Requirements for Training Transformers
>
> ### 增长趋势说明
>
> All AI Models Excluding Transformers: 8x / 2yrs  
> Transformer AI Models: 275x / 2yrs
>
> ### 纵轴标题
>
> Training Compute (petaFLOPs)
>
> ### 纵轴刻度（从上至下）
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
> 2012
> 2013
> 2014
> 2015
> 2016
> 2017
> 2018
> 2019
> 2020
> 2021
> 2022
> ```
>
> ### 模型标签
>
> ```text
> AlexNet
> Seq2Seq
> Resnet
> VGG-19
> InceptionV3
> ResNeXt
> ELMo
> Transformer
> GPT-1
> BERT Large
> XLNet
> Megatron
> GPT-2
> Wav2Vec 2.0
> GPT-3
> Megatron-Turing
> NLG 530B
> ```
>
> 其中，右上角的 `Megatron-Turing` 与 `NLG 530B` 为同一个模型标签的两行文字。

<!-- end-archived-image-transcription -->

In the race for higher performance, transformer models have grown larger.

The ultimate goal is to “make these models learn like humans do from context in the real world with very little data,” said Vaswani, now co-founder of a stealth AI startup.

He imagines future models that do more computation upfront so they need less data and sport better ways users can give them feedback.

“Our goal is to build models that will help people in their everyday lives,” he said of his new venture.

## **Safe, Responsible Models**

Other researchers are studying ways to eliminate bias or toxicity if models amplify wrong or harmful language. For example, Stanford created the [Center for Research on Foundation Models](https://crfm.stanford.edu/) to explore these issues.

“These are important problems that need to be solved for safe deployment of models,” said Shrimai Prabhumoye, a research scientist at NVIDIA who’s among many across the industry working in the area.

“Today, most models look for certain words or phrases, but in real life these issues may come out subtly, so we have to consider the whole context,” added Prabhumoye.

“That’s a primary concern for Cohere, too,” said Gomez. “No one is going to use these models if they hurt people, so it’s table stakes to make the safest and most responsible models.”

## **Beyond the Horizon**

Vaswani imagines a future where self-learning, attention-powered transformers approach the holy grail of AI.

“We have a chance of achieving some of the goals people talked about when they coined the term ‘general artificial intelligence’ and I find that north star very inspiring,” he said.

“We are in a time where simple methods like neural networks are giving us an explosion of new capabilities.”

![NVIDIA H100 GPU speeds inference and training on transformers](images/a57-001.jpg)

> **Archived image transcription (editorial, not author prose)**
>
> 以下按左、中、右三个面板分别转录。图中的曲线、箭头、柱形和边框为图形元素，没有额外文字。
>
> ### 左图
>
> ```text
> FROM 5 DAYS TO 19 HOURS | 6X FASTER
> Training Throughput
>
> 19 hrs
> H100
> 6.3X
> A100
> 5 days
> 3.5X
>
> 128
> 10000
> 20000
> #GPUs
>
> GPT-3 (175B)
> ```
>
> ### 中图
>
> ```text
> FROM 7 DAYS TO 20 HOURS | 9X FASTER
> Training Throughput
>
> 20 hrs
> H100
> 9X
> A100
> 7 days
> 6X
>
> 128
> 4000
> 8000
> #GPUs
>
> Mixture of Experts (395B)
> ```
>
> ### 右图
>
> ```text
> 30X THROUGHPUT AT 1 SECOND RESPONSE
> Inference Throughput
>
> 16X
> 20X
> 30X
>
> 2 Sec
> 1.5 Sec
> 1 Sec
>
> LATENCY
>
> Megatron 530B Chatbot
> ```
>
> 柱形与标签的对应关系如下（为保留对应关系而整理，原图并非表格）：
>
> | 延迟标签原文 | 柱顶标签原文 |
> |---|---|
> | 2 Sec | 16X |
> | 1.5 Sec | 20X |
> | 1 Sec | 30X |

<!-- end-archived-image-transcription -->

Transformer training and inference will get significantly accelerated with the NVIDIA H100 GPU.

_Learn more about transformers on the [NVIDIA Technical Blog](https://developer.nvidia.com/blog/tag/transformers/)._
