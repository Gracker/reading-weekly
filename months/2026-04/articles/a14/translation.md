# 关于近期 Claude Code 质量报告的更新

**[关于近期 Claude Code 质量报告的更新](https://www.anthropic.com/engineering/april-23-postmortem)**（[经 Hacker News](https://news.ycombinator.com/item?id=47878905 "Hacker News")）事实证明，过去两个月里大量关于 Claude Code 输出质量变差的抱怨，背后确实存在真实的问题。

模型本身并没有责任，但 Claude Code harness 里的三个各自独立的问题引发了复杂却实质性的后果，直接影响到了用户。

Anthropic 的复盘文章对此有详细描述。这一条尤其引起了我的注意：

> 3 月 26 日，我们上线了一个变更：对空闲超过一小时的 session，清除 Claude 较早的 thinking 内容，以降低用户恢复这些 session 时的延迟。一个 bug 导致这个清除在 session 剩余的每一轮里都反复发生，而不是只发生一次，这让 Claude 看起来健忘且重复。

我_经常_有一些 Claude Code session，放一个小时（往往是一天或更久）之后才回去继续。此刻我就有 11 个这样的 session（按 `ps aux  | grep 'claude '` 的结果），而那还是前几天关掉了另外几十个之后的数量。

我估计，我在这些「陈旧」session 里花在 prompt 上的时间，比在新开的 session 里还多！

如果你在构建 agent 系统，这篇文章值得细读——影响 harness 的那类 bug 极其复杂，哪怕你先撇开模型本身固有的非确定性不谈。

发布于 [2026 年 4 月 24 日](https://simonwillison.net/2026/Apr/24/) 凌晨 1:31
