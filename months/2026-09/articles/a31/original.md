# Android WebView 初始缩放：什么时候该设置 100%，什么时候不要设置

在 Android WebView 中，我们偶尔会看到这样的代码：

```kotlin
webView.setInitialScale(100)
```

使用自带 Chromium `AwContents` 的项目中，对应写法可能是：

```kotlin
webView.settings.setInitialPageScale(100.0f)
```

这段代码看起来像是在告诉 WebView“按正常大小显示，不要缩放”。实际上，`100` 并不是安全的默认值。它会强制指定初始页面缩放比例，并覆盖 WebView 原本根据网页 viewport、容器宽度和 overview mode 计算比例的过程。

### `100` 到底代表什么

Android 官方对 `WebView.setInitialScale()` 的说明是：

- `0` 表示使用默认缩放策略；
- 大于 `0` 时，WebView 使用指定百分比作为初始缩放；
- 这个 API 与网页 `<meta name="viewport">` 的缩放属性不同，**不会自动考虑屏幕 density**。

Chromium 的 Android WebView 实现也会把传入值与 DIP scale 一起换算，然后再设置渲染内核的初始页面比例。因此，`100` 不能简单理解成所有设备上的 `visualViewport.scale === 1`。

例如某台电视上检测到：

```text
innerWidth:              2364
visualViewport.width:    1921
devicePixelRatio:        0.8125
```

两个视口宽度之比为：

```text
2364 / 1921 ≈ 1.2306
1 / 0.8125 ≈ 1.2308
```

页面在壳子里整体放大约 1.23 倍，左右内容随之被裁切。浏览器显示正常，而 WebView 壳子显示更大，最终定位到壳子强制调用了 `setInitialPageScale(100.0f)`。

### 什么时候可以设置 `100`

`setInitialScale(100)` 适合少数需要**主动覆盖网页初始缩放**的场景。

#### 1. 无法修改的旧网页需要固定比例

一些旧网页没有 viewport，页面又按固定宽度开发，并且前端代码无法修改。WebView 的自动缩放结果可能不符合业务需要，此时可以由壳子指定初始比例。

即使如此，也不应凭感觉固定为 `100`。应先在目标设备上测量页面宽度、WebView 宽度和实际 scale，再选择合适数值。

#### 2. 设备型号、分辨率和系统 density 完全固定

例如封闭产线只部署同一批工位机，网页也专门按这批设备制作。经过实机验证，强制 100% 正好符合设计尺寸，而且设备的显示缩放配置不会变化，可以保留该设置。

一旦需要兼容另一批电视、机顶盒或不同 ROM，就要重新验证。固定百分比通常无法可靠跨设备复用。

#### 3. 临时排查缩放问题

调试时可以分别测试 `0`、`100` 或其他比例，确认异常来自 WebView 初始缩放、网页 viewport，还是系统 density。诊断结束后，应根据页面适配方式决定是否保留，而不是把测试值长期写死。

### 什么时候不要设置 `100`

以下情况通常应保持默认值 `0`，或者直接不调用这个 API。

#### 1. 前端已经正确声明 viewport

响应式网页一般会包含：

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

这时应让网页和 Chromium 协商布局及缩放。Android 壳子再次强制 100%，可能打破网页已经定义好的适配逻辑。

#### 2. 应用需要运行在多种电视和工位机上

不同设备可能拥有相同物理分辨率，却报告不同的 density、device pixel ratio 或可用窗口尺寸。强制 100% 在一台设备上正常，在另一台设备上就可能放大、缩小或裁切。

#### 3. 目标只是“让页面完整铺满屏幕”

`setInitialScale(100)` 不是“适应屏幕宽度”的开关。要让宽内容在首次加载时缩小到一屏宽，相关设置是：

```kotlin
webView.settings.useWideViewPort = true
webView.settings.loadWithOverviewMode = true
```

其中 `useWideViewPort` 允许 WebView 采用网页 viewport 或宽视口布局，`loadWithOverviewMode` 则在内容较宽时从适合全宽的最小比例开始显示。

#### 4. 想重置用户缩放或修复页面偏移

这个 API 只定义页面的初始比例，不是通用的“恢复缩放”功能。页面加载后发生的手势缩放、JS 缩放、CSS transform、滚动位置或电视 overscan，应分别排查。

### 推荐配置

对于可以维护的响应式看板，优先由前端声明 viewport：

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

Android 壳子保留宽视口和 overview mode，不强制初始比例：

```kotlin
webView.settings.useWideViewPort = true
webView.settings.loadWithOverviewMode = true

// 标准 Android WebView：不调用即可，下面这行等价于恢复默认策略
webView.setInitialScale(0)
```

使用 Chromium `AwSettings` 的项目可以写成：

```kotlin
webView.settings.setInitialPageScale(0.0f)
```

如果对象创建后的默认值本来就是 `0`，直接删除调用更清楚。

### 如何判断是不是壳子缩放

可以在浏览器和 WebView 中分别执行：

```javascript
console.table({
  innerWidth: window.innerWidth,
  innerHeight: window.innerHeight,
  viewportWidth: window.visualViewport?.width,
  viewportHeight: window.visualViewport?.height,
  viewportScale: window.visualViewport?.scale,
  screenWidth: window.screen.width,
  screenHeight: window.screen.height,
  devicePixelRatio: window.devicePixelRatio
})
```

重点观察：

1. 浏览器正常、WebView 中所有元素同步变大，通常说明问题位于壳子或系统显示层。
2. `innerWidth / visualViewport.width` 明显大于 1，且接近 `visualViewport.scale`，说明当前存在页面级放大。
3. 比例又与 `1 / devicePixelRatio` 接近时，应优先检查 `setInitialScale`、自定义 Chromium 的 `setInitialPageScale` 和 density 覆盖。
4. 删除强制比例后，重新启动应用并重新加载页面，避免旧页面状态影响结果。

### 选择建议

| 页面与设备情况 | 建议 |
| --- | --- |
| 响应式网页，有正确 viewport | 不设置，保持默认 `0` |
| 多型号电视或工位机 | 不设置，保持默认 `0` |
| 需要自动缩小宽页面到一屏 | 使用 wide viewport 与 overview mode |
| 无法修改的旧固定宽度网页 | 实机测量后才考虑设置明确比例 |
| 单一固定硬件、固定网页、实机验证 100% 正确 | 可以设置 `100`，同时记录设备约束 |
| 临时定位缩放来源 | 可以设置不同值做对照，排查后移除测试配置 |

可以用一句话记住：**`0` 是把决定权交还给网页和 WebView，`100` 是壳子主动覆盖自动适配。除非业务明确需要后者，并且已经在所有目标设备上验证，否则优先使用 `0`。**

### 参考资料

- [Android WebView.setInitialScale 官方文档](https://link.juejin.cn?target=https%3A%2F%2Fdeveloper.android.com%2Freference%2Fandroid%2Fwebkit%2FWebView%23setInitialScale(int) "https://developer.android.com/reference/android/webkit/WebView#setInitialScale(int)")
- [Chromium AwSettings 初始比例实现](https://link.juejin.cn?target=https%3A%2F%2Fchromium.googlesource.com%2Fchromium%2Fsrc%2F%2B%2Fmain%2Fandroid_webview%2Fbrowser%2Faw_settings.cc "https://chromium.googlesource.com/chromium/src/+/main/android_webview/browser/aw_settings.cc")
- [Android WebView 网页屏幕适配说明](https://link.juejin.cn?target=https%3A%2F%2Fdeveloper.android.com%2Fdevelop%2Fui%2Fviews%2Flayout%2Fwebapps%2Ftargeting "https://developer.android.com/develop/ui/views/layout/webapps/targeting")
