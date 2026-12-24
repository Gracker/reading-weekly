# Radxa Q8B 的性能和扩展能力是 Pi 5 的两倍

2026 年 10 月 9 日

![Radxa Dragon Q8B（左）与树莓派 5](images/radxa-dragon-q8b-with-raspberry-pi-5.jpg)

换作以前，看到上图左边的 [Radxa Dragon Q8B](https://radxa.com/products/dragon/q8b/)，我肯定会想：「一块 8 GB 内存的单板机，要我花 209 美元？没门。」可现在是 2026 年，眼看 8 GB 的树莓派 5 也快卖到这个价，我就想试一试。

单看规格，Q8B 几乎样样都赢 Pi 5。这很大程度上得归功于骁龙 8cx Gen 3，也就是[我在微软 Windows Dev Kit 2023 上测过的那颗芯片](https://www.jeffgeerling.com/blog/2022/testing-microsofts-windows-dev-kit-2023/)。

![搭载高通骁龙 8cx Gen 3 的 Radxa Dragon Q8B](images/radxa-dragon-q8b-top-qualcomm-snapdragon-8cx.jpeg)

CPU 核心数翻倍，GPU 快得多，内置 NPU，制程更新、能效更好，能用的 PCI Express 通道多得多，板载好几个 M.2 插槽，还有双 2.5G 网口……

我还能往下列。没错，板子也稍大一点。不过到了 200 美元这个价位，已经可以买迷你电脑了。跟用英特尔或 AMD 芯片的机器比，高通卖的就是更高的能效。

Windows Dev Kit 官方只支持 Windows，这块板子照理说还能跑任意 arm64 Linux 发行版，包括 Radxa 自家的系统。高通和 Radxa 这对奇妙组合，没准能给单板机带来一段有意思的新日子。这个市场不再主要是博通、瑞芯微和全志的天下了。高通也许终于要打进爱好者圈子，尽管一路上还有些磕绊。

> 这篇博客浓缩了上方视频里的内容。有些实际用起来的感受，在 YouTube 上更容易说清楚，我就没写进来。下文还有些关于性能和易用性的笔记，拿它跟树莓派 5 比一比。

## 起步：选操作系统

第一道坎就是选系统。跟 Radxa 其他板子一样，[系统安装指南](https://docs.radxa.com/en/dragon/q8b/getting-started/install-system)没给你一个下载地址就完事，读起来倒像一本自己选剧情走向的冒险书。你得选存储介质（有些装法不同），决定用 Wiki 里的链接还是 GitHub 发布页上的，再从 Debian 和两种官方提供的 Ubuntu 衍生系统里挑一个。

这还没算上我试着从 USB 安装通用 arm64 系统的经历。我把过程详细写在了 [Dragon Q8B 跑分记录](https://github.com/geerlingguy/sbc-reviews/issues/108)里。先说结果：到现在我还没能用通用 arm64 ISO 启动机器，把系统装到 NVMe 上。后续可以看 [Radxa 社区这个帖子](https://forum.radxa.com/t/usb-issues-in-bios-on-q8b/31582)。

说这些并不是想揪着 Radxa 不放。跟某些别的单板机厂商比，他们确实好多了。不过有句话我年年都说：真有项目要交差时，我一直用树莓派，一个原因就是上手容易，哪怕它硬件弱些、选择少些。我不用先泡论坛，才能搞清楚怎么开机最合适。

## 用起来怎么样

总体上，至少跑 Radxa OS 时，这块板子用起来像一台 N150 迷你电脑，没准还快一点。默认浏览器是 Firefox，放 YouTube 的 4K 视频没问题，界面响应也很快。跟 Pi 5 同一代的单板机可不都做得到。

板上有两个 2.5 Gbps 以太网口，正面一个 M.2 2230 插槽用来装无线网卡，背面两个 M.2 2280 插槽可以接 NVMe 或做其他扩展。还有跟树莓派 5 类似的 PCIe 软排线接口、完整的 GPIO，甚至背面另有一个 Wiki 上似乎没提的 PCIe 扁平接口。

![Radxa Dragon Q8B 背面的 PCIe 和其他接口](images/radxa-dragon-q8b-bottom-pcie.jpeg)

这块板子的 I/O 我还没怎么测。不过，如果高通没碰上其他 arm64 平台那些古怪的 PCIe 兼容问题，拿它能干的事可就多了。

为了跑分时所有软件都是最新版，我正打算运行 `apt upgrade`，幸亏我接着读了[入门指南](https://docs.radxa.com/en/dragon/q8b/system-config/system-update)。

![Radxa Dragon Q8B 的 Rsetup 升级提示](images/system-update-tooltip-radxa.png)

图译：系统更新：我们用 Rsetup 工具更新系统，这样更安全。用 `sudo apt update && sudo apt upgrade` 升级可能导致更新不完整或系统异常。使用详情请参阅「Rsetup 工具」。

看起来，这儿不该用 apt 升级，得用 Radxa 的 Rsetup。这点我要给 Radxa 扣分：既然维护自己的发行版，起码得保证系统更新这样的事能用标准工具完成，这里就是 `apt upgrade`。

万一这条命令不管用，还把人家装好的系统搞坏了……这种事就不该发生。配置硬件时 Rsetup 很有用，可都 2026 年了，做这种常规操作还得用定制工具，我实在受不了。至少在 Radxa OS 上是这样。

## 性能

除了网络下载速度有时有点古怪，比如下 Geekbench 或某些视频文件时，倒也不是每次都这样，这块板子的表现相当好，尤其是跟 Pi 5 同档的单板机比。

![Geekbench 6 单核成绩](images/geekbench-6-single-core.png)

图译：以下各图依次列出 Radxa Dragon Q8B、Radxa Dragon Q6A 和树莓派 5 B 型的成绩。单核得分：1,405、1,176、904。

先看 Geekbench。它算不上多好的基准测试，不过用来比相对快慢还行。Q8B 的速度还不到 Pi 5 的两倍，提升已经很大了。稍便宜些的 Radxa Q6A 同样有八个核心，表现也不错。不过到了多核测试，Q8B 真把这两块板子远远甩开了。

![Geekbench 6 多核成绩](images/geekbench-6-multi-core.png)

图译：多核得分：6,302、3,103、2,164。

速度是树莓派的两倍还多。虽然还比不上苹果 M1，但这么小一块单板机能有这性能，真了不起。

![HPL 浮点运算性能](images/hpl.png)

图译：HPL：123.05、48.408、37.888 GFLOPS。

HPL 对 CPU 和内存都是重负荷，这项测试也比 Pi 5 快了一大截。

![HPL 能效](images/hpl-efficiency.png)

图译：每瓦性能：3.73、4.79、2.75 GFLOPS/W。

虽然耗电更多，整体能效反倒更好。比起那些更看重能效的 ARM 系统芯片还差一点，不过已经挺不错了。

![空闲功耗](images/power-idle.png)

图译：空闲时分别为 4.9、2.9、2.8 瓦。

不过空闲功耗挺有意思。我发现 Radxa 默认把它设在性能模式，所以就算什么也不干，它也总要多耗一点电。

是为了稳定，还是想让跑分更漂亮，抑或另有原因，我不知道。我只是注意到了这一点。芯片满载时功耗还会超过 20 瓦，所以配个 65 瓦的电源适配器很重要，尤其是装了 NVMe、无线网卡之类的情况下。

![网络性能](images/network.png)

图译：吞吐量：2,350、943、938 Mbps。

当然，这个 2.5G 网口把上一代单板机大多标配的千兆网口甩开了一大截。

3D 性能也好得多，不过这颗芯片本来就擅长干这个。树莓派的系统芯片可没这把力气。

![内存复制性能](images/memory-memcpy.png)

图译：memcpy：16,778.6、8,245、4,805.4 MB/s。

内存速度也快了，跑本地大语言模型或者做图像处理时，这点很有用。

总的来说，花差不多的钱，能买到高得多的性能。高通支持 Linux 的决心看起来也比瑞芯微历来表现出来的更大。他们确实投了些资源，Radxa 看来也用上了。

想看我的全部测试数据和更多对比，请到我的[单板机评测网站](https://sbc-reviews.jeffgeerling.com/)。

## 结语

不过有个大问题：你得买得到 Q8B。买不到，再好也没用。我这边在美国，货很少。我从 ARACE 买的，6 月下单，9 月才到。

要用单板机做件要紧的东西，等三个月可不太妙。换成树莓派，至少我现在开车十分钟到 Micro Center 就能买一块回来。也可以在 PiShop 下单，一两周就能收到。至少……有些型号可以。

看 [PiShop 这个页面](https://www.pishop.us/product-category/raspberry-pi/raspberry-pi-5/raspberry-pi-5-boards/)，单板机的库存好像又快紧张到要闹缺货了。

单板机市场这阵子日子不好过。我以前说过，[玩单板机这项爱好正在消亡](https://www.youtube.com/watch?v=HeX22LnKdFY)。就算价格没把你劝退，光是……想买到一块板子都够呛。

我真希望这次也能熬过去，就像我们刚刚勉强挺过元器件短缺那样。可等熬过去，会是什么光景呢？我跟你一样，猜不着。
