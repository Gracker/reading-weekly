# Quake 共享软件版：一张塞得有点太满的 CD-ROM

在 90 年代中期，给 PC 买东西时最酷的玩意，除了[贵得离谱的 Intel Pentium](https://fabiensanglard.net/fastdoom/pentium_ad_pcmag_nov_1993.jpg)，就是一台 [CD-ROM 光驱](https://fabiensanglard.net/quake_shareware_cd/Personal-Computer-World-1995-04-S-OCR.pdf)。凭借 640 MiB 的容量（当时 PC 硬盘存储量的三倍），CD 让爱好者得以踏入多媒体的世界：640x480 分辨率、256 色、调色板索引的高分辨率照片\[1\]、VOC 配乐，还能用 [Video For Windows](https://fabiensanglard.net/quake_shareware_cd/Am_microsoft_media_player.webp) 播放丝滑般流畅的 12 fps、240x179 视频\[2\]\[3\]，时长可达数秒。

对电子游戏开发者来说，CD-ROM 是一头奇怪的野兽。它的容量远远超出了他们所能制作的美术资源的数量。少数作品，如《7th Guest》（1993）、《Wing Commander III: Heart of the Tiger》（1994）或《Phantasmagoria》（1995），引入了全动态视频（在那个只有屏幕一部分能播放动画的年代）。还有一些加入了高品质音乐。关于这件事，我印象最深的是 id Software 的首席开发者 John Carmack 的说法。

> 人们期望 CD 游戏里有大量的数字化语音和视频 \[...\] 这里的笑话是，如果我们真做一版 DOOM 的 CD，你得到的将是游戏，外加《DOOM 制作特辑》——一部一小时的专题片。[John Carmack（94 年 1 月）接受“ATARI EXPLORER ONLINE”采访](https://www.atariarchives.org/cfn/09/03/08/0060.php)

纸面上是个好主意，落到 CD 上却不然

到 1996 年 6 月，经过三年的苦干，id Software 完成了他们的下一款作品 Quake。和上一款作品一样，他们打算同时发行游戏的共享软件版和完整版。由于它只占用区区 22 MiB 存储空间，id Software 的人想到利用 CD-ROM 的剩余容量。为什么不把 id 全部游戏的加密版本都放进去呢？这不仅省掉了中间商，还能让玩家只要打个电话、报上信用卡号就能立刻拿到完整游戏。

这个概念付诸实施。这张 CD 于 1996 年 7 月 3 日公布\[4\]，8 月 30 日发行\[5\]。黑客团体 GNOMON 仅 39 天后就放出了 `Quakecrk.zip`\[6\]。压缩包里含有 `QCRACK.EXE`，一个能解密 CD-ROM 上每一个游戏的工具。

> Quake 的共享软件零售实验被证明是一场灾难。理论上，id 打算绕开零售商：让玩家买下共享软件版，然后拨打 800 电话号码下单，并收到一个密码来解锁游戏的其余部分。
> 但玩家们毫不浪费时间，直接破解共享软件版，免费解锁完整游戏。更糟的是，发行和订单履行的所有琐碎事务全都失控了。作为绝望之举，id 试图给零售共享软件版踩下刹车，但为时已晚。他们被将近 150,000 张 CD 困在仓库里。David Kushner（[《Masters of Doom》](https://en.wikipedia.org/wiki/Masters_of_Doom)）

所以到底发生了什么？让我们深入看看！

获取 Quake 零售共享软件版 CD

多亏了 _rec.games.computer.quake.misc_ 的 usenet 存档，我们才有关于它如何运作的详细讨论\[7\]。玩家可以去数百家 CompUSA/Computer City 门店中的任意一家，花 9.95 美元买下这张 CD。

![](articles/a19/images/a19-001.webp)

CompUSA 门店内景（1998）（[来源](https://x.com/RerezTV/status/1463555899239378952)）

![](articles/a19/images/a19-002.webp)

Computer City 门店（1994）（[来源](https://archive.org/details/tandyradioshackannualreports/tandy1994/page/8/mode/2up)）

![](articles/a19/images/a19-003.webp)

Quake 共享软件版 CD

![](articles/a19/images/a19-004.webp)

作为共享软件产品，这个包装其实质量相当高。在我手上这份拷贝上，正面的一张标签说明这是“共享软件版”，并指示拨打 1-800-669-9342（或 1-800-ID-GAMES）来解锁完整游戏。

![](articles/a19/images/a19-005.webp)

这个电话号码今天仍然有效。不过由于 CompUSA 已经倒闭，你打不到解锁中心了。这家 Superstore 连锁店在 2007 年到 2008 年间关闭。我们听到的不是解锁话务员，而是一段自动语音，向我们推销老年人用品。

![](articles/a19/images/a19-006.webp)

![](articles/a19/images/a19-007.webp)

联系话务员时，用户还要提供一个“SOURCE CODE”。它不参与生成解锁码。它可能是经销商用来收取交易费的一种方式。在 eBay 上浏览时，我发现许多编号带有暗示过去/现在零售商的名称。`12-BSTBY` BestBuy、`24-CCITY` Computer City、`22-CUSA` CompUSA、88、11-1111、`38-EB` Electronic Boutique、`44-FTRSP` Future Shop（加拿大）、`34-EGGH` Egghead Software，以及 `56-MCTR` Media Play/ Musicland。

它原本打算如何运作

第一次接触很流畅。GUI 做得很不错。用户可以直接进入 Quake 共享软件版，也可以点击 _QUAKE UNLOCK_。

![](articles/a19/images/a19-008.png)

![](articles/a19/images/a19-009.png)

CD-ROM 还设有一个 _ID STUFF_ 栏目，可以浏览 id 游戏的目录并解锁其中任意一款。那里有 _DOOM_ 的多个版本，还有 _HEXEN_ 和 _HERETIC_。

![](articles/a19/images/a19-010.png)

![](articles/a19/images/a19-011.png)

解锁流程一旦启动，GUI 就会生成一个 _CODE NUMBER_（我称之为 CHALLENGE），需要通电话告知服务人员。付费之后，你会收到一个 _UNLOCK CODE NUMBER_（我称之为 SERIAL）。两个号码上的校验和缓解了这种原始固话通信方式带来的问题。

为避免重放攻击，CHALLENGE 每次运行程序时都会变化，并且在 GUI 活动期间每 5 分钟轮换一次。

![](articles/a19/images/a19-012.png)

![](articles/a19/images/a19-013.png)

屏幕上甚至带着 id Software 早期那种标志性的挑衅口吻（“那些太抠门的人”）。注意还有一条提醒，建议用户在解锁后备份游戏。由于 _CHALLENGE_ 包含一些随机性，_SERIAL_ 无法被重复使用。

![](articles/a19/images/a19-014.png)

![](articles/a19/images/a19-015.png)

乍看之下，这套流程似乎很稳固。用户必须拨打解锁服务来获取密码。只有拿到那个密码，才能完成最终解锁。那么是哪里出了问题呢？

TestDrive，引擎盖下面

驱动锁定/解锁的工具由 TestDrive 公司提供（存档的 [www.testdrive.com](http://web.archive.org/web/19970116210154/http://www.testdrive.com/)）。其想法是给玩家一种“先试后买”的方式，并让他们能立即购买程序的完整版。

他们的加密器能够“变性”（denature）一个 `.EXE` 可执行文件。它把前 32 KiB 替换为自定义头（尝试运行被变性的可执行文件会显示 “This application has been disabled”），把文件重命名为 `.MJ3`，将原始头加密为 `.ST3`，并签发一个种子。

普通 EXE

变性后的 MJ3

分块 ST3

秘密种子

让我们用我生成的 [filemap](https://fabiensanglard.net/quake_shareware_cd/cdrom.html) 窥视一下 [Quake 共享软件版 CD](https://archive.org/details/cdrom-quake-shareware) 内部（推荐分栏视图）。在那棵目录树里，我们可以看到每个可用游戏对应一个 `MJ3` 文件。我们还能看到 `PAGEMKR` 归档里的所有 `ST3` 文件。“还原”（renature）一个 `MJ3` 为 `EXE` 游戏安装程序所需的一切都在那里，只差那个秘密“种子”，而它肯定是由 SERIAL 派生出来的。

照这样描述，流程里没有任何缺陷。秘密种子来自解锁服务器，绑定到一个不可重复使用的 CHALLENGE/SERIAL。但黑客团队 GNOMON 找到了办法。

QCRACK.EXE 如何工作

![](articles/a19/images/a19-016.webp)

发布于 10/08/96（[gnomon.nfo](https://fabiensanglard.net/quake_shareware_cd/gnomon.nfo)），仅比 Quake 零售共享软件版 CD 上架晚 39 天，`QCRACK.EXE` 是一个能在给定 _CHALLENGE_ 时自动生成 SERIAL 的工具。

GNOMON 小组成员搞明白的是，**通过电话收到的 SERIAL 根本不含任何秘密**。它只是一张**付款凭证**。

随 CD 发行的 _QUAKE unlock_ 程序 `FLOW.EXE` 自己就能从 CHALLENGE 生成 SERIAL。它所做的一切只是检查本地生成的 SERIAL 与用户输入的 SERIAL 是否一致！整个保护机制依赖的是**隐晦式安全**。

从 CHALLENGE 到 SERIAL 的流水线相当绕，但 rmolina 在 2016 年将其逆向了出来\[8\]。

1.  11 位的 CHALLENGE 被拆成一个 4 位 GAME-ID，和一个 7 位数字，由此得到一个 OFFSET 和一个 DEPTH。
2.  GAME-ID 索引一个加密数据库 _SKU.17_，它给出一个代号（例如：doom2）。
3.  该 CODENAME 允许在 _FLOWLIB.LIB_ 归档中检索一个 512 字节的 DOC 文件（例如：DOOM2.DOC）。
4.  与 CODENAME 和字符串 “Testdrive Corp.” 混合后，DOC 会把一个 508 字节的硬编码表转换成一个对该游戏标题唯一的、含 254 个 16 位值的表。
5.  DEPTH 和 OFFSET 倒着遍历那张表，逐次 XOR DEPTH，生成单个 16 位值 MEM。
6.  然后 SERIAL 就是 `unlock = ((reverse7(GAME_ID) + MEM + 0x18) & 0x7F) + 0x83 * ((MEM ^ 0x1EA3) + 0x1700A1)`，打印时带一个前导 B。

更多的缺陷

我研究得越多，就越觉得负责此事的人根本没有时间打磨成果。

> 能归因于愚蠢的，就不要归因于恶意。能归因于时间压力的，就不要归因于愚蠢。Fab 剃刀

深入 [Quake 共享软件版 CD](https://fabiensanglard.net/quake_shareware_cd/cdrom.html) 内部，会发现更多问题。

-   解锁系统的一些部分看起来从未测试过。由于一个 bug，Final DOOM 无法通过拨打解锁中心来解锁。“Final Doom” 的 GAME-ID 是 12。SKU.17 里有一个拼写错误，使得 GAME-ID 12 对应到 CODENAME “Final”（大写 F）。这导致 SERIAL 生成时检索到错误的 DOC。正确的值是 “final”。这造成了一种再熟悉不过的局面：非正版用户比付费顾客享有更好的体验。
-   分步概述提到一个加密的 `SKU.17` 文件。在 `FLOWDIR` 归档里有一个同名文件 `SKU.TXT`，是纯文本、完全未加密的版本。还有更多 TXT 文件与其 `.17` 加密版本一一对应（PRODUCT.TXT、EXE.TXT）。
-   有几个文件是临时文件（DM.TMP）、编辑器产物（FLOWWORK.BAK），或者根本没被使用（ENCRYPT.EXE）。
-   库格式没有加密也没有打乱。弄清楚 `.DIR` 格式的难度很低，可以轻松访问生成 SERIAL 所需的全部 DOC 文件。

参考资料

* * *

<table><tbody style="vertical-align: top;"><tr><td class="ref" style="width:1ch;"><a name="footnote_1"></a><a href="#back_1">^</a></td><td class="ref" style="width:4ch;font-variant-numeric: tabular-nums;text-align: right;white-space: pre;">[1]</td><td style="width:100%;text-align:left;" class="ref"><a href="https://archive.org/details/aris-entertainment-media-clips-10-cd-rom-set/">MediaPack 10 张 CD 合集</a></td></tr><tr><td class="ref" style="width:1ch;"><a name="footnote_2"></a><a href="#back_2">^</a></td><td class="ref" style="width:4ch;font-variant-numeric: tabular-nums;text-align: right;white-space: pre;">[2]</td><td style="width:100%;text-align:left;" class="ref"><a href="https://archive.org/details/media-clips-tropical-rainforest">MediaPack 热带雨林</a></td></tr><tr><td class="ref" style="width:1ch;"><a name="footnote_3"></a><a href="#back_3">^</a></td><td class="ref" style="width:4ch;font-variant-numeric: tabular-nums;text-align: right;white-space: pre;">[3]</td><td style="width:100%;text-align:left;" class="ref"><a href="https://archive.org/details/wild-places_202503">MediaPack 荒野</a></td></tr><tr><td class="ref" style="width:1ch;"><a name="footnote_4"></a><a href="#back_4">^</a></td><td class="ref" style="width:4ch;font-variant-numeric: tabular-nums;text-align: right;white-space: pre;">[4]</td><td style="width:100%;text-align:left;" class="ref"><a href="https://www.sfgate.com/entertainment/article/COMPUTER-GAME-REVIEW-Quake-Is-Here-Big-3239903.php">Quake 来了</a></td></tr><tr><td class="ref" style="width:1ch;"><a name="footnote_5"></a><a href="#back_5">^</a></td><td class="ref" style="width:4ch;font-variant-numeric: tabular-nums;text-align: right;white-space: pre;">[5]</td><td style="width:100%;text-align:left;" class="ref"><a href="https://groups.google.com/g/rec.games.computer.quake.misc/c/7EybGy6DgHs">什么时候能在商店买到（rec.games.computer.quake.misc）</a></td></tr><tr><td class="ref" style="width:1ch;"><a name="footnote_6"></a><a href="#back_6">^</a></td><td class="ref" style="width:4ch;font-variant-numeric: tabular-nums;text-align: right;white-space: pre;">[6]</td><td style="width:100%;text-align:left;" class="ref"><a href="https://fabiensanglard.net/quake_shareware_cd/gnomon.nfo">gnomon.nfo</a></td></tr><tr><td class="ref" style="width:1ch;"><a name="footnote_7"></a><a href="#back_7">^</a></td><td class="ref" style="width:4ch;font-variant-numeric: tabular-nums;text-align: right;white-space: pre;">[7]</td><td style="width:100%;text-align:left;" class="ref"><a href="https://groups.google.com/g/rec.games.computer.quake.misc/c/bKagYftTyug">关于 Quake 共享软件版 CD 的问题（rec.games.computer.quake.misc）</a></td></tr><tr><td class="ref" style="width:1ch;"><a name="footnote_8"></a><a href="#back_8">^</a></td><td class="ref" style="width:4ch;font-variant-numeric: tabular-nums;text-align: right;white-space: pre;">[8]</td><td style="width:100%;text-align:left;" class="ref"><a href="https://rmolina-co.blogspot.com/2016/08/quake-testdrive-y-qcrack.html">Quake, TestDrive y Qcrack</a></td></tr></tbody></table>

* * *

\*
