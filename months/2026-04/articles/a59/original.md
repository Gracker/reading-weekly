---
tags:
  - ai
  - tools
  - network
  - research

# 三大 AI 编程框架对比调研

> 调研日期：2026-04-02
> 视频来源：https://youtu.be/Y9hR2M4FE4I（三大AI编程框架 - 做对了什么？还可以如何优化？）

## 一、框架概览

### 1. Superpowers — 通过流程纪律约束过程（Constraining the Process）

| 维度 | 内容 |
|------|------|
| **仓库地址** | https://github.com/obra/superpowers |
| **Stars** | ~124,400（全球排名 #59） |
| **作者** | Jesse Vincent（Prime Radiant） |
| **协议** | MIT |
| **平台支持** | Claude Code、Cursor、Codex、OpenCode、Copilot、Gemini CLI |

**核心设计理念**：将 AI 编码代理的输出从"概率性猜测"提升为"可验证的工程产出"。通过一套可组合的技能（Skills）系统，强制 AI 遵循严格的软件开发方法论。

**架构特点**：
- **技能自动触发**：AI 在处理任何任务前自动检查并调用相关技能（非建议，是强制工作流）
- **Brainstorming**：苏格拉底式提问 → 明确需求 → 生成设计文档 → 用户分段确认
- **Writing Plans**：将需求拆解为 2-5 分钟的微任务，精确到文件路径、代码、验证步骤
- **TDD 强制**：RED → GREEN → REFACTOR 循环，测试先行，删除在测试前写的代码
- **Subagent-Driven Development**：每个任务由独立子代理执行，两阶段审查（规格合规 → 代码质量）
- **Git Worktrees**：隔离工作区，保持主分支清洁

**适用人群**：追求代码质量、工程纪律的团队和个人开发者。尤其适合需要生产级可靠性的项目。

**优势**：
- 流程最严谨，覆盖从设计到交付的完整链路
- 自动化程度高，Claude 可自主工作数小时不偏离计划
- 社区活跃，有官方插件市场

**劣势**：
- 学习曲线较陡，需要理解 TDD、YAGNI、DRY 等工程原则
- 流程较重，对快速原型或小任务可能过度设计
- 主要面向 Claude Code 生态

---

### 2. GSD (Get Shit Done) — 通过上下文隔离约束环境（Constraining the Environment）

| 维度 | 内容 |
|------|------|
| **仓库地址** | https://github.com/gsd-build/get-shit-done |
| **Stars** | ~46,600 |
| **作者** | TÂCHES |
| **协议** | MIT |
| **平台支持** | Claude Code、OpenCode、Gemini CLI、Codex、Copilot、Cursor、Windsurf、Antigravity |

**核心设计理念**：解决 Context Rot（上下文腐烂）——LLM 在长会话中输出质量退化的问题。通过上下文工程，为每个子任务提供干净的上下文窗口。

**架构特点**：
- **阶段化工作流**：Plan → Execute → Review，每阶段目标清晰
- **干净上下文窗口**：每个子任务/阶段使用独立的 ~200K token 上下文，防止污染
- **Subagent 编排**：Researcher、Planner、Executor、Verifier、Debugger、Codebase Mapper 等专业子代理并行协作
- **原子任务 + 原子提交**：小任务计划 → 内建验证 → 每完成一个任务产生一次 Git 提交
- **Spec 驱动开发**：PROJECT.md、REQUIREMENTS.md、ROADMAP.md 等结构化文档锚定目标
- **质量门禁**：Nyquist Layer 在编码前将测试覆盖映射到需求；Schema drift detection、Security enforcement、Scope reduction detection
- **GSD v2**：从 Prompt 框架演进为独立 CLI（基于 Pi SDK），直接控制 Agent 会话

**适用人群**：独立开发者、创意型建设者。不需要企业级仪式感，只需"告诉它你要什么，它就帮你建"。

**优势**：
- 最轻量，安装最快（`npx get-shit-done-cc@latest`）
- 多平台支持最广（9 个运行时）
- 上下文工程方法论最成熟，直击 LLM 核心痛点
- "No enterprise roleplay bullshit" 的务实定位

**劣势**：
- 流程纪律不如 Superpowers 严格（不强制 TDD）
- 缺乏多角色审查视角（对比 gstack）
- 生态和社区规模相对较小

---

### 3. gstack — 通过角色治理约束视角（Constraining the Perspective）

| 维度 | 内容 |
|------|------|
| **仓库地址** | https://github.com/garrytan/gstack |
| **Stars** | ~56,500（全球排名 #312） |
| **作者** | Garry Tan（Y Combinator CEO） |
| **协议** | MIT |
| **平台支持** | Claude Code、Codex、OpenCode、Factory Droid |

**核心设计理念**：将 Claude Code 变成一个虚拟工程团队。通过 23 个专业角色 + 8 个强力工具（全部以 Slash Command 实现），从不同专业视角审视产品。

**架构特点**：
- **23 个专业角色**：CEO（产品策略）、Engineering Manager（架构）、Designer（UI/UX）、QA Lead（浏览器测试）、Security Officer（OWASP+STRIDE 审计）、Release Engineer（部署）等
- **关键命令**：
  - `/office-hours`：YC 风格强迫性问题，重新审视产品定义
  - `/plan-ceo-review`：从 CEO 视角重思业务逻辑
  - `/design-review`：多维度量化打分
  - `/review`：代码审查
  - `/qa`：真实浏览器环境测试 + 自动回归
  - `/codex`：调用 OpenAI 独立审查，多 AI 交叉验证
  - `/ship`：准备 PR
  - `/cso`：安全审计
  - `/retro`：项目回顾
- **全部 Markdown 实现**：技能以 SKILL.md 文件形式存在，可定制、可扩展
- **多 AI 交叉验证**：/codex 命令调用 OpenAI 做独立审查

**适用人群**：创始人、CEO、技术负责人。尤其是"一个人当一支队伍"的场景。

**优势**：
- 视角最丰富，从产品战略到安全审计全覆盖
- 名人效应（Garry Tan）带来巨大关注度和社区
- 多 AI 交叉验证是独特卖点
- 实战验证充分（60 天 60 万行生产代码）

**劣势**：
- Build 阶段存在结构性缺口（详见下文分析）
- Token 消耗大（23 个角色的详细审查成本高）
- 快速迭代导致学习曲线陡峭
- 长期记忆/制品检索能力不足
- 主要面向 Claude Code 生态

---

## 二、对比矩阵

| 维度 | Superpowers | GSD | gstack |
|------|-------------|-----|--------|
| **核心约束维度** | 过程（Process） | 环境（Environment） | 视角（Perspective） |
| **解决的核心问题** | AI 输出缺乏工程纪律 | 上下文腐烂导致质量退化 | 单一视角遗漏关键问题 |
| **方法论** | 技能系统 + 强制工作流 | 上下文工程 + 阶段化工作流 | 角色扮演 + 多 AI 交叉验证 |
| **Stars** | ~124K | ~47K | ~57K |
| **平台支持** | 6 个 | 9 个 | 4 个 |
| **流程严谨度** | ★★★★★ | ★★★☆☆ | ★★★★☆ |
| **上下文管理** | ★★★☆☆ | ★★★★★ | ★★☆☆☆ |
| **多角色审查** | ★★☆☆☆ | ★★☆☆☆ | ★★★★★ |
| **上手难度** | 高 | 低 | 中 |
| **Token 效率** | 中 | 高 | 低 |
| **生产验证** | 广泛社区使用 | Amazon/Google/Shopify 工程师使用 | Garry Tan 个人 60 万行实战 |
| **互补性** | 提供过程纪律 | 提供环境隔离 | 提供视角多样性 |

## 三、互补性 vs 竞争性分析

### 互补性（三者正交设计，可叠加使用）

三者分别约束了 AI 编程的不同维度：
1. **Superpowers** 约束"怎么干"（How）—— 流程纪律
2. **GSD** 约束"在什么条件下干"（Where/When）—— 上下文环境
3. **gstack** 约束"从什么角度看"（Who/What）—— 角色视角

理论上可以组合使用：
- Superpowers 提供开发流程 + GSD 提供上下文管理 + gstack 提供审查视角
- 例如：用 GSD 的上下文隔离来运行 Superpowers 的 TDD 流程，再用 gstack 的 /review 做多角色审查

### 竞争性

- **Superpowers vs GSD**：在"流程编排"层面有重叠。Superpowers 更重（强制 TDD、系统化调试），GSD 更轻（聚焦上下文工程）
- **gstack vs 其他两者**：gstack 的角色治理是独特卖点，但在实际编码执行层面，既不如 Superpowers 严谨，也不如 GSD 轻量
- **选型建议**：追求代码质量 → Superpowers；追求速度和效率 → GSD；追求产品完整性和多视角 → gstack

## 四、gstack Build 阶段的结构性缺口

gstack 在"Plan → Review → Ship"链路中表现优异，但在 Build（编码执行）阶段存在明显缺口：

1. **无强制 TDD 流程**：gstack 的 /review 和 /qa 是事后审查，不像 Superpowers 那样在编码过程中强制 RED-GREEN-REFACTOR
2. **无上下文隔离机制**：gstack 的所有角色共享同一上下文窗口，没有 GSD 的"干净上下文"策略，长会话质量退化问题依然存在
3. **无原子任务拆分**：gstack 的 /autoplan 生成计划，但不像 Superpowers 那样将任务拆分到 2-5 分钟粒度，也不像 GSD 那样每个子任务对应原子提交
4. **制品持久化不足**：规划输出、审查反馈、回顾结论的长期记忆和检索机制"比这些制品的重要性弱得多"
5. **Token 消耗与效果的平衡**：23 个角色的详细审查消耗大量 Token，但对编码执行本身的质量提升有限

**结论**：gstack 是优秀的"产品思维 + 审查"框架，但不是一个完整的"编码执行"框架。它的 Build 阶段需要与 Superpowers 或 GSD 补充。

## 五、跨框架集成的技术瓶颈

1. **SKILL.md 标准不统一**：虽然 Anthropic 推出了 SKILL.md 规范，但三个框架的技能定义格式、触发机制、状态管理各不相同
2. **上下文窗口竞争**：同时加载多个框架的技能会挤占有限的上下文窗口，反而加剧 Context Rot
3. **子代理编排冲突**：Superpowers 和 GSD 都有自己的子代理编排策略，同时运行可能导致调度冲突
4. **状态持久化格式不兼容**：PROJECT.md（GSD）vs Design Doc（Superpowers）vs /retro 输出（gstack）格式各异，难以统一检索
5. **触发机制重叠**：多个框架的技能可能对同一事件触发不同的工作流，产生矛盾指令

> **编者注（内部决策/配置隔离）**：以下内容为原作者面向自身环境与本地配置做出的选型、实施或落地判断，属于内部调研决策记录，不作为本书的公开结论或通用建议。原文保留在此仅供对照。

## 六、与 SmartPerfetto 项目的关联分析

### SmartPerfetto 项目定位
SmartPerfetto 是将 AI Agent 与 Perfetto（Android 系统级 Trace 分析工具）结合的项目，通过自然语言分析 Android 系统性能、功耗、稳定性等问题。

### 架构选型参考

| SmartPerfetto 需求 | 推荐框架/方法 | 理由 |
|---------------------|---------------|------|
| **Trace 分析流程标准化** | Superpowers 的 Writing Plans | Trace 分析需要严格的步骤（加载 → 过滤 → 关联 → 归因 → 建议） |
| **大 Trace 文件的上下文管理** | GSD 的上下文隔离 | Perfetto Trace 可达数百 MB，需要干净的上下文窗口分段分析 |
| **多维度性能审查** | gstack 的角色治理 | 性能分析需要从 CPU、内存、IO、功耗等多个视角审视 |
| **分析结果的可追溯性** | GSD 的原子提交 + Spec 驱动 | 每个分析结论应对应具体的 Trace 数据和推理链 |
| **持续迭代的分析质量** | Superpowers 的 TDD 思路 | 将分析规则测试化（已知 Trace → 预期结论 → 验证） |

### 具体启发

1. **借鉴 GSD 的上下文工程**：SmartPerfetto 在处理大型 Trace 时，应为每个分析维度（启动、滑动、功耗）分配独立的上下文窗口，避免 Context Rot
2. **借鉴 Superpowers 的子代理模式**：不同性能维度可由专业子代理并行分析，最后由主代理汇总
3. **借鉴 gstack 的角色思维**：可以设计"性能专家""功耗审计员""用户体验官"等角色，从不同视角审视同一 Trace
4. **三框架融合思路**：用 GSD 管理上下文 → 用 Superpowers 约束分析流程 → 用 gstack 的多角色做最终审查

## 七、关键洞察

1. **AI 编程框架的核心价值不是"让 AI 写更多代码"，而是"让 AI 写更可靠的代码"**。三个框架分别从过程、环境、视角三个正交维度解决了可靠性问题。

2. **Context Rot 是当前 LLM 编程的最大瓶颈**。GSD 是唯一将此作为核心问题来解决的框架，这使它在长会话、大项目中具有独特优势。

3. **角色治理是产品层面的创新**。gstack 证明了"让 AI 扮演不同角色"不仅能提升代码质量，更能提升产品决策质量。这是传统工程框架（包括 Superpowers 和 GSD）都忽略的维度。

4. **Build 阶段是所有框架的共同短板**。三个框架都在"规划和审查"上投入最多，但在"编码执行"环节，要么依赖 AI 原生能力（gstack），要么过于僵化（Superpowers 的强制 TDD）。

5. **框架的真正差异化不在功能列表，而在哲学立场**。Superpowers = 工程师思维（流程为王），GSD = 创业者思维（效率为王），gstack = CEO 思维（决策为王）。

## 八、信息来源

- Superpowers GitHub：https://github.com/obra/superpowers
- GSD GitHub：https://github.com/gsd-build/get-shit-done
- gstack GitHub：https://github.com/garrytan/gstack
- 视频来源：https://youtu.be/Y9hR2M4FE4I
- Superpowers 博客：https://blog.fsck.com/2025/10/09/superpowers/
- GSD Discord：https://discord.gg/gsd
