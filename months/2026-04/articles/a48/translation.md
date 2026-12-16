> 原作见[原文](https://arxiv.org/abs/2604.10661v1)。arXiv 页面只标注非独占分发许可，未标 CC 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07-01 的补译回填（deepseek-chat 生成），非 2026-04 原始归档；03-精读 为 2026-04 原件。

[第1页]

DynamicsLLM：一种基于动态分析的工具，利用大语言模型生成智能执行轨迹以检测Android行为代码异味

Houcine Abdelkader CHERIEF  Florent AVELLANEDA  Naouel MOHA
蒙特利尔高等技术学院  魁北克大学蒙特利尔分校  蒙特利尔高等技术学院
加拿大魁北克省蒙特利尔市  加拿大魁北克省蒙特利尔市  加拿大魁北克省蒙特利尔市

摘要                                                                  ACM引用格式：
移动应用已成为我们日常生活中不可或缺的一部分，这使得代码质量成为开发人员关注的关键问题。行为代码异味  Houcine Abdelkader CHERIEF, Florent AVELLANEDA, and Naouel MOHA. 2026. DynamicsLLM: a Dynamic Analysis-based Tool for Generating Intelligent Execution Traces Using LLMs to Detect Android Behavioural Code Smells.
arXiv:2604.10661v1 [cs.SE] 2026年4月12日

利用LLM生成智能执行轨迹以检测Android行为代码异味

源代码中存在的某些特征会导致执行过程中出现不当行为，这些特征被称为行为代码异味。它们会对软件在性能、能耗和内存方面的质量产生负面影响。本文发表于2026年IEEE/ACM第三届人工智能基础模型与软件工程国际会议（FORGE '26），会议于2026年4月12日至13日在巴西里约热内卢举行。ACM，纽约，美国，11页。https://doi.org/10.1145/3793655.3793720

Dynamics是目前最先进的基于工具的方法，在检测Android行为代码异味方面非常有效。虽然它优于静态分析工具，但其假阴性率较高，导致多个代码异味实例未被检测到。大语言模型（LLMs）在众多研究领域取得了显著进展，并为生成智能执行轨迹（尤其是用于检测Android移动应用中的行为代码异味）提供了巨大潜力。所谓智能执行轨迹，是指通过特定操作生成的一系列事件，这些事件能够触发对给定行为的识别。

本文提出以下三项主要贡献：（1）DynamicsLLM，一种对Dynamics方法的增强实现，利用LLM智能生成执行轨迹。（2）一种新颖的混合方法，旨在提高对活动数量较少的应用中代码异味相关事件的覆盖率。（3）在来自F-DROID的333个移动应用上对DynamicsLLM进行全面验证，包括与Dynamics工具的比较。我们的结果表明，在有限的操作次数下，配置为100% LLM覆盖率的DynamicsLLM所覆盖的代码异味相关事件数量是Dynamics的三倍。对于包含少量活动的应用，混合方法将LLM覆盖率提高了25.9%。此外，Dynamics无法触发的代码异味相关事件中，有12.7%被我们的工具成功触发。

1 引言

移动应用已成为我们日常生活中不可或缺的一部分，每年从苹果应用商店[7]和谷歌Play商店[8]等平台的下载量达数十亿次。确保代码质量对于保证应用的高效、安全和可维护性至关重要。代码异味是由于糟糕的实现或设计选择而导致的不良软件设计和实现实践[14]。它们不一定是错误，但会拖慢开发进度、增加出错风险并使代码更难维护。因此，检测软件系统中的代码异味是降低技术债务的重要优先事项[34]。除了常见的面向对象代码异味[33]之外，移动应用由于内存、性能和能耗等资源限制和约束，也有其自身的异味。其中一些是行为代码异味，即源代码中导致执行过程中出现不当行为的特征。“行为”一词特指执行行为，即在执行过程中可观察到的代码事件或操作的发生或序列[33]。

为了解决这个问题，存在许多基于静态分析技术（如ADoctor [32]和Paprika [19]）的工具来检测移动应用中的行为代码异味。这些工具在不执行被测应用（AUT）的情况下对其进行分析以检测代码异味，并且许多工具...
CCS 概念：所报告的实例并非真正的代码异味 [33]。  
还存在一种名为 Dynamics 的基于工具的动态方法。它会对被测应用进行插桩，以收集运行时执行轨迹，进而用于检测行为代码异味 [34]。由于移动应用的复杂性和动态特性，该方法比静态分析更有效，平均精确率达到 92.8%。然而，平均召回率仅为 53.4%。Dynamics 方法的有效性取决于所生成事件序列的质量。大多数动态分析方法采用随机事件生成策略，导致假阴性率较高 [16] 且测试覆盖率较低 [26]，并且无法快速定位原生代码 [6]。  

自动化的 GUI（图形用户界面）测试工具，例如 MonkeyRunner [11] 和 Droidbot [23]，被广泛用于避免耗时费力的人工测试。这些工具……  

[来源页 2]  
FORGE '26，2026 年 4 月 12–13 日，巴西里约热内卢  
Houcine Abdelkader CHERIEF、Florent AVELLANEDA 和 Naouel MOHA
工具会探索应用并执行各种操作（如滚动和点击）以获取执行轨迹。然而，近期发表的一项研究[1]指出，即便是最先进的技术，在真实应用上的覆盖率也仅能达到约30%。这些工具面临若干挑战，包括难以生成语义上有意义的输入（例如在注册表单中正确格式化密码），以及难以按正确顺序执行GUI操作（例如按所需顺序执行操作以绕过当前活动）。

预训练大语言模型（LLM）近期作为自然语言处理和人工智能领域的突破性技术出现，在各类任务中展现出卓越性能[39]。众多研究工作[26, 40, 44]聚焦于改进软件测试任务，特别是在生成执行轨迹方面，而LLM是其中最有前景的方法之一。使用LLM测试移动应用的方法被呈现为一个问答任务：智能体向LLM提示下一步操作，LLM则响应完成任务所需的信息。该方法旨在创建智能执行轨迹——即通过特定操作生成的事件序列，用于触发对特定行为的识别。这些轨迹有助于基于动态分析的工具通过减少假阴性来更好地检测行为代码异味。然而，这些基于LLM的轨迹生成器尚未得到实际应用。

因此，在本研究中，我们通过使用基于LLM的轨迹生成器生成智能轨迹来提升动态分析方法检测Android行为代码异味的效果，从而填补这一研究空白。我们提出以下贡献：

• 首先，我们提出一个全自动工具，名为DynamicsLLM，它使用可自由访问的开源LLM来

2 背景

在本节中，我们定义行为代码异味。然后，介绍我们工具实现中使用的DroidAgent工具。

2.1 行为代码异味

据我们所知，文献中仅由Prestat等人[33]识别出七种行为代码异味。我们给出[19, 34]中提供的定义，以及相应的不当行为。

持久WakeLock（DW）：WakeLock是一种允许应用保持设备唤醒以完成任务的机制。
不当行为：调用acquire方法后未跟随调用release方法。这会导致能量泄漏。

Init OnDraw（IOD）：onDraw例程负责更新Android应用的GUI。每次GUI刷新时（每秒最多60次），这些例程都会被调用。
不当行为：在onDraw中执行的任何额外计算工作或过多内存使用，都会因高频率调用而被放大。

重进程（HP）：这可分为三种代码异味：（1）重AsyncTask（HAS），即使用AsyncTask执行短时后台操作；（2）重服务启动（HSS），即使用Android服务执行重操作；（3）重广播接收器（HBR），即使用广播接收器管理与系统或其他应用的通信。
不当行为：使用AsyncTask、服务或广播接收器需要调用多个方法来启动和
生成智能执行轨迹，以更高效、更准确地检测行为代码异味。其中一些方法在主 UI 线程上执行，不应耗时或阻塞，否则可能导致系统杀死应用。

无低内存处理器（NLMR）：onLowMemory 方法负责减少正在运行的活动（Activity）的内存使用量。
不当行为：如果该方法未实现，或执行时未能释放内存，Android 系统可能会自动杀死该活动的进程以释放内存，从而可能导致程序意外终止。

HashMap 使用（HMU）：Android 框架提供了 ArrayMap 和 SimpleArrayMap 作为 HashMap 的内存高效替代方案。对于包含数百条条目的映射，这些替代方案触发的垃圾回收更少，且性能没有显著差异。
不当行为：对少量对象集合使用了 HashMap，或者对大型集合使用了 ArrayMap 和 SimpleArrayMap。

2.2 DroidAgent 工具

DroidAgent 是一个基于 LLM 的轨迹生成器，采用基于智能体的架构设计，由四个主要的 LLM 智能体组成，每个智能体执行特定任务：规划器（Planner）、执行器（Actor）、观察器（Observer）和反射器（Reflector）。执行器和观察器形成一个“内部”循环，共同完成由规划器规划、并由反射器后续反思的任务，如图 1 所示。我们描述该过程如下：


![图 1](articles/a48/images/a48-001.png)


[来源页 3]
DynamicsLLM：一种基于动态分析的工具，利用 LLM 生成智能执行轨迹以检测 Android 行为代码异味
FORGE '26，代码，2026 年 4 月 12–13 日，巴西里约热内卢
观察结果、当前 GUI 状态以及任务目标，并生成简洁的摘要，其中包含一个二元成功/失败标签。Reflector 的目的是生成反思，为未来的任务规划提供信息，并提高实现整体目标的有效性。这一反思过程有助于保留任务执行中的有用知识，防止系统遗忘重要见解，并降低其他 LLM 代理偏离其预期目的或生成无关输出的风险。

图 1: DroidAgent 流程

(1) 规划：DroidAgent 持续规划要完成的高级任务。这些任务对应于测试应用时语义上有意义的步骤，并与目标应用的一致功能对齐。Planner 代理生成可行且多样化的任务，同时通过以下元素避免重复不可能、不相关或已完成的任务：

• 高级任务历史：这是最近 20 个任务和 5 条最相关任务知识的文本摘要。此历史信息由 Reflector 代理存储在长期记忆中。
• 总活动与已访问活动：已覆盖和未覆盖的活动列表，以及每个活动的访问次数，这有助于衡量探索进度，并提供所有活动的详细信息，包括其当前状态。
• 初始知识：DroidAgent 使用初始知识进行初始化，例如用户虚拟配置文件 Persona 的信息。

(2) 执行：DroidAgent 选择一个任务，并向 Actor 代理（LLM）提供一个包含控件属性（如名称、文本、访问次数、可点击、可编辑等）的提示。然后要求 Actor 代理选择一个控件并确定适当的操作（例如，点击）。如果所选操作需要一个或多个参数，例如为编辑操作填写文本，则会提示 Actor LLM 提供必要的参数，并使用与当前操作相关的先前提示和响应历史。如果发生错误（例如，选择了与控件不兼容的选项），则反思完成，过程从步骤 1 重新开始，直到执行超时。

使用的主要提示工程策略包括：

• 任务分解：Planner 代理将复杂任务分解为更小的子任务，这有助于为 LLM 创建更精确的提示。
• 思维链推理：DroidAgent 使用逐步方法推理任务。
• 自我反思：Reflector 代理根据先前的经验改进未来的决策。
• 工具利用：Actor 代理利用 GUI 操作，并使用此技术提供必要的参数。
• 内存管理：DroidAgent 在执行期间使用短期和长期内存系统，以延续并建立在先前的知识之上。
• 温度参数：它决定了模型输出中的随机性水平。较高的温度会导致更多样化和不同的响应。将温度设置为 0.6 可取得平衡，从而产生更符合事实且更可靠的输出 [31]。

3 相关工作

多项研究专注于检测移动应用中的代码异味。同样，许多研究针对各种目的处理了移动应用的动态分析。其他研究则集中在生成移动应用中的执行轨迹。然而，
或提供错误参数（例如电子邮件或年龄的类型不匹配），则会发送新的提示。该提示包含当前任务的提示-响应历史记录以及错误信息。每三次迭代后，执行者（Actor）会根据任务提示和响应的历史记录以及观察结果提供反馈。这种反馈有助于防止不良行为（例如退出应用）或重复相同操作，引导执行者确定完成当前任务的下一步操作。

（3）观察：每次执行操作后，DroidAgent 会更新其对屏幕的感知，并向观察者（Observer）发送提示，以比较前后图形用户界面（GUI）状态。该信息为执行者智能体提供关于所选操作有效性的反馈。然后，DroidAgent 继续执行下一步操作，随后再次进行观察。此循环持续进行，直到当前任务完成，或执行者调用“结束任务”功能。

（4）任务反思：当一轮任务执行结束后——无论是执行者触发“结束任务”功能，还是达到最大操作次数限制——反思者（Reflector）会被激活。它会回顾任务执行历史，包括自我批评。

在仅有一项研究中，基于 Dynamics [34] 工具的方法专门针对使用动态分析和执行轨迹生成器检测移动应用中的代码异味进行了探讨。

3.1 移动应用中的代码异味检测

移动应用中代码异味的检测已在文献中得到广泛讨论。Reimann 等人 [35] 提出了一个包含 30 种 Android 质量异味的目录，这些异味源自已记录的做法和开发者经验。这些异味影响实现、用户界面和数据库使用等多个方面，对效率、用户体验和安全性产生负面影响。Ghafari 等人 [15] 识别出 28 种表明潜在漏洞的安全异味，并开发了一种静态分析工具用于检测。这些异味的检测基于某些属性或方法调用的存在，而非不适当的代码行为。Android 社区持续识别新的异味类型以提升应用质量 [42]，例如 Prestat 等人 [33] 发现的 7 种 Android 特定行为代码异味。许多方法利用不同分析技术捕获多种特征，以检测 Android 应用中的代码异味 [42]。大多数用于检测 Android 特定行为代码异味的研究都是基于静态分析的扩展方法。

[来源页 4]
FORGE '26，2026年4月12–13日，巴西里约热内卢  Houcine Abdelkader CHERIEF, Florent AVELLANEDA, 和 Naouel MOHA
ADoctor [32] 和 Paprika [19] 这两种工具都使用术语搜索，并利用 LLM 的复杂能力来生成语义丰富的、与 AUT 上下文感知的交互。Kotlin 特定的代码异味 [29] 也已被探索，但现有工具仅限于检测三种类型的代码异味。机器学习方法，例如用于检测唤醒锁代码异味 [20]（一种特定类型的行为代码异味）的方法，已显示出潜力，但需要大型、平衡的数据集。此外，多层感知器 (MLP) [21] 模型已被应用于检测唤醒锁异味，尽管它们并未解决移动应用中的其他资源泄漏问题。

混合方法 [2, 27, 37] 通过处理其他方法可能忽略的特定方面来检测代码异味。这些方法集成了静态和动态分析以改进检测过程。然而，虽然像基于随机测试的方法可以快速生成输入且效率高，但它们通常无法探索所有可能的执行路径，可能会遗漏仅在特定条件下执行的恶意代码。为了克服这一点，Yunmar 等人 [45] 建议使用上下文输入生成，该方法根据应用的上下文定制输入，从而提高触发和识别恶意行为的可能性。这特别符合我们方法的意图。

### 3.2 移动应用中使用的动态分析

动态分析被用于解决移动应用问题的各种目的。例如，PredRacer [16] 利用动态分析来检测潜在的数据竞争。这种方法有助于扩大搜索范围并减少假阴性，同时通过纳入 Android 并发模型特有的 happens-before 关系来最小化误报。动态分析也广泛用于安全领域；例如，JNFuzz-Droid [6] 应用了动态分析。此外，DroidAgent [44] 尤其代表了一次飞跃，它能够在应用环境中自主设定和追求任务目标。它在应用中导航更多活动并执行有意义的特定任务的能力，凸显了其作为 GUI 测试中强大工具的潜力。然而，此类高级智能体的成本效益（如 DroidAgent 相关的运营成本所示）仍然是业界广泛采用的关键因素。在我们的工作中，我们开发了一个使用免费可访问的开源 LLM 的 DroidAgent 工具版本。

### 3.4 通过动态分析检测代码异味

Dynamics [34] 是唯一一种使用动态分析检测 Android 特定行为代码异味的基于工具的方法。然而，由于使用基于随机的执行轨迹生成工具（如 MonkeyRunner）导致覆盖率低，该工具存在高假阴性率的问题。我们的工具也基于 Dynamics 方法，为了解决这一挑战，我们使用了一个基于 LLM 的轨迹生成器来生成智能执行轨迹。

人们对检测代码异味和对移动应用进行动态分析有着浓厚的兴趣，这突显了社区对这些主题的关注。然而，在通过动态分析检测移动应用中的行为代码异味方面，研究存在显著空白，并且缺乏专门用于此目的的工具和方法。这一空白凸显了我们论文在推进该领域技术现状方面的相关性。

### 3.5 使用大型语言模型检测代码异味
动态分析用于模糊测试和污点分析，通过观察应用在运行时的行为来识别 Android 原生代码中的漏洞。

**模型**

此外，DaPANDA [25] 引入了一种混合方法，用于自动检测 Android 应用中的激进推送通知。通过使用引导式测试方法并插桩 Android 框架，DaPANDA 能够有效识别激进通知。

近期研究探索了将 LLM 应用于检测和纠正代码异味。为此，多种 LLM 被利用，包括专有模型（如 GPT-4 系列 [28] 和 Gemini [3]）以及开源替代方案（如 LLaMa [28] 和 DeepSeek [36]）。iSmell 框架 [41] 采用混合专家方法，集成了多种代码异味检测工具以提供全面分析，并利用专家工具集的结果对 LLM 进行微调，以促进有效的重构。然而，现有方法主要依赖静态分析，这不足以识别行为代码异味，并且需要访问源代码。我们的工作与众不同之处在于，在动态分析中采用开源 LLM 来生成智能执行轨迹，从而解决了这些局限性，并在无需访问源代码的情况下增强了检测过程。

CodaMosa [22] 通过在覆盖率停滞时调用 LLM 来增强基于搜索的测试，使用 LLM 生成的测试种子作为指导。这有助于实现比纯 LLM 方法更高的覆盖率。CodaMosa 根据搜索过程中的覆盖率平台期触发 LLM 调用，而我们的混合方法则基于受阻探索的运行时触发器，在快速随机动作和语义 LLM 引导执行之间切换。

### 4 DynamicsLLM 工具

DynamicsLLM 工具是 Dynamics 方法的具体实现，该方法通过集成 LLM 来泛化 Dynamics 工具。

[来源页 5]
DynamicsLLM：一种基于动态分析的工具，用于使用 LLM 生成智能执行轨迹以检测 Android 行为代码异味
FORGE '26，2026 年 4 月 12–13 日，巴西里约热内卢

**图 2：Dynamics 方法与 DynamicsLLM 工具的不同步骤。** 方框代表步骤，箭头连接每个步骤的输入和输出，由虚线框描述。与 Dynamics 工具相比，绿色虚线框突出显示了新增或修改的元素。
利用LLM智能生成执行轨迹。  
描述：在此步骤中，目标是通过添加日志指令来插桩移动应用的APK，这些指令根据代码异味所属类别而有所不同。  
Dynamics方法及DynamicsLLM工具的不同步骤如图2所示。规范步骤和检测步骤未作修改；仅处理步骤和执行步骤有所不同。  
下面我们介绍DynamicsLLM工具的每一步，详细说明其输入、输出、描述、处理过程及执行示例。


![图 2](articles/a48/images/a48-002.png)


4.1 步骤1. 规范  
输入：文献中发现的移动代码异味的文本描述。  
输出：与代码异味相关的事件，以及每个代码异味对应的线性时序逻辑（LTL）属性，当该属性满足时，表明存在该代码异味。  
描述：从代码异味的描述中提取相关事件，并用于定义关联属性。每个事件由特定的源代码特征（如方法调用或代码结构）表征，并与时间戳或内存指标等值相关联。  
实现：此步骤无具体实现。规范（包括事件和属性的定义）由Prestat等人[34]手动指定。  
运行示例：HMU事件由对HashMap、SimpleArrayMap和ArrayMap类中影响结构大小的方法调用触发：new、put、putAll、remove、clear。每个事件关联的值包括结构类型、所属类、实际大小和ID。

4.2 步骤2. 处理  
输入：应用的APK文件以及与代码异味相关的事件。  
输出：带有日志指令的插桩后APK，以及一个包含所有可能引发代码异味的特定事件的文件。  
描述：在此步骤中，目标是通过添加日志指令来插桩移动应用的APK，这些指令根据代码异味所属类别而有所不同。具体而言，这涉及识别APK中的相关事件，并为每个事件插入创建特定日志条目的指令。因此，当插桩后的应用运行时，将生成由一系列日志条目组成的轨迹。在我们的上下文中，日志条目表示为元组（位置，ID，事件，值），其中：  
• 位置是事件发生的包名、类名和方法名；  
• ID是一个顺序标识符，用于区分同一类同一方法中同一事件的多次出现；  
• 事件是与代码异味事件关联的关键词；  
• 值包含用于代码异味检测的LTL属性所需的值，如大小或时间。  
与Dynamics不同，DynamicsLLM会生成另一个文件，其中包含所有代码异味相关事件的信息，结构化为元组（类，方法，行号，事件）。  
实现：此步骤涉及执行静态分析以插桩代码。为此，我们在Dynamics实现模块中添加了一组代码，用于在插桩完成后将事件保存到文件中。  
DynamicsLLM工具使用Soot[38]处理每个类、方法以及这些方法中的指令表示，将其转换为Jimple[38]（Java源代码的简化版本）。然后分析指令，以确定是否存在任何事件。如果发现事件，则在APK中该事件之后立即插入生成日志条目的指令。最后，生成的APK必须进行签名，以确保其能在下一步中执行，我们使用Apksigner[10]完成签名。
FORGE ’26，2026年4月12–13日，巴西里约热内卢  Houcine Abdelkader CHERIEF、Florent AVELLANEDA 和 Naouel MOHA

```java
HashMap<String, TimePeriod> CACHE = new HashMap<String, TimePeriod>();
CACHE.put(string, value = new TimePeriod(begin, end));
```

图3：Java 指令示例


![图 3](articles/a48/images/a48-003.png)


```
package.TimePeriodPreference$TimePeriod.java$fromString:0:hmuadd:206399898:1:HashMap
```

图4：与 Java 指令关联的日志输出
DynamicsLLM 和 Dynamics 分析的是字节码，而非源代码，它们作为基于任务的智能体，在执行过程中根据分配的任务规划步骤，这有其优缺点。从积极的方面来看，我们不需要访问源代码或进行任何编译步骤。然而，将字节码翻译成 Java 或其他中间语言颇具挑战性，因为会丢失大量信息，例如原始行号。这是因为局部变量的类型和名称难以恢复，并且 GOTO 语句取代了控制结构（如循环和条件语句）。


![图 4](articles/a48/images/a48-004.png)


运行示例：图 3 展示了对 HMU 方法的调用，该方法向 HashMap 结构中添加了一个元素。这是针对 HMU 代码异味的一个“添加”事件。在这种情况下，被插桩的应用将输出如图 4 所示的日志条目。该条目显示了方法名称 `fromString`、发生此调用的类名称 `TimePeriodPreference` 和包名称 `package`。它还通过 id 0 表明这是该方法中此类型的第一个事件。最后，它指示这是一个“添加”事件（通过 `hmuadd` 关键字），并且该操作作用于 id 为 206399898 的结构上，同时元素大小为 1，类型为 HashMap。

4.3 步骤 3：执行：
输入：被插桩的 APK、代码异味相关事件文件以及基于 LLM 的输入生成器。
输出：在使用基于 LLM 的跟踪生成器运行被插桩的应用后，获得执行跟踪。
描述：此步骤涉及在真实或虚拟设备上，使用具有不同配置（如 APK 文件、事件文件、允许执行时间、设备序列号、输出目录）的基于 LLM 的智能体来执行被插桩的应用，以生成执行跟踪。该智能体是一个通过为应用生成输入（例如点击特定按钮、在字段中输入文本或向后导航）来模拟用户交互的程序。此步骤对于 DynamicsLLM 工具至关重要，因为生成的跟踪将有助于检测。

DynamicsLLM 和 Dynamics 分析的是字节码，而非源代码，它们作为基于任务的智能体，在执行过程中根据分配的任务规划步骤，这有其优缺点。从积极的方面来看，我们不需要访问源代码或进行任何编译步骤。然而，将字节码翻译成 Java 或其他中间语言颇具挑战性，因为会丢失大量信息，例如原始行号。这是因为局部变量的类型和名称难以恢复，并且 GOTO 语句取代了控制结构（如循环和条件语句）。

对 DroidAgent 的主要修改概述如下，更新后的提示示例包含在复制包 [5] 中。

*   **使用开源 LLM：** 我们所有的 LLM 角色均由可自由访问的开源语言模型驱动。我们更新了 DroidAgent 中的模型模块，以将提示发送到通过 Ollama [30] 在本地或服务器上运行的 LLM，从而消除了原始版本中对 GPT 模型的限制。
*   **重新定义最终目标：** 对于 Planner 智能体，新的目标已从默认的“[PERSONA] 的最终目标是访问尽可能多的页面并尝试其核心功能”修改为“[PERSONA] 的最终目标是尽可能多地触发代码异味相关事件”。
*   **扩展初始知识：** 我们通过包含一个潜在代码异味列表来扩展 Planner 智能体的初始知识，该列表来自插桩过程，格式如下：“(代码异味类型, 类, 方法): [...]”。此列表也用于观察步骤，以了解已触发的事件。
*   **观察提示：** 在每个观察步骤中，发送给 Observer 的提示既包括可见的活动变化，也包括已触发代码异味事件的详细信息。具体来说，它会报告：(i) 自上次观察以来代码异味相关事件的数量，(ii) 已触发事件的累计数量，以及 (iii) 应用中存在的代码异味事件总数。
代码异味。每次执行到达一条日志指令时，就会产生一条对应的日志条目。因此，执行轨迹由所有这些日志条目组成，反映了与检测到的代码异味相关的事件。关键挑战在于在运行时实现被插桩代码的全面覆盖，尽可能多地捕获事件，以最大化检测代码异味的潜力。

实现：我们最终选择了 DroidAgent，因为它具有基于 LLM 的先进能力。基于 LLM 的工具提供了更强的智能性，需要最少的训练，并且能够理解应用上下文，从而可以动态规划动作序列以实现其目标。我们决定不使用 GPTDroid，因为其代码未公开 [44]，且它仅作为行动者代理运行。相比之下，DroidAgent 作为

[来源页 7]
DynamicsLLM：一种基于动态分析的工具，利用 LLM 生成智能执行轨迹以检测 Android 行为代码异味
  FORGE ’26，2026 年 4 月 12–13 日，巴西里约热内卢

我们的解决方案是完全自动化的，我们使用 DynamicsLLM 工具在 Google Android 模拟器 [12] 上生成将用于检测的轨迹。我们使用 ADB [4] 命令行工具安装 APK，使用 UIAutomator2 [18] 提取视图层次结构，并使用 logcat [13] 命令行工具在执行期间检索设备的日志，其中包含生成的执行轨迹。我们过滤这些日志，只选择与我们的日志格式匹配的日志。因此，不会对生成的序列进行过滤。

运行示例：图 5 展示了在执行旨在检测 HMU 代码异味期间生成的轨迹片段。该片段源自步骤 2 中提供的运行示例。轨迹显示了一次实现和四次将标识 206399898 添加到 HashMap 的实例。它表明尝试的最大大小为 4，并且在执行过程中，
对于小型集合使用了 HashMap，这构成了一种 HMU 代码坏味。


![图 5](articles/a48/images/a48-005.png)


• **研究问题 1 (RQ 1)**：由 DynamicsLLM 生成的智能轨迹能否检测到行为型代码坏味？  
该问题旨在评估 DynamicsLLM 在检测行为型代码坏味方面的有效性，具体指标为精确率和召回率。

• **研究问题 2 (RQ 2)**：与现有最先进工具相比，DynamicsLLM 能否覆盖更多与代码坏味相关的事件？  
该问题旨在考察 DynamicsLLM 在触发代码坏味相关事件方面的覆盖范围。

• **研究问题 3 (RQ 3)**：LLM 对整体有效性的贡献是什么？  
该研究问题旨在回答是否仍值得使用 Dynamics，以及在何种条件或场景下 DynamicsLLM 能提供显著优势。

### 5.2 实验设置

为回答上述研究问题，我们执行了以下配置：
*   **Dynamics**：使用 MonkeyRunner 执行 1 小时。
*   **DynamicsLLM (100% LLM)**：完全由 LLM 执行，最多执行 100 个动作，超时时间为 3 小时。
*   **DynamicsLLM (混合模式)**：执行 1 小时。

我们将第一种配置记为 MonkeyRunner，第二种记为 100% LLM，第三种记为 Hybrid。

数据集是真实世界开源 F-Droid 数据集 [9] 的一个子集。无法使用所选 Android SDK 版本和 MonkeyRunner 构建或执行的应用程序已被排除，最终得到 333 个应用程序。其中，136 个应用程序由 Prestat 等人 [34] 手动标注用于验证，这些样本构成了一个分层样本，在 95% 置信水平、10% 误差范围内具有统计显著性 [33]。

收集的指标如下：
*   **精确率**：在所有检测到的阳性结果（即检测到的代码坏味）中，真正例所占的比例，计算公式为：

### 4.4 步骤 4：检测

与 Dynamics 工具一样，DynamicsLLM 将从应用的完整执行轨迹中检测代码坏味。

**输入**：一组执行轨迹以及与代码坏味相关的 LTL 属性。  
**输出**：执行期间检测到的代码坏味，按类型分组到文件中。  
**描述**：此步骤涉及使用运行时监控分析执行轨迹，通过检查事件序列并验证代码坏味属性来识别代码坏味。验证时仅应使用与该特定实例或方法调用相关的事件，确保不会使用来自不同对象或调用的事件来检查属性。  
**实现**：对于此步骤，我们使用了一个 Java 模块，该模块利用 SOOT 框架在我们的工具中执行运行时监控。或者，我们也可以使用集成到 Dynamics 工具 [17] 中的 BeepBeep 3。在这两种情况下，我们都为每种代码坏味指定一个分支来验证相应的属性。处理完整个轨迹后，我们识别出检测到的代码坏味。每个代码坏味将作为一个元组添加到同类型事件的文件中，该元组包含所有必要信息；其结构因代码坏味类型而异。  
**运行示例**：对于图 5 中检测到的代码坏味，会在 HMU 事件文件中添加一行，如图 6 所示。条目包括 APK 名称、包名、包含该类的文件以及方法（在此例中为构造函数 clinit）。包含的详细信息取决于代码坏味类型。例如，对于 HashMap，还包括另外两项信息：结构类型（HashMap、ArrayMap 或 SimpleArrayMap），以及执行期间尝试的最大大小（此处为 4）。
4.5 混合方法


![图 6](articles/a48/images/a48-006.png)


本文在执行步骤中提出了一种创新方法，将 LLM 方法与随机方法相结合。我们不依赖传统的基于时间的方法，而是利用 MonkeyRunner 来探索移动应用。当 DynamicsLLM 检测到 MonkeyRunner 被“阻塞”（即在过去 5 分钟内无法识别新的代码异味相关事件）时，我们切换到 DroidAgent 执行 5 步操作以“解除阻塞”MonkeyRunner。随后我们重新使用 MonkeyRunner，直到它再次被“阻塞”。LLM 代理（DroidAgent）能产生高质量的动作，但运行速度较慢；而随机代理（MonkeyRunner）速度非常快，但缺乏智能。该方法充分利用了两种技术的优势，以最大化覆盖率。

5 评估

在本节中，我们将对利用 LLM 的 DynamicsLLM 与最新的最先进 Dynamics 工具进行全面分析。

5.1 研究问题

我们针对以下三个研究问题展开探讨：

- 召回率：真正例（TP）占真正例与假负例（FN）之和的比例，计算公式为 |TP| / |TP ∪ FN|。
- 代码异味相关事件覆盖数：在轨迹生成过程中，代码中被检测到的插桩行数，每行仅计数一次。

5.3 实验环境

所有实验均在 64 位 Ubuntu 22.04 机器上使用 Google Android Emulator [12]（API 35）以及 Android SDK 命令行工具 16.0 [13] 进行。我们选择此版本是因为观察到，由于与 Droidbot 包版本不兼容，DroidAgent 在先前版本中无法填写文本字段。实验设置连接到 Ollama RESTful API 服务器 [30]，该服务器管理在 GPU 服务器上运行的模型，以提供 LLM 服务。我们基于对 15 个代表性 Android 应用的初步分析，选择了 mistral-small3.1 24b 模型。结果如图 7 所示，展示了增强版 DroidAgent 触发的代码异味相关事件数量随执行动作数量的变化情况。值得注意的是，GPT-4o 达到了最佳性能。


![图 7](articles/a48/images/a48-007.png)


[来源页 8]
FORGE '26，2026 年 4 月 12–13 日，巴西里约热内卢 Houcine Abdelkader CHERIEF、Florent AVELLANEDA 和 Naouel MOHA

package.TimePeriodPreference.java$<clinit>:0:hmuimpl:206399898:0:HashMap
package.TimePeriodPreference.java$fromString:0:hmuadd:206399898:1:HashMap
package.TimePeriodPreference.java$fromString:0:hmuadd:206399898:2:HashMap
package.TimePeriodPreference.java$fromString:0:hmuadd:206399898:3:HashMap
package.TimePeriodPreference.java$fromString:0:hmuadd:206399898:4:HashMap

图 5：执行轨迹片段。

package.apk, package, package.TimePeriodPreference$TimePeriod.java, <clinit>, HashMap, 4
07:52:02.035, package.TimePeriodPreference.java$<clinit>, 0, hmuimpl

图 6：代码异味检测格式。
最高事件计数且动作更少，表明覆盖率更高。表1：代码异味检测的召回率  
Mistral-small3.1 24b 也展现了有竞争力的性能，突显了其在执行早期就能采取有效步骤的能力。所有这些模型都能通过我们的 LoginApp 测试，但 LLaMa3.1 8b 除外，这很可能是因为它不是推理模型。我们选择 Mistral-small 模型是因为我们的目标是使用开源 LLM。因此，GPT-4o 仅作为比较基线纳入。


![表 1](articles/a48/images/a48-010.png)


表1：代码异味检测的召回率  
代码异味 | 混合模式 | 100% LLM  
---|---|---  
DW | 1 / 8 (12%) | 2 / 8 (25%)  
HP | 8 / 13 (61%) | 8 / 13 (61%)  
IOD | 2 / 7 (28%) | 3 / 7 (42%)  
NLMR | 1033 / 1057 (97%) | 1033 / 1057 (97%)  
HMU | 154 / 210 (73%) | 155 / 210 (73%)  

表1展示了 DynamicsLLM 在测试应用中的召回率指标，按不同代码异味类型区分。所有工具对 DW 和 IOD 的检测效果较为一般。对于 DW，这是由于此类指令的覆盖率较低；而对于 IOD，则归因于 DynamicsLLM 未能通过持续高速交互来饱和活动，其使用模式与人类用户存在显著差异。然而，对于 HMU 和 NLMR 异味，所有配置均实现了高召回率，HMU 为 73%，NLMR 为 98%。  
**RQ1**：DynamicsLLM 采用 100% LLM 和混合模式两种配置，能够检测 Android 特有的行为代码异味，这体现在其所有代码异味类型的精确率（100%）以及有竞争力的召回率得分上。

5.4.2 RQ2：与最先进的工具相比，DynamicsLLM 是否覆盖了更多与代码异味相关的事件？  
图7：每个模型覆盖的代码异味相关事件数量。虚线表示某些执行达到了超时时间。  
为了评估基于 LLM 的方法的潜力，我们比较了每种工具覆盖的代码异味相关事件。使用 McNemar 检验评估结果的显著性，详细结果见复制包[5]。  
图8展示了不同方法在三种应用类别中随时间触发的代码异味相关事件数量：211 个活动数不超过 4 个的应用，78 个活动数在 5 到 10 个之间的应用，以及 44 个活动数超过 10 个的应用。  
在 1 小时超时内，混合模式在活动数较少的应用中表现优于其他配置，展现出快速覆盖能力，相比 MonkeyRunner 和 100% LLM 分别提升了 14.4% 和 25.9%。该类别占数据集的 63%。McNemar 检验结果证实，混合模式与其他配置之间的差异具有统计学意义。


![图 8](articles/a48/images/a48-008.png)


[来源第9页]  
DynamicsLLM：一种基于动态分析的工具，利用 LLM 生成智能执行轨迹以检测 Android 行为代码异味  
FORGE '26，2026年4月12–13日，巴西里约热内卢  

图8：每种工具覆盖的代码异味相关事件。虚线表示某些执行提前结束。
显著。这些结果表明，组合策略对大型语言模型（LLM）非常有效。此外，某些应用在完成测试所需的动作数量上可能要求更高，而非耗时更长。随着测试动作数量的增加，调试的复杂性也随之上升，使得故障更难追踪、复现和解决。

对于包含5到10个活动的应用，结果显示，100% LLM 配置的覆盖率分别比混合（Hybrid）和 MonkeyRunner 高出 11.4% 和 16.5%。这证明了基于 LLM 的模型在此类应用中的优势；其原因将在对研究问题3（RQ3）的回答中进一步讨论。

McNemar 检验结果也表明，对于包含5到10个活动的应用，100% LLM 与其他方法在覆盖率上存在显著差异；对于包含10个以上活动的应用，三种配置的最终表现则不相上下。

在所有三类应用中，我们观察到 100% LLM 在最初几分钟内落后于 MonkeyRunner，但随着时间的推移逐渐缩小差距。这种初始性能较慢的原因在于，每个提议的动作需要4个步骤，每个步骤涉及一次或多次与 LLM 的交互，这相当耗时。

图9展示了每种工具触发的与代码异味相关的事件数量，并绘制为动作数量的函数。这一指标尤为重要，因为随着 LLM 的快速发展，某些应用在完成测试所需的动作数量上要求更高，而非耗时更长。随着测试动作数量的增加，调试的复杂性也随之上升，使得故障更难追踪、复现和解决。


![图 9](articles/a48/images/a48-009.png)


100% LLM 配置展现了出色的效率，仅用100个动作就实现了约868个事件（是混合和 MonkeyRunner 的3倍）。这进一步证实了 LLM 的有效性。混合配置也表现突出，在所需动作显著少于 MonkeyRunner 的情况下发现了最多的事件。混合与 MonkeyRunner 在早期阶段结果相似，是因为混合在前5分钟内最初依赖 MonkeyRunner。这些发现表明，DynamicsLLM 不仅发现了更多事件，而且使用的动作更少。这是因为基于 LLM 的探索能够推理界面并选择更智能的动作，从而减少了冗余。

**研究问题2（RQ2）：** 对于活动数量较少的移动应用，在固定动作数量内，100% LLM 配置的 DynamicsLLM 能覆盖更多与代码异味相关的事件；而在固定时间限制内，混合配置在覆盖事件方面表现更优。
5.4.3 研究问题3：LLM对整体有效性的贡献是什么？

该问题细分为具体的研究子问题，通过定量和定性分析相结合的方式进行了考察。

首先，Dynamics 所覆盖的代码异味相关事件是否仅仅是 DynamicsLLM 所捕获事件的一个子集？为回答此问题，我们比较了各工具检测到的事件，识别出哪些事件是某一工具独有的（见表2）。分析显示，DynamicsLLM 在使用 100% LLM 和混合模式时，分别检测到 309 个和 224 个 Dynamics 遗漏的代码异味相关事件。相反，Dynamics 在相同配置下分别识别出 213 个和 194 个 DynamicsLLM 未捕获的事件。此外，我们进行了 McNemar 检验，结果显示 DynamicsLLM（使用 100% LLM）与 Dynamics 之间的事件覆盖率存在统计显著性差异（p 值 = 0.000026），表明观察到的差异不太可能由随机因素导致。


![表 2](articles/a48/images/a48-011.png)


图9：各工具按操作次数覆盖的代码异味相关事件数量。虚线表示某些执行达到了超时阈值。

[来源页 10]
FORGE '26，2026年4月12–13日，巴西里约热内卢 Houcine Abdelkader CHERIEF，Florent AVELLANEDA，Naouel MOHA
表 2：代码异味相关事件的列联表，对比 DynamicsLLM 配置与 MonkeyRunner  
5.5 有效性威胁  

尽管本研究为 DynamicsLLM 在检测行为代码异味方面的有效性提供了有价值的见解，但仍需考虑若干有效性威胁：  

内部有效性。LLM 和 MonkeyRunner 固有的随机性会影响结果。由于采用不同轨迹生成策略的多次运行可能产生不同结果，受时间限制未能进行重复实验，可能会给我们的发现引入偏差。  

外部有效性。我们的结果能否推广到其他数据集、应用类型和平台是一个关键问题。虽然我们在来自 F-DROID 数据集的 333 个应用上评估了 DynamicsLLM，该数据集涵盖了广泛的应用类型，但它可能无法完全反映 Google Play Store 等平台上应用的多样性。  

可重复性有效性。本研究的一个优势在于结果的可重复性，因为所使用的所有工具和数据集均为开源，并在文献 [5] 中公开。DynamicsLLM 和 Dynamics，以及执行轨迹和结果，都是可重现的，这使得未来的研究人员和从业者能够验证并扩展我们的发现。  

为什么 Dynamics 即使分别执行了比使用 100% LLM 和 Hybrid 配置的 DynamicsLLM 多 100 倍和 4 倍的操作，仍无法触发某些代码异味相关事件？这是因为其核心的随机探索策略难以到达特定的活动和行为。在某些情况下，GUI 操作的顺序至关重要。例如，我们创建了一个包含两个活动的玩具应用：第一个活动包含一个“下一步”按钮，必须连续点击 20 次才能到达第二个活动，而代码异味就位于第二个活动中。即使执行一小时后，Dynamics 仍无法访问第二个活动。  

此外，语义上有意义的输入至关重要；对于随机方法来说，导航诸如登录和注册等需要精确填写表单的活动尤其具有挑战性，甚至是不可能的。为了进一步说明这一局限性，我们开发了另一个包含注册、登录和主页活动的移动应用。与之前的结果一致，Dynamics 无法到达包含行为代码异味的主页活动。相比之下，在这两种情况下，配置为 100% LLM 的 DynamicsLLM 工具都成功触发了这些异味。  

最后，在动态分析中使用 LLM 有哪些局限性？根据我们的观察，使用 100% LLM 有时难以实现有效的测试覆盖率。例如，当时间限制设为一小时时，我们的……  

6 结论  

在本文中，我们提出了 DynamicsLLM，一种新颖的工具，它利用 LLM 智能地生成执行轨迹，用于检测 Android 移动应用中的行为代码异味。我们的工具通过解决传统轨迹生成器的问题（通常导致低覆盖率和高的假阴性率），增强了基于动态分析方法的有效性。  

我们使用一组 333 个真实世界的移动应用来评估 DynamicsLLM，并将其性能与最先进的 Dynamics 工具进行比较。我们的结果表明，当限制在固定操作次数时，使用 100% LLM 方法的 DynamicsLLM 在覆盖代码异味相关事件方面显著优于 Dynamics。然而，当时间限制设为一小时时，我们的……
一个包含大量彩色按钮的钢琴应用，其所有 UI 元素均不含文字描述。由于缺乏此类文本上下文，模型难以选择合适的操作，因为其决策严重依赖语义线索；在 3 小时的测试中仅执行了 10 个操作。

在另一个案例中，某些应用的 UI 包含一长串垂直排列的控件，导致描述过长，超出了模型的输入上下文限制。因此，被截断的上下文遗漏了列表中靠后的控件，使得模型无法对这些组件进行推理。

此外，与 LLM 交互非常耗时。DynamicsLLM 在某些复杂任务中会失败。某些游戏需要在 UI 中识别一个对象，而它在短时间内仅限尝试 3 次。使用 LLM 也消耗资源。这并非主要问题，因为正在进行的科学和工业努力正在生产更高效、硬件要求更低的模型。

**RQ 3：** 基于 LLM 的方法通过生成语义上有意义且逻辑有序的操作，克服了传统执行轨迹生成器的局限性。然而，其有效性受到上下文 UI 描述质量和完整性的制约。

混合方法表现出更快且更优的覆盖率，尤其对于包含少量 Activity 的移动应用，同时在其他类别中也能达到有竞争力的覆盖率。

此外，我们的结果凸显了基于 LLM 方法的潜力，因为 DynamicsLLM 能够比 Dynamics 工具多触发 12% 的代码异味相关事件，这强调了智能执行轨迹生成的优势。将 LLM 集成到其他涉及动态分析的研究挑战中也是有益的。这包括移动应用问题，如移动安全中的数据竞争检测、模糊测试和污点分析，并可扩展到其他平台。尽管 LLM 目前相对较慢，但该领域正在快速发展，更快速、计算资源需求更低的模型很可能很快出现。

总之，这项工作为未来研究开辟了一条有前景的途径。后续工作可以专注于通过将基于 LLM 的方法与互补方法相结合，开发更快速的方法。特别是，视觉语言模型在分析非文本 UI 元素和改进视觉反馈解释方面具有重要潜力。

参考文献
[1] Faridah Akinotcho, Lili Wei, and Julia Rubin. 2024. Mobile Application Coverage: The 30% Curse and Ways Forward. 博士论文. 不列颠哥伦比亚大学.

[来源页 11]
DynamicsLLM：一种基于动态分析的工具，利用 LLM 生成智能执行轨迹以检测 Android 行为代码异味
FORGE '26，2026 年 4 月 12–13 日，巴西里约热内卢
[2] Mohammed K. Alzaylaee, Suleiman Y. Yerima, and Sakir Sezer. 2017. 利用混合测试输入生成改进Android应用的动态分析。载于《2017年国际网络安全与数字服务保护会议》(Cyber Security)。第1–8页。doi:10.1109/CyberSecPODS.2017.8074845

[3] Larisse Amorim, Ivandeclei Mendes da Costa, Leticia Alves, and Eduardo Figueiredo. 2025. 使用Google Gemini进行坏味检测。载于《2025年IEEE第49届计算机、软件与应用会议》(COMPSAC)。IEEE, 第1637–1642页。

[4] Android. 2025. Android调试桥(adb)。https://developer.android.com/studio/command-line/adb

[5] Anonymous. 2025. 复现包。https://figshare.com/s/918941f831325d537a57 私有分享链接。

[6] Jianchao Cao, Fan Guo, and Yanwen Qu. 2024. JNFuzz-Droid: 一种针对Android原生代码的轻量级模糊测试与污点分析框架。载于《2024年IEEE国际软件分析、演化与重构会议》(SANER)。第255–266页。doi:10.1109/SANER60148.2024.00033

[7] Laura Ceci. 2022. 应用商店与市场。https://www.statista.com/topics/1729/app-stores/。

[8] Laura Ceci. 2022. Google Play应用下载量与收入统计。https://www.statista.com/statistics/734332/google-play-app-installs-per-year/。

[9] F-Droid社区. 2025. F-Droid: 自由开源Android应用仓库。https://f-droid.org/

[10] Oracle公司. 2025. Apksigner。https://developer.android.com/tools/apksigner 访问时间：2025年10月。

[11] Android开发者. 2010. Monkey工具。https://developer.android.com/studio/test/monkey。

[28] Djamel Mesbah, Nour El Madhoun, Khaldoun Al Agha, and Hani Chalouati. 2025. 利用基于提示的大语言模型进行代码坏味检测：基于MLCQ数据集的比较研究。载于《国际新兴互联网、数据与网络技术会议》。Springer, 第444–454页。

[29] Radinal Dwiki Novendra and Wikan Danar Sunindyo. 2024. 代码质量的新兴趋势：面向Android应用的Kotlin特定坏味检测工具。IEEE Access 12 (2024), 第63895–63903页。doi:10.1109/ACCESS.2024.3397055

[30] Ollama. 2024. 快速上手LLM。https://ollama.com。

[31] OpenAI. 2025. API参考。https://platform.openai.com/docs/api-reference/responses/create#responses-create-temperature

[32] Fabio Palomba, Dario Di Nucci, Annibale Panichella, Andy Zaidman, and Andrea De Lucia. 2017. Android特定代码坏味的轻量级检测：aDoctor项目。载于《2017年IEEE第24届国际软件分析、演化与重构会议》(SANER)。IEEE, 第487–491页。

[33] Dimitri Prestat, Naouel Moha, and Roger Villemaire. 2022. Android行为代码坏味检测的实证研究。Empirical Software Engineering 27, 7 (2022年12月), 34页。doi:10.1007/s10664-022-10212-8

[34] Dimitri Prestat, Naouel Moha, Roger Villemaire, and Florent Avellaneda. 2024. DynAMICS: 一种用于Android行为代码坏味规范与动态检测的基于工具的方法。IEEE Transactions on Software Engineering 50, 4 (2024), 第765–784页。doi:10.1109/TSE.2024.3363223

[35] Jan Reimann, Martin Brylski, and Uwe Aßmann. 2014. 面向Android开发者的工具支持的质量坏味目录。Softwaretechnik-Trends 34 (2014)。

[36] Ahmed R Sadik and Siddhata Govind. 2025. 代码坏味检测的LLM基准测试：OpenAI GPT-4.0 vs DeepSeek-V3。arXiv预印本 arXiv:2504.16027 (2025)。
[12] Android Developers. 2024. 在 Android Emulator 上运行应用程序. https://developer.android.com/studio/run/emulator
[13] Android Developers. 2025. Android SDK 命令行工具. https://developer.android.com/studio/command-line
[14] Martin Fowler. 1999. 重构：改善既有代码的设计（第1版）. Addison-Wesley.
[15] Mohammad Ghafari, Pascal Gadient, and Oscar Nierstrasz. 2017. Android 中的安全坏味. 2017 IEEE 第17届国际源代码分析与操作工作会议 (SCAM) (2017), 121–130.
[16] Xin Guo, Xiaofang Qi, Yanhui Li, and Chao Wu. 2024. PredRacer: 预测性检测 Android 应用程序中的数据竞争. 2024 IEEE 国际软件分析、演化与再工程会议 (SANER). 239–249. doi:10.1109/SANER60148.2024.00031
[17] Sylvain Hallé and Raphaël Khoury. 2017. 使用 BeepBeep 3 进行事件流处理. RV-CuBES.
[18] Xiaocong He and openatx. 2024. uiautomator2 文档. https://github.com/openatx/uiautomator2
[19] Geoffrey Hecht, Romain Rouvoy, Naouel Moha, and Laurence Duchien. 2015. 检测 Android 应用中的反模式. 2015 年第2届 ACM 移动软件工程与系统国际会议. IEEE, 148–149.
[20] Muhammad Umair Khan, Scott Uk-Jin Lee, Shanza Abbas, Asad Abbas, and Ali Kashif Bashir. 2021. 使用机器学习检测 Android 应用中的唤醒锁泄漏. IEEE Access 9 (2021), 125753–125767. doi:10.1109/ACCESS.2021.3110244
[21] Muhammad Umair Khan, Scott Uk-Jin Lee, Zhiqiang Wu, and Shanza Abbas. 2021. 使用多层感知器检测 Android 应用中的唤醒锁泄漏. Electronics 10, 18 (2021), 2211.
[37] Yutaka Tsutano, Shakthi Bachala, Witawas Srisa-an, Gregg Rothermel, and Jackson Dinh. 2019. Jitana: 面向 Android 平台的现代混合程序分析框架. Journal of Computer Languages 52 (2019), 55–71. doi:10.1016/j.cola.2018.12.004
[38] Raja Vallée-Rai, Phong Co, Etienne M. Gagnon, L. Hendren, Patrick Lam, and V. Sundaresan. 2010. Soot: 一个 Java 字节码优化框架. 第20届 ACM SIGPLAN 面向对象编程、系统、语言与应用会议论文集 (OOPSLA 2005). ACM, 249–264. doi:10.1145/1094811.1094838
[39] Junjie Wang, Yuchao Huang, Chunyang Chen, Zhe Liu, Song Wang, and Qing Wang. 2024. 基于大语言模型的软件测试：综述、现状与展望. IEEE Transactions on Software Engineering 50, 4 (2024), 911–936. doi:10.1109/TSE.2024.3368208
[40] Hao Wen, Hongming Wang, Jiaxuan Liu, and Yuanchun Li. 2023. Droidbot-gpt: 基于 GPT 的 Android UI 自动化. arXiv 预印本 arXiv:2304.07061 (2023).
[41] Di Wu, Fangwen Mu, Lin Shi, Zhaoqiang Guo, Kui Liu, Weiguang Zhuang, Yuqi Zhong, and Li Zhang. 2024. iSMELL: 利用专家工具集组装 LLM 进行代码坏味检测与重构. 第39届 IEEE/ACM 国际自动化软件工程会议论文集 (美国加利福尼亚州萨克拉门托) (ASE '24). 美国纽约州纽约市计算机协会, 1345–1357. doi:10.1145/3691620.3695508
[42] Zhiqiang Wu, Xin Chen, and Scott Uk-Jin Lee. 2023. Android 特定坏味的系统文献综述. Journal of Systems and Software 201 (2023), 111677. doi:10.1016/j.jss.2023.111677
[43] Husam N Yasin, Siti Hafizah Ab Hamid, and Raja Jamilah Raja Yusof. 2021. Droidbotx: 使用 Q-learning 的 Android 应用测试用例生成工具. Symmetry 13, 2 (2021), 310.
[22] Caroline Lemieux, Jeevana Priya Inala, Shuvendu K Lahiri, 与 Siddhartha Sen. 2023. Codamosa: 利用预训练大语言模型在测试生成中逃离覆盖率平台期. 载于 2023 年 IEEE/ACM 第 45 届国际软件工程会议 (ICSE). IEEE, 第 919–931 页.

[23] Yuanchun Li, Ziyue Yang, Yao Guo, 与 Xiangqun Chen. 2017. Droidbot: 一种轻量级 UI 引导的 Android 测试输入生成器. 载于 2017 年 IEEE/ACM 第 39 届国际软件工程伴生会议 (ICSE-C). IEEE, 第 23–26 页.

[24] Yuanchun Li, Ziyue Yang, Yao Guo, 与 Xiangqun Chen. 2019. Humanoid: 一种基于深度学习的自动化黑盒 Android 应用测试方法. 载于 2019 年第 34 届 IEEE/ACM 国际自动化软件工程会议 (ASE). 第 1070–1073 页. doi:10.1109/ASE.2019.00104

[25] Tianming Liu, Haoyu Wang, Li Li, Guangdong Bai, Yao Guo, 与 Guoai Xu. 2019. DaPanda: 检测 Android 应用中的激进推送通知. 载于 2019 年第 34 届 IEEE/ACM 国际自动化软件工程会议 (ASE). 第 66–78 页. doi:10.1109/ASE.2019.00017

[26] Zhe Liu, Chunyang Chen, Junjie Wang, Mengzhuo Chen, Boyu Wu, Xing Che, Dandan Wang, 与 Qing Wang. 2023. 与 GPT-3 对话实现零样本类人移动端自动化 GUI 测试. arXiv 预印本 arXiv:2305.09434 (2023).

[27] G.E. Manukulasooriya, R.S.I. Munasingha, Harinda Fernando, H.K.I. Uthpali, A.V.S.H. Yeshani, 与 Deemantha Siriwardana. 2024. 通过混合静态与动态分析技术增强自动化 Android 应用安全性. 载于 2024 年国际人机交互、优化与机器人应用大会 (HORA). 第 1–6 页. doi:10.1109/HORA61326.2024.10550843

[44] Juyeon Yoon, Robert Feldt, 与 Shin Yoo. 2024. 基于意图的移动 GUI 测试：使用自主大语言模型智能体. 载于 2024 年 IEEE 软件测试、验证与验证会议 (ICST). IEEE, 第 129–139 页.

[45] Rajif Agung Yunmar, Sri Suning Kusumawardani, Widyawan, 与 Fadi Mohsen. 2024. 混合 Android 恶意软件检测：基于启发式方法的综述. IEEE Access 12 (2024), 第 41255–41286 页. doi:10.1109/ACCESS.2024.3377658
