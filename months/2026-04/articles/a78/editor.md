本书编者说明（深度解析 Claude Code 在 Prompt / Context / Harness 的设计与实践）

体裁：技术长文（微信公众号「阿里技术」；正文以「阿里妹导读」开头，剪藏无个人署名）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（mmbiz 原尺寸）、Cubox 导出压平结构恢复（见下）与图中文字转写由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md；正文保留作者的英文提示词原文与大段英文引文，未补译。

同源核对：同源核对：微信原站直接 GET 落到验证码页（wappoc_appmsgcaptcha），按已登记的来源止损处理，本次未重试、未绕过；正文以 Cubox 剪藏为准，未与原站逐字比对。published 留空。

结构恢复：删除剪藏头部装饰线与遗留的 HTML 注释占位；星号续行合并为列表项；11 处缩进的提示词/代码/示例块恢复为 text 围栏；钩子机制表（生命周期 | 钩子名称 | 触发时机，14 行数据，合并单元格按原行序还原为空格首列）重建为 Markdown 表格；转义字符（\~、\<、\>、\| 等）还原；装饰分隔符转水平线。仅补 Markdown 结构，未改命令、代码与数值。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：正文信息图 3 张（images/02–04，640×272 / 1162×310 / 1164×756，mmbiz 原尺寸）本地化并原位嵌回；social/01.jpg（1024×640）为「阿里技术」文章头图插画（平台封面，非正文信息图）。

图中文字转写（AI 辅助读图，按图面字面转写；原图见 images/ 对应文件，非作者原文）：

- images/a78-001.jpg：Claude Code 三层示意图：顶部 Claude Code 图标分出 Prompt、Context、Harness 三张卡片。
- images/a78-002.jpg：Claude Code 终端截图，用户输入「帮我写一个工具类」，界面提示 "Claude Code has switched from npm"。
- images/a78-003.jpg：3×3 ASCII 宠物图，名称依次为 CAT、DRAGON、OCTOPUS、OWL、PENGUIN、TURTLE、SNAIL、GHOST、AXOLOTL。

转写限定：图片内小字号标注与终端截图的完整输出行未能逐字确认；文中引用的大量 Claude Code 提示词与代码示例本次未在真实仓库核对，也未执行任何命令。
