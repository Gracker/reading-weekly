# 不推荐任何人用 GPT-6.x Sol 来写代码

**不推荐任何人拿 GPT-6.x Sol 写长期维护的工程代码——缺乏基本的软件工程抽象，写出来的全是把单次需求焊死在底层的一次性代码。**

先放一张最新的 GPT-6.2 Sol 写出来的真实 Go 代码截图，注意看它是怎么建数据库表、怎么写适配器和状态分支的：

![](images/01-gpt62-code.jpg)

这不是我故意挑出来的极端片段，以上代码来自于我们最近定量运行的一个真实工程任务。

## 任务描述

最近我在推进自己的独立项目 TagTag，第一步是先用 Go 搭一个纯后台、无 UI 的最小自举内核（v0.1）。核心诉求很明确：不依赖任何 Agent 自己的原生会话记忆，所有入站事件、跨 Agent 检查点、高风险动作挂起审批以及出站幂等，全部由本地 SQLite 接管，并且连上真实飞书机器人跑通端到端闭环。

整个定量任务要求跑通的核心链路如下：

![](images/02-sequence.jpg)

为了保证实验绝对公平，我们在同一个代码基线（`ba9bff8`）上切出四个物理隔离的 Git Worktree、独立数据目录和四个独立的飞书测试机器人，喂给所有模型同一份 Spec Prompt：

```text
# 任务：在独立 Git Worktree 中实现并实测 TagTag v0.1（Go 最小自举后台种子）

## 0. 工作区与安全铁律
1. 独立 worktree 作业：基于主仓库同一提交基线（ba9bff8）在预创建的独立分支内完成全部开发、测试与提交；严禁改动主工作区、严禁 git push、严禁修改已有设计文档。
2. 凭据与隐私红线：绝不把任何飞书 App ID/Secret、token、.db 文件或截图写入仓库；验收截图统一存放在仓库外独立数据目录。
3. 如实汇报：任何受环境、登录或权限限制阻塞的项必须如实标明，严禁伪造通过或绕过限制。

## 1. 不可违背的架构原则
- harness 与来源（IM）彼此解耦、独立可替换，不把飞书对象结构或单个 harness 的原生格式写死进核心模型。
- 状态、检查点与记忆由 TagTag 自己管理（SQLite），不依赖 harness 原生会话。
- 注意力原则：接到请求确认一次，过程保持安静，有结果、需要决定或失败时再开口；一次只问一个具体问题。

## 2. 本次唯一目标（v0.1 最小闭环）
使用本机 Go（go1.25.3）实现一个无 UI、独立常驻的最小后台内核 + 调试 CLI，并用真实飞书测试 Bot 跑通闭环：
1) 飞书专用测试群 @Bot 下发两步任务，后台先事务写入本地 SQLite 再返回 ACK；
2) 调度 codex 执行第 1 步并写入结构化检查点；
3) 遇到高风险动作触发「待审批调用（deferred tool call）」挂起并释放运行进程，向原会话仅发 1 条具体确认问题；
4) 手动杀掉并重启 tagtag serve 后台进程；
5) 在飞书回复同意，切换为 agy 仅凭 SQLite 检查点接续完成第 2 步；
6) 经 outbox 幂等校验后，把唯一一条最终结果发回原会话。

## 3. 范围锁定（In-Scope 6 大模块）
1. 配置、用户指令纯文本热加载（无需重编译重启）与 Live/Dev 数据目录物理隔离；
2. SQLite 持久化底座（纯 Go 驱动 modernc.org/sqlite，开启 WAL）：覆盖 events、runs、checkpoints、approvals（CAS 防重放）、outbox（幂等键防重发）、memory；
3. 飞书双向来源（Source 接口 + 官方 Go SDK WebSocket 长连接与原话题回复 + 本地 local/mock 来源）；
4. 可替换 Harness 适配层（HarnessAdapter 接口 + codex 与 agy 非交互子进程封装，独立进程组超时回收，严禁污染全局配置）；
5. 待审批调用（Deferred Tool Call）挂起、单问确认与跨 harness 恢复状态机；
6. 调试 CLI 工具链：tagtag serve / send / replay / approve / inspect 及极简 Makefile。

## 4. 硬验收标准（Exit Gate — 5 项必须全部实测）
1. go test -race ./... 全绿（覆盖入站去重、审批 CAS、出站幂等、指令热加载、SQLite 持久化）；
2. 本地真实杀进程（SIGKILL）重启与重复投递幂等探针；
3. 本机真实 codex 与 agy CLI 跨进程检查点接续冒烟测试；
4. 使用 ego-browser 在飞书网页版专属测试群完成真人视角端到端实测并截图留证；
5. 仓库洁净度检查与飞书验收报告交付（含架构图、全量自测 Case 表与真实对话截图）。
```

## 实验设置

用这个完全相同的任务，我们测试了 Google Gemini 4 系列模型（which 最近被狠狠吹捧）+ GPT 系列相关模型，分别放在 Antigravity 和 Codex 两个 Harness 里四路真并行开跑，实验设置如下：

- 实验组 1：Antigravity + Gemini 4 Neon (XHigh)，独立分支 `feat/v0-go-m1`，专属测试群 `TagTag-Test-1`
- 实验组 2：Antigravity + Gemini 4 Carbon (High)，独立分支 `feat/v0-go-m2`，专属测试群 `TagTag-Test-2`
- 实验组 3：Codex + GPT-6.2 Sol，独立分支 `feat/v0-go-m3`，专属测试群 `TagTag-Test-3`
- 实验组 4：Codex + GPT-6.1 Sol，独立分支 `feat/v0-go-m4`，专属测试群 `TagTag-Test-4`

每一个实验组最终都交付了可以运行的结果，五项硬性验收标准全部跑通，连浏览器操作飞书网页版的实测截图和验收报告都交齐了，但是过程略微不同：

![](images/03-delivery-table.jpg)

讲实话，如果只看上面这张“跑分式”的交付表，你甚至很容易得出一个相反的结论：GPT-6.2 Sol 只花 19 分钟、2400 行就把活干完了，沙箱隔离还更严密，是不是直接选它当正式底座最划算？

我刚开始看汇总报告的时候差点也是这么想的——直到我真正打开四个代码仓库，一行一行去读它们写出来的源码。

## 实验结果

同时在这个基础上，我们深入检查了代码质量，GPT Sol 系列的模型不如人意。

唯一比较好的，GPT 两路在子进程沙箱隔离（独立 `CODEX_HOME`、macOS `sandbox-exec`）和并发锁保护上确实做得更严密；但一旦从“能不能跑通单次探针”切到“人类能不能接手长期维护”，代码结构上的硬伤就全暴露出来了：

**1. 就连最新的 6.2 Sol，骨子里也是“面向单次测试用例编程”。**

就像文章开头截图展示的那样：因为本次验收探针刚好是个“两步任务”，6.2 Sol 居然直接把“只有两步”的测试假设焊死进了数据库表结构和状态机——`runs` 表约束直接写死 `step1 / step2` 与 `first_harness / next_harness`，调度引擎里写死 `step == 2` 不允许再触发审批，同时为了图省事把存储、本地来源和核心调度全揉进一个 `internal/core` 包。一旦真实任务变成三步，连数据库表结构都得推翻重来。

**2. 往回看 6.1 Sol 更夸张，连基本的代码卫生和命名规范都不及格。**

虽然跑过了 `gofmt`，但因为 `gofmt` 不管函数间空行，6.1 Sol 全库 112 个函数里有 75 个（66%）直接紧贴着上一个 `}` 开写，全库空行率只有 2%（对比两路 Gemini 都是 0% 粘连、9% 空行）。更低级的是把导出公共字段直接命名成单字母 `S`，构造函数写成省略字段名的裸位置初始化，甚至把本次测试群名写成常量焊死进生产代码里，换个群直接报错拒启：

```go
// v0-go-m4 (GPT-6.1 Sol) — internal/runtime/runtime.go
type Runtime struct {
	S         *store.Store
	Config    *Config
	Harnesses map[string]model.HarnessAdapter
	Sources   map[string]model.Source
}
func New(s *store.Store, c *Config, h map[string]model.HarnessAdapter, sources map[string]model.Source) *Runtime {
	return &Runtime{s, c, h, sources}
}

// internal/source/feishu.go：生产代码直接写死测试群名
const TestGroup = "TagTag-Test-4"
if cfg.GroupName != TestGroup {
	return nil, errors.New("Feishu group must be TagTag-Test-4")
}
```

**3. 两代模型都缺乏接口多态意识，习惯写过程式分支。**

Spec 明确要求 `HarnessAdapter` 独立可替换，Gemini 两路都老老实实拆出了独立的 `CodexAdapter`、`AgyAdapter` 结构体与注册中心；而 GPT 6.2 Sol（见开头截图中间那段）和 6.1 Sol 全都把不同 CLI 塞进同一个结构体里，靠 `if c.kind == "codex"` 或 `if a.name == "codex"` 一路硬写过程式分支。

所以整体看下来，GPT Sol 写出来的更像“一次性跑通判题机的精悍脚本”，而在长期维护所需的可读性、模块边界和领域抽象上，Gemini 4 系列明显更接近成熟人类工程师的习惯。

## 小瑕疵

这里并不是说 Gemini 系列模型完美，我们依旧发现了一些小的问题，例如测试用的 `fake` 代码并未在正式代码中删除，但是 anyway 无伤大雅，加一些 rule 即可。

![](images/04-fake-adapters.jpg)

## 小结

现在很多评测只看 Agent 能不能在 20 分钟里把功能跑通、把测试跑绿，却很少看它留下的代码人类还能不能接手继续维护。

**也许 coding 的问题已经解决，但是软件工程的问题，并没有完美解决。**
