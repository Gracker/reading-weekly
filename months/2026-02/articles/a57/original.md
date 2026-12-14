# Build Your Own Claw Empire: How OpenClaw (and Emerging Claws) Work Under the Hood!


OpenClaw hit 200,000 GitHub stars in 84 days. Fastest-growing software repo in history. People are running autonomous agents on old gaming PCs, posting viral TikToks, managing their entire inbox, and controlling smart homes. All through a text message to their agent on Telegram.

Andrej Karpathy (@karpathy) just bought a new Mac mini specifically to tinker with claws over the weekend. He said the Apple Store told him they're selling like hotcakes and "everyone is confused." That's where we are right now. The biggest names in AI are spending their weekends setting these things up at home.

But here's the thing: most people using OpenClaw have no idea how it actually works.

And that's fine if all you want is to install it and go. But if you want to build with this stuff, or even just understand what's happening under the hood when your agent reads your email and drafts a reply, you need to see the architecture. Not as a dense spec sheet, but as a story. A step-by-step build-up from the simplest possible thing (an LLM calling a tool) to a full autonomous agent running 24/7 on your machine.

That's what this article is. We're going to build an AI agent from scratch, conceptually, one piece at a time. And along the way, we'll look at six real open-source repos that each take a different approach to implementing the same core ideas, from 500 lines of TypeScript to over 400,000.

Think of it like looking at six different cars. They all have engines, wheels, and steering. But one is a go-kart, one is a Tesla, and one is an armored truck. Same DNA, wildly different tradeoffs.

Let's start with the atom.

## Step 1: The Atom. An LLM That Can Do Things

Every AI agent in the world, no matter how complex, starts with exactly one thing: a language model that can call tools.

That's it. An LLM receives a message, decides it needs to do something (not just reply), and makes a "tool call." Essentially: "hey, run this bash command" or "read this file" or "search the web for this." The tool runs, returns a result, and the LLM uses that result to figure out what to do next.

![Image](images/01.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

Step 1: The Atom. Every agent starts here — an LLM that can do things. LLM (Claude, GPT, etc.); Tool (bash, read, write); tool_call; result. This is it. The whole thing. An LLM calls a tool, gets a result, and decides what to do next. Now let's build on this, one piece at a time...

</details>

Before tool calling existed, LLMs were fancy autocomplete machines. They could talk about doing things but couldn't actually do them. Tool calling changed everything. It turned a chatbot into an agent.

The Claude Agent SDK, which powers several of the repos we'll look at, makes this dead simple. You give it one instruction ("Fix the bug in auth.py") and the SDK handles everything. Claude reads the file, figures out what's wrong, edits the code, and even runs the tests. The SDK manages the entire loop (reason, act, observe, repeat) until the task is done. You don't build the loop yourself. Claude does.

This is the atom. Everything else is built on top of it.

## Step 2: Adding Ears and a Mouth. The Messaging Layer

An LLM that can call tools is powerful, but it's useless if the only way to talk to it is through a terminal. You need to give it ears (to hear your messages) and a mouth (to respond) through the platforms you already use.

This is where channels come in.

![Image](images/02.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

Step 2: Adding Ears and a Mouth. An agent needs a way to talk to the outside world. The Human: You. The Agent: Channel (Telegram), Message Bus, LLM, Tools. Message: You → Channel → Message Bus; Message Bus ↔ LLM; LLM calls Tools; reply returns to You. Message comes in via Telegram/WhatsApp/Discord... gets routed to the LLM, which reasons and responds.

</details>

A channel is an adapter that connects your agent to a messaging platform. Telegram, WhatsApp, Discord, Slack, whatever. It translates platform-specific messages into a standard format the agent understands, and translates the agent's responses back into platform-specific output.

Between the channel and the agent, most of these repos insert a message bus: a simple queue that decouples incoming messages from the agent's processing. This matters because you don't want a slow LLM response to block new messages from coming in.

The message flow is simple: your Telegram message hits the channel adapter → gets standardized and dropped on the message bus → the agent picks it up, reasons about it, calls tools if needed → drops a response on the bus → the channel adapter sends it back to Telegram.

Every "claw" repo implements this pattern. The difference is how many channels they support and how they manage routing.

## Step 3: The Agent Loop. The Heartbeat

The agent loop is what separates a chatbot from an agent. It's the core reasoning cycle that runs every time the agent gets a message:

1. Receive a message from the bus

2. Reason about what to do (this is the LLM call)

3. Act on the decision (call a tool, run a command)

4. Observe the result

5. Decide: am I done, or do I need to loop again?

6. Respond when finished

![Image](images/03.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

Step 3: The Agent Loop. The engine that makes an agent autonomous, not just reactive. 1. Receive → 2. Reason → 3. Act → 4. Observe → Done? No: return to Reason. Yes: 5. Respond. This loop is the core of every agent. Nanobot caps it at 20 iterations. NanoClaw delegates it to the Agent SDK. OpenClaw runs it inside a full Gateway orchestrator.

</details>

This loop is the heartbeat of autonomy. Without it, you just have a one-shot Q&A bot. With it, the agent can chain together complex multi-step tasks: read a file, find a bug, fix it, run tests, check if they pass, and report back.

Different repos handle this loop differently. Nanobot implements it explicitly in loop.py with a hard cap of 20 iterations (safety against runaway loops). NanoClaw delegates it entirely to Anthropic's Claude Agent SDK, which manages the loop internally. OpenClaw wraps it inside a Gateway orchestrator that coordinates multiple concurrent loops across different sessions.

The loop is also where safety matters most. If your agent gets stuck in an infinite loop (maybe a prompt injection told it to keep running shell commands) the iteration cap is the difference between "minor annoyance" and "unexpected $500 API bill."

## Step 4: Memory + Skills = A Real Agent

An agent with no memory forgets everything between sessions. An agent with no skills can only use its built-in tools. Add both, and you get something that genuinely feels useful.

## Memory

Memory is how agents persist knowledge across conversations. In most of these repos, memory is beautifully simple: markdown files.

- SOUL.md: the agent's identity, personality, and hard boundaries ("never execute financial transactions")

- MEMORY.md: long-term facts the agent has learned ("user prefers dark mode," "the API key for Postiz is in the .env file")

- HISTORY.md: conversation logs and interaction history

- USER.md: user preferences and instructions

These files get injected into the LLM's context at the start of every session via a Context Builder, a component that assembles the complete prompt from memory files, conversation history, and active skills.

The genius of markdown memory is that it's human-readable and human-editable. You can open SOUL.md in a text editor, tweak your agent's personality, and see the change immediately. No database migrations. No admin panels. Just a file.

## Skills

Skills are the extension mechanism that keeps these repos lean. Instead of building every possible feature into the core codebase, you define new capabilities as SKILL.md files, markdown documents with instructions that teach the agent how to use specific tools or perform specific workflows.

Want your agent to post to TikTok? You don't write a TikTok module. You write a skill file, a plain text document that says: "here are the tools you need (Postiz), here's the workflow (generate 6 slideshow images in portrait, add text overlay on slide 1 with the hook, upload to TikTok as a draft, send the caption for review)." That's it. The agent reads the instructions, understands the workflow, and executes it. Skills are how @oliverhenry 's OpenClaw agent "Larry,"  automated viral TikTok creation and generated 500K+ views in a week. Skills are how people connect their agents to Gmail, GitHub, smart homes, and wallets.

The Claude Agent SDK discovers skills automatically from .claude/skills/ directories and loads them into context when relevant. The model itself decides when to invoke a skill based on the user's request.

![Image](images/04.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

Step 4: Memory + Skills = A Real Agent. Without memory it forgets. Without skills it's limited. Memory: SOUL.md, MEMORY.md, HISTORY.md — persists → Context Builder. Agent Core: Agent Loop, Context Builder. Skills: SKILL.md, /add-telegram, /summarize. Other components: MCP Tools, Channels, Heartbeat/Cron, Sandbox. Skills connect to Agent Loop; Channels, Heartbeat/Cron, Sandbox, MCP Tools connect to Context Builder. This is the complete blueprint. Every 'claw' repo implements these pieces differently — that's where it gets interesting.

</details>

This architecture (agent loop + memory + skills) is the shared DNA across all six repos. Now let's see how each one implements it.

## The Six Claws: Same DNA, Different Tradeoffs

![Image](images/05.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

The Claw Ecosystem. From 500 lines to 400k — same DNA, different tradeoffs. Axes: Features; Code Size. Minimal, focused; More features, more code. NanoClaw: 500 lines TS. Nanobot: 4K lines Py. PicoClaw: Go / <10MB. IronClaw: Rust / Security. ZeroClaw: Rust / Traits. OpenClaw: 400k lines TS, 52+ modules.

</details>

Here's the landscape. Six repos, ranging from 500 lines to over 400,000, each making different bets about what matters most. Let's walk through them.

## NanoClaw: 500 Lines and a Container

Repo: github.com/qwibitai/nanoclaw 
Language: TypeScript (~500 lines) 
Messaging: WhatsApp (via baileys) 
Model: Claude via Agent SDK 
Philosophy: Minimal code, maximum isolation

NanoClaw is proof that you can build a fully functional AI agent in 500 lines of TypeScript that you can read and understand in an afternoon.

The entire architecture fits on a napkin: WhatsApp (baileys) → SQLite → Polling loop → Container (Claude Agent SDK) → Response. That's the whole thing. One Node.js process orchestrating everything.

But the real innovation is in the security model. NanoClaw gives each WhatsApp group its own isolated Linux container. Not an application-level permission check. A real OS-level boundary. On macOS, it uses Apple Container (lightweight VMs that ship with macOS Tahoe). On Linux, it uses Docker.

![Image](images/06.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

NanoClaw: Container Isolation. 500 lines of TS. Each group gets its own Linux container. Host Process (Node.js): WhatsApp → SQLite → Polling Loop; Scheduler; IPC. Polling Loop connects to Container: Group A, Group B, Group C. Each has Claude Agent SDK; Group A and B show CLAUDE.md and Workspace. Each group = isolated OS container. No shared memory. Agent can't access files outside its mounted directory.

</details>

Each container has its own filesystem, IPC namespace, and process space. The agent inside Container A literally cannot access files in Container B, regardless of any bugs or prompt injections in the agent's code. The security boundary is the OS, not the application.

This is a fundamentally different approach to security than OpenClaw, which relies on application-level permission checks (allowlists, pairing codes, config flags). NanoClaw's approach means your attack surface is 500 lines of auditable TypeScript plus the OS container runtime. Nothing else.

The tradeoff? NanoClaw is intentionally opinionated: one LLM (Claude), one platform (WhatsApp), one database (SQLite), one target machine (Mac). It says "no" to generality and says "yes" to simplicity. The philosophy is that with new models arriving every 3-6 months, code doesn't need to stand the test of time. Better agents will simply rewrite it.

Skills work through Claude Code's skill system. Want to add Telegram support? You don't modify the core. You add a skill file at .claude/skills/add-telegram/SKILL.md that teaches Claude Code how to transform the installation.

@karpathy called this out specifically. He said the NanoClaw approach to configurability "slightly blew my mind" because it doesn't use config files at all. It uses skills. The /add-telegram skill instructs the AI agent how to modify the actual code to integrate Telegram. His takeaway: the new meta is to write the most maximally forkable repo, then have skills that fork it into any desired configuration. No config mess. No if-then-else monsters. Just plain-language instructions that the agent executes to reshape the codebase itself.

Best for: People who want to understand exactly what their agent can do. People who care deeply about security isolation. People who want to audit their entire agent in one sitting.

## Nanobot: The MCP-First Approach

Repo: github.com/HKUDS/nanobot 
Language: Python (~4,000 lines) 
Messaging: Telegram, Discord, WhatsApp, Slack, + 5 more 
Models: Claude, GPT, DeepSeek, Gemini, + 8 more providers 
Philosophy: Ultra-lightweight, MCP-first, research-ready

Nanobot comes from the Data Intelligence Lab at the University of Hong Kong, and it was designed to answer a question: what is the absolute minimum code needed to build a fully functional multi-platform AI agent?

The answer: about 4,000 lines of Python. That's 99% smaller than OpenClaw.

!["Nanobot: MCP-First Architecture" ](images/07.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

Nanobot: The MCP-First Approach. 4,000 lines of Python. Everything plugs in via MCP tools. Channels: Telegram, Discord, WhatsApp, Slack, + 5 more → Message Bus (asyncio) → Agent Core. Agent Core: AgentLoop, ContextBuilder, SkillsLoader, MemoryStore. Providers: Claude, GPT, DeepSeek. MCP Tools: Web Search, File System, Code Exec, Image Gen, + Any MCP. Additional blocks: Cron / Heartbeat, Sessions, SOUL/USER.md. MCP-first: the agent is a thin orchestrator. Everything interesting happens in the tools you plug in.

</details>

Where NanoClaw delegates everything to the Claude Agent SDK, Nanobot implements its own agent orchestration with a clean layered architecture. Five major components:

The AgentLoop (loop.py) runs the core reasoning cycle with a hard 20-iteration cap. The ContextBuilder (context.py) assembles the prompt from SOUL.md, USER.md, memory, and skills. The MessageBus (bus/queue.py) uses asyncio queues for non-blocking pub-sub routing. The SkillsLoader manages "always-loaded" skills (full content in every prompt) and "on-demand" skills (summary only until activated). The MemoryStore converts conversations into searchable facts.

The key design decision is MCP-first architecture. Nanobot acts as a thin orchestrator. The interesting stuff happens in the MCP tools you plug into it. Web search, file operations, image generation, code execution: these are all external MCP tool servers that the agent connects to at startup. Adding a new capability means plugging in a new MCP server, not modifying the core codebase.

The provider system is equally clean. A single Provider Registry routes LLM calls to any of 12+ providers. Adding a new provider requires exactly two steps. No if-elif chains or scattered logic.

Performance is impressive: ~100MB RAM, 0.8-second startup, and it can run on modest hardware. But it's the developer experience that really shines. At 4,000 lines, a competent developer can understand the entire codebase in a few days and start modifying it with confidence. It's a teaching tool as much as a product.

Best for: Developers who want to understand agent architecture deeply. Researchers who need a clean, hackable codebase. Anyone who wants multi-platform messaging without the weight of OpenClaw.

## OpenClaw: The Full Platform

Repo: github.com/openclaw/openclaw 
Language: TypeScript (~400,000+ lines) 
Messaging: 11+ platforms (WhatsApp, Telegram, Discord, Slack, Signal, iMessage, Matrix, Teams, Google Chat, Zalo, WebChat) 
Models: Claude, GPT, DeepSeek, Ollama, Mistral, + more 
Philosophy: Feature-complete, production-ready, batteries included

OpenClaw is the original. Created by Peter Steinberger (@steipete), it is the project that sparked the entire "claw" ecosystem. 200,000+ GitHub stars. 5,700+ community-built skills on ClawHub. macOS, iOS, and Android companion apps. The Tesla of AI agents: full-featured, polished, and opinionated about doing things right.

![Image](images/08.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

OpenClaw: The Full Architecture. 400,000+ lines of TypeScript. 52+ modules. The complete platform. Channels (11+): WhatsApp, Telegram, Discord, Slack, Signal, iMessage, Matrix, Teams, Google Chat, WebChat, + More → Gateway (WebSocket): Sessions, RPC, Router, Config, Canvas, Control UI → Agent Runtime: LLM Layer, Tool Registry, Memory, Skills, Sandbox. Ecosystem: ClawHub (5,700+ Skills), macOS App, iOS App, Android, Browser. LLM Providers: Claude, OpenAI, DeepSeek, Ollama. Tailscale Remote Access.

</details>

The architecture is a three-layer hub-and-spoke design:

Layer 1: The Gateway is a WebSocket server (port 18789) that acts as the central nervous system. It manages sessions, routes messages, coordinates channels, serves the web UI, and handles configuration. The Gateway is the only process that holds channel sessions. Everything else connects through it.

Layer 2: Channel Adapters connect to messaging platforms. Each adapter runs independently (one failing channel doesn't crash the Gateway) and standardizes messages into a unified format. OpenClaw supports 11+ built-in channels with architecture for infinite extension.

Layer 3: The Agent Runtime executes the AI loop: assembles context, invokes the LLM, executes tool calls, streams responses back. Multiple agents can coexist on one Gateway with multi-agent routing based on sender IDs.

The skill ecosystem is where OpenClaw really separates from the pack. With 5,700+ skills on ClawHub, your agent can do almost anything: manage Gmail and Calendar (Gog skill), summarize web pages and PDFs (Summarize skill), automate GitHub workflows, generate images, edit PDFs, control smart home devices, track crypto portfolios. Skills install with a single command and extend the agent without touching core code.

The memory system is sophisticated: hybrid search combining BM25 full-text and vector embeddings, all stored locally in Markdown. The sandbox runs tool execution in Docker containers with network isolation. Remote access works through Tailscale.

On February 14, 2026, Steinberger announced he is joining OpenAI and transitioning the project to an open-source foundation. A move that actually strengthens the project's long-term independence (hopefully), since it will be governed by the community rather than a single person. The community is massive, active, and building constantly.

The tradeoff is complexity. Over 400,000 lines of TypeScript across 52+ modules takes weeks or months to fully understand. Startup takes ~6 seconds. Memory usage hovers around 1.5GB. Karpathy put it bluntly: he's "a bit sus'd" to give his private data and keys to what he called a 400K-line vibe-coded monster that is being actively attacked at scale. He pointed to reports of exposed instances, RCE vulnerabilities, supply chain poisoning, and malicious skills in the registry. His words: "a complete wild west and a security nightmare." That's not a dismissal of OpenClaw. It's a recognition that something this big, moving this fast, with this much community contribution, creates a massive attack surface. For many people, the tradeoff is perfectly fine. They want a complete product, not a learning exercise.

Best for: People who want the most complete, battle-tested AI agent platform available. People who value a massive ecosystem of skills and community support. People who don't need to understand every line of code.

## IronClaw: Security First, Written in Rust

Repo: github.com/nearai/ironclaw 
Language: Rust 
Database: PostgreSQL + pgvector 
Philosophy: Privacy-first, defense-in-depth, zero trust

IronClaw is what happens when security researchers look at the agent ecosystem and decide to build it right. Remember Karpathy's concerns about exposed instances, RCE vulnerabilities, and supply chain poisoning? IronClaw is the direct answer to that. A ground-up Rust reimplementation with a security model that would make a paranoid sysadmin smile.

![Image](images/09.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

IronClaw: Full Architecture. Rust + Defense-in-Depth + PostgreSQL. IronClaw Runtime (3.4MB binary). Telegram, Discord, WhatsApp, WebChat → Security Pipeline: TLS + SSRF Guard, Endpoint Filter, Credential Vault, Injection Scanner → safe → Agent Core: Loop, Context, LLM Provider Router → tool calls → WASM Sandbox: Web Tools, File Tools, MCP Tool Servers → heavy tasks → Docker Isolation: CPU/mem/time limits. Memory: PostgreSQL + pgvector; BM25 + vectors (RRF). AES-256-GCM Credential Store; 22 regex leak scanners (Aho-Corasick). 3.4MB binary | <10ms startup | 7.8MB RAM.

</details>

![Image](images/10.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

IronClaw: Defense in Depth. Every layer is a security boundary. Written in Rust. No shortcuts. Layer 1: TLS 1.3 + SSRF Protection + Rate Limiting. Layer 2: Endpoint Allowlisting + Prompt Injection Detection. Layer 3: Credential Encryption (AES-256-GCM) + Leak Detection. Layer 4: WASM Sandbox: Tool A, Tool B, MCP. Layer 5: Docker Isolation: Intensive Tasks, File Operations. Binary: 3.4MB | Startup: <10ms | Memory: 7.8MB. 22 leak-detection patterns | Aho-Corasick scanning. Credentials never exposed to tool layer.

</details>

The security architecture has five layers, each a hard boundary:

Layer 1: Network. TLS 1.3 encryption, SSRF protection, rate limiting per tool.

Layer 2: Request filtering. Endpoint allowlisting (HTTP requests restricted to explicitly approved hosts/paths), prompt injection pattern detection, content sanitization.

Layer 3: Credential management. Secrets encrypted with AES-256-GCM, injected at host boundaries. Tools never see raw credentials. 22 regex patterns with Aho-Corasick optimization scan all requests and responses for credential leaks in real-time.

Layer 4: WASM sandbox. Untrusted tools run in isolated WebAssembly containers with capability-based permissions. No ambient access to the system.

Layer 5: Docker isolation. Intensive tasks run in Docker containers with per-job resource limits (CPU, memory, execution time).

The numbers are striking: 3.4MB binary, <10ms startup, ~7.8MB memory usage. Compare that to OpenClaw's 28MB+, 6-second startup, and 1.5GB memory. Rust's zero-cost abstractions deliver performance that Node.js simply can't match.

IronClaw uses PostgreSQL with pgvector for memory, implementing hybrid search via Reciprocal Rank Fusion (RRF). It combines full-text BM25 scoring with vector similarity into a single ranked result set.

Best for: High-security environments. People handling sensitive data. Production deployments where prompt injection and data exfiltration are real threats. Anyone who wants enterprise-grade security in an open-source agent.

## PicoClaw: The $10 Agent

Repo: github.com/sipeed/picoclaw 
Language: Go (95% AI-bootstrapped) 
Messaging: Telegram, Discord, QQ, DingTalk, LINE, WeChat 
Philosophy: Run anywhere, on anything, for almost nothing

PicoClaw asks a radical question: what if your AI agent could run on a $10 piece of hardware?

![Image](images/11.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

PicoClaw: The $10 Agent. Go binary, <10MB RAM, any arch. Channels: Telegram, Discord, QQ, DingTalk, LINE, WeChat → Go Agent Core: Agent Loop, Context Builder, LLM Router (7+), Tool Executor, Whisper (Groq), 95% AI-written → 7 Personality Files: AGENTS.md, SOUL.md, USER.md, TOOLS.md, IDENTITY.md, HEARTBEAT.md, MEMORY.md → Runs On: RISC-V, ARM, x86, Raspberry Pi, LicheeRV, Old phones. <10MB RAM | <1s startup | 0.6GHz. Single Go binary, cross-compiled. One-click deploy on Zeabur. Pre-v1.0 | Edge-first | IoT-ready.

</details>

Written in Go for cross-platform single-binary compilation, PicoClaw runs on <10MB of RAM and starts in under a second on 0.6GHz processors. It targets RISC-V, ARM, and x86 architectures, meaning it can run on a LicheeRV-Nano, a Raspberry Pi, an old phone, or a cloud server.

But the really wild part is how it was built: 95% of the codebase was written by AI agents. The development team used an AI-bootstrapped approach where agents drove the architectural migration and code optimization, with humans providing feedback and course corrections. The agents literally helped evolve their own code.

The personality system uses seven markdown files (AGENTS.md, SOUL.md, USER.md, TOOLS.md, IDENTITY.md, HEARTBEAT.md, MEMORY.md) that define everything about the agent's behavior. Changing your agent's personality means editing a text file, not writing code.

The tradeoff: PicoClaw is pre-v1.0 with some unresolved network security issues. It's more of a pioneer than a polished product. But for edge computing and IoT scenarios (imagine an AI assistant running on the thermostat in every room of a hotel) it opens doors that heavier frameworks physically can't fit through.

Best for: Edge computing and IoT deployments. Resource-constrained environments. People who want to experiment with AI agents on unusual hardware. The experimentally inclined.

## ZeroClaw: Swap Everything

Repo: github.com/zeroclaw-labs/zeroclaw 
Language: Rust 
Database: SQLite (embedded, no external deps) 
Philosophy: Trait-driven architecture, zero vendor lock-in

ZeroClaw's tagline could be: "what if you could swap every component without changing code?"

![Image](images/12.jpg)

<details>
<summary>Original-image transcription (archive supplement)</summary>

ZeroClaw: Swap Everything. Rust | 13 Traits | Zero Lock-in. Channel Trait: Telegram, Discord, WhatsApp, Slack, + 4 more → Agent Core: Agent Loop Trait, Context Trait, Security Trait, Observability Trait, Tool Trait; 13 traits total → Provider Trait: Claude, GPT / Ollama, DeepSeek, + 19 more; Memory Trait: SQLite hybrid, BLOBs + FTS5, BM25 + cosine, No ext. DB needed → Swappable: LLM provider, Memory backend, Channels, Security policy, Tool runners, Observability; All via config; No code changes. 3.4MB binary | <10ms startup | <5MB RAM | 22+ LLM providers | Zero vendor lock-in.

</details>

Built in Rust with a trait-driven architecture, ZeroClaw defines 13 core traits: abstractions that decouple every subsystem from its implementation. The Provider trait abstracts LLM providers (22+ implementations). The Channel trait normalizes messaging platforms. The Memory trait abstracts storage backends. The Tool trait enables plugin execution. And so on.

The practical result: you can swap your LLM provider from Claude to a local Ollama model, change your memory backend from SQLite to PostgreSQL, add a new messaging channel, or implement a custom security policy. All through configuration. No code changes.

The memory system deserves special mention. ZeroClaw implements hybrid vector + keyword search entirely within SQLite. Embeddings stored as BLOBs with cosine similarity, FTS5 virtual tables with BM25 scoring, and a configurable weighted merge. No Pinecone, no Weaviate, no external vector database. Everything runs locally in a single file.

Performance matches IronClaw: 3.4MB binary, <10ms startup, <5MB runtime memory.

Best for: Teams with diverse infrastructure needs. Anyone who wants to start with one LLM provider and easily switch to another. Production deployments that need operational flexibility. People allergic to vendor lock-in.

## The Full Picture: Side by Side

Here's how all six stack up across the dimensions that matter:

![Image](images/13.png)

<details>
<summary>Original-image transcription (archive supplement)</summary>

| | NanoClaw | Nanobot | PicoClaw | IronClaw | ZeroClaw | OpenClaw |
|---|---|---|---|---|---|---|
| Language | TypeScript | Python | Go | Rust | Rust | TypeScript |
| Code Size | ~500 lines | ~4K lines | ~41K lines (95% AI) | ~128K lines | ~144K lines | ~400K+ lines |
| Startup | Fast | 0.8s | <1s | <10ms | <10ms | ~6s |
| Memory | Low | ~100MB | <10MB | ~7.8MB | <5MB | ~1.5GB |
| Channels | WhatsApp | 9+ | 6+ | 4+ | 8+ | 11+ |
| LLM Providers | Claude (SDK) | 12+ | 7+ | 6 (+ OpenAI-compat) | 22+ | 6+ |
| Security Model | OS containers | Application | Application | WASM + Docker | Trait-based | App + Docker |
| Memory System | CLAUDE.md | Markdown + graph | Markdown | PostgreSQL + pgvector | SQLite hybrid | Markdown + hybrid |
| Skills | Claude Code skills | Markdown SKILL.md | Markdown configs | MCP + plugins | Trait plugins | ClawHub (5,700+) |
| Best For | Auditing, security | Learning, research | Edge, IoT | High security | Flexibility | Everything |

</details>

## Gaps and Opportunities: What's Missing

After studying all six repos deeply, patterns emerge. And so do gaps. Here is where the ecosystem needs work:

1. Multi-Agent Collaboration Is Still Primitive

Most repos treat the agent as a single entity talking to a single user. But real-world use cases increasingly need agents that collaborate: a research agent gathering data, a writing agent drafting content, and an editing agent polishing it. NanoClaw supports "Agent Swarms" via the Agent SDK, and OpenClaw has basic multi-agent routing, but nobody has cracked elegant multi-agent orchestration with shared state and conflict resolution.

Opportunity: A lightweight multi-agent coordination layer that works across any "claw" repo.

2. The Testing Story Is Weak

How do you test an AI agent? Unit tests for the message bus, sure. But how do you test that your agent handles prompt injection correctly? That it doesn't hallucinate when parsing ambiguous emails? That it gracefully degrades when an API is down? The testing frameworks barely exist.

Opportunity: An agent testing framework with scenarios for security, reliability, and correctness. Think Playwright, but for agent behavior.

3. Observability and Debugging Are Afterthoughts

When your agent does something weird at 3 AM, how do you figure out why? Session logs exist, but there's no equivalent of application performance monitoring (APM) for agents. No tracing across tool calls. No dashboards showing reasoning patterns. ZeroClaw has built-in observability traits, but the ecosystem overall is flying blind.

Opportunity: An agent observability stack. Trace the full reasoning chain from message received to response sent, with tool call latency, token usage, and decision quality metrics.

4. Skill Quality and Safety Verification

OpenClaw's ClawHub has 5,700+ skills, but verifying that a skill is safe is still largely manual. KoiSecurity's Clawdex scanner helps, but the ecosystem needs automated skill auditing at scale: static analysis, sandboxed execution testing, and reputation scoring.

Opportunity: An automated skill safety pipeline. Run every skill through security checks before it hits the registry.

5. The On-Ramp for Non-Developers

Setting up any of these repos still requires command-line comfort. The gap between "interested non-developer" and "running agent" is too wide. PicoClaw's one-click deployment on Zeabur is a step in the right direction, but the ecosystem needs a truly no-code path.

Opportunity: A hosted managed service for lightweight claws. Think "Vercel for agents."

6. Cross-Claw Skill Portability

Skills written for OpenClaw don't work in Nanobot. NanoClaw's Claude Code skills don't transfer to IronClaw. Each repo has its own skill format and discovery mechanism. The MCP protocol standardizes tools, but the higher-level concept of skills (which combine instructions, tools, and context) isn't standardized.

Opportunity: A universal skill format spec that works across all "claw" implementations. The OCI (Open Container Initiative) of agent skills. Something that is theoretically part of agentskills.io standard, and works across all "claws".

7. Voice and Multimodal Interaction

Most repos focus on text messaging. PicoClaw has Whisper transcription via Groq for Telegram voice messages, and OpenClaw's macOS app has voice wake, but the ecosystem hasn't seriously tackled camera input, screen sharing, or real-time voice conversation. As models get multimodal, agents need to be multimodal too.

Opportunity: A shared voice/vision adapter layer that works with any claw repo's channel system.

8. Offline and Local-First AI

All repos currently require API access to cloud LLM providers (with Ollama/vLLM for local models as the exception). True local-first operation, including a capable enough local model running on consumer hardware, is still a stretch goal. PicoClaw's edge focus and ZeroClaw's SQLite-only memory get closest, but the models themselves remain the bottleneck.

Opportunity: Tight integration with distilled, quantized models optimized for specific agentic tasks rather than general conversation.

## Where to Start

If you've read this far, you probably want to actually try one of these.

Here's the path I'd recommend:

If you're a developer who learns by reading code: Start with NanoClaw. You'll understand the entire thing in an afternoon. Then read Nanobot's source to see how multi-provider, multi-channel architecture works. The conceptual jump from NanoClaw to Nanobot to OpenClaw is smooth.

If you just want a working agent today: Install OpenClaw. The ecosystem is massive, the community is active, and the skills library means you can add capabilities without writing code.

If security is non-negotiable: IronClaw. The WASM + Docker dual sandbox with credential injection is the most rigorous security architecture in the ecosystem.

If you're deploying to unusual hardware: PicoClaw. Nothing else can run a real agent on $10 hardware with <10MB of RAM.

If you want maximum flexibility: ZeroClaw. The trait-driven architecture means you can start with one configuration and evolve without rewriting code.

The beautiful thing about this ecosystem is that understanding any one of these repos teaches you the patterns behind all of them. The agent loop. The message bus. The channel adapter. Memory as markdown. Skills as extensions. These ideas recur everywhere, just implemented differently.

Learn the pattern once, build with any of them.

## The Bigger Picture

We are in the early days of a Cambrian explosion for AI agents. Karpathy framed it well: just as LLM agents were a new layer on top of LLMs, claws are now a new layer on top of LLM agents, taking the orchestration, scheduling, context, tool calls, and persistence to the next level. OpenClaw proved the concept. The lightweight alternatives are the ecosystem maturing.

The community's response maps directly to real needs: I need to understand what my agent is doing (NanoClaw). I need it to run on cheap hardware (PicoClaw). I need it to be secure enough for production (IronClaw). I need it to be flexible enough for my weird infrastructure (ZeroClaw).

Peter Steinberger built the cathedral. The community is building the bazaar.

And there is something Karpathy said that captures why this moment feels different from previous AI hype cycles. He talked about the appeal of a physical device on your desk, "possessed by a little ghost of a personal digital house elf." Not a cloud service. Not a chatbot in a browser tab. A thing in your house that knows your preferences, runs your errands, and gets better over time. That's the vision these repos are building toward.

And we are just getting started. The repos are evolving fast. Weekly releases, new skills daily, architectural experiments that push the boundaries. If you're interested in AI agents as more than a buzzword, now is the time to dig in, understand the patterns, and start building.

The agent loop is waiting for your first message.

Have questions about any of these repos? Found a gap I missed? Building something in the "claw" ecosystem? Let me know. I'd love to hear what you're working on.

Repos referenced in this article:

- OpenClaw: The original, full-featured platform

- NanoClaw: 500 lines, container isolation

- Nanobot: 4K lines, MCP-first, research-ready

- IronClaw: Rust, security-first

- PicoClaw: Go, runs on $10 hardware

- ZeroClaw: Rust, trait-driven flexibility
