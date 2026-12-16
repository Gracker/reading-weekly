本书编者说明（Chinasys2026：荣耀等的ATOMSCENE—基于原子场景的资源管理）

体裁：论文解读（微信公众号，作者未在剪藏正文署名）。解读对象为 ChinaSys 2026 论文 AtomScene: Task-Aware Resource Management for Modern Mobile Systems via Atomic Scene Perception（Ligeng Chen、Jinrui Zhang、Lizhi Sun、Xing Liu、Shucheng Gao、Pengkai Li、Hao Wu、Ju Ren；荣耀、中南大学、清华大学、南京大学）。

AI 辅助范围：篇首总结、本编者说明、图片本地化与 Cubox 导出结构恢复（列表标记、表格、代码围栏、破折号、引号、反转义）由 AI 辅助完成；原作者文字未改写，不补译、不造英文。

同源核对：微信原站（mp.weixin.qq.com）对本篇 URL 的直接 GET（跟随跳转）落到 wappoc_appmsgcaptcha「环境异常」验证页，Wayback available API 无该 URL 快照；按来源止损登记，未重试。原站首尾、章节、脚注与版本未能独立比对，original.md 以 Cubox 剪藏正文为准。发表日期未能核得，source.json 的 published 留空（Cubox 文件名日期为收藏／剪藏日期，不作发表日）。

论文出处：公开检索只在一作单位作者主页（hackhao.github.io）的发表列表里确认了题名与 ChinaSys 2026，未检得 PDF；本篇按解读收录，无论文原文可供核对。

结构恢复：「实现开销」表被逐格换行，已按表头 4 列重建为 4 行（触发器检查／ViewTree 结构路径／视觉兜底路径），重建后与剪藏文本相等，列边界按表头推断；两处「\<」反转义；ViewTree 识别器下「譬如」后两条子项之间有一个导出器留下的空 HTML 注释，已移除；「触发和识别精度」「收益呈现」两处小节标题在剪藏中丢失标题标记，未改。作者引语 "Since its commercial launch in September 2025, it has been deployed on over 30 million mobile devices" 为作者所引原文英文，后接作者中译，按剪藏保留。

数据核对：正文「平均帧率从 49.11 FPS 升至 54.04 FPS」「严重卡顿从 29 次降至 14 次」与 images/07 表 4 的三次运行均值／合计一致（前 43.675、48.580、55.079，后 51.533、53.272、57.316；Severe Stalls 前 15+12+2，后 7+6+1）；「断网恢复由 7 秒缩短到 4 秒」「砍掉约 50mA」未见于图中表格，为作者所引论文正文，编者未核。

原图：Cubox 代理 URL 解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 7 张均来自论文：images/01 为论文题名与作者栏（含作者单位联系邮箱，属论文公开信息）；images/02 表 1、images/03 图 1、images/05 准确率表、images/06 表 3、images/07 表 4 为英文表格／示意图；images/04 为解读作者自制的中文识别流程图。信息型配图已逐张用独立读图通道转写（路由与每图证据存包外 vision/），转写结果用于核对覆盖与隐私，不进入作者正文。

编者图中文字转写与中译（AI 辅助读图，表格按原行列转写）——images/02 表 1「AtomScene 定义的原子场景类别」：Live Streaming（直播）——持续解码／渲染、对网络敏感、强依赖 QoE；Short Video（短视频）——突发交互伴持续播放／渲染需求；Short Video Paused（短视频暂停）——媒体页保留但播放暂时不活跃；Image-and-Text Short Video（图文短视频）——混合信息流，动态强度低于活跃视频；Landscape Video（横屏视频）——全屏播放，持续解码与显示需求；Chat（聊天）——延迟敏感交互，轻量持续需求；Reading（阅读）——基本静态，计算／渲染压力低；Static Content Loading（静态内容加载）——过渡态，动态刷新有限；Dynamic Content Loading（动态内容加载）——过渡态，有活跃更新或流式插入；Mini-Program（小程序）——内嵌异构运行时，结构可观测性弱。

images/03 图 1「ATOMSCENE 的工作流程」：上半 Atom Scene Perception（原子场景感知）：Get View-Tree（取视图树）、Read_Frame_Buffer（读帧缓冲）→ Dynamic UI/Screenshot Access（动态 UI／截图访问）、Feature Engineering & Data Processing（特征工程与数据处理）：Layout／Statistics／View-Type／Content Feature（布局／统计／视图类型／内容特征），Frame Resize、Partial Hidden（帧缩放、局部遮挡）→ Real-Time Inference（实时推理）：Boosted Cart-Tree、MobileNet Vx、MobileOne → Streaming／Video／IM／News（直播／视频／即时通讯／新闻）；下半 Real-Time Resource Requirement（实时资源需求）：<Short Video>／<Static Page>／<Live Streaming>／<Dynamic Page>（短视频／静态页／直播／动态页）对应的 SoC Frequency Pattern（SoC 频率模式）与 Network Package Pattern（网络包模式）。手机界面缩略图细字不可辨。

images/05 准确率表（应用｜触发准确率｜ViewTree 识别｜CV 识别）：Douyin 98.08%｜90.72%｜94.23%；WeChat 100.00%｜90.00%｜90.72%；Taobao 100.00%｜90.40%｜90.16%；Pinduoduo 100.00%｜93.81%｜91.21%；Kuaishou 100.00%｜93.51%｜96.04%；Baidu 100.00%｜90.11%｜93.75%；QQ 96.81%｜90.00%｜91.49%；JD 98.17%｜94.95%｜95.41%；Xiaohongshu 100.00%｜93.27%｜94.55%；Weibo 95.74%｜94.90%｜92.55%；Fanqie Free Novel 100.00%｜90.99%｜96.43%；Bilibili 100.00%｜97.78%｜95.89%；Kugou Music 100.00%｜94.29%｜96.43%；Tencent Video 100.00%｜93.60%｜100.00%；Hongguo Free Video 100.00%｜86.44%｜97.46%；Xigua Video 100.00%｜84.03%｜96.74%。

images/06 表 3「接入原子场景感知前后网络问题检测召回率（短视频与直播任务）」：High Latency（高延迟）88%→94%（+6%）；Packet Loss（丢包）40%→73%（+33%）；Rate Limiting（限速）73%→88%（+15%）；Weak Signal（弱信号）62%→85%（+23%）。

images/07 表 4「直播场景温控特赦前后性能对比」（平均 FPS｜轻微卡顿｜明显卡顿｜严重卡顿）：Before Run 1 43.675｜37｜43｜15；Run 2 48.580｜26｜26｜12；Run 3 55.079｜19｜18｜2；After Run 1 51.533｜10｜27｜7；Run 2 53.272｜17｜18｜6；Run 3 57.316｜9｜7｜1。
