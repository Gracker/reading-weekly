# 用代码执行配合 MCP，让智能体更高效（Code execution with MCP for efficient agents）

![](images/00-cover.jpg)

[模型上下文协议（Model Context Protocol，MCP）](https://modelcontextprotocol.io/) 是一项开放标准，用于把 AI 智能体（agents）连接到外部系统。传统上，把智能体连接到工具（tools）和数据，每一对组合都要做一次定制集成，由此产生碎片化和重复劳动，使真正连通的系统难以扩展。MCP 提供一套通用协议——开发者在自己的智能体里实现一次 MCP，就能解锁一整套集成生态。

自 2024 年 11 月发布 MCP 以来，采用速度很快：社区已经构建了数千个 [MCP 服务器（MCP servers）](https://github.com/modelcontextprotocol/servers)，所有主流编程语言都有 [软件开发工具包（SDK）](https://modelcontextprotocol.io/docs/sdk)，业界已把 MCP 采纳为把智能体连接到工具和数据的事实标准。

如今，开发者经常构建这样的智能体：它们能访问分布在数十个 MCP 服务器上的数百乃至数千个工具。然而，随着已连接工具的数量增长，预先加载全部工具定义（tool definitions），并让中间结果（intermediate results）穿过上下文窗口（context window），会拖慢智能体并增加成本。

本文将探讨，代码执行（code execution）如何让智能体更高效地与 MCP 服务器交互：在使用更少 token 的同时，处理更多工具。

## 工具带来的过量 token 消耗会降低智能体效率（Excessive token consumption from tools makes agents less efficient）

随着 MCP 的使用规模扩大，有两种常见模式会增加智能体的成本和延迟：

1. 工具定义挤占上下文窗口；
2. 中间工具结果消耗额外 token。

### 1. 工具定义挤占上下文窗口（Tool definitions overload the context window）

大多数 MCP 客户端（MCP clients）会预先把全部工具定义直接载入上下文，并用直接工具调用语法把它们暴露给模型。这些工具定义可能长这样：

```
gdrive.getDocument
     Description: Retrieves a document from Google Drive
     Parameters:
                documentId (required, string): The ID of the document to retrieve
                fields (optional, string): Specific fields to return
     Returns: Document object with title, body content, metadata, permissions, etc.
```

```
salesforce.updateRecord
    Description: Updates a record in Salesforce
    Parameters:
               objectType (required, string): Type of Salesforce object (Lead, Contact,      Account, etc.)
               recordId (required, string): The ID of the record to update
               data (required, object): Fields to update with their new values
     Returns: Updated record object with confirmation
```

工具描述会占据更多上下文窗口空间，从而增加响应时间和成本。在智能体连接到数千个工具的情况下，它们在读到一条请求之前，就需要处理数十万个 token。

### 2. 中间工具结果消耗额外 token（Intermediate tool results consume additional tokens）

大多数 MCP 客户端允许模型直接调用 MCP 工具。例如，你可能会这样要求智能体：「从 Google Drive 下载我的会议记录，并把它附到 Salesforce 的潜在客户（lead）上。」

模型会发出类似这样的调用：

```
TOOL CALL: gdrive.getDocument(documentId: "abc123")
        → returns "Discussed Q4 goals...\n[full transcript text]"
           (loaded into model context)

TOOL CALL: salesforce.updateRecord(
            objectType: "SalesMeeting",
            recordId: "00Q5f000001abcXYZ",
              data: { "Notes": "Discussed Q4 goals...\n[full transcript text written out]" }
        )
        (model needs to write entire transcript into context again)
```

每一个中间结果都必须经过模型。在这个例子里，完整会议记录会流过两次。对一场 2 小时的销售会议，这可能意味着要额外处理 50,000 个 token。更大的文档可能超出上下文窗口限制，从而使这条工作流中断。

面对大型文档或复杂数据结构，模型在工具调用之间复制数据时，可能更容易出错。

![MCP 客户端如何与 MCP 服务器和 LLM 协作。](images/01.png)

MCP 客户端把工具定义载入模型的上下文窗口，并编排一个消息循环：每一次工具调用和它的结果，都会在各步操作之间经过模型。

> 图中文字（编者转写并翻译）：Model 模型｜MCP client MCP 客户端｜MCP server MCP 服务器｜Context window 上下文窗口｜System prompt 系统提示词｜Tool1 def 工具 1 定义｜Tool 2 def 工具 2 定义｜User msg1 用户消息 1｜Assistant msg1 助手消息 1｜Call tool1 调用工具 1｜Call tool1 result 调用工具 1 的结果｜Assistant msg2 助手消息 2｜User msg2 用户消息 2｜tools/list 列出工具｜tools/list result 工具列表结果｜tools/call (tool 1) 调用工具 1｜tools/call result 工具调用结果。

## 用代码执行配合 MCP，提升上下文效率（Code execution with MCP improves context efficiency）

随着代码执行环境在智能体中变得更常见，一种做法是把 MCP 服务器呈现为代码 API，而不是直接的工具调用。智能体随后可以编写代码，与 MCP 服务器交互。这种做法针对的是前面两个挑战：智能体可以只加载自己需要的工具，并在把结果交回模型之前，先在执行环境里处理数据。

做到这一点有不止一种方式。其中一种是：从已连接的 MCP 服务器，生成全部可用工具的文件树（file tree）。下面是一个使用 TypeScript 的实现：

```
servers
├── google-drive
│   ├── getDocument.ts
│   ├── ... (other tools)
│   └── index.ts
├── salesforce
│   ├── updateRecord.ts
│   ├── ... (other tools)
│   └── index.ts
└── ... (other servers)
```

然后，每个工具对应一个文件，大致如下：

```
// ./servers/google-drive/getDocument.ts
import { callMCPTool } from "../../../client.js";

interface GetDocumentInput {
  documentId: string;
}

interface GetDocumentResponse {
  content: string;
}

/* Read a document from Google Drive */
export async function getDocument(input: GetDocumentInput): Promise<GetDocumentResponse> {
  return callMCPTool<GetDocumentResponse>('google_drive__get_document', input);
}
```

上面那个从 Google Drive 到 Salesforce 的例子，就变成如下代码：

```
// Read transcript from Google Docs and add to Salesforce prospect
import * as gdrive from './servers/google-drive';
import * as salesforce from './servers/salesforce';

const transcript = (await gdrive.getDocument({ documentId: 'abc123' })).content;
await salesforce.updateRecord({
  objectType: 'SalesMeeting',
  recordId: '00Q5f000001abcXYZ',
  data: { Notes: transcript }
});
```

智能体通过探索文件系统来发现工具：列出 `./servers/ ` 目录，找到可用的服务器（例如 `google-drive` 和 `salesforce`），再读取它需要的具体工具文件（例如 `getDocument.ts` 和 `updateRecord.ts`），从而理解每个工具的接口。这样，智能体就只需加载当前任务所需的定义。这把 token 用量从 150,000 降到 2,000——时间和成本节省 98.7%。

Cloudflare [发表了类似发现](https://blog.cloudflare.com/code-mode/)，把配合 MCP 的代码执行称为 “Code Mode”。核心见解是一样的：大语言模型（LLM）擅长写代码，开发者应当利用这一长处，去构建能更高效地与 MCP 服务器交互的智能体。

## 配合 MCP 做代码执行的好处（Benefits of code execution with MCP）

配合 MCP 的代码执行，让智能体可以更高效地使用上下文：按需加载工具，在数据到达模型之前先做过滤，并把复杂逻辑放在单一步骤里执行。使用这种做法，还有安全和状态管理方面的好处。

### 渐进式披露（Progressive disclosure）

模型很擅长在文件系统中导航。把工具呈现为文件系统上的代码，模型就可以按需读取工具定义，而不必预先把它们全部读入。

另一种做法是，在服务器上增加一个 `search_tools` 工具，用来查找相关定义。例如，在使用上文那个假设的 Salesforce 服务器时，智能体搜索 “salesforce”，并且只加载当前任务需要的那些工具。在 `search_tools` 中加入细节级别参数，让智能体选择所需的细节程度（例如仅名称、名称加描述，或带模式定义（schema）的完整定义），也有助于智能体节省上下文，并更高效地找到工具。

### 更省上下文的工具结果（Context efficient tool results）

处理大型数据集时，智能体可以在返回之前，先用代码过滤和变换结果。设想要获取一张 10,000 行的电子表格：

```
// Without code execution - all rows flow through context
TOOL CALL: gdrive.getSheet(sheetId: 'abc123')
        → returns 10,000 rows in context to filter manually

// With code execution - filter in the execution environment
const allRows = await gdrive.getSheet({ sheetId: 'abc123' });
const pendingOrders = allRows.filter(row => 
  row["Status"] === 'pending'
);
console.log(`Found ${pendingOrders.length} pending orders`);
console.log(pendingOrders.slice(0, 5)); // Only log first 5 for review
```

智能体看到的是五行，而不是 10,000 行。类似模式也适用于聚合、跨多个数据源做连接，或抽取特定字段——这些都不会把上下文窗口撑大。

#### 更强、也更省上下文的控制流（More powerful and context-efficient control flow）

循环、条件判断和错误处理，可以用熟悉的代码模式来做，而不必把一次次单独的工具调用串起来。例如，如果你需要 Slack 中的一条部署通知，智能体可以写出：

```
let found = false;
while (!found) {
  const messages = await slack.getChannelHistory({ channel: 'C123456' });
  found = messages.some(m => m.text.includes('deployment complete'));
  if (!found) await new Promise(r => setTimeout(r, 5000));
}
console.log('Deployment notification received');
```

这种做法，比在智能体循环里交替执行 MCP 工具调用和 sleep 命令更高效。

此外，把一棵会被实际执行的条件树写出来，也能省下「首 token 时间（time to first token）」上的延迟：不必等模型去求值一条 if 语句，智能体可以让代码执行环境来做这件事。

### 保护隐私的操作（Privacy-preserving operations）

当智能体配合 MCP 使用代码执行时，中间结果默认留在执行环境里。这样，智能体只看得到你显式记录或返回的内容。也就是说，你不想与模型共享的数据可以流经工作流，而始终不进入模型的上下文。

对于更加敏感的工作负载，智能体运行框架（agent harness）可以自动把敏感数据令牌化（tokenize）。例如，设想你需要把电子表格里的客户联系方式导入 Salesforce。智能体写出：

```
const sheet = await gdrive.getSheet({ sheetId: 'abc123' });
for (const row of sheet.rows) {
  await salesforce.updateRecord({
    objectType: 'Lead',
    recordId: row.salesforceId,
    data: { 
      Email: row.email,
      Phone: row.phone,
      Name: row.name
    }
  });
}
console.log(`Updated ${sheet.rows.length} leads`);
```

MCP 客户端会拦截这些数据，并在它们到达模型之前，把个人身份信息（PII）令牌化：

```
// What the agent would see, if it logged the sheet.rows:
[
  { salesforceId: '00Q...', email: '[EMAIL_1]', phone: '[PHONE_1]', name: '[NAME_1]' },
  { salesforceId: '00Q...', email: '[EMAIL_2]', phone: '[PHONE_2]', name: '[NAME_2]' },
  ...
]
```

然后，当这些数据在另一次 MCP 工具调用中被共享时，会经由 MCP 客户端里的一次查找被还原（untokenize）。真实的电子邮件地址、电话号码和姓名从 Google Sheets 流向 Salesforce，但始终不经过模型。这会防止智能体意外记录或处理敏感数据。你也可以用它来定义确定性的安全规则，选择数据可以从哪里来、可以流向哪里。

### 状态持久化与技能（State persistence and skills）

带有文件系统访问的代码执行，让智能体可以在多次操作之间保持状态。智能体可以把中间结果写到文件里，从而恢复工作并跟踪进度：

```
const leads = await salesforce.query({ 
  query: 'SELECT Id, Email FROM Lead LIMIT 1000' 
});
const csvData = leads.map(l => `${l.Id},${l.Email}`).join('\n');
await fs.writeFile('./workspace/leads.csv', csvData);

// Later execution picks up where it left off
const saved = await fs.readFile('./workspace/leads.csv', 'utf-8');
```

智能体也可以把自己的代码持久化成可复用函数。一旦智能体为某项任务写出了能用的代码，就可以把这个实现存下来，供以后使用：

```
// In ./skills/save-sheet-as-csv.ts
import * as gdrive from './servers/google-drive';
export async function saveSheetAsCsv(sheetId: string) {
  const data = await gdrive.getSheet({ sheetId });
  const csv = data.map(row => row.join(',')).join('\n');
  await fs.writeFile(`./workspace/sheet-${sheetId}.csv`, csv);
  return `./workspace/sheet-${sheetId}.csv`;
}

// Later, in any agent execution:
import { saveSheetAsCsv } from './skills/save-sheet-as-csv';
const csvPath = await saveSheetAsCsv('abc123');
```

这与[技能（Skills）](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)的概念紧密相关。技能是一些文件夹，里面放着可复用的说明、脚本和资源，用来让模型在专门任务上表现更好。给这些保存下来的函数加上一个 SKILL.md 文件，就形成模型可以引用和使用的结构化技能。久而久之，这可以让你的智能体建立起一套更高层能力的工具箱，并演进它最有效工作所需的脚手架。

需要说明的是，代码执行会带来它自己的复杂性。运行智能体生成的代码，需要一个具备适当[沙箱（sandboxing）](https://www.anthropic.com/engineering/claude-code-sandboxing)、资源限制和监控的安全执行环境。这些基础设施要求会增加运维开销和安全方面的考量，而直接工具调用可以避开这些。代码执行的好处——更低的 token 成本、更低的延迟，以及更好的工具组合（tool composition）——应当与这些实现成本放在一起权衡。

## 小结（Summary）

MCP 为智能体连接众多工具和系统提供了一套基础协议。然而，一旦接入的服务器过多，工具定义和结果就可能消耗过量 token，从而降低智能体的效率。

尽管这里的许多问题看起来很新——上下文管理、工具组合、状态持久化——它们在软件工程里已有已知的解法。代码执行把这些既有模式用到智能体上，让它们使用熟悉的编程构造，更高效地与 MCP 服务器交互。如果你实现这一做法，我们鼓励你把自己的发现分享给 [MCP 社区](https://modelcontextprotocol.io/community/communication)。

## 致谢（Acknowledgments）

本文由 Adam Jones 和 Conor Kelly 撰写。感谢 Jeremy Fox、Jerome Swannack、Stuart Ritchie、Molly Vorwerck、Matt Samuels 和 Maggie Vo 对本文草稿的反馈。
