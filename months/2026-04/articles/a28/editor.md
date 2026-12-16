# 编者说明

## 来源与版本

- 原文为 Android Developers Blog 2026 年 4 月 22 日发布的文章，作者 Niharika Arora 与 Jean-Pierre Pralle。RSS 存档地址为 http 协议，本次按 https 地址抓取，内容一致。
- 全文由脚本从网页正文区提取；文末的标签与分享按钮属于站点界面，未收录。网页的 og:image 是图 1 的静态缩略版本，与正文图 1 重复，未单独收录。RSS 存档中出现的其余 38 个图片引用均为站点图标与分享按钮。

## AI 辅助范围

- 全文中译由本书编者借助 AI 完成，按原文标题、段落、列表与图片位置对齐；文中链接保留原地址。译文未逐句人工校订。
- 四张图由本书编者借助 AI 读图转写，英文界面文字附中译；转写中的「Fictitious app」「Optional」为原图标注，流程说明按原图顺序。
- 篇首总结由本书编者（AI 辅助）撰写。

## 图中信息转写

### 图 1（`img_001.png`）：已验证邮箱与 OTP 的对比示意

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Verified Email
OTP

Depicts a smartphone displaying a verified email icon, alongside a security shield, fingerprint symbol, and crossed-out OTP card on a green background.
```

中译：

OTP（一次性验证码）/ Verified Email（已验证邮箱）。画面为显示已验证邮箱图标的手机、盾牌与指纹符号，以及被划掉的 OTP 卡片。

### 图 2（`img_002.png`）：用例 1：注册流程（虚构应用「Shrine」）

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Fictitious app "Shrine"
Android
Fictitious app "Shrine"
Android
Fictitious app "Shrine"

Optional

9:30
SHRINE
Sign in
Sign up

GetCredential

9:30
SHRINE
Sign in
Sign up
Share info with Shrine
×
Google
elisa-beckett@gmail.com
· Name
· Verified email
Review Google's Privacy Policy and Terms of Service
Cancel
Agree and continue

9:30
SHRINE
Sign in faster next time
A passkey is a faster and safer way to sign in than
a password. Your account is created with one
unless you choose another option.
Elisa Beckett
elisa-beckett@gmail.com
Create a passkey
Other ways to sign in

9:30
SHRINE
Google Password Manager
Create passkey to sign in to
Shrine
{displayname/username_for_app}
This passkey will be saved to Google Password Manager
for {google_account}. You can use it on other devices,
and your screen lock will be used to encrypt your data.
More options
Touch the fingerprint sensor
Use PIN

9:30
SHRINE
6
High Tea Cup
$36
MAL
Hopscotch Shoes
$134
[unclear]
OK Glow Lamp
$20
[unclear]
Dusty Pink Satchel
Your account has been successfully created
```

中译：

依次为：Sign in / Sign up（登录 / 注册）页面 → 弹出「Share info with Shrine」（与 Shrine 共享信息）底部弹层：Google / elisa-beckett@gmail.com / Name（姓名）/ Verified email（已验证邮箱）/ Review Google's Privacy Policy and Terms of Service（查看 Google 隐私政策与服务条款）/ Cancel（取消）/ Agree and continue（同意并继续）→「Sign in faster next time」（下次登录更快）：A passkey is a faster and safer way to sign in than a password. Your account is created with one unless you choose another option.（通行密钥是比密码更快更安全的登录方式；除非另选，你的账户将默认创建一个。）/ Elisa Beckett / elisa-beckett@gmail.com / Create a passkey（创建通行密钥）/ Other ways to sign in（其他登录方式）→「Google Password Manager: Create passkey to sign in to Shrine」（Google 密码管理器：创建用于登录 Shrine 的通行密钥）/ This passkey will be saved to Google Password Manager for {{google_account}}. You can use it on other devices, and your screen lock will be used to encrypt your data.（此通行密钥将保存到 Google 密码管理器，可在其他设备上使用，并用自己的屏幕锁加密数据。）/ More options（更多选项）/ Touch the fingerprint sensor（触摸指纹传感器）/ Use PIN（使用 PIN）→ 商店页面「Your account has been successfully created」（你的账户已成功创建）。

### 图 3（`img_003.png`）：用例 2：账户找回流程

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Fictitious app "Shrine"
Android
Fictitious app "Shrine"
Android
Fictitious app "Shrine"

Optional

9:30
SHRINE
Account recovery
We'll verify it's you using your email address
Verify now
Easy verification
Verify manually
Require extra steps e.g., SMS OTP

GetCredential

9:30
SHRINE
Account recovery
We'll verify it's you using your email address
Verify now
Easy verification
Verify manually
Require extra steps e.g., SMS OTP
Share info with Shrine
Google
elisa-beckett@gmail.com
Verified email
Review Google's Privacy Policy and Terms of Service
Cancel
Agree and continue

9:30
SHRINE
High Tea Cup
$36
MAL
Hopscotch Shoes
$134
alpi
OK Glow Lamp
$20
Secure your account with a passkey
We found your account. To prevent
future lockouts and sign in faster, we
recommend creating a passkey. This
allows you to sign in securely using
your fingerprint, face, or other screen-
lock method. How passkeys work.
Cancel
Create a passkey

9:30
SHRINE
Google Password Manager
Create passkey to sign in to
Shrine
{displayname/username_for_app}
This passkey will be saved to Google Password Manager
for {google_account}. You can use it on other devices,
and your screen lock will be used to encrypt your data.
More options
Touch the fingerprint sensor
Use PIN

9:30
SHRINE
High Tea Cup
$36
MAL
Hopscotch Shoes
$134
alpi
OK Glow Lamp
$20
Dusty Pink Satchel
Account recovered and secured with passkey
```

中译：

依次为：「Account recovery / We'll verify it's you using your email address / Verify now / Easy verification / Verify manually / Require extra steps e.g., SMS OTP」（账户找回 / 我们将通过你的邮箱验证你是本人 / 立即验证 / 简便验证 / 手动验证 / 需要额外步骤，例如短信 OTP）→ 同图 2 的「Share info with Shrine」弹层（Cancel / Agree and continue）→「Secure your account with a passkey / We found your account. To prevent future lockouts and sign in faster, we recommend creating a passkey. This allows you to sign in securely using your fingerprint, face, or other screen-lock method. How passkeys work. / Cancel / Create a passkey」（用通行密钥保护你的账户 / 已找到你的账户。为防止以后被锁且登录更快，建议创建通行密钥；它让你可以用指纹、面容或其他屏幕锁方式安全登录。通行密钥如何工作。/ 取消 / 创建通行密钥）→ Google 密码管理器创建通行密钥（同图 2）→「Account recovered and secured with passkey」（账户已找回并用通行密钥保护）。

### 图 4（`img_004.png`）：用例 3：敏感操作（修改地址）的重新验证

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Fictitious app "Shrine"
Android
Fictitious app "Shrine"

Edit your address
Full name
Elisa Beckett
Phone number
+1 650 123 4567
Street
1600 Amphitheatre Pkwy
City
Mountain View
Postal code
94043
Save

9:30
SHRINE
Verify it's you
We'll verify it's you using your email address
Verify now
Easy verification
Verify manually
Require extra steps e.g., SMS OTP

GetCredential

9:30
SHRINE
Verify it's you
We'll verify it's you using your email address
Verify now
Easy verification
Verify manually
Require extra steps e.g., SMS OTP
Share info with Shrine
×
Google
G
elisa-beckett@gmail.com
Verified email
Review Google's Privacy Policy and Terms of Service
Cancel
Agree and continue

9:30
5G
Account settings
Your address
Sign-in & security
Data & privacy
Notification settings
Address successfully updated
```

中译：

依次为：「Edit your address」（修改你的地址）表单：Full name（全名）/ Phone number（电话号码）/ Street（街道）/ City（城市）/ Postal code（邮编）/ Save（保存）→「Verify it's you / We'll verify it's you using your email address / Verify now / Easy verification / Verify manually / Require extra steps e.g., SMS OTP」（验证你是本人 / 我们将通过你的邮箱验证 / 立即验证 / 简便验证 / 手动验证 / 需要额外步骤，例如短信 OTP）→ 同图 2 的「Share info with Shrine」弹层 →「Account settings: Your address / Sign-in & security / Data & privacy / Notification settings / Address successfully updated」（账户设置：你的地址 / 登录与安全 / 数据与隐私 / 通知设置 / 地址已成功更新）。
