# 我们如何通过优化 1.1.1.1 的 DNS 缓存省下 100 TB 内存 | Cloudflare 博客

五项针对 Big Pineapple DNS 缓存布局的 Rust 层内存优化，把每条缓存的内存占用降低了 56%，在 Cloudflare 全集群释放了约 100 TB 内存。

[++Big Pineapple++](https://blog.cloudflare.com/big-pineapple-intro/) 是支撑 [++1.1.1.1++](https://www.cloudflare.com/learning/dns/what-is-1.1.1.1/)、[++Gateway DNS++](https://www.cloudflare.com/products/gateway/)、[++DNS Firewall++](https://www.cloudflare.com/dns/dns-firewall/)、[++AS112++](https://blog.cloudflare.com/the-as112-project/) 以及其他多个 Cloudflare DNS 服务的平台，它在任意时刻都保存着超过 2500 亿条 DNS 缓存记录。在这样的规模下，每条记录浪费 1 个字节，整个集群就要多付出超过 250 GB 内存。

我们连续做了五项改动，改变了缓存条目在内存中的存储方式，把每条记录的内存占用降低了 50% 以上。在整个集群中，这些改动释放了约 100 TB 内存，相当于 130 台 [++Gen 13 服务器++](https://blog.cloudflare.com/gen13-config/) 的内存总量。缓存也变快了：插入吞吐量提升了 43%，查询延迟下降了 19%，因为分配次数更少、内存局部性更好，我们并没有为了省空间而牺牲速度。

## 我们缓存什么

冷启动时，Big Pineapple 从一个空缓存开始。随着 DNS 查询到来，缓存不断填充，直到达到最大条目数，此后我们就会淘汰较旧或不太热门的条目来腾出空间。

具体的缓存大小因数据中心而异。当启用 [++EDNS Client Subnet (ECS)++](https://en.wikipedia.org/wiki/EDNS_Client_Subnet) 时，权威服务器会根据客户端所在网络返回不同的答案，因此同一个查询我们会缓存多个版本。这既增加了条目数量，也增加了每条记录占用的内存，使得本文的优化对 ECS 使用较多的机房尤其有价值。

缓存中的每一项都是一个键值对。键标识查询的内容：

```rust
pub struct CacheKey {  qname: Name,  qtype: Rtype,  authenticated: bool,  tag: Vec<u8>, }
```

值保存 DNS 响应本身：answer、authority 和 additional 记录段，以及创建时间、命中计数和生存时间（TTL）等元数据。

```rust
pub struct CacheEntry {  timestamp: UnixTimeStamp,  pub inception: Instant,  pub ttl: Ttl,  pub hits: u32,  pub answers: Vec<Record>,  pub authority: Vec<Record>,  pub additional: Vec<Record>,  pub errors: Vec<ExtendedError>,  ... }
```

这两个结构体都有改进空间。有几个字段使用的类型带有额外开销，而条目存进缓存后这些开销并不需要。

## 测量内存占用

为了衡量每项改动的影响，我们用一个基准测试填充缓存，随机生成的条目大致匹配生产环境的流量分布：56% 的 `A` 记录、25% 的 `AAAA` 记录和 19% 的 `TXT` 记录。每条缓存条目包含一到四条记录。

在基准测试中，`TXT` 记录用来代表所有非 `A`/`AAAA` 类型的记录。其大小在 64 到 224 字节之间随机取值，接近我们在变长记录类型上看到的平均响应大小。

我们用 [++自定义分配器++](https://doc.rust-lang.org/std/alloc/trait.GlobalAlloc.html) 跟踪内存占用，它封装了 Rust 的 `System` [++分配器++](https://doc.rust-lang.org/std/alloc/struct.System.html)，记录每条缓存条目的分配次数和大小。除内存外，我们还测量整个缓存流程的插入吞吐量和查询延迟，以确保省内存不会以性能为代价。

这些输入只是近似生产环境，并非精确复现。进程内存还取决于流量构成、缓存占用率、分配器状态以及缓存之外的内存使用。因此我们在滚动发布期间实测了生产实例的常驻内存。

## 容量的代价

`Vec<T>` 存储三个字段：指向堆上数据的指针、当前长度和总容量。推入元素时，`Vec` 会检查长度是否超过容量，必要时重新分配。如果还有空间，它就直接追加元素并增加长度。
![](articles/a94/images/a94-001.png)

然而，一旦我们把 DNS 响应存入缓存，就再也不会修改它。容量字段不再有任何用途，但每个 `Vec` 仍然要为它付出 8 个字节。过度分配的堆空间同样被浪费：一个容量为 8、只存了 5 个元素的 `Vec`，在堆上留下了 3 个空位。
![](articles/a94/images/a94-002.png)

使用 `Box<[T]>` 可以同时解决这两个问题。它在创建后不能增长，因此不需要容量字段，也不用为未来的元素预留空间。`String` 同理，它也带一个容量字段，而 `Box<str>` 去掉了它。

每条缓存条目存储 8 个 `Vec` 和 `String` 字段。把它们换成 `Box<[T]>` 和 `Box<str>`，每个字段省 8 字节，每条条目省 64 字节。这还消除了 `Vec` 为未来增长预留的多余堆内存。两项相加，在超过 2500 亿条缓存记录上，总共节省了超过 15 TB 内存。

## 更少的列表，更少的指针

与其把 answer、authority 和 additional 三段分别存在不同的列表里，我们可以只存一个列表，再用偏移量指向每一段的起始位置。由于每段的 DNS 记录数用 `u16` 就能装下，每个偏移量只需要一个 `u16`（2 字节），而每个单独的 `Box<[T]>` 需要 8 字节指针和 8 字节长度。

这去掉了两个列表，每个列表原本占 8 字节指针加 8 字节长度，换成两个 2 字节偏移量，每条条目省下 28 字节。
![](articles/a94/images/a94-003.png)

这些节省并不总是直接等于从单个字段里删掉的字节数。Rust 会插入[++填充字节以满足对齐要求++](https://doc.rust-lang.org/nomicon/repr-rust.html)，并把结构体大小向上取整到对齐值的倍数。因此删掉一个小字段，可能连带消除额外的填充。例如我们还把几个布尔字段打包进一个 [++bitflag++](https://docs.rs/bitflags/latest/bitflags/)。这减少了周围的填充，使结构体缩小的尺寸超过了这些布尔值本身的大小。

## 去掉 owner

每条 DNS 记录都有一个 owner，即该记录所属的域名。很多情况下，owner 与被查询的域名相同。例如查询 `example.com A` 会返回两条 owner 相同的记录：

```bash
$ dig example.com A  ;; ANSWER SECTION: example.com. 300 IN A 198.51.100.1 example.com. 300 IN A 198.51.100.2
```

但涉及 `CNAME` 时，例如下面这样，记录 owner 就可能不同于被查询的域名：

```bash
$ dig example.com A  ;; ANSWER SECTION: example.com. 300 IN CNAME cdn.example.com. cdn.example.com. 300 IN A 198.51.100.1 cdn.example.com. 300 IN A 198.51.100.2
```

DNS 线格式通过名称压缩来处理重复的 owner，具体定义见 [++RFC 1035++](https://datatracker.ietf.org/doc/html/rfc1035#section-4.1.4)。它不会把同一个域名编码两次，后续出现的位置只存一个 2 字节指针，指向第一次出现的位置。像 `www.example.com` 这样的域名，可以只编码 `www`，再跟一个指针指向消息中已经出现过的 `example.com`。

这种做法在线格式上很有效，但在缓存里，我们把完整的 owner 名称和每条记录存在一起。在热路径上跟随压缩指针的查询开销很高，所以我们用内存换速度。

不过，大多数记录的 owner 与被查询的域名相同。对于这些记录，我们可以完全省掉 owner，在读取时推断出来。当 owner 不同时，比如 `CNAME` 后面的 `A` 记录，我们再存完整名称。

```rust
pub struct Record {  owner: Option<Box<Name>>,  class: Class,  ttl: Ttl,  rtype: Rtype,  data: RecordData, }
```

当 `owner` 为 `None` 时，构造响应会从缓存键恢复被查询的域名，避免一次堆分配。这意味着记录不再是自包含的，但每次查询时缓存键本来就已就绪。当 owner 不同时，`Some` 保存一个指向堆上完整名称的指针。
![](articles/a94/images/a94-004.png)

实践中，大多数缓存记录的 owner 都与被查询的域名相同，因此大多数记录的 owner 字段不需要堆分配。

## 枚举大小

Rust 的枚举是[++和类型++](https://en.wikipedia.org/wiki/Algebraic_data_type)：每个变体可以携带不同的数据，但枚举的大小始终等于其最大变体的大小。

```rust
pub enum Option<T> {  Some(T),  None, }
```

`Option` 要么是 `Some` 并持有一个值，要么是 `None` 什么都不持有。两个变体占用同样多的内存。枚举先存一个标明当前变体的标签，后面是足够容纳最大变体数据的空间。当变体为 `None` 时，这块空间就闲置了。

对于记录数据，把每种 DNS 记录类型作为一个枚举变体似乎很自然：

```rust
pub enum RecordData {  A(Ipv4Addr),  Aaaa(Ipv6Addr),  Txt(Txt),  Naptr(Naptr),  Svcb(Svcb),  // ... }
```

但枚举的大小总是等于最大变体的大小。在我们的例子里，最大的是 `NAPTR`，占 136 字节。它存储三个变长文本字段、一个域名和两个整数。结果整个枚举（包括变体标签和填充）达到 144 字节。
![](articles/a94/images/a94-005.png)

一条 `A` 记录只需要 4 字节，一条 `AAAA` 记录需要 16 字节。`A` 和 `AAAA` 占我们流量的 80% 以上，所以大多数记录都在填充上浪费了 120 多字节。由于一条缓存条目可以存很多条记录，这个浪费很快就累积起来了。

### 把变体装箱

解决办法是把较大的枚举变体装箱，移到单独的堆分配中。这样枚举只存一个 8 字节的堆指针，数据在堆上只占它实际需要的大小。

```rust
pub enum RecordData {  // Small and common variants are stored inline  A(Ipv4Addr),  Aaaa(Ipv6Addr),  // Large variants are stored on the heap  Txt(Box<Txt>),  Naptr(Box<Naptr>),  Svcb(Box<Svcb>),  // ... }
```

对于 `A` 和 `AAAA` 记录，每条记录省 120 字节。像 `TXT`、`CNAME` 这样的较小变体也受益：它们仍占 24 字节的枚举，但堆分配的大小按实际数据来定，不再被填充到 144 字节。最大的变体 `NAPTR` 反而略贵了一点，现在多了一个堆指针和分配开销。但 `NAPTR` 记录在实践中很少见，所以这个取舍是值得的。
![](articles/a94/images/a94-006.png)

不过，把较大的记录变体装箱也带来了自己的成本。

### 装箱的成本

装箱有两种成本。第一个是分配器开销。每个装箱变体都是一次单独的堆分配，而分配器会把大小向上取整到最近的大小类。Big Pineapple 使用 [++jemalloc++](https://jemalloc.net/)，这是一个为多线程、频繁分配的工作负载设计的分配器。jemalloc 把大小相近的分配归入固定大小的 bin。一条 `TXT` 记录请求 32 字节，正好装进 32 字节的 bin，不浪费；而一条 `MX` 记录请求 40 字节，向上取整到 48 字节，浪费 8 字节。

第二个成本是内存局部性差。不装箱时，一条缓存条目的记录枚举值都在一块连续分配里。装箱后，每个装箱变体的数据位于独立的堆区域。读取时需要跟随指针，而当这个指针指向远离条目其余部分的位置时，CPU 必须加载一条新的缓存行。在数百万条缓存条目下，装箱后的数据会散落在堆的各处，而不是紧挨在一起。
![](articles/a94/images/a94-007.png)

单独来看，这两种成本都不算灾难性，但如果能同时消除它们——下一节会展示如何做到——内存占用和查询延迟都会有可测量的改善。

## 以线格式存储记录

显而易见的下一个想法是：按 DNS 线格式存储完整响应，每次查询时只修补消息 ID 这类随客户端变化的字段。但这有缺点。DNSSEC 记录只有在客户端设置了 [++DO（DNSSEC OK）++](https://www.cloudflare.com/learning/dns/dnssec/how-dnssec-works/) 标志时才会被包含。存储完整的线格式消息，要么得缓存两份变体（一份带 DNSSEC、一份不带），要么得从已经拼好的消息里把它们过滤掉。而且每次查询都要解析整条消息，这本身也有开销；我们刚才描述的枚举方案存储的是已解析好的记录，可以避开这部分开销。

作为折中，我们只把记录数据按原始字节存储，缓存条目的其余部分仍保持结构化字段。与存储解析后的枚举变体列表不同，我们把所有记录存进一个 `Box<[u8]>`，每条记录以前缀 2 字节的长度开头，后面跟它的原始字节。
![](articles/a94/images/a94-008.png)

这就消除了上一项优化留下的枚举变体开销和装箱堆分配。数据也变成连续紧排，改善了 CPU 缓存局部性。代价是记录不能再随机索引，我们必须顺序遍历缓冲区。这给 [++round-robin++](https://www.cloudflare.com/learning/dns/glossary/round-robin-dns/) 轮换 `A`/`AAAA` 记录之类的功能增加了一些复杂度，但由于每条条目的记录数很少，这点开销可以忽略。

从缓存记录构造 DNS 响应时，大多数记录类型可以直接从缓冲区复制进发出的消息。以前，每条解析后的记录都要逐字段重新序列化成 DNS 线格式。新布局对 `A`、`AAAA`、`TXT` 以及所有 DNSSEC 记录类型直接复制已编码的字节，省掉了这项工作。只有包含域名的记录，比如 `CNAME`、`NS`、`MX` 和 `SOA`，仍需解析，以便应用 DNS 名称压缩。由于支持直接复制的记录占我们流量的绝大多数，这项改动减少了查询路径上的工作量。再加上内存局部性的改善，它在我们的基准测试中把缓存查询延迟降低了 5%。

为了构建记录数据缓冲区，我们写入一个可在多次缓存插入之间复用的暂存缓冲区。由于之前的写入已经把它撑大，这个缓冲区很少需要重新分配。记录大小不一，所以在序列化之前我们不知道确切的缓冲区大小。记录都写进暂存缓冲区后，我们再分配一个 `Box<[u8]>`，用 `memcpy` 把数据复制进去。这用一次覆盖所有记录数据的大分配，替代了每条装箱记录的单独分配；也避免了收缩 `Vec<u8>` 带来的浪费——分配器未必能回收原分配尾部未使用的空间。在我们的基准测试中，仅这一项改动就把缓存插入吞吐量提高了 13%。

## 结果

生产环境的测量显示，基准测试中每条条目的节省如何转化为整个进程的常驻内存。下图展示了 Big Pineapple 实例上 p90、p98 和 p99 的内存使用量。第一条虚线标记 2026 年 5 月 18 日滚动发布的开始，第二条标记 2026 年 7 月 6 日所有服务完成发布。每个版本引入一项或多项上述优化，因此内存占用是阶梯式下降，而不是一次到位。

每次版本发布时，重启的实例从空缓存开始，随着缓存填充而消耗更多内存。因此稳定的平台期比最初的下降更能代表稳态内存占用。
![](articles/a94/images/a94-009.png)

各分位的单实例内存占用都下降了。p99 从 9.3 GB 降到 5.3 GB，常驻内存减少 43%；p90 从 6.5 GB 降到 3.8 GB，减少 42%。缓存更慢的实例获得的绝对节省最大。

在我们的基准测试中，这五项优化把每条条目的内存占用从 953 字节降到 420 字节，减少了 56%。每条条目的分配量从 1.1 KB 降到 461 字节。生产环境测得的降幅较小，因为常驻内存包含缓存以及进程的其他所有数据。滚动发布稳定后，全集群的总工作集内存降低了约 100 TB。

性能也有所提升。缓存插入吞吐量提高 43%，查询延迟下降 19%。


| 指标 | 优化前 | 优化后 | 变化 |
|---|---|---|---|
| 每条条目净内存占用 | 953 字节 | 420 字节 | -56% |
| 每条条目分配量 | 1.1 KB | 461 字节 | -58% |
| 缓存插入吞吐量 | 625,000 条/秒 | 893,000 条/秒 | +43% |
| 缓存查询延迟 | 828 ns | 670 ns | -19% |

我们计划把这部分释放出来的内存再投入到扩大缓存容量上，而不增加内存使用总量，从而提高缓存命中率、减少向上游的查询量。我们也在探索对缓存本身做进一步优化。

想了解更多关于 Big Pineapple 的内容，请看 [++Rust 和 Wasm 如何支撑 Cloudflare 的 1.1.1.1++](https://blog.cloudflare.com/big-pineapple-intro/)。如果你从事 DNS 或其他大型系统的工作，欢迎在 [++Cloudflare 社区++](https://community.cloudflare.com/) 或 [++Cloudflare 开发者 Discord++](https://discord.cloudflare.com/) 分享对你有用的优化。
