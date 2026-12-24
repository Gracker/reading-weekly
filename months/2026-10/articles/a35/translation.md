## RMSNorm

发表于 [2026 年 10 月](https://www.gilesthomas.com/2026/10/) 23 日，分类：[AI](https://www.gilesthomas.com/ai)、[PyTorch](https://www.gilesthomas.com/pytorch)。

归一化是大语言模型不可或缺的一环。GPT-2 的代码里有好几处用到了[层归一化（LayerNorm）](https://www.gilesthomas.com/2025/07/llm-from-scratch-16-layer-normalisation)。每个 Transformer 块里，我们先给输入的上下文向量做一次归一化，再送进多头注意力模块；把结果送进前馈网络（FFN）之前，还要再做一次：

![GPT-2 风格的 Transformer 块](images/transformers-block.svg)

图译：输入上下文向量 → 层归一化 → 多头注意力 → 与跳连的输入相加（＋）→ 层归一化 → 前馈网络 → 再与绕过这一支的向量相加（＋）→ 输出上下文向量。

……最后，通过输出头把上下文向量投影到词表空间之前，我们还要做一次。

这样模型更容易训练。我们让进入注意力模块、前馈网络和输出头的向量保持相对稳定的统计特性，有助于防止梯度消失或爆炸。

[用 JAX 以黑箱方式重新实现 GPT-2](https://www.gilesthomas.com/2026/07/llm-from-scratch-34b-building-and-training-gpt-2-small-in-jax#multiple-layers)时，我试过拿一个差不多搭好的模型去掉 LayerNorm 来训练。大约 100 步之后，训练就彻底失败了。损失升到了我预想中模型还没初始化时的水平，又训了约 700 步也没下来。（后面我会展示一次类似的训练结果。）

可见归一化很重要。不过，非得用 LayerNorm 吗？看看现在流行的开放模型，很多都换成了 RMSNorm。我想弄明白为什么。

下面我会讲讲 LayerNorm 和 RMSNorm 的区别，再给大家看看我分别用它们训练几个 GPT-2 small 风格模型的结果。

### 原理

RMSNorm 出自 [Biao Zhang 和 Rico Sennrich 在 2019 年发表的论文](https://arxiv.org/abs/1910.07467)<a id="fnref-1"></a>[1](#fn-1)，读起来出乎意料地轻松。他们直接拿新方法和 LayerNorm 比较。按他们的说法，当时多数人觉得，对均值做归一化是 LayerNorm 的关键所在。两位作者不太确定这一点，觉得真正起作用的可能是对尺度做归一化。

这话怎么理解？先回顾一下 LayerNorm。

<a id="layernorm"></a>

#### LayerNorm

上图的归一化层接收一批上下文向量。一个批次里，每条序列的每个词元都对应一个向量。LayerNorm 分别处理每个向量<a id="fnref-2"></a>[2](#fn-2)，分两步：

- 把上下文向量归一化到均值为零、方差为一。
- 用训练学到的参数，对归一化后的向量做缩放和平移（也就是加偏置）。

我们算一遍。先看归一化。假设初始上下文向量是：

(2, 4, 6)ᵀ

均值为 (2+4+6)/3=4。每个元素都减去均值，得到：

(−2, 0, 2)ᵀ

……均值变成了 (−2+0+2)/3=0。均值的事就解决了。下面我把这一步叫作「重新居中」，原因应该一看就明白吧！

要让方差变成一，得把每个元素都除以整个向量的标准差（SD）。至于为什么，详见[我以前写的 LayerNorm 文章](https://www.gilesthomas.com/2025/07/llm-from-scratch-16-layer-normalisation#the-variance)。

标准差是方差的平方根。算方差时，先算出各元素与均值之差，分别平方，求和，再除以元素个数。<a id="fnref-3"></a>[3](#fn-3)

这里有个巧妙的办法。上一步已经把均值调到了零，向量里的数恰好就是它们各自与均值之差。逐个平方再求平均，就得到了方差：

((−2)² + 0² + 2²)/3 = 8/3 = 2⅔

再说一次，标准差是方差的平方根，这里是 √(2⅔)≈1.63。把已经居中的数分别除以它，就得到归一化后的上下文向量：

(−2/1.63…, 0/1.63…, 2/1.63…)ᵀ = (−1.22…, 0, 1.22…)ᵀ

可以验算一下方差是不是 1。记得吗？只要把各元素的平方取平均：

((−1.22…)² + 0² + 1.22…²)/3 = 3/3 = 1

这就完成了 LayerNorm 里的归一化。我们把上下文向量按均值重新居中，方差也调到了一。

现在要对归一化后的向量做缩放和平移。好不容易把均值调到零、方差调到一，直觉上这有点像又把它们调了回去。别忘了，我们做归一化是想让结果的统计特性稳定下来。至于具体什么样的统计特性最理想，应该由网络自己学。第一步先把一切调到已知状态，再从这里出发，通过平移和缩放，变成网络学到的、自己真正需要的样子。

这两步分别用一个与上下文向量等长的可训练向量，缩放向量和平移向量的长度都是 d<sub>emb</sub>，按元素运算。假设缩放向量是：

(3, 2, 1)ᵀ

原来的上下文向量归一化后是：

(−1.22…, 0, 1.22…)ᵀ

和缩放向量对应的元素相乘，得到：

(−1.22…×3, 0×2, 1.22…×1)ᵀ = (−3.66…, 0, 1.22…)ᵀ

……缩放就完成了。同样，假设平移向量是：

(10, 11, 12)ᵀ

……把它加到缩放后的向量上：

(−3.66…+10, 0+11, 1.22…+12)ᵀ = (6.34…, 11, 13.22…)ᵀ

……LayerNorm 就做完了。

算起来还挺费事。列个清单看看：

- 求均值：长度为 d<sub>emb</sub> 的上下文向量要做 d<sub>emb</sub>−1 次加法，再做一次除法。
- 按均值重新居中：d<sub>emb</sub> 次减法。
- 求方差：居中后的向量就是各元素与均值之差，省了这一步。接着逐个平方，做 d<sub>emb</sub> 次乘法；求和，做 d<sub>emb</sub>−1 次加法；最后做一次除法。
- 方差转成标准差：开一次平方根。
- 全部除以标准差：d<sub>emb</sub> 次除法。
- 乘以缩放向量：d<sub>emb</sub> 次乘法。
- 加上平移向量：d<sub>emb</sub> 次加法。

合起来，批次中的每个上下文向量都需要：

- 加减法：d<sub>emb</sub>−1+d<sub>emb</sub>+d<sub>emb</sub>−1+d<sub>emb</sub>=4d<sub>emb</sub>−2 次
- 除法：1+1+d<sub>emb</sub>=2+d<sub>emb</sub> 次
- 乘法：d<sub>emb</sub>+d<sub>emb</sub>=2d<sub>emb</sub> 次
- 开平方：1 次

再看 RMSNorm，比较一下。

#### RMSNorm

RMSNorm 的想法是试试能不能少做点计算。具体说，我们跳过求均值这一步，根本不打算让上下文向量重新居中，只把它们缩放到同一长度。做法是给每个向量算个平均长度，具体就是均方根（Root Mean Square，当然也就是 RMS），向量里的每个数都除以它。然后像 LayerNorm 那样再做缩放，但不平移。后面再说原因。

再拿数字算一遍，就用刚才的上下文向量：

(2, 4, 6)ᵀ

顾名思义，均方就是把所有数平方后求平均：

MS = (2²+4²+6²)/3 = (4+16+36)/3 = 56/3 = 18⅔

均方根就是再开平方，约为 4.32。把各项都除以它：

(2/4.32…, 4/4.32…, 6/4.32…)ᵀ = (0.46…, 0.92…, 1.38…)ᵀ

凭直觉你可能会猜，所得向量的均方根应该是一。确实如此。均方是：

(0.46…² + 0.92…² + 1.38…²)/3 = 3/3 = 1

……再开平方得到均方根，当然还是 1。

可见，除以各自的均方根后，所有上下文向量的均方根都变成了一。至于均值，可以差得很远，我们根本没去管它。

这就是简化后的归一化。接下来，和 LayerNorm 一样，用可训练的缩放向量逐元素缩放，但不平移。有意思的是，原论文给了带平移和不带平移两种公式。首次介绍这个方法的式（4）不带平移，称作一般形式的式（5）却带了。我没看明白他们测试时到底用了哪一种。不过有个细节值得留意（谢谢 GPT-6 Astra 帮我翻出来）：其中一位作者发在 [GitHub 上的代码](https://github.com/bzhangGo/rmsnorm/blob/master/rmsnorm_torch.py)有个可选的 `bias`，默认关闭。

总之，现在好像流行不带平移的 RMSNorm。我直觉上觉得这很合理。除以均方根已经把向量里各个值的尺度统一了，再去「调一调」尺度，让统计特性合乎需要，说得通。可我们没对均值归一化，输出就没有一个稳定的基准可供平移。当然，硬要加也行，只是本来就没减掉「旧均值」，直觉上也没必要补回一个「新均值」。这说法也许有点含糊，但好像还有几分道理。

那就用流行的不带平移的版本。RMSNorm 能省多少计算？

- 把每个数平方：d<sub>emb</sub> 次乘法。
- 求平均得到均方：d<sub>emb</sub>−1 次加法，再做一次除法。
- 得到均方根：开一次平方根。
- 把所有数都除以均方根：d<sub>emb</sub> 次除法。
- 乘以缩放向量：d<sub>emb</sub> 次乘法。

总计：

- 加减法：d<sub>emb</sub>−1 次
- 除法：1+d<sub>emb</sub> 次
- 乘法：d<sub>emb</sub>+d<sub>emb</sub>=2d<sub>emb</sub> 次
- 开平方：1 次

和 LayerNorm 相比：

- 加减法：少了 (4d<sub>emb</sub>−2)−(d<sub>emb</sub>−1)=3d<sub>emb</sub>−1 次。
- 除法：少了 (2+d<sub>emb</sub>)−(1+d<sub>emb</sub>)=1 次。
- 乘法：相差 2d<sub>emb</sub>−2d<sub>emb</sub>=0 次。
- 开平方：相差 1−1=0 次。

算起来确实便宜，加减法少了不少。问题是，能省下的训练时间值得我们换吗？

论文作者训练了好几类模型（包括一种早期的 Transformer），结论是值得。用 RMSNorm 得到的损失和用 LayerNorm 训练的差不多，有时还更低。当然，现在开放的大语言模型这么普遍地采用它，似乎也说明了这一点。

换成我自己的模型，效果会好吗？性能会提升吗？能提升多少？

该写点代码，训几个模型看看了。

### 代码

用 PyTorch 写 RMSNorm 相当简单：

```python
class RMSNorm(nn.Module):

    def __init__(self, emb_dim):
        super().__init__()

        self.emb_dim = emb_dim
        self.scale = nn.Parameter(torch.ones(self.emb_dim))
        self.eps = RMSNORM_EPS


    def forward(self, xs):
        squares = xs ** 2
        mean_squares = squares.mean(dim=-1, keepdim=True)
        rms = torch.sqrt(self.eps + mean_squares)
        return (xs / rms) * self.scale
```

输入的一批上下文向量形状为 b×n×d<sub>emb</sub>，b 是批大小，n 是序列长度。和刚才手算的一样，`forward` 方法先把所有数平方，然后沿最后一维 d<sub>emb</sub> 求平均，每个上下文向量各得一个均值。用 `keepdim=True` 保留维度，结果的形状就是 b×n×1，而非 b×n。

接着开平方求均方根。不过开方前先加上一个很小的 ϵ，保证结果不为零（否则下一步就会除以零）。最后把输入的数除以调整后的均方根，再乘上可训练的缩放向量，就好了。

有一点值得一提。我本来觉得，做除法时再加 ϵ 会自然些，像这样：

```python
        rms = torch.sqrt(mean_squares)
        return (xs / (rms + self.eps)) * self.scale
```

不过写的时候，书里 LayerNorm 的代码就在眼前，我注意到它是在开平方之前加上自己的 ϵ 的：

```python
    def forward(self, x):
        mean = x.mean(dim=-1, keepdim=True)
        var = x.var(dim=-1, keepdim=True, unbiased=False)
        norm_x = (x - mean) / torch.sqrt(var + self.eps)
        return self.scale * norm_x + self.shift
```

……所以我决定保持一致。后来查 PyTorch 内置 RMSNorm 类的文档，发现和我做法一样，看来这样做才「对」。数接近零时，两种写法的表现差别很大，所以保持一致很重要。

既然提到了 PyTorch 内置的 RMSNorm，我们就仔细看看。

### PyTorch 内置的类

前段时间我发现，在本机训练时，把 [Sebastian Raschka](https://sebastianraschka.com/) 写的《[从零构建大语言模型](https://www.manning.com/books/build-a-large-language-model-from-scratch)》配套代码里手写的 GELU 换成 [PyTorch 内置的 GELU 模块](https://www.gilesthomas.com/2026/08/built-in-gelu)，速度快了不少，从每秒 21,000 个词元提高到了 25,000 个。

PyTorch 也内置了 [`LayerNorm`](https://docs.pytorch.org/docs/2.14/generated/torch.nn.LayerNorm.html) 和 [`RMSNorm`](https://docs.pytorch.org/docs/2.14/generated/torch.nn.RMSNorm.html) 模块。

我觉得书里其实可以直接用 PyTorch 的 GELU，不过把 LayerNorm 的代码写出来，我百分之百赞成。毕竟《拼几块随手挑来的 PyTorch 零件搭个大语言模型》听起来就差点意思。这次做实验，我也想跑跑自己写的 RMSNorm。

不过，既然用 RMSNorm 是为了加快训练，我就想把两种提速办法比一比：换归一化方法能快多少？从手写换成内置模块又能快多少？毕竟，内置模块可以用融合内核，这优势可能很大。上面那段 Python 代码每一步都要转到 CUDA 做计算，再回到 Python 看下一步干什么。现在可以把整套操作写进一个 CUDA 例程，一口气跑完。更妙的是，可以对整个例程做优化。常用的东西可以留在寄存器里，数据的布局可以尽量利用缓存，等等。换成 Python 实现，每一步结束时都得把所有数据写回显存。显然划算。我猜内置 GELU 更快，很大程度上就是这个原因，所以我预计 PyTorch 的归一化类也能让训练快不少。

这样一来，我得让代码能方便地切换各种归一化方法。

### 切换归一化方法的代码

开头提到，原版 GPT-2 的代码在三处用了 LayerNorm：

- 每个 Transformer 块中用两次：
    - 多头注意力（MHA）之前；
    - 前馈网络（FFN）之前。
- 最后，在输出头之前再用一次。

Transformer 块的代码是这样的：

```python
class TransformersBlock(nn.Module):

    def __init__(self, cfg):
        super().__init__()
        ...
        self.norm1 = LayerNorm(cfg["emb_dim"])
        self.norm2 = LayerNorm(cfg["emb_dim"])
        ...


    def forward(self, inputs):
        ...
        shortcut = x
        x = self.norm1(x)
        x = self.att(x)

        ...

        shortcut = x
        x = self.norm2(x)
        x, this_block_moe_routing_info = self.ff(x)
        ...
```

……输出头那部分是这样：

```python
class GPTModel(nn.Module):

    def __init__(self, cfg):
        super().__init__()
        ...
        self.final_norm = LayerNorm(cfg["emb_dim"])
        ...

    def forward(self, in_idx):
        ...
        x, moe_routing_info = self.trf_blocks((x, None))
        x = self.final_norm(x)

        logits = self.out_head(x)
        ...
```

基本和 Raschka 书里的一样，只是为了[支持混合专家模型做了几处改动](https://www.gilesthomas.com/2026/09/gpt-2-to-moe)（这次实验没启用）。

我想在 `cfg` 字典里放个配置项，控制用哪一种归一化。显然，只要用来替换现有 `LayerNorm` 实现的各个类都和它兼容，就可以直接换。于是我把创建 `LayerNorm` 实例的那几行改成了：

```python
        self.norm1 = make_norm(cfg)
        self.norm2 = make_norm(cfg)
        ...
        self.final_norm = make_norm(cfg)
```

……再这样定义 `make_norm`：

```python
def make_norm(cfg):
    norm_type = cfg.get("norm_type", "handrolled_layernorm")
    if norm_type == "handrolled_layernorm":
        return LayerNorm(cfg["emb_dim"])
    elif norm_type == "pytorch_layernorm":
        return nn.LayerNorm(normalized_shape=cfg["emb_dim"], eps=LAYERNORM_EPS)
    elif norm_type == "handrolled_rmsnorm":
        return RMSNorm(cfg["emb_dim"])
    elif norm_type == "pytorch_rmsnorm":
        return nn.RMSNorm(
            normalized_shape=cfg["emb_dim"], eps=RMSNORM_EPS,
            elementwise_affine=True
        )
    elif norm_type == "no_norm":
        return nn.Identity()
    else:
        raise Exception(f"Unknown <!--CODE_BLOCK_15744--> of {norm_type!r}")
```

这样就可以选 Raschka 最初手写的 LayerNorm、我写的 RMSNorm，或两者各自的 PyTorch 实现。还可以完全不用归一化，我觉得值得拿它做个对照。给 PyTorch 实现显式设置 `eps`，是为了让它们尽可能贴近手写版<a id="fnref-4"></a>[4](#fn-4)。给 PyTorch 的 `RMSNorm` 写上 `elementwise_affine=True` 纯粹是我小心过头了，默认值就是这样。

起初有件事让我不放心，后来发现没关系，那就是权重初始化。以前很多次测试里，光是训练前随机分到的权重不同，模型表现就可能好很多或者差很多。要是换了模型的组成模块，比如把 LayerNorm 换成 RMSNorm，而这两个模块在创建时消耗的随机数数量不同，后续创建的每个模块初始化权重时拿到的随机数就都变了。这样测试结果就混进了别的影响。

不过再看一眼代码，我就知道不用担心。Raschka 的 LayerNorm 和我的 RMSNorm 都不取随机数，可训练参数直接设成一和零，PyTorch 也是这样。其实我还有点失落，因为有一段我颇得意的代码用不上了。不过事情确实简单了。<a id="fnref-5"></a>[5](#fn-5)

看起来都能用。我在本机用每种设置各做了一次短训练，确认损失会下降。可以正式测了。

### 开始训练

和往常一样，我打算从头训练以 GPT-2 small 为基础的模型，有两处不同：

- 不共享权重。
- QKV 矩阵不加偏置。

算下来每个模型约 1.63 亿个参数。虽说很小，希望也够看出点有趣的结果。

训练时我打算这样做：

- 不用 dropout。
- 调度学习率：前 5% 的训练用来预热，从零升到 0.0014，之后按余弦曲线衰减到 0.00014。
- 按 [Chinchilla 的最优配比](https://www.gilesthomas.com/2026/08/chinchilla-check)，每个参数对应约 20 个训练词元。

训练可不便宜。之前做同等规模的模型，在本机 RTX 3090 上要训约两天；用一台配有 8 张 A100、每张显存 40 GiB 的机器跑分布式数据并行（DDP），得花约 40 美元（耗时约 2 小时 30 分钟）。

所以我不想训一大堆。想来想去，最少也该训这么几个：

- 一个用原来的 LayerNorm。
- 一个用 PyTorch 的 LayerNorm。
- 一个用我手写的 RMSNorm。
- 一个用 PyTorch 的 RMSNorm。

另外我想快速试一次完全不做归一化，确认训练会失败。

我都在 [Lambda](https://lambda.ai/) 上跑。碰到过实例不够用的问题，不过 [`lambda-manager`](https://github.com/gpjt/lambda-manager) 再次帮上了忙。我开到了三个实例，把几次训练分到上面跑。

所有测试都用惯常的这组命令，保证库版本之类的条件相同：

```bash
git clone https://github.com/gpjt/ddp-base-model-from-scratch.git
cd ddp-base-model-from-scratch/
./setup_lambda.sh
uv sync
uv run torchrun --nproc_per_node=8 ddp_train.py CONFIG datasets
```

……其中 `CONFIG` 分别填我为每次训练建的配置：

-   [`8xa100m40-rmsnorm-1-hand-layernorm`](https://github.com/gpjt/ddp-base-model-from-scratch/tree/bbc13c63c05672b54200a5e9a760c43ba2334579/runs/8xa100m40-rmsnorm-1-hand-layernorm)
-   [`8xa100m40-rmsnorm-2-pytorch-layernorm`](https://github.com/gpjt/ddp-base-model-from-scratch/tree/bbc13c63c05672b54200a5e9a760c43ba2334579/runs/8xa100m40-rmsnorm-2-pytorch-layernorm)
-   [`8xa100m40-rmsnorm-3-hand-rmsnorm`](https://github.com/gpjt/ddp-base-model-from-scratch/tree/bbc13c63c05672b54200a5e9a760c43ba2334579/runs/8xa100m40-rmsnorm-3-hand-rmsnorm)
-   [`8xa100m40-rmsnorm-4-pytorch-rmsnorm`](https://github.com/gpjt/ddp-base-model-from-scratch/tree/bbc13c63c05672b54200a5e9a760c43ba2334579/runs/8xa100m40-rmsnorm-4-pytorch-rmsnorm)
-   [`8xa100m40-rmsnorm-5-no-norm`](https://github.com/gpjt/ddp-base-model-from-scratch/tree/bbc13c63c05672b54200a5e9a760c43ba2334579/runs/8xa100m40-rmsnorm-5-no-norm)

除了 `norm_type`，各配置都一样。唯独不做归一化的测试还有一处小区别，正好接下来就要说到。

### 结果

先看不做归一化的测试。凭以前的经验，我怀疑很快就会出问题，所以把保存检查点和记录训练损失的间隔从每 617 个全局步改成每 10 步。果然，到第 530 步时，每个训练步记录的损失就一直是 `nan`。我在第 640 步强行停了训练。

训练损失是这样的：

![不做归一化时的损失](images/no-norm-loss-chart.png)

图译：训练过程：损失。横轴为全局步数，纵轴为损失。浅蓝色带表示最小值到最大值的范围，蓝色虚线表示平均损失，红色竖虚线标出表现最好的一步。

可以看出，损失在第 500 步开始上升，后来索性不再尝试记录损失了。梯度也一下子冲出了图的上沿：

![不做归一化时的梯度](images/no-norm-grad-norm-chart.png)

图译：训练过程：梯度范数。横轴为全局步数，纵轴为裁剪前的梯度 L2 范数。深绿、浅绿两条带叉号的线分别表示最大值和平均值，水平虚线表示梯度裁剪阈值。

这下我就放心了！和预想的一样，训练基于 Transformer 的大语言模型时，什么归一化都不做，效果不怎么样。

其他几次训练就平淡多了，全都正常结束。我下载了模型，用平时留出来的测试集逐个跑了一遍，好用同一个指标比较质量。结果如下：

| 模型 | 训练时间（秒） | 每秒词元数 | 测试损失 |
| --- | --- | --- | --- |
| [`gpjt/8xa100m40-rmsnorm-1-hand-layernorm`](https://huggingface.co/gpjt/8xa100m40-rmsnorm-1-hand-layernorm) | 9,358 | 348,364 | 3.595336 |
| [`gpjt/8xa100m40-rmsnorm-2-pytorch-layernorm`](https://huggingface.co/gpjt/8xa100m40-rmsnorm-2-pytorch-layernorm) | 8,324 | 391,659 | 3.571158 |
| [`gpjt/8xa100m40-rmsnorm-3-hand-rmsnorm`](https://huggingface.co/gpjt/8xa100m40-rmsnorm-3-hand-rmsnorm) | 9,134 | 356,899 | 3.601292 |
| [`gpjt/8xa100m40-rmsnorm-4-pytorch-rmsnorm`](https://huggingface.co/gpjt/8xa100m40-rmsnorm-4-pytorch-rmsnorm) | 8,289 | 393,294 | 3.572383 |

链接指向 Hugging Face 上的模型本身。

这可有意思了！先看训练速度。

#### 训练速度

我们本来想研究的是 RMSNorm 和 LayerNorm 的性能差异，那就把同类实现放在一起比。手写 RMSNorm 训练起来确实比手写 LayerNorm 快一点，可不论看训练时间还是每秒处理的词元数，都只快了约 2.5%。换成 PyTorch 内置模块，差距更小，RMSNorm 只快了 0.5%。

不再多跑一大批训练，我没把握说这种测试的噪声有多大。不过到现在我已经训过 60 多个这样的模型了。凭直觉，2.5% 的差距多半是真的，0.5% 却很可能只是噪声。尤其要注意，两次手写版训练碰巧跑在同一个实例上，两个 PyTorch 版却跑在不同实例上。这也让 2.5% 那个数字更可信些。

再看表里最显眼的差距：PyTorch 的融合实现比手写版快得多。LayerNorm 用时少了 11%，RMSNorm 提速稍小，还差一点到 10%。这个绝对不是噪声。相比之下，换归一化方法省的那点时间就不起眼了！<a id="fnref-6"></a>[6](#fn-6)

再来看看模型质量。

#### 测试损失

还是先把同类实现放在一起比。手写 RMSNorm 的测试损失比手写 LayerNorm 高了 3.601292−3.595336=0.005956。差别很小。

同样，PyTorch 的 RMSNorm 比它的 LayerNorm 损失高了 3.572383−3.571158=0.001225。

我很想说这些差距都在噪声范围内。可我手上没有数字支持这种说法。[以前研究噪声](https://www.gilesthomas.com/2026/04/llm-from-scratch-32i-interventions-what-is-in-the-noise)时，我量过改变初始权重会带来多大波动，也量过固定初始权重、只给模型初始化之后的步骤换随机种子会怎样。可那些训练用了 dropout，这次没用。

理论上，我的训练循环应该完全确定，权重初始化之后就不再用随机数了。[前些时候](https://www.gilesthomas.com/2026/04/llm-from-scratch-32i-interventions-what-is-in-the-noise)，我用同一套配置在配有 8 张 A100 的机器上做过两次训练，前后相隔几个月，得到的 Safetensors 文件逐比特相同。

可我们这次是从特定的一组初始权重出发，看换用不同的归一化设置来训练会怎样。完全有可能有些初始权重更适合用 LayerNorm 来训，另一些则更适合 RMSNorm。

所以，虽然两组都是 RMSNorm 稍差一点，这点挺有意思，但要有把握，我还得多训一批不同的模型。眼下还是先算作噪声吧。

再来看那个大差距……这回差得最多的依然是手写版和 PyTorch 内置版，换 LayerNorm 或 RMSNorm 反倒差得不多。LayerNorm 用 PyTorch 版，损失比手写版低了 3.595336−3.571158=0.024178，也就是更好！RMSNorm 的差距则是 3.601292−3.572383=0.028909。

这两个差距可不算小。我对 GPT-2 代码试过各种[改动](https://www.gilesthomas.com/2026/04/llm-from-scratch-32j-interventions-trying-to-train-a-better-model-in-the-cloud)。从自动混合精度（AMP）切到全程 32 位，损失改善了 0.012558；加上梯度裁剪，改善了 0.013209；给 QKV 权重加上偏置，改善了 0.022141。这次两个差距都比这些改善大。

要查清这是不是某种噪声，我得再跑很多次训练，眼下我不打算花这笔时间和钱。我觉得有两种可能：

1. 这是数值差异产生的噪声，比如舍入造成的。想象一下，训练刚开始就有一点点差异：某一个参数用手写代码更新到了 0.11892473，融合代码却把它更新到了 0.11892474。下一步的结果就有一点不同，梯度也变了，两个模型又分开了一点。用 32 亿个词元走完 33,000 个训练步，可想而知，两个模型可能已经相去甚远。我们在崎岖的损失曲面上颠簸着一路找下坡，起点附近的一点小变化就可能让落脚点大不一样。
2. 或者，有没有可能在这个例子里，PyTorch 的实现由于某种系统性的原因，确实更好？

一方面，两组结果这么一致，很有意思。如果两个 PyTorch 模型都优于手写版，但幅度各不相同，那很容易归为巧合（我算下来概率是 25%，不过你也可以主张是 1/6）。可两边改善的幅度这么接近，就不太好解释了。

另一方面，要真有系统性的差异，至少我会觉得非常奇怪。我相当确信，手写实现和 PyTorch 版在数学上等价。代码我检查了一遍又一遍，LayerNorm 那份还是行家写的。我也分别拿给 Claude Opus 5.5 和 GPT-6 Astra 看过，两次都把思考强度设为「高」，让它们检查有没有差别<a id="fnref-7"></a>[7](#fn-7)。虽然不能排除出错的可能，但为了排除错误，我着实下了不少功夫。

眼下我想姑且也把这算作噪声。奇怪的巧合我以前也遇到过。老读者或许记得我[写 LoRE 的那篇文章](https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices)：只在输入端用它带来的损失变化量，加上只在输出端用它带来的变化量，几乎正好等于两端都用的变化量。用了两个不同的随机种子，两次都能复现，怎么看都像真有这么回事。结果我改了代码里的一处地方，它就消失了。要真有这种可加效应，那处改动本不该影响它。还得再测。

我觉得有组实验会很有意思：除了换随机种子，再把权重初始化策略整个换掉。如果不用 PyTorch 的默认初始化，改用 GPT-2 论文里写的那种，结果会怎样？（过阵子再写这个。）

还是回到这次实验。手头这些结果能告诉我们什么？

### 最后说几句

开始这组实验时，我有两个目标：弄懂 RMSNorm 怎么工作；看看能不能得到和原论文相似的结果，也就是损失和 LayerNorm 相当，训练时间却能明显缩短。

第一个目标达成了，我挺满意。希望读到这里，你也弄明白它是怎么工作的了！

我觉得损失也符合预期。还是那句话，得换用多组起始权重，做规模大得多的实验，我才能确定。不过 RMSNorm 和 LayerNorm 的差距这么小，的确让人放心。

训练速度就没那么亮眼了。手写代码那 2.5% 的提速看起来可能是真的，一换成 PyTorch 内置类，这点优势就几乎消失了。

当然，差得多的是 PyTorch 内置类和手写实现。用融合内核做这些事能提速，我倒不太意外，尤其是之前用内置 GELU 也有过类似的提升。不过，要是用了 [`torch.compile`](https://docs.pytorch.org/docs/2.14/generated/torch.compile.html)，差距会不会缩小？这倒很值得看看。

可损失也改善了，这就有意思了。同样，要弄清这是真有效果还是噪声，我得再跑一大堆训练。多半还是噪声，可两种情况下都是 PyTorch 占优，幅度又那么接近，这件事我一直放不下。

除此以外，还有个问题没解决。RMSNorm 没显出多大的速度优势，尤其是用融合内核时。和 LayerNorm 比，它看不出明显更差，也看不出更好。那为什么这么多开放权重的模型都喜欢用它？

我第一个念头是，会不会模型越大，节约成本的效果就越好？不过想了一遍，我觉得恰好相反：规模越大，影响反而越小。

回想一下，按运算次数算，每个上下文向量用 RMSNorm 可以省掉 3d<sub>emb</sub> 次加减法。随着 d<sub>emb</sub> 增大，省下的次数会跟着稳定增长。模型层数增加，RMSNorm 的个数当然也成比例增加。所以我想，单看省下的绝对运算量，它随宽度和深度各自的增长大致呈线性增长。

可模型里还有些开销随宽度增长得比线性更快。比如在 GPT-2 里，前馈网络把 d<sub>emb</sub> 维映射到 4d<sub>emb</sub> 维再映射回来，计算量是 O(d<sub>emb</sub>²)。更新的实现用了 SwiGLU，但我相信增长的阶数一样。

更不用说现在的模型上下文更长。归一化的计算量随序列长度线性增长，RMSNorm 节约的计算量也是如此，可全注意力在序列长度这一项上是 O(n²)。

所以，对于这些上下文长度为 1,024 个词元、只有 1.63 亿个参数的小模型，提升要是只有比如说 0.5%，更大的模型按百分比算，提升就更小了。

哪怕并非如此，金额也不大。广为报道的 DeepSeek V3 训练成本是 600 万美元（没算研发等一大堆开销，不过这里就该用这个数）。就算不管前面的分析，直接套用这个比例，用 RMSNorm 也只省下 3 万美元。这基本上是个上限，按预期实际节省的应该少得多。

不过，也有可能和架构有关。这些开放模型和我用的 GPT-2 风格代码有很多不同。它们用 RoPE 做位置编码，前馈网络用 SwiGLU。Mistral 的注意力机制也有好几处不同。乍看我想不出这些差别有什么明显的理由能让 RMSNorm 跑得更快。不过我完全能想象，这些架构可能更「喜欢」某一种归一化方式，损失会更低。说不定大家发现的是这个。

其他可能性还多着呢。如果大家普遍发现它和 LayerNorm 一样好，那也许只是一股风潮。一个模型用了，下一个没什么特别的理由要换回去，如此往复。大语言模型也普遍在去掉偏置，比如 QKV 权重上的偏置，RMSNorm 正合这个趋势。再说，它确实简单一点！

不管是什么原因，RMSNorm 省掉了重新居中，比 LayerNorm 简单了这么一点点。有没有更简单、效果还能更好的办法？和 Claude Opus 5.5 聊起这个话题时，它提到一篇很有意思的论文[《不用归一化的 Transformer》](https://arxiv.org/abs/2503.10622)<a id="fnref-8"></a>[8](#fn-8)，其中一位作者在 [GitHub 上写了篇很不错的介绍](https://jiachenzhu.github.io/DyT/)。他们注意到，归一化层学到的变换，最后往往有点像 tanh 函数那样的 S 形映射。于是他们试着用它来替代归一化，给这套方法起名叫动态双曲正切（Dynamic Tanh，DyT），结果还挺好！

开头第一句我写的是「归一化是大语言模型不可或缺的一环」。我说错了吗？我想得看怎么定义「归一化」。他们用 tanh 的这个办法，算不算某种归一化？不过，既然 [Yann LeCun](https://en.wikipedia.org/wiki/Yann_LeCun) 也是论文作者之一，要反对他给的定义，我恐怕得先掂量掂量 ;-)

他们的 DyT 还是留待后文再谈吧。目前看来，对我一直在折腾的这些模型，RMSNorm 和 LayerNorm 在模型质量上基本一样，速度或许稍快一点，至少不用融合模块时是这样。

不过，把手写的归一化换成 PyTorch 融合模块，速度可就快得多了。这次实验里损失也跟着改善，很有意思。可要我说这效果是真的，我肯定还得多做不少实验！

眼下，弄懂了 RMSNorm 的原理，我挺开心。不过我想我不会把它当成以后训练时的标准配置。至于后续实验，就和那几百件等我以后研究的事放在一堆吧。等我学完 RoPE、SwiGLU，还有其他那一大串东西之后……

谢谢阅读！

* * *

<a id="fn-1"></a> **1.** 为防链接失效，附上引文：Biao Zhang、Rico Sennrich（2019），《均方根层归一化》。 [↩](#fnref-1)

<a id="fn-2"></a> **2.** 早先有一种叫 BatchNorm 的归一化技术，作用于整个批次，现在好像不太流行了。论文里讨论了一些原因。 [↩](#fnref-2)

<a id="fn-3"></a> **3.** 如果用[贝塞尔校正](https://mathworld.wolfram.com/BesselsCorrection.html)，就除以元素个数减一。这篇里我不用校正，不过两种算法在数学上都说得通。 [↩](#fnref-3)

<a id="fn-4"></a> **4.** Raschka 的 LayerNorm 实现没用贝塞尔校正，因而和 GPT-2 原版代码兼容。具体说，它用的是关键字参数 `unbiased`：

```python
var = x.var(dim=-1, keepdim=True, unbiased=False)
```

根据 [PyTorch 的 `var` 文档](https://docs.pytorch.org/docs/2.14/generated/torch.var.html)，这是 PyTorch 2.0 之前的写法，相当于：

```python
var = x.var(dim=-1, keepdim=True, correction=0)
```

再看 [`LayerNorm` 的文档](https://docs.pytorch.org/docs/2.14/generated/torch.nn.LayerNorm.html)：

> 方差采用有偏估计量计算，等价于 `torch.var(input, correction=0)`。

这就对上了。 [↩](#fnref-4)

<a id="fn-5"></a> **5.** 万一以后我想用，就把代码放在这里：

```python
from contextlib import contextmanager

...

@contextmanager
def stable_rng():
    after_seed = random.getrandbits(63)
    try:
        yield
    finally:
        random.seed(after_seed)
        torch.manual_seed(after_seed)
        torch.cuda.manual_seed_all(after_seed)
```

有了它，凡是可能从各个随机数生成器取用数量不定的随机数的操作，都可以包在 `with stable_rng():` 里。无论里面取了多少，出来之后状态都能保持一致。

早些时候写的那些代码里，要是用了这个办法，就不用那么费劲地保证模型不论怎么配置，代码走哪条分支都要消耗同样多的随机数了。 [↩](#fnref-5)

<a id="fn-6"></a> **6.** 我想到一种可能：LayerNorm 提速更多，也许是因为 PyTorch 版解决了手写代码里一处效率问题。别忘了，我们最初用的代码是为了教人理解 LayerNorm 的原理，所以写成这样：

```python
        mean = x.mean(dim=-1, keepdim=True)
        var = x.var(dim=-1, keepdim=True, unbiased=False)
        norm_x = (x - mean) / torch.sqrt(var + self.eps)
        return self.scale * norm_x + self.shift
```

还记得[前面](#layernorm)解释 LayerNorm 时我提到的吗？向量居中之后，里面的数已经是各元素和均值的差了，可以直接拿来算方差。所以上面的代码可以换个更高效的写法：

```python
        mean = x.mean(dim=-1, keepdim=True)
        recentered = x - mean
        var = (recentered ** 2).mean(dim=-1, keepdim=True)
        norm_x = recentered / torch.sqrt(var + self.eps)
        return self.scale * norm_x + self.shift
```

这样就不用把均值和各元素与均值的差算两遍了，希望能快点。

当然，也可能只是噪声，或者完全是别的原因 :-) [↩](#fnref-6)

<a id="fn-7"></a> **7.** 说到「我让大语言模型帮我检查了一遍」时，我本来想先加句「仅供参考」（FWIW），免得挨批。不过如今做这种事，我觉得不用了。 [↩](#fnref-7)

<a id="fn-8"></a> **8.** Zhu, J.、Chen, X.、He, K.、LeCun, Y. 和 Liu, Z.（2025），《不用归一化的 Transformer》，载《IEEE/CVF 计算机视觉与模式识别会议（CVPR）论文集》。 [↩](#fnref-8)

[« 玩玩低秩词表矩阵（还有意外收获，测试损失也降了？）](https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices)

### 引用这篇文章

这里是博客，想链接到这篇文章的话，尽管链吧 :-) 如果你在写学术性更强的东西，需要正式引用，下面这段 BibTeX 能让你省点事。

```bibtex

@misc{thomas2026oct-rmsnorm,
  author       = {Thomas, Giles},
  title        = {{RMSNorm}},
  year         = {2026},
  month        = oct,
  howpublished = {Blog post},
  url          = {https://www.gilesthomas.com/2026/10/rmsnorm},
}
            
```
