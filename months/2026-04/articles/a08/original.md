# Android全局悬浮拖拽视图

## 深入 ViewDragHelper：从源码到实现一个全局悬浮拖拽视图

![未命名.jpeg](articles/a08/images/a08-001.webp)

在 Android 开发中，创建一个能在屏幕上任意拖拽、边缘吸附、并带有流畅动画的悬浮窗，是提升用户体验和实现创新功能的常见需求。要从零开始处理复杂的触摸事件、速度追踪和动画过渡，无疑是一项艰巨的任务。幸运的是，AndroidX 库为我们提供了一个强大的"瑞士军刀"——ViewDragHelper。

本文将带领你深入 ViewDragHelper 的核心工作原理，然后亲手打造一个名为 FloatingDragView 的自定义组件。最终，我们会将这个组件加载到应用的顶层窗口 DecorView 上，实现一个可在整个 App 内自由浮动的视图，并深入探讨其背后的 Android 窗口层级机制。

### 一、深入 ViewDragHelper 的源码与核心机制

ViewDragHelper 并非一个具体的 View，而是一个用于在自定义 ViewGroup 内部实现子视图拖拽的辅助类 (Helper)。它的设计哲学是：接管宿主 ViewGroup 的触摸事件，并将复杂的拖拽逻辑抽象为一系列简单明了的回调方法。

#### 1. 初始化：建立连接

要使用它，首先要在你的自定义 ViewGroup (我们称之为宿主) 中创建它的实例：

```kotlin
// 在自定义 ViewGroup 的 init 代码块中
val dragger = ViewDragHelper.create(this, 1.0f, object : ViewDragHelper.Callback() {
    // ... 在这里实现回调方法
})
```

create() 方法接收三个关键参数：

1. **parent**: 宿主 ViewGroup，也就是 this。ViewDragHelper 将在此 ViewGroup 的坐标系内进行所有计算。

2. **sensitivity**: 触摸敏感度，通常使用 1.0f。

3. **cb**: 一个 ViewDragHelper.Callback 的匿名内部类或实例。这是 ViewDragHelper 的灵魂，我们所有的自定义行为都在这里定义。

#### 2. 事件拦截与处理：它是如何"偷走"触摸事件的？

ViewDragHelper 需要获得触摸事件的控制权。这通过在宿主 ViewGroup 中重写两个关键方法来实现：

- **onInterceptTouchEvent(ev: MotionEvent)** : 触摸事件流的第一道关卡。

```kotlin
override fun onInterceptTouchEvent(ev: MotionEvent): Boolean {
    // 将事件交给 ViewDragHelper 判断是否应该拦截
    return dragger.shouldInterceptTouchEvent(ev)
}
```

当调用 `dragger.shouldInterceptTouchEvent(ev)`时，ViewDragHelper 内部会进行一系列精密的判断。在 ACTION_DOWN 时，它会记录触摸点和目标子 View。在 ACTION_MOVE 时，它会检查手指的移动距离是否超过了 `mTouchSlop`(系统定义的最小滑动距离)。一旦超过，它便认为用户意图是"拖拽"而非"点击"，此方法将返回 true，从而 **"拦截"后续的所有触摸事件**，不再分发给子 View。

- **onTouchEvent(event: MotionEvent)** : 一旦事件被拦截，后续的 MOVE 和 UP 事件都会被传递到这里。

```kotlin
override fun onTouchEvent(event: MotionEvent): Boolean {
    // 将事件喂给 ViewDragHelper 处理
    dragger.processTouchEvent(event)
    return true // 表明我们消费了此事件
}
```

在这里，我们只需将事件喂给 `dragger.processTouchEvent(event)`。ViewDragHelper 会处理这些事件，更新被拖拽 View 的位置，并适时调用我们 Callback 中定义的方法。

#### 3. 平滑动画的秘密：Scroller 与 computeScroll

ViewDragHelper 最优雅的部分在于其内置的动画能力，比如释放后的自动吸附效果。这背后依赖于经典的 Scroller 类。

- **smoothSlideViewTo(...) & settleCapturedViewAt(...)** : 当我们想让一个 View 平滑移动到目标位置时（例如，在 onViewReleased 回调中），我们会调用这两个方法之一。它们并不会立即改变 View 的位置，而是启动内部的 Scroller 来计算从当前位置到目标位置的动画轨迹。

- **computeScroll()** : Scroller 启动后，我们需要在宿主 ViewGroup 中重写 computeScroll() 来响应动画的每一帧。

```kotlin
override fun computeScroll() {
    // continueSettling 会检查 Scroller 动画是否仍在进行
    if (dragger.continueSettling(true)) {
        // 如果动画未结束，请求下一帧重绘
        postInvalidateOnAnimation()
    }
}
```

`dragger.continueSettling(true)`会检查 Scroller 的状态。如果动画仍在进行，它会根据当前时间计算出 View 应该在的位置，更新 View 的 left 和 top，并返回 true。我们随即调用 `postInvalidateOnAnimation()`来请求下一次重绘，从而形成一个动画循环，直到 continueSettling 返回 false，动画结束。

### 二、实战：构建高度可配置的 FloatingDragView

现在，让我们利用 ViewDragHelper 来构建一个 FloatingDragView。

#### 1. 定义拖拽模式

为了让组件更具扩展性，我们首先定义一个枚举来表示不同的拖拽和吸附模式。

```c
enum class DragMode {
    /** 只能在右侧垂直拖动 */
    SIDE_VERTICAL,
    /** 可全屏拖动，但释放后自动吸附到右侧 */
    FULL_DRAG_SNAP_RIGHT,
    /** 可全屏拖动，释放后根据位置自动吸附到左侧或右侧 */
    FULL_DRAG_SNAP_BOTH
}
```

#### 2. 创建 FloatingDragView

这是一个继承自 FrameLayout 的自定义组件。

```kotlin
class FloatingDragView @JvmOverloads constructor(
    context: Context, attrs: AttributeSet? = null, defStyleAttr: Int = 0
) : FrameLayout(context, attrs, defStyleAttr) {

    // 可拖拽的目标视图
    private lateinit var dragTargetView: View
    private val dragger: ViewDragHelper
    private var dragMode: DragMode = DragMode.FULL_DRAG_SNAP_BOTH

    init {
        // 加载子视图布局，例如一个带图片的CardView
        inflate(context, R.layout.layout_floating_content, this)
        dragTargetView = getChildAt(0) // 假设第一个子视图是我们的拖拽目标

        dragger = ViewDragHelper.create(this, 1.0f, DraggerCallBack())
    }

    fun setDragMode(mode: DragMode) {
        this.dragMode = mode
    }

    override fun onInterceptTouchEvent(ev: MotionEvent): Boolean {
        return dragger.shouldInterceptTouchEvent(ev)
    }

    override fun onTouchEvent(event: MotionEvent): Boolean {
        dragger.processTouchEvent(event)
        return true
    }

    override fun computeScroll() {
        if (dragger.continueSettling(true)) {
            postInvalidateOnAnimation()
        }
    }
}
```

#### 3. 实现 DraggerCallBack

这是实现所有自定义逻辑的地方。

```kotlin
private inner class DraggerCallBack : ViewDragHelper.Callback() {

    // 1. 决定哪个View可以被拖动
    override fun tryCaptureView(child: View, pointerId: Int): Boolean {
        return child == dragTargetView
    }

    // 2. 约束拖拽边界 (Clamp Position)
    override fun clampViewPositionHorizontal(child: View, left: Int, dx: Int): Int {
        return when (dragMode) {
            DragMode.SIDE_VERTICAL -> {
                // 模式1：锁定水平位置在右侧
                width - child.width - paddingRight
            }
            DragMode.FULL_DRAG_SNAP_RIGHT, DragMode.FULL_DRAG_SNAP_BOTH -> {
                // 模式2和3：允许在屏幕内水平自由拖动
                val leftBound = paddingLeft
                val rightBound = width - child.width - paddingRight
                left.coerceIn(leftBound, rightBound)
            }
        }
    }

    override fun clampViewPositionVertical(child: View, top: Int, dy: Int): Int {
        // 所有模式下都限制在垂直边界内
        val topBound = paddingTop
        val bottomBound = height - child.height - paddingBottom
        return top.coerceIn(topBound, bottomBound)
    }

    // 3. 处理视图释放后的行为（自动吸附）
    override fun onViewReleased(releasedChild: View, xvel: Float, yvel: Float) {
        val finalLeft = when (dragMode) {
            DragMode.SIDE_VERTICAL, DragMode.FULL_DRAG_SNAP_RIGHT -> {
                // 模式1和2：总是吸附到右侧
                width - releasedChild.width - paddingRight
            }
            DragMode.FULL_DRAG_SNAP_BOTH -> {
                // 模式3：根据位置自动吸附
                if ((releasedChild.left + releasedChild.width / 2) < width / 2) {
                    paddingLeft // 吸附到左侧
                } else {
                    width - releasedChild.width - paddingRight // 吸附到右侧
                }
            }
        }
        // 使用 settle 方法启动自动滚动的动画
        if (dragger.settleCapturedViewAt(finalLeft, releasedChild.top)) {
            postInvalidateOnAnimation()
        }
    }

    // 4. 定义可拖动范围 (对于Accessibility服务很重要)
    override fun getViewHorizontalDragRange(child: View): Int {
        return measuredWidth - child.measuredWidth
    }

    override fun getViewVerticalDragRange(child: View): Int {
        return measuredHeight - child.measuredHeight
    }
}
```

至此，一个功能强大、可配置的 FloatingDragView 组件就完成了！

### 三、实现全局悬浮：DecorView 与 Android 窗口层级

现在，如何让我们的 FloatingDragView 悬浮在整个应用的最上层，而不是局限于某个 Activity 的布局内呢？答案是将其添加到 Activity 的 DecorView 上。

#### 1. DecorView 是什么？

DecorView 是 Window 中的顶级视图，是所有 Activity 视图的根容器。一个 Activity 的视图树结构通常是这样的：

```scss
DecorView (FrameLayout)
  └── LinearLayout
      ├── FrameLayout (id/content)  <-- 我们 setContentView 的内容被添加到这里
      │     └── ... (我们的布局)
      └── ... (标题栏、状态栏等)
```

DecorView 是一个 FrameLayout，这意味着我们可以直接向其添加子 View。由于它位于视图树的顶端，并且尺寸与整个窗口相同，任何直接添加到 DecorView 的子视图，都会覆盖在 setContentView 设置的所有内容之上，从而实现全局悬浮的效果。

#### 2. 为什么 DecorView 能实现全局悬浮？——Android 窗口层级 (Window Layer)

要真正理解"全局"，我们需要跳出 View 的层级，看看 Window 的层级。Android 的窗口系统（WindowManagerService, WMS）管理着屏幕上所有窗口的绘制和层级。每个窗口（Window）都有一个唯一的 Z-Order 值，这个值决定了谁绘制在谁的上面。

常见的窗口类型和它们的默认层级范围如下：

- **Application Windows (1-99)** : 这是最常见的窗口类型，我们所有的 Activity 都属于这个层级。

- **Sub-windows (1000-1999)** : 如 PopupWindow 或 AutoCompleteTextView 的下拉列表，它们必须依附于一个主窗口。

- **System Windows (2000-2999)** : 这是系统级的窗口，拥有最高的显示优先级。例如状态栏(StatusBar)、输入法(IME)、Toast 和**系统警告框(System Alert)** 都属于这个层级。

当我们把 FloatingDragView 添加到 Activity 的 DecorView 上时，它仍然处于该 Activity 的应用窗口层级内。这意味着：

- 它能覆盖当前 Activity 的所有内容。

- 当启动一个新的 Activity 时，新的 Activity 窗口会覆盖在旧的 Activity 窗口之上，我们的 FloatingDragView 也会被一并覆盖。

- 它无法覆盖系统级的窗口，比如下拉通知栏、输入法键盘等。

因此，这种方法实现的"全局"是指在单个应用内部，跨 Fragment 和 View 的全局。如果需要实现真正意义上、能覆盖其他应用的系统级悬浮窗，就需要申请 `SYSTEM_ALERT_WINDOW`权限，并使用 WindowManager 直接添加一个 `TYPE_APPLICATION_OVERLAY`类型的窗口。

#### 3. 将 FloatingDragView 添加到 DecorView

```kotlin
object FloatingViewManager {
    fun addFloatingView(activity: Activity) {
        // 获取 DecorView
        val decorView = activity.window.decorView as? FrameLayout ?: return

        // 创建我们的拖拽视图
        val floatingView = FloatingDragView(activity).apply {
            // 可以设置初始位置和拖拽模式
            setDragMode(DragMode.FULL_DRAG_SNAP_BOTH)
        }

        // 定义布局参数，例如视图大小和初始边距
        val params = FrameLayout.LayoutParams(
            FrameLayout.LayoutParams.WRAP_CONTENT,
            FrameLayout.LayoutParams.WRAP_CONTENT
        ).apply {
            gravity = Gravity.TOP or Gravity.END
            topMargin = 400
            rightMargin = 20
        }

        // 添加到 DecorView
        decorView.addView(floatingView, params)
    }
}

// 在你的 Activity 的 onStart 或 onResume 中调用
FloatingViewManager.addFloatingView(this)
```

### 四、系统悬浮窗的注意事项与优化建议

虽然我们的 FloatingDragView 已经实现了基本功能，但在实际生产环境中还需要考虑更多因素。

#### 1. 内存泄漏预防

当 Activity 销毁时，务必移除添加到 DecorView 的悬浮窗：

```kotlin
object FloatingViewManager {
    private val floatingViews = mutableMapOf<Activity, FloatingDragView>()

    fun addFloatingView(activity: Activity) {
        // ... 之前的代码 ...

        // 保存引用以便后续移除
        floatingViews[activity] = floatingView

        // 监听Activity销毁
        activity.application.registerActivityLifecycleCallbacks(
            object : ActivityLifecycleCallbacksAdapter() {
                override fun onActivityDestroyed(destroyedActivity: Activity) {
                    if (destroyedActivity == activity) {
                        removeFloatingView(activity)
                    }
                }
            }
        )
    }

    fun removeFloatingView(activity: Activity) {
        floatingViews[activity]?.let { view ->
            val decorView = activity.window.decorView as? FrameLayout
            decorView?.removeView(view)
            floatingViews.remove(activity)
        }
    }
}
```

#### 2. 手势冲突处理

在某些情况下，我们的悬浮窗可能会覆盖在可交互的视图（如 Button、ListView）上。这时需要合理处理手势冲突：

```kotlin
class FloatingDragView /* ... */ {
    // 标记当前是否正在拖拽
    private var isDragging = false

    // 在Callback中添加状态监听
    private inner class DraggerCallBack : ViewDragHelper.Callback() {
        override fun onViewCaptured(child: View, activePointerId: Int) {
            isDragging = true
        }

        override fun onViewReleased(releasedChild: View, xvel: Float, yvel: Float) {
            isDragging = false
        }
    }

    // 根据拖拽状态决定是否拦截触摸事件
    override fun onInterceptTouchEvent(ev: MotionEvent): Boolean {
        // 如果正在拖拽，则始终拦截
        if (isDragging) return true

        when (ev.action) {
            MotionEvent.ACTION_DOWN -> {
                // 检查触摸点是否在拖拽目标上
                val rect = Rect()
                dragTargetView.getGlobalVisibleRect(rect)
                if (rect.contains(ev.rawX.toInt(), ev.rawY.toInt())) {
                    return dragger.shouldInterceptTouchEvent(ev)
                }
            }
        }
        return super.onInterceptTouchEvent(ev)
    }
}
```

#### 3. 性能优化建议

1. **避免频繁的布局测量**：在拖拽过程中，尽量减少不必要的布局重排。

2. **使用硬件层加速动画**：对于复杂的动画效果，可以考虑启用硬件层。

3. **合理管理资源**：悬浮窗常驻内存，要注意图片等资源的内存占用。

### 五、总结与展望

ViewDragHelper 是一个设计精良的工具类，它通过组合而非继承的方式，将复杂的拖拽逻辑从 ViewGroup 中解耦出来，并通过清晰的 Callback 接口让自定义行为变得简单直观。通过深入其源码，我们理解了它拦截事件、处理拖拽和执行动画的核心原理。

#### 我们学到了什么？

1. **原理**: 掌握了 ViewDragHelper 挂钩 ViewGroup 事件处理流程，并通过 Callback 定义行为的核心机制。

2. **实战**: 成功构建了一个可配置、功能完善的 FloatingDragView，支持多种拖拽和吸附模式。

3. **系统知识**: 深入理解了 DecorView 在视图树中的地位，以及 Android 窗口层级（Window Layering）如何影响视图的显示优先级，从而明白了"应用内全局悬浮"的本质。

#### 未来可以如何扩展？

- **手势冲突处理**: 在更复杂的场景中，可能需要与 ViewPager 或 RecyclerView 的手势进行协调，ViewDragHelper.Callback 中的 onEdgeDragStarted 等方法为此提供了可能。

- **物理动画**: 结合 DynamicAnimation (如 SpringAnimation)，可以在 onViewReleased 中实现更具弹性的物理吸附效果，而不是线性的 Scroller 动画。

- **多指拖拽**: ViewDragHelper 也支持多点触控，可以探索实现同时拖拽多个视图或用多指缩放视图的交互。

掌握了 ViewDragHelper 这把利器，你将能够更从容地应对各种复杂的自定义视图交互需求，为你的应用增添更多令人惊艳的细节。
