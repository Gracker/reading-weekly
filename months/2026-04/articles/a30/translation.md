# LLM 0.32a0 是一次重大的向后兼容重构

_2026 年 4 月 29 日_

我刚刚发布了 [LLM 0.32a0](https://llm.datasette.io/en/latest/changelog.html#a0-2026-04-28)，这是我那个用来访问大模型的 Python 库和命令行工具 [LLM](https://llm.datasette.io/) 的一个 alpha 版本，里面有一些影响不小的改动，我已经为此准备了不少时间。

以前的 LLM 用「提示词—响应」来给世界建模：给模型发一段文本提示词，拿回一段文本响应。

```python
import llm

model = llm.get_model("gpt-5.5")
response = model.prompt("Capital of France?")
print(response.text())
```

我在 2023 年 4 月开始做这个库的时候，这种模型是讲得通的。从那以后，变化太多了。

LLM 通过它的[插件系统](https://llm.datasette.io/en/stable/plugins/index.html)为成千上万个不同的模型提供了一层抽象。原先那层「文本进、文本出」的抽象，已经无法表达我全部需要表达的东西了。

这一路下来，LLM 自己先长出了[附件](https://simonwillison.net/2024/Oct/29/llm-multi-modal/)能力来处理图片、音频和视频输入，接着是[模式](https://simonwillison.net/2025/Feb/28/llm-schemas/)（schema）用来输出结构化 JSON，然后是[工具](https://simonwillison.net/2025/May/27/llm-tools/)用来执行工具调用。与此同时，大模型本身也在演化：加入了推理支持，能返回图片，还有各种各样有意思的能力。

LLM 需要跟着演化，才能更好地处理今天的前沿模型可以处理的那些多样的输入和输出类型。

0.32a0 这个 alpha 有两个关键改动：模型输入可以表示为一段消息序列，模型响应则可以由一串类型各异的分段组成。

#### 把提示词当作一段消息序列

大模型接收文本输入，但自从 ChatGPT 展示了双向对话界面的价值以来，最常见的提示方式一直把输入当作一串对话轮次。

第一轮可能长这样：

```
user: Capital of France?
assistant:
```

（接着模型会去补出 assistant 的那句回复。）

但之后的每一轮都要重放截止到那一刻的整段对话，像一页剧本：

```
user: Capital of France?
assistant: Paris
user: Germany?
assistant:
```

主要厂商的大部分 JSON API 都遵循这种模式。上面这段用 OpenAI 的 chat completions API 写出来是这样的，其他厂商也广泛模仿了这个接口：

```bash
curl https://api.openai.com/v1/chat/completions \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{
 "model": "gpt-5.5",
 "messages": [
 {
 "role": "user",
 "content": "Capital of France?"
 },
 {
 "role": "assistant",
 "content": "Paris"
 },
 {
 "role": "user",
 "content": "Germany?"
 }
 ]
 }'
```

在 0.32 之前，LLM 把这建模成「会话」（conversation）：

```python
model = llm.get_model("gpt-5.5")

conversation = model.conversation()
r1 = conversation.prompt("Capital of France?")
print(r1.text())
# Outputs "Paris"

r2 = conversation.prompt("Germany?")
print(r2.text())
# Outputs "Berlin"
```

如果你是跟模型从零开始构建一段对话，这没问题，但它没有提供一种方式，在开头就把一段已经存在的对话喂进去。这让「实现一个模拟 OpenAI chat completions API 的东西」这类任务，本来不该这么难，却变得很难。

`llm` 命令行工具用一套自定义的、基于 SQLite 的对话持久化和还原机制绕开了这个问题，但那一套从来没有成为 LLM API 的稳定部分——而且很多时候你想用这个 Python 库，并不打算把 SQLite 当作存储层。

新的 alpha 现在支持了：

```python
import llm
from llm import user, assistant

model = llm.get_model("gpt-5.5")

response = model.prompt(messages=[
    user("Capital of France?"),
    assistant("Paris"),
    user("Germany?"),
])
print(response.text())
```

`llm.user()` 和 `llm.assistant()` 是新加的构造函数，专门用在这个 `messages=[]` 数组里。

原来的 `prompt=` 参数仍然可用，LLM 会在幕后把它升级成只有一项的消息数组。

你现在还可以对一个响应做 _reply_（回复），作为构建会话的另一种方式：

```python
response2 = response.reply("How about Hungary?")
print(response2) # Default __str__() calls .text()
```

#### 流式分段

alpha 里另一个主要的接口改动，涉及把提示词的结果流式返回。

以前 LLM 这样支持流式：

```python
response = model.prompt("Generate an SVG of a pelican riding a bicycle")
for chunk in response:
    print(chunk, end="")
```

或者这种异步写法：

```python
import asyncio
import llm

model = llm.get_async_model("gpt-5.5")
response = model.prompt("Generate an SVG of a pelican riding a bicycle")

async def run():
    async for chunk in response:
        print(chunk, end="", flush=True)

asyncio.run(run())
```

今天很多模型会返回混合类型的内容。对 Claude 跑一次提示，可能先返回推理内容，再返回文本，再返回一个要求调工具的 JSON，然后更多文本。

有些模型甚至能在服务端执行工具，比如 OpenAI 的[代码解释器工具](https://developers.openai.com/api/docs/guides/tools-code-interpreter?lang=curl)或 Anthropic 的[网页搜索](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)。这意味着模型返回的结果里可以混着文本、工具调用、工具输出和其他格式。

多模态输出模型也开始出现，它们能在这个流式响应里夹带图片，甚至[音频片段](https://developers.openai.com/api/docs/guides/audio#add-audio-to-your-existing-application)。

新的 LLM alpha 把这一切建模成一条由带类型的消息分段组成的流。从 Python API 使用者角度看是这样：

```python
import asyncio
import llm

model = llm.get_model("gpt-5.5")
prompt = "invent 3 cool dogs, first talk about your motivations"

def describe_dog(name: str, bio: str) -> str:
    """Record the name and biography of a hypothetical dog."""
    return f"{name}: {bio}"

def sync_example():
    response = model.prompt(
        prompt,
        tools=[describe_dog],
    )
    for event in response.stream_events():
        if event.type == "text":
            print(event.chunk, end="", flush=True)
        elif event.type == "tool_call_name":
            print(f"\n Tool call: {event.chunk}(", end="", flush=True)
        elif event.type == "tool_call_args":
            print(event.chunk, end="", flush=True)

async def async_example():
    model = llm.get_async_model("gpt-5.5")
    response = model.prompt(
        prompt,
        tools=[describe_dog],
    )
    async for event in response.astream_events():
        if event.type == "text":
            print(event.chunk, end="", flush=True)
        elif event.type == "tool_call_name":
            print(f"\n Tool call: {event.chunk}(", end="", flush=True)
        elif event.type == "tool_call_args":
            print(event.chunk, end="", flush=True)

sync_example()
asyncio.run(async_example())
```

示例输出（只跑了第一个同步例子）：

> `My motivation: create three memorable dogs with distinct “cool” styles—one cinematic, one adventurous, and one charmingly chaotic—so each feels like they could star in their own story.``Tool call: describe_dog({"name": "Nova Jetpaw", "bio": "A sleek silver-gray whippet who wears tiny aviator goggles and loves sprinting along moonlit beaches. Nova is fearless, elegant, and rumored to outrun drones just for fun."}``Tool call: describe_dog({"name": "Mochi Thunderbark", "bio": "A fluffy corgi with a dramatic black-and-gold bandana and the confidence of a rock star. Mochi is short, loud, loyal, and leads a neighborhood 'security patrol' made entirely of squirrels."}``Tool call: describe_dog({"name": "Atlas Snowfang", "bio": "A massive white husky with ice-blue eyes and a backpack full of trail snacks. Atlas is calm, heroic, and always knows the way home—even during blizzards, fog, or confusing camping trips."}`

响应结束时，你可以调用 `response.execute_tool_calls()` 真正去执行被请求的那些函数，或者发一个 `response.reply()`，让这些工具被调用、返回值再送回模型：

```python
print(response.reply("Tell me about the dogs"))
```

这套流式传输不同类型 token 的新机制，意味着命令行工具现在可以把「思考」文本用和最终回复不同的颜色显示出来。思考文本走到 stderr，所以不会影响被管道送进其他工具的结果。

下面这个例子用的是 Claude Sonnet 4.6（配合[llm-anthropic](https://github.com/simonw/llm-anthropic) 插件更新后的流式事件版本），因为 Anthropic 的模型会把推理文本作为响应的一部分返回：

```bash
llm -m claude-sonnet-4.6 'Think about 3 cool dogs then describe them' \
  -o thinking_display 1
```

![图 1：动画演示。开头是 ~/dev/scratch/llm-anthropic % uv run llm -m claude-sonnet-4.6 'Think about 3 cool dogs then describe them' -o thinking_display 1，接着文字以灰色流式出现：The user wants me to think about 3 cool dogs and then describe them. Let me come up with 3 interesting, cool dogs and describe them. 然后切回常规颜色，输出描述这些狗的文本。](articles/a30/images/a30-001.gif)

你可以用新的 `-R/--no-reasoning` 开关压掉推理 token 的输出。出人意料的是，这成了这次发布里唯一面向命令行的改动。

#### 一套序列化和反序列化响应的机制

前面提到，LLM 目前把对话持久化到 SQLite 的那部分代码相当不灵活。0.32a0 里我加了一套新机制，让 Python API 使用者可以自己卷一个替代方案：

```python
serializable = response.to_dict()
# serializable is a JSON-style dictionary
# store it anywhere you like, then inflate it:
response = Response.from_dict(serializable)
```

它返回的字典实际上是定义在新模块 [llm/serialization.py](https://github.com/simonw/llm/blob/main/llm/serialization.py) 里的一个 `TypedDict`。

#### 接下来做什么？

我把它作为 alpha 发布，是为了能升级各个插件，并在真实环境里把这套新设计跑上几天。我预计稳定的 0.32 版会和这个 alpha 非常接近，除非 alpha 测试暴露出我这套组合方式里的某些设计缺陷。

还剩一件大活：我想重新设计 SQLite 日志系统，以便更好地记录这套新抽象返回的那些更细粒度的信息。

理想情况下我想把它建模成一张图，这样最适合应对 OpenAI 风格 chat completions API 那种场景——同一段对话不断被延长，而每次提示词都要重放一遍。我希望存它们的时候不必在数据库里重复存。

我还没决定这该是 0.32 的一个特性，还是留到 0.33。
