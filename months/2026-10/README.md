# Gracker文章精选-2026-第十期

Pi 把旧对话换成摘要，为什么刚说过的话还得重新计算？Giles Thomas 给模型的输入端和输出端各做了一次「瘦身」，省下的参数差不多，测试损失却朝相反的方向变化。

## AI 洞察与实践

01 · [从零开始理解上下文压缩（How Compaction Works in Pi）【译】](https://x.com/i/article/2106559618654908417)

Pi 把较早的对话写成交接摘要，给后续请求腾出空间。小墨同学的译文解释了为什么近期消息原样保留，服务端却可能要重新计算。

02 · [Fun with low-rank vocab matrices (and a bonus test loss reduction?)](https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices)

同样省下约 3,200 万个参数，Giles Thomas 的小模型只压缩输入嵌入时，测试损失下降；只压缩输出头时，损失上升。输入端只试了两个随机种子，其中一次的改善可能只是噪声。

十月共审阅 208 条候选，收录 2 篇。另有 165 篇留作备选，21 篇未采用，19 篇因重刊许可未核清暂缓，1 篇为内部调研，不公开。

长代码和公式可在行内横向滚动。

EPUBCheck 5.4.0：0 错误，0 警告。

`Gracker-2026-10.epub` · 821932 字节  
SHA-256：`9eec81a1580454a7ad404718371bc9a456cf9c8e9657057f4796f461e8cff317`
