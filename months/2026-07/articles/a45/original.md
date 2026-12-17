# Improving Agents is a Data Mining Problem

![封面](articles/a45/images/a45-001.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> AI Engineer
>
> LangChain
>
> Improving Agents is a
>
> Data Mining Problem.

Continual Learning, Harness Engineering, Post-Training all boil down to the same substrate: curating data at scale to run experiments & improve agents. I gave a talk about this at this year’s AI Engineer World Fair, shoutout @swyx  for creating something amazing!

We talked about why data mining from Traces is one of the highest leverage muscles companies can build to understand their agents, curate data at scale, & then run improvement loops.

Here’s a brief walking through of the slides I shared with some commentary and (semi-)spicy takes from the talk.

### **Every Continual Learning Company is an Observability Company**

Let’s warm up with a lukewarm take: Every Continual Learning Company is an Observability Company…and vice versa! When we look at the workflows of teams that do Continual Learning, the first thing we see is some sort of message to share traces.

![image-01](articles/a45/images/a45-002.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Observability ↔ Continual Learning
>
> OBSERVABILITY
>
> capture every trace
>
> CONTINUAL LEARNING
>
> learn from every trace
>
> Every Continual Learning Company Is an Observability Company.

Continual Learning is about agents taking actions in their environment and then integrating information produced from that experience back into the agent system. This roughly mirrors how humans learn by taking actions in their environment, triggering some sort of learning, memorization, or storage to use later.

This is why Traces are the currency of long horizon agent improvement.  They’re projections of agent experience in environments into a data format we can mine to understand.

Today it’s unclear exactly how to integrate back all of the information, but it likely will be a mix of:

- collecting training data to integrate into back into model weights via SFT, RL, etc
- harness engineering to add instructions, tools, skills, orchestration strategies, etc
- integrating information into memory stores for contextual retrieval

The term **Scaling Dreaming** is a nice way to describe how to do this at large data scales over long time-horizons

![image-02](articles/a45/images/a45-003.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Continual Learning
>
> CL is integrating the information that agents produce through action back into the agentic system.
>
> Agent
>
> takes actions
>
> traces
>
> Training Data
>
> good & bad trajectories become
>
> SFT / RL data
>
> Harness Updates
>
> learning skills, adding tools,
>
> updating prompts
>
> Memory
>
> learning to store & organize experiences
>
> for contextual retrieval
>
> Scaling Sleep Time Compute & Dreaming

### A Practical Recipe for Agent Improvement

This talk was largely centered around motivating a practical recipe so teams can start improving their agents today.

![image-03](articles/a45/images/a45-004.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> A Recipe for Continuously Improving Agents
>
> 1 Build a v1 agent and start running it
>
> 2 Collect lots of Traces
>
> 3 Curate the Trace data → hello data mining
>
> 4 Run experiments on your data

Kickstarting the data collection flywheel is one of the most valuable things teams can do! And that means building some decent version of the agent and getting it out there. From there improvement comes from:

- mining data to see what to improve
- curating evals (ie. training data) to fit on
- running experiments to improve your agent along some axis you care about

### Understanding Agents via Traces at Scale

Agents behavior is more opaque than traditional code. We don’t know exactly what agent will do from just reading their agent definition. We trade determinism for autonomy and then use Traces to fill the understanding gap.

![image-04](articles/a45/images/a45-005.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> No one knows what their agent will do until they run it.
>
> READING CODE
>
> ```python
>
> def calculate_total(items):
>
> return sum(i.price * i.qty for i in items)
>
> def apply_discount(total, code):
>
> if code == "SAVE10":
>
> return total * 0.9
>
> return total
>
> def checkout(cart):
>
> total = calculate_total(cart.items)
>
> return apply_discount(total, cart.code)
>
> ```
>
> Read it → you know exactly what happens.
>
> VS
>
> AN AGENT
>
> Prompt
>
> Tools
>
> Skills
>
> Hooks
>
> Subagents
>
> Task: "Refund a duplicate charge"
>
> ↓
>
> Executing...
>
> ↓
>
> ?
>
> Read it → you still don’t know what happens.
>
> Agents trade determinism for autonomy.
>
> LangChain
>
> 6 / 22

By running evals and reading traces at scale, we can develop a quantitative measure + intuition for how agents are likely to behave on tasks we give them.

Traces allow us to understand and then improve agent behavior. But modern agents are becoming much more complex, do much more work, and thus produce much more data than we’ve ever seen before. Reading millions of traces where many traces are millions of tokens long is:

1. **A cost problem** for processing that many tokens
2. **A context problem** for searching through traces to find important signals

This is why we create specialized agents and models to efficiently understand and curate data from Traces at Scale.

![image-05](articles/a45/images/a45-006.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Long Horizon Agents Produce a Lot of Data
>
> compaction
>
> compaction
>
> 1.2M+ tok
>
> ...
>
> Modern agent runs can be millions of tokens long.
>
> TRACE
>
> Waterfall
>
> RetrievalGraph
>
> 12.00
>
> create_research_plan 1.38s
>
> RunnableSequence 13.76s
>
> ChatOpenAI gpt-5-mini 1.36s
>
> JsonOutputKeyTo... 0.00s
>
> conduct_research 2.84s
>
> ResearchGraph 2.84s
>
> generate_queries 0.88s
>
> RunnableSequence 15.76s
>
> ChatOpenAI gpt-4.1-mini
>
> JsonOutputKeyTo... 0.00s
>
> retrieve_in_parallel 0.00s
>
> retrieve_documents 1.57s
>
> VectorStoreRetriever 1.39s
>
> retrieve_documents 1.20s
>
> ChatOpenAI
>
> Tools
>
> Company
>
> Input
>
> SYSTEM
>
> You are a LangChain expert and a world-class researcher, here to assist with any and all questions or issues with LangChain, LangGraph, LangSmith, or any related functionality. Users may come to you with questions or issues. Based on the conversation below, generate a plan for how you will research the answer to their question.
>
> The plan should generally not be more than 3 steps long. It can be as short as one. The length of the plan depends on the question.
>
> You have access to the following documentation sources:
>
> • Conceptual docs
>
> • Integration docs
>
> • How-to guides
>
> You do not need to specify which documentation sources to research for all steps in the plan, but it's sometimes helpful.
>
> Output
>
> HUMAN
>
> show me a langgraph workflow that uses runtime config for prompt

### Building Systems to Understand Traces

Open models have crossed an intelligence threshold and are cost-efficient options for processing traces at scale. Every company looks for different signals in their traces. This includes nuances in user interactions, domain specific data, and an ability to disambiguate between which sub-sections of data matter. [We fine-tuned a Trace judge model](https://www.langchain.com/blog/building-a-100x-cheaper-trace-judge-with-fireworks) to mine signals across our tracing project and find that on narrow tasks, open, small models outperform closed frontier models while being orders of magnitude cheaper to run.

Another benefit of owning and deploying your own model intelligence is that it can be much cheaper to run at scale as you **trade token costs for infrastructure costs.** At high enough inference volumes this tradeoff makes sense for many teams.

![image-06](articles/a45/images/a45-007.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Fine-Tuning Open Models Reaches Frontier Performance
>
> Custom models to target any signal in your trace data.
>
> Fireworks AI
>
> 92%
>
> 88%
>
> 84%
>
> 80%
>
> 72%
>
> Fleet holdout accuracy
>
> Fine-tuned Qwen
>
> ~$4/day
>
> +7.6 pts
>
> Base Qwen
>
> ~$4/day
>
> Haiku 73.4%
>
> $82/day on-demand
>
> Sonnet 89.7%
>
> $248/day on-demand
>
> Opus 90.2%
>
> $412/day on-demand
>
> GPT-5.5 89.1%
>
> $415/day on-demand
>
> Stronger judge,
>
> order-of-magnitude cheaper
>
> Fine-tuning improves quality
>
> $0
>
> $100
>
> $200
>
> $300
>
> $400
>
> Daily on-demand judge cost at 10k traces/day
>
> Fine-tuning reaches a new Pareto frontier of cost & performance.

We think that mining traces is important, so we built a product around it.  [LangSmith Engine](https://www.langchain.com/blog/introducing-langsmith-engine) uses specialized agents to read every trace, look for particular signals your team cares about, finds issues, creates code fixes, generates evals, commits important pieces of information to memory+context stores, and works to improve every agent over time.

[Here’s a deep dive](https://www.youtube.com/watch?v=MVvFDfxaeWg) into how we think about building and evaluating Engine.

### Model-Task-Harness Fit, Evals, & How to Fit Agents

The outputs of Trace Mining become inputs become the inputs of running improvement loop experiments. Mining “good” traces gives us a signal to distill smaller models which gives greater cost efficiency. Every agent failure in production becomes a target we can create eval and environment for.

![image-07](articles/a45/images/a45-008.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> What Trace Mining Gives Us
>
> TRACE
>
> DATA
>
> GLM
>
> large model
>
> Distillation & Fine-Tuning
>
> good trajectories become SFT / RL data
>
> big model → traces → cheap small model
>
> evals
>
> Evals & Environment Gen
>
> errors & edge cases reconstruct real
>
> environments and rubrics to test against
>
> $ cost / latency / failures
>
> Product Analytics & Harness Targets
>
> tool-call & failure patterns at scale show
>
> what to fix in the harness, and what users want

**Evals are training data for agents.**

The point of evals is to make them pass and thus the same behaviors we measure in traces get transferred into agent behavior as we hill-climb them.

Generally our job is to:

1. Find good data
2. Find good fit functions

Once we’ve collected data, our job is to fit our learning system to that data. In the same way “classical ML” had [sci-kit-learn fit functions](https://scikit-learn.org/stable/getting_started.html), modern day agents have fitting strategies like fine-tuning (SFT, RL, DPO) or Harness Engineering with strategies like auto-research on the harness using eval scores as the hill-climbing metric.

![image-08](articles/a45/images/a45-009.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Model–Harness–Task Fit
>
> Data
>
> ↓
>
> fit(model, harness, task)
>
> Agent = Model + Harness

The idea here is to work backwards from the model as a source of intelligence and finding optimal alterations to the model and harness to optimize performance on a set of tasks.  Harnesses are amplifiers and extenders of native model intelligence and as models get smarter much of the harness will dissolve to allow models to freely use their intelligence.

For an example of a fit function, we founds loops and auto-research as a general strategy for improving agents grounded in environments and evals. [On Terminal Bench 2.0](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering), we found that simply adjusting the harness by hill-climbing correctness metrics & traces to understand behavior gave us a big 13.7% lift over the base harness.

![image-09](articles/a45/images/a45-010.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Auto-Research over Terminal Bench Traces
>
> Any verifiable metric can be hill-climbed: run experiment → read traces → propose fix → loop.
>
> RUN
>
> experiment
>
> READ
>
> traces
>
> PROPOSE
>
> fix
>
> /goal loop
>
> System Prompt
>
> Tools
>
> Middleware
>
> Experiments produce traces which help guide the Harness Engineering loop.
>
> ›_ terminal-bench
>
> Run Terminal-Bench
>
> Leaderboard
>
> Tasks
>
> Registry
>
> Contributors
>
> News
>
> Terminus
>
> Discord
>
> Showing 102 entries
>
> Clear filters
>
> Search leaderboard
>
> Select agents
>
> Select models
>
> Select organizations
>
> | Rank | Agent | Model | Date | Agent Org | Model Org | Accuracy |
>
> |---|---|---|---|---|---|---|
>
> | 1 ● | Simple Codex | GPT-5.3-Codex | 2026-02-06 | OpenAI | OpenAI | 75.1% ± 2.4 |
>
> | 2 | CodeBrain-1 | GPT-5.3-Codex | 2026-02-10 | Feeling AI | OpenAI | 70.3% ± 2.6 |
>
> | 3 | Droid | Claude Opus 4.6 | 2026-02-05 | Factory | Anthropic | 69.9% ± 2.5 |
>
> | 4 | Mux | GPT-5.3-Codex | 2026-02-09 | Coder | OpenAI | 68.5% ± 2.4 |
>
> | 5 | Deep Agents | GPT-5.2-Codex | 2026-02-12 | LangChain | OpenAI | 66.5% ± 3.1 |
>
> | 6 | Droid | GPT-5.2 | 2025-12-24 | Factory | OpenAI | 64.9% ± 2.8 |
>
> | 7 ● | Ante | Gemini 3 Pro | 2026-01-06 | Antigma Labs | Google | 64.7% ± 2.7 |
>
> | 8 ● | Terminus 2 | GPT-5.3-Codex | 2026-02-05 | Terminal Bench | OpenAI | 64.7% ± 2.7 |
>
> | 9 | Junie CLI | Gemini 3 Flash | 2025-12-23 | JetBrains | Google | 64.3% ± 2.8 |
>
> | 10 | Droid | Claude Opus 4.5 | 2025-12-11 | Factory | Anthropic | 63.1% ± 2.7 |

Traces **densify the feedback signal** by giving agents rich behavior feedback to search across beyond simple scalar rewards.

We get this question a lot: “when should I do harness engineering vs. fine-tuning?” Like most questions in machine learning…it depends. But a general strategy we've seen be very successful is a funnel (or a sandwich) of Harness Engineering -> Fine-Tuning -> Harness Engineering.

![image-10](articles/a45/images/a45-011.jpg)

**图中文字转写（本书编者 AI 读图，非作者正文，未经人工逐字校对）：**

> Harness Eng → Fine-Tune → Harness Eng
>
> A funnel. Start with harness engineering — fast feedback, cheap to swap models. Hit the ceiling, then fine-tune. The
>
> fine-tuned model has a new intelligence landscape — so you harness-engineer again.
>
> Harness Engineering
>
> fast feedback · cheap to swap models
>
> Fine-Tuning
>
> when harness eng hits its ceiling
>
> Harness Engineering, Again

Harness Engineering is often enough for most teams. Teams get immediate feedback and get access to a very **high-bandwidth surface** for transferring their knowledge and observations of errors into their agent. Models get smarter every generation and with that grows their ability to do in-context learning. Teams that take care in preparing good context, tool surfaces, and prompts can very often get good enough performance for their tasks.

But eventually harness engineering hits an intelligence ceiling where simply tweaking the prompt doesn’t create more gains. For both these cases or cases of high inference workloads where you want to distill information into smaller models, fine-tuning makes sense. It’s more involved, requires curating data and doing experiments over longer feedback loops. But reshaping model intelligence towards your tasks is an effective way to increase performance.

And finally once you’re happy with a fine-tuned model, further harness engineering is a good avenue to see how the new model intelligence landscape generalizes to related problems as you use the fine-tuned model across your tasks. If I had to recommend teams one recipe, it would be this one for getting the best tradeoff of rapid iteration and progressive exposure to more complicated fit functions.

### **Takeaways**

It’s difficult to distill the vast landscape of agent improvement, Continual Learning, Environments/Evals, and more into a single talk. But the goal of this talk and write-up was to give teams a practical jumping off point that motivates **why data will be the key driver of agent improvement in the years to come.**

Some brief takeaways:

1. Mining traces is how you discover signals to hill climb on
2. Open model fine-tuning & compound agent systems help you process large scale trace data
3. Continual Learning is about processing & integrating agent data back into agents over long time horizons
4. Agents will produce more data than humans have in history. We need to update our tooling to process it.

Our research team at LangChain Labs is focusing on these problems and helping every team use their data to build better agents. To better data, better evals, and better agents.
