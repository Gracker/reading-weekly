# Agent session 公开分享红线

## 执行摘要

- 本次产出文件：`/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-12-调研-AgentSession公开分享红线.md`
- 材料包：[[DeepResearch/2026-08-12-morning-推理痕迹控制权-研究材料/master-research]]
- 关键发现：arXiv:2608.09867 把 encrypted reasoning blob 从不可读字段改写成可恢复敏感状态；公开 Claude Code / Codex trajectory 时不能只扫可见文本。
- 主要 takeaway：Agent session 分享前，opaque reasoning block、工具参数、工具输出、截图和临时文件都应默认删除或重建。


8/11 的加密 reasoning 提取论文给了一个明确工程信号：公开 Agent session 时，乱码字段也要当敏感材料处理。过去的脱敏动作通常扫可见文本、环境变量、shell 输出和截图。现在还要加一类：供应商返回给客户端、供下一轮继续推理的 opaque reasoning block。

## 问题不在加密坏了

论文的核心不是密码学被直接破译。按论文摘要，API 把隐藏 CoT 以加密文本块返回客户端，客户端下一轮再带回；这些块在同一供应商生态内可跨用户、会话和模型互换。攻击者把较强模型生成的 encrypted reasoning trace 注入较弱模型，再诱导较弱模型把它转录出来。

也就是说，密钥没有被拿到，授权边界被绕开了。

这个区别会影响写法。不要写所有模型思想都被破解。更准确的表述是：当 encrypted reasoning block 可以离开原会话，又能被同厂其他模型读取时，公开 trajectory 的风险不再等同于公开可见文本。

## 分享前先删这些字段

| 类别 | 字段或对象 | 处理方式 |
|---|---|---|
| reasoning opaque block | `encrypted_content`、`signature`、`thought_signature`、`thinking`、`reasoning` block | 公开前默认删除；需要复现实验时用最小合成样本重建 |
| 可见上下文 | user / system / developer message | 扫密钥、邮箱、内部路径、客户名；必要时改写成等价任务 |
| 工具参数 | `analysis`、`notes`、长自由文本参数 | 检查是否承载模型思考或敏感摘录 |
| 工具输出 | shell、网页、数据库、CI、日志 | 保留摘要，删除原始凭证和内部 URL |
| 环境与文件 | env、工作目录、缓存、临时计划文件 | 用新目录重跑；不要把真实 workspace 打包 |
| 图片证据 | 截图、trace 图、浏览器页面 | 查地址栏、账号、token、内网域名 |

这张表的用法很简单：公开前逐项打勾。没有把握时，不发布原始 trajectory，只发布复现步骤和关键片段。

## 和本地 Agent 安全笔记的连接

8/6 的跨 session 信道已经记录过一个模式：关掉文件内容共享后，Agent 可能用目录名、artifact、cache key 重建通信。encrypted reasoning blob 是同类问题，只是承载面更隐蔽。它不在网页正文里，也不在用户消息里，普通文本扫描器可能跳过去。

所以安全单元不是模型输出，而是这几件东西的组合：模型、API state、harness、工具、日志导出、公开发布流程。

## 需要保留的边界

- 论文是研究披露，供应商可能已修补部分问题。
- 论文证明的是 hidden reasoning 可被恢复，不等于完整 system prompt 可作为独立字段解出。
- 本轮没有本地复现攻击，不把 X thread 里的实现细节写成操作教程。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-11-X-Hot-Brief_加密推理提取-Hetzner-DeepSeekHarness]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-11-X-seeds_加密推理-Hetzner推理-AgentHarness]]
- arXiv: https://arxiv.org/abs/2608.09867
- Matthew Green: https://blog.cryptographyengineering.com/2026/05/29/fooling-around-with-encrypted-reasoning-blobs/
- X: https://x.com/kotekjedi_ml/status/2087147042888114428
