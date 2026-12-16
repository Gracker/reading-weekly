---
title: Google Android CLI 三件套：工具链的 agent-first 重构
date: 2026-04-17
tags: [Android, AI Agent, CLI, Skills, Knowledge Base]
source: 内部调研
---

## 事件：Google 发布了什么

2026 年 4 月 16 日，Google 发布了三样东西：Android CLI、Android Skills、Android Knowledge Base。三个独立项目，共享同一套 SKILL.md 标准和一个面向 agent 重构的工作流逻辑。

Android CLI 是一个独立二进制，从 `dl.google.com/android/cli` 分发，支持 Linux/macOS/Windows 三平台，不需要 Android Studio 就能跑。它替代了已废弃多年的 `android create project` 命令，同时新增了 8 条面向 agent 的指令：update、init、create、run、sdk install、docs search、docs fetch、skills add。

Android Skills 首批上线 6 个 skill，全部是「迁移/分析」类任务，无「从零创建」类。覆盖范围：AGP 9 升级、XML→Compose 迁移、Navigation 3、R8 配置分析、Play Billing Library 升级、Edge-to-Edge 适配。

Android Knowledge Base 用 `kb://` 协议提供文档访问，通过 `android docs search` + `android docs fetch` 两步拉取，按需加载而非全量注入。

三者协同，Google 内部测试数据称 token 使用量降低 70%+，任务完成速度提升 3x。数据来源是 Google 内部，没有公开方法论。

---

## Android CLI：重新做一个干净的 CLI

### 独立二进制，不是 SDK 包装器

Android CLI 是一个全新的可执行文件，不是 Android SDK cmdline-tools 的包装。分发方式：

```bash
# macOS Apple Silicon
curl -fsSL https://dl.google.com/android/cli/latest/darwin_arm64/install.sh | bash

# Linux x86_64
curl -fsSL https://dl.google.com/android/cli/latest/linux_x86_64/install.sh | bash

# Windows
curl.exe -fsSL https://dl.google.com/android/cli/latest/windows_x86_64/install.cmd -o "%TEMP%\i.cmd" && "%TEMP%\i.cmd"
```

这个 CLI 充当编排层（orchestration layer），统一封装了 sdkmanager、adb、avdmanager 等传统分散工具：

| 传统工具 | Android CLI 等价命令 |
|---------|---------------------|
| `sdkmanager --install` | `android sdk install` |
| `adb install` | `android run --apks=...` |
| `android create project`（已废弃） | `android create` |
| 无 | `android docs search` / `android docs fetch` |
| 无 | `android skills add` |

`android run` 只负责部署已有 APK，不执行构建，支持 split APK 和指定设备：

```bash
android run \
  --apks=app/build/outputs/apk/debug/app-debug.apk \
  --device=emulator-5554
```

### Token 降低 70%：三层机制拆解

Google 公布的 70%+ token 降低不是单一技术，而是三层协同的系统性收益：

**第一层：CLI 结构化输出（贡献约 20-30%）**

传统 agent 与 Android Studio 交互需要解析 GUI 截图、导航 IDE 菜单、读取大量文件。CLI 方式下 agent 执行单条命令获取结构化文本输出，去除了所有 GUI 噪声。这是减少量的基础层。

**第二层：SKILL.md 模块化加载（贡献约 30-40%）**

SKILL.md 按需加载特定任务的精确指令集，而不是把整个 Android 开发知识库塞进上下文。例如执行 Navigation 3 迁移时，上下文只包含该任务的步骤定义，不包含 Compose、Glide、协程等其他 Android 知识。这一层贡献了最大幅度的降低量。

**第三层：Knowledge Base 按需拉取（贡献约 10-20%）**

通过 `android docs search` + `android docs fetch` 精确获取最新官方文档，而不是在每次任务中注入完整的文档片段或依赖过时训练数据。

三层叠加后 Google 内部测试得到 70% 这个数字。需要注意的是：这个数据没有公开 benchmark 方法论、测试任务集和对照组定义，可能是最佳场景数据，实际效果因任务复杂度而异。

### CI/CD 场景的原生适配

CLI 设计目标是 headless 环境，天然适合 CI/CD：

```yaml
# 概念性 GitHub Actions 示例
steps:
  - name: Install Android CLI
    run: curl -fsSL https://dl.google.com/android/cli/latest/linux_x86_64/install.sh | bash

  - name: Install SDK
    run: android sdk install "platforms;android-35" "build-tools;35.0.0"

  - name: Build
    run: ./gradlew assembleDebug

  - name: Deploy & Test
    run: android run --apks=app/build/outputs/apk/debug/app-debug.apk --device=emulator-5554
```

当前局限：官方没有发布专门的 GitHub Actions 或 Docker 镜像；`android run` 可部署 APK 但没有暴露模拟器创建命令。

---

## Android Skills：agentskills.io 开放标准的首批落地

### SKILL.md 格式规范

Android Skills 遵循 Anthropic 于 2025 年 12 月发布的 agentskills.io 开放标准。每个 skill 是一个独立目录：

```
skill-directory/
├── SKILL.md               # YAML frontmatter + Markdown body
└── references/            # 可选参考文档目录
    ├── guide.md
    └── android/
        └── topic/
            └── specific.md
```

SKILL.md 的 YAML frontmatter 必填字段：

- `name`：1-64 字符，仅小写字母+数字+连字符，必须匹配父目录名
- `description`：最多 1024 字符，描述 skill 触发条件和用途

Android Skills 在 frontmatter 中增加了 `metadata.keywords` 扩展字段（作者统一为 `Google LLC`），这是标准规范允许的自定义扩展：

```yaml
---
name: agp-9-upgrade
description: |
  Upgrades, or migrates, an Android project to use Android Gradle Plugin (AGP) version 9.
license: Complete terms in LICENSE.txt
metadata:
  author: Google LLC
  keywords:
  - Android Gradle Plugin 9
  - AGP 9
  - AGP Upgrade
---
```

Markdown body 的通用结构：前置条件/Requirements → 步骤流程（Steps/Phases，按数字编号） → Guidelines/Mandatory rules → references 链接 → 验证/Checklist → Troubleshooting。

### Progressive Disclosure：四级加载机制

Android Skills 实现了渐进式披露（Progressive Disclosure），agent 不需要在一开始就加载所有 skill 的完整内容：

- **Level 0**：扫描所有 skill，只加载 `name` + `description`（frontmatter），根据用户意图匹配相关 skill
- **Level 1**：匹配到相关 skill 后，加载完整 SKILL.md body
- **Level 2**：执行到需要参考文档的步骤时，加载 `references/` 下的具体文件
- **Level 3**：需要示例代码时，加载 `references/` 下的 recipe/example 文件

这是 token 降低的核心技术支撑——agent 永远不会一次性加载所有 skill 的完整内容。

### 首批 6 个 Skill：全部是迁移/分析任务

Android Skills 仓库（`github.com/android/skills`，Apache 2.0 许可）首批上线 6 个 skill，一个「从零创建」的都没有。

**`build/agp/agp-9-upgrade`**

AGP 9 升级任务，SKILL.md 3,495 bytes，6 个 references 文件。核心流程：更新依赖 → 内置 Kotlin → 新 DSL → kapt→KSP → BuildConfig → gradle.properties 清理。Guidelines 中有明确的「不要做」约束：不写 python 脚本、不跑 clean task、不修改 Gradle wrapper 版本。

**`jetpack-compose/migration/migrate-xml-views-to-jetpack-compose`**

XML View 到 Jetpack Compose 的结构化迁移，SKILL.md 5,404 bytes，7 个 references 文件。10 步流程：选候选 → 分析 → 计划 → 截图 → 依赖 → 主题 → 迁移 → 替换 → 验证 → 清理。特色是强调视觉验证（截图对比），要求生成 Compose Preview。

**`navigation/navigation-3`**

Navigation 3 安装、迁移、特性实现（deep links、multiple backstacks、scenes、conditional nav 等），SKILL.md 5,992 bytes。最「文档聚合型」的 skill，本质是 developer.android.com 文档的结构化索引，核心内容在 references 目录下而非内联在 SKILL.md 里。

**`performance/r8-analyzer`**

R8 keep rules 分析，SKILL.md 3,620 bytes。9 步流程：创建报告 → 检查配置 → 建议升级 AGP → 库规则检查 → 影响分析 → 吞没规则 → 逐条分析 → 排序 → 建议测试。有严格的 Mandatory rules：不允许修改 keep rule 文件、不允许说 rule 的级别、不允许提及生成的文件。

**`play/play-billing-library-version-upgrade`**

Play Billing Library 升级，SKILL.md 5,625 bytes。4 阶段流程，引入了「Effective Version」概念——通过代码中的 deprecated API 判断实际版本，支持 Direct/Stepped 迁移路径计算。

**`system/edge-to-edge`**

Edge-to-Edge 适配，SKILL.md 14,405 bytes（最大）。3 步主流程（plan → add edge-to-edge support → apply insets）加上专项章节（IME、导航栏对比、Lists、Dialogs、Checklist）。特色是包含大量 RIGHT/WRONG 代码对比示例，是最「教学型」的 skill。无独立 references 目录，所有内容内联在 SKILL.md 里。

### AppFunctions：设备端运行时

除了面向开发者的工具链，Google 还引入了 AppFunctions API，将 AI Agent 能力下沉到平台层。这是类似后端 MCP 云服务器的设备端实现，让 AI Agent 在应用运行时执行结构化任务。此外，UI Automation Framework 让未适配 AppFunctions 的旧应用也能通过界面自动化被 AI Agent 操作。

---

## SKILL.md 标准：从 Anthropic 到全行业

### 时间线

SKILL.md 格式的演进时间线：

- **2025 年 12 月**：Anthropic 在 agentskills.io 发布开放标准
- **2026 年 1-2 月**：Microsoft VS Code 和 GitHub Copilot 集成支持
- **2026 年 3 月**：OpenAI Codex CLI 和 ChatGPT 采用相同架构
- **2026 年 4 月**：Google Android Skills + MCP Server 发布
- **2026 年 4 月**：Cursor 从 .cursor/rules/ 迁移至 SKILL.md
- **2025 年（持续）**：OpenClaw 从一开始即采用 SKILL.md 格式

SKILL.md 格式的实际普及速度超出了最初预期。标准发布 4 个月内，主流 AI coding assistant 平台全部完成采纳或迁移。

### Google 的互操作策略

值得注意的动作：Google 通过 `skydoves/android-skills-mcp` 项目，将 SKILL.md 转换为 7 种主流 AI assistant 的原生格式（Claude Code、Cursor、GitHub Copilot、Gemini Code Assist、JetBrains Junie、Continue.dev、Aider），同时证明 SKILL.md 的可移植性和 agentskills.io 标准兼容性。

这意味着 Google 的 Android Skills 可以直接被竞争对手的 Agent 消费。平台厂商罕见地主动为竞争对手提供兼容层。

### SKILL.md 概念辨析

SKILL.md 与相关概念的区分：

- vs CLAUDE.md：CLAUDE.md 是 always-on 的项目上下文；SKILL.md 是 on-demand 的专业知识
- vs AGENTS.md：AGENTS.md 是 vendor-neutral 的静态指令；SKILL.md 是 agent-specific 的能力包
- vs Agent Tools：Skills 是「知识包」（教 agent 怎么做）；Tools 是「能力」（agent 用来交互的手段）

---

## 框架对比：五者定位差异

| 维度 | Google Android CLI | Claude Code | OpenAI Codex | Cursor | OpenClaw |
|------|-------------------|-------------|--------------|--------|----------|
| **定位** | 平台级 Agent 开发工具 | 通用 AI 编码 Agent | 通用 AI 编码 Agent | AI 原生 IDE | 执行基础设施层 |
| **发布时间** | 2026-04-16 Preview | 2025-02 | 2025 中 CLI | 2023 持续迭代 | 2025 持续迭代 |
| **指令格式** | SKILL.md | CLAUDE.md + SKILL.md | 结构化 Skills | SKILL.md | SKILL.md |
| **Android 特化** | ★★★★★ 官方集成 | ★★★☆☆ 通用 | ★★★☆☆ 通用 | ★★★★☆ IDE 集成 | ★★★☆☆ 依赖自定义 |
| **知识库** | Android KB（官方） | 无专用 | 无专用 | 无专用 | 依赖用户自定义 |
| **CLI** | `android` | `claude` | `codex` | 无独立 CLI | `openclaw` |
| **开源** | CLI + Skills 开源 | 闭源 | 闭源 | 闭源 | 开源 |
| **本地优先** | 否（云+本地混合） | 否 | 否 | 否 | 是（local-first） |
| **数据隔离** | 否 | 否 | 否 | 否 | 是（完全本地） |

AI 编码 Agent 当前在 Android 开发中的分工格局：

- **Claude Code**：深度推理 + CLI，适合架构级多文件重构
- **OpenAI Codex**：自主后台任务，适合 fire-and-forget 式批量工作
- **Cursor**：IDE 集成，适合日常编码交互
- **Google Android CLI**：平台工具层，提供底层基础设施，与前三者互补而非竞争

---

## 四个关键判断

**判断 1：SKILL.md 成为事实标准**

Anthropic 发布 agentskills.io 开放标准后，4 个月内 Google/Microsoft/OpenAI/Cursor 全部完成采纳，开放标准战胜了厂商锁定惯性。这个结果本身比标准的技术细节更值得注意——平台厂商选择兼容而非自建，说明行业已经形成共识：AI Agent 的指令格式需要统一，互操作的价值大于平台绑定的价值。

**判断 2：首批 Skills 全部是「迁移/分析」任务**

Google 没有发布「从零创建 Android 项目」或「设计一个 MVVM 架构」的 skill，选择了 AGP 升级、XML→Compose 迁移、R8 配置分析这类代码改造任务。这个选择反映了一个现实：当前 AI Agent 在复杂创意任务上的局限性仍然明显，「项目初始化」和「架构设计」仍需要人类开发者的深度参与。同时，这类任务的共同特点是步骤相对明确、有文档可循，适合作为 skill 的早期落地场景。

**判断 3：Token 降低 70% 是三层协同的系统性收益**

CLI 结构化输出（约 20-30%）+ SKILL.md 上下文精准化（约 30-40%）+ Knowledge Base 按需拉取（约 10-20%），三个层面各司其职，缺一不可。没有任何一层是「核心突破」，也没有任何一层可以单独声称 70% 的效果。这个数字是架构设计的系统性结果，不适合拆出来单独作为某个技术的性能指标。

> **编者注（内部决策/配置隔离）**：以下内容为原作者结合自身项目与本地环境做出的判断，属内部调研决策记录，不作为本书的公开结论或通用建议。原文保留在此仅供对照。

**判断 4：OpenClaw local-first 在数据隐私敏感场景有差异化优势**

Google/Claude/Codex 均需要云端数据处理，OpenClaw 完全本地执行。在企业开发、合规要求严格的场景中，这个差异会产生实际影响。此外，Google Android Skills 可以通过 MCP 协议被 OpenClaw 消费，两者可形成互补而非竞争关系。

---

## Benchmark 可信度问题

Google 公布的 70% token 降低和 3x 速度提升均来自内部测试，benchmark 方法论、测试任务集、对照组定义均未公开。

这些数字的参考价值在于：Google 作为平台方，愿意在官方博客上发布这类数据，说明内部验证结果是正向的。但无法判断这些数字是所有任务的平均值还是最佳场景数据，也无法判断对照组的具体定义。

实用建议：如果需要在自己项目中验证，可以对同一任务分别用传统方式和 CLI 方式执行，对比 token 消耗和完成时间。注意控制变量：任务复杂度、agent 模型版本、上下文注入量都需要保持一致才有参考意义。

---

## 边界与后续

这仍然是一个 Preview 阶段的产品。官方尚未发布 GitHub Actions 集成方案、Docker 镜像，Skills 仓库暂不接受公共贡献（仅接受 Issue）。首批 6 个 skill 覆盖的是 Android 开发中相对标准化的迁移场景，复杂业务逻辑的改造任务仍需要人类开发者的判断。

SKILL.md 标准的快速普及是本次发布中最值得关注的现象。格式本身没有技术护城河，壁垒来自社区采纳速度和生态丰富度。OpenClaw 的 SKILL.md 架构与行业标准完全对齐，后续可以关注 Android Skills 通过 MCP 协议的互操作性验证。

后续值得跟进的事项：Google 是否会发布官方 GitHub Actions 集成；Skills 仓库何时开放公共贡献；skydoves/android-skills-mcp 的实际转换质量和兼容度测试。

---

## 参考资料

- [Android Developers Blog: Android CLI](https://android-developers.googleblog.com/2026/04/android-cli-build-android-apps-3x-faster-using-any-agent.html)（2026-04-16）— Google 官方公告
- [github.com/android/skills](https://github.com/android/skills) — Android Skills 官方 GitHub 仓库，Apache 2.0
- [agentskills.io](https://agentskills.io) — SKILL.md 开放标准规范
- [HN 讨论](https://news.ycombinator.com/item?id=43758717)（2026-04-16）— 社区技术讨论
- [skydoves/android-skills-mcp](https://github.com/skydoves/android-skills-mcp) — 第三方 MCP server