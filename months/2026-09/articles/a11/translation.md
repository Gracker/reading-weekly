# 关于「Parse, don't validate」的 Rust 随想

> 说明：本文为 AI 全文中译，仅供阅读参考，未人工逐句校订；代码块与链接保持原文。

和许多程序员一样，我觉得 Alexis King 的 [Parse, don't validate](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) 一文很有意思，因为它给一种我早就在用、却从未明确命名的惯用法起了名字——这种惯用法既熟悉又重要。本文是对「Parse, don't validate」模式在 Rust 语言上的应用做的一次回顾（原文用的是 Haskell）。我特别想找的是 Rust 标准库和其他知名项目里可供教学的实例。

在不复述原文（请先读原文！）的前提下，这里简要概括一下它的要点。

以古老的 Vec 为例；它的 first 方法返回 Option<&T>。为什么？因为 vector 并不保证里面一定有元素，那对空 vector 调用 first 该怎么办？在这种情况下返回 Option 是 Rust 中的惯用做法 [1]，再配合便捷的语法糖接收返回 Option 的函数结果，并决定下一步怎么做。

那问题在哪？

假设我们有一个函数，从环境变量读取若干配置路径，同时强制「列表不能为空」这一不变式：

```
use anyhow::{Result, ensure};

fn get_configuration_directories() -> Result<Vec<PathBuf>> {
    let value = env::var("CONFIG_DIRS").context("could not read CONFIG_DIRS")?;

    let directories: Vec<PathBuf> = value
        .split(',')
        .map(str::trim)
        .map(PathBuf::from)
        .collect();

    ensure!(!directories.is_empty(), "empty CONFIG_DIRS");
    Ok(directories)
}
```

到这里还算好。现在看这个函数的一个典型用法：

```
fn main() -> Result<()> {
    let config_dirs = get_configuration_directories()?;

    match config_dirs.first() {
        Some(cache_dir) => initialize_cache(cache_dir),
        None => unreachable!("already checked that CONFIG_DIRS is non-empty"),
    }

    Ok(())
}
```

一旦 get_configuration_directories 返回成功，我们就能保证这个 vector 非空。然而，想取它的第一个元素，还是得用返回 Option<&T> 的 first 方法。于是我们又一次被迫处理可能为空的情况（即 option 为 None）。

正如原文所说，这会带来若干问题：代码清晰度变差、潜在的性能影响，以及一旦 get_configuration_directories 里的不变式哪天被改动就会爆发的定时炸弹。

核心问题在于，Vec 本质上就是一个可以为空的类型；我们可以在所有相关代码上带着一句「这个不会为空，我保证！」的注释，但没有任何东西在形式上检查它。

## 表示「非空」vector 的类型

解决办法是利用类型系统来强制一个新建立的不变式。我们可以为「不可能为空的 vector」单独造一个类型；事实上，这类类型已经存在于若干 Rust crate 中——例如 [nonempty](https://docs.rs/nonempty/latest/nonempty/)：

```
pub struct NonEmpty<T> {
    pub head: T,
    pub tail: Vec<T>,
}
```

这个类型没有任何允许「没有元素」的构造函数；它的 new 接收一个元素，它的 first 方法返回 &T 而不是 Option：

```
pub const fn new(e: T) -> Self {
    Self::singleton(e)
}

pub const fn singleton(head: T) -> Self {
    NonEmpty {
        head,
        tail: Vec::new(),
    }
}

pub const fn first(&self) -> &T {
    &self.head
}
```

这个 crate 其余部分做的事情，是让 NonEmpty 的行为尽可能接近普通 Vec：实现大量有用的 trait，并提供诸如下面的转换：

```
pub fn from_vec(mut vec: Vec<T>) -> Option<NonEmpty<T>> {
    if vec.is_empty() {
        None
    } else {
        let head = vec.remove(0);
        Some(NonEmpty { head, tail: vec })
    }
}
```

来看看如果 get_configuration_directories 返回 NonEmpty 而不是普通 Vec，它会是什么样子：

```
fn get_configuration_directories() -> Result<NonEmpty<PathBuf>> {
    let value = env::var("CONFIG_DIRS").context("could not read CONFIG_DIRS")?;

    let directories = value
        .split(',')
        .map(str::trim)
        .map(PathBuf::from)
        .collect();

    let Some(directories) = NonEmpty::from_vec(directories) else {
        bail!("CONFIG_DIRS cannot be empty");
    };

    Ok(directories)
}
```

注意这里用到了 NonEmpty::from_vec——不变式正是在这里建立的。现在成功返回的结果是 NonEmpty，而不只是 Vec。调用方代码变成：

```
fn main() -> Result<()> {
    let config_dirs = get_configuration_directories()?;

    initialize_cache(config_dirs.first())?;
    Ok(())
}
```

不需要再检查返回值是否为空；这是由类型系统保证的！

原文里 parse 与 validate 的用词正是由此而来。当 get_configuration_directories 返回 Vec 时，它只是在做校验。而当它返回 NonEmpty 时——vector 被转换成了另一个携带额外含义的实体。如果把 parsing 理解成最广义的「把数据从一种格式转换成另一种格式」，这就对上了。

再说一个不那么人为的例子：[Rust 重写的核心 POSIX 工具集](https://github.com/rustcoreutils/posixutils-rs)在若干地方用到了 NonEmpty [2]。例如在构造 shell 管道时：

```
pub struct Pipeline {
    pub commands: NonEmpty<Command>,
    pub negate_status: bool,
}
```

命令解析器的代码：

```
fn parse_pipeline(&mut self, alias_table: &AliasTable) -> ParseResult<Option<Pipeline>> {
    // pipeline = "!" command ("|" linebreak command)*
    let negate_status = self.match_alternatives(&[CommandToken::Bang])?.is_some();
    let mut commands = if let Some(command) = self.parse_command(alias_table)? {
        NonEmpty::new(command)
    } else {
        return Ok(None);
    };

    // ...
```

只有解析出的 AST 中确实有命令时，才会返回合法的 Pipeline；否则就只返回 None。这样一来，调用方可以直接用 commands.first()，不必再担心它返回 None。

## 渐进式解析与类型细化

一个更有意思的例子在 [rust-analyzer](https://github.com/rust-lang/rust-analyzer) 的源码里。这个项目有一个表示绝对文件系统路径的类型：

```
pub struct AbsPathBuf(Utf8PathBuf);
```

它不四处传递普通路径，而是在最初解析和校验完成后，把「绝对」这一性质记进类型里：

```
impl TryFrom<Utf8PathBuf> for AbsPathBuf {
    type Error = Utf8PathBuf;
    fn try_from(path_buf: Utf8PathBuf) -> Result<AbsPathBuf, Utf8PathBuf> {
        if !path_buf.is_absolute() {
            return Err(path_buf);
        }
        Ok(AbsPathBuf(path_buf))
    }
}
```

后续代码不必再校验路径是否为绝对路径，类型会强制保证这一点。

也请注意 AbsPathBuf 包裹的是 Utf8PathBuf，而不是 PathBuf。Utf8PathBuf 本身就是来自 [camino crate](https://docs.rs/camino/latest/camino/) 的、经过「解析」的自定义类型细化。Rust 标准库中的普通路径不保证是合法 UTF-8，因此无法轻易转成 String（Rust 里的 String 必须是合法 UTF-8）；camino::Utf8PathBuf 在构造时就确立了合法性，之后只需这样就能转成字符串：

```
fn as_str(&self) -> &str {
  ...
}
```

所以这里有一个渐进式解析与类型细化的例子：

```
std::path::PathBuf

      |
      |   prove UTF-8
      |
      V

camino::Utf8PathBuf

      |
      |   prove absolute
      |
      V

rust-analyzer's paths::AbsPathBuf
```

## 非零整数

Rust 有一个泛型类型 [NonZero](https://doc.rust-lang.org/std/num/struct.NonZero.html)，用来描述已知不为零的无符号数值量。

例如，thread::available_parallelism 的定义是：

```
pub fn available_parallelism() -> Result<NonZero<usize>>
```

调用成功时，它返回 NonZero<usize>，相当于一个普通 usize，但带有「不是零」这一限制。调用方不必反复检查并行度是否为 0——这在类型系统里已经刻死了。

Rust 把以 NonZero<usize> 为分母的[除法运算符](https://doc.rust-lang.org/std/primitive.u32.html#impl-Div%3CNonZero%3Cu32%3E%3E-for-u32)定义为「不会 panic」的操作。

NonZero 还有一个额外好处：零是该类型的非法值，所以 Rust 可以用全零位模式来表示 None。因此 Option<NonZeroUsize> [被保证具有与非](https://doc.rust-lang.org/std/option/index.html#representation)ZeroUsize 自身（以及 usize）相同的大小和对齐。这样可以省掉 Option<usize> 通常需要的额外存储。

## 解析 JSON

「parse, don't validate」惯用法的一个常见例子是从 JSON 字符串反序列化数据。Rust 的 serde crate 让我们能完成解析，并把校验后的结论编码进类型系统，例如：

```
#[derive(Debug, Deserialize)]
struct Config {
    name: String,
    workers: NonZeroUsize,
    mode: Mode,
}

#[derive(Debug, Deserialize)]
#[serde(rename_all = "snake_case")]
enum Mode {
    Fast,
    Safe,
}
```

然后：

```
let input = r#"
     {
         "name": "compiler",
         "workers": 4,
         "mode": "fast"
     }
 "#;

 let config: Config = serde_json::from_str(input)?;
```

背后做了不少事情：

- 所有字段的类型都被强制检查（例如 "name" 不能是数组）。
- mode 被校验为 Mode 枚举值之一。
- workers 因字段类型是 NonZeroUsize 而被校验为非零整数。

今天我们对此习以为常，但它仍然是本文所述模式的一个绝佳例子。一旦解析器把 mode 转成 Mode 枚举，后续就不需要再做校验。

在 Python、JS 这类动态语言中，这个过程通常要手动得多。Python 的 json.loads 给我们一个字典，内容是否合法要靠使用者自己校验。Pydantic 之类的库能提供更接近 Rust 的写法，但并没有被普遍使用。

---

|  |  |
| --- | --- |
| [1] | 其他语言——比如 Go 或 Python——没有专门的 first 方法或函数，而是让程序员依赖运行时检查：在空列表或空切片上访问 lst[0] 时抛出异常或 panic。这不是偶然：这些方法/函数之所以没有加进 Go 和 Python，正是因为缺少像 Option 这样的类型时，它们的语义很难精确界定。 |

|  |  |
| --- | --- |
| [2] | 该项目自己实现了 NonEmpty，没有依赖 nonempty crate，但本文的观点同样适用。 |
