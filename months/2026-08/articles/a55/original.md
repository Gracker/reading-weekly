# Google 藏大招！AndroidX 悄悄上线 Remote Compose：服务端直接下发原生 UI，再也不用发版了

*黄林晴 · 2026-03-31 · 掘金*

> 本文同步自微信公众号 "Android技术圈"

> Google 新出了个 `androidx.compose.remote`，服务端直接下发原生 UI 到客户端渲染。等等，这不就是热修复吗？——还真不是。

![cover.png：Remote Compose 题图](articles/a55/images/a55-001.webp)

## 先说结论：它不是热修复

看到"服务端下发 UI、客户端直接渲染"，很多人的第一反应一定是：这不就是热修复/热更新那套吗？

**不是。** 区别在于：

-   **热修复**修的是**代码逻辑** —— 替换 dex、修补方法、绕过类加载。本质上是在运行时偷偷换代码。
-   **Remote Compose** 下发的是**绘制操作** —— 它不修改你的代码，不替换你的类，不碰你的 ClassLoader。它只是告诉客户端"在这里画个矩形、在那里写行字"。

打个比方：热修复像是给已经造好的房子偷偷换砖换梁（危险且平台禁止），Remote Compose 像是把建筑图纸从云端传给工地现场施工（完全合规）。

更关键的是：**热修复在 Google Play 政策下是灰色地带**，而 Remote Compose 是 Google 自己出的 AndroidX 官方库。合规性天差地别。

好，搞清楚了这个核心区别，我们来看看它到底是什么。

## 发生了什么？

Disney+ Android 开发者 Jorge Castillo 最近在推特上分享了一个重磅消息：

> "AndroidX quietly dropped Remote Compose. It's the next level of server driven UI. It sends actual native UI drawing operations from server to client. You update or even ship new UI from server and render it natively on Android. Powerful."

是的，Google 在 AndroidX 中悄悄上线了一个叫 **Remote Compose** 的库。目前最新版本为 `1.0.0-alpha06`（2026年3月11日发布），虽然还是 alpha 阶段，但它的设计理念足以让整个 Android 社区兴奋。

## 什么是 Remote Compose？

一句话概括：**在服务端用 Compose 写 UI，序列化成二进制文档，传给客户端原生渲染。**

传统的服务端驱动 UI（SDUI）方案通常是这样的：

```
服务端返回 JSON → 客户端解析 JSON → 映射到预定义组件 → 渲染
```

这意味着客户端必须预先内置所有可能的组件类型。你想加个新组件？对不起，先发个版。

Remote Compose 的思路完全不同：

```
服务端写 Compose 代码 → 捕获绘制操作 → 序列化为二进制 → 客户端播放渲染
```

注意关键区别 —— 它发送的不是"用哪个组件"的描述，而是**实际的绘制操作**。客户端不需要知道"按钮"是什么，它只需要执行绘制指令。

## 架构设计：Creation + Playback

Remote Compose 的架构分为两个清晰的阶段：

### 1. Creation（创建端 / 服务端）

创建端运行在普通 JVM 上，不需要 Android SDK。你用标准的 `@Composable` 函数编写 UI，框架会捕获所有内容 —— 布局层级、修饰符、文本样式、图片、动画、甚至触摸处理器 —— 序列化成一个紧凑的二进制文档。

```kotlin
// 服务端代码 — 运行在普通 JVM 上
fun buildHomeScreen(): ByteArray {
    val writer = RemoteComposeWriter()

    writer.column(
        modifier = RecordingModifier()
            .fillMaxWidth()
            .padding(16.dp)
    ) {
        text(
            text = "Welcome to Remote Compose",
            style = RemoteTextStyle(
                fontSize = 24.sp,
                fontWeight = FontWeight.Bold
            )
        )
        spacer(height = 8.dp)
        text(
            text = "This UI was built on the server",
            style = RemoteTextStyle(fontSize = 16.sp)
        )
        button(
            text = "Click Me",
            onClick = RemoteAction("navigate", "/detail")
        )
    }

    // 整个 UI 序列化为 ByteArray
    return writer.encodeToByteArray()
}
```

也可以用更高级的 Compose 式 API：

```kotlin
// 使用 remote-creation-compose 库
@Composable
fun RemoteHomeScreen() {
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .padding(16.dp)
    ) {
        RemoteText(
            "Today's Deals",
            style = RemoteTextStyle(fontSize = 20.sp)
        )
        RemoteSpacer(height = 12.dp)
        FlowLayout {
            // 动态商品卡片
            items.forEach { item ->
                ProductCard(item)
            }
        }
    }
}
```

### 2. Playback（播放端 / 客户端）

客户端代码极其简洁。下载字节，交给 Player，完事：

```kotlin
// Android 客户端代码
@Composable
fun HomeScreen(viewModel: HomeViewModel = viewModel()) {
    val uiDocument by viewModel.uiDocument.collectAsState()

    RemoteComposePlayer(
        modifier = Modifier.fillMaxSize(),
        content = uiDocument,
        onAction = { action ->
            when (action.type) {
                "navigate" -> navController.navigate(action.payload)
                "analytics" -> tracker.log(action.payload)
            }
        }
    )
}
```

客户端完全不知道什么是"促销横幅"或"商品卡片"。它只是渲染服务端描述的内容。明天加个新板块？零客户端代码修改。

## 它支持什么？

Remote Compose 定义了 **93+ 种操作**，涵盖：

| 类别       | 能力                                                        |
|------------|-------------------------------------------------------------|
| **绘制**   | 矩形、圆角矩形、圆形、文本、位图、动画路径                  |
| **布局**   | Column、Row、FlowLayout、修饰符（背景、边框、内边距、点击） |
| **状态**   | RemoteState、RemoteBoolean、RemoteString、RemoteFloat       |
| **交互**   | 触摸区域、点击区域、粒子系统                                |
| **动画**   | 路径变形、着色器、基于时间的动画                            |
| **样式**   | RemoteTextStyle（可复用）、RemoteColor、RemoteShape         |
| **Canvas** | 完整的 Canvas 绘制操作支持                                  |

这不是一个简单的"文本+图片"渲染器。它是一个几乎完整的 UI 运行时。

## 和传统 SDUI 有什么区别？

| 对比维度       | 传统 SDUI                 | Remote Compose         |
|----------------|---------------------------|------------------------|
| **传输内容**   | JSON/组件描述             | 原生绘制操作（二进制） |
| **组件注册**   | 客户端需预注册所有组件    | 客户端零组件知识       |
| **新增组件**   | 需要客户端发版            | 服务端直接下发         |
| **UI 表达力**  | 受限于预定义模板          | 等同于原生 Compose     |
| **自定义绘制** | 几乎不支持                | 完整 Canvas 支持       |
| **动画**       | 有限支持                  | 路径变形、着色器、粒子 |
| **包体积影响** | 需内置所有组件代码        | 只需播放器核心库       |
| **版本同步**   | 服务端/客户端必须严格对齐 | 操作级兼容             |

最根本的区别在于：传统 SDUI 描述的是"渲染什么组件"，Remote Compose 描述的是"怎么画"。

![architecture.png：Creation 与 Playback 架构示意](articles/a55/images/a55-002.webp)

## 实际应用场景

### 1. 快速 A/B 测试

不同用户组看到完全不同的 UI —— 不是换个文案或颜色，而是完全不同的布局和交互，即时生效。

### 2. 实时内容更新

电商大促页面、新闻热点页面、运营活动页面 —— 所有需要快速变化的界面，都可以由服务端实时控制。

### 3. Android 16 Widgets

Remote Compose 可以为 Android 16 的 Widget 提供支持。通过向 `RemoteView` 传递 Remote Compose 二进制文档，你可以用 Compose 来编写 Widget。

### 4. 跨设备一致性

同一份文档可以在手机、平板、折叠屏、Wear OS 上渲染，框架自动处理不同屏幕尺寸和密度。

## Gradle 依赖配置

```kotlin
dependencies {
    // 核心库
    implementation("androidx.compose.remote:remote-core:1.0.0-alpha06")

    // 创建端（服务端）
    implementation("androidx.compose.remote:remote-creation-core:1.0.0-alpha06")
    implementation("androidx.compose.remote:remote-creation-jvm:1.0.0-alpha06")
    // 如果用 Compose 式 API
    implementation("androidx.compose.remote:remote-creation-compose:1.0.0-alpha06")

    // 播放端（客户端）
    implementation("androidx.compose.remote:remote-player-core:1.0.0-alpha06")
    implementation("androidx.compose.remote:remote-player-view:1.0.0-alpha06")

    // 工具支持（Preview 等）
    implementation("androidx.compose.remote:remote-tooling-preview:1.0.0-alpha06")
}
```

## 需要注意的事项

### 安全性

服务端控制着屏幕上渲染的内容。如果后端被入侵，攻击者可以推送恶意 UI。务必在服务端验证 payload，在客户端对 action 做白名单过滤。

### 版本兼容

如果服务端发送了旧版客户端无法识别的操作，需要制定降级策略 —— 跳过未知节点、显示占位符、或引导用户升级。

### 无障碍

服务端驱动的 UI 如果不注意，容易破坏屏幕阅读器的语义。确保文档中包含无障碍标签。

### 目前的局限

-   还是 alpha 阶段，API 随时可能变化
-   `creation-compose` 目前仅支持 Android，JVM 端需用低级 API
-   iOS 支持计划在 2026 年下半年
-   生态工具链还在完善中

## 推荐架构模式

Google 推荐的最佳实践是**混合架构**：

```css
┌─────────────────────────────────────────┐
│              你的 App                     │
├──────────────────┬──────────────────────┤
│   核心页面        │   动态内容区域         │
│   (本地 Compose)  │   (Remote Compose)    │
│                  │                      │
│   登录页面        │   首页推荐流          │
│   设置页面        │   运营活动页          │
│   个人中心        │   A/B 测试区域        │
└──────────────────┴──────────────────────┘
```

关键路径和稳定页面用本地 Compose 代码，动态变化频繁的区域用 Remote Compose，辅以缓存策略实现离线支持。

## 总结

Remote Compose 代表了 Android SDUI 的一次范式转移：

-   **不再是"描述渲染什么"，而是"描述怎么画"**
-   **服务端拥有完整的 Compose 表达力**
-   **客户端只需一个播放器**
-   **UI 更新从"周级发版"变为"分钟级下发"**

虽然还在 alpha 阶段，但作为 AndroidX 官方库，它的未来值得期待。如果你的业务有大量动态 UI 需求 —— 电商、内容平台、社交 App —— 现在就是开始关注和试验的最佳时机。
