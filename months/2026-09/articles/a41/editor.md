**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 100 字）、正文配图核对与本地化、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令。中文源不造英文，不生成 translation.md。

- 来源与转换：2026-12-19 curl 原页 SSR 的 #article-root .markdown-body（HTTP 200），用 BeautifulSoup + markdownify 转 Markdown。
- 配图：正文配图 4 张（均为 WebP，文件头嗅探确认），本地化为 images/a41-001.webp–img_004.webp；按原页正文顺序收图。
- 与剪藏核对：剪藏正文与抓取正文段落一致。
- 原文缺陷与限定：原页把所有代码块（Kotlin、Gradle 配置等）一律标为 bash，代码围栏按原页标注保留；文末标签链接为 `https://link.juejin.cn?target=`（空 target），保留原貌；`am memory-limiter` 相关行为与「Android 17 行为变更文档」为作者表述，未运行验证。

- 清洗断言：剪藏正文非代码段落按归一化文本比对，37/37 段命中（100%；未命中为剪藏头部的元信息/专栏名等，代码块文本不作比对）。
