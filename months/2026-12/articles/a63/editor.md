图中文字按图序写在下面。发表日期不明。

图 1：墓碑写着「聰明哈基米」「Gemini 4 Carbon」「2026.11 — 2026.11」。日期只写到 2026 年 11 月，没有具体日子。

图 2：柱状图《本机每周 Agent 调用频次对比》。纵轴「每周调用次数」，刻度 0、60、120、180、240。8–10 月周均：Codex 聊天窗口 62，Gemini 4 Carbon 3，Codex 后台调用 (exec) 1。11 月第 3 周：53、116、92。11 月第 4 周：21、112、237。正文「每周两百多次」对得上 237，其余数字只在图上。

图 3：免责声明词云。大词有「不是 / 而是」「不能证明」「不能」「并非」「不必然」「不代表」「不等于」。周围还有不能推出、不能断言、不足以证明、不构成、不意味着。最小的字有几处贴着描边，没有逐字读全。图里没有数字。

图 4：深色截图，可见标题「实现 UDDSketch 并对比 ScopedDB 的 t-digest」，顶上有一行被裁切。要补的两个边界：初始映射的可重复性和单调性尚未由实现自身保证；反序列化的结构合法性，不等于状态来自合法构建历史。图中写，Rust 文档没有为 ln、ln_1p 承诺固定精度，也没有单调映射契约。原句是：这不是我在 M4 上复现了新的乱序缺陷，而是保证依据还不完整。「相同 CPU、库版本」不能自动替代这两个性质的证明。整数层级消除了「压缩映射与新输入映射不一致」，但没有自动证明底层初始映射的全部性质。不能仅靠扩大测试样本，也不能未经边界验证把除法换成乘倒数、把对数换成近似快速对数。检查覆盖长度、计数、极值、桶序及极值所属桶，但不会证明压缩层级确实由超过预算触发。反序列化检查标了 line 328。例子：只含 1.0 的默认 sketch 序列化后，手工把层级改成 16 并改桶 key，反序列化接受；再合并 [2.0, 4.0]，中位数 1.6；直接构建 [1.0, 2.0, 4.0]，中位数 2.0。误差界仍正确。破坏的是与直接构建相同状态的前提。它不构成合法序列化往返的反例。不要把反序列化校验描述成历史真实性证明。图在「可以先做三项保持现有契约的修改」处被原图裁断，三项本身不在图里。

图 5：四格漫画。第 1 格：「这轮一次性查完我就会合并！」「放心，只剩最后 1 个 P2！」第 2 格：「改完啦！最后再确认一眼？」第 3 格：「这轮复查又新发现了 4 个 P2 和 3 个 P3！」第 4 格显示器：「第 18 轮：真的是最后 2 个 P2 和 1 个 P3」。背景小字没有读全。

图 6：卡片标题「加一个内置 SPDX 模板却堆出 500 行天书」，仓库 fast/hawkeye。相关改动 fast/hawkeye#232、fast/hawkeye#233，来回拉扯 23 轮对话。三则说法的大意：原本只是加一个内置 SPDX 模板，免得用户手填 keywords；中间造出 SPDX 与 SPDX Long，并改了 can_replace；为防极端软硬链接，把待改文件放进内存，先批量预检，写的时候再读一遍。第 500 行喊停。23 轮之后去掉中间结构、批量预检和原文缓存，发出 v7.3.0。这是读图归纳，不是逐字引语。

图 7：GitHub 上 asyncband/.agents/skills/deslopify/SKILL.md，47 lines (34 loc) · 4.92 KB，标题 Deslopify，正文是 Survey。简化请求默认只读，不改工作区，不另写报告文件。看上游 main 的最新提交，或调用者指定的目标，记下短 SHA。先看近期合并、相关未合 PR 和用户给过的审查决定，再决定要不要重提方案。对照 DESIGN.md 从全局看，不把上一轮的模块当成边界。从调用方和可观察测试追每条建议，跳过纯外观改动。unsafe 和投影守卫要先看该类型的提交和 PR 历史，锁、生命周期、别名和变体不变量不能当样板删掉。测试要看夹具保活了什么、计时区间里跑了什么、负载是否还覆盖它声称的路径。报告里写短 SHA、范围和本轮约束。内部简化和公开 API 提案分开。空清单或短清单是合格结果。调查报告写完就停。

图 8：已合并 PR「test: prune white-box unit tests and redundant integration coverage #419」。tisonkun 把 4 个提交合进 apache:main。Files changed 51，+635 −2,593。AGENTS.md 增加 Test Design and Restraint：datasketches/src 里的 #[cfg(test)] 留给需要私有访问、又无法用公开 API 干净隔离的低层不变量；公开行为测试放 tests-integration。不要测私有字段、内部缓存、懒加载标志，或未约定的 estimated_size 副作用。纯性能优化用现有套件和 benchmarks/ 验证，不为它加白盒单测。图底有一行被裁切。

图 9：已合并 PR「test: consolidate redundant coverage across OpenDAL #9424」。PsiAce 把 1 个提交合进 main，来自 xuanwo/clean-low-value-tests。Files changed 63，+542 −3,264。评论写测试维护受 apache/datasketches-rust#419 启发。两条 Buffer 测试在迭代器对非空输入根本没跑起来时仍能通过。删减数字被红块挡住一部分，读作 −3,264。

图 10：流程图《本机多模型配置与日常调度结构》，是流程示意，不是运行日志。常驻规则 ~/.agents/AGENTS.md（软链至 ~/.codex/）：先问去掉一层抽象会怎样；不要发明状态机；热路径改动要在同一 Release 负载下前后对比；外部审查意见当待核实线索，P2/P3 设复杂度停止线，最多复查一次。swarm-model-policy：Carbon 做架构终审，Hydrogen 跑分片；除 *.md 和 todo!() 桩以外，写代码默认交给 Codex。swarm-guard.py 挡住缺 model 字段；Opus 429 时写冷却锁。日常闭环：Gemini 4 Carbon 做架构和接口。Mode A 直切单会话；Mode B 先写 todo!() 签名。分片交给 gemini-4-hydrogen-high。公开 API、跨 3 个以上模块或高风险并发，才拉 Opus 5.5 做一轮只读会审；配额须高于 10%，否则或冷却锁生效时退回 Carbon 加 Codex。审完拆掉 @opus-reviewer。astra-fill 用 boundary-check.py snapshot 记下 HEAD、白名单和函数签名，调用 codex exec（gpt-6.2-astra，fast 2 倍速，medium reasoning）。越界或擅改冻结签名则 exit 2。最多重试 1 次。只读 codex exec（fast，high reasoning）加 Carbon 两道门：核触发路径和基线，再算净简化收益。真并发和编码缺陷退回 Mode A；填料式 P2/P3 滤掉。按 Intention Group 拆提交，开 PR，等人决定。
