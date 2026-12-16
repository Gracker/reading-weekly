本书编者说明（SPEC CPU2026 首次全面特性分析：更大的指令cache压力）

体裁：论文解读（微信公众号，作者未在剪藏正文署名；解读对象为 arXiv 2605.03713《SPEC CPU2026: Characterization, Representativeness, and Cross-Suite Comparison》，称经论文第一作者 Dr. Li review）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（Cubox 代理解码回原尺寸）与 Cubox 导出结构恢复（列表标记、代码围栏、破折号、反转义、平台名片剔除）由 AI 辅助完成；原作者文字未改写，中文源不造英文、不生成 translation.md。

同源核对：微信原站（mp.weixin.qq.com）对本篇 URL 的直接 GET（跟随跳转）落到 wappoc_appmsgcaptcha「环境异常」验证页，按来源止损登记，未重试、未用浏览器绕过；原站首尾、章节、脚注与版本未能独立比对，original.md 以 Cubox 剪藏正文为准。发表日期未能核得，source.json 的 published 留空（Cubox 文件名日期为收藏／剪藏日期，不作发表日）。

来源身份：初筛指出所引论文 arXiv 2605.03713 不在本期论文 lane，须另补；本篇为论文解读，非论文全文。

结构恢复：「------」1 处恢复为「——」；正文中「**++CPU2026++** **++与++** ……」为微信编辑器的加粗／高亮残留标记，按剪藏原样保留（与 2026-05 前包 C041 同一公众号体例）。恢复前后压平文本相等。

保留的平台／作者标记：第 3 行为微信自动摘录导语（「SPEC CPU 2026，特性分析，更大的前端和指令cache压力」），保留并在其后保留「---」。

原作者缺陷记录（未改）：「L1 iTLB MPMI」「dTLB MPMI」应为 MPKI（与上下文 MPKI 不一致），按原文保留。

原图：Cubox 代理 URL 解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 4 张（images/01–04：论文标题页式截图与 L1I$/L2 等数据图）。

配图读图记录（独立读图通道 openai-codex/gpt-6.1-sol，证据存包外 vision/<ref>-<n>.json；已读 4/4 张）：

- images/a42-001.png（938×310）：类型：表格（英文表格图片）。 标题： Table 4: Representative subset per group and accuracy. 表格内容： Group Subset workloads Accuracy --------- int_rate 750.sealcrypto_r, 7…
- images/a42-002.png（1468×1248）：图片类型与内容 类型：信息图（多面板柱状统计图）。 图片按 6 列、8 行排列，比较不同基准测试的指令比例和缓存、分支、TLB 等指标。柱子分别使用蓝色、橙色、绿色和紫色；各组末尾有黑色边框、斜线填充的 geo-mean 柱。 图中没有标注各柱子的具体数值，因此以下仅转写可见文字与坐标刻度，不根据柱…
- images/a42-003.png（1870×808）：图片类型 截图：包含论文中的统计图表和英文图注。上半部分为三组箱线图，下半部分为两组柱状图。 可见文字转写 上方左侧图 标题： text SPEC Score 纵轴标题： text Norm. to gcc-13 纵轴刻度（从上到下）： text 2.0 1.5 1.0 图例： text gcc-1…
- images/a42-004.png（1280×602）：类型：横幅式宣传图片。 画面描述：背景为蓝、青、紫色霓虹光效的电路板，中央是一枚芯片。左上角有网格和红色上升曲线图标，上方为大号“SPEC”字样，下方为“CPU 2026”。 可见文字转写： - SPEC - SM（位于“SPEC”右上方的小字） - CPU 2026 - 右下角水印：[unclea…
