# 快速、可信的端侧校准决策：全新的 ML Kit Decisions API

David Chou · 2026-12-08 · [Android Developers Blog](https://developer.android.com/blog/posts/fast-calibrated-on-device-decisions-ml-kit-decisions-api)

![文章头图](images/hero.webp)

当应用只需要一个布尔值、一个类别或一个 1 到 5 的评分时，它不该等语言模型写出一句话。

今天，我们推出 [**ML Kit Decisions API**](https://developers.google.com/ml-kit/genai/decision/android)（Alpha）。它建立在 **Gemini Nano 4**（基于 **Gemma 4**）和 [**Android AICore**](https://developer.android.com/ai/gemini-nano) 之上：

1. 一次前向即可对文本和图像打分，无需解码
2. 在大多数搭载 Gemini Nano 4 的设备上，耗时不到几百毫秒
3. 不需要把模型权重打包进你的应用

下面是今天就能试的三种模式：

* **给云端开销设闸门：** 在付出延迟和 token 账单之前，先判断一条消息是否真的需要云端 LLM 或重生成调用。
* **校验实时相机画面：** 在端侧评估收据是否清晰可读、证件取景是否合规，或检查照片。
* **路由本地意图：** 离线选出正确的应用内页面、工具或类别，只在置信度低时才升级到云端。

### 三种带类型的判定原语，附带校准概率

Decisions API 把[云端 Decisions API](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) 里的三种判定原语带进了地道的 Kotlin DSL。每个结果都会给出每个候选的**校准概率（0.0 到 1.0）**，以及一个**决断度（decisiveness）** `confidence` 分数（**0.0** 表示各答案势均力敌，**1.0** 表示全部概率都落在一个答案上）：

* 是/否：这条消息今天需要回复吗？
* 选一个：这笔支出属于哪个类别？
* 打个分：这张照片的可读性如何？

你可以调整与提问一起使用的阈值，来调节精确率和召回率，例如（把 threshold 设为 0.85，就要求概率达到 85% 才返回 true）。用 ScoreResult.score 给队列排序，检查 confidence，把含糊的输入升级给用户或云端 Gemini API，这些可以一次做完。

### 在 Kotlin 里怎么用

只需要做一次检查时，先用一个单问题调用：

```kotlin
// build.gradle.kts (minSdk 26+)
// implementation("com.google.mlkit:genai-decision:1.0.0-alpha1")

val decisionMaker = DecisionMaking.getClient()
val urgent = decisionMaker.decide(
    state = messageText,
    question = BooleanQuestion(
        id = "is_urgent",
        question = "Does this message need a reply today?",
        threshold = 0.85f,
    ),
)
if (urgent.value) showPriorityBadge()
```

需要多模态输入或要同时问多个问题时，把它们打包进 `decisionRequest`。Decisions API 只需要看一次照片，就能同时回答这三个问题。

```kotlin
// See DecisionActivity.kt in the quickstart sample for full imports.

// Reuse this client across calls and release it in onDestroy() / onCleared() with decisionMaker.close().
val decisionMaker: DecisionMaker = DecisionMaking.getClient()

suspend fun verifyCapturedReceipt(receiptBitmap: Bitmap, userNote: String) {
    try {
        when (decisionMaker.checkStatus()) {
            FeatureStatus.UNAVAILABLE -> return fallbackToCloud(receiptBitmap, userNote)
            FeatureStatus.DOWNLOADABLE, FeatureStatus.DOWNLOADING ->
                decisionMaker.download().collect()
            FeatureStatus.AVAILABLE -> Unit
        }
        // Optional: call once during camera or screen setup to preload the model before the first decide().
        decisionMaker.warmup()

        val parts = buildList {
            add(ImagePart(receiptBitmap))
            if (userNote.isNotEmpty()) add(TextPart(userNote))
        }
        val request = decisionRequest(Content(parts)) {
            booleanQuestion(
                id = "is_valid_receipt",
                question = "Does this image show a readable purchase receipt?",
                trueDescription = "Merchant, date, or line items from a receipt are visible",
                falseDescription = "Blurry photo, blank frame, or not a receipt",
                threshold = 0.8f,
            )
            scoreQuestion(
                id = "capture_clarity",
                question = "How legible is the text on this receipt?",
            ) {
                level("Unreadable: blurred, cut off, or too dark to parse")
                level("Partial: some amounts visible, key fields unclear")
                level("Crisp: merchant, date, and total are sharp")
            }
            choiceQuestion(
                id = "expense_category",
                question = "Which expense category best matches this receipt?",
            ) {
                option("meals", "Restaurants, coffee shops, or groceries")
                option("travel", "Flights, transit, hotels, or mileage")
                option("supplies", "Office gear, hardware, or software")
                option("other", "None of the above or unclear")
            }
        }

        val response = decisionMaker.decide(request)
        val isReceipt = response.booleanResult("is_valid_receipt")?.value == true
        val clarity = response.scoreResult("capture_clarity")
        val category = response.choiceResult("expense_category")

        if (!isReceipt || (clarity != null && clarity.confidence >= 0.4f && clarity.score < 1.2f)) {
            promptRetakePhoto()
        } else if (category != null && category.confidence >= 0.5f && category.selectedLabel != "other") {
            prefillExpense(category.selectedLabel)
        } else {
            escalateToCloudGemini(receiptBitmap, userNote)
        }
    } catch (e: GenAiException) {
        fallbackToCloud(receiptBitmap, userNote)
    }
}
```

### 在 Google AI Edge Gallery 里看实际效果

想看单次前向打分在真机上的表现，可以在 Android 上试试 [Google AI Edge Gallery](https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery) 里新增的 **Decision Lab** 体验。下面的两个演示都在本地运行，用的是 ML Kit Decisions API，由 Android AICore 上的 Gemini Nano 驱动。

#### **Photo Check：实时相机合规检查与自动拍摄**

判断用户照片是否满足严格的视觉要求（如护照头像、工牌照或报销收据），通常要么训练专用分类器，要么把个人照片上传到服务器。**Photo Check** 复用上面那个多问题相机模式，在本地一次前向里评估整张检查清单。

**在 Photo Check 中评估多条人像合规规则，并自动抓取实时帧。**

[Video 5](https://developer.android.com/static/blog/assets/videos/photo_check_demo_v2_39836b2517/photo_check_demo_v2_39836b2517.mp4) · 本地副本：[media/photo_check_demo_v2.mp4](media/photo_check_demo_v2.mp4)

 检查多条人像规则的合规情况并自动抓取实时帧。

* **一次前向的清单加自动拍摄：** 在实时相机帧上为六条人像规则打分（头部取景、睁眼、正面姿态、不戴眼镜、面部无遮挡和距离），全部要求通过后触发自动拍摄，个人照片始终留在设备上。
* **自定义自然语言规则与实时稳定性保护：** 用自然语言添加你自己的是/否、选择或 1 到 5 分检查，再配上轻量的模糊与运动保护，避免相机抖动导致过早拍摄。

#### **AI Dino Run：实时交互控制**

交互式游戏和实时 UI 控制回路的时间预算紧到毫秒级，逐 token 生成的反应太慢。在 **AI Dino Run** 里，Decisions API 异步评估文本游戏状态或实时视觉帧，在一次前向中为四个动作（**Jump**、**Duck**、**Sprint** 和 **Wait**）打分，不阻塞 UI 线程。

**在 AI Dino Run 中为实时的 Jump、Duck、Sprint 和 Wait 决策打分。**

[Video 6](https://developer.android.com/static/blog/assets/videos/ai_dino_run_demo_v2_c39e0e5477/ai_dino_run_demo_v2_c39e0e5477.mp4) · 本地副本：[media/ai_dino_run_demo_v2.mp4](media/ai_dino_run_demo_v2.mp4)

 评估 AI Dino Run 中实时的 jump、duck、sprint 和 wait 决策。

* **交互式沙盒与对战竞速：** 在跑道上放置仙人掌、成簇障碍或低飞的无人机来测试模型的反应，或切到 **You vs AI** 模式与它实时竞速。
* **文本、视觉与实时 schema 检查：** 在文本状态和 768 x 192 的视觉帧之间切换，实时观察校准后的动作概率变化，点 **JSON** 查看结构化请求与概率明细。

### 为交互级延迟与电量预算而设计

解码是在手机上跑模型最慢、最耗电的部分。Decisions API 直接跳过它。在运行 Gemini Nano 4（基于 Gemma 4）的参考设备上，已预热的单问题文本决策在**大多数设备上于几百毫秒内**完成；与解码等效文本回复相比，带来 **3.8 到 5.5 倍的速度提升**和 **50% 的能耗降低**。

在实际使用中，这让 Decisions API 成为一个快速的本地路由器和过滤器。把它用在有界的 yes/no 闸门、路由和校准打分上；开放式生成或抽取留给 [Prompt API](https://developers.google.com/ml-kit/genai/prompt/android/get-started)，多轮工具循环留给 [Agentic Workflows](https://developers.google.com/ml-kit/genai/agent/android/get-started)。当置信度低，或任务需要视频、PDF 时，应用可以升级到云端 [Gemini Decisions API](https://aistudio.google.com/docs/decisions-api)。

### 运行时限制与回退

* **目前只支持前台**：Decisions API 只在应用处于前台时运行。
* **处理可用性：** 首个 alpha 版本先覆盖所有支持 Gemini Nano 4 的设备上的文本和图像输入。请查[设备支持](https://developers.google.com/ml-kit/genai#device-support)；在不支持的设备上回退到规则或云端 Gemini Decisions API。
* **捕获异常**：要处理并优雅恢复 `NOT_AVAILABLE`、`BUSY`、`REQUEST_TOO_LARGE` 和 `NOT_SUPPORTED` 这几种错误。
* **预先缩放相机帧**：SDK 会自动缩小图像，使短边不超过 768 px。

### 现在开始，搭出你的第一道闸门

1. **在 Android 上试 Decision Lab：** 在支持 Gemini Nano 4 的设备上安装 [Google AI Edge Gallery](https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery)，打开 **Decision Lab**，选择 **Gemma 4 E2B (Gemini Nano via AICore)**，零代码试玩 _Photo Check_ 和 _AI Dino Run_。想深入了解 Decision Lab 是怎么做的，可以读 [AI Edge 博客文章](https://developers.googleblog.com/on-device-structured-decisions-in-google-ai-edge-gallery/)。
2. **发布一个检查项：** 按 [ML Kit Decisions API 指南](https://developers.google.com/ml-kit/genai/decision/android) 操作，并在 [ML Kit GenAI 快速上手仓库](https://github.com/googlesamples/mlkit/tree/master/android/genai) 里运行 DecisionActivity.kt。
3. **测试时去掉配额限制：** 在测试环境里，可以按 [AICore 开发者预览指南](https://developers.google.com/ml-kit/genai/aicore-dev-preview) 关闭配额，加快本地迭代。
4. **分享你的作品：** 做了自定义相机规则或本地小游戏？发一段短视频，加上 **#AndroidDev** 并 @**AndroidDev**，我们会挑一些展示。
