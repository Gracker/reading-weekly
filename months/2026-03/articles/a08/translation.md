# 我这周在做什么，以及怎么做

我的工具栈、指令、工具和技能

我想试着写一种「构建者日志」，聊聊这周做了什么，哪些行得通、哪些不行，也给大家留点周末可以动手折腾的东西。

这个念头已经盘旋好几周了，但我总想先真正「看见」最终成品会是什么样，再开始做。

可这就是拖延。

于是我告诉自己，发完这封邮件之前，不准拆新 MacBook 🥹。

如果你喜欢这种邮件形式，或者用这里的东西做出了什么，希望告诉我！

#### 这周我做了什么？

1. **成为构建者。**

上周我办的这场工作坊有 1,300 人报名［以后还会办］。但 Codex 在过程中掉了链子（所以才买了新 MacBook）。我本来想整理一本 cookbook，把全部内容走一遍。

最后却写成了按步骤操作的教程。挺无聊的。你会读完一屏，再切到自己的工具里照着做吗？也许会吧。

所以，我转而做了一本交互式 cookbook：把它交给你的智能体，它会在你动手构建的过程中教你。

完成时，你会用上过程中学到的新概念，构建并部署自己的站点。

这本 cookbook 很难打磨到位，先把它算作 alpha0.1 吧。请告诉我你的使用体验、站点长什么样、哪里没做好，我会继续改。

具体做法：

* 打开 Codex 或 Claude Code 桌面应用。
* 新建一个项目文件夹。
* 在该文件夹中打开聊天会话。
* 把下面这个 URL（里面是指令）复制给智能体，按回车：

> `https://gists.sh/bentossell/a4e5e7048e8a355ec56cf3db86169ae2 `

* 如果你觉得可以接受，可以在 Codex 选择「Full Access」，在 Claude 选择「Bypass permissions」（这个项目只会为你创建一个新网站）。也可以每一步都自行批准权限。

我强烈建议认真阅读智能体的输出，看看它在你每次输入提示之间想了些什么。

把不懂的概念都填进自己的站点，然后[分享给我](https://x.com/bentossell)，我很想看看。

*声明：Codex 生成的设计可能比 Claude 难看。*

2. **Visualise 技能。**

上面那本 cookbook 遇到的一个问题是可视化。我觉得学习代码系统时，可视化很有帮助。

我做出来的东西全都像 💩，然后 Claude 昨天发布了可视化功能，时机刚好。

于是我把它逆向还原，发布成可以加到任何智能体里的技能。Codex 的设计品位还是不太行，但用了这个技能之后，比不用好得多，相信我！

这是我的第一个超过 200 星的 GitHub 项目！

只要把链接交给智能体，说「安装这个技能」就行。

[![Ben Tossell 头像](images/a08-003.jpg) Ben Tossell @bentossell](https://x.com/bentossell/status/2032212463735701803?s=20)

[我把这个做成了技能](https://x.com/bentossell/status/2032212463735701803?s=20)：[github.com/bentossell/visualise](https://github.com/bentossell/visualise)。

![Claude 头像](images/a08-004.jpg)

Claude @claudeai

Claude 现在可以直接在聊天里创建交互式图表和示意图。今天起，所有套餐（包括免费版）都可以使用 beta 版。试试：https://t.co/tHPAZRgQkn

2026 年 3 月 13 日上午 5:49 · 13.3 万次浏览

19 条回复 · 42 次转发 · 771 次点赞

3. **Ben's Bites Cookbook 网站**

又改了一次设计。

旧版 cookbook 网站积累了很多历史版本留下的包袱，我想从头来过。

毕竟现在写代码基本不要钱了！

它肯定还没做完，但已经有个不错的样子。我想在这里上传一批有帮助的文档，让大家学着做东西，也拆解我是怎么做东西的。

还在开发中！尚未上线。还得再改一轮设计——光是对比度就很不对劲。

![左为旧版，右为新版](images/a08-005.png)

### 本书编者：原图一文字补译

这张图比较两种 cookbook 界面，左旧右新；原图没有模型性能比较或评分。

左侧标题为「用于新闻通讯选材的书签同步」，副题为「Twitter 书签 → Slack 频道，带 AI 自动分类和网页界面」，日期为 2026-02-03。工具一栏列出 Droid、bird、curl、llm、bun、hono。导航是「cookbook」「← 首页」和月亮主题图标。

正文写道：「我在 Twitter 上什么都收藏。有趣的讨论串、产品发布、研究论文、热门观点，几百条书签。它们是我写新闻通讯的内容库。」「但它们就……放在那里。我会忘记收藏过什么；打开 Twitter，翻书签，手动复制链接，再粘贴到别处。这很费劲，而这种阻力会毁掉内容流水线。」

「我想要的」包括：

- 书签保存在本地——一个可以用 Grep 搜索、引用、自己掌握的文件。
- 发到 Slack——白天能看见，直接摆在眼前。
- 自动分类——这是新闻、产品、研究还是讨论串？
- 不用手工操作——按计划运行，我只管继续收藏。

下一节标题为「第一个提示词」：「我已经有一个用于 Twitter 的 bird CLI，可以把书签拉成 JSON。所以我把需求告诉了智能体。」

下方是「会话」，有「打开完整会话」按钮。时间戳为 `2026-02-03T06:07:34.882Z`，提示词为：「我想创建一个为新闻通讯保存链接的系统。我在 Twitter 上什么都收藏，所以，怎样才能在我收藏时或按 cront［原图如此］把这些链接发到 Slack 频道？」接着的时间戳为 `2026-02-03T06:07:51.973Z`，显示「正在思考……（点击展开）」，以及「好问题。让我概述一下实际可行的做法」。底部只露出「选项」标题，后续内容未拍入；底部状态条只显示域名片段 `…okbook.bensbites.com`，不补全。部分 Markdown 粗体符号在界面中原样显示。

右侧导航是「cookbook」「指南」「概念」「更新日志」和太阳主题图标。文件标签为 `demo.mdx`，控件为「复制」「原始」「渲染」。标题为「我是怎样搭建 Telegram 机器人的」，副题为「与 AI 智能体合作，一个会话就从零做出可用机器人」。

「我们要做什么」：「一个 Telegram 机器人，通过 webhook 接收消息，将消息传给 AI 智能体，再把响应发回聊天。」

「步骤」：

1. 「建立项目」——「创建新文件夹并初始化」，终端位置为 `~/repos`，示例代码保持原样：

```text
$ mkdir telegram-bot
$ cd telegram-bot
$ npm init -y
Wrote to /Users/you/repos/my-project/package.json
```

2. 「获取机器人令牌」——「在 Telegram 联系 @BotFather。发送 /newbot，选一个名字，拿到令牌。」

安全提示为「保守这个秘密」：「机器人令牌就像密码。放在 .env 文件里，永远不要提交到 git。」示例路径 `/Users/you/repos/my-project/package.json` 中的 you 是示例占位，不是收藏者身份。图中没有实际令牌。左右两边内容均在截图底边自然截断，不推测未显示的后续步骤。

### 原图一补译结束


左边是旧版，右边是新版。

#### 我的工具栈里有什么——工具、技能、指令和模型

**模型。** 我一直混着用。

* GPT 5.4 XHigh：用来写所有「正经代码」，比如新功能、新想法。
* Opus 4.6：规划、调研、技术性没那么强的任务，以及设计（设计一直用它）。

**CLI（终端工具）**

* 真想把东西做好时，我会用 [Droid](https://factory.ai/)（新出的 missions 功能很猛，能自己跑几个小时，把东西从头做到尾）——我投了这家公司。
* [Pi](https://pi.dev/) 是我最近另一个心头好。它很快、很轻，所以比其他工具更受你自己的指令引导。

两者都能在同一段对话里切换 GPT ←→ Claude 模型（也可以用 Gemini 等）。

这两个我只在终端里用。以前的终端应用是 [Ghostty](https://ghostty.org/)，现在换成了 [Cmux](https://www.cmux.dev/)。它内置 Ghostty，还多了一个方便整理聊天的侧边栏、可拖动的面板和内置浏览器。不过我真希望它能方便地查看文件。在有这个功能之前，我先用 [Zed](https://zed.dev/) 看文件。

![cmux 使用中：我每天看到的工作界面](images/a08-001.png)

### 本书编者：原图二文字补译

这是 cmux 的日常布局示例：左边是编码助手，右上是浏览器，右下是终端。侧边栏有 `π - become-a-...`（原图截断）、`π - repos`、`π - clawd`，当前选中 Droid。项目路径可见 `~/repos/cookbook`、`~/repos`、`~/clawd`；标签页标题为 `Current Status Check and...`（「当前状态检查及……」，后半截断）。

助手开头说「让我检查一下当前状态」，随后读取 `spec/progress.md`，显示「已读取 64 行」，并执行切换目录及 `git status --short` 的操作。Git 状态中有修改和未跟踪的文件：`content/prompts/build-a-site-2.md`、`spec/progress.md`、`content/prompts/build-a-site-3.md`、`scripts/stop-recording.sh`、`sessions/test-002/`、`sessions/test-003/`、`spec/04-curriculum-v2.md`、`spec/test-run-002.md`。界面另写「还有 1 项，Ctrl+O 查看」，不据此猜测被折叠项。

「目前的情况」：

**已完成：**
- 仓库脚手架：Next.js + MDX、sfcompute 风格设计、核心组件。
- Nutshell 系统和 MDX 内容编写流水线。
- 交互式 cookbook 格式规格（`spec/02`）。
- 课程 V2 规格（`spec/04`）：15 个阶段、5 本 cookbook、元学习方法。
- 两份提示词初稿：build-a-site、build-an-automation。
- build-a-site v2 提示词已迭代和测试：test-001 得分 4.3/5，test-002 和 test-003 会话已经存在。

**尚未提交的工作：**
- 已修改：`build-a-site-2.md`、`progress.md`。
- 新增或未跟踪：`build-a-site-3.md`、`stop-recording.sh`、`sessions/test-002/`、`sessions/test-003/`、`spec/04-curriculum-v2.md`、`spec/test-run-002.md`、`spec/test-run-003.md`。

**每周待办中仍未完成：**
- 在 Claude Code 中端到端测试 build-a-site。
- 编写配套 MDX 页面（nutshells、示意图）。
- 改善 CopyBlock 对长提示词的支持。
- 测试 build-an-automation 提示词。
- 部署到 Vercel，让两本 cookbook 都上线。
- 录制一个会话，用于会话视图片段。

末尾问：「接下来想处理哪一项？」

模式及模型显示为 `Auto (High) - allow all commands`（自动［高］，允许所有命令）、`Opus 4.6 (Medium)`（中等推理）。提示键为 Shift+Tab 切换 auto/spec 模式，Ctrl+L 调整自主程度，Ctrl+N 切换模型，Tab 调整推理。底部标记有 GHOSTTY、MCP ×，上下文占用为 <1%。这里显示的是宽权限状态，不是安全限制。

浏览器标题为 Ben's Bites | Substack，URL 是 `https://www.bensbites.com/`。页头 BEN'S BITES，控件有搜索、分享、订阅、登录，导航有首页、社区、合作、归档、关于。文章标题是「让任何媒体都能被搜索」，副题是「网页访问 CLI、沙箱，以及又一个 OpenClaw 克隆」，日期 MAR 12；可见 63 次点赞、评论图标和 1 次转发／再发布。

右下终端标签为 `~/repos/cookbook`，可见内容：

```text
Last login: Fri Mar 13 14:49:13 on ttys044
You have new mail.
cookbook bentossell$
```

即「上次登录：3 月 13 日星期五 14:49:13，终端 ttys044」「你有新邮件」，后面是提示符。公开原图中的 `bentossell` 是原作者账号名；不据此推断收藏者身份。网页木偶配图是背景插画，边缘文字固有裁切，只能读到 `NOMH! NOMH!`，不补字。侧栏缩略标题和极小状态图标不影响这张图展示分栏布局的用途。

### 原图二补译结束


cmux 使用中——我日常的工作界面。

**智能体应用**，或者随便我们要怎么称呼这些三面板智能体界面：

* [Codex app](https://openai.com/codex/)：用户体验很好，很容易上手。
* 桌面应用里的 [Claude Code/Cowork](https://claude.com/download)：我平常很少用，但这周为了测试用了一些。目前还没被说服。
* [T3 Code](https://t3.codes/)：不错，反应快，以后会支持多个智能体，目前只有 Codex。在支持其他智能体之前，要做 GPT 相关工作时，我还没有更想用它而不用 Codex。
  * *我看到 Theo 的视频「泄露」了一条能获取早期版本的命令。当时不知道正式发布会开源，就装了它，让 GPT 5.4 XHigh 照着原样逆向还原——它毫无问题地做到了！*

**技能**

* Anthropic 的 `frontend-design`［[链接](https://skills.sh/anthropics/skills/frontend-design)］
  * 效果不错，但读它的提示词时，我又感觉不该有这么好 😅。我就在等 Tailwind 团队的 [ui.sh 技能](https://ui.sh/) 发布，好用上它。
* Vercel 的 `json-render`［[链接](https://skills.sh/vercel-labs/json-render)］
  * 这是个很好的「生成式 UI」技能，能超级快地搭出界面。我用它把 Mac-Mini 上设好的自动化流程画成 Zapier/n8n 那样的画布。团队几乎每天都在更新。我还得多试试。

![我是这样可视化自己的自动化流程的](images/a08-002.png)

### 本书编者：原图三文字补译

标题为「工作流可视化器」，副题「交互式流水线图」，共 6 条工作流。侧栏依次是：构建流水线、内容引擎定时任务、演示视频流水线、邮件分拣、心跳、cookbook 完整流水线。侧栏说明的尾部在原图里截断，分别只见「核心 cookbook 构建流程，从……」「由 launchd 驱动的摄取和……」「从想法收集到渲染……」「带明确安全……的收件箱分拣循环」「每天五次的操作员简报……」「端到端生产流水线……」，不补未显示的后半句。

当前选中 Content Engine Cron（内容引擎定时任务），完整描述为「由 launchd 驱动的摄取和分类工作流，每天运行 3 次」，共 6 个阶段，箭头从左至右连成一条链：

| 阶段 | 名称 | 工作类型 | 描述和附加标签 | 文件数 |
|---|---|---|---|---:|
| 1 | 定时触发 | 自动化 | launchd 在英国时间 7am、12pm、6pm 触发 | 1 |
| 2 | 运行摄取 | 自动化 | 执行 run-ingest.sh 脚本 | 1 |
| 3 | 获取来源 | 自动化 | 拉取书签、RSS 订阅、GitHub 星标 | 1 |
| 4 | 分类 | 智能体工作 | AI 将每项分类为 buildable（可构建）、newsletter（新闻通讯）、skip（跳过）；标签为 LLM 分类器 | 1 |
| 5 | 标记可构建项 | 智能体工作 | 标为 buildable:true 的项目会得到 build_angle 描述；标签为 LLM 信息补充 | 1 |
| 6 | 写入候选项 | 自动化 | 追加到候选文件，让 Clawd 在心跳中呈现 | 2 |

文件区处于折叠状态，未显示文件名和内容。「自动化」「智能体工作」是工作类型，不是成功、失败或运行中状态。图中未说明英国时间的具体时区或夏令时规则；也没有画出 newsletter 和 skip 的分支、重试、失败路径、批准关卡或权限限制。其他 5 条工作流只是侧栏条目，不能据此推断与当前流程的连接。

以上三处均为本书编者经 AI 辅助核图后补译，与作者原生正文分开；保留原图，不把界面示例当成已执行或已验证可用的操作指令。

### 原图三补译结束


我就是这样可视化自己的自动化流程的。

* Vercel 的 `agent-browser`
  * 这是我的智能体最常用的工具。启动 Chrome 浏览器、查看站点、截图、导航、点击、录屏等等，基本上就是像人一样使用浏览器。它有个 `dogfood` 标签，可以收集全部错误，写一份修复报告。不过我遇到一个问题：它绕不过 OpenAI 等站点的 Cloudflare「机器人检测」。这个反讽我当然看得出来。
* Aiden 的 `react-doctor`［[链接](https://github.com/millionco/react-doctor)］
  * 我的智能体经常用 React，这个工具很适合检查有没有遵循最佳实践。东西做出来、开始测试和检查时，它就能接上，几乎每次都能找出值得修的地方。

> **技能提示词注入怎么办？**
> 可能发生。我还没遇到过。使用 [Skills.sh](https://skills.sh/)（Vercel 做的）这样的可靠来源，或者让智能体重新创建技能，并检查有没有安全问题。Codex app 等工具自带 `create-skill` 技能，可以直接让智能体用。

**其他工具**

* **[exe](https://exe.dev/)** 很容易就能开虚拟服务器，卡住时还有内置智能体帮忙。总之，它让我对服务器自在了许多，以前我可没这种感觉。
  * *如果你有想「一直在线」的自动化或智能体，就得有另一台服务器。要是跑在自己电脑上，合上盖子就不会继续运行！*
* **[here.now](https://here.now/)**：我经常为了随手想到的点子搭站点，或者只是把信息排得好看点，方便出门时查看。这个免费工具能很快给站点分配自定义 URL。
  * *我太喜欢这个工具和它的创始人了，这周还投了它！*
* **Vercel**。Vercel 和 Cloudflare 在 X 上是死对头。我部署的站点和域名大约各一半放在这两家。我想选一家作为默认，而现在更偏向 Vercel，因为用了他们很多工具和技能。但说实话，明天可能就变了。
* **[gists.sh](https://gists.sh/)**：我很喜欢这种小工具。GitHub 的 gist 能让你很快把文件放到一个 URL 上，可以公开分享，也可以私密保存，智能体也容易读取。但它太难看。这个工具让 gist 分享起来漂亮多了，所以我把交互式 cookbook 放在了里面。

接下来想折腾的工具：

* [Context7 CLI](https://x.com/enesakar/status/2031887459085377887)：文档。
* [Browserbase Fetch API](https://www.browserbase.com/blog/fetch-api)：抓取网页。也要比较一下 Browserbase 和 agent-browser。
* [Ramp agent card](https://agents.ramp.com/cards)：给智能体用的信用卡。
* [Replit Agent 4](https://blog.replit.com/introducing-agent-4-built-for-creativity)：要不要来一次 vibe coding 工具正面对比？
* [Web to Design](https://www.magicpath.ai/documentation/features/web-to-design)：把任何网站转成可编辑的 UI。

#### 我的 AGENTS.md 里写了什么

> *AGENTS.md 是个 Markdown 文件，里面的指令会在每次会话开始时载入智能体的上下文。*
>
> *Claude 专门找 CLAUDE.md，不过我把它和 AGENTS.md 做了符号链接，也就是查看 claude.md 时，看到的是 agents.md 的内容。可以让智能体帮你设置，或者用 [dotagents](https://github.com/iannuttall/dotagents)。*
>
> *你也可以把这些内容粘贴到 Codex/Claude 桌面应用。*

这是我加进去的构建「循环」。

我用的每个智能体都遵循它（斜体是写给读者的解释，不在文件里）：

* **创建一个 /spec/ 文件夹。**
  * *这样就能把所有规划文件放在同一个地方，容易整理。*
* **按 00_spec1.md 等形式编号。**
  * *有助于安排实现顺序。*
* **创建 progress.md，记录各份规格的推进情况。**
  * *发生上下文压缩、需要开新会话，或者智能体单纯忘了做到哪儿时，这个文件能帮它找回进度。*
* **发 URL 给我测试前，先用 agent-browser 跑 dogfood。**
  * *一个功能做好之后，它会启动浏览器，检查站点有没有 bug 或错误。以前我手动做这些，再把错误复制回智能体；现在它自己跑这个循环。它抓不到每一个 bug，但我想尽量让智能体像真正的用户一样使用我的站点。有时这个循环会跑很久，取决于在测试什么。*
* **写好的、高效的、快速的测试，并有良好覆盖。**
  * *我对测试了解还不够。这算是摸黑试一把，不过智能体很会写测试。我还在找能帮上忙的技能或其他东西。*
* **遵循最佳实践，代码高效、简化，避免反模式。**
  * *以防万一，提醒智能体用对方法！说实话，我也不知道这条到底有没有帮助。*
* **用到代码、依赖、库等时，务必查阅它们的文档。**
  * *智能体常常还没查文档就先依赖自己的知识，我想推它一把，让它查文档。Context7 CLI 刚发布（一个查询各种工具文档的简单工具），我今天开始会把它加进来，下周再告诉大家效果。*
* **第一条消息：「feel the rhythm, feel the rhyme, get on up, its bobsled time.」**（意为「感受节奏，感受韵律，起身吧，出发滑雪橇了。」）
  * *我还放了这条* 😂。*它出自《冰上轻驰》（Cool Runnings）。是挺傻的，但也能让我知道指令确实已经载入会话。*

你的 agents.md 里写了什么？我还该加什么、删什么？

还想知道或看到我做什么？

[和我聊天](https://open.substack.com/pub/bensbites/chat?utm_source=chat_embed)

如果你认识会觉得这些内容有用的构建者，欢迎[转发给他们](https://www.bensbites.com/publish/post/https://www.bensbites.com/p/how-and-what-im-building-this-week?utm_source=substack&utm_medium=email&utm_content=share&action=share)。

现在已经来不及拆 MacBook 了，该去接双胞胎了。

周末愉快！

* 在 [X](https://x.com/bentossell/)、[LinkedIn](https://www.linkedin.com/in/ben-tossell-70453537/) 或 [YouTube](https://www.youtube.com/@bentossell694) 找我。
* 阅读[我的介绍](https://bensbites.substack.com/about)和 Ben's Bites。

Ben's Bites 是读者支持的刊物。想收到新文章并支持我的工作，可以考虑免费订阅或付费订阅。
