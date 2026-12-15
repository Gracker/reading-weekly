本书编者说明（AI 辅助）

代码版本为 [14fb038816c7aae0bb9342c2dbf1a51dd134a5ff](https://gist.github.com/karpathy/8627fe009c40f57531cb18360106ce95/14fb038816c7aae0bb9342c2dbf1a51dd134a5ff)，修订日期为 2026-02-16。代码中的缩进、注释、字符串和参数保持原样，中文解释放在代码外。

程序会读取当前目录的 `input.txt`。如果文件不存在，它会从 GitHub 下载姓名数据并写到这个路径。如果文件已经存在，程序会直接用其中的非空行训练。

输出标签中，`num docs` 是文档数，`vocab size` 是词表大小，`num params` 是参数个数，`step` 是训练步，`loss` 是损失；`inference (new, hallucinated names)` 表示推理生成新的虚构姓名，`sample` 表示样本。
