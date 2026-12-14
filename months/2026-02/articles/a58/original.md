Very interested in what the coming era of highly bespoke software might look like.

Example from this morning - I've become a bit loosy goosy with my cardio recently so I decided to do a more srs, regimented experiment to try to lower my Resting Heart Rate from 50 -> 45, over experiment duration of 8 weeks. The primary way to do this is to aspire to a certain sum total minute goals in Zone 2 cardio and 1 HIIT/week.

1 hour later I vibe coded this super custom dashboard for this very specific experiment that shows me how I'm tracking. Claude had to reverse engineer the Woodway treadmill cloud API to pull raw data, process, filter, debug it and create a web UI frontend to track the experiment. It wasn't a fully smooth experience and I had to notice and ask to fix bugs e.g. it screwed up metric vs. imperial system units and it screwed up on the calendar matching up days to dates etc.

But I still feel like the overall direction is clear:
1) There will never be (and shouldn't be) a specific app on the app store for this kind of thing. I shouldn't have to look for, download and use some kind of a "Cardio experiment tracker", when this thing is ~300 lines of code that an LLM agent will give you in seconds. The idea of an "app store" of a long tail of discrete set of apps you choose from feels somehow wrong and outdated when LLM agents can improvise the app on the spot and just for you.
2) Second, the industry has to reconfigure into a set of services of sensors and actuators with agent native ergonomics. My Woodway treadmill is a sensor - it turns physical state into digital knowledge. It shouldn't maintain some human-readable frontend and my LLM agent shouldn't have to reverse engineer it, it should be an API/CLI easily usable by my agent. I'm a little bit disappointed (and my timelines are correspondingly slower) with how slowly this progression is happening in the industry overall. 99% of products/services still don't have an AI-native CLI yet. 99% of products/services maintain .html/.css docs like I won't immediately look for how to copy paste the whole thing to my agent to get something done. They give you a list of instructions on a webpage to open this or that url and click here or there to do a thing. In 2026. What am I a computer? You do it. Or have my agent do it.

So anyway today I am impressed that this random thing took 1 hour (it would have been ~10 hours 2 years ago). But what excites me more is thinking through how this really should have been 1 minute tops. What has to be in place so that it would be 1 minute? So that I could simply say "Hi can you help me track my cardio over the next 8 weeks", and after a very brief Q&A the app would be up. The AI would already have a lot personal context, it would gather the extra needed data, it would reference and search related skill libraries, and maintain all my little apps/automations.

TLDR the "app store" of a set of discrete apps that you choose from is an increasingly outdated concept all by itself. The future are services of AI-native sensors & actuators orchestrated via LLM glue into highly custom, ephemeral apps. It's just not here yet.

---

### Media (1 image attached to the post)

![RHR 50 → 45 实验的 8 周训练看板](images/01.jpg)

原图转写（归档补充，图中文字）：

标题：RHR 50 → 45 Experiment。副标题：8-week zone 2 + HIIT plan · Feb 18 — Apr 14, 2026 · Dashboard。

顶部五个摘要格：TOTAL Z2 83m；TARGET 1630m；WEEKS DONE 0 / 1；HIIT WEEKS 0 / 1；WEEK 1 of 8。

图例：Zone 2（绿色方块）；HIIT（红色方块）；Today（蓝色描边方块）。

八个周面板，每周左侧为周次与日期，中间七格为日单元，右侧为「已记录 / 目标区间」、进度条与状态：

| 周 | 日期 | 日单元（左到右） | 已记录 / 目标 | 状态 |
| --- | --- | --- | --- | --- |
| Week 1 | Feb 18–Feb 24 | 37m、45m（第二格为 Today）、Fri、Sat、Sun、Mon、Tue | 83m / 180–210m | 97m Z2 left · need HIIT |
| Week 2 | Feb 25–Mar 3 | Wed、Thu、Fri、Sat、Sun、Mon、Tue | 0m / 200–230m | upcoming |
| Week 3 | Mar 4–Mar 10 | Wed、Thu、Fri、Sat、Sun、Mon、Tue | 0m / 220–260m | upcoming |
| Week 4（DELOAD） | Mar 11–Mar 17 | Wed、Thu、Fri、Sat、Sun、Mon、Tue | 0m / 160–200m | upcoming |
| Week 5 | Mar 18–Mar 24 | Wed、Thu、Fri、Sat、Sun、Mon、Tue | 0m / 230–270m | upcoming |
| Week 6 | Mar 25–Mar 31 | Wed、Thu、Fri、Sat、Sun、Mon、Tue | 0m / 250–300m | upcoming |
| Week 7 | Apr 1–Apr 7 | Wed、Thu、Fri、Sat、Sun、Mon、Tue | 0m / 240–290m | upcoming |
| Week 8（TAPER） | Apr 8–Apr 14 | Wed、Thu、Fri、Sat、Sun、Mon、Tue | 0m / 150–190m | upcoming |

说明：图中 RHR 50 → 45 是实验目标，没有出现任何已测得的静息心率数值；83m、37m、45m 是已记录的 Zone 2 分钟数，其余周次的 0m 是尚未发生的记录值，不是已完成结果。图中未印 bpm 单位，也没有 Zone 2 的心率区间数值。
