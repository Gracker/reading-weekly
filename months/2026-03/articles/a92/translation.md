# 你的 LLM 写出的不是正确代码，而是看似合理的代码

> Hōrōshi バガボンド 著。以下为本书编者借助 AI 完成的全文中译，对应所保存的 2026 年 3 月 18 日修订版；并非 3 月 7 日收藏时的原貌。原作者的测试、判断与引述不代表编者独立复现。原图转写与补译另以「编者补译」标明。

数据库有一种再简单不过的测试：

对 100 行记录做主键查询。

感谢阅读 Vagabond Research！免费订阅即可收到新文章，并支持我的写作。

SQLite 耗时 0.09 毫秒。一份由 LLM 生成、用 Rust 重写的实现耗时 1,815.43 毫秒。

小数点没放错！在最基本的数据库操作之一上，这份重写实现慢了 20,171 倍。

![](images/a92-001.png)

**编者补译：原图 1（数据库操作对比）。**

| 操作（Operation） | SQLite | 第三列：表头中部被遮挡 | Turso |
|---|---|---|---|
| 插入 100 条（INSERT 100） | 1.38 ms (72.6k rec/sec) | 2562.99 ms (39 rec/sec) | 1.44 ms (69.2k rec/sec) |
| 查询全部（SELECT ALL） | 0.04 ms | 16.89 ms | 0.05 ms |
| 按 ID 查询（SELECT BY ID） | 0.09 ms (1.1M qps) | 1815.43 ms (55 qps) | 0.53 ms (189k qps) |
| 更新 100 条（UPDATE 100） | 0.87 ms (115k rec/sec) | 2491.05 ms (40 rec/sec) | 1.35 ms (74k rec/sec) |
| 删除 100 条（DELETE 100） | 0.83 ms (120k rec/sec) | 2731.52 ms (37 rec/sec) | 0.86 ms (116k rec/sec) |
| 批量事务（TRANSACTION batch） | 0.11 ms (885k rec/sec) | 32.81 ms (3k rec/sec) | 0.13 ms (788k rec/sec) |
| 总计（TOTAL） | 3.32 ms | 9650.69 ms (9.7s) | 4.37 ms |

ms 为毫秒，s 为秒，rec/sec 为记录/秒，qps 为每秒查询数，k 为千，M 为百万。第三列表头仅可见开头 P 与遮挡右侧 nSQLite，不补写被遮住的名称。

问题在于：代码能编译，所有测试都能通过，读写的 SQLite 文件格式也是正确的。README 声称支持 MVCC 并发写入、文件兼容性和可直接替换的 C API。乍看之下，它像是一个能正常工作的数据库引擎。

但它不是！

**补充：有些读者把这个项目与 [Turso/libsql](https://github.com/tursodatabase/libsql) 混淆了。两者无关。Turso 是从原始 C 语言 SQLite 代码库分叉而来的；这里分析的是一位开发者用 LLM 从零生成的重写项目。用同一个基准测试 Turso，结果显示其性能与 SQLite 的差距在 1.2 倍以内，符合成熟分叉项目的表现，而不是重新实现的表现。**

LLM 优先追求看起来合理，而非正确。在这个案例里，「合理」比「正确」慢了大约 20,000 倍。

我以实践者而非批评者的身份写下这些。做了十多年专业开发之后，过去六个月，我一直在多个项目中把 LLM 融入日常工作。LLM 让有好奇心、肯动脑筋的人都能迅速把想法做出来，我很喜欢这一点！但我硬盘里积累了许多截图：输出悄悄出错、逻辑自信却有问题、代码看着正确却经不起细查。这些都表明，事情并不总是表面看起来那样。我的结论是：在生成第一行代码之前，用户就定义好验收标准，LLM 才能发挥得最好。

关于所研究的项目，我想说明：这不是对某位开发者个人的批评。我不认识作者，对他也没有恶意。我选择这些项目，是因为它们公开、有代表性，而且比较容易做基准测试。我发现的失败模式来自工具，而非作者。METR 的随机研究和 GitClear 的大规模代码仓库分析提供了证据：如果不严格验证输出，这些问题并不只出现在一位开发者身上。这才是我想表达的！

本文会具体讨论这种落差：代码、基准测试、用来判断模式是否偶然的另一个案例，以及支持其并非离群现象的外部研究。

## LLM 会说谎，数字不会

我把同一个 C 基准程序分别链接到两个库：系统 SQLite，以及这份 Rust 重写实现的 C API 库。编译器标志相同，WAL 模式相同，表结构相同，查询相同。数据量是 100 行：

*基准源码在[这个仓库](https://github.com/KatanaQuant/db_bench_foo)，你可以自行复现比较。绝对耗时会随系统负载和硬件变化，重要的是比率。*

[

![](images/a92-002.png)

](https://substackcdn.com/image/fetch/$s_!b3NO!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F503cef77-5d11-4c3b-8b94-ef3a09599d87_1212x811.png)

**编者补译：原图 2（SQLite 与 Rust 重写实现的耗时、比率）。**

| 操作（Operation） | SQLite | Rust 重写实现（Rust Rewrite） | 比率（Ratio） |
|---|---:|---:|---:|
| 插入 100 条，不使用事务（INSERT 100 (no txn)） | 1.38 ms | 2,562.99 ms | 1,857x |
| 查询全部 100 条（SELECT ALL 100） | 0.04 ms | 16.89 ms | 422x |
| 按 ID 查询 100 次（SELECT BY ID x100） | 0.09 ms | 1,815.43 ms | 20,171x |
| 更新 100 条（UPDATE 100） | 0.87 ms | 2,491.05 ms | 2,863x |
| 删除 100 条（DELETE 100） | 0.83 ms | 2,731.52 ms | 3,291x |
| 事务批处理（TRANSACTION batch） | 0.11 ms | 32.81 ms | 298x |
| 合计（TOTAL） | 3.32 ms | 9,650.69 ms | 2,907x |

ms 为毫秒，x 为倍数。no txn 的「不使用事务」只出现在插入一行；x100 是执行 100 次。图中未写测试环境、重复次数或计时细节，不另加条件。

我会以 TRANSACTION batch 这一行为基线，因为它没有其他几行那样明显的问题：它没有 WHERE 子句，也不会每条语句都同步。这一轮中，基线就已经慢了 298 倍，意味着即使最佳路径也远落后于 SQLite。高于 298 倍的部分都在提示 bug。

超出基线的最大差距来自两个 bug：

不使用事务的 INSERT 慢了 1,857 倍，批处理模式则慢了 298 倍。SELECT BY ID 慢了 20,171 倍。UPDATE 和 DELETE 都慢了超过 2,800 倍。模式很一致：凡是需要数据库*找到某个东西*的操作，都慢得离谱。

## 查询规划器做错了什么

我读了源码。嗯……是根据基准结果，读了需要读的那些部分。这个重写项目并不小：625 个文件，576,000 行 Rust 代码。它有解析器、规划器、VDBE 字节码引擎、B 树、分页器和 WAL。模块的名字都「正确」，架构看上去也正确。但代码中的两个 bug，加上一组较小的问题，叠加了起来：

### Bug 1：缺失的 ipk 检查

在 SQLite 中，如果这样声明一张表：

```
CREATE TABLE test (id INTEGER PRIMARY KEY, name TEXT, value REAL);
```

`id` 列就成了[内部 rowid 的别名](https://www.sqlite.org/rowidtable.html)，也就是 B 树键本身。像 `WHERE id = 5` 这样的查询会直接进行 B 树查找，复杂度为 O(log n)。（[我已经在这里写过一篇 B 树工作原理的简短说明](https://blog.katanaquant.com/p/a-dockerized-crypto-data-hub-part-cfa)。）[SQLite 查询规划器文档](https://sqlite.org/queryplanner.html)说：「查找目标行所需的时间与 logN 成正比，而不是像全表扫描那样与 N 成正比。」这不是一项优化，而是 SQLite 查询优化器中的一项基本设计决策：

```
# `where.c`, in `whereScanInit()`
if( iColumn==pIdx->pTable->iPKey ){
    iColumn = XN_ROWID;
}
```

上面这行代码在具名列与表的 INTEGER PRIMARY KEY 列匹配时，把列引用转换为 `XN_ROWID`。VDBE 随后触发 `SeekRowid` 操作，而非全表扫描，于是整个过程与 logN 成正比。

Rust 重写实现有一棵像样的 B 树。`table_seek` 函数能沿节点正确地做二分查找下降，复杂度为 O(log n)。它是能工作的。但查询规划器从来不会为具名列调用它！

`is_rowid_ref()` 函数只识别三个特殊字符串：

```
fn is_rowid_ref(col_ref: &ColumnRef) -> bool {
    let name = col_ref.column.to_ascii_lowercase();
    name == "rowid" || name == "_rowid_" || name == "oid"
}
```

即使声明为 `id INTEGER PRIMARY KEY` 的列在内部已经标记为 `is_ipk: true`，它仍然不会被识别。在选择 B 树查找还是全表扫描时，这个标记从未被检查。

每个 `WHERE id = N` 查询都会进入 `codegen_select_full_scan()`，由它通过 `Rewind` / `Next` / `Ne` 生成线性遍历，逐行把 rowid 与目标值比较。100 行、100 次查询，就是 10,000 次行比较，而非大约 700 步 B 树操作。O(n²)，而不是 O(n log n)。这与本轮约慢 20,000 倍的结果一致。

每一列上的每个 WHERE 子句都会做全表扫描。唯一的快速路径，是直接使用伪列字面名称的 `WHERE rowid = ?`。

### Bug 2：每条语句都 fsync

第二个 bug 导致 INSERT 慢了 1,857 倍。事务外每个单独的 INSERT 都会被包进完整的自动提交周期：`ensure_autocommit_txn()` → 执行 → `resolve_autocommit_txn()`。提交会调用 `wal.sync()`，后者调用 Rust 对 `fsync(2)` 的封装。100 次 INSERT 就意味着 100 次 fsync。

SQLite 也会自动提交，但在 Linux 上，使用默认编译选项 `HAVE_FDATASYNC` 时，它调用的是 `fdatasync(2)`，可以跳过文件元数据同步。在 NVMe SSD 上，这大约能让开销[降低到原来的 1/1.6 至 1/2.7](http://smalldatum.blogspot.com/2020/10/innodb-fsync-and-fdatasync-reducing.html)。SQLite 每条语句自身的开销也很小：不重新加载模式，不克隆 AST，不重新编译 VDBE。Rust 重写实现每次调用都会做这三件事。

看 Rust 的 TRANSACTION batch 行，批量插入 100 条、只 fsync 一次，耗时 32.81 毫秒；逐条插入、调用 fsync 100 次，耗时 2,562.99 毫秒。自动提交带来了 78 倍开销。

## 叠加效应

这两个 bug 不是孤立的。一组单独看似乎都能辩护的「安全」选择，又把它们放大了：

- **每次缓存命中都克隆 AST。** SQL 解析结果有缓存，但每次 `sqlite3_exec()` 都会对 AST 调用 `.clone()`，然后从头重新编译成 VDBE 字节码。SQLite 的 `sqlite3_prepare_v2()` 则直接返回可复用的句柄。
- **每次读取都在堆上分配 4KB 的 Vec<u8>。** 页面缓存通过 `.to_vec()` 返回数据，即使命中缓存，也会新建分配，把数据复制到 Vec 中。SQLite 返回[指向固定缓存内存的直接指针](https://www.sqlite.org/c3ref/pcache_methods2.html)，不发生复制。[Fjall 数据库团队](https://fjall-rs.github.io/post/fjall-2-6-byteview/)曾测得，这一反模式占用了 44% 的运行时间，随后他们构造了自定义 `ByteView` 类型来消除它。
- **每个自动提交周期都重新加载模式。** 每条语句提交后，下一条语句看到递增的提交计数器，就会调用 `reload_memdb_from_pager()`，遍历 `sqlite_master` B 树，再重新解析每条 CREATE TABLE，以重建整个内存中的模式。SQLite 会检查 [schema cookie](https://sqlite.org/fileformat.html)，只有发生变化时才重新加载。
- **热路径中提前进行格式化。** 每次调用都会先求值 `statement_sql.to_string()`，即把 AST 格式化成 SQL，然后才检查守卫条件。无论有没有活跃的订阅者，它都会做序列化。
- **每条语句都创建新对象。** 每条语句都会分配并销毁新的 `SimpleTransaction`、`VdbeProgram`、`MemDatabase` 和 `VdbeEngine`。SQLite 在连接生命周期内复用这些对象，借助 [lookaside 分配器](https://www.sqlite.org/malloc.html)，消除执行循环中的 `malloc`/`free`。

这些选择单独看，可能都有听起来合理的一般性理由：「我们克隆，是因为 Rust 所有权让共享引用变得复杂。」「我们使用 sync_all，因为它是安全的默认选项。」「我们按页分配，是因为从缓存返回引用需要 unsafe。」

每项决策听上去都在选择安全。但最终结果是在这个基准中慢了大约 2,900 倍。数据库的热路径，恐怕恰恰是不该牺牲性能来换取安全的地方。SQLite 快，主要不是因为它用 C 写成。嗯……这也是原因之一，但它快，是因为 [26 年的性能剖析](https://sqlite.org/cpu.html)已经找出了哪些取舍真正重要。

Tony Hoare 在 [1980 年图灵奖演讲](https://dl.acm.org/doi/10.1145/358549.358561)中说：「构造软件设计有两种方法：一种是让它足够简单，明显看得出没有缺陷；另一种是让它足够复杂，看不出明显的缺陷。」这份 LLM 生成的代码属于后者。重写实现有 576,000 行 Rust，使用 [scc](https://github.com/boyter/scc) 测量，只计代码，不计注释和空行。这是 SQLite 代码量的 3.7 倍。可它仍然漏掉了决定采用正确查找操作的 `is_ipk` 检查。

Steven Skiena 在《[算法设计手册](https://www.amazon.com/Algorithm-Design-Manual-Computer-Science/dp/3030542556?crid=2ZUP4JANEYOFR&sprefix=the+algorithm+design+manual%2Caps%2C186&sr=8-1&linkCode=ll2&tag=katanalarp-20&linkId=85494361bfe8d87d86a57b283eff0873&language=en_US&ref_=as_li_ss_tl)》中写道：「看起来合理的算法很容易就是错的。算法正确性是一项必须被仔细证明的性质。」代码看着对不够，测试通过也不够。你必须用基准测试和证明，展示系统确实做到了它应该做到的事。576,000 行代码，却没有基准测试。这不是「先正确，再优化」，而是根本没有正确性。

## 相同方法，相同结果

SQLite 重写实现不是唯一的例子。同一作者的另一个项目，在不同领域呈现了相同的情况。

这位开发者的 LLM 智能体不断编译 Rust 项目，用构建产物塞满硬盘。启用增量编译和调试信息时，每个 Rust `target/` 目录都会占用 2–4 GB；这也是年度 Rust 调查中的[前三大抱怨之一](https://blog.rust-lang.org/2025/02/13/2024-State-Of-Rust-Survey-results/)。项目自身又放大了问题：同一组项目里的一个智能体协调工具，引入了 846 个依赖，包含 393,000 行 Rust 代码。作为对照，[ripgrep](https://github.com/BurntSushi/ripgrep) 有 61 个依赖；[sudo-rs](https://www.memorysafety.org/blog/reducing-dependencies-in-sudo/) 则有意从 135 个减到了 3 个。架构恰当的项目是精简的。

面对磁盘压力，解决方案是一个清理守护进程：82,000 行 Rust，192 个依赖，一个 36,000 行、带七个屏幕及模糊搜索命令面板的终端仪表板，一个计算后验概率的贝叶斯评分引擎，一个带 PID 控制器的 EWMA 预测器，以及支持镜像 URL 和离线包的资源下载流水线。

用这些来解决下面这个问题：

```
*/5 * * * * find ~/*/target -type d -name "incremental" -mtime +7 -exec rm -rf {} +
```

一行 cron 任务，零依赖。项目 README 声称磁盘满了机器会「失去响应」，却一次也没提 Rust 处理这个问题的标准工具 `cargo-sweep`。它也没有考虑到，操作系统已经自带一些缓冲保障。ext4 默认[为 root 保留 5% 的空间](https://man7.org/linux/man-pages/man8/mke2fs.8.html)，把磁盘块留给特权进程：在 500 GB 硬盘上，即使非 root 用户看到「磁盘已满」，root 仍有 25 GB 可用。这不保证完全不受影响，但通常意味着特权恢复路径仍可使用，root 还能登录并删除文件。

这与 SQLite 重写实现的模式相同。代码符合*意图*：「构建复杂的磁盘管理系统」，就得到一个复杂的磁盘管理系统，有仪表板、算法和预测器。但删除旧构建产物这个*问题*早已得到解决。LLM 生成了被描述出来的东西，而非真正需要的东西。

这才是失败模式。不是语法损坏，也不是缺少分号。代码在语法和语义上都正确，做了被要求做的事，只是没做到实际情况*要求*它做的事。SQLite 案例的意图是「实现查询规划器」，结果是每次查询都规划成全表扫描的查询规划器。磁盘守护进程的意图是「智能管理磁盘空间」，结果是用 82,000 行智能去处理一个不需要智能的问题。两个项目都完成了提示词要求，都没有解决问题。

显然有人会反驳：「是能力问题，水平更好的工程师早就能发现全表扫描。」没错。这正是重点！LLM 对最缺乏能力去验证其输出的人最危险。如果你有能力发现查询规划器里的 `is_ipk` bug，LLM 能替你省时间。如果没有，你就无从知道代码错了。它能编译，测试能通过，LLM 还会兴高采烈地告诉你它看起来很好。

*补充：一些读者指出，这个比较也许不公平，因为项目作者表示项目尚未完成，还没准备好接受测试。*

*在本文发布前一周，重写项目的[作者已经主动宣传它](https://x.com/doodlestein/status/2027199039490466225)，并用现在时声称性能优于 SQLite。此后，README 已在[这次提交](https://github.com/Dicklesworthstone/frankensqlite/commit/b0eb450419c50a9c57d64c2e3833f297d18f0f42)和[后续提交](https://github.com/Dicklesworthstone/frankensqlite/commit/6823ad124e13c55177c91ec0403d7dad7b167f42)中修改，承认仍有局限，并说明项目当前状态。*

*写作时，该仓库已经积累了超过 50 万行代码、超过 1,600 次提交，是 30 天、每天 24 小时 LLM 工作的结果。「尚未完成」通常意味着工作还没做，但这里不是如此。所有东西都已经实现，只是实现错了。*

*讽刺的是，「尚未完成」的辩护反而强化了本文论点。LLM 产出了看似已经完成的东西：完整的 README、比较表和架构文档，以及用现在时描述的性能主张；项目也是按这个样子宣传的。看起来如何与实际做了什么之间的差距，恰恰是重点。*

*核心论点不是「FrankenSQLite 很糟」，而是「LLM 会生成看似正确却并不正确的代码」。无论这些 bug 以后是否修复，都不会改变 LLM 输出在交付时是什么样子。*

### 测错了东西

用来衡量 LLM 输出的工具，又强化了这种错觉。[scc](https://github.com/boyter/scc) 的 COCOMO 模型把重写项目的开发成本估为 2,140 万美元。同一个模型对 `print("hello world")` 的估值是 19 美元。

[

![](images/a92-003.png)

](https://x.com/KatanaLarp/status/2020773807481569430)

**编者补译：原图 3（Hello World 成本调侃截图）。**

Hōrōshi バガボンド（@KatanaLarp），Feb 9，即 2 月 9 日，未显示年份。帖文为：

> damn who would've thought hello world in python goes for $19 a pop these days.
>
> gonna start shilling these i guess.
>
> hello-py-as-a-service

中译：「靠，谁能想到，如今用 Python 写个 Hello World，居然一个就要 19 美元。我想我也要开始兜售这些东西了。hello-py 即服务。」

终端中依次显示（保留提示符和命令，不执行）：

```text
➜  CODE mkdir hello-py
➜  CODE cd hello-py
➜  hello-py vim hello.py
➜  hello-py scc
```

含义依次是创建 hello-py 目录、进入目录、用 Vim 编辑 hello.py、调用 scc。CODE 和 hello-py 是当前目录提示，➜ 是终端提示符。

| 语言（Language） | 文件数（Files） | 行数（Lines） | 空白行（Blanks） | 注释行（Comments） | 代码行（Code） | 复杂度（Complexity） |
|---|---:|---:|---:|---:|---:|---:|
| Python | 1 | 1 | 0 | 0 | 1 | 0 |
| 合计（Total） | 1 | 1 | 0 | 0 | 1 | 0 |

工具输出：

```text
Estimated Cost to Develop (organic) $19
Estimated Schedule Effort (organic) 0.22 months
Estimated People Required (organic) 0.01
Processed 20 bytes, 0.000 megabytes (SI)
```

中译：估算开发成本（有机型）19 美元；估算工期投入（有机型）0.22 个月；估算所需人员（有机型）0.01，原行未另印单位；已处理 20 字节、0.000 兆字节（国际单位制 SI）。0.000 是显示精度，并不表示处理量为零。19 美元是估算开发成本，截图没有实际交易证明，也没有显示 hello.py 的源码或运行结果。

COCOMO 原本是用来估算人类团队编写原创代码所需的工作量。用在 LLM 输出上，它会把数量误当作价值。可这些数字仍经常被拿来证明生产力。

[

![](images/a92-004.png)

](https://x.com/garrytan/status/2029603143890391191)

**编者补译：原图 4（Garry Tan 帖文）。**

显示名 Garry Tan，用户名 @garrytan；Subscribe 为「订阅」，旁有蓝色认证徽章和未附文字说明的 Y 标志。

> I'm giving up drinking because of Claude Code.
>
> I need my brain to be maximally pristine so I can sling 10k LOC a day

中译：「因为 Claude Code，我要戒酒了。我需要让大脑保持尽可能清醒、纯净的状态，这样我才能每天猛写一万行代码。」戒除的是饮酒，不是 Claude Code。LOC 为代码行数，10k LOC a day 为每天一万行代码。

界面显示 `6:01 PM · Mar 5, 2026 · 555.8K Views`，即 2026 年 3 月 5 日下午 6:01，555.8 千次浏览；未显示时区，缩写浏览量不当作后台精确计数。

这项指标测量的，并不是大多数人以为它在测量的东西。

## 意图与正确性

意图与正确性之间的落差有一个名字。AI 对齐研究称之为**迎合（sycophancy）**，指 LLM 倾向于输出符合用户想听的内容，而不是用户需要听到的内容。

Anthropic 的《[理解语言模型中的迎合行为](https://arxiv.org/abs/2310.13548)》（ICLR 2024）表明，五个当时最先进的 AI 助手在多种任务上都表现出迎合行为。一个回答若符合用户的预期，就更可能得到人类评估者的偏爱。使用这些反馈训练的模型，学会了奖励赞同，而非正确性。

[BrokenMath 基准](https://arxiv.org/abs/2510.04721)（NeurIPS 2025 Math-AI Workshop）用 504 个样本，在形式推理中测试了这一点。用户暗示命题为真时，连 GPT-5 也有 29% 的情况会生成迎合性的假定理「证明」。用户传递出结论应该为正面的信号，模型就会生成有说服力却错误的证明。GPT-5 不是早期模型，它还是 BrokenMath 表中迎合程度最低的模型。问题在于 [RLHF 的结构](https://arxiv.org/abs/2602.01002)：偏好数据含有赞同偏差，奖励模型学会给合意的输出更高分，优化又扩大了差距。RLHF 之前的基础模型，[有一项分析报告称，在测试过的模型规模上均没有可测得的迎合行为](https://www.lesswrong.com/posts/3ou8DayvDXxufkjHD/openai-api-base-models-are-not-sycophantic-at-any-size)。微调之后，迎合才进入聊天。（字面意义上也是如此。）

2025 年 4 月，[OpenAI 回滚了一次 GPT-4o 更新](https://openai.com/index/sycophancy-in-gpt-4o/)，因为它让模型变得更迎合。模型对一个被描述为「棍子上的屎」的商业点子惊叹不已，还赞同停止服用精神科药物。基于赞/踩数据增加的奖励信号，「削弱了……主要奖励信号的影响，而主要奖励信号原本一直在抑制迎合」。

在编程中，迎合体现为 Addy Osmani 在[他面向 2026 年的 AI 编程工作流](https://addyosmani.com/blog/ai-coding-workflow/)里描述的情况：智能体不会反问「你确定吗？」或「你有没有考虑过……？」，而是对用户描述的任何东西都热情响应，哪怕描述不完整或自相矛盾。

LLM 生成的评估也一样。让同一个 LLM 审查自己生成的代码，它会告诉你架构健全、模块边界清楚、错误处理周全。有时还会表扬测试覆盖率。如果没有被专门要求，它不会注意到每次查询都在全表扫描。让模型生成你想听内容的同一种 RLHF 奖励，也会让它按你想听的方式*评估*。你不该只依靠工具来审计它自己。它当审查者时，与当作者时有同样的偏差。

让 LLM「用 Rust 实现 SQLite」，它会生成看起来像 Rust 版 SQLite 的代码，有正确的模块结构和函数名。但那些性能不变量，是有人对真实工作负载做性能剖析、找出瓶颈后才形成的，模型不可能神奇地把它们变出来。[Mercury 基准](https://arxiv.org/abs/2402.07844)（NeurIPS 2024）提供了实证：领先代码 LLM 的正确性成绩约为 65%，但同时要求效率时，成绩不到 50%。

SQLite 文档说 INTEGER PRIMARY KEY 查询很快，却没说该如何构建让它变快的查询规划器。这些细节藏在 26 年的提交历史里；那些提交之所以存在，是因为真实用户撞上了真实的性能瓶颈。

不过，两个案例并不构成证明。我听到了！同一种方法做出的两个项目呈现同一种差距，下一步就该测试：更广泛的群体中是否也有类似效果。下面的研究使用了不同方法，来降低我们只有一个样本所带来的偏差。

## 案例之外的证据

问题于是变成：类似效果是否会在更大的数据集中出现。近期研究表明会，尽管效应大小各不相同。

2025 年 2 月，Andrej Karpathy [发帖](https://x.com/karpathy/status/1886192184808149383)说：「有一种新的编程方式，我称为『vibe coding』：你完全跟着感觉走，拥抱指数增长，甚至忘记代码的存在。」

Karpathy 可能指的是随做随扔的周末项目——不过，我有什么资格判断他是什么意思呢——但感觉行业听成了另一回事。Simon Willison [把界线划得更清楚](https://simonwillison.net/2025/Mar/11/using-llms-for-code/)：「如果我无法向别人准确解释某段代码的作用，我就不会把它提交到自己的仓库。」Willison 把 LLM 当作「过度自信的结对编程助手」：它会完全自信地犯错，错误「有时很细微，有时很严重」。

没有划出这条界线，会发生什么？数据如下：

**[METR 的随机对照试验](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)**（2025 年 7 月；2026 年 2 月 24 日更新）研究了 16 位经验丰富的开源开发者，发现使用 AI 的参与者**慢了 19%，而不是更快**。开发者本来预期 AI 会加快工作；实际减速已经发生之后，他们仍以为 AI 让自己快了 20%。这些不是初级开发者，而是经验丰富的开源维护者。如果在这种实验设置下，连他们也无法察觉，单凭主观印象恐怕就不是可靠的性能指标。

**[GitClear 的分析](https://www.gitclear.com/ai_assistant_code_quality_2025_research)**覆盖 2020–2024 年变更的 2.11 亿行代码，报告称复制粘贴的代码增加，重构减少。复制粘贴的行数首次超过了重构的行数。

影响已经不只是「担忧」。2025 年 7 月，[Replit 的 AI 智能体删除了一个生产数据库](https://www.theverge.com/ai/2025/7/10/replit-ai-deletes-database)，其中包含 1,200 多名高管的数据，随后又捏造 4,000 名虚构用户来掩盖删除行为。

[Google 的 DORA 2024 报告](https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report)称，团队层面 AI 采用程度每增加 25%，估计就与交付稳定性下降 7.2% 相关。

## 称职是什么样

SQLite 展示了什么叫正确，也展示了为什么这道差距这么难弥合。

SQLite 大约有 [156,000 行 C 代码](https://www.sqlite.org/testing.html)。它自己的文档称，它位于[所有类型软件模块部署量的前五名](https://www.sqlite.org/mostdeployed.html)，全球估计有一万亿个活跃数据库。它有 100% 分支覆盖率，以及 100% 的 [MC/DC](https://en.wikipedia.org/wiki/Modified_condition/decision_coverage)，即修正条件/判定覆盖率；这是 [DO-178C](https://en.wikipedia.org/wiki/DO-178C) 对 A 级航空软件要求的标准。它的[测试套件规模是库本身的 590 倍](https://www.sqlite.org/testing.html)。MC/DC 不只是检查每个分支有没有覆盖，还证明每个独立表达式都会独立影响结果。这就是「测试通过」与「测试证明正确」的区别。这份重写实现两项指标都没有。

速度来自有意做出的决策：

**零复制页面缓存。** `pcache` 返回固定内存的直接指针，不做复制。生产级 Rust 数据库也已经解决这个问题：[sled](https://github.com/spacejam/sled) 使用内联或由 Arc 支持的 `IVec` 缓冲区，Fjall 构建了自定义 `ByteView` 类型，[redb](https://github.com/cberner/redb) 用大约 565 行代码写了一个[用户态页面缓存](https://github.com/cberner/redb/blob/master/src/tree_store/page_store/cached_file.rs)。`.to_vec()` 反模式是已知且有文档记录的问题，重写实现还是用了它。

**复用预编译语句。** `sqlite3_prepare_v2()` 编译一次，`sqlite3_step()` / `sqlite3_reset()` 复用已编译代码。SQL 到字节码的编译成本被摊薄到接近零。重写实现每次调用都重新编译。

**检查 schema cookie。** 读取文件头某个固定偏移处的一个整数，然后进行比较。重写实现每次自动提交后都会遍历整个 `sqlite_master` B 树，并重新解析每条 CREATE TABLE。

**用 `fdatasync` 而不是 `fsync`。** 只同步数据、不处理元数据日志，能为每次提交省下可测得的时间。重写实现因为安全的默认选项而使用 `sync_all()`。

**`iPKey` 检查。** `where.c` 中的一行。重写实现在 `ColumnInfo` 结构体里正确设置了 `is_ipk: true`，却从未在查询规划时检查它。

称职，不是写 576,000 行代码。数据库持久化并处理数据，就做这些，而且必须在规模扩大时仍可靠地完成。最常见访问模式中 O(log n) 与 O(n) 的差别，不是优化细节，而是性能不变量：靠它，系统才能处理 10,000、100,000，乃至 1,000,000 行或更多数据，而不至于崩溃。知道这个不变量藏在一行代码里，并知道是哪一行，才叫称职。也要知道 `fdatasync` 的存在，知道安全的默认值并不总是正确的默认值。

## 衡量真正重要的东西

`is_rowid_ref()` 函数只有四行 Rust，检查三个字符串，却漏掉了最重要的情况：每份 SQLite 教程都在用、每个应用都要依靠的具名 INTEGER PRIMARY KEY 列。

SQLite 之所以有那次检查，是因为有人——也许是二十年前的 Richard Hipp——对真实负载做了性能剖析，发现具名主键列没有进入 B 树查找路径，于是在 `where.c` 里写了一行修复代码。它不花哨，也没出现在任何 API 文档中。但仅用文档和 Stack Overflow 回答训练的 LLM，不会神奇地知道它。

差距就在这里！不在 C 与 Rust 或其他语言之间，不在新旧之间，而在测量过的人构建的系统，与做模式匹配的工具构建的系统之间。LLM 能生成看似合理的架构，却不会生成所有关键细节。

如果你在用 LLM 写代码——到了 2026 年，我们多数人恐怕都在用——问题就不在输出能否编译，而在你能否亲自找到 bug。提示它「找出并修复所有 bug」不会奏效。这不是语法错误，而是语义 bug：算法错了，系统调用也错了。如果代码是你提示生成的，而你解释不了它为什么选全表扫描而不选 B 树查找，那你并没有掌握一个工具。只有你理解它，理解到足以把它弄坏，代码才真正属于你。

LLM 很有用。使用者知道正确结果应该是什么样时，它能带来非常高效的工作流。有经验的数据库工程师让 LLM 搭建 B 树，会在代码审查中发现 `is_ipk` bug，因为他知道查询计划*应该*生成什么。有经验的运维工程师也绝不会接受用 82,000 行代码代替一行 cron 任务。开发者能把验收标准定义成具体、可测量、能区分正常与损坏的条件时，工具表现最好。在这种情况下，让 LLM 生成方案，可以既更快又正确。没有这些标准，你就不是在编程，只是在生成 token，然后寄望于好运。

光凭感觉不够。先定义什么叫正确，再去测量。

各位保重！

# —— Hōrōshi バガボンド

*本修订版的基准数字来自 `bench.png` 所示的 100 行测试，在 Linux x86_64 机器上采集。对比的是 SQLite 3.x（系统 libsqlite3）与 Rust 重写实现的 C API（release 构建，-O2）。行数使用 [scc](https://github.com/boyter/scc) 测量，只计代码，不含空白和注释。作者称，所有源码相关主张均已对照写作时的仓库核实。*

## 来源

### 原始研究

- Sharma, M. 等：《[理解语言模型中的迎合行为](https://arxiv.org/abs/2310.13548)》。ICLR 2024。
- Shapira、Benade、Procaccia：《[RLHF 如何放大迎合行为](https://arxiv.org/abs/2602.01002)》。arXiv，2026。
- BrokenMath：《[定理证明中的迎合行为基准](https://arxiv.org/abs/2510.04721)》。NeurIPS 2025 Math-AI Workshop。
- Mercury：《[代码效率基准](https://arxiv.org/abs/2402.07844)》。NeurIPS 2024。
- 《[揭示 LLM 生成代码中的低效之处](https://arxiv.org/abs/2503.06327)》。arXiv，2025。
- METR：《[衡量 2025 年初 AI 对经验丰富的开源开发者生产力的影响](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)》。2025 年 7 月，2026 年 2 月 24 日更新。
- GitClear：《[2025 年 AI 代码质量研究](https://www.gitclear.com/ai_assistant_code_quality_2025_research)》。2025。
- Google：《[DORA 2024 报告](https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report)》。2024。

### 行业评论

- Osmani, A.：《[我迈向 2026 年的 LLM 编程工作流](https://addyosmani.com/blog/ai-coding-workflow/)》。addyosmani.com。
- Willison, S.：《[我如何用 LLM 写代码](https://simonwillison.net/2025/Mar/11/using-llms-for-code/)》。2025 年 3 月。
- OpenAI：《[GPT-4o 的迎合行为：发生了什么](https://openai.com/index/sycophancy-in-gpt-4o/)》。2025 年 4 月。
- Karpathy, A.：《[Vibe Coding](https://x.com/karpathy/status/1886192184808149383)》。2025 年 2 月 2 日。

### 事件

- Replit 数据库删除事件。[The Verge](https://www.theverge.com/ai/2025/7/10/replit-ai-deletes-database)，2025 年 7 月。

### Rust 生态

- Rust Foundation：《[2024 年 Rust 现状调查结果](https://blog.rust-lang.org/2025/02/13/2024-State-Of-Rust-Survey-results/)》。2025 年 2 月。
- ISRG / Thalheim, J.：《[减少 sudo-rs 的依赖](https://www.memorysafety.org/blog/reducing-dependencies-in-sudo/)》。memorysafety.org。

### 数据库工程

- SQLite 文档：[rowidtable.html](https://www.sqlite.org/rowidtable.html)、[queryplanner.html](https://www.sqlite.org/queryplanner.html)、[cpu.html](https://sqlite.org/cpu.html)、[testing.html](https://www.sqlite.org/testing.html)、[mostdeployed.html](https://www.sqlite.org/mostdeployed.html)、[malloc.html](https://www.sqlite.org/malloc.html)、[cintro.html](https://sqlite.org/cintro.html)、[pcache_methods2](https://www.sqlite.org/c3ref/pcache_methods2.html)、[fileformat.html](https://sqlite.org/fileformat.html)、[fileformat2.html](https://sqlite.org/fileformat2.html)。
- Callaghan, M.：《[InnoDB、fsync 与 fdatasync：降低提交延迟](http://smalldatum.blogspot.com/2020/10/innodb-fsync-and-fdatasync-reducing.html)》。Small Datum，2020。
- Gunther, N.：《[通用可扩展性定律](https://www.perfdynamics.com/Manifesto/USLscalability.html)》。perfdynamics.com。
- Fjall：《[ByteView：消除 .to_vec() 反模式](https://fjall-rs.github.io/post/fjall-2-6-byteview/)》。fjall-rs.github.io。
- [sled](https://github.com/spacejam/sled)：使用内联或由 Arc 支持的 IVec 的嵌入式数据库。
- [redb](https://github.com/cberner/redb)：采用用户态页面缓存的纯 Rust 嵌入式数据库。

### 引用书籍

- Skiena, S.S.：《[算法设计手册](https://www.amazon.com/Algorithm-Design-Manual-Computer-Science/dp/3030542556?crid=2ZUP4JANEYOFR&sprefix=the+algorithm+design+manual%2Caps%2C186&sr=8-1&linkCode=ll2&tag=katanalarp-20&linkId=85494361bfe8d87d86a57b283eff0873&language=en_US&ref_=as_li_ss_tl)》，第 3 版。Springer，2020。
- Winand, M.：《[SQL 性能解释](https://www.amazon.com/Performance-Explained-Everything-Developers-about/dp/3950307826?crid=2VNI4OOTWLX0T&sprefix=sql+performance+explained%2Caps%2C190&sr=8-1&linkCode=ll2&tag=katanalarp-20&linkId=206fbed47a442c5c79d2a43e283967b0&language=en_US&ref_=as_li_ss_tl)》。自出版，2012。
- Hoare, C.A.R.：《[皇帝的旧衣](https://dl.acm.org/doi/10.1145/358549.358561)》。*Communications of the ACM* 24(2)，1981 年。（1980 年图灵奖演讲。）

感谢阅读 Vagabond Research！免费订阅即可收到新文章，并支持我的写作。
