# 我开源了 Android Debug MCP：让 Agent 第一次睁眼看见 Android Runtime

我最近开源了一个项目：https://github.com/lukelmouse-github/android

我最近开源了一个项目：

https://github.com/lukelmouse-github/android-debug-mcp

它叫 Android Debug MCP。

一句话介绍：
> 这是一个让 AI Agent 直接调试 Android App 运行时状态的 MCP server。

它不是让 AI 再多写几行 Android 代码。

它解决的是另一个更硬核的问题：
> AI 能不能像工程师一样，看见手机、操作 App、attach 进程、设置断点、读取变量，并把每一步运行时证据记录下来？

现在可以了。

Android Debug MCP 做的事情很直接：

- AI 可以读取当前手机屏幕和 UI 树
- AI 可以点击、滑动、输入、启动 App
- AI 可以 attach 到 debuggable Android 进程
- AI 可以设置 Java/Kotlin 行断点
- 断点命中后，AI 可以读取线程栈和变量
- 每次命中、每次变量读取、每次 resume，都会记录成 timeline
- 最后还能按 File.kt:L123 聚合 breakpoint evidence，用真实时序分析 bug

如果说 AI Agent 是新的工程大脑，那么这个项目想做的，就是给它补上 Android 工程现场里的手、眼睛和黑匣子。

## 为什么 Android 需要运行时 Agent

这半年 AI Agent 很热。

它会写代码，会改 PR，会跑测试，会解释报错，甚至开始进入 DevOps 流水线：构建、部署、测试、修复、回滚、巡检，都有人在尝试交给 Agent 做。

但 Android 工程师很快会遇到一个问题：
> AI 会读源码，不代表它会调试 App。

因为 Android 的真相，很多时候根本不在源码里。

它在手机上。

在当前页面上。

在 UI 树里。

在生命周期里。

在线程栈里。

在某个 Kotlin 协程恢复后的 frame 里。

在一个你不打断点就永远看不到的 runtime object 里。

很多 Android bug，静态读源码只能猜。

例如：

- 当前页面到底是什么 Activity？
- RecyclerView 有没有真的刷新？
- 触发的是 refresh 还是 load more？
- 变量在 frame 0，还是藏在某个 suspend continuation 里？
- 这次请求参数是不是被上游改了？
- UI 不更新，是数据没回来，还是 diff 没生效？
- 断点 A 和断点 B，到底谁先发生？

这些问题，不上手机、不 attach、不看变量、不看时序，基本只能靠猜。

而 Android Studio Debugger 是给人用的，不是给 AI 用的。

所以我想做的是：
> 把 Android 运行时调试能力，包装成 AI 可以调用的 MCP tools。

这就是 Android Debug MCP。

## 它的工作方式：MCP + adb + JDWP/JDI

它的底层链路很朴素，但很实用。

AI 通过 MCP 调用本地 Kotlin server。

Kotlin server 通过 adb 控制 Android 设备。

然后通过 adb forward tcp:<port> jdwp:<pid> 把本地端口转发到目标 App 的 JDWP 调试端口。

再用 JDI SocketAttach attach 到这个进程。

之后，AI 就可以通过 MCP tool 做这些事：

```text
device_list
screen_snapshot
action_execute
source_resolve
debug_attach
debug_set_breakpoint
debug_wait_event
debug_read_variables
debug_resume
debug_breakpoint_results
timeline_export
debug_detach
```

这套链路背后的关键不是"能不能跑命令"。

关键是：它把 Android 调试现场结构化成了 AI 能理解、能调用、能复盘的工具接口。

## 让 AI 看见手机现场

很多 AI 调试工具的问题是：它只看代码。

但 Android 的状态在手机上。

所以 Android Debug MCP 的第一步不是 attach，而是让 AI 先看现场。

它可以调用 screen_snapshot，拿到：

- 当前 Activity
- 屏幕尺寸
- screenshot 路径
- UIAutomator node tree
- 每个节点的 text、resource id、content description、bounds、clickable 状态

这样 AI 不需要问你：

"你现在在哪个页面？"

它可以自己看。

也不需要你说：

"你帮我点一下那个按钮。"

它可以根据 UI 树找到文本、content description 或 bounds，然后调用 action_execute 操作。

例如：

```json
{"type": "tap_text", "text": "Refresh", "match": "exact"}
```

或者：

```json
{"type": "scroll_to_text", "text": "Load more", "direction": "down", "maxSwipes": 8}
```

这就是 Agent 的眼睛和手。

## 进入运行时：attach 进程并设置断点

Android Debug MCP 不是只封装 adb。

它真正关键的是接入了 JDWP/JDI。

当 AI 调用 debug_attach 时，server 会：

- 找到目标进程 pid
- 执行 adb forward
- 用 JDI attach 到目标进程
- 得到一个 JDI VirtualMachine

之后 AI 可以设置断点：

```json
{
  "className": "com.example.app.feature.HomeFragment",
  "line": 123
}
```

如果 class 已经加载，server 会直接安装 BreakpointRequest。

如果 class 还没加载，server 会先安装 ClassPrepareRequest，等 class prepare 后再把真正断点装上去。

这点很重要。

因为 Android App 很多 class 是懒加载的，AI 如果只会对已加载 class 打断点，实际调试会非常脆。

## 命中断点后：读取线程栈和变量

断点命中后，server 会返回：

- thread
- className
- method
- line
- sourceFile
- stack
- localNames
- displayKey
- canonicalKey

然后 AI 可以继续调用 debug_read_variables。

比如读取：

```json
{
  "paths": ["this", "request", "this.state"],
  "autoResolveFrame": true,
  "frameSearchLimit": 20
}
```

这里有个 Android/Kotlin 调试里非常现实的问题：

很多变量不在 frame 0。

尤其是 coroutine、lambda、inline 场景，变量可能藏在 continuation、receiver 或更深的 stack frame 里。

所以我做了 autoResolveFrame。

它会沿当前 suspended thread 的 stack 去找可读变量，并返回最终解析到的 frame、path、class、method、line。

这比"默认只读 frame 0"稳定很多。

## 不止读变量：按源码行记录证据

我最重视的是 breakpoint evidence。

AI 调试最大的问题不是不会猜，而是太会猜。

所以必须让它用证据说话。

Android Debug MCP 会自动记录每一次断点命中。

它会按 File.kt:L123 这种 key 聚合结果。

这个 key 下面会挂上：

- 命中顺序
- 时间
- 线程
- class / method / line
- stack
- 读取过的变量值
- snapshot
- resume 结果
- 所属 plan
- 全局 breakpointOrder

这意味着 AI 最后分析 bug 时，不应该再说：
> 我猜这里有问题。

而应该说：
> 第一次命中 A.kt:L42 时，state 还是 Loading；第二次命中 B.kt:L88 时，response 已经为空；第三次命中 C.kt:L120 时，UI diff 没有收到变更。所以问题不是渲染，而是上游数据构造已经错了。

这才是运行时证据。

这也是我认为 AI Agent 真正落地工程时必须具备的能力：
> 不只是执行动作，而是留下可验证的证据链。

## 不止看结果：导出完整 timeline

除了 breakpoint evidence，Android Debug MCP 还会记录整个 session timeline。

例如：

- attach
- screen snapshot
- action execute
- set breakpoint
- wait event
- read variables
- frame snapshot
- resume
- debug plan progress
- detach

最后可以导出：

```text
session.json
session.html
```

这对 AI 调试非常关键。

因为你不只是想知道"AI 最后说了什么"。

你还想知道：

- 它看到了什么屏幕？
- 它点了哪里？
- 它设置了哪些断点？
- 哪些断点真的命中了？
- 每次命中时变量是什么？
- 它什么时候 resume？
- 它的结论有没有证据支撑？

timeline 就是 Agent 调试过程里的黑匣子。

## 支持短 plan，但不把调试写死

项目里也支持 debug_run_plan。

它可以在 server 内执行短距离调试流程：

```text
设置断点 -> 触发操作 -> 等命中 -> 读变量 -> resume
```

这样可以减少 AI 和 MCP server 之间的来回调用。

但我并不认为长 plan 是正确方向。

真正调 bug 时，下一步取决于刚刚看到的现场。

变量读不到，可能要换 frame。

断点没命中，可能要换入口。

命中顺序不对，可能说明之前的假设错了。

读到一个异常值，可能要顺着新的对象继续追。

所以，Android Debug MCP 的设计更偏向：

```text
AI 做判断
Harness 做执行
证据驱动下一步
```

自治不是一次性写完计划。

自治是在每一个运行时证据面前，重新做正确决策。

## 为什么我叫它 Runtime Harness

这也是我为什么在标题里写 Harness。

Harness 不只是某个平台名字。

在 AI Agent 时代，它更像一个工程概念：
> Harness 是让 Agent 能安全执行任务的一整套环境。

它至少应该包括四件事：

- 眼睛：能看见真实现场
- 手：能调用工具执行动作
- 护栏：限制危险行为
- 黑匣子：记录证据和时序

Android Debug MCP 就是在 Android runtime 场景下做这件事。

它给 AI 的不是"更多上下文窗口"。

它给 AI 的是真实运行时现场。

## 未来 Android 工程师的调试方式会变

过去我们调 Android bug，大概是这样：

```text
看日志
猜代码
打断点
手动点手机
看变量
继续猜
截图记录
写结论
```

未来可能会变成：

```text
描述问题
Agent 读取屏幕
Agent 选择断点
Harness 操作手机
Harness 采集变量
自动记录 breakpoint evidence
导出 timeline
工程师判断根因
```

这不是替代工程师。

恰恰相反，这是把工程师从重复机械动作里解放出来。

工程师仍然负责判断：

- 该追哪条链路？
- 哪个变量才是关键？
- 哪个证据能证明根因？
- 修复方案会不会引入副作用？

Agent 负责执行：

- 找源码
- 打断点
- 操作手机
- 等命中
- 读变量
- 记录证据
- 汇总时序

这才是合理分工。

## 写在最后

AI 写代码会越来越便宜。

但工程不是只写代码。

工程还包括验证、调试、上线、回滚、监控、复盘。

越往后走，越会发现：
> 没有真实现场的 AI，只是一个很会说话的猜测器。

对 Android 来说，真实现场就是手机运行时。

所以我开源了 Android Debug MCP。

项目地址：

https://github.com/lukelmouse-github/android-debug-mcp

如果你也在思考 AI Agent 怎么真正进入 Android 工程现场，欢迎试试这个项目。

如果说 AI Agent 是新的工程大脑，那么 Runtime Harness 就是它的手、眼睛和安全带。

没有 Harness，Agent 只能猜。

有了 Harness，Agent 才能开始调试真实世界。

*** ** * ** ***

参考资料：

- Harness Agents^[1]^
- Harness AI Overview^[2]^
- Model Context Protocol Tools Specification^[3]^
- Anthropic: Introducing the Model Context Protocol^[4]^

#### 引用链接

[1] Harness Agents: *https://www.harness.io/products/harness-ai/agents*   
[2] Harness AI Overview: *https://developer.harness.io/docs/platform/harness-ai/overview*   
[3] Model Context Protocol Tools Specification: *https://modelcontextprotocol.io/specification/2024-11-05/server/tools*   
[4] Anthropic: Introducing the Model Context Protocol: *https://www.anthropic.com/news/model-context-protocol?cam=claude*
