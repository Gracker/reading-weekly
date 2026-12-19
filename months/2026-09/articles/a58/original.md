# Meta Keeps Apologizing For Muse. Its Explanations Miss the Point Entirely

The company’s new AI Agent for the masses is causing the company to explain why it doesn’t always behave as expected.

EXPERT OPINION BY [JASON ATEN](https://www.inc.com/author/jason-aten), TECH COLUMNIST [@JASONATEN](https://x.com/jasonaten)

Sep 23, 2026

![](articles/a58/images/a58-001.webp)

When Meta launched Muse earlier this month, there were a lot of reasons to be optimistic. [AI agents aren’t new](https://www.inc.com/jason-aten/stop-calling-everything-ai-its-just-computers-doing-computer-stuff.html), but most of them are more of an abstract idea than something consumers have latched on to. Mostly that’s because they require a reasonable amount of technical know-how to dream up useful ways to put them to work, and then get them set up.

Muse is different. [Meta](https://www.inc.com/jason-aten/a-california-jury-just-said-what-people-already-thought-about-instagram-and-youtube/91322450) built Muse as a dedicated Linux virtual machine in the cloud, gave it memory, storage, and an [agent capable of using a browser](https://www.inc.com/jason-aten/4-things-mark-zuckerberg-just-said-about-ai-that-should-concern-you.html). Then, it made the whole thing available through an app anyone can use. It’s remarkably capable.

That’s genuinely impressive. Meta deserves credit for taking something that has mostly been used by developers and early adopters and turning it into a product accessible to millions of regular people. In fact, Muse has already been [downloaded more than 2.5 million times](https://www.cnbc.com/2026/09/21/meta-muse-personal-ai-agent-downloads.html), according to Sensor Tower data.

The problem is, it’s also kind of a nightmare. It isn’t clear if it’s an actual nightmare, or if it just feels like it’s doing nightmare-ish things

If you haven’t read my piece about [Muse uploading all my private text messages](https://www.inc.com/jason-aten/metas-new-muse-ai-agent-read-my-private-messages-i-never-asked-it-to/91408202) and then hallucinating an explanation, you probably should. The short version, however, is that if you give it Full Disk Access on a Mac, it will do things way beyond what you’ve asked it to do. And I’m a pretty tech-savvy person, and I did not give Muse permission to access my messages, and I never once asked it to perform a task that would have required it to do that. Still, it started sending me push notifications about texts I was receiving from my editor as well as my podcast co-host.

When I asked Muse how it knew what I had been talking about, it told me it could see notification previews from my Mac. When I pushed further, it told me it couldn’t give me “the exact plumbing.” It turns out the robot just made that up. The real answer was much worse.

David Singleton, who leads Meta Superintelligence Labs, later explained that Muse doesn’t monitor notifications on your Mac. Instead, if Messages access is enabled, Muse syncs data from the Messages database. He said Muse had incorrectly explained how the feature worked and apologized: “That’s on us.”

In another case, Singleton responded to another post on Threads from a user concerned that [Muse had attempted to hack its Gmail](https://www.threads.com/share/DLKITTmTC/). “The issue was the result of an “off-policy” transcript composition that led to model hallucination,” Singleton responded. “We have shipped a fix for this issue and deployed it to all Muses. We are sorry for the frustration which some users experienced during this time and appreciate the feedback from the community.”

At some point, if you have to go around explaining that you didn’t do a good enough job explaining things, you might have a bigger problem on your hands. Especially if the thing you’re explaining is why it’s totally normal that users are being surprised by the amount of personal information your product is accessing.

In my case, I had explicitly declined to connect Messages. Yet when I looked at Muse’s settings afterward, Messages was enabled, and I found that it had synced more than 187,000 rows from my Messages database. It also has a sync for your photos and Notes, though neither had been uploaded to the Muse computer in the cloud as far as I can tell.

The real problem with Singleton’s explanations is that they are very obviously targeted at people who understand permissions and agentic workflows. The thing is, Muse, the product, is targeted at people who understand that they never asked it to read their text messages, and suddenly it’s taking the initiative to upload their entire message history.

I have reached out to Meta’s PR team twice and Singleton twice to ask how that happened. Neither has responded to my inquiries. Singleton, however, continues to post long threaded responses to other people raising questions about Muse.

And my experience isn’t the only reason people are raising questions about Muse. WIRED’s Reece Rogers found Muse repeatedly suggesting that he [give it more information](https://www.wired.com/story/metas-muse-is-better-at-surveilling-than-helping-me/). After he mentioned wanting to save for a vacation, Muse suggested connecting to his checking and savings accounts. It also suggested scanning his entire inbox, photographing important documents and meals, and providing information about his passport and driver’s license.

Amazon, for its part, has now [blocked Muse from shopping on its site](https://www.wsj.com/cmo-today/amazon-stops-metas-muse-at-the-door-61d96798), saying Meta didn’t notify the company that its agent would be accessing Amazon, that Muse doesn’t identify itself as an [AI agent](https://www.inc.com/ben-sherry/what-are-ai-agents-heres-how-they-can-help-you-get-stuff-done/91160443 "ai agent") while browsing, and that it appeared capable of capturing and storing customer credentials.

Looking at the shipping version of the Muse app, I noticed that the code includes evidence that its automated browser goes out of its way to not look like an automated browser. Muse also launches Chrome in a way that disables automation indicators and injects code that hides navigator.webdriver—the standardized property that tells a website a browser is being controlled by automation.

Muse also creates fake values in Chrome for things like browser plugins. That’s designed to create a browser fingerprint that appears more like one belonging to a human, not a robot. It even checks pages for signs that it has been detected or blocked, including CAPTCHAs, “verify you are human,” “access denied,” and Cloudflare’s “Ray ID.” This is especially notable given Amazon’s claim that Muse does not identify itself as an AI agent when visiting its store.

There may be a perfectly reasonable explanation for all that stealth robot browsing. And, to be fair, the modern web is notoriously hostile to browser automation. It’s not hard to see that an agent that constantly gets blocked by bot detection wouldn’t be especially useful.

Meta could argue that it’s just doing what’s necessary to make websites function normally when Muse is operating a browser on a user’s behalf, as opposed to an attempt to circumvent anyone’s security. But it does raise an important question of its own: should websites know when an AI agent is interacting with them instead of a human? If I receive a response to the questions I asked Meta, I’ll be happy to include them here.

To be clear, I’m not suggesting Muse is secretly reading everyone’s messages or routinely bypassing macOS security. I still haven’t gotten an answer as to how it was reading my messages with Full Disk Access turned off, but I’d be happy to dig into it with anyone from Meta that wants to help. I am, however, suggesting that trust is the single most important asset any company has, and Meta has a giant Muse-sized trust problem.

You don’t build trust with techno-jargon-filled explanations. You build trust by making a product that people understand, that provides real value, and that respects their wishes as well as their information. That’s especially true at a time when people have so much distrust of AI products—especially agents.

The entire reason Muse is interesting is that it isn’t just a chatbot, but can actually do things for you. But that promise also comes with a pretty high bar of responsibility. If your goal is to put a powerful AI agent on millions of devices, you have to be incredibly clear about what’s happening, and what people are agreeing to.

If your primary audience does not understand what Full Disk Access means, you should not surprise them with “I’m reading your text messages.” It’s unreasonable to expect them to learn about things like virtual machines, permission architectures, macOS TCC, Sentinel agents, or database synchronization in order to understand what the thing is doing or what is happening with their personal information.

Having an agent installed on people’s computers that appears overeager to access their information or take action on their behalf isn’t helpful. It’s terrifying.

Meta has put a tremendous amount of engineering into securing Muse. It has explained how it is built using isolated virtual machines, a separate Sentinel agent that approves external actions, protected credential storage, and permission controls. Those are good things, and they show Meta clearly understands that giving an autonomous agent access to someone’s personal information creates enormous security risks.

But that’s precisely why Meta’s response to the current criticism misses the point entirely. A permission dialog isn’t the same thing as a user’s expectations. Having the technical ability to access information isn’t the same thing as a user understanding how you will access it. And explaining afterward exactly how an AI agent got someone’s information doesn’t answer the question of whether the person expected it to have that information in the first place.

Ultimately, that’s the lesson here. Meta keeps explaining how Muse works. What people really want to know is whether they can trust it.

*The opinions expressed here by Inc.com columnists are their own, not those of Inc.com.*
