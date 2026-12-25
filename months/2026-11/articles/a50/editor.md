两张图都是说明图。亲和性图脚注写依据 flutter/flutter #195071 和 issue #195070，芯片是 SM8850。修复前 Raster 只用 CPU 6–7；CPU 0–5 为 3.63 GHz、capacity 762，标成排除，CPU 6–7 为 4.61 GHz、capacity 1024。修复后 CPU 0–7 都可用。

柱状图写明是同一 issue 的应用侧 sched_setaffinity 对照，不是编进引擎的基准。场景为 Profile、Impeller Vulkan。原亲和性对全核：网格滚动 1.25 ms 对 1.00 ms，-20%；详情页滚动 1.48 ms 对 1.24 ms，-16%；标签切换 1.74 ms 对 1.38 ms，-21%。正文里超过 12 ms 的帧从 7 个减到 2 个，这张图没有。

数字来自这一颗 SM8850 上的补丁测量。Cortex-A520 相对 X4 的 Capacity 是 37%，低于文中 50% 的门槛，传统大小核不会走这次放宽。Capacity 读不到，或所有核心报同一个值，仍用旧的频率分组。后台线程的分组没有改。
