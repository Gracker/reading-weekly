**编者说明（AI 辅助整理）**

AI 辅助范围：正文抓取与 HTML→Markdown 转换、篇首中文总结（含标点 98 字）、正文配图下载与本地化（按文件头嗅探扩展名，共 1 张）、本编者说明由 AI 完成；作者原文未改写，未运行原文中的任何命令或代码。英文源全文中译为 AI 翻译，未人工逐句校订。

- 来源与转换：2026-12-19 读取 canonical_url 原页；输入里的 canonical_url 为截断形式（…-http-），实际 301 到完整 slug（…-http-signatures-for-activitypub-in-php/），source.json 的 canonical_url 记解析后的完整地址、input_url 保留输入值。正文取 article 内的内容 div 并补回原名 h1；代码围栏按原文 highlighter 的语言标注（php）重建，去掉复制按钮、高亮图标与弹层提示等界面元素。

- 配图：原文内容图仅 1 张（NLnet logo，webp），已本地化为 images/a19-001.webp；页面社交图标与 data: SVG 图标为装饰，未收。

- 原文缺陷与限定：原文作者用词口语化（含「Shut Up And Show Me The Code!」等小标题与一句粗口），按原文保留；作者自述该指南「basic and somewhat incomplete」，代码示例为 PHP 8.4 的一次真实验签记录，未在本机运行；文中 keyid、签名串等示例为作者原文。 原文的 JSON 示例末尾缺少闭合花括号（原文即被截断）；验证代码中 @target-uri 的域名写死为 https://EXAMPLE.COM 并依赖 $_SERVER["REQUEST_URI"]，属作者文中自述的 hard-coded assumptions。

- 与剪藏核对/清洗断言：剪藏 2026-09-03-rfc9421-php-A-reasonably-practical-guide-t.md 被代码高亮插件拆成逐词文本，整篇仅剩 1 个可比非代码段、0 命中（0/1），无法作为文本比对基准；正文以原页为准。
