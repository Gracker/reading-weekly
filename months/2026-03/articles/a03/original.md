# Android渲染之SurfaceFlinger的GPU合成

**太长不读总结：**

1.
   1. surfaceflinger 在合成的时候，首先要做裁决（因为有的活hwc干不了，比如圆角，模糊透明等），选择是HWC还是gpu的合成，裁决是让HWC做的，结果是计算出来哪些layer必须是要用GPU来合成的。
2.
   2. 判断出来后会把待GPU合成的图层Layers通过renderengine(SkiaGLRenderEngine)绘制到一块GraphicBuffer中。
3.
   3. 然后把这块GraphicBuffer图形缓存通过调用setClientTarget传递给HWC模块，HWC进一步处理后把这个GraphicBuffer中的图像呈现到屏幕上。

我们在trace中都会看到sf在合成时候的每一帧关键的present，总的流程就是这样，本文会分析这个present的trace中的细节。  


![](images/a03-001.png)

#### 编者原图转写与补译（图 1，AI 辅助）

原图为 SurfaceFlinger 与 RenderEngine 的时序局部。红字依次为「present 的总流程」「drawLayers 到 RenderEnging 的 skia 提交到 gpu」「提交到 gpu 返回一个 fence」「送显流程，通过 hwc 通知 dpu 开始送显」。`RenderEnging` 是图中原有拼写。

主要标签：`REThread:drawLayers`（RE 线程绘制图层）、`drawLayersInternal for Common Panel (4619827677550801152)`（通用面板内部图层绘制）、`flush surface`（刷出表面）、`commit 23228`（提交 23228）、`composite 23228`（合成 23228）、`present`（呈现）、`prepareFrameAsync`（异步准备帧）、`presentFrameAndReleaseLayers`（呈现帧并释放图层）、`composeSurfaces`（合成表面）、`presentAndGetReleaseFences`（呈现并取得释放栅栏）、`wait for earliest present time`（等待最早呈现时间）、`HwcPresentDisplay`（HWC 呈现显示）、`binder transaction`（Binder 事务）。长事件标签末尾及窄条标签为原图自身截短，不能从图中补成完整函数名。图中没有可读时间刻度，不能据此计算耗时；红字是作者批注，不等于 GPU 完成或实际扫描输出的独立时间证据。


分析源码的时候，先弄明白这个图：**sf最终和hwc进行交互，交互过程的核心是sf会通过自己主线程中的HwComposer对象，进而拿到它里面的hwcDisplay对象，然后**hwcDisplay** 通过Hwc2:composer的代理binder调用到HWC进程，这是主线，要不然一会一个composer，代码绕的真晕。**   


![](images/a03-002.png)

#### 编者原图转写与补译（图 2，AI 辅助）

此图说明 SurfaceFlinger 主线程中多显示屏的 `HWComposer`、`hwcDisplay` 与共享 Composer 实例之间的关系，以及通过 Binder 连接厂商 HWC HAL 服务进程、对应物理屏幕的结构。

## 正文转写与补译

### SurfaceFlinger 主线程

原图标题：`surfaceflinger主线程`

内部包含 `HWComposer`（硬件合成器），其显示屏数据成员为：

```text
mDisplayData= (unordered_map<HalDisplayId, DisplayData>)
```

中译：`mDisplayData` 为无序映射，键为 `HalDisplayId`（HAL 显示屏标识），值为 `DisplayData`（显示屏数据）。

其中包含三个显示屏对象：

| 原文标注 | 中文对应 |
|---|---|
| `[id_0 主屏]` / `hwcDisplay` | 主屏，标识为 `id_0`；对应 `hwcDisplay` 对象 |
| `[id_1 副屏]` / `hwcDisplay` | 副屏，标识为 `id_1`；对应 `hwcDisplay` 对象 |
| `id_2 虚拟屏]` / `hwcDisplay` | 虚拟屏，标识为 `id_2`；对应 `hwcDisplay` 对象 |

右侧红字注释：

> 这里的每个 hwcDisplay  
> 内部都持有若干 HWC2::Layer，对应该屏幕要被渲染的图层

三个 `hwcDisplay` 分别通过标注为 `mComposer` 的箭头，指向同一个对象：

```text
Hwc2::Composer (aidlComposerHal/HIDLComposerHal
```

中译：`Hwc2::Composer`（合成器），括注涉及 `aidlComposerHal` / `HIDLComposerHal`。原图该行未见闭合右括号。

框内说明：

> 所有 Display 共享这一个 Composer 实例  
> 方法签名都带 displayId 参数来区分屏幕

其中，`Display` 意为显示屏，`Composer` 意为合成器，`displayId` 意为显示屏标识。

右侧黑字注释：

> 所有 hwcDisplay 内部持有mComposer的全局对象，也就是

右侧红字接续说明：

> HWC通信的代理

### Binder 连接与 HWC HAL 服务进程

上述共享 Composer 对象通过向下箭头连接到服务进程，箭头标注：

```text
Binder
```

中译：Binder，进程间通信机制。

服务进程框内原文：

> HWC HAL 服务进程（厂商实现）

```text
android.hardware.graphics.composer3-service
```

中译：Android 硬件图形 Composer 3 服务；HWC HAL 为硬件合成器硬件抽象层。

框内三个显示屏分别向下连接物理屏幕：

| 服务进程内标注 | 中译 | 箭头指向 |
|---|---|---|
| `Display 1` | 显示屏 1 | 物理屏1 |
| `Display 2` | 显示屏 2 | 物理屏2 |
| `Display 3` | 显示屏 3 | 物理屏3 |

## 装饰水印

右下角：微信图标及“公众号 · zhiwang”。


### 1. present总流程

这个对应的代码在Output.cpp中。**先通过注释给出主要流程。**

    ftl::Future<std::monostate> Output::present(
            const compositionengine::CompositionRefreshArgs& refreshArgs) {
        ATRACE_FORMAT("%s for %s", __func__, mNamePlusId.c_str());  // 这个是对应的trace

        writeCompositionState(refreshArgs); // 这个关键，先把所有的图层都写进去到了hwc，为后面是选择hwc合成还是gpu合成做好准备
        
        GpuCompositionResult result;
        const bool predictCompositionStrategy = canPredictCompositionStrategy(refreshArgs);
        if (predictCompositionStrategy) {
            result = prepareFrameAsync(); // 实际上抓trace能看到很多是走的这个分支。这个其实是一个预测，减少做合成策略判断的逻辑
        } else {
            prepareFrame();  // 核心是跨进程到hwc，让hwc进行来判断哪些HWC来合成，哪些GPU来合成
        }

        devOptRepaintFlash(refreshArgs);
        finishFrame(std::move(result));  //下来就是这个是核心，调用composeSurfaces核心方法合成，composeSurfaces会提交到RenderEnging调用skia进而到GPU
        ftl::Future<std::monostate> future;
        if (mOffloadPresent) {
            future = presentFrameAndReleaseLayersAsync();

            // Only offload for this frame. The next frame will determine whether it
            // needs to be offloaded. Leave the HwcAsyncWorker in place. For one thing,
            // it is currently presenting. Further, it may be needed next frame, and
            // we don't want to churn.
            mOffloadPresent = false;
        } else {
            presentFrameAndReleaseLayers();
            future = ftl::yield<std::monostate>({});
        }
        renderCachedSets(refreshArgs);
        return future;
    }

接下来一个个进行分析。

#### 1.1. writeCompositionState刷写所有图层到HWC

第一个核心是 writeCompositionState,它会把所有的layer先writeToHwc，**写过去的目的是先默认都给到HWC，但是毕竟有的活（圆角等）HWC是干不了的， HWC只能内存覆盖合成，一些比较酷炫的动效还是要GPU来干。** ：

    void Output::writeCompositionState(const compositionengine::CompositionRefreshArgs& refreshArgs) {
        ATRACE_CALL();
        ALOGV(__FUNCTION__);
        for (auto* layer : getOutputLayersOrderedByZ()) {
            peekThroughLayer->writeStateToHWC(includeGeometry, false, z++, overrideZ,
                                              isPeekingThrough);
            outputLayerHash ^= android::hashCombine(
                    reinterpret_cast<uint64_t>(&peekThroughLayer->getLayerFE()),
                    z, includeGeometry, overrideZ, isPeekingThrough,
                    peekThroughLayer->requiresClientComposition());
                }
            }

            layer->writeStateToHWC(includeGeometry, skipLayer, z++, overrideZ, isPeekingThrough);
            if (!skipLayer) {
                outputLayerHash ^= android::hashCombine(
                        reinterpret_cast<uint64_t>(&layer->getLayerFE()),
                        z, includeGeometry, overrideZ, isPeekingThrough,
                        layer->requiresClientComposition());
            }
        }
        editState().outputLayerHash = outputLayerHash;
    }

**但是请注意，这里writeStateToHWC写到HWC的时候是没有直接binder过去的，而是放在一个缓存中，等待validate一把写过去。从trace上也能看出来没有binder** ，所以只是写到临时的内存里面,有一个writer和reader的概念， **暂时理解就是一个c++的vector，把数据缓存起来。** 。

      writeCompositionState()
        │
        ├─ hwcLayer->setDisplayFrame()  ─→ writer.append()  (本地内存)
        ├─ hwcLayer->setBuffer()        ─→ writer.append()  (本地内存)
        ├─ hwcLayer->setBlendMode()     ─→ writer.append()  (本地内存)
        ├─ hwcLayer->setCompositionType()→ writer.append()  (本地内存)


![](images/a03-003.png)

#### 编者原图转写与补译（图 3，AI 辅助）

此图为图形合成与呈现任务的时间线局部，展示编号 `9908` 的运行、合成、呈现状态，以及相关任务条的名称和层级；部分文字被原图边界或任务条宽度截断。图中未显示时间刻度或单位。

## 正文转写与中译

### 状态及主任务条（自上而下）

| 原文 | 中文对应 |
|---|---|
| `9908` | 编号 `9908` |
| `9908` | 编号 `9908` |
| `Running` | 正在运行 |
| `composite 9908` | 合成 `9908` |
| `present` | 呈现 |
| `present for Common Panel (461982`[原图裁切] | 为 Common Panel（通用面板）呈现，括号内编号可见部分为 `461982`[原图裁切] |

### 下方任务条

| 位置 | 原文 | 中文对应 |
|---|---|---|
| 左侧蓝色条 | [原图裁切]`anComposition` | 名称左端被裁切；可见 `Composition` 部分意为“合成” |
| 左侧绿色条 | `plan` | 规划 |
| 左侧紫色条 | `flattenLayers` | 展平图层 |
| 左下浅紫色条 | `me...` | 名称以省略号截短，可见部分不足以完整翻译 |
| 左下青绿色条 | `b` | 标识符 `b` |
| 中部蓝色条 | `writeCompositionState` | 写入合成状态 |
| 中部下一行蓝色条 | `writeCompositionSta...` | 写入合成状[名称以省略号截短] |

中部两条蓝色任务条外有红色矩形框。右侧另有多层彩色任务条，无可见文字。

## 装饰水印

右下角有微信图标及公众号水印。


#### 1.2.prepareFrame裁决hwc干活还是gpu干活

Output.cpp中第二个核心是prepareFrame

    void Output::prepareFrame() {
        ATRACE_CALL();
        ALOGV(__FUNCTION__);

        auto& outputState = editState();
        if (!outputState.isEnabled) {
            return;
        }

        std::optional<android::HWComposer::DeviceRequestedChanges> changes;
        bool success = chooseCompositionStrategy(&changes);
        resetCompositionStrategy();
        outputState.strategyPrediction = CompositionStrategyPredictionState::DISABLED;
        outputState.previousDeviceRequestedChanges = changes;
        outputState.previousDeviceRequestedSuccess = success;
        if (success) {
            applyCompositionStrategy(changes); 
        }
        finishPrepareFrame();
    }

chooseCompositionStrategy 这个很关键，是选择使用gpu还是hwc进行合成.

#### 1.3.chooseCompositionStrategy 选择合成策略

    bool Display::chooseCompositionStrategy(
            std::optional<android::HWComposer::DeviceRequestedChanges>* outChanges) {
        ATRACE_FORMAT("%s for %s", __func__, getNamePlusId().c_str());
        ALOGV(__FUNCTION__);

        //很简单------遍历所有按 z-order 排列的图层，只要有任意一个图层需要 GPU（Client）合成，就返回 true。
        const bool requiresClientComposition = anyLayersRequireClientComposition();

        if (isPowerHintSessionEnabled()) {
            mPowerAdvisor->setRequiresClientComposition(mId, requiresClientComposition);
        }
        const TimePoint hwcValidateStartTime = TimePoint::now();

        // 有没有client的合成会传递到这个关键的函数getDeviceCompositionChanges
        // HWC 拿到这个信息后可以做更优的决策。比如：- 如果 requiresClientComposition == true，说明这一帧无论如何都要启动 GPU 合成流程，
        // 那 HWC 可能会更激进地把一些边缘图层也降级为 Client 合成（反正 GPU已经要工作了，多画几层也不会增加太多开销）
        if (status_t result = hwc.getDeviceCompositionChanges(*halDisplayId, requiresClientComposition,
                                                              getState().earliestPresentTime,
                                                              getState().expectedPresentTime,
                                                              getState().frameInterval, outChanges);
            result != NO_ERROR) {
            ALOGE("chooseCompositionStrategy failed for %s: %d (%s)", getName().c_str(), result,
                  strerror(-result));
            return false;
        }

        return true;
    }

这里面核心的就是getDeviceCompositionChanges， **在这个里面会判断哪些图层是要被标记为GPU合成，哪些是HWC合成。**   
HWComposer.cpp：

    status_t HWComposer::getDeviceCompositionChanges(
            HalDisplayId displayId, bool frameUsesClientComposition,
            std::optional<std::chrono::steady_clock::time_point> earliestPresentTime,
            nsecs_t expectedPresentTime, Fps frameInterval,
            std::optional<android::HWComposer::DeviceRequestedChanges>* outChanges) {
        ATRACE_CALL();

        ...
        } else {
            /*
            调用前:
                writeCompositionState 已经通过 writeStateToHWC 把每个图层的信息（buffer、位置、变换、混合模式等）写入到了write的缓存中
                相当于说："这一帧我想显示这些图层，先都标记为 Device 合成。"
            validate 做了什么                                         
                会跨进程到 ，HWC的服务审查所有图层，评估自身硬件能力（overlay 数量、支持的格式/变换/混合模式等），然后返回：
                - numTypes --- 有多少个图层的合成类型需要被修改
                - numRequests --- 有多少个额外请求（如 CLEAR_CLIENT_TARGET）
            */
            error = hwcDisplay->validate(expectedPresentTime, frameInterval.getPeriodNsecs(), &numTypes,
                                         &numRequests);
        }
        ALOGV("SkipValidate failed, Falling back to SLOW validate/present");
        if (!hasChangesError(error)) {
            RETURN_IF_HWC_ERROR_FOR("validate", error, displayId, BAD_INDEX);
        }

        /*
            hwcDisplay->getChangedCompositionTypes(&changedTypes);  // 哪些图层被改了类型
            hwcDisplay->getRequests(&displayRequests, &layerRequests); // 额外请求
            hwcDisplay->getClientTargetProperty(&clientTargetProperty); // GPU buffer 属性要求
            hwcDisplay->acceptChanges();  // SurfaceFlinger 接受这些修改
        */
        android::HWComposer::DeviceRequestedChanges::ChangedTypes changedTypes;
        changedTypes.reserve(numTypes);
        error = hwcDisplay->getChangedCompositionTypes(&changedTypes);
        RETURN_IF_HWC_ERROR_FOR("getChangedCompositionTypes", error, displayId, BAD_INDEX);

        auto displayRequests = static_cast<hal::DisplayRequest>(0);
        android::HWComposer::DeviceRequestedChanges::LayerRequests layerRequests;
        layerRequests.reserve(numRequests);
        error = hwcDisplay->getRequests(&displayRequests, &layerRequests);
        RETURN_IF_HWC_ERROR_FOR("getRequests", error, displayId, BAD_INDEX);

        DeviceRequestedChanges::ClientTargetProperty clientTargetProperty;
        error = hwcDisplay->getClientTargetProperty(&clientTargetProperty);

        outChanges->emplace(DeviceRequestedChanges{std::move(changedTypes), std::move(displayRequests),
                                                   std::move(layerRequests),
                                                   std::move(clientTargetProperty)});
        error = hwcDisplay->acceptChanges();
        RETURN_IF_HWC_ERROR_FOR("acceptChanges", error, displayId, BAD_INDEX);

        return NO_ERROR;
    }

#### 1.4.validate一次刷新过程

这里面重点的核心就是validate的方法：  
HWC2.cpp

    Error Display::validate(nsecs_t expectedPresentTime, int32_t frameIntervalNs, uint32_t* outNumTypes,
                            uint32_t* outNumRequests) {
        ATRACE_CALL();
        uint32_t numTypes = 0;
        uint32_t numRequests = 0;
        //关键点
        auto intError = mComposer.validateDisplay(mId, expectedPresentTime, frameIntervalNs, &numTypes,
                                                  &numRequests);
        auto error = static_cast<Error>(intError);
        if (error != Error::NONE && !hasChangesError(error)) {
            return error;
        }

        *outNumTypes = numTypes;
        *outNumRequests = numRequests;
        return error;
    }

HidlComposerHal.cpp

    Error HidlComposer::validateDisplay(Display display, nsecs_t /*expectedPresentTime*/,
                                        int32_t /*frameIntervalNs*/, uint32_t* outNumTypes,
                                        uint32_t* outNumRequests) {
        ATRACE_NAME("HwcValidateDisplay");
        mWriter.selectDisplay(display);
        mWriter.validateDisplay();

        Error error = execute();  //这里面会进行核心的跨进程HWC调用。
        if (error != Error::NONE) {
            return error;
        }

        mReader.hasChanges(display, outNumTypes, outNumRequests);

        return Error::NONE;
    }

首先通过trace看看这个调用，**最后通过同步的binder调用到了hwc端进行判断。**

![](images/a03-004.png)

#### 编者原图转写与补译（图 4，AI 辅助）

本图为图形显示合成与呈现流程的时序轨迹，展示 `commit 10442`、`composite 10442` 及 Common Panel 的合成、验证、显示提交和等待过程；红框、黑框及箭头重点标出 `HIDL::IComposerClient::executeCommands_2_2::client` 调用。

## 正文转写与中译

以下按图中由上到下、同层由左到右排列。标签自身截断处以 `[原图裁切]` 标注。

| 可见原文 | 中文对应 |
|---|---|
| `Running` | 运行中 |
| `Runna[原图裁切]` | 可见部分不足以完整翻译 |
| `Running` | 运行中 |
| `Run[原图裁切]` | 可见部分不足以完整翻译 |
| `Running` | 运行中 |
| `commit 10442` | 提交 10442 |
| `composite 10442` | 合成 10442 |
| `chooseRefreshRateFo[原图裁切]` | 选择刷新率…… |
| `present` | 呈现 |
| `5ms 297μs 933ns present` | 呈现：5 毫秒 297 微秒 933 纳秒 |
| `summarize` | 汇总 |
| `ap[原图裁切]` | 可见部分不足以完整翻译 |
| `u[原图裁切]` | 可见部分不足以完整翻译 |
| `prep[原图裁切]` | 准备…… |
| `present for Common Panel (4619827677550801152)` | 为 Common Panel（通用面板，4619827677550801152）呈现 |
| `pa[原图裁切]` | 可见部分不足以完整翻译 |
| `Na[原图裁切]` | 可见部分不足以完整翻译 |
| `c[原图裁切]` | 可见部分不足以完整翻译 |
| `rebu[原图裁切]` | 可见部分不足以完整翻译 |
| `planCompos[原图裁切]` | 规划合成…… |
| `wri[原图裁切]` | 可见部分不足以完整翻译 |
| `prepareFrame` | 准备帧 |
| `fin[原图裁切]` | 可见部分不足以完整翻译 |
| `presentFrameAndReleaseLayers for Common Panel (4619827677550801152)` | 为 Common Panel（通用面板，4619827677550801152）呈现帧并释放图层 |
| `g[原图裁切]` | 可见部分不足以完整翻译 |
| `A[原图裁切]` | 可见部分不足以完整翻译 |
| `plan` | 规划 |
| `wri[原图裁切]` | 可见部分不足以完整翻译 |
| `chooseCompositionStrategy for Common Panel (4619827677550801152)` | 为 Common Panel（通用面板，4619827677550801152）选择合成策略 |
| `presentAndGetReleaseFences` | 呈现并获取释放栅栏 |
| `fla[原图裁切]` | 可见部分不足以完整翻译 |
| `getDeviceCompositionChanges` | 获取设备合成变更 |
| `wait for earliest present time` | 等待最早呈现时间 |
| `NextFrameInterval 90_Hz` | 下一帧间隔：90_Hz（90 赫兹） |
| `validate` | 验证 |
| `HwcValidateDisplay` | HWC 显示验证 |
| `HIDL::IComposerClient::executeCommands_2_2::client` | HIDL 的 `IComposerClient` 接口中 `executeCommands_2_2` 的客户端调用 |
| `binder transaction` | Binder 事务 |

## 图中标注

- 红色矩形圈出从 `prepareFrame` 附近至底部的调用区域。
- 黑色矩形框住 `HIDL::IComposerClient::executeCommands_2_2::client`，红色箭头指向该调用所在区域。
- 装饰水印：微信图标及“公众号 · zhjwang”。


<br />

**但是这里数据结构的关系调用混乱，我们还是来总结下主线，这里牵扯到的一些数据结构之间是怎么流转的。**

#### 1.5.核心数据结构之间的关系


![](images/a03-005.png)

#### 编者原图转写与补译（图 5，AI 辅助）

此图用于说明 SurfaceFlinger 主线程中 HWComposer 对多显示屏的管理关系：各 `hwcDisplay` 保存对应显示屏的图层并共用 Composer 实例，经 Binder 连接厂商实现的 HWC HAL 服务，再对应到物理屏。

## 原图转写与补译

### 1. `surfaceflinger` 主线程

外层框标题：`surfaceflinger主线程`。

#### `HWComposer`（硬件合成器）

内部数据标注：

```text
mDisplayData= (unordered_map<HalDisplayId, DisplayData>)
```

中译：`mDisplayData` 为以 `HalDisplayId` 为键、以 `DisplayData` 为值的无序映射。

该框内有三个显示对象：

| 原图标注 | 对应中文 |
|---|---|
| `[id_0 主屏]`<br>`hwcDisplay` | ID 为 `id_0` 的主屏；HWC 显示对象 |
| `[id_1 副屏]`<br>`hwcDisplay` | ID 为 `id_1` 的副屏；HWC 显示对象 |
| `id_2 虚拟屏`<br>`hwcDisplay` | ID 为 `id_2` 的虚拟屏；HWC 显示对象 |

右侧红字说明：

> 这里的每个hwcDisplay  
> 内部都持有若干 HWC2::Layer，对应该屏需要被渲染的图层

补译：`HWC2::Layer` 指 HWC2 图层。

三个显示对象分别通过标为 `mComposer` 的箭头，指向下方同一个 Composer 框。

右侧黑字说明：

> 所有 hwcDisplay 内部持有mComposer的全局对象，也就是

下方共享实例框内原文：

```text
Hwc2::Composer (AidlComposerHal/HIDLComposerHal
所有 Display 共享这一个 Composer 实例
方法签名都带 displayId 参数来区分屏幕
```

中译：

- `Hwc2::Composer`：Hwc2 合成器；括号内列出 `AidlComposerHal/HIDLComposerHal`。
- 所有显示屏共享这一个合成器实例。
- 方法签名都带有 `displayId`（显示屏 ID）参数，以区分屏幕。

该框右侧红字说明：

> HWC通信的代理

### 2. Binder 与 HWC HAL 服务

共享 Composer 框通过向下箭头连接服务框，箭头标注：

```text
Binder
```

中译：Binder 进程间通信机制。

服务框标题：

> HWC HAL 服务进程（厂商实现）

补译：HWC HAL 为硬件合成器硬件抽象层。

服务名称：

```text
android.hardware.graphics.composer3-service
```

中文释义：Android 图形 Composer 3 服务。

框内显示对象及其向下连接关系：

| 服务框内原文 | 中文译文 | 箭头连接目标 |
|---|---|---|
| `Display 1` | 显示屏 1 | 物理屏1 |
| `Display 2` | 显示屏 2 | 物理屏2 |
| `Display 3` | 显示屏 3 | 物理屏3 |

### 水印

右下角装饰水印：微信图标及“公众号 · zh jwang”（账号字样为 `zhjwang`）。


有几个问题要弄清楚：  
**hwcDisplay 是什么**

    HWComposer 通过 mDisplayData map 管理所有屏幕，每个屏幕一个 HWC2::Display 实例
    数据结构定义：std::unordered_map<HalDisplayId, DisplayData> mDisplayData;
    然后每个每个Display内部持有若干 HWC2::Layer，维护这这个屏幕上的layer。

**核心点是：每次热插拔连接一个物理屏，就以该屏的 displayId 为 key，创建一个新的 HWC2::impl::Display 实例放入 到HWComposer的mDisplayData。**

    物理屏幕：
      HWComposer.cpp:225-239:
      void HWComposer::allocatePhysicalDisplay(hal::HWDisplayId hwcDisplayId,
                                               PhysicalDisplayId displayId) {
          ...
          auto& displayData = mDisplayData[displayId];          // 用 displayId 做 key
          auto newDisplay =
                  std::make_unique<HWC2::impl::Display>(        // new 一个 HWC2::Display
                      *mComposer.get(), mCapabilities,
                      hwcDisplayId, hal::DisplayType::PHYSICAL);
          newDisplay->setConnected(true);
          displayData.hwcDisplay = std::move(newDisplay);        // 存入 map
      }
    ================================================================
    虚拟屏幕：
      HWComposer.cpp:212-222:
      hal::HWDisplayId hwcDisplayId;
      mComposer->createVirtualDisplay(width, height, format, &hwcDisplayId);

      auto display = std::make_unique<HWC2::impl::Display>(
          *mComposer.get(), mCapabilities,
          hwcDisplayId, hal::DisplayType::VIRTUAL);
      display->setConnected(true);
      auto& displayData = mDisplayData[displayId];
      displayData.hwcDisplay = std::move(display);

**HWComposer 和 Hwc2::Composer的关系是什么，这两个看起来比较像.Hwc2::Composer 是对 HWC HAL Binder 接口的 1:1 薄封装（"怎么跟 HAL 通信"），HWComposer 是在其之上的业务管理层（"怎么管理display/layer/fence"），SurfaceFlinger 只跟 HWComposer 打交道。**

    SurfaceFlinger                                                                                                                                        
          │           
          │  调用 HWComposer 的方法                                                                                                                         
          ▼           
      HWComposer
          │
          │  内部通过 mComposer（Hwc2::Composer）发起 Binder 调用
          ▼
      Hwc2::Composer (AidlComposer / HidlComposer)
          │
          │  跨进程 Binder IPC
          ▼
      HWC HAL 进程 (Hardware Composer 实现)
          │
          │  控制硬件
          ▼
      Display Hardware (屏幕)

#### 1.6.validate之后做了什么

validate 通过 numTypes 和 numRequests 告诉 SF 有变更:  
比如 SF 最初把所有图层都标记为 DEVICE（希望硬件合成），validate后 HWC 可能回复：

*
  • Layer A: DEVICE → CLIENT（格式不支持/overlay 不够，交给 GPU）
*
  • Layer B: DEVICE → CURSOR（可以用专用 cursor plane）

接着代码就一直返回到了prepareFrame的applyCompositionStrategy：

    void Output::prepareFrame() {

        // 但不是所有图层都能被硬件处理。比如某些复杂的混合模式、特殊的像素格式，硬件可能不支持。所以每一帧都需要询问 HWC 硬件："这些图层你能处理哪些？"
        bool success = chooseCompositionStrategy(&changes);

        if (success) { // 一般都会进，上面hwc告诉你要change
            applyCompositionStrategy(changes);  //把 HWC 的"判断结果"写回到每个图层身上
        }
        finishPrepareFrame(); 
    }

applyCompositionStrategy

    void Display::applyCompositionStrategy(const std::optional<DeviceRequestedChanges>& changes) {
        ATRACE_CALL(); 
        if (changes) {
            /*
            遍历所有图层，查找 changedTypes 表，修改图层的合成类型                                                                                                             
             比如：Layer 3 从 DEVICE → CLIENT（硬件做不了，降级给 GPU） 
             这是最关键的一步。validate 之前所有图层默认标记为 DEVICE，这一步把 HWC 拒绝的图层改为 CLIENT。
            */
            applyChangedTypesToLayers(changes->changedTypes);
            applyDisplayRequests(changes->displayRequests);
            applyLayerRequestsToLayers(changes->layerRequests);
            applyClientTargetRequests(changes->clientTargetProperty);
        }

1.
   1. applyChangedTypesToLayers : 更改每个图层到底是谁来合成。
2.
   2. applyClientTargetRequests ： **很重要， HWC 告诉 SF，GPU 渲染的 client target buffer 应该用什么像素格式、色彩空间、亮度。因为hwc不能直接合成的流程是让GPU全部合成到了一个ClientTarget的buffer上。**

### 2.开始GPU合成composeSurfaces

首先从trace上看这个的调用是：

![](images/a03-006.png)

#### 编者原图转写与补译（图 6，AI 辅助）

此图为性能追踪时间线局部，用于展示 `compose`、`present`、`prepareFrameAsync` 与 `composeSurfaces` 等任务的时间跨度及嵌套关系；红框标出了其中一段任务区域。

## 正文转写与中译

| 可见原文 | 中文对应 |
|---|---|
| `23360` | 数值标记：23360（图中未显示单位） |
| `Running` | 运行中 |
| `compose 23360` | 合成 23360 |
| `present` | 呈现 |
| `present for Common Panel (4619827677550801152)` | 为 Common Panel（公共面板）呈现（4619827677550801152） |
| `prepareFrameAsync` | 异步准备帧 |
| `composeSurfaces` | 合成各表面 |

## 局部标签与裁切文字

以下文字位于窄条或图像边缘，仅保留可见内容；单字母标签含义未注明。

- 左上边缘：`ng`［原图裁切］。
- 左侧窄条，自上而下可见：`C...`、`S...`、`p`、`r`、`p`、`p`。
- 中左侧两条窄条：`g...`、`g...`。
- 右侧窄条：`fi...`、`q...`。
- 右侧边缘：`present`（呈现）；其下可见 `pr`［原图裁切］、`w`［原图裁切］。
- 右下局部：`Run...`（运行……）；其下右侧可见 `w`［原图裁切］。

装饰水印：微信图标及“公众号 · zhjwang”。


也就是对应到代码上是：

    ftl::Future<std::monostate> Output::present() {
       GpuCompositionResult result;
       const bool predictCompositionStrategy = canPredictCompositionStrategy(refreshArgs);
       if (predictCompositionStrategy) {
           result = prepareFrameAsync();  // 从trace上看很多时候也会走这个分支
       } else {
           prepareFrame();  // 核心是跨进程到hwc，让hwc进行修订
       }

canPredictCompositionStrategy 这个是一个预测，**在实际设备上，大多数帧图层结构稳定、且通常有图层需要 GPU 合成（如状态栏圆角、阴影等），这些条件很容易全部满足。所以大部分帧都走 prepareFrameAsync， 其实就是省去了上面提到的choose合成策略的流程** 。

prepareFrameAsync的主要流程是：

    Output.cpp
    GpuCompositionResult Output::prepareFrameAsync() {
        const bool dequeueSucceeded = dequeueRenderBuffer(&bufferFence, &buffer);  //gpu的合成必须先拿到一个buffer，所以dequebuf
        GpuCompositionResult compositionResult;
        if (dequeueSucceeded) {
            std::optional<base::unique_fd> optFd =
                    composeSurfaces(Region::INVALID_REGION, buffer, bufferFence);  // 走到这里调用composeSurfaces直接合成
            if (optFd) {
                compositionResult.fence = std::move(*optFd);
            }
        }
    }

dequeuebuffer在trace上体现：

![](images/a03-007.png)

#### 编者原图转写与补译（图 7，AI 辅助）

此图为图形渲染相关的时间线局部，展示 `present`、`prepareFrameAsync`、`composeSurfaces` 及若干客户端合成、缓冲区出队任务的嵌套与先后关系；部分任务名称被截断，红框与箭头标出了局部区域。

## 正文转写与中译

| 位置 | 原图可见文字 | 中文译文／释义 |
|---|---|---|
| 顶部红色长条 | `present for Common Panel (4619827677550801152)` | 为 Common Panel（公共面板）呈现（4619827677550801152） |
| 下方绿色长条 | `prepareFrameAsync` | 异步准备帧 |
| 下方棕色长条 | `composeSurfaces` | 合成表面 |
| 左侧绿色短条 | `a`[原图裁切] | 仅显示标识符片段 `a`，无法完整翻译 |
| 左侧青绿色任务条 | `Output::de...` | `Output::de...`（`Output`：输出；后续名称在图中省略） |
| 左侧灰黄色任务条 | `dequeueBu...` | `dequeueBu...`（缓冲区出队相关名称的可见片段） |
| 左侧蓝色任务条 | `dequeue...` | 出队…… |
| 左侧下方灰黄色短条 | `d...` | 名称仅显示 `d...` |
| 中部上层青绿色任务条 | `generateClientCompo...` | 生成客户端合成…… |
| 中部下层青绿色任务条 | `generateClientComp...` | 生成客户端合成…… |
| 中部下方蓝色短条 | `p...` | 名称仅显示 `p...` |
| 中部红色短条 | `C` | 标识符 `C` |
| 右侧蓝紫色任务条 | `drawL...` | 绘制……（名称仅显示 `drawL...`） |
| 右侧粉色任务条 | `RETh...` | 名称仅显示 `RETh...` |

## 图形标注

- 红色矩形框圈出左侧一组任务。
- 红色长箭头由 `prepareFrameAsync` 附近指向 `generateClientCompo...` 左端附近。
- 多个较窄任务色条无可辨识文字；图中未见时间刻度或单位。
- 图像顶部及左侧有被边界裁切的文字／色条：[原图裁切]。
- 右下角装饰水印：微信图标及“公众号 · zhjwang”。


合成的主要逻辑：composeSurfaces

    std::optional<base::unique_fd> Output::composeSurfaces(
            const Region& debugRegion, std::shared_ptr<renderengine::ExternalTexture> tex,
            base::unique_fd& fd) {
        ATRACE_CALL();
        ALOGV(__FUNCTION__);

        std::vector<LayerFE*> clientCompositionLayersFE;  
        // 把需要gpu合成的layer都放在这个vector里, 这个里面会遍历所有layer，看看哪些需要gpu合成，哪些不需要。需要gpu合成的就放在这个vector里。
        std::vector<LayerFE::LayerSettings> clientCompositionLayers =
                generateClientCompositionRequests(supportsProtectedContent,
                                                  clientCompositionDisplay.outputDataspace,
                                                  clientCompositionLayersFE);
        appendRegionFlashRequests(debugRegion, clientCompositionLayers);

        OutputCompositionState& outputCompositionState = editState();
        // Check if the client composition requests were rendered into the provided graphic buffer. If
        // so, we can reuse the buffer and avoid client composition.
        //检查缓存，看看之前有没有完全一样的composition request，如果有的话就直接复用之前的buffer，不需要再走一遍gpu合成了。
        //想象一种场景：假设壁纸已经被gpu画了，然后现在我们滑动桌面，那壁纸是不需要重新gpu渲染的
        if (mClientCompositionRequestCache) { 
            {
                ATRACE_FORMAT("ClientCompositionCacheCheck tex->getBuffer()->getId() %d", tex->getBuffer()->getId());
            }
            if (mClientCompositionRequestCache->exists(tex->getBuffer()->getId(),
                                                       clientCompositionDisplay,
                                                       clientCompositionLayers)) {
                ATRACE_NAME("ClientCompositionCacheHit");
                outputCompositionState.reusedClientComposition = true;
                setExpensiveRenderingExpected(false);
                // b/239944175 pass the fence associated with the buffer.
                return base::unique_fd(std::move(fd));
            }
            ATRACE_NAME("ClientCompositionCacheMiss");
            mClientCompositionRequestCache->add(tex->getBuffer()->getId(), clientCompositionDisplay,
                                                clientCompositionLayers);
        }

    ....

        const nsecs_t renderEngineStart = systemTime();
        // 核心会提交给RenderEngine单独的线程进行渲染
        // .get 是拿到这个skiaRenderEngine线程渲染完成的结果，这个结果是一个fence，表示gpu什么时候完成了渲染。
        auto fenceResult = renderEngine
                                   .drawLayers(clientCompositionDisplay, clientRenderEngineLayers, tex,
                                               std::move(fd))
                                   .get();

    .....
        return base::unique_fd(fence->dup());
    }

核心流程：

1.
   1. 遍历所有的layer把需要gpu合成的layer都放在clientCompositionLayersFE这个vector里
2.
   2. 检查缓存，有的是不是不需要再合成了，见上面的注释。
3.
   3. 提交到RenderEngine进行合成。 **RnderEngine会提交到skiaRenderEngine，提交给GPU之前返回一个生成的fence。 也就是上面的fenceResult。**

#### 2.1. RenderEngineThreaded

上面的会调用到RenderEngineThreaded.cpp的drawLayers

    ftl::Future<FenceResult> RenderEngineThreaded::drawLayers(
            const DisplaySettings& display, const std::vector<LayerSettings>& layers,
            const std::shared_ptr<ExternalTexture>& buffer, base::unique_fd&& bufferFence) {
        ATRACE_CALL();
        ATRACE_NAME("REThreaded::drawLayers in main thread");
        const auto resultPromise = std::make_shared<std::promise<FenceResult>>();
        std::future<FenceResult> resultFuture = resultPromise->get_future();
        int fd = bufferFence.release();
        {
            std::lock_guard lock(mThreadMutex);
            mNeedsPostRenderCleanup = true;
            mFunctionCalls.push(
                    [resultPromise, display, layers, buffer, fd](renderengine::RenderEngine& instance) {
                        ATRACE_NAME("REThreaded::drawLayers");
                        instance.updateProtectedContext(layers, buffer); 
                        
                        //instance是SkiaRenderEngine.cpp
                        instance.drawLayersInternal(std::move(resultPromise), display, layers, buffer,
                                                    base::unique_fd(fd));
                    });
        }
        mCondition.notify_one();  //通知线程有新的任务了
        return resultFuture;
    }

可见最终会调用到SkiaRenderEngine.cpp的drawLayersInternal方法。 这个方法会执行一系列的skia的操作，最终调用flush到gpu去绘制。 **所以其实是sf的主线程唤醒了子线程RenderEngine进行skia的准备，准备完指令后flush到gpu绘制，返回一个fence，这个fence很重要，会被一直传送下去。**   


![](images/a03-008.png)

#### 编者原图转写与补译（图 8，AI 辅助）

本图用于展示 SurfaceFlinger 主线程与 RenderEngine 子线程的渲染时序，通过 trace 区段标示子线程开始执行、`drawLayers` 调用及返回 fence 的位置，并对照合成、呈现等阶段。

## 正文转写与中译

### 线程与轨道
- `RenderEngine 23482`（出现两行）：渲染引擎，线程标识 `23482`。
- `surfaceflinger 23451`（出现两行）：SurfaceFlinger，线程标识 `23451`。
- `main thread`（两处）：主线程。
- `Running`（多处）：运行中。

### 红色标注
- 子线程开始执行
- drawLayers的trace tag  
  中译：`drawLayers` 的跟踪标签。
- 返回fence  
  中译：返回同步栅栏（fence）。

两条红色竖线分别标出子线程开始执行与返回 fence 的时刻；箭头另指向 `drawLayers` 对应的 trace 区段。

### RenderEngine 时间轴
以下保留图中可见标签；带 `...` 的文字为图中自身缩略显示，不补全。

| 可见原文 | 对应中文 |
|---|---|
| `REThreaded::drawLayers` | `REThreaded::drawLayers`：REThreaded 的绘制图层调用 |
| `drawLayersInternal for Common Panel (4619827677550801152)` | 为 Common Panel（公共面板，`4619827677550801152`）执行内部图层绘制 |
| `flush surface` | 刷新表面 |
| `DrawL...` | 绘制图层… |
| `DrawLay...` | 绘制图层… |
| `Dra...` | 绘制… |
| `Dr...` | 绘制… |
| `Draw...` | 绘制… |
| `Ba...` | [不清] |
| `m...` | [不清] |
| `auto s...` | [不清] |
| `auto skgpu:...` | [不清] |
| `auto skgpu::gan...` | [不清] |
| `auto skgpu::gane...` | [不清] |
| `Fl...` | [不清] |
| `F...` | [不清] |
| `flu...` | 刷新… |
| `R` | `R`，含义未展开 |

### SurfaceFlinger 主线程时间轴

| 可见原文 | 对应中文 |
|---|---|
| `commit 23360` | 提交 `23360` |
| `updateLayerSnapshots` | 更新图层快照 |
| `compose 23360` | 合成 `23360` |
| `present` | 呈现 |
| `present for Common Panel (4619827677550801152)` | 为 Common Panel（公共面板，`4619827677550801152`）执行呈现 |
| `prepareFrameAsync` | 异步准备帧 |
| `composeSurfaces` | 合成表面 |
| `Tra...` | [不清] |
| `LayerSn...` | 图层快照… |
| `DisplayCall...` | 显示调用… |
| `Updat...` | 更新… |
| `ch...` | [不清] |
| `s...` | [不清] |
| `p` | `p`，含义未展开 |
| `r` | `r`，含义未展开 |
| `p...` | [不清] |
| `0` | `0` |
| `d` | `d`，含义未展开 |
| `g...` | [不清] |
| `fin...` | [不清] |
| `q...` | [不清] |
| `presentF[原图裁切]` | [原图裁切] |

部分极窄色块无可辨识文字。

### 其他信息轨道
- `Ftrace Events`：Ftrace 跟踪事件。
- `Power`：功耗。
- `Memory`：内存。
- `CPU`：中央处理器。
- `GPU`：图形处理器。
- `Android logs`：Android 日志。

装饰水印：微信图标及公众号署名。


drawLayersInternal的内部在干什么，就不细讲了，可以看到对每个要渲染的layer进行DrawImage.

![](images/a03-009.png)

#### 编者原图转写与补译（图 9，AI 辅助）

此图为图形渲染性能时间线，展示壁纸、桌面及 SurfaceView 等图层的绘制、图像生成，以及合成、提交显示与异步帧准备之间的关系。红色矩形框标出了部分图层绘制区段。

## 正文转写与中译

### 上部：渲染与图层绘制

按时间线自上而下排列：

| 可见原文 | 中文译文 |
|---|---|
| `Running` | 正在运行 |
| `REThread::drawLayers` | `REThread::drawLayers`：绘制图层 |
| `drawLayersInternal for Common Panel (4619827677550801152)` | 为通用面板（4619827677550801152）执行内部图层绘制 |

其下各图层区段按从左至右顺序转写；省略号为图中标签自身的截短显示：

| 图层区段原文 | 中文译文 | 下方可见子区段及译文 |
|---|---|---|
| `DrawLayer: Wallpaper BBQ wrapper#71` | 绘制图层：壁纸 BBQ 包装层 #71 | `DrawImage`：绘制图像；`makeImage`：生成图像 |
| `DrawLayer: com.android.launcher3/com.android.launcher3.uioverrides.QuickstepLaun...` | 绘制图层：`com.android.launcher3/com.android.launcher3.uioverrides.QuickstepLaun...`（标识符截短） | `BackgroundBlur`：背景模糊；`drawBl...`：绘制[后续名称截短]；`DrawImage`：绘制图像；`makeImage`：生成图像 |
| `DrawLayer: Bac...` | 绘制图层：`Bac...`（名称截短） | — |
| `DrawLayer: SurfaceView[com.android.galler...` | 绘制图层：`SurfaceView[com.android.galler...`（标识符截短） | `DrawImage`：绘制图像；`makeImage`：生成图像 |
| `DrawLayer: com.android.gallery3d/com[原图裁切]` | 绘制图层：`com.android.gallery3d/com[原图裁切]` | `DrawImage`：绘制图像；`makeImage`：生成图像 |

### 下部：合成与显示提交

按自上而下顺序：

| 可见原文 | 中文译文 |
|---|---|
| `composite 23360` | 合成 23360 |
| `present` | 提交显示 |
| `present for Common Panel (4619827677550801152)` | 为通用面板（4619827677550801152）提交显示 |
| `prepareFrameAsync` | 异步准备帧 |

装饰水印：微信图标及“公众号 · zhjwang”。


要注意的是最后几行, \*\*提交到gpu之前，也生成了一个fence, 这个fence很重要，会一直传递到hwc中用于判断gpu是不是完成了自己的工作，会signal\*\*

        auto drawFence = sp<Fence>::make(flushAndSubmit(grContext)); //真正的提交到GPU，并创建了一个fence，这个 fd 代表 "GPU 何时画完"

        if (ATRACE_ENABLED()) {
            static gui::FenceMonitor sMonitor("RE Completion");
            sMonitor.queueFence(drawFence);
        }
        resultPromise->set_value(std::move(drawFence));   //set_value 只是通过 promise/future把 fence 传给调用方

返回fence之后，流程就进入到了从composeSurfaces返回到了prepareFrameAsync：

    GpuCompositionResult Output::prepareFrameAsync() {
       ATRACE_CALL();
       ALOGV(__FUNCTION__);
       ....
       if (!predictionSucceeded) {
           ATRACE_NAME("CompositionStrategyPredictionMiss");
           resetCompositionStrategy();
           if (chooseCompositionSuccess) {
               applyCompositionStrategy(changes);
           }
           finishPrepareFrame();
           // Track the dequeued buffer to reuse so we don't need to dequeue another one.
           compositionResult.buffer = buffer;
       } else {
           ATRACE_NAME("CompositionStrategyPredictionHit"); //因为trace上有这个，表示命中
       }
       state.previousDeviceRequestedChanges = std::move(changes);
       state.previousDeviceRequestedSuccess = chooseCompositionSuccess;
       return compositionResult;
    }

接着返回到主present的流程

        if (predictCompositionStrategy) {
            result = prepareFrameAsync();  // 从trace上看很多时候也会走这个分支
        } else {
            prepareFrame();  // 核心是跨进程到hwc，让hwc进行修订
        }

        devOptRepaintFlash(refreshArgs);
        finishFrame(std::move(result));  //下来就是这个是核心

#### 2.2.finishFrame

接下来就进入到核心的finishFrame的流程,trace上看主要的流程。  


![](images/a03-010.png)

#### 编者原图转写与补译（图 10，AI 辅助）

此图为图形显示流水线的时序局部截图，用于标注 `queueBuffer` 进入缓冲，以及获取 buffer、通过 `setClientTarget` 送至 HWC 的相关位置。

## 原图转写与中译

### 时序条目
按图中大致从左到右排列；重复条目保留，截断文字不补齐。

| 可见原文 | 中文译文或释义 |
|---|---|
| [原图裁切] | 顶部时序条目文字被裁切。 |
| `finishFrame` | 完成帧。 |
| `applyGrallocMetadataLocked` | 在持锁状态下应用 Gralloc 元数据。 |
| `HIDL::IMapper::set...` | HIDL 的 `IMapper` 接口设置操作；后文以省略号截断。 |
| `queueBuffer` | 将缓冲区入队。 |
| `queueBuffer` | 将缓冲区入队。 |
| `F` | `F`，图中未展开其含义。 |
| `a...` | 名称被截断，无法完整翻译。 |
| `wait...` | 等待…… |
| `Trace GPU completion fen...` | 跟踪 GPU 完成栅栏……（原文截断）。 |
| `mDisplaySurface->advanceFrame` | 调用 `mDisplaySurface` 的 `advanceFrame`，推进帧。 |
| `acquireBuf...` | 获取缓冲区……（原文截断）。 |
| `setClie...` | 设置客户端……（原文截断）。 |
| `prese` [原图裁切] | 右侧条目被裁切，无法完整翻译。 |

### 红色标注
- `queueBuffer进入缓冲`
  - 释义：`queueBuffer` 进入缓冲。
- `获取buffer`
  - 中译：获取缓冲区。
- `setClientTarget`
  - 中译：设置客户端合成目标。
- `到hwc`
  - 中译：送至 HWC（硬件合成器）。

红色框线及箭头分别标示 `queueBuffer`、`acquireBuf...` 和 `setClie...` 附近的位置。

### 装饰水印
右下有灰色账号样式水印，部分被红色标注覆盖。


上面其实一大堆就是判断出来哪些layer是需要使用GPU绘制的。  
先回到主流程,**上面的分析了prepareFrame，那么接下来就是finishFrame的执行了。**

    void Output::finishFrame(GpuCompositionResult&& result) {
        ATRACE_CALL();
        ALOGV(__FUNCTION__);
        const auto& outputState = getState();
        if (!outputState.isEnabled) {
            return;
        }

        std::optional<base::unique_fd> optReadyFence;
        std::shared_ptr<renderengine::ExternalTexture> buffer;
        base::unique_fd bufferFence;
        if (outputState.strategyPrediction == CompositionStrategyPredictionState::SUCCESS) {
            optReadyFence = std::move(result.fence);
        } else {
            ...
        }
        // 如果走预测的会直接进入到queueBuffer
        mRenderSurface->queueBuffer(std::move(*optReadyFence), getHdrSdrRatio(buffer));

queueBuffer:  
RenderSurface.cpp文件中

    void RenderSurface::queueBuffer(base::unique_fd readyFence, float hdrSdrRatio) {
        auto& state = mDisplay.getState();
        
        //这里对应上面的trace截图
        ATRACE_NAME("mDisplaySurface->advanceFrame");
        status_t result = mDisplaySurface->advanceFrame(hdrSdrRatio);
        if (result != NO_ERROR) {
            ALOGE("[%s] failed pushing new frame to HWC: %d", mDisplay.getName().c_str(), result);
        }
    }

FramebufferSurface.cpp 这个文件, **对应到上面的setClientTraget,提交到了hwc去合成了。**

    status_t FramebufferSurface::advanceFrame(float hdrSdrRatio) {
        ATRACE_CALL();
        Mutex::Autolock lock(mMutex);

        BufferItem item;
        status_t err = acquireBufferLocked(&item, 0); // 前面queue后，现在acquirebuffer
        
        ...
        
        
        sp<GraphicBuffer> hwcBuffer = sp<GraphicBuffer>(nullptr);
        if (mCurrentBuffer->getId() != mHwcBufferIds[mCurrentBufferSlot]) {
            mHwcBufferIds[mCurrentBufferSlot] = mCurrentBuffer->getId();
            hwcBuffer = mCurrentBuffer; // HWC hasn't previously seen this buffer in this slot
        }
        // setClientTarget 调用到hwc
        // 至此把所有的通过gpu合成的buffer都提交给hwc了，hwc就可以把这些buffer合成到一起了
        
        status_t result = mHwc.setClientTarget(mDisplayId, mCurrentBufferSlot, mCurrentFence, hwcBuffer,
                                               mDataspace, hdrSdrRatio);
        if (result != NO_ERROR) {
            ALOGE("error posting framebuffer: %s (%d)", strerror(-result), result);
            return result;
        }

        return NO_ERROR;
    }

#### 2.3.送显present函数的后半段


![](images/a03-011.png)

#### 编者原图转写与补译（图 11，AI 辅助）

此图为图形显示链路的时序轨迹，展示从合成、提交到 HWC 显示及 Binder 事务的调用关系；红框与红字标注强调送显路径。

## 正文转写与中译

图中轨迹条按自上而下顺序排列；省略号为原图可见的截断显示。

| 原文 | 中文译文／释义 |
|---|---|
| `Running` | 运行中（顶部出现两处） |
| `R` | `R`（状态标记） |
| `R...` | `R...`（截断状态标记） |
| `commit ...` | 提交…… |
| `composite 23228` | 合成 23228 |
| `updat...` | 更新……（原文截断） |
| `present` | 送显 |
| `onCo...` | `onCo...`（标识符截断） |
| `L` | `L`（标记） |
| `D...` | `D...`（截断标记） |
| `present for Common Panel (4619827677550801152)` | 为通用面板（4619827677550801152）送显 |
| `U` | `U`（标记） |
| `prepareFrameAsync` | 异步准备帧 |
| `presentFrameAndReleaseLayers for Common Panel (4619827677550801...` | 为通用面板呈现帧并释放图层（4619827677550801……；原文截断） |
| `composeSurfaces` | 合成各表面 |
| `presentAndGetReleaseFences` | 送显并获取释放栅栏 |
| `wait for earliest present time` | 等待最早送显时间 |
| `HwcPresentDisplay` | HWC 显示送显 |
| `HIDL::IComposerClient:...` | HIDL 合成器客户端接口……（原文截断） |
| `binder transaction` | Binder 事务 |

## 图中标注

- 红色矩形框出右侧送显相关轨迹区域。
- 红字：`送显，binder到hwc,通过dpu驱动送显`
- 术语释义：`binder` 为 Binder 进程间通信机制；`hwc` 为硬件合成器；`dpu` 为显示处理单元。
- 右下角灰色装饰水印简记：含 `zhjwang`。


    presentFrame()
        → HWComposer::presentAndGetReleaseFences()
          → hwcDisplay->present()
            → AidlComposer::presentDisplay()
              → execute()  ─── Binder IPC ───►  HWC HAL 服务进程 (厂商实现)
                                                    │
                                                    ▼
                                                DRM/KMS 驱动 (内核)
                                                    │
                                                    ▼  atomic commit
                                                Display Controller / DPU (硬件)
                                                    │
                                                    ▼
                                                物理屏幕 (扫描输出)

      不是"HWC 驱动"，准确地说是 DPU（Display Processing Unit）硬件，HWC HAL 只是它的用户态控制接口。

HWC和DPU的关系是：

     ┌─────────────── SoC ────────────────────┐
      │                                         │
      │   ┌───────┐          ┌───────────────┐  │
      │   │  GPU  │          │     DPU       │  │
      │   │       │          │ (Display      │  │
      │   │ 3D渲染 │          │  Processing   │  │──────► 屏幕
      │   │ 着色器  │          │  Unit)        │  │  MIPI DSI / DP
      │   │ 纹理采样│          │               │  │
      │   └───┬───┘          │ ·overlay 混合  │  │
      │       │              │ ·缩放/旋转     │  │
      │       │              │ ·色彩转换      │  │
      │       ▼              │ ·扫描输出      │  │
      │   ┌────────────────┐ └──────┬────────┘  │
      │   │   显存 (DRAM)   │◄──────┘           │
      │   │                │   DMA 读取 buffer  │
      │   │  buffer0 (App) │                    │
      │   │  buffer1 (App) │                    │
      │   │  client target │                    │
      │   └────────────────┘                    │
      └─────────────────────────────────────────┘

\*\*wait for earliest present time 在哪里,为什么看到的很长。 \*\*

     HWComposer.cpp:595，在 presentAndGetReleaseFences() 里：                                                                                              
                                                                                                                                                            
      if (earliestPresentTime) {                                                                                                                            
          ATRACE_NAME("wait for earliest present time");   // ← 你在 trace 上看到的                                                                         
          std::this_thread::sleep_until(*earliestPresentTime);                                                                                            
      }                                                                                                                                                     
                                                                                                                                                            
      作用： 防止提前送显。SF 算出了这一帧最早应该在什么时间点 present（通常是下一个 VSync 前一点），如果当前时间还没到，就 sleep 等一下。从你的 trace      
      上看这段等待占了不少时间，这是正常的------SF 提前完成了合成工作，在这里等 VSync 时机。         



