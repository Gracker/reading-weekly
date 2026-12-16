本书编者说明（My self-sovereign / local / private / secure LLM setup, April 2026）

体裁：英文技术随笔（作者 Vitalik Buterin，vitalik.eth.limo，原文日期 2026-04-02）。

AI 辅助范围：篇首总结、本编者说明、全文中译（translation.md）、图片本地化（从同源页 base64 内嵌图解码原尺寸）、Cubox 导出压平结构恢复（速度对照表、转义）与图中文字转写由 AI 辅助完成；原作者英文文字未改写。英文源，已补全文中译；译者：AI 辅助，术语保留英文原词并在首次出现处随文说明。

同源核对：原站 vitalik.eth.limo 直接 GET 200，可访问。已用原站核对章节标题（12 个 h2/h3 与剪藏一致）、首尾段落与 9 张图片（原页以 base64 内嵌，按序解码），正文以剪藏为准并补回原图。published 依原站页面日期填 2026-04-02，author 填 Vitalik Buterin。

结构恢复：删除站点页面 chrome（「Dark Mode Toggle」、日期与 See all posts 链接、重复标题行）及头部「---」；被压平成一行、全部粘连的硬件速度对照表（Hardware / Tokens/sec (35B) / Tokens/sec (122B)，3 列 4 行）按字段切分重建为 Markdown 表格，切分前后经 squash 断言相等；「\~15 min」转义波浪号恢复为「~」；文内图片独立成块。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：9 张，剪藏原为 Cubox 代理但上游地址指向页面本身（取回的是 HTML），已从原站解码内嵌原图：01.jpg 为 ComfyUI 执行提示截图（400×400），02.png 为 llama-server Web UI，03–05.png 为 pi 智能体任务过程截图，06.png 为本地语音转写终端，07–09.png 为邮件发送请求、智能体输出与人工确认窗口。均为原尺寸、本地化。

图中文字转写（AI 辅助 OCR）：02「Tell me about Moo Deng…」；03「ctrl+g for external editor」等 pi 界面；04/05 行走距离计算错误示例；06「python3 stt_daemon.py --model small…」终端；07–09 为发信请求与确认窗口（收件人为示例地址 bob@example.com）。OCR 命中的「token」为正文术语，未见真实密钥或私人账号；示例邮箱为作者文中构造。

原文缺陷（记录不修改）：原文「a local modl can strip out private data」中「modl」为拼写错误，保留原文；文中链接为作者原引，未逐条访问核验；编者未执行文中任何命令。
