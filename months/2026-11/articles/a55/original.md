# 2026-11-13 调研 · Claude Code 2.1.323

## 可核对事实

| 项 | 值 | 来源 |
|----|-----|------|
| 版本 | v2.1.323，2026-11-12T22:12:13Z | GH API |
| Code Mode | experimental opt-in；JS 调工具；组织可关 | release body |
| code-mode 文档 | 2026-11-13 仍 404 | curl + jina |
| engines | plugin.json engines["claude-code"]；区间外不装/不更/不加载 | release body |
| validate | TS hooks 类型检查；--strict 可失败 | release body |
| 未知模型上下文 | 200K→1M；DISABLE_1M=1 保持 200K；小窗可能每轮失败至 /clear | release body |
| hook 心跳 | 30s，-p/SDK | release body |
| AGENTS.md 默认 | 有 CLAUDE.md 时只读 CLAUDE.md | memory 文档 |

## 核对用（仅调研）

| 路径 | 注意 |
|------|------|
| Code Mode 开关步骤 | docs 404，禁止编配置键 |
| 1M | 客户端对未知 ID 的假设，≠宣称某云模型必有 1M |
| 后台会话 fixed | 与 Code Mode 分列 |
| AGENTS.md | 旁路，不进主标题 |

## 主判断
2.1.323 对外叙事是 Code Mode；升级摩擦更大的是 engines 硬挡与未知模型 1M 默认。文档缺口必须写进读者稿。
