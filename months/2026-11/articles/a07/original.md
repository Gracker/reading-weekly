# OpenAI 公开怎么管 OpenClaw 类持久 agent：公司里超过 500 个后台实例

## 问题

普通 coding 会话有固定目标和人舵；OpenClaw 类持久 agent 可以全天跑、范围宽、主动行动。OpenAI Developers 博文说明内部如何把这类 agent 当「会自己改配置、写代码的承包商」来管，而不是当传统确定软件。

## 事实摘要

1. 规模：over 500 后台主动 agent；含 hundreds of OpenClaw。
2. 信任面：Gateway（配置侧）可信；agent harness 与生成代码不可信；remote harness，分容器/分集群。
3. 硬边界：网络 allowlist+deny（含 metadata IP）、工作区只写 agent 目录、Codex Linux sandbox、credential broker。
4. 管理配置排除 danger-full-access；web search 用 cached；用户不能自行扩域。
5. Auto-review：第二 LLM 先滤权限请求，减轻人审疲劳；OpenClaw/Codex 原生支持，内部全行动 enforce。
6. 每 agent 独立身份 + ChatGPT Service Account 推理凭证，可单独关推理。
7. 配置变更与全部 turn 日志；敏感 turn 仅安全团队可读。
8. OCE（OpenClaw Enterprise）开源控制面，pilot，计划年底 1.0；standard codex preset 带部分 safeguard。

## 边界

- 样例 TOML 是 OpenAI 内部部署说明，复制前按 workload 改域名与路径。
- env 排除 token 不等于文件内凭据安全。
- 本报告未做本机 Hermes/Codex 默认值实测。

## 来源

- https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai
