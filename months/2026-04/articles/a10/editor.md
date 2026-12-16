**编者说明（AI 辅助整理）**

原文为中文，无需中译。剪藏档没有本地图片，正文里的代码和配置全在截图里；本书据掘金原页（2026-12-15 抓取）重新导出正文，与剪藏档逐字比对（去空白后一致，见 tools/archive_vs_live_compare.json），23 张原图从掘金图床取回原始对象（webp），按原位置嵌回。剪藏原档未改动。

作者「日期 2026-04-06」是收藏日期；掘金页面显示的发布时间是 2025-12-17。

**图中信息转写（AI 读图，逐张核对正文后整理；代码截图是本文的实质内容，这里按原图顺序转写关键部分）**

- 图 1：项目原始配置 config.txt：targetSdk:34、compileSdk:34、AGP:7.3.0、gradle:7.4.2、KGP:1.9.0、jdk:11。
- 图 2：gradle.properties 改为 COMPILE_SDK_VERSION=35、MIN_SDK_VERSION=21、TARGET_SDK_VERSION=35。
- 图 3：报错「Failed to load resources table in APK '…/sdk/platforms/android-35/android.jar'」。
- 图 4：官方文档「特定 Android API 级别所要求的最低工具版本」表：API 35 → Android Studio Koala 功能更新 2024.2.1 / 最低 AGP 8.6.0；API 34 → Hedgehog 2023.1.1 / AGP 8.1.1；API 33 → Flamingo 2022.2.1 / AGP 7.2。
- 图 5：「插件版本 / 所需的最低 Gradle 版本」表：AGP 8.6 → Gradle 8.7；8.7 → 8.9；8.8 → 8.10.2；8.9、8.10 → 8.11.1；8.11 以上 → 8.13。
- 图 6 → 图 7：gradle-wrapper.properties 的 distributionUrl 从 gradle-7.4.2-bin.zip 改为 gradle-8.7-bin.zip。
- 图 8 → 图 9：根目录 build.gradle 的 classpath "com.android.tools.build:gradle:7.3.0" 改为 8.6.0。
- 图 10：报错「Android Gradle plugin requires Java 17 to run. You are currently using Java 11.」并列出三种修改 JDK 的方式（IDE 设置、JAVA_HOME、gradle.properties 的 org.gradle.java.home）。截图含作者本机用户名路径 /Users/a1021500713/…，属作者公开发布内容。
- 图 11：AGP 8.0.0 发布说明兼容性表：Gradle 最低 8.0、SDK Build Tools 30.0.3、NDK 25.1.8937393、JDK 17。
- 图 12：Android Studio 的 Gradle JDK 下拉，当前为 ms-11 Microsoft OpenJDK 11.0.29，可选 ms-17 Microsoft OpenJDK 17.0.17。
- 图 13：报错「Build Type 'debug' contains custom BuildConfig fields, but the feature is disabled. To enable the feature … android.buildFeatures.buildConfig true」。
- 图 14：buildTypes 里 release/debug 各定义 buildConfigField("boolean", "Coffee_Test", …)。
- 图 15：官方文档「重大变更：build 选项默认值」，android.defaults.buildfeatures.buildconfig 默认值从 true 改为 false。
- 图 16：build.gradle 中添加 buildFeatures { buildConfig = true }。
- 图 17：报错「Namespace not specified. Specify a namespace in the module's build file」，截图含作者本机路径。
- 图 18：官方文档「重大变更：模块级 build 脚本中必须包含命名空间」，AGP 7.3 起可用 namespace DSL，并说明测试命名空间迁移的两个注意点。
- 图 19：build.gradle 中新增 namespace 'com.example.coffeeee'。
- 图 20：根 build.gradle 的 subprojects { afterEvaluate { … } }：有 android 属性且 namespace 为空时设为 project.group，并统一开启 buildConfig。
- 图 21：Android Studio 编译失败，CoffeeeeActivity.kt 第 10/12/14/16 行「Unresolved reference: second_title…」。
- 图 22：手工把 R.string.second_title 等补全为 com.example.secondmodule.R.string.…。
- 图 23：官方标志表：android.nonFinalResIds 与 android.nonTransitiveRClass，AGP 8.0 新默认值均为 true。

读图只转写可见文字，图 10、12、17、21 的部分路径末尾在原图中已截断，未补全。

文中链接「gradle8.0 的更新日志」和「gradle 插件的 changelog」实际都指向 AGP 8.0.0 发布说明，是作者原文如此；本书未运行文中任何命令。
