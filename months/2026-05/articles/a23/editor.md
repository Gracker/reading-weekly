本书编者说明（性能工具-Perfetto(4)-通过SDK抓取信息）

体裁：技术教程（微信公众号，作者未在剪藏正文署名；「性能工具-Perfetto」系列第 4 篇）。

AI 辅助范围：篇首总结、本编者说明、图片本地化与 Cubox 导出结构恢复（列表标记、表格、代码围栏、破折号、引号、反转义）由 AI 辅助完成；原作者文字未改写，不补译、不造英文。

同源核对：微信原站（mp.weixin.qq.com）对本篇 URL 的直接 GET（跟随跳转）落到 wappoc_appmsgcaptcha「环境异常」验证页，Wayback available API 无该 URL 快照；按来源止损登记，未重试。原站首尾、章节、脚注与版本未能独立比对，original.md 以 Cubox 剪藏正文为准。发表日期未能核得，source.json 的 published 留空（Cubox 文件名日期为收藏／剪藏日期，不作发表日）。

语言判定：初筛把本篇标为英文源（source_language=en）。逐段核对后，标题与全部正文解说均为中文，英文只出现在代码、命令、终端输出与 SDK 标识符里，按中文源处理：不造中译，不生成 translation.md。此差异已写入 result.json。

结构恢复：四空格缩进的代码／命令／输出共 22 段恢复为围栏（cpp / bash / diff / console / text）；「二进制／后端／输出文件／适用场景」对比表被逐格换行，已按 4 列重建为 6 行（含表头），重建后与剪藏文本相等，列边界按表头推断；「<性能工具-Perfetto-调度轨迹抓取(3)>」反转义；「 --- 」恢复为「—」；「* 经验法则」「* 建议」加下一行缩进文本合并为列表项。

原作者缺陷记录（未改）：正文说「编译完成了有四个产物」，但紧随其后的表格与后文逐一介绍的都是 5 个二进制（example、example_console、example_custom_data_source、example_startup_trace、example_system_wide）；「本文介绍一个更产品和的办法」疑为「产品化」的笔误；「## 个人技巧分享」下的「## 1. 缓冲区大小估算」等三个小节与上一级同为二级标题；diff 围栏里的空行在剪藏中是只含空格的行，围栏内按空行保留，原 diff 上下文行的前导空格已不可考；文中命令与配置均为作者内容，编者未执行。

原图：Cubox 代理 URL 解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 2 张：images/01（649×71）是 Perfetto 界面的细长裁片，文字过小，读图转写结果不可信，不作转写、不作隐私结论；images/02 为 Perfetto UI 截图，可读出 CPU 0–15 Scheduling 轨道、Private Bytes／System／GPU 折叠轨道与 DrawFrame 事件，无密钥或账号信息。
