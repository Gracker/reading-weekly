# 写作计划：智能体工程模式

我启动了一个新项目，收集和记录[智能体工程模式（Agentic Engineering Patterns）](https://simonwillison.net/guides/agentic-engineering-patterns/)——在我们正进入的编码智能体开发时代，帮助大家取得更好结果的编程实践与模式。

我用「智能体工程」指借助编码智能体构建软件，例如 Claude Code 和 OpenAI Codex。这类工具的决定性特征是既能生成代码，也能执行代码，因此能够自行测试和迭代代码，无需人类监督者逐轮指挥。

我对 vibe coding 的理解沿用它的[最初定义](https://simonwillison.net/2025/Mar/19/vibe-coding/)：编程时完全不关注代码本身。如今，这个词经常与非程序员使用 LLM 编写代码联系在一起。

智能体工程位于另一端：专业软件工程师利用编码智能体放大已有的专业能力，改进并加速工作。

这门新学科有太多需要学习和探索的东西！我已经在 [ai-assisted-programming 标签](https://simonwillison.net/tags/ai-assisted-programming/)下写了很多文章，已有 345 篇，还在增加，但这些内容一直比较零散。我的新目标是把材料集中起来，帮助回答「怎样才能用这些工具取得好结果」这个问题。

我会在博客上持续发展这个项目，把模式写成一章一章的内容，形式上大致借鉴了 1994 年出版的 [《设计模式：可复用面向对象软件的基础》](https://en.wikipedia.org/wiki/Design_Patterns)所推广的格式。

今天，我发布了前两章：

- [《如今，写代码很便宜》](https://simonwillison.net/guides/agentic-engineering-patterns/code-is-cheap/)讨论智能体工程的核心挑战：产出初版可运行代码的成本几乎降到了零，这会怎样影响我们个人和团队对工作方式的既有认识？
- [《红／绿 TDD》](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/)介绍测试先行开发如何让智能体在几乎无需额外提示的情况下，写出更简洁、更可靠的代码。

我希望每周增加 1～2 章。我还真不知道会写到什么时候，毕竟要讲的东西很多！

#### 由我撰写，不由 LLM 代笔

我有一条坚定的个人原则：不用自己的名字发表 AI 生成的文字。这条原则也适用于《智能体工程模式》。我会用 LLM 校对文字、充实示例代码，以及处理各种辅助任务，但你在这里读到的文字会出自我本人。

#### 章节与指南

《智能体工程模式》不完全是一本书，但有点像一本书。我会在自己的网站上用一种新的内容形态来发布它，我把这种形态叫作「指南」（guide）。一个指南由多个章节组成，每章实际上都是一篇博客文章，只是日期不那么显眼，而且设计上就允许持续更新，不会在首次发表时定格。

指南和章节是我对「怎样在博客上发布常青内容」这个问题的回答。我一直在尝试寻找办法，现在感觉这种格式或许能长期用下去。

如果你对实现方式感兴趣，可以查看 [Guide](https://github.com/simonw/simonwillisonblog/blob/b9cd41a0ac4a232b2a6c90ca3fff9ae465263b02/blog/models.py#L262-L280)、[Chapter](https://github.com/simonw/simonwillisonblog/blob/b9cd41a0ac4a232b2a6c90ca3fff9ae465263b02/blog/models.py#L349-L405)、[ChapterChange](https://github.com/simonw/simonwillisonblog/blob/b9cd41a0ac4a232b2a6c90ca3fff9ae465263b02/blog/models.py#L408-L423) 模型和[相应的 Django 视图](https://github.com/simonw/simonwillisonblog/blob/b9cd41a0ac4a232b2a6c90ca3fff9ae465263b02/blog/views.py#L775-L923)。这些代码几乎全由 Claude Opus 4.6 编写；我通过 iPhone 使用 Claude Code for web 来完成这项工作。
