# How (and what) I'm building this week

my stack, instructions, tools and skills

I'm testing a kind-of 'builders log' where I'll talk about the things I built this week, what worked, didn't and give you guys something to tinker with this weekend.

I've been thinking about doing this for weeks but I like to really 'see' what the end output looks like before I run with it.

But that's just procrastinating.

So I told myself I can't open my new MacBook until i've sent this 🥹.

I'd appreciate feedback if you like this style of email and what you build with it!


#### What did I build this week?

1. **Become a builder.**

1.3k people signed up for this workshop I hosted last week \[i'll do more\]. But Codex crapped out on me during it (hence the new MacBook). I wanted to put together a cookbook to go through everything.

It just ended up as a step-by-step tutorial. It's boring. Are you going to read one screen then switch to your tool and do it? maybe.

Instead, I've been working on an interactive cookbook you give to your agent and it *teaches you as you're building* .

At the end, you'll have built and deployed your own site with all the new concepts you covered whilst building it.

It's been hard to get this cookbook right, so lets count this as alpha0.1. Please let me know how it went for you, what your site looks like, where it fell short etc and I'll improve it.

What do to:

* Open Codex/Claude Code desktop app

* Create a new project folder

* Open a chat session in that folder

* Copy this url (the instructions) into your agent, hit enter:

> `https://gists.sh/bentossell/a4e5e7048e8a355ec56cf3db86169ae2 `

* You can choose 'Full Access' on Codex and 'Bypass permissions' on Claude if you feel comfortable (this project just creates a new website for you). Alternatively accept permissions as you go.

I recommend highly reading the agents output, look at what it was thinking in between your prompts.

Fill your site up with any concepts you don't know and [share them](https://x.com/bentossell), I'd love to see.

*Disclaimer: Codex may produce uglier designs than Claude.*

2. **Visualise skill.**

One issue from the above cookbook was visualisations. I think it's really helpful when learning about code systems.

All my attempts looked like 💩 and then Claude shipped their visualisations yesterday. Good timing.

So I reverse-engineered it and released it as a skill you can add to any agent. Codex still has poor design taste but it's much better with the skill than without, trust me!

This is my first GitHub project to get over 200 stars!

Just give the link to your agent and say 'install this skill'.

[![](images/a08-003.jpg)
Ben Tossell@bentossell](https://x.com/bentossell/status/2032212463735701803?s=20)

[i turned this into a skill](https://x.com/bentossell/status/2032212463735701803?s=20)[github.com/bentossell/vis...](https://github.com/bentossell/visualise)

![](images/a08-004.jpg)

Claude @claudeai

Claude can now build interactive charts and diagrams, directly in the chat. Available today in beta on all plans, including free. Try it out: https://t.co/tHPAZRgQkn

5:49 AM · Mar 13, 2026 · 133K Views

19 Replies · 42 Reposts · 771 Likes

3. **Ben's Bites Cookbook site**

A redesign, again.

The previous cookbook site had lots of dead weight from older versions so I wanted to start fresh.

Code is basically free nowadays after all!

It's definitely not finished but in a decent place. This is where I want to upload a bunch of helpful docs to help you build stuff and see a breakdown of how I build stuff.

Still a wip! Not live yet. Needs another design pass - contrast is way off for a start.

[![](images/a08-005.png)

### Book editor: image 1 transcription

The following describes visible source pixels, not the author’s native article prose.

## Overview

The screenshot shows two side-by-side dark-themed **“cookbook”** article designs. There is no explicit rating, model-performance comparison, or AI model selector visible.

## Left design

**Navigation and header**
- “cookbook”
- “← Home”
- Moon icon, apparently a theme control
- **“Bookmark sync for newsletter curation”**
- “Twitter bookmarks → Slack channel with AI auto-classification + web UI”
- Date: **2026-02-03**
- “Tools: Droid ›, bird ›, curl ›, llm, bun ›, hono ›”

**Article text**
> I bookmark everything on Twitter. Interesting threads, product launches, research papers, hot takes. Hundreds of bookmarks.  
> They're my content bank for the newsletter.

> But they just... sit there. I'd forget what I bookmarked. I'd open Twitter, scroll through bookmarks, copy links manually, paste them somewhere. It was friction. And friction kills content pipelines.

“I wanted:”
- “**Bookmarks saved locally ›** — A file I can Grep ›, reference, own”
- “**Posted to Slack ›** — So I see them during the day, they're in my face”
- “**Auto-classified** — Is this news? A product? Research? Thread?”
- “**No manual work** — Runs on a schedule, I just keep bookmarking”

The double asterisks are visibly printed as Markdown characters rather than consistently rendered as bold text.

**Next section**
- **“The first prompt”**
- “I already have a bird › CLI › for Twitter. It can pull bookmarks as JSON ›. So I told my agent what I wanted.”

**Embedded session**
- “SESSION”
- Action: **“Open full session”**
- Timestamp: `2026-02-03T06:07:34.882Z`
- Prompt:
  > i want to create a system for saving links for the newsletter. i bookmark everything on twitter. so how can we get those links sent into a slack channel when i save them or on a cront
- Timestamp: `2026-02-03T06:07:51.973Z`
- “Thinking... (click to expand)”
- “Good question. Let me outline the practical approaches:”
- “## Options” at the bottom edge; the following content is clipped.

A bottom browser/status overlay shows a truncated domain: **“…okbook.bensbites.com”**. Its missing beginning should not be reconstructed.

## Right design

**Navigation and controls**
- “cookbook”
- “guide”
- “concepts”
- “changelog”
- Sun/theme icon
- File label: **“demo.mdx”**
- Controls: **“copy”**, **“Raw”**, **“Rendered”**

**Article**
- **“How I Built a Telegram Bot”**
- “From zero to a working bot in one session with an AI agent.”

**“What We're Building”**
> A Telegram bot that receives messages via webhook ›, passes them to an AI agent, and sends the response back to the chat.

**“The Steps”**

**1 — “Set Up the Project”**
- “Create a new folder and initialise it:”
- Terminal header: `~/repos`
- Visible example:
  ```text
  $ mkdir telegram-bot
  $ cd telegram-bot
  $ npm init -y
  Wrote to /Users/you/repos/my-project/package.json
  ```

**2 — “Get Your Bot Token”**
- “Talk to @BotFather on Telegram. Send /newbot, pick a name, get your token.”

**Security restriction**
- **“Keep this secret”**
- “Your bot token is like a password. Store it in a .env file, never commit it to git.”

### End of image 1 transcription
 left old vs right new

#### What's in my stack - tools, skills, instructions, models

**Models.** I *always* mix them.

* GPT 5.4 XHigh for all 'proper code' - new features, new ideas etc

* Opus 4.6 - for planning, research, less-technical tasks, design (always)

**CLIs (terminal-based tools)**

* [Droid](https://factory.ai/) for when I want to build something properly (their new missions feature is insane, can run for hours by itself and implement stuff end to end) - I'm an investor in the co

* [Pi](https://pi.dev/) is my new other favourite child. It's very fast, and lightweight so your own instructions guide it a lot more than others

Both let you switch from GPT ←→ Claude models (or gemini, etc etc) in one conversation.

I use those in the terminal exclusively. I used [Ghostty](https://ghostty.org/) as my terminal app but now I use [Cmux](https://www.cmux.dev/) which has Ghostty in it, just has a nice sidebar for organising chats, draggable panels and a built-in browser. I do wish it had an easy way to view my files though - until then, I use [Zed](https://zed.dev/) for that.

[![](images/a08-001.png)

### Book editor: image 2 transcription

The following describes visible source pixels, not the author’s native article prose.

## Layout and visible headings

The screenshot shows a dark desktop workspace with a coding assistant on the left, a browser at upper right, and a terminal at lower right.

### Workspace/sidebar
Visible workspace labels:
- `π - become-a-...` — truncated
- `π - repos`
- `π - clawd`
- **Droid** — selected

Associated paths include `~/repos/cookbook`, `~/repos`, and `~/clawd`. These are ordinary local project paths, not secrets.

The coding-assistant tab title is truncated: **“Current Status Check and...”**

## Coding-assistant content

Opening text:
> Let me check the current state of things.

Visible actions:
- **Read** `(spec/progress.md)`
  - “Read 64 lines.”
- **Execute** a change-directory command followed by `git status --short`.

The Git status lists modified and untracked files, including:
- `content/prompts/build-a-site-2.md`
- `spec/progress.md`
- `content/prompts/build-a-site-3.md`
- `scripts/stop-recording.sh`
- `sessions/test-002/`
- `sessions/test-003/`
- `spec/04-curriculum-v2.md`
- `spec/test-run-002.md`
- “... 1 more, Ctrl+O to view”

### “Here’s where things stand:”

**Done:**
- Repo scaffolded — Next.js + MDX, “sfcompute-style design,” core components
- Nutshell system + MDX authoring pipeline
- Interactive cookbook format spec (`spec/02`)
- Curriculum V2 spec (`spec/04`) — 15 stages, 5 cookbooks, meta-learning approach
- Two prompts drafted: build-a-site and build-an-automation
- build-a-site v2 prompt iterated + tested — test-001 scored **4.3/5**; test-002 and test-003 sessions exist

**Uncommitted work:**
- Modified: `build-a-site-2.md`, `progress.md`
- New/untracked: `build-a-site-3.md`, `stop-recording.sh`, `sessions/test-002/`, `sessions/test-003/`, `spec/04-curriculum-v2.md`, `spec/test-run-002.md`, `spec/test-run-003.md`

**Still open from the weekly TODO:**
- Test build-a-site in Claude Code end-to-end
- Write companion MDX pages (nutshells, diagrams)
- Enhance CopyBlock for long prompts
- Test build-an-automation prompt
- Deploy site to Vercel with both cookbooks live
- Record a session for session-view snippets

Closing prompt:
> What do you want to tackle next?

### Model, mode, permissions, and controls
- **Auto (High) - allow all commands**
- **Opus 4.6 (Medium)**
- “shift+tab to cycle modes (auto/spec), ctrl+L for autonomy”
- “ctrl+N to cycle models, tab for reasoning”
- Bottom indicators include **GHOSTTY** and **MCP ×**
- Context indicator: **<1%**

No explicit restriction is shown; the displayed permission setting instead says **“allow all commands.”** No model-comparison table is present.

## Browser content

- Tab: **Ben’s Bites | Substack**
- URL: `https://www.bensbites.com/`
- Site heading: **BEN’S BITES**
- Actions: search icon, share icon, **Subscribe**, **Sign in**
- Navigation: **Home**, **Community**, **Work with us**, **Archive**, **About**

Visible article:
> **Make any media searchable**

Subtitle:
> web access CLIs, sandboxes and another openclaw clone

- Date: **MAR 12**
- Heart count: **63**
- Comment icon
- Restack/repost count: **1**
- Share icon

## Lower-right terminal

Tab: `~/repos/cookbook`

Visible text:
```text
Last login: Fri Mar 13 14:49:13 on ttys044
You have new mail.
cookbook bentossell$
```

### End of image 2 transcription
 cmux in action - my daily view

**Agent Apps** or whatever we're calling these 3 panel agent interfaces;

* [Codex app](https://openai.com/codex/) - really nice user experience, super approachable

* [Claude Code/Cowork](https://claude.com/download) on the desktop app - I very rarely use these but have this week with some testing. I'm not won over by these yet.

* [T3 Code](https://t3.codes/) - this is nice, snappy and will support multiple agents but for now just Codex. Until it supports other agents I've not been reaching for it over Codex for GPT work.

  * *I saw Theo's video 'leaking' a command to get an early version. I didn't know it'd be open source when released so I installed it and asked gpt 5.4 xhigh to reverse engineer it exactly - it did it no problem!*

**Skills**

* `frontend-design` from Anthropic \[[link](https://skills.sh/anthropics/skills/frontend-design)\]

  * It works well but I don't *feel* like it should when I read the prompt 😅. I'm just waiting for the [ui.sh skill](https://ui.sh/) to be released so I can use that (from the Tailwind guys).

* `json-render` from Vercel \[[link](https://skills.sh/vercel-labs/json-render)\]

  * This is a great 'generative ui' skill that can spin up interfaces suuuuuper fast. I use it to make zapier/n8n canvases of automations I've got set up on my Mac-Mini. The team are pushing updates almost every day. I need to play around with it more.

[![](images/a08-002.png)

### Book editor: image 3 transcription

The following describes visible source pixels, not the author’s native article prose.

## Dashboard overview

- **Title:** Workflow Visualiser
- **Subtitle:** Interactive pipeline maps
- **Workflow count:** 6 workflows
- **Selected workflow:** Content Engine Cron
- **Description:** “launchd-driven ingest and classification workflow running 3x daily.”
- **Stage count:** 6 stages

### Workflow names in the sidebar

1. Build Pipeline — “Core cookbook build flow from…” **[unclear: clipped remainder]**
2. Content Engine Cron — “launchd-driven ingest and…” **[unclear: clipped remainder]**
3. Demo Video Pipeline — “From idea capture to rendered…” **[unclear: clipped remainder]**
4. Email Triage — “Inbox triage loop with clear safet…” **[unclear: clipped remainder]**
5. Heartbeat — “Five-times-daily operator briefin…” **[unclear: clipped remainder]**
6. Cookbook Full Pipeline — “End-to-end production pipeline…” **[unclear: clipped remainder]**

## Selected workflow: steps and labels

The badges describe **work type**, not execution results. No running, successful, failed, or paused status is displayed.

| Stage | Step | Work-type badge | Visible description / additional labels | File count |
|---|---|---|---|---|
| 1 | Cron Trigger | Automated | “launchd fires at 7am, 12pm, 6pm UK” | “1 files” |
| 2 | Run Ingest | Automated | “Executes run-ingest.sh script” | “1 files” |
| 3 | Fetch Sources | Automated | “Pull bookmarks, RSS feeds, GitHub stars” | “1 files” |
| 4 | Classify | Agent Work | “AI classifies each item: buildable, newsletter, skip”; “LLM classifier” | “1 files” |
| 5 | Tag Buildable | Agent Work | “Items tagged buildable:true get a build_angle description”; “LLM enrichment” | “1 files” |
| 6 | Write Candidates | Automated | “Append to candidates file for Clawd to surface in heartbeats” | “2 files” |

File sections are collapsed; filenames and contents are not shown.

## Flow relations and restrictions

The visible arrows form one left-to-right chain:

**Cron Trigger → Run Ingest → Fetch Sources → Classify → Tag Buildable → Write Candidates**

- **Schedule:** Three daily trigger times: **7am, 12pm, and 6pm UK**. No more precise timezone or daylight-saving rule is shown.
- **Classification outcomes:** `buildable`, `newsletter`, `skip`.
- **Explicit condition:** Items tagged `buildable:true` receive a `build_angle` description.
- No separate routes for `newsletter` or `skip` are drawn.
- No retries, failure paths, approval gates, permissions, rate limits, or other restrictions are displayed.
- The other five workflows are listed, but no connections between them and this workflow are drawn.

### End of image 3 transcription
 this is how i visualise my automations

* `agent-browser` from Vercel

  * My go-to for my agents. Spins up a chrome browser, looks at my site, takes screenshots, navigates, clicks, records the screen etc etc - basically use the browser like a human. There's a '`dogfood`' tag which grabs all the errors, and writes a report to fix. I am bumping into it not being able to bypass sites with Cloudflare 'bot detection' - like OpenAI. Irony isn't lost on me.

* `react-doctor` from aiden \[[link](https://github.com/millionco/react-doctor)\]

  * This has been great making sure I'm using best-practices when my agents use React (quite often). It slots in when things have been built and tests/checks are happening and it nearly always catches something to fix.

> **What about skill prompt injection?**   
> It can happen. I've not experienced it. Use reputable sources like [Skills.sh](https://skills.sh/) (from Vercel) or just ask your agent to re-create the skill and check for any security issues. Tools like Codex app have a `create-skill` skill you can use - just ask the agent.

**Other tools**

* **[exe](https://exe.dev/)** lets you spin up virtual servers really easily, has an in-built agent to help if you get stuck. Overall made it super easy for me to feel comfortable with servers - which I wasn't previously.

  * *You'll want another server if you have an automation or agent you want 'always on'. If it's on your computer, it won't run if your lid is closed!*

* **[here.now](https://here.now/)** - im always spinning up sites for random ideas or even just to present info nicely so i can view it on the go. this is a free tool to give your sites a custom url in no-time at all.

  * *I liked this and the founder so much that I invested this week!*

* **Vercel** . Vercel and Cloudflare are mortal enemies on X. I've got half of my deployed sites and domain names on both of these. I want to just pick a default one and Vercel's edging it for me because I'm using a lot of their tools and skills. But honestly this could change by tomorrow.

* **[gists.sh](https://gists.sh/)** - I love tiny tools like this. GitHub has 'gists' which are quick ways to have a file on a url you can share or keep private - easily readable by agents. But it's ugly. This tool makes them super nice to share -which is why I put my interactive cookbook in one.

Tools on my list to tinker with:

* [Context7 CLI](https://x.com/enesakar/status/2031887459085377887) - docs

* [Browserbase Fetch API](https://www.browserbase.com/blog/fetch-api) - scraping sites. Need to see browserbase vs agent-browser too

* [Ramp agent card](https://agents.ramp.com/cards) - credit cards for agents

* [Replit Agent 4](https://blog.replit.com/introducing-agent-4-built-for-creativity) - shall I do a head to head of vibe coding tools?

* [Web to Design](https://www.magicpath.ai/documentation/features/web-to-design) - Turn any website into an editable UI.

#### What's in my AGENTS.md

> *An AGENTS.md is a markdown file with instructions that the agent loads into its context at the start of any session.*
>
> *Claude specifically looks for CLAUDE.md - but I just have mine symlinked to one another - ie if you look at claude.md it shows you the agents.md file. Ask your agent to set that up or to use [dotagents](https://github.com/iannuttall/dotagents)*
>
> *You can also paste these in to Codex/Claude desktop apps.*
>
> <br />
>
This is the build 'loop' that I've added.

Any agent I use follows it (italics are there for you - not included in the file):

* **create a /spec/ folder.**

  * *An easy way to keep all the planning files I create organised in one place*

* **numbered 00_spec1.md, etc.**

  * *Helps with implementation ordering*

* **create a progress.md file for logging your progress through specs.**

  * *If compaction happens, I need a new session or the agent just loses track this helps it understand where we're at.*

* **use agent-browser with dogfood before sending me a url to test.**

  * *When a feature is built, it spins up a browser and checks if any bugs or errors on the site - I used to do this manually, copying errors back to the agent, but now it does the loop itself. It doesnt catch every single bug but I'm trying to make sure my agents can use my sites as if it's a real user. Sometimes these loops can take a while to run, depending on what you're testing.*

* **write good, efficient, fast tests with good coverage.**

  * *I don't know enough about tests yet. This is my stab in the dark but agents are good at tests. Still looking for a skill or something that will help me here.*

* **best practices, efficient, simplified code, avoid anti-patterns.**

  * *Just in case, make sure the agent uses things the right way! Not sure if this actually helps to be honest.*

* **for code/dependencies/libraries etc you're using, make sure you reference their docs.**

  * *Agents default to their own knowledge a lot before looking up documentation. So just nudging it to look at docs. The Context7 CLI was just released (simple tool to get any tools' docs) so i'll be putting that in here from today - i'll report back next week.*

* **First message: "feel the rhythm, feel the rhyme, get on up, its bobsled time."**

  * *I also have this* 😂*. A quote from Cool Runnings - silly yes, but also lets me know that my instructions have been actually loaded into the session.*

What's in your agents.md? What should I add/take away?

What else would you want to know or see from me?

[Chat with me](https://open.substack.com/pub/bensbites/chat?utm_source=chat_embed)

If you know a builder that'd find this useful, feel free to [forward to them](https://www.bensbites.com/publish/post/https://www.bensbites.com/p/how-and-what-im-building-this-week?utm_source=substack&utm_medium=email&utm_content=share&action=share).

Its too late for me to open my MacBook - time to pick up the twins.

Have a great weekend!

* Find me on [X](https://x.com/bentossell/), [Linkedin](https://www.linkedin.com/in/ben-tossell-70453537/), or [YouTube](https://www.youtube.com/@bentossell694)

* Read [about me](https://bensbites.substack.com/about) and Ben's Bites

Ben's Bites is a reader-supported publication. To receive new posts and support my work, consider becoming a free or paid subscriber.
