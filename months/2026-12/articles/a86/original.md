# Software Ate the World. Now It’s Starving to Death.

Even typing this makes me squirm a little, because I’ve spent the last twenty years building, buying, and holding internet and software businesses.

I love software. I made my whole career buying what I like to call the dry cleaners and car washes of the internet—profitable, unglamorous software companies with sticky recurring revenue—and leaving them alone to compound.

For two decades, SaaS was the greatest business model on earth. High margins, locked-in customers, predictable cash flow. Whole private equity empires—Vista, Thoma Bravo, Constellation Software—built tens of billions in wealth treating software subscriptions like invincible, inflation-protected tollbooths.

Now? I think software is basically over as a category.

We’re a bunch of portrait painters, and the camera just came out.

Fifteen years ago, Marc Andreessen famously wrote that software is eating the world.

Soon, OpenAI, Anthropic, and Google are going to eat software.

Investor Brad Gerstner recently shared a simple mental model for investing right now: “You want to own businesses that get better as the models get smarter.”

When I heard him say this, it stopped me in my tracks.

Sit with it for a second. Which software businesses actually get better when the AI models can do more?

I look around at 95% of the software industry and I struggle to think of many.

Whenever I bring this up at dinners, founder friends immediately point to all the stuff that won’t go away—zombie subscriptions from older customers who never cancel, Fortune 500 bloatware, extreme compliance niches, or 40-year-old mainframe code nobody dares touch.

Then they always cap it off with the same line: “Relax. People said streaming would kill vinyl, too, and there are still record shops!”

Sure. The difference is, the guy who owned a chain of record stores in 1995 flew around on a private jet. Today, he drives a beat-up Ford Taurus.

Software isn’t disappearing—in fact, there’s going to be more of it than ever.

What’s dying are the margins, the moats, and the fortunes of the people who make it.

## Feature Not a Product

You don’t even have to squint into the future to see this happening. Just look at the trail of wreckage over the last two years as OpenAI and Anthropic casually shipped minor product updates that turned billion-dollar companies, hot VC categories, and public SaaS darlings into checkboxes:

- **Stack Overflow:** Monthly questions collapsed by 99% from its peak—falling from over 200,000 a month to around 1,400—because developers stopped leaving their terminals.

- **AI Coding Startups:** First, AI coding wrappers ate traditional dev tools. Now the frontier labs are eating the wrappers. Anthropic launched Claude Code (capturing over half of enterprise AI coding spend practically overnight) and OpenAI shipped Codex, stepping right in front of dozens of VC-backed coding startups. Windsurf (Codeium) saw its CEO poached by Google before getting chopped up and absorbed into Devin; Accel-backed vibe-coding rival Rocket—which was just chasing a $500M valuation—announced it’s shutting down completely.

- **Chegg:** ChatGPT absorbed its entire reason to exist. Chegg laid off two-thirds of its staff and lost 99% of its $14 billion market cap, trading around a buck a share.

- **Character.ai:** Went from a multi-billion-dollar unicorn darling to filing for bankruptcy once ChatGPT Voice, Memory, and custom personas became native features.

- **Tome:** Raised tens of millions from top-tier VCs to be the future of AI slide decks, only to shut down its presentation app completely once Claude Artifacts and ChatGPT started generating decks and docs inline.

- **Jasper & Copywriting SaaS:** Jasper raised at a $1.5 billion valuation, then got gutted the moment ChatGPT Canvas and Claude Projects turned marketing copy and tone-editing into a free default.

- **Notion Mail:** Notion launched its own hyped AI email app, then quietly shut it down after realizing users were bypassing inbox apps altogether and letting standalone AI agents manage their email directly.

- **The $285 Billion "Claude Cowork" Wipeout:** Earlier this year, Anthropic dropped Claude Cowork alongside 11 open-source plugins for sales, finance, legal, and data. A journalist filmed himself building a working Monday.com Kanban clone in under ten minutes, and Wall Street panicked—erasing $285 billion in SaaS market cap in 48 hours.

- **Research Wrappers:** Hundreds of Y Combinator startups built around document Q&A, audio summaries (like Huxe, built by ex-NotebookLM devs, which just shut down), and market research got vaporized overnight by giant context windows and OpenAI’s Deep Research.

- **Website Builders:** Inside our own portfolio, we used to spend thousands of dollars a month on Webflow. Now we spend a fraction of that using ChatGPT sites or Vercel because AI handles the build end-to-end, making hosts like Wix and Webflow feel completely unnecessary.

## One Guy With Claude Just Cloned Adobe’s Entire Deca-Billion-Dollar Software Suite in Ten Days

Everyone already accepts the bloodbath at the low end—calorie trackers, habit apps, basic to-do lists. Instant race to the bottom.

Right now, smart technical founders comfort themselves by looking further up the stack.

They say, “Sure, vibe coding kills wrapper apps. Try using Claude to rebuild Adobe Creative Cloud, or Microsoft Office, or Supabase. You’d be insane—it took thousands of genius engineers decades to build that stuff.”

Except one guy just did exactly this.

Recently, an engineer named Brandon Thomas used Claude to build clean-room, open-source, native Rust clones of seven flagship Adobe apps in about ten days under a project called ArtCraft—Photoshop (PhotoCraft), Premiere, After Effects, Illustrator, Lightroom, InDesign, and Acrobat. PhotoCraft racked up tens of thousands of GitHub stars almost overnight, opens layered .psd files, puts the shortcuts right where your hands expect them, and comes pre-wired so AI agents can drive the whole app.

Then, just for fun, he dropped open-source clones of Word, Excel, and PowerPoint a few days later, with AutoCAD and SolidWorks next on his hit list.

Predictably, software engineers jumped into the replies to scoff: “I downloaded it and the brush tool is laggy! It’s only 60% of Photoshop! Not ready for client work!”

Talk about missing the point. One guy with an AI subscription recreated sixty percent of Adobe’s $200-billion empire in ten days and handed it to an army of developers whose own coding agents are now submitting pull requests around the clock.

But even the people freaking out about open-source clones are still thinking too small.

Open-source knockoffs are just a three-year bridge. A free Photoshop clone on GitHub, or an open-source CRM, still has one massive point of friction: it requires you to switch. You still have to go find it, download it, host it, migrate your files, and learn a new tool. Inertia is a powerful drug, and plenty of businesses would still pay Adobe or Salesforce just to avoid the headache.

The real extinction event is what happens next—when you don't "switch" software at all, because ChatGPT and Claude intercept your intent upstream and simply generate the tool inline.

Think about what happens today when you Google "flights to New York." You don’t click through to Expedia, create an account, and learn their interface anymore. Google upstreamed the query and put a live flight-booking engine right inside the search box.

Now apply that to every piece of software on earth.

## Soon it will take 8 seconds to generate Microsoft Excel.

Fable 5.2 just rebuilt a working version of Microsoft Excel—complete with formulas and pivot tables—from scratch in roughly 50 hours (via @MatthewBerman).

Look at what happens if that rate of improvement simply holds:

**2027:** 7 hours

**2028:** 57 minutes

**2029:** 8 minutes

**2030:** 1 minute

**2031:** 8 seconds

ChatGPT already tipped its hand by launching generative interfaces right inside chat results—ask a question today, and instead of a wall of text, it dynamically builds the cleanest way to interact with the answer, whether that’s an interactive map or a custom data view.

Within three to five years, when you drop a messy CSV into Claude or tell ChatGPT you need to edit a video or track sales leads, it won’t send you a link to Excel, Premiere, or HubSpot. It won’t even tell you to go download an open-source clone. It will spin up the exact interface and underlying software you need right inside the window—in less time than it takes to microwave a burrito.

You don't switch to a competitor. You never even leave the prompt box.

How long until that climbs the rest of the stack and comes for Vercel itself? Or Supabase? PostHog? Even Stripe?

## The End of Focus as a Moat

For my entire career, the single best defense a small software company had against Big Tech was focus.

Whenever people worried that Google, Microsoft, or Apple would crush their startup, the classic startup advice was always the same: “Don’t worry. Big companies can’t focus on your tiny $50-million niche. They only have so many A-player PMs, designers, and engineers, and putting them on a small market is a distraction from their core business.”

Look at how old-school Google gutted TripAdvisor over a decade:

**2010:** You Google "hotels in New York" → Google sends you to TripAdvisor.

**2020:** You Google "hotels in New York" → Google displays its own hotel booking widget right at the top of the page and keeps the toll for itself. RIP TripAdvisor (go check their stock chart from 2015 to today).

Google made hundreds of billions watching what people searched for and building vertical products on top of the highest-traffic keywords.

The only reason B2B software companies survived that era was scarcity of talent and attention. Even Google couldn't justify pulling fifty $500k-a-year engineers, PMs, and UX designers off Search Ads to go build niche software for dry cleaners, veterinary clinics, or mid-market CRMs. Focus was a zero-sum game. Saying yes to flights and hotels meant saying no to ten thousand smaller verticals.

Now, focus is irrelevant.

When programmers, product managers, and designers stop being scarce human headcount and become unlimited background compute, opportunity cost disappears.

OpenAI, Anthropic, and Gemini-era Google don’t have to choose between building a spreadsheet, a CRM, a whiteboard tool, or niche dental software. They can spin up ten thousand autonomous product teams overnight for the cost of electricity.

When the marginal cost to design, code, ship, and maintain software drops near zero, you don’t stop at flights and hotels. You swallow everything, on demand:

**Yesterday:** Ask ChatGPT for the best CRM → It recommends Attio, Pipedrive, and Zoho.

**Tomorrow:** Ask ChatGPT for the best CRM → It builds one tailored to your exact business, migrates your data in thirty seconds, and runs it for pennies on the dollar.

## The Per-Seat Implosion & The "Agent API" Delusion

Even if your customers don't rip out your software for an AI-generated replacement tomorrow, SaaS is walking into a brutal math problem: the death of per-seat pricing.

For twenty years, B2B software printed money by charging $100 a month per human eyeball. What happens when one smart manager supervising five AI agents does the work of a thirty-person customer support or sales team? Even if that company keeps its Zendesk or Salesforce contract, they just canceled twenty-nine seats.

And remember why we needed forty different SaaS subscriptions in the first place: humans can’t read raw databases.

Most enterprise software is just a maze of menus and pretty buttons sitting on top of SQL so human brains can click things. AI agents don’t need pretty Kanban boards or onboarding tooltips. When humans step out of the loop, 90% of "UI" stops needing to exist.

Which brings me to Silicon Valley’s favorite new cope.

Ten years ago, the advice was “Learn to code.”

Two years ago, it was “Learn to prompt.”

Today, the pivot is: “Build agent-friendly APIs! Optimize your SEO so AI agents buy your tool!”

Play that forward five minutes. Where do ruthlessly rational, unemotional AI agents send their dollars over the long run?

To the absolute lowest-cost commodity provider.

Or worse—if the model is smart enough, the agent bypasses you completely and writes the code itself. Frontier models are already capable of rebuilding most of the APIs we pay for every month; we just haven't handed them enough permissions yet.

## Software Is Aluminum Foil

The best historical parallel I’ve heard for what’s happening to software isn’t the printing press or the internet. It’s aluminum.

Two hundred years ago, aluminum was one of the rarest, most precious metals on earth.

Kings literally served state dinners on aluminum plates while lesser guests ate off gold, and master artisans made a fortune crafting it.

Then chemists figured out how to extract aluminum cheaply from bauxite.

Today, we tear off a sheet of aluminum foil, wrap a leftover sandwich in it, and throw it in the garbage.

Here’s the funny thing: the global aluminum industry is infinitely bigger today than it was in the 1800s.

Aluminum is in everything.

Yet every single artisan who made luxury aluminum plates for kings went away.

Today, nobody has a moat just because they know how to make aluminum. The only way to make money in aluminum is owning cheap electricity and massive industrial scale.

AI is doing the exact same thing to code. Soon, spinning up custom software will feel like tearing off a sheet of aluminum foil. Even taste—the last refuge product designers love to cling to—is getting absorbed straight into the models.

After all, what do great designers do with their clients?

There’s a line I love: “Consulting is the art of picking your client’s pocket watch to tell them the time.”

A great designer simply asks a ton of questions to learn about the client’s desires, then translates it into their work.

AI is far better than any human at doing this.

## They’re Going to Drink Your Milkshake

![I DRINK YOUR MILKSHAKE!](images/01-milkshake.png)

[原生动图 MP4](media/01-milkshake.mp4)

<details>
<summary>静态预览</summary>

![I DRINK YOUR MILKSHAKE!](images/01-milkshake.jpg)

</details>

> 原图转写：I DRINK YOUR MILKSHAKE!

So what does the software business actually look like on the other side of this?

It’s going to look a lot like e-commerce: razor-thin margins, unlimited competition, and a brutal way to make a living.

Right now, most founders think "vibe coding" just means indie hackers launching cheap SaaS clones on third-party hosting. Everyone gets that vibe coding equals infinite competition.

What people aren't pricing in is what happens when OpenAI, Anthropic, and Google finish building out their own vertical infrastructure to run the software they generate seamlessly under the hood.

Think Claude’s Artifacts, grown up into secure, self-hosted, self-healing enterprise software.

For twenty years, the dirty secret of SaaS—and the entire thesis behind every software roll-up—was that the moat was never the code.

The moat was switching costs, messy data migrations, and lock-in.

None of those things are actually good for the consumer, it’s just that consumers—unlike AI agents—are lazy.

When an AI can rebuild your product inline and migrate a customer’s database automatically, that moat evaporates. Worse, the AI labs own the prompt box—they're taking your customer before that customer ever even goes looking for you.

Software isn't going away. There’s going to be a billion times more of it in ten years than there is today.

But it’s turning into e-commerce and tin foil—a brutal, near-zero-margin knife fight for everyone except the giants with cheap compute at massive scale, or the rare businesses with real-world assets, proprietary networks, and distribution that don’t rely on an AI gatekeeper to stay alive.

They drink your milkshake. They're about to drink it all up.
