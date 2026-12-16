> 原作见[原文](https://arxiv.org/abs/2503.04003v3)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07-01 的补译回填（deepseek-chat 生成），非 2026-04 原始归档；03-精读 为 2026-04 原件。

[源页 1]
理解与检测 Android Auto 应用中的平台特定违规行为

Moshood A. Fakorede  Umar Farooq  
路易斯安那州立大学  路易斯安那州立大学  
美国路易斯安那州巴吞鲁日  美国路易斯安那州巴吞鲁日  
mfakor1@lsu.edu  ufarooq@lsu.edu  

摘要  
尽管 Android 应用超过 350 万款，且兼容 Android Auto 的车辆超过 2 亿辆，但由于平台特定的合规要求，目前仅有数百款应用支持 Android Auto。Android
arXiv:2503.04003v3 [cs.SE] 2026年1月27日

Android Auto 强制要求采用基于服务的架构，在这种架构中，车辆系统会调用应用的回调来渲染用户界面并处理交互。
(a) 手机端  (b) 因平台问题导致车载屏幕空白  (c) 修复后用户界面在车载屏幕上正常显示
图1：某应用中的 Android Auto 平台问题示例。(a) 应用在手机上运行正常。(b) 由于与 Android Auto 存在合规性问题，应用未按预期显示在车载屏幕上。(c) 在我们向开发者报告该问题后，开发者成功修复了该问题。


![图 1](articles/a50/images/a50-002.png)


这与基于 Activity 的标准 Android 开发有着根本性的不同。通过对 14 个 Android Auto 应用仓库中的 98 个问题进行实证研究分析，我们识别出三大类合规性失败：媒体播放错误、用户界面渲染问题，以及语音命令集成失败，这些问题均与集成 Android Auto 支持的强制性要求相符。我们引入了 AutoComply，这是一个静态分析框架，能够通过对平台特定需求进行专门分析来检测这些合规性违规。AutoComply 构建了车载控制流图（CCFG），扩展了传统的控制流分析，以对 Android Auto 应用的基于服务的架构进行建模。在 31 个大型开源应用上评估 AutoComply 时，它检测到了 27 个违规（比 Android Lint 多 13 倍），且未观察到误报，分析速度提升了 2 倍。开发者已确认其中 14 个违规，并已实施了 8 项修复，验证了 AutoComply 的实际有效性。

驾驶员可以通过车载信息娱乐系统安全地访问移动应用。尽管截至 2024 年，Google Play 商店列出了超过 350 万个应用 [7]，并且超过 2 亿辆汽车支持 Android Auto [39]，但只有少数应用满足该平台的合规性要求。截至 2025 年 3 月，仅有 363 个应用符合 Android Auto 合规性。这种差异凸显了开发者在使其应用符合汽车使用要求时所面临的技术和设计挑战。应对这些挑战并理解具体的合规性障碍，对于扩展高质量车载应用体验的可用性至关重要。

Android Auto 平台要求。与标准 Android 应用相比，Auto 应用围绕基于服务的架构构建。在此模型中，后台服务是处理用户交互、媒体浏览和播放的主要组件，而非依赖于 Activity。

要被视为符合 Android Auto 平台要求，Android 应用必须满足 Android Auto 框架 [8] 定义的若干额外标准。一个应用如果满足以下要求，则被视为符合 Android Auto 合规性：(1) 可发现性：应用必须在清单中正确声明，包含适当的汽车元数据和服务注册，以确保系统能够发现它。(2) 语音集成：应用

CCS 概念
• 软件及其工程 → 软件测试与调试；• 以人为中心的计算 → 普适与移动计算系统及工具。

关键词
平台合规性，Android Auto 应用，静态分析。

ACM 引用格式：
Moshood A. Fakorede 和 Umar Farooq。2026。理解与检测 Android Auto 应用中的平台特定违规。载于第 7 届 ACM/IEEE ...
国际软件测试自动化会议（AST 2026）  
2026年4月13–14日，巴西里约热内卢。ACM，纽约，NY，USA，11页。  
https://doi.org/10.1145/3793654.3793745  

1 引言  

移动应用在通信、娱乐和导航中扮演关键角色，并通过 Android Auto 等平台将其影响力扩展至汽车领域。Android Auto 使应用能够集成所需的语音命令 API，以支持安全、免提交互。(3) UI 合规性：应用必须使用指定的 UI 模板，并通过 MediaBrowserService 构建其内容层次结构，确保界面在车载显示屏上正确渲染和行为。(4) 功能需求：应用必须实现特定类别的回调及其他平台定义的行为，特别是针对媒体播放功能。图 1 展示了一个典型的 Android Auto 违规案例，其中应用未能满足部分标准。尽管该应用在手机上按预期显示其音乐库（a），但由于缺少回调，无法在汽车屏幕上正确渲染，导致 Android Auto 中内容无法显示（b）。在我们识别并报告缺失的回调后，开发者实现了这些回调，解决了问题（c）。  

本作品采用知识共享署名 4.0 国际许可协议。  
AST '26，巴西里约热内卢  
© 2026 版权归作者/所有者所有。  
ACM ISBN 979-8-4007-2476-3/2026/04  
https://doi.org/10.1145/3793654.3793745  

[来源页 2]  
AST '26，2026年4月13–14日，巴西里约热内卢  
Moshood A. Fakorede 和 Umar Farooq  

此示例展示了 Android Auto 基于服务的架构如何施加超出标准 Android 开发需求的要求。此类平台特定需求难以手动检测，且常被现有静态分析工具遗漏，这激发了我们的工作。  

形成性研究。满足 Android Auto 上述合规要求在技术和流程上均构成挑战。  

类：MediaBrowserService  
调用  
dummyMain() 主机 UI 请求  

调用  
onGetRoot() onCreate() onLoadChildren()  
语音/助手  

调用  
主机事件  
类：MediaSessionCallback  
<init>()  

onPlay() onPlayFromSearch()  
ICFG 中的边  

onPause() onStop() onPlayFromMediaId()  
CCFG 中的新边
对于开发者而言。为了更好地理解实际中的这些障碍，我们进行了形成性研究，以识别最常见且影响最大的合规失败来源，并为开发自动化方法来检测和解决这些问题提供依据。

**图 2：Android Auto 媒体应用的汽车控制流图 (CCFG)。** 黑色节点和箭头代表标准的 ICFG 代码路径；灰色节点表示 UI 合规所需的回调，黄色节点表示媒体或语音合规所需的回调。绿色箭头表示 CCFG 中添加的主机驱动边：主机 UI 请求调用 UI 回调（onGetRoot()、onLoadChildren()），而主机事件和语音/助手组件调用所需的媒体和语音命令回调（onPlay()、onPause()、onStop()、onPlayFromMediaId() 和 onPlayFromSearch()）。


![图 2](articles/a50/images/a50-003.png)


为进行此项研究，我们聚焦于来自 F-Droid [10] 的开源应用，共收集了 4,387 个应用。我们筛选出在其清单文件（即 AndroidManifest.xml）中声明了 Android Auto 标签的应用，识别出 37 个开发者有意添加 Auto 支持的应用。随后，我们分析了这些应用的代码仓库，在 14 个仓库中发现了 98 个 Android Auto 特定问题。我们的分析表明，这些问题主要分为三类：(i) UI 合规问题（如图 1 所示），(ii) 媒体播放挑战，以及 (iii) 未能实现语音命令集成。这项全面的研究为开发者调整其应用以适应 Android Auto 独特要求时所面临的技术挑战提供了宝贵的见解。

**现有技术现状。** 近期工作 [47] 侧重于测试 Android 手机与车辆屏幕之间的消息同步和 UI 不一致性，但该工作主要解决消息传递功能，忽略了影响大多数 Android Auto 应用的更广泛挑战，例如 UI 合规、媒体播放和语音命令集成。当前的静态分析工具无法满足 Android Auto 的独特要求。Android Lint [16] 仅包含一条关于语音命令集成的基本规则，但缺乏对 Android Auto 特定合规检查的全面覆盖。在方法论上，现有的静态分析工具（如 FlowDroid [4]）依赖于过程间控制流图 (ICFG)。ICFG 的构建遗漏了关键的主机驱动回调，例如 onGetRoot() 和 onPlayFromSearch()。

基于 CCFG，AutoComply 实现了三个专门的合规检查器；每个检查器针对我们研究中发现的 Android Auto 应用平台故障的一个重要来源。媒体检查器检查播放操作和资源管理的正确处理，重点关注 onPlay()、onPause() 和 onStop() 等回调。UI 检查器验证用于 UI 填充的必要回调（如 onGetRoot() 和 onLoadChildren()）是否正确实现，确保媒体目录和导航菜单按预期显示在车辆显示屏上。语音命令检查器通过分析由助手驱动的回调（最显著的是 onPlayFromSearch()）来评估对免提操作的支持。这些检查器共同提供了对 Android Auto 核心合规要求的全面覆盖，利用 CCFG 的精确性来突出缺失或有缺陷的实现。

为了评估 AutoComply，我们将其应用于 31 个不同的 Android Auto 应用，检测到 27 个合规问题，识别出
Android Auto 运行时调用这些回调，这些回调对于平台合规性至关重要。该工具发现的问题数量比 Android Lint [16]（基线工具）多 13 倍，且未观察到误报。该工具能高效分析不同复杂度的应用，证明了其适用性。此外，我们向开发者报告了检测到的问题，其中 14 个问题已得到确认，截至目前已有 8 个被开发者修复。通过准确识别真实世界的合规违规行为，AutoComply 为开发者提供了可操作的见解，以改善平台合规性和车载用户体验。该工具可在以下网址获取：https://github.com/fakorede/autocomply。

贡献。总结而言，本工作做出了以下关键贡献：

*   我们提出了首个专注于理解开发者在创建 Android Auto 合规应用时所面临挑战的综合性研究。
*   我们提出了汽车控制流图（CCFG），该图基于应用中可用的功能，对 Android Auto 应用特有的控制流进行建模。
*   我们开发了一种新颖的静态分析技术，专门用于识别 Android Auto 应用中的合规问题，包括 UI 问题、媒体播放和语音命令集成方面的问题，而这些问题在传统的分析流程中会被忽略。

[来源页 3]
理解并检测 Android Auto 应用中的平台特定违规行为  AST '26，2026年4月13-14日，巴西里约热内卢
• 我们在真实应用上评估了 AutoComply，展示了其有效性：检测到 27 个与 Android Auto 合规性相关的问题，其中 14 个已获开发者确认，8 个已被修复。这些问题仅满足三项标准：(1) 描述 Android Auto 环境特有的故障（在手机上无法复现），(2) 涉及 Android Auto API（MediaBrowserService、MediaSessionCompat、语音意图），以及 (3) 涉及强制性平台要求而非可选功能。

2 形成性研究  
为了解开发者在将应用适配到 Android Auto 时遇到的挑战，我们开展了一项形成性研究，分析了开源 Android Auto 应用仓库中报告的真实问题。本研究旨在回答：  
RQ1：最常见的 Android Auto 合规违规类型有哪些？哪些平台特定因素导致了这些违规的发生？

我们的发现通过识别现有工具遗漏的合规检查项，为 AutoComply 的设计提供了依据。

2.1 研究语料库构建  
数据收集。我们从 F-Droid [10]（一个开源 Android 应用仓库）收集了 Android 应用，共获得 4,387 个应用。选择 F-Droid 的原因是：(i) 它托管了大量积极维护的开源 Android 应用，(ii) 这些应用在 GitHub [13] 和 GitLab [14] 等平台上提供公开可访问的源代码，并配有问题跟踪系统，便于详细分析已报告的问题及其修复方案。

Android Auto 应用筛选。为识别支持 Android Auto 的应用，我们分析了每个应用的 AndroidManifest.xml 文件，查找 Android Auto 特定的声明。应用必须同时声明汽车元数据和 MediaBrowserService 注册才能支持 Android Auto，如清单 1 所示。

1  <meta-data  
2  android:name="com.google.android.gms.car.application"  
3  android:resource="@xml/automotive_app_desc" />  
4  
5  <service android:name=".MediaBrowserService">  
6  <intent-filter>

在 Corpus-F 的 37 个应用中，我们在 14 个拥有公开问题跟踪器且包含相关报告的应用中发现了 98 个 Android Auto 特定问题。

2.2 分析方法论  
分类过程。两位作者独立地对每个问题进行分类，依据其表现形式：UI（渲染失败）、媒体（播放控制错误）、语音（命令处理失败）以及根本原因，遵循系统化方法。最初，每位作者审阅了全部 98 个问题，并根据问题描述、修复中的代码变更以及受影响的 Android Auto 组件提出了分类。随后，两位作者协作完善这些分类，合并重叠项并明确定义。接着，两位作者使用完善后的定义独立地重新分类所有问题。

存在分类分歧的问题通过讨论解决，直至达成共识。

最终分类体系。这一系统化过程产生了三个主要违规类别，基于违反的 Android Auto 组件或要求：

• T1 - 媒体播放：与 MediaSessionCompat 回调和播放控制相关的违规。  
• T2 - 用户界面：与 MediaBrowserService 回调和内容层级相关的违规。  
• T3 - 语音命令：与语音动作意图处理和 Assistant 集成相关的违规。

这些类别直接对应 Android Auto 文档中关于媒体应用合规性的要求 [8]，表明我们的分类与官方规范一致。
该分类法捕捉了平台的核心合规维度。

6  <action android:name=
7  "android.media.browse.MediaBrowserService" />
8  </intent-filter>  2.3  结果：违规类别
9  </service>
  我们的分析在 14 个代码仓库中识别出 98 个 Android Auto 问题。
  代码 1：清单文件中的 Android Auto 服务声明  表 1 展示了完整的分类法，包括问题类型、
  其根本原因和代表性示例。媒体播放
  此筛选识别出 37 个应用，其开发者明确声  违规占主导地位（59 个问题，60.2%），这反映出大多数 Android
  明了支持 Android Auto 的意图。我们将此数据集称为  Auto 应用是媒体播放器，其中播放控制是基本
  Corpus-F。这些应用代表了开发者尝试实现  功能。UI 违规有 31 个问题（31.6%），而
  Android Auto 支持，使其成为研究合规  语音命令违规有 8 个问题（8.2%）。
  挑战的理想对象。
  问题收集。对于 Corpus-F 中的 37 个应用，我们挖掘了它们的  2.3.1 T1：媒体播放违规（60.2%）。媒体播放违
  GitHub/GitLab 仓库，以识别 Android Auto 特定的合  规涉及 MediaSessionCompat 回调的错误或不完整实现，这些回调
  规问题。我们基于关键词对问题标题  控制音频播放以响应车辆界面中的用户操作。
  和描述进行了搜索，使用的术语包括：（“Android Auto”，
  “car screen”， “car app”， “automotive”， “MediaBrowserSer-
  vice”， “MediaSession”， “voice command”， 和 “Google Assis-
  tant”），随后进行人工检查以确保全面覆盖。


![表 1](articles/a50/images/a50-006.png)


  平台特定的媒体播放要求：Android
  Auto 要求应用实现 MediaSessionCompat.Callback
  手动筛选。两位具有 Android 开发经验的  方法（onPlay()、onPause()、onStop()、onSkipToNext()、
  作者独立审查了所有候选问题，以过滤掉误  由车辆系统调用，而非应用内的用户触摸，以响应
  报（例如，与合规无关的功能请求、  仪表板按钮按下或方向盘控制。
  偶然提到“Auto”的通用 Android 错误）。我们保留了

[来源第 4 页]
AST '26，2026 年 4 月 13-14 日，巴西里约热内卢  Moshood A. Fakorede 和 Umar Farooq

  表 1：Android Auto 问题类型和根本原因。
 类型  根本原因  问题示例  问题描述
  回调实现不完整  AntennaPod #2380  播客剧集播放完毕后，应用显示剧集列表，而不是
 T1：媒体播放  显示正在播放的下一集信息。
  状态管理错误  Vinyl Music Player #348  使用 Android Auto 点赞歌曲时应用崩溃。
  缺少回调  Harmony-Music #111  Android Auto 中未显示用户界面。
 T2：用户界面  层级结构错误  Podcini #57  Android Auto UI 已损坏多个版本。
  缺少意图过滤器  Ultrasonic #827  应用未能支持所有必需的语音命令，例如在发出语音命令时
 T3：语音命令  不切换到请求的音频轨道。
  未实现回调  Vinyl Music Player #376  必需的语音命令不受支持，例如在识别命令后
  未能启动请求的轨道。
**根本原因。** 如表 1 所示，媒体播放违规源于两个主要根本原因。首先，**不完整的回调实现**发生在开发者实现了基本播放回调（`onPlay()`、`onPause()`）但省略了其他回调（`onSkipToNext()`、`onSkipToPrevious()`、`onStop()`）时。这种部分实现在手机上可以工作，因为用户与屏幕上的按钮交互，但在车辆中则失败，因为所有控制都必须通过回调工作。其次，**状态管理错误**发生在回调未能正确更新播放状态（播放中、暂停、已停止）或元数据（当前曲目、时长）时，导致车辆显示屏显示错误信息或无响应。

**为何这是汽车专属问题。** 在标准 Android 应用中，播放控制通常由附加到 UI 按钮的 `onClick` 监听器触发。在 Android Auto 中，即使应用的 UI 不可见，车辆系统也会调用回调，这需要一种根本不同的实现模式。

**避免分心的平台特定要求：Android Auto** 要求应用处理 `MEDIA_PLAY_FROM_SEARCH` Intent 并实现 `onPlayFromSearch()` 回调，以启用 Google Assistant 语音命令，这对于安全合规性是强制性的。

**根本原因。** 如表 1 详述，语音命令违规有两个主要原因。**缺少 Intent 过滤器**发生在应用未在其清单中声明 `MEDIA_PLAY_FROM_SEARCH` Intent 过滤器时，这会阻止 Google Assistant 将语音命令路由到应用。**未实现的回调**发生在应用声明了 Intent 过滤器但未实现 `onPlayFromSearch()` 时，导致语音命令被静默忽略。

**为何这是汽车专属问题。** 语音命令集成对于标准 Android 应用是可选的，但由于安全要求，对于 Android Auto 是强制性的：驾驶员必须能够在无需查看或触摸屏幕的情况下控制应用。
2.3.2 T2：用户界面违规（31.6%）。UI 违规涉及 MediaBrowserService 回调的实现不正确或缺失，这些回调用于在车辆显示屏上填充可浏览的内容层级。

用户界面的平台特定要求：Android Auto 要求应用实现 MediaBrowserService 回调（onGetRoot()、onLoadChildren()），以返回结构化的内容层级。车辆系统会调用这些回调来构建用户界面，应用无法直接控制其内容出现的时间和方式。

根本原因。表 1 指出了 UI 违规的两个根本原因。当应用声明了 MediaBrowserService 但未能实现 onGetRoot() 或 onLoadChildren() 时，会出现回调缺失，导致屏幕空白。当应用实现了回调但返回了结构不正确的 MediaItem 对象（缺少必需的元数据、标志错误或父子关系无效）时，会出现层级结构错误，导致渲染失败或导航错误。

![图 3](articles/a50/images/a50-004.png)

（编者注：原译稿未引用图 3「清单 2 中缺失回调的对比」，此处按原文位置补入原图。）

为何这是 Auto 特有的。标准 Android 应用通过 Activity 和直接的视图操作（findViewById() 和 setContentView()）来控制 UI 渲染。Android Auto 反转了这一模型：应用必须通过回调来描述其内容结构，而车辆系统决定何时以及如何渲染它。这种反转的控制模型是 Android Auto 独有的。

2.3.3 T3：语音命令违规（8.2%）。语音命令违规涉及缺少或错误处理免提操作所需的语音操作 Intent。

2.4 讨论与启示

对 RQ1 的回答：我们的研究表明，Android Auto 合规性违规可分为三类，分别对应平台的核心要求：媒体播放控制（60.2%）、UI 内容提供（31.6%）和语音命令处理（8.2%）。这些违规主要源于 Android Auto 的反向控制模型，在该模型中，由车辆系统（而非应用）发起回调来渲染 UI 并处理用户交互。

类别的全面性。我们的三个类别直接映射到 Android Auto 文档化的合规性要求 [8]：T1 对应 MediaSession 回调要求，T2 对应 MediaBrowser 层级要求，T3 对应语音操作要求。这种映射表明我们的分类法涵盖了平台的基本合规维度。虽然可能存在额外的边界情况，但这三个类别代表了所有 Android Auto 媒体应用必须满足的强制性要求。

迈向自动化检测。我们对 98 个 Android Auto 违规案例的分析揭示了跨应用的重复模式及相似的修复方法。例如，缺失 onGetRoot() 和 onLoadChildren() UI 回调（第 3 节）出现在多个代码仓库中，且解决方案相同。这种重复性，加上开发者参考其他应用修复方法的证据，表明合规性知识可以被泛化和自动化。表 1 显示，违规行为集中在三个核心要求周围，且具有可识别的根本原因。我们系统地从中提取了合规性检查规则，并设计了 AutoComply，专门针对 Android Auto 特有的模式：缺失的 MediaSession 回调（T1）、

[来源页 5]
理解并检测 Android Auto 应用中的平台特定违规  AST '26，2026 年 4 月 13–14 日，巴西里约热内卢

不正确的 MediaBrowserService 实现（T2）以及缺失的语音命令处理（T3）。

1  public class MusicService
  2
  3  extends MediaBrowserServiceCompat {
4  @Override
  5  public void onCreate() {
  6  super.onCreate();
3  动机示例  7  // 仅初始化 MediaSession
  8  }
为了说明 Android Auto 合规性检查的重要性，  9
  10  // 关键问题：缺少 onGetRoot() 和 onLoadChildren()
我们展示了一个真实案例，其中微妙的实现漏洞  11  // 结果：Android Auto 无法构建 UI 层级
完全破坏了车载用户体验。此示例  12  }

基于开发者报告和问题跟踪系统，突出显示了  代码 2：有问题的实现
现有静态分析工具无法检测到、但我们的 AutoComply 方法能够识别的问题类型。  1  public class MusicService
案例研究：缺少媒体浏览器接口。考虑一个音乐  2
  3
  extends MediaBrowserServiceCompat {

流媒体应用，其实现如代码 2 所示，在 Android 手机上运行完美，  4  @Override
  5  public void onCreate() {
但连接到 Android Auto 时无法显示任何用户界面  6  super.onCreate();
（类似于图 1）。用户报告称，  7  // MediaSession 初始化
  8  }
虽然该应用出现在 Android Auto 启动器中，但选择它后  9
会导致空白屏幕，没有可见的播放列表、专辑或歌曲。  10
  11
  // 新增：主机调用的回调
  @Override
这造成了一种令人沮丧的用户体验，驾驶员无法  12  public BrowserRoot onGetRoot(...) {
通过车辆的信息娱乐系统访问他们的音乐库。  13
  14
  if (isValidAutoClient(...)) {
  return new BrowserRoot(
问题表现。当用户将设备连接到  15  MEDIA_ROOT_ID, null);
Android Auto 并启动音乐应用时，他们会遇到  16  }
以下行为：(i) 应用图标出现在汽车的信息娱乐  17  return new BrowserRoot(
系统中。(ii) 媒体浏览界面未出现。  18  EMPTY_ROOT_ID, null);
  19  }
(iii) 如果从手机启动，后台音频播放可以工作，  20
但车内没有可用的控制功能。(iv) Android Auto 系统日志  21
  22  @Override
  public void onLoadChildren(...) {
  23  ...
  24  }
  result.sendResult(mediaItems);
显示连接尝试，但不会建立媒体层级。26  }  
此问题表明，尽管应用在手机上运行正常，但 Android Auto 集成完全失败。从安全角度来看，这会迫使驾驶员直接操作手机，而这正是 Android Auto 旨在防止的行为。

**根本原因分析。** 我们的调查显示，该应用实现了 MediaBrowserService，但提供的回调实现不完整。具体来说，开发者实现了服务类和基本的生命周期方法，但未能正确实现 Android Auto UI 渲染所需的媒体浏览回调。

**正确实现。** 代码清单 3 展示了解决用户界面问题的修正实现。此版本返回有效的 BrowserRoot 对象及适当的媒体层级标识符，并通过始终调用 `result.sendResult()` 正确实现了异步媒体加载模式。它还包含了用于安全性和合规性的客户端验证，并提供了一个结构化的媒体层级，使 Android Auto 能够按预期生成和显示用户界面。

### 3.1 为什么现有工具无法检测此问题

标准静态分析工具由于根本性的架构不匹配，无法检测到 Android Auto 合规性违规：

**核心问题：** 像 FlowDroid [4] 这样的传统静态分析器仅建模应用发起的控制流，而遗漏了定义 Android Auto 执行模型的主机发起的回调调用。

**缺失入口点。** FlowDroid [4] 及类似工具从标准的 Android 入口点（Activity 生命周期方法）构建过程间控制流图（ICFG）。然而，关键的 Android Auto 回调，如 `onGetRoot()` 和 `onLoadChildren()`，是由车辆的信息娱乐系统调用的，而非应用或 Android 框架。这些主机驱动的回调在传统分析中永远不会作为入口点出现。

**不完整的控制流。** 传统的 ICFG 分析捕获：
`onCreate() → bindService() → [分析在此处停止]`
车辆系统随后对 `onGetRoot()` 和 `onLoadChildren()` 的调用发生在此流程之外，使其在分析中不可见。

**肤浅的 Lint 检查。** Android Lint [16] 仅包含基本的 Auto 检查（例如，语音意图过滤器、服务注册），但并未对正确内容渲染所需的服务-回调架构进行建模。

**我们的解决方案。** AutoComply 构建了一个汽车控制流图（CCFG），通过合成边（图 2）显式地对主机调用进行建模，捕获包括外部回调调用在内的完整执行路径。

### 3.2 经验教训：为什么 Android Auto 需要专门分析

**挑战 1：反向控制架构。** 标准 Android 应用通过直接方法调用（`setContentView()`）控制 UI 渲染。

[来源第 6 页]
AST '26，2026 年 4 月 13–14 日，巴西里约热内卢  Moshood A. Fakorede 和 Umar Farooq
<application>
  ….
  app_desc.xml  车载控制流图
  <meta-data
  android:name="com.google.android
  .gms.car.application"
  android:resource="@xml/app_desc"
  />
  …  more.xml  —  媒体播放检查器
  </application>
  ….  —  用户界面检查器
  AndroidManifest.xml  —  语音命令检查器
  Android Auto  …
  应用  Android Auto 功能  Android Auto
  配置分析  & 元数据  静态分析  合规性结果

图 4：AutoComply 概览：流程从配置分析开始，提取 Android Auto 功能和元数据，随后进行静态分析，并生成 Android Auto 合规性结果。
`findViewById()`。Android Auto 反转了这一模型：车辆系统通过直接调用应用回调（例如 `onGetRoot()`、`onPlayFromSearch()`）来控制何时以及如何请求内容。因此，开发者必须通过实现 Auto 特定的回调来确保其应用能正确响应这些外部调用。生成的 CCFG 同时对应用发起和主机发起的执行进行建模，从而支持对整个应用的合规性推理。


![图 4](articles/a50/images/a50-005.png)


**合规性检查。** 专门的检查器遍历 CCFG，以识别我们在形成性研究中发现的合规性类别违规：(C1) 媒体播放、(C2) 用户界面和 (C3) 语音命令处理。每个检查器都会验证相关回调的存在性、连通性和语义正确性。此分析流程将配置数据与代码级控制流连接起来，生成可操作的报告，帮助开发者解决合规性问题。

### 4.2 车载控制流图构建

为了在 Android Auto 的主机调用执行模型下进行静态推理，车载控制流图 (CCFG) 用主机驱动的入口点增强了应用的控制流图。

给定一个具有传统 ICFG \( G_{base} = (V_{base}, E_{base}) \) 的应用 \( A \)，AutoComply 构建：\( G_{car} = (V_{base} \cup V_{host}, E_{base} \cup E_{host}) \)，其中每个节点 \( v_h \in V_{host} \) 代表一个由主机调用的回调（例如 `onGetRoot()`、`onLoadChildren()`、`onPlayFromSearch()`）。每条边 \( (v_i, v_h) \in E_{host} \) 模拟一次主机触发的调用，通过解析清单声明（例如 `<meta-data>`、`<service>`）并将其映射到其实现的服务类来推导得出。

图 2 展示了这种增强。新的边（以绿色显示）将系统调用的方法连接到其对应的应用回调，捕获了传统静态分析遗漏的控制转移。通过对这些主机发起的路径进行建模，AutoComply 能够精确推理构成 UI 渲染、媒体播放和语音命令支持基础的执行流。

算法 1 形式化了这一过程：算法 1 的第 1-9 行捕获了此构建过程。`ExtractMetadata` 读取元数据。
AutoComply 概览


![算法 1](articles/a50/images/a50-001.png)


如图 4 所示，分析过程分为三个阶段：

**配置分析。** AutoComply 首先解析配置工件（例如 AndroidManifest.xml、automotive_app_desc.xml），以提取 Android Auto 特定的元数据，例如 `<meta-data>` 条目、服务声明和 intent 过滤器。此步骤识别出表明支持 Android Auto 的候选组件（例如 MediaBrowserService、MediaSessionCompat）。

**车载控制流图构建。** 基于提取的元数据，该框架扩展了传统的 ICFG，以包含主机驱动的控制流。这些控制流代表了车辆信息娱乐系统或 Assistant 调用应用回调的交互。

`autoMetadata`、`ConstructBaseICFG` 构建 `G_base`、`InitializeCFG` 准备结构，而 `GetCallbacks` 枚举并将 Android Auto 回调链接到它们各自的组件。以下专门的检查器作用于算法 1 的第 10–14 行，并检查这些回调是否按照 Android Auto 规则实现，例如返回有效的浏览层次结构和使用正确的标志。

### 4.3 合规性检查器

AutoComply 采用了三个专门的检查器：C1 – 媒体播放检查器、C2 – 用户界面检查器和 C3 – 语音命令检查器，以解决我们研究中（第 2 节）识别出的特定问题类型。

[来源页 7]
理解并检测 Android Auto 应用中的平台特定违规行为  AST '26，2026 年 4 月 13–14 日，巴西里约热内卢
算法1：Android Auto 合规性分析  
输入：一个APK文件 `apk`  
输出：检测到的合规性问题  
1 `autoMetadata` ← ExtractMetadata(`apk.manifest`)  
2 `Gbase` ← ConstructBaseICFG(`apk`)  
3 `ccfg` ← InitializeCCFG(`apk`)  
4 `requiredCallbacks` ← InitializeCallbacks()  
5 **for each** `autoComponent` **in** `autoMetadata.components` **do**  
6   `callbacks` ← GetCallbacks(`autoComponent`)  
7   AddCallbackNodes(`ccfg`, `callbacks`)  
8   ConnectCallbackEdges(`ccfg`, `callbacks`)  
9 **end**  
10 **for each** `cb` **in** `requiredCallbacks` **do**  
11   **if** ¬IsCompliant(`ccfg`, `autoComponent`, `cb`) **then**  
12     报告Auto合规性问题  
13   **end**  
14 **end**  

C1 – 媒体播放检查器。Android Auto要求应用通过一组特定的回调与车辆信息娱乐系统交互，这些回调由平台在运行时调用。这些回调并非由应用内部的用户操作触发，而是由Android Auto运行时响应驾驶员与汽车界面（屏幕或硬件按钮）的交互或语音命令而触发。因此，开发者必须实现诸如 `onPlay()`、`onPause()`、`onStop()`、`onSkipToNext()`、`onSkipToPrevious()` 和 `onPlayFromMediaId()` 等方法，以处理由车辆系统外部生成的媒体播放请求。  
为了评估合规性，检查器首先将这些媒体相关回调作为节点提取到CCFG中。它验证这些回调是否以正确的签名存在，并分析其控制流，以确保所有执行路径都返回有效的 `BrowserRoot` 对象（在 `onGetRoot()` 中），并且 `sendResult()` 在 `onLoadChildren()` 中按需被调用。  
检查器还验证应用是否提供了非空且结构正确的媒体或导航项目层次结构，这对于Android Auto在仪表盘上生成可用的用户界面至关重要。此外，分析还会审查客户端验证逻辑和错误处理，以识别可能导致驾驶员出现空白屏幕、空列表或无响应菜单的情况。任何缺陷，例如缺少回调、方法签名错误、媒体层次结构不完整或错误处理薄弱，都会被标记为用户界面合规性违规。  

C3 – 语音命令检查器。为了确保安全和无干扰驾驶，Android Auto要求应用完全支持语音交互，以便驾驶员无需将手离开方向盘即可控制播放和导航。语音命令合规性检查器使用CCFG来评估应用是否实现了平台对语音命令支持的要求。在Android Auto环境中，系统会调用 `onPlayFromSearch()` 回调，以响应驾驶员的语音命令或通过Google Assistant发出的请求。与标准Android应用中的回调不同，这些方法是由平台外部触发的，而不是通过应用界面内的直接用户交互。  
为了评估合规性，检查器识别CCFG中所有由Assistant驱动的回调，主要关注应用 `MediaSessionCompat.Callback` 实现中的 `onPlayFromSearch()`。它验证这些方法的存在性和正确签名，并应用控制流分析以确保语音命令输入被正确处理。检查器还会检查命令参数是否被验证、播放状态是否被适当更新，以及错误或无法识别的请求是否被优雅处理，以避免静默失败。任何缺失、不完整或实现不正确的语音命令处理器，以及
MediaSessionCompat.Callback 中所有必需方法的实现，并确认每个回调在控制流图中正确连接。通过数据流分析，检查器检验这些回调是否调用了适当的播放或资源管理逻辑，从而验证平台请求的媒体操作是否得到正确处理。该分析还评估应用在每个回调中是否有效管理大型媒体文件和缓冲区等资源，以及是否处理了任何错误条件或边界情况，以防止播放过程中出现故障或性能下降。任何缺失、不完整或实现错误的回调，以及资源管理或播放处理问题，均被报告为合规违规。所有发现结果都映射到特定的 CCFG 节点，为开发者提供明确的指导，以纠正媒体播放问题并满足 Android Auto 合规要求。

C2 – 用户界面检查器。在 Android Auto 中，车辆的信息娱乐系统依赖诸如 onGetRoot() 和 onLoadChildren() 之类的回调，来动态填充和显示供驾驶员使用的媒体或导航层级结构。该检查器首先识别应用中相关的 MediaBrowserServiceCompat 组件，并在 CCFG 中定位 onGetRoot() 和 onLoadChildren() 对应的节点。然后，它检查这两个方法是否都已实现，并确认每个回调在控制流图中正确连接。通过数据流分析，检查器检验这些回调是否调用了适当的播放或资源管理逻辑，从而验证平台请求的媒体操作是否得到正确处理。该分析还评估应用在每个回调中是否有效管理大型媒体文件和缓冲区等资源，以及是否处理了任何错误条件或边界情况，以防止播放过程中出现故障或性能下降。任何缺失、不完整或实现错误的回调，以及资源管理或播放处理问题，均被报告为合规违规。所有发现结果都映射到特定的 CCFG 节点，为开发者提供明确的指导，以纠正媒体播放问题并满足 Android Auto 合规要求。

5 评估

本节在真实世界的 Android Auto 应用上评估 AutoComply，展示其在检测合规违规方面的有效性、相对于现有工具的优势，以及对开发者的实际价值。我们探讨以下研究问题：

• RQ2（有效性）：AutoComply 能否有效且精确地检测真实应用中的 Android Auto 合规问题？
• RQ3（对比）：AutoComply 在覆盖范围和准确性方面与现有工具相比如何？
• RQ4（实用性）：开发者是否认可并处理 AutoComply 检测到的问题？

5.1 方法

为了评估 Android Auto 应用中的合规违规情况，我们通过代码搜索，收集了来自 GitHub [13] 的开源应用数据集，搜索条件为在其 AndroidManifest.xml 中包含 Android Auto 相关声明的仓库。我们使用的关键词是 com.google.android.gms.car.application 和 android.media.browse.MediaBrowserService。我们收集了应用

[来源页 8]
AST '26，2026年4月13-14日，巴西里约热内卢 Moshood A. Fakorede 和 Umar Farooq
表 2：对选定的 Android Auto 应用分别应用 Android Lint 和 AutoComply 后的详细静态分析结果。星标：GitHub 星标数；下载量：Google Play 下载量；KLOC：源代码规模（千行）；提交：最新提交哈希值；TP：真阳性；FP：假阳性；时间（秒）：分析耗时（秒）。


![表 2](articles/a50/images/a50-007.png)


| # | 仓库 | 星标 | 下载量 | KLOC | 提交 | Android Lint | | | AutoComply | | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | TP | FP | 时间 | TP | FP | 时间 |
| 1 | anandnet/Harmony-Music [1] | 1.4K | – | 35 | ff91d19 | 0 | 0 | 1 | 3 | 0 | 1 |
| 2 | antoinepirlot/Satunes [2] | 38 | – | 138.8 | 24e3933 | 0 | 0 | 1 | 2 | 0 | 18 |
| 3 | DJDoubleD/refreezer [9] | 433 | 49K | 34.7 | aecf242 | 0 | 0 | 1 | 1 | 0 | 4 |
| 4 | gokadzev/Musify [15] | 2.4K | 467K | 9.5 | f524674 | 0 | 0 | 1 | 3 | 0 | 2 |
| 5 | jellyfin/jellyfin-android [20] | 1.7K | 1M+ | 158.9 | 7886df9 | 0 | 0 | 140 | 2 | 0 | 7 |
| 6 | KRTirtho/spotube [21] | 33.9K | – | 68.2 | 8c1337d | 0 | 0 | 1 | 3 | 0 | 2 |
| 7 | LISTEN-moe/android-app [25] | 258 | – | 90.4 | 4194aeb | 0 | 0 | 30 | 2 | 0 | 3 |
| 8 | namidaco/namida [32] | 2.9K | 289K | 92.9 | 675dc79 | 0 | 0 | 1 | 2 | 0 | 3 |
| 9 | nextcloud/news-android [33] | 705 | 5K+ | 223.5 | 9636d61 | 0 | 0 | 18 | 1 | 0 | 5 |
| 10 | nt4f04uNd/sweyer [34] | 209 | – | 27.5 | e5abe5a | 0 | 0 | 1 | 3 | 0 | 2 |
| 11 | OxygenCobalt/Auxio [35] | 2.3K | – | 47.9 | fce77ec | 1 | 0 | 198 | 1 | 0 | 6 |
| 12 | quran/quran_android [36] | 2.1K | 50M+ | 58.2 | f5bd3dc | 0 | 0 | 138 | 1 | 0 | 6 |
| 13 | Simple-Music-Player [40] | 1.3K | – | 215.3 | 498086a | 0 | 0 | 64 | 1 | 0 | 8 |
| 14 | sosauce/CuteMusic [41] | 363 | 4K | 30.4 | 97bb20b | 1 | 0 | 119 | 1 | 0 | 2 |
| 15 | timusus/Shuttle2 [42] | 208 | – | 295.5 | 6fd520f | 0 | 0 | 315 | 1 | 0 | 21 |
| 总计问题数 / 几何平均时间（秒） | | | | | | 2 | 0 | 11.1 | 27 | 0 | 4.2 |
（i）在2024年1月之后有提交记录（即处于活跃维护状态），（ii）至少获得30颗星且非复刻仓库，（iii）拥有公开的问题跟踪系统（用于提交问题报告）。接下来，我们在真实车辆中测试了这些应用，以验证检测到的问题在实际执行环境中的表现。所有识别出的问题均经过人工验证，确认其对应用行为的影响。如本文后续所述，已验证的问题也已报告给开发者，从而强化了AutoComply的实际相关性。本次评估考察了该工具在准确检测Auto合规性违规的同时，最大限度减少错误检测的能力。结果汇总于表2的AutoComply列中。

问题检测准确性。在评估的应用中，AutoComply正确识别了27个合规性问题，未报告任何误报，也未遗漏任何预期违规。无漏报表明该工具成功捕获了所有相关的合规性问题，而无误报则说明其检测结果高度可靠。这些结果凸显了AutoComply强大的检测能力，为开发者提供了精确且可操作的发现。

讨论。如前所述，跨平台应用可能以不同方式实现Android Auto功能，需要AutoComply提供额外支持以处理此类差异。同样，集成C/C++的应用可能在主Java/Kotlin代码库之外引入合规性相关逻辑，这需要进一步增强。虽然AutoComply在基于Java/Kotlin的Android Auto应用中表现极为出色，但其对多语言项目的适用性仍需进一步评估。许多现代Android Auto应用集成了JavaScript（例如React-Native）、Dart（即Flutter）来实现UI渲染或媒体播放等功能。由于AutoComply主要分析Java/Kotlin代码，它可能无法完全覆盖这些语言编写的合规性逻辑。

该数据集Corpus-G包含31个Android Auto应用，总计650万行代码。源代码的可用性使得可以直接比较AutoComply与Android Lint [16]，从而全面评估它们的检测能力。收集的应用在功能、规模和复杂度上各不相同，为分析Android Auto开发中的合规性挑战提供了均衡的样本。

Android Lint [16]是Google提供的静态分析工具，用于检测Android应用中的潜在问题。它包含针对Android Auto的基本合规性检查，主要关注媒体播放合规性。在我们的评估中，我们以Android Lint为基线，将其问题检测能力与AutoComply进行对比，突出覆盖范围和准确性的差异。

我们的实验在一台配备Intel Core i7 2.7 GHz四核处理器和16GB内存的Apple MacBook Pro上进行，这反映了大多数应用开发者可及的典型系统配置。在物理设备测试中，我们使用了运行Android 14.0的Google Pixel 7a。

5.2 RQ2：AutoComply的有效性

为评估AutoComply的适用性，我们将其应用于Corpus-G——一个包含31个涵盖不同类别的开源Android Auto应用的数据集。目标是评估AutoComply能否有效检测各种真实世界应用中的合规性问题。
并在大规模分析中保持计算效率。我们的分析检测到了用其他语言实现的合规相关逻辑，这可能导致混合应用中出现误报。  
分析发现，15个应用中存在27个合规问题，涉及媒体播放、UI约束和语音命令处理。这些发现表明，即使在积极维护的应用中，Android Auto合规挑战也很常见。每个应用的几何平均分析时间为4.2秒，表明AutoComply能够高效分析不同复杂度的应用，而不会带来显著开销。  

对RQ2的回答：AutoComply在检测Android Auto合规问题方面实现了高精度，正确识别了27个问题，且没有误报或漏报。  
这些结果表明，AutoComply能够对真实世界的Android Auto应用提供可靠的合规检查。  

[来源页9]  
理解并检测Android Auto应用中的平台特定违规行为  AST '26，2026年4月13–14日，巴西里约热内卢
5.3 研究问题3：与现有工具的比较

**发现的问题概述。** AutoComply 在15个应用中检测到27个合规违规问题，分布如下：10个UI违规（T2）、7个媒体播放违规（T1）和10个语音命令违规（T3）。检测到的问题涵盖了分类体系中的所有三个违规类别，验证了AutoComply对Android Auto合规要求的全面覆盖。

**问题覆盖范围与准确性。** 表2的结果表明，AutoComply提供的问题覆盖范围远大于Android Lint。Android Lint仅检测到2个合规问题，而AutoComply在同一组15个应用中识别出27个问题——增加了13倍。这表明Android Lint内置的合规检查（仅关注语音搜索问题）可能会忽略许多实际问题。相比之下，AutoComply专门设计用于捕获与Android Auto相关的约束，包括UI约束、媒体播放和语音命令处理，这些对于合规性至关重要。此外，AutoComply能够检测到Android Lint发现的所有两个问题。

两个工具均报告零误报，意味着每个检测到的问题都是有效的合规违规。然而，AutoComply能够检测到更广泛的问题范围，表明其对Android Lint未能识别的实际合规问题具有更高的敏感性。

**性能效率。** AutoComply实现了显著更好的性能，分析应用的几何平均时间为4.2秒，而Android Lint为11.1秒——性能提升超过2倍。这种效率使AutoComply在实际应用中更具实用性。

**已发现问题的概述。** AutoComply在15个应用中检测到27个合规违规，分布如下：10个UI违规（T2）、7个媒体播放违规（T1）和10个语音命令违规（T3）。检测到的问题涵盖了分类体系中的所有三个违规类别，验证了AutoComply对Android Auto合规要求的全面覆盖。

UI违规主要涉及缺失`onGetRoot()`或`onLoadChildren()`回调，导致内容无法在车辆屏幕上显示。媒体播放违规包括不完整的回调实现（例如，缺失`onStop()`），导致播放控制期间出现意外行为。语音命令违规包括缺失意图过滤器或未实现`onPlayFromSearch()`回调，阻止了Google Assistant集成。值得注意的是，多个应用存在多种违规类型，例如，一些应用同时存在UI渲染问题和语音命令缺陷，表明Android Auto合规需要同时关注多个平台要求。所有检测到的违规都与我们形成性研究中识别的模式相匹配，证明AutoComply成功地将合规检查规则泛化到了训练数据集之外。

**开发者响应与参与度。** 在报告的27个问题中，开发者迄今已响应了14个。八个问题已被修复并合并到生产版本中，而六个已确认的问题计划在未来的版本中修复。

开发者的响应分为三种模式。首先，一些开发者热情地立即修复，发布更新版本并请求验证问题是否已解决。这些开发者将报告视为高优先级用户问题。
在实际使用中，该工具使开发者能够快速发现问题并改善体验。其次，其他开发者虽然认可这些问题，但表示资源受限，并对附带文档参考的详细报告表示赞赏，同时指出会在时间允许时处理这些问题。一位开发者将 Android Auto 支持描述为“只需极少的调整”，并承诺将其保留在开发路线图中。第三，部分开发者因时间限制寻求社区帮助，其中一位请求拉取请求贡献，这种响应模式得益于我们提供的包含可运行示例的详细报告。

值得注意的是，一位开发者承认了潜在的用户体验改进，但对影响其开发优先级的框架依赖表达了更广泛的担忧。尽管情况各异，所有已修复的问题均在一到四周内得到解决，这表明 AutoComply 能够识别出开发者认为有价值的可操作问题。这种响应差异反映了典型的开源动态：维护者的可用性和项目优先级影响修复时间线，而非问题本身的有效性。

对应用质量的影响。对于已修复的 8 个问题，我们验证了修复措施的正确实施以及合规违规问题的解决。我们在更新后的版本上重新运行 AutoComply，确认之前标记的类别中违规数为零。这些修复通过启用之前失效的功能直接改善了用户体验：原本显示空白屏幕的应用现在能正确显示内容层级，媒体播放控件在所有回调中均能正常工作，语音命令也按预期运行。这些修复表明 AutoComply 能够检测出真实存在的问题。

针对 RQ3 的回答：AutoComply 显著优于 Android Lint，检测到 27 个问题（后者仅检测到 2 个），且两个工具均报告零误报。此外，AutoComply 的运行速度是 Android Lint 的两倍以上，使其成为 Android Auto 合规性分析更全面、更高效的解决方案。

这种性能提升源于两种工具运行方式的根本差异。Android Lint 分析源代码，需要处理多个源文件，从而增加了处理时间。相比之下，AutoComply 直接对 APK 文件进行操作，并利用 CCFG 更高效地建模应用执行过程。这使得合规性问题的检测更快、更精确，使 AutoComply 在效果和计算效率上都更胜一筹。

5.4 RQ4：AutoComply 的实用性

为评估开发者是否认为 AutoComply 检测到的违规行为具有可操作性，我们通过 GitHub 问题跟踪器将所有 27 个合规性问题报告给各自的应用开发者。每份报告均采用结构化格式，包括：(1) 清晰的问题描述及可观察到的症状，(2) 识别缺失或配置错误的 Android Auto API 的根本原因分析，(3) 官方 Android Auto 文档的链接，以及 (4) 类似应用中成功实现的参考。为避免给维护者造成过多负担，我们将每个应用检测到的所有问题合并为一个文档完善的单一错误报告。

[来源页 10]
AST '26，2026年4月13–14日，巴西里约热内卢 Moshood A. Fakorede 和 Umar Farooq
合规违规问题一旦得到解决，就能显著提升 Android Auto 应用的质量与安全性。像 FlowDroid [4] 这样的静态分析工具，通过构建过程间控制流图（ICFG），为 Android 应用提供精确的污点分析。然而，正如我们在第 3 节中展示的，传统的 ICFG 从根本上无法捕获 Android Auto 合规所必需的主机驱动回调，因为它们只建模应用发起的流程。Android Lint [16] 包含基本的 Android Auto 检查，主要验证清单声明，但我们的评估（第 5 节）显示，与 AutoComply 检测到的 27 个问题相比，它只能发现 2 个。Lint 基于规则的方法缺乏检测缺失回调实现或媒体播放处理程序所需的深层控制流分析。其他研究已经解决了竞态条件和能量错误 [17, 18, 28]、网络和 GPS 问题 [23]、应用质量 [3, 5, 24, 27, 31]、配置变更 [11, 12, 37] 以及内存泄漏 [46]。虽然这些贡献提高了移动应用质量，但它们针对的是通用的 Android 问题，而非 Android Auto 特有的平台合规要求。

我们的工作通过分析 98 个真实世界的问题，首次对 Android Auto 合规性进行了全面研究，引入了汽车控制流图（CCFG）来建模传统分析不可见的主机调用回调，并通过检测到的 27 个违规和 8 个开发者确认的修复展示了实际影响。与专注于通用 Android 兼容性或安全性的现有工具不同，AutoComply 系统地检测 Android Auto 反向控制架构特有的合规违规。

**回答 RQ4：** AutoComply 能有效识别开发者认为有价值的、可操作的合规违规。所有已修复的问题均经验证解决了检测到的违规。积极的反馈、快速的修复采纳以及可衡量的质量改进表明，AutoComply 为开发者提供了实用价值。

6 有效性威胁

**外部有效性。** AutoComply 主要针对使用 Java 和 Kotlin 编写的应用进行评估，这限制了其对使用 C#、Xamarin 或原生 C/C++ 的跨平台应用的适用性。虽然这些平台中的许多目前不支持 Android Auto，但排除它们可能会影响我们结果的普适性。

**构造有效性。** 我们的评估侧重于特定的 Android Auto 合规问题，但未涵盖运行时性能或用户交互模式，这意味着某些问题可能未被检测到。代码混淆也带来了挑战，因为它会修改类名和控制流，可能影响 AutoComply 的准确性并导致误报。

**结论有效性。** 分析时间随应用复杂度而变化，更复杂的应用需要更长的处理时间。虽然这不影响检测准确性，但较长的运行时间可能会影响开发者的工作流程。此外，尽管我们的数据集中包含了广泛使用的应用，但语料库可能无法完全代表整个 Android Auto 生态系统，这可能会影响我们结论的更广泛适用性。

7 相关工作

移动应用的可靠性和兼容性问题已被广泛研究。静态分析工具如 FlowDroid [4] 通过构建 ICFG 为 Android 应用提供精确的污点分析。然而，正如我们在第 3 节中展示的，传统的 ICFG 从根本上无法捕获 Android Auto 合规所必需的主机驱动回调，因为它们只建模应用发起的流程。Android Lint [16] 包含基本的 Android Auto 检查，主要验证清单声明，但我们的评估（第 5 节）显示，与 AutoComply 检测到的 27 个问题相比，它只能发现 2 个。Lint 基于规则的方法缺乏检测缺失回调实现或媒体播放处理程序所需的深层控制流分析。其他研究已经解决了竞态条件和能量错误 [17, 18, 28]、网络和 GPS 问题 [23]、应用质量 [3, 5, 24, 27, 31]、配置变更 [11, 12, 37] 以及内存泄漏 [46]。虽然这些贡献提高了移动应用质量，但它们针对的是通用的 Android 问题，而非 Android Auto 特有的平台合规要求。

我们的工作通过分析 98 个真实世界的问题，首次对 Android Auto 合规性进行了全面研究，引入了汽车控制流图（CCFG）来建模传统分析不可见的主机调用回调，并展示了实际影响：检测到 27 个违规，并提供了 8 个开发者确认的修复。与专注于通用 Android 兼容性或安全性的现有工具不同，AutoComply 系统地检测 Android Auto 反向控制架构特有的合规违规。

8 结论

尽管可用的 Android 应用数量庞大，数以百万计，但符合 Android Auto 合规要求的应用数量却少得惊人。这种差异凸显了开发者在为其应用适配汽车平台时所面临的重大挑战。在本文中，我们对这些挑战进行了全面调查。我们的研究揭示，用户界面
在 Android 生态系统中，碎片化导致的兼容性问题已被广泛研究 [6, 19, 22, 26, 38, 43, 44]。Wei 等人 [44] 描述了碎片化引发的兼容性问题，并提出了用于静态检测的 FicFinder。他们的后续工作 Pivot [45] 则识别跨 Android 版本和设备的兼容性问题。Huang 等人 [19] 开发了 CIDER，用于检测 API 演化带来的回调兼容性问题；Li 等人 [22] 创建了 CiD，用于识别 API 变更导致的不兼容。这些工作聚焦于标准 Android 中的设备碎片化和操作系统版本兼容性，而我们的工作则针对 Android Auto 独特的基于服务的架构（车辆系统在此架构中外部调用应用回调）解决平台特定的合规性问题。

针对 Android Auto 的专门研究仍然有限。Zhang 等人 [47] 开发了测试手机与车辆仪表盘之间消息同步和 UI 一致性的技术，主要关注消息传递功能。虽然这项工作很有价值，但它并未解决影响大多数 Android Auto 应用的更广泛的合规性挑战，包括基于服务的架构要求、媒体播放回调或语音命令集成。Mandal 等人 [29, 30] 探索了 Android Auto 应用中的安全漏洞，重点关注隐私泄露和恶意行为。他们的工作假设应用功能合规，并针对安全问题，而我们的工作则解决阻止应用在 Android Auto 环境中正常工作的根本性实现缺陷。

问题、媒体播放错误和语音命令集成错误通常由不兼容引起，开发者只能手动进行问题检测。为应对这些挑战，我们引入了 AutoComply，一种新颖的静态分析工具，专门用于检测 Android Auto 应用中的合规性问题。AutoComply 应用静态分析技术来识别潜在问题，为开发者提供可操作的见解，以增强其应用的可靠性。我们在 31 个 Android 应用上对 AutoComply 的评估证明了其有效性，共识别出 27 个合规性问题。这项工作为 Android Auto 开发这一有限的研究领域做出了贡献，提供了一种在开发过程早期检测合规性问题的实用解决方案。展望未来，我们计划扩展 AutoComply 的能力，以覆盖更多功能，并增加对动态分析的支持，用于检测运行时问题。

致谢
本材料基于美国国家科学基金会（NSF）资助号 2449694 以及路易斯安那州董事会部分支持的工作。本文表达的任何观点、发现、结论或建议均为作者个人观点，不一定反映 NSF 或路易斯安那州董事会的看法。

[来源页 11]
理解与检测 Android Auto 应用中的平台特定违规行为  AST '26，2026 年 4 月 13–14 日，巴西里约热内卢
参考文献

[1] anandnet. 2023. 跨平台音乐流媒体应用。https://github.com/anandnet/Harmony-Music/。访问日期：2024-08-14。

[2] Antoinepirlot. 2024. 适用于 Android Lollipop 5.1.1+ 且兼容 Android Auto 的现代 MP3 播放器，用于播放本地音乐文件。https://github.com/antoinepirlot/Satunes。访问日期：2024-08-14。

[3] Niaz Arijo, Reiko Heckel, Mirco Tribastone, 和 Stephen Gilmore. 2011. 移动应用的模块化性能建模。载于《ACM SIGSOFT 软件工程笔记》，第 36 卷。ACM，第 329–334 页。

[4] Steven Arzt, Siegfried Rasthofer, Christian Fritz, Eric Bodden, Alexandre Bartel, Jacques Klein, Yves Le Traon, Damien Octeau, 和 Patrick McDaniel. 2014. FlowDroid：针对 Android 应用的精确上下文、流、字段、对象敏感及生命周期感知的污点分析。载于《第 35 届 ACM SIGPLAN 编程语言设计与实现会议论文集》（英国爱丁堡）（PLDI '14）。ACM，纽约，NY，美国，第 259–269 页。https://doi.org/10.1145/2594291.2594299

[5] Luca Berardinelli, Vittorio Cortellessa, 和 Antinisca Di Marco. 2010. 上下文感知移动软件系统的性能建模与分析。《软件工程基础方法》（2010），第 353–367 页。

[6] Haipeng Cai, Ziyi Zhang, Li Li, 和 Xiaoqin Fu. 2019. Android 中应用不兼容性的大规模研究。载于《第 28 届 ACM SIGSOFT 国际软件测试与分析研讨会论文集》。第 216–227 页。

[7] L. Ceci. 2023. 主要应用商店中的应用数量。https://www.statista.com/statistics/276623/number-of-apps-available-in-leading-app-stores/。访问日期：2023-11-06。

[25] Listen-moe. 2021. 官方 LISTEN.moe Android 应用。https://github.com/LISTEN-moe/android-app。访问日期：2024-08-14。

[26] Pei Liu, Li Li, Yichun Yan, Mattia Fazzini, 和 John Grundy. 2021. 识别并表征 Android API 中静默演进的方法。载于《2021 年 IEEE/ACM 第 43 届国际软件工程会议：软件工程实践（ICSE-SEIP）》。IEEE，第 308–317 页。

[27] Yepang Liu, Chang Xu, 和 Shing-Chi Cheung. 2014. 智能手机应用性能缺陷的表征与检测。载于《第 36 届国际软件工程会议论文集》。ACM，第 1013–1024 页。

[28] Pallavi Maiya, Aditya Kanade, 和 Rupak Majumdar. 2014. Android 应用的竞态检测。载于《ACM SIGPLAN 通知》，第 49 卷。ACM，第 316–325 页。

[29] Amit Kr Mandal, Agostino Cortesi, Pietro Ferrara, Federica Panarotto, 和 Fausto Spoto. 2018. Android Auto 信息娱乐应用的漏洞分析。载于《第 15 届 ACM 国际计算前沿会议论文集》。第 183–190 页。

[30] Amit Kr Mandal, Federica Panarotto, Agostino Cortesi, Pietro Ferrara, 和 Fausto Spoto. 2019. Android Auto 信息娱乐及车载诊断 II 应用的静态分析。《软件：实践与经验》49，第 7 期（2019），第 1131–1161 页。

[31] Henry Muccini, Antonio Di Francesco, 和 Patrizio Esposito. 2012. 移动应用的软件测试：挑战与未来研究方向。载于《第 7 届自动化软件测试国际研讨会论文集》。IEEE 出版社，第 29–35 页。

[32] Namidaco. [n. d.]. 一款功能丰富、美观的音乐与视频播放器，支持 YouTube，使用 Flutter 构建。https://github.com/namidaco/namida。访问日期：2024-08-14。

[33] Nextcloud. 2013. Nextcloud 新闻/订阅阅读器应用的 Android 客户端。https://github.com/...
[8] Android Developers. 2015. Android Auto. https://www.android.com/auto/. 访问日期：2024-09-03.

[9] DJDoubleD. [n. d.]. 基于 Freezer 的 Deezer 音乐流媒体与下载替代客户端 sweyer. https://github.com/DJDoubleD/refreezer. 访问日期：2024-08-14.

[10] F-Droid. 2010. F-Droid. https://f-droid.org/en/packages/. 访问日期：2024.

[11] Umar Farooq 和 Zhijia Zhao. 2018. RuntimeDroid: 面向 Android 应用的无重启运行时变更处理. 载于第16届年度国际移动系统、应用与服务会议论文集 (德国慕尼黑) (MobiSys '18). 美国纽约: 计算机协会, 110–122. https://doi.org/10.1145/3210240.3210327

[12] Umar Farooq, Zhijia Zhao, Manu Sridharan 和 Iulian Neamtiu. 2020. LiveDroid: 在易失运行时环境中识别与保留移动应用状态. Proc. ACM Program. Lang. 4, OOPSLA, 文章编号 160 (2020年11月), 30页. https://doi.org/10.1145/3428228

[13] Github. 2016. https://github.com. 访问日期：2024.

[14] Github. 2018. https://gitlab.com. 访问日期：2024-09-03.

[15] gokadzev. [n. d.]. 释放音乐的全部潜力：通过一个应用轻松流式播放！https://github.com/gokadzev/Musify. 访问日期：2024-08-14.

[16] Google. 2025. Android Lint 规则. https://googlesamples.github.io/android-custom-lint-rules/. 访问日期：2025-02-10.

[17] Chun-Hung Hsiao, Jie Yu, Satish Narayanasamy, Ziyun Kong, Cristiano L Pereira, Gilles A Pokam, Peter M Chen 和 Jason Flinn. 2014. 事件驱动移动应用的竞态检测. ACM SIGPLAN Notices 49, 6 (2014), 326–336.

[18] Cuixiong Hu 和 Iulian Neamtiu. 2011. Android 应用的 GUI 测试自动化. 载于第6届软件测试自动化国际研讨会论文集. 计算机协会, 77–83.

[34] nt4f04uNd. [n. d.]. 使用 Flutter 构建的音乐播放器. https://github.com/nt4f04uNd/sweyer. 访问日期：2024-08-14.

[35] OxygenCobalt. 2020. 一款简洁、理性的 Android 音乐播放器. https://github.com/OxygenCobalt/Auxio. 访问日期：2024-08-14.

[36] Quran. [n. d.]. 一款 Android 古兰经阅读应用. https://github.com/quran/quran_android. 访问日期：2024-08-14.

[37] Sydur Rahaman, Umar Farooq, Iulian Neamtiu 和 Zhijia Zhao. 2023. 检测因 Android 应用终止导致的潜在用户数据保存与导出丢失. 载于2023年 IEEE/ACM 软件测试自动化国际会议 (AST). 152–162. https://doi.org/10.1109/AST58925.2023.00019

[38] Simone Scalabrino, Gabriele Bavota, Mario Linares-Vásquez, Michele Lanza 和 Rocco Oliveto. 2019. 检测 Android 中 API 兼容性问题的数据驱动解决方案：一项实证研究. 载于2019年 IEEE/ACM 第16届软件仓库挖掘国际会议 (MSR). IEEE, 288–298.

[39] Ben Schoon. 2024. 超过2亿辆汽车搭载 Android Auto，距其首次亮相已过去十年. https://9to5google.com/2024/05/16/android-auto-number-of-cars-2024/. 访问日期：2024-09-03.

[40] SimpleMobileTools. [n. d.]. 一款拥有可定制小部件、时尚界面且无广告的干净音乐播放器. https://github.com/SimpleMobileTools/Simple-Music-Player. 访问日期：2024-08-14.

[41] Sosauce. [n. d.]. CuteMusic 是一款简单、轻量且开源的 Android 离线音乐播放器应用. https://github.com/sosauce/CuteMusic. 访问日期：2024-08-14.

[42] Timusus. [n. d.]. Shuttle 音乐播放器 2.0. https://github.com/timusus/Shuttle2. 访问日期：2024-08-14.
[19] Huaxun Huang, Lili Wei, Yepang Liu, 和 Shing-Chi Cheung. 2018. 理解并检测 Android 应用的回调兼容性问题. 载于第33届 ACM/IEEE 国际自动化软件工程会议论文集. 532–542.

[20] Jellyfin. 2020. Jellyfin 的 Android 客户端. https://github.com/jellyfin/jellyfin-android/. 访问日期: 2024-08-14.

[21] KRTirtho. 2021. 一款开源跨平台 Spotify 客户端. https://github.com/KRTirtho/spotube. 访问日期: 2024-08-14.

[22] Li Li, Tegawendé F Bissyandé, Haoyu Wang, 和 Jacques Klein. 2018. Cid: 自动检测 Android 应用中与 API 相关的兼容性问题. 载于第27届 ACM SIGSOFT 国际软件测试与分析研讨会论文集. 153–163.

[23] Chieh-Jan Mike Liang, Nicholas D Lane, Niels Brouwers, Li Zhang, Börje F Karlsson, Hao Liu, Yan Liu, Jun Tang, Xiang Shan, Ranveer Chandra 等人. 2014. Caiipa: 通过上下文模糊测试实现大规模移动应用自动化测试. 载于第20届年度国际移动计算与网络会议论文集. ACM, 519–530.

[24] Max Lillack, Christian Kästner, 和 Eric Bodden. 2014. 追踪加载时配置选项. 载于第29届 ACM/IEEE 国际会议论文集.

[43] Haoyu Wang, Hongxuan Liu, Xusheng Xiao, Guozhu Meng, 和 Yao Guo. 2019. 表征 Android 应用签名问题. 载于2019年第34届 IEEE/ACM 国际自动化软件工程会议 (ASE). IEEE, 280–292.

[44] Lili Wei, Yepang Liu, 和 Shing-Chi Cheung. 2016. 驯服 Android 碎片化: 表征并检测 Android 应用的兼容性问题. 载于第31届 IEEE/ACM 国际自动化软件工程会议论文集. 226–237.

[45] Lili Wei, Yepang Liu, Shing-Chi Cheung, Huaxun Huang, Xuan Lu, 和 Xuanzhe Liu. 2018. 理解并检测 Android 应用中由碎片化引起的兼容性问题. IEEE 软件工程汇刊 46, 11 (2018), 1176–1199.

[46] Dacong Yan, Shengqian Yang, 和 Atanas Rountev. 2013. Android 应用中资源泄漏的系统性测试. 载于软件可靠性工程 (ISSRE), 2013年 IEEE 第24届国际研讨会. IEEE, 411–420.

[47] Yu Zhang, Xi Deng, Jun Yan, Hang Su, 和 Hongyu Gao. 2019. 测试 Android Auto 应用的消息流. 载于2019年 IEEE 第26届国际软件分析、演化与重构会议 (SANER). 559–563. https://doi.org/10.1109/SANER.2019.8667973
