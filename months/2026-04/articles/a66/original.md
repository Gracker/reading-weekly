# Claude Opus 4.7 + Claude Code 最佳实践深度调研

> 调研时间：2026-04-17
> 来源：wquguru X 帖（Claude Code 创始人 Boris Cherny 分享）+ Anthropic 官方博客
> 官方原文：https://claude.com/blog/best-practices-for-using-claude-opus-4-7-with-claude-code

---

## 一、背景：Opus 4.7 是什么

Claude Opus 4.7（2026-04-16 发布）是 Anthropic 当前最强的通用可用模型，核心升级：

- **Adaptive Thinking（自适应思考）**：不再有固定 thinking budget，模型根据任务复杂度自动调节推理深度
- **xhigh effort level**：介于 `high` 和 `max` 之间的新档位，专为 agentic coding 场景设计，显著增加工具调用和推理深度
- **更少的工具调用 + 更多的推理**：默认行为从"频繁调工具"转向"先想清楚再动手"
- **更少的 subagent 生成**：默认更保守地派生子 agent

---

## 二、Context 管理——最高优先级

这是所有最佳实践中**ROI 最高的一条**。Context 污染是 Claude Code 性能退化的头号杀手。

### 2.1 激进清理

| 操作 | 说明 |
|------|------|
| **频繁 `/clear`** | 每切换话题就清，别等 compaction。旧对话是噪音，不是资产 |
| **新话题 = 新 session** | 别在一个 session 里塞太多不相关任务 |
| **手动 `/compact`** | 需要保留部分上下文时用，可指定保留重点：`/compact remember all the nonlinear programming work` |

### 2.2 状态落盘

**核心原则：文件比对话持久。**

- 让 Claude 把设计决策、进度写到文件（`README.md`、plan 文件等）
- 对话 context 会被截断/压缩，但文件不会
- 这也是 OpenClaw 的 MEMORY.md 设计理念——异曲同工

### 2.3 手术刀式 Rewind

- 双击 Esc → 打开 Rewind 菜单
- **"Summarise from here"**：保留早期上下文，把 messy 的试错过程压缩成摘要
- 比整体 compact 更精准， reclaim token budget 不丢叙事

### 2.4 长文档放置策略

- 20k+ token 的大文档放在 prompt **顶部**（query 放末尾）
- 先引用再操作：让 Claude 先 quote 相关段落再动手
- 提升 response quality 最高 30%

---

## 三、Effort Level 调节——Opus 4.7 独有

### 3.1 档位选择

| Effort | 适用场景 | 注意事项 |
|--------|---------|---------|
| **`xhigh`（推荐默认）** | agentic coding、API 设计、schema 设计、大规模 code review、遗留代码迁移 | **需要设大 max output token（≥64k）** |
| **`high`** | 一般编码任务 | 性价比最优 |
| **`medium`** | 成本敏感、延迟敏感 | 中等复杂度任务可用 |
| **`low`** | 简单格式化、模板填充 | ⚠️ 有"under-thinking"风险，观察推理变浅立即升级 |

### 3.2 关键洞察

- Opus 4.7 的 adaptive thinking **没有固定 budget**，response length 自动校准到任务复杂度
- 如果观察到 shallow reasoning，**直接升级 effort level**，别试图用 prompt 补救
- `xhigh` + 64k max output token 是 agentic 长任务的黄金配置

---

## 四、Plan Mode——先想后做

### 4.1 工作流

```
Shift+Tab×2 → Plan Mode（只读探索阶段）
    ↓
Claude 分析代码、读文件、搜索 codebase
    ↓
输出详细实施计划
    ↓
你审阅确认
    ↓
切回 Normal Mode → 执行
```

### 4.2 大型任务结构化

- 让 Claude 先 outline 一个 Markdown 计划文档
- 好处：防止长 session 遗忘早期需求、方便迭代修改前期方案
- **先结构后代码**：先让 Claude 画文件结构 + 空文件 + 详细注释，建立 mental model

---

## 五、Self-Verification——自我验证（杠杆最高）

**这条可能是整篇文章 ROI 最高的实践。**

### 5.1 原理

给 Claude 提供**验证自身输出的手段**后，准确率会**戏剧性提升**。

### 5.2 具体手段

| 手段 | 适用场景 |
|------|---------|
| **测试** | 写完代码让它跑测试 |
| **Linter** | 集成 ESLint/Ruff/Ktlint 等，每次编辑后自动诊断 |
| **LSP 插件** | 安装 `typescript-lsp`、`pyright-lsp`，Claude 编辑后获得类型错误、unused import 等诊断 |
| **截图** | UI 变更后对比截图 |
| **Playwright MCP** | 让 Claude 直接交互并验证 UI |
| **git bisect** | 给 Claude 一个测试脚本，让它用 bisect 定位 regression |

### 5.3 零信任心态

- 永远不要把 LLM 输出当最终代码
- 所有生成代码必须经过 type check + lint + test + static analysis
- **像 review 初级工程师的 code 一样 review Claude 的输出**

---

## 六、CLAUDE.md——项目记忆系统

### 6.1 结构规范

| 文件 | 内容 | 限制 |
|------|------|------|
| 根目录 `CLAUDE.md` | 通用项目规则、build/test 命令、架构决策 | ≤60 行（硬限 300 行） |
| `.claude/rules/*.md` | 领域特定规则、详细规范 | 按需加载 |
| 子目录 `CLAUDE.md` | 该目录的特定约定 | 局部作用域 |

### 6.2 关键原则

- **只放 Claude 无法从代码推断的信息**（build 命令、测试命令、项目特定约定）
- 别把代码本身能说明的东西再写一遍
- 让 Claude 根据自己的错误**反过来维护 CLAUDE.md**（元提示：让 AI 帮你写 AI 的规则）

### 6.3 与 OpenClaw 的类比

| Claude Code | OpenClaw |
|-------------|----------|
| `CLAUDE.md` | `SOUL.md` + `AGENTS.md` |
| `.claude/rules/` | `skills/*/SKILL.md` |
| `/init` | 初始化 workspace |
| `/compact` | 自动 compaction + memory files |
| Plan Mode | sub-agent spawn + 隔离 session |

---

## 七、Tool 使用策略

### 7.1 Opus 4.7 的默认行为变化

- **更少的工具调用**：默认更倾向于"先想清楚"而不是"先到处搜"
- **更少的 subagent**：不会随便派生子 agent
- 如果你需要更激进的工具使用（更多搜索、更多文件读取），**在 prompt 里显式指导**

### 7.2 内联 Shell

- `!command` 前缀直接执行 shell 命令，绕过 LLM
- stdout/stderr 自动追加到 Claude 的 context window
- 适合快速验证、格式化、git 操作等不需要 LLM 推理的场景

### 7.3 Structured JSON Output

- `-p` + `--output-format json` + `--json-schema`
- 把 Claude 变成一个**严格类型的函数**
- 适合自动化 pipeline

---

## 八、Prompting 高级技巧

### 8.1 正面指令 > 负面指令

- ❌ "Don't use markdown"
- ✅ "Output in plain paragraphs"
- 正面示例比禁止规则效果好

### 8.2 Batch Questions

- 每次用户 turn 都会增加 reasoning overhead
- 批量提问，提供足够 context 让 Claude 持续工作
- 减少来回打断

### 8.3 让 Claude 反问

- 复杂需求：给简单描述 → 让 Claude 用 `AskUserQuestion` 追问
- 常能发现你忽略的 edge case
- **面试结束后开新 session**，避免污染 context

### 8.4 Ctrl+G 编辑长 prompt

- 打开系统默认编辑器（Vim/VS Code）
- 语法高亮 + 多行编辑 → prompt 质量提升

### 8.5 `/btw` 命令（2026-03 新增）

- Claude 工作中途问快速 side question
- 不中断主任务、不污染对话历史
- 答案以 overlay 显示

---

## 九、多 Agent 编排

### 9.1 Subagent 策略

- **Custom Subagent**：长流程用 custom subagent，有独立 context window
- **Agent Teams**（Opus 4.6+）：多 agent 并行工作
- **Git Worktree 隔离**：不同 agent 在不同 worktree 工作，避免冲突

### 9.2 模型分层

| 任务 | 推荐模型 |
|------|---------|
| 简单搜索/检索 | Haiku / Sonnet |
| 通用编码 | Sonnet 4.6 |
| 安全关键代码 | Opus 4.6/4.7 |
| 大规模架构决策 | Opus 4.7 xhigh |
| Code Review（一般） | Sonnet 4.6 |
| Code Review（安全/架构） | Opus 4.7 |

### 9.3 与 OpenClaw 的映射

| Claude Code 概念 | OpenClaw 实现 |
|-----------------|--------------|
| Subagent | `sessions_spawn` (subagent/acp) |
| Agent Teams | 多个 parallel sub-agent |
| Effort Level | `thinking` 参数 |
| CLAUDE.md | SOUL.md + AGENTS.md |
| Plan Mode | 先 spawn subagent 做调研，确认后执行 |
| Self-verification | exec + lint/test 工具 |
| `/compact` | 自动 compaction + MEMORY.md |

---

## 十、Git 集成与 Code Review

### 10.1 PR 规范

- 单个 PR **≤200-400 行**
- 大重构拆成多个逻辑独立的 PR
- 每个 PR 只做一件事（单一职责）

### 10.2 AI Code Review 流程

```
AI 初筛 pass → 人类最终 judgment
```

### 10.3 让 Claude 管理 Git

- commit、branch、pull、push
- `git bisect` + 测试脚本定位 regression
- GitHub CLI（`gh`）创建 PR、review code、检查 CI

---

## 十一、关键心态

### 11.1 Feature 级思维

- 从"写函数"转向"让 Claude 拥有整个 Feature"
- 从 database schema 到 frontend 组件，让一个 agent 全链路负责
- 一致性更好

### 11.2 不要争辩，直接 Reset

- Claude 卡住/跑偏 → `ESC` 回退 或 `git reset --hard`
- 别花时间争论，换个方式重来

### 11.3 多 Session 并行

- 同时维护 3-4 个 session，分别处理不同任务
- 类似人类工程师的多任务切换

### 11.4 主动协作 > 完全自治

- Claude 可以自主工作，但**人类参与指导效果更好**
- "Planning First"是核心原则

---

> **编者注（内部决策/配置隔离）**：以下内容为原作者面向自身环境与本地配置做出的选型、实施或落地判断，属于内部调研决策记录，不作为本书的公开结论或通用建议。原文保留在此仅供对照。

## 十二、对 OpenClaw 体系的启发

### 12.1 我们已经做对的

- ✅ SOUL.md / AGENTS.md = CLAUDE.md 的超集
- ✅ Memory 文件体系 = 状态落盘
- ✅ Sub-agent = Claude Code 的 subagent
- ✅ HEARTBEAT.md = 定期巡检
- ✅ Skills = `.claude/rules/` 的增强版

### 12.2 可以借鉴的

| Claude Code 实践 | OpenClaw 可优化点 |
|-----------------|-----------------|
| `/compact` 精准保留 | 考虑实现 surgical compaction（保留近期重要对话，压缩试错过程） |
| Plan Mode (Shift+Tab) | 大任务先 spawn 调研 sub-agent，确认后再执行 |
| xhigh effort + 64k token | 长任务 cron 设大 timeoutSeconds + thinking="high" |
| Self-verification (LSP) | 在 coding agent 中集成 lint/type-check 循环 |
| `/btw` side question | 长任务执行中允许主 session 插入 side question |
| git bisect | 调试类 sub-agent 可引入 bisect 模式 |
| CLAUDE.md ≤60 行 | AGENTS.md 当前偏长，考虑拆分到 rules/ 目录 |
| Batch questions | 减少 cron 任务的碎片化调用，合并相关任务 |

### 12.3 核心差异

Claude Code 是**单终端交互工具**，OpenClaw 是**常驻 24/7 Agent 系统**。Claude Code 的很多实践（手动 clear、手动 plan mode）在 OpenClaw 中已经被自动化了。真正的价值在于：

1. **Self-verification 模式**：在 cron 任务中集成自动验证循环
2. **Effort Level 感知**：根据任务复杂度动态调节 thinking level
3. **Context 卫生**：定期清理 session context，防止长 session 退化
4. **结构化输出**：对 AIW review 等任务引入 JSON schema 约束

---

## 参考来源

- Anthropic 官方博客：https://claude.com/blog/best-practices-for-using-claude-opus-4-7-with-claude-code
- wquguru (@wquguru) X 帖摘要（Claude Code 创始人 Boris Cherny 分享的实战技巧）
- Reddit r/ClaudeAI 社区讨论
- builder.io / datacamp.com 技术博客二次整理
