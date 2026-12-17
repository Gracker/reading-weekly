# Jibar-OS/JibarOS：Android 16 分支。AI 作为平台原语。十二种能力，一个共享运行时，每个应用，OEM
> 原文链接：https://github.com/Jibar-OS/JibarOS

---

![JibarOS](articles/a63/images/a63-001.png)

![Stars](articles/a63/images/a63-002.svg) ![Android 16](articles/a63/images/a63-003.svg) ![Apache 2.0](articles/a63/images/a63-004.svg) ![pre-1.0](articles/a63/images/a63-005.svg)

 ![v0.6.9 Fire All 演示 — Loom](articles/a63/images/a63-006.gif) [![v0.6.9 Fire All 演示 — Loom](articles/a63/images/a63-006.gif)

](https://www.loom.com/share/a4de8aa1666e4b9a8efa128f98b7f16c)[](https://www.loom.com/share/a4de8aa1666e4b9a8efa128f98b7f16c)

_v0.6.9 在 Cuttlefish 上执行 Fire All — 5 种能力通过 OIR 平台服务并发流式传输。_
[▶ 观看完整约 2 分钟演示](https://www.loom.com/share/a4de8aa1666e4b9a8efa128f98b7f16c)

> **✅ 干净克隆构建已端到端验证（2026-04-26，标签 [`v0.7-rc3`](https://github.com/Jibar-OS/JibarOS/releases/tag/v0.7-rc3)）** — `bootstrap.sh` → `m -j$(nproc)` → `launch_cvd` 启动时带有 6 种 `RUNNABLE` 能力，OirDemo 预安装在 `/system_ext/priv-app/`，且 `USE_TEXT/USE_AUDIO/USE_VISION` 自动授权。`cmd oir detect /product/etc/oir/bus.jpg` 开箱即用返回 COCO 类边界框。

# JibarOS



**一个 Android 16 分支，其中 AI 是平台原语，而非应用特性。**

十二种 AI 能力——文本补全、翻译、嵌入、分类、重排序、转录、合成、VAD（语音活动检测）、图像嵌入、描述、检测、OCR——通过单个 Binder AIDL 暴露给设备上的每个应用。**一个系统服务。一个原生守护进程。四个可插拔后端。池化驻留。按 UID 限速。优先级感知调度。每个能力可 OEM 配置。** 模型在平台层加载一次，并在所有请求的应用间共享。

这是运行时基础设施，而非聊天机器人。最接近的心智模型是 **"设备端推理的内核"**——操作系统拥有硬件（实际上是模型 + KV 缓存），调度访问，强制执行权限，核算内存。应用进行系统调用（实际上是 Binder 调用）并获得答案。

以波多黎各的 _jíbaros_（乡民，以韧性和自给自足著称）命名。模型和运行时驻留在设备上，离线工作，无需云账户。

> ⭐ **[给这个仓库加星](https://github.com/Jibar-OS/JibarOS)**——这是表明设备端 AI 应属于平台层的最廉价信号，也有助于合适的贡献者找到该项目。

* * *

## 为什么存在



如今 Android 上的每个新 AI 特性都意味着应用捆绑自己的模型、自己的运行时、自己的分词器——每个应用轻松超过 300 MB 的重复。当三个应用都提供 LLM 助手时，用户要为此付出三倍代价。当设备只有 8 GB RAM 时，两个常驻 LLM 就已经超出预算。

JibarOS 颠覆了这一点。**一次加载，服务多个。** 应用调用 `OpenIntelligence.text.completeStream("…")`，运行时负责其余部分——哪个模型、哪个上下文池、相对于其他进行中请求的优先级、内存预算、取消。在平台层实现这一点是设备端 AI 在最初几个应用之后还能扩展的唯一方式。

OEM 为每个能力选择实际的支撑模型（轻薄手机用小 VLM，旗舰机用 7B LLM）。针对能力表面的应用无需更改。

* * *

## 为什么不用 AICore？



Google 的 AICore（Pixel 和部分三星设备上的系统 AI 服务）架构正确——AI 作为平台服务——但治理错误。AICore 闭源发布：Google 提供的模型（Gemini Nano），由 Google 签名，应用访问受允许列表限制，单一供应商控制。不在 Google 计划内的 OEM 要么构建自己的并行栈（三星 Gauss 等），要么等待。希望使用设备端 AI 的第三方开发者今天要么选择供应商锁定（AICore API、ML Kit GenAI），要么每个应用捆绑自己的模型 + 运行时（重复 300+ MB），或者两者兼有。

JibarOS 保持平台服务的形态，并用开放性取代了把关：

|  | AICore | JibarOS |
| --- | --- | --- |
| **来源** | 闭源 | Apache 2.0 |
| **模型选择** | Google 策展（Gemini Nano） | 任意 GGUF / ONNX / GGUF mtmd |
| **每 OEM 预装** | 仅 Google 批准 | 任意 OEM，按能力选择任意模型 |
| **应用访问** | 白名单 | `oir.permission.USE_*` |
| **后端** | 单一 Google 运行时 | llama.cpp / whisper.cpp / ONNX Runtime / libmtmd |
| **能力面** | 策展（摘要、图像描述……） | 12 种能力，OEM 可通过 `<capability>` 扩展 |

信念相同（端侧 AI 是平台基础设施），治理方式相反。

## 为何重要

JibarOS 是机制，而非策略——但以下是该机制所赋能的能力。这些都不是承诺的功能；它们只是人们可以在端侧 AI 成为共享平台基础设施（而非 Google 策展的云 API 或每个应用重复的运行时）后构建的产品形态。其中一半正是该架构存在的原因。

-   **无网络连接的坚固设备**——国防、海事、采矿、石油天然气、搜救。回传链路间歇性、易受干扰或完全缺失的平板和手持设备。运行时就是整个 AI 栈；数据不离开设备。
-   **隐私合规工作流**——临床记录助手（从医患对话生成结构化笔记）、治疗与辅导伴侣、多语言护理场景中的临床翻译、法律发现工具。患者/客户话语从不经过网络。
-   **随身摄像头和行车记录仪**——在录像进入证据库之前，在设备上完成录制、转录和脱敏（人脸、车牌）。隐私设计，无云链上保管面。
-   **延迟敏感交互**——AR 翻译叠加、听障用户实时字幕、语音控制车辆、机器人安全停止。任何场景下，200 毫秒的云往返就是“自然”与“断裂”的区别。
-   **机器人**——仓库拣选与放置、最后一公里配送、老年护理服务机器人。多模态感知与推理，执行器是物理的，网络是负担而非资产。
-   **工业现场与野外工具**——气隙制造 HMI、农业无人机与拖拉机、电动汽车充电亭、智能售货机。设备制造商为工作负载选择模型预装——不是 Google、不是三星、也不是我们。
-   **个人数据消费应用**——日记、教育辅助、心理健康伴侣。用户选择这些应用，恰恰是因为内容不离开设备。

如果你在上述任何领域进行原型开发——请在主仓库中提交 issue 或发起讨论。真实用例对运行时的塑造作用远超任何路线图。

## 架构

```
┌────────────────────────────────────────────────────────────────┐
│  Apps (any UID)                                                 │
│  OpenIntelligence.text.completeStream(...) / OpenIntelligence.audio.transcribeStream(...)│
│           │ OpenIntelligence.vision.describe(...) / OpenIntelligence.vision.detect(...)  │
│           ▼                                                     │
├────────────────────────────────────────────────────────────────┤
│  OIRService (system_server)                                     │
│  ├─ enforces oir.permission.USE_TEXT / USE_AUDIO / USE_VISION   │
│  ├─ per-UID rate limiting (token bucket)                        │
│  ├─ capability registry (capabilities.xml + OEM fragments)      │
│  └─ dispatches to oird over IOirWorker AIDL                     │
├────────────────────────────────────────────────────────────────┤
│  oird (native daemon, /system_ext/bin/oird, u:r:oird:s0)        │
│  ├─ shared model residency — one load per capability            │
│  ├─ ContextPool / WhisperPool (priority-aware wait queues)      │
│  ├─ KV-cache memory accounting + LRU eviction                   │
│  └─ cross-backend scheduler with per-capability priority        │
├────────────────────────────────────────────────────────────────┤
│  Backends                                                        │
│  llama.cpp  │  whisper.cpp  │  ONNX Runtime  │  libmtmd         │
│  (GGUFs)    │  (.bin)       │  (.onnx)       │  (VLMs)         │
└────────────────────────────────────────────────────────────────┘
```

三个核心思想：

1.  **能力，而非张量。** 应用请求 `text.complete` 或 `vision.describe`。它们从不接触张量、运行时或分词器。平台拥有推理图。
2.  **每个能力加载一个模型，所有调用者共享。** 如果三个应用都需要 `text.complete`，GGUF 只加载一次。KV 缓存有预算。上下文被池化。并发推理在池槽级别交错。
3.  **机制，而非策略。** 运行时负责推理、驻留和调度。智能体编排、内存层级、工具分发、对话状态——这些不在 OIR 中。它们位于上层。

* * *

## 能力

| 能力 | 形态 | 参考后端 | 权限 |
| --- | --- | --- | --- |
| `text.complete` | TokenStream | Qwen 2.5 0.5B Q4\_K\_M (llama.cpp) | `USE_TEXT` |
| `text.translate` | TokenStream | 与 `text.complete` 共享 | `USE_TEXT` |
| `text.embed` | Vector | all-MiniLM-L6-v2 Q8\_0 (llama.cpp) | `USE_TEXT` |
| `text.classify` | Vector | OEM 提供的 ONNX 分类器 | `USE_TEXT` |
| `text.rerank` | Vector | OEM 提供（ms-marco-MiniLM 风格） | `USE_TEXT` |
| `audio.transcribe` | TokenStream | whisper-tiny.en Q5 (whisper.cpp) | `USE_AUDIO` |
| `audio.synthesize` | AudioStream | OEM 提供的 Piper 语音 + G2P 辅助 (ONNX Runtime) | `USE_AUDIO` |
| `audio.vad` | RealtimeBoolean | Silero VAD (ONNX Runtime) | `USE_AUDIO` |
| `vision.embed` | Vector | SigLIP-base-patch16-224 (ONNX Runtime) | `USE_VISION` |
| `vision.describe` | TokenStream | OEM 通过 libmtmd 提供的 VLM（LLaVA / SmolVLM / …） | `USE_VISION` |
| `vision.detect` | BoundingBoxes | RT-DETR-R50vd-COCO (ONNX Runtime) | `USE_VISION` |
| `vision.ocr` | BoundingBoxes | OEM 提供的检测+识别对 (ONNX Runtime) | `USE_VISION` |

完整详情：[`docs/CAPABILITIES.md`](https://github.com/Jibar-OS/JibarOS/blob/main/docs/CAPABILITIES.md)。

* * *

## OEM 就绪：按能力选择模型

JibarOS 声明能力契约；OEM 选择支撑模型。两种机制：

**平台内置模型** — 参考 Cuttlefish 构建版本通过 [`oir-vendor-models`](https://github.com/Jibar-OS/oir-vendor-models) 提供了 4 个宽松许可证模型（Qwen 2.5 0.5B + MiniLM + whisper-tiny-en + SigLIP-base 视觉塔，Apache 2.0 + MIT），以及一个用于演示的 CC0 语音样本 WAV 文件。`PRODUCT_PACKAGES += oir_default_model oir_minilm_model oir_whisper_tiny_en_model oir_siglip_model oir_voice_sample_wav` 会在构建时将它们安装到 `/product/etc/oir/` 目录下。这些模型共同覆盖了在干净启动时可运行的 12 项能力中的 5 项（text.complete、text.translate 共享 Qwen 模型、text.embed、audio.transcribe、vision.embed）。vision.detect 需要一个 OEM 提供的检测器（推荐使用 Apache 2.0 许可证的 RT-DETR 作为宽松选项）。

**每个 OEM 的覆盖配置** — 在你的镜像中放入 `/vendor/etc/oir/oir_config.xml`：

```xml
<oir_config>
  <capability_tuning>
    <capability name="vision.describe">
      <default_model>/product/etc/oir/mmproj.gguf|/product/etc/oir/llm.gguf</default_model>
    </capability>
  </capability_tuning>
</oir_config>
```

在性能较弱的设备上将 LLaVA-1.5-7B 替换为 SmolVLM-500M。无需框架改动，无需应用改动。完整指南：[`docs/MODELS.md`](https://github.com/Jibar-OS/JibarOS/blob/main/docs/MODELS.md)。

* * *

## 运行时与内存管理



**共享驻留。** 每个调用 `OpenIntelligence.text.completeStream` 的应用都会命中同一个已加载的模型。该模型拥有一个包含 N 个槽位的**上下文池**（`text.complete` 默认为 4 个槽位）；每个槽位是一个独立的 `llama_context`，拥有自己的 KV 缓存。并发提交在槽位级别进行交错处理。

**预算核算。** 每个已加载的模型都会在其驻留内存占用中报告权重和池 KV 缓存。当新的加载操作会超出配置的内存预算时，会执行 LRU（最近最少使用）驱逐策略——跳过正在运行或处于 `warm()` TTL 窗口内的模型。

**优先级感知队列。** `audio.*` 能力默认使用 `AUDIO_REALTIME` 优先级；其他所有能力使用 `NORMAL` 优先级。在共享池内，排队的音频提交会优先于排队的文本提交。优先级是队列顺序，而非抢占——一个正在运行的长完成操作会运行至结束。

**并发验证。** v0.6.9 Fire All 版本在 Cuttlefish 上已验证：跨 3 个后端（通过 llama 的 text.complete + text.translate + text.embed；通过 whisper 的 audio.transcribe；通过 ONNX Runtime 的 vision.detect）的 5 个并发提交，4 个不同的已加载模型（Qwen 由 complete 和 translate 共享）。所有操作均无挂起地完成。请参见上面的 Loom 视频。

* * *

## 调优旋钮



OEM 通过 `/vendor/etc/oir/oir_config.xml` 调整每个能力的行为。全局旋钮：内存预算、warm TTL、推理超时、速率限制。每个能力：上下文窗口、最大 token 数、每个模型的上下文数、获取超时、优先级、温度、top-p、预处理尺寸、检测阈值。

完整参考：[`docs/KNOBS.md`](https://github.com/Jibar-OS/JibarOS/blob/main/docs/KNOBS.md)。

* * *

## SDK



应用通过 [`oir-sdk`](https://github.com/Jibar-OS/oir-sdk) Kotlin 库使用 OIR。结构化并发、类型化错误、Java 互操作。

```kotlin
import com.oir.OpenIntelligence

OpenIntelligence.text.completeStream("Summarize this in one sentence: …")
    .collect { chunk -> print(chunk.text) }

val vector: FloatArray = OpenIntelligence.text.embed("vector me")

OpenIntelligence.audio.transcribeStream("/sdcard/voice.wav")
    .collect { chunk -> println(chunk.text) }

val boxes = OpenIntelligence.vision.detect("/sdcard/photo.jpg")
```

完整指南：[`docs/SDK.md`](https://github.com/Jibar-OS/JibarOS/blob/main/docs/SDK.md)。

* * *

## AAOSP → JibarOS



直接构建于 [**AAOSP**](https://github.com/rufolangus/AAOSP) 之上——这是更早的 Android 15 分支，首次将 LLM 作为平台服务（`LlmManagerService`）放入 `system_server`，并在清单层引入了 MCP 工具调用。

AAOSP 证明了核心观点：**设备端 AI 应属于平台层级，而非每个应用捆绑。** 任何声明了 `<mcp-server>` 的应用都可以被平台 LLM 访问。人工参与（HITL）同意 + 审计是平台的不变特性。

JibarOS 将该模式扩展到 Android 16 上**更广泛的运行时表面**。AAOSP 的 `LlmManagerService` 专为使用一个 llama.cpp LLM 进行 MCP 工具调用而构建，而 OIR 是通用推理层：涵盖文本/音频/视觉的 12 项能力、四个可插拔后端（llama.cpp / whisper.cpp / ONNX Runtime / libmtmd）、池化驻留、KV 预算、跨后端优先级调度器。AAOSP 风格的 MCP 代理，或任何其他代理框架，都可以构建在 OIR 之上，并将其用作推理基础——这就是“机制，而非策略”在实践中的含义。

两者互补，而非竞争。

* * *

## 快速开始



```shell
mkdir jibar-os && cd jibar-os
repo init -u https://github.com/Jibar-OS/JibarOS -b main
repo sync -c -j8
./.repo/manifests/tools/jibar-os-bake.sh
cd vendor/oir-models && ./tools/fetch-models.sh       # pull reference models
cd ../..
source build/envsetup.sh
lunch aosp_cf_x86_64_phone-trunk_staging-userdebug
m
launch_cvd --start_webrtc
```

完整指南：[`docs/BUILD.md`](https://github.com/Jibar-OS/JibarOS/blob/main/docs/BUILD.md)。

* * *

## 本组织中的仓库



完整列表请参见 [`docs/OVERVIEW.md#repos`](https://github.com/Jibar-OS/JibarOS/blob/main/docs/OVERVIEW.md#repos)。核心仓库：

-   [`jibar-os`](https://github.com/Jibar-OS/JibarOS) — 本仓库（清单 + 文档）
-   [`oird`](https://github.com/Jibar-OS/oird) — 原生推理守护进程
-   [`oir-framework-addons`](https://github.com/Jibar-OS/oir-framework-addons) — OIRService + AIDL
-   [`oir-patches`](https://github.com/Jibar-OS/oir-patches) — 对上游 AOSP 的 5 个小补丁
-   [`oir-sdk`](https://github.com/Jibar-OS/oir-sdk) — 面向应用的 Kotlin SDK
-   [`oir-demo`](https://github.com/Jibar-OS/oir-demo) — OirDemo 任务控制
-   [`oir-vendor-models`](https://github.com/Jibar-OS/oir-vendor-models) — 参考模型包 + 获取脚本
-   [`device_google_cuttlefish`](https://github.com/Jibar-OS/device_google_cuttlefish) — 参考设备树

外部后端分支：[`platform_external_llamacpp`](https://github.com/Jibar-OS/platform_external_llamacpp)、[`platform_external_whispercpp`](https://github.com/Jibar-OS/platform_external_whispercpp)、[`platform_external_onnxruntime`](https://github.com/Jibar-OS/platform_external_onnxruntime)。

* * *

## 状态



版本低于 1.0。已在 Android 16 Cuttlefish（启用 SELinux Enforcing）上验证通过。尚无真实设备移植。**正在寻找设备贡献者**——参见 [`CONTRIBUTING.md`](https://github.com/Jibar-OS/JibarOS/blob/main/CONTRIBUTING.md)。公开路线图：[`docs/ROADMAP.md`](https://github.com/Jibar-OS/JibarOS/blob/main/docs/ROADMAP.md)。

## 参与进来



JibarOS 版本低于 1.0，规模较小。我们最需要两样东西：

**一台可供移植的真实设备。** v0.6.9 已在 Cuttlefish（AOSP 模拟器）上验证通过。下一个里程碑是真实设备移植——Pixel 8 / 8a / 9 是最容易处理的目标，因为它们的设备树文档完善，且 AOSP 中 `cuttlefish → pixel` 的差异较小。如果你抽屉里有一台闲置的 Pixel（或者想凑钱买一台），请发起讨论——这是目前 v0.8 路线图上最大的加速器。

**代码和文档贡献。** 能力后端、设备树移植、测试框架、OEM 集成手册。参见 [`CONTRIBUTING.md`](https://github.com/Jibar-OS/JibarOS/blob/main/CONTRIBUTING.md)。最低门槛的首次提交：[`oir-demo`](https://github.com/Jibar-OS/oir-demo)（Kotlin 演示应用）、[`docs/`](https://github.com/Jibar-OS/JibarOS/blob/main/docs)（澄清任何让你困惑的内容）、[`oir-vendor-models`](https://github.com/Jibar-OS/oir-vendor-models)（整理宽松许可的模型配方）。

**资金支持：** GitHub Sponsors 按钮即将上线（等待 GitHub 组织申请批准）。上线后，赞助等级将对应具体事项——一台 Pixel 开发设备、一个月的构建主机虚拟机、一次后端集成冲刺。在此之前，最有用的贡献是给仓库加星标，并发布关于你使用场景的讨论帖。

**开放讨论**——发表评论、对设计提出异议，或者点个 👍：

-   🎉 [v0.7-rc3 公告](https://github.com/Jibar-OS/JibarOS/discussions/1)——首个端到端干净克隆构建已上线。
-   🧪 [RFC：“编排智能”基准测试](https://github.com/Jibar-OS/JibarOS/discussions/2)——针对设备端 _并发_ AI 的基准测试究竟应该衡量什么？
-   📦 [RFC：应用是否应该能够自带模型？](https://github.com/Jibar-OS/JibarOS/discussions/3)——共享运行时 vs 每个应用专用。

## 我们希望存在的基准测试



手机通过时钟速度、GPU 三角形数、光子计数和电池续航时间来衡量。但这些都无法回答设备端 AI 现在迫使我们提出的问题：

> **一台设备能同时实时编排多少智能？**

我们希望看到标准化的数字：

-   **常驻能力数量**——在不发生热崩溃或频繁驱逐的情况下，可以同时加载多少个模型？
-   **看-想-说延迟**——手机拍照、识别内容、组织句子、语音输出。端到端时间，以秒为单位。（旗舰机大概 ~2 秒里程碑。200 美元设备的下限是多少？）
-   **并发代理容量**——在用户察觉之前，设备能同时维持多少个独立的设备端代理循环？
-   **智能带宽**——设备为每个应用、每个能力提供的每秒总推理次数。

目前没有“编排智能的 Geekbench”——而计划将 AI 作为系统级功能的 OEM 厂商也没有可参考的规范。JibarOS 让这个问题变得可问：通过将推理暴露为共享、调度、有预算的平台服务，运行时为你提供了可衡量的具体指标。

我们还没有这些基准测试。我们希望“编排智能”能成为 OEM 厂商继相机和电池之后竞争的下一维度。如果你正在构建捕捉多能力并发推理的基准测试——或者你是 OEM 厂商，有目标设备类别和希望标准化的限制列表——请提交 issue。

## 许可证



Apache 2.0。每个仓库中参见 [`LICENSE`](https://github.com/Jibar-OS/JibarOS/blob/main/LICENSE)。
