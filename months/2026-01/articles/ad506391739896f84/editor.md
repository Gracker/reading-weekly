# 编者说明与原图转写

以下按原文图序排列。方括号中的缺字标记和图面位置说明由编者添加。

第 1 节的评测图可与 Anthropic 原图比对。第 8 节链接指向 Browser Use 的项目页，现有页面没有提供能核清水印的同版双栏图。

## 图 1

按 4584 × 2580 的原图核对：任务包含输入、成功标准、评分器和指标。一次试验对应一次执行，轨迹是完整记录。评分器分别评价表现的各个方面。

![同帧大图（4584 × 2580）](images/01-source.png)

【顶部标题】
Components of Evaluations for Agents

【外层框】
Evaluation harness

【内层框】
Evaluation suite

【左侧 Task 框】
Task Fix authenticated bypass when...

Graders
deterministic_tests    llm_rubric    state_check    tool_calls

Tracked metrics
n_turns    n_toolcalls    tokens    latency

Trials

Trial #4
Trajectory
messages, tool_calls, reasoning...

【中间 Task 框】
Task
...

【右侧 Task 框】
Task

【右侧独立框】
Agent harness

【底部左框】
Outcome
Final environment state

【底部中框】
Grader evaluate
Trajectory + outcome → scores

【右下图例】
Task = inputs + success
criteria + graders + metrics

Trial = one execution
Trajectory = full record

【图例底行】
Graders score aspects
of performance

可见范围：公众号 720 × 405 版水印与图例重叠；原作者图没有这层水印。图例可核，不能反推水印字样，不影响评测定义。

## 图 4

图中将「逐步增加能力」与「先提供完整能力，再根据安全和评测限制范围」并列。表格按左右两列分别往下读。

| 左列 | 右列 |
|---|---|
| TRADITIONAL | THE INVERSION |
| Start small | Start with everything |
| ↓ | ↓ |
| click() | FULL CAPABILITY |
| type() | CDP + Extensions |
| scroll() | + Raw JS |
| | + Everything |
| ↓ | ↓ |
| Carefully expand | Restrict based on |
| | safety / evals |
| ↓ | ↓ |
| click() | SAFE SUBSET |
| type() | |
| scroll() | (still complete) |
| screenshot() | |
| ... | |
| ↓ | ↓ |
| Fight the model | Scale with better models |

可见范围：同源 662 × 680 图右下角仍有灰字，右列末行按可辨轮廓记录，不作逐字保证。不影响两种路径的区别。
