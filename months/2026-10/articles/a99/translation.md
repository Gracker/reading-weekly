## 大页系统如何兼容 4 KB 应用

![Compatibility of 4KB Applications on Large Page-Sized Systems · 1](images/p-1.png)

在原生 16 KB Linux 内核上，用硬件加速实现按进程设置页大小（P3S）。

Kalesh Singh、Kelvin Zhang、Frederick Mayle、Jordan Huus，Google Android 系统与内核团队。Linux Plumbers 大会（LPC 2026）。

## 为什么要用 16 KB？有哪些方案？

![Compatibility of 4KB Applications on Large Page-Sized Systems · 2](images/p-2.png)

原生 16 KB 内核让应用冷启动明显加快，画面更流畅，卡顿和丢帧减少。低内存时被杀掉的进程（LMK）更少，后台应用更容易保留。内存回收开销也更小，内存紧张时 CPU 耗电更少。

**4 KB 对齐的障碍**。ELF 要求 `p_vaddr % p_align == p_offset % p_align`，这里 `p_align = 0x1000`。把代码（rx）和数据（rw-）放进同一个 16 KB 页，会违反可写与可执行互斥的 W^X 规则，或触发 SIGSEGV。

| 方案 | 机制 | 兼容性 | 性能开销 | 主要不足 |
|---|---|---|---|---|
| Play 商店强制要求 | 强制按 16 KB 对齐重新构建 | 不完全 | 0%（原生） | 几十年积累的失维护软件和 SDK 仍不能用 |
| Bionic 链接器兼容 | 用户空间复制和段重映射 | 约 70%–80% | 少量内存开销，ELF 映射使用匿名内存 | 只解决加载时的问题，运行时仍有问题 |
| 虚拟机监控器或微型虚拟机 | 在 pKVM 内运行 4 KB 客体操作系统 | 100% | CPU 和内存开销高 | 占用大量内存，有启动延迟，GPU 进程间通信困难 |
| 硬件 P3S（我们的工作） | MMU 非对称地址转换（TG0 为 4 KB） | 约 100% | 约 0%（原生） | 内核内存管理需要把物理页切成子页 |

## 核心原则与 ARMv8-A MMU 的两套地址转换机制

![Compatibility of 4KB Applications on Large Page-Sized Systems · 3](images/p-3.png)

旧版 4 KB 软件首先要功能正确，优化放在后面；原生 16 KB 软件则要保证没有额外开销。

**图中的 TCR_EL1**。高位虚拟地址空间由内核使用（TTBR1_EL1），转换粒度 TG1 固定为 16 KB，直接线性映射不增加转换成本，内核代码、slab 分配器和驱动均无额外开销。低位虚拟地址空间由用户态使用（TTBR0_EL1），TG0 随进程切换：原生应用为 16 KB（0b10），兼容应用为 4 KB（0b00）。

**进程启用与运行属性**。执行 `sys_execve()` 时赋予 `ADDR_PAGE_SIZE_4KB` 标志。通过 `fork()` 或 `clone()` 创建的子进程严格继承父进程的地址转换布局。

**统一折叠成三级硬件页表**。原生 16 KB 应用使用 47 位虚拟地址（T0SZ=17），兼容 4 KB 应用使用 39 位（T0SZ=25，512 GB）。两边都走 PGD → PMD → PTE，通用内核页表遍历代码不必分成两条路径。

## 内核解耦与头文件重定向

![Compatibility of 4KB Applications on Large Page-Sized Systems · 4](images/p-4.png)

**解除对编译期常量的依赖**。Linux 历来把 `PAGE_SIZE` 当作构建时宏（`CONFIG_ARM64_16K_PAGES`）。P3S 通过 `mm_struct->page_shift` 为每个地址空间动态记录页大小对应的移位量（12 或 14）。直接映射的宏仍固定使用 `PAGE_SHIFT_KERNEL`（14），线性映射不变。

**限定 `task_struct->p3s_remote_mm` 的作用域**。在 `task_struct` 中增设专用指针，fork 时初始化为 NULL。操作其他地址空间时，例如 ptrace、`/proc/pid/mem`、OOM 和 MGLRU 邻近扫描，使用 RAII 守卫 `P3S_CONTEXT_REMOTE_MM`。离开作用域时，`DEFINE_CLASS` 的析构函数自动恢复原状态。

**构建完整性与测试覆盖**。运行时断言 `p3s_assert_mm` 核验内存地址空间的分页布局。`scripts/check-p3s-include.sh` 负责检查头文件引用。持续集成测试可以用启动命令行参数 `p3s=on|off` 开关该功能。

下面是头文件重定向与 `asm/p3s.h` 的代码，最后一段用 `linux/cleanup.h` 定义了有作用域的远程地址空间守卫。

```c
/* arch/arm64/include/asm/p3s.h */
  static __always_inline struct mm_struct
  *p3s_current_mm(void)
  {
      if (likely(current))
            return unlikely(current->p3s_remote_mm) ?
                   current->p3s_remote_mm : current->mm;
      return NULL;
  }

  /* include/linux/p3s_user_pages.h */
  #define PAGE_SHIFT    mm_pte_shift(p3s_current_mm())
  #define PAGE_SIZE     (1UL << PAGE_SHIFT)

  /* Scoped RAII remote MM guard (linux/cleanup.h) */
  #define P3S_CONTEXT_REMOTE_MM(remote_mm) \
       CLASS(p3s_remote_mm,
  __UNIQUE_ID(p3s_rmm))(remote_mm)
```

## 子页切片与虚拟内存区域（VMA）的设计

![Compatibility of 4KB Applications on Large Page-Sized Systems · 5](images/p-5.png)

**跟踪切片**。在 `struct vm_area_struct` 中增加 `vm_slice_off`，记录 4 KB 切片在宿主 16 KB folio（内核管理的一组页）中的偏移。VMA 分割、扩展、合并及 `mremap` 时均保留该信息，移动时强制遵守 16 KB 的切片对齐要求。VMA 区间树以宿主 folio 覆盖的范围建立索引。

**文件映射与文件末尾保护**。页缓存统一用 16 KB folio 保存全部文件数据，避免缓存别名。原生进程用一个 16 KB 页表项（PTE）映射整块，兼容进程用四个 4 KB PTE 映射切片 0 至 3。最后一个 folio 内，如果子页缺页位置越过文件大小 `i_size`，`p3s_filemap_fault_check_eof()` 会检测到并发出 SIGBUS。`vma_folio_slice_bounds()` 把批量映射限制在 folio、VMA 和页表边界内。

**图例**：`libc.so` 的标准 16 KB folio 分为 0–4、4–8、8–12、12–16 KB 四片。文件只有 6 KB。兼容进程的 PTE 0 和 1 分别映射前两片，后两片已在文件末尾之外。在 8 KB 处访问切片 2 触发子页缺页，检查后发出 SIGBUS。原生进程的一个 PTE 则映射全部 16 KB。

**匿名缺页与主动整块写时复制**。首次匿名缺页时分配一个 16 KB 宿主 folio，并预先填充相邻切片。写入触发缺页时，写时复制直接复制整个 16 KB folio，防止切片碎片化和缺页风暴。

## 子系统集成：哪些功能要限制，哪些要适配

![Compatibility of 4KB Applications on Large Page-Sized Systems · 6](images/p-6.png)

多种粒度共存会让某些子系统变得复杂，或带来锁风险。我们禁用或绕过这些子系统，适配内存回收、进程管理和安全所必需的部分。

| 子系统 | 4 KB 兼容模式策略 | 原因与实现 |
|---|---|---|
| THP 和 hugetlbfs | 限制或拒绝 | PMD 合并与折叠后的三级页表遍历布局冲突；hugetlb 仅用于原生 16 KB 模式。 |
| KSM（相同页合并） | 限制并禁用 | 不允许对宿主 folio 不匹配的子页切片跨块去重。 |
| 非匿名 userfaultfd | 限制 | 限制共享内存和 hugetlb 的 uffd，防止 folio 锁死锁。匿名 uffd 获完整支持，可复制和移动 4 KB 切片。 |
| contpte 和快速 GUP | 绕过或加锁 | 绕过 contpte 合并；限制无锁快速 GUP，改走加锁路径，防止遍历子页时发生竞争。 |
| ARM64 MTE | 适配 | 按 4 KB 切片边界清除内存标记扩展标签。 |
| 交换和迁移 | 适配 | 在交换条目和页迁移过程中保留 4 KB 子页切片偏移。 |
| `/proc` 接口 | 适配 | maps、smaps 和 pagemap 按相应地址空间的页大小准确换算。 |

## Android 用户空间：两套 Zygote 与自动恢复

![Compatibility of 4KB Applications on Large Page-Sized Systems · 7](images/p-7.png)

**只 fork、不 exec 的难题**。Android 应用不调用 `execve()`，而是从 Zygote 派生，以共享预加载的 ART 运行时类，把温启动时间控制在 100 毫秒以内。但 MMU 的转换粒度（TCR_EL1.TG0）在 `execve()` 时就已绑定，进程运行期间不能改。

**专用的 `zygote_4k` 服务**。带上 `ADDR_PAGE_SIZE_4KB` 标志，通过 `execve()` 启动，实际使用 4 KB 的 TG0。第一个 4 KB 应用启动时才启动该服务，空闲时销毁以回收内存。另有两个次级 Zygote：隔离进程用 `app_zygote_4k`，Chromium 用 `webview_zygote_4k`。

**图示：运行时触发的三级自动恢复**。从 16 KB Zygote 派生的应用调用 `dlopen()` 加载动态插件或拆分功能模块，碰到按 4 KB 对齐、未满足大页对齐要求的原生库。

1. Bionic 动态链接器在崩溃前截获段对齐异常。
2. 链接器通知框架的 ActivityManager，图中还标出了包管理服务 PMS。
3. PackageManager 为该包做标记，在 AppInfo 中设置 `P3S_4KB`。应用通过 `zygote_4k` 干净地重新启动，改用真正的 4 KB 硬件地址转换。

## 混合模式的挑战

![Compatibility of 4KB Applications on Large Page-Sized Systems · 8](images/p-8.png)

**真机问题：PSCI 恒等映射不匹配**。CPU 退出空闲状态时，`__cpu_replace_ttbr1()` 发生一级地址转换故障（ESR `0x96000005`）。

内核恒等映射 `idmap_pg_dir` 按原生 16 KB 格式编译。如果挂起前运行的是 4 KB 进程，从 PSCI 挂起状态唤醒时，`cpu_do_resume()` 会把 TG0 恢复为 4 KB。此时启用 16 KB 恒等映射，硬件立即报地址转换故障。修复方法是让 CPU 从空闲状态恢复时，先强制把 TG0 设为 16 KB，再启用 `idmap_pg_dir`。

| 子系统难题 | 混合模式下的情况 | 当前实现与后续上游工作 |
|---|---|---|
| 反向映射（rmap） | 同一个 16 KB folio 同时被 16 KB 和 4 KB PTE 引用，遍历时要兼顾两者 | `page_vma_mapped()` 匹配 16 KB folio 内的 4 KB 子页 PTE，并跟踪子页映射计数。 |
| 脏页跟踪与回写 | 以 4 KB PTE 标脏，以 16 KB folio 回写 | 汇总子页脏状态；正在评估按子页回写，以减少闪存写放大。 |
| 内存规整与迁移 | 移动一个跨进程、最多关联四个 4 KB PTE 的 16 KB folio | 批量原子解除多个切片的映射；`migrate_page()` 保留 `vm_slice_off`。 |
| 直接 I/O 与快速 GUP | DMA 单独固定子页 | 跟踪子页切片的固定状态，限制无锁快速 GUP 以避免竞争。 |

## 验证进度、上游计划与问答

![Compatibility of 4KB Applications on Large Page-Sized Systems · 9](images/p-9.png)

| 平台 | 目标或分支 | 状态 | 测试与核验范围 |
|---|---|---|---|
| Linux 内核 | `android17-6.18-p3s`（`topic:p3s_v1`） | 补丁已发布 | TCR 切换、折叠后的三级页表遍历、`vm_slice_off` 和 `p3s_remote_mm` 的 RAII 上下文。 |
| 虚拟设备持续集成 | `aosp_cf_arm64_phone_p3s` | 自动化持续集成 | 16 KB 内核配 4 KB 根文件系统的启动、冒烟、压力和重启测试套件。 |
| 内存管理自测 | `tools/testing/selftests/mm` | 已适配并通过 | 内存管理自测已适配 4 KB 兼容页大小。 |
| 框架 | Android 17 平台 | 进行中 | PMS 扫描、ProcessList 路由、按需管理 `zygote_4k` 生命周期。 |
| 应用 | 热门游戏 | 已完成 | 热门游戏可在 P3S 模式下运行。 |

**总结**

- 原生应用零额外开销：原生 16 KB 应用保留全部性能收益，启动更快、画面卡顿更少，低内存时被杀掉的进程更少。
- 生态兼容性达 100%：旧版 4 KB 软件通过真正的 ARMv8-A MMU 地址转换（TG0 为 4 KB）无缝运行。

**问答与讨论**：Gerrit 主题链接如下。

<https://r.android.com/q/topic:p3s_v1>
