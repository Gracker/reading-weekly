# Phone Driver

A Python-based mobile automation agent that uses Qwen3-VL vision-language models to understand and interact with Android devices through visual analysis and ADB commands.

<p align="center">
  <img src="images/a64-001.png" width="600" alt="Phone Driver Demo">
</p>

> 原图转写／中译（本书编者依据原图整理，非 README 原文）。输入姓氏不确定，日志仅转写实际可见范围。

### 标题及导航

📱 Phone Agent Control Panel

Powered by Qwen3-VL-30B for mobile GUI automation

🎯 Task Control  
⚙️ Settings  
❓ Help

[“Task Control”为当前选中的标签页]

### 左侧任务控制区

Task Description

Open Chrome and search for Bijan  
[surname unclear]

Max Cycles

15

[数字输入框右侧：向上、向下调整按钮]

▶️ Start Task

⏹️ Stop

Status

✓ Task started...

### 右侧屏幕区

Current Screen

[右上角：全屏按钮、下载按钮]

#### 手机状态栏和浏览器工具栏

5G  
100%

[信号、电池等状态图标；部分状态栏被标题遮挡]

[主页图标]

google.com/search?q

[加号按钮]

1

[竖向三点菜单]

#### Google 页面

[菜单图标]

Google

Sign in

[搜索图标]

Bijan Bowen

[清除按钮“×”、麦克风按钮]

AI Mode  
All  
Images  
Videos  
News  
Short vid

[“All”为当前选中的搜索分类；“Short vid”在右侧截断]

#### 第一条搜索结果

bijanbowen.com

https://www.bijanbowen.com

[竖向三点菜单]

Bijan Bowen

I am an AI Consultant in the Boston,  
MA area. I have helped many small  
businesses integrate AI into their  
workflows in order to ...

[人物照片]

#### 第二条搜索结果

YouTube · Bijan Bowen

30.4K+ followers

[竖向三点菜单]

Bijan Bowen

Videos ; AMD Strix Halo/Ryzen AI  
Max+ 395 for AI – An Honest Review.  
8.2K views. 22 hours ago ; Google  
Gemini 2.5 ...

[人物照片]

#### 第三条搜索结果

LinkedIn · Bijan Bowen

70+ followers

[竖向三点菜单]

Bijan Bowen - Founder at Ominous  
Industries

[底部手势导航横条]

### 底部执行日志区

📋 Execution Log

[复制按钮]

首行上部被裁切，底部最后一行也被画面边缘截断。可见文字按原顺序如下：

```text
2025-10-13 16:30:40,634 - INFO - Executing: tap
2025-10-13 16:30:40,654 - INFO - Tapping at (751, 1918) [normalized: (0.696, 0.820)]
2025-10-13 16:30:42,199 - INFO -
--- Cycle 2/15 ---
2025-10-13 16:30:42,875 - INFO - Screenshot captured: ./screenshots/
```

<!-- end-archived-image-transcription -->

## Features

- 🤖 **Vision-powered automation**: Uses Qwen3-VL to visually understand phone screens
- 📱 **ADB integration**: Controls Android devices via ADB commands
- 🎯 **Natural language tasks**: Describe what you want in plain English
- 🖥️ **Web UI**: Built-in Gradio interface for easy control
- 📊 **Real-time feedback**: Live screenshots and execution logs

## Requirements

- Python 3.10+
- Android device with USB debugging & Developer Mode enabled
- ADB (Android Debug Bridge) installed
- GPU with sufficient VRAM (Tested on 24gb GPU with Qwen3-VL-8B Model)
- The Repo is set to use the Dense Qwen3-VL 4B/8B Model which performs very well. To swap to an MoE model, see the configuration section below 

## Installation

### 1. Install ADB

**Linux/Ubuntu:**
```bash
sudo apt update
sudo apt install adb
```
### 2. Clone Repo & Install Python Dependencies

```bash
git clone https://github.com/OminousIndustries/PhoneDriver.git
cd PhoneDriver
```
Create a Virtual Enviornment

```bash
python -m venv phonedriver
source phonedriver/bin/activate
```
Install Python Deps

```bash
pip install git+https://github.com/huggingface/transformers
# pip install transformers==4.57.0 # currently, V4.57.0 is not released

# Install other requirements
pip install pillow gradio qwen_vl_utils requests
```

### 3. Connect Your Device

1. Enable USB debugging on your Android device (Settings → Developer Options)
2. Connect via USB
3. Verify connection:
```bash
adb devices
```
You should see your device listed.

## Configuration

### Model Selection

Edit `qwen_vl_agent.py` to choose your model:

```python
# For 4B model
model_name: str = "Qwen/Qwen3-VL-4B-Instruct"

# For 8B model 
#model_name: str = "Qwen/Qwen3-VL-8B-Instruct"
```

### If you want to try a Qwen3 MoE model, you need to change the import in `qwen_vl_agent.py` to the following:

```python
#from transformers import Qwen3VLForConditionalGeneration, AutoProcessor  - Comment this import out, it is for the Dense models
# Uncomment the import below for the MoE Variants!!!
from transformers import Qwen3VLMoeForConditionalGeneration, AutoProcessor
```

You will also need to change line 61: 

```python
        self.model = Qwen3VLForConditionalGeneration.from_pretrained(
```
Change it to:

```python
        self.model = Qwen3VLMoeForConditionalGeneration.from_pretrained(
```

### Screen Resolution

The agent can auto-detect your device resolution from the Web UI settings tab, but you can manually configure it in `config.json`.

```json
{
  "screen_width": 1080,
  "screen_height": 2340,
  ...
}
```

To get your device resolution, with the device connected to your computer type the following in the terminal: 
```bash
adb shell wm size
```

## Usage

### Web UI (Recommended)

Launch the Gradio interface:

```bash
python ui.py
```

Navigate to `http://localhost:7860` and enter tasks like:
- "Open Chrome"
- "Search for weather in New York"
- "Open Settings and enable WiFi"

### Command Line

```bash
python phone_agent.py "your task here"
```

Example:
```bash
python phone_agent.py "Open the camera app"
```

## How It Works

1. **Screenshot Capture**: Takes a screenshot of the phone via ADB
2. **Visual Analysis**: Qwen3-VL analyzes the screen to understand UI elements
3. **Action Planning**: Determines the best action to take (tap, swipe, type, etc.)
4. **Execution**: Sends ADB commands to perform the action
5. **Repeat**: Continues until task is complete or max cycles reached

## Configuration Options

Key settings in `config.json`:

- `temperature`: Model creativity (0.0-1.0, default: 0.1)
- `max_tokens`: Max response length (default: 512)
- `step_delay`: Wait time between actions in seconds (default: 1.5)
- `max_retries`: Maximum retry attempts (default: 3)
- `use_flash_attention`: Enable Flash Attention 2 for faster inference

## Troubleshooting

**Device not detected:**
- Ensure USB debugging is enabled
- Run `adb devices` to verify connection
- Try `adb kill-server && adb start-server`

**Wrong tap locations:**
- Auto-detect resolution in Settings tab of UI
- Or manually verify with `adb shell wm size`

**Model loading errors:**
- Ensure you have sufficient VRAM
- Try the 8B model for lower memory requirements
- Check that transformers is installed from source

**Out of memory:**
- Use the 8B model instead of 30B
- Reduce `max_tokens` in config
- Close other applications using GPU memory

## License

Apache License 2.0 - see LICENSE file for details

## Acknowledgments

- Built with [Qwen3-VL](https://github.com/QwenLM/Qwen-VL) by Alibaba Cloud
- Uses [Gradio](https://gradio.app/) for the web interface
