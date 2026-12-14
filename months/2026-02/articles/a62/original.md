# Claude Code + Codex 双模型审查流程


同感，但我的用法反过来：写代码的模型永远不负责审自己的代码。

我的日常开发全在 Claude Code 里跑 Opus 4.6。写完一个功能或改完一个 bug，不急着提交，先让 Codex 审一遍。

具体怎么做的：

Claude Code 支持 MCP 协议，可以在同一个终端里调用外部模型。我接了一个 Codex MCP Server。写完代码说一句" Codex review "，它就去审了，不用切窗口

审完列出问题，回到 Opus 逐个修，改完再过一遍，循环到没新问题为止。

跟人类团队 Code Review一个道理——自己写的东西自己审，永远有盲区。区别是现在审的那个人也是 AI，换一个不同思路的 AI 来审你的 AI。

实测基本每次 review 都能捞出点东西，边界条件没覆盖、错误处理遗漏这种最常见。偶尔还能抓到逻辑 bug

成本多一轮对话的钱，但省掉的返工时间远超这个。

流程见图。想试的话：Claude Code 装个 Codex MCP Server 就行。


---
### 🔁 Quoted Tweet

> **@0xAA_Science**: opus 4.6 写项目很牛，但遇到难改的bug就懵逼，空转半小时，浪费一堆token，最后还改不好。
这时候换 chatgpt 5.3 codex 有奇效。


---
### 🖼️ Media

![Image 1](images/01.jpg)

### 原图转写（编者补充）

写的不审，审的不写
多模型代码协作 — 全程在 Claude Code 终端内完成

1. Opus 4.6 写代码：功能开发、Bug 修复、重构——正常写，不用想审查的事。写完，手动触发。
2. Codex（GPT-5.3）审代码：「用 Codex review 这段改动」→ 边界条件、逻辑漏洞、类型安全。MCP 协议调用 · 不切窗口。返回问题列表。
3. Opus 逐个修复：按 Codex 的问题列表改，改完再让 Codex 过一遍。有问题就循环，没问题进入下一步。
4. ✓ reviewed → 提交：lint / build / test 全过 → git commit。

写代码：Claude Code · Opus 4.6。审代码：Codex · GPT-5.3（via MCP Server）。原理：跟人类 Code Review 一样，只是两边都是 AI。
