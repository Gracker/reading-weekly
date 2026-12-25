# 调研 · Code Mode 云提供商与 331

## 事实要点

1. v2.1.331（2026-11-23）：terminal sessions on Bedrock / Agent Platform / Foundry / Claude Platform on AWS 支持 Code Mode。  
   https://github.com/anthropics/claude-code/releases/tag/v2.1.331
2. docs Requirements：subscription / Console **或** cloud provider；云路径需 **≥2.1.331**；no gateway；no Claude for Government；Enterprise + 云需 Agent Platform 或 Bedrock without Mantle。  
   https://code.claude.com/docs/en/code-mode
3. limitations：subscription/Console 跑过的 Code Mode 会话 **不能** 在 Bedrock 等云提供商上 resume。
4. Surface 仍仅交互式终端 `claude`。
5. v2.1.332：MCP skills + PreSkillShellCommand；大量 Code Mode bugfix（与云开通正交）。  
   https://github.com/anthropics/claude-code/releases/tag/v2.1.332
6. 11-18 本地稿「云路径不行」与现行 docs **矛盾** → 采信现行 docs + 331。

## 核对表（仅调研）

| 项 | 状态 |
|----|------|
| 331 bullet 与 docs 同向 | 已核 |
| gateway 仍不可用 | 已核 docs |
| Mantle 排除 | 已核 docs |
| resume 跨账号类型 | 已核 limitations |
| Bedrock 实机顶栏 | 未做 |
| stable 是否已含 331 | 依 channel，未扫全用户 |
