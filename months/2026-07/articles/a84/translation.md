# Criterion.rs



Rust 中由统计驱动的微基准测试

[入门](https://criterion-rs.github.io/book/getting_started.html) | [用户指南](https://criterion-rs.github.io/book/index.html) | [已发布 API 文档](https://docs.rs/criterion) | [更新日志](https://github.com/criterion-rs/criterion.rs/blob/master/CHANGELOG.md)

![GitHub branch checks state](articles/a84/images/a84-001.svg) | ![Crates.io](articles/a84/images/a84-002.svg)

Criterion.rs 通过快速、准确地检测并测量性能改进或回退（即便很小），帮助你写出更快的代码。你可以有信心地优化，清楚每次改动如何影响代码性能。

## 目录



-   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   
    -   

### 特性



-   **统计**：统计分析检测自上次基准运行以来性能是否变化以及变化多少
-   **图表**：使用 [gnuplot](http://www.gnuplot.info/) 生成基准结果的详细图形
-   **兼容 stable**：无需安装 nightly Rust 即可对代码做基准测试

### 快速开始



为生成图表，必须安装 [gnuplot](http://www.gnuplot.info/)。安装说明见 gnuplot 网站。最低支持的 Rust 版本见 。

开始使用 Criterion.rs，请在 `Cargo.toml` 中加入：

```toml
[dev-dependencies]
criterion = { version = "0.8", features = ["html_reports"] }

[[bench]]
name = "my_benchmark"
harness = false
```

接着，通过创建 `$PROJECT/benches/my_benchmark.rs` 并写入如下内容来定义基准：

```rust
use std::hint::black_box;
use criterion::{criterion_group, criterion_main, Criterion};

fn fibonacci(n: u64) -> u64 {
    match n {
        0 => 1,
        1 => 1,
        n => fibonacci(n-1) + fibonacci(n-2),
    }
}

fn criterion_benchmark(c: &mut Criterion) {
    c.bench_function("fib 20", |b| b.iter(|| fibonacci(black_box(20))));
}

criterion_group!(benches, criterion_benchmark);
criterion_main!(benches);
```

最后，用 `cargo bench` 运行此基准。你应看到类似如下输出：

```
     Running target/release/deps/example-423eedc43b2b3a93
fib 20                  time:   [26.029 us 26.251 us 26.505 us]
Found 11 outliers among 99 measurements (11.11%)
  6 (6.06%) high mild
  5 (5.05%) high severe
```

更多细节见 [入门](https://criterion-rs.github.io/book/getting_started.html) 指南。

### 目标



Criterion.rs 的首要目标是提供强大且统计严谨的工具，用于测量代码性能、防止性能回退并准确测量优化效果。此外，它应尽可能对程序员友好，使即使没有高级统计背景的程序员也能轻松创建可靠、有用的基准。

### 贡献



首先，感谢你的贡献。

为 Criterion.rs 做贡献的一个好方法是把它用于自己的基准需求，并报告体验、提交与评论 issue 等。

以 pull request 形式的代码或文档改进也欢迎。若不确定做什么，可查看 [Beginner 标签](https://github.com/criterion-rs/criterion.rs/issues?q=is%3Aissue+is%3Aopen+label%3ABeginner)。

若你的 issue 或 pull request 几天后仍无响应，可 ping criterion-rs 维护者（@berkus 和/或 @lemmih）。

更多细节见 [CONTRIBUTING.md 文件](https://github.com/criterion-rs/criterion.rs/blob/master/CONTRIBUTING.md)。

### 兼容性策略



Criterion.rs 支持最近三个 stable 小版本的 Rust。撰写时这意味着 Rust 1.88 或更新。更旧版本可能可用，但不保证。

目前认为可工作的最旧 Rust 版本为 1.86。未来 Criterion.rs 版本可能中断对此类旧版本的支持，且这不视为破坏性变更。若需要 Criterion.rs 在旧版 Rust 上工作，需固定到特定 patch 版本的 Criterion.rs。

### 维护



Criterion.rs 最初由 Jorge Aparicio (@japaric) 创建，目前由 David Himmelstrup (@lemmih) 与 Berkus Karchebnyi (@berkus) 维护。

### 许可证



Criterion.rs 采用 Apache 2.0 与 MIT 双重许可。

### 相关项目



-   [bencher](https://github.com/bluss/bencher) — 将 libtest 基准运行器移植到 stable Rust
-   [criterion](http://www.serpentine.com/criterion/) — 启发 Criterion.rs 的 Haskell 微基准库
-   [cargo-benchcmp](https://github.com/BurntSushi/cargo-benchcmp) — 比较两次 libtest 或 bencher 基准运行输出的 Cargo 子命令
-   [cargo-flamegraph](https://github.com/ferrous-systems/flamegraph) — 对可执行文件分析并生成火焰图的 Cargo 子命令

### Criterion.rs 扩展



-   [criterion-cycles-per-byte](https://crates.io/crates/criterion-cycles-per-byte) — 统计基准所用 CPU 周期数的自定义测量插件
-   [criterion-perf-events](https://crates.io/crates/criterion-perf-events) — 统计基准创建的 perf 事件的自定义测量插件
