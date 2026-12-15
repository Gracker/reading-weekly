<div align="center">
  <img src="images/a72-007.svg" alt="OpenSandbox 标志" width="150" />

  <h1>OpenSandbox</h1>

<p align="center">
  <a href="https://github.com/alibaba/OpenSandbox">
    <img src="images/a72-006.svg" alt="GitHub 星标数" />
  </a>
  <a href="https://deepwiki.com/alibaba/OpenSandbox">
    <img src="https://deepwiki.com/badge.svg" alt="向 DeepWiki 提问" />
  </a>
  <a href="https://www.apache.org/licenses/LICENSE-2.0.html">
    <img src="images/a72-002.svg" alt="许可证" />
  </a>
  <a href="https://badge.fury.io/py/opensandbox">
    <img src="images/a72-004.svg" alt="PyPI 版本" />
  </a>
  <a href="https://badge.fury.io/js/@alibaba-group%2Fopensandbox">
    <img src="images/a72-001.svg" alt="npm 版本" />
  </a>
  <a href="https://github.com/alibaba/OpenSandbox/actions">
    <img src="images/a72-003.svg" alt="端到端测试状态" />
  </a>
</p>

  <hr />
</div>

[英文文档](https://open-sandbox.ai/) | [中文文档](https://open-sandbox.ai/zh/)

OpenSandbox 是面向 AI 应用的**通用沙箱平台**。它提供多语言 SDK、统一的沙箱 API 和 Docker、Kubernetes 两种运行时，可用于编程智能体、图形界面智能体、智能体评估、AI 代码执行和强化学习训练等场景。

## 功能

- **多语言 SDK**。提供 Python、Java/Kotlin、JavaScript/TypeScript、C#/.NET 等语言的沙箱 SDK，Go 版在规划中。
- **沙箱协议**。分别定义管理沙箱生命周期的 API 和在沙箱中执行任务的 API，方便扩展自定义沙箱运行时。
- **沙箱运行时**。内置生命周期管理，支持 Docker 和[高性能 Kubernetes 运行时](https://github.com/opensandbox-group/OpenSandbox/tree/291841ba7e58c12f5b5aa71db404b51bcd661bb4/kubernetes)，既能在本地运行，也能进行大规模分布式调度。
- **沙箱环境**。内置命令、文件系统和代码解释器的实现。示例涵盖编程智能体（如 Claude Code）、浏览器自动化（Chrome、Playwright）及桌面环境（VNC、VS Code）。
- **网络策略**。统一的[入口网关](https://github.com/opensandbox-group/OpenSandbox/tree/291841ba7e58c12f5b5aa71db404b51bcd661bb4/components/ingress)支持多种路由策略，每个沙箱还能单独设置[出站流量控制](https://github.com/opensandbox-group/OpenSandbox/tree/291841ba7e58c12f5b5aa71db404b51bcd661bb4/components/egress)。

## 示例

### 沙箱基本操作

环境要求

- Docker（本地执行必需）
- Python 3.10+（示例和本地运行时推荐使用）

#### 1. 安装并配置沙箱服务器

```bash
uv pip install opensandbox-server
opensandbox-server init-config ~/.sandbox.toml --example docker
```

> 如果习惯从源代码开始，仍可克隆仓库进行开发。启动服务器已经不需要这一步。
>
> ```bash
> git clone https://github.com/alibaba/OpenSandbox.git
> cd OpenSandbox/server
> uv sync
> cp example.config.toml ~/.sandbox.toml # Copy configuration file
> uv run python -m src.main # Start the service
> ```

#### 2. 启动沙箱服务器

```bash
opensandbox-server

# Show help
opensandbox-server -h
```

#### 3. 创建代码解释器并执行命令

安装代码解释器 SDK

```bash
uv pip install opensandbox-code-interpreter
```

创建沙箱并执行命令

```python
import asyncio
from datetime import timedelta

from code_interpreter import CodeInterpreter, SupportedLanguage
from opensandbox import Sandbox
from opensandbox.models import WriteEntry

async def main() -> None:
    # 1. Create a sandbox
    sandbox = await Sandbox.create(
        "opensandbox/code-interpreter:v1.0.1",
        entrypoint=["/opt/opensandbox/code-interpreter.sh"],
        env={"PYTHON_VERSION": "3.11"},
        timeout=timedelta(minutes=10),
    )

    async with sandbox:

        # 2. Execute a shell command
        execution = await sandbox.commands.run("echo 'Hello OpenSandbox!'")
        print(execution.logs.stdout[0].text)

        # 3. Write a file
        await sandbox.files.write_files([
            WriteEntry(path="/tmp/hello.txt", data="Hello World", mode=644)
        ])

        # 4. Read a file
        content = await sandbox.files.read_file("/tmp/hello.txt")
        print(f"Content: {content}") # Content: Hello World

        # 5. Create a code interpreter
        interpreter = await CodeInterpreter.create(sandbox)

        # 6. Execute Python code (single-run, pass language directly)
        result = await interpreter.codes.run(
              """
                  import sys
                  print(sys.version)
                  result = 2 + 2
                  result
              """,
              language=SupportedLanguage.PYTHON,
        )

        print(result.result[0].text) # 4
        print(result.logs.stdout[0].text) # 3.11.14

    # 7. Cleanup the sandbox
    await sandbox.kill()

if __name__ == "__main__":
    asyncio.run(main())
```

**本书编者补译 · 示例说明（AI 辅助）**

从源码启动的例子依次复制配置文件、启动服务。启动命令的 `-h` 选项显示帮助。Python 示例先创建沙箱，再执行一条 shell 命令，输出 `Hello OpenSandbox!`（译义为「你好，OpenSandbox！」）。接着写入并读回一个内容为 `Hello World`（「你好，世界」）的文件，创建代码解释器，在一次运行中直接指定 Python，打印版本并计算 2 + 2，最后清理沙箱。示例注释给出的结果是 4，标准输出中的版本是 3.11.14。


### 更多示例

OpenSandbox 提供了丰富的示例，展示在不同场景中怎样使用沙箱。所有示例代码都在 `examples/` 目录下。

#### 🎯 基础示例

- **[code-interpreter](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/code-interpreter/README.md)** - 在沙箱中走完代码解释器 SDK 的端到端流程。
- **[aio-sandbox](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/aio-sandbox/README.md)** - 用 OpenSandbox SDK 搭建一体化沙箱。
- **[agent-sandbox](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/agent-sandbox/README.md)** - 通过 [kubernetes-sigs/agent-sandbox](https://github.com/kubernetes-sigs/agent-sandbox) 在 Kubernetes 上运行 OpenSandbox。

#### 🤖 集成编程智能体

- **[claude-code](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/claude-code/README.md)** - 在 OpenSandbox 中运行 Claude Code。
- **[gemini-cli](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/gemini-cli/README.md)** - 在 OpenSandbox 中运行 Google Gemini CLI。
- **[codex-cli](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/codex-cli/README.md)** - 在 OpenSandbox 中运行 OpenAI Codex CLI。
- **[kimi-cli](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/kimi-cli/README.md)** - 在 OpenSandbox 中运行 Moonshot AI 的 [Kimi CLI](https://github.com/MoonshotAI/kimi-cli)。
- **[iflow-cli](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/iflow-cli/README.md)** - 在 OpenSandbox 中运行 iFLow CLI。
- **[langgraph](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/langgraph/README.md)** - 用 LangGraph 状态机工作流创建并运行沙箱任务，失败时可回退重试。
- **[google-adk](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/google-adk/README.md)** - Google ADK 智能体通过 OpenSandbox 工具读写文件、执行命令。
- **[openclaw](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/openclaw/README.md)** - 在沙箱内启动 OpenClaw Gateway。

#### 🌐 浏览器与桌面环境

- **[chrome](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/chrome/README.md)** - 通过 VNC 和 DevTools 访问无头 Chromium，进行自动化操作或调试。
- **[playwright](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/playwright/README.md)** - 用 Playwright 和无头 Chromium 抓取网页并做测试。
- **[desktop](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/desktop/README.md)** - 通过 VNC 访问沙箱里的完整桌面环境。
- **[vscode](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/vscode/README.md)** - 在沙箱中运行 code-server（网页版 VS Code）以便远程开发。

#### 🧠 机器学习与训练

- **[rl-training](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/rl-training/README.md)** - 在沙箱里用 DQN 训练 CartPole，保存检查点并输出摘要。

详情参见[示例](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/README.md)以及各示例目录中的 README 文件。

## 项目结构

| 目录 | 说明 |
|-----------|------------------------------------------------------------------|
| [`sdks/`](https://github.com/opensandbox-group/OpenSandbox/tree/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/) | 多语言 SDK（Python、Java/Kotlin、TypeScript/JavaScript、C#/.NET） |
| [`specs/`](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/specs/README.md) | OpenAPI 规范及生命周期规范 |
| [`server/`](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/server/README.md) | 用 Python FastAPI 实现的沙箱生命周期服务器 |
| [`kubernetes/`](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/kubernetes/README.md) | Kubernetes 部署与示例 |
| [`components/execd/`](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/components/execd/README.md) | 沙箱执行守护进程（命令与文件操作） |
| [`components/ingress/`](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/components/ingress/README.md) | 沙箱入站流量代理 |
| [`components/egress/`](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/components/egress/README.md) | 沙箱出站网络控制 |
| [`sandboxes/`](https://github.com/opensandbox-group/OpenSandbox/tree/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sandboxes/) | 沙箱运行时实现 |
| [`examples/`](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/examples/README.md) | 集成示例与使用场景 |
| [`oseps/`](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/oseps/README.md) | OpenSandbox 改进提案 |
| [`docs/`](https://github.com/opensandbox-group/OpenSandbox/tree/291841ba7e58c12f5b5aa71db404b51bcd661bb4/docs/) | 架构与设计文档 |
| [`tests/`](https://github.com/opensandbox-group/OpenSandbox/tree/291841ba7e58c12f5b5aa71db404b51bcd661bb4/tests/) | 跨组件端到端测试 |
| [`scripts/`](https://github.com/opensandbox-group/OpenSandbox/tree/291841ba7e58c12f5b5aa71db404b51bcd661bb4/scripts/) | 开发与维护脚本 |

详细架构见 [docs/architecture.md](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/docs/architecture.md)。

## 文档

- [docs/architecture.md](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/docs/architecture.md) – 整体架构与设计理念
- SDK
  - 沙箱基础 SDK ([Java/Kotlin SDK](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/sandbox/kotlin/README.md), [Python SDK](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/sandbox/python/README.md), [JavaScript/TypeScript SDK](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/sandbox/javascript/README.md), [C#/.NET SDK](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/sandbox/csharp/README.md)) - 包括沙箱生命周期、命令执行与文件操作。
  - 代码解释器 SDK ([Java/Kotlin SDK](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/code-interpreter/kotlin/README.md), [Python SDK](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/code-interpreter/python/README.md), [JavaScript/TypeScript SDK](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/code-interpreter/javascript/README.md), [C#/.NET SDK](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/sdks/code-interpreter/csharp/README.md)) - 代码解释器。
- [specs/README.md](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/specs/README.md) - 沙箱生命周期 API 和沙箱执行 API 的 OpenAPI 定义。
- [server/README.md](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/server/README.md) - 沙箱服务器的启动和配置，支持 Docker 和 Kubernetes 运行时。

## 许可证

本项目依据 [Apache 2.0 许可证](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/LICENSE)开源。

## 路线图

### SDK

- [ ] **Go SDK** - 用于管理沙箱生命周期、执行命令和操作文件的 Go 客户端 SDK。

### 沙箱运行时

- [ ] **持久化存储** - 为沙箱提供可挂载的持久化存储（见[提案 0003](https://github.com/opensandbox-group/OpenSandbox/blob/291841ba7e58c12f5b5aa71db404b51bcd661bb4/oseps/0003-volume-and-volumebinding-support.md)）。
- [ ] **入口多网络策略** - 为入口网关支持在多个 Kubernetes 集群中配置资源以及多种网络模式。
- [ ] **本地轻量级沙箱** - 为直接在个人电脑上运行的 AI 工具提供轻量级沙箱。

### 部署

- [ ] **Kubernetes Helm** - 提供用于部署所有组件的 Helm Chart。

## 联系与讨论

- 通过 GitHub Issues 报告错误、提出功能需求或讨论设计。
## 星标历史

[![星标历史曲线](images/a72-005.svg)](https://www.star-history.com/#alibaba/OpenSandbox&type=date&legend=top-left)

