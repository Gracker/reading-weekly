本文以 Android 10 为例。第 3.1.3 节调用 `publishKeyEvent` 时传入了 `displayId`，下一个代码块中却缺少这个形参，函数体仍引用它。正文还把同一方法写作 `publicKeyEvent`。第 1.1.1 节的 `transforTo` 和第 3.1.1 节的 `dispatcherOnce` 在相邻代码中分别写作 `transferTo` 和 `dispatchOnce`。下文保留作者的节选及省略号，不能把片段直接拼起来编译。

片段之间还有三处 API／说明错配：第 1.2.1 节 `registerInputChannel` 的旧注释写 `inputWindowHandle`，实际展示的第二个形参是 `IBinder token`；第 1.2.2 节解释称 `Connection` 封装 `inputWindowHandle`，代码却是 `new Connection(inputChannel, false /*monitor*/)`；第 3.2.1 节调用 `consume` 时只传入五个参数，第 3.2.2 节展示的签名还另带 `displayId`、`motionEventType`、`touchMoveNumber`、`flag` 四个参数。这里只对照本文片段，不据此推定各 API 的版本归属，也未核对 AOSP 分支或验证设备行为。作者正文与代码均原样保留。

### 本书编者补译（AI 辅助）

《Android 中的输入通道与输入分发器》从第 0 节的输入通道讲起。第 1 节打开并注册通道，依次讲成对创建、注册服务端和注册客户端。第 2 节把焦点窗口告知输入分发器。第 3 节分发按键事件，先送往目标通道，再由接收端消费并回调。文末的 Reference 是参考资料。

**代码注释**

- 第 1.1 节中，窗口失效但仍可见时，用一个占位通道让输入监控通道还能检测到点击，从而重新启动应用。占位接收器会把所有事件报告为已处理。创建通道对时，名称仅供描述，可以重名。第一条通道交给分发器，作为服务端发布事件。第二条交给应用输入队列，作为客户端消费事件。
- 第 1.2 至 1.3 节中，注册通道可使其成为输入事件的目标。原注释把参数写作待注册的通道及对应的输入窗口句柄，没有句柄时传空值；这里照译旧注释，它与实际展示的签名不一致，见篇前说明。注册操作加锁，解锁后因连接改变而唤醒消息循环。接收器绑定指定的输入通道，回调由指定的 Looper 调用。原生代码为对象保留一个强引用。
- 第 2.1 节先加入默认显示屏的所有窗口，跳过不可能接收输入的窗口。若正在拖动，须确保作为潜在放置目标的子窗口已经收到通知。第 2.2 节中，若调用方要求同步输入窗口却没有变化，立即通知。计算屏幕边界时忽略透明区域，避免不应有的偏移。
- 第 2.2 节按显示屏更新可接收输入的窗口句柄。进锁后复制旧句柄供释放，空列表意味着移除该屏全部句柄。同一窗口跨次更新要保持句柄对象不变，便于比较指针。跳过无效项，以最上层有焦点的窗口为准，插入或替换相应条目。检查旧焦点窗口和正被触摸却移除的窗口是否需要取消事件。及时释放失效信息，避免无用通道滞留到下次垃圾回收。解锁后唤醒轮询循环，以便重新选择分发目标。
- 第 3.1 节中，冻结分发时既不处理超时，也不尝试投递新事件。如果没有待处理事件且入站队列非空，就取出一条，重置等待目标的超时。确定目标，添加事件所在屏或焦点屏的监控通道，再分发按键。若焦点窗口与焦点应用都没有，就丢弃事件。否则检查权限和就绪情况，成功后输出目标。
- 针对请求的分发模式，给相应连接创建条目，增加引用计数，记下还要等待分发完成，再将条目入队。出站队列此前为空时启动分发，发布按键事件后将条目转入等待队列。
- 第 3.2 节中，循环获取输入消息，直到能返回事件或没有更多消息。先检查上次消费留下的有效消息，否则接收新消息。除非批次要留待稍后处理，否则消费下一个批处理事件。待处理的输入事件正等待交给各输入阶段和应用。应用或输入法可能因触摸而注入按键，时间戳未必单调，因此始终按收到的顺序入队。投递队列里所有待处理事件，当前能处理的都完成后即可清除待处理标志。

### 分发输入事件

第 3.1.3 节的图署名 Gityuan.com。图中从 `InputDispatcherThread.threadLoop` 进入 `InputDispatcher.dispatchOnce`，在 `dispatchOnceInnerLocked` 从 `mInboundQueue` 取事件。`dispatchKeyLocked` 处理 `mPendingEvent`，`findFocusedWindowTargetsLocked` 找不到目标就不再分发。找到后由 `addWindowTargetLocked` 添加窗口。

`dispatchEventLocked` 下有两条路径。`pokeUserActivityLocked` 通过 `postCommandLocked` 提交命令。`prepareDispatchCycleLocked` 通过 `enqueueDispatchEntriesLocked`、`enqueueDispatchEntryLocked` 把条目放入出站队列，`startDispatchCycleLocked` 经 `InputPublisher.publishKeyEvent`、`InputChannel.sendMessage` 发送消息，条目转入等待队列。

`releasePendingEventLocked` 对应最近事件队列 `mRecentQueue`。`runCommandsLockedInterruptible` 依次经过 `doPokeUserActivityLockedInterruptible`、`NativeInputManager.pokeUserActivity`、`PowerManagerService_userActivity`、`PMS.userActivityFromNative`。最下方是 `Looper->pollOnce`。

### 输入系统的数据流

原图署名 Gityuan.com。下列说明由本书编者据图补译（AI 辅助）。图中 EventEntry 1、2、3 是待分发的事件条目，DispatchEntry 1、2、3 是针对接收端的分发条目。enqueue 指入队，dequeue 指出队。

1. 左栏的 InputReader 从图中标作 `/dev/event/` 的设备读取输入。一次 `loopOnce` 依次经过 `EventHub.getEvents`、`processEventsLocked`、`notifyKey`，把事件放进 `mInboundQueue`。
2. 中栏的 InputDispatcher 在 `dispatchOnce` 中经 `dispatchOnceInnerLocked` 取出事件，调用 `findFocusedWindowTargetsLocked` 寻找焦点窗口。图中成功分支标作 `INJECTION_SUCCEEDED`。`enqueueDispatchEntriesLocked` 把分发条目放入 `outboundQueue`。当这个队列从空变为非空时，`startDispatchCycleLocked` 启动分发。按键经 `InputPublisher.publishKeyEvent` 和 `InputChannel::sendMessage` 发出，条目转入 `waitQueue`。
3. 右栏是界面线程中的 ViewRootImpl。消息经 `InputChannel.receiveMessage` 和 `InputConsumer.consume` 进入应用。应用分发事件后，经 `InputConsumer.sendFinishedSignal` 和 `InputChannel.sendMessage` 发回完成信号。
4. 回到中栏右侧，`Looper->pollOnce` 等待回执，`InputChannel.receiveMessage` 接收消息，`InputPublisher.receiveFinishedSignal` 读取完成信号，`finishDispatchCycleLocked` 将对应条目移出等待队列。
