# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2603.26603v2（17 页，SHA-256 `6646bf0b0e173dd472306a23d05636c1b1e61fccadb41dc4d3fa272a782f1840`），原档 metadata 日期 未记录，arXiv 页面标注许可 http://arxiv.org/licenses/nonexclusive-distrib/1.0/。arXiv 最新版 v2（2026-05-20），与所收一致；稿投 Empirical Software Engineering。原档 metadata.json 无 date_published，published 取 arXiv 日期。
- `original.md` 由 `01-paper.pdf` 文本层逐页抽取，保留 `[Source page N]` 页码标记，按 PDF 内容流顺序；公式、代码与表格以文本形式呈现，排版以 PDF 为准。作者原文未改动，只做行合并与连字符拼接。
- 中译取自原档 `02-全文翻译.md`（SHA-256 `8adbcab4a2075f7efcae56b7b07ccaa42111df4779d242fcd8b6f86aff88ba77`，原档 22326 字符），为原档 AI 翻译稿。本轮只做 Unicode NFKC 兼容区汉字归一，并按图注位置嵌入原图；未润色、未重译。

## AI 辅助范围

- 篇首总结（`summary.md`）与本说明由 AI（本轮 worker，deepseek-flash）依据论文摘要与首页写成，总结含标点 90 字。
- `03-精读.md` 为用户原档笔记，未纳入本包，本轮也未逐条核对其中的数字与论断。

## 已记录、未修改的译稿缺陷

- 译稿为逐节全文翻译（33 个标题与原文一一对应，含声明），图 9 张（Fig. 1–9）无图注中译，表格数据未译。
- 原 PDF 体积大（16 MB），Fig. 6–9 为结果图，图中文字未转写。

## 原图本地化

- 共落盘 9 张图：fig-1.png, fig-2.png, fig-3.png, fig-4.png, fig-5.png, fig-6.png, fig-7.png, fig-8.png, fig-9.png。按「图注上方同栏的图形簇」自动截取，170 dpi 渲染；图中文字未做转写与中译，信息型图（架构图、结果曲线）仍是待补项，由父代理裁定。
- 原文检出 9 条图注（Figure 1, 2, 3, 4, 5, 6, 7, 8, 9），已截取 9 个编号（9 个文件）；全部图注都有对应图片。 原文检出 0 条表注（Table ），表格以文本抽取，列对应关系在文本层可能错位，以 PDF 为准。
- 译稿无「图 N：」图注行，未在译稿中嵌图，原图均嵌在 original.md 对应图注处。

## 译文覆盖

- 译稿检出 33 个章节标题，对应原文 33 个抽取标题；正文汉字 13893 字，原文英文词 12413 个（含参考文献与附录），比值 1.12。未逐节与原文比对，只抽查摘要与章节标题。
