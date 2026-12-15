![memU 横幅](images/a69-003.png)

**本书编者 · 原图转写与补译（AI 辅助）**

memU，让 AI 真正记住你。


<div align="center">

# memU

### 面向 AI 智能体的全天候主动记忆

[![PyPI 版本](images/a69-009.svg)](https://badge.fury.io/py/memu-py)
[![许可证 Apache 2.0](images/a69-011.svg)](https://opensource.org/licenses/Apache-2.0)
[![Python 3.13+](images/a69-018.svg)](https://www.python.org/downloads/)
[![Discord](images/a69-010.svg)](https://discord.gg/memu)
[![Twitter](images/a69-012.svg)](https://x.com/memU_ai)

<a href="https://trendshift.io/repositories/17374" target="_blank"><img src="images/a69-006.svg" alt="NevaMind-AI%2FmemU | Trendshift" style="width: 250px; height: 55px;" width="250" height="55"/></a>

**[English](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/readme/README_en.md) | [中文](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/readme/README_zh.md) | [日本語](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/readme/README_ja.md) | [한국어](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/readme/README_ko.md) | [Español](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/readme/README_es.md) | [Français](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/readme/README_fr.md)**

</div>

---

memU 是为**全天候主动工作的智能体**打造的记忆框架。
它适合长期运行，能大幅**降低智能体始终在线所需的大语言模型 token 成本**，让持续运行、不断演进的智能体可以用于生产系统。
memU **持续捕捉并理解用户意图**。即使没有收到指令，智能体也能判断你接下来要做什么，并自行采取行动。

---

## 🤖 [OpenClaw（Moltbot、Clawdbot）的替代方案](https://github.com/NevaMind-AI/memUBot)

<img width="100%" src="images/a69-015.png" />

**本书编者 · 原图转写与补译（AI 辅助）**

到 https://memu.bot/ 下载并运行。全天候主动智能体，始终在线，具备长期记忆，以意图驱动，本地优先，不被动等待指令。


**[memU Bot](https://github.com/NevaMind-AI/memUBot)** 现已开源。这是面向企业的 OpenClaw，也是能记住一切、主动帮你做事的 AI 助手。

- **下载即用，容易上手**。一键安装，用时不到 3 分钟。
- 建立长期记忆，**理解用户意图**，全天候主动行动。
- 缩短上下文，**降低大语言模型的 token 成本**，用量约为同类使用场景的 1/10。

[在 memu.bot 试用](https://memu.bot) · [在 GitHub 上查看 memUBot 源码](https://github.com/NevaMind-AI/memUBot)

---

## 🗃️ 记忆即文件系统，文件系统即记忆

memU 像管理**文件系统**那样管理记忆。记忆有结构、有层次，随时都能读取。

| 文件系统 | memU 记忆 |
|---------|----------|
| 📁 文件夹 | 🏷️ 类别（自动组织的主题） |
| 📄 文件 | 🧠 记忆条目（提取的事实、偏好、技能） |
| 🔗 符号链接 | 🔄 交叉引用（关联的记忆相互链接） |
| 📂 挂载点 | 📥 资源（对话、文档、图像） |

**这样做有什么用？**
- **像浏览目录一样查找记忆**。从宽泛的类别逐层找到具体事实。
- **随时挂载新知识**。对话和文档立刻变成可查询的记忆。
- **把各种信息关联起来**。记忆相互引用，形成知识图谱。
- **持久保存，方便迁移**。可以像处理文件一样导出、备份和转移记忆。

```
memory/
├── preferences/
│   ├── communication_style.md
│   └── topic_interests.md
├── relationships/
│   ├── contacts/
│   └── interaction_history/
├── knowledge/
│   ├── domain_expertise/
│   └── learned_skills/
└── context/
    ├── recent_conversations/
    └── pending_tasks/
```

**本书编者 · 示例补译（AI 辅助）**

目录树以记忆为根。偏好包括沟通风格和感兴趣的话题。关系包括联系人和互动历史。知识包括领域专长和学到的技能。上下文包括最近的对话和待办任务。


文件系统把原始字节组织成有序的数据。memU 也把原始交互整理成**结构清晰、可以搜索、能供智能体主动使用的知识**。

---

## ⭐️ 给项目点个星

<img width="100%" src="images/a69-020.gif" />
如果你觉得 memU 有用或有趣，欢迎在 GitHub 上给我们点颗星 ⭐️，非常感谢！

**本书编者 · 原图转写与补译（AI 辅助）**

NevaMind-AI / memU 的简介为「面向大语言模型和 AI 智能体的记忆基础设施」。演示中显示 24 人关注、172 次派生。鼠标点击「加星 2.9k」后，按钮变为「已加星 2.9k」，最后出现「这里」的手势提示。数字来自演示录屏。


---


## ✨ 核心能力

| 能力 | 描述 |
|------|------|
| 🤖 **全天候主动智能体** | 记忆智能体始终在线，在后台持续工作，永不休眠，也永不遗忘 |
| 🎯 **捕捉用户意图** | 自动理解用户的目标、偏好和上下文，跨会话记住这些信息 |
| 💰 **节省成本** | 缓存已经得出的结论，避免重复调用大语言模型，降低长期运行的 token 成本 |
---

## 🔄 主动记忆工作原理

```bash

cd examples/proactive
python proactive.py

```

---

### 主动记忆的生命周期
```
┌──────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                         USER QUERY                                               │
└──────────────────────────────────────────────────────────────────────────────────────────────────┘
                 │                                                           │
                 ▼                                                           ▼
┌────────────────────────────────────────┐         ┌────────────────────────────────────────────────┐
│         🤖 MAIN AGENT                  │         │              🧠 MEMU BOT                       │
│                                        │         │                                                │
│  Handle user queries & execute tasks   │  ◄───►  │  Monitor, memorize & proactive intelligence   │
├────────────────────────────────────────┤         ├────────────────────────────────────────────────┤
│                                        │         │                                                │
│  ┌──────────────────────────────────┐  │         │  ┌──────────────────────────────────────────┐  │
│  │  1. RECEIVE USER INPUT           │  │         │  │  1. MONITOR INPUT/OUTPUT                 │  │
│  │     Parse query, understand      │  │   ───►  │  │     Observe agent interactions           │  │
│  │     context and intent           │  │         │  │     Track conversation flow              │  │
│  └──────────────────────────────────┘  │         │  └──────────────────────────────────────────┘  │
│                 │                      │         │                    │                           │
│                 ▼                      │         │                    ▼                           │
│  ┌──────────────────────────────────┐  │         │  ┌──────────────────────────────────────────┐  │
│  │  2. PLAN & EXECUTE               │  │         │  │  2. MEMORIZE & EXTRACT                   │  │
│  │     Break down tasks             │  │   ◄───  │  │     Store insights, facts, preferences   │  │
│  │     Call tools, retrieve data    │  │  inject │  │     Extract skills & knowledge           │  │
│  │     Generate responses           │  │  memory │  │     Update user profile                  │  │
│  └──────────────────────────────────┘  │         │  └──────────────────────────────────────────┘  │
│                 │                      │         │                    │                           │
│                 ▼                      │         │                    ▼                           │
│  ┌──────────────────────────────────┐  │         │  ┌──────────────────────────────────────────┐  │
│  │  3. RESPOND TO USER              │  │         │  │  3. PREDICT USER INTENT                  │  │
│  │     Deliver answer/result        │  │   ───►  │  │     Anticipate next steps                │  │
│  │     Continue conversation        │  │         │  │     Identify upcoming needs              │  │
│  └──────────────────────────────────┘  │         │  └──────────────────────────────────────────┘  │
│                 │                      │         │                    │                           │
│                 ▼                      │         │                    ▼                           │
│  ┌──────────────────────────────────┐  │         │  ┌──────────────────────────────────────────┐  │
│  │  4. LOOP                         │  │         │  │  4. RUN PROACTIVE TASKS                  │  │
│  │     Wait for next user input     │  │   ◄───  │  │     Pre-fetch relevant context           │  │
│  │     or proactive suggestions     │  │  suggest│  │     Prepare recommendations              │  │
│  └──────────────────────────────────┘  │         │  │     Update todolist autonomously         │  │
│                                        │         │  └──────────────────────────────────────────┘  │
└────────────────────────────────────────┘         └────────────────────────────────────────────────┘
                 │                                                           │
                 └───────────────────────────┬───────────────────────────────┘
                                             ▼
                              ┌──────────────────────────────┐
                              │     CONTINUOUS SYNC LOOP     │
                              │  Agent ◄──► MemU Bot ◄──► DB │
                              └──────────────────────────────┘
```

**本书编者 · 示例补译（AI 辅助）**

**主动记忆的生命周期**

用户发来问题后，主智能体负责处理请求、执行任务。MemU Bot 同时监测交互，记录信息，主动判断用户可能需要什么。两者双向协作。

1. 主智能体接收用户输入，解析问题、理解上下文和意图。输入流向 MemU Bot，后者监测输入与输出，观察智能体的互动、跟踪对话进程。
2. 主智能体规划和执行，拆分任务、调用工具、检索数据并生成回应。MemU Bot 记录洞察、事实和偏好，提取技能与知识，更新用户画像，向主智能体注入记忆。
3. 主智能体把答案或结果交给用户，继续对话。回应流向 MemU Bot，后者预测用户意图、预判下一步，识别即将出现的需求。
4. 主智能体进入下一轮，等待用户输入或主动建议。MemU Bot 在后台预取相关上下文、准备建议、自行更新待办清单，并把建议送回主智能体。

同步循环持续运行。智能体与 MemU Bot 双向交换信息，MemU Bot 与数据库也双向交换信息。


---

## 🎯 主动应用场景

### 1. **信息推荐**
*智能体跟踪用户的兴趣，主动推荐相关内容。*
```python
# User has been researching AI topics
MemU tracks: reading history, saved articles, search queries

# When new content arrives:
Agent: "I found 3 new papers on RAG optimization that align with
        your recent research on retrieval systems. One author
        (Dr. Chen) you've cited before published yesterday."

# Proactive behaviors:
- Learns topic preferences from browsing patterns
- Tracks author/source credibility preferences
- Filters noise based on engagement history
- Times recommendations for optimal attention
```

**本书编者 · 示例补译（AI 辅助）**

用户一直在研究 AI 话题。MemU 跟踪阅读历史、收藏文章和搜索记录。

有新内容时，智能体说「我找到了 3 篇关于 RAG 优化的新论文，和你最近对检索系统的研究方向很契合。你以前引用过其中一位作者陈博士的论文。陈博士昨天发表了新作。」

智能体会从浏览习惯中学习用户的话题偏好，跟踪用户信任哪些作者和来源，根据以往的互动过滤噪声，并挑选用户最有精力关注推荐的时机。


### 2. **邮件管理**
*智能体学习沟通习惯，处理日常邮件。*
```python
# MemU observes email patterns over time:
- Response templates for common scenarios
- Priority contacts and urgent keywords
- Scheduling preferences and availability
- Writing style and tone variations

# Proactive email assistance:
Agent: "You have 12 new emails. I've drafted responses for 3 routine
        requests and flagged 2 urgent items from your priority contacts.
        Should I also reschedule tomorrow's meeting based on the
        conflict John mentioned?"

# Autonomous actions:
✓ Draft context-aware replies
✓ Categorize and prioritize inbox
✓ Detect scheduling conflicts
✓ Summarize long threads with key decisions
```

**本书编者 · 示例补译（AI 辅助）**

MemU 长期观察邮件往来，了解常见情形的回复模板、优先联系人、紧急关键词、日程偏好和空闲时间，以及行文风格和语气的变化。

智能体说「你有 12 封新邮件。我已经为 3 个常规请求起草了回复，还标出了优先联系人发来的 2 件急事。约翰提到了时间冲突，要不要我顺便改一下明天的会议时间？」

它可以自行结合上下文起草回复，给邮件分类并排出优先级，发现日程冲突，还可以梳理长邮件往来并提炼关键决定。


### 3. **交易与金融监测**
*智能体跟踪市场情况和用户的投资行为。*
```python
# MemU learns trading preferences:
- Risk tolerance from historical decisions
- Preferred sectors and asset classes
- Response patterns to market events
- Portfolio rebalancing triggers

# Proactive alerts:
Agent: "NVDA dropped 5% in after-hours trading. Based on your past
        behavior, you typically buy tech dips above 3%. Your current
        allocation allows for $2,000 additional exposure while
        maintaining your 70/30 equity-bond target."

# Continuous monitoring:
- Track price alerts tied to user-defined thresholds
- Correlate news events with portfolio impact
- Learn from executed vs. ignored recommendations
- Anticipate tax-loss harvesting opportunities
```

**本书编者 · 示例补译（AI 辅助）**

MemU 从以往的交易决定中了解用户的风险承受能力，学习用户偏好的行业和资产类别、对市场事件的反应方式，以及触发投资组合再平衡的条件。

智能体的主动提醒示例为「NVDA 盘后下跌了 5%。根据以往的行为，科技股回调超过 3% 时你通常会买入。按目前的配置，在维持股票和债券 70/30 目标比例的情况下，你还可以增加 2,000 美元的风险敞口。」

持续监测包括跟踪按用户阈值触发的价格提醒，把新闻事件与投资组合受到的影响联系起来，比较用户执行和忽略了哪些建议并从中学习，以及预判通过实现投资亏损抵税的机会。



...

---

## 🗂️ 分层记忆架构

MemU 的三层系统既支持**响应用户查询**，也支持**主动加载上下文**。

<img width="100%" alt="structure" src="images/a69-021.png" />

**本书编者 · 原图转写与补译（AI 辅助）**

**memU 统一多模态记忆框架**

- 资源层包括对话、图片（JPG）、视频（MOV）、音频（WAV）和文档（DOC）。
- 从资源中提取记忆条目，进入记忆条目层。这里有情景记忆、语义记忆、感官记忆、程序性记忆等。
- 对记忆条目聚类，形成记忆类别层的文件。图中用 .md 文件表示个人资料、习惯和事件。

**对话**

用户说「我不是意大利人。我想从头学做意大利面。我喜欢口感偏硬的面，也喜欢以番茄为底、番茄味浓郁的肉酱。能一步一步教我吗？」

助手回答「用 00 号面粉加少量粗粒小麦粉做口感偏硬的新鲜意面。充分揉面、醒面，短时间煮一下，再搭配慢炖的牛肉酱。酱汁用罐装番茄，糖尽量少放，不加乳制品，让番茄味更浓。」

**图中列举的条目**

- 个人资料写着「用户不是意大利人」「用户是一名交易员」。
- 习惯写着「用户偏爱口感偏硬的意面」「用户喜欢抹茶拿铁」。
- 事件写着「用户在 2025 年 6 月 12 日和她的朋友约翰去徒步了」。
- 偏好写着「用户最喜欢的颜色是蓝色」。


| 层级 | 响应式使用 | 主动使用 |
|------|-----------|----------|
| **资源层** | 直接访问原始数据 | 在后台留意新出现的模式 |
| **条目层** | 有针对性地检索事实 | 从正在进行的交互中实时提取信息 |
| **类别层** | 查看内容概览 | 为预判需求自动汇集上下文 |

**主动记忆的好处**
- **自动分类**。新记忆会自动按主题归类。
- **发现规律**。系统识别反复出现的主题。
- **预测上下文**。预判接下来会用到什么信息。

---

## 🚀 快速开始

### 选项 1　云端版

立即体验主动记忆。

👉 **[memu.so](https://memu.so)** - 提供 7×24 持续学习的托管服务

如需部署支持自定义主动工作流的企业版本，请联系 **info@nevamind.ai**。

#### 云端 API（v3）

| 基础 URL | `https://api.memu.so` |
|----------|----------------------|
| 认证 | `Authorization: Bearer YOUR_API_KEY` |

| 方法 | 端点 | 描述 |
|------|------|------|
| `POST` | `/api/v3/memory/memorize` | 注册持续学习任务 |
| `GET` | `/api/v3/memory/memorize/status/{task_id}` | 检查实时处理状态 |
| `POST` | `/api/v3/memory/categories` | 列出自动生成的类别 |
| `POST` | `/api/v3/memory/retrieve` | 查询记忆（支持主动上下文加载） |

📚 **[完整 API 文档](https://memu.pro/docs#cloud-version)**

---

### 选项 2　自行部署

#### 安装
```bash
pip install -e .
```

#### 基础示例

> **运行要求**为 Python 3.13+ 和 OpenAI API 密钥。

**测试持续学习**（使用内存）
```bash
export OPENAI_API_KEY=your_api_key
cd tests
python test_inmemory.py
```

**测试持久化存储**（使用 PostgreSQL）
```bash
# Start PostgreSQL with pgvector
docker run -d \
  --name memu-postgres \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=memu \
  -p 5432:5432 \
  pgvector/pgvector:pg16

# Run continuous learning test
export OPENAI_API_KEY=your_api_key
cd tests
python test_postgres.py
```

**本书编者 · 示例补译（AI 辅助）**

先启动带 pgvector 的 PostgreSQL，再运行持续学习测试。


两个示例都演示了**主动记忆的工作流程**。
1. **持续读入**。依次处理多个文件。
2. **自动提取**。即时创建记忆。
3. **主动检索**。结合上下文呈现记忆。

查看 [`tests/test_inmemory.py`](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/tests/test_inmemory.py) 和 [`tests/test_postgres.py`](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/tests/test_postgres.py) 了解实现细节。

---

### 自定义大语言模型和嵌入模型服务商

除了 OpenAI，MemU 也支持自定义大语言模型和嵌入模型服务商。可以通过 `llm_profiles` 配置。
```python
from memu import MemUService

service = MemUService(
    llm_profiles={
        # Default profile for LLM operations
        "default": {
            "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
            "api_key": "your_api_key",
            "chat_model": "qwen3-max",
            "client_backend": "sdk"  # "sdk" or "http"
        },
        # Separate profile for embeddings
        "embedding": {
            "base_url": "https://api.voyageai.com/v1",
            "api_key": "your_voyage_api_key",
            "embed_model": "voyage-3.5-lite"
        }
    },
    # ... other configuration
)
```

**本书编者 · 示例补译（AI 辅助）**

大语言模型操作使用默认配置，客户端后端可选「sdk」或「http」。嵌入模型使用单独的配置。末尾省略了其他配置项。


---

### OpenRouter 集成

MemU 支持把 [OpenRouter](https://openrouter.ai) 设为模型服务商。通过一个 API 就能访问多家大语言模型服务商。

#### 配置
```python
from memu import MemoryService

service = MemoryService(
    llm_profiles={
        "default": {
            "provider": "openrouter",
            "client_backend": "httpx",
            "base_url": "https://openrouter.ai",
            "api_key": "your_openrouter_api_key",
            "chat_model": "anthropic/claude-3.5-sonnet",  # Any OpenRouter model
            "embed_model": "openai/text-embedding-3-small",  # Embedding model
        },
    },
    database_config={
        "metadata_store": {"provider": "inmemory"},
    },
)
```

**本书编者 · 示例补译（AI 辅助）**

聊天模型可以换成任意 OpenRouter 模型，下面一项指定嵌入模型。


#### 环境变量

| 变量 | 描述 |
|------|------|
| `OPENROUTER_API_KEY` | 从 [openrouter.ai/keys](https://openrouter.ai/keys) 获取的 OpenRouter API 密钥 |

#### 支持的功能

| 功能 | 状态 | 备注 |
|------|------|------|
| 聊天补全 | 支持 | 适用于任何 OpenRouter 聊天模型 |
| 嵌入 | 支持 | 通过 OpenRouter 使用 OpenAI 嵌入模型 |
| 视觉 | 支持 | 使用支持视觉的模型（如 `openai/gpt-4o`） |

#### 运行 OpenRouter 测试
```bash
export OPENROUTER_API_KEY=your_api_key

# Full workflow test (memorize + retrieve)
python tests/test_openrouter.py

# Embedding-specific tests
python tests/test_openrouter_embedding.py

# Vision-specific tests
python tests/test_openrouter_vision.py
```

**本书编者 · 示例补译（AI 辅助）**

三个命令依次测试完整的写入与检索流程、嵌入功能和视觉功能。


查看 [`examples/example_4_openrouter_memory.py`](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/examples/example_4_openrouter_memory.py) 获取完整示例。

---

## 📖 核心 API

### `memorize()` 持续学习流程

实时处理输入，立即更新记忆。

<img width="100%" alt="memorize" src="images/a69-016.png" />

**本书编者 · 原图转写与补译（AI 辅助）**

**写入记忆**。从资源层提取信息，形成记忆条目。条目经过合并、冲突更新和衰减，进入记忆类别层的文件。

**对话**

用户说「朋友约翰邀我本周日去徒步，可我平时不太徒步，不知道怎么准备。能告诉我该买哪些装备，有什么安全事项需要注意吗？」

助手回答「当天往返的徒步要带上这些东西。

- 舒适的徒步鞋，别穿全新的鞋
- 小背包（15–25 升）
- 1–2 升水
- 零食（能量棒、坚果）
- 方便分层穿的轻便衣物和雨衣
- 存有离线地图的手机和充电宝

安全方面要留意这几点。

- 查看天气
- 把计划告诉别人
- 选一条容易走的路线
- 控制节奏，常喝水
- 天黑前往回走

记住一个基本原则，鞋要合适，水要够，别太勉强自己。」

**提取的条目与 .md 分类文件**

- 对话 → 事件。「用户将于 2025 年 6 月 12 日和她的朋友约翰去徒步。」
- 对话 → 习惯。「用户不常徒步。」
- 对话 → 装备。「用户没有徒步装备。」
- 音频 → 事件。「用户的朋友安娜在 6 月 15 日晚上办生日聚会，用户已答应参加。」
- 文档（PPT、PDF、XLS）→ 工作。「用户所在公司的营收在 2025 年 9 月比上月增长了 8%。」

两条事件都指向事件文件。习惯、装备和工作各自指向相应文件。


```python
result = await service.memorize(
    resource_url="path/to/file.json",  # File path or URL
    modality="conversation",            # conversation | document | image | video | audio
    user={"user_id": "123"}             # Optional: scope to a user
)

# Returns immediately with extracted memory:
{
    "resource": {...},      # Stored resource metadata
    "items": [...],         # Extracted memory items (available instantly)
    "categories": [...]     # Auto-updated category structure
}
```

**本书编者 · 示例补译（AI 辅助）**

资源可以是文件路径或网址。模态可选对话、文档、图片、视频或音频。还可以把范围限定到某位用户。调用立即返回提取的记忆，包括已存储的资源元数据、可立即使用的记忆条目和自动更新的类别结构。


**主动记忆功能**
- 处理无延迟，记忆立即可用。
- 自动分类，无须人工打标签。
- 与已有记忆交叉引用，找出规律。

### `retrieve()` 两种检索模式

MemU 既能**主动加载上下文**，也能**响应查询**。

<img width="100%" alt="retrieve" src="images/a69-019.png" />

**本书编者 · 原图转写与补译（AI 辅助）**

**检索记忆**

1. 改写查询。把「有什么推荐吗？」和上下文（图中用「xxx」表示前面的四条消息）合起来，得到「推荐几部目前正在影院上映的电影」。
2. 检索记忆。记忆类别层列出事件、偏好、习惯三类 .md 文件，图中高亮的是「偏好」。
3. 合并上下文。检索到的内容是「用户喜欢喜剧电影」。


#### 基于 RAG 的检索 (`method="rag"`)

借助嵌入向量快速、**主动地汇集上下文**。

- ✅ **即时获取上下文**。不到一秒就能呈现记忆。
- ✅ **后台监测**。可以持续运行，不产生大语言模型调用费用。
- ✅ **相似度评分**。自动识别最相关的记忆。

#### 基于 LLM 的检索 (`method="llm"`)

在复杂的上下文中，通过**深入推理预判需求**。

- ✅ **预测意图**。在用户提问前，大语言模型就能推断用户的需求。
- ✅ **动态调整查询**。随着上下文变化自动改进搜索。
- ✅ **提前结束**。收集到足够的上下文后就停止。

#### 对比

| 比较项 | RAG（快速获取上下文） | LLM（深入推理） |
|------|------------------|----------------|
| **速度** | ⚡ 毫秒级 | 🐢 秒级 |
| **成本** | 💰 仅嵌入计算 | 💰💰 大语言模型推理 |
| **主动使用** | 持续监控 | 触发式上下文加载 |
| **最适合** | 实时建议 | 复杂预测 |

#### 用法
```python
# Proactive retrieval with context history
result = await service.retrieve(
    queries=[
        {"role": "user", "content": {"text": "What are their preferences?"}},
        {"role": "user", "content": {"text": "Tell me about work habits"}}
    ],
    where={"user_id": "123"},  # Optional: scope filter
    method="rag"  # or "llm" for deeper reasoning
)

# Returns context-aware results:
{
    "categories": [...],     # Relevant topic areas (auto-prioritized)
    "items": [...],          # Specific memory facts
    "resources": [...],      # Original sources for traceability
    "next_step_query": "..." # Predicted follow-up context
}
```

**本书编者 · 示例补译（AI 辅助）**

这次主动检索带有上下文历史，两个问题依次为「他们有什么偏好？」和「说说工作习惯」。可以按用户筛选，也可以把方法改为 `llm` 做更深入的推理。返回值包括自动排定优先级的相关主题、具体的记忆事实、可供追溯的原始来源，以及预测的后续查询上下文。


**主动筛选**。用 `where` 限定持续监测的范围。
- `where={"user_id": "123"}` 只关注特定用户的上下文。
- `where={"agent_id__in": ["1", "2"]}` 用于多智能体协作。
- 省略 `where` 可感知全局上下文。

---

## 💡 主动记忆的应用场景

### 示例 1　不断学习的助手

助手能从每次交互中持续学习，用户无须明确要求它记住什么。
```bash
export OPENAI_API_KEY=your_api_key
python examples/example_1_conversation_memory.py
```

**主动行为**
- 从用户随口提到的事情中自动提取偏好。
- 根据互动模式建立关系模型。
- 在以后的对话中提供相关上下文。
- 按照学到的偏好调整沟通风格。

**最适合**个人 AI 助手、能记住用户的客服系统和社交聊天机器人。

---

### 示例 2　自我改进的智能体

智能体从执行日志中学习，主动提出优化建议。
```bash
export OPENAI_API_KEY=your_api_key
python examples/example_2_skill_extraction.py
```

**主动行为**
- 持续监控智能体操作和结果。
- 识别成功和失败中的模式。
- 从经验中自动生成技能指南。
- 主动建议今后处理类似任务时可用的策略。

**最适合** DevOps 自动化、智能体自我改进和知识积累。

---

### 示例 3　构建多模态上下文

整合不同类型输入中的记忆，让上下文更完整。
```bash
export OPENAI_API_KEY=your_api_key
python examples/example_3_multimodal_memory.py
```

**主动行为**
- 自动交叉引用文本、图像和文档。
- 把不同模态的信息联系起来理解。
- 讨论相关话题时呈现视觉上下文。
- 综合多个来源，预判用户的信息需求。

**最适合**文档系统、学习平台和研究助手。

---

## 📊 性能表现

在 Locomo 基准的所有推理任务中，MemU 的**平均准确率为 92.09%**，表明其主动记忆功能表现可靠。

<img width="100%" alt="benchmark" src="images/a69-007.png" />

**本书编者 · 原图转写与补译（AI 辅助）**

图例依次为 `mem0`、`memobase`、`zep`、`memU`。纵轴刻度为 40、50、60、70、80、90、100，图内没有标注单位。柱顶数值如下。

| 类别（原图英文） | mem0 | memobase | zep | memU |
|---|---:|---:|---:|---:|
| 单跳（SINGLE HOP） | 67 | 71 | 74 | 95 |
| 多跳（MULTI HOP） | 51 | 47 | 66 | 88 |
| 开放域（OPEN DOMAIN） | 73 | 77 | 68 | 77 |
| 时间推理（TEMPORAL） | 56 | 85 | 80 | 93 |
| 总体（OVERALL） | 67 | 76 | 75 | 92 |

这些数字是项目图面的转写，不是本书重跑实验的结果；图中整数 `92` 与正文报告的 `92.09%` 分别保留，不能视作彼此的独立验证。


[查看 memU-experiment 的详细实验数据](https://github.com/NevaMind-AI/memU-experiment)

---

## 🧩 生态系统

| 仓库 | 描述 | 主动功能 |
|------|------|----------|
| **[memU](https://github.com/NevaMind-AI/memU)** | 主动记忆核心引擎 | 全天候学习流程、自动分类 |
| **[memU-server](https://github.com/NevaMind-AI/memU-server)** | 带持续同步的后端 | 实时记忆更新、webhook 触发 |
| **[memU-ui](https://github.com/NevaMind-AI/memU-ui)** | 可视化记忆面板 | 实时观察记忆的变化 |

**快捷链接**
- 🚀 [试用 MemU 云服务](https://app.memu.so/quick-start)
- 📚 [API 文档](https://memu.pro/docs)
- 💬 [Discord 社区](https://discord.gg/memu)

---

## 🤝 合作伙伴

<div align="center">

<a href="https://github.com/TEN-framework/ten-framework"><img src="images/a69-013.png" alt="Ten" height="40" style="margin: 10px;"></a>
<a href="https://openagents.org"><img src="images/a69-017.png" alt="OpenAgents" height="40" style="margin: 10px;"></a>
<a href="https://github.com/milvus-io/milvus"><img src="images/a69-008.png" alt="Milvus" height="40" style="margin: 10px;"></a>
<a href="https://xroute.ai/"><img src="images/a69-022.png" alt="xRoute" height="40" style="margin: 10px;"></a>
<a href="https://jaaz.app/"><img src="images/a69-014.png" alt="Jazz" height="40" style="margin: 10px;"></a>
<a href="https://github.com/Buddie-AI/Buddie"><img src="images/a69-004.png" alt="Buddie" height="40" style="margin: 10px;"></a>
<a href="https://github.com/bytebase/bytebase"><img src="images/a69-005.png" alt="Bytebase" height="40" style="margin: 10px;"></a>
<a href="https://github.com/LazyAGI/LazyLLM"><img src="images/a69-002.png" alt="LazyLLM" height="40" style="margin: 10px;"></a>
<a href="https://clawdchat.ai/"><img src="images/a69-001.png" alt="Clawdchat" height="40" style="margin: 10px;"></a>

</div>

---

## 🤝 如何贡献

欢迎社区参与！无论是修复错误、添加功能，还是改进文档，我们都很感谢。

### 开始贡献

参与 MemU 开发前，需要先搭好开发环境。

#### 先决条件
- Python 3.13+
- [uv](https://github.com/astral-sh/uv)（Python 包管理器）
- Git

#### 设置开发环境
```bash
# 1. Fork and clone the repository
git clone https://github.com/YOUR_USERNAME/memU.git
cd memU

# 2. Install development dependencies
make install
```

**本书编者 · 示例补译（AI 辅助）**

第一步，派生并克隆仓库。第二步，安装开发依赖。


`make install` 会完成以下工作。
- 使用 `uv` 创建虚拟环境
- 安装所有项目依赖
- 设置在提交前检查代码质量的钩子

#### 运行质量检查

提交改动之前，请确保代码通过所有质量检查。
```bash
make check
```

`make check` 会执行以下检查。
- **验证锁文件**，确保与 `pyproject.toml` 一致。
- **运行提交前钩子**，用 Ruff 检查代码，用 Black 格式化。
- **检查类型**，运行 `mypy` 做静态类型分析。
- **分析依赖**，使用 `deptry` 找出不再需要的依赖。

### 贡献指南

有关详细的贡献指南、代码标准和开发实践，请参阅 [CONTRIBUTING.md](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/CONTRIBUTING.md)。

**简要提示**
- 为每个功能或错误修复创建新分支
- 编写清晰的提交信息
- 为新功能添加测试
- 根据需要更新文档
- 推送前运行 `make check`

---

## 📄 许可证

[Apache License 2.0](https://github.com/NevaMind-AI/memU/blob/dc6880a793d40b04cd599298a110af5f0f0b9cb5/LICENSE.txt)

---

## 🌍 社区

- [在 GitHub Issues 报告错误或提出功能需求](https://github.com/NevaMind-AI/memU/issues)
- [加入 Discord 社区](https://discord.com/invite/hQZntfGsbJ)
- [在 X（Twitter）上关注 @memU_ai](https://x.com/memU_ai)
- 发邮件到 info@nevamind.ai 联系我们。

---

<div align="center">

⭐ **在 GitHub 上给我们点星**，获取新版本通知！

</div>
