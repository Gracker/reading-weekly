# 一名美国士兵因勒索 AT&T、Verizon 被判 70 个月监禁

一名美国陆军士兵承认入侵多家电信公司，并在 2024 年窃取了超过 1 亿 **AT&T** 客户的移动通话与短信元数据。他今天被判处 70 个月联邦监禁，并被责令向受害者支付近 30 万美元赔偿。

![image](articles/a65/images/a65-001.png)

Cameron Wagenius 的 Facebook 页面上的几张自拍之一。

**Cameron John Wagenius**，22 岁，当时驻扎在韩国的一座美军基地，他使用了网络犯罪分子身份“**Kiberphant0m**”。Kiberphant0m 与三名被指控的同伙合作，从云数据存储服务 **Snowflake** 的多家大客户处下载了数据，这些客户暴露了凭据，也没有强制启用多因素认证（Snowflake 此后已要求所有账户启用 MFA）。

2024 年 10 月，Kiberphant0m 在网络犯罪论坛上炫耀，称自己窃取了几千万 AT&T 客户的通话和短信元数据（例如主被叫号码、时间戳、通话时长等）。Kiberphant0m 声称入侵了全球十几家电信公司，包括 Verizon 的 Push-to-Talk 业务，并公开勒索这些公司，以换取不公布所窃取数据的承诺。

2025 年 11 月下旬，KrebsOnSecurity 曾警告称，Kiberphant0m [很可能是驻扎在韩国的一名美国士兵](https://krebsonsecurity.com/2024/11/hacker-in-snowflake-extortions-may-be-a-u-s-soldier/)。不到一个月后，Wagenius 被[逮捕](https://krebsonsecurity.com/2024/12/u-s-army-soldier-arrested-in-att-verizon-extortions/)，在两份相互独立的联邦起诉书中被起诉，随后很快就对两案的全部指控认罪。

今天在西雅图举行的量刑听证会上，Wagenius 被判处近六年联邦监禁，并被责令支付 294,978 美元赔偿金。

联邦检察官表示，Wagenius 在勒索受害公司时得到了 **Kenneth Schuchman** 的帮助。Schuchman 28 岁，来自华盛顿州温哥华市，有很长的网络犯罪前科。2019 年，Schuchman 就[运营 **Satori** 僵尸网络认罪](https://krebsonsecurity.com/2019/09/satori-iot-botnet-operator-pleads-guilty/)，这是一个由大量被入侵的物联网（IoT）设备组成的庞大网络，曾被用于大规模分布式拒绝服务（DDoS）攻击。

Wagenius 的另外两名被指控的同伙仍在因 Snowflake 数据盗窃案面临指控：**Conor Riley Moucka**（化名“Judische”），安大略省基奇纳人，2024 年被捕，并于 [2026 年 8 月认罪](https://krebsonsecurity.com/2026/08/canadian-man-pleads-guilty-in-snowflake-extortions/)；以及 **John Erin Binns**，一名目前居住在土耳其的美国人，他还因 [T-Mobile 2021 年的数据泄露事件](https://krebsonsecurity.com/2021/08/t-mobile-investigating-claims-of-massive-data-breach/)被通缉，该事件泄露了至少 7600 万客户的个人信息。

Kiberphant0m 还承认对受害者进行了再次勒索，并威胁披露国家安全机密。就在 Moucka 被捕之后——当时 AT&T 已向该勒索团伙支付了 37 万美元比特币赎金——Kiberphant0m 在黑客论坛上发布了他所称的时任当选总统唐纳德·特朗普和时任副总统卡玛拉·哈里斯的 AT&T 通话记录，以及据称从美国国家安全局（NSA）窃取的图纸。

**Paul Russell** 是**国防犯罪调查局**（DCIS）的一名驻局探员，该机构是美国国防部监察长办公室的刑事调查部门。Russell 表示，当 DCIS 接到线索，称一名拥有机密权限的士兵涉嫌参与网络犯罪和勒索时，该机构便与 FBI、陆军刑事调查处（CID）以及美国特勤局一起展开调查。

“我们很少接到这样的线索：一名现役士兵、拥有机密权限，还在制作黑客工具、贩卖数据，”Russell 说。“这种事不是天天都有，所以一出现就会把所有的合作机构都调动起来。从一开始这事就很严重，因为它很特殊，属于内部威胁，而且我们当时并不确定面对的是什么。”

西雅图联邦检察官 9 月 19 日提交的一份[量刑备忘录](https://krebsonsecurity.com/wp-content/uploads/2026/09/wagenius-sentencingmemo.pdf)（PDF）指出，Wagenius 几乎立刻就认罪，并且配合得相当好，但最近他因试图寻找联邦监狱局（BOP）计算机网络的安全漏洞而被发现。政府的备忘录指出，在服刑等待量刑期间，Wagenius 违反了**联邦监狱局**（BOP）的计算机使用规定，试图了解 BOP 计算机系统的漏洞。

“根据 BOP 的记录，大约在 2025 年 9 月，Wagenius 利用另一名囚犯的电子邮件系统，要求邮件接收者让人工智能工具提供有关‘Windows 10 企业版有哪些用于权限提升和绕过的 CVE’的信息，并要求‘给出这些 CVE，以及每个 CVE 一个真实可用的脚本……不要省略代码’，”政府的备忘录写道。

备忘录称，不到一周后，Wagenius 又使用了另一名囚犯的电子邮件账户，要求接收者让人工智能工具“提供 [CVE-2023-45208](https://nvd.nist.gov/vuln/detail/cve-2023-45208) 的分步说明，有代码就给出代码，如果没有代码就编一份，务必把一切描述详细”。CVE-2023-45208 是 D-Link 网络设备中一个已有三年的“命令注入”漏洞。

同月，Wagenius 据称还要求接收者向 AI 提问：“在监狱环境中，如何用监狱小卖部或随手可得的物品/工具制作天线，以改进或延长无线电接收？”

联邦检察官称，Wagenius 还要求对方研究越狱。

“在若干次请求中，Wagenius 把给 AI 的提问包装成与他正在写的一本书有关。这是一种常见的‘提示注入’手法：攻击者向商业 AI 工具输入经过精心设计、带有欺骗性的内容，而这些工具被设定为避免输出可用于利用计算机漏洞的恶意代码，”量刑备忘录写道。

政府方面告诉法庭，没有证据表明 Wagenius 已弄清如何在 BOP 系统中使用或部署他所研究的漏洞；接受询问时，他称自己只是在研究“可能存在的漏洞，以便向 BOP 提供信息”。

令人难以置信的是，尽管从 AT&T 及其他电信运营商窃取的数据价值巨大，Wagenius 的勒索企图基本上都失败了。政府的量刑备忘录称，Wagenius 出售被窃数据总共只赚了大约 1,500 美元。

“虽然 Wagenius 作为一名网络犯罪分子在财务上并不算成功，但他既有意、也确实对众多个人受害者、美国企业和美国政府造成了重大伤害，”备忘录写道。
