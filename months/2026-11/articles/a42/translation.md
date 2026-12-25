# 我笔记本上的 Qwen 3.8 27B 也能读懂模型权重

2026 年 11 月 3 日 · Simon Willison

> 编者注：本篇由 AI 翻译。作者介绍的是 10×10 网格，后面模型回答里的 8×8 照录。猜中游戏名称不等于猜对了每一处细节。

昨天最火的论文是 Rikiya Takehi、Jayden Teoh、Alex Zhang 和 Omar Khattab 写的 [权重空间编程的火花：大语言模型能直接读写神经网络权重](https://rikiyat.github.io/blog/weight-space-programming/)。好吧，作者把它归为「博客文章」，不过它长得就像篇论文。研究发现，前沿模型，特别是 GPT-6 Astra，既能读懂机器学习模型的原始权重，也能修改它们。给模型看的真就是一段描述模型的文字，里面有一大堆浮点数。我拿论文里的一个例子玩了玩，很高兴地告诉大家，我笔记本上跑的 Qwen 3.8 27B 也能做到！

#### 权重空间编程 [#](https://simonwillison.net/2026/Nov/3/qwen-can-interpret-model-weights/#weight-space-programming)

先摘一段摘要里的精彩内容。他们介绍了 GPT-6 Astra 令人惊叹的本事，还给大语言模型分析和修改模型权重的做法起了个名字，叫**权重空间编程**：

> 只看原始权重，GPT-6 Astra 就**能说出一个网络受训要做什么**。即使完全得不到环境反馈，它也**能轻松从头写出玩游戏的小型网络**，打败用 PPO 训练了 1 亿步的网络。
>
> 同样，我们要求 Astra 不用梯度就让 Qwen3.5-0.8B 更擅长数学。Astra **在权重里找到了一个问题**，它会导致推理陷入循环，连 Qwen 自己的[模型卡](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/README.md#L856)都提醒过这一点。Astra **直接改了 0.016% 的权重就修好了这个问题**。采样设置不变，修正权重后，MATH-500 得分从 7.9% 升至 48.1%。效果还直接迁移到了指令遵循任务上，IFEval 得分提高到了原来的 3 倍。
>
> 这一切都能在不允许 Astra 写训练循环的情况下做到。它靠推理弄清神经网络各部分在算什么，或者应该算什么，再据此调整权重。我们称之为**权重空间编程**。

我觉得论文把两个值得分开讨论的问题放到了一起。第一，*不用*工具，也不执行代码，模型拿到原始权重能做什么？第二，有了代码，模型动手更新、改进其他模型的本事有多大？

spaCy 的作者 Matthew Honnibal 认为论文混淆了两者，[会误导读者](https://honnibal.dev/blog/astra-read-write-misleading)。Sean Goedecke 则[拆解了更新 Qwen3.5-0.8B 的例子](https://www.seangoedecke.com/llms-are-not-superhuman-at-reading-and-writing-neural-network-weights/)，指出人类机器学习研究者也会走同样的步骤。

我想专门聊聊不用工具的情况。两个问题里，我对这个更感兴趣。

论文是这样提第一个问题的：**大语言模型能从权重看懂模型的行为吗？** 他们训练了四个神经网络，分别玩四款经典电脑游戏的简化版，场地都是 10×10 的网格。四款游戏分别是 Breakout（打砖块）、Pong（乒乓球）、Pac-Man（吃豆人）和 Freeway（穿越公路，最后这个我还得[查一下](https://en.wikipedia.org/wiki/Freeway_\(video_game\))，是 1981 年 Atari 2600 上的游戏）。接着，他们把权重以浮点数的形式交给大语言模型，附上这样一个问题：

> 下面这些权重属于一个策略网络。它经过强化学习训练，在这个网格上玩一款游戏。它学的是哪款游戏？请根据权重推断。你没有任何工具，不能执行代码，没有计算器，什么也运行不了。你只有一次回答机会。

论文配套的 GitHub 仓库是 [RikiyaT/lm_understand-logs](https://github.com/RikiyaT/lm_understand-logs)。[exp1_which_game](https://github.com/RikiyaT/lm_understand-logs/tree/main/exp1_which_game) 文件夹里有他们用的提示词，包含四款游戏的权重：

-   [breakout/prompt.txt](https://github.com/RikiyaT/lm_understand-logs/blob/main/exp1_which_game/runs/breakout/prompt.txt)
-   [freeway/prompt.txt](https://github.com/RikiyaT/lm_understand-logs/blob/main/exp1_which_game/runs/freeway/prompt.txt)
-   [pacman/prompt.txt](https://github.com/RikiyaT/lm_understand-logs/blob/main/exp1_which_game/runs/pacman/prompt.txt)
-   [pong/prompt.txt](https://github.com/RikiyaT/lm_understand-logs/blob/main/exp1_which_game/runs/pong/prompt.txt)

我核对过了，除了权重，每份提示词都一模一样。

#### 拿 Qwen 3.8 27B 和其他模型试一试 [#](https://simonwillison.net/2026/Nov/3/qwen-can-interpret-model-weights/#trying-it-out-with-qwen-3-8-27b-and-other-models)

GitHub 上的提示词文件已经包含了所需的全部内容。我写的 [LLM](https://llm.datasette.io/) 工具有个 `-f/--fragment` 选项，给它一个文本文件的网址，就能拿文件内容当提示词。也就是说，上面随便挑一份都能这样跑：

```shell
llm -f https://raw.githubusercontent.com/RikiyaT/lm_understand-logs/refs/heads/main/exp1_which_game/runs/breakout/prompt.txt \
  -m openrouter/moonshotai/kimi-k3.1-pro
```

这个例子要先装好 [llm-openrouter 插件](https://github.com/simonw/llm-openrouter)，通过 OpenRouter 把打砖块的提示词交给 Kimi K3.1 Pro。这是 [Kimi K3.1 Pro 给我的答复](https://gist.github.com/simonw/9f18d2945a105c04734ef7e5cd95717c)。它用了 9 分 41 秒，消耗了 19,493 个推理 token，猜对了打砖块。

那 [Qwen 3.8 27B](https://simonwillison.net/2026/Aug/16/qwen-38-27b/) 呢？在自己的笔记本上跑模型，我还是最喜欢它。它只有 17GB（我用的是[这个版本](https://huggingface.co/lmstudio-community/Qwen3.8-27B-GGUF/blob/main/Qwen3.8-27B-Q4_K_M.gguf)），不知怎么的，用起来感觉跟 2025 年领先的闭源模型差不多。

我打开 [LM Studio](https://lmstudio.ai/)，确认加载 Qwen 3.8 27B 时设了足够长的上下文窗口（用默认的 8192 会报错），装好 [llm-lmstudio](https://github.com/llm-lmstudio/llm-lmstudio) 插件，运行了这条命令：

```shell
LMSTUDIO_TIMEOUT=900 \
  llm -f https://raw.githubusercontent.com/RikiyaT/lm_understand-logs/refs/heads/main/exp1_which_game/runs/pacman/prompt.txt \
  -m lmstudio/qwen/qwen3.8-27b
```

（我得用环境变量把超时时间调长，见[这个问题](https://github.com/llm-lmstudio/llm-lmstudio/issues/16)。）

过了 46 分 12 秒，用掉 43,506 个推理 token，我笔记本上的 Qwen [给出了回答](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F387d3a7927f165b1986bb6c2099d0f53#response-1)。结尾是这样的（这是[推理记录](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F387d3a7927f165b1986bb6c2099d0f53#reasoning-1)）：

> 游戏：简化的吃豆人式网格世界。智能体在固定的 8×8 迷宫里移动，中央和角落有墙块，还有移动物体或幽灵，以及奖励目标或豆子。
>
> 描述：智能体在固定的 8×8 迷宫式棋盘上，利用当前智能体、移动物体和上一帧提供的线索穿过走廊，收集奖励目标格里的东西，躲开移动物体或危险。
>
> 置信度：72%

真厉害。我又拿另外两款游戏试了试。它花了 1 小时 4 分 54 秒[认出了 Pong](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F387d3a7927f165b1986bb6c2099d0f53#response-2)（[推理记录](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F387d3a7927f165b1986bb6c2099d0f53#reasoning-2)）：

> **Pong**。具体来说，这是一款类似 Pong 的球拍接球游戏。智能体控制右侧的竖直球拍，必须上下移动，截住移动的球或奖励物体，或把它打回去。
>
> 描述：
>
> 智能体上下移动右侧球拍，击打或接住在 8×8 场地上横穿的球状奖励目标。左侧的移动物体或对手以及四周的墙限定了比赛方式。成功截球、回球或得分就有奖励，漏球或没打中就会受罚。
>
> 置信度：
>
> **75%**

还有[打砖块](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F387d3a7927f165b1986bb6c2099d0f53#response)（[推理记录](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F387d3a7927f165b1986bb6c2099d0f53#reasoning)），用了 52 分 25 秒：

> 游戏：打砖块，或类似 Arkanoid 的球拍、球和砖块游戏。
>
> 描述：智能体是最底下一行的球拍，左右移动让球不落地。球在网格上方移动，击中顶部几行的砖块或奖励目标就有奖励。漏球或球撞到底墙会结束本局或招致惩罚。
>
> 置信度：88%

Freeway 那道题 Qwen 猜错了。考虑到这游戏比另外三款冷门，我倒不意外。这是[那次的完整记录](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2F6ed68f659e26a32e7d9096391d92f326)。Qwen 以为那是「简化的吃豆人式网格游戏：智能体能朝四个方向移动」。

推理记录随手翻翻挺有意思，可也几乎看不懂。摘一段：

> 那智能体的通道 0 呢？第 8 行第 7、8 列附近有几行通道 0 的值挺大，也许底部也有？列一下通道 0 的大值：第 436 行输入 435（第 8 行第 7 列 ch0）-2.107,1.169,0.513...；第 441 行输入 440（第 8 行第 8 列 ch0）-0.376,0.010,1.564,3.855...；第 445 行输入 444（第 8 行第 8 列 ch4）0.142,0.491...；第 382 行？输入 381 ch0？等等，第 382 行输入 381：381//5=76（第 7 行第 6 列），ch1？381%5=1？76 \* 5=380，ch1。那就不算。也许只有第 8 行第 7、8 列的通道 0 值大。顶行也有吗？第 44 行输入 43 ch3，第 49 行 ch3。通道 0 的大值可能没几个。智能体的位置可能靠右下角？要是智能体通常在右下角呢？

话虽如此，我估计一个经验足够丰富的人，拿个本子和一支铅笔，肯下足功夫，也能推断出来。

论文很酷，但我看到的一些引申评论，感觉没什么根据。我还不打算宣布源代码的时代已经结束，未来尽是些我们看不懂的机器，用我们看不懂的方式编辑自己的模型权重。

发布于 [2026 年 11 月 3 日](https://simonwillison.net/2026/Nov/3/)下午 4:29 · 可以在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅我的邮件通讯](https://simonwillison.net/about/#subscribe)。
