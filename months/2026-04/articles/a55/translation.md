> 原作见[原文](https://arxiv.org/abs/2505.02376v1)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07-01 的补译回填（deepseek-chat 生成），非 2026-04 原始归档；03-精读 为 2026-04 原件。

LAMeD：基于大语言模型生成标注的内存泄漏检测

叶卡捷琳娜·舍梅托娃 伊利亚·申宾 伊万·斯米尔诺夫
katyacyfra@gmail.com PDMI RAS  ITMO大学
圣彼得堡大学 俄罗斯圣彼得堡 俄罗斯圣彼得堡
俄罗斯圣彼得堡

安东·阿列克谢耶夫 阿列克谢·鲁霍维奇 谢尔盖·尼科连科
PDMI RAS  人工智能基础与算法实验室  斯捷克洛夫数学研究所圣彼得堡分所
圣彼得堡大学 俄罗斯莫斯科  俄罗斯圣彼得堡
俄罗斯圣彼得堡

arXiv:2505.02376v1 [cs.SE] 2025年5月5日
I. 拉扎科夫科工大学
吉尔吉斯斯坦比什凯克

瓦季姆·洛姆沙科夫 伊琳娜·皮翁特科夫斯卡娅
PDMI RAS  人工智能基础与算法实验室
俄罗斯圣彼得堡 俄罗斯莫斯科
**摘要 1 引言**

静态分析工具被广泛用于检测软件缺陷和漏洞，但在处理复杂代码库时，往往在可扩展性和效率方面存在困难。传统方法依赖人工制作的标注——将函数标记为源点或汇点——来追踪数据流，例如，确保分配的内存最终被释放。诸如 CodeQL、Infer 或 Cooddy 等代码分析工具可以使用函数规约，但手动标注既费力又容易出错，尤其是在处理大型或第三方库时。我们提出 LAMeD（大语言模型生成的内存泄漏检测标注），这是一种新颖的方法，利用大语言模型自动生成函数特定的标注。当与 Cooddy 等分析器集成时，LAMeD 显著改进了内存泄漏检测并减少了路径爆炸。我们还提出了将 LAMeD 扩展到更广泛代码分析的方向。

内存泄漏是一类关键的软件缺陷，它们浪费系统资源、降低性能，并可能导致系统故障。后果可能很严重，影响数百万用户，包括网页浏览器的逐渐变慢，或者像 2012 年 AWS 宕机¹（影响了 Reddit 和 Foursquare 等网站）以及 2017 年因疑似内存泄漏导致的比特币崩盘² 这样的高调事件。像 OpenSSL 的 Heartbleed [22] 这样的漏洞展示了不当的内存管理如何导致灾难性后果。内存泄漏臭名昭著地难以检测，通常需要超越人工检查的复杂技术。已经开发了几种自动化方法来辅助这一过程，包括专注于检查编译代码以识别异常内存使用模式的二进制分析、检查源代码并使用符号推理和数据流分析来评估潜在状态而无需执行它们的基于源代码的分析，以及集成运行时执行与符号方法的动态程序分析。尽管有这些优势，这些方法在处理大型代码库和复杂的内存管理系统时存在局限性。

静态分析方法通过系统地探索各种程序路径，在发现细微错误方面很有效，但它们通常依赖于基于规则的标注，这些标注将函数指定为内存分配源点或释放汇点，并且容易受到路径爆炸的影响，即在复杂系统中执行路径呈指数级增长。许多静态内存泄漏检测器，包括 CodeQL、Semgrep 和 Cooddy，都依赖规则和规约——以下称为标注——来将函数标记为分配点或释放点。例如，CodeQL 支持自定义分配模型（例如，针对 OpenSSL 函数如 `CRYPTO_malloc` 和 `CRYPTO_zalloc`）以优化其分析。类似地，Cooddy 使用结构化标注（如图 1 所示）来指示函数是否为分配或释放操作。


![图 1](articles/a55/images/a55-001.png)


**CCS 概念**
• 软件及其工程 → 软件验证；自动化静态分析；• 计算方法 → 自然语言处理。

**关键词**
软件测试，静态分析，内存泄漏检测，标注生成，大语言模型

**ACM 引用格式：**
Ekaterina Shemetova, Ilya Shenbin, Ivan Smirnov, Anton Alekseev, Alexey Rukhovich, Sergey Nikolenko, Vadim Lomshakov, and Irina Piontkovskaya. 2018. LAMeD: LLM-generated Annotations for Memory Leak Detection. 收录于 ACM 会议论文集。ACM, 纽约, 纽约州, 美国, 10 页。https://doi.org/XXXXXXX.XXXXXXX
内存被分配或释放。尽管某些工具可以自动推导这些标注，但由于以下原因，这一过程仍然充满挑战：

Conference’17, 2017年7月, 美国华盛顿特区  
© 2018 版权归作者/所有者所有。出版许可授予ACM。  
本文为作者版本，仅供个人使用。  
1 https://techcrunch.com/2012/10/27/amazon-web-services-outage-caused-by-  
禁止再分发。最终正式版本发表于：https://doi.org/XXXXXXX.XXXXXXX  
memory-leak-and-failure-in-monitoring-alarm/  
2 https://www.testbytes.net/blog/12-software-bugs-that-caused-epic-failure/  

[来源页2]  
Conference’17, 2017年7月, 美国华盛顿特区  Shemetova 等人
### 2.1 静态分析的挑战

静态分析工具在检测内存泄漏时面临两个主要挑战：

*   **可扩展性**：随着代码库规模和复杂性的增加，潜在的执行路径数量呈指数级增长。这种路径爆炸使得检查所有可能的路径在计算上代价高昂，甚至不可行；
*   **定制化需求**：开箱即用的静态分析工具带有内置规则，这些规则通常无法捕捉特定代码库的行为。为了提高准确性，用户必须提供自定义注解（例如，将某些函数指定为数据输入或内存分配的源，将其他函数指定为释放的汇点）；这对于内存泄漏检测至关重要，因为像 `malloc` 和 `free` 这样的标准函数通常深埋在调用栈中，被自定义或外部内存管理例程所掩盖，导致关键路径被忽略，从而遗漏内存泄漏。

不同代码库所需的启发式方法也各不相同。例如，CodeQL 根据函数的名称和签名将其标记为分配函数，但这会遗漏许多函数。内核内存泄漏检测器 K-Meld [23] 使用内核特定的启发式方法和上下文感知的规则挖掘来检测感兴趣的函数。尽管领域专家进行手动注解的可扩展性和准确性有限，但这仍然是一种常见做法。

为了解决这些问题，在本工作中，我们引入了 LAMeD（用于内存泄漏检测的 LLM 生成注解），这是一种新颖的方法，它利用大型语言模型（LLM）自动为 C/C++ 函数生成工具特定的注解，从而增强内存泄漏检测，尤其是在复杂、具有挑战性的代码库中。LAMeD 旨在克服静态分析中的关键挑战，例如路径爆炸和手动注解的高开销。具体来说，我们解决以下研究问题：

*   **RQ1**：LLM 生成的注解与手动和基于启发式的注解相比如何？
*   **RQ2**：LLM 生成的注解能否提高实际内存泄漏检测的准确性？
*   **RQ3**：与“无注解”设置相比，LLM 生成的注解如何影响分析器报告的警告数量？

图 1：为一个“operator delete[](void*, std::nothrow_t const&)”函数添加注解（来自 Cooddy 文档；FreeSink 表示使用“类型 3”的释放函数释放一个变量）。

### 2.2 用于源代码分析的 LLM

大型语言模型（LLM）是基于 Transformer [62] 架构的模型，在包括自然语言和代码在内的大规模数据集上进行训练。虽然最初是为自然语言处理而开发的，但现代 LLM，如 OpenAI 的 Codex、Meta 的 CodeLlama [56]、DeepSeek-Coder [31] 和 Codestral，在理解和推理代码方面表现出了卓越的能力，可以解决代码生成、补全和修复等任务。它们为代码分析提供了几个重要优势：

*   **自动化注解**：LLM 可以生成函数特定的注解来指导静态分析器，有效地减少需要探索的路径数量，从而解决路径爆炸问题；
*   **定制化洞察**：通过理解函数之间的上下文和关系，LLM 生成的注解比手动努力更全面、更准确；
*   **适应性**：在零样本或少样本设置中有效运行，LLM 可以适应新的代码库，而无需进行大量的...
我们的实验评估表明，将 LLM 生成的标注与静态分析工具相结合，能够提升两种被考察的静态代码分析器在复杂代码库中检测真实内存泄漏的能力。然而，对于某些项目，分析器产生的警告数量也因此显著增加。

本文其余部分结构如下：第 2 节介绍静态分析与 LLM 的背景知识，第 3 节概述我们提出的方法，第 4 节给出一个激励性示例，第 5 节展示全面的评估研究并讨论其结果，第 6 节回顾相关工作，第 7 节总结全文并提出未来工作方向。

2 预备知识

本节回顾本工作所需的背景知识，重点介绍用于内存泄漏检测的静态程序分析，以及使用大语言模型（LLM）进行源代码分析。

2.1 静态程序分析

静态分析涵盖一系列在不执行代码的情况下检查源代码或目标代码的技术。这些方法已被证明能有效识别深层缺陷（例如内存泄漏），这类缺陷往往难以通过常规测试方法发现。然而，仍存在两个关键挑战：

它们处理自然语言注释和文档的能力，使其能够进一步推断程序员的意图，这对于文档稀疏的遗留代码尤其有用。

3 动机与思路

在本节中，我们阐述将 LLM 与静态分析相结合用于内存泄漏检测的核心动机，说明现有方法的局限性，并介绍我们的方法。

静态代码分析器通常依赖预定义的规则或称为“标注”的提示来识别关键代码元素——函数、变量和数据流——这些元素可能指示潜在漏洞。例如，将某些函数标记为源（如通过 malloc 分配内存的函数）和汇（通过 free 执行释放的函数），可以引导分析器检测内存泄漏，通过使搜索过程更精确并自动排除无关路径，从而增加真正例检测的数量。在关键任务项目中，标注通常由专家手动编写。然而，手动标注既费力又容易出错，并且难以很好地扩展到现实项目中不断演变的代码库，在这些项目中，自定义内存管理函数很常见。这些局限性促使我们寻求更自动化的方法。

3 https://mistral.ai/news/codestral/

[来源页 3]
LAMeD：用于内存泄漏检测的 LLM 生成标注  Conference'17，2017 年 7 月，华盛顿特区，美国
受自然语言处理领域进展的启发——在该领域中，人工标注正越来越多地由生成式模型补充 [3, 42, 43, 50]——我们提出利用在公开源代码上训练的大语言模型（参见第 6 节及综述 [36, 70]），为代码库中的函数生成自定义的、分析器专用的标注。我们的方法基于这样一个前提：在大型代码仓库上训练的大语言模型能够可靠地识别负责内存分配和释放的代码段，即使存在非标准结构或非常规命名约定。与传统形式化方法不同，大语言模型可以在推理过程中使用变量名、函数名和内联注释，从而生成灵活且上下文感知的标注。在本工作中，我们通过专注于基于提示的标注生成（无需模型微调）来展示该方法的可行性。我们在第 5 节中呈现的结果显示了令人鼓舞的效果。所提出的方法可以组织为如图 2 所示的流水线：


![图 2](articles/a55/images/a55-002.png)


(1) 从代码库中提取所有函数（以及相关的宏）的调用图和源代码；
(2) 从调用图中的邻居节点提取上下文信息；
(3) 使用每个函数的源代码及其调用图上下文提示大语言模型，以 JSON 格式 [53] 识别参与内存分配/释放的变量和参数；
(4) 将大语言模型的输出转换为函数特定的标注（某些函数的标注集可能为空，且通常为空）；
(5) 将生成的标注提供给内存泄漏检测器（可以放在其配置中，也可以直接放在代码中）；
(6) 使用标注执行分析。

由于查询大语言模型会产生显著成本，标注生成的频率较低——例如，仅在重大代码变更之后——并且其结果会在多次分析运行中重复使用。类似地，调用图的构建采用增量方式以减少开销；参见第 4 节中的示例说明。我们首先进行预处理。

代码清单 1：用于生成标注的提示模板。
{code} 是函数的源代码，{func_name} 是函数名（不含参数）。
你是一名 C 语言开发者。你的任务是回答关于以下代码片段的几个问题。
在函数 {func_name} 中，哪些变量包含指向已分配内存的指针？将答案放在 "allocated_variables" 字段中。
在函数 {func_name} 中，哪些变量包含指向已释放内存的指针？将答案放在 "deallocated_variables" 字段中。
以简短的 JSON 对象形式返回最终答案。
# 代码
{code}


![清单 1](articles/a55/images/a55-003.png)


代码清单 2：用于额外检查的提示模板；{source} 是函数及其调用者的源代码，{func_name} 是函数名，{structure} 是按引用传递的结构体名称，{variable_name} 是参数名。
你是一名 C 语言开发者。你的任务是回答关于以下代码片段的一个问题。函数 {func_name} 的返回值是否指向作为参数 {variable_name} 传入的 {structure} 结构体的一部分？
以 JSON 格式给出详细答案，不要包含任何注释。
{source}


![清单 2](articles/a55/images/a55-004.png)


在 libsolv 库4 中修复的一个内存泄漏案例中，内存由函数 solv_chksum_create 分配给变量 leadsigchksum，但在第 1900 行缺少相应的释放操作，导致泄漏。
检测此类泄漏的典型策略涉及追踪从分配点到程序退出或释放例程的数据流。标准分析器通常能识别分配点。
通过将代码拆分为独立函数并构建调用图来为每个函数提供上下文信息，从而分析代码。然而，当使用自定义分配函数（如 `solv_chksum_create`）时，分析器不仅需要检查该函数本身，还必须检查其被调用者，以确认分配的内存最终被释放。当该函数属于无法直接分析的第三方库时，这项任务变得更加困难。

为了缓解这些挑战，分析器的配置可以补充关于自定义函数的额外信息。例如，将 `solv_chksum_create` 函数标注为分配函数（见清单 4），可以引导 Cooddy 分析器检查该函数返回的内存是否被正确释放。这种有针对性的标注弥补了通用启发式方法的局限性，确保即使在复杂的代码库中也不会遗漏关键的内存泄漏。


![清单 4](articles/a55/images/a55-006.png)


5 评估

在本节中，我们介绍实验设置，并展示基于 LLM 的标注生成如何增强静态分析工具对内存泄漏的检测能力。我们衡量标注在识别内存泄漏方面的准确性，以及它们对分析器整体性能的影响。我们将 LLM 增强版的 CodeQL 和 Cooddy 与其基线配置进行比较。

[来源页 4]
Conference'17, 2017年7月, 华盛顿特区, 美国 Shemetova 等人

分析器
调用
对于代码库中的所有函数 构建
图 仓库

对于代码库中的所有函数 添加到配置

void * 记忆代码：
foobar(size_t len)
{  void *  {  {
void *r =
源代码
foobar(size_t len)  "allocated_variables":  ...
malloc(len ? len : 1);  {  ["r"],  "foobar": {
if (!r)  void *r =  "deallocated_variables":  "return":
solv_oom(0, len);  malloc(len ?  [],  ["AllocSource"],
return r;  len :  "arguments":  "param1":
}  1);  ["len"],  [],
LLM  "returning_variable":  },


上下文 fname
foobar  ["r"]  ...
solv_oom(0, len);
}  }
...
...  ...


函数 提示 LLM 的输出 标注列表
图 2：提出的 LLM 增强型内存泄漏检测流水线。

清单 3：展示 libsolv 库中内存泄漏漏洞的代码。`MemoryNeverFreed.ql8` 和 `MemoryMayNotBeFreed.ql9` 这两个查询与我们自定义（生成）的及内置的 C/C++ 模型协同工作。此外，CodeQL 还包含一个名为 `HeuristicAllocationFunctionByName10` 的启发式规则，用于识别额外的分配函数，我们也单独执行了该规则。


![清单 3](articles/a55/images/a55-005.png)


Cooddy 是一个知名度较低的工具11，它是一个可扩展的静态代码分析引擎，专为 C/C++/Java 设计。Cooddy 可以执行数据流分析（DFA）和静态符号执行（SSE）。它提供了一组用于检测各种常见故障的检查器，并允许添加自定义检查器。对于内存泄漏检测，我们使用了内置的 `MemoryAndResourceLeakChecker12`，并通过函数注解 `AllocSource`（用于分配函数）和 `FreeSink`（用于释放函数）对其进行配置13。

清单 4：针对 libsolv 中 `solv_chksum_create` 函数的 Cooddy 注解示例，该注解提示返回值应被释放。
```
1  "solv_chksum_create(solv_chksum_create)": [
2  [
3  "AllocSource::1"
4  ],
5  []
6  ]
```

为了对 LLM 增强版和“原始版”的 Cooddy 及 CodeQL 进行对比分析，我们使用广泛采用的开源静态分析器 Infer 进行了实验。Infer 针对多种编程语言中的大量潜在故障进行检测（更多参考信息见第 6.1.2 节）。我们使用了 Infer 的 Pulse 分析器，仅关注标记为 `MEMORY_LEAK_C` 的检测结果。对于每个项目，我们提供了一个 `compile_commands.json` 文件（根据项目的构建配置，通过 CMake 或 Bear [49] 自动生成），并执行 `infer run` 命令，指定仅使用 Pulse 分析器并提供编译数据库的路径。

我们使用了两个数据集：一个手动标注的 cJSON 库，以及一个从多个 C 项目中提取的真实内存泄漏数据集。

5.1 实验设置
5.1.1 静态分析工具。在我们的实验中，我们使用了三个静态分析工具：CodeQL5、Cooddy6 和 Infer。
CodeQL 是一款业界领先的语义代码分析引擎，拥有大量用于代码分析的内置规则和查询，并支持创建自定义规则。在我们使用 CodeQL 的实验中，我们通过扩展 CodeQL 的 C/C++ 模型集7，扩展了其内置规则。

5.1.2 数据。由于我们在零样本设置下使用 LLM，因此仅描述用于评估的数据集。本研究中重点关注的问题难以发现和复现。

8 https://github.com/github/codeql/blob/main/cpp/ql/src/Critical/MemoryNeverFreed.ql
9 https://github.com/github/codeql/blob/main/cpp/ql/src/Critical/MemoryMayNotBeFreed.ql
10 https://github.com/github/codeql/blob/631ccdf380d12ae0d4720d2e9e1c32be6bca1693/
LAMeD：用于内存泄漏检测的 LLM 生成注解  Conference’17，2017 年 7 月，美国华盛顿特区

在此，我们介绍为解决该问题所做的尝试，并从不同角度评估所提出的方法。我们构建了数据集，以便研究 LLM 增强型静态分析在内存泄漏检测方面的多个方面。

表 1：真实内存泄漏数据集及分析器结果


![表 1](articles/a55/images/a55-007.png)


| 项目 | 函数数量 | 目标漏洞数量 | CodeQL 找到的目标漏洞数 | Cooddy 找到的目标漏洞数 | Infer 找到的目标漏洞数 |
|------|----------|--------------|------------------------|------------------------|----------------------|

我们整合了来自带注解的 `funccpp/ql/lib/semmle/code/cpp/models/implementations/Allocation.qll#L365` 的自定义内存模型。
  11 相关文档请参见 https://github.com/program-analysis-team/cooddy/tree/master/docs 及文献 [28]。
  12 https://github.com/program-analysis-team/cooddy/blob/master/docs/MemoryAndResourceLeakChecker.md
  5 https://codeql.github.com/
  6 开源版本位于 https://github.com/program-analysis-team/cooddy
  13 https://github.com/program-analysis-team/cooddy/blob/master/docs/Annotations.md
  7 https://github.com/github/codeql/tree/main/cpp/ql/lib/ext
手动标注的 cJSON 库。本文的五位作者各自为开源 cJSON 库中的 30 多个方法进行了标注，标注内容包括函数的参数或返回值是否应被标记为分配或释放内存。请注意，标注指南不可能面面俱到（否则该任务可通过形式化规则方法轻松解决）；标注者被指示选择项目中用作构造函数/析构函数风格的函数，并仔细分析其用法：如果某个函数分配的内存需要单独释放，则该函数被标记为分配函数。

| 项目 | 函数总数 | AllocSource | FreeSink | 两者皆有 | 未标注 |
|------|----------|-------------|----------|----------|--------|
| cjson | 152 | 6 | 0 | 0 | 0 |
| curl | 2250 | 14 | 2 | 1 | 0 |
| libsolv | 1513 | 5 | 0 | 1 | 1 |
| libtiff | 1103 | 9 | 2 | 3 | 1 |
| libxml2 | 2695 | 4 | 0 | 0 | 0 |
| rabbitmq-c | 274 | 2 | 1 | 0 | 0 |
| libssh2 | 473 | 3 | 0 | 0 | 0 |
| 总计 | 8460 | 43 | 5 | 5 | 2 |

### 5.2 标注质量

初始手动标注经过审核，特别是歧义案例由一位专家标注者（作者之一）解决。最终数据集对应 cJSON 仓库 master 分支的最新版本¹⁴，包含 152 个函数，每个函数可选地带有 AllocSource 或 FreeSink 标签。没有函数同时带有两个标签，44 个函数被标记为执行内存分配（AllocSource），11 个被标记为执行内存释放（FreeSink），其余 97 个函数未标注。此标注方案旨在检查 LAMeD 能否找到所有分配/释放内存的函数。此外，不标记冗余函数也很重要，因为这可能导致分析中出现大量误报。我们使用此手动标注数据集来比较不同 LLM 模型和上下文设置。在精确率/召回率方面表现最佳的配置随后被用于为静态代码分析工具生成标注，以应用于下文描述的真实内存泄漏数据集。

**真实内存泄漏数据集。** 为了评估方法在实际内存泄漏上的效果，我们根据两个标准从 DiverseVul [15] 漏洞数据集中选择了几个 C 项目：在现代环境中易于编译（无需复杂设置），以及包含真实的内存泄漏。我们测试了三个 LLM：Codestral [2]、Qwen2.5-Coder-32B [37] 和 DeepSeek-R1-70B [30]¹⁵。在我们的实验中，这些模型提供的响应结构良好（JSON 格式），且在不同查询间保持一致；同时，这些响应的内容质量也显著优于其他替代方案。除此之外，我们优先选择可在本地网络中部署和离线查询的模型，因为通过外部服务处理专有代码对于有安全限制的项目可能不可行。

在此步骤中，我们评估了额外上下文和过滤对 LLM 在标注生成任务中性能的影响。指标基于手动标注计算，结果比较如表 2 所示。我们将正确标注且分配/释放标记正确的函数计为真正例（TP）。如果函数被标注但标签不同，则视为假正例（FP）。假负例（FN）是指 LLM 未标注（标签集为空）但在真实标注数据集中有标注的函数。我们计算了精确率。
涉及过时的依赖项）以及已记录的内存泄漏问题（已在 GitHub 上解决）。我们按如下方式定义精确率（Precision）和召回率（Recall）指标：


![表 2](articles/a55/images/a55-008.png)


对于每个选中的案例，我们手动选择了已被开发者报告、确认并修复的内存泄漏（“目标缺陷”）。每个内存泄漏都对应其自身的“修复”提交，而仓库中父提交对应的状态则被纳入数据集。在我们的对比中，我们考虑了不同的配置：提示中提供的函数是否包含被调用函数（callees）作为上下文，以及是否进行后过滤。此外，我们还测试了后过滤对结果的影响。基于对比结果，不同模型生成的注释总数各不相同；DeepSeek-R1-70B 倾向于生成更多注释。因此，它预期能提供最高的召回率值 0.646 和最低的精确率值 0.574。后过滤可以将注释函数的总数减少约 20-25%，并在每次运行中显著提高精确率。此外，额外上下文对不同模型的效果不同，只有在 Qwen2.5-Coder-32B 上，添加上下文才提高了精确率。

参数数量最多的模型 DeepSeek-R1-70B 在对比中并未提供更好的结果，这可能是由于 Llama 对 R1 模型的蒸馏所致（该模型可在 https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B 获取）。

各项目的具体统计数据汇总于表 1。该表显示了每个仓库的平均函数数量（使用 Joern 计算）、每个项目的目标缺陷数量（一个缺陷对应仓库的一个版本），以及分析器（CodeQL、Cooddy、Infer）在数据集上未经任何定制的结果。虽然在此场景下可靠地量化内存泄漏检测器的误报率具有挑战性——可能存在其他无关的内存问题——但该数据集允许验证检测器是否能识别已知的内存泄漏。此外，真实世界中的内存相关缺陷通常代表更具挑战性的检测场景。

[来源页 6]
会议'17，2017年7月，华盛顿特区，美国  Shemetova 等人
表 2：基于 LLM 对 cJSON 的标注结果：真阳性（TP）、假阳性（FP）、假阴性（FN）、精确率与召回率；CE — 上下文增强，PF — 后过滤，# — 生成的标注总数。

| 模型 | CE | PF | TP | FP | FN | 精确率 | 召回率 | # |
|------|----|----|----|----|----|--------|--------|----|
| DeepSeek-R1-70B | — | — | 31 | 23 | 17 | 0.574 | 0.646 | 54 |
| | — | ✓ | 30 | 12 | 18 | 0.714 | 0.625 | 42 |
| | ✓ | — | 29 | 23 | 18 | 0.558 | 0.617 | 52 |
| | ✓ | ✓ | 28 | 13 | 19 | 0.683 | 0.596 | 41 |
| Codestral | — | — | 28 | 12 | 20 | 0.7 | 0.583 | 40 |
| | — | ✓ | 28 | 2 | 20 | 0.933 | 0.583 | 31 |
| | ✓ | — | 23 | 14 | 24 | 0.622 | 0.489 | 37 |
| | ✓ | ✓ | 22 | 6 | 25 | 0.786 | 0.468 | 28 |
| Qwen2.5-Coder-32B | — | — | 31 | 12 | 16 | 0.721 | 0.66 | 43 |
| | — | ✓ | 29 | 3 | 18 | 0.906 | 0.617 | 32 |
| | ✓ | — | 28 | 10 | 20 | 0.737 | 0.583 | 38 |
| | ✓ | ✓ | 27 | 2 | 21 | 0.931 | 0.562 | 29 |

表 3：CodeQL 与 LAMeD 标注集对比。


![表 3](articles/a55/images/a55-009.png)


| 项目 | LAMeD | CodeQL | A_LAMeD ∩ A_CodeQL |
|------|-------|--------|---------------------|
| cjson | 24 | 1 | 0 |
| curl | 117 | 1 | 1 |
| libsolv | 88 | 2 | 2 |
| libtiff | 18 | 0 | 0 |
| libxml2 | 91 | 7 | 0 |
| rabbitmq-c | 10 | 1 | 1 |
| libssh2 | 27 | 3 | 1 |

Codestral 和 Qwen2.5-Coder 在该任务上的平均表现接近，但 Codestral 参数量更少（22B），因此推理速度更快，这对于基于 LLM 标注的大规模应用场景可能很重要。因此，我们选择使用经过后过滤的 Codestral 模型进行实际内存泄漏检测质量评估。

5.2.2 CodeQL 启发式标注与 LAMeD 标注对比。CodeQL 拥有自己的启发式方法 HeuristicAllocationFunctionByName16 来识别额外的分配函数。根据文档，该方法要求：(1) 函数名中包含单词 alloc；(2) 函数返回指针类型；(3) 存在一个唯一的无符号整数类型参数。

我们使用 CodeQL 为实际数据集中的项目生成了标注，并检查了与 LAMeD 生成标注的交集大小。对比结果如表 3 所示。

5.3 实际内存泄漏检测质量

为了评估生成的标注对静态代码分析器实际内存泄漏检测的影响，我们考虑两个重要特征：发现的目标缺陷数量以及分析器警告数量（有标注和无标注情况下）。

我们为实际缺陷数据集中的每个仓库生成了标注；然后，分别配置 CodeQL 和 Cooddy 使用生成的标注，并在每个仓库上独立运行。接着，我们手动检查了包含目标缺陷的目标文件的相关报告，以确认分析器已发现该缺陷。CodeQL 在两种设置（无标注/有标注）下均使用其自身的标注（由 HeuristicAllocationFunctionByName 生成）。此外，CodeQL 的自定义内存模型假设分配函数总是将内存分配给返回值，因此 LAMeD 生成的标注中不包含此属性的部分被排除在外。Cooddy 允许针对内存分配到的变量进行细粒度配置，因此我们使用了完整的标注集。

CodeQL 和 Cooddy 的结果如表 4 所示。LAMeD 生成的标注有助于增加 Cooddy 和 CodeQL 在不同项目中发现的缺陷数量。有趣的是，尽管 libxml2 有大量标注，但未发现任何缺陷。与“无标注”设置相比，两个分析器在有标注情况下的警告数量显著增加。很容易看出标注数量与警告数量之间存在直接关系。另请注意，某些集合……
表 3 的第二列和第三列分别展示了 LAMeD 和 CodeQL 为每个项目生成的平均注解数量，列“𝐴LAMeD ∩ 𝐴CodeQL”显示了 LAMeD 与 CodeQL 生成注解集合中的平均公共注解数量。LAMeD 生成注解的数量在所有项目上都显著超过 CodeQL 启发式注解的数量，因为 CodeQL 仅使用单一启发式规则（如函数命名和签名），而 LAMeD 能够考虑多种情况。对于大多数项目，LAMeD 能够找到 CodeQL 发现的所有分配函数，但在 cJSON 和 libxml2 的情况下，LAMeD 未能识别出某些“底层”分配函数，例如 cJSON_malloc 和 myMallocFunc，这似乎是因为这些函数不直接包含指向已分配内存的指针变量。与此同时，CodeQL 基于函数名称和签名正确地对其进行了注解。


![表 4](articles/a55/images/a55-010.png)


某些注解比其他注解更有效，例如 cjson、libtiff、libssh2 的注解虽然不会产生大量警告，但与“无注解”设置相比，它们有助于发现更多错误。

5.4 讨论

将 LLM 的语义代码理解能力与形式化代码分析的可靠性相结合，是一个重要且富有前景的研究领域。通常，形式化方法用于检查 LLM 生成代码的质量；而我们的 LAMeD 方法则反向运作，利用 LLM 来提高形式化代码分析器的覆盖范围和效率。

我们基于已注解的 cJSON 库函数选择了 Codestral 作为 LAMeD 的骨干模型，并在真实数据集上进行了大量实验，如上所示。少样本提示能够提高 LLM 在目标数据集上的预测质量。在本工作中，我们专注于零样本提示，以便在不引入特定项目示例影响的情况下，比较不同代码仓库的结果。我们得出了以下结论。

16 https://github.com/github/codeql/blob/631ccdf380d12ae0d4720d2e9e1c32be6bca1693/cpp/ql/lib/semmle/code/cpp/models/implementations/Allocation.qll#L365

[来源页 7]
LAMeD：用于内存泄漏检测的 LLM 生成注解  Conference’17, 2017年7月, 华盛顿特区, 美国
表4：CodeQL 与 Cooddy 内存真实泄漏检测结果，分别针对独立内存分配（创建某个对象，该对象应由其释放函数销毁）以及作为更复杂结构一部分的分配（例如，分配的对象被添加到类似队列的对象中，随后随队列析构函数一起释放）两种情况。在第一种情况下，对象分配需要其自身的释放，而在第二种情况下则不需要。重要的是，在标注函数数量较多的情况下，分析器的性能可能会因分析器架构的不同而变差。然而，我们相信，在标注函数的数量与完整性以及内存泄漏检测有效性之间存在有效的权衡。

| 项目 | 平均标注数 | 目标漏洞数 | 平均分析器警告数 |
| :--- | :--- | :--- | :--- |
| | | 无标注 | 有标注 | 无标注 | 有标注 |
| **CodeQL** | | | | | |
| cjson | 24 | 0 | 1 | 0 | 29 |
| curl | 117 | 2 | 3 | 13 | 222 |
| libsolv | 88 | 0 | 1 | 28 | 158 |
| libtiff | 18 | 2 | 2 | 65 | 83 |
| libxml2 | 91 | 0 | 0 | 5 | 118 |
| rabbitmq-c | 10 | 1 | 1 | 13 | 8 |
| libssh2 | 27 | 0 | 2 | 15 | 35 |
| **总计** | **375** | **5** | **10** | **139** | **653** |
| **Cooddy** | | | | | |
| cjson | 24 | 0 | 3 | 0 | 9 |
| curl | 137 | 1 | 2 | 47 | 102 |
| libsolv | 103 | 1 | 1 | 13 | 115 |
| libtiff | 24 | 3 | 4 | 13 | 26 |
| libxml2 | 120 | 0 | 0 | 8 | 114 |
| rabbitmq-c | 10 | 0 | 0 | 1 | 4 |
| libssh2 | 53 | 0 | 0 | 4 | 21 |
| **总计** | **471** | **5** | **10** | **86** | **391** |

首先，我们想探究 LLM 提示能否作为安全专家为代码中内存分配相关过程标注源和汇的辅助或替代手段。根据手动标注的 cJSON 库，我们可以得出结论：LLM 提供了足够的精度，并且能够使标注更高效，因为对专家帮助的需求会减少。

基于对 LLM 生成标注与分析器基于启发式标注（例如 CodeQL）的比较，我们可以回答 RQ1：我们发现，LLM 能够基于上下文（例如 `solv_chksum_create`）标注更复杂的函数。

6  相关工作
在本节中，我们回顾与本研究相关的工作，从传统的、非神经网络的自动化内存泄漏检测方法开始——涵盖二进制分析和源代码分析方法——然后调查利用大型语言模型（LLM）进行源代码分析的工作。

6.1  LLM 出现之前的内存泄漏检测
6.1.1 二进制分析。用于内存管理的二进制分析工具对于内存清理（垃圾回收）可能不会自动发生的语言和环境至关重要。C/C++ 中最流行的内存分析工具是 Valgrind [51]，它可以在“可控的”类似调试器的环境中运行代码，并帮助识别内存泄漏、未初始化内存使用以及无效内存访问等问题。Valgrind 的动态分析在内存泄漏已经以某种方式显现出来时，或者在开发过程中进行主动内存测试时尤其有价值。然而，这些场景并非我们研究的重点；我们的主要目标是“扫描”整个代码库以发现潜在问题。其他值得注意的二进制分析器包括 Dr. Memory 17 [8]、PurifyPlus18、Insure++19、Intel Inspector 20 等。二进制分析可以采用统计方法，如 PCA [45] 和其他机器学习技术，以发现内存访问模式中的异常 [29, 47]。AddressSanitizer [57]（集成在 GCC 和 Clang 中；LeakSanitizer 是
忽略诸如 cJSON_malloc 这类分配函数（可集成到 AddressSanitizer 中）的方法，其工作于源代码层面，通过简单的名称和基于签名的启发式规则进行标记，并且需要在编译期间启用。Electric Fence21 则是二进制分析的另一个例子；它挂钩内存分配调用，但不对二进制本身进行注释；可以将其称为运行时内存保护工具。最近，人们尝试将二进制分析与大语言模型（LLM）相结合，例如 ChatWithBinary 工具22，但该领域仍处于起步阶段。

6.1.2 源代码分析。此类工具直接处理项目代码，无需运行时执行程序逻辑。这些工具更适合对项目进行广泛的内存相关问题扫描，例如作为标准持续集成流水线的一部分，因此与以下内容更相关：

17 https://github.com/DynamoRIO/drmemory
18 https://www.unicomsi.com/products/purifyplus/
19 https://www.parasoft.com/products/parasoft-insure/
20 https://www.intel.com/content/www/us/en/developer/tools/oneapi/inspector.html
21 https://packages.ubuntu.com/en/electric-fence

至于注释对内存泄漏检测质量的影响（研究问题2），工具先前未发现的错误总数平均有所增加。鉴于我们的方法可以说相当直接，这令人感到乐观。

然而，需要注意的是，LLM 标记的大量注释函数可能会增加发现的错误数量，但为此付出的代价也很高：分析器警告的数量可能会急剧增加（研究问题3）。在实践中，这对于大型代码库来说可能是一个问题：现代静态分析器在没有任何特定注释/配置的情况下，默认情况下误报率很高。使用注释导致警告数量增长的原因可以解释为：（1）注释集合中存在误报的分配函数，此时分析器会期望实际上并不需要的释放操作；此外，每次调用此类函数都会产生一个误报警告；（2）分析器本身的工作原理——即使对于完美的注释，误报也是可能的，例如当同一个函数被多次调用时。

22 https://github.com/Protosec-Research/ChatWithBinary

[来源页 8]
会议'17，2017年7月，华盛顿特区，美国  谢梅托娃等人。
当前工作。此类中的重要工具包括 Infer 23 [6, 10–13, 21, 52, 55] 及其用于缓冲区溢出分析的 Inferbo 库 [68]，以及基于静态值流分析（SVF）[33, 58–60, 67] 的研究路线。基于代码分析的工业解决方案包括 Coverity 24、SMOKE [24]、Sparrow 25 [39]、KLEE [9]、Clang 静态分析器 26 [17] 等。

K-Meld [23] 提出了一种 Linux 内核规模的内存泄漏检测方法，它采用静态内核内存泄漏检测器，通过构建全程序表示（使用 LLVM IR 和过程间控制流分析），并借助一种结合使用感知和结构感知分析以及上下文感知规则挖掘的方法，自动识别内存分配函数及其对应的释放函数。它采用一种所有权推理机制，利用增强的逃逸分析来确定分配的对象何时逃逸（即其所有权被转移），并识别消费函数（释放或全局消耗对象的被调用者），以决定每个内存释放由哪个代码上下文负责。K-Meld 通过模式匹配常见的错误清理序列，静态检查每个分配点的控制流中是否存在缺失的释放调用。K-Meld 在 Linux 内核中发现了 218 个新的内存泄漏错误（41 个已分配的 CVE），其中 115 个泄漏存在于专用模块中，从而证明了其在检测即使经过大量定制的内核组件中的泄漏方面的有效性。代码已由作者发布 27，但似乎缺少将其应用于其他代码库所需的文件 28。

一种更新的内存泄漏检测方法称为 Memory Leak Hunter [5]，它提出（1）构建一个特殊的“过程图”

6.2.1 大语言模型与静态代码分析。有一系列研究致力于大语言模型与静态代码分析方法的协同工作，将大语言模型的语义代码理解能力与传统方法提供的精确知识相结合。大语言模型已被用于增强传统方法，以完成 C 代码中推断错误规范 [14] 和生成代码修订 [63] 的任务。一个有趣的特例是故障定位任务，其目标是检测导致错误的代码部分 [40, 66]。这种类型的代码分析目前尚未被工业界广泛采用，因为现有的静态分析方法无法提供关于错误根本原因的有用解释，而大语言模型有潜力弥补这一缺陷。大语言模型已成功应用于自动程序修复（APR），当确切的错误位置已知时，目标是生成修复补丁 [35, 71]。与此同时，错误定位和漏洞检测对大语言模型来说似乎要困难得多。最近的几项研究表明，目前大语言模型在这方面的性能有限 [4, 25]，需要新的研究方向来提升大语言模型在这一潜在非常有用的应用中的性能 [20, 27, 61]。静态分析工具通过向大语言模型上下文提供结构化的代码信息来改进上述解决方案，这在处理大型代码库时尤为重要 [16, 65, 69]。在 [41] 中，大语言模型被用于过滤静态分析工具的误报。最近，基于大语言模型的智能体工具因其多策略特性而在复杂的代码分析任务中变得流行 [34]。GPT-4 被应用于通过静态分析步骤（如代码检索和调用）模拟伪代码执行以进行故障定位。
结合数据流信息和调用图的结构，图重构[32]。Skip-analyzer[48] 是一个两阶段基于 ChatGPT 的工具，用于检测资源泄漏和空指针解引用等错误，并过滤误报。其资源泄漏数据集包含由 Infer 分析器收集的 46 个实例，展示了 GPT-4 在资源泄漏检测方面的效率。类似地，文献[64] 使用 LLM 提示来定位资源获取和释放，然后分析这些点之间的执行路径。相比之下，我们提出在函数级标注阶段将 LLM 与现有静态分析器结合，专门针对内存泄漏。我们的方法在广泛的人工合成数据集和真实世界开源项目上都展示了有效性。少数工作引入了 LLM 与代码分析引擎的结合，利用 LLM 定位代码中的关键部分、减少符号引擎负载或推断未决路径的结论[44]；在 Liu 等人[46] 的工作中，LLM 生成函数属性描述，供符号引擎进一步处理，然后应用于智能合约验证。

6.2 用于源代码的 LLM

基于 AI 的源代码分析方法已有数十年的历史，应用于软件工程的 AI 也是如此[18]。然而，直到基于 Transformer 的上下文词嵌入[19, 26] 以及后来的大型生成语言模型[1, 7, 54] 和基于这些模型的软件开发者“AI 助手”的出现，该领域才获得了研究界前所未有的关注。这里我们聚焦于与本研究相关的领域部分：连接 LLM 与形式化代码分析方法的研究。

7 结论

在这项工作中，我们提出了 LAMeD，一种新颖的自动生成源代码中函数标注的方法，并证明这些标注有助于内存泄漏检测。我们的实验表明，LLM 生成的标注非常精确（Codestral 在手动标注的 cJSON 上精确度为 0.933）；然而，召回率较低，平均仅接近 0.6，这意味着更多函数可以被标注为源或汇。此外，生成的标注几乎在所有情况下都提高了 CodeQL 和 Cooddy 分析器的内存泄漏检测准确性。

[来源页 9]
LAMeD：用于内存泄漏检测的 LLM 生成标注  Conference'17, 2017年7月, 华盛顿特区, 美国
所有项目。在使用 LAMeD 注解后，两个分析器生成的警告总数显著增加。但需要注意的是，并非所有项目都观察到了这种提升。

我们认为，这种方法目前只是触及了皮毛。首先，为那些在代码库中被调用但尚未实现的函数（特别是从外部库导入的项目）生成有意义的注解，似乎具有潜在益处。其次，作为对软件工程社区尤为有用的一步，可以针对最广泛使用的开源库（例如 openssl）中的函数，执行基于 LLM 的内存相关注解生成。这样，预先准备好（然后手动验证）的配置文件将为分析器提供更多用于推理的信息，并不可避免地使其能够降低误报检测的百分比：分析器通常对外部项的调用“做最坏打算”，因此会产生大量误报。

作为未来工作，除了内存泄漏检测，我们认为 LLM 还可用于检测其他关键软件缺陷，例如缓冲区溢出或竞态条件。我们的初步实验（未在本工作中报告）证实了这种方法的可行性，这可以将 LLM 在静态分析中的效用扩展到更广泛的缺陷类型，从而显著提高软件质量。

[8] Derek Bruening and Qin Zhao. 2011. Practical memory checking with Dr. Memory. In International Symposium on Code Generation and Optimization (CGO 2011). IEEE, 213–223.
[9] Cristian Cadar, Daniel Dunbar, Dawson R Engler, et al. 2008. Klee: unassisted and automatic generation of high-coverage tests for complex systems programs. In OSDI, Vol. 8. 209–224.
[10] Cristiano Calcagno and Dino Distefano. 2011. Infer: An Automatic Program Verifier for Memory Safety of C Programs. In NASA Formal Methods, Mihaela Bobaru, Klaus Havelund, Gerard J. Holzmann, and Rajeev Joshi (Eds.). Springer Berlin Heidelberg, Berlin, Heidelberg, 459–465.
[11] Cristiano Calcagno, Dino Distefano, Peter O’Hearn, and Hongseok Yang. 2009. Compositional shape analysis by means of bi-abduction. In Proceedings of the 36th annual ACM SIGPLAN-SIGACT symposium on Principles of programming languages. 289–300.
[12] Cristiano Calcagno, Dino Distefano, and Peter O’Hearn. 2015. Open-sourcing Facebook Infer: Identify bugs before you ship. code. facebook. com blog post 11 (2015).
[13] Cristiano Calcagno, Dino Distefano, Peter W. O’Hearn, and Hongseok Yang. 2011. Compositional Shape Analysis by Means of Bi-Abduction. J. ACM 58, 6, Article 26 (dec 2011), 66 pages. https://doi.org/10.1145/2049697.2049700
[14] Patrick J Chapman, Cindy Rubio-González, and Aditya V Thakur. 2024. Interleaving Static Analysis and LLM Prompting. In Proceedings of the 13th ACM SIGPLAN International Workshop on the State Of the Art in Program Analysis. 9–17.
[15] Yizheng Chen, Zhoujie Ding, Lamya Alowain, Xinyun Chen, and David Wagner. 2023. DiverseVul: A new vulnerable source code dataset for deep learning based vulnerability detection. In Proceedings of the 26th International Symposium on Research in Attacks, Intrusions and Defenses. 654–668.
[16] Yuxiao Chen, Jingzheng Wu, Xiang Ling, Changjiang Li, Zhiqing Rui, Tianyue Luo, and Yanjun Wu. 2024. When Large Language Models Confront Repository-Level Automatic Program Repair: How Well They Done?. In Proceedings of the
可靠性。此外，除了可通过现有工具（如 Infer、CodeQL、Coverity、Cooddy 等）检测到的错误和漏洞外，还可以考虑对某些在没有人工参与的情况下，形式化分析技术可能不足以处理的错误，采用类似的、基于 LLM 增强的方法。

8 数据可用性

我们正在发布重现本工作结果所需的补充材料，包括：完全人工标注的开源 cJSON 库函数、从 GitHub 收集的用于评估分析器能力的真实内存泄漏案例，以及我们用于 LLM 的提示词。这些材料已匿名上传至 Zenodo30。我们计划在论文被接收后正式公开发布。

参考文献

[1] Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, 等. 2023. Gpt-4 技术报告. arXiv 预印本 arXiv:2303.08774 (2023).
[2] Mistral AI. 2024. Codestral-22B-v0.1: 一个用于代码生成的 220 亿参数模型. https://huggingface.co/mistralai/Codestral-22B-v0.1 访问日期: 2025-03-23.
[3] Meysam Alizadeh, Maël Kubli, Zeynab Samei, Shirin Dehghani, Mohammadmasiha Zahedivafa, Juan Diego Bermeo, Maria Korobeynikova, 和 Fabrizio Gilardi. 2024. 用于文本标注的开源 LLM：模型选择与提示设计的实用指南. arXiv 预印本 arXiv:2407.10417 (2024).
[4] 2024 IEEE/ACM 第 46 届国际软件工程大会：配套论文集. 459–471.
[17] Clang 团队. 2024. Clang 静态分析器. LLVM 项目. https://clang-analyzer.llvm.org/ 访问日期: 2024-08-23.
[18] Dennis de Champeaux, Hermann Kaindl, Joachim Laubsch, 和 Albert Schappert. 1994. 面向对象软件工程中的人工智能. 载于《面向对象编程系统、语言与应用会议附录》(Addendum). 127–130.
[19] Jacob Devlin, Ming-Wei Chang, Kenton Lee, 和 Kristina Toutanova. 2019. BERT：用于语言理解的深度双向 Transformer 预训练. 载于《2019 年北美计算语言学协会人类语言技术会议论文集》(第 1 卷：长文与短文). 4171–4186.
[20] Yangruibo Ding, Yanjun Fu, Omniyyah Ibrahim, Chawin Sitawarin, Xinyun Chen, Basel Alomair, David Wagner, Baishakhi Ray, 和 Yizheng Chen. 2024. 使用代码语言模型进行漏洞检测：我们走了多远？arXiv 预印本 arXiv:2403.18624 (2024).
[21] Dino Distefano, Manuel Fähndrich, Francesco Logozzo, 和 Peter W O’Hearn. 2019. 在 Facebook 扩展静态分析. 美国计算机学会通讯 62, 8 (2019), 62–70.
[22] Zakir Durumeric, Frank Li, James Kasten, Johanna Amann, Jethro Beekman, Mathias Payer, Nicolas Weaver, David Adrian, Vern Paxson, Michael Bailey, 和 J. Alex Halderman. 2014. Heartbleed 事件. 载于《2014 年互联网测量会议论文集》(加拿大不列颠哥伦比亚省温哥华市) (IMC '14). 美国计算机学会, 纽约, NY, USA, 475–488. https://doi.org/10.1145/2663716.2663755
[23] Navid Emamdoost, Qiushi Wu, Kangjie Lu, 和 Stephen McCamant. 2021. 利用所有权推理检测专用模块中的内核内存泄漏. 载于《2021 年年度网络与分布式系统安全研讨会》(NDSS'21).
[24] Gang Fan, Rongxin Wu, Qingkai Shi, Xiao Xiao, Jinguo Zhou, 和 Charles Zhang. 2019. Smoke：面向数百万行代码的可扩展路径敏感内存泄漏检测. 载于《2019 年 IEEE/ACM 第 41 届国际软件工程大会》(ICSE). IEEE, 72–82.
模型设置与微调。arXiv:2307.02179 [cs.CL] https://arxiv.org/abs/2307.02179  
[25] Chongzhou Fang, Ning Miao, Shaurya Srivastav, Jialin Liu, Ruoyu Zhang, Ruijie Fang, Asmita, Ryan Tsang, Najmeh Nazari, Han Wang, and Houman Homayoun. 2024. 用于代码分析的大型语言模型：LLM 真的能胜任工作吗？arXiv:2310.12357 [cs.SE] https://arxiv.org/abs/2310.12357  
[4] Abhinav Anand, Shweta Verma, Krishna Narasimhan, and Mira Mezini. 2024. 关于代码-LLM（未）学到什么的批判性研究。arXiv:2406.11930 [cs.SE] https://arxiv.org/abs/2406.11930  
[26] Zhangyin Feng, Daya Guo, Duyu Tang, Nan Duan, Xiaocheng Feng, Ming Gong, Linjun Shou, Bing Qin, Ting Liu, Daxin Jiang, et al. 2020. CodeBERT：一种面向编程与自然语言的预训练模型。收录于《计算语言学协会发现：EMNLP 2020》。第1536–1547页。  
[5] Hayk Aslanyan, Hovhannes Movsisyan, Hripsime Hovhannisyan, Zhora Gevorgyan, Ruslan Mkoyan, Arutyun Avetisyan, and Sevak Sargsyan. 2024. 结合静态分析与定向符号执行以实现可扩展且准确的内存泄漏检测。IEEE Access (2024)。  
[27] Zeyu Gao, Hao Wang, Yuchen Zhou, Wenyu Zhu, and Chao Zhang. 2023. 我们在利用大型语言模型进行漏洞检测方面走了多远。arXiv 预印本 arXiv:2311.12420 (2023)。  
[6] Sam Blackshear and PW O’Hearn. 2017. 开源 RacerD：大规模快速静态竞态检测。code.facebook.com 博客文章 (2017)。  
[28] Alexander Yurievich Gerasimov, Alexey Alexeyevich Kanakhin, Petr Alekseevich Privalov, Andrey Alexandrovich Zhukov, and Evgenii Arkadievich Kaminskii. 2022. 案例研究：面向性能问题检测的源代码静态分析。《俄罗斯科学院系统编程研究所学报》34, 4 (2022), 7–20。  
[7] Tom B Brown. 2020. 语言模型是少样本学习者。arXiv 预印本 arXiv:2005.14165 (2020)。  

30 https://zenodo.org/communities/llm-4-lsr  

[来源页 10]  
会议'17，2017年7月，华盛顿特区，美国  Shemetova 等人。
[29] Seyed Mohammad Ghaffarian 和 Hamid Reza Shahriari。2017 年。基于机器学习和数据挖掘技术的软件漏洞分析与发现：综述。《ACM 计算调查》50 卷，第 4 期，第 56 条（2017 年 8 月），共 36 页。https://doi.org/10.1145/3092566

[30] Daya Guo、Dejian Yang、Haowei Zhang、Junxiao Song、Ruoyu Zhang、Runxin Xu、Qihao Zhu、Shirong Ma、Peiyi Wang、Xiao Bi 等人。2025 年。DeepSeek-R1：通过强化学习激励大语言模型的推理能力。arXiv 预印本 arXiv:2501.12948（2025 年）。

[31] Daya Guo、Qihao Zhu、Dejian Yang、Zhenda Xie、Kai Dong、Wentao Zhang、Guanting Chen、Xiao Bi、Yu Wu、YK Li 等人。2024 年。DeepSeek-Coder：当大语言模型遇到编程——代码智能的崛起。arXiv 预印本 arXiv:2401.14196（2024 年）。

[32] Yu Hao、Weiteng Chen、Ziqiao Zhou 和 Weidong Cui。2023 年。E&V：通过伪代码执行与验证提示大语言模型进行静态分析。CoRR abs/2312.08477（2023 年）。https://doi.org/10.48550/ARXIV.2312.08477 arXiv:2312.08477

[33] Ben Hardekopf 和 Calvin Lin。2011 年。面向数百万行代码的流敏感指针分析。载于《第九届 IEEE/ACM 国际代码生成与优化研讨会论文集》（CGO '11）。IEEE 计算机学会，美国，第 289–298 页。

[34] Junda He、Christoph Treude 和 David Lo。2025 年。基于大语言模型的多智能体系统在软件工程中的应用：文献综述、愿景与未来之路。《ACM 软件工程方法论汇刊》（2025 年 1 月）。https://doi.org/10.1145/3712003 刚被接收。

[35] Soneya Binta Hossain、Nan Jiang、Qiang Zhou、Xiaopeng Li、Wen-Hao Chiang、Yingjun Lyu、Hoan Nguyen 和 Omer Tripp。2024 年。深入探究大语言模型在软件工程中的代码生成能力：一项实证研究。arXiv 预印本 arXiv:2405.01810（2024 年）。

[51] Nicholas Nethercote 和 Julian Seward。2007 年。Valgrind：一个用于重量级动态二进制插桩的框架。《ACM SIGPLAN 通知》42 卷，第 6 期（2007 年），第 89–100 页。

[52] Peter O’Hearn。2019 年。分离逻辑。《ACM 通讯》62 卷，第 2 期（2019 年），第 86–95 页。

[53] Felipe Pezoa、Juan L Reutter、Fernando Suarez、Martín Ugarte 和 Domagoj Vrgoč。2016 年。JSON Schema 基础。载于《第 25 届万维网国际会议论文集》。国际万维网会议指导委员会，第 263–273 页。

[54] Alec Radford、Jeffrey Wu、Rewon Child、David Luan、Dario Amodei、Ilya Sutskever 等人。2019 年。语言模型是无监督的多任务学习者。OpenAI 博客 1 卷，第 8 期（2019 年），第 9 页。

[55] John C Reynolds。2002 年。分离逻辑：一种用于共享可变数据结构的逻辑。载于《第 17 届 IEEE 计算机科学逻辑年度研讨会论文集》。IEEE，第 55–74 页。

[56] Baptiste Roziere、Jonas Gehring、Fabian Gloeckle、Sten Sootla、Itai Gat、Xiaoqing Ellen Tan、Yossi Adi、Jingyu Liu、Romain Sauvestre、Tal Remez 等人。2023 年。Code Llama：面向代码的开放基础模型。arXiv 预印本 arXiv:2308.12950（2023 年）。

[57] Konstantin Serebryany、Derek Bruening、Alexander Potapenko 和 Dmitriy Vyukov。2012 年。AddressSanitizer：一种快速地址健全性检查器。载于《2012 年 USENIX 年度技术会议（USENIX ATC 12）》。第 309–318 页。

[58] Yulei Sui、Peng Di 和 Jingling Xue。2016 年。面向多线程程序的稀疏流敏感指针分析。载于《2016 年国际代码生成与优化研讨会论文集》（西班牙巴塞罗那）（CGO '16）。美国纽约，美国计算机协会，第 160–170 页。https://doi.org/10.1145/2854038.2854043

[59] Yulei Sui 和 Jingling Xue。2016 年。SVF：LLVM 中的过程间静态值流分析框架。
[36] Binyuan Hui. 2023. 一份精选的、用于研究的最佳代码-LLM 精选列表。
[37] Binyuan Hui, Jian Yang, Zeyu Cui, Jiaxi Yang, Dayiheng Liu, Lei Zhang, Tianyu Liu, Jiajun Zhang, Bowen Yu, Keming Lu 等人. 2024. Qwen2.5-coder 技术报告. arXiv 预印本 arXiv:2409.12186 (2024).
[38] joern.io. 2024. Joern：漏洞猎人的工作台. https://github.com/joernio/joern
[39] Yungbum Jung 和 Kwangkeun Yi. 2008. 基于参数化过程摘要的实用内存泄漏检测器. 见《第7届内存管理国际研讨会论文集》. 131–140.
[40] Sungmin Kang, Gabin An 和 Shin Yoo. 2024. 基于 LLM 的可解释故障定位的定量与定性评估. 《ACM 软件工程汇刊》1, FSE (2024), 1424–1446.
[41] Anant Kharkar, Roshanak Zilouchian Moghaddam, Matthew Jin, Xiaoyu Liu, Xin Shi, Colin Clement 和 Neel Sundaresan. 2022. 学习减少分析型缺陷检测器中的误报. 见《第44届国际软件工程会议论文集》(宾夕法尼亚州匹兹堡) (ICSE '22). 美国计算机协会, 纽约, NY, USA, 1307–1316. https://doi.org/10.1145/3510003.3510153
[42] Hannah Kim, Kushan Mitra, Rafael Li Chen, Sajjadur Rahman 和 Dan Zhang. 2024. MEGAnno+：一种人-LLM 协作标注系统. arXiv:2402.18050 [cs.CL] https://arxiv.org/abs/2402.18050
[43] Harrison Lee, Samrat Phatale, Hassan Mansoor, Thomas Mesnard, Johan Ferret, Kellie Lu, Colton Bishop, Ethan Hall, Victor Carbune, Abhinav Rastogi 等人. 2023. 用于自动化缺陷定位和修复的语言模型. 见《第25届编译器构建国际会议论文集》. 《ACM 软件工程汇刊》1, FSE (2024), 1471–1493. 265–266.
[60] Yulei Sui, Ding Ye 和 Jingling Xue. 2012. 使用全稀疏值流分析进行静态内存泄漏检测. 见《2012年国际软件测试与分析研讨会论文集》(美国明尼苏达州明尼阿波利斯) (ISSTA 2012). 美国计算机协会, 纽约, NY, USA, 254–264. https://doi.org/10.1145/2338965.2336784
[61] Yuqiang Sun, Daoyuan Wu, Yue Xue, Han Liu, Wei Ma, Lyuye Zhang, Miaolei Shi 和 Yang Liu. 2024. LLM4Vuln：用于解耦和增强 LLM 漏洞推理的统一评估框架. arXiv 预印本 arXiv:2401.16185 (2024).
[62] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser 和 Illia Polosukhin. 2017. 注意力机制即一切. 见《第31届国际神经信息处理系统会议论文集》(美国加利福尼亚州长滩) (NIPS'17). Curran Associates 公司, Red Hook, NY, USA, 6000–6010.
[63] Nalin Wadhwa, Jui Pradhan, Atharv Sonwane, Surya Prakash Sahu, Nagarajan Natarajan, Aditya Kanade, Suresh Parthasarathy 和 Sriram Rajamani. 2024. CORE：使用 LLM 解决代码质量问题. 《ACM 软件工程汇刊》1, FSE (2024), 789–811.
[64] Chong Wang, Jianan Liu, Xin Peng, Yang Liu 和 Yiling Lou. 2025. 通过基于 LLM 的资源导向意图推断提升静态资源泄漏检测. 《第47届国际软件工程会议论文集》(2025).
[65] Jin Wang, Zishan Huang, Hengli Liu, Nianyi Yang 和 Yinhao Xiao. 2023. DefectHunter：一种新颖的、基于 LLM 驱动的增强型 Conformer 的代码漏洞检测方法.
Rlaif: 利用人工智能反馈扩展基于人类反馈的强化学习。注意力机制。arXiv预印本 arXiv:2309.15324 (2023)。
arXiv预印本 arXiv:2309.00267 (2023)。[66] Jiwei Yan, Jinhao Huang, Chunrong Fang, Jun Yan, 和 Jian Zhang. 2024. 更好的调试：结合静态分析与大语言模型实现可解释的崩溃故障定位。arXiv预印本 arXiv:2408.12070 (2024)。
[44] Haonan Li, Yu Hao, Yizhuo Zhai, 和 Zhiyun Qian. 2024. 增强静态分析以实现实际漏洞检测：一种集成大语言模型的方法。《ACM编程语言会议论文集》8, OOPSLA1 (2024), 474–499。
[67] Ding Ye, Yulei Sui, 和 Jingling Xue. 2014. 利用静态值流分析加速未定义值使用的动态检测。载于《年度IEEE/ACM国际代码生成与优化研讨会会议录》（美国佛罗里达州奥兰多，CGO '14）。美国纽约：计算机协会，154–164。https://doi.org/10.1145/2581122.2544154
[45] Wen Li, Haipeng Cai, Yulei Sui, 和 David Manz. 2020. PCA：使用部分调用路径分析检测内存泄漏。载于《第28届ACM联合欧洲软件工程会议与软件工程基础研讨会会议录》。1621–1625。
[68] Kwangkeun Yi. 2017. Inferbo：基于Infer的缓冲区溢出分析器。Meta研究。检索日期：2017年2月6日 (2023)。https://research.facebook.com/blog/2017/2/inferbo-infer-based-buffer-overrun-analyzer/
[46] Ye Liu, Yue Xue, Daoyuan Wu, Yuqiang Sun, Yi Li, Miaolei Shi, 和 Yang Liu. 2024. PropertyGPT：通过检索增强属性生成实现大语言模型驱动的智能合约形式化验证。arXiv预印本 arXiv:2405.02580 (2024)。
[69] Jie Zhang, Haoyu Bu, Hui Wen, Yu Chen, Lun Li, 和 Hongsong Zhu. 2024. 当大语言模型遇到网络安全：系统性文献综述。arXiv预印本 arXiv:2405.03644 (2024)。
[47] Yanling Luo, Jiawei Wan, 和 Shengqin She. 2022. 基于深度学习的软件安全漏洞挖掘。载于《多模态信息分析中的智能系统应用》，Vijayan Sugumaran, A. G. Sreedevi, 和 Zheng Xu (编)。瑞士查姆：Springer国际出版，536–543。
[70] Ziyin Zhang, Chaoyu Chen, Bingchang Liu, Cong Liao, Zi Gong, Hang Yu, Jianguo Li, 和 Rui Wang. 2024. 统一自然语言处理与软件工程的视角：代码语言模型综述。arXiv:2311.07989 [cs.CL] https://arxiv.org/abs/2311.07989
[48] Mohammad Mahdi Mohajer, Reem Aleithan, Nima Shiri Harzevili, Moshi Wei, Alvine Boaye Belle, Hung Viet Pham, 和 Song Wang. 2023. SkipAnalyzer：一种基于大语言模型的具身化代码分析代理。CoRR abs/2310.18532 (2023)。https://doi.org/10.48550/ARXIV.2310.18532 arXiv:2310.18532
[71] Xin Zhou, Sicong Cao, Xiaobing Sun, 和 David Lo. 2024. 大语言模型用于漏洞检测与修复：文献综述与未来展望。《ACM软件工程方法与技术交易》(2024)。
[49] László Nagy. 2025. Bear：一种为clang工具生成编译数据库的工具。https://github.com/rizsotto/Bear 访问日期：2025-03-23。
[50] Arbi Haza Nasution 和 Aytug Onan. 2024. ChatGPT标签：比较低资源语言NLP任务中人工生成与LLM生成标注的质量。IEEE Access (2024)。
