# agent-browser

面向 AI 智能体的无头浏览器自动化 CLI。提供高速的 Rust CLI，并支持回退到 Node.js 实现。

## 安装

### npm（推荐）

```bash
npm install -g agent-browser
agent-browser install  # Download Chromium
```

### 从源码安装

```bash
git clone https://github.com/vercel-labs/agent-browser
cd agent-browser
pnpm install
pnpm build
pnpm build:native   # Requires Rust (https://rustup.rs)
pnpm link --global  # Makes agent-browser available globally
agent-browser install
```

### Linux 依赖

在 Linux 上，安装系统依赖：

```bash
agent-browser install --with-deps
# or manually: npx playwright install-deps chromium
```

## 快速开始

```bash
agent-browser open example.com
agent-browser snapshot                    # Get accessibility tree with refs
agent-browser click @e2                   # Click by ref from snapshot
agent-browser fill @e3 "test@example.com" # Fill by ref
agent-browser get text @e1                # Get text by ref
agent-browser screenshot page.png
agent-browser close
```

### 传统选择器（同样支持）

```bash
agent-browser click "#submit"
agent-browser fill "#email" "test@example.com"
agent-browser find role button click --name "Submit"
```

## 命令

### 核心命令

```bash
agent-browser open <url>              # Navigate to URL (aliases: goto, navigate)
agent-browser click <sel>             # Click element
agent-browser dblclick <sel>          # Double-click element
agent-browser focus <sel>             # Focus element
agent-browser type <sel> <text>       # Type into element
agent-browser fill <sel> <text>       # Clear and fill
agent-browser press <key>             # Press key (Enter, Tab, Control+a) (alias: key)
agent-browser keydown <key>           # Hold key down
agent-browser keyup <key>             # Release key
agent-browser hover <sel>             # Hover element
agent-browser select <sel> <val>      # Select dropdown option
agent-browser check <sel>             # Check checkbox
agent-browser uncheck <sel>           # Uncheck checkbox
agent-browser scroll <dir> [px]       # Scroll (up/down/left/right)
agent-browser scrollintoview <sel>    # Scroll element into view (alias: scrollinto)
agent-browser drag <src> <tgt>        # Drag and drop
agent-browser upload <sel> <files>    # Upload files
agent-browser screenshot [path]       # Take screenshot (--full for full page)
agent-browser pdf <path>              # Save as PDF
agent-browser snapshot                # Accessibility tree with refs (best for AI)
agent-browser eval <js>               # Run JavaScript
agent-browser close                   # Close browser (aliases: quit, exit)
```

### 获取信息

```bash
agent-browser get text <sel>          # Get text content
agent-browser get html <sel>          # Get innerHTML
agent-browser get value <sel>         # Get input value
agent-browser get attr <sel> <attr>   # Get attribute
agent-browser get title               # Get page title
agent-browser get url                 # Get current URL
agent-browser get count <sel>         # Count matching elements
agent-browser get box <sel>           # Get bounding box
```

### 检查状态

```bash
agent-browser is visible <sel>        # Check if visible
agent-browser is enabled <sel>        # Check if enabled
agent-browser is checked <sel>        # Check if checked
```

### 查找元素（语义定位器）

```bash
agent-browser find role <role> <action> [value]       # By ARIA role
agent-browser find text <text> <action>               # By text content
agent-browser find label <label> <action> [value]     # By label
agent-browser find placeholder <ph> <action> [value]  # By placeholder
agent-browser find alt <text> <action>                # By alt text
agent-browser find title <text> <action>              # By title attr
agent-browser find testid <id> <action> [value]       # By data-testid
agent-browser find first <sel> <action> [value]       # First match
agent-browser find last <sel> <action> [value]        # Last match
agent-browser find nth <n> <sel> <action> [value]     # Nth match
```

**操作：** `click`、`fill`、`check`、`hover`、`text`

**示例：**
```bash
agent-browser find role button click --name "Submit"
agent-browser find text "Sign In" click
agent-browser find label "Email" fill "test@test.com"
agent-browser find first ".item" click
agent-browser find nth 2 "a" text
```

### 等待

```bash
agent-browser wait <selector>         # Wait for element to be visible
agent-browser wait <ms>               # Wait for time (milliseconds)
agent-browser wait --text "Welcome"   # Wait for text to appear
agent-browser wait --url "**/dash"    # Wait for URL pattern
agent-browser wait --load networkidle # Wait for load state
agent-browser wait --fn "window.ready === true"  # Wait for JS condition
```

**加载状态：** `load`、`domcontentloaded`、`networkidle`

### 鼠标控制

```bash
agent-browser mouse move <x> <y>      # Move mouse
agent-browser mouse down [button]     # Press button (left/right/middle)
agent-browser mouse up [button]       # Release button
agent-browser mouse wheel <dy> [dx]   # Scroll wheel
```

### 浏览器设置

```bash
agent-browser set viewport <w> <h>    # Set viewport size
agent-browser set device <name>       # Emulate device ("iPhone 14")
agent-browser set geo <lat> <lng>     # Set geolocation
agent-browser set offline [on|off]    # Toggle offline mode
agent-browser set headers <json>      # Extra HTTP headers
agent-browser set credentials <u> <p> # HTTP basic auth
agent-browser set media [dark|light]  # Emulate color scheme
```

### Cookie 与存储

```bash
agent-browser cookies                 # Get all cookies
agent-browser cookies set <name> <val> # Set cookie
agent-browser cookies clear           # Clear cookies

agent-browser storage local           # Get all localStorage
agent-browser storage local <key>     # Get specific key
agent-browser storage local set <k> <v>  # Set value
agent-browser storage local clear     # Clear all

agent-browser storage session         # Same for sessionStorage
```

### 网络

```bash
agent-browser network route <url>              # Intercept requests
agent-browser network route <url> --abort      # Block requests
agent-browser network route <url> --body <json>  # Mock response
agent-browser network unroute [url]            # Remove routes
agent-browser network requests                 # View tracked requests
agent-browser network requests --filter api    # Filter requests
```

### 标签页与窗口

```bash
agent-browser tab                     # List tabs
agent-browser tab new [url]           # New tab (optionally with URL)
agent-browser tab <n>                 # Switch to tab n
agent-browser tab close [n]           # Close tab
agent-browser window new              # New window
```

### 页面框架（iframe）

```bash
agent-browser frame <sel>             # Switch to iframe
agent-browser frame main              # Back to main frame
```

### 对话框

```bash
agent-browser dialog accept [text]    # Accept (with optional prompt text)
agent-browser dialog dismiss          # Dismiss
```

### 调试

```bash
agent-browser trace start [path]      # Start recording trace
agent-browser trace stop [path]       # Stop and save trace
agent-browser console                 # View console messages
agent-browser console --clear         # Clear console
agent-browser errors                  # View page errors
agent-browser errors --clear          # Clear errors
agent-browser highlight <sel>         # Highlight element
agent-browser state save <path>       # Save auth state
agent-browser state load <path>       # Load auth state
```

### 导航

```bash
agent-browser back                    # Go back
agent-browser forward                 # Go forward
agent-browser reload                  # Reload page
```

### 安装浏览器和依赖

```bash
agent-browser install                 # Download Chromium browser
agent-browser install --with-deps     # Also install system deps (Linux)
```

## 会话

运行多个相互隔离的浏览器实例：

```bash
# Different sessions
agent-browser --session agent1 open site-a.com
agent-browser --session agent2 open site-b.com

# Or via environment variable
AGENT_BROWSER_SESSION=agent1 agent-browser click "#btn"

# List active sessions
agent-browser session list
# Output:
# Active sessions:
# -> default
#    agent1

# Show current session
agent-browser session
```

每个会话都有独立的：
- 浏览器实例
- Cookie 与存储
- 导航历史
- 身份验证状态

## 快照选项

`snapshot` 命令支持通过过滤来减少输出量：

```bash
agent-browser snapshot                    # Full accessibility tree
agent-browser snapshot -i                 # Interactive elements only (buttons, inputs, links)
agent-browser snapshot -c                 # Compact (remove empty structural elements)
agent-browser snapshot -d 3               # Limit depth to 3 levels
agent-browser snapshot -s "#main"         # Scope to CSS selector
agent-browser snapshot -i -c -d 5         # Combine options
```

| 选项 | 说明 |
|--------|-------------|
| `-i, --interactive` | 仅显示可交互元素（按钮、链接、输入框） |
| `-c, --compact` | 移除空的结构元素 |
| `-d, --depth <n>` | 限制树的深度 |
| `-s, --selector <sel>` | 将范围限定为 CSS 选择器匹配的区域 |

## 选项

| 选项 | 说明 |
|--------|-------------|
| `--session <name>` | 使用隔离会话（也可通过环境变量 `AGENT_BROWSER_SESSION` 设置） |
| `--headers <json>` | 设置 HTTP 请求头，作用范围限定为该 URL 的源 |
| `--executable-path <path>` | 指定自定义浏览器可执行文件（也可通过环境变量 `AGENT_BROWSER_EXECUTABLE_PATH` 设置） |
| `--json` | 输出 JSON（供智能体使用） |
| `--full, -f` | 截取完整页面 |
| `--name, -n` | 定位器的名称筛选条件 |
| `--exact` | 精确匹配文本 |
| `--headed` | 显示浏览器窗口（非无头模式） |
| `--cdp <port>` | 通过 Chrome DevTools Protocol 连接 |
| `--debug` | 输出调试信息 |

## 选择器

### 元素引用（推荐用于 AI）

元素引用（ref）可根据快照确定性地选择元素：

```bash
# 1. Get snapshot with refs
agent-browser snapshot
# Output:
# - heading "Example Domain" [ref=e1] [level=1]
# - button "Submit" [ref=e2]
# - textbox "Email" [ref=e3]
# - link "Learn more" [ref=e4]

# 2. Use refs to interact
agent-browser click @e2                   # Click the button
agent-browser fill @e3 "test@example.com" # Fill the textbox
agent-browser get text @e1                # Get heading text
agent-browser hover @e4                   # Hover the link
```

**为什么使用元素引用？**
- **确定性**：引用指向快照中的确切元素
- **快速**：无需重新查询 DOM
- **对 AI 友好**：快照 + 元素引用的工作流程最适合 LLM

### CSS 选择器

```bash
agent-browser click "#id"
agent-browser click ".class"
agent-browser click "div > button"
```

### 文本与 XPath

```bash
agent-browser click "text=Submit"
agent-browser click "xpath=//button"
```

### 语义定位器

```bash
agent-browser find role button click --name "Submit"
agent-browser find label "Email" fill "test@test.com"
```

## 智能体模式

使用 `--json` 获取机器可读的输出：

```bash
agent-browser snapshot --json
# Returns: {"success":true,"data":{"snapshot":"...","refs":{"e1":{"role":"heading","name":"Title"},...}}}

agent-browser get text @e1 --json
agent-browser is visible @e2 --json
```

### 最佳 AI 工作流程

```bash
# 1. Navigate and get snapshot
agent-browser open example.com
agent-browser snapshot -i --json   # AI parses tree and refs

# 2. AI identifies target refs from snapshot
# 3. Execute actions using refs
agent-browser click @e2
agent-browser fill @e3 "input text"

# 4. Get new snapshot if page changed
agent-browser snapshot -i --json
```

## 有头模式

显示浏览器窗口以便调试：

```bash
agent-browser open example.com --headed
```

这会打开一个可见的浏览器窗口，不再以无头模式运行。

## 已通过身份验证的会话

使用 `--headers` 为特定源设置 HTTP 请求头，无需经过登录流程即可完成身份验证：

```bash
# Headers are scoped to api.example.com only
agent-browser open api.example.com --headers '{"Authorization": "Bearer <token>"}'

# Requests to api.example.com include the auth header
agent-browser snapshot -i --json
agent-browser click @e2

# Navigate to another domain - headers are NOT sent (safe!)
agent-browser open other-site.com
```

适用于以下场景：
- **跳过登录流程** - 通过请求头完成身份验证，无需操作界面
- **切换用户** - 使用不同的身份验证令牌启动新会话
- **API 测试** - 直接访问受保护的端点
- **安全性** - 请求头仅对指定源生效，不会泄露到其他域

要为多个源设置请求头，请在每条 `open` 命令中使用 `--headers`：

```bash
agent-browser open api.example.com --headers '{"Authorization": "Bearer token1"}'
agent-browser open api.acme.com --headers '{"Authorization": "Bearer token2"}'
```

要设置全局请求头（适用于所有域），请使用 `set headers`：

```bash
agent-browser set headers '{"X-Custom-Header": "value"}'
```

## 自定义浏览器可执行文件

使用自定义浏览器可执行文件替代随附的 Chromium。适用于以下场景：
- **Serverless 部署**：使用 `@sparticuz/chromium` 等轻量级 Chromium 构建版本（约 50 MB，随附版本约为 684 MB）
- **系统浏览器**：使用已安装的 Chrome/Chromium
- **自定义构建**：使用修改过的浏览器构建版本

### CLI 用法

```bash
# Via flag
agent-browser --executable-path /path/to/chromium open example.com

# Via environment variable
AGENT_BROWSER_EXECUTABLE_PATH=/path/to/chromium agent-browser open example.com
```

### Serverless 示例（Vercel/AWS Lambda）

```typescript
import chromium from '@sparticuz/chromium';
import { BrowserManager } from 'agent-browser';

export async function handler() {
  const browser = new BrowserManager();
  await browser.launch({
    executablePath: await chromium.executablePath(),
    headless: true,
  });
  // ... use browser
}
```

## CDP 模式

通过 Chrome DevTools Protocol 连接到现有浏览器：

```bash
# Connect to Electron app
agent-browser --cdp 9222 snapshot

# Connect to Chrome with remote debugging
# (Start Chrome with: google-chrome --remote-debugging-port=9222)
agent-browser --cdp 9222 open about:blank
```

这样便可控制：
- Electron 应用
- 启用了远程调试的 Chrome/Chromium 实例
- WebView2 应用
- 任何提供 CDP 端点的浏览器

## 架构

agent-browser 采用客户端—守护进程架构：

1. **Rust CLI**（快速的原生二进制程序）- 解析命令，与守护进程通信
2. **Node.js 守护进程** - 管理 Playwright 浏览器实例
3. **回退方案** - 原生二进制程序不可用时，直接使用 Node.js

守护进程会在执行第一条命令时自动启动，并在命令执行之间持续运行，以加快后续操作。

**浏览器引擎：** 默认使用 Chromium。守护进程还通过 Playwright 协议支持 Firefox 和 WebKit。

## 平台

| 平台 | 二进制程序 | 回退方案 |
|----------|--------|----------|
| macOS ARM64 | 原生 Rust | Node.js |
| macOS x64 | 原生 Rust | Node.js |
| Linux ARM64 | 原生 Rust | Node.js |
| Linux x64 | 原生 Rust | Node.js |
| Windows x64 | 原生 Rust | Node.js |

## 与 AI 智能体配合使用

### 直接告诉智能体

最简单的方法——直接告诉你的智能体使用它：

```
Use agent-browser to test the login flow. Run agent-browser --help to see available commands.
```

`--help` 的输出很全面，大多数智能体看过后就能弄清楚如何使用。

### AGENTS.md / CLAUDE.md

要获得更一致的结果，请将以下内容添加到项目或全局指令文件中：

```markdown
## Browser Automation

Use `agent-browser` for web automation. Run `agent-browser --help` for all commands.

Core workflow:
1. `agent-browser open <url>` - Navigate to page
2. `agent-browser snapshot -i` - Get interactive elements with refs (@e1, @e2)
3. `agent-browser click @e1` / `fill @e2 "text"` - Interact using refs
4. Re-snapshot after page changes
```

### Claude Code 技能

对于 Claude Code，[技能](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)可以提供更丰富的上下文：

```bash
cp -r node_modules/agent-browser/skills/agent-browser .claude/skills/
```

或下载：

```bash
mkdir -p .claude/skills/agent-browser
curl -o .claude/skills/agent-browser/SKILL.md \
  https://raw.githubusercontent.com/vercel-labs/agent-browser/main/skills/agent-browser/SKILL.md
```

## 许可证

Apache-2.0
