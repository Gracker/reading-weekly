# LPC2025-Android MC主题

> 作者：赵俊民　来源：知乎　发布：2026-01-10（归档元数据；2026-01-12 编辑）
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




**原图转写与中译（归档补充，不属于作者正文）**


## 图的用途

这是一张架构与流程示意图，用于说明 Android 主机、安全客户虚拟机及虚拟机监控器之间，如何通过小型转储表、共享内存、内存区域注册和内存加密来生成崩溃转储文件。

## 可见文字逐字转写及中文翻译

按区域从左到右、从上到下列出。多行文字保留原图换行；坐标以原图左上角为原点，单位为像素，框选范围为近似值。

| 所在区域 | 原文 | 完整中文翻译 |
|---|---|---|
| 左侧大框标题 | `Android Host` | Android 主机 |
| 左侧内部大框标题 | `VM Manager` | 虚拟机管理器 |
| 表格左列 | `minidump`<br>`table` | 小型转储表 |
| 表格右列第一行 | `region1` | 区域1 |
| 表格右列第二行 | `region2` | 区域2 |
| 表格右列第三行 | `region3` | 区域3 |
| 左下方文件框 | `crashdump`<br>`file` | 崩溃转储文件 |
| 中间向右箭头 | `share memory` | 共享内存 |
| 右侧大框标题 | `Secure Guest VM` | 安全客户虚拟机 |
| 右侧上方内部框 | `client driver` | 客户端驱动程序 |
| 右侧向下箭头旁 | `register region` | 注册内存区域 |
| 右侧下方内部框 | `minidump driver` | 小型转储驱动程序 |
| 底部大框 | `hypervisor` | 虚拟机监控器 |
| 底部右侧内部框 | `encrypt memory` | 加密内存 |
| 右下角水印 | `知乎 @赵俊民` | 中文水印，无需翻译 |

### 表格结构转写

图中表格左列为一个纵向合并单元格，右列有三行：

<table>
<tr><td rowspan="3">minidump<br>table</td><td>region1</td></tr>
<tr><td>region2</td></tr>
<tr><td>region3</td></tr>
</table>

中文对应：左侧为“小型转储表”，右侧依次为“区域1”“区域2”“区域3”。

### 可见性说明

- 图中未见代码、脚注或其他独立数字；可见数字为标签 `region1`、`region2`、`region3` 中的 `1`、`2`、`3`。
- 右下角水印与 `encrypt memory` 所在框部分重叠，但文字仍可辨认，无需标记 `[unclear]`。
- 图中没有需要以 `[unclear]` 标注的文字。


来自演讲材料 ![](images/img_002.jpg)




**原图转写与中译（归档补充，不属于作者正文）**


## 图的用途

这是一张对比 **Kdump（内核崩溃转储）** 与 **Minidump（小型转储）** 的流程时序图，说明安全客户虚拟机崩溃后，客户虚拟机、宿主机和虚拟机监控器之间如何处理并保存转储数据。

## 可见文字逐项转写及中文翻译

以下按左右两部分、由上至下列出。英文保留原文大小写；多行标签保留换行。图中没有可见的代码段、表格或脚注。

### 左侧：Kdump

| 位置／类型 | 原文 | 中文翻译 |
|---|---|---|
| 标题 | `Kdump` | 内核崩溃转储 |
| 左侧参与者 | `Secure Guest VM` | 安全客户虚拟机 |
| 右侧参与者 | `Host` | 宿主机 |
| 流程框 | `Crash happens in`<br>`guest VM` | 客户虚拟机发生崩溃 |
| 流程框 | `Load crash kernel` | 加载崩溃转储内核 |
| 流程框 | `Load rootfs` | 加载根文件系统 |
| 流程框 | `Dump vmcore using`<br>`crashdump binary` | 使用 crashdump 二进制程序转储 vmcore（内核内存转储文件） |
| 向右箭头标签 | `/dev/hvc1` | `/dev/hvc1`（设备路径，原样保留） |
| 宿主机流程框 | `crosvm` | crosvm（程序名称，原样保留） |
| 宿主机流程框 | `Dump to the`<br>`filesystem` | 转储到文件系统 |

### 右侧：Minidump

| 位置／类型 | 原文 | 中文翻译 |
|---|---|---|
| 标题 | `Minidump` | 小型转储 |
| 左侧参与者 | `Secure Guest VM` | 安全客户虚拟机 |
| 中间参与者 | `Host` | 宿主机 |
| 右侧参与者 | `hypervisor` | 虚拟机监控器 |
| 宿主机流程框 | `Allocate memory for`<br>`minidump table` | 为小型转储表分配内存 |
| 宿主机指向客户虚拟机的箭头标签 | `Share memory` | 共享内存 |
| 客户虚拟机流程框 | `Client registers in`<br>`minidump table` | 客户端在小型转储表中注册 |
| 客户虚拟机流程框 | `Crash happens in`<br>`guest VM` | 客户虚拟机发生崩溃 |
| 客户虚拟机指向监控器的箭头标签 | `VM exit` | 虚拟机退出 |
| 监控器流程框 | `Optional Encryption of`<br>`Guest VM memory` | 可选：加密客户虚拟机内存 |
| 监控器指向宿主机的箭头标签 | `Release Guest VM memory` | 释放客户虚拟机内存 |
| 宿主机底部流程框 | `Dump regions to the`<br>`filesystem` | 将内存区域转储到文件系统 |

### 右下角水印

```text
知乎 @赵俊民
```

## 清晰度与遮挡说明

原图尺寸为 **2384 × 1061 像素**，坐标以左上角为原点。

- 右下角水印与底部流程框局部重叠，区域约为 **(1870, 925)–(2335, 1005)**；上述可见文字仍可辨认。
- 未发现需要以 `[unclear]` 标记的无法辨认文字。未补写图外内容。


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




**原图转写与中译（归档补充，不属于作者正文）**


## 图的用途

这是一张**页表遍历（Page Table Walk）示意图**，用于说明：在 **16 KB 粒度、47 位虚拟地址**的配置下，虚拟地址如何划分为多级页表索引与页内偏移，如何通过 TLB 和三级页表找到物理地址。

以下坐标以原图左上角为原点，按 **858 × 759 像素**计；坐标框格式为 `(左, 上)—(右, 下)`。对于无法可靠辨认的字符，保留为 `[unclear]`，不按原理补全。

## 逐项转写与中文翻译

### 1. 标题

| 原文 | 中文翻译 |
|---|---|
| `Page Table Walks - 16k Granule - 47-bits VA` | 页表遍历 — 16k 粒度 — 47 位虚拟地址 |

位置约：`(270, 8)—(643, 25)`。

### 2. 顶部地址、TLB 与页表遍历单元

按图中位置排列：

| 位置 | 原文 | 中文翻译或说明 |
|---|---|---|
| 顶部中央 | `[13:0]` | 第 13 至第 0 位 |
| 其下 | `0x1230` | 十六进制数，原样保留 |
| 左侧地址上方 | `[46:14]` | 第 46 至第 14 位 |
| 左侧地址 | `0x00000000_71485230` | 十六进制地址，原样保留 |
| 蓝色框内第一行 | `TLB` | 地址转换后备缓冲器 |
| 蓝色框内第二行 | `(Cache for the VAs to PAs)` | （用于缓存虚拟地址到物理地址的转换） |
| 右侧地址上方 | `[46:14]` | 第 46 至第 14 位 |
| 右侧地址表达式 | `0x00000000_02788000 + 0x1230` | 十六进制地址与偏移量相加，数值原样保留 |
| 下方蓝色框 | `Table Walk Unit` | 页表遍历单元 |
| 地址位划分条上方 | `Walk Virtual Address` | 用于遍历的虚拟地址 |

### 3. 虚拟地址位划分

位划分条上方，从左到右可见的数字为：

```text
47    46                 36    35                 25    24                 14    13                 0
```

条内标签从左到右如下：

| 原文 | 中文翻译 |
|---|---|
| `No translated` | 未转换（原文如此） |
| `1st Level Table Index` | 第一级页表索引 |
| `2nd Level Table Index` | 第二级页表索引 |
| `3rd Level Table Index` | 第三级页表索引 |
| `No translated` | 未转换（原文如此） |

位置约：`(88, 242)—(726, 292)`。

### 4. 下方三级页表与基址寄存器

| 位置 | 原文 | 中文翻译 |
|---|---|---|
| 左下角蓝色框 | `TTBR0_EL1` | 异常级别 EL1 的转换表基址寄存器 0 |
| 左侧浅橙色表上方 | `1st Level Table` | 第一级页表 |
| 中间浅紫色表上方 | `2nd Level Table` | 第二级页表 |
| 右侧浅绿色表上方 | `3rd Level Table` | 第三级页表 |

三个表内均有细小的十六进制地址标签。其中：

- 第一级页表内地址：`0x00000000_09990000`。据本节所引 LPC 2025 讲义第 21 页同图的原尺寸嵌图补读。浅橙色表内，下划线后依次为一个 0、三个 9、四个 0。
- 第二级页表内地址：`0x00000000_02581000`  
  原图坐标约：`(420, 487)—(499, 500)`。按原像素裁片核对。
- 第三级页表内红色地址：`0x00000000_02788000`  
  原图坐标约：`(566, 563)—(644, 576)`。

右侧大括号旁的两行文字：

```text
2^11 = 2048 entries
per translation table
```

完整中文翻译：

```text
2 的 11 次方 = 2048 个条目
每张转换表
```

位置约：`(696, 566)—(832, 597)`。

### 5. 底部边缘文字与水印

#### 左下角被裁切的活动标识

第一行：

```text
[unclear] CONFERENCE
```

- 中文：`[unclear] 会议`
- 坐标约：`(0, 715)—(194, 737)`。
- 左侧内容超出画面，且边缘字符残缺，无法恢复完整名称。

第二行：

```text
[unclear]OKYO, JAPAN / DEC. 11-13, 2025
```

- 中文：`[unclear]，日本 / 2025 年 12 月 11—13 日`
- 坐标约：`(0, 743)—(194, 759)`。
- 行首被裁切；不补写不可见字符。

#### 右下角水印

```text
知乎 @赵俊民
```

位置约：`(673, 710)—(842, 740)`。

### 6. 其他可见图形说明

图中还可见连接箭头、表格分隔线、地址位分隔线以及右侧大括号。这些图形本身没有额外文字。三级页表的其余格子为空白；未见另外的脚注正文。


## 4，The Challenge of Loading 4kB-Aligned ELFs on 16kB Devices

作者：Kalesh Singh 和Juan Yescas

衔接：[Challenge of Loading 4kB-Aligned ELFs on 16kB Devices](https://lpc.events/event/19/contributions/2116/attachments/1861/3985/LPC2025-4KB-ELFs-on-16KB-Devices.pdf)

Google为了推行16kb page对齐，持续做了很多工作。这个工作主要还是为了兼容一些4kb对齐的elf库进行的一些探索。对于国内厂商来说，google也非常头疼，尤其加固应用的存在。其中提到了两个方法，可以解决一部分普通应用的问题，从技术上这两个方法挺巧妙的，Google把内存映射方法玩转的非常高级。

**Case 1：4kB Segments on a 16kB Page**
![](images/img_004.jpg)




**原图转写与中译（归档补充，不属于作者正文）**


## 图的用途

这是一张内存页大小与 ELF 文件权限布局的对比示意图：左侧展示在 4KB 系统中，RX 与 RW 区域对应不同页面，按预期工作；右侧展示在 16KB 系统中，两种权限区域落在同一页面内，出现冲突。图中的绿色勾和红色叉分别表示正常与冲突。

## 逐字转写及中文翻译

以下按左侧、右侧的阅读顺序列出。原图尺寸为 **1266 × 398 像素**；坐标以左上角为原点，采用 `(左, 上)—(右, 下)` 的近似范围。

### 左侧

| 原文 | 完整中文翻译 | 位置 |
|---|---|---|
| `4KB System` | 4KB 系统 | (221, 30)—(406, 68) |
| `4KB Page 0` | 4KB 第 0 页 | (67, 109)—(208, 143) |
| `4KB Page 1` | 4KB 第 1 页 | (279, 109)—(418, 143) |
| `RX` | 读取、执行权限 | (118, 241)—(159, 268) |
| `RW` | 读取、写入权限 | (325, 240)—(373, 269) |
| `Works as`<br>`expected.` | 按预期工作。 | (479, 230)—(599, 294) |
| `ELF file` | ELF 文件（可执行与可链接格式文件） | (198, 319)—(289, 349) |

**可见符号：**绿色勾，约位于 (515, 173)—(565, 215)。

### 右侧

| 原文 | 完整中文翻译 | 位置 |
|---|---|---|
| `16KB System` | 16KB 系统 | (860, 30)—(1058, 68) |
| `16KB Page 0` | 16KB 第 0 页 | (879, 109)—(1034, 143) |
| `RX` | 读取、执行权限 | (799, 241)—(839, 268) |
| `RW` | 读取、写入权限 | (1070, 240)—(1119, 269) |
| `Conflict!` | 冲突！ | (906, 350)—(1008, 378) |
| `知乎 @赵俊民` | 中文水印，无需翻译 | (995, 326)—(1238, 367) |

**可见符号：**大型红色叉，约位于 (869, 141)—(1046, 338)，覆盖右侧权限示意区域。

图中没有可见代码、表格或脚注；未发现需要标记为 `[unclear]` 的文字。


对于不同权限的两个Segments，以前4K对齐的时候，可以分别设置自己的权限，但是如果16KB系统，如果直接映射，就会无法很好的进行权限保护，Google提供的方法是：The Simple Shift (RX RW Consolidation) ，就是把RX Segment强制对齐到16KB的末尾，横跨两个独立的虚拟地址空间，分别设置不同的权限。
![](images/img_005.jpg)




**原图转写与中译（归档补充，不属于作者正文）**


## 图的用途

这是一张解释 **ELF 文件在 16kB 内存页系统中如何对齐权限边界**的教学示意图：通过添加虚拟偏移，使 ELF 的可执行区域（RX）与可写区域（RW）之间的权限切换落在 16kB 页边界上。

以下坐标以原图左上角为原点，图像尺寸为 **1367 × 582 像素**。

## 一、左侧正文逐字转写及翻译

### 标题

```text
Regular ELF Layouts
```

中文：常规 ELF 布局。

### 正文

```text
Most non-custom ELFs can be reduced to a simple layout (one
executable region followed by one writable region), we solve the
alignment problem with a virtual offset.
```

中文：大多数非定制 ELF 都可以简化为一种简单布局（一个可执行区域后接一个可写区域），我们通过虚拟偏移解决对齐问题。

### 步骤标题

```text
Process Steps
```

中文：处理步骤。

### 步骤正文

```text
1.    Dynamic Linker creates a single anonymous memory
      mapping.
2.    It copies the ELF contents into this mapping (using 4KB
      segment alignments).
3.    It calculates an offset (e.g., 12kB) to push the permission
      boundary onto a 16kB page boundary.
```

中文：

1. 动态链接器创建一个单独的匿名内存映射。
2. 它将 ELF 内容复制到此映射中（使用 4KB 段对齐）。
3. 它计算一个偏移量（例如 12kB），将权限边界推移到 16kB 页边界上。

## 二、右侧示意图逐字转写及翻译

### 顶部地址刻度（从左至右）

```text
0x0000
0x1000
0x2000
0x3000
0x4000
0x5000
```

中文说明：以上均为十六进制地址标记，数值原样保留。

### 映射范围标签

```text
16kB Virtual Memory Mapping
```

中文：16kB 虚拟内存映射。

### 页边界标签

```text
16kB Page
Boundary
```

中文：16kB 页边界。

### 浅色区域标签

```text
Offset of 12kB
(Permissions: RX)
```

中文：

```text
12kB 的偏移量
（权限：读取、执行）
```

### 蓝色区域标签

```text
ELF RX
Segment
```

中文：ELF 读取、执行段。

### 橙色区域标签

```text
ELF RW
Segment
```

中文：ELF 读取、写入段。

### 图下说明

```text
The permission change from RX to RW now happens exactly on a
hardware-enforced page boundary.
```

中文：现在，从 RX（读取、执行）到 RW（读取、写入）的权限变更恰好发生在由硬件强制实施的页边界上。

注：第一行右部受到浅色水印覆盖，但正文仍可辨读。

## 三、水印及其他可见痕迹

### 右下角水印

```text
知乎 @赵俊民
```

位置：约 **(1080, 505)–(1338, 549)**。水印与英文说明重叠。

### 顶边残留痕迹

```text
[unclear]
```

位置：约 **(426, 0)–(438, 5)**、**(617, 0)–(624, 5)**。

此处仅有被图像上边界截断的红色小痕迹，无法确认是否属于文字，不补猜。

图中未见独立代码块、表格或脚注。


**case 2：**Complex ELF Layouts \& Sub-Page Protection方案
![](images/img_006.jpg)




**原图转写与中译（归档补充，不属于作者正文）**


## 图的用途

这是一张解释 **ELF 内存映射与子页级内存保护模拟机制**的技术示意图。它展示了如何用同一个 `memfd` 建立 RX 原始映射和 RW 可写别名，并通过 `SIGSEGV` 处理程序模拟写入，从而对复杂 ELF 布局实施子页粒度的权限管理。

## 可见内容逐字转写

以下按区域转写，保留英文、代码标识及可见换行。坐标以原图左上角为 `(0, 0)`，单位为像素；原图尺寸为 **1385 × 527**。

### 1. 顶部正文

```text
For complex ELF layouts that couldn't be simplified to a single RX|RW boundary, we designed a mechanism to emulate memory protection at a
sub-page granularity.
```

**中文翻译：**

对于无法简化为单一 RX|RW 边界的复杂 ELF 布局，我们设计了一种机制，以子页粒度模拟内存保护。

### 2. 左侧：Concept

```text
Concept
Manage permissions at a sub-page level in software for
complex layouts.
```

**中文翻译：**

**概念**

对于复杂布局，在软件中以子页级别管理权限。

### 3. 左侧：Mechanism

```text
Mechanism
Use memfd to create dual mappings of 'boundary
pages': a fixed RX mapping at the original address, and a
writable RW alias elsewhere. A SIGSEGV handler
catches writes to the RX page page and emulates them
on the RW alias.
```

**中文翻译：**

**机制**

使用 `memfd` 为“边界页”创建双重映射：在原始地址建立固定的 RX 映射，并在其他位置建立可写的 RW 别名。`SIGSEGV` 处理程序捕获对 RX 页的写入，并在 RW 别名上模拟这些写入。

注：原文确实连续出现了两次 `page`，上方英文转写予以保留。

### 4. 右上方：虚拟地址映射标题

```text
ELF's Virtual Address Mapping
```

**中文翻译：**

ELF 的虚拟地址映射。

### 5. 右上方绿色映射块

```text
Boundary Page Memfd
(RX)
```

**中文翻译：**

边界页 Memfd（RX：可读、可执行）。

### 6. 右上方映射参数

```text
Mapped with:
`MAP_FIXED | MAP_SHARED`
`PROT_READ | PROT_EXEC`
(Original ELF Location)
```

**中文翻译：**

映射所用参数：

- `MAP_FIXED | MAP_SHARED`：固定地址映射 | 共享映射
- `PROT_READ | PROT_EXEC`：允许读取 | 允许执行
- （原始 ELF 位置）

### 7. 中间虚线旁的说明

```text
Same `memfd` ensures
data is synchronized
```

**中文翻译：**

同一个 `memfd` 确保数据同步。

### 8. 指向信号处理程序的箭头标签

```text
Write attempt triggers fault
```

**中文翻译：**

写入尝试触发故障。

### 9. 右侧处理程序框

```text
`SIGSEGV` Handler
1. Validate address.
2. Decode instruction.
3. Emulate write on alias.
4. Advance PC.
```

**中文翻译：**

**`SIGSEGV` 处理程序**

1. 验证地址。
2. 解码指令。
3. 在别名映射上模拟写入。
4. 推进程序计数器（PC）。

### 10. 右下方映射参数

```text
Mapped with:
`MAP_SHARED`
`PROT_READ | PROT_WRITE`
(Kernel Chosen Location)
```

**中文翻译：**

映射所用参数：

- `MAP_SHARED`：共享映射
- `PROT_READ | PROT_WRITE`：允许读取 | 允许写入
- （内核选择的位置）

### 11. 右下方黄色映射块

```text
Boundary Page Memfd (RW)
(Writable Alias)
```

**中文翻译：**

边界页 Memfd（RW：可读、可写）

（可写别名）

### 12. 下方回指箭头标签

```text
Performs emulated write
```

- **不清楚区域坐标：**约 `(1080, 449)` 至 `(1133, 478)`。
- **原因：**知乎配图的水印盖住了末词。归档核对：作者所引 LPC 2025 讲义第 9 页同图可见 `write`。

**中文翻译：**

执行模拟写入。

### 13. 右下角水印

```text
知乎 @赵俊民
```

位置约为 `(1090, 448)` 至 `(1356, 491)`。

### 14. 表格与脚注

图中未见独立表格或脚注。


总体方法我觉得也很巧妙，同一个文件用memfd映射到两个不同属性的映射区域，使用SIGSEGV看看是否有写，如果有写则对可写的别名区域进行写。**但是最终也没有用**，因为Google觉得太复杂，Immense Complexity，Performance Overhead及其安全性。

**case 3：Offline ELF Patching**

就是离线对ELF进行重新整理，符合16kb对齐，但是也非常复杂，最终也失败了。

最困难的两个挑战，来自亚洲国家的应用复杂性

* The Obfuscation Frontier: Heavily obfuscated ELFs and custom loaders.
* Limitations of Compat Loading

**评论：可以重点看看Google解决生态问题的思路。**

<br />
