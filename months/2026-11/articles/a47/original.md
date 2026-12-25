# 调研 · Kitesurf 开源 agent 浏览器

## 执行摘要

- 题：Kitesurf OSS 后的机制 / 数字 / 选型边界
- 关键数：stars≈1454（11-15 API）；bench 3–7× CPU/mem、1.7–1.8× 更慢 wall；classmethod 8/9 correct

## 主张与证据

| 主张 | 证据 | 层级 |
|------|------|------|
| 2026-11-13 OSS Apache-2.0 | CF blog open-source | 官方 |
| stars≈1454 | GH API 11-15 | 一手 API |
| 无 Chromium 容器、讲 CDP | README + docs | 官方 |
| Engine/PageScript/Renderer + SandboxOutbound | 8 月 blog + AGENTS.md | 官方/源码说明 |
| Dynamic Workers ∈ Paid；自建无鉴权 | README WARNING/IMPORTANT + SECURITY | 源码 |
| CPU/mem 3–7×，wall 1.7–1.8× | docs 表 14-URL×5 | 厂商 |
| not-yet: video/WebGL/bot TLS/长登录 | docs | 官方 |
| agent 实测更慢步数更多且 8/9 | classmethod 2026-10-24 | 社区 n=1 |
