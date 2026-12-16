**编者说明（AI 辅助整理）**

原文为中文，无需中译。剪藏档里十一段代码被压成一行并夹有「体验AI代码助手 / 代码解读 / 复制代码」按钮文字，其中 DraggerCallBack 一段还被截断在 `getViewHorizontalDragRange(child: Vi...` 处；本书据掘金原页重新导出，与剪藏档可见文字逐字比对一致后恢复完整代码。

唯一一张配图是文章头图，背景为模糊的编辑器窗口，无可读信息。

需要提醒的是，正文引用的 `R.layout.layout_floating_content` 布局文件没有随文给出；「内存泄漏预防」一节的 FloatingViewManager 每次添加悬浮窗都向 application 注册一个新的 ActivityLifecycleCallbacks，却从不注销，监听器本身又持有 Activity 引用，这与该节标题相反。这些是作者示例里的缺陷，本书照原文保留，读者使用前请自行修正。本书未运行文中代码。
