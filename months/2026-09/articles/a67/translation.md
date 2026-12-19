# 你该用 rootless 容器了

前几天，某个较新的 Linux 发行版（那个由种族主义者领导、所以这里不点名）披露了一个严重漏洞。这个漏洞有意思的地方在于，它源于该发行版的安装程序默认应用的一种非标准 Docker 配置，而且没有告知用户这种配置正在制造安全风险。最终结果是，这些系统上运行的任何进程都能把自己提升到 root，不需要密码、`sudo` 或任何用户确认。

这次事件没有影响到我，但它提醒了我：想把 Docker 配置得安全并不容易。如果你有兴趣了解 Docker 的问题出在哪、可以做些什么，那你来对地方了。

## Docker 的问题

Docker 的安全问题源于它从一开始就选择了客户端-服务器架构。在标准安装中，Docker 守护进程在后台以 `root` 用户运行，通过 API 提供全部功能。像 `docker-cli` 这样的客户端通过 Docker socket 向这个 API 发送请求，服务器则在 socket 上监听。

因为 Docker 守护进程以 `root` 用户运行，获得其访问权限的攻击者就能以 root 权限执行代码。你可能会想这只是理论上的，或者是个不太可能发生、极其复杂隐蔽、只有天才黑客才能利用的漏洞。那再想想。

下面这个简单例子展示了，我如何只用 `docker` 命令、不用密码，就在自己的 Ubuntu 26.04 系统上获得 root 访问权限：

```
# as a regular user, the following command fails
$ ls /etc/sudoers.d/
ls: cannot open directory '/etc/sudoers.d/': Permission denied

# but I can ask Docker to run this command and it works, no questions asked! 
$ docker run -v /:/host alpine:latest ls /host/etc/sudoers.d/
90-cloud-init-users
README
```

如果不清楚这是怎么做到的：上面的 `docker run` 命令启动了一个标准的 Alpine Linux 容器，把宿主机的整个文件系统挂载到 */host* 路径下。因为容器是通过 Docker 守护进程以 root 账户运行的，它能访问所有文件，从而绕过发出 `docker run` 命令的用户所受到的任何限制。注意这里不需要身份验证，也不用输入任何密码，命令直接就成功了。稍微复杂一点的恶意脚本可以用同样的手法修改或外传系统文件、安装定时任务之类，而用户完全不会察觉。

现在我也不想骗你。上面这种提权攻击并不是在每种 Docker 安装上都能生效。如果你只是做一个 Docker 的基础安装，那么“提权”其实没什么意义，因为默认安装下 `docker` 命令只有 `root` 用户能用。如果你想用普通用户账户运行 Docker，就必须用 `sudo docker`，那需要身份验证。

这类攻击之所以可行，是因为用户常常为了图方便而放宽 Docker socket 的访问权限。一个非常常见的非标准配置改动，是把自己加入机器上的 `docker` 组，这样就可以不用 `sudo` 运行 `docker` 命令。我在上面演示时就是这么做的，文章开头提到的那个 Linux 发行版也在没有通知用户的情况下这么做了。

事实是，只以 root 用户身份使用 Docker 极其不方便，以至于如何在不用 `sudo` 的情况下重新配置它，官方 Docker 网站上都[有文档说明](https://docs.docker.com/engine/install/linux-postinstall/#manage-docker-as-a-non-root-user)——尽管这在安全上是个噩梦。我猜如果你在 Linux 上用 Docker，你就已经做了这个改动，因此你的系统容易受到提权攻击。

### 那 macOS 和 Windows 上的 Docker 呢？

上面讨论的一切都针对在 Linux 上运行 Docker。事实上，Docker 只能在 Linux 上运行，所以 Docker Desktop 这类支持其他操作系统的产品，只能用创建一个 Linux 虚拟机（VM）的办法，让 Docker 在里面跑。

老实说，我对这些方案具体怎么工作并不太熟悉，但可以想象它们用的大概是 QEMU、Hyper-V 之类的标准虚拟化工具来承载 Docker 所在的 Linux VM。这就在物理宿主机之外多了一层隔离，所以我的印象是，在这些操作系统上运行 Docker，宿主机面临的风险要小得多。如果有熟悉这些工具的人愿意在文末评论区补充细节，欢迎。

我认为 WSL——Windows 自带的原生 Linux 支持——需要当作特殊情况对待。WSL 与操作系统的集成要紧密得多，Linux 内核直接运行在宿主机上。因此可能存在与普通 Linux 系统类似的风险。同样，如果你有相关经验愿意分享，我很想听听。

## 另一种选择：rootless 容器

如上所述，Docker 选择了客户端-服务器架构，这在很大程度上导致了传统的 root 拥有的守护进程。但还有其他运行容器的方式，不依赖 `root` 用户。在众多替代平台中，我想提两个：

- [Docker in rootless mode](https://docs.docker.com/engine/security/rootless/)：标准 Docker 安装流程的一种变体，守护进程以用户级服务的方式运行
- [Podman](https://podman.io/)：无守护进程的容器平台

我觉得 rootless Docker 这个方案有点取巧。官方[安装说明](https://docs.docker.com/engine/security/rootless/#install)要求你先做一次常规安装，然后手动禁用 Docker 守护进程，最后运行他们提供的脚本，为当前用户创建一个用户级守护进程来替代。

而 Podman，装上就完事了，额外的好处是系统上不需要运行任何后台服务。如果你习惯敲 `podman` 而不是 `docker`（或者在 shell 配置里加上 `alias docker=podman`），那么绝大多数工作流都照常可用，只是所有容器都在你自己的用户下运行，没有可行的提权路径。而且你不会在跑守护进程（除非你需要，见下文）。

## Podman 的小坑

Podman 有什么可嫌弃的呢？看起来挺完美，它解决了 Docker 自早期以来就存在的安全问题。

嗯，注意我上面特意说的是“绝大多数”工作流在 Podman 和 Docker 下表现一样。事实是，并非所有工作流都能透明地切换。下面就回顾一下我在转换过程中遇到的一些问题。

Docker 拉取镜像时默认使用自己的 Docker Hub registry，而 Podman 有时不是这样，取决于它的配置方式。看下面这条命令：

```
docker pull postgres
```

这在 Podman 下可能会失败，因为它可能不知道该从哪里拉取镜像。虽然可以把 Docker Hub（或你使用的其他 registry）配置为默认 registry，但我发现用 Podman 时，最好习惯给所有容器镜像写上完整限定的地址：

```
podman pull docker.io/library/postgres
```

由于 Podman 无守护进程的特性，还存在一些明显差异。

没有守护进程，Podman 就无法在重启后自动重新启动容器，所以在需要 24/7 运行的服务器上用 Podman 需要多做一些工作。Podman 在 `podman quadlet` 这组命令里集成了 `systemd`，可以把容器安装为独立的服务。

同样地，既然没有守护进程，应用程序又该如何通过 API 启动容器或与之交互呢？这其实是使用 Docker 时很流行的一种方式。

为此，Podman 提供了一个可选的 API 服务，可以通过 `podman system service` 命令启动。该命令接受你要使用的 socket 地址，以及一个可选的服务器活跃时长。一旦启动，该服务只面向启动它的用户运行，暴露的 API 与 Docker 的 API 兼容。对于服务器场景，还有 `systemd` 集成，可以让这个用户级服务始终在后台运行。

## 结论

我希望你现在对 rootless 容器如何让你的系统更安全有了更清晰的认识。或者，这也许帮你决定 rootless 容器并不适合你，Docker 提权的风险是你能够接受的——这不是我会推荐的，但如果你明白这些风险是什么，我想那也无可厚非。

至于我自己，现在主要用 Podman。我也经常用 [Podman Compose](https://github.com/containers/podman-compose)，它是 Docker Compose 的克隆。虽然偶尔会启动 Podman API，但大多数时候我不需要它，所以一切都通过 `podman` 命令完成，不运行 API 服务。我有时也用 Docker，但只在需要在一个一次性、隔离的 VM 里做快速测试时才用，那种场合安全性不是大问题。
