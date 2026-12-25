# Claude Code 2.1.330：企业 Admin 登录后，设置和模型请求听谁的

2026 年 11 月 20 日，anthropics/claude-code 发布 **v2.1.330**。release notes 里有一条直接改日用：可以登录 Anthropic **Enterprise Admin Console** 管的组织；跑完 `claude auth login` 之后，Claude Code 会套用该组织的 settings，并把模型请求送到组织配置的 **cloud provider 或 gateway**。

https://github.com/anthropics/claude-code/releases/tag/v2.1.330

个人 Pro/Max 机器升级，主要收获是 compact 后长会话冻结、WebFetch 卡死、多进程改 settings 互相覆盖那一批修复，以及可选的内置出图工具 easel。企业机上，同一条 release 的含义更重：登录身份一变，**默认模型从哪来、请求出哪扇门、哪些 MCP 被策略挡住**，都可能跟着变。下面按官方文档把路径拆开，不把「又升级了」写成一句空话。

## 330 实际改了什么

GitHub 标注 `published_at` 为 **2026-11-20T22:32:56Z**，非 prerelease。和「企业登录」绑在一起的，至少有这些可核对项：

1. **组织登录**：`claude auth login` 后可挂上 Admin Console 管理的组织；应用组织 settings；走组织的 cloud provider 或 gateway。
2. **easel**：内置 mod，按要求或在 MCP metrics 结果下画图；面向 Pro、Max，以及开放了的 Team/Enterprise；**macOS 与 Linux**；可在 `/config` 关掉自动出图。
3. **self-hosted runner**：`--start-dir` / `SELF_HOSTED_RUNNER_START_DIR`；metrics 增加 order 到注册、到首会话的秒级指标。
4. **稳定性**：compact 后极长会话可冻数分钟、部分页面 WebFetch 冻或空结果、`ExitWorktree` 误删别的会话 worktree、多进程同时写 user settings 丢失、Linux/WSL 睡眠后死连接空等约三分钟等——notes 里逐项修。
5. **策略与警告**：若企业 MCP allow/deny 把内置图表工具挡在外面，工具仍保持 blocked；本版修的是「每次启动都刷 enterprise policy: easel 警告」。

官方专页还写明：要用控制台管终端和 VS Code 里的 Claude Code，客户端需要 **2.1.330 或更新**；更早版本会忽略控制台，或在登录后丢掉更多本机 settings。

https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code

## 登录之后，请求和策略怎么走

Enterprise Admin Console 这条线，和「只在 claude.ai 里贴一份 Managed settings JSON」不是同一张操作图，但最终都会落到 Claude Code 的 **managed** 层。

专页描述的运行时行为可以压成三句：

1. 开发者从 Claude Code 登录**你的组织**后，客户端下载控制台里保存的 settings，按 managed settings 生效。
2. 开发者自己的 `~/.claude/settings.json`、项目 `.claude/settings.json` **压不过**控制台下发的键。
3. 模型请求发到 **Organization settings → Desktop 3P → Connection** 上配置的 provider 或 gateway（Bedrock、Agent Platform、Foundry、自建 gateway 等），而不是开发者个人订阅里随手选的出口。

登录本身仍是开发者动作。不登录、或登录成别的凭据，控制台 settings **不会**套到这台会话上。控制台页面**不能单独**强制所有人必须登录；若要强制，文档指向本机再放一份很小的 managed settings（并写明那种强制方式会让该机上的 Claude Desktop 不可用——部署前要读专页「Require the sign-in」整节）。

认证总览里，Enterprise Admin Console 登录被单列：Owner 打开「从 Claude Code 登录」后，开发者执行 `claude auth login`，在浏览器里选组织；终端出现 `Signed in to the organization` 一类确认。版本门槛同样指向 2.1.330 专页的 Before you start。

https://code.claude.com/docs/en/iam

## 四层配置，谁压过谁

日常排障先建立总优先级（官方 Settings 文档，高 → 低）：

1. **Managed**：本机 `managed-settings.json`、MDM/注册表策略，或从 claude.ai 拉下来的 server-managed / 控制台 settings  
2. **命令行** `--settings`（仅当次会话）  
3. **项目本地** `.claude/settings.local.json`  
4. **项目共享** `.claude/settings.json`（可进 git）  
5. **用户** `~/.claude/settings.json`

https://code.claude.com/docs/en/settings

要点：

- managed 里的键，用户文件和 `--settings` **改不掉**。`--model` 只能在组织允许的模型集合里挑。
- managed 下发的 `model` 多半是**默认起点**；要限制可选模型，靠 `availableModels` / `deniedModels` 一类键。
- 权限 allow 列表等，经常是多文件**合并**，而不是整表替换。
- 少数安全向键允许「更严的值」从更低层生效（例如某些 block 读写工作区外路径为 true）——完整表在 settings 文档的 exceptions 节，排障时不要假设「managed 一律碾压」。

会话里跑 **`/status`**，看 Status 里的 **Setting sources**：有没有 `Enterprise managed settings` 以及括号里的 `remote` 等来源说明。需要看拉取是否失败或被跳过时，用 **`claude doctor`**（文档写明 remote managed 行在较新版本才完整）。

## 两条企业交付路径，不要并成一句

**路径 A：server-managed settings**  
入口：claude.ai → Organization settings → **Claude Code → Managed settings**。  
资格：Claude for **Teams 或 Enterprise**，Owner/Primary Owner 可编辑。客户端在符合条件的登录下**启动时拉取**，会话中大约**每小时**再拉。适合「没有 MDM、也想统一 hooks/权限/deny 规则」的组织。Team 计划通常是全组织一份配置；按成员组拆多份配置需要 Enterprise（且 HIPAA 开启时组配置可能仍不可用）。`managed-mcp.json` 整文件不能靠 server-managed 下发，要用 allow/deny MCP 等键。

https://code.claude.com/docs/en/server-managed-settings

**路径 B：Enterprise Admin Console + Connection**  
同一套企业控制台里，**Desktop 3P** 的 Connection、Capabilities、Connectors 等字段，在开发者用 2.1.330+ 登录组织后，也会约束**终端和 VS Code**里的 Claude Code。专页目标之一是：少在每台电脑上摊 `managed-settings.json`，改成登录后拉控制台。Connection 决定推理打到哪；Capabilities 里的 egress、内置工具 ask/deny、Connectors 里的 MCP 白名单等，会改变开发者「以为自己还能用的工具面」。

若组织已经在 Desktop 3P 配了 provider/gateway，server-managed 文档会把你转到 Admin Console 专页——说明 **「策略 JSON」和「推理出口」在控制台 UI 上是分开存的**，写内部 runbook 时不要只贴一份 JSON 就当企业接入完成。

## 本机已有 managed 文件时的硬边界

Admin Console 专页写得很直：

- 机器上**没有任何** Claude Code managed settings：开发者登录组织后，控制台 settings 生效。  
- 机器上**已有** Claude Code managed settings（文件、MDM、HKLM；**哪怕只有一条**，例如某个代理相关变量也算）：客户端**整机忽略控制台**。登录了也白搭，直到你改部署策略。

处理只能二选一（或按专页做「共存且点名组织」的高级写法）：

1. 把要保留的策略迁进控制台，然后**删光**本机 Claude Code managed，再让大家登录；或  
2. 必须保留本机 managed（控制台做不到的键、或要强制登录）时，在 managed 里**写明组织**，按专页「Keep managed settings beside the console」操作——这不是默认路径，需要管理员读全文。

这和 release 摘要「登录后应用组织 settings」并不矛盾，但**比摘要多一个前提**：本机 managed 层是空的，或已按文档与控制台共存。只转发 release 一句话的升级通知，会在「公司半年前推过 managed-settings.json」的环境里翻车。

## 和仓库规则、个人习惯怎么相处

企业登录**不会**删掉你的 `CLAUDE.md`，也不会自动废掉项目里的 hooks 文案；它改的是 **settings 键的生效层**和 **API 出口**。

仍然建议在脑子里分三格：

| 层 | 典型内容 | 登录组织后 |
|----|----------|------------|
| 组织 managed / 控制台 | deny 规则、模型名单、Connection、MCP 策略 | 最高策略与出口 |
| 仓库 `.claude/settings.json` + CLAUDE.md | 团队约定、项目 hooks、说明 | 低于 managed；部分键还要 workspace trust |
| 个人 `~/.claude` | 主题、个人 allow、习惯模型 | 最低；与 managed 冲突时听 managed |

项目共享文件里的某些键**根本不会**从仓库生效（scope 标成 User/Managed only 的），有的 `permissions.allow` 还要每人信任文件夹后才松。企业策略生效后，若有人抱怨「我 local 里写了 allow 还是弹窗」，先查有没有 managed 的 ask/deny，以及 `allowManagedPermissionRulesOnly` 是否打开——这些键在 server-managed 示例里很常见。

## 反证与容易误判的点

1. **登录成功 ≠ easel 可用**  
   组织若用 MCP allow/deny 把内置图表工具排除，easel 保持 blocked。330 修的是警告刷屏；被策略挡住的工具仍然不可用。

2. **强制只登录本公司组织**  
   `forceLoginOrgUUID` / `forceLoginMethod` 要写在 managed 里。server-managed 往往在**已经**用组织账号登录之后才拉得到，所以「第一次就把人拐进指定组织」通常要靠 MDM 或本机 managed 文件，不能只在控制台 JSON 里写一句就完事。  
   https://code.claude.com/docs/en/iam

3. **shell 里的 provider 变量**  
   文档写明：用户导出 `CLAUDE_CODE_USE_*` 或非默认 `ANTHROPIC_BASE_URL` 时，有可能**跳过** server-managed 拉取；`/status` 与 `claude doctor` 会给出原因。排障时先看环境变量，再怀疑控制台没保存。

4. **`claude -p` 与 tool policy=ask**  
   Capabilities 里若把内置工具设成 ask，无人值守的 `-p` 会话没有人点批准，调用会被拒绝。CI 镜像和企业交互开发机，策略要分开设计。

5. **云端会话**  
   笔记本上的 managed-settings.json / MDM **进不了** Anthropic 托管的 cloud session；server-managed 可以。self-hosted runner 则读镜像里的 managed 文件。同一套「企业策略」，本地终端和云会话覆盖面不一样。

6. **本环境的边界**  
   本稿机制来自 GH release 与 code.claude.com / claude.com 文档全文，**没有**在企业 Owner 座位上实点一遍 Admin Console。你们内网若还有自建 gateway 的额外 header 或 IdP 限制，以专页 Before you start 与 gateway 章节为准做二次核对。

## 升级后可以立刻核对的几件事

在一台已升到 **≥2.1.330** 的机器上：

1. `claude auth login`，确认终端出现已登录**目标组织**的提示（文案以客户端为准）。  
2. 会话内 `/status` → Setting sources 是否出现组织 managed / remote。  
3. 看当前模型与请求是否走向 Connection 上的 provider（可与升级前个人默认对比）。  
4. 若公司历史推过 `/Library/Application Support/ClaudeCode/managed-settings.json`（macOS）或 Linux `/etc/claude-code/managed-settings.json`，先确认文件是否还在；还在则按专页决定「删除」还是「共存点名组织」。  
5. 需要 hooks/权限统一、且走 Teams Managed settings 页时，另开一条 server-managed 变更，不要默认「登录 Admin 就等于 hooks 已下发」。  
6. 个人 Pro 机器：不必强行碰企业登录；关注 notes 里的冻结修复，以及 easel 是否在 `/config` 里按需关闭。
