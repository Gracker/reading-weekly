# 系统程序员视角下的 LLM 推理指南

警告致谢

首先感谢我的博士赞助方：[InfluxData](https://influxdata.com/)、[Bauplan](https://www.bauplanlabs.com/)、[SpiralDB](https://spiraldb.com/)，以及威斯康星州和联邦政府的纳税人。

LLM 已经变得如此重要，以至于我（可能你也是）想要更好地理解它们，而学习的最佳方式就是亲手构建一个。

在这篇博客中，我将从系统程序员的角度，分享我对 LLM 推理的理解。

我选择了模型 [`Qwen3.6-35B-A3B-UD-Q4_K_M.gguf`](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF)，这样它能在大多数机器上运行，同时又足够复杂，可以算作一个“现代 LLM”[1](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fn1)。本文只支持这一个模型。到文章结束时，我们将能在纯 CPU 机器上实现 100 tokens/s 的预填充速度和 15 tokens/s 的解码速度，这已经相当不错了。

1 该模型于 [2026 年 4 月发布](https://www.marktechpost.com/2026/04/16/qwen-team-open-sources-qwen3-6-35b-a3b-a-sparse-moe-vision-language-model-with-3b-active-parameters-and-agentic-coding-capabilities/)。

本文涵盖了本地 LLM 推理引擎的大部分重要部分：

1.  LLM 架构
2.  量化
3.  快速矩阵乘法
4.  KV 缓存

但不包括：

1.  GPU 加速，这是一个纯 CPU 推理引擎。我可能会在后续文章中介绍 GPU。
2.  没有 MTP（推测解码），因为我们还没有用到 GPU。
3.  不涉及 {厂商特定 | 闭源} 的内容，例如 CUDA。

## 如何解读模型名称？Qwen3.6-35B-A3B-UD-Q4\_K\_M.gguf

**Qwen**（发音为 /kwɛn/，类似“when”但带“kw”音）是模型系列名称；它来自阿里巴巴，一家在技术界不算特别知名的中国公司。

**3.6** 是版本号；之前的版本是 3.5 和 3，所以这个系列已经存在一段时间了。

**35B** 是模型大小。35 **B**illion 是参数量；如果每个参数是 8 位（fp8 或 int8），模型大约为 35 GB。

**A3B** 表示模型生成一个 token 时**激活** **3** **B**illion 个参数。这也意味着该模型是一个 MoE（混合专家）模型——不同于密集模型，后者每个 token 都会激活所有参数。

**UD-Q4\_K\_M** 表示模型被**量化**到 **4** 位（Q4），而 `K_M` 是量化方案（量化模型有[多种方式](https://github.com/ggml-org/llama.cpp/wiki/Tensor-Encoding-Schemes)）。`UD` 代表 [Unsloth 动态量化](https://unsloth.ai/docs/basics/unsloth-dynamic-2.0-ggufs)；Unsloth 是一家生产这些量化变体的公司。

**gguf** 是模型文件格式。与 [`safetensors`](https://huggingface.co/docs/safetensors/index) 不同，[`gguf`](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md) 是一种自包含格式：一个文件就包含了运行模型所需的一切。实际上，它只是元数据加上模型权重。

## 文件内部有什么？

文件格式相当简单（这是有意为之）：一些描述模型的元数据，后面跟着成对的张量信息和张量数据，如[图 1](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fig-gguf-layout) 所示。

![](articles/a49/images/a49-001.png)

图 1：GGUF 文件布局



张量信息存储在文件开头，通过 `offset` 和 `len` 字段指向实际的张量数据：

```
struct TensorInfo {
    name: String, // e.g., `blk.3.attn_norm_weight`
    shape: Vec<u64>,
    dtype: u32,
    offset: u64,
    len: u64,
}
```

注意 `dtype` 是每个张量独立的字段，这意味着同一个文件中的两个张量可能使用不同的数据类型（即不同的量化方案）。这让我们可以用更多位来存储重要张量（例如嵌入权重）以获得更高精度，同时更激进地量化其余部分。你可能已经猜到，逐张量量化是一门精细的艺术。

进一步查看量化方案会发现，模型有 6 种不同类型的张量，超过一半的字节被量化为 Q4\_K：

```
  BF16      2 tensors         1.00 MB
  F32     368 tensors        99.78 MB
  Q4_K     82 tensors     11808.00 MB
  Q5_K     38 tensors      6688.00 MB
  Q6_K      4 tensors      1027.85 MB
  Q8_0    259 tensors      1978.38 MB
  ------ ---- ---------    ----------
  total   753 tensors     21603.01 MB
```

元数据还编码了模型架构：层数、模型系列等。

## 模型架构

该模型属于 [Qwen3-Next 系列](https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct)；关于架构谱系的背景信息，请参阅 [Sebastian Raschka 的“大型 LLM 架构对比”](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison)。

[图 2](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fig-model-arch) 是该架构及其权重分布的简化视图。对于每个输入 token，模型首先将其转换为嵌入向量（该模型维度为 2048），然后通过若干计算层处理，最终产生输出。

Qwen3.6 并非典型的 Transformer 架构：它以 [3:1 的比例](https://vllm.ai/blog/2025-09-11-qwen3-next)混合了所谓的 `DeltaNet` 层与传统的 `Attention` 层。我们稍后会详细讨论；高层次的理解是，Attention 的每 token 状态（KV 缓存）随序列长度线性增长，其计算量是二次的，而 DeltaNet 的状态大小是固定的——这有助于模型扩展到更长的上下文。

所有 Qwen3.6 系列模型都共享此架构；该系列中更大的模型通过增加更多层并使用更宽的隐藏维度来扩展（例如，Qwen3-Next-80B 变体有 48 层和 2048 的隐藏维度）。[2](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fn2)

2 Qwen3.6-35B-A3B 有 40 层，组织为 10 个重复的 (3 个 DeltaNet + 1 个 Attention) 块，因此有 30 个 DeltaNet 层和 10 个 Attention 层。参见 [apxml 规范页面](https://apxml.com/models/qwen36-35b-a3b)。

![](articles/a49/images/a49-002.png)

图 2：Qwen3.6-35B-A3B 模型架构及其权重分布



下表显示了更详细的权重分布：

```
  Group                            Params         Stored    Share
-----------------------------------------------------------------
  Token embedding                508.56 M     515.31 MiB    2.44%
  DeltaNet layers                  1.01 B       1.01 GiB    4.92%
  Attention layers               272.66 M     276.35 MiB    1.31%
  MoE blocks                      32.36 B      18.43 GiB   89.44%
  Final output                   508.56 M     397.86 MiB    1.89%
-----------------------------------------------------------------
  Reported total                  34.66 B      20.60 GiB  100.00%
```

MoE 块占主导地位：它们占模型大小的 89.4%，每个 MoE 块大约为 469 MB。然而，每个 MoE 块仅激活其参数的 1/32（每个 token 激活 256 个专家中的 8 个），而其他组件则为每个 token 激活。因此，每个 token 激活大约 0.508B + 1.01B + 273M + **32.36B / 32** + 0.508B ≈ 3.3B 个参数，这四舍五入为“A3B”中的“3B”。[3](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fn3)

3 官方“3B 激活”数字的计算方式略有不同——参见 [Qwen3.6 模型卡](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)。大致数量级相同。

LLM 推理有两个阶段：预填充（prefill）和解码（decode）。预填充在单次前向传递中处理输入提示（可能包含数千个 token），并填充每层状态（KV 缓存、DeltaNet 状态）。它通常是计算密集型的。解码逐个生成 token，每一步都必须将完整的权重矩阵再次流经 FPU，因此它通常是内存密集型的。我们稍后会再讨论这个区别。

## Token <–> 字符串

Token 是字符串的一种 LLM 特定表示。它与 ASCII 或 Unicode 等其他表示形式没有根本区别，在 ASCII 中 `42` 表示 `*`，在 Unicode 中 `U+1F3D4` 表示 `🏔`。

首先要查看的是词汇表，它作为字符串列表存储在 `tokenizer.ggml.tokens` 元数据字段中。该模型的前 8 个 token 是：\[`!`, `\`, `#`, `$`, `%`, `&`, `'`, `(`\]。因此 token id 0 指向 `!`，id 7 指向 `(`，依此类推。

请注意，不同模型可能有不同的词汇表。较小的词汇表意味着表示相同字符串需要更多的 token。现代 LLM 倾向于拥有更大的词汇表——该模型有 151,936 个词汇 token，超过了 `u16::MAX` (65,535)，因此 token 索引必须是 `u32`。[4](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fn4)

4 Anthropic 在 Opus 4.7 中更改了它们的 tokenizer，在相同的文本输入上会产生 [1.46 倍的 token 数](https://simonwillison.net/2026/Apr/20/claude-token-counts/)——在相同的每 token 费率下，相当于隐藏的 ~46% 价格上涨。

#### 从 token 到字符串

Token 到字符串很简单：在词汇表中查找每个 token 并连接字符串。

一个需要注意的地方是流式输出：单个 token 可能只代表部分 UTF-8 序列，因此解码器需要缓冲字节，直到可以发出完整的码点。这在非 ASCII 脚本和表情符号中尤其常见。

#### 从字符串到 token

字符串到 token 更复杂，但概念上类似于基于字典的压缩。我们从输入字符串中的每个字节都有一个单 token 表示这一属性开始——这是设计使然——这保证了任何输入都是可表示的。

然后我们应用[字节对编码（BPE）](https://en.wikipedia.org/wiki/Byte_pair_encoding)合并规则；目标是贪婪地将相邻 token 合并为词汇表支持的最长序列，从而减少总 token 数。

实际上，还有更多细节需要考虑

1.  **预分词化。** 预分词器首先将输入拆分为更小的块（沿空白、标点、数字等），以便下游的 BPE 合并不会跨越我们希望保持分离的边界——例如，跨越两个汉字的单个 token。
2.  **BPE 合并。** 然后我们对相邻 token 运行 BPE 合并。这相对昂贵，但会显著减少总 token 数。
3.  **聊天模板。** 像 `<|im_start|>`、`<|im_end|>` 等特殊 token 在对话中界定角色；模型使用这些来识别轮次结构。

粗略地说，LLM 是一个函数：

```
fn inference(input: Vec<u32>) -> u32
```

## 张量的生命周期

一旦我们有了输入 token，下一步就是预测下一个 token。

涉及大量算法和数学，但老实说，你不需要了解大部分内容——你可以把推理看作一串矩阵乘法。了解 RoPE、QKV、softmax、RMSNorm 等是做什么的，聊起来很酷，但从系统程序员的角度来看，这并不重要。

重要的是**张量的形状**，因为它决定了计算和内存需求。

![](articles/a49/images/a49-003.png)

图 3：张量的生命周期——仅关注形状。蓝色箭头表示矩阵乘法，灰色箭头表示其他所有操作。



[图 3](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fig-tensor-life) 展示了张量的生命周期；蓝色箭头是矩阵乘法，灰色箭头是归一化和 softmax 等辅助数学运算。

首先要关注的是嵌入表，它是一个形状为 `[vocabulary_size, embedding_dim]` 的二维张量，本例中为 `[151936, 2048]`。将 token 转换为嵌入是一个简单的查找：切出一行，得到一个 `[1, 2048]` 的张量。这个 `[1, 2048]` 通常称为激活张量，它既是每个后续层的输入，也是输出。

最后的输出投影将 `[1, 2048]` 的激活张量转换为 `[1, 151936]` 的张量，为词汇表中的每个 token 分配一个 logit。我们可以选择 logit 最高的 token 作为下一个 token，或者使用 top-k / top-p / temperature 采样等采样算法来获得多样性。

其余模块——注意力、DeltaNet 和 MoE 模块——都以 `[1, 2048]` 作为输入，并产生 `[1, 2048]` 作为输出；内部每个模块都是一串矩阵乘法，并辅以归一化和 softmax 等数学运算。

以上描述的是单个 token（解码情况）；预填充是相同的，只是激活张量是 `[n, 2048]` 而不是 `[1, 2048]`。数学运算不变。

## 读取第一个张量

在理想情况下，每个张量都是一个简单的 f32 张量，矩阵乘法简单且优化良好。

但 f32 代价太高：对于我们的 35B 模型，全部使用 f32 需要 35B × 4 = 140 GB 内存。此外，对于实际的 LLM 推理来说，f32 是大材小用——我们可以降到 8 位，精度几乎没有损失，甚至 4 位也能保留大部分信息。[5](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fn5)

5 Q4\_K\_M 通常[保留约 92% 的原始 FP16 模型质量](https://vucense.com/dev-corner/gguf-quantization-explained-q4-k-m-vs-q8-0-vs-f16-2026/)，字节数约为原来的 25%；Q8\_0 “基本无损”，困惑度漂移约 0.01。

每个权重使用更少的比特不仅减少了内存占用，而且通常使计算_更快_，尤其是在 GEMV 中，内存带宽是瓶颈——加载的数据越少，关键路径就越短。

不利的一面是，矩阵乘法本身变得更复杂，尤其是当文件中包含多种量化方案时。我们稍后会回到这一点。

如前所述，该模型有六种张量类型；这里我们只讨论两种有代表性的：`Q8_0` 和 `Q4_K`。

### Q8\_0 块

[图 4](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fig-q8-0) 展示了一个 `Q8_0` 块。它是最简单的量化方案：取一个 fp32 值，除以一个缩放因子，然后四舍五入到最近的整数。反量化是相反的过程——将量化后的值乘以缩放因子。缩放因子选择为 `max(|w|) / 127`，因此量化后的值落在 `[-127, 127]` 范围内。每个块包含 32 个权重加上一个 fp16 缩放因子，打包成 2 + 32 = 34 字节（[来源：llama.cpp `block_q8_0` 定义](https://github.com/ggml-org/llama.cpp/wiki/Tensor-Encoding-Schemes)）。

![](articles/a49/images/a49-004.png)

图 4：一个 `Q8_0` 块：32 个权重存储在 34 字节中（8.5 比特/权重）。



### Q4\_K 块

`Q4_0` 类似于 `Q8_0`，只是它每个权重使用 4 比特；事实上 `Q4_0` 也被广泛使用。但它有两个问题。

第一个问题是它假设权重围绕 0 对称分布，但情况并非总是如此。例如，如果一个块中的所有权重都是正数，而我们仍然使用有符号的 `int4` 表示，就会浪费一半的可表示范围。为了解决这个问题，我们将权重减去其最小值，这样偏移后的权重都是非负的，并使用无符号整数来表示它们。

但现在每个块需要存储_两个_ fp16 值——缩放因子和最小值。如果只有 32 个权重共享这两个参数，开销会很大；如果更多权重共享它们，单个异常值可能会主导缩放因子，导致量化不平衡。

[图 5](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fig-q4-k) 展示了 `Q4_K` 背后的核心思想：每组 32 个权重（一个子块）拥有自己的缩放因子和最小值，而一个 256 权重的超级块将这些子块的缩放因子和最小值重新量化为每个 6 位（8 对打包成 12 字节），超级块存储一对 fp16 值（`d` 和 `dmin`）用于解码它们。具体布局请参见 [llama.cpp 张量编码维基](https://github.com/ggml-org/llama.cpp/wiki/Tensor-Encoding-Schemes)。

![](articles/a49/images/a49-005.png)

图 5：一个 `Q4_K` 超级块：256 个权重存储在 144 字节中（4.5 位/权重）。



### fp32 vs fp16 vs bf16 vs fp8？

现在是讨论 fp16[6](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fn6) 和 bf16 的好时机。

6 fp16 有时被称为 f16。

如[图 6](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fig-float-formats) 所示，它们其实很简单：每个浮点数都由三部分组成——符号位、指数和尾数。指数控制可表示数值的范围；尾数控制精度。

`bf16` 和 `fp16` 是将 `fp32` 一分为二的两种不同方式：`bf16` 保留了 8 位指数（因此与 fp32 范围相同，但损失了尾数精度），而 `fp16` 将指数缩减为 5 位（范围更小，但尾数位更多）。类似地，`fp8 E5M2` 保留了 5 位指数，而 `fp8 E4M3` 则用一个指数位换取了更高的精度。

![](articles/a49/images/a49-006.png)

图 6：浮点格式：只是组合符号、指数和尾数的不同配方。



当你需要更高精度时，使用 `fp16`，例如在我们的 `Q4_K` 中每个超级块的缩放因子；当你希望匹配 fp32 的范围且不用担心溢出时，使用 `bf16`——这就是它在 LLM 训练中流行的原因。

`bf16` 有一个特别之处：[在 `bf16` 和 `fp32` 之间转换几乎微不足道](https://en.wikipedia.org/wiki/Bfloat16_floating-point_format)。bf16 → fp32 是左移 16 位（低位尾数位补零）；fp32 → bf16 是右移 16 位（截断或舍入到最近的低 16 位）。

### 如何组织代码？

正如我们讨论过的，我们并不关心这里精确的数学运算，但我们确实关心矩阵的形状——最好将我们关心的信息直接编码到类型系统中。

因此，不要像下面这样写代码，这很像 Python 并且让我感到不安：它不清楚张量的形状，也不清楚它们的量化方案和形状是否匹配。

```
fn matmul(x: Tensor, w: Tensor) -> Tensor
```

这是我喜欢的接口：

```
fn matmul<const IN: usize, const OUT: usize, N>(
      x: &Act<Self, N, IN>,
      w: &QWeight<Self, IN, OUT>,
) -> Act<Self, N, OUT>
```

每个张量都通过其形状和量化方案进行了强类型化。如果两个张量的形状不匹配，代码甚至无法编译！

我们可以类似地将形状编码到我们的层和模型定义中：

```
pub struct GatedAttentionBlock<B: Backend> {
    k_weight: QWeight<B, D_MODEL, KV_DIM>,
    v_weight: QWeight<B, D_MODEL, KV_DIM>,
    ...
    q_norm_gamma: Dense<B, 1, HEAD_DIM>,
    k_norm_gamma: Dense<B, 1, HEAD_DIM>,
}
```

代码的其余部分遵循相同的理念：将我们关心的约束直接编码到类型系统中！

## 矩阵乘法

现在到了关键问题：矩阵乘法。

在评判任何方法之前，让我们先建立一个关于预期性能的心智模型。对于两个矩阵 `[a, b]` 和 `[b, c]`，不难看出：

```
Optimal compute: 2 * a * b * c = 2abc FLOPs
Optimal memory: ab + bc + ac
```

我们必须读取两个输入各一次，写入输出一次，并为 `a*c` 个输出条目中的每一个执行 `b` 次乘加运算。除此之外的任何操作都是开销。

注意：形状为 `[1, 2048]` 的矩阵乘法（解码场景）通常被称为“GEM**V**”（通用矩阵-向量乘法），而形状为 `[n, 2048]` 的乘法（预填充场景）则是“GEM**M**”（通用矩阵-矩阵乘法）。数学运算相同，但实现完全不同，因为形状很重要。GEMV 是内存受限的：每个权重从 RAM 加载，与一个激活值相乘，并且不再重用——权重矩阵逐行流式传输。GEMM 通常是计算受限的：现在每个权重在 `n` 个激活列上被重用。一旦 `n` 足够大，以至于我们可以将一个权重块保留在寄存器/L1 中，并使其遍历多个输出列，算术强度就会超过机器的计算带宽比，FPU 成为瓶颈。

### 朴素的反量化再乘法效果不佳

最简单的方法是将两边都反量化为 fp32，运行经典的 GEMM，然后将结果量化回去。这可行，但它浪费了我们从量化中获得的大部分好处。每个 0.5 字节的 `Q4_K` 权重在开始乘法之前就膨胀为 4 字节的 fp32 流量——这是我们辛苦压缩的内存量的 8 倍。除此之外，我们还要为反量化本身支付 `~2 * (ab + bc)` 的额外 FLOPs。

对于 GEMV 来说，这是灾难性的，因为 GEMV 是内存受限的。如果我们将权重扩展为 fp32，我们就回到了量化之前的起点。因此，我们希望直接在量化后的权重上进行乘法，而无需在中间实例化 fp32。

### 选择激活值格式

权重在文件中已预量化，但激活张量（解码时为 `[1, 2048]`，预填充时为 `[n, 2048]`）在运行时计算，因此我们可以选择其格式。

`bf16` 是层间自然的载体：与 fp32 范围相同，大小减半，且 softmax/norm 对其友好。但它并不是矩阵乘法内部的正确格式，因为没有 CPU 支持原生的 `bf16 × q4` 乘法器。

我们在 [AVX-VNNI (`VPDPBUSD`)](https://en.wikichip.org/wiki/x86/avx512_vnni) 和 ARM（[`USDOT`，通过 `i8mm` 可用](https://developer.arm.com/architectures/instruction-sets/intrinsics/vusdotq_s32)）上实际拥有的指令是整数点积：`u8 × i8 → i32`，将 4 个字节乘积累加到每个 32 位通道中。在 AVX-512 VNNI 上，单个 `VPDPBUSD` 在每个 512 位寄存器中产生 16 个 `i32` 通道；在 AVX-VNNI（256 位）上产生 8 个通道；在带有 `USDOT` 的 Neon 上，每个 128 位寄存器产生 4 个通道。因此，在矩阵乘法内部，我们希望两个操作数都是 8 位整数：

-   `Q4_K` 权重是 4 位无符号整数；将每个半字节解包为 `u8` 基本上是免费的。
-   激活需要是 `i8`，因此我们将 bf16 量化为 `Q8_K`。其 256 权重的超级块与 `Q4_K` 完全对齐，并且 `Q8_K` 还缓存了每个子块的激活和，正如我们稍后将看到的，这正是我们所需要的。

### 巧妙之处

现在我们可以将问题缩小为：**我们有一个 `Q4_K` 的 32 权重子块和匹配的 `Q8_K` 子块。如何高效地计算它们的点积？**

对于 `Q4_K`，每个反量化后的权重为 wl\=ql⋅sl−ml，其中 ql 是 `u8`（范围 0–15），sl 和 ml 是从 6 位打包值以及超级块的 fp16 `d` 和 `dmin` 重建的 fp32 子块尺度和最小值。对于 `Q8_K`，每个激活为 wr\=qr⋅sr——Q8_K 是对称的，因此没有最小值项。

子块上的点积展开为：

∑i\=031wl\[i\]⋅wr\[i\]\=sl⋅sr⋅∑iql\[i\]⋅qr\[i\]⏟u8 × i8 整数点积−ml⋅sr⋅∑iqr\[i\]⏟i8 和，由 Q8_K 预计算

两个整数归约，然后在 fp32 中进行两次乘加。昂贵的部分——32 项点积——从未离开整数领域，这正是 SIMD 指令所擅长的。第二项 ∑qr 在量化激活时已经缓存在 `Q8_K` 块内部（[`bsums` 字段](https://deepwiki.com/ggml-org/llama.cpp/6.3-quantization-techniques)），因此它只是一个加载操作，而不是运行时归约。这就是 `Q8_K` 存在的全部原因。

### 整合起来

你不需要理解这里的每一个细节。关键思想是，存在一个存储现实——权重被量化以节省内存——以及一个计算现实——硬件只能对特定形状执行特定操作。

上述所有内容的目标是实现一种微妙的平衡：对双方都稍作调整，选择一个好的指令，并对格式进行一些调整。

![](articles/a49/images/a49-007.png)

图 7：高效矩阵乘法的关键：选择一个快速的指令，然后调整操作数格式以匹配其要求。



## 状态：KV 缓存和 DeltaNet 状态

作为一名系统程序员，我不太喜欢“KV 缓存”这个名字——它听起来像是一个键值存储（例如 Redis），但在这里它既不是键也不是值。在这里，`K` 和 `V` 是注意力层中两个矩阵的名称。

回想一下，LLM 推理是一个函数：

```
fn inference(input: Vec<u32>) -> u32
```

它是无状态的——那么状态从何而来？嗯，因为我们不是生成单个 token，而是生成一个 token 序列，实际的循环更像这样：

```
loop {
  let token = inference(&input);
  input.push(token);
  if token == EOS {
    break;
  }
}
```

每次推理都会向输入追加一个 token，因此下一次调用会处理更长的输入。观察结果是，先前推理中的大部分每个 token 状态都可以重用——在每一步都重新计算它是浪费的。KV 缓存是此类状态中最著名的；DeltaNet 状态特定于 Qwen3-Next 系列。

[图 8](https://blog.xiangpeng.systems/posts/how-to-llm-inference/#fig-kv-cache) 展示了 Qwen 模型的状态：KV 缓存和 DeltaNet 状态。请注意，这两种状态都是按层而非按模型划分的。对于每个注意力层，KV 缓存存储一个形状为 `[n, 512]` 的 `K` 矩阵和一个形状为 `[n, 512]` 的 `V` 矩阵，其中 `n` 是到目前为止看到的 token 数量（Qwen3.6-35B-A3B 使用 2 个 KV 头 × 256 头维度 = 512）。KV 缓存随 token 数量线性增长，因此在 bf16 下，每个新 token 每个注意力层增加 2 × 512 × 2 字节 = 2 KB。对于 10 个注意力层（总共 40 层），每个 token 消耗 20 KB 的 KV 缓存内存。

DeltaNet 状态是一个固定形状的矩阵 `[4096, 128]`，包含 fp32 值，因此无论上下文长度如何，每层为 4096 × 128 × 4 = 2 MB。这就是 DeltaNet 的全部意义所在：其状态具有固定大小，因此即使在长上下文工作负载下，内存和计算也保持有限。

![](articles/a49/images/a49-008.png)

图 8：LLM 模型的状态：KV 缓存和 DeltaNet 状态。这两种状态都是按层而非按模型划分的。



注意每个 token 都会在 KV 缓存中增加一行，且该行仅依赖于前面的 token。这意味着 "java" 和 "javascript" 共享前四个 KV 缓存行（假设每个字符是一个 token），这非常方便：我们可以保存 "javascript" 的 KV 缓存，然后截取前四行得到 "java" 的 KV 缓存。这正是生产级服务系统中前缀缓存（prefix caching）的实现原理。

## 性能优化

### 算子融合（Fuse kernels）

算子融合将两个操作合并为一个，目的是减少内存访问或使用更优的指令。例如，乘法后加法可以融合为单个 FMA（融合乘加）指令，既将指令数减半，又避免了中间乘积的舍入误差。

### SIMD 指令

在矩阵乘法部分，我们已经使用 SIMD 指令对内部循环进行了向量化。

广义上，利用 SIMD 有两种方式：

1.  编译器自动向量化。LLVM 在这方面表现相当不错。
2.  显式 SIMD 内建函数。自动向量化是一个黑盒；它可能因两个原因失效：（1）编译器较为保守，可能不会选择我们期望的指令，或（2）我们编写的循环模式不被编译器识别。对于性能关键的代码，我倾向于使用显式内建函数，因为你需要确切知道生成了什么指令。

一个显式 SIMD 内核如下所示。初看可能令人望而生畏，但它实际上只是一系列加载/乘法/加法/规约指令，你无需手动编写——可以请 Codex 或 Claude 为你起草，然后进行验证。

```
for n in 0..n_rows {
    let x = &act[base + n];
    let mut av = _mm512_setzero_si512();
    for p in 0..4 {
        let xv = _mm512_loadu_si512(x.qs.as_ptr().add(p * 64) as *const __m512i);
        let dp = _mm512_dpbusd_epi32(_mm512_setzero_si512(), w[p], xv);
        av = _mm512_add_epi32(av, _mm512_mullo_epi32(dp, s16[p]));
    }
    let acc_scaled = _mm512_reduce_add_epi32(av);
    let pairs =
        _mm256_madd_epi16(_mm256_loadu_si256(x.bsums.as_ptr() as *const __m256i), ones);
    let acc_min = hsum_i32_256(_mm256_mullo_epi32(pairs, mnv));
    acc[n] += x.d * (d * acc_scaled as f32 - dmin * acc_min as f32);
}
```

### 多线程

这里的多线程与其他系统没有太大区别；首要问题是如何划分工作。最简单的方案是按用户划分：每个请求分配一个线程，该线程端到端地执行整个推理过程。

一个更有趣的问题是，我们能够实现的最低单用户延迟（首 token 生成时间）是多少。为了优化这一点，我们需要在单次推理内部进行并行化。

成本模型：线程创建开销很大（微秒级，有时更多），因此我们使用线程池来避免每次调用时创建和销毁线程。共享内存上的竞争会损害性能，因此我们希望划分工作，使每个线程拥有自己的工作集。

### 效果如何？

我的机器大约有 55 GB/s 的可用内存带宽，这是我们在内存密集型内核中应追求的上限。

下表展示了端到端性能和每个内核的性能。最大的两个内核是 `qmatmul` 和 `moe_routed_experts`，它们的有效带宽已接近硬件极限——我们做得相当不错。

```
bench: model/Qwen3.6-MTP-35B-A3B-UD-Q4_K_M.gguf
cpu:
  load:    3.46s
  prefill: 256 tok in 2.176s — 117.7 tok/s
  decode:  64 tok in 4.234s — 15.1 tok/s (66.1 ms/tok)

------------------------------------------------------------------------------
  kernel                    count        total          bytes       eff bw
------------------------------------------------------------------------------
  qmatmul                    9024    2282.582ms   113837932544      49.87 GB/s
  moe_routed_experts         2560     815.111ms    39158022144      48.04 GB/s
  moe_shared_expert          2560     309.055ms     8577351680      27.75 GB/s
  attention                   640     272.661ms     3040870400      11.15 GB/s
  delta_rule_scan            1920     172.020ms    24238080000     140.90 GB/s
  moe_router                 5120     168.570ms     5413283840      32.11 GB/s
  causal_conv1d_silu         1920      82.260ms      660602880       8.03 GB/s
  gdn_gates                  1920      65.658ms      755466240      11.51 GB/s
  add_rmsnorm                5120      21.565ms      104857600       4.86 GB/s
  qk_norm_rope               1280       5.234ms       17694720       3.38 GB/s
  embed_rmsnorm                64       0.297ms         663552       2.23 GB/s
  append_kv                   640       0.216ms        2621440      12.11 GB/s
  slice_last_row               64       0.021ms         524288      25.26 GB/s
```

## 源代码

说实话，没人会阅读并复用这些源代码。只需将这篇博文发送给 Codex（或 Claude），让它为你编写一个推理引擎即可。

本文的目的是帮助你——作为人类——理解 LLM 推理引擎底层的原理，这样你就不会对 Codex 为你生成的代码感到那么畏惧了。
