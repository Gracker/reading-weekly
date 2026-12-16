编者说明（深入源码：Hermes Agent 如何实现 "Self-Improving"）

体裁：中文技术文章（源码解读）；来源为 Cubox 剪藏（同一篇两次收藏，取较新 2026-04-26 一份，另一份作为 aliases 留在内部输入），canonical_url 见 source.json。

AI 辅助范围：篇首总结、本编者说明、图片本地化、Cubox 压平结构恢复与 OCR 图中文字初查由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md。

同源核对：本篇是 10 篇中唯一原站可达的一篇（HTTP 200，h1 与剪藏标题一致），已存 canonical/C141.html 供父核；正文仍以 Cubox 剪藏为底本，published 留空。其余 9 篇为微信验证码墙，按来源止损不再重试。

结构恢复：删除剪藏头部链接与分隔线；3 张被压平的表格还原（三次对比 4 列 4 行、设计取舍 3 列 8 行、使用门槛 3 列 7 行，均按原单元格、断言等值）；Python/目录树等缩进块还原为 40 处围栏代码并拆分 Cubox 粘连行；行内转义清理。部分小节标题（如「背景」「总览：三个子系统，一个闭环」）在剪藏中是纯文本行，保持原样未添加标题标记（压平等值前提），可用 canonical/C141.html 复核。全文 17452 字符。

图片：正文信息图 3 张（images/01–03），均由 mmbiz 原尺寸抓取并原位嵌回，无平台附带图。

图中文字转写（AI 辅助读图，按图面字面转写并受截图清晰度限制；原图见对应文件，非作者原文）：

- images/a85-001.png：GitHub Star 徽章「106k+ Stars」。
- images/a85-002.png：OpenRouter「App & Agent Rankings / Most Popular」榜单页截图，四张卡片为 OpenClaw、Kilo Code、Claude Code、Hermes Agent 及各自 tokens 用量；下方 Trending、Top Coding Agents、Top Productivity 列表含 +204%、+465% 等数字。
- images/a85-003.png：Memory（记住事实，MEMORY.md / USER.md）与 Skill（记住怎么做）闭环示意图，含「创建」「发现问题」箭头。

隐私核查：OCR 关键词扫出 images/a85-002.png "token" 14 次，人工确认是 OpenRouter 公开榜单页的 tokens 用量字样，非密钥，放行；images/01、03 无命中。3 图均无真实凭据、私人账号页或本机路径。

原文缺陷记录（未修改）：部分小节标题未带标题标记，保持原样。

转写限定：OCR 仅为辅助初查，小字与图表存在误识缺字，未逐格盲核；具体数值、代码与结论以原图及正文为准。
