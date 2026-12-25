# 反编译后只剩 2 个类：一次自研 DEX 壳加固的完整复盘

[王二蛋与他的张大花](https://juejin.cn/user/2991105780760334/posts)

> 这不是一篇「手把手教你写加固壳」的教程，完整代码我不会贴。 这是一次**工程化复盘**：一个真实的组件化 App，如何在不引入任何商业壳的前提下，把 DEX、SO、H5 全部加密，扛住重签名与篡改，同时不破坏 ARouter 路由和多进程。 读完你能拿到三样东西：一套**可落地的架构**、6 个我**真踩过的坑**、以及一条「什么该做、什么不该做」的**合规边界**。

![封面：Android 应用安全加固概念图](images/img_001.webp) _图 0 · 业务代码被层层加密保护的概念示意_

> **一句话结论**：整体加密 + 运行时还原，比「方法体抽空」的开源壳更适合组件化工程；真正的难点从来不在「加密」本身，而在 ClassLoader 替换的兜底、多进程并发写文件，以及路由框架的缓存兼容。

* * *

## 一、为什么写这篇：一个必须回答的问题

需求很直接：**让静态反编译看不到业务代码**，同时满足三个硬约束——

1.  运行时按需解密，用户无感；
2.  抗重签名、抗资源篡改；
3.  不能破坏既有的组件化路由（ARouter）和多进程架构。

第三点是分水岭。很多加固方案在「Hello World」上跑得通，一到真实工程就崩——路由跳不动、子进程起不来、某个 tab 点了没反应。

我先说选型结论：

> 对比过开源方案 **dpt-shell**（方法体抽空）。它的思路更硬，但实测在组件化 + ARouter 的项目上会让**路由跳转失效**（方法体抽空破坏了路由表注册），而且**只保护 DEX、不加密 SO**。对这类复杂工程，「整体加密 + 运行时缓存预写」的自研方案更可控。

所以最终路线是：APK 里只留极小的壳，其余全部加密进 assets，运行时还原。先看结果长什么样。

* * *

## 二、先看结果：加固后的 APK 里有什么

![图1 加固前后 APK 结构对比](images/img_002.webp) _图 1 · 加固前后 APK 结构对比：业务资产从「明文可见」变为「密文 payload」_

加固后的包里，只剩这些资产：

| 资产 | 内容 | 作用 |
| --- | --- | --- |
| `classes.dex` | 仅壳类（2 个） | Application 入口 + AppComponentFactory |
| `lib/<abi>/libshell.so` | 解密 / 签名校验 / 反调试 / 隐藏 API 绕过 | 全部 native 逻辑（已 strip） |
| `shell_payload.bin` | 原始 `classes*.dex` 全量加密 | 业务 DEX |
| `so_payload.bin` | 原始 `lib/*.so` 全量加密 | 业务 SO |
| `h5_payload.bin` | `*.html` / `*.htm` 加密 | H5 页面 |
| `arouter_routes.txt` | 构建期提取的路由类名 | 路由缓存预写的输入 |
| `integrity.sha256` | 各条目 SHA-256 清单 | 完整性校验 |

加密本身用的是**流异或**，密钥不落 DEX，解密放在 native：

```c
/* 简化的对称流变换：位置相关的异或，避免整段重复字节图案 */ cipher[i] = plain[i] ^ key[i % keylen] ^ ((i * 31) & 0xFF);
```

这层加密强度不高——它解决的问题是「**静态反编译直接看不到业务代码**」，而不是对抗有经验的逆向工程师。强度边界我在第七节会如实讲清楚。

* * *

## 三、启动链路：7 步完成还原

![图2 壳启动时序](images/img_003.webp) _图 2 · 壳启动时序：从 attachBaseContext 到业务 Application 的 7 个步骤_

整个启动链是一个串联的管道，**任何一步失败都直接杀进程**，绝不带着「半还原」的状态继续跑：

1.  `attachBaseContext` —— 壳 Application 接管入口，早于任何业务代码；
2.  **签名校验** —— native 比对证书 SHA-256，不符 → SIGKILL；
3.  **完整性校验** —— 逐条目比对 SHA-256 清单，不符 → SIGKILL；
4.  **DEX / SO / H5 还原** —— native 解密到 app 私有目录（受 FileLock 保护）；
5.  **ClassLoader 替换** —— 三条反射路径 + 自检 + 官方通道 + 安全网；
6.  **路由缓存预写** —— 预写 ARouter 缓存，避免它扫描到空 DEX；
7.  **反射创建真实 Application** —— 代理生命周期，业务代码正式开始。

其中第 5、6 步是整个方案的技术核心，下面单独拆开。

* * *

## 四、六个关键决策（含我踩过的坑）

### 决策 1：整体加密，而不是方法体抽空

方法体抽空（把DEX里每个方法体清空、运行时回填）听起来更「狠」，但它的代价是：**破坏框架的运行时反射与注解扫描**。ARouter 在首次初始化时会扫描所有 DEX 收集路由表，方法体被抽空后注册逻辑失效，结果就是路由跳不动、页面打不开。

整体加密则把「原始 DEX 原封不动地还原回去」，对上层框架完全透明。这是我放弃 dpt-shell、选择自研的根本原因。

> **坑点提示**：选型时不要只看「防护强度」，要看**你的工程里有没有依赖运行时扫描 DEX 的框架**（路由、插件化、热修复都算）。有，就别碰方法体抽空。

### 决策 2：ClassLoader 替换要做三层兜底

![图3 ClassLoader 多路径替换与三层兜底](images/img_004.webp) _图 3 · ClassLoader 多路径替换：三条反射路径 + 自检 + 官方通道 + 安全网_

`Android` 不同版本里，ClassLoader 的挂载点不一致，单条反射路径必然在某些机型上失效。我的做法是**同时准备三条路径 + 自检 + 两层兜底**：

```java
// 路径 1：ContextImpl.mPackageInfo -> LoadedApk.mClassLoader // 路径 2：ActivityThread.mPackages -> LoadedApk.mClassLoader // 路径 3：ContextImpl.mClassLoader private boolean swapClassLoader(Context ctx, ClassLoader newCl) {     for (String path : SWAP_PATHS) {         if (trySwapByPath(ctx, newCl, path)) {             return verifyClassLoader(ctx, newCl);   // 换完必须自检         }     }     return false; }
```

`verifyClassLoader` 会真实加载一个只有壳 DEX 里没有的类，确认新的 ClassLoader 确实生效——**「反射没抛异常」不等于「替换成功」**，这是很多人忽略的点。

再往上加两层保险：

```java
// 官方通道：Android 7.0+ 提供的正规替换点 @Override public ClassLoader instantiateClassLoader(ClassLoader cl, ApplicationInfo info) {     return realCl(cl);   // 返回还原后的真实 ClassLoader }
```

-   **AppComponentFactory.instantiateClassLoader**：官方通道，反射路径失败时兜底；
-   **ShellComponentFactory 安全网**：无论反射结果如何，所有组件的加载都强制走真实 ClassLoader——**即使替换全失败，应用也不会因为壳而崩溃**。

> **为什么这是关键决策**：壳的第一原则是「不能让 App 起不来」。三层兜底把「加固失败」从「崩溃」降级为「退化成明文运行」，这个取舍非常值得。

### 决策 3：多进程并发还原必须加锁

![图4 多进程并发还原](images/img_005.webp) _图 4 · 多进程并发还原：FileLock + marker + 原子 rename_

这个 App 有多个进程（主进程 + 两个子进程），**每个进程都会独立执行一遍壳代码**。如果三个进程同时往同一个文件写解密结果，会发生什么？

> **坑点提示**：这类 bug 表现为 **SIGBUS / SIGSEGV 随机崩溃**，日志里没有任何业务堆栈，极难排查——因为根因是「两个进程同时 truncate 同一个 DEX 文件」。

解法是经典的三件套：

```java
FileLock lock = channel.lock();          // 1. 跨进程互斥 try {     if (marker.exists()) return;          // 2. 已完成则直接复用     writeToTmp(decryptedBytes);           // 3a. 先写临时文件     Files.move(tmp, target, ATOMIC_MOVE); // 3b. 原子 rename     marker.createNewFile();               // 3c. 标记完成 } finally {     lock.release(); }
```

「`.tmp` → 原子 rename」保证任何进程在任何时刻看到的都是**完整文件或不存在**，不会读到写了一半的 DEX。

### 决策 4：防重签名 + 防篡改要「早、硬、全」

-   **防重签名**：native 里硬编码证书 SHA-256，运行时比对，不符即 SIGKILL。放在 `attachBaseContext` 阶段，早于任何业务代码。
-   **防篡改**：对 assets / lib / res / DEX / resources.arsc 逐条目算 SHA-256 清单放 `integrity.sha256`，运行时逐条校验。

这里有一个容易踩的坑：

> **坑点 5**：完整性清单必须**在 APK 定稿前生成**。我一开始在打完包后才生成清单并塞进去，结果任何「打包后再改 APK」的操作（渠道包写入、二次签名）都会让校验失败。而且清单要**跳过 META-INF**（签名会改它）和 `AndroidManifest.xml`（解包工具会重编它）。

### 决策 5：ARouter 缓存预写——最隐蔽的坑

![图5 ARouter 缓存预写](images/img_006.webp) _图 5 · ARouter 缓存预写原理：从「空扫描写死缓存」到「构建期提取 + 运行时预写」_

这个坑值得单独讲，因为它的现象和根因**完全不在一个地方**。

**现象**：加固后，「我的」tab 点了没反应，路由跳转全部失效。

**第一反应**：是不是 DEX 没还原成功？不是，日志显示还原正常。

**真正根因**：ARouter 首次初始化时会扫描 APK 内所有 DEX 来收集路由表。加固后，APK 里只有壳 DEX（2 个类），扫描结果为空，ARouter 把「空集」写进了缓存并标记「已初始化」——后续即使真实 DEX 已经还原，它也不再扫描了。**一次空扫描，把路由表永久写死成空**。

**解法**：构建期提取路由类名，运行时在 ARouter 初始化之前，主动把缓存写好：

```java
private void prewarmArouterCache(Context ctx) {     // 1. 写入路由组数据（内容来自构建期提取的 arouter_routes.txt）     SharedPreferences sp = ctx.getSharedPreferences(SP_NAME, MODE);     sp.edit().putString(KEY_ROUTE_MAP, routeMapFromAssets).apply();     // 2. 标记「版本已见」，让它走缓存分支，不再扫描空 DEX     sp.edit().putBoolean(KEY_VERSION_SEEN, true).apply();     // 3. 反射强制关闭混淆后的 debug 开关类/字段（按目标工程实际混淆填写）     forceDisableDebugSwitch(); }
```

> **坑点 6**：混淆后的 debug 开关类名/字段名**必须按目标工程实际情况填写**，照抄我的占位符一定失效——这也是为什么它无法做成一个「零配置」的通用步骤。

### 决策 6：native 编译的两个细节

这两个坑小但致命，都是「编译能过、运行时崩」的类型：

```bash
# 坑 A：必须链接 log 与 pthread，否则 dlopen 报找不到符号、JNI 方法缺失 LOCAL_LDLIBS := -llog -pthread # 坑 B：strip 只能去本地符号，必须保留 .dynsym 里的 Java_* 导出 llvm-strip --strip-unneeded libshell.so   # 不要用 strip --strip-all
```

用 `--strip-all` 会把 JNI 自动注册依赖的动态符号一起干掉，结果就是运行时报 `No implementation found for ...`。

还有一个非技术坑：

> **签名证书一致性**：加固包必须用**原 release keystore** 重签，否则签名校验杀进程；换签名必须同步更新配置与 native 里的指纹。别问我是怎么知道的——我第一次打包用了 debug 签名，启动直接被自己写的校验杀掉。

* * *

## 五、验证：用对抗测试说话

![图6 对抗验证矩阵](images/img_007.webp) _图 6 · 对抗验证矩阵：五类攻击手段与实测防护结果，红=攻击被拦截，绿=防护生效_

| 对抗手段 | 防护机制 | 实测结果 |
| --- | --- | --- |
| 换证书重签安装 | native 签名校验（证书 SHA-256） | 进程被 SIGKILL，启动失败 |
| 改动图标 / 资源 / DEX | integrity.sha256 条目清单 | 进程被 SIGKILL，启动失败 |
| Frida / 注入 / 调试器 | TracerPid + maps + 端口检测 | 命中即杀进程 |
| 静态反编译 | 仅剩 2 个壳类，SO / H5 全加密 | 看不到业务代码与明文 SO |
| 3 进程 × 3 轮冷启动 | 真机回归（Android 10 / 16） | 0 崩溃，路由与 tab 正常 |

除了功能回归，我还做了三次冷启动的稳定性测试，覆盖两台主流厂商设备（Android 10 与 Android 16）。特别记录一个**高版本兼容细节**：

```csharp
hiddenapi: symbols unavailable on this Android (using reflection path)
```

Android 16 上隐藏 API 的 native 符号不可用，日志会打这行 warning。这是**无害降级**——反射兜底路径生效，ClassLoader 替换成功（自检 verified = true），三个进程全部正常。不要把它当成崩溃前的征兆去「修」。

* * *

## 六、关于安全检测：哪些是真的，哪些是误判

和第三方安全检测打交道时，我把「高风险项」分成两类：

**第一类是真实缺失**，值得认真解决：

-   「篡改 / 二次打包」「签名未校验」—— 用上面的完整性校验与签名校验可以真正解决（实测改资源或换证书重签后 App 起不来）。

**第二类是特征库误判**，需要如实沟通：

-   「SO 破解风险」—— 扫描器只扫 `lib` 目录下的明文 SO，看不到加密进 assets 的业务 SO；
-   「加固壳识别」—— 特征库只认主流厂商壳标记，自研壳即使真的加密了全部 SO，也可能因为「只剩一个明文壳 SO」被误判为「未加固」。

> **合规红线**：我**没有**去伪造 360 / 乐固等商业厂商的壳标识来骗过扫描器。这么做有商标与不正当竞争风险，也不符合测评真实性。对自研壳，如实说明加密范围即可——**真防护用真数据说话，不靠贴牌**。

* * *

## 七、能力边界（必须说清楚）

这是一套**落地式壳**，不是绝对安全，我把它能做什么、不能做什么列清楚：

| 能做到 | 做不到 / 需要评估 |
| --- | --- |
| 静态反编译看不到业务代码 | 解密后的 DEX / SO 写在 app 私有目录，root 可 dump |
| 抗重签名、抗资源篡改 | 密钥在 native 中，理论上可从 so 逆向提取 |
| 反调试 / 反注入（提高成本） | 隐藏 API 反射在新系统可能被进一步封禁，需随版本回归 |
| 组件化 / 多进程兼容 | 不含 VMP、不落地、强反调试等商用级强度 |

**什么时候该换成商业加固**：如果你的威胁模型里有「对抗专业逆向工程师」这一条，应该直接评估正规商业加固产品。自研落地式壳的定位是「**把门槛从‘会用 apktool’提高到‘需要动态调试’**」，它解决的是绝大多数自动化拆解和脚本小子的场景。

* * *

## 结尾

回到开头那句话：这套方案的价值不在「加密」这两个字，而在**六个工程决策背后对真实工程的尊重**——路由框架要兼容、多进程要加锁、替换失败要兜底、检测误判要如实沟通、能力边界要诚实标注。

如果这篇帮你少踩一个坑，点个收藏。想直接上手的话，工具在第八节有下载入口。下一篇我准备写\*\*「加固包在 Android 16 上的隐藏 API 降级路径」\*\*，把这次那行 warning 背后的机制讲透。
