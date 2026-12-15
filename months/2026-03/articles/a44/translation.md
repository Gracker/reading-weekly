> 原作见[原文](https://arxiv.org/abs/2508.11147v2)，原作版本页列出 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，首页另有 ACM 版权声明。本书编者借助 AI 翻译、校订并重排图文。

# 从反馈到故障：自动复现 Android 性能问题

Zhengquan Li，香港科技大学（广州），中国

Zhenhao Li，约克大学，加拿大

Sidong Feng，莫纳什大学，澳大利亚

Cuiyun Gao，哈尔滨工业大学，中国

Tao Zhang，澳门科技大学，中国

Zishuo Ding，香港科技大学（广州），中国

移动应用性能是用户体验的关键因素。然而，性能问题在开发环境中往往表现得不够明显，既难发现，也难诊断。在这种情况下，来自不同设备配置用户的应用程序评论可以提供关于新出现性能问题的及时且上下文丰富的信息。然而，与结构化的错误报告不同，应用评论由最终用户撰写，往往更加模糊，单个评论通常只提供对潜在问题的部分描述。为此，我们提出了 RevPerf，这是第一种通过利用和综合应用评论中的信息来自动复现移动应用性能问题的方法。RevPerf 通过语义检索获取互补评论，并使用提示工程整合它们，用性能问题细节丰富原始评论。然后使用执行智能体生成并执行命令来复现问题。在执行所有必要步骤后，系统结合多方面检测方法，通过在复现过程中监控 Android 日志、GUI 变化和系统资源利用率来识别性能问题。实验结果表明，我们提出的框架在构建的数据集上实现了 72.73% 的性能问题复现成功率，比最佳基线高出 27.28%。

ACM 参考文献格式：

Zhengquan Li, Zhenhao Li, Sidong Feng, Cuiyun Gao, Tao Zhang, and Zishuo Ding. 2026. From Feedback to Failure: Automated Android Performance Issue Reproduction. In Proceedings of . ACM, New York, NY, USA, 22 pages. https://doi.org/10.1145/nnnnnnn.nnnnnnn

## 1 引言

移动应用已成为日常生活不可或缺的一部分，仅 Android 就服务着全球超过 30 亿用户 [18]。应用性能对用户体验至关重要 [38, 57]，因为响应延迟 [19, 32, 39]、过度电池消耗 [14, 15] 或冗余内存使用 [25, 52] 等性能问题会严重降低用户满意度 [23, 44, 45]。

作者联系方式：Zhengquan Li，香港科技大学（广州），广东省广州市，中国；Zhenhao Li，约克大学，多伦多，加拿大；Sidong Feng，莫纳什大学，墨尔本，澳大利亚；Cuiyun Gao，哈尔滨工业大学，深圳，中国；Tao Zhang，澳门科技大学，澳门，中国；Zishuo Ding，香港科技大学（广州），广东省广州市，中国。

在副本不用于营利或谋取商业利益，且首页载有本声明和完整引文的条件下，允许免费制作本作品全部或部分内容的电子或纸质副本，供个人或课堂使用。对于版权属于作者以外其他人的部分，须尊重相应版权。注明出处后可作摘要。其他复制、再版、发布到服务器或向邮件列表转发，须事先取得专项许可和／或支付费用。请通过 permissions@acm.org 申请许可。

，

© 2026 版权归作者/所有者所有。出版权已授权给 ACM。

ACM ISBN 978-x-xxxx-xxxx-x/YYYY/MM

https://doi.org/10.1145/nnnnnnn.nnnnnnn

, 第 1 卷, 第 1 期, 文章编号 . 出版日期：2026 年 3 月.

![Figure 1](images/a44-001.png)

**本书编者据原图表补译**　图 1　Markor 编辑器的用户投诉与系统日志。应用评论写道，“我从 Jota 文本编辑器转过来。Markor 的功能虽更强，处理超过 1 MB 的文件却很吃力，会卡顿，甚至崩溃！”下方是 Android 日志。

    10-13 11:10:09.932 2673 2696 I ActivityTaskManager: Displayed
    net.gsantner.markor/.activity.DocumentActivity: +3s237ms

尽管 Android 应用中的性能问题在当前软件工程研究中已受到显著关注[43, 57]，但由于多种原因，性能问题的复现仍然是一项挑战。性能问题往往表现出间歇性特征，且源于复杂因素[38, 42]，加之 Android 在不同环境下的碎片化现象[18]，使得问题更加复杂。许多问题仅在特定操作场景下才会出现[31, 58]，因此在实验室环境中稳定复现极为困难。受限于测试资源和时间，开发人员无法在开发阶段覆盖所有潜在的性能问题。综合这些因素，手动进行性能调试和问题复现变得异常艰巨，需要大量专业知识和时间[38]。

在此背景下，应用商店中积累的大量用户评论为开发者检测性能问题提供了一条重要途径。这些评论直接提供了用户在实际使用中遇到问题的现场反馈，并且通常包含关于功能缺陷、用户体验和性能问题的丰富（尽管是非结构化的）信息[48, 54]。图 1 展示了来自 Markor [9] 应用的一个真实案例，其中用户抱怨文件读取时间明显长于其他应用。当在 Markor 中测试一个 3MB 的文件并检查相应的 Android 系统日志时，我们观察到包含文件读取过程的 Activity 创建耗时超过 3 秒。日志中的这一发现证实了用户的投诉，并为性能下降提供了客观证据。分析用户评论已成为一种常见的缺陷复现方法[22, 47]。早期的工作如 RepRev [35] 使用自然语言处理（NLP）从评论中提取信息以复现崩溃缺陷。最近的进展已将大语言模型（LLM）引入这一过程，像 AdbGPT [21]、ReBL [55] 和 ReActDroid [27] 等工具展示了基于 LLM 的缺陷复现框架的潜力。

然而，现有的自动化缺陷复现框架主要关注崩溃问题[61, 62]和功能缺陷[16, 55]，忽视了性能问题。这种忽视源于三个主要局限性。首先，现有的自动化缺陷复现数据集[53, 60–62]主要集中于崩溃和功能缺陷，导致性能问题的数据集十分匮乏。其次，现有的性能问题检测方法[34, 43, 50]针对特定问题类别使用专门的指标，例如针对卡顿的帧延迟[43]和针对能耗问题的功率异常[37]，缺乏一种能够泛化到各种不同性能问题的统一方法。这种碎片化也使得基于 LLM 的自动化变得复杂，因为必须处理多种专门工具并解释异构的诊断输出。

针对这些不足，我们对收集的数据集进行了手动分析，以识别利用 LLM 复现和检测性能问题时的三个关键挑战（详见第 2.3 节）。第一个挑战是用户评论中缺乏结构化和充分的上下文。用户评论由非技术用户撰写，他们不遵循任何结构化格式，并且常常包含噪声内容，例如情绪表达、赞美或与问题本身无关的抱怨。此外，与正式的缺陷报告不同，用户评论常常省略关键的技术细节，例如涉及的具体 UI 屏幕。第二个挑战涉及隐藏的环境和工作负载依赖关系。性能问题可能依赖于特定的运行时条件，而这些条件在评论中往往没有明说。这些条件包括复杂的用户交互（例如快速打字、反复旋转）以及系统级和应用内的配置。成功复现需要在执行复现步骤之前，正确配置这些设置并执行相应的操作。第三个挑战源于性能投诉固有的模糊性和主观性。用户使用“慢”或“卡顿”等不精确、非技术性的术语描述问题，这些术语无法直接映射到特定的系统指标。此外，与会产生明确故障信号的崩溃不同，性能下降缺乏客观阈值，并通过多种症状（例如 UI 延迟、掉帧、无响应）表现出来。

为了解决上述局限性，我们提出了 RevPerf（基于评论的自动化性能缺陷复现），这是一个新颖的框架，用于从用户评论中自动复现和检测性能问题。据我们所知，这是第一个用于从用户评论中自动复现和检测性能问题的框架。RevPerf 采用基于语义的检索方法，从同一应用版本的评论中收集相关信息，以丰富原始评论。然后，它利用一个执行智能体在 Android 模拟器中生成并执行命令，以复现性能问题并收集必要信息，包括日志消息和随时间变化的系统资源消耗。最后，在检测阶段，它自动结合来自不同检测模块的报告和执行历史，以判断性能问题是否已被触发。随后，它会生成一份分析报告来总结复现过程，报告预期的性能问题是否被触发。

为了评估我们的框架，我们构建了一个包含 95,067 条应用评论的数据集，其中包括 616 条经开发者回复或 GitHub 问题验证的高质量评论。在这些高质量评论中，作者手动验证了 55 条包含可复现的性能问题。然后，我们通过将 RevPerf 应用于该数据集进行了一系列实验，以评估其在多个维度上的性能。结果显示，RevPerf 成功复现了 55 个性能问题中的 40 个，成功率达到 72.73%。平均复现时间为 146.66 秒，展示了该框架在提取性能问题和执行复现步骤方面的效率。此外，我们进行了一项消融研究，以评估每个组件的贡献。实验结果证明了我们框架在复现性能问题方面的稳健性和有效性。

本文的贡献如下：

- 我们对收集到的应用评论进行了实证研究，识别出从中复现性能问题所面临的若干关键挑战。基于此分析，我们构建了一个包含 55 条评论的数据集，并手动复现了其中的性能问题。该数据集可供后续研究使用[11]。

- 我们提出了 RevPerf，这是首个能够从应用评论中自动复现性能问题的框架。RevPerf 采用基于语义的检索方法来丰富目标用户评论的信息，并利用三种检测方法来识别不同类型的性能问题。

- 我们在所构建的数据集上进行了大量实验来评估该框架。RevPerf 的成功率达到 72.73%（40/55），比最佳基线高出 27.28%，平均复现时间为 146.66 秒。

## 2 从评论中复现性能问题的初步研究

鉴于利用应用评论复现性能问题的研究[57]有限，我们开展了一项初步研究，以更好地理解移动应用中此类问题的特征，以及从用户反馈中复现它们所面临的挑战。

### 2.1 数据收集

#### 2.1.1 研究应用

我们首先收集了近期关于自动错误复现研究[21, 27, 55, 56]中引用，并在崩溃或功能错误复现数据集[53, 61, 62]中广泛使用的应用。然后，我们根据两个标准选择应用：(i) 它们在 Google Play 上得到积极维护，且至少有 1,000 条用户评论；(ii) 它们在 GitHub 上开源，具有可访问的历史版本，并能在 Android 模拟器上构建运行。

这一过程产生了一组包含 29 个开源应用的数据集，涵盖多个类别，包括 Markor（笔记应用）[9]、AnkiDroid（闪卡学习应用）[2]等。

#### 2.1.2 开发者关注的评论

与以往将所有用户评论视为单一反馈来源的研究[35]不同，我们专注于一个经过筛选的子集：开发者关注的评论。这些评论要么在 Google Play 上收到了开发者回复，要么在 GitHub 问题中被引用。这类评论突显了不仅用户可见，而且开发者认为重要且可操作的性能问题。具体来说，我们首先使用 google-play-scraper 库[7]收集所有用户评论，从之前研究的 29 个应用中获得了 95,067 条评论。然后，我们使用从先前研究[45, 57]中衍生并通过人工检查扩展的 43 个关键词列表，筛选出仅与性能问题相关的评论。选择包含至少一个关键词的评论，将数据集缩减至 5,661 条。

虽然关键词筛选有助于减少无关内容，但仍可能产生误报[35, 57]。为了提高准确性，我们使用 Llama3.3:70b[24]进一步筛选描述性能问题的评论。我们要求 LLM 根据先前研究[38, 40, 45, 57]的定义，识别提及性能相关问题的评论。这一步得到了 3,094 条与性能相关的评论。其中一位作者从筛选出的评论中随机抽取 200 条，逐条人工核验，并重复此过程三次。总体而言，98.7% 的被检查评论与性能问题相关。

最终，数据集包含来自 29 个应用的 623 条评论，其中 576 条有开发者回复，47 条在 GitHub 问题中被引用。这些评论反映了开发者已识别且具有较高复现潜力的案例。

### 2.2 人工分析性能问题评论的特征

我们人工检查了所收集的、开发者关注的评论，将零散的描述系统分类，用于诊断和复现性能问题。

#### 2.2.1 人工分析方法论

与先前工作 [57] 类似，两位作者作为标注者参与，我们的人工研究过程包含三个步骤：

步骤 1：第一位标注者审阅 623 条评论，并记录关键要素，例如性能症状（如卡顿），并基于先前研究 [33, 38, 45] 建立的性能分类体系，提出一组初始类别来描述性能问题。注意，在此过程中，最初选定的七条评论被排除，因为它们要么表达了功能请求，要么报告了与其他软件相关的问题。这一筛选最终得到包含 616 条评论的数据集。

步骤 2：第二位标注者审阅最初提出的类别。类别细化过程参考了先前关于应用评论的研究 [40, 57]，并考虑了与问题复现相关的因素，例如特定触发条件或可观察状态。

步骤 3：两位标注者使用最终确定的类别独立标注每条评论。除了问题类型，他们还会标注与复现相关的特征（如果存在）。所有分歧均通过讨论解决。为确保标注过程的可靠性，我们计算了 Cohen 的 κ 系数，该系数在各类别上的值为 0.7581，表明标注者之间具有较高的一致性。

#### 2.2.2 性能问题的分类

根据复现方式，我们区分出三个主要类别：

**交互缓慢与响应延迟。** 此类问题包括 UI 动画卡顿、加载或处理时间过长，以及功能响应延迟，这些都会对用户体验产生负面影响。这些问题通常不会阻塞功能，但会造成超出用户预期的明显延迟。用户通常通过对比以往的使用习惯、早期应用版本（即性能回归）或类似应用来识别此类问题（参见图 1）。例如，来自即时通讯应用 QKSMS 的一位用户报告称：“在手机昨天自动更新之前，这个应用一直很好用。现在，当我输入到需要换行时，它不会自动向下滚动，直到我暂停输入一秒后才会滚动，所以在我手动停止之前，我都是在盲打……”当需要大量计算或处理的操作发生在主 UI 线程（负责更新界面的目标线程）上时，就可能出现这些问题。虽然此类 UI 卡顿的根源多种多样，但它们通常会产生一致的系统日志模式，因为 Android 框架会通过标准化的警报（例如，Choreographer 丢帧警告）记录大多数渲染中断。对于加载和处理问题，系统日志提供了关于各种任务执行时长的精确时间信息，如图 1 所示。

**应用冻结与无响应。** 此类问题更为严重，会损害应用的稳定性甚至功能性。它包括应用无响应（ANR）事件、界面冻结和功能失效。与上一类中的响应延迟不同，这些问题会使应用或其特定组件完全无响应，通常持续超过 5 秒 [3]。例如，一位用户在播客应用 AntennaPod 的应用评论中报告了一个可用性问题，称：“播放时熄屏再亮屏，暂停／播放按钮就失灵了。”这个缺陷阻止了用户直接从主界面管理播放。图 2 还展示了 AnkiDroid [2] 应用中的一个 ANR 事件，该应用对用户输入无响应。我们将此类严重性能退化归入此类别。

**资源消耗过度。** 此类问题源于设备资源（如 CPU 和内存）使用效率低下。高 CPU 使用率可能表明存在不必要或低效的计算，而内存使用量增加则可能暗示内存管理不善（例如，内存泄漏）。用户也在评论中报告了耗电过快和网络数据过度使用的问题。来自短信应用 QKSMS [10] 的一个真实示例如图 3 所示，在内存泄漏场景中，内存使用量可能会持续上升，尤其是在重复执行某些操作时，这表明资源清理不当。当堆内存使用量超过模拟器中预定义的阈值时，应用将被 Android 系统终止。为了识别此类异常，必须在复现序列中跟踪资源波动。通过将每个复现步骤与其对应的资源占用相关联，可以确定特定操作是否导致了异常消耗模式。

图 4 展示了开发者关注的 616 条评论中，各类性能问题的分布。其中，应用冻结与无响应问题报告最多，其次是交互缓慢与响应延迟问题，以及资源消耗过度问题。值得注意的是，相当数量的评论属于多个类别，这表明许多性能问题是多维度的。例如，141 条评论报告了同时涉及卡顿和无响应的问题，而 9 条评论被标记为涵盖全部三个类别。这说明单个代码问题可能导致跨越多个类别的多维度性能问题。这种重叠凸显了用户感知性能问题的复杂性。

![Figure 2 and 3](images/a44-002.png)

**本书编者据原图表补译**　图 2　AnkiDroid 应用无响应（ANR）。预览界面上的对话框提示“AnkiDroid 无响应”，可以选“关闭应用”或“等待”。

图 3　评论报告的内存泄漏。资源过度消耗的例子中，用户写道，“应用很好，可它越来越卡，手机烫得厉害。我相当肯定，这发生在我频繁转动屏幕时。真希望开发者尽快修好！”中间是多次旋转屏幕的操作。右图横轴为旋转次数，标出 0 至 10 的每一次。纵轴为内存用量（MB），刻度为 100、120、140、160、180、200。红色虚线标出 200 MB 的内存上限，第 10 次的数据点超过了这条线。

这表明有效的复现和诊断通常需要跨多个性能方面进行推理。

![Figure 4](images/a44-003.png)

**本书编者据原图表补译**　图 4　616 条评论中三类性能问题的重叠情况。仅交互缓慢与响应延迟 180 条，仅应用冻结与无响应 246 条，仅资源消耗过度 10 条。只涉及前两类的有 141 条，只涉及第一、三类的有 16 条，只涉及第二、三类的有 14 条。三类都涉及的有 9 条。

### 2.3 复现性能问题的挑战与启示

在本节中，我们总结通过人工分析识别出的关键挑战，并讨论其对自动化复现与检测的启示。这些挑战不仅源于用户评论本身的内容与质量，也源于性能问题固有的特性——它们往往依赖环境、描述模糊且具有多维度性。

**挑战 1：缺乏结构化且充分的上下文。** 用户评论通常夹杂无关信息、简短且描述笼统，缺少支持复现所需的结构化信息[35, 57]。与可能包含逐步操作说明、受影响组件或预期行为的正式问题报告不同，用户评论倾向于用模糊的术语描述症状。这主要归因于用户有限的技术背景以及应用商店反馈的非正式性质。例如，如图 1 所示，一位用户报告 Markor 应用“处理超过 1MB 的文件时出现卡顿甚至崩溃”，但遗漏了关键上下文信息，例如涉及的 UI 界面、卡顿前的具体操作或确切的复现条件。缺少这些细节，便难以可靠地重现该问题。

**启示：** 有效的复现框架不能依赖单一、孤立的评论。它们必须包含推断或补充缺失上下文的机制。这一挑战也要求采用先进的自然语言处理技术，从嘈杂且不完整的用户反馈中提取和解释与复现相关的信息。

**挑战 2：隐藏且复杂的环境与工作负载依赖。** 在检查应用评论时，我们还观察到用户评论中报告的性能问题依赖于特定的运行时条件，例如设备设置、网络质量或用户工作负载。这些依赖关系通常隐含或描述模糊，并涵盖多种因素：(i) 复杂的用户交互，例如快速打字或反复旋转屏幕，这些行为难以建模或自动化；(ii) 系统和应用设置，例如系统级辅助功能选项（如“移除动画”开关）和应用内 UI 主题配置（如浅色和深色模式），这些设置会显著改变应用的运行时行为。

![Figure 5](images/a44-004.png)

**本书编者据原图表补译**　图 5　RevPerf 概览。评论增强阶段，评论聚合器在评论数据集中检索，把分析、必要上下文、原始评论和相关评论汇成增强评论。反馈驱动执行阶段，执行智能体与 Android 模拟器交互，按观察、思考、行动循环，行动结果可直接或经反馈返回观察。系统持续监控界面状态、系统资源与日志消息。问题检测阶段，界面检查器、日志分析器、资源诊断器向问题检测器提供信息，供其验证和分析。检测到问题时生成问题报告，未检测到则分析失败原因，返回观察环节。

启示：复现框架必须同时考虑可观察和隐式的上下文因素。这包括在执行前检查系统状态并模拟真实工作负载，而不仅仅是重放静态用户操作。

挑战 3：性能投诉中的模糊性与主观性。与产生明确且确定性失败信号的崩溃缺陷不同[21, 55]，性能问题往往模糊且高度主观[45]。这种模糊性体现在三种主要形式：

(i) 主观的用户语言：我们的分析表明，用户倾向于使用非技术性术语描述问题和操作，例如“慢”、“卡住”或“发热”（如过热或耗电过快）。这些术语缺乏具体性，并引入语义鸿沟，使得难以将描述直接映射到具体的系统指标。

(ii) 缺乏明确的失败信号：评论中的性能问题通常不会产生二元指示符。相反，它们表现为相对于用户期望的退化，例如与之前的使用模式、早期版本或同类应用相比行为更慢。同时，单一症状往往不足以确认性能问题的存在。例如，响应时间延迟可能是由预期的计算需求引起，而非底层性能问题。

(iii) 多面表现：性能问题可通过多种症状表现出来，例如 UI 延迟、掉帧或无响应。这些症状在严重程度、可见性和根本原因上各不相同，使得任何单一检测策略都难以全面捕获。此外，单个底层性能问题可能表现出多种并发症状。我们的分析发现，29.22%（180/616）的评论在单份报告中提到了多种类型的问题。这种多重性增加了检测难度，因为仅限于识别单一性能信号的工具可能会忽略更广泛的问题。

启示：为应对性能投诉固有的模糊性[57]，复现工具必须采用多样化的检测策略并建立性能基线。依赖单一的固定错误模式是不够的。相反，框架应解释主观用户反馈，监控多个性能维度，并关联不同症状以确定问题是否真实存在。

## 3 方法

为解决从用户评论中复现性能问题所识别的挑战，我们提出 RevPerf，它利用用户反馈自动分析、复现和诊断 Android 应用程序中的性能问题。

### 3.1 方法概述

如图 5 所示，RevPerf 包含三个主要阶段：评论增强、反馈驱动执行和性能问题检测。给定一条用户评论，RevPerf 检索相关评论和应用描述以提供上下文。然后，它在 Android 模拟器中生成并执行一系列命令，根据模拟器反馈优化操作以提高复现成功率。在问题检测阶段，RevPerf 收集运行时数据（例如日志消息、系统资源、UI 状态），并使用问题检测器识别性能问题。如果成功，则输出详细说明问题的结构化报告。否则，返回诊断解释以供进一步优化或人工检查。

### 3.2 评论增强

尽管用户评论常包含噪声和非正式语言，但先前研究[35, 57]表明，它们仍承载着有价值的信息。因此，为解决缺乏结构化且充分上下文的问题（挑战 1），我们设计了一个评论增强模块 ReviewAggregator，用上下文信息补充原始评论。其目标是帮助 LLM 通过纳入相似报告和应用特定知识，更好地理解性能问题。

第一步是基于语义的检索过程：使用预训练嵌入模型将原始评论编码为向量。然后，我们根据余弦相似度，从同一应用版本中识别出最相似的 k 条评论作为候选。注意，我们将检索范围限定在同一版本，因为此类评论更可能描述相同的底层问题，并共享一致的执行上下文，从而避免因功能变更或 UI 更新导致的不一致性。

第二步，我们进一步过滤这些候选样本以减少潜在噪声，因为先前研究已证明，不相关或含噪声的上下文会对复现性能产生负面影响[26, 63]。具体而言，我们使用 LLM 评估每个候选与原始评论的相关性。LLM 被提示使用简单标准来判断候选评论是否涉及相同问题主题、是否存在内容重叠，以及是否包含新信息。若候选评论满足这些标准，则最终被选为相关样本。

选定的相关评论，连同原始评论和必要上下文，被整合到提示中，并输入 LLM 以生成带有自由形式分析的增强评论。分析给出原始评论与检索评论的合并摘要，并提取关键问题特征，如性能症状（例如，UI 卡顿、应用无响应）和可能的触发条件（例如，更新后、视频播放期间）。该分析为执行智能体（参见第 3.3 节）提供目标应用的基本描述和先决知识，包括登录所需的用户名和密码。应用描述帮助执行智能体在用户未在评论中明确提及应用名称时识别目标应用，而先决知识使智能体能够使用预设账户信息访问应用。这种增强评论提供了全面信息，有助于在执行阶段更准确、高效地复现性能问题。

### 3.3 反馈驱动执行

在此阶段，我们采用基于迭代式“观察–思考–行动”范式[27, 59]的执行智能体，在 Android 模拟器中模拟用户交互。尽管该范式在文献中已得到充分确立，但我们的主要贡献在于三项关键增强，旨在应对挑战 2（复杂的环境与工作负载依赖）和挑战 3（模糊且主观的性能投诉）：(i) 扩展的动作集，用于模拟复杂的用户交互；(ii) 从评论中解读并强制执行环境约束的机制；(iii) 用于持续系统监控的运行时追踪组件。

#### 3.3.1 观察

在观察阶段，智能体收集各种上下文信息，包括当前 GUI 层级结构（XML 格式）、来自上一评论增强阶段的增强评论，以及可用操作列表。在后续迭代中，还会纳入额外上下文，例如过往动作、模拟器反馈和当前任务状态，以帮助智能体调整执行计划并确定下一步要执行的命令。

#### 3.3.2 思考

思考阶段是主要的决策阶段。在此阶段，智能体解读观察结果，并以文本形式生成下一条命令，随后将该命令传递给行动阶段执行。在每次迭代中，智能体根据评论中报告的触发动作（及其 UI 上下文）、执行历史以及目前已探索的 UI 状态来规划下一步动作。评论中报告的触发动作及其 UI 上下文会被插入执行智能体的初始提示中，作为复现的关键信息。对于执行历史和目前已探索的 UI 状态，我们维护一个智能体-模拟器交互日志，其中累积了所有过往动作及其结果，并在每次迭代时将该日志附加到提示中，作为当前推理步骤的上下文。同一提示模板还明确包含指导原则，指示智能体在导航到目标屏幕执行触发动作之前，先查阅原始评论以获取任何所需的设置，包括系统级和应用内设置。如果评论指定了此类设置，智能体会先应用它们。否则，它直接继续规划和复现问题。一旦智能体到达目标屏幕，其目标便转向规划评论中报告的动作序列（例如，在文本字段中输入值并点击相应按钮），并生成相应的命令。遵循先前研究[55]，智能体进一步利用执行反馈来调整策略：如果某个动作未能按预期执行，它会探索替代的 UI 元素或回溯到之前访问过的 UI 状态。失败的尝试会被记录下来，以避免冗余操作。

此外，智能体会监控两个关键条件，以过渡到问题检测阶段：(1) 当前 GUI 状态与评论中的性能问题描述相匹配，表明问题可能已显现；或 (2) 所有复现步骤已成功执行，需要验证性能问题是否已被触发。

#### 3.3.3 行动

在行动阶段，智能体解析并验证从思考阶段生成的命令，然后使用一组预定义操作在模拟器中执行该命令。遵循先前框架[27, 55]，我们实现了十个基本动作，包括 `restart`、`scroll`、`rotate`、`back`、`swipe`、`multiple_selection`、`navigate_up`、`click`、`long_click`、`set_text`。

请注意，为了生成支持复杂交互场景的命令，我们扩展了动作集，增加了诸如 `wait`、`input_long_text`、`open_app_drawer`、`lock_screen` 和 `unlock_screen` 等额外命令，使其能够处理涉及延迟响应、跨应用切换和大规模文本输入的行为。`input_long_text` 指令输入极长的文本序列（2,000,000 个字符），以暴露应用中因文本处理效率低下而可能存在的性能瓶颈，相关文档参见 [5]。此外，`open_app_drawer` 允许智能体从前台应用切换到应用抽屉，以便进行跨应用切换。值得注意的是，RevPerf 记录执行过程中系统资源使用情况、日志消息和 UI 状态的变化。我们在第 3.4.1 节中详细描述这些监控信号。

### 3.4 问题检测

执行流程完成后，RevPerf 进入问题检测阶段，在此阶段，它根据执行期间收集的运行时数据来判断是否发生了性能问题。这里的核心任务是应对挑战 3：性能投诉中的模糊性和主观性，这使得本工作区别于依赖明确失败信号的崩溃复现。为应对此类挑战，我们设计了一个问题检测器，它集成了三个互补的分析器：用于分析日志消息的 LogAnalyzer、用于评估运行时指标的 ResourceDiagnoser，以及用于检查视觉状态变化的 UIInspector。我们把各种往往很细微的症状联系起来，突破固定错误模式的限制，灵活可靠地诊断问题。具体来说，我们将执行智能体与基于 ADB 的监控机制集成在一起，该机制持续收集运行时信号，包括日志消息、UI 状态转换和系统指标（例如，堆使用量、CPU 利用率、内存使用量、交换空间使用量以及活动 Activity 的数量）。这些数据流提供了应用运行时行为的全面视图，并被转发给问题检测器进行分析。

#### 3.4.1 集成分析器的设计

下面，我们详细说明每个分析器如何针对不同类别的性能症状，并提供互补的证据来支持检测过程：

(i) LogAnalyzer 识别指示性能问题的异常条目和系统警告。RevPerf 使用 Logcat [8] 捕获 Android 日志消息，以在动作阶段获取系统和应用级别的信息。这些日志包括开发者插入的消息、Activity 生命周期事件以及函数级执行细节。对于移动应用而言，日志尤其有价值，因为它们提供了运行时事件的时间顺序记录，捕获了系统级和应用特定的行为。由于性能问题通常表现为与正常使用模式的细微偏差，而非显式失败（挑战 3），因此这种顺序数据对于稳健的问题检测至关重要。

受广泛使用的基于日志的异常检测启发，我们的 LogAnalyzer 利用 LLM 来解释日志上下文并检测异常序列。这使其能够发现关键症状，例如跳帧警告、渲染延迟或 ANR，这些症状可能被忽略。图 6 展示了一个来自双因素认证应用 Aegis 的真实示例，其中 LogAnalyzer 成功地将日志条目与运行时观察到的卡顿帧关联起来。

![Figure 6](images/a44-005.png)

**本书编者据原图表补译**　图 6　从日志条目识别卡顿。红框标注“卡顿！”。各条依次列出平均、最短、最长耗时（毫秒）与计数。

    ... EGL_emulation: app_time_stats: avg=29.89ms min=16.77ms max=34.09ms count=34
    ... EGL_emulation: app_time_stats: avg=29.90ms min=16.80ms max=36.15ms count=34
    ... EGL_emulation: app_time_stats: avg=3456.54ms min=3456.54ms max=3456.54ms
    count=1
    ... EGL_emulation: app_time_stats: avg=18.71ms min=2.13ms max=33.71ms count=42
    ... EGL_emulation: app_time_stats: avg=29.93ms min=16.52ms max=33.59ms count=34
    ... EGL_emulation: app_time_stats: avg=29.92ms min=16.57ms max=35.96ms count=34

（ii）ResourceDiagnoser（资源诊断器）分析运行时指标（例如堆使用量、CPU 利用率和存活 Activity 实例数），以检测随时间变化的异常行为。具体来说，它记录每次操作后的资源使用情况，形成指标的时间序列，并利用大语言模型（LLM）评估这些序列是否表现出持续增长，这可能指示内存泄漏等问题。更广泛地说，这种方法使 ResourceDiagnoser 能够发现内存泄漏之外的各种异常趋势（例如，在反复来回操作下 Activity 计数持续增加，以及 `dumpsys meminfo` 报告的非典型内存相关指标）。

（iii）UIInspector（UI 检查器）分析执行过程中 UI 状态的演变。它比较每次操作前后的 UI 层级结构，以检测 UI 卡顿、界面无响应或异常状态转换等视觉症状。该组件对于捕获可直接从图形用户界面（GUI）观察到的问题特别有用，补充了基于日志和资源的证据。

![Figure 7](images/a44-006.png)

**本书编者据原图表补译**　图 7　引导问题检测器检查 logcat 消息的模板。

- 任务概述。你正在分析［当前模块的任务描述］。
- 背景知识。［当前模块的背景知识 1］、［当前模块的背景知识 2］……
- 思维链提示。指令列出步骤 1［步骤 1 的描述］、步骤 2［步骤 2 的描述］、步骤 3［步骤 3 的描述］。
- 成功与失败示例。左栏为成功格式，标题为 `## Success`，填写〈错误类型 specific_error_type〉，列出检测到的问题，问题 1［证据摘要］、问题 2［证据摘要］……最后写结论［结论］。
- 右栏为失败格式，标题为 `## Failed`，填写〈可能的错误类型〉、〈试图查找的内容〉，问题 1［失败摘要］、问题 2［失败摘要］……以及［本次失败分析］。红框内容用作下一轮的反馈。
- 评论上下文。〈增强评论〉、［与当前模块相关的额外提示］。现在输出你的回答。

#### 3.4.2 检测提示词设计

每个分析器都采用一个标准化模板，该模板融入了不同的背景知识和指令，以引导大语言模型识别和分析问题。如图 7 所示，每个提示词包含五个部分：任务概述、背景知识、思维链提示、成功与失败输出示例，以及增强评论。这种提示词结构使大语言模型能够理解任务，并生成格式化的输出以供后续解析。我们首先提供一个简洁的任务描述，让大语言模型获得初步理解。接着，通过为不同分析器融入独特的背景知识，我们引导智能体识别日志、UI 变化和系统资源变化中的性能问题。日志分析器的模板包含与日志相关的背景知识。对于资源诊断器，提示词中包含了从 ADB 命令获取的每个指标含义的介绍。UI 检查器提示词中的背景知识则包含 GUI 分析的前提条件。此外，我们还提供了成功和失败输出格式的示例。解析函数处理这些格式化输出，以提取检测结果，包括性能问题触发状态、特定错误类型和完整的分析报告。问题检测器验证这些报告，以生成最终评估。

当成功检测到性能问题并找到相应证据时，问题检测器会输出一份全面的复现报告。该报告包括性能问题的类型、复现过程中执行的操作总数、复现过程的总时长、确认成功复现的证据，以及相关的分析过程。此类证据可能包括与性能问题相关的一组资源利用率记录、相关的渲染日志，或观察到的 GUI 状态变化（例如，在假定触发事件前后），以及其他指标。在所有分析器连续三次报告失败后，框架会终止复现过程并生成一份失败分析报告，以降低推理成本并防止无限期执行。

## 4 实验

### 4.1 实验数据集

基于我们收集的 616 条高质量应用评论数据集，我们构建了一组可在模拟器环境中成功复现的性能问题。然而，并非所有评论描述的问题都能可靠复现。对于某些应用（例如 Vespucci、WikiMed 和 Open Food Facts），相应的历史版本已无法获取。对于其他应用（例如 Nextcloud 和 WordPress），许多性能问题依赖于特定的用户数据以及与远程服务器端服务的交互。因此，我们通过下载评论中提到的 APK 版本并在模拟器中复现所描述的行为，手动验证了每个候选问题。此过程产生了 55 个可复现的案例，我们使用这些案例来评估 RevPerf。

### 4.2 实现

所有实验均在搭载 Apple M1 芯片、16 GB 内存和 256 GB 存储空间、运行 macOS 15.4.1 版本的 MacBook Air 上进行。我们使用 Gemini-2.5-Flash 作为每个智能体的核心大语言模型（LLM）。在复现过程中，LLM 的最大输入长度限制为 10,000 个 token，而在问题检测器（Issue Detector）中生成报告时，该限制增加到 50,000 个 token。基于相关研究 [55]，我们实现了一种对话压缩机制，以处理 LLM 与模拟器交互历史超过模型输入 token 限制的情况。在为目标评论检索相似样本时，候选样本数量 k 设置为 10。对于基于语义的检索，我们使用了 sentence_transformers 库 [12] 及其预训练的 paraphrase-MiniLM-L6-v2 [51] 模型，为文本数据生成稠密向量嵌入，并根据向量相似度评估相似性。我们的 Android 实验环境通过 Genymotion [6] 模拟器配置，运行 Android 12.1 版本。该框架通过 uiautomator2 [13]（一个用于 Android UI 自动化的 Python 库）和 ADB [1] 与模拟器交互，实现控制与操作。

## 5 结果

在本节中，我们通过回答以下两个研究问题（RQ）来展示实验结果。对于每个 RQ，我们描述其动机、概述方法，然后讨论结果。

### RQ1：与基线方法相比，RevPerf 在复现用户评论中的性能问题方面效果和效率如何？

动机。本 RQ 的目标是从两个关键维度评估 RevPerf 的性能：其成功复现用户评论中真实性能问题的效果，以及每次成功复现尝试所需时间所衡量的效率。

方法。为了评估 RevPerf 的性能，我们在第 4.1 节构建的手动复现数据集上对其进行了测试。具体来说，我们应用 RevPerf 读取原始评论，执行可能触发性能问题的步骤，并通过检查日志、UI 变化和系统资源使用情况，在模拟器中检测问题特征。遵循 Huang 等人 [27] 的方法，我们报告成功率，其定义为在预设时间（一小时）内成功复现的问题百分比。对于效率，我们测量从输入评论到成功生成报告的平均处理时间，仅针对成功复现的案例。

![Table 1](images/a44-008.png)

**本书编者据原图表补译**　表 1　可人工复现的性能问题数据集上的复现结果。Human 表示人工复现总用时，AG 和 RB 分别为 AdbGPT 和 ReBL。RQ1 对应 RevPerf 至 RB，RQ2 对应去掉相应组件的五种变体。× 表示尝试复现失败。下表先列原表左半，再列右半。

| 问题 | RevPerf | Human | AG | RB | -RA | -RA(VF) | -RD | -LA | -UI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Aegis#1 | 163 | 102 | × | 134 | 135 | × | 149 | × | 259 |
| Aegis#2 | × | 139 | × | × | × | × | × | × | × |
| Aegis#3 | 206 | 84 | × | × | × | 231 | 224 | × | 263 |
| AnkiDroid#1 | 89 | 65 | × | 51 | 71 | × | 94 | 72 | × |
| AnkiDroid#10 | 97 | 36 | 42 | 86 | 80 | × | 134 | 94 | 112 |
| AnkiDroid#2 | 151 | 83 | × | 152 | 150 | 277 | 158 | 168 | 234 |
| AnkiDroid#3 | 224 | 64 | × | 113 | 170 | × | 143 | 200 | 192 |
| AnkiDroid#4 | 269 | 131 | × | × | 171 | 172 | 116 | 263 | 217 |
| AnkiDroid#5 | 124 | 41 | × | 92 | 225 | 180 | 109 | × | 134 |
| AnkiDroid#6 | 209 | 129 | × | 181 | 110 | 145 | 166 | 139 | 129 |
| AnkiDroid#7 | 219 | 81 | × | × | 192 | 390 | 229 | × | 220 |
| AnkiDroid#8 | 147 | 109 | × | × | 149 | × | 155 | 443 | 263 |
| AnkiDroid#9 | 251 | 103 | × | × | 258 | 274 | 246 | 202 | 233 |
| AntennaPod#1 | 145 | 102 | × | × | 113 | 226 | 131 | 118 | 129 |
| AntennaPod#2 | × | 439 | × | × | × | × | × | × | × |
| AntennaPod#3 | 171 | 63 | × | 157 | 100 | 152 | 263 | 140 | 208 |
| AntennaPod#4 | 125 | 74 | × | × | 96 | 153 | 115 | × | 131 |
| AntennaPod#5 | 128 | 50 | × | × | 174 | 136 | 214 | × | × |
| AntennaPod#6 | 106 | 100 | × | × | 222 | × | 299 | × | 120 |
| AntennaPod#7 | 175 | 68 | × | × | 98 | 167 | 133 | × | 147 |
| AntennaPod#8 | 133 | 36 | × | 54 | 75 | 118 | 123 | 81 | 74 |
| ChessClock#1 | 124 | 38 | × | 106 | × | × | 196 | 287 | 112 |
| Kiss#1 | 133 | 45 | 124 | 162 | 180 | 148 | 102 | 71 | 129 |
| Kiss#2 | 99 | 34 | 34 | × | 82 | 85 | 88 | 59 | 94 |
| Kiss#3 | 136 | 42 | × | 193 | 136 | 116 | 144 | 146 | 115 |
| Kiwix#1 | 113 | 95 | × | 143 | × | 162 | 122 | 176 | × |
| Kiwix#2 | × | 92 | × | × | × | × | × | × | × |
| Kiwix#3 | 101 | 69 | × | 30 | × | 80 | 63 | 57 | × |
| Kiwix#4 | 245 | 40 | × | 71 | 108 | × | 80 | 79 | 93 |
| Kiwix#5 | 69 | 86 | × | 36 | 62 | 94 | 95 | × | 174 |
| Kiwix#6 | 211 | 90 | × | × | 172 | 216 | 117 | 144 | 148 |
| Kiwix#7 | × | 76 | × | × | × | × | × | × | × |
| Markor#1 | 182 | 49 | × | 188 | 258 | 324 | × | 140 | 186 |
| Markor#2 | 180 | 123 | × | 228 | 156 | × | 447 | × | 242 |
| Markor#3 | 103 | 28 | 36 | × | 150 | 161 | 197 | 80 | 109 |
| Markor#4 | 76 | 35 | × | × | 63 | 82 | 67 | 61 | 132 |
| Markor#5 | 102 | 75 | × | 60 | 95 | 182 | 120 | 107 | 233 |
| Markor#6 | × | 140 | × | × | × | × | × | × | × |
| QKSMS#1 | 190 | 217 | × | 157 | 109 | 318 | 158 | 274 | 173 |
| QKSMS#2 | × | 110 | × | × | × | × | × | × | × |
| QKSMS#3 | 67 | 40 | 40 | 90 | 46 | 119 | 51 | 69 | 87 |
| QKSMS#4 | × | 55 | × | × | × | × | × | × | × |
| QKSMS#5 | × | 34 | × | × | × | × | × | × | × |
| QKSMS#6 | 98 | 104 | × | 133 | 104 | 100 | 227 | × | 196 |
| QKSMS#7 | 120 | 64 | × | 94 | 99 | 126 | 133 | 182 | 161 |
| QKSMS#8 | × | 53 | × | × | × | × | × | × | × |
| RandomNamePicker#1 | 144 | 65 | × | 85 | × | 187 | × | × | 171 |
| Simplenote#1 | × | 104 | × | × | × | × | × | × | × |
| Simplenote#2 | × | 71 | × | × | × | × | × | × | × |
| Simplenote#3 | × | 97 | × | × | × | × | × | × | × |
| Simplenote#4 | × | 98 | × | × | × | × | × | × | × |
| Simplenote#5 | × | 127 | × | × | × | × | × | × | × |
| Simplenote#6 | × | 87 | × | × | × | × | × | × | × |
| Simplenote#7 | 68 | 86 | × | × | × | 137 | 155 | 97 | 273 |
| UserLAnd#1 | 172 | 193 | × | 121 | 153 | × | × | 123 | 241 |

在分析定量结果后，我们还进行了定性分析，以考察模型在成功与失败案例中的表现。

**基线方法。** 由于目前没有现成的基线模型具备类似的功能来复现和检测性能问题，我们采用两个近期提出的、基于通用大语言模型的崩溃复现框架 AdbGPT [21] 和 ReBL [55] 作为基线。为了公平比较，我们在相同的检测流程下评估这些基线方法：将我们统一的性能问题检测器（日志、UI 和资源使用检查）附加到 AdbGPT 和 ReBL 上，并在它们完成预测的复现步骤后调用。这一设置也展示了我们检测组件的模块化特性：它可以轻松集成到现有的基于大语言模型的 Bug 报告复现框架中，以提供性能问题检测，体现了我们方法的可扩展性。

**结果。** 在有效性方面，RevPerf 在复现性能问题上达到了 72.73% 的成功率，比最佳基线方法 ReBL 高出 27.28%。平均复现时间为 146.66 秒。详细结果如表 1 所示。RevPerf 成功复现了 55 个性能问题中的 40 个。这一性能凸显了我们的框架从应用评论中捕获关键信息，并通过监控日志、系统使用历史和屏幕 GUI 变化来检测其存在的能力。相比之下，AdbGPT 仅复现了 55 个问题中的 5 个（9.1%），平均用时 55.23 秒。而 ReBL 复现了 25 个问题（45.45%），平均用时 116.72 秒。AdbGPT 在大多数案例中表现不佳，因为其复现能力严重依赖于输入评论文本的完整性和质量，而应用评论通常不完整且存在歧义。尽管 ReBL 的成功率高于 AdbGPT，但仍不及 RevPerf，主要原因在于它遗漏了后台和跨应用行为所需的操作（例如，锁定/解锁、通过应用抽屉切换、从后台恢复）。此外，ReBL 没有利用相关评论中的信息来丰富执行上下文，这进一步限制了其复现评论中报告的性能问题的能力。为了更好地理解 RevPerf 的不足之处，我们接下来对失败案例进行详细分析，并总结复现未成功的关键原因。

**对失败复现的分析。** RevPerf 未能复现评论中的 15 个性能问题，我们将其归因于实验过程中遇到的几个原因：

![Figure 8](images/a44-007.png)

**本书编者据原图表补译**　图 8　RevPerf 复现失败的案例。

- Kiwix#2　请在设置中添加一个选项，用于禁用“输入文本时即时搜索”。即时搜索会导致应用冻结。

- QKSMS#2　这个应用本来很好，直到昨天手机自动更新了它。现在当我输入足够多的文字要换行时，它不会自动向下滚动，直到我暂停输入一秒钟，所以在我手动停止之前，我都是在盲打。……

- Antennapod#2　很棒的开源应用，可在 Android Auto 上运行。我几年前用过，但当时有点小毛病。后来转用了 Google 播客，最近又换回这个，能够导入我整个订阅列表，这点很好。我现在注意到的一个问题是，当你有 40 个或更多订阅时，剧集刷新功能有点慢，他们可能需要解决这个延迟问题。另外，偶尔它会重复播放同一段 10 秒的音频，但不常发生。这些年确实改进很多！

首先，有 11 个问题需要快速连续操作，中间不能停顿，所以框架没能复现它们。例如，图 8 中所示的性能问题 Kiwix#2 报告了一个软件冻结问题，该问题可以通过使用虚拟键盘快速向搜索框输入文字来复现。类似地，QKSMS#2 也提出了同样的挑战：用户报告在使用虚拟键盘快速输入时出现输入延迟。虽然这个问题可以手动成功复现，但现有框架通常依赖 `set_text` 或 `adb input text` 等函数在一次调用中注入一串字符，而不是像真实用户那样通过输入法编辑器（IME）进行输入。未来，可以通过开发一个能够逼真模拟人类快速虚拟键盘输入的特殊模拟模块来解决这个问题。

其次，三个性能问题只能通过不同应用版本之间的比较才能有效检测到。图 8 中展示了一个例子。对于性能问题 AntennaPod#2，用户报告说一次新的更新降低了订阅刷新速度。在手动复现过程中，测试人员可以通过比较不同应用版本更新同一列表所花费的时间来检测此问题。然而，自动化复现整个过程具有挑战性，因为它显著增加了操作复杂性：所需操作量翻倍，需要通过安装和卸载过程引入软件版本管理，并且需要从大量日志数据中的不同位置捕获相应的关键日志。我们计划引入多模拟器控制机制，以在不同软件版本上复现相同的操作，从而实现更复杂的比较分析。

最后，一个性能问题复现失败是由应用中的动态界面渲染引起的。问题 Aegis#2 报告称：“在我为所有条目添加图标后，应用不断崩溃和卡顿。我不得不清除存储并重新添加我的账户。这太糟糕了。”在自动化复现过程中，框架本应从图库应用中选择一张图片作为每个条目的图标。然而，当前框架依赖 AccessibilityService API 来获取 UI 信息，并且由于图库界面是直接在 Canvas [4] 上渲染的，因此无法识别图库 UI 元素。

![Table 2](images/a44-009.png)

**本书编者据原图表补译**　表 2　RevPerf 各阶段平均耗时。

| 阶段 | 平均用时（秒） |
| --- | --- |
| 评论增强 | 18.36 |
| 反馈驱动执行 | 89.98 |
| 问题检测 | 38.32 |
| 总计 | 146.66 |

我们框架的效率通过复现问题所需的时间来衡量，如表 1 所示。我们记录了从阅读评论到输出报告的完整过程。人工复现指两位作者手动复现的平均耗时，为 88.41 秒。我们的框架平均需要 146.66 秒完成整个过程，因为它包含三个主要阶段，每个阶段都涉及调用大语言模型。如表 2 所示，反馈驱动执行占据了大部分时间消耗。AdbGPT 和 ReBL 的平均复现时间分别为 55.23 秒和 116.72 秒，因为它们只复现了相对简单的性能问题。据我们所知，先前的工作很少探索利用应用评论来复现和检测性能问题，这一结果证明了挖掘应用评论以实现自动化性能问题复现的潜力。

### RQ2：RevPerf 的每个设计组件对其整体有效性有何贡献？

动机。在本研究问题中，我们旨在评估每个组件对 RevPerf 整体性能的影响。鉴于 RevPerf 集成了多个与崩溃复现框架[21, 27, 55]不同的模块，我们计划移除或替换这些组件，包括评论聚合器、日志分析器、UI 检查器和资源诊断器。

方法。消融研究通过系统性地禁用或简化 RevPerf 的关键组件，并测量复现成功率的变化来进行。具体而言，我们考虑以下变体：RevPerf_RA、RevPerf_RA(VF)、RevPerf_LA、RevPerf_RD 和 RevPerf_UI。每个变体都应用于与研究问题 1 中相同的 55 个性能问题数据集。

- RevPerf_RA：在此变体中，我们移除整个评论聚合器，使用原始评论及基本上下文作为输入来复现性能问题。该上下文包括应用中预设的登录信息以及指示当前应用的简单描述。

- RevPerf_RA(VF)：在此变体中，我们禁用评论聚合器中的基于版本的过滤器。这样就能把来自其他版本的候选评论纳入原始评论的上下文。

- RevPerf_LA：在此设置中，我们从框架中移除日志分析器，以测试其对 RevPerf 性能的影响。

- RevPerf_RD：在此变体中，我们从框架中移除资源诊断器，测试其对 RevPerf 性能的影响。

- RevPerf_UI：在此变体中，我们通过移除 UI 检查器的方法描述来禁用它，以防止执行智能体调用此方法。此外，由于执行历史中包含 GUI 变化（由执行智能体发送给问题检测器），我们明确指示问题检测器不要将 GUI 变化作为证据，而必须依赖其他两个分析器的发现。

结果。每个组件都对 RevPerf 的整体性能有所贡献。实验结果表明，移除任何一个组件都会降低 RevPerf 的整体性能。表 3 比较了消融结果与原始 RevPerf 在有效性与效率方面的差异。

![Table 3](images/a44-010.png)

**本书编者据原图表补译**　表 3　RQ2 的消融实验。有效性列箭头表示成功率相对于 RevPerf 的变化，↓ 为降低，↑ 为提高。效率列箭头表示平均复现时间的相对变化，↓ 为更快，↑ 为更慢。

| 方法 | 有效性 | 效率 |
| :--- | :--- | :--- |
| RevPerf | 72.73% | 146.66s |
| RevPerf_RA | 61.82% (↓ 15.00%) | 134.28s (↓ 8.45%) |
| RevPerf_RA(VF) | 54.55% (↓ 25.00%) | 175.21s (↑ 19.46%) |
| RevPerf_LA | 50.91% (↓ 30.00%) | 145.51s (↓ 0.79%) |
| RevPerf_RD | 67.27% (↓ 7.50%) | 155.75s (↑ 6.19%) |
| RevPerf_UI | 65.45% (↓ 10.00%) | 170.40s (↑ 16.18%) |

移除 ReviewAggregator 组件会导致有效性与效率之间的权衡，因为缺少了第一阶段。成功率从 72.73%（40/55）下降到 61.82%（34/55）（相对下降 15.00%），而平均复现时间从 146.66 秒减少到 134.28 秒（快了 8.45%）。当 ReviewAggregator 中基于版本的过滤被禁用时，结果甚至比移除整个模块更差。来自其他版本的候选评论可能与原始评论无关，从而为复现带来噪声上下文。此外，更长的上下文需要更频繁地调用 LLM 进行历史压缩。这导致成功率从 72.73%（40/55）下降到 54.55%（30/55），相对下降 25.00%，平均复现时间从 146.66 秒增加到 175.21 秒，增加了 19.46%。移除 LogAnalyzer 使成功率降低了 30.00%，平均复现时间减少了 0.79%。移除 ResourceDiagnoser 使成功率降低了 7.50%，平均复现时间增加了 6.19%。与基线相比，RevPerf_UI 变体的成功率降低了 10.00%，完成时间增加了 16.18%。为了说明 RevPerf 的有效性，我们基于成功案例进行了分析。

成功检测分析。首先，RevPerf 能够识别评论中提到的应用设置和系统设置，并主动检查和纠正提及设置与当前设置之间的不一致。例如，Aegis#3 指出：“它几乎完美，但请尊重我减少动画的 Android 设置，或者提供一个禁用它们的选项。”这些动画无法在应用内禁用，导致用户不适。在反馈驱动执行阶段，RevPerf 退出应用并导航到系统设置以禁用动画，从而为成功检测提供了前提条件。通过这一调整，RevPerf 成功复现了评论中描述的与动画相关的性能问题。

其次，ReviewAggregator 通过检索同一应用版本中的其他相关评论，帮助 LLM 获取更丰富的上下文。例如，AntennaPod#1 报告：“播放时熄屏再亮屏，暂停／播放按钮就失灵了。必须返回队列列表并从那里按播放。”从这一条评论中，我们只能推断问题与屏幕状态变化后的播放控制有关。然而，评论并未明确说明可复现的操作序列或症状之外的可观察应用行为。在这种情况下，ReviewAggregator 检索到另一条评论：“每当我尝试使用音频控件暂停或播放时，整个应用停止响应。但它不会崩溃。当我从应用列表中关闭应用时，它仍在后台继续播放，除非我强制退出应用，否则无法停止音频。”这条额外的评论提供了更明确的操作序列，并澄清了结果行为（例如，UI 无响应和后台播放）。借助增强的上下文，LLM 能够为后续执行阶段生成更具体、更可操作的复现步骤。

此外，我们的框架用多个分析器提高检测的稳健性。性能问题可以在特定情况下被多个分析器检测到。例如，虽然 QKSMS#1 中的内存泄漏问题（参见图 3）通过监控内存使用被成功检测到，但 LogAnalyzer 也能识别出报告“资源未能调用 close”（`A resource failed to call close.`）的日志。这些发现表明，我们的框架具备互补的检测能力，并不完全依赖于单一组件。

## 6 讨论

在本节中，我们讨论了在手动复现过程中遇到的失败案例，这些复现工作是为了构建一个可复现的关于性能问题的评论数据集。我们还总结了实验中的关键发现。

### 6.1 失败案例研究

在我们收集的数据集中，91.07%（561/616）的问题即使已被开发者确认，由于数据需求，仍然无法被作者成功复现。我们将失败归因于以下两个原因。

第一个原因是触发性能问题所需的数据量不足。例如，在消息应用 QKSMS 中，有用户报告包含超过 18,000 条消息的对话导致卡顿和性能缓慢。手动填充如此大量的内容是不切实际的，因此我们无法复现类似依赖大规模数据量的性能问题。

第二个原因是复现性能问题所需的数据类型具有异质性。在尝试复现 WordPress 性能问题的过程中，许多用户报告了与文章“块”功能相关的卡顿和冻结行为。由于块是支持多种内容类型和样式变化的核心组成元素，我们在确定复现所报告性能退化所需的确切块配置时面临了重大挑战。

### 6.2 从复现研究中获得的见解

用户报告与故障模式之间的概念不匹配。用户评论通常夹杂无关信息且以症状为导向，其措辞可能与开发者定义的故障模式不匹配。我们以常用术语“冻结”为例说明这种不匹配：它是一个涵盖性术语，可能表示多种底层行为。我们的手动调查显示，“冻结”报告可能对应以下几种不同情况：

- 真正的无响应（类似 ANR 的行为）：应用变得真正无响应，看起来像冻结了。

- UI 上长时间运行的工作无反馈：执行了繁重的计算，而 UI 没有提供进度指示器，导致用户在长时间等待后怀疑是死循环或挂起。

- 生命周期驱动的感知冻结：繁重任务与 UI 组件紧密耦合。当应用进入后台时，UI 更新可能暂停，导致应用看起来像冻结了，即使后台任务仍在继续，并且可能暂停或停滞任务本身。

- 不可靠的后台任务执行：任务缺乏可靠的后台任务管理（例如，在网络不佳或资源压力下的重试/退避或继续执行），导致执行间歇性，用户感知到冻结。

这些故障语义只有在我们手动复现过程中执行并观察应用行为时才变得明显。因此，基于关键字的匹配是不够的。由于仅凭评论文本无法可靠地消除这种歧义，静态分析提供的诊断指导也有限，这进一步凸显了自动化方法的重要性。

## 7 相关工作

**自动化 Bug 复现。** 自动化复现研究的先前工作主要集中在复现崩溃和功能问题上，值得注意的方法包括 ReCDroid/ReCDroid+ [61, 62]、ReproBot [60]、MACA [41]、DroidScope [28] 和 Yakusu [20]。这些方法受限于可用信息资源的质量和目标应用的复杂性。为了解决这些限制，近期工作通过利用 LLM 能力改进了自动化 Bug 复现，从将 Bug 报告转换为结构化实体 [21]，到整合反馈机制以提高准确性 [55]，并最终实现了从最简的单句描述进行复现 [27]。

为了利用更多样化的信息来源，RepRev [35] 采用了 NLP 技术和探索算法，从应用评论中提取与崩溃相关的实体，实现了 69.84% 的复现成功率。

**Android 性能问题分析。** 多项研究从不同角度分析了 Android 性能问题。Liu 等人 [45] 对来自流行 Android 应用的 70 个真实世界性能 Bug 进行了实证研究，以描述其特性并识别常见的 Bug 模式。他们通过构建一个静态分析工具验证了其发现，该工具成功检测到了 126 个新的性能问题。Liao 等人 [38] 进行了一项实证研究，利用应用评论来调查移动应用性能问题的根本原因，并总结了用于分析性能问题的现有数据集和方法。Kumari 等人 [33] 定性分析了 385 个 Stack Overflow 问答帖子，制定了两个不同的分类法，对 Android 应用中的性能问题及其根本原因进行分类。虽然许多研究从不同角度分析了性能问题的特征，但大多数现有的通用检测工具仍然依赖于静态分析 [36, 46, 49] 和动态分析 [17, 29]。探索用于 Android 性能问题检测的深度学习方法的研究有限。Jabbarvand 等人 [30] 采用深度学习模型来观察运行时特征并定位能量异常。最近，一种基于视觉的检测方法 [43] 已被应用于检测性能问题，包括应用中的 GUI 卡顿和图片加载时间过长。然而，这些方法针对特定应用，不能用于跨其他应用的通用检测。

## 8 效度威胁

内部效度。LLM 固有的随机性可能导致输出结果出现差异。我们通过多重验证检查和结构化提示工程来应对这一问题。用户评论的噪声特性可能影响语义搜索相关信息的准确性。这一挑战主要通过一个二次的、细粒度的过滤阶段来缓解，该阶段同样利用 LLM 进行更精确、基于规则的过滤。数据标注的准确性对内部效度构成潜在威胁。由于我们手动构建数据集并执行多类分类，标注过程的可靠性可能影响实验结果。为缓解此问题，我们进行了初始测试标注，并为边界和重叠情况制定了详细指南。在手动复现评论数据集的构建过程中，一位作者尝试在模拟器中复现 616 条评论。为应对可能因误解模糊评论描述而导致的假阴性，复现失败的案例由第二位作者独立验证。

外部效度。外部效度主要关注数据集的代表性以及实验环境的影响。为增强我们发现的泛化能力，我们的数据集通过参考先前自动化复现研究 [21, 27, 55] 中的应用列表构建，并限制每个应用包含的评论数量，以确保更均衡的选择。尽管如此，性能问题的复现通常对特定的环境配置和数据高度敏感，这意味着尽管我们努力标准化测试环境，结果仍可能因不同设置而异。为获取更完整、更具体的环境描述，我们引入了评论增强阶段。该阶段利用基于语义的检索和基于 LLM 的过滤，从主题相似的评论样本中收集额外信息，从而能够更详细地描述性能问题及其对应的实验环境。

## 9 结论

受自动化崩溃复现研究近期进展的启发，本文提出了 RevPerf，一个新颖的框架，它利用应用评论获取性能问题的详细描述，自动复现这些问题，并通过多种方法灵活判断问题是否被触发。使用我们精心整理的数据集（包含来自 29 个应用的 95,067 条评论），RevPerf 框架成功复现了应用评论中 55 个性能问题中的 40 个。在此过程中观察到的平均复现时间为 146.66 秒。据我们所知，这是首个利用 LLM 从用户评论中检测性能问题的工作。该方法使移动应用开发者和维护团队能够有效且高效地处理性能问题，从而提供了显著的实用价值。未来工作中，我们计划通过集成更广泛的检测方法并丰富其背景知识，来扩展 RevPerf 的适用性。未来的工作还将侧重于纳入更多可自动调节的环境参数，以模拟更真实、更多样化的实验环境。

## 参考文献

[1] [n. d.]. Android Debug Bridge (Adb) | Android Studio. https://developer.android.com/tools/adb

[2] [n. d.]. AnkiDroid Flashcards - Apps on Google Play. https://play.google.com/store/apps/details?id=com.ichi2.anki&hl=en

[3] [n. d.]. ANRs | App Quality. https://developer.android.com/topic/performance/vitals/anr

[4] [n. d.]. Canvas | API Reference. https://developer.android.com/reference/android/graphics/Canvas

[5] [n. d.]. File Size and Length Limits | CLion. https://www.jetbrains.com/help/clion/configuring-file-size-limit.html

[6] [n. d.]. Genymotion - Android Emulator in the Cloud and for PC & Mac. https://www.genymotion.com/

[7] [n. d.]. JoMingyu/Google-Play-Scraper: Google Play Scraper for Python Inspired by <facundoolano/Google-Play-Scraper>. https://github.com/JoMingyu/google-play-scraper

[8] [n. d.]. Logcat Command-Line Tool | Android Studio. https://developer.android.com/tools/logcat

[9] [n. d.]. Markor | F-Droid - Free and Open Source Android App Repository. https://f-droid.org/packages/net.gsantner.markor/

[10] [n. d.]. QKSMS - Apps on Google Play. https://play.google.com/store/apps/details?id=com.moez.QKSMS&hl=en

[11] [n. d.]. RevPerf.

[12] [n. d.]. SentenceTransformers Documentation — Sentence Transformers Documentation. https://sbert.net/

[13] 2025. Openatx/Uiautomator2. openatx. https://github.com/openatx/uiautomator2

[14] Abhijeet Banerjee, Lee Kee Chong, Clément Ballabriga, and Abhik Roychoudhury. 2017. Energypatch: Repairing resource leaks to improve energy-efficiency of android apps. IEEE Transactions on Software Engineering 44, 5 (2017), 470–490.

[15] Antonin Carette, Mehdi Adel Ait Younes, Geoffrey Hecht, Naouel Moha, and Romain Rouvoy. 2017. Investigating the energy impact of android smells. In 2017 IEEE 24th International Conference on Software Analysis, Evolution and Reengineering (SANER). IEEE, 115–126.

[16] Jieshan Chen, Jiamou Sun, Sidong Feng, Zhenchang Xing, Qinghua Lu, Xiwei Xu, and Chunyang Chen. 2023. Unveiling the tricks: Automated detection of dark patterns in mobile applications. In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology. 1–20.

[17] Marco Couto, João Saraiva, and João Paulo Fernandes. 2020. Energy refactorings for android in the large and in the wild. In 2020 IEEE 27th international conference on software analysis, evolution and reengineering (SANER). IEEE, 217–228.

[18] David Curry. [n. d.]. Android Statistics (2025). https://www.businessofapps.com/data/android-statistics/

[19] Umar Farooq and Zhijia Zhao. 2018. Runtimedroid: Restarting-free runtime change handling for android apps. In Proceedings of the 16th Annual International Conference on Mobile Systems, Applications, and Services. 110–122.

[20] Mattia Fazzini, Martin Prammer, Marcelo d’Amorim, and Alessandro Orso. 2018. Automatically translating bug reports into test cases for mobile apps. In Proceedings of the 27th ACM SIGSOFT International Symposium on Software Testing and Analysis. 141–152.

[21] Sidong Feng and Chunyang Chen. 2024. Prompting Is All You Need: Automated Android Bug Replay with Large Language Models. In Proceedings of the IEEE/ACM 46th International Conference on Software Engineering. ACM, Lisbon Portugal, 1–13. doi:10.1145/3597503.3608137

[22] Cuiyun Gao, Wujie Zheng, Yuetang Deng, David Lo, Jichuan Zeng, Michael R Lyu, and Irwin King. 2019. Emerging app issue identification from user feedback: Experience on wechat. In 2019 IEEE/ACM 41st International Conference on Software Engineering: Software Engineering in Practice (ICSE-SEIP). IEEE, 279–288.

[23] Yi Gao, Yang Luo, Daqing Chen, Haocheng Huang, Wei Dong, Mingyuan Xia, Xue Liu, and Jiajun Bu. 2017. Every pixel counts: Fine-grained UI rendering analysis for mobile applications. In IEEE INFOCOM 2017-IEEE Conference on Computer Communications. IEEE, 1–9.

[24] Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, et al. 2024. The llama 3 herd of models. arXiv preprint arXiv:2407.21783 (2024).

[25] Sarra Habchi, Naouel Moha, and Romain Rouvoy. 2019. The rise of android code smells: Who is to blame?. In 2019 IEEE/ACM 16th International Conference on Mining Software Repositories (MSR). IEEE, 445–456.

[26] Alex Havrilla and Maia Iyer. 2024. Understanding the Effect of Noise in LLM Training Data with Algorithmic Chains of Thought. arXiv:2402.04004 [cs] doi:10.48550/arXiv.2402.04004

[27] Yuchao Huang, Junjie Wang, Zhe Liu, Mingyang Li, Song Wang, Chunyang Chen, Yuanzhe Hu, and Qing Wang. 2025. One Sentence Can Kill the Bug: Auto-replay Mobile App Crashes from One-sentence Overviews. IEEE Transactions on Software Engineering (2025), 1–15. doi:10.1109/TSE.2025.3535938

[28] Yuchao Huang, Junjie Wang, Zhe Liu, Song Wang, Chunyang Chen, Mingyang Li, and Qing Wang. 2023. Context-aware bug reproduction for mobile apps. In 2023 IEEE/ACM 45th International Conference on Software Engineering (ICSE). IEEE, 2336–2348.

[29] Reyhaneh Jabbarvand and Sam Malek. 2017. μdroid: an energy-aware mutation testing framework for android. In Proceedings of the 2017 11th Joint Meeting on Foundations of Software Engineering. 208–219.

[30] Reyhaneh Jabbarvand, Forough Mehralian, and Sam Malek. 2020. Automated construction of energy test oracles for Android. In Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering. 927–938.

[31] Reyhaneh Jabbarvand, Alireza Sadeghi, Hamid Bagheri, and Sam Malek. 2016. Energy-aware test-suite minimization for android apps. In Proceedings of the 25th International Symposium on Software Testing and Analysis. 425–436.

[32] Yu Kang, Yangfan Zhou, Hui Xu, and Michael R Lyu. 2016. DiagDroid: Android performance diagnosis via anatomizing asynchronous executions. In Proceedings of the 2016 24th ACM SIGSOFT International Symposium on Foundations of Software Engineering. 410–421.

[33] Nisha Kumari, Teerath Das, and Tommi Mikkonen. 2024. An Empirical Study on Understanding Performance Issues and Causes in Android Apps. In 2024 IEEE International Conference on Source Code Analysis and Manipulation (SCAM). IEEE, Flagstaff, AZ, USA, 242–247. doi:10.1109/SCAM63643.2024.00032

[34] Zhanyao Lei, Wenhua Zhao, Zhenkai Ding, Mingyuan Xia, and Zhengwei Qi. 2022. AppSPIN: reconfiguration-based responsiveness testing and diagnosing for Android Apps. Automated Software Engineering 29, 2 (2022), 47.

[35] Shuyue Li, Jiaqi Guo, Ming Fan, Jian-Guang Lou, Qinghua Zheng, and Ting Liu. 2020. Automated Bug Reproduction from User Reviews for Android Applications. In Proceedings of the ACM/IEEE 42nd International Conference on Software Engineering: Software Engineering in Practice. ACM, Seoul South Korea, 51–60. doi:10.1145/3377813.3381355

[36] Wenjie Li, Yanyan Jiang, Chang Xu, Yepang Liu, Xiaoxing Ma, and Jian Lü. 2019. Characterizing and detecting inefficient image displaying issues in Android apps. In 2019 IEEE 26th international conference on software analysis, evolution and reengineering (SANER). IEEE, 355–365.

[37] Xueliang Li, Yuming Yang, Yepang Liu, John P Gallagher, and Kaishun Wu. 2020. Detecting and diagnosing energy issues for mobile applications. In Proceedings of the 29th ACM SIGSOFT International Symposium on Software Testing and Analysis. 115–127.

[38] Dianshu Liao, Shidong Pan, Siyuan Yang, Yanjie Zhao, Zhenchang Xing, and Xiaoyu Sun. 2024. Automatically Analyzing Performance Issues in Android Apps: How Far Are We? arXiv:2407.05090 [cs] doi:10.48550/arXiv.2407.05090

[39] Hao Lin, Cai Liu, Zhenhua Li, Feng Qian, Mingliang Li, Ping Xiong, and Yunhao Liu. 2023. Aging or glitching? what leads to poor android responsiveness and what can we do about it? IEEE Transactions on Mobile Computing 23, 2 (2023), 1521–1533.

[40] Mario Linares-Vasquez, Christopher Vendome, Qi Luo, and Denys Poshyvanyk. 2015. How Developers Detect and Fix Performance Bottlenecks in Android Apps. In 2015 IEEE International Conference on Software Maintenance and Evolution (ICSME). IEEE, Bremen, Germany, 352–361. doi:10.1109/ICSM.2015.7332486

[41] Hui Liu, Mingzhu Shen, Jiahao Jin, and Yanjie Jiang. 2020. Automated classification of actions in bug reports of mobile apps. In Proceedings of the 29th ACM SIGSOFT International Symposium on Software Testing and Analysis. 128–140.

[42] Jierui Liu, Tianyong Wu, Jun Yan, and Jian Zhang. 2016. Fixing resource leaks in android apps with light-weight static analysis and low-overhead instrumentation. In 2016 IEEE 27th international symposium on software reliability engineering (ISSRE). IEEE, 342–352.

[43] Wei Liu, Feng Lin, Linqiang Guo, Tse-Hsun Chen, and Ahmed E Hassan. 2025. GUIWatcher: Automatically Detecting GUI Lags by Analyzing Mobile Application Screencasts. arXiv preprint arXiv:2502.04202 (2025).

[44] Yi Liu, Jue Wang, Chang Xu, Xiaoxing Ma, and Jian Lü. 2018. NavyDroid: an efficient tool of energy inefficiency problem diagnosis for Android applications. Science China Information Sciences 61 (2018), 1–20.

[45] Yepang Liu, Chang Xu, and Shing-Chi Cheung. 2014. Characterizing and detecting performance bugs for smartphone applications. In Proceedings of the 36th international conference on software engineering. 1013–1024.

[46] Yifei Lu, Minxue Pan, Yu Pei, and Xuandong Li. 2022. Detecting resource utilization bugs induced by variant lifecycles in Android. In Proceedings of the 31st ACM SIGSOFT International Symposium on Software Testing and Analysis. 642–653.

[47] Daniel Martens and Walid Maalej. 2019. Towards Understanding and Detecting Fake Reviews in App Stores. Empirical Software Engineering 24, 6 (Dec. 2019), 3316–3355. doi:10.1007/s10664-019-09706-9

[48] William Martin, Federica Sarro, Yue Jia, Yuanyuan Zhang, and Mark Harman. 2016. A survey of app store analysis for software engineering. IEEE transactions on software engineering 43, 9 (2016), 817–847.

[49] Linjie Pan, Baoquan Cui, Hao Liu, Jiwei Yan, Siqi Wang, Jun Yan, and Jian Zhang. 2020. Static asynchronous component misuse detection for Android applications. In Proceedings of the 28th ACM Joint Meeting on European Software Engineering Conference and Symposium on the Foundations of Software Engineering. 952–963.

[50] Lenin Ravindranath, Jitendra Padhye, Sharad Agarwal, Ratul Mahajan, Ian Obermiller, and Shahin Shayandeh. 2012. {AppInsight}: Mobile App Performance Monitoring in the Wild. In 10th USENIX Symposium on Operating Systems Design and Implementation (OSDI 12). 107–120.

[51] Nils Reimers and Iryna Gurevych. 2019. Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks. In Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing. Association for Computational Linguistics. http://arxiv.org/abs/1908.10084

[52] Wei Song, Mengqi Han, and Jeff Huang. 2021. IMGDroid: Detecting image loading defects in Android applications. In 2021 IEEE/ACM 43rd International Conference on Software Engineering (ICSE). IEEE, 823–834.

[53] Ting Su, Jue Wang, and Zhendong Su. 2021. Benchmarking Automated GUI Testing for Android against Real-World Bugs. In Proceedings of 29th ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering (ESEC/FSE). 119–130. doi:10.1145/3468264.3468620

[54] Lorenzo Villarroel, Gabriele Bavota, Barbara Russo, Rocco Oliveto, and Massimiliano Di Penta. 2016. Release planning of mobile apps based on user reviews. In Proceedings of the 38th International Conference on Software Engineering. 14–24.

[55] Dingbang Wang, Yu Zhao, Sidong Feng, Zhaoxu Zhang, William G. J. Halfond, Chunyang Chen, Xiaoxia Sun, Jiangfan Shi, and Tingting Yu. 2024. Feedback-Driven Automated Whole Bug Report Reproduction for Android Apps. In Proceedings of the 33rd ACM SIGSOFT International Symposium on Software Testing and Analysis. 1048–1060. arXiv:2407.05165 [cs] doi:10.1145/3650212.3680341

[56] Xinchen Wang, Pengfei Gao, Xiangxin Meng, Chao Peng, Ruida Hu, Yun Lin, and Cuiyun Gao. 2024. AEGIS: An Agent-based Framework for General Bug Reproduction from Issue Descriptions. arXiv:2411.18015 [cs] doi:10.48550/arXiv.2411.18015

[57] Zehao Wang, Wei Liu, Jinfu Chen, and Tse-Hsun (Peter) Chen. 2025. RPerf: Mining User Reviews Using Topic Modeling to Assist Performance Testing: An Industrial Experience Report. Journal of Systems and Software 222 (April 2025), 112283. doi:10.1016/j.jss.2024.112283

[58] Dacong Yan, Shengqian Yang, and Atanas Rountev. 2013. Systematic testing for resource leaks in Android applications. In 2013 IEEE 24th International Symposium on Software Reliability Engineering (ISSRE). IEEE, 411–420.

[59] Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, and Yuan Cao. [n. d.]. REAC T: SYNERGIZING REASONING AND ACTING IN LANGUAGE MODELS. ([n. d.]).

[60] Zhaoxu Zhang, Robert Winn, Yu Zhao, Tingting Yu, and William GJ Halfond. 2023. Automatically reproducing android bug reports using natural language processing and reinforcement learning. In Proceedings of the 32nd ACM SIGSOFT International Symposium on Software Testing and Analysis. 411–422.

[61] Yu Zhao, Ting Su, Yang Liu, Wei Zheng, Xiaoxue Wu, Ramakanth Kavuluru, William GJ Halfond, and Tingting Yu. 2022. Recdroid+: Automated end-to-end crash reproduction from bug reports for android apps. ACM Transactions on Software Engineering and Methodology (TOSEM) 31, 3 (2022), 1–33.

[62] Yu Zhao, Tingting Yu, Ting Su, Yang Liu, Wei Zheng, Jingzhi Zhang, and William GJ Halfond. 2019. Recdroid: automatically reproducing android application crashes from bug reports. In 2019 IEEE/ACM 41st International Conference on Software Engineering (ICSE). IEEE, 128–139.

[63] Zhanke Zhou, Rong Tao, Jianing Zhu, Yiwen Luo, Zengmao Wang, and Bo Han. [n. d.]. Can Language Models Perform Robust Reasoning in Chain-of-thought Prompting with Noisy Rationales? ([n. d.]).
