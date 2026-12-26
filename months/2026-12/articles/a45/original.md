探索了几天 Fable 5.1，按宝玉老师的思路调了一遍，终于摸到它的最佳用法：

探索了几天 Fable 5.1，按宝玉老师的思路调了一遍，终于摸到它的最佳用法：

Effort 设 Medium（别开 Max，额度会 ×1.5）

默认模型用 Fable 5.1新开一个 Agent Session，只在第一条提示词末尾加一句：Fable 5.1 只负责思考和规划，具体任务交给 sub agent with Opus 5

效果很不错，Claude 总额度和 Fable 总额度按固定比例一起消耗，当前Session后续调研、执行则会自动派给 Opus 5 Sub Agent。

---

## 附：主帖所引的宝玉帖（另一作者的另帖）

[宝玉原帖](https://x.com/dotey/status/2095214013693243806)

基本上你只要让 Fable 指挥其他 Agent 干活，这两个进度条就能持平。

大部分任务你选 Fable + High（或者Medium，千万别Max及以上），然后后面加一句：
> 注意你的主要任务是分析、编排和验证，具体任务尽可能交给 subagent（Opus 或 Sonnet）去执行。自己只做需求澄清、方案拆解、任务分发和结果验收，实现类工作（读大量代码、写代码、跑测试、批量修改）一律用 Agent 工具派给 subagent 执行。

（宝玉另引了 [WquGuru 更早的帖子](https://x.com/wquguru/status/2095114755879190638)；那条帖子的配图不在本主帖内。）
