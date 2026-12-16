# 全文翻译:An Empirical Analysis of Mobile Energy Consumption Across User Configurations

> 源 PDF:[[01-paper.pdf]]
> 翻译模型:deepseek-chat
> 生成时间:2026-07-01T01:29:23+08:00
> PDF 抽取页数:13
> 抽取文本规模:29116 compact chars

---
[源页 1]

用户配置下的移动设备能耗实证分析

威灵顿·奥利维拉
里斯本大学
woliveira@fc.ul.pt

摘要  弥合这一差距需要从理论功耗模型转向基于设备的实证测量,以反映真实的人机交互。移动设备已成为通信、娱乐和生产力领域无处不在的工具,但电池续航能力仍然是一个制约因素。虽然存在节能建议,但这些建议往往过于笼统。与其对孤立组件或静态设备状态进行剖析,不如在用户使用过程中量化能耗。
arXiv:2604.25587v1 [cs.SE] 2026年4月28日

摘要

现有研究要么是零散的,要么侧重于软件开发而非最终用户与应用的交互行为,导致用户只能依赖灰色文献或隐性知识来优化设备能耗,缺乏确保其有效性的学术严谨性。本研究旨在弥合技术能耗分析与实际用户应用之间的鸿沟,通过量化不同用户可控参数(例如屏幕亮度、界面主题、显示刷新率和媒体分辨率)在真实条件下的能耗,来填补这一空白。

本研究的主要目标是揭示移动设备电池耗电的真相,并制定经过实证验证、以用户为中心、能够延长设备续航的建议。为此,我们部署了一个自动化监控框架,使用ebserver [7]来编排针对全球流行应用(即WhatsApp、Instagram、TikTok和YouTube)的用户界面测试,并结合工具功能Flaslight。通过系统性地结合通用设备设置和应用特定配置,我们进行了879次不同的实验。实验产生了超过12,000个数据点的稳健数据集。我们随后的统计分析挑战了若干常见的省电假设,例如揭示了深色主题相比屏幕亮度的影响节省效果甚微,以及降低视频分辨率带来的电池收益微乎其微。

关键词
移动能耗,自动化测试,Android电池分析,实证工程,移动应用

1 引言

智能手机已演变为现代日常生活的中心枢纽,无缝支持从高清娱乐到基本生产力、通信和导航的一切活动。然而,随着硬件能力和应用复杂性的持续增长,设备能耗需求也随之增加。尽管电池技术和软件结构已取得渐进式改进,但电池续航能力仍然是硬件瓶颈,也是用户持续感到沮丧的根源[1, 2]。因此,理解日常使用模式如何影响能耗,对于缓解这一限制至关重要。

尽管延长电池寿命是普遍愿望[3],但最终用户与应用的交互行为却鲜有系统研究。通过直接在智能手机上自动化这些交互并监控能耗,可以隔离并测量用户可控变量(例如屏幕亮度、界面主题、显示刷新率和媒体分辨率)在真实条件下的精确影响。

本研究的主要目标是揭示移动设备电池耗电的真相,并制定经过实证验证、以用户为中心、能够延长设备续航的建议。为此,我们使用ebserver [7]部署了一个自动化监控框架,用于编排针对全球流行应用(即WhatsApp、Instagram、TikTok和YouTube)的用户界面测试,并结合工具功能Flaslight。通过系统性地结合通用设备设置和应用特定配置,我们进行了879次不同的实验。实验产生了超过12,000个数据点的稳健数据集。我们随后的统计分析挑战了若干常见的省电假设,例如揭示了深色主题相比屏幕亮度的影响节省效果甚微,以及降低视频分辨率带来的电池收益微乎其微。

为了系统地探索这些动态,本研究解决了以下研究问题:
• RQ1:通用用户设置对移动应用能耗的影响有多大?
• RQ2:应用特定配置和操作的实际能耗成本是多少?

本文的其余部分组织如下:第2节介绍相关工作。第3节详细说明实验方法。第4节呈现数据分析并回答研究问题。第5节承认本研究的局限性和对有效性的威胁。最后,第6节总结全文并概述未来工作方向。

2 相关工作

关于移动能耗的文献可分为三个主要领域:技术特征描述、开发者端优化
只能依赖泛泛的、道听途说的或未经科学验证的建议。尽管已有大量学术文献探讨移动设备能耗问题,但这些文献主要面向软件开发者,聚焦于代码级优化[4–6]。这造成了一个困境:技术研究很少能转化为用户可实际操作的指导。用户最终只能艰难地判断,哪些具体设置或应用行为能真正减少耗电,而哪些带来的收益微乎其微。

### 2.1 技术特性描述

该领域的研究侧重于组件级功耗建模,通常依赖基于硬件的测量方法。Monsoon 功率监视器[8]等工具可直接从电源线获取高精度读数。AndroWatts[9]等研究

[来源页 2]
EASE 2026,2026年6月9日(星期二)至12日(星期五),英国格拉斯哥    威灵顿·奥利维拉
大规模OLED特性分析[10]利用这些方法来表征设备组件行为。虽然硬件设置精度极高,但往往复杂、昂贵,且通常需要对物理设备进行改造,从而无法模拟真实、日常的使用场景。

### 2.2 开发者侧优化

为克服硬件限制并扩大测试规模,研究人员采用基于软件的方法,依赖Android内部子系统(例如batterystats1或BatteryManager API2)根据CPU、屏幕和网络指标估算能耗。面向开发者的工具如GreenSource[11]和E-MANaFA[12]利用这些软件指标来评估和优化应用程序源代码。然而,这些工作优先考虑开发者的实现选择,而非用户可配置的设置。

### 2.3 用户中心分析

近期文献已转向理解终端用户在能耗问题中的作用。Ferreira等人[13]分析了充电习惯,而Serenus[14]等系统则预测实时能耗,以减轻用户对电池电量的焦虑,并告知用户其使用过程中的实际能耗。尽管如此,用户意图与能力之间仍存在差距;Zaragoza等人[3]强调了一个关键的“意识-行动”差距,表明虽然用户重视能效,但他们缺乏在没有具体反馈的情况下有效优化软件使用的知识。

为了提供可操作的建议,推荐必须基于使用情况而非技术指标。Souza等人[15]提出了一个针对亮度等设置的系统,该系统依赖于静态状态(例如屏幕亮或灭),而非动态的应用工作流。

为帮助用户优化电池使用,本研究集成了用户界面自动化工具3,以模拟真实的用户行为,如滚动、打字和视频播放。通过将这些测试封装在ebserver[7]的扩展版本中,该工具利用adb(2)发送命令来连接设备、安装目标应用并触发实验。它通过编程方式调整设备级设置,例如亮度、刷新率和界面主题,以匹配测试配置。在开始一次运行前,设备batterystats历史中的所有数据都会被清除。这消除了先前执行的任何残留,确保了干净的基线。

在设备端,一个Runner应用程序充当封装器,用于编排UI测试和受控的能耗测量。在此应用程序内,使用UI Automator实现特定于应用的UI测试。每个测试都是量身定制的,以模拟真实的用户场景。为了调用这些测试,使用adb参数来指定精确的通用变量和应用特定变量(3)。一旦UI测试完成,ebserver停止监控过程,并在迭代到下一个配置之前进行数据收集。

数据收集阶段依赖`adb dumpsys batterystats`为每次执行生成详细的日志文件。这些日志包含资源利用率(CPU、GPU、内存)的细分以及细粒度的能耗指标。这既包括硬件组件(例如屏幕、Wi-Fi)消耗的总能量,也包括目标应用的特定能耗足迹。日志在主机端被自动检索、组织和分类(4)。

原始数据进入预处理管道(5)。由于必要的指标分散在dumpsys输出中,因此使用正则表达式来解析日志并提取目标能耗值。考虑到移动环境中偶尔会因微小的后台操作系统进程或外部因素引入噪声,会从数据集中过滤掉统计异常值。该管道的输出是一个结构化的CSV文件数据集。

在最后一步(6)中,分析数据集以量化每个评估变量的精确能耗影响。使用Jupyter Notebook进行的此分析,比较了不同配置组合下的能耗足迹,从而能够提取关于用户行为和电池消耗的、经过统计验证的见解。
在精确反映日常用户习惯的交互条件下,控制设备参数并量化能耗成为可能。

3 方法论
本节详细阐述了系统架构以及为在所选移动应用中执行实验场景而设计的自动化工作流程。

3.1 架构
图1展示了系统架构及实验的协调工作流程。宿主机由ebserver管理,它解析setup.json文件(1)。该文件包含所有必要的指令,包括要运行的测试序列以及每次执行的具体参数组合。该配置具有高度可扩展性,允许为测试矩阵定义任意数量的通用变量和应用特定变量。
除了配置功能外,ebserver还控制整个执行工作流程。它通过Android调试桥(Android Debug Bridge)建立通信。

3.2 目标应用与用例
所选应用被选为最常见的智能手机用户行为的代表性原型,优先考虑全球流行度和高使用率。例如,选择WhatsApp代表即时通讯应用;TikTok和Instagram代表以媒体内容为主的社交网络,其特点是持续滚动;最后,选择YouTube作为视频流媒体的基准。表1详细列出了目标应用,包括其实验别名、流行度指标以及为本研究设计的特定自动化UI交互。

3.3 实验控制变量
为了隔离并测量特定设备操作的能耗足迹,实验采用了严格的控制变量。这些变量分为两类:通用变量和应用特定变量,如表2所示。
通用变量:这些是直接影响设备硬件的系统级设置,例如屏幕亮度、刷新率、界面主题和连接状态(飞行模式)。这些变量独立于任何特定应用。我们的框架允许在无关时选择性排除这些变量(例如,测试手电筒时省略屏幕刷新率)。值得注意的是,

[来源页3]
跨用户配置的移动能耗实证分析 EASE 2026, 2026年6月9日(周二)至12日(周五),英国格拉斯哥

服务器/宿主机

运行器
setup  1
UI测试  2  提取  5

Ui
adb命令  ebserver  指标;
过滤异常值
4
3

dumpsys
目标应用 分析
&
可视化  6

图1:系统架构

![图 1](articles/a84/images/a84-001.png)

表1:应用及其特性

应用 简称 类别 评价数 下载量 UI操作
YouTube YT 视频 1.5亿+ 100亿+ 开始视频;选择分辨率;跳转到视频的三分之二处
WhatsApp WPP 即时通讯 1.91亿+ 50亿+ 导航到聊天;输入消息;发送消息
Instagram IG 社交媒体 1.48亿+ 50亿+ 滚动帖子;等待;点赞帖子
TikTok TT 社交媒体 6900万+ 10亿+ 滚动帖子;等待;暂停
手电筒 LIGHT 工具 不适用 不适用 开启手电筒
省电模式作为一个覆盖变量发挥作用。虽然系统声称应用了多项限制,但实际影响我们测试环境的只有以下几项:(i) 将CPU速度限制在70%,(ii) 禁用始终显示功能,(iii) 强制开启深色模式4。

**应用特定变量**:这些参数描述了用户如何与特定应用交互,控制着应用上的精确工作负载。实验中选取了一组代表最常见真实使用场景的变量子集。

**表2:通用和应用特定的实验变量**

| 类别 / 应用 | 变量 | 设置 |
| :--- | :--- | :--- |
| **通用** | 主题 | 浅色 / 深色 |
| | 屏幕亮度 (%) | 0 / 50 / 100 |
| | 刷新率 (Hz) | 30 / 60 / 120 |
| | 飞行模式 | 开 / 关 |
| | 省电模式 | 开 / 关 |
| **手电筒** | 持续时间 (秒) | 15 / 30 / 60 |
| **手电筒** | 强度 (%) | 0 / 10 / 25 / 50 / 100 |
| **YouTube** | 视频分辨率 | 240p / 720p / 1440p |
| **YouTube** | 持续时间 (秒) | 15 / 30 |
| **Instagram** | 持续时间 (秒) | 15 / 30 |
| **TikTok** | 持续时间 (秒) | 15 / 30 |
| **WhatsApp** | 消息大小 (字符) | 100 / 200 |

### 3.4 执行场景

为了模拟真实行为,我们为每个应用编写了不同的使用脚本。所有通用变量都应用于所有实验。应用测试中,除了手电筒实验(因其简单性仅使用了持续时间和强度),其余均按此执行。

*   **WhatsApp**:打开应用,导航到特定聊天,并发送一条消息。应用特定变量是消息大小(100或200个字符),使用自动化脚本中硬编码的预定义文本片段。
*   **TikTok & Instagram**:两个脚本都模拟连续滚动。TikTok脚本滚动一段设定的时间,然后在中间执行暂停/播放操作。Instagram脚本类似,但在恢复滚动循环之前,将暂停操作替换为对当前帖子的双击(“点赞”)。
*   **YouTube**:脚本打开一个特定视频,设置目标分辨率,跳转到视频时长的三分之二处,然后播放设定的时间。跳过操作是为了绕过可能已预缓冲的不同分辨率片段。选择该视频5是因为它利用了OLED屏幕的特性。在所有迭代中保持使用同一视频,可以消除视频压缩质量、调色板和音频比特率等混杂变量。

### 3.5 数据集生成

为了评估这些场景下的能耗影响,实验配置的总数(E)被计算为通用变量(S)和应用特定变量(Ca)的笛卡尔积。|S| 由以下公式定义:

|S| = |T| × |B| × |R| × |P| × |A|  (1)

其中 T 代表界面主题(2种),B 代表屏幕亮度级别(3种),R 代表刷新率(3种),P 代表电池省电模式(2种),A 代表飞行模式(2种)。因此 |S| = 2 × 3 × 3 × 2 × 2 = 72。

4 深色主题有不同的效果;它极大地减少了操作系统图形元素。
5 https://youtu.be/njX2bu-_Vw4

[来源页 4]
EASE 2026, 2026年6月9日(星期二)至12日(星期五),英国格拉斯哥  Wellington Oliveira
给定一组目标应用 \(A\),其中 \(C_a\) 表示针对某个应用 \(a \in A\) 测试的应用特定配置数量。唯一实验配置的总数(\(E\))定义为:

\[
E = |S| \times \sum_{a \in A} C_a + E_{\text{flashlight}} \tag{2}
\]

应用特定参数的结构如下:\(C_{IG} = 2\)(图像类型),\(C_{TT} = 2\)(时长),\(C_{WPP} = 2\)(消息大小),以及 \(C_{YT} = 6\)(3 种视频分辨率 × 2 种时长)。手电筒实验(\(E_{\text{flashlight}}\))独立于通用变量执行,产生了 15 种唯一状态(5 种亮度 × 3 种时长)。代入这些值:\(E = (72 \times 12) + 15 = 879\) 种唯一配置。

为确保统计显著性并保持可管理的执行时间,每种配置运行了 \(I = 15\) 次迭代,初始数据集包含 13,184 个数据点。应用统计过滤器后,4.0%(536 个)的数据点被标记为异常值并排除,最终分析保留了 12,649 个数据点。

所有实验均在三星 Galaxy S23 Ultra 智能手机上进行,该设备配备骁龙 8 Gen 2 处理器、5000 mAh 电池以及支持 120Hz 刷新率的 6.8 英寸动态 AMOLED 显示屏。原始能耗值最初以 mAh 为单位从 batterystats 中提取,随后利用系统日志中的瞬时电压转换为焦耳 [16]。

## 4 实验结果

由于收集的数据不服从正态分布,因此采用 Mann-Whitney U 检验来确定统计显著性。因此,仅单独呈现具有统计显著性的结果(\(p < 0.05\))。包含所有实验结果的完整数据集可在复制仓库 [17] 中找到。报告的值是特定组合的平均值。

为了有效可视化数据方差,所有图表均采用对数刻度。在这些表示中,正值表示能耗增加,而负值表示能耗减少。为了进行比较分析,能耗统一以瓦特(焦耳/秒)为单位测量。例外情况是时长和消息大小变量;由于不同时间间隔内的平均功率无法反映累积的电池消耗,因此使用了总能量(焦耳)。最后,部分图表包含一个“总体”柱状条,代表某个特定变量在所有被评估应用中的综合预期影响。该指标由所有其他平均值的平均值构成,以减轻来自每个应用不同实验数据数量的偏差。为确保全局表示的真实性,此聚合包含了所有收集的数据点。

**通用变量:** 图 2 总结了所评估通用变量的能耗影响。飞行模式未出现,因为它没有产生统计显著效应。

图 2a 报告了二元通用变量:主题和节电模式。启用深色主题降低了两个应用的能耗:与浅色主题相比,Instagram 降低了 2.4%,WhatsApp 降低了 3.8%,总体降低了 1.4%。相比之下,启用节电模式(开启)降低了除 WhatsApp 外所有应用的能耗。YouTube 的降幅最大(14.0%),而 TikTok 的降幅最小(7.3%)。

跨应用平均后,启用节电模式使能耗降低了 9.1%。

亮度在应用中产生了最大且最一致的影响(图 2b),该图比较了在不同亮度级别下运行相同工作负载时的能耗开销。所有

[来源页 5]
跨用户配置的移动能耗实证分析  EASE 2026, 2026年6月9日星期二至12日星期五, 英国格拉斯哥
应用程序在更高亮度下能耗增加(分别为44.5%和21.8%)。对于手电筒,其影响近似线性:相对于15秒,30秒时能耗增加59.9%,60秒时增加233.2%。总体而言,亮度从0%提升至100%使平均能耗增加86.5%。

最后,图2c报告了刷新率的影响。提高刷新率会增加所有应用程序的能耗,但WhatsApp除外——它是唯一不涉及视频的工作负载。TikTok从30Hz提升至60Hz时不受影响,而其余应用程序则呈现适度增长(例如,Instagram增加9.2%)。使用最大可用刷新率使YouTube的能耗增加高达16.3%。总体而言,刷新率从30Hz提升至120Hz使平均能耗增加10.8%。

应用特定变量:图3总结了应用特定变量的能耗影响。手电筒的强度被排除在外,因为它未产生统计上显著的差异。这表明,在所采用的持续时间内,用户在选择手电筒强度时无需考虑能耗。

4.1 讨论

本文的结果为希望通过设置和应用内选择来降低智能手机能耗的用户提供了实用指导。对于通用变量,深色主题仅对界面受主题影响较大的应用程序降低能耗,即便如此,收益也很小。因此,深色主题不应作为主要的节能策略,特别是如果它会导致用户为提高可读性而增加亮度。

亮度是跨应用程序能耗的主要驱动因素。虽然0%亮度可能不切实际,但仅从0%提升至50%就会产生可观的电池成本。因此,亮度应在可用性允许的范围内保持最低。启用自适应亮度(即根据环境光自动调整亮度)可能是一种在不牺牲可用性的情况下降低能耗的有效策略。

刷新率在大多数场景下会增加能耗,其中120Hz的开销最大。对许多用户而言,60Hz是一个很好的折中方案:它既能带来运动流畅度和减少闪烁等大部分感知上的好处,又能避免更高刷新率下收益递减的问题[18]。

RQ1:在通用变量中,飞行模式在我们的工作负载中并未降低能耗,而深色主题仅产生微小的节省(总体1.4%),同时可能降低可读性并鼓励使用更高亮度。相比之下,亮度是主要杠杆:50%的设置使总体能耗增加46%,因此应在舒适范围内将其最小化。对于刷新率,60Hz是一个实用的默认值,仅增加3.7%的功耗,同时保持流畅的体验。

对于应用特定变量,WhatsApp中的消息大小使能耗近似线性增加,这符合预期。另一方面,YouTube的能耗似乎由视频分辨率驱动。
主要由视频处理主导[19],而视频分辨率的影响相对较小。因此,降低分辨率应被视为最后手段的节能措施。

(d) 手电筒使用时长
时长的影响更为微妙。在YouTube上,时间加倍并未导致能耗翻倍,这与视频处理和系统开销存在较大固定成本的现象一致。

图3:应用特定变量的影响

![图 3](articles/a84/images/a84-003.png)

另一方面,Instagram的能耗增幅更大,这可能与其额外的后台活动以及广告的存在有关,而广告已被证实是能耗的贡献因素[20]。尽管TikTok的使用模式与Instagram相似,但并未出现同样的能耗激增,这表明应用设计和内容分发管道对能耗的影响可能超过单纯的使用时长。

所有其他应用特定变量均产生了统计上显著的影响:WhatsApp的消息大小(图3a)、YouTube的视频分辨率(图3b),以及(i)YouTube、Instagram和TikTok的时长,以及(ii)手电筒的时长(分别见图3c和图3d)。

对于WhatsApp,字符数翻倍导致能耗增加115.6%。对于YouTube,选择测试中最高的视频分辨率使能耗增加5.5%;然而,720p与1440p之间的差异并不具有统计显著性。时长结果以两张图呈现:对于大多数应用,比较了15秒与30秒之间的差异;对于手电筒,还包含了60秒的情况。Instagram在时长方面表现出最大的影响,从15秒增加到30秒时能耗增加了259%。TikTok和YouTube的增幅则较为温和。

研究问题2:对于应用特定因素,视频分辨率对能耗的影响微乎其微,不太可能成为节省电量的调节手段。消息大小与能耗大致呈线性关系。相比之下,时长并非可靠的线性因素:能耗更多由工作负载特征(如视频处理)和应用行为决定,这些因素可能超过单纯执行时间的影响。

EASE 2026,2026年6月9日(星期二)至12日(星期五),英国格拉斯哥

惠灵顿·奥利维拉
5 局限性

尽管本研究提供了以用户为中心的真实场景移动能耗综合分析,但仍需承认某些局限性。

首先,我们的数据采集依赖 Android 基于软件的电量模型,而非外部硬件功耗监测器。该方法论是可扩展设备端能耗分析领域公认的标准,并已在近期文献[4, 21]中得到广泛验证。此外,先前研究已证明 batterystats 的精度水平与物理测量仪器相当[22],使其成为可靠的能耗比较评估工具。

第二个局限性涉及结果在不同移动设备间的泛化能力。实验仅在一台设备(三星 Galaxy S23 Ultra)上执行。虽然我们的发现可能适用于现代旗舰架构,但在更广泛的低端和旧款设备上复现该框架将增强其泛化性。

最后,尽管自动化测试场景旨在模拟真实用户行为,但它们抽象了人类交互的不可预测性。真实使用场景涉及多任务处理、网络信号变化以及传感器干扰,这些是受控实验设置无法涵盖的。然而,隔离这些特定变量对于量化其能耗足迹以及为终端用户制定可靠、基于证据的建议是必要的。

6 结论

参考文献

[1] A. Javed et al. Energy consumption in mobile phones. International Journal of Computer Network and Information Security, 9(12):18–28, 2017.
[2] A. Almasri, T. Y. El-Kour, L. Silva, and Y. Abdulfattah. Evaluating the energy efficiency of popular us smartphone health care apps: Comparative analysis study toward sustainable health and nutrition apps practices. JMIR Human Factors, 11:e58311, 2024.
[3] T. Zaragoza, T. Soulancé, A. Noureddine, and E. Exposito. Understanding and influencing end-user behavior in software energy consumption. In Proceedings of the 29th International Conference on Evaluation and Assessment in Software Engineering (EASE 2025), Istanbul, Turkey, June 2025. ACM.
[4] W. Oliveira, B. Moraes, F. Castor, and J. P. Fernandes. Analyzing the resource usage overhead of mobile app development frameworks. In Proceedings of the 27th International Conference on Evaluation and Assessment in Software Engineering, pages 152–161, 2023.
[5] D. Flores-Martin, S. Laso, and J. L. Herrera. Enhancing smartphone battery life: A deep learning model based on user-specific application and network behavior. Electronics, 13(24):4897, 2024.
[6] A. Schuler and G. Kotsis. A systematic review on techniques and approaches to estimate mobile software energy consumption. Sustainable Computing: Informatics and Systems, 41:100919, 2024.
[7] W. Oliveira, B. Moraes, F. Castor, and J. P. Fernandes. Ebserver: Automating resource-usage data collection of android applications. In 2023 IEEE/ACM 10th International Conference on Mobile Software Engineering and Systems (MOBILESoft), pages 55–59. IEEE, 2023.
[8] Monsoon. Monsoon high voltage power monitor. https://www.msoon.com/online-store, 2025. Accessed: 2026-04-27.
[9] E. Guégain, R. Raes, N. Chachignot, C. Quinton, and R. Rouvoy. Androwatts: Unpacking the power consumption of mobile device’s components. In 2025 IEEE/ACM 12th International Conference on Mobile Software Engineering and Systems (MOBILESoft), pages 71–81. IEEE, 2025.
[10] P. Dash and Y. C. Hu. How much battery does dark mode save? an accurate oled display power profiler for modern smartphones. In Proceedings of the 19th Annual International Conference on Mobile Systems, Applications, and Services, pages 323–335, 2021.
[11] R. Rua, M. Couto, and J. Saraiva. Greensource: a large-scale collection of android code, tests and energy metrics. In 2019 IEEE/ACM 16th International Conference on Mining Software Repositories (MSR), pages 176–180. IEEE, 2019.
[12] R. Rua and J. Saraiva. E-manafa: Energy monitoring and analysis tool for an-
本研究通过量化每项日常设置对热门移动应用中电池的影响,弥合了技术能耗指标与实际用户行为之间的差距。我们对超过12,000个数据点的分析挑战了常见的节能假设:深色主题仅带来微乎其微的节省(1.4%),而屏幕亮度是主导因素,在最大亮度下平均能耗增加86.5%。此外,将刷新率限制在60Hz成为最优能效权衡方案,而降低视频分辨率带来的收益微乎其微,这主要是由于视频处理的固定能耗成本所致。

未来工作将通过纳入更多种类的移动设备、应用类别、同一类别中的不同应用(例如Telegram、Signal)、更多应用特定变量、增加指标数量(例如网络使用)以及不同的使用场景来扩展本研究。另一个有前景的方向是利用生成的数据集训练监督式机器学习模型。最终,本项目旨在将这些技术发现转化为实用的、面向用户的指南,提供基于证据的建议,帮助用户最大化其设备的自主续航能力。

致谢

本工作由葡萄牙科学技术基金会(FCT)通过LASIGE研究单元(编号UID/00408/2025,DOI https://doi.org/10.54499/UID/00408/2025)以及MOSA项目(移动安全优化与算法改进,项目编号2024.17405.PEX,DOI https://doi.org/10.54499/2024.17405.PEX)的国家资金资助。

参考文献

[12] ... 在Proceedings of the 37th IEEE/ACM International Conference on Automated Software Engineering中,页码1–4,2022年。
[13] D. Ferreira, A. K. Dey, and V. Kostakos. Understanding human-smartphone concerns: a study of battery life. 在International Conference on Pervasive Computing中,页码19–33。Springer, 2011年。
[14] S. Lee, D. R. Jeong, J. Choi, J. Kwak, S. Son, J. Y. Song, and I. Shin. Serenus: Alleviating low-battery anxiety through real-time, accurate, and user-friendly energy consumption prediction of mobile applications. 在Proceedings of the 37th Annual ACM Symposium on User Interface Software and Technology中,页码1–20,2024年。
[15] E. Souza, E. Monteiro, R. Barreto, and R. de Freitas. Optimizing energy consumption in android mobile devices based on user recommendations. 在International Conference on Intelligent Systems Design and Applications中,页码1–11。Springer, 2023年。
[16] H. Sharma, S. Sharma, and P. K. Mishra. A critical review of recent progress on lithium ion batteries: Challenges, applications, and future prospects. Microchemical Journal, 页码113494,2025年。
[17] W. Oliveira. User energy repository. https://github.com/wellington-oj/user_energy/, 2026年。访问日期:2026-04-27。
[18] R. Rao et al. Assessing the effect of the refresh rate of a device on the motion perception response at different stimulation frequencies. Brain Sciences, 12(1):76,2022年。
[19] R. Kazantsev and D. Vatolin. Power consumption of video-decoders on various android devices. 在Proceedings of the 2021 Picture Coding Symposium (PCS)中,页码1–5,2021年。
[20] A. Pathak, Y. C. Hu, and M. Zhang. Where is the energy spent inside my app?: Fine grained energy accounting on smartphones with eprof. 在Proceedings of the 7th ACM European Conference on Computer Systems (EuroSys ’12)中,页码29–42,纽约,NY,美国,2012年。ACM。
[21] S. Huber, L. Demetz, and M. Felderer. A comparative study on the energy consumption of progressive web apps. ISJ, 108:102017,2022年。
[22] E. Monteiro, H. Cavalcante, R. Barreto, and R. de Freitas. Analysis of energy consumption on android devices for developers: A systematic mapping study. SBC Reviews on Computer Science, 3(1):1–18,2023年。
