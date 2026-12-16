**编者说明（AI 辅助翻译与读图）**

原文为英文（Android Developers Blog），本书附全文中译（translation.md），由 AI 逐段对照原文完成，代码块与原文逐字相同。代码里的英文注释（如 `// your content`、`// JetsnackTheme in effect`、`// Login logic`）按原文保留未译。

读本以 RSS 在 2026-04-24 抓取的正文为底，与 2026-12-15 抓取的在线页面比对（去空白后相似度 0.99）。抓取档有两处代码丢了围栏（Preview wrappers 的 `class ThemeWrapper` 示例、Grid 的 `fun GridExample` 示例），`implementation(platform(...))` 一行被收成行内代码；读本按在线页面的 `<pre>` 块恢复了这三处围栏，文字取自在线页面的原始代码。其中 PreviewWrapper 块在线页面写作 `class ThemeWrapper: PreviewWrapperProvider {`、注解写作 `@PreviewWrapper(ThemeWrapper::class)`，抓取档则写作 `PreviewWrapper {` 与 `@PreviewWrapperProvider(ThemeWrapper::class)`，读本采用在线页面（作者页面）的写法。在线页面比抓取档多一张作者头像，未收入。在线页面这两个从 Google Docs 粘贴来的代码块用不换行空格（U+00A0）做缩进，读本在代码围栏内把它换成普通空格，其余字符未动。

原文代码里的几处笔误是作者原文如此，未改：Grid 示例中 `Card1(modifier = Modifier.gridItem(rowSpan = 2)`、`Card2(…)`、`Card3(…)` 三行缺右括号，`colmnSpan` 拼写如此；FlexBox 的 bug 反馈链接指向 `b.corp.google.com`（Google 内网域名）。

**图中信息转写（AI 读图；7 张图中 6 张是 GIF，每个取 4 帧阅读，时间点为等分采样，不是逐帧）**

- 图 1（PNG）：发布横幅，无可读文字。
- 图 2（GIF，约 16 秒）：Jetsnack 示例应用的共享元素过渡，叠加了 `LookaheadAnimationVisualDebugging` 的调试色框。首帧可见「11:25」「Delivery to 1600 Amphitheater Way」，筛选标签「Organic」「Gluten-free」「Dairy-free」，分组「Android's picks」「Cupcake / A tag line」「Donut / A tag line」「Popular on Jetsnack」「Chips / Pretzels / Smoothies」「WFH favourites」，底部导航「HOME」；第 8 秒的帧已进入甜点详情页，标题「Donut」，下方「Customers also bought」，青色和橙色矩形框标出多处 UI 元素。文字全是示例应用的英文界面文案。
- 图 3（GIF，约 8 秒，「之前」）：一篇文章页面的滚动演示，页面标题「Thinking in Compose」，正文是 Compose 官方文档《Thinking in Compose》的开头段落（Jetpack Compose is a modern declarative UI Toolkit for Android…、The declarative programming paradigm…）。各帧之间页面位置在移动，用来展示触控板拖动变成了滚动。
- 图 4（GIF，约 6 秒，「之后」）：同一页面，各帧里页面位置基本不动、选区在变化，对应「点击拖动不再滚动、改为选择」。
- 图 5（GIF，约 6 秒）：Styles 示例，一个标「Login」的按钮，在紫蓝渐变（默认）与粉红渐变（按下态）之间切换。
- 图 6（GIF，约 8 秒）：Grid 示例，四个标「#1」「#2」「#3」「#4」的圆角块，从纵向堆叠重排为 1 大 + 2 小并排 + 1 宽底的布局。
- 图 7（GIF，约 9 秒）：FlexBox 示例，多个彩色圆角块随容器宽度变化换行与伸展，无文字。

GIF 里没有正文未写的步骤、数字或否定条件；读的是采样帧，不等于看完了全部动画。本书未运行文中任何代码。
