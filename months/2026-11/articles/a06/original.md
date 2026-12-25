# 2026-11-18 调研 · Code Mode 文档上线

## 可核对事实

| 项 | 值 | 来源 |
|----|-----|------|
| 文档 | https://code.claude.com/docs/en/code-mode 200 | curl md |
| 引入版本 | v2.1.323，2026-11-12 | GH release |
| Agent Teams 同开 | v2.1.326+，2026-11-16 | GH release |
| 开关 | CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1；用户 settings env；项目 settings 忽略 | docs |
| Surface | 交互终端 only；无 -p/SDK/Desktop/云 | docs |
| 互斥 | 无 Remote Control / Chrome / computer use | docs |
| Auto | classifier 审代码，不见 runtime 值 | docs |
| 审 JS | PreToolUse 匹配 REPL，tool_input.code | docs |
| 组织关闸 | managed env=0；不能强制开 | docs |
| 相对 11-13 | 当时 docs 404，今日全文可引用 | 本地笔记 vs curl |

## 核对用（仅调研）

| 路径 | 注意 |
|------|------|
| token 节省百分比 | docs 无 37%；二手勿升格 |
| 本机对照 | 未跑 |
| GPT-6.2 | 旁路，见独立短笔记 |

## 主判断
Code Mode 是终端里的工具批处理形态。开之前先接受 resume 绑定、功能互斥，以及 auto 下硬限制必须落在规则/hooks/沙箱。
