拆解 Android 17 的 DeliQueue：以无锁 Treiber 栈、主线程独占最小堆和原子状态位，替代旧 MessageQueue 的全局锁与单向链表，缓解主线程卡顿。
