# 编者说明

## 来源与版本

- 原文为 Android Performance 博客 2026 年 4 月 28 日发布的文章。
- **版本说明**：RSS 存档抓取于 2026 年 4 月 29 日，为 4 月版；本次从网页提取的是作者修订版，正文含作者标注「核查说明（2026-10-14）」的一段引言，以及多处实质修订，例如：郭明錤消息改为「据……报道」并补 OpenAI 官方信件的说明；ChatGPT 计划任务与通知的表述；A2A 1.0.0 的状态枚举；AppFunctions 的 Jetpack 版本补充（alpha08 → alpha13）；L4「不可出端数据」的定义收窄；豆包手机、OpenClaw/ArkClaw 等产品关系的表述改为不作确认；kernel 层 mmap/io_uring/userfaultfd 的限定等。两版文字差异清单保存在本包内部的工具目录，RSS 存档未改动。
- 本包 `original.md` 采用网页当前版（作者修订版），七张图与 RSS 存档中的图片地址一致。所收版本晚于收藏期且作者已明示修订日期，是否改用 4 月版正文由父代理裁定。
- 全文由脚本从网页正文区提取；文首的导语在网页中为引用块，按引用块保留。

## AI 辅助范围

- 本篇为中文源，无译文。七张信息图均为中文，由本书编者借助 AI 读图转写（见下文）；图中文字量大，转写以节点标题、要点与连线关系为主，个别不可辨处标 `[unclear]`。转写中「Right-side diagram」「Downward arrow」一类英文短语是读图模型标注的位置与连线关系，不是图中文字。
- 篇首总结由本书编者（AI 辅助）撰写。

## 原文说明

- 作者在「核查说明」及多处段落中自行标注了推演与事实的边界（如「不是已落地的 Android 标准」「不是已发布的 AOSP API」），阅读时请连同这些限定。
- 文末「参考与资料来源」所列链接为原文所列，未逐一核实。

## 图中信息转写

### 图 1（`img_001.png`）：Agent OS 必须完成的五件事

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
# Agent OS 必须完成的五件事

AI 手机不是“手机里装助手”，而是 OS 从 App 入口迁移到任务入口。

**Upper-right legend:**
- App → Agent
- Icon → Task
- Grid → Stream

## ① 手机持续理解用户当前状态

位置、通知、屏幕内容、设备连接、会议 / 支付 / 家庭等
现场信息，构成 Agent 执行任务的上下文基础。

- 持续感知，不等用户逐次下指令
- 现场信息 = 任务判断前提
- 上下文越完整，任务越可用

**Right-side illustration:** A central phone with a person icon is connected by dashed lines, without arrowheads, to surrounding icons:
- Upper left: 位置
- Upper right: 通知
- Middle left: 屏幕内容
- Middle right: 设备连接
- Lower left: 会议
- Lower middle: 支付
- Lower right: 家庭

**Downward curved red arrow: ① → ②**

## ② App 从前台入口变成后台能力提供者

账号体系、履约执行、服务网络、支付风控仍在 App 背后，
App 不消失，但入口降级。

- 前台入口弱化，后台能力增强
- 服务仍由 App 提供，但由 Agent 编排
- 用户面对的是任务，不是图标

**Right-side diagram, left → right:**
- Phone containing app icons:
  前台入口
  （降级）
- Red right-pointing arrow →
- Rounded box containing gear, database, globe, shield, and person icons:
  后台能力
  （增强）

**Downward curved red arrow: ② → ③**

## ③ 系统具备可恢复、可取消、可审计的任务运行时

任务状态管理：进度追踪、失败处理、回滚机制、历史审计。
任务是一等公民。

- 任务不是一次点击，而是持续运行对象
- 出错要能停、能退、能查
- Runtime 决定 Agent OS 是否可信

**Right-side diagram:**

任务运行生命周期

启动 → 运行中 → 失败 → 回滚 → 审计

The 运行中 circle contains: **70%**

Below the stages is a horizontal line with red markers and a right-pointing arrow.

进度追踪 / 失败处理 / 回滚机制 / 历史审计

**Downward curved red arrow: ③ → ④**

## ④ 端侧与云端按敏感度和实时性分工

端侧：现场感知、用户确认、紧急刹车；
云端：长时任务、工具调用、长期记忆。

- 敏感数据尽量端侧处理
- 高实时交互优先本地
- 长周期与复杂编排交给云端

**Right-side diagram:**

Left rounded enclosure:
- 端侧（本地）
- 现场感知
- 用户确认
- 紧急刹车

**Red bidirectional arrow ↔**

Right cloud-shaped enclosure:
- 云端
- 长时任务
- 工具调用
- 长期记忆

**Downward curved red arrow: ④ → ⑤**

## ⑤ 跨 App、跨设备、跨云执行的权限与责任边界

每步操作都有明确权限来源、责任归属和可回滚的执行边界。

- 谁授权，谁发起，谁执行，谁担责
- 边界清晰，系统才可规模化协同
- 没有责任链，就没有 Agent OS

**Right-side diagram, left → right:**

授权
（谁授权）
→ 发起
（谁发起）
→ 执行
（谁执行）
→ 担责
（谁担责）

A bracket-like line beneath the four stages has upward-pointing arrows toward the stages.

可回滚的执行边界

## Bottom statement

入口不是从 App 开始，而是从任务开始
```

### 图 2（`img_002.png`）：一个跨 App 任务如何变成 OS 对象

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
# 一个跨 App 任务如何变成 OS 对象

Agent OS 不能只把 prompt 丢给模型，而要把目标拆成系统可管理对象

## ① Intent（用户目标）
来自语音、文字、截图、相机、通知、
剪贴板或外部设备。系统先识别任务
类型、涉及 App、账号凭据、公司策略、
是否需要联网和用户确认

**Right-side labels, grouped in two rows:**
- 语音　文字　截图　相机
- 通知　剪贴板　外部设备　识别与确认

**Downward arrow: ① → ②**

## ② Context（最小现场信息）
裁剪到足够完成任务，不把整个
相册 / 聊天记录 / 文档交给云端

**Right-side labels:**
- 文档片段　图片裁剪　聊天摘要　表单字段
- 只取必要，不越界

**Downward arrow: ② → ③**

## ③ Capability（可执行能力）
OCR、AppFunction、浏览器表单、
公司 API、文件上传等，每个含
来源、权限、成本、风险

**Right-side labels, grouped in two rows:**
- OCR　AppFunction　浏览器表单　公司 API
- 来源　权限　成本　风险

**Downward arrow: ③ → ④**

## ④ Plan（可检查的步骤）
读取 → 提取 → 查验 → 填写 →
上传 → 确认 → 提交 → 保存回执，
系统记录每一步

**Right-side sequence, grouped in two rows:**
- ①读取 → ②提取 → ③查验 → ④填写
- ⑤上传 → ⑥确认 → ⑦提交 → ⑧保存回执

**Downward arrow: ④ → ⑤**

## ⑤ Permission Grant（临时细粒度授权）
“本次任务能不能读这张发票、
能不能提交表单”——
比 App 权限更短更细

**Right-side labels:**
- 读这张发票　提交此表单　上传该文件　有效期短
- 按任务、按数据、按步骤授权，完成即失效

**Downward arrow: ⑤ → ⑥**

## ⑥ Artifact（任务产物）
报销草稿、提交回执、字段、
审批编号、失败截图、操作日志，
可被后续任务引用

**Right-side labels, grouped in two rows:**
- 报销草稿　提交回执　字段　审批编号
- 失败截图　操作日志　可被后续任务引用

**Downward arrow: ⑥ → ⑦**

## ⑦ Audit（可追溯审计）
调用谁、用哪些数据、哪步用户
确认、失败在哪里，责任可判

**Right-side labels:**
- 调用谁　用哪些数据　哪步用户确认　失败在哪里　责任可判

---

## Bottom comparison

### Left: 旧 Android 对象

| Title | Text below |
|---|---|
| App | 应用容器<br>边界较粗 |
| Activity | 界面与交互<br>生命周期粗 |
| Service | 后台服务<br>独立运行 |
| Intent | 传递消息<br>说人听单 |
| Permission | 安装时授予<br>粒度粗 |
| Notification | 被动提示<br>不可追溯 |

### Center
VS

### Right: 新 Agent OS 对象

| Title | Text below |
|---|---|
| Task | 跨 App 目标<br>可拆可管 |
| Step | 最小可执行<br>可检查 |
| Capability | 可执行能力<br>可组合评估 |
| Context | 最小现场<br>按需裁剪 |
| Artifact | 任务产物<br>可复用引用 |
| Grant | 临时授权<br>细粒度 |
| Audit | 全链路审计<br>责任可判 |

## Bottom statement

Agent OS 不是独立 App 能完成的事，
只有系统层能统一管理所有 App 的能力、权限和审计
```

### 图 3（`img_003.png`）：三条技术路线长期并存（GUI Agent / App Functions / A2A-MCP / Capability Router）

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
# Top heading

**三条技术路线长期并存**

- Upper left: 长期主义 → (arrow pointing right)
- Upper right, beside a lightbulb: 能力分层 / 逐步演进

---

# A — GUI Agent兼容层

**Left-side bullets:**
- 解决“开发者没配合、App没暴露能力、用户现在就要完成”的问题
- 适合长尾场景和过渡期
- 适合用户可见的低风险操作

**Red warning:**
- 不适合支付、发消息、改设置、删数据、下单等高风险默认路径

**Center flow, left → right:**

看见界面 → 识别 + 操作 → 完成任务

**Below the flow:**
- 优点：无需开发者配合，覆盖广
- 缺点：脆弱、慢、易受界面变化影响

**Right-side box:**
> 长尾
> 过渡

**Below that box:**
> 先做起来
> 再逐步
> 结构化

**Relationship:** A points downward to B.

---

# B — App Functions本地能力层
**Subtitle:** (App Intents)

**Left-side bullets:**
- App用结构化方式声明能力：
  创建笔记、发消息、建日程、搜索商品、
  提交订单、生成图片、导出视频
- 需要开发者配合，但形成规模后：
  可靠、快速、可审计
- 安全性优于GUI Agent

**Center row of capability icons, left → right:**

笔记　消息　日程　搜索　下单　图像　视频　...

**Below the icons:**

结构化接口 → 标准化能力 → 可组合调用

**Checkmarked items:**
- ✓ 速度快，体验流畅
- ✓ 可审计，可追踪
- ✓ 权限最小化，安全可控

**Right-side box:**
> 结构化
> 声明

**Below that box:**
> 标准化能力
> 构建生态
> 规模效应

**Relationship:** B points downward to C.

---

# C — A2A/MCP协作层

**Left-side bullets:**
- MCP面向工具和数据源
- A2A面向Agent之间的发现、委托和交付
- 跨设备协同：云端Agent、
  车机Agent、电脑Agent、企业Agent
- 协议不取代本地API，
  但让跨端任务变得可描述

**Center-left heading:**

A2A：Agent之间协作

**Diagram beneath:** Two robot icons connected by arrows in both directions.

发现 → 委托 → 交付

**Center-right heading:**

MCP：连接工具与数据

**Icon labels, left → right:**

工具　数据源　服务　...

**Shared task box beneath:**

任务描述（意图 + 上下文 + 约束）

A curved arrow leads from the discovery/delegation/delivery area into the task-description box. Arrows branch downward from the task-description area to:

- 云端Agent
- 车机Agent
- 电脑Agent
- 企业Agent
- ...

**Right-side box:**
> 跨设备
> 协同

**Below that box:**
> 标准协议
> 让协作
> 无处不在

**Relationship:** C points downward to D.

---

# D — Capability Router路由决策

**Left-side bullets:**
- 用户只表达目标，系统自动决策
- 路由依据：任务类型、风险等级、
  可用能力、网络状态、隐私等级、成本
- 输出：任务状态、用户确认、
  审计记录、结果归档

**Center flow:**

用户目标
我想要...

→ **路由决策引擎** →

- ① 端侧处理
- ② App Function
- ③ GUI Agent
- ④ MCP/A2A协作

The four options are grouped by a bracket. Red checkmarks appear beside the first three options. A rightward arrow leads to:

**输出**
- ✓ 任务状态
- ✓ 用户确认
- ✓ 审计记录
- ✓ 结果归档

**Right-side orange box:**
- 任务类型
- 风险等级
- 隐私·成本

**Below that box:**
> 动态路由
> 最优执行

---

# 实际场景举例

Four horizontal example rows:

### Row 1
“修完照片” → 端侧模型 / 直接处理 → 快速完成 → 本地保存 / 分享

**Right-side checkmarked note:**
> 低风险·离线可行
> 端侧优先

### Row 2
“会议录音整理成纪要并发飞书” → 录音转写 + 文档 + 飞书API → 用户确认发送

**Right-side checkmarked note:**
> 中等风险·需确认
> 结构化能力优先

### Row 3
“比较三条亲子游路线，预算2万” → 云端长时间查询
查攻略 + 对比 + 生成方案
→ 手机同步日历 / 位置 / 支付确认

**Right-side checkmarked note:**
> 高复杂度·多模态
> 跨端协同 + 关键确认

### Row 4
“取消快过期订阅” → 优先App Function
无则GUI Agent
→ 付款变更
必须用户确认

**Right-side checkmarked note:**
> 高风险·敏感操作
> 确认 + 审计必需

---

# 核心判断

**Starred statement:**
> Agent OS比助手App更复杂：
> 助手App可以失败后道歉，
> Agent OS一旦承诺执行就要面对真实世界的副作用。

**Starred statement:**
> 不能只追求聪明，还要可控、可解释、可恢复。

**Right-side grouped relationships:**
- 可控 → 有边界
- 可解释 → 能说明
- 可恢复 → 能回退

**Large closing quotation:**

“助手App可以失败后道歉，Agent OS承诺执行就要面对真实副作用”

---
```

### 图 4（`img_004.png`）：Android 短期 Agent OS 架构：系统服务是主战场

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
# Android短期Agent OS架构
Android短期Agent OS架构：系统服务是主战场

## Top blue group — 第一层：Agent UI / 任务流

- 用户看到的是任务状态：正在执行、等待确认、已完成、失败、可恢复
- 入口：主屏、锁屏、通知、悬浮入口、多设备续接
- 聊天框只是入口之一，前台是任务流

**State diagram on the right:**
- 执行 → box: 执行中
- 确认 → box: 等待确认
- 完成/失败 → boxes: 已完成 / 失败
- 执行中 → 等待确认
- 等待确认 → 已完成
- 等待确认 → 失败
- 失败 ↓ 可恢复

**Downward arrow:** 第一层 → 第二层

## Green group — 第二层：Agent Runtime（最缺的语义层） 核心缺口

### ① TaskRuntime
- 状态机
- 产物（Artifact）
- 取消
- 恢复
- 回滚

### ② ContextService
最小化现场快照：
- 界面快照
- 输入上下文
- 屏幕/焦点状态
- 外部依赖摘要
- 可最小重建

### ③ CapabilityRouter
- App Functions 路由
- A2A 路由（端云）
- MCP 路由
- GUI Agent 路由
- 能力匹配与降级

### ④ MemoryService
- 短上下文（会话）
- 长期偏好（Profile）
- 可删除记忆
- 记忆索引与检索
- 去重与压缩

### ⑤ Policy / Consent / Audit
- 授权（Per-Task）
- 同意（用户/管理员）
- 风险分级（低/中/高）
- 审计记录（不可篡改）
- 责任归属与追踪

**Downward arrows:** 第二层 → 第三层; 第二层 → 云端Agent Runtime

## Middle-left purple group — 第三层：Android Framework

**Left section:**
- PackageManager、PermissionController、ActivityTaskManager
- NotificationManager、AppSearch、ContentProvider
- Credential、Keystore、StrongBox、JobScheduler、RoleManager

变化：旧对象被更高层 Task 语义包裹

**Right section:**
- Framework服务不理解“任务意图”，由上层Runtime解读
- 提供能力、权限、数据与调度原语
- 结果与状态回流到任务语义层

**Downward arrow:** 第三层 → 第四层

## Middle-left orange group — 第四层：沙箱与运行时

**Left section:**
- ART（Java/Kotlin）、native runtime
- isolatedProcess、SDK Runtime、Microdroid / 虚拟化
- 端侧模型运行时、embedding、VLM前处理、GUI自动化沙箱

**Right section:**
执行环境
与隔离层

**Downward arrow:** 第四层 → 第五层

## Lower-left blue group — 第五层：HAL / 内核 / 硬件

**Left section:**
- NPU / GPU / CPU、内存分层、低功耗 sensor hub
- TEE / SE、Binder、SELinux、cgroup、seccomp
- 内核负责资源、安全、隔离和性能，不承载Agent语义

**Right section:**
资源、内核能力、
安全底座与性能
基础设施

## Middle-right green-outlined box — 云端Agent Runtime

- 长任务沙箱、浏览器、代码工具、文档工具、长期记忆
- A2A 网关、push 回调、数据策略
- 端云同步：Task、Artifact、授权、审计、状态
- 弹性算力与模型服务
- 跨设备、多模态协同

**Connections:**
- 第二层 ↓ 云端Agent Runtime
- Two bidirectional arrow pairs connect 第四层 and 云端Agent Runtime.
- Two curved bidirectional arrow pairs connect 第五层 and 云端Agent Runtime.

## Bottom section — 四组工程服务

### ✓ 任务服务组
- TaskManagerService
- TaskStateStore
- ArtifactProvider
- TaskHistoryProvider
- TaskRecoveryService
- CancellationService
- RollbackService

### ✓ 能力服务组
- CapabilityRegistryService
- AppFunctionIndexer
- AgentCardRegistry
- McpToolBridge
- GuiAutomationBroker
- CapabilityScoringService
- RoutePolicyService

### ✓ 上下文与记忆服务组
- ContextSnapshotService
- SemanticIndexService
- PreferenceMemoryService
- EphemeralTaskMemory
- MemoryDeletionService
- EmbeddingService
- RecallOrchestrator

### ✓ 策略与安全服务组
- AgentPolicyService
- ConsentManager
- AuditLogService
- RiskClassifier
- EnterprisePolicyAdapter
- SecureExecutionBroker
- DataPolicyEnforcer

## ☆ 关键判断
- Agent语义不该塞进kernel。
- 短期更值得投入：System Server、HAL runtime、端侧模型服务、SystemUI、权限UI和云端协议。
- 核心结论：主战场在 System Server、Framework 与 云端Agent Runtime 之间，通过统一的任务语义层连接端侧能力与云端智能，形成可演进的 Agent OS。

## Bottom statement
主战场不在 kernel，而在 Framework 与云端Agent Runtime 之间
```

### 图 5（`img_005.png`）：数据分级决定端云路由（L0–L4）

图中的 L0–L4 分级为作者的设计示例；正文「核查说明」与 L4 段落已对图中「绝不出端」「脱敏」等表述作了限定。

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
# 数据分级决定端云路由

**Top banner**
> 端云分工不能只按「模型大小」决定，要按
> **数据敏感度、实时性、任务时长、副作用风险** 共同决定

## Data-level rows (top to bottom)

### L0 — 公开数据
**Examples**
> 例：天气、公开网页、公开商品信息、
> 公开交通信息

**★ 可直接云端处理**
- 风险低，适合云端
  检索/生成

**Diagram and relationship:** Cloud → globe.

**Right-side labels**
> 可缓存
> 可公开

A checkmark appears at the right.

### L1 — 低敏个人数据
**Examples**
> 例：用户主动提供的需求、当前城市、
> 偏好的酒店类型、公开日程标题

**★ 授权后上云**
- 需说明使用目的
- 设置过期时间

**Diagram and relationship:** A user/document icon with a checkmark → cloud. A clock icon appears beside the bullet items.

**Right-side labels**
> 用户知情
> 可控授权

A checkmark appears at the right.

### L2 — 中敏个人数据
**Examples**
> 例：完整日历、购物历史、常用联系人、
> 位置历史、文件摘要、
> 工作项目名称

**★ 裁剪脱敏后上云**
- 按任务最小化取数
- 可临时授权

**Diagram and relationship:** Scissors overlap a document; a dashed arrow points from the document → cloud with a padlock. A shield/checkmark icon appears beside the bullet items.

**Right-side labels**
> 脱敏传输
> 最小必要

A checkmark appears at the right.

### L3 — 高敏数据
**Examples**
> 例：聊天内容、相册原图、健康数据、
> 精确位置、公司文件、
> 家庭关系、财务信息

**★ 默认端侧**
- 必要时只传最小片段
  （如向量/摘要/统计）

**Diagram and relationship:** A phone containing a shield/checkmark → cloud via a curved solid arrow. Below it, a curved dashed arrow points back toward the phone; a red X appears at its cloud-side end.

**Right-side labels**
> 端侧处理优先
> 减少暴露面

A checkmark appears at the right.

### L4 — 不可出端数据
**Examples**
> 例：生物识别、支付密钥、Passkey 私钥、
> 银行验证码、企业证书、
> 设备密钥

**★ 禁止上云**
- 仅在端侧安全边界内使用，
  云端最多拿确认结果

**Diagram and relationship:** A locked phone stands beside a key. A curved arrow runs from the key toward a cloud, with a red X blocking the route.

**Right-side labels**
> 严禁离端
> 本地安全域

A checkmark appears at the right.

---

## Bottom-left group — 路由流程

### Numbered upper flow, left to right
**① 用户任务**
→ **② 识别任务
类型与风险**
→ **③ 拆分
所需数据**
→ **④ 按 L0-L4
分级**

The boxes contain, respectively, a person/checklist icon, a warning triangle, puzzle pieces, and colored bars.

### ⑤ Branches beneath the upper flow
The flow branches downward into four boxes, arranged left to right:

**端侧处理**
> （L3/L4 优先）

Phone and shield/checkmark icons.

**脱敏上云**
> （L2 裁剪脱敏）

Cloud and scissors icons.

**单次授权**
> （L1 授权时效）

Key icon.

**禁止上云**
> （L4 严格禁止）

Prohibition icon.

The four branches connect below and lead down to:

### ⑥ 记录审计与过期时间
> ✓ 操作留痕 ✓ 数据来源 ✓ 用途说明 ✓ 删除时间

Clipboard and clock icons appear in this box.

**Side annotations**
- Left, beside a curved arrow:
  > 最小必要
  > 按需取数
- Right, beside an upward arrow:
  > 默认端侧
  > 策略先行！

---

## Bottom-right group — 系统UI可视化

Each row begins with a green checkmark.

### 任务卡明确显示：
> 用了哪些图片、日程、网页

Image, calendar (“31”), and globe icons appear on the right.

### 上传的是字段还是原图
Right-side labels:
> 原图 ×
> 字段/摘要 ✓

### 凭据是否离端
A key icon appears with:
> 离端 ×
> 留端 ✓

### 临时上下文何时删除
A clock icon appears with:
> 到期删除
> 自动清理

### 用户可在任务历史中
> 删除记忆

A trash-bin icon appears with:
> 一键删除
> 全部/单条

**Bottom outlined box**
> 边界与状态清晰可见，用户始终掌控数据流向！

---

## Bottom quotation
> “没有数据分级，Agent 会比任何 App 都更像黑盒”
```

### 图 6（`img_006.png`）：2026–2032：Agent 手机演进与玩家格局

时间表为作者 2026 年 4 月提出的情景推演，正文已注明不是厂商承诺。

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
# 2026-2032：Agent 手机演进与玩家格局

## Left column: 1. 时间线：手机与 Agent 的演进路径

### 2026-2027 — 助手前置、App 网格保留
- 侧键/语音/锁屏/通知交给 AI 助手；
- Now Brief、Now Bar、智能通知铺开；
- GUI Agent 部分出现。

**Dashed box within this stage:**
暴露四类工程缺口：
- ① 任务状态
- ② 权限确认
- ③ 能力路由
- ④ 失败恢复

**Downward arrow → 2028**

### 2028 — 外部参照出现
- OpenAI 可能推出任务流优先 AI 手机。
- 评测指标扩展到任务完成率、隐私分级、长任务恢复。

**Downward arrow → 2029-2030**

### 2029-2030 — App 入口退后
- 主屏出现对话、任务、记忆三种常驻视图；
- App Store 增加能力商店属性。

**Labels inside the accompanying phone-screen illustration, left to right:**
- 对话
- 任务
- 记忆

**Downward arrow → 2031-2032**

### 2031-2032 — 多设备 Agent
- 手机是身份中心；
- 眼镜/耳机/手表/车机分工协作；
- OS 边界扩展到个人任务系统。

**Illustrated relationship:** A central phone is connected by dashed lines to glasses at the upper left, earbuds at the upper right, a watch at the lower left, and a car at the lower right. No arrowheads are shown on these connections.

## Right column: 2. 主要玩家格局（五大阵营）

### OpenAI
- 模型+品牌+订阅
- 约束：App 可调用权、本地服务
- 形态：任务流优先设备

### Apple
- 端侧硬件+隐私+App Store
- 约束：不伤害既有生态
- 形态：Siri+App Intents

### Google+Samsung
**Text beneath the Android illustration:**
SAMSUNG

- Android+Gemini+Galaxy AI
- 约束：阵营分散
- 形态：AppFunctions+Now Brief

### 字节豆包
**Text beneath the character illustration:**
豆包

- 中文内容+云+模型
- 约束：无OS主导权
- 形态：系统级助手+自家服务

### 中国OEM
- 系统权限+渠道+合规
- 约束：协议碎片
- 形态：ROM级Agent

**Node relationships:** The five player boxes are stacked vertically, with no arrows or connecting lines between them or to the timeline.

## Bottom quotation

“两边在 2028 年前后相遇，
谁先理解任务，谁先掌握入口”
```

### 图 7（`img_007.png`）：Agent OS 第一屏：任务工作台（概念草图）

正文已注明这是概念草图，不是已发布手机系统截图。

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
## Header

- Top left: `Gracker 系列·07`
- Top right: `编辑部笔记`
- Main title: `Agent OS 第一屏：任务工作台`

## Screen sketch and annotations

A small screen sketch beneath the title contains three vertical sections with miniature boxes and lines; no legible text is visible inside.

To its right:
泛屏概念草图
任何可承载
Agent OS 第一屏的屏幕
A curved arrow points **leftward from this annotation toward the screen sketch**.

Below the sketch:
第一屏从 App 陈列柜
转向任务工作台。
纯聊天入口会让用户反复表达，
且任务状态不可见。

Right-side note:
从“找功能”
到“推任务”
范式改变。

## Numbered rows

### 01 — 核心判断
The explanatory text and right-side note for this row are the text directly beneath the screen sketch, transcribed above.

### 02 — 任务流

Center:
执行中、待确认、已完成、失败、可恢复。
每个任务显示来源、状态、下一步、
风险提示。

Right-side note:
让任务状态
一目了然。

### 03 — 今日状态

Center:
日历、天气、出行、健康、消息、
账单、家庭事项整理成短摘要。
不是普通信息流，而是任务入口。

Right-side note:
信息为任务服务，
而非占用注意力。

### 04 — 快速表达入口

Center:
语音、文字、截图、拍照、
分享内容。
聊天只是入口之一，不是系统全部。

Right-side note:
降低表达成本，
先有任务意图。

### 05 — App Fallback

Center:
不可靠、高风险、
需要沉浸体验、
用户想亲自操作时，
回到传统 App。

Right-side note:
不是替代一切，
而是知道何时
交还控制权。

### 06 — 生成式界面

Center:
临时生成表单、比较表、
确认卡、摘要页，
把任务中间状态变成
可操作界面。

Right-side note:
界面随任务生成，
用完即消失，
少即是多。

### 07 — 记忆界面

Center:
用户能查看 Agent 记住什么、
为何记住、如何修改删除；
按主题、来源、敏感度管理。

Right-side note:
透明、可控、
可管理的记忆。

### 08 — 能力视图

Center:
展示哪些 App、Agent、服务可调用；
哪些能力需确认；
哪些能力被禁用。

Right-side note:
能力清单，
知情调用。

## Bottom statement and footer

第一屏是用户生活和工作的轻量任务工作台。

Gracker · 让复杂系统为人服务

## Relationships and layout

The only explicit arrow points from the upper-right screen annotation leftward to the screen sketch. The eight numbered rows are aligned sections, not connected by arrows; each pairs a left-hand title with central explanatory text and a right-hand note.

The portrait page has a large handwritten title across the top, followed by a small screen sketch and eight horizontally separated rows. Pastel numbered blocks run down the left, while colored underlines emphasize titles and phrases; a large concluding statement and small footer anchor the bottom.
```
