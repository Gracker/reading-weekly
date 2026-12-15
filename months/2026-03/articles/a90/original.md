![原文封面](images/a90-001.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

Chat＝聊天；Tools＝工具；AI Partner＝AI 协作伙伴。台阶表达使用定位，不是产品能力测试。
<!-- book-editor-convergence:end -->

# Claude 终极入门指南：100 小时实测，一篇讲透

本文受 @aiedge 的 Claude 终极初学者指南 启发创作，结合个人一年多的实战经验。

2026 年 3 月，Anthropic 一口气释放了 Claude 有史以来最强的功能组合。Skills、Cowork、Opus 4.6。

如果你还在观望，或者还停留在"问它一个问题，得到一个回答"的阶段，这篇文章会帮你重新理解 Claude 到底是什么，以及怎么真正用好它。

我用 Claude 超过一年了。从最早的 API 到今天的桌面端、Code、Cowork，几乎每一个功能更新我都第一时间上手。保守估计，我累计投入了上百小时在 Claude 上测试、写作、编程、搭建工作流。

跳过那些产品介绍式的废话，这里只有实践验证过的干货。新手能快速上手，老用户也能查漏补缺。

一、Claude 到底和 ChatGPT 有什么不同？

很多人第一反应是"不就是另一个聊天 AI 吗？"，其实有很大区别。

最本质的区别在于：ChatGPT 告诉你怎么做，Claude 直接帮你做。

举个例子。你让 ChatGPT "帮我搭一个博客网站"，它会给你一份详细的步骤说明。你让 Claude Code 做同样的事，它会直接打开你的项目目录，创建文件，写代码，跑起来，遇到报错自己修复。

差距在哪？不在模型智力，在产品设计哲学。Anthropic 从第一天就奔着"帮你干活"去的，回答问题只是顺带的事。

搞清楚这一点，你用 Claude 的方式会完全不同。

二、订阅方案：该花多少钱？

直说结论：如果你真的想用 Claude 来做事，Pro 版（$20/月）是起步价。

 

三个层级：

![Image](images/a90-002.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

Free＝免费版；$0/mo＝每月 0 美元；No credit card needed＝无需信用卡；WHAT’S INCLUDED＝包含内容：网页、iOS、Android、桌面端访问；写作、分析、网页搜索、上传文件；Sonnet 和 Haiku 模型，受每日消息限制。More than enough to start getting real value. Begin here.＝足够开始获得实际价值，从这里开始。

Pro＝专业版；SWEET SPOT＝推荐档位；主价格行被标签遮挡，不能补字；$17/mo billed annually＝年付折算每月 17 美元。包含约免费档 5 倍用量；所有模型，包括图中称为最强的 Opus；Extended Thinking — watch Claude reason in real time＝扩展思考——实时观看 Claude 推理。UNLOCKS＝解锁：Projects（项目）、Memory（记忆）、Research Mode（研究模式）、Claude Code、Cowork。卡片结语「$20/month for the most capable AI on the market. I’ve used it every day for months. This is the plan.」译为「每月 20 美元，使用图中所称市场上能力最强的 AI；我已连续数月每天使用，推荐这一档」。这是卡片作者的推荐，非本书经历。

Max＝高用量版；每月 $100 对应 Pro 5 倍用量，或 $200 对应 Pro 20 倍用量；包含优先访问、更高输出限制、新功能提前访问；面向全天使用 Claude 的创作者、开发者与顾问。图下缘截断，未知范围外是否还有条款。
<!-- book-editor-convergence:end -->

免费版（$0/月）：只能用 Haiku（最轻量的模型），有严格的使用限制。适合偶尔体验，但完全不够日常使用。

Pro 版（$20/月）：解锁所有模型（Sonnet、Opus），5 倍于免费版的用量，支持 Projects、Memory、研究模式、Claude Code、Cowork。这是绝大多数人的最佳选择。

Max 版（$100/月）：Pro 版 5 倍用量，优先访问权限。适合重度用户，比如每天都在用 Claude Code 写项目的开发者。

如果你是学生或者预算有限，先试免费版感受一下。但我的建议是尽快切到 Pro 版。免费版的体验和付费版差距太大，容易让你误以为 Claude 不过如此。

三、提示工程：90% 的人在第一步就错了

这是我见过的最普遍的问题。

人们用 Claude 不满意，第一反应是"这个 AI 不行"。但 90% 的情况下，问题出在提示词上。

垃圾输入，必然得到垃圾输出。

好消息是，Claude 的提示工程不难学。掌握一个公式就够了。

三段式提示公式

每个有效的 Claude 提示包含三部分：

1. 设定场景（Context）

告诉 Claude 你是谁，你在做什么，背景是什么。

"我是一个独立开发者，正在用 Spring Boot 搭建一个面向小型团队的任务管理工具。"

2. 定义任务（Task）

你要它具体做什么？越明确越好。

"帮我设计用户认证模块的数据库表结构，包括用户表、角色表、权限表，使用 MySQL。"

3. 说明规则（Rules）

格式、长度、风格、约束条件。

"使用标准的命名规范，每个表附带字段说明，输出 SQL DDL 语句。"

仅仅是这三步，你的输出质量就能超过 90% 的用户。

进阶技巧：上下文管理

这一点被大多数人忽视了。

Claude 有上下文窗口限制。对话越长，Claude 的"注意力"越分散，输出质量越差。

几个关键习惯：

对话变长了就开新聊天。 你可以让 Claude 先压缩当前对话要点，然后把摘要带到新对话中。

需要参考资料时，直接上传文件。 不要试图用文字描述一份 PDF 的内容，直接扔给它。

用输出限制约束回答。 "用 500 字以内回答"、"只给核心要点，不要展开"。省时间是一方面，更重要的是提升输出的信噪比。

一个对话专注一个任务。 不要在同一个聊天里又写文章又改代码又问财务问题。

四、模型选择：不是越强越好

Claude 目前有三个主力模型，各有定位。选错模型比用错提示词更浪费资源。

Sonnet 4.6：你的日常主力

80% 的任务应该从 Sonnet 开始。

速度快，质量高，消耗的用量额度少。写作、分析、头脑风暴、代码生成、文档整理，全部用 Sonnet 就够了。

我自己的工作流中，Sonnet 承担了绝大部分任务。别把它当"便宜的妥协版"，这才是真正的主力。

Opus 4.6：深度思考专家

当你遇到这些场景时，切换到 Opus：

多步骤的复杂推理（比如分析一份 50 页的财务报告）

需要横跨多个领域的知识整合

复杂的代码架构设计

任何你觉得 Sonnet "不够聪明"的场景

Opus 还有一个杀手级功能：Extended Thinking（扩展思考）。开启后，Claude 会在给出最终答案之前，先展示它的完整推理链路。你能看到它是怎么一步一步想到最终结论的。

说白了就是一个质检工具。Claude 的推理链路摆在你面前，哪一步有漏洞，一眼就能抓到。

Haiku 4.5：快速小任务

翻译一个短句、分类一封邮件、简单的格式转换。这种小事别浪费 Sonnet 的额度。

Haiku 速度极快，成本极低。把它当作"工具箱里的螺丝刀"，拧个螺丝不需要动用电钻。

我的模型选择原则：先 Sonnet，不够用换 Opus，小事用 Haiku。

五、基础功能：很多人不知道的宝藏

大多数人打开 Claude 就是聊天。但它藏了一整套工具链，很多人压根没碰过。

连接器（Connectors）

 

![Image](images/a90-003.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

Connectors＝连接器；Allow Claude to reference other apps and services for more context.＝允许 Claude 引用其他应用和服务，获得更多上下文；Browse connectors＝浏览连接器。列表依次为 Excalidraw、Figma、Google Calendar（谷歌日历）、Notion、Slack；Excalidraw、Figma、Slack 下方的 Interactive＝交互式；每行 Configure＝配置，…＝更多选项。日历图标内为 31，Notion 图标内为 N；均不解释成账户数据。
<!-- book-editor-convergence:end -->

Claude 可以直接连接你的 Notion、Slack、Google 日历等工具。

路径：设置 → 连接器。

连接之后，Claude 能直接读取你的 Notion 文档、日历事件、Slack 消息。不用再手动复制粘贴了。

Chrome 扩展

安装 Claude 的浏览器扩展后，你可以在任何网页上直接调用 Claude。看到一篇文章想要总结？选中文字，右键，Claude 帮你搞定。

自定义样式（Custom Styles）

 

![Image](images/a90-004.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

How can I help you today?＝今天我能如何帮助你？模型为 Sonnet 4.6；快捷入口 Code＝编程，Life stuff＝生活事务，From Calendar＝来自日历；左侧一项被菜单遮住，仅末尾 rn 可见，不补完整词。菜单依次为 Add files or photos（添加文件或照片）、Take a screenshot（截屏）、Add to project（添加到项目）、Research（研究）、Web search（网页搜索，蓝色勾选）、Use style（使用样式，高亮）、Connectors（连接器）；右侧 Create & edit styles＝创建与编辑样式。日历图标 31 是界面图形。
<!-- book-editor-convergence:end -->

很多人不知道这个功能。你可以调整 Claude 回复的风格。

预设选项包括简洁、详细、学术等。你也可以创建完全自定义的风格。比如，如果你总是需要 Claude 用中文、用口语化的语气回复，设一次就行了，不用每次都在提示词里强调。

Projects（项目空间）

这是我认为被严重低估的功能。

创建一个 Project，上传你的参考文件（代码库、设计文档、PRD），之后在这个 Project 里的所有对话都能共享这些上下文。

实际用法：我为每个独立开发项目创建一个 Project，把需求文档、技术架构、API 设计全部上传。之后不管问什么问题，Claude 都自带完整的项目背景，不需要每次重新解释。

研究模式（Research Mode）

 

![Image](images/a90-005.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

Coffee and Claude time?＝喝咖啡、用 Claude 的时间到了？How can I help you today?＝今天我能如何帮助你？Sonnet 4.6 为模型名；Code＝编程，Life stuff＝生活事务，From Calendar＝来自日历；遮住的快捷入口只可见 rn，不补字。展开菜单：Add files or photos＝添加文件或照片；Take a screenshot＝截屏；Add to project＝添加到项目；Research＝研究，显示勾选。底部菜单被截图裁去，未见部分不补。
<!-- book-editor-convergence:end -->

这不是简单的"搜索"。

开启研究模式后，Claude 会自主搜索多个来源，交叉验证信息，最终生成一份带引用的研究报告。整个过程可能需要 5 到 45 分钟。

竞品分析、技术选型调研、行业趋势研究，都可以丢给它。产出的报告质量，接近一个初级分析师花半天做出来的水平。

六、高级工具：这才是 Claude 真正拉开差距的地方

基础功能让 Claude 好用，高级工具让它变成一个能独立干活的搭档。

Claude Code：目前最强的 AI 编程工具

 

不夸张。

![Image](images/a90-006.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

Claude Code v2.1.50 为版本；Welcome back!＝欢迎回来；API Usage Billing＝按 API 使用量计费；模型标识 anthropic/claude-opus-4.6[1m] 和示例工作目录 ~/work 保留。Tips for getting started＝入门提示；Run /init to create a CLAUDE.md file with…＝运行 /init 创建一个 CLAUDE.md 文件，其中……，后半由界面省略。Recent activity＝最近活动；No recent activity＝没有最近活动；/model to try Opus 4.6＝使用 /model 尝试 Opus 4.6。Try "create a util logging.py that..."＝试试「创建一个 logging.py 工具，它……」，不补例句结尾。? for shortc… 是被省略的快捷键提示；Currently using Opus 4. Opus 4.6 is our best model for coding · /model to upgrade＝当前使用 Opus 4；图中称 Opus 4.6 为其最好的编程模型，使用 /model 升级。命令行 (base) ➜ work claude 是公开界面示例，不表示本书执行了命令。
<!-- book-editor-convergence:end -->

别把 Claude Code 当代码补全工具。它能理解你整个项目，在终端里直接执行命令，是一个完整的编程代理。

它能做什么：

读取你的整个代码库，理解项目结构

直接创建文件、修改代码、运行命令

遇到报错自动诊断并修复

执行 git 操作，管理版本控制

运行测试，分析失败原因

我用 Claude Code 最深的感受是：它改变了编程的工作模式。 以前是你写代码，AI 辅助。现在是你描述需求，AI 写代码，你审查。

对于前端不熟悉但需要做全栈项目的后端开发者（比如我），Claude Code 几乎消除了前端技能的门槛。我可以用自然语言描述我想要的界面和交互，Claude Code 直接生成完整的 React 代码，并且真的能跑起来。

关于Claude Code的9条最佳实践，推荐看看这篇：

[用了 3 个月 Claude Code，这 9 条最佳实践让我少走了无数弯路](https://x.com/yanhua1010/status/2028099767968903629)

![原文嵌入帖配图](images/a90-010.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

中文标题为「9 条 Claude Code 最佳实践」，主题为上下文管理、计划模式、子代理、CLAUDE.md、并行会话、Skill（技能），署名 YANHUA。窗口里的彩色短线及代码符号属于装饰，未冒充实际源码。
<!-- book-editor-convergence:end -->

 

Claude Cowork：后台自主执行的 AI

 

![Image](images/a90-007.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

## 可见文字逐项转写及中文译文

按画面从上到下、从左到右排列：

1. **Let's knock something off your list**  
   中文：让我们完成你清单上的一件事。

2. **Cowork is an early research preview. New improvements ship frequently. Learn more or give us feedback.**  
   中文：Cowork 是一个早期研究预览版本。新的改进会频繁推出。了解更多或向我们提供反馈。  
   其中，**Learn more**（了解更多）与 **give us feedback**（向我们提供反馈）带下划线，呈链接样式。

3. **How can I help you today?**  
   中文：今天我能如何帮助你？

4. **Work in a folder**  
   中文：在文件夹中工作。

5. **+**  
   中文含义：加号。

6. **Sonnet 4.6**  
   中文：Sonnet 4.6（模型名称及版本号）。

7. **Let's go →**  
   中文：开始吧 →。

8. **Pick a task, any task**  
   中文：选一个任务，任何任务都可以。

9. **Optimize my week**  
   中文：优化我这一周的安排。

10. **Organize my screenshots**  
    中文：整理我的截图。

11. **Find insights in files**  
    中文：从文件中发现有价值的信息。

12. **Customize with plugins**  
    中文：使用插件进行自定义。
<!-- book-editor-convergence:end -->

这是 2026 年最重要的 AI 产品形态之一。

Cowork 跟你平时用的聊天式 AI 完全不一样。它在后台自己跑，是一个真正的 AI Agent。

你给它一个任务，它自己去执行。写一份报告、整理一批数据、分析一组文档。你去做别的事，它做完了通知你。

更厉害的是它能访问你的文件系统。你可以让它"看一下我桌面上的那份 Excel，把数据整理成报告"。它真的会去读取文件，处理数据，输出结果。

Claude Skills：可复用的工作流

 

![Image](images/a90-008.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

Examples＝示例；mcp-builder＝MCP 构建器；其下 SKILL.md 为技能文件，reference＝参考资料，scripts＝脚本，LICENSE.txt＝许可证文件。其余条目依次为 skill-creator（技能创建器）、algorithmic-art（算法艺术）、brand-guidelines（品牌规范）、canvas-design（画布设计）、doc-coauthoring（文档协作）、internal-comms（内部沟通）、slack-gif-creator（Slack GIF 创建器）、theme-factory（主题工厂）、web-artifacts-builder（网页产物构建器）。这些是示例目录名，没有展示内部私密通信。
<!-- book-editor-convergence:end -->

又一个用过就回不去的功能。

以前，每次你要 Claude 做一个固定格式的任务（比如"把这篇文章改写成小红书风格"），你都得重新写一遍详细的提示词。

有了 Skills，你可以把一套完整的指令封装成一个技能。下次只要一句话调用，Claude 就按照预设的流程执行。

而且 Claude 可以帮你创建 Skills。你描述你想自动化的工作流，它帮你把它变成一个可重复使用的 Skill。

Claude Code官方支持的一些skills插件：

[原文嵌入的插件推荐帖](https://x.com/yanhua1010/status/2023219530118443201)

![原文嵌入帖配图](images/a90-011.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

Installed plugins (8)＝已安装插件（8 个）。frontend-design：用于 UI/UX 实现的前端设计技能；context7：用于最新文档查询的 Upstash Context7 MCP 服务器，将源仓库中对应版本的文档和代码示例放入模型上下文；code-simplifier：在保留功能的同时，简化并改进代码的清晰度、一致性和可维护性；github：官方 GitHub MCP 服务器，用于仓库管理、创建 issue、管理拉取请求、审查代码、搜索仓库，并从 Claude Code 直接调用完整 GitHub API；code-review：使用多个专门智能体、按置信度评分的自动拉取请求审查；commit-commands：用提交、推送和创建拉取请求的简单命令简化 git 工作流；security-guidance：编辑文件时提醒潜在安全问题的钩子，包括命令注入、XSS 和不安全代码模式；feature-dev：由专门智能体负责代码库探索、架构设计和质量审查的完整功能开发流程。

Browse plugins (53)＝浏览插件（53 个）；Update marketplace (last updated 2/15/2026)＝更新市场（最近更新于 2026 年 2 月 15 日）；Remove marketplace＝移除市场；Enter to select · Esc to go back＝按回车选择，按 Esc 返回。这些为示例界面可见状态和操作提示，非本书安装结果。
<!-- book-editor-convergence:end -->

 

Cowork 插件

 

![Image](images/a90-009.jpg)

<!-- book-editor-convergence:start -->
> 本书编者原图转写与补译（AI 辅助）

Browse plugins＝浏览插件。说明：用插件提供的现成工作流扩展 Claude 执行任务的方式；自定义插件可连接公司特有的工具、数据和最佳实践。By Anthropic＝由 Anthropic 提供；Your organization＝你的组织；Personal＝个人；Search＝搜索；Install＝安装。

顶部三张裁切卡片可见说明分别为：分流工单、起草回复、升级问题并建立知识库，研究客户上下文并将其转化为……；连接临床前研究工具和数据库（文献检索、基因组分析、靶点优先排序）以……；编写 SQL、探索数据集并更快形成洞见，构建可视化和仪表板，并将原始数据转为 clea…（截断词不补全）。卡片标题未显示。

Enterprise search＝企业搜索：在一个地方搜索公司的所有工具，查找邮件、聊天、文档和 wiki 中的信息，而无需……。Finance＝财务：简化财务与会计工作流，从日记账分录、对账到财务报表 a…（后续截断）。Legal＝法务：加速内部法务团队的合同审查、保密协议分流和合规工作流；起草法律摘要，整理……。Marketing＝营销：创建内容、规划活动、分析各营销渠道表现，保持品牌声音……。Product management＝产品管理：更快编写功能规格、规划路线图、综合用户研究，向相关方同步进展并提前应对……。Productivity＝生产力：管理任务、安排一天、积累工作重要上下文的记忆，与日历、邮件及 a…（后续截断）同步。所有省略范围按原图保留，不补插件的完整说明。
<!-- book-editor-convergence:end -->

插件是 Skills 的升级版。它把多个 Skills 打包成一个完整的角色。

比如"内容写作插件"，它包含从选题、写作、编辑到排版的全部技能。你不需要一步步指导 Claude，直接告诉它"帮我写一篇关于 xxx 的文章"，它就能按照完整的工作流程独立完成。

Anthropic 已经开发了超过 10 个官方插件，覆盖法律、营销、财务、编程等领域。

七、我的实际使用建议

分享几条经过反复验证的实操建议：

1. 先从一个固定场景切入

不要试图一下子在所有工作中使用 Claude。选一个你最频繁的任务，比如写周报、写代码、做竞品分析，先在这一个场景里把 Claude 用到极致。

2. 建立你的 Project 库

为每个长期项目创建一个 Project。这是性价比最高的做法。上传一次文档，之后所有对话都自带上下文，省去大量重复说明。

3. 养成"先 Sonnet 后 Opus"的习惯

先用 Sonnet 处理，如果效果不满意，再把同样的问题扔给 Opus。这样你既能控制用量，又能确保质量。

4. 不要跟 AI 客气

很多人跟 Claude 说话像发微信："请你帮我""如果可以的话"。省掉这些。它不需要礼貌，它需要精确的指令。

"给我写一个用户认证的 REST API，Java 17，Spring Boot 3.2，JWT 鉴权，包含登录、注册、刷新 token 三个接口。"

这样的指令比"请帮我写一个用户登录功能"有效 10 倍。

5. 用 Extended Thinking 来检验重要决策

技术选型、架构设计、投资分析这类关键决策，开启 Extended Thinking。看的不是它思考过程多酷，而是推理链路里有没有漏洞。

八、一个判断标准

怎么知道你有没有真正学会用 Claude？

看你有没有把它从"问答工具"变成"工作流的一部分"。

如果你还是有问题了才打开 Claude，用完就关，那你只用了它 10% 的能力。

真正的用法是：Claude 内嵌在你的工作流程中。你写代码时 Claude Code 在终端里随时待命，你做研究时 Research Mode 自动跑，你做内容时 Skills 和 Cowork 帮你自动化重复工作。

它得像你的 IDE 一样，随时在线，随时能用。

2026 年，AI 工具已经从"凑合能用"跨到了"真能干活"的阶段。Claude 目前在这条路上跑得最远。

花时间把它学透，是今年性价比最高的投入。

如果这篇文章对你有帮助，转发给一个还没用过 Claude 的朋友。

关注我，持续分享 AI 深度使用指南和独立开发实践。 🔥
