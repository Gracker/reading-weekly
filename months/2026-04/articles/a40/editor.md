# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2507.16853v1（2025-07-21，ICML 2025 版式），与 arXiv 最新版一致；CC BY 4.0。
- `original.md` 由 PDF 文本抽取重排；图 7 到 14 是手机界面截图与知识列表，按页面区域截取。

## AI 辅助范围

- `translation.md` 来自 2026-07-05 的补译回填（模型未记录），覆盖摘要、1 到 6 节、附录 A 到 G。参考文献原为「节选主要引用」加「补充（续）」两段，本次在译文末尾补入原文全部参考文献（英文，编者补入），并去掉译文末尾的「图表索引」过程段。
- `03-精读.md` 写于 2026-04-12，为「核心问题 / 创新点 / 关键实验数据 / 局限 / 启示」结构。
- 篇首总结、本说明、图表转写由 AI 在本轮生成，读图路由同前。

## 精读稿质量核

- 数字核对：AndroidWorld 62.9%、AndroidLab 44.2%、V-Droid 59.5% 与 38.30%、Agent-S2 54.3%、Qwen2.5-VL-72B 单体 35.0%、子目标成功率 50.01% 对 35.02%、消融 49.5% → 62.9%、纠正率 30.51%、误判率 7.02%、困难任务 13.7% → 31.6%、阈值 -0.001 时省略 85% 反射、成功率下降不到 1.5%，均与原文一致。
- 精读写「V-Droid（38.3%）」用了四舍五入，表 3 原值 38.30。
- 精读「创新点 1」写 Action Reflector「基于置信度阈值触发」，原文 §3.2 的触发条件是该步动作类型置信度低于阈值；表述一致。

## 图表转写

**图 1　MobileUse 概览**

- 左上 Proactive Exploration：Weather（setting / open / back）、APPs（open / back）、Browser（search / back / text）；轨迹 Traj: (s1, a1, s2, a2, …, s^{n-1}, a^{n-1}, s^n)；下方 Action agent、Critic agent、Knowledge、Summary agent；输出 Common Knowledge 与 User-Instruction
- 顶部 Mobile Environment：s^t、a^t、s^{t+1}，旁标 Reflection on demand
- 主体 Autonomous Mobile Operations：operator、action、observation、reflection feedback、progress summary；右侧 progressor 面板有 previous progress 与 updated progress 两张清单
- Hierarchical Reflection 三层：action reflection（visual enhance；Recent trajectory s^i, a^i, r_a^i … s^t, a^t, r_a^t；红字 Rule-base: repeat action cycle?）、trajectory reflection（Task trajectory s^1, a^1, r_a^1 … s^n, a^n；红字 Finish ?）、global reflection
- 手机截图内的小字多数不可辨，不转写。

**图 2　分层反思架构**

- 五行标签：Interaction Histories、Visual Enhancement、Trigger Conditions、Hierarchical Reflection、Feedback Output
- 触发条件三列：置信度 ≤ θ ?（符号上带帽子，具体字符不清）、Repeated Screen? / Repeated Action? / Accumulated Errors?、a^n_type = terminate ?
- 对应三层 Reflector：Action、Trajectory、Global；输出 r_a^0、r_t^t、r_g^n
- 图注：Action Reflector 作用于单步给出即时反馈；Trajectory Reflector 看最近轨迹保证推进；Global Reflector 看整段历史验证任务是否完成。

**表 2　AndroidWorld 成功率（%）**

| 组别 | 方法 | 模型 | SR |
|---|---|---|---|
| Single Agent | InfiGUIAgent | InfiGUIAgent-2B | 9.0 |
| | Gemini | Gemini-1.5-Pro | 22.8 |
| | Aguvis | Aguvis-72B | 26.1 |
| | Claude | Claude Computer-Use | 27.9 |
| | GPT-4o | GPT-4o | 34.5 |
| | Qwen2.5-VL | Qwen2.5-VL-72B-Instruct | 35.0 |
| | UI-TARS | UI-TARS-72B-SFT | 46.6 |
| | V-Droid | V-Droid | 59.5 |
| Multi-Agent | UGround | GPT-4o + UGround | 32.8 |
| | Aguvis | GPT-4o + Aguvis-7B | 37.1 |
| | Aria-UI | GPT-4o + Aria-UI | 44.8 |
| | AndroidGen | GPT-4o | 46.8 |
| | Agent-S2 | Claude-3.7-Sonnet + UI-TARS-72B-DPO | 54.3 |
| | MobileUse | Qwen2.5-VL-72B-Instruct | 62.9 |

其余表（表 1 符号、表 3 到 6）数值可由正文核对，见译文与图片。
