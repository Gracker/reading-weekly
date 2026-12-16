# Why long-term memory for LLMs remains unsolved

![封面](articles/a97/images/a97-001.jpg)

Despite what you see, long-term memory for conversational LLMs remains an unsolved problem.

The dream is: the model remembers what you said before and draws meaning across it over time. Not just recall, but interpretation, narrative, the kind of memory that makes a conversation feel continuous and cumulative across months or years.

Today, you can achieve an illusion of this dream. For days, or weeks if you're lucky. Until the LLM starts forgetting and the illusion breaks.

### Why does this happen?

As your conversation history grows, the memory system must decide what to capture, how to represent it, and what to surface on any given conversation turn. Every one of those decisions is lossy, opinionated, and non-deterministic.

Over time, either the corpus of information becomes too large to reliably search, or what the system remembers starts to drift from what was actually said due to repeated summarization. The model forgets because the system either can't hold a complete picture, or the picture becomes distorted.

In an ideal world, LLMs would have perfect historic context on the conversation turns that matter. Infinite attention across every word you've ever exchanged, with none of the cost or latency that would actually entail.

Since that's not possible, every memory system is an attempt to approximate it. Each with its own drawbacks.

There are ultimately only two ways to preserve information from a conversation:

1. **Raw** — original messages, stored verbatim
2. **Derived** — summaries, narratives, structured extractions

Every memory system is choosing a position on this spectrum. And neither extreme works.

Raw is lossless but inert. A pile of transcripts isn't understanding. The information is all there, but nothing is connected, prioritized, or interpreted. It's just buried in the source material.

Derived is compact and usable, but repeated derivation drifts from the source the way a photocopy of a photocopy degrades. You don't lose the information all at once. You lose it gradually, and can't tell exactly when it stopped being accurate.

### Won't infinite context solve this?

This is the most natural objection. Context windows keep getting bigger. Won't they eventually get big enough that we can just skip the memory system entirely and feed in the full history?

Not anytime soon. For two reasons:

1. **Cost.** Even if you could fit two years of conversation history into a context window, you'd be paying to process all of it on every single turn. The economics are brutal and they scale linearly with history. No consumer product survives that margin structure.
2. **Degradation.** Models get worse as the context window fills. Attention drops on information in the middle, overall reasoning quality declines, instruction following gets sloppier. You're paying more for worse performance.

Infinite context is just the extreme version of the raw path. And we've already established why raw alone doesn't work.

### The evaluation paradox

To know if a memory system is working, you need ground truth. But for real conversational memory spanning months or years, the ground truth is the entire history, which is larger than any context window and larger than any human can reasonably annotate.

Benchmarks like LongMemEval can test needle-in-haystack retrieval, but retrieval alone isn't memory. Memory is what happens when facts change, when old context gets superseded, when the significance of a conversation only becomes clear weeks later. The right answer depends on the full arc of the relationship, and the arc is always in motion. No benchmark captures arcs.

Synthetic datasets can't replicate these real-world examples at scale. The conversations lose coherence long before they reach realistic length, and even if they didn't, nobody can confirm ground truth for a synthetic relationship that evolved across a million tokens.

That's why every new memory approach you see land is a different set of trade-offs dressed up as a solution. Nobody can actually prove theirs works, because any judge you'd use to evaluate the full history has the same context limitations as the system it's judging.

### Where this leaves us today

The dream from the top of this piece, a model that remembers what you said and draws meaning across it over time, requires solving both sides of the raw/derived tradeoff simultaneously. Perfect preservation and perfect interpretation. Every current approach sacrifices one for the other.

This isn't a criticism of the people building these systems, it's an honest description of the constraint they're working within. Compression is lossy. Retrieval is imperfect. And the thing we actually want, meaning that accumulates and evolves, might be the hardest thing to formalize in a system that runs on pattern matching over tokens.

Memory for LLMs remains unsolved not because nobody's tried hard enough, but because the problem is very, very hard to solve.

We're getting closer. But we're not there.

## Deep Dive: How memory systems are built

> "There are no solutions. There are only trade-offs." — Thomas Sowell
Every memory system is a composition of choices across a set of axes. Different products pick different paths, but the axes themselves are stable:

1. What gets stored
2. When derivation happens
3. What triggers a write
4. Where it gets stored
5. How it gets retrieved
6. Post-retrieval processing
7. When retrieval happens
8. Who is doing the curating
9. Forgetting policy

When a new memory solution lands, you can lay it on this map and see exactly which choices it made and which ones it's punting on.

### 1. What gets stored

Memory systems hold onto either raw material, derived material, or some mix.

**Raw:**

![image-01](articles/a97/images/a97-002.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Type | Description |
> |---|---|
> | Session logs | Full transcripts of each conversation session |
> | User/assistant message pairs | Individual exchanges preserved in their original sequence |
> | Tool call traces | Records of tool invocations, inputs, and outputs during a session |
> | Attachments | Files, images, or other artifacts shared during conversation |

**Derived:**

![image-02](articles/a97/images/a97-003.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Type | Description |
> |---|---|
> | Session summaries | Condensed recaps of individual conversations, capturing key points and outcomes |
> | Daily / weekly / monthly rollups | Periodic aggregations that compress multiple sessions into a single narrative at different time scales |
> | Topic fan-out summaries | One evolving summary per topic the user discusses |
> | Metadata | Topic labels, sentiment, entities mentioned, importance scores |
> | Graph data | Nodes for entities, edges for relationships |
> | Embeddings | Vector representation of raw or derived material |
> | Cross-session inferences | Conclusions drawn across multiple sessions that weren't said in any single one |
> | Self-directed prompts | Instructional text the system writes for its own future consumption, like "always remember the user prefers concise answers" |

This is not an exhaustive list - there can be infinite types of derivations, but there are just some common ones.

### 2. When derivation happens

Derived artifacts have to be produced somewhere, and the timing is its own design decision.

![image-03](articles/a97/images/a97-004.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Timing | Description |
> |---|---|
> | Synchronous, at conversation time | Runs before or after the model responds. |
> | Asynchronous, in background processes | Nightly auto-dreams, periodic summarization, drift correction passes. |
> | On-demand, at retrieval time | Nothing is derived ahead of time. Summaries and rollups are generated when they're needed. |

### 3. What triggers a write

Every memory system has to decide when to capture something at all.

![image-04](articles/a97/images/a97-005.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Trigger | Description |
> |---|---|
> | Write everything by default | Store all raw turns, derive summaries of everything. Simple, expensive, eventually unwieldy. |
> | Heuristic triggers | Store when a length threshold is hit, when sentiment shifts, when a new entity appears, when a session ends. |
> | LLM-as-curator | Ask a model whether the current turn is worth remembering. Cheap to set up, terrible at predicting what’ll matter later. |
> | User-triggered | Only store when the user explicitly marks something. Accurate but requires user effort. |

Write-triggering is upstream of everything else. If you write the wrong things, no amount of clever retrieval will save you.

### 4. Where it gets stored

The storage backend constrains everything downstream.

![image-05](articles/a97/images/a97-006.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Backend | Description |
> |---|---|
> | Filesystem (a la OpenClaw) | Files, folders, markdown pages, optionally with frontmatter or links |
> | SQL DB | Structured rows with typed columns |
> | NoSQL / document DB | Schema-flexible documents (Mongo, Firestore, DynamoDB). Not great as a primary retrieval surface, but useful for storing derived structured artifacts that get indexed elsewhere. |
> | Vector DB | Embeddings indexed for similarity search (Pinecone, Weaviate, Qdrant, pgvector) |
> | Graph DB | Nodes and edges (Neo4j, Dgraph, Kuzu) |

Most real systems use more than one. A common pattern is filesystem or document DB for the source of truth, vector DB for retrieval, and sometimes a graph DB on top for relationship traversal.

### 5. How it gets retrieved

Storage backend constrains retrieval strategy.

![image-06](articles/a97/images/a97-007.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Backend | Retrieval strategies |
> |---|---|
> | Vector DB | Semantic similarity, hybrid (vector + BM25), filtered similarity |
> | SQL DB | Full-text search, structured queries, joins |
> | NoSQL DB | Key lookup, field queries, occasional full-text |
> | Filesystem | Filename match, grep, glob, model-driven navigation |
> | Graph DB | Node lookup, traversal, multi-hop queries |

Each strategy has a characteristic strength. Semantic search is good at "find me things conceptually like this." Full-text is good at exact phrases and proper nouns. Graph traversal is good at "what does the system know about this entity and everything connected to it." Filesystem navigation is good when the model is expected to actively explore.

### 6. Post-retrieval processing

Once you have candidates, you usually want to narrow further.

![image-07](articles/a97/images/a97-008.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Method | Description |
> |---|---|
> | Vector DB re-rankers | Use a more expensive model to re-score the top-k from a cheap initial retrieval |
> | LLM-based narrowing | Pass candidates through a cheap LLM with a prompt like "which of these are relevant to the current turn?" |
> | Filtering by metadata | Drop candidates outside a date range, topic, or other tag |
> | Deduplication | Collapse candidates that say similar things |
> | Token-budget trimming | Drop or summarize candidates to fit within a context budget |

Post-processing is where a lot of the perceived quality of a memory system actually comes from. Cheap retrieval plus smart re-ranking often beats expensive retrieval alone.

### 7. When retrieval happens

Three modes.

![image-08](articles/a97/images/a97-009.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Mode | Description |
> |---|---|
> | Always injected | The payload is in context every turn. Either fixed (user profile, name, timezone) or recomputed each turn (always run a retrieval pass and inject the top-k regardless of what the user said). |
> | Hook-driven | Retrieval runs in the harness between turns, before the model sees the message. The harness decides what to fetch based on the incoming turn, and the model receives whatever the harness loaded. |
> | Tool-driven | The model decides whether and when to fetch. It sees the turn first, then chooses to call a search tool or read a file if it wants more context. |

These have very different failure modes. Always-injected pollutes context with irrelevant history. Hook-driven covers passive awareness but is expensive and can make the model perform memory rather than have it. Tool-driven respects the model's judgment but the model doesn't know what it doesn't know, so it often fails to fetch when it should.

### 8. Who is doing the curating

At every decision point in a memory system, something is making a choice. Who or what is it?

![image-09](articles/a97/images/a97-010.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Curator | Description |
> |---|---|
> | The harness | Deterministic code, heuristics, scheduled jobs |
> | A cheap model | A small LLM running in the pipeline for cheap classification, narrowing, or routing |
> | The main model | The same LLM that's serving the user, making decisions via tool calls |
> | A background process | A separate LLM (often a stronger model) running offline for derivation and housekeeping |
> | The user | Explicit marking, editing, deleting |

Worth tracking as its own dimension because the cost, quality, and accountability profile of each curator is different. Systems that put the main model in charge of curation pay for quality on every turn. Systems that put cheap models in charge pay less but get sloppier decisions. Systems that lean on the user are accurate but add friction.

### 9. Forgetting policy

Every memory system has a forgetting policy, whether or not the designer chose one. The question isn't whether to forget, it's how.

**What gets forgotten:**

![image-10](articles/a97/images/a97-011.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Strategy | Description |
> |---|---|
> | Nothing (append-only) | Contradictions accumulate, the system gets stuck on who the user used to be |
> | Old versions when superseded (overwrite) | Clean but loses history |
> | Low-importance items (decay) | Gradual, weighted by some signal of relevance or recency |
> | Explicitly marked items (user-triggered deletion) | Accurate but requires user effort |
> | Entire time windows or topics (bulk forgetting) | "Forget everything from before March" or "forget everything about my old job" |

**How forgetting propagates:**

Forgetting in a memory system isn't a single delete operation. If you stored raw turns and derived summaries from them, deleting the raw turns doesn't delete the summaries. If you extracted facts into a graph, deleting the source conversation leaves the facts orphaned. Real forgetting requires either tracking provenance (so you can cascade deletes) or periodically re-deriving everything from a smaller raw corpus, which is expensive.

**When forgetting happens:**

![image-11](articles/a97/images/a97-012.jpg)

> **编者据图转写（AI 辅助，原图见表格上方）**：
>
> | Timing | Description |
> |---|---|
> | Never | The system retains everything indefinitely, no matter how old or irrelevant |
> | On user request | Deletion only happens when the user explicitly asks for it |
> | On a schedule | Drop anything older than X |
> | Continuously, via decay | Items lose weight over time and are gradually pruned as they fall below a relevance threshold |
> | Triggered by contradiction detection | When new information conflicts with old |

Forgetting is structurally hard for the same reason the rest of memory is: you don't know at write time what'll matter later, and you don't know at delete time what'll matter later either. Forgetting too aggressively means losing context the user wanted preserved. Forgetting too conservatively means accumulating an inaccurate model of the user that gets harder to correct over time. There's no right setting, only trade-offs.

## Common failure modes

Every memory system fails. The question is how, and whether the failure is recoverable. These are the patterns that show up most often in practice.

- **Session amnesia**
New session starts with no awareness of previous ones. The user is back to zero every time.
- **Entity confusion**
The model misidentifies or merges distinct entities during derivation. Two people with the same name become one, or categories bleed into each other.
- **Over-inference**
The model jumps to conclusions and encodes exaggerated or incorrect interpretations as facts. Without careful prompting, it fills gaps with plausible-sounding fabrications.
- **Derivation drift**
Chained summarizations compound small errors. Each derivation is slightly lossy, and the losses accumulate. After enough rounds, the derived memory diverges from what was actually said.
- **Retrieval misfire**
The system surfaces semantically similar but contextually wrong memories. Embeddings are close, but the meaning is different.
- **Stale context dominance**
Old, heavily-referenced memories crowd out recent ones. The system keeps surfacing outdated context because it was discussed more frequently.
- **Selective retrieval bias**
Retrieval only finds what matches the current query's framing. Relevant memories stored under a different topic or emotional register are invisible.
- **Compaction information loss**
When summaries replace raw turns, specific details vanish. The compression is lossy in ways that destroy the most useful information.
- **Confidence without provenance**
The system states a "memory" with full confidence but there's no way to trace it back to what was actually said. The user can't tell if this was stated, inferred, or hallucinated.
- **Memory-induced bias**
The system's responses are always colored by what it already knows about you. Sometimes that helps. But sometimes you want an uncolored take.

As you can see, building a working memory system is incredibly complex and gets harder in every dimension as the information grows. I hope this map helps you see the full design space, pick the right trade-offs for your product, and know which failure modes you're signing up for.
