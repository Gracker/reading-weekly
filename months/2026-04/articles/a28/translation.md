# 通过 Credential Manager 的已验证邮箱简化用户旅程

*Posted by Niharika Arora, Senior Developer Relations Engineer（高级开发者关系工程师）和 Jean-Pierre Pralle, Product Manager, Credential Manager（产品经理）*

![已验证邮箱登录流程示意](articles/a28/images/a28-001.png)

在现代数字环境中，用户与应用的第一次接触往往是最关键的一步。然而几十年来，这种初始交互一直被传统验证方式带来的摩擦所阻碍。今天，我们很高兴地宣布一项[由 Google 签发的全新已验证邮箱凭证](https://developer.android.com/identity/digital-credentials/email-verification)，开发者现在可以直接从 Android 的 Credential Manager Digital Credential API 获取它。

## 问题：现代身份验证中的摩擦

当前的「身份验证时代」由安全与便利之间的权衡定义。为了确保用户拥有其提供的邮箱地址，你通常依赖通过邮件或短信发送的一次性密码（OTP）或「魔法链接」。

这些传统步骤虽然有效，却带来了明显的障碍：

- **上下文切换：**用户必须离开应用，打开收件箱或消息应用，找到验证码，再返回。在这个过程中，许多潜在用户干脆流失了。
- **投递问题：**虽然邮件免费，但它们可能被延迟，或者被转到垃圾邮件文件夹。
- **引导摩擦：**在「验证循环」里多花一秒，用户就多一秒失去兴趣的可能，直接影响转化率。

## 解决方案：无缝的已验证邮箱

Google 现在直接向 Android 设备签发一份经过密码学验证的邮箱凭证。这份已验证邮箱凭证通过 [Credential Manager API](https://developer.android.com/identity/credential-manager) 交付，它是 Android 对 [W3C Digital Credential API](https://www.w3.org/TR/digital-credentials/) 标准的实现。

对用户来说，这完全省去了通过外部渠道手动验证邮箱的需要。对开发者来说，这个 API 为任何场景安全地交付这些经过验证的用户声明，无论你是在构建账户创建流程、找回流程，还是高风险的升级验证步骤。

虽然这个特定的已验证邮箱地址安全地来自用户设备上的 Google 账户，但底层的 Digital Credentials API 是不区分签发者的。这培养了一个开放的生态，任何持有带邮箱声明的数字凭证的持有者，都可以向你的应用提供这种验证。

## 用户体验

这个 API 的美在于终端用户用起来非常简单。不用再到处找 OTP 验证码，整个体验直接集成在 Android 系统里：

- **发起：**流程从用户聚焦到邮箱输入框，或点击「注册」或「找回账户」按钮开始。你也可以在页面加载时发起。
- **透明：**一个 Android 原生的底部弹层出现，清楚说明请求的是哪些数据（例如用户的已验证邮箱地址）。
- **一键同意：**用户只需点击「同意并继续」来共享数据。
- **即时推进：**一旦同意，应用立即收到数据。对于注册或账户找回流程，你可以无缝地把用户引导到 passkey 创建，确保：
  - 用户不必像传统的用户名/密码注册那样手动输入任何信息。
  - 他们下次登录更快、更安全。

## 用例 1：注册

在用户点击「注册」的那一刻就获取已验证邮箱，加速引导。我们强烈建议把已验证邮箱的获取与 passkey 创建配对使用，后者也是 Credential Manager API 的一部分：

![注册流程：一键获取已验证邮箱](articles/a28/images/a28-002.png)

*注：你还可以获取其他未经验证的字段，比如用户的名字、姓氏、全名、头像，以及与已验证邮箱关联的托管域。*

## 用例 2：账户找回

让用户使用安全存储在设备上的已验证邮箱找回账户，免去他们在垃圾邮件文件夹里翻找找回码的烦恼。

![账户找回流程：使用设备上的已验证邮箱](articles/a28/images/a28-003.png)

## 用例 3：敏感操作的重新验证

通过要求一次快速的重新验证步骤，保护敏感的用户操作，比如更改设置或更新个人资料。你可以用设备上的已验证邮箱提供低摩擦的验证，而不必用 OTP。

![敏感操作：重新验证](articles/a28/images/a28-004.png)

## 重要注意事项

当你围绕 Digital Credentials API 设计身份验证架构时，请记住以下几点：

- **账户支持：**对于 Google 签发的这个特定邮箱凭证，只支持普通的个人 Google 账户（目前不支持 Workspace 账户和受监督账户）。请记住 Credential Manager API 本身不区分签发者，这意味着其他身份提供方可以按各自的账户支持政策签发凭证。
- **其他用户数据：**除了邮箱，你可以请求用户的名字、姓氏、全名和头像。但请注意，只有邮箱是经 Google 验证的。
- **自动验证你的 @gmail 账户：**这个 API 为所有个人 Google 账户提供已验证邮箱。我们建议自动验证 @gmail.com 用户，并把自定义域名引导到你现有的验证流程，比如 OTP 流程。这确保你对非 Google 直接管理的外部域名保持长期访问能力。
- **与「使用 Google 登录」互补：**虽然新的已验证邮箱凭证和「使用 Google 登录」API 都提供已验证的邮箱，但选哪个取决于你想要的用户体验：
  - 当用户想创建联合登录会话时，使用「使用 Google 登录」。
  - 当用户想用传统的用户名/密码或 passkey 登录，但又希望自动验证邮箱地址、免去 OTP 的手动操作时，使用已验证邮箱。

## 结论与下一步

通过集成[Credential Manager API 的全新已验证邮箱](https://developer.android.com/identity/digital-credentials/email-verification)，你可以大幅降低引导摩擦，为用户提供更流畅、更安全的身份验证旅程。这代表了一种转变：在未来，「验证」不再是用户的手动苦差，而是原生移动体验中无缝集成的一部分。

想看看它如何融入你自己的应用？首先，把项目更新到最新版 Credential Manager API，然后浏览我们的[集成指南](https://developer.android.com/identity/digital-credentials/email-verification)。我们鼓励你探索这种精简的验证如何简化你的关键用户旅程，从优化账户创建到增强重新验证流程。
