四种配置各训练了一次。两次手写版训练共用一个实例，两次内置版训练分属不同实例。表里的损失差距能否在换一组初始权重后重现，还不清楚。文中对 DeepSeek V3 的节省金额是按比例推算的。

示例中的省略号代表未列出的代码。`make_norm` 最后一行的异常消息里，原文就有 `<!--CODE_BLOCK_15744-->` 这串字符。它只影响未知配置报错时的提示。脚注 5 的 `stable_rng` 会重新设定种子，并不恢复进入代码块前的随机数状态。

原作：[Giles Thomas](https://www.gilesthomas.com/2026/10/rmsnorm)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。中文正文及图译由 AI 翻译，列向量横排并用上标 T 表示转置。
