**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 69 字）、正文配图下载与本地化（按文件头嗅探扩展名，共 21 张）、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令或代码。中文源不造英文，不生成 translation.md。

- 来源与转换：2026-12-19 用浏览器读取 canonical_url 原页，取 SSR 后的 article.markdown-body，用 BeautifulSoup + markdownify 转 Markdown。

- 配图：原页正文 21 张截图（dumpsys 输出、日志、反编译界面等），已按出现顺序下载本地化为 images/a13-001.webp…img_021.webp，扩展名按文件头嗅探。

- 原文缺陷与限定：文中反编译片段、adb 命令与结论为作者原文，未在本机运行或核对；作者文末自述 IPM 服务作用尚未研究（原文限定）；文末作者公开的微信号为原文自带内容。

- 与剪藏核对/清洗断言：库存中同一 source_id 有 7 份剪藏（含重复与英文文件名 samsung-phantom-process-root-cause.md 一份），合并去重比对。清洗断言：非代码段落归一化后 60/69 命中（87%）；未命中多因剪藏把代码块压平。
