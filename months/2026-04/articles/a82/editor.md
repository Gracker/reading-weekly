编者说明（深入剖析 Android 音频录音：从 AudioFlinger 到 HAL 的完整之旅）

体裁：中文技术文章；来源为 Cubox 剪藏，canonical_url 见 source.json。

AI 辅助范围：篇首总结、本编者说明、图片本地化、Cubox 压平结构恢复、图中文字转写与隐私初查由 AI 辅助完成；原作者文字未改写。中文源，不造英文，无 translation.md；英文术语保留原文。

同源核对：微信原站返回验证码墙，未再重试；正文以 Cubox 剪藏为准，published 留空。

结构恢复：删除剪藏头部 Read in 链接与开篇分隔线；星号/编号悬挂项恢复为列表；24 处缩进代码块恢复为 c/cpp/text 围栏；图片与「在这里插入图片描述」拆行；文末课程二维码移入 social/。压平文本断言相等。

图片：正文信息图 2 张（images/01–02）；social/01.png 为文末课程推广二维码。

图中文字转写（AI 辅助读图，按图面字面转写并受截图清晰度限制；原图见对应文件，非作者原文）：

- images/a82-001.png：分层架构图：应用层 AudioRecord→AudioFlinger RecordThread→HAL 抽象层 AudioStreamIn→StreamHalAidl→ReadThread→DevicePortSource→TinyALSA→ALSA/PCM。
- images/a82-002.png：TinyalsaSource 生产者线程（device_port_source.cpp）从 ALSA 读取写入 RingBuffer，ReadThread 消费者线程从 RingBuffer 读取。
- social/01.png：文末课程推广二维码名片。

隐私核查：示意图与课程二维码，OCR 未见密钥或私人账号页。

原文缺陷记录（未修改）：剪藏首段「背景在…AudioTrack到Hal全」为截断摘要行，且「差不多的的」为作者原文笔误，均保留；「在这里插入图片描述」为公众号编辑器占位文字，按原文保留并单列一行。

转写限定：OCR 仅为辅助，小字图表存在误识与缺字，未逐格盲核；具体数值、代码与结论以原图及正文为准。
