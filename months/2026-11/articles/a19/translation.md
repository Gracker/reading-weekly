# 编码代理的外部沙箱

2026 年 11 月 17 日，链接日志

**[编码代理的外部沙箱](https://blog.primeradiant.com/external-sandboxes-for-coding-agents/)**。我一直在找新办法，给代理执行的代码做沙箱。重点是让试用本地模型更安全，免得一次失误或提示注入攻击让它们在机器上做出有破坏性的操作。

这个项目是我和 [Prime Radiant](https://primeradiant.com/) 一起做的。Prime Radiant 是 Superpowers 和[其他项目](https://github.com/orgs/prime-radiant-inc/repositories)背后的 AI 研究实验室。

我在 Prime Radiant 博客上的[这篇文章](https://blog.primeradiant.com/external-sandboxes-for-coding-agents/)介绍了**外部沙箱**这个模式：代理执行的代码跑在专用沙箱里，代理本身留在沙箱外面。

为了演示这个模式，我们发布了三个沙箱服务器实现：

- [external-sandbox-v86](https://github.com/prime-radiant-inc/external-sandbox-v86) 跑一个 Node.js 服务器，再用 [v86](https://github.com/copy/v86) 在 WebAssembly 里跑 Alpine Linux。
- [external-sandbox-container](https://github.com/prime-radiant-inc/external-sandbox-container) 是一个 Python 网站服务器，沙箱跑在 Apple Containers 实例里的 Alpine Linux 中。
- [external-sandbox-quicksand](https://github.com/prime-radiant-inc/external-sandbox-quicksand) 是另一个 Python 网站服务器，这次用的是微软的 [Quicksand](https://github.com/microsoft/quicksand) 沙箱库。这个库把 QEMU 和 Alpine Linux 都打进一个 Python 包。

每个实现提供同一个 localhost API。然后可以把 Pi、Claude Code 或 Codex 配成：它们要执行代码时，就把 API 调用发到这个沙箱。

沙箱还可以选配 HTTP/HTTPS 允许名单代理，这样你能精确控制代理的代码可以和哪些主机通信；另外还有凭据替换，让经过认证的 API 调用不必把密钥交给代理。沙箱还在跑的时候，可以用下面这个界面重新配置代理：

![网络策略页：允许的目的地、策略 JSON 编辑器和最近的代理活动。](images/sandbox-proxy.png)

页眉是 EXTERNAL SANDBOX，标题是 Network policy，说明是控制这个沙箱可用的目的地和 API 凭据，右上角是 Proxy enabled。

允许的目的地标着 Default deny：

- https://pypi.org：方法 GET、HEAD，路径不限
- https://files.pythonhosted.org：方法 GET，路径不限
- https://api.github.com：方法 GET，路径不限；凭据是 authorization，对应主机环境变量 GITHUB_TOKEN

说明写着：真正的 API 密钥留在主机上。凭据规则只写主机环境变量名，沙箱使用占位令牌。

编辑策略标着 Runtime only。应用更改会关掉现有的代理连接；要在重启后还留着，得另外改配置文件。JSON 编辑框在第三条来源的 methods 处被界面裁掉，可见部分没有列完。框下说明：secretEnv 填主机环境变量名，不要在这里粘贴真实密钥，guestEnv 里也不要；改 guestEnv 需要重启。按钮是 Apply policy、Discard edits、Current policy。

最近活动有 3 条。说明写着已去掉请求头、请求体和密钥值。三条是：

- 2026-11-13T21:00:37.367Z，CONNECT https://example.com /，拒绝，403，policy_denied，0 ms
- 2026-11-13T21:00:35.255Z，DELETE https://pypi.org/pypi/llm/json，拒绝，403，policy_denied，0 ms
- 2026-11-13T21:00:32.831Z，GET https://pypi.org/pypi/llm/json，允许，200，completed，500 ms

安全地运行不可信代码，我一直觉得这件事值得琢磨。外部沙箱这个模式，提供了一种利落的办法来试验不同做法。

发布于 [2026 年 11 月 17 日](https://simonwillison.net/2026/Nov/17/) 晚上 10:52。
