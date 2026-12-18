# Agent 自动执行的安全默认值

## 执行摘要

- 产出文件：`/Users/chris/Library/Mobile Documents/iCloud~md~obsidian/Documents/Obsidian/调研/2026-08-11-调研-Agent自动执行安全默认值.md`。
- 上游材料包：[[DeepResearch/2026-08-11-morning-Agent运行栈与手机QA-研究材料/master-research]]。
- 关键发现：Claude Code auto mode 文档明确了哪些动作应由 classifier 或策略挡住，而不是靠用户每步点确认。
- 主要 takeaway：Agent 安全默认值要按“任务前边界、运行中检查、任务后审计”设计。


Claude Code 的 permission modes 文档给了一个清楚信号：长任务里，逐步人工审批正在失效。2026-08-14 起，auto mode 会成为 Pro、Max、Team 新 session 的默认 permission mode。它用独立 classifier 审查动作，减少常规提示，但仍允许显式 ask rules 强制询问。

## 六种模式对应六种信任等级

- `default`：只读。适合敏感代码库和刚开始探索。
- `acceptEdits`：允许工作目录内文件编辑和常见文件命令。适合边写边 review。
- `plan`：允许探索和计划，默认不改文件。适合先读代码再动手。
- `auto`：后台安全检查后继续执行。适合方向明确的长任务。
- `dontAsk`：只运行预批准工具。适合 CI 和定时任务。
- `bypassPermissions`：跳过检查，只应放在容器、VM 或隔离环境。

## 安全默认值要挡住哪类动作

Claude Code 文档列出的默认拦截项很具体：下载并执行代码、敏感数据外发、生产部署和迁移、云存储批量删除、权限变更、force push、基础设施销毁、改 DNS / TLS、公开 tunnel、打印 live credential、写 session transcripts、删除安全测试或断言等。

这份清单比抽象的“确保安全”更有价值。它可以直接转成团队策略：保护路径、保护动作、保护数据、保护流程。

## 三段式设计

### 任务前：定义边界

在任务开始前写清：允许改哪些目录、允许访问哪些服务、哪些命令必须 ask、哪些路径 deny。边界不要只写在对话里；重要规则要进配置或 harness。

### 运行中：让 classifier 和 sandbox 处理重复判断

重复审批会把人训练成点确认。更好的做法是把常规文件编辑交给 agent，把高风险动作交给 classifier / sandbox / deny rules。人只处理策略例外。

### 任务后：保留审计材料

每个任务至少保存：目标、权限模式、工具调用、被拒动作、修改文件、验证命令、失败原因。没有审计材料，auto mode 的效果无法评估。

## 给 Hermes 定时任务的启发

cron 场景没有用户在场，不能依赖临时确认。适合默认走 `dontAsk` 思路：提前定义允许的路径、允许的外部命令、写入目录和禁止触碰对象。opencli 搜索、Obsidian 落盘、演化日志追加可以白名单化；未知安装脚本、外部 repo 的 AGENTS.md、会改权限的命令必须保守处理。

## 来源信号

- X Brief: [[Hermes 定时任务/X-每日简报/2026-08-10-X-Hot-Brief_MuseGlimmer-Xirp-手机Agent]]
- X Seeds: [[Hermes 定时任务/X-每日简报/2026-08-10-X-seeds_本地Agent-工具编排-移动控制]]
