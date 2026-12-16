# Qwen3.6-27B：27B 稠密模型里的旗舰级编码能力

_2026 年 4 月 22 日 - 链接博客_

**[Qwen3.6-27B: Flagship-Level Coding in a 27B Dense Model](https://qwen.ai/blog?id=qwen3.6-27b)**（[来自](https://news.ycombinator.com/item?id=47863217 "Hacker News")）Qwen 对其最新开源权重模型给出了很高的说法：

> Qwen3.6-27B 交付了旗舰级的智能体编码性能，在所有主要编码基准上都超过了上一代开源旗舰 Qwen3.5-397B-A17B（397B 总参数 / 17B 激活的 MoE）。

在 Hugging Face 上 [Qwen3.5-397B-A17B](https://huggingface.co/Qwen/Qwen3.5-397B-A17B/tree/main) 是 807GB，而新的 [Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B/tree/main) 是 55.6GB。

我用 16.8GB 的 Unsloth [Qwen3.6-27B-GGUF:Q4_K_M](https://huggingface.co/unsloth/Qwen3.6-27B-GGUF) 量化版本试了一下，跑的是 `llama-server`，参数配方来自 [benob 在 Hacker News 上的留言](https://news.ycombinator.com/item?id=47863217#47865140)，之前先执行了 `brew install llama.cpp` 装好 `llama-server`：

```
llama-server \
    -hf unsloth/Qwen3.6-27B-GGUF:Q4_K_M \
    --no-mmproj \
    --fit on \
    -np 1 \
    -c 65536 \
    --cache-ram 4096 -ctxcp 2 \
    --jinja \
    --temp 0.6 \
    --top-p 0.95 \
    --top-k 20 \
    --min-p 0.0 \
    --presence-penalty 0.0 \
    --repeat-penalty 1.0 \
    --reasoning on \
    --chat-template-kwargs '{"preserve_thinking": true}'
```

第一次运行时，约 17GB 的模型被存到了 `~/.cache/huggingface/hub/models--unsloth--Qwen3.6-27B-GGUF`。

这里是对「Generate an SVG of a pelican riding a bicycle」这次请求的[记录](https://gist.github.com/simonw/4d99d730c840df594096366db1d27281)。对一个 16.8GB 的本地模型来说，这是很出色的结果：

![图 1：自行车有辐条、链条和形状正确的车架。车把有点脱开。鹈鹕的翅膀搭在车把上，腿弯曲得有些怪但踩到了脚踏板上，嘴形不错。背景细节令人愉快——半透明的云、飞鸟、草地、太阳。](articles/a31/images/a31-001.png)

`llama-server` 报告的性能数字：

*   读取：20 个 token，0.4 秒，54.32 token/秒
*   生成：4,444 个 token，2 分 53 秒，25.57 token/秒

再附一个「Generate an SVG of a NORTH VIRGINIA OPOSSUM ON AN E-SCOOTER」（此前[用 GLM-5.1 跑过](https://simonwillison.net/2026/Apr/7/glm-51/)）：

![图 2：霓虹灯、特拉华驱动器风格的数码插画，一只灰色的猫状生物戴着青色护目镜，夜间骑着一辆发光的青色未来摩托穿过黑暗的城市景观，长尾巴拖在身后，背景是亮着黄色窗户的剪影建筑，右侧有一轮发光的品红色月亮。](articles/a31/images/a31-002.jpg)

那次用了 6,575 个 token，4 分 25 秒，24.74 token/秒。
