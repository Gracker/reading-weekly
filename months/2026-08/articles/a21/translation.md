# RAG 比你想象的更简单

### 从简到繁，六种基于检索的 AI 实现方案

![封面图](articles/a21/images/a21-001.jpg)

_大家好，我是 [Rafael](https://lighthousenewsletter.com/about)。每周，我都会结合自己开发 AI 系统的工程实践，聊聊最近遇到的有趣挑战和看到的新进展。_

_订阅后，每周都能收到我的见解 👇_

如今，大多数人似乎都把 RAG 技术栈设计得过于复杂了。一上来就用嵌入向量、向量数据库和重排序流水线。可用户只想找到那篇写着 _“如何重置密码”_ 的文档。

做工程讲究的是根据问题选对工具。构建 AI 检索系统也一样。

### 选型要考虑的因素

在详细介绍各个方案之前，先来看看它们分别适用于什么情况。以下几个因素最关键。

**1\. 数据时效性要求** - 如果数据实时更新（如新闻、社交媒体内容），优先选容易重建索引的方案。如果每天或每周更新一次，混合方案就很合适。如果语料库很稳定（每月或每季度更新一次），可以考虑预先向量化。

**2\. 语料库特征** - 如果变动频繁（每天有超过 10% 的内容发生变化），就应避免全量预先向量化。对于内容稳定的文档，预先向量化完全可行。如果访问频次呈长尾分布（90% 的文档从未被访问过），按需向量化更有优势。

**3\. 查询模式** - 如果查询以关键词为主，就从全文检索开始。对于语义查询或对话式查询，嵌入向量能提升效果。如果多种查询模式并存，就需要混合方案。

**4\. 规模与性能** - 每天查询少于 1,000 次，简单的方案就够了。每天查询 1,000 到 10,000 次，需要有针对性地优化。每天查询超过 10,000 次，才值得全面优化。

**5\. 团队能力** - 如果团队没有机器学习（ML）方面的专业知识，就用全文检索加查询改写。有一些机器学习经验，就能驾驭混合检索。如果有专门的机器学习团队，就可以考虑更高级的方案。

现在来看看这六种方案。先从第一种开始，只有当数据证明有必要时，才往下走。

### 方案一：最小可行产品（MVP）——只用全文检索

#### 具体做法

用老牌的 BM25、Elasticsearch、Postgres 全文检索。早在大家开始把 _“embedding”_ 当动词用之前，这些技术就有了。

#### 适用场景

你的项目刚起步。用户习惯用关键词搜索 _（如“pandas merge dataframe”）_。精确匹配很重要 _（如“invoice #12345”）_。你不想让机器学习给系统增添任何复杂性。语料库里有内部专用术语 _（稍后详谈）_。

#### 优点

API 费用为零。速度快（不到 10 毫秒）。容易调试（你能清楚地看到文档为什么会匹配）。效果好得出奇（能满足很多场景的需求）。**无需设计分块策略**，可以直接检索整篇文档。**评估也很简单**，很容易测试和验证。也不用担心模型被弃用（BM25 不会变）。

#### 缺点

会漏掉同义词（如“car”和“automobile”）。应付不了语义查询（如“我该怎么……？”）。无法理解关键词背后的意图。

以我的经验，光是这样就能满足相当一部分场景的需求。别跳过这一步。它能解决多少问题，可能会让你大吃一惊。

如果一上来就用嵌入向量，你马上就会碰到一连串问题。每块多大？（512 个 token？还是 1,024 个？）相邻块之间重叠多少？（50 个 token？还是 100 个？）按语义分块，还是按固定大小分块？怎么评估分块效果好不好？

用全文检索就能跳过所有这些问题。文档保持原样，直接搜就行。

### 方案二：用智能体改写查询

#### 具体做法

用大语言模型（LLM）把用户杂乱的查询改写成简洁的关键词查询。

#### 关键洞察

大多数所谓的“语义搜索”问题，其实都出在 _如何组织查询语句_ 上。

![流程图](articles/a21/images/a21-002.jpg)

#### 适用场景

用户习惯用对话的方式提问。用户和文档的用词对不上（用户说“fix bugs”，文档里写的是“debugging”）。你们有内部术语（比如自家的框架叫“Atlas”）。你希望能灵活调整查询策略，快速迭代。

#### 成本

每次查询 _~$0.001_（使用 GPT-4o-mini 改写查询）

#### 妙在哪里

LLM 可以去掉停用词（把“_how do I_”整个删掉），可以补充同义词（把“_car_”扩展为“_car automobile vehicle_”），可以把口语表达换成领域术语（把“_speed up code_”改写为“_optimize performance_”），还可以拆解复杂查询（把“_read CSV and plot_”拆成 \[“_read CSV”，“plot data”_\]）。它还能通过系统提示词学习你的术语表。

#### 为什么这比使用嵌入向量更灵活

如果用嵌入向量检索的效果不好，你得调整分块策略，把整个语料库重新向量化，在评估集上跑一轮回归测试，然后祈祷效果有所改善。

如果用查询改写的效果不好，调一下系统提示词就行了。就这么简单，改完马上就能测。

#### 智能体多轮改写

更妙的是，你还可以让这个过程循环起来。

```
def agentic_search(query, max_iterations=3):
    for i in range(max_iterations):
        # Rewrite query
        optimized = query_rewriter.rewrite(query, iteration=i)

        # Search
        results = bm25_search(optimized)

        # Evaluate quality
        quality = evaluate_results(results, query)

        if quality > threshold:
            return results

        # Agent learns and tries again
        query = refine_based_on_feedback(query, results, quality)

    return results
```

智能体可以不断迭代、学习和调整，整个过程完全不需要重新向量化。

#### 示例：内部专用术语带来的问题

假设你们公司有个叫“Atlas”的 Python 框架。如果使用通用嵌入模型，就会出现下面的情况。

```
General embedding model (trained on internet):
“Atlas” = [vectors pointing toward: Greek mythology, maps, geography]
Your actual Atlas docs = [vectors about data processing]
Similarity score: 0.15 (terrible!)
```

模型压根不知道你们的“_Atlas_”存在，只能靠训练时学到的知识来理解这个词。换成查询改写，你就可以这样做。

```
system_prompt = """
  Domain-specific terms (NEVER modify these, use as exact keywords):
    - Atlas: our internal data processing framework
    - Mercury: our messaging system
    - Zeus: our auth service

    Preserve these terms exactly and optimize the rest of the query.
"""

# User: "How do I use Atlas for batch jobs?"
# Agent: "Atlas batch jobs data processing pipeline"
# BM25: Perfect match on "Atlas" ✓
```

对于内部专用术语，精确匹配关键词比理解语义更有效。

### 方案三：混合检索（稀疏检索 + 稠密向量重排序）

#### 具体做法

先用 BM25 选出候选文档（排名前 50 到 100 篇），再用嵌入向量重排序（取前 10 篇）。

#### 为什么有效

BM25 速度快，擅长匹配关键词。嵌入向量擅长捕捉语义。两者结合，正好取长补短。

#### 适用场景

用户会提出需要理解语义的问题（如“_找出 X 的替代方案_”）。只靠 BM25 加查询改写已经不够了（你有数据证明这一点）。你能接受 100 到 500 毫秒的延迟。语料库相对稳定（不会每分钟都变）。

#### 处理流程

![流程图](articles/a21/images/a21-003.jpg)

#### 成本考量

我们按目前的价格算一笔账（OpenAI 的 text-embedding-3-small 每 100 万个 token 收费 $0.02）。

-   每次查询要把 50 篇文档向量化（平均每篇 500 个 token），也就是 50 篇文档 × 500 个 token = 25,000 个 token

-   每次查询的费用为 25,000 × $0.00002 = 约 $0.0005。按每天 1,000 次查询 × 30 天计算，每月约 $15。

这价格其实挺合理。不过有个问题，那就是**延迟**。

每次查询时，现场计算 50 篇文档的嵌入向量会额外增加 200 到 500 毫秒的延迟。如果搜索功能直接面向用户，他们就能明显感觉到这段延迟。相比费用，速度才是真正需要权衡的因素。

#### 特别要注意，分块问题又回来了

一旦引入嵌入向量，你就得决定如何对文档分块（按固定大小？按语义？按章节？）。你得确定每块多大、相邻块之间重叠多少。还得处理重要的上下文被分割到多个块里的情况。

这些都会增加系统的复杂性，单用全文检索就能避开这些麻烦。

### 方案四：按需向量化（适合对数据时效性要求高的场景）

#### 关键洞察

如果数据频繁变化，何必花钱把所有内容都重新向量化？

#### 具体做法

![流程图](articles/a21/images/a21-004.png)

#### 适用场景

**文档变动频繁**（每天有超过 10% 的文档更新）。**内容实时更新**（如新闻、社交媒体内容、实时动态）。你正在**试用不同的嵌入模型**（无需重建索引）。**数据时效性至关重要**（文档必须保持最新）。重排序时的 K 值较小（20 到 50 篇文档）。

#### 来算笔账

```
On-the-fly / online (1000 queries/day, 50 docs/query):
- Embedding cost: ~$15/month (ongoing)
- Storage: $0 (just store text)
- Latency: 200-500ms per query
- Freshness: Perfect (always current)
- Model switching: Easy (just change the API call)
```

#### 模型弃用

**嵌入模型也会被弃用。**

OpenAI 弃用了 text-embedding-ada-002，转而采用 text-embedding-3。如果你之前用旧模型预先将 1,000 万篇文档向量化，现在就得用新模型把这 1,000 万篇文档全部重新向量化，更新向量数据库，在评估集上跑回归测试，确认检索质量没有下降，处理好新旧模型的切换，还得应对 API 可能发生的各种变化。

#### 如果采用按需向量化（在线向量化）

你真的只要改一行代码。搞定。

#### 缺点

问题在于延迟。每次查询都要把文档向量化。这个方案要可行，得同时满足几个条件。你能接受 200 到 500 毫秒的延迟，K 值较小（只对 20 到 50 篇文档重排序，而非 500 篇），而且与速度相比，你的应用场景更看重数据时效性。

### 方案五：冷热分层，预先将热门文档向量化

#### 具体做法

经常访问的文档（“热层”）预先向量化，很少访问的文档（“冷层”）按需向量化。

#### 关键洞察

文档访问频次服从帕累托分布。20% 的文档占了 80% 的访问量。

```
# Track access patterns
access_counts = Counter()

def adaptive_search(query):
    # BM25 to get candidates
    candidates = bm25_search(query, top_k=100)

    # Separate hot and cold
    hot = [d for d in candidates if d.id in hot_tier]
    cold = [d for d in candidates if d.id not in hot_tier]

    # Hot docs: use pre-computed embeddings (fast)
    hot_scores = vector_db.similarity_search(query_emb, hot)

    # Cold docs: embed on-the-fly (slower, but rare)
    cold_scores = embed_and_score(cold, query_emb)

    return merge_and_rank(hot_scores, cold_scores)

## Periodically promote frequently accessed docs to hot tier
def update_tiers_weekly():
    frequently_accessed = [doc_id for doc_id, count
                          in access_counts.items()
                          if count > threshold]

    # Only re-embed the new hot docs
    newly_hot = set(frequently_accessed) - set(hot_tier)
    embed_and_index(newly_hot)
```

#### 适用场景

访问模式有明显规律（一些文档的访问量远高于其他文档）。语料库规模中等或较大（超过 10 万篇文档）。既有稳定的内容，也有不断变化的内容。常见查询需要低延迟。你希望在更新模型时，尽量减少重新向量化的工作量。

#### 好处

80% 的查询响应很快（能从缓存中直接取到预先计算好的向量）。很少访问的文档也能保持最新。切换模型时，只需将热层文档重新向量化（占语料库的 20%）。这种方案还能适应访问模式的变化，在延迟、成本和灵活性之间取得了最佳平衡。

#### 更新模型时会怎样

当你使用的嵌入模型被弃用时，各种方案的差别就显现出来了。

```
Full pre-embedding: Re-embed 1M docs × $0.01 = $10,000 + downtime
Hot/cold tiers: Re-embed 200K docs × $0.01 = $2,000 + minimal downtime
On-the-fly: Change one line of code = $0 + zero downtime
```

### 方案六：全量预先向量化（适合大规模应用）

#### 具体做法

预先将所有文档向量化，把向量存入向量数据库，再用 ANN（近似最近邻）算法检索。

#### 适用场景

查询量非常大（每天超过 10,000 次）。延迟必须低于 50 毫秒。**语料库非常稳定**（每月变动比例低于 5%）。用户访问的文档范围很广（没有长尾现象）。你有专门的机器学习团队来管理基础设施。

### 成本明细

```
Pre-embedding (1M docs):
- One-time embedding: 1M docs × 500 tokens × $0.00002 = $10
- Storage: 1M × 1536 dims × 4 bytes = 6GB (~$10-30/month)
- Search latency: under 50ms (blazing fast!)
- Freshness: Only as fresh as last re-index
```

#### 哪些情况下不该用

文档变动频繁（每周变动比例超过 10%）。你还在试用不同的嵌入模型。查询量低（每天少于 1,000 次）。你还没试过更简单的方案。

#### 模型弃用带来的噩梦

这是全量预先向量化最让人头疼的地方。一旦需要切换模型，你就得面对**服务中断**（重新向量化期间，搜索服务会降级）、**计算成本**（数百万篇文档要重新向量化）、**测试负担**（要对新向量跑完整套回归测试）、**重新评估分块策略**（换个分块大小，新模型的效果会不会更好？），还要承担**风险**（万一新模型在你的领域表现更差呢？）。

> _对大多数系统来说，这么做有点大材小用。我见过有的团队花了好几个月优化向量数据库的配置，其实只用查询改写就能解决他们 90% 的问题。_

不过，如果你是 Pinterest 或 Shopify，或者你的业务规模极大、语料库又很稳定，最终你还是会走到这一步。

## 多意图查询问题

我们一直在讨论的是只有一个意图的查询，比如 _“如何合并多个 DataFrame？”_

可用户实际会这样问——**“怎样读取 CSV 文件、处理缺失值，再把结果画成图？”**

这里有三个独立的意图。把它们当成一个查询去搜，就像要找一家同时供应披萨、寿司和墨西哥玉米卷的餐厅。祝你好运。

#### Perplexity 的做法

如今，像 Perplexity 和 ChatGPT 搜索这样采用智能体的 RAG 系统，处理这类问题的方式很巧妙。

#### 查询理解智能体

拆解查询。

```
# Input: "read CSV, clean data, plot results"

# Agent output:

{
  "query_type": "complex",
  "sub_queries": [
    "pandas read csv file",
    "pandas clean missing data",
    "matplotlib plot dataframe"
  ],
  "dependencies": ["read > clean > plot"]
}
```

#### 并行自适应处理

为每个子查询选择最合适的处理路径

```
Sub-query 1 (simple):
  "pandas read csv"
  Stopwords + lemma, then BM25
  Cost: $0, Latency: 15ms

Sub-query 2 (moderate):
  "pandas clean missing data"
  Synonym expansion, then BM25
  Cost: $0, Latency: 20ms

Sub-query 3 (complex):
  "matplotlib plot dataframe"
  LLM rewrite, then Multi-search
  Cost: $0.001, Latency: 250ms

Total (parallel): $0.002, 250ms (not 285ms!)
```

#### 综合结果

将各项结果整合成连贯的回答

```
Here’s a complete workflow:

1. Reading CSV Files
   [relevant docs from sub-query 1]

2. Cleaning Missing Data
   [relevant docs from sub-query 2]

3. Plotting Results
   [relevant docs from sub-query 3]

[Code example combining all three steps]
```

#### 为什么有效

每个子查询都更聚焦、更精确，检索效果也就更好。并行执行降低了延迟（总耗时取决于最慢的子查询，无需把各项耗时相加）。自适应路由降低了成本（只有复杂查询才需要付费调用 LLM）。结构化输出也改善了用户体验。

#### 成本对比

**不拆解查询**

-   用 LLM 改写整条复杂查询：$0.005

-   将 50 篇文档向量化：$0.025

-   合计：$0.03

**拆解查询**

-   拆解费用：$0.001

-   子查询 1（简单）：$0

-   子查询 2（简单）：$0

-   子查询 3（复杂）：$0.001

-   合计：$0.002

成本降至原来的 1/15，质量还更好。

这正是智能体检索大显身手的地方。智能体能判断哪些子查询需要用成本较高的方式处理（向量化），哪些用成本较低的方法（简单预处理 + BM25）就能搞定。

## 决策树（或者说，什么时候该用哪种方案）

好了，读到这里，你可能就想知道一件事——“我到底该做个什么样的系统？”

**先从这里开始——你有搜索功能吗？** 如果没有，先把 BM25 做出来。我是认真的。先别往下读了，动手去做。如果已经有了搜索功能，就继续往下看。

**测出基准水平。** 让现有的搜索系统运行 2 到 4 周，同时收集用户反馈。用户对结果满意吗？如果满意，就到此为止。你已经做完了，去上线新功能吧。如果不满意，继续往下看。

**用户抱怨最多的是什么？**

如果用户说“文档明明就在那儿，可我就是搜不到”，先试试查询改写。每次查询只要 $0.001，完全不用重建索引，值得一试。做两周 A/B 测试。如果效果明显改善，就保留这个方案，到这里就可以收工了。如果改善还不够，继续往下看。

如果用户说“结果还行，但算不上好”，就对混合检索（稀疏检索加向量重排序）做 A/B 测试。效果的提升值得多等这段时间吗？如果值得，就决定具体怎么实现。数据频繁变化，就用按需向量化。有一批明显更热门的文档，就用冷热分层。语料库稳定且规模大，就用全量预先向量化。如果这点提升不值得增加延迟，就继续优化查询改写。

如果用户说“希望搜索能更好地理解语义”，就用混合检索，再根据实际情况选择具体方案。数据变动频繁（每天变动比例超过 10%），就用按需向量化。规模中等、访问规律明显，就用冷热分层。规模庞大、数据稳定，就用全量预先向量化。

**选型的关键因素：**

全文检索加查询改写能让数据始终保持最新，搭建简单，查询延迟低于 50 毫秒。切换模型非常容易，无需分块，适用于大多数场景。

按需向量化能让数据始终保持最新，搭建简单，但查询延迟较高，达 200 到 500 毫秒。切换模型非常容易，需要分块，最适合数据变动频繁的场景。

采用冷热分层时，两层数据的时效性有所不同，搭建难度适中，查询延迟为 50 到 100 毫秒。切换模型容易，需要分块，能在多种需求下提供均衡的性能。

采用全量预先向量化时，过时的数据要等到重建索引才会更新。系统搭建起来很复杂，但查询延迟低于 50 毫秒。切换模型很麻烦，需要分块，适合超大规模的业务。

**二八法则：** 60% 的系统做到全文检索加查询改写就该停了。25% 需要采用混合检索，搭配按需向量化或冷热分层。10% 需要全量预先向量化。5% 需要定制方案。

**最后一句话：别拿只有 5% 的系统才需要的方案，去解决 60% 的系统都会遇到的问题。**
