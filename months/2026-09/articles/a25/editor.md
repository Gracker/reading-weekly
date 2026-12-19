**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 60 字）、正文配图核对与本地化、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令。英文源全文中译见 translation.md，由 AI 翻译，未人工逐句校订，代码、命令与图中文字未译。

- 来源与转换：2026-12-19 canonical_url 经 curl 两次返回 429（Vercel Security Checkpoint），改用真实浏览器打开原页，读取 .PostsPage-postContent 转 Markdown，用 BeautifulSoup + markdownify 转 Markdown。
- 配图：正文配图 1 张（LessWrong 原文图，Cloudinary 地址），按文件头嗅探为 JPEG，本地化为 images/a25-001.jpg。
- 与剪藏核对：剪藏正文与抓取正文段落一致。
- 原文缺陷与限定：原文引用论文结果的段落（「To evaluate our proof-of-concept…」）在同一段中连续重复两遍，网页与剪藏均如此，属原作者正文重复，未删改；作者自述非网络安全专业，论文数据与结论未由编者独立核实。

- 清洗断言：剪藏正文非代码段落按归一化文本比对，28/30 段命中（93%；未命中为剪藏头部的标题/日期/阅读量等元数据行）。
