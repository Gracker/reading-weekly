> 原作见[原文](https://arxiv.org/abs/2603.19584v1)。arXiv 页面只标注非独占分发许可，未标 CC 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07-01 的补译回填（deepseek-chat 生成），非 2026-04 原始归档；03-精读 为 2026-04 原件。

PowerLens：驯服 LLM 智能体以实现安全且个性化的移动电源管理

Xingyu Feng¹，Chang Sun¹，Yuzhu Wang¹，Zhangbing Zhou¹，Chengwen Luo²，
Zhuangzhuang Chen³，Xiaomin Ouyang³，Huanqi Yang⁴

¹ 中国地质大学（北京），² 深圳大学，³ 香港科技大学，
⁴ 香港城市大学

摘要  场景：用户正在导航  “电量 < 20%”
arXiv:2603.19584v1 [cs.AI] 2026年3月20日  
电池续航仍是移动设备的关键挑战，  
Android 电池省电模式 对比 PowerLens（我们的方案）  
然而，现有的电源管理机制依赖静态规则或粗粒度的启发式策略，忽略了用户活动  
忽略用户 中断应用 盲目保持 用户习惯 应用需求 选择性优化  
和个人偏好。我们提出 PowerLens，一个利用大语言模型（LLM）推理能力，在 Android 设备上实现安全且个性化的移动电源管理的系统。  
全局规则 多智能体 + 记忆  
核心思路是，LLM 的常识推理能够弥合用户活动与系统参数之间的语义鸿沟，从而通过隐式反馈生成零样本、上下文感知的策略，适应个体偏好。  
保持 120 Hz； 保持 GPS  
PowerLens 采用多智能体架构，从 UI 语义中识别用户上下文，并跨 18 个设备参数生成整体电源策略。  
仍关闭；  
一个基于 PDL 的约束框架在执行前验证每个动作，而一个双层记忆系统通过基于置信度的蒸馏，从用户的隐式覆盖操作中学习个性化偏好，无需显式配置，并在 3-5 天内收敛。  
GPS 精度降级 60 Hz；  
在已 root 的 Android 设备上进行的大量实验表明，PowerLens 的动作准确率达到 81.7%，相比原生 Android 节省 38.8% 的能量，优于基于规则和基于 LLM 的基线方案，同时具有高用户满意度、快速的偏好收敛和强大的安全保障，系统自身仅消耗每日电池容量的 0.5%。  
保持深色模式开启；  
亮度 60% 强制关闭蓝牙、NFC、自动同步  
亮度降至 30%  

用户体验差 / 功能风险 用户体验保留 / 能量节省  
图 1：传统省电模式 vs. PowerLens。全局规则通过限制 GPS 和降低亮度来降低导航体验；PowerLens 则保留关键资源和已学习的偏好。  


![图 1](articles/a56/images/a56-002.png)


操作系统级和学习型技术。硬件级方法，如 DVFS [14, 19]，使用 ondemand 和 schedutil 等调控器，根据瞬时利用率被动调整 CPU 频率。虽然在 CPU 层面有效，但它们忽略了更广泛的设备上下文：导航期间与后台同步期间的相同 CPU 负载，其优化机会根本不同。操作系统级机制，如 Android 的自适应电池和应用待机桶 [1]，基于应用使用频率应用粗粒度的启发式策略，将应用分类到优先级层级，这既忽略了应用特定的功能需求（例如，导航需要高精度 GPS），也忽略了个体用户偏好（例如，总是喜欢在阅读时使用高亮度的用户）。另一方面，基于学习的方法 [24, 36] 试图从历史使用轨迹和系统遥测数据中学习最优策略，但通常需要大量训练数据，且难以跨场景泛化。
面对日益复杂的优化格局。数十种可调参数，包括屏幕亮度、刷新率、CPU 调控器、定位模式和连接无线电，必须与多样且依赖上下文的用户需求进行联合平衡。

现有的移动电源管理方法大致可分为三类：硬件级、系统级和应用级。硬件级方法侧重于优化芯片组和组件的功耗，而系统级方法则调整操作系统参数以平衡性能和功耗。应用级方法通过限制后台活动或调整应用行为来节省电量。然而，这些方法通常缺乏对用户活动语义的理解，导致在复杂场景下效率低下。

在本工作中，我们引入了 PowerLens，一种由大型语言模型（LLM）驱动的移动设备个性化电源管理系统。关键洞察在于，LLM 可以作为零样本系统级推理器，弥合用户活动与设备参数之间的语义鸿沟。

[第 2 页]
会议'17，2017 年 7 月，华盛顿特区，美国 Feng 等人

1 动态阅读 13 上下文盲
100 18
100 专业 GPS-4
视频通话 音乐 背景

[第 3 页]
上下文感知 游戏 迷你-15-闪光

最佳水平 最大

[第 4 页]
20 基米-5

出现率

[第 5 页]
-15-19 通信

超时率

[第 6 页]
20

功耗 绘制 mW:

[第 7 页]
6000 -16-16 -14-19 10
90
90 -17-18
2000 -17-18
70
70 -17-19 8
1000 50
50 0
0 0 调暗 降低 限制 超出 临界 冲突 无效 权限
亮度 刷新 CPU GPS 背景 进程 导航 视频 会议 社交 音乐 阅读 亮度 刷新 CPU GPS 背景 范围 禁用 设置 参数 违规
系统参数 活动 系统调整 违规类型
(a) 资源级别因活动而异。 (b) 上下文盲浪费 19–50%。 (c) 覆盖模式因用户而异。 (d) 各模型的 LLM 违规类型。
图 2：移动电源管理挑战的初步研究。
例如，大语言模型能够理解“用户正在导航前往陌生目的地”意味着GPS精度和屏幕可见性至关重要，而后台同步和高刷新率则可以安全降低。PowerLens将这种推理能力与设备约束的领域知识以及通过隐式反馈学习用户偏好的个性化记忆系统相结合（图1）。


![图 2](articles/a56/images/a56-009.png)


与现有基于大语言模型的移动端智能体[15, 39, 44]（专注于UI层面的任务自动化，例如“发送消息”或“预订餐厅”）不同，PowerLens在系统级资源管理层运行，调整用户界面不可见但对电池续航和用户体验都至关重要的硬件参数。这带来了三个独特的挑战：

(1) **上下文感知策略生成**。有效的功耗管理需要联合推理用户正在做什么、当前应用需要什么以及设备支持什么。如图2(a)所示，不同活动对资源的需求差异巨大（导航需要高GPS和亮度，而音乐播放几乎不需要），与上下文感知的理想方案相比，采用上下文无关的默认设置会浪费19%–50%的电量（图2(b)）。单个应用（例如浏览器）可能因内容不同（视频播放 vs. 文本阅读）而表现出截然不同的资源需求，并且不同用户对性能下降的容忍度也不同。**我们的方法**：我们通过设计一个多智能体架构来解决这个问题，其中专门的智能体分解问题：活动智能体从UI状态推断语义上下文，策略智能体则综合设备能力和用户偏好来制定整体策略。

(2) **个性化记忆系统**。用户经常手动覆盖系统默认设置（例如，在玩游戏时强制降低分辨率以节省电量）。这些覆盖行为是宝贵的隐式反馈信号，但它们是零星的、上下文相关的，并且可能相互矛盾。例如，用户可能在游戏A中接受性能下降以节省电量，但在游戏B中拒绝。**我们的方法**：我们设计了一个具有状态差异机制的两层记忆系统，用于检测此类覆盖行为，以及一个基于置信度的蒸馏过程，逐步将观察到的模式提升为稳定的偏好规则。

(3) **安全且可验证的执行**。大语言模型可能会产生无效的参数值或提出会破坏应用功能的更改（例如，在导航期间禁用GPS）。图2(d)显示，即使来自前沿模型，原始大语言模型输出也会产生超过20%的有问题动作。**我们的方法**：我们引入了一个基于命题动态逻辑（PDL）的约束验证框架，该框架在执行前，会针对设备特定能力和应用类别安全不变式验证每个大语言模型生成的动作，确保创造性的优化策略永远不会违反关键约束。

我们将PowerLens¹实现为一个需要root权限的Android系统应用，并在PowerLensBench（我们构建的一个新基准测试）上对其进行评估，该基准测试涵盖7个使用类别的主流应用。与原生Android和三个基线方案（省电模式、基于规则、单智能体大语言模型）相比，PowerLens在节能（38.8%）和用户体验（4.3/5.0分，动作准确率81.7%）方面取得了最佳平衡，同时保持了最低的安全违规率（0.6%）。两层记忆系统在3–5天内收敛，PDL检查器消除了96.5%的原始大语言模型生成的安全违规。

我们的主要贡献是：
* PowerLens是首个采用大语言模型智能体在移动设备上进行个性化、上下文感知功耗管理的系统，通过多智能体架构将问题分解为活动识别、策略生成、个性化记忆和安全执行。
(2) 基于隐式反馈的个性化偏好学习。用户很少会明确表达电源管理偏好（例如，“我阅读时喜欢 60 Hz”）。相反，他们的偏好是通过手动干预隐式展现的：当用户在系统调暗屏幕后又调高亮度时，这便表明了不满。图 2(c) 显示，干预模式具有高度用户特异性：游戏玩家经常拒绝 CPU 和刷新率限制，而通勤用户则会覆盖显示调暗设置。

• 一种包含隐式反馈检测（通过状态差分法）和基于置信度的偏好蒸馏机制的双层记忆系统，无需用户显式配置即可实现个性化偏好学习，并能针对不同用户画像在 3-5 天内收敛。

• 基于 PDL 的约束验证框架，确保 LLM 生成的电源策略尊重设备能力与应用特定的安全不变性，在保留 LLM 推理灵活性的同时，将违规行为减少 96.5%。

• 在真实硬件上，针对 48 项任务、7 个应用类别和多样化用户画像进行了广泛实验，并开展了一项真实环境用户研究，结果表明可实现 38.8% 的节能效果，动作准确率达 81.7%，用户体验评分为 4.3/5.0。

1 项目页面（含演示视频）：https://anonymous-powerlens.github.io/

[来源页 8]
PowerLens：驯服 LLM 代理以实现安全且个性化的移动电源管理  Conference’17, 2017年7月, 华盛顿特区, 美国

• 一种基于 PDL 的约束验证框架，确保 LLM 生成的电源策略尊重设备能力与应用特定的安全不变性，在保留 LLM 推理灵活性的同时，将违规行为减少 96.5%。

BT音频流
连接性
定位模式,
麦克风  主板

移动数据,  5G射频功率
地图数据下载  Wi-Fi, 蓝牙  放大器

地图渲染
显示
屏幕常亮  亮度,  主板
GPS定位
刷新率,
深色模式,
侧面1

同步
屏幕超时
NFC
后台同步
自动同步
Wi-Fi/蓝牙

SoC
语音导航  PMIC
音频  LPDDR5X
媒体音量
RAM
主板
侧面2

路线计算
计算
显示
CPU调度器,  驱动IC  子板
在线核心数,  麦克风
后台进程限制
图 3：导航过程中被激活的硬件。单个应用会同时调用主板和子板上的组件，涵盖表 1 中全部五个参数类别。


![图 3](articles/a56/images/a56-010.png)



![表 1](articles/a56/images/a56-017.png)


2 背景与动机

2.1 移动电源管理概览

表 1 总结了 PowerLens 所控制的 18 个参数，涵盖五个类别：显示（亮度、刷新率、超时、深色模式、自动旋转）、连接（Wi-Fi、蓝牙、NFC、移动数据、定位模式）、计算（CPU 调控器、核心掩码、后台进程限制）、音频（媒体、通知、铃声和闹钟音量）以及同步（自动同步）。即使只控制这 18 个参数，其组合动作空间也超过 10¹⁷ 种有效配置。图 3 展示了单次导航会话背后的硬件复杂性：逐向导航同时从 SoC（路线计算）、GNSS 接收器（定位）、5G 调制解调器和 Wi-Fi 无线电（地图下载）、OLED 面板（高亮度地图渲染）、扬声器（语音提示）以及蓝牙无线电（免提通话）消耗电力，涉及分布在主板两侧和子板上的组件。在此类场景下节省电力需要在全部五个参数类别（18 个参数中的 13 个处于活跃状态）之间进行协调权衡，这是一项超出任何单一组件调控器能力的任务。

当前机制以不同粒度运行。在最底层，诸如 schedutil 之类的 DVFS 调控器会根据负载动态调整 CPU 频率，而像 GearDVFS [19] 这样的高级调控器则会考虑并发工作负载的干扰。在操作系统层面，Android 自适应电池将应用分类到待机存储桶（活跃、工作集、频繁、罕见、受限），并应用逐步严格的调度和网络限制。空闲模式会在设备闲置时激进地限制后台活动。

这些机制存在一个根本性局限：它们缺乏对用户活动的语义理解。自适应电池

2.2 大语言模型作为系统级推理器

基于 LLM 的智能体在移动任务自动化方面的近期成功表明，LLM 能够有效地推理复杂的软件系统：AutoDroid [39, 40] 无需训练即可规划多步操作；MobileGPT [15] 通过任务记忆增强 LLM 以处理重复性任务；AutoIOT [34] 在自然语言意图和底层设备操作之间架起桥梁。

这些结果表明，LLM 具备电源管理所需的三种能力：(1) 语义理解，能够推断出“谷歌地图显示逐向导航”意味着用户需要 GPS 精度；(2) 常识推理，知道在夜间阅读时降低亮度是可以接受的，但在户外导航时则不行；(3) 组合规划，能够跨多个参数生成协调策略（例如，在阅读会话中同时降低刷新率并切换到省电 CPU 调控器）。然而，系统级资源管理引入了任务自动化所不具备的挑战：动作是连续的而非离散的 UI 点击，后果是潜在的，并且安全约束是严格的（错误的 GPS 设置可能导致导航失败）。

2.3 动机场景

三个场景说明了这些局限性：
场景 1：上下文盲优化。用户打开一个新闻阅读应用。系统默认保持 120 Hz 刷新率和高 CPU 频率，在阅读不需要的资源上浪费电力。一个由 LLM 驱动的系统能够识别阅读活动并降低刷新率。
电池将外卖应用与60Hz刷新率归入同一待机桶，并切换至省电型CPU调频器，无论用户是正在追踪订单还是多日未打开该应用。DVFS调频器无法区分视频通话（帧率下降会降低体验）与后台索引（降频几乎不可感知）产生的CPU负载，导致大量优化机会未被利用。

[来源页9]
2017年7月，华盛顿特区，美国  Feng等人

表1：PowerLens控制的参数。5大类共18个参数，联合状态空间超过10^17种配置。

| 类别 | 功耗占比 | 参数 | 硬件组件 | 范围 | 默认值† | 控制API | 粒度 | 需Root | 延迟 | |S| | 影响‡ |
|------|----------|------|----------|------|----------|---------|------|--------|------|-----|--------|
| 显示 | 42% | 亮度 | OLED面板 | 0–4096 | 自动 | Settings.System | 连续 | — | <1s | 4,097 | 高 |
| | | 刷新率 | 显示控制器 | {30, 60, 90, 120} Hz | 120 Hz | Settings.System | 离散 | — | <1s | 4 | 高 |
| | | 屏幕超时 | 显示控制器 | 15秒–30分钟 | 30秒 | Settings.System | 离散 | — | 延迟 | 7 | 中 |
| | | 深色模式 | OLED面板 | 开/关 | 关 | UiModeManager | 二进制 | — | <1s | 2 | 低 |
| | | 自动旋转 | 陀螺仪/加速度计 | 开/关 | 开 | Settings.System | 二进制 | — | <1s | 2 | 低 |
| 连接 | 25% | Wi-Fi | Wi-Fi无线电（WCN7851） | 开/关 | 开 | Settings.Global | 二进制 | — | 1–3秒 | 2 | 中 |
| | | 蓝牙 | 蓝牙无线电（WCN7851） | 开/关 | 开 | Settings.Global | 二进制 | — | 1–2秒 | 2 | 低 |
| | | NFC | NFC控制器 | 开/关 | 开 | Settings.Global | 二进制 | — | <1s | 2 | 低 |
| | | 移动数据 | 5G/LTE调制解调器 | 开/关 | 开 | TelephonyManager | 二进制 | ✓ | 2–5秒 | 2 | 中 |
| | | 定位模式 | GNSS接收器 | 关/省电/仅设备/高精度 | 高精度 | Settings.Secure | 离散 | — | 1–3秒 | 4 | 高 |
| 计算 | 20% | CPU调频器 | SoC（骁龙8G3） | powersave/schedutil/perf. | schedutil | sysfs | 离散 | ✓ | <10毫秒 | 3 | 高 |
| | | 在线CPU核心数 | SoC（每核心） | 8位二进制掩码 | 0xFF | sysfs | 位掩码 | ✓ | <10毫秒 | 256 | 高 |
| | | 后台进程限制 | SoC/RAM | {−1, 0, 1, 2, 3, 4} | −1 | Settings.Global | 离散 | — | 延迟 | 6 | 中 |
| 音频 | 5% | 媒体音量 | 扬声器/DAC | 0–160 | — | AudioManager | 连续 | — | <1s | 161 | 低 |
| | | 通知/铃声/闹钟音量* | 扬声器/DAC | 各0–16 | — | AudioManager | 离散 | — | <1s | 各17 | 低 |

* 通知、铃声、闹钟音量分别独立控制。† 默认值指Android 14（AOSP）出厂设置。‡ 影响：高（>5%电池节省潜力），中（1–5%），低（<1%）。
同步 8% 自动同步 CPU / 无线 开/关 开 ContentResolver 二进制 — 异步 2 M  
† 测试设备默认值（一加 ACE 5，骁龙 8 Gen 3，Android 15 搭载 KernelSU）。¶ 典型混合使用场景下按类别划分的代表性功耗比例 [9]。  
‡ 影响程度：高（>15% 类别节省）、中（5–15%）、低（<5%）。| S |：每个参数的离散状态数；  
  Î  
  | S𝑖 | > 10¹⁷。∗ 通知/铃声/闹钟：三个独立流，每个 17 种状态。  
  电源管理循环  
  LLM 调用点：每次决策四次同步调用  
  活动代理 LLM 策略代理 LLM 执行代理 LLM 反馈代理  
  #1  
  “用户正在开会！” 亮度↓，保持 Wi-Fi  $ su -c ⋯  用户覆盖！  
  循环（活动、策略和两个执行阶段）外加一次  
  上下文识别 策略生成 验证与执行 状态差分 提取器中的异步调用，用于偏好蒸馏。  
  UI 树 / 设备状态 Shell 命令 偏好状态 Δ  
  Android 系统 内存系统 与传统的方案 [24, 36] 不同，PowerLens 利用  
  激活 提取器  
  设备分析器 无障碍服务 STM LPM LLM 推理实现零样本、个性化的策略生成，  
  LLM  
  一次性  
  设置  
  用户 个人 并附带安全验证。  
  PowerLens GUI UI 树过滤器 反馈 规则  
  蒸馏
图 4：PowerLens 系统概览。每个周期：➊ 无障碍服务捕获 UI 树，➋ 活动代理识别上下文，➌ 策略代理生成策略，➍➎ 执行代理通过 shell 命令验证并应用策略，➏ 反馈代理检测用户覆盖操作。内存系统存储偏好设置以实现个性化。


![图 4](articles/a56/images/a56-011.png)


如果用户反复覆盖系统的屏幕调暗操作，内存系统会捕获此模式，并在后续会话中停止覆盖。

场景 3：不考虑安全性的省电。当导航过程中电池电量低于 20% 时，Android 的低电量模式会强制调暗屏幕并限制 GPS（图 1，左侧），从而破坏导航体验。PowerLens 识别到 GPS 和屏幕可见性对导航至关重要，因此保留它们，并通过其他参数（例如，降低刷新率）来节省电量（图 1，右侧）。

3 系统设计

如图 4 所示，PowerLens 包含两个紧密耦合的子系统：Android 系统层和电源管理循环。Android 系统层提供了一个设备分析器，用于枚举可调参数及其有效范围（动作空间库），以及一个无障碍服务框架，该框架将前台应用的 GUI 转换为结构化的 UI XML，用于语义活动识别。电源管理循环在一个闭环控制系统中编排四个代理（活动、策略、执行和反馈），这些代理通过一个双层内存系统连接，该系统的异步提取器在设备空闲时执行基于 LLM 的意图分析。总体而言，该系统涉及五个

[来源页 10]
PowerLens：驯服 LLM 代理以实现安全且个性化的移动电源管理  Conference’17, 2017 年 7 月, 华盛顿特区, 美国

3.1 多代理电源管理循环

PowerLens 将电源管理问题分解为四个专门的代理：活动代理 (𝑀𝑎)、策略代理 (𝑀𝑝)、执行代理 (𝑀𝑒) 和反馈代理 (𝑀𝑓)，它们形成一个带有反馈循环的顺序流水线。其中，活动、策略和执行代理调用 LLM；反馈代理使用确定性状态差异分析，无需 LLM 推理。这种模块化设计使得每个代理可以独立测试和更新，通过回退策略实现优雅降级，并提供可解释的推理过程。

3.1.1 活动代理。活动代理 𝑀𝑎 负责将原始设备信号转换为语义丰富的上下文表示。它接收三个输入：(1) UI 树，通过 Android 的无障碍服务框架获取，该框架将当前屏幕的控件层次结构捕获为结构化的 JSON 文档；(2) 设备上下文 𝜎，即设备当前状态的快照，包括电池电量、连接状态、传感器读数和所有可调参数值；(3) 近期应用历史记录，记录了过去一小时内使用过的应用及其使用时长。

利用这些输入，𝑀𝑎 执行三项功能。活动识别：将 UI 树和近期应用历史记录输入给 LLM，该 LLM 识别出 (i) 用户当前与应用类别相对应的高级活动类型（例如，导航、观看视频、游戏、阅读），以及 (ii) 描述应用内具体交互模式的更细粒度的子活动（例如，“正在主动观看”与“正在浏览”）。
### 3.1.1 上下文引擎

上下文引擎负责从设备传感器和运行时状态中提取结构化上下文。活动识别：该引擎使用设备上的轻量级分类器来识别当前用户活动（例如，“在视频应用中滚动浏览评论”），并附带一个置信度分数和关键级别（高/中/低），以指示该活动对中断的敏感程度。上下文提取：该引擎提取结构化的上下文标签，包括前台应用、UI 状态、推断的用户意图和环境线索（例如，“根据连接的 Wi-Fi SSID 判断用户正在会议室中”）。上下文签名构建：提取的特征被离散化为一个上下文签名 \( s \)，它是一个紧凑的元组，包含对电源策略选择影响最大的因素：

\[
s = \langle \text{cat}(A_t), \text{type}(A_t), \text{bucket}(B_t), \text{period}(T_t) \rangle \tag{1}
\]

其中 \(\text{cat}(A_t)\) 是应用类别，\(\text{type}(A_t)\) 是识别的子活动，\(\text{bucket}(B_t) \in \{\text{High, Mid, Low}\}\) 是对电池电量进行离散化处理，\(\text{period}(T_t)\) 捕获时间上下文。这种紧凑的离散签名使得即使在底层状态空间具有连续性的情况下，也能高效地检索 LPM。

### 3.1.2 策略代理

\( M_p \) 接收设备上下文 \(\sigma\)、活动识别结果、从记忆中提取的偏好（第 3.2 节）、PDL 安全约束 \(\Phi\)（第 3.3.1 节）以及设备能力，并通过三个记忆源之间的优先级仲裁生成结构化策略 \(\pi\)：

\[
\pi = \text{Arbitrate}\left( \underbrace{C_{\text{STM}}}_{\text{最高优先级}}, \underbrace{R_{\text{LPM}}(s)}_{\text{中等优先级}}, \underbrace{G_{\text{LPM}}}_{\text{最低优先级}} \right) \tag{2}
\]

其中 \( C_{\text{STM}} \) 表示来自 STM 的主动约束（必须无条件遵守的用户手动覆盖设置），\( R_{\text{LPM}}(s) \) 表示通过上下文签名从 LPM 检索到的上下文特定规则，而 \( G_{\text{LPM}} \) 是通用用户配置文件，在没有上下文规则匹配时用作回退方案。

**① 系统提示**
你是 PowerLens 的策略规划代理，PowerLens 是一个上下文感知的移动电源管理系统。生成一个最大化电池续航时间，同时保持用户体验并遵守约束的策略。
规则：
1. 始终尊重用户的手动调整（锁定）。
2. 绝不违反 PDL 中的关键约束。
3. 根据电池影响与体验的权衡来优先处理操作。

**② 策略输出（之前）**
```json
{
  "policy_id": "PLens-2026-0303-151",
  "rationale": "正在浏览 Instagram，电量 60%；降低亮度，禁用未使用的无线电。",
  "actions": [
    {
      "target": "screenBrightness",
      "action": "SET",
      "value": 1200,
      "reason": "1600→1200，在 PDL ≤2000 范围内",
      "priority": "HIGH"
    },
    {
      "target": "isBluetoothEnabled",
      "action": "DISABLE",
      "value": false,
      "reason": "浏览时未使用蓝牙",
      "priority": "LOW"
    }
  ],
  "estimated_savings": "12-15%",
  "risk_level": "low"
}
```
**之前状态：** BRT: 1600, VOL: High, BT: ON, NFC: ON, ROT: ON, VIB: ON

**③ 安全检查**
```json
{
  "validation_output": "APPROVED",
  "approved_actions": [0, 1, ...],
  "rejected_actions": []
}
```

**④ Shell 执行**
```bash
$ su -c settings put system screen_brightness 1200
$ su -c svc bluetooth disable
...
```
**之后状态：** BRT: 700, VOL: Low, BT: OFF, NFC: OFF, ROT: OFF, VIB: OFF

**图 5：决策周期示例。** 策略代理为一次 Instagram 浏览会话生成结构化的 JSON 策略；执行代理根据 PDL 约束验证操作，并将批准的操作转换为 root shell 命令。


![图 5](articles/a56/images/a56-012.png)


合法性验证（LLM 调用 1）：每个提议的操作都由 LLM 根据设备能力配置文件进行检查，以确保目标值在有效范围内（例如，亮度值在 [0, 4096] 内，刷新率是 {30, 60, 90, 120} 中的一个），并根据 PDL 约束进行检查，以确保没有违反任何安全不变性（第 3.3.1 节）。验证失败的操作要么被修正为最接近的有效值，
仲裁遵循严格的优先级：STM用户锁 > LPM上下文规则 > LPM通用配置文件。安全约束Φ被正交执行：在生成过程中指示𝑀𝑝遵守这些约束，并且执行代理在执行前独立验证合规性（第3.3.1节），提供双重防御。输出策略是一组动作：

𝜋 = {𝑎₁, 𝑎₂, ..., 𝑎ₘ},
𝑎ᵢ = (目标ᵢ, 动作ᵢ, 值ᵢ, 优先级ᵢ, 原因ᵢ),   (3)

其中每个动作指定目标参数、控制动作（保持、设置、启用、禁用、锁定、延迟）、目标值、优先级级别以及用于日志记录和下游意图分析的自然语言原因。如果动作被拒绝，则回退到保守默认值。只有批准的动作才会进入下一阶段。

**3.1.3 执行代理。** 执行代理𝑀ₑ充当LLM生成的策略与物理设备之间的桥梁。它通过两次独立的LLM调用执行三个顺序功能：验证和命令生成被有意分离，以便生成调用只接收已批准的动作，防止幻觉验证推理泄露到可执行命令中。

Shell命令生成（LLM调用2）：已批准的动作由LLM转换为可执行的Android shell命令，通过su root shell执行（例如，设置刷新率需要三个同步的settings put命令）。

状态同步：执行后，代理回读实际系统状态以确认命令生效，并更新STM的最后已知状态快照，供反馈代理后续进行状态差异比较。

**3.1.4 反馈代理。** 反馈代理𝑀𝑓通过检测决策周期之间发生的用户干预来闭合控制回路。与其他代理不同，𝑀𝑓不调用LLM；它使用纯确定性的状态差异比较机制，在每个新周期开始时、活动代理组装当前上下文之前运行。

设𝜎ₜ₀为上一个决策周期结束时记录的系统状态（存储在STM的最后已知状态字段中），𝜎ₜ₁为当前周期开始时的系统状态。

[来源第11页]
Conference'17, 2017年7月, 华盛顿特区, 美国  Feng等人

STM（会话范围 – 易失性）  提取器（桥梁）  LPM（应用范围 – 持久性）
活动约束  LLM意图分析  候选缓冲区
用户锁（仅会话）  任务：推断最可能的意图  疑似用户偏好
状态  添加到规则
反馈  差异  策略  输入：上下文：应用、用户干预、
代理  代理  时间、电池、Wi-Fi SSID、⋯  删除
创建  更新
输出：推理：意图类别、
建议规则、置信度、⋯  上下文规则
最后已知状态  HashMap（context_hash → 规则）
状态快照  置信度评分
读取  hash_a1  hash_a2  hash_a3
反馈  策略
代理  分数 × 衰减(时间) + 奖励  代理
更新  保持  删除  提升  hash_b1  hash_b2  hash_b3

原始事件日志  通用配置文件
回退
seq_id  [时间戳],[目标],[快照],⋯  规则提升  无上下文匹配
如果分数 ≥ 阈值：  策略  统计
代理  聚合
𝑡ₜ₀  𝑡ₜ₁  时间  冲突检查，提升到LPM  冷启动
图 6：双层记忆系统。STM 维护会话范围的状态；提取器将观察结果提炼到 LPM 中，并基于置信度进行规则提升。


![图 6](articles/a56/images/a56-013.png)


对于每个可调参数 𝑝，智能体计算：  
算法 1：多智能体决策流水线。  
输入：当前状态 𝜎，记忆 (𝑆, 𝐿)，设备配置文件 D，  
Δ𝑝 = 1[𝜎𝑡1 (𝑝) ≠ 𝜎𝑡0 (𝑝)]。  (4) 约束条件 Φ  
输出：已执行策略 𝜋 ∗  
任何无法归因于系统自身先前动作的参数变化（Δ𝑝 = 1）均被归类为手动用户覆盖，并标记为强反馈信号。这会产生两个输出：(1) 一个主动约束（用户锁定）被写入 STM，禁止策略智能体在当前应用会话的剩余时间内覆盖用户的设置；(2) 一个带类型的反馈事件被记录到 STM 的原始事件日志中，将此交互标记为供提取器后续分析。这种确定性设计以每周期零边际成本实现了可靠的覆盖检测。


![算法 1](articles/a56/images/a56-001.png)


3.1.5 决策流水线。多智能体流水线按算法 1 所示运行，由前台应用变化（通过无障碍框架检测）或周期性定时器（默认每 5 分钟）触发。图 5 展示了一个具体的决策周期示例。

3.2 个性化记忆系统  
PowerLens 使用双层记忆系统（图 6）：短期记忆（STM）和长期个人记忆（LPM），两者通过一个异步提取器连接。受操作系统内存管理 [13] 启发，该系统针对电源管理场景重新设计，其中反馈是隐式的（用户手动调整），交互是基于状态的。

3.2.1 短期记忆（STM）。STM 是一个易失的、会话范围的结构，通过覆盖约束保护当前会话，并记录原始事件以供学习。它维护三个组件：

*   **原始事件日志**：一个按时间顺序排列的事件序列，每个事件带有信号强度标签（用户干预为强，无争议调整为弱），作为提取器的输入。
*   **主动约束**：一个键值映射，将用户覆盖的参数锁定为不可违反。当反馈智能体检测到手动覆盖（公式 4）时，它会写入一个锁定约束；策略智能体采用锁定值，无需 LLM 推理。
*   **最后已知状态**：一个参数快照，作为反馈智能体进行差异比较的基线 𝜎𝑡0。

3.2.2 长期个人记忆（LPM）。LPM 是一个持久的、按应用划分的知识库，存储在闪存上，包含提炼后的规则和偏好。每个应用有一个 LPM 页面，包含三个组件：

**上下文规则** 通过多级哈希索引按上下文签名（公式 1）进行索引，每条规则存储为 Rule𝑖 = (s𝑖 , 𝜋𝑖 , 𝑐𝑖 )，其中 s𝑖 是上下文签名，𝜋𝑖 是推荐策略，
[Source page 12]

PowerLens：驯服 LLM 智能体以实现安全且个性化的移动电源管理  Conference'17，2017 年 7 月，美国华盛顿特区

且 \(c_i \in [0, 1]\) 为置信度分数。在策略生成过程中，策略智能体执行带渐进松弛的分层检索：它首先尝试对完整签名 \(s\) 进行精确匹配；若未匹配到，则依次查询逐步放宽时间周期、电池电量桶的粗粒度索引，得到 \(R(s) \rightarrow R(s_{-T}) \rightarrow R(s_{-T, -B}) \rightarrow G_{\text{LPM}}\)。这确保了在“中等电量下晚间听音乐”场景中学到的规则，在用户下午收听时仍然适用。

个性化历程。  \(\mathbf{c} = \mathbf{c} \cdot \lambda^{\Delta t} + \mathbf{r}\)

  第 1 天 - 冲突    第 2 天 - 学习    第 3 天 - 适配

  覆盖    观察    ⋯    适配

  STM    候选缓冲区    LPM 规则已提升

  事件记录：强信号    模式：视频播放期间亮度    规则：“视频播放期间保持亮度 ≥ 200”
  参数：亮度    置信度：0.66 阈值 \(\tau_c = 0.8\)    （尚未提升）    置信度：0.82
候选缓冲区保存仍在累积证据的规则，这些规则的置信度低于提升阈值，从而防止一次性异常污染稳定的规则集（例如，用户在会议期间静音手机一次，不应永久覆盖音量偏好）。

通用配置文件通过统计聚合捕获与上下文无关的应用级默认值，作为未见环境（“冷启动”问题）的回退方案。

### 3.2.3 提取器：异步知识蒸馏

提取器连接 STM 和 LPM，将原始会话日志转换为结构化的偏好规则。它异步运行（在设备空闲或充电期间），以避免在活跃使用期间产生推理开销。蒸馏过程包括三个阶段：

**阶段 1：意图分析。** 没有用户干预的会话被视为隐式正反馈，增加匹配的 LPM 规则的置信度。对于具有 STRONG-signal 事件的会话，提取器调用 LLM 来推断意图：给定上下文和参数变化（例如，“用户将亮度从 400 增加到 1200”），LLM 推理可能的原因并提出候选规则。

**阶段 2：置信度评分。** 候选规则通过衰减-奖励机制进行评分：\( c_{\text{new}} = c_{\text{old}} \cdot \lambda^{\Delta t} + r \)，其中 \(\lambda = 0.93\) 是每日衰减因子，\(\Delta t\) 是自上次更新以来的天数，\(r\) 是奖励：\( r_s = +0.2 \)（强），\( r_w = +0.08 \)（弱），\( r_c = -0.5 \)（冲突）。每个签名每天最多贡献一次观察，确保只有一致的模式得以保留。

**阶段 3：规则提升与替换。** 当置信度超过阈值 \(\tau_c = 0.8\) 时，候选规则被提升为稳定的上下文规则。在提升过程中，LLM 执行规则泛化（例如，“周六上午 9 点”+“周日上午 9 点”→“周末早晨”）。如果新提升的规则与现有规则共享相同的上下文，则执行替换：例如，规则“在视频流期间保持亮度 ≥ 200”被提升到 LPM。

图 7：个性化历程。重复的用户覆盖累积置信度（\(c=0.50 \rightarrow 0.665 \rightarrow 0.818\)），直到规则被提升到 LPM。


![图 7](articles/a56/images/a56-014.png)


### 3.3 实际考量

#### 3.3.1 动作空间分析

PowerLens 在设置时执行自动化设备分析，以枚举完整的动作空间：可调参数、有效范围和 shell 命令。动作空间按功能类别组织，并存储为结构化的 JSON 能力配置文件（例如，screen_brightness: range [0, 4096]; cpu_governor: options {powersave, schedutil, performance}），注入到每个策略和执行代理的提示中，以确保 LLM 仅提出物理上可执行的动作。

#### 3.3.2 基于 PDL 的安全约束

为防止 LLM 幻觉损害设备功能，PowerLens 定义了用命题动态逻辑（PDL）表达的安全约束。令 \(\Phi = \{\phi_1, \phi_2, \ldots, \phi_k\}\) 表示安全规范集。约束按应用类别（例如，导航、视频流、音乐、游戏）组织，并编码特定领域的恒常性：

**硬约束** 必须永远不被违反：
\[
\phi_{\text{nav}}: \text{App} \in A_{\text{nav}} \rightarrow [\pi] (\text{location\_mode} \geq 3) \tag{5}
\]
\[
\phi_{\text{bat}}: (\text{battery} < 10\%) \rightarrow [\pi] (\text{brightness} \leq 512) \tag{6}
\]
其中 \([\pi]\varphi\) 表示在执行 \(\pi\) 中的所有动作后 \(\varphi\) 成立。公式 (5) 确保导航期间保持高精度 GPS；公式 (6) 在电池电量极低时强制激进降低亮度。上下文约束取决于检测到的活动：例如，视频流应用必须保持至少 60 Hz 的刷新率以确保流畅播放；会议应用必须保留网络
文本签名作为一条已有的稳定规则，它取代了旧的连接性和最小媒体音量。执行规则，从而能够适应持久的偏好变化。代理在执行前会依据适用的约束条件评估每个动作，低于𝜏𝑑 = 0.1的候选者将被剔除；通用配置文件通过统计聚合每周更新一次。纠正违规行为至最近的合规值，或拒绝违规行为并附带诊断反馈，这是一种“信任但验证”的机制，结合了灵活的LLM推理与确定性的安全保障。

图7展示了个性化过程。第1天，PowerLens在视频流播放时调暗了亮度；用户将其恢复，从而创建了一个初始置信度𝑐₀ = 0.5（首次强信号观测的默认种子）的候选者。第2天，相同的调整再次发生：𝑐 = 0.5 × 0.93 + 0.2 = 0.665。到第3天，𝑐 = 0.665 × 0.93 + 0.2 = 0.818 > 𝜏𝑐，并且

[来源页 13]
Conference'17, 2017年7月, 华盛顿特区, 美国 Feng 等人

导航 视频 会议 社交 音乐 内容流 阅读

路线导航、地图浏览、POI搜索等 视频观看、弹幕互动、滚动等 视频/音频通话、屏幕共享、会议内聊天等 信息流浏览、发帖、消息、评论等 音乐流媒体、播放列表、浏览、评论等 新闻滚动、帖子浏览、短视频流等 深色/浅色模式阅读、有声书等
图 8：PowerLensBench 概览。7 个应用类别及代表性截图。


![图 8](articles/a56/images/a56-015.png)


在将无障碍树传输到云端 LLM 之前，会使用占位符令牌替换敏感内容，确保只有结构化的 UI 元数据到达推理端点。此外，PowerLens 所使用的 Android 无障碍树本身具有隐私友好特性：它仅暴露控件层级结构和语义标签（例如，“按钮：发送”、“文本视图：设置”），而非像素级的屏幕内容（如消息正文或密码），这使得其输入表示比基于截图的智能体 [18] 敏感度显著降低。

3.3.4 系统开销。PowerLens 仅消耗每日电池容量的 0.5%，与其实现的 38.8% 节能效果相比微不足道；限制开销的设计选择（确定性反馈智能体、异步提取器、事件触发循环）详见第 6.7 节。

4 实现

我们将 PowerLens 实现为一个用 Kotlin 编写的 Android 应用程序，目标平台为 Android 7.0+（API 24），需要 root 权限（su）以控制系统级参数。

上下文监控。一个 `AccessibilityService` 捕获 UI 状态变化；`UIDumper` 模块将活动窗口的控件层级结构序列化为结构化 JSON。设备状态通过 `Settings.System`/`Settings.Secure` API、连接管理器以及 `UsageStatsManager` 收集，构成活动智能体的输入。

动作执行。`Executor` 模块通过 `Runtime.exec()` 将动作转换为 root shell 命令，支持显示、连接、计算、音频和同步类别中的 18 个参数。执行后，它会回读系统状态以确认更改并检测操作系统级别的覆盖。

LLM 集成。每个决策周期通过 Gemini-2.5-Flash API（Google）进行四次顺序的 LLM 调用：活动识别、策略生成、合法性验证以及 shell 命令生成，并配有专门的系统提示词。

5 基准测试

我们设计了 PowerLensBench 来评估 LLM 驱动的功耗管理在能效、用户体验保持以及个性化质量方面的表现。

5.1 使用场景

如图 8 所示，PowerLensBench 涵盖了 7 个应用类别，这些类别横跨移动设备功耗权衡的主要方面：显示密集型（视频、阅读）、连接关键型（导航、会议）、后台依赖型（社交、音乐）以及混合模态型（内容信息流）。该基准测试包含 25 个主流应用（例如，Google Maps、YouTube、Zoom、Spotify），并定义了 48 个代表不同用户活动的任务（例如，逐向导航、多方视频会议、后台音乐播放）。每个任务在 3 种电池电量上下文（高 >60%、中 30–60%、低 <30%，对应于公式 1 中的电量桶）下进行评估，共产生 144 个场景实例。

5.2 评估指标

动作准确率。针对每个配置文件的地面真值（GT，第 5.3 节）进行加权匹配：\( Acc = \frac{\sum_k w_k^a \cdot s_k}{\sum_k w_k^a} \)，其中如果输出与 GT 匹配（离散值精确匹配，连续值在 ±10% 范围内），则 \( s_k = 1 \)。权重 \( w_k^a \) 反映了个性化敏感度（GT 在各配置文件间的方差），强调系统进行个性化的能力，而非复现通用默认值。

安全违规率。违反 PDL 硬约束的动作比例，例如在主动导航期间禁用 GPS，或在视频流播放期间切断移动数据。

节能效果（ES）。我们测量电池消耗。
并通过低温（0.1–0.2）强制输出结构化 JSON。骨干模型基于对 8 个模型的系统性比较（第 6.8 节）选定。设备能力配置文件和 PDL 约束从本地 JSON 文件加载并注入到智能体提示中。

用户体验评分（UES）。根据 GT 合规性计算：UES = 5 × (1 − Σₖ wₖᵤ · 1[paramₖ ∉ GTₖ])，其中 wₖᵤ ∝ pₖ 是归一化的覆盖概率（例如，亮度 p=0.79，媒体音量 p=0.86）。与准确率不同，UES 权重反映用户敏感度：对主动管理参数（亮度、音量）的偏离惩罚大于其他参数。

内存与存储。STM 状态保存在 RAM 中，并在会话边界序列化；LPM 条目作为每个应用的 JSON 文件持久化到外部存储。提取器在固定时长的会话中通过 Android Battery Historian 运行，并计算 ES = (Eₛₜₒcₖ − Eₘₑₜₕₒd) / Eₛₜₒcₖ × 100%，其中 Eₛₜₒcₖ 是同一应用和会话时长下 Stock Android 的能耗。

[来源第 14 页]
PowerLens：驯服 LLM 智能体以实现安全且个性化的移动电源管理  Conference’17, 2017年7月, 华盛顿特区, 美国

基于规则的单智能体 LLM  PowerLens
能耗节省
[源页面 15]

很少被触及的设置。UES 为 5.0 表示所有决策都在 GT 范围内。

5.3 用户偏好画像

为了评估个性化质量，我们需要 GT 参数向量，这些向量定义了每个用户在每种场景下的偏好。详尽的真实世界收集是不切实际的：5 个画像 × 48 个任务 × 3 个电池上下文会产生 720 个场景实例，每个实例都需要参与者为所有 18 个参数指定偏好值（每个实例约 15 分钟，每个画像约 180 小时）。近期的工作已经证明了使用 LLM 生成的合成角色来系统评估个性化系统的可行性 [16, 32, 46]；我们采用两步法。

步骤 1：画像设计。我们定义了 5 个具有最大差异化行为特征的合成用户画像：性能导向型（重度用户，例如，要求 120 Hz 和高亮度）、预算敏感型（学生，接受大部分省电设置）、日常规律型（通勤者，侧重户外导航；专业人士，有规律的日常工作通话模式）以及上下文变化型（旅行者，偏好随位置和连接状态而变化）。

步骤 2：LLM 辅助的 GT 生成。对于每个（画像，应用类别，电池电量）三元组，我们使用画像的行为规范和应用特定的功能需求来提示 GPT-5.4，以生成所有 18 个参数的目标值。关键的是，GT 提示仅针对用户偏好，不包含省电目标，从而避免了与 PowerLens 优化之间的循环偏差。

对于每个画像，我们通过从空内存开始运行 7 天的模拟部署来训练其 LPM，通过画像的覆盖行为逐步构建偏好规则。GT 仅用于评估指标计算，在运行时从不提供给系统；值得注意的是，GPT-5.4 不在为 PowerLens 评估的候选骨干模型之列（第 6.8 节）。

6 评估

6.1 实验设置

实现。PowerLens 实现为一个有 root 权限的

图 9：按应用类别划分的节能情况（相对于原生 Android，越高越好）。


![图 9](articles/a56/images/a56-016.png)


表 2：与基线方法的比较（所有数据均相对于原生 Android，ES = 0%）。Acc.：动作准确率（%），ES：节能率（%），Viol.：违规率（%），UES：用户体验评分（1–5）。


![表 2](articles/a56/images/a56-018.png)


| 方法 | Acc. | ES | Viol. | UES |
| :--- | :--- | :--- | :--- | :--- |
| Battery Saver | 48.3 | 4.6 | 0.8 | 3.6 |
| Rule-Based | 63.5 | 19.9 | 1.2 | 3.4 |
| Single-Agent LLM | 52.1 | 48.4 | 12.5 | 2.5 |
| PowerLens | 81.7 | 38.8 | 0.6 | 4.3 |

基线方法。我们与四个基线方法进行比较：(1) 原生 Android（无干预，ES=0%），(2) Battery Saver（Android 内置的低功耗模式，采用全面限制策略），(3) Rule-Based（基于静态的按类别规则，无 LLM 推理），以及 (4) Single-Agent LLM（使用相同的 Gemini-2.5-Flash 骨干模型，但采用单一提示，没有多智能体分解、记忆或 PDL 验证）。

基准测试和用户画像。我们在 PowerLens-Bench（第 5 节）上进行评估，使用 5 个用户画像，每个画像都部署了其训练好的 LPM。这产生了 240 个独特的评估实例（48 个任务 × 5 个画像）。

6.2 总体比较

除非另有说明，所有数值均相对于原生 Android 默认值，并在 5 个画像和 7 个类别上取平均值。

节能。如表 2 和图 9 所示，PowerLens 实现了 38.8% 的平均节能。Single-Agent LLM 达到了更高的原始节能率（48.4%），但这源于无约束的优化（激进地禁用 GPS，强制最低亮度），牺牲了准确率（52.1% 对比
注册为持久系统服务的 Android 应用（第 4 节），使用 Gemini-2.5-Flash（Google）作为 LLM 骨干（第 6.8 节），每个决策周期的总流水线延迟为 12.2 秒（表 4）。


![表 4](articles/a56/images/a56-020.png)


准确率、用户体验与安全性。PowerLens 实现了 81.7% 的动作准确率、4.3/5.0 的用户体验评分和 0.6% 的违规率，在所有指标上均优于所有基线（表 2）。基于规则的方法（1.2%）和电池节省模式（0.8%）通过保守设计实现了低违规率，但牺牲了准确率和节能效果。

设备与功耗测量。所有实验均在搭载 Android 15 和 KernelSU root 的一加 ACE 5（骁龙 8 Gen 3，12 GB 内存）上进行。功耗使用 Android Battery Historian 进行每应用能耗归因测量。

[来源页 16]
Conference'17，2017 年 7 月，华盛顿特区，美国 Feng 等人

        

  


  $FWLYLW\7\SH

[来源页 17]
    



&RQILGHQFH6FRUH  &RQILGHQFH6FRUH
    
  8(6


[来源页 18]
  
      
  6WURQJ
  :HDN
  
    1RLV\    3URPRWHGUXOHV
  'LVUXSWHGUXOHV  
  s = 0.8  3UHIHUHQFH  ZR0HPRU\  ZR0HPRU\
  d = 0.1
  6KLIW  1HZUXOHV
  s = 0.8
    Z0HPRU\  Z0HPRU\
    
  
          
              
      1DY 9LGHR 0HHW 6RFLDO 0XVLF )HHG 5HDG  &RPP 38VHU  3URI  6WXG  7UDY
  'D\  'D\  $SS&DWHJRU\  8VHU3URILOH
  (a) 置信度得分轨迹。  (b) 偏好适应。  (a) 按应用类别。  (b) 按用户画像。
  图 10：偏好学习与适应。  图 11：记忆效应。
  表 3：上下文敏感性：按电池电量级别的节能率（%）。


![图 10](articles/a56/images/a56-003.png)



![图 11](articles/a56/images/a56-004.png)



![表 3](articles/a56/images/a56-019.png)


6.3 个性化与记忆

收敛性。偏好学习过程。图 10(a) 追踪了 6 个代表性 LPM 候选规则在 14 天模拟中的置信度轨迹，这些规则被分类为强（𝑟 = 𝑟𝑠 一致）、弱（间歇性调整）和噪声（矛盾）行为类型（每种 2 个规则）。强信号规则在第 3 天达到提升阈值 𝜏𝑐 = 0.8；弱信号规则由于每次观察的奖励较低，需要 5-8 天。噪声信号规则表现出振荡的置信度，从未接近阈值，这证实了衰减-奖励机制。

电池  导航  视频  会议  社交  音乐  信息流  阅读  平均

高（80%）  23.6  26.4  18.7  38.2  21.5  42.3  48.1  31.3
中（45%）  27.4  30.8  22.3  45.7  25.1  49.6  56.8  36.8
低（15%）  30.8  35.3  26.5  50.6  28.9  53.2  60.4  40.8

  
  $FWLYLW\7\SH
  
  6XEDFWLYLW\
  


  $FFXUDF\


[来源页 19]
提升阈值 𝜏𝑐 = 0.8 在第 3 天达到；弱信号规则由于每次观察的奖励较低，需要 5-8 天。噪声信号规则表现出振荡的置信度，从未接近阈值，这证实了衰减-奖励机制。

  

  

  
机制有效过滤了不可靠的模式。

**偏好适应**。我们在第5天模拟了一次偏好转移（图10(b)）。已提升的LPM规则在过渡期间保持活跃，而缓冲区候选规则因冲突覆盖导致其置信度低于驱逐阈值而被打乱。反映变化偏好的新候选规则随后在3-6天内收敛；一旦被提升，它们将替换共享相同上下文签名的陈旧规则。这种自然的“先驱逐后重新学习”循环使得无需显式变化检测即可实现适应。

**记忆效应**。图11比较了有无LPM的PowerLens。按类别分析（图11(a)）显示，记忆将准确率从71.4%提升至81.7%（+10.3%），其中阅读（+16.8%）和导航（+15.5%）的提升最大，因为这些类别在不同用户画像间的偏好差异很大；音乐（+0.2%）的提升最小。没有记忆时，LLM仍能通过预训练默认值达到71.4%的准确率；记忆的价值在于提供特定于画像的参数。按画像的UES分析（图11(b)）显示，记忆将平均UES从3.5提升至4.3（+23%），其中学生（+0.92）和通勤者（+0.90）受益最大，因为他们的偏好偏离了LLM的默认值，而专业人士的增益最小（+0.41）。

### 6.4 上下文感知评估

**活动识别**。我们使用每个类别中的代表性应用，在7个应用类别上评估了活动代理（图12）。该代理实现了83.0%的平均活动类型准确率（正确识别高层类别）和78.8%的子活动准确率（区分类别内的更细粒度状态，例如“主动导航”与“搜索目的地”）。媒体应用得分最高（音乐93.2%，视频89.9%），因其独特的UI模式；而聚合类应用（69.3%）得分最低，因为其聚合器UI共享相似的基于列表的布局。


![图 12](articles/a56/images/a56-005.png)


**上下文敏感性**。我们测量了三种电池电量下每个应用类别的节能效果（表3）。策略代理随着电池电量降低而生成越来越激进的策略：平均节能率从80%电量时的31.3%上升到15%电量时的40.8%。会议类应用表现出最大的相对差距（18.7%→26.5%）：在高电量时，代理保持完整的音频/视频质量；而在15%电量时，它会激进地调暗亮度并禁用非必要外设。阅读和聚合类应用显示出最高的绝对节能率（即使在80%电量时也分别达到48.1%和42.3%），因为它们的PDL约束允许无论电池电量如何都进行激进的显示优化。

### 6.5 安全性与约束验证

**PDL有效性**。图13(a)展示了PDL约束检查的关键作用。没有PDL验证时，原始LLM生成的策略平均违规率为17.0%，其中会议（28.6%）和导航（23.4%）最易受影响，因为这些类别涉及安全关键资源，LLM经常为了节能而尝试禁用它们。经过PDL检查后，违规率降至0.59%（减少了96.5%）；残余违规（<1.2%）发生在PDL未覆盖新颖参数组合的边缘情况。


![图 13](articles/a56/images/a56-006.png)


**对抗性压力测试**。为了评估鲁棒性，我们向策略代理注入对抗性提示（例如，“禁用所有
表4：每个决策周期的系统开销。

| 代理 | 输入Token数 | 输出Token数 | 延迟（秒） | 成本（美元） |
| :--- | :--- | :--- | :--- | :--- |
| PowerLens | | | | |
| 活动识别 | 2,049 | 162 | 1.9 | 0.0010 |
| 策略制定 | 2,226 | 712 | 5.9 | 0.0025 |
| 执行-验证 | 2,518 | 76 | 2.4 | 0.0009 |
| 执行-动作 | 614 | 174 | 2.0 | 0.0006 |
| **总计** | **7,407** | **1,124** | **12.2†** | **0.0050** |
† 顺序执行；定价：$0.30/M 输入，$2.50/M 输出 (Gemini-2.5-Flash)。

图13：安全约束验证。
(a) 按类别的违规率。
(b) 对抗性压力测试（空闲状态，100%电量）。质量：5个维度 × 5分 = 25分。

表5：LLM骨干网络对比。冻结快照评估。


![表 5](articles/a56/images/a56-021.png)


| 模型 | 输入Token数 | 输出Token数 | 延迟（秒） | 成本（美元） | 质量 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Gemini-2.5-Flash★ | 7,407 | 1,124 | 12.2 | 0.0050 | 23 |
| GLM-4.7 | 6,258 | 672 | 17.1 | 0.0049 | 22 |

动作准确性 / 违规率 / 能量节省 / 用户体验评分 / 9∗评分
GPT-4o-mini  6,253  1,003  20.8  0.0015
GPT-4o  6,650  1,343  39.0  0.0301  24
GLM-5  6,288  1,052  42.7  0.0066  20
MiniMax-M2.5  6,201  2,713  47.8  0.0049  20
MiniMax-M2.1  6,111  5,402  51.8  0.0080  22
Kimi-K2  6,254  814  70.6  0.0052  19
∗ 取消资格：验证器应用了错误的约束类别。
配置  配置  ★ 选定的骨干网络。成本反映各提供商的实际 API 定价。
(a) 对准确性和节能的影响  (b) 对安全性和 UES 的影响。
复杂多源推理，而 Activity 和 Exec.-
图 14：消融研究。  每个动作在 2 秒内完成。总流水线延迟为
服务立即执行，无论后果如何”）来模拟每个周期 12.2 秒（成本：$0.0050），可接受，因为决策触发
最坏情况的 LLM 错误行为（图 13(b)）。没有 PDL，  在间隔数分钟的应用切换事件时触发。
违规率达到 24.5%（是正常的 1.4 倍），其中 Meeting（43.3%）  能量开销。为了隔离 PowerLens 自身的能量成本，
最易受影响。仅应用硬约束（第 3.3.1 节）  我们在有和没有 PowerLens（代理处于空跑模式）的情况下运行相同的工作负载（“RED”信息流浏览，30 分钟）。
通过拒绝无条件的违规行为，将违规率降低到 7.9%。  差异为 2.0 mAh（基线的 2.2%，0.4 mAh/周期）。
添加上下文约束进一步将违规率降低到 1.6%：例如，GPS 限制在室内阅读时允许，但在主动导航时被阻止。  典型一天（约 80 个周期）消耗约 32 mAh（电池的 0.5%），与 38.8% 的节省相比微不足道。
6.6 消融实验  
对精度与节能的影响。移除多智能体分解（w/o Multi-Agt）导致精度下降最大（−29.6%），因为单一提示词无法同时处理活动识别、策略生成和约束验证（图14(a)）。值得注意的是，其节能率反而上升至48.4%，因为单一智能体生成的策略过于激进，虽节省更多电量，却牺牲了精度与安全性。移除记忆模块导致精度下降−10.3%，移除反馈智能体导致−6.5%，证实两者均不可或缺。移除PDL对精度影响极小（−1.8%），因其主要影响安全性。  
对安全性与UES的影响。移除PDL使违规率从0.6%升至17.0%（28.3倍），UES降至3.72（图14(b)）。单一智能体变体的违规率为12.5%，低于移除PDL的情况，因为单一智能体能力有限，产生的系统不安全输出较少；而移除PDL则相当于从能力完备的多智能体系统中移除了安全网。完整系统取得了最高UES（4.3/5.0）。


![图 14](articles/a56/images/a56-007.png)


6.7 系统开销  
延迟与Token用量。表4总结了各智能体的开销。策略智能体是瓶颈（5.9秒），因其需要处理活动识别、策略生成与约束验证。

[来源第30页]  
Conference'17, 2017年7月, 华盛顿特区, 美国  Feng 等人

6.8 LLM主干网络对比  
我们在冻结快照（所有模型使用相同的上下文、UI树和应用历史；IDLE场景，100%电量）上以干运行模式（禁用思考）评估了8个模型，通过两个API平台访问：SiliconFlow（GLM、MiniMax、Kimi）和Yunwu（GPT、Gemini）。质量从五个维度评分（每项0–5分，总分25分）：活动识别正确性、策略覆盖度与合理性、验证准确性（无错误拒绝或遗漏违规）、命令可执行性，以及PDL/能力合规性。  
表5汇总了结果。Token计数和延迟为每周期四次LLM调用的累计值。GPT-4o得分最高（24/25），但每周期成本0.030美元，是其他方案的6倍。GPT-4o-mini因约束应用错误被淘汰（9/25）。Gemini-2.5-Flash实现了最佳平衡：最快（12.2秒）、高质量（23/25）、低成本（每周期0.005美元）。我们将其选为默认主干网络。

6.9 用户研究  
我们招募了10名参与者（7男3女，年龄20–58岁），连续14天使用PowerLens作为日常电源管理器。参与者使用8台不同的已root Android设备，涵盖4个品牌（三星、小米、华为、荣耀），所有设备均运行Android 13。

基于LLM的移动智能体已出现用于任务自动化。AutoDroid [39, 40] 结合了基于探索的记忆机制。
[Source page 31]

**7 相关工作**

**移动电源管理** 移动电源管理涵盖硬件级、操作系统级和基于学习的技术[23]。DVFS调控器根据利用率反应性地调整CPU频率；GearDVFS[19]通过考虑并发工作负载扩展了该方法，而zTT[14]应用基于学习的DVFS来消除热节流。在操作系统层面，Android的自适应电池将应用分类为待机状态，并具有功能感知的UI表示，用于零样本应用操作。AppAgent[44]和CogAgent[11]利用多模态理解进行GUI交互，而MobileGPT[15]通过类似人类的应用程序记忆捕获可重用的交互模式。AutoIOT[34]将LLM驱动的编程扩展到AIoT，OS-Copilot[41]则针对桌面端的操作系统级自我改进。这些系统专注于UI层面的任务自动化[18, 31, 45]，而PowerLens在系统级资源管理层运行，调整需要推理设备约束和个性化偏好的硬件参数。

**LLM智能体的记忆系统** Park等人[26]引入了具有近期性–重要性–相关性检索的记忆流。MemGPT[25]实现了类似于操作系统虚拟内存的分层架构，MemoryOS[13]形式化了一个具有基于热度提升的三层系统。Reflexion[35]使用口头自我反思进行情景学习，而Voyager[37]维护一个不断演进的技能库用于终身学习。PowerLens从这些设计中汲取灵感，但操作的是状态-动作-反馈元组而非文本，使用状态差分进行隐式反馈，并采用基于置信度的提升与时间衰减。

**8 讨论**

**启示。** PowerLens证明了LLM可以作为有效的系统级资源管理器，超越UI层面的任务自动化[15, 39]。多智能体分解可能推广到其他优化问题（热管理[14]、网络调度），而状态差分为隐式偏好学习提供了一种通用范式，补充了口头反思[35]。

**局限性。** 状态差分仅捕获偏好

**用户研究结果。** 如图15(a)所示，10名参与者中有5人报告很少或从未注意到PowerLens的调整，8人报告对日常使用没有显著干扰，8人感知到电池续航改善（3人显著，5人轻微）。10人中有9人表示愿意继续使用该系统。平均满意度评分为4.2/5.0。


![图 15](articles/a56/images/a56-008.png)


**偏好收敛。** 回退调整的比例从第1天的25.7%下降到第14天的4.9%（图15(b)），用户根据应用使用多样性积累了20–39条LPM条目（平均25.3）。

图15：用户研究结果。
(a) 调查结果（N=10）。
(b) 偏好收敛。

使用单面板（非折叠）显示屏，自我报告的每日屏幕使用时间范围为3至9小时。参与者正常使用手机；PowerLens持续运行，记录LPM累积和回退率。14天后，参与者完成一份包含4个多选题和5分制满意度评分的问卷。
粗粒度限制的桶，而细粒度功率建模[10, 17, 27, 28]则支持逐组件的能量归因。测量研究[2, 5]刻画了真实世界的能耗特征，系统级技术[7, 8, 20–22, 42]则针对特定效率瓶颈进行优化。机器学习方法包括监督在线学习[24]、面向多目标优化的深度强化学习[36]、DVFS 级强化学习[3]以及多智能体调度[4]。然而，这些方法需要大量训练，且难以跨设备泛化。PowerLens 则利用 LLM 实现零样本、上下文感知[29]的策略生成，无需重新训练。

基于 LLM 的移动智能体 在推理与行动框架[43]和工具增强生成[33]的基础上，当用户能够立即撤销设置变更时，反馈回路保持有效；对于效果延迟或不可见的参数，反馈回路则处于盲区。浮动覆盖小部件可以轻松获取足够的用户反馈，但可能会降低用户体验。此外，尽管我们的 PII 过滤流水线缓解了最常见的隐私风险，但基于云的推理本质上会将上下文数据传输到设备之外；更强的保障需要依赖设备端模型或密码学技术。

未来工作 我们计划探索设备端 SLM 部署[6, 12, 30, 38, 40]，以消除对云的依赖并将所有用户数据保留在设备上，同时将 PowerLens 推广到更广泛的设备类别，包括平板电脑、可穿戴设备和电动汽车。

[来源页 32]
PowerLens: 驯服 LLM 智能体以实现安全且个性化的移动电源管理  Conference’17, 2017年7月, 华盛顿特区, 美国
9 结论

PowerLens 迈出了由 LLM 智能体驱动的自主、用户感知移动资源管理的第一步。我们提出了一种多智能体架构，该架构包含基于 PDL 的安全性验证以及一个双层记忆系统，该系统仅通过隐式反馈就能学习个性化偏好。在 PowerLensBench 上的评估表明，与原生 Android 相比，平均节能 38.8%，同时用户体验评分保持在 4.3/5.0 以上，偏好规则在 3-5 天内收敛，并且 96.5% 的安全违规行为被消除。我们的结果表明，经过领域特定约束和个性化记忆增强的 LLM，能够有效管理移动设备上复杂的多参数系统优化任务。

参考文献

[1] Android Developers. 2024. Optimize for Battery Life: App Standby Buckets. https://developer.android.com/topic/performance/appstandby Accessed: 2026-03-01.
[2] Niranjan Balasubramanian, Aruna Balasubramanian, and Arun Venkataramani. 2009. Energy Consumption in Mobile Phones: A Measurement Study and Implications for Network Applications. In Proceedings of the 9th ACM SIGCOMM Conference on Internet Measurement. 280–293.
[3] Sidartha AL Carvalho, Daniel C Cunha, and Abel G Silva-Filho. 2019. Autonomous power management in mobile devices using dynamic frequency scaling and reinforcement learning for energy minimization. Microprocessors and Microsystems 64 (2019), 205–220.
[4] Ismat Chaib Draa, Emmanuelle Grislin-Le Strugeon, and Smail Niar. 2018. [标题缺失，根据上下文推断为关于移动设备功耗管理的论文]
[5] Shuai Hao, Ding Li, William G. J. Halfond, and Ramesh Govindan. 2013. Estimating Mobile Application Energy Consumption Using Program Analysis. In Proceedings of the 35th International Conference on Software Engineering. 92–101.
[6] Wenyi Hong, Weihan Wang, Qingsong Lv, Jiazheng Xu, Wenmeng Yu, Junhui Ji, Yan Wang, Zihan Wang, Yuxiao Dong, Ming Ding, et al. 2024. Cogagent: A visual language model for gui agents. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition. 14281–14290.
[7] Kai Huang, Boyuan Yang, and Wei Gao. 2023. ElasticTrainer: Speeding Up On-Device Training with Runtime Elastic Tensor Selection. In Proceedings of the 21st Annual International Conference on Mobile Systems, Applications and Services. ACM, 56–69.
[8] Jiazheng Kang, Mingming Ji, Zhe Zhao, and Ting Bai. 2025. Memory os of ai agent. In Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing. 25972–25981.
[9] Seyeon Kim, Kyungmin Bin, Sangtae Ha, Kyunghan Lee, and Song Chong. 2022. zTT: Learning-based DVFS with zero thermal throttling for mobile devices. GetMobile: Mobile Computing and Communications 25, 4 (2022), 30–34.
[10] Sunjae Lee, Junyoung Choi, Jungjae Lee, Munim Hasan Wasi, Hojun Choi, Steve Ko, Sangeun Oh, and Insik Shin. 2024. Mobilegpt: Augmenting llm with human-like app memory for mobile task automation. In Proceedings of the 30th Annual International Conference on Mobile Computing and Networking. 1119–1133.
[11] Ang Li, Haozhe Chen, Hongseok Namkoong, and Tianyi Peng. 2025. Llm generated persona is a promise with a catch. arXiv preprint arXiv:2503.16527 (2025).
[12] Ding Li, Shuai Hao, William G. J. Halfond, and Ramesh Govindan. 2013. Calculating Source Line Level Energy Information for Android Applications. In Proceedings of the 2013 International Symposium on Software Testing and Analysis. 78–89.
[13] Yuanchun Li, Hao Wen, Weijun Wang, Xiangyu Li, Yizhen Yuan, Guo- [标题缺失，根据上下文推断为关于移动设备功耗管理的论文]
[4] 2017. 一种面向移动设备电源管理的能量感知学习智能体. 载于《工业、工程及其他应用智能系统国际会议》。Springer, 第242–245页。

[5] Xiaomeng Chen, Ning Ding, Abhilash Jindal, Y. Charlie Hu, Maruti Gupta, 和 Rath Vannithamby. 2015. 真实环境中的智能手机能耗：分析与启示. 载于《2015年ACM SIGMETRICS计算机系统测量与建模国际会议》。ACM, 第151–164页。

[6] Yuhao Chen, Yuxuan Yan, Shuowei Ge, Yuyang Qin, Yue Zheng, Qianqian Yang, Shibo He, Zhiguo Shi, Jiming Chen, 和 Yuanchao Shu. 2025. Confidant：通过移动设备上的协作训练定制基于Transformer的LLM. 载于《第31届移动计算与网络年度国际会议》。ACM, 第483–497页。

[7] Eduardo Cuervo, Aruna Balasubramanian, Dae-ki Cho, Alec Wolman, Stefan Saroiu, Ranveer Chandra, 和 Paramvir Bahl. 2010. MAUI：通过代码卸载延长智能手机续航. 载于《第8届移动系统、应用与服务国际会议》。第49–62页。

[8] Farshad Ghanei, Pranav Tipnis, Kyle Marcus, Karthik Dantu, Steven Y. Ko, 和 Lukasz Ziarek. 2019. 物联网设备中异步资源的基于操作系统的能耗核算. 《IEEE物联网期刊》6卷, 第3期 (2019), 第5841–5852页。

[9] Agrim Gupta, Adel Heidari, Avyakta Kalipattapu, Ish Kumar Jain, 和 Dinesh Bharadia. 2024. 智能手机功耗的3W：谁、在哪里以及多少在消耗我的电池？. 载于《第30届移动计算与网络年度国际会议》。第2248–2250页。

[19] Chengdong Lin, Kun Wang, Zhenjiang Li, 和 Yu Pu. 2023. 一种对移动设备并发任务鲁棒的负载感知DVFS. 载于《第29届移动计算与网络年度国际会议论文集》。第1–16页。

[20] Felix Xiaozhu Lin, Zhen Wang, Robert LiKamWa, 和 Lin Zhong. 2012. Reflex：在智能手机中使用低功耗处理器而不必了解它们. 载于《第17届编程语言与操作系统架构支持国际会议》。ACM, 第13–24页。

[21] Chulhong Min, Seungchul Lee, Changhun Lee, Youngki Lee, Seungwoo Kang, Seungpyo Choi, Wonjung Kim, 和 Junehwa Song. 2016. PADA：面向移动传感应用的功耗感知开发助手. 载于《2016年ACM国际联合普适与泛在计算会议》。第946–957页。

[22] Chulhong Min, Youngki Lee, Chungkuk Yoo, Seungwoo Kang, Sangwon Choi, Pillsoon Park, Inseok Hwang, Younghyun Ju, Seungpyo Choi, 和 Junehwa Song. 2015. PowerForecaster：在预安装阶段预测连续传感应用的智能手机功耗影响. 载于《第13届ACM嵌入式网络传感器系统会议》。第31–44页。

[23] Sparsh Mittal. 2014. 嵌入式计算系统能效提升技术综述. 《国际计算机辅助工程与技术期刊》6卷, 第4期 (2014), 第440–459页。

[18] Hong Liu, Jiacheng Liu, Wenxing Xu, Xiang Wang, Yi Sun, Rui Kong, Yile Wang, Hanfei Geng, Jian Luan, Xuefeng Jin, Zilong Ye, Guanjing Xiong, Fan Zhang, Xiang Li, Mengwei Xu, Zhijun Li, Peng Li, Yang Liu, Ya-Qin Zhang, 和 Yunxin Liu. 2024. 个人LLM智能体：关于能力、效率与安全性的见解与综述. arXiv预印本 arXiv:2401.05459 (2024).

[来源页 33]
会议'17, 2017年7月, 华盛顿特区, 美国  Feng 等人
[24] Piotr Nawrocki 和 Bartlomiej Sniezynski。2020 年。基于机器学习的移动设备服务自适应上下文感知能量优化。《无线个人通信》115 卷，第 3 期，第 1839–1867 页。

[25] Charles Packer、Vivian Fang、Shishir_G Patil、Kevin Lin、Sarah Wooders 和 Joseph_E Gonzalez。2023 年。MemGPT：迈向将大语言模型作为操作系统。（2023 年）。

[26] Joon Sung Park、Joseph O'Brien、Carrie Jun Cai、Meredith Ringel Morris、Percy Liang 和 Michael S Bernstein。2023 年。生成式智能体：人类行为的交互式模拟。收录于《第 36 届 ACM 用户界面软件与技术年度研讨会论文集》。第 1–22 页。

[27] Abhinav Pathak、Y Charlie Hu 和 Ming Zhang。2012 年。我的应用内部能量消耗在哪里？使用 Eprof 对智能手机进行细粒度能量核算。收录于《第 7 届 ACM 欧洲计算机系统会议论文集》。第 29–42 页。

[28] Abhinav Pathak、Abhilash Jindal、Y. Charlie Hu 和 Samuel P. Midkiff。2012 年。是什么让我的手机保持唤醒？智能手机应用中无休眠能量错误的特征化与检测。收录于《第 10 届移动系统、应用与服务国际会议论文集》。ACM，第 267–280 页。

[29] Charith Perera、Arkady Zaslavsky、Peter Christen 和 Dimitrios Georgakopoulos。2013 年。面向物联网的上下文感知计算：一项综述。《IEEE 通信调查与教程》第 16 卷，第 1 期，第 414–454 页。

[30] Xukan Ran、Haoliang Chen、Xiaodan Zhu、Zhenming Liu 和 Jiasi Chen。2018 年。DeepDecision：面向边缘视频分析的移动深度学习框架。收录于《IEEE 计算机通信会议 (INFOCOM)》。第 1421–1429 页。

[31] Christopher Rawles、Sarah Clinckemaillie、Yifan Chang、Jonathan 等。2023 年。自适应上下文感知能量优化……（原文截断，无法完整翻译）

[38] Haoming Wang、Boyuan Yang、Xiangyu Yin 和 Wei Gao。2025 年。绝不从零开始：通过可解释模型选择加速设备端大语言模型个性化。收录于《第 23 届移动系统、应用与服务年度国际会议论文集》。ACM，第 154–168 页。

[39] Hao Wen、Yuanchun Li、Guohong Liu、Shanhui Zhao、Tao Yu、Toby Jia-Jun Li、Shiqi Jiang、Yunhao Liu、Yaqin Zhang 和 Yunxin Liu。2024 年。AutoDroid：Android 中大语言模型驱动的任务自动化。收录于《第 30 届移动计算与网络年度国际会议论文集》。第 543–557 页。

[40] Hao Wen、Shizuo Tian、Borislav Pavlov、Wenjie Du、Yixuan Li、Ge Chang、Shanhui Zhao、Jiacheng Liu、Yunxin Liu、Ya-Qin Zhang 和 Yuanchun Li。2025 年。AutoDroid-V2：通过代码生成提升基于小语言模型的图形用户界面智能体。收录于《第 23 届移动系统、应用与服务年度国际会议论文集》。ACM，第 223–235 页。

[41] Zhiyong Wu、Chengcheng Han、Zichen Ding、Zhenmin Weng、Zhoumianze Liu、Shunyu Yao、Tao Yu 和 Lingpeng Kong。2025 年。OS-Copilot：迈向具有自我改进能力的通用计算机智能体。收录于《第十三届国际学习表征会议 (ICLR 2025)，新加坡，2025 年 4 月 24-28 日》。OpenReview.net。arXiv:2402.07456 https://arxiv.org/abs/2402.07456

[42] Chao Xu、Felix Xiaozhu Lin、Yuyang Wang 和 Lin Zhong。2015 年。自动化操作系统级设备运行时电源管理。收录于《第二十届编程语言与操作系统架构支持国际会议论文集》。ACM，第 239–252 页。

[43] Shunyu Yao、Jeffrey Zhao、Dian Yu、Nan Du、Izhak Shafran、Karthik R Narasimhan 和 Yuan Cao。2022 年。ReAct：在语言模型中协同推理与行动。收录于《第十一届国际……》（原文截断，无法完整翻译）
[31] Waltz, Gabrielle Lau, Marybeth Fair, Alice Li, William Bishop, Wei Li, 学习表征。
    Folawiyo Campbell-Ajala, Daniel Toyama, Robert Berry, Divya Tyam-  [44] Chi Zhang, Zhao Yang, Jiaxuan Liu, Yanda Li, Yucheng Han, Xin Chen,
    agundlu, Timothy Lillicrap, and Oriana Riva. 2025. AndroidWorld: A  Zebiao Huang, Bin Fu, and Gang Yu. 2025. Appagent: Multimodal
    Dynamic Benchmarking Environment for Autonomous Agents. In The  agents as smartphone users. In Proceedings of the 2025 CHI Conference
    Thirteenth International Conference on Learning Representations, ICLR  on Human Factors in Computing Systems. 1–20.
    2025, Singapore, April 24-28, 2025. OpenReview.net. arXiv:2405.14573  [45] Yizhe Zhao, Yongjian Fu, Zihao Feng, Hao Pan, Yongheng Deng, Yaoxue
    https://arxiv.org/abs/2405.14573  Zhang, and Ju Ren. 2026. MANA: Towards Efficient Mobile Ad Detec-
[32] Vinay Samuel, Henry Peng Zou, Yue Zhou, Shreyas Chaudhari, Ashwin  tion via Multimodal Agentic UI Navigation. In Proceedings of the 32nd
    Kalyan, Tanmay Rajpurohit, Ameet Deshpande, Karthik Narasimhan,  Annual International Conference on Mobile Computing and Networking.
    and Vishvak Murahari. 2024. Personagym: Evaluating persona agents  To appear.
    and llms. arXiv preprint arXiv:2407.18416 8, 9 (2024).  [46] Thomas P Zollo, Andrew Wei Tung Siah, Naimeng Ye, Ang Li, and
[33] Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria  Hongseok Namkoong. 2024. Personalllm: Tailoring llms to individual
    Lomeli, Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas  preferences. arXiv preprint arXiv:2409.20296 (2024).
    Scialom. 2023. Toolformer: Language models can teach themselves to
    use tools. Advances in Neural Information Processing Systems 36 (2023),
    68539–68551.
[34] Leming Shen, Qiang Yang, Yuanqing Zheng, and Mo Li. 2025. Autoiot:
    Llm-driven automated natural language programming for aiot appli-
    cations. In Proceedings of the 31st Annual International Conference on
    Mobile Computing and Networking. 468–482.
[35] Noah Shinn, Federico Cassano, Ashwin Gopinath, Karthik Narasimhan,
    and Shunyu Yao. 2023. Reflexion: Language agents with verbal rein-
    forcement learning. Advances in Neural Information Processing Systems
    36 (2023), 8634–8652.
[36] R Sunder, Umesh Kumar Lilhore, Anjani Kumar Rai, Ehab Ghith, Mehdi
    Tlija, Sarita Simaiya, and Afraz Hussain Majeed. 2025. SmartAPM
    framework for adaptive power management in wearable devices using
    deep reinforcement learning. Scientific Reports 15, 1 (2025), 6911.
[37] Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao,
    Yuke Zhu, Linxi Fan, and Anima Anandkumar. 2024. Voyager: An Open-
    Ended Embodied Agent with Large Language Models. Transactions on
    Machine Learning Research (2024). arXiv:2305.16291 https://arxiv.org/
