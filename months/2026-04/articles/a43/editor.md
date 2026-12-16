# 编者说明

## 版本与来源

- 所收 PDF 为 arXiv:2603.17259v1（2026-03-18，MobiCom '26 版式，DOI 10.1145/3795866.3796690），与 arXiv 最新版一致。arXiv 页面只标非独占分发许可，没有 CC 许可链接；ACM 版本的许可另核。
- `original.md` 由 PDF 文本抽取重排，双栏页脚的会议信息在抽取文本中会重复出现；公式为线性文本，排版以 PDF 为准。22 张图表按页面区域截取。

## AI 辅助范围

- `translation.md` 来自 2026-07-01 的补译回填，原档头记录翻译模型 deepseek-chat，逐页翻译 15 页（63,413 字符）。本次核对：正文覆盖摘要、1 到 7 节；参考文献受双栏抽取影响逐条交错，难以阅读，在译文末尾补入原文全部参考文献（英文，编者补入）。
- 原目录另有 `02-翻译.md`（2026-04-02，摘要级），不进读本。原目录没有 `metadata.json`，输入清单写的 `metadata_json: false` 属实。
- `03-精读.md` 写于 2026-04-02，frontmatter 含 title、date、tags、original 链接，为「核心问题 / 创新点 / 关键实验数据解读 / 局限性 / 可执行映射」结构。
- 篇首总结、本说明、图表转写由 AI 在本轮生成，读图路由同前。

## 精读稿质量核

- 数字核对：86.6% 的 GB 级冷启动超过 1 秒、最多降 66.5%（2 秒到 690 毫秒）、100 天内 95% 启动在 1 秒内、33.7% 到 43.6%、预加载预算 100MB、小文件 128KB 以下占 I/O 91% 与内存约 3%、Qwen2.5 2027 → 717 毫秒、PUBG 1689 → 972、TikTok 1126 → 794、后台存活 7/17 → 13/17、车载 4.3 秒 → 2.0 秒（53.4%）、朴素组合慢 14.4%，均能在原文找到。
- 精读「Qwen2.5 ... I/O 吞吐量提升 1.92 倍」有出处：§6.4 写 Qwen2.5 场景下吞吐提高 1.92× 与 1.58×。原文另有三处 1.92 含义不同：§2 与 §4.2 的 1.92 是匿名页与文件页的数量比，摘要的 2.35× 是整体 I/O 吞吐提升。读原文时按上下文区分。
- 精读「可执行映射」提到 SmartPerfotto 与 Perfetto trace 点，这是精读者自己的工具映射，不是论文内容。

## 图表转写

**图 9　AppFlow 工作流**

- 三个编号模块：① Selective Fine-Grained File Preloader（App-level，分 Before-launch 与 During-launch 两条路径，指向 Launched apps 的文件图标）；② Adaptive Memory Reclaimer（Page-level，含 File-backed page reclaimer 与 Anonymous page reclaimer；向上箭头 Maximize reclaim efficiency，向下箭头 Re-balance memory pages）；③ Context-Aware App Killer
- 预加载器到文件页回收器之间有绿色连线，标 Protect preloaded files
- 顶部 Flash 与 DRAM 两个区域；GB-scale app files 经灰色大箭头进入 ①

**图 4　内存可用量对启动时间的影响**

- 纵轴 Launch time(ms)，刻度 0、1000、4000；红色虚线在 1000 处，标注 User-acceptable latency threshold
- 横轴 15 个应用：LLM(Qwen2.5)、VLM(Gemma)、Temu、GoogleEarth、Twitter、Uber、Booking、RedNote、TikTok、CapCut、Tinder、Photoshop、Snow、Roblox、PUBG
- 图例：w/o memory pressure（无后台应用，空闲内存大于 2GB）、w/ memory pressure（10 个后台应用，空闲内存小于 1GB）；柱上无数值标注

**图 13　GB 级冷启动延迟对比**

- 图例：Android OS、Acclaim、Paralfetch、Acclaim+Paralfetch、AppFlow
- 两个面板：(a) Pixel8-8GB、(b) Pixel8-6GB，各含 Low / Medium / High workload 三行子图；纵轴 Launch time (ms)，(a) 刻度 0 到 2500，(b) 0 到 2000
- 横轴类别：LLM Qwen2.5、VLM Gemma、TikTok、RedNote、Photoshop、Snow、PUBG、Roblox、Average

其余截图类图（图 2、3、5、7、8、10、12）未逐字转写。
