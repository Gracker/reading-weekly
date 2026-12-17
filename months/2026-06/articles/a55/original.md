# 两次拷贝胜过一次：为高速 TCP 回环设计 bpf_sock_splice_pair()

![图片](articles/a55/images/a55-001.png)

    现代基础设施中，有相当多的网络通信其实是在本机内部进行通信。微服务中的 sidecar 会把每一个请求转发给同一个 pod 里紧挨着它的应用。被调度到同一个节点上的微服务，通过回环互发消息。数据库和它的连接池共享一台主机。这些场景里，两个进程都在同一台机器上，用的却是普通的 TCP，于是每一个字节都要为这套它根本不需要的网络栈买单：skb 的分配、套接字内存记账机制、软中断处理、回环设备，以及完整的 TCP 接收路径。

    我们想用一个新的BPF 函数 bpf\_sock\_splice\_pair() 把这笔开销省掉。用一个 SOCKMAP 程序在 TCP 握手完成时把两个本地互联的 TCP 套接字配成一对，从此它们的数据交换就直接走一条内核内的短路径，不再经过完整的协议栈。连接本身仍是一条真正的 TCP 连接：序列号停留在握手后的取值上，于是 FIN、RST 和 keepalive 照常走原有代码，连接对也通过一次普通的 close 拆除。应用无需任何改动，既不引入新的地址族，也不需要预加载库，更不必改动源码。

    这个工作真正有意思的地方不在 kfunc 本身，而在一条与直觉相悖的设计教训。我们的第一版实现只用一次拷贝，这是在不修改 API 前提下物理上能做到的最少拷贝。第二版实现却特意多加了一次拷贝，而它在那些真正要紧的负载上反而快得多。这篇文章就来讲讲为什么。

**01**

第一版：单次拷贝的设计

    第一版 bpf\_tcp\_splice\_pair()设计围绕一个简单而诱人的想法构建：既然两端都在同一台机器上，何必再缓冲任何东西？干脆把字节从发送方的缓冲区直接搬进接收方的缓冲区，只一次拷贝，中间什么都不放。

具体来说，进入 recvmsg() 的接收方会 pin 住自己的用户页，并把由此得到的 iovec 发布到配对的套接字上。进入 sendmsg() 的发送方则去查找这个已发布的 iovec，若存在，就把负载直接拷进接收方的页里。一次内存拷贝，从一个进程的地址空间直接进入另一个，快路径上没有 skb，没有套接字队列，也没有 verdict 程序。

    为防止死锁，发送方会短暂地等待接收方发布缓冲区（上限 1 毫秒）。若等待超时，这些数据就回到正常的 TCP 发送路径。正是这条回退路径让握手式流量得以存活：当两端都在对方读之前先写时（比如 SSH 的 banner 交换或 TLS 的 hello），超时会打破僵持，由 TCP 把这些数据发送出去。

    从纸面上看，这是最优的设计，它把拷贝次数压到了理论上的极限。那我们为什么又把它抛弃了？

**02**

为什么真正的零拷贝行不通

    在解释单次拷贝错在哪之前，需要先把“为什么我们不能干脆做到零拷贝”说清楚。

    真正的零拷贝意味着：接收方直接从发送方写入的那块物理内存上读。可在标准套接字 API 限制下这是做不到的，因为两个进程处在各自独立的地址空间，而标准套接字 API 约定本身就强制了一次内存跨越。send() 交给内核的是一个指向发送方内存的指针，recv() 交给内核的是一个指向接收方内存的指针。内核的工作就是把数据从前一块区域搬到后一块。它们是不同页表里的不同页，总得有人把数据搬过这道边界。

    要绕开这次拷贝，只有三条路，而每一条都会改变这套 API 约定：

●共享内存：如果两个进程 mmap() 同一块区域并商定好布局，确实不需要拷贝。可这样一来，应用压根就没在用 send() 和 recv()，而是在用一套你得自己设计、自己接进去的共享内存协议。那是另一种编程模型，而不是对 TCP 的透明加速。

●页重映射：内核可以把发送方的页解除映射，再映射给接收方。这避开了字节拷贝，却换来了页表操作和跨 CPU 的 TLB shootdown；对中小消息而言，这笔开销比它省下的拷贝还大。何况套接字 API 也没留下任何钩子，让 send() 能把一个页的所有权交给 recv()：接收方要的是装进它早已拥有的缓冲区里的字节。

●基于管道的splice：vmsplice() 和 splice() 能按引用搬运页，但应用同样得围绕管道重构代码，那就不再是一个普通的 TCP 套接字了。

    Linux 确实为 TCP 提供了货真价实的零拷贝设施，这值得提出来，因为它们恰恰印证了这条规律，而非推翻它。在发送侧，MSG\_ZEROCOPY（配合 SO\_ZEROCOPY 开启）会 pin 住用户页并直接由它发送，但应用必须主动选用，还要从套接字的错误队列里收取异步的完成通知，才知道缓冲区何时可以重用，而且它只省掉了发送侧的那一次拷贝。在接收侧，TCP\_ZEROCOPY\_RECEIVE 通过 mmap() 把收到的页映射进用户态，但它要求负载页对齐、按页大小成块，并且应用得改写成从一段映射（而非缓冲区）里取字节。两者都真实存在，也都有用，而它们说的是同一件事：TCP 上的零拷贝只以一种显式的 API 扩展形式存在，需要应用代码主动适配，并且附带约束。它们都给不了一对未经改动的 send() 和 recv() 调用者以透明的零拷贝，而那正是我们关心的场景。

    结论很明确：对一个使用 send() 和 recv() 的未经改动的应用而言，跨地址空间边界至少要做一次拷贝。第一版恰好踩在这条下限上，一次拷贝已是极限。

    而这恰恰就是陷阱。我们优化错了方向。

**03**

为什么单次拷贝是错误的取舍

    单次拷贝的设计里埋着一个隐含的前提：发送方是直接拷进接收方的缓冲区的，这意味着发送方放手的那一刻，接收方的缓冲区必须已经存在，而且两端必须同时在场。在接收方停在 recvmsg() 里并发布好它的页之前，发送方寸步难行。

    这是一次同步会合，而会合会摧毁批处理。

    设想一下流式负载。发送方想尽可能快地把一连串消息发出去。可有了会合，它连一条消息都没法领先于接收方。每条消息都成了一次亦步亦趋的握手：发送方写一次，然后必须等接收方消费完、重新发布缓冲区，才能再写下一次。只要接收方在忙别的事，无论是解析上一条消息、计算回应，还是赶上一次调度时钟节拍，发送方就会停滞，或超时退回 TCP。这条快路径的吞吐，受制于会合延迟和两端中较慢的那一方，而不是 CPU 拷贝内存的速度。

    真实负载中，两端从不会处在完美的相位上。它们是突发而异步的。发送方常常一口气产出一批小消息，而接收方还在处理上一条。单次拷贝的设计无处安放这些未接受的数据，因而吸收不了这点相位差。正当有吞吐可用的时候，它却把吞吐白白丢在了桌上。

    这正是排队论讲了几十年的吞吐之道，只不过用到了一条内核快路径上：**要让生产者跑在消费者前头，你得在两者之间有个地方把工作暂存起来，而那个地方就是一块缓冲区。** 有了缓冲区，就意味着数据由生产者写进去（第一次拷贝），再由消费者读出来（第二次拷贝）。第二次拷贝不是浪费，而是把两端解耦所付的代价，而正是解耦让批处理成为可能。

    批处理反过来才让这条快路径有了意义。当一串小的发送在缓冲区里攒起来，接收方就能在一次唤醒时把它们排空一大批，而不必每条消息唤醒一次。调度和信号通知的单条开销，被摊薄到了整批之上。一笔你压根不让它累积的开销，是没法摊薄的。

    于是设计的问题被反转了：目标从来都不是“把拷贝次数降到最少”，而是“把同机 TCP 的吞吐拉到最高”。这是两个不同的目标，而单次拷贝的设计为了前者牺牲了后者。

**04**

第二版：一块小小的环形缓冲区

    第二版 bpf\_sock\_splice\_pair() 围绕一个按方向划分的环形缓冲区构建。配对形成时，内核为每个方向各分配一个环形缓冲区，共两个，每个是 16 KiB。sendmsg() 把用户数据拷进环形缓冲区的头部（head），recvmsg() 从环形缓冲区的尾部（tail）把它拷出来。两次拷贝，中间夹着一条队列。

```sql
第一版（单次拷贝，需会合）：

    发送方 sendmsg() ----------- 拷贝 ----------> 接收方钉住的页
                         （两端必须在同一刻同时在场）

  第二版（两次拷贝，已解耦）：

    发送方 sendmsg() --拷贝--> [ 环 ] --拷贝--> 接收方 recvmsg()
                                ^ 跨多次调用持续累积，
                                  发送方得以跑在接收方前头
```

    这个环形缓冲区是单生产者、单消费者结构，每侧各有一个套接字，所以头尾游标用 release/acquire 语义的存储来更新，数据路径上不需要锁。每一侧都私有地缓存着对方的游标，只有当自己的缓存表明环已满或已空时，才去读那个真正跨 CPU 的游标，这是标准的游标缓存技巧，能让热路径远离共享的缓存行。整个实现是在 include/linux/circ\_buf.h 之上约一百行代码，而 circ\_buf.h 正是内核标准的环形缓冲原语，TTY 和声卡驱动用的也是它。

    设计的正确性往往隐藏在边界里。出现以下情况时发送方让位给 tcp\_sendmsg()：对端的接收队列里已经有经 TCP 投递的字节（以此对齐流的次序，不让它越过更早的回退），或者环形缓冲区已满（让 TCP 自身经由发送窗口的反压去吸收溢出）。当 TCP 接收队列里有数据而环形缓冲区为空时，接收方让位给 tcp\_recvmsg()。端到端的不变式是：TCP 队列里的字节，永远比与它们一同被排空的任何环形缓冲区内字节更“旧”，因为发送方只在对端接收队列为空时才往环里写。环形缓冲区本身在发送方拷贝期间由一个按“对”划分的 percpu\_ref 保活，从而把单条消息的开销挡在跨 CPU 的引用计数之外。

    因为这个环形缓冲区是一条真正会跨调用累积的队列，一阵突发的小发送如今能够合并。发送方把缓冲区填上就返回，接收方则一趟尽可能多地排空。两端不必再为每条消息在中点会合。这正是那第二次拷贝的全部意义所在。

**05**

环形缓冲区带来的回报：忙轮询

    解耦换来了批量处理，也换来了单次拷贝的设计永远给不了的东西：接收方可以忙轮询（busy polling）。

    对延迟敏感的请求+响应式流量，开销主要花在每个来回都要休眠、再被唤醒上。内核惯常的答案是 SO\_BUSY\_POLL，它会自旋在一个 NAPI 实例上，而不是把进程挂起。可回环场景里并没有 NAPI 实例可供轮询。回环以及默认的 veth 路径都经由每 CPU 的 backlog 投递，而 backlog 不暴露任何可轮询的 napi\_id，所以通用的忙轮询在这里是个空操作。这恰恰就是同机 TCP 一直难以做到低延迟的原因。

    环形缓冲区改变了局面。数据就坐在一个接收方本就拥有的内核内结构里，于是接收方可以直接自旋在环形缓冲区上。我们加了一个可选的、有上限的忙轮询，复用套接字的 SO\_BUSY\_POLL 接口：在挂起之前，接收方先在环上忙等所配置的那些微秒。它默认关闭，而一个配套补丁让 BPF 程序能用 bpf\_setsockopt() 逐条流地设置这个预算，既不需要 sysctl，也不需要改动应用。让接收方保持忙碌，就能让一个同步发送方的写入落下并被取走，而不必每条消息都唤醒一次。这正是把延迟敏感场景大获全胜的杠杆，而它之所以够得着，正因为数据是放在一块缓冲区里，而不是放在一个转瞬即逝、已发布的 iovec 里。

**06**

实测数据

    所有测量都用 netperf，发送方与接收方钉在相邻的 CPU 上，每轮十秒，三轮取平均，分别在裸机回环（127.0.0.1）和容器环境（两个网络命名空间经由一对 veth 和一座 Linux 网桥相连）下进行。我们用 1 KB 请求与响应下的 TCP\_RR，这是一个有代表性的 RPC 大小，把未经改动的 TCP 基线与 splice 路径作对比：

<table style="border-collapse: collapse;box-sizing: border-box;margin-bottom: 10px;"><tbody><tr style="box-sizing: border-box;"><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(236, 237, 245);border-style: solid;background-color: rgb(0, 117, 210);padding: 10px;box-sizing: border-box;" class="js_darkmode__31"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">TCP_RR，1 KB</span></p></section></td><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(236, 237, 245);border-style: solid;background-color: rgb(0, 117, 210);padding: 10px;box-sizing: border-box;" class="js_darkmode__32"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">TCP 基线</span></p></section></td><td data-colwidth="24.1600%" width="24.1600%" style="border-width: 1px;border-color: rgb(236, 237, 245);border-style: solid;background-color: rgb(0, 117, 210);padding: 10px;box-sizing: border-box;" class="js_darkmode__33"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">splice，无忙轮询</span></p></section></td><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(236, 237, 245);border-style: solid;background-color: rgb(0, 117, 210);padding: 10px;box-sizing: border-box;" class="js_darkmode__34"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">splice，50 us 忙轮询</span></p></section></td></tr><tr style="box-sizing: border-box;"><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__35"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">回环</span></p></section></td><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__36"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">105.8k tps</span></p></section></td><td data-colwidth="24.1600%" width="24.1600%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__37"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">235.1k tps（2.2x）</span></p></section></td><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__38"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">713.0k tps（6.7x） &nbsp; &nbsp;</span></p></section></td></tr><tr style="box-sizing: border-box;"><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__39"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">容器</span></p></section></td><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__40"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">99.9k tps</span></p></section></td><td data-colwidth="24.1600%" width="24.1600%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__41"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">233.9k tps（2.3x）</span></p></section></td><td data-colwidth="25.0000%" width="25.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__42"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">704.9k tps（7.0x）</span></p></section></td></tr></tbody></table>

    不开忙轮询，环形缓冲区就已经把 TPS 翻了一倍有余，因为它砍掉了每个来回里内核 TCP 接收路径的开销。加上 50 微秒的忙轮询预算，回环上的提升达到 6.7 倍，容器里达到 7.0 倍。消息越小，这一优势越大（1 字节的请求-响应在忙轮询下能到大约 10 倍），越往 64 KB 走则越收窄，因为那时两条路径都被纯粹的内存拷贝带宽所限。

    大块流式传输（TCP\_STREAM）讲的是一个互补的故事。在裸机上的 TCP 回环它大致打平，因为内核的回环 TSO 已经把每包开销摊薄到每条消息约 20 纳秒，低于环那两次拷贝的瓶颈。但在容器到容器之间，每个包都要付 veth 和网桥的开销，流式传输便大获全胜：4 KB 消息场景可达 6 倍，因为主宰容器路径的那笔每 skb 开销是环形缓冲区所绕开的。

    值得一提的是，第一版公布的数据里那些极大的 TCP\_STREAM 倍数，是在单 CPU 虚拟机上测得的，那里的主要瓶颈是 VMEXIT，无法与这里的裸机结果直接相比。但这结论自身站得住：第一版的 TCP\_RR 提升很有限，大约 1.8 倍，恰恰是因为会合让发送方无法流水线化。第二版的环形缓冲区移走了这道天花板，而忙轮询预算把它一举顶穿。

**07**

另一个故事：AF\_SMC

    我们并非第一个注意到同机套接字可以用共享内存通信的。Linux 早已有 AF\_SMC（Shared Memory Communications），其 SMC-D 变体如今也支持回环设备。在同一台机器上测一下它也很有意义，因为这既印证了我们的核心论点，也显出我们的设计在哪儿更精简。

    SMC-D 回环是一条共享内存的数据路径，而且很说明问题的是，它也是围绕一块缓冲区构建的：每条连接都有一块远端内存缓冲区，实质上就是一个环。SMC 得出了和我们一样的结论：要对回环流量做批处理就得有缓冲。这正是本文的论点，只不过由一个成熟的子系统独立地得到了。

    差别在细节里：SMC-D 把数据搬运了三次（从发送方的用户缓冲区到它本地的发送缓冲区，从发送缓冲区到对端的共享缓冲区，再从对端的共享缓冲区到接收方的用户缓冲区），而我们的环只搬两次。SMC 还根本没有忙轮询这条路：它的接收方总是在等 ISM 设备发来的设备中断，因此没法像在环上自旋那样把请求-响应延迟压下去。而且 SMC 要求应用或管理员主动选用（一个 AF\_SMC 套接字，或一层 smc\_run 预加载，外加在非大型机硬件上配置一个用户 EID），而我们这条路跑在普通的 TCP 套接字上，由一个 BPF 程序透明地把它们配对。

    在回环上以 1 KB 请求-响应测量，性能对比很清晰：

<table style="border-collapse: collapse;box-sizing: border-box;margin-bottom: 10px;"><tbody><tr style="box-sizing: border-box;"><td data-colwidth="70.0000%" width="70.0000%" style="border-width: 1px;border-color: rgb(236, 237, 245);border-style: solid;background-color: rgb(0, 117, 210);padding: 10px;box-sizing: border-box;" class="js_darkmode__47"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">TCP_RR，1 KB，回环</span></p></section></td><td data-colwidth="29.1600%" width="29.1600%" style="border-width: 1px;border-color: rgb(236, 237, 245);border-style: solid;background-color: rgb(0, 117, 210);padding: 10px;box-sizing: border-box;" class="js_darkmode__48"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">吞吐</span></p></section></td></tr><tr style="box-sizing: border-box;"><td data-colwidth="70.0000%" width="70.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__49"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">TCP 基线</span></p></section></td><td data-colwidth="29.1600%" width="29.1600%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__50"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">~106k tps</span></p></section></td></tr><tr style="box-sizing: border-box;"><td data-colwidth="70.0000%" width="70.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__51"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">AF_SMC（SMC-D 回环）</span></p></section></td><td data-colwidth="29.1600%" width="29.1600%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__52"><section style="color: rgb(255, 255, 255);text-align: center;box-sizing: border-box;"><p style="margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">~169k tps &nbsp; &nbsp;</span></p></section></td></tr><tr style="box-sizing: border-box;"><td data-colwidth="70.0000%" width="70.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;vertical-align: middle;box-sizing: border-box;" class="js_darkmode__53"><section style="color: rgb(255, 255, 255);box-sizing: border-box;"><p style="white-space: normal;margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">bpf_sock_splice_pair()，无忙轮询</span></p></section></td><td data-colwidth="29.1600%" width="29.1600%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__54"><section style="color: rgb(255, 255, 255);box-sizing: border-box;"><p style="white-space: normal;margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">~235k tps</span></p></section></td></tr><tr style="box-sizing: border-box;"><td data-colwidth="70.0000%" width="70.0000%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;vertical-align: middle;box-sizing: border-box;" class="js_darkmode__55"><section style="color: rgb(255, 255, 255);box-sizing: border-box;"><p style="white-space: normal;margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">bpf_sock_splice_pair()，忙轮询</span></p></section></td><td data-colwidth="29.1600%" width="29.1600%" style="border-width: 1px;border-color: rgb(255, 255, 255);border-style: solid;background-color: rgb(187, 203, 229);padding: 10px;box-sizing: border-box;" class="js_darkmode__56"><section style="color: rgb(255, 255, 255);box-sizing: border-box;"><p style="white-space: normal;margin: 0px;padding: 0px;box-sizing: border-box;"><span leaf="">~713k tps</span></p></section></td></tr></tbody></table>

    不出所料，共享内存胜过普通 TCP。即便还没开忙轮询，我们这的两次拷贝的环形缓冲区也已经把 SMC-D 三次拷贝的缓冲区超出了约 1.4 倍；再加上 SMC 并无对应的忙轮询，这一领先扩大到了大约 4 倍。两点结构性优势，少一次拷贝、外加一个可轮询的内核缓冲区，恰恰印证了我们的理论。

**08**

学到的教训

    这个故事的极简版本是：我们先有了拷贝次数最少的设计，证明它是理论下限，然后又把它替换掉，因为“把拷贝降到最少”本就是个错误的目标。正确的目标是在突发、异步、同机的流量上拿到吞吐，而这个目标靠的是一块缓冲区，哪怕缓冲区要多付一次拷贝。缓冲区把生产者与消费者解耦，解耦让批量处理成为可能，批量处理摊薄了每条消息的开销，而对一个内核内环的所有权，又解锁了那个最终撬开回环延迟的忙轮询。单次拷贝的设计，这些一样都给不了。

    这里有一条值得记住的教训：最显眼的优化，也就是砍掉那个最扎眼开销的优化，有时只是一个把你挡在更好全局解之外的局部最优。在 Linux 内核中，拷贝是一笔看得见、数得清的开销，所以开发者很容易想把它压到零。而解耦与批量处理带来的，是弥散的、结构性的好处，它们不会出现在性能剖析的某一行上。真正的功夫正在于看出后者值得拿前者去换。

 bpf\_sock\_splice\_pair()已作为RFC补丁集（链接：https://lore.kernel.org/all/20260612011452.134466-1-xiyou.wangcong@gmail.com/）发到 BPF 与 netdev 邮件列表。欢迎大家的反馈与实测。

作者：王聪

图文排版：谭超棋