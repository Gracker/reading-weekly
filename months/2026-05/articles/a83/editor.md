# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2410.03613v5（18 页，SHA-256 `2bf546ce44fc5f38e4c453b76ec97b885cefd4aaaf492982a78a93aba72be50d`），arXiv 首次提交日期 2024/10/04，arXiv 页面标注许可 http://arxiv.org/licenses/nonexclusive-distrib/1.0/。本地为 arXiv:2410.03613v5（2026-02-09 提交），与 arXiv 最新 v5 一致；所收 03-精读.md 写 v5 于 2025-09 更新，与 arXiv 页面日期不符，以页面为准。原档 02-translation.pdf 为 18 页整页机译版。
- `original.md` 由 `01-paper.pdf` 文本抽取而来，按 PDF 内容流顺序保留双栏阅读顺序与 `[Source page N]` 页码标记；公式、代码与表格以文本形式呈现，排版以 PDF 为准。作者原文未改动，只做了行合并与连字符拼接。
- 中译取自原档 `02-translation.pdf`（SHA-256 `6b9b064c2ccf35b42e32cfca005c1b0c7cfc23dc1a6e01fd4c9b8386b3e473d2`），为整页机器翻译版 PDF，与原文同为 18 页。

## AI 辅助范围

- `translation.md` 由 AI 机器翻译生成（原档未记录生成工具与模型），本轮只做文本层抽取、按 Unicode NFKC 把兼容区汉字归一为统一汉字，并按原文位置嵌入同一份原图；未润色、未改译。
- 篇首总结（`summary.md`）与本说明由 AI（本轮 worker，deepseek-flash）依据论文摘要与首页写成，含标点 64 字。
- `03-精读.md` 为用户原档笔记，未纳入本包，本轮也未逐条核对其中的数字与论断。

## 已记录、未修改的译稿缺陷

- 「LLM」多处译成「法学硕士」，「token」译作「令牌」，「Abstract-」保留英文前缀；作者姓名被音译（肖杰、黄千一、陈旭、陈田）。
- 页眉「JOURNAL OF LATEX CLASS FILES...」保持英文；译文图注只识别出 14 个编号（缺图 12、13、15 的独立图注），translation.md 嵌入 14/17 张原图，17 张原图均在 original.md。

## 原图本地化

- 共落盘 17 张图：fig-1.png, fig-2.png, fig-3.png, fig-4.png, fig-5.png, fig-6.png, fig-7.png, fig-8.png, fig-9.png, fig-10.png, fig-11.png, fig-12.png, fig-13.png, fig-14.png, fig-15.png, fig-16.png, fig-17.png。按「图注上方同栏的图形簇」自动截取，170 dpi 渲染；图中文字未做转写与中译，信息型图（架构图、结果曲线）仍是待补项，由父代理裁定。
- 原文检出 17 条图注（图 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17），已截取 17 个文件；全部图注都有对应图片。 译文中嵌入 14 张原图。原文检出 0 条表注（表 无），表格以文本抽取，列对应关系在文本层可能错位，以 PDF 为准。

## 译文密度

正文汉字数 18958 与英文词数 13857 之比约 1.37，处于完整中译的常见区间（1.2 到 1.8）；只做了首页与图注抽查，未逐节核对。
