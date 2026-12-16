> 原作见[原文](https://arxiv.org/abs/2511.09268)。arXiv 页面只标注非独占分发许可，未标 CC 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07 补译回填，非 2026-04 原始归档。

# Decoding the Configuration of AI Coding Agents: Insights from Claude Code Projects

**作者**：Hélio Victor F. Santos, Vitor Costa, João Eduardo Montandon, Marco Tulio Valente

**机构**：米纳斯吉拉斯联邦大学（UFMG），巴西贝洛奥里藏特

**arXiv**：2511.09268v1 [cs.SE]，2025 年 11 月 12 日

---

## 摘要

Agentic code assistants（智能体代码助手）是新一代 AI 系统，能够执行端到端的软件工程任务。虽然这类系统承诺带来前所未有的生产力提升，但其行为和效果高度依赖于配置文件——这些配置文件定义了架构约束、编码实践和工具使用策略。然而，目前对这些配置工件的结构和内容知之甚少。本文对 Claude Code（最广泛使用的智能体编码系统之一）的配置生态系统进行了实证研究。我们收集并分析了来自公开 Claude Code 项目的 328 份配置文件，以识别（i）它们指定的软件工程关注点和实践，以及（ii）这些关注点如何在单个文件中共同出现。结果凸显了在智能体配置文件中定义广泛关注点和实践的重要性，特别是要指定智能体应遵循的架构。

---

## 1 引言

智能体代码助手是自主 AI 系统，能够独立执行复杂的软件开发工作流。这类工具在 2024 年随着 Claude Code（Anthropic）、Codex（OpenAI）和 Jules（Google）等工具的出现而诞生，标志着从代码补全工具（如 GitHub Copilot 早期版本）到能够执行端到端软件工程任务的系统的根本性转变。它们不再需要持续的人工引导，而是自主规划解决方案、生成和重构代码、调试问题、运行测试、查询文档，并执行版本控制操作，包括创建提交和提交 Pull Request。

虽然智能体代码助手为自主性而设计，但仍需通过配置规则来引导其行为，帮助提升性能和效果。在软件项目中，这些规则可能定义系统架构、强制编码标准，或指定智能体可以依赖哪些工具——如 linter、测试框架或构建系统。本质上，目标是允许自主性的同时，保持开发与项目指南、工具和最佳实践的一致性。

然而，尽管智能体代码助手日益流行，对其配置文件的结构以及这些文件所揭示的智能体行为和能力，人们知之甚少。为填补这一空白，本文探索了 Claude Code 的配置生态系统——它是目前最先进的智能体编码系统之一。我们收集并分析了来自公开且流行的 Claude Code 项目的 328 份配置文件数据集。基于此数据集，我们试图回答以下研究问题：

- **RQ1**：智能体配置文件中指定了哪些关注点和实践？目标是帮助正在使用或计划使用智能体系统的开发者有效地配置其代码智能体。为此，识别智能体编码系统配置文件中最常指定的软件工程方面和实践尤为重要。我们特别聚焦于广泛使用的 Claude Code 系统的配置文件。

- **RQ2**：除了文本规则外，配置文件是否包含其他元素，如代码示例、链接和图表？目标是确定这些在 Markdown 中有特定标签的元素是否也被开发者在编写代码智能体配置文件时使用。

- **RQ3**：Claude.md 文件最常见的模式是什么？我们意图提供一份典型的智能体配置文件列表，让开发者可以选择最适合自己需求的设置。为此，我们分析了 RQ1 中分析的各关注点和实践在配置文件中的共同出现情况，揭示了最常见的模式。

本文其余部分组织如下：第 2 节介绍 Claude Code 工具，第 3 节描述研究设计（包括数据收集、手动分析和模式分析），第 4、5、6 节分别呈现三个研究问题的结果，第 7 节讨论效度威胁，第 8 节回顾相关工作，第 9 节总结全文。

---

## 2 Claude Code

Claude Code 是由 Anthropic 创建的命令行智能体编码工具，专为辅助开发者的编码工作流而设计。¹ 其功能包括：阅读和理解项目代码库、集成本地开发环境以自动化任务，以及管理 Git 工作流。

> ¹ https://www.anthropic.com/news/claude-3-7-sonnet

为了充分利用 Claude Code，开发者可以提供关于其项目以及智能体应如何与之交互的具体指令。这些指令定义在一个名为 Claude.md 的配置文件中，采用 Markdown 格式编写。对于每个请求，Claude 首先读取该文件的内容，寻找有助于完成请求的信息。这些文件包含广泛的信息，包括通用源代码风格指南、项目目录结构，以及构建、测试和运行项目的命令列表。图 1 展示了一个简单的 Claude.md 文件示例。² 如该示例所示，文件定义了 Claude Code 可执行的 bash 命令、项目使用的代码风格，以及通用工作流指南——例如建议尽可能运行单个测试而非整个测试套件，以提升性能。


![图 1](articles/a37/images/a37-001.png)


> ² 此示例摘录并改编自 Claude Code 官方文档：https://www.anthropic.com/engineering/claude-code-best-practices

```
# CLAUDE.md

This file provides guidance to Claude Code

## Bash commands
- npm run build: Build the project
- npm run typecheck: Run the typechecker

## Code style
- Use ES modules (import/export) syntax, not CommonJS (require)
- Destructure imports when possible (eg. import { foo } from 'bar')

## Workflow
- Be sure to typecheck when you're done making a series of code changes
- Prefer running single tests, and not the whole test suite, for performance
```

**图 1**：Claude.md 文件示例

---

## 3 研究设计

本节介绍研究使用的设计和方法论，包括数据集构建和用于回答研究问题的程序。

### 3.1 数据收集

这一过程经过精心规划，分为以下三个步骤：

**仓库检测**。我们首先在 2025 年 8 月 28 日至 30 日之间收集了使用 Claude Code 的 GitHub 仓库初始列表。为此，我们在 GitHub Search API 上组合执行了多个查询，查找包含 Claude.md 文件的仓库。此次初始搜索返回了 4,724 个仓库。

**仓库筛选**。我们选择了与研究相关的仓库，即受欢迎、活跃且代表真实应用的项目。基于以下标准移除了部分仓库：

1. **流行度**：过滤掉星标少于 100 的仓库——这是实证研究中筛选热门项目的常用代理指标 [2]。
2. **语言**：通过检查仓库名称和描述，排除了非英文仓库。
3. **真实应用**：移除非真实应用的仓库，如 awesome 列表、教程或配置示例。此筛选步骤通过分析仓库描述和 README 手动完成。

从剩余仓库中，我们选择了前 100 个最受欢迎的仓库，即星标数最高的仓库。总体而言，这些项目使用 23 种编程语言实现，其中 JavaScript/TypeScript（35 个项目）、Python（16 个项目）和 Go（9 个项目）最为常见。所有项目都相当受欢迎（星标中位数 950）且活跃（提交中位数 488）。它们也存在时间较长，从首次提交算起的中位年龄为 58 个月。部分入选项目示例包括：modelcontextprotocol/python-sdk（实现 MCP 服务端和客户端的官方 Python SDK）³、oven-sh/bun⁴（流行的 JavaScript 运行时环境），以及 callstack/react-native-testing-library（React Native 测试库）⁵。

> ³ https://github.com/modelcontextprotocol/python-sdk
> ⁴ https://github.com/oven-sh/bun
> ⁵ https://github.com/callstack/react-native-testing-library

**获取 CLAUDE.md 文件**。最后，我们从选定的仓库中获取了 CLAUDE.md 文件。在此过程中，我们检测到 45 个文件充当"记忆库"（memory banks）——即仅指向项目内其他 Markdown 文件的文件。在这些情况下，我们改为获取所引用文件的内容。在此过程结束时，我们共获得了 328 份 CLAUDE.md 文件。

### 3.2 手动分析

我们解析了数据集中所有 328 份 Claude.md 文件，提取其章节标题。在 Markdown 中，章节标题用井号（#）表示，井号数量表示章节层级（如 # 为一级，## 为二级，以此类推）。为回答提出的各个研究问题，我们聚焦于二级章节——即以 ## 开头的章节——因为一级章节通常用于文件的主标题（如图 1 所示的 Claude.md）。因此，由于 Claude Code 配置文件以 Markdown 编写，我们利用其章节结构来识别这些文件中指定的规则类别，而非逐行分析。

表 1 展示了数据集中二级标题数量的分布。如表所示，文件的中位数为 7 个二级标题。但也有一份文件拥有 213 个标题。有趣的是，我们发现 36 份文件完全没有二级章节。经手动分析，我们确认这些文件直接在一级标题（# 标签）下描述实践和规则。因此，在这种情况下，我们改为分析一级标题下的内容。


![表 1](articles/a37/images/a37-009.png)


**表 1**：Claude.md 文件大小（以 ## 章节数衡量）

| | 最小值 | Q1 | 中位数 | Q3 | 最大值 |
|---|---|---|---|---|---|
| ## 章节数 | 0 | 4.0 | 7.0 | 10.0 | 213 |

按照上述程序，我们提取了 2,492 个章节标题。随后，其中一位作者对这些章节进行了手动分析，根据它们所指代的软件工程关注点和实践，将其分组为语义相关的类别。例如，以下章节被归入名为"测试"（Testing）的单一实践类别：Running Tests、Test Organization、Testing、Testing Approach、Testing Considerations、Testing Guidelines、Testing Patterns、Testing Purpose、Testing Requirements、Testing Strategy 和 Testing Structure。接下来，与另外两位作者举行会议，检查并确认了提出的分类。最终分类（包含原始章节标题、提出的分类以及相应 Claude.md 文件的链接）可在我们的复现包中获取（链接见文末）。

### 3.3 模式分析

我们使用 FP-Max 算法检测哪些关注点和实践会被同时提及 [3]。FP-Max 是 Apriori 算法 [1] 的变体，专注于发现最大频繁项集——即在数据集中频繁共同出现的最大独立项集。我们利用此算法检测在同一 Claude.md 文件中频繁共同描述的关注点和实践的独立组合，从而揭示可能的文件模式。

我们将每份 Claude.md 文件表示为一个事务——即它所包含的关注点和实践的元组（或集合）。然后将每个元组提供给 FP-Max 算法，以识别频繁共现的项。我们使用了 MLxtend 库⁶ 提供的 FP-Max 实现，配置最小支持度为 0.15。

> ⁶ https://rasbt.github.io/mlxtend/

---

## 4 最常见的关注点和实践（RQ1）

图 2 展示了代码智能体配置文件中定义的主要关注点和实践。如图所示，这些关注点和实践与 AI 智能体辅助生成的软件架构相关（出现在我们数据集的 238 份 Claude.md 文件中，占 72.6%），其次是通用开发指南（147 份，44.8%）、项目概述（128 份，39%）、测试指南（116 份，35.4%）和命令（109 份，33.2%）。其他反复出现的主题包括依赖管理（30.8%）、通用项目指南（25.6%）、集成与使用指南（各 59 份，18%）以及配置（各 57 份，17.4%）。下面详细说明这些常见关注点和实践，并提供可在其中定义的建议示例。


![图 2](articles/a37/images/a37-002.png)


**图 2**：智能体配置文件中涉及的关注点和实践

**软件架构**：这些章节主要定义代码智能体应遵循的软件架构。例如，图 3 展示了 evstack/ev-node 项目⁷ 中的架构指南示例。该指南定义了架构的主要包、关键接口和模块化设计原则（如每个组件在核心包中都有接口）。


![图 3](articles/a37/images/a37-003.png)


> ⁷ https://github.com/evstack/ev-node/blob/main/CLAUDE.md

```
## Code Architecture

### Core Package Structure
The project uses a zero-dependency core package pattern:
- **core/** - Contains only interfaces and types, no external dependencies
- **block/** - Block management, creation, validation, and synchronization
- **p2p/** - Networking layer built on libp2p
- **sequencing/** - Modular sequencer implementations
- **testapp/** - Reference implementation for testing

### Key Interfaces
- **Executor** (core/executor.go) - Handles state transitions
- **Sequencer** (core/sequencer.go) - Orders transactions
- **DA** (core/da.go) - Data availability layer abstraction

### Modular Design
- Each component has an interface in the core package
- Implementations are in separate packages
- Components are wired together via dependency injection
- Multiple go.mod files enable modular builds
```

**图 3**：架构指南（evstack/ev-node）

**开发指南**：此章节旨在指导 AI 智能体处理底层开发问题。图 4 展示了来自 PrefectHQ/marvin 项目⁸ 的示例，包括类型标注、依赖安装、代码导航等方面的规则。


![图 4](articles/a37/images/a37-004.png)


> ⁸ https://github.com/PrefectHQ/marvin/blob/main/CLAUDE.md

```
## Development Guidelines

### Type Hints
- Use `X | Y` instead of `Union[X, Y]`
- Use builtins like `list`, `dict` instead of `typing.List`, `typing.Dict`
- Use `T | None` instead of `Optional`

### Dependencies & Running
- Use `uv` for dependency management and script execution
- Install deps: `uv sync` or `uv sync --extra foo`
- Run scripts: `uv run some/script.py` or `uv run --with pandas script.py`
- Testing: `uv run pytest` or `uv run pytest -n3` for parallel

### Finding Things
- Use `rg` for searching, not grep
- Use `ls` and `tree` for navigation

### Linter Philosophy
- Empirically understand by running code
- Linter tells basic truths but may be orthogonal to goals
```

**图 4**：开发指南（PrefectHQ/marvin）

**命令**：此章节记录 Claude Code 在特定场景下可使用的命令。例如执行测试、格式化代码和类型检查。

**项目概述**：此章节通常用于为 Claude Code 提供关于系统的上下文信息，通过一般性描述帮助 AI 智能体理解目标和问题领域，从而生成更准确、更契合系统需求的代码。图 5 展示了一个示例，阐明了 React Native Testing Library (RNTL) 的目的和目标。


![图 5](articles/a37/images/a37-005.png)


```
## Project Overview

This is the **React Native Testing Library (RNTL)** - a comprehensive
testing solution for React Native applications that provides
React Native runtime simulation on top of `react-test-renderer`.
The library encourages better testing practices by focusing on
testing behavior rather than implementation details.
```

**图 5**：项目概述（callstack/react-native-testing-library）

**测试**：此章节定义测试关注点和实践。如图 6 示例所示，配置指定了智能体应创建的测试类型（单元测试、集成测试和 mock）以及测试命令。


![图 6](articles/a37/images/a37-006.png)


```
## Testing

**Test Structure:**
- Unit tests for core utilities
- Integration tests for dbt operations
- Mock data for warehouse connections

**Test Commands:**
```bash
jest                     # Run all tests
jest --watch            # Watch mode
jest src/dbt/models.test.ts # Specific test file
```
```

**图 6**：测试指南示例（lightdash/lightdash）

**小结**：结果凸显了在智能体配置文件中定义广泛关注点和实践的重要性，尤其是要指定智能体生成应用时应遵循的架构（在 72.6% 的 Claude.md 文件中发现）。

---

## 5 代码示例和链接的使用（RQ2）

表 2 展示了所分析的 Claude.md 文件中源代码示例和链接的出现情况。如表所示，代码示例占比最高的是开发指南类别（该类别中有 17.68% 包含代码示例）。


![表 2](articles/a37/images/a37-010.png)


**表 2**：代码示例和链接的使用情况

| 类别 | 代码示例 | 链接 |
|---|---|---|
| 架构 | 10.98% | 1.83% |
| 开发指南 | 17.68% | 0.61% |
| 测试 | 15.24% | 0.0% |
| 命令 | 15.55% | 0.3% |

图 7 提供了一个示例，包含演示如何使用 Supabase 配置自定义数据库表的代码片段。


![图 7](articles/a37/images/a37-007.png)


```
## Common Patterns

### Custom Table Configuration
```typescript
const vectorStore = new SupabaseVectorStore({
  supabaseUrl: process.env.SUPABASE_URL,
  supabaseKey: process.env.SUPABASE_KEY,
  table: "custom_table_name",
});
```
```

**图 7**：包含代码示例的配置文件（run-llama/LlamaIndexTS）

相反，链接最频繁出现在架构类别中，尽管仅占 1.83% 的文件。图 8 展示了一个包含指向设计模式和代码规范文档链接的示例。最后，我们还在文件中搜索了图表——特别是用 Mermaid⁹ 语法编写的 UML 图，但仅发现两例。


![图 8](articles/a37/images/a37-008.png)


> ⁹ https://mermaid.js.org

```
## Design patterns and Code conventions

Please see the dedicated "[Design patterns and Code conventions](design-patterns-and-conventions.md)" page.
```

**图 8**：包含项目页面链接的配置文件（grafana/mimir）

**小结**：在所分析的配置文件中，代码示例的存在不可忽视，尤其是在描述开发指南的章节中（17.68%）。

---

## 6 配置文件模式（RQ3）

表 3 展示了 FP-Max 算法检测到的最常见的 5 种 Claude.md 模式。这些模式包含两到三个关注点和实践的组合。最常见的一种包括架构、依赖和项目概述方面的实践，出现在 21.6% 的文件中；第五种模式出现在 17.7% 的文件中，包含架构和集成规则。架构是所有前 5 种模式中唯一共同出现的实践。开发指南和项目概述各出现两次。其余的——依赖、通用指南、测试和集成——各出现一次。


![表 3](articles/a37/images/a37-011.png)


**表 3**：最受欢迎的 5 种 Claude.md 模式

| 实践和关注点 | 文件占比 |
|---|---|
| 架构、依赖、项目概述 | 21.6% |
| *示例：仓库结构、关键依赖、项目概述* | |
| 架构、通用指南 | 20.1% |
| *示例：仓库结构、专用智能体使用指南* | |
| 架构、开发指南、项目概述 | 19.8% |
| *示例：包结构、组件开发指南、概述* | |
| 架构、开发指南、测试 | 18.9% |
| *示例：代码架构、开发工作流、测试* | |
| 架构、集成 | 17.7% |
| *示例：架构概述、外部集成* | |

**小结**：Claude.md 文件最常见的模式包括架构、依赖和项目概述方面的规则（21.6%）。此外，架构是所识别模式中的关键要素，出现在所有前 5 种模式中。

---

## 7 效度威胁

尽管这是一项初步研究，我们强调两个效度威胁。首先，Claude.md 文件中指定的关注点和实践的分类仅由一位作者完成，尽管另外两位作者进行了审查和确认。其次，AI 智能体领域高度动态，意味着我们的结果可能随着语言模型和基于智能体的工具的进步而演变。但我们认为这种变化不会太剧烈，因为当前结果反映的是经典的软件工程关注点和实践，如架构和测试。

---

## 8 相关工作

大型语言模型（LLM）正在改变软件工程实践。近期研究将这个新时代描述为"软件工程 3.0"（Software Engineering 3.0），其中 AI 在提升开发者的生产力和降低认知负担方面扮演关键角色 [4]。随着开发者日益依赖这类智能体执行软件工程任务 [6, 7, 13]，研究配置和协作的最佳实践变得至关重要。

该领域的研究主要集中在评估智能体解决软件问题的效能，使用 SWE-bench 等基准来衡量性能 [5]。例如，Agentless 方法提出了一个三步工作流，使用 LLM 解决 bug 和其他问题 [12]。其他研究调查了这些工具的实际使用及其对软件项目的影响。Tufano 等人 [9] 和 Watanabe 等人 [10] 调查了开发者如何使用基于 LLM 的聊天机器人（如 ChatGPT）执行各种软件工程任务。Silva 等人 [8] 分析了 ChatGPT 在 Java 项目中检测代码异味的有效性。Watanabe 等人 [11] 分析了 GitHub 上由 Claude Code 生成的 567 个 Pull Request，并强调了将项目特定规则纳入智能体指令的重要性。本文提出研究开发者为配置软件智能体而提供的指南，从而为开发者与 AI 智能体协作的需求提供了新的视角。

---

## 9 结论

本文分析了 328 份 Claude Code 配置文件，以理解开发者如何配置 AI 编码智能体。结果显示这些文件捕获了关键的软件工程实践，特别是与架构相关的关注点。作为未来工作，我们计划分析 Pull Request 中关于编码智能体配置的讨论；研究这些文件的演化和修改；以及实现一个推荐智能体配置文件最佳实践的工具。

**复现数据**：本研究的数据和结果可在以下地址获取：https://doi.org/10.5281/zenodo.17388127

---

## 致谢

本研究得到了 CNPq 和 FAPEMIG 的资助支持。

---

## 参考文献

[1] Rakesh Agrawal, Heikki Mannila, Ramakrishnan Srikant, Hannu Toivonen, and A. Inkeri Verkamo. 1996. Fast discovery of association rules. *Advances in Knowledge Discovery and Data Mining* 12, 1 (1996), 307–328.

[2] Hudson Borges and Marco Tulio Valente. 2018. What's in a GitHub Star? Understanding Repository Starring Practices in a Social Coding Platform. *Journal of Systems and Software* 146 (2018), 112–129.

[3] Gösta Grahne and Jianfei Zhu. 2003. Efficiently using prefix-trees in mining frequent itemsets. In *Workshop on Frequent Itemset Mining Implementations (FIMI)*, Vol. 90. 65.

[4] Ahmed E. Hassan, Gustavo A. Oliva, Dayi Lin, Boyuan Chen, Zhen Ming, and Jiang. 2024. Towards AI-Native Software Engineering (SE 3.0): A Vision and a Challenge Roadmap.

[5] Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik R. Narasimhan. 2024. SWE-bench: Can Language Models Resolve Real-world Github Issues?. In *12th International Conference on Learning Representations (ICLR)*.

[6] Stefano Lambiase, Gemma Catolino, Fabio Palomba, and Filomena Ferrucci. 2024. Motivations, Challenges, Best Practices, and Benefits for Bots and Conversational Agents in Software Engineering: A Multivocal Literature Review. *Comput. Surveys* 57, Article 93 (Dec. 2024), 37 pages.

[7] Arghavan Moradi Dakhel, Vahid Majdinasab, Amin Nikanjam, Foutse Khomh, Michel C. Desmarais, and Zhen Ming (Jack) Jiang. 2023. GitHub Copilot AI pair programmer: Asset or Liability? *Journal of Systems and Software* 203 (2023), 111734.

[8] Luciana Lourdes Silva, Janio Rosa Da Silva, Joao Eduardo Montandon, Marcus Andrade, and Marco Tulio Valente. 2024. Detecting Code Smells Using ChatGPT: Initial Insights. In *18th ACM/IEEE International Symposium on Empirical Software Engineering and Measurement (ESEM)*. 400–406.

[9] Rosalia Tufano, Antonio Mastropaolo, Federica Pepe, Ozren Dabic, Massimiliano Di Penta, and Gabriele Bavota. 2024. Unveiling ChatGPT's Usage in Open Source Projects: A Mining-based Study. In *21st International Conference on Mining Software Repositories (MSR)*. 571–583.

[10] Miku Watanabe, Yutaro Kashiwa, Bin Lin, Toshiki Hirao, Ken'Ichi Yamaguchi, and Hajimu Iida. 2024. On the Use of ChatGPT for Code Review: Do Developers Like Reviews By ChatGPT?. In *28th International Conference on Evaluation and Assessment in Software Engineering (EASE)*. 375–380.

[11] Miku Watanabe, Hao Li, Yutaro Kashiwa, Brittany Reid, Hajimu Iida, and Ahmed E. Hassan. 2025. On the Use of Agentic Coding: An Empirical Study of Pull Requests on GitHub.

[12] Chunqiu Steven Xia, Yinlin Deng, Soren Dunn, and Lingming Zhang. 2024. Agentless: Demystifying LLM-based Software Engineering Agents.

[13] John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, and Ofir Press. 2024. SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering.
