这就是我为什么要买两台 DGX Spark。

RadixArk 已经放出 Qwen3.8-Flash-Next 的 Day-0 NVFP4 版本。

约 180B 总参数、48 层 MoE、512 个 Experts，支持文本、图片和视频输入，原生 262K 上下文。

BF16 版本约 360GB，NVFP4 压缩到 135GB，体积缩小约 2.7 倍。

单台 DGX Spark 只有 128GB Unified Memory，刚好差一点装不下。

双 DGX Spark 合计 256GB，终于进入这个模型真正舒服的运行区间，还能给 KV Cache、长上下文和推理框架留出空间。

而且这是 RadixArk + SGLang + NVIDIA Blackwell 的原生路线，不需要先等 GGUF 慢慢适配。

本地 Token 自由新阶段的门票已经到了。

接下来直接部署，然后和 DeepSeek V4 Flash 同硬件、同 Harness、同任务正面对比。 
https://t.co/1HfV8x1XUZ

---

> 链接预览（非作者正文）
>
> ![链接卡片](images/link-card.jpg)
>
> 原图转写：
> RadixArk  
> /Qwen3.8-Flash-Next-NVFP4  
> huggingface.co
>
> 仓库所有者 RadixArk，仓库名 Qwen3.8-Flash-Next-NVFP4，站点 huggingface.co。
