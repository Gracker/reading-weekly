# 编者说明

## 来源与版本

- 原文为 ZhiJun Blog（blog.chensoul.cc，现跳转至 blog.zhijun.io）2026 年 4 月 8 日发布的文章。RSS 存档有全文，本包按网页正文区重新提取以获得原图。
- 全文由脚本从网页正文区提取，未改动作者文字与命令。

## AI 辅助范围

- 本篇为中文源，无译文。两张截图由本书编者借助 AI 读图转写（见下文）；登录页截图中的英文界面文字附中译。
- 篇首总结由本书编者（AI 辅助）撰写。

## 原文说明

- 文中多处用户的提问在原文里就是普通段落而非代码块（如「根据以上经验和技巧，下面我给你另一个 spec 项目 OpenSpec……」起的五段），按原样保留。
- 附录的步骤编号在原文中每一步都重新从 1 起计（网页里是多个单项有序列表），Markdown 按原样保留为 `1.`。
- 文中的安装、迁移与 sed 命令均未执行。

## 图中信息转写

### 图 1（`img_001.webp`）：Claude Code 生成的登录页

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
Welcome Back
Sign in to continue to your account

Email or Username
Enter your email or username

Password
Enter your password

Remember me
Forgot password?

Sign In

Don't have an account? Sign up
```

中译：

Welcome Back / Sign in to continue to your account（欢迎回来，登录以继续进入你的账户）；Email or Username（邮箱或用户名）/ Enter your email or username；Password（密码）/ Enter your password；Remember me（记住我）/ Forgot password?（忘记密码？）；Sign In（登录）；Don't have an account? Sign up（没有账户？注册）。

### 图 2（`img_002.webp`）：Telegram 中与「OpenClaw 助理」的对话截图

AI 读图转写（归档转写，按原图核对；`[unclear]` 为原图中不可辨认处）：

```
OpenClaw 助理
bot

阅读 spec-kit 官方文档，并为 Claude Code 配置 spec-kit 工作流，然后让
Claude Code 使用 spec-kit 开发一个拟物风格的 Todo List 应用
10:21

我先看 spec-kit 官方文档和本机环境，然后把 Claude Code 的 spec-kit 工
作流配好，再让它按这个流程去做拟物风格 Todo List。
10:22

我已经把官方工作流梳出来了。下一步我先把 specify CLI 装好、初始化
一个新项目，并让 Claude Code 按 /speckit.constitution →
/speckit.specify → /speckit.plan → /speckit.tasks -
> /speckit.implement 这条链路去做。
10:22

本机没有 uv/uvx，而 spec-kit 官方推荐靠它来装 specify。我先补这个
依赖，再继续。
10:22

spec-kit 已经装好并初始化到 todo-list-speckit 里了。现在我让
Claude Code 按 spec-kit 官方流程跑完整链路来做这个应用。
10:23

Claude Code 已经吃到 /speckit.* 流程了，现在在实现阶段里。我先让
它继续跑一会儿，再检查产物和预览。
10:23

它还在写 spec 产物，暂时没卡在确认上。我再给它一点时间，然后直接检
查工作目录里的 spec 文件和实现文件。
10:24

它已经把 constitution 写出来了，说明 spec-kit 流程确实在往前跑。下一
步我继续盯到实现产物出来。
10:25

刚才那轮只把 constitution 跑完了，后面的 /speckit.* 没完整走完。
我改成一步一步驱动 Claude Code，把 spec-kit 流程拆开顺序执行，这样
更稳。
10:28

Claude Code 已经进入 /speckit.specify 阶段。我继续等它把 spec
产物写完，再推进 /speckit.plan 和实现。
10:28
```
