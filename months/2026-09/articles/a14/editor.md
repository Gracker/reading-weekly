**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 82 字）、正文配图下载与本地化（按文件头嗅探扩展名，共 2 张）、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令或代码。中文源不造英文，不生成 translation.md。

- 来源与转换：2026-12-19 用浏览器读取 canonical_url 原页，取 SSR 后的 article.markdown-body，用 BeautifulSoup + markdownify 转 Markdown；代码块保留语言标注（kotlin）。

- 配图：原页正文 2 张配图（文首 0.png 与文中 1.png），已本地化为 images/a14-001.webp、img_002.webp。

- 原文缺陷与限定：图片 alt 为原页文件名（0.png/1.png），未补写图注；Kotlin 代码为示例，未编译运行；文章为作者对 Compose 状态建模的整理，无实测数据。

- 与剪藏核对/清洗断言：剪藏 2026-09-23-76678955-页面状态别只用Loading-Success-Error.md。清洗断言：非代码段落归一化后 121/143 命中（85%）；未命中多为行内代码与链接写法差异。
