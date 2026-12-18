# HTML over WebSockets：几乎不写 JavaScript 的实时 SPA

![文章头图（Unsplash，Kier in Sight Archives 摄）](articles/a57/images/a57-001.jpg)

做一个 SPA（单页应用）是个复杂的拼图：一个负责画视图的 JavaScript 框架、一个提供 JSON 的 API，还有两套独立的代码库，被迫通过契约互相理解。这是被广泛接受、也被职业化的做法。但成为标准并不等于它是唯一的路。我想给你看另一种做法——它并不新，但这些年一直有人在做：**HTML over WebSockets**。

思路是这样：与其发送 JSON 让浏览器去拼 HTML，不如由服务端把 HTML 拼好发过来，客户端只负责把它放到该去的位置。所有渲染逻辑都留在后端，只用一种语言，不需要契约，也不需要 API。这个模式被称为**超媒体（hypermedia）**或 **HTML over the wire**。HTML 怎么传输很关键，它决定了通信的**延迟**和**双向性**。共有三种变体：

- 走 **HTTP**，一次请求一次响应，比如 [htmx](https://htmx.org/) 或 [Unicorn](https://django-unicorn.com/)。
- 走 **SSE**，开一条从服务端到客户端的单向持续通道，比如 [Datastar](https://data-star.dev/)。
- 走 **WebSockets**，一条永久的双向通道，比如 [Phoenix LiveView](https://hexdocs.pm/phoenix_live_view/Phoenix.LiveView.html) 或 [Django LiveView](https://django-liveview.andros.dev/)。

通道如此重要，以至于它决定了应用的架构和通信模式。

这篇文章要讲的是 **HTML over WebSockets**：这一族里**实时且双向**的变体。它能让你几乎不写 JavaScript 就做出一个 SPA，只用一种语言，没有契约，只有一个渲染引擎。我们会看它是什么、怎么工作，以及相比 HTTP 或 SSE 那两个表亲，它在什么时候划算。

## 起源

**Chris McCord**——Phoenix（Elixir 生态里最流行的框架）的作者——在 **ElixirConf 2019** 上介绍了一项叫 [LiveView](https://hexdocs.pm/phoenix_live_view/Phoenix.LiveView.html) 的技术。他只用 [15 分钟就做出了一个实时工作的 Twitter 克隆](https://www.youtube.com/watch?v=MZvmYaFkNJI)，**没有加任何渲染用的 JavaScript**，也没用 React、Angular、Vue 这类流行框架来管理视图，证明了你可以留在后端、生产力很高，还带着一点性能上的甜头。此后这个方案越来越流行，**启发了其他开发者**在**别的语言**里实现 HTML-over-WebSockets。你可以回到后端，而不必放弃前端的优点。

## 它怎么工作

乍看不太像，但客户端确实用了 JavaScript。它的职责不是渲染，而是用 WebSockets 建一条通信通道，并把收到的 HTML 放到正确的位置。此外还有一些次要任务，比如动画、事件处理等。

McCord 的方案是**不给前端发 JSON，而是发不需要预处理的 HTML**。这样就把渲染的负载及其逻辑都移到了后端。那好，可服务端怎么做到不请自来地把新内容立刻发过来？很简单：用 WebSockets。

我们来回顾引言里的**传统**系统：我在网页上发一个 HTTP 请求，浏览器发起动作，拿到一份装着所有原始信息的 JSON 响应，下一步是解释它并构建对应的 HTML。

用 **HTML over WebSockets**，同一个请求走一条永久通道，响应就是拼好的 HTML，中间没有 JSON。而且既然通道不关闭，服务端甚至可以**抢先**在客户端没问的情况下发来变化。

忽略只在通道打开时发生一次的初始连接与认证，WebSockets 的流程是这样的：

简单、优雅、快。客户端负责把 HTML 放到该去的位置并监听事件，服务端负责其余一切。你不必操心客户端状态和渲染逻辑，因为它们全活在后端。

包含建连与认证的完整复杂循环则是这样：

除此之外，这种架构本身还带来一些固有优势。

## 它有哪些优点？

- 只有**一个渲染引擎**，复杂度降下来。
- 不需要**建 API**：服务端生成 HTML 发给客户端，中间没有中间人。
- **状态在服务端**。它不是无状态的请求-响应：每个连接的客户端都有一个进程，记得自己走到哪了。这与 htmx 正相反——htmx 是刻意做成*无状态*的。
- **直连数据库**，中间没有 JSON 或 GraphQL 中间层。
- **真正的实时**：客户端能以最快速度收到变化，不必轮询服务端。
- **广播**：服务端可以一次把变化推给所有已连接的客户端。做聊天、仪表盘或多人游戏是免费的。
- 每次操作流量更少、延迟更低：一条持久连接避免了每次交互都重复 TCP 握手与 HTTP 头。不是说「WebSocket 协议魔法般更快」（HTTP/2 与 HTTP/3 已经把请求-响应上的差距缩小很多），而是**你省掉了往返，并且发送的是拼好的 HTML**。
- **几乎不写 JavaScript** 就能做出 SPA，不用 React、Angular、Vue 这些沉重框架。
- **SEO 尚可**：HTML 在服务端渲染，首次加载可被索引。但要注意，爬虫看不到之后通过 WebSocket 到达的更新，所以重要内容必须在那次首响应里。
- **更能抵御注入**：服务端在通过通道发送前就渲染并转义了 HTML，想偷塞一个 `<script>` 的尝试只会以惰性文本的形式旅行，到别人屏幕上变成普通字母而不是代码。让聊天变简单的同一套架构，也让它对 XSS 免疫。

## 它有哪些缺点？

- 服务端需要**更多资源**：它要保持一条 WebSocket 打开，而且通常要在内存里保存**每个客户端的状态**。横向扩展迫使你共享这些状态（在 Django 里，用 **Channels + ASGI 服务器 + Redis** 作为通道层）。不过，真正的问题只在大量并发客户端时出现，细致的设计可以缓解。我的站点在类似树莓派 3 的硬件上、旁边还跑着别的服务，扛过 600 个同时在线读者的峰值。
- **延迟**：物理延迟大时，「即时」的感觉会受影响。
- **不能离线**。连接一断，站点就不能用了。你得设计重连体验与容错。
- **初始学习曲线更陡**，不像丢一个 `<script>` 那么简单：跑一个 WebSocket 服务器不简单，还得学会处理 LiveView 模式。

## 目前的格局：有哪些框架？

超媒体运动几乎每种语言都有了实现。看**传输方式**那一列：跑在 WebSocket 上的（LiveView 模式，实时且双向）与 HTTP、SSE 表亲并存，供你不需要双向通道时选用。可以从这里开始看：

| 语言 | 框架 | 传输方式 | 服务端推送？ | 状态 |
| --- | --- | --- | --- | --- |
| Elixir | Phoenix LiveView | WebSocket | 是 | 成熟（1.x，LiveView 1.0 于 2024 年 12 月发布） |
| Ruby | Hotwire（Turbo + Stimulus） | HTTP + WebSocket/SSE（Streams） | 是 | Turbo 8，带 *morphing* |
| Ruby | [Live / Lively](https://github.com/socketry/live)（socketry） | WebSocket | 是 | 在维护（v0.18，2026），小众：纯 WebSocket + morphdom，在 Rails 之外，偏演示 |
| Python / Django | Django LiveView | WebSocket | 是 | 活跃（我的项目） |
| Python / Django | Reactor | WebSocket | 是 | 活跃 |
| Python / Django | djust | WebSocket | 是 | 较新，带 Rust VDOM |
| Python / Django | django-unicorn | HTTP / AJAX | 否 | 活跃 |
| Python / Django | Tetra | AJAX + WebSocket | 是 | 较年轻，基于 Alpine.js |
| C# / .NET | Blazor（Interactive Server） | WebSocket（SignalR） | 是 | .NET 9，带 *render modes* |
| PHP / Laravel | Livewire 3 + Reverb | WebSocket | 是 | [Reverb](https://reverb.laravel.com/)，Laravel 自家的 WebSocket 服务器（2024） |
| 语言无关（JS） | htmx | HTTP + WS/SSE 扩展 | 是（需扩展） | 2.0 |
| 语言无关（JS） | Datastar | SSE | 是 | 1.0 |

## SSE，便宜的选项

WebSockets 很强，但每个客户端维持一条双向通道是有成本的。而且你常常并不需要它：如果流程主要是**服务端到客户端**（通知、实时信息流、仪表盘、AI 响应的 token），**Server-Sent Events（SSE）**就够了。思路相同，都是把现成的 HTML 发上线，只不过走一条只能单向的普通 HTTP 通道。

它是便宜的选项：基础设施最简单。因为不必为每个客户端保留一个有状态进程，做负载均衡和扩展更容易。

但它有局限：

- **是单向的。** 只有服务端推。客户端想发东西时没有通道，只能另发一个 HTTP 请求。
- **只传文本。** 只承载 UTF-8，不能传二进制（WebSocket 可以）。
- **做重度双向工作更差。** 在聊天、协同编辑或游戏里，那种松散的 HTTP 来回比一直开着的 WebSocket 更沉。

htmx 用它的 [SSE 扩展](https://htmx.org/extensions/sse/)有了一个精神上几乎相同的实现。你用一个属性声明通道，每个事件里到达的 HTML 自己归位：

```html
<div hx-ext="sse" sse-connect="/updates" sse-swap="message">
    实时内容出现在这里
</div>
```

底层用的是浏览器自带的 `EventSource`（自带重连），服务端通过 `text/event-stream` 发送 HTML 片段。与本篇哲学相同，只是换了传输方式。同一路数的还有 [Datastar](https://data-star.dev/)，它把 Alpine 风格的反应式统一到 SSE 上。

快速判断：需要**双向**、低延迟的通信（聊天、协作、游戏），用 WebSocket；只需要**从服务端推送**，SSE 更简单、运维更便宜。

## 最后几句

HTML over WebSockets 不是万能的答案，这些技术没有哪一个是。传输方式由你的问题决定：需要实时来回（聊天、实时面板、协同类的东西），用 WebSockets；只是从服务端推，用 SSE；请求-响应就够了，用 HTTP 上的 htmx。

每个项目都是一个自己的世界，有自己的怪癖与限制。如果只带走一点，就带走底下那个想法：发 HTML 而不是 JSON，留在一种语言里，把 API、契约和一半的前端从待办清单上划掉。

相信好的架构，而不是时髦的框架或模式。

## 资料来源

- [Phoenix LiveView](https://hexdocs.pm/phoenix_live_view/Phoenix.LiveView.html)，官方文档：标准的模式，每客户端状态在服务端，diff 通过 WebSocket 发送。
- [Phoenix LiveView 1.0 发布](https://phoenixframework.org/blog/phoenix-liveview-1.0-released)，Phoenix 博客：1.0 里程碑（2024 年 12 月），距首次提交六年。
- [Hotwire](https://hotwired.dev/)，官网：「HTML Over The Wire」这个名字的出处，以及为何 Turbo 主要跑在 HTTP 上。
- [htmx 文档](https://htmx.org/docs/)：HTTP 上的超媒体，刻意*无状态*，WebSocket 与 SSE 只作为扩展提供。
- [Turbo Handbook: Page Refreshes](https://turbo.hotwired.dev/handbook/page_refreshes)：讲 Turbo 8 的 *morphing*，只更新变化的部分并保留滚动与焦点。
- [idiomorph](https://github.com/bigskysoftware/idiomorph)：好些方案都在用的 DOM *morphing* 库。
- [Datastar](https://data-star.dev/)：押注 SSE 而不是 WebSockets 的超媒体框架。
- [Using server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)，MDN：SSE 怎么工作（`EventSource`、自动重连、`Last-Event-ID`、`text/event-stream`）。
- [Laravel Reverb](https://reverb.laravel.com/)：Laravel 的第一方 WebSocket 服务器（2024），证明 PHP 不需要第三方扩展也能做实时。
- [ASP.NET Core Blazor render modes](https://learn.microsoft.com/en-us/aspnet/core/blazor/components/render-modes)，Microsoft Learn：Interactive Server 模式跑在 SignalR（WebSockets）上。

本作品以 [Attribution-NonCommercial-NoDerivatives 4.0 International 许可](https://creativecommons.org/licenses/by-nc-nd/4.0/)发布。
