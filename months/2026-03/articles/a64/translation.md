# Phone Driver

这是一个基于 Python 的移动端自动化智能体，使用 Qwen3-VL 视觉语言模型，通过视觉分析和 ADB 命令理解并操作 Android 设备。

![Phone Driver 演示](images/a64-001.png)

> 原图转写／中译（本书编者依据原图整理，非 README 原文）。输入姓氏不确定，日志仅转写实际可见范围。

### 标题及导航

- **Phone Agent Control Panel**：手机智能体控制面板
- **Powered by Qwen3-VL-30B for mobile GUI automation**：由 Qwen3-VL-30B 驱动，用于移动端图形用户界面自动化
- **Task Control**：任务控制
- **Settings**：设置
- **Help**：帮助

### 任务控制区

- **Task Description**：任务描述
- **Open Chrome and search for Bijan〔姓氏字形未定〕**：打开 Chrome 并搜索 Bijan〔姓氏字形未定〕。
- **Max Cycles**：最大循环次数
- **15**：15
- **Start Task**：开始任务
- **Stop**：停止
- **Status**：状态
- **✓ Task started...**：✓ 任务已开始……

任务输入姓氏在原像素的现有盲读中不一致，保留为〔姓氏字形未定〕；不按搜索结果补写。手机搜索框与公开结果中的 Bijan Bowen 为另一区域的可读文字。

### 当前屏幕及搜索页面

- **Current Screen**：当前屏幕
- **5G / 100%**：5G 网络／电池电量 100%
- **Sign in**：登录
- **AI Mode**：AI 模式
- **All**：全部
- **Images**：图片
- **Videos**：视频
- **News**：新闻
- **Short vid**：短视频〔原文截断〕
- **Bijan Bowen**：人名，保留原文。

第一条结果的简介：

> 我是美国马萨诸塞州波士顿地区的一名 AI 顾问。我曾帮助许多小企业将 AI 集成到其工作流程中，以便……

第二条结果：

- **YouTube · Bijan Bowen**：YouTube · Bijan Bowen
- **30.4K+ followers**：3.04 万以上关注者
- **Videos ; AMD Strix Halo/Ryzen AI Max+ 395 for AI – An Honest Review.**：视频；用于 AI 的 AMD Strix Halo/Ryzen AI Max+ 395——一篇诚实的评测。
- **8.2K views. 22 hours ago ; Google Gemini 2.5 ...**：8200 次观看。22 小时前；Google Gemini 2.5……

第三条结果：

- **LinkedIn · Bijan Bowen**：领英 · Bijan Bowen
- **70+ followers**：70 多位关注者
- **Bijan Bowen - Founder at Ominous Industries**：Bijan Bowen——Ominous Industries 创始人

### 执行日志翻译

保持原有时间和顺序：

```text
2025-10-13 16:30:40,634 - 信息 - 正在执行：点击
2025-10-13 16:30:40,654 - 信息 - 点击坐标 (751, 1918) [归一化坐标：(0.696, 0.820)]
2025-10-13 16:30:42,199 - 信息 -
--- 第 2/15 轮循环 ---
2025-10-13 16:30:42,875 - 信息 - 已捕获屏幕截图：./screenshots/
```

<!-- end-archived-image-transcription -->

## 功能

- 🤖 **视觉驱动的自动化**：使用 Qwen3-VL 从视觉上理解手机屏幕。
- 📱 **ADB 集成**：通过 ADB 命令控制 Android 设备。
- 🎯 **自然语言任务**：用普通英语描述想做的事情。
- 🖥️ **Web UI**：内置 Gradio 界面，方便控制。
- 📊 **实时反馈**：实时屏幕截图与执行日志。

## 环境要求

- Python 3.10+。
- 开启 USB 调试和开发者模式的 Android 设备。
- 已安装 ADB（Android Debug Bridge）。
- 显存足够的 GPU，已用 24 GB 显存的 GPU 和 Qwen3-VL-8B 模型测试。
- 仓库配置为使用稠密的 Qwen3-VL 4B／8B 模型，表现很好。切换 MoE 模型的方法见下方配置部分。

## 安装

### 1. 安装 ADB

**Linux／Ubuntu：**

```
sudo apt update
sudo apt install adb
```

### 2. 克隆仓库并安装 Python 依赖

```
git clone https://github.com/OminousIndustries/PhoneDriver.git
cd PhoneDriver
```

创建虚拟环境：

```
python -m venv phonedriver
source phonedriver/bin/activate
```

安装 Python 依赖：

```
pip install git+https://github.com/huggingface/transformers
# pip install transformers==4.57.0 # currently, V4.57.0 is not released

# Install other requirements
pip install pillow gradio qwen_vl_utils requests
```

### 3. 连接设备

1. 在 Android 设备上开启 USB 调试：设置 → 开发者选项。
2. 通过 USB 连接。
3. 验证连接：

```
adb devices
```

应该能看到设备出现在列表中。

## 配置

### 模型选择

编辑 `qwen_vl_agent.py`，选择模型：

```
# For 4B model
model_name: str = "Qwen/Qwen3-VL-4B-Instruct"

# For 8B model 
#model_name: str = "Qwen/Qwen3-VL-8B-Instruct"
```

### 要尝试 Qwen3 MoE 模型，需要把 `qwen_vl_agent.py` 中的导入改成下面这样

```
#from transformers import Qwen3VLForConditionalGeneration, AutoProcessor  - Comment this import out, it is for the Dense models
# Uncomment the import below for the MoE Variants!!!
from transformers import Qwen3VLMoeForConditionalGeneration, AutoProcessor
```

还需要修改第 61 行：

```
        self.model = Qwen3VLForConditionalGeneration.from_pretrained(
```

改为：

```
        self.model = Qwen3VLMoeForConditionalGeneration.from_pretrained(
```

### 屏幕分辨率

智能体可以从 Web UI 的设置标签页自动检测设备分辨率，也可以在 `config.json` 中手动配置。

```
{
  "screen_width": 1080,
  "screen_height": 2340,
  ...
}
```

设备连接到电脑后，可以在终端输入下面的命令，获取设备分辨率：

```
adb shell wm size
```

## 使用

### Web UI（推荐）

启动 Gradio 界面：

```
python ui.py
```

打开 `http://localhost:7860`，输入任务，例如：

- 「打开 Chrome」。
- 「搜索纽约的天气」。
- 「打开设置并启用 WiFi」。

### 命令行

```
python phone_agent.py "your task here"
```

示例：

```
python phone_agent.py "Open the camera app"
```

## 工作原理

1. **捕获屏幕截图**：通过 ADB 获取手机截图。
2. **视觉分析**：Qwen3-VL 分析屏幕，理解 UI 元素。
3. **行动规划**：决定最佳操作，例如点击、滑动或输入。
4. **执行**：发送 ADB 命令来执行操作。
5. **重复**：持续运行，直到任务完成或达到最大循环次数。

## 配置项

`config.json` 中的关键设置：

- `temperature`：模型创造性，范围 0.0～1.0，默认 0.1。
- `max_tokens`：最大回答长度，默认 512。
- `step_delay`：操作间等待的秒数，默认 1.5。
- `max_retries`：最大重试次数，默认 3。
- `use_flash_attention`：启用 Flash Attention 2，加快推理。

## 故障排查

**未检测到设备：**

- 确认 USB 调试已开启。
- 运行 `adb devices` 验证连接。
- 尝试 `adb kill-server && adb start-server`。

**点击位置不正确：**

- 在 UI 的设置标签页自动检测分辨率。
- 或用 `adb shell wm size` 手动验证。

**模型加载错误：**

- 确认显存足够。
- 尝试显存需求更低的 8B 模型。
- 确认 transformers 是从源码安装的。

**显存不足：**

- 用 8B 模型代替 30B。
- 降低配置中的 `max_tokens`。
- 关闭其他使用 GPU 显存的程序。

## 许可

Apache License 2.0，详见 LICENSE 文件。

## 致谢

- 基于阿里云的 [Qwen3-VL](https://github.com/QwenLM/Qwen-VL) 构建。
- 使用 [Gradio](https://gradio.app/) 提供 Web 界面。
