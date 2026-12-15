<div align="center">
<p align="center">
  <img src="images/a71-011.png"/>
</p>
</div>

<div align="center">
<h2 style="font-size: 28px;">
	<img src="images/a71-013.png" width="30px" style="vertical-align: middle; margin-right: 10px;">
 	Mobile-Agent: The Powerful GUI Agent Family by Tongyi Lab, Alibaba Group
</h2>

<div align="center">
<p align="center">
  <img src="images/a71-010.png"/>
</p>
</div>

**Editor’s transcription of the series diagram**

1. Mobile-Agent-v1 — Single-agent for multimodal mobile phone operation.
2. Mobile-Agent-v2 — Multi-agent for multimodal mobile phone operation.
3. Mobile-Agent-E — Multi-agent for self-evolving mobile phone operation.
4. PC-Agent — Multi-agent for multimodal PC operation.
5. GUI-Owl & Mobile-Agent-v3 — Multi-modal and multi-platform GUI agent.
6. GUI-Owl-1.5 & Mobile-Agent-v3.5 — Multi-platform GUI Agent(PC, Browser, Mobile, etc.) augmented with tools, knowledge & memory.


<p align="center">
<a href="https://trendshift.io/repositories/7423" target="_blank"><img src="images/a71-004.svg" alt="MobileAgent | Trendshift" style="width: 250px; height: 55px;" width="250" height="55"/></a>
</p>

👏 Welcome to try Mobile-Agent-v3.5 via our **[<img src="images/a71-013.png" width="14px" style="display:inline;"> Modelscope online demo](http://modelscope.cn/studios/MobileAgentTest/computer_use)** or **[<img src="images/a71-001.png" width="14px" style="display:inline;"> Bailian online demo](https://bailian.console.aliyun.com/next?tab=demohouse#/experience/adk-computer-use/pc)**!

❗️We provide the limited-time free Mobile-Agent-v3 API on <img src="images/a71-001.png" width="14px" style="display:inline;">Bailian for quick experience. View the [documentation](https://help.aliyun.com/zh/model-studio/ui-agent-api).

<p align="center">
	🤗 <a href="https://huggingface.co/collections/mPLUG/gui-owl-15" target="_blank">GUI-Owl-1.5 Collection</a> |
	<img src="images/a71-013.png" width="14px" style="display:inline;"> <a href="https://modelscope.cn/collections/iic/GUI-Owl-15" target="_blank">GUI-Owl-1.5 Collection</a> 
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

## 📢News

- `[2026.2.14]`🔥🔥 **GUI-Owl 1.5** is released, a new family of native multi-platform GUI agent foundation models (2B/4B/8B/32B/235B; Instruct & Thinking). The next-generation native GUI agent model family built on Qwen3-VL, supporting **desktop/mobile/browser** automation and achieving **SOTA results on 20+ GUI benchmarks**, with strong performance on end-to-end tasks, grounding, tool/MCP calling, and long-horizon memory. Model weights are available on [HuggingFace](https://huggingface.co/collections/mPLUG/gui-owl-15). Technical report is avaliable on [Link](https://arxiv.org/abs/2602.16855). See the [GUI-Owl 1.5 README](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3.5) for details.
- `[2025.11.25]`🔥 The GUI-Owl series models are now available for online inference, thanks to [**Alibaba Cloud Bailian**](https://bailian.console.aliyun.com/?spm=5176.21213303.J_qCOwPWspKEuWcmp8qiZNQ.131.39712f3dOmFAxI&scm=20140722.S_card%40%40%E4%BA%A7%E5%93%81%40%402983180.S_card0.ID_card%40%40%E4%BA%A7%E5%93%81%40%402983180-RL_%E7%99%BE%E7%82%BC-LOC_search%7EUND%7Ecard%7EUND%7Eitem-OR_ser-V_3-P0_0&tab=model#/model-market/detail/gui-plus) for providing computing power support. Please refer to the [Link](https://modelscope.cn/models/iic/GUI-Owl-7B).
- `[2025.10.30]` We released **OSWorld-MCP**, which is a benchmark for evaluating Model Context Protocol (MCP) tool invocation capabilities in real-world scenarios. See the [Link](https://github.com/X-PLUG/OSWorld-MCP).
- `[2025.9.24]` We've released the demo on ModelScope that's based on Wuying Cloud Desktop and Phone. No need to deploy models locally or prepare devices, just input your instruction to experience Mobile-Agent-v3! [<img src="images/a71-013.png" width="14px" style="display:inline;"> ModelScope Demo Link](https://modelscope.cn/studios/wangjunyang/Mobile-Agent-v3) and [<img src="images/a71-001.png" width="14px" style="display:inline;"> Bailian Demo Link](https://bailian.console.aliyun.com/next?tab=demohouse#/experience/adk-computer-use/pc). For a limited-time free Mobile-Agent-v3 API, please check the [documentation](https://help.aliyun.com/zh/model-studio/ui-agent-api). The new version based on Qwen-3-VL is coming soon.
- `[2025.9.19]` GUI-Critic-R1 has been accepted by **The Thirty-ninth Annual Conference on Neural Information Processing Systems (NeurIPS 2025)**. 
- `[2025.9.16]` We have released our latest work, **UI-S1: Advancing GUI Automation via Semi-online Reinforcement Learning**. The [paper](https://www.arxiv.org/abs/2509.11543), [code](https://github.com/X-PLUG/MobileAgent/tree/main/UI-S1), [dataset](https://huggingface.co/datasets/mPLUG/UI_S1_dataset) and [model](https://huggingface.co/mPLUG/UI-S1-7B) are now open-sourced.
- `[2025.9.16]` We've open-sourced the code of GUI-Owl and Mobile-Agent-v3 on OSWorld, AndroidWorld, and real-world mobile scenarios. See the [OSWorld Code](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3#evaluation-on-osworld). The OSWorld RL-tuned [checkpoint](https://huggingface.co/mPLUG/GUI-Owl-7B-Desktop-RL) of GUI-Owl is also released. See the [AndroidWorld Code](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3#evaluation-on-androidworld) and [Real-world Scenarios Code](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3#deploy-mobile-agent-v3-on-your-mobile-device).
- `[2025.8.20]`All new **GUI-Owl** and **Mobile-Agent-v3** are released! Technical report can be found [here](https://arxiv.org/abs/2508.15144). And model checkpoint will be released on [GUI-Owl-7B](https://huggingface.co/mPLUG/GUI-Owl-7B) and [GUI-Owl-32B](https://huggingface.co/mPLUG/GUI-Owl-32B).
  - GUI-Owl is a multi-modal cross-platform GUI VLM with GUI perception, grounding, and end-to-end operation capabilities.
  - Mobile-Agent-v3 is a cross-platform multi-agent framework based on GUI-Owl. It provides capabilities such as planning, progress management, reflection, and memory.
- `[2025.8.14]`Mobile-Agent-v3 won the **best demo award** at the ***The 24rd China National Conference on Computational Linguistics*** (CCL 2025).
- `[2025.3.17]` PC-Agent has been accepted by the **ICLR 2025 Workshop**.
- `[2024.9.26]` Mobile-Agent-v2 has been accepted by **The Thirty-eighth Annual Conference on Neural Information Processing Systems (NeurIPS 2024)**.
- `[2024.7.29]` Mobile-Agent won the **best demo award** at the ***The 23rd China National Conference on Computational Linguistics*** (CCL 2024).
- `[2024.3.10]` Mobile-Agent has been accepted by the **ICLR 2024 Workshop**.

## 📊Results

<div align="center">
<p align="center">
  <img src="images/a71-012.png"/>
</p>
</div>

**Editor’s transcription of the results figure**

Panels in reading order. Bars run from left to right. The vertical axes start at 0 with ticks every 20. No unit is shown.

- **OSWorld-Verified**　Claude-4-5-sonnet 62.9, GUI-Owl-1.5-32B 56.5, UI-TARS-2 53.1, GUI-Owl-1.5-8B 50.1, OpenCUA-72B 45.0, Claude-4-sonnet 43.9

- **WindowsAgentArena**　GUI-Owl-1.5-32B 44.8, Qwen3-VL-32B-Think 42.9, UI-TARS-1.5 42.1, SeedVL-1.5 39.6, GUI-Owl-1.5-8B 35.1, Qwen3-VL-32B-Instruct 30.9

- **AndroidWorld**　UI-Tars-2 73.3, GUI-Owl-1.5-32B 71.6, Gemini-2.5-Pro 69.7, GELab-Zero-8B 67.7, UI-Tars-1.5 64.2, Qwen3-VL-32B-Think 63.7

- **VisualWebArena**　Gemini-2.5-Flash 54.4, GPT-5 52.9, GUI-Owl-1.5-32B 46.6, GPT-4o 26.4, Llama-3-70B-Instruct 16.7, ViGoRL-8B 11.2

- **OSWorld-MCP**　GUI-Owl-1.5-32B 47.6, Claude-4-sonnet 43.3, GUI-Owl-1.5-8B 41.8, Qwen3VL-235B-A22B-Think 39.1, SeedVL-1.5 38.4, Gemini-2.5-Pro 27.2

- **MobileWorld**　GUI-Owl-1.5-32B 46.8, GUI-Owl-1.5-8B 41.8, MAI-UI-235B-A22B 41.7, UI-Tars-1.5 20.9, Qwen3VL-32B-Instruct 9.0, Qwen3VL-8B-Instruct 5.5

- **OSWorld-G**　GUI-Owl-1.5-32B 66.8, GUI-Owl-1.5-8B 65.8, Qwen3-VL-32B-Instruct 65.1, Seed1.5-VL 62.9, GUI-Owl-32B 58.0, UI-TARS-72B 57.1

- **ScreenSpot-Pro**　GUI-Owl-1.5-32B(w/ crop) 80.3, GUI-Owl-1.5-8B(w/ crop) 77.8, Gemini-3-Pro 72.7, GTA1-New-32B 63.6, Qwen3-VL-235B-A22B-Instruct 62.0, EvoCUA-32B 49.7

- **GUI Knowledge Bench**　GUI-Owl-1.5-32B 75.5, o3 73.3, GUI-Owl-1.5-8B 72.9, GPT-5-Chat 71.0, Qwen3-VL-8B-Instruct 67.8, Claude-Sonnet-4 62.2


## 👀Features

<div align="center">
<p align="center">
  <img src="images/a71-009.png"/>
</p>
</div>

**Editor’s transcription of the framework figure**

**Multi-Platform Environment Supporting**. PC Sandbox on the Cloud, Mobile Sandbox on the Cloud and Browser Sandbox on the Cloud each send an Observation to Mobile-Agent-v3.5. The return arrows are PyAutoGUI, ADB and playwright respectively. Alibaba Cloud links to the environments. Other labels include More Devices and More Actions & Tools.

The Chat Interface in the PC and mobile examples shows “Environment is activating, please wait (this may take 1–2 minutes)...” and “Environment activated!” The PC display shows “Remaining: 58:58”. The task box reads “Enter the task you want to perform...” with Send and Clear. The browser example shows asynchronous activation, status polling and initialization in Chinese.

**Mobile-Agent-v3.5 Highlight Capability**

- Multi-Platform Cooperation — Cross-platform execution: PC, Browser, Mobile unified control. Real APP across devices, full-size. Optimized latency for real-time interaction.
- Advanced Agent Capabilities — Long-term and short-term memory management. Tool User Integration and API Calling. Multi-Agent coordination and task decomposition.
- Multi-Platform Reinforcement Learning — Unified RL: Cross-platform policy learning. Decoupled rollout-update framework.

**Training inset**. The top of each column title is clipped in the source image.

1. Update → GUI-Owl-1.5. Data Center. Mobile sandbox, PC sandbox, Web sandbox → Expanded Rollout Buffer (Rollout n x Expand N). Randomly Select n → Rollout n. Positive-Negative Mixed ✓. Individual Collapsed Group → Replace One. Fine Rollout Groups — Increase diversity, Reduce dropping, Preserve distribution.
2. Ours — Rollout Tokens → Transfer → Rollout Tokens (Align ✓). Common Settings — Rollout Tokens → Rollout Decoding → Rollout Text → Trainer Encoding → Trainer Tokens (Don’t Align ✗). Data for Training → Train. The small bars carry no numbers.
3. Mobile → PC → Web. Learned: Mobile + PC + Web. Cyclic Enhancement.

“SOTA GUI-Agent Model across 20+ GUI benchmarks!”


## 📝Series of Work

- [**Mobile-Agent-v3.5**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3.5) (Preprint): Multi-platform Fundamental GUI Agents. [**[Paper]**](https://arxiv.org/abs/2602.16855) [**[Code]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3.5)
- [**Mobile-Agent-v3**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3) (Preprint): Multi-modal and multi-platform GUI agent. [**[Paper]**](https://arxiv.org/abs/2508.15144) [**[Code]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v3)
- [**UI-S1**](https://github.com/X-PLUG/MobileAgent/tree/main/UI-S1) (Preprint): Advancing GUI Automation via Semi-online Reinforcement Learning. [**[Paper]**](https://arxiv.org/abs/2509.11543) [**[Code]**](https://github.com/X-PLUG/MobileAgent/tree/main/UI-S1) [**[Dataset]**](https://huggingface.co/datasets/mPLUG/UI_S1_dataset)
- [**GUI-Critic-R1**](https://github.com/X-PLUG/MobileAgent/tree/main/GUI-Critic-R1) (NeurIPS 2025): A GUI-Critic for pre-operative error diagnosis method. [**[Paper]**](https://arxiv.org/abs/2506.04614) [**[Code]**](https://github.com/X-PLUG/MobileAgent/tree/main/GUI-Critic-R1)
- [**PC-Agent**](https://github.com/X-PLUG/MobileAgent/tree/main/PC-Agent) (ICLR 2025 Workshop): Multi-agent for multimodal PC operation. [**[Paper]**](https://arxiv.org/abs/2502.14282) [**[Code]**](https://github.com/X-PLUG/MobileAgent/tree/main/PC-Agent)
- [**Mobile-Agent-E**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-E) (Preprint): Multi-agent for self-evolving mobile phone operation. [**[Paper]**](https://arxiv.org/abs/2501.11733) [**[Code]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-E)
- [**Mobile-Agent-v2**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v2) (NeurIPS 2024): Multi-agent for multimodal mobile phone operation. [**[Paper]**](https://arxiv.org/abs/2406.01014) [**[Code]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v2)
- [**Mobile-Agent-v1**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v1) (ICLR 2024 Workshop): Single-agent for multimodal mobile phone operation. [**[Paper]**](https://arxiv.org/abs/2401.16158) [**[Code]**](https://github.com/X-PLUG/MobileAgent/tree/main/Mobile-Agent-v1)

## 📺Demo

<div align="left">
    <h3>Learn about Mobile-Agent-v3.5</h3>
    <video src= "images/a71-006.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

这段总览依次展示四类任务：搜索苹果、英伟达股价后填入 WPS 表格；写阿里巴巴简介并从 Edge 搜索标志插入文档；在携程比较广州至成都的飞机和火车起价；在小红书与抖音查找同一公开账号并汇总粉丝数。下方四段独立演示分别对应这些场景。原视频为 1920×1080，总长 292.127551 秒，保留原附件字节；本书以时序采样及必要的原像素局部补读核对步骤，不把关键帧当作完整视频替代品。

视频带 AAC 音轨，但解码检测从 0.02 秒至 292.127551 秒连续静音，最大音量为 -91.0 dB；没有可据此补译的旁白。界面标签 `Step`、`Analysing Screenshot`、`Execute`、`Action` 依次为「步骤」「正在分析截图」「执行」「动作」。界面的执行说明与最终回答是演示系统的文本，不能自动视为外部事实核验或保存成功。

[原视频附件](https://github.com/user-attachments/assets/97871c8c-5d1d-4f0f-aab0-84adddacbd0f)

</div>

### 💻PC + 🌐Web

<div align="left">
    <h3>Search for the stock prices of Apple and Nvidia respectively. Then create a new spreadsheet in WPS Office. Enter the company names in column A and the retrieved stock prices in column B.</h3>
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
    <h3>Create a new document in WPS Office and write a brief introduction about Alibaba with font size 12. Then search for Alibaba's logo in Edge browser, copy an image, and paste it at the end of the document.</h3>
    <video src= "images/a71-005.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

片头为 `Scenario 2: Web Search + Document Editing`（场景 2：网页搜索与文档编辑）。任务文字为 `Create a new document in WPS Office and write a brief introduction about Alibaba with font size 12. Then search for Alibaba’s logo in Edge browser, copy an image, and paste it at the end of the document.`，即在 WPS 新建文档，用字号 12 写阿里巴巴简介，再用 Edge 查找标志并复制到文末。

画面依次展示 WPS 新建文字文档、已有简介、选中文字、在 Edge 输入「阿里巴巴logo」、图片搜索结果与右键菜单、返回文档并把插入点放到简介末尾。约 28 秒原像素裁片中，选区字号框实际显示 `12`，不是只看到下拉候选项；末帧简介下方出现「阿里巴巴 / Alibaba」标志，字号栏仍显示 `12`。`Alibaba` 是阿里巴巴的英文品牌名；简介中的混合用词 `leading` 意为「领先的」。

这段公司简介属于智能体生成的演示输出，正文细字不足以逐字核定，本书不把它当作阿里巴巴的独立公司事实来源。演示的主要步骤——新建文档、设置字号、搜索图片、在文末显示标志——已有画面依据。末帧界面仍显示「执行中」，没有保存成功或整体完成提示；不据插图已出现扩写为文档已保存。

[原视频附件](https://github.com/user-attachments/assets/8122baec-b5a1-49d8-a47d-cb613d21ec72)

</div>

### 📱Phone

<div align="left">
    <h3>Today is Sunday, February 15, 2025. Search for flights from Guangzhou to Chengdu five days from now on Ctrip, check the cheapest flight, then search for the cheapest train ticker on the same route and tell me their prices.</h3>
    <video src= "images/a71-002.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

片头为 `Scenario 3: Ticket Price Comparison on Mobile`（场景 3：手机端票价比较）。任务文字为 `Today is Sunday, February 15, 2025. Search for flights from Guangzhou to Chengdu five days from now on Ctrip, check the cheapest flight, then search for the cheapest train ticket on the same route and tell me their prices.`，中文意思与上方任务一致，原有年份和星期照录。

画面显示先在携程机票表单中依次设置广州、成都及 2 月 20 日，再切到火车票表单，重新设置路线与日期，打开车次类型筛选，最后展示普速列车及价格。手机日历明确显示「2026年2月」「2026年3月」，与片头的 2025 年不一致；2025 年 2 月 15 日是星期六，2026 年 2 月 15 日才是星期日。原任务不静默修正，演示中的时间条件有此局部错误。

末帧可见「广州 ⇄ 成都」「02-20」「火车 201元起」「飞机 670元起」，车次列表中也有「¥201起」。界面执行说明报告最便宜航班为 `¥670`、最便宜火车票为 `¥201`，并写作 `Action: 回答说最便宜的火车票是¥201。`（动作：回答最便宜的火车票是 ¥201）。这里保留报告数字，同时说明画面是搜索起价及系统报告，不证明所有航班／席别的全局最低价、最终成交价或购票成功；本书也不把这些录屏数字当作当前票价。

[原视频附件](https://github.com/user-attachments/assets/4c5f29b1-c319-41bb-876d-9915bc3e215f)

</div>

<div align="left">
    <h3>Check the "魔搭ModelScope社区" (ModelScope Community) account on Xiaohongshu and Douyin, then tell me the total follower count across both platforms.</h3>
    <video src= "images/a71-003.mp4"/>

**本书编者 · 演示转写与补译（AI 辅助）**

片头为 `Scenario 4: Multi-App Information Aggregation`（场景 4：多应用信息汇总）。任务文字为 `Check the "魔搭ModelScope社区" (ModelScope Community) account on Xiaohongshu and Douyin, then tell me the total follower count across both platforms.`，即查找小红书和抖音上的同一「魔搭ModelScope社区」公开账号，并报告两平台粉丝总数。

画面依次展示小红书发现页、账号搜索结果、返回手机桌面、打开抖音并搜索同名账号。小红书账号条目的原像素补读为「软件公司｜笔记·196｜粉丝·1.1万」，其中「关注」是按钮，不是关注数。抖音条目显示「粉丝：1.0万」「抖音号：43052722901」。该长数字是原公开搜索结果中的账号标识，不是私人手机号。

末帧原文为 `Action: 提供答案，说明该账号在小红书和抖音上的总粉丝数为 21,000。`（动作：提供答案，报告两平台总粉丝数为 21,000）。两条目显示的 1.1 万和 1.0 万相加为 2.1 万，与演示输出的 21,000 相符；平台显示值本身经过四舍五入，不能据此反推精确到人的实际总数，也不当作三月或本次抓取时点的实时粉丝统计。

[原视频附件](https://github.com/user-attachments/assets/4ff3e951-f93a-49e8-b800-f060f765d67d)

</div>

## ⭐Star History

[![Star History Chart](images/a71-007.svg)](https://star-history.com/#X-PLUG/MobileAgent&Date)

## 📑Citation

If you find Mobile-Agent useful for your research and applications, please cite using this BibTeX:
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
