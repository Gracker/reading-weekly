# 评估代码异味重构对 Android 应用程序能耗的影响

Hina Anwar、Dietmar Pfahl、Satish N. Srirama  
塔尔图大学计算机科学研究所，爱沙尼亚塔尔图  
hina.anwar@ut.ee  dietmar.pfahl@ut.ee  satish.srirama@ut.ee

*本书编者采用 AI 辅助翻译和校订。英文书目按原文保留。*

摘要—移动应用的能耗是一个备受研究者关注的领域。近期研究表明，通过提升移动应用的质量，有可能降低移动设备的能耗。频繁重构是实现这一目标的方法之一。本文探讨了 Android 应用中几种常见代码重构对性能和能耗的影响。实验结果表明，某些代码异味重构对 Android 应用的能耗有积极影响。对「重复代码」和「类型检查」这两种代码异味进行重构，能耗最多下降 10.8%。然而，能耗的显著降低似乎与执行时间的增减并无直接关联。此外，在所选 Android 应用中，代码异味重构顺序对能耗的影响较小。在分析不同代码异味类型的重构顺序时发现，对于所分析的应用，某些重构顺序会降低能耗，而另一些则会增加能耗。未来需要更多研究来探究软件应用的大小和年龄、开发贡献者的经验和数量等因素，与（a）发现的代码异味数量和类型，以及（b）重构后能耗和性能的影响相关联。

关键词—重构，软件维护，代码异味检测，代码功耗，代码异味，代码异味重构。

## I. 引言

便携设备的能耗问题长期受到研究界关注。其中，手机的使用最为普遍。「2018 年，全球手机销量接近 19 亿部。2019 年，智能手机销量有望继续增长，同比增幅为 5%」[1]。据 2010 年发布的一份在线报告，全球手机使用约占全球移动通信二氧化碳排放量的 0.25% [2]。这些数字表明，随着手机使用量按预测增长，相关的碳足迹也会增加。降低手机能耗有望改善这种状况。提高移动应用的软件质量是降低移动设备能耗的办法之一，而持续重构有助于提高软件质量。重构是「修改软件系统的过程，在不改变代码外部行为的前提下改善内部结构。代码异味表明软件设计和质量存在需要重构的问题」[3]。

重构代码异味可能影响移动应用的能耗。我们选用 Android 开源应用来研究这个问题，因为据 Gartner 报告 [4]，Android 占全球智能手机市场的 87.8%。我们假设，不管在哪个平台上，Java 代码都会出现 Fowler 等人 [3] 指出的那些异味，只是出现频率的分布可能不同 [5]。因此，我们从他们的清单中选取了本研究的代码异味类型和相应的重构方法。

在本文中，我们研究了代码异味重构对原生 Android 开源应用的能耗影响。Android 应用中的代码异味重构已从性能和可维护性等质量特性方面进行过讨论 [6]，[7]，但代码异味的能耗影响尚未得到充分探索 [8]–[11]。Pinto 和 Kamei [12]、Yamashita 和 Moonen [13] 的研究表明，开发者确实关注代码异味（如「长方法」、「特性依恋」）并进行重构。我们把以往的研究扩展到原生 Android 开源应用中常见的五类代码异味。先分别重构各类异味，再按不同的顺序组合重构，考察两种做法对能耗的影响。我们还研究了代码异味重构对执行时间的影响。本研究旨在通过探索代码异味重构对三个原生 Android 应用的能耗影响，补充 Verdecchia 等人 [14] 的研究发现。我们希望这些发现能帮助开发者改善 Android 应用的可维护性和能效。

本文其余部分组织如下。第二部分介绍相关工作。第三部分详细说明研究方法、假设和实验设置。第四部分展示结果。第五部分对结果进行讨论。第六部分介绍对有效性的威胁。最后，我们在第七部分总结研究发现并提出未来研究方向。

本研究获得爱沙尼亚研究委员会机构研究资助 IUT20- 55 和爱沙尼亚 ICT 研究卓越中心（EXCITE）的支持。

## II. 相关工作

多项实证研究调查了移动应用领域中代码异味对能耗的影响。

Sahin 等人 [15] 对九个 Java 应用进行了代码重构，并得出结论：代码重构可能增加或减少应用的能耗。该研究并未聚焦于代码异味，而是直接对源代码应用了 Eclipse IDE 重构工具中的六种代码重构，并评估了其能耗。

Morales 等人 [16] 分析了八种反模式（「Blob」、「Lazy Class」、「Long-parameter list」、「Refused Bequest」、「Speculative Generality」、「Binding Resources too early」、「HashMap usage」、「private getter/setters」），涉及 20 个开源 Android 应用，以研究反模式及反模式类型对能耗的影响。他们提出了一种名为 EARMO 的新型反模式修正方法，并评估了其性能，发现其中一个应用的电池续航时间延长了 29 分钟。

Rodriguez 等人 [9] 研究了面向对象设计与移动应用耗电量之间的取舍。他们分析了直接影响对象创建和对象间消息传递的代码异味，例如「上帝类」「大脑方法」「未封装字段」和「未自封装字段」。

Verdecchia 等人 [14] 讨论了五种代码异味（「长方法」、「特性依恋」、「类型检查」、「上帝类」和「重复代码」）的重构对三个基于 ORM 的 Java Web 应用的能耗影响。他们的结果表明，在三个应用中，有一个应用在重构每种代码异味后，其能耗受到了显著影响。

Reimann 等人 [17] 发布了一个包含 30 种 Android 代码异味的目录，这些异味与 Fowler 等人 [3] 列出的代码异味不同。他们引入了一个名为「Refactory」的工具，用于检测其目录中列出的异味并提出修复建议。尽管他们讨论了代码重构的能效问题，但这大多是基于文献的推测，需要通过实验获得的经验证据来验证这些说法。

Castillo 等人 [10] 分析了「上帝类」重构对两个 Java 应用的能耗影响。他们的结果表明，上帝类重构对能耗有负面影响。

Tufano 等人 [18] 和 Delchey 等人 [19] 讨论了代码异味在开发过程中何时以及如何出现在源代码中。他们分析了引入代码异味的情形、其影响的严重程度以及开发者如何处理它。

一些实证研究通过使用新颖的基于软件的工具对 Android 应用进行了分析，并评估了代码异味的能耗影响。Carette 等人 [20] 使用他们提出的名为 HOT-PEPPER 的自动化方法，对五个开源 Android 应用进行了实证研究，该方法使开发者能够检测并纠正三种 Android 特有的代码异味（「内部 Getter/Setter」、「成员忽略方法」和「HashMap 使用」）。重构所选异味后，五个应用中有一个的总能耗下降了 4.38%。

Di Nucci 等人 [21], [22] 提出了一种基于软件的新型工具 PETrA，用于测量 Android 应用的能耗，并通过分析公共数据集中 54 个移动应用，将其精度与硬件工具包进行了比较。结果显示，PETrA 的表现与硬件工具包相当。

> 译注。原句末尾为「despite using any hardware component」，直译为「尽管使用任何硬件组件」，无法凭此确定有无使用硬件。

在本文中，我们研究了代码异味重构对 Android 应用中五种常见代码异味的能耗影响。与本文最接近的工作是 Verdecchia 等人 [14] 发表的研究，他们在 Web 应用中测量了五种代码异味重构的能耗。我们的工作与以往研究的不同之处在于，我们专门聚焦于原生开源 Android 应用。在相关研究中，当探索 Android 应用中的代码异味时，重点通常是与特定移动资源相关的 Android 特有代码异味，以及它们与性能、可维护性和可持续性的关联。而在本文中，我们关注的是 Java 相关的代码异味及其能耗影响，因为 Android 应用所使用的编程语言也是 Java。

我们选择原生 Android 应用进行此项研究，是因为 Android 在智能手机市场中占据最大份额，即 87.8% [4]。根据 2017 年发布的一份在线报告 [23]，在北美所有商业交易中，有 44% 是通过移动应用完成的，这意味着原生移动应用更受用户青睐，其产生的销售额是桌面和 Web 应用的三倍。在 Stack Overflow 数据的一项调查中，结果显示 Java 是 Android 开发者中第二受欢迎的编程语言 [24]。从本节对现有工作的概述来看，关于 Java 代码异味在原生 Android 应用中的能耗影响的证据有限，值得进一步研究。基于上述调查中呈现的统计数据，我们预期我们的发现会对 Android 开发者具有参考价值。

## III. 研究方法

在本节中，我们介绍研究问题，确定用于重构的代码异味，介绍用于检测代码异味的工具，并定义我们研究的实验设置。

### A. 研究问题

RQ1：代码重构是否对 Android 应用的能耗有影响？

H10：应用原始版本与所有可能重构版本之间的能耗保持不变。

H11：应用原始版本与部分或所有可能重构版本之间的能耗不相同。

RQ1 从两个方面研究代码重构的能耗影响：1) 影响，即代码重构如何影响 Android 应用的能耗；2) 一致性，即在 Android 应用中观察到的代码异味重构效果是否与相关工作中讨论的其他基于 Java 的应用中观察到的效果相似。

RQ2：代码重构是否对 Android 应用的执行时间有影响？

H20：如果应用了代码重构，任何应用版本的执行时间均无显著影响。

H21：如果应用了代码重构，所有或任意一个应用版本的执行时间均存在显著影响。

RQ2 研究代码重构对应用执行时间的影响，即：性能与能效之间存在何种关联？

### B. 代码异味

在我们的研究中，我们聚焦于 Java 应用中一些常见的代码异味，并研究它们在 Android 应用中的能耗影响。所选异味包括「长方法」、「特性依恋」、「类型检查」、「重复代码」和「上帝类」。这些异味此前已在一些研究中被探讨过其能耗影响（如本文第 2 节所述），但这些研究的结果受限于分析这些代码异味时所使用的应用类型和数量，因此值得进一步研究。

#### a) 长方法

「长方法」代码异味是 Android 应用中最常见的异味之一。根据 Fowler [3] 的定义，这种异味指的是某个方法随时间推移变得过长，可能影响应用的可维护性。不熟悉代码的人可能很难读懂这样的方法。Fowler 给出了几种消除这种异味的重构技术。我们使用「提取方法」，把长方法拆成若干小方法，再从原方法内部调用它们。

#### b) 特性依恋

如果一个类中的方法大量调用另一个类的取值方法（get），这个类就像是看中了另一个类的特性。这种「特性依恋」意味着可以考虑把方法移到另一个类中 [3]。在本文中，我们针对这种代码异味应用了「移动方法」重构。

#### c) 类型检查

当类中表示状态的属性被检查不同的值，并根据其值执行 switch 或 if-else 语句的分支时，就会出现「类型检查」代码异味。这个状态属性被称为类型字段。「类型检查」这个术语由 JDeodorant 的创建者用于描述这种情况 [3], [25]。在本文中，我们使用了「用状态/策略模式替换类型代码」重构。这种重构会产生新的方法和子类，使其成为我们调查的候选对象。

#### d) 重复代码

当相同的代码在应用内部多处使用时，就会出现「重复代码」代码异味。这可能是故意的，也可能是由于代码复制，或者是其他重构的结果。可以通过将不同的代码克隆结构合并为一个来重构 [3]。

#### e) 上帝类

当随着时间的推移，项目中同一个类被添加了过多功能，使其承担了应用架构的很大一部分责任时，就会出现「上帝类」代码异味。这种代码异味通过将大类拆分为多个功能单一的小类来消除 [3]。

### C. 代码异味检测工具与重构

我们根据 Mens 等人 [26] 提出的优秀重构工具应支持的活动列表，选择了代码异味检测与重构工具。Verloop [27] 比较了四种代码异味检测工具（JDeodorant、UCDectctor、Checkstyle 和 PMD）的质量。Fontana 等人 [28] 比较了 Eclipse、Intellij IDEA、JDeodorant 和 RefactorIT 的性能。Tsantalis 等人 [29] 解释了 JDeodorant 如何覆盖所有重构活动。Paiva 等人 [30] 比较了四种工具（inFusion、JDeodorant、PMD 和 JSpIRIT），以评估其准确性和一致性。基于这些研究，我们选择使用 JDeodorant 进行代码异味检测。JDeodorant 遵循 Mens 等人所述的所有重构活动。根据上述研究，JDeodorant 在检测「长方法」、「特性依恋」、「上帝类」、「重复代码」和「类型检查」方面非常有效。在应用 JDeodorant 建议的每个重构之前，我们都进行了人工评估，确保重构不会改变应用的外部行为。

### D. 选定的应用

我们从 F-Droid 开源原生 Android 应用中筛选并下载了那些已有两年以上历史、下载量超过 1 万次、并且在 Google Play 商店中至少获得「4」分评级的应用。选定的应用来自「工具」和「益智」类别。代码异味的检测和重构候选的生成是使用 Eclipse IDE 中的 JDeodorant 完成的。表 I 总结了每个选定应用的特征。第一行（年份）显示项目的年龄（截至 2019 年 2 月），例如，「Calculator」应用的年限是 6 年 8 个月。第二行（LOC）显示源代码行数，并给出了项目规模的估计。第三行（贡献者）显示参与项目的开发者数量。第四行（提交次数）显示项目贡献者对项目进行的提交次数。第五行（下载量）显示选定应用被用户从 Google Play 商店下载的次数。最后一行（评分）显示 Google Play 商店用户对应用给出的平均评分。

**表 I　所选 Android 应用的特征**

|  | Calculator [31] | Todo-List [32] | Openflood [33] |
| --- | --- | --- | --- |
| 年限 | 6.8 | 3 | 3.1 |
| 贡献者 | 18 | 7 | 7 |
| LOC | 7758 | 6145 | 1236 |
| 提交次数 | 1142 | 258 | 138 |
| 下载量 | 1,000,000+ | 1000+ | 10,000+ |
| 评分 | 4.5 | 4 | 4.6 |

### E. 测试工具

我们使用了 Espresso，因为它内置于 Android Studio 中，并且根据最近的一项研究 [34]，它非常快速可靠，在测试原生 Android 应用方面优于其他工具。由于我们不打算导航到被测应用之外，Espresso 是一个不错的选择，因为它支持白盒测试，并且可以轻松创建 UI 测试。使用 Espresso 创建的测试脚本无需时间延迟即可正常运行。因此，使用 Espresso 执行应用时引入的开销较低。

我们使用测试脚本进行能耗测量，同时也用于验证重构后应用代码的正确性。测试脚本中包含的测试用例¹可能看起来很简单，但它们仅用于确保包含代码异味的代码确实被执行。为了验证测试脚本触发了包含代码异味的代码以及相应重构后代码的执行，我们检查了执行轨迹。Android 调试类 [35] 定义的方法被用来激活执行轨迹的生成。

¹ https://bitbucket.org/hinaanwar2003/calculator/wiki/Test%20Cases   
https://bitbucket.org/hinaanwar2003/todolist/wiki/Test%20Cases   
https://bitbucket.org/hinaanwar2003/open_flood_src/wiki/Test%20Cases

### F. 能耗测量

我们使用 Monsoon 功率监测仪测量能耗，以 5 kHz 的速率记录功率测量值。两次读数之间的时间为 0.0002 秒。在本实验中，能耗对应于移动设备在一段时间内使用的总能量。能量以焦耳为单位，即功率（瓦特）乘以测量时长（秒）。我们按 E = 功率 × (0.0002) 计算每次读数对应的能量，再将这些能量相加，得到总能耗。

实验开始前，我们记录移动设备空闲时的能耗作为基线。实验时，从实际读数中减去基线，分离出被测应用消耗的能量。实验期间，屏幕亮度调至最低，手机上只运行必要的 Android 服务。

我们把测量期间记录的 adb 日志时间戳与能耗读数 CSV 文件对齐，标出每次运行的起止时间。考虑到移动设备自身的波动，每个应用版本运行 10 次。执行 UI 测试时，我们用 Monsoon 功率监测仪测量每个版本的能耗。

### G. 测试环境

测试环境包括一台 HP Elite Book 笔记本电脑、Monsoon 功率监测仪和一部 LG Spirit Y70 手机，该手机运行 Android 5.0.1 操作系统，配备 1 GB RAM 和 2100 mAh 电池。测试由 HP Elite Book 通过一个脚本控制，该脚本自动化了流程，并将每个应用版本运行 10 次。这节省了人工操作，并确保实验期间不会因人为错误而产生问题。手机通过 USB 线缆经由 Monsoon 功率监测仪连接到主机电脑，一旦能耗读数开始，Monsoon 功率监测仪会禁用 USB 手机充电。手机的电池端子被连接到 Monsoon 功率监测仪的主通道。我们按照功率监测仪的使用手册 [36] 连接移动设备。

![Algorithm](images/a45-001.png)

**所有应用每次读数都执行的步骤**

```text
1.  使用 Python 脚本设置功率监测仪。
2.  使用 adb 在手机上安装应用。
3.  使用 adb 清除手机上的 logcat 和之前的日志文件。
4.  从 PC 端使用 Python 脚本开始记录功率监测仪读数。
5.  在手机上启动批处理文件，执行以下操作：
    a. 运行应用。
    b. 开始记录 adb 日志。
    c. 执行测试场景。
    d. 停止记录 adb 日志并将结果传输到文本文件。
    e. 停止应用。
6.  使用 Python 脚本停止记录能耗读数。
7.  将能耗读数传输到 CSV 文件。
8.  使用 adb 从手机拉取日志文件。
9.  使用 adb 卸载应用。
```

### H. 实验设置与执行

在本节中，我们描述了测量 Android 应用代码异味重构能耗的实验设置。由于 Android Studio 项目无法像 Java 项目那样直接在 Eclipse 中打开，因此首先使用 Android Studio 中的 Eclipse 插件修改应用，生成一个有助于 Eclipse IDE 打开 Gradle 项目并识别 Java 文件的文件结构。作者手动解决了用 Eclipse IDE 打开项目时构建路径上的依赖问题。这一步是必要的，因为 JDeodorant 作为 Eclipse IDE 的插件提供，且仅适用于 Java 项目。我们采用两种重构方式，一种只处理一类代码异味，另一种按不同顺序逐类处理全部异味。对于单一代码异味类型，我们首先使用 JDeodorant 检测异味，然后应用 JDeodorant 建议的候选重构。对于每个建议的重构，执行测试脚本以确保该重构可以在不改变应用功能的前提下应用。如果测试脚本对某个建议的重构执行失败，则忽略该重构。我们对单一代码异味类型应用重构，并生成重构后应用的新版本。为了评估重构顺序是否产生影响，我们还生成了所有代码异味类型按类型分组、以各种排列顺序进行重构的版本。由于五种代码异味类型的所有可能排列总数为 120，我们使用 Fisher-Yates 洗牌算法 [37] 随机抽取了部分排列。按不同顺序重构时，我们忽略了处理上一类异味后新发现的候选重构。对于大多数代码异味类型，可以应用更多的重构，但我们仅应用并报告了测试脚本成功执行的那些重构。

表 II、III 和 IV 显示了每个应用所应用的代码异味重构数量。表中代码异味的名称缩写如下：LM（长方法）、FE（特性依恋）、TC（类型检查）、DC（重复代码）和 GC（上帝类）。第一列「重构」中的「单类重构」表示只重构一种代码异味。其余行表示按不同顺序依次重构各类代码异味。

对于统计分析，在进行方差分析（ANOVA）以检验与 RQ1 和 RQ2 相关的假设之前，先检查了能耗数据的正态性和方差齐性。在我们的分析中，α 设为 0.05。我们使用 Cliff's delta [38] 计算效应量。

**表 II　Calculator 的重构次数**

| 重构 | LM | FE | TC | DC | GC |
| --- | --- | --- | --- | --- | --- |
| 单类重构 | 41 | 1 | 3 | 3 | 6 |
| LM-TC-GC-FE-DC | 41 | 1 | 2 | 2 | 5 |
| FE-LM-TC-DC-GC | 41 | 1 | 2 | 2 | 5 |
| TC-GC-LM-FE-DC | 39 | 1 | 3 | 2 | 5 |
| GC-LM-DC-TC-FE | 41 | 1 | 2 | 2 | 6 |
| FE-DC-TC-GC-LM | 40 | 1 | 3 | 3 | 5 |
| TC-LM-DC-FE-GC | 39 | 1 | 3 | 2 | 5 |
| LM-DC-TC-GC-FE | 41 | 1 | 2 | 2 | 5 |
| LM-TC-DC-FE-GC | 41 | 1 | 2 | 2 | 5 |
| DC-TC-FE-LM-GC | 40 | 1 | 3 | 3 | 5 |

**表 III　Todo-List 的重构次数**

| 重构 | LM | FE | TC | DC | GC |
| --- | --- | --- | --- | --- | --- |
| 单类重构 | 45 | 3 | 3 | 4 | 11 |
| LM-TC-GC-FE-DC | 45 | 1 | 3 | 2 | 6 |
| FE-LM-TC-DC-GC | 44 | 3 | 3 | 2 | 6 |
| TC-GC-LM-FE-DC | 41 | 1 | 3 | 2 | 11 |
| GC-LM-DC-TC-FE | 43 | 1 | 3 | 2 | 11 |
| FE-DC-TC-GC-LM | 36 | 3 | 3 | 4 | 11 |
| TC-LM-DC-FE-GC | 45 | 1 | 3 | 2 | 6 |
| LM-DC-TC-GC-FE | 45 | 1 | 3 | 2 | 6 |
| LM-TC-DC-FE-GC | 45 | 1 | 3 | 2 | 6 |
| DC-TC-FE-LM-GC | 40 | 3 | 3 | 4 | 6 |

**表 IV　Openflood 的重构次数**

| 重构 | LM | FE | TC | DC | GC |
| --- | --- | --- | --- | --- | --- |
| 单类重构 | 7 | 1 | 0 | 0 | 1 |
| LM-GC-FE | 7 | 0 | 0 | 0 | 1 |
| FE-LM-GC | 7 | 1 | 0 | 0 | 1 |
| GC-LM-FE | 6 | 0 | 0 | 0 | 1 |
| FE-GC-LM | 6 | 1 | 0 | 0 | 1 |
| LM-FE-GC | 7 | 1 | 0 | 0 | 1 |
| GC-FE-LM | 6 | 0 | 0 | 0 | 1 |

## IV. 结果与评估

本节展示关于代码重构对 Android 应用能耗及执行时间影响的研究结果。

**RQ1：代码重构是否对 Android 应用的能耗产生影响？**

方差分析（ANOVA）表明，在三个应用中，有两个应用的代码异味重构对能耗影响显著。

原假设 H10（即原始版本与所有可能重构版本之间的能耗相同）在「Calculator」和「Todo-List」应用中被拒绝。表 V 列出了每个应用的计算 p 值和 F 值。对于「Calculator」和「Todo-List」应用，p 值小于 α=0.05，对应的 F 值较大，表明应用代码异味重构后能耗变化显著。对于「Openflood」应用，备择假设 H11 被拒绝，因为方差分析未检测到能耗的显著差异，即 p 值不小于 α，且 F 值非常接近 1.0。

**表 V　三个应用的方差分析结果**

| 应用 | p 值 | F 值 |
| --- | --- | --- |
| Calculator | 0.00005343 | 7.3503 |
| Todo-List | 0.0009859 | 4.3473 |
| Openflood | 0.4351 | 0.9666 |

图 1 至图 3 展示了每个应用的处理方式与能耗（焦耳）的箱线图。横轴为处理方式，纵轴为能耗。处理方式指所应用的代码异味重构类型（or=原始版本，LM=长方法，FE=特性依恋，TC=类型检查，GC=上帝类，DC=重复代码，ALL=按不同顺序重构各类代码异味所得全部版本的平均值）。从图 1 至图 3 可以看出，对于所有应用的代码异味重构排列，能耗没有显著差异。对于单个代码异味重构，三个应用中有两个应用的能耗存在显著差异，但效果方向在各处理方式间并不一致。只有 TC、DC、FE 和 LM 在两个应用中持续节省能耗，但效果强度并不均匀（更多细节见讨论部分）。

![Figure 1](images/a45-002.png)

图 1　Calculator 应用在各处理方式下的能耗（焦耳）

> 编者补译。Calculator 应用能耗。横轴为处理方式（or、LM、FE、TC、GC、DC、ALL），纵轴为能耗，单位焦耳，标示刻度为 65, 70, 75。原始版本、TC、DC 有单独标出的圆点。

![Figure 2](images/a45-003.png)

图 2　Todo-List 应用在各处理方式下的能耗（焦耳）

> 编者补译。TodoList 应用能耗。横轴为处理方式（or、LM、FE、TC、GC、DC、ALL），纵轴为能耗，单位焦耳，标示刻度为 30, 32, 34, 36。LM 和 DC 有单独标出的圆点。

![Figure 3](images/a45-004.png)

图 3　Openflood 应用在各处理方式下的能耗（焦耳）

> 编者补译。Openflood 应用能耗。横轴为处理方式（or、LM、FE、TC、GC、DC、ALL），纵轴为能耗，单位焦耳，标示刻度为 28, 30, 32, 34。TC、DC 位置为空，ALL 有单独标出的圆点。

**RQ2：代码重构是否对 Android 应用的执行时间产生影响？**

基于我们的测量，未发现代码重构对所选 Android 应用的执行时间有显著影响。「Calculator」、「Todo-List」和「Openflood」应用的 p 值分别为 0.2584、0.113 和 0.384，均大于 α 值 0.05。因此，原假设 H20（即原始版本与所有可能重构版本之间的执行时间相同）无法被拒绝。

## V. 讨论

从 RQ1 的相关结果可以看出，在三个 Android 应用中，有两个应用的代码异味重构对能耗产生了显著影响。下面，我们将更详细地探讨不同的代码异味重构配置如何影响每个被分析应用的能耗。

**表 VI　能耗结果概览**

| 应用（焦耳） | 处理 | Or | LM | FE | TC | GC | DC | ALL |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Calculator | 中位数 | 71.9 | 69.1 | 67.1 | 64.3 | 72.6 | 64.1 | 71.6 |
|  | SD | 2.6 | 3.6 | 4.4 | 1.7 | 1.8 | 2.8 | 3.4 |
|  | % | - | -3.8 | -6.6 | -10.5 | +1.0 | -10.8 | -1.3 |
|  | ES | - | L | L | L | N | L | S |
| Todo-List | 中位数 | 32.7 | 31.5 | 30.8 | 31.0 | 31.3 | 31.0 | 31.8 |
|  | SD | 2.3 | 1.4 | 0.5 | 0.7 | 0.7 | 2.0 | 1.0 |
|  | % | - | -3.6 | -5.9 | -5.2 | -4.4 | -5.1 | -2.6 |
|  | ES | - | M | L | L | L | L | M |
| Openflood | 中位数 | 29.1 | 29.5 | 29.4 | N/A | 29.1 | N/A | 29.5 |
|  | SD | 0.6 | 0.5 | 0.5 | - | 0.4 | - | 0.4 |
|  | % | - | +1.5 | +1.1 | N/A | -0.02 | N/A | +1.3 |
|  | ES | - | S | S | N/A | N | N/A | S |

SD 为标准差，% 为百分比变化，ES 为效应量。L 为大，M 为中等，S 为小，N 为可忽略。

表 VI 详细列出了每个应用在每次处理后的中位数、标准差、百分比变化和效应量（我们使用了与图 1 至图 3 相同的缩写）。我们看到，对于「Calculator」应用，在重构「重复代码」（10.8%）和「类型检查」（10.5%）的两个版本中，能耗降低幅度最大。Verdecchia 等人 [14] 报告称，在应用了「长方法」和「特性依恋」代码异味重构的版本中，能耗降低最大。在我们的实验中，与「长方法」代码异味重构相比，「类型检查」和「重复代码」这两种代码异味所应用的重构次数较少，但记录到的能耗降低效应量却更大。通过运行测试脚本，我们确保所有重构后的代码至少被执行了一次。对于「长方法」，某些方法被调用的频率高于其他方法，因此更高的方法调用频率和参数传递可能导致中等程度的能耗降低。对于「Openflood」应用，我们观察到「长方法」代码异味重构增加了能耗。能耗变化虽存在，但效应量过小，不足以被视为显著。Verdecchia 等人 [14] 也报告称，在三个项目中的两个项目中应用「长方法」代码重构后，能耗有所增加。他们同样指出，这些项目中的效应量过小，不足以被视为显著。这两个项目中「长方法」代码异味的重构次数也较少。然而，在一个项目中，「长方法」代码重构显著降低了能耗，其应用的重构次数也相当高。我们在结果中观察到了相同的趋势。

**发现 1：** 仅重构单一类型的代码异味对所选应用能耗的影响并不一致。然而，在三个所选应用中的两个应用中，当效应量为中等或较大时，重构导致了能耗降低。

表 VII 展示了所有代码异味类型重构按排列组合应用时的中位数、标准差、百分比变化和效应量。我们仅分析了「Calculator」和「Todo-List」应用，因为「Openflood」应用的能耗变化不显著。在「Calculator」应用中，排列组合「LM-TC-DC-FE-GC」导致能耗最大增加 7.25%，而排列组合「DC-TC-FE-LM-GC」则使能耗最大降低 9.3%。在「Todo-List」应用中，没有任何排列组合导致能耗显著增加。然而，能耗的最大降幅出现在排列顺序「FE-DC-TC-GC-LM」中（最高达 7%）。

**表 VII　按不同次序重构各类代码异味的能耗结果**

| 重构 | Calculator Med | Calculator SD | Calculator % | Calculator ES | Todo-List Med | Todo-List SD | Todo-List % | Todo-List ES |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 原始版本（基线） | 71.9 | 2.6 | - | - | 32.7 | 2.0 | - | - |
| LM-TC-GC-FE-DC | 74.8 | 6.3 | +4.0 | N | 31.3 | 0.9 | -4.3 | L |
| FE-LM-TC-DC-GC | 66.8 | 2.8 | -7.0 | L | 31.4 | 0.8 | -3.9 | M |
| TC-GC-LM-FE-DC | 66.8 | 6.9 | -7.1 | S | 31.3 | 0.9 | -4.1 | L |
| GC-LM-DC-TC-FE | 75.8 | 6.9 | +5.4 | S | 32.3 | 2.3 | -1.1 | N |
| FE-DC-TC-GC-LM | 76.6 | 6.5 | +6.9 | L | 30.4 | 0.5 | -7.0 | L |
| TC-LM-DC-FE-GC | 70.9 | 2.5 | -1.3 | S | 33.8 | 0.7 | +3.4 | N |
| LM-DC-TC-GC-FE | 69.4 | 4.8 | -3.4 | S | 32.2 | 1.5 | -1.3 | N |
| LM-TC-DC-FE-GC | 77.1 | 4.8 | +7.2 | L | 30.9 | 0.5 | -5.3 | L |
| DC-TC-FE-LM-GC | 65.1 | 9.6 | -9.3 | L | 31.9 | 1.2 | -2.4 | S |

Med 为中位数，SD 为标准差，% 为百分比变化，ES 为效应量。L 为大，M 为中等，S 为小，N 为可忽略。

为了探究不同排列之间能耗差异背后的可能原因，我们额外使用 Eclipse IDE 中的 Metrics 插件计算了「Calculator」和「Todo-List」应用的一些 C&K 度量 [39]，即代码行数（LOC）、方法数（NM）、类数（NC）、圈复杂度（CC）和对象间耦合度（CBO）。我们观察到，与应用的原始版本相比，在「Calculator」和「Todo-List」应用中，按不同顺序重构全部异味类型所得的各个版本，其 LOC、NM、NC 和 CBO 度量值均有所增加。然而，所有这些版本的 CC 都降低了。不同版本和应用之间的代码度量值存在差异，这表明内部设计以及执行过程中的资源使用情况发生了变化，从而导致能耗发生变化。在我们的实验中，我们还观察到，某些排列（如「LM-TC-DC-FE-GC」和「FE-DC-TC-GC-LM」）对两个应用的能耗影响不同（见表 VII）。如果操作不当，针对不同代码异味的重构可能相互抵消好处。为了弄清重构顺序与能耗间有无明确规律，还需要在更多 Android 应用上试验更多排列。

**发现 2：** 在所选 Android 应用中，从各种重构顺序整体来看，能耗变化较小。然而，应谨慎使用特定的代码异味重构排列组合，因为其能耗影响可能因所选 Android 应用的不同而有很大差异。

从与 RQ2 相关的结果来看，我们发现代码异味重构对执行时间没有显著影响。在我们的实验中，既未观察到因代码异味重构导致所选 Android 应用执行时间显著增加，也未观察到显著减少。这与 Verdecchia 等人 [14] 报告的结果相矛盾。他们报告称，观察到的能耗降低是由于性能相关的改进。因此，需要更多的实验证据来确认执行时间与能耗之间存在权衡的假设。

**发现 3：** Android 应用能耗的显著降低并不一定与执行时间的显著减少或增加相关。

我们在第 III.D 节介绍了这些 Android 应用的特征，「Todo-List」和「Openflood」两个应用的年限大致相同，但重构的代码异味数量存在显著差异。此外，两个项目的贡献者数量也相等。这表明，对于年龄相同且贡献者数量相同的 Android 应用，检测到代码异味的概率可能取决于项目规模，也可能与贡献者的经验和知识有关。「Todo-list」应用的规模远大于「Openflood」应用，且其提交次数也远高于「Openflood」应用。不过值得注意的是，「Openflood」应用的代码在编写时就考虑了可维护性。

发现 4：只有当存在大量可重构的代码时，我们才能预期看到对能耗的影响。在 Android 应用中检测到代码异味的概率似乎取决于应用规模、应用年龄、贡献者的经验以及贡献者数量等因素。

「Calculator」应用在上述所有属性（即规模、年龄、提交次数和贡献者数量）上都大于其他两个应用。这或许可以解释，无论是仅重构单一代码异味类型，还是同时重构全部五种代码异味类型，重构对能耗的影响都可能变得非常大。然而，目前仍不清楚为何某些代码异味类型组合的重构会使能耗增加高达 7.2%，而只重构一类异味通常会降低能耗。唯一的例外是「上帝类」，能耗小幅增加了 1%。

## VI. 有效性威胁

在本节中，我们讨论实验可能存在的有效性威胁。实验所选的应用来自 F-Droid，但为了确保它们能代表真实世界的 Android 应用，我们核对了这些应用是否也在 Google Play 商店上架，并且下载量超过 1 万次、最低评分为 4 星。

我们使用 JDeodorant 来检测代码异味并生成候选重构方案。该工具的准确性可能会影响结果的准确性。我们选择 JDeodorant 是因为它符合 Mens 等人 [26] 提出的良好检测与重构工具应遵循的活动清单。此前已有多项研究用 JDeodorant 检测代码异味。基于这两个原因，我们认为其产生的结果是可靠的。然而，如果使用其他代码异味检测工具重复本研究，我们无法保证会产生相同的候选代码异味重构方案。

功耗测量使用 Monsoon 功率监测仪进行，记录速率为 5 kHz。此规格已在先前研究中使用，因此采样频率足以产生精确的读数。功耗测量针对应用以及 Android 操作系统相关活动进行。我们尝试通过使用 adb 日志并将时间戳与能量轨迹匹配来过滤掉任何不需要的读数，从而最小化这一威胁。我们对每个版本进行了 10 次测试，并取平均值，以进一步减少读数的波动。然而，为应用记录日志本身会引入开销，这本身也会消耗能量。但由于该开销在应用的不同版本之间是恒定的，因此可以忽略不计。

需要指出的是，为了复现本实验的结果，应使用相同的手机型号、Android 操作系统版本、测量工具以及应用版本。原因是不同手机型号和不同 Android 操作系统版本可能使用不同的能耗水平。更改应用版本可能导致测试失败。

我们仅分析了三个应用，因此结果可能不具有普适性。未来工作中，增加研究规模（即纳入更多应用）是可取的。增加实验中的应用数量也会使需要测试的应用版本数量呈指数级增长。由于编写测试场景、在应用每个候选重构前进行检查以及将 Android 项目映射到 Eclipse Java 项目是一个耗时且缓慢的手工过程，因此我们将本实验限制在三个应用上。尽管如此，我们确实考虑了来自 Google Play 商店两个不同应用类别的应用。

## VII. 结论与未来工作

先前的研究表明，开发者关心代码异味和重构。然而，讨论代码异味重构对能耗影响的研究并不多。

本文所呈现的研究通过调查原生 Android 开源应用中重构五种代码异味类型（首先按类型单独重构，然后组合重构）对能耗的影响，扩展了先前的研究。我们还研究了代码异味重构对原生 Android 开源应用执行时间的影响。结果表明，重构「重复代码」和「类型检查」这两种代码异味时，能耗最大降幅分别达到 10.8% 和 10.5%。特定组合的代码异味重构应谨慎使用，因为其能耗影响在不同 Android 应用之间可能存在显著差异。我们观察到所选 Android 应用的执行时间既没有显著增加也没有显著减少，这表明代码异味重构带来的能耗降低与执行时间变化之间没有直接关系。在 Android 应用中检测到代码异味的概率似乎取决于应用的大小、应用的年限、贡献者的经验以及贡献者数量等因素。

总的来说，我们认为只重构一类代码异味时，可以期待能耗有中等到较大幅度的下降。我们只在少数情况下观察到单类重构使能耗略有增加。在分析的三个应用中，这种情况出现在规模最小、看起来代码质量最好的应用中。为了判断这一结果和其他结果能否推广，我们计划在更大的一批应用上开展类似研究。

## 致谢

本研究获得爱沙尼亚研究委员会机构研究资助 IUT20- 55 和爱沙尼亚 ICT 研究卓越中心（EXCITE）的支持。

## 参考文献

[1] Gartner, “Gartner Says Worldwide End-User Device Spending Set to Increase 7 Percent in 2018; Global Device Shipments Are Forecast to Return to Growth,” Gartner, Press Releases, 2018. [Online]. Available: https://www.gartner.com/en/newsroom/press-releases/2018-04-05-gartner-says-worldwide-end-user-device-spending-set-to-increase-7-percent-in-2018-global-device-shipments-are-forecast-to-return-to-growth. [Accessed: 10-Feb-2019].

[2] M. Berners-Lee, “What’s the carbon footprint of ... using a mobile phone? | Environment | The Guardian,” 2010. [Online]. Available: https://www.theguardian.com/environment/green-living-blog/2010/jun/09/carbon-footprint-mobile-phone. [Accessed: 10-Feb-2019].

[3] M. Fowler, K. Beck, J. Brant, W. Opdyke, and D. Roberts, Refactoring: Improving the Design of Existing Code. Reading, MA: Addison-Wesley, 1999.

[4] Gartner, “Gartner Says Huawei Secured No. 2 Worldwide Smartphone Vendor Spot, Surpassing Apple in Second Quarter 2018,” Gartner, Press Release, 2018. [Online]. Available: https://www.gartner.com/en/newsroom/press-releases/2018-08-28-gartner-says-huawei-secured-no-2-worldwide-smartphone-vendor-spot-surpassing-apple-in-second-quarter. [Accessed: 10-Feb-2019].

[5] J. P. dos Reis, F. Brito e Abreu, and G. de F. Carneiro, “Code Smells Incidence: Does It Depend on the Application Domain?,” in 2016 10th International Conference on the Quality of Information and Communications Technology (QUATIC), 2016, pp. 172–177.

[6] A. Yamashita and S. Counsell, “Code smells as system-level indicators of maintainability: An empirical study,” J. Syst. Softw., vol. 86, no. 10, pp. 2639–2653, Oct. 2013.

[7] S. Olbrich, D. S. Cruzes, V. Basili, and N. Zazworka, “The evolution and impact of code smells: A case study of two open source systems,” in 2009 3rd International Symposium on Empirical Software Engineering and Measurement, 2009, pp. 390–400.

[8] M. Gottschalk, J. Jelschen, and A. Winter, “Saving Energy on Mobile Devices by Refactoring,” in 28th EnviroInfo 2014 Conference, 2014.

[9] A. Rodriguez, M. Longo, and A. Zunino, “Using bad smell-driven code refactorings in mobile applications to reduce battery usage,” in Modern Software Engineering Methodologies for Mobile and Cloud Environments, 2016.

[10] R. Pérez-Castillo and M. Piattini, “Analyzing the Harmful Effect of God Class Refactoring on Power Consumption,” IEEE Softw., vol. 31, no. 3, pp. 48–54, May 2014.

[11] A. Vetrò, L. Ardito, G. Procaccianti, and M. Morisio, “Definition, implementation and validation of energy code smells: an exploratory study on an embedded system,” 2013.

[12] G. H. Pinto and F. Kamei, “What programmers say about refactoring tools?,” in Proceedings of the 2013 ACM workshop on Workshop on refactoring tools - WRT ’13, 2013, pp. 33–36.

[13] A. Yamashita and L. Moonen, “Do developers care about code smells? An exploratory survey,” in 2013 20th Working Conference on Reverse Engineering (WCRE), 2013, pp. 242–251.

[14] R. Verdecchia, R. Aparicio Saez, G. Procaccianti, and P. Lago, “Empirical Evaluation of the Energy Impact of Refactoring Code Smells,” in 5th International Conference on Information and Communication Technology for Sustainability, 2018, pp. 365–383.

[15] C. Sahin, L. Pollock, and J. Clause, “How do code refactorings affect energy usage?,” Proc. 8th ACM/IEEE Int. Symp. Empir. Softw. Eng. Meas. - ESEM ’14, pp. 1–10, 2014.

[16] R. Morales, R. Saborido, F. Khomh, F. Chicano, and G. Antoniol, “EARMO: An Energy-Aware Refactoring Approach for Mobile Apps,” IEEE Transactions on Software Engineering, pp. 1–1, 2017.

[17] J. Reimann and M. Brylski, “A Tool-Supported Quality Smell Catalogue For Android Developers,” in Workshop Modellbasierte und modellgetriebene Softwaremodernisierung (MMSM 2014), 2014.

[18] M. Tufano et al., “When and why your code starts to smell bad,” Proc. 37th Int. Conf. Softw. Eng. - Vol. 1, p. 75, 2015.

[19] M. Delchev and M. F. Harun, “Investigation of Code Smells in Different Software Domains,” in SWC Seminar Full-scale Software Engineering, 2015.

[20] A. Carette, M. A. A. Younes, G. Hecht, N. Moha, and R. Rouvoy, “Investigating the energy impact of Android smells,” in 2017 IEEE 24th International Conference on Software Analysis, Evolution and Reengineering (SANER), 2017, pp. 115–126.

[21] D. Di Nucci, F. Palomba, A. Prota, A. Panichella, A. Zaidman, and A. De Lucia, “PETrA: A Software-Based Tool for Estimating the Energy Profile of Android Applications,” in 2017 IEEE/ACM 39th International Conference on Software Engineering Companion (ICSE-C), 2017, pp. 3–6.

[22] D. Di Nucci, F. Palomba, A. Prota, A. Panichella, A. Zaidman, and A. De Lucia, “Software-based energy profiling of Android apps: Simple, efficient and reliable?,” in 2017 IEEE 24th International Conference on Software Analysis, Evolution and Reengineering (SANER), 2017, pp. 103–114.

[23] N. Swanner, “Users Spend More Money in Apps as Mobile Web Use Declines,” 2018. [Online]. Available: https://insights.dice.com/2018/04/02/user-spend-apps-vs-mobile-web/. [Accessed: 27-Mar-2019].

[24] A. Dogtiev, “Mobile App Developer Statistics Roundup,” 2016. [Online]. Available: http://www.businessofapps.com/news/mobile-app-developer-statistics-roundup/. [Accessed: 27-Mar-2019].

[25] N. Tsantalis, T. Chaikalis, and A. Chatzigeorgiou, “JDeodorant: Identification and Removal of Type-Checking Bad Smells,” in 2008 12th European Conference on Software Maintenance and Reengineering, 2008, pp. 329–331.

[26] T. Mens and T. Tourwé, “A Survey of Software Refactoring,” IEEE Trans. Softw. Eng., 2004.

[27] D. Verloop, “Code Smells in the Mobile Applications Domain,” Delft University of Technology, 2013.

[28] F. A. Fontana, M. Mangiacavalli, D. Pochiero, and M. Zanoni, “On experimenting refactoring tools to remove code smells,” in Scientific Workshop Proceedings of the XP2015 on - XP ’15 workshops, 2015, pp. 1–8.

[29] N. Tsantalis, T. Chaikalis, and A. Chatzigeorgiou, “Ten Years of JDeodorant: Lessons Learned from the Hunt for Smells,” in IEEE 25th International Conference on Software Analysis, Evolution and Reengineering (SANER), 2018.

[30] T. Paiva, A. Damasceno, E. Figueiredo, and C. Sant’Anna, “On the evaluation of code smells and detection tools,” J. Softw. Eng. Res. Dev., vol. 5, no. 1, p. 7, Dec. 2017.

[31] “F-Droid : Calculator.” [Online]. Available: https://f-droid.org/en/packages/com.xlythe.calculator.material/. [Accessed: 11-Nov-2018].

[32] “F-Droid: To-Do List.” [Online]. Available: https://f-droid.org/packages/org.secuso.privacyfriendlytodolist/. [Accessed: 11-Nov-2018].

[33] “F-Droid : Open Flood.” [Online]. Available: https://f-droid.org/en/packages/com.gunshippenguin.openflood/. [Accessed: 11-Nov-2018].

[34] T. Lämsä, “Comparison of GUI testing tools for Android applications,” University of Oulu, 2017.

[35] “Generate trace logs by instrumenting your app | Android Developers.” [Online]. Available: https://developer.android.com/studio/profile/generate-trace-logs. [Accessed: 06-Jun-2018].

[36] “Mobile Device Power Monitor Manual,” 17AD. [Online]. Available: www.msoon.com. [Accessed: 04-Jun-2018].

[37] R. A. S. 1890-1962 Fisher and F. Yates, “Statistical tables for biological, agricultural and medical research, edited by R.A. Fisher and F. Yates. 6th ed.,” 1963.

[38] N. Cliff, “Dominance statistics: Ordinal analyses to answer ordinal questions.,” Psychol. Bull., vol. 114, no. 3, pp. 494–509, 1993.

[39] S. R. Chidamber and C. F. Kemerer, “A metrics suite for object oriented design,” IEEE Trans. Softw. Eng., vol. 20, no. 6, pp. 476–493, Jun. 1994.
