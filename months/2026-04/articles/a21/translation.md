# 帮决策者对 Kotlin Multiplatform（KMP）说「是」

![Ekaterina Volodko](articles/a21/images/a21-001.jpg)

*本文由 Touchlab 的外部贡献者撰写。*

![Justin Mancinelli](articles/a21/images/a21-002.webp)

#### Justin Mancinelli

Touchlab 客户服务副总裁，负责客户服务战略与复杂技术交付。他与工程负责人合作，覆盖移动应用、SDK、开发者工具、Kotlin Multiplatform 和 Compose Multiplatform。十余年帮助软件企业落地的经验，让他专注于把产品与工程目标变成可交付的结果。

[LinkedIn](https://www.linkedin.com/in/justinmancinelli/)

![Samuel Hill from Touchlab](articles/a21/images/a21-003.webp)

#### Samuel Hill

Samuel Hill：Touchlab 工程副总裁，负责工程战略，支持构建 Android 与 iOS 移动产品的团队。他与工程负责人一起推进 Kotlin Multiplatform、架构、开发标准和团队成长。十余年移动工程经验，专注于扎实的技术交付和跨职能协作。

[LinkedIn](https://www.linkedin.com/in/hillsamuel/)

## KMP 是一个战略级平台

在当前的竞争环境下，为 iOS 和 Android 各自维护一套独立、重复的代码库，这种传统移动开发模式已经不再是可持续的资金用法。它系统性地带来功能滞后、技术债和割裂的工程文化，拖累组织的敏捷性。对管理层来说，采用 [Kotlin Multiplatform（KMP）](https://kotlinlang.org/multiplatform/) 必须被看作移动工程资金分配方式的一次根本转变。

KMP 不只是一次渐进式的技术升级，它是一个能让工程组织统一起来的战略平台。通过共享高价值的业务逻辑，同时保留原生性能和 UI 完整性，KMP 让组织能大幅降低移动生态的总拥有成本（TCO）。这一转变把移动开发从按平台分割的孤岛，变成一台高速引擎：加速路线图、降低交付风险、锁定竞争优势。随着组织越来越多地把 AI 整合进产品，Kotlin Multiplatform 为构建和部署 AI 驱动的移动与后端服务提供了一个可靠的、JVM 原生的基础，不引入额外的语言或运行时复杂度。

## KMP 采用的可量化指标

要理解 Kotlin Multiplatform 对组织的战略影响，先从建模潜在的成本节约、开发速度提升和风险缓解开始。下面的数据综合自企业级实施和行业领先者的实践，为提出、预算和规划 KMP 采用计划提供一个实证基础。

| 优势 | 改善指标¹ | 对业务/团队的影响 |
| --- | --- | --- |
| 代码量减少 | 代码减少 40–60%，80% 逻辑共享 | 技术债和长期维护成本大幅下降 |
| 开发速度 | 代码审查快 20–40%，发布周期快 15–30% | 为资深人才腾出带宽，PR 吞吐更快 |
| 质量与可靠性 | Bug 减少 40–60%，平台特定边界情况减少 25–40% | 缩短 QA 周期，行为一致带来更高的客户满意度 |
| 时间线加速 | 实现速度提升 50%，多年路线图在一个季度内兑现 | 上市时间大幅缩短，可以实时响应市场变化，在紧迫截止期下执行战略转向 |

¹ 这些数字来自 Touchlab 客户的专有与公开数据以及社区案例研究（示例数据见「经过验证的市场实践」一节）。实际结果因架构、团队结构和项目范围而异。

## 速度与功能对齐

KMP 消除了功能滞后。过去这种滞后迫使企业推迟在第二个平台上发布，市场部门也要推迟新功能的宣传。在传统的孤岛式开发中，iOS 和 Android 团队之间业务逻辑和实现速度的差异不可避免。KMP 的解法是让业务规则只有一份经过验证的实现，同时服务两个平台。

工程师可以在一个平台上构建并测试新功能。后续平台只需把共享 KMP 代码里已有的数据模型和逻辑接到自己的原生 UI 上。这种基础复用从一开始就保证了一致性。

除了眼前的速度，这种统一架构提升了可维护性，降低了跨平台增量开发的风险。未来的需求，比如自上而下强制把数据、分析或流媒体平台从一个迁移到另一个，会因为建立在稳定共享的基础之上而更快完成，并支持在整个用户生态中同步上线。

## 组织风险降低

采用 KMP 是降低组织风险的主要驱动力，它强制建立一个新的基础，把架构纪律放在老式移动应用里常见的那种面条代码之上。把核心业务逻辑集中起来，组织就获得了降低技术路线图风险的战略敏捷性。这种架构灵活性让管理层能以逻辑困在平台孤岛时不可能达到的速度，在 web 和移动生态之间转向，让工程部门能满足突发的市场需求。

把复杂计算和业务规则收敛到单一事实来源，从根本上降低了系统性出错的概率。当逻辑被复制到不同的代码库里，组织其实默认接受了回归风险翻倍和 QA 周期割裂。KMP 通过确保单一的、经验证的增强或修复能传播到整个产品线来化解这种运营风险，有效削减传统多平台环境里不断累积的技术债和修复成本。

KMP 的共享逻辑天然要求清晰的关注点分离，让组织远离脆弱的、与 UI 纠缠的代码。清晰的架构让团队能达到显著更高的自动化测试覆盖率，消除了遗留系统里常见的对未知的恐惧。当代码库变得更可预测、更少依赖人工干预，组织就能达到一种稳定性：创新可以在不持续威胁关键业务功能的情况下发生。

## 工程文化与人才

转向 KMP 直接影响工程组织的人才留存和内部流动性。摆脱平台特定的限制后，KMP 让团队从孤立孤岛转向统一模式，开发者成为「移动工程师」而不是「iOS 工程师」或「Android 工程师」。这种转变造就一支更灵活、响应更快的技术队伍，工程资源按业务优先级分配，而不是纯粹按平台和语言专长分配。

架构对齐简化了代码库，也为新员工理清了通往生产力的路径。维护一层逻辑而不是两套独立实现，组织的新人上手时间通常能减少 30–50%。工程师可以专注掌握一个结构良好的系统，把孤岛环境里常见的技术债和认知负担降到最低。

## 经过验证的市场实践

KMP 的价值已在需要稳定性和规模的世界级组织中得到验证。以下公司曾是 Touchlab 的客户，或与 Touchlab 和 JetBrains 公开讨论过它们的数据：

- [Bitkey](https://engineering.block.xyz/blog/how-bitkey-uses-cross-platform-development) 用 KMP 共享了 95% 的移动代码库，并得以拆掉孤岛，Android 和 iOS 工程师变成移动工程师，不分平台地领任务。
- [Blackstone](http://www.blackstonepublishing.com/) 在代码整合后的六个月内，实现速度提升了 50%，用 KMP 共享约 90% 的业务逻辑。
- [Duolingo](https://www.youtube.com/watch?v=RJtiFt5pbfs) 用 KMP 在 Android 版之后交付 iOS 和 Web 版，节省了 6–12 个工程师月。他们花了五个工程师月采用 KMP 并交付 Adventures 的 iOS 版本，然后只用一个半工程师月就把同一套 KMP 代码库带到 web，而最初的 Android 实现花了九个月。
- [Forbes](https://www.forbes.com/sites/forbes-engineering/2023/11/13/forbes-mobile-app-shifts-to-kotlin-multiplatform/) 通过跨平台整合超过 80% 的逻辑，在工程时间和投入上实现了显著节省，总共共享约 90% 的业务逻辑。
- [Google](https://android-developers.googleblog.com/2024/05/android-support-for-kotlin-multiplatform-to-share-business-logic-across-mobile-web-server-desktop.html) 多年来一直在投入并向 KMP 迁移，并表示 KMP 带来「交付有价值的跨平台体验的灵活性和速度」。[Google Workspace](https://www.youtube.com/watch?v=5lkZj4v4-ks) 团队发现，用 KMP 后 iOS 运行时性能和应用体积与现有代码相当。
- [Philips](https://www.youtube.com/watch?v=hZPL8QqiLi8) 把 Android 和 iOS 两端的功能开发时间都缩短了一半。
- 一家信息安全公司，在第三方供应商封禁其移动应用发布后，为了一个发布会用三周时间把移动应用重新定向到 web。得益于 KMP，从 JavaScript 调用已经实现并测试过的代码非常容易。
- 一家全国性传媒公司用通常平台专属项目一半规模的团队，构建了自己的 KMP Identity SDK，供旗下各品牌应用在 Android、iOS 和 web 上使用。
- 一家桌游领域的全球领导者，用 KMP 把多年的移动路线图压缩到一个季度内完成，以应对用户爆发式增长和人口结构向移动端迁移带来的需求。

更多关于真实战略、集成方式和 KMP 收益的故事，请看 JetBrains 汇总的 Kotlin Multiplatform 案例研究。

## 战略建议

Kotlin Multiplatform 是由 JetBrains 开发、Google 支持的一项面向未来的架构标准。对于希望实现移动战略现代化的组织，它是一条低风险、高回报的路径。大多数用 KMP 共享逻辑的组织，在三到六个月内就能看到可衡量的 ROI。

战略建议是：先启动一个试点项目，聚焦纯业务逻辑领域，比如计算、数据模型和业务规则。在这些领域按保守的 75% 共享潜力估算，规模化 KMP 将让组织消除重复劳动，转向高速、统一的工程未来。

**Touchlab 的加速作用：** KMP 的长期收益是技术本身固有的，但来自经验丰富的 Kotlin Multiplatform 实践者（如 Touchlab）的专业指导，能帮助缩短最初的学习曲线、加速采用。在采用早期获得专业协助，可以避免让试点项目停滞的试错阶段，确保第一次成功快速到来，架构收益立即开始复利。当规模化挑战出现时，Touchlab 的工具和经验能把你的 KMP 团队带到下一个水平。了解 Touchlab 能为你做什么，请访问 [https://touchlab.co](https://touchlab.co/)。

## 延伸阅读

Kotlin Multiplatform 为跨平台共享 Kotlin 给出了战略层面的理由。至于在后端采用 Kotlin 的理由，见[帮决策者对 Kotlin 说「是」](https://blog.jetbrains.com/kotlin/2025/11/helping-decision-makers-say-yes-to-kotlin/)。
