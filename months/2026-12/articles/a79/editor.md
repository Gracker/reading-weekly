截图说明

文内 21 张图来自作者的 Android 16 三星 SM-S9210、adb 会话，以及电脑上的 Android Studio、jadx-gui 和 cs.android.com 页面，正文说的文件名、日志行、反编译结果与图对得上，下面逐张交代图里有什么，以及正文没有展开的部分。

图 1 是云闪付、个人所得税、中国移动三个 App 在三星应用商店「评分和评论」页的截图拼接，评论日期从 2025 年 11 月跨到 2026 年 8 月，机型有 Galaxy S23 Ultra、S24 Plus、S25 Plus、W23、Z Fold5 等。作者写「几个月内至少有几百条关于闪退的差评」，没有给出统计方法和取样范围，这个数字只能当作者的观察。评论里用户多把闪退归到 App 或三星机型上。

图 2 到图 4 是 Android Studio 的 Logcat 窗口。图 2 设备栏写「samsung SM-S9210（R…）Android 16」，包名过滤 com.MobileTicket，日志暂停在「Logcat is paused」，那时只是些窗口过渡日志。图 3 放开后出现 2026-08-11 22:27:01.901 一带的 system_server、SurfaceFlinger 日志。图 4 搜 pid 1760，能看到 system_server 那句「Killing PhantomProcessRecord {c4b77f2 1815:1760:com.MobileTicket/u0a295}: Trimming phantom processes」，意思是正在按上限裁剪幻影进程；紧跟着两行 cgroup 写入失败（No such file or directory）。设备栏里的序列号是作者原文截图自带的。

图 5 到图 9 是 adb shell 和 run-as 的输出。图 5 是 `ps -A | grep top`，几十个 top 进程父 pid 都是 2588（system_server），uid 1000。图 6 很短，是 `cat /proc/31605/cmdline | tr` 的输出，只有 `top -b -n 1`。图 7、图 8 是用 run-as 一个 debuggable App 读 /proc/<pid>/maps，再筛 /apex 下的 jar，能看到 framework-connectivity、framework-wifi、apache-xml 等模块的路径。图 9 先列出进程，再 `cd /apex/com.samsung.android.shell/javalib` 并 `ls`，得到 framework-samsung-shell.jar 和 service-samsung-shell.jar。

图 10、图 12 到图 19、图 21 是 jadx-gui 打开 service-samsung-shell_oneui8.jar 及其 8.5 版本的反编译界面，右侧标签栏和菜单是工具界面，不属于论证内容。图 10 是 IpmAntiAgingController.getCpuUsage 的开头，正文那段 Java 代码就是它。图 11 是在设备上直接跑 `top -b -n 1` 的输出，表头列序为 PID、USER、PR、NI、VIRT、RES、SHR、S、[%CPU]、%MEM、TIME+、ARGS，第 9 列是 %CPU、第 10 列是 %MEM，对应正文 BUG 1 里 `split(" +")[9]` 应为 `[8]` 的说法。图 12 是 ActivityStarter 里的 `getSystemService("PkgPredictorService")` 和 `secIpmManager.dexFilePreload(...)`；图 13 是 SecIpmManagerServiceImpl.dexFilePreload 调用 `mIpmAntiAgingController.appTouchDownEvent(app)`；图 14 是 appTouchDownEvent 发 what=41 的消息、handleMessageEvent 里转 handleAppBoostTask；图 15 是 handleAppInstallFinish 和 handleAppBoostTask 都调 isSystemBusy()；图 16 是 getAvailRomSize 和 isSystemBusy 的源码，与正文第二段代码一致；图 17 是构造函数里的常量，APPBOOST_AVAILABLE_ROM_SIZE = 3L、MP_CPU_LIMITATION = 1.0d；图 18 是 `isChina = "CHINA".equalsIgnoreCase(SemSystemProperties.getCountryCode())`；图 19 是 initIpm 里 `if (isChina)` 才 new IpmAntiAgingController；图 20 是 cs.android.com 上 android-16.0.0_r4 PhantomProcessList.java 第 425 到 439 行，与正文 Collections.sort 那段一致。

文中的条件和边界

复现要同时满足：大陆版系统（isChina 为真）、开发者选项里没勾「禁用子进程限制」、可用存储降到 3GB 附近或以下、冷启动约 32 次且间隔约 5 分钟（间隔可以靠改系统时间缩短）。作者写「小于 3GB」，代码判断是 `getAvailRomSize() <= 3`，两处差一个等号，以图 17 的常量和图 16 的 `<=` 为准。作者说被结束的 App 不算崩溃，所以 APM 收不到；这条与图 4 的日志和 PhantomProcessList 的 kill 逻辑一致，但作者没提供崩溃率或上报数据的统计。

One UI 8.5 的说明有范围限制：作者只在一部 8.5 设备上导出了 service-samsung-shell_oneui8.5.jar，看到 getCpuUsage 改成用 getCpuTime/getTotalCpuTime 走 proc 取占用率（图 21 只有方法开头），因此写「已在 One UI 8.5 修复」。该模块属于 apex，作者也提醒更低的 One UI 版本可能单独收到 OTA，文中没有逐个版本核实。

给用户的处理办法（3GB 以上再重启）是作者按机制给的建议，没有给出对照测试；作者也写明还没研究 IPM 服务本身的用途，以及「首次分析」是自己掌握不到其它公开分析的说法。
