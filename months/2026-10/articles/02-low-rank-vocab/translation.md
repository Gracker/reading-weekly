## 玩玩低秩词表矩阵（还顺带降低了测试损失？） {#fun-with-low-rank-vocab-matrices-and-a-bonus-test-loss-reduction}

作者：Giles Thomas

我中了[「理工宅狙击术」](https://xkcd.com/356/)，碰上个问题就放不下了！写[上一篇文章](https://www.gilesthomas.com/2026/10/why-do-openai-gpt2-weights-beat-mine-5-data-quality)时我做了几个模型。[`AndrewThompson1233`](https://huggingface.co/AndrewThompson1233) 在其中一个模型的 Hugging Face 讨论页上问我，有没有想过试试[把嵌入矩阵分解成两个因子](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1)。他自己的模型 Maba 就用了这一招，更早些时候也有别的模型用过，比如 [ALBERT](https://arxiv.org/abs/1909.11942v6)。

这主意挺妙。用一个跟 LoRA 类似的技巧，就能减少嵌入层和输出头的参数量。对小模型来说，这两处占的参数比例可能大得出奇。

拿我那些仿照 GPT-2 small 做的模型来说，1.63 亿个参数里，嵌入层就占了约 [3,900 万个](https://www.gilesthomas.com/2026/07/llm-parameter-counts)。输出头也一样大。两头加起来，半个模型光顾着把东西送进送出，没在真正动脑筋。即便像最初的 GPT-2 那样把权重绑在一起，光是嵌入层和输出头共用的那一个矩阵，也要花掉 30% 的参数「预算」。

大模型花在这上面的参数占比要小些。可即使是中等规模的混合专家（MoE）模型，也可能把很大一部分*激活参数*花在嵌入上。我[算过](https://www.gilesthomas.com/2026/07/benchmarking-qwen-3-6-35b-moe-rtx-3090)，Qwen 3.6 35B MoE 每次激活 30 亿个参数，输入嵌入和输出头合计就用了约 10 亿个。

因此，只要不让模型的能力打太大折扣，能省下这部分参数的办法都值得考虑。省下参数，模型就能做得小一些，训练也可能快一些。或者把省下来的参数「投」到动脑筋的地方去：提高嵌入维度，把网络做宽；或是多加几层，把网络做深。

据 Andrew 说，用这一招影响很小：

> 词表大小为 5 万、秩为 128 时，验证集交叉熵几乎没涨（损失的变化通常在 +0.02 到 +0.04 之间，或者说困惑度之差小于 0.5）。

照这么说，他的损失值大概是 2.5（在这个水平上，损失增加 0.04，困惑度就会变化 0.5），远低于我用 GPT-2 架构时通常能跑出来的数（我这儿更接近 3.5）。不过，没准我也能跑出不错的结果呢？我决定训练几个模型看看。

结果挺有意思！嵌入层和输出头都用上这一招，损失的增幅比 Andrew 说的大了些：我第一次测大约增加了 0.07，第二次是 0.10，第三次是 0.14。这个幅度算是相当大了，不过也许多训练一阵，或是用大些的模型，就能补回来。

更出乎我意料的是，只对输入嵌入用这一招，测试损失似乎还*降了*。动手之前，我就猜用在输入端的坏处会比用在输出端小，可没想到居然还能有好处。参数少了，损失也跟着降，这可不常见！

这下可得好好挖一挖了。先说原理：分解式嵌入到底是什么？它怎么起作用？它和 LoRA 一样，都要用到低秩因子，咱们先把这个概念说清楚。

### 低秩因子 {#low-rank-factors}

模型里有一大堆矩阵：嵌入矩阵、输出头、注意力权重、前馈网络（FFN）的线性层，等等。把矩阵做小，模型参数自然就少了，不过想来也会付出代价。低秩因子的思路是，用两个小矩阵换掉一个大矩阵，同时保住其中大部分重要的信息。

假设你有一个大小为 $m\times n$ 的矩阵。按矩阵乘法的规则，拿一个 $m\times r$ 的矩阵乘一个 $r\times n$ 的矩阵，结果的大小就是 $m\times n$。这么一来，我们就把矩阵分解了（就像因为 $3\times 4 = 12$，所以可以把 12 分解成 3 和 4 两个因子）。这里的 $r$ 很自然地就叫作这次分解的*秩*。只要 $r$ 比 $m$ 和 $n$ 小得足够多，两个矩阵，也就是这对*低秩因子*，合起来的参数就会比完整矩阵少。

说个具体例子。拿一个不共享权重的 GPT-2 式模型来看，它的输出头接收 Transformer 各层算出来、再做过归一化的嵌入向量，把它们转换成整个词表里各个词元的分数（logits）。以 GPT-2 small 的规模来说，嵌入向量有 768 维，词表里有 50,257 个词元。用一个线性层做这个映射，就要用掉 $768\times 50257 = 38597376$ 个参数。

如果换成两个矩阵，一个 $768\times 128$，另一个 $128\times 50257$，合起来就只要 $768\times 128 + 50257\times 128 = 98304 + 6432896 = 6531200$ 个参数。差不多是原来的六分之一！

所以，建模型时，原来用一个 $m\times n$ 的矩阵，现在改用一对大小分别为 $m\times r$ 和 $r\times n$ 的矩阵，训练的也是这两个矩阵。顺利的话，我们想让完整矩阵学会的东西，这一对矩阵差不多也能学会，结果就能足够接近。

算起来、写成代码都很简单。对一个不带偏置的线性层，把输入 $X$ 和权重矩阵 $W$ 相乘，得到输出 $Z$，可以写成这样：[^1]

$$Z = XW$$

现在我们用两个低秩因子矩阵 $A$ 和 $B$ 来代替完整矩阵 $W$。那就可以说，计算时要用的「虚拟」权重是 $W^{\prime}$，其中：

$$W^{\prime} = AB$$

所以，这个神经网络要做的计算就是：

$$Z = X(AB)$$

矩阵乘法满足结合律，所以上式可以改写成：

$$Z = (XA)B$$

……这下应该能看出来了：先把 $X$ 送入一个以 $A$ 为权重的层，再把结果送入以 $B$ 为权重的第二层，算出来的就是这个。写成代码，就是把原来这样的几行：

```python
        out_head = nn.Linear(d_emb, vocab_size, bias=False)
        ...
        logits = out_head(embeddings)
```

……换成这样：

```python
        out_head_A = nn.Linear(d_emb, r, bias=False)
        out_head_B = nn.Linear(r, vocab_size, bias=False)
        ...
        intermediate = out_head_A(embeddings)
        logits = out_head_B(intermediate)
```

不过，凭直觉你大概也能看出这样做的代价。参数少了，能存的信息就少了，模型的这部分也就「笨」了些。要是还不太直观，想象一下把上面代码里的 `r` 设成 1。你得把一个（以 GPT-2 small 为例）768 维的嵌入向量变成一个数，再把这一个数展开成 50,257 维的 logits。信息肯定会丢。低秩因子的想法是，只要 $r$ 选得合适（这个值常叫作*低秩瓶颈*的宽度），丢的就不会是那些*重要的*信息。

很多时候，这招好用得出奇。尤其是 LoRA，用它就能很方便地训练出一对低秩因子，相当于给权重矩阵打个「差分补丁」[^2]。这样一来，哪怕你的硬件很难撑得起全量训练，也可以微调模型，或者让微调跑得更快。

不过这篇我想试试最简单的版本：如果把输入嵌入和输出头，也就是两个词表矩阵，整个儿都换成低秩瓶颈，会怎么样？

### 认识一下 LoRE {#introducing-lore}

「词表矩阵的低秩分解」念起来有点拗口。我照着 LoRA 这个名字，把这招叫作 LoRE，也就是低秩嵌入（low-rank embeddings）。严格说来不够准确（毕竟我们既要处理大语言模型开头的嵌入矩阵，又要处理末尾的输出头）。我也不指望这名字会流行起来，不过我自己挺喜欢，这篇就这么叫吧 :-)

道理是这样的：嵌入矩阵就是张简单的查找表。要从一个大得不得了的矩阵里挑出重要部分、借此省些参数，这正是你会想到的地方。同样的道理*或许*也适用于最后的输出头，虽说我自己对这一点没那么有把握。

为什么我对两头的看法不一样？这事值得细说。我的直觉是，嵌入矩阵确实是张查找表，可输出头干的活儿更微妙些。它把 Transformer 各层输出的连续嵌入向量投影成 logits，再经 softmax，我们就能把它们解读为下一个词元各种可能取值的概率分布。这可比给「猫」找到对应的嵌入向量复杂多了。举个简化的例子：要是有个嵌入向量，意思跟「猫」「狗」「沙鼠」「家养宠物」等等都沾点边，要把它投影成预测下一个词元所需的恰当分值，可就不简单了。[^3]

不过实现起来倒是很简单。我用的 PyTorch 代码来自 [Sebastian Raschka](https://sebastianraschka.com/) 的《[从零开始构建大语言模型](https://www.manning.com/books/build-a-large-language-model-from-scratch)》。我决定在这套代码上做点扩展，给模型配置的 JSON 加一段可选的 `lore` 配置。这样就能分别控制输入嵌入和输出头用不用 LoRE，还能指定秩，也就是上一节的 $r$，用来决定矩阵 $A$ 和 $B$ 之间的低秩瓶颈有多宽。

第一版代码里，我把这段：

```python
        self.tok_emb = nn.Embedding(cfg["vocab_size"], cfg["emb_dim"])
```

……改成了这样：

```python
        if "lore" in cfg and cfg["lore"].get("input_embeddings", False):
            self.tok_emb = nn.Sequential(
                nn.Embedding(cfg["vocab_size"], cfg["lore"]["rank"]),
                nn.Linear(cfg["lore"]["rank"], cfg["emb_dim"], bias=False)
            )
        else:
            self.tok_emb = nn.Embedding(cfg["vocab_size"], cfg["emb_dim"])
```

……又把这段：

```python
        self.out_head = nn.Linear(
            cfg["emb_dim"], cfg["vocab_size"], bias=False
        )
```

……改成了这样：

```python
        if "lore" in cfg and cfg["lore"].get("output_head", False):
            self.out_head = nn.Sequential(
                nn.Linear(
                    cfg["emb_dim"], cfg["lore"]["rank"], bias=False
                ),
                nn.Linear(
                    cfg["lore"]["rank"], cfg["vocab_size"], bias=False
                ),
            )
        else:
            self.out_head = nn.Linear(
                cfg["emb_dim"], cfg["vocab_size"], bias=False
            )
```

单看这个思路，这么实现完全说得过去。但有个问题。我想比较用和不用 LoRE 的损失，也想知道只用在输入嵌入上、只用在输出头上各有什么效果。可我做别的实验时发现，模型起步时那组随机权重，会对最后训练出来的模型的损失产生相当大的影响。按上面的代码，配置不同，随机权重也会很不一样。好在改起来很简单：

```python
        if "lore" in cfg:
            lore_tok_emb = nn.Sequential(
                nn.Embedding(cfg["vocab_size"], cfg["lore"]["rank"]),
                nn.Linear(cfg["lore"]["rank"], cfg["emb_dim"], bias=False)
            )
        normal_tok_emb = nn.Embedding(cfg["vocab_size"], cfg["emb_dim"])
        if "lore" in cfg and cfg["lore"].get("input_embeddings", False):
            self.tok_emb = lore_tok_emb
        else:
            self.tok_emb = normal_tok_emb

        ...

        if "lore" in cfg:
            lore_out_head = nn.Sequential(
                nn.Linear(
                    cfg["emb_dim"], cfg["lore"]["rank"], bias=False
                ),
                nn.Linear(
                    cfg["lore"]["rank"], cfg["vocab_size"], bias=False
                ),
            )
        normal_out_head = nn.Linear(
            cfg["emb_dim"], cfg["vocab_size"], bias=False
        )
        if "lore" in cfg and cfg["lore"].get("output_head", False):
            self.out_head = lore_out_head
        else:
            self.out_head = normal_out_head
```

这么写，只要有 LoRE 配置，不管输入嵌入和输出头用不用它，我们都会创建同样的权重。我得训练一个基线模型，给它配上 LoRE，但把 `input_embeddings` 和 `output_head` 都设为 `False`。这样得到的其实就是一个不用 LoRE 的普通模型，但凡是跟相应的 LoRE 模型共用同一种结构的部分，初始随机权重都会一样。

另外，Andrew [说过](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1#6aa983b11bcc35c715a81e94)，初始化时得当心：

> 训练时最要提防的是前期的梯度尖峰。把瓶颈投影的初始化尺度调到 1 / sqrt(r)，就能让方差保持一致，确保从第 1 步起，训练过程中的变化就和满秩基线一致。

……他[后来又说](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1#6aa9979704d7f855a3bbc3d5)：

> 嵌入表沿用标准的 GPT-2 初始化方法，但内侧线性投影矩阵的初始化尺度要按 std = 1.0 / math.sqrt(128) 来设。

（这里写 128，是因为我们当时讨论的是 $r = 128$ 的配置。我最后用的还真就是这个值。）

我用的是 PyTorch 默认的初始化方式，跟经典的 GPT-2 配置不同。不过我还是加了个 `smart_initialize` 开关，照 Andrew 说的调整尺度。打开这个开关，我就会在创建模型的最后一步，按这个办法初始化模型里最靠内侧（也就是离 Transformer 各层最近）的低秩因子矩阵：

```python
        if "lore" in cfg:
            if cfg["lore"].get("smart_initialize", False):
                nn.init.normal_(
                    lore_tok_emb[1].weight,
                    mean=0.0,
                    std=1.0 / math.sqrt(cfg["lore"]["rank"])
                )
                nn.init.normal_(
                    lore_out_head[0].weight,
                    mean=0.0,
                    std=1.0 / math.sqrt(cfg["lore"]["rank"])
                )
```

虽然有些配置不会运行这段代码，但它放在创建模型的最后，不会影响其他权重，所以我想这应该没问题。

[这里](https://github.com/gpjt/ddp-base-model-from-scratch/compare/0d1aa53...d223121)可以看到相对常规 GPT-2 代码的完整改动。

我看这些改动没什么问题，又请 GPT-6 Astra（思考强度调到「超高」）结合前面的讨论，看看它觉得对不对。它说没问题。我实在想尽量排除干扰，好好试着复现 Andrew 的结果，于是又[找 Andrew 核对了一遍](https://huggingface.co/AndrewThompson1233/maba-v1-architecture/discussions/1)。他也确认了。该训练几个模型了！

### 第一批训练 {#the-first-training-runs}

我决定跑五次训练，把这事弄清楚：

1.  基线。前面说过，加上 LoRE 这部分代码会影响初始权重所用的随机数，所以我想训练一个「启用」了 LoRE 但实际上没用它的模型。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-1-baseline-disabled/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-1-baseline-disabled/train.json)。
2.  输入嵌入和输出头都用 LoRE，但不对低秩矩阵做智能初始化。我只是想亲自确认一下这一步确有必要。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-2-both-ordinary-init/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-2-both-ordinary-init/train.json)。
3.  两头都用 LoRE，*也用*智能初始化。基本上就是 Andrew 描述的做法。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-3-both-smart-init/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-3-both-smart-init/train.json)。
4.  只在输入嵌入上用 LoRE。要是前面的结果表明有必要做智能初始化，就用；没必要就不用。我故意把配置写成无效的：拿 `TODO` 代替 `true` 或 `false`，填在 `smart_initialize` 这个开关的位置，好提醒自己回头补上。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-4-input-only/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-4-input-only/train.json)。
5.  只在输出头上用 LoRE。智能初始化的处理同第 4 项。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-5-output-only/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/runs/8xa100m40-lore-5-output-only/train.json)。

为了省时间，我决定放到云上分两批并行训练，先跑前三个，再跑后两个。我用的是 [Lambda](https://lambda.ai/) 上配了 8 张 A100 的机器，每张 GPU 有 40 GiB 显存。平常我会把每次训练的过程都细讲一遍，这回就破个例，因为（先剧透一下）这篇里要跑的次数实在不少！不过为了方便复现，我每次用的命令大致如下：

```sh
git clone https://github.com/gpjt/ddp-base-model-from-scratch.git
cd ddp-base-model-from-scratch/
git checkout lore-experiment
./setup_lambda.sh
uv sync
uv run torchrun --nproc_per_node=8 ddp_train.py 8xa100m40-lore-1-baseline-disabled datasets
```

……只要根据相应的[运行配置](https://github.com/gpjt/ddp-base-model-from-scratch/tree/6ec817f0bbf525f65444574ab7b6a572a06d8461/runs)，把运行 ID `8xa100m40-lore-1-baseline-disabled` 换掉就行。

下面是前三次的结果：一个基线，另外两个都在两头用了 LoRE，一个做了智能初始化，一个没做。点模型名就能看到我传到 Hugging Face 上的模型。

| 模型 | 参数量 | 训练时间（秒） | 初始训练损失 | 最终训练损失 | 测试损失 | 费用（美元） |
|----------------------------------------------------------------------------------------------------------|-------------|-------------------|-----------------------|---------------------|-----------|-------------|
| [`8xa100m40-lore-1-baseline-disabled`](https://huggingface.co/gpjt/8xa100m40-lore-1-baseline-disabled) | 163,009,536 | 9,339 | 10.992 | 3.579 | 3.599611 | 43.96 |
| [`8xa100m40-lore-2-both-ordinary-init`](https://huggingface.co/gpjt/8xa100m40-lore-2-both-ordinary-init) | 98,877,184 | 8,057 | 10.89 | 3.703 | 3.723328 | 38.55 |
| [`8xa100m40-lore-3-both-smart-init`](https://huggingface.co/gpjt/8xa100m40-lore-3-both-smart-init) | 98,877,184 | 估计 8,100 | 11.865 | 未知 | 3.671585 | 41.44 |

看得出来，最后一次出了点状况。能租的实例不够，我最后在日本开了一台。从我在葡萄牙的家里连过去，又慢又不稳定。训练完想把模型下载回来，`scp` 预计得花 10 个小时（这台机器每小时 15.92 美元，那可太疯狂了）。好在拷到我的 [PythonAnywhere](https://www.pythonanywhere.com/) 账户上倒很快，可能因为它在亚马逊的美国数据中心，到日本的连接好些。接着从那里拷回我自己的机器也挺快。可惜一通手忙脚乱，没能保存全部输出。

不过，这时最要紧的数据在「测试损失」那一列。不出所料，用 LoRE 会让测试损失变差。智能初始化看起来也确实有助于减小这个代价。

损失差值为 +0.07，比 Andrew 留言里说的 +0.02 到 +0.04 差些，但也没差得太远。如果把省下的 6,400 万个参数拿去把模型做深或做宽，这点差距看起来完全有希望补回来，没准还有富余。挺有戏！

钱和时间也确实省下来了。在日本跑的那次，因为往回拷模型折腾了半天，费用高了些，所以 `8xa100m40-lore-2-both-ordinary-init` 那次最有参考价值：花了 38.55 美元，基线是 43.96 美元，省了 10% 以上。训练时间从 2 小时 30 分多一点缩短到 2 小时 14 分，听起来可能没省多少。可要是模型再大些，或者训练再久些，光是省下这将近 14% 的时间就很值了。（这还没考虑另一种选择：把省下的参数「再投资」到更大的模型上。）

这消息相当不错！该跑消融实验了，看看只对词元嵌入或只对输出头用 LoRE 有什么不同。我把剩下两个模型的 `smart_initialize` 都改成 `true`，开跑。

| 模型 | 参数量 | 训练时间（秒） | 初始训练损失 | 最终训练损失 | 测试损失 | 费用（美元） |
|--------------------------------------------------------------------------------------------|-------------|-------------------|-----------------------|---------------------|-----------|-------------|
| [`8xa100m40-lore-4-input-only`](https://huggingface.co/gpjt/8xa100m40-lore-4-input-only) | 130,943,360 | 9,225 | 10.978 | 3.505 | 3.526610 | 44.83 |
| [`8xa100m40-lore-5-output-only`](https://huggingface.co/gpjt/8xa100m40-lore-5-output-only) | 130,943,360 | 8,202 | 11.817 | 3.717 | 3.737128 | 41.59 |

这里有不少有意思的东西，不过先看测试损失。这段我在实验笔记里写的是：「嚯，这可真没想到！」只在输入端用 LoRE，测试损失居然*更低*，是 3.526610；不用 LoRE 的基线是 3.599611。至少我自己是大吃一惊。

用各个版本的测试损失减去不用 LoRE 的基线损失（先不看没做智能初始化的 LoRE 版本），再把这些差值放到一起比，事情就更有意思了。下文为简便就叫它「差值」。四舍五入到小数点后 3 位：

|  | 输出端 LoRE 关 | 输出端 LoRE 开 |
|----------------|-----------------|----------------|
| 输入端 LoRE 关 | \- | 0.138 |
| 输入端 LoRE 开 | -0.073 | 0.072 |

把两个单端 LoRE 的损失差值 0.138 和 -0.073 加起来，得到 0.065。它和两端都用 LoRE 时的差值 0.072 近得出奇，只差 0.007。

会不会是 LoRE 用在两个位置各有一个效果，而且两者几乎相互独立？只用在输入端，看上去有好处，这好处是真的吗？还是碰巧了？也许初始化 LoRE 权重时我们「手气好」，初始化普通权重时又「手气差」。如果用 LoRE 能得到的最好损失跟不用 LoRE 时最差的损失还有重叠，这个结果就可能落在噪声范围内。

我决定再跑一批训练，看看能不能找到支持其中一种说法的证据。不过在那之前，先看看前两张表里的其他几个数。

先看训练时间。每次训练，机器看起来都差不多满负荷运转，利用率接近 100%。所以我们暂且假设用时和计算量成正比。基线用时最长，9,339 秒，这不奇怪。有准确计时的那次双端 LoRE 训练快得多，只用了 8,057 秒，也不奇怪。把大矩阵换成一对小得多的低秩因子，前向和反向传播的计算量都会减少，训练自然就快了。

倒是单端 LoRE 的结果一开始让我有些意外。输出头用 LoRE 能快不少，输入嵌入用 LoRE，对速度的影响却小得多。

不过想了想，我就明白是怎么回事了。网络里的嵌入模块其实跑得很快，前向、反向都是如此。*从概念上讲*，我喜欢把嵌入看成一次矩阵乘法，把词表空间里的独热向量投影到嵌入空间。我依然觉得这么理解非常好，但实际做起来更像是查一次数组，几乎没有开销。同样，反向传播时只用算选中的嵌入向量的梯度，应该也更快。

这么一想，哪怕只在输入端用 LoRE 比基线还要*慢*一点，可能也不奇怪。毕竟这时前向和反向传播都得实打实地做矩阵运算，虽说矩阵不算大。

再做一张差值表，这次比的是时间，单位是秒（两端都开的数据取自「普通初始化」那次）：

|  | 输出端 LoRE 关 | 输出端 LoRE 开 |
|----------------|-----------------|----------------|
| 输入端 LoRE 关 | \- | -1,137 |
| 输入端 LoRE 开 | -114 | -1,282 |

两个单端方案的时间差值相加是 -1,251，跟双端方案的差值很接近，看着挺舒心。这个结果远没有损失那组数据让人吃惊。说到训练计算量，两头省下的量本来就应该能加起来。

最后，初始训练损失里还有个有意思的现象。我的训练代码会打印第一个全局训练步的损失，我就顺手记了下来。其中有个细节后面会很重要：在输出头用了 LoRE、*又*做了智能初始化的那两次训练中，这个数都明显偏高。

我那些 GPT-2 式模型，初始训练损失一般比 11 小一点。按这个架构来看挺合理：一个纯靠随机（好吧，严格说是按均匀分布）预测词元的模型，困惑度应该差不多等于词表大小。GPT-2 分词器的词表有 50,257 个词元，损失是困惑度的自然对数，算出来大约是 10.82。

可那两个在输出头上用了 LoRE 又做了智能初始化的模型，初始损失都高了约 1 个点，分别是 11.865 和 11.817。也就是说，竟然比随机猜还要*差*得多。这是怎么回事呢？后面就知道了 :-)

总之，这批结果挺有意思。我还想往下挖，尤其想知道：换个随机种子再来一次，只在输入端用 LoRE，测试损失还会像这次一样出人意料地下降吗？

### 第二批模型 {#the-second-set-of-models}

到这一步，我有两个待检验的猜想：

1.  要么我们看到的结果取决于随机初始化权重时的手气，用 LoRE 时手气好，不用时手气差。
2.  要么确实有这么个效果：只在输入端用 LoRE，训练出来的模型测试损失确实会降低。

要区分这两种可能，有个简单可靠的办法：换个随机种子，再训练一批模型。要是结果还差不多，输入端用 LoRE 依然胜过不用，那证据就偏向第 2 种解释；要是结果变了，就反过来。

这次我决定不费事再跑不用智能初始化的 LoRE 版本了，准备了四个新模型。我的训练代码[默认用 42 作随机种子](https://github.com/gpjt/ddp-base-model-from-scratch/blob/d2231213d6749921cf86f71e210d3f48da87f9da/ddp_train.py#L762)，不过可以在 `train.json` 配置文件里改掉。我决定这回用 123，配置如下：

-   新的基线，不用 LoRE。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/804cb3f60aba5157ce3ded2c3295de653bca6526/runs/8xa100m40-lore-6-new-seed-baseline-disabled/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/804cb3f60aba5157ce3ded2c3295de653bca6526/runs/8xa100m40-lore-6-new-seed-baseline-disabled/train.json)。
-   只在输入端用 LoRE。基线跑完我想先跑这个，因为如果损失比基线*更差*（更高），那上回的效果就很像是随机初始化权重碰巧带来的，我可能就要考虑到此为止了。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/804cb3f60aba5157ce3ded2c3295de653bca6526/runs/8xa100m40-lore-7-new-seed-input-only/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/804cb3f60aba5157ce3ded2c3295de653bca6526/runs/8xa100m40-lore-7-new-seed-input-only/train.json)。
-   如果决定继续，下一个就让输入端和输出端都用 LoRE。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/804cb3f60aba5157ce3ded2c3295de653bca6526/runs/8xa100m40-lore-8-new-seed-both-smart-init/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/804cb3f60aba5157ce3ded2c3295de653bca6526/runs/8xa100m40-lore-8-new-seed-both-smart-init/train.json)。
-   最后再跑一个只有输出头用 LoRE 的。配置：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/804cb3f60aba5157ce3ded2c3295de653bca6526/runs/8xa100m40-lore-9-new-seed-output-only/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/804cb3f60aba5157ce3ded2c3295de653bca6526/runs/8xa100m40-lore-9-new-seed-output-only/train.json)。

配置备齐，该训练了，可 Lambda 上很难找到空闲实例。最后我只好用自己写的 [`lambda-manager`](https://www.gilesthomas.com/2026/04/automating-starting-lambda-instances) 脚本去开机器。过了几个小时，手机终于收到提醒，实例已经启动了，可以开跑。

第二次只在输入端用 LoRE，测试损失又赢了基线，所以我把这组全跑完了。结果如下：

| 模型 | 参数量 | 训练时间（秒） | 初始训练损失 | 最终训练损失 | 测试损失 | 费用（美元） |
|--------------------------------------------------------------------------------------------------------------------------|-------------|-------------------|-----------------------|---------------------|-----------|-------------|
| [`8xa100m40-lore-6-new-seed-baseline-disabled`](https://huggingface.co/gpjt/8xa100m40-lore-6-new-seed-baseline-disabled) | 163,009,536 | 9,409 | 11.006 | 3.577 | 3.597584 | 45.03 |
| [`8xa100m40-lore-7-new-seed-input-only`](https://huggingface.co/gpjt/8xa100m40-lore-7-new-seed-input-only) | 130,943,360 | 9,163 | 10.989 | 3.563 | 3.584511 | 43.03 |
| [`8xa100m40-lore-8-new-seed-both-smart-init`](https://huggingface.co/gpjt/8xa100m40-lore-8-new-seed-both-smart-init) | 98,877,184 | 8,102 | 11.829 | 3.678 | 3.698644 | 37.91 |
| [`8xa100m40-lore-9-new-seed-output-only`](https://huggingface.co/gpjt/8xa100m40-lore-9-new-seed-output-only) | 130,943,360 | 8,192 | 11.806 | 3.693 | 3.712537 | 38.32 |

再列一张相对基线的差值表：

|  | 输出端 LoRE 关 | 输出端 LoRE 开 |
|----------------|-----------------|----------------|
| 输入端 LoRE 关 | \- | 0.115 |
| 输入端 LoRE 开 | -0.013 | 0.101 |

所以，只在输入端用 LoRE，测试损失又一次降低了（不过这次的差值是 -0.013，效果比上一批的 -0.073 小）。

输入端单用和输出端单用的差值之和，也再一次接近两头都用的差值。这次甚至更近，0.102 和 0.101 就差 0.001。

训练用时的规律也没变，输出头用 LoRE 的模型，初始训练损失还是偏高。能再看到这些结果挺好。到这儿就该收工了吧？且慢。

### `smart_initialize` 的问题 {#the-smart_initialize-problem}

跑第二批训练时，我开始动笔写这个实验。照[惯例](https://www.gilesthomas.com/2026/07/ai-use)，我把草稿拿给几个 AI 模型看。思考强度开到最高的 Claude Opus 5.5 发现了一处问题。

Andrew 当时是[这么写的](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1#6aa9979704d7f855a3bbc3d5)：

> 嵌入表沿用标准的 GPT-2 初始化方法，但内侧线性投影矩阵的初始化尺度要按 std = 1.0 / math.sqrt(128) 来设。

我把这里的「内侧」（inner）理解成了低秩因子中「最靠里」的那些矩阵，也就是离 Transformer 各层最近的矩阵。我以为要按他说的，从标准差为 $1/\sqrt{r}$、均值为零的正态分布中抽取数值来初始化这些矩阵。

这么一来，选中的就是嵌入层的第二个矩阵和输出头的第一个矩阵：

```python
        if "lore" in cfg:
            if cfg["lore"].get("smart_initialize", False):
                nn.init.normal_(
                    lore_tok_emb[1].weight,
                    mean=0.0,
                    std=1.0 / math.sqrt(cfg["lore"]["rank"])
                )
                nn.init.normal_(
                    lore_out_head[0].weight,
                    mean=0.0,
                    std=1.0 / math.sqrt(cfg["lore"]["rank"])
                )
```

Claude 觉得两边都该选第二个低秩因子。换句话说，应该把：

```python
                    lore_out_head[0].weight,
```

……改成：

```python
                    lore_out_head[1].weight,
```

它给的理由很有说服力。值得细究一下，因为弄清楚以后，这种「智能」初始化就有了实实在在的含义，不用再稀里糊涂地照搬什么「独门秘方」了。

假设我们不用 LoRE，先只看输出头。它是 PyTorch 的 [`nn.Linear`](https://docs.pytorch.org/docs/2.14/generated/torch.nn.Linear.html)，按文档的说法：

> ……初值从 $\mathcal{U}( - \sqrt{k},\sqrt{k})$ 中抽取，其中 $k = \frac{1}{\text{in\_features}}$。

也就是说，我们有了一个矩阵，姑且叫它 $W$，里面填的数都来自这个概率分布：从 $- \sqrt{k}$ 到 $\sqrt{k}$ 之间的均匀（平坦）分布。

用 LoRE 时，我们把 $W$ 换成两个矩阵，叫作 $A$ 和 $B$：

```python
            self.out_head = nn.Sequential(
                nn.Linear(
                    cfg["emb_dim"], cfg["lore"]["rank"], bias=False
                ),
                nn.Linear(
                    cfg["lore"]["rank"], cfg["vocab_size"], bias=False
                ),
            )
```

假设 $W$ 的形状是 $m\times n$，那么 $A$ 就是 $m\times r$，$B$ 就是 $r\times n$。我们希望这两个矩阵合起来得到的 $W^{\prime} = AB$，在初始化时跟完整矩阵 $W$ 有相近的随机特性。

可按上面的代码，「虚拟」矩阵 $W^{\prime}$ 里的数到底是什么样呢？乍一看，似乎不太可能跟 $W$ 的概率分布有多像。毕竟，初始化 $W$ 的公式里用到了 $\text{in\_features}$。可以看出，$A$ 的输入特征数相同，所以初始化时用的分布也相同。可 $B$ 的输入特征数是 $r$，它的随机数就是按这个数生成的。两个矩阵合成 $W^{\prime}$，想必会把两种不同概率分布的某些特点混在一起。

其实我们能算出来。下面要上数学了，[点这里跳过推导](#correcting-the-smart-initialisation)。

据[维基百科](https://en.wikipedia.org/wiki/Distribution_of_the_product_of_two_random_variables)，两个相互独立的标量随机变量 $X$ 和 $Y$ 的乘积，方差如下（这里说的还不是矩阵，稍后再回到矩阵上来）：

$$\text{Var}(XY) = (\sigma_{X}^{2} + \mu_{X}^{2})(\sigma_{Y}^{2} + \mu_{Y}^{2}) - \mu_{X}^{2}\mu_{Y}^{2}$$

……其中 $\sigma_{X}^{2}$ 是 $X$ 的方差，$\mu_{X}$ 是它的均值，$Y$ 同理。

现在假设 $X$ 和 $Y$ 的均值都是零（就像 PyTorch 初始化权重用的分布 $\mathcal{U}( - \sqrt{k},\sqrt{k})$ 那样），上式就简化成了：

$$\text{Var}(XY) = \sigma_{X}^{2}\cdot\sigma_{Y}^{2}$$

这跟我们的矩阵有什么关系呢？

我们来写一遍 $W^{\prime}$ 是怎么由 $A$ 和 $B$ 相乘得到的。假设 $m = 3$、$n = 4$、$r = 2$：

$$W^{\prime} = AB$$ $$= \begin{bmatrix}
a_{0,0} & a_{0,1} \\
a_{1,0} & a_{1,1} \\
a_{2,0} & a_{2,1} \\
\end{bmatrix}\begin{bmatrix}
b_{0,0} & b_{0,1} & b_{0,2} & b_{0,3} \\
b_{1,0} & b_{1,1} & b_{1,2} & b_{1,3} \\
\end{bmatrix}$$

按通常的矩阵乘法，结果中 $0,0$ 这个位置上的值，就是第一个矩阵的第 0 行（看作一个向量）与第二个矩阵的第 0 列的点积：

$$W_{0,0}^{\prime} = \begin{pmatrix}
a_{0,0} \\
a_{0,1} \\
\end{pmatrix}\cdot\begin{pmatrix}
b_{0,0} \\
b_{1,0} \\
\end{pmatrix}$$ $$= (a_{0,0}\cdot b_{0,0}) + (a_{0,1}\cdot b_{1,0})$$

对任意低秩瓶颈宽度 $r$，可以改写为：

$$W_{0,0}^{\prime} = \sum_{x = 0}^{r - 1}a_{0,x}\cdot b_{x,0}$$

……再推广一步，$W^{\prime}$ 中的所有元素都可以这样定义：

$$W_{i,j}^{\prime} = \sum_{x = 0}^{r - 1}a_{i,x}\cdot b_{x,j}$$

所以，每个元素都是 $r$ 个乘积之和。每一项都是拿一个数乘另一个数，前者取自初始化 $A$ 的元素所用的分布，后者取自初始化 $B$ 的元素所用的分布。

沿用前面的记号，矩阵 $A$ 中各元素的方差是 $\sigma_{A}^{2}$，矩阵 $B$ 中各元素的方差是 $\sigma_{B}^{2}$。因此，和式里每一项的方差就是 $\sigma_{A}^{2}\cdot\sigma_{B}^{2}$。一共有 $r$ 项，独立随机变量相加，方差也相加，所以所得矩阵 $W^{\prime}$ 的元素的方差就是：

$$\text{Var}(W^{\prime}) = r\cdot\sigma_{A}^{2}\cdot\sigma_{B}^{2}$$

回想一下，矩阵 $A$ 的初始化方式其实已经和不用 LoRE 时我们想给 $W$ 用的方式一样了。`nn.Linear` 的随机初始权重服从什么分布，完全取决于输入特征的个数，而 $A$ 和 $W$ 的输入特征数当然是一样的。

那么，怎么让 $\text{Var}(W^{\prime})$ 等于 $\sigma_{A}^{2}$ 呢？只要让 $\sigma_{B}^{2} = 1/r$，上面的等式就化成了：

$$\text{Var}(W^{\prime}) = r\cdot\sigma_{A}^{2}\cdot\frac{1}{r} = \sigma_{A}^{2}$$

再来看看代码（已经按 Claude 的意见改过了）：

```python
                nn.init.normal_(
                    lore_out_head[1].weight,
                    mean=0.0,
                    std=1.0 / math.sqrt(cfg["lore"]["rank"])
                )
```

我们让矩阵 $B$ 的权重取自标准差为 $1/\sqrt{r}$ 的分布。标准差（SD）当然就是方差的平方根（这也正是我们一直用 $\sigma_{B}^{2}$ 这样的平方来表示方差的原因，单独一个 $\sigma$ 表示标准差）。所以，对这个矩阵调用 `normal_` 后，方差就如我们所愿，成了 $1/r$。这样，$W^{\prime}$ 的随机初始权重的方差，就和直接创建 $W$ 时一样了。

算到这儿还真挺让人满意的 :-)

输出头说完了。输入嵌入呢？它用的是 [`nn.Embedding`](https://docs.pytorch.org/docs/2.14/generated/torch.nn.Embedding.html)，初始化方法略有不同：

> 从 $\mathcal{N}(0,1)$ 中抽取初值。

这是均值为 0、方差为 1（因而标准差也是 1）的正态分布。刚才的推导适用于任何均值为零的分布，所以智能初始化对它应该也管用。矩阵 $A$ 的方差正好是我们要的 1，均值是零；所以 $AB$ 也会如此，毕竟在嵌入层这边，$B$ 已经做过智能初始化了。

这是不是说，拿 $W^{\prime}$ 这个「虚拟」矩阵，也就是 $A$ 和 $B$ 的乘积，去替换矩阵 $W$，两者的随机特性就完全一样了呢？还差那么一点。

别忘了，输出头里的数来自均匀分布，嵌入层里的数来自正态分布。我们把两边作为「输入」低秩因子的矩阵 $A$，分别乘以从正态分布初始化的矩阵 $B$。刚才已经证明，智能初始化会保住 $A$ 的方差，均值本来就是零，也会原样保留。可分布的形状会变。

我查了一阵，越查越觉得这是个无底洞。不过有一点我能确定：从均匀分布里抽一个变量，再从正态分布里抽一个，两者相乘，结果既不均匀也不正态。两个正态变量相乘，得到的叫正态乘积分布（normal product distribution，也叫 product-normal distribution），同样既不均匀也不正态。

再看一眼矩阵 $W^{\prime}$ 中每个元素的定义：

$$W_{i,j}^{\prime} = \sum_{x = 0}^{r - 1}a_{i,x}\cdot b_{x,j}$$

所以，每个元素都是 $r$ 个数之和。每个数要么来自正态乘积分布（嵌入层的情形），要么来自「均匀分布 $\times$ 正态分布」所得的分布（我也不知道它叫什么）。加起来会是什么形状呢？又是个无底洞。不过，按[沃尔弗拉姆 MathWorld 的表述](https://mathworld.wolfram.com/CentralLimitTheorem.html)，中心极限定理说：

> 对具有有限方差的独立随机变量求和，再做标准化，所得的分布趋近于正态分布。

因此，$r$ 很大时，我们可以说结果会接近正态分布。[^4]

智能初始化能保证的是，「虚拟」权重 $W^{\prime} = AB$ 和我们想要近似的权重 $W$ 有相同的均值和方差。但抽取这些值的分布不会保持原来的形状。输出头肯定变了，从均匀分布变成了近似正态分布。嵌入层受的影响小些（也并非毫无影响），因为原先就是正态分布，现在也仍然近似正态。

不管怎么说，这招真巧！可 Andrew 当初想说的是这个吗？

### 修正智能初始化 {#correcting-the-smart-initialisation}

想明白自己一直用的智能初始化代码确实有误之后，我决定找 Andrew 问问。我首先想到的是，他会不会用了权重共享？别忘了，共享权重时，只要把嵌入矩阵转置一下，就能拿来当输出头。这样，嵌入矩阵就是 $W^{\prime} = AB$，要对 $B$ 做智能初始化；可输出头是它的转置，用的是 $W^{\prime T} = B^{T}A^{T}$，里面还是同一个 $B$ 和同一个 $A$，所以做智能初始化的位置就反过来了。

结果[只是我们俩没把话说清楚](https://huggingface.co/AndrewThompson1233/maba-v1-architecture/discussions/1#6abfe78119024613efda8f02)。他说他的权重是分开的，他说「内侧线性投影矩阵」时，「内侧」跟我理解的不是一个意思。他确认了，确实该像数学推导（还有 Claude）说的那样，两边都在第二个矩阵上做智能初始化。

代码改起来很简单，可以[在这里看改动](https://github.com/gpjt/ddp-base-model-from-scratch/commit/6ec817f0bbf525f65444574ab7b6a572a06d8461)。简而言之：

-   我改了 `smart_initialize` 这个配置参数。原来只能填 `False` 或 `True`，现在可以填 `False`、代表我起初错误理解的 `"original"`，或者修正后的 `"corrected"`。
-   在已有的训练配置中，凡是 `smart_initialize` 设为 `True` 的，我都把它改成了 `"original"`。
-   我又加了几份训练配置来测试这次修正，把 `smart_initialize` 设成新选项 `"corrected"`。

好消息是，不用再跑四次训练就能测这个改动了。这下我能松口气，钱包也能少遭点罪。我的训练代码基本上是确定性的，模型创建完以后，就不用 dropout，也不再引入其他随机性 [^5]。智能初始化代码在创建模型的最后，而输出头的智能初始化又是最后的最后，所以改这里不会影响其他用到随机数的代码。

这样我只要再跑两次，一次只在输出头用 LoRE，一次在嵌入层和输出头都用，就可以跟之前完全不用 LoRE 和只在嵌入层用 LoRE 的那两次配成一组。配置在这里（没有显式指定随机种子，所以会用我的默认值 42）：

-   两端都用：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/6ec817f0bbf525f65444574ab7b6a572a06d8461/runs/8xa100m40-lore-10-both-corrected-smart-init/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/6ec817f0bbf525f65444574ab7b6a572a06d8461/runs/8xa100m40-lore-10-both-corrected-smart-init/train.json)。
-   只在输出端用：[`model.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/6ec817f0bbf525f65444574ab7b6a572a06d8461/runs/8xa100m40-lore-11-output-only-corrected-smart-init/model.json)、[`train.json`](https://github.com/gpjt/ddp-base-model-from-scratch/blob/6ec817f0bbf525f65444574ab7b6a572a06d8461/runs/8xa100m40-lore-11-output-only-corrected-smart-init/train.json)。

结果如下。我把原先用种子 42 跑出来的两组对应数据也放进了表里：

| 模型 | 参数量 | 训练时间（秒） | 初始训练损失 | 最终训练损失 | 测试损失 | 费用（美元） |
|----------------------------------------------------------------------------------------------------------------------------------------|-------------|-------------------|-----------------------|---------------------|-----------|-------------|
| [`8xa100m40-lore-1-baseline-disabled`](https://huggingface.co/gpjt/8xa100m40-lore-1-baseline-disabled) | 163,009,536 | 9,339 | 10.992 | 3.579 | 3.599611 | 43.96 |
| [`8xa100m40-lore-10-both-corrected-smart-init`](https://huggingface.co/gpjt/8xa100m40-lore-10-both-corrected-smart-init) | 98,877,184 | 8,069 | 10.987 | 3.722 | 3.741209 | 37.65 |
| [`8xa100m40-lore-4-input-only`](https://huggingface.co/gpjt/8xa100m40-lore-4-input-only) | 130,943,360 | 9,225 | 10.978 | 3.505 | 3.526610 | 44.83 |
| [`8xa100m40-lore-11-output-only-corrected-smart-init`](https://huggingface.co/gpjt/8xa100m40-lore-11-output-only-corrected-smart-init) | 130,943,360 | 8,194 | 10.986 | 3.766 | 3.785209 | 38.19 |

先别急着看测试损失，看看「初始训练损失」那一列。之前那个怪现象消失了！初始损失不再比按均匀分布猜时高出一大截。这倒也说得通。先前对低秩输出头做智能初始化时选错了矩阵，方差全不对，所以模型一开始给出的结果特别差。[^6]

看来有戏！不过测试损失的结果更有意思。原来那批种子为 42、初始化有误的模型里，只有输出头用 LoRE 的那个，测试损失是 3.737128，现在是 3.785209。把智能初始化改对了，结果居然更差！输入和输出两端都用 LoRE 的模型也一样。原先初始化有误的模型跑出了 3.671585，这回是 3.741209，恶化的幅度还要大。

把这两件事放在一起看，我脑海里就浮现出损失曲面上的一幅山景。原先我们从一座高山上出发，旁边就是深谷。起点的损失虽高，但附近就有一处损失很低的地方。修正智能初始化以后，出发点换成了小山包，旁边的山谷却没那么深了。

再把各个模型跟基线比一比，列张测试损失差值表，会怎么样呢？

|  | 输出端 LoRE 关 | 输出端 LoRE 开 |
|----------------|-----------------|----------------|
| 输入端 LoRE 关 | \- | 0.186 |
| 输入端 LoRE 开 | -0.073 | 0.142 |

只在输入端用的测试损失差值是 -0.073，只在输出端用是 0.186，加起来是 0.113。跟两端都用时实际得到的 0.142 差得挺远。之前输入端单用的差值加上输出端单用的差值，几乎正好等于两端都用的差值。那种讨人喜欢的「可加性」，现在看来是没了 :-(

不过，这批结果还是挺有意思！把所有结果放在一起看看吧。

### 实验结果 {#the-results}

下表汇总了所有的训练。为了让表格好读些，我去掉了费用、最终训练损失和训练时间这几列，按测试损失排了序。

| 模型 | 参数量 | 输入端 LoRE | 输出端 LoRE | 随机种子 | 智能初始化 | 初始训练损失 | 测试损失 |
|----------------------------------------------------------------------------------------------------------------------------------------|-------------|------------|-------------|------|------------|-----------------------|-----------|
| [`8xa100m40-lore-4-input-only`](https://huggingface.co/gpjt/8xa100m40-lore-4-input-only) | 130,943,360 | 是 | 否 | 42 | 原版 | 10.978 | 3.526610 |
| [`8xa100m40-lore-7-new-seed-input-only`](https://huggingface.co/gpjt/8xa100m40-lore-7-new-seed-input-only) | 130,943,360 | 是 | 否 | 123 | 原版 | 10.989 | 3.584511 |
| [`8xa100m40-lore-6-new-seed-baseline-disabled`](https://huggingface.co/gpjt/8xa100m40-lore-6-new-seed-baseline-disabled) | 163,009,536 | 否 | 否 | 123 | 无 | 11.006 | 3.597584 |
| [`8xa100m40-lore-1-baseline-disabled`](https://huggingface.co/gpjt/8xa100m40-lore-1-baseline-disabled) | 163,009,536 | 否 | 否 | 42 | 无 | 10.992 | 3.599611 |
| [`8xa100m40-lore-3-both-smart-init`](https://huggingface.co/gpjt/8xa100m40-lore-3-both-smart-init) | 98,877,184 | 是 | 是 | 42 | 原版 | 11.865 | 3.671585 |
| [`8xa100m40-lore-8-new-seed-both-smart-init`](https://huggingface.co/gpjt/8xa100m40-lore-8-new-seed-both-smart-init) | 98,877,184 | 是 | 是 | 123 | 原版 | 11.829 | 3.698644 |
| [`8xa100m40-lore-9-new-seed-output-only`](https://huggingface.co/gpjt/8xa100m40-lore-9-new-seed-output-only) | 130,943,360 | 否 | 是 | 123 | 原版 | 11.806 | 3.712537 |
| [`8xa100m40-lore-2-both-ordinary-init`](https://huggingface.co/gpjt/8xa100m40-lore-2-both-ordinary-init) | 98,877,184 | 是 | 是 | 42 | 无 | 10.89 | 3.723328 |
| [`8xa100m40-lore-5-output-only`](https://huggingface.co/gpjt/8xa100m40-lore-5-output-only) | 130,943,360 | 否 | 是 | 42 | 原版 | 11.817 | 3.737128 |
| [`8xa100m40-lore-10-both-corrected-smart-init`](https://huggingface.co/gpjt/8xa100m40-lore-10-both-corrected-smart-init) | 98,877,184 | 是 | 是 | 42 | 修正版 | 10.987 | 3.741209 |
| [`8xa100m40-lore-11-output-only-corrected-smart-init`](https://huggingface.co/gpjt/8xa100m40-lore-11-output-only-corrected-smart-init) | 130,943,360 | 否 | 是 | 42 | 修正版 | 10.986 | 3.785209 |

有几点很显眼：

-   只在输入端用 LoRE 的两个模型排在最前面。不过赢得并不轻松，`8xa100m40-lore-7-new-seed-input-only` 和 `8xa100m40-lore-6-new-seed-baseline-disabled` 只差 0.013，很可能还在[噪声范围内](https://www.gilesthomas.com/2026/04/llm-from-scratch-32i-interventions-what-is-in-the-noise)。那篇文章里，我用不同的权重初始化种子训练了三个模型，损失最多相差约 0.017。
-   修正智能初始化后的两个模型垫底，甚至比完全没做额外初始化的 `8xa100m40-lore-2-both-ordinary-init` 还差。

这一切又说明了什么呢？

### 说到最后 {#wrapping-up}

从上面的数字看，有三点值得一说。先别急着下结论，下面还有几条很重要的限制：

1.  即使只用在输入嵌入上，LoRE 也能大幅减少这类模型的参数量，测试损失甚至有可能*改善*（一次降低了 0.073，另一次降低了 0.013）。
2.  用在输出头上，参数量减少得一样多，测试损失却*恶化*了（三次分别增加了 0.115、0.138 和 0.186）。
3.  两头都用 LoRE 时，差值似乎在两个单端差值之和附近（三次里有两次非常接近），但好像并不能严格相加。

还有一点，说起来就更得谨慎了：

4.  我一直称作「智能初始化」的这套做法，数学上更干净利落的实现，效果居然不如我起初用错的那一版。不过这个比较只用一个种子做过，证据弱得多。

单用在输入端，测试损失看起来有所改善。两次改善中幅度较大的那一次，和单用在输出端时损失恶化的幅度，都不算小。我曾在 GPT-2 模型上试过各种[改动](https://www.gilesthomas.com/2026/04/llm-from-scratch-32j-interventions-trying-to-train-a-better-model-in-the-cloud#the-interventions)（比如去掉 dropout、调度学习率、裁剪梯度等），不少改动的效果也就这么大，甚至还小些。再做个比较：拿一个规模相当、不用 LoRE 的模型，用 Chinchilla 最优词元数的两倍来训练（每个参数 40 个词元，原来是 20 个），损失降低了 0.09。而把同样的算力用来按 Chinchilla 最优配比训练一个更大的模型，损失比基线低了约 0.13（原始数据见[这篇文章](https://www.gilesthomas.com/2026/08/chinchilla-check)）。

那么，只在输入端用 LoRE 就是「降低测试损失的神奇一招」吗？当然不是。只在输出端用、或者两端都用 LoRE，就是坏事吗？也未必。

首先得记住，这组实验的范围非常有限。虽然训练前后花了我大约 450 美元（我真该花点钱把我那台 [`poppy`](https://www.gilesthomas.com/2026/07/poppy-the-training-box-1-the-beginnings) 改造成更好用的训练机，好少给 Lambda 交点钱），我能测的也只有这些：

-   只测了我自己的 GPT-2 式模型（跟原版的几个重要区别：不共享权重，QKV 权重不带偏置，不用 dropout，权重采用 PyTorch 默认初始化）。
-   只用了两个种子。
-   智能初始化只试了两种做法，其中一种还只用了一个种子。
-   训练词元数是按不用 LoRE 的基线模型的 Chinchilla 最优配比选的。[^7]

哪怕只想弄清楚 LoRE 对这一种架构到底管不管用，也得多试很多个随机种子，还要改变训练长度（以词元数计），才能说得准：

-   说不定这个效果就只在我试过的种子上有？两个比一个好，三个又比两个好，四个就更好，依此类推。
-   会不会训练久了，效果就消失了？也许 LoRE 会让模型损失一部分容量，到了某个点就没法再进步了。直觉上也说得通。某种意义上，可以把训练想成把训练数据中的信息压缩进参数里。参数少了，能装下的信息自然多少会受限。

想可靠地判断智能初始化到底有没有好处，也得多试几个种子，看看「正确」的智能初始化不如「错误」的，是不是个普遍现象。如果是，又会是什么原因呢？

再说，单在输入端用 LoRE 似乎能降低损失，是做这几次实验时冒出来的发现。也许确有其事，也许没有。可 Andrew 在[最初那条留言](https://huggingface.co/gpjt/jax-with-mha-bias-fw-fwedu-5050-DEPRECATED/discussions/1#6aa94b7ff679b1d676c0a74a)里说的好处，压根儿是另一回事：LoRE 能省下*大量*参数，而损失只会增加一点点（这是他后来补充的）。把省下的参数再投进去，多加几层，把网络做深，没准就能把损失值上那点……呃，损失给补回来，甚至还有富余，最后得到一个能力更强的模型。

所以下面这些实验也很重要（我想我会做，不过得等一阵子）：

-   固定参数量的实验：
    -   只对输入端用 LoRE，能省下 3,200 万个参数。把它们「花」在多加几层上，结果会怎样？或者把模型做宽些（增大嵌入维度）呢？又或者两样都来一点？
    -   只对输出端用 LoRE，也做同样的比较。
    -   当然，还有输入和输出两端都用的情况。
-   固定计算量的实验。前面提过，单在输入端用 LoRE 省不了多少计算量。嵌入层虽然吃参数，算起来却很便宜。因此，这里也许更有意思的做法是只在输出端用 LoRE，再多喂些数据，把训练总计算量凑到一样多。这样能把损失值降回去吗？

有一点值得一提：做 Chinchilla 实验时，我把模型规模扩大到原来的 $\sqrt{2}$ 倍，增幅大约是 41%，跟我们两头都用 LoRE 能省下的 39% 相当接近。要是当时损失下降的幅度在这里也能重现，没准还真行？可话又说回来，那些模型训练时也多用了 41% 的词元，所以嘛……

光是把这些结果弄扎实，就还得做一大堆实验，这还没走出眼下这个架构呢。Andrew 说他那套配置效果很好，他的模型 Maba 看起来也确实跟我的很不一样。可换成 Qwen 那样的架构还管用吗？Mistral 呢？

接下来还有扩大模型规模的问题。LoRE 对小模型有价值，是因为嵌入层和输出头在总参数量里占比太大。我猜模型越大，它能帮上的忙就越少。

举个极端的例子。看 [Kimi K3 的论文](https://arxiv.org/abs/2607.24653)，它的词表大小是 16 万，隐藏维度是 7,168（我先假定嵌入向量也用这个维度）。这么算，嵌入层大概要用 1,146,880,000 个参数，输出头也一样，合计约 23 亿个参数（假设它不共享权重，这种庞然大物很可能确实不共享）。每个词元要激活 1,042 亿个参数，用上 LoRE，省下来的大约相当于激活参数量的 2%。可要是打算「再投资」去多加几层，真正该拿来比的是总参数量，不是激活参数量。总共约 2.8 万亿个参数，花在嵌入上的连 0.1% 都不到。听起来帮不上多大忙。

当然，除非只在输入端用 LoRE 确实能改善损失，而且模型放大后效果也不减弱……

不过这些都是猜测。要测这件事，我觉得可以换更大的模型，把之前那套训练再跑一遍。先试试 GPT-2 medium 和 large 这两个尺寸，怎么样？

活儿可真不少。要是我能用上 Google 的资源，大概已经一口气开跑一堆训练了。不过话说回来，要是我能用上 Google 的资源，我大概就不会在博客上写这事了……

这回有一点我想我会记住。LoRE 是个挺有意思的改动。以后碰上新模型，只要词表矩阵占了相当大一部分参数，我觉得就很值得试一试，看看有没有用。我自己以后会这么做。

如果还有谁也想试着用 LoRE 这样的办法训练模型，我很想听听你的消息。不管结果是好是坏，我都会很感兴趣。

谢谢你读到这里！还要好好谢谢 Andrew，给了我这么个可以拿来折腾的点子。玩得很开心 :-)

[^1]: 这个式子常写作 $Z = XW^{T}$，因为权重一般按 $d_{\text{out}}\times d_{\text{in}}$ 的形状存放，至少 PyTorch 是这样。不过那其实只是个[实现细节](https://www.gilesthomas.com/2025/02/basic-neural-network-matrix-maths-part-2)。

[^2]: 我最近也在折腾 LoRA，往后会多写些。基本做法是这样的：
    
    -   冻结构成模型参数的所有矩阵（比如在 PyTorch 里，把 `requires_grad` 设成 `False`）。
    
    -   给每一个想训练的矩阵（未必是全部，做微调时大家往往只训练一部分）加上一个*低秩适配器*。它跟上面那对 $A$ 和 $B$ 一样，也是两个矩阵，就放在原有矩阵的「旁边」，像这样：
    
        ![LoRA 示意图](images/lora.svg "LoRA 示意图")

        **图中文字（编辑补译）**：Inputs：输入；Original weights：原始权重；Adapter：适配器；+：相加；Outputs：输出。
    
        对低秩适配器里的矩阵，要*开启*梯度跟踪。适配器的计算结果会加到原始权重的计算结果上。
    
    这对组成适配器的矩阵，要学的是给原始权重的计算结果打个「差分补丁」。这样就能在一定程度上训练模型的这部分。
    
    效果好得出奇。还是那句话，往后我会专门细写。

[^3]: 我跟某个大语言模型讨论这个问题时（可惜忘了是哪一个），聊到了 *softmax 瓶颈*。后来和 Andrew 通信时也提到了它。这个说法出自[这篇论文](https://arxiv.org/abs/1711.03953)。我改天得仔细读一遍。跟这里有关的似乎是这一点：softmax 输出值的秩（可以粗略理解为，换一个上下文，预测结果能以多少种彼此独立的方式发生变化）受输入值的秩限制。假如强行让嵌入向量（在我的 GPT-2 small 里是 768 维）穿过一个 128 维的瓶颈，向量本身的秩就降低了。决定 softmax 输出的秩的是这个降低后的秩，所以结果会比原先用 768 维时差。听起来挺有道理。
    
    为免链接失效，把文献信息也列在这里：Yang, Z., Dai, Z., Salakhutdinov, R., & Cohen, W. W.（2018）。《突破 softmax 瓶颈：一种高秩 RNN 语言模型》（Breaking the softmax bottleneck: A high-rank RNN language model）。载于*国际学习表征会议（ICLR）*。

[^4]: 谢谢 Claude Opus 5.5 提醒我还有中心极限定理。我真的该复习一下统计学了。我敢肯定，早在上世纪 90 年代的某个时候，我还记得这条定理……

[^5]: 各式各样的 CUDA 抖动另当别论。不过即便如此，[前一阵子](https://www.gilesthomas.com/2026/04/llm-from-scratch-32i-interventions-what-is-in-the-noise)我用相同的配置，在配有 8 张 A100 的机器上隔了几个月跑了两次训练，得到的 Safetensors 文件逐比特完全相同。所以我觉得，在我这套配置下，这方面的影响微乎其微。

[^6]: 真想刨根问底，弄清为什么会这样，做错了智能初始化，究竟把「虚拟」权重 $W^{\prime}$ 的方差变成了什么样。不过我还是忍住吧。

[^7]: 我把这篇的草稿交给我的[大语言模型编委会](https://www.gilesthomas.com/2026/07/ai-use)看时，Grok 提出，只有输入嵌入用 LoRE 时看上去有好处，或许是因为这个模型平均每个参数见过的词元多了不少。想法挺有意思！算一算，每个参数对应的训练词元数，单用在输入端或单用在输出端的 LoRE 模型约为 25，两头都用的约为 33，不用 LoRE 的则是 20。
    
    不过，做 Chinchilla 实验时，我把每个参数的训练词元从 20 个加到 40 个，损失也只降低了 0.09。我相信大部分收益都出现在比较早的阶段，毕竟超额训练的边际收益会递减。可要按这个解释，只在输入端用 LoRE 就能降低 0.073，岂不意味着几乎全部收益都来自每个参数最先多出的那 5 个词元？这就有点可疑了。
    
    那是另外几次训练，种子不同，用的也是我那套 JAX 代码。它的基线损失比我的 PyTorch 代码更低，所以没法直接比。不过我觉得这个效果不大可能差得那么远。
    
    再用*归谬法*推一推，Grok 的逻辑听起来也有点站不住脚。要是砍掉一些参数，训练词元总数不变，每个参数分到的词元虽多了，通常也抵消不了模型变小的坏处。比方说，拿掉相当于 3,200 万个参数的几层 Transformer，再照删层前的模型规模，按 Chinchilla 最优词元数来训练。我不打算跑这个实验，可要是模型因此变好了，那我……恐怕得用「吃惊」以外的词来形容了。
