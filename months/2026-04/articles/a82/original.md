# 深入剖析 Android 音频录音：从 AudioFlinger 到 HAL 的完整之旅

背景在马哥车机手机audio子系统视频课程主要对声音的播放play部分深入剖析了AudioTrack到Hal全

## 背景

在[马哥车机手机audio子系统视频课程](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247491623&idx=1&sn=02024a0adb7cec35f176dd6c70dd44f8&scene=21#wechat_redirect)主要对声音的播放play部分深入剖析了AudioTrack到Hal全流程，对于AudioRecord到Hal的全流程其实也是差不多的的，这里也进行详细的剖析。

你是否好奇过 Android 手机是如何录音的？当你按下录音按钮，音频信号从麦克风进入系统，经过层层处理，最终到达你的应用。这个过程看似简单，实则涉及多个精心设计的组件和复杂的交互机制。

本文将带你深入 Android 15 的音频录音架构，从 AudioFlinger 的 RecordThread 到 HAL 层的 DevicePortSource，完整揭示音频数据是如何从硬件流向应用的。

## 整体架构概览

在开始之前，让我们先看看音频录音的整体架构：
![](articles/a82/images/a82-001.png)

在这里插入图片描述

这是一个典型的分层架构，每一层都有其特定的职责。接下来，我们将逐层深入，看看音频数据是如何在其中流动的。

## 1 、AudioFlinger 部分

### RecordThread：录音的主引擎

AudioFlinger 是 Android 音频系统的核心服务，而 RecordThread 则是负责录音的工作线程。让我们看看它的主循环：

```cpp
bool RecordThread::threadLoop()
{
    nsecs_t lastWarning = 0;
    inputStandBy();  // 初始进入standby状态

reacquire_wakelock:
    {
        audio_utils::lock_guard _l(mutex());
        acquireWakeLock_l();  // 获取唤醒锁，保持CPU唤醒
    }

    uint32_t sleepUs = 0;
    bool timestampCorrectionEnabled = false;

    // 主循环：持续读取和处理音频数据
    for (int64_t loopCount = 0;; ++loopCount) {
        Vector<sp<IAfRecordTrack>> activeTracks;
        sp<IAfRecordTrack> fastTrack;

        { // 加锁范围：管理活动tracks
            audio_utils::unique_lock _l(mutex());

            processConfigEvents_l();  // 处理配置变更事件

            // 检查是否有活动track
            size_t size = mActiveTracks.size();
            if (size == 0) {
                standbyIfNotAlreadyInStandby();  // 释放硬件资源
                releaseWakeLock_l();
                mWaitWorkCV.wait(_l);  // 等待新track启动
                goto reacquire_wakelock;
            }

            // 遍历活动tracks，更新状态
            for (size_t i = 0; i < size; ) {
                activeTrack = mActiveTracks[i];
                IAfTrackBase::track_state activeTrackState = activeTrack->state();

                switch (activeTrackState) {
                case IAfTrackBase::STARTING_2:
                    // Track即将变为ACTIVE
                    if (mStandby) {
                        mThreadMetrics.logBeginInterval();
                        mSnapshot.onBegin();
                        mStandby = false;  // 退出standby
                    }
                    activeTrack->setState(IAfTrackBase::ACTIVE);
                    break;

                case IAfTrackBase::ACTIVE:
                    // 正在录音
                    break;

                default:
                    break;
                }

                activeTracks.add(activeTrack);
                i++;
            }

            mActiveTracks.updatePowerState_l(this);
            updateMetadata_l();
            timestampCorrectionEnabled = isTimestampCorrectionEnabled_l();
            lockEffectChains_l(effectChains);
        }

        // 处理音效链
        size_t size = effectChains.size();
        for (size_t i = 0; i < size; i++) {
            effectChains[i]->process_l();
        }

        // === 关键：从HAL读取音频数据 ===
        int32_t rear = mRsmpInRear & (mRsmpInFramesP2 - 1);
        ssize_t framesRead = 0;
        const int64_t lastIoBeginNs = systemTime();

        size_t bytesRead;
        status_t result = mSource->read(
            (uint8_t*)mRsmpInBuffer + rear * mFrameSize,
            mBufferSize,
            &bytesRead);  // ← 关键调用

        if (result < 0) {
            framesRead = result;
        } else {
            framesRead = bytesRead / mFrameSize;
        }

        const int64_t lastIoEndNs = systemTime();

        // 更新时间戳
        if (framesRead >= 0) {
            mTimestamp.mPosition[ExtendedTimestamp::LOCATION_SERVER] += framesRead;
            mTimestamp.mTimeNs[ExtendedTimestamp::LOCATION_SERVER] = lastIoEndNs;
        }

        // 从内核获取硬件时间戳
        if (mSource->getCapturePosition(&position, &time) == NO_ERROR) {
            mTimestamp.mPosition[ExtendedTimestamp::LOCATION_KERNEL] = position;
            mTimestamp.mTimeNs[ExtendedTimestamp::LOCATION_KERNEL] = time;
        }
    }
}
```

**这个主循环在做什么？**

1. **管理活动 tracks** ：检查是否有录音请求，如果没有就进入 standby 状态
2. **读取音频数据** ：通过 mSource->read() 从 HAL 层获取音频数据
3. **更新时间戳** ：记录读取时间和位置信息
4. **分发数据** ：将读取的数据分发给各个录音 track

**关键点** ：mSource 是一个 Source* 类型的指针，通常指向 AudioStreamIn 对象，这是我们下一站的主角。

## 2、AudioStreamIn - HAL 的抽象层部分

AudioStreamIn 是 AudioFlinger 对 HAL 的抽象封装，它实现了 Source 接口：

```cpp
class AudioStreamIn : public Source {
public:
    const AudioHwDevice* const audioHwDev;
    sp<StreamInHalInterface> stream;  // ← HAL接口
    const audio_input_flags_t flags;

    // 实现Source接口
    status_t read(void* buffer, size_t bytes, size_t* read) override;
    status_t getCapturePosition(int64_t* frames, int64_t* time) override;
    status_t standby() override;
};
```

### read() 方法的实现

```cpp
status_t AudioStreamIn::read(void* buffer, size_t bytes, size_t* read)
{
    // 直接调用HAL stream的read方法
    const status_t result = stream->read(buffer, bytes, read);

    // 统计读取的帧数（用于position计算）
    if (result == OK && *read > 0 && mHalFrameSize > 0) {
        mFramesRead += *read / mHalFrameSize;
    }

    return result;
}
```

看起来很简单，对吧？AudioStreamIn 只是一个薄薄的封装层，真正的魔法在 stream->read() 中。这里的 stream 是 StreamInHalInterface 类型的智能指针。

## 3、StreamHalAidl - AIDL HAL 的实现

在 Android 15 中，Audio HAL 主要使用 AIDL（Android Interface Definition Language）而不是旧的 HIDL。StreamInHalAidl 是 AIDL HAL 的具体实现。

### FMQ：高性能的 IPC 机制

在深入了解 StreamInHalAidl 之前，我们需要先了解 **FMQ（Fast Message Queue）** 。

**为什么需要 FMQ？**

传统的 Binder IPC 在传输大量数据时会遇到性能瓶颈：

- 需要序列化和反序列化

- 需要多次内存拷贝

- 延迟较高

对于音频这种高频、大数据量的场景，Binder 的性能显然不够用。于是 Android 引入了 FMQ：

- 使用共享内存

- 避免数据拷贝

- 通过事件标志（EventFlag）同步

- 延迟极低

### transfer() 方法：数据传输的核心

```cpp
status_t StreamInHalAidl::transfer(void *buffer, size_t bytes, size_t *transferred)
{
    if (!mStream || mContext.getDataMQ() == nullptr) return NO_INIT;

    mWorkerTid.store(gettid(), std::memory_order_release);

    // 如果流处于STANDBY状态，启动流
    if (getState() == StreamDescriptor::State::STANDBY) {
        StreamDescriptor::Reply reply;
        RETURN_STATUS_IF_ERROR(sendCommand(
            makeHalCommand<HalCommand::Tag::start>(), &reply));
        if (reply.state != StreamDescriptor::State::IDLE) {
            ALOGE("%s: failed to get the stream out of standby", __func__);
            return INVALID_OPERATION;
        }
    }

    StreamContextAidl::DataMQ::Error fmqError = StreamContextAidl::DataMQ::Error::NONE;
    std::string fmqErrorMsg;

    // 构造burst命令
    StreamDescriptor::Command burst =
        StreamDescriptor::Command::make<StreamDescriptor::Command::Tag::burst>(bytes);

    // === 对于输入流：从DataMQ读取HAL写入的数据 ===
    if (mIsInput) {
        LOG_ALWAYS_FATAL_IF(*transferred > bytes,
                "%s: HAL module read %zu bytes, exceeds requested %zu",
                __func__, *transferred, bytes);

        // ← 核心：从FMQ读取音频数据
        if (auto toRead = mContext.getDataMQ()->availableToRead(&fmqError, &fmqErrorMsg);
                toRead != 0 &&
                !mContext.getDataMQ()->read(static_cast<int8_t*>(buffer), toRead)) {
            ALOGE("%s: failed to read %zu bytes from data MQ", __func__, toRead);
            return NOT_ENOUGH_DATA;
        }
    }

    return OK;
}
```

**这段代码的关键步骤：**

1. **状态检查** ：如果流在 STANDBY 状态，先启动它
2. **构造命令** ：创建 burst 命令，请求读取指定字节数
3. **发送命令** ：通过 sendCommand() 发送到 HAL 进程（同步调用）
4. **读取数据** ：从 FMQ 的 DataMQ 读取 HAL 写入的数据

**FMQ 的神奇之处** ：数据传输通过共享内存完成，零拷贝，性能极佳！

## 4、HAL 服务层 - ReadThread

现在让我们跨越进程边界，进入 HAL 服务进程。HAL 服务运行在独立的进程中，负责实际的音频数据采集。

### ReadThread：HAL 的后台工作者

```cpp
struct ReadThread : public IOThread {
    typedef MessageQueue<IStreamIn::ReadParameters, kSynchronizedReadWrite> CommandMQ;
    typedef MessageQueue<IStreamIn::ReadStatus, kSynchronizedReadWrite> StatusMQ;
    typedef MessageQueue<uint8_t, kSynchronizedReadWrite> DataMQ;

    void threadLoop() {
        util::setThreadPriority(SP_AUDIO_SYS, PRIORITY_AUDIO);
        mTid.set_value(pthread_self());

        while (true) {
            uint32_t efState = 0;

            // 等待事件：NOT_FULL | EXIT | STAND_BY
            mEfGroup->wait(MessageQueueFlagBits::NOT_FULL | EXIT_REQUEST | STAND_BY_REQUEST,
                           &efState);

            if (efState & EXIT_REQUEST) {
                return;  // 退出线程
            }

            if (efState & STAND_BY_REQUEST) {
                mSource.reset();  // 释放音频源
            }

            if (efState & (MessageQueueFlagBits::NOT_FULL | 0)) {
                // 如果没有音频源，创建DevicePortSource
                if (!mSource) {
                    mSource = DevicePortSource::create(
                        mDataMQ.getQuantumCount(),
                        mStream->getDeviceAddress(),
                        mStream->getAudioConfig(),
                        mStream->getAudioOutputFlags(),
                        mStream->getFrameCounter());
                    LOG_ALWAYS_FATAL_IF(!mSource);
                }

                processCommand();  // 处理命令
            }
        }
    }
};
```

**ReadThread 的工作流程：**

1. **等待事件** ：通过 EventFlag 等待 DataMQ 有空间可写
2. **创建音频源** ：如果需要，创建 DevicePortSource
3. **处理命令** ：从 CommandMQ 读取命令并执行

### processCommand()：命令分发器

```cpp
void ReadThread::processCommand()
{
    IStreamIn::ReadParameters rParameters;

    // 从CommandMQ读取命令参数
    if (!mCommandMQ.read(&rParameters)) {
        return;  // 没有命令
    }

    IStreamIn::ReadStatus rStatus;

    // 根据命令类型处理
    switch (rParameters.command) {
        case IStreamIn::ReadCommand::READ:
            // === 核心命令：读取音频数据 ===
            rStatus = doRead(rParameters);
            break;

        case IStreamIn::ReadCommand::GET_CAPTURE_POSITION:
            // 获取位置信息
            rStatus = doGetCapturePosition();
            break;

        default:
            ALOGE("Unknown read thread command code %d", rParameters.command);
            rStatus.retval = FAILURE(Result::NOT_SUPPORTED);
            break;
    }

    rStatus.replyTo = rParameters.command;

    // 将状态写回StatusMQ
    if (!mStatusMQ.write(&rStatus)) {
        ALOGE("Status MQ write failed");
    }

    // 唤醒客户端
    mEfGroup->wake(MessageQueueFlagBits::NOT_EMPTY | 0);
}
```

### doRead()：实际的数据读取

```cpp
IStreamIn::ReadStatus doRead(const IStreamIn::ReadParameters &rParameters)
{
    // 定义MQWriter：将数据写入FMQ的DataMQ
    struct MQWriter : public IWriter {
        explicit MQWriter(DataMQ &mq) : dataMQ(mq) {}

        size_t operator()(const void *dst, size_t sz) override {
            // 写入共享内存队列
            if (dataMQ.write(static_cast<const uint8_t *>(dst), sz)) {
                totalWritten += sz;
                return sz;
            } else {
                ALOGE("DataMQ::write failed");
                return 0;
            }
        }

        size_t totalWritten = 0;
        DataMQ &dataMQ;
    };

    // 计算本次可读取的字节数
    const size_t bytesToRead = std::min(mDataMQ.availableToWrite(),
                                        static_cast<size_t>(rParameters.params.read));

    // 创建MQWriter
    MQWriter writer(mDataMQ);

    // === 核心调用：从DevicePortSource读取音频数据 ===
    const size_t framesLost =
        mSource->read(mStream->getEffectiveVolume(), bytesToRead, writer);

    // 统计丢失的帧数（用于错误报告）
    if (framesLost > 0) {
        mStream->addInputFramesLost(framesLost);
    }

    // 构造返回状态
    IStreamIn::ReadStatus status;
    status.retval = Result::OK;
    status.reply.read = writer.totalWritten;  // 实际写入的字节数
    return status;
}
```

**这里的巧妙之处** ：MQWriter 实现了 IWriter 接口，它将 operator() 重载为向 FMQ 写入数据。这样，DevicePortSource::read() 就可以通过 IWriter 接口将数据写入 FMQ，而不需要知道底层的实现细节。

## 5、DevicePortSource - 音频源的工厂

DevicePortSource 是 HAL 层的音频源抽象，它支持多种设备类型：

```cpp
struct DevicePortSource {
    virtual ~DevicePortSource() {}
    virtual Result getCapturePosition(uint64_t &frames, uint64_t &time) = 0;
    virtual size_t read(float volume, size_t bytesToRead, IWriter &) = 0;

    static std::unique_ptr<DevicePortSource> create(
        size_t writerBufferSizeHint,
        const DeviceAddress &,
        const AudioConfig &,
        const hidl_vec<AudioInOutFlag> &,
        uint64_t &frames);
};
```

### 工厂方法：创建合适的音频源

```cpp
std::unique_ptr<DevicePortSource>
DevicePortSource::create(size_t writerBufferSizeHint,
                         const DeviceAddress &address,
                         const AudioConfig &cfg,
                         const hidl_vec<AudioInOutFlag> &flags,
                         uint64_t &frames)
{
    // 验证格式：只支持PCM_16_BIT
    if (xsd::stringToAudioFormat(cfg.base.format) != xsd::AudioFormat::AUDIO_FORMAT_PCM_16_BIT) {
        ALOGE("unexpected format: '%s'", cfg.base.format.c_str());
        return FAILURE(nullptr);
    }

    // 根据设备类型创建相应的音频源
    switch (xsd::stringToAudioDevice(address.deviceType)) {
    case xsd::AudioDevice::AUDIO_DEVICE_IN_DEFAULT:
    case xsd::AudioDevice::AUDIO_DEVICE_IN_BUILTIN_MIC:
        // 检查是否使用模拟输入（用于测试）
        if (GetBoolProperty("ro.boot.audio.tinyalsa.simulate_input", false)) {

        } else {
            // === 核心路径：使用TinyALSA从真实硬件读取 ===
            auto sourceptr = TinyalsaSource::create(
                talsa::kPcmCard,
                talsa::kPcmDevice,
                cfg,
                writerBufferSizeHint,
                frames);

            if (sourceptr != nullptr) {
                return sourceptr;
            } else {
                ALOGW("failed to create alsa source; creating a tone source instead.");
            }
        }
        break;

}
```

## 6、TinyalsaSource - 真实硬件音频源

TinyalsaSource 是真实硬件音频源的实现，它使用 TinyALSA 库从 ALSA（Advanced Linux Sound Architecture）设备读取数据。

### 双线程架构：生产和消费的解耦

TinyalsaSource 采用了经典的生产者-消费者模式，使用双线程架构：
![](articles/a82/images/a82-002.png)

在这里插入图片描述

**为什么需要双线程？**

1. **解耦生产和消费** ：ALSA 的读取频率与上层的调用频率可能不同
2. **平滑突发数据** ：RingBuffer 可以缓冲一定量的数据
3. **提高稳定性** ：即使上层调用延迟，生产者线程仍然可以持续读取

### TinyalsaSource 的实现

```cpp
struct TinyalsaSource : public DevicePortSource {
    TinyalsaSource(unsigned pcmCard, unsigned pcmDevice,
                   const AudioConfig &cfg, uint64_t &frames)
            : mStartNs(systemTime(SYSTEM_TIME_MONOTONIC))
            , mSampleRateHz(cfg.base.sampleRateHz)
            , mFrameSize(util::countChannels(cfg.base.channelMask) * sizeof(int16_t))
            , mReadSizeFrames(cfg.frameCount)
            , mFrames(frames)
            // === 关键：创建3倍环形缓冲区 ===
            , mRingBuffer(mFrameSize * cfg.frameCount * 3)
            , mMixer(pcmCard)
            , mPcm(talsa::pcmOpen(pcmCard, pcmDevice,
                                  util::countChannels(cfg.base.channelMask),
                                  cfg.base.sampleRateHz,
                                  cfg.frameCount,
                                  false /* isOut */)) {
        // 启动生产者线程
        if (mPcm) {
            mProduceThread = std::thread(&TinyalsaSource::producerThread, this);
        } else {
            mProduceThread = std::thread([](){});
        }
    }

    ~TinyalsaSource() {
        mProduceThreadRunning = false;
        mProduceThread.join();
    }
```

### 生产者线程：从 ALSA 持续读取

```cpp
void producerThread()
{
    util::setThreadPriority(SP_AUDIO_SYS, PRIORITY_AUDIO);
    std::vector<uint8_t> readBuf(mReadSizeFrames * mFrameSize);

    while (mProduceThreadRunning) {
        // === 关键：在环形缓冲区中腾出空间 ===
        const size_t bytesLost = mRingBuffer.makeRoomForProduce(readBuf.size());
        mFramesLost += bytesLost / mFrameSize;  // 统计丢失的帧数

        // 获取生产chunk
        auto produceChunk = mRingBuffer.getProduceChunk();

        // === 核心循环：从ALSA读取数据 ===
        if (produceChunk.size < readBuf.size()) {
            // RingBuffer空间有限，先读取到临时缓冲区
            const size_t sz = doRead(readBuf.data(), readBuf.size());
            if (sz > 0) {
                mRingBuffer.produce(readBuf.data(), sz);
            }
        } else {
            // RingBuffer有足够空间，直接读取到目标位置
            const size_t sz = doRead(produceChunk.data, readBuf.size());
            if (sz > 0) {
                mRingBuffer.produce(readBuf.size());
            }
        }
    }
}
```

**生产者线程的工作流程：**

1. **准备空间** ：在 RingBuffer 中腾出空间
2. **读取数据** ：从 ALSA PCM 设备读取音频数据
3. **写入缓冲区** ：将数据写入 RingBuffer
4. **持续循环** ：不断重复上述步骤

### 消费者线程：响应上层调用

device/generic/goldfish/audio/device_port_source.cpp TinyalsaSource的

```cpp
size_t read(float volume, size_t bytesToRead, IWriter &writer) override
{
    const AutoMutex lock(mFrameCountersMutex);

    // 计算需要等待的帧数
    const size_t waitFrames = getWaitFramesNowLocked(bytesToRead / mFrameSize);
    const auto blockUntil =
        std::chrono::high_resolution_clock::now() +
            std::chrono::microseconds(waitFrames * 1000000 / mSampleRateHz);

    // 主循环：读取请求的字节数
    while (bytesToRead > 0) {
        // === 关键：等待环形缓冲区有数据可消费 ===
        if (mRingBuffer.waitForConsumeAvailable(blockUntil
                + std::chrono::microseconds(kMaxJitterUs))) {

            // 如果缓冲区有足够数据，确保不会太快（不超过系统时间）
            if (mRingBuffer.availableToConsume() >= bytesToRead) {
                std::this_thread::sleep_until(blockUntil);
            }

            // === 从环形缓冲区获取数据chunk ===
            auto chunk = mRingBuffer.getConsumeChunk();
            const size_t writeBufSzBytes = std::min(chunk.size, bytesToRead);

            // === 关键：应用音量控制 ===
            aops::multiplyByVolume(volume,
                                   static_cast<int16_t *>(chunk.data),
                                   writeBufSzBytes / sizeof(int16_t));

            // === 写入数据（通过IWriter接口写入FMQ） ===
            writer(chunk.data, writeBufSzBytes);

            mRingBuffer.consume(chunk, writeBufSzBytes);

            bytesToRead -= writeBufSzBytes;
            mSentFrames += writeBufSzBytes / mFrameSize;
        } else {
            // === 关键：如果数据迟到，插入静音 ===
            ALOGD("pcm_readi was late delivering frames, inserting %zu us of silence",
                  size_t(1000000 * bytesToRead / mFrameSize / mSampleRateHz));

            // 静音缓冲区（全零）
            static const uint8_t zeroes[256] = {0};

            while (bytesToRead > 0) {
                const size_t nZeroFrames =
                    std::min(bytesToRead, sizeof(zeroes)) / mFrameSize;
                const size_t nZeroBytes = nZeroFrames * mFrameSize;

                // 写入静音
                writer(zeroes, nZeroBytes);
                bytesToRead -= nZeroBytes;
                mSentFrames += nZeroFrames;
            }
            break;
        }
    }

    return mFramesLost.exchange(0);
}
```

**消费者线程的工作流程：**

1. **计算等待时间** ：根据硬件采样速度计算应该等待的时间
2. **等待数据** ：等待 RingBuffer 有足够的数据
3. **读取数据** ：从 RingBuffer 读取数据
4. **应用音量** ：将音频数据乘以音量倍数
5. **写入 FMQ** ：通过 IWriter 接口将数据写入 FMQ
6. **错误处理** ：如果数据迟到，插入静音

### 从 ALSA 读取：doRead() 方法

```cpp
size_t doRead(void *dst, size_t sz)
{
    // === 核心调用：从TinyALSA PCM设备读取音频数据 ===
    const int n = talsa::pcmRead(mPcm.get(), dst, sz, mFrameSize);

    if (n > 0) {
        return n;
    } else {
        return 0;  // 读取失败
    }
}
```

**这就是最终的硬件访问！** talsa::pcmRead() 最终会调用 ALSA 库，从物理的音频硬件读取数据。

## 数据流的完整旅程

现在让我们把整个数据流串联起来，看看音频数据是如何从硬件流向应用的：

```cpp
1. 物理麦克风
   ↓ 模拟音频信号
2. ALSA/PCM设备
   ↓ talsa::pcmRead()
3. TinyalsaSource::producerThread()
   ↓ 持续读取，写入RingBuffer
4. RingBuffer (环形缓冲区)
   ↓ 3倍缓冲，解耦生产消费
5. TinyalsaSource::read()
   ↓ 从RingBuffer读取，应用音量
6. MQWriter::operator()
   ↓ 写入共享内存
7. FMQ (Fast Message Queue)
   ↓ 零拷贝IPC
8. StreamHalAidl::transfer()
   ↓ 从DataMQ读取
9. AudioStreamIn::read()
   ↓ 直接传递
10. RecordThread::threadLoop()
    ↓ 写入重采样缓冲区
11. 重采样/处理
    ↓ 采样率转换，通道映射
12. RecordTrack
    ↓ 分发给每个活动track
13. AudioRecord客户端
    ↓ 应用读取
14. 应用层
    ↓ 处理音频数据
15. 最终输出 (录音文件/网络流)
```

## 关键技术亮点

### 1. FMQ：零拷贝的高性能 IPC

**传统 Binder IPC 的问题：**

- 数据需要序列化/反序列化

- 需要多次内存拷贝

- 延迟较高

**FMQ 的解决方案：**

- 使用共享内存，零拷贝

- 通过 EventFlag 同步，延迟极低

- 适合高频数据传输

### 2. RingBuffer：解耦生产和消费

**为什么需要 RingBuffer？**

1. **频率不匹配** ：ALSA 读取频率与上层调用频率可能不同
2. **突发数据** ：系统可能有突发性的音频数据
3. **容错能力** ：提供一定的缓冲，防止 underrun/overrun

**3倍缓冲设计：**

- 1倍：当前正在处理的数据

- 1倍：ALSA 正在采集的数据

- 1倍：缓冲余量，处理突发和抖动

### 3. 双线程架构：生产者和消费者

**生产者线程（producerThread）：**

- 持续从 ALSA 读取

- 不受上层调用频率影响

- 保持硬件持续工作

**消费者线程（read）：**

- 响应上层 read 调用

- 从 RingBuffer 读取数据

- 应用音量控制

**优势：**

- 解耦生产和消费

- 提高系统稳定性

- 优化性能

### 4. 容错设计

**静音插入：**

```c
if (!mRingBuffer.waitForConsumeAvailable(deadline)) {
    // 数据迟到，插入静音
    writer(zeroes, nZeroBytes);
}
```

**自动重试：**

```c
for (int retries = 0; retries <= 2; ++retries) {
    framesRead = mPipeSource->read(buffer, framesToRead);
    if (framesRead != OVERRUN) break;
}
```

**Standby 恢复：**

```c
if (framesRead < 0) {
    inputStandBy();  // 强制standby以尝试恢复
    sleepUs = kRecordThreadSleepUs;
}
```

## 性能分析

**优先级调度：**

```cpp
// 设置音频优先级线程
util::setThreadPriority(SP_AUDIO_SYS, PRIORITY_AUDIO);
// PRIORITY_AUDIO = -16，确保实时调度
```

**零拷贝传输：**

```text
// 使用FMQ的共享内存，避免memcpy
dataMQ.write(buffer, size);  // 写入共享内存
dataMQ.read(buffer, size);  // 从共享内存读取
```

## 常见问题解答

### Q1: 为什么使用 FMQ 而不是普通 Binder？

**A** : FMQ 使用共享内存，避免了 Binder 的序列化/反序列化开销和多次内存拷贝，延迟降低约 50-70%，特别适合音频这种高频、大数据量的场景。

### Q2: RingBuffer 为什么是 3 倍缓冲？

**A** :

- 1 倍：当前正在处理的数据

- 1 倍：ALSA 正在采集的数据

- 1 倍：缓冲余量，处理突发和抖动

这样可以最大程度地避免 underrun/overrun。

### Q3: 为什么 TinyalsaSource 需要双线程？

**A** :

- **解耦生产消费** ：ALSA 读取频率与上层调用频率可能不同

- **平滑突发数据** ：RingBuffer 可以缓冲一定量的数据

- **提高稳定性** ：即使上层调用延迟，生产者线程仍然可以持续读取

### Q4: 如何调试音频录音问题？

**A** :

1. **检查 logcat** :

```text
   logcat | grep -E "AudioFlinger|audio_hw"
```

2. **检查 ATRACE** :

```text
   systrace.py --time=10 -o trace.html sched audio
```

3. **检查 overrun** :

```text
   logcat | grep "overrun"
```

4. **检查延迟** :

```text
   logcat | grep "pcm_readi was late"
```

## 参考代码位置

```cpp
frameworks/av/services/audioflinger/
├── Threads.cpp:8324        # RecordThread::threadLoop()
├── datapath/
│   ├── AudioStreamIn.cpp:128  # AudioStreamIn::read()
└── ...

frameworks/av/media/libaudiohal/impl/
└── StreamHalAidl.cpp:369   # StreamHalAidl::transfer()

device/generic/goldfish/audio/
├── stream_in.cpp:103       # ReadThread::threadLoop()
├── stream_in.cpp:167       # ReadThread::doRead()
├── device_port_source.cpp:421  # DevicePortSource::create()
└── device_port_source.cpp:52   # TinyalsaSource
```

*** ** * ** ***

相关audio更多独家干货课程相关优惠购买请私聊马哥微信号：  



[开学第一课：安卓音频框架Audio子系统实战专题--首发优惠活动](https://mp.weixin.qq.com/s?__biz=MzkzOTQ4NDUyNg==&mid=2247491623&idx=1&sn=02024a0adb7cec35f176dd6c70dd44f8&scene=21#wechat_redirect)

安卓音频框架Audio子系统实战专题

<br />

千里马学框架  

，赞   
7  
