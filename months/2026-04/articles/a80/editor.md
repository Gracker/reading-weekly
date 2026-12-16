本书编者说明（深度解析 Hermes Agent 如何实现“自进化”及其 Prompt / Context / Harness 的设计实践）

体裁：技术长文（微信公众号「阿里技术」；剪藏无个人署名）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（mmbiz 原尺寸）、Cubox 导出压平结构恢复（见下）与图中文字转写由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md；正文保留作者的英文配置、提示词与代码原文，未补译。

同源核对：同源核对：微信原站直接 GET 落到验证码页（wappoc_appmsgcaptcha），按已登记的来源止损处理，本次未重试、未绕过；正文以 Cubox 剪藏为准，未与原站逐字比对。published 留空。

结构恢复：删除剪藏头部装饰线；星号/数字续行合并为列表项；8 处缩进块（ShareGPT 与 JSONL 示例、CompressionConfig 配置片段、Memory 注入示例等）恢复为代码围栏；6 张被逐格换行的表格重建为 Markdown 表格（batch_runner 对比 3 列 4 行、奖励维度 3 列 4 行、两种压缩对比 3 列 7 行、@ 语法表 3 列 8 行、生命周期钩子 2 列 10 行、14 种错误分类 3 列 15 行）；转义字符还原；装饰分隔符转水平线。仅补结构，未改配置、代码与数值。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：正文信息图 3 张（images/02–04，1560×892 / 1424×520 / 1600×812，mmbiz 原尺寸）本地化并原位嵌回；social/01.jpg（1024×640）为「阿里技术」文章头图插画（平台封面，非正文信息图）。

图中文字转写（AI 辅助读图，按图面字面转写；原图见 images/ 对应文件，非作者原文）：

- images/a80-001.jpg：HERMES AGENT 架构图：Prompt / Context / Harness / Self-Evolution 四块。
- images/a80-002.jpg：项目介绍图：OPENSOURCE MIT LICENSE，"AN AGENT THAT GROWS WITH YOU"，说明为生活在服务器上的自治 agent。
- images/a80-003.jpg：路径一：自动 Skill 生成（日常运行时），标注每 10 轮对话自动触发、改变什么等。

转写限定：图中中文注释字号较小，未能逐字确认；文中 Hermes 内部文件路径与脚本名按原文保留，本次未在源码仓库逐项核对，也未执行任何命令。
