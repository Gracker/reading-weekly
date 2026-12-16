**编者说明（AI 辅助整理）**

原文为中文，无需中译。剪藏档里十八段代码全部被压成一行并夹有「体验AI代码助手 / 代码解读 / 复制代码」按钮文字；本书据掘金原页重新导出，与剪藏档逐字比对一致后恢复多行格式。代码块标签 kotlin / c 不一致是作者原文所标，未改。

八张配图是每节开头的插画，由 AI 生成，上面印着英文小标题和装饰性代码字样，不承载正文之外的信息。各图主题依次为：Kotlin 生态（JVM、Coroutines、Android、Docs）；NO MORE TYPE-ERASE!（不再类型擦除）；Extension（扩展函数）；Scope Functions（作用域函数 let/run/with/apply/also）；Operator Overloading（运算符重载）；Local Functions（本地函数）；Destructuring Declaration（解构声明）；Infix Expressions（中缀表达式）。图上零碎的代码字样有的是乱码，不作为代码读取。

文中「作用域函数」一节的 IO 示例，`val byteBuffer = (File("").writer())` 打开了 writer 却没有关闭也没有使用，示例本身不完整；本书照原文保留，未运行文中代码。
