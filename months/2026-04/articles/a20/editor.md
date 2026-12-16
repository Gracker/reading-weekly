# 编者说明

## 来源与版本

- 原文为微信公众号「腾讯技术工程」2026 年 4 月 13 日发布的文章，作者署名 yabohe。微信原文链接需人机验证无法直接抓取；RSS 存档只有摘要。本包按新浪财经同日的转载页（作者栏标「腾讯技术工程」）提取全文与原图，文字与图片顺序均以该转载页为准。
- 新浪转载页把四段正文（Plan-and-Execute 模式的来历、CRITIC 论文一句、「两大业内共识」的两条列表、DeepSeek 注册与取 key 的两个链接）放在 HTML 注释里，首轮提取时遗漏；本次续接从页面源码恢复到原位置。文首腾讯品牌动图与文末关注横幅同样在注释中，已一并补齐。新浪财经自身的推广横幅不属于原文，未收录。
- 转载页文首有「作者：yabohe」一行，按原样保留。

## AI 辅助范围

- 全文由脚本从网页提取并转为 Markdown，未改动作者文字与代码。
- 本篇为中文源，无译文。图中的英文信息由本书编者借助 AI 读图转写并翻译（见下文），终端截图只转写不翻译。
- 篇首总结由本书编者（AI 辅助）撰写。

## 原文缺陷记录（未修改）

- 代码块中 `ifnot`、`isNone`、`return""`、`returnf"`、`whileTrue` 等处关键字之间缺空格（转载页源码即如此），直接复制运行会报语法错误。
- 2.3.1 节正文写「迭代的安全上限：20 轮（MAX_TURNS=200）」，与代码中的 `MAX_TURNS = 20` 不一致。
- 「《CRITIC…》论文…再基于验证结果自我修。」疑为「自我修正」漏字；「Plan-and_Execute」「Fucntion Call」「让让」为原文笔误。

## 图中信息转写

### 图 1（`img_001.gif`）：文首腾讯品牌动图

79 帧、约 7.9 秒的动画，仅品牌标识，无正文信息。抽 0s、1s、2.5s 三帧读图。

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
（帧 0）无文字。蓝黑渐变底。
（帧 1）Tencent
（帧 2）无文字，中央有发光箭头轮廓。
```

### 图 2（`img_002.png`）：Shunyu Yao 关于 ReAct 的推文截图

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Shunyu Yao
@ShunyuYao12

Large Language Models (LLM) are 🔥in 2 ways:
1.🧠Reason via internal thoughts (explain jokes, math reasoning..)
2.💪Act in external worlds (SayCan, ADEPT ACT-1, WebGPT..)
But so far 🧠and💪 remain distinct methods/tasks...

Why not 🧠+💪?
In our new work ReAct, we show 1+1>>2!
```

中译：

Shunyu Yao @ShunyuYao12：大语言模型（LLM）在两个方面很火：1. 通过内部思考进行推理（解释笑话、数学推理……）；2. 在外部世界中行动（SayCan、ADEPT ACT-1、WebGPT……）。但到目前为止，推理和行动仍是分开的方法/任务……为什么不能推理 + 行动？在我们的新工作 ReAct 中，我们证明 1+1 远大于 2！

### 图 3（`img_003.png`）：Reason Only / Act Only / ReAct 三种模式的对比图

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Actions
Actions
Reasoning
Traces
LM
LM
Env
Reasoning
Traces
LM
Env
Observations
Observations
Reason Only (e.g. Chain-of-thought)
Act Only (e.g. SayCan, WebGPT)
ReAct (Reason + Act)
```

中译：

三列自上而下分别为：仅推理（如思维链 CoT）——LM → 推理轨迹 → LM → 推理轨迹；仅行动（如 SayCan、WebGPT）——LM → 行动 → 环境 → 观察 → LM → 行动；ReAct（推理 + 行动）——LM → 推理轨迹与行动交替 → 环境 → 观察。

### 图 4（`img_004.png`）：ReAct 智能体与 CodeAct 智能体的结构对比

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Agent in ReAct
Reasoning
LLM
Acting
Tools
Function
Call
MCP

Agent in CodeAct
Reasoning
LLM
Acting
Sandbox
Code
MCP
```

中译：

ReAct 中的 Agent：推理 → LLM → 行动 → 工具：函数调用（Function Call）、MCP。CodeAct 中的 Agent：推理 → LLM → 行动 → 沙箱：代码、MCP。

### 图 5（`img_005.png`）：DeepSeek 开放平台 API keys 页面截图（中文界面）

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
API keys

列表内是你的全部 API key，API key 仅在创建时可见可复制，请妥善保存。不要与他人共享你的 API key，或将其暴露在浏览器或其他客户端代码中。
为了保护你的帐户安全，我们可能会自动禁用我们发现已公开泄露的 API key。我们未对 2024 年 4 月 25 日前创建的 API key 的使用情况进行追踪。

名称
Key
创建日期
最新使用日期

[unclear]
[unclear]
[unclear]
[unclear]

创建 API key
```

### 图 6（`img_006.png`）：终端：启动 agent.py 并打招呼

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
[unclear]# uv run python agent.py
Agent ready. Type your message (or 'exit' to quit, 'clear' to reset).

You> 你好呀

Agent> 你好！很高兴见到你！我是你的AI助手，可以帮你执行各种任务，比如运行命令、读写
文件、执行Python代码等。有什么我可以帮助你的吗？
```

### 图 7（`img_007.png`）：终端：让 Agent 列出当前目录文件

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
[unclear]# uv run python agent.py
Agent ready. Type your message (or 'exit' to quit, 'clear' to reset).

You> 帮我查一下当前目录都有哪些文件
[tool] shell_exec({"command": "ls -la"})

Agent> 当前目录包含以下文件和文件夹：

**文件：**
1. `agent-design-guide.md` - 一个Markdown文件 (6461字节)
2. `agent.py` - 一个Python文件 (9856字节)
3. `pyproject.toml` - Python项目配置文件 (199字节)
4. `uv.lock` - 依赖锁定文件 (65660字节)

**文件夹：**
1. `__pycache__` - Python缓存目录
2. `.venv` - Python虚拟环境目录

**特殊目录：**
- `.` - 当前目录
- `..` - 父目录

看起来这是一个Python项目，包含了：
- 一个Python代理程序 (agent.py)
- 项目配置 (pyproject.toml)
- 依赖锁定文件 (uv.lock)
- Python虚拟环境 (.venv)
- 一个设计指南文档 (agent-design-guide.md)
```

### 图 8（`img_008.png`）：终端：Agent 统计代码行数与 token 数时的工具调用（一）

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
You> 帮我统计下当前目录下的代码行数以及token数
  [tool] shell_exec({"command": "find . -name \"*.py\" -o -
  [tool] python_exec({"code": import os\nimport sys\nimpor
行数和token数"""'\n    try:\n        with open(file_path,
   # 统计行数\n        lines = content.split("\\n")\n
y_lines = len([line for line in lines if line.strip()])\n
       encoding = tiktoken.get_encoding(\"cl100k_base\")\n
       \n       return {\n           'file': file_path,\
mpty_lines,\n           'token_count': token_count,\n
t(f\"Error reading {file_path}: {e}\")\n       return None
nt.py',\n       './agent-design-guide.md',\n          './py[unclear]
n_empty_lines = 0\n    total_tokens = 0\n    \n    print(\"[unclear]
      if os.path.exists(file_path):\n           stats = c[unclear]
ts.append(stats)\n              total_lines += stats['tot[unclear]
n              total_tokens += stats['token_count']\n
rint(f\"  总行数: {stats['total_lines']}\")\n
"  Token数: {stats['token_count']}\")\n              prin[unclear]
: {len(results)}\")\n    print(f\"  总行数: {total_lines}\[unclear]
en数: {total_tokens}\")\n    \n    # 按文件类型进一步分析\n
[unclear]for r in results if r['file'].endswith('.py')]\n    md[unclear]
```

### 图 9（`img_009.png`）：终端：Agent 统计代码行数与 token 数时的工具调用（二）

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
kenn     main()  #)
  [tool] shell_exec({"command": "pip install tiktoken"})
  [tool] shell_exec({"command": "python -m pip install tiktoken"})
  [tool] shell_exec({"command": "which python && python --version"})
  [tool] shell_exec({"command": "uv add tiktoken"})
  [tool] python_exec({"code": "import os\nimport sys\nimport tiktoken\n\ndef coun[unclear]
行数和token数\"\"\"\n    try:\n        with open(file_path, 'r', encoding='utf-8[unclear]
    # 统计行数\n        lines = content.split('\\n')\n        total_lines = len(li[unclear]
y_lines = len([line for line in lines if line.strip()])\n        \n        # 统计[unclear]
        encoding = tiktoken.get_encoding(\"cl100k_base\")\n        tokens = encod[unclear]
        \n        return {\n            'file': file_path,\n            'total_li[unclear]
mpty_lines,\n            'token_count': token_count,\n            'content': cont[unclear]
t(f\"Error reading {file_path}: {e}\")\n        return None\n\ndef main():\n    # [unclear]
nt.py',\n        './agent-design-guide.md',\n        './pyproject.toml'\n    ]\n
```

### 图 10（`img_010.png`）：终端：Agent 输出的统计结果

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Agent> ## 当前目录代码统计结果：

### 📊 **总体统计**
- **文件总数**: 3个文件
- **总行数**: 398行
- **总非空行数**: 339行
- **总字符数**: 12,638字符
- **总估算Token数**: 4,211 tokens

### 📁 **按文件类型详细统计**

#### 1. **Python文件 (agent.py)**
- 行数: 305行
- 非空行数: 265行
- 字符数: 9,388字符
- 估算Token数: 3,129 tokens
- **说明**: 这是主要的Agent框架实现文件

#### 2. **Markdown文件 (agent-design-guide.md)**
- 行数: 84行
- 非空行数: 65行
- 字符数: 3,053字符
- 估算Token数: 1,017 tokens
- **说明**: Agent设计指南文档

#### 3. **TOML配置文件 (pyproject.toml)**
- 行数: 9行
- 非空行数: 9行
- 字符数: 197字符
- 估算Token数: 65 tokens
- **说明**: Python项目配置文件

### 📈 **分析总结**
1. **代码占比**: Python代码占总字符数的74.3%，是项目的主体
2. **文档占比**: Markdown文档占总字符数的24.2%，提供了详细的设计指南
3. **配置占比**: 配置文件仅占1.5%，非常精简
4. **代码质量**: 非空行占比85.2%，说明代码比较紧凑，注释和空行控制得当

**注**: Token数是基于经验公式（字符数 ÷ 3）估算的，实际使用DeepSeek API时的token数可能略有不同，但可以作为参考。
```

### 图 11（`img_011.png`）：终端：exit 退出

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
You> exit
Bye.
[unclear]

A dark terminal-style graphic showing an exit command underlined in red and a “Bye.” message, with cut-off text at the bottom.
```

### 图 12（`img_012.gif`）：「腾讯技术工程」公众号主页演示动图（引导设为星标）

4 帧抽样（0%、25%、50%、75%）。公众号推广动图，无正文信息。

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
（帧 0）腾讯技术工程 / 深圳市腾讯计算机系统有限公司 / 广东 / 腾讯技术官方号。腾讯技术创新、前沿领域发布解读平台。/ 491篇原创内容 / 视频号: 腾讯程序员
（帧 1）同上，光标移向右上角。
（帧 2）弹出菜单：设为星标 / 推荐给朋友 / 投诉 / …
（帧 3）同帧 0，名称旁出现黄色星标。
```

### 图 13（`img_013.png`）：文末关注横幅

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
看 技 术 造 未 来

关注我们，点赞 分享 在看 写留言
```
