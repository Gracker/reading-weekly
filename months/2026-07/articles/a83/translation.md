# 定时器的性能与精度，以及相关的 ASCII 转换

除了经常被基准测试程序调用外，计时函数也经常被 XML/元数据读写器调用，以及需要时间敏感缓存或需要节流昂贵系统调用（网络、菜单更新、某些重绘函数等）的应用调用。因此，返回计时信息的函数应当相对较快是合理的。

* * *

## 系统细节

除 EC2 外，所有测试都在同一台 16 核 2.66Ghz Intel i7 系统上完成。EC2 的确切处理器与时钟速度未知。

### MacOS

```
##Compiler
GCC version 4.2.1 Compatible Apple LLVM 9.1.0 (clang-902.0.39.2)
Compiled for LP64
##Operating System
Kernel OS Version: Darwin Kernel Version 17.6.0: Tue May  8 15:22:16 PDT 2018; root:xnu-4570.61.1~1/RELEASE_X86_64
```

### Ubuntu Linux

```
##Compiler
GCC version 8.0.1 20180414 (experimental) [trunk revision 259383]
Compiled for LP64
##Operating System
Kernel OS Name: Linux
Kernel OS Release: 4.15.0-30-generic
Kernel OS Version: #32-Ubuntu SMP Thu Jul 26 17:42:43 UTC 2018
Kernel OS Machine: x86_64
```

### Suse Linux

```
##Compiler
GCC version 8.1.1 20180719 [gcc-8-branch revision 262874]
Compiled for LP64
##Operating System
Kernel OS Name: Linux
Kernel OS Release: 4.17.13-1-default
Kernel OS Version: #1 SMP PREEMPT Mon Aug 6 21:07:01 UTC 2018 (9079348)
Kernel OS Machine: x86_64
```

### RedHat Enterprise Linux

```
##Compiler
GCC version 4.8.5 20150623 (Red Hat 4.8.5-28)
Compiled for LP64
##Operating System
Kernel OS Name: Linux
Kernel OS Release: 3.10.0-693.el7.x86_64
Kernel OS Version: #1 SMP Thu Jul 6 19:56:57 EDT 2017
Kernel OS Machine: x86_64
```

### Windows10

```
##Compiler
Microsoft VisualC++ version 1912
Compiling for Windows 64 bit
##Operating System
Windows OS Version: 6.2, build 9200
```

### Amazon EC2

```
##Compiler
GCC version 7.3.1 20180303 (Red Hat 7.3.1-5)
Compiled for LP64
##Operating System
Kernel OS Name: Linux
Kernel OS Release: 4.14.62-70.117.amzn2.x86_64
Kernel OS Version: #1 SMP Fri Aug 10 20:14:53 UTC 2018
Kernel OS Machine: x86_64
```

* * *

## 定时器的性能

所有时间以秒为单位。

| function | MacOS | Ubuntu | Suse | RedHat | Windows 10 | EC2 Linux |
| --: | --: | --: | --: | --: | --: | --: |
| clock | 16.72 | 31.83 | 16.27 | 31.81 | 1.08 | 9.23 |
| time | 3.97 | 0.07 | 0.07 | 0.08 | 1.03 | 0.06 |
| gettimeofday | 0.69 | 0.69 | 0.69 | 0.67 | \- | 7.13 |
| getrusage | 15.9 | 32.14 | 17.76 | 34.16 | \- | 11.23 |
| times | 32.22 | 30.27 | 15.62 | 30.23 | \- | 9.57 |
| sysinfo uptime | \- | 28.77 | 12.87 | 27.29 | \- | 8.24 |
| clock_gettime realtime | 0.76 | 0.66 | 0.63 | 0.62 | \- | 7.36 |
| clock_gettime monotonic | 1.46 | 0.65 | 0.65 | 0.68 | \- | 7.43 |
| clock_gettime monotonic_raw | 1.1 | 21.39 | 11.6 | 22.45 | \- | 7.47 |
| clock_gettime process_cputime | 17.07 | 31.92 | 16.01 | 30.73 | \- | 9.22 |
| clock_gettime thread_cputime | 13.56 | 31.6 | 15.78 | 28.8 | \- | 9.04 |
| clock_gettime uptime_raw | 0.98 | \- | \- | \- | \- | \- |
| clock_gettime uptime_approx | 0.44 | \- | \- | \- | \- | \- |
| clock_gettime monotonic_approx | 0.49 | \- | \- | \- | \- | \- |
| clock_gettime_nsec realtime | 0.73 | \- | \- | \- | \- | \- |
| clock_gettime_nsec monotonic | 1.34 | \- | \- | \- | \- | \- |
| clock_gettime_nsec monotonic_raw | 0.92 | \- | \- | \- | \- | \- |
| clock_gettime_nsec process_cputime | 16.77 | \- | \- | \- | \- | \- |
| clock_gettime_nsec thread_cputime | 13.31 | \- | \- | \- | \- | \- |
| clock_gettime_nsec uptime_raw | 0.85 | \- | \- | \- | \- | \- |
| clock_gettime_nsec uptime_approx | 0.36 | \- | \- | \- | \- | \- |
| clock_gettime_nsec monotonic_approx | 0.39 | \- | \- | \- | \- | \- |
| clock_gettime realtime_coarse | \- | 0.17 | 0.16 | 0.16 | \- | 0.14 |
| clock_gettime monotonic_coarse | \- | 0.17 | 0.16 | 0.13 | \- | 0.15 |
| clock_gettime boottime | \- | 22.12 | 11.88 | 21.48 | \- | 7.53 |
| setitimer | 15.81 | 26.27 | 14.4 | 28.03 | \- | 9.86 |
| getitimer | 13.77 | 22.97 | 12.14 | 22.64 | \- | 8.66 |
| mach_absolute_time | 0.41 | \- | \- | \- | \- | \- |
| mach_approximate_time | 0.05 | \- | \- | \- | \- | \- |
| mach_continuous_time | 0.56 | \- | \- | \- | \- | \- |
| mach_continuous_approximate_time | 0.09 | \- | \- | \- | \- | \- |
| GetLocalTime | \- | \- | \- | \- | 1.42 | \- |
| GetSystemTime | \- | \- | \- | \- | 1.02 | \- |
| GetSystemTimeAsFileTime | \- | \- | \- | \- | 0.07 | \- |
| GetTickCount | \- | \- | \- | \- | 0.05 | \- |
| GetTickCount64 | \- | \- | \- | \- | 0.05 | \- |
| GetSystemTimes | \- | \- | \- | \- | 58.17 | \- |
| QueryPerformanceCounter | \- | \- | \- | \- | 0.38 | \- |

-   clock 在除 Windows 外的所有平台上都有点慢，但在 EC2 上更快。
-   time 相当快，但在 MacOS 和 Windows 上可以更好。
-   Windows 只有少数与 Unix/Posix/BSD/Linux 共通的定时器函数——这大幅降低了代码的可移植性。
-   gettimeofday 在 MacOS 和 Linux 上相当不错。
-   Amazon 的 EC2 gettimeofday 比其他平台慢得多。
-   getrusage 和 times 很慢，对于试图获取系统/进程信息的东西来说这是预期的。Windows 的 GetSystemTimes 也一样（但在 VirtualBox 下比原生快 6 倍）。
-   clock_gettime 总体相当快，但 monotonic_raw 和 boottime 在 Linux 上比预期慢。
-   Amazon EC2 减慢了许多 clock_gettime 结果，同时加快了其他一些（可能都使用相同的缓存/内核访问例程）。
-   clock_gettime_nsec 比调用 clock_gettime 稍快，但仅在 MacOS 上可用。
-   MacOS 的 mach 时间函数很快，但因 Apple 弃用告诉你定时器刻度的函数而受限。
-   相同函数在不同 Linux 发行版上性能并不总是相同。不过有一个模式是 Suse 比 Ubuntu 或 RedHat 更快。
-   setitimer 和 getitimer 在 MacOS 和 Linux 上比预期慢。

* * *

## 定时器的精度

所有精度以秒为单位。

| function | MacOS | Ubuntu | Suse | RedHat | Win10 VBox | Win10 Native | EC2 Linux |
| --: | --: | --: | --: | --: | --: | --: | --: |
| clock | 1.27E-06 | 1.55E-06 | 1.01E-06 | 1.00E-02 | 1.00E-03 | 1.00E-03 | 1.00e-06 |
| time | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| gettimeofday | 1.00E-06 | 1.00E-06 | 1.00E-06 | 1.00E-06 | \- | \- | 1.06e-06 |
| getrusage | 1.00E-06 | 1.00E-06 | 1.36E-06 | 1.59E-06 | \- | \- | 1.01e-06 |
| times | 1.00E-06 | 1.00E-06 | 1.00E-06 | 1.00E-06 | \- | \- | 1.00e-06 |
| sysinfo uptime | \- | 1.0 | 1.0 | 1.0 | \- | \- | 1.0 |
| clock_gettime realtime | 1.03E-06 | 2.38E-07 | 2.38E-07 | 2.38E-07 | \- | \- | 3.85e-07 |
| clock_gettime monotonic | 1.01E-06 | 3.76E-08 | 3.69E-08 | 1.62E-06 | \- | \- | 3.81e-07 |
| clock_gettime monotonic_raw | 9.29E-08 | 1.02E-06 | 6E-07 | 1.06E-06 | \- | \- | 3.75e-07 |
| clock_gettime process_cputime | 1.23E-06 | 1.55E-06 | 7.8E-07 | 1.49E-06 | \- | \- | 4.65e-07 |
| clock_gettime thread_cputime | 6.16E-07 | 1.50E-06 | 7.50E-07 | 1.38E-06 | \- | \- | 4.55e-07 |
| clock_gettime uptime_raw | 5.46E-08 | \- | \- | \- | \- | \- | \- |
| clock_gettime uptime_approx | 1.45E-04 | \- | \- | \- | \- | \- | \- |
| clock_gettime monotonic_approx | 1.37E-04 | \- | \- | \- | \- | \- | \- |
| clock_gettime_nsec realtime | 1.00E-06 | \- | \- | \- | \- | \- | \- |
| clock_gettime_nsec monotonic | 1.00E-06 | \- | \- | \- | \- | \- | \- |
| clock_gettime_nsec monotonic_raw | 5.32E-08 | \- | \- | \- | \- | \- | \- |
| clock_gettime_nsec process_cputime | 1.29E-06 | \- | \- | \- | \- | \- | \- |
| clock_gettime_nsec thread_cputime | 6.44E-07 | \- | \- | \- | \- | \- | \- |
| clock_gettime_nsec uptime_raw | 4.71E-08 | \- | \- | \- | \- | \- | \- |
| clock_gettime_nsec uptime_approx | 1.08E-04 | \- | \- | \- | \- | \- | \- |
| clock_gettime_nsec monotonic_approx | 3.33E-05 | \- | \- | \- | \- | \- | \- |
| clock_gettime realtime_coarse | \- | 5.77E-03 | 6.08E-03 | 2.71E-03 | \- | \- | 4.00e-03 |
| clock_gettime monotonic_coarse | \- | 4.99E-03 | 4.86E-03 | 2.84E-03 | \- | \- | 4.00e-03 |
| clock_gettime boottime | \- | 1.04E-06 | 5.84E-07 | 1.05E-06 | \- | \- | 3.83e-07 |
| mach_absolute_time | 3.11E-08 | \- | \- | \- | \- | \- | \- |
| mach_approximate_time | 6.01E-05 | \- | \- | \- | \- | \- | \- |
| mach_continuous_time | 3.81E-08 | \- | \- | \- | \- | \- | \- |
| mach_continuous_approximate_time | 4.56E-05 | \- | \- | \- | \- | \- | \- |
| GetLocalTime | \- | \- | \- | \- | 1.67E-02 | 1.00e-03 | \- |
| GetSystemTime | \- | \- | \- | \- | 1.76E-02 | 1.00e-03 | \- |
| GetSystemTimeAsFileTime | \- | \- | \- | \- | 1.0 | 1.00E-03 | \- |
| GetTickCount | \- | \- | \- | \- | 2.00E-02 | 1.57E-02 | \- |
| GetTickCount64 | \- | \- | \- | \- | 2.06E-02 | 1.55E-02 | \- |
| GetSystemTimes | \- | \- | \- | \- | 1.66E-02 | 2.07E-02 | \- |
| QueryPerformanceCounter | \- | \- | \- | \- | 1.01E-07 | 3.95E-07 | \- |

-   Windows：只有一个定时器精度优于毫秒（QueryPerformanceCounter），即便如此也只有 100 纳秒精度！大多数定时器只有 1 秒或 20 毫秒精度。啊，但那是在 VirtualBox 下运行时。原生运行时，精度有些不同：GetLocalTime 现在是毫秒精度，GetSystemTimeAsFileTime 也是！VirtualBox 环境改变了某些函数的精度。但不知为何 QueryPerformanceCounter 在 VM 外运行反而更慢！？
-   MacOS：大量毫秒级精度定时器，有些低至 50 纳秒，不错！
-   Linux：总体不错。
-   RedHat：你的 clock 函数怎么了？它应该是微秒精度，而不是 10 毫秒。
-   Amazon 的 EC2 定时器精度与其他 Linux 发行版相当，尽管上面看到函数调用很慢。

* * *

## 时间值的 ASCII 转换

所有时间以秒为单位。

| function | MacOS | Ubuntu | Suse | RedHat | Windows 10 | EC2 Linux |
| --: | --: | --: | --: | --: | --: | --: |
| asctime | 21.9 | 10.53 | 10.85 | 11.88 | 1.41 | 7.85 |
| ctime | 29 | 102.46 | 94.46 | 126.14 | 4.01 | 28.47 |
| strftime | 21.16 | 8.35 | 8.19 | 7.86 | 10.44 | 4.63 |
| diffftime | 0.1 | 0.02 | 0.02 | 0.03 | 0.07 | 0.02 |
| localtime | 5.89 | 80.41 | 71.61 | 105.38 | 3.08 | 19.27 |
| gmtime | 2.66 | 1.18 | 1.28 | 1.27 | 1.43 | 0.74 |
| mktime | 157.62 | 80.92 | 73.87 | 111.42 | 6.11 | 20.31 |
| time2posix | 4.15 | \- | \- | \- | \- | \- |
| posix2time | 4.12 | \- | \- | \- | \- | \- |
| timegm | 194.21 | 1.84 | 2.53 | 1.83 | \- | 1.51 |
| timelocal | 155.54 | 80.8 | 73.7 | 104.62 | \- | 20.53 |
| asctime_r | 21.58 | 10.32 | 10.1 | 11.94 | \- | 7.74 |
| ctime_r | 28.19 | 12.77 | 12.52 | 14.05 | \- | 13.74 |
| localtime_r | 5.65 | 2.25 | 2.29 | 2.13 | \- | 4.72 |
| gmtime_r | 2.48 | 1.17 | 1.29 | 1.14 | \- | 0.75 |

-   asctime 和 ctime 在 MacOS 和 Linux 上可以更快。
-   strftime 在 MacOS 上可以更好。
-   difftime 很快，符合预期。
-   localtime 在 Linux 上可以快得多。
-   mktime 在 MacOS 和 Linux 上需要优化。
-   timegm——哇，在 MacOS 上太慢了。
-   timelocal——MacOS 和 Linux 可以更快。
-   Windows 似乎花了最多时间优化其时间转换例程。
-   EC2 Linux 在大多数函数上与其他 Linux 发行版相比表现不错，但仍可稍作改进。

👍 0 👎 0

## 评论

Oldest first

-   -   Newest first
    -   Oldest first

请 [register](https://gitlab.com/users/sign_up?redirect_to_referer=yes) 或 [sign in](https://gitlab.com/users/sign_in?redirect_to_referer=yes) 以添加评论。
