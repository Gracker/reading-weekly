**编者说明（AI 辅助整理）**

AI 辅助范围：篇首中文总结由 AI 撰写（含标点 77 字），只概括文章在讲什么；结构恢复由规则脚本 scripts/restore.py 完成，未用 AI 改写作者正文；剪藏头部元数据（原文链接）已移入 source.json，导出横线与空注释已清理。恢复内容：去掉导出头部横线；把 4 空格缩进段转为 ``` 围栏代码块（8 处：bash/text/scss/ts）；反转义转义符；把文末「请联系马哥微信」二维码（03.png）移到 social/，同步 images_manifest.json。

来源止损：正文取自本地 Cubox 剪藏归档的 Markdown（作者原文未改）；微信原文页抓取返回「环境异常，完成验证后即可继续访问」（见 evidence/wechat-captcha-probe.json，单次探测、按来源止损登记、不再重试），因此未做在线逐字比对。

保真校验：scripts/check_fidelity.py 对 backup/ 中恢复前原档与当前 original.md 做归一化比对（忽略围栏、列表标记、破折号转写、转义符、空行、表格竖线与单元格分行等版式差异），结果为一致；图片引用全部指向本地文件，无缺失。

原文缺陷与限定：
- 正文若干行内超链接（Perfetto getting started / UI getting started / 插件文档等）在剪藏中只剩锚文本、未带 URL，无法还原，保留原样。
- 第 44 行 `ui/run-dev-server` 在剪藏中未缩进，按原样保留为普通段落（未擅自加围栏）。
- 文末课程推广文字与链接为原文自带内容，未删改；联系二维码已移 social/。
