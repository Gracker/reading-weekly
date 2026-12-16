本书编者说明（Harness Engineering：AI 能在真正"出事会炸"的后端系统里写代码吗？）

体裁：技术实践长文（微信公众号「腾讯技术工程」，文中署作者 lancelotluo）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（mmbiz 原尺寸）、Cubox 导出压平结构恢复（见下）与图中文字转写由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md；文中英文术语保留原文。

同源核对：微信原站为长页（探测返回约 600KB，未出现验证码），但本轮未抓取正文做逐字比对；正文以 Cubox 剪藏为准。Wayback Machine 无可用快照。published 留空。

结构恢复：删除剪藏头部链接；「●」项目符号转为 Markdown 列表项；9 处压平表格（复杂度维度、问题清单、五条约束、方式示例、知识进化维度、盲区类型、业界对比、对抗式 CR 对比、提升幅度）重建为表格；缩进示意块恢复为 text 围栏；头部动图、文末关注动图与二维码名片移入 social/。恢复前后压平文本经 scripts/verify_flat.py 断言相等。

图片：正文信息图 12 张（images/02–13）本地化并原位嵌回；social/ 下 3 张为平台附带动图/二维码。

图中文字转写（AI 辅助读图，按图面字面转写并受截图清晰度限制；原图见 images/ 对应文件，非作者原文）：

- images/a74-001.png：CDN 复杂度示意：不可控客户端、CDN 接入层 LEGO、HTTP/TLS/私有协议等。
- images/a74-002.png：行业案例拼图：Cloudflare 用 Claude 重建 Next.js 核心功能（耗时 1 天、API 费用约 $1,100）；Anthropic 用 Claude 开发 C 编译器；OpenAI 内部产品（3 名工程师 5 个月、约 100 万行）；Anthropic 内部使用 Claude Code 的实践。
- images/a74-003.png：nonstop 项目数据：59,890 行 Rust 代码、1,155 个测试用例、29 个 HTTP 模块、89 个源文件、67 篇设计文档、394 次 commits、20 天开发周期、1 人 + AI 开发团队。
- images/a74-004.png：案例截图：AI 把统计代码放到 liblego 基础库层而非 cdn_module（问题 #5「实现的地方不对」）。
- images/a74-005.png：LEGO Harness 架构图：五层（含 Layer 3 技能层 31 Skills、8 大类、14 条安全规则、测试体系、构建部署等）。
- images/a74-006.png：第二层约束设计：项目结构即上下文、内联反馈注释、架构模式即约束、用反例免疫替代正面说教、CR 检查清单来自真实问题并经 A/B 验证、专业 Skill。
- images/a74-007.png：参考文件示例：pingora.md（开源实现/协议资料）。
- images/a74-008.png：特性四：50+ 份 RFC 原文固化、三类 Sub-Agent 并行调研、tmux 并行实测、14 份 Reference 文件编码领域知识。
- images/a74-009.png：AI 研发流水线示意：需求/设计/编码/测试/CR/MR 到 git push 与多模型对抗 CR。
- images/a74-010.png：案例二：liblego 全局变量 cpuinfos 读写竞争修复（TAPD 128085470）；方案对比 ReadWriteLock、atomic<shared_ptr>、双缓冲 + atomic 索引。
- images/a74-011.png：阶段性收益图：14 条安全规则、测试覆盖率、CVE 防护、RFC 原文固化、代码审查等指标（部分数值 OCR 不清）。
- images/a74-012.png：角色演变图：初级开发→AI 操作员、高级开发→Harness 工程师、架构师→AI 架构师。

转写限定：images/03、05、11、12 内含小字截图/表格，OCR 存在误识与缺字，未逐格盲核；具体数字与代码细节以原图及正文为准。文中案例数据为作者自述，本次未复现实验。
