# 全文翻译:McNdroid: A Longitudinal Multimodal Benchmark for Robust Drift Detection in Android Malware

> 源 PDF:[[01-paper.pdf]]
> 翻译模型:deepseek-chat
> 生成时间:2026-07-01T01:25:05+08:00
> PDF 抽取页数:28
> 抽取文本规模:89833 compact chars

---
McNdroid:面向 Android 恶意软件鲁棒漂移检测的纵向多模态基准

Md Mahmuduzzaman Kamol∗1, Jesus Lopez1, Saeefa Rubaiyet Nowmi1, Emilia Rivas1,
Md Ahsanul Haque1, Edward Raff2, Aritran Piplai1, Mohammad Saidur Rahman1

1 德克萨斯大学埃尔帕索分校计算机科学系
2 CrowdStrike

arXiv:2605.06894v1 [cs.CR] 2026年5月7日
{mkamol,jlopez126,srnowmi,erivas6,mhaque3}@miners.utep.edu
edward.raff@crowdstrike.com, {apiplai,msrahman3}@utep.edu

摘要

现实系统中的机器学习(ML)必须应对概念漂移、对抗性行为者以及一系列成本与收益各异的潜在特征。恶意软件天然具备所有这些复杂性,但正因如此,整理和组织数据以研究这些因素颇具挑战。我们提出了 McNdroid,据我们所知,这是用于恶意软件检测和漂移分析的最大规模纵向多模态 Android 恶意软件基准。McNdroid 覆盖 2013 年至 2025 年(不含 2015 年),并以三种对齐模态表示每个应用——来自清单和 smali 代码的静态特征、来自沙箱执行的动态行为特征,以及来自函数调用图的基于图的特征。通过使用时间分离的数据划分,我们评估了标准 ML 和深度学习检测器在不同训练-测试时间间隔下的表现。结果显示,性能随时间明显退化,而多模态融合在长期时间间隔上优于最佳单模态。跨模态一致性也随时间下降,表明漂移同时影响单个特征空间和模态间的一致性。我们进一步分析了模态特定漂移、恶意软件家族演化以及模型解释中的时间变化。我们公开发布 McNdroid、基准划分和代码,以支持在安全关键的非平稳环境中对时间泛化和鲁棒多模态学习进行可重复研究。
数据:https://huggingface.co/datasets/IQSeC-Lab/McNdroid
代码:https://github.com/IQSeC-Lab/McNdroid/

1 引言

恶意软件检测是一个大规模且持续演化的机器学习(ML)问题 [2, 71, 17, 5, 14]。ENISA 将恶意软件认定为主要网络安全威胁 [23],而 VirusTotal 等服务每天处理约 180 万个样本 [75]。传统方法,包括沙箱分析、手工特征和签名匹配,需要大量人工投入,且常常难以应对混淆和快速变化的恶意软件 [59, 66]。尽管 ML 检测器可以减少对人工规则的依赖,但它们面临另一个挑战——良性和恶意软件都会随时间演化,导致基于历史数据训练的模型在部署分布发生变化时性能下降,这一问题被称为模型老化或概念漂移 [49, 3, 90, 11, 62]。

评估这种退化需要能够捕获应用多个视角的基准。静态特征提供广泛覆盖,但可能受到混淆、重打包、API 替换和结构操纵的影响 [5, 90, 34, 89, 91, 32]。动态轨迹捕获运行时行为 [69, 82],而程序图则捕获应用结构和依赖关系 [28, 15, 31, 89];

* 通讯作者。

预印本。
然而,两者在大规模提取时成本高昂。因此,一个有用的基准测试应提供随时间对齐的静态、动态和基于图的视图,从而能够评估每种模态在恶意软件演化过程中如何变化和失效。

现有的 Android 恶意软件基准测试提供了有用的基础,但未能完全支持恶意软件演化的多模态分析。DREBIN [5] 实现了大规模 Android 恶意软件检测,TESSERACT [62] 和 APIGraph [90] 引入了时间评估,但这些基准测试在覆盖范围、表示方式或长期家族级分析方面仍然有限。最接近的相关基准测试 LAMDA [32] 提供了 12 年的 Android 恶意软件数据,但主要使用静态的 DREBIN 风格特征。这种仅基于静态的时间基准测试无法揭示性能下降是源于静态产物、运行时行为、程序结构还是恶意软件家族的变迁。隐藏的时空偏差也可能导致过于乐观的结论 [19]。这些差距促使我们构建一个具有时间结构的多模态基准测试,其中包含对齐的静态、动态和基于图的视图 [28, 15, 31, 89]。表 1 通过比较现有 APK 基准测试在特征描述、模态覆盖、数据集规模、时间跨度、产物发布和数据集组成方面的差异,总结了这一差距。

现有的多模态基准测试,如 MULTIBENCH 和 MultiZoo,支持跨多个领域的表示学习、融合、鲁棒性和可复现评估 [53, 54, 13, 87, 88, 33, 38, 47, 48, 50, 40, 4, 74]。然而,它们并非为自然发生的时间偏移而设计,在这种偏移中,模态、标签和跨模态关系会共同演化。这限制了它们在评估真实部署偏移下多模态泛化能力方面的应用。

Android 恶意软件演化为填补这一差距提供了天然场景。应用程序可以通过静态、动态和基于图的模态来表示,而随着生态系统、恶意软件家族、API 和攻击者策略的演变,数据分布也会发生变化 [8, 85, 24]。这使得恶意软件演化成为研究多模态模型在真实部署偏移下性能(包括融合、模态鲁棒性、图学习、长尾标签和持续适应)的有用测试平台。

因此,我们引入了 McNdroid,一个用于 Android 恶意软件检测中时间多模态评估的大规模基准测试。McNdroid 通过使用历史样本训练模型,并在来自偏移分布的未来样本上测试模型,支持时间感知评估 [21]。与单模态基准测试不同,它为每个应用程序提供了对齐的静态、动态和基于图的视图,从而能够分析不同模态如何随时间变化和退化。通过保留时间顺序,McNdroid 支持对模型老化、适应、融合以及在类似部署的偏移下的泛化能力进行真实评估 [19]。它还为在演化和对抗性分布下的多模态学习提供了一个更广泛的测试平台。

总之,我们的主要贡献是:
• 我们引入了 McNdroid,一个用于时间多模态 Android 恶意软件检测的大规模基准测试,包含 858,859 个样本和 1,354 个恶意软件家族。
• 我们为每个应用程序提供了三种模态——静态、动态和基于图——分别捕获应用程序产物、运行时行为和程序结构。
• 我们提供了时间感知的评估划分,使用历史样本训练模型,并在未来样本上测试模型,从而能够真实分析概念漂移、模态特定退化、适应性和家族级演化。
• 我们发布了预提取的特征表示和基准测试协议,以支持在多模态融合、图学习、长尾分类、模态鲁棒性以及非平稳恶意软件分布下的泛化能力方面进行可复现研究。

附录中的贡献。我们在附录中包含了额外的分析和支持性实验:数据集统计(附录 A)、与先前多模态数据集的比较(附录 B)、一个启发性的 GodFather 恶意软件案例研究(附录 C)、模型描述(附录 D)、多模态融合策略(附录 E)、扩展的时间分析(附录 F),
特征空间可视化(附录G)、特征重要性分析(附录H)、缺失模态敏感性(附录I)、标签漂移下的预测不确定性(附录J)、额外概念漂移适应结果(附录K)、无监督家族结构分析(附录L)、持续学习(附录M)、恶意软件家族时间稳定性(附录N)、计算资源(附录O)、更广泛影响(附录P)以及数据集文档(附录Q)。

2

[源页 3]
表1:APK表征特征、模态、数据集规模、时间覆盖范围、工件发布及数据集组成的紧凑对比。

| 方法 | APK表征 | 模态 | 样本数 | 年份跨度 | 工件 |
|------|---------|------|--------|----------|------|
| Drebin [5] | HC, AC, IN, PER, API, CS | S | 129,013 | 3 | ✓ |
| MamaDroid [58] | API, PG | G | 43,940 | 7 | ✓ |
| HinDroid [36] | API, PG | G | 2,334 | 1 | ✗ |
| Kim et al. [42] | HC, AC, IN, PER, API, CS | S | 41,260 | – | ✗ |
| MalScan [79] | API, PG | G | 30,715 | 8 | ✓ |
| SDAC [83] | API, PG | G | 70,142 | 6 | ✗ |
| HomDroid [80] | API, PG | G | 8,198 | – | ✗ |
| Xmal [78] | PER, API | S | 35,690 | – | ✓ |
| RAMDA [52] | IN, PER, API | S | 58,483 | – | ✓ |
| MSDroid [35] | PER, API, CS, PG | G | 81,790 | 6 | ✓ |
| MalNet [29, 28] | API, CS | S/I | 1,262,024 | – | ✓ |
| HiGraph [15] | PER, API, CS, PG | G | 595,211 | 11 | ✓ |
| LAMDA [32] | HC, API, CS | S | 1,008,381 | 12 | ✓ |
| MPDroid [89] | HC, API, CS | S/D | 10,000 | – | ✗ |
| McNdroid | HC, AC, IN, PER, API, CS, PG, NET, FS, SYS, PROC, CMD, MOD, DB | S/D/G | 858,859 | 12 | ✓ |

图例:HC = 硬件/资源组件;AC = 应用组件;IN = 意图;PER = 权限;API = API调用;CS = 代码字符串;PG = 程序图特征;NET = 网络工件;FS = 文件系统工件;SYS = 系统属性;PROC = 进程;CMD = 命令执行;MOD = 加载模块;DB = 数据库访问。
模态:S = 静态;D = 动态;G = 基于图;I = 基于图像。

2 相关工作
### 恶意软件数据集与基准测试
大规模 Android 恶意软件数据集对于训练和评估基于机器学习的检测器至关重要。DREBIN [5] 仍然是基于静态特征最广泛使用的 Android 恶意软件数据集之一。其他工作探索了动态和基于图的表示方法,包括 MaMaDroid [58]、MalScan [79] 和 MalNet [28]。然而,由于混淆和投放器技术的不断演变 [62],恶意软件基准测试可能迅速过时,并且可能遭受采样偏差、数据窥探、标签噪声、混合来源不一致以及不现实的评估协议等问题 [6]。先前的工作,如 TESSERACT [62] 和 Arp 等人 [6],为可靠的时间评估提供了指导,而 MPDroid [89] 支持多模态表示,但不支持纵向评估。这些局限性促使了能够同时支持多模态恶意软件表征和时间评估的基准测试的需求,表 1 总结了这一空白。

### 静态与基于图的分析
静态分析提取 APK 特征,如权限、API 调用和服务 [5]。基于图的方法使用函数调用图 (FCG)、控制流图 (CFG) 及相关表示来捕获应用程序的结构和行为 [79, 29, 28, 58, 51]。API 序列建模进一步提高了对简单混淆的鲁棒性 [58]。LAMDA [32] 是最接近的纵向基准测试,但它主要支持静态分析。因此,它无法评估运行时行为和程序结构如何随静态特征一起演变。McNdroid 通过随时间对齐静态、动态和基于图的视图来解决这一局限性。

### 动态与行为分析
动态分析在受控环境中执行应用程序,以观察运行时行为,包括系统调用、API 调用、动态加载和网络流量 [46, 57]。TaintDroid [22]、DroidScope [84]、CopperDroid [72] 和 DVa [82] 表明,运行时跟踪可以揭示隐私泄露、高级恶意行为、无障碍服务滥用、动态载荷和持久化机制。VirusTotal 报告也支持静态、动态和行为研究 [76, 46, 57]。然而,动态分析在大规模应用时成本仍然很高,并且可能面临代码覆盖率低和规避检测的问题 [43]。McNdroid 提供了与静态和基于图的视图对齐的预提取动态特征,从而无需重新运行大规模沙箱即可进行时间行为分析。

### 多模态与融合分析
静态、动态和基于图的分析捕获了 Android 恶意软件的互补视图,这推动了多模态融合的研究。先前的工作为各个模态提供了坚实的基础,包括 DREBIN [5] 中的静态特征、MaMaDroid [58] 中的 API 序列行为、MalNet [28] 中的图表示以及 TESSERACT [62] 中的纵向评估。多模态检测器结合了权限、API、操作码、字符串、组件、原生代码和 URL,有时还带有特征级解释 [42, 92];MPDroid [89] 进一步通过多模态预训练、对齐和融合,集成了静态函数调用图和动态 API 调用图。然而,这些工作主要针对表示学习和下游检测,而非大规模纵向基准测试。McNdroid 通过提供对齐的静态、动态和基于图的视图、时间划分以及用于研究模态特定退化、融合鲁棒性和随时间演变的家族级变化的协议,填补了这一空白。

## 3 McNdroid 的创建

### 3.1 数据集收集策略

[源页面 4]
家族标签分配
  数据源  特征提取
  AndroZoo
  静态  动态  基于图
  AVClass2  家族标签  Drebin 提取器  沙箱  Androguard

  1  3  函数调用图
  权限  网络活动
  受限 API 调用  文件操作
  原始数据  标签分配  应用组件  进程操作
  图缩减
  2
  VT 检测  Intent  敏感权限  结构特征
  网络地址  API 调用跟踪  敏感原生 API
 APK 文件 元数据
  VT
  报告
  0  ≥4  ...  ...  ...


  (a) 数据收集策略。  (b) 特征提取流水线。
  图 1: McNdroid 数据集创建过程概览。

![图 1](articles/a79/images/a79-001.png)
我们从 AndroZoo [1] 构建了 McNdroid,该数据集提供了 APK 的 SHA-256 哈希值、VirusTotal (VT) 元数据以及提交时间戳。这些元数据使我们能够构建一个纵向数据集,用于研究时间分布偏移下的 Android 恶意软件演化。图 1a 展示了我们的数据收集策略示意图。

**数据收集与时间覆盖范围。** 我们收集了 2013 年至 2025 年的 APK。我们排除了 2015 年,因为 AndroZoo 中该年份的有效条目过少 [1]。移除这个稀疏的年份可以避免扭曲的时间比较,并维持更一致的时间线。

**标签分配与噪声降低。** 我们遵循先前的恶意软件基准测试实践 [32, 62],使用 vt_detection 作为弱标签代理。vt_detection = 0 的应用被标记为良性,而 vt_detection >= 4 的应用被标记为恶意软件。阈值为 4 强制了杀毒软件厂商之间更强的共识,从而降低了标签噪声并提高了可靠性。中间计数(即 1–3)的样本被视为模糊样本并被丢弃。我们发布原始的 vt_detection 值,以便研究人员可以调整阈值并测试对替代标签定义的敏感性。

**去重与完整性检查。** 遵循先前的工作 [55],我们使用 SHA-256 哈希值执行严格的去重,以消除冗余样本并防止数据泄露。

**跨模态一致性过滤。** 为了支持公平的多模态评估,我们仅保留具有有效静态特征、动态输出和函数调用图的 APK。如果任何提取流程失败,包括 APKTool 错误、不完整的沙箱报告或图构建失败,则移除该样本。这种交集过滤将数据集从大约 150 万个 APK 减少到 858,859 个样本,以覆盖范围为代价换取了完整且对齐的多模态视图。

**家族标签分配。** 为了促进超越二分类的细粒度分析,我们使用 AVClass2 [68] 分配恶意软件家族标签,这是一个广泛采用的工具,用于规范化异构的杀毒软件厂商输出。AVClass2 将嘈杂且常常不一致的 VirusTotal [76] 标签聚合为统一且标准化的家族分类体系。对于每个样本,我们检索相应的 VirusTotal 报告,并提取推断出的家族标签。

**评估划分。** 我们采用 80-20 的训练-测试划分,并进行分层处理,以保持原始的恶意软件与良性类别分布 [32]。这确保了在现实类别不平衡的情况下,评估不会引入分布偏差。详细的统计数据及恶意软件家族分布见附录 A。

3.2 特征提取
图 1b 总结了从 APK 收集到基于静态、动态和函数调用图(FCG)表示的特征提取流程。

**静态特征。** 我们的第一个模态使用静态特征,它支持无需执行即可高效分析应用。遵循 DREBIN [5] 的方法,我们解包每个 APK 并解析 AndroidManifest.xml 以及反编译后的 classes.dex 字节码。我们提取硬件组件、请求和使用的权限、应用组件、意图、可疑 API 调用以及网络地址。这些指标被编码为一个高维的二元词袋特征向量,其中每个维度记录某个静态属性是否存在。为防止时间泄漏,我们仅从 2013 年的训练集划分中构建全局词汇表。然后,我们使用方差阈值(VarianceThreshold,0.001)进行低方差过滤,以移除罕见或无信息的属性,从而将每个应用的静态特征空间从 501,525 维减少到 2,390 维 [32, 5, 65, 64]。

**动态特征。** 我们的第二个模态从结构化的 VirusTotal 沙箱报告 [76] 中捕获运行时行为。提取的信号涵盖网络活动、文件系统操作、进程执行、进程间通信和 API 调用轨迹。我们将原始遥测数据转换为混合特征空间——(i) 针对稳定行为模式的显式特征,以及 (ii) 针对高熵或开放词汇工件的哈希特征。显式特征包括系统交互次数、协议使用统计、电话访问、位置访问、反射、权限提升尝试和持久性指标。高基数工件,例如域名、文件路径、命令字符串和文本字段,通过特征哈希 [77, 2, 39] 映射到固定维度的向量。这种设计在限制开放词汇工件维度的同时,保留了常见的行为信号。最终得到的动态表示每个应用包含 17,483 个特征。

**函数调用图(FCG)。** 我们的第三个模态通过函数调用图(FCG)捕获程序结构。遵循先前的工作 [58, 83, 15],我们使用 Androguard [20] 提取 FCG,并将每个应用建模为一个有向的函数调用图。由于原始 FCG 规模大、噪声多且 API 密集 [70, 89],我们通过两步来降低复杂度:保留本地开发者定义的函数(恶意逻辑常嵌入其中)[15],并保留与 MalScan [79] 识别的安全关键 API 相关的边。从简化后的图中,我们提取结构统计量、敏感交互比率以及敏感 API 存在的二元指标。与静态特征类似,敏感 API 词汇表仅从训练数据构建,每个应用被投影到一个固定维度的特征空间中。最终得到的 FCG 派生表示每个应用包含 2,793 个特征。我们还发布了调用者-被调用者提取脚本,以支持自定义图表示。

## 4 基准测试设计

McNdroid 提供了一个大规模多模态数据集和可复现的基准测试,用于在时间分布偏移下进行 Android 恶意软件检测。McNdroid 标准化了数据整理、弱标签分配、特征提取和评估划分,从而能够跨方法进行公平比较 [5, 32, 15, 58, 90]、进行模态特定分析,以及在现实时间偏移下进行鲁棒性评估。

**问题形式化:分布偏移下的恶意软件检测。** 我们将 Android 恶意软件检测形式化为有监督的二分类问题。每个应用 i 由三个

[来源页 6]
表 2:三个时间划分下单一模态与最佳多模态性能的比较。
† 多模态表示每个模型-划分对的最佳融合配置。
  静态  动态  图  多模态†
  划分  模型
  F1  ROC-AUC  F1  ROC-AUC  F1  ROC-AUC  F1  ROC-AUC
MLP  90.6±6.5  97.4±2.0  82.9±7.8  92.0±5.0  82.1±5.3  93.3±2.8  90.7±5.5  98.3±1.0
LightGBM  91.6±5.5  98.4±1.2  85.2±7.7  94.0±4.2  91.5±5.1  98.1±1.3  92.6±4.5  98.7±0.9
XGBoost  91.5±5.8  98.2±1.4  85.2±8.0  93.6±4.6  92.1±5.1  98.8±0.8  92.1±5.0  98.8±0.8
IID
SVM  90.0±5.3  97.1±2.0  76.9±6.0  89.3±3.9  86.2±5.5  95.0±2.7  90.5±4.9  98.1±0.9
DetectBERT  89.6±5.6  97.9±1.2  81.3±7.7  90.4±5.6  0.0±0.0  50.0±0.0  90.7±5.8  98.1±1.3
Transformer  88.5±6.5  97.7±1.4  80.4±7.6  91.1±4.9  41.8±10.3  66.9±4.0  91.0±4.1  97.9±1.0

MLP  43.1±30.2  77.3±13.4  38.7±24.5  69.9±10.9  36.9±24.7  65.2±8.3  42.7±26.5  77.9±13.4
LightGBM  40.3±31.8  82.3±11.0  34.7±28.3  74.5±12.4  32.6±28.6  81.5±8.2  39.7±28.6  78.9±14.6
XGBoost  39.4±32.1  84.6±7.6  35.5±26.7  73.3±12.7  34.6±28.2  84.4±6.2  39.6±29.3  81.7±12.3
NEAR
SVM  43.9±30.4  73.9±16.5  40.2±19.9  71.2±9.4  31.1±26.6  77.4±6.3  46.2±26.6  78.0±12.1
DetectBERT  42.1±30.9  70.5±22.4  39.7±23.4  67.0±13.9  0.0±0.0  49.9±0.1  43.9±24.4  78.2±11.4
Transformer  39.5±30.2  68.4±24.3  39.2±25.1  68.4±14.8  29.4±17.5  67.5±9.7  44.8±27.2  80.8±9.91

MLP  28.2±16.9  81.2±12.4  32.2±22.9  63.7±6.3  15.4±13.3  53.3±13.4  29.0±21.0  79.4±12.3
LightGBM  35.7±24.3  84.0±12.8  25.3±20.6  65.1±16.6  29.8±18.1  76.4±11.8  47.9±27.1  79.1±17.9
XGBoost  31.5±23.4  85.3±12.2  27.7±22.2  65.6±14.0  27.1±15.0  77.1±11.9  42.7±25.7  80.3±16.3
FAR
SVM  33.3±18.5  79.8±11.3  29.1±20.0  56.0±8.7  13.7±11.8  83.0±9.1  41.6±21.9  79.8±10.3
DetectBERT  34.8±21.0  80.9±16.9  32.5±23.7  62.3±7.2  10.6±15.0  54.5±7.0  38.1±25.4  84.0±11.9
Transformer  28.9±21.3  82.4±17.2  29.4±20.9  60.4±7.0  18.3±13.8  35.8±17.2  43.4±26.1  69.2±16.3
对齐后的模态,xi = (xsi, xdi, xgi),分别对应静态、动态和基于图的特征。目标是学习一个检测器 f(xi) → yi,其中 yi ∈ {0, 1} 表示良性或恶意行为。

与独立同分布(IID)评估不同,McNdroid 在时间分布偏移下评估模型:检测器在历史样本上训练,并在未来的应用上测试 [32, 21]。这种设置衡量模型在应用、恶意软件家族、API 和攻击者行为演变时是否能够泛化。

**时间泛化。** 为模拟部署,McNdroid 遵循先前的时间恶意软件评估协议 [32, 86, 18],使用按时间顺序划分的数据集。应用按年份划分,模型仅在前几年训练,并在后几年评估。增大训练-测试间隔会产生更强的时间偏移,使我们能够衡量性能随时间下降的程度。这种设计防止了时间泄漏;除非另有说明,所有时间实验都保持时间顺序,并避免跨年份的随机混合。

**模态控制评估。** 每个保留的应用都具有对齐的静态、动态和基于图的视图。这种对齐允许在相同的样本集和时间划分下评估 (i) 单模态、(ii) 双模态和 (iii) 全多模态设置。因此,性能差异可以归因于模态选择或融合策略,而非底层数据的变化。

**多模态融合协议。** McNdroid 支持评估三种典型的多模态融合策略,总结于图 2:(i) 早期融合,在分类前将不同模态的特征拼接起来,以学习联合特征交互 [63, 10];(ii) 晚期融合,独立训练特定模态的模型,并在决策层组合其输出 [27];(iii) 交叉注意力融合,通过可学习的注意力机制整合特定模态的嵌入,以捕获细粒度的跨模态交互 [92, 42]。在早期融合中,静态、动态和基于图的特征矩阵被水平拼接;我们还评估了成对变体——静态-动态、静态-基于图和动态-基于图——以识别互补的模态对。在晚期融合中,特定模态的学习器产生概率估计,这些估计被用作第二阶段学习器的元特征 [27]。在交叉注意力融合中,每个模态通过专用的 MLP 编码器投影到共享的嵌入空间 [42];然后模态令牌通过多头注意力相互关注 [92],得到的上下文感知表示被归一化、拼接并用于预测。在训练和评估之前,我们验证了各模态之间的哈希值和标签一致性,以确保所有融合策略使用匹配的样本。

**5 时间分布偏移下的基准验证**

**实验设置。** 遵循先前的时间评估研究 [21, 32],我们在 2013 年的样本上训练模型,并在后续年份上逐步评估,以衡量在时间分布偏移下的鲁棒性。我们定义了三种评估机制:IID,使用时间上相邻的 2014 年样本作为近分布基线;NEAR,使用 2016–2017 年的样本;以及 FAR,使用 2018–2019 年的样本。

[源页码 7]
平均特征级 KS
  1  仅静态  特征融合  静态 + 基于图  0.16  静态  基于图  动态
  0.14
  0.8  0.12

F1 分数
  0.6  0.1
  0.08
  0.4  0.06
  0.04
  0.2
  0.02
  0  0

  20  20  20
  20
  20
  20 16
  17
  18
  19  13  14  16  17  18  19  20  21  22  23  24  25
  13  14  20
  20
  20
  20
  20
  20
  20
  21
  22
  23
  24
  25  20  20  20  20  20  20  20  20  20  20  20  20
  年份  年份

图 3:最佳单模态基线、特征融合模型和静态-图多模态模型的逐年 F1 分数比较。  图 4:通过平均特征级 KS 统计量衡量的静态、基于图和动态特征的时间分布偏移。

![图 3](articles/a79/images/a79-008.png)
2018–2025年。该协议固定了训练分布,并增加了测试分布的时间距离,使我们能够衡量检测器性能如何随软件生态系统、恶意软件家族和行为演变而变化。

我们首先独立评估每种模态,以建立单模态基线。对于基于静态、动态和图特征的表示,我们训练了广泛使用的恶意软件检测模型,包括线性SVM、LightGBM、MLP、XGBoost、DetectBERT [81] 以及基于Transformer的架构 [32, 5, 2]。然后,我们将相同的时间协议应用于融合静态、动态和图特征表示的多模态模型。这确保了单模态和多模态方法在相同的样本、标签和时间划分下进行比较。所有实验在五个随机种子上重复进行,结果以均值±标准差报告,并在每次划分内对运行次数和年份取平均。表2比较了单模态基线与多模态变体。

结果。表2显示了显著的时间退化。所有模型在IID划分上表现最佳,而在NEAR和FAR划分上F1分数急剧下降,表明从2013年到后续恶意软件分布的泛化能力较差。在单模态表示中,静态特征最为稳定,动态特征提供中等鲁棒性,而基于图的特征变化较大,某些模型-模态对出现严重失败。FAR性能并不总是比NEAR差,表明漂移并非严格随日历距离单调递增;尽管如此,两种时间场景下的性能仍远低于IID。

多模态融合在长期漂移下提供了更明显的增益。例如,FAR划分下LightGBM从最佳单模态静态表示的35.7±24.3提升到多模态融合的47.9±27.1,而FAR划分下Transformer从最佳单模态动态表示的29.4±20.9提升到43.4±26.1。图3进一步显示,尽管时间退化仍然存在,但多模态变体在后续年份比最强的单模态基线更鲁棒。完整的单模态和多模态结果见附录F。总体而言,这些发现表明静态、动态和基于图的视角捕捉了Android恶意软件演化的互补信号。

6 全面的多模态漂移分析

在确认McNdroid中存在显著的时间退化后,我们接下来分析漂移如何在模态、特征和恶意软件家族之间出现。

6.1 随时间变化的分布偏移

实验设置。我们通过使用逐特征的双样本Kolmogorov-Smirnov (KS) 统计量 [30, 44, 9],将每个测试年份与2013年训练参考进行比较,来量化时间分布偏移。KS是一种衡量两个经验分布之间最大差异的非参数度量,使其适用于衡量跨特征模态的协变量偏移。

分析。图4显示,所有模态随时间推移都与2013年参考分布发生偏离,表明存在持续的时间协变量偏移。基于图的表示表现出最大的漂移,从2013年基线比较中的0.0006增加到2025年的0.1405。这与不断演变的Android生态系统一致:操作系统更新和API更改可能会随时间弃用、修改或引入API [8, 85, 24],这可能会改变函数调用结构和图派生特征。

[来源页 8]
恶意软件样本  良性样本
  0.8

  Jeffreys散度  Jeffreys散度
  静态  0.8  静态
  动态  动态
  0.6  基于图  基于图
  0.6
  0.4
  0.4

  0.2  0.2

  0  0
  13  14  16  17  18  19  20  21  20  20
  3  24  20  20
  20
  20
  20
  20 13
  14
  16
  17
  20  20  20  20  20  20  20  20  22  2  20  25  20
  20
  20
  20
  20
  20
  20
  18
  19
  20
  21
  22
  23
  24
  25
  年份  年份

  图5:通过Jeffreys散度衡量的恶意软件和良性样本的时间稳定性。

![图 5](articles/a79/images/a79-010.png)

  Fleiss' Kappa (均值)  随机机会 (κ = 0)
  强一致性 (κ = 0.8)  静态  基于图  动态
  0.35
  0.8
  0.3
### 6. 跨模态特征稳定性与分歧分析

**图 6:** 以标准差为误差棒的逐年 Fleiss' Kappa 值。  

![图 6](articles/a79/images/a79-011.png)
**图 7:** 基于静态、动态和图特征的逐年异议率比较。

![图 7](articles/a79/images/a79-012.png)

图特征的高 KS 散度与我们之前的结果一致,即基于图的模型在时间偏移下表现出更大的性能变异性。

### 6.2 跨模态与类别分布的特征稳定性

**设定。** 虽然 KS 分析衡量了整体协变量偏移,但我们进一步考察恶意软件样本与良性样本之间的特征稳定性是否存在差异。对于每种模态和类别,我们使用归一化直方图估计逐年特征分布,并通过 Jeffreys 散度 [37] 将每年与 2013 年参考分布进行比较:\( D_J(p, q) = D_{KL}(p \parallel q) + D_{KL}(q \parallel p) \)。  
Jeffreys 散度是对称且非负的,能够捕捉两个分布之间双向的差异。该散度按特征计算,并在所有特征上取平均值,从而为每个模态、类别和年份得到一个统计量 [21, 32]。在我们的分析中,每年都与固定的参考年份 2013 年进行比较,从而能够捕捉长期漂移和短期变化。通过分别评估恶意软件和良性样本的分布,这种设置能够更精确地刻画特定类别特征随时间的不稳定性。

**分析。** 图 5 展示了恶意软件和良性样本在静态、动态和图三种模态下 Jeffreys 散度的时间演化。对于恶意软件,所有模态在最初几年都表现出较低的散度,表明相对于 2013 年基线较为稳定。静态和动态特征保持相对稳定,而图特征在中期之后增加,表明随着恶意软件的演化,结构表示变得不那么稳定。良性样本表现出更强的漂移。静态和动态特征逐渐增加,表明存在中等程度分布变化,而图特征随时间距离急剧上升,并在所有模态中达到最高散度。这表明良性应用的结构随时间发生显著变化,可能反映了 API、框架和开发实践的变迁。总体而言,静态特征在两个类别中最为稳定,动态特征表现出中等漂移,而图表示展现出最强的时间演化,尤其是在良性分布中。

### 6.3 跨模态分歧分析

**设定。** 为了测试各模态是否随时间做出一致的预测,我们在 2013 年样本上训练三个 XGBoost 分类器(每个模态一个),并在 2014 年至 2025 年的逐年测试集上进行评估。我们使用 Fleiss' Kappa [26] 衡量模态间的一致性,将每个分类器视为一个独立的评分者。对于每个测试样本,我们将异议模态定义为预测结果与其他两个不同的模态,然后按模态和年份汇总异议率。所有实验重复三次,使用不同的随机种子,结果以均值±标准差报告。

**分析。** 图 6 显示,跨模态一致性在 2014 年最高(κ = 0.768),随后随时间下降,在 2024 年变为负值。这表明,对于近期样本,模态特定分类器之间的一致性低于随机预期。图 7 中的异议者分析识别出哪个模态最常与其他两个模态不一致。动态特征是分歧的主要来源,在 2024–2025 年约 30% 的样本中充当冲突模态,而静态和图分类器彼此之间保持更一致。这些结果表明,时间漂移破坏了单个特征空间和跨模态一致性。

## 7 跨模态的概念漂移自适应
### 实验设置  
我们在 McNdroid 上评估了两种近期自适应方法的概念漂移适应(CDA)能力:Chen 等人 [18] 和 CADE [86]。目标是评估现有 CDA 方法如何处理静态、动态、基于图以及融合表示上的时间漂移。  
我们遵循 Chen 等人 [18] 的主动学习框架,该框架在月度周期内以 50、100、200 和 400 个样本的标注预算进行模型自适应。在每个周期中,选取一部分测试样本进行标注,并重新训练模型以减轻漂移导致的性能下降。我们在正文中报告 400 样本预算的结果,较小预算的结果见附录 K。

### 分析  
表 3 显示,Chen 等人 [18] 在大多数设置下优于 CADE,但两种方法从 IID 到 NEAR 再到 FAR 的性能均显著下降。这表明现有 CDA 方法在长期多模态恶意软件漂移下仍存在局限。McNdroid 通过评估静态、动态、基于图和融合表示上的自适应能力暴露了这一局限——每种表示都表现出不同的漂移行为。例如,Chen 等人使用静态特征和特征融合时在 FAR 设置下性能相当,而 CADE 在所有模态上均出现崩溃,基于图的特征降至 6.31±1.36。这些结果凸显了需要能够适应特征分布演变以及跨模态关系变化的模态感知 CDA 方法。

---

## 8 讨论与局限

与单模态基准 [29, 32, 15, 5, 58] 不同,McNdroid 对齐了三种互补的 Android 恶意软件模态:静态特征、动态行为特征和基于图的结构特征。这使得我们能够控制分析在时间分布偏移下各模态如何独立和联合演化。我们的结果显示各模态性能显著下降,而多模态融合在多个长期设置下提升了鲁棒性,表明信号之间具有互补性而非冗余性。漂移分析进一步表明:基于图的特征表现出最强的时间发散性,特征重要性随时间变化,且模态特定分类器之间的一致性在后期年份下降。这些发现使 McNdroid 成为研究模态特定漂移、跨模态不一致性、恶意软件家族演化、解释漂移以及时间偏移下自适应的诊断基准。

McNdroid 也存在一些局限。首先,我们仅保留具有有效静态、动态和基于图表示的应用程序。这降低了覆盖率,但确保了样本级模态对齐,以实现公平的单模态和多模态评估。其次,与许多恶意软件数据集一样,McNdroid 依赖 VirusTotal 衍生的弱标签和 AVClass2 家族标签,尽管经过保守过滤,仍可能包含噪声。最后,McNdroid 采用了比某些实际部署环境更平衡的采样策略,以强调恶意软件家族多样性并确保各年份有足够的恶意样本。这可能会低估良性样本占主导的部署环境,但支持对多模态漂移、家族演化以及时间偏移下鲁棒性的受控评估。

---

9
9  结论

我们提出了 McNdroid,这是一个跨越 12 年的纵向多模态 Android 恶意软件基准测试。它能够系统性地分析在恶意软件行为、良性应用分布、恶意软件家族组成以及模态特定特征空间发生变化时,检测性能如何演变。我们的评估表明,长期的恶意软件演化会降低鲁棒性、改变特征分布、减少跨模态一致性、改变解释方式,并对自适应方法构成挑战。凭借广泛的时间覆盖、多样化的恶意软件家族以及对齐的多模态特征,McNdroid 为非平稳安全条件下鲁棒、可解释且自适应的恶意软件检测提供了一个可复现的基准测试。

参考文献
[1] Kevin Allix, Tegawendé F. Bissyandé, Jacques Klein, and Yves Le Traon. Androzoo: Collecting millions of android apps for the research community. In International Conference on Mining Software Repositories (MSR), 2016.
[2] Hyrum S Anderson and Phil Roth. EMBER: an open dataset for training static pe malware machine learning models. arXiv preprint, 2018.
[3] Simone Aonzo, Gabriel Claudiu Georgiu, Luca Verderame, and Alessio Merlo. Obfuscapk: An open-source black-box obfuscation tool for android apps. (SoftwareX), 2020.
[4] John Arevalo, Thamar Solorio, Manuel Montes-y Gómez, and Fabio A González. Gated multimodal units for information fusion. arXiv preprint, 2017.
[5] Daniel Arp, Michael Spreitzenbarth, Malte Hubner, Hugo Gascon, Konrad Rieck, and CERT Siemens. Drebin: Effective and explainable detection of android malware in your pocket. In Network and Distributed System Security Symposium (NDSS), 2014.
[6] Daniel Arp, Erwin Quiring, Feargus Pendlebury, Alexander Warnecke, Fabio Pierazzi, Christian Wressnegger, Lorenzo Cavallaro, and Konrad Rieck. Dos and don’ts of machine learning in computer security. In USENIX Security Symposium, 2022.
[7] Lucas Baier, Tim Schlör, Jakob Schöffer, and Niklas Kühl. Detecting concept drift with neural network model uncertainty. arXiv preprint arXiv:2107.01873, 2021.
[8] Gabriele Bavota, Mario Linares-Vasquez, Carlos Eduardo Bernal-Cardenas, Massimiliano Di Penta, Rocco Oliveto, and Denys Poshyvanyk. The impact of api change-and fault-proneness on the user ratings of android apps. IEEE Transactions on Software Engineering (TSE), 2014.
[9] Vance W Berger and YanYan Zhou. Kolmogorov–smirnov test: Overview. Wiley statsref: Statistics reference online, 2014.
[10] Said Yacine Boulahia, Abdenour Amamra, Mohamed Ridha Madi, and Said Daikh. Early, intermediate and late fusion strategies for robust deep learning-based multimodal action recognition. Machine Vision and Applications, 2021.
[11] Haipeng Cai. Assessing and improving malware detection sustainability through app evolution studies. ACM Transactions on Software Engineering and Methodology (TOSEM), 2020.
[12] Ricardo J. G. B. Campello, Davoud Moulavi, and Jörg Sander. Density-based clustering based on hierarchical density estimates. In Pacific-Asia Conference on Knowledge Discovery and Data Mining (PA-KDD), 2013.
[13] Santiago Castro, Devamanyu Hazarika, Verónica Pérez-Rosas, Roger Zimmermann, Rada Mihalcea, and Soujanya Poria. Towards multimodal sarcasm detection (an _obviously_ perfect paper). In Annual Meeting of the Association for Computational Linguistics (ACL), 2019.
[14] Bryant Chen, Wilka Carvalho, Nathalie Baracaldo, Heiko Ludwig, Benjamin Edwards, Taesung Lee, Ian Molloy, and Biplav Srivastava. Detecting backdoor attacks on deep neural networks by activation clustering. arXiv preprint arXiv:1811.03728, 2018.

10
[15] Han Chen, Hanchen Wang, Hongmei Chen, Ying Zhang, Lu Qin, 和 Wenjie Zhang. Higraph: 一个用于恶意软件分析的大规模层次图数据集. arXiv 预印本 arXiv:2509.02113, 2025.

[16] Tianqi Chen 和 Carlos Guestrin. Xgboost: 一个可扩展的树提升系统. 见于 ACM SIGKDD 国际知识发现与数据挖掘会议 (SIGKDD), 2016.

[17] Yizheng Chen, Shiqi Wang, Dongdong She, 和 Suman Jana. 关于训练鲁棒的 {PDF} 恶意软件分类器. 见于 USENIX 安全研讨会, 2020.

[18] Yizheng Chen, Zhoujie Ding, 和 David Wagner. 面向安卓恶意软件检测的持续学习. 见于 USENIX 安全研讨会, 2023.

[19] Theo Chow, Mario D’Onghia, Lorenz Linhardt, Zeliang Kan, Daniel Arp, Lorenzo Cavallaro, 和 Fabio Pierazzi. 突破超立方体:在时空漂移下重新评估基于机器学习的恶意软件检测. arXiv 预印本 arXiv:2506.23814, 2025.

[20] Anthony Desnos. Androguard: 安卓应用的逆向工程、恶意软件与良性软件分析. https://github.com/androguard/androguard, 2011.

[21] Marius Dragoi, Elena Burceanu, Emanuela Haller, Andrei Manolache, 和 Florin Brad. Anoshift: 一个用于无监督异常检测的分布漂移基准. 神经信息处理系统进展 (NeurIPS), 2022.

[22] William Enck, Peter Gilbert, Seungyeop Han, Vasant Tendulkar, Byung-Gon Chun, Landon P Cox, Jaeyeon Jung, Patrick McDaniel, 和 Anmol N Sheth. Taintdroid: 一个用于智能手机实时隐私监控的信息流跟踪系统. ACM 计算机系统汇刊 (TOCS), 2014.

[23] 欧盟网络安全局 (ENISA). 威胁态势. https://www.enisa.europa.eu/topics/cyber-threats/threat-landscape, 2025. URL https://www.enisa.europa.eu/topics/cyber-threats/threat-landscape. 访问于 2025-11-27.

[24] Mattia Fazzini, Qi Xin, 和 Alessandro Orso. 安卓应用的自动化 API 使用更新. 见于第 28 届 ACM SIGSOFT 国际软件测试与分析研讨会 (SIGSOFT), 2019.

[25] Tiantian Feng, Digbalay Bose, Tuo Zhang, Rajat Hebbar, Anil Ramakrishna, Rahul Gupta, Mi Zhang, Salman Avestimehr, 和 Shrikanth Narayanan. Fedmultimodal: 一个多模态联邦学习基准. 见于 ACM SIGKDD 国际知识发现与数据挖掘会议, 2023.

[26] Joseph L Fleiss. 测量多个评分者之间的名义尺度一致性. 美国心理学会心理学公报, 1971.

[27] Annalisa Franco, Antonio Magnani, 和 Dario Maio. 一种基于骨架和 RGB 数据的人体活动识别多模态方法. 模式识别快报, 2020.

[28] Scott Freitas, Yuxiao Dong, Joshua Neil, 和 Duen Horng Chau. 一个用于图表示学习的大规模数据库. 神经信息处理系统进展 (NeurIPS), 2021.

[29] Scott Freitas, Rahul Duggal, 和 Duen Horng Chau. Malnet: 一个恶意软件的大规模图像数据库. 见于 ACM 国际信息与知识管理会议 (CIKM), 2022.

[30] Cuiying Gao, Gaozhun Huang, Heng Li, Bang Wu, Yueming Wu, 和 Wei Yuan. 在挑战性环境下基于学习的安卓恶意软件检测器的综合研究. 见于 IEEE/ACM 国际软件工程会议 (ICSE), 2024.

[31] Will Hamilton, Zhitao Ying, 和 Jure Leskovec. 大规模图上的归纳表示学习. 神经信息处理系统进展 (NeurIPS), 2017.

11

[32] Md Ahsanul Haque, Ismail Hossain, Md Mahmuduzzaman Kamol, Md Jahangir Alam, Suresh Kumar Amalapuram, Sajedul Talukder, 和 Mohammad Saidur Rahman. LAMDA: 一个用于概念漂移分析的纵向安卓恶意软件基准. 见于国际学习表征会议 (ICLR), 2026.
[33] Md Kamrul Hasan, Wasifur Rahman, AmirAli Bagher Zadeh, Jianyuan Zhong, Md Iftekhar Tanveer, Louis-Philippe Morency, 和 Mohammed Ehsan Hoque. Ur-funny: 用于理解幽默的多模态语言数据集. 收录于《自然语言处理实证方法会议与国际自然语言处理联合会议》(EMNLP-IJCNLP), 2019.

[34] Ping He, Yifan Xia, Xuhong Zhang, 和 Shouling Ji. 零知识设定下针对基于机器学习的安卓恶意软件检测的高效查询攻击. 收录于《ACM SIGSAC计算机与通信安全会议》(CCS), 2023.

[35] Yiling He, Yiping Liu, Lei Wu, Ziqi Yang, Kui Ren, 和 Zhan Qin. Msdroid: 用于安卓恶意软件检测的恶意代码片段识别. 《IEEE可靠与安全计算汇刊》(TDSC), 2023.

[36] Shifu Hou, Yanfang Ye, Yangqiu Song, 和 Melih Abdulhayoglu. Hindroid: 基于结构化异构信息网络的智能安卓恶意软件检测系统. 收录于《ACM SIGKDD国际知识发现与数据挖掘会议》, 2017.

[37] Harold Jeffreys. 估计问题中先验概率的不变形式. 《伦敦皇家学会会刊 A 辑:数学与物理科学》, 1946.

[38] Alistair EW Johnson, Tom J Pollard, Lu Shen, Li-wei H Lehman, Mengling Feng, Mohammad Ghassemi, Benjamin Moody, Peter Szolovits, Leo Anthony Celi, 和 Roger G Mark. MIMIC-III,一个免费可用的重症监护数据库. 《科学数据》, 2016.

[39] Robert J Joyce, Gideon Miller, Phil Roth, Richard Zak, Elliott Zaresky-Williams, Hyrum Anderson, Edward Raff, 和 James Holt. EMBER2024——用于恶意软件分类器整体评估的基准数据集. arXiv 预印本 arXiv:2506.05074, 2025.

[40] Will Kay, Joao Carreira, Karen Simonyan, Brian Zhang, Chloe Hillier, Sudheendra Vijay- narasimhan, Fabio Viola, Tim Green, Trevor Back, Paul Natsev, 等. Kinetics 人体动作视频数据集. arXiv 预印本 arXiv:1705.06950, 2017.

[41] Guolin Ke, Qi Meng, Thomas Finley, Taifeng Wang, Wei Chen, Weidong Ma, Qiwei Ye, 和 Tie-Yan Liu. LightGBM: 一种高效的梯度提升决策树. 《神经信息处理系统进展》(NeurIPS), 2017.

[42] TaeGuen Kim, BooJoong Kang, Mina Rho, Sakir Sezer, 和 Eul Gyu Im. 一种利用多种特征进行安卓恶意软件检测的多模态深度学习方法. 《IEEE信息取证与安全汇刊》(TIFS), 2018.

[43] Brian Kondracki, Babak Amin Azad, Najmeh Miramirkhani, 和 Nick Nikiforakis. 细节决定成败:针对安卓沙箱的环境感知规避. 收录于《网络与分布式系统安全研讨会》(NDSS), 2022.

[44] Sean Kulinski, Saurabh Bagchi, 和 David I Inouye. 特征偏移检测:通过条件分布测试定位发生偏移的特征. 《神经信息处理系统进展》(NeurIPS), 2020.

[45] Ravie Lakshmanan. DarkGate 恶意软件利用 Samba 文件共享进行短期活动. 《黑客新闻》, 2024. URL: https://thehackernews.com/2024/07/darkgate-malware-exploits-samba-file.html.

[46] Arash Habibi Lashkari, Andi Fitriah A Kadir, Laya Taheri, 和 Ali A Ghorbani. 迈向开发系统化方法以生成基准安卓恶意软件数据集及分类. 收录于《2018年国际卡纳汉安全技术会议》(ICCST), 2018.

12
[47] Michelle A Lee, Brent Yi, Roberto Martín-Martín, Silvio Savarese, 和 Jeannette Bohg. 基于可微滤波器的多模态传感器融合. 见:2020年IEEE/RSJ智能机器人与系统国际会议(IROS). IEEE, 2020.

[48] Michelle A Lee, Yuke Zhu, Peter Zachares, Matthew Tan, Krishnan Srinivasan, Silvio Savarese, Li Fei-Fei, Animesh Garg, 和 Jeannette Bohg. 理解视觉与触觉:面向接触密集型任务的多模态表示学习. IEEE 机器人学汇刊(T-RO), 2020.

[49] Tao Lei, Zhan Qin, Zhibo Wang, Qi Li, 和 Dengpan Ye. Evedroid:面向物联网设备的、针对模型退化的事件感知型安卓恶意软件检测. IEEE 物联网期刊(IoT-J), 2019.

[50] Luis A Leiva, Asutosh Hota, 和 Antti Oulasvirta. Enrico:面向移动UI设计主题建模的数据集. 见:移动设备与服务人机交互国际会议, 2020.

[51] Adrian Shuai Li, Arun Iyengar, Ashish Kundu, 和 Elisa Bertino. 再探Windows恶意软件检测中的概念漂移:以最少样本适应真实漂移恶意软件. 见:网络与分布式系统安全研讨会(NDSS), 2025.

[52] Heng Li, Shiyao Zhou, Wei Yuan, Xiapu Luo, Cuiying Gao, 和 Shuiyan Chen. 面向对抗样本攻击的鲁棒安卓恶意软件检测. 见:万维网会议(WWW), 2021.

[53] Paul Pu Liang, Yiwei Lyu, Xiang Fan, Zetian Wu, Yun Cheng, Jason Wu, Leslie Chen, Peter Wu, Michelle A Lee, Yuke Zhu, 等. Multibench:面向多模态表示学习的多尺度基准. 神经信息处理系统进展(NeurIPS), 2021.

[54] Paul Pu Liang, Yiwei Lyu, Xiang Fan, Arav Agarwal, Yun Cheng, Louis-Philippe Morency, 和 Ruslan Salakhutdinov. Multizoo 与 Multibench:面向多模态深度学习的标准化工具包. 机器学习研究期刊, 2023.

[55] Jiahao Liu, Jun Zeng, Fabio Pierazzi, Ziqi Yang, Lorenzo Cavallaro, 和 Zhenkai Liang. 揭示基于机器学习的安卓恶意软件检测的关键. ACM 软件工程与方法论汇刊(TOSEM), 2026.

[56] Scott M Lundberg 和 Su-In Lee. 一种解释模型预测的统一方法. 见:神经信息处理系统进展(NeurIPS), 2017.

[57] Samaneh Mahdavifar, Andi Fitriah Abdul Kadir, Rasool Fatemi, Dima Alhadidi, 和 Ali A Ghorbani. 使用半监督深度学习的动态安卓恶意软件类别分类. 见:2020年IEEE可靠、自主与安全计算国际会议、普适智能与计算国际会议、云计算与大数据计算国际会议、网络科学与技术大会(DASC/PiCom/CBDCom/CyberSciTech), 2020.

[58] Enrico Mariconti, Lucky Onwuzurike, Panagiotis Andriotis, Emiliano De Cristofaro, Gianluca Ross, 和 Gianluca Stringhini. Mamadroid:通过构建行为模型的马尔可夫链检测安卓恶意软件. 见:网络与分布式系统安全研讨会(NDSS), 2017.

[59] Dung Thuy Nguyen, Ngoc N Tran, Taylor T Johnson, 和 Kevin Leach. PBP:面向恶意软件分类器的训练后后门净化. arXiv 预印本 arXiv:2412.03441, 2024.

[60] Fernando Ortega 和 Vishnu Pratapagiri. 你的移动应用,他们的游乐场:虚拟化的阴暗面, 2025. URL https://zimperium.com/blog/your-mobile-app-their-playground-the-dark-side-of-the-virtualization.

[61] Jimin Park, AHyun Ji, Minji Park, Mohammad Saidur Rahman, 和 Se Eun Oh. MalCL:利用基于GAN的生成式回放应对恶意软件分类中的灾难性遗忘. 见:AAAI人工智能会议, 2025.

[62] Feargus Pendlebury, Fabio Pierazzi, Roberto Jordaney, Johannes Kinder, 和 Lorenzo Cavallaro. TESSERACT:消除跨时空恶意软件分类中的实验偏差. 见:USENIX安全研讨会, 2019.

13
[63] Juan-Manuel Pérez-Rúa, Valentin Vielzeuf, Stéphane Pateux, Moez Baccouche, 和 Frédéric Jurie. Mfas: 多模态融合架构搜索. 见于 IEEE/CVF 计算机视觉与模式识别会议研讨会 (CVPRW), 2019.

[64] Mohammad Saidur Rahman, Scott E. Coull, 和 Matthew Wright. 关于持续学习在恶意软件分类中的局限性. 见于终身学习智能体会议 (CoLLAs), 2022.

[65] Mohammad Saidur Rahman, Scott Coull, Qi Yu, 和 Matthew Wright. MADAR: 基于分布感知回放的恶意软件分析高效持续学习. 见于信息安全应用机器学习会议 (CAMLIS), 2025.

[66] Vaibhav Rastogi, Yan Chen, 和 Xuxian Jiang. Droidchameleon: 评估安卓反恶意软件对变换攻击的防御能力. 见于 ACM SIGSAC 计算机与通信安全会议 (CCS), 2013.

[67] David Rolnick, Arun Ahuja, Jonathan Schwarz, Timothy Lillicrap, 和 Gregory Wayne. 持续学习的经验回放. 见于神经信息处理系统大会 (NeurIPS), 2019.

[68] Silvia Sebastián 和 Juan Caballero. Avclass2: 从杀毒软件标签中大规模提取恶意软件标签. 见于年度计算机安全应用会议 (ACSAC), 2020.

[69] PV Shijo 和 AJPCS Salim. 用于恶意软件检测的集成静态与动态分析. Procedia 计算机科学, 2015.

[70] Hossein Shokouhinejad, Roozbeh Razavi-Far, Hesamodin Mohammadian, Mahdi Rabbani, Samuel Ansong, Griffin Higgins, 和 Ali A Ghorbani. 恶意软件检测的最新进展:图学习与可解释性. arXiv 预印本 arXiv:2502.10556, 2025.

[71] Nedim Šrndic 和 Pavel Laskov. 基于层次文档结构的恶意 PDF 文件检测. 见于网络与分布式系统安全研讨会 (NDSS), 2013.

[72] Kimberly Tam, Salahuddin J Khan, Aristide Fattori, 和 Lorenzo Cavallaro. Copperdroid: 安卓恶意软件行为的自动重构. 见于网络与分布式系统安全研讨会 (NDSS), 2015.

[73] Gido M van de Ven, Nicholas Soures, 和 Dhireesha Kudithipudi. 持续学习与灾难性遗忘. arXiv 预印本 arXiv:2403.05175, 2024.

[74] Valentin Vielzeuf, Alexis Lechervy, Stéphane Pateux, 和 Frédéric Jurie. Centralnet: 一种用于多模态融合的多层方法. 见于欧洲计算机视觉会议 (ECCV) 研讨会, 2018.

[75] Virustotal. VirusTotal — virustotal.com. https://www.virustotal.com/gui/intelligence-overview. [访问日期 2025-10-21].

[76] VirusTotal. VirusTotal – 统计数据, 2025. https://www.virustotal.com/gui/stats.

[77] Kilian Weinberger, Anirban Dasgupta, John Langford, Alex Smola, 和 Josh Attenberg. 用于大规模多任务学习的特征哈希. 见于国际机器学习大会 (ICML), 2009.

[78] Bozhi Wu, Sen Chen, Cuiyun Gao, Lingling Fan, Yang Liu, Weiping Wen, 和 Michael R. Lyu. 为什么安卓应用被归类为恶意软件:迈向恶意软件分类解释. ACM 软件工程与方法论汇刊 (TOSEM), 2021.

[79] Yueming Wu, Xiaodi Li, Deqing Zou, Wei Yang, Xin Zhang, 和 Hai Jin. Malscan: 基于社交网络中心性分析的快速全市场移动恶意软件扫描. 见于 IEEE/ACM 国际自动化软件工程会议 (ASE). IEEE, 2019.

[80] Yueming Wu, Deqing Zou, Wei Yang, Xiang Li, 和 Hai Jin. Homdroid: 通过社交网络同质性分析检测安卓隐蔽恶意软件. 见于第 30 届 ACM SIGSOFT 国际软件测试与分析研讨会 (ISSTA), 2021.

14
[81] Yunyang Xiong, Zhanpeng Zeng, Rudrasis Chakraborty, Mingxing Tan, Glenn Fung, Yin Li, 和 Vikas Singh. Nyströmformer: 一种基于 Nyström 的自注意力近似算法. 载于 AAAI 人工智能会议 (AAAI), 2021.
[82] Haichuan Xu, Mingxuan Yao, Runze Zhang, Mohamed Moustafa Dawoud, Jeman Park, 和 Brendan Saltaformaggio. {DVa}: 从安卓无障碍恶意软件中提取受害者和滥用向量. 载于 USENIX 安全研讨会, 2024.
[83] Jiayun Xu, Yingjiu Li, Robert H. Deng, 和 Ke Xu. Sdac: 一种基于语义距离的 API 聚类的安卓恶意软件检测慢老化解决方案. IEEE 可靠与安全计算汇刊 (TDSC).
[84] Lok-Kwong Yan 和 Heng Yin. Droidscope: 无缝重建操作系统和 Dalvik 语义视图以进行动态安卓恶意软件分析. 载于 USENIX 安全研讨会, 2012.
[85] Guowei Yang, Jeffrey Jones, Austin Moninger, 和 Meiru Che. 安卓操作系统更新如何影响应用? 载于国际移动软件工程与系统会议 (MOBILESoft), 2018.
[86] Limin Yang, Wenbo Guo, Qingying Hao, Arridhana Ciptadi, Ali Ahmadzadeh, Xinyu Xing, 和 Gang Wang. CADE: 检测并解释安全应用中的概念漂移样本. 载于 USENIX 安全研讨会, 2021.
[87] Amir Zadeh, Rowan Zellers, Eli Pincus, 和 Louis-Philippe Morency. Mosi: 在线观点视频中情感强度与主观性分析的多模态语料库. arXiv 预印本 arXiv:1606.06259, 2016.
[88] AmirAli Bagher Zadeh, Paul Pu Liang, Soujanya Poria, Erik Cambria, 和 Louis-Philippe Morency. 野外多模态语言分析: Cmu-mosei 数据集与可解释动态融合图. 载于计算语言学协会年会 (ACL), 2018.
[89] Sanfeng Zhang, Heng Su, Hongxian Liu, 和 Wang Yang. Mpdroid: 一种结合静态与动态特征的多模态预训练安卓恶意软件检测方法. 计算机与安全, 2025.
[90] Xiaohan Zhang, Yuan Zhang, Ming Zhong, Daizong Ding, Yinzhi Cao, Yukun Zhang, Mi Zhang, 和 Min Yang. 利用 API 语义增强最先进分类器以检测演化的安卓恶意软件. 载于 ACM SIGSAC 计算机与通信安全会议 (CCS), 2020.
[91] Kaifa Zhao, Hao Zhou, Yulin Zhu, Xian Zhan, Kai Zhou, Jianfeng Li, Le Yu, Wei Yuan, 和 Xiapu Luo. 针对基于图的安卓恶意软件检测的结构性攻击. 载于 ACM SIGSAC 计算机与通信安全会议 (CCS), 2021.
[92] Dali Zhu, Tong Xi, Pengfei Jing, Di Wu, Qing Xia, 和 Yiming Zhang. 一种针对安卓应用的透明多模态恶意软件检测方法. 载于 ACM 建模、分析与仿真无线与移动系统会议 (MSWIM), 2019.

15

附录概览
以下附录提供了更多信息:

• A 数据集统计信息
• B 与先前多模态数据集的比较
• C 激励性案例研究:近期 GodFather 变种
• D 模型描述
• E 多模态融合策略
• F 扩展的时间结果
• G 特征空间可视化
• H 各模态的特征重要性
• I 对缺失模态的敏感性
• J 标签漂移下的预测不确定性
• K 额外的概念漂移适应结果
• L 无监督家族结构分析
• M 在 McNdroid 上的持续学习
• N 恶意软件家族时间稳定性
• O 计算资源
• P 更广泛的影响
• Q 数据集文档
A 数据集统计

表4总结了数据集的时间组成,按年份报告了恶意软件和良性样本的数量,以及家族层面的统计信息。总体而言,该数据集在类别分布和家族多样性方面均表现出显著的年度变化,反映了Android恶意软件生态系统的演变特性。早期年份(例如2013–2014年)的家族多样性适中,而后期年份(例如2019–2022年)中不同恶意软件家族的数量显著增加,表明行为异质性更高。新观察到的家族数量在不同年份间也存在显著差异,突显了此前未见恶意软件变种快速涌现的时期。

该数据集的一个显著特征是单例家族(即在给定年份内仅由一个样本代表的家族)所占比例很大,这表明恶意软件呈现长尾分布。这反映了存在许多罕见或短命的变种,这是现实世界恶意软件动态中的常见现象[45]。相比之下,标记为“未知”的样本数量相对较少,表明家族标记过程总体上是可靠的。

表5提供了对十个最流行恶意软件家族时间动态的细粒度视图。该分布揭示了家族主导地位的强烈时间变化:某些家族(例如dowgin、airpush、kuguo)在早期年份较为突出,而其他家族则随时间出现短暂的峰值或逐渐下降。这种非平稳行为突显了家族层面存在概念漂移,即恶意软件家族的相对流行度在不同年份间发生显著变化。这种动态强调了在随时间演变的条件(而非假设静态数据分布)下评估模型的重要性。

B McNdroid与先前多模态数据集的比较

表6突出了现有用于研究时间多模态泛化的多模态数据集的局限性。先前的基准测试涵盖了不同领域,包括情感计算、医疗保健、机器人技术、金融、人机交互、多媒体和网络安全。然而,它们的评估任务主要是传统的分布内预测问题,例如讽刺检测,

[来源页 17]
表4:按年份划分的恶意软件和良性样本分布,以及对应的恶意软件家族数量。
  年份  恶意软件  良性样本  有效家族  新家族  单例家族  未知
  2013  38,324  58,226  230  230  1,411  27
  2014  37,061  77,108  227  94  1,950  322
  2016  30,683  39,516  350  159  4,545  154
  2017  19,781  48,620  202  87  8,894  1,068
  2018  34,254  45,688  345  132  19,059  1,182
  2019  46,553  32,578  624  261  18,370  21
  2020  41,086  25,164  558  123  25,919  14
  2021  24,727  28,707  286  50  19,626  16
  2022  44,133  36,649  641  159  24,558  3
  2023  5,526  40,220  199  31  3,992  15
  2024  760  54,869  61  14  604  0
  2025  612  48,010  73  14  347  2

表5:按总样本数排序的前10个恶意软件家族(排除良性、未知和单例样本)的逐年分布。
  年份  dowgin  airpush  kuguo  smsreg  dnotua  gappusin  revmob  leadbolt  adwo  youmi
  2013  6,839  5,615  5,295  1,041  2  3,247  296  1,807  2,822  1,004
  2014  11,824 ↑  4,135 ↓  3,304 ↓  1,358 ↑  5↑  931 ↓  2,391 ↑  2,040 ↑  606 ↓  853 ↓
  2016  2,259 ↓  2,227 ↓  4,025 ↑  1,089 ↓  35 ↑  1,659 ↑  1,869 ↓  930 ↓  947 ↑  1,168 ↑
  2017  32 ↓  1,151 ↓  3↓  67 ↓  3,547 ↑  3↓  281 ↓  373 ↓  6↓  34 ↓
  2018  17 ↓  1,178 ↑  8↑  142 ↑  5,053 ↑  5↑  170 ↓  527 ↑  6  35 ↑
  2019  980 ↑  988 ↓  679 ↑  5,069 ↑  451 ↓  676 ↑  1,552 ↑  464 ↓  402 ↑  321 ↑
  2020  619 ↓  522 ↓  533 ↓  2,245 ↓  616 ↑  303 ↓  67 ↓  137 ↓  123 ↓  347 ↑
  2021  100 ↓  101 ↓  118 ↓  538 ↓  85 ↓  118 ↓  48 ↓  55 ↓  39 ↓  96 ↓
  2022  570 ↑  159 ↑  774 ↑  2,874 ↑  772 ↑  336 ↑  43 ↓  62 ↑  96 ↑  372 ↑
  2023  54 ↓  50 ↓  33 ↓  132 ↓  7↓  48 ↓  22 ↓  18 ↓  30 ↓  48 ↓
  2024  0↓  3↓  0↓  7↓  1↓  0↓  0↓  0↓  0↓  0↓
  2025  0  6↑  0  5↓  0↓  0  0  2↑  0  0
情感与情绪识别、死亡率和ICD-9代码预测、物体/接触/机器人姿态估计、股票价格与波动率预测、界面理解、动作识别、电影类型分类、数字识别以及恶意软件分类。这些数据集对于研究多模态融合和表示学习很有价值,但它们并非设计用于评估模型老化、概念漂移或在自然演化的部署条件下的分布偏移。

McNdroid 通过将多模态基准测试扩展到 Android 恶意软件演化领域,解决了这些局限性。与表 6 中的先前数据集不同,McNdroid 提供了对齐的静态、动态和图结构表示,以及按时间顺序排列的任务,用于恶意软件检测、家族分类、时间泛化、模型老化、概念漂移检测、分布偏移分析以及家族内/家族间偏移分析。

C  动机案例研究:近期 GodFather 变种

我们使用 Zimperium zLabs [60] 报告的近期基于虚拟化的 GodFather Android 恶意软件作为外部动机案例研究,而非本文贡献的一部分。该活动凸显了为何 Android 恶意软件检测受益于多模态表示。与传统的基于覆盖层的银行恶意软件 [82] 不同,近期的 GodFather 变种在攻击者控制的虚拟化环境中执行合法的银行和加密货币应用程序。这保留了原始应用程序的外观,同时允许恶意软件拦截用户输入、改变运行时行为并窃取敏感信息。

这种设计在三种模态上揭示了互补的证据。静态的 Drebin 类特征揭示了声明的攻击面,包括可疑权限、无障碍服务声明、清单组件、编码的配置字符串、嵌入的有效载荷、目标包名、C2 指示器以及虚拟化或钩子痕迹。然而,静态分析因反分析技术(如 APK 打包操作、JADX 阻塞字段、清单

[来源页 18]
表 6:不同应用领域的代表性多模态数据集。
 领域  数据集  模态/数据类型  样本数  预测任务
 网络安全  McNdroid (我们的)  静态、动态和图结构  858,859  恶意软件检测、时间泛化、概念漂移检测、分布偏移分析、家族内偏移、家族间偏移和家族分类
  MalNet [29, 28]  图结构、节点特征  1,262,024  恶意软件检测和分类
 情感计算  MUSTARD [13]  文本、视频、音频  690  讽刺检测
  CMU-MOSI [87]  文本、视频、音频  2,199  情感分析
  UR-FUNNY [33]  文本、视频、音频  16,514  幽默检测
  CMU-MOSEI [88]  文本、视频、音频  22,777  情感与情绪识别
 医疗保健  MIMIC [38]  时间序列、表格数据  36,212  死亡率和 ICD-9 代码预测
 机器人学  MuJoCo Push [47]  图像、力、本体感觉  37,990  物体姿态估计
  Vision&Touch [48]  图像、力、本体感觉  147,000  接触和机器人姿态估计
 金融  Stocks-F&B [53]  时间序列金融指标  5,218  股票价格和波动率预测
  Stocks-Health [53]  时间序列金融指标  5,218  股票价格和波动率预测
  Stocks-Tech [53]  时间序列金融指标  5,218  股票价格和波动率预测
 人机交互  Enrico [50]  图像、结构化布局  1,460  界面设计理解
 多媒体  Kinetics400-S [40]  视频、音频、光流  2,624  人类动作识别
  MM-IMDb [4]  文本、图像  25,959  电影类型分类
  AV-MNIST [74]  图像、音频  70,000  数字分类
  Kinetics400-L [40]  视频、音频、光流  306,245  人类动作识别
静态混淆与动态逻辑移位。动态分析捕获了已执行的攻击工作流,包括无障碍服务滥用、虚拟化应用启动、用户重定向、运行时挂钩、C2通信、载荷下载、凭证拦截以及远程控制行为。然而,当行为依赖于目标应用、已授予权限、实时C2基础设施、区域条件、延迟执行或攻击者发出的命令时,这些追踪可能不完整。基于图的特征通过建模主机恶意软件、无障碍服务、虚拟容器、代理活动管理器、挂钩框架、C2处理程序、目标应用拦截器以及敏感源到汇路径之间的协调方式,提供了缺失的结构性视图。

因此,GodFather案例证明了单一模态检测的脆弱性。静态特征描述了存在哪些可疑能力,动态特征描述了运行时观察到了哪些行为,而基于图的特征描述了恶意组件是如何组织的。它们的融合为检测在混淆、沙箱逃逸和模块化攻击设计下的高级Android银行恶意软件提供了更完整且可解释的表示。

D 模型描述

多层感知机(MLP)。MLP模型实现为一个用于恶意软件分类的四层全连接神经网络,改编自先前的工作[64, 65]。隐藏层的维度分别为1024、512、256和128。每个隐藏层之后依次进行批归一化、ReLU激活和丢弃率为0.5的Dropout。对于二分类,最终分类器由一个线性层后接Sigmoid激活函数组成;而对于多分类,则使用一个线性输出层。该模型使用Adam优化器进行训练,学习率为0.001,批量大小为512。

LightGBM。除了MLP,我们还采用LightGBM41进行二分类和多分类。该模型使用最多5000个估计器和0.02的学习率进行训练。每棵树最多允许256个叶子节点,以提供足够的模型容量。为了减轻过拟合,我们对行和特征均应用80%的子采样,并结合L1和L2正则化。基于验证性能使用早停法,如果在100轮内没有观察到改进,则停止训练。对于二分类,使用曲线下面积(AUC)指标;而对于多分类,则使用多分类对数损失。这些配置遵循了先前恶意软件检测工作(如EMBER[2]和TESSERACT[62])的标准实践。

XGBoost。XGBoost模型配置为最大树深度12,学习率0.05。我们使用基于直方图的树构建方法,并采用GPU加速以实现高效训练。目标函数对于二分类是二元逻辑损失,对于多分类是软概率输出[16]。该模型训练最多3000轮提升迭代,并通过行和特征子采样进行额外的正则化。

支持向量机(SVM)。使用LinearSVC实现线性支持向量机。该模型训练时最大迭代次数为20,000次,容差为10−3[18]。为了获得基于排序的评估指标所需的概率输出,分类器

18
[Source page 19]
使用带有 sigmoid 校准的 CalibratedClassifierCV 进行校准。在流水线中应用 MaxAbsScaler,以确保与高维稀疏特征的兼容性。

**DetectBERT。** DetectBERT 实现为一个轻量级基于 Transformer 的恶意软件分类模型。输入特征向量首先通过一个全连接层投影到隐藏表示中,随后添加一个可学习的 [CLS] 标记。生成的序列由两个堆叠的 Transformer 层处理,这些层利用基于 Nyström 的自注意力机制 [81],并包含残差连接和 LayerNorm。该模型支持多种聚合策略,包括基于 [CLS] 的表示、求和、平均以及随机标记选择。最终的表示通过一个线性分类头输出。

**基于 Transformer 的模型。** 我们利用一个基于 Vision Transformer (ViT) 的模型,该模型适用于使用静态特征向量进行恶意软件分类 [32]。每个输入样本通过一个线性嵌入层投影到一个隐藏维度的标记中。一个可学习的 [CLS] 标记被前置,并添加位置嵌入。生成的序列通过一组 Transformer 编码器块进行处理,每个块包含 LayerNorm、多头自注意力以及一个带有 GELU 激活函数和残差连接的前馈网络。最终的 [CLS] 表示通过一个 LayerNorm 和线性输出层用于分类,支持二分类和细粒度的多分类恶意软件分类。

### E 多模态融合策略

我们考虑了四种模型级策略来整合三种恶意软件特征模态:静态特征、基于图的特征和动态特征。前三种策略在融合的特征空间或预测分数上使用传统分类器,而第四种策略学习模态特定的嵌入,并通过注意力显式建模跨模态交互。

#### E.1 成对特征融合

成对融合评估两个模态在联合建模时是否提供互补信息。对于每个模态对 (m_i, m_j),相应的特征向量被拼接成一个单一的输入表示:x^{(i,j)} = [x^{(i)} ∥ x^{(j)}]。我们为静态+动态、静态+基于图、动态+基于图实例化了成对融合,在每个拼接的特征空间上训练一个独立的分类器。这提供了一种受控的方式来评估两个模态之间的互补信息,而无需同时使用所有三个模态。选定的特征被水平堆叠,分类器在融合表示上进行拟合。

#### E.2 晚期融合

晚期融合在决策层面组合模态,通过为每个模态训练一个基分类器,并将其预测概率拼接成一个三维的元表示:
  z = [p_静态, p_基于图, p_动态]。
然后,一个堆叠器在折叠外预测上进行训练,这防止了对膨胀的样本内分数的依赖。在测试时,它将三个模态的概率映射到最终预测。

#### E.3 交叉注意力融合

交叉注意力融合用一个学习到的表示级交互机制 [42] 取代了直接的特征拼接。每个模态首先由一个 MLP 编码器 [64] 处理:h_m = E_m(x^{(m)}),其中 E_m 表示模态 m 的特定编码器,h_m 是相应的密集模态标记。静态、基于图和动态模态通过独立的、由线性变换、归一化、非线性激活和 Dropout 组成的前馈编码器投影到一个共享的潜在空间中。一个学习到的模态嵌入被添加到每个投影标记中,以在共享表示空间中保留模态身份。
融合模块执行定向交叉注意力。每个模态标记作为查询,并关注其他两个模态标记作为键和值:
  h̃_静态 = Attn_静态(h_静态, [h_基于图, h_动态]),

  19
表 7:基于 F1 分数的跨时间划分多模态策略对比。
划分  模型  静态+动态  静态+GML  动态+基于图  晚期融合  特征融合  交叉注意力
  MLP  89.3±8.3  83.9±6.7  80.6±11.6  90.7±7.8  84.2±9.3  –
  LightGBM  90.6±8.7  91.9±7.4  91.4±7.2  92.6±6.4  91.6±7.6  –
  XGBoost  90.7±8.9  92.1±7.1  91.5±7.2  91.7±6.6  91.6±7.8  –
 IID  SVM  89.8±7.6  89.5±8.9  87.1±8.7  90.5±7.0  89.2±9.4  –
  DetectBERT  89.4±7.9  89.9±5.7  87.1±7.2  90.7±8.3  89.9±5.6  –
  ViT  89.0±8.2  91.0±5.8  87.6±6.9  90.5±7.9  90.0±6.3  –
  交叉注意力  –  –  –  –  –  90.0±8.6
  MLP  42.6±37.5  31.4±41.9  29.5±25.9  41.5±38.7  30.1±37.2  –
  LightGBM  39.7±40.5  39.5±44.2  36.9±39.5  36.5±42.9  39.4±42.8  –
  XGBoost  39.2±39.6  39.4±42.5  37.3±37.6  39.5±40.2  39.6±41.5  –
 NEAR  SVM  46.2±37.7  39.3±39.8  33.3±35.4  41.3±42.3  39.3±41.2  –
  DetectBERT  44.0±34.5  36.1±43.8  41.1±36.1  42.8±41.7  38.8±42.1  –
  ViT  44.8±38.5  36.4±42.6  39.5±36.3  41.9±41.1  38.6±44.1  –
  交叉注意力  –  –  –  –  –  40.8±40.7
  MLP  28.2±18.2  15.6±13.1  15.0±11.2  29.0±22.5  20.3±16.0  –
  LightGBM  37.7±27.3  48.0±29.0  41.3±21.6  31.9±17.1  45.4±30.4  –
  XGBoost  33.2±22.4  42.7±27.5  27.2±20.2  33.6±20.3  42.0±30.3  –
 FAR  SVM  41.6±23.5  34.1±19.2  29.5±18.0  31.8±20.4  40.2±22.6  –
  DetectBERT  36.7±23.6  38.1±27.1  27.9±19.6  28.7±21.7  35.3±24.2  –
  ViT  34.2±21.7  43.4±27.9  25.6±16.1  31.1±18.9  33.7±21.6  –
  交叉注意力  –  –  –  –  –  33.0±19.9

  h̃基于图 = Attn基于图 (h基于图 , [h静态 , h动态 ]),

  h̃动态 = Attn动态 (h动态 , [h静态 , h基于图 ]).
这种设计允许每个模态在保持自身查询特定表示的同时,有选择地融入来自其他模态的互补证据。经过注意力处理的上下文通过残差连接与原始模态令牌结合,然后进行归一化。最终得到的三个模态特定表示被拼接起来,形成最终的融合表示,该表示在传递给分类器之前会再次进行归一化。

F 扩展时间结果
表 7 和表 8 报告了所有多模态融合策略在 IID、NEAR 和 FAR 时间划分下的完整 F1 分数和 ROC-AUC 结果。主论文中分析了这些结果的一个子集;在此,我们提供完整的模型和指标级别对比。在 IID 评估下,多模态方法均取得了稳定的强性能,表明当测试分布与训练分布在时间上接近时,所有模态组合都是有效的。相比之下,在 NEAR 和 FAR 划分下,性能显著下降。在融合策略中,静态+基于图的方法在长期漂移下提供了最明显的增益,为多个模型系列(包括 LightGBM、XGBoost、DetectBERT 和 ViT)取得了最强的 FAR F1 分数。然而,这一趋势并非普遍适用,因为静态+动态和晚期融合对于特定分类器仍具有竞争力。这些结果表明,多模态融合利用了来自静态、动态和基于图的表示的互补信息,但其有效性取决于模态配对和下游模型。
G 特征空间可视化

我们使用 UMAP 可视化来评估所学表示在跨年份和跨模态上的类别级组织情况。对于每种模态,我们使用 2013 年的样本训练一个 MLP,并从该固定模型(基于 2013 年训练)中提取每个年份特定测试集的 128 维倒数第二层嵌入。为了获得一致的可视化空间,我们在 2013 年训练嵌入上拟合保留 50 个主成分的 PCA,随后进行 UMAP,并将得到的固定 PCA–UMAP 变换应用于所有测试样本。这种参考固定的协议避免了为每一年单独拟合可视化,确保观察到的逐年恶意软件-良性样本的重叠、分离和密度模式是在源年份模型诱导的公共表示空间中测量的。这些结果表明,时间漂移对不同模态的影响不同,这激发了在模态特定分布偏移下进行多模态评估的必要性。它们还指出了未来工作的一个有前景的方向:如 APIGraph [90] 所探索的,将语义 API 相似性纳入基于图的表示中,以提高对 API 级别和框架级别演化的鲁棒性。

20

[来源页 21]
表 8:跨时间划分的多模态策略比较(使用 ROC-AUC)。
划分  模型  静态 + 动态  静态 + 基于图  动态 + 基于图  后期融合  特征融合  交叉注意力
  MLP  97.3±2.4  95.9±2.0  93.4±4.3  98.3±1.4  95.8±2.9  –
  LightGBM  98.3±1.8  98.7±1.2  98.1±1.9  98.7±1.2  98.6±1.4  –
  XGBoost  98.1±2.0  98.8±1.1  98.0±2.1  97.8±2.0  98.5±1.6  –
 IID  SVM  97.0±2.8  96.4±3.8  95.5±3.8  98.1±1.3  96.3±4.0  –
  DetectBERT  96.3±3.4  96.1±3.5  94.5±4.3  98.1±1.8  95.6±3.7  –
  ViT  97.4±2.2  97.9±1.4  95.3±3.6  98.2±1.5  96.7±2.7  –
  交叉注意力  –  –  –  –  –  97.8±2.1
  MLP  77.9±18.9  66.0±26.6  66.0±17.0  80.0±16.7  64.4±22.5  –
  LightGBM  78.9±20.7  73.9±28.3  86.1±7.9  82.4±16.0  80.7±18.9  –
  XGBoost  81.1±17.0  79.3±20.8  83.3±11.3  80.8±13.4  81.7±17.4  –
 NEAR  SVM  78.0±17.1  75.3±16.0  78.8±8.5  79.1±17.8  77.5±14.4  –
  DetectBERT  78.2±16.2  82.4±7.8  80.1±8.2  80.7±16.9  82.6±7.9  –
  ViT  80.8±14.0  74.6±23.0  72.7±11.4  77.9±19.8  76.6±16.3  –
  交叉注意力  –  –  –  –  –  73.1±25.9
  MLP  76.7±10.1  72.8±10.3  69.1±6.8  79.3±13.1  69.8±10.8  –
  LightGBM  79.7±15.7  79.1±19.2  82.0±14.1  81.9±14.3  80.9±17.1  –
  XGBoost  80.1±14.6  80.3±17.4  77.6±14.5  79.6±13.8  80.1±16.8  –
 FAR  SVM  79.8±11.0  83.6±11.9  82.7±9.2  82.8±11.1  83.7±11.9  –
  DetectBERT  75.9±12.4  84.0±12.8  71.5±9.1  79.9±12.9  77.0±9.2  –
  ViT  76.6±9.8  69.2±17.4  56.1±5.5  79.1±13.4  62.6±6.2  –
  交叉注意力  –  –  –  –  –  75.6±13.7

30 类  30 类  30 类  30 类  30 类  30 类
良性  良性  良性  良性  良性  良性
恶意软件  恶意软件  恶意软件  恶意软件  恶意软件  恶意软件
20  20  20  20  20  20

10  10  10  10  10  10

0  0  0  0  0  0

10  10  10  10  10  10

20  20  20  20  20  20
10  0  10  20  30  10  0  10  20  30  10  0  10  20  30  10  0  10  20  30  10  0  10  20  30  10  0  10  20  30

(a) 2013  (b) 2014  (c) 2016  (d) 2017  (e) 2018  (f) 2019
30 类  30 类  30 类  30 类  30 类  30 类
良性  良性  良性  良性  良性  良性
恶意软件  恶意软件  恶意软件  恶意软件  恶意软件  恶意软件
20  20  20  20  20  20

10  10  10  10  10  10

0  0  0  0  0  0

10  10  10  10  10  10

20  20  20  20  20  20
10  0  10  20  30  10  0  10  20  30  10  0  10  20  30  10  0  10  20  30  15  10  5  0  5  10  15  20  15  10  5  0  5  10  15  20

(g) 2020  (h) 2021  (i) 2022  (j) 2023  (k) 2024  (l) 2025
图 8:2013 年至 2025 年(不含 2015 年)恶意软件和良性样本静态特征空间的逐年可视化。

![图 8](articles/a79/images/a79-013.png)
图8、图10和图9分别展示了静态、基于图以及动态表示的年度UMAP投影结果。在2013–2014年间,良性样本与恶意样本在不同模态下相对可分,这与表2中较强的独立同分布(IID)结果一致。从2016年起,嵌入表示逐渐混合,在2017–2018年间重叠最为严重,恶意样本占据了之前由良性样本主导的区域。这从表示层面解释了图3中观察到的性能急剧下降现象。在三种模态中,静态特征保留了最清晰的类别结构,而基于图的特征则表现出最大的结构不稳定性。具体而言,图表示在2017年之后类别可分性变差,并在后续年份进一步退化,这可能是由于Android API、框架使用、第三方库以及恶意软件实现模式的转变,改变了函数调用结构[5, 90, 34, 89, 91, 32]。

**H 跨模态特征重要性**

**设置。** 为了理解哪些特征组驱动了模型决策,我们进行了基于分组SHAP的重要性分析。我们分析了三种模态下的特征重要性:静态特征、基于图的特征和动态特征。模型解释使用SHAP[56]值计算,其中重要性得分以每个特征的平均绝对SHAP贡献来衡量[32]。特征级别的得分被聚合到语义组中,并为每个模态和时间划分保留前五个组。

**分析。** 表9总结了在时间偏移增大情况下,各模态中最具影响力的特征组。对于静态特征,重要性分布相对均匀,URL域名、权限和受限API始终占据主导地位,尽管它们在NEAR和FAR设置下的贡献有所不同。基于图的特征显示出明显的依赖关系转变:API级别的信号(例如,Tele-

[来源页22]
25  25  25  25  25  25
  类别  类别  类别  类别  类别  类别
  良性  良性  良性  良性  良性  良性
  20  恶意  20  恶意  20  恶意  20  恶意  20  恶意  20  恶意

  15  15  15  15  15  15

  10  10  10  10  10  10

  5  5  5  5  5  5

  0  0  0  0  0  0

  5  5  5  5  5  5

  10  10  10  10  10  10
  10  0  10  20  10  0  10  20  10  0  10  20  10  0  10  20  15  10  5  0  5  10  15  20  10  0  10  20

  (a) 2013  (b) 2014  (c) 2016  (d) 2017  (e) 2018  (f) 2019
  25  25  25  25  25  25
  类别  类别  类别  类别  类别  类别
  良性  良性  良性  良性  良性  良性
  20  恶意  20  恶意  20  恶意  20  恶意  20  恶意  20  恶意

  15  15  15  15  15  15

  10  10  10  10  10  10

  5  5  5  5  5  5

  0  0  0  0  0  0

  5  5  5  5  5  5

  10  10  10  10  10  10
  10  0  10  20  10  0  10  20  10  0  10  20  10  0  10  20  10  0  10  20  15  10  5  0  5  10  15  20

  (g) 2020  (h) 2021  (i) 2022  (j) 2023  (k) 2024  (l) 2025
图9:2013年至2025年(不含2015年)恶意与良性样本的年度动态特征空间可视化。

![图 9](articles/a79/images/a79-014.png)
  类别  类别  类别  20  类别  类别
  良性  良性  良性  20  良性  良性
  恶意  恶意  恶意  15  恶意  恶意
  20  20  20  15  20
  10
  10
  10  10  10  5  10
  5
  0  0
  0  0  0  0
  5  5

  10  10  10  10  类别  10
  良性  10
  恶意  15
  15
  20  10  0  10  20  20  10  0  10  20  20  10  0  10  20  15  10  5  0  5  10  15  20  15  10  5  0  5  10  15  20  15  10  5  0  5  10  15  20

  (a) 2013  (b) 2014  (c) 2016  (d) 2017  (e) 2018  (f) 2019
  25  类别  类别  25  类别  20  类别  类别
  良性  20  良性  良性  20  良性  良性
  20
  20  恶意  恶意  20  恶意  15  恶意  恶意
  15  15  15
  15  15
  10  10
  10  10  10  10
  5  5  5  5
  5  5
  0  0  0
  0
  5  0  0
  5  5
  5
  10  5  10  类别  5  10
  良性
  15  15  10  恶意  15
  15  10  5  0  5  10  15  20  20  15  10  5  0  5  10  15  20  15  10  5  0  5  10  15  20  15  10  5  0  5  10  15  15  10  5  0  5  10  15  10  5  0  5  10  15
(g) 2020  (h) 2021  (i) 2022  (j) 2023  (k) 2024  (l) 2025  
图 10:2013 年至 2025 年(不含 2015 年)基于图的恶意软件与良性样本逐年特征空间可视化。

![图 10](articles/a79/images/a79-002.png)

TelephonyManager、WebView 等特征随时间推移而减少,而图统计量等结构属性在 FAR 设定下变得更加突出。动态特征在所有划分中仍主要由字符串和路径类信号驱动。总体而言,这些趋势表明,在分布偏移下,不同模态捕捉到了数据中互补的方面。

**I 对缺失模态的敏感性**

**设定。** 在实际场景中,由于噪声、提取失败或数据源不完整,检测系统无法始终依赖所有特征模态的可用性[55]。为评估此类条件下的敏感性,我们在推理时选择性地移除或遮蔽一个或多个模态,同时保持模型在完整数据上训练[25]。该设定使我们能够系统地评估当特定特征不可用时性能如何下降,并识别哪些模态对可靠检测最为关键。  
**分析。** 图 11 评估了 McNdroid 在缺失特征条件下的敏感性。结果表明,静态特征是最不可或缺的模态:移除它们会导致几乎所有测试年份的 F1 分数崩溃,表明静态表示提供了检测的主要信号。基于图的特征也很有用,移除它们会产生一致但较轻微的退化,而动态特征似乎不那么关键,在若干年份中移除它们反而使 F1 略有提升。

**J 标签漂移下的预测不确定性**

**设定。** 为评估标签漂移对模型不确定性的影响,我们分析了 2013 年至 2025 年间其真实标签在初始标注后被修订的样本。对于每一年,

22

[来源页 23]

表 9:按归一化 SHAP 分数排序的顶部特征组,以各模态和划分内的百分比显示。  
| 模态 | 顶部特征组 | IID | NEAR | FAR |
|------|------------|-----|------|-----|
| 静态 | URL 域名 / 请求权限 / 受限 API | 24.38±0.16 / 19.09±0.17 / 14.86±0.27 | 20.90±0.30 / 18.37±0.15 / 25.45±0.36 | 22.94±0.04 / 21.87±0.13 / 16.99±0.07 |
|      | 可疑 API / Intent 过滤器 | 10.23±0.27 / 12.29±0.02 | 12.69±0.11 / 8.20±0.02 | 16.31±0.06 / 9.76±0.02 |
| 基于图 | TelephonyManager / WebView / Activity API | 14.30±0.07 / 7.78±0.14 / 6.21±0.09 | 7.64±0.05 / 7.41±0.11 / 5.73±0.10 | 4.81±0.03 / 5.30±0.08 / 4.93±0.12 |
|        | 图统计量 / View API | 5.35±0.07 / 4.47±0.14 | 7.87±0.20 / 5.29±0.20 | 15.50±0.16 / 7.47±0.26 |
| 动态 | 字符串 / 路径 / 域名 | 26.73±0.05 / 26.80±0.10 / 16.39±0.09 | 29.26±0.03 / 24.10±0.06 / 7.11±0.10 | 27.52±0.04 / 18.57±0.24 / 20.81±0.11 |
|      | 组件 / 权限 | 5.27±0.03 / 3.34±0.20 | 11.65±0.05 / 0.00±0.00 | 7.50±0.07 / 0.00±0.00 |

1 完整特征  w/o 静态  
动态  基于图  
w/o 基于图  w/o 动态  
0.8  静态  
0.6  

F1 分数  
0.6  

熵  
0.4  
0.4  

0.2  0.2  

0  
13  14  16  17  18  19  20  21  22  23  24  25  0  
20  20  20  20  20  20  20  20  20  20  20  20  13  14  16  17  18  19  20  21  22  23  24  25  
20  20  20  20  20  20  20  20  20  20  20  20  
年份  年份  

图 11:完整特征与缺失模态的逐年 F1 分数比较。  

![图 11](articles/a79/images/a79-003.png)
图 12:各模态与漂移–未漂移对之间的熵比较。

![图 12](articles/a79/images/a79-004.png)
针对三种特征模态(静态、基于图、动态),我们分别使用70%的无漂移样本训练XGBoost分类器,并在剩余30%的无漂移样本以及全部漂移样本上独立评估。我们采用二元熵和到决策边界的间隔距离[7]来衡量预测不确定性,并比较漂移组与非漂移组之间的分布差异,以判断标签漂移样本是否在系统上更难被模型分类。

分析。图12报告了三种特征模态下漂移样本与非漂移样本随时间变化的平均预测熵。结果表明,在早期年份,漂移样本的不确定性始终更高,其中2016年的差距最为显著:静态、基于图和动态模态的熵值分别为0.479、0.488和0.669,而非漂移样本的对应值为0.340、0.341和0.555。然而,这种分离在后期年份逐渐缩小,到2023–2025年几乎消失。对这一趋势应谨慎解读,因为后期年份中漂移样本数量较少,可能导致熵估计不够稳定,从而降低观测到的不确定性差距的可靠性。

K  额外的概念漂移自适应结果

表10、11和12显示,第7节报告的趋势在更小的标注预算下依然成立。Chen等人[18]的方法始终比CADE[86]提供更强的自适应能力,但两种方法在从IID评估转向NEAR和FAR评估时均表现出显著的性能下降。将这些结果与表3中400样本的设置进行比较,进一步表明增加月度标注预算可以改善部分IID和NEAR结果,但无法解决FAR设置下的性能退化。因此,失败模式并非仅仅是单个自适应周期中标签不足的后果;相反,现有的CDA方法在静态、动态、基于图和融合表示中,面对累积的时间漂移时仍然能力有限。

L  无监督家族结构分析

我们评估McNdroid表示是否能在无监督条件下保留恶意软件家族结构,使用HDBSCAN[12]聚类方法跨年份和模态进行分析。该分析通过衡量静态、动态和基于图的特征是否自然形成与恶意软件家族标签对齐的聚类,来补充监督检测。

23

[来源页24]
表10:在McNdroid数据集上,使用三种模态和特征融合(预算=50),自适应方法在IID、NEAR和FAR设置下的性能。
  方法  设置  静态  动态  基于图  特征融合
  IID  89.38±0.96  72.59±0.28  83.63±0.88  86.78±0.25
  Chen等人[18]  NEAR  77.47±1.05  56.21±2.51  65.99±1.32  70.62±1.17
  FAR  61.68±0.50  34.21±0.27  53.68±0.59  62.98±1.30
  IID  87.12±0.69  72.65±0.99  79.72±0.88  80.34±1.85
  CADE[86]  NEAR  47.17±0.70  30.99±2.90  30.40±6.83  34.97±8.82
  FAR  18.57±0.09  11.54±1.13  7.30±1.23  9.94±3.21

表11:在McNdroid数据集上,使用三种模态和特征融合(预算=100),自适应方法在IID、NEAR和FAR设置下的性能。
  方法  设置  静态  动态  基于图  特征融合
  IID  91.70±0.54  73.78±0.25  87.09±0.67  89.58±1.23
  Chen等人[18]  NEAR  82.63±0.45  62.03±6.60  61.01±0.73  77.65±0.93
  FAR  67.15±1.51  39.27±2.35  61.01±0.73  68.23±1.46
  IID  87.69±0.32  70.68±1.27  80.82±1.63  83.92±2.06
  CADE[86]  NEAR  46.44±5.12  23.46±5.91  29.98±2.71  42.16±1.16
  FAR  19.53±1.43  10.37±0.13  5.66±0.67  12.62±2.70
图 13 总结了家族和年份层面的模态特定行为。左图显示,不同恶意软件家族和模态之间的时间漂移差异显著。诸如 root、mecor 和 fusob 等家族在静态特征上表现出高漂移,表明其清单和代码层面的人工产物随时间发生了较大变化。相比之下,某些家族的动态和基于图的漂移较低,而其他家族则较高,这表明恶意软件的演化在不同表征上并不一致。这种异质性说明,单一模态无法可靠地捕获家族层面的漂移。右图报告了跨年份的家族识别得分。静态和基于图的表征通常比动态特征提供更强的家族层面结构,而动态特征的得分始终较低,这可能是由于沙箱观察到的行为稀疏且多变。所有模态的得分在 2017–2018 年左右达到峰值,表明这些年份的家族可分性更强,但在后期(尤其是 2019 年之后)有所下降。这一趋势表明,在长期时间偏移下,家族结构变得不那么稳定。综合来看,这些结果表明 McNdroid 支持对家族特定漂移和模态依赖的家族识别进行细粒度分析,补充了有监督检测的结果。

M  在 McNdroid 上进行持续学习

持续学习研究模型如何从一系列任务中学习,同时保留先前任务的知识 [73, 64]。这对 Android 恶意软件分析很重要,因为恶意软件数据是非平稳的:良性应用、恶意软件行为和恶意软件家族会随时间演化 [64, 61]。遵循标准的持续学习定义,我们考虑域增量学习和类增量学习,这是先前工作中广泛使用的两种持续学习场景。

我们使用四种特征设置(静态、动态、基于图和融合)在多模态 Android 恶意软件数据集上评估持续学习。在融合设置中,样本按哈希对齐,并将所有模态的特征拼接起来。我们比较了三种持续学习基线:无/朴素、联合和体验重放。无基线在当前任务上顺序训练,不使用过去的数据。联合基线使用迄今为止观察到的所有累积训练数据从头开始重新训练。体验重放基线在当前任务上训练,同时使用从先前任务存储的样本,遵循用于减少灾难性遗忘的基于重放的策略 [67]。

域增量学习。在域增量学习中,每个任务对应一个日历年(2013 年至 2025 年,不包括 2015 年)。每个任务包含良性和恶意样本,预测目标保持为二分类恶意软件检测。因此,模型必须学习区分良性应用和恶意应用,同时适应时间分布偏移。

24

[来源页 25]
表 12:在 McNdroid 数据集上,使用三种模态和特征融合(预算 = 200),在 IID、NEAR 和 FAR 设置下各适应方法的性能。
  方法  设置  静态  动态  基于图  特征融合
  IID  93.67±0.36  74.94±0.28  87.94±1.63  91.61±0.33
  Chen 等人 [18]  NEAR  86.19±1.52  67.10±3.65  66.95±1.55  79.41±0.81
  FAR  70.13±1.20  45.27±0.49  64.93±0.60  70.42±0.15
  IID  90.11±0.21  74.15±0.29  81.97±1.07  83.92±2.06
  CADE [86]  NEAR  52.17±5.90  31.92±1.39  28.66±1.80  42.16±1.16
  FAR  21.12±1.26  11.30±0.51  5.29±0.38  12.62±2.70

  0.8
  静态  基于图  动态  静态  基于图  动态
  2.5

  平均时间漂移指数  家族识别得分
  2  0.6

  1.5
  0.4

  1

  0.2
  0.5

  0  0
  ro
  t  or  or  b  d  er  ck  up  i  pp  d  3  14  16
  o  ec  e  so  oa  ys  ra  la  in  20
  20
  20
  20
  20 17
  18
  19
  20
  m  pc  fu  kl  ge  pt  fr  ua  ew  1  20  20
  20
  20
  20
  20
  20
  21
  22
  23
  24
  25
  ta  w  ps  ap  rt
  ap  vi

  家族  年份

图 13:跨恶意软件家族和年份的模态特定行为比较。左图:按家族划分的平均时间漂移指数。右图:按模态划分的跨年份家族识别得分。

![图 13](articles/a79/images/a79-005.png)
对于 None 策略,模型每年按顺序训练,无法访问之前年份的数据。对于 Joint 策略,模型使用从第一年到当前年份的所有训练数据重新训练。对于 ER 策略,模型在当前年份的数据以及来自更早年份的重放样本上训练。我们报告了每种模态以及融合多模态表示的任务级性能。

表 13:在领域增量持续学习设置下,各模态(静态、基于图、动态和融合)的平均 F1 分数(%)比较。结果以 5 次运行的均值 ± 标准差形式报告。
  年份  静态  基于图  动态  特征融合
  None  Joint  ER  None  Joint  ER  None  Joint  ER  None  Joint  ER
  2013  41.8±0.2  42.0±0.1  40.1±0.3  27.0±0.2  27.6±0.1  26.7±0.3  37.9±0.2  39.5±0.1  37.8±0.3  44.8±0.2  43.2±0.1  44.7±0.3
  2014  47.4±0.2  48.6±0.1  48.3±0.3  31.5±0.2  32.9±0.1  33.3±0.3  44.0±0.2  39.9±0.2  42.3±0.3  42.4±0.2  46.5±0.1  42.0±0.3
  2016  67.3±0.1  69.5±0.1  69.8±0.2  59.8±0.2  68.2±0.1  58.2±0.3  59.5±0.2  58.1±0.2  57.2±0.3  65.4±0.1  65.8±0.1  65.5±0.2
  2017  66.6±0.2  78.6±0.1  74.2±0.3  62.7±0.2  80.2±0.1  67.3±0.3  47.2±0.3  62.1±0.2  56.3±0.3  74.0±0.2  81.1±0.1  74.2±0.3
  2018  69.6±0.1  80.5±0.1  73.7±0.3  62.3±0.2  80.9±0.1  73.7±0.3  44.8±0.3  54.3±0.2  55.1±0.3  68.9±0.2  79.4±0.1  72.8±0.3
  2019  76.1±0.3  83.8±0.2  78.4±0.4  73.4±0.3  82.5±0.2  75.1±0.4  62.7±0.3  69.5±0.2  63.9±0.4  75.7±0.3  83.2±0.2  78.4±0.4
  2020  75.9±0.1  84.8±0.1  78.2±0.3  69.9±0.2  83.5±0.1  72.7±0.3  61.5±0.2  70.3±0.1  62.2±0.3  74.0±0.1  84.1±0.1  76.7±0.3
  2021  75.4±0.2  86.1±0.1  77.8±0.3  67.7±0.2  83.5±0.1  70.2±0.3  58.3±0.2  71.5±0.1  62.1±0.3  70.6±0.2  85.4±0.1  72.4±0.3
  2022  72.0±0.2  86.8±0.1  74.3±0.3  67.8±0.2  84.9±0.1  70.1±0.3  59.4±0.2  72.1±0.1  63.5±0.3  69.4±0.2  85.9±0.1  73.2±0.3
  2023  72.7±0.1  88.3±0.1  78.3±0.3  73.5±0.2  86.2±0.1  75.6±0.3  61.8±0.2  74.8±0.1  65.7±0.3  74.6±0.1  86.2±0.1  76.5±0.3
  2024  50.9±0.3  89.3±0.1  76.3±0.4  12.0±0.4  87.8±0.1  73.5±0.4  42.2±0.4  74.9±0.1  64.6±0.4  54.4±0.3  87.5±0.1  77.6±0.4
  2025  31.8±0.4  91.4±0.1  74.6±0.4  21.0±0.4  89.3±0.1  72.9±0.4  27.3±0.4  75.6±0.1  63.3±0.4  49.3±0.3  89.2±0.1  79.3±0.4

类增量学习(Class-IL)。在类增量学习中,我们专注于恶意软件家族分类。我们遵循先前工作 [61],选取样本数量最多的前 100 个恶意软件家族。然后,我们按恶意软件家族创建分层 80/20 训练/测试划分。任务序列构建如下:任务 1 包含前 50 个恶意软件家族,后续每个任务引入 5 个新的恶意软件家族,直到包含全部 100 个家族。

25

[来源页 26]
在每个任务中,模型根据相应的持续学习策略进行训练,并在包含迄今为止所有已观察到的恶意软件家族的累积测试集上进行评估。None 策略仅在当前任务上训练,Joint 策略在所有已观察到的任务上训练,ER 策略在当前任务以及来自先前任务的重放样本上训练。此设置评估模型在学习新引入的恶意软件家族的同时,能否保持对先前已见家族的性能。与领域增量学习(Domain-IL)一样,我们分别对静态、基于图、动态和特征融合模态运行此设置。
表14:在类增量持续学习设置下,静态、基于图、动态和融合模态在11个任务上的宏F1分数(%)。结果以5次运行的均值±标准差报告。

| 任务 | 静态 | 基于图 | 动态 | 特征融合 |
|------|------|--------|------|----------|
|      | 无   | 联合   | ER   | 无     | 联合   | ER   | 无     | 联合   | ER   | 无     | 联合   | ER   |
| 1    | 67.1±0.6 | 67.1±0.5 | 67.1±0.8 | 17.3±0.7 | 17.3±0.6 | 17.3±0.9 | 51.7±0.6 | 51.7±0.5 | 51.7±0.8 | 33.8±0.7 | 35.1±0.5 | 32.7±0.9 |
| 2    | 31.3±0.8 | 68.7±0.5 | 59.3±1.0 | 0.2±0.2 | 15.1±0.7 | 15.4±1.0 | 8.3±0.5 | 52.7±0.6 | 45.2±0.9 | 2.1±0.3 | 29.5±0.7 | 30.5±1.1 |
| 3    | 9.0±0.5 | 66.4±0.6 | 53.6±1.0 | 0.0±0.1 | 16.6±0.7 | 12.9±1.1 | 1.0±0.2 | 49.0±0.6 | 41.7±1.0 | 0.1±0.1 | 29.4±0.7 | 27.1±1.1 |
| 4    | 1.3±0.3 | 64.5±0.6 | 49.7±1.1 | 0.0±0.1 | 16.1±0.8 | 10.0±1.0 | 2.1±0.3 | 48.1±0.7 | 39.5±1.0 | 0.0±0.1 | 29.2±0.7 | 22.7±1.2 |
| 5    | 0.0±0.1 | 63.5±0.6 | 45.9±1.1 | 0.0±0.1 | 14.0±0.8 | 10.2±1.0 | 0.9±0.2 | 48.1±0.7 | 36.4±1.1 | 0.0±0.1 | 28.3±0.8 | 19.7±1.2 |
| 6    | 0.0±0.1 | 62.5±0.7 | 41.6±1.2 | 0.0±0.1 | 12.3±0.8 | 6.6±0.9 | 0.7±0.2 | 44.5±0.7 | 34.6±1.1 | 0.0±0.1 | 22.5±0.8 | 13.7±1.1 |
| 7    | 0.0±0.1 | 61.7±0.7 | 39.7±1.2 | 0.0±0.1 | 11.2±0.8 | 5.9±0.9 | 1.0±0.2 | 45.3±0.8 | 31.7±1.1 | 0.0±0.1 | 22.1±0.8 | 10.6±1.0 |
| 8    | 0.0±0.1 | 60.4±0.7 | 36.3±1.2 | 0.0±0.1 | 10.9±0.8 | 4.8±0.8 | 0.4±0.2 | 44.7±0.8 | 29.0±1.1 | 0.0±0.1 | 20.0±0.8 | 13.7±1.1 |
| 9    | 0.0±0.1 | 59.0±0.8 | 34.0±1.2 | 0.0±0.1 | 9.3±0.7 | 3.6±0.8 | 0.1±0.1 | 43.0±0.8 | 26.9±1.1 | 0.0±0.1 | 20.6±0.8 | 8.9±0.9 |
| 10   | 0.0±0.1 | 59.8±0.8 | 32.0±1.3 | 0.0±0.1 | 9.8±0.7 | 2.0±0.7 | 0.0±0.1 | 43.2±0.8 | 25.7±1.2 | 0.0±0.1 | 18.6±0.8 | 9.3±0.9 |
| 11   | 0.0±0.1 | 59.3±0.8 | 31.2±1.3 | 0.0±0.1 | 11.0±0.8 | 3.6±0.8 | 0.0±0.1 | 43.3±0.8 | 25.2±1.2 | 0.0±0.1 | 16.4±0.8 | 8.8±0.9 |

结果。表13报告了域增量学习(Domain-IL)设置下的F1分数。联合训练(Joint training)在几乎所有模态上取得了最佳F1分数,而经验回放(ER)相比无机制(None)提供了适度的改进。静态和特征融合模态整体表现最强,在2025年分别达到约91.4%和89.2%。动态特征分数低于其他模态,但通过联合训练仍有提升。这表明,当新旧数据同时可用时,域变化更容易处理。

表14报告了类增量学习(Class-IL)设置下的F1分数。该设置比域增量学习更具挑战性:在没有持续学习(CL)机制的情况下,性能迅速崩溃至接近0%,表明存在严重的灾难性遗忘。联合训练取得了最佳整体性能,尤其对于静态特征,而经验回放提供了部分缓解,但随着任务引入仍会退化。总体而言,类增量学习比域增量学习更困难,需要更好的遗忘控制。

N 恶意软件家族时间稳定性
**实验设置。** 我们通过量化恶意软件家族的特征分布在每种模态内随年份的演变情况,来分析其时间稳定性。对于每种模态,我们加载年度特征表示及其关联元数据,并将分析范围限制在具有有效家族标注的恶意软件样本上。

为确保统计可靠性,我们仅保留那些在多个年份中持续出现且具有足够样本量的家族。对于每个特征维度,使用归一化直方图估计经验分布,并采用 Jeffrey 散度 [37] 衡量其差异。该散度针对每个特征独立计算,然后对所有特征取平均值,从而为每个家族和年份对获得一个单一的漂移分数。

**分析。** 图 14 展示了按特征模态划分的、针对二十个不同恶意软件家族的稳定性分数对比分析。动态特征始终表现出最高的稳定性,在前 20 个恶意软件家族中,其中位数分数接近 1.00。静态特征保持高稳定性,且四分位距较窄。相比之下,基于图的特征表现出显著的波动性,它们始终产生最低的稳定性分数,并且在所有被分析的家族中展现出最宽的数值分布。总体而言,这些结果证实,尽管所有三种模态对大多数恶意软件家族都能产生稳定的表示,但基于图的特征对家族内部的结构多样性明显更为敏感。

[来源页码 27]

图 14:前 20 个 Android 恶意软件家族在三种特征模态下的每个家族稳定性分数分布。每个箱线图代表该家族内所有样本的四分位距。

![图 14](articles/a79/images/a79-006.png)

**O 计算资源**
McNdroid 的所有数据集处理和实验均在一台具有以下配置的高性能计算服务器上完成:

*   **CPU:** 双路 Intel Xeon Gold 6430,共 128 个逻辑核心(64 个物理核心,每核心 2 线程)。
*   **内存:** 512 GB RAM。
*   **GPU:** 2× NVIDIA H100 NVL GPU,每 GPU 显存 95.8 GB。实验在 CUDA 12.8 及驱动程序版本 595.71.05 下进行。

该基础设施使我们能够高效处理近 9 亿个 APK,并对超过 12 年的 Android 恶意软件数据进行大规模时间基准测试。
P 更广泛的影响

本工作为时间分布偏移下的 Android 恶意软件检测贡献了一个大规模、纵向多模态基准。如第 8 节所述,McNdroid 凸显了多模态数据在改进恶意软件检测、支持概念漂移、模态特异性退化、跨模态鲁棒性、恶意软件家族演化以及自适应检测等研究方面的优势。通过随时间对齐静态、动态和基于图的表示,该基准能够为移动安全、端点保护、应用商店审核和自适应威胁监控提供更可靠的恶意软件检测器。

McNdroid 的主要积极社会影响在于,它能在现实非平稳条件下更好地评估恶意软件检测系统。该基准暴露了模型老化问题,减少了对随机划分评估的依赖,并支持在时间漂移下对方法进行可复现的比较。发布预提取特征、基准划分和代码,也降低了缺乏大规模恶意软件处理或沙箱基础设施的研究人员的准入门槛。

据我们所知,该数据集不会引入直接的负面社会影响。McNdroid 旨在用于防御性恶意软件分析,发布的是处理后的特征表示,而非用于创建、部署或规避恶意软件的工具。与任何恶意软件基准一样,关于检测器弱点的见解可能被滥用,但其主要价值在于防御性:随着软件生态系统和攻击者行为的变化,能够对恶意软件检测器进行严格评估。我们鼓励负责任地将其用于安全研究,并遵守适用的数据使用限制。

Q 数据集文档

Q.1 托管 URL

Hugging Face 上的数据集:https://huggingface.co/datasets/IQSeC-Lab/McNdroid。

27

[来源页 28]
Croissant:https://github.com/IQSeC-Lab/McNdroid/mcn_metadata.json

代码访问:https://github.com/IQSeC-Lab/McNdroid/

Q.2 可访问性与可复现性

该数据集已在 Hugging Face 上公开发布,地址为 https://huggingface.co/datasets/IQSeC-Lab/McNdroid。此外,还在 https://github.com/IQSeC-Lab/McNdroid 创建了专门的 GitHub 项目页面,其中包含复现所报告结果的详细说明和代码。

28
