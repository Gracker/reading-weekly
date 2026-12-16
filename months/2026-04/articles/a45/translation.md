> 原作见[原文](https://arxiv.org/abs/2502.04202v1)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07-01 的补译回填（deepseek-chat 生成），非 2026-04 原始归档；03-精读 为 2026-04 原件。

GUIWatcher：通过分析移动应用录屏自动检测 GUI 卡顿

Wei Liu¹, Feng Lin¹, Linqiang Guo¹, Tse-Hsun (Peter) Chen¹, Ahmed E. Hassan²

¹ 康考迪亚大学软件性能、分析与可靠性（SPEAR）实验室，蒙特利尔，加拿大
² 女王大学软件分析与智能实验室（SAIL）

w_liu201@encs.concordia.ca, feng.lin@mail.concordia.ca, g_linqia@live.concordia.ca
peterc@encs.concordia.ca, ahmed@cs.queensu.ca

摘要——图形用户界面（GUI）在移动应用中扮演着核心角色，直接影响可用性和用户体验。然而，GUI 卡顿（即界面响应延迟或视觉不流畅）会严重损害用户满意度。现有检测方法通常依赖底层系统指标，如帧率、CPU 和内存使用率，但这些指标与用户感知的性能问题之间并不一定存在直接关联 [10, 11, 12]。
arXiv:2502.04202v1 [cs.SE] 2025年2月6日

满意度。糟糕的GUI性能，例如卡顿或无响应，会导致负面用户体验并降低移动应用评分。在本文中，我们提出GUIWatcher，一个通过分析应用使用或GUI测试期间录制的屏幕录像来检测GUI卡顿的框架。GUIWatcher利用计算机视觉技术识别三种类型的卡顿帧（即抖动帧、长加载帧和冻结帧），并优先处理那些严重影响用户体验的最严重帧。我们的方法使用真实世界的移动应用测试进行评估，在检测屏幕录像中的GUI卡顿方面取得了高精度，平均精确率为0.91，召回率为0.96。从GUIWatcher检测到的卡顿中生成的全面错误报告，帮助开发者聚焦更关键的问题并进行高效调试。此外，GUIWatcher已部署在真实的生产环境中，持续监控应用性能并成功识别出关键的GUI性能问题。通过提供一种识别和解决GUI卡顿的实用方案，GUIWatcher有助于提升用户满意度以及移动应用的整体质量。

索引词——移动应用，GUI卡顿，性能。

I. 引言

非功能性性能特征，特别是图形用户界面（GUI）的响应性和流畅性，对于用户对移动应用的满意度至关重要[1, 2, 3]。随着移动设备变得更加强大和普及，用户对无缝性能的期望也随之提高。像GUI卡顿这样的性能问题会显著且直接地影响用户对应用质量的感知。频繁或严重的卡顿可能导致用户放弃使用该应用。

屏幕录像是移动设备屏幕在应用使用或GUI测试期间的记录。分析屏幕录像提供了一种从用户角度直接识别潜在GUI性能问题（例如卡顿）的方法。这些屏幕录像捕捉了移动系统渲染的每一帧的确切序列，每一帧都代表一个带有时间戳标记的特定时间点的静态UI图像。这为性能分析创造了丰富的数据源。然而，手动审查屏幕录像以判断应用是否缓慢或正在卡顿，既耗时又费力。对于以60Hz录制的一分钟屏幕录像，审查者必须逐一检查3600帧以定位问题并进行进一步分析。在持续集成（CI）环境中，频繁的代码更新和自动化测试会产生大量屏幕录像，这使得该过程变得更加不可行。

为了应对这些挑战，我们与A公司合作开发了GUIWatcher，这是一个利用计算机视觉技术自动从移动应用屏幕录像中检测GUI卡顿的框架——这些卡顿是用户在使用应用时感知到的性能延迟或缺乏流畅性。这些屏幕录像提供了从最终用户角度了解应用行为的直接视角，使其成为识别性能问题的理想选择。虽然从公司的角度来看，轻微的卡顿可能可以接受，但严重的卡顿会显著损害用户体验。GUIWatcher进一步识别这些关键的GUI卡顿，使公司能够在影响更广泛的用户群之前解决高影响问题。GUIWatcher是一个由两个关键组件组成的框架。
应用程序并留下极其负面的评价，最终损害应用评分和整体声誉。  
尽管性能问题日益受到重视，传统的图形用户界面（GUI）测试工具往往难以检测出与用户感知卡顿相符的问题。虽然一些研究采用源代码静态分析来识别移动应用中的性能问题[4, 5, 6, 7, 8, 9]，但这些方法识别出的问题可能无法准确反映用户对无响应体验的感受。此外，静态分析工具严重依赖已知的性能模式，限制了其在真实场景中的适用性。其他传统方法通常关注CPU使用率等底层指标，  
本工作包含两个组件：(1) GUI测试与视频录制，以及(2) GUI性能卡顿检测。在第一个组件中，我们对移动应用执行GUI测试以模拟用户交互（例如点击）。测试期间，我们录制屏幕录像以捕捉移动设备的屏幕画面。为尽量减少测试和录制过程中的额外性能开销，我们使用外部硬件高效地录制屏幕录像。在第二个组件中，我们实现了一种基于规则的方法，结合图像相似度与目标检测技术，识别三种类型的GUI卡顿：(1) 抖动帧——导致UI流畅性中断的丢帧，(2) 长加载帧——指示资源加载时间过长、导致
[源页 2]

糟糕的用户体验；(3) 冻结帧——视觉上下文（例如 GUI 元素出现卡顿）的帧，UI 看起来无响应，给用户交互带来冻结的印象，以帮助开发者优先处理直接影响用户体验的性能问题。

我们首先应用结构相似性指数（SSIM）[13] 的图像相似度技术对屏幕录像进行处理，提取静态帧（即未发生变化的帧），以缩小分析范围并提高效率。由于用户感知到这些静态帧长时间未变化，可能会产生卡顿感，并指示潜在的性能问题。接下来，我们将静态帧分类为可能表示 GUI 卡顿的潜在问题帧。为了评估这些帧，我们通过测量其呈现时间之间的间隔来计算它们的持续时间。如果任何间隔超过 100 毫秒（基于人机交互研究 [14, 15, 16, 17] 设定），我们将其归类为由卡顿帧引起的 GUI 卡顿。然后，我们根据内容区分长加载帧和冻结帧。长加载帧通常包含代表尚未加载内容的占位符，作为向用户提示加载正在进行的视觉线索。

为了区分这些帧类型，我们使用收集并手动标注了所有占位符的图像数据集，对预训练的 YOLO [18] 目标检测模型进行微调。利用微调后的 YOLO 模型，我们识别帧内的占位符。如果检测到占位符且总持续时间超过一秒，我们将其归类为由长加载帧引起的 GUI 卡顿。相反，如果未检测到占位符且总持续时间超过 100 毫秒，我们将其归类为由冻结帧引起的 GUI 卡顿。通过将这些技术与基于先前人机交互研究 [14, 15, 16, 17] 阈值的预定义规则相结合，GUIWatcher 能够有效检测这三种类型的 GUI 卡顿。此外，GUIWatcher 还能区分严重的 GUI 卡顿，以帮助开发者优先处理直接影响用户体验的性能问题。

*   我们使用真实世界的测试结果评估了 GUIWatcher，在检测 GUI 卡顿方面实现了平均 0.91 的精确率和 0.96 的召回率。
*   我们将 GUIWatcher 部署并集成到 A 公司的持续集成流水线中，以持续监控移动应用的 GUI 性能。我们还讨论了收到的积极反馈。

简而言之，我们希望这次成功的行业合作能够激励从事该方向的研究人员和从业者。未来的研究可能会考虑在其性能测试过程中采用更多以用户为中心的方法。

论文组织。第二部分提供了移动屏幕录像的背景知识，并概述了三种类型的 GUI 卡顿。第三部分详细介绍了我们的方法。第四部分使用真实世界的测试结果评估了我们的方法，而第五部分讨论了其生产环境的影响。第六部分讨论了相关工作，第七部分对论文进行了总结。

二、背景

在本节中，我们首先提供移动屏幕录像的背景信息，这些录像将渲染后的 GUI 捕获为视频。接下来，我们讨论三种类型 GUI 卡顿的细节，以及我们如何确定卡顿是否影响用户感知的质量。

A. 移动测试与屏幕录像

用户期望移动应用流畅且响应迅速，因为性能问题，如加载时间慢或 GUI 无响应，会显著降低用户体验，导致应用评分低甚至卸载 [3, 19]。因此，基于 GUI 的移动测试对于确保
这些问题帧的持续时间，并着重标记那些显著降低用户体验的帧。

为了评估 GUIWatcher 的有效性，我们使用真实世界测试结果的数据集进行了实验，具体来说，是从 A 公司的持续集成（CI）测试运行中收集的移动屏幕录像。评估结果显示，GUIWatcher 在检测 GUI 卡顿方面达到了 0.91 的平均精确率和 0.96 的平均召回率。此外，我们将 GUIWatcher 部署到了真实的生产环境中，作为 CI 的一部分来分析屏幕录像，以监控应用性能。GUIWatcher 已成功识别出许多严重的 GUI 卡顿。积极的反馈证实，由这些卡顿生成的全面错误报告为开发者提供了可操作的见解，用于调试和定位性能问题。这些报告还帮助他们优先修复那些对用户体验影响更大的关键问题。

本文的主要贡献如下：
*   我们提出了 GUIWatcher，一个 GUI 性能测试框架，通过分析移动屏幕录像来有效检测以用户为中心的 GUI 卡顿。
*   GUIWatcher 分析多种因素，例如用户交互（例如，滚动过程中的卡顿对人类感知的影响可能更大）、卡顿的持续时间和频率，以及这些卡顿帧的持续时间，着重标记那些显著降低用户体验的帧。

评估应用质量，因为它反映了实际的应用使用情况。开发者通常会编写测试脚本或利用自动化测试工具（如 Monkey [20]）来模拟用户交互和模仿应用使用。测试执行后，开发者分析测试期间收集的性能指标（例如，CPU 使用率和内存消耗）和运行日志，以识别潜在的性能问题。然而，这些指标通常无法捕捉用户的真实体验。例如，高 CPU 利用率并不总是与可感知的卡顿相关，而日志可能会忽略视觉问题。相比之下，屏幕录像提供了应用行为的视觉记录，允许进行更全面的用户体验分析。通过分析自动化测试期间记录的屏幕录像，我们可以更好地发现用户感知到的性能问题。

移动屏幕录像是一种记录，它捕捉移动设备屏幕上应用响应用户操作（例如，点击）的行为。它由一系列单独的帧组成，每个帧代表一个特定时间点的静态 UI 图像，并由时间戳标记。屏幕录像通常以与设备相同的帧率进行录制 [21]。每次屏幕更新时，都会捕获一个新帧。例如，移动设备通常以 60 帧每秒（FPS）的标准帧率运行 [22]，这意味着

[来源页 3]
f1  f2  f3  f4  f5  f6  f7  f8  f9
PTS = 0ms  PTS = 16ms  PTS = 33ms  PTS = 50ms  PTS = 66ms  PTS = 83ms  PTS = 100ms  PTS = 116ms  PTS = 133ms
图 1：录制的屏幕录像中的帧序列，每帧用索引（例如 f1）和 PTS 标注。
屏幕录制同样以 60 FPS 进行，相邻帧之间间隔约 16.7 毫秒 [23]。因此，屏幕录制回放反映了用户在移动设备上看到的内容，分析屏幕录制有助于识别应用使用过程中出现的性能问题（例如卡顿）。


![图 1](articles/a45/images/a45-001.png)


图 1 展示了一个由 9 帧组成的屏幕录制，每帧都标注了其显示时间戳 (PTS)。例如，帧 1 (f1) 在时间戳 0 毫秒处显示，随后帧 2 (f2) 在时间戳 16 毫秒处显示，以此类推，形成用户感知为流畅应用性能的无缝过渡。然而，如果这些过渡未能平滑渲染，就可能导致明显的 GUI 卡顿。

B. 指示潜在性能问题的三种 GUI 卡顿类型

在与 A 公司的合作中，我们发现了三种显著影响用户体验的不同 GUI 卡顿类型：抖动帧、长加载帧和冻结帧。这些性能问题反映了 GUI 卡顿，并对用户感知的应用质量产生负面影响。每个 GUI 卡顿都被标注为一个区间 [f_start, f_end]，其中 f_start 和 f_end 分别表示屏幕录制（即帧序列）中卡顿的起始和结束帧索引。为了使最终用户能够感知到卡顿，区间前后的帧需要表现出连续的过渡，这使得用户能够感知到过渡帧中的卡顿。下面，我们讨论所研究的三种 GUI 卡顿类型。

1) 抖动帧：像 Android 这样的移动操作系统通过生成并在屏幕上显示帧来渲染 UI。理想情况下，移动应用应以 60 FPS 的稳定帧率运行。然而，如果应用遇到 UI 渲染缓慢，系统可能被迫跳过一些帧，导致屏幕上出现重复闪烁，即所谓的抖动 [24]。这种抖动会导致帧率不稳定和延迟增加 [25]，从而造成糟糕的用户体验。例如，如图 2a 所示，Android 系统渲染了一系列帧。在渲染帧 2 之后，系统跳过或延迟了后续帧的渲染。因此，在时间戳 33 毫秒和 50 毫秒时，帧 2 的内容仍然显示在屏幕上，因为没有新帧被渲染（由虚线包围的图像表示）。帧 3 仅在时间戳达到 66 毫秒时才被渲染并显示在屏幕上。结果，用户可能会感觉到屏幕在 16 毫秒到 66 毫秒的时间戳之间卡住，因为屏幕显示没有变化，导致明显的卡顿。因此，帧 [f2, f3] 被识别为抖动帧。


![图 2](articles/a45/images/a45-002.png)


2) 长加载帧：移动应用需要加载必要的资源（例如图像）来显示各种内容并提升用户体验。然而，如果加载和显示耗时过长，最终用户可能会在页面资源逐步加载时遇到更多挑战 [26]。例如，低效或不正确的图像加载和显示操作会严重影响应用性能 [6, 8]，可能导致影响用户感知质量的长加载帧。
[源页面 4]

应用。如图 2b 所示，一个图片占位符从第 f2 帧开始出现，直到第 f5 帧才完全填充为图片，展示了三个连续的加载帧。如果连续加载帧的数量较多，用户可能会感觉应用无响应。

3) 冻结帧：响应性是显著影响用户体验的基本指标 [19]。然而，某些性能反模式，例如在 UI 线程上访问数据，会导致屏幕帧看起来卡顿或冻结，从而对用户感知的应用性能产生负面影响 [5]。这些数据访问操作可能计算密集且耗时，使得 UI 在数据检索完成前无响应，从而产生冻结帧。例如，在图 2c 中，当用户在屏幕上向上滚动时，页面会相应地滚动。然而，在此过渡期间，帧 [f2, f4] 保持冻结状态，这会对用户体验产生负面影响，并反映出潜在的性能问题。

C. 判断 GUI 延迟是否影响用户感知质量

评估 GUI 延迟是否影响用户对应用质量的感知，对于维持满足用户的流畅、响应式体验至关重要。然而，并非所有 GUI 延迟都同样明显或成问题。短暂且轻微的延迟通常不会被注意到，也不会影响用户对应用质量的感知 [27]。因此，确定延迟变得可感知并影响用户满意度的阈值，是确定性能改进优先级的关键。

人机交互 (HCI) 和用户体验设计领域的研究表明，为确保流畅体验，UI 反馈应在 100 毫秒内发生（在 60Hz 刷新率下大约为六帧）[14, 15, 16, 17]。因此，我们遵循该指南，将 100 毫秒设为阈值。

A. GUI 测试与视频捕获

如图 3 所示，我们的方法利用 GUI 屏幕录像（即一系列帧）作为输入来检测 GUI 延迟。该过程始于在 GUI 测试期间从真实移动应用中捕获这些 GUI 屏幕录像。在测试执行期间，测试会自动触发屏幕录制过程。我们以全帧率 (FPS) 录制屏幕录像，以全面分析响应用户操作（例如点击）的每一次屏幕变化。为最小化录制过程中的性能开销，我们使用专门的外部硬件，在移动设备将每一帧渲染到屏幕时进行捕获和保存。使用此类硬件可最大限度地减少屏幕录制对性能的影响，并确保录制的屏幕录像准确反映人眼所见。录制完成后，屏幕录像将作为视频文件存储，用于后续分析。


![图 3](articles/a45/images/a45-003.png)


B. GUI 延迟检测

1) 延迟检测器：此阶段旨在从屏幕录像中自动检测 GUI 延迟。输出包括检测到的 GUI 延迟的详细信息，例如屏幕录像名称、GUI 延迟类型、延迟在屏幕录像中的起始和结束帧索引，以及导致延迟的帧的持续时间。

如图 4 所示，我们首先提取静态帧（即最终用户感知为在一段时间内未发生变化的帧）。
用于识别由卡顿帧或冻结帧引起的GUI延迟）从给定的屏幕录像中提取，这些录像可能包含也可能不包含GUI延迟帧。另一方面，移动应用中图片加载时间会因图片大小、图片格式、网络状况及其他相关变量等因素而有显著差异。因此，我们将长加载帧的阈值设为一秒。


![图 4](articles/a45/images/a45-004.png)


**III. 方法**

手动分析屏幕录像以识别GUI延迟是一项耗时费力的工作，随着移动应用复杂性和数量的增加，这几乎变得不可能。由于应用在一分钟的交互中通常会生成数千帧，手动检查这些帧以检测性能问题（如卡顿、长加载和冻结帧）效率低下且容易出错。

为解决这些挑战，我们与行业合作伙伴A公司合作，提出了一种自动化方法，用于分析屏幕录像以高效准确地检测GUI延迟。图3展示了基于我们方法GUIWatcher的框架整体架构。它包含两个主要组件：GUI测试与视频捕获，以及GUI延迟检测。GUIWatcher已完全集成到A公司的开发流程中，作为持续测试和质量保证流程的一部分。CI

[来源页5]

**A. GUI测试与视频捕获**  
**B. GUI延迟检测**

屏幕录像  
GUI延迟  
屏幕录像类型  f_start  f_end  持续时间  

记录  1  基于阈值的  严重  
GUI延迟  
检测器  2  优先级排序器  延迟  
…  

图3：GUIWatcher的整体架构。

屏幕录像中的帧  

f1  f2  f3  f4  f5  f6  f7  

相似度  

图5：包含占位符的帧示例。


![图 5](articles/a45/images/a45-005.png)


从给定的屏幕录像中识别静态帧（这些帧可能包含也可能不包含GUI延迟）。这种方法有助于将后续分析集中在屏幕录像的特定时间段上，以加快分析速度。受先前研究[28, 29]的启发，我们采用结构相似性指数（SSIM）[13]——一种高度有效的、反映人类感知的图像相似度技术——来分割屏幕录像并识别静态帧。对于屏幕录像中的每一帧，我们计算其相对于前一帧的相似度分数。如果相似度分数超过预定义阈值，则表明与前一帧相比没有人类可感知的变化。例如，在图4中，帧f3到f6的相似度分数超过了预定义阈值，表明从f2到f6存在静态帧（包含f2是因为它是显示后续无变化的第一个帧）。

提取这些静态帧后，我们应用基于规则的性能缺陷检测方法来识别第二节中讨论的三种GUI延迟类型。

**卡顿帧。** 当帧被跳过或延迟时，就会发生卡顿，导致屏幕显示前一帧的内容。这使得用户感觉屏幕暂时卡住，因为显示未能按预期更新。我们通过识别两帧渲染间隔超过16.7毫秒（对应标准帧率）的帧来检测卡顿。
静态帧  
我们通过收集大量移动设备截图（即图像）并手动标注其中的占位符，构建了一个图像数据集。然后，我们使用该数据集对预训练的 YOLO [18] 模型进行微调。YOLO 是一种基于计算机视觉的目标检测模型，使用来自多种来源（如 ImageNet [30]）的图像进行预训练。然而，其训练数据不包含任何关于移动应用屏幕的上下文信息。微调过程利用我们的移动应用数据优化模型参数，使其能够准确检测图像中占位符的存在与否及其位置。我们对微调后的 YOLO 模型进行了评估，发现它在检测占位符方面达到了较高的精确率和召回率。

具体来说，我们关注静态帧（即 SSIM 分数大于某个阈值的连续帧）中的第一帧。如果微调后的 YOLO 模型在第一帧中检测到占位符，并且第一帧与最后一帧之间的持续时间（通过减去各自的呈现时间计算）超过一秒，则我们将此场景归类为由长加载帧引起的 GUI 卡顿。静态帧中第一帧和最后一帧的索引被标记为长加载帧的起始帧和结束帧，记为区间 [f_start, f_end]。

冻结帧。冻结帧是指屏幕上显示的内容变得无响应，导致画面停止且没有任何变化。与长加载帧不同，冻结帧不包含指示资源加载的显式占位符。与卡顿帧（由于应用过载导致帧率不一致下降）相比，冻结帧代表由挂起（暂时锁定应用）引起的响应能力丧失。我们希望将检测到的 GUI 卡顿归类到相应的类别中。

以每秒 60 帧（FPS）的帧率为例。为了实现此检测，我们遍历所有静态帧，获取它们的呈现时间，并通过减去相邻帧的呈现时间来计算它们之间的间隔。如果任何间隔超过 16.7 毫秒，则检测到一次卡顿。此外，如果任何间隔超过 100 毫秒（表示跳过了六帧，如第二节所述），则将其归类为由卡顿帧引起的 GUI 卡顿。连续帧的索引被标记为卡顿帧的起始帧和结束帧，记为区间 [f_start, f_end]。

长加载帧。长加载帧表示资源加载，会因造成明显延迟而严重破坏用户体验。通常，帧中的占位符代表尚未加载的内容，作为加载进行中的视觉提示向用户展示。图 5 展示了包含占位符的帧示例。为了识别这些加载帧，我们使用微调后的目标检测模型来检测帧内的占位符。我们首先通过收集大量移动设备截图（即图像）并手动标注其中的占位符，构建了一个图像数据集。然后，我们使用该数据集对预训练的 YOLO [18] 模型进行微调。YOLO 是一种基于计算机视觉的目标检测模型，使用来自多种来源（如 ImageNet [30]）的图像进行预训练。然而，其训练数据不包含任何关于移动应用屏幕的上下文信息。微调过程利用我们的移动应用数据优化模型参数，使其能够准确检测图像中占位符的存在与否及其位置。我们对微调后的 YOLO 模型进行了评估，发现它在检测占位符方面达到了较高的精确率和召回率。

具体来说，我们关注静态帧（即 SSIM 分数大于某个阈值的连续帧）中的第一帧。如果微调后的 YOLO 模型在第一帧中检测到占位符，并且第一帧与最后一帧之间的持续时间（通过减去各自的呈现时间计算）超过一秒，则我们将此场景归类为由长加载帧引起的 GUI 卡顿。静态帧中第一帧和最后一帧的索引被标记为长加载帧的起始帧和结束帧，记为区间 [f_start, f_end]。

冻结帧。冻结帧是指屏幕上显示的内容变得无响应，导致画面停止且没有任何变化。与长加载帧不同，冻结帧不包含指示资源加载的显式占位符。与卡顿帧（由于应用过载导致帧率不一致下降）相比，冻结帧代表由挂起（暂时锁定应用）引起的响应能力丧失。我们希望将检测到的 GUI 卡顿归类到相应的类别中。

图 4：GUI 卡顿检测示意图。
[源页面 6]

类型以便更好地进行 Bug 分类。因此，为了识别冻结帧，我们使用相同的微调 YOLO [18] 模型来检查静态帧的第一帧中是否存在占位符。如果占位符不存在，并且第一帧与最后一帧之间的持续时间超过 100 毫秒（通过减去它们各自的呈现时间计算得出），我们将这些静态帧归类为冻结帧。静态帧中第一帧和最后一帧的索引被标记为冻结帧的起始帧和结束帧，表示为区间 [f_start, f_end]。

2) 优先处理严重 GUI 卡顿：我们的方法可以检测到大量 GUI 卡顿实例。然而，一个问题是，某些卡顿可能持续时间较短（例如，刚好在 100 毫秒阈值边界上），而另一些则可能持续时间较长，严重影响最终用户的体验。此外，严重卡顿更可能指示潜在的性能问题。例如，考虑一个场景：用户在移动应用中点击了一个按钮，但屏幕切换延迟了几秒钟。这种延迟可能表明渲染过程中存在低效问题，或应用底层逻辑存在问题，这两者都是影响 GUI 的关键性能相关问题。我们将这些长时间卡顿归类为“严重 GUI 卡顿”，因为它们会显著降低用户体验，并可能指示需要立即关注的更深层性能瓶颈。

我们采用基于阈值的方法来优先处理严重 GUI 卡顿，因为它提供了一种简单而有效的方法来区分轻微延迟和重大延迟。卡顿持续时间是影响用户对 GUI 性能感知的关键特征。因此，我们设定了持续时间阈值，将任何超过这些限制的 GUI 卡顿归类为严重卡顿。在与 A 公司的用户体验专家协商后，我们确定了这些阈值，以准确反映用户对性能和 GUI 卡顿的感知。

IV. 评估

A. 实验设置

1) 从真实世界测试结果中收集数据集：为了有效检测和分析 GUI 性能问题，我们已将工具 GUIWatcher 部署在 A 公司持续集成（CI）流水线中的真实生产环境中。这种集成使得能够从 CI 测试运行中自动收集数据，这些测试运行作为公司质量保证流程的一部分定期执行。在每次测试运行期间，GUIWatcher 会捕获移动应用在各种使用场景下的屏幕录像，模拟真实的用户交互，例如点击、滚动和导航。

对于每次 CI 测试运行，该工具会以设备的原生帧率（通常为每秒 60 帧）记录详细的屏幕录像，从而能够精确检测到即使是微小的卡顿。记录的数据包括每帧的时间戳、系统资源使用情况（例如，CPU 和内存消耗），以及任何检测到的卡顿实例，这些实例被分为三类：卡顿帧、长加载帧和冻结帧。通过捕获这个全面的数据集，我们可以分析各种测试场景中不同类型 GUI 卡顿的发生、持续时间和频率。

2) 标注真实数据集：为了创建用于评估 GUIWatcher 的真实数据集，我们邀请了 A 公司的五位用户体验专家。这些专家是根据他们在移动应用测试方面的丰富经验选出的。每位专家独立观看屏幕录像回放并审查相应的图像以识别卡顿。他们评估屏幕录像以确定卡顿是否
我们设置了三个持续时间阈值：`tjanky`、`tload` 和 `tfrozen`，分别对应卡顿帧、长加载帧和冻结帧。任何超过这些阈值的 GUI 延迟都被 GUIWatcher 视为严重延迟，并将进行深入调查。由于保密协议（NDA），我们无法分享这些持续时间阈值的具体数值，但希望实施和部署 GUIWatcher 的从业者可以根据自身需求设置阈值。

C. GUIWatcher 的效率与录制开销

为了最小化被测移动设备上屏幕录制带来的开销，我们在受控环境中使用外部硬件进行录制。由于 NDA 限制，我们无法透露录制过程的实现细节。不过，为了衡量录制开销，我们监控了性能指标（如响应时间、CPU 利用率、内存消耗和帧率），以比较集成屏幕录制硬件前后的性能。集成后，我们未观察到性能下降，各项性能指标几乎保持不变（响应时间差异最多约 10ms）。这表明该开销在技术上无法被人眼察觉，并且分析屏幕录制内容可以精确标记每次 GUI 延迟实例的起始帧和结束帧，其显著程度足以影响用户体验。任何被至少一位专家识别出的 GUI 延迟实例都被归类为问题。这种方法使我们能够捕捉到那些可能不会对所有用户产生同等影响，但仍会损害整体用户体验的细微延迟。对于每次检测到的延迟，专家们会标记相关帧，并根据延迟类型和持续时间提供感知严重程度的详细信息。

B. GUIWatcher 检测 GUI 延迟的准确性

我们使用用户体验专家收集并标注的数据集作为评估基准。在屏幕录制场景中，当且仅当 GUIWatcher 定位的 GUI 延迟实例与基准中的延迟（标注为 `[fstart, fend]`）完全匹配，即起始帧索引和结束帧索引（`fstart` 和 `fend` 值）完全相同时，才认为该实例被正确识别。为了评估 GUIWatcher 检测 GUI 延迟的有效性，我们采用了精确率、召回率和 F1 分数：

*   **精确率** 是 GUIWatcher 识别为 GUI 延迟的所有实例中，正确识别的 GUI 延迟所占的比例。其定义如下：
    `Precision = #Correctly identified GUI lags / #Identified GUI lags`  (1)
表一：GUIWatcher在不同滞后类型上的性能检测结果  
我们发现GUIWatcher在从屏幕录像中检测GUI滞后时，平均精确率达到0.91，召回率达到0.96。我们的分析表明，引入额外的应用上下文可能进一步提升检测结果。

| 滞后类型 | 精确率 | 召回率 | F1分数 |
|----------|--------|--------|--------|
| 卡顿帧 | 0.92 | 0.98 | 0.95 |
| 长加载帧 | 0.91 | 0.96 | 0.93 |
| 冻结帧 | 0.91 | 0.95 | 0.93 |
| 各类平均 | 0.91 | 0.96 | 0.94 |

* 召回率是正确识别的GUI滞后数量占实际GUI滞后总数的比例，定义如下：  
  召回率 = 正确识别的GUI滞后数 / 实际GUI滞后数  (2)
* F1分数是精确率和召回率的调和平均数：  
  F1 = 2 × (精确率 × 召回率) / (精确率 + 召回率)  (3)

表一展示了使用GUIWatcher检测GUI性能滞后的结果，证明了其在检测这些滞后方面的高准确性。三种GUI滞后类型的精确率在0.91到0.92之间，召回率在0.95到0.98之间，F1分数在0.93到0.95之间。总体而言，GUIWatcher在所有滞后类型上实现了0.91的平均精确率和0.96的平均召回率。

尽管GUIWatcher取得了高精确率和召回率，但仍存在一些漏检或误检的情况。因此，我们对这些案例进行了进一步分析。我们发现某些因素导致了这些不准确。主要原因是，我们的方法基于先前的人机交互研究[14, 15]，采用100毫秒的阈值来确定用户通常能感知到卡顿帧引起滞后的最短持续时间。虽然这个阈值在大多数场景下效果良好，但仍可能导致漏检或误报。

C. 基于GUIWatcher结果报告性能缺陷  
我们将GUIWatcher应用于真实移动应用测试过程中录制的屏幕录像，成功识别出许多严重GUI滞后的实例，且具有高精确率和召回率。这些检测到的滞后实例对于报告性能缺陷尤其有价值，因为它们指示了潜在问题，并为开发者提供了可操作的见解，用于调试和定位性能问题。下面，我们概述如何对GUIWatcher识别出的严重滞后进行优先级排序，并生成相应的性能缺陷报告。

我们根据严重滞后的频率、持续时间、用户交互和视觉上下文进行优先级排序，以确保有效排名，因为排名越高的滞后越可能被感知为性能问题。1) 频率：每个严重滞后被分配一个排名等级，出现频率越高则排名越高。例如，反复出现的卡顿帧因其可能持续干扰用户交互而被标记为高优先级问题。2) 持续时间：严重滞后的持续时间越长，排名越高。例如，持续较长时间的加载帧优先级高于持续时间较短的加载帧。3) 用户交互：高交互事件期间的滞后获得更高优先级。用户对直接交互（如滚动）的响应延迟容忍度较低。4) 视觉上下文：我们还考虑每个滞后元素的视觉显著性。影响屏幕上主要视觉组件（如主内容区域）的加载帧，优先级高于影响次要或辅助元素的加载帧。
例如，持续时间低于100毫秒的卡顿帧，在屏幕频繁或复杂变化的场景下（如视频播放或快节奏动画），仍可能被用户感知。在这些情况下，即使轻微的异常也会引起用户注意，但GUIWatcher可能因持续时间短而未能标记。同样，某些超过阈值的长时间加载帧和冻结帧，当用户对延迟有特定场景预期时（例如等待大型媒体文件或复杂图像加载），可能不会被检测为高严重性问题。在这些情况下，用户预期到延迟，从而降低了将其视为性能问题的感知，但GUIWatcher可能仅基于持续时间将其标记为严重卡顿。这一分析表明，为了进一步提高检测准确性，GUIWatcher需要超越简单的时间阈值，纳入额外因素，例如用户交互类型、卡顿元素的视觉显著性以及特定应用功能的预期行为。通过整合这些上下文线索，GUIWatcher可以更有效地捕获最可能影响用户满意度的GUI卡顿。

在优先处理已识别的严重卡顿后，我们生成包含以下信息的综合错误报告：
• 测试场景：触发卡顿的具体测试用例和用户交互。
• 类型与排名：卡顿类型（卡顿帧、长时间加载帧或冻结帧）及其排名。
• 频率与持续时间：卡顿发生频率和持续时间的指标，帮助开发者理解问题的影响和一致性。
• 上下文：卡顿发生位置的信息，包括起始帧和结束帧、涉及的用户交互以及受影响的元素。
• 系统与资源数据：卡顿期间的性能指标，如CPU和内存使用情况，以协助诊断根本原因。
• 录屏片段：受影响帧的视频片段，使开发者能够直观评估卡顿对用户体验的影响。

我们收到了开发者基于这些卡顿生成的性能错误报告的积极反馈。他们确认了这些报告的有效性。
[Source page 8]
排名靠前的错误报告对用户满意度影响更大。因此，排序后的错误报告能帮助开发者聚焦于最以用户为中心的问题。所提供的全面信息，例如具体的测试场景、用户交互以及卡顿频率，极大地帮助开发者复现错误并定位其根本原因。

积极的从业者反馈证实，由 GUIWatcher 检测到的卡顿所生成的全面错误报告，能帮助开发者聚焦于更关键的问题并高效地进行调试。

V. 生产影响与讨论

图 6 展示了 GUIWatcher 的结果呈现示例。由于保密协议（NDA），我们无法展示 GUIWatcher 的实际用户界面，但希望提供一个说明性示例。GUIWatcher 的报告会显示检测到的 GUI 卡顿、其对应类型、开始和结束时间（及帧号）、持续时间和严重程度。该检测报告与屏幕录像相关联，并同时显示录制屏幕录像时的测试用户交互。一旦用户想要调查某个特定的 GUI 卡顿，GUIWatcher 会显示录制的屏幕录像以及经历卡顿的对应帧。这一过程极大地便利了分析工作。在将 GUIWatcher 部署到生产环境后，我们收到了许多来自从业者的积极反馈。下面，我们讨论收到的反馈，希望这些反馈能启发其他从业者和未来的研究。


![图 6](articles/a45/images/a45-006.png)


![表 I](articles/a45/images/a45-007.png)

（编者注：原译稿未引用表 I「GUIWatcher 检测性能类 GUI 卡顿的结果」，此处按原文位置补入原图。）

A. GUIWatcher 在检测以用户为中心的问题方面的有效性

GUIWatcher 已持续在线运行一段时间。每次代码更新时，我们都会执行自动化的 GUI 测试。

B. GUIWatcher 的实用性

GUIWatcher 提升调试效率。GUIWatcher 通过提供关于检测到的卡顿的全面信息，显著提升了调试效率，帮助开发者识别潜在的性能问题。GUIWatcher 能精确指示屏幕录像中 GUI 卡顿的位置和类型、用户操作（例如，点击、滑动、滚动）以及具体的测试场景，从而提供关于这些卡顿如何发生的洞察。通过聚焦于用户感知到的卡顿，开发者可以更好地理解这些卡顿如何直接影响用户。此外，对这些卡顿进行优先级排序，使开发者能够专注于最关键的用户体验问题。正如一位从业者所言：“全面的报告极大地减少了我们的调试时间，并帮助我们专注于对用户最重要的关键性能问题。”

GUIWatcher 增强持续性能监控。GUIWatcher 在从 GUI 角度监控移动应用性能方面至关重要。通过测试应用程序的不同版本并检查检测到的 GUI 卡顿的分布，开发者可以识别性能退化，并评估以用户为中心的性能是否随时间下降。此外，GUIWatcher 与持续集成（CI）管线的集成，使得每次构建都能实现自动化的 GUI 性能监控，帮助团队在开发周期早期捕获回归问题。正如一位从业者指出的：“GUIWatcher 已成为我们 CI 管线中不可或缺的一部分。其报告使我们能够快速识别并解决由近期变更引入的新性能卡顿，从而让我们能够在每次发布中提供更流畅的体验。”GUIWatcher 的定期报告帮助从业者跟踪性能趋势、识别重复出现的问题，并在潜在瓶颈影响用户之前主动加以解决。
在移动设备上执行测试并记录生成的屏幕录像，随后由 GUIWatcher 进行分析。  
C. GUIWatcher 的灵活性  

GUIWatcher 在 GUI 测试和卡顿检测两方面均展现出强大的适应性。它支持通过多种测试方法（无论是手动测试还是自动化 GUI 测试工具）录制的移动屏幕录像，确保与不同测试实践的兼容性。此外，GUIWatcher 在多个平台和 GUI 应用（包括 Android、iOS 和 TV）上具有高度适应性。只需进行微调（例如调整检测阈值），即可使其在不同平台上有效工作。目前，我们正与从业者密切合作，将 GUIWatcher 适配到其他平台上以 UI 为中心的测试中。  

GUIWatcher 成功识别了 GUI 卡顿的关键实例，其中大部分已在后续评估中得到开发者确认。这种能力在识别用户体验性能问题方面极具价值，而传统指标（如 CPU 或内存使用率）往往无法捕捉到这些问题。与传统的基于指标的工具不同，GUIWatcher 专注于可感知的卡顿类型（即卡顿、长加载和冻结帧），确保它能捕捉到用户在交互过程中实际注意到的问题。开发者指出，这种能力有助于他们解决传统工具可能忽略的性能问题，尤其是那些影响用户感知和满意度的问题。例如，GUIWatcher 已被证明能有效突出高交互事件（如点击或滚动）中出现的微小但影响显著的卡顿，若不加以解决，这些卡顿可能导致明显的干扰。这种以用户为中心的性能监控方法已被证明有助于团队根据实际影响确定修复优先级，使 GUIWatcher 成为增强移动应用响应性和流畅性的重要工具。  

VI. 相关工作  

在本节中，我们讨论与本文相关的工作。  

A. 移动性能的实证研究  

多项实证研究 [4, 31, 7] 调查并分类了移动应用中的性能问题。Liu 等人 [4] 将性能问题分为三大类：GUI 卡顿、内存膨胀和能量泄漏。值得注意的是，GUI 卡顿占性能问题的 75% 以上，  

[来源页 9]  
第 1 页  

应用：XXX  屏幕录像：XXX  用户操作：点击  测试用例：点击标题  
GUI 卡顿类型  开始时间 (ms)  结束时间 (ms)  持续时间 (ms)  严重程度  操作  
长加载帧  907  2157  1250  低  •••  

...  ...  

800  890  907  924  2157  2174  2191  

图 6：GUIWatcher 的示意界面。由于保密协议，我们无法展示 GUIWatcher 的实际界面。但为了更好地展示 GUIWatcher，我们创建了一个结果可能呈现方式的示意图。GUIWatcher 的报告显示检测到的 GUI 卡顿、其对应类型、开始和结束时间（以及帧）、持续时间和严重程度。
显著降低了应用的响应速度。Rua 等人 [31] 研究了语义代码变更如何影响能耗、运行时和内存消耗等性能指标，并发现这些指标与 Android Lint 设定的优先级之间存在不一致性。这些研究凸显了需要更先进的工具和技术来准确检测并解决移动应用中的性能问题，最终提升用户体验和应用可靠性。

B. 检测移动性能问题

许多研究利用源代码的静态分析来检测移动应用中的性能问题 [4, 5, 6, 7, 8, 9]。具体而言，一些研究 [4, 5, 9] 侧重于通过静态分析源代码，基于性能模式识别问题；而另一些研究 [6, 8] 则针对低效的图像显示问题。Android Lint [32]、FindBugs [33]、PMD [34] 等静态分析工具也被用于检测性能问题。然而，通过静态分析识别出的问题可能无法准确反映用户对应用无响应的体验。此外，静态分析工具严重依赖已知的性能模式，这降低了它们在实际场景中的有效性。

其他性能分析工具，如 Android 调试桥 (adb) [11] 和 Perfetto [12]，通过监控 CPU 和内存使用率等系统指标来检测性能问题。虽然这些指标能提供有关系统性能的宝贵信息，但它们并不总能反映用户界面 (UI) 的响应速度 [10]，因此难以识别用户可感知的问题，例如 GUI 卡顿。研究人员还开发了动态插桩工具，如 AppInsight [35]、PerfProbe [36] 和 AppSPIN [37]，用于收集系统性能指标和程序事件（例如用户输入、网络事件、UI 线程活动）以检测性能问题。这些工具仍然难以全面捕捉用户可感知的响应性。相比之下，我们的方法分析移动屏幕录像，这能直接洞察应用在最终用户视角下的行为，使其成为识别性能问题（尤其是与 UI 响应性相关的问题）的理想选择。

C. 移动测试中的计算机视觉

随着计算机视觉技术的发展，它们已被应用于提升移动应用测试的效率和准确性。一些研究利用这些技术，通过提高探索效率 [29]、记录和回放测试 [38, 28] 以及实现跨平台测试 [39, 40] 来支持测试工作。相比之下，我们的方法侧重于分析 GUI 测试的结果（即移动屏幕录像）以检测性能问题，从而扩展了移动测试的范围。

其他研究使用计算机视觉技术分析移动截图或屏幕录像，以检测移动应用 GUI 中的视觉问题。例如，一些研究 [41, 42, 43, 44] 侧重于通过检查是否符合设计规范或预期设计来识别 UI 设计问题。此外，其他研究关注与 GUI 相关的缺陷，例如 UI 显示问题 [45]、数据不一致缺陷 [46] 以及游戏应用 GUI 中的文本异常 [47]。相比之下，我们的工作专门应用计算机视觉技术分析移动屏幕录像，以检测影响用户体验的用户可感知的 GUI 卡顿。
VII. 结论

[10] J. Fu, Y. Wang, Y. Zhou, and X. Wang, “How resource utilization influences ui responsiveness of android software,” Information and Software Technology, vol. 141, p. 106728, 2022.

在本文中，我们提出了 GUIWatcher，一个旨在检测移动应用中 GUI 延迟的新型框架。GUIWatcher 通过直接从最终用户视角分析屏幕录制，识别用户可感知的性能问题，例如卡顿帧、长加载帧和冻结帧。与依赖系统级指标的传统性能分析工具不同，GUIWatcher 提供了一种以用户为中心的方法，更贴近真实世界的用户体验。通过与 A 公司的合作，我们成功将 GUIWatcher 集成到生产环境中，使其能够作为 CI 流水线的一部分持续监控 GUI 性能。评估结果表明 GUIWatcher 具有高精度和高召回率。我们还讨论了 GUIWatcher 如何通过提供每个延迟的类型、持续时间和上下文等详细信息，帮助开发者确定修复优先级。

我们希望这项工作能够激励从业者和研究人员在性能测试过程中采用更多以用户为中心的方法。

[11] A. Developer. Android debug bridge (adb). Accessed: Auguest 2024. [Online]. Available: https://developer.android.com/tools/adb
[12] Google. Perfetto - system profiling, app tracing and trace analysis. Accessed: Auguest 2024. [Online]. Available: https://perfetto.dev/
[13] Z. Wang, A. Bovik, H. Sheikh, and E. Simoncelli, “Image quality assessment: from error visibility to structural similarity,” IEEE Transactions on Image Processing, vol. 13, no. 4, pp. 600–612, 2004.
[14] R. B. Miller, “Response time in man-computer conversational transactions,” in Proceedings of the December 9-11, 1968, Fall Joint Computer Conference, Part I, ser. AFIPS ’68 (Fall, part I). New York, NY, USA: Association for Computing Machinery, 1968, p. 267–277.
[15] J. Nielsen, Usability Engineering. San Francisco, CA, USA: Morgan Kaufmann Publishers Inc., 1994.
[16] B. Fitzpatrick. (2010) Writing zippy android apps. Accessed: Auguest 2024. [Online]. Available: https://docs.huihoo.com/google/io/2010/android-writing-zippy-android-apps.pdf
[17] M. Willocx, J. Vossaert, and V. Naessens, “Comparing performance parameters of mobile app development strategies,” in Proceedings of the International Conference on Mobile Software Engineering and Systems, ser. MOBILESoft ’16. New York, NY, USA: Association for Computing Machinery, 2016, p. 38–47.
[18] Ultralytics. yolov. Accessed: Auguest 2024. [Online]. Available: https://docs.ultralytics.com/
[19] M. Hort, M. Kechagia, F. Sarro, and M. Harman, “A survey of performance optimization for mobile applications,” IEEE Transactions on Software Engineering, vol. 48, no. 8, pp. 2879–2904, 2022.
[20] Google. (2023) Ui/application exerciser monkey. [Online]. Available: https://developer.android.com/studio/test/other-testing-tools/monkey
[21] S. Overflow. What is the frame rate of screen record. Accessed: Auguest 2024. [Online]. Available: https://stackoverflow.com/questions/29546743/what-is-the-frame-rate-of-screen-record/44523688

VIII. 致谢

我们感谢 A 公司为我们的案例研究提供了企业系统的访问权限。本文中表达的研究结果和观点仅代表作者本人，不一定代表 A 公司及其子公司和关联公司的立场。我们的结果不构成对任何产品的认可。
[22] A. Developers. Frame rate. [Online]. Available: https://developer.android.com/media/optimize/performance/frame-rate  
[23] G. for Developers. Android performance patterns: Why 60fps? Accessed: August 2024. [Online]. Available: https://www.youtube.com/watch?v=CaMTIgxCSqU  
[24] Google. Ui jank detection. Accessed: June 2024. [Online]. Available: https://developer.android.com/studio/profile/jank-detection/  
[25] Android jank detection with frametimeline. Accessed: June 2024. [Online]. Available: https://perfetto.dev/docs/data-sources/frametimeline  
[26] web.dev. (2024) Why does speed matter? [Online]. Available: https://web.dev/learn/performance/why-speed-matters  
[27] D. Sillars, High Performance Android Apps: Improve Ratings with Speed, Optimizations, and Testing. O’Reilly Media, Inc., 2015.  
[28] S. Feng, C. Chen, and Z. Xing, “Video2action: Reducing human interactions in action annotation of app tutorial videos,” in Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology, ser. UIST ’23. New York, NY, USA: Association for Computing Machinery, 2023.  
[29] S. Feng, M. Xie, and C. Chen, “Efficiency matters: Speeding up automated testing with gui rendering inference,” in Proceedings of the 45th International Conference on Software Engineering, ser. ICSE ’23. IEEE Press, 2023, p. 906–918. [Online]. Available: https://doi.org/10.1109/ICSE48619.2023.00084  
[30] O. Russakovsky, J. Deng, H. Su, J. Krause, S. Satheesh, S. Ma, Z. Huang, A. Karpathy, A. Khosla, M. Bernstein, A. C. Berg, and L. Fei-Fei, “ImageNet Large Scale Visual Recognition Challenge,” International Journal of Computer Vision (IJCV), vol. 115, no. 3, pp. 211–252, 2015.  
[31] R. Rua and J. a. Saraiva, “A large-scale empirical study on mobile performance: energy, run-time and memory,” Empirical Softw. Engg., vol. 24, no. 6, pp. 3484–3513, dec 2019.  

参考文献  

[1] H. Khalid, E. Shihab, M. Nagappan, and A. E. Hassan, “What do mobile app users complain about?” IEEE Software, vol. 32, no. 3, pp. 70–77, 2015.  
[2] W. Luiz, F. Viegas, R. Alencar, F. Mourão, T. Salles, D. Carvalho, M. A. Gonçalves, and L. Rocha, “A feature-oriented sentiment rating for mobile app reviews,” in Proceedings of the 2018 World Wide Web Conference, ser. WWW ’18. Republic and Canton of Geneva, CHE: International World Wide Web Conferences Steering Committee, 2018, p. 1909–1918.  
[3] W. T. Nakamura, E. C. de Oliveira, E. H. de Oliveira, D. Redmiles, and T. Conte, “What factors affect the ux in mobile apps? a systematic mapping study on the analysis of app store reviews,” Journal of Systems and Software, vol. 193, p. 111462, 2022.  
[4] Y. Liu, C. Xu, and S.-C. Cheung, “Characterizing and detecting performance bugs for smartphone applications,” in Proceedings of the 36th International Conference on Software Engineering, ser. ICSE 2014. New York, NY, USA: Association for Computing Machinery, 2014, p. 1013–1024.  
[5] S. S. Afjehei, T.-H. P. Chen, and N. Tsantalis, “iperfdetector: Characterizing and detecting performance anti-patterns in ios applications,” Empirical Software Engineering, vol. 24, no. 6, pp. 3484–3513, dec 2019.  
[6] W. Li, Y. Jiang, C. Xu, Y. Liu, X. Ma, and J. Lü, “Characterizing and detecting inefficient image displaying issues in android apps,” in 2019 IEEE 26th International Conference on Software Analysis, Evolution and Reengineering (SANER), 2019, pp. 355–365.  
[7] T. Das, M. D. Penta, and I. Malavolta, “Characterizing the evolution
第 29 卷，第 1 期，2023 年 12 月。
  “Android 应用中静态可检测性能问题的实证研究”，《实证
  [32] A. Developers. 通过 lint 检查改进代码。访问时间：2024 年 8 月。
  软件工程》，第 25 卷，第 4 期，第 2748–2808 页，2020 年。
  [在线]. 网址：https://developer.android.com/studio/write/
 [8] W. Song, M. Han, and J. Huang, “Imgdroid：检测 Android 应用中的图片加载
  lint
  缺陷”，载于《第 43 届国际软件工程会议论文集》，ICSE ’21 系列。IEEE 出版社，2021 年，
  [33] FindBugs. 在 Java 程序中查找缺陷。访问时间：2024 年 8 月。
  第 823–834 页。
  [在线]. 网址：https://findbugs.sourceforge.net/
 [9] B. Cui, M. Wang, C. Zhang, J. Yan, J. Yan, and J. Zhang, “基于静态事件分析的
  [34] PMD. PMD——可扩展的跨语言静态代码分析器。访问时间：
  Java 基本线程误用检测”，载于《2023 年第 38 届 IEEE/ACM 国际自动化软件工程
  2024 年 8 月。 [在线]. 网址：https://pmd.github.io/
  会议 (ASE)》，2023 年，第 1049–1060 页。
  [35] L. Ravindranath, J. Padhye, S. Agarwal, R. Mahajan, I. Obermiller, and
  S. Shayandeh, “Appinsight：移动应用性能监控在
[35] “Wild,” in Proceedings of the 10th USENIX Conference on Operating Systems Design and Implementation, ser. OSDI’12. USA: USENIX Association, 2012, p. 107–120. “Don’t guidelines,” in Proceedings of the ACM/IEEE 42nd International Conference on Software Engineering, ser. ICSE ’20. New York, NY, USA: Association for Computing Machinery, 2020, p. 1286–1297.

[36] D. K. Hong, A. Nikravesh, Z. M. Mao, M. Ketkar, and M. Kishinevsky, “Perfprobe: A systematic, cross-layer performance diagnosis framework for mobile platforms,” in 2019 IEEE/ACM 6th International Conference on Mobile Software Engineering and Systems (MOBILESoft), 2019, pp. 50–61.

[37] Z. Lei, W. Zhao, Z. Ding, M. Xia, and Z. Qi, “Appspin: reconfiguration-based responsiveness testing and diagnosing for android apps,” Automated Software Engg., vol. 29, no. 2, Nov. 2022.

[38] C. Bernal-Cárdenas, N. Cooper, K. Moran, O. Chaparro, A. Marcus, and D. Poshyvanyk, “Translating video recordings of mobile app usages into replayable scenarios,” in Proceedings of the ACM/IEEE 42nd International Conference on Software Engineering, ser. ICSE ’20. New York, NY, USA: Association for Computing Machinery, 2020, p. 309–321.

[39] S. Yu, C. Fang, X. Li, Y. Ling, Z. Chen, and Z. Su, “Effective, platform-independent gui testing via image embedding and reinforcement learning,” ACM Trans. Softw. Eng. Methodol., jun 2024, just Accepted.

[40] S. Yu, C. Fang, Y. Yun, and Y. Feng, “Layout and image recognition driving cross-platform automated mobile testing,” in Proceedings of the 43rd International Conference on Software Engineering, ser. ICSE ’21. IEEE Press, 2021, p. 1561–1571.

[41] K. Moran, B. Li, C. Bernal-Cárdenas, D. Jelf, and D. Poshyvanyk, “Automated reporting of gui design violations for mobile apps,” in Proceedings of the 40th International Conference on Software Engineering, ser. ICSE ’18. New York, NY, USA: Association for Computing Machinery, 2018, p. 236–247.

[42] B. Yang, Z. Xing, X. Xia, C. Chen, D. Ye, and S. Li, “Don’t do that! hunting down visual design smells in complex uis against design guidelines,” in Proceedings of the 43rd International Conference on Software Engineering, ser. ICSE ’21. IEEE Press, 2021, p. 761–772.

[43] A. Krishna Vajjala, S. M. H. Mansur, J. Jose, and K. Moran, “Motorease: Automated detection of motor impairment accessibility issues in mobile app uis,” in Proceedings of the IEEE/ACM 46th International Conference on Software Engineering, ser. ICSE ’24. New York, NY, USA: Association for Computing Machinery, 2024.

[44] Z. Liu, C. Chen, J. Wang, Y. Huang, J. Hu, and Q. Wang, “Owl eyes: spotting ui display issues via visual understanding,” in Proceedings of the 35th IEEE/ACM International Conference on Automated Software Engineering, ser. ASE ’20. New York, NY, USA: Association for Computing Machinery, 2021, p. 398–409.

[45] Y. Hu, H. Jin, X. Wang, J. Gu, S. Guo, C. Chen, X. Wang, and Y. Zhou, “Autoconsis: Automatic gui-driven data inconsistency detection of mobile apps,” in Proceedings of the 46th International Conference on Software Engineering: Software Engineering in Practice, ser. ICSE-SEIP ’24. New York, NY, USA: Association for Computing Machinery, 2024, p. 137–146.

[46] X. Liang, J. Qi, Y. Gao, C. Peng, and P. Yang, “Ag3: Automated game gui text glitch detection based on computer vision,” in Proceedings of the 31st ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering, ser. ESEC/FSE 2023. New York, NY, USA: Association for Computing Machinery, 2023, p. 1641–1652.
[42] D. Zhao, Z. Xing, C. Chen, X. Xu, L. Zhu, G. Li, and J. Wang, “Seenomaly: 基于视觉的 GUI 动画效果与设计稿的 lint 检测”，载于《Proceedings of the 45th International Conference on Software Engineering》（ICSE 2023），2023 年，第 1879–1890 页。
