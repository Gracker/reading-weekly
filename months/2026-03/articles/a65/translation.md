# 智能体软件工程

![Article cover](images/a65-001.png)

注意：本文讨论的是构建自己的智能体（智能体软件工程），而不是使用编码智能体。

到目前为止，你可能已经使用过几个智能体，或者至少听说过Claude Code、Codex 或 OpenClaw。你是否曾好奇要如何构建自己的呢？

大多数人认为智能体是循环中的提示+工具。这是一个合理的假设，但不是生产架构。

你的智能体在需要知道与谁交谈、保持状态、处理并发请求、执行敏感操作以及应对失败的工具调用时，就不再是一个“LLM+工具”，而是变成了一个分布式系统。

构建智能体是容易的部分。有 75 个框架可以帮助你做到这一点。难的是运行时：围绕智能体的一整套运行支撑，让它能在真实环境中工作。这就是所谓的智能体软件工程的核心内容。

## 构建。服务。连接。

这是我认为发布智能体软件的方式。

构建智能体。定义模型、工具、知识库、记忆、存储和护栏。这是大多数框架提供的层次。

将其作为API服务。用户范围、会话范围，水平可扩展。添加持久存储、流式传输、后台执行、重试语义。大多数智能体产品就卡在这里。不是因为智能体本身不工作，而是因为它缺乏可靠的规模化运行所需的基础设施。

将它连接到用户所在的地方。你的产品，Slack、Discord、MCP，无论何处。笔记本中的智能体是一个实验。在用户使用的地方的智能体则是一个产品。

## 智能体软件的6大支柱

构建智能体是人工智能工程。在生产环境中运行则是软件工程。两者共同构成了智能体软件工程：将智能体作为生产服务进行构建、运行和扩展的实践。

以下是支撑它的六根支柱：

持久运行能力。智能体进行多步推理，工具调用可能超时，执行也可能半途失败。如果你的智能体在一个共 15 步的流程中于第 12 步崩溃，重新启动可能会重复副作用或丢失关键上下文。智能体软件需要暂停、恢复、检查点和优雅地恢复。持久运行能力会将失败转化为恢复，而不是全面重启。

隔离。智能体软件同时为成千上万的用户服务。每位用户需要自己的会话、自己的记忆和自己的上下文。随每次请求附带`user_id`非常简单。隔离智能体触及的每项资源才是工程挑战所在。你的数据库、你的向量存储、你的模型提供商，都需要尊重用户的边界。一个缺失的过滤器就可能造成数据泄露。

治理。能够行动的智能体也可能造成损害。查询记录是无害的。删除记录或发出退款需要批准。智能体软件需要分层授权：哪些可以自动运行，哪些需要人工审批，哪些需要管理员确认。目前，大多数智能体在最少监督的情况下自动执行。随着它们变得越来越有能力，治理将成为产品本身。

持久化。没有持久存储的智能体无法学习，无法构建上下文，也无法改进。我们需要将会话、记忆和知识存储在数据库中。持久状态是将聊天机器人转变为产品的关键。每一次对话都会让下一次对话更好。

规模扩展。一千名用户同时请求你的智能体。请求排队，你可能会触碰模型速率限制，工具调用会争夺资源。传统服务会调用自己的后端。而Agentic软件则调用外部模型API和第三方工具，这意味着你需要继承它们的速率限制、延迟和停机时间。扩展Agentic软件意味着围绕你不控制的依赖进行扩展。

可组合性。当一个智能体是一个服务时，其他智能体可以调用它。你的前端可以调用它。你的Slack机器人可以调用它。MCP客户端可以发现它。它成为你架构中的一个构建块，并且每一种新的集成都变成标准的API调用。这就是单智能体工具如何转变为多智能体系统的。

这一切都不是新的。我们已经构建可靠的分布式系统数十年了。只是人工智能行业还没有把这些经验教训带过来，我们在每一次失败部署中都能感受到这一点。

## 从理论到实践

就像往常一样，我带来了代码。下面就介绍今天如何开始构建自己的智能体服务。

```bash
# 1. Clone the repo
git clone \
    https://github.com/agno-agi/agentos-docker-template.git \
    agentos

cd agentos

# 2. Set your model provider key
cp example.env .env
# Edit .env and add OPENAI_API_KEY

# 3. Start the application
docker compose up -d --build

# 4. Load documents for the knowledge agent
docker exec -it agentos-api python -m agents.knowledge_agent
```

这将为你提供一个包含持久存储（Postgres）的服务容器，两个启动智能体（一个使用Agentic RAG的知识智能体和一个MCP智能体用于外部工具使用），以及你可以从任何地方连接的REST API。

我使用 Docker 来实现这个模板，因为 Docker 可以运行在任何地方：你的笔记本电脑、AWS、GCP、Azure、Railway。你在本地开发的同一个容器就是你部署到生产环境的容器。[README](https://github.com/agno-agi/agentos-docker-template) 文件涵盖了你需要的一切来开始使用。

运行服务后：

打开 http://localhost:8000/docs 查看您的API。

连接到[os.agno.com](https://os.agno.com/)的网络界面，您可以在那里与您的智能体聊天、追踪运行情况、管理知识、创建计划并批准敏感工具调用。一个适用于您智能体软件的界面。

<video controls src="media/embedded-video-01.mp4"></video>

[作者原始嵌入演示视频](media/embedded-video-01.mp4)



添加自己的智能体只需几行Python代码和重启。通过一行代码更改即可交换模型。从100多个集成中添加工具。这是一个起点。阅读[Agno文档](https://docs.agno.com/introduction)以了解更多信息。

## 治理与信息征询

大多数智能体在最小的监督或可审计性下运行工具调用。实际上，我们需要分层授权：

自由运行的工具

需要用户批准的工具

需要管理员批准的工具

智能体也需要主动提问（通常称为信息征询）。Claude Code 团队分享了[一篇关于 Claude 使用的AskUserQuestion 工具的文章](https://x.com/trq212/status/2027463795355095314)。

这在Agno中可用作`UserFeedbackTools`。这是一个客服智能体，可以自由查询订单，在需要更多信息时向客户提出结构化问题，并在发出退款前等待用户批准：

```python
support = Agent(
    id="support",
    name="Support",
    model=OpenAIResponses(id="gpt-5.2"),
    db=agent_db,
    tools=[
        lookup_order,             # auto-execute
        search_help_docs,         # auto-execute
        issue_refund,             # requires user confirmation
        UserFeedbackTools(),      # structured questions
    ],
    instructions=instructions,
    enable_agentic_memory=True,
)
```

看看当顾客要求退款时会发生什么。

智能体自行查询订单，无需额外批准。

然后它到达一个决策点：顾客为什么想要退款？

它不是猜测，而是提出一个结构化的明确问题：是否为缺陷品、错误商品或更改了心意。

客户选择了其中一个。现在智能体呼叫退款工具，但由于退款会有实际后果，它会暂停以获取用户批准。

一旦批准，智能体将运行退款工具。

一次对话中的三个自主行动层级。您可以在[这里查看完整代码](https://github.com/agno-agi/demo/tree/main/agents/support)。

<video controls src="media/embedded-video-02.mp4"></video>

[作者原始嵌入演示视频](media/embedded-video-02.mp4)



智能体知道何时行动、何时提问以及何时等待。这就是治理在实际中的表现。运行时必须支持所有三种模式，并且它们之间的转换需要自然流畅。

注意：UI上的审批流程正在积极开发中。退款应等待管理员审批，而非用户审批。此功能已在SDK中实现，但尚未在UI中实现。本周将修复此问题。

## 智能体是分布式系统

[5个层次](https://x.com/ashpreetbedi/status/2024885969250394191)描述了智能体软件在能力（和复杂性）上的增长。[7大罪](https://x.com/ashpreetbedi/status/2026708881972535724)描述了它们在生产中失败的方式。6大支柱则说明了如何正确构建它们。

三者传递着同一个信息：智能体软件工程是一门学科。那些早早理解这一点的团队将会推出优秀的产品。那些继续将智能体视为脚本的团队将继续偏离目标。

克隆仓库。构建你的第一个智能体。将其部署到你的用户所在的地方。

## 链接

[Agno 文档](https://docs.agno.com/)

[Agno Github](https://github.com/agno-agi/agno)

[AgentOS 模板](https://docs.agno.com/deploy)

[AgentOS Docker 模板](https://github.com/agno-agi/agentos-docker-template)
