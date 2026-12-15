# OpenClaw移动端要来了？Android官宣AI原生支持App Functions

[Carson带你学Android](https://juejin.cn/user/2524134385917293/posts)

2026-03-09 1,661 阅读5分钟


今日，谷歌Google官方正式宣布：Android平台的AppFunctions API，为AI应用提供系统级的【本地MCP】支持，真正的【移动端智能体】的时代即将来临！

![](images/a52-001.webp)

#### 编者原图转写与补译（图 1，AI 辅助）

此图为手机与星芒图标的装饰性插画，用于视觉展示；无可见正文、表格、数字、公式、步骤或代码，无需英文补译。

## 原图转写与补译
- 画面：绿色边框、白色屏幕的手机，前方叠放蓝底白色四角星芒图标；手机底部为[原图裁切]。
- 装饰水印：右下角“掘金技术社区 @ Carson带你学Android”。
 本文主要讲解：

-   Appfunctions是什么？
-   它的作用是什么？
-   实际应用场景在哪里？
-   背后的核心原理是什么？
-   具体该怎么使用？
-   有什么重大意义？

* * *

## Appfunctions是什么？

这是一项允许 App 向系统暴露特定功能的机制，可和 Android 的系统服务集成，从而让系统能够发现并索引到可用的 App 功能。

> 官方文档：[developer.android.com/ai/appfunct…](https://link.juejin.cn/?target=https%3A%2F%2Fdeveloper.android.com%2Fai%2Fappfunctions%3Fhl%3Dzh-cn "https://developer.android.com/ai/appfunctions?hl=zh-cn")

* * *

## 它的作用是什么？

让应用App向 Android 操作系统提供服务、数据和操作，从而让用户可以通过 AI 代理和系统级互动完成任务。 ![](images/a52-002.webp)

#### 编者原图转写与补译（图 2，AI 辅助）

此图以三只手持智能手机及网络、统计图、社交连接等图标，示意移动端内容传播、数据分析与推广；无可转写的信息型正文、表格、公式或代码。

## 原图转写与补译

- **左侧手机**：屏幕绘有视频播放按钮、对话气泡、模拟文字横线及红色按钮；上方为地球网络图标。
- **中间手机**：屏幕绘有搜索栏、放大镜及彩色应用方块；上方为柱状统计图气泡。
- **右侧手机**：屏幕绘有扩音器、对话气泡、模拟文字横线及红色按钮；上方为节点连接图标。
- 屏幕内横线及图形不构成可辨识文字，无对应英文正文可译。
- **底部水印**：掘金技术社区及署名水印。


* * *

## 实际应用场景在哪里？

AppFunctions 让用户使用自然语言完成复杂的目标，从而通常无需通过界面进行逐步手动导航，主要包括三方面：

-   任务管理和工作效率
-   媒体和娱乐
-   跨应用工作流程

### 场景1：任务管理和工作效率

-   用户请求：“提醒我今天下午 5 点在工作场所取包裹”。
-   AppFunction 操作：调用方识别相关的任务管理应用，并调用一个函数来创建任务，根据用户的提示自动填充标题、时间和位置字段。

### 场景2：媒体和娱乐

-   用户请求：“创建一个包含今年热门爵士专辑的新播放列表”。
-   AppFunction 操作：调用方在音乐应用中执行播放列表创建函数，传递“2026 年热门爵士专辑”等上下文作为查询，以立即生成并启动内容。

### 场景3：跨应用工作流程

-   用户请求：“查找 Lisa 的电子邮件中的面条食谱，并将食材添加到我的购物清单”。
-   AppFunction 操作：此请求使用来自多个应用的功能。首先，调用方使用电子邮件应用的搜索功能检索内容。然后，它会提取相关食材，并调用购物清单应用的功能来填充用户的清单。

### 总结

简单来说：你可以通过自然语言通知系统，让系统通过Appfunctions去操作某个app

> 听起来，是不是很像最近很火的【OpenClaw养龙虾🦞】？

![](images/a52-003.webp)

#### 编者原图转写与补译（图 3，AI 辅助）

此图为 OpenClaw 的产品宣传页截图，主要介绍其 AI 助手定位、可代办事项及用户评价；右侧大型龙虾插画遮挡了部分正文。

## 正文转写与中译

**OpenClaw**

**THE AI THAT ACTUALLY DOES THINGS**  
真正能做事的 AI。

> Clears your inbox, sends emails, manages your calendar, check[原图裁切]  
> All from WhatsApp, Telegram, or any chat app you al[原图裁切]

中译：清理收件箱、发送电子邮件、管理日历、检查[原图裁切]。这一切都可通过 WhatsApp、Telegram，或任何你已[原图裁切]的聊天应用完成。

**NEW · Introducing OpenClaw →**  
新消息 · OpenClaw 介绍 →

### What People Say
### 用户评价

以下评价卡片部分字形不清，部分被插画或画面边缘遮挡：

- 左侧评价：
  > [不清]  
  > [不清]

- 中间评价：
  > “@clawdbot is absolute game changer for me.  
  > The amount of things I do from my phone just  
  > doing my breakfast is absolutely breathtaking”

  中译：“@clawdbot 对我来说绝对是改变游戏规则的工具。我仅在吃早餐时，就能用手机完成那么多事情，实在令人惊叹。”

  署名：`@[不清]`

- 右侧评价：
  > “Just had [不清]  
  > turn off the PC [原图裁切]  
  > on it! [不清][原图裁切]”

  中译：“刚刚让[不清]关闭电脑[原图裁切]……[不清][原图裁切]。”

  署名：`@[不清]`

- 下方左侧评价：
  > “[不清] OpenClaw from @steipete [不清]  
  > [不清] should be a standard for OSS”

  中译：“[不清]来自 @steipete 的 OpenClaw[不清]。[不清]应成为开源软件（OSS）的标准。”

- 下方中间评价：
  > “I asked it to take picture of [原图裁切]  
  > [不清][原图裁切]”

  中译：“我让它拍一张[原图裁切]的照片。[不清][原图裁切]”

## 叠加署名／水印

画面右下方：**掘金技术社区 @ Carson带你学Android**。


* * *

## 背后的核心原理是什么？

实际上，Appfunctions是基于MCP和function calling的。流程如下：

1.  AppFunction 声明：Android 应用构建为公开其 AppFunction，例如“创建笔记”或“发送消息”。
2.  架构生成：AppFunctions Jetpack 库会生成一个 XML 架构文件，其中列出了应用中所有已声明的 AppFunctions。Android 操作系统会使用此文件来为可用的 AppFunctions 编制索引。
3.  元数据检索：代理可以通过查询来检索 AppFunction 元数据。
4.  AppFunction 选择和执行：根据用户提示，代理将选择并执行具有相应形参的相应 AppFunction。 ![](images/a52-004.webp)

#### 编者原图转写与补译（图 4，AI 辅助）

此图说明 Android 平台通过 `AppFunctionManager` 向智能体应用提供应用函数元数据与执行能力的流程，以及普通应用、笔记应用向系统提供函数的关系。

## 正文转写与中译

| 原文 | 中文译文 |
|---|---|
| Agent app | 智能体应用 |
| Function calling model | 函数调用模型 |
| Select a function to call | 选择要调用的函数 |
| Retrieve function metadata | 获取函数元数据 |
| Execute the function | 执行该函数 |
| AppFunctionManager in Android Platform | Android 平台中的 `AppFunctionManager`（应用函数管理器） |
| Function 1 | 函数 1 |
| Function 2 | 函数 2 |
| Create note | 创建笔记 |
| Edit note | 编辑笔记 |
| Donate functions to the system | 向系统提供函数 |
| Your app | 你的应用 |
| Notes app | 笔记应用 |

## 图示结构与箭头关系

- 顶部为 **Agent app（智能体应用）**，内部包含 **Function calling model（函数调用模型）**；右侧标注“选择要调用的函数”。
- 中部为 **Android 平台中的 `AppFunctionManager`**，包含四个函数框：
  - 左列：函数 1、函数 2。
  - 右列：创建笔记、编辑笔记。
- 智能体应用与 `AppFunctionManager` 之间以双向箭头连接，标注“获取函数元数据”。
- 智能体应用另有向下指向 `AppFunctionManager` 的箭头，标注“执行该函数”。
- 底部左侧“你的应用”通过分支箭头指向“函数 1”和“函数 2”。
- 底部右侧“笔记应用”通过分支箭头指向“创建笔记”和“编辑笔记”。
- 底部两应用之间的说明为“向系统提供函数”。

水印：右下角署名水印，简记为“掘金技术社区 @ Carson带你学Android”。


* * *

## 具体怎么用？

以【创建、修改和列出笔记功能】的笔记app AppFunctions为示例

```kotlin
/**
 * A note app's [AppFunction]s.
 */
class NoteFunctions(
    private val noteRepository: NoteRepository
) {
    /**
     * Lists all available notes.
     *
     * @param appFunctionContext The context in which the AppFunction is executed.
     */
    @AppFunction(isDescribedByKdoc = true)
    suspend fun listNotes(appFunctionContext: AppFunctionContext): List<Note>? {
        return noteRepository.appNotes.ifEmpty { null }?.toList()
    }

    /**
     * Adds a new note to the app.
     *
     * @param appFunctionContext The context in which the AppFunction is executed.
     * @param title The title of the note.
     * @param content The note's content.
     */
    @AppFunction(isDescribedByKdoc = true)
    suspend fun createNote(
        appFunctionContext: AppFunctionContext,
        title: String,
        content: String
    ): Note {
        return noteRepository.createNote(title, content)
    }

    /**
     * Edits a single note.
     *
     * @param appFunctionContext The context in which the AppFunction is executed.
     * @param noteId The target note's ID.
     * @param title The note's title if it should be updated.
     * @param content The new content if it should be updated.
     */
    @AppFunction(isDescribedByKdoc = true)
    suspend fun editNote(
        appFunctionContext: AppFunctionContext,
        noteId: Int,
        title: String?,
        content: String?,
    ): Note? {
        return noteRepository.updateNote(noteId, title, content)
    }
}

/**
 * A note.
 */
@AppFunctionSerializable(isDescribedByKdoc = true)
data class Note(
    /** The note's identifier */
    val id: Int,
    /** The note's title */
    val title: String,
    /** The note's content */
    val content: String
)
```

> 更多使用请参考文档：[developer.android.com/ai/appfunct…](https://link.juejin.cn/?target=https%3A%2F%2Fdeveloper.android.com%2Fai%2Fappfunctions%3Fhl%3Dzh-cn "https://developer.android.com/ai/appfunctions?hl=zh-cn")

* * *

## 预计什么时候可以用？

对于 AppFunctions的使用，系统的全面支持&推广预计是在马上要更新的Android 17。关于Android 17的介绍，可以看文章： ![](images/a52-005.webp)

#### 编者原图转写与补译（图 5，AI 辅助）

此图为 Android 17 主题宣传配图，以版本徽章和安卓机器人呈现版本标识，无正文说明、表格或代码。

## 原图转写与中译

徽章文字：
> ANDROID  
> 17

中译：安卓 17。

装饰水印（右下角）：掘金技术社区 @ Carson带你学Android。


Google表示，AppFunctions会在Galaxy S26系列和部分Pixel 10设备上推出早期预览版。

具体使用方式：用户只需长按电源键，就可将复杂任务直接交给Gemini，非常方便。 ![](images/a52-006.webp)

#### 编者原图转写与补译（图 6，AI 辅助）

此图并列展示家庭群聊中的餐饮需求与 Gemini 初始界面，用于呈现聚餐点单场景，包括披萨品类、不要洋葱的限制、饮料及配餐需求；底部附模拟演示与适用范围说明。

## 左侧：家庭群聊

**Family Chat — 家庭群聊**  
**Today — 今天**

- **Mary**
  > Movie and pizza night who is in? [表情不清]  
  今晚看电影、吃披萨，谁来？

- **Richard**
  > One large pepperoni pizza! [表情不清] 🍕  
  一个大号意式辣香肠披萨！

- **右侧消息（未显示姓名）**
  > I'm good with that as long as there are no onions.  
  我没问题，只要不放洋葱。

- **Oscar**
  > Large lemonade also.  
  还要大杯柠檬水。

- **Richard**
  > I'll also share one large BBQ chicken pizza with dad.  
  我还会和爸爸一起分享一个大号烧烤鸡肉披萨。

- **Oscar**
  > Garlic knots plzzz!  
  请来点蒜香面包结，拜托啦！

## 右侧：Gemini

- **Gemini**：产品名称。
- **Hello, Lisa**  
  你好，Lisa。
- **Ask Gemini**  
  向 Gemini 提问。

## 底部说明

左侧完整可见：

> Sequences shortened and simulated. Supervise closely, interrupt when needed.  
> Select apps only. Compatibility and availability varies. 18+.

译文：演示片段经过缩短并为模拟内容。请密切监督，必要时中断。仅限部分应用。兼容性和可用性有所不同。仅限 18 岁及以上人士。

右侧可辨残片（不据左侧补齐）：

> quences shortened and simulated. [原图遮挡]  
> Compatibility and availability varies. 18+.

译文：开头 `quences` 是残词，无法独立确定词义；其后可辨内容为「经过缩短并为模拟内容」。[原图遮挡]兼容性和可用性有所不同。仅限 18 岁及以上人士。

右侧首行从 `simulated.` 之后至行末被水印遮挡，不能逐字确认；左侧完整警告见上，不将左侧内容填入右侧转写。

**水印简记：**右下方叠有中文社区及 Android 相关署名水印，遮挡部分底部说明。


* * *

## 有什么重大意义？

### 意义1：从UI驱动到能力驱动

与传统的Intent或DeepLink拉起相比：

-   Intent和DeepLink更多是UI跳转的信号；
-   而AppFunctions具备语义层面的功能描述与发现机制，通过提供了函数级别的语义层接口和配合系统级索引机制，使得能力能让调用方通过系统设计的发现接口主动查找而非被动匹配。

**这是一种从UI驱动向能力驱动转变的底层架构进化。**

![](images/a52-007.webp)

#### 编者原图转写与补译（图 7，AI 辅助）

此图为报告分析主题示意图：笔记本电脑屏幕上绘有齿轮、放大镜及柱状图报告，无具体数据、操作步骤或代码。

## 原图转写与中译

- **REPORT**：报告。
- 报告图标内含五根不同颜色、高度的柱形，无可见坐标轴、数值、单位或图例。
- 底部水印：掘金技术社区 @ Carson带你学Android。


### 意义2：移动端OpenClaw时代即将来临

除了本次推出的AppFunctions，Goolge同步也在推出【无需开发者配合的Intelligent UI Automation（智能UI自动化）】：通过模拟点击、滑动完成任务，如支持外卖、打车等少数场景。

这一系列能力的推出，与OpenClaw（养龙虾🦞）的核心理念高度一致：【让AI拥有操作权限，直接与环境交互】。

这两者看似独立，实则共同指向了一个清晰的未来趋势：**移动端OpenClaw时代即将来临**。

![](images/a52-008.webp)

#### 编者原图转写与补译（图 8，AI 辅助）

此图用于展示 OpenClaw 线下交流聚会主题，主体为活动名称及龙虾、红色卡通形象插图。

## 原图转写与补译

**原文：**
> OpenClaw  
> meetup

**中文：**
> OpenClaw 交流聚会

*装饰水印：右下角“掘金技术社区 @ Carson带你学Android”。*


值得注意的是，苹果Apple已确认下一代Apple Intelligence将由Gemini驱动。**即Gemini将成为横跨Android与iOS的AI底座**，AppFunctions标准有望从安卓规范升维为移动端智能体的通用协议。

![](images/a52-009.webp)

#### 编者原图转写与补译（图 9，AI 辅助）

此图为 Google、Apple 与“Gemini Intelligence”主题的品牌示意图，用于展示相关名称及标识；未包含具体功能说明、数据或操作步骤。

## 原图转写与补译

- **左侧标识：** Google 的“G”标志。
- **中间标识：** Apple 苹果标志。
- **右侧文字：**
  ```text
  Gemini
  Intelligence
  ```
  **中文译文：** Gemini 智能（“Gemini”保留为专有名称）。

**装饰水印简记：** 底部有“MRMAD.com.tw”及“掘金技术社区 @ Carson带你学Android”署名水印。


### 意义3：从“手机”到“智能体终端”的演进

谷歌推出的AppFunctions代表了Android在迈向**AI Agent智能体**生态时代的架构性进步；

而随着AppFunctions的推广和OpenClaw类技术的成熟，一项深刻的变化正逐渐发生：**“智能手机” -> “智能体终端”**，未来的移动设备将成为**个人AI智能体的运行平台**

![](images/a52-010.webp)

#### 编者原图转写与补译（图 10，AI 辅助）

此图为手机端 AI 智能体的概念示意图，以芯片、机器人及任务、图像、计算机等图标表现其功能关联；未呈现具体操作步骤、技术参数或论证正文。

## 原图转写与中译

- 手机芯片中央：**AI Agent**  
  中译：**人工智能体（AI 智能体）**。
- 机器人左侧气泡：**Task**  
  中译：**任务**。
- 机器人右侧气泡：**Task**  
  中译：**任务**。

## 图示信息

机器人周围另有图像、计算机显示器及太阳形图标，无可辨识的说明文字。背景包含柱状图及线框球体等装饰性科技图形，未标明可辨识的数据、单位或图例。

底部有社区来源及作者署名水印，简记。
