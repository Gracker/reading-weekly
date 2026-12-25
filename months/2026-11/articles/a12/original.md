# 调研 · Codex 0.171 默认 Sol 与 TUI workspace

## 执行摘要

- 主问题：Codex 0.171 目录默认 Sol + TUI workspace 默认开 + 远程三路径
- 硬边界：catalog 默认 ≠ 改写显式 model；tui_workspace ≠ sandbox workspace-write；/rc 仅本地 session；本机仍 0.142.0
- 未决：0.171 UI 实机截图

## 核对表（仅调研）

| 项 | 状态 | 依据 |
|----|------|------|
| 0.171 published_at / stable | 已核 | GH API 2026-11-20T00:44:47Z |
| New Features 六条 | 已核 | release body |
| catalog 默认 gpt-6.2-sol | 已核 | PR #62106 body + tests |
| tui_workspace Stable + default true | 已核 | PR #61352 FeatureSpec |
| exec --remote 非交互 | 已核 | PR #61707 |
| /rc 本地-only | 已核 | PR #62121 snap 文案 |
| config 示例仍 6.1-sol | 已核 | config-basic 2026-11-21 |
| 0.173 alpha 空 body | 已核 | releases list |
| 本机 0.171 UI | 未做 | codex 0.142.0 |

## 主张分层

- **一手**：GH release、上述 PR diff/测试、config-basic 优先级与示例
- **推断**：未写 `model` 的用户升 0.171 后新会话更易落到 6.2 Sol——来自 catalog default + 配置优先级，非车队比例实测
- **线索**：非官方 Codex release bot、社区「升级后仍像上周模型」经验帖
