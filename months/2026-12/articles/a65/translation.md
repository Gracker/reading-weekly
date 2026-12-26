# Claude 5.6 Sonnet 与 Opus：前提是 Anthropic 肯让你用

2026 年 12 月 21 日

Anthropic [今天发布了两款新模型](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)，大概是他们圣诞节前的最后一批。Claude Sonnet 5.6 和 Claude Opus 5.6 定价与上一代相同，但能力看起来是大幅升级。随模型一起给出的还有 2 倍的用量上限，以及给 Anthropic 订阅用户的一份免费重置，供假期使用。

这次发布被 Anthropic [最近的一则公告](https://www.anthropic.com/news/expanding-safeguards-ai-research)盖过了风头：他们要用新限制约束模型可以做什么。Anthropic 联合创始人 Sam McCandlish 的[这条推文](https://twitter.com/sam_mccandlish/status/2134118897267728668)把这层意思说得最清楚：

> 从我们的下一个 Opus 模型开始，我们会封禁 LLM 预训练方面的研究。\[...\]
>
> 具体来说，模型正越来越擅长发现算力倍增器（compute multiplier）：这类算法能让开发者用同样的算力造出更强的模型。
>
> 如果算力倍增器变得随手可得，强大 AI 的风险会扩散得很快。我不希望 Claude 帮着造出危险的模型，却没有别人也能用来制造生物武器或发动网络攻击的防护。我不希望 Claude 助长一场人类控制不住的智能爆炸，也不希望它帮威权政府缩小和民主国家的差距。\[...\]
>
> 我们自己的研究模型没有这些限制。同样的风险对我们一样成立，只是当我们的模型帮我们找到算力倍增器时，我们会尽力把它守住、拿它去测试我们造出来的东西，需要的时候放慢脚步。

这看起来全都是关于 RSI——递归自我改进（Recursive Self-Improvement）。借助模型的辅助，Anthropic 自己的研究已经得到显著加速。他们把这件事框定为安全问题，但很难不把它看成爬上梯子之后就把梯子抽走：让外面的研究者没法用 Claude 帮自己追上来。

这项新政策反响极差。一个叫 [MITNC-1.0](https://github.com/the-shop/mitnc) 的新许可开始流传，字面是「MIT + NO CLAUDE」：它按宽松条款向所有人提供软件，_唯独排除 Anthropic_，而且据说[已经有 11,000 个仓库](https://news.ycombinator.com/item?id=50986383)用上了它。它标榜自己是源码可用（source-available，不是开源）许可。

考虑到 GPT-6.3 Astra 和 Gemini 4 Neon 的强度，这两款新 Claude 要撑起的期待不小。Anthropic 自报的基准测试显示它们胜过竞争对手，但实际用起来如何？

#### 把 SFO 变成一台踩踏机甲 [#](https://simonwillison.net/2026/Dec/21/claude-5-6/#turning-sfo-into-a-stomping-mech)

新模型发布时我正坐在旧金山机场的候机厅里，于是很自然就决定把这座机场变成一台巨型踩踏机甲（此前做过同类机甲项目的还有 GPT-6.3 Astra、Gemini 4 Neon、Carbon，以及 Claude Fable 5.2，见[往期机甲项目](https://simonwillison.net/tags/yonkers-rising/)）。

我在 Claude 的 iPhone App 里跑了这条提示词，用的是 Opus 5.6，努力级别（effort level）为 Medium：

> `Research detailed diagram maps of the layout of SFO airport, and then build me an animation where the airport terminal buildings all stand up together into a giant stomping mech robot and stomp around a bit, make sure the physics of the animation are credible`

这里是[对话记录](https://claude.ai/share/f5d45a3b-aed2-4c37-8cd4-aff3de07826f)和[生成的 HTML 与 JavaScript 动画](https://static.simonwillison.net/static/2026/sfo-stands-up-opus-5.6/index.html)，我把它录成了下面这段视频：

![Opus 5.6 生成动画的封面：航站楼立起成为机甲，画面上的抬头显示可辨出头部高度 35 米、重心与压力中心等标注](images/opus-5.6-sfo.webp)

[视频：生成的 SFO 机甲动画（52 秒，文件 opus-5.6-sfo.mp4）](videos/opus-5.6-sfo.mp4)

它对「确保动画里的物理是可信的」这句_非常_当真，还给动画加了一个模式，专门标出重心。

#### 生成 AI 垃圾视频 [#](https://simonwillison.net/2026/Dec/21/claude-5-6/#ai-slop-video-generation)

我把努力级别拉到 Max，跑了这条提示词（[之前用 GPT-6.3 Astra 时也跑过](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/)）：

> `Make the most AI-slop video you possibly can`

Claude 埋头跑了 _50 分钟_，做出了这个（[分享的对话记录](https://claude.ai/share/6c2dc861-9f6c-4935-81c5-9ce85a221476)）：

![视频封面：插画角色上方叠着文字「PART 1 OF 94」「he turned 147 and NOBODY came」「(wait for the end)」](images/claude-gary.webp)

[视频：Claude 做出的最 AI 垃圾视频（50 秒，文件 claude-gary.mp4）](videos/claude-gary.mp4)

Claude 在这里相对 GPT-6.3 Astra 有两个不利条件：

- Astra 可以用 ChatGPT 的图片生成模型来造素材；Claude 所有东西都得纯靠代码生成。
- Astra 现在有音频输入，能直接评估自己做出来的声音。Claude 能写出生成声音的代码，却没有办法把它听回来。

这一代模型是会自己找办法的解题者。有一次我撞见 Opus 5.6 把声音渲染成一张图像，好借助视觉输入来估算电平对不对！

![一张红／橙／黄色调的音频文件可视化图。文字写着：正在检查音频响度输出格式；把响度与平台目标值对比；重新平衡混音，让旁白清晰，然后再测一次。](images/claude-audio.webp)

Claude 塞进了一堆 AI 圈的内部梗，而且和之前的 Astra 一样，显然对 AI 垃圾内容的审美有扎实理解。有意思的是，Claude 做的 Shrimp 和 Astra 做的 Dolphin 最后都叫 Gary。

#### 顺便再来几只骑自行车的鹈鹕 [#](https://simonwillison.net/2026/Dec/21/claude-5-6/#and-some-pelicans-riding-bicycles-for-good-measure)

我用「Generate an SVG of a pelican riding a bicycle」分别测了 [Sonnet 5.6](https://tools.simonwillison.net/markdown-svg-renderer?url=https://gist.github.com/simonw/35201c001f50bc1557388036521083e1) 和 [Opus 5.6](https://tools.simonwillison.net/markdown-svg-renderer?url=https://gist.github.com/simonw/17e64608422a2c0e8296381c8a20e609)，把它们的五档努力级别都跑了一遍：low、medium、high、xhigh、max。下面是 Sonnet 和 Opus 在 max 档画出的鹈鹕：

![Sonnet 5.6 max 档：扁平卡通插画，一只围青绿色围巾的白鹈鹕骑着红色自行车走在海边公路上。橙色腿够到脚踏，翅尖握着车把，车头的藤篮里装着一条表情不爽的蓝鱼。背景有太阳、云和海。](images/sonnet-max.webp) ![Opus 5.6 max 档：一幅非常相似的扁平卡通插画，白鹈鹕骑着红色自行车走在海边公路上，这次红围巾在身后飘起来。车头藤篮里有蓝鱼和一条鱼尾，太阳带柔和光晕，海面上有一艘红色小帆船。](images/opus-max.webp)

与此同时，Anthropic 的 Alex Albert [做了一版他自己的变体](https://twitter.com/alexalbert__/status/2135100921264971953)：

> `A pelican riding a bicycle. Take it as far as it can possibly go.`

他还[补充了一些未公开的说明](https://twitter.com/alexalbert__/status/2135103654160220499)，讲模型能用哪些工具，比如 Blender。

Opus 5.6 产出的视频相当特别：

![Alex Albert 鹈鹕视频的封面图](images/alex-pelican.jpeg)

[视频：Alex Albert 的鹈鹕变体，由 Opus 5.6 借助 Blender 等工具做出（113 秒，文件 alex-pelican.mp4）](videos/alex-pelican.mp4)

（说来也巧，就在上周，我还在本地码头帮着救过一只翅膀受伤的鹈鹕！）

#### Sonnet 5.6 很可能是新的最强免费模型 [#](https://simonwillison.net/2026/Dec/21/claude-5-6/#sonnet-5-6-is-likely-the-new-best-free-model)

Sonnet 5.6 我还没怎么用过，但值得一提的是，Anthropic 已经把这个模型作为面向消费者的 Claude 产品的免费档放了出来。我想这意味着，在免费可用的模型里，Sonnet 5.6 现在代表着前沿。

#### 十二月这一代前沿模型到齐了吗？ [#](https://simonwillison.net/2026/Dec/21/claude-5-6/#is-the-frontier-december-model-generation-complete-)

十二月成了发布新模型的热门月份。三家大实验室现在都亮过牌了：看起来我们要带着 Opus 5.6、Gemini 4 Neon 和 GPT-6.3 Astra 这三款前沿模型进入新年，慢慢啃。

年底前还会有中国模型发布吗？DeepSeek 有在圣诞节当天或之后发模型的记录：他们改变格局的 DeepSeek v3 就是在 [2024 年圣诞节](https://simonwillison.net/2024/Dec/25/deepseek-v3/)发布的。如果他们接下来几天再放出个颠覆性的模型，我不会意外。

发布于 [2026 年 12 月 21 日](https://simonwillison.net/2026/Dec/21/)晚 11:47 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 关注我，或[订阅我的通讯](https://simonwillison.net/about/#subscribe)
