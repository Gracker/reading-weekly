**编者说明（AI 辅助整理）**

正文取自本地归档的 AWS Graviton Getting Started 仓库 perfrunbook 页面 Markdown（debug_hw_perf.md，main 分支），2026-12-18 从归档转出。原文是持续更新的仓库文档，没有发表日与单一作者，published 留空、author 记为文档所属项目。篇首中文总结由 AI 撰写（含标点 90 字）。英文源全文中译见 translation.md：由 AI 按原文逐段翻译，未人工逐句校订；代码块、命令、PMU 事件名与表格保留原文（代码块内的英文注释也未译）。

原文缺失与本次补齐：
- 归档目录缺少正文第 3 步引用的图片（归档中无 images/ 目录）；本次按仓库实际路径 `perfrunbook/images/aperf-examples/pmu_events_page.png` 从 github raw 取回（1,038,785 字节，PNG 3440×1865），存为 images/a75-001.png，正文引用改为本地路径。

原文缺陷与限定：
- 首行 `Graviton Performance Runbook toplevel` 为仓库内相对导航链接，照录。
- 第 4 步示例输出包含一段字符画时序图，属终端输出，原样保留未译。
- 文中「请转到第 6 节」等指向 `./optimization_recommendation.md` 的相对链接为原仓库结构，本包未收该文件。
- 文中实例规格、内核版本与 PMU 支持表为抓取时的仓库内容；示例命令未执行。
