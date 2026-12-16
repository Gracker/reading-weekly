**编者说明（AI 辅助翻译与读图）**

原文为英文，本书附全文中译（translation.md）。译文由 AI 完成，逐段对照原文：章节、图片位置、链接和代码片段与原文一一对应；译者的取舍是保留 harness、sandbox、session 等术语的英文原词，首次出现处加中文说明。本地存档目录里另有一份 OpenClaw 的中译（managed-agents-cn.md），本书中译以英文原文为准，仅把它当作参照，没有沿用它的段落；两处差异：原文首段三个链接（design harnesses 指向 staging.ant.dev）在中译里全部保留；「并无限定」一类歧义句按原文 "unopinionated" 改写为「不做限定」。

原文首段链接 https://www.staging.ant.dev/engineering/effective-harnesses-for-long-running-agents 指向 staging 子域，是作者原文如此，未改。

**图中信息转写（AI 读图；四张图均为架构示意图，不含数据）**

- 图 1「Managed Agents 架构」：五个圆角节点排成十字，Harness 居中，上方 Tools（工具箱图标）、左方 Session（清单图标）、右方 Sandbox（终端提示符）、下方 Orchestration（连接的工作流图形）。每对节点之间有实线与虚线各一条：Harness→Tools 实线向上、Tools→Harness 虚线向下；Harness→Session 实线向左、Session→Harness 虚线向右；Harness→Sandbox 实线向右、Sandbox→Harness 虚线向左；Harness→Orchestration 实线向下、Orchestration→Harness 虚线向上。
- 图 2「解耦后的架构」：三列表格，表头 Component / Interface (pseudocode) / Satisfied by，六行：
  1. Session：`getSession(session_id) -> (Session, Event[])`、`getEvents(session_id) -> PendingEvent[]  // not yet processed`、`emitEvent(id, event)`；满足条件是「任何只追加日志，能从任意事件点按序消费并接受幂等追加——Postgres、SQLite、内存数组等」。
  2. Orchestration：`wake(session_id) -> void`；「任何能用一个 ID 调用函数并在失败时重试的调度器——cron 任务、队列消费者、while 循环等」。
  3. Harness：`yield Effect<T> -> EffectResult<T>`；「任何产出 effect 并把进度追加到 Session 的循环」。
  4. Sandbox：`provision({resources})`、`execute(name, input) -> String`；「任何可配置一次、作为工具多次调用的执行器——本地进程、远程容器等」。
  5. Resources：`[{source_ref, mount_path}]`；「任何容器可按引用拉取的持久存储——Filestore、GCS、git remote、S3」。
  6. Tools：`{name, description, input_schema}`；「任何能用名字加输入形状描述的能力——MCP 服务器、自定义工具等」。
- 图 3「Session 与上下文窗口」：左「Session」右「Harness」两个方框，上方 Session→Harness 实线箭头标 Events，下方 Harness→Session 实线箭头标 getEvents；Harness 内有一条指向橙色星形符号的虚线箭头，Session 内有两个带短横线的对勾。
- 图 4「多个大脑 多双手」：左右各一叠三个重叠面板，左 Harness 右 Sandbox；叠层之间一条向右的虚线箭头（Harness 指向 Sandbox）和一条向左的实线箭头（Sandbox 指向 Harness）；前面板里 Harness 带橙色星形符号，Sandbox 带 `>_` 终端符号。

本书未运行文中任何命令，也未访问 Claude Managed Agents 服务。
