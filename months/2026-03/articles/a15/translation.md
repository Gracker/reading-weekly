> 本书编者借助 AI 翻译。代码和文献条目保留原文，图解与注释译文另列。

# AIOS 智能体操作系统

<a href='https://arxiv.org/abs/2403.16971'><img src='images/a15-001.svg'></a>
<a href='https://arxiv.org/abs/2312.03815'><img src='images/a15-002.svg'></a>
<a href='https://docs.aios.foundation/'><img src='images/a15-003.svg'></a>
<a href='https://discord.gg/B2HFxEgTJX'><img src='images/a15-004.svg'></a>
[![Gurubase](images/a15-005.svg)](https://gurubase.io/g/aios)

<a href="https://trendshift.io/repositories/8908" target="_blank"><img src="images/a15-006.svg" alt="agiresearch%2FAIOS | Trendshift" style="width: 250px; height: 55px;" width="250" height="55"/></a>
<a href="https://give.rutgersfoundation.org/aios-project/23717.html" target="_blank"><img src="images/a15-007.png" alt="Sponsor" style="width: 250px; height: 55px;" width="250" height="55"/></a>

> 本书编者图解　SPONSOR，即赞助。


AIOS 是一套面向 AI 智能体的操作系统。它把大语言模型（LLM）嵌入操作系统，方便开发和部署基于大模型的智能体。在开发和部署过程中，人们要处理调度、上下文切换、记忆管理、存储管理、工具管理、智能体 SDK 管理等问题。AIOS 希望解决这些问题，为智能体开发者和使用者提供更好的 AIOS 与智能体生态。AIOS 包括 AIOS 内核（本 [AIOS](https://github.com/agiresearch/AIOS) 仓库）和 AIOS SDK（[Cerebrum](https://github.com/agiresearch/Cerebrum) 仓库），同时提供网页界面和终端界面。

## 🏠 AIOS 的架构
### 概览
<p align="center">
<img src="images/a15-008.jpg">
</p>

> 本书编者图解　应用层列出旅行、推荐、编程、数学和叙事五类智能体。AIOS-Agent SDK 将文件操作、网络请求和键盘或鼠标输入等与大模型无关的请求交给操作系统内核，将推理与规划、工具解析、代码生成等与大模型有关的请求交给 AIOS 内核。内核层中，操作系统内核含进程调度器、内存管理器、文件系统和硬件驱动。AIOS 系统调用连接大模型核心、智能体调度器，以及上下文、记忆、存储、工具和访问管理器。AIOS 内核还与操作系统的系统调用相连。驱动连接硬件层的 CPU、GPU、内存、磁盘和外设。


AIOS 有两个关键组成部分，分别是 AIOS 内核和 AIOS SDK。
AIOS 内核在操作系统内核之上提供一层抽象，管理智能体需要的各种资源，例如大模型、记忆、存储和工具。
AIOS SDK 面向智能体使用者和开发者。他们可以借助 SDK 与 AIOS 内核交互，构建并运行智能体应用。
本仓库提供 AIOS 内核，AIOS SDK 可在[这里](https://github.com/agiresearch/Cerebrum)找到。

### 模块与连接
下图展示智能体怎样通过 AIOS SDK 与 AIOS 内核交互，以及内核怎样接收智能体的请求、调度一连串系统调用并将其分发给不同模块执行。
<p align="center">
<img src="images/a15-009.png">
</p>

> 本书编者图解　应用 A 至 F 各有规划、动作、记忆、存储四个模块。Cerebrum 中的四个模块依次对应 LLMQuery、ToolQuery、MemoryQuery、StorageQuery，共用图示流程 `setup()` → 预处理 → `send_request()` → 后处理 → 返回结果。它们通过 `send_request(Query)` 汇入内核。对外接口为 `/core/llm/setup`、`/core/memory/setup`、`/core/storage/setup`、`/core/tool/setup`。LSC、MSC、TSC、SSC 分别表示大模型、记忆、工具、存储系统调用。A 和 D 的调用顺序是 LSC → MSC，B 和 E 是 LSC → SSC → MSC，C 和 F 是 LSC → TSC → MSC。浅绿表示正在处理。绑定线程后，调度器的大模型队列显示 LSC(E)，记忆队列显示 MSC(A)、MSC(D)，工具队列显示 TSC(C)、TSC(F)，存储队列显示 SSC(B)。各队列分别连接大模型核心及记忆、工具、存储管理器。大模型核心与上下文管理器相连，记忆管理器和存储管理器互通。


### 操作计算机的智能体所用的专门架构
为了让智能体操作计算机，我们扩展了 AIOS 内核，着重加强其对计算机环境的理解。大模型核心、上下文管理器和记忆管理器等基本组件保留了下来。我们重新设计了工具管理器，把虚拟机（VM）控制器和 MCP 服务器纳入其中。
这套设计提供了沙箱环境，让智能体可以安全地与计算机系统交互，
同时让智能体的意图和计算机操作在语义上保持一致。

<p align="center">
<img src="images/a15-010.png">
</p>

> 本书编者图解　操作计算机的智能体与终端、代码、浏览器和文档交互。AIOS SDK 的工具请求连接 MCP 客户端，大模型、记忆和存储请求连接 HTTP 客户端。AIOS 系统调用连接大模型核心、上下文管理器、智能体调度器、记忆管理器、存储管理器、访问管理器和工具管理器。工具管理器内的虚拟机控制器与 MCP 服务器双向通信，控制器连接虚拟机。操作系统内核的系统调用经图形界面自动化库与虚拟机交互。


## 📰 动态
- **[2025-07-08]** 🎉 奠定本项目基础的论文《[AIOS，大语言模型智能体操作系统](https://arxiv.org/abs/2403.16971)》已获语言建模会议（COLM 2025）接收。祝贺团队！
- **[2025-07-02]** 🎉 AIOS 入围 AgentX 大模型智能体慕课竞赛决赛。伯克利 RDI 结合高级大模型智能体慕课举办了这次竞赛。祝贺团队！
- **[2025-05-24]** 📋 欢迎阅读我们关于操作计算机的智能体的论文《[LiteCUA，在 AIOS 上让计算机充当智能体的 MCP 服务器](https://arxiv.org/pdf/2505.18829)》，并查看[配套代码](https://github.com/agiresearch/LiteCUA)。
- **[2025-03-13]** 📋 论文《[Cerebrum（AIOS SDK），用于开发、部署、分发和发现智能体的平台](https://arxiv.org/abs/2503.11444)》获 NAACL 2025 接收！相关功能已集成到 [Cerebrum](https://github.com/agiresearch/Cerebrum)。
- **[2025-03-12]** 🔥 我们对代码做了大规模重构，加入多项新功能，已合入主仓库。请查看 AIOS v0.2.2 版本。
- **[2025-03-10]** 📋 欢迎阅读我们关于智能体记忆的论文《[A-MEM，面向大模型智能体的能动记忆](https://arxiv.org/abs/2502.12110)》，并查看[配套代码](https://github.com/agiresearch/A-mem)。
- **[2025-02-07]** 📋 论文《[从命令到提示词，面向 AIOS 的大模型语义文件系统](https://arxiv.org/abs/2410.11843)》获 ICLR 2025 接收！相关功能已作为**终端界面**集成进 AIOS。
- **[2025-01-27]** 🔥 AIOS 已支持 DeepSeek-R1（1.5B、7B、8B、14B、32B、70B、671B）。开源版和 DeepSeek API（deepseek-chat、deepseek-reasoner）均可使用。
- **[2024-11-30]** 🔥 AIOS v0.2 拆分了 AIOS 内核（本 [AIOS](https://github.com/agiresearch/AIOS) 仓库）和 AIOS SDK（[Cerebrum](https://github.com/agiresearch/Cerebrum) 仓库），并为智能体用户提供了远程内核。
- **[2024-09-01]** 🔥 AIOS 已支持多种智能体创建框架，例如 ReAct、Reflexion、OpenAGI、AutoGen、Open Interpreter 和 MetaGPT。用这些框架创建的智能体可以接入 AIOS，接入指南见[文档](https://docs.aios.foundation/aios-docs/aios-agent/how-to-develop-agents)。
- **[2024-07-10]** 📖 AIOS 文档已在[网站](https://docs.aios.foundation/)上线。
- **[2024-06-20]** 🔥 现已支持开源大模型的函数调用，涵盖原生 Hugging Face、vLLM 和 Ollama。
- **[2024-05-20]** 🚀 新增几个通过 ChatGPT 调用工具的智能体，包括 MathAgent、RecAgent、TravelAgent、AcademicAgent 和 CreationAgent。它们的简介和工作流程见 [OpenAGI](https://github.com/agiresearch/OpenAGI)。
- **[2024-05-13]** 🛠️ 已接入来自 Hugging Face 的本地模型（扩散模型），供智能体作为工具使用。
- **[2024-05-01]** 🛠️ 我们重构了 AIOS 中创建智能体的部分，详见 [OpenAGI](https://github.com/agiresearch/OpenAGI) 包。
- **[2024-04-05]** 🛠️ AIOS 现已支持调用 Google 搜索、WolframAlpha、Rapid API 等外部工具。
- **[2024-04-02]** 🤝 AIOS 的 [Discord 社区](https://discord.gg/B2HFxEgTJX)已开放。欢迎来讨论、集思广益、参与开发或随意聊天！如何为 AIOS 作贡献，请看[贡献指南](https://github.com/agiresearch/AIOS/blob/main/docs/CONTRIBUTE.md)。
- **[2024-03-25]** ✈️ 我们的论文《[AIOS，大语言模型智能体操作系统](https://arxiv.org/abs/2403.16971)》发布了！
- **[2023-12-06]** 📋 经过几个月的工作，我们的观点论文《[大模型作操作系统，智能体作应用，展望 AIOS、智能体及二者的生态](https://arxiv.org/abs/2312.03815)》正式发布。

## AIOS 的部署模式
在介绍 AIOS 的各种模式之前，先说明几个关键缩写。
- **AHM（智能体中心主机）**托管智能体市场或仓库，用户可以在这里发布、下载和共享智能体。这台中央服务器负责分发智能体相关的所有资源。
- **AUM（智能体界面主机）**是提供人机交互界面的客户端。从手机到桌面计算机，只要能显示和控制智能体，都可以使用。
- **ADM（智能体开发主机）**是开发者编写、调试和测试智能体的环境，需要配备合适的开发工具和库。
- **ARM（智能体运行主机）**是智能体实际运行并执行任务的环境，必须有足够的计算资源。

下面介绍几种部署方式。**AIOS 目前已支持模式 1 和模式 2，其他引入新功能的模式还在开发中。**

### 模式 1（本地内核）

<p align="center">
<img src="images/a15-011.png" width=300>
</p>

> 本书编者图解　B 机（AHM）承载智能体中心，连接 A 机上的 SDK。A 机兼作 AUM、ADM、ARM，智能体界面与 SDK 相连，SDK 与 AIOS 内核相连。


- 功能
  - 用户可从 B 机的智能体中心下载智能体，在 A 机上运行。
  - 开发者可在 A 机上开发和测试智能体，再上传到 B 机的智能体中心。

### 模式 2（远程内核）

<p align="center">
<img src="images/a15-012.png" width=300>
</p>

> 本书编者图解　C 机（AHM）的智能体中心与 B 机（AUM）的智能体界面分别连接 A 机（ADM、ARM）上的 SDK，SDK 与内核相连。


- 功能
  - 用户和开发者可在 B 机上远程使用智能体，开发和运行则在另一台机器 A 上进行。
  - 适合想在资源受限的机器（如移动设备或边缘设备）上使用智能体的用户。

### 模式 2.5（远程内核开发）

<p align="center">
<img src="images/a15-013.png" width=300>
</p>

> 本书编者图解　C 机（AHM）的智能体中心连接 A 机（ARM）的 SDK。B 机（AUM、ADM）有 SDK 和界面，图中界面连接 A 机的 SDK，后者与内核相连。


- 功能
  - 开发者可在 B 机上远程开发智能体，在 A 机上运行和测试。适用于想在资源受限的机器（如移动设备或边缘设备）上开发智能体的人。
- 关键技术
  - 在不同机器之间打包和传输智能体，以支持分布式开发与测试。

### 模式 3（个人远程内核）

<p align="center">
<img src="images/a15-014.png" width=800>
</p>

> 本书编者图解　顶部的 I 机（AHM）连接下方四台运行主机的 SDK。中排 E、F、G、H（均为 AUM、ADM）各有 SDK 和界面，分别与下排 A、B、C、D（均为 ARM）对应。E 至 G 从界面连到运行主机，H 经本机 SDK 连接。每台运行主机都由 SDK 连接内核。


- 开发中的功能
  - 用户或开发者只要在 AIOS 生态中注册账户，就能拥有长期保存个人数据的 AIOS。
  - 可以在登录同一账户的不同机器间同步个人数据。

- 关键技术
  - 注册和验证用户账户。
  - 每位用户的 AIOS 都能持久保存个人数据。
  - 同一账户在不同设备上的 AIOS 实例之间保持同步。
  - 数据隐私保护机制。

### 模式 4（个人远程虚拟内核）

<p align="center">
<img src="images/a15-015.png" width=800>
</p>

> 本书编者图解　G 机（AHM）连接四台虚拟机的 SDK。中排 C、D、E、F（均为 AUM、ADM）各有 SDK 和界面，依次对应 A.1、A.2、B.1、B.2 四台虚拟运行主机（ARM）。前两台在物理机 A，后两台在物理机 B。C 至 E 的界面直接连接对应虚拟机的 SDK，F 经本机 SDK 连接。每台虚拟机内均有 SDK 和内核。


- 开发中的功能
  - 通过虚拟化，不同用户或开发者的个人 AIOS 内核可在同一物理机上共存。
- 关键技术
  - 在同一台机器上虚拟化多个 AIOS 内核实例。
  - 在同一台机器的不同虚拟机之间进行调度和资源分配。


## ✈️ 入门
详情请看我们持续更新的[文档](https://docs.aios.foundation/)。
- [安装](https://docs.aios.foundation/aios-docs/getting-started/installation)
- [快速上手](https://docs.aios.foundation/aios-docs/getting-started/quickstart)
- [网页界面快速上手](https://docs.aios.foundation/aios-docs/getting-started/webui-quickstart)

### 安装
#### 环境要求
##### Python
- 支持 **Python 3.10 至 3.11**。

#### 从源码安装

##### 第一步，安装 AIOS 内核
用 Git 克隆 AIOS 内核仓库。
```bash
git clone https://github.com/agiresearch/AIOS.git
```
用 venv 创建虚拟环境。
```bash
python3.x -m venv venv # Only support for Python 3.10 and 3.11
source venv/bin/activate
```

> 本书编者补译　这两种建环境的示例都注明只支持 Python 3.10 和 3.11。

也可以创建 conda 环境。
```bash
conda create -n venv python=3.x  # Only support for Python 3.10 and 3.11
conda activate venv
```

> [!TIP]
> 我们强烈建议使用 [uv](https://github.com/astral-sh/uv)，这样安装软件包更快，也更可靠。
> 安装 uv 的方法如下。
> ```bash pip install uv```

**使用 GPU 的环境**
```bash
uv pip install -r requirements-cuda.txt
```

**仅使用 CPU 的环境**
```bash
uv pip install -r requirements.txt
```

如果更习惯用 pip，也可以采用下面的方式。

**使用 GPU 的环境**
```bash
pip install -r requirements-cuda.txt
```

**仅使用 CPU 的环境**
```bash
pip install -r requirements.txt
```

##### 第二步，安装 AIOS SDK（Cerebrum）
1. 克隆 Cerebrum 仓库。
   ```bash
   git clone https://github.com/agiresearch/Cerebrum.git
   ```
  
2. 用 uv 安装（推荐）。
   ```bash
   cd Cerebrum && uv pip install -e .
   ```
   
   也可以用 pip。
   ```bash
   cd Cerebrum && pip install -e .
   ```

##### 第三步，安装虚拟化环境（可选）
如要给操作计算机的智能体使用 MCP，我们强烈建议安装带图形界面的虚拟化环境。操作步骤见[这里](https://github.com/xlang-ai/OSWorld)。

**注意**　安装 AIOS 内核（AIOS）的机器必须同时安装 AIOS SDK（Cerebrum）。默认情况下，安装内核会自动安装 SDK。采用本地内核模式时，AIOS 和智能体在同一台机器上运行，在该机安装 AIOS 和 Cerebrum 即可。采用远程内核模式时，AIOS 在机器 1 上运行，智能体在机器 2 上运行并远程访问内核。这时机器 1 要同时安装内核和 SDK，机器 2 只需安装 SDK。SDK 的安装步骤请参考 [Cerebrum](https://github.com/agiresearch/Cerebrum)。

### 快速上手
启动 AIOS 之前必须先完成配置。可以直接改配置文件，也可以交互式设置。

#### 直接修改配置文件（推荐）
使用 OpenAI、Anthropic、Groq、Hugging Face 等服务需要 API 密钥。最简单的配置办法是编辑 `aios/config/config.yaml`。

> [!TIP]
> 我们强烈建议用 `aios/config/config.yaml` 设置 API 密钥。这样操作直接，也有助于避免环境变量可能带来的同步问题。

下面是一个在 `aios/config/config.yaml` 中设置 API 密钥的简单示例。
```yaml
api_keys:
  openai: "your-openai-key"    
  gemini: "your-gemini-key"    
  groq: "your-groq-key"      
  anthropic: "your-anthropic-key" 
  huggingface:
    auth_token: "your-huggingface-token-for-authorized-models"  
    cache_dir: "your-cache-dir-for-saving-models"
  novita: "your-novita-api-key"
```

可通过以下地址获取密钥。
1. Deepseek API 见 https://api-docs.deepseek.com/
2. OpenAI API 见 https://platform.openai.com/api-keys
3. Google Gemini API 见 https://makersuite.google.com/app/apikey
4. Groq API 见 https://console.groq.com/keys
5. HuggingFace 令牌 见 https://huggingface.co/settings/tokens
6. Anthropic API 见 https://console.anthropic.com/keys
7. Novita AI API 见 https://novita.ai/api-keys

#### 配置大语言模型
要使用哪些大模型，也可以在同一个 `aios/config/config.yaml` 文件中指定。下面是一份配置示例。

```yaml
llms:
  models:
    # Ollama Models
    - name: "qwen2.5:7b"
      backend: "ollama"
      hostname: "http://localhost:11434"  # Make sure to run ollama server

    # vLLM Models
    - name: "meta-llama/Llama-3.1-8B-Instruct"
      backend: "vllm"
      hostname: "http://localhost:8091/v1"  # Make sure to run vllm server
```

> 本书编者补译　两段配置分别对应 Ollama 和 vLLM 模型，注释提醒先运行相应的服务器。


**使用 Ollama 模型**
1. 先从 https://ollama.com/ 下载 Ollama。
2. 另外打开一个终端，启动 Ollama 服务器。
```bash
ollama serve
```
3. 从 https://ollama.com/library 拉取所需模型。
```bash
ollama pull qwen2.5:7b  # example model
```

> 本书编者补译　qwen2.5:7b 是示例模型。


> [!TIP]
> Ollama 既支持仅使用 CPU 的环境，也支持 GPU 环境。用法详见 [Ollama 文档](https://github.com/ollama/ollama)。

**使用 vLLM 模型**
1. 按照[安装指南](https://docs.vllm.ai/en/latest/getting_started/installation.html)安装 vLLM。
2. 另外打开一个终端，启动 vLLM 服务器。
```bash
vllm serve meta-llama/Llama-3.1-8B-Instruct --port 8091
```

> [!NOTE]
> vLLM 目前只支持配有 GPU 的 Linux 环境。如果环境不兼容，请选择其他后端。
> 如要启用 vLLM 的工具调用功能，参见 https://docs.vllm.ai/en/latest/features/tool_calling.html

**使用 Hugging Face 模型**
可以在配置中为 Hugging Face 模型指定 GPU 显存分配。
```yaml
- name: "meta-llama/Llama-3.1-8B-Instruct"
  backend: "huggingface"
  max_gpu_memory: {0: "24GB", 1: "24GB"}  # GPU memory allocation
  eval_device: "cuda:0"  # Device for model evaluation
```

> 本书编者补译　max_gpu_memory 指每张 GPU 的显存分配，eval_device 指评估模型时用的设备。


#### 交互式配置

也可以用以下命令交互式配置 AIOS。

- `aios env list` 显示当前环境变量。若尚未设置变量，则显示可用的 API 密钥。
- `aios env set` 显示当前环境变量。若尚未设置变量，则显示可用的 API 密钥。
- `aios refresh` 刷新 AIOS 配置。
  从 aios/config/config.yaml 重新加载配置。
  无须重启服务器就能重新初始化全部组件。
  服务器必须处于运行状态。

没有设置环境变量时，会显示以下 API 密钥。
- `DEEPSEEK_API_KEY` 是访问 DeepSeek 服务的 API 密钥。
- `OPENAI_API_KEY` 是访问 OpenAI 服务的 API 密钥。
- `GEMINI_API_KEY` 是访问 Google Gemini 服务的 API 密钥。
- `GROQ_API_KEY` 是访问 Groq 服务的 API 密钥。
- `HF_AUTH_TOKEN` 是访问 Hugging Face 模型所需的身份验证令牌。
- `HF_HOME` 是可选的 Hugging Face 模型存储路径。
- `NOVITA_API_KEY` 是访问 Novita AI 服务的 API 密钥。

#### 启动 AIOS
密钥或环境参数设好后，即可按下列步骤启动。

运行下面的命令。

```
bash runtime/launch_kernel.sh
```

若需要显式指定 Python 版本，例如调用 `python3.10`、`python3.11` 或 `python3`，可改用下一条命令。

```
python3.x -m uvicorn runtime.launch:app --host 0.0.0.0 --port 8000 # replace the port with your own port
```

> 本书编者补译　请把端口替换成自己使用的端口。


还要在 Cerebrum（AIOS SDK）的配置中填写主机和端口，确保与 AIOS 的设置一致。

也可以用下面的命令强制内核在后台运行。
```
python3.x -m uvicorn runtime.launch:app --host 0.0.0.0 > uvicorn.log 2>&1 &
```

在整条命令之前加上 `nohup`，即使关闭 shell，内核也能继续运行。

推荐使用下面的命令在后台启动内核。这样即使当前 shell 已关闭，内核也会继续运行，并把日志写入指定文件。

```
nohup python3 -m uvicorn runtime.launch:app --host 0.0.0.0 --port 8000 > uvicorn.log 2>&1 &
```

#### 与 AIOS 终端交互

要使用 AIOS 终端（基于大模型的语义文件系统），可运行以下命令启动它。

```
python scripts/run_terminal.py
```

然后就能输入自然语言命令，与 AIOS 终端交互。

成功启动后，AIOS 终端的界面如下图所示。

<p align="center">
<img src="images/a15-016.png" width=800>
</p>

> 本书编者图解　终端欢迎用户进入 AIOS，提示输入 `help` 查看可用命令。提示符含 `km1558` 和 `AIOS-LSFS`。系统询问是否要将 AIOS 语义文件系统挂载到指定目录，默认挂载在“你的挂载路径”，可选 `[y/n]`。


终端的详细使用方法见[这里](https://github.com/agiresearch/AIOS-LSFS)。

> [!WARNING]
> AIOS 终端的回滚功能需要连接 Redis 服务器。如要回滚，请确保 Redis 服务器正在运行。

#### 运行操作计算机的智能体
确认已安装带图形界面的虚拟化环境，再参考 [Cerebrum](https://github.com/agiresearch/Cerebrum) 的说明运行智能体。

### 支持的智能体框架
- [OpenAGI](https://github.com/agiresearch/openagi)
- [AutoGen](https://github.com/microsoft/autogen)
- [Open-Interpreter](https://github.com/OpenInterpreter/open-interpreter)
- [MetaGPT](https://github.com/geekan/MetaGPT?tab=readme-ov-file)

### 支持的大模型核心
| 提供方 🏢 | 模型名 🤖 | 是否开源 🔓 | 模型字符串 ⌨️ | 后端 ⚙️ | 所需 API 密钥 |
|:------------|:-------------|:---------------|:---------------|:---------------|:----------------|
| Anthropic | [所有模型](https://makersuite.google.com/app/apikey) | ❌ | model-name | anthropic | ANTHROPIC_API_KEY |
| OpenAI | [所有模型](https://platform.openai.com/docs/models) | ✅ | model-name | openai | OPENAI_API_KEY |
| Deepseek | [所有模型](https://api-docs.deepseek.com/) | ✅ | model-name | deepseek | DEEPSEEK_API_KEY |
| Google | [所有模型](https://makersuite.google.com/app/apikey) | ❌ | model-name | gemini| GEMINI_API_KEY |
| Groq | [所有模型](https://console.groq.com/keys) | ✅ | model-name | groq | GROQ_API_KEY |
| HuggingFace | [所有模型](https://huggingface.co/models/) | ✅ | model-name |huggingface| HF_HOME |
| ollama | [所有模型](https://ollama.com/search) | ✅ | model-name | ollama | - |
| vLLM | [所有模型](https://docs.vllm.ai/en/latest/) | ✅ | model-name | vllm | - |
| Novita | [所有模型](https://novita.ai/models/llm) | ✅ | model-name | novita | NOVITA_API_KEY |

## 🔧 实验性的 Rust 重写版（aios-rs）
`aios-rs/` 中有一套早期实验性 Rust 框架，为上下文、记忆、存储、工具、调度器和大模型提供 trait 定义及最简占位实现。它**尚未达到原版的功能水平**，目的是为逐步移植和开发注重性能的组件打基础。

### 试用
```bash
cd aios-rs
cargo build
cargo test
```

### 示例（Echo 大模型与不执行实际调度的 Noop 调度器）
```rust
use aios_rs::prelude::*;

fn main() -> anyhow::Result<()> {
  let llm = std::sync::Arc::new(EchoLLM);
  let memory = std::sync::Arc::new(std::sync::Mutex::new(InMemoryMemoryManager::new()));
  let storage = std::sync::Arc::new(FsStorageManager::new("/tmp/aios_store"));
  let tool = std::sync::Arc::new(NoopToolManager);
  let mut scheduler = NoopScheduler::new(llm, memory, storage, tool);
  scheduler.start()?;
  scheduler.stop()?;
  Ok(())
}
```

### 路线图概览
```
- [x] Core trait scaffolding
- [ ] Async runtime + channels
- [ ] Vector store abstraction
- [ ] Python bridge (pyo3 / IPC)
- [ ] Port FIFO / RR schedulers
- [ ] Benchmarks & feature flags

Contributions welcome via focused PRs extending this scaffold. See `aios-rs/README.md` for details.
```

> 本书编者补译　已完成核心 trait 框架。尚待完成的工作包括异步运行时和通道、向量存储抽象、Python 桥接（pyo3 或进程间通信）、移植先进先出和轮转调度器、基准测试和功能开关。欢迎提交目标明确的拉取请求来扩展框架。详见 `aios-rs/README.md`。


## 参考文献
```
@article{mei2025aios,
  title={AIOS: LLM Agent Operating System},
  author={Mei, Kai and Zhu, Xi and Xu, Wujiang and Hua, Wenyue and Jin, Mingyu and Li, Zelong and Xu, Shuyuan and Ye, Ruosong and Ge, Yingqiang and Zhang, Yongfeng}
  journal={In Proceedings of the 2nd Conference on Language Modeling (COLM 2025)},
  year={2025}
}
@article{mei2025litecua,
  title={LiteCUA: Computer as MCP Server for Computer-Use Agent on AIOS},
  author={Mei, Kai and Zhu, Xi and Gao, Hang and Lin, Shuhang and Zhang, Yongfeng},
  journal={arXiv preprint arXiv:2505.18829},
  year={2025}
}
@article{xu2025mem,
  title={A-Mem: Agentic Memory for LLM Agents},
  author={Xu, Wujiang and Liang, Zujie and Mei, Kai and Gao, Hang and Tan, Juntao and Zhang, Yongfeng},
  journal={arXiv:2502.12110},
  year={2025}
}
@inproceedings{rama2025cerebrum,
  title={Cerebrum (AIOS SDK): A Platform for Agent Development, Deployment, Distribution, and Discovery}, 
  author={Balaji Rama and Kai Mei and Yongfeng Zhang},
  booktitle={2025 Annual Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics},
  year={2025}
}
@inproceedings{shi2025from,
  title={From Commands to Prompts: {LLM}-based Semantic File System for AIOS},
  author={Zeru Shi and Kai Mei and Mingyu Jin and Yongye Su and Chaoji Zuo and Wenyue Hua and Wujiang Xu and Yujie Ren and Zirui Liu and Mengnan Du and Dong Deng and Yongfeng Zhang},
  booktitle={The Thirteenth International Conference on Learning Representations},
  year={2025},
  url={https://openreview.net/forum?id=2G021ZqUEZ}
}
@article{ge2023llm,
  title={LLM as OS, Agents as Apps: Envisioning AIOS, Agents and the AIOS-Agent Ecosystem},
  author={Ge, Yingqiang and Ren, Yujie and Hua, Wenyue and Xu, Shuyuan and Tan, Juntao and Zhang, Yongfeng},
  journal={arXiv:2312.03815},
  year={2023}
}
```

> 本书编者补译　六篇文献依次讨论 AIOS 大模型智能体操作系统、将计算机用作 MCP 服务器的 LiteCUA、A-Mem 智能体记忆、Cerebrum 开发和分发平台、AIOS 语义文件系统，以及把大模型视作操作系统、智能体视作应用的生态设想。书目依次标注 COLM 2025、arXiv:2505.18829、arXiv:2502.12110、计算语言学协会美洲分会 2025 年会、第十三届国际学习表征会议和 arXiv:2312.03815。


## 🚀 参与贡献
参与方式见[贡献指南](https://github.com/agiresearch/AIOS/blob/main/docs/CONTRIBUTE.md)。如果想为代码库作贡献，随时欢迎[提交问题](https://github.com/agiresearch/AIOS/issues)或[发起拉取请求](https://github.com/agiresearch/AIOS/pulls)！

## 🌍 AIOS 贡献者
[![AIOS contributors](images/a15-017.svg)](https://github.com/agiresearch/AIOS/graphs/contributors)

## 致谢
我们借鉴了 [LiteLLM](https://docs.litellm.ai/docs/) 和 [OSWorld](https://os-world.github.io/) 两个项目的设计，并复用了其中的代码。

## 🤝 Discord 频道
欢迎加入我们的 [Discord 社区](https://discord.gg/B2HFxEgTJX)，提问、与同伴交流、了解或提议新功能，参与今后的开发！
