# htmx 4.0.0 发布了！

## htmx 4.0.0 发布公告

htmx 团队很高兴地宣布，htmx 4.0.0 正式发布了！这是我们 8 个月来的工作成果（外加一款[游戏](https://four.htmx.org/game)），我们对结果非常满意。

我决定开发 [fixi](https://fixiproject.org/) 后，在开发过程中逐渐熟悉了 `fetch()` API 和 JavaScript 异步编程。正是在这段时间里，我萌生了开发 htmx 4 的想法。（出于向后兼容的考虑，htmx 此前一直使用 [XMLHttpRequest](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest)。）

一天晚上，Christian 意外地联系了我，聊起了他对[流式传输 HTML](https://four.htmx.org/docs#streaming-html) 的一些有趣想法。这让我意识到，如果 htmx 内部改用 `fetch()`，既能让他的工作更轻松，也能简化整个库的实现。
费了一番功夫后，我说服了 Michael 和 Alex 加入，我们就这样热火朝天地干了起来。

开发过程一直很顺利。我们从移植 fixi 和 htmx 测试套件入手。在这个过程中，我们又逐一弄明白了 htmx 当初做出许多设计选择的原因，新实现也随之越来越接近旧实现。如今，2.x 和 4.x 在行为上的差异已经比较小了。对于仍有差异的地方，我们都做了明确的取舍。我们相信，有了这些选择，用 htmx 构建的应用就更有希望成为[能运行 100 年的 Web 服务](https://www.youtube.com/watch?v=lASLZ9TgXyc)。

请注意，我们没有在 NPM 上将 4.0 标记为 [`latest`](https://docs.npmjs.com/cli/v10/commands/npm-dist-tag#purpose)，因为我们不希望那些通过不带版本号的 CDN URL 加载 htmx 的用户被迫升级。直到 2027 年初的某个时候，2.x 仍会标记为 `latest`，4.0 系列则会继续标记为 `next`。不过，官网会以 4.0 为准。

### 主要变化

如上所述，从用户的角度看，htmx 4 和 htmx 2 几乎一样。主要有以下三点变化。

-   属性过去默认隐式继承，现在默认需要显式声明才能继承（这是升级时工作量最大的一项）。
-   我们整理并统一了 htmx 事件的命名。部分高级用户可能需要调整所监听的事件。
-   历史记录功能默认不再使用 `localStorage`（它曾给技术支持工作带来不少麻烦）。大多数人完全察觉不到这一变化。

在内部实现上，我们从 `XMLHttpRequest` 迁移到了 `fetch()`，但大多数 htmx 用户应该感觉不到这一变化。

#### 属性继承

在 htmx 2 中，很多属性默认都会被“继承”。你可以在父元素上设置这些属性，它们所定义的行为也会作用于子元素。这套机制从 [intercooler.js](https://intercoolerjs.org/) 时代就有了，灵感来自 CSS。不出所料，实际用起来也和 CSS 差不多，功能强大，有时却让人难以理解。

在 htmx 4 中，只有在属性名后加上 `:inherited` 来[显式声明继承](https://four.htmx.org/docs#attribute-inheritance)，该属性才会被继承。

`<!-- htmx 2 --> <div hx-confirm="Are you sure?">     <button hx-delete="/item/1">Delete</button> </div> <!-- htmx 4 --> <div hx-confirm:inherited="Are you sure?">     <button hx-delete="/item/1">Delete</button> </div>`

从 htmx 2 迁移到 htmx 4 时，这一项改起来最费工夫。为了让升级更轻松，我们提供了一个[命令行工具](https://four.htmx.org/docs#upgrade-checker)，帮你找出哪些地方需要标明属性可继承。

请注意，`hx-disinherit` 等属性已无必要，应该移除。

#### 事件

htmx 2 会触发的各种事件，是随着这个库的发展一点点增加的。由于缺乏系统的梳理，很难弄清楚各个事件到底会在什么时候触发。

在 htmx 4 中，所有事件都遵循 `htmx:phase:action[:sub-action]` 这一命名格式。

| htmx 2 | htmx 4 |
| --- | --- |
| `htmx:beforeRequest` | `htmx:before:request` |
| `htmx:afterRequest` | `htmx:after:request` |
| `htmx:beforeSwap` | `htmx:before:swap` |
| `htmx:afterSwap` | `htmx:after:swap` |
| `htmx:configRequest` | `htmx:config:request` |

此外，我们还做了以下调整。

-   大多数错误事件都合并到了 [`htmx:error`](https://four.htmx.org/reference/events/htmx-error) 中。HTTP 错误响应会触发 [`htmx:response:error`](https://four.htmx.org/reference/events/htmx-response-error)。
-   移除了 `htmx:xhr:*` 事件。htmx 4 使用的是 `fetch()`。
-   移除了 `htmx:validation:*` 事件，改用浏览器原生的表单验证功能。

完整的对照表见 [htmx 4 有哪些新变化](https://four.htmx.org/docs/whats-new-in-htmx-4)。

命令行升级检查工具会标出它在 `hx-on` 属性和你的 JavaScript 代码中找到的所有旧事件名。

#### 历史记录

htmx 一直都支持浏览器历史记录。只需设置几个简单的属性，你就能让用户通过浏览器的后退按钮回到操作前的状态。htmx 2 会把页面快照缓存在 `localStorage` 中，以便日后恢复页面。遗憾的是，快照可能会包含第三方 JavaScript 库对 DOM 所做的修改，这引发了很多问题。恢复页面时，这些修改还在，背后的 JavaScript 逻辑却没有随之恢复。

htmx 4 不会在 `localStorage` 中缓存页面。后退时，htmx 会重新获取页面，用它替换 `<body>` 的内容。如果页面中有 `[hx-history-elt]` 元素，则会替换该元素的内容。这样一来，第三方 JavaScript 库在大多数情况下都能“开箱即用”。只要做好请求缓存，速度也会非常快。

如果你更想使用本地缓存，我们现在也提供了一个功能相当完备的 [`hx-history-cache`](https://four.htmx.org/extensions/hx-history-cache) 扩展。它从 `sessionStorage` 中恢复历史记录，设计时就考虑到了如何与 Alpine.js 等脚本方案良好配合。

### 新功能

htmx 4 有两项重要的新功能，我们对这两项都非常兴奋。

#### Morph 替换

htmx 现在原生支持 [Morph 替换](https://four.htmx.org/docs#morphing-swaps)。我开发了 [idiomorph](https://github.com/bigskysoftware/idiomorph)，当时差一点就把它整合进了 htmx 2.x，最后还是决定作罢。在开发 htmx 4 时，Michael 对这个算法做了很出色的改进，还把它无缝集成到了 htmx 中。

#### `<hx-partial>`

另一项重要的新功能是 `<hx-partial>` 标签。它和[带外替换](https://four.htmx.org/docs#out-of-band-swaps)类似，但如果你想做的不只是用单个元素的新版本替换旧版本，用这个标签就能把意图表达得更清楚。

`<hx-partial hx-target="#messages" hx-swap="beforeend">     <div>New message</div> </hx-partial> <hx-partial hx-target="#count">     <span>5</span> </hx-partial>`

#### 扩展

htmx 4 的许多亮点都在扩展上。内部改用 `fetch()` 后，我们得以重新思考扩展可以怎样工作，又应该怎样工作。受此启发，我们开发了许多新扩展，也重写了不少已有的扩展。下面是几个例子。

-   `hx-preload` - 预加载内容（例如在 `mouseover` 时），以加快请求速度
-   `hx-download` - 基于 fetch 的原生文件下载功能
-   `hx-alpine-compat` - 解决 htmx 与 [Alpine.js](https://alpinejs.dev/) 之间的兼容性问题
-   `hx-history-cache` - 将历史记录缓存在 `sessionStorage` 中，并提供对 Alpine.js 的兼容性支持

此外，还有三个新增或更新的扩展支持流式传输 HTML。

-   [`hx-sse`](https://four.htmx.org/extensions/hx-sse) 通过 `text/event-stream` 进行流式传输。
-   [`hx-ws`](https://four.htmx.org/extensions/hx-ws) 通过 WebSockets 接收数据流并发送数据。
-   [`hx-multipart`](https://four.htmx.org/extensions/hx-multipart) 通过 `multipart/mixed` 进行流式传输。

最后，我们觉得是时候亲自动手，试着做一个与 htmx 紧密集成的轻量级前端脚本方案了。[`hx-live`](https://four.htmx.org/extensions/hx-live) 的灵感来自 Alpine.js、[jQuery](https://jquery.com/) 和 [hyperscript](https://hyperscript.org/)，让编写前端脚本变得轻松有趣。它甚至支持一种我们称为“基于 DOM、对 HATEOAS 友好”的响应式机制。

如果你不想费心挑选扩展，发行版里新增的 [`htmax.js`](https://four.htmx.org/docs/htmax) 就能派上用场。它把 htmx 和这些扩展中最受欢迎的几个打包到了同一个文件里。

### 升级

完整的升级指南见 [htmx 4 有哪些新变化](https://four.htmx.org/docs/whats-new-in-htmx-4)。

如前所述，我们提供了一个工具来帮你升级。

`$ npx htmx.org@4.0.0 upgrade-check -- ./templates File extensions: .html, .php, .js, .ts, .jinja, .jinja2, .j2, .erb, .hbs Use --ext to add more (e.g. --ext .vue --ext .svelte) Scanning 1 file(s)... Found 8 issue(s) in 1 of 1 file(s). templates/index.html:1: [inheritance] hx-headers needs :inherited suffix (descendant on line 3 has hx-delete) (this looks like a CSRF token; without :inherited the header does not reach child elements and the server rejects the request) templates/index.html:2: [inheritance] hx-target needs :inherited suffix (descendant on line 3 has hx-delete) templates/index.html:2: [inheritance] hx-confirm needs :inherited suffix (descendant on line 3 has hx-delete) templates/index.html:3: [renamed-attr] hx-disable -> rename to hx-ignore (hx-disable now means 'disable during request') templates/index.html:4: [removed-attr] hx-vars is removed -> use hx-vals with js: prefix templates/index.html:4: [removed-attr] hx-prompt is removed -> load the hx-prompt extension to keep the same syntax templates/index.html:9: [old-event] old event name "htmx:afterRequest" -> "htmx:after:request" templates/index.html:9: [old-api] htmx.addClass() is removed -> use element.classList.add()`

我们还随版本提供了一项 [AI 智能体技能](https://four.htmx.org/docs/editor-support#ai-coding-assistants)，帮助你完成升级。

### 安装

你可以用包管理器安装 htmx 4.0，指定版本号为 `4.0.0`，也可以通过 CDN 引入它。

`<script src="https://unpkg.com/htmx.org@4.0.0/dist/htmx.min.js"></script>`

或者[直接下载](https://unpkg.com/htmx.org@4.0.0/dist/htmx.min.js)。

### 大语言模型（LLM）

不管你喜不喜欢，很多人都在使用大语言模型。我们为这些模型提供了以下技能文件。

-   [`htmx-guidance`](https://raw.githubusercontent.com/bigskysoftware/htmx/v4.0.0/dist/skills/htmx-guidance.md) - 使用 htmx 4 开发所需的 htmx 核心技能
-   [`htmx-debugging`](https://raw.githubusercontent.com/bigskysoftware/htmx/v4.0.0/dist/skills/htmx-debugging.md) - 诊断开发过程中遇到的 htmx 问题
-   [`htmx-extension-authoring`](https://raw.githubusercontent.com/bigskysoftware/htmx/v4.0.0/dist/skills/htmx-extension-authoring.md) - 编写和调试 htmx 4 扩展
-   [`htmx-upgrade-from-htmx2`](https://raw.githubusercontent.com/bigskysoftware/htmx/v4.0.0/dist/skills/htmx-upgrade-from-htmx2.md) - 将代码库从 htmx 2.x 迁移到 4.x

（至于在大语言模型时代发布一个库的新版本究竟是好事还是坏事，咱们先放一边！）

### 结语

希望你喜欢 htmx 4。我们会无限期支持 htmx 2，所以你完全不用为升级感到压力。

我要感谢以下各位为这次发布提供的种种帮助。

-   [Michael West](https://github.com/MichaelWest22) - 一位出色的队友，也是一位很有 grug 风范的开发者
-   [Christian Tanul](https://github.com/scriptogre) - 为 htmx 4 带来了灵感，并牵头开发了流式传输扩展和 live 扩展
-   [Alex Petros](https://github.com/alexpetros) - 让我们这艘船始终平稳前行
-   Stephen Mitchell - 那款[游戏](https://four.htmx.org/game)背后的天才
-   Stu Kennedy - 我们的 WebSockets 专家
-   André Ahlert Jr. - 提供 IDE 和编辑器支持
-   Dien Hoa Truong - 试用 htmx 4 早期版本，并帮忙修复了许多 bug

### 升级配乐

htmx 更新怎么能少得了升级配乐呢？
