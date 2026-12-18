# Everything is about to “go dark”

I’m coming down from spending a few days at [Usenix Security](https://www.usenix.org/conference/usenixsecurity26), right here in my hometown of Baltimore. This means that my days have been taken up with two kinds of conversation: first, explaining to colleagues why Baltimore isn’t actually like [The Wire](https://en.wikipedia.org/wiki/The_Wire). And second, trying not to talk about AI.

Here I’m going to break that second rule.

I have many worries about what AI means for our field, for various definitions of “field”. But in this post I want to focus on just one thing I’ve started worrying about, and it’s a perverse thing: specifically, I’m concerned that AI is going to make software _much too secure._

While that doesn’t sound so bad on the surface, there’s a consequence to this. I mean something very specific: I’m concerned that U.S. intelligence and law enforcement agencies are about to _go dark_, meaning: _that they’re going to suddenly lose a huge portion of their capability_. And that this isn’t going to be simply a problem for those agencies, but also for those of us who value computer security and privacy in general.

### Going Dark, and the era of law enforcement hacking

To explain how we got here, we need to talk about recent history. This actually gives me a real excuse to reference The Wire, just because it’s a perfect snapshot of what electronic surveillance looked like way back in 2002. If you’ve seen the first season, you’ll recall that it’s about cops wiretapping drug dealers who use payphones and burners. The mobile phones in the show are relatively new technology for the time, but from a technological perspective nothing in this scenario would have shocked a cop who jumped forward from, say, 1989.

In less than a decade from the premier, everything in those episodes became totally quaint.

The change began in the late 2000s, thanks to the rise of smartphones and texting. Because smartphones can actually store data as well as conveying it, the contents of those phones quickly became a useful new source of law-enforcement capability. Or they were until 2010, when Apple began encrypting iPhone storage using a key derived from the user’s passcode (Android phones followed shortly thereafter.) The next year, Apple deployed end-to-end encryption in iPhone text messages. By 2014, a tiny texting startup named WhatsApp had gathered 600 million users worldwide. By 2016 those users, now nearly a billion strong, were all using default end-to-end encrypted messaging and calls. These two trends — the move from calls to texts, and texts to _encrypted_ data — happened very rapidly. The chart below gives one view of the transition:

![](articles/a14/images/a14-001.png)

The FBI and law enforcement agencies were not insensitive to what was happening. In 2014, Director Comey announced an initiative called _[Going Dark](https://www.fbi.gov/news/speeches-and-testimony/going-dark-encryption-technology-and-the-balances-between-public-safety-and-privacy)_, which would launch a “_national conversation”_ about what providers could do — or be compelled to do — to make these new communications media legible to law enforcement and counterintelligence.

![](articles/a14/images/a14-002.png)

In 2016, the agency quit talking and took their theory to court. When a terrorist attack left the FBI holding a shooter’s locked iPhone, the agency ordered Apple to [give them access](https://en.wikipedia.org/wiki/Apple%E2%80%93FBI_encryption_dispute). The company [refused](https://www.apple.com/customer-letter/). What broke the stalemate — and, to some extent, ended “Going Dark” itself — was something that neither the FBI nor Apple expected. An outside company announced that there was no need for Apple’s assistance: _[they could simply hack the phone](https://www.abramslaw.com/media/thought-leadership/new-court-decision-the-fbi-apple-the-company-that-broke-iphone-encryption/)_.

The Apple v. FBI case has turned out to be a microcosm of the whole Going Dark debate. For the next decade, law enforcement and intelligence agencies continued to ask for “exceptional access” backdoors, but the urgency was gone. Agencies and manufacturers both knew that law enforcement could and would [purchase targeted hacking tools](https://www.reddit.com/r/apple/comments/1gvk6ff/leaked_documents_show_what_phones_secretive_tech/) like GrayKey (for phone unlocking), or even remote exploitation tools like NSO Group’s Pegasus, if they needed them badly enough. Vendors like Apple and Google continued to play a vigorous defense, closing vulnerabilities as soon as they learned about them. But offensive vulnerability hunters consistently managed to keep the edge.

And now there’s a very good chance that all this is about to be history.

### The era of AI bug hunting is here

This April (just four months ago!) Anthropic announced a [new model called Mythos](https://openai.com/index/putting-frontier-cyber-models-in-more-trusted-hands/) that happened to be unusually skilled at software vulnerability finding. The U.S. government [temporarily blocked](https://www.anthropic.com/news/fable-mythos-access) its export, restricting access to U.S. agencies and trusted vendors. While the ban was dramatic and made for good PR, it turned out to be mostly pointless. [OpenAI](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/), along with Chinese open-weight model labs like [Z.ai](https://www.reuters.com/technology/chinas-zai-says-new-model-nears-anthropics-mythos-5-cyber-defence-tests-2026-08-14/) and [Moonshot](https://www.wired.com/story/moonshot-kimi-k3-ai-model-escape-sandbox/), have since demonstrated that vulnerability finding isn’t something that a single lab is likely to hold a monopoly on. The list of [serious vulnerabilities](https://chatgpt.com/share/6a7f3359-2108-83ea-bd72-3132566ac989) [that these models](https://cvd.z.ai/) have found is getting scarier (or more impressive) by the day.

At first glance, this might seems like good news for the offensive team, and for hackers in general. But I doubt that’s how this will play out in the long term. Defenders are now in the process of patching every bug they can find — often decades worth of bugs — and the backlog feels huge. But they’re making progress. Entire CI toolchains are being rebuilt to incorporate AI-based vulnerability scanning before software ever reaches the point where a human will touch it. While I doubt this means that _every bug_ will be found (even calculating the number of bugs in a piece of code is probably uncomputable), in the real world, it does feel likely that we’re going to hit some sort of a ceiling on the number of useful bugs, and probably we’ll hit it soon.

Thus: over the next two years, major pieces of software are likely to run out of remotely-exploitable bugs.

Obviously _I_ think this is great. But for law enforcement and offensive intelligence agencies, it’s going to be a nightmare. For the first time since 2010, law enforcement might experience what it looks like to really “go dark”, across a huge category of advanced (well-maintained) devices and pieces of software.

### So how is this a problem?

The debate over “exceptional access” mechanisms never really went away. In some places, like the UK, it even [metastasized into something worse](https://support.apple.com/en-us/122234). Here in the US it mostly went into hibernation. Some of the slowdown can legitimately be attributed to expert pushback — academics and industry engineers pointing out the risk that [backdoors might be abused by the very adversaries that Agencies are supposed to be protecting us against](https://en.wikipedia.org/wiki/Salt_Typhoon). But I fear that this was less of a principled pause, and more of a market that was just pricing supply.

The destruction of the low-hanging vulnerability fruit will make law enforcement (and intelligence) agencies’ need much more acute. The demand for _constructed, intentional_ backdoors will re-start in earnest. The result will be enormous pressure on industry to re-architect their systems to make their systems amenable to exceptional access. In some cases, governments will ask for these capabilities in the expectation that they’ll be useful for spying on _other governments —_ a strategy that might have been undetectable in the pre-AI era, but that probably will be less productive now. The results are unpredictable. One result might be that non-US governments entirely remove their dependence on US software.

The worst part about this dynamic is that these potential new backdoors will probably only affect the countries that demand them, meaning that they will be primarily useful for allowing the US to weaken its own systems. This will in turn allow foreign adversaries to find new ways to attack our communications. This deliberate self-sabotage will happen just at a moment when we’re finally getting a handle on securing our own infrastructure.

### So what do we do about it?

I honestly have no idea. This is not a call to action for experts to rally behind a sophisticated plan. Like so many things about the AI revolution, it’s just occurring to me that we’re on a long greasy slide to a place that will look different than where we are today. Just realizing this doesn’t mean that I have any strategy in mind to avoid it. In this case, we’re just going to have to hope that _this time_ we make the right choices, for no other reason than that they’re right.
