# perfetto 分析 binder 性能瓶颈


## 常规方法

1. 抓 trace： aidl，binder 等。
2. sql 按进程和秒分组查询 binder 类型次数（还可以查询 dur 时间： client_dur, server_dur, aidl_dur ），找出长耗时 binder

![img_001.png](images/img_001.png)

> 原图转写：
> Perfetto 的 Query (SQL) 面板截图（trace 文件 android-202613-214441.pftrace，47 MB）。查询语句：
>
> ```sql
> INCLUDE PERFETTO MODULE android.binder;
>
> SELECT
>     CAST( (client_ts/1000000000) AS INT32) AS second,
>     aidl_name,
>     client_pid,
>     server_pid,
>     COUNT(*) AS call_count
> FROM android_binder_txns
> GROUP BY second, aidl_name, client_pid
> ORDER BY call_count desc;
> ```
>
> 返回 1,827 行，耗时 270.7 ms。结果前 15 行：
>
> | second | aidl_name | client_pid | server_pid | call_count |
> |---|---|---|---|---|
> | 283319 | null | 3449 | 2604 | 649 |
> | 283320 | null | 3449 | 2604 | 620 |
> | 283318 | null | 3449 | 1466 | 596 |
> | 283326 | AIDL::java::IAccessibilityManager::sendAccessibilityEvent::server | 10432 | 3449 | 242 |
> | 283326 | AIDL::java::IAccessibilityServiceClient::onAccessibilityEvent::server | 3449 | 9673 | 240 |
> | 283321 | AIDL::java::IContentObserver::onChangeEtc::server | 3449 | 12958 | 230 |
> | 283322 | AIDL::java::IContentObserver::onChangeEtc::server | 3449 | 10573 | 220 |
> | 283323 | AIDL::java::IContentObserver::onChangeEtc::server | 3449 | 10573 | 220 |
> | 283326 | null | 2113 | 1828 | 210 |
> | 283321 | null | 3449 | 2604 | 208 |
> | 283327 | AIDL::java::IAccessibilityServiceClient::onAccessibilityEvent::server | 3449 | 9673 | 200 |
> | 283327 | AIDL::java::IAccessibilityManager::sendAccessibilityEvent::server | 10432 | 3449 | 198 |
> | 283327 | null | 2113 | 1828 | 187 |
> | 283319 | AIDL::java::IActivityManager::serviceDoneExecuting::server | 14714 | 3449 | 181 |
> | 283319 | AIDL::java::ISystemAnrOptService::oplusServiceDoneExecuting::server | 14714 | 3449 | 181 |
>
> 右侧 Tables 面板列出 android_binder_txns 表的列：aidl_name、interface、method_name、aidl_ts、aidl_dur、binder_txn_id、client_process、client_thread、client_upid、client_utid、client_tid、client_pid、is_main_thread、client_ts 等。图上有作者手写标注（序号 1–8），其中「3 .查询过滤表」「4. 表」「用法」「7: sql」「8 结果」可辨。

3. 优化。

## google aosp binder 优化思路： IpcDataCache

* frameworks/base/core/java/android/os/IpcDataCache.java

* frameworks/base/core/jni/com_android_internal_os_ApplicationSharedMemory.cpp

![img_002.png](images/img_002.png)

> 原图转写：
> Android 源码站截图，文件 frameworks/base/core/jni/com_android_internal_os_ApplicationSharedMemory.cpp（platform/superproject/main）。左侧 Outline 可见符号依次为 latestNetworkTimeUnixEpochMillisAtZ、INVALID_NETWORK_TIME、SharedMemory()、getLatestNetworkTimeUnixEpochMillis、setLatestNetworkTimeUnixEpochMillis、systemPic、nativeCreate(JNIEnv* env, jclass)、nativeMap(JNIEnv* env, jclass, jint fd, j、nativeInit(JNIEnv* env, jclass, jlong ptr)、nativeUnmap(JNIEnv* env, jclass, jlong、nativeDupAsReadOnly(JNIEnv* env, jcla、nativeSetLatestNetworkTimeUnixEpoc、nativeGetLatestNetworkTimeUnixEpoc、nativeGetSystemNonceBlock(JNIEnv*,、gMethods、kApplicationSharedMemoryClassNam、gApplicationSharedMemoryClass、android 命名空间及 register_com_android_internal_os_A；其中 nativeMap、nativeUnmap、nativeDupAsReadOnly、nativeSetLatestNetworkTimeUnixEpoc、nativeGetLatestNetworkTimeUnixEpoc、nativeGetSystemNonceBlock、kApplicationSharedMemoryClassNam、register_com_android_internal_os_A 在图中被右边界截断，按截图原样记录，不补全。正文第 70–101 行：
>
> ```cpp
>     }
>
>     // The nonce storage for pic.  The sizing is suitable for the system server module.
>     SystemCacheNonce systemPic;
> };
>
> // Update the expected value when modifying the members of SharedMemory.
> // The goal of this assertion is to ensure that the data structure is the same size across 32-bit
> // and 64-bit systems.
> static_assert(sizeof(SharedMemory) == 8 + sizeof(SystemCacheNonce), "Unexpected SharedMemory size");
>
> static jint nativeCreate(JNIEnv* env, jclass) {
>     // Create anonymous shared memory region
>     int fd = ashmem_create_region("ApplicationSharedMemory", sizeof(SharedMemory));
>     if (fd < 0) {
>         jniThrowExceptionFmt(env, "java/lang/RuntimeException", "Failed to create ashmem: %s",
>                              strerror(errno));
>     }
>     return fd;
> }
>
> static jlong nativeMap(JNIEnv* env, jclass, jint fd, jboolean isMutable) {
>     void* ptr = mmap(nullptr, sizeof(SharedMemory), isMutable ? PROT_READ | PROT_WRITE : PROT_READ,
>                      MAP_SHARED, fd, 0);
>     if (ptr == MAP_FAILED) {
>         close(fd);
>         jniThrowExceptionFmt(env, "java/lang/RuntimeException", "Failed to mmap shared memory: %s",
>                              strerror(errno));
>     }
>
>     return reinterpret_cast<jlong>(ptr);
> }
> ```
>
> 图上有作者添加的红色标注：第 83 行 ashmem_create_region 语句、第 92 行 mmap 及其权限表达式 isMutable ? PROT_READ | PROT_WRITE : PROT_READ 各被红框圈出，一条红色箭头从第 83 行的 fd 指向第 93 行 mmap 参数中的 fd，箭头旁标有红色文字「FD」。

app 等客户端进程 缓存 system_server 等服务端的数据。通过 nonce 值来判断是否有更新。

nonce 根据时间戳来生成。 如果 client nonce 和 服务端的 nonce 不一致，就需要重新请求更新缓存。

nonce 值通过 ashmem 实现，通过 mmap 映射。客户端进程只读，服务端可读写。按 int64 保证原子性。

### dumpsys cacheinfo 查看详情

![img_003.png](images/img_003.png)

> 原图转写：
> 终端截图，命令与输出：
>
> ```text
> OP5D06L1:/ $ dumpsys cacheinfo
> Per-process Binder Cache Contents
>
> ** Cache info for pid 10432 [com.tencent.mm]**
> SharedMemory: enabled
>     StringsMapped: 72, BytesUsed: 1663
>     PartialReads: 0, StringUpdates: 1
>
> Cache Name: battery_changed
>     Property: cache_key.system_server.battery_changed
>     Hits: 2484, Misses: 180, Skips: 0, Clears: 114, Nulls: 0
>     Skip-unset: 0, Skip-disabled: 0, Skip-corked: 0, Skip-bypass: 0
>     Nonce: 0x217f86e001ed199d, Invalidates: 0, Corked: 0
>     Current Size: 1, Max Size: 32, HW Mark: 1, Overflows: 0
>     Enabled: true
>
> Cache Name: getNotificationChannels
>     Property: cache_key.system_server.get_notification_channels
>     Hits: 0, Misses: 0, Skips: 0, Clears: 0, Nulls: 0
>     Skip-unset: 0, Skip-disabled: 0, Skip-corked: 0, Skip-bypass: 0
>     Nonce: 0x0000000000000000, Invalidates: 0, Corked: 0
>     Current Size: 0, Max Size: 10, HW Mark: 0, Overflows: 0
>     Enabled: true
>
> Cache Name: UserUnlockingOrUnlocked
>     Property: cache_key.system_server.is_user_unlocked
>     Hits: 83, Misses: 1, Skips: 0, Clears: 1, Nulls: 0
>     Skip-unset: 0, Skip-disabled: 0, Skip-corked: 0, Skip-bypass: 0
>     Nonce: 0x217f86e001ec972b, Invalidates: 0, Corked: 0
>     Current Size: 1, Max Size: 32, HW Mark: 1, Overflows: 0
>     Enabled: true
>
> Cache Name: cache_key.telephony.subscription_manager_service
>     Property: cache_key.telephony.subscription_manager_service
>     Hits: 566, Misses: 2, Skips: 0, Clears: 1, Nulls: 0
>     Skip-unset: 0, Skip-disabled: 0, Skip-corked: 0, Skip-bypass: 0
>     Nonce: 0x56fca4e58cf9e523, Invalidates: 0, Corked: 0
>     Current Size: 2, Max Size: 4, HW Mark: 2, Overflows: 0
>     Enabled: true
> ```
>
> 图上有作者手写标注「一致性 nonce 值」，箭头指向 Nonce 一行。

## 其它优化思路

aosp 的优化，主要针对不可变请求数量维度来进行整体优化。第一次 binder 请求是跑不掉的。

对于关键场景等，第一次 binder 请求都可以考虑优化掉。比如在 app 启动阶段，就有部分 binder 数据，可以合并到 application binder 请求里面解决。 以前文章也写过，感兴趣打翻翻历史文章。
