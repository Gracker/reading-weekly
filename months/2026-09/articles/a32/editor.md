**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 94 字）、正文配图下载与本地化核对、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令。中文源不造英文，不生成 translation.md。

- 来源与转换：2026-12-19 从 canonical_url 原页（https://juejin.cn/post/7681467854781202442）读取 SSR 的 div.markdown-body，用 BeautifulSoup + markdownify 转 Markdown；代码块保留原页语言标记（groovy/kotlin/xml/properties 等）。首部重复标题已并入文首 H1。
- 剪藏核对（清洗断言）：与 Obsidian 剪藏副本（2026-09-06-76814678-Android多渠道打包与Gradle构建优化实战.md）做归一化文本比对，正文非代码段落 160/160 段命中（100%）；未命中多为剪藏压平行内代码/加粗或原页与剪藏版本差异。
- 配图：正文无图片（原页与剪藏均无 ![] 引用，已核对）。

- 原文缺陷与限定：示例混用 Groovy 与 Kotlin DSL（如 settings.gradle.kts 片段），未标注适用 AGP/Gradle 版本；`variantFilter` 在 AGP 8+ 已被 androidComponents 取代，原文未说明；「8 分钟降到 3 分钟」等耗时结论未给项目规模与测量方法；文中代码未在本包运行验证。
- 安全：未执行原文任何命令；未改源档、共享状态，未发布；accepted=0。
