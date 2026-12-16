
[Source page 1]

Noname manuscript No. (will be inserted by the editor)

中等强大:内部软件指标可以在多大程度上预测应用程序 发布时的受欢迎程度?

Md Nahidul Islam Opu · 法蒂玛·伊斯兰·毛里 · 里 克·卡兹曼 · 蔡元芳 · Shaiful Chowdhury

收到:日期/接受:日期

摘要 在移动应用程序首次发布之前预测其受欢迎程度可以为开发人员在竞争 激烈的市场中提供战略优势,但这仍然是一个具有挑战性的问题。本研究探 讨了内部软件指标(可在部署前从源代码测量)可以在多大程度上预测应用 程序在启动时的受欢迎程度(即每年的用户评分和下载量)。为了进行分析 ,我们首先构建了一个经过严格过滤的数据集,其中包含 446 个基于 Java 的 开源 Android 应用程序,这些应用程序可在 F-Droid 和 Google Play 商店上使 用。使用 F-Droid 中的应用程序源代码,我们提取了各种内部指标,包括系统 、类和方法级代码指标、代码气味和应用程序元数据。流行度相关信息,包 括评论和下载计数,是从 Google Play 商店收集的。

我们评估三个特征集的不同回归和分类模型:最小的仅尺寸基线、领域知 情的精选集以及通过不同特征选择算法导出的投票集。我们的结果表明,对 于应用程序评分和下载数量,由于评分分布不均匀以及数据集中下载计数范 围高度分散,回归模型的表现不佳。然而,当问题被重新构建为二元分类任 务(流行与不流行)时,性能显着提高 - 最好的模型(多层感知器)的 F1 分 数为 0.72。

我们的结论是,虽然仅内部代码指标不足以准确预测应用程序的未来受欢 迎程度,但它们确实表现出有意义的相关性

Md Nahidul Islam Opu · Fatima Islam Mouri · Shaiful Chowdhury SQM Research Lab, University of Manitoba, Winnipeg, Canada E-mail: opumni@myumanitoba.ca fimouri.4ws@gmail.com shaiful.chowdhury@umanitoba.ca

Rick Kazman University of Hawaii, Honolulu, USA E-mail: kazman@hawaii.edu

Yuanfang Cai Drexel University, Philadelphia, USA E-mail: yfcai@cs.drexel.edu

a rX

iv

.S E

[Source page 2]

2 Md Nahidul Islam Opu et al.

与它。因此,我们的研究结果对先前的研究提出了挑战,这些研究完全否认 内部指标是软件质量的有效指标。相反,我们的结果与研究一致,表明内部 代码指标在适当的上下文中进行评估时可能很有价值 - 具体来说,我们发现它 们对于分类任务很有用。

关键词 应用评级、应用流行度、代码指标、架构分析、代码异味、特征选择

## 1 简介

智能手机和平板电脑等手持设备的快速发展以及移动操作系统的发展扩大了 移动应用程序开发的范围、复杂性和机会。随着用户群的不断增长,对移动 应用程序的需求也在不断增长,导致供应商数量的增加(Fu et al., 2013)。移 动应用程序开发人员主要依靠 Google Play 和 Apple App Store 等知名平台将其 应用程序分发给最终用户。这些平台提供了一个集中的市场,开发人员可以 在其中销售或分销他们的产品,用户可以比较应用程序、阅读评论和评级并 做出明智的决策——本质上是“一站式商店”(Zhu et al., 2024)。用户通过 提供评论和评级来为市场做出贡献,这些评论和评级反映了他们对基于个人 体验的应用程序的满意度或不满意程度。

在选择应用程序时,用户会考虑多种因素。虽然 ad-free 或 free-to-use 等功 能很有吸引力,但应用程序受欢迎程度最有影响力的指标是其用户评论(例 如评级)和下载数量(Al-hejaili 和 Blustein,2022 年;Liptrot 等人,2024 年 )。这些指标不仅在塑造用户认知方面发挥着关键作用,而且在确定依赖应 用程序销售获取收入的开发人员的商业成功方面也发挥着关键作用。

鉴于开发人员的成功与应用程序的受欢迎程度之间存在密切联系,我们认 为开发人员将从在应用程序发布之前预测应用程序的受欢迎程度的能力中受 益匪浅。这种远见在推出初始版本之前尤其有价值,因为用户通常会根据他 们的第一次体验形成持久的印象(Digirolamo 和 Hintzman,1997;Human 等 ,2013;Miller 等,2004)。此外,较低的早期下载量和用户评分会显着影响 应用商店排名算法(Karagkiozidou 等人,2019),影响应用程序的可见性, 并使以后更难吸引用户——即使应用程序得到了改进。不幸的是,现有的相关 工作在分析和预测应用程序流行度时需要历史数据,这使得这种分析对于应 用程序启动时的流行度预测来说不切实际(Catolino,2018)。

之前的研究(Ali et al., 2017)观察到,Android 用户比 iOS 用户更多地参 与评级应用程序,这使得 Android 应用商店更适合我们的研究。本文利用这些 商店的数据,研究了仅使用开发早期阶段(特别是应用程序启动时)可用的 内部软件指标来预测应用程序受欢迎程度的程度。先前的研究表明,内部指 标可以可靠地估计外部软件质量属性,例如错误倾向、变更倾向和扩展的难 易程度

[Source page 3]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 3

功能。鉴于这些外部因素与应用程序的受欢迎程度密切相关,我们提出以下 问题:can internal software metrics be used to predict key indicators of popularity, such as user ratings and download counts?

虽然应用程序评级和下载次数可以在 Google Play 商店中轻松获得,但衡 量内部软件指标需要访问应用程序的源代码。不幸的是,Play 商店不提供源 代码,因此无法直接从该平台提取这些指标。为了克服这一限制,我们利用 了 F-Droid 存储库1——开源 Android 应用程序的集合。通过将 F-Droid 应用程 序映射到 Play 商店上的对应应用程序,我们能够收集自变量(内部软件指标 )和因变量(评分和下载量),从而使我们能够构建预测机器学习模型。对 于内部指标,我们关注三个粒度级别的流行代码指标:系统级别(例如 DL 分 数)、类级别(例如 C&K 指标)和方法级别(例如 McCabe)。此外,我们 提取了常用的代码味道(例如,过度依赖)来捕获代码和设计质量的各个方 面。由于应用程序的受欢迎程度也可能受到功能数量、应用程序类型和广告 存在等因素的影响,因此我们也将这些属性纳入我们的分析中。

我们的目标是使用两个广泛采用的指标:用户评分和下载计数,研究内部 代码指标在预测应用程序受欢迎程度方面的潜力。因此,我们的研究以以下 两个研究问题为指导。

RQ1:To what extent can internal software metrics predict an app’s user rating? 为了解决这个问题,我们首先应用不同的回归算法根据应用程序的内部软 件指标来预测应用程序的平均用户评分。我们的结果表明,从初始应用程序 版本测量的内部软件指标在预测应用程序的未来评级方面表现非常差。然而 ,为了观察内部指标是否对应用程序受欢迎程度有 any 影响,我们将问题重 新表述为二元分类任务 - 根据预定义的评分阈值将应用程序标记为 Popular 或 Unpopular。在此设置下,结果更有希望,F1 分数为 0.72。这表明应用程序的 内部代码和设计质量是最终应用程序流行的重要因素,但不是唯一的重要因 素。这并不奇怪,因为应用程序的受欢迎程度可能还取决于所提供的功能类 型及其用户界面的美观程度等方面,而这些方面不太可能与任何内部软件指 标相关。

RQ2: To what extent can internal software metrics predict an app’s number of downloads? 采用与 RQ1 类似的方法,我们首先对年度下载次数(即每年的下载次数) 而不是下载总数进行回归分析,因为后者可能会受到应用程序年龄的严重影 响。与我们的用户评级调查结果一致,我们观察到预测每年的确切下载量非 常具有挑战性。然而,当我们将任务重新构建为二元分类问题时(即,根据 预定义的下载次数区分 Popular 和 Unpopular 应用程序),结果更加令人鼓舞 ,F1 分数为 0.69。

1 https://f-droid.org/en/ last accessed: Apr 14, 2025

[Source page 4]

4 Md Nahidul Islam Opu et al.

总之,虽然内部指标本身不足以准确预测应用程序未来的受欢迎程度,但 它们确实提供了有意义的预测见解(因此标题为 moderately mighty)。这一发 现对早期研究(El Emam 等人,2001 年;Gil 和 Lalouche,2017 年)提出了 挑战,这些研究完全否定了此类指标的实用性。根据另一项研究(Chowdhury 等人,2022 年;Landman 等人,2014 年),我们发现在评估内部指标时的 context is king——在一个环境中观察到负面结果(例如,在我们的例子中为回 归)并不排除在其他环境中观察到令人鼓舞的结果(例如,分类)。因此, 我们的结果重申了监控各种代码质量指标的重要性(尽管能力有限)。通过 检测早期预警信号,开发人员可以主动改进他们的应用程序,从而可能节省 时间、资源和声誉。同样,应用程序商店可以利用内部指标来增强排名算法 并更有效地分配支持。

为了实现复制和扩展,我们公开共享我们的数据。2

本文的其余部分结构如下:第 2 节讨论相关工作;第 3 节描述了方法;第 4 节介绍了研究问题的方法、分析和结果。我们在第 5 节讨论了影响、威胁和 未来的工作。最后,我们在第 6 节总结了本文。

## 2 相关工作和动机

在本节中,我们回顾了之前关于 App Store 分析的研究。我们确定了为什么构 建基于内部指标的模型来预测应用程序受欢迎程度仍然是一个开放的研究问 题。然后,我们讨论相关工作,展示代码指标、代码气味和应用程序元数据 在构建此类模型中的潜力。

## 2.1 应用流行度分析

阿里等人。 (Ali et al., 2017)分析了 Play Store 和 App Store 上的应用程序, 发现 Android 用户比 iOS 用户更积极地对应用程序进行评分。他们的研究还表 明,大多数最受欢迎的应用程序都可以在两个平台上使用。在对 App Store 的 单独分析中,Harman 等人。 (Harman 等人,2012)报告称,应用程序的价 格与其评级或受欢迎程度之间没有显着相关性。纳耶比等人。 (Nayebi 等人 ,2018)强调了除了 App Store 评论之外,纳入 Twitter 等外部来源的用户反 馈的价值。伊金等人。 (Ickin 等,2017)观察到,虽然用户在选择安装应用 程序时经常依赖评论,但由于频繁崩溃、侵入性广告以及缺乏持续维护(例 如功能更新)等问题,他们倾向于卸载应用程序。 Khalid 等人也观察到了碰 撞问题和缺乏持续维护的问题。 (Khalid 等人,2015)在分析应用程序评论 中的常见投诉时。

科拉尔等人。 (Corral 和 Fronza,2015)研究了 C&K 指标对移动应用程 序流行度的影响,发现相关性很弱。然而,他们的研究依赖于显示的星级评 级,这是一种不准确的方法,因为评级可能因地区、应用程序而异

2 https://github.com/SQMLab/AppPopularityPrediction

[Source page 5]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 5

版本和设备类型(Google,2024;Apple,2024)。同样,Gezici 等人。 (Ge zici 等人,2019b)报告称,内部代码质量和外部应用程序质量之间没有显着 关联。相比之下,克鲁兹等人。 (Cruz 等人,2019)认为,彻底的测试可以 提高代码质量,进而提高用户评分。正如 Sorbo 等人所观察到的,代码质量和 应用程序流行度之间的关系似乎也依赖于应用程序类别。 (迪索博等人,202 1)。诺伊等人。 (Noei et al., 2017) 发现设备特定的属性(例如内存容量、显 示尺寸、电池寿命)和应用程序特定的特性(例如 UI 复杂性、代码大小)都 会影响 Android 应用程序中用户感知的质量。同样,田等人。 (Tian et al., 20 15)观察到,与低评级应用程序相比,高评级应用程序的规模往往更大,表 现出更高的复杂性,并受益于更广泛的营销工作。有趣的是,库塔尔等人。 (Kuttal 等人,2020)强调了开发者和用户观点之间的脱节:他们发现应用程 序在 GitHub 上的受欢迎程度与其在 App Store 中的评级之间的相关性很弱。

盖齐奇等人。 (Gezici 等人,2019a)表明,可以使用神经情感分析从用 户评论中准确预测用户评分。拉赫曼等人。 (Rahman 等人,2017)发现静态 代码指标可用于构建模型来预测 Android 应用程序中的隐私和安全问题。特别 是,使用基于径向的支持向量机算法,他们实现了 0.83 的精度。然而,这种 高精度是以较低的召回率为代价的。 Alenezi 等人也报道了类似的结果。 (Al enezi 和 Almomani,2018),他们还使用代码指标来预测风险评分。

格拉诺等人。 (Grano et al., 2017) 从反编译的 APK 中提取各种代码度量和 代码气味,以支持软件演化和质量改进的研究。他们的方法包括从 F-Droid 和 Google Play 收集应用程序版本和用户评论,并使用自动化工具评估代码气味 和质量指标。 Catolino (Catolino, 2018) 基于 Grano 等人的数据集。 (Grano 等 人,2017)检查代码质量是否可以用于预测应用程序评级。尽管卡托利诺的 研究目标与我们的一致,但它是一篇简短的(两页)工作,没有太多深入的 分析,并且存在两个重大的方法论问题,影响了其研究结果的可靠性。

– 该研究依赖于 Grano 等人的数据集。 (Grano 等人,2017),从反编译的 APK 中得出代码质量指标。然而,反编译的代码并不等同于原始源代码,因 为编译器在 APK 构建过程中引入了各种优化(You et al., 2021;Zeng et al., 2 019)。因此,关键代码指标(例如代码可读性)在原始版本和反编译版本 之间可能存在显着差异。更令人担忧的是,反编译的代码通常在语法和语义 上都与原始源代码不同(Harrand 等人,2019),从而损害了基于从中导出 的指标的任何分析的有效性。 – 为了评估模型性能,Catolino 采用了 10 倍交 叉验证方法。这种方法在涉及同一实体的多个版本的场景中存在根本缺陷, 对于所使用的数据集来说也是如此。在这种情况下,10 倍交叉验证方法会引 入数据泄漏:某些版本可能最终出现在训练集中,而其他版本可能出现在测 试集中。这种泄漏导致

[Source page 6]

6 Md Nahidul Islam Opu et al.

overestimated model performance.帕斯卡雷拉等人。 (Pascarella et al., 2020) a nd Chowdhury et al. (Chowdhury 等人,2024)详细研究了这个问题。这两 项研究都重新审视了高度准确的方法级错误预测模型,并证明,当使用防 止训练和测试数据之间重叠的更现实的方法进行评估时,它们的性能显着 下降。

根据我们之前的讨论,我们确定了一个研究子集,探索应用程序属性和应 用程序流行度之间的相关性。然而,这些发现往往不一致,有正相关和负相 关的报告。此外,只有少数研究尝试开发基于应用程序属性的预测模型,而 这些努力因方法论缺陷而受到损害,从而影响了其可靠性。 Motivated by these gaps, we conduct a new, rigorous study to assess how accurately app popularity can be predicted using only internal software metrics. Importantly, we focus exclusively on the first release of each app, ensuring that our model does not rely on historical data, making it particularly valuable for developers seeking to build a strong reputation from the outset.

## 2.2 代码指标

代码度量(通过分析源代码得出的定量度量)长期以来一直是评估软件质量 和可维护性的基础(McCabe,1976;Alves 等人,2010;Pascarella 等人,202 0;Chowdhury 等人,2024;Mashhadi 等人,2024;Ferenc 等人,2020;Alsol ai 和 Roper, 2020)。代码指标的一个关键优势是它们在整个软件开发生命 周期中的可用性,即使在没有历史数据的情况下也可以构建预测维护模型, 从而有效解决冷启动问题(Chowdhury,2025;Pascarella 等,2020)。研究 人员开发并研究了不同粒度的代码度量,同时分析了它们在理解软件维护方 面的有效性。

System-level metrics。系统级指标在评估软件系统的长期可维护性方面发 挥着关键作用(Liu et al., 2024)。这些指标为整个系统架构及其随时间的退 化模式提供了有价值的见解(Mo 等人,2016a;Rachow 和 Riebisch,2022; Liu 等人,2024)。系统级别的架构问题不仅会影响质量,还会增加未来增强 的成本和复杂性。为了应对这些挑战,研究人员提出了各种系统级指标。例 如,Sethi 等人。 (Sethi 等人,2009)引入了独立水平指标,而 Mo 等人。 (Mo 等人,2016a)开发了解耦级别指标。两者的目的都是评估软件系统如 何有效地模块化为独立的组件。同样,MacCormack 等人。 (MacCormack et al ., 2006) 提出了传播成本度量,它衡量系统内源文件之间的耦合程度。实证研 究表明,解耦分数低的系统往往更容易出现错误,并且更难扩展新功能(Mo et al., 2016a)。蔡等人进一步推进了这一领域。 (Cai 和 Kazman,2023a)讨 论了新颖的架构级可维护性指标,并确定了作为早期预警的架构设计反模式

[Source page 7]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 7

潜在的结构性问题。这些反模式可帮助开发人员在架构缺陷演变成关键的维 护挑战之前检测和解决它们。 Class-level and method-level metrics。一些最广泛采用的类级度量是 Chidam ber 和 Kemerer (C&K) 度量(Chidamber 和 Kemerer,1994),其中包括继承 深度、对象之间的耦合和子对象数量等度量。巴西利等人。 (Basili 等人,19 96)证明 C&K 度量是软件开发早期阶段类故障倾向的有效预测器。同样,李 等人。 (Li 和 Henry,1993)发现这些指标对于估计维护工作量很有用。 Ifti khar 等人总结了支持 C&K 指标对可维护性的预测能力的更广泛的研究。 (Ift ikhar 等人,2024)。然而,并非所有研究结果都是一致积极的——一些研究 ,例如 Gil 和 Lalouche (Gil and Lalouche, 2017),报告称类级指标在估计未来 维护工作方面的用处有限。

近年来,人们越来越关注更细粒度的方法级代码指标(Chowdhury et al., 2 024; Chowdhury, 2025; Pascarella et al., 2020; Chowdhury et al., 2022),这主要 是由于开发人员对这种粒度级别的见解的兴趣所驱动。而帕斯卡雷拉等人。 (Pascarella 等人,2020)报告说,方法级指标在方法级错误预测中表现不佳 ,Chowdhury 等人。 (Chowdhury 等人,2024;Chowdhury,2025)发现这 些指标是方法级错误倾向和变更倾向的有效指标。其他研究也支持这些发现 (Landman 等人,2014 年;Giger 等人,2012 年;Mo 等人,2022 年),强 化了方法级指标对于软件质量评估的价值。

Encouraged by this body of work, we investigate whether code metrics across these three levels of granularity—system, class, and method—can be used to predict app popularity, given their demonstrated success in predicting other software quality and maintainability attributes.

## 2.3 代码异味

代码异味是源代码中的次优设计选择,违反了既定的设计原则,降低了代码 质量和可维护性。虽然它们的影响可能不会立即显现出来,但随着时间的推 移,它们会使代码库更难理解、修改和维护(Zhang et al., 2024)。软件工程 社区广泛认识到代码异味的负面影响,这通常会导致更高的维护工作量(Ya mashita 和 Moonen,2013 年;Abbes 等人,2011 年)。鉴于其重大的长期影 响,代码气味检测已成为软件质量和维护领域最广泛研究的主题之一(Zhang et al., 2024)。因此,一系列研究完全集中于开发代码气味检测技术和工具( Moha 等人,2010;Sharma 等人,2016;Palomba 等人,2017a)。虽然现有 研究发现代码异味影响很小或没有影响,但大多数研究都认为代码异味会对 软件维护产生不利影响(Khomh 等人,2009;Spadini 等人,2018;Zhang 等 人,2017;Palomba 等人,2018、2017b;Khomh 等人,2012)。例如,Kho mh 等人。 (Khomh 等人,2009)发现具有代码气味的类往往比那些没有任 何气味的类更容易发生变化。虽然大量研究表明源代码气味对变更和

[Source page 8]

8 Md Nahidul Islam Opu et al.

bug倾向,Spadini等人。 (Spadini 等人,2018)发现代码气味也会对测试代 码的更改和错误倾向产生负面影响。 Recognizing the already established quality and maintenance impact of code smells, we include different types of code smells in our study while predicting app popularity.

## 2.4 其他元数据

除了代码级特征之外,先前的研究还确定了几个显着影响应用程序流行度的 应用程序级元数据属性。其中包括类型、广告政策、请求的权限以及功能集 的丰富性(Tian et al., 2015;Gui et al., 2015;Wang et al., 2020)。这些因素反 映了设计、可用性和货币化的权衡,这些因素甚至在安装之前就常常被用户 感知到,从而影响了他们的偏好和满意度。

应用程序类别或类型是应用程序预期功能和目标受众的高级描述符。多项 研究探讨了类型对用户评分、下载量和广告策略的分布影响。田等人。 (Tia n et al., 2015)发现应用程序的类型或类别是影响应用程序评级的第四个重要 因素。同样,马哈茂德等人。 (Mahmood,2020)观察到,类型是最有影响 力的变量之一,对应用程序的评分有很大影响。这些发现共同表明,应用程 序的受欢迎程度不能与其运行的类型环境脱钩。

货币化策略,特别是应用内广告的加入,也被证明会影响用户的接受度。 桂等人。 (Gui et al., 2015) 进行的实证研究表明,应用内广告会显着增加 CPU 、能源和网络资源消耗,导致用户投诉和评分降低。他等人。 (He et al., 201 8)进一步量化了这种影响,表明嵌入六个以上广告库的应用程序收到负面评 论的可能性要大得多。这些发现强调了创收和用户体验之间的紧张关系,表 明无广告政策(或微创政策)可能是应用程序受欢迎程度的一个显着因素。

应用程序请求的权限通常会引起用户隐私问题,特别是当它们看起来与应 用程序的核心功能过多或无关时。王等人。 (Wang 等人,2020)利用用户评 论来调查用户如何合理化权限请求,发现无法解释或侵入性的权限会对用户 信任和评级产生负面影响。吉莎等人。 (Jisha 等人,2018)将基于许可的风 险评估纳入应用程序推荐系统,认为风险较低的应用程序通常会更受欢迎。

功能丰富度(通常从应用程序描述或推断功能中推断出来)也被视为用户 吸引力的决定因素。萨罗等人。 (Sarro 等人,2018)和Liang 等人。 (Liang 等人,2017)表明,所声称的功能的数量和多样性可以高度预测用户评分。 这些研究表明,使用 NLP 和主题建模,用户更有可能对宣传功能深度和多样 性的应用程序给予积极评价,前提是这些功能符合用户需求并且集成良好。

[Source page 9]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 9

Motivated by this body of evidence, we systematically captured genre, advertise-ment policies, requested permissions, and feature richness as part of our metadata collection. These attributes offer complementary explanatory power beyond code-level metrics, enabling a more holistic prediction of app popularity.

## 3 方法论

在本节中,我们将描述应用程序收集的过程、用于提取和选择源代码特征的 方法、收集流行度指标的方法以及用于构建预测模型的机器学习算法。为了 保持清晰度和可读性,针对各个研究问题的方法在各自的部分(第 4 节)中 单独介绍。图 1 显示了我们方法的高级视图。

**图 1:涉及应用程序收集(包含源代码和评级)、特征提取、特征选择和构建 预测模型的方法概述。**

![图 1](articles/a86/images/a86-001.png)

## 3.1 应用集合

由于我们专注于 Android 应用程序,因此我们选择 Google Play 商店来收集流 行度指标,特别是评级和下载量。不幸的是,Play 商店不提供对源代码的访 问。受到该领域早期工作的启发(Grano 等人,2017 年;Zeng 等人,2019 年 ;Coppola 等人,2019 年),我们利用 F-Droid 存储库3来收集应用程序的源 代码。由于我们的目标是预测应用程序一开始的受欢迎程度,因此我们需要 每个应用程序的最早可用版本。 F-Droid 维护两个存储库:主存储库,其中包 含每个应用程序的最新三个版本,以及存储其余版本的存档。因此,我们从 存档中最旧的可用版本中收集了信息,包括包名称、源代码、GitHub 存储库 URL 等。这个最旧的可用版本可能并不代表应用程序的第一个版本,但它

3 https://f-droid.org/en/ last accessed: Apr 18, 2025

[Source page 10]

10 Md Nahidul Islam Opu et al.

是最接近可以可靠收集的第一个版本。从 Google Play 检索相应的信息,包括 流行度指标、类型、广告相关信息、发布日期和其他元数据。为了在 F-Droid 和 Google Play 之间映射应用程序,我们使用包名称作为通用标识符,类似于 (Grano et al., 2017)。包名称(也称为应用程序 ID)对于每个应用程序4 都 是唯一的。我们通过手动检查 F-Droid 和 Google Play 上共享相同软件包名称 的 30 个应用程序进一步验证了这一点。对于每个应用程序,我们系统地比较 了两个平台上的应用程序图标、描述和宣传图片。尽管观察到了一些差异, 特别是在并非所有元素都相同的情况下,但相似性足以明确地确认应用程序 确实相同。这些差异主要归因于 Google Play 商店上视觉和文本元数据的更频 繁更新。如果某个应用程序在两个平台上均不可用,则它会被排除在我们的 数据集中。经过这一步,我们获得了 1,347 个独特应用程序的集合。

这些应用程序是使用各种编程语言开发的,例如 Java、Kotlin、C# 和 C++ 。不幸的是,我们用来提取软件指标的工具(例如类级 C&K 指标)仅支持 Ja va。此外,不建议在基于代码度量的研究中混合多种编程语言,因为不同编 程语言的代码度量分布可能存在显着差异(Zhang 等人,2013 年;Chowdhury 等人,2022 年)。因此,我们排除了用非 Java 语言开发的应用程序。 F-Droi d 提供了每个应用程序源代码存储库的链接,这些存储库托管在各种平台上— —主要是 GitHub,但也包括 GitLab、Codeberg、BriarProject 等。每个存储库 通常都有一个用户界面元素,显示项目中使用的编程语言及其相应的百分比 分布。为了系统地提取这些信息,我们开发了一个网络爬虫,可以导航到每 个存储库并解析语言构成数据。从收集的数据集中,我们应用了一个过滤标 准:仅保留那些 Java 占代码库至少 50% 的项目进行进一步分析。这确保了我 们的代码指标测量反映了每个应用程序的主要部分。经过此过滤步骤后,保 留了 553 个应用程序进行分析。

## 3.2 流行度指标

用户提供的星级评分和下载次数是应用程序受欢迎程度的关键指标(Alhejaili 和 Blustein,2022 年;Liptrot 等人,2024 年)。但是,Play 商店上显示的评 级并非实际评级。显示的评分并非所有评分的平均值,并且还会因地区、设 备类型和应用版本而异(Google,2024)。事实上,鲁伊斯等人。 (Ruiz 等 人,2015)报告称,应用程序商店评级并不能始终反映用户满意度的变化。 因此,我们决定计算平均评分,而不是选择显示的评分。为此,我们收集了 应用程序的所有用户评论。用户评论包含星级、用户评论、开发者回复、对 应应用版本等相关数据。

4 https://developer.android.com/build/configure-app-module

[Source page 11]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 11

由于其时间敏感性,使用下载计数作为评估应用程序受欢迎程度的独立指 标本质上是有问题的。具体来说,考虑两个应用程序,每个应用程序的下载 量为 1,000 次 - 如果一个是一年前发布的,而另一个已经发布了十年,那么将 它们的受欢迎程度等同起来会产生误导。之所以会出现这种差异,是因为基 于下载的受欢迎程度衡量标准本质上取决于应用程序的使用期限。为了从经 验上证实这一假设,我们计算了应用程序年龄和下载次数之间的 Kendall tau 相关系数。分析得出的相关系数为 0.31,p 值低于传统显着性阈值 0.05。这些 结果提供了统计上显着的证据,表明下载次数与应用程序年龄呈正相关。为 此,我们收集了应用程序的发布数据并计算了每个应用程序的年龄。这样, 我们标准化了年龄因子并计算了DownloadsPerYear。我们还丢弃了不到 1 年的 应用程序,以进行稳健的分析。完成此步骤后,我们剩下 503 个应用程序。 为了提供数据集的概述,图 2 展示了应用程序大小的累积分布函数 (CDF)(以 代码行数 (LOC) 为单位)以及每个应用程序的 Java 文件数。

**图 2:(a) 以对数尺度表示的应用程序大小 (LOC) 和 (b) 以对数尺度表示的每 个应用程序的 Java 文件数量的累积分布函数。**

![图 2](articles/a86/images/a86-005.png)

[Source page 12]

12 Md Nahidul Islam Opu et al.

## 3.3 特征提取

我们把对源代码的分析和各种质量指标的收集称为特征提取。为了收集代表 应用程序不同方面质量的特征,我们考虑三种类型的特征:代码指标、代码 气味和元数据。我们故意排除平台依赖性指标、设备属性和性能指标。收集 设备属性和性能指标需要在真实设备上安装和运行应用程序来收集数据,这 将我们的分析限制为少量应用程序和设备。关于平台依赖性指标,Syer 等人 。 (Syer 等人,2015)证明缺陷倾向与平台依赖性相关,特别是代码对 Andr oid API 的依赖程度,但我们反而关注表明缺陷倾向的代码指标和设计问题。 此外,管理我们收集的所有应用程序不断发展的 Android API 是不可行的。

System-Level Metrics. 架构侵蚀(源于不良的模块化和不受管理的依赖关 系)会显着增加维护开销并随着时间的推移降低软件质量。为了系统地量化 架构模块化并评估设计时可维护性风险,我们采用了 DV8 工具(Cai 和 Kazm an,2019),它概括了数十年的软件设计分析和教育研究(Cai 和 Kazman,2 023a)。

DV8 是一个静态分析框架,旨在通过一套基于设计规则理论的指标来评估 软件架构。它通过识别架构反模式和计算跨越结构、演化和模块化维度的可 维护性指标来提供可操作的见解。该工具支持跨编程语言的大规模架构级评 估,使其特别适合分析工业或开源环境中的大型软件系统。

在我们的研究中,DV8 用于提取总共 17 个反映目标软件架构健康状况的 特征。其中包括九个捕获关键可维护性维度的定量指标(例如耦合、变更影 响和组件自治)以及八个反模式指标(表示系统中观察到的架构缺陷)。表 1 概述了这 17 个功能,分为两类:架构可维护性指标和反模式计数。

Class-level and method-level metrics. 由于 Java 是一种面向对象的编程语言 ,因此我们使用著名的 Chidamber 和 Kemerer (CK) 指标套件来评估代码质量 。为了支持这一分析,我们采用了 Aniche 开发的 CK 工具(Aniche,2015) ,该工具计算一组全面的 49 个类级别和 30 个方法级别指标。其中有六个规 范的 CK 指标:每个类的加权方法 (WMC)、继承树深度 (DIT)、子级数 (NOC )、对象之间的耦合 (CBO)、类的响应 (RFC) 和方法缺乏内聚性 (LCOM)。表 2 提供了一些选定的类级别指标的详细概述。我们的共享数据集包含整个列表 。

除了 CK 工具提供的 29 个方法级指标之外,我们还通过合并一个附加指标 “可读性”来扩展指标集,该指标根据句法和词汇特征(例如标识符清晰度 、控制结构复杂性和文本连贯性)来估计理解方法所需的认知工作。

[Source page 13]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 13

## 选项卡 le 1:使用 DV 提取的 17 个系统级指标 8 工具。

## Metric Description

Architecture Maintainability Metrics

Decoupling Level (DL) Degree to which modules are decoupled, reflecting modu-larity and independence. DL Exclude Isolated Items Decoupling level computed while excluding isolated mod-ules. Number of Isolated Items DL Score Penalty score reflecting the impact of isolated modules on decoupling level. Number of Files Total number of source files analyzed in the system. Propagation Cost (PC) Ratio of modules affected by a change, based on depen-dency propagation analysis. PC Exclude Isolated Items Propagation cost excluding isolated modules from the anal-ysis. Number of Isolated Items Score PC Weighted score indicating the effect of isolated modules on propagation cost. Independence Level (IL) Average structural independence level of all modules in the system. Number of Isolated Items Score IL Score capturing the influence of isolated modules on inde-pendence level.

Architecture Anti-pattern Counts

Clique Count (Total) Total instances of strongly connected components. Clique File Count Number of files involved in cliques. Unhealthy Inheritance Count (Total) Total cases of inheritance-based design smells. Unhealthy Inheritance File Count Files affected by inheritance anti-patterns. Package Cycle Count (Total) Instances of cyclic dependencies across packages. Package Cycle File Count Files implicated in package-level cycles. Total Anti-patterns Count Aggregate number of anti-pattern occurrences. Total Anti-pattern Files Aggregate file count affected by anti-patterns.

我们使用了 Buse 等人提出的可读性分数生成工具。 (巴斯和韦默,2010)。 相反,我们从分析中排除 hasJavaDoc 指标。该指标仅捕获方法是否具有关联 的文档,而不提供对该文档的质量或内容的任何洞察。此外,当我们聚合所 有方法级功能来为每个应用程序生成固定长度的表示时(如本节后面所述) ,这种二进制指标是不合适的。其布尔性质阻止使用统计度量(例如最小值 、最大值、平均值或百分位数)进行有意义的聚合。表 3 总结了本研究中使 用的 29 个方法级指标的样本集。

虽然系统级指标为每个应用程序生成一组固定的值,但类级和方法级指标 根据每个应用程序中的类和方法的数量生成可变大小的指标集。然而,统计 和机器学习模型需要所有样本具有一致的、固定长度的表示。解决这个问题 的常见方法是计算汇总统计数据,例如最小值、最大值、平均值和中值。然 而,这些总量通常对异常值很敏感,这可能会扭曲潜在的分布。

## 为了更稳健地捕获结构模式并减轻极值的影响,我们为每个指标计算 11 个百分位数,范围从 10th 到

[Source page 14]

## 14 Md Nahidul Islam Opu et al.

**表 2:类级指标和描述。**

## Metric Description

CBO Coupling Between Objects: number of classes to which a class is coupled. WMC Weighted Methods per Class: sum of McCabe complexity of meth-ods. DIT Depth of Inheritance Tree: depth of class in inheritance hierarchy. NOC Number of Children: number of immediate subclasses. RFC Response For a Class: number of unique methods that can be in-voked. LCOM Lack of Cohesion of Methods: dissimilarity of methods in a class. TCC Tight Class Cohesion: ratio of directly connected method pairs. LCC Loose Class Cohesion: ratio of direct and indirect method connec-tions. Total Methods Quantity Total number of methods in a class. Static Methods Quantity Number of static methods. Public Methods Quantity Number of public methods. Private Methods Quantity Number of private methods. Protected Methods Quantity Number of protected methods. Default Methods Quantity Number of default (package-private) methods. Visible Methods Quantity Number of non-private methods. Abstract Methods Quantity Number of abstract methods. Final Methods Quantity Number of final methods. Total Fields Quantity Total number of fields. Protected Fields Quantity Number of protected fields. Default Fields Quantity Number of default (package-private) fields. Final Fields Quantity Number of final fields. NOSI Number of Static Invocations: calls to static methods. LOC Lines of Code: non-empty, non-comment lines. Return Quantity Number of return statements. Loop Quantity Number of loop statements (for, while, do-while). Comparisons Quantity Number of comparison operations (==, !=). Try-Catch Quantity Number of try-catch blocks. Parenthesized Expressions Quantity Number of expressions in parentheses.

Assignments Quantity Number of assignment operations. Math Operations Quantity Number of mathematical operations. Variables Quantity Number of variable declarations. Max Nested Blocks Quantity Maximum depth of nested blocks. Anonymous Classes Quantity Number of anonymous inner classes. Inner Classes Quantity Number of named inner classes. Lambdas Quantity Number of lambda expressions. Unique Words Quantity Number of distinct words in source code. Modifiers Modifiers used in the class and its members.

第 99th 百分位数(即 10th、20th、...、90th、95th 和 99th 百分位数)。对于类 级别指标,我们排除了特征 TCC、LCC 和 LCOM*,因为它们的缺失值率很高 。还需要注意的是,CK 工具的类级别指标是针对所有类型的类计算的,包括 普通类、匿名类和内部类。

## 对于普通类,我们计算所有类级别特征的最小值、最大值、平均值和 11 个百分位数。除了这些统计数据之外,一些指标还具有全球意义。我们确定 了七个重要的全局指标:lambdasQty、

[Source page 15]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 15

**表 3:方法级指标和描述。**

## Metric Description

Fan-In Number of other methods that call this method. Fan-Out Number of methods this method calls. LOC Lines of Code: number of lines in the method excluding comments and blanks. Return Quantity Number of return statements in the method. Variables Quantity Number of variables declared in the method. Parameters Quantity Number of parameters the method accepts. Methods Invoked Quantity Number of distinct methods invoked. Methods Invoked Local Quantity Number of local methods directly invoked. Methods Invoked Indirect Local Quantity Number of local methods indirectly invoked.

Loop Quantity Number of loop constructs in the method (for, while, do-while). Comparisons Quantity Number of comparison operations (==, !=, ¡, ¿, etc.). Try-Catch Quantity Number of try-catch blocks. Parenthesized Expressions Quantity Number of expressions enclosed in parentheses. Assignments Quantity Number of assignment statements. Math Operations Quantity Number of mathematical operations (+, -, *, /, etc.). Max Nested Blocks Quantity Maximum depth of nested code blocks. Lambdas Quantity Number of lambda expressions. Unique Words Quantity Number of unique words used in the method source. Modifiers Access and non-access modifiers applied to the method. Log Statements Quantity Number of logging statements. Readability Readability score indicating ease of understanding the method.

TotalMethodsQty、innerClassesQty、LOC、anonymousClassesQty、loopQty 和 uniqueWordsQty。对于这些指标,我们还计算所有类型类在整个代码库中的总 计数,以捕获它们的总体影响。为了补充聚合功能,我们引入了一个新的指 标 TotalNormalClasses,它捕获应用程序中标准类的数量。正常类别少于 5 个 的应用程序(57 个应用程序)被排除在分析之外,以确保统计可靠性。

对于方法级指标,我们排除构造方法并计算每个指标的最小值、最大值、 平均值和相同的 11 个百分位数。执行此聚合过程后,我们获得了包含 652 个 特征的类级指标数据集和每个应用程序包含 406 个特征的方法级指标数据集 。

## Code Smells. 由于代码异味显着增加了源代码的 bug 倾向(Palomba 等人, 2018),我们提取了各种类型的代码异味作为特征,如表 4 所示。

有许多工具可用于代码气味检测,其中一些以 APK 作为输入(Hecht 等人 ,2015;SonarQube,2023),而另一些工具仅对源代码进行操作(Palomba 等人,2017a;Moha 等人,2010;Sharma 等人,2016)。为了进行分析,我 们选择了 DesigniteJava 工具,它是专为 Java 设计的原始 Designite 工具 (Shar ma et al., 2016) 的版本。选择该工具的主要原因是它对各种类型的代码异味的 全面支持,包括架构、设计、实现和测试异味。对于这项研究,

[Source page 16]

## 16 Md Nahidul Islam Opu et al.

**表 4:代码味道和描述的子集。**

Metric/Smell Description Complex Conditional Presence of nested or convoluted conditional logic that reduces code readability and maintainability. Complex Method A method exhibiting high cyclomatic complexity, making it difficult to test and understand. Empty catch clause A catch block that does not contain any handling logic, which may hide potential exceptions. Long Identifier Overly verbose identifier names that can reduce code clarity. Long Method A method that is excessively long, violating the single-responsibility principle. Long Statement A single line of code that contains too many operations, reducing read-ability. Magic Number Usage of unexplained numeric literals instead of named constants. Missing default A switch-case structure without a default case, risking unhandled con-ditions. Deficient Encapsulation Exposure of internal class details that should be hidden, violating en-capsulation principles. Insufficient Modulariza-tion Modules or classes that are too large or do not encapsulate coherent responsibilities. Unutilized Abstraction Abstract classes or interfaces that are defined but never instantiated or extended. Feature Concentration Multiple unrelated responsibilities implemented within a single class or module. Long Parameter List Methods that accept too many parameters, increasing complexity and decreasing reusability. Broken Hierarchy Inheritance structures that are incorrectly implemented, leading to poor reuse and maintainability. Broken Modularization Logical modules that are fragmented across packages or files. Cyclic-Dependent Modu-larization A cycle of module dependencies, leading to tight coupling and hindered modularity. Imperative Abstraction Classes that contain detailed implementation rather than abstract behav-iors. Missing Hierarchy Expected inheritance hierarchies are absent, possibly indicating poor reuse. Multipath Hierarchy Aclassinheritsthesame superclassthrough multiple paths,complicating inheritance resolution. Rebellious Hierarchy Subclasses that override parent behaviors in ways that break substi-tutability. Unexploited Encapsula-tion Failure to make use of available encapsulation mechanisms, e.g., public fields. Unnecessary Abstraction Abstractions (interfaces or abstract classes) that do not provide additional value. God Component A module that centralizes too many responsibilities, similar to a God Class.

## 我们重点关注架构、设计和实现方面的异味,这些异味总共占 34 种代码异味 。

## Other Metadata. 我们确定并收集了以下特定于应用程序的功能: permissions、activity count、genre 和 advertisement support。

## 权限功能是一个字符串列表,例如麦克风、位置、联系人等。活动计数功 能表示应用程序中 Android 活动的数量,因此可能与应用程序提供的功能数量 相关。这

[Source page 17]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 17

## 类型代表应用程序的类别,广告支持表明应用程序是否显示广告。

权限、类型和广告支持的数据是从 Google Play 商店收集的。广告支持表 示为二进制值(指示广告是否存在),而类型和权限是分类字符串特征。为 了使这些基于字符串的特征适合机器学习模型,我们使用 scikit-learn 应用了 o ne-hot 编码(Pedregosa 等人,2011)。此技术将每个唯一类别转换为单独的 二进制列,其中值 1 表示该类别存在,0 表示不存在。这使得模型能够解释分 类数据,而无需假设类别之间的任何顺序关系(Zheng 和 Casari,2018)。活 动计数是通过解析每个应用程序的 AndroidManifest.xml 文件来确定的。

## 经过处理,我们获得了 16 个权限特征和 40 个流派特征,总共有 58 个应 用程序特定特征可供分析。表 5 列出了这些功能。

**表 5:所选应用程序功能的元数据描述。**

Feature Description Genre A categorical variable representing the content classification of an application. The possible values include: ART AND DESIGN, AUTO AND VEHICLES, BOOKS AND REFERENCE, BUSINESS, COMICS, COMMUNICATION, DATING, EDUCATION, ENTERTAIN-MENT, EVENTS, FINANCE, FOOD AND DRINK, GAME ACTION, GAME ADVENTURE, GAME ARCADE, GAME BOARD, GAME CARD, GAME CASINO, GAME CASUAL, GAME EDUCATIONAL, GAME PUZZLE, GAME RACING, GAME ROLE PLAYING, GAME SIMULATION, GAME SPORTS, GAME STRATEGY, GAME TRIVIA, GAME WORD, HEALTH AND FITNESS, HOUSE AND HOME, LIBRARIES AND DEMO, LIFESTYLE, MAPS AND NAVIGATION, MEDICAL, MUSIC AND AUDIO, NEWS AND MAGAZINES, PARENTING, PERSONALIZATION, PHO-TOGRAPHY, PRODUCTIVITY, SHOPPING, SOCIAL, SPORTS, TOOLS, TRAVEL AND LOCAL, VIDEO PLAYERS, and WEATHER. Uses Permission A multi-label categorical variable indicating system-level permissions re-quested by the application. The enumerated values are: Location, Phone, Photos/Media/Files, Storage, Wi-Fi connection information, Device ID & call information, Other, Uncategorized, Camera, Microphone, Identity, Cal-endar, Contacts, Device & app history, SMS, and Wearable sensors/Activity data. These permissions are indicative of the app’s access scope and potential privacy implications. Advertisement Sup-port A binary feature indicating whether the application contains embedded ad-vertising services. Activity Count A numerical feature capturing the total number of declared Android activity components in the app’s manifest file.

[Source page 18]

18 Md Nahidul Islam Opu et al.

## 3.4 特征选择

在类级代码度量提取期间从初始的 503 个应用程序池中排除 57 个应用程序后 ,我们获得了包含 446 个 Android 应用程序的最终数据集,每个应用程序都有 1,167 个特征。虽然这个全面的特征集旨在捕获软件系统的广泛结构和语义属 性,但包含高维特征空间可能会对机器学习模型的性能产生不利影响,这种 现象通常归因于维数灾难。为了缓解这个问题并增强模型的通用性,我们应 用特征选择技术来降低数据集的维度,同时保留相关信息。第 4 节详细讨论 了每个实验设置中使用的特定特征子集,以及它们各自对模型性能的贡献。

Feature Set 1: Size-only. 尽管已经提出并根据经验评估了许多软件指标作 为可维护性和其他质量属性的预测指标,但这些指标的可靠性(超出基本尺 寸)仍然是一个持续争论的话题(Chowdhury等人,2022年;Gil和Lalouche, 2017年;Shepperd,1988年;Gil和Lalouche,2016年)。一些研究认为,代码 的大小是维护工作最稳健和一致的预测因素(El Emam 等人,2001 年;Gil 和 Lalouche,2017 年),而许多其他代码指标与大小表现出很强的共线性(Herr aiz 等人,2007 年)。基于这一证据,我们仅使用与尺寸相关的特征构建了一 个最小基线模型来评估其独立预测能力。为了测量大小,我们使用了 CLOC ( Danial,2021) 工具,该工具可以分析项目目录并报告空白行、注释行和代码 行的数量。对于每个应用程序,我们计算代码行数作为大小,不包括空白行 和注释。

Feature Set 2: Handpicked. 为了构建一个紧凑但具有代表性的特征子集, 我们根据领域知识和先前的实证研究手动选择了 28 个特征。第一个选定的特 征是 size,因为它有详细记录的预测值(El Emam 等人,2001 年;Gil 和 Lalo uche,2017 年;Herraiz 等人,2007 年)。此外,我们还包括两个系统级功能 :decouplingLevel,它量化软件系统遵守模块化设计原则的程度(Mo et al., 20 16b);total InstanceCount,代表整个代码库中检测到的反模式的累积计数。 这些功能共同提供了架构质量的粗粒度概述。

在类级别,我们从 CK 套件中选择了三个规范指标:对象之间的耦合 (CB O)、每个类的加权方法 (WMC) 和类的响应 (RFC)。这些指标在评估代码质量 和缺陷倾向的实证研究中证明了一致的相关性(Singh 等人,2010 年;Shatna wi 和 Li,2008 年;Olague 等人,2007 年;Radjenovi ́c 等人,2013 年)。由 于添加这三个指标的所有 11 个百分位数会显着增加特征集大小,因此我们仅 计算第 10、50 和 90 个百分位数,总共得到 9 个类级特征。

从方法级指标中,我们选择了四个:WMC、fanin、fanout 和 read- ability。 再次计算每个百分位数(第 10 个、第 50 个和第 90 个),总共产生 12 个方 法级特征。 readability 指标特别令人感兴趣,因为

[Source page 19]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 19

它根据句法和词汇属性估计理解一种方法所需的认知负荷。

除了这些指标之外,我们还纳入了三种广泛研究的代码气味:God、 Components、Long Statement 和 Long Method,它们已被证明与软件缺陷和可 维护性问题相关(Palomba 等人,2016 年;Catolino 等人,2020 年;Palomba 等人,2019 年)。最后,我们添加了 containsAds 功能,这是应用程序是否集 成广告相关代码的二进制指示器。 这个手动策划的功能集平衡了可解释性和预测相关性,利用先前文献和专 家判断的见解来代表软件复杂性、模块化和可维护性的核心方面。

Feature Set 3: Voting. 与前两个特征集相比,我们还通过应用特征选择算 法和投票以更系统的方法添加了另一个特征集。特征选择算法可大致分为过 滤器、包装器、嵌入式、混合和基于集成模型的方法(Barbieri 等人,2024) 。这些技术中的每一种都有其优点和缺点。李等人。 (Li et al., 2017)描述了 各种场景以及每种场景的适当特征选择技术。他们推荐了一种集成方法,结 合了多种类型的特征选择技术,适用于高维和小样本量的数据集。在他们的 指导下,我们采用了多种特征选择方法的组合,包括两种过滤器型算法、一 种包装器算法和三种嵌入式算法。

对于分类和回归任务,特征选择算法的选择是为了解决每个问题的独特特 征而定制的。对于分类,算法分为三种类型:过滤方法,包括皮尔逊相关和 卡方相关;包装方法,由支持向量分类器表示;和嵌入式方法,包括逻辑回 归、随机森林分类器和光梯度提升分类器。对于回归任务,遵循类似的分类 。过滤方法包括皮尔逊相关和方差分析,而包装方法则利用支持向量回归器 。嵌入式方法包括套索回归器、岭回归器和随机森林回归器。

每个特征选择算法都提供了�特征的排名列表,其中�表示算法选择的特征 数量。在我们的实验中,我们将 � 设置为 25,允许每个算法建议其前 25 个特 征。为了聚合不同算法建议的特征,我们应用了投票机制。具体来说,我们 只选择至少 50% 的算法推荐的那些特征,在我们的例子中,这对应于所使用 的六种特征选择算法中的三种。这种聚合确保最终选择的特征是稳健的并且 得到多种算法的同意,从而减少了包含不相关或冗余特征的可能性。

## 3.5 学习算法和评估指标

我们采用了一组流行的机器学习算法来执行分类和回归任务。对于分类任务 ,我们采用了多种算法

[Source page 20]

20 Md Nahidul Islam Opu et al.

包括简单模型和复杂模型。具体来说,我们利用了逻辑回归(LR)、决策树 分类器(DT)、随机森林分类器(RF)、梯度提升分类器(GB)和多层感 知器(MLP)。此选择涵盖了一系列模型复杂性,从简单线性方法(例如 LR )到高度非线性和复杂模型(例如 MLP)。为了评估这些模型的性能,我们 计算了类别指标,包括精度、召回率、F1 分数、曲线下面积 (AUC) 和马修相 关系数 (MCC)。

对于回归任务,我们采用了多种模型,包括 Lasso、Ridge、决策树回归器 (DT)、随机森林回归器 (RF)、梯度提升回归器 (GB) 和多层感知器回归器 (ML P)。选择策略反映了分类设置的策略,包括线性模型(例如 Lasso、Ridge)和 更复杂的非线性估计器(例如 MLP)。使用均方根误差 (RMSE)、平均绝对 误差 (MAE) 和决定系数(�2 得分)等指标评估回归模型。

为了确保稳健且公正的模型评估,我们采用了留一交叉验证(LOOCV) 技术。 LOOCV 是一种适用于小型数据集的可靠方法,其中每个实例仅用作 测试集一次,而其余实例用于训练。通过汇总所有迭代的结果,我们全面了 解了模型的泛化性能。

## 4 方法、分析和结果

在本节中,我们将介绍用于解决这三个研究问题的方法以及相应的发现。

## 4.1 RQ1:到w内部软件指标可以在多大程度上预测应用程序的用户 等级?

为了解决这个研究问题,我们首先研究了预测实际应用评分的可行性。接下 来,我们根据应用程序的评分将应用程序分为两组:Popular和Unpopular,并 研究了预测应用程序受欢迎程度的可行性。为了实现这一目标,我们使用回 归和分类模型进行了一系列实验。

## 4.1.1 Regression: Predicting the Actual Ratings

移动应用程序的用户评分通常以 1 到 5 的离散等级提供。为了实现连续预测 任务,我们根据所有关联的用户评论计算每个应用程序的平均评分。没有用 户评论的应用程序将被排除在分析之外,因为它们无法分配有效的评级(评 级不能小于 1)。删除这 39 个应用程序后,我们使用剩余的 407 个应用程序 进行回归分析。

如第 3.4 节所述,我们在分析中考虑了三个不同的特征集:仅大小、精选 和投票。其中,特征选择的投票方法确定了三个最能预测用户评分的特征:

[Source page 21]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 21

GenreId GAME BOARD,fanin 30 级,logStatementsQty 最大级。例如,fanin 30 类是类级别粒度上度量 fanin 的第 30th 百分位数。

基于这三个特征集,我们进行了三组实验,其中应用六种回归模型来预测 连续应用评分:MLPRegressor (MLP)、Lasso、Ridge、DecisionTreeRegressor ( DT)、RandomForestRegressor (RF) 和 GradientBoostingRegressor (GB)。为了确 保预测的评分保持在有效区间[1,5]内,我们应用了后处理步骤,其中低于1的 预测被限制为1,超过5的预测被截断为5。由于回归输出的无界性质,这种归 一化是必要的,它可能会产生预期域之外的值。回归模型的比较结果总结于 表6中。

总体而言,结果表明了一个明显的趋势:在投票特征集上训练的模型始终 优于在仅大小和精选特征上训练的模型。使用仅大小特征集训练的模型通常 表现较差,RMSE 和 MAE 值较高,且 �2 值低于零。这强调了单独与大小相 关的指标的有限预测能力,并强调了合并领域知情或统计选择的特征的附加 价值。在评估的模型中,使用投票特征的 Ridge 回归取得了最佳的整体性能, RMSE 为 0.69,MAE 为 0.51,最高�2 值为 0.05。相比之下,MLPRegressor 表现出最弱的性能。

**表 6:使用三种特征选择策略评估的评级回归量的回归指标(RMSE、MAE、 �2):仅大小、手工挑选和投票。粗体值表示每个功能集中的最佳指标分数 。**

Model Size-only Handpicked Voting

RMSE MAE R2 RMSE MAE R2 RMSE MAE R2

MLP 3.00 2.90 -16.92 2.10 1.76 -7.82 0.73 0.56 -0.05 Lasso 0.71 0.53 -0.01 0.71 0.53 -0.01 0.71 0.53 0.00 Ridge 0.71 0.53 -0.01 0.72 0.54 -0.03 0.69 0.51 0.05 DT 1.05 0.78 -1.20 1.01 0.76 -1.04 0.73 0.55 -0.07 RF 0.89 0.67 -0.59 0.72 0.55 -0.03 0.72 0.54 -0.03 GB 0.80 0.58 -0.26 0.75 0.57 -0.12 0.71 0.53 0.00

对回归结果的仔细检查表明,对于大多数情况,RMSE 仍低于 1,MAE 低 于 0.6。这些值可能表明内部代码指标具有合理的预测能力:例如,Ridge 回 归模型的 MAE 为 0.51,这表明它可以预测平均偏差约为半点的应用程序评分 。这样的结果意味着,从绝对值来看,这些模型能够以相对较低的误差来近 似用户评级。

然而,这种积极的印象因 �2 分数的对比趋势而减弱。 RMSE 和 MAE 反 映了预测误差的大小,而 �2 指标则评估目标变量中方差的比例,该比例由下 式解释:

[Source page 22]

22 Md Nahidul Islam Opu et al.

模型。虽然 �2 值接近 1 表示解释力较强,但该指标的范围可以从 −∞ 到 1。 值为 0 表示模型的表现并不比预测目标变量的平均值更好,而负值表示模型 的表现比该基线更差。在我们的实验中,大多数模型产生的 �2 分数接近于零 甚至为负,这表明捕获用户评分差异的能力有限。值得注意的是,Ridge 模型 尽管误差指标较低,但仅达到 0.05 的适度 �2,并且一些模型(例如 MLP)会 产生显着的负值。

**图 3:实际评级和预测评级的累积分布函数 (CDF)。大约 70% 的实际评分落 在 3.0 到 4.5 之间,而超过 95% 的预测评分在此范围内,表明模型偏向于在平 均值附近进行预测。**

![图 3](articles/a86/images/a86-006.png)

为了更好地了解有限的性能,我们使用累积分布函数 (CDF) 分析了实际评 级和预测评级的分布,如图 3 所示。真实应用程序评级的 CDF(图 3a)揭示 了数据集中的显着偏差:大约 10% 的应用程序获得评级 3,而超过 5% 的应 用程序获得最高评级 (5)。最值得注意的是,近 70% 的应用程序落在 3.0 至 4. 5 范围内,表明集中分布在中等高评级周围。这种偏差反映在生成的预测值中

[Source page 23]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 23

由 Ridge 回归模型(图 3b)得出,其中超过 95% 的预测也位于 3.0 至 4.5 区 间内。 该模型对目标分布的主要区域表现出明显的偏差,这导致 RMSE 和 MAE 值相对较低,如图 4 所示。大约 90% 的绝对预测误差低于 1.0,与观察到的平 均绝对误差 (MAE) 0.51 一致。然而,一小部分实例会产生相当高的错误,可 能对应于其真实评级显着偏离分布中心质量的异常值。值得注意的是,虽然 6 0% 的原始评级落在 3.5 到 4.5 之间,但该模型预测大约 95% 的应用程序都在 这个狭窄的范围内,这表明存在强烈的集中趋势。这种行为反映了模型对训 练数据中最频繁的评级区域的偏见,导致预测聚集在全局平均值周围,而不 是捕获评级变化的全部范围。

**图 4:岭回归模型预测实际评级的绝对误差和平方误差的累积分布函数 (CDF) 。这些图表明少数数据点造成了大部分大误差。**

![图 4](articles/a86/images/a86-007.png)

为了进一步验证这一点,我们将预测评分与真实评分绘制在散点图中,如 图 5 所示。此外,我们还包括了与平均真实评分相对应的参考线以及由平均 绝对值 ± 定义的界限

[Source page 24]

0 50 100 150 200 250 300 350 400 App No.

1.0 1.5 2.0 2.5 3.0 3.5 4.0 4.5 5.0

R a

True Ratings Predicted Ratings Mean Rating ± MAE Mean Rating

24 Md Nahidul Islam Opu et al.

错误。大多数预测都紧密聚集在平均评级线周围,几乎所有预测值都落在 ± MAE 范围内,这强化了模型预测值接近全球平均水平的趋势。

如图。图 5:每个 a 的真实收视率和预测收视率的散点图 页数

最后,我们使用标准散点图评估了真实评分和预测评分之间的一致性,其 中 x 轴为实际评分,y 轴为预测评分(图 6)。理想情况下,点应集中在对角 线上,以获得准确的预测模型。然而,我们的结果显示预测收视率主要集中 在 3.5 到 4.5 之间。

**图 6:真实收视率与预测收视率的散点图。**

![图 6](articles/a86/images/a86-009.png)

总之,数据集中的强烈偏差导致回归模型始终预测平均值附近的值,导致 RMSE 和 MAE 较低,但对数据基本模式的洞察力有限。这种行为反映在一致 的低(通常为负)�2 值中,表明模型无法有意义地捕获用户评分的方差。因 此,回归结果

[Source page 25]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 25

不提供有关内部代码指标的预测效用的决定性证据;他们既没有证实其有效 性,也没有明确反驳其相关性。 为了解决偏态分布引入的固有偏差,我们提出了一种替代方法:通过将连 续评分分数离散化为分类类别,将问题重新定义为分类任务。这种转换可能 有助于减轻回归中观察到的集中效应,并使模型能够更好地区分不同质量的 应用程序。在下面的一组实验中,我们探索了这种基于分类的公式,以评估 其在揭示内部指标和评级之间关系方面的潜力。

## 4.1.2 Classification: Predicting Popularity Based on Ratings.

我们首先根据用户评分将应用程序分类为 Popular 和 Unpopular。根据之前研 究中建立的阈值,评分为 ≥ 3.5 的应用程序被分类为 Popular,而评分低于 3.5 的应用程序被标记为 Unpopular(Khalid 等人,2015 年;Catolino,2018 年) 。在这个实验中,我们保留了没有用户评论的应用程序,因为没有评论强烈 表明这些应用程序确实是Unpopular。此分类产生了包含 327 个 Popular 应用 和 119 个 Unpopular 应用的数据集,呈现出明显的类别不平衡。

与之前的实验类似,我们也为分类任务提供了三个不同的特征集:仅大小 、手工挑选和投票。投票方法突出了五个关键特征:containsAds、innerClasse sQty 50 class、genreId TRAVEL AND LOCAL、parametersQty 20 和parameters Qty 99。这些特征集用于使用留一交叉验证(LOOCV)来训练和评估各种分 类模型,如第 3.5 节所述。

为了解决数据集中固有的类别不平衡问题,我们实施了三种广泛使用的重 采样技术:随机过采样(ROS)、随机欠采样(RUS)和合成少数过采样技术 (SMOTE)(Chawla et al., 2002)。这些技术的应用是为了确保分类器对不 同类别具有更平衡的表示,最终提高模型的泛化能力。鉴于我们采用 LOOCV 作为验证策略,在每个折叠内执行重采样以防止数据泄漏并保持训练过程的 完整性。这确保了模型在未见过的数据上进行评估,而无需暴露于测试折叠 中人工生成或重新采样的实例。此外,通过使用 scikit-learn(Pedregosa 等人 ,2011)应用标准缩放来对数值特征进行归一化,该方法通过删除其均值并 将其缩放到单位方差来标准化每个特征。这种归一化对于依赖基于梯度的优 化的模型(例如神经网络)特别有益。

我们的分类实验结果如表 7 所示,反映了回归设置中观察到的趋势:在投 票特征集上训练的模型始终优于使用仅大小或手工挑选特征集的模型。特别 是,仅在仅大小特征上训练的模型表现出最弱的性能,MCC 值接近或低于零 。这表明辨别能力较差,通常与随机猜测相当或更差。

在评估的重采样策略中,MLPClassifier 与合成少数过采样技术 (SMOTE) 的组合产生了最多的子采样策略。

[Source page 26]

## 26 Md Nahidul Islam Opu et al.

**表 7:使用三种特征选择策略评估的基于评级的流行度分类器的性能指标(宏 F1、MCC、AUC):仅大小、手工挑选和投票。粗体值表示每个功能集中的 最佳指标分数。**

Model Size-only Handpicked Voting

Macro F1 MCC AUC Macro F1 MCC AUC Macro F1 MCC AUC

MLP 0.42 0.00 0.49 0.56 0.12 0.60 0.58 0.27 0.63 LR 0.42 0.00 0.37 0.58 0.18 0.63 0.56 0.23 0.62 DT 0.51 0.02 0.51 0.53 0.07 0.54 0.55 0.15 0.56 RF 0.52 0.04 0.52 0.53 0.17 0.57 0.55 0.16 0.57 GB 0.52 0.09 0.51 0.56 0.19 0.55 0.56 0.21 0.56

MLP+SMOTE 0.50 0.16 0.63 0.59 0.18 0.62 0.72 0.45 0.72 LR+SMOTE 0.41 0.10 0.60 0.60 0.21 0.64 0.55 0.20 0.73 DT+SMOTE 0.46 -0.04 0.48 0.51 0.03 0.52 0.50 0.07 0.63 RF+SMOTE 0.46 -0.04 0.50 0.59 0.18 0.59 0.52 0.11 0.64 GB+SMOTE 0.54 0.09 0.52 0.58 0.16 0.57 0.51 0.13 0.66

MLP+RUS 0.50 0.14 0.63 0.56 0.18 0.62 0.56 0.13 0.61 LR+RUS 0.40 0.09 0.65 0.55 0.15 0.59 0.55 0.21 0.66 DT+RUS 0.50 0.07 0.54 0.46 -0.02 0.49 0.56 0.13 0.61 RF+RUS 0.50 0.06 0.54 0.52 0.10 0.58 0.68 0.39 0.65 GB+RUS 0.51 0.05 0.54 0.51 0.06 0.55 0.66 0.37 0.66

MLP+ROS 0.51 0.16 0.57 0.58 0.16 0.61 0.50 0.04 0.65 LR+ROS 0.40 0.08 0.51 0.61 0.24 0.64 0.55 0.20 0.71 DT+ROS 0.51 0.02 0.51 0.56 0.11 0.56 0.47 -0.00 0.57 RF+ROS 0.51 0.02 0.51 0.55 0.14 0.58 0.47 -0.02 0.59 GB+ROS 0.55 0.10 0.53 0.56 0.12 0.55 0.48 0.01 0.58

显着的性能提升。与其他方法(例如随机过采样(ROS)和随机欠采样(RUS ))相比,SMOTE 通过生成少数类的合成实例而不是仅仅复制现有样本或删 除多数类实例来证明更有效。这种合成数据增强使分类器能够更好地近似类 之间的决策边界,从而增强模型的泛化性和鲁棒性。

总体而言,在投票功能集上使用 SMOTE 训练的 MLPClassifier 在所有评估 指标中实现了最强且最平衡的性能。该模型的 Macro F1 得分为 0.72,表明两 个类别的分类性能均衡。此外,MCC 增加至 0.45,表明整体预测可靠性显着 提高,并表明相对较高的 F1 分数并非偶然。接受者操作特征曲线下面积(A UC-ROC)也达到了 0.72,表明该模型更有能力区分正类和负类。

SMOTE 增强型 MLPClassifier 的类性能(如表 8 所示)凸显了其在缓解类 不平衡方面的有效性。该模型的 Unpopular 类的 F1 得分为 0.601,这表明少 数类识别率有所提高,但仍然面临一些错误分类的挑战。同时,Pop- ular 类 表现出更强的性能,精度为 0.862,召回率为 0.823,F1 分数为 0.842,确保了 识别高评分应用的高可靠性。这些结果证实,SMOTE 有效提高了少数类的召 回率,同时保持了多数类的高精度,从而产生了 Macro F1

[Source page 27]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 27

得分为 0.72,MCC 为 0.45。通过生成综合示例,SMOTE 使模型能够学习更 好的决策边界,从而提高整体分类性能。图 7 中的混淆矩阵和 AUC-ROC 曲 线进一步说明了分类器将 Popular 与 Unpopular 应用程序分开的能力得到了提 高,这反映在少数类别的真阳性率更高,AUC 分数为 0.72。

**表 8:使用 MLP 分类器和 SMOTE 进行基于评级的流行度预测的分类性能。**

**图 7:使用 MLP 分类器和 SMOTE 进行基于评分的流行度预测的混淆矩阵和 AUC-ROC 曲线。**

![图 7](articles/a86/images/a86-010.png)

虽然分类结果令人鼓舞,但并不完美。研究结果表明,代码指标对于预测 应用程序的受欢迎程度具有重要意义,但它们不足以单独实现最佳性能。中 等的分类分数表明,这些特征虽然有用,但仅捕获了影响用户感知和参与度 的一部分因素。

RQ1 总结

由于数据存在偏差,回归模型没有学到太多东西,只能围绕平均值进 行预测。因此,我们无法仅从回归结果中得出有关内部指标有用性的 有意义的结论。相比之下,分类模型(尤其是带有 SMOTE 的 MLPCla ssifier)在区分 Popular 和 Unpopular 应用程序方面表现出明显更好的 性能,突出了在问题得到适当框架时内部软件指标的预测价值。

[Source page 28]

28 Md Nahidul Islam Opu et al.

## 4.2 RQ2:内部软件指标可以在多大程度上预测应用程序的下载量?

## 4.2.1 Regression: Predicting the Actual 每年下载量.

正如我们在第 3.2 节中所解释的,DownloadsPerYear 度量是通过标准化年龄对 总下载计数的影响而创建的。在图 8 中,我们在对数刻度中看到 DownloadsPe rYear 的 CDF,其中某些值太高,可以视为异常值。删除这些异常值将有助于 我们更好地理解分布。

**图 8:每年下载量的 CDF。**

![图 8](articles/a86/images/a86-011.png)

我们应用四分位数范围(IQR)方法进行离群值检测,以从数据集中删除 离群值。此方法过滤掉 65 个应用程序,留下 381 个应用程序用于分析(按每 年下载量计算)。图 9 绘制了去除异常值后的 DownloadsPerYear 的 CDF。

接下来,我们有与之前的 RQ 类似的三个功能集。投票特征选择方法确定 了九个关键特征:maxNestedBlocksQty 70类、finalFieldsQty 95、存储、wmc 4 0类、maxNestedBlocksQty 70类、

**图 9:删除异常值后的每年下载量的 CDF。**

![图 9](articles/a86/images/a86-012.png)

[Source page 29]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 29

**表 9:使用三种特征选择策略评估的 DownloadsPerYear 回归量的回归指标(R MSE、MAE、�2):仅大小、手工挑选和投票。粗体值表示每个功能集中的 最佳指标分数。**

Model Size-only Handpicked Voting

RMSE MAE R2 RMSE MAE R2 RMSE MAE R2

MLP 15549.39 8320.82 -0.31 15292.60 8141.81 -0.26 14887.51 7933.33 -0.20 Lasso 13589.72 9876.01 0.00 13957.50 9839.24 -0.05 13031.64 8998.82 0.08 Ridge 13589.72 9876.01 0.00 13981.40 9851.91 -0.06 13030.70 8998.74 0.08 DT 17628.71 11013.86 -0.68 19261.85 12187.56 -1.01 17924.23 10699.23 -0.74 RF 15478.00 10241.84 -0.29 14288.05 10545.20 -0.10 13631.60 9594.51 -0.00 GB 14600.80 9756.98 -0.15 14846.89 10570.74 -0.19 14330.94 9708.88 -0.11

照片/媒体/文件、tryCatchQty max 方法、returnQty 30、lcom 90 和 fanin 20 类 。 有了这些特征集,我们应用了 6 个回归模型。如表 9 所示,所有模型都表 现出较高的误差值和较低的 �2 分数,表明整体预测能力有限。其中,使用投 票功能集的 Ridge 回归模型实现了最低的 RMSE (13,030.70) 和最高的 �2 (0.08 ),在所有指标中提供了最一致的性能。尽管总体结果仍不理想,但由于与其 他模型相比,岭回归具有相对更强的性能和更高的稳定性,因此我们选择岭 回归进行进一步分析。

**图 10 中绝对误差的累积分布函数 (CDF) 显示,对于 60% 的样本,绝对误 差超过 5000,这在每年下载量的背景下非常大。该模型仅对约 5% 的样本实 现了低于 1,000 的绝对预测误差,表明准确的预测很少,总体预测精度较差。**

![图 10](articles/a86/images/a86-002.png)

**图 10:Ridge 回归模型在预测每年下载量时的绝对误差 CDF。**

为了进一步检查模型性能,我们分析了图 11 中真实值与预测值的散点图 。在性能良好的回归模型中,数据点应沿对角线紧密对齐,表明预测准确。 然而如图所示,预测值严重集中在20000以下,

[Source page 30]

30 Md Nahidul Islam Opu et al.

尽管真正的价值跨越了更广泛的范围。这种输出压缩凸显了模型无法捕获每 年下载量的完整变化。这些发现强化了这样的结论:回归模型在仅依赖内部 软件指标时表现不佳。

**图 11:真实每年下载量与预测每年下载量的散点图。**

![图 11](articles/a86/images/a86-003.png)

在之前的研究问题中,由于应用程序评分的分布不均,内部软件指标被证 明对于回归无效。然而,在 DownloadsPerYear 的这个研究问题中,限制源于 另一个问题:目标变量的范围很广(从 0 到超过 65,000),仅涉及 381 个应 用程序,这使得准确的价值预测具有挑战性。内部指标再次未能提供可靠的 回归性能,促使我们将问题重新构建为分类任务。

## 4.2.2 Classification: Predicting Popularity Based on 每年下载量.

我们使用每年下载量作为流行度指标重复了分类实验。根据图9所示的累积分 布函数,我们定义了每年2000次下载的阈值,将DownloadsPerYear ≥ 2000的 应用程序分类为Popular,将低于2000的应用程序分类为Unpopular。 2000 的 阈值几乎将数据集一分为二,其中有 191 个热门应用程序和 190 个不受欢迎 的应用程序。

投票方法选择了五个特征:genreId TOOLS、loc min method、publicFields Qty 90、staticMethodsQty 95 和 Photos/Media/Files。通过三个特征集:仅大小 、手工挑选和投票,我们训练和评估分类模型。由于数据集已经平衡,重采 样技术

[Source page 31]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 31

在这种情况下不需要。表 10 显示了分类结果,其中 MLPClassifier 在投票功能 集上实现了最佳整体性能,具有最高的 MCC (0.37) 和 0.71 的强 AUC。尽管 L ogistic 回归等其他模型在特定功能集上获得了稍高的 AUC 值,但 MLPClassifi er 在投票配置中的所有三个指标中表现出了最平衡的性能。

**表 10:使用三种特征选择策略评估的 DownloadsPerYear 分类器的分类指标( 宏 F1 分数、MCC、AUC):仅大小、手工挑选和投票。粗体值表示每个功能 集中的最佳指标分数。**

Model Size-only Handpicked Voting

Macro F1 MCC AUC Macro F1 MCC AUC Macro F1 MCC AUC

MLP 0.54 0.13 0.54 0.57 0.14 0.57 0.69 0.37 0.71 LR 0.49 0.09 0.47 0.55 0.10 0.59 0.67 0.33 0.72 DT 0.57 0.14 0.57 0.55 0.11 0.55 0.58 0.16 0.58 RF 0.57 0.15 0.57 0.59 0.19 0.64 0.62 0.25 0.65 GB 0.56 0.11 0.58 0.59 0.18 0.60 0.66 0.32 0.70

**表 11 和图 12 分别列出了按类别的性能指标和混淆矩阵。对于“不受欢迎 ”类别,该模型的精度为 0.682,召回率为 0.689,F1 得分为 0.685。同时,对 于“流行”类别,该模型的精度为 0.687,召回率为 0.680,F1 得分为 0.684。 这些结果表明,该模型在两个类别中保持了平衡的性能,这与我们在 RQ1 中 根据评级观察到的受欢迎程度不同。总的来说,这些结果再次证实了内部指 标的有用性。**

**表 11:使用 MLP 分类器进行基于每年下载量的流行度预测的分类性能。**

Class Precision Recall F1-Score Unpopular 0.682 0.689 0.685 Popular 0.687 0.680 0.684

RQ2 总结

使用内部软件指标的回归模型很难准确预测每年的下载量,即使在去 除异常值之后,错误率也很高,�2 值也很低。将任务重新定义为分类 问题,适度提高了性能,MLP 分类器实现了精确度和召回率的平衡, 这表明区分流行和不流行应用程序具有一定的潜力。

[Source page 32]

**图 12:使用 MLP 分类器进行基于每年下载量的流行度预测的混淆矩阵和 AU C-ROC 曲线。**

![图 12](articles/a86/images/a86-004.png)

## 5 讨论

我们对内部软件指标对应用程序流行度的预测能力进行了实证研究,揭示了 有希望的见解和显着的局限性。在解决 RQ1(通过回归预测应用程序评级) 时,我们发现模型的普遍性有限,这反映在较低的 �2 分数上,并且未能捕获 数据中潜在的变异性。然而,当重新构建为分类任务(即区分流行和不流行 的应用程序)时,模型性能得到改善。这些结果表明,内部软件指标在发布 时具有有意义的预测价值。 RQ2 中也出现了类似的模式,它检查了 DownloadsPerYear 指标的预测。

毫不奇怪,软件指标本身并不能完全解释应用程序的受欢迎程度。显然, 非代码因素,例如开发人员声誉、历史表现、应用程序的竞争程度、UI 的可 用性以及营销工作,可能会在塑造流行度结果方面发挥重要作用(Tian 等,2 015)。将这些特征纳入未来的工作中可能会产生更准确、更全面的预测模型 。考虑到非代码因素的潜在影响,令人惊讶的是内部软件指标仍然可以提供 有关应用程序流行度的有价值的见解。从这项研究中可以明显看出,开发组 织在决定产品是否准备好发布时忽视软件指标是不明智的。

## Implications for Practitioners

我们的研究结果表明,不同的内部指标可以为预测应用程序受欢迎程度提供 信号。因此,从业者不仅应该将代码级指标视为可维护性指标,而且还应将 其视为市场表现的潜在预测指标。我们建议软件开发团队系统地将代码质量 监控纳入其开发过程。能够跟踪复杂性、耦合和代码异味的静态分析工具的 集成可以帮助识别可能影响可维护性和用户感知的潜在问题。及早发现

[Source page 33]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 33

此类问题使团队能够实施预防措施,从而提高软件质量和用户满意度,并有 可能避免技术债务(Cai 和 Kazman,2023b)。此外,鼓励从业者探索使用机 器学习和预测分析作为其质量保证策略的一部分。

## Implications for Researchers

从研究的角度来看,我们的研究结果为内部软件指标在预测应用程序流行度 方面的作用提供了有意义的见解。早期研究(El Emam 等人,2001;Herraiz 等人,2007;Gil 和 Lalouche,2017;Scalabrino 等人,2016)将代码大小定 位为软件质量和性能的主要或唯一预测因素,与此相反,我们的研究结果表 明,更广泛的指标也对预测准确性做出了有意义的贡献,特别是当上下文被 认为是最重要的时候(回归与分类),就像还得出了一些其他相关研究的结 论——类级别与方法级别评估(Landman 等人,2014 年;Chowdhury 等人,2 025 年),以及 #revisions 与基于变更大小的评估(Chowdhury 等人,2022 年 )。

这些发现应该鼓励研究社区开发一套更全面的代码度量,并根据不同的上 下文对其进行评估。此外,使用特征选择算法实现的性能改进强调了预测建 模中这一预处理步骤的重要性。这些发现应该会激励未来设计和评估更复杂 的特征选择算法的工作,以进一步提高预测性能。我们还观察到,模型的性 能受到用于解决类别不平衡问题的算法类型的显着影响,这表明强烈需要在 这个方向进行额外的研究。研究人员还可能专注于构建特定类型的模型而不 是通用模型,因为类型类型成为我们两个分类模型中的重要特征。然而,F-D roid 和 Google Play 商店中常见的应用程序数量较少,这对于构建此类模型来 说是一个挑战。

## 5.1 有效性的威胁

我们研究的 external validity 受到我们仅关注 Android 应用程序的限制。因此, 研究结果可能无法推广到 iOS 应用程序。此外,在 Android 生态系统中,我们 只专注于基于 Java 的应用程序,尽管 Kotlin 等其他编程语言也常用于开发 An droid 应用程序。我们无法想象平台或语言的差异会显着影响我们的发现的任 何原因,但它仍然是一个外部威胁。

此外,我们的数据集相对较小,因为我们特别需要 F-Droid 和 Google Play 商店上提供的应用程序。然而,当需要访问源代码和流行度指标时,链接这 两个存储库是最可行的方法(Grano 等人,2017 年;Catolino,2018 年;Copp ola 等人,2019 年)。

Internal validity 可能会受到混杂变量的影响,例如用户评论、营销工作、 定价策略和应用商店等外部事件

[Source page 34]

34 Md Nahidul Islam Opu et al.

促销,在我们的分析中并未完全控制。尽管我们试图收集每个应用程序的最 旧可用版本,目的是在开发的初始阶段预测受欢迎程度,但 F-droid 上可用的 最旧版本可能不是第一个或初始版本。

Construct validity 也带来了挑战,因为“代码质量”和“应用程序流行度 ”的操作定义可能无法完全捕捉它们的概念含义。虽然应用程序受欢迎程度 主要通过下载量和评分来衡量,但用户参与度、收入和保留率等因素可以提 供更全面的视角。同样,依赖特定方法(例如静态代码分析)来衡量代码质 量会带来单一方法偏差的风险,因为替代工具或框架可能会产生不同的见解 。

Conclusion validity 我们的研究受到上述各种威胁的影响。尽管包含流派级 别的功能提供了有价值的见解,但研究结果可能无法完全解释各个应用程序 流派内的差异,这强调需要更精细的分析以更好地理解流派特定的模式。

## 6 结论

本研究调查了内部软件指标和应用程序流行度指标(特别是用户评分和下载 次数)之间的关系。虽然我们的结果表明,仅靠内部软件指标不足以准确预 测评级或年度下载量等连续指标,但当应用程序流行度被重新表述为二元分 类问题时,它们就显示出预测能力。这些发现强调了内部代码度量在理解和 表征软件成功方面的潜在效用。

我们的研究强调了预测建模等技术在增强应用程序成功评估和预测方面的 潜力。这些方法为识别性能的关键决定因素和促进软件开发实践创新提供了 有希望的方向。对于从业者来说,我们的研究结果提倡符合市场需求的可持 续和质量驱动的编码实践。对于研究人员来说,结果肯定了内部软件指标的 相关性,并鼓励进一步探索其在塑造软件结果方面的作用(超越规模)。

总之,这项工作有助于在软件工程和面向市场的评估交叉领域不断发展的 研究,增进我们对技术质量指标如何与竞争市场中的应用程序成功相关的理 解。

参考

Abbes M、Khomh F、Gu ́eh ́eneuc YG、Antonol G (2011) 两种反模式(Blob 和 Spaghetti 代码)对程序理解影响的实证研究。见:2011 年第 15 届欧洲软件维 护和再工程会议,第 181-190 页,DOI 10.1109/CSMR.2011.24,URL https://iee explore.ieee。 org/document/5741260,iSSN:1534-5351

[Source page 35]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 35

Alenezi M、Almomani I (2018) 用于预测 Android 应用程序风险评分的静态代 码指标的实证分析。见:第五届数据挖掘应用国际研讨会,第 84–94 页 Alhej aili A, Blustein J (2022) 关于用户如何选择应用程序的研究。在:人机交互。用 户体验和行为,Springer,Cham,第 3–22 页,DOI 10.1007/978-3-031-05412-9 1,URL https://link.springer.com/chapter/10.1007/978-3-031-05412-9_1,iSSN: 1611-3349 Ali M,Joorabchi ME, Mesbah A (2017) 相同的应用程序,不同的 应用程序商店:比较研究。见:2017 年 IEEE/ACM 第四届移动软件工程与系 统国际会议 (MOBILESoft),第 79-90 页 Alsolai H, Roper M (2020) 用于软件可 维护性预测的机器学习技术的系统文献综述。信息和软件技术 119:106214,D OI 10.1016/j.infsof。 2019.106214,URL https://linkinghub.elsevier.com/retrieve/ pii/ S0950584919302228,页数:25 地点:阿姆斯特丹 出版商:Elsevier Web o f Science ID:WOS:000513290100007 Alves TL, Ypma C, Visser J (2010) 推导来 自基准数据的指标阈值。见:IEEE 国际软件维护会议,第 1-10 页 Aniche M ( 2015) Java 代码度量计算器 (CK)。 URL https://github.com/mauricioaniche/ck/ A pple (2024) 评级和评论概述 - 监控评级和评论 - App Store Connect - 帮助 - Appl e 开发者。网址 https://开发者。 apple.com/help/app-store-connect/monitor- ratin gs-and-reviews/ ratings-and-reviews-overview/ Barbieri MC, Grisci BI, Dorn M (20 24) 针对性能和稳定性的特征选择方法的分析和比较。专家系统与应用程序 24 9:123667,DOI 10.1016/j.eswa.2024.123667,URL https://www. sciencedirect.co m/science/article/pii/S0957417424005335 Basili VR、Briand LC、Melo WL (199 6) 将面向对象的设计指标作为质量指标进行验证。 IEEE 软件工程汇刊 22(10) :751–761 Buse RPL, Weimer WR (2010) 学习代码可读性指标。 IEEE 软件工程 汇刊 36(4):546–558,DOI 10.1109/TSE.2009.70,URL http://ieeexplore.ieee.org/ document/5332232/ Cai Y, Kazman R (2019) DV8:自动化架构分析工具套件。 见:2019 年 IEEE/ACM 国际技术债务会议 (TechDebt),第 53–54 页,DOI 10. 1109/TechDebt.2019.00015,URL https://ieeexplore.ieee。 org/document/8786011 /?arnumber=8786011 Cai Y, Kazman R (2023a) 基于设计规则理论的软件设计分 析和技术债务管理。信息和软件技术 164:107322,DOI 10.1016/j.infsof.2023.1 07322,URL https://linkinghub。 elsevier.com/retrieve/pii/S0950584923001775 C ai Y, Kazman R (2023b) 基于设计规则理论的软件设计分析和技术债务管理。 信息和软件技术 164:107322 Catolino G (2018) 源代码质量是否反映了应用程序 的评级?见:第五届移动软件工程与系统国际会议记录,ACM,瑞典哥德堡 ,第 43-44 页,DOI 10.1145/3197231.3198447,

[Source page 36]

36 Md Nahidul Islam Opu et al.

URL https://dl.acm.org/doi/10.1145/3197231.3198447 Catolino G、Palomba F、 Fontana FA、De Lucia A、Zaidman A、Ferrucci F (2020) 使用代码气味相关信 息改进变更预测模型。实证软件工程 25(1):49–95, DOI 10.1007/s10664-019-097 39-0, URL https://doi.org/10.1007/s10664-019-09739-0 Chawla NV, Bowyer KW, Hall LO, Kegelmeyer WP (2002) SMOTE:合成少数过采样技术。 Journal of Artif icial Intelligence Research 16:321–357,DOI 10.1613/jair.953,URL https://www. jair.org/index.php/jair/article/view/10302 Chidamber SR, Kemerer CF (1994)面向 对象设计的度量套件。 IEEE Transactions on Software Engineering 20(6):476–49 3 Chowdhury S (2025) 好的、坏的和可怕的:从一开始就预测高度容易变化的 源代码方法。 ACM Transactions on Software Engineering and Methodology Cho wdhury S、Holmes R、Zaidman A、Kazman R (2022) 重新审视争论:代码指标 对于衡量维护工作有用吗?经验软件工程 27(6):158,DOI 10.1007/s10664-022-10193-8,URL https://link。 springer.com/10.1007/s10664-022-10193-8 Chowdhu ry S、Uddin G、Hemmati H、Holmes R (2024) 方法级错误预测:问题和承诺 。 ACM 软件工程和方法论汇刊 33(4):1–31,DOI 10.1145/3640331,URL https ://dl.acm.org/doi/10。 1145/3640331,出版商:计算机协会 (ACM) Chowdhury S、Kidwai H、Asaduzzaman M (2025) 我们需要的只是证据:自我承认的技术 债务是否会影响方法级维护?见:2025 年 IEEE/ACM 第 22 届采矿软件存储 库国际会议 (MSR),第 813–825 页 Coppola R、Ardito L、Torchiano M (2019) 描述 Android 应用程序向 kotlin 的过渡:对 f-droid、play store 和 github 的研 究。见:第三届 ACM SIGSOFT 国际应用市场分析研讨会论文集,第 8-14 页 Corral L,Fronza I (2015) 更好的代码打造更好的应用:关于 Android 应用程序 源代码质量和市场成功的研究。见:2015 年第二届 ACM 国际移动软件工程 和系统会议,IEEE,佛罗伦萨,意大利,第 22-32 页,DOI 10.1109/MobileSof t.2015.10,URL https://ieeexplore。 ieee.org/document/7283023 Cruz L、Abreu R 、Lo D (2019) 移动软件开发人员请注意:猜猜看,测试您的应用程序!实证 软件工程 24:2438–2468 Danial A (2021) cloc:1.92。 DOI 10.5281/zenodo.576 0077,网址 https://doi。 org/10.5281/zenodo.5760077 Di Sorbo A、Grano G、Aa ron Visaggio C、Panichella S (2021) 通过用户报告的问题与应用评分的关系来 调查其重要性。 《软件杂志:进化与过程》33(3):e2316 Digirolamo GJ, Hintzm an DL (1997) 第一印象是持久的印象:记忆中重复的首要效应。心理公告与评 论 4(1):121–124,DOI 10.3758/BF03210784,URL https://doi.org/10.3758/BF03 210784

[Source page 37]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 37

El Emam K、Benlarbi S、Goel N、Rai S (2001) 类大小对面向对象度量有效性 的混杂影响。 IEEE 软件工程汇刊 27(7):630–650,DOI 10.1109/32.935855,U RL https://ieeexplore。 ieee.org/document/935855,会议名称:IEEE 软件工程汇 刊 Ferenc R、Ban D、Grosz T、Gyimothy T (2020) 静态、基于度量的错误预测 中的深度学习。阵列 6:100021,DOI 10.1016/j.array。 2020.100021,URL htt ps://linkinghub.elsevier.com/retrieve/pii/S2590005620300060,页数:9 地点:阿 姆斯特丹 出版商:Elsevier Web of Science ID:WOS:001140484600003 Fu B, L in J, Li L, Faloutsos C, Hong J, Sadeh N (2013) 为什么人们讨厌你的应用程序: 理解移动应用程序商店中的用户反馈。见:第 19 届 ACM SIGKDD 国际知识 发现和数据挖掘会议记录,第 1276–1284 页 Gezici B, B ̈ol ̈uc ̈u N, Tarhan A, Can B (2019a) 用户评论的神经情感分析以预测用户评分。见:2019 年第四届计算 机科学与工程国际会议 (UBMK),第 629–634 页 Gezici B、Tarhan A、Chousei noglou O (2019b) 移动软件演化中的内部和外部质量:开源市场的探索性研究 。信息和软件技术 112:178–200 Giger E, D’Ambros M, Pinzger M, Gall HC (20 12) 方法级错误预测。见:2012 年 ACM-IEEE 国际经验软件工程和测量研讨 会论文集,第 171–180 页 Gil JY, Lalouche G (2016) 软件复杂性指标何时毫无 意义? – 断章取义时。 The Journal of Object Technology 15(1):2:1,DOI 10.538 1/jot.2016.15.1.a2,URL http://www.jot.fm/contents/issue_2016_ 01/article2.html Gil Y, Lalouche G (2017) 关于大小和度量有效性之间的相关性。经验软件工程 22(5):2585–2611,DOI 10.1007/s10664-017-9513-5,URL https://doi.org/10.1007 /s10664-017-9513-5 Google (2024) Google Play。 URL https://play.google/intl/en/ comment-posting-policy/ Grano G, Di Sorbo A, Mercaldo F, Visaggio CA, Canfora G, Panichella S (2017) Android 应用程序和用户反馈:软件演进和质量改进的 数据集。见:第二届 ACM SIGSOFT 应用市场分析国际研讨会论文集,ACM ,德国帕德博恩,第 8-11 页,DOI 10.1145/3121264。 3121266,URL https://d l.acm.org/doi/10.1145/3121264.3121266 Gui J、Mcilroy S、Nagappan M、Halfon d WGJ (2015) 广告的真相:软件开发人员移动广告的隐性成本。见:2015 IEE E/ACM 第 37 届 IEEE 软件工程国际会议,第 1 卷,第 100–110 页,DOI 10.1 109/ ICSE.2015.32,URL https://ieeexplore.ieee.org/abstract/document/7194565, iSSN:1558-1225 Harman M、Jia Y、Zhang Y (2012) 应用商店挖掘和分析:应 用商店的 Msr。见:2012 年第 9 届 IEEE 采矿软件存储库 (MSR) 工作会议, 第 108–111 页

[Source page 38]

38 Md Nahidul Islam Opu et al.

Harrand N、Soto-Valero C、Monperrus M、Baudry B (2019) Java 字节码反编译 器的优势和行为怪癖。见:2019 年第 19 届源代码分析与操作 (SCAM) 国际工 作会议,第 92-102 页,DOI 10.1109/SCAM.2019.00019,URL https://ieeexplor e.ieee.org/document/8930870/?arnumber=8930870,iSSN:2470-6892 He B、Xu H、Jin L、Guo G、Chen Y、Weng G (2018) Android 应用内广告实践调查:对 应用开发者的启示。见:IEEE INFOCOM 2018 - IEEE 计算机通信会议,第 24 65–2473 页,DOI 10.1109/ INFOCOM.2018.8486010,URL https://ieeexplore.iee e.org/abstract/ document/8486010 Hecht G、Benomar O、Rouvoy R、Moha N、 Duchien L (2015) 跟踪Android 应用程序的软件质量随着其演变 (t)。见:2015 年第 30 届 IEEE/ACM 国际自动化软件工程 (ASE) 会议,IEEE,第 236–247 页 Herraiz I、Gonzalez-Barahona JM、Robles G (2007) 迈向软件增长的理论模 型。见:第四届国际采矿软件存储库研讨会(MSR’07:ICSE Workshops 200 7),第 21-21 页,DOI 10.1109/MSR.2007.31,URL https://ieeexplore.ieee.org/a bstract/document/4228658,iSSN:2160-1860 Human LJ,Sandstrom GM, Bies anz JC, Dunn EW (2013)《准确的第一印象留下持久的印象:独特的自我他人 一致性对关系发展的长期影响》。社会心理与人格科学 4(4):395–402,DOI 10 .1177/1948550612463735,URL https://doi。 org/10.1177/1948550612463735, 出版商:SAGE Publications Inc Ickin S、Petersen K、Gonzalez-Huerta J (2017) 用户为什么要安装和删除应用程序?一项调查研究。见:软件业务:第八届 国际会议,ICSOB 2017,德国埃森,2017 年 6 月 12-13 日,Proceedings 8,S pringer,第 186–191 页 Iftikhar U, Ali NB, B ̈orstler J, Usman M (2024) 关于源代 码指标与外部质量属性之间联系的三级研究。信息和软件技术 165:107348 Jish a RC, Krishnan R, Vikraman V (2018) 基于用户评级和权限的移动应用程序推荐 。见:2018 年计算、通信和信息学进展国际会议 (ICACCI),第 1000–1005 页 ,DOI 10.1109/ICACCI.2018.8554691,URL https://ieeexplore.ieee。 org/docum ent/8554691/ Karagkiozidou M, Ziakis C, Vlachopoulou M, Kyrkoudis T (2019) 有 效移动应用排名的应用商店优化因素。见:Kavoura A、Kefallonitis E、Giova nis A(编)战略创新营销和旅游,Springer International Publishing,Cham,第 479–486 页,DOI 10.1007/978-3-030-12453-3 54 Khalid H、Shihab E、Nagappa n M、Hassan AE (2015) 移动应用程序用户抱怨什么关于? IEEE Software 32(3 ):70–77,DOI 10.1109/MS.2014.50,URL https://ieeexplore.ieee.org/document/67 62802,会议名称:IEEE Software Khomh F、Di Penta M、Gueheneuc YG (200 9) 代码异味对软件变更倾向影响的探索性研究。见:2009 年第 16 届逆向工程 工作会议,第 75-84 页

[Source page 39]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 39

Khomh F、Penta MD、Gu ́eh ́eneuc YG、Antonol G (2012) 反模式对阶级变化和 故障倾向影响的探索性研究。实证软件工程:国际期刊 17(3):243–275 Kuttal S K, Bai Y, Scott E, Sharma R (2020) 观点争论:移动应用程序用户与开发人员。 国际计算机科学与信息安全杂志 (IJCSIS) 18(6) Landman D、Serebrenik A、Vi nju J (2014) Java 方法大型语料库中 CC 和 SLOC 关系的实证分析。见:2014 I EEE 国际软件维护和演进会议,第 221–230 页,DOI 10.1109/ICSME.2014.44 ,URL https://ieeexplore.ieee.org/document/6976088,iSSN:1063-6773 Li W, H enry S (1993) 预测可维护性的面向对象指标。系统与软件杂志 23(2):111–122 L i Y, Li T, Liu H (2017) 特征选择及其应用的最新进展。知识与信息系统 53(3):5 51–577, DOI 10.1007/ s10115-017-1059-8, URL https://doi.org/10.1007/s10115-01 7-1059-8 Liang T, Chen L, Ying X, Yu PS, Wu J, Cheng Z (2017) 基于特征的移动 应用评分预测矩阵分解。见:2017 年 IEEE 国际网络服务会议 (ICWS),第 26 1–268 页,DOI 10.1109/ICWS.2017.41,URL https://ieeexplore.ieee.org/docume nt/8029770/ Liptrot E、Pearson HA、Montazami A、Dub ́e AK (2024) 为什么选 择这个应用程序?用户评分和应用程序商店排名如何影响教育工作者对教育 应用程序的选择。 Computers & Education 218:105080, DOI 10.1016/j.compedu. 2024.105080, URL https://linkinghub.elsevier.com/retrieve/pii/S036013152400094 0 Liu A, Lefever J, Han Y, Cai Y (2024) 开源中设计反模式的普遍性和严重性计 划——一项大规模研究。信息和软件技术 170:107429,DOI 10.1016/j。 infsof. 2024.107429,URL https://linkinghub.elsevier.com/retrieve/pii/S09505849240003 4X,页数:15 地点:阿姆斯特丹 出版商:Elsevier Web of Science ID:WOS:0 01222153300001 MacCormack A、Rusnak J、Baldwin CY (2006) 探索复杂软件 设计的结构:开源和专有代码的实证研究。 Management Science 52(7):1015–1 030 Mahmood A (2020) 识别应用程序各种因素对 Google Play 应用程序评级的 影响。数据、信息和管理杂志 2(1):15–23,DOI 10.1007/s42488-019-00015-w ,URL https://doi.org/10.1007/s42488-019-00015-w Mashhadi E、Chowdhury S、 Modaberi S、Hemmati H、Uddin G (2024) 使用源代码指标和静态分析进行错 误严重性估计的实证研究。系统与软件杂志 217:112179,DOI 10.1016/j.jss.20 24.112179,URL https://linkinghub.elsevier.com/retrieve/pii/S0164121224002243 McCabe T (1976) 复杂性度量。 IEEE 软件工程汇刊 SE-2(4):308–320,DOI 10. 1109/TSE.1976.233837,URL https://ieeexplore.ieee.org/document/1702388,会 议名称:IEEE 软件工程汇刊

[Source page 40]

40 Md Nahidul Islam Opu et al.

Miller JK、Westerman DL、Lloyd ME (2004) 第一印象会持久吗?探索记忆中 重复的首因效应的普遍性。记忆与认知 32(8):1305–1315, DOI 10.3758/BF0320 6321, URL https: //doi.org/10.3758/BF03206321 Mo R, Cai Y, Kazman R, Xiao L, Feng Q (2016a) 解耦级别:架构维护复杂性的新指标。见:第 38 届软件工程 国际会议论文集,第 499-510 页 Mo R、Cai Y、Kazman R、Xiao L、Feng Q (2 016b) 解耦级别:架构维护复杂性的新指标。见:第 38 届国际软件工程会议 论文集,美国纽约计算机协会,ICSE '16,第 499–510 页,DOI 10.1145/28847 81.2884825,URL https://dl.acm.org/doi/10.1145/2884781.2884825 Mo R, Wei S, Feng Q, Li Z (2022) 方法层面 bug 预测的探索性研究。 Inf Softw Technol 144 (C) Moha N、Gueheneuc YG、Duchien L、Le Meur AF (2010) DECOR:一种规 范和检测代码和设计味道的方法。 IEEE Transactions on Software Engineering 3 6(1):20–36, DOI 10.1109/TSE.2009.50, URL http://ieeexplore.ieee.org/document/5 196681/ Nayebi M, Cho H, Ruhe G (2018) 应用商店挖掘不足以改进应用程序。 Empirical Software Engineering 23:2764–2794 Noei E, Syer MD, Zou Y, Hassan A E, Keivanloo I (2017) 移动设备属性与 Android 应用程序用户感知质量之间关系 的研究。经验软件工程 22(6):3088–3116,DOI 10.1007/s10664-017-9507-3,U RL http://link.springer.com/10.1007/s10664-017-9507-3 Olague HM、Etzkorn LH 、Gholston S、Quattlebaum S (2007)对三个软件度量套件进行实证验证,以预 测使用高度迭代或敏捷的软件开发流程开发的面向对象类的故障倾向。 IEEE Transactions on software Engineering 33(6):402–419 Palomba F, Zanoni M, Fontan a FA, De Lucia A, Oliveto R (2016) Smells Like Teen Spirit: Improving Bug Predic tion Performance using the Intensity of Code Smells。见:2016 年 IEEE 软件维护 和演进国际会议 (ICSME),第 244–255 页,DOI 10.1109/ICSME.2016.27,UR L https://ieeexplore.ieee.org/abstract/document/7816471 Palomba F、Di Nucci D、 Panichella A、Zaidman A、De Lucia A (2017a) 轻量级检测 Android 特定代码气 味:aDoctor 项目。见:2017 年 IEEE 第 24 届软件分析、演化和再工程国际会 议 (SANER),IEEE,奥地利克拉根福,第 487–491 页,DOI 10.1109/SANER. 2017。 7884659,URL http://ieeexplore.ieee.org/document/7884659/ Palomba F、 Zanoni M、Fontana FA、De Lucia A、Oliveto R (2017b) 建立气味感知错误预 测模型。 IEEE Transactions on Software Engineering 45(2):194–218 Palomba F, Bavota G, Penta MD, Fasano F, Oliveto R, Lucia AD (2018) 关于代码异味的扩散 性及其对可维护性的影响:大规模实证调查。经验软件工程 23(3):1188–1221 ,DOI 10.1007/s10664-017-9535-z,URL https://doi.org/10.1007/s10664-017-953 5-z

[Source page 41]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 41

Palomba F、Zanoni M、Fontana FA、De Lucia A、Oliveto R (2019) 迈向气味感 知错误预测模型。 IEEE 软件工程汇刊 45(2):194–218,DOI 10.1109/TSE.2017. 2770122,URL https://ieeexplore。 ieee.org/document/8097044/ Pascarella L、Pal omba F、Bacchelli A (2020) 关于方法级错误预测的性能:负面结果。系统与 软件杂志 161:110493,DOI 10。1016/j.jss.2019.110493,URL https://www.sci encedirect.com/science/article/pii/S0164121219302675 Pedregosa F,Varoquaux G ,Gramfort A,Michel V,Thirion B,Grisel O,Blondel M, Prettenhofer P、 Weiss R、Dubourg V、Vanderplas J、Passos A、Cournapeau D、Brucher M、Pe rrot M、Duchesnay E (2011) Scikit-learn:Python 中的机器学习。 Journal of Ma chine Learning Research 12:2825–2830 Rachow P, Riebisch M (2022) 用于管理架 构技术债务的架构气味知识库。见:国际技术债务会议记录,计算机协会, 美国纽约州纽约市,TechDebt ’22,第 1–10 页,DOI 10.1145/3524843.35280 92,URL https://dl.acm。 org/doi/10.1145/3524843.3528092 Radjenovi ́c D, Heriˇc ko M, Torkar R, ˇZivkoviˇc A (2013) 软件故障预测指标:系统文献综述。信息和 软件技术 55(8):1397–1418,DOI 10.1016/j.infsof.2013.02.009,URL https://ww w. sciencedirect.com/science/article/pii/S0950584913000426 Rahman A、Pradhan P、Partho A、Williams L (2017) 使用静态代码指标预测 Android 应用程序安全 和隐私风险。见:2017 IEEE/ACM 第四届移动软件工程和系统国际会议 (MO BILESoft),第 149–153 页 Ruiz IJM、Nagappan M、Adams B、Berger T、Dien st S、Hassan AE (2015) 检查移动应用商店中使用的评级系统。 Ieee Software 3 3(6):86–92 Sarro F、Harman M、Jia Y、Zhang Y (2018) 可以仅使用应用程序功 能来预测客户评级反应。见:2018 年 IEEE 第 26 届国际需求工程会议 (RE), IEEE,班夫,AB,第 76–87 页,DOI 10.1109/RE.2018。 00018,URL https://i eeexplore.ieee.org/document/8491125/ Scalabrino S、Linares-V ́asquez M、Poshyv anyk D、Oliveto R (2016) 使用文本特征提高代码可读性模型。见:2016 年 IE EE 第 24 届程序理解国际会议 (ICPC),第 1-10 页,DOI 10.1109/ICPC.2016。 7503707,URL https://ieeexplore.ieee.org/document/7503707 Sethi K、Cai Y、W ong S、Garcia A、Sant’Anna C (2009) 从回顾到展望:从软件架构评估模块 化和稳定性。见:2009 年 IEEE/IFIP 软件架构联合工作会议和欧洲软件架构 会议,第 269-272 页 Sharma T、Mishra P、Tiwari R (2016) Designite:软件设 计质量评估工具。见:第一届将建筑设计思维融入开发人员日常活动国际研 讨会论文集,ACM,德克萨斯州奥斯汀,第 1-4 页,DOI 10.1145/2896935.28 96938,URL https://dl.acm.org/doi/10.1145/2896935.2896938 Shatnawi R, Li W ( 2008) 软件度量在识别发布后软件演化过程中容易出错的类方面的有效性。系 统与杂志

[Source page 42]

42 Md Nahidul Islam Opu et al.

software 81(11):1868–1882 Shepperd M (1988) 对圈复杂度作为软件度量的批 评。软件工程杂志 3(2):30–36,DOI 10.1049/sej.1988.0003,URL https://doi.org /10。 1049/sej.1988.0003 Singh Y、Kaur A、Malhotra R (2010) 用于预测故障倾 向模型的面向对象指标的实证验证。软件质量期刊 18:3–35 SonarQube (2023) SonarQube 概述 - 2023 年 10 月。URL https://sonarsource.navattic.com/kdq70t3x Spadini D、Palomba F、Zaidman A、Bruntink M、Bacchelli A (2018) 关于测试 气味与软件代码质量的关系。见:2018 年 IEEE 软件维护和演进国际会议 (IC SME),第 1–12 页,DOI 10.1109/ICSME.2018.00010,URL https://ieeexplore.ie ee.org/document/8529832,iSSN:2576-3148 Syer MD、Nagappan M、Adams B 、Hassan AE (2015)研究源代码质量与移动平台依赖之间的关系。软件质量期 刊 23(3):485–508,DOI 10.1007/s11219-014-9238-2,URL http://link。 springer. com/10.1007/s11219-014-9238-2 Tian Y, Nagappan M, Lo D, Hassan AE (2015) 高 评价应用程序有哪些特征?免费 Android 应用程序的案例研究。见:2015 年 I EEE 软件维护与演进国际会议 (ICSME),第 301–310 页 Wang R、Wang Z、T ang B、Zhao L、Wang L (2020) SmartPI:从用户评论中了解 Android 应用程序 的权限含义。 IEEE Transactions on MobileComputing 19(12):2933–2945,DOI 10.1109/TMC.2019.2934441,URL https://ieeexplore.ieee.org/document/8798713 Yamashita A, Moonen L (2013) 探索气味间关系对软件可维护性的影响:一项 实证研究。见:2013 年第 35 届软件工程国际会议 (ICSE),第 682–691 页,D OI 10.1109/ICSE.2013.6606614,URL https://ieeexplore.ieee.org/document/66066 14,iSSN:1558-1225 You G、Kim G、Cho Sj、Han H (2021) 比较Android 中 的优化、混淆和反混淆工具研究。 Journal of Internet Services and Information S ecurity 11(1):2–15, DOI 10.22667/JISIS.2021.02.28.002, URL https://doi.org/10.22 667/JISIS.2021.02.28.002 Zeng Y, Chen J, Shang W, Chen TH (2019) 研究移动应 用程序中日志记录实践的特征:案例研究f-机器人。实证软件工程 24:3394–34 34 张 F、Mockus A、Zou Y、Khomh F、Hassan AE (2013) 上下文如何影响软 件可维护性指标的分布?见:IEEE 国际软件维护会议,第 350–359 页 张 X、 周 Y、朱 C (2017) 不良设计对缺陷倾向影响的实证研究。见:2017 年软件分 析、测试和演化国际会议 (SATE),第 1-9 页 张 Y、葛 C、刘 H、郑 K (2024) 基于监督学习模型的代码气味检测:一项调查。神经计算 565:127014,DOI 10.1016/j。 neucom.2023.127014,网址 https://linkinghub.elsevier.com/retrieve/pi i/S0925231223011372

[Source page 43]

Moderately Mighty: App Popularity Prediction with Internal Software Metrics 43

郑 A,Casari A (2018) 机器学习的特征工程:数据科学家的原理和技术。 “ 奥莱利媒体公司” Zhu W, Proksch S, German DM, Godfrey MW, Li L, McIntosh S (2024) 什么是应用商店?软件工程的视角。经验软件工程 29(1):35,DOI 10. 1007/s10664-023-10362-3,URL https://link.springer。 com/10.1007/s10664-023-10362-3
