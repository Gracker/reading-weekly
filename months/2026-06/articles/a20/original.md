# fw面试必考：Android Input 之iq，oq，wq及Perfetto中如何查看

背景：同学们经常在分析systrace或者perfetto时候，都会面临一个分析iq，oq，wq的问题，这个i

## 背景：

同学们经常在分析systrace或者perfetto时候，都会面临一个分析iq，oq，wq的问题，这个iq，oq，wq，到底是指的什么呢？ 其实这个在input专题的源码分析时候就有讲解过，不过那时候是完全基于源码分析的，没有和systrace或者perfetto结合起来分析，今天马哥就来补充一下这块知识。

## 1.复习源码解析iq,oq,wq:

这里可以先看一张网图概况复习一下：![](articles/a20/images/a20-001.png)

input正常流程如下：![](articles/a20/images/a20-002.png)一般都是

1、驱动先写入到字节节点

2、systemserver的InputReader线程监听读取节点转换数据，通知InputDispatcher

3、InputDispatcher接受到了数据，然后寻找对应合适窗口进行派发

这里3个过程中，离我们app处理最近的当然是第三个步骤，经常说的iq,oq,wq其实也是属于InputDispatcher类里面的变量

InboundQueue队列（"iq"）中一般放着InputDispatcher从inputreader中拿到的input事件，当然也可以不是inputreader因为有可能事件属于注入的，对应的代码如下：

frameworks/native/services/inputflinger/dispatcher/InputDispatcher.cpp

```c
void InputDispatcher::traceInboundQueueLengthLocked() {
    if (ATRACE_ENABLED()) {
        ATRACE_INT("iq", mInboundQueue.size());
    }
}
```

可以看到其实这里的iq就是代表InputDispatcher中mInboundQueue大小

OutboundQueue（"oq"）队列里面放的是即将要被派发给各个目标窗口App的事件 注意啦，这里的oq是带着有具体的目标窗口的

```c
void InputDispatcher::traceOutboundQueueLength(const Connection& connection) {
    if (ATRACE_ENABLED()) {
        char counterName[40];
        snprintf(counterName, sizeof(counterName), "oq:%s", connection.getWindowName().c_str());
        ATRACE_INT(counterName, connection.outboundQueue.size());
    }
}
```

WaitQueue队列里面记录的是已经派发给 App（"wq"），但是 App还在处理没有返回处理成功的事件； 这里基本上和oq一样的

```c
void InputDispatcher::traceWaitQueueLength(const Connection& connection) {
    if (ATRACE_ENABLED()) {
        char counterName[40];
        snprintf(counterName, sizeof(counterName), "wq:%s", connection.getWindowName().c_str());
        ATRACE_INT(counterName, connection.waitQueue.size());
    }
}
```

### 2 Android input 传递流程图

Android input 事件的整体传递流程见下网图。

![](articles/a20/images/a20-003.png)

### 3 perfetto trace 上 input 工作流

perfetto trace 包含的信息很丰富，怎么在浩如烟海的信息中寻找input的关键脉络呢？ 如下图：

![](articles/a20/images/a20-004.png)

按上图中序号，具体流程如下：

1. 底层产生一个Input事件，通过中断通知cpu, cpu响应中断并通知驱动去处理，kernel 往 /dev/input/event* 写数据。
2. InputReader 调用EventHub的 getEvents() 方法接收底层事件，把从 /dev/input/event* 中读取的raw event (struct input_event) 转成 android event (keymap/layout) ，然后交给 InputDispatcher 进行事件分发。
3. InputDispatcher 拿到 InputReader 获取的事件之后，对事件进行包装和分发。
4. InputDispatcher 执行 notifyKey 的时候，会将 Input 事件封装后放到 InboundQueue 也就是 "iq" 队列中，后续 InputDispatcher 循环处理 Input 事件的时候，就是从 InboundQueue 取出事件然后做处理。
5. InputDispatcher 找到target window后，将事件放入对应的target window OutboundQueue也就是 "oq" 队列中等待通过SocketPair双工信道发送到Target window。这里的 OutboundQueue 指的是要被 App 拿去处理的事件队列，每一个 App(Connection) 都对应有一个 OutboundQueue ，事件会先进入 InboundQueue ，然后被 InputDispatcher 派发到各个 App 的 OutboundQueue。
6. InputDispatcher把事件发送给具体的Target window后，会将事件从outboundQueue 中取出来放到WaitQueue也就是 "wq" 中，等待目标应用处理事件完成。并开启倒计时，如果超时，就会上报应用ANR异常事件。当分发出去的事件被处理完成，InputManagerService 就会从应用中得到一个回复，这里面会通过JNI通知InputDispatcher事件处理完成，此时就会移除 WaitQueue 中的事件，以免报ANR异常，从perfetto中看就是对应 App 的 WaitQueue 值减少了1。如果app主线程发生卡顿，那么 Input 事件没有及时被消耗，WaitQueue 这里就会看到堆积。
7. 当input触控事件传递到App进程后，先通过enqueueInputEvent函数放入 "aq" 本地待处理队列中。
8. 应用的UI线程在deliverInputEvent的流程中进行input事件的具体分发与处理。


### 4 Perfetto trace counter 速查表

| Counter | 全称 | 含义 | 异常信号 |
|---|---|---|---|
| iq | InboundQueue | InputDispatcher 待处理事件队列 | 堆积 >1 说明 dispatcher 处理不及时 |
| oq:[窗口名] | OutboundQueue | 各 App 窗口待接收事件队列 | 堆积说明 app 消费慢 |
| wq:[窗口名] | WaitQueue | 已发送等待 App 回复的事件队列 | 堆积说明 app 主线程阻塞，有 ANR 风险 |
| aq | App本地队列 | App 进程内待处理 Input 事件 | 堆积说明 App UI 线程处理不及时 |
