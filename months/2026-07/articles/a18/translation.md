# Perfetto v57：修复 PyTorch 轨迹，新增 journald 日志与 AI skill

> 本文件为 AI 全文中译，供中文阅读；原文见 original.md。图片、链接与代码块未译。

我们刚刚[发布了 Perfetto v57](https://github.com/google/perfetto/releases/tag/v57.1)，想和大家分享这一版里最让我兴奋的新东西。过去几个版本我一直想写这样的发布说明，但总没能抽出时间。这也是我今后打算多做的一件事：如果我觉得某个功能值得单独展开，甚至可能会写专文！

## PyTorch 轨迹可以可靠工作了！

这一版里最让我兴奋的不是某个新功能，而是一个 bug 修复。如果你用过 [PyTorch profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html)，并把生成的轨迹在 Perfetto 里打开，很可能有一部分事件压根不显示；具体来说，当这些事件在同一条轨道上互相重叠时就会这样。

严格来说，这事的错在 PyTorch 这边。Chrome Trace Event（JSON）格式规定，同一条轨道上的 duration 事件必须嵌套，不能重叠；如果需要重叠，就应该使用 async 事件。`chrome://tracing` 看起来能处理重叠，但实际上只要轨迹里有真正的重叠，它的渲染就是有 bug 的；大家只是习惯了而已。所以当一月有人提了一个关于重叠事件显示异常的 [bug](https://github.com/google/perfetto/issues/4280) 时，我以「符合预期行为」为由关掉了它，因为从我们这一侧看不到什么容易的修法。

后来我逐渐意识到，这并不是某个人有一条奇怪的轨迹。这个 bug 影响了许多不同的 PyTorch 轨迹，甚至还有 [JAX 轨迹](https://github.com/google/perfetto/issues/6277)。我甚至发现有人在维护 fork、托管旧版本的 Perfetto，就为了绕开这个问题。这基本就是 [Hyrum 定律](https://www.hyrumslaw.com/)：规范怎么写其实没那么重要，一旦依赖某种行为的人足够多，这种行为就成了你的契约。

这和我在 [Perfetto 与开源](https://lalitm.com/perfetto-oss-company-prio/) 里讨论过的情况非常像：一开始我真的很难判断到底有多少人受影响；如果我当时理解了这一点，处理方式会完全不同。

总之，在 v57 中，Perfetto 现在会导入重叠事件，而不是把它们丢掉，多出来的事件会溢出到同一个 UI 轨道的另一行。这里要感谢 [@i_komarov](https://github.com/i-komarov)，他帮我认识到这个问题的影响面，并一起收敛到最终的修法。

## 录制 systemd journald 日志

Perfetto 一直希望尽可能提供关于系统正在做什么的上下文，并把它们放到同一条时间线上。在 Linux 上，一直缺失的一块是来自 journald 的日志：那里有大量有用信息，但在此之前很难把它和调度或其他应用层信息关联起来。

从 v57 起，新增了一个 `linux.systemd_journald` 数据源，可以把 journald 条目直接录进轨迹，和其他所有内容放在同一条时间线上。你可以按最低 syslog 优先级、按 `SYSLOG_IDENTIFIER` 或按 systemd unit 过滤，这样当你只关心某一个服务时，就不会把整个 journal 都拉进来。

为了演示效果，这里有一条[我在自己机器上录制的轨迹](https://ui.perfetto.dev/#!/?url=https://lalitm.com/traces/journald-demo.pftrace)。除了我自己生成的几行日志，它还恰好抓到了一个在我录制期间触发的真实 udisks SMART 错误；正是那种你平时可能会错过的信息。

![](articles/a18/images/a18-001.png)

还要特别感谢贡献这个功能的 [@staticfloat](https://github.com/staticfloat)，多谢！

## 用于录制与分析的 AI skill

一段时间以来，人们一直在围绕 Perfetto 构建自己的 AI 工具。[SmartPerfetto](https://github.com/Gracker/SmartPerfetto) 和 [perfetto-mcp](https://github.com/antarikshc/perfetto-mcp) 是我见过的两个公开例子，不过 Google 内部很多团队也各自做了自己的版本，每个版本只覆盖 Perfetto 功能的一个子集。对我们来说，这说明外面确实存在需求，值得在上游做一个东西让所有人受益。

v57 包含一个可安装的 AI skill，可与 Claude Code、Codex、Pi、Opencode、Antigravity 以及其他任何支持 Agent Skills 格式的工具配合使用。它会向 agent 解释如何录制轨迹（目前仅限 Android！）以及如何查询轨迹。它还包含专门用于调试 Android 内存的工作流——这是我们重点关注的领域；我们计划随着时间推移扩展这些工作流，包括支持 Linux。

这个 skill 只是一个更大的 AI 计划中的一部分，我把它写成了一份 [RFC](https://github.com/google/perfetto/discussions/5763)。未来几个月我们会在这个方向做更多事情。

## 状态轨道

状态轨道（State tracks）是 Perfetto 中一种新的原语，与 slice 和 counter 并列。它们表示某种始终处于唯一确定状态的事物：一个连接是打开还是关闭，一台设备是开机还是关机，一个 worker 是空闲还是忙碌。你原本也可以用 slice 来建模：在状态开始时发出一个 slice，在状态变化时结束它。这样能工作，但你必须小心让事件发出时间*完全*对齐，否则就会出现空隙。

有了状态轨道，你根本不需要发出开始和结束事件。每当状态发生变化时，你发出一个事件说明当前状态是什么，前一个状态会自动结束。清空轨道会把状态标为空闲。这让管理简单了很多。

更简单的发出模型当然是显而易见的收益，但我们把它做成一等原语的原因还不止于此。因为状态轨道在任意时刻只持有一个值，它永远不会与自身重叠，而 trace processor 可以依赖这个保证对它做特殊处理。你可以附加随状态变化的参数。在环形缓冲区的轨迹里，旧事件会随着缓冲区回绕被覆盖，你可以周期性地重新发出当前状态，这样即便轨迹是从中途开始录制的，也仍然知道所有事物处于什么状态。

状态轨道还很新，所以可能还有一些粗糙的地方，但我们认为它将成为一种重要的原语：因为它保证永不重叠，你可以做到以前根本做不到的事情。

## 通过 HTTPS 查询轨迹

我最近发现，不少人写了脚本先下载轨迹，再用 trace_processor 命令行工具对它查询。这让我想到：为什么我们不直接在 CLI 里原生支持这件事呢？

所以在 v57 中，`trace_processor` 可以直接接收 `http(s)` URL 或 `ui.perfetto.dev` 分享链接。它会以流式方式读取轨迹并执行你的查询，不需要本地副本。下面是对上一节的 journald 轨迹执行查询的示例：

```
$ trace_processor query \
  "https://lalitm.com/traces/journald-demo.pftrace" \
  "select log_source, count(*) as n from logs where msg is not null group by log_source"
"log_source","n"
"systemd_journald",30
```

这属于那种小而精致的改进：你不一定马上会想到它，但一旦有了，就再也回不去了。

## 快讯

还有一些较小的改动也合入了：

* **Shift + 鼠标滚轮可以水平滚动时间线。** 一个小小的改动，却能消除在大范围轨迹中平移时每天的烦躁瞬间。
* **查询结果表格做了真正的翻修。** 你可以排序、重排列和隐藏列，侧边栏可以折叠，SQL 错误现在会显示在表格里，而不是直接消失。
* **共享边界的相邻 slice 之间会渲染出 1px 的间隙，** 于是一串首尾相接的 slice 看起来是彼此分开的 slice，而不是一整块实心色块。
* **保存的 textproto 录制配置可以直接编辑，** 省去了下载配置、删除、本地编辑再重新上传的麻烦。

## 总结

总体上这是 Perfetto 一个相当扎实的版本；修掉一个挡住很多人的 bug 总是让人满足。AI skill 和状态轨道都是更长旅程中的第一步，journald 日志则是提升 Linux 支持的重要新能力。其余大多是小型的使用体验改进，这类东西总是让人开心！
