# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2502.06975v1（2025-02-10，ICML 2025 立场论文版式），与 arXiv 最新版一致。arXiv 页面只标非独占分发许可。
- `original.md` 由 PDF 文本抽取重排，14 页中正文约 8 页，其余为参考文献。

## AI 辅助范围

- `translation.md` 来自 2026-07-03 的补译回填（模型未记录），覆盖摘要、1 到 6 节与「参考文献选录」。选录不是完整书目，本次在译文末尾补入原文全部参考文献（保留英文，编者补入），译文中的选录不删。
- `03-精读.md` 写于 2026-04-10，为「核心问题 / 创新点 / 关键实验数据 / 局限性 / 启示」结构。
- 篇首总结、本说明、图表转写由 AI 在本轮生成，读图路由同前。

## 精读稿质量核

- 精读把论文概括为五项属性（长期存储、显式推理、单次学习、实例特定、情境关联）、三类现有方法（上下文、外部、参数记忆）、四个研究方向（编码、检索、巩固、评测），与原文 §2 到 §4 一一对应。
- 精读「关键实验数据」一节引用的五篇文献（Fountas、Behrouz、Kirsten、Berglund、Gupta）都是原文引用的工作，精读已注明「以下数据引用均来自文献」，没有把它们写成作者的实验。
- 立场论文没有实验，正文对「RQ1 到 RQ6」没有编号，精读写的六个研究问题是指 §4 四个小节里列出的问题，原文未统一编号。

## 图表转写

**图 1　带情景记忆系统的 LLM Agent**

- 三个区域：LLM-based Agent、Interface、Environment
- Agent 区域：Parametric Memory → In-Context Memory；红色虚线框标 Episodic Memory，框住 External Memory 与红色箭头区域；标注 (a)、(b)、(c) 三条红箭头：(a) 外部记忆指向参数记忆，(b)(c) 是一条两端带箭头的斜线，分别指向 External Memory 与 In-Context Memory 下方
- Interface 区域：(I1) Actions、(I2) Feedback
- Environment 区域：(E1) Programs、(E2) Other Agents、(E3) Humans、(E4) Real world interface
- 黑色箭头：In-Context Memory → Actions → Environment；Environment → Feedback → In-Context Memory

**表 1　情景记忆与其他记忆形式的属性对比**

| 记忆类型 | 长期 | 显式 | 单次学习 | 实例特定 | 情境关联 |
|---|---|---|---|---|---|
| Episodic | ✓ | ✓ | ✓ | ✓ | ✓ |
| Procedural | ✓ | × | × | × | × |
| Semantic | ✓ | ✓ | × | × | × |
| Working | × | ✓ | ✓ | ✓ | ✓ |

表 2（三类记忆方法对照）为文本表格，数字与条目见译文。
