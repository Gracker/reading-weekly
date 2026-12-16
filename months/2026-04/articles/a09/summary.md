时小雨 给出 Kotlin 优化冷启动的方案：主线程只做核心初始化，非关键任务用协程并行或延后到首帧后，用 App Startup 替代 ContentProvider 自动初始化，并附测量方法。
