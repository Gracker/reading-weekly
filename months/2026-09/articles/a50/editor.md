**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 86 字）、正文配图核对与本地化、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令。中文源不造英文，不生成 translation.md。

- 来源与转换：2026-12-19 curl 原页 SSR 的 #article-root .markdown-body（HTTP 200），用 BeautifulSoup + markdownify 转 Markdown。
- 配图：正文无配图；剪藏文首有一张题图，属封面位，正文未引用，未收。
- 与剪藏核对：剪藏正文与抓取正文段落一致。
- 原文缺陷与限定：第 4、5、6 节代码为作者简化示意（原文自述「简化后的源码结构示意」），与 kotlinx.coroutines 实际实现（如 ChannelFlow 的 collectTo/ChannelFlowCollector 结构）并不完全一致，未改写；代码块标注（Flow 链为 scss、输出为 makefile、`fun mergeFlows` 为 kotlin）按原页保留；示例未运行验证。

- 清洗断言：剪藏正文非代码段落按归一化文本比对，34/34 段命中（100%；未命中为剪藏头部的元信息/专栏名等，代码块文本不作比对）。
