第 1 节和第 3.2 节末尾的代码还给出一个容易漏读的条件。窗口通过显示屏、可见性和可触摸性检查后，如果它是触摸模态窗口，即使触点落在可触摸区域外，也可能被选中。

第 2.2 节的 `FALG_NOT_FOCUSABLE`、`flags != FLAG_NOT_TOUCH_MODAL;` 和 `TmpRect` 均沿用作者原稿。这里有拼写、语句与变量名问题，示例还省去了部分分支，不能直接编译。

第 2.2.1 节紧接旧注释声明的是整数枚举 `mTouchableInsets`，并以 FRAME、CONTENT、VISIBLE、REGION 四个分支选择区域；FRAME 分支直接使用窗口框。旧注释中的 true／false 不能据此把该字段解释成布尔开关。原注释及其补译保留，区域选择以所示分支为准。

第 0 节所引原图展示按键分发路径，图中的 `notifyKey`、焦点窗口查找和 `publishKeyEvent` 不等于触摸窗口选择分支；后者以本文的 `findTouchedWindowAtLocked` 片段为准。

### 本书编者补译（AI 辅助）

题名意为《窗口的可触摸区域》。第 0 节引用的前文讨论 Android 中的输入通道与输入分发器。

**代码注释**

- 第 1 节从前往后遍历窗口，找到接收触摸的窗口就返回。Region 提供类似 STL 的迭代器。`mStorage` 存着手动排好序的矩形，末尾另加一个表示整个区域外接边界的矩形。若区域本身只是一个矩形，数组便只存它。
- 第 2.2 节省去了一处分支。外围触摸要限制在活动栈的区域内。如果可取得信箱式留边的内边界，就以它作为可触摸区域，避免盖住可触摸的留边，让触摸事件能从留边传到 Activity。非模态或全屏模态窗口另行处理。最后把区域平移到以 Surface 为基准的坐标系。
- 第 2.2.1 节的标志说明是否应依照可见内边距调整可触摸区域。原注特别说明，值为假时可见内边距以外的部分**不能触摸**，命中测试必须据此调整窗口框。获取区域的方法使用全局坐标。
- 第 3.1 节把针对一组 SurfaceControl 的修改放进一个原子事务。第 3.2 节计算屏幕边界时忽略透明区域，以免产生意外偏移。先转换到 Surface 坐标，再根据窗口框在屏幕上的位置定位可触摸区域，裁到框的范围内。
- 更新时先复制旧句柄，便于释放已消失的窗口。如果显示屏上没有窗口，移除全部句柄。焦点选最上层的有焦点窗口，随后插入或替换条目。及时释放已不存在的窗口信息，可让闲置输入通道尽快释放，避免一直等到句柄销毁甚至下一次垃圾回收。末段再次从前往后遍历并返回命中的窗口。

### 输入系统的数据流

原图署名 Gityuan.com。下列说明由本书编者据图补译（AI 辅助）。图中 EventEntry 1、2、3 是待分发的事件条目，DispatchEntry 1、2、3 是针对接收端的分发条目。enqueue 指入队，dequeue 指出队。

1. 左栏的 InputReader 从图中标作 `/dev/event/` 的设备读取输入。一次 `loopOnce` 依次经过 `EventHub.getEvents`、`processEventsLocked`、`notifyKey`，把事件放进 `mInboundQueue`。
2. 中栏的 InputDispatcher 在 `dispatchOnce` 中经 `dispatchOnceInnerLocked` 取出事件，调用 `findFocusedWindowTargetsLocked` 寻找焦点窗口。图中成功分支标作 `INJECTION_SUCCEEDED`。`enqueueDispatchEntriesLocked` 把分发条目放入 `outboundQueue`。当这个队列从空变为非空时，`startDispatchCycleLocked` 启动分发。按键经 `InputPublisher.publishKeyEvent` 和 `InputChannel::sendMessage` 发出，条目转入 `waitQueue`。
3. 右栏是界面线程中的 ViewRootImpl。消息经 `InputChannel.receiveMessage` 和 `InputConsumer.consume` 进入应用。应用分发事件后，经 `InputConsumer.sendFinishedSignal` 和 `InputChannel.sendMessage` 发回完成信号。
4. 回到中栏右侧，`Looper->pollOnce` 等待回执，`InputChannel.receiveMessage` 接收消息，`InputPublisher.receiveFinishedSignal` 读取完成信号，`finishDispatchCycleLocked` 将对应条目移出等待队列。
