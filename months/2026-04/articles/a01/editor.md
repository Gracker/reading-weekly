**编者说明（AI 辅助整理）**

原文为 X 推特长帖，正文为中文，无需中译。十一张配图已本地化，除封面外十张是 Codex App 对话窗口、终端和 GitHub 页面的截图，承担了正文没写出来的操作细节；下面按出现顺序转写要点，转写由 AI 读图完成，人眼复核过关键数字，截图里被窗口遮住的部分不补。

- 图 1：封面示意图，标有 `brew search codex-app`、`brew install codex-app`、`gh auth login 浏览器授权`、`gh repo clone 本地克隆`、`AI 协助 git commit & 提交代码`。
- 图 2：终端执行 `brew search codex` 和 `brew install codex-app`（Cask 版本 26.325.31654，187.7MB），安装到 /Applications/Codex.app，随后弹出 macOS「从互联网下载的 App」确认框。
- 图 3：GitHub 仓库页 aehyok/blog，Code 下拉菜单切到「GitHub CLI」标签，显示命令 `gh repo clone aehyok/blog`，旁边有「Work fast with our official CLI. Learn more」链接——正文说的「多了一个标签」指这里。
- 图 4：Codex 对话。作者贴 GitHub CLI 安装页链接问怎么装；Codex 发现本机没有 brew 和 gh，给出先装 Homebrew、再 `brew install gh`、`gh --version` 的命令，并提示装完用 `gh auth login` 登录。
- 图 5：作者说「homebrew 安装好了 继续安装gh」；Codex 回报 gh 2.89.0 已装到 /opt/homebrew/bin/gh，发布日期 2026-03-26。
- 图 6：Codex 检查后发现已经登录：GitHub 账号 aehyok，Git 协议 https，并列出 `gh repo view`、`gh repo clone`、`gh pr status`、`gh auth status` 等可用命令。截图里带作者本机 Git 用户名和邮箱，是作者自己发出的公开内容，本书未做处理。
- 图 7：作者让 Codex 切到 /Users/aehyok/Desktop/github，执行 `gh repo clone aehyok/blog` 克隆 main 分支；Codex 确认远端为 origin/main。
- 图 8：作者问仓库有什么更改；Codex 报告 README.md 删了 5 行（「国内大模型」一段：通义千问、文心一言、讯飞星火、通义听悟），无暂存、无未跟踪文件。
- 图 9：作者说「帮我提交代码并推送到github」；Codex 回报提交 `chore: update README`，哈希 14c0ba3，已推到 origin/main。
- 图 10：GitHub 页面上显示该提交 `chore: update README · 14c0ba3 · 12 minutes ago`。
- 图 11：Codex 列出 gh 的命令分类：auth、repo、pr、issue、release、workflow/run、gist、project、secret/variable、search、api、extension、browse、status。

正文有两处引用块只剩「Apr 10」「Mar 22」两个日期，是原帖里嵌入的另外两条帖子（系列第一篇、讲新建仓库的那篇）被剪藏工具丢掉内容后留下的空壳，本书无法补回，读者可到原帖查看。剪藏元数据标注发布于 2026-04-10，但按推文 ID 换算的发帖时间是北京时间 2026 年 4 月 15 日 10:22，前者应是嵌帖卡片上的日期，本书以推文 ID 为准。
