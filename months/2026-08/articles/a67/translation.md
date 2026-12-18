# Qwen 3.8 27B 很出色，但默认会过度思考

2026 年 8 月 16 日

周五的大发布是 [Qwen 3.8 27B](https://huggingface.co/Qwen/Qwen3.8-27B)，阿里 Qwen 研究实验室推出的 Apache 2 许可、270 亿参数、具备视觉能力的 LLM。我一直在等这个：27B 是在配置合理的笔记本上跑模型的绝佳尺寸，而它的前代 [Qwen 3.6 27B](https://simonwillison.net/2026/Apr/22/qwen36-27b/) 已经让人印象深刻。

Qwen [自报的基准测试](https://huggingface.co/Qwen/Qwen3.8-27B#benchmark-results)结果令人眼前一亮。它们显示这个模型同时超过了 Qwen 3.6 27B *和*闭源的 Qwen 3.7-Plus，而后者直到[今年 5 月](https://qwen.ai/blog?id=qwen3.7-plus)还是 Qwen 任意尺寸里最强的模型之一。独立基准测试怎么说会很有意思。

我在两台不同的机器上跑这个模型：我的 128GB M5 Max MacBook Pro，和一台 [NVIDIA DGX Spark](https://simonwillison.net/2025/Oct/14/nvidia-dgx-spark/)。两台机器上我都用 LM Studio 和[他们的 17GB Q4_K_M 量化版本](https://lmstudio.ai/models/qwen3.8)。我也在 Spark 上直接试了 `llama-server`。

#### 默认的超高推理档导致惊人的过度思考

Qwen 的文档说这个模型的推理强度默认是 `xhigh`，我一直在用的 LM Studio GGUF 保留了这一默认：

> Qwen3.8 官方支持 `reasoning_effort`，可用来调节推理深度、控制成本：
>
> -   `xhigh`（默认）：用于需要详尽分析的复杂任务
> -   `medium`：在准确与速度之间平衡
> -   `low`：为速度与成本优化的高效推理

这个默认值*非常搞笑*。它绝对不是运行这个模型的好方式，尤其是在消费级硬件上。我一直觉得结果极其有趣。

我很快就撞上了 LM Studio 默认 8192 token 上下文限制的问题——Qwen 在最平常的问题上也能把它们全用在思考上。我把模型以完整的 262,144 最大上下文长度加载，那个问题就没了。

这是我把上下文调大后的第一次尝试得到的[骑自行车的鹈鹕](https://tools.simonwillison.net/markdown-svg-renderer#url=https%3A%2F%2Fgist.github.com%2Fsimonw%2Ffc909bea4fecf752c7bf9bad0e9dbf2a) SVG。生成花了 **21 分钟**，用了 22,276 个推理 token 才产出 3,223 个输出 token。你可以读[推理轨迹](https://tools.simonwillison.net/markdown-svg-renderer#url=https%3A%2F%2Fgist.github.com%2Fsimonw%2Ffc909bea4fecf752c7bf9bad0e9dbf2a)。

![一只非常令人愉悦的骑自行车的鹈鹕图像。自行车是红色的，车架形状正确。鹈鹕看起来像鹈鹕，翅膀伸向车把。](articles/a67/images/a67-001.jpg)

这是我在本地机器上跑的模型生成过的最好的鹈鹕 SVG——而这个 Qwen 还挺小，磁盘上只有 17GB 的文件。有很多值得喜欢的地方：

1.  自行车车架形状是对的
2.  车两边都有腿——这*非常*罕见
3.  喉囊清晰、好看
4.  翅膀伸到了车把上！
5.  运动线在后面，不在前面
6.  背景有品味——漂亮的太阳、云、小山、花和草。

等 21 分钟值得吗？绝对不值。

这是同一提示在关闭推理下的结果——[转录在此](https://tools.simonwillison.net/markdown-svg-renderer#url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F1265cfa8dce2f9ad5eb160792ff45a49)。这次产出 **3,715 个 token**，用了 137 秒——刚过两分钟。

![自行车车架形状现在很差。鹈鹕还能认出来，但喉囊不明显。脚没踩到踏板，也没有尝试扶车把。](articles/a67/images/a67-002.png) 为了完整起见，我用 OpenRouter 把同一提示跑在更大的 Qwen 3.8 2.4T-A95B 上（[上周](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B)发布），得到一个挺时髦的[动画 SVG](https://tools.simonwillison.net/markdown-svg-renderer#url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F557016f0895b2abb4b9957caec781734)：

<video src="images/a67-006.mp4" controls poster="images/a67-007.jpg"></video>

我说过 Qwen 在 xhigh 下有过度思考的倾向，但到底有多糟？

我试了一个简单得多的提示，仍然用那个默认的超高档：

> `draw an svg of a circle`

Qwen 的推理轨迹是这样开头的：

> 用户要一个圆的 SVG 图。简单请求——但我想把它做成精心打磨的作品。让我做一些超出 `<circle>` 的东西：一个自包含的、有性格的 SVG 文件，也许是一个几何"圆的研究"，带微妙的动画、层叠的圆环、一个有辨识度的配色。
>
> 把范围控制好：他们要的是圆的 SVG。所以核心是一个圆。但我可以加手艺活：同心辅助圆（像圆规作图）、刻度线、主圆上柔和的渐变填充、克制的环境运动（缓慢旋转的虚线环、脉动的光晕）。尊重 prefers-reduced-motion？那更多是 CSS 的事；SVG SMIL 或 SVG 内嵌 CSS 都能做。
>
> 配色选项：暖纸上的深青墨？或者米白底上醒目的朱红圆配藏青辅助线——包豪斯/圆规作图的调性。就走"几何研究"的样子：冷灰蓝背景，还是亮面纸白？纸白行，只要不是奶油配陶土那种组合。[...]

几分钟后它[产出](https://tools.simonwillison.net/markdown-svg-renderer#url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F6f9e48293be5c916652d29f0dc0b0657)了这个*美得不行*的动画圆，完全不是我要的东西！

<video src="images/a67-008.mp4" controls poster="images/a67-009.jpg"></video>

我的强烈建议：忽略那个默认值。一开始让 Qwen 3.8 27B 跑 low，甚至关掉推理。它是个很好的模型，但那个默认设置实在是个糟糕的起点。

#### 它非常擅长画边界框

测视觉模型的一个有趣方式，是看它能不能围绕照片里的物体给出准确的边界框。我以前见过 Qwen 模型在这件事上做得不错，所以决定让它试着给一些鹈鹕画框。

我见过用 0-1000 的比例能出好结果，于是这样试：

```shell
llm -a https://static.inaturalist.org/photos/714731804/large.jpg \
  -m lmstudio/qwen/qwen3.8-27b \
  'Return JSON bounding boxes for the pelicans in this photo, 0-1000 scale for each dimension'
```

这里是[推理轨迹](https://gist.github.com/simonw/a05cc78b2061555bd61d3bb9686e689f)，产出的是：

```json
[
  {"bbox_2d": [195, 290, 370, 780], "label": "pelicans"},
  {"bbox_2d": [445, 320, 675, 850], "label": "pelicans"}
]
```

这匹配得*非常好*。这是把那些框渲染在照片上的结果：

![一张两只鹈鹕站在岩石露头上的照片，另有三只更小的鸟。两只鹈鹕都被边界框精确地框住，每个框上都标着 pelican。](articles/a67/images/a67-003.webp)

#### 做一个给边界框打标签的工具

那种边界框的可视化，是用一个我让 Qwen 3.8 27B 为我构建的新工具生成的，离线跑在我的笔记本上。

我忘了把思考强度调低，所以它*过度工程化得非常厉害*，但它确实从[这一条提示](https://gist.github.com/simonw/121ad098860028b2fab603fa12da1fd9)做出了[这个完整界面](https://static.simonwillison.net/static/2026/qwen-over-thinking-bbox.html)：

> ```
> [
>    {"bbox_2d": [195, 290, 370, 780], "label": "pelicans"},
>    {"bbox_2d": [445, 320, 675, 850], "label": "pelicans"}
> ]
> ```
>
> `Build an HTML page which has an input box for accepting the URL to an image and a textarea for accepting the above style of JSON.`
>
> `It appends the image to the page, measures its width and height, then treats the coords in the bbox_2d as scaled from 0-1000 and scales them against the actual width and height, then it renders labelled boxes over the image.`

这张截图展示了其中一个我*没有*要求的功能——一个演示场景，供你没有照片测试工具时使用：

![截图：bbox·lab，一个深色主题的网页工具，可在图像上叠加目标检测边界框。左侧是输入面板，右侧舞台显示两个标好标签的框，框住日落插画中两只风格化的鹈鹕。页头：bbox·lab — normalized 0–1000 coords → pixel overlay；状态指示：RENDERED · 2 BOXES。面板 01 INPUT (URL + detections) 包含一个 IMAGE URL 字段，内容为 data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAA+，一个 DETECTIONS — JSON 文本域，内容为 {"bbox_2d": 195, 290, 370, 780, "label": "pelicans"} 与 {"bbox_2d": 445, 320, 675, 850, "label": "pelicans"}，一个橙色的 RENDER BOXES 按钮，以及标着 DEMO SCENE 和 CLEAR 的虚线框。面板 03 STAGE 页头：display 661 × 661 px · 1 unit = 0.661px x 0.661px · nat 1000×1000。舞台上是一幅扁平风格插画：两只深色鹈鹕剪影、橙色喙，站在平静的水中，背景是橙到紫的日落天空、淡黄的太阳和远处的飞鸟；一个标着 1 · pelicans 的橙色边界框圈住左边的鹈鹕，一个青色边界框 2 · pelicans 圈住右边的鹈鹕。页脚：把光标移到图上可读网格坐标；框把 0–1000 映射到显示的 px。](articles/a67/images/a67-004.webp)

以下是思考轨迹里相关的片段，它决定自己画鹈鹕，纯粹是因为我在提示里给的示例 JSON 用了 "pelicans" 这个标签：

> 另外加一个"加载示例"用已知图片？不能依赖外部图片，但……图片 URL 输入是用户提供的；我可以加一个"用示例试试"按钮 [...] 嗯，我可以在 canvas 上画一个简单场景，导出成 data URL，再加载进图像——这样自成一体、可以演示！[...] 但用户的坐标是给真实鹈鹕照片的；生成的占位图仍然能演示缩放。生成一个 1000x1000 的占位：渐变水面 + 两个团状的"鹈鹕"剪影，放在给定 bbox 的位置（用同样的比例——挺可爱：剪影正好在 0-1000 的位置，显示出框是对齐的）。这样就是一个好玩的、自包含的演示。保持简单：天空渐变、太阳、水、两个像鹈鹕的形状（椭圆身体、圆头、喙）。放在 bbox 中心。

（我有点担心，世界各地的模型可能因为我这个蠢基准将近两年的曝光，一有机会就倾向于画鹈鹕。）

所有这些过度思考有必要吗？也许有一点。我关掉推理试了[这个版本](https://static.simonwillison.net/static/2026/qwen-no-thinking-bbox.html)，（[转录在此](https://gist.github.com/simonw/8e78b1c64d9a56d08eedb954aa9445ee)），几乎能用，但框的位置不对：

![BBox Studio 截图——界面扎实，但黄色和绿色的框没有覆盖鹈鹕。](articles/a67/images/a67-005.webp)

所以关掉推理它就没法一次做出可用的工具。我相信靠后续提示它能做到，但这也是一个很好的例子，说明推理能带来差别。

#### 是的，它能驱动编码代理

围绕本地模型的最大问题之一，是它们的马力是否足以成功跑完编码代理的循环。编码代理需要长上下文、强代码生成支持和可靠的 tool calling。纸面上 Qwen 3.8 27B 三者都有，那么它能胜任吗？

我用 [Pi](https://pi.dev/) 做的初步实验非常有希望。我选 Pi 是因为它的系统提示比大多数选项短，更适合拿来试较小的模型。

我把 Pi 配置成使用 Spark 上 LM Studio 里的 Qwen 3.8 27B（通过 `tailscale serve` 共享），在 `~/.pi/agent/models.json` 里加上：

```json
{
  "providers": {
    "spark": {
      "baseUrl": "https://spark-18b3.tail68a31.ts.net/v1",
      "api": "openai-responses",
      "apiKey": "dummy",
      "models": [
        {
          "id": "qwen3.8-27b",
          "reasoning": true
        }
      ]
    }
  }
}
```

然后在 `~/dev/datasette` 目录里跑 `pi --provider spark --model qwen3.8-27b`，提示：

> `how does auth work?`

经过一串推理和访问了不少不同文件的工具调用之后，它给出了[这个回答](https://gist.github.com/simonw/6693d74a6bd45f641d43ceb9961dd95f#core-idea-actors--plugins-no-built-in-user-accounts)，非常扎实。

只有一个小问题：我想分享那段会话记录。所以我让 Pi 和 Qwen 3.8 27B 去处理 `~/.pi/agent/sessions/--Users-simon-Dropbox-dev-datasette--` 里的 JSONL 转录文件，提示：

> `Write Python code to convert this jsonl to markdown`

它搭建并测试了这个 [pi_jsonl_to_md.py](https://github.com/simonw/tools/blob/main/python/pi_jsonl_to_md.py)，完全做了我要的事。这里是[那段会话的转录](https://gist.github.com/simonw/491e55ac9d741202ea0af5d9d93775d4)，就是用这个工具发布出来的。

#### 对速度的追求

到目前为止一切看起来都*非常*有希望。我们有一个 17GB 的模型，能在高端消费硬件上运行，能写代码、驱动工具、给图像做标注，总体能做我要用 LLM 完成真实工作的所有事。

有一个非常明显的坎：它感觉很慢——尤其当它开始过度思考时，但即使不这样也不怎么利索。

我从 LM Studio 得到的速度大约是每秒 15-30 个 token。不算太糟，但慢到很难让我离开托管 API 模型，后者返回结果要快得多。Artificial Analysis [跟踪 token 速度](https://artificialanalysis.ai/models#speed)，显示 OpenAI 5.6 Sol 是每秒 74 个 token，5.6 Luna 是惊人的每秒 184 个。

好消息是，社区从模型两天前发布起就一直在探索提速办法。

最有希望的优化之一就内建在模型里。Qwen 支持 [Multi-Token Prediction](https://sebastianraschka.com/llm-architecture-gallery/mtp/)，一种架构技巧：由更便宜的一套机制往前猜若干个 token，主模型再快速验证猜得对不对。这对推理性能能产生相当显著的影响。

根据 `llama.cpp` 作者 Georgi Gerganov 的[这条推文](https://twitter.com/ggerganov/status/2088340681701925253)，我在 Spark 上这样用 MTP 跑了模型：

```shell
llama serve \
 -hf  ggml-org/Qwen3.8-27B-GGUF:Q4_K_M \
 -hfd ggml-org/Qwen3.8-27B-GGUF:Q4_0 \
 --spec-default \
 --spec-type draft-mtp \
 --reasoning-preserve
```

果不其然，这带来了明显的提升。我让 Codex 里的 GPT-5.6 在 Spark 上跑了[一个对比基准](https://gist.github.com/simonw/b08c7eb9c126c806ba8987e269ea736b)，用 `--spec-type draft-mtp` 的服务器比 LM Studio 的默认 GGUF 快大约 72%。

我预计未来几周会有更多关于更快服务这个模型的创新。MLX 社区大概也在酝酿一些招数。

#### 一些观察

一个 17GB 的文件能在我的家用机器上做所有这些事，这是个*奇迹*。我再一次对本地模型今年取得的进步感到欣喜和惊叹。一年前，这东西还能和最贵最好的专有模型竞争——今天它能在性能不错的笔记本上跑。

唯一让它成为日常主力障碍的是性能。它在 M5 Mac 和 DGX Spark 上都感觉挺慢。这就是这些稠密（非混合专家）模型的代价——要跑得好需要极大的内存带宽，而我手上的两台机器在这方面都不是顶尖的。

关于 Qwen 3.8 27B 最重要的一点是**它展示了什么**。我们可以有一个开放权重的通用模型，有长上下文、有效的 tool calling、强视觉能力、称职的代码生成，而整个东西能装进一个 17GB 的文件。

这个尺寸的模型还在以惊人的速度变好。我们不需要花五十万美元买数据中心级硬件，只为了跑一个能用的模型。
