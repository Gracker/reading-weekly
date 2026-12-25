# 调研 · Claude Code settings.local.json 密钥落盘

## 执行摘要

- 唯一问题：Claude Code「不要再问」如何把含密命令写进可被 commit 的配置，规模多大、官方怎么写、先做什么
- 关键数字：公开副本 104,185；含密文件 1,122；合计秘密 2,539 / 仓 1,994 / 组织 63（Apiiro，未试活）
- 机制：allow 规则 = 命令字符串；global excludes ≠ 项目 .gitignore

## 发生了什么
安全公司 Apiiro 2026-11-05 发文：选 “Yes, and don’t ask again” 后，整条已批准 shell 命令（含明文密码/token）写入项目 `.claude/settings.local.json`；公开 GitHub 上大量该文件被 commit。官方 settings 文档确认落盘路径与「首次写入时加本机 global excludes」行为。

## 核对表（仅调研用，不进读者标题）
| 项 | 状态 | 依据 |
|----|------|------|
| 落盘文件名 | 确认 | 官方 docs + Apiiro |
| global excludes 非 repo ignore | 确认 | 双方 |
| 104185 / 1122 / 2539 | Apiiro 扫描，本跑未复扫 | 原文 Method |
| 密钥仍有效比例 | 未知；1 家确认 live | Disclosure |
| Anthropic 对议题公开 IR | 本材料未见 | 二次报道亦未引 |

## 与 2.1.319
denyInsteadOfPrompting：无人值守拒绝弹窗。本题：交互批准记忆进文件。分列。

## 来源信号
- https://apiiro.com/blog/coding-agents-leaking-secrets-github-dont-ask-again
- https://code.claude.com/docs/en/settings
