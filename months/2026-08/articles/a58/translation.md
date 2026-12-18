# Bluesky 如何在截图上画出它的 logo

有时候我会把喜欢的帖子截个图，用来发给朋友、发梗图频道，或者留一份「耐久」的存档。就像这张（我把界面其余部分裁掉了）：

![Bluesky 帖子截图，右上角可见 Bluesky 徽标](articles/a58/images/a58-001.jpg)

[原帖](https://bsky.app/profile/eroston.bsky.social/post/3mt5gs2fdyk2l)，想搬运的话可以去转。

我注意到右上角的 Bluesky logo，觉得奇怪：用 App 的时候这个 logo 并不惹人烦。然后我又在 App 里看了一眼那条帖子——logo 不在那儿，那个位置是「Follow」按钮。

我记得有些 App 会把 logo 藏在 iPhone 刘海的位置，平时看不出来，一截屏才露出来。但这里 logo 就摆在明面上，那他们是怎么做到的？

我又截了一次图，这次是在切到另一个 App 的中途：

![切换到其他 App 中途的 Bluesky 缩放截图，此处可见的是 Follow 按钮](articles/a58/images/a58-002.png)

在切换中途截图时，看到的是「Follow」按钮。

他们是给「我按下截屏键的那两个按键」设了监听，在最后一刻偷梁换柱？我不是 iOS 开发者，不太确定那边什么能做、什么不能做。

这时我大致起了兴趣。好在，我记得 Bluesky App 是开源的（至少代码可以看）。

答案在一个就叫 [GrowthHack.tsx](https://github.com/bluesky-social/social-app/blob/main/src/screens/PostThread/components/GrowthHack.tsx) 的文件里，它是 2026 年 1 月由 [mozzius](https://github.com/mozzius) 引入的。但它只是调用了一个依赖，于是我去看 [expo-privacy-sensitive](https://github.com/mozzius/expo-privacy-sensitive) 这个包，也是他写的。

这个包创建了一个 `UITextField`，把 `isSecureTextEntry` 属性设为 true，再把真正的内容（那个按钮）渲染到这个输入框的 `.layer` 里。当我截屏时，iOS 会把这个 UITextField 的图层置空以隐藏它，于是 Bluesky 的 logo 就扑扇着翅膀飞出来了（它一直都在那儿）。对其他平台，就按原样渲染内容，不做遮盖。

为什么切换 App 时它不生效？我猜 iOS 在切屏手势一开始就自己拍了一张快照（不会触发置空），而当我截屏时，没有一个活的 UITextField 实例能响应，只有一张死的快照。不过，再说一次，我不是 iOS 开发者。

这是个小巧的妙招，还是对隐私本意 API 的滥用？[加上这段行为的 PR 讨论](https://github.com/bluesky-social/social-app/pull/9637)里的人大多不喜欢它，然后讨论被锁了。我觉得挺可爱。

我 Google 了一下，这招其实挺出名。Telegram 给它的「私密聊天」实现过[类似的机制](https://github.com/TelegramMessenger/Telegram-iOS/blob/master/submodules/UIKitRuntimeUtils/Source/UIKitRuntimeUtils/UIKitUtils.m#L299-L328)，Signal 也做过（[ScreenshotBlocking.swift](https://github.com/signalapp/Signal-iOS/blob/a9f55ea599561e6d3bcee87d4f1540a7191b28dc/Signal/util/ScreenshotBlocking.swift)），所以我不觉得 Apple 会很快修它。

发布于 2026 年 8 月 16 日，星期日，作者 [mt](https://timmarinin.net/)。
