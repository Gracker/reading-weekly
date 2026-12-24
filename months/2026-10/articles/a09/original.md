# Getting good at AI takes time and practice
Many people think<a id="fnref-1"></a>[1](#fn-1) that getting “good at AI” is trivial. Sure, with some early models there were tricks you had to learn,<a id="fnref-2"></a>[2](#fn-2) but current models don’t need them. Even if there are different tricks<a id="fnref-3"></a>[3](#fn-3) that work on current models, the next generation will render them obsolete, so why bother? Just tell the model what you want it to do.

This take is particularly popular with the anti-AI crowd, who scoff<a id="fnref-4"></a>[4](#fn-4) at the idea that AI-reluctant people are being left behind, or that it might be irresponsible to advise other engineers to avoid AI use entirely. According to them, if AI does ever become capable enough to be worth using, they’ll be able to start using it with no learning curve. Is that right?

No. Like most things, getting good at using AI isn’t just about clever tricks. It requires developing long-term skills<a id="fnref-5"></a>[5](#fn-5), which takes time and practice.

### Supplying the right context <a id="supplying-the-right-context"></a>[](#supplying-the-right-context)

One failure mode I’ve seen with people who are new to AI is expecting it to read their mind: for instance, asking it to “solve my issue” without ever saying what the issue is, or asking it about some Slack-related problem without actually connecting your agent to Slack. Agents are flexible and will try their absolute hardest to guess what problem you’re facing and how to solve it, but the guesses will be largely wrong. Skilled AI users will pick up on the fact that the agent is missing key context and backtrack.

Skilled AI users will also reflexively include [why](https://www.seangoedecke.com/tell-agents-the-why/) they want to achieve their current goal, so that the agent has enough context to make decisions. This is often non-trivial: most of us know what we want to do but have to take a second to think about the broader reasons behind it.

### Knowing what the model can and can’t do <a id="knowing-what-the-model-can-and-cant-do"></a>[](#knowing-what-the-model-can-and-cant-do)

AI capabilities are _weird_: they are very good at some tasks and very bad at others, and it’s hard to predict which task falls into which category. For instance, I know that I can ask an agent to come up with new architectural ideas for how to structure a service, but that I shouldn’t ask it to come up with new features that the service can offer. Worse still, there is a third category<a id="fnref-6"></a>[6](#fn-6) of tasks that AI models are bad at but can be prompted into being good: for instance, writing PR descriptions.

Of course, this changes with new models, but less than you’d think. In general, new models get much better at the tasks the old models were already good at, and a little better at the tasks the old models sucked at. So developing a sense of what AI can and can’t do is a surprisingly durable skill.

Really internalizing what the model can do is trickier than it sounds. For instance, I initially struggled to set up MCP servers for GitHub Copilot before realizing<a id="fnref-7"></a>[7](#fn-7) I could just ask Copilot to install its own MCP servers. I now reflexively ask AI agents to do local testing of changes — standing up servers, hammering them with curls, running through variations and edge cases — but it took me a while to realize I could ask for that. I have only just started scheduling a job for 6am my time for an agent to go through messages that have come in from different timezones and do some preliminary investigation. What other capabilities<a id="fnref-8"></a>[8](#fn-8) am I leaving on the table?

### Knowing what mistakes the models make <a id="knowing-what-mistakes-the-models-make"></a>[](#knowing-what-mistakes-the-models-make)

Reviewing AI-generated code is a substantially different skillset from reviewing human-written code. There are whole categories of bugs — off-by-one errors, for instance — that human-written code is prone to but AI-generated code is not. Similarly, there are mistakes that are rare in human-written code but are very common in AI-generated code. I’ve written about how these tend to be mistakes of [misalignment](https://www.seangoedecke.com/human-ai-partnerships-are-for-alignment-not-capability/): over-engineering some areas that humans would know aren’t important, or trading off important requirements in order to satisfy made-up ones, and so on.

Reviewers used to human-written code are often dazzled by the superficial fluency of AI-generated code. It’s always exhaustively commented and tested and uses sophisticated language features. If a human programmer produced code like this, you’d be inclined to trust their judgment that a mutex is required in this case — but with an AI programmer, you ought to be very suspicious about new mutexes, which are often introduced to satisfy completely insignificant edge cases.

### Rapidly skim-reading AI slop <a id="rapidly-skim-reading-ai-slop"></a>[](#rapidly-skim-reading-ai-slop)

This skill is kind of silly, but it’s so practically important I have to include it. AI models produce a lot of useful output, but it’s often lost in a thick forest of verbiage. Once you’ve read enough of it, you can sort of just let your eyes flow over the phrasing until you get to the specific claims and evidence. If you’re not used to this, you will waste a lot of time and emotional energy trying to cut through the foliage.

### Will these skills be made obsolete too? <a id="will-these-skills-be-made-obsolete-too"></a>[](#will-these-skills-be-made-obsolete-too)

It’s possible that these skills are also temporary. Maybe in the future the agent will just do what we want perfectly, freeing us from the need to actually read its output. Maybe model tooling will get good enough to automatically supply the right context, and the models will get good enough to be able to do everything and make no mistakes. Maybe! But that would require the models to get so good that humans aren’t needed at all.

Don’t be a doomer. Like chess, software’s centaur age — the period where a human-machine pairing can beat individual humans or machines — may last [decades](https://www.seangoedecke.com/softwares-centaur-age-may-last-decades/). Developing skills for the centaur age is still worthwhile, just like it was worthwhile to learn Angular or React even though it seemed likely that those frameworks would be obsolete<a id="fnref-9"></a>[9](#fn-9) in a decade.

### Conclusion <a id="conclusion"></a>[](#conclusion)

I’ve left a lot of skills out: knowing when to abandon or steer an agent session, how to break work up between agents, when to trust AI claims and when to verify, how to minimize costs by using smaller models, and so on. On top of all that, even though it’s not _durably_ useful to stay up to date with the current set of tricks (plus knowing which model is the best for which tasks), it’s still very useful in the short-term. Keeping up without getting lost is a skill in its own right.

It shouldn’t be surprising that working with AI involves actual skills. It’s like working with a really weird person: a savant with mad skills in some areas and huge gaps in others, a prolific but inexpert communicator, a workaholic with no long-term memory, and so on. If you were a manager and had someone like that as your employee, you could likely get a lot of value out of them, but it would take time<a id="fnref-10"></a>[10](#fn-10) to figure out how.

If you’re deliberately avoiding using AI, you are likely being left behind by the people who aren’t. If you’re advising other people to avoid AI completely, you are doing them no favors. I do think it’s a mistake to go _fully_ into AI, because [LLMs reward expertise](https://www.seangoedecke.com/llms-reward-expertise/), which is best gained by hand. However, if you never practice using AI, you are never going to get good at it.

* * *

1.  <a id="fn-1"></a>I see it all the time, most recently [here](https://multiverse.soulism.net/post/323400#comment_2458094) and [here](https://fishbowl.pastiche.org/2026/10/26/ai-skills) (in fairness: that post does think there’s skill involved, just not _durable_ skill).

    [↩](#fnref-1)
2.  <a id="fn-2"></a>Like asking it to think step-by-step or saying “you are a skilled software engineer” at the start of the prompt.

    [↩](#fnref-2)
3.  <a id="fn-3"></a>Like offering [moral support](https://www.seangoedecke.com/ai-models-need-moral-support/).

    [↩](#fnref-3)
4.  <a id="fn-4"></a>In fact, they often believe that AI users are literally damaging their brains. As I’ve said [a few](https://www.seangoedecke.com/your-brain-on-chatgpt/) [times](https://www.seangoedecke.com/how-does-ai-impact-skill-formation/), I think this idea is mistaken.

    [↩](#fnref-4)
5.  <a id="fn-5"></a>Incidentally, the reuse of the word “skills” to refer to “job-specific dynamically-loaded prompts” has made this post a nightmare to write.

    [↩](#fnref-5)
6.  <a id="fn-6"></a>There’s not even consensus on which tasks are in which category. Many people think LLMs are great at writing prompts for other LLMs, but I think they’re terrible (overly prescriptive, etc). This is obscured by the fact that LLMs can manage swarms much more efficiently than humans, but I think most people agree that having a single subagent is worse than just doing it on the main thread.

    [↩](#fnref-6)
7.  <a id="fn-7"></a>Shout out to my brother, who told me to stop being stupid and just ask the robot to do it.

    [↩](#fnref-7)
8.  <a id="fn-8"></a>I could list like six other things here (e.g. asking agent sessions to get second opinions from the latest Gemini/OpenAI models). If you want me to write a post on that, email me.

    [↩](#fnref-8)
9.  <a id="fn-9"></a>As it turned out, those people were wrong: React was pretty good, and [the end of ZIRP](https://www.seangoedecke.com/good-times-are-over/) meant that the framework treadmill stopped, so React skills continue to be useful today.

    [↩](#fnref-9)
10.  <a id="fn-10"></a>In no small part because you can’t trust their own claims about their abilities.

     [↩](#fnref-10)

* * *

If you liked this post, consider [subscribing](https://buttondown.com/seangoedecke) to email updates about my new posts, or [sharing it on Hacker News](https://news.ycombinator.com/submitlink?u=https%3A%2F%2Fwww.seangoedecke.com%2Fgetting-good-at-ai-takes-time-and-practice%2F&t=Getting%20good%20at%20AI%20takes%20time%20and%20practice).
