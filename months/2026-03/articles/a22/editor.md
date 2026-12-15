本书编者注（AI 辅助）

原稿与图示分别写有 `disable-model-invocation`、`disable-auto-invoke`、`disableModelInvocation`，正文分叉命令为 `--fork`，图 6 为 `--fork-session`。所收版本材料没有证明这些拼写或参数等价，也未验证各写法在相应旧版中的有效性，不能按近似含义替换使用。三月稿的 `npx skills add tw93/claude-health` 仍按冻结版本保留，不以现站的 waza 插件安装段替写。

通知和检查命令是项目里的配置示例，不能据 JSON 排版完整就认为可以直接照用。两处 `cargo check 2>&1 | head -30` 与 Lua 管道都没有在所示片段中设置管道失败传播，最后的 head 成功可能掩盖前面的检查失败。Lua 命令引用的 `$FILE` 在片段中未定义，也未加引号。官方钩子参考说明，文件路径来自事件的标准输入 JSON；不能假设系统会替这段代码设置 `$FILE`。示例里的 `matcher: Edit` 是工具匹配条件，所示 `pattern` 不能当作已经验证有效的文件过滤器。`PostToolUse` 在工具完成之后运行，不能追溯阻止已经发生的编辑。原例保留；这些局部缺陷不影响其关于上下文分层、隔离和验证标准的讨论。参见 [Claude Code hooks reference](https://code.claude.com/docs/en/hooks)。

本书编者补译（AI 辅助）

以下译文对应 Tw93 文中的英文提示、示例说明和引语。配置里的命令、路径与字段名保持原样。

**压缩上下文。** 按优先级保留五类内容。

1. 架构决策，绝不概括。
2. 改过的文件及关键改动。
3. 当前验证结果，通过还是失败。
4. 未完成的待办事项与回滚说明。
5. 工具输出，可以删除，只保留通过或失败的结果。

**发布前检查。** 准备发布时，用这项技能确认构建、版本和冒烟测试。下面每项都得通过。

- 发布构建 `cargo build --release` 成功。
- `cargo clippy -- -D warnings` 检查干净。
- 已提高 Cargo.toml 中的版本号。
- 已更新 CHANGELOG。
- 在干净环境中运行 `kaku doctor` 能通过。

逐项报告通过或失败。凡是失败的，都必须在发布前修好。

**配置迁移。** 迁移配置结构。只有收到明确请求才能运行。先备份配置文件，再做一次试运行。确认输出后才去掉 `--dry-run` 应用迁移。最后核验 `kaku doctor` 的检查项是否全部通过。需要回滚时，用备份覆盖配置文件。

**运行诊断。** Kaku 崩溃、卡死或运行表现异常时使用。收集 `kaku doctor` 的完整输出、日志目录最后 50 行和插件列表。

| 症状 | 先检查什么 |
| --- | --- |
| 启动时崩溃 | doctor 输出，再查 Lua 语法错误 |
| 渲染异常 | GPU 后端与终端能力 |
| 配置没生效 | 配置路径和结构版本 |

报告按根因、影响范围、修复步骤和验证命令排列。

**两种技能描述。** 较长的写法是「这项技能帮你审查 Rust 项目的代码改动。它检查常见问题，如不安全代码、错误处理……想在合并前确保代码质量时就用它。」短写法是「用于审查拉取请求，重点检查正确性。」

**工具与缓存。** 「help with backend」意为「帮忙处理后端工作」。「Cache Rules Everything Around Me」可译作「我身边的一切都由缓存说了算」。通知示例中的两条消息分别是「正在运行 cargo check……」和「任务已完成」。后面的 Kaku 配置会显示「正在检查 Rust……」或「正在检查 Lua 语法……」。

**验证。** 修改后端要做测试和静态检查。修改 API 时更新 `tests/contracts/` 下的契约测试。界面如果有视觉变化，就保留改动前后的截图。要算完成，所有测试和静态检查都得通过，除非已经明确跟踪，否则不能留下待办事项。

**项目约定。** 构建和测试一节依次列出安装、开发、测试、类型检查和静态检查。架构边界要求把 HTTP 处理器放在 `src/http/handlers/`，领域逻辑放在 `src/domain/`，共享类型放在 `src/contracts/`。不要把持久化逻辑写进处理器。

领域层优先用纯函数。没有明确理由，不得引入新的全局状态。复用 `src/errors/` 现有的错误类型。

- 未经明确批准，绝不改动 `.env`、锁文件或持续集成系统的密钥。没查过所有调用位置，绝不删除功能开关。没跑测试，绝不提交。
- 提交前总要展示改动差异。用户能感知的改动总要写进变更日志。
- 后端改动需测试并做静态检查，API 改动需更新契约测试，界面改动要留前后截图。
- 压缩时保留架构决策（绝不概括）、改过的文件及关键变化、当前通过或失败的验证命令、未消除的风险、待办事项和回滚说明。

项目约定示例后那句话是「更新你的 CLAUDE.md，别让自己再犯同样的错误。」

---

本书编者原图转写与补译（AI 辅助）

以下文字来自本篇原图的可见区域，转写和中文补译由本书编者整理，使用 AI 辅助。原图及其中的标识符保留；看不清或原图未显示的内容不作补写。

## 图 2：原 SVG 的文字与补译

- `Your prompt`
- `agentic loop`
- `Gather context`
- `Take action`
- `Verify results`
- `Done`
- `You: interrupt, steer,`
- `or add context`

**本书编者补译（AI 辅助）：**你的提示词 → 智能体循环：收集上下文 → 采取行动 → 验证结果 → 完成。用户可以中断、引导或补充上下文。

## 图 3：原 SVG 的文字与补译

- `When features load into context`
- `Session start`
- `On use`
- `Isolated`
- `Context window`
- `CLAUDE.md`
- `Full content, every request`
- `MCP servers`
- `Tool definitions, every request`
- `Skills*`
- `Descriptions (default)`
- `Skills`
- `Full content on use`
- `Separate context`
- `Subagents`
- `Fresh, isolated`
- `Hooks`
- `Run externally, zero cost`
- `Always in context`
- `Loads on use`
- `Outside main context`
- `*Skills with disableModelInvocation: true load nothing until you invoke them`

**本书编者补译（AI 辅助）：**功能何时加载到上下文：会话开始时，CLAUDE.md 的全文和 MCP 服务器的工具定义随每次请求进入上下文；技能默认只载入描述，使用时才载入完整内容。子代理使用全新、隔离的独立上下文。钩子在外部运行，图中标为“零成本”。图例分别是“始终在上下文”“使用时载入”“主上下文之外”。脚注：标记 disableModelInvocation: true 的技能，在你主动调用前不加载任何内容。字段拼写照录图中标识，不作为配置语法纠正。

## 图 4：原图可见文字与补译

### 全部可读文字及英文中译
按由上到下、由左到右的顺序转写：

| 原图文字 | 完整中译 |
|---|---|
| Context Economics Progress Bar | 上下文经济学进度条 |
| (200K token limit) | （200K 词元上限） |
| 12.5% | 12.5% |
| 87.5% | 87.5% |
| 可用上下文 | — |
| 5 MCP Servers | 5 个 MCP 服务器 |
| 固定开销 | — |
| (25,000 tokens) | （25,000 个词元） |

**图中对应关系：**
- 左侧橙色填充区下方标注“12.5%”，通过折线箭头指向“5 MCP Servers”；其下为“(25,000 tokens)”，右侧为“固定开销”。
- 右侧未填色区域下方标注“87.5%”，其下为“可用上下文”。
- 顶部标题右侧注明“(200K token limit)”。

原图无表格、代码、脚注，也无其他可读条件或否定文字。

## 图 5：原图可见文字与补译

### 全部可读信息及中译
以下保留原文数字、大小写、标点、文件名和标识符；中译不补全原图截断内容。

#### 顶部及左侧信息

| 原文 | 中译 |
|---|---|
| `Claude Code v2.1.72` | Claude Code，版本 v2.1.72 |
| `Welcome back Tw93!` | 欢迎回来，Tw93！ |
| `Sonnet 4.6 · Claude Pro · Tw93` | Sonnet 4.6 · Claude Pro · Tw93（模型／产品名称与用户标识保留） |
| `/Users/tang` | 路径：`/Users/tang` |

#### 右上提示和活动信息

**原文：**
```text
Tips for getting started
Run /init to create a CLAUDE.md file with instructions for Claude
Note: You have launched claude in your home directory. For the best experience, launc
```

**逐项中译：**
- `Tips for getting started`：入门提示。
- `Run /init to create a CLAUDE.md file with instructions for Claude`：运行 `/init`，创建一个包含 Claude 指令的 `CLAUDE.md` 文件。
- `Note: You have launched claude in your home directory. For the best experience, launc`：注意：你已在主目录中启动了 claude。为了获得最佳体验，`launc`［原图在此截断，末尾词不完整，不补译］。

**原文：**
```text
Recent activity
No recent activity
```

**中译：**
- 最近活动。
- 没有最近活动。

#### 命令及上下文用量

**原文：**
```text
❯ /context
└ Context Usage
claude-sonnet-4-6 · 18k/200k tokens (9%)
Estimated usage by category
```

**中译：**
- `/context`：命令，标识符不翻译。
- `Context Usage`：上下文使用量。
- `claude-sonnet-4-6 · 18k/200k tokens (9%)`：`claude-sonnet-4-6` · 18k/200k 词元（9%）。
- `Estimated usage by category`：按类别估算的使用量。

下列为原图分类列表的逐行转写，整理成表格；原图并非带表头的表格。

| 原文类别 | 原文数量 | 原文占比 | 完整中译 |
|---|---:|---:|---|
| `System prompt:` | `3.6k tokens` | `(1.8%)` | 系统提示词：3.6k 词元（1.8%） |
| `System tools:` | `10.5k tokens` | `(5.2%)` | 系统工具：10.5k 词元（5.2%） |
| `Custom agents:` | `2k tokens` | `(1.0%)` | 自定义智能体：2k 词元（1.0%） |
| `Memory files:` | `809 tokens` | `(0.4%)` | 记忆文件：809 词元（0.4%） |
| `Skills:` | `608 tokens` | `(0.3%)` | 技能：608 词元（0.3%） |
| `Messages:` | `664 tokens` | `(0.3%)` | 消息：664 词元（0.3%） |
| `Free space:` | `149k` | `(74.4%)` | 空闲空间：149k（74.4%）。该行原文未写 `tokens`。 |
| `Autocompact buffer:` | `33k tokens` | `(16.5%)` | 自动压缩缓冲区：33k 词元（16.5%） |

**左侧用量图：**为 10 行、每行 10 个位置的符号网格，无额外文字或数字。自上而下可见：
1. 7 个灰色圆柱图标、1 个蓝色圆柱图标、1 个红色圆柱图标、1 个黄色圆柱图标。
2. 1 个粉色圆柱图标、9 个虚线方框。
3. 至第 8 行：每行 10 个虚线方框。
4. 第 9 行：3 个虚线方框、7 个内部带交叉线的方框。
5. 第 10 行：10 个内部带交叉线的方框。

#### 底部 MCP 工具列表

**原文：**
```text
MCP tools · /mcp (loaded on-demand)

Available
└ mcp__github__create_or_update_file
└ mcp__github__search_repositories
└ mcp__github__create_repository
```

**中译：**
- `MCP tools · /mcp (loaded on-demand)`：MCP 工具 · `/mcp`（按需加载）。
- `Available`：可用。
- 以下代码标识符保留原样，不翻译：
  - `mcp__github__create_or_update_file`
  - `mcp__github__search_repositories`
  - `mcp__github__create_repository`

图中未见另列的脚注。

## 图 6：原 SVG 的文字与补译

- `Session continuity`
- `session-abc123`
- `claude --continue`
- `claude --resume`
- `appends to same session`
- `Fork creates a new session from any point:`
- `claude --resume abc123`
- `--fork-session`
- `session-xyz789`
- `(new ID)`

**本书编者补译（AI 辅助）：**会话延续：claude --continue 和 claude --resume 向同一个 session-abc123 追加内容。分叉可以从任意一点创建新会话：图中命令 claude --resume abc123 --fork-session 生成 session-xyz789，并取得新的编号。会话编号只是图内示例。

## 图 7：原图可见文字与补译

### 全部可读正文转写
以下按原图区域排列，保留文字换行；英文标识符不改写。

#### 上方左侧
```text
`clear`: 切断失败路径
的上下文污染
```

#### 上方中间
```text
`compact`: 将冗长历史
收缩为工作摘要
```

#### 上方右侧
```text
|fork-session`/`worktree`: 提
供系统级与文件级的并行隔离
```
注：此处首字符在图中呈竖线状，以上按可见形状记作 `|`；其是否为其他符号[不可辨]，不补成反引号。

#### 中部左侧色带
```text
探索阶段(PlanMode)
```

#### 中部右侧色带
```text
执行阶段
```

#### 下方左侧
```text
特征：只读操作为主，澄清目标，提交方案。价值：
将探索与执行在“副作用”层面隔离，降低错误方向的
自治成本。
```

#### 下方右侧
```text
特征：产生实际变更，消耗Token，产生历史记录。
```

图中未见数字、计量单位、脚注、代码正文或其他表格单元格内容。

### 信息型英文逐项中译
命令／标识符保留原样，中文释义另列：

| 原文 | 中文释义 |
|---|---|
| `clear` | 清除；图中所述作用为“切断失败路径的上下文污染” |
| `compact` | 压缩；图中所述作用为“将冗长历史收缩为工作摘要” |
| `fork-session` | 分叉会话 |
| `worktree` | 工作树 |
| `PlanMode` | 规划模式 |
| Token | 词元 |

原图将 `fork-session` 与 `worktree` 合并说明为“提供系统级与文件级的并行隔离”，未分别展开二者作用。

## 图 8：原图可见文字与补译

### 全部可读正文转写
以下保留原文内容、英文标识符、否定与条件，按原图段落排列：

```text
案例 Prompt

我需要你为以下任务制定实现计划，只做分析和设计，不要写任何代码。

任务： 为一个 Rust 写的 CLI 工具添加插件系统，允许用户通过动态加载 .so 文件扩展功能。

现有架构：
- src/core/ 包含核心逻辑，不能大改
- 当前用 clap 解析命令，命令注册是静态的
- 无任何 FFI 或动态加载代码

约束：
- 不能引入 libloading 以外的大型依赖
- 必须保持向后兼容，现有命令行为不能变
- 插件必须有版本协议，防止 ABI 不兼容

请输出：
1. 关键设计决策及各方案的 trade-off
2. 文件/模块变更清单（哪些新增、哪些修改）
3. 实现顺序（分阶段，标出风险点）
4. 需要我确认的不确定点
```

图中没有表格、脚注、计量单位或实际代码段；可见数字为输出项目编号 **1、2、3、4**。

### 信息型英文逐项中译
| 原文 | 中文对应 |
|---|---|
| Prompt | 提示词 |
| Rust | Rust 编程语言（语言名称保留） |
| CLI | 命令行界面 |
| .so | 共享对象文件扩展名；原标识保留 |
| src/core/ | 目录路径标识，不翻译 |
| clap | 库名称／代码标识符，不翻译 |
| FFI | 外部函数接口 |
| libloading | 库名称／代码标识符，不翻译 |
| ABI | 应用程序二进制接口 |
| trade-off | 权衡、取舍 |

## 图 9：原图可见文字与补译

### 全部可读信息转写
以下按从上到下、从左到右的顺序转写；顶部两个空心方框按可见形状记为“□”，不推定其原本应是什么图标。

#### 顶部导航

```text
←  触发范围  □ 配置方式  □ 快捷键显示  ✓ Submit  →
```

#### 问题及选项

```text
右键菜单的触发范围是什么？

❯ 1. 仅终端内容区域
     只在终端文字显示区域右键触发，标签栏、滚动条等不触发
  2. 整个窗口（除标签栏）
     终端区域 + 窗口空白区域可触发，标签栏保持现有行为
  3. 所有区域统一
     标签栏、终端、滚动条都使用相同的右键菜单
  4. Type something.
```

分隔线下方：

```text
5. Chat about this
```

#### 底部按键提示

```text
Enter to select · Tab/Arrow keys to navigate · Esc to cancel
```

图中第1项前有蓝色指示符，其标题也呈蓝色；顶部“触发范围”位于蓝色高亮块中。

### 信息型英文完整中译
| 原文 | 中文翻译 |
|---|---|
| Submit | 提交 |
| Type something. | 输入一些内容。 |
| Chat about this | 就此聊一聊 |
| Enter to select | 按回车键选择 |
| Tab/Arrow keys to navigate | 按 Tab 键／方向键进行导航 |
| Esc to cancel | 按 Esc 键取消 |

图中无代码、表格、计量单位或另列脚注。编号为1至5。

## 图 10：原图可见文字与补译

### 全部可读文字及逐项中译
以下按版面从上到下、从左到右转写，保留原文大小写与分行。工具标识符不翻译。

| 位置 | 原文逐字转写 | 完整中译 |
|---|---|---|
| 顶部标题 | FINDING THE SWEET SPOT | 寻找最佳平衡点 |
| 横轴左端 | NO STRUCTURE | 无结构 |
| 横轴右端 | TOO RIGID | 过于僵化 |
| 左侧框内 | modified markdown<br>output | 修改过的 Markdown<br>输出 |
| 左侧框下说明 | model free but messy,<br>hard to format | 模型可自由发挥，但杂乱，<br>难以格式化 |
| 中间框内 | AskUserQuestion<br>tool | AskUserQuestion<br>工具 |
| 中间框下说明 | structured + composable,<br>clear UI surface | 结构化 + 可组合，<br>清晰的用户界面呈现 |
| 右侧框内 | ExitPlanTool<br>parameter | ExitPlanTool<br>参数 |
| 右侧框下说明 | plan already formed,<br>questions come too late | 计划已经形成，<br>问题提出得太晚 |

**图形关系：**左框、中框、右框分别以竖线连接横轴上的三个圆形节点。中框及其节点、连线和下方说明采用绿色强调；左右项主要为灰色。

**数字、单位、表格、脚注、条件、否定和代码：**
- 没有可见数字、单位、表格、脚注或代码段。
- “NO STRUCTURE”包含否定含义，已按原文转写。
- “AskUserQuestion”“ExitPlanTool”为图中可见标识符，已保留原样。
- 未见另列的条件文字。

## 图 11：原图可见文字与补译

### 全部可读文字及逐项中译
以下按原图位置转写，保留大小写、数字和可见状态符号。复选框用“☑／☐”表示。

#### 顶部标题

| 原文 | 中文翻译 |
|---|---|
| FROM TODOS TO TASKS | 从待办事项到任务 |

#### 左侧区域

| 位置 | 原文 | 中文翻译 |
|---|---|---|
| 区域标题 | TODOS | 待办事项 |
| 顶部框 | Single Agent | 单个智能体 |
| 清单第1项 | ☑ Set up project | ☑ 搭建项目 |
| 清单第2项 | ☑ Write tests | ☑ 编写测试 |
| 清单第3项 | ☐ Implement feature | ☐ 实现功能 |
| 清单第4项 | ☐ Deploy | ☐ 部署 |

#### 中间箭头区域

原图将两个英文单词分别放在右向箭头的上、下方：

| 位置 | 原文 | 中文翻译 |
|---|---|---|
| 箭头上方 | models | 模型 |
| 箭头下方 | improve | 改进 |

两行合读为“models improve”，可译为“模型改进”。原图没有其他连接词或标点。

#### 右侧区域

| 位置 | 原文 | 中文翻译 |
|---|---|---|
| 区域标题 | TASKS | 任务 |
| 左上框 | Agent A | 智能体 A |
| 右上框 | Agent B | 智能体 B |
| 左侧任务框 | Task 1 ✓ | 任务 1 ✓ |
| 右侧任务框 | Task 2 ✓ | 任务 2 ✓ |
| 中下部任务框 | Task 3 ● | 任务 3 ● |
| 底部任务框 | Task 4 | 任务 4 |

“Task 3”后的符号是实心圆点；图中未提供该符号的文字释义。

### 图形关系与信息范围
- 中间有一条从左侧待办区域指向右侧任务区域的右向箭头。
- 右侧“Task 1 ✓”与“Task 2 ✓”分别有箭头指向“Task 3 ●”。
- “Task 3 ●”有一条向下箭头，指向“Task 4”。
- “Task 4”使用浅灰色虚线边框。
- 图中关键数字为任务编号 **1、2、3、4**；无计量单位。
- 图中无表格、脚注、条件句、否定语句或代码。

## 图 12：原图可见文字与补译

### 全部可读内容转写
以下保留原文大小写、编号及可见界面符号：

```text
❯ /hooks

Hooks
8 hooks

  1. PreToolUse - Before tool execution
❯ 2. PostToolUse - After tool execution
  3. PostToolUseFailure - After tool execution fails
  4. Notification - When notifications are sent
↓ 5. UserPromptSubmit - When the user submits a prompt
```

其中，第2项及其左侧选择符号为蓝色。图中无可见表格、单位、脚注或其他代码正文。

### 英文逐项中译
代码／命令标识符保持不翻译：

| 原文 | 中译 |
|---|---|
| `/hooks` | 命令标识符，保留原样 |
| Hooks | 钩子 |
| 8 hooks | 8个钩子 |
| PreToolUse - Before tool execution | PreToolUse - 工具执行前 |
| PostToolUse - After tool execution | PostToolUse - 工具执行后 |
| PostToolUseFailure - After tool execution fails | PostToolUseFailure - 工具执行失败后 |
| Notification - When notifications are sent | Notification - 发送通知时 |
| UserPromptSubmit - When the user submits a prompt | UserPromptSubmit - 用户提交提示词时 |

## 图 13：原图可见文字与补译

### 全部可读正文转写
按从上到下、从左到右的顺序：

**标题**
- `Validation Shift-Left Flow`

**上方流程**
- `无Hook`
- `Edit`
- `Edit`
- `编译`
- `发现错误`（左侧有感叹号警示图标）
- `长时间回溯`

**下方流程**
- `有Hook`
- `Edit`
- `Hook自动校验(PreToolUse/PostToolUse)`
- `0`（位于灰色文字框右侧；仅可辨认这一字符，不补写其上下文）
- `立即阻断/修复`

**底部括号说明**
- `100次编辑累积节省1-2小时`

图中没有可读的表格、代码块或脚注。关键数量及单位为原文中的 **`100次`、`1-2小时`**；“无Hook”中的“无”为原图明确的否定／对比条件。

### 信息型英文逐项中译
- `Validation Shift-Left Flow`：验证左移流程。
- `无Hook`：无钩子。
- `有Hook`：有钩子。
- `Edit`：编辑。图中共出现三次，含义相同。
- `Hook自动校验(PreToolUse/PostToolUse)`：钩子自动校验（`PreToolUse/PostToolUse`）。括号内为标识符，保留原样，不翻译。

## 图 14：原图可见文字与补译

### 全部可读文字转写及中译
#### 标题

**原文：** `System Prompt Layout`  
**中译：** 系统提示布局

#### 主体（按原图从上到下、每行从左到右）

| 行 | 左侧原文 | 左侧中译 | 右侧原文 | 右侧中译 |
|---|---|---|---|---|
| 1 | `Base System Instructions` | 基础系统指令 | `globally cached` | 全局缓存 |
| 2 | `Tools (Read, Write, Bash, Grep, Glob, ...)` | 工具（Read、Write、Bash、Grep、Glob，……） | `globally cached` | 全局缓存 |
| 3 | `CLAUDE.md & Memory` | CLAUDE.md 与记忆 | `cached per project` | 按项目缓存 |
| 4 | `Session State (env, MCP, output style)` | 会话状态（env、MCP、输出风格） | `cached per session` | 按会话缓存 |
| 5 | `Messages (user messages, tool results, ...)` | 消息（用户消息、工具结果，……） | `grows each turn` | 每轮增长 |

其中，`Read`、`Write`、`Bash`、`Grep`、`Glob`、`CLAUDE.md`、`env`、`MCP`保留原样，不翻译标识符，也不补充原图未给出的展开说明。

图中没有其他可读正文，也没有数字、单位、脚注、独立条件说明、否定语句或代码段。第2行和第5行末尾的 `...` 是原图可见的省略号，不代表可从图中恢复的隐藏文字。

## 图 15：原图可见文字与补译

### 全部可读文字及逐项中译
以下按原图从上到下、各栏从左到右转写。英文保留原有大小写、标点、数字与标识符。

#### 总标题

- **How Compaction Works with Prompt Caching**  
  中译：压缩如何与提示缓存配合工作

#### 左栏

| 原文 | 完整中译 |
|---|---|
| BEFORE | 之前 |
| System + Tools | 系统 + 工具 |
| user message | 用户消息 |
| assistant + tool results | 助手 + 工具结果 |
| user message | 用户消息 |
| assistant + tool results | 助手 + 工具结果 |
| ... many more turns ... | ……还有更多轮对话…… |
| compaction buffer | 压缩缓冲区 |
| context window nearly full | 上下文窗口接近满载 |

#### 中栏

| 原文 | 完整中译 |
|---|---|
| FORKED COMPACTION CALL | 分叉的压缩调用 |
| System + Tools | 系统 + 工具 |
| Full conversation | 完整对话 |
| (all messages) | （所有消息） |
| cache hit — 1/10 price | 缓存命中——价格为十分之一 |
| + "Summarize this conversation" | + “总结这段对话” |
| → Summary (~20k tokens max) | → 摘要（最多约 20k 个词元） |

其中，“Full conversation”与“(all messages)”位于同一框内，分为两行；其下有向下箭头，指向“cache hit — 1/10 price”。

#### 右栏

| 原文 | 完整中译 |
|---|---|
| AFTER | 之后 |
| System + Tools | 系统 + 工具 |
| compact_boundary | 标识符，原样保留：`compact_boundary` |
| Conversation summary | 对话摘要 |
| (replaces all old messages) | （替换所有旧消息） |
| Re-attached files & context | 重新附加的文件与上下文 |
| room for new conversation | 为新对话留出的空间 |

其中，“Conversation summary”与“(replaces all old messages)”位于同一框内，分为两行。

### 数字、单位、条件与结构核验
- **`1/10 price`**：原图明确写为价格的 **1/10**，未标注货币单位。
- **`~20k tokens max`**：原图包含近似符号 **`~`**、数量 **`20k`**、单位 **`tokens`** 和上限词 **`max`**。
- **范围／限定文字**：
  - `all messages`：所有消息。
  - `replaces all old messages`：替换所有旧消息。
  - `nearly full`：接近满载。
- 原图无表格、无脚注、无代码段；`compact_boundary` 是可见标识符。
- 两个向右箭头连接左栏、中栏和右栏；中栏外框为虚线。

## 图 16：原图可见文字与补译

### 全部可读正文转写
以下按原图从上到下转写，保留命令、路径、名称及状态符号：

```text
❯ /mcp

Manage MCP servers
9 servers

Project MCPs (/Users/tang/www/.mcp.json)
❯ brave-search · ✓ connected
  fetch · ✓ connected
  filesystem · ✓ connected
  github · ✓ connected
  memory · ✓ connected
  sequentialthinking · ✓ connected
```

原图没有可见的表格、脚注、单位、条件或否定语句。数字为标题下的 **9**；画面实际可见的服务器条目为 **6 行**。

### 信息型英文逐项中译
命令、路径及服务器标识符保留原样，不翻译。

| 原文 | 完整中译 |
|---|---|
| `/mcp` | 命令标识符，保留原样 |
| `Manage MCP servers` | 管理 MCP 服务器 |
| `9 servers` | 9 个服务器 |
| `Project MCPs (/Users/tang/www/.mcp.json)` | 项目 MCP（`/Users/tang/www/.mcp.json`） |
| `brave-search · ✓ connected` | `brave-search` · ✓ 已连接 |
| `fetch · ✓ connected` | `fetch` · ✓ 已连接 |
| `filesystem · ✓ connected` | `filesystem` · ✓ 已连接 |
| `github · ✓ connected` | `github` · ✓ 已连接 |
| `memory · ✓ connected` | `memory` · ✓ 已连接 |
| `sequentialthinking · ✓ connected` | `sequentialthinking` · ✓ 已连接 |

## 图 17：原图可见文字与补译

### 可读信息逐项转写及中译
#### 人物旁文字

| 位置 | 原文（保留换行） | 完整中译 |
|---|---|---|
| 左侧人物上方 | KEEP IT<br>SIMPLE | 保持简单 |
| 右侧人物上方 | KEEP IT<br>SIMPLE | 保持简单 |

#### 曲线中央文字（自上而下）

| 原文 | 中译 |
|---|---|
| 20 SKILLS | 20 个技能 |
| 20 SLASH COMMANDS | 20 个斜杠命令 |
| 1000 LINE CLAUDE.MD | 1000 行的 CLAUDE.MD |
| 100 SUBAGENTS | 100 个子代理 |
| MULTIPLE AI SERVICES | 多个 AI 服务 |
| AGENTIC FRAMEWORK | 智能体框架 |

其中 `CLAUDE.MD` 按原图保留，不翻译、不改写大小写。

#### 图表数字与标签

**曲线各区间上方的百分比，从左到右：**

```text
0.1%    2%    14%    34%    34%    14%    2%    0.1%
```

**横轴标签：**

- 原文：`IQ score`
- 中译：智商分数

**横轴刻度，从左到右：**

```text
55    70    85    100    115    130    145
```

**曲线底部中央的浅色标注：**

```text
95%
```

图中没有可见表格、脚注、条件句或否定句，也没有另外标明计量单位。


图示范围：图 5 的入门提示在 launc 处截断；它不承载本篇配置步骤。图 7 的 fork-session 前有一个无法确定性质的竖线状符号，未补成命令字符。图 12 只显示 8 个钩子中的前 5 项，图 16 只显示 9 个服务器中的 6 项。图 13 的灰色框旁只有一个孤立的 0，可见但没有可核的含义；图内“100 次编辑节省 1–2 小时”是原图声称，并非本书实测。页首二维码是功能性页头元素，不计入 16 张正文配图，也不据图案推断编码内容。
