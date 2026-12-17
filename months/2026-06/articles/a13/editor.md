本书编者说明（重新思考研发基础设施：当 Agent 成为第一公民）

体裁：技术评论／实践长文（微信公众号，2026 年第 20 篇；含 3 条参考资料与 2 条脚注）。

AI 辅助范围：篇首总结、本编者说明、图片本地化与 Cubox 导出结构恢复（列表标记、代码围栏、TEXT 代码块、破折号、反转义、平台附文剔除、表格式网格重建）由 AI 辅助完成；原作者文字未改写，中文源不造英文、不生成 translation.md。

同源核对：微信原站（mp.weixin.qq.com）对本篇 URL 的直接 GET（跟随跳转）落到 wappoc_appmsgcaptcha「环境异常」验证页，按来源止损登记，未重试、未用浏览器绕过。原站首尾、章节、脚注与版本未能独立比对，original.md 以 Cubox 剪藏正文为准。发表日期未能核得，source.json 的 published 留空（Cubox 文件名日期为收藏／剪藏日期，不作发表日）。

平台附文：文末「欢迎留言一起参与讨论~」、公司推广二维码 gif（images/04.gif，Alibaba Tech 二维码 + 公众号/InfoQ/CSDN/头条/微博/抖音入口）与「在看」动图（images/05.gif，49×65，全黑小动画）移入 social/ 并在正文中删除。文首 images/01 为抽象线条封面图、作者自注「封面头图来自 MoMa，侵删」保留。

结构恢复：「------」恢复为「——」112 处；导出器残留空 HTML 注释「<!-- -->」1 处删除；4 空格缩进的终端示例（`$ config-tool publish … --dry-run` 及 output）1 处恢复为 bash 围栏；「\[1\]」等反转义。

未恢复的缺口（需原站，已记录不改）：images/03 为微信 mmbiz_svg 图形（content-type image/svg+xml，原 /0 路径即返回 SVG 文本），本地文件按实际格式改名为 images/a13-003.svg 并在正文引用同步；该 SVG 无动画/脚本，是否在阅读器中可正常渲染待验收。文中小标题层级（「## 前言」「## 01」及随后被 Cubox 拆成多个二级标题的副标题）按剪藏保留；「1--1.5 小时」的双连字符为原文写法，未改。

字体/隐私：正文「统一鉴权框架」「研发 CLI」为作者已脱敏的内部系统代称；脚注 2 提到「飞桨」内部技术社区文章标题，为公开导流信息。

原图：Cubox 代理 URL（filters:no_upscale()?imageUrl=…）解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 正文保留 2 张（images/01 抽象封面 1598×652、images/02 锯齿形曲线图 1514×766）与 1 张 SVG（images/03）。

配图隐私核对（读图 4/4 张 + SVG 文本节点直读 1/1）：images/01 为抽象线条封面（无文字）、02 为 agent 占比锯齿曲线图、03 为 SVG 分层图（从 People-Oriented 到 Agent-Oriented 四层：可理解/可操作/可感知/可追溯，文本节点直读，无脚本无动画，未走像素读图）、04 为 Alibaba Tech 二维码推广图（移入 social/）、05 为全黑小动图（移入 social/）；未见密钥、token、密码、邮箱或手机号。文中「统一鉴权框架」「研发 CLI」为作者已脱敏代称。

配图读图记录（独立读图通道 openai-codex/gpt-6.1-sol，证据存包外 vision/<ref>-<n>.json；已读 3/3 张）：

- images/a13-001.png（1598×652）：类型：抽象图案图片（非照片、截图、信息图、表格或幻灯片）。 画面描述：深黑褐色背景上分布着浅灰白色细线，包括弧线、波浪线、折线、直线与虚线。线条相互交错，部分延伸至画面边缘，形成不规则的几何纹样。 可见文字逐字转写：无。图中未见可辨认的文字、数字、代码、水印或账号名。 敏感信息：未见密钥、token…
- images/a13-002.png（1514×766）：类型：信息图（双折线面积图）。 图片描述：白色背景，横轴为时间，纵轴为动态性比例。紫色曲线整体从高位波动下降，橙色曲线整体从低位波动上升，两条曲线在图表中后段多次交叉。右上角有三点菜单图标。 所有可见文字转写： - 纵轴标题：动态性比例（agent 占比） - 纵轴刻度（从上到下）： - 100% …
- images/a13-003.svg（SVG，viewBox 734×380，文本节点直读，未走像素读图）：Progressive layers: Comprehensible, Operable, Observable, Traceable — each expanding agent autonomy / 从 People-Oriented 到 Agent-Oriented：四层递进原则 / Infra 的安全能力越强，Agent 的自主空间越大 / Agent 自主空间 / ④ 可追溯 Traceable / 过程不丢失、可恢复、可回放 / 状态可恢复 · 过程可回放 / Agent 行为 → Infra 设计质量…
