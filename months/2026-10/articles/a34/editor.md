原文：[Fun with low-rank vocab matrices (and a bonus test loss reduction?)](https://www.gilesthomas.com/2026/10/low-rank-vocab-matrices)，Giles Thomas，2026 年 10 月 9 日。© 2006–2026 Giles Thomas。原作采用[知识共享署名 4.0 国际许可协议（CC BY 4.0）](https://creativecommons.org/licenses/by/4.0/)。

编辑借助 AI，依据作者原网页恢复了剪藏中丢失的代码缩进、公式和脚注等结构，整理了表格与链接，保留原图，并使用 AI 将全文译成中文、补译图中文字。文中的第一人称指原作者。外部代码仓库、模型和第三方引文等材料的权利归属及使用条件以各自的声明为准。

编者注：脚注 3 里，作者猜测低秩输出头会限制预测的变化。这里要区分两种矩阵。把不同上下文的词元分数逐行排起来，线性输出头的瓶颈会限制这张分数表的秩。逐行做完 softmax 后，概率表的秩却可能升高。文中的实验比较了测试损失，没验证损失差异是否源于这个瓶颈。
