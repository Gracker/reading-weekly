本书编者说明（LSF/MM/BPF系列：Yang Shi针对ARM64的this_cpu_ops优化）

体裁：技术解析（微信公众号，作者未在剪藏正文署名；LSF/MM/BPF 2026 系列首篇，讨论 Yang Shi 的 this_cpu_ops 优化 RFC）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（Cubox 代理解码回原尺寸）与 Cubox 导出结构恢复（列表标记、代码围栏、破折号、反转义、平台名片剔除）由 AI 辅助完成；原作者文字未改写，中文源不造英文、不生成 translation.md。

同源核对：微信原站（mp.weixin.qq.com）对本篇 URL 的直接 GET（跟随跳转）落到 wappoc_appmsgcaptcha「环境异常」验证页，按来源止损登记，未重试、未用浏览器绕过；原站首尾、章节、脚注与版本未能独立比对，original.md 以 Cubox 剪藏正文为准。发表日期未能核得，source.json 的 published 留空（Cubox 文件名日期为收藏／剪藏日期，不作发表日）。

结构恢复：4 空格缩进的 11 段代码／宏／命令恢复为 10 个围栏（c）；「*」加缩进「make --j160编译内核」「stress-ng vm ops」合并为列表；「1.／2.」加缩进的重复编号合并为编号列表；空列表号「3.」1 处删除；「\[」「\]」「\*」反转义 12 处。围栏恢复前后压平文本相等断言见 scripts/check_fidelity.py（C053 仅删 1 个空编号，无新增或缺失文本）。

未恢复的缺口（需原站，已记录不改）：C 代码被 Cubox 压平成单行（如「DEFINE_PER_CPU(int, x);int z; z = this_cpu_read(x);」与 per_cpu_ptr 宏的三行被拼成一行），无同源无法还原原始换行，按剪藏保留；两处列表层级（Kernel build／stress-ng vm ops 下的子项）被压平。

原作者标注（未改）：「（本图由Gemini绘制）」为 images/02 的图注；「（本图针对Yang Shi slides[1]的原图进行了修正）」为 images/03 的图注；images/02 为 AI 生成图，图中文字与事实未核。

参考文献：[1] LSF2026 percpu slides（lore.kernel.org，Ampere）、[2] RFC patchset（lore.kernel.org/linux-mm/20260429170758…），编者未访问核对。

原图：Cubox 代理 URL 解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 9 张（images/01–09；images/07 为 106×14 的行内 API 名小图，嵌在正文句中）。

配图读图记录（独立读图通道 openai-codex/gpt-6.1-sol，证据存包外 vision/<ref>-<n>.json；已读 9/9 张）：

- images/a43-001.jpg（1706×1280）：图片类型 照片：会议室内的演讲现场，右侧投影幕上显示一页英文幻灯片，左下方有演讲者、笔记本电脑和麦克风，上方可见天花板与大型吊灯。 可见文字逐字转写 以下按幻灯片从上到下的顺序转写，保留原文大小写及措辞： text Design • The “local mapping” requires mapp…
- images/a43-002.png（1408×768）：图片类型与内容 这是一张信息图／技术示意图，展示 Linux 中 x86_64 如何使用 GS 寄存器访问每个 CPU 各自的内存区域。左右分别是 CPU Core 0 和 CPU Core 1，下方通过指令解码、有效地址计算和读取流程连接对应的 Per-CPU 数据区域。 可见文字逐字转写 以下按…
- images/a43-003.png（1141×728）：类型：信息图（内存地址与 CPU 对应关系示意图）。 图片描述：左侧是一个四行单列表格，各行地址通过箭头指向中央的加号圆圈；圆圈上方标注起始地址。圆圈右侧的箭头分别指向右侧纵向区域中的 CPU 0 至 CPU 3。 所有可见文字（按区域转写）： 左侧表格上方： text __per_cpu_offs…
- images/a43-004.png（2060×876）：类型：代码截图。黑色背景，代码使用青色、绿色和黄色高亮，未见编辑器菜单、行号或其他界面元素。 可见文字转写： c DEFINE_PER_CPU(int, xyz); static ssize_t xyz_store(struct kobject kobj, struct kobj_attribute…
- images/a43-005.png（2514×272）：类型：终端截图，黑色背景、白色等宽文字，显示四行 CPU 相关日志。左下方有灰色短横光标。 可见文字逐字转写： text [ 13.194194] cpu:0 start: ffff8000820f02a0 per-cpu-offset:ffff8000736a7000 per-cpu-addres…
- images/a43-006.png（1838×1220）：类型：信息图（内核页表与物理内存映射的前后对比示意图）。 画面描述：左侧为“Before”，一个内核页表通过黑色箭头映射到物理内存中的 CPU 0—CPU 3 区域；右侧为“After”，四个 CPU 各有一个内核页表，分别标示全局映射和局部映射。局部映射用红、紫、绿、蓝色区分，中间有箭头表示从左侧…
- images/a43-007.png（106×14）：未收到可查看的图片，仅看到文本：0xffffc80000000000。 因此无法判断图片类型、转写图中文字，或确认是否含敏感信息。请重新上传图片。
- images/a43-008.png（1934×1000）：图片类型与内容 类型：信息图／技术示意图。 图片以不同颜色的矩形和箭头，展示 CPU0～CPU3 的 percpu 数据物理页、虚拟地址，以及 global mapping 与 local mapping 的关系。左下为兼容逻辑，右下为新逻辑。 全部可见文字转写 以下按区域及从左到右的顺序列出，保留…
- images/a43-009.png（1674×608）：类型：代码差异截图（diff）。白色圆角区域内显示 C 语言宏定义；绿色带 + 的行为新增内容，红色带 - 的行为删除内容，深蓝色为上下文内容。 可见文字转写： diff +define local_cpu_ptr(ptr) \ +({ \ + __verify_pcpu_ptr(ptr); \ +…
