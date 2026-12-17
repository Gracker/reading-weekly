# FlameScope

![FlameScope](articles/a90/images/a90-001.png)

![Gitter](articles/a90/images/a90-002.svg) ![TravisCI](articles/a90/images/a90-001.png) ![NetflixOSS Lifecycle](articles/a90/images/a90-003.svg) ![License](articles/a90/images/a90-004.svg)

FlameScope 是一个可视化工具，可以把不同的时间范围当作火焰图（Flame Graphs）来探索，从而快速分析扰动、方差、单线程执行等性能问题。

FlameScope 首先把输入数据展示成一张可交互的亚秒偏移热图（subsecond-offset heat map），从而显现数据中的模式。接着你可以选择一个时间范围，在不同的模式上高亮显示，并只为这个时间范围生成一张火焰图。

## 免责声明

FlameScope 仍处于早期开发阶段，并且一直在变化，因此出现 bug 和问题是意料之中的。我们依靠你的支持来发现并报告它们！

## 安装 / 使用说明

最快的上手方式是运行预构建好的客户端包：

```shell
$ git clone https://github.com/Netflix/flamescope
$ cd flamescope
$ pip install -r requirements.txt
$ python run.py
```

（假定使用 python3，python2 *也许* 能跑）

然后浏览 [http://127.0.0.1:5000/](http://127.0.0.1:5000/)，就可以开始探索 `examples` 目录中的剖析数据了。你可以把自己用 Linux `perf` 采集的新剖析文件加到该目录。下面是以 49 Hz 采集 120 秒通用 CPU 剖析的说明：

```shell
$ sudo perf record -F 49 -a -g -- sleep 120
$ sudo perf script --header > stacks.myproductionapp.2018-03-30_01
$ gzip stacks.myproductionapp.2018-03-30_01	# optional
```

如果你在剖析 C++ 代码，可能希望把调用栈通过 `c++filt` 管道处理一下，以获得可读的帧名。

对于某些运行时，要正确取得调用栈还需要额外步骤，具体取决于运行时。例如我们之前曾在 [Java in Flames](https://medium.com/netflix-techblog/java-in-flames-e763b3d32166) 中发布过 Java 的步骤：java 需要带 -XX:+PreserveFramePointer 选项运行，并且必须在 `perf record` 之后立刻运行 [perf-map-agent](https://github.com/jvm-profiling-tools/perf-map-agent)，把 JIT 符号表转储到 /tmp 下。

FlameScope 可以可视化任何包含调用栈的 Linux `perf script` 输出，包括缺页、上下文切换以及其他事件。相关文档见下面的「参考资料」一节。

FlameScope 由两个主要部分组成：Python 后端和 React 客户端界面。发行版本中后端自带了预构建的客户端包，因此最快上手的方式就是前面说的：装好 Python 依赖并启动应用。

虽然并非必需，但我们**强烈**建议使用 [virtualenv](https://github.com/pypa/virtualenv) 隔离 Python 环境。

默认情况下，FlameScope 会从 `examples` 目录加载文件列表，其中包含两个剖析示例。

## 配置选项

FlameScope 的配置文件位于 `app/config.py`。

```python
DEBUG = True # run the web server in debug mode
PROFILE_DIR = 'examples' # path where flamescope will look for profiles
HOST = '127.0.0.1' # web server host
PORT = 5000 # web server port
JSONIFY_PRETTYPRINT_REGULAR = False # pretty print api json responses
```

## 从源码构建客户端

要从源码构建客户端应用，必须先安装以下命令行工具：

-   [Node.js/Npm](https://nodejs.org/en/download/)

装好这些工具后，就可以安装项目依赖并生成构建：

```shell
$ npm install
$ npm run webpack
```

`npm run webpack` 命令会在 `app/public` 下生成新的构建产物。该目录由 Python Web 服务器对外提供。

Webpack 也可以监听文件变化并在变化时重新编译。要构建并启动 _watch_ 任务，请运行：

```shell
$ npm run webpack-watch
```

## 构建 Docker 镜像

FlameScope 提供 Dockerfile 用于构建 Docker 镜像：

```shell
$ cd flamescope
$ docker build -t flamescope .
```

容器要求把剖析文件以 bind-mount 方式挂载到 `/profiles`，并监听 5000 端口。要查看 `/tmp/profiles` 中的剖析文件，用下面的命令启动容器：

```
$ docker run --rm -it -v /tmp/profiles:/profiles:ro -p 5000:5000 flamescope
```

然后访问 [http://127.0.0.1:5000](http://127.0.0.1:5000/) 即可使用 FlameScope。

## 参考资料

-   [FlameScope 介绍（视频）](https://www.youtube.com/watch?v=cFuI8SAAvJg)
-   [FlameScope 示例（视频）](https://www.youtube.com/watch?v=gRawd7CO-Q8)
-   [Flame Graphs](http://www.brendangregg.com/flamegraphs.html)
-   [Java in Flames](https://medium.com/netflix-techblog/java-in-flames-e763b3d32166)
-   [亚秒偏移热图](http://www.brendangregg.com/HeatMaps/subsecondoffset.html)
-   [Linux perf 内核文档](https://github.com/torvalds/linux/tree/master/tools/perf/Documentation)
-   [Linux perf wiki](https://perf.wiki.kernel.org/index.php/Main_Page)
-   [Linux perf 示例](http://www.brendangregg.com/perf.html)
