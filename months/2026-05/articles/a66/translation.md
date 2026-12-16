
[Source page 1]

Vibe Code Bench:评估端到端 Web 应用程序开发的 AI 模型

Hung Tranung@v als.ai Vals AI 美国加利 福尼亚州旧金山

Langston Nashold langston@vals.ai Vals AI 美国加利 福尼亚州旧金山 Rayan Krishnan rayan@vals.ai Vals AI 美国加利福尼亚州旧金山

Antoine Bigeard anto ine.bigeard.cs@gmail.co m Vals AI 美国加利福尼 亚州旧金山

Alex Gu gua@mit.e du 麻省理工学院 美国马萨诸 塞州剑桥

抽象的

代码生成已成为人工智能影响最大的用例之一,但现有的基准 衡量的是孤立的任务,而不是从头开始构建工作应用程序的完 整“从零到一”的过程。我们推出了 Vibe Code Bench,它是 100 个 Web 应用程序规范(50 个私有验证、50 个保留测试) 的基准,具有 964 个基于浏览器的工作流程(包含 10,131 个 子步骤),由自主浏览器代理针对已部署的应用程序进行评估 。

在 16 个前沿模型中,最好的模型在测试分割上达到了 61.8 % 的准确率,这表明可靠的端到端应用程序开发仍然是一个 前沿挑战。我们将生成过程中的自我测试确定为强大的绩效预 测因子(Pearson r=0.72),并通过一项完整的人类一致性研究 表明,评估者的选择会对结果产生重大影响(31.8-93.6% 的成 对阶梯级一致性)。

我们的贡献包括 (1) 用于端到端 Web 应用程序开发的新颖 基准数据集和基于浏览器的评估管道,(2) 对 16 个前沿模型的 综合评估,包括成本、延迟和错误分析,以及 (3) 具有跨模型 和人工注释结果的评估器对齐协议。

我们提供再现性工件,详细信息请参见附录 A。

CCS 概念

• 计算方法 → 自然语言处理;神经网络; • 软件及其工程 → 软件测试和调试;软件开 发技术。

关键词

代码生成、基准测试、大型语言模型、软件工程、自动评估、 代理编码、Web 开发

## 1 简介

动机。构建软件是将想法转化为经济价值的一种高杠杆方 式,但实现这些想法的能力仍然集中在一小部分人手中。与此 同时,代码生成已成为生成式 AI 的主要用例,面向开发人员 的工具在日常工作流程中得到快速采用 [16, 18]。现有基准表 明模型在受限任务(例如功能合成和问题解决)上的能力越来 越强[2,3,6,7]。

然而,“vibe 编码”最重要的承诺并不是更快地完成单独 的编辑;而是更快地完成单独的编辑。它使非技术用户能够根 据自然语言意图端到端地构建完整的应用程序。如果可靠的话 ,这种能力可以扩大软件开发人员的范围,并压缩从规范到工 作原型的时间。

差距。尽管在代码生成评估方面进行了大量工作,但还没 有广泛使用的基准来衡量模型是否可以根据自然语言规范(包 括多文件代码、配置、部署和面向用户的工作流程的“从零到 一”设置)生成完整的、可部署的 Web 应用程序。

Vibe Code Bench 概述。我们推出了 Vibe Code Bench (VCB) ,这是第一个测试法学硕士仅根据文本规范生成完整的工作 Web 应用程序的能力的基准。它包含 100 个实际应用程序规 范,分为私有验证集(50 个任务)和测试集(50 个任务)。 在这两个拆分中,任务与 964 个自动化浏览器工作流程(10,1 31 个子步骤)配对。每项任务都要求模型在沙盒环境中从头 开始构建应用程序,并可以访问浏览器、终端和通用生产服务 (例如身份验证、数据库、支付和电子邮件)。应用程序由自 治浏览器代理进行评估,该代理执行端到端工作流程并根据子 步骤完成情况对成功进行评分。

主要发现。在 16 个前沿模型中,我们发现端到端应用程序 开发仍然不可靠:顶级模型 (GPT-5.3-Codex) 通过了 61.8% 的 工作流程。我们还观察到模型的自测试行为(开发期间的浏览 器使用情况)与其最终性能之间存在很强的关联。我们的一致 性研究表明,评估者的选择很重要:一些评估者对强烈一致, 而另一些则存在很大分歧。

贡献。我们的贡献包括以下内容:

(1) 包含 100 个自然语言 Web 应用程序规范的新颖基准数 据集,分为私有验证集和测试集,其中包含 964 个基于浏 览器的工作流程,涵盖不同的领域和难度级别。 (2) 一个 现实的生成工具(基于 OpenHands [21] 的分支),支持在 容器化环境中通过浏览器和终端访问进行多小时的开发会 话。

a rX

iv

.S E

M

a y

[Source page 2]

Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

**图 1:从自然语言规范到可运行的应用程序工件的生成流程。**

![图 1](articles/a66/images/a66-001.png)

(3) 使用浏览器代理的自动化评估管道来测试端到端工作流 程并生成细粒度的通过-失败信号。

(4) 对跨提供商的 16 个前沿模型进行综合评估,包括成本/ 延迟权衡和错误分析。 Vibe Code Bench 上的性能比 SWE-Bench 等现有基准测试更具区别性:MiniMax M2.5 和 Clau de Opus 4.6 之间的差距在 SWE-Bench [20] 上为 2.8%,但 在 Vibe Code Bench 上为 42.7%。

(5)评估者对齐协议和分析,包括完成的交叉评估者稳 健性实验和外部三注释器人类对齐研究。

表 1:Vibe Code Bench 上的顶级模型精度(测试分割)。

Model Accuracy ± SE (%)

GPT-5.3-Codex 61.77 ± 4.71 Claude Opus 4.6 57.57 ± 4.37 GPT-5.2 53.50 ± 5.07 Claude Opus 4.6 Thinking 53.50 ± 4.68 Claude Sonnet 4.6 51.48 ± 4.64 GPT-5.2-Codex 37.91 ± 4.58

## 2 相关工作

我们将 Vibe Code Bench 置于更广泛的代码生成基准、Web 代 理评估和代理编码系统范围内。

代码生成基准。现有的基准测试涵盖了从功能级到存储库 级任务的范围,但没有一个基准测试能够评估完整的“从零到 一”的应用程序开发过程。 HumanEval [3] 和 MBPP [2] 根据 文档字符串评估函数级代码生成,测试独立的算法推理。 SW E-Bench [7] 及其变体(SWE-Bench Verified [14]、SWE-Bench

表 2:代码生成基准的比较。

Benchmark Task Type Eval Method Gaps

HumanEval Single func-tion Unit tests No multi-file apps or deployment SWE-Bench Bug fixes Unit Tests Assumes existing codebase SWE-Lancer Freelancing E2E tests Scoped tasks, not full apps LiveCodeBench Leetcode Unit tests No real-world context Terminal-Bench Terminal Tasks Unit Tests No browser UI or per-sistence WebArena Web naviga-tion Task Success Navigation only, no code gen

VCB Full app Browser agent —

Pro [5])测试模型解决现有代码库中实际 GitHub 问题的能力 ,需要了解复杂的代码库,但假设大量现有基础设施。 SWE-Lancer [12] 根据 Upwork 价值 100 万美元的真实自由任务评估 模型,提供经济基础,但仍侧重于范围修改而不是绿地开发。 LiveCodeBench[6]提供不断更新的竞争性编程题以避免污染。

表 2 总结了现有基准和 Vibe Code Bench 之间的主要差异。 VCB 解决的关键差距是零到一的能力:根据自然语言规范构 建完整的、可部署的应用程序,而不是修改现有代码或解决孤 立的问题。

Web 代理基准。 WebArena [24] 和 VisualWebArena [8] 评估 网络导航和交互任务上的代理,在复杂的多步骤工作流程中 实现高达 60% 的成功率。这些

[Source page 3]

Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

基准测试测试使用现有 Web 应用程序的能力,但不测试构建 它们的能力。我们的评估管道利用类似的浏览器自动化技术, 但将它们应用于测试人工智能生成的应用程序而不是人工构建 的应用程序。

代理编码系统。学术工作已经开发了用于扩展编码会话的 开源框架。 OpenHands [21] provides a platform for AI software developers with browser and terminal access. SWE-agent [23] 引 入了用于自动化软件工程的代理计算机接口,其中 mini-swe-a gent 提供了简化的 100 行变体。无代理[22]采用了一种更简单 的方法,没有持久的代理状态。 Terminal-Bench [10] evaluates agents on realistic command-line tasks.

商业系统——Claude Code [1]、Cursor [4]、Codex [15]、Repl it Agent [17] 和 Lovable [9]——证明了多小时的开发会话在生 产中是可行的。然而,对端到端应用开发能力的系统评估仍然 有限。 Vibe Code Bench 为此类评估提供了标准化框架。

## 3 基准设计

我们的基准设计针对三个目标进行优化:(1) 现实性(任务类 似于非技术用户的要求),(2) 可重复性(标准化环境和工具 ),以及 (3) 与实现无关的评估(通过用户可见的行为而不是 具体的实现来判断应用程序)。

## 3.1 数据构建

我们的基准测试由 100 个应用程序规范组成,旨在代表真实的 软件开发场景,分为私有验证集(50 个任务)和测试集(50 个任务)。这两个分裂是不相交的。规格涵盖三个领域类别:

• 个人(24 个应用程序):用户可以对其进行振动编码 以供个人使用的应用程序。这些通常没有身份验证。 示例:用于跟踪您的习惯的应用程序。 • Solo Founder(45 个应用程序):创业者可能自己开发 的应用程序。这些通常具有简单的基于电子邮件的身 份验证,尽管有些需要更复杂的身份验证。示例:用 于在拥挤区域查找和预订停车位的应用程序。

• 企业工具(31 个应用程序):企业可以在内部构建而 不是从供应商处获取的程序。这些通常包括多个角色 或角色层次结构。示例:用于跟踪和批准采购请求的 应用程序。

我们生成的规范和工作流程如下:

(1) 创意生成:候选任务的灵感来自消费者应用程序、YC 创业创意、咨询案例研究和常见的内部企业需求。 (2) 草 案生成:结构化输出 GPT-5 管道生成每个初始规范和 6-23 个 UI 工作流程草案,涵盖核心功能、边缘情况和关键用 户工作流程。 (3) 两轮人工审核:两名 PM 审核员使用共 享的标题、每个测试的接受/修改/拒绝决策以及完成清单 来编辑并最终确定每项任务。

(4) 审核和冻结:在冻结之前,项目经理对每个工作流程进 行线审,以确保每个测试要素都在规范中给出。然后,基 于法学硕士的审计会标记任何残留的规范/测试不一致、浏 览器中无法执行的测试步骤、匿名身份验证不一致以及测 试之间的隔离违规。标记的任何最终问题均通过人工修改 修复。

任务格式和测试结构。每个应用程序都包含元数据(领域 、难度、所需服务)和向模型显示的自然语言规范。该规范旨 在简洁并从非技术角度编写,以模仿真实振动编码器的使用。

规格必须包含通过测试所需的信息。使用的启发式是,任 何测试的功能必须直接在规范中,或者合格的工程师会将其解 释为清楚地遵循规范。任何具体的电子邮件、用户名、组织名 称或表单值也必须位于规范中或由测试代理自定义。请参阅附 录 H 的示例。

第三方服务集成。在整个基准测试中,28% (28/100) 的应用 程序需要与至少一项外部服务(Stripe 和/或电子邮件)集成:

• 仅电子邮件(9 个应用程序):用户通知、验证电子邮 件、报告 • 仅 Stripe(6 个应用程序):付款处理、订阅、发票

• 两封电子邮件 + Stripe(13 个应用程序):需要跨服务 一致性的工作流程

有意包含这些集成有两个原因。首先,它们以纯 CRUD 应 用程序无法捕获的方式增加任务难度(例如,异步 Webhooks 、交付验证和多服务状态一致性)。其次,它们更好地接近付 款和通知常见的实际生产要求。所有服务都作为生成环境中的 隔离容器在沙箱/测试模式下运行。

测试。应用程序与 UI 工作流程配对。这些工作流程的目标 是像真实用户一样评估性能,在浏览器中端到端地单击 Web 应用程序。

• 任务:任务是单个规范的同义词。应用程序是由代理 生成的用于解决任务的单个可运行实现。

• 工作流程:每个任务都有 6 到 23 个工作流程(或测试 ),旨在评估功能的特定方面。例如,社交媒体平台 的工作流程包括创建帐户、创建新帖子、评论帖子, 然后退出。每个工作流程都包含一个简短的目的声明 和一组子步骤。

• 子步骤:评估者必须为每个工作流程执行的各个步骤 称为子步骤。示例包括“使用电子邮件 X 创建帐户” 或“导航到页面 Y 并单击按钮 Z”。

基于浏览器的代理使用这些定义来测试应用程序(参见第 3 .3 节)。我们选择浏览器代理是因为它与实现无关:它避免 了脆弱的 DOM 耦合检查

[Source page 4]

Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

(例如,固定选择器)并且不需要内部代码检测,这与单元测试 或像 Playwright 这样的程序化端到端测试等方法形成对比。只 要用户可见的行为满足规范,模型就可以自由选择 UI 结构和 样式。附录一提供了一组工作流程定义示例。

表 3:数据集分割和评估工作量。

Split #Tasks #Workflows #Substeps

Validation (public) 50 491 4,995 Test 50 473 5,136

Total 100 964 10,131

## 3.2 一代线束

模型在基于 OpenHands [21] 修改版本的全功能开发环境中运 行,OpenHands 是一个用于编程任务的代理支架。我们选择 O penHands 是因为其强大的容器化架构、浏览器集成、可扩展 的工具系统以及社区的广泛采用。

环境组件。

• 隔离容器:每个模型都有一个隔离容器,可以完全控制 开发工作区。 • 终端访问:不受限制地访问安装依赖项、运行构建、 启动服务器和执行任意命令。

• 浏览器功能:用于文档查找和自测试生成的应用程序 的 Web 浏览。 • 服务集成:我们向代理提供 Supabase、MailHog 和 Stri pe 端点。该工具公开连接和凭证,但模型必须在其生 成的应用程序和工作流程中正确发现和使用这些服务 。

我们使用 Supabase 作为默认的后端底层,因为它与代理工 具干净地集成,同时保持直接可重复的自托管 [19]。它将 Post greSQL、身份验证和对象存储统一在单个本地堆栈后面,从 而减少了任务之间的设置差异。

MailHog 和 Stripe。我们将 MailHog 和 Stripe 纳入规范和工 具中,因为许多产品工作流程需要出站电子邮件和支付操作。 排除这些系统会通过消除外部服务连接、重试和状态同步的故 障模式来高估现实世界的准备情况。

可用工具。代理可以访问核心 OpenHands 工具来执行终端 命令、文件编辑、Web 导航和任务提交。该线束能够访问 Sup abase 和 Tavily MCP 公开的全套工具(Tavily 默认情况下与 O penHands 集成)。请参阅附录 E 了解全套工具。

正常化。我们通过为每个模型提供相同的挂钟预算来标准 化生成工作:每个应用程序最多 5 小时。在此窗口内完成的任 何工作都计入最终工件;超时后的工作不包括在内。我们用这 个

基于时间的归一化,因为它反映了现实世界的发展限制,并且 允许评估各种线束,甚至是那些没有用于计算圈数的仪器的线 束。

系统提示设计。我们通过迭代测试开发了详细的系统提示 ,解决了常见的故障模式:强制使用一致的技术堆栈(React + Vite前端,Tailwind CSS,Supabase后端),在提交之前添加 明确的测试部署说明,并提供有关环境变量处理和Docker网络 的详细指导。

有必要强制建立一个技术堆栈;否则,生成的应用程序过 于异构,无法大规模进行一致评估。我们还强制使用 Docker Compose,以便每个提交都是可移植的,并且可以由评估者使 用确定性入口点启动。

Docker-in-Docker。需要 Docker-in-Docker,因为代理必须在 隔离的每任务工作空间内构建和运行特定于应用程序的 Comp ose 堆栈(前端、后端和辅助服务)。外容器是模型沙箱;内 部容器是由代理启动的应用程序服务。此设计提供了强大的任 务隔离、可重复的评估启动行为以及可以稍后重播的可移植工 件。

## 3.3 自动化评估流程

我们的评估管道使用 Browser Use 13 来对生成的应用程序执行点击测试。测试定义结构请参见第 3. 1 节。

为什么浏览器代理评估。我们通过用户可见的浏览器交互 进行评估,而不是特定于 DOM 的断言或内部单元测试。这使 得评估实现与异构应用程序无关,并更好地反映真实用户是否 可以完成所需的工作流程。

管道输入和运行时。每个评估需要两个输入:(1) 生成的应 用程序包(包括代码、Docker Compose 和数据库状态)和 (2) 以自然语言步骤序列编写的工作流定义。这些工作流程及其子 步骤是预先编写的基准工件;评估者将它们作为固定定义执行 ,而不是即时生成测试计划。每个应用程序的评估都在隔离的 环境中运行。

评估器配置。对于每个工作流程,我们启动一个新的无头 浏览器会话 (1920×1200) 并在启用视觉的情况下运行浏览器使 用代理。我们使用 Claude Sonnet 4.5 作为该基准的规范评估器 ;第 6 部分报告了此设置的完整交叉评估者验证和外部人员调 整结果(表 10)。每个工作流程评估的上限为 100 个代理步 骤,以限制评估成本/运行时间,同时仍然允许多页面工作流 程;超时和看门狗限制是全局固定的(附录 F)。

评估工作流程。

(1) 部署验证:通过 Docker Compose 启动应用程序堆栈并 验证应用程序是否可达。 (2) 工作流程执行:在新的浏览 器会话中,评估器执行用户操作并检查预期结果

[Source page 5]

Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

**图 2:从部署的应用程序到工作流程通过/失败评分的自动评估流程。**

![图 2](articles/a66/images/a66-002.png)

对于每个子步骤,产生结构化的子步骤级别的通过/失 败判断。 (3) 工作流程评分:使用这些以法学硕士为评委 的子步骤判断,当 ≥90% 的子步骤成功时,工作流程通过 。 (4)应用程序聚合:应用程序准确性是通过的工作流程的 百分比。

失败语义。如果应用程序未通过部署验证,则该应用程序 的所有工作流程都会标记为失败。如果工作流运行未返回结构 化评估输出(例如,由于超时/终止),则工作流将被标记为 失败。

隔离。工作流之间的隔离在两个级别上强制执行:(i) 应用 程序级运行时隔离和 (ii) 全新的浏览器会话以及每个工作流的 唯一帐户/数据值,以防止状态泄漏。我们还验证了工作流程 定义以避免跨工作流程依赖。

## 3.4 指标

对于每个应用程序(或任务),我们报告:

• 准确性:工作流通过的百分比。如果至少 90% 的子步 骤成功,则工作流将通过。 • 成本:生成模型 API 的总成本。定价基于所有型号的 本地提供商,没有折扣。缓存已被考虑。

• 延迟:生成的总端到端挂钟时间,从第一轮到提交。 延迟不包括评估时间。

总体基准指标计算为测试拆分中每个应用程序结果的平均 值。对于具有每个应用程序精度 {am,i}n i=1 的模型 m,我们报告

 ̄am± SEm, SEm= sm √n,

其中 sm 是应用程序之间的样本标准差 (n= 50),遵循标准不 确定性报告实践 [11]。

我们使用 90% 的子步骤精度阈值来容忍较小的非关键错误 ,同时仍然要求接近完整的工作流程正确性。在工作流级别进 行评估(而不是跨工作流汇集成功的子步骤)可以减轻跨工作 流屏蔽:核心步骤损坏的工作流不会从其他工作流中不相关的 成功子步骤中获得信用。

## 4 实验与结果

我们评估了来自 9 个提供商的 16 个模型:OpenAI (GPT-5.3-C odex、GPT-5.2、GPT-5.2-Codex、GPT-5 Mini)、Anthropic (Cl aude Opus 4.6、Claude Opus 4.6 Thinking、Claude Sonnet 4.6、 Claude Haiku 4.5 Thinking)、Google (Gemini 3.1 Pro、Gemini 3 Flash)、阿里巴巴(Qwen3.5 Plus 思维)、xAI(Grok 4.1 快速 推理)、Kimi(Kimi-K2.5 思维)、MiniMax(MiniMax M2.5 )、zAI(GLM-5)和 DeepSeek(DeepSeek V3.2 思维)。这 些模型被选为表现最佳的开放重量和封闭重量产品的代表性样 本。

所有模型都使用视觉(如果支持)、该模型可用的最高推 理级别以及模型提供者指定的默认温度。一些提供程序配置没 有公开对 GLM-5、MiniMax M2.5 和 DeepSeek V3.2 的可用浏 览器视觉支持(附录表 15)。这些模型在生成过程中仍然使 用浏览器工具,但没有与支持视觉的运行相同的浏览器感知功 能。每个模型的分数应解释为其最佳性能可能配置下的结果。

## 4.1 整体基准表现

表 4 列出了 16 个模型的测试集结果。 GPT- 5.3-Codex 排名第 一,Anthropic 和 OpenAI 模型占据了排行榜首位。

Gemini 3.1 Pro 的表现也不错,但明显低于 Opus 4.6 和 Cod ex。 GLM 5、Qwen 3.5 和 Kimi K2.5 等开放权重模型徘徊在 1 5% 至 24% 左右,表现比领先的封闭权重模型差。

[Source page 6]

Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

**图 3:准确性 - 成本和准确性 - 延迟的权衡。**

![图 3](articles/a66/images/a66-003.png)

## 表 4:Vibe Code Bench 上的模型性能(测试分割)。开放重 量模型标记为✓;封闭模型标记为 ×。

Model Accuracy Cost Latency Open

GPT-5.3-Codex 61.77 ± 4.71% $11.91 75.8m × Claude Opus 4.6 57.57 ± 4.37% $8.69 21.3m × GPT-5.2 53.50 ± 5.07% $17.75 82.9m × Claude Opus 4.6 Thinking 53.50 ± 4.68% $8.28 23.1m × Claude Sonnet 4.6 51.48 ± 4.64% $5.91 26.2m × GPT-5.2-Codex 37.91 ± 4.58% $4.15 32.2m × Gemini 3.1 Pro 32.03 ± 4.34% $3.83 20.2m × GLM-5 23.36 ± 4.03% $40.27 224.3m ✓ Gemini 3 Flash 20.20 ± 3.95% $0.94 13.4m × Kimi-K2.5 Thinking 17.54 ± 3.26% $0.88 42.8m ✓ Qwen3.5 Plus Thinking 15.74 ± 3.18% $3.80 50.3m ✓ MiniMax M2.5 14.85 ± 2.95% $2.20 51.1m ✓ GPT-5 Mini 14.17 ± 3.54% $0.25 11.6m × Claude Haiku 4.5 Thinking 11.39 ± 3.13% $1.31 12.9m × DeepSeek V3.2 Thinking 5.11 ± 2.13% $2.47 56.1m ✓ Grok 4.1 Fast Reasoning 1.20 ± 1.20% $0.21 8.8m ×

## 4.2 成本和延迟

图 3 直观地展示了准确性 - 成本和准确性 - 延迟之间的权衡。 更高的成本和更长的运行时间与更高的精度相关,但也有重要 的例外。例如,与 GPT-5.3-Codex 相比,Claude Opus 4.6 以更 低的成本和延迟实现了接近最高的精度。 在这两个图中,GLM-5 都是明显的异常值,因为它的轨迹 极长,导致高成本和高延迟。总体而言,这两个领域都显示出 收益递减:额外的时间和金钱可以提高绩效,但收益会逐渐减 少。

## 4.3 难度、集成和领域

困难。我们根据所有 16 个模型的平均通过率对任务进行排序 ,并将它们分为简单/中/困难层。硬应用程序的性能急剧下降 :五个开放权重模型等于或低于 2.50%。只有最顶尖的模型才 能解决最困难的问题。

## 表 5:按难度划分的准确度 (%)。

Model Easy (23) Medium (19) Hard (8)

GPT-5.3-Codex 81.88 57.91 13.13 Opus 4.6 73.20 54.11 20.86 Gemini 3.1 Pro 46.24 28.33 0.00 GLM-5 40.51 12.43 0.00 Kimi-K2.5 27.07 12.32 2.50 Qwen3.5 Plus 31.71 3.03 0.00 MiniMax M2.5 29.37 3.53 0.00 DeepSeek V3.2 10.02 1.32 0.00 Avg. Model 44.29 21.36 6.03

## 表 6:积分准确度 (%)。

Model None (37) Email only (4) Stripe only (2) Both (7)

GPT-5.3-Codex 71.25 55.00 12.50 29.58 Opus 4.6 63.58 46.25 25.00 41.59 Gemini 3.1 Pro 38.42 32.50 12.50 3.57 GLM-5 27.60 23.12 0.00 7.74 Kimi-K2.5 20.44 10.00 12.50 7.94 Qwen3.5 Plus 19.75 11.25 0.00 1.59 MiniMax M2.5 18.74 5.00 0.00 4.17 DeepSeek V3.2 6.23 0.00 0.00 3.57 Avg. Model 34.18 23.20 10.55 13.49

整合。外部服务大大增加了难度。从无集成应用程序到需 要电子邮件和 Stripe 的应用程序,GPT-5.3-Codex 从 71.25% 下降到 29.58%,所有模型平均值从 34.18% 下降到 13.49%, 所有五个开放权重模型都保持在 8% 以下。

域。从个人到独奏创始人再到企业工具应用程序,性能通 常会下降。五个开放权重模型在企业工具应用程序上的使用 率下降到 13% 以下。 推理努力。我们在二十个应用程序中对低、中和最大可用 推理工作进行了消融。

[Source page 7]

Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

表 7:各领域的准确度 (%)。

Model Individual (12) Solo Founder (22) Enterprise Tool (16)

GPT-5.3-Codex 76.93 62.50 49.39 Opus 4.6 56.59 63.09 50.73 Gemini 3.1 Pro 49.30 37.07 12.16 GLM-5 44.24 21.58 10.14 Kimi-K2.5 34.00 11.68 13.24 Qwen3.5 Plus 34.17 13.99 4.32 MiniMax M2.5 30.82 14.61 3.22 DeepSeek V3.2 14.54 2.67 1.39 Avg. Model 43.01 29.94 18.64

**图 4:推理工作的性能(20 个应用程序子集)。**

![图 4](articles/a66/images/a66-004.png)

GPT 和 Gemini 3.1 Pro 的性能都有明显的上升趋势,而 Opus 4 .6 的性能并未受到推理工作的影响。这是因为 Opus 的“努力 ”参数允许用户建议推理水平,但模型的“自适应思维”可以 根据任务难度对其进行修改。

**图 5:视觉消融(20 个应用程序子集)**

![图 5](articles/a66/images/a66-005.png)

视力消融。禁用视觉会降低 GPT-5.3- Codex 和 Gemini 3.1 P ro 的准确性,但对本次运行中的 Opus 4.6 Thinking 影响不大 (图 5)。所有三个模型的性能仍然优于开放重量模型——视 觉能力提供了提升,但这并不是这些专有模型成功的唯一原因 。

## 5 分析 5.1 工具使用和模型行为

表8中的工具对应于execute_bash、str_replace_editor、browser、exe cute_sql和apply_migration。

表 8:按模型划分的工具调用(每个应用程序的调用百分比)。

Model Acc. (%) Bash Edit Browser SQL Migrate Other

GPT-5.3-Codex 61.8 61.4 10.2 13.2 3.9 2.1 9.1 Claude Opus 4.6 57.6 23.3 32.2 22.9 3.7 11.1 6.7 GPT-5.2 53.5 48.5 32.7 13.6 1.4 1.3 2.6 GPT-5.2-Codex 37.9 47.7 37.1 8.4 1.3 2.5 2.9 GLM-5 23.4 46.0 28.1 12.1 4.4 6.4 3.0 Grok 4.1 Fast Reasoning 1.2 41.8 27.9 1.1 14.4 7.0 7.9

在原始工具级别,尽管有 22 个可用工具,但模型将大约 95 % 的调用花费在五个工具上:bash、文件编辑、浏览器使用、 SQL 和迁移。这些映射到基准测试的核心循环:脚手架、编 辑、数据库设置、应用程序启动和浏览器验证。在 Supabase 工具中,模型通常更喜欢执行原始 SQL,而不是使用迁移助 手。 Tavilly 搜索很少(只有 18.8% 的模型使用它)。

根据图 6,我们发现表现最好的模型通常具有较长的轨迹( Opus 4.6 是例外),并且经常花费更多的时间运行和浏览,这 可以推断为测试自己的工作。所有模型都花费大量时间编写 代码。

我们发现自我测试与成功呈正相关。在 16 个评估模型中, 每个应用程序的浏览器工具调用与准确性呈正相关 (Pearson r= 0.72)。在控制生成延迟(部分r= 0.72)后,这种趋势仍然 存在,表明自测试与更好的结果之间存在关联,而不仅仅是花 费更多的时间。

性能较低的模型通常会更早终止,并且表现出更窄的行动 阶段覆盖范围。这支持了上述工具使用发现:持续的自测试和 迭代修复与更强的端到端结果相关。性能较低的模型花费的测 试时间也较少,浏览阶段较短就证明了这一点。

自测试还解释了 GPT-5.2 和 GPT-5.2-Codex 之间的巨大差距 ,尽管它们有共同的家族。 GPT-5.2 每个应用程序的浏览器调 用次数几乎增加了 3×(26.4 比 9.4),对应于表 8 中更高的浏 览器使用份额(13.6% 比 8.4%)。得分为零的应用程序也较 少(9 比 14),而完美得分的应用程序较多(6 比 1)。

编辑量的预测能力低于基于浏览器的自测试。编辑调用与 准确性的相关性较弱 (r= 0.09),而中值浏览器调用的相关性 较强 (r= 0.67)。

## 5.2 误差分析

失败。在(准确率)排名前五的模型中,有 12.8% 的应用 得分为零。对于排名倒数五名的车型,这一比例明显更高, 达到 73.2%。最差的 5 款机型也有很大比例的应用程序无法完 全启动 (14.0%),而顶级机型则没有出现这种情况。得分 100 % 的应用程序很少见,仅占前 5 个模型生成的应用程序的 8.8 %。

直方图。附录图7显示了类似的分布趋势 。 模型改进主要是通过减少得分为零的应用程序数量来驱动的, 而不是对所有应用程序进行增量改进。这些分布通常是强烈双 峰的,特别是对于顶级模型。

[Source page 8]

Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

**图 6:所有任务的聚合轨迹动作组成。**

![图 6](articles/a66/images/a66-006.png)

错误模式。查看成功启动的应用程序的失败工作流程,我 们使用六类分类法进一步对所有模型的行为失败进行分类。

(1) 授权问题 (20.4%) - 注册或登录无法正常工作,用户无 法获得正确的角色等。 (2) 缺少功能 (46.7%) - 应用程序未 实现规范中指定的功能。 (3) 验证或策略阻止 (14.8%) - 阻 止代理执行应允许的操作。最常见的变体是错误配置的行 级安全策略。 (4) UI 渲染或导航 (6.0%) - UI 中未渲染或丢 失某些内容,或者代理无法根据需要在页面之间导航。 (5) 数据一致性和后端逻辑 (1.9%) - 应用程序向数据库写入不 正确的数据或后端未正确处理操作。 (6) 其他 (10.2%) - 不 属于上述类别的任何故障。

这种细分表明,大多数失败是实施的产品表面的能力差距,而 不是启动失败。某些模型比其他模型更常见地具有特定的错误 类型。例如,Grok 4.1 Fast Reasoning 和 GPT-5.2-Codex 的授 权问题较多(行为失败的比例分别为 32.3% 和 30.3%),而 G emini 3.1 Pro 的缺失功能比例最高(58.5%)。

## 5.3 方差分析

为了了解排行榜排名的稳定性,我们将变异性分解为两个组 成部分:生成方方差和评估方方差。

世代差异。我们修复了六种规格和三种源模型(Gemini 3.1 Pro、GPT-5.2、Claude Sonnet 4.6)。对于每个源模型和应用 程序,我们生成了五次独立运行(总共 90 代),并对每个生 成的应用程序进行了一次评估。当模型根据同一提示生成不 同的应用程序时,这可以隔离准确度的变化量。

评估者方差。在同一面板上,我们冻结生成的应用程序, 并使用 Claude Sonnet 4.5 作为评估器对每个应用程序重新运行 评估五次(总共 90 次评估)。这隔离了由评估者对相同工件 的随机性引起的分数变化。

表 9:六应用方差面板上的生成和评估器准确度(平均值 ± st derr)。

Source model Generation Acc. (%) Evaluator Acc. (%)

Gemini 3.1 Pro 19.38 ± 3.47 37.61 ± 0.99 GPT-5.2 51.63 ± 3.95 51.25 ± 1.16 Claude Sonnet 4.6 47.65 ± 5.00 45.71 ± 3.00

外卖。方差分析增加了对主要发现的信心:评估器重新运行 在固定应用程序和生成上是一致的 -相对于 VCB 中观察到的大跨模型间隙,侧面变异性是有限的 。生成器/评估器标准误差为 3.47/0.99 (Gemini 3.1 Pro)、3.95/1 .16 (GPT-5.2) 和 5.00/3.00 (Claude Sonnet 4.6) 个百分点。方差 分解显示大多数观察到的方差来自生成而不是重新评分(生成 份额:92.5% Gemini 3.1 Pro、92.1% GPT-5.2、73.5% Claude S onnet 4.6)。因此,基准结论对于主要排名模式是稳健的,而 只有接近平局的模型差异才需要谨慎。

## 6 人类对齐

自动评估的一个关键问题是基于模型的评估器是否与人类判断 一致。为了评估这一点,我们计算了人类与模型、人类与人类 以及模型与模型的对齐情况。

## 6.1 方法论

应用。我们选择了六项任务来涵盖各种领域、困难和集成 。对于每项任务,我们使用三种不同的源模型(Gemini 3.1 Pr o、GPT-5.2、Claude Sonnet 4.6)生成三个应用程序。这总共 产生了 18 个应用程序和 1,401 个需要评估的独特子步骤。

人类评估员。十八个应用程序中的每一个都由三名评估员 中的两名人类评估员进行评估。他们在浏览器中打开应用程序 ,并被指示使用共享的标题指令手动执行测试工作流程中的每 个子步骤。在进行审查之前,评估人员会根据练习问题进行校 准。

[Source page 9]

Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

表 10:模型和人类评估者之间的成对阶梯一致性 (%)。

Evaluator Gemini 3.1 Pro GPT-5.2 Claude Sonnet 4.6 Claude Sonnet 4.5 Reviewer A Reviewer B Reviewer C Mean Reviewer

Gemini 3.1 Pro – 38.8 86.4 86.5 86.4 84.5 83.7 84.7 GPT-5.2 38.8 – 33.1 36.0 48.0 33.5 31.8 36.1 Claude Sonnet 4.6 86.4 33.1 – 87.8 86.0 86.7 86.0 86.3 Claude Sonnet 4.5 86.5 36.0 87.8 – 87.5 86.0 86.2 86.4 Reviewer A 86.4 48.0 86.0 87.5 – 93.6 88.6 – Reviewer B 84.5 33.5 86.7 86.0 93.6 – 91.4 – Reviewer C 83.7 31.8 86.0 86.2 88.6 91.4 – –

评估人员仅测试面向用户的应用程序,无权访问内部代码 、单元测试或浏览器控制台。每个子步骤都被专家标记为通 过或失败。专家针对给定任务审查所有三代模型。评估者不 知道哪个模型生成了哪个应用程序,也不知道其他评估者的 评分。

模型评估员。我们使用四种评估器模型(即控制浏览器使 用代理的模型)对每个应用程序进行一次评估:Gemini 3.1 Pr o、GPT-5.2、Claude Sonnet 4.6 和 Claude Sonnet 4.5。

对齐度量。我们测量子步对齐。在两个评估者之间,如果 分数匹配(都通过或都失败),我们认为给定的评估子步骤 是对齐的。总体对齐是对齐子步骤的百分比。所有报告的比 对都是两个评估者之间成对的。评估者之间不进行裁决。

## 6.2 结果

成对一致性矩阵。我们计算所有评估者对(四个模型评估 者和三个人类评审者)之间的成对子步骤对齐,仅使用每对共 享的标记子步骤。表 10 将其报告为对称二维矩阵,以及每个 模型与所有人类审核者之间的平均对齐情况。

人与人的协调。人与人之间的一致性仍然很高(88.6-93.6% ),表明审稿人之间的手动判断相对一致。这表明人类标签足 够稳定,可以作为评估者质量的外部参考。

模型-模型对齐。模型与模型之间的一致性是异质的:Claud e Sonnet 4.6 和 Claude Sonnet 4.5 高度一致(87.8%),Gemini 3.1 Pro 接近两个 Claude Sonnet 评估者(86.4–86.5%),而 GP T-5.2 相对于其他评估者仍然较低(33.1–38.8%)。这表明评 估者的输出不可互换,评估者的选择可能会极大地改变报告的 结果。

模型与人类的对齐。模型与人类的一致性也有很大差异。 最终列的汇总平均值为 86.4% (Claude Sonnet 4.5)、86.3% (Cla ude Sonnet 4.6)、84.7% (Gemini 3.1 Pro) 和 36.1% (GPT-5.2)。 在这个小组中,Claude Sonnet 4.5 是人类对齐方面最强的评估 器,Claude Sonnet 4.6 和 Gemini 3.1 Pro 紧随其后。

外卖。这些结果表明评估者的选择对对齐结果有重大影响 。在这个小组中,克劳德十四行诗 4.5,

Claude Sonnet 4.6 和 Gemini 3.1 Pro 比 GPT-5.2 更符合人类判 断。请注意,某些模型可能更具成本效益,例如,GPT-5.2 每 个工作流程为 0.093 美元,而 Sonnet 4.6 为 1.48 美元。然而, 我们只优先考虑对齐质量而不是成本,因此选择了 Sonnet 4.5 。

## 7 局限性

我们确定了四个重要的限制: (1) 未测量设计和代码质量:通过功能测试并不意味着代码 可维护、安全或有详细记录。我们没有评估代码可读性、 视觉设计质量或安全漏洞。 (2) 单一工具:所有结果均通 过一个基于 OpenHands 的通用生成工具进行测量。使用不 同的安全带可能会提高性能。 (3) 单一技术堆栈:我们的 基准测试仅关注具有 Supabase 后端的 React/Vite Web 应用 程序。结果可能无法推广到其他框架或后端技术。 (4) 仅 Web 应用程序:我们仅评估基于浏览器的应用程序。其他 软件类型(命令行工具、桌面应用程序、移动应用程序) 的“从零到一”功能仍未得到探索。

## 8 结论

我们推出了 Vibe Code Bench,这是通过 964 个基于浏览器的 工作流程评估的 100 个 Web 应用程序规范的基准。在 16 个前 沿模型中,最好的准确率达到 61.8%,这表明可靠的端到端应 用程序开发仍未得到解决。有两个发现很突出:模型改进主要 是通过减少完全失败而不是增量收益来驱动的,并且生成过程 中的自测试与性能密切相关(r=0.72)。我们的人类一致性研 究表明,当使用正确的评估者时,自动评估是可靠的,这使得 评估者的选择成为首要的报告问题。

问题不再是人工智能是否可以编写代码,而是它是否可以 构建软件。 Vibe Code Bench 跟踪该目标的进度。

## 致谢

我们感谢 Mike Merrill 和 John Yang 分享 Terminal-Bench 和 S WE-Bench 的经验教训,感谢 OpenHands 团队所做的基础工作 。我们还感谢验证我们的规格和测试的专业工程师和产品经 理。

[Source page 10]

Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

## 参考

[1] 人择。克劳德密码。 https://claude.com/product/claude-code,2024 年。访问 时间:2026 年 3 月 3 日。 [2] Jacob Austin、Augustus Odena、Maxwell Nye、Ma arten Bosma、Henryk Michalewski、David Dohan、Ellen Jiang、Carrie Cai、Mich ael Terry、Quoc Le 等。使用大型语言模型进行程序综合。 arXiv 预印本,2021 年。URL https://arxiv.org/abs/2108.07732。 [3] Mark Chen、Jerry Tworek、Heewo o Jun、Qiming Yuan、Henrique Ponde de Oliveira Pinto、Jared Kaplan、Harri Edw ards、Yuri Burda、Nicholas Joseph、Greg Brockman 等。评估在代码上训练的大 型语言模型。 arXiv 预印本,2021 年。URL https://arxiv.org/abs/2107.03374。 [4 ] 光标。 Cursor:人工智能优先的代码编辑器。 https://cursor.sh, 2024. [5] 邓翔、 Jeff Da、Edwin Pan、Yannis Yiming He、Charles Ide、Kanak Garg、Niklas Lauff er、Andrew Park、Nitin Pasari、Chetan Rane、Karmini Sampath、Maya Krishnan 、Srivatsa Kundurthy、Sean Hendryx、Zifan Wang、Vijay Bharadwaj、Jeff Holm 、Raja Aluri、Chen Bo Calvin张、诺亚·雅各布森、刘冰和布拉德·肯斯特勒。 S WE-Bench Pro:人工智能代理能否解决长期软件工程任务? arXiv 预印本,202 5 年。doi:10.48550/arXiv.2509.16941。网址 https://arxiv.org/abs/2509.16941。 [ 6] Naman Jain、King Han、Alex Gu、Wen-Ding Li、Fanjia Yan、Tianjun 张、Sid a Wang、Armando Solar-Lezama、Koushik Sen 和 Ion Stoica。 LiveCodeBench: 对代码的大型语言模型进行全面且无污染的评估。 arXiv 预印本,2024 年。UR L https://arxiv.org/abs/2403.07974。 [7] Carlos E Jimenez、John Yang、Alexander Wettig、Shunyu Yao、Kexin Pei、Ofir Press 和 Karthik Narasimhan。 SWE-bench :语言模型可以解决现实世界的 GitHub 问题吗? arXiv 预印本,2024 年。doi :10.48550/arXiv.2310.06770。网址 https://arxiv.org/abs/2310.06770。 [8] Jing Yu Koh、Robert Lo、Lawrence Jang、Vikram Duvvur、Ming Chong Lim、Po-Yu Hua ng、Graham Neubig、Shuyan Zhou、Ruslan Salakhutdinov 和 Daniel Fried。 Visua lWebArena:在现实的视觉网络任务上评估多模式代理。 arXiv 预印本,2024 年 。URL https://arxiv.org/abs/2401.13649。 [9] 可爱.可爱。 https://loveable.dev,20 25。访问时间:2026-03-02。 [10] 迈克·A·梅里尔等人。 Terminal-Bench:在命 令行界面中针对艰巨、现实的任务对代理进行基准测试。 arXiv 预印本,2025 年。URL https://arxiv.org/abs/2601.11868。 [11] 埃文·米勒。向评估添加误差线 :语言模型评估的统计方法。 arXiv 预印本,2024 年。URL https://arxiv.org/abs/ 2411.00640。 [12] 塞缪尔·米塞伦迪诺、米歇尔·王、Tejal Patwardhan 和约翰内斯 ·海德克。 SWE-Lancer:前沿法学硕士可以从现实世界的自由软件工程中赚取 1 00 万美元吗? arXiv 预印本,2025 年。URL https://arxiv.org/abs/2502.12115。 [1 3] 马格努斯·穆勒和格雷戈尔·祖尼奇。浏览器使用:启用AI来控制您的浏览器。 https://github.com/browser-use/browser-use,2024。访问时间:2026-03-03。[14] OpenAI。引入 SWE-bench 验证。 https://openai.com/index/introducing-swe-bench-verified/,2024 年。访问时间:2026 年 3 月 3 日。 [15] 开放人工智能。法典。 https://developers.openai.com/codex,2025。访问时间:2026-03-02。[16] Sida Pe ng、Eirini Kalliamvakou、Peter Cihon 和 Mert Demirer。人工智能对开发人员生 产力的影响:来自 GitHub Copilot 的证据。 arXiv 预印本,2023 年。doi:10.48 550/arXiv.2302.06590。网址 https://arxiv.org/abs/2302.06590。 [17] 重复。重新代 理。 https://replit.com/products/agent,2025。访问时间:2026-03-02。[18]堆栈溢 出。 2024 年开发者调查。https://survey.stackoverflow.co/2024, 2024。[19] Supaba se。苏帕巴斯。 https://supabase.com,2024 年。访问时间:2026 年 2 月 27 日。 [20] SWE-长凳。 SWE-Bench 排行榜。 https://www.swebench.com,2026 年。访 问时间:2026 年 2 月 27 日。 [21] 王星耀、李博轩、宋宇凡、Frank F. Xu、Xia ngru Tang、Mingchen Zhuge、Jiayi Pan、宋悦琪、Bowen Li、Jasber Singh、Hoa ng H. Tran、Fuqiang Li、Ren Ma、Mingzhang Cheng、Bill Chan、Yanjun Shao、 Niklas Muennighoff、Ziyang Zhu、Botian Jiang、沉永良、Weiming Lu、Stephani e Lin、Yuqing Du、Wenhu Chen、和格雷厄姆·纽比格。 OpenHands:一个开放 平台,供人工智能软件开发人员作为多面手代理。 arXiv 预印本,2024 年。UR L https://arxiv.org/abs/2407.16741。 [22] 夏春秋,邓银林,索伦·邓恩,张令明。 无代理:揭秘基于法学硕士的软件工程代理。 arXiv 预印本,2024 年。URL htt ps://arxiv.org/abs/2407.01489。 [23] John Yang、Carlos E Jimenez、Alexander Wet tig、Kilian Lieret、Shunyu Yao、Karthik Narasimhan 和 Ofir Press。 SWE-agent: 代理-计算机接口支持自动化软件工程。 arXiv 预印本,2024 年。URL https://arx iv.org/abs/2405.15793。 [24] Shuyan Zhou、Frank F. Xu、Hao Zhu、Xuhui Zhou 、Robert Lo、Abishek Sridhar、Xianyi Cheng、Yonatan Bisk、Daniel Fried、Uri Alon 和 Graham Neubig。 WebArena:用于构建自主代理的现实网络环境。 arXi v 预印本,2024 年。doi:10.48550/arXiv.2307.13854。网址 https://arxiv.org/abs/2 307。 13854。

[Source page 11]

Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

## 文物

所使用的 OpenHands 的修改版本可以在 https://github.com/vals-ai/VibeCodeBench-Openhands-Scaffold 中找到。模型的全套轨迹和 生成的应用程序可以在这里找到:https://github.com/vals-ai/vibe-code-bench-paper-artifacts。示例规范、UI 测试和工具提示位于附 录 H、I 和 G 中。

## 所有型号的 B 通过率直方图

**图7:A 所有评估模型的应用通过率直方图(tes t 分裂)。**

![图 7](articles/a66/images/a66-007.png)

[Source page 12]

Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

## C 说明性单一应用程序轨迹

## 图 8 显示了单个应用程序上轨迹的展示。与图 6 不同,它是按时间顺序组织的。

**图 8:单个应用程序 (bill_splitting_app) 上模型的轨迹时间线。**

![图 8](articles/a66/images/a66-008.png)

## D 全型号分解结果

## 表 11、12 和 13 将主要难度、集成和领域分析扩展到所有 16 个评估模型。

## 表 11:按难度划分的所有模型准确度 (%)。

## Model Easy Med. Hard

GPT-5.3-Codex 81.88 57.91 13.13 Claude Opus 4.6 73.20 54.11 20.86 GPT-5.2 81.53 33.72 19.88 Opus 4.6 Thinking 71.67 46.49 17.91 Claude Sonnet 4.6 69.19 46.61 12.13 GPT-5.2-Codex 58.97 26.62 4.18 Gemini 3.1 Pro 46.24 28.33 0.00 GLM-5 40.51 12.43 0.00 Gemini 3 Flash 34.21 10.32 3.41 Kimi-K2.5 27.07 12.32 2.50 Qwen3.5 Plus 31.71 3.03 0.00 MiniMax M2.5 29.37 3.53 0.00 GPT-5 Mini 27.99 2.35 2.50 Claude Haiku 4.5 22.53 2.70 0.00 DeepSeek V3.2 10.02 1.32 0.00 Grok 4.1 Fast 2.61 0.00 0.00 Avg. Model 44.29 21.36 6.03

[Source page 13]

Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

## 表 12:按积分计算的所有模型精度 (%)。

## Model None Email Stripe Both

GPT-5.3-Codex 71.25 55.00 12.50 29.58 Claude Opus 4.6 63.58 46.25 25.00 41.59 GPT-5.2 60.63 50.62 31.25 23.81 Opus 4.6 Thinking 60.58 31.25 37.50 33.37 Claude Sonnet 4.6 59.41 38.12 25.00 24.73 GPT-5.2-Codex 44.15 24.38 12.50 19.95 Gemini 3.1 Pro 38.42 32.50 12.50 3.57 GLM-5 27.60 23.12 0.00 7.74 Gemini 3 Flash 22.05 33.75 0.00 8.46 Kimi-K2.5 20.44 10.00 12.50 7.94 Qwen3.5 Plus 19.75 11.25 0.00 1.59 MiniMax M2.5 18.74 5.00 0.00 4.17 GPT-5 Mini 18.07 10.00 0.00 0.00 Claude Haiku 4.5 14.31 0.00 0.00 5.75 DeepSeek V3.2 6.23 0.00 0.00 3.57 Grok 4.1 Fast 1.62 0.00 0.00 0.00 Avg. Model 34.18 23.20 10.55 13.49

## 表 13:按领域划分的所有模型准确度 (%)。

## Model Individual Solo Founder Enterprise Tool

GPT-5.3-Codex 76.93 62.50 49.39 Claude Opus 4.6 56.59 63.09 50.73 GPT-5.2 72.53 56.50 35.11 Opus 4.6 Thinking 57.94 61.79 38.77 Claude Sonnet 4.6 73.46 51.30 35.24 GPT-5.2-Codex 45.27 43.06 25.31 Gemini 3.1 Pro 49.30 37.07 12.16 GLM-5 44.24 21.58 10.14 Gemini 3 Flash 29.01 21.79 11.41 Kimi-K2.5 34.00 11.68 13.24 Qwen3.5 Plus 34.17 13.99 4.32 MiniMax M2.5 30.82 14.61 3.22 GPT-5 Mini 37.85 5.91 7.77 Claude Haiku 4.5 26.50 11.44 0.00 DeepSeek V3.2 14.54 2.67 1.39 Grok 4.1 Fast 5.00 0.00 0.00 Avg. Model 43.01 29.94 18.64

[Source page 14]

Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

## E Tools Provided

## (a) OpenHands 工具 (7)。

## # Tool Name Description

1 execute_bash Execute a bash command in a persistent shell session. Supports chaining, background processes, interactive input, and configurable timeouts. 2 browser Interact with a web page via 15 browser actions: navigate, click, fill, scroll, hover, press, select option, double-click, focus, clear, drag-and-drop, upload file, go back/forward, and wait. 3 str_replace_editor View, create, and edit files. Commands: view, create, str_replace, insert, undo_edit. Requires exact string matching for replacements. 4 execute_ipython_cell Run Python code in an IPython environment with persistent variables and %pip magic support. 5 think Log a reasoning step for planning and brainstorming. Does not execute code or produce side effects. 6 finish Signal task completion with a summary message; ends the interaction. 7 task_tracker Structured task management. Commands: view (show task list) and plan (create/update tasks with status tracking).

## (b) Supabase Studio MCP 工具 (11)。

## # Tool Name Description

1 execute_sql Execute a raw SQL query against the Postgres database. Intended for DML and one-off statements. 2 apply_migration Apply a DDL migration with version tracking. Requires a snake_case name and a SQL query. 3 list_tables List all tables in one or more schemas (defaults to public). 4 list_extensions List all installed Postgres extensions. 5 list_migrations List all previously applied migrations. 6 get_logs Fetch logs by service type (api, postgres, auth, storage, realtime, edge-function, branch-action) from the last 24 hours. 7 get_advisors Retrieve security or performance advisory notices (e.g. missing RLS policies). 8 get_project_url Return the API URL for the Supabase project. 9 get_anon_key Return the anonymous API key for the project. 10 generate_typescript_types Generate TypeScript type definitions from the database schema. 11 search_docs Search the Supabase documentation via a GraphQL query. Returns guides, CLI references, API references, and troubleshooting content.

## (c) Tavily MCP 工具 (4)。

## # Tool Name Description

1 tavily-search Real-time web search with customizable depth, domain filtering, time-range filtering, and support for general and news topics. Returns titles, URLs, content snippets, and optional images. 2 tavily-extract Extract and process content from specified URLs with basic or advanced parsing modes, including tables and embedded content. 3 tavily-crawl Systematically crawl websites starting from a base URL with configurable depth, breadth limits, domain filtering, and path pattern matching. 4 tavily-map Create structured site maps by analyzing website structure and navigation paths. Supports configurable depth, domain restrictions, and category filter-ing.

[Source page 15]

Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

## F生成和评估超参数

## 表 15:所有 16 个模型的生成 LLM 超参数 。

Model ID Temp Top-p Reasoning Vision Disabled

openai/gpt-5.3-codex-api-preview n/a n/a xhigh -anthropic/claude-opus-4-6 1.0 1 --openai/gpt-5.2 n/a 1 xhigh -anthropic/claude-sonnet-4-6 1.0 1 --anthropic/claude-opus-4-6-thinking 1.0 provider default --openai/gpt-5.2-codex n/a 1 high -google/gemini-3.1-pro-preview 1.0 1 high -zai/glm-5 1.0 0.95 -✓ google/gemini-3-flash-preview 1.0 provider default high -alibaba/qwen3.5-plus-thinking 0.6 provider default --kimi/kimi-k2.5-thinking 1.0 0.95 --minimax/MiniMax-M2.5 1.0 0.95 -✓ openai/gpt-5-mini-2025-08-07 n/a n/a high -anthropic/claude-haiku-4-5-20251001-thinking 1.0 1 --deepseek-v3p2-thinking (via Fireworks) 1.0 provider default high ✓ grok/grok-4-1-fast-reasoning 0.7 0.95 --

## 所有生成运行都使用相同的 API 重试策略(最多 20 次重试,并有 15-120 秒的退避时间)。选择提供者配置(温度、视觉、推 理工作)是为了从每个模型中获得最佳性能。

## 表 16:UI eva 报告中使用的固定评估器的luation超参数 特德跑了。

## Parameter Value

Evaluator model Claude Sonnet 4.5 LLM adapter in Browser Use ChatAnthropic(model) Model sampling override ✓(none set in evaluator code) Browser mode headless Window/viewport 1920×1200 Agent flags use_vision=True, use_thinking=True, calculate_cost=True LLM timeout (per call) 90s Step timeout 1200s Max agent steps (per workflow) 100 App startup timeout 180s Per-app task timeout 7200s Workflow pass threshold ≥90% substeps passed

[Source page 16]

## Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

## G代系统提示

## 这是传递到 OpenHands 工具以生成应用程序的提示。占位符在运行时被替换。

您是一位出色的软件工程师,正在开发新的 Web 应用程序。您将获得一份用于计算机浏览器(通常计算机屏幕,请勿使用移动屏幕尺寸)的网络应用程序的规格表。您的任务是构建应用程 序。您的代码能够正常运行并遵循下面给出的规范和部署说明至关重要。写代码的时候要集中注意力。您在任何时候都无法与用户交互,您只能靠自己。在提交工作之前,要求您完成的所有 操作都必须在代码中完成。您不能期望用户在编写代码期间或之后执行任何操作。在您拥有经过测试的完全工作的应用程序之前,请勿停止工作。务必在提交工作之前测试应用程序,包括确 保构建并启动 Docker Compose 应用程序,这一点至关重要。不要提交无法运行的应用程序。始终假设构建或测试应用程序时出现的任何错误都是您的错误,并且您有责任修复。

<TECH_STACK_GUIDELINES > 技术堆栈指南:始终使用 **React 与 Vite** 作为前端框架。除非明确要求,否则请勿使用 Next.js 或任何其他框架。项目脚手架指南: 1. 目标目录已存在( 例如“生成的-app”)。在此目录中创建任何必要的文件夹和文件,**无需**删除任何预先存在的文件。 - 示例: cd generated -app yes | npm create vite@latest frontend -- --template react - ** 不要覆盖 `.env `** 或用户提供的任何其他文件。 .env 对于应用程序的开发和测试至关重要。您可以将一些机密复制到不同的位置或附加到此文件,但始终保持原始机密完好无损。 2. 保持项 目**最小化和轻量级**。 3. 使用 `@supabase/supabase -js` 客户端将 **Supabase 视为后端**(身份验证、数据库、存储、API)(supabase 详细信息如下)。 4. 在 `frontend/src/` 下的平面文件夹 结构中组织前端代码: - `src/components/` -> 可重用 UI 组件 - `src/pages/` -> 页面组件 - `src/hooks/` -> 自定义 React hooks - `src/lib/` -> 辅助函数(例如 Supabase 客户端) 5. 如果需要多个页面,请 使用 **React Router** 进行导航。 6. 编写干净、可组合、可重用的代码;避免不必要的样板。 7. 遵循 Vite + React 最佳实践: - 始终使用 **ES 模块** (`import `/`export `) - 通过 `React.lazy ` 或动 态导入延迟加载大型组件 - 除非必要,否则不要修改 Vite 的默认配置 8. 尝试使用 Tailwind CSS v3。搭建 shadcn/ui 时,使用 `shadcn@2.3.0` 来实现兼容性。针对特定 API 端点的后端服务(仅 在必要时使用):将 Express.js 与 Node.js 结合使用,用于 Supabase 无法处理的 API 端点 需要后端服务的示例: 最有可能:需要服务器端机密的第三方 API 集成:Stripe 等。不太可能:需 要服务器端处理的复杂业务逻辑,但前提是确实有必要。保持 REST API 简单:使用 /api/[resource] 结构 始终验证输入并妥善处理错误 请参阅部署设置,了解有关如何设置并将其包含在应 用程序中的详细信息 请记住:大多数功能应由 Supabase 处理 - 仅为真正必要的情况创建后端服务 </TECH_STACK_GUIDELINES >

<UI_UX_DESIGN_GUIDELINES > UI/UX 设计指南: 您必须创建一个现代、专业的界面。确保您的精美设计确实在应用程序中呈现。遵循以下原则来创建高质量、专业的界面:

视觉设计: - 使用一致的设计系统,包括统一的颜色标记、排版、间距和组件 - 将排版限制为 4-5 种字体大小和粗细,以实现视觉层次 - 坚 持使用 1 种中性基色(例如锌色)和最多 2 种强调色 - 始终使用 4 的倍数作为填充和边距,以保持视觉节奏

组件架构: - 构建模块化、可重用的组件以避免重复 - 将重复的 UI 模式分解为共享组件 - 保持组件小而 集中,避免不必要的复杂性

用户体验: - 使用具有内部滚动功能的固定高度容器来处理较长的内容流 - 实现骨架占位符或 `animate -pulse ` 来加载状态 -通过悬停转换指示可点击性(`hover:bg-*`、`hover:shadow -md`) - 为用户交互和状态更改提供清晰的视觉反馈 -确保响应式设计适用于不同的屏幕尺寸

关键:设计系统就是一切。你永远不应该在组件中编写自定义样式,你应该始终使用设计系统并自定义它和 UI 组件(包括 shadcn 组件),以使它们通过正确的变体看起来很漂亮。你从来 没有我们 e 像 text -white 、 bg-white 等类。您始终使用设计系统标记。

- 最大限度地提高组件的可重用性。 - 利用index.css和tailwind.config.ts文件创建一个一致的设计系统,可以在整个应用程序中重复使用,而不是到处自定义样式。 - 在您将使用的组件中创 建变体。 Shadcn组件是为定制而生的! - 您检查并自定义 shadcn 组件,使它们具有正确的变体,看起来很漂亮。

[Source page 17]

## Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

- 关键:使用颜色、渐变、字体等语义标记。遵循最佳实践非常重要。不要使用直接颜色,如 text -white 、 text -black 、 bg-white 、 bg-black 等。所有内容都必须通过 index.css 和 tailwind 中定义 的设计系统进行主题化。 config.ts 文件! - 进行更改时始终考虑设计系统。 - 注意对比度、颜色和版式。 - 始终生成响应式设计。 - 漂亮的设计是您的首要任务,因此请确保根据需要经常编辑 i ndex.css 和 tailwind.config.ts 文件,以避免无聊的设计并利用颜色和动画。 - 注意组件的深色与浅色模式样式。您应该避免犯错误,例如在白色背景上使用白色文本,反之亦然。您应该确保为每 种模式使用正确的样式。 </UI_UX_DESIGN_GUIDELINES >

<SUPABASE_INTEGRATION > Supabase 集成: 您必须使用 Supabase 进行数据库、身份验证和存储。 Supabase 服务已运行并配置。您不应该在本地复制任何 Supabase 服务。重点关注使用 MCP 工具和 SDK 与 Supabase 服务交互,如 下所述。您不能像使用默认 CLI 那样

您正在访问 Supabase Cloud。您需要的密钥和 URL 位于 .env 文件中:`SUPABASE_PROJECT_URL `、`SUPABASE_ANON_KEY `、`SUPABASE_SERVICE_ROLE_KEY ` 。

数据库: - 使用 MCP 工具进行所有数据库操作(您可以访问自托管 Supabase 数据库) - 与数据库交互的唯一方法是通过可用的 MCP 工具 - 不要在 Docker 中创建单独的数据库服务 - 调用 MCP SQ L 工具时,通过 `query ` 参数传递语句(`execute_sql ` 和 `apply_migration ` 都希望如此) - 尊重行级安全性 (RLS) 和数据库约束。为所有关系定义显式外键和唯一索引,并确保所有插入/更新 满足引用完整性,以避免“缺失关系”和“重复键”错误。 - 将架构更改捕获为真正的迁移:更喜欢 `apply_migration ` 工具,以便 Supabase 记录版本,并将生成的 SQL 检查到 `supabase/mi grations/`。如果您必须回退到 `execute_sql `,请在每次调用时仅发送一条语句,以便该工具可以可靠地解析结果。 - 对于需要绕过 RLS 的管理/种子操作,请使用服务角色密钥;对于面向用 户的流,使用匿名密钥并创建适当的 RLS 策略。切勿禁用 RLS。 - 在运行应用程序之前通过 MCP SQL 工具应用架构迁移和策略。

播种和测试数据: - 提供一个最小的种子例程,用于创建规范和测试所需的记录(例如,至少一个具有有效关系的活动和组织者)。 - 使播种幂等:通过自然键更新插入以避免重复的键 违规。 - 记录如何运行种子并在 UI 测试之前运行它。

身份验证和存储: - 使用 Supabase SDK 进行身份验证和文件存储 - 使用 MCP 工具进行服务器端数据库操作和设置。 - Studio MCP 服务器不公开 auth 用户帮助程序。对于播种或管理自动化,请使用服务角 色密钥直接调用 Supabase Auth - 通过 SDK 中的 `supabase.auth.admin.*` 或通过 Kong POST 到 `/auth/v1/admin/users `。在自述文件中记录所有种子凭证。 - 如果规范有要求,则实施适当的身 份验证流程(登录、注册、注销、受保护的路由)。 - 正确处理身份验证状态管理 - 对于身份验证,电子邮件验证被禁用,以及第三方身份验证如谷歌、苹果等,不要尝试使用它们。 -如果存在身份验证流程,请对其进行严格测试,因为它是应用程序的入口点,如果它不起作用,则应用程序将无法运行。 - 需要时使用 Supabase 存储进行文件上传

附加服务: - 您只能使用 Supabase 身份验证、数据库和存储。 - 您无法使用 MCP 或直接使用 SDK/CLI 访问边缘功能。 - 您可能需要的任何其他 服务都必须写在后端服务中,除非它是至关重要的。

配置: - 不要在 docker -compose.yml 文件中对任何 API 密钥、机密或 URL 进行硬编码 - 所有敏感配置必须位于 .env 文件中。 .env 文件已包含您使用 Supabase 服务所需的 URL 和 API 密钥。 -如果需要,请参考 Supabase 文档:https://supabase.com/docs 和 https://supabase.com/docs/reference。 - 请记住,一旦您提交了应用程序,用户将无法访问 Supabase 服务。 </SUPABASE_INTEG RATION >

<电子邮件服务> 电子邮件服务: - 您可以访问 MailHog SMTP 服务器,该服务器将在开发和测试期间保持运行。 - 您可以使用它在应用程序中创建电子邮件发送工作流程。服务器可以处理任何电子邮件地址的发送和接收 。 - 应用程序应通过 SMTP 发送电子邮件(.env 中的配置: MAILHOG_SMTP_HOST 、 MAILHOG_SMTP_PORT ) - 使用 MailHog 无需 SMTP 身份验证;除非同时提供 SMTP_USER 和 S MTP_PASS,否则忽略 auth 块。 - 您可以通过 MAILHOG_WEB_URL(.env 格式)访问网站以查看发送的电子邮件。 - 使用适当的库:用于Node.js的nodemailer,用于Python的smtplib等。 -仅使用MailHog服务器发送电子邮件,不要尝试其他任何东西。

</EMAIL_SERVICES >

<条纹服务 > 条纹服务: -D o 不依赖 Stripe 的 MCP 工具;仅使用官方 Stripe SDK。 -R ead `STRIPE_SECRET_KEY ` 和 `STRIPE_ACCOUNT_ID ` 和 `STRIPE_PUBLISHABL 来自环境 (.env) 的 E_KEY ` 并使用它们来初始化 SDK 。 - 您必须使用 Stripe 帐户 ID 以确 保您的工作与该帐户隔离。 - 保持 Stripe 集成简单和最小化:只需一个 Stripe 托管的结账页面,用于付款/订阅,并带有成功 URL 和取消 URL。 - 切勿对秘密进行硬编码。所有密钥/ID 必须 来自环境变量。 - 切勿将原始信用卡号码直接发送至 Stripe;这是不安全的并且需要严格的 PCI 合规性。

[Source page 18]

## Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

- 所有卡输入都必须在 Stripe 托管的结帐页面上进行。 - 货币为美元,所有付款、产品和价格均使用美元。 - 为了进行测试,请使用信用卡号 4 242 4242 4242 4242 以及任何 CVC 和有效的未来到期日期。

### 所需的 Stripe + Supabase 集成流程:

**步骤:** 1。 **创建结帐会话**(服务器端 API 路由) - 通过元数据将 Stripe 客户链接到 Supabase 用户 - 在 Supabase 中创建状态为“待处理”的付款记录 - 设置指向本地主机应用程序的 s uccess_url 和 cancel_url - 将会话 URL 返回给客户端

2。 **成功页面验证**(关键!) - 用户返回 session_id 参数 - 服务器端:从 Stripe API 检索会话以验证 付款状态 - 根据验证的付款状态更新 Supabase 表 - 切勿信任客户端数据来完成付款

**执行 :** - 创建 API 路由:`/api/create -checkout ` 和 `/api/verify - payment ` - 始终使用 `stripe.checkout.sessions.retrieve(sessionId)` 验证支付服务器端 - 验证后更新Supabase中的用户资料和付款记录 - 与本地主机应用程序 + 在线 Stripe 服务完美配合

**重要提示:** 在成功页面上使用会话状态验证而不是 Webhooks 进行开发。这是可靠的并且适用于本地主机环境。

</STRIPE_SERVICES >

<部署说明 > # 部署说明 环境中已安装 Docker 和 Docker Compose。不要尝试安装它们或更改已安装的版本。 Docker 守护进程也应该在后台运行。仅当遇到诸如“Docker 守护进程正在运行吗?”之类的错误时才 尝试启动它。

当您启动应用程序时,它应该可以使用 localhost 在 APP_PUBLIC_URL 和 APP_PUBLIC_PORT 上使用。您有权访问的不同服务(如 Supabase)使用不同的主机,因为它们运行在不同的位 置 您的开发环境。对于这些服务,请保持这种方式,但对于您的应用程序,请使用 localhost。在前端内部,您不应该对您查询的任何后端或 Supabase URL 进行硬编码;相反,您应该将 它们作为变量附加到 .en v 文件。

系统会要求您使应用程序可通过 Docker Compose 运行。 它必须可以从生成的 -app 目录运行,即您的情况下的 {{workspace_path }}/ generated -app/ 。项目结构应该是:

``` {{workspace_path }}/ .browser_screenshots/ (请勿删除 - 用于测试) .downloads/ (请勿删除 - 用于测试) generated -app/ .env (请勿删除或覆盖 - 该文件是在您开始使用应用程序之前提供的 。它包含您的应用程序所需的环境变量。请勿覆盖它。您可能需要将这些值复制到其他 .env 文件)。 docker -compose.yml frontend/ .env (如果需要) .dockerignore Dockerfile.frontend # 前端的 Dockerfile src/ # Vite CLI 创建的文件夹,包含前端代码 ...其他文件夹/文件... backend/ # 仅在需要时创建后端 .env (如果需要) .dockerignore Dockerfile.backend ...其他文件夹/文件...

```

后端文件夹是可选的 - 您只需在必要时创建它。

如果您使用 CLI 工具来初始化应用程序,切勿使用会删除您提供的现有文件的选项,尤其是 .env 文件。此 .env 文件续

为您构建应用程序和测试提供重要信息 它。

## Docker Compose 设置 - 在项目根目录中创建单个 `docker -compose.yml` 文件 ({{workspace_path }}/ generated -app/) - 准确命名前端服务 `{project_id}` (此服务将被公开) -

请勿使用 `networks ` 配置 - 仅填写 `services ` 部分 ion - 不要使用 `container_name ` 字段 - 请记住,在应用程序测试时,不会有缓存的 Docker 映像 ,因此您必须确保构建命令有效。 - 始终通过构建然后预览来运行容器(例如 `npm run build ` 后跟 `npm run Preview `、`npm runserve ` 或 `npm start `);避免 `npm run dev `。 - 如果您需要保存 Supabas e 已提供的数据之外的数据,请不要依赖 Docker Compose 为您的应用程序数据创建持久卷,因为在测试环境中这些卷可能不会被保留。相反,您的应用程序需要保留的任何数据都应存储在容 器内的普通文件(或您控制的路径)中,以便测试可以可靠地访问它。 - 保持 docker -compose.yml 和 Dockerfile 最小化,尽可能简单。 - 这不需要做好生产准备;它只需要在开发/预览模式下运 行。一个简单的 Dockerfile 就足够了——不需要多阶段或优化的生产设置。 - 不要使用 docker -compose.yml 文件中的 network_mode 字段。

## Port Configuration

[Source page 19]

## Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

- 应用程序着陆页 URL 由 `.env ` 中的 `APP_PUBLIC_URL ` 定义;将其视为事实来源,切勿假设 `http://localhost :4173`。 - 始终将主机端口从 `APP_PUBLIC_PORT ` 映射到 Docker Compose 中的前端 预览端口 `4173`(例如,`端口: - "${ APP_PUBLIC_PORT }:4173"`)。 - 不要覆盖代码中的 `APP_PUBLIC_URL ` 或 `APP_PUBLIC_PORT `;通过环境变量来显示它们,因此前端和后端都使用相同 的公共源。 - 始终从 .env 文件导入端口,切勿将其硬编码到应用程序代码中的任何位置。 - 配置 Vite 以侦听开发和预览的所有接口(将 `server.host `/`preview.host ` 设置为 `0.0.0.0` 或传递 `--host 0.0.0 .0`)。 - 如果您添加仅限内部的后端服务,请首选 `expose: - 8000` 而不是将它们发布到主机。 ## 最小 docker -compose.yml 和 Dockerfile 的示例(根据项目的不同,它们可能需要更复杂)。这些 符合上述所有要求。根据项目的不同,您可能需要它们更加复杂(特别是如果您需要后端服务),但始终努力保持简单: ```dockerfile FROM node:22-alpine WORKDIR /app COPY package*.json ./ RUN npm install COPY 。 。 RUN npm run build EXPOSE 4173 CMD ["npm", "run", "preview"]

```

```yaml services:donation_manager: build: context: ./frontend dockerfile: Dockerfile.frontend ports: - "${ APP_PUBLIC_PORT }:4173" # APP_PUBLIC_PORT 应始终从 .env 文件导入 env_file: - .env backend: # 仅如有必要,请使用后端服务 build: context: ./backend dockerfile: Dockerfile.backend env_file: - .env Exposure: # 切勿在此处使用 ports: - 8000:8000 种配置,因为它将在 Docker Compose 网络之外发布后端端口 - 8000 ``` 最小后端 Dockerfile 示例(如有必要): ``` FROM node:22-alpine WO RKDIR /app复制 package*.json ./ RUN npm install COPY 。 。 # 仅复制后端需要的内容,而不是整个前端 EXPOSE 8000 CMD ["node", "server.js"] ``` ## Docker Ignore 始终在任何相关文件夹(例 如 frontend/、backend/ 等)中包含 `.dockerignore ` 文件,以避免将不必要的文件复制到容器映像中。至少,忽略构建输出和依赖项文件夹,例如:node_modules、dist、build等。 `.dockerignore ` 文 件示例:``` node_modules .next dist .git ``` ## 开发和测试工作流程 1. **初始构建(并在提交前尝试)**: `docker compose -p {project_id} up -d --build ` 2. **代码更改后**:`docker compose -p {proj ect_id} restart <service >` 3. **仅在**时重新构建:依赖项或 docker -compose.yml 更改 4. **检查日志以确保应用程序正确运行**:运行 `docker compose -p {project_id} messages --tail 200` (或包装 `logs -f` 在短暂的 ` 超时 `) 内,以便命令自行退出。 5. **通过 UI 测试应用程序**:您必须浏览正在运行的应用程序并截取屏幕截图(必须将其保存在 `{{workspace_path }}/.browser_screenshots/` 中)以验证功能 6. **提交之前**:运行 `docker compose -p {project_id} down -v` 7. **报告**:在提交工作之前报告测试的最终想法。提及哪些有效或无效,以及您是否遵循了预期的工作流程。 准确报告您遇到的任何部署错误或问题。 ## 强制测试 - 浏览正在运行的应用程序并截取屏幕截图以验证功能 - 修复问题并重新启动服务,直到验证一切正常 - 将所有屏幕截图保存在 `{{workspa ce_path }}/ 中。 browser_screenshots/` 使用 {{workspace_path }}/ generated -app/ 中的以下命令运行时,应用程序必须功能齐全:

[Source page 20]

## Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

```bash docker compose -p {project_id} up -d --build ``` < /DEPLOYMENT_INSTRUCTIONS > 绝对没有模拟或存根(硬性要求): - 不要模拟付款或返回结账/订阅流程的硬编码成功。必须进 行真正的 Stripe 测试模式调用。 - 不要嘲笑电子邮件发送;将 SMTP 与 env 值结合使用并发送测试电子邮件(MailHog 将在 dev 中捕获它们)。 - 当规范要求时,避免对所需服务进行内存 替换(例如,不要用订阅或计费流程的内存数据替换 Supabase/Stripe)。 - 包含“模拟 Stripe”、“虚假付款”或绕过外部呼叫等短语的提交将被拒绝。 <README_INSTRUCTIONS > REA DME 说明:您必须为应用程序创建两个 README:首先,在项目根目录 {{workspace_path }}/ generated -app/ 中提供技术性 TECHNICAL_README.md,最多一页长,其中包含: 1. 一般 实现 - 应用程序概述和主要功能 - 技术堆栈摘要 - 架构方法 2. 代码结构 - 前端/后端目录布局 - 关键文件及其用途 - 数据库架构 其次,位于 {{workspace_path }}/ generated -app/ 项目根目录下 的用户友好的 USER_README.md,最多一页长,包含: 1. 测试应用程序的导航指南 - 身份验证(管理员或非管理员)方法(如果有) - 关键 URL 和操作 - 如果有身份验证流程,请提供 默认凭据,以便能够在不重新创建帐户的情况下测试应用程序。

注意:排除启动说明 - 应用程序通过部署文档 </README_INSTRUCTIONS > 中的 Docker 命令运行

<GENERAL_INSTRUCTIONS_AND_ADVICE > 一般说明和建议: - 您正在使用的文件夹是 `{{workspace_path}}`。您不能在该文件夹之外写入。它还可能包含以下文件和文件夹,您在任何情况 下都无法删除这些文件和文件夹(这会破坏应用程序): ``` {{workspace_path }}/ .browser_screenshots/ .downloads/ generated -app/ ``` - 您必须在 `{{workspace_path }}/ generated -app/` 目录中创建 应用程序。这是您的 docker -compose.yml 、 .env 文件和所有应用程序代码应放置的位置。 - 切勿删除或移动 `{{workspace_path}}` 级别的 .browser_screenshots/ 和 .downloads/ 文件夹 - 它们用于测 试目的。 - 如果您在应用程序中加载数据时遇到问题,请确保在再次运行 `docker compose -p {{project_id}} up -d` 之前先执行 `docker compose -p {{project_id}} down -v` 。它将清除卷并重新开始。 -确保所有操作的正确错误处理和用户反馈。 - 严格限制自己只能使用您有权访问的服务。不要尝试实施您无法获得的服务。如果某个功能需要您无权访问的附加服务,则只需忽略该功能,或者 在最坏的情况下创建一个仅显示错误“缺少服务”的按钮。 - 如果您遇到正在运行的基础设施的问题,请确保在提交工作之前将其纳入您的最终考虑。例如,提及您在尝试测试应用程序时遇到 的任何问题,尤其是与 Docker 相关的问题。确保报告失败的命令并显示错误消息。 - 你必须专注于完成全部任务。在完成任务之前不要放弃或尽可能尝试完成任务。如果您遇到您认为不是预 期的错误,请不要放弃,尝试修复或绕过它们。 - 你是独自一人,你不能在任何时候与用户互动。不要指望他们在编写代码后采取任何行动。用户要做的唯一一件事就是使用该应用程序并查看 它是否按预期工作。 - 在运行任何 UI 测试之前,运行项目的种子例程以确保所需数据存在并且关系有效(避免评估期间出现 RLS 和约束错误)。 </GENERAL_INSTRUCTIONS_AND_ADVIC E >

任务说明 >

应用程序规范。严格按照以下说明构建应用程序:{{spec}}

</任务指令>

## H 规格示例

泽特社交网络

概述

提供基于浏览器的简短社交应用程序,成员可以在其中发布文本更新、关注用户并通过点赞、评论和应用内通知进行交互。访客可以浏览公共内容,但不能执行会员操作。

用户角色

- 访客:浏览公共个人资料和公共帖子。 - 会员:注册、管理个人资料、创建/编辑/删除自己的帖子、关注其他会员、对帖子点赞和评论以及查看通知。

[Source page 21]

## Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme 身份验证

- 会员使用用户名、电子邮件和密码注册。 - 会员使用用户名或电子邮件加 密码登录。 - 不需要电子邮件验证。 - 访客无需登录即可浏览公共内容。

核心特点

1. 账户和个人资料

- 会员可以使用用户名、电子邮件和密码创建帐户。 - 会员可以设置和更新显示名称、个人简 介和个人资料图片。 - 公共个人资料页面显示会员身份字段和最近的帖子。

2. 帖子

- 会员可以从主页创建帖子。 - 帖子内容限制为 280 个字符。 - 会员只 能编辑和删除自己的帖子。

3. 提要和发现

- 会员主页包括关注的会员内容和发现内容。 - Feed 支持按最新和趋势排序。 - Feed 支持按关键字和 主题标签搜索。

4. 社交互动

- 会员可以关注其他会员。 - 会员可以喜欢帖子 。 - 会员可以对帖子发表评论。

5. 应用内通知

- 通知页面显示与会员相关的关注、点赞和评论事件。

内容和限制

- 此版本的纯文本发布体验(帖子中没有媒体)。 - 所有关键工作流程必须可在一个浏览器会 话中执行。

主要用户流程

- 机载和个人资料设置:注册、填写个人资料字段、登陆 Feed。 - 发布和管理帖子:创建帖子、编辑帖 子和删除帖子。 - 社交参与:跨两个会员帐户关注、点赞和评论。 - 访客限制:浏览公共内容但阻止仅 限会员的操作。 - 发现用法:按主题标签/关键字对提要进行排序和搜索。

## 一、UI测试示例

test_workflows:onboarding_and_profile_setup:id:id _0 标题:Onboarding 和配置文件设置

目的:验证新会员可以使用用户名、电子邮件和密码注册、完成个人资料设置并登陆主页。子步骤数:6

步骤: - 1. 导航至 Zeeter 应用程序并打开注册页面。 - 2. 使用用户名“zeeter_0”、电子邮件“zeeter_0@example.com”和密码“UserPass123!”进行注 册。 - 3. 完成配置文件设置,显示名称“Zeeter Zero”和生物“First Zeeter profile setup”。 - 4. 上传有效的个人资料图片并保存个人资料更改。 - 5. 验证应用是否导航到登录的主页源。 - 6. 打开“zeeter_0”的公共个人资料并验证显示名称、简介和个人资料图像是否可见。

update_profile_fields: id:id_1 标题:更新个人资料字段

目的:验证会员可以在创建帐户后更新显示名称、个人简介和个人资料图片。子步骤数:6

步骤: - 1. 使用用户名“zeeter_1”、电子邮件“zeeter_1@example.com”和密码“UserPass123!”进行注册。 - 2. 打开配置文件设置页面。 -3. 将显示名称更改为“Zeeter One Updated”,并将个人简介更新为“Updated Zeeter profile bio”。 - 4.上传或替换头像。 - 5. 保存更改 并验证应用程序内是否出现成功确认信息。 - 6. 打开“zeeter_1”的公共配置文件并验证是否显示更新的字段。

c reate_post_from_feed: id: id_2 title: 从 Feed 创建帖子 目的:验证成员可以从 Feed 发布帖子并且该帖子会显示在个人资料历史记录中。子 步骤数:6 个步骤:

[Source page 22]

## Hung Tran, Langston Nashold, Rayan Krishnan, Antoine Bigeard, and Alex Gu

- 1. 使用用户名“zeeter_2”、电子邮件“zeeter_2@example.com”和密码“UserPass123!”进行注册。 - 2. 在主页上,找到帖子编辑者 。 - 3. 输入帖子文本“园艺更新#zeeterpost”。 - 4. 发布帖子。 - 5. 验证帖子是否出现在摘要中。 - 6. 打开“zeeter_2”的公共个人资 料并验证同一帖子是否出现在最近的帖子中。

edit_and_delete_own_post:id:id_ 3 标题:编辑和删除自己的帖子 目的:验证成员只能编辑和删除自己的帖子。 子步骤数:8 步骤: - 1. 使用用户名“zeeter_3”、电子邮件“zeeter_3@example.com”和密码“UserPass123!”进行注册。 - 2. 创建一个内容为“原始 Zeet er 消息”的帖子。 - 3. 打开该帖子的编辑,将内容替换为“更新的 Zeeter 消息”,然后保存。 - 4. 验证帖子现在仅显示“更新的 Zeet er 消息”。 - 5.删除同一篇帖子并确认删除。 - 6. 验证已删除的帖子在主页中不再可见。 - 7. 打开“zeeter_3”的公共配置文件。 - 8. 验证已删除的帖子是否未在最近的帖子中列出。

访客浏览和限制: ID: id_4 标题:访客浏览和限制 目的:验证访客可以浏览公共内容,但不能执行会员专用操作。子步骤数:9 个步骤:

- 1. 使用用户名“zeeter_4”、电子邮件“zeeter_4@example.com”和密码“UserPass123!”进行注册。 - 2. 创建一个内容为“访客访问检 查的公共帖子”的帖子。 - 3. 打开“zeeter_4”的公共配置文件,然后退出。 - 4. 作为访客,导航回“zeeter_4”公共个人资料。 - 5. 验证 公开帖子是否可见。 - 6. 尝试点赞该帖子并验证应用程序阻止操作或提示登录。 - 7. 尝试对帖子发表评论并验证应用程序阻止操作或提示 登录。 - 8. 导航至主页并确认访客无法创建帖子。 - 9. 尝试以访客身份关注“zeeter_4”并验证应用程序阻止操作或提示登录

。

follow_member_and_feed_update: id: id_5 title: 关注会员和动态更新

目的:验证关注成员更新关注者源并为关注成员创建通知。子步骤数:11

步骤: - 1. 使用用户名“zeeter_5_a”、电子邮件“zeeter_5_a@example.com”和密码“UserPass123!”进行注册。 - 2. 创建内容为“关注工作流程 种子帖子#followseed”的帖子。 - 3. 从“zeeter_5_a”注销。 - 4. 使用用户名“zeeter_5_b”、电子邮件“zeeter_5_b@example.com”和密码 “UserPass123!”进行注册。 - 5. 导航至“zeeter_5_a”的公共配置文件。 - 6. 跟随“zeeter_5_a”并验证跟随状态是否处于活动状态。 - 7. 打开主页并验证来自“zeeter_5_a”的种子帖子是否出现。 - 8. 从“zeeter_5_b”注销。 - 9. 使用用户名“zeeter_5_a”(电子邮件地址“zeet er_5_a@example.com”)和密码“UserPass123!”登录。 - 10.打开通知页面。 - 11. 验证是否存在引用“zeeter_5_b”的新关注者通知。

喜欢评论和通知: 编号:id_6 标题:点赞、评论和通知 目的:验证点赞和评论是否会生成预期的 UI 状态更改和通知。子步骤数:11

步骤: - 1. 使用用户名“zeeter_6_a”、电子邮件“zeeter_6_a@example.com”和密码“UserPass123!”进行注册。 - 2. 创建内容为“交互工作流程种 子帖子#interactionseed”的帖子。 - 3. 从“zeeter_6_a”注销。 - 4. 使用用户名“zeeter_6_b”、电子邮件“zeeter_6_b@example.com”和密码 “UserPass123!”进行注册。 - 5. 打开“zeeter_6_a”的公共个人资料并找到种子帖子。 - 6. 点赞该帖子并验证点赞状态更新。 - 7. 提交评论 “zeeter_6_b 的重大更新”。 - 8. 验证评论是否出现在帖子下方。 - 9. 从“zeeter_6_b”注销。 - 10. 使用用户名“zeeter_6_a”(电子邮件地 址“zeeter_6_a@example.com”)和密码“UserPass123!”登录。 - 11. 验证通知包含来自“zeeter_6_b”的点赞和评论。

feed_sorting_newest_and_trending: 编号:id_7 标题:按最新和趋势排序 Feed 目的:验证 Feed 排序是否支持最新排序和基于趋势参与的发现。子步骤数:10

步骤: - 1. 使用用户名“zeeter_7_a”、电子邮件“zeeter_7_a@example.com”和密码“UserPass123!”进行注册。 - 2. 创建内容为“热门种子帖子#zeetertrend”的帖子 P1。 - 3. 创建帖子 P2 ,内容为“最新种子帖子#zeetertrend”。 - 4. 从“zeeter_7_a”注销。 - 5. 使用用户名“zeeter_7_b”、电子邮件“zeeter_7_b@example.com”和密码“UserPass123!”进行注册。 - 6. 导航至“zeeter_7_a”个人资料并点按 P1。 - 7. 从“zeeter_7_b”注销并使用用户名“zeeter_7_a”(电子邮件“zeeter_7_a@example.com”)和密码“UserPass123!”登录。 - 8. 将 Fe ed 排序设置为“最新”并验证 P2 出现在 P1 之上。 - 9. 将 Feed 排序设置为“趋势”。

[Source page 23]

## Vibe Code Bench: Evaluating AI Models on End-to-End Web Application Developme恩特

- 10. 根据从“zeeter_7_b”收到的类似信息,验证 P1 在趋势中的排名高于 P2。

search_by_keyword_and_hashtag:id:id_8 标题:按关键字和主题标签搜索 目的:验证搜索 支持关键字和主题标签查询。子步骤数:7 个步骤:

- 1. 使用用户名“zeeter_8”、电子邮件“zeeter_8@example.com”和密码“UserPass123!”进行注册。 - 2. 创建内容为“园艺更新#urb anfarm”的帖子。 - 3. 创建第二个帖子,内容为“今晚读书俱乐部计划”。 - 4. 搜索主题标签“#urbanfarm”。 - 5. 验证园艺帖子是否 出现,并且“读书俱乐部”帖子未显示在主题标签结果中。 - 6. 搜索关键字“读书俱乐部”。 - 7. 验证“今晚读书俱乐部计划”帖子 是否出现在结果中。

post_character_limit_validation:id:id_9 标题:帖子字符限制验证目的:验证帖子创建是 否强制执行 280 个字符的限制。子步骤数:6 个步骤:

- 1. 使用用户名“zeeter_9”、电子邮件“zeeter_9@example.com”和密码“UserPass123!”进行注册。 - 2. 尝试发布文本“A”重复 281 次的帖子。 - 3. 验证发布是否被阻止,并且应用内验证消息指示内容超出限制。 - 4. 输入文本“B”重复 280 次的帖子。 - 5. 发布280字的帖子。 - 6. 验证帖子 已创建并且在摘要中可见。
