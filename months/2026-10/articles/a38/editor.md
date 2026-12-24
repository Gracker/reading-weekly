原作：Dan Williams、Milo Craun、Michael V. Le、Julian Stephen、Salman Ahmed、Hani Jamjoom，[Towards Safe Agentic AI Performance Engineering](https://doi.org/10.1145/3766882.3767179)，PACMI ’25，第 63–68 页。[作者存档](https://people.cs.vt.edu/djwillia/papers/pacmi25-agentic.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。阅读精选编者借助 AI 整理双栏、调整图表位置、翻译正文和图表。原图和原表由论文页面裁出，书目保留原文。

这是一篇立场论文。实验在本地笔记本上进行，研究人员负责执行命令。表 1 的 2–4 秒指异常的 `fsync` 延迟。作者给出了改法，没有报告修复后快了多少。第 4 节是对系统的设计建议，实验没有验证无人值守的生产环境是否安全。
