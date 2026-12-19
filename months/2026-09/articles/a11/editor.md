**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 77 字）、无配图（已核原页正文无 img）、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令或代码。英文源全文中译为 AI 翻译，未人工逐句校订。

- 来源与转换：2026-12-19 读取 canonical_url 原页（eli.thegreenplace.net）的 div.entry-content，用 BeautifulSoup + markdownify 转 Markdown；页首日期/标签条（div.panel）与页脚链接区不在正文，已剔除。

- 配图：原页正文无 img，无配图。

- 原文缺陷与限定：原文脚注在转换后成为无表头管道表（[1]/[2] 两行），内容与原文一致；文中 Rust 代码片段与外部链接未运行、未逐一核对；作者观点与对 Alexis King 原文的转述保持原文。 原文有笔误：脚注 1 中「This is not by mistakel these methods」（mistakel）与正文「validate the the path is absolute」（重复 the），均保留原文未改。

- 与剪藏核对/清洗断言：剪藏 2026-09-28-Rusty-thoughts-on-Parse-don-t-validate.md。清洗断言：非代码段落归一化后 29/44 命中（66%）；未命中多为剪藏把代码围栏压成单行反引号段落及链接/脚注写法差异，正文以原页为准。
