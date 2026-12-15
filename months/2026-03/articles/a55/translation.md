# 我做了个快一倍的词法分析器，才发现真正的瓶颈在 I/O

> 本书编者借助 AI 翻译。

我用 ARM64 汇编写了一个词法分析器（好吧，准确地说，是用我自己的解析器生成器生成的，不过这篇不谈那个）。它处理 Dart 代码的速度是官方扫描器的 2 倍。为了做到这一点，我用[统计方法可靠地测量细微的性能差异](https://modulovalue.com/blog/statistical-methods-for-reliable-benchmarks/)。然后我拿 104,000 个文件跑基准测试，发现瓶颈并不在我的词法分析器上，而在 I/O。这就是我无意间弄明白 [pub.dev](https://pub.dev) 为什么用 tar.gz 格式存放软件包的经过。

## 测试准备

我想把自己的词法分析器和 Dart 官方扫描器比一比。我机器上的 pub 缓存里有 104,000 个 Dart 文件，合计 1.13 GB，正好拿来测试。我写的基准程序做三件事。

- 从磁盘逐个读取文件
- 对文件做词法分析
- 分别测量 I/O 和词法分析耗时

够简单吧。

## 第一个意外，词法分析很快

结果如下。

| 指标 | 汇编词法分析器 | Dart 官方扫描器 |
|---|---|---|
| 词法分析耗时 | 2,807 ms | 6,087 ms |
| 词法分析吞吐量 | 402 MB/s | 185 MB/s |

我的词法分析器速度达到了官方的 2.17 倍。成功了！慢着，再看下面这组数。

| 指标 | 汇编词法分析器 | Dart 官方扫描器 |
|---|---|---|
| I/O 耗时 | 14,126 ms | 14,606 ms |
| 总耗时 | 16,933 ms | 20,693 ms |
| 总加速比 | 1.22 倍 | - |

总加速比只有 1.22 倍。词法分析提速到 2.17 倍，收益却让 I/O 吃掉了。光是读文件，耗时就是词法分析的 5 倍。

## 第二个意外，瓶颈不在 SSD

我的 MacBook 有块 NVMe 固态硬盘，读取速度能到 5–7 GB/s。我只跑到了 80 MB/s，相当于理论峰值的 1.5%。

问题出在系统调用，跟磁盘本身无关。

处理 104,000 个文件，操作系统得执行这么多次调用。

- 104,000 次 `open()`
- 104,000 次 `read()`
- 104,000 次 `close()`

加起来超过 300,000 次。每次系统调用都涉及以下操作。

- 从用户态切换到内核态
- 内核记账和权限检查
- 切换回用户态

每次系统调用大约花 1–5 微秒。乘上 300,000 次，光是额外开销就要 0.3–1.5 秒，这时还没开始真正的磁盘 I/O。再算上查文件系统元数据、遍历目录的时间，就明白时间都去哪儿了。

我还试过几种办法，都没帮上多大忙。内存映射反倒更慢，每个文件都要付出 mmap/munmap 的代价。把 Dart 的文件读取换成通过 FFI 直接发起系统调用（open/read/close），也只改善了 5%。问题并不在 Dart 的 I/O 层，系统调用的次数实在太多了。

## 一个猜想

我以前给 pub.dev 做过几次镜像，注意到所有软件包都存成了 tar.gz 归档。我一直没弄明白原因，这次却想起了这件事。如果问题出在系统调用上，那就减少调用次数。假如把 104,000 个文件变成 1,351 个文件，每个软件包对应一个，会怎么样？

我写了个脚本，把缓存里的每个包各自打成一个 tar.gz 归档。

```
104,000 individual files -> 1,351 tar.gz archives
1.13 GB uncompressed     -> 169 MB compressed (6.66x ratio)
```

> 编者补译：104,000 个独立文件合成 1,351 个 tar.gz 归档。压缩前共 1.13 GB，压缩后 169 MB，压缩比为 6.66 倍。

## 结果

| 指标 | 独立文件 | tar.gz 归档 |
|---|---|---|
| 文件或归档数 | 104,000 | 1,351 |
| 磁盘占用 | 1.13 GB | 169 MB |
| I/O 耗时 | 14,525 ms | 339 ms |
| 解压耗时 | - | 4,507 ms |
| 词法分析耗时 | 2,968 ms | 2,867 ms |
| 总耗时 | 17,493 ms | 7,713 ms |

I/O 加速比达到 **42.85 倍**。把随机读 104,000 个文件改成顺序读 1,351 个文件，I/O 时间从 14.5 秒降到了 339 毫秒。

总加速比达到 **2.27 倍**。即使算上解压开销，归档方案的速度也是原来的两倍多。

## 拆开看各项数据

### I/O 从 14,525 ms 降到 339 ms

这就是系统调用开销的影响。调用次数从 300,000 多次降到约 4,000 次（1,351 个归档各做 open/read/close），大部分额外开销就消失了。

另外，顺序读取 1,351 个文件比读取散落在文件系统各处的 104,000 个文件更能利用缓存。操作系统可以有效预取，SSD 可以批量处理请求，页缓存也能一直保持热态。

### 解压用了 4,507 ms

用 pub.dev 上的 `archive` 包解 gzip，速度约为 250 MB/s。这成了新的瓶颈。我没花多少精力优化解压。通过 FFI 调原生 zlib 可能快得多，换成 lz4 或 zstd 这样的新方案也可能有帮助。

### 压缩比为 6.66 倍

源代码很容易压缩。1.13 GB 的 Dart 代码压完只有 169 MB。需要从磁盘读取的数据少了，哪怕用的是高速 SSD，也能受益。

## pub.dev 为什么用 tar.gz

![pub.dev 版本页上的下载按钮](images/a55-001.png)

#### 编者原图转写与补译（图 1，AI 辅助）

本图为 `flame` 软件包的版本页面，展示当前版本、发布者、支持平台、评价与下载统计，以及稳定版本列表和最低 Dart SDK 要求。

## 软件包信息

- **flame 1.34.0**
- **Published 47 days ago**：47 天前发布。
- 发布者：`flame-engine.org`（带认证标记）。
- **SDK — FLUTTER**：软件开发工具包——Flutter。
- **PLATFORM — ANDROID / IOS / LINUX / MACOS / WEB / WINDOWS**：平台——Android、iOS、Linux、macOS、Web（网页）、Windows。
- 点赞图标旁数值：**2.2K**（约 2,200）。
- **Flutter Favorite**：Flutter 优选。

## 页面栏目

**Readme / Changelog / Example / Installing / Versions / Scores**  
对应中文：说明文档／更新日志／示例／安装／版本／评分。当前选中 **Versions（版本）**。

## 版本列表

**142 versions**：142 个版本。

**Stable versions of flame**：flame 的稳定版本。

| Version（版本） | Min Dart SDK（最低 Dart SDK 版本） | Uploaded（上传时间） | 行末图标 |
|---|---|---|---|
| 1.34.0 | 3.8 | 47 days ago（47 天前） | 文档、下载 |
| 1.33.0 | 3.8 | 2 months ago（2 个月前） | 文档、下载 |
| 1.32.0［原图裁切，仅露上部］ | 3.8［原图裁切，仅露上部］ | 4 months ago（4 个月前）［原图裁切，仅露上部］ | ［原图裁切］ |

下载图标的可见提示：

> **Download flame 1.34.0 archive**  
> 下载 flame 1.34.0 归档包。

## 侧栏统计及发布者

| 原文 | 中文 |
|---|---|
| 2.26k LIKES | 2.26 千次点赞 |
| 160 POINTS | 160 分 |
| 64.4k DOWNLOADS | 64.4 千次下载 |
| Publisher | 发布者 |
| flame-engine.org | `flame-engine.org`（带认证标记） |

侧栏配有火焰形软件包标志。


![pub.dev 下载的包名为 flame-1.34.0.tar.gz](images/a55-002.png)

#### 编者原图转写与补译（图 2，AI 辅助）

此图为浏览器下载列表，记录一个压缩归档文件的名称及文件大小。

## 原图转写与中译

- **Downloads**：下载
- **文件名**：`flame-1.34.0.tar.gz`
- **文件大小**：`13,1 MB`（13.1 兆字节）
- **文件图标标识**：`GZ`（gzip 压缩格式）


这次实验无意间解释了 pub.dev 为什么选这种包格式。运行 `dart pub get` 时，你下载的是 tar.gz 归档，并非一个个文件。现在原因很清楚了。

1. **减少 HTTP 请求。** 每个包只请求一次，省掉了几百次请求。
2. **节省带宽。** 下载量缩小到原来的 1/6 至 1/7。
3. **更快地解包。** 顺序写比随机写快。
4. **减少系统调用开销。** 服务器要提供的文件更少，客户端要写入的文件也更少。
5. **原子性。** 一个包要么整个下载完，要么没下完，没有部分完成的状态。

npm（tar.gz）、Maven（JAR/ZIP）、PyPI（wheel/tar.gz）乃至几乎所有包管理器，都适用相同的道理。

## 更普遍的启示

现代存储设备很快。NVMe SSD 可以维持每秒数 GB 的吞吐量。不过要达到这种速度，得顺序访问大文件。一旦碰到成千上万个小文件，系统调用的开销就占了上风。

以下几种场景都会受影响。

1. **构建系统。** 编译一个有 10,000 个源文件的项目？文件系统开销可能超过编译时间。
2. **日志处理。** 有几百万个小日志文件？把它们连起来。Claude 采用 [JSONL](https://jsonlines.org/) 就是这个原因。
3. **备份系统。** rsync 和 tar 正是为此而生。

## 换个做法

如果继续优化，我会试这几招。

1. **把 gzip 换成 zstd。** 压缩比差不多，解压速度可以达到 4–5 倍。
2. **本地缓存用不压缩的 tar。** 完全省掉解压，同时保留减少系统调用的好处。
3. **用 isolate 并行处理。** 多个核心同时解压多个归档。

## 结论

我本来想跑个词法分析器的基准测试，最后却弄懂了系统调用的开销。词法分析器的速度是原来的 2 倍，优化后的 I/O 则是原来的 43 倍。

## 补遗：读者的建议

### Linux 特有的优化

[servermeta_net 指出](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nzdms8e/)，Linux 上有两种特有的办法。一种是关掉针对推测执行的缓解措施（在系统调用密集的场景下可能提速），另一种是用 io_uring 做异步 I/O。我的测试跑在 macOS 上，它不支持 io_uring，不过 Linux 的这些能力挺有意思。也许值得另写一篇，看看怎样在 Linux 上优化 I/O。

[king_geedorah 进一步解释](https://news.ycombinator.com/item?id=46755420)了 io_uring 对这类负载能有什么帮助。先打开目录取得文件描述符，用 readdir 取出所有文件名，再把所有 openat 请求作为提交队列项（SQE）一次提交。原本要顺序执行 104,000 次 open() 系统调用，现在一次提交，内核就能并发处理。io_uring_prep_openat 函数负责准备这些批量打开操作。这更接近这类负载真正需要的原语，也就是「把整个目录载入一个文件描述符数组」。

### macOS 特有的优化

[tsanderdev 指出](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nze8xm7/)，macOS 上的 `kqueue` 也许能改善这类负载的性能。`kqueue` 和 Linux 的 `io_uring` 并不等价，前者没有通过共享环形缓冲区批量发起系统调用的同等能力，但仍有可能比同步 I/O 快些。我还没做过基准测试。

### macOS 与 Linux 的系统调用性能

[arter45 提到](https://news.ycombinator.com/item?id=46753360)，某些系统调用在 macOS 上可能比 Linux 慢得多。他给出的 [Stack Overflow 问题](https://stackoverflow.com/questions/67483292/why-is-the-c-function-open-4x-slower-on-macos-vs-an-ubuntu-vm)显示，macOS 上的 open() 耗时是 Ubuntu 虚拟机的 4 倍。[jchw 解释](https://news.ycombinator.com/item?id=46753665)，Linux 对 VFS 层做了大量优化。它广泛采用 RCU（读、复制、更新）机制，尽量减少文件系统操作之间的争用，还大量缓存目录项。Linux 把目录项和通用 inode 分开，BSD/UNIX 系统则把它们合并到 vnode 结构中。这意味着，和 Linux 相比，我在 macOS 上的测试也许还低估了这套平台上系统调用开销的问题。换个角度看，Linux 用户的基线本来就更快，用 tar.gz 得到的提升或许更小。

### 真是系统调用的问题吗？

[ori_b 对瓶颈在系统调用开销这一说法提出异议](https://news.ycombinator.com/item?id=46757655)。在一台 Ryzen 机器上，进入再退出内核大约花 150 个周期（约 50 ns）。即使每次模式切换要 1 微秒，300,000 次系统调用也只占 14.5 秒 I/O 耗时中的 0.3 秒，约合 2%。其余时间很可能花在查找文件系统元数据、解析 inode、遍历目录和随机寻址上。即便 NVMe SSD 每次随机读取也有约 50–100 微秒的延迟。按这个延迟随机读 300,000 次，就能解释实测 I/O 耗时的大部分。因此，更准确的说法也许是「逐文件开销」。贵的是每次系统调用内部做的工作，并非上下文切换本身。还得注意，ori_b 的数据来自运行 Linux 的 Ryzen 机器，如前面所说，它的系统调用比 macOS 快，这又多了一个变量。目前我还没有工具能拆清这 14.5 秒究竟花在哪儿，以后想查一查。

### 用 getdents64 省去 lstat

[stabbles 指出](https://news.ycombinator.com/item?id=46755100)，扫描目录时可以利用 `getdents64()` 的 `d_type` 字段省去单独的 lstat() 调用。在多数常见文件系统（ext4、XFS、Btrfs）上，内核直接把文件类型填进这个字段，无须再发起一次系统调用来判断某项是文件还是目录。但有些文件系统会返回 `DT_UNKNOWN`，这时还是得调 lstat()。在我扫描 pub 缓存的场景里，光是遍历目录这一步，在开始打开文件之前，就可能省掉几万次 stat 系统调用。

### Go 单仓库通过避免磁盘 I/O 提速到 60 倍

[ghthor 分享了](https://news.ycombinator.com/item?id=46752237)在 Go 单仓库里优化依赖图分析的类似经历。起初性能分析指向 GC 压力，真正的瓶颈却是通过 shell 调用 `go list` 带来的 I/O，它会对每个文件做 stat 和磁盘读取。他们用 Go 标准库自写的导入解析器替换 `go list`，直接从 Git 的 blob 读取文件内容（用 `git ls-files` 代替磁盘 stat 调用），把分析时间从 30–45 秒降到了 500 毫秒。速度达到原来的 60–90 倍，背后的思路相同。能批处理或者彻底绕开的，就别逐个文件发起系统调用。

### Haiku 的 packagefs

[smallstepforman 介绍了](https://news.ycombinator.com/item?id=46756528) [Haiku OS](https://www.haiku-os.org/) 在操作系统层面怎么解决这个问题。每个 Haiku 软件包都是一个压缩文件，从不解包。操作系统用虚拟文件系统 [packagefs](https://www.haiku-os.org/docs/develop/packages/Infrastructure.html) 把所有已激活包的内容呈现为一棵统一的目录树。应用看到的还是 `/usr/local/lib/foo.so` 这样的普通路径，实际数据却来自 `/system/packages` 中的压缩包。安装和卸载瞬间就能完成，因为只需增删一个文件，无须解出或删除几千个文件。这样一来，操作系统层面就完全消除了这项系统调用开销，不用应用层再想办法。Haiku 是一个重新实现 BeOS 的开源操作系统，以响应迅速、设计简洁著称。它虽然不是主流，却用自己的包架构说明，多数包管理器采用的「全解到磁盘」并非唯一选择。

### 在容器运行时使用 SquashFS

[stabbles 建议](https://news.ycombinator.com/item?id=46752085)，另一个选择是配合 zstd 压缩的 SquashFS。好几种容器运行时都在用它，在文件系统延迟往往很高的高性能计算环境里也很常见。Linux 可以原生挂载 SquashFS，也可以通过 FUSE 挂载。数据在盘上保持压缩，文件却能照常访问。有人[追问系统调用开销](https://news.ycombinator.com/item?id=46753468)时，stabbles 说，调用次数虽然依旧很多，但 SquashFS 镜像能让文件在存储上彼此靠近，充分利用文件系统缓存，从而降低延迟。这和 tar.gz 的取舍不同。你仍得承担逐个文件发起系统调用的成本，换来文件访问的局部性，还可以使用标准文件 API，无须显式解压。[一位评论者提醒](https://news.ycombinator.com/item?id=46757072)，通过回环设备挂载 SquashFS 镜像时，应使用 `losetup --direct-io=on`，避免双重缓存（压缩后的底层文件和解压后的内容同时被缓存）。这样做能[显著减少内存占用](https://lwn.net/Articles/654701/)。

### 也可以用 SQLite

[tsanderdev 提到](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nze0jrf/)，这也解释了为什么 SQLite 能比[装着大量小文件的目录快得多](https://sqlite.org/fasterthanfs.html)。我完全忘了还可以选 SQLite。把文件内容放进 SQLite 数据库，既能消除这项系统调用开销，也能随机访问单个文件。tar.gz 做不到后一点。

我听说过好多次，苹果在应用里广泛使用 SQLite，[把结构化数据和元数据放进 SQLite 数据库](https://news.ycombinator.com/item?id=26218218)，不再分散存成独立文件。这也就说得通了。[snej 澄清](https://lobste.rs/c/lv2wga)，苹果基于 SQLite 的 API（CoreData、SwiftData）是提供对象关系映射和查询的数据库 API，并不模拟文件系统。例如，「照片」应用用 SQLite 存元数据和缩略图，照片本身仍是独立文件。不过，对于存在 SQLite 里的数据，道理依然成立。现代 Mac 有 NVMe 存储，读 100,000 个文件还要 14 秒，想想以前那些更慢的机器得花多久。系统调用开销的影响只会更大。对于需要随机访问大量小记录的负载，SQLite 能完全避开那些系统调用。值得一试。

### 省去清理资源的系统调用

[matthieum 提到](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nzeaegy/)批处理编译器常用的一招。干脆不调 `free`、`close` 和 `munmap`，等进程结束，让操作系统回收全部资源。对于编译器或词法分析基准测试这类只跑一次的批处理进程，既然操作系统终归会回收，就没必要费心逐一释放。

[GabrielDosReis 补充了一个限制](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nzguiwt/)。有些负载确实需要调 `close`，否则可能用光文件描述符。在 macOS 上，可以这样查看限制。

```
$ launchctl limit maxfiles
maxfiles    256            unlimited

$ sysctl kern.maxfilesperproc
kern.maxfilesperproc: 61440
```

第一个数（256）是每个进程的软限制，第二个是硬限制。`kern.maxfilesperproc` 显示内核规定的单进程上限。面对 104,000 个文件，跳过 `close` 连最高限额都不够用。[dinosaurdynasty 提到](https://news.ycombinator.com/item?id=46757150)，默认软限制这么低，是 [select() 系统调用留下的历史包袱](https://0pointer.net/blog/file-descriptor-limits.html)。它只能处理编号小于 1024 的文件描述符。现代程序完全可以把软限制提到硬限制，不必再为此操心。

还可以进一步优化，用一层包装进程。包装进程启动一个工作进程，让它承担所有工作。工作进程通过标准输出或管道发出完成信号后，包装进程立刻终止，不再等待已经分离出去的子进程。等待包装进程的脚本就能继续往下跑，同时操作系统在后台异步回收工作进程的资源。我以前没想到这个办法，不过看起来值得一试。

[Dwedit 提到](https://news.ycombinator.com/item?id=46757879)，在 Windows 上，类似的优化是让辅助线程调用 `CloseHandle`，这样释放句柄时就不会阻塞主线程。

### 链接器怎样快速退出

[MaskRay 补充了](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nzrrrnk/)生产环境里的链接器是怎么处理这个问题的。[mold 链接器](https://github.com/rui314/mold)用的就是前面说的包装进程方案。它派生子进程完成所有工作，子进程一发出完成信号，父进程就立即退出。构建系统无须等待资源清理就能继续。调试时可以用 `--no-fork` 标志禁用这种行为。[wild 链接器](https://github.com/nickelpacket/wild)也用同样的办法。

[lld](https://github.com/llvm/llvm-project/tree/main/lld) 走了另一条路，专门做了两处处理。它用[异步 unlink](https://github.com/llvm/llvm-project/blob/a72958a95dcb7d815c01e20cc819532151d1856d/lld/Common/Filesystem.cpp#L44) 在后台线程删除旧输出文件，还会[用 _exit 代替 exit](https://github.com/llvm/llvm-project/blob/a72958a95dcb7d815c01e20cc819532151d1856d/lld/Common/ErrorHandler.cpp#L108)，跳过 C 运行时的清理例程（为测试设置了 `LLD_IN_TEST` 时除外）。MaskRay 还指出，包装进程方案有代价。耗时的工作都在子进程中执行，链接器的父进程（通常是构建系统）就无法准确跟踪实际工作的资源用量。这对监控内存消耗或 CPU 时间的构建系统很重要。

### pub.dev 选择 tar.gz 的真正原因

[Dart 团队的 Bob Nystrom 澄清](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nzggloc/)，我对 pub.dev 选择包格式的猜测有一部分是错的。减少 HTTP 请求、节省带宽和减少服务器存储空间，确实都影响了当时的决定。原子性也很重要，不过归档并没有彻底解决这个问题，因为下载和解包仍可能失败。但他们当时不太可能考虑过 I/O 性能方面的好处（解包更快、系统调用开销更低）。pub 下载后马上就解包，解包提速在 `pub get` 期间只生效一次。这一次解包在整个开销相当大的流程里只占极小一部分。此后，除了 pubspec，pub 不再读取这些文件。我测到的性能收益只适用于反复从归档读取的情况，pub 并不这样工作。

这引出了一个有意思的问题。假如 pub 完全不解包呢？像 Dart Analyzer 这样的大项目有几百项依赖，做一次干净的非增量编译，编译器得跨许多软件包访问几千个文件。如果软件包保留在支持随机访问的归档格式里（比如 ZIP），反复打开、关闭文件的系统调用开销也许就能降下来。无须在文件系统各处做几千次 open/read/close，每个包归档只打开一次，之后在归档内寻址就行了。解压开销会不会超过省下的系统调用开销还说不准，但对经常要从头构建大型依赖树的构建系统，或许值得研究。

### 用 dart:io 代替 package:archive 解 gzip

[Simon Binder 指出](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nzi3muf/)，dart:io 本身已经支持由 zlib 实现的 gzip 解压，没必要用 package:archive。因为 dart:io 不支持 tar 归档，我索性全用了 package:archive，没想到还能把 dart:io 的 gzip 支持单独拿来搭配。用 dart:io 的 `GZipCodec` 解压，只用 package:archive 解 tar 包，性能可能更好。等我尝试对更大的语料库做词法分析时会试一试。

### TAR 和 ZIP，顺序访问与随机访问

[vanderZwan 指出](https://www.reddit.com/r/ProgrammingLanguages/comments/1qbvvpn/comment/nzih9eh/)，ZIP 文件也能提供类似 SQLite 的随机访问优势。这正好凸显了 TAR 和 ZIP 在架构上的根本区别。

**TAR** 在 1979 年为顺序读写的磁带机而设计。每个文件的元数据存在紧靠内容之前的头部，没有中央索引。要找特定文件，必须依次读过归档。压成 tar.gz 时，整条数据流一起压缩，要访问任何文件都得先解压它前面的全部内容。POSIX 对这个格式做了标准化（ustar 对应 POSIX.1-1988，pax 对应 POSIX.1-2001）。文档很全，也能完整保留 Unix 文件属性。

**ZIP** 设计于 1989 年，在归档末尾存了一份中央目录。目录里有各个文件的偏移量，所以能随机访问。读一次中央目录，就能直接定位到任意文件。每个文件单独压缩，只解压需要的那个就行。这正是 JAR、OpenDocument 和 EPUB 文件内部都用 ZIP 格式的原因。

| 比较项 | TAR | ZIP |
|---|---|---|
| 随机访问 | 不支持（仅顺序访问） | 支持（中央目录） |
| 标准化 | POSIX 标准 | PKWARE 控制的规范 |
| Unix 权限 | 完整保留 | 支持有限 |
| 压缩 | 外部处理（gzip、zstd 等） | 内置，逐文件压缩 |

好像还没有一种得到广泛采用的 Unix 原生格式，既能随机访问，又能妥善支持 Unix 元数据。TAR 支持顺序访问，保留完整的 Unix 语义。ZIP 支持随机访问，但它起源于 MS-DOS，对 Unix 权限的支持并不一致。我们缺的是一种「Unix 版 ZIP」，既能随机访问，又能妥善处理所有权、权限、扩展属性和访问控制列表（ACL）。

最接近这个目标的是 [dar（Disk ARchive）](http://dar.linux.free.fr/)，它从一开始就是为取代 tar、提供现代功能而设计的。它在归档末尾存放目录索引，能以 O(1) 的复杂度提取文件。它保留包括扩展属性和 ACL 在内的全部 Unix 元数据，支持逐文件压缩并可选算法，还能把目录单独分离出来，不用拿到整个归档就能快速浏览。不过，dar 远没有 tar 和 zip 普及。

我的词法分析基准测试总要处理全部文件，随机访问帮不上忙。可要是只想取归档中的特定文件，这种架构差异就很重要。

### 分块压缩

[cb321 指出](https://news.ycombinator.com/item?id=46756484)，不压缩的归档可以随机访问但体积大，全流压缩的归档体积小却只能顺序访问，两者之间还有折中方案。标准 gzip 把所有内容压成一个块，要访问任一字节，都得从头解压。基因组学研究人员为 [samtools](http://www.htslib.org/) 等工具开发了 [BGZF](https://samtools.github.io/hts-specs/SAMv1.pdf)（Blocked GNU Zip Format），按 64 KB 独立分块压缩。每一块都是有效的 gzip 流，因此文件仍与标准 gunzip 兼容。有了索引，就能直接定位到任意块，只解压那一部分。这样就能随机访问数 GB 的基因组文件，无须解压数 TB 的数据。[Zstd 也有类似的可寻址格式](https://github.com/facebook/zstd/blob/dev/contrib/seekable_format/zstd_seekable_compression_format.md)，压缩比更高，解压也更快。对于 tar 归档，结合分块压缩和外部文件偏移索引，也许既能随机访问单个文件，又能享受压缩的好处。

### RE2C，更快的词法分析器生成方式

[rurban 提到](https://news.ycombinator.com/item?id=46754081)，[RE2C](https://re2c.org/) 生成的词法分析器速度大约是 flex 所生成的 10 倍。关键差别在架构。flex 生成的是表驱动的词法分析器，运行时在数组里查找状态转移。RE2C 直接把有限自动机编码成条件跳转和比较指令。这样既省掉查表开销，又能生成运行更快、CPU 分支预测器更容易处理的代码。

RE2C 还通过 `-g` 标志支持[计算 goto](https://re2c.org/manual/manual_c.html)。这项 GCC/Clang 扩展借助标签地址表，把 switch 语句编译成间接跳转。对于状态很多的词法分析器，这能大幅减少分支预测失误。其他优化还有 DFA 最小化和构造隧道自动机。

我的 ARM64 汇编词法分析器目前采用表驱动方式，所以直接生成代码是个值得探索的方向。还有一种选择是用性能剖析数据指导优化。先把词法分析器编译到 LLVM IR，再用 PGO 根据真实 Dart 代码的模式优化热点路径。我在[测试 LLVM 解析器的文章](https://modulovalue.com/blog/benchmarking-against-llvm-parser/)里提过这个方向。和 Dart 官方扫描器相比，我的词法分析器有一部分速度优势很可能来自简单。它只做词法分析，用一个栈维护多个有限自动机的词法分析状态。Dart 扫描器却得构建词元链表、处理错误恢复，还要做额外的记录工作。性能差距有多少来自架构，又有多少来自功能差别，我还想进一步分开研究。

### 游戏引擎的归档格式 MPQ 和 CASC

[Iggyhopper 指出](https://www.reddit.com/r/programming/comments/1qmznm8/comment/o1qtnu5/)，暴雪娱乐几十年前就用 [MPQ](https://en.wikipedia.org/wiki/MPQ_(file_format)) 归档格式（Mo'PaQ，即 Mike O'Brien Pack 的缩写）解决了同样的问题。MPQ 于 1996 年首次用于[《暗黑破坏神》](https://en.wikipedia.org/wiki/Diablo_(video_game))，把游戏资源（纹理、声音、模型、关卡数据）打进大型归档，内置压缩、加密功能，还能通过[哈希表索引](http://www.zezula.net/en/mpq/mpqformat.html)快速随机访问。《星际争霸》《暗黑破坏神 II》《魔兽争霸 III》和《魔兽世界》都用过这种格式。在 [2009 年奥斯汀游戏开发者大会](https://www.gamedeveloper.com/game-platforms/gdc-austin-an-inside-look-at-the-universe-of-i-warcraft-i-)上，暴雪联合创始人 Frank Pearce 透露，《魔兽世界》有 150 万项资源，后续资料片还在不断增加这个数字。2014 年，从《德拉诺之王》开始，暴雪用 [CASC（按内容寻址的存储容器）](https://wowdev.wiki/CASC) 取代了 MPQ，新增自动维护的完整性检查，也加快了打补丁的速度。道理和前面一样。把资源打进大型归档，就能避免逐文件开销，否则实时游戏很难加载数百万个独立文件。

### 阿姆达尔定律

[fun__friday 指出](https://www.reddit.com/r/programming/comments/1qmznm8/comment/o1q0jzb/)，最主要的教训是动手优化之前先测量。他提到了[阿姆达尔定律](https://en.wikipedia.org/wiki/Amdahl%27s_law)。这话有道理，我这次的经历就是个教科书式的例子。词法分析只占总执行时间约 17%，即使速度翻倍，整体加速比也只有 1.22 倍。仅优化词法分析能获得的理论最大加速比，受其余部分的耗时占比限制。先测量，再优化。

话虽如此，从「商业」角度看，先盯着最大的瓶颈（比如采用[关键路径法](https://en.wikipedia.org/wiki/Critical_path_method)）和最耗时的部分，确实合情合理。不过软件可以复用。把单个组件做快些，其他用到它的地方也能得到可观的好处。更快的词法分析器除了惠及这次测试，还能惠及每一个用到它的工具，包括格式化工具、代码检查器、分析器和编译器。我觉得软件社区之所以蓬勃发展，部分原因就在于我们并不严格遵循商业优化那套常识。

### 性能分析的局限

[Ameisen 给「先测量」补充了一个重要前提](https://www.reddit.com/r/programming/comments/1qmznm8/comment/o1qdle4/)。测量本身可能很难，还可能误导人。有三种情况尤其值得注意。

第一，积少成多。许多效率问题单看都像性能分析器里的噪声，合起来却造成很大的开销。没有哪个热点特别突出，也就看不出该先改什么。

第二，任务之间存在间接依赖。加快一个组件可能带来一连串收益，性能分析器却不会把这些收益归到它头上。Ameisen 举了一个对游戏精灵图做重采样的模组的例子。更快的哈希算法除了直接帮助渲染线程，也能更早地把数据送给工作线程，从而降低整体延迟。这些影响在平铺的性能报告里看不出来。

第三，性能分析器告诉你慢在哪里，却不告诉你为什么慢。[伪共享](https://en.wikipedia.org/wiki/False_sharing)导致的缓存失效就是个典型例子。分析器指向一次缓慢的内存访问，真正的原因却藏在另一条线程里，它正往同一缓存行写数据。造成减速的操作和受牵连而变慢的操作并非同一个，报告中只看得到后者。

在[后续评论](https://www.reddit.com/r/programming/comments/1qmznm8/comment/o1q5kkr/)里，Ameisen 分享了具体例子。并发工作线程的输出数据需要各占一个缓存行，实际却没有，伪共享让它们慢了 30%。另一个例子里，渲染线程去掉一条每次都能通过的安全检查分支后快了 20%。原来这条分支后面如果紧跟一条带锁指令，就会触发一次没有文档记载的 CPU 流水线清空。这两个问题在性能分析器里都没显出什么有用的线索。
