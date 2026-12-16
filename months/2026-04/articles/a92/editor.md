本书编者说明（字节最火的开源Agent项目，如何思考Agent的自我进化？）

体裁：观点长文（微信公众号「Founder Park」转载，文中署作者 Daniel；剪藏 frontmatter 无署名）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（Cubox 代理 URL 解码回 mmbiz 原尺寸）、Cubox 导出压平结构恢复（见下）与图中文字转写由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md；节内英文引文保留原文。

同源核对：微信原站直接 GET 落到验证码页（captcha），Wayback Machine 无可用快照；按已登记的来源止损处理，正文以 Cubox 剪藏为准，未与原站逐字比对。published 留空。

结构恢复：删除剪藏头部链接与装饰分隔符转水平线；星号/数字加缩进续行合并为列表项；行内粘连的图片引用独立成块；公众号头部关注动图、文末推广图与二维码名片移入 social/（不计正文配图）。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：正文信息图 4 张（images/02、04、05、06），本地化后原位嵌回；social/ 下 6 张为平台附带图或 Cubox 卡片图。

图中文字转写（AI 辅助读图，按图面字面转写并受分辨率限制；原图见 images/ 对应文件，非作者原文）：

- images/a92-001.png：Model / Harness / Context 三层对照表；行包括 Form Factor（Model weights / Code / Configuration files）、粒度、更新成本、更新速度、人类可检查性等。
- images/a92-002.png：Continual Learning for AI Agents 分类图：更新模型权重（SFT/RL/LoRA，风险 catastrophic forgetting）、改进 agent 运行代码、更新系统提示词/工具/循环逻辑、基于 traces 做 harness search、更新记忆/指令/技能（可按 agent/user/org 分层）。
- images/a92-003.png：文件系统与 harness 循环示意图：Store all Logs to Filesystem → Propose Harness Code / Reasoning Eval Code → Evaluate → Traces / Score。
- images/a92-004.png：横向条形/柱状对比图：Meta-Harness 46.5%、Terminus-KIRA 28.5%、Letta Code 28.4%、Claude Code 28.0% 等基准分数（图面 OCR 局部栏名不清）。

转写限定：images/06 的部分基线名称与刻度过小，未逐项盲核；关键数字以原图及正文表述为准。文中英文引文与术语保留原文，未逐条补译。
