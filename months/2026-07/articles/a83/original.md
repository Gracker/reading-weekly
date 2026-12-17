# Performance and Precision of Timers, and related ASCII conversions

In addition to being called often by benchmark programs, timing functions are often called a lot by XML/metadata readers and writers, and applications that need a time sensitive cache or to throttle expensive system calls (network, menu updates, some redraw functions, etc.). So it makes sense that functions which return timing information should be relatively fast.

* * *

## System Specifics

All tests except EC2 were done on the same 16 core 2.66Ghz Intel i7 system. EC2 exact processor and clockspeed are unknown.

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

## Performance of Timers

All times are in seconds.

| function | MacOS | Ubuntu | Suse | RedHat | Windows 10 | EC2 Linux |
| --: | --: | --: | --: | --: | --: | --: |
| clock | 16.72 | 31.83 | 16.27 | 31.81 | 1.08 | 9.23 |
| time | 3.97 | 0.07 | 0.07 | 0.08 | 1.03 | 0.06 |
| gettimeofday | 0.69 | 0.69 | 0.69 | 0.67 | \- | 7.13 |
| getrusage | 15.9 | 32.14 | 17.76 | 34.16 | \- | 11.23 |
| times | 32.22 | 30.27 | 15.62 | 30.23 | \- | 9.57 |
| sysinfo uptime | \- | 28.77 | 12.87 | 27.29 | \- | 8.24 |
| clock\_gettime realtime | 0.76 | 0.66 | 0.63 | 0.62 | \- | 7.36 |
| clock\_gettime monotonic | 1.46 | 0.65 | 0.65 | 0.68 | \- | 7.43 |
| clock\_gettime monotonic\_raw | 1.1 | 21.39 | 11.6 | 22.45 | \- | 7.47 |
| clock\_gettime process\_cputime | 17.07 | 31.92 | 16.01 | 30.73 | \- | 9.22 |
| clock\_gettime thread\_cputime | 13.56 | 31.6 | 15.78 | 28.8 | \- | 9.04 |
| clock\_gettime uptime\_raw | 0.98 | \- | \- | \- | \- | \- |
| clock\_gettime uptime\_approx | 0.44 | \- | \- | \- | \- | \- |
| clock\_gettime monotonic\_approx | 0.49 | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec realtime | 0.73 | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec monotonic | 1.34 | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec monotonic\_raw | 0.92 | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec process\_cputime | 16.77 | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec thread\_cputime | 13.31 | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec uptime\_raw | 0.85 | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec uptime\_approx | 0.36 | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec monotonic\_approx | 0.39 | \- | \- | \- | \- | \- |
| clock\_gettime realtime\_coarse | \- | 0.17 | 0.16 | 0.16 | \- | 0.14 |
| clock\_gettime monotonic\_coarse | \- | 0.17 | 0.16 | 0.13 | \- | 0.15 |
| clock\_gettime boottime | \- | 22.12 | 11.88 | 21.48 | \- | 7.53 |
| setitimer | 15.81 | 26.27 | 14.4 | 28.03 | \- | 9.86 |
| getitimer | 13.77 | 22.97 | 12.14 | 22.64 | \- | 8.66 |
| mach\_absolute\_time | 0.41 | \- | \- | \- | \- | \- |
| mach\_approximate\_time | 0.05 | \- | \- | \- | \- | \- |
| mach\_continuous\_time | 0.56 | \- | \- | \- | \- | \- |
| mach\_continuous\_approximate\_time | 0.09 | \- | \- | \- | \- | \- |
| GetLocalTime | \- | \- | \- | \- | 1.42 | \- |
| GetSystemTime | \- | \- | \- | \- | 1.02 | \- |
| GetSystemTimeAsFileTime | \- | \- | \- | \- | 0.07 | \- |
| GetTickCount | \- | \- | \- | \- | 0.05 | \- |
| GetTickCount64 | \- | \- | \- | \- | 0.05 | \- |
| GetSystemTimes | \- | \- | \- | \- | 58.17 | \- |
| QueryPerformanceCounter | \- | \- | \- | \- | 0.38 | \- |

-   clock is kind of slow on everything except Windows, but faster on EC2.
-   time is fairly fast, but could be better on MacOS and Windows.
-   Windows only has a few timer functions in common with Unix/Posix/BSD/Linux - this reduces portability of code quite a bit.
-   gettimeofday is pretty good on MacOS and Linux.
-   Amazon's EC2 gettimeofday is much slower than other platforms.
-   getrusage and times are slow, which is expected for something trying to get system/process info. The same goes for Windows' GetSystemTimes (but it is faster by 6X under VirtualBox than it is natively).
-   clock\_gettime is fairly fast overall, but monotonic\_raw and boottime are slower than expected on Linux.
-   Amazon EC2 slows down many of the clock\_gettime results, while speeding up others (probably all using the same cache/kernel access routines).
-   clock\_gettime\_nsec is slightly faster than calling clock\_gettime, but only available on MacOS.
-   MacOS's mach time functions are fast, but crippled by Apple deprecating the functions that tell you the timer scale.
-   The same functions are not always the same performance across Linux distributions. Though there is a pattern of Suse being faster than Ubuntu or RedHat.
-   setitimer and getitimer are slower than expected on MacOS and Linux.

* * *

## Precision of Timers

All precisions are in seconds.

| function | MacOS | Ubuntu | Suse | RedHat | Win10 VBox | Win10 Native | EC2 Linux |
| --: | --: | --: | --: | --: | --: | --: | --: |
| clock | 1.27E-06 | 1.55E-06 | 1.01E-06 | 1.00E-02 | 1.00E-03 | 1.00E-03 | 1.00e-06 |
| time | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| gettimeofday | 1.00E-06 | 1.00E-06 | 1.00E-06 | 1.00E-06 | \- | \- | 1.06e-06 |
| getrusage | 1.00E-06 | 1.00E-06 | 1.36E-06 | 1.59E-06 | \- | \- | 1.01e-06 |
| times | 1.00E-06 | 1.00E-06 | 1.00E-06 | 1.00E-06 | \- | \- | 1.00e-06 |
| sysinfo uptime | \- | 1.0 | 1.0 | 1.0 | \- | \- | 1.0 |
| clock\_gettime realtime | 1.03E-06 | 2.38E-07 | 2.38E-07 | 2.38E-07 | \- | \- | 3.85e-07 |
| clock\_gettime monotonic | 1.01E-06 | 3.76E-08 | 3.69E-08 | 1.62E-06 | \- | \- | 3.81e-07 |
| clock\_gettime monotonic\_raw | 9.29E-08 | 1.02E-06 | 6E-07 | 1.06E-06 | \- | \- | 3.75e-07 |
| clock\_gettime process\_cputime | 1.23E-06 | 1.55E-06 | 7.8E-07 | 1.49E-06 | \- | \- | 4.65e-07 |
| clock\_gettime thread\_cputime | 6.16E-07 | 1.50E-06 | 7.50E-07 | 1.38E-06 | \- | \- | 4.55e-07 |
| clock\_gettime uptime\_raw | 5.46E-08 | \- | \- | \- | \- | \- | \- |
| clock\_gettime uptime\_approx | 1.45E-04 | \- | \- | \- | \- | \- | \- |
| clock\_gettime monotonic\_approx | 1.37E-04 | \- | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec realtime | 1.00E-06 | \- | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec monotonic | 1.00E-06 | \- | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec monotonic\_raw | 5.32E-08 | \- | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec process\_cputime | 1.29E-06 | \- | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec thread\_cputime | 6.44E-07 | \- | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec uptime\_raw | 4.71E-08 | \- | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec uptime\_approx | 1.08E-04 | \- | \- | \- | \- | \- | \- |
| clock\_gettime\_nsec monotonic\_approx | 3.33E-05 | \- | \- | \- | \- | \- | \- |
| clock\_gettime realtime\_coarse | \- | 5.77E-03 | 6.08E-03 | 2.71E-03 | \- | \- | 4.00e-03 |
| clock\_gettime monotonic\_coarse | \- | 4.99E-03 | 4.86E-03 | 2.84E-03 | \- | \- | 4.00e-03 |
| clock\_gettime boottime | \- | 1.04E-06 | 5.84E-07 | 1.05E-06 | \- | \- | 3.83e-07 |
| mach\_absolute\_time | 3.11E-08 | \- | \- | \- | \- | \- | \- |
| mach\_approximate\_time | 6.01E-05 | \- | \- | \- | \- | \- | \- |
| mach\_continuous\_time | 3.81E-08 | \- | \- | \- | \- | \- | \- |
| mach\_continuous\_approximate\_time | 4.56E-05 | \- | \- | \- | \- | \- | \- |
| GetLocalTime | \- | \- | \- | \- | 1.67E-02 | 1.00e-03 | \- |
| GetSystemTime | \- | \- | \- | \- | 1.76E-02 | 1.00e-03 | \- |
| GetSystemTimeAsFileTime | \- | \- | \- | \- | 1.0 | 1.00E-03 | \- |
| GetTickCount | \- | \- | \- | \- | 2.00E-02 | 1.57E-02 | \- |
| GetTickCount64 | \- | \- | \- | \- | 2.06E-02 | 1.55E-02 | \- |
| GetSystemTimes | \- | \- | \- | \- | 1.66E-02 | 2.07E-02 | \- |
| QueryPerformanceCounter | \- | \- | \- | \- | 1.01E-07 | 3.95E-07 | \- |

-   Windows: only one timer is better than millisecond precision (QueryPerformanceCounter) and even that is only 100 nsec precision! Most timers are only 1 second or 20 millisecond precision. Ah, but that was while running under VirtualBox. Running natively, the precisions are a bit different: GetLocalTime is now millisecond precise, and GetSystemTimeAsFileTime is too! The VirtualBox environment is changing the precision of some functions. But for some reason QueryPerformanceCounter is slower running outside the VM!?
-   MacOS: lots of millisecond precision timers, and some down to 50 nsec, nice!
-   Linux: overall decent.
-   RedHat: what happened to your clock function? It should be usec accurate, not 10 msec.
-   Amazon's EC2 timer precision is comparable to other Linux distributions, despite slow function calls seen above.

* * *

## ASCII conversion of time values

All times are in seconds.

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
| asctime\_r | 21.58 | 10.32 | 10.1 | 11.94 | \- | 7.74 |
| ctime\_r | 28.19 | 12.77 | 12.52 | 14.05 | \- | 13.74 |
| localtime\_r | 5.65 | 2.25 | 2.29 | 2.13 | \- | 4.72 |
| gmtime\_r | 2.48 | 1.17 | 1.29 | 1.14 | \- | 0.75 |

-   asctime and ctime could be faster on MacOS and Linux.
-   strftime could be better on MacOS.
-   difftime is fast, as expected.
-   localtime could be much faster on Linux.
-   mktime could use optimization on MacOS and Linux.
-   timegm - wow is that slow on MacOS.
-   timelocal - MacOS and Linux could be faster.
-   Windows seems to have spent the most time optimizing their time conversion routines.
-   EC2 Linux seems to be doing well on most functions compared to other Linux distributions, but could still improve a bit.

👍 0 👎 0

## Comments

Oldest first

-   -   Newest first
    -   Oldest first

Please [register](https://gitlab.com/users/sign_up?redirect_to_referer=yes) or [sign in](https://gitlab.com/users/sign_in?redirect_to_referer=yes) to add a comment.
