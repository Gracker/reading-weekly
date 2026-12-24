文中的 Shop 和 Shopify App 是两款应用。据 [Shopify 的迁移说明](https://shopify.engineering/back-to-native)，从概念验证到原生版上架花了 12 周的是 Shop，当时 Shopify App 还在迁移。图一说的例外也指 Shop：它此前没有迁到 React Native 新架构。

表中的冷启动时间比较的是 Shop 在同一平台重写前后的表现。12 周是开发周期，表中没有交代采样时段、设备分布或统计分位。开头的 P75 指 Shopify App 的页面加载时间。两组数字不能直接比较，也不能把启动提速单独归功于智能体。两列会话稳定性都带有「+」号，仅凭这两个下限算不出崩溃会话占比的确切降幅。

[Helix 的迁移流程](https://shopify.engineering/helix)展示了团队如何检查新旧实现。双端长期维护成本高于 RN 是作者的判断，性能表没有比较人力投入。图四谈了 KMP 可以共享哪些代码，没说 iOS 的垃圾回收和调试开销决定了 Shopify 的选型。
