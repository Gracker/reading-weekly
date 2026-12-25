# 用服务工作线程和 Pyodide，在浏览器里跑完整的服务端 Datasette

- 作者：Simon Willison
- 发表：2026-11-17
- 原文：https://simonwillison.net/2026/Nov/17/datasette-lite/

2026 年 11 月 17 日

[Datasette Lite](https://lite.datasette.io/) 是我把 [Datasette](https://datasette.io/) 这个 Python 应用移植到浏览器里的版本，用的是 WebAssembly 和 [Pyodide](https://pyodide.org/)。我用服务工作线程（service worker）把 Datasette Lite 整个重写了一遍，现在它和真正的服务端应用几乎已经分不出来。

只要仔细拼一条指向 **lite.datasette.io** 的 URL，现在就可以做这些事：

- 在客户端加载 Datasette，浏览任意 SQLite 数据库、JSON 文件、CSV 文件或 SQL 脚本
- 从 PyPI 选择一个已发布的 Datasette 版本来加载
- 加载 Datasette GitHub 仓库里的某次提交、某个标签或某个分支名
- 从 100 多个 SQLite 版本里挑一个给 Datasette 用
- 从 PyPI 或 wheel 文件的 URL 安装额外的 Datasette 插件，包括 JavaScript 可视化工具

能指定 Datasette 的引用、插件和 SQLite 版本，就很适合用来链接正在做的功能演示或 bug 复现，不必再专门起一台 Web 服务器。

举个例子，看这条 URL：

<https://lite.datasette.io/?install=datasette-maplibre&url=https://gist.githubusercontent.com/simonw/39fa5d399465766039549912e2b3d291/raw/f6dfba99a75cbb8b5d9386223220eb52272767ee/demo.db&metadata=https://gist.githubusercontent.com/simonw/39fa5d399465766039549912e2b3d291/raw/f6dfba99a75cbb8b5d9386223220eb52272767ee/metadata.yml#/demo/capitals_and_countries%23map=0/4.2/180&color=continent>

点开之后，过一段短暂的加载，会看到这样的页面：

![地图界面。工具栏 View 为 Clusters，Colour by 为 continent，另有 Filter to this area 和 Download GeoJSON。南美一点的弹窗：capital Caracas，country Venezuela，continent South America，capital_population 2985000，latitude 10.502944，longitude -66.918983。图例：Africa (52)、Asia (45)、Europe (39)、North America (16)、South America (13)、Oceania (6)。文字：All 171 rows are on the map。表头 country、continent、capital_population、latitude、longitude、boundary。首行：Afghanistan，Asia，3277000，34.518636，69.181314，边界列有一张阿富汗轮廓的小图。](images/01-maplibre.webp)

> 图中文字：View 为 Clusters；Colour by 为 continent；Filter to this area；Download GeoJSON；比例尺 3000 km。弹窗：capital Caracas，country Venezuela，continent South America，capital_population 2985000，latitude 10.502944，longitude -66.918983。图例：Africa (52)、Asia (45)、Europe (39)、North America (16)、South America (13)、Oceania (6)。All 171 rows are on the map。表头 country、continent、capital_population、latitude、longitude、boundary。首行 Afghanistan、Asia、3277000、34.518636、69.181314。

这是 Datasette 在跑新的 [datasette-maplibre](https://github.com/datasette/datasette-maplibre) 插件，载入各国 GeoJSON 形状的数据库，既显示合成地图，也在表格里显示单独的边界图。

把这条 URL 拆开看它在做什么：

```
https://lite.datasette.io/
  ?install=datasette-maplibre
  &url=https://.../demo.db
  &metadata=https://.../metadata.yml
  #/demo/capitals_and_countries%23map=0/4.2/180&color=continent
```

`?install=datasette-maplibre` 会从 PyPI 安装这个额外插件。`&install=...` 可以重复多次，用来加载更多插件。

`&url=https://.../demo.db` 从给出的 URL 加载那个 SQLite 数据库。这些 URL 需要有[开放的 CORS 头](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)。我把这类文件放在 [Gist](https://gist.github.com/) 里，因为这样容易给网上的文件加上开放的 CORS 头。

`&metadata=https://.../metadata.yml` 加载[这份 metadata.yml](https://gist.githubusercontent.com/simonw/39fa5d399465766039549912e2b3d291/raw/f6dfba99a75cbb8b5d9386223220eb52272767ee/metadata.yml)。元数据文件会给若干表和 Datasette 首页加上 HTML 说明。到[这个首页](https://lite.datasette.io/?install=datasette-maplibre&url=https://gist.githubusercontent.com/simonw/39fa5d399465766039549912e2b3d291/raw/f6dfba99a75cbb8b5d9386223220eb52272767ee/demo.db&metadata=https://gist.githubusercontent.com/simonw/39fa5d399465766039549912e2b3d291/raw/f6dfba99a75cbb8b5d9386223220eb52272767ee/metadata.yml#/) 可以按元数据文件里的定义，看这个插件的其他功能。

`#/demo/capitals_and_countries%23map=0/4.2/180&color=continent` 是一个片段哈希，会变成 Datasette 内部的位置。这里先加载 `/demo/capitals_and_countries` 这个 SQL 视图，再给它附上另一个片段哈希（`%23` 是 URL 编码的 `#`），告诉地图插件缩放到某个位置，并按数据里的 `continent` 列给形状上色。

这条 URL 干了不少事。我去年在 [URL-addressable Pyodide Python environments](https://simonwillison.net/2025/Feb/13/url-addressable-python/) 里写过这种用 URL 定位软件的办法。

支持的全部 URL 参数见 [Datasette Lite README](https://github.com/simonw/datasette-lite#load-a-different-datasette-version)。

我已经开始在 Datasette 的开发过程里用 Datasette Lite。这里有[一条近期 issue](https://github.com/simonw/datasette/issues/3056#issuecomment-6902484982)，讲的是分页 bug。我在评论里用 Datasette Lite 的链接演示了旧的错误行为和新的修复：

> 这个 bug 的演示：<https://lite.datasette.io/?ref=1.0a42&sql=https://gist.github.com/simonw/75ececf61d50e6e8d50f0c150150ee81#/data/scores?_size=2&_sort=score>。点下一页，第二页是空的。
>
> 同一页在 bug 修好之后（跑的是 1.0a43）：<https://lite.datasette.io/?ref=1.0a43&sql=https://gist.github.com/simonw/75ececf61d50e6e8d50f0c150150ee81#/data/scores?_size=2&_sort=score>

## 服务工作线程是怎么做的

Datasette Lite 不是新项目。我在 [2022 年](https://simonwillison.net/2022/May/4/datasette-lite/) 发了第一版，起初有点像开玩笑（在浏览器里跑服务端应用挺好笑），但很快就显出用处。

第一版的问题是，它是一个权宜做法。它在 Pyodide 的 Web Worker 里跑 Datasette，通过那一层模拟请求，再用 `innerHTML` 把得到的 HTML 注回顶层页面。

基本的 Datasette 能用。但任何用到 JavaScript 的功能都会失败：`innerHTML` 里的 script 标签不会执行，那套 Web Worker 技巧也加载不了额外的 JavaScript 或 CSS 文件。

新版本走了完全不同的路，基于[服务工作线程](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API)。它们让 JavaScript 能拦截新页面和资源的 HTTP 请求，改由客户端代码来提供。

Datasette Lite 给整个 `lite.datasette.io` 域名注册了一个服务工作线程。父页面再创建一个 iframe，向这样的 URL 请求 Datasette 页面：

```
/app/aa94e6851595/ # 首页（HTML）
/app/aa94e6851595/data/places # 表页（HTML）
/app/aa94e6851595/-/static/navigation-search.js #（JavaScript）
/app/aa94e6851595/-/static/app.css #（CSS）
```

这些就是普通的 Datasette URL，只是加了 `/app/aa94e6851595/` 前缀。这是为什么？

`/app/<session>/` 前缀是为了多个标签页。

看上面那条 URL，它加载的是带 `datasette-maplibre` 插件的演示实例。这条 URL 定义了一个完整的、定制的 Datasette 实例。你可能在一个标签页里开着它，另一个标签页里开着我的另一条演示链接。

`lite.datasette.io` 的服务工作线程是这些标签页共用的。如果它只路由到一个 Datasette 实例，每个标签页就会共用那同一个底层实例，不管各自的 URL 想配置什么插件或其他设置。

所以父页面会生成一个随机会话 ID，用作随后所有隐藏资源和页面加载的前缀。服务工作线程再用这个会话 ID，把请求经父页面送回一个 Web Worker。那个 Web Worker 里跑的，是这个会话专属的 Datasette 实例。

（仍然需要 Web Worker，因为服务工作线程里的 Pyodide 维持不住大约 30 秒以上的状态，具体看浏览器。这里的活动部件很多。）

我让 Claude Fable 5.2 [生成了几张 SVG 图](https://gisthost.github.io/?4192a5a24136cad4c8490ccb15e87d83) 来解释这件事。下面这张是我最喜欢的，现在嵌在 Datasette Lite 的 README 里：

![架构图，标题是点击 Datasette Lite 里的链接时会发生什么。图例：request 为实线，response 为虚线。index.html 每个标签页选一个随机会话并启动一个 Web Worker。iframe 加载 /app/session/ 下的 Datasette 页面。shell.js 转发。sw.js 拦截 /app/session/。webworker.js 里是 Pyodide、ASGI 桥和 cookie 罐、Datasette ASGI 应用、SQLite。编号 1 到 7 说明请求从 iframe 到 sw.js、shell.js、Web Worker，再把响应送回 iframe。](images/02-architecture.webp)

> 图中文字：标题 What happens when you click a link in Datasette Lite。图例 request、response。index.html: the page you opened；Each tab picks a random session and starts one Web Worker。iframe：Datasette pages at /app/session/…。shell.js：the page's own script: relays。sw.js: the service worker，Intercepts requests for /app/session/…。webworker.js: a Web Worker；Pyodide: Python in WebAssembly；ASGI bridge + cookie jar；Datasette ASGI app；SQLite databases。1 The page requests /app/session/fixtures。2 sw.js intercepts it and posts it to the owning tab。3 shell.js forwards it to the Web Worker。4 Python adds cookies and calls Datasette, which queries SQLite。5 The status, headers and body return to the page。6 then to sw.js over a MessagePort。7 which hands the browser a Response. The iframe renders it。

这套系统 [今年 5 月](https://simonwillison.net/2026/May/30/pyodide-asgi-browser/) 就开始了，当时是用 Claude Opus 4.8 生成的一次 [AI 研究试探](https://github.com/simonw/research/tree/main/pyodide-asgi-browser#readme)。直到 11 月，再加上 Claude Fable 5.2，我才觉得自己对它怎么运转够熟，敢把它发到生产环境。

## 附带功能：自选 SQLite 版本

这个功能是我 [昨晚](https://github.com/simonw/datasette-lite/commit/de661dbee42a68304811a0035b78e6b683203cd1) 加的，从调查 [SQLite 里一个可能的 bug](https://simonwillison.net/2026/Nov/16/llm/) 分出来。

Datasette 应当能对上 SQLite 3.25（2018 年 9 月发布）以来的任何已发布版本。那之后又有 87 个发布。

能对着某个具体的 SQLite 版本把 Datasette 拉起来，对演示 SQLite 的新功能、排查古怪问题都很有用。

以前我在 Mac 上用 Python 跑不同 SQLite 版本，[用过各种办法](https://til.simonwillison.net/sqlite/sqlite-version-macos-python)，但并不轻松。

WebAssembly 正好适合这个。我可以在浏览器里加载一份定制的 SQLite 构建，在里面测试，关掉标签页就丢掉。

[datasette/pysqlite3-wasm-wheels](https://github.com/datasette/pysqlite3-wasm-wheels) 是我的新仓库，里面是为 [pysqlite3](https://github.com/coleifer/pysqlite3) 编译的 WebAssembly Python wheel，覆盖 163 个 SQLite 版本。每个版本有一个这样的文件名：

`pysqlite3-0.6.2-3.54.1-cp314-cp314-pyemscripten_2026_0_wasm32.whl`

这是 SQLite 3.54.1，最近的一个版本。

Datasette Lite 现在接受一个特殊的 `?sqlite=` URL 参数。它可以是 `3.54.1` 这样的版本号，解析到对应的 wheel 路径，再取回那个 wheel，装进 Pyodide 环境，并让 Datasette 使用它。

wheel 做好之后，我让 Claude Fable 5.2 做了这个附带工具，用来在任意选定的 SQLite 版本之间比较一条 SQL：<https://datasette.github.io/pysqlite3-wasm-wheels/?versions=3.54.1,3.54.0>。下面这个例子是 `select json_object('a', (select json_array(1)))` 在 SQLite 3.54.0 和 3.54.1 之间的差别：

![比较不同 SQLite 版本的 SQL。标题 SQLite versions (163 available)。选中 3.54.1 和 3.54.0。查询 select json_object('a', (select json_array(1)))。警告 Versions differ: 2 different results。3.54.1 返回 {"a":"[1]"}，3.54.0 返回 {"a":[1]}。](images/03-sqlite-compare.webp)

> 图中文字：SQLite versions (163 available)。Filter, e.g. 3.4；Clear selection；Start REPL with 2 versions。选中 3.54.1 和 3.54.0，状态为 3.54.1 ready、3.54.0 ready。查询 select json_object('a', (select json_array(1)))，旁边是 Run。警告 Versions differ: 2 different results。SQLite 3.54.1 的结果是 `{"a":"[1]"}`，键 a 的值是带引号的字符串。SQLite 3.54.0 的结果是 `{"a":[1]}`，键 a 的值是数组，没有这层引号。作者图注里的 Examples 这次没有读到。

## 其他 Python 应用也应该能这么做

Datasette Lite 的做法里，没有哪一部分是 Datasette 独有的。几乎任何 Python 应用都应该能用同一套办法：用 WebAssembly 和 Pyodide 完全在浏览器里跑，当作廉价的预览环境，用来演示功能、复现 bug。

C 和 Rust 扩展以前会挡住这种做法。现在，像样的编程智能体可以把它们编译成 Pyodide 能用的 WebAssembly。自 2026 年 4 月的 PEP 783 起，[甚至可以发布到 PyPI](https://github.com/pypi/warehouse/pull/19804)。

有一个障碍是数据库。SQLite 完全没问题。PostgreSQL 或 MySQL 在 WebAssembly 里跑，做得到，但仍然少有人走。

我希望这样的 WebAssembly 预览环境，能成为 Python 生态里的常见做法。

给 Hacker News 的标题：Full server-side Datasette Python app in the browser with service workers

发布于 [2026 年 11 月 17 日](https://simonwillison.net/2026/Nov/17/) 下午 4:48 · 在 [Mastodon](https://fedi.simonwillison.net/@simon)、[Bluesky](https://bsky.app/profile/simonwillison.net)、[Twitter](https://twitter.com/simonw) 上关注我，或[订阅通讯](https://simonwillison.net/about/#subscribe)
