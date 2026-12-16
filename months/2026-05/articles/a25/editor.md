本书编者说明（长文：打破 zswap 和 zram 的迷思）

体裁：技术长文译载。原作 Chris Down《Debunking zswap and zram myths》，2026-03-24 发布于 https://chrisdown.name/2026/03/24/zswap-vs-zram-when-to-use-what.html。

AI 辅助范围：篇首总结、本编者说明、图片本地化与 Cubox 导出结构恢复（列表标记、表格、代码围栏、破折号、引号、反转义）由 AI 辅助完成；原作者文字未改写，不补译、不造英文。

同源核对：微信原站落到 wappoc_appmsgcaptcha 验证页且无 Wayback 快照，按来源止损。原作页面可直接访问，已按章节比对译文：原文 15 个标题（含 tl;dr）中 14 个在译文里有对应小节，顺序一致；「zram writeback and its limitations」与「How to decide which to use」在原文为二级标题，译文分别作二级与三级标题。原文「If I use zram, how should I size the device?」一节译文未收，见下方编者补译。句级核对只做了抽检（tl;dr 三条建议、LRU 反转段、OOM killer 段），未逐句核完全文。published 留空：原作 2026-03-24，译载日未核得。剪藏文首「周末看到一篇 Chris Down……翻译、搬运过来」与「太长不看版」为译载者所加，「太长不看版」对应原文 tl;dr 段，内容为原作要点的翻译。

结构恢复：「------」恢复为「——」（40 处）；「1.」单独成行加缩进文本合并为编号列表；「*」加缩进「•」文本合并为列表项；四空格缩进代码 10 段恢复为围栏（c / ini / bash / text）；「2\^3」「\[......\]」「\~340 GiB」反转义。

译载者文字中的疑点（未改）：「已从上业内核中移除」疑为「上游内核」；「它们的开销profile大致相当」「从磁盘thrash回来」留有未译英文；「需要一次小故障并解压回主内存」对应原文 a minor fault（次缺页），「小故障」是译者用词；代码注释（如「/* 检查是否已达到池大小限制 */」）为译者所译，不是内核源码原文。

原图：Cubox 代理 URL 解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 7 张：images/01 是译载者所加的题图——Chris Down 在 Arch Linux Conference 2020 讲 PSI 的幻灯片截图，原文没有这张图；images/02–07 是原作里一个六步交互演示（对比 zram (priority) + disk swap 与 zswap + disk swap）的六帧截图，原文为可翻页的交互组件，译载以连续六图代替。各图均带「公众号 · Hacking Time」水印。信息型配图已逐张用独立读图通道转写（路由与每图证据存包外 vision/），转写结果用于核对覆盖与隐私，不进入作者正文。

编者补译（本书编者据 chrisdown.name 原文补译，AI 辅助；译载者未译此节，位置在「Fedora 上的 zram」之后）：

### 如果我用 zram，设备该设多大？

最朴素的情况下，用 zram 就得预先猜一个设备大小。猜小了，浪费潜力；猜大了，有触发 OOM 杀进程的风险，还会造成不必要的次缺页。

那 Fedora 怎么定？嗯，定到内存的 100%。搞定收工。

……好吧，这大概还是得多解释两句。:-)

Fedora 在这里走得很激进：把 zram 设备定成物理内存的 100%，上限 8GB。你可能想问这怎么讲得通——一个 swap 设备怎么可能开到跟整块内存一样大？而且从 zram 读一页，总得先把它解压回主内存吧？zram 满了，解压出来的页往哪放？这不是胡来吗？！

Fedora 靠的是一点有依据的赌博。首先，zram 是精简配置（thin provisioned）的：页真正换入之前不占内存，所以一个开到 100% 但还空着的 zram 设备，除了簿记开销不占任何空间。

其次，它赌你的数据压缩比好看——比如 3:1。这样一个 100% 大小的 zram 设备物理上只占三分之一内存，剩下 66% 留给操作系统和解压缓冲。

最后用 systemd-oomd 盯着内存压力：一旦看到 zram 在物理上填满内存，就按策略先杀掉点什么，赶在撞上「没有空间解压」那堵死锁墙之前。

编者图中文字转写与中译（AI 辅助读图）——images/01（PSI 幻灯片）：psi；「If I had more of this resource, I could probably run N% faster」（要是这种资源再多一点，我大概能快 N%）；Find bottlenecks（找瓶颈）；Detect workload health issues before they become severe（在负载健康问题变严重之前发现它）；Used for resource allocation, load shedding, pre-OOM detection（用于资源分配、负载卸载、OOM 前预警）；$ cat /sys/fs/cgroup/system.slice/memory.pressure 及其输出 some avg10=0.21 avg60=0.22 total=4760988587／full avg10=0.21 avg60=0.22 total=4681731696；会场标志 archlinux. Conference 2020。

images/02–07（六步演示，Step 1/6–6/6）：左栏标题 zram (priority) + disk swap（zram（高优先级）+ 磁盘 swap），右栏标题 zswap + disk swap（zswap + 磁盘 swap）；两栏各有 FAST — COMPRESSED RAM（快——压缩内存）与 SLOW — DISK SWAP（慢——磁盘 swap）两层；图例 Cold page (swapped out first, unlikely to be needed)（冷页：最先换出，不太会再用）与 Warm page (recently swapped, more likely to be needed)（热页：最近换出，更可能再用）。各步说明：Step 1「System starts. Pages are swapped out over time as memory fills. Page 1 is the first (oldest) page evicted; page 6 will be the most recently evicted.」（系统启动。内存填满过程中页面陆续换出。第 1 页是最早换出的，第 6 页是最后换出的。）Step 2「Pages 1 and 2 swapped out, this is cold startup data (init processes, early libraries). Both land in the fast tier.」（第 1、2 页换出，是冷的启动数据（init 进程、早期库），两边都落在快层。）Step 3「Pages 3 and 4 arrive. The fast tier (4 slots) is now full in both cases.」（第 3、4 页到来，四格快层两边都满了。）Step 4「Page 5 arrives. zram's fast tier is full so it goes straight to disk. zswap evicts the coldest page (1) to disk and keeps page 5 in fast RAM.」（第 5 页到来。zram 的快层已满，直接落盘；zswap 把最冷的第 1 页逐到磁盘，第 5 页留在快内存。）Step 5「Page 6 arrives. zram sends it to disk again. zswap evicts page 2, keeping the freshest data in fast RAM.」（第 6 页到来。zram 再次落盘；zswap 逐出第 2 页，最新数据留在快内存。）Step 6「Memory pressure hits. You switch to browser tabs opened recently that require pages 5 and 6. They need to be faulted back in. Where are they?」（内存压力来了。你切到最近打开、需要第 5、6 页的浏览器标签，它们得换回来。在哪呢？）左栏「✗ Pages 5 and 6 have to be read from slow disk」（第 5、6 页只能从慢磁盘读），右栏「✓ Pages 5 and 6 can be read from RAM」（第 5、6 页可从内存读）。
