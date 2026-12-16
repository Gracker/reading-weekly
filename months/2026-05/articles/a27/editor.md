本书编者说明（Claude Code 在大型代码库中是如何工作的：最佳实践与入门指南【译自 Anthropic 官方文档】）

体裁：官方文档译载。原作为 Anthropic《How Claude Code works in large codebases: Best practices and where to start》（Claude Code at scale 系列，claude.com 标注 2026-05-14）；译者为微信公众号「宝玉AI」（配图水印与「注释」体例一致，正文未署名），译文含译者加的「注释：」括注与脚注 [1]–[10]。

AI 辅助范围：篇首总结、本编者说明、图片本地化与 Cubox 导出结构恢复（列表标记、表格、代码围栏、破折号、引号、反转义）由 AI 辅助完成；原作者文字未改写，不补译、不造英文。

同源核对：微信原站落到 wappoc_appmsgcaptcha 验证页且无 Wayback 快照，按来源止损。原作页面可直接访问（脚注 [1] 的 /blog/ 链接现已跳转到 https://claude.com/resources/articles/how-claude-code-works-in-large-codebases-best-practices-and-where-to-start）：译文四个二级章节与三个三级小节与原作一一对应；「组件／它是什么／何时加载／最适合做什么／常见误区」表按原作确认为 5 列 7 行，译文被逐格换行，已据此重建，重建后与剪藏文本相等；文末致谢与「企业版」段均有对应；原作页尾的「Related articles」是站点栏目，译文未收，不计缺。句级核对只做了抽检（首两段、harness 段、三个模式小节各一段），未逐句核完。published 留空：原作 2026-05-14，译载日未核得。

结构恢复：「^\[n\]^」脚注标记反转义为「^[n]^」；「*」加「•」文本合并为列表项；「------」恢复为「——」（2 处）；表注「\*LSP 是通过插件层访问的……\*」反转义为斜体。

译载者文字疑点（未改）：「.ignore 文件」一段与原作一致（.ignore 文件配合 .claude/settings.json 的 permissions.deny 规则）；「在大型模型更新发布后」对应原文 when a new model ships，「大型模型更新」是译者用词。

原图：Cubox 代理 URL 解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 3 张均为译者自制的中文信息图（带「宝玉AI」水印），放在原作三张配图的对应位置：images/01「Claude Code 扩展层一览」对应原作的时间轴图，images/02 对应「指定专人负责」小节，images/03 对应「将这些模式应用」小节。原作的三张图（assets.claude.com，2880 像素宽，英文）未收进本包，已另存于包外 evidence/ 并读图转写；其中第三张「Getting started checklist」的六项清单在原作和译文的正文里都没有逐项展开，转写与中译附在下面。信息型配图已逐张用独立读图通道转写（路由与每图证据存包外 vision/），转写结果用于核对覆盖与隐私，不进入作者正文。

原作图 1 转写与中译（AI 辅助读图，译载未收）——图 1「The Claude Code harness」时间轴：Session time／Start／End；CLAUDE.md — Foundation；Hooks — Self-improvement，Start／End；Skills — Progressive disclosure；Plugins — Distribution，Installed pre-session - available throughout；LSP — Navigation；MCP servers — Extension；Subagents — Exploration + editing，Map → findings file。（会话时间／开始／结束；CLAUDE.md——基础；钩子——自我改进，开始／结束；技能——渐进式呈现；插件——分发，会话前安装、全程可用；LSP——导航；MCP 服务器——扩展；子智能体——探索＋编辑，摸清后写入发现文件。）

原作图 2 转写与中译（AI 辅助读图，译载未收）——图 2「Three phases of a Claude Code rollout」：Phase 01 Quiet investment, Before broad access — Owners assemble infrastructure piece by piece.；Phase 02 The rollout lands, Day one — Infrastructure is ready. First wave of developers finds it productive.；Phase 03 Adoption spreads, After rollout — Word moves team to team. The population on the harness grows.（阶段一 安静投入，全面开放前——负责人一块一块搭好基础设施；阶段二 推广落地，第一天——基础设施已就绪，第一波开发者上手就觉得好用；阶段三 普及扩散，推广之后——口口相传，团队到团队，用上这套 harness 的人越来越多。）

原作图 3 转写与中译（AI 辅助读图，译载未收）——图 3「Getting started checklist — Six things to set up before your first broad rollout」：Structure your CLAUDE.md files — Root for org-wide context, subdirectories for team-specific rules. ~200 lines each.；Wire up hooks for non-negotiables — Formatting, test commands, security checks—enforced every time, not optional.；Install skills and plugins for domain expertise — Reusable knowledge that doesn't belong in CLAUDE.md instructions.；Make the codebase navigable — .ignore files, LSP servers, and codebase maps—less noise, better results.；Schedule regular configuration reviews — Every 3-6 months or when a new model ships. Old workarounds become overhead.；Assign ownership — At minimum, one person who owns the CLAUDE.md hierarchy and keeps it current.（上手清单——首次全面推广前要配好的六件事：1 结构化 CLAUDE.md——根目录放全组织上下文，子目录放团队规则，各约 200 行；2 把不可妥协的规则接成钩子——格式化、测试命令、安全检查，每次都强制执行，不是可选项；3 安装领域技能与插件——可复用、又不该写进 CLAUDE.md 指令的知识；4 让代码库可导航——.ignore 文件、LSP 服务器、代码库地图，噪音更少、结果更好；5 定期盘点配置——每 3–6 个月或新模型发布时，旧绕法会变成负担；6 指定负责人——至少一个人拥有 CLAUDE.md 层级并保持更新。）
