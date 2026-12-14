一个面向 [OpenClaw](https://openclaw.ai) AI agent 实例的实时看板与控制中心。用 Next.js、React 19 和 Tailwind CSS v4 构建。

> **TenacitOS** 直接运行在你的 OpenClaw 工作区里，从主机上直接读取 OpenClaw 的配置、agent、会话、记忆和日志。不需要额外的数据库或后端——OpenClaw 本身就是后端。

---

## 功能

- **📊 系统监控** — 实时 VPS 指标（CPU、内存、磁盘、网络）+ PM2/Docker 状态
- **🤖 Agent 看板** — 全部 agent 及其会话、token 用量、模型和活动状态
- **💰 成本追踪** — 基于 OpenClaw 会话（SQLite）的真实成本分析
- **⏰ Cron 管理器** — 可视化 cron 管理器，带周视图时间线、运行历史和手动触发
- **📋 活动流** — agent 动作的实时日志，带热力图和图表
- **🧠 记忆浏览器** — 浏览、搜索和编辑 agent 的记忆文件
- **📁 文件浏览器** — 浏览工作区文件，可预览并在浏览器内编辑
- **🔎 全局搜索** — 跨记忆文件和工作区文件的全文搜索
- **🔔 通知** — 实时通知中心，带未读角标
- **🏢 3D 办公室** — 可交互的 3D 办公室，每个 agent 一张桌子（React Three Fiber）
- **📺 终端** — 只读终端，用于安全的状态查看命令
- **🔐 鉴权** — 密码保护，带速率限制和安全 cookie

---

## 截图

**看板** — 活动概览、agent 状态和天气小组件

![看板](images/dashboard.jpg)

**会话历史** — 全部 OpenClaw 会话，含 token 用量和上下文跟踪

![会话](images/sessions.jpg)

**成本与分析** — 每日成本趋势和按 agent 拆分

![成本](images/costs.jpg)

**系统监控** — 实时 CPU、内存、磁盘和网络指标

![系统监控](images/system.jpg)

**3D 办公室** — 可交互的 3D 办公室，每个 agent 一个体素形象（React Three Fiber）

![3D 办公室](images/office3d.jpg)

---

## 环境要求

- **Node.js** 18+（在 v22 上测试）
- 同一台主机上已安装并运行 **[OpenClaw](https://openclaw.ai)**
- **PM2** 或 **systemd**（生产环境推荐）
- **Caddy** 或其他反向代理（生产环境用于 HTTPS）

---

## 工作原理

TenacitOS 直接从你的 OpenClaw 安装目录读取：

```
/root/.openclaw/              ← OPENCLAW_DIR (configurable)
├── openclaw.json             ← agents list, channels, models config
├── workspace/                ← main agent workspace (MEMORY.md, SOUL.md, etc.)
├── workspace-studio/         ← sub-agent workspaces
├── workspace-infra/
├── ...
└── workspace/mission-control/ ← TenacitOS lives here
```

应用通过 `OPENCLAW_DIR` 定位 `openclaw.json` 和所有工作区。**不需要手动配置 agent**——agent 会从 `openclaw.json` 自动发现。

（译注：上面目录树中各行的注释依次为：OPENCLAW_DIR，可配置；agent 列表、渠道、模型配置；主 agent 工作区（MEMORY.md、SOUL.md 等）；子 agent 工作区；TenacitOS 就放在这里。）

---

## 安装

### 1. 克隆到你的 OpenClaw 工作区

```bash
cd /root/.openclaw/workspace   # or your OPENCLAW_DIR/workspace
git clone https://github.com/carlosazaustre/tenacitOS.git mission-control
cd mission-control
npm install
```

### 2. 配置环境变量

```bash
cp .env.example .env.local
```

编辑 `.env.local`：

```env
# --- Auth (required) ---
# Strong password to log in to the dashboard
ADMIN_PASSWORD=your-secure-password-here

# Random secret used to sign the auth cookie
# Generate with: openssl rand -base64 32
AUTH_SECRET=your-random-32-char-secret-here

# --- OpenClaw paths (optional — defaults work for standard installs) ---
# OPENCLAW_DIR=/root/.openclaw

# --- Branding (customize for your instance) ---
NEXT_PUBLIC_AGENT_NAME=Mission Control
NEXT_PUBLIC_AGENT_EMOJI=🤖
NEXT_PUBLIC_AGENT_DESCRIPTION=Your AI co-pilot, powered by OpenClaw
NEXT_PUBLIC_AGENT_LOCATION=             # e.g. "Madrid, Spain"
NEXT_PUBLIC_BIRTH_DATE=                 # ISO date, e.g. "2026-01-01"
NEXT_PUBLIC_AGENT_AVATAR=               # path to image in /public, e.g. "/avatar.jpg"

NEXT_PUBLIC_OWNER_USERNAME=your-username
NEXT_PUBLIC_OWNER_EMAIL=your-email@example.com
NEXT_PUBLIC_TWITTER_HANDLE=@username
NEXT_PUBLIC_COMPANY_NAME=MISSION CONTROL, INC.
NEXT_PUBLIC_APP_TITLE=Mission Control
```

> **提示：** `OPENCLAW_DIR` 默认是 `/root/.openclaw`。如果你的 OpenClaw 装在别处，设置这个变量。

### 3. 初始化数据文件

```bash
cp data/cron-jobs.example.json data/cron-jobs.json
cp data/activities.example.json data/activities.json
cp data/notifications.example.json data/notifications.json
cp data/configured-skills.example.json data/configured-skills.json
cp data/tasks.example.json data/tasks.json
```

### 4. 生成密钥

```bash
# Auth secret
openssl rand -base64 32

# Password (or use a password manager)
openssl rand -base64 18
```

### 5. 运行

```bash
# Development
npm run dev
# → http://localhost:3000

# Production build
npm run build
npm start
```

在 `http://localhost:3000` 用你设置的 `ADMIN_PASSWORD` 登录。

---

## 生产部署

### PM2（推荐）

```bash
npm run build

pm2 start npm --name "mission-control" -- start
pm2 save
pm2 startup   # enable auto-restart on reboot
```

### systemd

创建 `/etc/systemd/system/mission-control.service`：

```ini
[Unit]
Description=TenacitOS — OpenClaw Mission Control
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/.openclaw/workspace/mission-control
ExecStart=/usr/bin/npm start
Restart=always
RestartSec=10
Environment=NODE_ENV=production

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable mission-control
sudo systemctl start mission-control
```

### 反向代理 — Caddy（HTTPS）

```caddy
mission-control.yourdomain.com {
    reverse_proxy localhost:3000
}
```

> 走 HTTPS 时，鉴权 cookie 会自动带上 `secure: true`。

---

## 配置

### Agent 品牌

所有个人数据都留在 `.env.local`（已 gitignore）里。`src/config/branding.ts` 从环境变量读取——**不要直接编辑它**写入你的个人数据。

### Agent 发现

启动时 agent 从 `openclaw.json` 自动发现。`/api/agents` 端点读取：

```json
{
  "agents": {
    "list": [
      { "id": "main", "name": "...", "workspace": "...", "model": {...} },
      { "id": "studio", "name": "...", "workspace": "..." }
    ]
  }
}
```

每个 agent 可以在 `openclaw.json` 里定义自己的外观：

```json
{
  "id": "studio",
  "name": "My Studio Agent",
  "ui": {
    "emoji": "🎬",
    "color": "#E91E63"
  }
}
```

### 3D 办公室 — agent 位置

3D 办公室为最多 6 个 agent 提供了默认位置。要为你自己的 agent 自定义位置、名称和颜色，编辑 `src/components/Office3D/agentsConfig.ts`：

```ts
export const AGENTS: AgentConfig[] = [
  {
    id: "main",       // must match workspace ID
    name: "...",      // display name (can also come from API)
    emoji: "🤖",
    position: [0, 0, 0],
    color: "#FFCC00",
    role: "Main Agent",
  },
  // add your sub-agents here
];
```

### 3D 形象模型

要添加自定义 3D 形象（Ready Player Me 的 GLB 格式），放到 `public/models/`：

```
public/models/
├── main.glb        ← main agent avatar
├── studio.glb      ← workspace-studio agent
└── infra.glb       ← workspace-infra agent
```

文件名必须与 agent `id` 一致。找不到文件时，会显示一个彩色球体作为兜底。  
完整说明见 `public/models/README.md`。

### 成本追踪

用量通过一个脚本从 OpenClaw 的 SQLite 数据库采集：

```bash
# Collect once
npx tsx scripts/collect-usage.ts

# Auto-collect every hour (adds a cron job)
./scripts/setup-cron.sh
```

细节见 [docs/COST-TRACKING.md](./docs/COST-TRACKING.md)。

---

## 项目结构

```
mission-control/
├── src/
│   ├── app/
│   │   ├── (dashboard)/      # Dashboard pages (protected)
│   │   ├── api/              # API routes
│   │   ├── login/            # Login page
│   │   └── office/           # 3D office (unprotected route)
│   ├── components/
│   │   ├── TenacitOS/        # OS-style UI shell (topbar, dock, status bar)
│   │   └── Office3D/         # React Three Fiber 3D office
│   ├── config/
│   │   └── branding.ts       # Branding constants (reads from env vars)
│   └── lib/                  # Utilities (pricing, queries, activity logger...)
├── data/                     # JSON data files (gitignored — use .example versions)
├── docs/                     # Extended documentation
├── public/
│   └── models/               # GLB avatar models (add your own)
├── scripts/                  # Setup and data collection scripts
├── .env.example              # Environment variable template
└── middleware.ts             # Auth guard for all routes
```

（译注：目录树注释依次为：受保护的看板页面；API 路由；登录页；3D 办公室，是不受保护的路由；OS 风格的界面外壳（顶栏、dock、状态栏）；React Three Fiber 3D 办公室；品牌常量，从环境变量读取；工具函数（定价、查询、活动日志等）；JSON 数据文件，已 gitignore，使用 .example 版本；扩展文档；GLB 形象模型，自行添加；安装与数据采集脚本；环境变量模板；所有路由的鉴权守卫。）

---

## 安全

- 所有路由（包括全部 `/api/*`）都需要鉴权——由 `src/middleware.ts` 处理
- `/api/auth/login` 和 `/api/health` 是仅有的公开端点
- 登录有速率限制：每个 IP **5 次失败 → 锁定 15 分钟**
- 鉴权 cookie 为 `httpOnly`、`sameSite: lax`，生产环境下带 `secure`
- 终端 API 使用严格的命令白名单——`env`、`curl`、`wget`、`node`、`python` 都被禁止
- **绝不要提交 `.env.local`**——里面是你的凭据

生成新的密钥：

```bash
openssl rand -base64 32   # AUTH_SECRET
openssl rand -base64 18   # ADMIN_PASSWORD
```

---

## 排障

**「Gateway not reachable」/ agent 数据缺失**

```bash
openclaw status
openclaw gateway start   # if not running
```

**「Database not found」（成本追踪）**

```bash
npx tsx scripts/collect-usage.ts
```

**拉取更新后构建报错**

```bash
rm -rf .next node_modules
npm install
npm run build
```

**脚本没有执行权限**

```bash
chmod +x scripts/*.sh
```

---

## 技术栈

| 层 | 技术 |
|---|---|
| 框架 | Next.js 15（App Router） |
| UI | React 19 + Tailwind CSS v4 |
| 3D | React Three Fiber + Drei |
| 图表 | Recharts |
| 图标 | Lucide React |
| 数据库 | SQLite（better-sqlite3） |
| 运行时 | Node.js 22 |

---

## 参与贡献

1. Fork 仓库
2. 创建功能分支（`git checkout -b feat/my-feature`）
3. **不要把个人数据写进提交**——使用 `.env.local` 和 `data/`（两者都已 gitignore）
4. 写清楚的提交信息
5. 发起 PR

更多细节见 [CONTRIBUTING.md](./CONTRIBUTING.md)。

---

## 许可证

MIT — 见 [LICENSE](./LICENSE)

---

## 链接

- [OpenClaw](https://openclaw.ai) — 这个看板为之而建的 AI agent 运行时
- [OpenClaw 文档](https://docs.openclaw.ai)
- [Discord 社区](https://discord.com/invite/clawd)
- [GitHub Issues](../../issues) — bug 报告和功能请求

---

## 原图文字转写（编者补充）

五张截图均为作者在公开仓库发布的产品界面，统一为深色主题，顶栏左侧是 TenacitOS v1.0 与龙虾图标，右侧是搜索框（Search... ⌘K）、通知铃、头像 C 和显示名 Carlos（即仓库作者本人公开展示的账号名）。左侧导航依次为 Dashboard、System、Files、Memory、Agents、Office、Activity、Cron、Sessions、Skills、Costs、Settings。底部状态栏依次为 CPU、RAM 3.4/15.62GB、DISK 27%、VPN、UFW、SVC: 1/4、Uptime: 3d 6h。

图 1（看板）：标题 Mission Control，副标题 Overview of Tenacitas agent activity。四张活动卡：Total Activities 16；Today 0；Successful 14；Errors 2。天气卡：MADRID，14:20，Saturday, 21 Feb，2°C，Clear sky，Feels -1°C，78%，5 km/h；三格预报 Today 17°/2°、Tmrw 18°/3°、Mon 19°/4°。Multi-Agent System 区块带 Open Office 按钮和 View all →；六张 agent 卡为 Mission Control、Profe、Infra、Studio、Social、LinkedIn Pro，模型均标 claude-sonnet-4-6，状态 Connected。状态栏 CPU 93%。

图 2（会话历史）：标题 Session History，副标题 All OpenClaw agent sessions — main, cron, sub-agents, and chats。四张卡：Total Sessions 11；Total Tokens 436k；Cron Runs 8；Models Used 3。标签页 All 11、Main 1、Cron 8、Sub-agents 1、Chats 1，另有 Filter sessions... 输入框。表头 SESSION、TOKENS / CTX、UPDATED。可见五行：Main Session（main）27k，14% ctx，about 1 hour ago；Cron Job（cron:fc5c50e3-…）94k，47% ctx，about 11 hours ago；Sub-agent（subagent:122bccdc-…）0，about 17 hours ago；Cron Job（cron:24f2c45b-…）30k，15% ctx，about 18 hours ago；Cron Job（cron:304e89ef-…）48k，24% ctx，about 18 hours ago。其余 6 行在截图外。状态栏 CPU 100%。

图 3（成本与分析）：标题 Costs & Analytics，副标题 Token usage and cost tracking across all agents。范围按钮 7 days / 30 days（选中）/ 90 days。四张卡：Today $0.00，较昨日 $0.80 下降 100.0%；This Month $0.80，较上月 $0.00 显示 Infinity%；Projected (EOM) $1.06，Based on current pace；Budget 1%，$0.80 / $100.00。左图 Daily Cost Trend，纵轴 0–0.8，图例 Cost ($)，提示框 02-20 Cost ($) : 0.8。右图 Cost by Agent，横轴 main、linkedin、academic、infra、social、freelance、studio，纵轴 0–0.6，main 最高、linkedin 次之。状态栏 CPU 88%。

图 4（系统监控）：标题 System Monitor，副标题 Real-time monitoring of server resources and services，Live 标记，时间 2:20:20 PM，标签页 Hardware（选中）/ Services。CPU：4 cores，94%，Load Average 3.76 / 4.50 / 4.70。RAM：3.4GB / 15.6GB，22%。Disk：53.0GB / 193.0GB，27%。Network：Live I/O，RX (in) 0.05 MB/s，TX (out) 0.05 MB/s。状态栏 CPU 94%。

图 5（3D 办公室）：低多边形俯视 3D 办公室，六张橙色桌子、显示器与六个方块形象。左上控制面板：The Office；Mode: Orbit；Mouse: Rotar vista；Scroll: Zoom；Click: Seleccionar；Switch to FPS Mode。悬浮标签可读出 Social、Studio，其余小字在当前分辨率下不可读。白板上写着 ROADMAP。右下图例：Estados — Working、Thinking、Idle、Error。
