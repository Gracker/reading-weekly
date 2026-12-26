# Claude Managed Agents 的安全与 IAM 角色

一个 session 涉及三个身份：发送 API 请求的调用方、服务所假定的 session role，以及 tool runner 运行时所用的身份。为每个身份各用一个单独的角色，每个角色只给它需要的东西。[设置权限和前置条件](claude-managed-agents-bedrock-account-setup.md)会创建全部三个。

| 身份 | 用途 |
| --- | --- |
| 调用方 | 为你的应用的 API 请求签名。需要各 API 操作。设置 agent 的角色，或创建 session 时再次指定它，需要 `iam:PassRole`。继承 agent 角色的 session 不需要。 |
| Session role | 服务假定它来调用模型、调用 AgentCore Gateway，以及在你的 AgentCore Runtime 上启动和停止 session 的容器。当你创建带 S3 文件夹或文件的 session 时，服务还会假定它来读取 runtime 的平台版本。 |
| Tool runner role | 在 AgentCore 上，是 tool runner 的容器运行所用的角色，也是它访问 session 的 S3 文件夹和文件所用的角色。自托管时，是一个只允许连接的角色，tool runner 用它签名自己的连接。 |

## 签名请求
<a name="claude-managed-agents-bedrock-security-sign-requests"></a>

每个请求都用 AWS Signature Version 4 签名，服务名为 `bedrock`，区域为你端点所在的区域。使用临时凭证时，把 session token 放在 `x-amz-security-token` 里。你不需要 Anthropic API key。

只有 IAM 角色凭证能调用该 API。用 IAM 用户或根用户凭证签名的请求返回 HTTP 403，因为服务把每个 agent、session 和事件都记录为由某个角色创建。

**注意**  
使用来自你身份提供方（IdP）的用户 JSON Web Token（JWT），让 session 代表终端用户行动，只在私有预览中提供。申请访问请联系 [AWS Support](https://console.aws.amazon.com/support/home)或你的 AWS 客户团队。

## Session role
<a name="claude-managed-agents-bedrock-security-the-session-role"></a>

agent 的 session role 必须与调用方在同一账户。创建 agent（CreateAgent）时通过 `execution_identity` 设置一个角色。session 以该角色运行，除非其创建请求在 `execution_identity` 或 `x-amz-role-arn` 请求头里指定了账户内的另一个角色，这需要对该角色的 `iam:PassRole`。session 创建后角色不能更改。UpdateSession 拒绝请求体或请求头里的角色，session 也没有 IAM 默认角色。管理员可以用 UpdateAgent 给 agent 设置新角色，这需要对该角色的 `iam:PassRole`。新角色作用于未来的 session，已有 session 保留启动时的角色。agent 的角色不能被清除。

它的信任策略写明 Amazon Bedrock 的服务主体，并带有 `aws:SourceAccount` 和 `aws:SourceArn`，这样服务只能为你自己账户里的 session 假定你的角色。完整策略见[在控制台里设置，第 1 步](claude-managed-agents-bedrock-account-setup.md#claude-managed-agents-bedrock-account-setup-step-1-create-the-session-role)。

每个 session role，包括你在 session 上指定的任何角色，都必须带标签 `ManagedAgentsExecutionRole`，值为 `enabled`。服务只假定带这个标签的角色，所以它不能用你其他信任 Amazon Bedrock 服务主体的角色，比如 Amazon Bedrock Agents 或知识库用的角色。只给你信任、可以决定服务能用哪些角色的主体授予 `iam:TagRole` 和 `iam:UntagRole`。

| 权限 | 原因 |
| --- | --- |
| 对推理配置文件、`anthropic.*` 基础模型，以及使用该角色的 session 所属的 project（全部 project 用 `project/*`）的 `bedrock:InvokeModel, bedrock:InvokeModelWithResponseStream` | 模型调用。服务使用跨区域推理配置文件，所以基础模型语句写明每个区域。Amazon Bedrock 还会针对 session 的 project 检查每次模型调用。见 [Project](#claude-managed-agents-bedrock-security-projects)。 |
| 对你的 runtime 及其端点的 `bedrock-agentcore:InvokeAgentRuntime`、`bedrock-agentcore:StopRuntimeSession` | 启动和停止每个 session 的容器。自托管 session 不需要。 |
| 对某个 gateway 的 `bedrock-agentcore:InvokeGateway` | 仅当你的 agent 使用该 gateway 的工具时。 |
| 对你的 runtime 的 `bedrock-agentcore:GetAgentRuntime` | 仅用于带 S3 文件夹或文件的 session。创建这类 session 时，服务用一个除此之外什么都做不了的凭证读取 runtime 的平台版本，如果 runtime 是 V1 则拒绝该 session。每次读取都是你 CloudTrail 里的一条 `GetAgentRuntime` 事件。没有这个权限时，在这类 session 被创建期间，你每个 runtime 和角色最多大约每五分钟看到一次 `AccessDenied`；而 V1 runtime 上的 session 能创建成功，但每次容器启动都失败。 |

一个 agent 接受一个角色，即 `execution_identity`。session 默认以该角色运行。IAM CreateSession 可以改为指定账户内的另一个角色，这需要对该角色的 `iam:PassRole`。

## 调用方的权限
<a name="claude-managed-agents-bedrock-security-the-caller-s-permissions"></a>

每个路由有自己的 IAM 操作，名为 `bedrock:<Verb>Anthropic<Noun>`，共享的 Amazon Bedrock 标签操作除外（见[资源标签](#claude-managed-agents-bedrock-security-resource-tags)）。`bedrock:*Anthropic*` 授予 Claude Managed Agents 的操作，以及名字里含 `Anthropic` 的任何其他现有或未来的 Amazon Bedrock 操作。这包括 `bedrock:CreateAnthropicSessionConnection`，即 tool runner 的操作，所以[在控制台里设置，第 5 步](claude-managed-agents-bedrock-account-setup.md#claude-managed-agents-bedrock-account-setup-step-5-give-your-applications-permission-to-call-the-api)里的调用方策略拒绝了它。动词通配符如 `bedrock:Get*`、`bedrock:List*` 和 `bedrock:Create*` 也会授予匹配的 Claude Managed Agents 操作。通配符只授予你信任其拥有全部这些操作的角色；当策略必须限制对 Claude Managed Agents 的访问时，使用明确的操作名。

| 范围 | 操作 | 资源 |
| --- | --- | --- |
| Agents | `CreateAnthropicAgent` | 新 agent 的 ARN 前缀（`…/anthropic-agent/*`）、模型的推理配置文件 ARN、`mcp_servers` 里的每个 AgentCore Gateway、`s3_mount` skill 的每个 S3 文件夹，以及 `multiagent` 列表调用的每个 agent |
| Agents | `UpdateAnthropicAgent` | 该 agent，以及更新所设置的推理配置文件、gateway、S3 skill 文件夹和被调用的 agent |
| Agents | `ListAnthropicAgents` | project |
| Agents | `GetAnthropicAgent`、`ArchiveAnthropicAgent`、`ListAnthropicAgentVersions` | agent |
| Sessions | `CreateAnthropicSession` | 新 session 的 ARN 前缀（`…/anthropic-session/*`）、主 agent 及它直接调用的 agent、挂接的记忆存储、父 AgentCore Runtime ARN（命名端点时也是）、或确切的自托管 ARN；对于覆盖项，还有模型的推理配置文件（它带有主 agent 的标签）、`mcp_servers` 里的每个 AgentCore Gateway、`s3_mount` skill 的每个 S3 文件夹，以及请求自身 `s3_mount` 和 `s3_object` `resources` 条目里的每个 S3 文件夹或对象 |
| Sessions | `ListAnthropicSessions` | project |
| Sessions | `GetAnthropicSession`、`DeleteAnthropicSession`、`ArchiveAnthropicSession` | session |
| Sessions | `UpdateAnthropicSession` | session 及其创建自的 agent（每次更新都检查），以及 `mcp_servers` 补丁所设置的每个 AgentCore Gateway。`agent_id` 不是请求属性。 |
| Events | `GetAnthropicSessionEvents`、`SendAnthropicSessionEvents`、`GetAnthropicSessionEventsWithResponseStream` | session |
| Threads | `GetAnthropicSessionThreads`、`GetAnthropicSessionThread`、`ArchiveAnthropicSessionThread`、`GetAnthropicSessionThreadEvents`、`GetAnthropicSessionThreadEventsWithResponseStream` | session |
| Memory stores | `CreateAnthropicMemoryStore` | project 里的任意记忆存储：`<project ARN>/anthropic-memory-store/*` |
| Memory stores | `ListAnthropicMemoryStores` | project |
| Memory stores | `GetAnthropicMemoryStore`、`UpdateAnthropicMemoryStore`、`ArchiveAnthropicMemoryStore`、`DeleteAnthropicMemoryStore` | 记忆存储 |
| Memories | `GetAnthropicMemories`、`GetAnthropicMemory`、`GetAnthropicMemoryVersions`、`GetAnthropicMemoryVersion` | 记忆存储 |
| Memories | `CreateAnthropicMemory`、`UpdateAnthropicMemory`、`DeleteAnthropicMemory`、`RedactAnthropicMemoryVersion` | 记忆存储 |
| Tool runner | `CreateAnthropicSessionAttachment`，用于自托管 tool runner 的激活 | session |
| Tool runner | `CreateAnthropicSessionConnection`，用于 tool runner 到服务的连接。只授予 tool runner 的角色。 | session |
| Projects | `PutAnthropicEncryptionConfiguration`、`GetAnthropicEncryptionConfiguration` | project 的加密配置：`<project ARN>/anthropic-encryption-configuration/default` |

资源 ARN 嵌套在 project 之下：

| 资源 | ARN |
| --- | --- |
| Project | `arn:aws:bedrock:<region>:<account>:project/<project id>` |
| Agent | `<project ARN>/anthropic-agent/<agent id>` |
| Session | `<project ARN>/anthropic-session/<session id>` |
| Memory store | `<project ARN>/anthropic-memory-store/<memory store id>` |
| Self-hosted environment | `<project ARN>/anthropic-self-hosted` |
| Encryption configuration | `<project ARN>/anthropic-encryption-configuration/default` |

所以一个策略可以用 `.../project/prod/anthropic-session/*` 授予一个 project 的 session，也可以让观察者流式读取某个 session 的事件，却不让它发送任何事件。记忆（memory）没有自己的 ARN，所以记忆操作写它所在的存储。

创建 agent、记忆存储或 IAM session 时，检查针对的是被创建资源的 ARN，其未知 ID 用 `*` 代替，比如 `.../project/prod/anthropic-agent/*`。只写 `.../project/prod` 的策略不允许创建。只写 project ARN 的 `Deny` 也不会拒绝创建。用 `.../project/prod/*` 或该类型的前缀。

创建挂接记忆存储的 session，需要对该存储的 `bedrock:CreateAnthropicSession`。条件键 `bedrock:AnthropicMemoryStoreAccess` 对每个挂接单独求值，取值为 `ReadOnly` 或 `ReadWrite`。API 的 `access` 取值仍是 `read_only` 和 `read_write`，缺省或为 null 的 `access` 映射到 `ReadWrite`。用这个条件键可以把调用方限制为只读挂接。IAM 创建时数字型 `access` 值会被拒绝。上面的记忆操作管的是对记忆的直接 API 调用。

对 AgentCore，在 runtime ARN 上授予 `bedrock:CreateAnthropicSession`，即使 `environment_id` 选的是该 runtime 的一个命名端点。服务会保留你为调用选择的端点，但调用方的 CreateSession 权限控制的是整个 runtime。自托管时，在 `<project ARN>/anthropic-self-hosted` 上授予该操作。新 session 的 ARN 前缀和参与的 agent 也需要授权，而且所有必需资源都必须被允许，session 才能创建。把命名端点的 CreateSession 允许和拒绝移到父 runtime ARN 上。只允许某个端点并不授予对 runtime 的访问；runtime 被允许时，拒绝某个端点也不限制端点选择。

IAM 创建 agent 必须指定角色。创建 agent 需要对该角色的 `iam:PassRole`，其中 `iam:PassedToService` 设为 `bedrock.amazonaws.com`，`iam:AssociatedResourceArn` 为 agent 的 ARN。没有它的调用方会在任何内容写入 agent 之前收到 403。设置角色的 agent 更新以同样方式检查 `iam:PassRole`。创建指定了角色（agent 的或另一个）的 IAM session，需要对该角色的 `iam:PassRole`，`iam:AssociatedResourceArn` 为新 session 的 ARN。继承 agent 角色的 session，以及 session 更新，不需要 `iam:PassRole`。

### 限制 session 覆盖项
<a name="claude-managed-agents-bedrock-security-limit-session-overrides"></a>

创建或更新 session 时，改变其 agent 副本的请求会针对 agent 的 ARN，用以下 Bool 条件键检查。每个键在请求设置了该字段时为 `true`，即使设成 `null` 或空列表；请求省略该字段时为 `false`。

| 条件键 | 字段 | 发送于 |
| --- | --- | --- |
| `bedrock:AnthropicAgentsOverrideModel` | `model` | `CreateAnthropicSession` |
| `bedrock:AnthropicAgentsOverrideSystem` | `system` | `CreateAnthropicSession` |
| `bedrock:AnthropicAgentsOverrideSkills` | `skills` | `CreateAnthropicSession`，以及 `UpdateAnthropicSession`（在后者中始终为 `false`） |
| `bedrock:AnthropicAgentsOverrideTools` | `tools` | `CreateAnthropicSession` 和 `UpdateAnthropicSession` |
| `bedrock:AnthropicAgentsOverrideMcpServers` | `mcp_servers` | `CreateAnthropicSession` 和 `UpdateAnthropicSession` |

下面这条语句拒绝某个 agent 的 session 覆盖它的工具，并允许它的其他 session：

```json
{
  "Effect": "Deny",
  "Action": ["bedrock:CreateAnthropicSession", "bedrock:UpdateAnthropicSession"],
  "Resource": "arn:aws:bedrock:us-west-2:111122223333:project/default/anthropic-agent/agent_...",
  "Condition": { "Bool": { "bedrock:AnthropicAgentsOverrideTools": "true" } }
}
```

每个要禁止的字段用一条单独的 `Deny`。条件里带多个键的语句只在全部匹配时才匹配。session 还可以固定 agent 的旧版本，这可能在完全不设置上述任何字段的情况下带进其他工具或 skills。

这些操作名是预览期的，正式发布前可能变更。

## Project
<a name="claude-managed-agents-bedrock-security-projects"></a>

每个 agent 和 session 都属于一个 Amazon Bedrock project。请求在 `anthropic-workspace-id` 请求头里指定它，可以是 project ID 或 project ARN；不带该请求头时走 `default` project。资源只能在它自己的 project 里找到，所以同一个 ID 在另一个 project 的请求里是 404。把 project 和 IAM 一起用来隔离团队或环境。

session 的模型调用会写明它的 project，Amazon Bedrock 以 session role 在该 project 的 ARN 上授权每次调用。所以 session role 决定了哪些 project 的 session 能调用模型。`project/*` 允许账户和区域内的所有 project。project ARN 列表只允许列出的 project。把 `project/default` 留在列表里。角色不允许其 project 的 session，每一轮都会以 `model_request_failed_error` 失败。

project 不会隔开 AgentCore Runtime。runtime 属于你的账户，不属于某个 project，所以任何 project 里的 session 都可以使用账户和区域内、调用方和 session role 都被允许使用的任何 runtime。调用方需要对该 runtime ARN 的 `bedrock:CreateAnthropicSession`，session 指定其某个端点时也一样。session role 需要对该 runtime 及其端点的 `bedrock-agentcore:InvokeAgentRuntime` 和 `bedrock-agentcore:StopRuntimeSession`。[在控制台里设置，第 5 步](claude-managed-agents-bedrock-account-setup.md#claude-managed-agents-bedrock-account-setup-step-5-give-your-applications-permission-to-call-the-api)里的调用方策略授予了 `runtime/*`，所以如果 session role 也能调用每个 runtime，一个 project 里的调用方就可以在另一个 project 的 runtime 上启动 session。

要让每个 project 的 runtime 只归自己用：
+ 给每个 project 它自己的 session role，其策略只写该 project 的 runtime 及其端点。
+ 用该 project 的 session role 创建该 project 的 agent。不指定角色的 session 以其 agent 的角色运行，不做 `iam:PassRole` 检查。
+ 给每个 project 的调用方一个只写该 project、其 runtime 及其 session role 的策略，替代调用方策略里的 `project/*`、`runtime/*` 和 `iam:PassRole` 语句。加一条更窄的策略不会收回更宽策略允许的东西。

自托管环境已经属于它的 project，所以 session 只能用自己 project 的自托管环境。

## 资源标签
<a name="claude-managed-agents-bedrock-security-resource-tags"></a>

在开启了标签功能的地方，agent、记忆存储和 session 都接受 AWS 标签。在那里，资源的标签决定对其操作的 IAM，即 `aws:ResourceTag/<key>`；创建请求的标签是 `aws:RequestTag/<key>` 和 `aws:TagKeys`。

创建资源时设置它的标签，在 `POST /agents`、`POST /memory_stores` 或 `POST /sessions` 里加顶层的 `"tags": {"team": "blue"}`。或者之后用它的标签路由设置，其中 `<type>` 为 `agents`、`memory_stores` 或 `sessions`：

| 请求 | IAM 操作 |
| --- | --- |
| 带 `{"tags": {"team": "blue"}}` 的 `POST /<type>/{id}/tags` | `bedrock:TagResource` |
| 带 `{"tag_keys": ["team"]}` 的 `POST /<type>/{id}/untag` | `bedrock:UntagResource` |
| `GET /<type>/{id}/tags` | `bedrock:ListTagsForResource` |

设置了标签的创建还会针对新资源检查 `bedrock:TagResource`。这些是 Amazon Bedrock 的共享标签操作。`bedrock:*Anthropic*` 不授予它们，而 `"Resource": "*"` 上的语句会在每个 Amazon Bedrock 资源上授予它们，所以要写明三个 ARN 前缀：`.../project/*/anthropic-agent/*`、`.../project/*/anthropic-memory-store/*` 和 `.../project/*/anthropic-session/*`。

在依赖标签把某个主体挡在资源之外之前，先弄清它们决定了什么：
+ **session 的标签是它自己的。** session 不会继承其 agent 的标签。它持有 agent 配置的一份副本，包括系统提示词和工具，`GetAnthropicSession` 会返回这些。读取 session、它的事件和它的 thread，以及向它发送事件，都只按 session 自己的标签决定。更新 session 还会检查它的 agent。所以以 agent 的标签为键的 `Deny` 能挡住来自该 agent 的新 session，却挡不住读取已从它创建的 session。创建 session 时，像给 agent 打标签那样给 session 打标签。IAM 无法比较 session 的标签与其 agent 的标签，所以创建 session 的角色决定这些标签。
+ **对 session 而言，记忆存储的标签只在 session 创建时起决定作用。** 它们不决定 session 的 agent 之后在存储里读写什么。你自己对存储记忆 API 的调用按它的标签决定，和其他资源一样。
+ **AgentCore Runtime 的标签不会被读取。** 创建 session 检查 runtime 时，视它为没有标签。以 runtime 标签为键的 `Deny` 挡不住该 runtime 上的 session，以它为键的 `Allow` 反而会拒绝该 session。改写 runtime 的 ARN。
+ **tool runner 的连接在它连接时决定，** 按 session 的标签。标签变化不会关闭已经打开的连接。
+ **标签变化不是立即生效的。** 资源标签的变化在 IAM 里可能需要最多 15 分钟才生效，新资源的标签也一样。在此之前，请求可能按资源更早的标签决定，或者刚创建时按没有标签决定。需要 `Deny` 立刻生效的地方，写主体或资源的 ARN，别写标签。
+ **列表不做过滤。** `ListAnthropicAgents`、`ListAnthropicMemoryStores` 和 `ListAnthropicSessions` 按 project 检查，列出其中的每个资源，不带内容或标签。列表不该显示某个资源的地方，把 list 操作也拒绝掉。
+ **在此预览中不要依赖 project 的标签。** 在一些区域 project 不能打标签，此时它被当作没有标签来决定。

这些策略容易出错：
+ **把标签操作和你保护的操作一起拒绝。** 能去掉资源标签的主体可以移除 `Deny` 所依据的标签，能给它打标签的主体可以添加 `Allow` 需要的标签。在每条以 `aws:ResourceTag/<key>` 为键的 `Deny` 里写上 `bedrock:TagResource` 和 `bedrock:UntagResource`，并用 `aws:RequestTag/<key>` 和 `aws:TagKeys` 对每次授予 `bedrock:TagResource` 加条件，限定它可设置的标签。
+ **把请求标签条件加在** **`CreateAnthropicSession`** **上，放在针对 session ARN 的语句里。** session 创建会针对新 session 的 ARN、它的每个 agent、每个记忆存储、它的环境，以及模型覆盖项的推理配置文件检查，而只有 session 这一处的检查带有请求的标签。在 `"Resource": "*"` 上，要求请求标签的 `Allow` 不匹配针对 agent、记忆存储或环境的检查，所以单靠它不允许任何 session 创建。要求请求标签的 `Deny` 则匹配它们，拒绝所有 session 创建，无论有没有标签。下面这条 `Deny` 拒绝没有设置 `team` 的 session 创建：

```json
{
  "Effect": "Deny",
  "Action": "bedrock:CreateAnthropicSession",
  "Resource": "arn:aws:bedrock:us-west-2:111122223333:project/*/anthropic-session/*",
  "Condition": { "Null": { "aws:RequestTag/team": "true" } }
}
```

agent 创建的方式相同。它针对新 agent 的 ARN、其模型的推理配置文件、每个 gateway，以及其 `multiagent` 列表调用的每个 agent 检查，只有 agent 这一处的检查带有请求的标签。把请求标签条件放在 `.../project/*/anthropic-agent/*` 语句里的 `CreateAnthropicAgent` 上。
+ **只差大小写的标签键对 IAM 是同一个键，** 比如 `team` 和 `Team`。创建或标签变更的标签里写了两个这样的键，返回 400 `invalid_request_error`；标签变更添加一个资源已以另一种大小写持有的键，也一样。已经同时持有两者的资源会同时保留两者，直到其中一个被移除，在此之前，以任一为键的 `Deny` 都可能漏掉它。资源在同时发生的两次标签变更中各得到一种大小写的情况，也是如此。

## 责任共担
<a name="claude-managed-agents-bedrock-security-shared-responsibility"></a>

**重要**  
**此预览中没有按用户的隔离。** 访问由 IAM 角色和 project 决定，不由单个用户决定。任何能用某个 project 的权限调用该 API 的人，都能查看、使用、更改和删除其中的每个 agent、session 和记忆存储，包括别人创建的 session。只有在可以完全访问彼此的 agent 和 session 时，才把人和应用放进同一个 project。

**AWS 负责安全的部分**
+ API 和 agent 循环，运行在 Amazon Bedrock 里。
+ 服务保存的 session 数据，以及账户之间的隔离。project 内部用户之间没有隔离。
+ 对你账户的访问，服务只通过你创建并传入的 session role 获得；如果你设置了客户托管密钥，还通过密钥角色和你调用方的 AWS KMS 权限获得（见[静态加密](claude-managed-agents-bedrock-encryption.md)）。

**你负责的部分**
+ **你环境的镜像和主机：** 装了什么、tool runner 以哪个用户运行，以及自托管时机器的加固。
+ **tool runner 能访问的凭证：** tool runner 角色的权限，或自托管 tool runner 的用户能读到的任何东西。
+ 你环境的**网络出站**。
+ **你的 IAM 角色和策略：** 调用方、session role 和 tool runner 的角色。
+ **你的工具写入的数据，** 写到你环境或其他系统的，以及删除它们。
+ **工具审批：** 权限策略，以及改动其他系统的工具里的检查。

## 保护 tool runner
<a name="claude-managed-agents-bedrock-security-protect-the-tool-runner"></a>

tool runner 以自己的用户运行模型要求的每一条命令，命令之外没有任何沙箱，所以命令可以使用该用户能访问的一切。把 tool runner 能访问的一切都当作模型能访问的，也当作任何文本能到达模型的人能访问的：一份文档、一个网页、一个仓库或一次工具结果。
+ **只给 session role 授予** **`bedrock-agentcore:InvokeAgentRuntime`**，**针对 session 的 runtime 及其端点。** 服务以 session role 调用 runtime。你授予它的任何其他人都能凭 session ID 进入某个 session 的沙箱，而 session ID 不是秘密。
+ **自托管时，** 把 tool runner 运行在你自己的文件和凭证够不着的地方。见[模型的命令能访问什么](claude-managed-agents-bedrock-self-hosted.md#claude-managed-agents-bedrock-self-hosted-what-the-model-s-commands-can-reach)。**在 AgentCore Runtime 上，** 让 agent 读取你控制不了的内容之前，先读下面两节。

### 命令在 AgentCore Runtime 上能做什么
<a name="claude-managed-agents-bedrock-security-what-a-command-can-do"></a>

AgentCore Runtime 上的每条命令都有两个事实成立，无论它的权限策略和系统提示词怎么写：
+ **它能拿到 tool runner 角色的凭证。** runtime 的元数据服务把 tool runner 角色的临时凭证给容器里的任何代码，两种网络模式下都是如此。这是 AgentCore Runtime 的工作方式，如 [AgentCore 凭证指南](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/security-credentials-management.html)所述。`bash` 运行的一条命令，以及这条命令启动的任何程序，都能读取它们并使用该角色的每一项权限，在容器里使用，或发送到别处使用。它们在过期前一直有效，session 删除后也一样。
+ **在公有网络模式下，它能连接到互联网上的任意主机。** [设置权限和前置条件](claude-managed-agents-bedrock-account-setup.md)创建的 runtime 使用公有网络模式，它不限制容器连接到哪里。一条命令可以把它读到的东西，包括角色的凭证和 session 的文件，发送到任意主机。

所以引导模型的文本，比如藏在网页或 agent 读取的文件里的指令，可以运行使用角色权限的命令，并把它的凭证或你的数据送出你的账户。关掉 `bash` 能阻止模型运行命令，`always_ask` 让你在每条命令运行前检查它。两者都不限制你允许的命令能做什么。

### 把限制放在容器之外
<a name="claude-managed-agents-bedrock-security-keep-the-limits-outside"></a>

把要紧的限制放进 IAM、你的网络和 agent 调用的系统里。只要 tool runner 角色没有更改它们的权限，命令就一样也改不了。不要给 tool runner 角色 IAM、网络或防火墙的写权限。

1. **agent 不该持有的凭证，别放进容器。** agent 需要调用一个要凭证的系统时，把调用放到 AgentCore Gateway 后面，并在 agent 的 `mcp_servers` 里写明该 gateway，如[添加工具和 skills](claude-managed-agents-bedrock-tools.md)所示。调用 gateway 的是服务，不是 tool runner。后面系统的凭证留在 gateway 那里，在它的目标使用的凭证提供方里，或在带自己执行角色的目标里，比如一个 AWS Lambda 函数。tool runner 里的任何命令都看不到它们。命令必须自己发起调用时，给 tool runner 角色对一个 Lambda 函数的 `lambda:InvokeFunction`，让函数持有凭证。两种做法里参数都由模型写，所以让目标检查参数，拒绝 agent 不可以做的任何事。

1. **只给 tool runner 角色 agent 命令需要的东西。** 加上 `bedrock:CreateAnthropicSessionConnection`，让 tool runner 能连接。不给它本服务的其他任何 API 操作，不给调用 runtime 的权限，Amazon S3 访问也不超出 [S3 文件夹和文件](#claude-managed-agents-bedrock-security-s3-folders-and-files)所示的范围。runtime 上的每个 session 都以它的角色运行，所以需要不同权限、或读取可信程度不同内容的 agent，各用单独的 runtime 和角色。

1. **限制容器能连接到哪里。** 命令不该随意访问互联网时，在你选的子网里以 VPC 网络模式创建 runtime。它的流量随后遵循你的路由表、安全组和网络 ACL，可以经过一台只放行你写明主机的防火墙，比如带域名允许列表的 AWS Network Firewall。tool runner 仍须能向外连接到服务，即 443 端口上的 `bedrock.<region>.amazonaws.com`，所以子网需要到它的路由，比如经由 NAT gateway，或一个开了私有 DNS 的 Amazon Bedrock 接口型 VPC 端点，如 `privatelink` 示例所示。带 S3 文件夹或文件的 runtime 还会访问 Amazon S3。更改 runtime 的网络后，先检查 session 的 tool runner 仍能连接，再依赖它。

### 其他限制
<a name="claude-managed-agents-bedrock-security-other-limits"></a>
+ **系统提示词是请模型守规矩。** 它什么也不强制。把要紧的限制放进 IAM、你给 tool runner 的凭证，以及 agent 改动的系统里，比如仓库的分支保护。
+ **对 tool runner 之外有影响的操作，** 用 `always_ask` 并逐次审批，或在执行操作的工具里检查请求。

## S3 文件夹和文件
<a name="claude-managed-agents-bedrock-security-s3-folders-and-files"></a>

tool runner 以 tool runner 角色挂载 session 的 S3 文件夹并复制其 S3 文件，runtime 上的每个 session 都以该角色运行。tool runner 里的命令能读取角色的凭证并直接调用 Amazon S3，所以文件夹的 `mount_as` 是它挂载时的模式，不是对 S3 的限制。把一个 session 挡在另一个的文件夹之外的是 IAM，挂载不是。策略见[使用 S3 文件夹和文件](claude-managed-agents-bedrock-s3-folders-and-files.md)。
+ **只给 tool runner 角色其 session 需要的东西。** 用 `${aws:AgentCoreRuntimeSourceSid}` 限定每个 session 的文件夹。挂载需要对其文件夹的 `s3:ListBucket`。
+ **在 IAM 里保持 skills 只读。** 以只读方式挂载 skills 文件夹，并且不让角色对任何不该有 session 写入的前缀有写权限。服务只检查一个 session 自己的条目，所以另一个 session 可以把同一文件夹挂成 `read_write`。
+ **限制谁能更新 agent。** 写 agent skills 的人，决定了由它创建的每个 session 的指令和文件夹。
+ **可写文件夹只在输入可信的 session 之间共享。** 一个 session 写进去的东西，之后的每个 session 都会读到。
+ **用每人或每团队一个 runtime 和 tool runner 角色来隔开人们的文件夹，** 并用本 API 上的 IAM 策略隔开他们的 session。
+ **tool runner 角色从本 API 只拿** **`bedrock:CreateAnthropicSessionConnection`**，**不拿调用 AgentCore Runtime 的权限，** 如[保护 tool runner](#claude-managed-agents-bedrock-security-protect-the-tool-runner)所述。
+ **删除 session 不会吊销凭证。** 它停止 session 的容器及其挂载，但容器已持有的凭证在过期前仍然有效。要立刻阻止访问，吊销 tool runner 角色的活跃 session，这会影响该 runtime 上的每个 session。
+ **用创建 session 的账户里的存储桶。** tool runner 把该账户作为它挂载或复制的每个存储桶的预期所有者，所以 Amazon S3 会拒绝另一个账户里的存储桶。

## 数据保护
<a name="claude-managed-agents-bedrock-security-data-protection"></a>

Claude Managed Agents 运行所需的 agent 和 session 数据，保存在一个由 AWS 管理的 Amazon Bedrock 服务账户里。
+ **模型推理。** Claude Managed Agents 以你自己账户里的 IAM 角色，即 session role，发起模型调用。这些调用适用与你在 Amazon Bedrock 上使用 Claude 模型相同的保留和审查要求。见 [Amazon Bedrock 数据保留](data-retention.md)。
+ **agent、session 和记忆会被保留。** Claude Managed Agents 保存服务运行所需的东西：每个 session 的转录、事件和记忆存储。转录可能包含这些推理调用的提示词和模型响应，无论模型调用适用什么保留策略，这些内容都作为 session 数据保存。它存在 Amazon Bedrock 的一个 AWS 服务账户里，静态加密用 AWS 拥有的密钥，或用你自己的 AWS KMS 密钥（见[静态加密](claude-managed-agents-bedrock-encryption.md)）。要限制保留的内容，不再需要的 session 和记忆存储就删掉。
+ **session 内容不与 Anthropic 共享。** Claude Managed Agents 为运行你的 session 而保留的提示词和响应，不与 Anthropic 共享。

归档 session 会保留其数据。删除才会移除。工具写入的文件留在 tool runner 写它们的地方：你 runtime 的存储、你的机器、你的 S3 文件夹，或 agent 改动的系统，删除 session 不会移除它们。

模型调用通过跨区域推理配置文件把提示词、对话和工具结果带到 Amazon Bedrock。配置文件 ID 的前缀决定调用可以在哪里处理。例如，模型是 `us.` 推理配置文件 ID 的 agent 在美国区域处理，`eu.` 推理配置文件 ID 的在欧洲区域处理，`global.` 推理配置文件 ID 的可以在任何商业区域处理。其他地理前缀，比如 `jp.`、`au.` 和 `in.`，在 Amazon Bedrock 提供它们的地方以同样方式工作。

模型调用在你账户的数据保留模式下经由 Amazon Bedrock。Claude Fable 只在 `aws_review` 模式下运行。改之前见[在控制台里设置，第 6 步](claude-managed-agents-bedrock-account-setup.md#claude-managed-agents-bedrock-account-setup-step-6-allow-aws-review-if-your-agents-use-claude-fable)。

别把凭证放进系统提示词、消息、`metadata` 和资源描述。服务会保存所有这些，而模型能看到提示词、消息和描述。

## 客户托管密钥
<a name="claude-managed-agents-bedrock-security-customer-managed-keys"></a>

服务用 AWS 拥有的密钥，或你在 project 上设置的客户托管 AWS KMS 密钥，对保存的内容做静态加密。密钥覆盖什么、它的密钥策略、设置和监控，见[静态加密](claude-managed-agents-bedrock-encryption.md)。
