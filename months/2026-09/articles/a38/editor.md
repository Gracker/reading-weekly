**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 96 字）、正文配图下载与本地化核对、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令。中文源不造英文，不生成 translation.md。

- 来源与转换：2026-12-19 从 canonical_url 原页（https://juejin.cn/post/7681897078311108623）读取 SSR 的 div.markdown-body，用 BeautifulSoup + markdownify 转 Markdown；代码块保留原页语言标记（但原文标注与内容不符，如 shell 片段被标为 ini/lua/scss/sql/typescript，属原文标注，未改）。首部重复标题已并入文首 H1。
- 剪藏核对（清洗断言）：与 Obsidian 剪藏副本（2026-09-07-76818970-Android 系统启动机制七：进入 S.md）做归一化文本比对，正文非代码段落 73/80 段命中（91%）；未命中多为剪藏压平行内代码/加粗或原页与剪藏版本差异。
- 配图：正文配图 1 张（img_001.webp，按文件头嗅探为 WebP），已本地化。

- 原文缺陷与限定：源码基线为 Android 16 QPR2（android-16.0.0_r4，frameworks/base commit 45034f0663f960d9ee5fb0a101a4732b71f6…，原文即截断）；属系列第七篇，依赖前文；多处源码定位为 android.googlesource.com 跳转链接且部分截断；未编译或运行验证。
- 安全：未执行原文任何命令；未改源档、共享状态，未发布；accepted=0。
