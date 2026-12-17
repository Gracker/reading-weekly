本书编者说明（AI 辅助）：本篇是 Anthropic（@AnthropicAI）2026-07-28 17:16（UTC）发布的 X 帖子所指的 Anthropic 研究文章《Discovering cryptographic weaknesses with Claude》。该 X 帖子本身只有两句话加一个链接（「New Anthropic research: … Read more: …」），不是全文；本地归档与本书正文取的是它指向的 anthropic.com 研究页全文（Frontier Red Team，2026-07-28 发布），按阅读周刊规则「实际归档正文就是外链全文时以该全文来源为主」处理。source.json 的 input_url 与 canonical_url 保留输入帖链接，正文来源记为 https://www.anthropic.com/research/discovering-cryptographic-weaknesses。

原文恢复与缺陷记录：本地归档（2026-07-30 抓取）为站点正文的文本化结果，其中数学上标与脚注标记在抓取时被压平——例如 HAWK 密钥恢复成本 2^64 / 2^38 被写成「264」「238」，2^105、2^98、2^86、2^30、2^70、2^90 同样丢失上标，脚注编号直接粘在词尾。本书改由同源实时页面 HTML 重新提取正文：恢复 8 处 <sup> 上标与 6 个脚注标记（<sup>1</sup>–<sup>6</sup> 与 [^1]–[^6] 对应），脚注移至文末；站点页尾的分享按钮、Related content 与订阅模块作为站点 chrome 剔除；题图（原页面 2560 宽 JPEG）本地化为 images/a29-001.jpg。作者文字未改写，原文的拼写错误（如 [sic] 标记处）与「Edit 29 July」更正说明按原样保留。

配图与读图限定：仅题图 1 张（装饰性插画），AI 读图未发现可读文字。英文源，附全文中译 translation.md，译文与原文段落、小标题、脚注一一对应，上标以 <sup> 形式保留。

AI 辅助范围：原文恢复与结构还原（据 X 数据接口的帖子正文，或 X 文章 Draft.js 块与实体映射）、图片本地化、图中文字 AI 读图转写、≤100 字中文总结、全文中译（如有），均由本书编者使用 AI 工具完成，未经人工逐字校对；作者原文未作改写，发现的原稿问题只记录不修改。书中未执行原文中的任何安装或运行命令。
