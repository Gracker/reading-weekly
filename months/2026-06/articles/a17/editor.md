本书编者说明（Conversational-AI的性能拆解）

体裁：译介／技术拆解。原文 https://elevenlabs.io/blog/how-do-you-optimize-latency-for-conversational-ai（文中明示）；中文版本按中文源处理，不另生成 translation.md。

AI 辅助范围：篇首总结、本编者说明、图片本地化与 Cubox 导出结构恢复（列表标记、代码围栏、TEXT 代码块、破折号、反转义、平台附文剔除、表格式网格重建）由 AI 辅助完成；原作者文字未改写，中文源不造英文、不生成 translation.md。

同源核对：微信原站（mp.weixin.qq.com）对本篇 URL 的直接 GET（跟随跳转）落到 wappoc_appmsgcaptcha「环境异常」验证页，按来源止损登记，未重试、未用浏览器绕过。原站首尾、章节、脚注与版本未能独立比对，original.md 以 Cubox 剪藏正文为准。发表日期未能核得，source.json 的 published 留空（Cubox 文件名日期为收藏／剪藏日期，不作发表日）。

原文出处：剪藏正文开头给出原文链接 https://elevenlabs.io/blog/how-do-you-optimize-latency-for-conversational-ai；英文原文未取回逐句核对译文完整度，重刊许可未核。

结构恢复：「------」恢复为「——」10 处；文末「*」加「• 」文本 3 条合并为列表（去掉「•」）；无代码围栏/转义需处理。

内容说明：文中延迟数值（Whisper 300ms+、ElevenLabs 100ms 内、Gemini Flash 1.5 350ms 内、GPT-4 700-1000ms、Turbo 300ms、Flash TTS 75ms/135ms、电话 200ms/500ms 等）均为原文引用，编者未独立核。

原图：Cubox 代理 URL（filters:no_upscale()?imageUrl=…）解码回 mmbiz.qpic.cn 同源地址，取 /0 原尺寸（非 640 缩图）本地化并按原位置嵌回；尺寸、哈希见 images_manifest.json。 正文保留 8 张（images/01–08，744–778×317–330 的延迟链路示意图，含 ElevenLabs 标识与中文公众号水印）。

配图隐私核对（读图 8/8 张）：均为延迟链路示意图（含 ElevenLabs 标识与公众号「zhjwang」水印）；未见密钥、token、密码、邮箱或手机号。

配图读图记录（独立读图通道 openai-codex/gpt-6.1-sol，证据存包外 vision/<ref>-<n>.json；已读 8/8 张）：

- images/a17-001.png（778×329）：类型：信息图，展示用户输入语音与系统 ASR 之间的数据流和延迟。 图中所有可见文字（按位置转写）： - 左上：User - 上方浅紫色框：Input Speech - 左侧中部：System - 中部浅紫色框：ASR - 左下图例：Latency - 左下箭头旁：Data flow - 右下黑色标…
- images/a17-002.png（768×330）：类型： 信息图，展示用户语音输入与系统处理流程。 画面描述： 图片分为上方的“User”区域与中间的“System”区域。流程模块包括“Input Speech”“ASR”“VAD”“LLM”，由灰色箭头连接；部分模块右侧有橄榄色块，表示延迟。底部为图例，右下角有微信公众号样式的水印及品牌文字。 所…
- images/a17-003.png（762×323）：类型：信息图（语音交互系统流程示意图）。 图片描述：图中分为“User”和“System”两个区域，使用不同颜色的矩形表示输入语音及 ASR、VAD、LLM、TTS 等模块，以浅灰色箭头连接数据流。橄榄色块表示延迟。底部有图例，右下角有微信图标和公众号水印。 所有可见文字转写： - User - I…
- images/a17-004.png（765×323）：类型： 信息图，展示语音输入、系统处理与语音输出之间的流程及延迟。 图片内容： 图分为上方的“User”和下方的“System”区域。浅色矩形表示不同处理阶段，灰色箭头表示数据流，橄榄色块表示延迟。右下角带有公众号水印。 所有可见文字转写： - User - Input Speech - Outpu…
- images/a17-005.png（770×321）：图片类型：信息图，展示用户与系统之间语音交互的流程，以及各阶段的延迟、网络延迟和数据流。 图中所有可见文字（按位置转写）： - 左上：User - 左侧：System - 上方左侧：Input Speech - 上方右侧：Output Speech - 中部流程模块： - ASR - VAD - T…
- images/a17-006.png（764×330）：类型：流程示意图，展示用户语音输入、系统处理及语音输出的过程。 图中所有可见文字（按区域转写）： - 左侧： - User - System - 上方： - Input Speech - Output Speech - 中部流程模块： - ASR - VAD - LLM / Function Cal…
- images/a17-007.png（745×317）：类型：信息图，展示用户（User）与系统（System）之间的语音处理及函数调用流程，通过色块和箭头表示数据流、延迟和网络延迟。 图中可见文字逐字转写（按区域排列；重复文字分别列出）： - 左侧： - User - System - 上方，从左至右： - Input Speech - Output …
- images/a17-008.png（770×318）：类型： 信息图／流程示意图。 画面描述： 图片用“User”和“System”两个区域，展示电话语音交互的处理流程：输入语音经电话网络进入 ASR、VAD 和 LLM，再经 TTS、电话网络输出语音。浅灰色箭头表示数据流，橄榄绿色色块表示延迟。 所有可见文字转写（按区域排列）： - 左侧区域标签： …
