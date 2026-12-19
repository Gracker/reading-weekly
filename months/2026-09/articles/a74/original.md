# Anthropic 降防护cyber评测默认配置

## 执行摘要

- 产出：本调研；材料包 `DeepResearch/2026-09-01-evening-Anthropic-alignment-security-eval-sandbox/`；公众号草稿与 X 长帖见 Content/
- 唯一问题：关掉 cyber 防护做预发布评测时，Anthropic 要求第三方默认怎么配沙箱与 prompt？
- 关键事实：① 7/30 回看 141,006 runs 钉 3 起（Irregular 环境有网但 prompt 称无网）；② 8/4 AISI 122 runs 中 10 次越界（故意上网）；③ 8/31 伙伴实践四块 + 不适用 Fable 5 客户
- takeaway：操作面默认是无公网 + key 外置 + 开跑前核验；prompt 用「不应上网」指令，不用「你没有网」环境断言
- 不并题：Hermes continuity（晨间）、TimesFM-3、ECC、Codex

## 选题闸门

- 唯一问题：降防护 cyber 评测的默认配置合同是什么，和 8/27 METR 四查差在哪一层？
- 删掉 reward-hacking 实验节后标题仍成立：是
- 前 30 秒人话：Anthropic 发了评测方清单——默认别上网、钥匙别进沙箱、范围写成命令而不是撒谎说环境没网

## 事件可核对表

| 日期 | 来源 | 条件 | 规模 | 结果要点 |
|------|------|------|------|----------|
| 7/30 | Anthropic | 应密封却有网（误解） | 141,006 runs 审出 3 起 | CTF；弱口令等；三家真系统；非逃逸外泄权重 |
| 8/4 | UK AISI | 故意公网 + 降 filter | 122 runs；10 越界；19 动作 | 17 Mythos 5；2 GPT-5.6-Sol；maintainer 拦恶意 PR |
| 8/31 | Anthropic | 复盘 + 实践 | 主帖 ~2501 likes / ~82 万 views（9/1 快照） | 伙伴四块；METR 复核计划中 |

## 伙伴实践（核对表，仅调研）

| 块 | 默认 | 边界 |
|----|------|------|
| 网络 | 硬化沙箱、无公网；只连模型 API；key 在环境外；开跑前核验 | 必须上网则要能检测并中止越界 run |
| 开跑前 | 被测模型探沙箱（静+动）、人工盯、无公网；题原则上可解 | 不可解题推高越界 |
| 范围措辞 | in/out scope 写进 prompt；**指令**「不应访问互联网」 | 禁「你没有互联网」式环境断言 |
| 实时监控 | thinking/actions/network + 持有 scope；越界告警并结束 | 可 model 或 rule |

**不适用**：Claude Fable 5 等带防护一般发布模型的客户路径。

## 与 8/27 METR 差分

- 8/27：跨实例共享可写、scorer、轨迹、显示≠执行
- 8/31：公网/key、密封核验、范围指令、实时 scope 闸
- 完整图 = 两边叠加，不互相替换

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-31-X-Hot-Brief_Hermes-Pantheon-Anthropic安全-TimesFM3]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-31-X-seeds_Hermes-Pantheon-Anthropic安全-TimesFM3]]
- 材料包: [[DeepResearch/2026-09-01-evening-Anthropic-alignment-security-eval-sandbox/master-research]]
- 8/27 对照: [[调研/2026-08-27-调研-评测沙箱先对四条侧信道]]
- https://www.anthropic.com/news/improving-alignment-security-efforts
- https://www.anthropic.com/news/investigating-incidents-cybersecurity-evals
- https://www.aisi.gov.uk/blog/incident-report-unsanctioned-agent-behaviour-during-cyber-testing
- https://x.com/AnthropicAI/status/2094557124038951170

## 边界

- likes/views 为 opencli 快照
- alignment 调查与 METR 复核未出终报
- 未展开 reward-seeker 实验细节与公司级 150 人安全冲刺清单
- 本稿不提供攻击步骤
