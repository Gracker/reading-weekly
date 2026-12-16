本书编者说明（「万字长文」讲透 KV Cache 原理、工程与选型）

体裁：技术长文（微信公众号「泛函的范」；剪藏无个人署名）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（mmbiz /0 原尺寸）、Cubox 导出压平结构恢复（见下）与图中文字转写由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md；摘要中重复的一段原文按剪藏原样保留。

同源核对：微信原站直接 GET 落到验证码页（captcha），无 Wayback 快照；按已登记的来源止损处理，正文以 Cubox 剪藏为准，未与原站逐字比对。published 留空。

结构恢复：删除剪藏头部链接；星号/数字续行合并为列表项；9 处被压平的表格（挑战、配置、方案对比、方法、精度、量化、存储层、场景等）重建为 Markdown 表格，合并单元格按原行序还原；装饰分隔符转水平线；缩进文本示例恢复为 text 围栏。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：正文信息图 13 张（images/01–13，均为 1376×768 或 1316×1600 原尺寸）本地化并原位嵌回；social/ 下 2 张为 Cubox 卡片图。

图中文字转写（AI 辅助读图，按图面字面转写；原图见 images/ 对应文件，非作者原文）：

- images/a71-001.png：Attention 计算示意：Query 始终只有 1 个 token，Key/Value 随步数线性增长，无缓存为 O(T²)。
- images/a71-002.png：第 1–4 步对比：无缓存（重复计算）与有 KV Cache（增量追加）。
- images/a71-003.png：KV Cache 显存占用与模型权重对比（128K 上下文，FP16，A100 80GB 上限）；LLaMA-2-7B 标注 KV Cache = 4.5× 权重，另有 LLaMA-3-8B/70B、DeepSeek-V2(MLA) 等条。
- images/a71-004.png：传统连续分配的内部/外部碎片对比 PagedAttention 分页管理（Block Size = 16 tokens，碎片率 < 4%）。
- images/a71-005.png：RadixAttention 基于 Radix Tree 的前缀 KV Cache 复用与最长前缀匹配。
- images/a71-006.png：Mooncake 的 Prefill/Decode 分离架构与集群示意。
- images/a71-007.png：MHA→GQA→MLA 演进：KV Cache 约占 100% / 25% / ~7%（图面标注）。
- images/a71-008.png：MLA 推理流程：Prefill 低秩压缩、缓存潜变量、Decode 阶段即时还原（512 dims / 64 dims 等标注）。
- images/a71-009.png：三种 Token 驱逐策略对比：H2O（累计分数，保留 Heavy Hitters + 近期窗口）、StreamingLLM（Sink + 滑动窗口）、SnapKV（Query 预测式压缩）。
- images/a71-010.png：Key 与 Value 统计特性差异：Key 在 channel 维差异大（需 per-channel 量化），Value 在 token 维差异大（需 per-token 量化）。
- images/a71-011.png：KV Cache Offloading 存储层级：GPU HBM、CPU DRAM、NVMe 的容量/带宽/延迟对比。
- images/a71-012.png：KV Cache 优化选型全景图（按瓶颈分支到 GQA、PagedAttention、StreamingLLM/SnapKV 等）。
- images/a71-013.png：选型决策流程图：按主要瓶颈（并发吞吐、重复前缀、大规模集群、模型 KV 占用、迁移成本等）分支选择方案。

转写限定：图中部分公式下标与坐标刻度在缩略分辨率下 OCR 不清，未逐字盲核；具体数值与公式以原图和正文为准。文中引用论文列表保留原文，未改。
