# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2603.15954v1（2026-03-16）。arXiv 当前最新为 v2，本地未收；本包按 2026-04 归档的 v1 整理。CC BY 4.0。
- `original.md` 由 PDF 文本抽取重排。表 5、表 6（跨页，分 `table-6.png` 与 `table-6-cont.png` 两张）、表 7 以及附录图 6 到 9 的图注与正文同字号，自动裁切失败，按页面区域手工截取；图 6 与 7、图 8 与 9 各合并为一张。

## AI 辅助范围

- `translation.md` 来自 2026-07-05 的补译回填（模型未记录），覆盖摘要、1 到 5 节、局限性、伦理考量、附录 A、B 与「参考文献（主要）」。本次在译文末尾补入原文全部参考文献（英文，编者补入）。
- `03-精读.md` 写于 2026-04-13，为「核心问题 / 创新点 / 关键实验解读 / 局限 / 启示」结构。
- 篇首总结、本说明、图表转写由 AI 在本轮生成，读图路由同前。

## 精读稿质量核

- 数字核对：350M HellaSwag 49.16 对 LFM2 49.00、2k 上下文 TTFT 0.91 秒对 2.18 秒、decode 123.71 对 48.52 tok/s；650M PIQA 64.77 对 Qwen3 0.6B 43.14、4k TTFT 7.56 对 8.60；1.4B ARC-c 72.26 对 Llama3.2 1B 38.28、decode 50.48 对 39.01；表 7 的 MMLU 35.37 对 33.00、HumanEval 46.34 对 37.80，均与原文一致。
- 精读「创新点 2」写 1.4B 为 16 层、hidden size 2048，表 5 可查；「200k 词汇量」原文为 202k，精读取整。
- 精读「关键实验解读」有三处与表 6 不符，读表以图片为准：
  - 350M 的「2k 上下文 TTFT 0.91 秒」：0.91 是 1k 的 TTFT，350M 在 2k 是 2.78 秒，LFM2 350M 在 2k 是 2.18 秒，这一档 Flash 反而更慢。
  - 350M 的「decode rate 123.71 对 LFM2 48.52」：123.71 是 Gemma3 270M 的 1k decode，48.52 是 LFM2 700M 的 Avg 分；Flash 350M 的 1k decode 是 165.56，LFM2 350M 是 147.54。
  - 650M 的「4k 上下文 TTFT 7.56 秒对 8.60」：7.56 出现在 Flash 650M 行的 NQ 列，不是 TTFT。

## 图表转写

**图 2　两阶段 OD-LLM 设计流程**

- 左侧 Pruning-based Sampling：预训练模型 a₀（自上而下 LM Head、MLP、Attn、Embedding，标 ×L），按 (d_L, d_ffn, d_model, P_attn) 剪枝，Calib. Metrics 经 Ax（w/ BO），得到采样模型 a_j（×d_L，中间层标 Full/Skip/SWA）
- Stage 1 Latency Modeling：a₀ → Ax → Measure Latency（CHEAP!）→ a₁…aₙ → Latency Model (Func of Arch)
- Stage 2 Latency-Accuracy Pareto Frontier Learning：用延迟模型，按 Latency & Quality 权衡，Improved latency tradeoffs，得到 a'₁…a'ₙ，Train
- 右下小图：纵轴 Accuracy↑，横轴 Latency↓，虚线 Pareto-frontier

**图 3　延迟-准确率 Pareto 前沿**

- 纵轴 prefill_rate (tok/s) ↑（0 到 1200），横轴 loss ↓（0.5 到 0.65）
- 图例 Pareto Frontier；色条 Trial index（0 到 200）

**表 6　各端侧规模模型的质量与效率对比（首行）**

| 模型 | HellaSwag | BoolQ | PIQA | SocialIQA | TQA | NQ | ARC-c | ARC-e | WinoG | Avg | TTFT 1k | 2k | 4k | Decode 1k | 2k | 4k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemma3 270M | 41.38 | 58.17 | 68.34 | 39.71 | 15.44 | 4.04 | 29.0 | 57.32 | 53.59 | 40.77 | 0.99 | 3.13 | 5.64 | 123.71 | 82.85 | 52.40 |
| LFM2 350M | 49.00 | 64.37 | 69.48 | 35.01 | 14.97 | 4.96 | 24.54 | 66.04 | 55.96 | 44.92 | 0.84 | 2.18 | 4.52 | 147.54 | 96.09 | 63.60 |

MobileLLM-Flash 三行与其余基线见 `table-6.png`、`table-6-cont.png`。

## 译文密度提示

正文汉字数与英文词数之比约 1.4，但 §4.2 是压缩译法：原文按 350M、650M、1.4B 三档逐段比较 TTFT 与 decode 的段落，译文合并成几段要点，部分逐模型的比较句没有译出。父验时请抽查 §3.3 到 §3.5 与 §4.2 的段落覆盖，决定是否需要补译。
