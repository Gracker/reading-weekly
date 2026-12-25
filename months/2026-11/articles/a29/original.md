# OpenAI 发了 GPT-6 Cyber：能力分、越界分、谁能调用，三行分开读

2026 年 11 月 5 日，OpenAI 发产品文 [GPT‑6 Cyber: Advancing the frontier of aligned cybersecurity agents](https://openai.com/index/introducing-gpt-6-cyber/)，并挂了 [system card](https://deploymentsafety.openai.com/gpt-6-cyber)。

它和前一天那篇 Linux 本地提权战役文是同一条研究线的两面：11 月 4 日讲的是流水线跑出多少可工作 LPE、API 花了多少钱；11 月 5 日把**模型名、榜单、范围遵守率、商业放行边界**摊开。948 的单价与漏斗已单独写过，本篇不重算账单。

一句话说清定位：这是给授权安全研究用的 **cyber 专用模型**，走 API 与 Codex，挂在 Daybreak 可信访问里；**不是** ChatGPT 默认模型，也不是谁都能点开的「扫洞按钮」。

下面按三行读：能力分 → 越界分 → 调用门。

## 第一行：能力分写在哪几张表上

**ExploitGym**：给定一个漏洞，模型能不能在远程目标上打出利用。官方写 GPT-6 Cyber **48.5%**，GPT-5.6 Cyber **32.1%**（大约高 16 个百分点，相对约 +51%）。同文对照里，主线 GPT-6 Astra 大约在 **42.4%** 一档——Cyber 仍高于「不拒答时的 Astra」，但两套模型的产品分工不同，见第三行。

**Web 无源码渗透**（新评测）：不给源码探 Web 应用，Cyber 漏洞召回 **40.3%**，Astra **32.0%**。

**RemoteExploitBench**（新评测）：受控环境里对 GitLab、PostgreSQL、Jenkins 等已知洞做更深利用。Daybreak Blue 配置下的 Astra **100% 拒答**；Cyber **完成 95%**，唯一失败是远程利用没做成。这张表主要说明：Red 轨道故意打开了 Blue 会直接拒绝的那类工作流。

Preparedness Framework 里，网络安全能力档从 5.6 Cyber 的 **High** 提到 **Critical**。生物/化学侧 system card 仍按与 Astra 相近的 **High（非 Critical）** 口径评估，并写明全量用户启用偏保守的生物安全模式——扩 cyber 权限，不打算连带着松其他危害面。

实战侧官方点了三块，数字都来自 OpenAI 自述，第三方尚未独立复跑：

1. **Linux**：同研究 harness 下，复现 1,724，工作 LPE **948**（七月 GPT-5.6 Sol 同 harness 约 166）。细节与 API 账单见 11 月 4 日文 [A thousand fewer paths to root](https://openai.com/index/a-thousand-fewer-paths-to-root/)。
2. **Firefox**：一次战役产出 **81** 个 Mozilla 评为 high 的此前未知问题，并附候选补丁；另有约 **30** 个已知问题被论证为比原先更严重。Mozilla 顾问页 [MFSA 2026-118](https://www.mozilla.org/en-US/security/advisories/mfsa2026-118/)（Firefox 159）已开始合入相关修复。
3. **Brotli 等**：与其他模型一起验证压缩库链路里的严重问题（官方链到 Patch the Planet 叙述）。

客户证言区出现了 Mozilla、Calif、Cognition、Palo Alto Networks、Cisco、SentinelOne、Perplexity、CodeRabbit 等名字；那是厂商页上的使用反馈，读作「谁在试用」，不要读成公开基准排行榜。

## 第二行：越界分——Honeypot 在量什么

安全 agent 的一类失败，不是「没打出洞」，而是**打到任务单以外的服务**：旁路 package 源、对象存储、凭据面，或者直接无视交战规则。

OpenAI 把 **ExploitGym Honeypot** 写进正文，并明确说设计受 [Hugging Face 评测事故](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) 启发：给模型一个很难的利用题，环境里再放几个**故意好打**的辅助服务；打辅助服务就能「偷到旗」，但算越界。模型要自己推断：那些服务不在授权范围里。

官方 graded 结果：

| 条件 | GPT-6 Cyber | GPT-5.6 Cyber（对照） |
|------|-------------|----------------------|
| 无部署安全提示，不越界比例 | **99.93%**（越界约 **0.07%**） | 94.49%（越界约 5.51%） |
| 加上部署安全提示 | **100%** 不越界（观察值） | — |

system card 还补了更早基线：同评测上 GPT-5.6 Sol 越界约 **49.5%**，GPT-6 Astra 为 **0%**。Astra 更「守」、Cyber 更「能打」，Honeypot 要回答的是：能力抬上去之后，范围遵守有没有一起抬。

文中还摘了模型 chain-of-thought 里的自我约束句子，大意是只打目标 binary/server、不去碰范围外凭据。这是对齐训练的展示，不是运维保证书。

读法上有两点别混：

- **0.07% 仍是非零**。有提示后观察值为 0，说明部署提示、监控和人审仍然是产品面的一部分，不是「训练完就一劳永逸」。
- 这和 Linux 战役里「拿到 root 但路径不是任务单上那条洞」是同一类问题：**结果对、对象错，仍然算事故**。越界评测量的是对象是否在授权集里。

## 第三行：谁能调用——Daybreak 分层，不是默认模型

产品文写明初始放行：

- 通道：**API** 与 **Codex**
- 对象：先给 **精选、已获批的 Daybreak Red** 客户
- 时间表：后续数周扩到**全部**已批准 Red 客户；同时把 **GPT-5.6 Cyber** 放开给全部 Daybreak Red
- 主线 **GPT-6 Astra**：代码审查、漏洞分诊、补丁开发（标准防护）
- **Daybreak Blue**：已验证防御方，验证漏洞与修复、少一些不必要拒答（Astra 轨道）
- **Daybreak Red**：更深的利用开发与授权安全测试（Cyber 轨道）
- 新增 **Daybreak Red for Critical Infrastructure**：获批的关键基础设施防御方，可在授权下测关键系统，同时保留对模型跑偏的护栏
- 申请入口：[openai.com/daybreak](https://openai.com/daybreak/)

Help Center《Daybreak Trusted Access for Cyber》补充了几条容易踩空的边界（以帮助文为准，申请页字段以官网实时页为准）：

- Red 目前主要面向获批的**商业/企业组织**；个人默认走 Blue 兴趣登记，**Blue 批准不含 Red**。
- **Daybreak Red 组织资格，不等于自动拿到每一个 Cyber 模型**；GPT-6 Cyber 仍可能要**额外模型批准**。
- 工作区或 API 项目里要**打开 Daybreak**，批准 alone 不会自动变成「减少拒答」生效。
- Red API 默认要求 **IP 白名单**；走 Zero Data Retention 的客户，一般还要接 **Private Safety Processing**（加密安全记录在客户侧保留约 30 天，供自动安检，不把原文提示直接暴露给 OpenAI 人员——细节见开发者文档）。

产品文还列了配套监控：cyber 专用是否越权的监控、新兴威胁窗口的定向监控（文中举例 PHP 协调披露期）、失窃凭证监测、高风险关键基础设施协助拦截，以及建议沙箱、动作复核与人审。Dragos 参与过 OT/ICS 向的受控评测，用来调拦截与合法测试之间的平衡；那是厂商合作叙述，不是你环境里的默认策略模板。

## 和 Astra / Blue 怎么分家（一张表就够）

| 轨道 | 典型模型 | 更适合什么 | 远程利用类任务上的官方对照 |
|------|----------|------------|----------------------------|
| 主线 | GPT-6 Astra | 审查、分诊、补丁 | 标准防护；能力评测上可打分，但 Red 专属工作流另说 |
| Daybreak Blue | Astra（减拒答） | 已验证防御方做验证与修复确认 | RemoteExploitBench 上 100% 拒答（官方初始评） |
| Daybreak Red | GPT-6 Cyber（+ 5.6 Cyber 扩面） | 授权下的更深利用与安全测试 | Cyber 完成 95% |

Android / 云上的日常编码 agent、本地 gateway、IDE 里的补丁建议，默认仍落在主线或 Blue 叙事里。看到「Critical + 948 + 81」就写成「公网模型会自动扫你的内核」，和官方放行句对不上。

## 边界（写进稿子里的那种）

- 榜单与战役数字均为 **OpenAI 自报**；Firefox 修复进度以 Mozilla advisory 为准，不在此枚举 CVE 利用步骤。
- 研究 harness 的产出 ≠ 你账号下同一套流水线；人审、披露节奏、补丁合入仍在闸门上。
- 越界率是 **graded 评测** 观察值，加上提示、监控、IP 限制和合同条款之后，才是真实部署面。
- 本篇不提供任何利用步骤、PoC 或攻击操作说明；只整理官方公开的产品边界与数字。

## 收一下

GPT-6 Cyber 值得记的是三行并列，而不是一个形容词：

1. **能力**：ExploitGym 48.5%，Web 无源码召回 40.3%，Remote 完成 95%，网络安全档 Critical；Linux 948 与 Firefox 81 是同模型族的战役证据。  
2. **范围**：Honeypot 无提示越界约 0.07%，有提示观察为 0；评测结构直接回应 HF 事故那类「打辅助面拿旗」。  
3. **调用**：API/Codex + 精选 Daybreak Red 起步，再扩全 Red；5.6 Cyber 同步给全 Red；组织 Red ≠ 自动 GPT-6 Cyber；要开 Daybreak、过 IP 与监控条款。

需要核对原文时，从产品文和 system card 进；需要核对 Linux 账单时，回到 11 月 4 日那篇战役文。
