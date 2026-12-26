对于 OpenClaw 来说，RTK 的思路验证了我们一直在做的一个原则：信息对 agent 是有成本的

RTK 压缩 CLI 输出，省了 60-90% token。但 token 只是表面问题，真正的问题是：噪音占用了 agent 的"工作记忆"。git status 80% 是噪音，cargo test 97% 是噪音

LLM 看到的垃圾越多，推理质量越差

我们在 OpenClaw 里用不同的方式做同样的事：
• session pruning 自动清理过期 tool result
• auto-compaction 压缩对话历史
• skill 按需加载，不预注入

一个在CLI过滤，一个在 session 过滤
但底层逻辑一样：压缩除了能省钱，更是让 agent 持久聪明

---

## 引帖 · [Pedram Amini](https://x.com/pedramamini/status/2030151605853495528)

Such a simple idea... RTK is a CLI wrapper for reducing the token cost generated from all of your favorite tools:

https://t.co/N4NUF4MRkJ

Depicted are my personal savings from a few days of running the tool. I'm seeing friends with >60% efficiency scores. If you're curious about the other, few, global changes I make to my Claude Code setup, well read this blog my AI wrote about it:

https://t.co/t9rCFbdCLE

Covers LSP, memory, and more.

![RTK Token Savings](images/pedram.jpg)

## 引帖中译 · Pedram Amini

想法很简单……RTK 给命令行工具包了一层，帮你减少各种常用工具产生的 token 开销：

https://t.co/N4NUF4MRkJ

图里是我用了几天之后自己省下的量。我看到有朋友的效率得分超过了 60%。如果你想知道我还对 Claude Code 做了哪几项全局设置，可以读读我的 AI 为此写的博客：

https://t.co/t9rCFbdCLE

里面讲到了语言服务器协议（LSP）、记忆等内容。

### 原图转写与中译

`▶[pedram:~]$ rtk gain` · RTK Token Savings (Global Scope) / RTK 节省的 token（全局）

- Total commands / 命令总次数：1104
- Input tokens / 输入：63.3M
- Output tokens / 输出：37.6M
- Tokens saved / 节省：25.7M（40.6%）
- Total exec time / 总执行时间：55m45s（avg / 平均 3.0s）
- Efficiency meter / 效率条：40.6%

By Command / 按命令统计

| # | Command 命令 | Count 次数 | Saved 节省量 | Avg% 平均比例 | Time 时间 | Impact 影响 |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `rtk vitest run` | 64 | 24.7M | 97.7% | 6.7s | 实心条 |
| 2 | `rtk gh api` | 33 | 445.4K | 68.1% | 3.6s | 点状条 |
| 3 | `rtk grep` | 189 | 286.3K | 16.1% | 7ms | 点状条 |
| 4 | `rtk read` | 39 | 69.2K | 19.4% | 0ms | 点状条 |
| 5 | `rtk npm run test` | 42 | 64.9K | 0.3% | 39.3s | 点状条 |
| 6 | `rtk gh pr view 488` | 2 | 49.3K | 94.9% | 4.4s | 点状条 |
| 7 | `rtk gh pr diff` | 4 | 16.4K | 77.9% | 391ms | 点状条 |
| 8 | `rtk ls` | 65 | 15.7K | 61.7% | 4ms | 点状条 |
| 9 | `rtk git diff` | 4 | 11.6K | 74.1% | 41ms | 点状条 |
| 10 | `rtk lint eslint src/r...` | 1 | 7.6K | 99.3% | 1.1s | 点状条 |

M 为百万，K 为千；m、s、ms 分别为分、秒、毫秒。Time 未标明是累计还是平均。Impact 以图形显示，不推算数值。第 10 行原界面以三个点收尾，不补全路径。图中无脚注。
