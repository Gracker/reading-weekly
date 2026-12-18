# Agent 执行外围三道门

## 执行摘要

- 产出文件：`/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-12-调研-Agent执行外围三道门.md`
- 材料包：[[DeepResearch/2026-08-12-evening-Agent执行外围三道门-研究材料/master-research]]
- 关键发现：1）OneCLI 等凭证网关把密钥移出 agent 可见面；2）Hallmark 把反 slop 做成 57 gates 的跨 harness skill；3）Hermes `browser_exec` 省 token，但要求脚本体级审计
- 主要 takeaway：模型能力之外，生产可用度取决于「谁说了过/不过」——密钥、外观、轨迹、浏览器动作四类裁决权


晨间材料已经把推理痕迹控制权讲清楚：opaque reasoning、tool args、公开 session 必须同一张表处理。晚间补的是执行外围：密钥怎么进系统、产出物怎么过门、合并后的工具怎么被看见。

## 1. 凭证网关：密钥不要出现在上下文里

last30days（2026-08-12）把 OneCLI 记为高信号 HN 条目：Show HN，约 110 points / 32 comments，定位 OSS credential gateway，让 secrets 不进 AI agent。同窗还有 Vultrino（credential proxy）、Stonefold（deterministic gateway）、Noisegate（差分隐私网关）。

评论「MITM is a feature now.」把架构态度说穿了：在 agent 和外部 API 之间放可控代理，是功能，不是耻辱。

实现无关字段：

| 字段 | 问法 |
|------|------|
| storage | 明文是否进过 sandbox / env dump |
| issuance | 短时 token 还是长期 key |
| scope | 写删转账发信权限 |
| audit | 谁在何时用了哪张 token |
| fail mode | 网关故障时 fail-closed 还是回退明文 |

和晨间 session 红线的关系：网关减少密钥进入；检查表阻止密钥离开。两边都缺，公开 gist 仍会爆。

本轮未本地安装 OneCLI/Vultrino，产品名只作候选，不写推荐上生产。

## 2. 质量门禁：Hallmark 把 slop 规则 skill 化

`Nutlope/hallmark`（约 24k stars，2026-08-12 快照）是给 Claude Code / Cursor / Codex 用的 anti-AI-slop design skill。README 写明：21 主题、4 动词（build / audit / redesign / study）、57 条 slop-test gates，生成前自检。安装：`npx skills add nutlope/hallmark`。

它不负责安全，但示范了一种可迁移模式：把团队反复骂的「一眼 AI」编码成可安装规则包，在发出前拦截。

对 Gracker/Hermes 的直接启发：内容四层质检、Android 性能证据矩阵、session checklist，本质上都是「门禁 skill」。区别只是检查对象不同。

## 3. browser_exec：省 token 之后审计粒度要涨

NousResearch 官方（2026-08-10）：十二个浏览器工具收成 Browser Use mode 单工具，基于 browser_use CLI 3.0；agent 写脚本而不是每次 click 一次 tool call；测试 token 降 48%-66%。

官方文档补充了默认条件：

- `browser-use` CLI 可运行且未显式关闭时，默认 `browser_exec`
- 因执行模型写的 Python，需要 terminal 权限；无 terminal 的消息面保留细粒度浏览器工具
- 可与本地 Chrome / cloud provider 组合；Camofox 无 CDP 时不走该 mode
- 公网 cloud + 内网 localhost 可 hybrid 分流

工具合并后，失败复盘不能只看 success/fail。最低日志：脚本体、目标/最终 URL、a11y 关键 ref、stderr、backend 名、可选截图。公开时脚本体按 tool args 扫，截图按图片证据扫。

## 一张总表

| 门 | 典型实现信号 | 裁决对象 | 公开 session 时的动作 |
|----|--------------|----------|------------------------|
| 凭证 | OneCLI / Vultrino / 自建 vault sidecar | 密钥材料 | 确认无长期 key；短时 token 作废 |
| 质量 | Hallmark / 自建 design skill | UI/文案结构 | 与安全门分开，不互相替代 |
| 浏览器可观测 | Hermes browser_exec + 脚本体日志 | 网页多步动作 | 保留/脱敏脚本与 URL |
| 轨迹脱敏 | session-publication-checklist | opaque + 可见全链路 | 七类字段打勾 |

## 边界

- Hallmark stars、OneCLI points 会变，引用带日期。
- browser token 降幅是官方测试口径。
- arXiv:2608.09867 是研究披露，供应商可能已部分修补；本轮无本地攻击复现。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-11-X-Hot-Brief_加密推理提取-Hetzner-DeepSeekHarness]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-11-X-seeds_加密推理-Hetzner推理-AgentHarness]]
- last30days: [[Hermes 定时任务/last30days/2026-08-12-ai-coding-agents-brief]]
- 晨间：[[调研/2026-08-12-调研-AgentSession公开分享红线]]
- 模板：[[调研/2026-08-12-模板-session-publication-checklist]]
- arXiv: https://arxiv.org/abs/2608.09867
- Nous: https://x.com/NousResearch/status/2086881660658663469
- Docs: https://hermes-agent.nousresearch.com/docs/user-guide/features/browser
- Hallmark: https://github.com/Nutlope/hallmark
- OneCLI: https://github.com/onecli/onecli
