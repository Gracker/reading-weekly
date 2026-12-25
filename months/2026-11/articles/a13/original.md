# 2026-11-11 调研 · Cursor Projects multiplayer 共享板与按人计费

## 执行摘要

- 唯一问题：Cursor Projects 多人版之后，共享的是什么、仍按人拆的是什么、agent 互聊默认信任边界写到哪？
- 关键事实：2026-11-10 blog+docs+官帖；每人私聊按人计费；共享任务板+Context（`/cursor/stores/self`）；跨人 agent 消息=untrusted+侧聊；分享需 team + ≥3.26.13；需 Cloud Agents 套餐

## 来源信号

- https://cursor.com/blog/projects-multiplayer
- https://cursor.com/docs/agent/projects
- https://x.com/cursor_ai/status/2120295553309565139

## 核对表（仅调研）

| 项 | 内容 | 证据级 |
|----|------|--------|
| 发布日 | 2026-11-10 | official |
| 前序单人 Projects | 2026-09-10 | official |
| 共享 | 任务板 + Context Agent Store | docs |
| 私聊/计费 | own coordinator；bills as them | docs |
| 个人 store | `/cursor/stores/user` 队友不可见 | docs |
| 项目 store | `/cursor/stores/self` | docs |
| agent 消息 | labeled agent input；untrusted；先问再分享个人文件/connector | docs |
| 侧聊 | Chat with name's agent；只答；无 secret；不改板 | docs |
| 分享客户端 | team account + Cursor ≥ 3.26.13 | docs |
| Projects 套餐 | Cloud Agents：Premium+ / Teams / Enterprise…；Free/Plus/Hobby 无 | docs |
| Enterprise 客户端 | ≥ 3.21.9 | docs |
| 不可加入 | Privacy Mode (Legacy)；self-hosted Project；archived | docs |
| 双账号实机 | 未做 | untested |
| 官帖 likes | ~1.1k 量级会漂 | soft_metric |
