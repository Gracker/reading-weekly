# 调研 · Codex experimental context management

## 执行摘要

- 产出：`调研/2026-09-06-调研-Codex-experimental-context-management.md`
- 材料：`DeepResearch/2026-09-06-morning-Codex-experimental-context-management-研究材料/`
- 主 Content：`Content/Drafts/2026-09-06-公众号草稿-Codex-笔记与可搜索历史.md`
- 关键事实：官方字段句完整；登录边界写进 description；社区「变默认/大省额度」非 changelog
- 未做：本机打开开关后的长任务 A/B（未改生产 config）


## 唯一问题

满窗之后，Codex 是继续把历史压成一份摘要，还是改成「笔记 + 可搜索历史」？官方边界卡在哪？

## 来源分层

| 层级 | 内容 | 来源 |
|------|------|------|
| 产品文档 | 字段名、默认关、notes+searchable history、Plus/Pro/Pro Lite 登录 | [Config Reference](https://developers.openai.com/codex/config-reference) |
| 官方人员转述 | Astra 引入 preserve/retrieve、跨窗 notes | @gabrielchua（OpenAI DX） |
| 社区操作 | TOML 片段、新建任务、API Key 暂不支持 | MaxForAI / songkeys / daniel_mac8 等 |
| 负面 anecdotal | Sol 上检索慢、忘刚做的 PR | @aienginerd |
| 本地 | model_context_window=500000；无 experimental_mode 键 | ~/.codex/config.toml 只读 |

## 官方字段（裁决句）

`features.context_management.experimental_mode`（boolean）：

> Enable experimental context management (off by default). Rather than repeatedly compressing context into a single summary, it uses notes and searchable history to preserve accumulated details. Requires ChatGPT sign-in on Plus, Pro, or Pro Lite.

## 开启（社区与文档一致部分）

```toml
[features.context_management]
experimental_mode = true
```

保存后新开任务。旧会话是否热更新：社区倾向「要新 session / 重启」，官方字段未写热更新语义。

## 边界表

| 项 | 状态 |
|----|------|
| 默认 | off |
| 登录 | ChatGPT sign-in；Plus / Pro / Pro Lite |
| API Key 路径 | 社区多称不支持；与官方「Requires ChatGPT sign-in」同向 |
| 几周变默认 | 仅社区预期（songkeys 等），非 config-reference |
| 额度下降 % | personal_experience，非 SLA |
| token_budget 三键捆绑 | 社区配方；本机文档摘录未见表项字面 |
| 与 model_context_window | 正交：窗多大 vs 满了怎么管 |

## 和 08-17 三层对账

不并题。三层稿管窗口数字；本稿管满窗策略。互链即可。

## 核对动作（研究笔记）

1. 打开 config-reference，核对字段 description 是否仍含 Plus/Pro/Pro Lite。
2. 读本地 toml 是否已有 experimental_mode。
3. 若订阅符合：实验会话打开 → 新任务 → 故意制造一次跨工具细节回问。
4. 记录模型（Astra vs 其他）与是否 fork 自旧 Sol 会话。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-09-05-X-Hot-Brief_WikiDisclosure-CodexContext-AstraDay2]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-09-05-X-seeds_WikiDisclosure-CodexContext-AstraDay2]]
- https://developers.openai.com/codex/config-reference
