编者说明（深度解析：Claude Code 源码）

体裁：中文技术文章（源码分析，含大量代码/伪代码）；来源为 Cubox 剪藏，canonical_url 见 source.json。

AI 辅助范围：篇首总结、本编者说明、Cubox 压平结构恢复与 OCR 图中文字初查由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md。

同源核对：微信原站返回验证码墙（wappoc_appmsgcaptcha），未再重试，按来源止损处理；正文以 Cubox 剪藏为准，published 留空。

结构恢复：删除剪藏头部链接；全文无表格；Cubox 压平的缩进代码与伪代码块还原为 162 处围栏代码（text/TS 等），行内转义清理。全文 56611 字符。

图片与缺口（C150 特有）：本篇正文配图 5 张均为 cubox cardImg 代理引用，images_manifest.json 中对应 original_url 为 null，无上游原图地址可查，仅有 cubox 代理副本。已按现状抓取存为 social/01–05.png 并在正文原位引用；缺口登记：5 张图（npm @anthropic-ai/claude-code 2.1.92 页面、2.1.88 页面、Karpathy 推文截图、Boris Cherny 推文截图等）的原图尺寸与清晰度未经上游核对，social/01.png OCR 为空，属未闭合缺口，交父代理裁定（需上游原图或接受现状）。

图中文字转写（AI 辅助读图，按图面字面转写并受截图清晰度限制；原图见对应文件，非作者原文）：

- social/01.png：无 OCR 文字（疑为文章头图）。
- social/02.png：npm 页面截图，@anthropic-ai/claude-code 2.1.92，Public，Published 3 hours ago。
- social/03.png：Andrej Karpathy 推文「LLM Knowledge Bases」（Apr 3）截图。
- social/04.png：Boris Cherny 推文截图（Claude 订阅将不再覆盖第三方工具，可用 extra usage bundle 或 Claude API key）。
- social/05.png：npm 页面截图，@anthropic-ai/claude-code 2.1.88，Published 11 hours ago。

隐私核查（OCR 命中项人工确认）：
- social/03.png 命中 token：为 Karpathy 公开推文正文 "token throughput"，非密钥，放行。
- social/04.png 命中 "API key"：为 Boris Cherny 公开推文中的政策说明，非真实凭据，放行。
- social/01/02/05 无关键词命中。

原文缺陷记录（未修改）：作者已自注「本文并不可作为 Agent 架构设计指导，源码解析仅供学习参考」，保留；引用推文为公开发布内容。

转写限定：OCR 仅为辅助初查，小字与图表存在误识缺字，未逐格盲核；具体数值、代码与结论以原图及正文为准。
