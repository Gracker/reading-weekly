# DuckDB v2.0 预览

Mark Raasveldt、Hannes Mühleisen

2026-08-17 | 15 分钟

_TL;DR：DuckDB v2.0 将于今年秋天发布。本文预览它的主要特性：作为服务器的 DuckDB、触发器、VARIANT 类型、异步 I/O、新的 SQL 解析器、新的存储格式，以及更多内容。_

DuckDB v2.0 得名 “Cyanoptera”，取自[桂红鸭](https://en.wikipedia.org/wiki/Cinnamon_teal)（_Anas cyanoptera_），一种生活在美洲西部、羽色显著偏红褐的鸭子。

大版本号升级不是我们轻率做出的决定，也不只是走个形式：v2.0 带来了新的 SQL 解析器、新的默认存储格式、重写的 C API，以及少量经过仔细挑选的不兼容变更。但最重要的是，它是一个功能版本，由自 3 月发布 v1.5 以来的 10000 多次提交构建而成。去年是 lakehouse 之年，这个版本则开启了 DuckDB 作为服务器之年。如果你更愿意看视频而不是读文章，我们在 [DuckCon #7 的 “State of the Duck” 演讲](https://www.youtube.com/watch?v=iFPKNQu0FtE)中预览过其中许多特性。

DuckDB 迭代很快，本文只能覆盖其中一小部分改动。把所有新特性压缩成一份短名单，总免不了取舍，而且我们清楚，下面这份清单本质上就是一篇清单体文章（《即将登陆 DuckDB v2.0 的十件事，第八件会让你吃惊》）。我们并不为这种体裁感到自豪，但它确实好读，那就这样开始吧：先从 SQL 层特性讲起，再逐步深入到引擎内部。

## 1. 作为服务器的 DuckDB：Quack 与 `CONNECT`

DuckDB 从第一天起就是进程内数据库。但人们一直（非常执着地）向我们索要客户端/服务器模式，我们终于妥协了。[`quack` 扩展](https://github.com/duckdb/duckdb-quack)实现了 DuckDB 与其他 DuckDB 通信的原生协议。它曾在 DuckCon #7 前不久[以预览形式发布](https://duckdb.org/2026/05/12/quack-remote-protocol.html)，在 v2.0 中转为稳定，并且是 DuckDB 前进方向的重要一环：任何 DuckDB 进程都可以通过网络对外提供数据库服务，任何其他 DuckDB 都可以挂接上去，并用新的 `CONNECT` 语句把查询发到那边执行。例如：

#### DuckDB 服务端

```
CALL quack_serve(
    token = 'my_token'
);
```

quack：

#### DuckDB 客户端

```
ATTACH 'quack:server.example.com'
    AS qk (TOKEN 'my_token');

CONNECT qk;
SELECT count(*) FROM events;
-- executes on the server,
-- results stream back
DISCONNECT;
```

`CONNECT` 是 `remote.query($$...$$)` 这一变通写法的继任者——那是 Quack 首次亮相时我们演示的用法，我们看着那套语法想：不行，不应该是这样。而且 `CONNECT` 并不局限于 Quack：它会把你的会话指向任何支持它的远程数据库，新的远程下推优化器（[#22914](https://github.com/duckdb/duckdb/pull/22914)）会直接把 SQL 下发给 PostgreSQL 和 MySQL，而不是把表通过网络拉回来：

```
CONNECT 'postgres://localhost/mydb';
SELECT count(*) FROM orders; -- runs on the PostgreSQL server
DISCONNECT;
```

如果你过去接触过分析型系统，你可能会以为 DuckDB 处理不了事务型负载。但 DuckDB 从第一天起就是按支持事务、多连接的数据库构建的，具备完整的 MVCC 和事务隔离。大多数用户在单用户场景下从不需要这些能力。事实证明 DuckDB 处理事务相当好：在不少负载上它快到足以与 PostgreSQL 这样的通用数据库竞争，而客户端/服务器模式终于让这套机制在多租户、长期运行的部署中发挥出价值。

长期运行 DuckDB 也带来了新挑战，这也是 v2.0 着力改进指标、日志和可观测性的原因（例如 [#22799](https://github.com/duckdb/duckdb/pull/22799) 对指标层的重做），让你能看清一个 DuckDB 实例实际在做什么。预览版发布几周内，就有人为 Quack 协议写了独立的客户端。我们本以为是我们在扩展 DuckDB 去和其他 DuckDB 通信，结果大家说“不不不”，然后自己写了客户端。谁能想到呢。

## 2. `VARIANT` 成为一等公民

`VARIANT` 类型在 [DuckDB v1.5](https://duckdb.org/2026/03/09/announcing-duckdb-150.html) 中引入，可以把它理解成“打了鸡血的 JSON”。基本想象一下：如果 JSON 很快会怎样。和 JSON 一样，`VARIANT` 列在每一行里可以存形状不同的数据。和 JSON 不同的是，它不是文本格式：DuckDB 会自动识别半结构化数据中隐含的公共结构并把它“打碎”（shred），因此存储时压缩率高、查询时执行快，全程不需要你声明 schema。这让 `VARIANT` 天然适合实时日志接入——成流的类 JSON 记录共享结构，但会随时间演化。

在 v2.0 中，这条链路已端到端打通：直接从存储做打碎后的执行（[#20912](https://github.com/duckdb/duckdb/pull/20912)）、扫描时做抽取下推（[#22478](https://github.com/duckdb/duckdb/pull/22478)）、Parquet 中打碎 `VARIANT` 的读写，以及一族 `variant_*` 函数：

```
CREATE TABLE events (payload VARIANT);
INSERT INTO events
VALUES ('{"user": {"id": 42, "tags": ["a", "b"]}}'::JSON::VARIANT);

SELECT variant_type(payload), variant_keys(payload)
FROM events;

SELECT *
FROM events
WHERE variant_contains(payload, {'user': {'id': 42}}::VARIANT);
```

更长远来看（大概在 v2.0 之后不久，但别把它当成承诺），我们计划让普通的 `JSON` 类型也以 `VARIANT` 为底层，这样现有 JSON 负载不用改任何一条查询就能获得这些好处。

## 3. 触发器

触发器是长期存在的功能诉求，DuckDB v2.0 完整交付了它：`BEFORE` 和 `AFTER` 触发器、`FOR EACH ROW` 和 `FOR EACH STATEMENT`、通过 `REFERENCING OLD/NEW TABLE` 使用过渡表、每个事件挂多个触发器、触发器所在表上的 `RETURNING`，以及 `DROP TRIGGER`。

最经典的场景是审计表：系统中发生了某件事，触发器记下改了什么。例如：

```
CREATE TABLE target (id INTEGER, val INTEGER);
CREATE TABLE audit (id INTEGER, old_val INTEGER, new_val INTEGER);

CREATE TRIGGER trg_audit AFTER UPDATE ON target
REFERENCING OLD TABLE AS o NEW TABLE AS n
FOR EACH STATEMENT
    INSERT INTO audit
    SELECT n.id, o.val, n.val
    FROM o
    JOIN n ON o.id = n.id;

INSERT INTO target VALUES (1, 10), (2, 20);
UPDATE target SET val = val * 10 WHERE id <= 2;
SELECT * FROM audit;
```

| id | old_val | new_val |
| --- | --- | --- |
| 1 | 10 | 100 |
| 2 | 20 | 200 |

触发器与长期运行的 DuckDB 服务天然契合，我们还计划在内部用它们来构建若干后续特性。它们在 SQL 层也完全开放，你可以用它做出自己的玩法。

## 4. SQL 方言新增

一如既往，DuckDB 的 SQL 方言在持续扩充。这里挑几个本轮发布周期里我们最喜欢的：

**`NEAREST` 连接**（[#24137](https://github.com/duckdb/duckdb/pull/24137)）把 top-k 相似性搜索变成了一种连接子句，用于向量与 embedding 负载很方便：

```
SELECT q.user_id, t.product_id
FROM users q
    INNER JOIN products t APPROX NEAREST 2
    BY SIMILARITY array_cosine_similarity(q.embedding, t.embedding);
```

**CTE 中的 DML**（[#21634](https://github.com/duckdb/duckdb/pull/21634)、[#21997](https://github.com/duckdb/duckdb/pull/21997)、[#24217](https://github.com/duckdb/duckdb/pull/24217)）允许你把 `INSERT`、`UPDATE`、`DELETE`、`COPY` 当作流水线中的步骤：

```
WITH moved AS MATERIALIZED (
    DELETE FROM staging RETURNING *
)
INSERT INTO archive SELECT * FROM moved;
```

**嵌套 schema**（[#23492](https://github.com/duckdb/duckdb/pull/23492)、[#24222](https://github.com/duckdb/duckdb/pull/24222)）允许 schema 中再建 schema：

```
CREATE SCHEMA finance;
CREATE SCHEMA finance.reports;
CREATE TABLE finance.reports.q3 (revenue DECIMAL);
```

新的**变量语法**（[#21194](https://github.com/duckdb/duckdb/pull/21194)）让你在表达式可出现的位置直接写 `$x`，不必再写 [`getvariable(...)` 那套啰嗦写法](https://duckdb.org/docs/current/sql/functions/utility.html#getvariablevariable_name)：

```
SET VARIABLE threshold = 100;
SELECT * FROM orders WHERE amount > $threshold;
```

**JSON 修改函数** `json_set`、`json_insert`、`json_replace` 和 `json_remove`（[#23786](https://github.com/duckdb/duckdb/pull/23786)）终于让你能原地修改 JSON 文档：

```
SELECT json_set('{"a":1}', '$.b', '2');
```

| json_set('{"a":1}', '$.b', '2') |
| --- |
| {"a":1,"b":2} |

以及**带 [`USING KEY`](https://duckdb.org/2025/05/23/using-key.html) 聚合的递归 CTE**（[#19481](https://github.com/duckdb/duckdb/pull/19481)）让纯 SQL 也能写迭代算法，背后是下文所述重写后的递归 CTE 引擎：

```
WITH RECURSIVE tbl(a, b) USING KEY (a, avg(b)) AS (
    SELECT 1, 5
    UNION
    SELECT a, b - 1 FROM tbl WHERE b > 0
)
TABLE tbl;
```

| a | b |
| --- | --- |
| 1 | 2.5 |

还有更多：SQL 标准的 `FETCH FIRST 2 ROWS ONLY`（[#23533](https://github.com/duckdb/duckdb/pull/23533)）、`OVERLAY()`（[#22456](https://github.com/duckdb/duckdb/pull/22456)）、`GROUP BY` 中的 `UNNEST`（[#23644](https://github.com/duckdb/duckdb/pull/23644)），以及为多行匹配明确定义语义的 `MERGE` / `UPDATE ... FROM`（[#24058](https://github.com/duckdb/duckdb/pull/24058)）。

## 5. 异步 I/O

与 S3 这类对象存储打交道是 DuckDB 体验的核心：数据总得有来源，而它往往就在对象存储里。DuckDB 很早就能并行读取对象存储，但同步访问限制了速度上限。DuckDB v2.0 在整个引擎中引入了异步 I/O。我们在[一篇专门的博文](https://duckdb.org/2026/07/31/asynchronous-io.html)里详细介绍了设计。

得益于异步访问，I/O 层现在可以独立于查询处理层扩展，这意味着远程读取的并行度高得多，网络存储上的查询也快得多。Parquet 支持最先落地（[#23662](https://github.com/duckdb/duckdb/pull/23662)），随后是 CSV（[#23961](https://github.com/duckdb/duckdb/pull/23961)）和 DuckDB 自有文件格式（[#24654](https://github.com/duckdb/duckdb/pull/24654)），此外还有异步 Parquet 写入（[#23283](https://github.com/duckdb/duckdb/pull/23283)）和新的 `MMAP`、`DIRECT_IO` 模式（[#22988](https://github.com/duckdb/duckdb/pull/22988)）。本地存储也有一些收益，但大头在网络存储。

## 6. 全面提速

和每个版本一样，大量工作花在让你现有的查询变快上，而你什么都不用做。挑几个重点：部分聚合现在会下推到连接之下（[#22572](https://github.com/duckdb/duckdb/pull/22572)），冗余聚合会被复用（[#24543](https://github.com/duckdb/duckdb/pull/24543)），递归 CTE 引擎被重写（[#22211](https://github.com/duckdb/duckdb/pull/22211)），聚合超出内存时会溢写到磁盘（[#24499](https://github.com/duckdb/duckdb/pull/24499)），Windows CLI 的多线程结果物化快了约 2.2 倍（[#24036](https://github.com/duckdb/duckdb/pull/24036)）。

还能快多少？这里有个能在笔记本上跑的微基准：对一张一百万条边的图做单源可达性查询，用普通的[递归 CTE](https://duckdb.org/docs/current/sql/query_syntax/with.html) 写成。

```
CREATE TABLE edges AS
    SELECT (range % 100_000)::INTEGER AS src,
           ((range * 13 + 7) % 100_000)::INTEGER AS dst
    FROM range(1_000_000);

WITH RECURSIVE reachable(node) AS (
    SELECT 0
    UNION
    SELECT dst FROM edges, reachable WHERE src = node
)
SELECT count(*) FROM reachable;
```

| 版本 | 运行时间 |
| --- | --- |
| DuckDB v1.5.4 | 4.90 s |
| DuckDB v2.0（预览） | 0.12 s |

可以看到，同一条递归查询在 DuckDB v2.0 上快了约 40 倍（！）。

行组裁剪（row-group pruning）被大幅扩展：[min-max 索引（zone map）](https://duckdb.org/docs/current/sql/indexes.html) 和 [Parquet Bloom filter](https://duckdb.org/2025/03/07/parquet-bloom-filters-in-duckdb.html) 现在能对 struct、list、decimal、UUID、`IN` 过滤甚至函数谓词跳过数据：

```
-- these now prune row groups instead of scanning them:
SELECT * FROM logs WHERE contains(message, 'ERROR');
SELECT * FROM t WHERE substr(code, 1, 3) = 'NL-';
SELECT * FROM 'data/*.parquet' WHERE id IN (1, 5, 9);
```

查询规划也变成**分区感知**的（[#22336](https://github.com/duckdb/duckdb/pull/22336)）。[Lakehouse 格式](https://duckdb.org/docs/current/lakehouse_formats.html)（DuckLake、Iceberg 以及 S3 上普通的 Hive 分区 Parquet）都是分区的，而利用好分区往往就是“扫描整个数据集”和“跳过大部分数据”的差别。在 v2.0 中，规划器和优化器会充分利用已有分区，分区写入也做了重做（[#22225](https://github.com/duckdb/duckdb/pull/22225)、[#22620](https://github.com/duckdb/duckdb/pull/22620)）。

## 7. 存储格式 v2.0

DuckDB v2.0 把默认的[存储格式版本](https://duckdb.org/docs/current/internals/storage.html)提升到 v2.0.0（[#22875](https://github.com/duckdb/duckdb/pull/22875)）。最重要的变化是缓冲区管理的 ART 索引（[#21458](https://github.com/duckdb/duckdb/pull/21458)、[#23605](https://github.com/duckdb/duckdb/pull/23605)）：索引不再常驻内存，因此带大索引的表可以瞬间打开，索引按需分页加载。

列元数据现在改为惰性加载（[#22333](https://github.com/duckdb/duckdb/pull/22333)），宽表打开也更快了。`DICT_FSST` 字符串压缩方法默认启用（[#23733](https://github.com/duckdb/duckdb/pull/23733)），删除操作紧凑存储（[#24336](https://github.com/duckdb/duckdb/pull/24336)），存储层在读取时做了强得多的损坏校验。总之：索引大、表宽的数据库打开更快，占用内存少得多。

## 8. 全新的 SQL 解析器

众所周知，DuckDB 一直使用源自 PostgreSQL 的解析器。我们决定到此为止：v2.0 换上了我们自己的现代、可扩展的基于 PEG 的解析器（[#22194](https://github.com/duckdb/duckdb/pull/22194)），这个想法最早出现在我们 2024 年关于[运行时可扩展解析器](https://duckdb.org/2024/11/22/runtime-extensible-parsers.html)的文章里。这一改动与扩展生态相连：扩展现在可以挂钩到文法本身，因此可以期待出现引入全新 SQL 语法的扩展。它还带来了带精确源码位置的更友好的错误信息，以及第一个方言兼容模式：

```
SET dialect_compatibility_mode = 'spark';
```

你应当不会注意到解析器替换带来的任何差别，因为我们的设计目标就是与旧解析器兼容。如果你确实察觉到了差异，请提 issue。

## 9. 不依赖 ICU 的时区、日历与排序规则

DuckDB 中的时区感知时间戳、日历和排序规则一直由 ICU 库驱动。ICU 是个好库，但我们只用到它很小一部分，却要在每个 DuckDB 发行版里都带着它。在 v2.0 中，ICU 库被彻底移除：`icu` 扩展现在自己实现时区、日历和排序规则（[#24463](https://github.com/duckdb/duckdb/pull/24463)、[#24403](https://github.com/duckdb/duckdb/pull/24403)），时区数据直接由 IANA 数据库构建，压缩后约 45 kB。所有功能照旧工作：

```
SELECT '2026-08-14 12:00:00'::TIMESTAMPTZ AT TIME ZONE 'Europe/Paris';
SELECT * FROM names ORDER BY name COLLATE de;
```

除了体积小得多、更容易保持更新之外，新实现也更快。这里有一组在 MacBook 上跑的微基准：把 2500 万个时间戳转换到某时区，以及用德语排序规则过滤 500 万个字符串：

| 查询 | v1.5.4（ICU） | v2.0（原生） | 加速比 |
| --- | --- | --- | --- |
| `ts AT TIME ZONE 'Europe/Paris'`，2500 万行 | 0.24 s | 0.11 s | 2.2× |
| 用 `COLLATE de` 过滤，500 万行 | 0.15 s | 0.06 s | 2.6× |

## 10. 扩展写一次，自己托管

扩展是 DuckDB 最好的东西之一，但如今大多数扩展（包括我们自己的）都是针对[不稳定的 C++ API](https://duckdb.org/docs/current/clients/cpp.html) 编译的。这意味着扩展作者每次 DuckDB 发布都得重新适配和重建，而社区扩展的作者一旦跟不上就可能无声消失。DuckDB v2.0 把*稳定* C API 扩展得足够宽，使扩展可以写一次、构建一次、发布一次，然后基本上一直用下去。

为了让这件事长期可持续，C API 现在由一个声明式、带版本号的规范生成（[#24135](https://github.com/duckdb/duckdb/pull/24135)）：`duckdb.h`、`duckdb_extension.h` 以及扩展 ABI 中的每个函数都在 [`api_spec/` 目录](https://github.com/duckdb/duckdb/tree/main/api_spec)的 YAML 中描述，完整记录其生命周期，CI 会把已提交的头文件与规范核对，使 API 与 ABI 不再漂移。本次发布还带来了统一的符号版本管理（[#24435](https://github.com/duckdb/duckdb/pull/24435)）、自定义分配处理（[#23945](https://github.com/duckdb/duckdb/pull/23945)），以及把 C API 扩展静态链接进你的应用（[#22251](https://github.com/duckdb/duckdb/pull/22251)）。

那么针对稳定 C API 写扩展是什么样子？下面是一个完整的扩展：单个文件，注册一个向量化标量函数，针对 `duckdb_extension.h` 编译一次即可。

```
#include "duckdb_extension.h"

DUCKDB_EXTENSION_EXTERN

// a scalar function that adds two BIGINTs, one vector at a time
static void AddNumbers(duckdb_function_info info, duckdb_data_chunk input, duckdb_vector output) {
    idx_t count = duckdb_data_chunk_get_size(input);
    int64_t *a = (int64_t *) duckdb_vector_get_data(duckdb_data_chunk_get_vector(input, 0));
    int64_t *b = (int64_t *) duckdb_vector_get_data(duckdb_data_chunk_get_vector(input, 1));
    int64_t *result = (int64_t *) duckdb_vector_get_data(output);
    for (idx_t row = 0; row < count; row++) {
        result[row] = a[row] + b[row];
    }
}

DUCKDB_EXTENSION_ENTRYPOINT(duckdb_connection con,
                            duckdb_extension_info info,
                            duckdb_extension_access *access) {
    duckdb_scalar_function f = duckdb_create_scalar_function();
    duckdb_scalar_function_set_name(f, "add_numbers");
    duckdb_logical_type bigint = duckdb_create_logical_type(DUCKDB_TYPE_BIGINT);
    duckdb_scalar_function_add_parameter(f, bigint);
    duckdb_scalar_function_add_parameter(f, bigint);
    duckdb_scalar_function_set_return_type(f, bigint);
    duckdb_destroy_logical_type(&bigint);
    duckdb_scalar_function_set_function(f, AddNumbers);
    duckdb_register_scalar_function(con, f);
    duckdb_destroy_scalar_function(&f);
    return true;
}
```

```
LOAD add_numbers;
SELECT add_numbers(40, 2);
```

> 为了简短，这里省略了 `NULL` 处理。完整版本见 [`demo_capi` 扩展](https://github.com/duckdb/duckdb/tree/main/extension/demo_capi)。

编译出的二进制可以跨 DuckDB 版本继续工作，不需要每出一个新版本就重新适配或重建。而且在如今各种 AI 工具的加持下，写扩展从没这么容易过。

扩展写好了，该怎么分发？此前 DuckDB 只能从内置仓库（`core`、`core_nightly`、`community` 等）安装扩展。在 v2.0 中，你可以注册自己的受信任仓库（[#24777](https://github.com/duckdb/duckdb/pull/24777)，目前仍在开发中），这样组织可以托管并签名自己的扩展，像内置扩展一样安装和加载：

```
SET allow_extension_repositories = 'allowed';
CREATE EXTENSION REPOSITORY my_repo FROM 'https://extensions.example.org';
INSTALL my_ext FROM my_repo;
LOAD my_repo/my_ext;
```

仓库由一个名字、一个 URL 前缀和一到多个受信任用于签名该仓库所提供扩展的 RSA 公钥组成。前缀可以指向 DuckDB 能读取的任何位置：本地路径、`https`、`s3` 等等。在 `CREATE` 时，DuckDB 会抓取仓库公钥并固定到仓库定义中，同时打印每个密钥的 SHA-256 指纹，方便你与带外公布的指纹对照。如果你完全不想信任网络，也可以直接传入密钥：

```
CREATE EXTENSION REPOSITORY my_repo FROM 's3://my-bucket/extensions'
    USING PUBLIC KEY '-----BEGIN PUBLIC KEY----- ...';
```

固定的仓库在重启后仍然有效，可信任多个密钥以支持密钥轮换，随时可以通过 `duckdb_extension_repositories()` 表函数审计，也可以用 `DROP EXTENSION REPOSITORY` 移除。配合稳定的 C API，扩展的故事就完整了：写一次、签个名、托管到任意位置，然后在任何地方 `INSTALL`。

## 附加：DuckDB 基金会顾问委员会

从今年秋天开始，我们将为 [DuckDB 基金会](https://duckdb.foundation/)增设一个利益相关方顾问委员会。顾问委员会将为 DuckDB、DuckLake 和 Quack 的发展路线提供意见，让关键利益相关方能参与项目方向的讨论。

## 结语

以上只是部分亮点，本文也只是一次预览。发布之前一些细节仍可能变化，还有许多特性与改进无法在此一一覆盖。DuckDB v2.0 还会带来一小组不兼容变更，包括新的默认存储格式和已完成的 lambda 语法迁移，这些会在正式发布公告中详细说明。

自 v1.5 以来，许多贡献者提交了 10000 多次提交。我们感谢社区提供的详细 issue、反馈与贡献，它们塑造了这个版本。如果你想在秋天之前先尝尝鲜，[预览版构建](https://duckdb.org/install/preview.html)现在已经包含其中大部分特性；如果遇到问题，你知道[问题追踪器](https://github.com/duckdb/duckdb/issues)在哪。
