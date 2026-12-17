# BenchmarkDotNet：强大的 .NET 基准测试库

![](articles/a91/images/a91-001.png)

![NuGet](articles/a91/images/a91-002.svg) ![MyGet](articles/a91/images/a91-003.svg) ![Downloads](articles/a91/images/a91-004.svg) ![Stars](articles/a91/images/a91-005.svg) ![License](articles/a91/images/a91-006.svg) ![Twitter](articles/a91/images/a91-007.svg)

 · [快速开始](https://benchmarkdotnet.org/articles/guides/getting-started.html) · [文档](https://benchmarkdotnet.org/articles/overview.html) · 

**BenchmarkDotNet** 帮助你把手上的方法变成基准测试，跟踪它们的性能，并分享可复现的测量实验。写起来不比单元测试难！在底层，它借助 [perfolizer](https://github.com/AndreyAkinshin/perfolizer) 和 [pragmastat](https://github.com/AndreyAkinshin/pragmastat) 统计引擎施展了大量，从而保证的结果。BenchmarkDotNet 会保护你避开常见的基准测试错误，并在基准设计或测得的数值有问题时给出警告。结果会以的形式呈现，突出你这次实验的所有重要事实。BenchmarkDotNet 已被 [27400 多个 GitHub 项目](https://github.com/dotnet/BenchmarkDotNet/network/dependents)采用，包括 [.NET Runtime](https://github.com/dotnet/runtime)、[.NET Compiler](https://github.com/dotnet/roslyn)、[.NET Performance](https://github.com/dotnet/performance) 等。

开始写基准测试很，看下面的例子（可直接复制的版本在[这里](https://benchmarkdotnet.org/articles/guides/getting-started.html)）：

```cs
[SimpleJob(RuntimeMoniker.Net472, baseline: true)]
[SimpleJob(RuntimeMoniker.NetCoreApp30)]
[SimpleJob(RuntimeMoniker.NativeAot70)]
[SimpleJob(RuntimeMoniker.Mono)]
[RPlotExporter]
public class Md5VsSha256
{
    private SHA256 sha256 = SHA256.Create();
    private MD5 md5 = MD5.Create();
    private byte[] data;

    [Params(1000, 10000)]
    public int N;

    [GlobalSetup]
    public void Setup()
    {
        data = new byte[N];
        new Random(42).NextBytes(data);
    }

    [Benchmark]
    public byte[] Sha256() => sha256.ComputeHash(data);

    [Benchmark]
    public byte[] Md5() => md5.ComputeHash(data);
}
```

BenchmarkDotNet 会自动在所有运行时上运行这些基准测试，汇总测量结果，并打印一张包含最重要信息的汇总表：

```md
BenchmarkDotNet=v0.12.0, OS=Windows 10.0.17763.805 (1809/October2018Update/Redstone5)
Intel Core i7-7700K CPU 4.20GHz (Kaby Lake), 1 CPU, 8 logical and 4 physical cores
  [Host]       : .NET Framework 4.7.2 (4.7.3468.0), X64 RyuJIT
  Net472       : .NET Framework 4.7.2 (4.7.3468.0), X64 RyuJIT
  NetCoreApp30 : .NET Core 3.0.0 (CoreCLR 4.700.19.46205, CoreFX 4.700.19.46214), X64 RyuJIT
  NativeAot70  : .NET 7.0.0-preview.4.22172.7, X64 NativeAOT
  Mono         : Mono 6.4.0 (Visual Studio), X64

| Method |       Runtime |     N |       Mean |     Error |    StdDev | Ratio |
|------- |-------------- |------ |-----------:|----------:|----------:|------:|
| Sha256 |    .NET 4.7.2 |  1000 |   7.735 us | 0.1913 us | 0.4034 us |  1.00 |
| Sha256 | .NET Core 3.0 |  1000 |   3.989 us | 0.0796 us | 0.0745 us |  0.50 |
| Sha256 | NativeAOT 7.0 |  1000 |   4.091 us | 0.0811 us | 0.1562 us |  0.53 |
| Sha256 |          Mono |  1000 |  13.117 us | 0.2485 us | 0.5019 us |  1.70 |
|        |               |       |            |           |           |       |
|    Md5 |    .NET 4.7.2 |  1000 |   2.872 us | 0.0552 us | 0.0737 us |  1.00 |
|    Md5 | .NET Core 3.0 |  1000 |   1.848 us | 0.0348 us | 0.0326 us |  0.64 |
|    Md5 | NativeAOT 7.0 |  1000 |   1.817 us | 0.0359 us | 0.0427 us |  0.63 |
|    Md5 |          Mono |  1000 |   3.574 us | 0.0678 us | 0.0753 us |  1.24 |
|        |               |       |            |           |           |       |
| Sha256 |    .NET 4.7.2 | 10000 |  74.509 us | 1.5787 us | 4.6052 us |  1.00 |
| Sha256 | .NET Core 3.0 | 10000 |  36.049 us | 0.7151 us | 1.0025 us |  0.49 |
| Sha256 | NativeAOT 7.0 | 10000 |  36.253 us | 0.7076 us | 0.7571 us |  0.49 |
| Sha256 |          Mono | 10000 | 116.350 us | 2.2555 us | 3.0110 us |  1.58 |
|        |               |       |            |           |           |       |
|    Md5 |    .NET 4.7.2 | 10000 |  17.308 us | 0.3361 us | 0.4250 us |  1.00 |
|    Md5 | .NET Core 3.0 | 10000 |  15.726 us | 0.2064 us | 0.1930 us |  0.90 |
|    Md5 | NativeAOT 7.0 | 10000 |  15.627 us | 0.2631 us | 0.2461 us |  0.89 |
|    Md5 |          Mono | 10000 |  30.205 us | 0.5868 us | 0.6522 us |  1.74 |

```

测量数据可以导出为多种格式（md、html、csv、xml、json 等），也包括图表：

![](articles/a91/images/a91-008.png)

_支持的运行时：_ .NET 5+、.NET Framework 4.6.1+、.NET Core 2.0+、Mono、NativeAOT
_支持的语言：_ C#、F#、Visual Basic
_支持的操作系统：_ Windows、Linux、macOS
_支持的架构：_ x86、x64、ARM、ARM64、Wasm 和 LoongArch64

## 功能特性

BenchmarkDotNet 拥有大量在全面性能调查中不可或缺的功能。这些功能的设计由四个方面决定：_简单_、_自动化_、_可靠_ 和 _友好_。

### 简单

想写基准测试，你并不需要是一位经验丰富的性能工程师。你可以用简单的 API，以声明式的风格设计非常复杂的性能实验。

例如，如果你想[参数化](https://benchmarkdotnet.org/articles/features/parameterization.html)基准测试，只要用 `[Params(1, 2, 3)]` 标记一个字段或属性：BenchmarkDotNet 会枚举所有指定的值，并为每种情况分别运行基准测试。如果你想相互比较多个基准测试，用 `[Benchmark(Baseline = true)]` 把其中一个标为[基线](https://benchmarkdotnet.org/articles/features/baselines.html)：BenchmarkDotNet 会把它与其他所有基准测试作比较。如果你想比较不同环境下的性能，可以使用[作业（jobs）](https://benchmarkdotnet.org/articles/configs/jobs.html)。例如，通过 `[SimpleJob(RuntimeMoniker.Net80)]` 和 `[SimpleJob(RuntimeMoniker.Mono)]`，可以在 .NET 8.0 和 Mono 上运行所有基准测试。

如果你不喜欢特性标注（attribute），大多数 API 也可以用流式（fluent）风格调用，写出这样的代码：

```cs
ManualConfig.CreateEmpty() // A configuration for our benchmarks
    .AddJob(Job.Default // Adding first job
        .WithRuntime(ClrRuntime.Net472) // .NET Framework 4.7.2
        .WithPlatform(Platform.X64) // Run as x64 application
        .WithJit(Jit.LegacyJit) // Use LegacyJIT instead of the default RyuJIT
        .WithGcServer(true) // Use Server GC
    ).AddJob(Job.Default // Adding second job
        .AsBaseline() // It will be marked as baseline
        .WithEnvironmentVariable("Key", "Value") // Setting an environment variable
        .WithWarmupCount(0) // Disable warm-up stage
    );
```

如果你更喜欢命令行方式，可以在任意控制台应用中通过[控制台参数](https://benchmarkdotnet.org/articles/guides/console-args.html)配置基准测试（其他类型的应用不受支持）。

### 自动化

可靠的基准测试总是包含大量样板代码。

想一想典型情况下你应该做什么。首先，你要做一次先导实验，确定最佳的方法调用次数。接着，你要执行若干次预热迭代，确保基准测试达到稳态。然后，执行正式的迭代并计算一些基础统计量。如果在基准测试里计算出了某些值，你应该以某种方式使用这些值，以防死代码消除（dead code elimination）。如果用到循环，你要注意循环展开对结果的影响（这可能取决于处理器架构）。拿到结果后，你还应该检查所得到的性能分布有没有特殊性质，比如多峰分布或极高的离群值。你还应评估基础设施本身的开销，并从结果里扣除它。如果你想测试多个环境，就要在每个环境里做测量，再手工汇总结果。

如果这些代码全由自己从头编写，很容易出错并把测量结果搞砸。请注意，上面只是基准测试完整检查清单的缩略版：还有许多隐藏的坑需要妥善处理。幸运的是，你不必担心这些，因为 BenchmarkDotNet 会替你[完成](https://benchmarkdotnet.org/articles/guides/how-it-works.html)这些无聊又耗时的工作。

此外，这个库还能帮你在调查过程中完成一些进阶任务。例如，BenchmarkDotNet 可以测量[托管内存](https://benchmarkdotnet.org/articles/configs/diagnosers.html#usage)与[原生内存](https://benchmarkdotnet.org/articles/samples/IntroNativeMemory.html)的流量，并为你的基准测试打印[反汇编清单](https://benchmarkdotnet.org/articles/configs/diagnosers.html#sample-introdisassembly)。

### 可靠

许多手写的基准测试会给出错误的数字，进而导致错误的业务决策。BenchmarkDotNet 能保护你避开大多数基准测试陷阱，并让你获得很高的测量精度。

你不必费心去猜最理想的方法调用次数、预热轮数和正式迭代轮数：BenchmarkDotNet 会尝试选择最佳的基准测试参数，在测量精度与所有基准运行的总时长之间取得良好平衡。因此，你不应该使用任何魔数（比如「这里应该跑 100 次迭代」），库会根据统计指标的值自动为你决定。

BenchmarkDotNet 还会阻止对用 DEBUG 模式构建的未优化程序集做基准测试，因为那种结果不可靠。如果你挂着调试器、使用了虚拟化管理程序（HyperV、VMware、VirtualBox），或当前环境存在其他问题，库会打印警告。

在 6 年多的开发过程中，我们遇到过几十种可能毁掉测量结果的不同问题。BenchmarkDotNet 内部包含大量启发式规则、检查、hack 和技巧，帮助提高结果的可靠性。

### 友好

分析性能数据是个费时的活，需要专注、知识和经验。BenchmarkDotNet 会替你完成其中主要的分析工作，并以用户友好的形式呈现结果。

实验结束后，你会得到一张汇总表，里面包含所执行基准测试的大量有用数据。默认情况下它只包含最重要的几列，但这些列可以[轻松自定义](https://benchmarkdotnet.org/articles/configs/columns.html)。列的集合是自适应的，取决于基准测试的定义和测得的数值。例如，如果你把某个基准测试标为[基线](https://benchmarkdotnet.org/articles/features/baselines.html)，就会得到额外的列，帮你把所有基准测试与基线作比较。默认情况下它总会显示 Mean（均值）列；但如果检测到 Mean 与 Median（中位数）差异很大，两列都会呈现。

BenchmarkDotNet 还会尝试找出性能分布中的不寻常特性，并给出友好的提示消息。例如，遇到多峰分布或高离群值时它会给出警告。这时，你可以向上翻看结果，检查每个分布的 ASCII 风格直方图，或者用 `[RPlotExporter]` 生成漂亮的 png 图。

BenchmarkDotNet 不会用数据把你淹没，它只根据你的结果展示必要信息：简单情形下汇总可以保持短小，只有复杂情形才展开。当然，你也可以手动请求任意额外的统计量和可视化。如果你不定制汇总视图，默认展示会尽可能对用户友好。:)

## 进一步了解基准测试

BenchmarkDotNet 并不是一颗银弹，不能神奇地让所有基准测试都变正确、还顺手为你分析测量结果。即使使用了这个库，你仍然应当知道如何设计基准实验，以及如何根据原始数据得出正确结论。如果你想进一步了解基准测试的方法学和良好实践，建议读一读 BenchmarkDotNet 项目负责人 Andrey Akinshin 的书：[《Pro .NET Benchmarking》](https://aakinshin.net/prodotnetbenchmarking/)。这本深入指南会教你正确设计基准测试、测量 .NET 应用的关键性能指标并分析结果。书中给出了几十个案例研究，帮你理解复杂的基准测试话题，避开常见陷阱，掌控测量的准确度，并提升软件性能。

![](articles/a91/images/a91-009.png)

## 欢迎贡献！

BenchmarkDotNet 已经是一个稳定的全功能库，能够在专业水平上开展性能调查。而且它还在不断演进！我们一直在添加新功能，但好点子实在太多了。任何帮助都值得感谢。你可以开发新功能、修 bug、改进文档，或者做其他很酷的事情。

如果你想贡献，请查看[贡献指南](https://benchmarkdotnet.org/articles/contributing/building.html)和 [up-for-grabs](https://github.com/dotnet/BenchmarkDotNet/issues?q=is:open+is:issue+label:up-for-grabs) 议题。如果你有新想法，或者想报告 bug，欢迎[新建议题](https://github.com/dotnet/BenchmarkDotNet/issues/new)。让我们一起打造最好的基准测试工具！

## 行为准则

本项目采用了 [Contributor Covenant](https://www.contributor-covenant.org/) 所定义的行为准则，以明确我们社区中期望的行为。更多信息见 [.NET Foundation 行为准则](https://dotnetfoundation.org/code-of-conduct)。
