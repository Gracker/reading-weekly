# 编者说明

## 版本与来源
- 所收 PDF 为 IEEE Transactions on Software Engineering 2021 年论文（DOI 10.1109/TSE.2021.3071193，26 页，SHA-256 `6e31572e22e63f63be049069ac1c26a7461f3ea0f2e9b7a8ac71d29b5ffdf2b1`），PDF 取自 UCL Discovery（metadata pdf_url）。首页载 IEEE 版权声明：「0098-5589 (c) 2021 IEEE. Personal use is permitted, but republication/redistribution requires IEEE permission.」非开放许可，公开重刊需父代理裁定；原档 metadata 日期 2021-04-06（Early Access），无 arXiv 版本。
- `original.md` 由 `01-paper.pdf` 文本层逐页抽取，保留 `[Source page N]` 页码标记，按 PDF 内容流顺序；公式、代码与表格以文本形式呈现，排版以 PDF 为准。作者原文未改动，只做行合并与连字符拼接。
- 中译取自原档 `02-全文翻译.md`（SHA-256 `fb1e9f0e902ebf885dd6a80ba323743f34392e24a56a4386759ce190290df7a0`，原档 12617 字符），为原档 AI 翻译稿。本轮只做 Unicode NFKC 归一（原档全角标点转为半角，未改字词，无兼容区汉字），并按图注位置嵌图；未润色、未重译。

## AI 辅助范围
- 篇首总结（`summary.md`）与本说明由 AI（本轮 worker，deepseek-flash）依据论文摘要与首页写成，总结含标点 61 字。
- `03-精读.md` 为用户原档笔记，未纳入本包，本轮也未核对其中的数字与论断。

## 已记录、未修改的译稿缺陷
- 译稿为按节翻译（原档 12617 字符、汉字 7310 字），原档自述「按原文主节、子节、图表和结论逐节翻译；参考文献保留关键锚点和完整 PDF 入口」，参考文献仅列锚点式选译。
- 原档 metadata 无 arxiv_id；抽取时曾误从 DOI 中匹配出版本号样式的假 arXiv 号（2021.30711），已废弃并在 source.json 中改为 DOI/UCL PDF 链接。
- PDF 首页含 IEEE 下载水印式版权行与「accepted for publication in a future issue」声明，属原文，照录。

## 原图本地化
- 共落盘 5 张图：fig-1.png, fig-2.png, fig-3.png, fig-4.png, fig-5.png。按「图注上方同栏的图形簇」自动截取，170 dpi 渲染；图中文字未做转写与中译，信息型图（架构图、结果曲线）仍是待补项，由父代理裁定。
- 原文检出 5 条图注（Fig. 1–5），已截取 5 张；表格均以文本抽取，列对应关系可能错位，以 PDF 为准。
- 译稿无独立「图 N：」图注行，未在译稿中嵌图，原图均嵌在 original.md 对应图注处。

## 译文覆盖
- 译稿检出 37 个章节标题，对应原文抽取的 39 个 `##` 标题；正文汉字 7310 字，原文英文词 26101 个（含参考文献与附录），比值 0.28。未逐节与原文比对，只抽查摘要与章节标题。
