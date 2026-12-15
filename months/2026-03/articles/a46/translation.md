# ARENA：一款用于测量与分析 Android 应用能效的工具

Hina Anwar  
塔尔图大学，爱沙尼亚塔尔图  
hina.anwar@ut.ee

arXiv:2510.01754v1 [cs.SE] 2025 年 10 月 2 日

*本书编者采用 AI 辅助翻译和校订。图中文字另列，书目保留原文。*

## 摘要

要开发节能的应用，就得估算和分析应用在典型使用场景下的能耗。估算 Android 应用的能耗可以用软件，也可以用硬件。软件方法实现起来更容易，精度却不及硬件方法。

用硬件测量 Android 应用的能耗通常分四步。1）搭建测量环境，2）在移动设备上执行被测应用，3）通过硬件设备记录电流/电压数据以测量能耗，以及 4）清理和聚合数据以进行分析、报告和可视化。需要为选定的硬件和软件组件编写专门的脚本，以确保可靠的能耗测量。能耗测量过程会重复多次并聚合以去除噪声。这些步骤使得基于硬件的能耗测量过程耗时且不易调整或复现。目前缺乏可供开发者和研究人员通过硬件设备进行可靠能耗测量的开源工具。

我们在文中介绍并演示 ARENA。开发者和研究人员在熟悉的 IDE 里就能连接实体测量设备。开发者可以在开发期间用它比较不同应用或同一应用不同版本的能耗。ARENA 在开发中的应用上执行测试场景，计算 Android 手机上的能耗，还能汇总数据、做统计分析、生成报告和图表，方便开发者和研究人员直接查看数据或借助图形深入分析。我们把 ARENA 做成了 IntelliJ 和 Android Studio 插件。[视频演示](https://youtu.be/hgP5XL9SvRU)。

## CCS 分类

软件及其工程 → 软件维护工具。

## 关键词

能效、Android 应用、绿色软件、能耗测量、插件、辅助工具、ARENA

## 1 引言

手机等便携设备非常普及。2018 年，移动设备销量超过 19 亿台，并且预计销量将以每年 5% 的速度增长 [2, 5]。手机使用量的持续增长导致了更多的能源消耗。因此，必须考虑相应的环境影响和二氧化碳足迹。手机受电池容量限制，设计移动应用时需要重视能效。近期研究发现，用户对耗电应用的接受度很低 [3, 15, 16]。为了开发节能的移动应用，软件从业者需要工具来估算应用在设备上运行时的能耗。

能耗测量和分析过程通常包括搭建能耗测量环境、在移动设备上执行被测应用 (AUT)，以及记录电流/电压数据（通常以 5 kHz 及以上的速率进行）。一旦获取了能耗数据，就需要去除噪声，并在多个样本上进行聚合，以计入移动设备后台进程引起的能耗波动。此外，数据会被可视化或进行统计分析，以发现能耗的显著变化。测量可用硬件（如 Monsoon 功率监测仪¹）或软件（如 PowerAPI²）。硬件测量更准确，实现起来也更繁琐。一些实证研究 [6, 8, 12, 18] 使用其中一种或两种方法来测量移动应用的能耗。在这些研究中，作者都采用了自己的能耗测量方法，且大部分工作是通过手动或专门的脚本完成的。因此，很难比较和复现他们的结果。估算 Android 应用的能耗具有挑战性且资源密集。为了克服这些问题，需要一个系统化、全自动或半自动的流程，确保测量过程一致且可靠 [10]。

此前，已有多种工具用于估算应用能耗 [7, 11, 13, 14, 19, 20]。但有的面向应用发布后的大规模商店分析，有的用过时的硬件做实测。开发阶段能帮助开发者估算应用能耗的工具很少。Android Studio 中的 Android Profiler 用软件估算能耗，无法利用硬件测量来分析和报告不同应用或同一应用不同版本间的能耗差异。

硬件测量耗时，学习难度也大。我们介绍的开源工具 ARENA（Analyzing eneRgy Efficiency in aNdroid Apps，分析 Android 应用的能效）用于辅助能耗测量和分析，降低人为失误的风险。它把测量、统计分析和报告 Android 应用能耗所需的操作整合在一起，包括解释结果和绘制图表。

下文先介绍 ARENA 的架构和它如何支持测量与分析，再说明实现细节，最后通过典型使用场景演示 ARENA，并总结全文。

¹ https://www.monsoon.com/high-voltage-power-monitor  
² https://github.com/powerapi-ng/powerapi-scala

![Figure 1](images/a46-001.png)

图 1　ARENA 支持的能耗测量与分析流程概览

> 编者补译 · 图中文字与连线。Android 应用提供 APK 路径，手机把数据文件传给采集模块，采集模块向手机部署应用和脚本运行器。功率监测仪连接手机，把测得的能耗送入采集模块。ARENA 依次采集数据、预处理、做统计分析和可视化。

## 2 ARENA 架构

本节介绍 ARENA 如何支持能耗测量与分析。这个过程通常分为四步，依次是数据采集、数据预处理、统计分析和可视化。ARENA 为每一步提供了对应的组件。图 1 概括了这一流程。

### 2.1 组件 1　ExperimentRunner

ARENA 组件「ExperimentRunner」支持能耗测量与分析流程的第一步，即「数据采集」。在数据采集过程中，能耗测量会重复多次，以应对移动设备后台进程导致的能耗波动。能耗测量由主机通过「ExperimentRunner」控制，该组件帮助 ARENA 用户管理实验设置与执行所需的活动，以便进行数据采集。「ExperimentRunner」初始化回调对象，用于在工具窗口中显示输出。它还会创建一个目录，用于存放定制的 shell 脚本。

#### 2.1.1 实验设置

在使用 ARENA 工具之前，ARENA 用户需准备实验范围、测量环境设置、被测应用（AUT）以及测试脚本。主机上需安装 R 3.4.3 或更高版本以及 Rtools。为实测能耗，ARENA 与 Monsoon 功率监测仪（MPM）配合使用，这是一种流行的物理测量设备，已在多项研究中得到应用 [4, 9, 17]。因此，需要根据 MPM 用户手册安装相关的库和 Python 包³。执行 AUT 的手机应搭载 Android 5.0 及以上版本。手机通过 USB 线缆经 MPM 接至主机，MPM 在能耗测量开始后会禁用 USB 手机充电功能。ARENA 用户应确保屏幕亮度调至最低，且手机上仅运行必要的 Android 服务。「ExperimentRunner」会检查移动设备是否成功连接到主机。此外，还会生成一个脚本「start_power_monitor.py」，用于初始化 MPM 运行时的电流限制，并启用 MPM 硬件上的 USB 通道。MPM 硬件的序列号可在 ARENA 源代码中的「start_power_monitor.py」脚本里配置。「ExperimentRunner」一次只能与一个 MPM 配合工作。

#### 2.1.2 实验执行

「ExperimentRunner」会为实验执行创建定制化脚本。这些脚本包含在每次实验迭代前清除电池统计信息、内存统计信息、网络统计信息以及 adb 日志文件的命令。我们将一次迭代定义为在移动设备上执行一次测试用例。根据 ARENA 用户选择的 AUT，shell 脚本中的命令会被定制化，用于安装和运行应用（对于基线读数，这些命令不包含在内）。脚本「start_power_monitor.py」会从 MPM Python 库中创建一个采样引擎类的实例。默认情况下，电流/电压采样值会保存为一个 Python 列表，可通过 getSamples() 函数获取。每次迭代结束时，该 Python 列表会被转换为 CSV 文件并保存在主机上。MPM 输出文件的可靠性会根据丢弃的采样数量进行检查。由于 MPM 以 5 kHz 的速率记录采样，假设 AUT 运行时间超过一秒，如果丢弃的采样数达到或超过 1000 个，ARENA 会向用户发出警告，要求检查电流/电压数据。

一旦所有脚本准备就绪，它们会与脚本运行器 apk 一起被推送到移动设备上。脚本运行器是一个小型应用，随 ARENA 一同提供，用于在移动设备上自动触发 AUT 及相关 shell 脚本。这款小应用会带来必要的额外开销，目的是节省人工，避免实验中因人为失误出现问题。「ExperimentRunner」为 ARENA 用户提供了重新运行同一轮次、运行下一轮次、从移动设备卸载 AUT 以及清除 AUT 数据的选项。所选选项作为运行时参数传递给脚本运行器应用，该应用在移动设备上执行相应的 shell 脚本。

每轮结束后，数据会从设备检索到主机上的结果文件夹中，并根据轮次编号重命名文件。例如，对于第一轮次，adb 日志文件「logcat.txt」会重命名为「Logcat_R1」，以此类推。在后续轮次中，shell 脚本中的设置会根据需要更新。

³ https://figshare.com/s/9cdfc9f8b39411698afd

### 2.2 组件 2　CleanupRunner

ARENA 组件「CleanupRunner」支持能耗测量与分析流程的第二步，即「数据预处理」。「CleanupRunner」在工具窗口中列出原始数据文件，并对所选文件执行清理/过滤操作。每轮实验都从 adb 日志中提取 PID（进程 ID）和 UID（用户 ID）。用 UID 从网络统计文件中提取相关数据，用应用包名筛选 CPU 和内存统计文件。清洗 adb 日志时用到 UID、PID 和用户指定的标签。不同 Android 版本的 adb 日志和统计文件格式略有差别。为了让清洗后的文件格式一致，工具根据移动设备的 API 版本选择相应的解析器。

清洗完日志和统计文件后，工具按清洗后的 adb 日志中的时间戳，提取每一轮对应的电流和电压数据，用清洗后的文件计算每轮被测应用的能耗，单位为焦耳（J）。工具从算出的能耗中扣除基线能耗的平均值。这样做有个前提，即超出基线的那部分能耗来自被测应用的执行。

生成的 data.csv 逐轮记录被测应用的包名、能耗（J）、内存占比、CPU 占比和网络统计。另一个文件 average_data.csv 保存该应用所有轮次的能耗（J）、内存占比、CPU 占比和网络统计的汇总值。

### 2.3 组件 3　AnalysisRunner

AnalysisRunner 负责第三步的统计分析。它把所选 CSV 数据文件（CleanupRunner 生成的清洗后能耗文件）中的列名填入工具窗口的因变量、自变量和筛选变量组合框。窗口里的详细帮助说明便于用户根据需求和数据类型选择统计方法。工具按用户的选择更新相关 R 脚本中的变量值，再执行脚本，生成包含统计分析结果及其解释的报告。

### 2.4 组件 4　VisualizationRunner

ARENA 组件「VisualizationRunner」支持能耗测量与分析过程的第四步，即「可视化」。「VisualizationRunner」使用所选 CSV 文件中的列名，填充工具窗口中因变量、自变量和筛选变量的组合框。所选图表类型以及因变量、自变量和筛选变量控制着图表中数据的显示方式。「VisualizationRunner」允许针对每种图表类型进行多种图表配置，例如标签字体、图例颜色、图表标题、图表大小、x 轴标签顺序等。

## 3 ARENA 的实现

我们把 ARENA 做成了 IntelliJ IDEA 和 Android Studio IDE 的插件。插件的功能在工具窗口（下文称为 ARENA 界面）的控件上实现。该插件使用 Java 实现。ARENA 架构中的每个组件对应 ARENA 界面的一个选项卡。根据实验的范围和需求，ARENA 用户可以在每个选项卡上设置特定参数，以获取结果。各选项卡相互关联，最好反复配合使用。用户也可以复用某一步的数据或跳过某一步。

第一个选项卡「数据采集」对应 ExperimentRunner。用户可以做两类操作。一是选择能耗测量模式、采集阶段和对应的数据文件，完成实验设置。二是设定参数，控制实验执行。参数包括迭代次数（运行一次测试 APK 算一轮，次数取决于实验要求，考虑到抽样分布，通常以 10 到 30 次为宜）、应用 APK 路径、测试 APK 路径、移动设备上的数据路径、测试类、测试运行器、重跑配置（重装应用或清除数据）、结果目录等。主要输出为 MPM 采集的原始电流和电压数据，以及移动设备上对应的 adb 日志和统计数据。

第二个选项卡「预处理」对应 CleanupRunner。主要输出包括过滤后的电流和电压数据、adb 日志和统计数据⁴，以及计算并汇总后的能耗和统计数据⁵。

第三个选项卡「分析」对应 AnalysisRunner。主要输出是一份或多份 .docx 报告，包含被测应用能耗的统计分析结果及其解释。

第四个选项卡「可视化」对应 VisualizationRunner。主要输出是所选类型的图。所有选项卡都支持将鼠标悬停在控件上查看帮助。进度和错误消息会显示在工具窗口的终端或错误标签中。

## 4 ARENA 实践

本节将上述所有组件联系起来，并提供使用示例。ARENA 可以作为 IntelliJ 或 Android Studio 插件安装，使用我们在 bitbucket 仓库⁶ 上提供的包。安装后，当用户打开一个新项目或现有项目时，他们可以在 IDE 右侧看到 ARENA 选项卡。

### 4.1 典型使用场景

ARENA 的典型使用场景始于被测应用（AUT）的源代码。开发者使用诸如 Espresso⁷ 之类的工具为 AUT 编写自动化 Android 用户界面测试。接下来，开发者希望评估 AUT 的能耗，以便与同一应用的先前版本或竞品应用进行比较。ARENA 界面帮助开发者测量、聚合、分析和可视化 AUT 的能耗。在「数据采集」选项卡中，启动能耗数据采集流程。相应的 adb 日志和额外统计数据（若选中），如 CPU、内存、网络统计信息和跟踪文件，会从移动设备上记录并提取。来自 MPM 的能耗数据会自动以 CSV 文件格式保存到主机电脑上。使用「预处理」选项卡，通过将原始能耗数据与 adb 日志文件中的开始和结束时间戳进行匹配，对其进行清洗和聚合。使用「分析」选项卡，可以对数据执行各种统计分析（如汇总统计、Kruskal-Wallis 检验、Spearman 相关性分析、ANOVA 方差分析等）。分析完成后，会生成一份详细的分析报告及结果解读（.docx 格式）。使用「可视化」选项卡，可以通过创建各种图表（如散点图、箱线图）对数据进行可视化。在图 2 中，我们展示了 ARENA 工具所支持的包含子步骤的详细工作流程。对于工作流程的上半部分（标记为「数据采集」），图 3 显示了 IntelliJ IDE 中对应的 ARENA 界面⁸。

⁴ 过滤数据文件中列的详细信息 https://figshare.com/s/50c5732300315023b197  
⁵ 聚合数据文件中列的详细信息 https://figshare.com/s/cbc2fd529b413e4dcbf1  
⁶ https://bitbucket.org/hinaanwar2003/arena/src/master/ 该插件打包为 zip 文件 EnergyPlugin-1.0-SNAPSHOT.zip  
⁷ https://developer.android.com/training/testing/espresso  
⁸ 工具详解 https://figshare.com/s/4c4ec26fc0ec91fbad41

![Figure 2](images/a46-002.png)

图 2　ARENA 工具支持的详细工作流程

> 编者补译 · 图中文字与连线。数据采集。从测量模式和采集阶段开始，选择数据类型（ADB 日志、CPU、内存、网络及电池统计、跟踪文件），配置实验参数（运行次数、开始和结束时间、延迟时间、应用 APK、测试 APK、重跑条件、测试类）。开始采集，执行被测应用，停止采集并从设备取回数据，保存到主机。清除应用数据或重装应用，进入下一轮，重新开始采集。
>
> 预处理。载入原始数据，输入包名、API 版本、可选的开始和结束标记、停止时间、分析版本和结果目录。保存清洗后的能耗、内存、CPU 和网络数据或统计量，计算并保存平均能耗以及内存、CPU、网络等统计量的平均值。处理好的数据可送往分析和可视化两个分支。
>
> 分析。选择数据文件和统计分析类型（汇总统计、Kruskal-Wallis 检验、Spearman 相关、Pearson 相关、方差分析、Shapiro 检验和两两 t 检验），从下拉菜单选取因变量、自变量和筛选变量的列名，生成包含分析结果与解释的 .docx 报告。
>
> 可视化。选择数据文件和图形类型（箱线图、点图、散点图、折线图、小提琴图、条形图、饼图或气泡图），选择坐标轴的属性和筛选条件，填写坐标轴标签、图注和标题，输入宽高，可选配色，再生成 PNG、JPEG 等格式的图。

![Figure 3](images/a46-003.png)

图 3　ARENA 界面

> 编者补译 · 图中文字与连线。ARENA 界面显示「数据采集」「预处理」「分析」「可视化」四个选项卡。实验设置中选中硬件测量和应用执行，未选软件测量和基线。附加数据中已勾选电流和电压数据及 ADB 日志，未勾选 CPU、内存、网络、电池统计和跟踪文件。
>
> 实验执行区可填写迭代次数，选择应用和测试 APK，设置设备数据路径（/sdcard/Download/）、测试类、测试运行器、重跑方式（选中重装应用，未选清除数据）、结果目录、总时长（秒）和启动延迟（图中为 10 秒）。按钮依次为开始采集、重跑本轮、运行下一轮、拉取数据、停止采集、处理结果、重置。底部是终端，侧栏有 Gradle、Ant 和 ARENA。

### 4.2 应用示例

我们在一项研究 [1] 中使用了 ARENA，以评估 Android 应用中常用第三方网络库的能耗。我们使用选定的第三方网络库，在不同用例下制作了一个自定义应用的 45 个版本。我们在 Android 设备上把每个版本运行 10 次，用 ARENA 测量其能耗。我们记录了 450 次能耗测量值以及相应的 adb 日志。随后，使用 ARENA 对记录的数据进行清洗、聚合、分析和可视化，以识别不同使用场景下各第三方网络库在能耗上有统计显著性的变化。ARENA 显著减少了测量和分析 AUT 能耗所需的时间和精力。由于所描述的过程由 ARENA 控制，也避免了因人为错误导致的测量误差。

## 5 结论

本文介绍了 ARENA，这是一款面向开发者和研究人员的支持工具，用于比较同一应用不同版本或不同应用之间的能耗。应用的能耗可以通过基于软件或硬件的方法进行测量。与基于软件的方法相比，基于硬件的能耗数据采集方法更准确，但实施难度较大。ARENA 与最广泛使用的物理测量设备之一（Monsoon Power Monitor）连接，以捕获能耗数据。ARENA 提供了与 IntelliJ 和 Android Studio IDE 一致的界面。此外，ARENA 还便于数据的聚合、统计分析、报告和可视化。ARENA 的实现代码可在 https://bitbucket.org/hinaanwar2003/arena 获取。

## 致谢

本研究工作得到了爱沙尼亚 ICT 研究卓越中心（EXCITE）以及爱沙尼亚国家博士研究生津贴的支持。

## 参考文献

[1] Hina Anwar, Berker Demirer, Dietmar Pfahl, and Satish Srirama. Should energy consumption influence the choice of android third-party http libraries? In Proceedings of the IEEE/ACM 7th International Conference on Mobile Software Engineering and Systems, MOBILESoft ’20, page 87–97, New York, NY, USA, 2020. Association for Computing Machinery.

[2] Lotfi Belkhir and Ahmed Elmeligi. Assessing ICT global emissions footprint: Trends to 2040 & recommendations. Journal of Cleaner Production, 177:448–463, 2018.

[3] Shaiful Chowdhury, Stephanie Borle, Stephen Romansky, and Abram Hindle. GreenScaler: training software energy models with automatic test generation. Empirical Software Engineering, 24(4):1649–1692, August 2019.

[4] Dario Di Nucci, Fabio Palomba, Antonio Prota, Annibale Panichella, Andy Zaidman, and Andrea De Lucia. Software-based energy profiling of android apps: Simple, efficient and reliable? In 2017 IEEE 24th International Conference on Software Analysis, Evolution and Reengineering (SANER), pages 103–114, 2017.

[5] Egham. Gartner says worldwide end-user device spending set to increase 7 percent in 2018; global device shipments are forecast to return to growth, 2018. [Online; accessed 2019-02-10].

[6] Abram Hindle. Green mining: a methodology of relating software change and configuration to power consumption. Empirical Software Engineering, 20(2):374– 409, April 2015.

[7] Abram Hindle, Alex Wilson, Kent Rasmussen, E. Jed Barlow, Joshua Charles Campbell, and Stephen Romansky. Greenminer: A hardware based mining software repositories software energy consumption framework. In Proceedings of the 11th Working Conference on Mining Software Repositories, MSR 2014, page 12–21, New York, NY, USA, 2014. Association for Computing Machinery.

[8] Eva Kern, Lorenz M. Hilty, Achim Guldner, Yuliyan V. Maksimov, Andreas Filler, Jens Gröger, and Stefan Naumann. Sustainable software products—towards assessment criteria for resource and energy efficiency. Future Generation Computer Systems, 86:199–210, 2018.

[9] Mario Linares-Vásquez, Gabriele Bavota, Carlos Bernal-Cárdenas, Rocco Oliveto, Massimiliano Di Penta, and Denys Poshyvanyk. Mining energy-greedy api usage patterns in android apps: An empirical study. In Proceedings of the 11th Working Conference on Mining Software Repositories, MSR 2014, page 2–11, New York, NY, USA, 2014. Association for Computing Machinery.

[10] Javier Mancebo, Félix García, and Coral Calero. A process for analysing the energy efficiency of software. Information and Software Technology, 134:106560, 2021.

[11] S. Murugesan and G. R. Gangadharan. Green Cloud Computing and Environmental Sustainability, pages 315–339. 2012.

[12] A. Noureddine, A. Bourdon, R. Rouvoy, and L. Seinturier. A preliminary study of the impact of software engineering on greenit. pages 21–27, 2012. cited By 56.

[13] W. Oliveira, R. Oliveira, and F. Castor. A study on the energy consumption of android app development approaches. In 2017 IEEE/ACM 14th International Conference on Mining Software Repositories (MSR), pages 42–52, 2017.

[14] Birgit Penzenstadler and Henning Femmer. A generic model for sustainability with process- and product-specific instances. In Proceedings of the 2013 Workshop on Green in/by Software Engineering, GIBSE ’13, page 3–8, New York, NY, USA, 2013. Association for Computing Machinery.

[15] Rui Pereira, Marco Couto, Francisco Ribeiro, Rui Rua, Jácome Cunha, João Paulo Fernandes, and João Saraiva. Energy efficiency across programming languages: How do energy, time, and memory relate? In Proceedings of the 10th ACM SIGPLAN International Conference on Software Language Engineering, SLE 2017, page 256–267, New York, NY, USA, 2017. Association for Computing Machinery.

[16] Gustavo Pinto and Fernando Castor. Energy efficiency: A new concern for application software developers. Commun. ACM, 60(12):68–75, November 2017.

[17] Gilson Rocha, Fernando Castor, and Gustavo Pinto. Comprehending energy behaviors of java i/o apis. In 2019 ACM/IEEE International Symposium on Empirical Software Engineering and Measurement (ESEM), pages 1–12, 2019.

[18] C. Sahin, F. Cayci, I.L.M. Gutiérrez, J. Clause, F. Kiamilev, L. Pollock, and K. Winbladh. Initial explorations on design pattern energy usage. pages 55–61, 2012. cited By 73.

[19] Nicolas Viennot, Edward Garcia, and Jason Nieh. A measurement study of google play. SIGMETRICS Perform. Eval. Rev., 42(1):221–233, June 2014.

[20] Haoyu Wang, Zhe Liu, Yao Guo, Xiangqun Chen, Miao Zhang, Guoai Xu, and Jason Hong. An explorative study of the mobile app ecosystem from app developers’ perspective. In Proceedings of the 26th International Conference on World Wide Web, WWW ’17, page 163–172, Republic and Canton of Geneva, CHE, 2017. International World Wide Web Conferences Steering Committee.
