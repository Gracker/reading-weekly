## 为什么 OpenAI 的 GPT-2 权重比我的强？第五篇：数据质量

发表于 [2026 年 10 月](https://www.gilesthomas.com/2026/10/) 1 日，分类：[GPT-2 之谜](https://www.gilesthomas.com/gpt-2-mysteries)、[AI](https://www.gilesthomas.com/ai)、[Python](https://www.gilesthomas.com/python)、[今天学到的事：深入探究](https://www.gilesthomas.com/til-deep-dives)

学完怎样[从零搭建大语言模型](https://www.gilesthomas.com/llm-from-scratch)，我还剩下一个谜没解开：架构明明一样，为什么我自己的模型比不上 OpenAI 最初的 GPT-2？

我的模型都有 1.63 亿个参数，照着 [Sebastian Raschka](https://sebastianraschka.com/) 的《[从零构建大语言模型](https://www.manning.com/books/build-a-large-language-model-from-scratch)》设计。它们跟 OpenAI 的 GPT-2 small 基本一样，只是没共享权重，QKV 矩阵也没加偏置。共享权重，就是把开头的嵌入矩阵拿到最后再当一次输出头。GPT-2 small 靠这招省了不少参数，从 1.63 亿减到 1.24 亿，不过至少在我自己的实验里，这要[牺牲一些质量](https://www.gilesthomas.com/2026/03/llm-from-scratch-32g-interventions-weight-tying)。同样，我发现给 QKV 加偏置能让[损失略有改善](https://www.gilesthomas.com/2026/02/llm-from-scratch-32d-interventions-adding-attention-bias)，但我觉得这点差别很可能只是噪声。

可有一项同样改编自 Raschka 那本书的指令微调（IFT）任务，GPT-2 small 总能赢过我的模型。测试时先用 [Alpaca](https://github.com/tatsu-lab/stanford_alpaca) 数据集的一部分微调模型，直到验证损失开始回升，再让微调后的模型回答测试集里的问题。我把回答存下来，一次性把所有参测模型的全部回答交给 GPT 5.5 评分，得出综合分数。[详情见这里](https://www.gilesthomas.com/2026/04/llm-from-scratch-32l-interventions-instruction-fine-tuning-tests)。在这项测试上，GPT-2 small 每回都比我所有的模型强。

还有一项更简单的评测，只看模型在测试集上的交叉熵损失。它也表现得出奇好，跟我最好的几个模型差不多，比我许多其他模型强。尤其有意思的是，这个测试集是从我自己的训练数据里划出来的。我的模型在训练时应该没见过它（至少理论上如此），可要论相似程度，它跟我的训练数据很可能比跟 OpenAI 的训练数据像得多。

为了解开这个谜，我已经查了两件事：

-   按今天的标准看，GPT-2 系列很可能都训练过量了。要是让[我自己的模型也超量训练](https://www.gilesthomas.com/2026/07/why-do-openai-gpt2-weights-beat-mine-3-overtraining)，能不能拉近距离？结果看，恐怕对 IFT 评测没什么帮助（虽然也许有点苗头）。不过在测试损失这项评测上，倒是帮了大忙。
-   我在 IFT 测试里处理 [dropout](https://www.gilesthomas.com/2026/08/why-do-openai-gpt2-weights-beat-mine-4-ift-dropout) 的方式，可能让某些模型白占了便宜，另一些却吃了亏。我决定这项评测统一*不用* dropout。跟我的直觉相反，大多数模型用了它，成绩似乎都会变差，连预训练时*用过* dropout 的也不例外。尤其是 OpenAI 的权重，用了 dropout 就吃亏。要查清这件事，我觉得最保守的做法是往对它们有利的方向改（我的一部分模型也能受益）。

接下来我想查查训练数据。

各款 GPT-2 究竟用什么数据训练，至今没人公布过。我们知道的全来自[论文](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)，他们是这么说的：

> 我们重新抓取了一批网页，着重考虑文档质量。为此，我们只抓取经过人工挑选或筛选的网页。要靠人手过滤一次全网抓取的结果，成本会高得惊人。于是我们从社交平台 Reddit 入手，抓取了所有获得至少 3 点 karma 的外链所指向的网页。可以把这个分数当作一个粗略指标，看看其他用户是否觉得链接里的东西有意思、有教育意义，或者纯粹好笑。

他们把它叫作 WebText。有人试着复刻，做出了 [OpenWebText](https://skylion007.github.io/OpenWebTextCorpus/)。尽管他们尽量沿用了原来的做法，谁也不能保证两者真有多像。

我平时训练用的则是 [FineWeb](https://huggingface.co/datasets/HuggingFaceFW/fineweb)。这是个通用网页抓取数据集，没像上面那样只收 Reddit 上获赞帖子链接的内容，少了一道「精选」，不过已经清理过，明显的垃圾都剔除了。我一直觉得两者差不多。

万一我想错了呢？我决定试试，换更好的数据能不能练出更好的模型。

### 起点

下表列出了我到目前为止比较过的所有模型。「测试损失」是模型在那份留出数据上的交叉熵损失。「IFT 轮数」是微调了多少轮，验证损失才开始回升。「IFT 得分」是 GPT 5.5 给模型在我那份 Alpaca 测试集上的回答打的分，「IFT 排名」就按这个分数排。我把 OpenAI 的 small 模型加了粗，也放进了 OpenAI 的 medium 模型作参考。

|  | 测试损失 | IFT 轮数 | IFT 得分 | IFT 排名 |
| --- | --- | --- | --- | --- |
| **OpenAI 权重： medium** | 3.231442 | 2 | 43.75 | 1 |
| JAX，超量训练一个长轮次 | 3.324953 | 3 | 19.77 | 4 |
| JAX，超量训练两个常规轮次 | 3.326482 | 4 | 19.72 | 5 |
| JAX，有多头注意力偏置，不用 dropout | 3.418784 | 4 | 18.69 | 6 |
| JAX，无多头注意力偏置，不用 dropout | 3.420089 | 5 | 21.46 | 3 |
| JAX，无多头注意力偏置，启用 dropout | 3.476802 | 5 | 13.22 | 15 |
| **OpenAI 权重： small** | 3.499677 | 2 | 26.00 | 2 |
| `1xrtx3090-stacked-interventions` | 3.538161 | 4 | 13.77 | 14 |
| `8xa100m40-stacked-interventions-1` | 3.577761 | 4 | 10.76 | 18 |
| 云端 FineWeb, 8x A100 40 GiB | 3.673623 | 3 | 17.72 | 7 |
| `1xrtx3090-baseline` | 3.683835 | 4 | 15.74 | 8 |
| `8xa100m40-baseline` | 3.691526 | 3 | 14.19 | 13 |
| 云端 FineWeb, 8x H100 80 GiB | 3.724507 | 4 | 14.33 | 12 |
| 云端 FineWeb, 8x A100 80 GiB | 3.729900 | 3 | 11.34 | 17 |
| 云端 FineWeb, 8x B200 160 GiB | 3.771478 | 4 | 14.67 | 11 |
| 本地 FineWeb 训练 | 3.943522 | 5 | 12.31 | 16 |
| 本地 FineWeb-Edu 延长训练 | 4.134991 | 5 | 15.04 | 9 |
| 本地 FineWeb-Edu 训练 | 4.166892 | 5 | 14.99 | 10 |

想想看，OpenAI 的 small 模型比我的少了 3900 万个权重，测试数据跟它可能用过的训练数据差得也更远，这个测试损失算相当不错了。还有，赢过 OpenAI small 的那几个模型全是用 JAX 训练的，没有一个用 PyTorch。我的猜想是，纯属运气好，用 JAX 的那几个碰巧拿到了更好的初始权重。

真正拉开差距的是 IFT 得分。表里这次，OpenAI small 拿了 26.00 分，我最接近它的模型也只有 21.46 分，差了 4.5 分还多。

其他几次测试也一直有这个差距。GPT-2 small 总是领先我的模型。（当然，GPT-2 medium 赢了 GPT-2 small 和我所有的模型。它有我的模型两倍大，这倒不怎么意外。）

其实挺久以前，我就试过从数据质量入手改善模型表现。看表底，测试损失最差的是这两个：

-   「本地 FineWeb-Edu 训练」
-   「本地 FineWeb-Edu 延长训练」

看名字大概也猜到了，它们用的是 [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)，只收录 FineWeb 里最有「教育意义」的数据。两者的测试损失都很难看。考虑到测试集来自 FineWeb，倒也不奇怪。我以前就写过：

> 拿简·奥斯汀的作品训练模型，再拿 [Chuck Tingle](https://www.chucktingle.com/) 的作品考它，成绩肯定好不到哪儿去。

可话又说回来，GPT-2 也有这个问题，测试损失却完全过得去。

另一方面，这两个 FineWeb-Edu 模型在 IFT 评测上谈不上出色，排在它们前面的自家模型多得很，但表现似乎超出了它们的实力。尽管测试损失很差，我做过的历次 IFT 评测里，它们都能超过不少其他模型。

况且，它们是我最早训练的那批模型中的两个，那时候我还没花时间学怎么[优化超参数和训练循环](https://www.gilesthomas.com/2026/04/llm-from-scratch-32m-interventions-conclusion)。没做梯度裁剪，开着 dropout，批量大小就看「显卡里塞得下多少」，学习率既没设在合适的范围，也没在训练过程中做调度。

那么，用改进后的训练方法再跑一次 FineWeb-Edu，会不会好些？训练数据是不是还有别的调法值得试试？

### 计划

我决定用质量更好的数据练几个模型，看看会怎样。具体说，用我现在优化过的训练循环和超参数，分别在四种数据集上训练：

-   FineWeb-Edu。基本上重做一次「本地 FineWeb-Edu 训练」，只是训练设置更好了。用它检验「教育性越强，效果越好」的猜想。
-   FineWeb 和 FineWeb-Edu 各占一半。我读到过一种说法，训练大语言模型时放进相当比例的低质量数据，反倒*有好处*，因为有助于泛化。除了 FineWeb-Edu 再掺些 FineWeb，会不会既改善测试损失，又帮到 IFT 测试？
-   一份「精选」数据集，45% 来自 FineWeb，45% 来自 FineWeb-Edu，10% 来自[简单英语维基百科](https://simple.wikipedia.org/wiki/Main_Page)。完整版维基百科体量庞大，充斥着冷知识。简单英语版小得多，希望平均每个词元（token）能带来更多有用信息。刚好 Answer.ai [在 Hugging Face Hub 上放了一份快照](https://huggingface.co/datasets/answerdotai/simplewiki)。刻意往训练集里加进一批百科资料，能不能让模型在 IFT 评测里表现得更好？那里面有很多「《傲慢与偏见》是谁写的」之类的事实题。
-   OpenWebText。虽说我没把握它和原版 WebText 有多像，可既然现成就有，不拿来练一个比比看，好像有点傻。

每个模型我都打算用相应数据集里的 32 亿个词元训练。按 Chinchilla 的最优配比，我这批 1.63 亿参数的模型就该用这么多。如果结果有意思，往后我也许会考虑再练几个[超量训练](https://www.gilesthomas.com/2026/07/why-do-openai-gpt2-weights-beat-mine-3-overtraining)的模型。

我决定好歹讲点科学，事先登记几条预测：

-   只用 FineWeb-Edu 的模型，测试损失会挺差，但比我早先那批 FineWeb-Edu 模型好（90%）。IFT 评测也会比照测试损失推测的表现好（90%）。
-   50:50 混合版：我估计测试损失比只用 FineWeb 的那批 JAX 模型差（70%），但比 FineWeb-Edu 模型好（90%）。IFT 评测我拿不准，猜想也许介于两组之间（60%）。
-   我对精选数据集的 IFT 成绩寄予厚望，就算有 80% 的把握能拿到我所有模型里的第一名吧。至于测试损失，我估计跟各占一半的差不多，也许稍差一点（70%）。
-   OpenWebText 会考成什么样，我一点头绪都没有！可能更差，也可能更好。

结果如下。

### FineWeb-Edu 模型

当初练那两个模型的时候，我就准备好了一份[基于 FineWeb-Edu 的数据集](https://huggingface.co/datasets/gpjt/fineweb-edu-gpt2-tokens)。去年 12 月我生成它时，取的就是当时原始数据集里那份 100 亿词元的样本，按我的训练脚本需要的格式整理了一下（详见数据集说明卡）。

我用自己的 JAX 代码启动训练（这个系列的其他文章里用的也是它）：

```text
giles@poppy:~/Dev/jax-gpt2-from-scratch (main)$ XLA_PYTHON_CLIENT_MEM_FRACTION=0.95 uv run train.py full-llm-full-train-with-mha-output-bias-fineweb-edu datasets/ 2026-09-11 18:11:47.991583 Downloading dataset Fetching 4 files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 4/4 [00:00<00:00, 1772.93it/s] Download complete: : 0.00B [00:00, ?B/s]                                                                                                            | 0/4 [00:00<?, ?it/s] 2026-09-11 18:11:48.226273 Loading dataset into RAM Download complete: : 0.00B [00:00, ?B/s] 2026-09-11 18:16:29.507646 Creating model 2026-09-11 18:16:33.042509 Creating optimizer 2026-09-11 18:16:34.138990 Start train   0%|                                                                                                                                           | 0/33165 [00:00<?, ?it/s] 2026-09-11 18:17:38.486288 Saving checkpoint   1%|▌                                                                                                     | 173/33165 [13:22<39:17:03,  4.29s/it, loss=6.897, tps=21,201]
```

……还不到 40 小时，模型就练好了：

```text
Training complete in 142,912.226 seconds 2026-09-13 09:58:26.437276 Tokens seen: 3,260,252,160 2026-09-13 09:58:26.437284 Throughput: 22,813 tokens/second 2026-09-13 09:58:26.437302 Final train loss: 3.342 2026-09-13 09:58:26.437309 Done
```

我把最后一个检查点保存的 JAX safetensors 文件转成兼容我的 PyTorch 评测代码的格式，做了个冒烟测试，看看它会怎么续写「Every effort moves you」（每一次努力都让你……）。

```
每一次努力都让你更接近上帝的国，也更接近祂。
正如我们在……中所见
```

挺通顺，虽然宗教味浓得罕见！看来有戏。我跑了测试集评测：

```text
giles@perry:~/Dev/ddp-base-model-from-scratch (main)$ uv run test_loss.py datasets/ ../jax-gpt2-from-scratch/runs/full-llm-full-train-with-mha-output-bias-fineweb-edu/model.json ../jax-gpt2-from-scratch/runs/full-llm-full-train-with-mha-output-bias-fineweb-edu/checkpoints/latest/pytorch-model.safetensors Fetching 4 files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 4/4 [00:00<00:00, 2758.50it/s] 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 3200/3200 [03:52<00:00, 13.74it/s] Loss against our test dataset: 3.632900
```

相当不错。它的测试损失优于我所有没优化超参数的模型，又不及所有*优化过*超参数、用 FineWeb 训练的模型。比旧的 FineWeb-Edu 模型好，跟我预测的一样。它还胜过了没优化的 FineWeb 模型，这也太合情合理了。我居然没猜到它恰好会落在这个位置，想想都觉得自己傻 :-)

我决定把 IFT 评测留到最后，好把这几次实验的模型放在一起考。于是先把[这个模型上传到 Hugging Face](https://huggingface.co/gpjt/jax-with-mha-bias-fineweb-edu)，再练下一个。

### FineWeb 和 FineWeb-Edu 各占一半

我新建了一个[代码库](https://github.com/gpjt/prepare-llm-training-dataset)，里面有个[专门按我的训练设置准备数据集的脚本](https://github.com/gpjt/prepare-llm-training-dataset/blob/9231eb0ec1d1473663cfa892f7a0c0b241fed355/prepare-dataset.py)。你在配置里指定几个源数据集，写清楚怎么处理、怎么混合，脚本就会把符合要求的新数据集上传到 Hugging Face Hub。

比如，FineWeb 和 FineWeb-Edu 各占一半的配置长这样：

```json
{     "seed": 42,     "tokens_desired": 10000000000,     "upload_dataset_name": "gpjt/fw-fwedu-5050-gpt2-tokens",     "sources": [         {             "name": "FineWeb",             "hf_id": "HuggingFaceFW/fineweb",             "hf_name": "sample-10BT",             "hf_split": "train",             "item_field": "text",             "weight": 50         },         {             "name": "FineWeb-Edu",             "hf_id": "HuggingFaceFW/fineweb-edu",             "hf_name": "sample-10BT",             "hf_split": "train",             "item_field": "text",             "weight": 50         }     ] }
```

脚本的做法很简单：根据各项 `weight` 和 `tokens_desired` 算出每个来源要取多少词元，把各来源的条目打乱，再循环处理，直到输出里存够所需的词元数，或者略有超出。每轮循环都看哪个来源离应占的份额差得最远，从那里取一条，切成词元，追加到输出里。

用这份 50:50 配置跑了一遍，看来没问题：

```text
giles@perry:~/Dev/prepare-llm-training-dataset (main)$ uv run prepare-dataset.py runs/fw-fwedu-5050/ Resolving data files: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████| 27468/27468 [00:00<00:00, 89875.56it/s] Loading dataset shards: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████| 102/102 [00:00<00:00, 133.75it/s] Resolving data files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 2410/2410 [00:00<00:00, 87461.48it/s] Loading dataset shards: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████| 98/98 [00:00<00:00, 200.09it/s] 2026-09-13 20:13:22.000187: Generating dataset; per-source counts 2026-09-13 20:13:22.000217: FineWeb: 5,000,000,000 2026-09-13 20:13:22.000221: FineWeb-Edu: 5,000,000,000 FineWeb: 100%|████████████████████████████████████████████████████████████████████████████████████████████████▉| 4999999705/5000000000 [1:01:33<00:00, 1353639.33token/s] FineWeb-Edu: 5000000363token [1:01:33, 1353639.47token/s] 2026-09-13 21:14:55.747239:  Done generating tokens 2026-09-13 21:14:55.748480: FineWeb: 4,999,999,705 / 5,000,000,000 (1.000, 1 iterators) 2026-09-13 21:14:55.748487: FineWeb-Edu: 5,000,000,363 / 5,000,000,000 (1.000, 1 iterators) 2026-09-13 21:14:55.748489: Total: 10,000,000,068 2026-09-13 21:14:55.748491: Catting... 2026-09-13 21:16:29.565152: Catted into a tensor of shape torch.Size([10000000068]) 2026-09-13 21:16:29.566663: Saving... 2026-09-13 21:16:36.006267: Saved 2026-09-13 21:16:36.009413: Uploading to gpjt/fw-fwedu-5050-gpt2-tokens Processing Files (1 / 1)      : 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 20.0GB / 20.0GB,  117MB/s New Data Upload               : 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 14.6GB / 14.6GB, 98.1MB/s   ...du-5050/train.safetensors: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 20.0GB / 20.0GB 2026-09-13 21:17:59.545875: Done
```

两边几乎正好各占一半，脚本把[这份数据集存到了 Hugging Face](https://huggingface.co/datasets/gpjt/fw-fwedu-5050-gpt2-tokens-DEPRECATED)。

我又跑了[一个脚本检查数据是否合理](https://github.com/gpjt/prepare-llm-training-dataset/blob/15331678ebd5149fc89563e940096193792dfb07/check-dataset.py)。看起来不错，该启动训练了：

```text
giles@perry:~/Dev/jax-gpt2-from-scratch (main)$ XLA_PYTHON_CLIENT_MEM_FRACTION=0.90 uv run train.py full-llm-full-train-with-mha-output-bias-fw-fwedu-5050 datasets/ 2026-09-13 21:20:59.880918 Downloading dataset Fetching 2 files: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 2/2 [01:13<00:00, 36.70s/it] Download complete: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████| 20.0G/20.0G [01:13<00:00, 1.24GB/s] 2026-09-13 21:22:13.521745 Loading dataset into RAM Download complete: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████| 20.0G/20.0G [01:13<00:00, 272MB/s] 2026-09-13 21:22:33.787720 Creating model 2026-09-13 21:22:35.501063 Creating optimizer 2026-09-13 21:22:36.043837 Start train   0%|                                                                                                                                           | 0/33165 [00:00<?, ?it/s] 2026-09-13 21:23:11.437206 Saving checkpoint   0%|                                                                                                       | 26/33165 [02:20<38:07:05,  4.14s/it, loss=9.308, tps=18,246]
```

这次跑在我平时用的工作站 `perry` 上。与此同时，我在训练机 `poppy` 上启动了下面要讲的「精选」模型训练。为了好写，这里还是分开说。

跑了大约一个小时，家里断电了。我猜，烘干机在转，车在充电，水壶在烧水，电炉开着，还有两台机器在训练模型，家里的电路大概有点吃不消……以后这可麻烦了，尤其是我要按计划给 `poppy` 装上多块显卡的话。

不过眼下还好，合上断路器，重新启动训练，电路就撑住了。

又过了大约 40 小时：

```text
Training complete in 136,060.457 seconds 2026-09-15 12:05:26.432638 Tokens seen: 3,227,516,928 2026-09-15 12:05:26.432642 Throughput: 23,721 tokens/second 2026-09-15 12:05:26.432650 Final train loss: 3.793 2026-09-15 12:05:26.432653 Done
```

（注意，像这样重启过的训练，最后报的数字只包括重启之后那一段。）

我把结果转成兼容 PyTorch 的张量，做了冒烟测试：

```
每一次努力都让你转向别的选择——其实，连这点力气都不值得花。只要做
```

看着不错！该测损失了：

```text
giles@perry:~/Dev/ddp-base-model-from-scratch (main)$ uv run test_loss.py datasets/ ../jax-gpt2-from-scratch/runs/full-llm-full-train-with-mha-output-bias-fw-fwedu-5050/model.json ../jax-gpt2-from-scratch/runs/full-llm-full-train-with-mha-output-bias-fw-fwedu-5050/checkpoints/latest/pytorch-model.safetensors Fetching 4 files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 4/4 [00:00<00:00, 1192.07it/s] 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 3200/3200 [03:53<00:00, 13.72it/s] Loss against our test dataset: 3.462454
```

我预测它会输给只用 FineWeb 的那批 JAX 模型，差不多猜中了，只有一个例外：它赢了那批里最差的「JAX，无多头注意力偏置，启用 dropout」。它其实比我预想的还好。

看来这个模型有希望。[上传到 Hugging Face](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED)，接下来看下一个。

### 「精选」数据集

有了准备数据集的脚本，配置起来很容易：

```json
{     "seed": 42,     "tokens_desired": 10000000000,     "upload_dataset_name": "gpjt/fw-fwedu-simplewiki-gpt2-tokens",     "sources": [         {             "name": "FineWeb",             "hf_id": "HuggingFaceFW/fineweb",             "hf_name": "sample-10BT",             "hf_split": "train",             "item_field": "text",             "weight": 45         },         {             "name": "FineWeb-Edu",             "hf_id": "HuggingFaceFW/fineweb-edu",             "hf_name": "sample-10BT",             "hf_split": "train",             "item_field": "text",             "weight": 45         },         {             "name": "Simple English Wikipedia",             "hf_id": "answerdotai/simplewiki",             "hf_name": "articles",             "hf_split": "train",             "item_field": "md",             "weight": 10         }     ] }
```

跑得很顺利：

```text
giles@perry:~/Dev/prepare-llm-training-dataset (main)$ uv run prepare-dataset.py runs/fw-fwedu-simplewiki/ Resolving data files: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████| 27468/27468 [00:00<00:00, 90196.13it/s] Loading dataset shards: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████| 102/102 [00:00<00:00, 358.90it/s] Resolving data files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 2410/2410 [00:00<00:00, 88254.11it/s] Loading dataset shards: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████| 98/98 [00:00<00:00, 589.23it/s] 2026-09-13 18:59:04.106327: Generating dataset; per-source counts 2026-09-13 18:59:04.106387: FineWeb: 4,500,000,000 2026-09-13 18:59:04.106407: FineWeb-Edu: 4,500,000,000 2026-09-13 18:59:04.106422: Simple English Wikipedia: 1,000,000,000 FineWeb: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████▉| 4499997964/4500000000 [59:41<00:00, 1256362.56token/s] FineWeb-Edu: 4500000607token [59:41, 1256363.31token/s] Simple English Wikipedia: 1000002889token [59:41, 279192.58token/s] 2026-09-13 19:58:45.874744:   Done generating tokens 2026-09-13 19:58:45.876043: FineWeb: 4,499,997,964 / 4,500,000,000 (1.000, 1 iterators) 2026-09-13 19:58:45.876048: FineWeb-Edu: 4,500,000,607 / 4,500,000,000 (1.000, 1 iterators) 2026-09-13 19:58:45.876052: Simple English Wikipedia: 1,000,002,889 / 1,000,000,000 (1.000, 6 iterators) 2026-09-13 19:58:45.876054: Total: 10,000,001,460 2026-09-13 19:58:45.876056: Catting... 2026-09-13 20:00:18.811748: Catted into a tensor of shape torch.Size([10000001460]) 2026-09-13 20:00:18.813169: Saving... 2026-09-13 20:00:22.773873: Saved 2026-09-13 20:00:22.773936: Uploading to gpjt/fw-fwedu-simplewiki-gpt2-tokens Processing Files (1 / 1)      : 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 20.0GB / 20.0GB,  143MB/s New Data Upload               : 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 19.8GB / 19.8GB,  142MB/s   ...plewiki/train.safetensors: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 20.0GB / 20.0GB 2026-09-13 20:01:59.270021: Done
```

输出里有个地方值得留意，简单英语维基百科那一项写着「6 iterators」。脚本拼数据时，如果某个来源的条目用完了，就从头再遍历一次（换个随机种子打乱，顺序就不同了）。「6 iterators」是说一共建了 6 次迭代器，脚本开头建一次，后来又建了五次。也就是说，在这份数据集里，简单英语维基百科重复了五到六遍（过采样）。

这可不是坏事！据我读到的资料，在大语言模型的训练数据集里，对教育性很强的内容做过采样其实相当常见。再说，脚本生成了 100 亿个词元，这次训练只用其中的 32 亿，所以这部分内容只会出现一到两遍。恐怕要等到真用这份数据集做超量训练时，重复的影响才会显现。

总之，我检查了[上传的数据集](https://huggingface.co/datasets/gpjt/fw-fwedu-simplewiki-gpt2-tokens-DEPRECATED)，开头几条明显来自 FineWeb、FineWeb-Edu 和简单英语维基百科。

可以开始训练了：

```text
giles@poppy:~/Dev/jax-gpt2-from-scratch (main)$ XLA_PYTHON_CLIENT_MEM_FRACTION=0.95 uv run train.py full-llm-full-train-with-mha-output-bias-fw-fwedu-simplewiki datasets/ 2026-09-13 20:24:48.037024 Downloading dataset Downloading (incomplete total...): 0.00B [00:00, ?B/s]                                                                                                                   Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.            | 0/2 [00:00<?, ?it/s] WARNING:huggingface_hub.utils._http:Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads. Fetching 2 files: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 2/2 [02:51<00:00, 85.85s/it] Download complete: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████| 20.0G/20.0G [02:51<00:00, 435MB/s] 2026-09-13 20:27:39.934884 Loading dataset into RAM Download complete: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████| 20.0G/20.0G [02:51<00:00, 116MB/s] 2026-09-13 20:31:20.492877 Creating model 2026-09-13 20:31:24.054143 Creating optimizer 2026-09-13 20:31:25.100832 Start train   0%|                                                                                                                                           | 0/33165 [00:00<?, ?it/s] 2026-09-13 20:32:29.650379 Saving checkpoint   0%|▎                                                                                                     | 107/33165 [08:38<39:05:39,  4.26s/it, loss=7.631, tps=20,293]
```

这次训练也被前面那场停电打断了，好在能从检查点接着跑。

又过了 22 小时，程序崩了，报的错我[以前见过](https://www.gilesthomas.com/2026/08/chinchilla-check)：

```text
jax.errors.JaxRuntimeError: INTERNAL: CUDA error: Failed to end stream capture: CUDA_ERROR_STREAM_CAPTURE_INVALIDATED: operation failed due to a previous error during capture [executable_name='jit_train_step']
```

上次我只当是偶发怪事，没再管。这次多查了一下。我注意到，`perry` 上从来没出过这个问题，倒是 `poppy` 上似乎容易遇到，而 `poppy` 装的 CUDA 和英伟达驱动版本都旧些。会不会是这个原因？我决定下次开新任务前把它们升一下级，眼下先从最近的检查点继续跑。（遇到同样错误的朋友可以参考：升级后再没出现过，值得一试。）

这回顺利跑完了：

```text
Training complete in 59,564.515 seconds 2026-09-15 15:56:52.909888 Tokens seen: 1,367,212,032 2026-09-15 15:56:52.909894 Throughput: 22,953 tokens/second 2026-09-15 15:56:52.909912 Final train loss: 3.332 2026-09-15 15:56:52.909959 Done
```

同样，这些数字只涵盖最后一次重启之后的部分。

我把模型复制到 `perry`，转成兼容我的 PyTorch 代码的格式，做了冒烟测试：

```
每一次努力都让你借着空气移动，因为它会让你成为更出色的运动员，让你的身体变得更高大、更强壮
```

还算连贯。该测损失了：

```text
giles@perry:~/Dev/ddp-base-model-from-scratch (main)$ uv run test_loss.py datasets/ ~/Dev/jax-gpt2-from-scratch/runs/full-llm-full-train-with-mha-output-bias-fw-fwedu-simplewiki/model.json ~/Dev/jax-gpt2-from-scratch/runs/full-llm-full-train-with-mha-output-bias-fw-fwedu-simplewiki/checkpoints/latest/pytorch-model.safetensors Fetching 4 files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 4/4 [00:00<00:00, 1007.64it/s] 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 3200/3200 [03:57<00:00, 13.48it/s] Loss against our test dataset: 3.542460
```

又跟我预测的一致。比只用 FineWeb 的 JAX 模型差，连最好的 PyTorch 模型 `1xrtx3090-stacked-interventions` 也没赢过，也输给了 50:50 混合版，不过胜过了 FineWeb-Edu 模型。

我把它[上传到 Hugging Face](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-simplewiki-DEPRECATED)，接下来要练的，本来应该是这组实验的最后一个模型。

### 用 OpenWebText 训练

配置同样简单：

```json
{     "seed": 42,     "tokens_desired": 10000000000,     "upload_dataset_name": "gpjt/openwebtext-gpt2-tokens",     "sources": [         {             "name": "OpenWebText",             "hf_id": "Skylion007/openwebtext",             "hf_name": "plain_text",             "hf_split": "train",             "item_field": "text",             "weight": 50         }     ] }
```

……构建和上传都很顺利（耗时还少多了。不知为什么，从单个数据集随机抽样，比从两三个里面抽快）：

```text
giles@perry:~/Dev/prepare-llm-training-dataset (main)$ uv run prepare-dataset.py runs/openwebtext/ Resolving data files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████| 80/80 [00:00<00:00, 32723.26it/s] Resolving data files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████| 80/80 [00:00<00:00, 97940.55it/s] Loading dataset shards: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████| 80/80 [00:00<00:00, 1200.13it/s] 2026-09-15 13:16:47.622617: Generating dataset; per-source counts 2026-09-15 13:16:47.622645: OpenWebText: 10,000,000,000 Resolving data files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████| 80/80 [00:00<00:00, 45602.65it/s] Resolving data files: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████| 80/80 [00:00<00:00, 67650.06it/s] Loading dataset shards: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████| 80/80 [00:00<00:00, 307.11it/s] OpenWebText: 10000000024token [31:46, 5246208.64token/s] 2026-09-15 13:48:33.761350:   Done generating tokens 2026-09-15 13:48:33.762021: OpenWebText: 10,000,000,024 / 10,000,000,000 (1.000, 2 iterators) 2026-09-15 13:48:33.762026: Total: 10,000,000,024 2026-09-15 13:48:33.762028: Catting... 2026-09-15 13:49:33.115508: Catted into a tensor of shape torch.Size([10000000024]) 2026-09-15 13:49:33.115923: Saving... 2026-09-15 13:49:36.365978: Saved 2026-09-15 13:49:36.366027: Uploading to gpjt/openwebtext-gpt2-tokens Processing Files (0 / 1)      : 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████▉| 20.0GB / 20.0GB,  147MB/s New Data Upload               : 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████| 19.9GB / 19.9GB,  147MB/s   ...webtext/train.safetensors: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████▉| 20.0GB / 20.0GB 2026-09-15 13:51:16.202890: Done
```

注意，这里也得过采样，就是那句「2 iterators」。OpenWebText 解压后约 40 GiB，换算成 GPT-2 词元大概有 100 亿个，估计还差一点儿。同样，考虑到我只打算用开头的 32 亿个词元，我觉得没什么关系。

我对刚上传的 [Hugging Face 数据集](https://huggingface.co/datasets/gpjt/openwebtext-gpt2-tokens)跑了检查脚本，一切正常，可以训练了。

我先用 `sudo pacman -Syu` 升级了 `poppy`，看看能不能解决上次训练遇到的怪错（前面说过，看来确实有用），然后启动训练：

```text
giles@poppy:~/Dev/jax-gpt2-from-scratch (main)$ XLA_PYTHON_CLIENT_MEM_FRACTION=0.95 uv run train.py full-llm-full-train-with-mha-output-bias-openwebtext datasets/ 2026-09-15 16:42:32.606185 Downloading dataset Fetching 2 files: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 2/2 [00:00<00:00, 941.38it/s] Download complete: : 0.00B [00:00, ?B/s]                                                                                                            | 0/2 [00:00<?, ?it/s] 2026-09-15 16:42:32.879987 Loading dataset into RAM Download complete: : 0.00B [00:00, ?B/s] 2026-09-15 16:45:40.438791 Creating model 2026-09-15 16:45:43.840269 Creating optimizer 2026-09-15 16:45:44.848351 Start train   0%|                                                                                                                                           | 0/33165 [00:00<?, ?it/s] 2026-09-15 16:46:50.632075 Saving checkpoint   1%|█                                                                                                     | 332/33165 [24:33<38:45:54,  4.25s/it, loss=6.623, tps=22,154]
```

跑了大约 31 小时，又崩了。这次怪我自己犯傻：`poppy` 的硬盘比较小，空间被我用光了。我腾出空间，从最近的检查点重启，这次跑完了：

```text
Training complete in 33,927.995 seconds 2026-09-17 11:25:10.835989 Tokens seen: 779,747,328 2026-09-17 11:25:10.835994 Throughput: 22,982 tokens/second 2026-09-17 11:25:10.836012 Final train loss: 3.165 2026-09-17 11:25:10.836018 Done
```

我把模型转成 PyTorch 格式，做了冒烟测试：

```
每一次努力都带你走过各个阶段，所以这并非全貌。

我相信你的故事曾经
```

……看着挺像样，该评测测试损失了：

```text
giles@perry:~/Dev/ddp-base-model-from-scratch (main)$ uv run test_loss.py datasets/ ~/Dev/jax-gpt2-from-scratch/runs/full-llm-full-train-with-mha-output-bias-openwebtext/model.json ~/Dev/jax-gpt2-from-scratch/runs/full-llm-full-train-with-mha-output-bias-openwebtext/checkpoints/latest/pytorch-model.safetensors Fetching 4 files: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 4/4 [00:00<00:00, 674.76it/s] 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 3200/3200 [03:59<00:00, 13.37it/s] Loss against our test dataset: 4.045255
```

这组实验里最差的成绩！除了早先没优化超参数的那两个 FineWeb-Edu 模型，它比我迄今练过的所有模型都差。

初稿写到这里就直奔结果了，可故事还没完……

### 测试集污染

GPT-6 Astra 真是*不依不饶*。这系列文章每次发表前，我都会请[由多个大语言模型组成的编委会](https://www.gilesthomas.com/2026/07/ai-use)挑挑毛病。GPT-6 Astra 看完文字，居然还顺着链接去检查了代码，真让它找到了问题。

回头看再明显不过了：我构建新数据集的代码很可能把理论上留出来的测试集也收了进去。测试集是这么来的：[去年 12 月](https://www.gilesthomas.com/2025/12/llm-from-scratch-28-training-a-base-model-from-scratch)我下载了 FineWeb 的 100 亿词元样本，划出 99% 训练，1% 做「验证」。验证部分大约有 1 亿个词元，训练期间实际做验证只用开头约 1900 万个。于是我（多少有点随意地）从第 5000 万个词元的位置开始，另取约 1900 万个当测试集。

可我生成新数据集的代码直接从完整的 FineWeb 百亿词元样本里随机抽取，根本没有什么能拦住它抽到旧验证集里的数据！也就是说，新做的「精选」和「50:50」数据集很可能都含有至少一部分测试数据，原本训练时不该让模型见到这些数据。

再一想，问题可能还要严重。FineWeb-Edu 是 FineWeb 的子集。我现有的 FineWeb-Edu 数据集来自 Hugging Face 上原版的百亿词元样本，所以也可能包含我放进测试集的文档。

先弄清问题有多大。我写了[一个脚本](https://github.com/gpjt/prepare-llm-training-dataset/blob/4ddd27b787ce3574e217d476ee6878578b27749e/generate-forbidden-doc-hashes.py)，输入「禁用」数据集及其分区。脚本假定数据都放在一个由 GPT-2 词元组成的大张量里，我的数据集全是这个格式。它按文本结束标记切分，为切出来的每份「文档」计算哈希值和词元数。也可以只看其中一段，从位置 p 开始取 n 个词元。这时脚本会为片段内的文档以及跨过片段起点或终点的文档生成哈希值和长度。

我先用它给整个验证集（即 [`gpjt/fineweb-gpt2-tokens`](https://huggingface.co/datasets/gpjt/fineweb-gpt2-tokens) 的验证分区）生成哈希值清单，再用[第二个脚本](https://github.com/gpjt/prepare-llm-training-dataset/blob/4ddd27b787ce3574e217d476ee6878578b27749e/check-training-set-for-contamination.py)检查各个训练集和验证集本身，看看污染有多严重。结果如下：

| **数据集** | **分区** | **与验证集重叠的词元占验证集的比例** |
| --- | --- | --- |
| `gpjt/fineweb-gpt2-tokens` | validation | 102163003 / 102163003 个词元 (100.00%) |
| `gpjt/fineweb-gpt2-tokens` | train | 636166 / 102163003 个词元 (0.62%) |
| `gpjt/fineweb-edu-gpt2-tokens` | train | 672189 / 102163003 个词元 (0.66%) |
| `gpjt/fw-fwedu-5050-gpt2-tokens` | train | 49224580 / 102163003 个词元 (48.18%) |
| `gpjt/fw-fwedu-simplewiki-gpt2-tokens` | train | 44233824 / 102163003 个词元 (43.30%) |
| `gpjt/openwebtext-gpt2-tokens` | train | 212 / 102163003 个词元 (0.00%) |

也就是说：

-   验证集被自己「污染」了 100%，正好用来确认检查方法没出什么大岔子。
-   `gpjt/fineweb-gpt2-tokens` 的训练集有少量污染，我觉得不算多。有污染这件事本身就挺有意思。我想这一定是因为原始数据集里有重复文档，有些副本碰巧分到了训练和验证两个分区。
-   `gpjt/fineweb-edu-gpt2-tokens` 的污染程度也低得让我松了口气。
-   可 `gpjt/fw-fwedu-5050-gpt2-tokens` 和 `gpjt/fw-fwedu-simplewiki-gpt2-tokens` 看来都出了问题。两个训练集各自都收进了超过 40% 的验证及测试数据。
-   不出所料，`gpjt/openwebtext-gpt2-tokens` 几乎没受污染。看起来也许有一篇文档碰巧让 OpenWebText 和 FineWeb 都抓到了，又恰好落在我用来验证的那部分 FineWeb 里。

不过，这些数字看着吓人（至少对 50:50 和精选数据集来说是这样），却不完全是我要看的。它们反映的是整个验证集有多少出现在完整的训练集里。我真正关心的是，*测试集*（验证分区里从第 5000 万个词元的位置开始的约 1900 万个词元）有多少出现在我实际拿去训练的那部分数据里，也就是各训练集开头约 32 亿个词元里。

我重新跑了一遍脚本，只给测试集生成哈希值，又重跑污染检查脚本，让它只看训练词元里相应的那一段，得到下面的结果：

| **数据集** (仅前 32 亿个词元) | **分区** | **与测试集重叠的词元占测试集的比例** |
| --- | --- | --- |
| `gpjt/fineweb-gpt2-tokens` | train | 26557 / 19632681 个词元 (0.14%) |
| `gpjt/fineweb-edu-gpt2-tokens` | train | 32079 / 19632681 个词元 (0.16%) |
| `gpjt/fw-fwedu-5050-gpt2-tokens` | train | 2986889 / 19632681 个词元 (15.21%) |
| `gpjt/fw-fwedu-simplewiki-gpt2-tokens` | train | 2682430 / 19632681 个词元 (13.66%) |
| `gpjt/openwebtext-gpt2-tokens` | train | 无 |

显然有问题，至少 `gpjt/fw-fwedu-5050-gpt2-tokens` 和 `gpjt/fw-fwedu-simplewiki-gpt2-tokens` 肯定有。两个模型训练时都见过相当一部分测试集，测试损失的评测结果往好了说也很可疑。

我决定把这两个模型从头再练一遍，看看损失怎样。要是差别很大，我就接着查 `gpjt/fineweb-gpt2-tokens` 和 `gpjt/fineweb-edu-gpt2-tokens` 那点小得多的污染有多大风险。要是差别很小，我就不太担心了。

我扩展了[准备数据集的脚本](https://github.com/gpjt/prepare-llm-training-dataset/blob/6dcaa02f5019a78631567748872dd8fdcfc7c35f/prepare-dataset.py)，可以在配置文件里指定 `forbidden_dataset`。源数据集里凡是与禁用文档匹配的文档，一律不写入输出。接着我更新了 `gpjt/fw-fwedu-5050-gpt2-tokens` 和 `gpjt/fw-fwedu-simplewiki-gpt2-tokens` 的配置，禁用 `gpjt/fineweb-gpt2-tokens` 的整个验证分区，重新生成了这两个数据集。更新后的版本在[这里](https://huggingface.co/datasets/gpjt/fw-fwedu-5050-gpt2-tokens)和[这里](https://huggingface.co/datasets/gpjt/fw-fwedu-simplewiki-gpt2-tokens)。用污染检查脚本查过，都干净了。

然后我把两个模型的训练从头到尾又跑了一遍。无污染的 50:50 混合版在[这里](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050)，精选版在[这里](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-simplewiki)。

好消息来了：在测试损失这项评测上，两个模型居然都比用受污染数据练出的对应版本*稍好一点儿*：

| **模型** | **是否污染** | **测试损失** |
| --- | --- | --- |
| JAX，FineWeb/FineWeb-Edu 50:50 | 否 | 3.449257 |
| JAX，FineWeb/FineWeb-Edu 50:50 | 是 | 3.462454 |
| JAX，精选 | 否 | 3.534068 |
| JAX，精选 | 是 | 3.542460 |

我想到了几种可能。也许像这样只有 1.63 亿参数的小模型压根儿没从测试集里学到东西。也许受污染的模型确实学到了一些东西，可在去掉污染的版本里，替补进来的数据出于某种原因更适合训练，好处抵过了前者的收益，至少按损失看是这样。

不管怎么说，我觉得，训练时见过超过 10% 的测试数据，影响都这么小，见过不到 0.2% 的影响只会更小，忽略就好。这批实验里的 FineWeb-Edu 模型，以及我以前只用 FineWeb 练的所有模型，都属于后一种情况。

这消息太好了！我不用把所有实验推倒重来了。

下文我会把有污染和没污染的模型的数字和结果都列出来，有好几个地方挺有意思。以后的文章就不列有污染的了。

那么，终于可以仔细看看最后的结果了！

### 结果

我觉得，先把所有测试损失放在一起看看很有必要。下表加粗的是新模型：

|  | 测试损失 |
| --- | --- |
| OpenAI 权重： medium | 3.231442 |
| JAX，超量训练一个长轮次 | 3.324953 |
| JAX，超量训练两个常规轮次 | 3.326482 |
| JAX，有多头注意力偏置，不用 dropout | 3.418784 |
| JAX，无多头注意力偏置，不用 dropout | 3.420089 |
| **JAX，FineWeb/FineWeb-Edu 50:50 （无污染）** | 3.449257 |
| **JAX，FineWeb/FineWeb-Edu 50:50 （有污染）** | 3.462454 |
| JAX，无多头注意力偏置，启用 dropout | 3.476802 |
| OpenAI 权重： small | 3.499677 |
| **JAX，精选 （无污染）** | 3.534068 |
| `1xrtx3090-stacked-interventions` | 3.538161 |
| **JAX，精选 （有污染）** | 3.542460 |
| `8xa100m40-stacked-interventions-1` | 3.577761 |
| **JAX，FineWeb-Edu** | 3.632900 |
| 云端 FineWeb, 8x A100 40 GiB | 3.673623 |
| `1xrtx3090-baseline` | 3.683835 |
| `8xa100m40-baseline` | 3.691526 |
| 云端 FineWeb, 8x H100 80 GiB | 3.724507 |
| 云端 FineWeb, 8x A100 80 GiB | 3.729900 |
| 云端 FineWeb, 8x B200 160 GiB | 3.771478 |
| 本地 FineWeb 训练 | 3.943522 |
| **JAX，openwebtext** | 4.045255 |
| 本地 FineWeb-Edu 延长训练 | 4.134991 |
| 本地 FineWeb-Edu 训练 | 4.166892 |

我看有一点很清楚：在新模型里，训练配方里 FineWeb 越多，这项评测就做得越好。也许实验前做预测时，我潜意识里已经这么想了。可回头看这也太明显了，我居然没明说，真傻！

不过，这倒揭示了一件有趣的事。照论文里的描述，OpenAI 训练 GPT-2 用的无论是什么数据，跟 FineWeb 都不太像。它*很可能*更像 OpenWebText，可偏偏用 OpenWebText 练的模型在这项测试里表现最差。如果真更像 OpenWebText，那就一定还有别的因素在起作用。

先放一放。最初引出这一大堆工作的 IFT 测试，结果又如何？

我给所有新模型生成了一组 IFT 回答，把它们和上表里所有其他模型的回答一起交给 GPT 5.5 打分，发现我有个新模型的分数相当接近原版 GPT-2 small 权重！于是我又让它评了四次，好取个平均。

结果如下。「IFT 得分」是评委五次打分的平均值，「IFT 排名」按这个平均分排。「IFT 轮数」来自最初生成回答的脚本。

|  | 测试损失 | IFT 轮数 | IFT 得分 | IFT 排名 |
| --- | --- | --- | --- | --- |
| OpenAI 权重： medium | 3.231442 | 2 | 42.36 | 1 |
| JAX，超量训练一个长轮次 | 3.324953 | 3 | 18.67 | 7 |
| JAX，超量训练两个常规轮次 | 3.326482 | 4 | 18.71 | 6 |
| JAX，有多头注意力偏置，不用 dropout | 3.418784 | 4 | 17.90 | 8 |
| JAX，无多头注意力偏置，不用 dropout | 3.420089 | 5 | 20.50 | 4 |
| **JAX，FineWeb/FineWeb-Edu 50:50 （无污染）** | 3.449257 | 4 | 17.69 | 9 |
| **JAX，FineWeb/FineWeb-Edu 50:50 （有污染）** | 3.462454 | 4 | 19.30 | 5 |
| JAX，无多头注意力偏置，启用 dropout | 3.476802 | 5 | 13.02 | 21 |
| OpenAI 权重： small | 3.499677 | 2 | 25.19 | 2 |
| **JAX，精选 （无污染）** | 3.534068 | 4 | 16.63 | 10 |
| `1xrtx3090-stacked-interventions` | 3.538161 | 4 | 13.51 | 19 |
| **JAX，精选 （有污染）** | 3.542460 | 4 | 13.58 | 18 |
| `8xa100m40-stacked-interventions-1` | 3.577761 | 4 | 10.19 | 24 |
| **JAX，FineWeb-Edu** | 3.632900 | 4 | 24.56 | 3 |
| 云端 FineWeb, 8x A100 40 GiB | 3.673623 | 3 | 16.59 | 11 |
| `1xrtx3090-baseline` | 3.683835 | 4 | 15.15 | 12 |
| `8xa100m40-baseline` | 3.691526 | 3 | 13.64 | 16 |
| 云端 FineWeb, 8x H100 80 GiB | 3.724507 | 4 | 13.59 | 17 |
| 云端 FineWeb, 8x A100 80 GiB | 3.729900 | 3 | 10.79 | 23 |
| 云端 FineWeb, 8x B200 160 GiB | 3.771478 | 4 | 13.70 | 15 |
| 本地 FineWeb 训练 | 3.943522 | 5 | 11.87 | 22 |
| **JAX，openwebtext** | 4.045255 | 4 | 13.28 | 20 |
| 本地 FineWeb-Edu 延长训练 | 4.134991 | 5 | 14.29 | 14 |
| 本地 FineWeb-Edu 训练 | 4.166892 | 5 | 14.69 | 13 |

想看每次的完整分数，可以翻到[下方附录](#appendix-all-ift-judge-runs)。

最初让我吃了一惊、决定让大语言模型评委多打几次分的，是「JAX，FineWeb-Edu」的成绩。第一次它拿了 24.35 分，OpenAI small 权重是 24.93 分。差得这么少，我都怀疑再评一次它能不能反超。可接下来四次，它每次都低于 OpenAI 的模型，有几次差距还拉大了一点。

那么，FineWeb-Edu 就稳操胜券了吗？也许吧。把有污染和没污染的模型配成对看，会发现一件有趣的事。50:50 混合版，用受污染数据集训练的得了 19.30 分，用干净数据集训练的得了 17.69 分，相差 1.61 分。「精选」数据集就更有意思了：没污染的 16.63 分，有污染的 13.58 分，相差 3.05 分。

别忘了，这里说的污染，指模型在训练时有没有见过留出的测试集。用那份测试集测损失时，这是个问题，跟 IFT 测试却完全是两回事。

从 IFT 的角度看，每一对里，有污染和没污染的模型见到的训练数据，至少理论上质量基本一样。实际上，没污染的那次训练看到的数据几乎一样，顺序也几乎一样，只是略去了一些条目，又在末尾补进一些。

这组实验要看的是数据质量怎样影响 IFT 测试集上的成绩。可对精选模型来说，一个按理跟数据质量无关的变动，就让成绩差了 3.05 分！

如果数据质量相同，光是换一批训练数据就能让 IFT 分数变这么多，我们就更难断定，数据质量到底有没有产生我们想找的那种效果。

话说回来，FineWeb-Edu 模型拿了 24.56 分，比我其他模型里最接近它的 20.50 分高出 4.06 分，超过了两个精选模型之间的 3.05 分。还得注意，得 20.50 分的是「JAX，无多头注意力偏置，不用 dropout」，架构有点不同，多头注意力模块的输出投影没有偏置。更合适的对照也许是「JAX，有多头注意力偏置，不用 dropout」。它得了 17.90 分，这一比可就足足差了 6.66 分。

我想，要是不拿不同数据集、不同配比做大量训练，每次换一个随机种子生成数据集，恐怕很难分清这里面到底哪些是噪声，哪些不是。

可那太费时间了。我觉得眼下就把这个结果看作一个还算有力的迹象，说明 FineWeb-Edu 对 IFT 评测有帮助，离确定还远得很。不过有一点确实值得留意：不管噪声是什么，它的波动范围至少有 3.05 分，而 FineWeb-Edu 模型离 GPT-2 small 只差 0.63 分！这里面很可能真有点东西。当然，我们不知道这个模型是不是碰巧抽到了最理想的 FineWeb-Edu 词元组合，怎么也赢不了；也可能抽到的组合很差，换一批好点的就真能打败 GPT-2。这点得记在心里。

顺便说一句，精选数据集的结果真让我意外。我原以为它会是最好的，理由很简单，里面的事实知识几乎肯定更多。我去看了它的回答。我想到一种可能：「氯的化学符号是什么」「《傲慢与偏见》是谁写的」这类问题，它也许答得比别的模型好，只是不那么依赖知识的任务做不好。结果，事实题它也答得一塌糊涂：

> 请说出《傲慢与偏见》的作者。
> 《傲慢与偏见》的作者是普里西拉·芬奇。
>
> 氯在元素周期表上的符号是什么？
> 氯在元素周期表上的符号是 H。

据我了解，很多实际训练确实会像这个模型的数据集一样，加入一些教育性很强的数据，还常常做过采样。可也许我练的模型实在太小，用不上这样得来的数据。这样做还指望有好结果，或许就像让六岁的孩子死记硬背，他们学的东西还不够多，还不知道怎么用这些知识 <a id="fnref-1"></a>[1](#fn-1)。值得一提的是，GPT-2 small 也没答对那几道事实题。

好了，我觉得这些结果挺有用。来看看接下来该怎么办。

### 结论

这批实验的结果指向两个有意思的方向。

1.  训练集里 FineWeb 的用量，和以 FineWeb 为基础的测试损失评测成绩，完全对应得上。回头看再明显不过，却也更让人纳闷：OpenAI 的 small 权重怎么会考得那么好？
2.  FineWeb-Edu 在 IFT 测试上表现好，说明用内容更丰富的训练数据似乎确实有价值。不过，50:50 混合版和精选版的成绩没那么亮眼，削弱了这个判断。从质量同样高的数据集里挑不同数据会带来多大噪声，我们也有了一点线索，这同样让人少了几分把握。OpenWebText 的结果我想就先不管了。理论上它应该跟 OpenAI 的训练数据相似，可谁也不能保证。也许出于不容易察觉的原因，两者有些不容易察觉的差别。

我想，接下来应该把这两条线分开。

我应该先把 IFT 得分提上去，等这件事有了把握，再看有没有办法让练出来的模型在测试损失上也有所改善。不过，无论用什么数据集，我都得确保试过多种「组合」，也就是用不同随机种子生成的版本。

早先做超量训练实验时，我发现它对 IFT 成绩似乎没有帮助，却*确实*改善了测试损失。那么，先找到合适的其他因素组合，把 IFT 得分提上去，再让这个模型超量训练，会不会有用？

当然，我做超量训练测试用的是 FineWeb。如果起步的模型换了训练数据集（看来很可能如此），这个关系就未必还那么可靠。

还有，梳理这些结果时，我觉得手上这批模型有点让人犯晕。超参数设置不同，架构略有区别（多头注意力偏置那件事），预训练时的 dropout 设置也不一样，现在连数据集都不同了。眼下我觉得没关系，这一段系列文章就当是找思路，还算不上正式做实验。可到了最后，等我手上有了几个靠谱的假设，证据也积累得差不多了，我应该从头来过：先练一个基线模型，再分阶段逐项改动，希望最后能练出一个跟 GPT-2 small 一样好的模型。

好了，这次就写到这里。接下来我想试的，可能有点出人意料，是权重共享。我之前基本没把它当回事，写这篇时却突然想到一点。OpenAI 的模型原先训练时共享权重，我的代码其实也支持。可我用的 OpenAI 权重是通过《[从零构建大语言模型](https://www.manning.com/books/build-a-large-language-model-from-scratch)》里的代码拿到的，所以我跑 IFT 测试时，权重其实没有共享！我们加载的模型里，嵌入矩阵和输出头矩阵各自独立，初始值完全相同，然后就这么微调。于是这两个矩阵在微调时可以各自变化。换句话说，GPT-2 small 预训练时只有 1.24 亿个参数，做 IFT 测试时用的却是 1.63 亿参数的版本。这会不会给它带来某种不明显的优势？如果我的模型也共享权重，会不会有帮助？微调时让输出头独立和继续共享这两种做法，结果又会怎样？

敬请期待 :-)

<a id="appendix-all-ift-judge-runs"></a>

### 附录：IFT 评委历次打分

为求完整，下面列出 IFT 评委每次打的分。可以看出，大语言模型评委每次给模型排的名次都很稳定，不过分数有波动。用我的话说，有几次它「心情比较好」，给的分就高些，可对各个模型又几乎一视同仁，所以大家的分数都高了。注意，跟上表不同，这张表按 IFT 平均分排序，不按测试损失排。

| **模型** | **第 1 次** | **第 2 次** | **第 3 次** | **第 4 次** | **第 5 次** | **平均分** |
| --- | --- | --- | --- | --- | --- | --- |
| OpenAI 权重： medium | 42.24 | 42.16 | 42.95 | 41.83 | 42.61 | 42.36 |
| OpenAI 权重： small | 24.93 | 24.96 | 25.39 | 25.01 | 25.66 | 25.19 |
| **JAX，FineWeb-Edu** | 24.35 | 24.55 | 24.3 | 24.68 | 24.9 | 24.56 |
| JAX，无多头注意力偏置，不用 dropout | 20.5 | 19.9 | 20.76 | 21.25 | 20.07 | 20.50 |
| **JAX，FineWeb/FineWeb-Edu 50:50 （有污染）** | 19.16 | 18.86 | 19.61 | 19.17 | 19.7 | 19.30 |
| JAX，超量训练两个常规轮次 | 18.47 | 18.29 | 19.17 | 18.69 | 18.91 | 18.71 |
| JAX，超量训练一个长轮次 | 18.04 | 18.71 | 19.62 | 18.41 | 18.57 | 18.67 |
| JAX，有多头注意力偏置，不用 dropout | 17.49 | 17.35 | 18.33 | 17.73 | 18.62 | 17.90 |
| **JAX，FineWeb/FineWeb-Edu 50:50 （无污染）** | 17.37 | 17.73 | 17.53 | 18.01 | 17.83 | 17.69 |
| **JAX，精选 （无污染）** | 16.77 | 16.03 | 17.3 | 16.08 | 16.96 | 16.63 |
| 云端 FineWeb, 8x A100 40 GiB | 16.44 | 16.23 | 17.14 | 16.62 | 16.54 | 16.59 |
| `1xrtx3090-baseline` | 14.85 | 15.07 | 15.19 | 15.14 | 15.51 | 15.15 |
| 本地 FineWeb-Edu 训练 | 14.37 | 14.23 | 15.08 | 14.79 | 15 | 14.69 |
| 本地 FineWeb-Edu 延长训练 | 14.4 | 14.07 | 13.82 | 14.56 | 14.61 | 14.29 |
| 云端 FineWeb, 8x B200 160 GiB | 13.37 | 13.05 | 13.85 | 13.67 | 14.57 | 13.70 |
| `8xa100m40-baseline` | 13.64 | 13.36 | 13.9 | 13.32 | 13.97 | 13.64 |
| 云端 FineWeb, 8x H100 80 GiB | 13.45 | 13.32 | 13.6 | 13.51 | 14.07 | 13.59 |
| **JAX，精选 （有污染）** | 13.09 | 13.48 | 13.95 | 13.23 | 14.15 | 13.58 |
| `1xrtx3090-stacked-interventions` | 13.37 | 13.11 | 14.04 | 13.84 | 13.17 | 13.51 |
| **JAX，openwebtext** | 12.88 | 12.7 | 13.74 | 13.53 | 13.53 | 13.28 |
| JAX，无多头注意力偏置，启用 dropout | 13.19 | 12.86 | 12.98 | 12.85 | 13.24 | 13.02 |
| 本地 FineWeb 训练 | 11.75 | 11.75 | 12.21 | 11.46 | 12.19 | 11.87 |
| 云端 FineWeb, 8x A100 80 GiB | 10.68 | 10.2 | 11.03 | 10.55 | 11.49 | 10.79 |
| `8xa100m40-stacked-interventions-1` | 9.44 | 9.79 | 10.84 | 10.2 | 10.66 | 10.19 |

* * *

<a id="fn-1"></a>

1.  > 一个小男孩向右侧身睡着，右臂伸在外面，右手软软地垂在床沿下。一个声音透过盒子侧面的圆形格栅，轻轻地说着话。
    >
    > 「尼罗河是非洲最长的河，在全世界的河流中长度居第二。尼罗河虽不及密西西比河—密苏里河长，论流域长度却居各河之首，横跨 35 个纬度……」
    >
    > 第二天吃早饭时，有人问：「汤米，你知道非洲最长的河是哪条吗？」摇头。「你不记得有句话，开头是『尼罗河是……』吗？」
    >
    > 「尼罗河——是——非洲——最长的——河——在——全世界的——河流中——长度——居——第二……」话一下子涌了出来。「虽——不及……」
    >
    > 「好啦，那非洲最长的河是哪条？」
    >
    > 眼神茫然。「我不知道。」
    >
    > 「可是汤米，尼罗河呀。」
    >
    > 「尼罗河——是——非洲——最长的——河——在——全世界的——河流中——第二……」
    >
    > 「那到底哪条河最长，汤米？」
    >
    > 汤米哇地哭了。「我不知道！」他号啕起来。

    [《美丽新世界》](https://www.huxley.net/bnw/two.html)，奥尔德斯·赫胥黎 [↩](#fnref-1 "Jump back to footnote 1 in the text.")

[« 扩展 Raschka 的 GPT-2：在一块 RTX 3090 上从零训练混合专家模型](https://www.gilesthomas.com/2026/09/gpt-2-to-moe)

如何引用这篇文章

这是个博客，想链接到这篇文章的话，尽管链接吧 :-) 要是你写的是学术性强一些的东西，需要正式引用，下面这段 BibTeX 可以省点事。

```bibtex
@misc{thomas2026oct-why-do-openai-gpt2-weights-beat-mine-5-data-quality,
  author       = {Thomas, Giles},
  title        = {{Why do OpenAI's GPT-2 weights beat mine?  Part five: data quality}},
  year         = {2026},
  month        = oct,
  howpublished = {Blog post},
  url          = {https://www.gilesthomas.com/2026/10/why-do-openai-gpt2-weights-beat-mine-5-data-quality},
}
```
