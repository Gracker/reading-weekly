# Omarchy：任意用户进程都可提权至 root

**Omarchy 默认 Docker 配置中的一个安全问题意味着，实际上用户桌面会话中运行的每一个程序都可以在没有密码、无需 `sudo`、也不弹出权限提示的情况下提权至 root。**

如果你在使用 [Omarchy](https://omarchy.org)，最重要的一点结论很简单：**升级到 4.0.1。**

我已通过该项目的负责任披露流程私下报告了此问题。底层配置现已被修复，因此我现在公开细节，以说明该问题是什么，并提醒用户更新自己的系统。

## 问题所在

Omarchy 将其默认用户配置为 Linux `docker` 组的成员。

这使得用户无需输入 `sudo` 即可运行如下命令：

```
docker run ...
```

（即无需输入 `sudo`。）

在 Arch 上，Docker 守护进程以 root 身份运行，并监听：

```
/var/run/docker.sock
```

`docker` 组的成员可以与该套接字通信。Docker 官方明确警告过：`docker` 组会向用户授予 root 级别的权限。

能够访问 Docker 套接字的进程，可以让以 root 身份运行的 Docker 守护进程以 root 身份启动一个容器，把宿主机文件系统的任意部分挂载进该容器，以 root 身份操作这些文件，并以 root 身份运行代码。

在受影响的 Omarchy 系统上，这意味着默认用户以及在该用户会话中启动的所有进程都拥有 root 权限。

## 概念验证

在一台全新安装的受影响 Omarchy 系统上，尝试读取 `/etc/shadow`：

```
$ cat /etc/shadow
cat: /etc/shadow: Permission denied
```

接着查看你当前用户所属的组：

```
$ id
uid=1000(tester) gid=1000(tester) groups=1000(tester),967(docker),992(input),998(wheel)
```

然后借助以 root 身份运行的 Docker 来读取这个受保护的文件：

```
$ docker run --rm -v /:/hostroot alpine cat /hostroot/etc/shadow
root:$6$...
bin:!*:...
daemon:!*:...
...
```

命令由普通用户进程发起，但实际的文件系统
访问是通过一个以 root 身份运行的守护进程完成的。

## 范围

Linux 的附加组会被子进程继承，因此这会影响
整个用户会话。

遍历该用户的 `systemd --user` 实例之下的进程树可以看到，
会话中几乎每个普通进程都带有 Docker 组。

这意味着几乎每一个可能运行不受信任代码的进程，都可以
拿到 root，包括：

- AI 编码代理（coding agents）和代理运行环境（agent harnesses）
- 网页浏览器
- 编辑器和 IDE
- npm 脚本
- 各种开发工具
- 后台进程

换句话说，**一个普通用户应用被攻破，就可能立刻
演变成整台机器被攻破。**

## 安全默认值

这种配置还有另一个重要问题。它是默认启用、可以退出（opt-out），而不是
需要主动选择加入（opt-in）。用户并不需要真的使用 Docker。
安全上的取舍已经替他们做好了，应用在默认账户上，而且这个取舍
并没有向用户解释。

涉及安全的默认值之所以重要，正是因为许多用户会合理地
假设操作系统默认是安全的，并且会告知或提示
他们去主动选择加入那些不那么安全的设置。

## 误导性的文档

Omarchy 确实在它的开发工具文档中提到了 Docker 组：

> Omarchy 会安装运行 [docker] 所需的一切。这包括 [&mldr;]
> 让你以普通用户身份而不是 root 身份运行 Docker 所需的用户组更改。

其安全影响与普通读者从“不是以 root 运行”中可能推断出的结论几乎相反。读到那段描述的用户有理由认为 Omarchy 以某种 rootless（无 root）模式配置了 Docker。事实并非如此。

## 受影响的版本

此问题影响 4.0.1 之前的版本。我在最新的 3.x 镜像（3.8.4）上测试过，同样受到影响。

## 时间线

从该问题引入到解决期间的提交时间线：

- [2025年6月1日 — 引入 Docker 组成员身份 `25799ee`](https://github.com/basecamp/omarchy/commit/25799ee91f54c35e6d340df3aae8ac2b21fae0a4)
- [2025年6月2日 — Docker 组添加被临时禁用 `c5ee230`](https://github.com/basecamp/omarchy/commit/c5ee230dafe665d78b65b116fb23cae3ead6b174)
- [2025年6月17日 — 重新启用 Docker 组成员身份 `fdd2aaf`](https://github.com/basecamp/omarchy/commit/fdd2aaf4d1f84647ac08de04384313a0c681afdb)
- [2026年8月24日 — 从默认配置中移除 Docker 组成员身份 `b5ded31`](https://github.com/basecamp/omarchy/commit/b5ded31e2f9a86a15442e838f0e548346b91f375)

## 更大的背景

随着 AI 越来越多地针对核心基础设施产出高危 CVE，安全必须成为所有开发者首要关注的问题，对于面向开发者的发行版作者来说尤其如此。最近有无数报告称，开发者机器被攻陷，其访问权限被用来污染软件供应链或攻击生产系统。开发者之所以是高价值目标，是因为他们通常被授予的访问权限级别很高。开发者的机器通常为了便利而关闭安全护栏，把凭据以明文形式存放在 dotfile 中，并且不断累积对各个系统的访问权限。这种情况**必须**改变。

我确信这只是 DHH 的一时疏忽，他并不了解加入 docker 组意味着什么。没有哪个发行版能在安全方面做出完美的决定。这个问题被报告后响应速度之快让我惊讶，这是个健康的信号。

话虽如此，这并不是我第一次遇到 Omarchy 的安全问题，坦白说，就目前的情况而言，我并不信任它的决策流程能保证我对自己发行版所期望的安全水平。我希望这一点将来能有所改变，因为 Omarchy 有很多值得喜欢的地方。

## Podman

如果你是 Linux 上的 Docker 用户，又不想被迫授予 root 权限（哪怕是带 sudo 的方式）来运行容器，那么我强烈推荐你试试
[Podman](https://podman.io/)。Podman 是无守护进程的。你的容器以普通子进程的形式运行在各自的用户命名空间里，不需要任何形式的 root 访问权限。我已经用了 Podman 好几个月，它完全取代了我所有的 Docker 工作流。我非常推荐你试一试。

## 参考资料

- [Docker：以非 root 用户身份管理 Docker](https://docs.docker.com/engine/install/linux-postinstall/#manage-docker-as-a-non-root-user)
- [Omarchy Docker 文档](https://omarchy.org/manual/development-tools/#docker)
