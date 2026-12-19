介绍腾讯 OOMDetector 的 OOM 检测与落盘设计：用 .oom 状态文件、mmap 分配账本和 app.images 记录现场，下次启动时推断上次异常退出并还原堆栈。
