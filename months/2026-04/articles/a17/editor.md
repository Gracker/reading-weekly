**编者说明（AI 辅助翻译与读图）**

原文为英文（Simon Willison 的博客文章），本书附全文中译（translation.md），由 AI 逐段对照原文完成；Anthropic 博客、红队文章、Greg Kroah-Hartman、Daniel Stenberg、Nicholas Carlini 的引语按原文块引用翻译，Carlini 引语里的加粗（重点为作者所加）保留。`[...]` 是作者原文的省略标记。

RSS 抓取档带有网站页面元素（赞助商、「More recent articles」、标签计数、页脚），读本只保留正文和文末发布时间与关注链接行。frontmatter 的发布时间 2026-04-07T20:52:54Z 与文末「Posted 7th April 2026 at 8:52 pm」一致；抓取元数据里的「Published Time: Wed, 08 Apr 2026 17:33:11 GMT」是页面更新时间，未采用。标题按 RSS 所收的连字符版本（Anthropic's Project Glasswing - …），原页面的 H1 用的是破折号。

**图中信息转写（AI 读图；作者的 alt 文本本身就是详细描述，译文已翻译）**

图 1 是 OpenBSD 仓库 `sys/netinet/tcp_input.c` 的 GitHub blame 视图，第 2455–2463 行：

```
27 年前  more SACK hole validity testing...   if (SEQ_GT(th->th_ack, tp->snd_una)) {
2456                                            if (SEQ_LT(sack.start, th->th_ack))
2457                                                continue;
2458                                        }
27 年前  sack.end may not be > tp->snd...    if (SEQ_GT(sack.end, tp->snd_max))
27 年前  more SACK hole validity testing...       continue;
3 周前   Ignore TCP SACK packets wit...      if (SEQ_LT(sack.start, tp->snd_una))
2461                                            continue;
25 年前  knf                                 if (tp->snd_holes == NULL) { /* first hole */
```

与作者「周围的代码是 27 年前」的说法一致。本书未运行文中任何命令，也未独立核对 OpenBSD 7.8 errata 025 和 Linux NFS 漏洞链接。
