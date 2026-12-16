# Prompt caching in LLMs, clearly explained

![封面](articles/a99/images/a99-001.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Prompt Caching
>   
> The Repeating Prompt
>   
> System Prompt
>   
> Tools
>   
> Context
>   
> ~20k tokens,  
> same every turn
>   
> Store once
>   
> 1
>   
> This never  
> changes.
>   
> The Cache
>   
> 90% cheaper  
> reads
>   
> KV Cache
>   
> 2
>   
> Reuse  
> instantly
>   
> Cached  
> prefix
>   
> New  
> message
>   
> The LLM
>   
> LLM
>   
> Response
>   
> Only this is  
> billed in full
>   
> Cache the static. Pay only for what's new.

**A case study on how Claude achieves 92% cache hit-rate**

---

Every time an AI agent takes a step, it sends the entire conversation history back to the LLM.

That includes the system instructions, the tool definitions, and the project context it already processed three turns ago. All of it gets re-read, re-processed, and re-billed on every single turn.

![image-01](articles/a99/images/a99-002.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Three consecutive agent  
> types full to LLM
>   
> User: Look at the auth module
>   
> Developer
>   
> Full API  
> payload  
> sent to  
> the LLM
>   
> System Prompt  
> Tool Definitions  
> User Message 1
>   
> LLM
>   
> Everything is new.  
> Full computation.
>   
> Three, consecutive agent  
> turn sent to LLM
>   
> Re-processed  
> from scratch
>   
> System Prompt  
> Tool Definitions  
> User Message 1  
> Assistant Response 1  
> User Message 2
>   
> LLM
>   
> I've seen most  
> of this before...
>   
> Three consecutive agent  
> turn sent to LLM
>   
> Redundant computation,
>   
> System Prompt  
> Tool Definitions  
> User Message 1  
> Assistant Response 1  
> Tool Call + Result  
> User Message 2  
> Assistant Response 2  
> User Message 3
>   
> Redundant  
> computation,  
> billed at  
> full price
>   
> LLM
>   
> Same prefix,  
> same cost,  
> every turn

For long-running agentic workflows, this redundant computation is often the most expensive line item in your entire AI infrastructure.

A system prompt with 20,000 tokens running over 50 turns means 1 million tokens of redundant computation billed at full price, producing zero new value. And that cost compounds across every user and every session.

The fix is prompt caching. But to use it well, you need to understand what’s actually happening under the hood.

### Static vs. Dynamic context

Before you can optimize a prompt, you need to understand what changes and what doesn’t.

Every agent request has two fundamentally different parts:

![image-02](articles/a99/images/a99-003.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Static Prefix
>   
> This never  
> changes
>   
> System Instructions  
> Tool Definitions  
> Project Context  
> Behavioral Guidelines
>   
> • Identical across every  
>   turn  
> • Computed once, cached  
> • Pays full price only on  
>   first request
>   
> 0.1x  
> (cached read)
>   
> Cache breakpoint
>   
> 90% savings  
> on the static  
> part
>   
> Dynamic Suffix
>   
> This is the part  
> that keeps growing
>   
> User Message 1  
> Assistant Response 1  
> Tool Call + Result  
> User Message 2  
> Assistant Response 2  
> New User Message
>   
> • Grows with every turn  
> • Unique to each request  
> • Always billed as new  
>   computation
>   
> 1.0x  
> (full price)

- The static prefix that stays identical across turns: system instructions, tool definitions, project context, and behavioral guidelines.
- The dynamic suffix that grows with every turn: user messages, assistant responses, tool outputs, and terminal observations.

This split is what makes prompt caching possible. The infrastructure stores the mathematical state of the static prefix so that subsequent requests sharing that exact prefix can skip the computation entirely and read from memory.

Once you internalize this, every architectural decision in this article becomes obvious.

---

### How does the KV Cache work?

To understand why caching is so effective, you need to know what the transformer actually does when it processes your prompt.

Every LLM inference request has two phases:

![image-03](articles/a99/images/a99-004.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Phase 1: Prefill
>   
> Entire prompt processed at once (parallel)
>   
> The    model    reads    all    tokens
>   
> Parallel Processing
>   
> Q    K    V
>   
> One Q, K, V  
> vector  
> computed  
> per token
>   
> Not saved
>   
> Saved to cache
>   
> K and V  
> tensors stored
>   
> Compute-Heavy
>   
> O(n squared) attention across all tokens, paid once
>   
> KV Cache  
> handed off
>   
> Phase 2: Decode
>   
> New Token
>   
> One token generated  
> at a time
>   
> Repeat for each token
>   
> Compute Q  
> for new  
> token only
>   
> Attend over  
> KV Cache
>   
> Generate  
> next token
>   
> KV Cache
>   
> K    V
>   
> Reads from  
> memory
>   
> New K, V appended  
> after each token
>   
> +
>   
> Memory-Bound
>   
> O(n) per token. Reads stored tensors, skips recomputation

- The prefill phase handles the entire input prompt. It runs dense matrix multiplications across all tokens in context to build the model’s internal representation. This is compute-bound and expensive.
- The decode phase generates tokens one at a time. Each new token gets added to the sequence, and the model predicts the next one. This phase is memory-bound because it mostly reads the historical state rather than doing heavy computation.

During the prefill phase, the transformer computes three vectors for each token: a Query, a Key, and a Value. The attention mechanism uses these to determine how each token relates to every other token. The Key and Value vectors for any given token depend only on the tokens before it, and once computed, they never change.

![image-04](articles/a99/images/a99-005.jpg)

（动图原件：images/a99-006.mp44）

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> KV Caching in LLMs
>   
> Input  
> KMeans  
> is  
> good  
> for
>   
> Transformer  
> Layers
>   
> Hidden States  
> … … … …  
> … … … …  
> … … … …  
> … … … …
>   
> Projection  
> ⋮
>   
> Logits over vocabulary  
> … … … … …  
> … … … … …  
> … … … … …  
> … … … … …
>   
> ArgMax  
> Clustering
>   
> Insight 1  
> The network only  
> need the last  
> hidden state to  
> predict the next  
> token.
>   
> Input  
> KMeans  
> is  
> used  
> for
>   
> Query  
> Q₄(for)
>   
> Key  
> K₁  
> K₂  
> K₃  
> K₄
>   
> Value  
> V₁  
> V₂  
> V₃  
> V₄
>   
> QKᵀ
>   
> Q₄K₁  
> Q₄K₂  
> Q₄K₃  
> Q₄K₄
>   
> Attention(Q, K, V) = softmax (QKᵀ/√dₖ)V
>   
> Product with V  
> after Softmax
>   
> Q₄ ·  
> K₁↔K₄  
> V₁↔V₄
>   
> Q₄ ·  
> K₁↔K₄  
> V₁↔V₄
>   
> Q₄ ·  
> K₁↔K₄  
> V₁↔V₄
>   
> Q₄ ·  
> K₁↔K₄  
> V₁↔V₄
>   
> Insight 2  
> The last hidden state  
> only depends on last  
> token’s query vector  
> and all key vectors and  
> value vectors.
>   
> For 5ᵗʰ token  
> K₁  
> K₂  
> K₃  
> K₄
>   
> For 6ᵗʰ token  
> K₁  
> K₂  
> K₃  
> K₄  
> K₅
>   
> For 7ᵗʰ token  
> K₁  
> K₂  
> K₃  
> K₄  
> K₅  
> K₆
>   
> For 5ᵗʰ token  
> V₁  
> V₂  
> V₃  
> V₄
>   
> For 6ᵗʰ token  
> V₁  
> V₂  
> V₃  
> V₄  
> V₅
>   
> For 7ᵗʰ token  
> V₁  
> V₂  
> V₃  
> V₄  
> V₅  
> V₆
>   
> Insight 3  
> The key vectors and value  
> vectors used during  
> previous tokens do not  
> change.  
> Cache them to avoid  
> recomputing them.
>   
> Generated on the fly  
> K-V
>   
> Cached from previous iteration  
> K-V  
> K-V
>   
> DailyDoseofDS.com

Without caching, these Key and Value tensors get thrown away after every request, and the next request recomputes them from scratch. For a 20,000-token prefix, that’s 20,000 tokens worth of attention computation that didn’t need to happen again.

The KV cache fixes this by persisting those tensors on the inference servers, indexed by a cryptographic hash of the token sequence. When a new request comes in with the same prefix, the hash matches, the tensors are loaded from memory, and the prefill computation for those tokens is skipped entirely.

This drops computational complexity from O(n²) per generated token to O(n). And for a 20,000-token prefix repeated across 50 turns, that's an enormous reduction.

### The Economics

The pricing structure is what makes this architectural decision so consequential.

Cache reads cost 0.1x the base input price, which is a 90% discount on every cached token. Cache writes cost 1.25x, a 25% premium to store the KV tensors. Extended one-hour caching costs 2.0x.

Here’s what this looks like across Anthropic’s Claude models:

![image-05](articles/a99/images/a99-007.png)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> | Model | Base Input | Cache Write (5-min) | Cache Write (1-hr) | Cache Read |
> |---|---|---|---|---|
> | Claude Opus 4.5 | $15.00/MTok | $18.75/MTok | $30.00/MTok | $1.50/MTok |
> | Claude Sonnet 4.5 | $3.00/MTok | $3.75/MTok | $6.00/MTok | $0.30/MTok |
> | Claude Haiku 4.5 | $1.00/MTok | $1.25/MTok | $2.00/MTok | $0.10/MTok |

This math only works if the cache hit rate stays high. The best production example of what that looks like is Claude Code.

### A 30-minute coding session with Claude Code

Claude Code is built entirely around one objective: keep the cache hot.

Here’s what a real 30-minute coding session looks like from a billing perspective.

Minute 0: Claude Code loads its system prompt, tool definitions, and the project’s CLAUDE.md file. This payload exceeds 20,000 tokens, and since every token is new, this is the most expensive moment of the entire session. But you only pay this cost once.

Minutes 1 to 5: You start giving instructions, and Claude Code dispatches its Explore Subagent to navigate the codebase, open files, and run grep commands. All of this gets appended to the dynamic suffix. But the 20,000-token static prefix is now reading from cache at $0.30/MTok instead of $3.00/MTok.

Minutes 6 to 15: The Plan Subagent receives a summarized brief rather than the raw results, because passing raw output would bloat the dynamic suffix unnecessarily. It produces an implementation plan, you approve it, and Claude Code starts making changes. Every turn reads the static prefix from cache, the hit rate climbs past 90%, and each access resets the TTL to keep the cache warm.

Minutes 16 to 25: You request changes, which means more tool calls, more terminal output, and more context accumulating in the dynamic suffix. By now the session has processed hundreds of thousands of tokens, but every single turn has read the 20,000-token foundation from cache.

Minute 28: You run /cost in the terminal. Without caching, 2 million tokens at the Sonnet 4.5 rate would cost $6.00. With the cache running at 92% efficiency, 1.84 million tokens were cache reads, bringing the total cost to $1.15. That’s an 81% reduction on a single task.

![image-06](articles/a99/images/a99-008.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> System Prompt Layout
>   
> 🔒 Base System Instructions  
> globally cached
>   
> ⚙️ Tools (Read, Write, Bash, Grep, Glob, ...)  
> globally cached
>   
> 📄 CLAUDE.md & Memory  
> cached per project
>   
> 🕒 Session State (env, MCP, output style)  
> cached per session
>   
> 💬 Messages (user messages, tool results, ...)  
> grows each turn
>   
> System prompts are layered — stable instructions sit at  
> the top, dynamic messages accumulate at the bottom.

This is how a hot cache looks. You have to pay for the static foundation once, and then you can read it for free. The dynamic tail is the only thing that is ever charged.

### The fragility of hash-based caching

Here’s the most counterintuitive thing about prompt caching:

“1 + 2 = 3” works but “2 + 1” is a cache miss.

The infrastructure hashes the full token sequence from the beginning. If anything in that sequence changes, even just the order of two elements, the hash changes and the entire prefix gets recomputed at full price.

![image-07](articles/a99/images/a99-009.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Turn N  
> Turn N + 1  
> cached
>   
> System  
> System
>   
> Action 1  
> Action 2  
> new this  
> turn
>   
> Observation 1  
> Observation 2
>   
> Action 2  
> Action 3
>   
> Observation 2  
> Observation 3
>   
> Each turn reuses cached context and appends new  
> actions and observations — the window slides forward.

This isn’t a minor implementation detail. It’s the central constraint that every engineering decision in Claude Code is designed around.

Here are real examples of what has broken caches in production:

- A timestamp injected into the system prompt created a unique hash on every request.
- A JSON serializer that sorted tool schema keys differently between requests invalidated the prefix.
- An AgentTool whose parameters were updated mid-session wiped the entire 20,000-token cache.

Three rules follow from this:

1. Don’t modify tools during a session. The tool definitions are part of the cached prefix, so adding or removing a tool invalidates everything downstream.
2. Never switch models mid-session. Caches are model-specific, which means switching to a cheaper model mid-conversation requires rebuilding the entire cache from scratch.
3. Never mutate the prefix to update state. Instead of editing the system prompt, Claude Code appends a reminder tag to the next user message so that the prefix stays untouched.

### Applying this to your own Agents

The same rules apply whether you’re using Claude Code or building your own agent from scratch.

Structure your prompts in this order:

1. System instructions and behavioral rules at the top. Don’t change them mid-session.
2. Load all tool definitions upfront. Don’t add or remove them.
3. Retrieved context and reference documents next. Keep them stable for the session duration.
4. Conversation history and tool outputs at the bottom. This is your dynamic suffix.

![image-08](articles/a99/images/a99-010.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Turn N
>   
> System  
> Action 1  
> Observation 1  
> Action 2  
> Observation 2
>   
> Turn N + 1
>   
> System  
> Action 1  
> Observation 1  
> Action 2  
> Observation 2  
> Action 3  
> Observation 3
>   
> Turn N + 2
>   
> System  
> Action 1  
> Observation 1  
> Action 2  
> Observation 2  
> Action 3  
> Observation 3  
> Action 4  
> Observation 4
>   
> cache hit ✓
>   
> Breakpoint  
> moves down  
> Breakpoint
>   
> As the agent takes more actions, the cache breakpoint moves  
> down — growing the reusable context each turn.

With auto-caching enabled on the Anthropic API, the cache breakpoint advances automatically as the conversation grows. Without it, you’d need to manually track token boundaries, and a wrong boundary means missing the cache entirely.

For context compaction when you’re approaching the context limit, use cache-safe forking. Keep the same system prompt, tools, and conversation history, then append the compaction instruction as a new message. The cached prefix gets reused, and the only new tokens billed are the compaction instruction itself.

![image-09](articles/a99/images/a99-011.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Before
>   
> System + Tools  
> user message  
> assistant + tool results  
> user message  
> assistant + tool results  
> ... many more turns ...  
> compaction buffer
>   
> context window nearly full ⏱
>   
> Forked Compaction Call
>   
> System + Tools  
> Full conversation  
> (all messages)
>   
> cache hit —  
> 1/10 price 💰
>   
> + ‘Summarize this  
> conversation’
>   
> → Summary (~20k tokens max)
>   
> After
>   
> System + Tools  
> compact_boundary  
> Conversation summary  
> (replaces all old messages)  
> Re-attached files  
> & context  
> room for new  
> conversation
>   
> When the context fills up, compaction forks a summarization  
> call — then rebuilds a fresh context at 1/10 the cost.

To verify your caching is working, monitor these three fields in every API response:

- cache_creation_input_tokens are the tokens written to cache.
- cache_read_input_tokens are the tokens served from cache.
- input_tokens are the tokens processed without caching.

Your cache efficiency is cache_read_input_tokens / (cache_read_input_tokens + cache_creation_input_tokens). Track it the same way you track uptime.

### Key takeaways

Prompt caching isn’t a feature you toggle on. It’s an architectural discipline you design around.

The core idea is simple: structure your prompts so the static content sits at the top and the dynamic content grows at the bottom. The infrastructure hashes the prefix, stores the KV tensors, and gives you a 90% discount on every subsequent read.

But the discipline is in the details. Don’t inject timestamps into system prompts, don’t shuffle tool definitions, don’t switch models mid-session, and don’t mutate anything upstream of the cache breakpoint.

Claude Code demonstrates what this looks like at scale, with a 92% cache hit rate and an 81% cost reduction. If you’re building agents and not designing around prompt caching, you’re leaving most of your margin on the table.[​](https://www.dailydoseofds.com/llmops-crash-course-part-1/)

---

That's a wrap!

If you enjoyed this tutorial:

Find me →  @_avichawla

Every day, I share tutorials and insights on DS, ML, LLMs, and RAGs.
