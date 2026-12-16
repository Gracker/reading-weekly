> 原作见[原文](https://arxiv.org/abs/2604.14943v1)，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。全文中译由 AI 辅助完成，本书编者校订并重排图文；译稿原为 2026-07-01 的补译回填（deepseek-chat 生成），非 2026-04 原始归档；03-精读 为 2026-04 原件。

[Source page 1]
理解 Android API：官方列表、厂商定制与实际使用
王思南∗  张琪  李嘉诚
南方科技大学  香港科技大学  马里兰大学
中国广东深圳  中国香港特别行政区  美国马里兰州大学城
wangsn@mail.sustech.edu.cn  qzhangdh@cse.ust.hk  jiacli@umd.edu

魏莉莉  陶一达  刘业鹏∗†
麦吉尔大学  南方科技大学  南方科技大学

arXiv:2604.14943v1 [cs.SE] 2026年4月16日
加拿大魁北克省蒙特利尔  中国广东深圳  中国广东深圳
lili.wei@mcgill.ca  taoyd@sustech.edu.cn  liuyp1@sustech.edu.cn
摘要  CCS概念
Android 应用构建于抽象核心 Android 系统功能的 API 之上。这些 API 在随 Android 源代码或 SDK 分发的多个文件中被正式记录，我们统称为 Android API 列表（AAL）。先前的 Android 研究依赖于特定的 AAL，通常将其视为可互换的基准事实。然而，近期研究表明，不同的 AAL 可能导致截然不同的研究结果，引发了对基于 Android API 分析的有效性和可重复性的担忧。为解决此问题，我们首次对先前工作中广泛使用的四个官方 AAL 进行了深入的实证研究。我们系统地描述了它们的内容特征，并分析了它们随 Android 版本发布的演变过程。随后，我们对每个 AAL 中记录的 API 进行了细粒度比较，以揭示其底层的 API 包含策略和不一致性。为评估这些差异的实际影响，我们进一步检查了九个 Android 设备（包括原生 Android 和厂商定制系统）上的 API 可用性。最后，我们分析了 17,759 个真实世界 Android 应用（包括开源应用、商业应用和恶意软件）中的 API 使用情况，以量化 AAL 的选择如何影响实证 Android 研究。我们的结果表明，官方 AAL 既不稳定也不相互一致，并且它们之间的差异会显著影响研究结论。我们还观察到，厂商定制的 API 被普通应用积极使用，但现有研究在很大程度上忽视了它们。基于这些发现，我们讨论了它们对基于 Android API 的研究的影响，并提供了可操作的建议，以帮助研究人员更可靠地选择和解读 AAL。

* 王思南和刘烨庞隶属于南方科技大学可信自主系统研究院（RITAS）。

• 软件及其工程 → 开发框架和环境；软件库与仓库。

关键词
Android，Android API 列表，非 SDK 接口。

ACM 引用格式：
Sinan Wang, Qi Zhang, Jiacheng Li, Lili Wei, Yida Tao, and Yepang Liu. 2018.
Towards Understanding Android APIs: Official Lists, Vendor Customizations,
and Real-World Usage. 收录于：第30届软件工程评估与评价国际会议论文集（EASE 2026）。ACM，纽约，美国，12页。https://doi.org/XXXXXXX.XXXXXXX

1  引言
Android 框架提供了一组 API，这些 API 抽象了核心的 Android 系统功能和硬件特性，从而支持运行中的应用的功能。这些 Android API 简化了应用开发，但也带来了 API 兼容性问题 [50]。已有研究表明，那些易于变化的 Android API 会引发更多开发者的讨论 [35]，甚至威胁到应用的评分 [34]。在用户端，用户可能会发现某个特定应用只能在特定的 Android 版本或设备上运行，导致用户体验不佳。Android SDK [11] 提供了工具来减少开发者在这种情况下的维护工作。例如，AndroidX [29] 有助于维护 API 的向后兼容性。Lint [5] 是另一个 SDK 工具，它提供基于规则的代码异味扫描服务。它可以检测应用源代码中的某些 API 兼容性问题 [24, 48]。然而，Lint 的性能已被证明较弱 [23, 48, 50, 52]。
† 刘业鹏为通讯作者。这些兼容性问题引起了研究人员的关注。Wei等人[50]开发了FicFinder，这是一种通过API及其各自触发问题的上下文（即API-上下文对）来识别兼容性问题的工具。然而，FicFinder依赖于一组手动编写的API-上下文对，这限制了它在不断演化的Android生态系统中的实际可用性。后来，静态兼容性问题检测器大多包含一个独立的模块用于系统化地收集API。例如，CiD[31]包含一个API生命周期建模模块。它读取Android框架的源代码，并提取API的生命周期，用于基于API的问题检测。

[来源第2页]
EASE 2026，2026年6月9日至12日，英国苏格兰格拉斯哥 Wang等人
检测。IctApiFinder [22] 是另一个兼容性问题检测工具，它收集了 Android SDK 中 android.jar 文件内的所有 API，这些 API 包含在我们研究所涉及的四个捆绑的 AAL 中。为便于表述，我们根据它们的文件扩展名来分别指代，即：JAR 代表 android.jar，XML 代表 api-versions.xml，TXT 代表 current.txt，CSV 代表 hiddenapi-flags.csv。

我们不研究来自网络文档的 API，因为如 [28] 所指出的，这些文档可能存在不准确性。我们也不将 Android 源代码视为独立的 AAL。相反，在调查所研究 AAL 的正确性时，我们将其作为可靠的参考依据。

2.2 API 定义

Android 框架 API 是用 Java 编写的，这意味着它们要么是某些 Java 类的字段，要么是方法。因此，我们将 API 视为这三种类型的 Java 语言构造。为了唯一标识一个 Java API，我们遵循 Java 反射 [33] 在检索类及其成员时的做法。具体来说，我们通过 `full_class_name`（即完全限定名）来标识一个类，它由类的包名和短名称组成。

类中的字段由一对字符串表示：

⟨full_class_name, field_name⟩

方法可以通过一个三元组字符串唯一标识：

⟨full_class_name, method_name, parameter_list⟩

其中最后一项是方法形式参数类型的字符串列表（可能为空）。

使用这种表示法，构造函数可以被表示为具有特殊名称 "<init>" [2] 的方法。值得注意的是，我们的表示法充分包含了嵌套类及其成员。
Android 平台，以及它们之间的区别。另请注意，回调是控制权反转给应用框架的特殊方法 [23]，因此我们的表示法无需额外适配即可涵盖它们。

我们进一步在九台真实 Android 设备上探索了 API 的存在情况，并在 17,759 个真实 Android 应用中研究了 API 的使用情况。我们的研究揭示了四个官方 AAL 之间的 API 不稳定性和不一致性，以及它们对 Android 生态系统的影响。我们的研究揭示了以下关键发现：
(1) AAL 表现出显著的不一致性，在所有被调查的 AAL 中，只有少数（约 10%）API 是共有的。
(2) AAL 可能包含大量合成 API，这些 API 出现在某些 AAL 中，但在 Android 源代码或真实 Android 设备上并不存在。
(3) 没有任何一个 AAL 能完整记录所有 API，尤其是非 SDK 接口和厂商定制 API。
(4) AAL 的 API 包含策略不稳定，会在平台演进过程中发生变化。

我们还强调了在 Android API 背景下，特别是针对非 SDK API 和厂商定制 API 的研究机会。为支持后续工作，我们在 https://github.com/sqlab-sustech/AAL-artifacts 上发布了所有研究工件，包括 AAL 数据集、工具源代码和实验结果。

2 Android API 列表

2.1 研究范围

表 1 列出了近期依赖特定 Android API 知识的研究工作。在所列论文中，有五篇直接使用了来自 Android 源代码的捆绑 Android API 列表。


![表 1](articles/a52/images/a52-009.png)


[源页面 3]

理解 Android API：官方列表、厂商定制与实际使用 EASE 2026，2026 年 6 月 9-12 日，英国格拉斯哥

表 1：与 Android API 相关的工具或研究，以及它们获取 API 知识的方式

2.3 JAR 列表

package android.app;

import android.content.ContextWrapper;

public class Service extends ContextWrapper {
    public static final int START_STICKY = 1;
    // 其他 API 字段...

    @Deprecated
    public final void stopForeground(boolean removeNotification) {
        throw new RuntimeException("Stub!");
    }

    public final void stopSelf() {
        throw new RuntimeException("Stub!");
    }
    // 其他 API 方法...
}

图 1：android.jar 文件中的反编译代码片段


![图 1](articles/a52/images/a52-001.png)


android.jar 文件是 Android SDK 的重要组成部分。它可以通过 SDK Manager 工具 [11] 下载，或通过 Android 源代码中的 sdk 目标构建。该文件包含一组定义了 Android 框架 API 的已编译 Java 类和资源。
工具/研究 年份 研究主题 依赖的API知识 AAL
PSDroid [54] 2023 API兼容性问题检测 Android源码中的current.txt文件 TXT
ACID [40] 2023 API兼容性问题检测 API差异报告 -
APIMatchmaker [57] 2022 API推荐 解析Android源码中具有生命周期的API -
Yang等人 [55] 2022 非SDK接口的实证研究 Android源码中的hiddenapi-flags.csv文件 CSV
A3 [28] 2020 API迁移 API文档、Android源码 -
RAPID [53] 2020 API兼容性问题检测 Android SDK中的api-versions.xml文件 XML
AppEvolve [21] 2019 API迁移 API差异报告 -
IctApiFinder [22] 2018 API兼容性问题检测 Android SDK中的android.jar文件 JAR
CiD [31] 2018 API兼容性问题检测 解析Android源码中具有生命周期的API -
CDA [32] 2018 废弃API的实证研究 解析Android源码中所有废弃API -
Li等人 [30] 2016 不可访问API的实证研究 解析Android源码中所有隐藏/内部API -
McDonnell等人 [42] 2013 API演化的实证研究 Android SDK中的api-versions.xml文件 XML
特定 API 级别下的 Android 应用框架。通过链接此文件，开发者可以访问 Android 框架类、字段和方法。这使他们能够编写利用平台特性（如电话或定位服务）的 Java 代码。值得注意的是，此文件不包含 API 方法的实际实现。其实际实现位于运行设备中。图 1 展示了 API 级别 33 下 android.jar 中的 Service 类，该类包含一个整型常量字段和两个方法桩。

2.3.1 API 提取。我们使用 Soot [27] 加载 android.jar 文件中的所有类。然后，对于每个成功加载的类，我们遍历其字段和方法列表，以获取所有声明的 API。我们还提取了没有声明成员的类，例如 Serializable 接口。值得一提的是，我们不区分抽象类、接口、枚举类或注解声明。它们都可以被视为 Java 类的某些特殊形式，而其概念上的差异不会影响我们的研究结果。

2.4 XML 列表

支持快速查找特定 API 级别下 API 的状态（例如，可用、已弃用）。图 2 展示了此文件的一个片段，其中显示了与图 1 相同的 API 信息。然而，它提供了更多关于 API 生命周期的信息，例如 API 何时被弃用。值得注意的是，此文件还包含已移除的 API，通过其 XML 元素上的 removed 属性来指示。这使得 Lint 能够确定 API 的生命周期。


![图 2](articles/a52/images/a52-002.png)


2.4.1 API 提取。我们直接解析 api-versions.xml 文件以提取所有声明的 API。具体来说，我们丢弃了具有 removed 属性的元素，因为我们关注的是特定 API 级别下可用的 API。

2.5 TXT 列表

package android.content {
  public abstract class Context {
    // 构造函数
    ctor public Context();
    // API 方法...
    method public final String getString(int,java.lang.Object...);
    method public final <T> T getSystemService(Class<T>);
    method public abstract String getSystemServiceName(Class<?>);
    // API 字段...
    field public static final int MODE_WORLD_READABLE = 1; // 0x1
    field public static final String WINDOW_SERVICE = "window";
  }
}
<field name="START_STICKY" since="5"/>  
图 3：current.txt 文件中的一个简化类条目  
  <!−− 其他 API 字段... −−>  
</class>  
  TXT 列表指的是 Android [13] 中的 current.txt 文件。一旦 API 发生变更并触发了 update-api 构建目标 [3]，该文件会自动更新。PSDroid [54] 利用此文件构建了一个 API 生命周期数据库，记录 API 何时被添加到 Android 框架以及何时被弃用。


![图 3](articles/a52/images/a52-003.png)


  api-versions.xml 文件也捆绑在 Android SDK 中。它是在构建 SDK 时与 android.jar 文件一起生成的。通过引用此文件，可以确定某个 API 的最小和最大 API 级别。这些信息对于确保应用与所需 Android 版本范围兼容非常重要。Lint 利用此文件构建了一个数据库。

[来源页 4]  
EASE 2026，2026 年 6 月 9–12 日，英国格拉斯哥  
Wang 等人  

  package Id {  𝝓 [𝑡]，当前类名 𝜽 [𝑡]，以及一个泛型类型绑定映射 𝛀 ⊂ {⟨GenericType ↦→ Type⟩ ∗ }。  
  𝝓 −→𝑡 𝝓 [𝑡 { Id]  （规则 1，包定义）  
  解析器如图 4 所示。在规则 1 中，动作 𝝓 [𝑡 { Id] 保存当前包名 Id。在规则 2 中，C ∪ {⟨𝝓 [𝑡].𝜽 [𝑡]⟩}  
  表示将当前包名和类名用点号 "." 连接，并将其添加到类集合中。类似地，规则 3 和 4 提取当前类中的成员字段和方法。规则 5 和 6 指定了泛型类型的语义动作：为有界泛型类型（规则 5.1）创建映射 ⟨Param ↦→ Type⟩ 到 𝛀 中，或者为无界泛型类型（规则 5.2）将类转换为 Object。当遇到类型参数时，解析器会将其转换为对应的绑定类型名称（规则 6）。


![图 4](articles/a52/images/a52-004.png)


2.6  CSV 列表  

  Landroid/content/Context;−>MODE_WORLD_READABLE:I,public−api,sdk  
  Landroid/content/Context;−>canStartActivityForResult()Z,max−  
  ↩→ target−r  
  Landroid/content/Context;−>destroy()V,blocked  
  Landroid/content/Context;−>getString(I[Ljava/lang/Object;)Ljava/  
  ↩→ lang/String;,public−api,sdk  
  Landroid/content/Context;−>getSystemService(Ljava/lang/Class;)  
  ↩→ Ljava/lang/Object;,public−api,sdk  

TXT 列表与其他 AAL 的一个主要区别在于，该文件记录了源码级别的 API 签名。这种格式保留了在前端语言特性，这些特性在字节码中会被擦除，例如泛型类型或可变参数（即 vararg）。源码级别的签名有助于开发者更好地理解 API。
图 5：hiddenapi-flags.csv 文件中的示例行


![图 5](articles/a52/images/a52-005.png)


参数 𝛀 −→𝑡 𝛀 ∪ {⟨参数 ↦→ "java.lang.Object"⟩}
（规则 5.2，无界泛型类型） 从 Android 9 开始，一系列被称为非 SDK 接口的 API 在普通 Android 应用中的使用受到限制 [6]。它们
Id[.Id'] ∗ [.Id'] ∗ = 𝜖 由 Android 系统内部使用，并且可能在没有通知的情况下发生变化。
（如果 ∃.Ω[𝑖𝑑] 则 Ω[Id] 否则 Id）{ Id  Android 提供了一个静态检查工具 veridex [7]，
（规则 6，泛型类型名称） 用于扫描 Android 应用中的非 SDK 接口使用情况。它需要
一个 CSV 文件 hiddenapi-flags.csv，其中列出了 API 及其
图 4：解析 TXT 列表文件 阻止策略（例如，公开、条件阻止）。
图 5 显示了该 CSV 文件的一个片段。每一行对应一个特定的方法或字段，即一个 API。与每个 API 关联的标签指定了其阻止策略。例如，第一行
API 的底层语义。然而，这些签名可能与 Android 字节码中引用的签名不同。
指示字段 MODE_WORLD_READABLE 是公开的。第二行
图 3 显示了 API 级别 33 时 current.txt 文件中的一个类条目示例。该文件采用一种特殊的上下文无关文法编写，
表明 API 方法 canStartActivityForResult() 只能在 Android 11（代号 red velvet cake）及以下版本中使用。
其中每个类有多个部分：其构造函数、方法、字段等。在图 3 中，方法 getString 有一个可变参数
第三行表示 API Context.destroy() 在任何版本中都不能被调用。需要注意的是，该文件仅包含字节码级别的签名，这与图 3 中展示的 TXT 列表不同。
参数 Object...，在编译时会被转换为 Object[]。接下来的两个方法分别有一个类型参数 T 和一个无界通配符泛型类型参数。编译后，泛型类型被替换为 Object，类型参数被擦除。然后它们的方法声明变为：
2.6.1 API 提取。在 CSV 文件中，每一行都是方法或字段的 JNI 签名。我们从签名中提取了它们的声明类，以获取 CSV 列表中的 API 类。另外需要注意的是，在 Android 9（API 级别 28）中，非 SDK 接口是在多个非 CSV 文件中声明的。我们简单地合并所有文件，以获得该 Android 版本的 CSV 列表。
String getString(int, Object[])
Object getSystemService(Class)
String getSystemServiceName(Class)
CSV 列表与其他 AAL 之间的一个主要区别是，前者包含了构建 Android SDK 期间所有已编译的类。因此，CSV 列表涉及从高级 Java 语言特性合成而来的类或方法。例如，匿名类和 lambda 表达式是两种帮助开发者编写简洁源代码的前端 Java 表达式。在编译期间，它们会被合成为某些类或方法。
PSDroid 对其提取的 API 采用了这种转换，因此它们的数据库可用于分析 Android 字节码中的 API 使用情况。
2.5.1 API 提取。TXT 列表采用一种特殊的文法编写，其中包含许多源代码级别的语言特性。遵循第 2.2 节中的 API 定义，我们实现了一个解析器来收集三组 API：类 C、字段 F 和方法 M。该解析器
也操作三个状态变量：当前包名。这些合成 API 在 Java 字节码中被隐式调用，

[来源页 5]
理解 Android API：官方列表、厂商定制与实际使用  EASE 2026, 2026年6月9–12日, 英国苏格兰格拉斯哥
**研究问题1：AAL 人口统计特征**  
数据见表2。每一行对应给定 API 级别的发布分支名称，以及四个 AAL 中三种 API 类型（JAR、XML）的数量。  
表2显示，在 Android 平台演进过程中，API 数量总体呈增长趋势。对于 CSV 列表，在 API 级别 29 时，三种 API 的数量均增长了一倍以上。这是因为在 API 级别 28 时，CSV 列表仅包含三个限制级别下的被屏蔽 API。然而，从 API 级别 29 开始，该列表被扩展为包含整个 Android 框架代码库生成的所有字节码，包括公共 API 和白名单系统 API 等。因此，列表中包含的 API 数量显著增加。请注意，CSV 列表包含的 API 数量远多于其他列表。我们将在研究问题2中进一步探究其原因。  
然而，对于 API 级别 31 的 TXT 列表，类数量减少了 33.9%（= (4742 − 3132)/4742），同时字段和方法数量也显著下降。与此同时，其他 AAL 的 API 数量仍在增加。这一观察结果表明，TXT 列表中 API 数量的减少可能并非源于 Android 框架中 API 的移除。表3显示了 TXT 列表中新增/移除的 API 数量（通过成对集合差计算）。在 API 级别 31，TXT 列表中有 1,807 个类、6,040 个字段和 15,688 个方法被移除。此外，6,038 个（99.97%）被移除的字段和 15,682 个（99.96%）被移除的方法来自这些被移除的类。根据它们的包名，我们对这 1,807 个类进行了聚合，发现其中 78.1% 来自 JDK（位于 `java.*` 或 `javax.*` 包下）或第三方包（位于 `org.*` 下）。这意味着，在 API 级别 31，大多数非 Android 包已从 TXT 列表中移除，导致其包含的 API 数量显著下降。


![表 2](articles/a52/images/a52-010.png)



![表 3](articles/a52/images/a52-011.png)


**发现1：** 对于所研究的 AAL，API 包含规则在 Android 平台演进过程中可能发生变化。因此，AAL 中的 API 数量可能会出现显著增加或减少。

**研究问题2：AAL 不一致性**  
出于向后兼容的目的，Android API 的移除是...

**研究问题3：API 存在性**  
**研究问题4：API 使用情况**  
图6：我们实证研究的研究问题


![图 6](articles/a52/images/a52-006.png)


永远不会被 Android 应用使用。为了过滤掉这些 API，我们采用了一些启发式规则。例如，合成 API 通常遵循某些命名模式（例如，后缀 `Lambda\d+`），这可用于快速识别它们。我们还排除了合成类初始化方法 [2]，这些方法具有特殊的方法名 `<clinit>`。平均而言，这些合成 API 占 CSV 列表中 API 的 8.7%。

## 3 实证研究
### 3.1 研究问题
本研究聚焦于四个 AAL 的完整性和正确性。为了更深入地理解，我们还研究了真实 Android 设备上的 API 存在性以及真实世界 Android 应用中的 API 使用情况。为了指导我们的研究，我们提出了以下研究问题（图6）：
*   **研究问题1（AAL 人口统计特征）：** 四个 AAL 中各有多少 API？它们在 Android 平台演进过程中如何变化？
*   **研究问题2（AAL 不一致性）：** 四个 AAL 中包含的 API 之间存在哪些差异？
*   **研究问题3（API 存在性）：** AAL 中的 API 是否真实存在于真实的 Android 设备上？
*   **研究问题4（API 使用情况）：** AAL 中的哪些 API 被真实世界的 Android 应用普遍使用？
在后续部分，我们将详细解释我们为研究每个研究问题所采取的方法，并深入讨论在此过程中获得的发现。表3也支持了这一点，例如，新增的API通常多于移除的API。然而，事实证明，从AAL中移除的API可能仍然存在。

以从TXT中API级别32到33移除的569个方法（表3中最后一个单元格）为例。对于每个方法，我们搜索了Android代码库中API级别32和33的代码，并比较了其在两个版本中的存在状态。其中，547个（96.1%）方法确实从代码库中被移除。对于剩余的22个方法，其中四个被标记了@removed注解并成为了非SDK接口，而另外18个在API级别32或33中均不存在。前一种情况的一个例子是WebSettings.setAppCacheMaxSize(long)，它在API级别32中被标记为弃用，随后在API级别33的Javadoc字符串中被标注了@removed。我们通过Java反射在运行Android 13的Pixel 3 XL设备上成功调用了此方法。这表明，从AAL中移除的API仍然可以被应用访问，这对基于API的兼容性问题检测器构成了正确性挑战。

**发现2：从AAL中移除的API可能仍然存在于Android源代码或运行时中。**

[来源页6]
EASE 2026, 2026年6月9-12日, 英国格拉斯哥, Wang 等人

**表2：每个AAL中的Java API数量**

| 分支名称 | API | #类 | | | | #字段 | | | | #方法 | | | |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| | | JAR | XML | TXT | CSV | JAR | XML | TXT | CSV | JAR | XML | TXT | CSV |
| pie-release | 28 | 4,332 | 4,332 | 4,330 | 10,465 | 22,395 | 22,395 | 22,389 | 70,742 | 44,014 | 35,144 | 38,772 | 63,361 |
| android10-release | 29 | 4,530 | 4,526 | 4,526 | 20,013 | 23,396 | 23,396 | 23,396 | 144,518 | : | 46,242 | 36,931 | 40,389 | 205,333 | : |
| android11-release | 30 | 4,746 | 4,831 | 4,742 | 22,407 | 25,144 | 25,175 | 25,144 | 155,610 | 48,101 | 38,888 | 41,988 | 228,343 |
| android12-release | 31 | 5,069 | 5,127 | 3,133 | : | 26,661 | 26,492 | 26,512 | 20,254 | : | 179,158 | 50,508 | 40,578 | 27,635 | : | 262,447 |
| android12L-release | 32 | 5,075 | 5,133 | 3,139 | 26,847 | 26,545 | 26,565 | 20,307 | 180,796 | 50,550 | 40,603 | 27,662 | 264,074 |
| android13-release | 33 | 5,276 | 5,334 | 3,197 | 28,906 | 27,868 | 27,888 | 20,669 | 193,357 | 52,716 | 42,371 | 28,178 | 281,872 |
符号: 表示API数量相比上一API级别减少， 表示增加超过两倍。
表3：TXT列表中API数量的变化

| 类 | 字段 | 方法 |
|---|---|---|
| + | − | + | − | + | − |
| 28 → 29 | 196 | 0 | 1,028 | 21 | 2,009 | 392 |
| 29 → 30 | 216 | 0 | 1,756 | 8 | 1,599 | 0 |
| 30 → 31 | 198 | 1,807 | 1,150 | 6,040 | 1,335 | 15,688 |
| 31 → 32 | 6 | 0 | 53 | 0 | 27 | 0 |
| 32 → 33 | 128 | 70 | 980 | 618 | 1,085 | 569 |

图7：各AAL（API级别33）之间的API差异
Android 1.0 [12] 中的 API 位于 `org.apache.http.*` 包下。
上述发现表明，AAL 中声明的 API 与开发者实际可用的 API 之间可能存在差异。
其余 11 个类是 Khronos OpenGL 接口 [15]，位于 `javax.microedition.khronos.*` 包下。
为了更深入地理解这一情况，我们探究了四种 AAL 之间的差异（RQ2），并评估了它们在真实设备上的存在情况（RQ3）。最后，我们估算了这些 AAL 对真实应用中 API 使用情况的覆盖程度（RQ4）。


![图 7](articles/a52/images/a52-007.png)


**发现 3：** 在 API 级别 33 上，所有四种 AAL 共有的 Java API 仅占约 10%。

图 7 显示，CSV 列表包含大量独有的 API。具体而言，在四种 AAL 中，有 23,694/29,032 = 81.6% 的类、85.6% 的字段和 81.3% 的方法是 CSV 列表独有的。此外，我们发现 134,062（80.7%）的独有字段和 204,467（88.9%）的独有方法属于这 23,694 个类。这一结果表明，CSV 列表中的大部分 API 来自仅在该列表中出现的类。

为了理解这些独有类的特征，由于缺乏明确的分类规则，我们对它们进行了人工检查。具体来说，从总共 23,694 个类中，随机抽取了 379 个类作为样本，以达到 95% 的置信水平和 5% 的误差范围 [49]。对于每个被检查的类，一位作者在 Android 代码搜索网站¹ 上搜索它，并收集该类的所有特征（例如，访问级别、特殊注解）。然后，作者确定了该类仅出现在 CSV 列表中的主要原因。例如，一个类可能同时是私有的和废弃的，我们认为前者是主要原因，因为废弃的 API 也可能出现在其他三种 AAL 中。一位作者执行了这一过程，另一位作者验证了结果。如果出现分歧，他们会回溯到源代码进行讨论，直到达成共识。最终

3.4 RQ2：AAL 不一致性
表 2 显示，即使在相同的 API 级别上，不同的 AAL 在其包含的 API 数量上也表现出巨大差异。例如，在 API 级别 33 上，CSV 列表中的类数量是 TXT 列表中的九倍。此外，与 CSV 列表相比，其他三种 AAL 包含的 API 数量明显更少。RQ2 旨在从定性和定量角度分析 AAL 之间的差异。

图 7 可视化了四种 AAL 在 API 级别 33 上的差异。例如，图 7a 显示，在四种 AAL 声明的 29,032 个类中，只有 3,177 个（10.9%）类被所有列表包含。对于字段和方法，这一比例分别为 10.5% 和 9.1%。XML 列表有 62 个类不存在于其他三种 AAL 中，40 个类仅出现在 XML 列表和 JAR 列表中，依此类推。通过将椭圆中的所有数字相加，可以轻松验证数据，从而得到表 2 最后一行中相应 API 的数量（例如，对于 CSV 类，3,177 + 2,035 + 23,694 = 28,906）。

四种 AAL 之间只有少数 API 是共有的。20,331 个共有字段和 25,815 个共有方法都来自这 3,177 个共有类。在这些类中，有 3,153 个（99.2%）位于 `android.*` 命名空间中。这些类提供了基础
表 4 展示了 Android 应用所依赖的系统级功能（如应用组件、UI 控件、电话功能、网络管理等）对应的 API 类结果。样本中存在三类独占类：


![表 4](articles/a52/images/a52-012.png)


这些共享 API 是 Android 的核心 API。其余 13 个类则源自 Apache HttpClient 4.0 的重打包。

1  https://cs.android.com/

[第 13 页]

《理解 Android API：官方列表、厂商定制与实际使用》  EASE 2026, 2026年6月9–12日, 英国格拉斯哥

表 4：CSV 列表中 379 个独占类的分类
带有 @hide 注解的类：74 个  
带有 @removed 注解的类：2 个  
从公开 API 中故意隐藏的类：151 个  
非公开访问级别的类：17 个  
内部 Android 包中的类：58 个  
来自 .aidl 文件的类：90 个  
来自其他编程语言编译的类：115 个  
来自 .proto 文件的类：16 个  
图 8：从 ZipConstants 内联的字段说明  
来自 C/C++ 头文件的类：8 个  
来自 .sysprop 文件的类：1 个  
从其他 Java 库重新打包的类：113 个  
来自 JDK 的类：32 个  
来自第三方库的类：81 个  


![图 8](articles/a52/images/a52-008.png)


换句话说，这些类没有字段或方法成员，因此无法在 CSV 列表中显示。  
对于 CSV 未覆盖的字段和方法，我们比较了它们的 API 签名和源代码，发现这些成员被内联到了具体类中，而它们的抽象超类在 AAL 中被隐藏了。图 8 展示了这样一个例子。类 ZipInputStream（以及 ZipOutputStream、ZipEntry 等）实现了接口 ZipConstants，该接口包含多个常量字段。CSV 列表也将这些字段声明为 ZipConstants 的成员。然而，在 JAR 和 XML 中，这些字段被内联到了实现该接口的具体类中，如红色箭头所示。因此，在这些 AAL 中，这些常量字段成为了子类的成员。与字段类似，内联的方法也无法被 CSV 覆盖。

发现 6：空类无法在 CSV 列表中表示。某些字段和方法被内联到了具体类中，这也阻止了它们被包含在 CSV 列表中。

由于篇幅限制，本文仅展示了 API 级别 33 的结果。然而，我们在其他 API 级别也观察到了类似的发现。完整结果可在我们发布的数据集中找到。

3.5  RQ3：API 存在性  
3.5.1 方法。为了研究真实 Android 设备中的 API 存在性，我们开发了一个 Android 应用 AAL-Reflector。它接受对应运行时版本的 AAL，并尝试使用直接 Java 反射 [33] 访问其 API。这意味着 AAL-Reflector 仅检索类中显式定义的 API，而不搜索继承的成员。
独占类 936 个，独占方法 936 个。经检查，这些 API 继承自其父类。如果某个 AAL API 无法通过反射获取，
我们确认这四个类均为注解定义。在独占方法中，有 866 个是 Java 编译器生成的默认构造方法，AAL-Reflector 会将其视为不存在的 API。
这些方法在源代码中并不存在。其余 70 个方法是从 JAR 列表中的超类内联而来的。AAL-Reflector 还会统计非 AAL 字段和方法的数量。
例如，70 个独占方法中有 49 个属于 JAR 中的 RecordingCanvas 类，而该类中并未定义任何方法。此处，“非 AAL 字段”指那些通过反射 API `Class.getDeclaredFields()` 列出，
相反，这些方法定义在其超类 Canvas 中。另一个类似案例将在图 8 中展示。但未出现在四个 AAL 中的字段。类似地，非 AAL 方法也会被统计。
为了找到非 AAL API，我们仅使用四个 AAL 中的类，而不搜索“非 AAL 类”。这是因为
**发现 5：** 测试模块贡献了 XML 中所有的独占 API，而 JAR 中的独占方法要么是默认构造方法，要么是从超类内联的方法。Java 类加载是按需进行的，无法在没有先验知识（如 Java 包名）或访问系统镜像（需要 root 设备）的情况下枚举所有可加载的类 [1]。

尽管 CSV 列表包含大量 API，但它无法覆盖所有 API。例如，有 40 个类仅出现在 JAR 和 XML 列表中；有 20 个类被其他三个 AAL 共享。**3.5.2 设备池。** 我们在多台 Android 设备上运行 AAL-Reflector。
它们的共同特点是，这些类都是空类。具体来说，我们拥有六台搭载定制操作系统的物理设备，涵盖三个 Android 版本。
对于每个可用的 Android 版本，我们还创建了一个运行对应原生 Android 镜像的虚拟设备。在研究 RQ3 时，总共使用了九台 Android 设备。

[来源页 14]
EASE 2026, 2026年6月9-12日, 英国苏格兰格拉斯哥 Wang 等人

**表 5：Android 设备上不存在的 API 数量（通过直接 Java 反射获取）**


![表 5](articles/a52/images/a52-013.png)


| 字段 | 方法 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **设备** | **系统** | **API** | **JAR** | **XML** | **TXT** | **CSV** | **非 AAL†** | **JAR** | **XML** | **TXT** | **CSV** | **非 AAL†** |
| Redmi Note 10 | MIUI 12.0.3 | 30 | 655 | 673 | 655 | 106 | 559/1,116 | 767 | 375 | 31 | 279 | 1,007/1,419 |
| Samsung Galaxy A50s | One UI 3.1 | 30 | 655 | 673 | 655 | 108 | 7,622/12,657 | 767 | 375 | 31 | 311 | 8,519/10,525 |
| 虚拟设备 | 原生 Android | 30 | 655 | 673 | 655 | 85 | 81/195 | 767 | 375 | 31 | 209 | 189/281 |
| Redmi 10X | MIUI 13.0.1 | 31 | 655 | 675 | 334 | 17 | 470/878 | 903 | 386 | 13 | 59 | 1,003/1,227 |
| vivo Y33s | OriginOS ocean | 31 | 655 | 675 | 334 | 58 | 1,283/2,951 | 903 | 386 | 13 | 72 | 3,392/3,931 |
| 虚拟设备 | 原生 Android | 31 | 655 | 675 | 334 | 4 | 7/10 | 903 | 386 | 13 | 3 | 9/14 |
| Redmi Note 12 | MIUI 14.0.1 | 33 | 659 | 679 | 338 | 57 | 634/1,378 | 961 | 392 | 19 | 1,776 | 2,869/3,184 |
| Samsung Galaxy A53 | One UI 5.1 | 33 | 659 | 679 | 338 | 255 | 7,613/12,458 | 961 | 392 | 19 | 813 | 8,756/11,009 |
| 虚拟设备 | 原生 Android | 33 | 659 | 679 | 338 | 235 | 406/572 | 961 | 392 | 19 | 784 | 537/669 |
| † “非 AAL” 指存在于设备但未出现在所有 AAL 中的 API。条目 x/y 表示有 x 个公共 API，总共 y 个 API。 |
3.5.3 结果。表5列出了我们的设备以及在其上运行AAL-Reflector的结果。每个AAL下的数字表示该AAL中包含但未能在设备上反映出的API数量。此外，“non-AAL”一列分别显示了非AAL字段或方法（第3.5.1节）的数量，分别针对公共API和所有API。

表5显示，对于相同API级别的Android设备，JAR、XML和TXT的API存在状态是一致的。例如，所有Android 11设备都缺少JAR列表中声明的655个字段和767个方法，无论它们是定制系统还是原生Android。有趣的是，它们不存在的API正是CSV列表未覆盖的那些。以API级别33的JAR字段为例。表5显示，JAR列表中有659个字段被声明，但在所有Android 13设备上都无法检索到。值得注意的是，659 = 321 + 338，这恰好是CSV列表未包含的JAR字段数量（图7b）。相同的情况也适用于XML和TXT中不存在的API。这并不令人惊讶。我们已经指出，这些API要么来自测试框架（发现5），要么被内联到AAL中的具体类（发现6）。它们不一定代表Android设备中的实际API。

另一方面，只有少数CSV API在设备上缺失。例如，API级别33有281K个CSV方法（表2），其中只有784个（0.28%）在原生Android 13系统中不存在。定制系统比原生Android缺少更多的CSV方法。此外，定制系统上不存在的CSV API之间没有显著的重叠。两台定制的Android 13设备分别有57个和255个CSV字段不在其系统映像中。然而，其中只有7个是共同的。类似地，只有41个不存在的CSV方法是共享的。

大多数设备具有公共访问级别。然而，对于这些非AAL API，在开放网络上没有公开文档。事实上，这些API大多由设备制造商应用在相应系统上使用[4]。例如，三星Galaxy A53中有一个非AAL方法 `Looper.isPerfLogEnable()`。我们发现当用户遇到连接问题时，它会引发空指针异常[8]。

**发现8：** 定制的Android设备广泛在Android框架类中定义自己的Java API。其中大多数具有公共访问级别。

3.6 RQ4：API使用情况
3.6.1 方法。我们实现了一个工具APK-Analyzer，用于分析应用（即APK文件）中的API使用情况。该工具集成了Soot [27]和veridex [7]，并执行过程内流不敏感分析。具体来说，它扫描方法体以收集应用类中的三种API调用点：

(1) **直接API调用**：通过FieldRef或InvokeExpr Jimple表达式引用API；
(2) **额外API调用**：使用Android包下的但不在四个AAL中任何一个中的API；
(3) **反射API调用**：通过Java反射调用API。这里我们直接解析veridex的输出并过滤出我们想要的API使用情况。

对类型(2)和(3)的分析使我们能够恢复AAL列表之外更多被使用的API。另请注意，由于JDK类（例如泛型集合）可能被AAL包含，APK-Analyzer会将其从输出中丢弃，因为它们不在我们的关注范围内。
3.6.2 应用数据集。我们从三个数据源收集了APK文件，
两个设备均如此。由于大多数 CSV API 被声明为非 SDK 接口，这表明定制系统可以在保持核心 Android API 一致的前提下修改这些受限 API。

**发现 7：** CSV API 在不同 Android 系统中的存在性存在差异。

非 AAL API 存在于真实设备上，但在四个 AAL 中均无法找到。定制设备比原生 Android 设备包含更多此类 API。此外，表 5 显示：

[第 15 页来源]
理解 Android API：官方列表、厂商定制与实际使用  EASE 2026, 2026年6月9–12日, 英国格拉斯哥


**表 6：应用数据集中的 Android API 使用情况** 与我们在 RQ3（表 5）中实验设备上发现的非 AAL API 存在交集。结果，我们在 F-Droid 应用中发现了 3 个非 AAL API 的调用点，在 Google Play 应用中发现了 78 个调用点。例如，开源应用 App Manager [14] 利用字段 `MIUI_OP_START` 来检查 MIUI 系统上是否允许执行文件操作。


![表 6](articles/a52/images/a52-014.png)


| 数据集 | #APK | 直接调用 #API | #APK | 额外调用 #API | #APK | 反射调用 #API | #APK |
|--------|------|---------------|------|---------------|------|---------------|------|
| F-Droid | 4,046 | 24,973 | 4,046 | 128,233 | 3,332 | 487 | 1,601 |
| Google Play | 12,968 | 28,200 | 12,968 | 712,932 | 12,719 | 1,556 | 11,609 |
| 恶意软件 | 745 | 11,854 | 745 | 12,129 | 629 | 230 | 360 |

“#API”表示所有被使用的 API（即字段加方法）；“#APK”表示使用特定 API 调用的 APK 数量。

**发现 10：** 额外 API 调用主要用于 Support 和 AndroidX API。来自 F-Droid 和 Google Play 的应用也包含对厂商定制 API 的使用。

每个数据集代表一种典型的 Android 应用类型，分别是：
- **开源应用：** F-Droid 是一个开源应用目录，已被广泛用于 Android 相关研究 [48]。我们从 F-Droid 下载了全部 4,090 个可用应用。
- **商业应用：** Google Play 包含数百万商业 Android 应用 [18]。为确保代表性，我们仅收集了 AppBrain² 索引的 32 个类别中排名前 500 的应用。最终下载了 15,334 个 Google Play 应用。

² https://www.appbrain.com/apps/popular
在我们收集的应用中，1601 个（39.6%）F-Droid 应用包含反射调用。这一比例低于 Google Play 应用（89.5%）和恶意软件（48.3%）。通过与 CSV 文件对比，我们发现 F-Droid 中仅有 12 个反射调用 API 是公开的，而在 Google Play 应用和恶意软件中，这一数字分别为 35 和 11。这表明，现实世界应用中的大多数反射 API 调用都针对非 SDK 接口（即非公开 API）。

• Android 恶意软件。恶意软件可能表现出与正常应用不同的可区分的 API 使用模式[47]。这里我们直接使用了 Cao 等人[18]收集的 1238 个恶意应用样本。

对于收集到的应用，我们丢弃了那些未调用 Android API 或无法被 AAL-Analyzer 分析的应用（例如，混淆后的 APK[41]）。排除应用后，剩余 4046 个开源应用、12968 个商业应用和 745 个恶意应用。总计 17759 个真实 Android 应用构成了我们的实验数据集。

发现 11：商业应用和恶意软件比开源应用更倾向于使用反射调用来访问非 SDK 接口。

3.6.3 结果。表 6 展示了总体 API 使用情况，分为三类 API 调用。例如，在 4046 个 F-Droid 应用中，所有应用都直接调用了四个 AAL 中的 API，总共使用了 24973 个 API（字段和方法）。其中只有 1601 个应用使用反射调用了总共 487 个 API，等等。

所有应用都涉及直接 API 调用，这意味着每个应用至少调用了一个 AAL 包含的 API（字段或方法）。此外，我们发现大多数直接调用的 API 是四个 AAL 共享的。以 F-Droid 为例，其中使用了 24973 个 AAL API（3291 个字段和 21682 个方法）。其中，1738 个（52.8%）字段和 15825 个（73.0%）方法出现在所有四个 AAL 中。同时，1537 个（46.7%）字段和 3926 个（18.1%）方法仅出现在 CSV 中。除此之外，F-Droid 应用还调用了 6 个仅 JAR 和 27 个仅 XML 的方法。值得注意的是，JAR 中的内联成员（发现 5）被真实应用所使用。从字节码访问内联成员是有效的，因为它们的访问可以在运行时动态分发。然而，如果静态分析器不涉及这些内联成员（即 CSV），这也会给它们解析依赖 AAL 中的实际 API 带来挑战。Google Play 应用的结果与 F-Droid 类似。至于恶意软件，近 90% 的直接 API 调用是针对共享 API 的。

4 讨论
4.1 我们发现的启示

• 从网络文档或源代码中提取 API 知识可能很困难。众所周知，网络文档并不可靠[16, 28]。至于 Android 源代码，研究人员通常关注 Java 文件，而 Android API 也可以从其他编程语言生成（发现 4）。此外，还应考虑内联成员，因为它们存在于应用的字节码中（发现 9）。提取此类 API 对模拟编译器提出了重大挑战。还应考虑 Android Support 和 AndroidX 库（发现 10）。

• AAL 是不完整、不一致甚至不稳定的。没有一个 AAL 能完全覆盖其他三个（图 7）。即使是最大的 AAL（CSV），也缺少测试 API（发现 5）。此外，API 包含策略可能随时间变化（发现 1）。因此，依赖特定 AAL 的工具必须注意潜在的 API 不匹配。例如，在 Android 13 中，有四个方法从 TXT 列表中移除，但它们仍然可以从应用中访问。
Android 运行时（发现 2）。值得注意的是，我们发现数据集中有 5,055 个（39%）Google Play 应用调用了这些方法。

发现 9：大多数 AAL API 的使用都集中在四个 AAL 共有的通用 API 上。我们还观察到，并非所有 AAL 都共享的 API 也存在不可忽视的使用量。

额外调用 API 的数量远超 AAL 中的 API。这些 API 大多是 Android Support API（包 android.support.*）或 AndroidX API（包 androidx.*）[10]，它们被打包在 APK 文件中以确保向后 API 兼容性。它们可能通过标识符重命名 [19] 被混淆，导致唯一 API 名称激增。在 F-Droid 中，97.8% 的额外调用 API（包括混淆后的）要么是 Android Support API，要么是 AndroidX API。对于 Google Play 和恶意软件，这一比例分别为 92.5% 和 89.8%。

有趣的是，我们观察到了厂商定制 API 的使用。具体来说，我们转储了额外调用 API，并检查它们是否...

[来源页 16]
EASE 2026，2026 年 6 月 9-12 日，英国苏格兰格拉斯哥 Wang 等人

• AAL 中的 API 可能并非完全镜像真实的 Android API。AAL API 与 Android 源代码或运行时中存在的 API 之间存在差异（发现 2）。特别是，JAR、XML 和 TXT 列表包含内联成员（图 8），而 CSV 不包含这些成员。这些内联 API 也不存在于 Android 运行时中（发现 7）。因此，有必要对静态和动态问题检测器采用不同的 API 处理方式。

4.2 对未来研究的建议

• 解析 Android 源代码时需具体明确。Android 代码库由一千多个子模块组成，并使用数十种编程语言开发。因此，解析整个代码库以提取 Android API 并非易事。为了便于复现，最好能提供更多关于此类解析的细节。
介绍了相关流程。例如，研究中考虑了哪些编程语言或 Android 系统子模块，以及进行了何种预处理（泛型擦除、成员内联等）。

• 根据任务选择合适的 AAL。我们研究的四种 AAL 在 API 包含策略上各不相同。因此，鼓励研究人员在其研究背景下，更清晰地说明 AAL 的具体应用方式。例如，如果只关注核心 Android 功能，可以选择 TXT 列表；如果需要 Android 测试 API，则使用 XML 列表；如果进行原生/IPC API 分析，则采用 CSV 列表。

• 对非 SDK API 和/或定制 API 开展进一步研究。除了常规的 Android API，我们还观察到了非 SDK 接口和厂商定制 API 的使用。这些 API 可能带来安全漏洞 [20] 和兼容性问题 [30]，最终对最终用户产生负面影响。为了增强 Android 系统的安全性和隐私性，需要投入更多研究工作来理解这些 API。

4.3 有效性威胁

• Android 版本和设备的覆盖范围有限。我们的研究涵盖了六个 Android 版本和九款物理设备，这可能限制了研究结果的普适性。尽管这些版本跨越了多个主要的 Android 大版本，设备也同时包含原生 Android 和厂商定制系统，但它们可能无法完全代表 Android 生态系统的多样性，尤其是考虑到 Android 版本的快速演进和新设备型号的不断推出。因此，某些 API 行为或厂商特定的定制可能未被我们的分析所捕获。

• 系统级 API 的可访问性受限。某些 API 仅对系统开放。

其中，最早的研究工作由 McDonnell 等人 [42] 开展。他们研究了 17 个 Android 版本中的 SDK API 列表（即 XML 列表），并分析了 10 个开源应用如何应对 API 变更。他们的研究表明，在 Android 4.2（API 级别 17）之后，Android API 经历了快速演进的过程。他们还发现，开发者倾向于避免频繁升级过时的 API。随后，Xia 等人 [53] 基于一个包含 30 万个应用的数据集，调查了开发者如何处理不兼容的演进中 API。为了判断开发者是否为不兼容的 API 提供了替代实现，他们提出了一种基于 SVM 的方法 RAPID。他们发现，开发者并不总是为不兼容的 API 提供替代实现。同时，如果 Android 官方文档提供了 API 替换建议，开发者更愿意这样做。

研究人员还研究了其他类别的 Android API。早在 2016 年，Li 等人 [30] 就研究了 Android 框架中的不可访问 API，并发现它们被广泛使用。这些不可访问的 API 后来被宣布为非 SDK 接口的一部分，并受到限制 [6]，这些限制构成了我们研究中 CSV 列表中的受限 API。然而，Yang 等人 [55] 指出，普通应用仍然可以访问受限 API。此外，Li 等人提出了 CDA [32] 来从 Android 源代码中收集废弃 API。Liu 等人 [36] 研究了静默演进的方法，这些方法会改变其实现但保留原始文档。

5.2 Android 兼容性问题

Android 兼容性问题是一个长期存在的问题 [17]。最新的工具是 PSDroid [54]。它采用路径敏感的 API 调用分析，结合四种常见的 API 使用检查模式，
仅系统应用可访问，且第三方应用即使通过反射也无法调用。因此，AAL-Reflector 认为此类 API 不存在，因为它专注于普通应用可访问的 API。在我们的分析中，仅在 CSV AAL 中识别出少量此类 API。由于这些 API 并非供第三方应用使用，且超出了大多数 Android 应用分析的范围，我们未对其进行进一步研究。不过，这一限制可能会影响那些明确针对系统级或特权应用的研究。

• API 使用提取中的潜在不准确性。APK-Analyzer 实现的 API 使用提取过程可能存在构造威胁，它可能无法完美捕获应用中的所有 API 调用。为降低此风险，我们将分析限制在应用级类，并依赖保守的提取规则。虽然这种方法提高了精确度，但可能会低估某些应用的整体 API 使用情况。未来的工作可以引入更先进的静态或混合分析技术，以进一步提高提取准确性。

5  相关工作

5.1  Android API 的实证研究

Android 开源项目（AOSP）是一个庞大而复杂的开源项目[38]。因此，许多研究人员致力于从 Android 代码库中挖掘经验知识。SAINTDroid [45] 是另一个近期工具，旨在检测三种类型的 API 兼容性问题。它直接解析 Android 源代码以获取 API 数据库。在此之前，Liu 等人[37] 对七个 Android 兼容性问题检测器进行了可重复性研究：ACID [39]、ACRYL [43, 44]、PIVOT [51]、CiD [31]、IctApiFinder [22]、FicFinder [50, 52] 和 CIDER [23]。他们的研究表明，采用系统性 API 收集方法的工具比没有这些方法的工具能获得更多检测结果。这一发现凸显了完整的不兼容 Android API 列表的重要性。我们的研究系统性地分析了四个官方 AAL，这与他们的工作互为补充。

兼容性问题可以通过动态方式暴露。JUnitTestGen [46] 能够为 Android 生成触发兼容性问题的测试用例。它接受任意 API 列表，并将 API 用法综合为单元测试用例。研究人员还提出了自动修复此类 API 引发的兼容性问题的方法：RepairDroid [56] 使用领域特定语言来描述修复策略，AppEvolve [21] 则通过示例补丁更新 API 用法。

除了 API 不兼容性，Android 兼容性问题还可能体现在其他方面，例如跨运行设备的 UI 不一致性[26]、配置项的不同处理方法[24, 25]、系统权限机制的变更[48]等。

[来源页 17]
理解 Android API：官方列表、厂商定制与实际使用  EASE 2026, 2026年6月9-12日, 英国苏格兰格拉斯哥
6  结论

本研究始于对 Android API 研究的系统性文献综述，从中我们归纳出四种常用的官方 Android API 列表（AAL）。通过对这四种 AAL 的全面实证研究，我们考察了 API 的特性、差异、在真实设备上的存在情况以及在真实应用中的使用情况。基于实证发现，我们为相关领域的未来工作提出了若干启示。我们的研究揭示了四种 AAL 之间的不稳定性和不一致性，同时指出了 Android 生态系统中关于非 SDK API 和厂商定制 API 的研究机会。本研究为实践者和研究人员提供了宝贵资源，帮助他们更深入地理解 Android API 及 API 列表。

致谢

作者衷心感谢所有匿名评审人提出的宝贵意见，这些意见有助于改进本文。本研究得到国家自然科学基金（项目编号：62372219 和 62202213）的资助。

参考文献

[1] 2013. Find all classes in a package in Android - Stack Overflow. Retrieved July 9, 2023 from https://stackoverflow.com/questions/15446036
[20] Zeinab El-Rewini and Yousra Aafer. 2021. Dissecting residual APIs in custom android ROMs. In Proceedings of the 2021 ACM SIGSAC Conference on Computer and Communications Security. 1598–1611.
[21] Mattia Fazzini, Qi Xin, and Alessandro Orso. 2019. Automated API-usage update for Android apps. In Proceedings of the 28th ACM SIGSOFT international symposium on software testing and analysis. 204–215.
[22] Dongjie He, Lian Li, Lei Wang, Hengjie Zheng, Guangwei Li, and Jingling Xue. 2018. Understanding and detecting evolution-induced compatibility issues in android apps. In Proceedings of the 33rd ACM/IEEE International Conference on Automated Software Engineering. 167–177.
[23] Huaxun Huang, Lili Wei, Yepang Liu, and Shing-Chi Cheung. 2018. Understanding and detecting callback compatibility issues for android applications. In Proceedings of the 33rd ACM/IEEE International Conference on Automated Software Engineering. 532–542.
[24] Huaxun Huang, Ming Wen, Lili Wei, Yepang Liu, and Shing-Chi Cheung. 2021. Characterizing and detecting configuration compatibility issues in android apps. In 2021 36th IEEE/ACM International Conference on Automated Software Engineering (ASE). IEEE, 517–528.
[25] Huaxun Huang, Chi Xu, Ming Wen, Yepang Liu, and Shing-Chi Cheung. 2023. ConfFix: Repairing Configuration Compatibility Issues in Android Apps. In ACM SIGSOFT International Symposium on Software Testing and Analysis.
[26] Taeyeon Ki, Chang Min Park, Karthik Dantu, Steven Y Ko, and Lukasz Ziarek. 2019. Mimic: UI compatibility testing system for Android apps. In 2019 IEEE/ACM 41st International Conference on Software Engineering (ICSE). IEEE, 246–256.
[27] Patrick Lam, Eric Bodden, Ondrej Lhoták, and Laurie Hendren. 2011. The Soot Framework for Java Program Analysis: A Retrospective. In Cetus Users and Compiler Infastructure Workshop (CETUS 2011).
[28] Maxime Lamothe, Weiyi Shang, and Tse-Hsun Peter Chen. 2020. A3: Assisting android api migrations using code examples. IEEE Transactions on Software Engineering 48, 2 (2020), 417–431.
[29] Jiacheng Li, Kerui Huang, Sinan Wang, and Yepang Liu. 2023. Towards the
[2] 2014. Java 虚拟机结构. 检索于 2023 年 6 月 6 日，来自 https://docs.oracle.com/javase/specs/jvms/se8/html/jvms-2.html#jvms-2.9  
[3] 2017. Android 如何生成其 API 描述文件 'current.txt'？检索于 2023 年 6 月 5 日，来自 https://stackoverflow.com/questions/42036298/  
[4] 2017. pandalion98/SPay-inner-workings - GitHub. 检索于 2023 年 7 月 11 日，来自 https://github.com/pandalion98/SPay-inner-workings/blob/master/boot.oat_files/arm64/dex/out1/android/view/KeyEvent.java#L518  
[5] 2018. 使用 lint 检查改进代码. 检索于 2023 年 5 月 25 日，来自 https://developer.android.com/studio/write/lint  
[6] 2018. 对非 SDK 接口的限制. 检索于 2023 年 5 月 25 日，来自 https://developer.android.com/guide/app-compatibility/restrictions-non-sdk-interfaces  
[7] 2018. 使用 veridex 工具进行测试. 检索于 2023 年 5 月 25 日，来自 https://developer.android.com/guide/app-compatibility/restrictions-non-sdk-interfaces#test-veridex-tool  
[8] 2021. 3.0 更新 - Samsung Members. 检索于 2023 年 7 月 11 日，来自 https://r2.community.samsung.com/t5/Galaxy-M/3-0-Update/td-p/7156608  
[9] 2023. Android API 差异报告. 检索于 2023 年 5 月 29 日，来自 https://developer.android.com/sdk/api_diff/33/changes  
[10] 2023. AndroidX 概览 | JetPack | Android Developers. 检索于 2023 年 5 月 29 日，来自 https://developer.android.com/jetpack/androidx  
[11] 2023. sdkmanger. 检索于 2023 年 6 月 8 日，来自 https://developer.android.com/tools/sdkmanager  
[12] 2024. Apache HttpComponents - Android 版 HttpClient. 检索于 2023 年 6 月 26 日，来自 https://hc.apache.org/httpcomponents-client-4.5.x/android.html  
[13] 2024. current.txt. 检索于 2023 年 6 月 12 日，来自 https://android.googlesource.com/  

AndroidX 库的采纳与适配：一项实证研究. 载于 2023 年 IEEE 第 23 届软件质量、可靠性与安全国际会议 (QRS). IEEE, 418–427.  
[30] Li Li, Tegawendé F Bissyandé, Yves Le Traon, 和 Jacques Klein. 2016. 访问不可访问的 Android API：一项实证研究. 载于 2016 年 IEEE 国际软件维护与演化会议 (ICSME). IEEE, 411–422.  
[31] Li Li, Tegawendé F Bissyandé, Haoyu Wang, 和 Jacques Klein. 2018. Cid：自动检测 Android 应用中与 API 相关的兼容性问题. 载于第 27 届 ACM SIGSOFT 国际软件测试与分析研讨会论文集. 153–163.  
[32] Li Li, Jun Gao, Tegawendé F Bissyandé, Lei Ma, Xin Xia, 和 Jacques Klein. 2018. 描述已弃用的 Android API. 载于第 15 届国际软件仓库挖掘会议论文集. 254–264.  
[33] Yue Li, Tian Tan, 和 Jingling Xue. 2019. 理解与分析 Java 反射. ACM 软件工程与方法论汇刊 (TOSEM) 28, 2 (2019), 1–50.  
[34] Mario Linares-Vásquez, Gabriele Bavota, Carlos Bernal-Cárdenas, Massimiliano Di Penta, Rocco Oliveto, 和 Denys Poshyvanyk. 2013. API 变更与缺陷倾向性：对 Android 应用成功的威胁. 载于 2013 年第九届软件基础联合会议论文集. 477–487.  
[35] Mario Linares-Vásquez, Gabriele Bavota, Massimiliano Di Penta, Rocco Oliveto, 和 Denys Poshyvanyk. 2014. API 变更如何引发 Stack Overflow 讨论？一项关于 Android SDK 的研究. 载于第 22 届国际程序理解会议论文集. 83–94.  
[36] Pei Liu, Li Li, Yichun Yan, Mattia Fazzini, 和 John Grundy. 2021. 识别与表征 Android API 中静默演化的方法. 载于 2021 年 IEEE/ACM
com/platform/frameworks/base/+/refs/heads/main/core/api/current.txt  
[14] 2024. MuntashirAkon/AppManager - GitHub. 检索于 2023 年 7 月 27 日，来自 https://github.com/MuntashirAkon/AppManager  
[15] 2024. OpenGL ES 概述 - Khronos Group Inc. 检索于 2023 年 7 月 5 日，来自 https://www.khronos.org/opengles/  
[16] Gabriele Bavota, Mario Linares-Vasquez, Carlos Eduardo Bernal-Cardenas, Massimiliano Di Penta, Rocco Oliveto, 和 Denys Poshyvanyk. 2014. API 变更与故障倾向对 Android 应用用户评分的影响. IEEE Transactions on Software Engineering 41, 4 (2014), 384–407.  
[17] Haipeng Cai, Ziyi Zhang, Li Li, 和 Xiaoqin Fu. 2019. Android 中应用不兼容性的大规模研究. 收录于第 28 届 ACM SIGSOFT 软件测试与分析国际研讨会论文集.  
[18] Michael Cao, Khaled Ahmed, 和 Julia Rubin. 2022. 坏苹果坏了一锅粥：Google Play 恶意软件剖析. 收录于第 44 届国际软件工程大会论文集. 1919–1931.  
[19] Shuaike Dong, Menghao Li, Wenrui Diao, Xiangyu Liu, Jian Liu, Zhou Li, Fenghao Xu, Kai Chen, Xiaofeng Wang, 和 Kehuan Zhang. 2018. 理解 Android 混淆技术：大规模实地调查. 收录于通信网络安全与隐私：第 14 届国际会议 SecureComm.  

[来源页 18]  
EASE 2026, 2026 年 6 月 9–12 日, 英国格拉斯哥, 苏格兰, 英国  Wang 等人  

第 43 届国际软件工程大会：软件工程实践 (ICSE-SEIP). IEEE, 308–317.  
[37] Pei Liu, Yanjie Zhao, Haipeng Cai, Mattia Fazzini, John Grundy, 和 Li Li. 2022. 自动检测 Android 应用中 API 引发的兼容性问题：比较分析（可复现性研究）. 收录于第 31 届 ACM SIGSOFT 软件测试与分析国际研讨会论文集. 617–628.  
[38] Mehran Mahmoudi 和 Sarah Nadi. 2018. Android 更新问题：一项实证研究. 收录于第 15 届软件仓库挖掘国际会议论文集. 220–230.  
[39] Tarek Mahmud, Meiru Che, 和 Guowei Yang. 2021. 利用 API 差异检测 Android 兼容性问题. 收录于 2021 年 IEEE 国际软件分析、演化与重构会议 (SANER). IEEE, 480–490.  
[40] Tarek Mahmud, Meiru Che, 和 Guowei Yang. 2023. 利用 API 差异检测 Android API 兼容性问题. IEEE Transactions on Software Engineering (2023).  
[41] William Martin, Federica Sarro, Yue Jia, Yuanyuan Zhang, 和 Mark Harman. 2016. 面向软件工程的应用商店分析综述. IEEE Transactions on Software Engineering 43, 9 (2016), 817–847.
[42] Tyler McDonnell, Baishakhi Ray, 和 Miryung Kim. 2013. Android 生态系统中 API 稳定性与采纳情况的实证研究. 载于 2013 IEEE 国际软件维护大会. IEEE, 70–79.

[43] Simone Scalabrino, Gabriele Bavota, Mario Linares-Vásquez, Michele Lanza, 和 Rocco Oliveto. 2019. 检测 Android 中 API 兼容性问题的数据驱动解决方案：一项实证研究. 载于 2019 IEEE/ACM 第 16 届国际软件仓库挖掘大会 (MSR). IEEE, 288–298.

[44] Simone Scalabrino, Gabriele Bavota, Mario Linares-Vásquez, Valentina Piantadosi, Michele Lanza, 和 Rocco Oliveto. 2020. Android 中的 API 兼容性问题：成因与数据驱动检测技术的有效性. 实证软件工程 25, 6 (2020), 5006–5046.

[45] Bruno Silva, Clay Stevens, Niloofar Mansoor, Witawas Srisa-An, Tingting Yu, 和 Hamid Bagheri. 2022. SAINTDroid：面向 Android 的可扩展自动化不兼容性检测. 载于 2022 年第 52 届 IEEE/IFIP 国际可靠系统与网络大会 (DSN). IEEE, 567–579.

[46] Xiaoyu Sun, Xiao Chen, Yanjie Zhao, Pei Liu, John Grundy, 和 Li Li. 2022. 挖掘 Android API 使用模式以生成单元测试用例，精确定位兼容性问题. 载于第 37 届 IEEE/ACM 国际自动化软件工程大会. 1–13.

[47] Kimberly Tam, Ali Feizollah, Nor Badrul Anuar, Rosli Salleh, 和 Lorenzo Cavallaro. 2017. Android 恶意软件与 Android 分析技术的演进. ACM 计算调查 (CSUR) 49, 4 (2017), 1–41.

[48] Sinan Wang, Yibo Wang, Xian Zhan, Ying Wang, Yepang Liu, Xiapu Luo, 和 Shing-Chi Cheung. 2022. Aper：面向 Android 应用的演化感知运行时权限误用检测. 载于第 44 届国际软件工程大会论文集. 647–658.

[49] Tyler McDonnell, Baishakhi Ray, 和 Miryung Kim. 2013. Android 生态系统中 API 稳定性与采纳情况的实证研究. 载于 2013 IEEE 国际软件分析与演化再工程大会 (SANER). IEEE, 272–283.

[50] Lili Wei, Yepang Liu, 和 Shing-Chi Cheung. 2016. 驯服 Android 碎片化：表征并检测 Android 应用的兼容性问题. 载于第 31 届 IEEE/ACM 国际自动化软件工程大会论文集. 226–237.

[51] Lili Wei, Yepang Liu, 和 Shing-Chi Cheung. 2019. Pivot：学习 API-设备关联以促进 Android 兼容性问题检测. 载于 2019 IEEE/ACM 第 41 届国际软件工程大会 (ICSE). IEEE, 878–888.

[52] Lili Wei, Yepang Liu, Shing-Chi Cheung, Huaxun Huang, Xuan Lu, 和 Xuanzhe Liu. 2018. 理解并检测 Android 应用中由碎片化引发的兼容性问题. IEEE 软件工程汇刊 46, 11 (2018), 1176–1199.

[53] Hao Xia, Yuan Zhang, Yingtian Zhou, Xiaoting Chen, Yang Wang, Xiangyu Zhang, Shuaishuai Cui, Geng Hong, Xiaohan Zhang, Min Yang, 等. 2020. Android 开发者如何处理演化引发的 API 兼容性问题：一项大规模研究. 载于 ACM/IEEE 第 42 届国际软件工程大会论文集. 886–898.

[54] Sen Yang, Sen Chen, Lingling Fan, Sihan Xu, Zhanwei Hui, 和 Song Huang. 2023. 基于路径敏感语义分析的 Android 应用兼容性问题检测. 载于第 45 届国际软件工程大会.

[55] Shishuai Yang, Rui Li, Jiongyi Chen, Wenrui Diao, 和 Shanqing Guo. 2022. 揭秘 Android 非 SDK API：测量与理解. 载于第 44 届国际软件工程大会论文集. 647–658.

[56] Yanjie Zhao, Li Li, Kui Liu, 和 John Grundy. 2022. 面向已发布 Android 应用的兼容性问题自动修复. 载于
[49] Sinan Wang, Ming Wen, Yepang Liu, Ying Wang, and Rongxin Wu. 2021. 理解并促进生产代码与测试代码的协同演化。载于《2021年IEEE国际软件分析、演化与重构会议》。第125–137页。第44届国际软件工程会议。第2142–2153页。

[57] Yanjie Zhao, Li Li, Haoyu Wang, Qiang He, and John Grundy. 2022. APIMatch-maker：为支持Android应用开发匹配正确的API。IEEE软件工程汇刊 49, 1 (2022), 第113–130页。
