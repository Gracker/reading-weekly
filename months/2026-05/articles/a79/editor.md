# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2605.06894v1（28 页，SHA-256 `a61619af595c8b97f0eeebb93488daff78c387d1060922731d05c36539f8da14`），arXiv 首次提交日期 2026/05/07，arXiv 页面标注许可 http://creativecommons.org/licenses/by/4.0/。arXiv 最新版为 v1（2026-05-07），与所收一致。原档没有 02-翻译.pdf，只有 02-全文翻译.md（metadata 记录 2026-06-23 remediation，翻译模型 deepseek-chat）。
- `original.md` 由 `01-paper.pdf` 文本抽取而来，按 PDF 内容流顺序保留双栏阅读顺序与 `[Source page N]` 页码标记；公式、代码与表格以文本形式呈现，排版以 PDF 为准。作者原文未改动，只做了行合并与连字符拼接。
- 中译取自原档 `02-全文翻译.md`（SHA-256 `e32bac938fe1eb5d84f7cc589eb23afc91f0e2c9efa3e2a980f62899469e6e5f`），为原档已有的 Markdown 全文译稿（deepseek-chat 生成），本轮原样转存、NFKC 归一，并按中文图注嵌入同一份原图；未润色、未扩译。

## AI 辅助范围

- `translation.md` 由原档 AI 全文机译（deepseek-chat）生成，本轮只做文本层转存、NFKC 归一与按图注配图；未润色、未改译。
- 篇首总结（`summary.md`）与本说明由 AI（本轮 worker，deepseek-flash）依据论文摘要与首页写成，含标点 72 字。
- `03-精读.md` 为用户原档笔记，未纳入本包，本轮也未逐条核对其中的数字与论断。

## 已记录、未修改的译稿缺陷

- 原档 `02-全文翻译.md` 为 AI 全文机译（deepseek-chat），本次原样采用、NFKC 归一，未润色、未逐节核对。
- 译稿缺图 2、图 4 的独立图注：图 2 仅在正文中被引用，图 3 与图 4 的图注合并为同一行，故 translation.md 只嵌入了 12/14 张原图（缺 fig-2.png、fig-4.png）；原图均在 original.md 对应位置。
- 论文标题与正文中 Mc Ndroid 存在拼写不一致，原文如此，未改。

## 原图本地化

- 共落盘 14 张图：fig-1.png, fig-2.png, fig-3.png, fig-4.png, fig-5.png, fig-6.png, fig-7.png, fig-8.png, fig-9.png, fig-10.png, fig-11.png, fig-12.png, fig-13.png, fig-14.png。按「图注上方同栏的图形簇」自动截取，170 dpi 渲染；图中文字未做转写与中译，信息型图（架构图、结果曲线）仍是待补项，由父代理裁定。
- 原文检出 14 条图注（图 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14），已截取 14 个文件；全部图注都有对应图片。 译文中嵌入 12 张原图。原文检出 0 条表注（表 无），表格以文本抽取，列对应关系在文本层可能错位，以 PDF 为准。

## 译文密度

正文汉字数 19574 与英文词数 12253 之比约 1.6，处于完整中译的常见区间（1.2 到 1.8）；只做了首页与图注抽查，未逐节核对。
