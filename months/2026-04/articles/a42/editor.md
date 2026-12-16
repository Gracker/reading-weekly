# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2404.07972v2（2024-05-30），与 arXiv 最新版一致；CC BY 4.0。51 页中正文约 22 页，其余为附录与参考文献。
- `original.md` 由 PDF 文本抽取重排；附录 D 的示例代码块以文本形式保留，代码缩进以 PDF 为准。35 张图表按页面区域截取，附录里的截图类图（图 10、11、12、14、16 到 21）分辨率有限。

## AI 辅助范围

- `translation.md` 来自 2026-07-08 的补译回填（模型未记录），分两部分：前半是正文与附录的逐节翻译，后半「论文正文逐段补充翻译」是对若干小节的再译。两部分有重叠，内容一致，本次保留未合并；「完整参考文献列表」已含全部条目，未再补入。
- `03-精读.md` 标注「精读完成日期 2026-07-08（修复版），初次精读 2026-04-14」，所收的是 7 月重写稿，十段式。
- 篇首总结、本说明、图表转写由 AI 在本轮生成，读图路由同前。

## 精读稿质量核

- 数字核对：369 个 Ubuntu 任务、43 个 Windows 任务、134 个评估函数、30 个不可行任务、约 1800 人时、人类 72.36%、GPT-4（a11y 树）12.24%、单应用 13.74% 对多应用 6.57%、a11y 树 90 分位 6343 token、窗口扰动 50.79% → 36.5% / 25.39% / 15.04%（28 个任务）、Ubuntu 4.88% 对 Windows 2.55%、相关系数 0.7、550 个失败样本，均与原文一致。
- 精读内部对工作流任务成功率有两处数字：5.2 节写「最高仅 7.56%（GPT-4o, a11y tree）」来自表 5 的单元格，结论一节写「多应用 6.57%」来自 §1 与 §5.1 对表 6 的描述（「the highest performance of the baseline agent is only 6.57%」）。两个数都出自原文，表 5 与表 6 的口径不同，原文没有解释差异，精读也没有说明。
- 精读「额外局限」写「macOS 仅 43 个」，不对。43 是 Windows 分析集的任务数，基准不含 macOS；同篇 3 节写「43 个 Windows 任务」是对的。此处是精读稿自身的前后矛盾，未改原文，在此记录。
- 精读「9 可复现检查清单」写 temperature=1.0、top_p=0.9、max_steps=15、max_time=30min，这些值出自附录 C.1。

## 图表转写

本篇图表多，以下转写正文最关键的三张，其余见译文与图片：

**图 1　OSWorld 概览**

- 上排示例任务指令：Task instruction 1: Update the bookkeeping sheet with my recent transactions over the past few days in the provided folder.
- 左侧截图是记账表（列：Description、Category、Type、Amount、Balance；六行收支，余额 850 → 1350 → 1290 → 1590 → 890 → 790），中排是收据窗口，右排是更新后的表格；截图里的菜单与工具栏文字不可辨。
- 下方系统示意图：Agent 与 Coordinator 之间 observations / actions；Coordinator 通过 vmrun commands、Flask commands 控制 Virtual Machine Controller 与 Task Manager，回传 screen capture、accessibility tree 与 status, files, infos；右端 evaluation scripts。

**图 2　环境基础设施**

- 左上 Config 框（JSON）：instruction 为「Please update my bookkeeping sheet with the recent transactions from the provided folder, detailing my expenses over the past few days.」；config 含 download（my_bookkeeping.xlsx、receipt_0.jpeg 等）与 open（/home/user/Desktop/my_bookkeeping.xlsx）；evaluator 含 postconfig activate_window（my_bookkeeping.xlsx - LibreOffice Calc）、result vm_file、expected cloud_file（my_bookkeeping_gold.xlsx）、func compare_table、options rules sheet_fuzzy（RNSheet1 对 ENSheet1，range A1:A8 …）。
- 示意图节点：Agent、Coordinator、Simulator、Virtual Machine Controller、Task Manager（Set-up、Set-up …）、vmrun commands、Flask commands、screen capture、accessibility tree、status, files, infos、reward。

**表 5　基线 LLM 与 VLM 智能体在 OSWorld 上的成功率（按任务类别，节选）**

| 输入 | 模型 | OS | Office | Daily | Profess. | Workflow | Overall |
|---|---|---|---|---|---|---|---|
| A11y tree | GPT-4 | 20.83% | 3.58% | 25.64% | 26.53% | 2.97% | 12.24% |
| A11y tree | GPT-4o | 20.83% | 6.99% | 16.81% | 16.33% | 7.56% | 11.36% |
| A11y tree | Qwen-Max | 29.17% | 3.58% | 8.36% | 10.20% | 2.61% | 6.87% |
| Screenshot | Gemini-ProV | 8.33% | 3.58% | 6.55% | 16.33% | 2.08% | 5.80% |
| Screenshot | GPT-4V | 12.50% | 1.86% | 7.58% | 4.08% | 6.04% | 5.26% |
| Screenshot | Claude-3-Opus | 4.17% | 1.87% | 2.71% | 2.04% | 2.61% | 2.42% |

其余行（Mixtral-8x7B、Llama-3-70B、GPT-3.5、Gemini-Pro、Gemini-Pro-1.5、CogAgent、Screenshot+A11y 与 SoM 设置）见 `table-5.png`。

## 译文密度提示

正文汉字数与英文词数之比约 0.98，偏低的原因是英文侧含附录 D 的大量示例代码与表格文字。译文分「逐节翻译」与「逐段补充翻译」两部分，有重叠；抽查 §4.2 与 §5.1 的数字讨论，内容与原文一致，但段落粒度比原文粗。
