# Jetpack Compose 2026 年 4 月发布版有哪些新内容

_作者：Meghan Mehta，Android 开发者关系工程师_

![图 1](articles/a18/images/a18-001.png)

今天，Jetpack Compose 2026 年 4 月发布版进入稳定版。这次发布包含 Compose 核心模块的 1.11 版本（见[完整 BOM 映射](https://developer.android.com/jetpack/androidx/releases/compose-bom#bom-mapping)）、共享元素调试工具、触控板事件等。我们还有几个实验性 API，很希望你能试用并给出反馈。

要使用今天的发布版，请把你的 [Compose BOM](https://developer.android.com/develop/ui/compose/bom) 版本升级到：

```
implementation(platform("androidx.compose:compose-bom:2026.04.01"))
```

### Compose 1.11.0 的变化

## 测试中的协程执行

我们正在对 Compose 处理测试时机的方式做一次重大更新。按照 Compose 1.10 中宣布的试用期安排，v2 测试 API 现在成为默认，v1 API 已被弃用。关键变化在于默认测试调度器的切换。v1 API 依赖 `UnconfinedTestDispatcher`，它会立即执行协程；而 v2 API 使用 `StandardTestDispatcher`。这意味着在你的测试里启动一个协程时，它现在会进入队列，直到虚拟时钟推进之后才会执行。

这更贴近生产环境的条件，能有效暴露竞态条件，让你的测试套件明显更健壮、更少抖动。

为了让你的测试与标准协程行为保持一致、避免将来的兼容性问题，我们强烈建议迁移你的测试套件。请查阅我们完整的[迁移指南](https://developer.android.com/develop/ui/compose/testing/migrate-v2)，其中有 API 映射和常见修复方法。

## 共享元素改进与动画工具

![图 2](articles/a18/images/a18-002.gif)

我们还为共享元素和 `Modifier.animatedBounds` 添加了一些好用的可视化调试工具。你现在可以清楚地看到底下发生了什么——比如目标边界、动画轨迹，以及找到了多少个匹配项——这让你更容易发现某个过渡为什么不按预期运作。要使用新工具，只需用 `LookaheadAnimationVisualDebugging` 组合项把你的 `SharedTransitionLayout` 包起来。

```
LookaheadAnimationVisualDebugging(
    overlayColor = Color(0x4AE91E63),
    isEnabled = true,
    multipleMatchesColor = Color.Green,
    isShowKeylabelEnabled = false,
    unmatchedElementColor = Color.Red,
) {
    SharedTransitionLayout {
        CompositionLocalProvider(
            LocalSharedTransitionScope provides this,
        ) {
            // your content
        }
    }
}
```

## 触控板事件

我们重做了 Compose 对触控板的支持，包括笔记本内置触控板、平板可外接的触控板，以及外接/虚拟触控板。基础触控板事件现在一般会被视为 `PointerType.Mouse` 事件，让鼠标和触控板的行为保持一致，更符合用户预期。此前，这些触控板事件被解释成 `PointerType.Touch` 的假触屏手指，导致了令人困惑的体验。例如，用触控板点击并拖动会触发滚动而不是选择。在最新版本的 Compose 里改变这些事件的指针类型之后，用触控板点击并拖动将不再滚动。

我们还添加了对平台自 API 34 起识别的更复杂触控板手势的支持，包括[双指滑动](https://developer.android.com/reference/android/view/MotionEvent#CLASSIFICATION_TWO_FINGER_SWIPE)和[捏合](https://developer.android.com/reference/android/view/MotionEvent#CLASSIFICATION_PINCH)。`Modifier.scrollable` 和 `Modifier.transformable` 等组件会自动识别这些手势，从而在触控板上有更好的表现。

这些改动改善了内置组件在触控板上的行为：去掉了多余的触摸 slop，拖放的起始手势更直观，文本框支持双击和三击选择，文本框里还有桌面风格的上文菜单。

为了测试触控板行为，现在有了带 `performTrackpadInput` 的新测试 API，可以验证你的应用在触控板下使用时的行为。如果你有自定义的手势检测器，请跨输入类型验证行为——包括触屏、鼠标、触控板和触控笔——并确保支持鼠标滚轮和触控板手势。

| 之前 | 之后 |
| --- | --- |
| ![图 3：之前](articles/a18/images/a18-003.gif) | ![图 4：之后](articles/a18/images/a18-004.gif) |

## 组合宿主默认值（Compose runtime）

我们引入了 `HostDefaultProvider`、`LocalHostDefaultProvider`、`HostDefaultKey` 和 `ViewTreeHostDefaultKey`，让宿主级服务可以直接通过 compose-runtime 提供。这就不需要库为了做查询而依赖 compose-ui，从而更好地支持 Kotlin Multiplatform。要把这些值链接到组合树，库作者可以用 `compositionLocalWithHostDefaultOf` 创建一个从宿主解析默认值的 `CompositionLocal`。

## 预览包装器

Android Studio 自定义预览是一项新功能，让你能精确地定义 Compose 预览内容的显示方式。

通过实现 `PreviewWrapperProvider` 接口并应用新的 `@PreviewWrapper` 注解，你可以轻松注入自定义逻辑，比如应用某个特定的 Theme。该注解可以应用在同时标注了 `@Composable` 与 `@Preview` 或 `@MultiPreview` 的函数上，提供一个通用、易用、跨预览功能都有效的方案，并显著减少重复代码。

```
class ThemeWrapper: PreviewWrapperProvider {
    @Composable
    override fun Wrap(content: @Composable (() -> Unit)) {
        JetsnackTheme {
            content()
        }
    }
}

@PreviewWrapper(ThemeWrapper::class)
@Preview
@Composable
private fun ButtonPreview() {
    // JetsnackTheme in effect
    Button(onClick = {}) {
        Text(text = "Demo")
    }
}
```

### 弃用与移除

- 正如 [Compose 1.10 博客文章](https://android-developers.googleblog.com/2025/12/whats-new-in-jetpack-compose-december.html)中所宣布的，我们正在弃用 `Modifier.onFirstVisible()`。它的名字经常引起误解，尤其是在 lazy 布局里，它会在滚动过程中多次触发。我们建议迁移到 `Modifier.onVisibilityChanged()`，它允许你针对自己的具体用例，更精确地手动跟踪可见性状态。
- `ComposeFoundationFlags.isTextFieldDpadNavigationEnabled` 标志已被移除，因为 `TextField` 的方向键（D-pad）导航现在默认始终启用。新行为确保来自游戏手柄或电视遥控器的方向键事件先让光标朝指定方向移动。只有当光标到达文本末尾时，焦点才会移到另一个元素。

### 即将到来的 API

在即将到来的 Compose 1.12.0 发布版中，`compileSdk` 将升级到 `compileSdk 37`，依赖 Compose 的 AGP 9 以及所有应用和库都会继承这一要求。我们建议保持使用最新的发布版本，因为 Compose 的目标是及时采用新的 `compileSdk`，以便用上最新的 Android 特性。请务必查看[这里的文档](https://developer.android.com/build/releases/gradle-plugin#api-level-support)，了解哪个版本的 AGP 支持哪些 API 级别。

在 Compose 1.11.0 中，以下 API 作为 `@Experimental` 引入，我们期待你在应用中探索它们时给出反馈。请注意，`@Experimental` API 是为早期评估和反馈而提供的，在未来的发布版中可能发生重大变化或被移除。

## Styles（实验性）

我们正在引入一个新的实验性基础 API，用于[样式](https://developer.android.com/develop/ui/compose/styles)。Style API 是自定义组件视觉元素的一种新范式——这件事传统上是通过 modifier 完成的。它旨在通过暴露一组标准的可设置样式属性，配合简单的基于状态的样式和动画过渡，解锁更深入、更容易的定制。借助这个新 API，我们已经看到了有前景的[性能收益](https://developer.android.com/develop/ui/compose/styles/performance)。我们计划在 Style API 稳定后，在 Material 组件中采用 Styles。

一个覆盖按下状态样式背景的基础示例：

```
@Composable
fun LoginButton(modifier: Modifier = Modifier) {
    Button(
        onClick = {
            // Login logic
        },
        modifier = modifier,
        style = {
            background(
                Brush.linearGradient(
                    listOf(lightPurple, lightBlue)
                )
            )
            width(75.dp)
            height(50.dp)
            textAlign(TextAlign.Center)
            externalPadding(16.dp)

            pressed {
                background(
                    Brush.linearGradient(
                        listOf(Color.Magenta, Color.Red)
                    )
                )
            }
        }
    ){
        Text(
            text = "Login",
        )
    }
}
```

![图 5](articles/a18/images/a18-005.gif)

## MediaQuery（实验性）

新的 `mediaQuery` API 提供了一种声明式、高性能的方式，让你的 UI 适应它所处的环境。它把复杂的信息获取抽象成 `UiMediaScope` 内的简单条件，确保只在需要时才发生重组。

它支持广泛的环境信号——从键盘类型、指针精度之类的设备能力，到窗口尺寸、姿态之类的上下文状态——让你能构建深度响应式的体验。性能方面有 `derivedMediaQuery` 来处理高频更新，而覆盖作用域的能力则让测试和预览可以跨硬件配置无缝进行。

以前，要获取某些设备属性——比如设备是否处于[桌面模式](https://developer.android.com/develop/ui/compose/layouts/adaptive/foldables/make-your-app-fold-aware#features_of_foldable_displays)——你需要写大量样板代码：

```
@Composable
fun isTabletopPosture(
    context: Context = LocalContext.current
): Boolean {
    val windowLayoutInfo by
        WindowInfoTracker
            .getOrCreate(context)
            .windowLayoutInfo(context)
            .collectAsStateWithLifecycle(null)

    return windowLayoutInfo.displayFeatures.any { displayFeature ->
        displayFeature is FoldingFeature &&
            displayFeature.state == FoldingFeature.State.HALF_OPENED &&
            displayFeature.orientation == FoldingFeature.Orientation.HORIZONTAL
    }
}

@Composable
fun VideoPlayer() {
    if(isTabletopPosture()) {
        TabletopLayout()
    } else {
        FlatLayout()
    }
}
```

现在，有了 `UIMediaQuery`，你可以添加 `mediaQuery` 语法来查询设备属性，比如设备是否处于桌面模式：

```
@OptIn(ExperimentalMediaQueryApi::class)
@Composable
fun VideoPlayer() {
    if (mediaQuery { windowPosture == UiMediaScope.Posture.Tabletop }) {
        TabletopLayout()
    } else {
        FlatLayout()
    }
}
```

请查阅[文档](https://developer.android.com/develop/ui/compose/layouts/adaptive/mediaquery)，并在[这里](https://issuetracker.google.com/issues?q=componentid:1876021)提交任何 bug。

## Grid（实验性）

`Grid` 是一个强大的新 API，用于在 Jetpack Compose 中构建复杂的二维布局。`Row` 和 `Column` 适合线性设计，而 `Grid` 给你屏幕级架构和精细组件所需的结构控制，又没有可滚动列表的开销。

`Grid` 让你用轨道（track）、间距（gap）和单元格（cell）来定义布局，提供熟悉的尺寸选项，如 `Dp`、百分比、固有内容尺寸，以及灵活的「Fr」单位。

```
@OptIn(ExperimentalGridApi::class)
@Composable
fun GridExample() {
    Grid(
        config = {
            repeat(4) { column(0.25f) }
            repeat(2) { row(0.5f) }
            gap(16.dp)
        }
    ) {
        Card1(modifier = Modifier.gridItem(rowSpan = 2)
        Card2(modifier = Modifier.gridItem(colmnSpan = 3)
        Card3(modifier = Modifier.gridItem(columnSpan = 2)
        Card4()
    }
}
```

你可以让项目自动放置，也可以显式地让它们跨多行多列，以获得精确控制。最棒的是，它的适应性很强——你可以动态地重新配置网格轨道和跨度，以响应桌面模式或屏幕方向变化等设备状态，确保你的 UI 在各种形态因子上都好看。

![图 6](articles/a18/images/a18-006.gif)

请查阅[文档](https://developer.android.com/develop/ui/compose/layouts/adaptive/grid)，并在[这里](https://issuetracker.google.com/issues/new?component=1876021&template=1424126)提交任何 bug。

## FlexBox（实验性）

[FlexBox](https://developer.android.com/reference/kotlin/androidx/compose/foundation/layout/package-summary#FlexBox(androidx.compose.ui.Modifier,androidx.compose.foundation.layout.FlexBoxConfig,kotlin.Function1)) 是一个为高性能、自适应 UI 设计的布局容器。它根据容器的可用尺寸管理项目的大小和空间分配。它处理换行（`wrap`）和多轴对齐（`justifyContent`、`alignItems`、`alignContent`）等复杂任务。它允许项目伸展（`grow`）或收缩（`shrink`）以填满容器。

```
@OptIn(ExperimentalFlexBoxApi::class)
fun FlexBoxWrapping(){
    FlexBox(
        config = {
            wrap(FlexWrap.Wrap)
            gap(8.dp)
        }
    ) {
        RedRoundedBox()
        BlueRoundedBox()
        GreenRoundedBox(modifier = Modifier.width(350.dp).flex { grow(1.0f) })
        OrangeRoundedBox(modifier = Modifier.width(200.dp).flex { grow(0.7f) })
        PinkRoundedBox(modifier = Modifier.width(200.dp).flex { grow(0.3f) })
    }
}
```

![图 7](articles/a18/images/a18-007.gif)

请查阅[文档](https://developer.android.com/develop/ui/compose/layouts/adaptive/flexbox)，并在[这里](https://b.corp.google.com/issues/new?component=1876021&title=%5BFlexBox%5D&pli=1&template=0)提交任何 bug。

## 新的 SlotTable 实现（实验性）

我们引入了一种新的 `SlotTable` 实现，本次发布中默认关闭。`SlotTable` 是 Compose runtime 用来跟踪组合层次结构状态、跟踪失效/重组、存储 remembered 值，并在运行时跟踪组合全部元数据的内部数据结构。这个新实现旨在提升性能，主要针对随机编辑。

要试用新的 `SlotTable`，请启用 `ComposeRuntimeFlags.isLinkBufferComposerEnabled`。

### 现在就开始编码吧！

Jetpack Compose 里有这么多令人兴奋的新 API，还有更多在路上，现在从未是[迁移到 Jetpack Compose](https://developer.android.com/develop/ui/compose/migrate/migrate-xml-views-to-jetpack-compose)的更好时机。一如既往，我们重视你的反馈和功能请求（尤其是那些仍在打磨中的 `@Experimental` 特性）——请在[这里](https://issuetracker.google.com/issues/new?component=612128)提交。祝 composing 愉快！
