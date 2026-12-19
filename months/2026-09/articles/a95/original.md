# 系统启动慢？深入Bootchart原理剖析与抓取实战

开机启动相关的详细信息，一般都是可以通过logcat中查看boot_progress相关查看，这种方式查看相对不那么方便，毕竟开机过程中涉及的进程较多，要查看也较多，而且还经常需要查看代码才可以对应起来，但有另一种方式可以通过看bootchart方式更加直观

## 背景：

开机启动相关的详细信息，一般都是可以通过logcat中查看boot_progress相关查看，这种方式查看相对不那么方便，毕竟开机过程中涉及的进程较多，要查看也较多，而且还经常需要查看代码才可以对应起来，但有另一种方式可以通过看bootchart方式更加直观，这种方法一般是在Perfetto和systrace没有出现前的首先开机分析测试工具。

## bootchart原理剖析

Bootchart 是一个用于分析 Linux/Android 系统启动过程的性能可视化工具。它的核心原理可以概括为：在系统启动早期启动一个轻量级采样器，周期性地采集 CPU、磁盘 I/O 和进程状态等系统信息，并将这些时间序列数据记录下来，最后通过绘图工具生成直观的图表。

### Bootchart 的工作分为三个阶段：

**数据采集：**

在系统启动早期（init 阶段），启动一个采样器（可以是独立守护进程，也可以是 init 内置功能），按固定频率读取 /proc 文件系统中的关键信息。

1. 采集内容 采样器周期性地读取以下 /proc 文件：

/proc/stat：CPU 时间统计，包括每个核心的用户态、系统态、空闲、iowait 等累计值，以及中断、上下文切换次数。

/proc/[pid]/stat：每个进程的 PID、父进程 ID、启动时间、CPU 时间（用户态和内核态）、进程状态等。

/proc/diskstats：块设备的读写扇区数、耗时等 I/O 统计。

/proc/meminfo 等（可选）：内存信息、系统运行时间等。

2. 采样机制

   频率：通常每 100ms～1s 采样一次，可在编译或运行时配置。

数据特性：/proc 中的 CPU 时间字段是自系统启动以来的累计值，因此采样得到的是连续的时间序列快照。

3. 启动时机与触发条件

   早期启动：在 init 进程启动后不久，通过解析 init.rc 脚本或内置命令启动采样器。

触发开关：检查 /data/bootchart/enabled 文件是否存在。若存在则启动采样，否则不启动（避免无谓开销）。该文件在 /data 分区挂载后即可被访问。

**日志记录：**   

采样数据被写入一组日志文件（通常存放在内存文件系统或 /data 分区），启动完成后转储到持久存储。

proc_stat.log：每次采样的 /proc/stat 内容。

proc_ps.log：每次采样的所有进程状态。

proc_diskstats.log：每次采样的磁盘 I/O 统计。

**图表生成：**

使用 pybootchartgui 等工具解析日志，计算各时间段内的系统状态，并渲染成 PNG/SVG 图表。

## bootchart源码剖析

init.rc中启动

```text
on early-init
    # Allow bootchart to capture from the beginning of second-stage init.
    mkdir /dev/bootchart 0755 root root
    bootchart start
```

这里的bootchart是一个内置的方法 system/core/init/builtins.cpp

```cpp
// Builtin-function-map start
const BuiltinFunctionMap& GetBuiltinFunctionMap() {
    constexpr std::size_t kMax = std::numeric_limits<std::size_t>::max();
    // clang-format off
    static const BuiltinFunctionMap builtin_functions = {
        {"bootchart",               {1,     1,    {false,  do_bootchart}}},
```

解析rc后，调用do_bootchart方法 system/core/init/bootchart.cpp

```cpp
Result<void> do_bootchart(const BuiltinArguments& args) {
    if (args[1] == "start") return do_bootchart_start();
    return do_bootchart_stop();
}

static Result<void> do_bootchart_start() {
    // We don't care about the content, but we do care that /data/bootchart/enabled actually exists.
    std::string start;
    //这里会等待data分区的
    if (!android::base::ReadFileToString("/data/bootchart/enabled", &start)) {
        LOG(VERBOSE) << "Not bootcharting";
        return {};
    }
//开始正式抓取，是拉起一个新的线程
    g_bootcharting_thread = new std::thread(bootchart_thread_main);
    return {};
}
```

下面就到达最核心的部分，不断抓取相关proc的数据，然后写入到log文件中

```cpp
static void bootchart_thread_main() {
  LOG(INFO) << "Bootcharting started";
  //打开相关log文件
  // Open log files.
  auto stat_log = fopen_unique("/data/bootchart/proc_stat.log", "we");
  if (!stat_log) return;
  auto proc_log = fopen_unique("/data/bootchart/proc_ps.log", "we");
  if (!proc_log) return;
  auto disk_log = fopen_unique("/data/bootchart/proc_diskstats.log", "we");
  if (!disk_log) return;

  log_header();
//延时,控制一下频率
  while (true) {
    {
      std::unique_lock<std::mutex> lock(g_bootcharting_finished_mutex);
      g_bootcharting_finished_cv.wait_for(lock, 200ms);
      if (g_bootcharting_finished) break;
    }
//读取数据写入
    log_file(&*stat_log, "/proc/stat");
    log_file(&*disk_log, "/proc/diskstats");
    log_processes(&*proc_log);
  }

  LOG(INFO) << "Bootcharting finished";
}
```

## 实战使用部分-ubuntu上相关方法

**步骤1：**

```bash
adb shell touch /data/bootchart/enabled
```

然后重启设备 重启后就会在对应的data/bootchart目录有如下文件![](articles/a95/images/a95-001.png)这些日志文件其实就是bootchart绘制图片的基础，下面这些步骤其实就是对这log转换成图表。

**步骤2：**

安装相关的bootchart的库

```bash
test@test:~/demos$ git clone https://gitee.com/wasdzy/bootchart
Cloning into 'bootchart'...
remote: Enumerating objects: 2614, done.
remote: Counting objects: 100% (2614/2614), done.
remote: Compressing objects: 100% (956/956), done.
Receiving objects:  43% (1125/2614), 868.00 KiB | 561.00 KiB/s
remote: Total 2614 (delta 1620), reused 2614 (delta 1620), pack-reused 0
Receiving objects: 100% (2614/2614), 1.85 MiB | 767.00 KiB/s, done.
Resolving deltas: 100% (1620/1620), done.
```

再进行编译

```bash
test@test:~/demos$ cd bootchart/
test@test:~/demos/bootchart$ make
```

可以看到已经编译出来了pybootchartgui.py文件![](articles/a95/images/a95-002.png)再进行安装

```bash
test@test:~/demos/bootchart$ sudo make install
[sudo] password for test: 
install -d /usr/lib/python3.8/site-packages/pybootchartgui
cp pybootchartgui/*.py /usr/lib/python3.8/site-packages/pybootchartgui
install -D -m 755 pybootchartgui.py /usr/bin/pybootchartgui
[ -z "" ] && ( cd /usr/lib/python3.8/site-packages/pybootchartgui ; \
 python3 /usr/lib/python3.8/py_compile.py *.py ; \
 PYTHONOPTIMIZE=1 python3 /usr/lib/python3.8/py_compile.py *.py ); :
install -d /lib/bootchart/tmpfs
install -m 755 -D bootchartd /sbin/bootchartd
install -m 644 -D bootchartd.conf /etc/bootchartd.conf
install -m 755 -D bootchart-collector /lib/bootchart/bootchart-collector
mkdir -p /lib/systemd/system
install -m 0644 bootchart2.service \
       bootchart2-done.service \
       bootchart2-done.timer \
       /lib/systemd/system
install -m 644 -D README /usr/share/docs/bootchart/README
install -m 644 -D README.pybootchart /usr/share/docs/bootchart/README.pybootchart
mkdir -p /usr/share/man/man1
gzip -c bootchart2.1 > /usr/share/man/man1/bootchart2.1.gz
gzip -c bootchartd.1 > /usr/share/man/man1/bootchartd.1.gz
gzip -c pybootchartgui.1 > /usr/share/man/man1/pybootchartgui.1.gz
```

**步骤3：**

执行aosp自带的grab-bootchart.sh

```bash
test@test:~/disk2/aosp14$ ./system/core/init/grab-bootchart.sh 
adb server version (41) doesn't match this client (39); killing...

* daemon started successfully
Traceback (most recent call last):
  File "/usr/bin/pybootchartgui", line 20, in <module>
    from pybootchartgui.main import main
ModuleNotFoundError: No module named '
pybootchartgui'
gio: file:///home/test/disk2/aosp14/bootchart.png: Error when getting information for file "/home/test/disk2/aosp14/bootchart.png": No such file or directory
Clean up /tmp/android-bootchart/ and ./bootchart.png when done
```

发现还是会传递报错找不到,干脆直接依赖编译出来的 手动修改init/grab-bootchart.sh文件

```diff
diff --git a/init/grab-bootchart.sh b/init/grab-bootchart.sh
index 2c56698a1..37c5a4eeb 100755
--- a/init/grab-bootchart.sh
+++ b/init/grab-bootchart.sh
@@ -17,6 +17,7 @@ for f in $FILES; do
     adb "${@}" pull $LOGROOT/$f $TMPDIR/$f 2>&1 > /dev/null
 done
 (cd $TMPDIR && tar -czf $TARBALL $FILES)
-pybootchartgui ${TMPDIR}/${TARBALL}
+#pybootchartgui ${TMPDIR}/${TARBALL}
+~/demos/bootchart/pybootchartgui.py ${TMPDIR}/${TARBALL}
 xdg-open ${TARBALL%.tgz}.png
 echo "Clean up ${TMPDIR}/ and ./${TARBALL%.tgz}.png when done"
```

最重要就是把pybootchartgui直接变成~/demos/bootchart/pybootchartgui.py 再执行

```bash
test@test:~/disk2/aosp14$ ./system/core/init/grab-bootchart.sh
parsing '/tmp/android-bootchart/bootchart.tgz'
parsing 'header'
parsing 'proc_stat.log'
parsing 'proc_ps.log'
parsing 'proc_diskstats.log'
merged 0 logger processes
pruned 66 process, 0 exploders, 17 threads, and 0 runs
bootchart written to 'bootchart.png'
Clean up /tmp/android-bootchart/ and ./bootchart.png when done
```

注意如果有的机器有ImportError: No module named cairo报错，则需要sudo apt-get install python-cairo 执行后自动就打开了表格图：![](articles/a95/images/a95-003.png)

## windows上相关方法

上面是对于ubuntu系统上，也可以windows上使用，因为上面说过本质其实就是data/bootchart下面日志进行解析生成png 这里可以把日志打包，然后bootchart解析。 adb shell进入设备对日志进行打包：

```bash
emulator_x86_64:/data/bootchart #  tar -czvf bcl.tar.gz *log
proc_diskstats.log
proc_ps.log
proc_stat.log
```

打包好成了 bcl.tar.gz文件，再进行导出用bootchart.jar进行解析生成图片 bootchart.jar下载地址： https://share.weiyun.com/NdM2ZE4F

接下来在导出日志进行解析

```bash
test@test:~/Downloads$ adb pull /data/bootchart/bcl.tar.gz .
test@test:~/Downloads$ java -jar bootchart.jar bcl.tar.gz 
Parsing bcl.tar.gz
Wrote image: ./bcl.png
```

![](articles/a95/images/a95-004.png) 在这里插入图片描述

## bootchart前后对比法：

上面通过图形绘制绘制出开机启动的时间后，可以通过图形大概看出时间点，但是明显图形时间坐标不够精确，那么优化前后有没有什么方法可以可以精确对比出两次优化时间呢？这个android其实也是有自带相关的工具

具体可以参考如下py文件： system/core/init/compare-bootcharts.py

具体原理可以看这个脚本，就是对比相关主要进程的log的time
![](articles/a95/images/a95-005.png) 在这里插入图片描述

具体的使用对比方式： log文件打包成bootchart.tgz![](articles/a95/images/a95-006.png)![](articles/a95/images/a95-007.png)然后使用如下命令：

```bash
test@test:~/Downloads$ ~/disk2/aosp14/system/core/init/compare-bootcharts.py bcl1 bcl
process: baseline experiment (delta)
 - Unit is ms (a jiffy is 9 ms on the system)
------------------------------------
/system/bin/surfaceflinger: 6561 5628 (-933)
/system/bin/bootanimation: 7104 6104 (-1000)
zygote64: 6361 5438 (-923)
zygote: 6361 5447 (-914)
system_server: 17428 15723 (-1704)
bootanimation ends at: 31809 30142 (-1666)
```

上面就有对比出相关surfaceflinger，bootanimation，system_server时间等

更多性能优化vip干货独享知识讨论，面试题讨论，及面试定制指导上岸fw工程师服务，课程优惠购买成为vip学员进入vip群，积极讨论各种行业难点痛点疑难问题，答疑服务等。

请联系马哥微信：



[Android Framework开发rom实战合集课表/车载车机手机高级系统开发工程必会技能](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484186&idx=1&sn=328a6efaf16b78b1029b3595be03268b&scene=21#wechat_redirect)

[重大消息：Hal+perfetto-systrace+SurfaceFlinger合集新专题发布](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247484600&idx=1&sn=93e94d1d122e2064dab0e9c80a538559&scene=21#wechat_redirect)

[重大消息：ShellTransition项目实战专题aosp15版本首发优惠获取](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247488639&idx=1&sn=4087a02af36442176c621451011b67fe&scene=21#wechat_redirect)

[开学第一课：安卓音频框架Audio子系统实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247491623&idx=1&sn=02024a0adb7cec35f176dd6c70dd44f8&scene=21#wechat_redirect)

[2026第一课：安卓14-1车机手机三分屏实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247493265&idx=1&sn=ab2702442f609b7517443e144f4e9240&scene=21#wechat_redirect)
