# AA Search Index：Agent 检索层比价（晚间加深）

## 执行摘要

- 产出: 本旁支调研（**不**进晚间公众号主稿）
- 一手: @ArtificialAnlys Search Index 公告全文（站点独立页本环境多路径 404）
- 方法: 固定模型 GPT-5.6 Luna + Stirrup harness，只换 search provider；Index = 三 benchmark 等权
- 首发: Parallel 75 / Exa 74 / Firecrawl 73；model-only baseline 33
- 关键账本: 更贵的搜索档可以因少烧模型 token 而总账更低（例 $0.084 vs $0.11）
- 本地动作: 空结果率、可核对引用、p95、美元/任务；榜单是 market_view


## 问题

Agent 工作台里「挂哪个搜索 API」正在变成可横向比较的基础设施。Artificial Analysis 发布 Search Index，按 quality / cost / speed 评 **被 agent 调用时** 的搜索供应商。

## 来源信号

- X Brief / Seeds 08-18
- https://x.com/ArtificialAnlys/status/2089755262915936661 （晚间 opencli likes 约 884）
- 材料包: `DeepResearch/2026-08-19-evening-origin-git-wal-aa-search/02-dump-aa-search-index.md`

## 方法（写进选型笔记）

| 项 | 口径 |
|----|------|
| 模型 | GPT-5.6 Luna (medium)，全员相同 |
| harness | Stirrup（开源 agent harness） |
| 变量 | 仅 search provider |
| 轮次 | 每任务最多 25 turns |
| 搜索返回 | native payload，snippet 模式标准化；最多 10 条；过滤 contamination |
| Index | DeepSearchQA（900，F1）+ BrowseComp（200 难子集）+ AA-Omniscience（600 私有，6 域）等权平均 |
| 费用时间 | **模型推理 + 搜索**合计 per task |
| 对照 | 同模型无工具单次回答（baseline 33） |
| 首批 | Parallel, Exa, Firecrawl, You.com, Tavily, Keenable, Brave；11 results / 7 providers |

## 首发结果（market_view）

| Provider 方向 | Search Index | 备注 |
|---------------|--------------|------|
| Parallel | 75 | 与 advanced / turbo 分档有关 |
| Exa | 74 | |
| Firecrawl | 73 | |
| 全场有搜索 | 65-75 | 相对 baseline 33 大幅抬升 |
| Parallel advanced vs basic 总账 | $0.084 vs $0.11 | 更高质量结果可砍模型 token（例中超过 40%），搜索更贵但总账更低 |
| Parallel turbo | 查询更快（0.51s vs basic 1.03s），Index 67 | **快查询不等于快完成任务**；总任务时间接近 |

## 本地探针模板（今天就能做）

1. 同一 agent 任务脚本，只换 SEARCH_API_KEY / provider。
2. 记: 任务成功率、空结果率、最终答案可核对引用比例、p95 时延、美元/任务。
3. 与 AA 榜对照时标注: 你的模型 / harness / 题集 不等于 Luna + Stirrup + AA 私有题。
4. 不要把 Index 第一名写进采购合同当唯一依据。

## 工程判断

1. 检索质量会反噬模型 token 账单；便宜搜索不一定便宜任务。
2. scorecard 是 **market_view**；生产还要看地区延迟、合规、日志留存。
3. 站点榜单页本 slot 404，主句只锚定推文。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-18-X-Hot-Brief_OpenAI-RL暂停-ClaudeCode额度-OriginGit]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-18-X-seeds_OpenAI-RL暂停-ClaudeCode额度-OriginGit]]
