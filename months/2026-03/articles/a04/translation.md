# 同步、异步，以及两者之间

现代编程中的函数着色问题，以及一种新方法的提议

## 函数着色问题

在现代编程中，函数着色问题并不新鲜。根据函数的执行方式——同步（synchronous，阻塞）和异步（asynchronous，非阻塞），我们经常把函数分成两种「颜色」，方便区分。问题在于，这两种颜色通常不能随意混用。

以 JavaScript 为例：

- 异步函数既能调用同步函数，也能调用其他异步函数。
- 但同步函数如果不把自身也变成异步，就不能直接调用异步函数。

这一限制迫使开发者把「颜色」沿代码库传播。如果逻辑深处的一个函数需要变成异步，调用链上方的每个调用者也必须变成异步，产生级联效应，也就是「异步传染」（async inflection）。这让重构更困难、增加复杂性，有时还会让人采用别扭的变通方式，例如在同步上下文中用 await 阻塞异步调用，或者反过来。

![Figure 1](images/a04-006.svg)

> 原图标签译注（编者据原生 SVG 整理）：左侧调用链为 `build() → transform() → parse() → loadFile() → replace()`；右侧在 `loadFile()` 改为异步后，上游依次变为 `await parse()`、`await transform()` 和 `await build()`，`replace()` 保持同步。图中所有文字均为这些函数名或 `await` 关键字，不另改代码标识。

如果 `loadFile()` 需要变成异步，上游的所有调用者也需要变成异步。

我们经常讨论异步传染问题。一种常见解决办法是把所有东西都改成异步，因为异步函数既能调用同步函数，也能调用异步函数，反过来却不行。但着色问题实际上是双向的，这一点似乎较少被讨论：

异步函数要求所有**调用者**都是异步的，同步函数也要求所有**依赖项**都是同步的。

![Figure 2](images/a04-008.svg)

> 原图标签译注（编者据原生 SVG 整理）：左侧为异步调用链。右侧 `parseSync()` 要求下游改为 `loadFileSync()`，`replace()` 保持同步；上游仍显示 `await build()` 与 `await transform()`。这些函数名和关键字按原图保留。

如果 `parse()` 必须同步，它沿途的所有依赖项也必须同步。

本质上，这是从不同角度观察同一个问题，取决于你关注代码的哪一部分，以及改变它的「颜色」有多困难。如果正在处理的函数**必须异步**，负担就落在调用者身上。反之，如果它**必须同步**，所有依赖就必须同步，或者提供同步入口。

### 实际的库

例如，广泛使用的 [`find-up`](https://github.com/sindresorhus/find-up) 提供 `findUp` 和 `findUpSync` 两个主要 API，避免使用它的项目陷入着色问题。看代码会发现，为了提供这两个 API，包里实际上[把逻辑写了两遍](https://github.com/sindresorhus/find-up/blob/b733bb70d3aa21b22fa011be8089110d467c317f/index.js#L51)。继续向下看，它的依赖 [`locate-path`](https://github.com/sindresorhus/locate-path) 也[分别重复了 `locatePath` 和 `locatePathSync` 的逻辑](https://github.com/sindresorhus/locate-path/blob/355a681456d79a8506de11120d56b6e34a0389b5/index.js#L49)。

假设你要基于 `findUp` 再做一个库，比如 `readNearestPkg`，为了同时支持异步和同步用法，也得分别使用 `findUp` 和 `findUpSync`，把逻辑写两遍。

这些情况下，即便主逻辑本身没有「颜色」，整个依赖链也会因为下游某个可选的异步操作，例如 `fs.promises.stat` 与 `fs.statSync`，被迫分成两种颜色。

![Figure 3](images/a04-010.svg)

> 原图标签译注（编者据原生 SVG 整理）：`[async consumers]` 为「异步调用方」，`[sync consumers]` 为「同步调用方」。左右两支分别是 `readNearestPkg() → findUp() → locatePath() → fs.stat()` 与 `readNearestPkgSync() → findUpSync() → locatePathSync() → fs.statSync()`。虚线分组 `my-pkg`、`find-up`、`locate-path` 是包名，原样保留。

基本上，我们会维护两个代码分支来支持同步与异步，只有少量同步工具函数可以共用。

### 异步插件

另一个例子是带有异步钩子的插件系统。假设我们要构建一个支持插件的 Markdown 转 HTML 编译器。解析器和编译逻辑都是同步的，那么可以提供这样的同步 API：

```ts
export function markdownToHtml(markdown) {
  const ast = parse(markdown)
  // ...
  return render(ast)
}
```

为了让库可扩展，我们可能允许插件在处理过程的多个阶段注册钩子，例如：

```ts
export interface Plugin {
  preprocess: (markdown: string) => string
  transform: (ast: AST) => AST
  postprocess: (html: string) => string
}

export function markdownToHtml(markdown, plugins) {
  for (const plugin of plugins) {
    markdown = plugin.preprocess(markdown)
  }
  let ast = parse(markdown)
  for (const plugin of plugins) {
    ast = plugin.transform(ast)
  }
  let html = render(ast)
  for (const plugin of plugins) {
    html = plugin.postprocess(html)
  }
  return html
}
```

很好，现在有了插件系统。但把 `markdownToHtml` 设为同步函数，实际上也限制了所有插件钩子必须同步。这一限制可能很大。以语法高亮插件为例，很多时候，要得到最佳高亮结果可能需要异步操作，例如获取额外资源，或者进行更适合非阻塞执行的复杂计算。

为了支持这些场景，插件系统就需要允许异步钩子。这意味着调用插件钩子的主函数 `markdownToHtml` 也必须异步。可以这样实现：

```ts
export interface Plugin {
  preprocess: (markdown: string) => string | Promise<string>
  transform: (ast: AST) => AST | Promise<AST>
  postprocess: (html: string) => string | Promise<string>
}

export async function markdownToHtml(markdown, plugins) {
  for (const plugin of plugins) {
    markdown = await plugin.preprocess(markdown)
  }
  let ast = parse(markdown)
  for (const plugin of plugins) {
    ast = await plugin.transform(ast)
  }
  let html = render(ast)
  for (const plugin of plugins) {
    html = await plugin.postprocess(html)
  }
  return html
}
```

这最大限度地提高了插件系统的灵活性，却也**迫使**所有用户异步处理整个流程，即使所有插件都是同步的。这就是兼容某些操作「**可能异步**」所付出的代价。为了解决它，我们最后往往又会复制逻辑，同时提供同步和异步 API，并把异步插件限制在异步版本中使用。

这种重复会增加维护工作，可能造成不一致，也会增加包体积，对维护者和用户都不理想。

有没有更好的办法？

## 介绍 Quansync

如果能把逻辑与着色问题解耦，让调用者决定颜色，会怎样？

为了改善这种情况，[SXZZ](https://github.com/sxzz) 和我受到 [LOGANFSMYTH](https://github.com/loganfsmyth) 的 [`gensync`](https://github.com/loganfsmyth/gensync) 启发，做了一个名为 [`quansync`](https://github.com/antfu-collective/quansync) 的包。再往前想，我们希望借它改变 JavaScript 生态中编写库的方式。

`Quansync` 这个名字借自[量子力学](https://en.wikipedia.org/wiki/Quantum_mechanics)：粒子可以同时处于多种状态，也就是「叠加态」，直到被观测才确定为一种状态。可以试着把鼠标悬停在下面的原子上。

**Quan**tum + **aSync**

同步 `sync` 与异步 `async` 之间的「叠加态」。

可以把 `quansync` 看作一种新型函数：根据上下文，它既能以同步方式使用，也能以异步方式使用。很多情况下，逻辑可以避开异步传染问题，尤其适合设计带有可选异步钩子的共享逻辑。

![Figure 4](images/a04-012.svg)

> 原图标签译注（编者据原生 SVG 整理）：「异步调用方」`[async consumers]` 与「同步调用方」`[sync consumers]` 共享紫色的 `*readNearestPkg() → *findUp() → *locatePath() → *stat()` 链，再分别接入 `fs.stat()` 和 `fs.statSync()`。星号是原图生成器标记，函数名未改写。

试着把鼠标悬停在异步或同步的一侧。Quansync 函数是紫色的，可以适应同步或异步。

### 用法示例

Quansync 提供一个带有两种重载的 API。

#### 包装器 API

包装器允许你提供一套同步实现和一套异步实现，创建 quansync 函数。例如：

```ts
import fs from 'find-up'
import { quansync } from 'quansync'

export const readFile = quansync({
  sync: filepath => fs.readFileSync(filepath),
  async: filepath => fs.promises.readFile(filepath),
})
```

```ts
const content1 = readFile.sync('package.json')
const content2 = await readFile.async('package.json')

// The quansync function itself can behave like a normal async function
const content3 = await readFile('package.json')
```

#### 生成器 API

生成器才是关键。它允许你使用其他 `quansync` 函数来创建新的 `quansync` 函数。例如：

```ts
import { quansync } from 'quansync'

export const readFile = quansync({
  sync: filepath => fs.readFileSync(filepath),
  async: filepath => fs.promises.readFile(filepath),
})

// Create a quansync with `function*` and `yield*`
export const readJSON = quansync(function* (filepath) {
  // Call the quansync function directly
  // and use `yield*` to get the result.
  // Upon usage, it will auto select the implementation
  const content = yield* readFile(filepath)
  return JSON.parse(content)
})
```

```ts
// fs.readFileSync will be used under the hood
const pkg1 = readJSON.sync('package.json')
// fs.promises.readFile will be used under the hood
const pkg2 = await readJSON.async('package.json')
```

### 构建时宏

如果 `function*` 和 `yield*` 语法让你有点畏惧，[SXZZ](https://github.com/sxzz) 还制作了构建时宏 [`unplugin-quansync`](https://github.com/quansync-dev/unplugin-quansync)。你可以编写普通的 `async`／`await` 语法，构建时它会被转换为相应的 `yield*` 语法。

```ts
import { quansync } from 'quansync/macro'

// Use async/await syntax
// They will be transformed to `function*` and `yield*` at build time
export const readJSON = quansync(async (filepath) => {
  const content = await readFile(filepath)
  return JSON.parse(content)
})

// Expose the classical sync API
export const readJSONSync = readJSON.sync
```

得益于 [`unplugin`](https://github.com/unjs/unplugin)，它可以在几乎所有构建工具中使用，例如用 `unbuild` 编译，或用 `vitest` 测试。详细设置请参阅[文档](https://github.com/quansync-dev/unplugin-quansync)。

## 它如何工作？

JavaScript 的[生成器](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Generator)很强大，但经常没有得到充分利用。定义生成器函数要使用 `function*` 语法，注意箭头函数不支持生成器。在生成器函数内部，可以用 `yield` 暂停执行并返回一个值。这实际上把逻辑拆成多个「片段」，由调用者控制何时执行下一片段。

利用这一行为，我们可以在每个 `yield` 点暂停执行。在异步上下文中，可以等待异步操作完成后再继续；在同步上下文中，下一个片段立即运行。这种方法把着色问题交给调用者，由它决定函数以同步还是异步方式运行。

事实上，在 JavaScript 早期，`async` 和 `await` 关键字尚未广泛使用时，Babel 就用生成器和 `yield` 来兼容实现异步行为。这并非新技术，但我们认为，它在改进着色问题的处理方式上潜力很大，尤其是在库设计中。

## 什么时候不该使用？

坦率地说，我希望你大多数时候根本不必考虑这个问题。高层工具在多数情况下应该支持异步入口，在那里，选择同步还是异步并不是问题。但仍有很多场景受上下文约束，必须具有某种颜色。在这些场景中，`quansync` 可能适合渐进采用。

JavaScript 的 Promise 天然是一个会延后一拍的[微任务](https://javascript.info/event-loop)。`yield` 也会引入一定开销，在 M1 Max 上[约为 `~120ns`](https://github.com/quansync-dev/quansync#benchmark)。在性能敏感的场景中，可能应该同时避免使用 `async` 和 `quansync`。

## 重新审视着色问题

`quansync` 没有彻底解决着色问题，但它提供了一个新角度，让同步与异步代码更容易管理。Quansync 引入了一种融合红蓝两色的「紫色」。Quansync 函数依然面对着色问题：要把一个函数包装为同时支持同步和异步，它仍然需要成为 quansync 函数或生成器。但关键优势在于，quansync 函数可以按需「[坍缩](https://en.wikipedia.org/wiki/Wave_function_collapse)」为同步或异步。这让原本「无色」的逻辑，可以避开某些有色操作带来的红色或蓝色传染。

## 结语

这是一种应对着色问题的新方法，我们还在探索。我们会逐步在自己的库中引入 `quansync`，观察它如何改善开发体验和生态。也欢迎反馈与贡献，可以到 [Discord](https://chat.antfu.me/) 或 [GitHub Discussions](https://github.com/quansync-dev/quansync/discussions) 分享想法。

- ![GitHub](images/a04-002.svg) [quansync-dev/quansync](https://github.com/quansync-dev/quansync)
- ![GitHub](images/a04-004.svg) [quansync-dev/unplugin-quansync](https://github.com/quansync-dev/unplugin-quansync)
