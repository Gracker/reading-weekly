# 你的 Android App 还没接 AI？Gemini API 接入全攻略

- **来源**：掘金
- **原文链接**：https://juejin.cn/post/7613282719573229618
- **作者**：黄林晴
- **日期**：2026-03-05
- **浏览**：1971 | **点赞**：9 | **收藏**：21

---

# 你的 Android App 还没接 AI？Gemini API 接入全攻略ChatGPT 出来都三年了。 你的 App
> 发布时间: 2026-03-05T00:32:56.000Z
> 原文链接: https://juejin.cn/post/7613282719573229618

---



# 你的 Android App 还没接 AI？Gemini API 接入全攻略

[黄林晴](https://juejin.cn/user/3985057546510423/posts)

2026-03-05 1,974 阅读5分钟

已关注

ChatGPT 出来都三年了。

你的 App 里，还没有一行 AI 代码？

不是不想接，是不知道从哪下手。Gemini、Vertex AI、Google AI Studio……搜一圈全是英文文档，硬着头皮读完，发现还有 quota 限制、计费问题、网络问题。

这篇文章帮你把这些全理清楚。

![gemini\_android\_cover.png](images/a51-001.webp)

#### 编者原图转写与补译（图 1，AI 辅助）

此图为 Android 应用接入 Gemini API 的教程封面，展示创建 `gemini-2.0-flash` 模型、流式生成内容及更新界面状态的代码示例。

## 正文转写与中译

左侧标题：
- `Android`：安卓
- `App + AI`：应用 + 人工智能
- 入门到上线
- Gemini API 接入全攻略（Gemini 应用程序编程接口接入全攻略）

底部标题：
- Android × Gemini API 从零到上线完整指南

## 代码原文

```kotlin
val model = GenerativeModel(
    modelName = "gemini-2.0-flash",
    apiKey = BuildConfig.GEMINI_API_KEY
)

val response = model
    .generateContentStream(prompt)
    .collect { chunk ->
        _uiState.update { it + chunk.text }
    }
```

代码释义：创建生成式模型 `model`，模型名称为 `gemini-2.0-flash`，API 密钥取自 `BuildConfig.GEMINI_API_KEY`。通过 `generateContentStream(prompt)` 根据提示内容进行流式生成，用 `collect` 收集各个内容块 `chunk`，并通过 `_uiState.update` 将 `chunk.text` 追加到当前状态 `it`。

署名水印：掘金技术社区 @ 黄林晴。


## 先搞清楚你要接的是哪个 Gemini

Google 的 AI 产品线让人头大，同样叫"Gemini API"，入口有三个：

**Google AI Studio（gemini.google.dev）** 面向开发者个人，免费额度慷慨，拿 API Key 就能用。适合学习、原型验证、小项目。

**Vertex AI（cloud.google.com/vertex-ai）** 企业级，走 Google Cloud，需要 GCP 账号。支持更多模型、更高并发、数据不用于训练。适合正式上线的产品。

**Android Gemini SDK（本地推理）** 把模型跑在设备上，不联网，隐私好，但只支持 Gemini Nano，能力有限。

大多数开发者从 **Google AI Studio** 起步，上线再迁 Vertex AI。

本文重点讲这条路。

![gemini\_android\_comparison.png](images/a51-002.webp)

#### 编者原图转写与补译（图 2，AI 辅助）

此图对比 Gemini API 的三种接入方式，按项目阶段说明各自适用场景、优势与限制，用于选择合适的接入入口。

# Gemini API 三种接入方式
根据项目阶段选择合适的入口

| 项目 | Google AI Studio（Google AI 工作室） | Vertex AI（Vertex 人工智能平台） | Android 本地推理 |
|---|---|---|---|
| 推荐标记 | 推荐起步 | 推荐上线 | 特殊场景 |
| 定位 | 个人开发者首选 | 企业级生产环境 | 设备端 Gemini Nano |
| 特点一 | 免费额度充足 | 数据不用于训练 | 完全离线 |
| 特点二 | 拿 Key 即用 | 高并发 SLA | 零延迟 |
| 特点三 | 适合原型验证 | 更多模型选择 | 隐私最佳 |
| 限制／条件 | 生产环境不推荐 | 需要 GCP 账号 | 仅 Nano 模型 |

## 英文补译
- **Gemini API**：Gemini 应用程序编程接口。
- **Android**：安卓。
- **Key**：密钥；“拿 Key 即用”即获取密钥后即可使用。
- **SLA**：服务等级协议；“高并发 SLA”即高并发场景下的服务等级协议保障。
- **GCP**：Google Cloud Platform，Google 云平台。
- **Gemini Nano**：Gemini Nano 模型名称；“设备端 Gemini Nano”指在设备本地运行该模型。
- **仅 Nano 模型**：仅支持 Nano 模型。

水印：右下角“掘金技术社区 @ 黄林晴”。


## 拿到 API Key，五分钟跑起来

打开 [aistudio.google.com](https://link.juejin.cn/?target=https%3A%2F%2Faistudio.google.com "https://aistudio.google.com")，登录 Google 账号，点「Get API Key」，复制保存好。

然后在项目里加依赖：

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
// build.gradle.kts (app)
dependencies {
    implementation("com.google.ai.client.generativeai:generativeai:0.9.0")
}
```

最简单的调用，十行代码：

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
val model = GenerativeModel(
    modelName = "gemini-2.0-flash",
    apiKey = "YOUR_API_KEY"
)

val response = model.generateContent("用一句话介绍 Kotlin 协程")
println(response.text)
```

跑起来了吧？

但你肯定不会把 API Key 明文写在代码里。

## API Key 怎么安全存放

别用硬编码，别提交到 Git。

**方法一：local.properties（推荐开发阶段）**

properties

 体验AI代码助手

 代码解读

复制代码

```properties
# local.properties（已加入 .gitignore）
GEMINI_API_KEY=your_key_here
```

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
// build.gradle.kts
android {
    buildFeatures { buildConfig = true }
    defaultConfig {
        buildConfigField(
            "String",
            "GEMINI_API_KEY",
            "\"${properties["GEMINI_API_KEY"]}\""
        )
    }
}
```

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
// 使用
val apiKey = BuildConfig.GEMINI_API_KEY
```

**方法二：走后端中转（推荐生产环境）**

API Key 放服务端，Android 端只调你自己的接口。这样 Key 不会出现在 APK 里，被反编译也拿不到。

生产环境一定要走方法二。

## 真正有用的功能：流式输出

一次性等模型生成完再显示，用户体验很差。流式输出（Streaming）才是正确姿势，像打字机一样逐字显示。

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
viewModelScope.launch {
    val prompt = "解释一下什么是 Flow，要通俗易懂"

    model.generateContentStream(prompt).collect { chunk ->
        chunk.text?.let { text ->
            _uiState.update { it + text }
        }
    }
}
```

配合 Compose 展示：

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
@Composable
fun AiResponseScreen(viewModel: AiViewModel = viewModel()) {
    val text by viewModel.uiState.collectAsStateWithLifecycle()

    LazyColumn {
        item {
            Text(
                text = text,
                modifier = Modifier.padding(16.dp)
            )
        }
    }
}
```

流式输出的体验和一次性输出差得远，这个优先级要高。

![gemini\_android\_streaming.png](images/a51-003.webp)

#### 编者原图转写与补译（图 3，AI 辅助）

此图对比“一次性输出”与“流式输出”的等待过程、用户体验及代码示例，用于说明流式输出如何通过逐步呈现生成内容改善等待体验。

# 流式输出 vs 一次性输出

## 一次性输出

**时间线：** 等待... 等待... 等待...（3~10秒）→ 全部显示

**用户体验：**

长时间白屏 → 用户以为卡住了  
→ 点了多次按钮  
→ 退出了 App（应用）

**代码转写：**

```text
// [不清]
val response = model
    .generateContent(prompt)
println(response.text) // [不清]
```

标识符释义：`response` 为响应，`model` 为模型，`generateContent` 为生成内容，`prompt` 为提示词，`println` 为打印并换行，`text` 为文本。

## 流式输出

**时间线逐步显示：**

```text
H
He
Hell
Hello
Hello,
Hello, AI!
```

中文对应：以上逐步拼出“你好，人工智能！”。

**用户体验：**

立即看到第一个字 → 知道在生成  
→ 有参与感，愿意等待  
→ 体验接近 ChatGPT

**代码转写：**

```text
// [不清]
model.generateContentStream(prompt)
    .collect { chunk ->
        _ui.update { it + chunk.[不清]
```

代码末行右侧受水印遮挡，后续内容[原图裁切]。

标识符释义：`model` 为模型，`generateContentStream` 为流式生成内容，`prompt` 为提示词，`collect` 为收集，`chunk` 为数据块，`_ui` 为界面相关标识符，`update` 为更新，`it` 为当前对象的隐式参数。

**水印：** 掘金技术社区 @ 黄林晴。


## 多轮对话怎么做

单次问答用 `generateContent`，多轮对话用 `startChat`，SDK 会帮你维护历史记录。

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
val chat = model.startChat(
    history = listOf(
        content(role = "user") { text("你好，我在学 Android 开发") },
        content(role = "model") { text("太棒了！你目前学到哪个阶段了？") }
    )
)

// 继续对话
val response = chat.sendMessage("我刚学完 Jetpack Compose")
println(response.text)
```

历史记录由 SDK 自动拼接进每次请求，你不用手动管理。

如果要持久化对话历史（App 重启后还在），自己把 history 序列化到本地存储就行。

## 图片理解：多模态输入

Gemini 是原生多模态模型，传图片直接分析。

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
val bitmap = BitmapFactory.decodeResource(resources, R.drawable.screenshot)

val response = model.generateContent(
    content {
        image(bitmap)
        text("这张截图里有什么 bug？帮我分析一下")
    }
)
println(response.text)
```

结合相机或图库选择器，可以做出「拍照识别」「截图分析」等功能，很有实用价值。

## System Prompt：让模型有个性格

想让模型只回答特定领域的问题？用 `systemInstruction`。

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
val model = GenerativeModel(
    modelName = "gemini-2.0-flash",
    apiKey = apiKey,
    systemInstruction = content {
        text("""
            你是一个专业的 Android 开发助手。
            只回答 Android 开发相关的问题。
            回答要简洁，优先给出代码示例。
            如果用户问的不是 Android 相关问题，礼貌拒绝并引导回正题。
        """.trimIndent())
    }
)
```

System Prompt 是塑造 AI 功能边界的核心手段，别忽略它。

## 踩坑记录

**坑一：国内网络访问不了**

`generativelanguage.googleapis.com` 在国内被墙。开发阶段可以走代理，生产环境必须走自己的后端中转，或者用支持的地区节点。

**坑二：免费额度限制**

Google AI Studio 免费版有 RPM（每分钟请求数）限制，Gemini 2.0 Flash 免费版 15 RPM。压测或高并发场景会触发 429 错误，要加重试逻辑：

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
suspend fun generateWithRetry(prompt: String, maxRetry: Int = 3): String {
    repeat(maxRetry) { attempt ->
        try {
            return model.generateContent(prompt).text ?: ""
        } catch (e: Exception) {
            if (attempt == maxRetry - 1) throw e
            delay(2000L * (attempt + 1)) // 指数退避
        }
    }
    return ""
}
```

**坑三：响应内容被截断**

模型默认有最大 token 输出限制，长文本可能被截断。可以在 `GenerationConfig` 里配置：

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
val config = generationConfig {
    maxOutputTokens = 8192
    temperature = 0.7f
}

val model = GenerativeModel(
    modelName = "gemini-2.0-flash",
    apiKey = apiKey,
    generationConfig = config
)
```

**坑四：APK 被逆向拿到 Key**

前面说了，生产环境一定走后端中转。APK 里的任何字符串，有经验的人五分钟能提取出来。

## 从 Google AI Studio 迁移到 Vertex AI

项目成熟了、要上线了，把 Key 换成 Vertex AI。改动极小：

kotlin

 体验AI代码助手

 代码解读

复制代码

```kotlin
// 之前：Google AI Studio
val model = GenerativeModel(
    modelName = "gemini-2.0-flash",
    apiKey = "YOUR_API_KEY"
)

// 之后：Vertex AI（其余代码不变）
val vertexAI = Firebase.vertexAI
val model = vertexAI.generativeModel("gemini-2.0-flash")
```

Vertex AI 走 Firebase，需要先配置 Firebase 项目，但对话、流式、多模态的 API 完全一致，迁移成本很低。

![gemini\_android\_migration.png](images/a51-004.webp)

#### 编者原图转写与补译（图 4，AI 辅助）

此图说明 Gemini API 从原型验证、小规模上线到规模化生产的推荐接入路径，并强调各阶段调用方式相同，迁移时仅需改变初始化代码，业务逻辑无需改动。

# Gemini API 接入路径
从原型验证到生产上线的推荐流程

## 阶段一：原型验证
- Google AI Studio（Google AI 工作室）
- API Key 接入（API 密钥接入）
- 本地开发测试

↓ 进入阶段二

## 阶段二：小规模上线
- 后端代理 API Key（后端代理 API 密钥）
- 加限流 & 重试
- 监控错误率

↓ 进入阶段三

## 阶段三：规模化生产
- 迁移至 Vertex AI（Google Cloud 的人工智能平台）
- Firebase 集成（集成 Firebase 应用开发平台）
- SLA 保障（服务等级协议保障）

## 底部说明
三个阶段 API 调用方式完全相同，迁移只需改初始化代码，业务逻辑零改动

水印：掘金技术社区 @ 黄林晴


## 一个完整的最小可用架构

scss

 体验AI代码助手

 代码解读

复制代码

```text
UI Layer (Compose)
    ↓
ViewModel (管理状态、调用 UseCase)
    ↓
GeminiRepository (封装 SDK 调用)
    ↓
GenerativeModel (Google AI SDK)
```

把 `GenerativeModel` 注入到 Repository，Repository 注入到 ViewModel，UI 只感知状态变化。这样后续换模型、加重试、加缓存都不影响 UI 层。

* * *

2025 年了，用户对 App 有 AI 能力的期待越来越高。

接入成本其实没你想的那么高——API Key + 一个依赖 + 十行代码，原型就跑起来了。

剩下的，就是想清楚你的场景：写作助手、代码补全、图片分析、智能客服……把 AI 接进来，能解决用户什么实际问题？

**你的 App 最想加哪个 AI 功能？评论区聊聊。**

#Android开发 #GeminiAPI #AI #移动开发 #Kotlin