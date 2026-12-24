2026 年 10 月 9 日 · 链接博客

**[Deno 将加入 Cloudflare](https://deno.com/blog/cloudflare)**（[消息来源](https://news.ycombinator.com/item?id=50019911 "Hacker News")）今年 8 月，Deno 团队发布了第一版 [celld](https://github.com/denoland/celld)。他们把 Cloudflare Workers 的 Durable Objects 模式做成了开源实现。

今天，Cloudflare 要全资收购 Deno，目标是在 `celld` 的基础上，「让自行托管 workerd 也能得到一等支持，方便大家用 Workers 编程模型构建和运行应用」（见 [Cloudflare 博客](https://blog.cloudflare.com/deno-joins-cloudflare/)）。

坏消息是，再过一年，Cloudflare 就不会继续维护 Deno 本身了：

> 我们会再支持 [Deno 运行时](https://github.com/denoland/deno)一年，每月发布一个版本，修复缺陷并提供安全更新。一年后，我们就会停止开发 Deno 运行时。Deno 将继续开源，欢迎有意接手的人继续开发。

Deno 和 Node.js 的创建者 Ryan Dahl 在 Hacker News 的[一条评论](https://news.ycombinator.com/item?id=50019911#50023277)里解释了这个决定：

> 这是大家共同做的决定，我也赞成。最盼着它成功的人是我，在它身上下功夫最多的也是我。可我已经不觉得在这个项目上能做出对我来说最重要的工作了。Deno 有些好点子，工程上也做得很好，可到头来，它解决不了什么大问题。兼容 Node 的引力太强，把它吸了进去，逼得它一举一动都得跟 Node 一模一样。何必再实现一遍 Node？它用得好好的。性能、使用体验或安全性好上那么一点，不够。
>
> 我想做的是设计强大的新抽象。celld 用起来效果出奇地好，单靠对象存储就能完成协调和持久化。它可不只是换一套略有不同的 API 来操作文件系统或访问网络。它给服务器端开发带来了一套全新的模型。

我一直最喜欢 Deno 的权限系统。运行 Deno 脚本时，你可以准确指定它能读写哪些文件和目录，能访问网络上的哪些主机。

如今 Node.js [也有类似的权限模型](https://nodejs.org/api/permissions.html)，2023 年 4 月[随 Node v20.0.0 引入](https://nodejs.org/en/blog/release/v20.0.0)，2025 年 1 月[在 Node v22.13.0 中宣布进入稳定阶段](https://nodejs.org/en/blog/release/v22.13.0)。不过，它还不支持把特定网络主机列入允许名单。网络访问要么全开，要么全关。

发表于 [2026 年 10 月 9 日](https://simonwillison.net/2026/Oct/9/)晚上 10:48
