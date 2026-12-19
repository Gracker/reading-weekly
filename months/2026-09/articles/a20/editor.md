**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 61 字）、正文配图下载与本地化（按文件头嗅探扩展名，共 1 张）、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令或代码。英文源全文中译为 AI 翻译，未人工逐句校订。

- 来源与转换：2026-12-19 读取 canonical_url 原页（cl.cam.ac.uk 跳转至 www.cl.cam.ac.uk）。原页为 1990 年代手写 HTML，<p> 标签未闭合，用 html.parser 会得到错误嵌套，改用 lxml 解析后转 Markdown；表格用 markdownify 转管道表。

- 配图：原文正文 1 张图（iso-paper-a4a3.gif，A4/A3 比例示意图），已本地化为 images/a20-001.gif；页尾 Creative Commons 许可徽标（licensebuttons.net 88×31）属装饰性署名标识，未收；许可声明正文保留。

- 原文缺陷与限定：原文 created 1996-10-29、last modified 2025-12-08，source.json 的 published 取创建日期；原文表格大量使用 colspan/rowspan（如换算表左上表头），管道表无法表达，个别表头被压平为「fromto」，属转换限定；原文手写 HTML 中的注释与未闭合段落已由解析器修正；文中历史与标准细节未另行核对。

- 与剪藏核对/清洗断言：剪藏 2026-09-28-International-Standard-Paper-Sizes.md。清洗断言：非代码段落归一化后 111/119 命中（93%）；未命中多为表格与链接写法的差异。
