本书编者说明（Harness不是目的，知识才是护城河 —— 一个AI工程交付团队的知识沉淀实践）

体裁：技术实践长文（微信公众号「腾讯技术工程」，文中署作者 stevenpxiao）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（mmbiz 原尺寸）、Cubox 导出压平结构恢复（见下）与图中文字转写由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md；文中英文术语保留原文。

同源核对：微信原站直接 GET 落到验证码页（captcha），Wayback Machine 无可用快照；按已登记的来源止损处理，正文以 Cubox 剪藏为准，未与原站逐字比对。published 留空。

结构恢复：删除剪藏头部链接；星号/数字续行合并为列表项；11 处压平表格重建为 Markdown 表格，其中「冲突类型」表按 2 列 6 行还原（表头 + 纯新增、证据追加、成熟度提升、内容矛盾、成熟度冲突），括号说明「（不同条目）」「（同条目验证）」「（一升一降）」分别并入对应单元格；缩进流程图恢复为 text 围栏；头部动图、文末关注动图与二维码名片移入 social/。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：正文信息图 2 张（images/02、03）本地化并原位嵌回；social/ 下 4 张为平台附带动图/二维码与 Cubox 卡片图。

图中文字转写（AI 辅助读图，按图面字面转写并受截图清晰度限制；原图见 images/ 对应文件，非作者原文）：

- images/a75-001.png：AI Team 概览：AI 工程交付编排系统（基于 CodeBuddy IDE 的多 Agent 协作全流程自动化）；核心理念与价值（工作流：16 阶段状态机、文件系统即状态、领域知识是永恒的）；单仓/多仓部署拓扑；16 阶段状态机流程（ANALYSE_PRODUCT → ANALYSE_TECH → ARCHITECT → IMPLEMENT → BUILD_VERIFY → VISUAL_REVIEW → ARCHIVE → DONE）；五种知识类型 model/decision/guideline/pitfall/process。
- images/a75-002.png：技能体系与核心流水线：/evolve 与 /evolve:apply 及 pending/applied/rejected/deferred 目录；五个模块、18 个技能的流程示意。

转写限定：两张图内小字较多，OCR 对部分标签存在误识，未逐节点盲核；节点计数与具体流程以原图及正文为准。
