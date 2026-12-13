# LPC2025-Android MC主题

> 作者：未知（知乎专栏）　来源：知乎　发布：2026-01-12
> 原文链接：https://zhuanlan.zhihu.com/p/1992900930669127264

---

目录

针对自己感兴趣的问题和技术简单记录一下。

## 1，BPF Based Telemetry, Metrics, and Accounting on Android

作者：T.J. Mercier| Google Android

衔接：[BPF Based Telemetry, Metrics, and Accounting on Android](https://lpc.events/event/19/contributions/2118/attachments/1792/3871/LPC%202025%20BPF%20Telemetry%20Metrics%20Accounting.pdf)

这几年google在telemetry工作越来越多，不断在优化Android系统metric指标采集方式。本文是google希望通过ebpf去统一和替换更多的指标采集方式。eBPF是目前比较流行的一种系统可观测技术，无侵入式，性能比较好。

* Shared memory use (dmabuf)
* Amount of network use ○ Per-application (netd w/BPF)
* Amount of CPU time ○ Per-application, per-state (uid_sys_stats OOT driver)
* Amount of file I/O ○ Per application (BPF program)
* Wakeup source stats ○ Originally debugfs, then sysfs, soon BPF?)

这些都期望用eBPF替换，早期cpu，network都是用一些定制内核模块进行统计的，但是现在已经被替换了。

* network：[https://source.android.com/docs/core/data/ebpf-traffic-monitor](https://source.android.com/docs/core/data/ebpf-traffic-monitor)
* dmabuf替换：[https://lore.kernel.org/all/20250522230429.941193-3-tjmercier@google.com/](https://lore.kernel.org/all/20250522230429.941193-3-tjmercier@google.com/)
* Amount of cpu time ：[https://cs.android.com/android/platform/superproject/+/android-latest-release:system/bpfprogs/timeInState.c](https://cs.android.com/android/platform/superproject/+/android-latest-release:system/bpfprogs/timeInState.c)
* Amount of file I/O：使用驱动uid_sys_stats：common/drivers/misc/uid_sys_stats.c

目前一些机制存在的问题：

* debugfs：Not mounted in user builds for security和API不稳定
* tracefs：增加tracepoint维护，未来修改兼容性问题，Frequent event parsing，不适合computed on-demand
* procfs：维护问题，Part of stable kernel UAPI
* sysfs：Slow to read；non-atomic view；sysfs/kernfs lock contention

目前Google做法：Switching from sysfs to BPF：

**Low or 0 continuous overhead：性能开销非常低**
> *BPF iterators can be cheaper than BPF programs attached to tracepoints*

***DMA buffer：***

[https://lore.kernel.org/all/20250522230429.941193-1-tjmercier@google.com/](https://lore.kernel.org/all/20250522230429.941193-1-tjmercier@google.com/)

**For wakeup sources:**

[https://lore.kernel.org/all/20251204025003.3162056-1-wusamuel@google.com/](https://lore.kernel.org/all/20251204025003.3162056-1-wusamuel@google.com/)

**核心创新：挖掘现在的问题出发，BPF iterator可以满足computed on-demand场景。**

## 2，Ramdump for Trusted VMs Efficient Crash Debugging Without Rebooting The Device

作者： Cong Zhang|Qualcomm CSE Linux kernel team

现在Android设备上支持了hypervise机制，运行了一些guest vm，如果这些系统crash了，之后如何获得现场日志进行定位，本文给了一个方案就是minidump方案。
![](images/img_001.jpg)
来自演讲材料 ![](images/img_002.jpg)
来自演讲材料

## 3，HW/SW design recommendations for 16KB devices

作者：Juan Yescas \& Kalesh Singh

衔接：[HW/SW design recommendations for 16KB device](https://lpc.events/event/19/contributions/2114/attachments/1862/3986/LPC2025%20-%20HW_SW%20design%20recommendations%20for%2016kb%20devices.pdf)

建议：

* Use the same page size for the Linux kernel and the IOMMU/SysMMU
* Use block sizes equal to the page size for the compression/decompression HW
* Don't use memory holes between DDR
* Aligned CSRs with 16 KB alignment
* Format factory partitions with ext4 filesystem AND 4kb block size.

![](images/img_003.jpg)

## 4，The Challenge of Loading 4kB-Aligned ELFs on 16kB Devices

作者：Kalesh Singh 和Juan Yescas

衔接：[Challenge of Loading 4kB-Aligned ELFs on 16kB Devices](https://lpc.events/event/19/contributions/2116/attachments/1861/3985/LPC2025-4KB-ELFs-on-16KB-Devices.pdf)

Google为了推行16kb page对齐，持续做了很多工作。这个工作主要还是为了兼容一些4kb对齐的elf库进行的一些探索。对于国内厂商来说，google也非常头疼，尤其加固应用的存在。其中提到了两个方法，可以解决一部分普通应用的问题，从技术上这两个方法挺巧妙的，Google把内存映射方法玩转的非常高级。

**Case 1：4kB Segments on a 16kB Page**
![](images/img_004.jpg)

对于不同权限的两个Segments，以前4K对齐的时候，可以分别设置自己的权限，但是如果16KB系统，如果直接映射，就会无法很好的进行权限保护，Google提供的方法是：The Simple Shift (RX RW Consolidation) ，就是把RX Segment强制对齐到16KB的末尾，横跨两个独立的虚拟地址空间，分别设置不同的权限。
![](images/img_005.jpg)

**case 2：**Complex ELF Layouts \& Sub-Page Protection方案
![](images/img_006.jpg)

总体方法我觉得也很巧妙，同一个文件用memfd映射到两个不同属性的映射区域，使用SIGSEGV看看是否有写，如果有写则对可写的别名区域进行写。**但是最终也没有用**，因为Google觉得太复杂，Immense Complexity，Performance Overhead及其安全性。

**case 3：Offline ELF Patching**

就是离线对ELF进行重新整理，符合16kb对齐，但是也非常复杂，最终也失败了。

最困难的两个挑战，来自亚洲国家的应用复杂性

* The Obfuscation Frontier: Heavily obfuscated ELFs and custom loaders.
* Limitations of Compat Loading

**评论：可以重点看看Google解决生态问题的思路。**

<br />
