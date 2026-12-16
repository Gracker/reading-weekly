# 深度调研：android/skills 仓库

- 调研时间：2026-04-15
- 主题：Google 官方 `android/skills` 仓库
- 结论先行：这不是一个给人类直接阅读的 Android 文档仓库，而是一套给 AI agent 使用的“任务化 Android 专家知识库”。它把 Android 官方最佳实践封装成 `SKILL.md + references/` 的标准结构，目标是让 LLM 在做 Android 迁移、排障、配置优化时，少靠模糊常识，多按可验证流程执行。

## 摘要

`android/skills` 是 Google Android 团队公开维护的 agent skill 仓库，创建于 2026-03-16，采用 Apache-2.0 协议，当前主分支围绕 6 个 Android 高频任务组织内容：AGP 9 升级、R8 keep rules 审查、XML View 向 Compose 迁移、Navigation 3 知识路由、Play Billing Library 升级、Compose edge-to-edge 适配。它的核心价值不在“多”，而在“工程化约束非常强”：一方面用 `SKILL.md` 定义前提条件、步骤顺序、禁止事项和验证标准，另一方面把大量官方文档、release notes、recipes 和细粒度经验沉淀到 `references/`，让 agent 在执行时有确定的知识来源，而不是靠模型记忆瞎猜。

这套设计里最值得注意的，不是单个 API，而是三类模式：第一类是 **执行 Playbook**，如 PBL 升级、AGP 升级，强调阶段拆分、路径判定和验证闭环；第二类是 **防御型工作流**，如 edge-to-edge 和 R8 analyzer，重点不是“怎么做”，而是“哪些坑一定不能踩”；第三类是 **文档路由器**，如 navigation-3，本体更像一张知识地图，把 agent 导向正确 recipe，而不是直接替用户做线性迁移。整体上，这个仓库展示了 Google 对 AI coding agent 的真实态度：允许 AI 参与 Android 工程，但必须被强约束、强验证、强引用地使用。

## 目录

1. 仓库整体定位与结构
2. Skill 体系与方法论
3. 每个 skill 的详细分析
4. 横向对比：这套仓库到底在教 agent 什么
5. 对 Android 工程实践的启发
6. 总结
7. 参考资料

## 1. 仓库整体定位与结构

仓库地址：<https://github.com/android/skills>

从仓库元数据看，它是 Android 官方组织账号下的公开仓库，2026-03-16 创建，Apache-2.0 协议，当前 star 约 296，fork 11，默认分支为 `main`。README 的表述很直接：这是一个 **AI-optimised, modular instructions and resources** 仓库，用来帮助 LLM 更好地理解并执行符合 `developer.android.com` 最佳实践的 Android 开发任务。

当前仓库主干并不大，但结构非常清晰：

- `build/agp/agp-9-upgrade`
- `jetpack-compose/migration/migrate-xml-views-to-jetpack-compose`
- `navigation/navigation-3`
- `performance/r8-analyzer`
- `play/play-billing-library-version-upgrade`
- `system/edge-to-edge`

每个 skill 基本都遵循同一种骨架：

- `SKILL.md`：任务说明、步骤编排、边界与禁止事项
- `references/`：官方文档镜像、迁移逻辑、recipes、checklist、release notes 等

这说明仓库不是把“答案”堆进去，而是把“执行这个任务时应该如何思考和检索”固化下来。对 AI 来说，这是从 prompt engineering 走向 workflow engineering。

## 2. Skill 体系与方法论

### 2.1 统一范式

这个仓库里的 skill 虽然主题不同，但骨架高度一致：

1. **先定义适用边界**，例如 edge-to-edge 明确要求 Compose + targetSdk 35+。
2. **再定义执行顺序**，例如 PBL 升级先做 effective version 检测，再选 direct/stepped migration。
3. **然后给出禁止事项**，抑制 agent 的典型坏习惯，例如不要双重 inset padding、不要乱加 gradle flag、不要直接改 keep rules。
4. **最后给出验证闭环**，例如 build、test、IDE sync、checklist 核对。

这背后是非常明显的生产经验：Google 并不假设 agent 会“自然地做对”，而是假设 agent 很容易在局部看似合理、全局却错误的地方翻车，所以 skill 的职责是把这些容易翻车的位置提前写死。

### 2.2 references/ 的真实作用

`references/` 不是附件，而是 skill 的知识底座。很多决定性价值其实都在这里：

- `r8-analyzer` 的 `REDUNDANT-RULES.md`、`REFLECTION-GUIDE.md`
- `play-billing-library-version-upgrade` 的 `migration-logic.md`、`version-checklist.md`
- `navigation-3` 下海量 recipes
- Compose migration 的 theme/interoperability/setup 官方镜像
- AGP 9 升级的 release notes、recipes、ksp-kapt/buildconfig 补充说明

换句话说，`SKILL.md` 负责 **编排**，`references/` 负责 **证据和细节**。这比单个长 prompt 稳定得多，也比让模型自己回忆 API 文档靠谱得多。

## 3. 每个 skill 的详细分析

## 3.1 build/agp/agp-9-upgrade

这是一个非常典型的 **高风险迁移 playbook**。

### 它解决什么问题

把 Android 项目升级到 AGP 9。注意它不是“从任何版本无脑自动升到 9”，而是把升级拆成 IDE 擅长的部分和 agent 擅长的部分。

### 核心 workflow

它的第一条要求就很说明问题：如果当前 AGP 版本低于 9，先让用户在 Android Studio 里跑 **AGP Upgrade Assistant**。这相当于明确划线，告诉 agent：大版本跃迁最危险的部分先交给 IDE，AI 只做后续的结构性清理与兼容性适配。

如果项目已经在 9 或更高，skill 再继续处理：

1. 迁移到 built-in Kotlin
2. 迁移到新的 AGP DSL
3. 检查 kapt 到 KSP / legacy-kapt 的迁移
4. 审查自定义 BuildConfig 字段
5. 清理 `gradle.properties` 中的临时迁移 flag

### 工程经验体现在哪里

- 明确禁止写 Python 脚本，避免 agent 为了“方便”绕开 Gradle/IDE 工作流。
- 明确禁止运行 `clean`，因为这类验证往往只是浪费时间。
- 明确禁止添加 `android.disallowKotlinSourceSets=false` 这种兜底 flag，说明 Google 已经见过 agent 乱加兼容开关的问题。

### references/ 的作用

它的 references 非常像“官方升级资料包”，包括：AGP 9 release notes、built-in Kotlin 迁移文档、recipes、新 DSL 例子、ksp-kapt 说明、BuildConfig 特例、Paparazzi 兼容性说明。也就是说，这个 skill 本体不想复制文档，而是把 agent 的阅读路径规定好。

### 判断

这是一个“**人机边界划分最成熟**”的 skill。它没有狂妄地声称 agent 能完全接管 AGP 升级，而是把 IDE、官方文档和 agent 串起来，降低事故率。

## 3.2 performance/r8-analyzer

这是仓库里最典型的 **只读顾问型 skill**。

### 它解决什么问题

分析项目中的 ProGuard / R8 keep rules，识别冗余规则、过宽规则、被更大规则覆盖的规则，以及只因反射而存在但可以收窄的规则。

### 核心 workflow

它的流程不是“给几条建议”那么简单，而是一个分层分析管线：

1. 检查 R8/AGP 配置
2. 若 AGP < 9，建议升级以获取更好的优化能力
3. 对照 `REDUNDANT-RULES.md` 查常见库的多余 keep rules
4. 用 `KEEP-RULES-IMPACT-HIERARCHY.md` 评估剩余规则的破坏范围
5. 找出 subsuming rules，也就是大规则把小规则全包掉的情况
6. 结合源码语义和反射场景，用 `REFLECTION-GUIDE.md` 尝试把规则收窄
7. 产出一份按影响优先级排序的分析报告
8. 建议用 UI Automator 做变更后回归测试

### 为什么它有价值

R8 规则的难点从来不是“语法不会写”，而是 **不知道哪些规则其实已经没必要了，哪些规则宽得离谱，哪些规则只是为了一个很窄的反射路径而误伤整个包**。这个 skill 直接把这类经验编码进 references 里。

### 最强的设计点

它有一组很狠的 mandatory rules：

- 不直接修改 keep files
- 不展示层级编号
- 没东西就别生成报告段落
- 不提 skill 文件本身
- 不提异常
- 不宣传 R8 的好处

这组约束本质上是在压制 agent 的废话和表演欲，只保留对工程师有用的判断。这很少见，但很实战。

### 判断

`r8-analyzer` 代表了一种很清醒的官方立场：**AI 可以帮你审，但不该替你直接改**。因为 keep rules 错一次，轻则体积回不来，重则线上崩。

## 3.3 jetpack-compose/migration/migrate-xml-views-to-jetpack-compose

这是一个很像“**渐进式 UI 迁移手册**”的 skill。

### 它解决什么问题

把一个现有 XML 布局安全地迁移成 Compose UI，并尽量保持视觉一致、功能不退化、互操作稳定。

### 10 步 workflow 的价值

这份 skill 的关键不是“XML 转 Compose”，而是 **先选对候选、先建视觉基线、先保持最小变更**。

10 步大致是：

1. 识别最佳 XML 候选
2. 审计项目与布局
3. 制定计划
4. 获取基线截图
5. 补齐 Compose 依赖和 compiler
6. 补最小主题能力
7. 迁移 XML 到 Compose
8. 替换使用点
9. 视觉验证并写 Compose UI test
10. 删除不再使用的 XML 与旧测试

### Google 工程经验体现在哪

- 候选选择不是拍脑袋，而是偏向层级浅、耦合低、复用少、回归面小的叶子节点。
- 不是一上来就重建全局主题，而是 **只补当前候选所需的最小 theme**。
- 强调截图基线，这意味着迁移目标是“视觉等价”，不是“代码看起来更现代”。
- 强调 Compose Preview 与 UI test，这说明迁移完成的定义不是“能编译”，而是“可验证”。

### 局限

它更适合“单个 XML 组件或页面”的渐进迁移，不覆盖大规模架构重构，也不擅长复杂自定义 View 或重度 Canvas 场景。

### 判断

这份 skill 最成熟的地方在于它把迁移定义成 **受控替换**，而不是 AI 常见的“顺手把整个 UI 栈都翻新一遍”。

## 3.4 navigation/navigation-3

这是仓库里最特别的 skill，因为它本质上不是 playbook，而是 **文档路由器**。

### 它解决什么问题

帮 agent 在 Navigation 3 的官方知识体系里快速定位正确资料，覆盖迁移、type-safe navigation、deep links、multiple backstacks、scenes、adaptive layout、动画、条件导航、DI、ViewModel、返回结果等场景。

### 为什么说它是文档路由器

它的 `SKILL.md` 本体几乎不写执行步骤，而是按主题聚类，把大量 references 组织成一张知识地图：

- Migration guide
- Developer documentation
- Basic API recipes
- Common UI
- Deep links
- Scenes
- Material Adaptive
- Animations
- Multiple backstacks
- Conditional navigation
- Modularization with Hilt/Koin
- ViewModel 参数与 results

它更像在回答：“你该去看哪篇官方 recipe”，而不是“我替你一步步迁移”。

### 优势

- 覆盖广
- 扩展便宜，只需要新增 recipe 链接
- 对探索式问题特别友好

### 局限

- 缺少强执行顺序
- 更依赖 agent 自己判断当前问题属于哪类 recipe
- 如果问题是“大规模全项目迁移”，单靠这个 skill 可能还不够

### 判断

它代表的不是“自动化执行”，而是“**把领域知识结构化到 agent 可导航**”。这是一种非常重要但常被忽视的 skill 形态。

## 3.5 play/play-billing-library-version-upgrade

这是仓库中最完整的 **版本升级 playbook** 之一。

### 它解决什么问题

把项目从旧版 Google Play Billing Library 升到最新稳定版，并保证升级路径、API 替换、测试验证都不漏。

### 最强设计点：effective version

它不完全相信 `build.gradle` 里写的版本号，而是要求在构建失败时扫描代码中的已废弃 API，例如 `SkuDetails`，由此反推项目“实际上处在哪个时代”。这个设计非常聪明，因为现实项目里经常会出现“声明版本看起来新，但代码写法还停留在旧时代”的情况。

### 分阶段 workflow

1. 先报告意图
2. 做 discovery，识别 effective version
3. 决定 direct migration 还是 stepped migration
4. 对每个大版本跳跃做文档映射和 checklist 规划
5. 按代码意图而不是文本替换做重构
6. 如果跨版本跨度大，逐步升级并逐步 `assembleDebug`
7. 最后用 version checklist、测试、clean build / sync / build 做闭环验证
8. 输出 final report，解释“为什么这样改”

### references/ 的价值

这里的 references 非常关键：

- `migration-logic.md` 把升级逻辑按“API 语义变化”组织
- `version-checklist.md` 提供版本穿越时的核对表
- `release-notes.md` 是大版本 breaking changes 的总源头

### 判断

这是一个标准的“**复杂升级任务自动化模板**”。如果说 navigation-3 是知识底座，那 billing skill 就是把知识底座真正编排成工程动作的范例。

## 3.6 system/edge-to-edge

这是全仓库最重的一份 skill，也是最像“**防坑手册**”的一份。

### 它解决什么问题

为 Compose 应用做 edge-to-edge 适配，并处理最容易翻车的地方：system bars、IME、lists、FAB、dialogs、system bar icons、Adaptive Scaffolds。

### 为什么它很强

它不是简单说“调用 `enableEdgeToEdge()` 就完了”，而是从一开始就要求 agent 先做规划：

- 哪些 Activity 还没启用 edge-to-edge
- 哪些 lists / FAB 没正确吃 inset
- 哪些 TextField 存在 IME 遮挡风险

真正有价值的是它对 **互斥选择和错误组合** 的严格描述：

- 只能选一套 inset 处理方案，避免 double padding
- Scaffold 场景下哪些组合 RIGHT，哪些 WRONG
- `contentWindowInsets` 与 `imePadding()` 的关系
- `NavigationSuiteScaffold` 不能直接在父层套 `safeDrawingPadding()`
- full screen dialog 要加 `decorFitsSystemWindows = false`

### 工程经验体现在哪

这份 skill 很像是把大量 UI bug 的根因直接写进了文档结构里。它不是教 API，而是在教 **inset 消费链** 这件事到底该怎么想。

### 判断

这是一个非常典型的 **防御型 workflow**。它最大的价值不在“能自动改多少代码”，而在于减少 agent 组合 modifier 时犯低级但隐蔽的错。

## 4. 横向对比：这套仓库到底在教 agent 什么

如果把 6 个 skill 横着看，会发现它们其实在教 agent 三种能力：

### 4.1 教 agent 按阶段做事

- AGP 9 升级
- PBL 升级
- XML → Compose 迁移

这些都不是一步到位，而是典型的阶段式迁移。官方 skill 把阶段边界、前提条件和验证动作写得非常清楚。

### 4.2 教 agent 不要乱动

- R8 Analyzer 不让直接改规则
- AGP skill 不让乱写脚本和 flag
- edge-to-edge 不让重复 padding

这说明官方在给 AI 上护栏，防的是“看起来很努力，实际上越帮越忙”。

### 4.3 教 agent 去正确的资料里找细节

navigation-3、Compose migration、billing upgrade 都大量依赖 references。官方的意思很明确：**技能不是把所有知识写死在 prompt 里，而是让 agent 学会在对的上下文里读对的资料。**

> **编者注（内部决策/配置隔离）**：以下内容为原作者面向自身环境与本地配置做出的选型、实施或落地判断，属于内部调研决策记录，不作为本书的公开结论或通用建议。原文保留在此仅供对照。

## 5. 对 Android 工程实践的启发

### 5.1 以后写内部 AI skill，不要只写 prompt

最值得借鉴的不是内容本身，而是结构：

- `SKILL.md` 只写决策流和护栏
- `references/` 放细节和证据
- 对高风险操作先定义禁止事项
- 对迁移类任务一定给验证闭环

### 5.2 对 Android 团队来说，这套方法特别适合沉淀内部经验

像下面这些主题，其实都非常适合按这个范式沉淀：

- Perfetto trace 抓取与分析
- 启动速度优化 checklist
- 大图/内存问题排查
- ANR 归因模板
- RenderThread / HWUI / SurfaceFlinger 问题排查
- OEM 定制系统下的兼容性规则

### 5.3 真正值钱的是“失败模式编码”

这个仓库最强的一点，不是知识广度，而是把失败模式显式化：

- 哪些 keep rules 常常多余
- 哪些 inset 组合一定会 double padding
- 哪些版本升级不能一步跨太多
- 哪些 Compose 迁移会不小心重写整个主题

这类知识最适合用 skill 复利，因为人类工程师往往就是靠踩坑积累，而 skill 可以把坑提前写出来。

## 6. 总结

`android/skills` 仓库不是 Android 文档站的缩小版，而是 Google 官方给 AI agent 准备的一套“受控执行层”。它最重要的不是 API 覆盖率，而是把 Android 领域里 **高频、易错、需要验证** 的任务写成可复用的工作流。

如果用一句话概括，这个仓库在做的事是：**把 Android 官方最佳实践，从“人读文档”升级成“agent 按流程执行且可被约束”的形态。**

> **编者注（内部决策/配置隔离）**：以下内容为原作者面向自身环境与本地配置做出的选型、实施或落地判断，属于内部调研决策记录，不作为本书的公开结论或通用建议。原文保留在此仅供对照。

对你这边最有价值的启发不是直接照搬每个 skill，而是借鉴它的结构设计。尤其是 AIW 和 Android 性能方向，完全可以抽出类似的 skill：把 trace 分析、性能排查、benchmark 解读、AOSP 路径定位、Android 版本迁移这些高频任务沉淀成 `SKILL.md + references/ + checklist`。一旦这样做，AI 才不是一次性回答器，而是真正的工程协作者。

## 7. 参考资料

1. [android/skills GitHub 仓库](https://github.com/android/skills) - 官方仓库主页
2. [README.md](https://raw.githubusercontent.com/android/skills/main/README.md) - 仓库定位与开放标准说明
3. [Repository metadata API](https://api.github.com/repos/android/skills) - 仓库创建时间、许可、star/fork 等元数据
4. [Repository tree API](https://api.github.com/repos/android/skills/git/trees/main?recursive=1) - 完整目录树与 skill/references 清单
5. [agp-9-upgrade/SKILL.md](https://raw.githubusercontent.com/android/skills/main/build/agp/agp-9-upgrade/SKILL.md) - AGP 9 升级 skill
6. [r8-analyzer/SKILL.md](https://raw.githubusercontent.com/android/skills/main/performance/r8-analyzer/SKILL.md) - R8 keep rules 分析 skill
7. [migrate-xml-views-to-jetpack-compose/SKILL.md](https://raw.githubusercontent.com/android/skills/main/jetpack-compose/migration/migrate-xml-views-to-jetpack-compose/SKILL.md) - XML 到 Compose 迁移 skill
8. [navigation-3/SKILL.md](https://raw.githubusercontent.com/android/skills/main/navigation/navigation-3/SKILL.md) - Navigation 3 skill
9. [play-billing-library-version-upgrade/SKILL.md](https://raw.githubusercontent.com/android/skills/main/play/play-billing-library-version-upgrade/SKILL.md) - Play Billing 升级 skill
10. [edge-to-edge/SKILL.md](https://raw.githubusercontent.com/android/skills/main/system/edge-to-edge/SKILL.md) - Compose edge-to-edge skill
11. 本地笔记：Agent Skills 综述精读（个人 Obsidian 存档，非公开材料，链接已隐去） - Agent Skills 架构、安全与范式总结
12. 本地笔记：Trace2Skill 翻译（个人 Obsidian 存档，非公开材料，链接已隐去） - 基于轨迹蒸馏 skill 的研究背景
