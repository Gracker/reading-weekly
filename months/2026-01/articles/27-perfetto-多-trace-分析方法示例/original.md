# perfetto 多 trace 分析方法示例

以前提到过自研 simpleperf 和 systrace 结合的分析方法。 但基于 systrace 的分析总是缺少点功能，没有 perfetto 强大。

当时发现 perfetto 官方也在准备开发多 trace 打开的 feature。 现在终于上线。

下面是演示方法：

目标：找到 app graphicbuffer 分配的函数路径。

本地抓 2份 文件： perfetto trace 和 simpleperf trace。然后直接用 perfetto 多文件打开方式加载分析：

![](images/image-01.png)

<!-- archive-transcription-start -->
<details>
<summary>原图转写（归档补充，不属于作者正文）</summary>

界面地址为 ui.perfetto.dev/#!/plugins/dev.perfetto.MultiTraceOpen。左侧菜单为 New Trace：Open trace file、Record new trace、Open Android example、Open Chrome example；Settings：Settings、Flags、Plugins；Support：Documentation & Bugs。顶部有搜索框、Restore Defaults、Reload required、Sort by Name 和 Search。可见插件包括 dev.perfetto.LinuxPerf、dev.perfetto.MetricsPage、dev.perfetto.MultiTraceOpen、dev.perfetto.Notes、dev.perfetto.PowerRails、dev.perfetto.ProofProfiles、dev.perfetto.ProcessSummary、dev.perfetto.ProcessThreadGroups。红框 1 标记 Plugins，红框 2 标记 MultiTraceOpen；可见开关均开启。水印为公众号 · haha视界。截图外的插件不补写。

</details>
<!-- archive-transcription-end -->

![](images/image-02.png)

<!-- archive-transcription-start -->
<details>
<summary>原图转写（归档补充，不属于作者正文）</summary>

Perfetto 的 New Trace 菜单增加 Open multiple trace files，红框标记该入口；其余可见项为 Open trace file、Record new trace、Open Android example、Open Chrome example。没有文件对话框，也没有本机绝对路径。

</details>
<!-- archive-transcription-end -->

![](images/image-03.png)

<!-- archive-transcription-start -->
<details>
<summary>原图转写（归档补充，不属于作者正文）</summary>

对话框标题为 Open Multiple Traces。页签为 Synchronous Traces、Cross-Machine Traces、Trace Comparison，当前选择 Synchronous Traces。说明原文：Combine multiple trace files that were captured at the same time on the same device or system. This allows you to view traces from different sources (e.g., system traces, app traces, custom instrumentation) on a unified timeline. 即把同设备或系统上同时采集的不同来源 trace 合并到统一时间线。文件列表为 haha-1.pftrace，137.0 MB，Perfetto；perf.data，0.7 MB，perf。下方有 Add more traces 和 Open Traces，每条文件右侧有删除图标。文件名不等于绝对路径。

</details>
<!-- archive-transcription-end -->

先大一统看整体火焰图：

![](images/image-04.png)

<!-- archive-transcription-start -->
<details>
<summary>原图转写（归档补充，不属于作者正文）</summary>

红字标注为「选择感兴趣的堆栈做火焰图」。红框 1 标记时间线选区，可见 Running、Runnable、Runnable (Preempted) 等线程状态，以及 AllocBuffer、GrallocAllocation、binder reply、sys_ioctl。底部页签为 Current Selection、Ftrace Events、Area Selection、Perf sample flamegraph；工具栏可见 Perf Samples、Add filter...、Top Down、Bottom Up。红框 2 圈出 dma_heap_ioctl、system_heap_allocate [qcom_dma_heaps]、system_qcom_sg_buffer_alloc [qcom_dma_heaps]、qcom_sys_heap_alloc_largest_available [qcom_dma_heaps]。红框 3 的悬停项为 alloc_pages；Cumulative: 3 (all: 2.24%, parent: 100.00%)；Self: 0 (all: 0.00%, parent: 0.00%)；Mapping: [kernel.kallsyms]_stext。菜单可见 Zoom、Show Stack、Hide Frame、Pivot。左侧进程/线程全名及过窄条目的字被裁切或分辨率限制，未还原。

</details>
<!-- archive-transcription-end -->

再细分到具体的关键堆栈：

![](images/image-05.png)

<!-- archive-transcription-start -->
<details>
<summary>原图转写（归档补充，不属于作者正文）</summary>

红字标注为「graphicbuffer 的内存分配关键堆栈」。上方是 Process callstacks、线程 Running/Runnable 状态和 perf sample；可见 AllocBuffer、GrallocAllocation、binder reply、sys_ioctl。火焰图可辨路径包括 ABBinder::onTransact、graphics allocator 的 AIDL allocate、gralloc::BufferManager::AllocateBuffer、gralloc::Allocator::AllocateMem、gralloc::DmaManager::AllocBuffer、BufferAllocator::Alloc、BufferAllocator::DmabufAlloc、ioctl、__ioctl、el0t_64_sync、el0t_64_sync_handler、el0_svc、do_el0_svc、el0_svc_common、invoke_syscall、__arm64_sys_ioctl、dma_heap_ioctl、system_heap_allocate [qcom_dma_heaps]、system_qcom_sg_buffer_alloc [qcom_dma_heaps]、sg_alloc_table、__sg_alloc_table、sg_kmalloc、__get_free_pages、__alloc_pages、get_page_from_freelist、prep_new_page、post_alloc_hook、__set_page_owner、save_stack、stack_depot_save。以上只转写可辨函数主体；AIDL 长符号被截断，类名前缀个别字母不清，不拼出完整签名。图中进程、线程部分文字已由原作者遮挡，未还原。

</details>
<!-- archive-transcription-end -->

![](images/image-06.png)

<!-- archive-transcription-start -->
<details>
<summary>原图转写（归档补充，不属于作者正文）</summary>

红字为「app rt 线程 dequeuebuffer，第一次，申请内存」。时间线出现两条 RenderThread 轨道，能辨认 DrawFrames -1、DrawFrames 130973、DrawFrames 130995、DrawFrames 131024、Running，以及 dequeueBuffer - [BBQ] Icon_surface#1489#15(BLAST Consumer)15、dequeueBuffer、allocateHelper、AIDL::ndk::…IAllocator::alloca…、sys_ioctl、binder transaction。底部为 Current Selection / Trace Events，选中 Slice binder transaction；Name 为 binder transaction，Category 为 binder。Following Flows 指向 binder reply，Delay 为 0s；Thread 中的部分标识已打码。红框显示 Android 系统服务路径 /vendor/bin/hw/vendor.qti.hardware.display.allocator-service。Start time 已打码，不还原。窄 slice 上原有省略和截断不补全，也不据图估算时长。

</details>
<!-- archive-transcription-end -->


