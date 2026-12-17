# 如何量化可扩展性

### 通用可扩展性定律（USL）

*模型的目的不是拟合数据，而是把问题问得更清楚。* ——[Sam Karlin](http://www-history.mcs.st-and.ac.uk/Biographies/Karlin.html)

本页是为了补充我的《Guerrilla Capacity Planning》书 [Gunther 2007] 中的以下章节：

**第 4 章：Scalability: A Quantitative Approach**

**第 5 章：Evaluating Scalability Parameters**

**第 6 章：Software Scalability**

以及我的培训课程 [Guerrilla Capacity and Performance: From Counters to Containers and Clouds](http://www.perfdynamics.com/Classes/Outlines/guerilla.html) 的相关讲义（见[课程安排页](http://www.perfdynamics.com/Classes/schedule.html)）。它也是对我所讲的 **USL 方法论**的一个快速概览，包括该书出版以来的**最新进展**，比如：

1.  把 USL 应用于[分布式系统](https://www.youtube.com/watch?v=cuieNj3NrZ8&index=3&list=PLtwryQsokeGLInZuCvpXYG4REbUTi5iLC&t=3s&frags=pl,wn)
2.  USL 的[三参数版本](https://speakerdeck.com/drqz/the-data-analytics-of-application-scaling-and-why-there-are-no-giants)
3.  Hadoop 中的[超线性扩展](http://queue.acm.org/detail.cfm?id=2789974)

我 [1993 年的原始论文](http://www.perfdynamics.com/Papers/njgCMG93.pdf) 以「super serial」模型之名提出了 USL，因为当时我把它看作 Amdahl 定律中串行比例概念的延伸。把它作为统计回归模型使用、并扩展到三个参数的想法，是很久以后才有的。

```
1  Universal Scalability Law (USL)
    1.1  The Scalability Model
    1.2  The Three Cs: Concurrency, Contention and Coherency
    1.3  Theoretical Justification
        1.3.1  Theorem (Amdahl's Law)
        1.3.2  Theorem (Universal Scalability Law)
    1.4  Applicability
2  How to Use It
    2.1  Virtual load testing
    2.2  Detecting bad measurements
    2.3  Performance heuristics
    2.4  Performance diagnostics
    2.5  Production environments
    2.6  Scalability Zones
    2.7  My Blog
3  Tools for Using USL
    3.1  Excel Spreadsheet
    3.2  OpenOffice Spreadsheet
    3.3  R Packages and Scripts
4  Presentations
    4.1  DSconf 2019
    4.2  ACM 2018
    4.3  ACM 2015
    4.4  Usenix LISA 2014
    4.5  Hotsos 2011
    4.6  Surge 2010
    4.7  Velocity 2010
    4.8  Ignite! 2009
5  Bibliography
```

## 1  通用可扩展性定律（USL）

*通用可扩展性定律*（Universal Scalability Law，USL）的原始推导发表于 1993 年的 CMG 会议 [Gunther 1993]。它用于并行处理性能的简要论述（当时叫*超串行模型*）见我的第一本书第 6 章和第 14 章 [Gunther 1998]。更完整的推导与示例应用见我的 GCaP 书第 4-6 章 [Gunther 2007]。支撑性的数学定理（见 1.3 节）发表在参考书目中引用的论文里（见第 5 节）。你应该理解 USL 的理由包括：

1.  很多人使用「可扩展性」一词时并没有明确定义它，更不用说定量定义了。计算机系统的可扩展性必须被量化。如果你无法量化它，你就无法保证它。*计算扩展的通用定律*提供了这种量化。
2.  应用排队论模型（无论解析还是仿真）的最大障碍之一，是应用内部服务时间难以捉摸。性能模型中的每个排队设施都需要一个服务时间作为输入参数。没有模型中恰当的队列，吞吐、响应时间这类系统性能指标就无法预测。USL 绕过了整个问题——它不要求任何低层服务时间的测量作为输入。

### 1.1  可扩展性模型

定义给定负载 N 下的系统吞吐 X(N)，**USL（通用可扩展性定律）**中蕴含的基本扩展效应可以示意如下：

**A. 同样的投入产出** α = 0, β = 0

![](articles/a67/images/a67-001.png)

**B. 共享资源的代价** α > 0, β = 0

![](articles/a67/images/a67-002.png)

**C. 竞争的收益递减** α >> 0, β = 0

![](articles/a67/images/a67-003.png)

**D. 一致性的负收益** α >> 0, β > 0

![](articles/a67/images/a67-004.png)

这些效应可以合成一个方程，即**可扩展性模型** USL。出现在我的[《Guerrilla Capacity Planning》](http://www.perfdynamics.com/books.html)里的 USL 版本是

*C(N) = N / (1 + α(N − 1) + βN(N − 1))* (1)

其中 C(N) = X(N) / X(1) 是每增加一档施加负载 N 时的**相对容量**或**归一化吞吐**。反过来，任何吞吐值，*包括尚未测得的*，都可以用 C(N) 表示为

*X(N) = C(N) · X(1)* (2)

方程 (1) 的一个小缺点是它需要知道 X(1) 的值来做归一化。然而很多时候我们并不知道 X(1)，因为它没被测过或因某种原因测不了。这时 X(1) 必须通过插值已有数据来**估计**。方程 (1) 的一个推广在 (1) 的分子里引入**第三个建模参数** γ，于是

*X(N) = γ N / (1 + α(N − 1) + βN(N − 1))* (3)

注意方程 (3) 的左边现在是 X(N)（绝对吞吐），而不是 C(N)（相对容量）。这样改的理由见我的博文 [Gunther 2018]。这个做法的好处是让 USL 更容易应用于已有数据，因为对 X(1) 的估计被并入了原本就用来估计 α、β 参数的同一个统计回归过程。所施加的负载既可以由 N 个虚拟用户产生（例如负载测试工具 [LoadRunner](https://en.wikipedia.org/wiki/LoadRunner)），也可以是生产平台上的真实用户。在并行处理文献里，常用**归一化执行时间** S(N) = T(1)/T(N)，即**加速比**（speedup），来代替相对容量 C(N)，两者是对偶表示。

### 1.2  三个 C：并发、竞争与一致性

方程 (3) 中的三个系数 α、β、γ 可以分别对应*三个 C* [Gunther 2018,SF ACM 2018]：

1.  **CONCURRENCY（并发）**或理想并行（比例系数为 γ），它也可以解释为：
    1.  线性上升的扩展对应的斜率，即图 A 中 α = β = 0 时的直线 X(N) = γ N
    2.  单个负载生成器能达到的最大吞吐，即 X(1) = γ
2.  **CONTENTION（竞争）**（比例系数 α），源于对共享资源的等待或**排队**
3.  **COHERENCY（一致性）**或数据一致性（比例系数 β），源于数据在**分布式**资源之间通过**点对点交换**变得一致或缓存一致所带来的延迟

注：当 β = 0 且 γ = 1 时，方程 (3) 退化为 **Amdahl 定律**。见 1.3.1 节。

自变量 N 可以表示：

**软件可扩展性：**
此时，在固定的硬件配置上增加用户数或负载生成器数 N。这种情况下用户数是自变量，而处理器配置在用户负载测量范围内保持不变。这是负载测试环境中最常见的情形，常用工具如 [LoadRunner](https://en.wikipedia.org/wiki/LoadRunner) 或 [Apache JMeter](http://jmeter.apache.org/)。

**硬件可扩展性：**
此时，在硬件配置中增加物理处理器数 N，同时保持每处理器的用户负载不变。这种情况下假设每处理器执行的用户数（例如每处理器 100 用户）对每个新增处理器都相同。比如在 32 处理器的平台上，你会对测试平台施加 N = 3200 用户的负载。

方程 (3) 告诉我们，硬件可扩展性和应用可扩展性是同一枚硬币的两面：这一点普遍没被认识到。β 非零意味着测得的吞吐出现倒退，即随负载或平台配置增加而下降。

> 注：使用方程 (3) 的目的**不是**得到一条穿过每个数据点的曲线。那叫曲线拟合，是图形美工用样条干的事。如 von Neumann 所说：「给我 4 个参数，我能拟合一头大象。给我 5 个，我能让它的鼻子摆动！」（至少我只有 2 个）

方程 (3) 拟合出的系数进而给出情形 D 中最大可扩展性出现的用户负载估计：

*N_max = √((1 − α) / β)* (4)

注意 γ 参数在方程 (4) 里不起作用。因为它定位的是 USL 曲线上最大值在 x 轴上的位置，而 γ 缩放的是 y 轴数值。相应的最大吞吐 X_max 由把 N_max 代入方程 (3) 得到：

*X_max = X(N_max)* (5)

上面图 B 和 C 中的可扩展性轮廓对应 β = 0，这意味着 N_max 出现在无穷远处。换句话说，可扩展性曲线只是趋近 1/α 这个**上限**（图中水平虚线）。见 [GCAP 书](http://www.perfdynamics.com/iBook/gcap.html)第 6 章*Software Scalability*。

### 1.3  理论依据

下面的定理为把同一个 USL 方程 (3) 同时用于**硬件**和**软件**系统提供了依据：

#### 1.3.1  定理（Amdahl 定律）

与 Amdahl 定律有一个类比，它也可以从排队论角度解释 [Gunther 2002]：

> *并行加速比的 Amdahl 定律，等价于多处理器机器维修工模型中吞吐的同步排队上界。*

#### 1.3.2  定理（通用可扩展性定律）

> *USL 等价于多处理器的线性负载相关机器维修工模型中吞吐的同步排队上界。*

证明见 [Gunther 2008]。因此 Amdahl 定律被 USL 包含，因为它对应 β = 0 的情形。Amdahl 定律和 USL 都属于一类叫做[有理函数](http://mathworld.wolfram.com/RationalFunction.html)的数学函数。此外，这些定理已用**事件驱动仿真**做过实验确认 [HoltGun 2008]。换言之，整个用 USL 量化可扩展性的方法，建立在根本稳固的*物理*基础之上。

### 1.4  适用范围

这个模型适用面很广，包括：

-   像 LoadRunner 和 JMeter 这样的负载测试工具。见 2.1 节。
-   对磁盘阵列、SAN 和多核处理器的建模。
-   对分布式应用软件的建模，比如 Hadoop。（见 4.3 节）
-   能解释内存抖动、缓存未命中延迟等效应。

这就是它被称为*通用*的原因。

## 2  如何使用它

本节给出一些 USL 应用方式的建议。

### 2.1  虚拟负载测试

方程 (3) 中的 USL 让你取一组稀疏的负载测量——至少**半打**数据点——并据此确定你的应用在超出测试实验室所能产生的大用户负载下会如何扩展。这全都可以在 Excel 或 OpenOffice 这类电子表格工具里做。

![](articles/a67/images/a67-005.gif)

### 2.2  检测坏测量

方程 (3) 不是水晶球。它无法预知测量开始出错或内在的病理现象。当数据偏离模型时，并不自动说明模型错了。你需要停下来测量，找出原因。

### 2.3  性能启发式

α 和 β 参数的相对大小分别告诉你，是竞争效应还是一致性效应在为糟糕的可扩展性负责。

### 2.4  性能诊断

让 (3) 易于应用的特点，也限制了它的诊断能力。如果参数值很差，你无法用它告诉你该修什么。所有信息确实都在里面，但被压缩进了那两个小参数的值里。不过，其他人——比如应用开发者（写代码的人）、系统架构师——一旦通用定律告诉他们需要去找问题，他们可能很容易就识别出来。

### 2.5  生产环境

把 USL 应用于从[生产环境](http://perfdynamics.blogspot.com/2008/08/applying-usl-model-to-multivalued-data.html)采集的[混合工作负载](http://perfdynamics.blogspot.com/2009/04/assessing-usl-scalability-with-mixed.html)性能数据，是一个当前的[研究](http://groups.google.ch/group/usl4prodora)领域。主要问题在于确定合适的**自变量**，比如 N 个用户或进程，而不是利用率 ρ(N) 这类因变量。然后你只需要作为**因变量**的 X(N) 数据来做回归。这些 X(N) 值应取自测量窗口内采集的数据，窗口内尽可能少的大瞬态效应，即接近稳态。从那里开始，一切都应按第 2 节所述的常规流程进行。

### 2.6  可扩展性区域

2008 年，我提出了*可扩展性区域*（scalability zones）的概念 [HoltGun 2008]。其思路是：不只考虑对数据点做一条简单曲线拟合，而是让数据落在若干区域内，区域边界由*一组*拟合出的可扩展性曲线定义。这些边界定义了如下所示的*区域*。而且这些区域可以直接与排队效应相对应，这对想调整代码以提升性能的应用开发者可能极有帮助。

![](articles/a67/images/a67-006.png)

这个例子里，图展示了 WebSphere MQ V6.0 非持久化 2KB 消息的实测可扩展性（点，单位为 Rnd Trips/sec）随驱动应用数（Apps）增加的变化。数据（点）所穿越的彩色区域，指示了在大约 N=15 个 App 以上时应对可扩展性明显丧失的那种同步排队效应。

### 2.7  我的博客

关于使用 USL 的各种细微之处，见[我的博文](http://perfdynamics.blogspot.com/search?q=USL)及相关评论。

## 3  使用 USL 的工具

已有一些工具可用于把 USL 模型应用于估计**硬件**（p）和**软件**（N）可扩展性。它们与我在 [Guerrilla Capacity Planning](http://www.perfdynamics.com/Classes/Outlines/guerilla.html) 和 [Guerrilla Data Analysis Techniques](http://www.perfdynamics.com/Classes/Outlines/gdata.html) [课程](http://www.perfdynamics.com/Classes/schedule.html)里用的工具相同。多数人大概会发现从 Excel（见 3.1 节）或 OpenOffice（见 3.2 节）电子表格开始比较方便。不过，对于正经的容量与性能分析，要当心这些工具的潜在数值精度问题。统计和编程背景更强的人，可能会觉得 3.3 节列出的 R 包更合适。

### 3.1  Excel 电子表格

Excel 表格 [USLcalc.xls](http://www.perfdynamics.com/Classes/Materials/USLcalc.xls)。

> 注意这个 Excel 文件包含的是《Guerrilla Capacity Planning》[书](http://www.perfdynamics.com/iBook/gcap.html)中所载 USL 方程重新组织后的版本：
>
> 1.  当前的**硬件**方程 (5.1)，使用标为 σ 和 κ 的系数。
> 2.  当前的**软件**方程 (6.7)，使用标为 α 和 β 的系数。
>
> USL 新旧版本之间的差别，与系数在 USL 方程中的引入方式有关，因此也关系到如何从 Excel 里的拟合参数 **a** 和 **b** 计算它们。这只适用于 Excel 版的 USL，那里需要做一次反转变换，因为 Excel 默认无法拟合有理函数。R 和 Mathematica 之类的工具没有这个限制。

### 3.2  OpenOffice 电子表格

USLcalc.xls 的 OpenOffice 版本 [USLcalc.ods](http://www.perfdynamics.com/Classes/Materials/USLcalc.ods)，由一位 [GCaP](http://www.perfdynamics.com/Classes/Outlines/guerilla.html) 游击队员友情提供。它弥补了 ODS 缺少多项式拟合例程的问题。

### 3.3  R 包与脚本

1.  R 脚本 [USLcalc.r](http://www.perfdynamics.com/Classes/Materials/USLcalc.r) 使用 nls() 函数对 USL 模型做非线性回归（2009）。
2.  Stefan Moeding 的 CRAN 包 [USL: Analyze system scalability with the Universal Scalability Law](http://cran.r-project.org/web/packages/usl/index.html)（2013）。
    在 R 控制台用命令 install.packages("usl") 安装。
3.  Paul Puglia 的 RForge 包 [SATK: Scalability Analysis Toolkit](https://r-forge.r-project.org/projects/satk/)（2013）。
    在 R 控制台用命令 install.packages("SATK", repos="http://R-Forge.R-project.org") 安装。
4.  示例数据集见 [USLcalc-data.txt](http://www.perfdynamics.com/Classes/Materials/USLcalc-data.txt)。

如果还没装 [R 软件](http://cran.cnr.Berkeley.edu/)，去下载一个。

## 4  演讲

下面是我演示 USL 如何应用的演讲与出版物列表。

### 4.1  DSconf 2019

Distributed Systems Conference，印度浦那，2019 年 2 月 16 日

> **把通用可扩展性定律应用于分布式系统** 我最初提出通用可扩展性定律（USL）时，背景是紧耦合的 Unix 多处理器 [Gunther 1993]，这导致 USL 中串行竞争项与数据一致性项之间存在固有依赖，即没有竞争就没有一致性代价。十年后我意识到，如果去掉这个依赖，USL 对分布式集群会有更广的适用性 [Gunther 2007]。本次演讲中我会展示最新版本 USL（三个参数 α、β、γ）如何作为一个统计回归模型应用于各种大规模分布式系统——Hadoop、Zookeeper、Sirius、AWS 云和 Avalanche DLT——以数值化的并发、竞争和一致性值来量化它们的可扩展性。

[视频](https://www.youtube.com/watch?v=cuieNj3NrZ8&index=3&list=PLtwryQsokeGLInZuCvpXYG4REbUTi5iLC&t=3s&frags=pl,wn)

### 4.2  ACM 2018

San Francisco Bay ACM Chapter，2018 年 11 月 14 日

> **应用扩展的数据分析，以及为什么没有巨人** 就像《杰克与魔豆》里 30 英尺高的巨人一样，关于应用可扩展性的神话和谬误也比比皆是。许多博文把一些性能数据画成时间序列图，除此之外只给出定性分析。本演讲意在纠正这一点，向你展示如何*量化*可扩展性。时间序列不足以评估云服务的成本效益和其他可扩展性取舍。在回顾了巨人们所受的非线性约束之后，我们把类似的非线性数据分析技术用于确定那些知名应用的通用的可扩展性约束，比如 MySQL、Memcache、NGINX、Zookeeper 和 Amazon AWS。

[视频](https://www.youtube.com/watch?time_continue=1&v=lMPbhEsVviw)

### 4.3  ACM 2015

Comm. ACM，第 58 卷第 4 期，第 46-55 页，2015

> **Hadoop 的超线性可扩展性** [Hadoop 2015] 「我们经常看到超过 100% 的加速效率！」——这是对「任何东西的百分比都不可能超过 100%」这一善意提醒的反击。这只是软件工程师们在一场关于如何用加速比指标量化计算机系统可扩展性的演讲中发出的第一炮。在不同场合、后来的多次活动中，这种反驳似乎壮大成了大合唱：不仅超线性加速比普遍可见，而且过去 20 年用来量化可扩展性的模型——通用可扩展性定律（USL）——在应用于超线性加速比数据时也失效了。确实，超线性加速比是一种真实现象，随着新应用部署到分布式架构上，可以预期它在实践中会更频繁地出现。然而正如这里用 Hadoop MapReduce 所演示的，USL 不仅能够以一种出奇简单的方式容纳超线性加速比，还揭示了超线性虽然诱人，却像永动机一样是幻象。

[ACM Queue](http://queue.acm.org/detail.cfm?id=2789974) [CACM 上的视频](http://cacm.acm.org/magazines/2015/4/184695-hadoop-superlinear-scalability/abstract)

### 4.4  Usenix LISA 2014

西雅图，2014 年 11 月 9-14 日

> **给你的服务器加码与回本陷阱** 作为 IT 管理的一部分，系统管理员和运维经理需要为服务器和集群定容以满足应用性能目标，无论私有基础设施还是公有云。本演讲中我会先建立一个分析框架，能够量化线性、次线性和负可扩展性。这个框架很容易放进 Google Docs 或 R。然后详细给出若干例子，包括 PostgreSQL、Memcached、Varnish 和 Amazon EC2 的可扩展性。还会用同一框架考察较少为人知的超线性现象。超线性扩展意味着取得的性能超出可用容量所能支撑的水平。

[幻灯片与视频](https://www.usenix.org/conference/lisa14/conference-program/presentation/gunther)

### 4.5  Hotsos 2011

[Hotsos ORACLE 性能研讨会](http://www.hotsos.com/sym11/sym_speakers_gunther.html)，得州欧文市，2011 年 3 月 6-10 日

> **Brooks、厨师与响应时间可扩展性** 要成功扩展数据库以满足服务级别目标（SLO），需要把标准的 Oracle 性能数据转换成适合做成本效益比较的形式，否则你大概只能在暗中摸索，或者干脆依赖别人的可扩展性配方。建立方便的成本效益比较，正是*通用可扩展性定律*（USL）的目的，我此前以事务吞吐测量作为合适的性能指标做过介绍。但 Oracle 的 AWR 和 OWI 数据很大程度上基于响应时间指标而非吞吐指标。本演讲中我会展示 USL 如何应用于响应时间数据。一个令人惊讶的结果是，USL 包含了 Brooks 定律，它本质上是老话「厨师太多」的一个变体：在最后一刻多雇厨师来保证饭菜按时做好，反而可能让准备时间更长。从 USL 的角度看，这种延迟膨胀来自厨房里两种独特的交互：集体会议，以及资深厨师和新手厨师之间的私下交流。把厨师换成 Oracle 的*平均活动会话数*（AAS），类似的响应时间膨胀同样会影响你的数据库 SLO。USL 以数值方式揭示这种效应，便于分析。我会用把 USL 应用于 Oracle 性能数据的例子来考察 Brooks 定律以及延迟、等待、平均、响应时间百分位等底层概念。

[演讲幻灯片](https://speakerdeck.com/drqz/brooks-cooks-and-response-time-scalability)（PDF）

### 4.6  Surge 2010

[Surge 2010：可扩展性与性能大会](http://omniti.com/surge/2010)，马里兰州巴尔的摩，2010 年 9 月 30 日-10 月 1 日

> **量化可扩展性 FTW** 你大概已经收集了性能数据，但数据不等于信息。成功的可扩展性需要转换你的数据，从而能量化任何架构决策的成本效益。换言之：
>
> *测量 + 模型 == 信息*
>
> 所以，单有测量只是一半故事；你需要一种转换数据的方法。本演讲中我会展示我开发并成功应用于大型网站和软件栈应用的一种方法，用来量化所提议扩展策略的收益。你不量化自己的可扩展性到什么程度，就冒着得到 WTF 而不是 FTW 的风险。

[演讲者名单](http://omniti.com/surge/2010/speakers/neil-gunther)

### 4.7  Velocity 2010

[被接收](http://en.oreilly.com/velocity2010/public/schedule/detail/13046)的标题与摘要：

> **Memcached 及其伙伴中隐藏的可扩展性陷阱^\*^** *Neil Gunther*（Performance Dynamics）、*Shanti Subramanyam*（Oracle USA）、*Stefan Parvu*（Oracle Finland） 多数 Web 部署已在每一层都标准化为横向扩展：web、应用、缓存和数据库，都用便宜、现成的白盒机。在这种做法下，对 memcached 或整套 LAMP 栈这类服务器应用的纵向可扩展性并没有真正的期待。但新一代多核处理器提供了高度并发的可扩展潜力，此时再忽视它们因 web 栈线程级可扩展性差而未被充分利用，已不再划算。本次会议中我们会展示如何用通用可扩展性定律（USL）量化可扩展性，并把它应用到从一个 memcached 基准测试采集的真实性能数据上。作为我们技术的一个副产品，你会看到 USL 如何同时指出提升 web 应用可扩展性最重要的调优机会。

\* 这项工作是我们中有两位（S.S. 和 S.P.）受雇于 Sun Microsystems、在其被 Oracle 收购之前完成的。引用格式：

> N. J. Gunther, S. Subramanyam, and S. Parvu. "Hidden Scalability Gotchas in Memcached and Friends." In VELOCITY Web Performance and Operations Conference, Santa Clara, California, O'Reilly, June, 22-24 2010.
> <http://velocityconf.com/velocity2010/public/schedule/detail/13046>

[演讲幻灯片](http://assets.en.oreilly.com/1/event/44/Hidden%20Scalability%20Gotchas%20in%20Memcached%20and%20Friends%20Presentation.pdf)（PDF）[博文](http://perfdynamics.blogspot.com/2010/03/memcached-scalability-at-velocity-2010.html)讲被 Velocity 2010 大会 Web Ops 分场接收这件事。[我的会议回顾](http://perfdynamics.blogspot.com/2010/06/velocity-2010-after-math-glow.html)。

### 4.8  Ignite! 2009

[Ignite! Velocity（圣何塞）](http://upcoming.yahoo.com/event/2808278/)。

> **给数学脑袋讲可扩展性：怎么在几张电子表格之间搞定** 为什么没有像《[杰克与魔豆](http://www.surlalunefairytales.com/illustrations/jackbeanstalk/images/lee_beanstalk1.jpg)》里那样 30 英尺高的巨人？为什么也没有 2000 英尺(?)的豆茎？工程的重量-强度模型告诉我们，它们的可扩展性会到达临界点，然后两者都会垮塌。你的网站能扩展到多大才会崩？你怎么知道？你能证明吗？单有测量**不够**。你怎么知道那些数据是对的？你两者都需要：*数据 + 模型 == 洞见*。我会演示如何用简单的电子表格证明它。这项技术引出可扩展性区域的概念。下面是[WebSphere 可扩展性](http://2.bp.blogspot.com/_MPdbS9EPh5Y/Silkrp4Uc4I/AAAAAAAAAYk/51GbLdUtLAM/s1600-h/WebsphereZones.png)被量化之后的样子。而且它是[真的](http://arxiv.org/abs/0809.2541)。

## 5  参考文献

[Gunther 1993]
N. J. Gunther, "A Simple Capacity Model of Massively Parallel Transaction Systems," CMG National Conference, 1993（[PDF](http://www.perfdynamics.com/Papers/njgCMG93.pdf)）

[Gunther 1998]
N. J. Gunther, *The Practical Performance Analyst*, McGraw-Hill, 1998（第二次印刷 [iUniverse 2000](http://www.amazon.com/exec/obidos/ASIN/059512674X/)）

[Gunther 2002]
N. J. Gunther, "A New Interpretation of Amdahl's Law and Geometric Scalability," [arxiv.org/abs/cs/0210017](http://arxiv.org/abs/cs/0210017)

[Gunther 2007]
N. J. Gunther, *Guerrilla Capacity Planning*, [Springer 2007](http://www.springer.com/computer/communications/book/978-3-540-26138-4)

[Gunther 2008]
N. J. Gunther, "A General Theory of Computational Scalability Based on Rational Functions," [arxiv.org/abs/0808.1431](http://arxiv.org/abs/0808.1431)

[Gunther 2018]
N. J. Gunther, [USL Scalability Modeling with Three Parameters](http://perfdynamics.blogspot.com/2018/05/usl-scalability-modeling-with-three.html), The Pith of Performance blog, 2018 年 5 月 20 日

[HoltGun 2008]
J. Holtman and N. J. Gunther, "Getting in the Zone for Successful Scalability," [arxiv.org/abs/0809.2541](http://arxiv.org/abs/0809.2541)

[Hadoop 2015]
N. J. Gunther, P. Puglia and K. Tomasette, "Hadoop Superlinear Scalability: The perpetual motion of parallel performance," [Communications of the ACM](http://cacm.acm.org/magazines/2015/4/184695-hadoop-superlinear-scalability/abstract), 第 58 卷第 4 期，第 46-55 页，2015

[SF ACM 2018]
N. J. Gunther, [The Data Analytics of Application Scaling and Why There Are No Giants](https://speakerdeck.com/drqz/the-data-analytics-of-application-scaling-and-why-there-are-no-giants) SF Bay ACM Meetup, Walmart Labs, 加州桑尼维尔，2018 年 11 月 14 日

[Wiley 2017]
N. J. Gunther and S. Subramanyam and S. Parvu, "A Methodology for Optimizing Multithreaded System Scalability on Multicores," 载于 *Programming Multi-core and Many-core Computing Systems*, eds. S. Pllana and F. Xhafa, [Wiley Series](https://www.amazon.com/dp/0470936908/) on Parallel and Distributed Computing
