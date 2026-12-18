# 在 Oxide 上运行 Kubernetes：客户需求如何塑造了我们的集成

2024 年底，客户和潜在客户都很想在 Oxide 上运行 Kubernetes，但我们还没有受支持的集成来帮他们做到这一点。

Kubernetes 与 Oxide 天生契合。Kubernetes 通过标准的扩展点定义它期望的基础设施行为，而 Oxide 通过 API 暴露实现这些行为所需的原语。集成的基础已经在了。缺的是软件，以及弄清楚客户真正需要哪些集成。

这就是我作为 Oxide 第一位解决方案软件工程师加入时的处境，[1]我的重心是构建软件来解决客户的问题。我的第一个任务是让在 Oxide 上部署和运维 Kubernetes 变得更容易。

第一周，我拿到两份材料作为起点：

1.  一份客户提交的 [pull request](https://github.com/oxidecomputer/rancher-machine-driver-oxide/pull/1)，为 Rancher 写节点驱动

2.  一份 [RFD 493 Initial Kubernetes Integrations](https://rfd.shared.oxide.computer/rfd/0493) 的早期草稿

从这两份材料开始，事情长成了一个由反馈循环塑造的团队工程。我们没有抽象地设计集成，而是跟随客户从开通集群走向运行工作负载时遇到的问题。

这篇帖子按照 Kubernetes 的生命周期来讲这些问题，而非严格按时间顺序。不同的开通流程把我们带向 Rancher、Omni 和 Cluster API。运行集群需要基础设施对账，暴露应用揭示了网络方面的缺口，有状态工作负载则暴露了存储约束。每个阶段，客户的工作流都会暴露出下一个缺口，既塑造了我们构建的集成，也塑造了仍在前方的平台工作。


我们先解决的第一个缺口是开通。直接目标是为那位提交 Rancher 节点驱动 pull request 的客户解除阻塞。走通他们的用例，也能让我们获得在 Oxide 上创建 Kubernetes 集群的第一手经验，并帮助我们发现接下来要解决的问题。

没有单一的开通方式能适配所有客户的工作流，所以我们最终发布了三种集成。


在维护这份客户提交的集成之前，我们需要理解它支持的工作流。我从没用过 Rancher，也没接触过节点驱动，所以审查这份贡献意味着两样都得学。

Rancher 节点驱动是一个可执行插件，教 Rancher 如何在某个基础设施平台上创建和管理虚拟机。[Oxide 的 Rancher 节点驱动](https://github.com/oxidecomputer/rancher-machine-driver-oxide)把这些操作翻译成 Oxide API 请求。一旦装进 Rancher，客户就能把 Oxide 实例开通为 Rancher 管理的 Kubernetes 集群里的节点。

测试确认客户的实现是能用的。我合并了 pull request，补上 CI/CD 和文档改进，并发布了初始版本。Oxide 正式有了第一个 Kubernetes 集成——而且已经有客户在生产环境里成功使用它了！

如果你是用 Rancher 的团队，想在 Oxide 上跑 Kubernetes，请看我们的 [Rancher 指南](https://docs.oxide.computer/guides/integrations/rancher) 起步。


客户表示有兴趣用 Sidero Labs 的 Omni 来开通运行 Talos Linux 的 Kubernetes 集群。Omni 通过基础设施提供者连接基础设施平台，这些程序负责创建 Talos Linux 实例并把它们注册到 Omni。

距离 2025 年 KubeCon 北美站还有几个月，我们看到一个机会：与 Sidero Labs 合作构建并展示一个面向 Omni 的 Oxide 基础设施提供者。在我们的 Oxide+Sidero 活动之前，我们只有七周时间完成它。[2]针对第二个开通平台开发，也能在不同的客户工作流上检验 Oxide 的 API。

这项工作暴露了 Omni 和 Talos Linux 上的几个问题。我把这些问题带到 Sidero Labs 的 [siderolabs/omni#1633](https://github.com/siderolabs/omni/discussions/1633)，他们的团队非常愿意与我们合作——这很好地提醒了 [RFD 68 Partnership as Shared Values](https://rfd.shared.oxide.computer/rfd/0068)。

最难忘的问题是 [siderolabs/talos#11948](https://github.com/siderolabs/talos/issues/11948)。Oxide 对 cloud-init user-data 使用 FAT12 文件系统，而不是 ISO 9660，但 Talos 的文件系统探测只尝试从 NoCloud 配置盘读取 ISO 9660 超级块。读取失败时，探测就停止了，而不是尝试 VFAT 或 MS-DOS 等其他格式。结果，Talos 从未读到包含加入 Omni 所需配置的 Oxide user-data。修复赶不上 KubeCon 发布，于是我们有了一个相当好笑的变通办法。

> 目前的变通办法是往 user-data 里填充注释，把它的体积撑到足够大，以至于会使用 ISO 9660 超级块。

KubeCon 来了，我们举办了一场 [Oxide+Sidero](https://www.eventbrite.com/e/oxidesidero-at-kubecon-north-america-2025-tickets-1538869282449) 活动，展示 [Omni 的 Oxide 基础设施提供者](https://github.com/oxidecomputer/omni-infra-provider-oxide)。客户现在可以用这个基础设施提供者，把运行 Talos Linux 的 Oxide 实例开通为 Omni 管理的 Kubernetes 集群里的节点。

如果你用 Omni 或 Talos Linux，想在 Oxide 上跑 Kubernetes，请看我们的 [Omni 指南](https://docs.oxide.computer/guides/integrations/omni) 起步。


我们最初写 [RFD 493 Initial Kubernetes Integrations](https://rfd.shared.oxide.computer/rfd/0493) 时就知道，我们想为 Kubernetes Cluster API（CAPI）构建一个基础设施提供者。Cluster API 提供了前两个集成没有的东西——一套上游的、提供者可扩展的 API，用来管理集群，而无需依赖 Rancher 或 Omni 这样的第三方平台。

CAPI 让运维者可以通过 Kubernetes 自定义资源，以声明式的方式创建、扩缩、升级和删除 Kubernetes 集群。基础设施提供者负责平台相关的工作，比如创建和删除虚拟机。构建一个提供者是相当大的投入。当时客户需求和工程产能还不值得这笔投入，所以项目被推后了。

后来两者都变了。客户开始要求 CAPI 提供者，解决方案软件工程团队也壮大了。我的队友 Josh 和 Brandon 接手了这项工作，并发布了 [Cluster API Provider Oxide（CAPOx）](https://github.com/oxidecomputer/cluster-api-provider-oxide)，给客户一条 Kubernetes 原生方式来在 Oxide 上开通集群。

Cluster API 工作流也会用上我们的其他集成，让我们能自噬[3]端到端的集群流程。[Kubernetes Image Builder](https://github.com/kubernetes-sigs/image-builder) 用我们的 [Packer 插件](https://github.com/oxidecomputer/packer-plugin-oxide) 制作可用于 CAPI 的 Oxide VM 镜像，CAPOx 在开通实例时使用这些镜像。用 CAPOx 开通的集群还会使用单独安装的 [Oxide 云控制器管理器（CCM）](https://github.com/oxidecomputer/oxide-cloud-controller-manager)，在运行时把 Kubernetes 与 Oxide 集成起来。

如果你想用 Cluster API 在 Oxide 上开通 Kubernetes 集群，请看我们的 [Cluster API 指南](https://docs.oxide.computer/guides/integrations/cluster-api) 起步。


开通类集成会创建和管理 Oxide 实例，但它们不会把这些实例与 Kubernetes 的 `Node` 对象对账。没有这种对账，集群就无法可靠判断一个不可达的 Kubernetes 节点是暂时不可用，还是它背后的 Oxide 实例已被删除。

我们需要一个运行在每个集群里、与 Oxide API 通信、持续把 Oxide 基础设施与 Kubernetes 状态对账的组件。Kubernetes 为此提供了标准扩展点：[云控制器管理器（CCM）](https://kubernetes.io/docs/concepts/architecture/cloud-controller/)。CCM 让特定于基础设施的控制器可以把 Kubernetes 资源与基础设施提供者的 API 集成，而无需向 Kubernetes 本身加入提供者相关代码。

我们构建了 [Oxide 云控制器管理器](https://github.com/oxidecomputer/oxide-cloud-controller-manager) 来连接 Kubernetes 与 Oxide。它的节点控制器让 Kubernetes 的 `Node` 对象与背后的 Oxide 实例保持同步，记录实例 ID、网络地址等细节，并报告每个实例是在运行、已关机，还是已不存在。Kubernetes 用这些信息初始化节点，并在背后实例被删除时安全地把节点移除。

CCM 不创建实例，也不开通集群。那仍然是 、 和  这些开通类集成的工作。相反，它提供的是一个跨这些开通工作流共享的运行时集成。

重要的是，构建 CCM 给了我们在每个集群里一个持久的扩展点。随着 Oxide 演进，我们可以在 CCM 里加入新的理解基础设施的控制器，而不必去更新每一个开通集成。

运行时扩展点就位后，我们可以处理 Kubernetes 体验的另一层：暴露应用。CCM 的架构还定义了一个服务于 Kubernetes `LoadBalancer` 服务的 service 控制器，给了我们解决下一个客户问题的位置。


客户期望云集成 Kubernetes 具备的能力之一，是支持类型为 `LoadBalancer` 的 `Service` 对象。当用户创建一个时，Kubernetes 会请云提供者的 service 控制器开通必要的基础设施，并把地址发布到 `Service` 的状态里。只有一个问题：Oxide 当时还没有原生的负载均衡器。

不过 Oxide *确实*有浮动 IP。浮动 IP 来自机架的外部 IP 池，可以附加到实例上或从实例上卸下，让这些实例可从其 VPC 之外访问。用浮动 IP 提供了一条为 `LoadBalancer` 服务解除阻塞的路。一个浮动 IP 会把流量投递到单个 Kubernetes 节点，Kubernetes `Service` 的数据面可以再把流量分发给合适的 pod。

要让它工作，必须考虑 Oxide 浮动 IP 在实例看来是什么样子。它们在两个重要方面对 guest 是透明的。第一，Oxide 会在把流量发给实例之前，把入站流量的目的地址翻译成实例的内部 IP。第二，实例上没有任何网络接口配置了那个浮动 IP。

由此产生的流量路径是这样：

到使用浮动 IP 的 `LoadBalancer` 服务的流量路径。

```text
┌────────────────────────────────────────────────────────────┐
│ Client                                                     │
│ Request to floating IP: 45.154.216.233:80                  │
└────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌────────────────────────────────────────────────────────────┐
│ Oxide networking                                           │
│ Translates destination to internal IP: 172.30.0.5:80       │
└────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌────────────────────────────────────────────────────────────┐
│ Kubernetes node                                            │
│ Packet arrives at internal IP: 172.30.0.5:80               │
└────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌────────────────────────────────────────────────────────────┐
│ Kubernetes Service dataplane                               │
│ Selects a Service endpoint                                 │
└────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌────────────────────────────────────────────────────────────┐
│ Pod                                                        │
│ Receives traffic on its target port                        │
└────────────────────────────────────────────────────────────┘
```

这种地址翻译带来一个微妙的集成问题。Kubernetes `Service` 数据面需要把节点的内部 IP 当作一个 `Service` 前端来处理，因为那是数据包到达 guest 时实际携带的目的地址。因此 service 控制器在 `status.loadBalancer.ingress` 里发布两个条目：[4]

1.  附加的浮动 IP，模式为 `Proxy`

2.  节点的内部 IP，模式为 `VIP`

状态条目看起来是这样：

```yaml
status:
  loadBalancer:
    ingress:
      - ip: 45.154.216.233
        ipMode: Proxy
      - ip: 172.30.0.5
        ipMode: VIP
```

结果，`kubectl` 的输出看起来有点不寻常：

```console
$ kubectl get service nginx
NAME    TYPE           CLUSTER-IP       EXTERNAL-IP                 PORT(S)        AGE
nginx   LoadBalancer   10.106.122.233   45.154.216.233,172.30.0.5   80:30605/TCP   37h
```

用户会在 `EXTERNAL-IP` 列里同时看到浮动 IP 和节点的内部 IP，尽管只有浮动 IP 可从外部访问。这是一个不完美的抽象，但它让我们能在等待 Oxide 原生负载均衡器的同时支持一种常见的 Kubernetes 工作流。

这个实现目前支持 `externalTrafficPolicy: Cluster`，[5]它允许被选中的节点把流量转发给集群中任意位置的 `Service` 端点。如果那个节点消失了，CCM 会把浮动 IP 移到另一个合格节点，并更新 `Service` 状态里的内部地址。

当 Oxide 推出原生负载均衡服务时，我们可以更新 service 控制器来使用它，而不改变 Kubernetes 接口。客户会继续创建同样的 `LoadBalancer` 服务，只是它们背后的基础设施变了。

要在你的集群上安装 Oxide CCM，请看我们的 [CCM 指南](https://docs.oxide.computer/guides/integrations/cloud-controller-manager) 起步。


集群开通好了、与 Oxide 对账好了、也能从 VPC 之外访问了，下一个要处理的层就是有状态工作负载的存储。Kubernetes 用户通过 `PersistentVolumeClaim` 对象请求持久存储，并期待一个[容器存储接口（CSI）](https://kubernetes.io/docs/concepts/storage/volumes/#csi)驱动来创建、附加和挂载底层卷。Oxide 有磁盘，但 Kubernetes 没有原生方式来管理它们的生命周期。

没有 Oxide CSI 驱动，客户可以部署像 [Longhorn](https://longhorn.io/) 这样的第三方 Kubernetes 存储系统。Longhorn 提供自己的 CSI 驱动，并在附加到 Kubernetes 工作节点的磁盘之间复制数据。但使用 Longhorn 意味着要用 Oxide 分布式磁盘来支撑它的副本，而这些磁盘本来就已在不同的 sled 上存了三份副本。

在一个复制存储系统之上再叠一个，可能带来可观的写放大。当一个三副本的 Longhorn 卷由三向复制的 Oxide 分布式磁盘支撑时，一次应用写入可能放大到多达九次磁盘写入。具体的物理写放大取决于工作负载和配置，但客户想避免这种重复复制。

[Oxide 本地磁盘](https://docs.oxide.computer/release-notes/system/18)的引入提供了移除第二层复制的途径。本地磁盘没有内建复制，且与所在 sled 绑定，这使它们很适合 Longhorn 这类跨 Kubernetes 节点复制数据的系统。我们的 [Rancher 展示](https://github.com/oxidecomputer/showcase/tree/main/integration/rancher)今天就用这种方式。它避免了叠加两个复制存储系统，不过存储生命周期仍由 Longhorn 管理，而不是原生 Oxide 集成。

要做原生集成，我的队友 Luiz 写了 [RFD 595 Oxide CSI Plugin](https://rfd.shared.oxide.computer/rfd/0595)。这套流程在纸上看起来很直接。当用户创建 `PersistentVolumeClaim` 时，CSI 控制器创建一个 Oxide 分布式磁盘。Kubernetes 调度好 pod 之后，控制器把该磁盘附加到选中的 Oxide 实例，CSI 节点插件为 pod 格式化并挂载它。如果 pod 被重新调度到另一个节点，控制器卸下磁盘并重新附加到新节点。

把这个流程做成原型，立刻暴露出一个阻塞点。Oxide 要求实例在附加或卸下磁盘之前必须处于停止状态。但 Kubernetes 期待 CSI 驱动在调度好 pod 之后把存储附加到正在运行的工作节点。停掉工作节点会打断该节点上所有其他工作负载，还可能引发级联的调度与附加操作。

在发布 CSI 插件之前，我们需要在 Oxide 整个栈里加入磁盘热插拔支持，从 hypervisor 一直到 API。起初是一个 Kubernetes 集成，后来变成了横跨 Oxide 软件栈多层的项目。

截至撰写时，磁盘热插拔和 Oxide CSI 插件仍在积极开发中。在此期间，客户可以把 Longhorn 这类软件与 Oxide 本地磁盘配合使用，获得动态开通的持久存储，而不用叠两层复制。等原生 CSI 插件发布，客户就能用熟悉的 Kubernetes 存储 API，直接由 Oxide 分布式磁盘支撑，内建复制与持久性。


结果不是单一的 Kubernetes 集成，而是一个不断生长的生态。Rancher、Omni 和 Cluster API 提供不同的开通路径，而 Oxide CCM 提供共享的运行时集成，用于节点对账和 `LoadBalancer` 服务。客户已经在生产环境使用其中一些集成，我们也在自己的生产工作负载上自噬了其中几个。合在一起，它们构成了一个扎实的继续构建的基础。

我们的下一步是扩大对新发布的 Cluster API 提供者的自噬。用它开通和运维我们更多的集群，会检验这些集成日常如何协同工作。

我们仍有很多要构建和打磨的。近期工作包括完成磁盘热插拔、发布 CSI 插件、加入自动扩缩支持，以及扩展 CCM 的 service 控制器以支持外部子网。长期来看，随着我们推出资源标签、OIDC 支持和原生负载均衡，我们会扩展 Kubernetes 集成以利用它们。

构建这些集成展示了 Kubernetes 与 Oxide 的架构如何互为补充。Kubernetes 为基础设施提供者提供标准扩展点，Oxide 则通过 API 暴露基础设施原语。Oxide 的软硬件协同设计，让我们能在问题所属的层去解决集成阻塞，并把必要的改动贯穿整个栈。

这项工作也让我们能从客户的视角来锻炼我们的 SDK 和 API，把客户的摩擦变成产品改进。这个反馈循环正是我们将继续壮大这个生态的方式。客户的需求塑造了这篇帖子里的每一个集成，它们也会塑造下一个。


想看看 Cluster API 和云控制器管理器集成实际运行，请看下面的视频，我在其中在 Oxide 上部署了一个 Kubernetes 集群。

在 Oxide 上用 Cluster API 部署 Kubernetes

视频（原页内嵌 YouTube）：<https://www.youtube.com/watch?v=lGeEPip-f1E>

## 脚注

1. 现在有一个团队了！看看 _Oxide and Friends_ 的这期节目 [_Solutions Software Engineering with Matthew Sanabria_](https://oxide-and-friends.transistor.fm/episodes/solutions-software-engineering-with-matthew-sanabria)。

2. 我们的 Oxide+Sidero 活动是 2025 年 11 月 12 日。Omni 基础设施提供者的工作从 9 月 24 日开始。

3. 自噬（Dogfooding）是指使用自己的产品或服务。Oxide 办公室里有一台名叫 `dogfood` 的机架，专门用来，嗯，自噬。

4. Kubernetes 用 `ipMode` 表示流量到达节点时携带的目的地址是负载均衡器地址（`VIP`），还是目的地址已被翻译之后（`Proxy`）。

5. 支持 `externalTrafficPolicy: Local` 需要浮动 IP 跟随拥有本地 `Service` 端点的节点，随着 pod 重新调度而移动，会导致更多的附加和卸下操作。
