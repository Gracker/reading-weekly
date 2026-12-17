# 客座文章：COZ 与采样分析器的对比

------------------------------------------------------------------------

这是一篇由 Mark Dawson 撰写的客座文章：

> Mark E. Dawson, Jr. 是一位资深性能工程师，在金融科技行业的系统架构和低延迟开发方面有超过 10 年的经验。闲暇时他喜欢在著名的 Windy City Boxing Gym 打拳，也是 Wu Tang Clan 的忠实粉丝。

正如 Denis 在他那篇[《多线程应用的性能分析》](https://easyperf.net/blog/2019/10/05/Performance-Analysis-Of-MT-apps)中提到的，对多线程应用做性能分析和单线程应用不一样：单线程应用只有一条流经 CPU 微架构的执行流，可以直观地追踪、清楚地找出卡点，很适合自顶向下的心智模型。但对多条流并发执行的多线程软件来说，任意线程执行流中的卡点可能对整个应用的关键路径毫无影响，这就给采样分析器留下了盲区。

举个例子：一个多线程应用要响应金融交易所（比如 CME 或 NYSE）的交易信号、执行下单（比如 BUY 或 SELL）。朴素的实现可能会专门用一个线程忙轮询网卡，抓取包含交易所行情消息的 UDP 组播包，然后把它放进一个软件队列，由第 2 个线程取出处理、寻找有趣的信号，同时第 3 个线程等待被触发去发送 BUY 或 SELL 订单。最忙、最常在 CPU 上运行的指令会来自第 1 个线程，因为它在紧凑的循环里自旋、不停从网卡抓包——结果，采样分析器（比如 Linux perf、Intel VTune 或 AMD uProf）肯定会把你指向那个方向。然而真正的目标是确保应用在观察到有利信号后能尽量快地发单（称为「tick 到交易延迟」，tick-to-trade latency）。那条代码路径执行得相对不频繁，使得采样分析器基本失效。这正是 COZ 的用武之地。

[COZ](https://github.com/plasma-umass/coz) 是一种新型剖析器，填补了传统软件剖析器留下的空白。它用一种叫做「因果剖析」（causal profiling）的新技术：在应用运行期间做实验，通过虚拟地加速某些代码段来预测特定优化的效果。它实现这种「虚拟加速」的办法是插入停顿，把其他所有同时运行的代码拖慢。这其实挺巧妙。你可以在[这里](https://arxiv.org/pdf/1608.03676v1.pdf)读到全部内容。来看个例子。

我用了 [C-Ray 基准测试](https://openbenchmarking.org/test/pts/c-ray)，它是个简单的光线追踪器，每核起 16 个线程（可识别的核数可通过 `NUM_CPU_CORES` 环境变量配置），生成 1600 x 1200 的图像。目标机器是双路 Skylake Gold 6154 CPU，共 36 核，跑 CentOS 7.3.1611。我用的是系统自带的 GCCv4.85，在安装脚本 `install.sh` 原有编译选项（`-O3`）基础上加了 `-g -fno-omit-frame-pointer -ldl`^1^。我还把 `NUM_CPU_CORES` 设为 '3'，逼出更长的运行时间，好给 COZ 足够的实验时间。运行 install.sh 会编译程序并生成一个叫 c-ray 的 Bash 驱动脚本。我是这样执行的：

```
mdawson@labmach01:~$ ./c-ray
```

运行该命令 10 次，平均耗时 31.07 秒。

接着，我按[这里的](https://github.com/plasma-umass/coz)说明下载并构建了 COZ。我在 `pthread_create` 里找到了提供给每个线程的函数，它叫 `thread_func`。在该函数内，我找到了包住主力函数 `render_scanline` 的循环。因为我想确定需要做什么优化才能让 `render_scanline` 尽快执行，我把宏 `COZ_PROGRESS` 放在紧跟在调用 `render_scanline` 之后的那一行：

```
656 void *thread_func(void *tdata) {
657         int i;
658         struct thread_data *td = (struct thread_data*)tdata;
659
660         pthread_mutex_lock(&start_mutex);
661         while(!start) {
662                 pthread_cond_wait(&start_cond, &start_mutex);
663         }
664         pthread_mutex_unlock(&start_mutex);
665
666         for(i=0; i<td->sl_count; i++) {
667                 render_scanline(xres, yres, i + td->sl_start, td->pixels, rays_per_pixel);
668 +               COZ_PROGRESS
669         }
670
671         return 0;
```

然后，在 c-ray 的 Bash 驱动脚本里，我在第 4 行前面加上 `coz run ---`，使整行变成：

```
coz run --- ./c-ray-mt -t $RT_THREADS -s 3840x2160 -r 16 -i sphfract -o output.ppm > /tmp/c-ray.out 2>&1
```

随后再跑一次基准测试，完成后 COZ 在当前工作目录里生成了一个名为 `profile.coz` 的文件——这个文件包含 COZ 的所有性能估计以及与之关联的源码行号。把 `profile.coz` 画出来的输出如下：

![](articles/a68/images/a68-001.png)

它指出 `c-ray-mt.c` 的第 `540` 行是提升整体应用性能的首要着力点。按图，如果我们把那一行的性能提高 20%，COZ 预期 C-Ray 基准测试的整体应用性能相应提升约 17%——到那一行改进约 45% 时，按 COZ 的估计，对应用的影响开始趋于平缓。下面是 `c-ray-mt.c` 的第 `540` 行：

```
525 /* Calculate ray-sphere intersection, and return {1, 0} to signify hit or no hit.
526  * Also the surface point parameters like position, normal, etc are returned through
527  * the sp pointer if it is not NULL.
528  */
529 int ray_sphere(const struct sphere *sph, struct ray ray, struct spoint *sp) {
530         double a, b, c, d, sqrt_d, t1, t2;
531
532         a = SQ(ray.dir.x) + SQ(ray.dir.y) + SQ(ray.dir.z);
533         b = 2.0 * ray.dir.x * (ray.orig.x - sph->pos.x) +
534             2.0 * ray.dir.y * (ray.orig.y - sph->pos.y) +
535             2.0 * ray.dir.z * (ray.orig.z - sph->pos.z);
536         c = SQ(sph->pos.x) + SQ(sph->pos.y) + SQ(sph->pos.z) +
537             SQ(ray.orig.x) + SQ(ray.orig.y) + SQ(ray.orig.z) +
538             2.0 * (-sph->pos.x * ray.orig.x - sph->pos.y * ray.orig.y - sph->pos.z * ray.orig.z) - SQ(sph->rad);
539
540         if((d = SQ(b) - 4.0 * a * c) < 0.0) return 0;
```

它在算一个平方、做几次乘法，再对几个 double 做一次减法。「perf annotate」显示这一行生成的汇编是什么？

``` asm
    7.01 :        401717:       mulsd  %xmm14,%xmm1
   11.15 :        40171c:       subsd  %xmm1,%xmm7
    9.10 :        401720:       ucomisd %xmm7,%xmm12
    4.68 :        401725:       ja     401788 <shade+0x298>
```

有一条减法指令依赖前面的乘法，因为共用了寄存器 `%xmm1`。这段代码简直在喊着要用融合乘加（Fused Multiply Add，FMA）指令来加强——好吧，在这个例子里是融合乘减。

我费了不少劲想让编译器**只**为第 `540` 行生成 FMA，从用通用的 `STDC FP_CONTRACT` pragma 到用 Clang 专属的 pragma——两个对我都没用。于是我只好把 `-mfma` 加到编译选项里，结果它不但把第 `540` 行的汇编换成了 FMA，也改了同一文件里前面几行。这让验证 COZ `profile.coz` 图预测值的准确性变得有点麻烦。现在我们看看用 `-mfma` 选项编译后生成的汇编：

``` asm
   12.82 :        4016db:       vfmsub231sd %xmm1,%xmm1,%xmm0
   12.10 :        4016e0:       vucomisd %xmm0,%xmm10
    5.55 :        4016e4:       ja     401741 <shade+0x1f1>
```

归因于使用 FMA 的那段汇编的 perf 采样数是 `641,916`，而未优化那段是 `955,280`——改进了 33%。按 COZ 的图，这应该转化为整体应用性能提升 20-30% 之间。我用启用 FMA 的新二进制跑，测得运行时长 23.43 秒（原来是 31.07 秒），即提升 25%，COZ 的评估相对准确。

在这个例子里，COZ 和 Linux perf 对瓶颈来源的判断一致，因为这个基准测试的工作负载类型很适合采样。下次我们会看一个工作负载：perf 指向的代码只是最常在 CPU 上运行，却和应用的 critical path 性能关系很小。白皮书[「COZ: Finding Code that Counts with Causal Profiling」](https://arxiv.org/pdf/1608.03676v1.pdf)提供了几个流行开源应用的例子，其中 COZ 揭示了被采样分析器低估的关键路径瓶颈区域。

1.

    运行 COZ 需要选项 `-ldl`，因为它要用 dlopen() 干活。↩︎
