# DeepSeek Harness 开发者预览：一切皆插件

DeepSeek Harness 开发者预览

## 一切皆插件

DeepSeek Harness 现面向全球的 agent harness 开发者开放开发者预览——源码一并开放。

每项能力都是一个插件，可以替换或重新组合：模型、工具、技能、会话、沙箱、存储、循环、调度，以及 UI。

[在 GitHub 查看](https://github.com/deepseek-ai/deepseek-harness) · [开发者文档](https://deepseek-harness.github.io/deepseek-harness/en/guide/quickstart) · [社区插件](https://github.com/topics/dsh-plugin)

**快速开始**

```
$ npx @deepseek-ai/dsh web
```

**从源码安装**

```
$ git clone https://github.com/deepseek-ai/deepseek-harness
```

**Agent = 模型 + Harness**

## Harness 让 agent 在真实环境中持续工作

模型是 agent 的灵魂。

Harness 让 agent 能理解自己的环境、使用工具，并在真实环境中持续工作。

### Cordis 内核

Cordis 内核负责插件的挂载、卸载与依赖管理。agent 的各项能力都住在插件里。

### 能力即插件

插件提供 agent 的全部能力，包括模型、工具、技能、会话、沙箱、存储、循环、调度与 UI。Cordis 的服务与事件让这些插件协同工作。

### 用配置来组合

开发者可以在配置里选择、替换或扩展任意能力，而不必修改 DeepSeek Harness 的源码。

## 设计思路：一切皆插件，每次运行皆可追溯

### 一切皆插件

DeepSeek Harness 构建在 [Cordis](https://github.com/cordiverse/cordis) 的插件系统之上。插件提供 agent 的全部能力，包括模型、工具、技能、会话、沙箱、存储、循环、调度与 UI。Cordis 的服务与事件让这些插件协同工作。开发者可以在配置里选择、替换或扩展任意能力，而不必修改 DeepSeek Harness 的源码。

### 每次运行皆可追溯

模型看到的一切都记录在只追加的会话日志中：系统提示词、推理、工具调用与结果、子 agent 调度，以及每一次上下文注入。在 Trajectory 视图里，你可以按来源检查这些记录。恢复、分叉、搜索与重放都作用于同一条事件流。

![DeepSeek Harness 设置页，显示已安装插件及其状态](articles/a51/images/a51-001.png)

![从单条会话日志重建完整运行轨迹](articles/a51/images/a51-002.png)

### 多种运行模式

Standard 模式包含全部工具集。Code 模式用模型生成的代码来编排多轮工具调用。Minimal 模式只保留一个 shell 工具和一个文件编辑器，用于在最小环境中评测模型。Creator 模式让你检查当前运行时、在内存中测试 Cordis 插件，并把它们组合成新模式。

**Standard 模式**

完整的 coding agent，具备文件编辑、shell、文件与网页搜索、技能、规划、目标、子 agent 与工作流。

**Code 模式**

具备 Standard 模式的全部能力，工具通过 Code Mode SDK 暴露，模型可以在一个 TypeScript 程序里组合多步操作。

**Minimal 模式**

只有两个工具的 coding agent：持久化的 bash 与 str\_replace\_editor。

**Creator 模式**

为创建自定义 agent 预设而设计，具备 Standard 模式的全部能力，外加运行时检查、插件实验与预设编写指引。

## 定制你的 DeepSeek Harness

（原页此处为内嵌演示视频：<https://www.deepseek.com/harness/videos/demo.mp4>，未随剪藏保存，此处未本地化。）

## 开始使用：立即试用或从源码安装

### 快速开始

安装 Node.js，然后用 npx 启动 Web UI。

```
$ npx @deepseek-ai/dsh web
```

### 从源码安装

克隆完整源码，并按仓库中的说明完成安装。

```
$ git clone https://github.com/deepseek-ai/deepseek-harness
```

## 加入 DSH 插件生态

DeepSeek Harness 仍处于开发者预览阶段，仍在接受构建 agent harness 的开发者的测试。其核心插件与 API 会继续演进。我们期待与全球开发者一起，用可复用、可组合的开源基础设施去探索智能的边界。

[在 GitHub 查看](https://github.com/deepseek-ai/deepseek-harness) · [开发者文档](https://deepseek-harness.github.io/deepseek-harness/en/guide/quickstart) · [社区插件](https://github.com/topics/dsh-plugin)
