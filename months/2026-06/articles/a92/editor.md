# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2501.12948v2（86 页，SHA-256 `b191b0a365a64b4ab2791d117069ed17a2933d03554a662ced58b37df52018f4`），原档 metadata 日期 2025-01-22 (v1), 2026-01-04 (v2)，arXiv 页面标注许可 http://arxiv.org/licenses/nonexclusive-distrib/1.0/。arXiv 最新版 v2（2026-01-04），与所收一致；原档注明 submitted to Nature。许可为 arXiv 非独占分发许可。
- `original.md` 由 `01-paper.pdf` 文本层逐页抽取，保留 `[Source page N]` 页码标记，按 PDF 内容流顺序；公式、代码与表格以文本形式呈现，排版以 PDF 为准。作者原文未改动，只做行合并与连字符拼接。
- 中译取自原档 `02-全文翻译.md`（SHA-256 `2ec94da3b2878a5adeb2f2028fdde333c6b6b7947a9e9b18b8e14a563b401457`，原档 9668 字符），为原档 AI 翻译稿。本轮只做 Unicode NFKC 兼容区汉字归一，并按图注位置嵌入原图；未润色、未重译。

## AI 辅助范围

- 篇首总结（`summary.md`）与本说明由 AI（本轮 worker，deepseek-flash）依据论文摘要与首页写成，总结含标点 95 字。
- `03-精读.md` 为用户原档笔记，未纳入本包，本轮也未逐条核对其中的数字与论断。

## 已记录、未修改的译稿缺陷

- 译稿开头自述：按节翻译，部分附录（E–J）中过长的 prompt 模板与评测样例仅保留摘要；图 18 张图注未中译。
- 原档 `metadata.json` 不是合法 JSON（`"pages": 17 (main text) + appendices` 缺引号、authors 为字符串），本轮容错解析并在 source.json 记录，原档未改。
- 原 PDF 86 页（正文 17 页 + 附录），页数远多于正文翻译范围，附录细节以 PDF 原文为准。

## 原图本地化

- 共落盘 18 张图：fig-1.png, fig-2.png, fig-3.png, fig-4.png, fig-5.png, fig-6.png, fig-7.png, fig-8.png, fig-9.png, fig-10.png, fig-11.png, fig-12.png, fig-13.png, fig-14.png, fig-15.png, fig-16.png, fig-17.png, fig-18.png。按「图注上方同栏的图形簇」自动截取，170 dpi 渲染；图中文字未做转写与中译，信息型图（架构图、结果曲线）仍是待补项，由父代理裁定。
- 原文检出 18 条图注（Figure 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18），已截取 18 个编号（18 个文件）；全部图注都有对应图片。 原文检出 0 条表注（Table ），表格以文本抽取，列对应关系在文本层可能错位，以 PDF 为准。
- 译稿无「图 N：」图注行，未在译稿中嵌图，原图均嵌在 original.md 对应图注处。

## 译文覆盖

- 译稿检出 30 个章节标题，对应原文 156 个抽取标题；正文汉字 3477 字，原文英文词 32622 个（含参考文献与附录），比值 0.11。未逐节与原文比对，只抽查摘要与章节标题。
