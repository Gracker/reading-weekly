# 软件慢，问题出在设计上，不在语言慢

很多人[都在说](https://rustify.rs/articles/rails-world-2026-keynote-dhh-hey-rust-ai-agents)，AI 会用更快的语言重写软件，让软件跑得更快。可一般来说，这话不成立。大多数程序换成 C 或 Rust 重写，速度也不会有多大起色。

怎么会呢？有些语言比另一些快好几个数量级。比如 C 的速度能[达到](https://news.ycombinator.com/item?id=9753366) Python 的 50 倍。那把我的 Python 程序用 C 重写，速度不就能变成原来的 50 倍了吗？不能。软件性能通常取决于 I/O，语言本身的速度影响没那么大。碰上语言速度确实要紧的地方，大多数慢语言也早就有了常用的库，能让程序跑出接近 C 的速度。总的来说，性能问题在于*设计*，不在于选哪门语言。

<a id="most-real-programs-are-io-bound"></a>

### 实际用到的程序大多受制于 I/O[](#most-real-programs-are-io-bound)

想想一个带数据库、只做简单增删改查（CRUD）的网站。处理一次请求，可能有 50% 的时间<a id="fnref-1"></a>[1](#fn-1)花在查数据库上：取出当前用户、要访问的记录、相关的用户成员关系或设置，等等。用 C 重写这个网站，能加快的只有另外那 50%，所以提速有个硬上限<a id="fnref-2"></a>[2](#fn-2)。请求处理速度最多变成原来的 2 倍（实际可能更接近 1.5 倍）。这也不差，但离快一个数量级还远着呢。

换句话说，大多数实际用到的程序都「受制于 I/O」：大部分时间都在等某个地方读入或输出数据。相比之下，「受制于 CPU」的程序大部分时间都在忙着干活。受制于 I/O 的程序未必得用数据库。程序经常要等某个第三方 API 返回结果，或是等磁盘读写数据。就算把 `curl` 的代码加速到原来的 100 倍，你恐怕都察觉不到，因为 `curl` 的时间全花在等网络上了。

<a id="slow-languages-already-delegate-work-to-fast-languages"></a>

### 慢语言早就把活儿交给快语言干了[](#slow-languages-already-delegate-work-to-fast-languages)

那些明摆着不受 I/O 限制的活儿呢？比如维基网站得把存下来的 Markdown 转成可以渲染的 HTML<a id="fnref-3"></a>[3](#fn-3)。用更快的语言重写这部分，速度不会快一大截吗？会！所以做这件事的应用才会用 [cmark-gfm](https://github.com/github/cmark-gfm) 这样的库，把 Markdown 渲染交给更快的语言去做。一般来说，大多数慢语言靠调用这类库也能写出很快的程序。Python 慢是出了名的，可做机器学习、数学计算这类受制于 CPU 的工作，它也很有竞争力，因为它有[一大批](https://pytorch.org/)[库](https://www.tensorflow.org/)能把这些活儿交给快速的 C 代码。要是一个 Python 程序有 80% 的时间都在 GPU 上做矩阵乘法，那你用 C 重写它，多半也没法提速，因为那些矩阵乘法本来就是用精心优化过的 C 或汇编代码在算。

当然，有些程序确实用慢语言做了大量受制于 CPU 的工作。一个程序要是没经过工程师的精心打磨，应该会有不少[很容易就能改进的地方](https://www.seangoedecke.com/low-hanging-fruit/)。但这些程序往往不太重要。真重要的话，早在 AI 让优化变得（相对）容易之前，就有人动手优化了。这并不意味着找不到值得重写的实用程序。Actual Computer 最近就用汇编[重写了](https://github.com/actual-computer/toks) tiktoken，提速相当明显<a id="fnref-4"></a>[4](#fn-4)。不过，靠这种办法革新某个计算领域，没戏。就连加快分词，能带来的好处也有限，因为跟推理耗时相比，分词只占一小部分。

<a id="speeding-up-software-typically-involves-a-redesign"></a>

### 给软件提速通常得重新设计[](#speeding-up-software-typically-involves-a-redesign)

话虽如此，我觉得大多数软件离它能达到的速度还差得远。常用软件要大幅提速，我很乐观，用不用 AI 都一样。不过我认为，大部分提速要靠重新设计程序，而非换门更快的语言重写。

Bryan Cantrill 在 2018 年的[一篇文章](https://bcantrill.dtrace.org/2018/09/18/falling-in-love-with-rust/)里讲过他尝试用 Rust 重写一个 C 程序的经历。原来的 C 程序在设计上精心做了优化，跟 Rust 的借用检查器合不来，改起来很难。他索性放弃照搬，用 Rust 按最朴素的办法写了一遍，心想至少会慢 20%。结果反倒*快了* 30%。究其[原因](https://bcantrill.dtrace.org/2018/09/28/the-relative-performance-of-c-and-rust/)，主要是 Rust 内部倾向于用 B 树而非二叉搜索树，而 B 树碰巧能更有效地利用缓存。所以，即便工作负载主要受制于 CPU，写程序的人又很擅长写高性能 C 代码，主导性能的依然是设计，而非语言速度。

这跟我自己用更高层的语言时的经历很像。回想我做过的那些大幅提速的改动，几乎全是重新设计软件，让它少干点活：

-   缓存慢操作的结果（通常是外部 API 的调用结果）。
-   异步执行慢操作，放到后台任务里，或是挪到请求和响应的周期之外。
-   把顺序执行改成并行执行（有时为此得把大操作[拆开](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Range_requests)）。
-   把一组 SQL 查询合成一条（解决 [N+1](https://planetscale.com/blog/what-is-n-1-query-problem-and-how-to-solve-it) 问题）。
-   用一条快的 SQL 查询替换一条慢的。
-   跳过没必要的慢操作（比如在分页视图里，只取当前页各条记录的附属数据）。

这些办法跟语言跑得有多快毫无关系。其实，用慢一些的高级语言写代码，优化起来反而可能容易得多，因为一眼就能看出程序在做什么。假如我（不知出于什么原因）先用汇编重写了 Web 服务器，那我就很难注意到有个 N+1 查询，或者某个 API 调用其实可以挪到后台任务里，诸如此类。

<a id="conclusion"></a>

### 结论[](#conclusion)

现在人人都在让自己的 AI 智能体用 Rust、C 或者汇编重写程序。挺好玩，可这算不上在认真做优化。靠这种重写能明显提速的程序，范围非常窄。

要是你想用 AI 让什么都跑得更快（你当然应该这么想！），那就该让智能体给程序做性能分析，找出热点，再建议怎样重新设计程序要做的事。偶尔你会遇到一个热点，确实受制于 CPU，又没法靠重构减少工作量。在这种少见的情况下，换门更快的语言重写那一段会有帮助。可一上来就直接重写，效果会比大多数人想的差得多。

换门语言重写软件有很多好理由：可移植性、效率、可维护性，等等。但要是单论*速度*，你还是把心思花在程序设计上更划算。

补记：这篇文章在 [lobste.rs](https://lobste.rs/s/hd72yt/software_is_slow_because_bad_design_not) 上收到了几条很精彩的评论，大多在批评我。

不少评论者[不同意](https://lobste.rs/c/wcyo4k)我说的 CRUD 软件受制于 I/O，理由是查一次数据库只要约 5 毫秒，响应一次请求却要约 500 毫秒。这得看实际数据。我这么说，是因为我盯着看过几千张 Ruby 火焰图。一次请求发出几十甚至几百次查询，或是依赖耗时远超 5 毫秒的大查询或内部 API 调用，都不稀奇。不过我做这行以来，虽说分析过*很多* Rails 端点的性能，却只在两家公司做过。也许别家的单体应用不一样。

排第一的[评论](https://lobste.rs/c/mhuwnq)说，很多程序并不受制于 I/O，比如浏览器布局引擎、3D 渲染器、文字处理软件和神经网络。我同意这些例子都受制于 CPU，但我觉得大多数工程师做的都不是这类工作。凭我的感觉，全世界的浏览器布局引擎、3D 渲染器和神经网络程序加起来，数量也许只有 CRUD 程序的 5% 左右（不过在公开*讨论*编程时，这些话题倒占了五成以上，因为问题更有趣）。也许我想错了！

还有[几位评论者](https://lobste.rs/c/vcnyyd)[提到](https://lobste.rs/c/n031ad)[这一点](https://lobste.rs/c/s5dkdu)：每门语言都有自己的生态，有的让人更容易做出好性能，有的则增加难度。我同意，不过在我看来这属于*设计*问题：有些语言用起来，快的设计比慢的设计更顺手。要是换门语言能让你更容易改设计，那当然，换语言有可能让程序跑得更快。

总之，我还是觉得自己的观点经得起实践检验。要是拿着大语言模型到处试着「用 C 重写软件来提速」，你会发现，有些软件已经优化得出奇地好，重写也占不到多少便宜；有些工作负载受制于 I/O，没那么容易提速。你该让大语言模型做的是「重新设计软件来提速」。

* * *

1.  <a id="fn-1"></a>这个比例可能高得离谱（如果你平时用的是慢语言，或做的工作受制于 CPU），也可能低得离谱（如果你不属于上述情况）。按我的经验，至少对解释型语言来说，大致是这个量级。

    [↩](#fnref-1)
2.  <a id="fn-2"></a>它的正式名称是[阿姆达尔定律](https://en.wikipedia.org/wiki/Amdahl%27s_law)。

    [↩](#fnref-2)
3.  <a id="fn-3"></a>为什么不直接存 HTML？可以存，但有时不同用户看到的 HTML 内容不一样（再说就算存 HTML，也得至少转换一次）。

    [↩](#fnref-3)
4.  <a id="fn-4"></a>他们说速度是 tiktoken 的 4 至 23 倍，在我的笔记本上跑起来也确实有 5 倍左右。不过也可以说，提速是因为重新设计后不再依赖正则表达式，未必是带 Python 绑定的 Rust 本身有什么速度问题。

    [↩](#fnref-4)

* * *

如果你喜欢这篇文章，可以考虑[订阅](https://buttondown.com/seangoedecke)新文章的邮件通知，或者[把它分享到 Hacker News](https://news.ycombinator.com/submitlink?u=https%3A%2F%2Fwww.seangoedecke.com%2Fsoftware-is-slow-because-of-bad-design-not-slow-languages%2F&t=Software%20is%20slow%20because%20of%20bad%20design%2C%20not%20slow%20languages)。

下面这篇文章和本篇有几个相同的标签，先读一小段。 

> 哪些需求你没有？
>
> 设计软件时，弄清哪些功能可以不要，和弄清哪些功能必须有一样重要。哪些地方能妥协？什么可以慢一点、数据旧一点、没那么灵活一点？弄清这些，往往就能找到简洁漂亮的设计。
>
> 比如 [Unicorn](https://github.com/defunkt/unicorn/) 这类预先派生子进程的 Web 服务器。服务器实例之间没有共享可变状态这项功能，所以每个实例都能跑在自己的进程里，不费额外工夫就有了隔离。Unicorn 又特意不处理慢客户端的问题，所以可以直接让请求在 Unix 套接字上排队，实现起来简单多了。
> [继续阅读……](https://www.seangoedecke.com/what-requirements-dont-you-have/)

* * *
