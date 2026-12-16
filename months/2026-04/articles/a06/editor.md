**编者说明（AI 辅助整理）**

原文为中文，无需中译。剪藏档引用的十一张图本地没有存档，本书从掘金原页按原尺寸取回；正文与剪藏档逐字比对一致。

这些图多为 B 站 UP 主老戴视频里的终端截图，是作者论证的证据，信息量大，下面按出现顺序转写要点（AI 读图，数字已人眼复核；截图中被窗口遮住的部分不补）：

- 图 1：知乎问题页截图，题干是智谱开源「会使用手机」的 AutoGLM、是否加快流量入口逻辑转变，并引 36 氪消息说智谱深夜开源该模型。
- 图 2：B 站视频卡片，「【老戴】豆包手机到底在看你什么？我抓到了它的真实工作流程」，UP 主老戴Donald，12-10 发布，播放 50.7 万，封面列「核心进程&权限 / AI读屏机制 / 云端推理链路拆解」。
- 图 3：`dumpsys meminfo` 输出，进程 com.obric.aikernel（pid 6575），Native Heap 分配 162050 KB、Heap Size 307500 KB，TOTAL PSS 268081 KB；Local Binders 52、Proxy Binders 126。
- 图 4：`adb shell ps -A | grep obric` 列出的进程，含 com.obric.aikernel、com.obric.autoaction、com.obric.assistantaiagent、com.obric.matrix 等；底部标注 com.obric.autoaction。
- 图 5：`dumpsys package com.obric.autoaction` 的权限列表，含 CAPTURE_VIDEO_OUTPUT、READ_FRAME_BUFFER、INJECT_EVENTS、QUERY_ALL_PACKAGES、WRITE_SECURE_SETTINGS、READ_LOGS 等；标注 android.permission.READ_FRAME_BUFFER。
- 图 6：同类权限截图，标注 android.permission.CAPTURE_SECURE_VIDEO_OUTPUT。
- 图 7：同类权限截图，多出 MODIFY_PHONE_STATE；标注 android.permission.INJECT_EVENTS。
- 图 8：视频画面，手机停在 B 站简介页，旁边终端滚动着输入事件日志（tv.danmaku.bili、PointerEventDispatcher 等通道），字幕「这边就会有一次对应的注入事件」。
- 图 9：`dumpsys display` 输出，内置屏幕 1264×2800；另有一个虚拟屏 uniqueId "virtual:com.orbic.autocast,10054,auto_action,19"，与物理屏同分辨率，owner com.obric.autoaction，带 FLAG_PRIVATE、FLAG_OWN_FOCUS 等标志；标注「一个无头屏幕」。
- 图 10：Cronet 网络日志，一次请求 sent_body_bytes 253708、recv_body_bytes 997，远端 122.14.229.7:443；标注「每次传输数据的量级」与 253KB。
- 图 11：日志显示请求 URL 为 https://ofa.obriccloud.com/to_action/api/task/inference（POST），另一处 sent_body_bytes 117792；旁边列出七种指令：open_app 打开应用、click 点击屏幕、type 输入文本、wait 等待、swipe 滑动屏幕、take_notes 记笔记、stop 停止。

正文说「每 3 到 5 秒」发送「约 250K」单帧图片、云端返回「约 1K」，图里能看到的是 253708 字节和 997 字节两处，频率在图中没有直接证据，应是视频口述。作者转述的 `aikernel`、`autoaction` 等进程名和权限名与截图一致；正文末尾「新时达」应为「新时代」，是作者笔误，未改。图 10、11 含内网网关地址和公网 IP，均为视频作者公开演示内容。
