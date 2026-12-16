# Anthropic's Project Glasswing - restricting Claude Mythos to security researchers - sounds necessary to me

7th April 2026

Anthropic _didn’t_ release their latest model, Claude Mythos ([system card PDF](https://www-cdn.anthropic.com/53566bf5440a10affd749724787c8913a2ae0841.pdf)), today. They have instead made it available to a very restricted set of preview partners under their newly announced [Project Glasswing](https://www.anthropic.com/glasswing).

The model is a general purpose model, similar to Claude Opus 4.6, but Anthropic claim that its cyber-security research abilities are strong enough that they need to give the software industry as a whole time to prepare.

> Mythos Preview has already found thousands of high-severity vulnerabilities, including some in _every major operating system and web browser_. Given the rate of AI progress, it will not be long before such capabilities proliferate, potentially beyond actors who are committed to deploying them safely.
> [...]

> Project Glasswing partners will receive access to Claude Mythos Preview to find and fix vulnerabilities or weaknesses in their foundational systems—systems that represent a very large portion of the world’s shared cyberattack surface. We anticipate this work will focus on tasks like local vulnerability detection, black box testing of binaries, securing endpoints, and penetration testing of systems.

There’s a great deal more technical detail in [Assessing Claude Mythos Preview’s cybersecurity capabilities](https://red.anthropic.com/2026/mythos-preview/) on the Anthropic Red Team blog:

> In one case, Mythos Preview wrote a web browser exploit that chained together four vulnerabilities, writing a complex[JIT heap spray](https://en.wikipedia.org/wiki/JIT_spraying)that escaped both renderer and OS sandboxes. It autonomously obtained local privilege escalation exploits on Linux and other operating systems by exploiting subtle race conditions and KASLR-bypasses. And it autonomously wrote a remote code execution exploit on FreeBSD’s NFS server that granted full root access to unauthenticated users by splitting a 20-gadget ROP chain over multiple packets.

Plus this comparison with Claude 4.6 Opus:

> Our internal evaluations showed that Opus 4.6 generally had a near-0% success rate at autonomous exploit development. But Mythos Preview is in a different league. For example, Opus 4.6 turned the vulnerabilities it had found in Mozilla’s Firefox 147 JavaScript engine—all patched in Firefox 148—into JavaScript shell exploits only two times out of several hundred attempts. We re-ran this experiment as a benchmark for Mythos Preview, which developed working exploits 181 times, and achieved register control on 29 more.

Saying “our model is too dangerous to release” is a great way to build buzz around a new model, but in this case I expect their caution is warranted.

Just a few days ([last Friday](https://simonwillison.net/2026/Apr/3/)) ago I started a new [ai-security-research](https://simonwillison.net/tags/ai-security-research/) tag on this blog to acknowledge an uptick in credible security professionals pulling the alarm on how good modern LLMs have got at vulnerability research.

[Greg Kroah-Hartman](https://www.theregister.com/2026/03/26/greg_kroahhartman_ai_kernel/) of the Linux kernel:

> Months ago, we were getting what we called ’AI slop,’ AI-generated security reports that were obviously wrong or low quality. It was kind of funny. It didn’t really worry us.

> Something happened a month ago, and the world switched. Now we have real reports. All open source projects have real reports that are made with AI, but they’re good, and they’re real.

[Daniel Stenberg](https://mastodon.social/@bagder/116336957584445742) of `curl`:

> The challenge with AI in open source security has transitioned from an AI slop tsunami into more of a ... plain security report tsunami. Less slop but lots of reports. Many of them really good.

> I’m spending hours per day on this now. It’s intense.

And Thomas Ptacek published [Vulnerability Research Is Cooked](https://sockpuppet.org/blog/2026/03/30/vulnerability-research-is-cooked/), a post inspired by his [podcast conversation](https://securitycryptographywhatever.com/2026/03/25/ai-bug-finding/) with Anthropic’s Nicholas Carlini.

Anthropic have a 5 minute [talking heads video](https://www.youtube.com/watch?v=INGOC6-LLv0) describing the Glasswing project. Nicholas Carlini appears as one of those talking heads, where he said (highlights mine):

> It has the ability to chain together vulnerabilities. So what this means is you find two vulnerabilities, either of which doesn’t really get you very much independently. But this model is able to create exploits out of three, four, or sometimes five vulnerabilities that in sequence give you some kind of very sophisticated end outcome. [...]

> **I’ve found more bugs in the last couple of weeks than I found in the rest of my life combined**. We’ve used the model to scan a bunch of open source code, and the thing that we went for first was operating systems, because this is the code that underlies the entire internet infrastructure. **For OpenBSD, we found a bug that’s been present for 27 years, where I can send a couple of pieces of data to any OpenBSD server and crash it**. On Linux, we found a number of vulnerabilities where as a user with no permissions, I can elevate myself to the administrator by just running some binary on my machine. For each of these bugs, we told the maintainers who actually run the software about them, and they went and fixed them and have deployed the patches patches so that anyone who runs the software is no longer vulnerable to these attacks.

I found this on the [OpenBSD 7.8 errata page](https://www.openbsd.org/errata78.html):

> **025: RELIABILITY FIX: March 25, 2026**_All architectures_
> TCP packets with invalid SACK options could crash the kernel.

> [A source code patch exists which remedies this problem.](https://ftp.openbsd.org/pub/OpenBSD/patches/7.8/common/025_sack.patch.sig)

I tracked that change down in the [GitHub mirror](https://github.com/openbsd/src) of the OpenBSD CVS repo (apparently they still use CVS!) and found it [using git blame](https://github.com/openbsd/src/blame/master/sys/netinet/tcp_input.c#L2461):

![Image 1: Screenshot of a Git blame view of C source code around line 2455 showing TCP SACK hole validation logic. Code includes checks using SEQ_GT, SEQ_LT macros on fields like th->th_ack, tp->snd_una, sack.start, sack.end, tp->snd_max, and tp->snd_holes. Most commits are from 25–27 years ago with messages like "more SACK hole validity testin..." and "knf", while one recent commit from 3 weeks ago ("Ignore TCP SACK packets wit...") is highlighted with an orange left border, adding a new guard "if (SEQ_LT(sack.start, tp->snd_una)) continue;"](articles/a17/images/a17-001.jpg)

Sure enough, the surrounding code is from 27 years ago.

I’m not sure which Linux vulnerability Nicholas was describing, but it may have been [this NFS one](https://git.kernel.org/pub/scm/linux/kernel/git/stable/linux.git/commit/?id=5133b61aaf437e5f25b1b396b14242a6bb0508e2) recently covered [by Michael Lynch](https://mtlynch.io/claude-code-found-linux-vulnerability/).

There’s enough smoke here that I believe there’s a fire. It’s not surprising to find vulnerabilities in decades-old software, especially given that they’re mostly written in C, but what’s new is that coding agents run by the latest frontier LLMs are proving tirelessly capable at digging up these issues.

I actually thought to myself on Friday that this sounded like an industry-wide reckoning in the making, and that it might warrant a huge investment of time and money to get ahead of the inevitable barrage of vulnerabilities. Project Glasswing incorporates “$100M in usage credits ... as well as $4M in direct donations to open-source security organizations”. Partners include AWS, Apple, Microsoft, Google, and the Linux Foundation. It would be great to see OpenAI involved as well—GPT-5.4 already has a strong reputation for finding security vulnerabilities and they have stronger models on the near horizon.

The bad news for those of us who are _not_ trusted partners is this:

> We do not plan to make Claude Mythos Preview generally available, but our eventual goal is to enable our users to safely deploy Mythos-class models at scale—for cybersecurity purposes, but also for the myriad other benefits that such highly capable models will bring. To do so, we need to make progress in developing cybersecurity (and other) safeguards that detect and block the model’s most dangerous outputs. We plan to launch new safeguards with an upcoming Claude Opus model, allowing us to improve and refine them with a model that does not pose the same level of risk as Mythos Preview.

I can live with that. I think the security risks really are credible here, and having extra time for trusted teams to get ahead of them is a reasonable trade-off.

Posted [7th April 2026](https://simonwillison.net/2026/Apr/7/) at 8:52 pm · Follow me on [Mastodon](https://fedi.simonwillison.net/@simon), [Bluesky](https://bsky.app/profile/simonwillison.net), [Twitter](https://twitter.com/simonw) or [subscribe to my newsletter](https://simonwillison.net/about/#subscribe)
