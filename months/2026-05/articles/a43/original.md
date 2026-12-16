# LSF/MM/BPF系列：Yang Shi针对ARM64的this_cpu_ops优化

萨格勒布机场，余与 Yang Shi作别，一人赴旧金山，一人归南半球。相逢本已不易，离别更添怅然。为纪念此段珍贵情谊，故首篇先述Yang Shi所提出的 this_cpu_ops 优化。

---

我们将陆续推出 #2026LSF/MM/BPF 解析系列。

萨格勒布机场，余与 Yang Shi作别，一人赴旧金山，一人归南半球。相逢本已不易，离别更添怅然。为纪念此段珍贵情谊，故首篇先述Yang Shi所提出的 this_cpu_ops 优化。

世界之大，浩渺如星海；而内核开发者的圈子却小得出奇，我们穷尽地球一圈，最终映入眼帘的仍是那几张面孔。Yang Shi老师曾在 Wind River 与吴章金老师并肩共事；在阿里时期，与被誉为"内核神医"的谢宝友老师（银河雷神 OS 作者）共同攻坚；在 Twitter 期间亦活跃于一线技术实践；近些年来，则转战 Ampere，专注于 ARM64 服务器架构的深入研发。

![](articles/a43/images/a43-001.jpg)

在Linux 内核中，每个 CPU 都有自己独立的一块内存区域用于存放 Per-CPU 数据。在x86_64情况下，每个CPU通过将各自的gs 寄存器指向这块特定区域的基地址，CPU 就可以用同一条指令访问到属于自己的私有数据。

![](articles/a43/images/a43-002.png)

（本图由Gemini绘制）

参考https://www.kernel.org/doc/Documentation/this_cpu_ops.txt，对于x86处理器而言，由于segment寄存器的存在，this_cpu_*操作可以一条指令完成，这个过程是原子的。

```c
 DEFINE_PER_CPU(int, x);int z; z = this_cpu_read(x);
```

它的指令是：

```c
mov ax, gs:[x]
```

再比如：

```c
this_cpu_inc(x)
```

它的指令是：

```c
inc gs:[x]
```

但是若arch没有segment寄存器呢，则这个过程会比较复杂：

```c
int *y;int cpu;cpu = get_cpu();y = per_cpu_ptr(&x, cpu);(*y)++;put_cpu();
```

其中get_cpu()和put_cpu()的典型实现是：

```c
#define get_cpu() ({ preempt_disable(); __smp_processor_id(); })#define put_cpu() preempt_enable()
```

这里需要关闭抢占（也同时关闭了migration），求per-cpu变量的真实地址，最终重新开启抢占（也同时开启了migration）。其中的per_cpu_ptr则定义为：

```c
#define per_cpu_ptr(ptr, cpu)                                           \({                                                                      \        __verify_pcpu_ptr(ptr);                                         \        SHIFT_PERCPU_PTR((ptr), per_cpu_offset((cpu)));                 \})
```

需要通过 __per_cpu_offset[] 为特定的percpu变量地址ptr加上当前 CPU的偏移量，才能定位到当前 CPU 的那份副本：

![](articles/a43/images/a43-003.png)

（本图针对Yang Shi slides[1]的原图进行了修正）

注意__per_cpu_offset[]针对每个CPU的值都不一样， 所以求最终地址

```c
SHIFT_PERCPU_PTR((ptr), per_cpu_offset((cpu)));
```

的过程中，如果task飞到了别的CPU，则一切难以预料。

有兴趣的童鞋可以在自己的arm64上面尝试如下代码，跟踪xyz这个per-cpu变量在每个CPU具体的虚拟地址的转换过程：

![](articles/a43/images/a43-004.png)

笔者在qemu里面打印出来的值是：

![](articles/a43/images/a43-005.png)

Yang Shi想在非x86平台上，去掉这个preempt disable/enable以及求xyz在每个CPU具体地址依赖__per_cpu_offset[]数组的过程。Yang Shi 的核心建议是：

让 this_cpu_*() API 将 percpu allocator 返回的 offset转换成一个在所有 CPU 上都相同的 pointer 值，但该pointer 会根据当前 CPU 映射到不同的物理内存。这样 percpu access 就不再需要：

- preempt_disable()/enable()

- __per_cpu_offset[]

当前问题是现在 percpu pointer 需要：base + __per_cpu_offset[smp_processor_id()]，而 CPU migration 会导致 pointer 失效，所以percpu access 需要关闭抢占。而新方案让同一个 percpu pointer 在所有 CPU 上具有相同的虚拟地址，但通过 CPU本地的虚实转换映射到不同 CPU 的 不同物理地址。

这里提出了严峻的挑战，就是每个CPU需要有单独的kernel page table，尽管里面绝大多数内容应该是一模一样的（应该也是可以共享的），除了local mapping的这些percpu数据以外。

页表的显著变化是：

![](articles/a43/images/a43-006.png)

上图中的![](articles/a43/images/a43-007.png) APIs的兼容，这个原先的global mapping也还是留着的，不同于this_cpu_*，per_cpu_ptr()还是针对不同的CPU编号以不同的虚拟地址访问同一个percpu变量的，它主要用于遍历、初始化等场景，比如：

```c
for_each_possible_cpu(cpu)       *per_cpu_ptr(my_count, cpu) = 0; 
```

简单来说，现在的情况是：

![](articles/a43/images/a43-008.png)

求具体每个特定percpu变量在特定CPU虚拟地址的过程不再需要依赖一个数组，而只是简单的：

![](articles/a43/images/a43-009.png)

这个__per_cpu_local_off在各个CPU是一样的（关闭抢占也不再必要），当然它们对应的物理页面的位置确实是不同的。

RFC patchset[2]展示了很大的性能提升，在160 core AmpereOne 7.1-rc1 （4KB page size）情况下，

Kernel build

- make --j160编译内核

1. 13% - 18% sys time improvement
2. 3% - 7% wall time improvement

- stress-ng vm ops

```c
stress-ng --vm 160 --vm-bytes 128M --vm-ops 100000000
```

6% - 8.5%提升。

时代更迭如洪流奔涌，AI 亦加速其变幻莫测的轨迹，一切都在极速重塑之中。纵使如此，他日，内核码农仍将在同一时空再度相聚。

参考文献

[1]https://lore.kernel.org/linux-mm/cdce23e4-3788-48c4-a3f5-e9b8f93ff4ef@os.amperecomputing.com/2-percpu_LSF2026.pdf

[2]https://lore.kernel.org/linux-mm/20260429170758.3018959-1-yang@os.amperecomputing.com/
