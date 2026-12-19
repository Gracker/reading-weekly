**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 67 字）、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令。中文源不造英文，不生成 translation.md。

- 来源与转换：2026-12-19 从 canonical_url 原页抓取（HTTP 200），读取 div.markdown-body，用 BeautifulSoup + markdownify 转 Markdown；首部重复标题并入 H1。
- 剪藏核对（清洗断言）：与 Obsidian 剪藏副本做归一化文本比对，非代码正文段落 20/20 命中（代码块剪藏被压平，以原页为准）。
- 配图：原文无配图。
- 原文缺陷与限定：文中“Retrofit 其实不用 withContext(Dispatchers.IO)”等判断属作者经验，未在示例工程中运行验证；代码为片段，未含 import 与完整上下文；原文“卡主线程”等用字按原样保留。
- 安全：未执行原文任何命令；未改源档、共享状态，未发布；accepted=0。
