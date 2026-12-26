# 编者说明

Erwin（@ErwinWu000）2026 年 9 月 2 日发在 X 的长帖，原文没有另起标题，这里以首段为题。正文把 AI 编程拆成目标对齐、路径探索、循迹前行三步，例子是微信登录和购买会员；作者自述来自大厂实习和日常 AI 开发，没有给出对照实验或量化结果。

- 文中 grill-me、grill-with-docs、wayfinder、research、prototype、to-spec、to-ticket 均出自 matt pocock/skills；docs-by-versions 是作者自制项目，短链指向 GitHub 仓库 DrErwin/docs-by-version。
- 文末两张信息图是原帖配图；图后另附卡颂（@kasong2048）的引帖原文，属另一位作者对该帖的评论，单独署名。
- 「这篇帖子的知识密度非常大」为作者自述。
- 图中文字按信息意义转写，代码名、工具名与英文标签保留原文。

## 图中文字（编者转写，按图序）

### 图 01

AI CODING ENGINEERING CLOSED LOOP
AI 编程的三步工程闭环

1. 目标对齐 (Target)
业务问题 (Problem Domain) → grill me (苏格拉底追问) → 明确规格 (PRD / Spec)
grill me 右侧分注：消除隐性假设；建立唯一事实 (SSOT)

2. 路径探索 (Path Topology)
路径四维权衡：复杂 / 维护 / 成本 / 可逆
分支：方案 A (不可行) ✗；方案 B (选定) ✓ → Tracer Bullet 闭环
右侧并列：wayfinder (全局拓扑)；research (技术探针)；prototype (示踪弹验证)

3. 执行纠偏 (Execution)
变更分析 → To Tickets (工单)
架构同步 → To Spec (快照)
两者共同指向：防止上下文漂移 (Context Drift)
验收交付 → API 契约测试 (后端) + E2E 用户旅程 (前端) → 击破虚假绿灯 (False Green Paradox) !

三框自上而下。左侧回路从执行纠偏经「迭代优化 / 持续进化 (Repeat)」回到目标对齐，右侧回路直接返回目标对齐。

### 图 02

盲盒式 AI 编码 vs 系统性工程闭环
Blind-box AI Coding vs Systematic Engineering Closed Loop

| 模块 | ✗ 盲盒式 AI 编码（常见陷阱） | ✓ 系统性工程闭环（推荐实践） |
| --- | --- | --- |
| 需求输入 | 模糊 Prompt（“加个微信支付”） ↳ AI 基于概率强行脑补 | grill me 连续边界追问 ↳ 剥离隐性假设，输出 Spec |
| 技术选型 | 直接采纳 AI 的第一条建议 ↳ 掉入局部方案陷阱 | wayfinder + prototype ↳ 四维评估，示踪弹先探通 |
| 开发迭代 | 闭眼点 Accept，无记录修改 ✗ ↳ 对话多轮后上下文漂移 | To Spec + To Tickets ↳ 状态快照同步，变更可追溯 |
| 测试交付 | 单元测试全绿即上线 ↳ 虚假绿灯（界面一跑就崩） | BDD 核心用户旅程验收 ↳ 最小可用 E2E 真实链路跑通 |

★ 核心差异：不是 AI 会不会写，而是你是否建立了可追溯、可验证、可纠偏的工程闭环。
