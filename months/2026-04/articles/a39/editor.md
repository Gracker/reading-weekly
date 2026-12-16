# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2504.15228v2（2025-05-16），与 arXiv 最新版一致；CC BY 4.0。
- `original.md` 由 PDF 文本抽取重排；附录 A 的提示词与附录 B 的 trace 以文本形式保留，原有缩进与编号以 PDF 为准。算法 1 的两页裁片命名为 `table-1.png`（算法框）与 `table-1-p6.png`（表 1），后者是各迭代性能表。

## AI 辅助范围

- `translation.md` 来自 2026-07-04 的补译回填（模型未记录），覆盖摘要、1 到 6 节、附录 A 到 D 与「参考文献（选取）」。本次在译文末尾补入原文全部 48 条参考文献（英文，编者补入）。
- 译文末尾「附录 B 补充：示例 Trace 详细解析」核对后确认是原文附录 B 两段 trace 的翻译（如 agent_b8845adf 的执行树），标题中的「分析」是译者用词，内容没有添加评论，保留。
- `03-精读.md` 写于 2026-04-11，十段式。
- 篇首总结、本说明、图表转写由 AI 在本轮生成，读图路由同前。

## 精读稿质量核

- 数字核对：17% 到 53%（SWE-Bench Verified 随机 50 题子集）、效用函数权重 0.5 / 0.25 / 0.25、成本上限 10 美元、超时 300 秒、每题成本 1.91 → 1.70 美元、每题时间 130.2 → 114.5 秒、o3-mini 单独 AIME 87% 与 GPQA 79%、15 轮约 7,000 美元，均与原文一致。
- 精读 5.2 的迭代表（0.17 / 0.22 / 0.38 / 0.47 / 0.53 / 0.51）对应表 1 的数值列。
- 精读「7.4 推理模型冲突（未验证的假设）」把作者的怀疑标为假设并指出缺消融，这个判断成立：原文只给了 trace 观察。
- 附录 D 的 14 项改进描述在精读 4.5 节逐条对应。精读写迭代 9 的 AST Symbol Locator 让 SWE-Bench 从 27% 跳到 47%，表 1 该列第 8 行为 0.27、第 9 行为 0.47，数值可查；列名以表 1 表头为准。

## 图表转写

**图 1　Meta Agent Loop**

- 三个面板：Agent 0（Base Code）、Agent 1（Agent 1 Code）、Agent 2（Agent 2 Code），每个面板右侧都是 Benchmarks：Bench 1、Bench 2、Bench 3
- 底部括号标签：Base Agent（只括 Agent 0）、Best Agent 0, 1（括 Agent 0 与 1）、Best Agent 0, ..., 2（括三个）
- 蓝色箭头从每个括号标签指向下一个 Agent，箭头旁竖排「Meta-Improvement」；最右以省略号表示继续

**图 3　各迭代性能曲线**

- 纵轴 Utility（刻度 0.55 到 0.7），横轴 Agent Iteration（0 到 14）
- 图例：Mean Utility、Best Utility So Far、95% Confidence Interval
- 五处标注：'Smart Edit' Tool（约迭代 1）、Code Context Summarization（约 5）、File Edit Verification（约 7）、AST Symbol Locator（约 9）、Hybrid Symbol Locator（约 14）

图 2（上下文窗口示意）、图 4（框架饱和）与算法 1、表 1 的内容见译文与图片。
