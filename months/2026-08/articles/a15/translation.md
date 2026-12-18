最近这一波以包管理器基础设施为攻击面的安全事件，我一直在读——周日下午干这种事正合适。反复冒出来的一个问题：这些工具在标志和配置层面到底有没有防线。每个包管理器都有一个能关掉某项检查的覆盖开关：`--allow-unauthenticated`、`--break-system-packages`、`--ignore-scripts`、一个把解析器指向别的仓库的环境变量。如果一个被攻陷的安装脚本能像坐在键盘前的人一样轻松地传入这些开关，那这项检查就形同虚设。于是我顺藤摸瓜去看命令行工具一般是怎么处理它们那些危险覆盖开关的——`sudo`、`curl`、`rm` 等等——结果这份目录攒得够长，值得单独写一篇。

## 名字与通道
GNU rm 在选项解析结束后会回头重新读一遍 `argv`。getopt\_long 接受长选项的任何无歧义前缀，这会让 `--no-p` 成为 `--no-preserve-root` 的合法拼法，所以 rm 会[检查字面字符串](https://github.com/coreutils/coreutils/blob/master/src/rm.c)，并拒绝任何更短的写法，报错“you may not abbreviate the –no-preserve-root option”。`--preserve-root` [自 2006 年起](https://lists.gnu.org/archive/html/bug-coreutils/2006-08/msg00354.html)就是默认行为，而它的覆盖开关每次都必须写全标志，这部分要求是在参数解析器本身的行为之外另加的。重新实现时很容易漏掉这一点：Rust 版 coreutils 重写 uutils 就[一直到 2026 年 3 月还在接受 `--n`](https://github.com/uutils/coreutils/issues/10188)。

只有长名、没有短名，是覆盖标志上最常见的加固方式，也是大多数包管理器采用的做法。apt 有 `--allow-remove-essential`、`--allow-downgrades`、`--allow-change-held-packages` 和 `--allow-unauthenticated`，全都只有长形式，[是 apt 1.1 从一个大而全的 `--force-yes` 中拆分出来的](https://manpages.debian.org/unstable/apt/apt-get.8.en.html)。pnpm 10 默认禁用安装脚本，并把全局重新启用开关叫作 [`dangerouslyAllowAllBuilds`](https://pnpm.io/settings/build)。hdparm 把毁盘操作挡在 [`--yes-i-know-what-i-am-doing` 后面，其中最危险的那些还要求同时带上 `--please-destroy-my-drive`](https://sourceforge.net/projects/hdparm/files/hdparm/)。名字本身就是警告：审阅脚本或 diff 的人会扫过 `-f`，但会在 `--allow-remove-essential` 上停住。

apt 在 2021 年之前还对删除关键包使用了带类型的确认短语：先打印警告，然后要求逐字符输入 `Yes, do as I say!` 才能继续。在中文 locale 下输入翻译后的短语[需要一种在纯控制台下根本不存在的输入法](https://bugs.debian.org/234886)，所以 apt 0.5.23 不再为 zh\_\* 翻译它。这项检查[不论是否 TTY 都会执行](https://lists.debian.org/deity/2012/10/msg00042.html)，于是 `echo 'Yes, do as I say!' | apt-get ...` 就能通过。2021 年 11 月，一次 Pop!\_OS 的打包冲突让 `apt install steam` 提议卸载桌面环境，那个提示[出现在一期 Linus Tech Tips 视频里](https://www.youtube.com/watch?v=0506yDSgU7M&t=597s)，结果短语还是被输了进去。两周后 [apt 2.3.12](https://salsa.debian.org/apt-team/apt/-/merge_requests/199) 用硬报错替换了这个提示；NEWS 条目里点名感谢了 Linus Tech Tips 和 System76。

[PEP 668](https://peps.python.org/pep-0668/) 说，外部管理环境的逃生门“不应该简单到只是一个 `--force` 标志”，而 pip 的 `--break-system-packages` [在 23.0.1 加入](https://github.com/pypa/pip/pull/11780)，只有长形式，报错信息还占半屏来劝退用户。但 pip 会自动把每个长选项同时映射到一个环境变量和一个配置文件键，且没有按选项关闭这种映射的办法。在 `.bashrc` 里写 `PIP_BREAK_SYSTEM_PACKAGES=1`，或在 `pip.conf` 里写 `break-system-packages = true`，就等于永久打开它；[pip 自己的测试套件](https://github.com/pypa/pip/blob/main/tests/functional/test_pep668.py)都得先清掉这个环境变量，才能测到未被覆盖的路径。

Node.js 在 [`src/node_options.cc`](https://github.com/nodejs/node/blob/main/src/node_options.cc) 里逐个把选项标记为 `kAllowedInEnvvar` 或 `kDisallowedInEnvvar`，如果被禁止的选项通过 `NODE_OPTIONS` 传进来就直接报错退出。`--eval`、`--print`、`--interactive` 以及任何指定要运行的脚本的选项都在[禁止列表](https://nodejs.org/api/cli.html#node_optionsoptions)上，而[引入该机制的 PR](https://github.com/nodejs/node/pull/12028) 也把 `--tls-cipher-list` 放进了这个列表，理由只有一行：“出于安全考虑禁止”。cargo 的配置参考用同样的方式标记仓库 `[source]` 替换和 `[patch]` 表——[“环境变量：不支持”](https://doc.rust-lang.org/cargo/reference/config.html)，所以要把构建指向另一个 crate 源，得靠磁盘上的文件，而不是导出的变量。npm 12 限制的是另一条通道：在项目范围的安装中从命令行传 `--allow-scripts` 会抛出 [`EALLOWSCRIPTS`](https://github.com/npm/cli/pull/9424)，把这项策略逼进 `package.json`，从而可以被纳入版本库并接受审阅。

Daniel Stenberg 在 2017 年就论证过不能只靠名字：当时一位 curl 用户[提议](https://curl.se/mail/archive-2017-04/0002.html)弃用 `-k`、只保留 `--insecure`，理由是两字符的标志在脚本里很难被发现，也很容易被插进去。Stenberg [拒绝了](https://curl.se/mail/archive-2017-04/0004.html)：误用来自复制粘贴，用户从 Stack Overflow 的回答里把 `-k` 搬过来而不细看，他们同样会随手搬 `--insecure`。加警告只会带来疲劳，而不是谨慎。curl 8.x 至今仍接受 `-k`，但等价的 `CURL_INSECURE` 环境变量并不存在；手册页 [ENVIRONMENT 一节](https://curl.se/docs/manpage.html#ENVIRONMENT)里的每一条都保持校验开启。

## 前置条件与作用范围
`git push --force-with-lease` 附加了一个前置条件，而不是依赖拼写：只有当远端 ref 与我上次拉取的内容一致时才覆盖，所以如果期间别人推过，这次强制推送就会失败。这个检查后来被发现有漏洞：开着后台自动 fetch 的编辑器会更新跟踪 ref，而用户看不到新的提交，于是即便用户的心智模型已经过期，租约仍然匹配。git 2.30 加入了 [`--force-if-includes`](https://git-scm.com/docs/git-push#Documentation/git-push.txt---force-if-includes)，额外要求远端顶端提交出现在本地分支的 reflog 里，这样已拉取但未查看的提交仍会挡住推送。

`go get -insecure` 会作用于该命令触及的一切，Go 1.17 [移除了它](https://go.dev/doc/go1.17)，改用 [`GOINSECURE`](https://go.dev/ref/mod#environment-variables)，它接受以逗号分隔的模块路径 glob 列表，使未经校验的拉取只对匹配的路径生效。pacman 走了同一条路：覆盖文件冲突检查的布尔型 `--force` 在 5.1 中被移除，换成 [`--overwrite <glob>`](https://man.archlinux.org/man/pacman.8)，必须指明要覆盖什么。Nix 的 [`permittedInsecurePackages`](https://nixos.org/manual/nixpkgs/stable/#sec-allow-insecure) 要求写出带版本号的包名，比如 `openssl-1.1.1w` 而不是 `openssl`，于是版本一变例外就不再匹配，构建会再次失败，直到有人重新批准。Composer 2.2 的 [`allow-plugins`](https://getcomposer.org/doc/06-config.md#allow-plugins) 是 `composer.json` 里按插件配置的映射，而不是一个全局开关。cargo 的 `[patch]` 表也是按 crate 生效的。

`systemctl reboot --force` 跳过各 unit 的有序关闭，而传两次 `--force` 则会[跳过 systemd 本身](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html#-f)，直接从 systemctl 进程发出 `reboot(2)` 系统调用，这样即便 PID 1 已经卡死也能工作。

Ceph 删除存储池的命令叠了三层机制：`ceph osd pool delete NAME NAME --yes-i-really-really-mean-it`，存储池名字给两次，而且服务端的 monitor 仍然会拒绝，除非在其配置里把 [`mon_allow_pool_delete`](https://docs.ceph.com/en/latest/rados/operations/pools/#deleting-a-pool) 设为 true。

## 带外
Docker 只把 [`insecure-registries`](https://docs.docker.com/reference/cli/dockerd/) 放在守护进程配置里，所以要从不受校验的仓库拉取，就意味着得重新配置守护进程。设置了 [`receive.denyNonFastForwards`](https://git-scm.com/docs/git-config#Documentation/git-config.txt-receivedenyNonFastForwards) 或 `receive.denyDeletes` 的 git 服务器，无论客户端发什么标志都会拒绝强制推送。Homebrew 的 `HOMEBREW_FORBIDDEN_FORMULAE` 及其同类变量让管理员可以阻止安装，而 `HOMEBREW_FORBIDDEN_OWNER` [指明是谁定的这条策略](https://docs.brew.sh/Manpage#environment)，这样报错信息告诉用户的是该找谁，而不是该敲什么。它和 [`HOMEBREW_SYSTEM_ENV_TAKES_PRIORITY`](https://github.com/Homebrew/brew/pull/15787) 一起写在 `/etc/homebrew/brew.env` 里，系统文件在用户的 shell 环境之后应用并覆盖它，因此在 shell 里导出的值会被丢弃。

`csrutil disable` 一直要求启动到恢复模式。`spctl --master-disable` 曾经可以在普通终端里关掉 Gatekeeper，但在 macOS 15 上它会[打印“此操作不再受支持”](https://derflounder.wordpress.com/2024/09/23/spctl-command-line-tool-no-longer-able-to-manage-gatekeeper-on-macos-sequoia/)并把用户引导到系统设置；现在要持久地全局关闭，需要一个 MDM 配置描述文件或一次交互式的系统设置修改，而不是一条可以写进脚本的命令。

sudo 的凭据缓存会过期，而不是要求走另一条通道：每个终端[默认五分钟](https://www.sudo.ws/docs/man/sudoers.man/)。PowerShell 里的 `Set-ExecutionPolicy -Scope Process` 只在当前 shell 会话内有效，GitHub 针对敏感账户设置的 sudo 模式会在几个小时后重新要求验证。Ceph 的 `injectargs`——不重启 monitor 设置 `mon_allow_pool_delete` 就是靠它——会在 monitor 重启时被清空。把这些例子放到同一组六个属性上：

|   | 长名，无短形式 | 无环境变量通道 | 必须指明目标 | 会失效 | 检查状态 | 带外 |
| --- | --- | --- | --- | --- | --- | --- |
| `rm --no-preserve-root` | ✓ | ✓ |   |   |   |   |
| pip `--break-system-packages` | ✓ |   |   |   |   |   |
| apt `--allow-remove-essential` | ✓ | ✓ |   |   |   |   |
| pnpm `dangerouslyAllowAllBuilds` | ✓ | ✓ |   |   |   |   |
| curl `-k` / `--insecure` |   | ✓ |   |   |   |   |
| cargo `[source]` replacement |   | ✓ | ✓ |   |   |   |
| git `--force-with-lease` | ✓ | ✓ |   |   | ✓ |   |
| pacman `--overwrite <glob>` | ✓ | ✓ | ✓ |   |   |   |
| Go `GOINSECURE` |   |   | ✓ |   |   |   |
| Composer `allow-plugins` |   | ✓ | ✓ |   |   |   |
| Nix `permittedInsecurePackages` |   |   | ✓ | ✓ |   |   |
| sudo credential cache |   |   |   | ✓ |   |   |
| Docker `insecure-registries` |   |   | ✓ |   |   | ✓ |
| git `receive.denyNonFastForwards` |   |   |   |   |   | ✓ |
| Homebrew `FORBIDDEN_*` + system priority |   |   | ✓ |   |   | ✓ |
| macOS `csrutil disable` | ✓ | ✓ |   |   |   | ✓ |
| Ceph pool delete | ✓ | ✓ | ✓ | ✓ |   | ✓ |

## 威胁模型
一个不能被缩写、必须写全的长标志能挡住手滑打出的 `-f`，也能在有人扫 diff 时跳出来。TTY 检查能挡住 `yes | tool`，服务端配置无视客户端发来的任何标志，而带类型的短语，按 apt 的经历看，几乎挡不住什么。堵掉环境变量通道能挡住被投毒的父进程，而对包管理器来说，这个父进程往往正是该工具自己刚装上的东西。

一个 npm postinstall 脚本、一个 `setup.py`、一个 `build.rs`、一份 Homebrew formula 的 `install` 块：这些都运行在包管理器的环境里，都可以再次调用包管理器，或者导出后续调用会读取的变量。2026 年 6 月 [140 个 `@mastra/*` npm 包被攻陷](https://socket.dev/blog/mastra-npm-packages-compromised)时，注入的载荷在回连之前在自身进程里设置了 `NODE_TLS_REJECT_UNAUTHORIZED=0`，因为 Node 无条件地从环境中读取它。在 [CVE-2024-48990](https://www.qualys.com/2024/11/19/needrestart/needrestart.txt) 中，以 root 运行的 `needrestart` 从它正在检查的非特权进程那里继承了 `PYTHONPATH`，并借此执行了攻击者的代码。Homebrew 的 `bin/brew` 在任何 formula 代码运行之前，先用固定的白名单[通过 `env -i` 重新执行自己](https://github.com/Homebrew/brew/pull/1753)，另外在求值 tap 的 Ruby 代码之前[剥离环境中任何匹配 `token`、`key`、`password`、`cookie` 或 `auth` 的内容](https://github.com/Homebrew/brew/blob/master/Library/Homebrew/extend/ENV/sensitive.rb)。Node 的 `kDisallowedInEnvvar` 列表、cargo 不支持环境变量的 `[source]` 表，以及 npm 的 `EALLOWSCRIPTS`，防的都是包管理器的调用者本身就是一个包的情况。

全局的 `NIXPKGS_ALLOW_INSECURE=1` 或 `GOINSECURE=*` 会作用于从那一刻起解析出的每一个依赖，包括被其他包拉进来的传递依赖。Nix 把版本钉在条目里，意味着为 `openssl-1.1.1w` 授予的例外会在某个依赖升级到更新的有漏洞构建时失效；而 Composer 的 `allow-plugins` 映射中为 `phpstan/extension-installer` 加的那一条，只作用于该插件本身。布尔型的覆盖开关会触及它下游的一切，具名的只触及它点到名的东西。

pip 的 PEP 668 报错信息结尾是“You can override this, at the risk of breaking your Python installation or OS, by passing –break-system-packages.”。apt 在传入 `-y` 时的报错是“Essential packages were removed and -y was used without –allow-remove-essential”，而人在终端里看到的交互式报错则不包含这个标志——apt 的两条代码路径中，被告诉怎么绕过检查的恰恰是自动化的那条。pip 的这条信息和 apt 的 `-y` 信息都把下一条命令写得明明白白，任何会解析错误输出并重试的东西都能照做：一个 CI 包装脚本、一个 shell 出去调用系统包管理器的 `build.rs`、一个装机脚本，或者越来越多的、把 stderr 当作指令来读的 agent。
