## 靠感觉写游戏，十月迎来了拐点

2026 年 10 月 28 日

我以前写过，2025 年 11 月是[编程智能体的一个拐点](https://simonwillison.net/tags/november-2025-inflection/)。那时，Opus 4.5 和 GPT-5.1 跨过了一道门槛，各自的编程智能体都成了软件工程师每天用得上、信得过的工具。我觉得 2026 年 10 月又到了一个拐点，这回轮到**靠感觉写电脑游戏**了。

- [Tree Appreciator（赏树人）](https://simonwillison.net/2026/Oct/28/vibe-game-development/#tree-appreciator)
- [Emberwick](https://simonwillison.net/2026/Oct/28/vibe-game-development/#emberwick)
- [Battle Drones](https://simonwillison.net/2026/Oct/28/vibe-game-development/#battle-drones)
- [南瓜农夫，又名 Quarter Sun Cove](https://simonwillison.net/2026/Oct/28/vibe-game-development/#pumpkin-farmer-aka-quarter-sun-cove)
- [一口气得罪你四回](https://simonwillison.net/2026/Oct/28/vibe-game-development/#four-times-as-insulting)
- [要是真有人肯下功夫呢？](https://simonwillison.net/2026/Oct/28/vibe-game-development/#what-happens-if-someone-actually-puts-the-work-in-)
- [你也该做个游戏！](https://simonwillison.net/2026/Oct/28/vibe-game-development/#you-should-build-a-game-)

要做出一款吸引人的游戏，有几项本事很要紧。尤其是 Claude Opus 5.5，在这几方面进步明显：

- 3D 建模
- 音乐生成（见 [Scrimshaw Jukebox](https://simonwillison.net/2026/Oct/6/scrimshaw-jukebox/)）
- 游戏设计（！）

最后一项尤其重要。看过[我以前的实验](https://simonwillison.net/2026/Aug/7/moonlight-mayhem/)就知道，模型早就能做出些*看起来*像游戏的东西了。难的是让人*玩起来觉得有意思*。

游戏设计的学问很深。我不敢装内行，懂的那一点儿倒是足以让我敬重这门手艺。要让玩家一轮接一轮地玩下去，玩法得新鲜、有吸引力，挑战得恰到好处，还得让人越学越有成就感。这可是一门艺术。我原以为模型做不到。

后来我试着跟 Claude Opus 5.5 说：「让它好玩得多，*多得多*」……[它还真做到了](https://simonwillison.net/2026/Oct/20/battledrones/#v4-the-fun-update)。

过去几周，我靠感觉写出了四款自己真心喜欢玩的游戏。这里说的是[这个词最初的意思](https://simonwillison.net/2025/Mar/19/vibe-coding/)：一眼代码都不看。

周末我到伯克利参加 [Foo Camp](https://en.wikipedia.org/wiki/Foo_Camp)，遇到好几个人也有类似的经历。如今做一款玩起来顺手的游戏，容易得让人吃惊。现在难的是想出新鲜、讨人喜欢的游戏点子，而且得是那种没 AI 帮忙就不会有的游戏。

我没做过全面研究，不过目前给我的印象是，GPT-6 Astra 还*差那么一点*。它当然能做游戏，但论什么才好玩，它的感觉比不上 Opus 5.5。我估计 OpenAI 到年底就能赶上。

下面这四个项目让我相信，如今只要稍加指点，模型就能做出好玩的游戏。四款都用 HTML 和 JavaScript 写成，完全在浏览器里运行。

#### Tree Appreciator（赏树人） [#](https://simonwillison.net/2026/Oct/28/vibe-game-development/#tree-appreciator)

真让我觉得有趣的游戏里，最小的是 [Tree Appreciator](https://tools.simonwillison.net/tree-appreciator)。我用的就是普通的 Claude 聊天界面，连 Claude Code 都没用上。

我们乘车沿着 [Skyline Boulevard](https://en.wikipedia.org/wiki/California_State_Route_35) 一路看树，我一时兴起做了这个游戏。提示词是：

> 做一款叫「赏树人」的 three.js 游戏。给玩家看两棵用算法生成的树，玩法围绕欣赏它们之间的差异来设计。好好想想，怎样才能既好玩又漂亮。

我发现，指定让模型用 [three.js](https://threejs.org/) 效果很好。Claude 没有自己的图像生成模型，却能做出观感极佳的全彩 3D 模型。

这款游戏我一次就拿到了，完全不用反复改，也没追加提示词。它交给我的是一款可爱的找不同小游戏，在手机上也很好玩。[这里可以玩](https://tools.simonwillison.net/tree-appreciator)。这是做出它的[聊天记录](https://claude.ai/share/ee7de555-f85c-4ff0-96cb-d51ed5e479e9)。

![赏树人：并排的两棵金橡树](images/01-tree-appreciator.webp)

图说（据作者描述）：夕阳下的草丘上，同一棵枝叶繁茂的绿橡树有两幅并排的 3D 画面。背景是低多边形风格的橙色山丘和薄雾笼罩的天空，草间散落着浅色岩石。左树（图一）近树顶处停着一只棕橙色小鸟，树冠左侧有一簇橘红秋叶；右树（图二）中部偏右的树枝上有一只橙色小松鼠。右上角是声音、图册和帮助图标。

界面译文：赏树人，第 001 号，Quercus aurata「银回声」。金橡树 · 金色时分的小山丘。「这两棵树来自同一颗种子。有三处细微差别。发现时，在任意一棵树上点一下对应位置。拖动可同时转动两棵树，双指缩放或滚动可看近些。」「知道了」。已发现 0/3，重置视角，提示，欣赏值 0。

玩着很放松。画面很有趣，每过一关就能把那棵树收进「植物标本册」，还挺有成就感，心里暖洋洋的。

#### Emberwick [#](https://simonwillison.net/2026/Oct/28/vibe-game-development/#emberwick)

这回我想做个更大的项目，还是用普通的 Claude 聊天界面。我先试做了一个俯视角奇幻角色扮演游戏的引擎原型：

> 用 three.js 做个游戏引擎演示，类型是从上往下看（不过要带点角度）的角色扮演游戏。玩家可以带着一两个伙伴在世界里走动。建一个奇幻村庄，先演示在室外走动，再演示玩家进屋时，挡在玩家和镜头之间的墙会变透明，好让人看清里面发生了什么。
>
> 加些非玩家角色，多放点家具，建筑也多来几种，有些要有楼上。发挥创意，画面做漂亮点。

[这是第一版](https://simonw.github.io/emberwick/v01/emberwick.html)。效果好极了！

![Emberwick 第一版：黄昏的酒馆](images/02-emberwick-v1.webp)

图说：低多边形风格的 3D 俯视画面里，酒馆像被剖开了一样，外面有草地、路灯和长椅。屋内暖暖的烛光照在木地板上。石壁炉前的红地毯上，有人坐在红扶手椅里，蓝扶手椅上趴着一只橘猫。长吧台配有酒桶和酒瓶架，红发酒保站在旁边。还有蜡烛吊灯、铺着桌布的桌子、配凳子的小圆桌和一面有金色徽章的蓝旗。三名冒险者刚进门：白发蓝袍人、手持大锤的红甲人和一名绿衣人。

界面译文：左上「丰收节前夜，17:09，酒馆与客栈 · 酒吧间，金鹅酒馆」。黎明、正午、黄昏、夜晚、暂停。炉边气泡「♪ 啦啦啦 ♪」。右上小地图的 N 指北。下方「按 F 与常客老芬尼克交谈」。左下队员头像：你、布拉卡、埃洛温。右下是问号按钮。

我来了兴致，决定再放开一点：

> 别这么平。房子很棒，可现在地面完全是平的，改一下。
>
> 给两栋房子加上地下室，在村子底下挖几条地道把它们连起来。
>
> 在村子一侧加一段岩山的山脚，山里有个洞，里面睡着一只巨魔。

[这一版在这里](https://simonw.github.io/emberwick/v02/emberwick.html)。

![Emberwick 第二版：山下的洞穴](images/03-emberwick-v2.webp)

图说：同一款游戏里，昏暗的地下洞穴靠营火、发光的浅色蘑菇和蓝色水晶照亮，火上架着烤肉。右上角一只硕大的绿色巨魔睡在稻草床上，周围散着骨头和骷髅。还有石头围成的小圆池、黄地毯、箱子、关着羊的围栏、一堆橙色南瓜和左边的石阶。队伍站在中央，绿衣人和红甲人面朝火边手持发光法杖的蓝袍人。气泡里写着：「闻到了吗？陈年白兰地，还有年头更久的烂泥。」位置栏：「丰收节前夜，17:25，地下 · 山底，格兰布尔索恩洞穴」。队员：你、布拉卡、埃洛温。

连*这一步*效果也不错，我决定干脆做到底：

> 现在把它做成一款真正的游戏。可玩区域扩大到原来的四倍，加入好玩的机制，写个别太老套的故事，安排几处反转，再来一套魔法系统。一定要做得特别好。

又回到「一定要做得特别好」这种提示词了！要求情节「别太老套」似乎也管用。多少还是有点俗套，好在还有些新意，我挺乐意跟着剧情走。

跟《赏树人》不同，这一款又试玩了好多回，补了不少提示词才算做完。主要是玩的时候会出问题。比如要完成某个任务，人物得在指定地点，可另一段剧情已经让他去了别处。

[这是最终版](https://simonw.github.io/emberwick/v11/emberwick.html)。故事有头有尾，玩通大约要 15 分钟。

![Emberwick 标题画面，背景是 3D 村庄](images/04-emberwick-title.webp)

界面译文：丰收节前夜的故事 · Emberwick。村里每一簇火都取自炉心石。如果不重新点燃，所有的火都会在午夜熄灭。今晚，炉心石不见了，巫师失踪了，全村人都认定是巨魔干的。你是来过节的。有人却替你另作了打算。开始、自己建场景、读取存档。气泡：「嗝」。

玩法：按 WASD 或点击地面行走；F 交谈、点火或使用物品；1–4 施放提灯学会的法术；空格键冲刺脱险；Q、E 转动视角，滚轮缩放；J、M、Esc 分别打开日志、地图、菜单；F2 自建场景。

里面甚至还有个实验性的关卡编辑器，可以自己放房子、家具和地形元素。

等一切都能正常运转了（其间我来回改了几个影响玩法的错误），我从头玩到尾，居然被结局打动了！说出来有点不好意思，因为游戏里*所有东西*，画面、剧情、人物、音乐、对白，全出自模型。我贡献的创意差不多就是「有个奇幻村庄，山洞里睡着一只巨魔」。

这是我做游戏时跟 [Claude 的完整对话](https://claude.ai/share/840e0bc0-a68e-4894-8eec-8f83bd6ade26)，已经分享出来了。

我也把开头那一串提示词原样给了 ChatGPT 的 GPT-6 Pro。这里有[对话记录](https://chatgpt.com/share/6ae176eb-1eac-83e8-ae54-729281fbdb70)和[做出来的游戏](https://lantern-hollow-rpg.simonw.chatgpt.site/)，可以比较一下。看起来很棒，但我觉得玩起来差远了。

#### Battle Drones [#](https://simonwillison.net/2026/Oct/28/vibe-game-development/#battle-drones)

这是我迄今为止最成功的项目，远胜其他几个。[上周我写过它](https://simonwillison.net/2026/Oct/20/battledrones/)。这是一款《命令与征服》风格的即时战略游戏，两支机器人军队（[从周六起](https://simonwillison.net/2026/Oct/24/battledrones/)可以有四支）生产作战单位、收集废料、争夺地盘。

也是这个项目让我相信，Opus 5.5 懂什么叫「好玩」。

最早几版是 7 月用 Claude Fable 5 做的。它做出了一个能玩的 2D 版《命令与征服》式游戏，可玩起来没多大意思。

我给 Opus 5.5 的提示是「让它好玩得多，多得多」，后来又说「把这款游戏移植到 three.js 上」。游戏就此大变样。[我写的那篇文章](https://simonwillison.net/2026/Oct/20/battledrones/)有详细经过，连提示词都在里面。

如今 Battle Drones 支持 2 到 4 人联机（用的 WebSockets 中继服务器也是靠感觉写的），有勋章、回放、七张地图、随机地图生成器，还有一组能变换规则的「变异器」。

它还能让不同的大语言模型互相对战。在这种模式下，游戏每推进 5 秒就暂停一次，给各个模型留出时间，弄清新的战况，排好下一批指令。这是 [Claude Haiku 5.5 对阵 GPT-6 Luna](https://simonw.github.io/battledrones/v11/?replay=battles/showcase/2026-10-14-frostbite-42-claude-haiku-5.5-vs-gpt-6-luna.json) 的回放：

![两款 AI 模型在雪地地图上的即时战略对战回放](images/05-agent-v-agent.jpg)

图说：俯视雪地，左边是结冰的暗色湖面，浮冰开裂，上方和右下方是松林。下方中央，一群蓝色坦克和一台冒烟的大型歌利亚机甲正沿冰面边缘推进。北边一排红方炮塔里有一座着了火，东边岩脊旁是红方坦克和卡车，右上是红方基地和小地图。左下有放大、缩小和闪电按钮。

界面译文：顶部显示暂停键、6:27、1 倍速、蓝方 anthropic/claude-haiku-5-5 和红方 gpt-6-luna（均为工业路线）、蓝红实力条（B、R）和 0:03。左侧「蓝方：正在敌方东南边缘推进炮塔阵线」。回放面板列出同一对阵，地图 frostbite，种子 42；进度 6:27 / 7:48；后退或前进 30 秒、全局、蓝方视角、红方视角、笔记。

想看看 Opus 5.5 做 3D 模型的本事，Battle Drones 是个特别好的例子。这个页面可以[浏览游戏里的全部模型](https://simonw.github.io/battledrones/models.html)。

上周二我按 Apache 2.0 许可证发布了 Battle Drones。周三，Gabriel Turpin 就发布了 [Panache](https://github.com/menufactory43/panache/)（[截图在这里](https://simonwillison.net/2026/Oct/21/panache/)）。这是 Battle Drones 的一个分支，把背景搬到了 20 世纪初法国的「美好年代」，改成蒸汽朋克风格，换了模型和音乐，还加了一段开场动画。开源的好处这就来了！

#### 南瓜农夫，又名 Quarter Sun Cove [#](https://simonwillison.net/2026/Oct/28/vibe-game-development/#pumpkin-farmer-aka-quarter-sun-cove)

我住在[加州半月湾](https://en.wikipedia.org/wiki/Half_Moon_Bay,_California)。这里每年都举办[半月湾艺术与南瓜节](https://en.wikipedia.org/wiki/Half_Moon_Bay_Art_and_Pumpkin_Festival)，其中有一项巨型南瓜称重比赛。

我决定试着做一款游戏，不去粗劣地模仿已有的作品。于是我想到了种南瓜、培育巨型南瓜，还要应付 10 月南瓜旺季的客流。

我给它取名叫「Quarter Sun Cove」（四分之一太阳湾）。

这个项目我还在改，已经挺像样了。这是一款温馨的模拟经营游戏。你一年里要照料自己的巨型南瓜，还要种些普通大小的南瓜，留到 10 月卖。到了南瓜季，你一边卖南瓜，一边带着巨型南瓜去参加称重比赛。

游戏里的角色全是动物（都吃素）。镇长是只鹈鹕。你可以当鹈鹕、臭鼬、浣熊、负鼠、河狸、郊狼、狐狸、猫头鹰、海獭或港海豹。后来，这些动物都会带着孩子来找你买南瓜。

可爱得*简直不像话*。

![等距视角的低多边形南瓜农场](images/06-pumpkin-farmer.webp)

图说：左下角，串灯下的独立围栏里长着一只巨型南瓜，比周围的一切都大得多。后面是一排排南瓜藤和一个稻草人。鹈鹕、河狸和水獭在摘南瓜、逛摊位。雾气飘过红谷仓、蜂箱、玉米地、停着的车和水边的码头。顾客评价：「★★★★★ 我们像抱宝宝一样抱着南瓜。它比宝宝还重。」

界面译文：10 月 10 日，周六，第 2 周，46 号公路，3.6 ↑，下午 12:13，优质 199，雾 61%，842 美元。瓜田第 3 行，疙瘩皮品种。第 1 行标第 2–3 周，第 2 至 4 行标第 3–4 周，第 5 行标第 2–4 周，第 6、7 行未启用。第 1 周已售，第 2、3 周满，第 4 周良好。10 月 8 日起成熟，还有更多陆续成熟。已坐果 80 个，蜜蜂加成 9%。优质 7，青果 72，变软 0。健康、水分、饱满度（10%）。采下 7 个送进谷仓，还能放 180 个。底栏：摊位、巨型南瓜、瓜田、谷仓、停车场、暂停、1 倍速、2 倍速、收款。

[最新版在这里玩](https://simonw.github.io/pumpkin-farmer/)。我对这套玩法还不太满意。其实它挺复杂的：你得算准什么时候种，才能让南瓜赶在 10 月游客最多的那几个周末成熟。

这是[最初一起想点子的对话](https://claude.ai/code/cshk_01V63sUyETi6UNbGUyjSYbHd13Mq93U6ty824Ha4eAxF4i)，我们由此写出了[这份规格说明](https://github.com/simonw/pumpkin-farmer/blob/cdcf12083f403946b5c2a9e04312bbb42359bf58/SPEC.md)。然后我让 Opus 5.5 Ultracode 去做，它烧掉了几百万个 token，花了将近两天。

我告诉 Claude 要「经常给用户惊喜，逗他们开心」，结果小细节和彩蛋*多得不得了*。有淘气的浣熊、主持称重赛的象海豹、把南瓜滚回海里的港海豹、四处溜达的山羊，还有一些关于种巨型南瓜的迷信说法，*偶尔*还会应验。

这还算不上我做得最好的游戏，玩起来不如 Battle Drones 有意思。不过我就希望多有一些这样的游戏：古怪、有趣、带着独一无二的个人印记，换作从前根本不会有人做。

#### 一口气得罪你四回 [#](https://simonwillison.net/2026/Oct/28/vibe-game-development/#four-times-as-insulting)

如果 AI 生成的美术、音乐、文字和代码都会冒犯到你，那我有个坏消息：靠感觉写出来的游戏把这几样**一次全凑齐了**。

我尊重这些看法，尽管我自己对此没那么强烈的感受。

游戏圈里已经有不少人反感游戏用 AI 生成的素材。过去几年，随着 Midjourney 之类的工具让开发者能给自己的项目生成素材，这个问题越来越突出。最近就有个好例子，[IGN 这篇报道](https://www.ign.com/articles/steam-fans-are-begging-for-a-no-ai-filter-as-steam-next-fest-is-filled-with-slop)写了大家怎么抱怨 Valve 的 Steam 新品节上充斥着粗制滥造的东西。

现在做游戏，*一切*都可以外包给模型：代码、素材、对白，甚至连游戏设计本身都行。而且做出来的东西还挺不错！

做电脑游戏曾是整个软件开发领域最具挑战性的项目之一。得把各种本事结合起来，几个月甚至几年都要全神贯注地干。可现在，我在手机上敲敲提示词，居然就能做出一款能玩的多人即时战略游戏！

我预计这会像编程领域已经发生的那样，把人分成两派。有些玩家会坚决不碰这样做出来的游戏。另一些人也许会欣然接受，觉得这样一来能做游戏的人就多得多了。我偏向后一种！

我肯定不会拿自己靠感觉写出来的游戏去参加传统的限时游戏创作活动或比赛。我觉得自己还没资格。以后大概会有新的场合，让用这种方式做游戏的人切磋作品。

#### 要是真有人肯下功夫呢？ [#](https://simonwillison.net/2026/Oct/28/vibe-game-development/#what-happens-if-someone-actually-puts-the-work-in-)

让我既兴奋又惭愧的是，我自己在创意上*只出了这么一点力*，就得到了这么有意思的结果。前面几个项目大致按我投入的精力从少到多排列。没有一个项目花了我本人超过 4 个小时（另外还有 Claude Code 独自忙活的时间，那可长得多）。

现在想想看，要是有人认真对待这件事，肯花大把时间搞创作，游戏设计的品味也更好，再反复试玩、修改，一直做到自己能力所及的最好程度，那能做出什么来？

我想看到那些没有这些新工具就不会存在的游戏。

#### 你也该做个游戏！ [#](https://simonwillison.net/2026/Oct/28/vibe-game-development/#you-should-build-a-game-)

这样做游戏*太好玩了*。它特别适合靠感觉写代码，因为风险实在很小。自己随手做个游戏，出了个错能有多大危害？

（好吧，还是能造成点伤害的……我试着用声音实现多人联机，害得我太太 Natalie [头疼得厉害](https://simonwillison.net/2026/Oct/20/battledrones/#update-online-multiplayer-support)！）

迄今我做的游戏都用 HTML 和 JavaScript，放在静态托管服务上（一般是 GitHub Pages 或 Cloudflare Pages）。现代浏览器，包括手机浏览器，能力强得惊人。前沿模型本来就熟悉 [three.js](https://threejs.org/) 和 [Phaser](https://github.com/phaserjs/phaser) 这样的库。我玩这些手机网页游戏，感觉跟原生游戏没什么分别，至少我想做的这几类是这样。

我建议用类似这样的提示词开头：

> 用 three.js 做一款适合手机玩的游戏，里面……

在 [chatgpt.com](https://chatgpt.com/) 和 [claude.ai](https://claude.ai/) 上都管用，你甚至用不着启动一套完整的编程智能体。再举最后一个例子：「用 three.js 做一款适合手机玩的游戏，里面有只老鼠得躲着猫。」这是 [Claude Opus 5.5 Extra 做的版本](https://claude.ai/artifact/RRyEndXLSPQbcig3BgzgCZ)，还有 [GPT-6 Extra High 做的版本](https://squeak-and-seek-mouse-1027.simonw.chatgpt.site/)。

等项目过了概念验证阶段，再换到 Codex 或 Claude Code。

要是游戏还不够好玩，就加上这一句：

> 让它好玩得多，多得多。

发表于 [2026 年 10 月 28 日](https://simonwillison.net/2026/Oct/28/)下午 1:55 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅我的邮件通讯](https://simonwillison.net/about/#subscribe)。
