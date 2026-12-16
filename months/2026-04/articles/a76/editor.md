本书编者说明（让老手机刷抖音也流畅：我们做对了这三件事）

体裁：中文技术长文（微信公众号「字节跳动技术团队」，作者于聪，抖音研发-客户端基础技术团队 Android 技术专家；文中注明所述技术实现已申请专利）。

AI 辅助范围：篇首总结、本编者说明、图片本地化、Cubox 导出压平结构恢复（代码围栏、转义清理）由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md。

同源核对：微信原站直接 GET 落到验证码页，按已登记的来源止损处理，正文以 Cubox 剪藏为准。published 留空。

结构恢复：删除剪藏头部「---」；14 处被压平/粘连的缩进代码块逐块重新断行并恢复为 ```c 围栏（art::Heap 符号、stack trace、FD_SET 宏、timer_create 声明等），断行只插入空白，不增删字符；`\[0-27\]`、`-\>` 等转义清理为 `[0-27]`、`->`。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：正文配图 31 张（images/01–31）本地化并原位嵌回（内存布局与扩容示意图、libart.so 反汇编/源码截图、真机线程视图）；social/01.png 为 Cubox cardImg 的「字节跳动技术团队」名片（平台附带，移至 social/）。

图中文字转写（AI 辅助读图，按图面字面转写并受分辨率限制；原图见 images/ 对应文件，非作者原文）：

- images/a76-001.jpg、05.jpg：ART 虚拟机 heap 与 space 内存布局示意图（heap 大小与各 space 位置）。
- images/a76-002.png：扩容流程内存布局变化示意图（main/backup malloc space 切换）。
- images/a76-003.png：JNIEnv GetPrimitiveArrayCritical/ReleasePrimitiveArrayCritical 源码搜索截图。
- images/a76-004.png：libart.so 符号表搜索结果（IncrementDisableMovingGC 等）。
- images/a76-006.png、07.png：art/runtime/gc/heap.cc 中 space 创建流程源码。
- images/a76-008.png：dalvik_system_VMRuntime.cc 中 ClearGrowthLimit 调用栈。
- images/a76-009.png：region space 内存结构示意图（free/allocated/from-space/large object）。
- images/a76-010.png：region space 扩容流程示意图（阻塞 gc/trim、StartGC、suspend all、扩容）。
- images/a76-011.png：low 4G 内存 maps 示意图（backward 299MB、origin 1024MB、forward 476MB）。
- images/a76-012.png：扩容后 region space 的 low 4G maps 示意图。
- images/a76-013.png、14.png：Region 结构体与扩容 regions 数组的源码。
- images/a76-015.png：live-bitmap (SpaceBitmap) 源码。
- images/a76-016.png：memmap 地址对齐（256KB）示意图。
- images/a76-017.png：AddSpace/RemoveSpace 相关源码。
- images/a76-018.png：libart_oppo_a8.1.0.so 中 RegionSpace::FromSpaceSize 反汇编。
- images/a76-019.png：Heap 构造函数反汇编。
- images/a76-020.png：DlMallocSpace::Clear 反汇编（MemMap 字段 offset）。
- images/a76-021.png：内核 fs/file.c 中 fd 上限相关源码。
- images/a76-022.png：内核 __pselect6/core_sys_select 处理大于 1024 fd_set 的源码。
- images/a76-023.png：扩展 fd_set 映射校验逻辑示意图。
- images/a76-024.png：proxy_ssl_do_handshake 中 FD_SET 扩容 hook 源码。
- images/a76-025.png：用户态线程（pthread/clone）层次示意图。
- images/a76-026.png、27.png：pthread 透明代理与 clone 拦截示意图/源码。
- images/a76-028.png、29.png：ucontext_t 保存上下文与 get_tpidr_el0 汇编。
- images/a76-030.png：syscall interrupt 处理（daemon 线程等待事件）示意图。
- images/a76-031.png：真机调试视图，1 个 LWP 上运行 15 个 Java 线程与 3 个 native pthread。

转写限定：反汇编与源码截图行号、地址以图面可读部分为准，未逐行盲核；完整代码以原仓库为准。
