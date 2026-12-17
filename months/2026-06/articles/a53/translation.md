# 从头理解并实现 LLM 中的 KV 缓存

![用户头像](articles/a53/images/a53-001.jpg)

了解更多来自 Ahead of AI

Ahead of AI 专注于机器学习和 AI 研究，拥有超过 190,000 名研究人员和从业者订阅，他们希望在这个快速发展的领域保持领先。

超过 197,000 名订阅者

已有账户？登录

# 从头理解并实现 LLM 中的 KV 缓存

[

![Sebastian Raschka, PhD 的头像](articles/a53/images/a53-002.jpg)

](https://substack.com/@rasbt)

[Sebastian Raschka, PhD](https://substack.com/@rasbt)

2025 年 6 月 17 日

476

42

35

分享

KV 缓存是生产环境中 LLM 高效推理最关键的技术之一。KV 缓存是生产环境中实现计算高效 LLM 推理的重要组成部分。本文通过一个从头开始、人类可读的实现，从概念和代码两个层面解释其工作原理。

> 距离我上次分享解释 LLM 基础概念的技术教程已经有一段时间了。由于我目前正在从伤病中恢复，并正在撰写一篇更大型的 LLM 研究文章，我想我应该分享一篇关于某个主题的教程文章，这是几位读者向我提出的要求（因为它**没有**包含在我的《从零开始构建大语言模型》一书中）。

祝阅读愉快！

## **概述**

简而言之，KV 缓存存储了中间键（K）和值（V）的计算结果，以便在推理（训练后）期间重用，这能在生成文本时带来显著的加速。KV 缓存的缺点是它增加了代码的复杂性，增加了内存需求（这是最初我没有将其包含在书中的主要原因），并且不能在训练期间使用。然而，在生产环境中使用 LLM 时，推理速度的提升通常足以弥补代码复杂性和内存方面的权衡。

## **什么是 KV 缓存？**

想象一下 LLM 正在生成一些文本。具体来说，假设 LLM 被给予以下提示："Time"。正如你可能已经知道的，LLM 一次生成一个词（或 token），接下来的两个文本生成步骤可能如下图所示：

![](articles/a53/images/a53-003.png)

该图展示了 LLM 如何一次生成一个 token。从提示 "Time" 开始，模型生成下一个 token "flies"。在下一步中，整个序列 "Time flies" 被重新处理以生成 token "fast"。

请注意，生成的 LLM 文本输出中存在一些冗余，如下图所示：

![](articles/a53/images/a53-004.png)

该图突出了在每个生成步骤中 LLM 必须重新处理的重复上下文（"Time flies"）。由于 LLM 没有缓存中间键/值状态，每次生成新 token（例如 "fast"）时，它都会重新编码整个序列。

当我们实现 LLM 文本生成函数时，我们通常只使用每一步最后生成的 token。然而，上面的可视化从概念层面突出了主要低效之一。如果我们放大注意力机制本身，这种低效（或冗余）会变得更加明显。（如果你对注意力机制感到好奇，可以在我的《从零开始构建大语言模型》一书的第 3 章或我的文章《理解并编码 LLM 中的自注意力、多头注意力、因果注意力和交叉注意力》中阅读更多内容）。

[](https://magazine.sebastianraschka.com/p/understanding-and-coding-self-attention)

[

![理解并编码 LLM 中的自注意力、多头注意力、因果注意力和交叉注意力](articles/a53/images/a53-005.jpg)

](https://magazine.sebastianraschka.com/p/understanding-and-coding-self-attention)

[

#### 理解并编码 LLM 中的自注意力、多头注意力、因果注意力和交叉注意力

2024 年 1 月 14 日

](https://magazine.sebastianraschka.com/p/understanding-and-coding-self-attention)

[](https://magazine.sebastianraschka.com/p/understanding-and-coding-self-attention)[

阅读全文

](https://magazine.sebastianraschka.com/p/understanding-and-coding-self-attention)

下图展示了 LLM 核心注意力机制计算的一个片段。这里，输入 token（"Time" 和 "flies"）被编码为 3 维向量（实际上，这些向量要大得多，但这会使它们难以放入小图中）。矩阵 _W_ 是注意力机制的权重矩阵，将这些输入转换为键、值和查询向量。

下图展示了底层注意力分数计算的一个片段，其中突出显示了键和值向量：

![](articles/a53/images/a53-006.jpg)

此图展示了 LLM 在注意力计算过程中如何从 token 嵌入推导出键（`k`）和值（`v`）向量。每个输入 token（例如 "Time" 和 "flies"）都通过已学习的矩阵 `W_k` 和 `W_v` 进行投影，以获取其对应的键向量和值向量。

如前所述，LLM 一次生成一个词（或 token）。假设 LLM 生成了单词 "fast"，那么下一轮的提示词就变成了 "Time flies fast"。如下图所示：

![](articles/a53/images/a53-007.jpg)

此图展示了 LLM 在每个生成步骤中如何为之前见过的 token（"Time" 和 "flies"）重新计算键和值向量。当生成第三个 token（"fast"）时，模型会再次重新计算相同的 `k(1)/v(1)` 和 `k(2)/v(2)` 向量，而不是重复使用它们。这种重复计算突显了在自回归解码过程中不使用 KV 缓存（KV cache）的低效性。

通过对比前两张图可以看出，前两个 token 的键和值向量完全相同，在每一轮下一个 token 的文本生成中重新计算它们是一种浪费。

因此，KV 缓存的思想是实现一种缓存机制，存储之前生成的键和值向量以供重复使用，这有助于我们避免这些不必要的重新计算。

## **LLM 如何生成文本（不使用与使用 KV 缓存）**

在上一节我们了解了基本概念之后，让我们在查看具体代码实现之前，先深入一些细节。如果我们有一个针对 "Time flies fast" 的、_不使用_ KV 缓存的文本生成过程，可以将其想象如下：

![](articles/a53/images/a53-008.png)

注意其中的冗余：token "Time" 和 "flies" 在每一个新的生成步骤都被重新计算。KV 缓存通过存储和重复使用先前计算的键和值向量来解决这种低效问题：

1.  最初，模型计算并缓存输入 token 的键和值向量。
2.  对于每个新生成的 token，模型仅计算该特定 token 的键和值向量。
3.  从缓存中检索先前计算的向量，以避免冗余计算。

下表总结了计算和缓存的步骤及状态：

![](articles/a53/images/a53-009.png)

这样做的好处是：`"Time"` 被计算一次并重复使用了两次，`"flies"` 被计算一次并重复使用了一次。（为了简单起见，这是一个简短的文本示例，但应该很容易理解，文本越长，我们就能重复使用更多已计算的键和值，从而提升生成速度。）

下图并排展示了使用和不使用 KV 缓存在生成步骤 3 的情况。

![](articles/a53/images/a53-010.jpg)

比较使用和不使用 KV 缓存的文本生成。在上方面板（无缓存）中，每个 token 步骤都会重新计算键和值向量，导致冗余操作。在下方面板（有缓存）中，先前计算的键和值从 KV 缓存中检索，以避免重新计算，从而实现更快的生成。

因此，如果我们想在代码中实现 KV 缓存，所要做的就是像往常一样计算键和值，然后将它们存储起来，以便在下一轮中检索。下一节将通过一个具体的代码示例来说明这一点。

## **从头实现 KV 缓存**

实现 KV 缓存的方法有很多种，主要思想是我们在每个生成步骤中只计算新生成 token 的键张量和值张量。

我选择了一种简单且强调代码可读性的方法。我认为最直接的方式是浏览代码变更，了解其实现方式。

我在 GitHub 上分享了两个文件，它们是自包含的 Python 脚本，分别从头实现了不带和带 KV 缓存的 LLM：

1.  [gpt\_ch04.py](https://github.com/rasbt/LLMs-from-scratch/blob/main/ch04/03_kv-cache/gpt_ch04.py)：取自我的《从零开始构建大语言模型》一书第 3 章和第 4 章的自包含代码，用于实现 LLM 并运行简单的文本生成函数。
2.  [gpt\_with\_kv\_cache.py](https://github.com/rasbt/LLMs-from-scratch/blob/main/ch04/03_kv-cache/gpt_with_kv_cache.py)：与上述相同，但进行了必要的修改以实现 KV 缓存。

要通读与 KV 缓存相关的代码修改，你可以：

a. 打开 `gpt_with_kv_cache.py` 文件，查找标记新变更的 `# NEW` 部分：

![](articles/a53/images/a53-011.jpg)

b. 使用你选择的文件差异工具比较这两个代码文件，以查看变更：

![](articles/a53/images/a53-012.jpg)

此外，为了总结实现细节，以下小节提供了一个简短的讲解。

### **1\. 注册缓存缓冲区**

在 `MultiHeadAttention` 构造函数内部，我们添加了两个缓冲区 `cache_k` 和 `cache_v`，它们将跨步骤保存拼接后的键和值：

```
self.register_buffer("cache_k", None)
self.register_buffer("cache_v", None)
```

（如果你想了解更多关于缓冲区的信息，我制作了一个 YouTube 视频：[理解 PyTorch 缓冲区](https://youtu.be/PetlIokI9Ao)。）

### **2\. 使用 `use_cache` 标志的前向传播**

接下来，我们扩展 `MultiHeadAttention` 类的 `forward` 方法，使其接受一个 `use_cache` 参数：

```
def forward(self, x, use_cache=False):
    b, num_tokens, d_in = x.shape
​
    keys_new = self.W_key(x)  # Shape: (b, num_tokens, d_out)
    values_new = self.W_value(x)
    queries = self.W_query(x)
    #...
​
    if use_cache:
        if self.cache_k is None:
            self.cache_k, self.cache_v = keys_new, values_new
        else:
            self.cache_k = torch.cat([self.cache_k, keys_new], dim=1)
            self.cache_v = torch.cat([self.cache_v, values_new], dim=1)
        keys, values = self.cache_k, self.cache_v
    else:
        keys, values = keys_new, values_new
```

这里对键和值的存储与检索实现了 KV 缓存的核心思想。

**存储**

具体来说，在通过 `if self.cache_k is None: ...` 初始化缓存之后，我们分别通过 `self.cache_k = torch.cat(...)` 和 `self.cache_v = torch.cat(...)` 将新生成的键和值添加到缓存中。

**检索**

然后，`keys, values = self.cache_k, self.cache_v` 从缓存中检索存储的值和键。

基本就是这样：KV 缓存的核心存储与检索机制。接下来的第 3 节和第 4 节只处理一些次要的实现细节。

### **3\. 清除缓存**

在生成文本时，我们必须记住在两次独立的文本生成调用之间重置键和值缓冲区。否则，新提示的查询会关注到前一个序列留下的过期键，这会导致模型依赖无关的上下文并产生不连贯的输出。为了防止这种情况，我们在 `MultiHeadAttention` 类中添加一个 `reset_kv_cache` 方法，以便稍后在文本生成调用之间使用：

```
def reset_cache(self):
    self.cache_k, self.cache_v = None, None
```

### **4\. 在整个模型中传播 `use_cache`**

在完成对 `MultiHeadAttention` 类的修改后，我们现在修改 `GPTModel` 类。首先，我们为指令添加一个用于跟踪 token 索引的位置：

```
self.current_pos = 0
```

这是一个简单的计数器，用于记录模型在增量生成会话期间已经缓存了多少个 token。

然后，我们将单行块调用替换为一个显式循环，通过每个 transformer 块传递 `use_cache`：

```
def forward(self, in_idx, use_cache=False):
    # ...

    if use_cache:
        pos_ids = torch.arange(
            self.current_pos, self.current_pos + seq_len,
            device=in_idx.device, dtype=torch.long
        )
        self.current_pos += seq_len
    else:
        pos_ids = torch.arange(
            0, seq_len, device=in_idx.device, dtype=torch.long
        )

    pos_embeds = self.pos_emb(pos_ids).unsqueeze(0)
    x = tok_embeds + pos_embeds
    # ...
    for blk in self.trf_blocks:
        x = blk(x, use_cache=use_cache)
```

如果我们将 `use_cache` 设置为 `True`，上述过程会从 `self.current_pos` 开始，计数 `seq_len` 步。然后，增加计数器，以便下一次解码调用从我们停止的地方继续。

`self.current_pos` 跟踪的原因是，新的查询必须直接跟在已存储的键和值之后。如果不使用计数器，每一步都会从位置 0 重新开始，因此模型会将新 token 视为与之前的 token 重叠。（或者，我们也可以通过 `offset = block.att.cache_k.shape[1]` 来跟踪。）

上述更改还需要对 `TransformerBlock` 类进行小幅修改，以接受 `use_cache` 参数：

```
def forward(self, x, use_cache=False):
    # ...
    self.att(x, use_cache=use_cache)
```

最后，我们为 `GPTModel` 添加一个模型级别的重置方法，以便一次性清除所有块的缓存，方便我们使用：

```
def reset_kv_cache(self):
    for blk in self.trf_blocks:
        blk.att.reset_cache()
    self.current_pos = 0
```

### **5\. 在生成中使用缓存**

在完成对 `GPTModel`、`TransformerBlock` 和 `MultiHeadAttention` 的修改后，最后，以下是在一个简单的文本生成函数中使用 KV 缓存的方法：

```
def generate_text_simple_cached(
        model, idx, max_new_tokens, use_cache=True
    ):
    model.eval()
​
    ctx_len = model.pos_emb.num_embeddings  # max sup. len., e.g. 1024
    if use_cache:
        # Init cache with full prompt
        model.reset_kv_cache()
        with torch.no_grad():
            logits = model(idx[:, -ctx_len:], use_cache=True)
​
        for _ in range(max_new_tokens):
            # a) pick the token with the highest log-probability
            next_idx = logits[:, -1].argmax(dim=-1, keepdim=True)
            # b) append it to the running sequence
            idx = torch.cat([idx, next_idx], dim=1)
            # c) feed model only the new token
            with torch.no_grad():
                logits = model(next_idx, use_cache=True)
    else:
        for _ in range(max_new_tokens):
            with torch.no_grad():
                logits = model(idx[:, -ctx_len:], use_cache=False)
            next_idx = logits[:, -1].argmax(dim=-1, keepdim=True)
            idx = torch.cat([idx, next_idx], dim=1)
​
    return idx
```

请注意，在 c) 步骤中，我们只通过 `logits = model(next_idx, use_cache=True)` 向模型输入新 token。如果没有缓存，我们会通过 `logits = model(idx[:, -ctx_len:], use_cache=False)` 向模型输入整个输入，因为它没有存储的键和值可以重用。

## **一个简单的性能比较**

在概念层面介绍了 KV 缓存之后，最大的问题是它在实践中，在一个小例子上的实际表现如何。为了尝试这个实现，我们可以将上述两个代码文件作为 Python 脚本运行，这将运行一个小的 124 M 参数 LLM 来生成 200 个新 token（给定一个 4 token 的提示 "Hello, I am" 作为起始）：

```
pip install -r https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/refs/heads/main/requirements.txt
​
python gpt_ch04.py
​
python gpt_with_kv_cache.py
```

在配备 M4 芯片（CPU）的 Mac Mini 上，结果如下：

![](articles/a53/images/a53-013.png)

因此，我们可以看到，对于一个小的 124 M 参数模型和短的 200 token 序列长度，我们已经获得了约 5 倍的加速。（请注意，此实现针对代码可读性进行了优化，并未针对 CUDA 或 MPS 运行时速度进行优化，这需要预先分配张量，而不是重新实例化和拼接它们。）

**注意：** 模型在两种情况下都会生成 "乱码"，即看起来像这样的文本：

> 输出文本：Hello, I am Featureiman Byeswickattribute argue logger Normandy Compton analogous bore ITVEGIN ministriesysics Kle functional recountrictionchangingVirgin embarrassedgl ...

这是因为我们还没有训练模型。下一章将训练模型，你可以在训练后的模型上使用 KV 缓存（然而，KV 缓存仅用于推理）来生成连贯的文本。在这里，我们使用未训练的模型来保持代码简单。

更重要的是，`gpt_ch04.py` 和 `gpt_with_kv_cache.py` 两种实现生成的文本完全相同。这告诉我们 KV 缓存的实现是正确的——很容易出现索引错误，导致结果不一致。

感谢阅读 Ahead of AI！免费订阅以接收新文章并支持我的工作。

## **KV 缓存的优点和缺点**

随着序列长度的增加，KV 缓存的优点和缺点在以下方面变得更加明显：

-   \[好\] **计算效率提升**：如果不使用缓存，在步骤 _t_ 的注意力机制必须将新查询与 _t_ 个之前的键进行比较，因此累积工作量呈二次方增长，即 O(n²)。使用缓存后，每个键和值只计算一次并重复使用，将每步复杂度降低为线性，即 O(n)。

-   \[坏\] **内存使用线性增长**：每个新 token 都会追加到 KV 缓存中。对于长序列和更大的 LLM，累积的 KV 缓存会不断增大，可能消耗大量甚至不可接受的（GPU）内存。作为一种变通方案，我们可以截断 KV 缓存，但这会增加更多复杂性（不过，在部署 LLM 时，这很可能是值得的）。

## **优化 KV 缓存实现**

虽然上面我对 KV 缓存的概念性实现有助于清晰理解，并且主要面向代码可读性和教育目的，但在实际场景中部署（尤其是使用更大模型和更长序列长度时）需要更仔细的优化。

### **扩展缓存时的常见陷阱**

-   **内存碎片化和重复分配**：如前所示，通过 `torch.cat` 持续拼接张量会导致频繁的内存分配和重新分配，造成性能瓶颈。

-   **内存使用线性增长**：如果没有妥善处理，KV 缓存的大小对于非常长的序列会变得不切实际。

#### **技巧 1：预分配内存**

与其重复拼接张量，我们可以根据预期的最大序列长度预分配一个足够大的张量。这能确保内存使用一致并减少开销。在伪代码中，这看起来如下：

```
# Example pre-allocation for keys and values
max_seq_len = 1024  # maximum expected sequence length
cache_k = torch.zeros(
    (batch_size, num_heads, max_seq_len, head_dim), device=device
)
cache_v = torch.zeros(
    (batch_size, num_heads, max_seq_len, head_dim), device=device
)
```

在推理过程中，我们可以直接写入这些预分配张量的切片中。

#### **技巧 2：通过滑动窗口截断缓存**

为了避免 GPU 内存爆炸，我们可以实现一种带有动态截断的滑动窗口方法。通过滑动窗口，我们只在缓存中保留最近的 `window_size` 个 token：

```
# Sliding window cache implementation
window_size = 512
cache_k = cache_k[:, :, -window_size:, :]
cache_v = cache_v[:, :, -window_size:, :]
```

#### **实践中的优化**

你可以在 [gpt\_with\_kv\_cache\_optimized.py](https://github.com/rasbt/LLMs-from-scratch/blob/main/ch04/03_kv-cache/gpt_with_kv_cache_optimized.py) 文件中找到这些优化。

在配备 M4 芯片的 Mac Mini（CPU）上，生成 200 个 token，窗口大小等于 LLM 的上下文长度（以保证结果相同，从而进行公平比较），代码运行时间对比如下：

![](articles/a53/images/a53-014.png)

不幸的是，在 CUDA 设备上速度优势消失了，因为这是一个小模型，设备传输和通信开销超过了 KV 缓存带来的收益。

## **结论**

虽然缓存引入了额外的复杂性和内存考量，但效率上的显著提升通常能抵消这些权衡，尤其是在生产环境中。

请记住，虽然我在这里优先考虑了代码清晰度和可读性而非效率，但关键点在于实际实现通常需要深思熟虑的优化，例如预分配内存或应用滑动窗口缓存来有效管理内存增长。从这个意义上说，我希望这篇文章能提供有价值的信息。

欢迎尝试这些技术，祝你编码愉快！

## **额外内容：Qwen3 和 Llama 3 中的 KV 缓存**

在将 KV 缓存添加到我从零实现的 Qwen3（0.6 B）和 Llama 3（1 B）后，我进行了额外实验，比较了有无 KV 缓存时的模型运行时间。请注意，我选择了上面提到的 `torch.cat` 方法，而不是《优化 KV 缓存实现》部分中描述的预分配 KV 缓存张量方法。由于 Llama 3 和 Qwen3 支持非常大的上下文大小（分别为 131k 和 41k 个 token），预分配的张量会消耗约 8 GB 的额外内存，这相当昂贵。

此外，因为我使用了更节省内存的 `torch.cat` 方法来动态创建张量，所以将 KV 缓存移到了模型外部，以便使用 `torch.compile` 编译模型，从而提升计算效率。

相关代码可在此处找到：

-   [qwen3.py](https://github.com/rasbt/LLMs-from-scratch/blob/main/pkg/llms_from_scratch/qwen3.py) | [README](https://github.com/rasbt/LLMs-from-scratch/tree/main/ch05/11_qwen3)

-   [llama3.py](https://github.com/rasbt/LLMs-from-scratch/blob/main/pkg/llms_from_scratch/llama3.py) | [README](https://github.com/rasbt/LLMs-from-scratch/tree/main/ch05/07_gpt_to_llama)

性能表现如下所示。

![](articles/a53/images/a53-015.png)

![](articles/a53/images/a53-016.png)

正如我们所见，在 CPU 上，KV 缓存带来了最显著的加速。而编译进一步提升了性能。然而，在 GPU 上，最佳性能可以通过常规的编译模型实现，这很可能是因为我们没有在 GPU 上预分配张量，并且模型相对较小。

* * *

_这本杂志是我个人的热情项目。如果您想支持我作为独立研究员的工作，请考虑购买我的书《从零开始构建大语言模型》（[Build a Large Language Model (From Scratch)](https://amzn.to/4fqvn0D)），或订阅[付费版本](https://magazine.sebastianraschka.com/subscribe)。_

![](articles/a53/images/a53-017.jpg)

《从零开始构建大语言模型》现已[在亚马逊上架](https://amzn.to/4fqvn0D)

_如果您读过这本书，并且有几分钟空闲，我将非常感谢您能写一篇[简短的书评](https://www.amazon.com/Build-Large-Language-Model-Scratch/dp/1633437167)。这对我们作者帮助很大！_

**您的支持意义重大！感谢您！**

* * *

#### 订阅 Ahead of AI

作者：Sebastian Raschka · 数千名付费订阅者

Ahead of AI 专注于机器学习和 AI 研究，拥有超过 190,000 名研究人员和从业者读者，他们希望在这个快速发展的领域中保持领先。

订阅即表示您同意 Substack 的[使用条款](https://substack.com/tos)，并确认其[信息收集声明](https://substack.com/ccpa#personal-data-collected)和[隐私政策](https://substack.com/privacy)。

[

![Max 的头像](articles/a53/images/a53-018.png)

](https://substack.com/profile/270775591-max)[

![Jayanth Raj G 的头像](articles/a53/images/a53-019.png)

](https://substack.com/profile/271986759-jayanth-raj-g)[

![Emmanuel Maminta 的头像](articles/a53/images/a53-020.jpg)

](https://substack.com/profile/174228865-emmanuel-maminta)[

![shekar ramachandran 的头像](articles/a53/images/a53-021.jpg)

](https://substack.com/profile/125278079-shekar-ramachandran)[

![Kurukshetran 的头像](articles/a53/images/a53-022.png)

](https://substack.com/profile/771846-kurukshetran)

476 个赞∙

[35 次转发](https://substack.com/note/p-166106178/restacks?utm_source=substack&utm_content=facepile-restacks)

476

42

35

分享
