## Battle Drones：靠感觉编程做出来的即时战略游戏，还能用声音联机

2026 年 10 月 20 日

我最近又试着凭感觉让 AI 写了个游戏。这回是《命令与征服》风格的即时战略游戏（RTS），叫 [Battle Drones](https://github.com/simonw/battledrones#readme)（[点这里玩](https://simonw.github.io/battledrones/)）。跟[我以前的实验](https://simonwillison.net/2026/Aug/5/raccoon-heist/)不同，这回的游戏**真挺好玩**。说来有点不好意思，我是这么做到的：我跟 Claude 说，「让它好玩得多，多得多。」附近的设备还能靠声音同步游戏状态，一起对战！下面就说说我做出了什么，沿途又学到了什么。

- [Battle Drones](https://simonwillison.net/2026/Oct/20/battledrones/#battle-drones)
- [我是怎么做的](https://simonwillison.net/2026/Oct/20/battledrones/#how-i-built-this)
- [v1：最早的原型](https://simonwillison.net/2026/Oct/20/battledrones/#v1-the-initial-prototype)
- [v2：配齐精灵图](https://simonwillison.net/2026/Oct/20/battledrones/#v2-full-sprites)
- [v3：地形多了起来](https://simonwillison.net/2026/Oct/20/battledrones/#v3-varied-terrain)
- [v4：让游戏好玩起来](https://simonwillison.net/2026/Oct/20/battledrones/#v4-the-fun-update)
- [v5：Battle Drones 进入 3D 世界](https://simonwillison.net/2026/Oct/20/battledrones/#v5-battle-drones-goes-3d)
- [v8：群岛](https://simonwillison.net/2026/Oct/20/battledrones/#v8-archipelago)
- [v10：歌利亚与智能体对战](https://simonwillison.net/2026/Oct/20/battledrones/#v10-goliath-and-agent-battles)
- [智能体对战](https://simonwillison.net/2026/Oct/20/battledrones/#agent-battles)
- [v11：随机地图](https://simonwillison.net/2026/Oct/20/battledrones/#v11-random-maps)
- [v12：用声音联机](https://simonwillison.net/2026/Oct/20/battledrones/#v12-multiplayer-via-sound)
- [几点感想](https://simonwillison.net/2026/Oct/20/battledrones/#some-thoughts)
- [更新：支持联网对战了](https://simonwillison.net/2026/Oct/20/battledrones/#update-online-multiplayer-support)

#### Battle Drones

我起初想做个能在手机上玩的即时战略游戏，风格像[《命令与征服》](https://en.wikipedia.org/wiki/Command_&_Conquer_(1995_video_game))。1995 年的初代给我留下了特别美好的回忆（《红色警戒》我也喜欢），我想找回一点当年的魔力。

经过 12 轮大改，编程智能体一共[提交了 321 次](https://github.com/simonw/battledrones/commits/main/)，主要是 Claude Code 干的。现在这款浏览器游戏在手机和电脑上都能玩，有多种玩法、好几张地图（还带随机地图生成器）。两台设备只要在彼此的麦克风收音范围内，甚至就能联机。（**更新**：现在还能[联网对战](https://simonwillison.net/2026/Oct/20/battledrones/#update-online-multiplayer-support)了。用声音联机会让人头疼！）

这段视频演示了在桌面浏览器里玩 Battle Drones 的情形：

<video controls="controls" muted="muted" loop="loop" playsinline="playsinline" preload="none" poster="images/archipelago_poster.jpg" src="https://static.simonwillison.net/static/2026/archipelago_720p_h264.mp4"></video>

视频画面：从游戏菜单进入群岛战场。蓝方夺下一座上行链路站，随后出现「稀有补给空投！」的提示。蓝军沿路推进，围攻红方建筑。

目前有这些内容：

- 9 种建筑、7 种地面载具、6 种飞行器、3 种步兵，全是 3D 模型，[这里可以看](https://simonw.github.io/battledrones/models.html)。
- 战争迷雾。
- 对付空中和地面载具得用不同的武器。
- **6 张地图**，横跨温带、沙漠、极地、火山和热带 5 种生态环境。
- 随机地图生成器。
- **遭遇战**：红蓝双方在旋转对称的地图上交战。
- **背水一战**：单人坚守，看能扛过多少波敌军。
- 范围武器：弹幕、电磁脉冲（EMP）、空降舱、天锤。
- **空投补给箱**，内有额外资源。
- 配乐跟着游戏事件变，打起来就更紧张。
- 不同的 **AI 性格**：均衡、快攻、机群突袭、经济扩张、空中霸主、铁甲部队。
- **AI 对 AI** 模式，可以看这些性格各异的 AI 互相较量。
- **歌利亚（Goliath）**：迈着重步的巨型机甲，眼睛能发射激光，手臂上有炮，还能建立新基地。
- 加入额外规则或变数的**规则修改器**。
- 「每日行动」挑战。
- 军衔和成就（**勋章**）。
- **智能体对战**模式，两个大语言模型（LLM）可以在 Battle Drones 里交手。
- 两部相邻手机靠声音传递消息的**联机模式**，从我之前的 [Chirp Pong](https://simonwillison.net/2026/Oct/15/chirp-pong/) 实验延伸而来。

#### 我是怎么做的

Battle Drones 的代码几乎全靠感觉让 AI 写。我基本没审过代码，写游戏用的 TypeScript 我自己也几乎没用过。试玩倒是玩了不少，从立项到现在已经改过很多轮。

我按大致的时间顺序讲讲，附上几条关键提示词和对话记录链接。

#### v1：最早的原型

7 月，我从 Claude Fable 5 开始：

> 我们要做一款适合手机的即时战略游戏，像《命令与征服》那样，叫 Battle Drones。两支无人作战部队（天上飞的、地上跑的都有）争夺地盘和资源。

> 先设计一个最小可行版本，问我几个问题吧。

这是[公开的对话记录](https://claude.ai/code/session_015RYeKm4ji4N16oqthyX1b1)。我给网页版 Claude Code 设了一个存有 OpenAI API 密钥的环境变量，叫它用 OpenAI 的[图像生成 API](https://developers.openai.com/api/docs/guides/image-generation) 做素材，拿到了一些基本的精灵图。

可以[在这里试试 v1](https://simonw.github.io/battledrones/v1/)。当时长这样：

![二维战场上有块状战争迷雾、宝石和散落的蓝方载具，几辆画得不怎么样的坦克在攻打总部。右侧可以选建工厂、停机坪、炮塔、采集车及各类作战单位。画面不起眼，但能看出是即时战略游戏。](images/battledrones-v1.webp)

看得出是个即时战略游戏，能造建筑、选中并指挥单位，也有个简单的 AI 可以跟你打。

第一版勉强算是验证了想法，一点都不好玩。

早期几版 Claude 用了 [Phaser](https://github.com/phaserjs/phaser) 这个 2D 游戏框架。又改了好几轮我才知道！

#### v2：配齐精灵图

第二版（[在这里试试 v2](https://simonw.github.io/battledrones/v2/)）给所有载具加了精灵图，还加了「AI 对 AI」模式，这样我不用自己操作，也能看着游戏打下去。

让 OpenAI 的图像模型生成精灵图，Claude 写提示词的功夫还不错。v2 的精灵图都能在 [public/assets/sprites](https://github.com/simonw/battledrones/tree/v2/public/assets/sprites) 文件夹里看到。

![四个飞行单位、三座炮塔、一辆采集车和一个停机坪都有了像样的精灵图。废料场也换了样子，虽说不太好看，至少用上了图片。](images/battledrones-v2.webp)

#### v3：地形多了起来

游戏还是没多大意思，画面也单调。这时已经到了 10 月，我换上了 Claude Opus 5.5。我跟它说：

> 给这个游戏来一次大改。画面和玩法都改好些（还得适合手机）。用环境变量里的 API 密钥，调用最新的 OpenAI GPT 图像 API（查一下细节）渲染新画面。增加单位类型，把平衡性再调好些。再加些新建筑，把地形做得更好看、更多样。

这次多了 5 张新地图，用的是生成的各种风格的背景图块，[这里能看](https://github.com/simonw/battledrones/commit/aa22f08a34347d7d9f94b33f44a73b4deb046aa1)。Opus 还重新生成了精灵图，顺眼多了。可以[在这里试试 v3](https://simonw.github.io/battledrones/v3/)。画面是这样的：

![雪地、冰层和碎冰组成的新地图很漂亮，载具和建筑也改了外观，开始有正经游戏的样子了。](images/battledrones-v3.jpg)

开始像个真正的游戏了！不过玩起来还是没什么意思，我很快就腻了。

#### v4：让游戏好玩起来

到这一步，Battle Drones 的实验一直在印证我[原先的看法](https://simonwillison.net/2026/Sep/27/2026-in-llms-so-far/#simon-willison-2026-in-llms.059.webp)：编程智能体能做出一个看上去像游戏的东西，却做不出让人玩得停不下来的游戏。

吃晚饭时我跟人聊起这个想法，随后又觉得，应该正经给模型一次机会，看看它们能不能证明我错了。我拿手机给 Opus 5.5 发了这么一句：

> 游戏还不够好玩。让它好玩得多，多得多。

这回我用的是 [Ultracode 模式](https://code.claude.com/docs/en/workflows)。在这个模式下，Claude Code（我用的是网页版）会运行「动态工作流」。文档是这么解释的：

> 动态工作流是一段 JavaScript 脚本，可以同时调度许多[子智能体](https://code.claude.com/docs/en/sub-agents)。

这一干就是**好多小时**。我晚上启动的，第二天上午都快过完了，才拿到能玩的版本。不过效果好极了。

可以[在这里试试 v4](https://simonw.github.io/battledrones/v4/)。画面如下：

![熔岩地图上，双方在争夺上行链路卫星，水晶更好看了。单位头上有「精英」字样，点「战斗」箭头可跳到交火处，AI 对 AI 模式还能调速。](images/battledrones-v4.jpg)

我让 Claude [自己写了更新说明](https://github.com/simonw/battledrones/blob/main/Battle%20Drones%20The%20Fun%20Update%20%E2%80%94%20Release%20Notes.md)。摘几段重点：

> 现在，每场遭遇战和每日行动一开始都会给你一道选择题，落后的一方有翻盘的机会，两军也会被吸引到地图中央。还多了两种新玩法。

> - **开局**：计时开始前，在闪击、工业和航空联队之间三选一。
> - **呼叫支援**：弹幕、电磁脉冲、空降舱和天锤轨道打击。
> - **目标与回收**：上行中继站、空投补给、能换废料的残骸。
> - **手感**：强化战斗反馈，加入自适应音乐、单位语音和播报员。
> - **指挥**：战况提醒、游戏速度、保存小队编组、触屏放置。
> - **新模式**：「背水一战」中一波波求生，还有 8 个任务组成的行动战役。
> - **成长**：英雄、带奖项的战后报告、生涯、7 个规则修改器和每日行动。

> 交战持续得更久，战局也更跌宕了。在普通难度的 1,200 场 AI 对 AI 测试中，打了 25 分钟还没决出胜负的对局占比从 14% 降到 0.9%。获胜方曾落后至少 800 单位废料的胜局占比从 24% 升到 46%。

Claude 花这么久，部分原因是它模拟试玩了一千多局，再根据结果调整已有单位的平衡，增加新单位，引入新功能。

#### v5：Battle Drones 进入 3D 世界

Ultracode 把「让它好玩得多，多得多」完成得这么好，我决定再大胆一点：

> 把这款游戏移植到 three.js，所有建筑、载具和地貌都用 3D 模型。

又跑了一整夜。我醒来就看到了[这个 v5 版本](https://simonw.github.io/battledrones/v5/)：

![战场视角略有倾斜，建筑和载具全是三维模型，岩石和树木也有了些立体感。画面提示「双杀」。](images/battledrones-v5.jpg)

新 3D 模型全是 Claude 用 TypeScript 代码构建的。

v6（[在这里玩 v6](https://simonw.github.io/battledrones/v6/)）又打磨了一下画面。v7（[玩 v7](https://simonw.github.io/battledrones/v7/)）加入了机器人步兵（普通士兵、火箭小队、狙击手），还有一款名叫「秃鹰」（Condor）的运兵机。

#### v8：群岛

我开始有点过意不去，游戏设计上我实际出的主意少得可怜。过去几版我真的就只说了「让它更好玩」「把画面再打磨一下」。

我注意到，AI 很少用 v7 新增的步兵和运兵机。从策略上看，确实没什么非用不可的理由。

要是能设计一张新地图，加一种新机制，让玩家愿意主动把机器人步兵装进秃鹰，派到地图各处，那就有意思了。

于是有了我迄今最长的一条提示词：

> 设计一张新地图。目标是改变策略上的利害关系，鼓励玩家使用步兵、秃鹰和其他飞行器。

> 为此，限制地图上能用采集车获取的资源，多设几座上行链路站。把站点放在地面载具和步兵都无法自行抵达的岛上。飞行器也不能直接占领站点。唯一的办法就是用秃鹰把步兵空运过去。

> 每支军队开局都有一架秃鹰和一个小队。如果一支军队没有秃鹰了，就免费补一架，从离总部最近的地图边缘飞进来，在总部降落。这架免费秃鹰还要搭载一个免费小队。

> 两座总部之间要完全被水隔开，但在地图的不同位置架两座桥，让车辆仍然能开到对面。

> 我想让双方争夺上行链路站。

> 地图大小要是其他地图的〔倍数原文缺失〕倍，仍为正方形。

> 先做调研，再挑挑这个设计的毛病。等我们商定改动后再动手做。

> 这次你可以设计一种新的生态环境。

结果就是热带的**群岛**地图。7 座上行链路站都在岛上，玩家只能用秃鹰把步兵运过去占领。在简单地图上摸清基本玩法之后，这张地图绝对最好玩。[v9 版](https://simonw.github.io/battledrones/v9/)又给它添了点趣味。现在看起来是这样的：

![热带海岛风光。画面里三座岛各有一座上行链路卫星，蓝红双方各占一岛。一架蓝方秃鹰正飞向有红方飞机守卫的岛屿，旁边有座桥。](images/battledrones-v8.jpg)

#### v10：歌利亚与智能体对战

我决定在游戏里加上巨型机甲。想想[《环太平洋》](https://en.wikipedia.org/wiki/Pacific_Rim_(film)#Plot)里的猎人机甲，或《战锤 40,000》里的泰坦。

我和 Claude 一起想点子时，用过这样几条提示词：

> 帮我想想怎么给游戏加巨型机器人，类似 W20K 里的无畏机甲或泰坦。怎么才能既让游戏更好玩，又保持平衡，还能有点独到之处？先别想太复杂。

> 继续想。我喜欢移动基地这个点子。它能接收采集来的废料，能在它旁边建造建筑（即使它之后会走开），还能生产步兵。要是能跟秃鹰互动就好了，但我还不知道能怎么互动。

> 有个想法：随着受损程度加深，它会逐渐用不了一些武器。默认装备有眼部激光（像枪骑兵）、臂炮（像泰坦）、两门肩扛迫击炮，外加跟一个步兵小队差不多的机枪。

> 受损先丢迫击炮，再丢激光，枪始终都能用。要是一栋建筑当初全靠机甲在场才建得起来，你不能再靠这栋建筑往旁边盖。想在基地外建造，机甲必须在场，而且只能建在它周围三格以内。

> ……就让两架秃鹰能一起吊运机甲吧。

最后的效果**真酷**。

<video controls="controls" muted="muted" loop="loop" playsinline="playsinline" preload="none" poster="images/goliath-poster.jpg" src="https://static.simonwillison.net/static/2026/goliath.mp4">你的浏览器不支持 HTML 视频。</video>

视频画面：蓝方的歌利亚被绿圈选中，在建筑和停机坪之间转向行走。状态栏显示「行走中」，生命值为 2400/2400。

用龙门架（Gantry）可以建造歌利亚。得先建好工厂（Fab）、车间（Bay）、停机坪（Airpad）和科技实验室（Tech Lab），才能造龙门架。你能看见歌利亚逐渐成形，然后从龙门架里走出来，开始在地图上行军。

歌利亚可以「锚定」，把自己固定在地里。锚定后，它就能充当新的总部，在新区域生产步兵、增建建筑。

两架秃鹰可以挂住一台歌利亚，把它吊到地图上四处飞！

现在得摧毁敌军总部，**还要**消灭敌人造出的所有歌利亚，游戏才结束。

还有两个跟歌利亚有关的规则修改器：

- **歌利亚舰队**：开局双方各有 4 台飞在空中的歌利亚（每台配两架秃鹰），没有别的单位。
- **机器人之恋**：加一条特殊规则，敌对的歌利亚在战场上靠得太近就会相爱，游戏以平局结束。（这个点子要感谢 Natalie。）

#### 智能体对战

v10 的另一项功能是**智能体对战**。琢磨多人对战怎么做时，我冒出一个想法：能不能让不同的大语言模型在游戏里较量一下？

> 再来个有意思的挑战：想想怎么让编程智能体也能玩多人对战。比如让 GPT-6 Sol 和 Claude Opus 5.5 打一场，给每个模型一个工具，能获取游戏信息（大概不用图像，但只能拿到战争迷雾等限制下自己看得到的信息），也能控制自己的部队，等等。……

> 查阅 `~/dev/llm/docs`，在那个文件里加些说明，写清怎样通过一个新的工具插件在这里用上 LLM。

Opus 5.5 开始干活，写了[这份 AGENT-BATTLES.md 方案](https://github.com/simonw/battledrones/blob/7001ed186c8b8aef4acb27f680ecf4c09b607e54/AGENT-BATTLES.md)，随后实现并测试了它。这项功能还支持录制和回放。这里有[一场 Claude Haiku 5.5 对 GPT-6 Luna 的录像](https://simonw.github.io/battledrones/v11/?replay=battles/showcase/2026-10-14-frostbite-42-claude-haiku-5.5-vs-gpt-6-luna.json)，还可以[用单独的调试工具](https://simonw.github.io/battledrones/record-viewer.html?replay=battles/showcase/2026-10-14-frostbite-42-claude-haiku-5.5-vs-gpt-6-luna.json#r1)看同一场对战，查看底层提示词得到的回复。

![冰雪地图上的对战回放。浮冰旁，蓝方坦克和冒烟的歌利亚向北面红方炮塔推进，东侧有红方坦克和卡车，右上是红方基地和小地图，左下可缩放。](images/agent-v-agent.jpg)

回放界面：蓝方 anthropic/claude-haiku-5-5 对红方 gpt-6-luna，双方都选了工业开局。地图为「冻伤」（Frostbite），种子 42。顶部有暂停、1 倍速、蓝红实力条和 0:03 计时。全局 7 分 48 秒，正播到 6 分 27 秒。蓝方提示：「正在敌方东南边缘推进炮塔。」可前后跳转 30 秒，切换全图、蓝方视野、红方视野或查看笔记。

驱动智能体对战的提示词[在这里](https://github.com/simonw/battledrones/blob/d584e351d9d28c4ba058b78ddcca9b93cd9bcd33/llm-tools-battledrones/llm_tools_battledrones.py#L106-L117)。

[README 里](https://github.com/simonw/battledrones/blob/main/README.md#watch-ai-models-play-it)还有几场这样的回放。我希望以后能做出一张完整的联赛积分榜。

#### v11：随机地图

有这一版，纯粹是因为有天我瞥了一眼 [Claude 用量](https://claude.ai/new#settings/usage)页面，发现这周才用了 75% 的额度，45 分钟后就要重置了。我决定试试，能不能用剩下的 token 给 Battle Drones 再添一项功能，选中了「随机地图」：

> 设计并实现一套随机地图生成机制，可以使用现有的任意一种生态环境。大小跟最大那张地图一样，河流、桥梁、岩石、森林、废料和水晶都要考虑进去。地图要旋转对称，用种子生成，方便以后选择或复用。你有 45 分钟来做！发挥点创意。

这是[对话记录](https://claude.ai/code/session_01CfwMwDaK1kLKnRV6di8VMT)，还有一张 Claude 为了给我展示成果生成的图：

![Battle Drones 生成的地图：108×108，中心对称，每种生态环境两张，运行时绘制地表。道路和桥梁穿过河流或熔岩，五列依次为温带、沙漠、极地、火山、热带。](images/random-map-contact-sheet.jpg)

图中各地图的布局、桥梁和浅滩数如下。种子标识见各图下方。

| 地图（从上排左侧起） | 布局 | 桥梁 | 浅滩 |
|---|---|---|---|
| 山楂三角洲 | 分叉 | 6 | 4 |
| 蜃景荒地 | 荒地 | 5 | 2 |
| 北境渡口 | 横渡 | 5 | 4 |
| 玄武岩岔口 | 分叉 | 6 | 0 |
| 季风荒原 | 荒地 | 5 | 2 |
| 草甸河段 | 横渡 | 4 | 2 |
| 蜃景溪 | 横渡 | 4 | 2 |
| 白障湖 | 湖泊 | 6 | 2 |
| 焦土台地 | 荒地 | 4 | 0 |
| 榕树盆地 | 湖泊 | 6 | 2 |

#### v12：用声音联机

我**刚刚**才把它跑通，没来得及多测。最新版 Battle Drones 已经支持两台设备联机，只要彼此在麦克风收音范围内就行！

这个功能源自我上周的 [Chirp Pong](https://simonwillison.net/2026/Oct/15/chirp-pong/) 实验。我让 Claude Code 去看那个已经能跑的概念验证原型：

> 从 GitHub 克隆 Simonw/tools，看看最近的分支，找到那个乒乓球游戏示例。它用网页麦克风，通过声音信号让两部手机联机。

> 给 battledrones 也做一版。

Opus 做了[这个 Radio Probe 探测工具](https://simonw.github.io/battledrones/radio-probe.html)，测两台设备间能有多少带宽。结果不错，于是它做了一整套音频调制解调系统。目前我在笔记本电脑、iPhone 和 iPad 之间都试过了，似乎很好用！

干吗要用声音？因为我[喜欢静态 HTML](https://simonwillison.net/2025/Dec/10/html-tools/#the-anatomy-of-an-html-tool)，运行起来一分钱也不花。我不想在什么地方开台服务器，然后只要还有人想玩，就得一直负责让它运转。

#### 几点感想

游戏开发我几乎**一窍不通**。正好能找个我以往的软件工程经验不太会影响结果的领域，试试编程智能体。

再说，做游戏的风险也太低了。最坏的情况，无非是我做的某个傻乎乎的游戏实验出了个 bug。

今天早晨我[通过 Hacker News](https://news.ycombinator.com/item?id=50168190) 读到[《Steam 新品节塞满了粗制滥造的内容，玩家苦求一个过滤 AI 游戏的选项》](https://www.ign.com/articles/steam-fans-are-begging-for-a-no-ai-filter-as-steam-next-fest-is-filled-with-slop)。我自己做梦都不会把 Battle Drones 投给这种活动。我在它身上花的心思还太少，远不够格当作一款正经的独立游戏来看待。

……但我现在看得到，像这样靠感觉编程做出来的游戏，有朝一日也可能受到认真对待。Battle Drones 好玩、好看，还有新鲜的功能（就我所知，通过声音联机在即时战略游戏里还是头一回）。

我特别想看看，要是有人品味比我好，又一门心思想做出真正出色的东西，他能做出什么来！

做这个项目还有几点体会：

- 静态 HTML 和 JavaScript 特别适合做游戏。WebGL 很好用，[Three.js](https://github.com/mrdoob/three.js/)（还有之前用的 [Phaser](https://github.com/phaserjs/phaser)）都是很棒的开发平台，眼下的模型对它们熟得很。
- 这样做出来的游戏还能作为[渐进式网页应用](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps)运行。我没要求过，Battle Drones 却能离线玩。我从没特意安装过它，坐飞机时照样能玩，手机早就把它缓存下来了。
- 给 Claude 一把 OpenAI API 密钥，让它用 OpenAI 的模型生成图片，效果很好。它能自己看生成的图，反复调整提示词。
- Opus 5.5 用 Three.js 做 3D 建模厉害极了（Blender 也是，想必其他 3D 应用也行）。GPT-6 Astra [同样如此](https://til.simonwillison.net/llms/blender-coding-agents-macos)。它们完全有能力给 3D 游戏项目做模型。
- 要做回放和联机这类功能，有一套能让相同输入得到相同结果的确定性模拟引擎很有用。有一次，Claude 不得不用[自己写的版本](https://github.com/simonw/battledrones/blob/v12/src/sim/fmath.ts)替换 `Math.sin()`、`Math.cos()` 等函数，因为不同浏览器（比如 Chrome 和 Safari）的返回值会差那么一丁点，导致回放失去同步。
- Opus 5.5 会写音乐！项目里一个音频文件都没有。配乐全由代码生成，地图不同，曲子也不同，战况越激烈，音乐还会越紧张。之前我也试过用 Claude 作曲，见 [Scrimshaw Jukebox](https://simonwillison.net/2026/Oct/6/scrimshaw-jukebox/)。
- 「让它好玩得多，多得多」这句提示词居然这么管用，我到现在还没缓过神来。
- 做工具几乎不费事了。我用提示词做出了 [Radio Probe](https://simonw.github.io/battledrones/radio-probe.html)、[模型浏览器](https://simonw.github.io/battledrones/models.html)、[智能体对战调试工具](https://simonw.github.io/battledrones/record-viewer.html?replay=battles/showcase/2026-10-14-frostbite-42-claude-haiku-5.5-vs-gpt-6-luna.json#r1)。Claude Code 还给自己[做了一堆工具](https://github.com/simonw/battledrones/tree/main/tools)，连我自己都没去细看过。
- 静态 HTML 游戏之间用声音联机，真能行！希望今后能看到更多游戏这么做。我今天翻了翻，除了 Alon Horesh 的 [Siner](https://github.com/AlonHor/siner) 和 Georgi Gerganov（也因 `llama.cpp` 出名）的 [ggwave](https://github.com/ggerganov/ggwave)，没找到多少先例。
- Claude Code 的 Ultracode 用起 token 来像是没有明天，但它也确实能靠一条提示词解决复杂问题，比如加上声音联机。
- 这么做软件，我心里还是有点**过意不去**。在一个我先前几乎毫无经验的领域，我觉得自己还没资格做出这么好的东西！不过私下已经给那么多人看过了，再不公开给其他人看看、从中学点东西，倒让我觉得不合适了。

#### 更新：支持联网对战了

前面我说过：

> 再说，做游戏的风险也太低了。最坏的情况，无非是我做的某个傻乎乎的游戏实验出了个 bug。

然后我和 Natalie 试着玩了一下联机版……调制解调器发出的尖锐高音让她头疼得厉害！

这个 bug 可够严重的。我[加了一条警告](https://github.com/simonw/battledrones/pull/36)，也因此动了念头，想做个正经的联网对战模式。我[试过用 WebRTC](https://github.com/simonw/battledrones/pull/37)，可就连我自己的两台设备，连着自家的 Wi-Fi，也没能建立连接。于是[我让 Claude 做了](https://github.com/simonw/battledrones/pull/38)一个简单的无状态 WebSockets 中继服务器：

> 我想让两台设备以很低的成本联机，服务器不保存任何状态。能不能在最便宜的 Fly 实例上跑一个小小的 asyncio 网页服务器来实现？

> 把服务器和部署它用的 fly.toml 都写好，Fly 应用名用 battledrones-relay。在仓库里建个文件夹放这些东西，把部署说明写进那个文件夹的 README。

这就是[做出来的服务器](https://github.com/simonw/battledrones/tree/v13/relay)。它能缩容到零，只用一台 [Fly.io](https://fly.io/) 的 `shared-cpu-1x` 实例。按我的估计，每月花费不会超过 2.19 美元，这还是按它一直开着、一直在处理连接算的。

Battle Drones 现在可以联网对战了。点「Duel a friend online」（与好友在线对决），用你喜欢的聊天工具把生成的房间网址发给对方，或者让对方扫一扫屏幕上的二维码。

我还加了个功能，比赛结束后可以复制这场对局的 JSON，交给回放功能，再看一遍自己打的比赛。

没想到这么快就会做联网对战，不过这个让人头疼的 bug 让我觉得，得赶紧给大家另一个选择。
