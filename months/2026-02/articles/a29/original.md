# 深度解析谷歌版「豆包手机」：Android 的统治者下了一盘什么棋？｜AI 器物志

![Image](images/01.gif)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：AI Artifacts。栏目字标动画中，字母移动、旋转，辅助框线随之变化。

</details>

![Image](images/02.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：AI器物志。黑色字标配蓝紫色字框，为栏目装饰。

</details>

编者按：

当 AI 开始寻找自己的形状，有些选择出人意料。

AI 在智能手机上生出了一颗独立按键，似乎让智能手机找回了久违的进化动力。眼镜凭借着视觉和听觉的天然入口，隐隐有了下一代个人终端的影子。一些小而专注的设备，在某些瞬间似乎比 All in one 的设备更为可靠。与此同时，那些寄望一次性替代手机的激进尝试，却遭遇了现实的冷遇。

技术的落地，从来不只是功能的堆叠，更关乎人的习惯、场景的契合，以及对「好用」的重新定义。

爱范儿推出「AI 器物志」栏目，想和你一起观察：AI 如何改变硬件设计，如何重塑人机交互，以及更重要的——AI 将以怎样的形态进入我们的日常生活？

---

原本以为，三星 Galaxy S26 系列早已被曝光，发布会也就走个流程。没想到三星和 Google 还藏了一手。

两家公司共同展示了 S26 搭载的全新 Gemini 智能体能力：口头吩咐一句话，Gemini 就能在 Uber 帮你打车，或者 DoorDash 上点外卖。

![Image](images/03.jpg)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：Task automation；Uber；Working on this task；Automating tasks...；View progress；Ask Gemini。背景卡只见 Evening is [上缘裁切]、Have a wonderful night. Showers possible. Low 12[末尾不清]。

阅读中译：任务自动化；正在处理该任务；正在自动执行任务；查看进度；向 Gemini 提问。照片展示任务状态，不是支付或完成订单的证明。

</details>

▲ 图源：Android Central

这个功能目前还处于早期预览阶段，仅在美国和韩国提供。

**你可以理解为，Google 和三星一起联手，做了一个全球版的「豆包手机」（准确来说叫豆包手机助手）。**Galaxy S26 系列只是开始，这些能力后续会推送到 Google Pixel 10 手机，以及更多 Android 17 设备上。

在看过、用过许多个手机/电脑系统级 AI 智能体，也深度使用过「豆包手机」之后，再看这次的 Gemini 智能体，我觉得关于它的讨论不该止于一个「新功能」。

诚然，这不是 Android 操作系统的底层框架首次为了容纳智能体而被深度定制——包括 OPPO、荣耀、华为等在内的许多厂商都已经做了相当多的早期的尝试。

**但这可是 Google，是 Android 操作系统的绝对拥有者。**

如果说字节跳动作为一个「外人」，做的尝试对国民级 app 犯了「大不敬」——Google 来做这件事情，意义就完全不一样了。

不过别急，我们还是先看看，这次 Google 和三星做的「豆包手机」，到底怎么一回事。

### 三星「豆包手机」，用起来怎么样？

三星和 Google 这次展现的「Gemini 自动任务」能力，能够模仿人类操作手机，从而实现任务的自动化。背后的实现思路，是 AI 读屏理解 + 系统底层/应用层 API 的双重路径。

需要注意的是，字节和努比亚共同开发的「豆包手机」，重度使用系统级权限的能力，以及读屏，而非 API。你可以理解为，豆包手机主要走的是「没跟应用开发者打好招呼」的（至少主流国民级 app 没有），「硬来」的实现思路，也为国民级 app 对其封杀抵制留下了把柄。

而三星和 Google 这次在 Galaxy S26 系列上做的 Gemini 智能体，可以说两者兼备。根据三星方面透露的信息，其应用商城排名前 200 的应用都能支持（但仅限特定应用的使用效果可以保证，后面详述）——说明三星、Google 至少大体上这些应用开发者打好了招呼。

![Image](images/04.gif)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

开头为 Family Chat：Mary「Movie and pizza night who is in?」；Richard「One large pepperoni pizza!」；未署名的右侧气泡「I'm good with that as long as there are no onions.」。Gemini 任务卡：

I'm on it. I'll let you know when your order is ready for you to complete. In the meantime, you can leave this chat.

Working on this task；Opening Grubhub...；View progress；Ask Google Gemini。

任务页标题 Pizza order from Dimi's，底部 Stop task、Take control。状态依次出现 Opening Grubhub to start your order...、Searching for Dimi's Pizzeria...、Selecting Dimi's Pizzeria...、Searching for Pepperoni Pizza...、Selecting Pepperoni Pizza...、Adding Pepperoni Pizza to bag...。

应用页可见 Delivery、Pickup、Grocery、Pharmacy、Flowers、Alcohol、Convenience；分类 Burgers、Fast food、Healthy、Donuts、Burritos；Reorder Now、Top Picks for You。可见推荐 Bun Intended、California Burger, Large、Fries +1 orders；Toss & Turn Salads、Salmon Avocado Bowl (x2)、Grilled Chicken... +2 orders。推荐不是本次已选菜品。餐馆页可见 Dimi's Pizzeria、Popular Items、Limited Time Deals、Pizzas、Wings、Melts、Sides、Pasta、Dipping Sauces、Desserts、Beverages。

菜品 Pepperoni Pizza，起价 $18.25+；说明 Tomato and herb sauce topped with lots of pepperoni and mozzarella.；Quantity；Pizza Size；Large (+$3.50)；Pizza Crust；Hand-Tossed Pizza；Make 1 required selection: $21.75。这里起价、尺寸加价和按钮金额是不同口径，非实际已付费用。优惠、餐馆评分等小字看不清。

底部限定：Sequences shortened and simulated. Supervise closely, interrupt when needed. Select apps only. Compatibility and availability varies. 18+.

阅读中译：这段序列经过缩短且为模拟，需要密切监督、必要时中断；只支持指定应用，兼容性和可用性有差异，18 岁及以上。演示是从需求到购物袋的过程，最后状态为「正在加入」，不能声称已完成真实付款。

</details>

我们来看《连线》杂志的体验效果：直接呼出 Gemini，告诉它自己要去机场，Gemini 应用本身会打开一个「虚拟窗口」中打开 Uber，并在后台开始执行这个动作，用户可以随时点击进入查看 Gemini 的执行进程。

由于当地有几个不同的机场，Gemini 很快又提醒用户选择合适的目的地；下单时，Gemini 也会把界面推到用户面前，方便用户选择合适的车辆并支付。

Gemini 的「虚拟窗口」，可以理解为一个沙箱化的「虚拟机」，是 Google 对用户隐私保护的一种考量。过去的 Gemini 运行在 Android 系统中，但这次的新 Gemini 智能体操作应用时，仅限在这个沙箱内工作，并不会触及设备的其他部分。

再多提一嘴：如果大家用过 Manus、 月暗的 Kimi computer、智谱 AutoGLM 等，具备云电脑/云手机能力的智能体产品，应该就很容易理解这个 Gemini 虚拟机的逻辑了。

![Image](images/05.jpg)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：Working on your task；Proceeding to set the pickup and destination.；Take control；Stop task；9to5Google。内嵌 Uber 页面可辨 UberX、Comfort、UberXL，但地图小字、各车型金额及按钮前缀在来源分辨率下不清。

阅读中译：正在执行任务，设置上车点与目的地；用户可接管或停止。图源沿原文是 9To5Google 的公开产品报道照片；不能用界面常识补出价格和地址。

</details>

▲ 图源：9To5Google

这算是相当简单的任务，不少国产 AI 手机助手在一年前都已经攻克了这种场景。

**而 Gemini 更加杀手级的能力，是和此前已经长线布局的读屏、抓信息特性相结合。**

比如，当用户和朋友聊到聚会要订披萨，用户可以直接叫出 Gemini，吩咐一句「弄清楚订单」，Gemini 就能直接抓取聊天中提到的披萨店，甚至特定的披萨种类，整理好每个人的需求。

![Image](images/06.gif)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

Family Chat；Today。
Mary: Movie and pizza night who is in?
Richard: One large pepperoni pizza!
[右侧气泡未显示姓名]: I'm good with that as long as there are no onions.
Oscar: Large lemonade also.
Richard: I'll also share one large BBQ chicken pizza with dad.
Oscar: Garlic knots plzzzz!

用户请求：Hi Google Gemini, look at the chat and figure out the order.
状态：Checking screen and app info...；Analysis；Analyzing。
可见结果：Based on the "Family Chat", here is the order everyone is putting together:；Mary: Initiated the movie and pizza night.

阅读中译：Mary 发起电影披萨之夜；Richard 要一个大号香肠披萨，还要与爸爸分一个大号烧烤鸡肉披萨；另一个未署名的人要求不要洋葱；Oscar 要大杯柠檬水和蒜香面包结。用户让 Gemini 查看聊天并整理点单，画面只露出整理结果的开头，不能把整个最终答案补写出来。表情、拖长 plz 的重复字母不承担份数信息。

底部限定：Sequences shortened and simulated. Supervise closely, interrupt when needed. Select apps only. Compatibility and availability varies. 18+.



</details>

随后，用户可以直接让 Gemini 在外卖平台 Grubhub 上点外卖，AI 会按照刚梳理完成的订单需求，在后台自动化把所有食物添加到购物车，交付给用户确认和下单。

![Image](images/07.gif)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

Pizza order from Dimi's；Lemonade；$4.95；Choose Size；2 liter (+$2.00)；Make 1 required selection: $6.95；Quantity；Adding Lemonade to bag...；Stop task；Take control。

Google Gemini 通知：Finish up your task。I've navigated to the final checkout screen for you to review the delivery details and place the order.；Open Grubhub。

购物袋 Your order，Dimi's Pizzeria，Delivery in 30-40 min：

| 菜品 | 可见选项 | 显示金额 |
| --- | --- | --- |
| Pepperoni Pizza | Large (+ $3.50)；Hand Tossed Pizza；Tomato and Herb；Pepperoni；Mozzarella | $21.75 |
| Lemonade | 2 liter (+ $2.00) | $6.95 |
| BBQ Chicken Pizza | Large (+ $3.50)；Hand Tossed Pizza；Barbeque；Applewood Smoked Bacon；后续未展开 | $26.60 |
| Garlic Knots | 数量控件为 1 | $7.20 |

Include utensils, napkins, etc.；Offer applied；No fees on this order；Add items；Continue to checkout。

核对页 Review your delivery order：Contact info；S S；(562) 555-3540；Deliver to；508 Mission Crest, San Francisco, CA；Cross street: Crest Ave and Gate St；Contact-free delivery: On；Drop-off location: Front door of my house/...；Notification: Text me；Notes for the driver；Please leave bag inside the main door, underneath the mailboxes.；Your payment；Payment method；Google Pay；Check out with GPay；By placing your order, you agree to Grubhub's Terms of Use and Privacy Policy.

底部原有两行：Sequences shortened and simulated. Supervise closely, interrupt when needed. Select apps only. Compatibility and availability varies. 18+.

阅读中译：演示把柠檬水加入购物袋后，通知用户检查配送并完成下单；购物袋展示四项食物和各自费用，核对页展示无接触配送、放置位置、短信通知及 Google Pay。放置位置那一行原界面本就省略，不能补出省略内容。画面没有付款成功页、订单号或最终实付总额。

</details>

有时，订餐的情况会没那么顺利，Gemini 也会尝试自己先去解决突发状况，并给用户提供解决方案。有一次，披萨店在繁忙时段限制了大号披萨的下单量，Gemini 就会询问能不能点两个中号代替。

还有一个例子：用 Google Keep 笔记列举了烧烤派对的出席名单，并标注了素食主义者。Gemini 可以先计算好整个派对总共需要多少热狗和面包，然后再让它去采购食材，几分钟后商品全部被安放在了 DoorDash 平台的购物车里。

Google Android 生态系统总裁 Sammer Samat 透露，Gemini 并非提前「记住」了这些平台操作的步骤和线路，而是真的在利用推理能力，模仿人类查看屏幕并进行下一步操作，这意味着 Gemini 未来能在更多场景发挥潜力。

这里你能看到，Gemini 首批主打订餐、叫车场景，这一点倒是更像春节前千问所做的事情。

![Image](images/08.jpg)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：Working on your task；Uber；Eats；Courier；Sh[右侧截断]；Where to?；Later。地点条目 Terminal 3 (Door 3-4)、San Francisco International Airport (SFO[末尾不清])、35% off select rides；Union Square、[门牌号不清] Geary St Ste 200, San Francisco, CA、40% off select rides。推广 Welcome to the Metreon!；Learn more；Suggestions；Ride（40%）、Reserve（Promo）、Food、2-wheels（40%）；30% off select product types ends[后续未显示]；Home、Services、Activity、Account。

阅读注：原文标图源 Wired，照片是公开报道的任务操作示例，不是聊天。

</details>

▲ 图源：Wired

又一个「豆包手机」，来自 Android 官方

对比真正「全能」，连微信收藏都能帮忙找的豆包手机助手（至少在被抵制之前），Gemini 目前的能力还相当局限，聚焦在打车、外卖、杂货这些日常场景，虽说底层技术能力更强，但用户的实机使用效果，跟鸿蒙的小艺、荣耀的 YOYO 等国产手机 AI 助手并无太大不同。

**不过正如文章一开头提到，Google 手握一整个 Android 生态，有着绝对的号召力和掌控力。**

随着 Gemini 自动化能力的发布，Google 也详细公开了背后 Android 系统的底层布局和未来计划——有两个方向，简单来说，**就是既「苹果」又「豆包」。**

首先，Google 去年发布了一个名叫「AppFunctions」的框架，允许开发者公开应用特定的功能和特性入口，以便 AI 助手调用。

Google 将 AppFunctions 类比为 Android 的「模型上下文协议」（MCP），可以简单理解为一个对话标准，帮助第三方的 App 应用和 AI 模型进行对接。

![Image](images/09.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：Android Developers > Get started > Jetpack > 库；该内容对您有帮助吗？；appfunctions；API 参考文档；androidx.appfunctions。

允许应用与 AI 助理分享功能和数据，使 AI 助理能够直接在设备上发现并执行任务，以满足用户请求。

| 最近更新时间 | 稳定版 | 候选版 | Beta 版 | Alpha 版 |
| --- | --- | --- | --- | --- |
| 2025 年 11 月 19 日 | - | - | - | 1.0.0-alpha07 |

阅读注：这是文档页面截图，不是架构图；版本表按截图时点记录，不冒称当前最新版。

</details>

这个框架类似苹果的 App Intents。在苹果的构思中，用户可以使唤 Siri 来操作各种 app 来实现功能，而底层实现方式就是通过 App Intents ——新一代 Siri 迟迟不能落地的前提下，App Intents 足以提供不错的效果。

Google 的 AppFunctions 也是同理。

比如用户下达指令，希望能从好友的电子邮件中找到一个食谱，并将相关配料加入购物清单中。AI 接到命令，首先调用邮件 App「搜索」的功能入口，检索并提取出相关内容，然后调用备忘录的「购物清单」入口，把数据填入整理。

一些 AppFunction 功能已经在三星 Galaxy S26 和 One UI 8.5 系统中落地。比如，用户可以对 Gemini 下达指令，找出相册中的特定照片，并用短信发送给朋友。

需要注意的是，整个过程中，Gemini 不需要打开相册和短信 App，甚至没离开 Gemini App，而是通过 AppFunctions，把对应入口抓取到 Gemini 之中执行操作，效率更高。

**本质上，基于 AppFunctions 的实现方式，和过去的 API 路径逻辑相同。这是一种「打好了招呼」的解题思路。**

![Image](images/10.gif)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

Photos of Lily；12:45；Ask Gemini。
用户：Show me pictures of my cat from Samsung Gallery。
工具：Samsung Gallery；Connecting...。
回答：Sure, here are photos of your cat from Samsung Gallery。
Gallery 卡片显示三张猫照。
用户：Send the second one to Patrick on Messages and say ain't she cute。
工具：Messages；Connecting...。
结果：Here's your message to Patrick with the second photo of Lily.
卡片：Patrick Schmitt；+44 02091 45832；Ain't she cute?；附第二张猫照。

阅读中译：用户要查看 Samsung Gallery 里的猫照，再把第二张通过 Messages 发给 Patrick，并写「她是不是很可爱？」；界面显示联系人和带图消息卡，不足以独立证明短信已送达。

底部限定：Sequences shortened and simulated. Supervise closely, interrupt when needed. Compatibility and availability varies. 18+。即序列缩短且为模拟，需要监督、可中断，兼容性和可用性有差异，18 岁及以上。

</details>

但是，并非所有 App 都做好了相关的适配。没关系，Google 还做了另一手准备。

昨天发在 Android 开发者博客上的一篇文章中，Google 明确提出：公司还在开发一个 UI 自动化的框架，让 AI 助手和第三方应用模仿人类，直接打开 App 一步步操作。

![Image](images/11.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

Android Developers Blog；Android 开发者博客；Search blog；The latest Android and Google Play news for app and game developers.；Android Developers →；Android 开发者 →。

Enabling agentic apps with intelligent UI automation

While AppFunctions provides a structured framework and more control for apps to communicate with AI agents and assistants, we know that not every interaction has a dedicated integration yet. We’re also developing a UI automation framework for AI agents and assistants to intelligently execute generic tasks on users’ installed apps, with user transparency and control built in. This is the platform doing the heavy lifting, so developers can get agentic reach with zero code. It’s a low-effort way to extend their reach without a major engineering lift right now.

本书编者补译（AI 辅助）：AppFunctions 为应用与 AI 智能体、助手通信提供结构化框架和更多控制，但目前并非每种交互都有专门集成。Google 也正在开发 UI 自动化框架，让智能体和助手在用户已安装的应用中智能执行通用任务，并内置用户可见性与控制。繁重工作由平台承担，开发者因此可以无需编写代码，就让应用获得被智能体触达的能力；这是一种当前无需重大工程投入就能扩展触达范围的低投入方式。

「正在开发」「目前并非每种交互」及 right now 的时间范围保留，不写成已全面上线；zero code 仅指这里声称的代理触达方式，不扩展为所有功能或所有维护均无需代码。

</details>

**——这，就是翻版的「豆包手机」了。**

不过，尽管 Google 说以后 UI 自动化会承担真正的「重活」，在这次的 Galaxy 26 系列当中，UI 自动化只是一个「早期预览版」。

![Image](images/12.jpg)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写（公开作者豆包手机操作示例）：

左屏：19:40；昵称小熊[末字不清]；关注；截屏分享至；返回到搜索结果页面；补充、接管、停止。瓶身可读 sanofi、SHEVEU、Soothes & Shines、Anti-dandruff Shampoo、DAILY USE、with Natural Oils、PLUS Six Amino Acids、For all hair types、375ml；顶部部分宣传词与背景瓶罐小字不清。

中屏：19:40；SHEVEU去屑洗发水；67；品牌官方、天猫国际、19.7万粉丝；SHEVEU、赛逸；SHEVEU赛逸官方海外旗舰店；月销超7万件宝贝；本月上新10件；进店；跨境洗发水NO.1；1%二硫化硒 根源去屑；详情页立抢；会员专[一字不清]8元券；综合、销量、全部、天猫、店铺；二硫化硒、控油止痒蓬松、氨基酸、吸油、筛选。

左商品：375ml；满2件直降8%；sheveu去屑洗发水【自营】澳洲赛[标题截断]；7万+好评；¥89.3 券后价；1万+人付款。右商品：1%二硫化硒去屑止痒；[开头不清]抑制马拉色菌；品质保障、售后无忧；百亿补贴；澳洲赛逸sheveu洗发水二硫化硒去屑；无硅油洗发[后续不清]；第3名；¥33.25 补贴后；6万+人付款。底部：关闭弹窗查看商品详情；补充、接管、停止。

右屏：19:47；豆包；内容由AI生成；任务完成；帮我在小红书平台找一款去屑效果最好的洗发[界面省略]；分享；跳转查看。

已为你在小红书找到相关去屑洗发水，并在淘宝、京东进行比价，相关价格信息如下：

1. SHEVEU赛逸去屑洗发水：淘宝券后89.3元（375ml）、补贴后33.25元；京东补贴价27.89元（200ml）。
2. 侧柏叶相关去屑洗发水：淘宝侧柏叶生姜洗发水56.05元（500g）、侧柏叶防非脱洗发水46.64元（500ml）、侧柏叶防脱洗发水50.44元（500ml）、侧柏叶生姜何首乌洗发水18.51元；京东[品牌小字不清]侧柏叶洗发水32.8元。
3. 清扬去屑洗发水。[下面被界面遮挡，未展示完整价格]

操作手机、深度思考、打电话、帮我写；发消息或按住说话…。

阅读注：不同容量、券后价与补贴价不能直接混同比较；「防非脱」照图保留，不能按常见商品名擅改；上述均为商家展示或 AI 汇总，不验证售价或药理。

</details>

▲ 豆包手机帮我种草比价洗发水

如果说 AppFunctions 需要 App 开发者进行额外的适配工作，那么 UI 自动化框架则是把工作量都留给 AI 智能体，无需任何额外适配，但效果非常取决 AI 智能体的能力，优势就在于一上线就能覆盖大量应用。

现在你可以看到，在 Google 的 Android Gemini 智能体计划中，AppFunctions 和 UI 自动化是两条路线，互为补充：通过规范化、可追溯的接口方式来确保最大限度的兼容性，同时为真正代表未来的读屏交互模式打好基础。

Google 还表示，这不会只是 Gemini 的专属功能，而是 Android 系统的特性。

**这也意味着，未来不管是手机厂商自己内置的 AI 助手，还是 ChatGPT 等第三方应用，都能调用 AppFunctions 执行任务，或者「读懂」手机 UI 进行自动操作。**

值得一提的是，在国行用不了 Gemini 的情况下，三星 Galaxy S26 的 Bixby 助手也能实现点外卖、叫车、电商比价的功能。我们可以合理推断，三星在国内也找到了一家模型供应商来替代 Gemini 的身份，至于这些大模型小龙当中具体是谁，可能就取决于过去一年里谁在手机智能体上成绩更突出了。

![Image](images/13.jpg)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：保存、分享、收藏；Bixby 问答；发布到抖音；智能文案；百度识图；图片思维导图；朋友圈文案；购买；输入 Bixby 命令；ifanr 水印。其余被手指挡住的文字不补。

阅读注：画面是公开文章作者展示的图片操作功能入口，按钮存在不证明相应任务已经执行成功。

</details>

### AI 手机的道路，不会只有「孤勇者」

去年「豆包手机」惊艳亮相，又因为令人遗憾的情况而「早夭」。在深感遗憾的同时，也让我们不禁去思考，AI 自动化的模式，就是 AI 手机的理想模式吗？

这个问题，没有个三五年也得不出答案。至少，豆包手机不是单打独斗，手握 Android 系统的 Google，同样选择了这个路线，而且话语权大得多。

![Image](images/14.png)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图描述：发布会大屏的手机图形内是彩色星芒标志，下方有演讲者与观众。

</details>

其实当豆包手机火到海外之后，就有网友开始畅想，如果 Google 在 Pixel 以及 Android 手机上推广这个技术，那前景将会非常广阔。

虽然我觉得，Google 对于怎么回答「AI 手机」这个命题，其实也没有一个非常清晰的答案，更像是因为手上同时有 AI、系统和硬件，每个方向都尝试一下，说不定就有一条路跑通了。

但至少，Google 已经为 Android 打好了「系统级自动化」的样板，接下来不少新机，都有了化身「豆包手机」的潜力。

这个浪潮或许还不止于 Android 阵营。别忘了，苹果已经和 Google 达成合作，Gemini 将成为 Siri 的技术支持。而 App Intents 和 AppFunctions 又非常相似……

![Image](images/15.gif)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写与流程说明：

编辑控件：Cancel；Done；ADJUST；AUTO；Clean Up。相片浏览页：New York；日期和时间的小字看不清。Notes 标题：Stacey's bio for songwriting workshop。

Notes 正文：

Stacey is a mononymic pop sensation hailing from the Pacific Northwest. Since 2017, they have released three albums and one EP and have toured extensively, playing shows worldwide from Baltimore to Belgrade to Busan. They have recently begun experimenting with generative songwriting processes. Their six-week workshop will be structured around the question of how to integrate technology into one's creative practice. Stacey believes in treating art as an all-encompassing pursuit—a system designed to function as a positive feedback loop. Over 12 sessions, Stacey will share their approach to using emergent technology to feed one's artistic ambitions.

本书编者补译（AI 辅助）：Stacey 是来自美国太平洋西北地区、以单名活动的流行歌手。自 2017 年以来，已发行三张专辑和一张 EP，并在巴尔的摩、贝尔格莱德、釜山等地巡演。近来开始尝试生成式歌曲创作。六周工作坊将讨论如何把技术融入创作实践。Stacey 把艺术视为涵盖各方面的追求、一个正向反馈系统，并计划用 12 次课程分享如何以新兴技术支持艺术创作。

阅读注：画面展示编辑同一张照片、离开编辑页、切换到 Notes，再把照片加入笔记的产品演示。

</details>

▲ AI Siri 的演示

再往前看一点：Gemini 智能体甚至不只局限于 AI 手机。在 Sammer Samat 设想中，未来智能眼镜、AI 吊坠，甚至是汽车，只要有 Gemini，就能用它来完成复杂的任务——当然，这样的场景距离落地还有距离。

不过，Google 也只是在技术层面跑通了 AI 自动化的路线，而范式成立，不代表问题消失。豆包手机当时遇到的种种矛盾，也会成为后来者不得不面对的挑战。

首先当然是隐私和安全问题。Google 的饼画得很大，未来调用、操作手机 App 的将不仅限于 Gemini，一些第三方 AI 应用能更深入用户的数据核心，如果有伪装的恶意应用利用了这些接口，也会造成更大的损失。

![Image](images/16.jpg)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：Gemini；10:43 AM；Working on your task；Changing the destination to Palace of Arts...；Uber；Stop task；View progress；9to5Google。背景活动卡上的数字和天气读数看不清。

阅读中译：正在处理任务、改变目的地；可停止、查看进度。出处沿原文 9To5Google。这是媒体公开的产品演示图。

</details>

▲ 图源：9To5Google

更激烈的矛盾，是手机硬件厂商、模型/智能体能力提供商、大平台应用这三者之间，围绕 AI 时代新「入口」的争夺。这也是原版的豆包手机，一度最难逾越的高墙。

毕竟，用 Gemini 叫车，可能意味着用户不用再看到 Uber 的会员促销、广告推荐，甚至不再形成品牌黏性，直接损害到应用服务商/广告行业的收益。

中国有互联网/AI 巨头，海外何尝不是如此？像 Meta、Amazon 这样的老对手，本身还拥有强势的平台与生态，它们未必心甘情愿对 Google 开放，让 Gemini 来自动化一切。无论是以隐私、安全，还是平台规则为由，设置限制、提高接入门槛，博弈必然发生，争斗将进一步白热化。

至少 Google 对未来很有信心。**Sammer Samat 认为，AI 技术已经进入了「正在进行时」，开发者与其绞尽脑汁对抗 ，还不如去思考一个合适的方式拥抱它。**

新与旧的对抗不可避免，即便是用户量再大的国民级应用也不会永远独善其身。最终的胜利者，多半可能是那些在变革前夜，就已经在勇敢追逐的玩家。

文｜苏伟鸿 杜晨

参考资料：
https://android-developers.googleblog.com/2026/02/the-intelligent-os-making-ai-agents.html

![图片](images/17.webp)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图说明：92×18 的页尾装饰横条，无可靠可读文字；不把装饰图当成信息表。

</details>

我们正在招募伙伴

**📮 简历投递邮箱**
hr@ifanr.com

**✉️ 邮件标题**
「姓名+岗位名称」（请随简历附上项目/作品或相关链接）

[更多岗位信息请点击这里🔗](https://mp.weixin.qq.com/s?__biz=MjgzMTAwODI0MA%3D%3D&mid=2652396877&idx=2&sn=dfef25453a6bf0dca147b0adca3deaf7)

![图片](images/18.webp)

<details>
<summary>原图转写与阅读译注（与作者正文分开）</summary>

原图转写：

WE ARE HIRING
高级编导

岗位职责
1. 主导爱范儿视频的内容策划与脚本撰写（含产品体验、科技故事、访谈等）；
2. 深度参与拍摄现场，把握节奏与氛围；
3. 同摄影、美术、剪辑紧密协作，保障成片节奏流畅、情绪在线。

能力要求
1. 熟悉消费电子行业，具备评测产品的能力；
2. 有视频策划与导演经验，懂基本的分镜逻辑、会写脚本、能控流程；
3. 熟悉社交媒体平台的内容逻辑；
4. 敢于创新新形式。

加分项
1. 会剪辑/调色/会 After Effects、DaVinci Resolve 等后期软件；
2. 对消费电子产品痴迷；
3. 曾是自媒体内容主创，擅长从 0 到 1 起盘项目。

页尾招聘的岗位是高级编导。

</details>
