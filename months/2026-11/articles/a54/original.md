# 调研·GPT-Live + Decisions + WebMCP 语音店拼装

## 执行摘要

- 一题：Live 分钟费、Decisions 判定、WebMCP 页内工具如何分行；Site tools 运行面
- 不并：hooks/AGENTS.md、GPT-6.2 用量

## 核对表（仅调研）

| 项 | 状态 | 来源 |
|----|------|------|
| Live Active $0.05 / Standby $0.02 /min | 模型页 | gpt-live-1.1.md |
| 后端与 tool 另计；usage.seconds 替换 | cost guide | voice-latency-cost.md |
| 创建会话先记 15s 可抵扣 | cost guide | same |
| Decisions GA；luna；$0.10/1M in；无 output 费 | decisions.md | Pricing 段 |
| Native Live→Decisions | decisions-voice.md | delegation type decisions |
| Site tools = WebMCP 实现；桌面内置浏览器 only | learn webmcp.md | Limitations |
| 工具随页；untrusted | learn webmcp.md | Security |
| Spec Draft 非 Standard | webmcp CG | 2026-11-24 |
| 10-07「仅 base64 图」过时 | 矛盾表 | GA 支持 HTTP URL |

## 未决

- 本机未跑 demo / 未对账 invoice
- WebKit 立场 issue 需再核是否仍 OPPOSE
- 企业工作区 Site tools 默认策略未查
