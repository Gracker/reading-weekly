本书编者说明（谈复杂软件低概率问题定位和复现）

体裁：经验总结（知乎专栏 zhuanlan.zhihu.com/p/336822415，作者未在剪藏正文署名；含 6 类问题分类与工具清单）。

AI 辅助范围：篇首总结、本编者说明、图片本地化（Cubox 代理解码回原尺寸）与 Cubox 导出结构恢复（列表标记、代码围栏、破折号、反转义、平台名片剔除）由 AI 辅助完成；原作者文字未改写，中文源不造英文、不生成 translation.md。

同源核对：知乎原站（zhuanlan.zhihu.com）对本篇 URL 的直接 GET 返回 HTTP 403，按来源止损登记，未重试、未绕过；原站正文未独立比对，original.md 以 Cubox 剪藏正文为准。发表日期未能核得，published 留空（初筛指出技术文章 lane 2026-02 另有同 URL 旧档，本期按收藏归期收录一次）。

链接还原：知乎站内搜索跟踪链接 zhida.zhihu.com（带跟踪参数）5 处还原为原目标 https://www.zhihu.com/search?type=content&q=<检索词>；link.zhihu.com/?target= 跳转链接 3 处解出真实目标（github.com/rr-debugger/rr、github.com/rjust/defects4j、dl.acm.org/doi/10.1145/3341301.3359638）；zhuanlan.zhihu.com/p/113410642 为原链保留。脱链后文本仅 URL 改变，正文用字未变（见 editor 与 result.json）。

结构恢复：行首「* 」统一为「- 」；文末孤立「<br />」1 处删除；文首第 3 行为微信／知乎自动摘录导语（「1 背景 周末的时候……」截断至「深…」），保留其后的「---」，导语未改。

原作者缺陷记录（未改）：「2.2 wait/nofify」「AddressSantizier／AddressSantizer」「Mozilia record and replay framweork」等拼写即原文；「3.3」节中「分析fd重复关闭的工具：」后无内容。

原图：Cubox 代理 URL 解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 1 张（images/01，935×558，位于「1 背景」节末）。

配图读图记录（独立读图通道 openai-codex/gpt-6.1-sol，证据存包外 vision/<ref>-<n>.json；已读 1/1 张）：

- images/a44-001.jpg（935×558）：类型：信息图（流程图）。 画面描述：白色背景，顶部粉色圆角框通过箭头分别连接左侧绿色框和右侧黄色框；绿色框向下分出三个白色框，黄色框向下分出两个白色框。右下角有水印。 可见文字转写（按层级、从左到右）： - 顶部粉色框：低概率问题 - 中间左侧绿色框：清晰的逻辑链条 - 下方左框：场景构造 - 下方…
