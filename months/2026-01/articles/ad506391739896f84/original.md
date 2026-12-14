# 技术简报（2026第二期英文）

**1 Demystifying evals for AI agents**

做agent评测看这一篇文章就差不多了，完整的定义，方法论，实践指导。

![](images/01.png)

https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

## 2 The Second Half

强调真实世界任务评测的重要性。Instead of just asking, "Can we train a model to solve X?", we're asking, "What should we be training AI to do, and how do we measure real progress？

1，We develop novel evaluation setups or tasks for real-world utility.

2，We solve them with the recipe or augment the recipe with novel components.

例如：

language generalizes through reasoning in agents. 专门为某个任务的RL基本已经没有啥前途，通过大模型的推理能力，一般化强化学习成了可能，如分解成一些单独操作。

https://ysymyth.github.io/The-Second-Half/

## 3 21 Lessons From 14 Years at Google

对于年轻的工程师是值得认真读读和学习的，可以在职业发展道路上做的更加顺利，未来高度更高。

21 Lessons From 14 Years at Google

https://addyosmani.com/blog/21-lessons/

## 4 Why is calling my asm function from Rust slower than calling it from C?

一个性能优化的分析，很深刻，到编译器，汇编，数据cache miss。

https://ohadravid.github.io/posts/2025-12-rav1d-faster-asm/

## 5 Skills库

https://github.com/anthropics/skills

## 6 how mcp和tool怎么工作？

之前自己也很好奇，llm推理引擎只是做预测sample输出token，那工具怎么调用的？后面看了看crew工具代码，大概了解了过程，这篇文章解读很好，不需要自己去写文章了。

![](images/02.jpg)

![](images/03.jpg)

https://virtuslab.com/blog/ai/how-mcp-llm-tool-calls-work/

## 7 logging sucks

作者分析现有log的一些不足，给了一些结构化日志设计方法，挺好的建议，尤其对复杂的系统。

The fundamental problem: logs are optimized for writing, not for querying.

https://loggingsucks.com/

## 8 The bitter lesson: The less you build, the more it works.

一个有趣的观点，现在很多人认为需要在大模型上做一个工程平台如复杂多agent架构，作者觉得那是不对的。尽量交给模型去做，agent应该越简单越好。

![](images/04.jpg)

https://github.com/browser-use/agent-sdk

## 9 codex agent技术

这篇文章详细讲了codex.cli agent工作过程，是理解一个agent如何工作的非常好的材料，值得认真读读。

![](images/05.jpg)

性能考虑，如何提升性能?

1，previous_response_id

2，prompt cache

3，上下文压缩技术

https://openai.com/index/unrolling-the-codex-agent-loop/

## 10 Why We've Tried to Replace Developers Every Decade

回顾历史才能看到未来，作者回顾了软件开发过程，从阿波罗登月，到cobol语言，CASE可视化辅助工具，VB语言拖拉拽，到现在AI，每个软件开发技术发展，都提升了效率，但是没有解决复杂性问题，尤其本质复杂性问题，来自问题本身复杂性。

复杂性体现在细节：
> complexity---integration with existing systems, security considerations, performance under load, long-term maintenan。complexity emerges in the details.

开发软件不是在于打字的快慢，也不是语法的简单堆砌，需要的是思考。

The artifacts we create---whether COBOL programs, Delphi forms, or Python scripts---are the visible outcome of **invisible reasoning about complexity**.We just keep discovering that the constraint isn't the tool---it's the complexity of the problems we're trying to solve.

Why We've Tried to Replace Developers Every Decade Since 1969

https://www.caimito.net/en/blog/2025/12/07/the-recurring-dream-of-replacing-developers.html

## 11 Observability's Past, Present, and Future

可观测性来源于软件复杂性，尤其分布式软件复杂性。工程师丢失了全局视角，没有一个人能够完全理解系统行为。很多问题，如性能，可靠性等概率问题，需要软件系统具备可观测性，因此出现了很多工具和技术。

AI时代，代码量可能会剧增，软件债务可能会越来越多，X山代码，因此可观测性变得更加重要，可维护，需要掌控感。

https://blog.sherwoodcallaway.com/observability-s-past-present-and-future/

## 12 debugging a memory leak in vLLM

一个精彩定位vllm中内存泄露的故事。对于Android这样的平台，内存泄露已经有非常完整的方法论和工具。但是对于vllm运行在linux上，还是需要十八般武艺去用用。

Python内存泄露，排除

glibc的heaptrack工具，排除普通heap泄露

通过rss／pss工具，查看可能mmap类型泄露

通过bpftrace去追踪mmap分配，发现没有fp，替换版本

通过gdb打断点，定位到是一个通信库

https://mistral.ai/news/debugging-memory-leak-in-vllm

## 13 Hotspot performance engineering fails

Why did they have to add up hundreds of micro-optimization instead of simply finding the one function that uses 80% of the running time?

这个最近Android art虚拟机优化及其jeff dean性能优化tips也给出了相同结论。

技术简报2025第九期（年末终）

https://zhuanlan.zhihu.com/p/1985067755452518594

https://lemire.me/blog/2023/04/27/hotspot-performance-engineering-fails/

## 14 为什么llm是不确定性

原来以为大模型输出不确定性，是因为最后token输出的时候，因为温度值导致概率选择其中一个，但是即使温度值为0也会有不确定性，原来是浮点计算的问题，GPU计算并发问题，还有各种复杂的问题，长见识了。

https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/
