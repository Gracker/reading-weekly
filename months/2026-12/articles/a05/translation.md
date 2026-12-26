# 为 AI 智能体编写高效工具（Writing effective tools for AI agents）

![](images/00-cover.jpg)

封面图文字：Anthropic Engineering 刊头插画，仅有「Engineering」品牌字样，无其他信息文字。

作者：Ken A（Anthropic Engineering）

发布日期：2025-09-11

来源：https://www.anthropic.com/research/writing-tools-for-agents

---

[模型上下文协议（Model Context Protocol，MCP）](https://modelcontextprotocol.io/docs/getting-started/intro) 可以让大语言模型（LLM）智能体（agents）配备可能多达数百个工具（tools），用来解决现实世界的任务。但我们如何让这些工具尽可能有效？

在这篇文章中，我们介绍自己在多种智能体式（agentic）AI 系统里提升表现时最有效的几项技术。[^1]

我们先说明你可以如何：

- 构建并测试你的工具原型（prototype）
- 创建并与智能体一起运行对你的工具的全面评估（evaluation）
- 与 Claude Code 这类智能体协作，以自动提升你的工具的表现

最后，我们以沿途识别出的、编写高质量工具的关键原则作结：

- 选择该实现（以及不该实现）的工具
- 为工具划分命名空间（namespacing），从而为功能划定清晰边界
- 从工具向智能体返回有意义的上下文（context）
- 为词元效率（token efficiency）优化工具响应
- 对工具描述和规格做提示词工程（prompt-engineering）

![](images/01.png)

原图文字中译与说明：

插画标题：「与 Claude Code 协作」。左侧是一个模拟的 Claude Code 终端面板，右侧是四个智能体标签。

终端里的对话与工具调用依次为：

> 给我写一个 Gmail MCP 服务器，然后跑 Gmail 评估。

- 搜索（Search thing!，原文如此）
- Write(file_path: gmail_mcp.py)，结果：向 gmail_mcp.py 写入 1,219 行
- 「现在让我跑一次评估！」
- Bash(python evaluate_mcp.py)，结果：评估报告（# Evaluation Report），摘要（## Summary）：准确率 17/20（85.0%），平均任务用时 15.77s；另有「+291 行（按 ctrl+r 展开）」
- 「send_email 工具里有个 bug，我来修。」
- Write(file_path: gmail_mcp.py)，结果：向 gmail_mcp.py 写入 23 行

右侧四个标签：智能体 1——正在发邮件；智能体 2——正在搜索一份报告；智能体 3——正在总结一个话题串；智能体 4——正在删除一封垃圾邮件。代码标识符、数字与文件名照原图保留。

构建评估，能让你系统性地度量工具的表现。你可以使用 Claude Code，对照这一评估自动优化你的工具。

## 什么是工具？（What is a tool?）

在计算中，确定性（deterministic）系统在给定相同输入时，每次都产生相同输出；而非确定性（non-deterministic）系统——比如智能体——即使起始条件相同，也可能生成不同的响应。

我们传统上编写软件时，是在确定性系统之间建立契约。例如，像 `getWeather(“NYC”)` 这样的函数调用，每次被调用时，都会以完全相同的方式获取纽约市的天气。

工具是一种新的软件，它反映的是确定性系统与非确定性智能体之间的契约。当用户问「今天我该带伞吗？」时，智能体可能会调用天气工具，也可能凭一般知识作答，甚至先问一个关于地点的澄清问题。偶尔，智能体还可能产生幻觉（hallucination），甚至未能领会如何使用某个工具。

这意味着，在为智能体编写软件时，要从根本上重新思考方法：不要按照我们为其他开发者或系统编写函数和 API 的方式去编写工具和 [MCP 服务器（MCP servers）](https://modelcontextprotocol.io/)，而要为智能体来设计它们。

我们的目标，是扩大智能体能够有效发挥作用的覆盖面：让它们借助工具追求多种成功策略，从而解决广泛的任务。幸运的是，根据我们的经验，对智能体最「顺手（ergonomic）」的工具，结果对人类来说也出人意料地容易领会。

## 如何编写工具（How to write tools）

在这一节，我们描述如何与智能体协作，既编写你交给它们的工具，也改进这些工具。先把工具的快速原型搭起来，并在本地测试。接下来，运行全面评估，以度量后续改动。与智能体一起工作，你可以重复「评估并改进工具」这一过程，直到智能体在现实任务上取得较强表现。

### 构建原型（Building a prototype）

如果不亲自上手，很难预料哪些工具智能体会觉得顺手、哪些不会。先把工具的快速原型搭起来。如果你使用 [Claude Code](https://www.anthropic.com/claude-code) 来编写工具（有可能一次生成，one-shot），把工具将依赖的任何软件库、API 或 SDK 的文档交给 Claude 会有帮助（其中可能包括 [MCP SDK](https://modelcontextprotocol.io/docs/sdk)）。对 LLM 友好的文档，通常可以在官方文档站点上的扁平 `llms.txt` 文件里找到（这是我们的 [API 的](https://docs.anthropic.com/llms.txt)）。

把工具包进 [本地 MCP 服务器（local MCP server）](https://modelcontextprotocol.io/docs/develop/connect-local-servers) 或 [桌面扩展（Desktop extension，DXT）](https://www.anthropic.com/engineering/desktop-extensions)，你就能在 Claude Code 或 Claude Desktop 应用里连接并测试这些工具。

要把本地 MCP 服务器连接到 Claude Code，运行 `claude mcp add <name> <command> [args...]`。

要把本地 MCP 服务器或 DXT 连接到 Claude Desktop 应用，分别前往 `Settings > Developer` 或 `Settings > Extensions`。

工具也可以直接传入 [Anthropic API](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/overview) 调用，以便做程序化测试。

自己测试这些工具，找出粗糙之处。收集用户反馈，以便对你期望这些工具所支持的用例和提示形成直觉。

### 运行评估（Running an evaluation）

接下来，你需要通过运行评估，来度量 Claude 使用你的工具的效果如何。先生成大量评估任务，并让它们扎根于真实世界的用法。我们建议与智能体协作，帮助分析你的结果，并判断如何改进工具。这一过程的端到端做法，见我们的 [工具评估手册（tool evaluation cookbook）](https://platform.claude.com/cookbook/tool-evaluation-tool-evaluation)。

![](images/02.png)

原图文字中译与说明：

柱状图，标题「Slack 工具」。纵轴为「留出测试集准确率（%）」，刻度 20、40、60、80、100。

两根柱子：「人写的 MCP 服务器」为 67.4%，「Claude 优化的 MCP 服务器」为 80.1%。

*我们内部 Slack 工具的留出测试集（held-out test set）表现*

#### 生成评估任务（Generating evaluation tasks）

有了早期原型，Claude Code 可以快速探索你的工具，并创建数十对提示与响应。提示应受到真实世界用法的启发，并基于现实的数据源和服务（例如内部知识库和微服务）。我们建议你避免过于简单或表面的「沙盒（sandbox）」环境，它们不能以足够的复杂度对工具做压力测试。较强的评估任务可能需要多次工具调用——有可能多达数十次。

以下是一些较强任务的例子：

- 安排下周与 Jane 开会，讨论我们最新的 Acme Corp 项目。附上上次项目规划会议的笔记，并预订一间会议室。
- 客户 ID 9182 报告称，他们在一次购买尝试中被收费了三次。找出所有相关日志条目，并判断是否还有其他客户受到同一问题的影响。
- 客户 Sarah Chen 刚刚提交了取消请求。准备一份挽留方案。请确定：（1）他们为什么离开，（2）什么样的挽留方案最有吸引力，（3）在提出方案之前我们应当注意的任何风险因素。

以下是一些较弱的任务：

- 安排下周与 jane@acme.corp 开会。
- 在支付日志中搜索 `purchase_complete` 和 `customer_id=9182`。
- 查找客户 ID 45892 的取消请求。

每条评估提示都应配有可核验的响应或结果。你的校验器（verifier）可以简单到对标准答案（ground truth）与采样响应做精确字符串比较，也可以高级到请 Claude 来评判响应。避免过于严格的校验器：它们会因格式、标点或同样有效的另一种表述这类并无实质区别的差异，而拒绝正确响应。

对每一对提示与响应，你还可以选择指定你期望智能体在解决该任务时调用的工具，以便度量智能体在评估期间是否成功领会了每个工具的用途。不过，因为正确解决任务可能有多条有效路径，尽量避免过度指定，或对策略过拟合。

#### 运行评估（Running the evaluation）

我们建议用直接的 LLM API 调用，以程序化方式运行评估。使用简单的智能体循环（用 `while` 循环包裹交替进行的 LLM API 调用与工具调用）：每个评估任务一个循环。每个评估智能体应得到一条任务提示，以及你的工具。

在评估智能体的系统提示（system prompt）中，我们建议指示智能体不仅输出结构化响应块（供核验），也输出推理块和反馈块。指示智能体在工具调用块和响应块之前输出这些内容，可能会通过触发思维链（chain-of-thought，CoT）行为，提高 LLM 的有效智能。

如果你用 Claude 运行评估，可以打开 [交错思考（interleaved thinking）](https://docs.anthropic.com/en/docs/build-with-claude/extended-thinking#interleaved-thinking)，以获得类似的「开箱即用」功能。这将帮助你探查智能体为何调用或不调用某些工具，并标出工具描述和规格中具体可改进之处。

除了顶层准确率，我们建议收集其他指标，例如单次工具调用和任务的总运行时间、工具调用总次数、总 token 消耗，以及工具错误。追踪工具调用，有助于揭示智能体常走的工作流，并为合并工具提供一些机会。

![](images/03.png)

原图文字中译与说明：

柱状图，标题「Asana 工具」。纵轴为「留出测试集准确率（%）」，刻度 20、40、60、80、100。

两根柱子：「人写的 MCP 服务器」为 79.6%，「Claude 优化的 MCP 服务器」为 85.7%。

*我们内部 Asana 工具的留出测试集表现*

#### 分析结果（Analyzing results）

在发现问题并提供反馈上，智能体是你有帮助的伙伴：从相互矛盾的工具描述，到低效的工具实现，再到令人困惑的工具 schema，都可以。不过请记住，智能体在反馈和响应中省略的内容，往往可能比它们写进去的更重要。LLM 并不总是 [说出它们的意思](https://www.anthropic.com/research/tracing-thoughts-language-model)。

观察你的智能体在哪里卡住或感到困惑。通读评估智能体的推理和反馈（或 CoT），以找出粗糙之处。审阅原始记录（transcript，包括工具调用和工具响应），以捕捉智能体 CoT 中没有明确描述的任何行为。要读出言外之意；记住，你的评估智能体并不一定知道正确答案和策略。

分析你的工具调用指标。大量冗余的工具调用，可能说明分页（pagination）或 token 上限参数值得调整到合适规模；大量因无效参数导致的工具错误，可能说明工具可以使用更清晰的描述或更好的例子。当我们推出 Claude 的 [网页搜索工具](https://www.anthropic.com/news/web-search) 时，我们发现 Claude 会不必要地把 `2025` 追加到该工具的 `query` 参数上，使搜索结果产生偏差，并降低了表现（我们通过改进工具描述，把 Claude 引导到了正确方向）。

### 与智能体协作（Collaborating with agents）

你甚至可以让智能体分析你的结果，并替你改进工具。只需把评估智能体的记录拼接起来，粘贴进 Claude Code。Claude 擅长分析记录，也能一次重构大量工具——例如，在做出新改动时，确保工具实现和描述保持自洽。

事实上，这篇文章里的大部分建议，都来自我们用 Claude Code 反复优化内部工具实现。我们的评估建立在内部工作区之上，镜像了内部工作流的复杂度，包括真实的项目、文档和消息。

我们依靠留出测试集，以确保没有对「训练」评估过拟合。这些测试集表明：即便超出我们用「专家」工具实现所达到的水平，我们仍能再得到额外的表现提升——无论那些工具是我们的研究人员手工编写的，还是由 Claude 自己生成的。

下一节，我们将分享从这一过程中学到的一部分。

## 编写有效工具的原则（Principles for writing effective tools）

在这一节，我们把所学提炼为几条编写有效工具的指导原则。

### 为智能体选择合适的工具（Choosing the right tools for agents）

更多工具并不总是带来更好的结果。我们观察到的一个常见错误是：工具仅仅包装现有软件功能或 API 端点——无论这些工具对智能体是否合适。这是因为，智能体相对于传统软件有不同的「可供性（affordances）」——也就是说，它们感知自己可以用这些工具采取哪些潜在行动的方式并不相同。

LLM 智能体的「上下文」有限（也就是说，它们一次能处理的信息量有上限），而计算机内存既便宜又充裕。考虑在通讯录里搜索一个联系人这项任务。传统软件程序可以高效地存储并一次处理一个联系人，检查完一个再继续下一个。

然而，如果 LLM 智能体使用的工具返回全部（ALL）联系人，然后不得不逐个 token 读完每一个，它就是在把有限的上下文空间浪费在无关信息上（想象你在通讯录里找一个联系人，却要从头到尾读每一页——也就是暴力搜索）。对智能体和人类都更好、也更自然的做法，是先跳到相关的那一页（也许按字母顺序找到它）。

我们建议构建少数经过斟酌的工具，对准与你的评估任务相匹配的具体高影响工作流，再从那里扩展。在通讯录这个例子里，你可能会选择实现 `search_contacts` 或 `message_contact` 工具，而不是 `list_contacts` 工具。

工具可以合并功能，在底层处理可能的*多个*离散操作（或 API 调用）。例如，工具可以用相关元数据来丰富工具响应，或在单次工具调用里处理经常串联在一起的多步任务。

以下是一些例子：

- 与其实现 `list_users`、`list_events` 和 `create_event` 工具，不如考虑实现一个 `schedule_event` 工具，由它查找空闲时间并安排活动。
- 与其实现 `read_logs` 工具，不如考虑实现一个 `search_logs` 工具，它只返回相关日志行以及一些周围上下文。
- 与其实现 `get_customer_by_id`、`list_transactions` 和 `list_notes` 工具，不如实现一个 `get_customer_context` 工具，一次汇总某位客户近期且相关的全部信息。

确保你构建的每个工具都有清晰、独特的用途。工具应使智能体能够以与人类大致相同的方式细分并解决任务——假设人类也能访问同样的底层资源——同时减少本会被中间输出消耗掉的上下文。

工具太多，或工具相互重叠，也可能让智能体分心，不去追求高效策略。对你要构建（或不构建）的工具做审慎、有选择的规划，可能很有回报。

### 为工具划分命名空间（Namespacing your tools）

你的 AI 智能体可能会获得数十个 MCP 服务器、以及数百个不同工具的访问权——其中包括其他开发者编写的工具。当工具在功能上重叠，或用途含糊时，智能体可能会搞不清该用哪一个。

命名空间化（把相关工具归到共同前缀下）可能有助于在大量工具之间划清边界；MCP 客户端有时会默认这样做。例如，按服务做命名空间（如 `asana_search`、`jira_search`），以及按资源做命名空间（如 `asana_projects_search`、`asana_users_search`），可以帮助智能体在正确的时间选择正确的工具。

我们发现，在前缀式与后缀式命名空间之间做选择，对我们的工具使用评估有不可忽略的影响。影响因 LLM 而异，我们鼓励你根据自己的评估来选择命名方案。

智能体可能会调用错误的工具，用错误的参数调用正确的工具，调用的工具太少，或错误地处理工具响应。通过有选择地实现那些名称反映任务自然细分的工具，你可以同时减少加载进智能体上下文的工具数量和工具描述，并把智能体式计算从智能体的上下文卸载回工具调用本身。这降低了智能体整体犯错的风险。

### 从工具返回有意义的上下文（Returning meaningful context from your tools）

同样，工具实现应当注意只把高信号信息返回给智能体。它们应优先考虑上下文相关性，而不是灵活性，并避开低层技术标识符（例如：`uuid`、`256px_image_url`、`mime_type`）。像 `name`、`image_url` 和 `file_type` 这样的字段，要更有可能直接为智能体的后续行动和响应提供信息。

智能体应对自然语言名称、术语或标识符时，成功率也往往显著高于应对晦涩标识符。我们发现，仅仅把任意的字母数字 UUID 解析为语义上更有意义、更可解释的语言（甚至是从 0 开始编号的 ID 方案），就能通过减少幻觉，显著提高 Claude 在检索任务中的精确度。

在某些情况下，智能体可能需要同时与自然语言输出和技术标识符输出打交道的灵活性，哪怕只是为了触发下游工具调用（例如，`search_user(name='jane')` → `send_message(id=12345)`）。你可以在工具中暴露一个简单的 `response_format` 枚举参数，让智能体控制工具返回 `“concise”` 还是 `“detailed”` 响应，从而两者都支持（见下方图片）。

你还可以增加更多格式，以获得更大的灵活性，类似于 GraphQL：你可以精确选择自己想接收哪些信息。下面是一个用于控制工具响应详略的 ResponseFormat 枚举示例：

```
enum ResponseFormat {
   DETAILED = "detailed",
   CONCISE = "concise"
}
```

下面是一个详细工具响应的例子（206 tokens）：

![](images/04.png)

原图文字中译与说明：

模拟的 Claude Code 终端。模型说：「我来在 Slack 里搜索最近的 bug 报告，并用详细格式查看该深入查哪些频道 ID 和话题串。」

工具调用：slack_search（MCP），参数 query 为 "bug"，sort 为 "timestamp"，sortDir 为 "desc"，limit 为 100，responseFormat 为 "detailed"。

工具结果标题：「"bug" 的搜索结果」，随后是两条结果：

== 结果 1，共 89 条 ==
频道：#dev（C1234567890）
来自：@jane.doe（U123456789）
时间：2024-01-15 10:30:45 UTC
TS：1705316445.123456
正文：登录流程里发现一个严重 bug。

== 结果 2，共 89 条 ==
频道：与 @john.smith 的私信
来自：@john.smith（U987654321）
时间：2024-01-14 15:22:18 UTC
TS：1705247738.234567
正文：问题 #123 的 bug 报告已可供审阅
文件：bug-report-123.pdf

标识符、ID、时间戳照原图保留。

*这段代码片段展示了一个详细工具响应的例子。*

下面是一个简洁工具响应的例子（72 tokens）：

![](images/05.png)

原图文字中译与说明：

模拟的 Claude Code 终端。模型说：「我来在 Slack 里搜索最近的 bug 报告，并用简洁格式尽量多读一些消息。」

工具调用：slack_search（MCP），参数 query 为 "bug"，sort 为 "timestamp"，sortDir 为 "desc"，limit 为 100，responseFormat 为 "concise"。

工具结果：搜索 "bug"（89 条结果），随后只列出两条：

1. #dev - @jane.doe：登录流程里发现一个严重 bug。[1 月 15 日]
2. 私信 - @john.smith：问题 #123 的 bug 报告已可供审阅 [1 月 14 日]

Slack 的话题串（thread）和话题回复由唯一的 `thread_ts` 标识，获取话题回复时必须用到它。`thread_ts` 以及其他 ID（`channel_id`、`user_id`）可以从 “detailed” 工具响应中取得，以便发起需要这些 ID 的进一步工具调用。“concise” 工具响应只返回话题内容，并排除 ID。在这个例子中，工具响应用了约 ⅓ 的 token。

就连你的工具响应结构——例如 XML、JSON 或 Markdown——也可能影响评估表现：没有放之四海而皆准的方案。这是因为 LLM 是按下一个 token 预测（next-token prediction）来训练的，往往在格式与训练数据相匹配时表现更好。最优响应结构会因任务和智能体而差异很大。我们鼓励你根据自己的评估，选择最好的响应结构。

### 为词元效率优化工具响应（Optimizing tool responses for token efficiency）

优化上下文的质量很重要。但优化在工具响应中返回给智能体的上下文数量，也同样重要。

我们建议，对任何可能占用大量上下文的工具响应，实现分页、范围选择、过滤和/或截断（truncation）的某种组合，并为参数设置合理的默认值。对 Claude Code，我们默认把工具响应限制在 25,000 tokens。我们预计，智能体的有效上下文长度会随时间增长，但对上下文高效的工具的需求仍会保留。

如果你选择截断响应，务必用有帮助的说明来引导智能体。你可以直接鼓励智能体采取更节省 token 的策略，例如在知识检索任务中做许多小而有针对性的搜索，而不是一次宽泛的搜索。类似地，如果某次工具调用引发错误（例如在输入校验期间），你可以对错误响应做提示词工程，清楚传达具体且可执行的改进，而不是给出含糊的错误码或堆栈跟踪。

下面是一个被截断的工具响应例子：

![](images/06.png)

原图文字中译与说明：

模拟的 Claude Code 终端。模型说：「我来找出你在 Stripe 上的全部交易，并给你一份摘要。」

工具调用：stripe_transactions_search（MCP），参数 limit 为 5000，responseFormat 为 "concise"。

工具结果：\#\# 交易搜索结果。匹配查询的交易共 2,847 笔。结果已截断，仅显示前 3 条：

| 日期       | 说明                  | 金额        | 类别    |
| ---------- | --------------------- | ----------- | ------- |
| 2024-01-15 | 来自 Acme Corp 的付款 | +$5,200.00  | 收入    |
| 2024-01-14 | 来自 TechStart 的付款 | +$3,100.00  | 收入    |
| 2024-01-13 | 来自 Cloud Co. 的付款 | +$3,100.00  | 收入    |

全部 2,847 条结果的摘要：总收入 $458,291.00；日期范围 2024 年 1 月 1 日至 1 月 15 日。

\#\# 要细化这些结果，你可以：

- 按供应商搜索：用 'transactions_search(payee: "Acme Corp")' 只看 Acme Corp 的扣费
- 按金额范围过滤：用 'transactions_search(minAmount: 1000, maxAmount: 5000)'
- 取下一页：用 'transactions_search(query: <query>, page: 2)'

*这张图展示了一个被截断的工具响应例子。*

下面是一个没有帮助的错误响应例子：

![](images/07.png)

原图文字中译与说明：

模拟的 Claude Code 终端。模型说：「好的。我来从他的资料里获取 John 的联系信息。」

工具调用：asana_user_info（MCP），参数 userId 为 "john.doe@acme.corp"。

工具结果是一段 JSON：

{
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "status": 422,
    "message": "Invalid value",
    "details": {
      "field": "userId",
      "value": "john.doe@acme.corp",
      "type": "invalid_value"
    }
  }
}

含义为「资源不存在：userId 的值无效」。字段名与取值照原图保留。

*这张图展示了一个没有帮助的工具响应例子。*

下面是一个有帮助的错误响应例子：

![](images/08.png)

原图文字中译与说明：

模拟的 Claude Code 终端。模型的话与工具调用同上一张图：asana_user_info（MCP），参数 userId 为 "john.doe@acme.corp"。

工具结果：

\# 找不到资源：'userId' 无效

\#\# 错误摘要
你对 '/api/user/info' 的请求失败了，因为 'userId' 'john.doe@acme.corp' 不存在，或者格式不对。

\#\# 有效的用户 ID
示例：
- '1928298149291729'
- '9381719375914731'

\#\# 如何解析用户 ID
- 调用 user_search()

工具截断和错误响应可以把智能体引向更节省 token 的工具使用行为（使用过滤器或分页），或给出格式正确的工具输入示例。

### 对工具描述做提示词工程（Prompt-engineering your tool descriptions）

现在我们来到改进工具最有效的方法之一：对工具描述和规格做提示词工程。因为它们会被加载进智能体的上下文，可以共同把智能体引向有效的工具调用行为。

编写工具描述和规格时，想一想你会如何向团队里的新同事描述这个工具。考虑你可能会隐式带入的上下文——专门的查询格式、小众术语的定义、底层资源之间的关系——并把它们写明白。通过清楚描述预期的输入和输出（并用严格的数据模型加以约束），来避免歧义。尤其是，输入参数应当命名得没有歧义：不要用名为 `user` 的参数，试试名为 `user_id` 的参数。

有了评估，你就可以更有把握地度量提示词工程的影响。即便是对工具描述的微小打磨，也可能带来显著改进。我们在对工具描述做了精确打磨之后，Claude Sonnet 3.5 在 [SWE-bench Verified](https://www.anthropic.com/engineering/swe-bench-sonnet) 评估上达到了最先进（state-of-the-art）表现，大幅降低了错误率，并提高了任务完成度。

工具定义的其他最佳实践，见我们的 [开发者指南（Developer Guide）](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use#best-practices-for-tool-definitions)。如果你在为 Claude 构建工具，我们也建议读一读工具如何被动态加载进 Claude 的 [系统提示](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/implement-tool-use#tool-use-system-prompt)。最后，如果你在为 MCP 服务器编写工具，[工具注解（tool annotations）](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) 有助于披露哪些工具需要开放世界访问（open-world access），或会做出破坏性变更（destructive changes）。

## 展望（Looking ahead）

要为智能体构建有效的工具，我们需要把软件开发实践从可预测的确定性模式，重新定向到非确定性模式。

通过我们在本文描述的、由评估驱动的迭代过程，我们识别出工具何以成功的一些一致模式：有效的工具被有意地、清楚地定义，审慎地使用智能体上下文，可以在多样的工作流中组合起来，并使智能体能够直观地解决现实世界的任务。

未来，我们预计智能体与世界交互的具体机制会演进——从 MCP 协议的更新，到底层 LLM 本身的升级。借助系统化、由评估驱动的方法来改进面向智能体的工具，我们可以确保：当智能体变得更有能力时，它们使用的工具也会与之同步演进。

## 致谢

本文由 Ken A 撰写，并得到研究（Barry Zhang、Zachary Witten、Daniel Jiang、Matt Bell、Maggie Vo）、MCP（Theodora Chu、John Welsh、David Soria Parra、Adam Jones）、产品工程（Santiago Seira）、市场（Molly Vorwerck）、设计（Drew Roper）与应用 AI（Christian Ryan、Alexander Bricken）各位同事的宝贵贡献。

[^1]: 除训练底层 LLM 本身之外。
