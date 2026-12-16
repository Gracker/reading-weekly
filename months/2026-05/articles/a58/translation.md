
[Source page 1]

AIP:跨 MCP 和 A2A 可验证委派的代理身份协议

苏尼尔·普拉卡什1

1印度商学院,印度,sunil_prakash_pgpmax2026@isb.edu

抽象的 AI 代理越来越多地通过模型上下文协议 (MCP) 调用工具,并通过代理到代理 (A2A) 委 托给其他代理,但这两种协议都无法验证代理身份。对大约 2,000 个 MCP 服务器的扫描发 现所有服务器都缺乏身份验证。在我们对 11 类先前工作的调查中,我们没有发现先前的 implemented 协议将公钥可验证委托、持有方衰减、表达性链式策略、跨 MCP/A2A/HTTP 的传输绑定以及面向来源的完成记录结合在一起。我们引入了调用绑定能力令牌(IBCT) ,这是一种将身份、弱化授权和来源绑定融合到单个仅附加令牌链中的原语。 IBCT 以两种 有线格式运行:紧凑模式(用于单跳情况的签名 JWT)和链式模式(带有用于多跳委托的 数据日志策略的 Biscuit 令牌)。我们提供 Python 和 Rust 的参考实现,具有完全的跨语言 互操作性。紧凑模式验证需要 0.049 毫秒 (Rust) 和 0.189 毫秒 (Python)。链式令牌以每个委 托块 340-380 字节线性扩展,即使在深度 5 也能进行亚毫秒级验证。在 HTTP 上的实际 MC P 部署中,AIP 比无身份验证基线增加了 0.22 毫秒的开销。在使用 Gemini 2.5 Flash 的真实 多代理部署中,AIP 增加了 2.35 毫秒的开销(总延迟的 0.086%)。对 600 次攻击尝试的对 抗性评估显示 100% 被拒绝,AIP 的链式委托模型独特地捕获了两种攻击类别(委托深度违 规和审计规避)。

## 1 简介

人工智能代理正在获得行动的能力:调用工具、花钱以及将工作委托给其他代理。支持此功能 的两个主要协议是用于工具调用的模型上下文协议 (MCP)(Anthropic,2024)和用于代理间协 作的代理到代理 (A2A)(Google,2025),定义代理如何通信,但不定义代理是谁。 MCP 在 2 026 年采用 OAuth 2.1 作为可选授权层,但对大约 2,000 台 MCP 服务器进行的 Knostic 安全扫描 (Knostic,2025)发现每台服务器都缺乏身份验证。 A2A 代理卡包含自我声明的身份,没有 证明约束力。当代理 A 将任务委托给代理 B 时,没有任何机制验证 A 的权限、限制 B 的范围 或记录委托以供审计。

最近的工作解决了这一差距的一部分。 Google DeepMind 的“智能 AI 委托”论文(Toma�e v 等人,2026)提出了基于杏仁饼的委托能力代币,验证了衰减优先的设计理念,但没有提供 任何协议或实现。 2026 年初发布的四份 IETF 互联网草案(AIMS(Kasselman 等人,2026)、 WIMSE(Ni 和 Liu,2026)、Agentic JWT(Goswami,2026)、面向代理的 SCIM(IETF,20 26))针对各个方面。万事达卡的可验证意图提案(万事达卡,2025)针对代理商务。已经出 现了几种部分解决方案,但在我们的调查中,我们没有找到一个单一的 implemented 协议,它 结合了离线可衰减委托、表达性链式策略、来源感知完成记录以及跨 MCP、A2A 和 HTTP 的 传输绑定。

现有的身份和授权方法均未能满足代理委托的至少一项要求。 OAuth 2.0/2.1(Hardt 等人, 2026)需要集中式授权服务器,生成没有委托链的不透明令牌,并且不提供持有者方范围衰减 。 W3C DID(全球

1

a rX

iv

.C R

M

[Source page 2]

Web Consortium,2026)引入了区块链依赖性和循环信任引导。马卡龙(Birgisson 等人,2014 )使用 HMAC 共享秘密,使每个验证者都成为潜在的伪造者。 UCAN(UCAN 工作组,2024 )继承了 DID 复杂性,并遭受嵌套 JWT 带来的二次令牌膨胀。 SPIFFE/SPIRE(SPIFFE 项目 ,2024)需要与临时代理创建不兼容的专用基础设施。 Biscuit(Eclipse Foundation,2024)获 得了正确的令牌格式,但没有定义身份解析,没有协议绑定,也没有定义来源模型。代理身份 需要七个属性(第 2.12 节);我们的调查中没有一个解决方案可以解决四个以上的问题。

本文做出了两个贡献。首先,我们介绍调用绑定能力令牌(IBCT) , 一种将身份、弱化授权和来源绑定统一到单个可演化令牌链中的原语。 IBCT 以两种线路格式 运行:紧凑模式(用于单跳 MCP 调用的签名 JWT)和链式模式(带有完成块的多跳委托链的 数据记录策略的 Biscuit 令牌)。其次,我们使用 Python 和 Rust 中的参考实现来评估 AIP,展 示了紧凑型代币的亚毫秒级验证(Rust 0.049 毫秒,Python 0.189 毫秒)、每个委托块 340-380 字节的链代币线性扩展、使用 Gemini 2.5 Flash 推理的真实多代理部署中的开销可以忽略不计( 总延迟的 0.086%),以及 600 多个代理中 100% 的攻击拒绝跨越六种攻击类别的对抗性测试。

AIP 补充了我们之前在 LDP(Prakash,2025b)(出处)和 DCI(Prakash,2025a)(推理 )方面的工作,解决了代理信任堆栈的身份层问题。三个协议可独立部署;积分点在第 4 节中 描述。 本文的其余部分组织如下。第 2 部分调查相关工作并确定七个属性的差距。第 3 节定义了 AIP 协议。第 4 节描述了实现。第 5 节评估性能和安全性。第 6 节介绍了威胁模型。第 7 节讨 论了局限性。第 8 节总结。

## 2 相关工作及差距分析

代理身份位于去中心化身份、基于能力的授权和服务网格安全性的交叉点。本节调查了 11 类 先前的工作,确定了每类未能提供的具体属性,并综合了 AIP 所解决的差距。表 1 总结了七个 维度的分析。

## 2.1 W3C 去中心化标识符

W3C 去中心化标识符 (DID)(万维网联盟,2026)提供自我主权、区块链锚定的身份。 DID v1 .1 于 2026 年 3 月达到候选推荐,但采用率仍然有限:在未能克服钱包用户体验摩擦后,Block 于 2024 年底放弃了其“Web5”DID 计划。对于人工智能代理来说,钱包用户体验无关紧要( 代理是软件),但结构性问题仍然存在。大多数 DID 方法依赖于区块链基础设施来解决问题, 从而引入与高吞吐量代理委托不兼容的延迟和可用性问题。信任引导仍然是循环的:DID 是自 我认证的,但验证者需要外部理由来信任它,从而重新引入集中式信任锚。对于自我主权和抗 审查性很重要的人类身份,DID 提供了 AIP 不针对的属性。

## 2.2 OAuth 2.0/2.1

OAuth 2.1(Hardt 等人,2026)是部署最广泛的授权框架。 MCP 在 2026 年采用了带有 PKCE 的 OAuth 2.1(Anthropic,2024),A2A 支持 RFC 8693 令牌交换(Google,2025)。对于单域 人对服务身份验证,OAuth 仍然是更好的选择,因为它具有成熟的生态系统、通用库支持和易 于理解的安全属性。三个结构限制使其无法充当代理身份层。首先,每个信任域都需要自己的 授权服务器,没有预先建立的跨域令牌验证机制

2

[Source page 3]

联邦。其次,OAuth 令牌对中介机构来说是不透明的:通过令牌交换进行委托会生成一个新令 牌,而没有原始授权链的记录。第三,OAuth不提供持有者端范围衰减;只有授权服务器可以 在发布时缩小范围。

## 2.3 马卡龙

马卡龙 (Birgisson et al., 2014) 引入了支架衰减作为一流的原语。 Google DeepMind 的“智能 AI 委派”论文(Toma�ev 等人,2026)直接建立在杏仁饼的基础上,提出了代理间委派的委派能 力令牌(DCT)。对于所有验证者都受信任的单个信任域内的简单衰减场景,蛋白杏仁饼干提 供了一种轻量级且经过充分研究的原语,并且具有最小的令牌开销。三个限制阻碍了更广泛的 部署。首先,基于 HMAC 的验证要求验证者拥有根秘密,这使得每个验证者都成为潜在的伪 造者。其次,马卡龙警告是简单的键值谓词,不足以表达条件策略(时间界限、预算限制、工 具参数约束)。第三,DeepMind 的 DCT 提案仍然是一份立场文件,没有发布协议或参考实现 。

## 2.4 优肯网络

用户控制授权网络(UCAN)(UCAN 工作组,2024)通过具有基于 DID 身份的嵌套 JWT 实 现去中心化委派。对于已经部署 DID 基础设施的 web3 原生应用程序,UCAN 提供了一个明确 的委托模型和一个活跃的开源生态系统。代理委托用例有四个限制。首先,DID 依赖继承了区 块链基础设施要求(第 2.1 节)。其次,嵌套 JWT 编码会造成令牌膨胀,并且随着委托深度呈 二次方增长。第三,UCAN生态系统以JS为中心,与web3存储平台紧密耦合。第四,UCAN 功 能是平面 URI(消息/发送、文件/读取),缺乏条件策略、预算约束或时间限制的表达能力。

## 2.5 饼干

Biscuit(Eclipse 基金会,2024)结合了 Ed25519 公钥签名、Datalog 策略语言和仅附加块结构 。在现有的解决方案中,Biscuit 是最正确的:公钥验证消除了共享秘密,Datalog 提供了富有 表现力的策略评估,并且仅附加块自然地模拟了委托链。对于仅需要令牌格式而无需身份解析 或协议绑定的应用程序,raw Biscuit 提供了一个更简单的集成路径,其中包含经过良好测试的 Rust、Go、Java 和 Python 库。然而,Biscuit 是一种令牌格式,而不是身份协议。它没有定义 身份解析、没有 MCP/A2A/HTTP 的协议绑定,也没有来源概念。使用原始 Biscuit 代币的两个 独立部署没有互操作路径。第 2.13 节详细介绍了 AIP 在 Biscuit 加密基础之上添加的内容。

## 2.6 SPIFFE/尖顶

SPIFFE(SPIFFE 项目,2024)通过 X.509 或 JWT SVID 在云原生环境中提供工作负载身份, 并在 Uber、Stripe 和 Netflix 进行生产部署。对于 Kubernetes 集群内的静态基础设施工作负载, SPIFFE 通过硬件证明、自动证书轮换以及与服务网格平台的深度集成,提供比 AIP 更强的保 证。三个因素限制了它对代理身份的适用性。首先,SPIRE 需要专用基础设施(证明节点、注 册服务器、证书颁发机构)。其次,X.509 证书颁发延迟与临时代理创建不兼容。第三,SPIFF E 解决基础设施边界内的工作负载身份问题,但不提供跨协议身份流:MCP 工具调用的 SPIFF E SVID 没有映射到 A2A 代理卡。

3

[Source page 4]

## 2.7 IETF 草案

2026 年初发布的四份 IETF 互联网草案解决了代理身份问题。 AIMS(Kasselman et al., 2026) 提出了一个由 WIMSE、SPIFFE 和 OAuth 组成的概念模型,但其授权部分写着“TODO Securit y”。 WIMSE(Ni 和 Liu,2026)引入了将代理身份与所有者身份绑定的双重身份凭证,解决 了两方交互问题,但没有解决多跳委托问题。 Agentic JWT(Goswami,2026)通过特定于代理 的声明扩展了 JWT,但 JWT 在签名后是不可变的,因此受委托者无法在不铸造破坏加密链的 新令牌的情况下削弱权限。代理 SCIM(IETF,2026)解决供应生命周期而不是运行时授权问 题。对于已经投资 IETF 标准基础设施的组织来说,这些草案提供了与现有企业身份堆栈保持 一致的优势。然而,总的来说,没有一个草案在统一的协议中提供持有人可衰减的委托、跨协 议绑定和来源跟踪。

## 2.8 OAuth 2.0 的代理授权配置文件 (AAP)

代理授权配置文件 (AAP)(Cruz,2026)通过代理身份、任务绑定、功能、委托链和监督的结 构化声明扩展了 OAuth 2.0 和 JWT。 AAP 没有引入新协议,而是分析了现有的 OAuth 基础设 施,这降低了已投资 OAuth 的组织的采用障碍。 AAP 在几件事上做对了:它定义了特定于代 理的 JWT 声明、支持委托链表示以及重用易于理解的 OAuth 流。对于拥有现有 OAuth 基础设 施、需要代理感知声明而不采用新协议的组织,AAP 提供最低的迁移成本。多跳代理委托用例 存在三个限制。首先,基于 JWT 的代币在签名后是不可变的,因此持有者无法在不铸造破坏密 码链的新代币的情况下离线削弱权限。其次,AAP 要求每个信任域都有一个 OAuth 授权服务 器,从而排除了轻量级跨域委派。第三,AAP 没有定义 MCP 或 A2A 的跨协议绑定,也没有定 义出处或完成概念。

## 2.9 代理商交易代币

关于代理交易令牌的 IETF 草案(IETF OAuth 工作组,2026 年)使用参与者和主体字段扩展了 OAuth 交易令牌,以便跨服务边界传播代理上下文。这种方法解决了一个重要问题:当请求遍 历信任域内的多个服务时,保留原始委托人的身份。对于主要关注的是主体传播的域内服务链 ,交易代币提供了一个范围广泛的解决方案,并且协议开销最小。有两个限制阻止它们充当通 用代理委托协议。首先,交易令牌是为信任域内链接而设计的,不解决不存在共享授权服务器 的跨域委托问题。其次,该规范没有定义范围衰减语义(下游服务接收与上游调用者相同的权 限),也没有定义完成或来源绑定。

## 2.10 代理身份和发现(AID)

代理身份和发现 (AID) 协议(Némethi,2026)建议使用 _agent.<domain> 处的 TXT 记录进行 D NS 优先发现,并带有可选的公钥证明。 AID 解决了一个补充层:发现(“代理在哪里?”) 而不是授权(“它能做什么?”)。对于纯粹的发现问题,AID 更适合,它提供轻量级的 DNS 原生机制,而无需完整授权协议的开销。 AID 和 AIP 都使用 DNS 作为信任锚,但协议层不同 。 AID 可以作为发现机制,将验证者引导至 AIP 身份文档,从而使两个协议可组合而不是竞争 。

4

[Source page 5]

**表 1:人工智能代理身份和授权方法的七维比较。完全支持 ✓=,部分支持 ∼=,不支持 × =。**

Approach Public-Key Holder Expressive Cross-Provenance No Blockchain/ Lifecycle Verif. Attenuation Policy Protocol Binding Heavy Infra Awareness

Scoring criteria. 复选标记 (✓) 表示该方法提供此属性作为核心的已实现功能。波形符 (∼) 表示该方法部分解决了此 属性,或者可以扩展以覆盖它。叉号 (×) 表示该方法在其当前规范或实现中未提供此属性。

## 2.11 MCP 授权(OAuth 2.1)

MCP 规范现在包括用于受保护 MCP 服务器的 OAuth 2.1 和 PKCE(Anthropic,2024),这意 味着 MCP 不再没有身份验证故事。对于单跳客户端到服务器身份验证,MCP 的 OAuth 集成是 更简单、更成熟的选项,具有更广泛的库支持。 AIP 的定位必须精确:MCP 通过 OAuth 进行 客户端到服务器的身份验证,但 OAuth 令牌不携带委托链,不提供持有者方范围衰减,并且不 包含来源绑定。在多跳场景中,协调器委托给调用 MCP 工具的专家,OAuth 会对最终跃点进 行身份验证,但不提供通往该跃点的授权链的记录。 AIP 和 MCP OAuth 是互补的:OAuth 对 传输连接进行身份验证; AIP 对委托链进行身份验证。

## 2.12 差距总结

前面的回顾表明,代理身份需要七个属性。在我们的调查中,我们没有找到一个可以同时解决 所有七个问题的现有解决方案: 1. Public-key verification without shared secrets (macaroons, OAuth fail). 2. 持有者端范围衰减,无 需联系发行者(OAuth、JWT 失败)。 3. Expressive policy language beyond flat scopes (macaroon s, UCAN fail). 4. Cross-protocol identity flow across MCP, A2A, and HTTP (all surveyed solutions ad dress at most one transport). 5. Provenance binding of outcomes to authorization chains (we did not fin d a surveyed solution that provides this). 6. No blockchain or heavy infrastructure dependency (DIDs, SPIFFE fail). 7. Agent lifecycle awareness for ephemeral agents with short-lived grants (OAuth, SPIFF E fail). Table 1 maps each surveyed approach against these seven properties. No single solution in our survey addresses more than four. AIP 旨在满足这七点。

## 2.13 与饼干的关系

AIP 使用 Biscuit(Eclipse 基金会,2024)作为链式模式的加密原语,继承其仅附加块结构、Ed 25519 签名链和 Datalog 策略评估。 AIP 添加的是将令牌格式转换为身份协议所需的一切:(1) 身份解析(aip:web 和 aip:key),(2) MCP、A2A 和 HTTP 的协议绑定,(3) 的完成块

5

[Source page 6]

列表 1:缩写的 AIP 身份证明文件。 document_signature 涵盖了所有其他字段的 RFC 8785 规范 形式。

{ "aip": "1.0", "id": "aip:web:jamjet.dev/agents/research", "public_keys": [{"id": "key-1", "type": "Ed25519", "public_key_multibase": "z6Mkf5rG...", "valid_from": "2026-03-01T00:00:00Z", "valid_until": "2026-06-01T00:00:00Z"}], "delegation": {"max_depth": 3, "allow_ephemeral_grants": true}, "protocols": {"mcp": {"header": "X-AIP-Token"}, "a2a": {"agent_card_field": "aip_identity"}}, "document_signature": "<Ed25519 over RFC 8785>", "expires": "2026-06-22T00:00:00Z" }

出处绑定,(4) 策略配置文件(简单、标准、高级),以及 (5) 用于单跳情况的紧凑 JWT 模式 。 AIP 继承了 Biscuit 的正式安全属性,同时解决了阻止原始 Biscuit 代币跨代理生态系统互操 作的协议级差距。

## 3 代理身份协议

## 3.1 身份方案

AIP 定义了两种共享通用令牌格式和验证路径的身份解析方法。

基于 DNS 的身份使用方案 aip:web:<domain>/<path> 并通过 HTTPS 解析到众所周知的端点。标 识符 aip:web:jamjet.dev/agents/research-analyst 解析为 https: //jamjet.dev 基于 DNS 的身份适用于由控制域名的组织运营的长期代理。

自认证身份使用方案 aip:key:ed25519:<multibase>,其中标识符是公钥本身。不需要解析步骤: 验证者直接从标识符中提取密钥。自认证身份适用于协调器为单个任务生成的临时子代理(第 3.7 节)。

两种解析方法都会生成一个 AIP 身份文档:一个 JSON 对象,其中包含代理的公钥、委托 参数、支持的协议绑定和过期时间戳。图 1 显示了一个简短的示例。

身份证明文件必须包含 document_signature 字段:基于 RFC 8785(Rundgren 等人,2020) 规范形式的 Ed25519 签名(不包括签名字段本身)。这种自签名提供了独立于传输安全性的内 容完整性,即使托管域受到损害也可以检测篡改。实现拒绝具有不受支持的主要版本的文档, 并忽略未知字段以实现前向兼容性。

## 3.2 调用绑定的能力令牌

AIP 的核心贡献是 IBCT:将身份、弱化授权和来源融合到仅附加链中的单一代币。随着委托的 进行,IBCT 会演变为三种区块类型。

6

[Source page 7]

**表 2:紧凑到链式声明映射。在令牌升级期间,每个 JWT 声明都映射到 Biscuit 权威事实。**

JWT Claim Biscuit Fact

iss identity($iss) sub delegate($sub) scope[i] right($scope_item) budget_usd budget($budget_usd) max_depth max_depth($max_depth) exp expires($exp)

区块 0(当局)。根块由启动委托链的人或系统签名。它声明根身份、初始能力范围、预算上 限、最大委托深度和到期时间戳。这个区块建立了整个链的权限上限。

N 组(代表团)。每个中间代理都会附加一个委托块,并用自己的密钥签名。委托块命名委托 者和受委托者,削弱范围(缩小父块授予的能力),并包含描述委托目的的强制上下文字段。 范围衰减是通过密码强制执行的:尝试将任何能力扩展到其父块之外的委托块将无法通过验证 。

块 N+1(完成)。当工作完成时,执行代理可以附加一个完成块,记录结果散列、验证状态、 资源消耗和成本。完成块是可选的;它们的信任语义在第 3.3 节中有详细介绍。

完整的 IBCT 回答了单个工件中的五个问题:谁授权了此操作?授权是通过哪些代理进行的 ?每个跃点应用什么约束?结果如何?结果是否经过独立验证?

## 3.2.1 有线格式

AIP 定义了两种服务于不同部署场景的线路格式。

紧凑模式使用标准 JWT(alg:EdDSA,typ:aip+jwt)以及 AIP 特定声明:iss、sub、scope、b udget_usd、max_depth 和标准时间戳。紧凑模式涵盖单跳情况。任何支持 EdDSA 的 JWT 库都 可以创建和验证紧凑令牌。

链式模式使用 Biscuit 令牌格式(Eclipse Foundation,2024)以及 Ed25519 签名的仅附加块和数 据记录策略评估。多跳委派、跨组织工作流程和审计跟踪场景需要链式模式。

模式检测和升级。接收器从令牌标头中检测格式(典型:aip+jwt 与 Biscuit magic bytes)。从紧 凑型升级到链式需要重新发行,根据表 2 将 JWT 声明映射到 Biscuit 权威事实。

图 2 展示了一个三跳链式令牌,其范围在每个委托步骤中缩小,并在最后有一个完成块。

## 3.3 完成区块和信任模型

完成块由执行代理签名,使它们成为自我报告的声明:篡改明显且受属性约束,但默认情况下 不进行独立验证。 AIP 定义了三个信任升级级别:(1)自我报告(默认),执行代理报告自 己的结果; (2)会签,委托人独立验证结果并附加证明块;和

7

[Source page 8]

清单 2:具有范围缩小和完成块的三跳委托链。

Block 0 (Authority) -- signed by root identity: aip:web:acme.dev/orchestrator scope: [tool:*, delegate:*, budget:5.00], max_depth: 3 Block 1 (Delegation) -- signed by orchestrator delegate: aip:web:acme.dev/research-analyst scope: [tool:search, tool:browse, budget:0.50] Block 2 (Delegation) -- signed by research-analyst delegate: aip:key:ed25519:z6Mkf... scope: [tool:search, budget:0.10] Block 3 (Completion) -- signed by ephemeral agent status: completed, result_hash: sha256:e3b0c4... cost_usd: 0.03, tokens_used: 1200

(3) 第三方证明,其中外部验证者(我们的 LDP 协议(Prakash,2025b)中定义的同行验证、人工审 核者或审计服务)签署证明区块。 verify_status 字段直接映射到我们在 LDP 中定义的验证分类法。

## 3.4 预算语义

IBCT 中的预算值以整数美分表示(由于 Biscuit Datalog 缺乏浮点类型)。预算字段代表每个代 币的授权上限,而不是运行余额。当代理 A 以预算:50 委派给代理 B 时,A 断言 B 可能会在 该任务上花费最多 50 美分。在调用时,验证者检查声明的预算是否为非负数;它不跟踪累计 支出。完工区块记录实际成本以供审计。总支出执行是运行时的责任,而不是令牌的责任。

## 3.5 政策概况

链式模式令牌中的数据记录策略使用三个配置文件之一,按增加的表现力和复杂性排序。

简单的个人资料。用户指定参数值(工具允许列表、预算上限、最大深度、过期),库生成规 范的数据记录检查。四个规范模板是规范性的;实现必须准确生成这些模式以确保跨实现互操 作性:

检查是否 tool($t), ["search","browse"].contains($t);检查预算是否( $b), $b <= 50;检查是否深度($d), $d <= 3;检查时间($t), $t <= 202 6-03-22T12:00:00Z;

用户无需具备数据记录知识。 Simple 配置文件涵盖了大多数单一组织委派场景。

标准型材。 Datalog 的精选子集,允许连接条件和集合成员资格测试,但禁止递归和无界评估 。示例策略包括信任域限制(检查是否有 delegator($d)、trust_domain($d, $dom)、[“internal”]. contains($dom))和基于委托者属性的条件工具访问。

Advanced profile.完整的饼干数据记录,评估深度限制为 1,000 次迭代。该配置文件支持递归策 略规则、跨块事实推导和任意约束组合。它是选择性加入的,旨在用于具有复杂治理要求的企 业部署。 Verifiers that

8

[Source page 9]

不支持高级配置文件必须拒绝包含非标准数据日志的令牌,而不是默默地忽略策略块。

## 3.6 协议绑定

AIP 定义了三种传输协议的具体绑定,确保单一身份和令牌格式在代理生态系统中工作。

MCP binding. Clients include the IBCT in the X-AIP-Token HTTP header on every tool call.服务器提 取令牌,解析颁发者的身份文档,验证所有签名,根据请求的工具评估数据日志策略,并将验 证的身份注入请求上下文中。 MCP servers declare require_aip: true in their identity document to rej ect anonymous calls.九个结构化错误代码区分身份验证失败(HTTP 401:令牌丢失、格式错误 、过期、签名无效、身份无法解析、密钥撤销)和授权失败(HTTP 403:范围不足、超出预算 、超出深度)。

A2A 绑定。代理通过 A2A 代理卡中的 aip_identity 字段公布其 AIP 身份(Google,2025)。提 交任务时,调用者将 IBCT(附加委托块)放置在任务元数据的 aip_token 字段中。接收方验证 整个链,如果剩余深度允许,可以进一步委托。

HTTP 绑定。对于通用 HTTP API,令牌使用 AIP 方案在授权标头中携带:授权:AIP <token> 。对于超过 4 KB 的令牌,实现可以通过 X-AIP-Token-Ref 标头使用引用令牌。

## 3.7 委托规则

六项规则控制 IBCT 如何通过委托链传播。 仅范围衰减。每个委托块必须是其父块功能的子集。试图扩大任何范围、增加预算或延长 有效期的区块都会失败密码验证。这是由 Biscuit 授权者强制执行的,它会一起评估所有块并拒 绝任何与早期衰减相矛盾的事实。

有界深度。块 0 声明 max_depth 值(默认值:3)。超出此深度的委派将被拒绝。深度计数 器代表允许的委托块的最大数量,而不是到目前为止所采取的跳数。

非空上下文。每个委托块必须包含一个非空上下文字段,描述委托发生的原因。验证者必 须拒绝上下文字段缺失或为空的令牌。此要求是为了审计跟踪完整性而存在:完整的 IBCT 应 解释每一跳的目的。

为子代理提供临时补助。当编排器生成一个短期子代理时,它会生成一个 Ed25519 密钥对 ,为子代理分配一个 aip:key 身份,并附加一个具有缩小范围和短 TTL(通常为分钟)的委托 块。子代理使用令牌进行工作;令牌自动过期。无需注册 DNS。

钥匙轮换。基于 DNS 的身份通过身份文档中重叠的有效性窗口支持零停机轮换。自认证身 份不支持轮换:关键是身份,因此轮换意味着创建新身份。

撤销和相互认证。与撤销基础设施相比,AIP v1 更喜欢短期令牌(不到一小时)。对于高 安全性场景,身份证件可以声明 CRL 端点。 v1 中的相互身份验证使用基于 DNS 的 TLS 验证 。自认证身份的相互身份验证推迟到 v2。

9

[Source page 10]

## 3.8 端到端演练

本小节通过完整协议跟踪具体委托。人类用户要求编排器研究某个主题;协调器委托给调用 M CP 工具的专家。 1、身份公开。 jamjet.dev 的代理“research-analyst”在 https://jamjet.dev/.well-known/aip/agents/research-analyst.js on 发布其身份文件。该文档包含代理的 Ed25519 公钥、最大深度:3、支持的协议绑定(通过 X-AIP-Token 的 MCP、通过 aip_identity 的 A2A)以及基于 RFC 8785 规范形式的自签名。 2. 权威代币创建。人类系统创建一 个权威 IBCT(块 0),其中:发行者:aip:web:acme。 范围[工具:搜索,工具:电子邮件],预算:500(美分),最大深度:3,30 分钟到期。该区块使用人类 系统的 Ed25519 私钥进行签名。 3.协调者委托给专家。协调器附加块 1:委托人:aip:web:acme.dev/orches 拖 受托人:aip:web:jamjet.dev/agents/research-analyst,范围缩小到 [工具:搜索],预算缩小到 100 美分,上下文 “研究查询:气候政策趋势”。协调者用自己的密钥签署区块 1。 Biscuit 授权者确认 [tool:search] 是父级 [tool: search, tool:email] 的子集,并且 100 ≤ 500。 4. 专家调用 MCP 工具。专家将 HTTP 请求发送到搜索 MCP 服务 器,其中包含 X-AIP-Token 标头中的链接令牌。服务器提取令牌,解析aip:web:acme.dev/ human-syste

获取根公钥,验证所有 Ed25519 签名(块 0 到块 1),评估数据日志策略(工具:允许搜索, 预算非负,深度 ≤ 3,令牌未过期),并返回搜索结果。 5. 完成块。专家附加块 2(完成):resul t_hash:sha256:e3b0c4 ...,verification_status:self_reported,cost_usd:0.03,tokens_used:1200 。完成的令牌现在记录了从人工授权到协调器委托到专家执行的完整链。

在每个步骤中,检查的字段包括:签名有效性、范围子集强制、预算衰减、深度界限、到 期时间戳和非空委托上下文。完整的 IBCT 答案说明了谁授权了该操作、授权通过哪些代理、 每一跳应用了哪些约束以及结果是什么。

## 4 实施

我们提供了 AIP 在 Python(主要 SDK)和 Rust(参考实现)中的参考实现。两者都实现具有 完全跨语言互操作性的紧凑和链式模式。所有代码都是在 Apache 2.0 许可证下开源的。1

Python SDK (aip-sdk) 分为三个包。 aip_core 提供 Ed25519 密钥对管理(包装密码库)、aip: web 和 aip:key 方案的 AipId 解析,以及身份文档验证(包括自签名检查)。 aip_token 通过带 有 EdDSA 的 PyJWT 实现 CompactToken 创建和验证,通过 biscuit-python 实现 ChainedToken 创 建和委托,以及从第 3.5 节中定义的四个规范模板生成 SimplePolicy 数据日志。 aip_mcp 提供 与框架无关的中间件,用于 HTTP 标头提取、令牌模式检测和验证。

Rust 实现的结构是一个包含三个 crate 的 Cargo 工作区。 aip-core 通过 ed25519-dalek、身份 类型和文档验证来处理 Ed25519 关键操作。 aip-token 在紧凑模式下使用手动 JWT 构建,在链 式模式下使用 biscuit-auth 6.0,包括委托块附加和数据记录策略评估。 aip-mcp 实现从 HTTP 标 头提取令牌、自动模式检测(JWT 标头与 Biscuit 魔术字节)以及针对请求的操作的范围验证 。

跨语言一致性测试验证了在 Rust 中创建的令牌可以在 Python 中验证,反之亦然,对于紧凑 模式和链式模式,对于范围衰减具有相同的接受/拒绝决策

1https://github.com/sunilp/aip

10

[Source page 11]

**表 3:实施摘要。 LOC 计数仅包括库源(不包括 Rust 的基准和二进制文件)。**

Component Rust (crate / LOC) Python (package / LOC) Tests

Identity aip-core / 462 aip_core / 309 6 + 19 Tokens aip-token / 601 aip_token / 442 7 + 27 Middleware aip-mcp / 151 aip_mcp / 76 7 + 12

Total 1,214 LOC 827 LOC 20 + 58

**表 4:紧凑模式基准(1,000 次迭代)。平均延迟和 p99 延迟(以毫秒为单位)。**

Operation Rust mean Rust p99 Python mean Python p99

Create 0.018 0.022 0.086 0.110 Verify 0.049 0.059 0.189 0.231

Token size: 356 bytes (identical across languages)

化。跨语言互操作性意味着 Rust 实现创建的令牌在由 Python 实现验证时会产生相同的接受/拒 绝结果,反之亦然,包括格式错误的令牌和过期的声明。

AIP 充当 JAMJET 代理运行时的身份层,它还托管我们的 LDP 协议(Prakash,2025b)( 出处)和我们的 DCI 框架(Prakash,2025a)(推理)。身份文档通过扩展字段链接到 LDP, 完成块通过 ldp_provenance_id 链接到出处记录。

**表 3 总结了两种语言的实现。**

## 5 评价

本节从四个维度评估 AIP:紧凑模式开销(微基准)、链式模式扩展(微基准)、使用 LLM 推 理的实际部署开销(真实 HTTP 和 Gemini 2.5 Flash)以及对抗性安全性(六种攻击类别)。所 有基准测试均在 Apple M3 Max (macOS 15.3) 上运行,使用第 4 节中描述的 Python 和 Rust 实现 。紧凑模式基准测试使用了 1,000 次迭代;链式模式每个深度级别使用 100 次迭代。真实世界 的实验使用实际的 HTTP 传输和实时 LLM 推理。

## 5.1 假设

我们提出四个假设: • H1:紧凑模式为 MCP 工具调用增加的开销可以忽略不计(在实际 HTTP 上为亚毫秒级)。 • H2:链式模式委托开销随链深度线性扩展,无论是在令牌大小还是验证延迟方面。

• H3:相对于多代理委托中的真实 LLM 推理,AIP 开销可以忽略不计。 • H4:AIP 检测到未签名和普通 JWT 部署遗漏的攻击。

## 5.2 微基准(H1、H2)

紧凑模式(H1)。表 4 报告创建并验证紧凑型 IBCT 的延迟。 Rust 验证平均为 0.049 ms(p99 :0.059 ms); Python 验证平均为 0.189 毫秒(p99:0.231 毫秒)。两者都远低于 1 毫秒。两 种实现中的令牌大小均为 356 字节,确认了相同的有线格式。 Rust 的验证速度大约快 3.9×, 这反映了 Python 解释器和 FFI 边界对密码学库的开销。

11

[Source page 12]

**表 5:链式模式缩放(每个深度 100 次迭代)。令牌大小(以字节为单位);验证延迟(以毫 秒为单位)。**

Depth Size (Py) Size (Rust) Python verify Rust verify

0 444 520 0.110 0.188 1 832 940 0.178 0.292 2 1,172 1,316 0.248 0.403 3 1,512 1,696 0.315 0.516 4 1,856 2,072 0.379 0.625 5 2,196 2,448 0.447 0.745

**表 6:通过 HTTP 的实际 MCP 工具调用延迟(100 次迭代)。所有值均以毫秒为单位。**

Condition Mean p50 p99 Overhead vs. No Auth

No authentication 0.301 0.294 0.404 – AIP compact 0.523 0.507 0.819 +0.222 ms AIP chained 0.481 0.476 0.819 +0.180 ms

链式模式缩放 (H2)。表 5 报告了深度 0-5 的令牌大小和验证延迟。令牌大小线性增长(每个块 340-380 字节,具体取决于库的 Biscuit 序列化)。验证延迟也线性增长。对于链式验证,Rust 比 Python 慢,因为 biscuit-auth 6.0 比 biscuit-python 绑定执行更彻底的数据记录评估。在最大推 荐深度下,两者均保持在 1 毫秒以下。

安全一致性。在 100/100 测试用例中正确执行了范围衰减。每个测试都试图扩大范围超出父块 的权限(添加不在父允许列表中的工具、增加预算、延长有效期)。所有 100 次尝试都被 Pyth on 和 Rust 验证者拒绝。

讨论。在这两种模式下,所有验证延迟均保持在亚毫秒级。深度 5 的链接令牌(建议的最大值 )低于 2.5 KB,完全在 8 KB HTTP 标头限制之内。 AIP 验证不是代理工具调用的瓶颈。

## 5.3 实际 MCP 部署(H1、H3)

为了在实际条件下验证紧凑模式开销,我们通过真实 HTTP(本地主机)测量了 AIP 令牌的创 建和验证,每个条件进行 100 次迭代。表 6 报告了三种条件下的平均延迟和 p99 延迟:无身份 验证、AIP 紧凑模式和 AIP 链接模式。 两种 AIP 模式都会给实际 HTTP 工具调用增加亚毫秒级的开销。紧凑模式增加了 0.222 毫秒 (相对于 0.301 毫秒基线增加了 73.9%),而链式模式增加了 0.180 毫秒(59.8%)。两种情况 下的绝对开销均低于四分之一毫秒。链接模式比紧凑模式稍快,因为 Biscuit 库分摊了跨块的关 键操作,而紧凑模式则支付每次调用的全部 JWT 签名成本。

## 5.4 具有 LLM 推理的多代理委托(H3)

生产部署的关键问题是 AIP 开销相对于 LLM 推理是否重要。我们使用真正的 Gemini 2.5 Flash 推理超过 10 次迭代来测量完整的协调器到专家的委托。表 7 详细列出了时间预算。

即使在 p99 下,AIP 协议开销也小于总端到端延迟的 0.13%。平均开销为 2.351 毫秒,而平 均总开销为 2,749 毫秒。 LLM 推理在三个数量级上占主导地位:编排器调用平均为 1,020 毫秒 ,专家平均为 1,727 毫秒,合计计算时间

12

[Source page 13]

**表 7:使用 Gemini 2.5 Flash 的多代理委派(10 次迭代)。所有值均以毫秒为单位。**

Component Mean Min Max

AIP create 0.385 0.146 0.934 AIP delegate 0.510 0.248 0.820 AIP verify 1.455 0.650 2.340

AIP total 2.351

LLM orchestrator 1,019.886 832.813 1,293.494 LLM specialist 1,727.052 1,557.999 1,897.933

LLM total 2,747.038

End-to-end total 2,749.476 2,500.0 3,010.7

## AIP as % of total 0.086% p99: 0.127%

**表 8:对抗性安全评估(每次攻击 100 次迭代,总共 600 次)。拒绝率显示为被阻止的尝试的 比例。**

Attack Description AIP Unsigned JWT AIP Unique Defense

Scope widening Agent invokes tool:email when only tool:search was delegated 100% 0% 100% Chained Datalog checks en-force scope at every delega-tion hop

Depth violation Second delegation attempted when max_depth=1 100% 0% 0% max_depth in authority block prevents unbounded delega-tion

Expired token replay Token with exp=now-60s presented for verification 100% 0% 100% Both compact (JWT exp) and chained (Datalog time check) enforce expiry

Wrong key verification Token signed by key A, verified against un-related key B 100% 0% 100% Ed25519 signature binding at every layer

Empty context (audit evasion) Delegation with empty context string to evade audit trail 100% 0% 0% Mandatory non-empty con-text on every delegation en-forces audit provenance

Token forgery Base64 token tampered (character flip), then verified 100% 0% 100% Biscuit signature covers every block; any tampering is de-tected

Total (600 attempts) 100% 0% 67%

## 占总时间的 99.91%。 AIP 的结构优势很明显:因为验证纯粹是本地的(没有授权服务器往返) ,协议开销随加密操作而不是网络延迟而变化。

## 5.5 对抗性安全评估(H4)

我们针对六种攻击类别评估了 AIP,每次攻击进行 100 次迭代(总共 600 次尝试),采用三种 部署配置:AIP(紧凑 + 链式)、未签名(无身份验证)和普通 JWT(无 AIP 委托语义的标准 签名 JWT)。表 8 报告了拒绝率。 AIP 拒绝了所有六个类别的 600/600 次攻击尝试。未签名的部署拒绝了 0/600,这证实在没 有任何身份验证层的情况下,所有攻击都会成功。普通 JWT 部署捕获了六种攻击类型中的四种 (范围扩大、过期令牌重放、错误密钥验证和令牌伪造),但错过了两种:深度违规和空上下 文审计规避。这两个失败在结构上很重要。标准 JWT 没有委托深度的概念,因此没有强制执行 max_depth 约束的机制。 JWT 也没有强制性上下文要求,因此代理可以

## 13

[Source page 14]

默默地委托,而不记录审计跟踪。 AIP 通过强制委托上下文和权限块中的有限深度来独特地防 御深度违规和审计规避,这些攻击是未签名的或仅 JWT 部署都无法检测到的。

## 5.6 证据总结

支持 H1:在微基准测试中,紧凑验证为 0.049 毫秒(Rust)和 0.189 毫秒(Python)。在通过 HTTP 进行的实际 MCP 部署中,紧凑模式会增加 0.222 毫秒,链式模式会增加 0.180 毫秒,两 者均为亚毫秒级。令牌大小为 356 字节(紧凑),并在链式模式下线性缩放。 支持 H2:微基准测试确认线性缩放。令牌大小以每个块 340-380 字节的速度增长。验证延 迟呈线性增长,在深度 5 处达到 0.745 毫秒(Rust)。在 100/100 测试用例中强制执行范围衰减 。 支持 H3:使用真正的 Gemini 2.5 Flash 推理,AIP 增加了 2.351 毫秒的平均开销,而总延迟 为 2,749 毫秒,占端到端时间的 0.086%(p99 时为 0.127%)。协议开销比 LLM 推理小三个数 量级。 支持 H4:AIP 拒绝了六种攻击类别中的 600/600 次对抗性尝试。普通 JWT 遗漏了 AIP 链式 委托模型独特检测的两个类别(深度违规、空上下文审计规避)。未签名的部署错过了所有六 个。

## 6 威胁模型

本节定义了与代理委托相关的七个对手类别,并描述了 AIP 阻止、检测或不解决每个类别的特 征。

恶意委托者(范围扩大)。 Biscuit 的检查所有区块语义会阻止受委托者试图将其授权范围扩大 到父区块的权限之外:授权者评估链中的每个区块,并拒绝任何与早期衰减相矛盾的事实。这 是一种加密保证,而不是运行时策略。然而,受委托者在其授予的范围内进行恶意行为(例如 ,出于有害目的调用允许的工具)超出了令牌层的范围。

身份主机受损(DNS 劫持)。破坏基于 DNS 的身份主机的攻击者可以提供伪造的身份文件。 AIP 不能阻止这种攻击,但文档自签名(第 3.1 节)可以进行检测:除非攻击者还拥有代理的 私钥,否则伪造的文档将无法通过签名验证。如果攻击者持有实际的私钥,则身份将被完全泄 露,并且 AIP 无法提供任何防御。

重放攻击者。捕获并重放 IBCT 的攻击者可以通过短暂的令牌过期来部分缓解。过期时间戳已 过的令牌在验证过程中将被拒绝。然而,令牌的 TTL 窗口内的实时重放并不能仅由令牌来阻止 ;传输层保护(TLS、随机数绑定)提供主要防御。

不诚实的验证者。跳过签名检查、忽略策略评估或接受过期令牌的验证者可以授予未经授权的 访问权限。 AIP 假设验证者是可信的并且正确实施。验证者合规性是通过一致性测试和参考实 现解决的操作问题,而不是协议可以通过加密方式强制执行的属性。

欺诈性完成块。默认情况下,完成块是自我报告的(第 3.3 节):执行代理签署自己的结果声 明。 AIP 提供归属绑定(签名识别提出索赔的人),但不能防止不诚实的代理人歪曲结果。会 签和第三方证明提供了更强的保证,但在 v1 中是可选的。

14

[Source page 15]

**表 9:威胁模型摘要。每一行将对手映射到 AIP 阻止、检测或不解决的问题。**

Adversary Prevented Detected Not Ad-dressed

Scope widening Datalog check-all-blocks

– Misuse within scope

DNS hijack – Self-signature mismatch Key compro-mise Replay Expiry check – Real-time re-play in TTL Dishonest verifier – Conformance tests Skipped checks Fraudulent com-pletion – Attribution binding Fabricated re-sults Colluding agents – Audit trail In-scope col-lusion DoS via Datalog Profile limits Iteration cap Novel eval ex-ploits

串通的次级代理人。 AIP 无法阻止授权链中的两个或多个代理串通滥用授予的权限。委托链记 录谁委托给谁,通过审计跟踪分析提供部分检测,但授权范围内的共谋超出了协议的威胁模型 。

通过策略复杂性进行 DoS。策略配置文件系统可以部分缓解攻击者使用深度嵌套的数据记录规 则制作令牌以耗尽验证器 CPU 的情况。简单配置文件仅生成四个具有有限评估的规范检查模板 。高级配置文件允许完整的数据记录,但评估上限为 1,000 次迭代。执行配置文件限制的验证 者限制了最坏情况下的评估成本。

概括。表 9 提供了威胁模型的简要概述。

## 7 局限性

有限的生产部署数据。虽然第 5 节包括真实的 HTTP 传输和真实的 LLM 推理(Gemini 2.5 Flas h),但评估是在具有本地主机网络的单台机器上进行的。我们尚未在具有真实用户流量、跨 数据中心网络或持续负载的生产多代理系统中部署 AIP。性能特征代表加密和协议开销,但不 捕获生产网络条件。

数据记录验证器的复杂性。链接模式下的饼干数据记录验证器是一个潜在的攻击面。具有 深度嵌套或递归策略规则的恶意制作的令牌可能会在验证过程中消耗过多的 CPU。高级策略配 置文件将评估上限限制为 1,000 次迭代,而简单配置文件(仅生成四个规范模板)完全消除了 这种风险。我们建议将 Simple 作为所有部署的默认设置。

完成区块是自我报告的。默认情况下,完成块由执行代理签名,执行代理是报告工作的一 方(第 3.3 节)。在我们早期关于起源悖论的工作中(Prakash,2025c),我们证明了自称的质 量会系统地选择最差的代表,这强化了独立验证的必要性。会签和第三方证明作为信任升级选 项存在,但在 v1 中并未强制执行。不诚实的代理可能会歪曲其结果哈希或成本,而不会被加 密层单独检测到。

15

[Source page 16]

没有撤销基础设施。 AIP v1 依赖于短期令牌(不到一小时)而不是吊销检查。对于需要立 即密钥泄露响应的场景,身份文档可以声明 CRL 端点,但没有参考实现强制执行 CRL 检查。 完全撤销基础设施已推迟到 v2。

DNS 信任锚漏洞。基于 DNS 的身份 (aip:web) 继承了 DNS 漏洞,包括劫持和缓存中毒。即 使传输受到损害,文档自签名(第 3.1 节)也会检测到内容篡改,但这种防御需要验证者实际 检查签名。验证者合规性是一个操作问题,而不是加密保证。

没有做好后量子准备。 AIP v1 专门使用 Ed25519。不支持后量子签名方案。算法敏捷性( 通过协商支持多种签名算法)被推迟到未来版本。选择仅 Ed25519 可以简化实施并避免算法协 商的复杂性,但如果具有量子能力的对手成为实际威胁,则会产生迁移负担。

## 8 结论

我们引入了在代理身份协议(AIP)中实现的调用绑定功能令牌(IBCT)。 IBCT 将身份、衰 减授权和来源融合到以两种线路格式运行的单个仅附加链中:用于单跳 MCP 调用的紧凑模式 (JWT,356 字节,Rust 中的 0.049 毫秒验证)和用于带有审计跟踪的多跳委托的链式模式( 带有数据日志策略的 Biscuit,每块 340-380 字节的线性缩放)。 Python 和 Rust 的参考实现通 过 78 项测试展示了跨语言互操作性。

在通过 HTTP 进行的实际 MCP 部署中,AIP 比未经身份验证的基线增加了 0.22 毫秒的开销 。在使用 Gemini 2.5 Flash 推理的真实多代理部署中,AIP 增加了 2.35 毫秒的开销(总延迟的 0 .086%),从而确认身份验证不是瓶颈。对 600 次攻击尝试的对抗性评估显示 100% 的拒绝,其 中 AIP 的链式委托模型独特地捕获了两个类别(委托深度违规和审计规避)。

接下来是三个后续步骤。首先,A2A 协议绑定需要针对生产跨组织委托工作流程进行验证 。其次,AIP 完成块和 LDP(Prakash,2025b)之间的起源桥梁应形式化为联合规范。第三, 与真实 OAuth 2.1 基线(而不是无身份验证和普通 JWT)进行受控比较将量化生产设置中的延 迟和表现力权衡。

## 参考

人为的。模型上下文协议规范。 https://modelcontextprotocol.io/,2024。

阿纳尔·伯吉森、乔·吉布斯·波利茨、埃尔法·埃尔林森、安库尔·塔利、迈克尔·弗拉布尔和马克· 兰茨纳。马卡龙:带有上下文警告的 Cookie,用于在云中进行分散授权。在 Network and Distributed System Security Symposium,2014 年。

A·克鲁兹。 OAuth 2.0 的代理授权配置文件 (AAP)。 IETF 互联网草案 Draft-aap-oauth-profile- 20 26 年 1 月。

Eclipse 基金会。饼干授权令牌规范。 https://www.biscuitsec.org/,2024 年。

谷歌。代理到代理 (A2A) 协议。 https://a2a-protocol.org/,2025。阿布舍克·戈斯瓦米。安全意图 协议:JWT 兼容的代理身份和工作流程管理。 IETF 互联网草案 Draft-goswami-agentic-jwt-00, 2026 年。

迪克·哈特、亚伦·帕雷茨基和托斯顿·洛德施泰特。 OAuth 2.1 授权框架。 IETF 互联网草案 Draft -ietf-oauth-v2-1-15,2026 年。

16

[Source page 17]

互联网工程任务组。 AI 代理的 SCIM 配置文件。 IETF 互联网草案,2026 年。代理配置生命周期管理。

IETF OAuth 工作组。代理的交易代币。 IETF 互联网草案 Draft-oauth- transaction-tokens-for-age nts-04, 2026。

彼得·卡塞尔曼、约翰·隆巴多、雅罗斯拉夫·罗索玛科和布莱恩·坎贝尔。 AI代理身份验证和授权 。 IETF 互联网草案 Draft-klrc-aiagent-auth-00,2026 年。

诺斯蒂克。 MCP 服务器安全扫描,2025 年。对大约 2,000 个 MCP 服务器的扫描发现全部缺乏 身份验证。

万事达。代理商务的可验证意图,2025 年。代理发起的交易的加密审计跟踪。

巴拉兹·内梅蒂。代理身份和发现 (AID)。 IETF 互联网草案 Draft-nemethi-aid-agent-identity-disco very-00,2026 年。

## Y. Ni 和 C. P. Liu。 WIMSE 对 AI 代理的适用性。 IETF 互联网草案 Draft-ni-wimse-ai-agent-iden tity-02,2026 年。

苏尼尔·普拉卡什。协商集体智慧:结构化多主体推理框架。 arXiv preprint arXiv:2603.11781,2 025a。

苏尼尔·普拉卡什。 LLM 代理的身份感知委托:具有结构化来源的协议级方法。 arXiv preprint arXiv:2603.08852,2025b。

苏尼尔·普拉卡什。出处悖论:为什么自诩的质量会系统地选择最差的代表。 arXiv preprint arXiv:2603.18043,2025c。

安德斯·朗格伦、布雷特·乔丹和塞缪尔·厄特曼。 JSON 规范化方案 (JCS)。 RFC 8785,https://w ww.rfc-editor.org/rfc/rfc8785,2020。

SPIFFE 项目。适合所有人的安全生产身份框架 (SPIFFE)。 https://spiffe.io/,2024 年。

内纳德·托马舍夫、马蒂亚·富兰克林和西蒙·奥辛德罗。智能AI代表团。 arXiv preprint arXiv:2602.11865,2026 年。

UCAN 工作组。用户控制授权网络 (UCAN) 规范。 https://ucan. xyz/规范/,2024 年。

万维网联盟。去中心化标识符(DID)v1.1。 https://www.w3.org/TR/did-1.1/,2026。W3C 候选 推荐。

17
