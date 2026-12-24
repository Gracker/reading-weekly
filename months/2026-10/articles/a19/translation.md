## 我用语音给博客加了个新功能

2026 年 10 月 9 日

今天我给博客上线了一个新功能：[通讯](https://simonwillison.net/newsletters/)页面。我发过的通讯都能在这里查到，既有[每周在 Substack 上发的免费周报](https://simonw.substack.com/)，也有[每月只发给赞助者的月报](https://github.com/sponsors/simonw/)。这个功能几乎全是我靠说话做出来的。我一边做晚饭，一边跟笔记本电脑聊个不停。

#### Codex 语音模式 [#](https://simonwillison.net/2026/Oct/9/built-using-my-voice/#codex-voice-mode)

我用的是 ChatGPT 桌面应用，在 Codex 标签页里打开语音对话模式，连的是本地开发环境。界面长这样：

![ChatGPT 应用分三栏。左边是我最近的对话，中间是对话转写，跳动的黑色圆团表示正在使用语音模式。右边是本地开发服务器上的博客，打开的是通讯页。](images/codex-voice.webp)

> 编者补译（AI 辅助，图中对话节选）：作者问：「嗯，要看你做的那些新公开页面，我该打开哪个网址？」Codex 答：「我确认一下页面。通讯索引和详情页的路由都配好了，生成网址的方法会把已公开的月报指向本站的永久链接，把 Substack 的文章指向 Substack。我先检查一下页面，再把预览发给你。」作者看了预览：「看起来不太对。你截个图就知道，肯定……肯定还能改进，尤其是手机屏幕这么窄的时候。」Codex 给出「通讯索引」和「2026 年 8 月月报」两个链接，说明两页都在本地运行，样式还在调，检查也没结束。随后它报告两页响应正常，15 项通讯测试全部通过，提到排序、链接去向和不让未发布内容出现在公开页面上，并提议一起看看手机布局。右栏预览中，9 月月报只列提纲，注明寄出一个月后公开。

我在本地检出的 [simonwillisonblog](https://github.com/simonw/simonwillisonblog) 项目里开了个会话，先敲了这么一句：

> `Start dev server and open in browser`（启动开发服务器，在浏览器里打开。）

这样我就能预览它接下来要改的网站，之后还可以让它把新页面调出来给我看，一眼就知道进展如何。

然后我点了「Start new voice chat」（开始新语音对话）按钮。注意，*不是*麦克风按钮，是它右边那个。我把笔记本电脑摆在厨房里，方便边做饭边跟它说话。

#### 跟电脑说话 [#](https://simonwillison.net/2026/Oct/9/built-using-my-voice/#talking-to-my-computer)

我对自己想做什么已经相当清楚了。这个 Django 功能也够简单，我确信模型（这次是 GPT-6 Astra High）能搞定。一个新模型、一次数据库迁移、一些视图代码、模板，再加上几个从外部数据源往数据库里填数据的导入函数。

下面是 Codex 记下来的语音转写片段：

> 嗯，它们没有。嗯，这会是一种新的内容类型。嗯，它不会出现在……哦，等等。对，不——我不想让它出现在我的，嗯，标签页和日期归档页上，还有……其实，不对，我想……我不想让它出现在标签页上。也不想让它出现在，嗯，博客首页上。但我想我还是希望它出现在按日期列内容的页面上。比如你翻到 9 月 19 日那一页，要是那天我发过一份通讯，我想让它显示出来。所以……这个——所以我想我们大概需要一个新模型。还有，我希望能搜到它们，呃，Substack 上的那些别让人搜到，因为那些其实只是其他……我博客上已有内容的副本。月报里倒是有独家的内容，特——等它们……发布了，就是说，寄出去一个月后向大家公开了，我希望它们能出现在我的搜索结果里。

看来这番话已经够清楚了，模型居然听懂了我想做什么！[这份 Gist](https://gist.github.com/simonw/a65a22204f6f7228cc59b4bc34d7c7c8) 里有完整转写，连[说话时的磕磕巴巴](https://en.wikipedia.org/wiki/Speech_disfluency)都保留了下来。

我们就这么聊了大约半小时（正好够我做好晚饭）。模型会回话，偶尔问几个问题弄清我的意思，然后就动手改代码。

#### 我们做出了什么 [#](https://simonwillison.net/2026/Oct/9/built-using-my-voice/#what-we-built)

光靠说话，我们居然做到了这一步：

- 在 Django 里新建了一个模型来表示导入的通讯，写好了相应的迁移，还配好了 Django Admin。
- 四种导入都能用了：
    - 通过 RSS 导入最新几篇 Substack 文章。
    - 通过 Substack 没写进文档的 API 导入其余所有文章。GPT-6 Astra 知道这个接口（它直接试了 `/api/v1/archive`），然后为了弄明白怎么分页，搜到了 Karen Spinner 写的[这篇文章](https://wonderingaboutai.substack.com/p/i-connected-my-newsletter-archive)。
    - 从我的 GitHub 仓库 [simonw/monthly-newsletter-archive](https://github.com/simonw/monthly-newsletter-archive) 导入所有已公开的月报。
    - 从一个私有仓库导入最新一期尚未公开、仅供赞助者阅读的月报。
- 做好了 [/newsletters/](https://simonwillison.net/newsletters/) 和 [/newsletters/2026/](https://simonwillison.net/newsletters/2026/) 两个公开归档页。
- 按日和按月归档的页面也会显示通讯，标签页和首页则不显示。
- Substack 周报链接到 Substack；归档月报在本站有各自的页面。
- 接入了我的站内搜索引擎。

就差*那么一点*就能上线了。卡在了导入这一步：Astra 提议从我的本地副本导出数据，好让我导进生产环境，但我想让它像我其他的导入脚本那样工作。部分数据存在 GitHub 私有仓库里，得新建一个 API 密钥。我知道这下得坐到键盘前忙一阵了。

#### 最后审一遍代码 [#](https://simonwillison.net/2026/Oct/9/built-using-my-voice/#finishing-it-with-a-review)

晚饭做好了，我看功能也差不多齐了，就让 Codex 建一个分支，提一个拉取请求（PR）。

我在 GitHub 的 PR 界面里审了代码。基本符合我的要求，只有一个导入脚本用了子进程来调用 Git。有一项导入需要从私有 Git 仓库拉数据，我觉得用 API 更合适。于是我切回键盘，打字让 Codex 改成通过 API 导入。

[这个 PR 后来追加的几次提交](https://github.com/simonw/simonwillisonblog/pull/719)里能看到我审代码时做的改动。我改好了导入方式，又微调了那几个公开页面的显示效果。我又花了半小时打字给它提要求，这才放心合并 PR，部署到生产环境。

#### 最终效果 [#](https://simonwillison.net/2026/Oct/9/built-using-my-voice/#the-end-result)

你可以打开新的[通讯索引页](https://simonwillison.net/newsletters/)看看最后做成了什么样，也可以看看[往期月报的页面](https://simonwillison.net/newsletters/monthly-2026-08-august/)。

![通讯页。图中有两篇带缩略图的 Substack 文章，还有一期仅供赞助者阅读的 LLM 摘要月报，列出了各节标题。右边有两个订阅入口，一个订阅我的 Substack，另一个订阅每月 10 美元的月度简报。](images/newsletters-page.webp)

> 编者补译（AI 辅助，页面正文）：最近几期通讯从上到下依次是 10 月 5 日的《OpenAI DevDay 2026 图文直播》、10 月 3 日的《大语言模型摘要：2026 年 9 月》、9 月 28 日的《2026 年的大语言模型（截至目前）》和 9 月 21 日的《Jev 介绍大语言模型的新形态：系统一，又称决策模型》。
>
> 9 月月报提纲：更多 Fable 级别的模型；价格战；三维图形、Blender 和像素画；大语言模型进军数学；越来越多的意外网络攻击；Datasette 也遭遇了漏洞风暴；我现在用些什么；我这个月发布的软件；2026 年的大语言模型（截至目前）；9 月就到这里！在 GitHub 上赞助我即可提前阅读本期，寄出一个月后公开。已经是赞助者了？去 GitHub 阅读本期。
>
> 右栏：免费通过邮件收到最新文章，约每周汇总一次博客近作，点「在 Substack 订阅」。每月赞助 10 美元，可收到当月最重要的大语言模型进展精选邮件。「花钱让我少给你寄点！」按钮为「赞助并订阅」。

索引页把我最近发的 Substack 周报和 GitHub 赞助者月报混排在一起，最新的排在最前面。再往下翻，就能看到各年归档页的链接。

页面是 GPT-6 Astra 设计的。我从厨房另一头瞄一眼本地预览，口头告诉它我的意见，它再照着改。

#### 适合一心二用，平时我还是更愿意打字 [#](https://simonwillison.net/2026/Oct/9/built-using-my-voice/#better-for-multi-tasking-than-as-a-daily-driver)

OpenAI *特别爱*在 [DevDay 之类的场合](https://simonwillison.net/2026/Sep/29/openai-devday-2026-live-blog/#live-update-504)做这样的语音演示，效果也确实很好。不过我想，我不会天天这么干。

我[以前写过](https://simonwillison.net/search/?q=walking+dog)，遛狗时用手机上的 ChatGPT 语音模式，我能干不少「活儿」。大多是做调研、想点子，偶尔也会让 ChatGPT 写几段代码跑跑测试，干点真正的开发工作。

这次感觉不一样。有了画面预览，碰到嘴上说不清楚的东西，还能随时用键盘打字或粘贴进来。这样跟编程智能体打交道，能做的事就多多了。

不过，一抠起细节，我还是会切回键盘。把示例和报错信息贴进去，或者直接选中要改的代码或功能，依然比费口舌描述来得快。

幸好我主要在家办公。在跟别人共用的办公场所，我可绝不想这么跟电脑说话！

对我来说，最吸引人的地方是能一心二用。平时做饭，我总会放个播客或刷着 TikTok。现在这段时间居然能用来做东西了。

发表于 [2026 年 10 月 9 日](https://simonwillison.net/2026/Oct/9/)中午 12:54 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅我的通讯](https://simonwillison.net/about/#subscribe)。
