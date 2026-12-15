#openclaw #clawdbot

我来把这个坑填上吧！

下午说要把搜索外脑接进龙虾生态，晚上就做完了。

最终方案没用 Perplexica 全家桶，而是只取其中最核心的一层：SearxNG（聚合搜索引擎）。

为什么？

LLM 叠 LLM 是反模式。Perplexica 的链路是：搜索 → 小模型总结 → 返回给你。但你的龙虾本身就是大模型，让一个小模型帮它预消化信息，等于让实习生帮主刀医生看片子。

正确的做法：SearxNG 毫秒级返回原始搜索结果（title + URL + snippet），龙虾自己判断哪条值得深入，需要时再 web_fetch 下钻全文。

适配：OpenClaw Claude Code Antigravity MCP 

零 API key、零成本、全隐私。聚合 Google + Brave + DuckDuckGo + Wikipedia 等 70+ 源。

README 里还写了反爬实战经验——Reddit/知乎这种反爬到变态的网站怎么绕，含 SOCKS 代理方案和 systemd 模板。

链接在评论区！

--------------------------------

我现在越来越用龙虾呢就发现 本地党才是最合适的环境，为啥呢？这套方案我刚才测试 本地的CC抓知乎全文可娴熟了我会贴个图给大家看下，但是 vps 上的反爬太严重了！

知乎原文：《极速登顶全球第一 OpenClaw，能干啥？》

> **原帖引用**
>
> **@YuLin807**: 我来开个坑吧！
>
> 很早之前我知道perplexity 的api可以被引入到龙虾生态中类似于brave api
>
> 那么现在是否可以借助这个开源项目让龙虾检索信息的能力得到更大的提升
>
> 尤其是我们自带就有LLM key不然龙虾也跑不起来，似乎是一个不错的方案！
>
> 列为长期待办，后边有成果从这里抓起来二次回复！

![Image 1](images/a96-001.jpg)

---

## 本书编者补充：原图可见文字与补译

以下为编者依据原图所作的转写与中文补译，使用 AI 辅助，并非原帖新增正文。截图显示一篇 OpenClaw 文章的参考资料与收尾。它能说明当时界面展示了这些文字；本书未据此验证抓取链路、各来源主张，或本地与 VPS 的性能差异。

### 画面上方可见的中文来源

截图从中文清单第 13 条开始，第 1—12 条不在画面内，无法补写。

13. 53AI：OpenClaw 一周实战—10 个人的真实使用场景
14. 知乎：OpenClaw 保姆级教程，国内最佳部署方案
15. PANews：别被炒作蒙蔽，多数人不适合用 OpenClaw
16. 博客园：4000 行代码干翻 OpenClaw？2026 AI 助手三巨头终极对决
17. 绿盟科技：OpenClaw 开源 AI 智能体应用攻击面与安全风险系统剖析
18. 虎嗅：OpenClaw 作为 AI 智能体网关引发热议，解析其核心能力与潜在风险
19. 知乎：这个开源 AI 项目，催生了 127 个赚钱小生意
20. 腾讯云：保姆级教程—手把手教你安装 OpenClaw 并接入飞书

### 「GitHub 排名与增长数据」中的七个英文标题

以下均为截图里的参考条目标题，不代表本书确认了相应排名或增长数字。

- Star History Blog：*OpenClaw Surpasses React – Most Starred Software on GitHub*；OpenClaw 超过 React，成为 GitHub 星标最多的软件项目。
- Winbuzzer：*OpenClaw Overtakes React as GitHub's Most-Starred Project*；OpenClaw 超过 React，成为 GitHub 星标最多的项目。
- Growth Foundry：*OpenClaw 9K to 157K Stars – Viral Growth Case Study*；OpenClaw 从 9,000 到 157,000 星：病毒式增长案例研究。
- The New Stack：*OpenClaw Rocks to GitHub's Most-Starred Status – But Is It Safe?*；OpenClaw 跃居 GitHub 星标榜首——但它安全吗？
- Level Up Coding：*He Built the Fastest-Growing Open Source Project in GitHub History*；他打造了 GitHub 历史上增长最快的开源项目。
- TechCrunch：*OpenClaw Creator Peter Steinberger Joins OpenAI*；OpenClaw 创建者 Peter Steinberger 加入 OpenAI。
- Main Branch：*GitHub Star Leaderboard Analysis*；GitHub 星标排行榜分析。

### 「英文报道（20 篇）」标题对照

1. Forward Future：*What People Are Actually Doing With OpenClaw – 25+ Use Cases*；人们实际在用 OpenClaw 做什么：25 个以上的用例。
2. Hostinger：*OpenClaw use cases – 25 ways to automate work and life*；OpenClaw 用例：自动化工作与生活的 25 种方式。
3. SSNTPL：*I Spent 400 Dollars Testing OpenClaw – An Honest Review*；我花了 400 美元测试 OpenClaw：一份坦诚的评测。
4. Reorx's Forge：*OpenClaw Is Changing My Life*；OpenClaw 正在改变我的生活。
5. Refactoring.fm：*My experience with OpenClaw*；我的 OpenClaw 使用体验。
6. QuantumByte：*Is OpenClaw Worth Using in 2026? Costs, Risks, and Real-World Value*；2026 年 OpenClaw 值得用吗？成本、风险与实际价值。
7. MakeUseOf：*I finally caught up and tried OpenClaw – it's everything you'd expect*；我终于跟上潮流试用了 OpenClaw：它的表现正如你所料。
8. AI/ML API Blog：*OpenClaw Review – Real-World Use, Setup on a 5-Dollar VPS*；OpenClaw 评测：实际使用及在 5 美元 VPS 上的部署。标题未注明计费周期。
9. Medium：*I Spent 47 Dollars Testing OpenClaw for a Week*；我花了 47 美元测试 OpenClaw 一周。
10. Malwarebytes：*OpenClaw – What is it and can you use it safely?*；OpenClaw 是什么，能安全地使用吗？
11. DigitalOcean：*What is OpenClaw? Your Open-Source AI Assistant for 2026*；什么是 OpenClaw？你的 2026 年开源 AI 助手。
12. Creator Economy：*Master OpenClaw in 30 Minutes*；30 分钟掌握 OpenClaw。
13. Towards AI：*A Beginner-Friendly Guide to Running OpenClaw for Free*；适合初学者的免费运行 OpenClaw 指南。
14. freeCodeCamp：*OpenClaw Full Tutorial for Beginners*；面向初学者的 OpenClaw 完整教程。
15. Dan Malone：*OpenClaw Gave My Home Assistant an AI Agent with Opinions*；OpenClaw 给我的 Home Assistant 装上了一个有自己主见的 AI 智能体。
16. Mission Cloud：*How to Create Your Own AI Siri Using Home Assistant and OpenClaw*；如何用 Home Assistant 和 OpenClaw 创建自己的 AI Siri。
17. Medium：*Don't use OpenClaw – Why OpenClaw is dangerous*；不要用 OpenClaw：它为什么危险。
18. Northeastern University：*Why the OpenClaw AI Assistant is a 'Privacy Nightmare'*；为什么 OpenClaw AI 助手是「隐私噩梦」。
19. Medium：*Seven Hard-Won Lessons for Running OpenClaw Without Burning Out*；运行 OpenClaw 而不把自己耗垮：七条来之不易的经验。
20. Cisco Blogs：*Personal AI Agents like OpenClaw Are a Security Nightmare*；像 OpenClaw 这样的个人 AI 智能体是一场安全噩梦。

### 画面下方的说明

底部有点赞、收藏、关注与评论的号召，以及相关阅读《OpenClaw 用例圣经：34 个真实场景全拆解》。再下一行自述：「本文首发于知乎，基于 20 篇中文报道 + 20 篇英文报道 + 7 篇 GitHub 排名数据综合整理。数据截至 2026 年 3 月 3 日。」这属于截图中文章自己的来源说明，不是本书对资料数量或内容的独立核验。
