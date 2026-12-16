本书编者说明（深度拆解 Hermes Agent 的记忆系统：它如何修正 OpenClaw 的误区）

体裁：中文译文/解读（微信公众号译文，原作者 Manthan Gupta，原文 I Read Hermes Agent's Memory System, and It Fixes What OpenClaw Got Wrong；剪藏 frontmatter 无署名）。

AI 辅助范围：篇首总结、本编者说明、图片本地化、Cubox 导出压平结构恢复（表格、列表、代码围栏）由 AI 辅助完成；译文文字未改写。中文源（译文），不造英文，无 translation.md。

同源核对：微信原站直接 GET 落到验证码页，按已登记的来源止损处理，正文以 Cubox 剪藏为准；原文为 X 长文（引用链接指向 x.com），未另行抓取比对。published 留空。

结构恢复：删除剪藏头部「---」；「*** ** * ** ***」转水平线；压平的文件/用途/限制表恢复为 Markdown 表格（断言文本相等）；「1.」与缩进正文合并为有序列表；「*」+「•」两层列表合并为单层无序列表；系统提示词结构清单与记忆渲染示例恢复为 ```text 围栏。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：6 张配图（images/01–06）本地化并原位嵌回，无平台附带图。

图中文字转写（AI 辅助读图，按图面字面转写并受分辨率限制；原图见 images/ 对应文件，非作者原文）：

- images/a77-001.jpg：标题图「不是一套记忆，而是四层记忆」，列出提示词记忆与会话存档两栏。
- images/a77-002.jpg：四层记忆示意（热记忆/提示词层、冷记忆/会话历史、过程记忆/技能 等）。
- images/a77-003.jpg：Hermes 提示词缓存结构示意（[0] 身份 … [4] MEMORY.md、[5] USER.md 等）。
- images/a77-004.jpg：冷热分离示意（小记忆常驻、大历史交给 SQLite 检索）。
- images/a77-005.jpg：session_search 摘要与主模型交互示意。
- images/a77-006.jpg：Hermes 与 OpenClaw 记忆存放位置对比。

转写限定：示意图中的手绘小字 OCR 局部失真，仅按可读标签转写。
