<div align="center">
<p align="center">
  <img src="images/a71-011.png"/>
</p>
</div>

<div align="center">
<h2 style="font-size: 28px;">
	<img src="images/a71-013.png" width="30px" style="vertical-align: middle; margin-right: 10px;">
  Mobile-Agent，阿里巴巴集团通义实验室推出的强大 GUI 智能体家族
</h2>

<div align="center">
<p align="center">
  <img src="images/a71-010.png"/>
</p>
</div>

**本书编者 · 系列演进图转写与补译（AI 辅助）**

1. Mobile-Agent-v1 用单个智能体进行多模态手机操作。
2. Mobile-Agent-v2 用多个智能体进行多模态手机操作。
3. Mobile-Agent-E 用多个智能体在操作手机的过程中自我改进。
4. PC-Agent 用多个智能体进行多模态电脑操作。
5. GUI-Owl 和 Mobile-Agent-v3 支持多模态、跨平台的图形界面操作。
6. GUI-Owl-1.5 和 Mobile-Agent-v3.5 借助工具、知识与记忆，增强了智能体在电脑、浏览器、移动设备等平台上操作图形界面的能力。


<p align="center">
<a href="https://trendshift.io/repositories/7423" target="_blank"><img src="images/a71-004.svg" alt="MobileAgent | Trendshift" style="width: 250px; height: 55px;" width="250" height="55"/></a>
</p>

👏 欢迎通过我们的 **[<img src="images/a71-013.png" width="14px" style="display:inline;"> ModelScope 在线演示](http://modelscope.cn/studios/MobileAgentTest/computer_use)** 或 **[<img src="images/a71-001.png" width="14px" style="display:inline;"> 百炼在线演示](https://bailian.console.aliyun.com/next?tab=demohouse#/experience/adk-computer-use/pc)** 试用 Mobile-Agent-v3.5！

❗️为了方便大家快速体验，我们在 <img src="images/a71-001.png" width="14px" style="display:inline;">百炼限时免费提供 Mobile-Agent-v3 API。请查看[文档](https://help.aliyun.com/zh/model-studio/ui-agent-api)。

<p align="center">
	🤗 <a href="https://huggingface.co/collections/mPLUG/gui-owl-15" target="_blank">GUI-Owl-1.5 模型合集</a> |
	<img src="images/a71-013.png" width="14px" style="display:inline;"> <a href="https://modelscope.cn/collections/iic/GUI-Owl-15" target="_blank">GUI-Owl-1.5 模型合集</a> 
</p>
<p align="center">
	🤗 <a href="https://huggingface.co/mPLUG/GUI-Owl-32B" target="_blank">GUI-Owl-32B</a> | 
	<img src="images/a71-013.png" width="14px" style="display:inline;"> <a href="https://modelscope.cn/models/iic/GUI-Owl-32B" target="_blank">GUI-Owl-32B</a> ｜
	🤗 <a href="https://huggingface.co/mPLUG/GUI-Owl-7B" target="_blank">GUI-Owl-7B</a> |
	<img src="images/a71-013.png" width="14px" style="display:inline;"> <a href="https://modelscope.cn/models/iic/GUI-Owl-7B" target="_blank">GUI-Owl-7B</a>
</p>

</div>
<div align="center">
  <a href="https://github.com/X-PLUG/MobileAgent/blob/e7ab57d8966eb352a51029c056c60a9b7c7c55d5/README.md">English</a> | <a href="https://github.com/X-PLUG/MobileAgent/blob/e7ab57d8966eb352a51029c056c60a9b7c7c55d5/README_zh.md">简体中文</a>
<hr>
</div>

## 📢 动态

- `[2026.2.14]`🔥🔥 **GUI-Owl 1.5** 发布了！这是一组全新的原生多平台 GUI 智能体基础模型，规模有 2B、4B、8B、32B、235B，提供指令版和思考版。新一代模型基于 Qwen3-VL，支持**桌面、移动端和浏览器**自动化，在 **20 多个 GUI 基准上达到当时的领先水平**。它们在端到端任务、界面元素定位、工具与 MCP 调用、长程记忆上都表现出色。[HuggingFace](https://huggingface.co/collections/mPLUG/gui-owl-15) 已提供模型权重。[技术报告](https://arxiv.org/abs/2602.16855)也已发布。详情见 [GUI-Owl 1.5 README](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3.5)。
- `[2025.11.25]`🔥 GUI-Owl 系列模型现已支持在线推理，感谢[**阿里云百炼**](https://bailian.console.aliyun.com/?spm=5176.21213303.J_qCOwPWspKEuWcmp8qiZNQ.131.39712f3dOmFAxI&scm=20140722.S_card%40%40%E4%BA%A7%E5%93%81%40%402983180.S_card0.ID_card%40%40%E4%BA%A7%E5%93%81%40%402983180-RL_%E7%99%BE%E7%82%BC-LOC_search%7EUND%7Ecard%7EUND%7Eitem-OR_ser-V_3-P0_0&tab=model#/model-market/detail/gui-plus)提供的算力支持。详情请见[链接](https://modelscope.cn/models/iic/GUI-Owl-7B)。
- `[2025.10.30]` 我们发布了 **OSWorld-MCP**，用来评估在真实场景中调用模型上下文协议（MCP）工具的能力。参见[项目链接](https://github.com/X-PLUG/OSWorld-MCP)。
- `[2025.9.24]` 我们在 ModelScope 上发布了基于无影云电脑和云手机的演示。无需本地部署模型或准备设备，只需输入指令即可体验 Mobile-Agent-v3！[<img src="images/a71-013.png" width="14px" style="display:inline;"> ModelScope 演示链接](https://modelscope.cn/studios/wangjunyang/Mobile-Agent-v3) 和 [<img src="images/a71-001.png" width="14px" style="display:inline;"> 百炼演示链接](https://bailian.console.aliyun.com/next?tab=demohouse#/experience/adk-computer-use/pc)。限时免费的 Mobile-Agent-v3 API 请查看[文档](https://help.aliyun.com/zh/model-studio/ui-agent-api)。基于 Qwen-3-VL 的新版本即将到来。
- `[2025.9.19]` GUI-Critic-R1 已被 **第三十九届神经信息处理系统年会 (NeurIPS 2025)** 接收。
- `[2025.9.16]` 我们发布了最新成果 **UI-S1，借助半在线强化学习推进 GUI 自动化**。[论文](https://www.arxiv.org/abs/2509.11543)、[代码](https://github.com/X-PLUG/MobileAgent/tree/main/UI-S1)、[数据集](https://huggingface.co/datasets/mPLUG/UI_S1_dataset)和[模型](https://huggingface.co/mPLUG/UI-S1-7B)均已开源。
- `[2025.9.16]` 我们在 OSWorld、AndroidWorld 和真实手机使用场景中开源了 GUI-Owl 和 Mobile-Agent-v3 的代码。请参阅 [OSWorld 代码](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3#evaluation-on-osworld)。GUI-Owl 的 OSWorld 强化学习微调[检查点](https://huggingface.co/mPLUG/GUI-Owl-7B-Desktop-RL) 也已发布。请参阅 [AndroidWorld 代码](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3#evaluation-on-androidworld) 和 [真实场景代码](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3#deploy-mobile-agent-v3-on-your-mobile-device)。
- `[2025.8.20]` 全新的 **GUI-Owl** 和 **Mobile-Agent-v3** 发布了！[技术报告](https://arxiv.org/abs/2508.15144)已上线。模型检查点将发布在 [GUI-Owl-7B](https://huggingface.co/mPLUG/GUI-Owl-7B) 和 [GUI-Owl-32B](https://huggingface.co/mPLUG/GUI-Owl-32B)。
  - GUI-Owl 是一个跨平台的多模态 GUI 视觉语言模型（VLM），能够感知图形界面、定位界面元素并完成端到端操作。
  - Mobile-Agent-v3 是基于 GUI-Owl 的跨平台多智能体框架，提供规划、进度管理、反思和记忆等能力。
- `[2025.8.14]` Mobile-Agent-v3 在***第二十四届全国计算语言学大会*** (CCL 2025) 上荣获 **最佳演示奖**。
- `[2025.3.17]` PC-Agent 已被 **ICLR 2025 研讨会** 接收。
- `[2024.9.26]` Mobile-Agent-v2 已被 **第三十八届神经信息处理系统年会 (NeurIPS 2024)** 接收。
- `[2024.7.29]` Mobile-Agent 在***第二十三届全国计算语言学大会*** (CCL 2024) 上荣获 **最佳演示奖**。
- `[2024.3.10]` Mobile-Agent 已被 **ICLR 2024 研讨会** 录用。

## 📊 结果

<div align="center">
<p align="center">
  <img src="images/a71-012.png"/>
</p>
</div>

**本书编者 · 原图转写与补译（AI 辅助）**

按从左到右、从上到下的顺序列出各图。每项保留六根柱子的顺序和柱顶数值。纵轴从 0 起，每格 20，图中没有标单位。ScreenSpot-Pro 前两个模型标有「使用裁剪」。

- **OSWorld-Verified**　Claude-4-5-sonnet 62.9，GUI-Owl-1.5-32B 56.5，UI-TARS-2 53.1，GUI-Owl-1.5-8B 50.1，OpenCUA-72B 45.0，Claude-4-sonnet 43.9

- **WindowsAgentArena**　GUI-Owl-1.5-32B 44.8，Qwen3-VL-32B-Think 42.9，UI-TARS-1.5 42.1，SeedVL-1.5 39.6，GUI-Owl-1.5-8B 35.1，Qwen3-VL-32B-Instruct 30.9

- **AndroidWorld**　UI-Tars-2 73.3，GUI-Owl-1.5-32B 71.6，Gemini-2.5-Pro 69.7，GELab-Zero-8B 67.7，UI-Tars-1.5 64.2，Qwen3-VL-32B-Think 63.7

- **VisualWebArena**　Gemini-2.5-Flash 54.4，GPT-5 52.9，GUI-Owl-1.5-32B 46.6，GPT-4o 26.4，Llama-3-70B-Instruct 16.7，ViGoRL-8B 11.2

- **OSWorld-MCP**　GUI-Owl-1.5-32B 47.6，Claude-4-sonnet 43.3，GUI-Owl-1.5-8B 41.8，Qwen3VL-235B-A22B-Think 39.1，SeedVL-1.5 38.4，Gemini-2.5-Pro 27.2

- **MobileWorld**　GUI-Owl-1.5-32B 46.8，GUI-Owl-1.5-8B 41.8，MAI-UI-235B-A22B 41.7，UI-Tars-1.5 20.9，Qwen3VL-32B-Instruct 9.0，Qwen3VL-8B-Instruct 5.5

- **OSWorld-G**　GUI-Owl-1.5-32B 66.8，GUI-Owl-1.5-8B 65.8，Qwen3-VL-32B-Instruct 65.1，Seed1.5-VL 62.9，GUI-Owl-32B 58.0，UI-TARS-72B 57.1

- **ScreenSpot-Pro**　GUI-Owl-1.5-32B（使用裁剪） 80.3，GUI-Owl-1.5-8B（使用裁剪） 77.8，Gemini-3-Pro 72.7，GTA1-New-32B 63.6，Qwen3-VL-235B-A22B-Instruct 62.0，EvoCUA-32B 49.7

- **GUI Knowledge Bench**　GUI-Owl-1.5-32B 75.5，o3 73.3，GUI-Owl-1.5-8B 72.9，GPT-5-Chat 71.0，Qwen3-VL-8B-Instruct 67.8，Claude-Sonnet-4 62.2


## 👀 特点

<div align="center">
<p align="center">
  <img src="images/a71-009.png"/>
</p>
</div>

**本书编者 · 框架图转写与补译（AI 辅助）**

**多平台环境支持**。电脑、手机和浏览器的云端沙箱分别向 Mobile-Agent-v3.5 发送观察结果。智能体通过 PyAutoGUI 操作电脑，通过 ADB 操作手机，通过 playwright 操作浏览器。虚线连接阿里云和沙箱。图中还列出「更多设备」和「更多操作与工具」。

电脑和手机示例的聊天界面里，助手先提示「环境正在激活，请稍候（可能需要 1–2 分钟）……」，再提示「环境已激活！」。电脑示例显示「剩余时间 58:58」。输入框提示「输入要执行的任务……」，旁边是「发送」和「清空」。浏览器示例依次显示启动异步激活、轮询状态和环境初始化完成。

**Mobile-Agent-v3.5 的主要能力**

- **跨平台协作**。统一控制电脑、浏览器和移动设备，跨设备操作完整尺寸的真实应用，优化延迟以便实时交互。
- **智能体的进阶能力**。管理长期和短期记忆，集成工具使用者（原图写作 Tool User Integration）并调用 API，协调多个智能体、分解任务。
- **多平台强化学习**。通过统一的强化学习框架训练跨平台策略，将轨迹采样和模型更新解耦。

**训练流程小图**。原图中三栏标题的上沿都有裁切。以下按内容分栏。

1. 更新 GUI-Owl-1.5。图中上方还列有数据中心。移动端、电脑和网页沙箱的采样结果进入扩展缓冲区（采样数 n × 扩展倍数 N），再随机选出 n 个。正负样本混合的组打勾。个别组的样本全落在一类时，从缓冲区替换其中一个。图中列出的分组目标是增加多样性、减少丢弃、保留分布。
2. 作者的方案直接传递采样产生的 token，使两端对齐（✓）。常规设置先把采样的 token 解码成文本，再由训练端重新编码为 token，图中标作「不对齐」（✗）。下方为训练数据和训练箭头。对比用的小柱子没有标数值。
3. 依次在移动端、电脑端和网页端训练，最终学会三个平台上的操作，再循环增强。

图底的项目方声明为「在 20 多个 GUI 基准上达到领先水平的 GUI 智能体模型！」


## 📝 系列工作

- [**Mobile-Agent-v3.5**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3.5) (预印本) 多平台基础 GUI 智能体。 [**[论文]**](https://arxiv.org/abs/2602.16855) [**[代码]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3.5)
- [**Mobile-Agent-v3**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3) (预印本) 多模态、多平台 GUI 智能体。 [**[论文]**](https://arxiv.org/abs/2508.15144) [**[代码]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3)
- [**UI-S1**](https://github.com/X-PLUG/MobileAgent/tree/main/UI-S1) (预印本) 用半在线强化学习推进 GUI 自动化。 [**[论文]**](https://arxiv.org/abs/2509.11543) [**[代码]**](https://github.com/X-PLUG/MobileAgent/tree/main/UI-S1) [**[数据集]**](https://huggingface.co/datasets/mPLUG/UI_S1_dataset)
- [**GUI-Critic-R1**](https://github.com/X-PLUG/MobileAgent/tree/main/GUI-Critic-R1) (NeurIPS 2025) 在 GUI 操作前诊断错误的评判模型。 [**[论文]**](https://arxiv.org/abs/2506.04614) [**[代码]**](https://github.com/X-PLUG/MobileAgent/tree/main/GUI-Critic-R1)
- [**PC-Agent**](https://github.com/X-PLUG/MobileAgent/tree/main/PC-Agent) (ICLR 2025 研讨会) 用多个智能体进行多模态电脑操作。 [**[论文]**](https://arxiv.org/abs/2502.14282) [**[代码]**](https://github.com/X-PLUG/MobileAgent/tree/main/PC-Agent)
- [**Mobile-Agent-E**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-E) (预印本) 用多个智能体实现能自我改进的手机操作。 [**[论文]**](https://arxiv.org/abs/2501.11733) [**[代码]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-E)
- [**Mobile-Agent-v2**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v2) (NeurIPS 2024) 用多个智能体进行多模态手机操作。 [**[论文]**](https://arxiv.org/abs/2406.01014) [**[代码]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v2)
- [**Mobile-Agent-v1**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v1) (ICLR 2024 研讨会) 用单个智能体进行多模态手机操作。 [**[论文]**](https://arxiv.org/abs/2401.16158) [**[代码]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v1)

## 📺 演示

<div align="left">
    <h3>了解 Mobile-Agent-v3.5</h3>
    <video src= "images/a71-006.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

这段总览依次展示四类任务：搜索苹果、英伟达股价后填入 WPS 表格；写阿里巴巴简介并从 Edge 搜索标志插入文档；在携程比较广州至成都的飞机和火车起价；在小红书与抖音查找同一公开账号并汇总粉丝数。下方四段独立演示分别对应这些场景。原视频为 1920×1080，总长 292.127551 秒，保留原附件字节；本书以时序采样及必要的原像素局部补读核对步骤，不把关键帧当作完整视频替代品。

视频带 AAC 音轨，但解码检测从 0.02 秒至 292.127551 秒连续静音，最大音量为 -91.0 dB；没有可据此补译的旁白。界面标签 `Step`、`Analysing Screenshot`、`Execute`、`Action` 依次为「步骤」「正在分析截图」「执行」「动作」。界面的执行说明与最终回答是演示系统的文本，不能自动视为外部事实核验或保存成功。

[原视频附件](https://github.com/user-attachments/assets/97871c8c-5d1d-4f0f-aab0-84adddacbd0f)

</div>

### 💻 电脑与 🌐 网页

<div align="left">
    <h3>分别搜索苹果和英伟达的股价，然后在 WPS Office 中新建电子表格。把公司名称填入 A 列，把查到的股价填入 B 列。</h3>
    <video src= "images/a71-008.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

片头写作 `Scenario 1: Web Search + WPS Office on PC`（场景 1：网页搜索与电脑端 WPS Office）。任务文字为 `Search for the stock prices of Apple and Nvidia respectively. Then create a new spreadsheet in WPS Office. Enter the company names in column A and the retrieved stock prices in column B.`，即分别查询苹果和英伟达股价，在 WPS 新建表格，A 列填公司名，B 列填查到的股价。

时序画面显示搜索 `Apple stock price`（苹果股价）、`Nvidia stock price`（英伟达股价），再打开空白工作簿并录入两行。苹果报价卡在总览中可见 `Apple Inc`、`NASDAQ: AAPL`、`255.78 USD`（苹果公司，纳斯达克代码 AAPL，255.78 美元）；英伟达独立演示中可见 `NVIDIA Corp`、`NASDAQ: NVDA`、`182.81 USD`（英伟达公司，纳斯达克代码 NVDA，182.81 美元）。这些是录屏中的历史搜索结果，不是本书提供的当前报价。

末帧表格的原像素补读如下；单元格本身未标币种，没有另设表头。

| 单元格 | 原文 | 中文译义 |
|---|---|---|
| A1 | Apple | 苹果 |
| B1 | 255.78 | 数值 255.78 |
| A2 | Nvidia | 英伟达 |
| B2 | 182.81 | 数值 182.81 |

过程中出现 `Save As`（另存为）窗口及 `File Name / File Type / Save / Cancel`（文件名／文件类型／保存／取消）。末帧有 `Not saved`（未保存），因此不能把进入保存窗口解释成已经保存。

末帧的执行说明原文为 `Terminate the task with success status, as all requirements have been completed - the stock prices for Apple and Nvidia have been successfully searched and entered into the WPS Office spreadsheet with company names in column A and corresponding stock prices in column B.`。译为「以成功状态结束任务，因为所有要求均已完成：已查找苹果和英伟达股价，并在 WPS 表格的 A 列录入公司名、B 列录入对应股价。」这是系统的完成声明；画面可核的是两行已经录入，保存状态另如上所述。

[原视频附件](https://github.com/user-attachments/assets/5dbc349b-0c99-4e66-a5c6-ad6d8accb933)

</div>

<div align="left">
    <h3>在 WPS Office 中新建文档，用 12 号字写一段阿里巴巴的简介。再用 Edge 浏览器搜索阿里巴巴的标志，复制一张图片并粘贴到文档末尾。</h3>
    <video src= "images/a71-005.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

片头为 `Scenario 2: Web Search + Document Editing`（场景 2：网页搜索与文档编辑）。任务文字为 `Create a new document in WPS Office and write a brief introduction about Alibaba with font size 12. Then search for Alibaba’s logo in Edge browser, copy an image, and paste it at the end of the document.`，即在 WPS 新建文档，用字号 12 写阿里巴巴简介，再用 Edge 查找标志并复制到文末。

画面依次展示 WPS 新建文字文档、已有简介、选中文字、在 Edge 输入「阿里巴巴logo」、图片搜索结果与右键菜单、返回文档并把插入点放到简介末尾。约 28 秒原像素裁片中，选区字号框实际显示 `12`，不是只看到下拉候选项；末帧简介下方出现「阿里巴巴 / Alibaba」标志，字号栏仍显示 `12`。`Alibaba` 是阿里巴巴的英文品牌名；简介中的混合用词 `leading` 意为「领先的」。

这段公司简介属于智能体生成的演示输出，正文细字不足以逐字核定，本书不把它当作阿里巴巴的独立公司事实来源。演示的主要步骤——新建文档、设置字号、搜索图片、在文末显示标志——已有画面依据。末帧界面仍显示「执行中」，没有保存成功或整体完成提示；不据插图已出现扩写为文档已保存。

[原视频附件](https://github.com/user-attachments/assets/8122baec-b5a1-49d8-a47d-cb613d21ec72)

</div>

### 📱 手机

<div align="left">
    <h3>今天是 2025 年 2 月 15 日，星期日。用携程搜索五天后从广州飞往成都的航班，查一下最便宜的航班。再搜索同一路线最便宜的火车票，告诉我两者的价格。</h3>
    <video src= "images/a71-002.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

片头为 `Scenario 3: Ticket Price Comparison on Mobile`（场景 3：手机端票价比较）。任务文字为 `Today is Sunday, February 15, 2025. Search for flights from Guangzhou to Chengdu five days from now on Ctrip, check the cheapest flight, then search for the cheapest train ticket on the same route and tell me their prices.`，中文意思与上方任务一致，原有年份和星期照录。

画面显示先在携程机票表单中依次设置广州、成都及 2 月 20 日，再切到火车票表单，重新设置路线与日期，打开车次类型筛选，最后展示普速列车及价格。手机日历明确显示「2026年2月」「2026年3月」，与片头的 2025 年不一致；2025 年 2 月 15 日是星期六，2026 年 2 月 15 日才是星期日。原任务不静默修正，演示中的时间条件有此局部错误。

末帧可见「广州 ⇄ 成都」「02-20」「火车 201元起」「飞机 670元起」，车次列表中也有「¥201起」。界面执行说明报告最便宜航班为 `¥670`、最便宜火车票为 `¥201`，并写作 `Action: 回答说最便宜的火车票是¥201。`（动作：回答最便宜的火车票是 ¥201）。这里保留报告数字，同时说明画面是搜索起价及系统报告，不证明所有航班／席别的全局最低价、最终成交价或购票成功；本书也不把这些录屏数字当作当前票价。

[原视频附件](https://github.com/user-attachments/assets/4c5f29b1-c319-41bb-876d-9915bc3e215f)

</div>

<div align="left">
    <h3>查看小红书和抖音上的「魔搭ModelScope社区」（ModelScope Community）账号，告诉我两个平台的粉丝总数。</h3>
    <video src= "images/a71-003.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

片头为 `Scenario 4: Multi-App Information Aggregation`（场景 4：多应用信息汇总）。任务文字为 `Check the "魔搭ModelScope社区" (ModelScope Community) account on Xiaohongshu and Douyin, then tell me the total follower count across both platforms.`，即查找小红书和抖音上的同一「魔搭ModelScope社区」公开账号，并报告两平台粉丝总数。

画面依次展示小红书发现页、账号搜索结果、返回手机桌面、打开抖音并搜索同名账号。小红书账号条目的原像素补读为「软件公司｜笔记·196｜粉丝·1.1万」，其中「关注」是按钮，不是关注数。抖音条目显示「粉丝：1.0万」「抖音号：43052722901」。该长数字是原公开搜索结果中的账号标识，不是私人手机号。

末帧原文为 `Action: 提供答案，说明该账号在小红书和抖音上的总粉丝数为 21,000。`（动作：提供答案，报告两平台总粉丝数为 21,000）。两条目显示的 1.1 万和 1.0 万相加为 2.1 万，与演示输出的 21,000 相符；平台显示值本身经过四舍五入，不能据此反推精确到人的实际总数，也不当作三月或本次抓取时点的实时粉丝统计。

[原视频附件](https://github.com/user-attachments/assets/4ff3e951-f93a-49e8-b800-f060f765d67d)

</div>

## ⭐ 星标历史

[![星标历史曲线](images/a71-007.svg)](https://star-history.com/#X-PLUG/MobileAgent&Date)

## 📑 引用

如果 Mobile-Agent 对你的研究或应用有帮助，请使用以下 BibTeX 条目引用相关工作。
```
@article{xu2026mobile,
  title={Mobile-Agent-v3. 5: Multi-platform Fundamental GUI Agents},
  author={Xu, Haiyang and Zhang, Xi and Liu, Haowei and Wang, Junyang and Zhu, Zhaozai and Zhou, Shengjie and Hu, Xuhao and Gao, Feiyu and Cao, Junjie and Wang, Zihua and others},
  journal={arXiv preprint arXiv:2602.16855},
  year={2026}
}

@article{ye2025mobile,
  title={Mobile-Agent-v3: Foundamental Agents for GUI Automation},
  author={Ye, Jiabo and Zhang, Xi and Xu, Haiyang and Liu, Haowei and Wang, Junyang and Zhu, Zhaoqing and Zheng, Ziwei and Gao, Feiyu and Cao, Junjie and Lu, Zhengxi and others},
  journal={arXiv preprint arXiv:2508.15144},
  year={2025}
}

@article{lu2025ui,
  title={UI-S1: Advancing GUI Automation via Semi-online Reinforcement Learning},
  author={Lu, Zhengxi and Ye, Jiabo and Tang, Fei and Shen, Yongliang and Xu, Haiyang and Zheng, Ziwei and Lu, Weiming and Yan, Ming and Huang, Fei and Xiao, Jun and others},
  journal={arXiv preprint arXiv:2509.11543},
  year={2025}
}

@article{wanyan2025look,
  title={Look Before You Leap: A GUI-Critic-R1 Model for Pre-Operative Error Diagnosis in GUI Automation},
  author={Wanyan, Yuyang and Zhang, Xi and Xu, Haiyang and Liu, Haowei and Wang, Junyang and Ye, Jiabo and Kou, Yutong and Yan, Ming and Huang, Fei and Yang, Xiaoshan and others},
  journal={arXiv preprint arXiv:2506.04614},
  year={2025}
}

@article{liu2025pc,
  title={PC-Agent: A Hierarchical Multi-Agent Collaboration Framework for Complex Task Automation on PC},
  author={Liu, Haowei and Zhang, Xi and Xu, Haiyang and Wanyan, Yuyang and Wang, Junyang and Yan, Ming and Zhang, Ji and Yuan, Chunfeng and Xu, Changsheng and Hu, Weiming and Huang, Fei},
  journal={arXiv preprint arXiv:2502.14282},
  year={2025}
}

@article{wang2025mobile,
  title={Mobile-Agent-E: Self-Evolving Mobile Assistant for Complex Tasks},
  author={Wang, Zhenhailong and Xu, Haiyang and Wang, Junyang and Zhang, Xi and Yan, Ming and Zhang, Ji and Huang, Fei and Ji, Heng},
  journal={arXiv preprint arXiv:2501.11733},
  year={2025}
}

@article{wang2024mobile2,
  title={Mobile-Agent-v2: Mobile Device Operation Assistant with Effective Navigation via Multi-Agent Collaboration},
  author={Wang, Junyang and Xu, Haiyang and Jia, Haitao and Zhang, Xi and Yan, Ming and Shen, Weizhou and Zhang, Ji and Huang, Fei and Sang, Jitao},
  journal={arXiv preprint arXiv:2406.01014},
  year={2024}
}

@article{wang2024mobile,
  title={Mobile-Agent: Autonomous Multi-Modal Mobile Device Agent with Visual Perception},
  author={Wang, Junyang and Xu, Haiyang and Ye, Jiabo and Yan, Ming and Shen, Weizhou and Zhang, Ji and Huang, Fei and Sang, Jitao},
  journal={arXiv preprint arXiv:2401.16158},
  year={2024}
}
```

**本书编者 · 参考文献题名补译（AI 辅助）**

1. Mobile-Agent-v3.5，多平台基础 GUI 智能体。
2. Mobile-Agent-v3，面向图形界面自动化的基础智能体。
3. UI-S1，用半在线强化学习推进图形界面自动化。
4. 三思而后行，GUI-Critic-R1 如何在图形界面自动化操作前诊断错误。
5. PC-Agent，用分层多智能体协作框架自动完成电脑上的复杂任务。
6. Mobile-Agent-E，能在复杂任务中自我改进的手机助手。
7. Mobile-Agent-v2，具备高效导航能力的移动设备操作助手。
8. Mobile-Agent，用视觉感知自主操作多模态移动设备的智能体。

