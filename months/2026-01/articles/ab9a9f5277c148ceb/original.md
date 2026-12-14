# Claude Code 2.1 发布：一口气更新了80多个功能特性



来源：https://mp.weixin.qq.com/s?__biz=Mzg2OTA1OTAxNA%3D%3D&mid=2247487828&idx=1&sn=034951b9b8e19a685149754b8d3c21cb

---

最近这一周我几乎都是每天10小时+的在疯狂用Claude Code，又找到了一些做产品的乐趣。尤其是昨天「小猫相册」app在AppStore上线后，我又收到不少反馈，已经在继续疯狂🤪改bug、修体验了。

![](images/01.png)


原图转写／中译（编者补充；对应 01.png）：

## 一、左侧导航栏

```text
App Store iPhone 专区

搜索

Today
游戏
App

类别
类别
摄影与录像
健康健美
效率
娱乐
动作
冒险
益智解谜
独立
```

其中顶部及部分导航项目旁有图标；顶部“专区”后有下拉箭头。

## 二、应用顶部信息

标题的可见换行如下：

```text
小猫相册 - 小红书「小猫补光灯」作者
「花叔」出品

把相机胶卷变回忆 - 小红书姐妹专属

仅适用于 iPhone
免费 · 专为 iPhone 设计

在这里查看：Mac App Store ↗
```

按钮右侧另有分享图标。

## 三、应用信息栏

按从左到右的列顺序：

```text
年龄
4+
岁
```

```text
类别
摄影与录像
```

```text
开发者
云飞 陈
```

```text
语言
JA
+ 5 种语言
```

```text
大小
16.5
MB
```

类别栏上方显示相机图标；开发者栏显示人物图标。

## 四、第一张宣传截图：照片回顾

```text
00:14
5G

夜深了
记得早点休息

年度回顾
记忆集

2,025

你用光影记录了
18,181 个瞬间

[年度卡片低对比小字不清]

查看回顾 ▶

月度回顾
横向滑动选月份，回顾当月照片故事

已生成

12月
1,896 张

11月
1,005 张

10月
1,362 张
```

说明：

- “年度回顾”“记忆集”位于粉色卡片顶部的小标签内，文字很小。
- “[年度卡片低对比小字不清]”一行对比度很低，辨读存在不确定性。
- 月份卡片下部被截断；底部还有不可完整读取的内容，**不作推断**。

## 五、第二张宣传截图：相册清理

```text
00:15
5G

整理助手

让相册更清爽
智能识别可清理的照片，释放存储空间

上次整理
2025年12月26日 23:59

可释放空间

215.43 GB

相当于 68483 张高清照片的空间

[统计标签不清] 11.81 GB / 总共 511.51 GB
9,363 条整理建议
占总空间 42.12%

一键智能整理

整理清单
```

底部另有一张列表卡片，只有上部可见：

```text
[底部截断；项目名称无法完整辨认]
165.6 GB
```

说明：空间卡片中“微信用量”这一小字标签分辨率较低，**可能辨读不准**；数字、单位与斜线如上可见。按钮左侧还有闪光形图标。

## 六、第三张宣传截图：年度统计

```text
00:14
5G

你的 2,025

1.8万
照片

1h51m
视频时长

175
自拍照

30城
足迹

本周拍摄

20
34
27
83
79
96

日
一
二
三
四
五
六

本周 339 张
↘ 51% vs 上周

整理建议
查看全部 >
```

说明：

- “本周拍摄”区域是紫色柱状图，数字位于各柱上方，星期标签在下方。
- 最右侧星期六位置有一小段横线，但未见可可靠读取的对应数值。
- 最下方“整理建议”区域的后续内容被截断。

## 七、第四张宣传截图：快门次数

```text
00:15
5G

2,025

你按下快门

18,069

次

你用镜头，记录了无数个珍贵瞬间
```

顶部左侧有分享图标，右侧有关闭“×”图标。最后一行接近图像底缘，后续内容不可见。



部分宣传预览细字、裁切与遮挡范围如上标记；不据另一张宣传截图补写本图。



然后，用着用着，突然发现Claude Code 已经跳到2.1版本了。

![](images/02.png)

### 原图 2 转写

以下文字来自终端截图，非网页提取的原生正文。

```text
Claude Code v2.1.1
Opus 4.5 · Claude Max
~/Documents/写作
> Try "edit app.js to..."
? for shortcuts
```

图中文字中译：Try “edit app.js to...” 为「试试『编辑 app.js，使其……』」；? for shortcuts 为「? 查看快捷键」。产品名、版本、模型和目录保持原样。

我去查了下，他们是昨天（1月7日）发布的2.1.0，今天又跟了个2.1.1小修复。2026年第一个大版本，这次更新的内容多得离谱，changelog里列了80多条改动，包括：

*
  30+项新功能（Skills热重载、语言设置、Vim操作扩展、MCP动态更新等）
*
  40+项bug修复（安全漏洞、中文输入、终端兼容性等）
*
  10+项性能和体验优化


![](images/03.png)

### 原图 3 转写

以下为截图中可见的更新日志条目，非完整 CHANGELOG。截图底部最后一条被截断，截断部分不补写。文件浏览器中的目录导航与提交栏不属于更新日志正文。

Changelog

2.1.0

- Added automatic skill hot-reload - skills created or modified in `~/.claude/skills` or `.claude/skills` are now immediately available without restarting the session
- Added support for running skills and slash commands in a forked sub-agent context using `context: fork` in skill frontmatter
- Added support for `agent` field in skills to specify agent type for execution
- Added `language` setting to configure Claude's response language (e.g., `language: "japanese"`)
- Changed `Shift+Enter` to work out of the box in iTerm2, WezTerm, Ghostty, and Kitty without modifying terminal configs
- Added `respectGitignore` support in `settings.json` for per-project control over @-mention file picker behavior
- Added `IS_DEMO` environment variable to hide email and organization from the UI, useful for streaming or recording sessions
- Fixed security issue where sensitive data (OAuth tokens, API keys, passwords) could be exposed in debug logs
- Fixed files and skills not being properly discovered when resuming sessions with `-c` or `--resume`
- Fixed pasted content being lost when replaying prompts from history using up arrow or Ctrl+R search
- Fixed Esc key with queued prompts to only move them to input without canceling the running task
- Reduced permission prompts for complex bash commands
- Fixed command search to prioritize exact and prefix matches on command names over fuzzy matches in descriptions
- Fixed PreToolUse hooks to allow `updatedInput` when returning `ask` permission decision, enabling hooks to act as middleware while still requesting user consent
- Fixed plugin path resolution for file-based marketplace sources
- Fixed LSP tool being incorrectly enabled when no LSP servers were configured
- Fixed background tasks failing with "git repository not found" error for repositories with dots in their names
- Fixed Claude in Chrome support for WSL environments
- Fixed Windows native installer silently failing when executable creation fails
- Improved CLI help output to display options and subcommands in alphabetical order for easier navigation
- Added wildcard pattern matching for Bash tool permissions using `*` at any position in rules (e.g., `Bash(npm *)`, `Bash(* install)`, `Bash(git * main)`)
- Added unified Ctrl+B backgrounding for both bash commands and agents - pressing Ctrl+B now backgrounds all running foreground

最后一条到此为止，图片中后续文字不可见。

原图 3 文字中译（编者补充）：

```text
更新日志

2.1.0

• 新增技能自动热重载——在 ~/.claude/skills 或 .claude/skills 中创建或修改的技能现在会立即可用，
  无需重启会话
• 新增支持：通过技能前置元数据中的 context: fork，在分叉的子智能体上下文中运行技能和斜杠命令
• 新增对技能中 agent 字段的支持，用于指定执行所使用的智能体类型
• 新增 language 设置，用于配置 Claude 的回复语言（例如 language: "japanese"）
• 更改了 Shift+Enter，使其无需修改终端配置即可在 iTerm2、WezTerm、Ghostty 和 Kitty 中直接使用
• 在 settings.json 中新增 respectGitignore 支持，可按项目控制 @ 提及文件选择器的行为
• 新增 IS_DEMO 环境变量，用于在界面中隐藏电子邮件和组织信息，适合直播或录制会话
• 修复了敏感数据（OAuth 令牌、API 密钥、密码）可能暴露在调试日志中的安全问题
• 修复了使用 -c 或 --resume 恢复会话时，文件和技能未被正确发现的问题
• 修复了使用向上箭头或 Ctrl+R 搜索从历史记录重放提示时，粘贴内容丢失的问题
• 修复了存在排队提示时 Esc 键的行为，使其只将提示移到输入区，而不取消正在运行的任务
• 减少了复杂 bash 命令的权限提示
• 修复了命令搜索，使其优先采用命令名称的精确匹配和前缀匹配，而不是描述中的模糊匹配
• 修复了 PreToolUse 钩子，使其在返回 ask 权限决定时允许提供 updatedInput，让钩子能够充当中间件，
  同时仍请求用户同意
• 修复了基于文件的市场来源的插件路径解析
• 修复了未配置任何 LSP 服务器时，LSP 工具仍被错误启用的问题
• 修复了名称中含有点号的仓库，其后台任务因 "git repository not found"（“未找到 git 仓库”）错误而失败的问题
• 修复了 WSL 环境中的 Claude in Chrome 支持
• 修复了 Windows 原生安装程序在创建可执行文件失败时静默失败的问题
• 改进了 CLI 帮助输出，按字母顺序显示选项和子命令，便于查找
• 为 Bash 工具权限新增通配符模式匹配，支持在规则中的任意位置使用 *（例如 Bash(npm *)、Bash(* install)、
  Bash(git * main)）
• 为 bash 命令和智能体新增统一的 Ctrl+B 后台运行操作——按下 Ctrl+B 现在会将所有正在运行的前台
```


我帮你筛了一遍，挑出最值得关注的。

## 最值得关注的3个新功能

### 1. Skills自动热重载

这个功能我等了挺久的。

之前的痛点是：你改了~/.claude/skills或.claude/skills里的skill文件，必须重启Claude Code才能生效。调试一个skill可能要重启十几次，体验很差。

现在不用了。改完skill，立刻生效，不用重启。

这对于正在搭建自己工作流的人来说是个大提升。举个例子，你在写一个代码审查的skill，想调整审查规则的措辞，以前的流程是：改文件→退出Claude Code→重新启动→测试→发现不对→再改→再重启......现在直接改完就能测，迭代速度快了不是一点半点。

另外这次还新增了几个skill相关的功能：

*
  context: fork：让skill在隔离的上下文中运行，不会污染主对话
*
  hooks支持：skill现在可以配置PreToolUse、PostToolUse、Stop这些hooks
*
  YAML列表格式：allowed-tools字段支持更清晰的YAML列表写法

如果你还没开始用Skills，我建议趁这次更新试试。官方的skills仓库有不少现成的例子可以参考：https://github.com/anthropics/skills

### 2. 可以设置Claude的回复语言了

新增了language配置项，比如设置成"japanese"，Claude就会用日语回复你。

这个功能看起来简单，但对于非英语母语的开发者挺实用的。之前想让Claude用中文回复，得经常在prompt里提醒"请用中文回复"，或者在CLAUDE.md里写上语言要求。现在直接配置一次就行，一劳永逸。

配置方法：在settings.json里加上language字段即可，比如：


        {
          "language": "chinese"
        }


设置后，Claude的回复会用中文。对于需要写中文注释或者给中文团队用的项目，这个配置很方便。

### 3. 自动续写，不再报token limit错误

以前Claude写到一半，如果触发了output token limit，就会直接报错停下来。你得手动输入"继续"或者"请接着写"让它继续。

现在改成了自动续写。触发limit后，Claude会自己接着写，不需要你干预。

这个改动看起来很小，但体验提升明显。尤其是这几个场景：

*
  让Claude写长文档（比如README、技术设计文档）
*
  做大范围代码重构
*
  生成大量测试用例
*
  批量处理文件

以前这些场景经常写到一半断掉，你得盯着屏幕等。现在可以放心让它跑，回来看结果就行。

顺带一提，subagent（子任务）也有类似的改进：权限被拒绝后会自动尝试其他方案，而不是直接停下来报错。这让长时间运行的任务更可靠了。

## 小改进，但很实用

### Shift+Enter多终端开箱即用

之前想在输入框里换行，不同终端的支持情况不一样，有的要配置。

现在iTerm2、WezTerm、Ghostty、Kitty这几个终端都开箱即用了。按Shift+Enter就能换行，不用折腾配置。

### 斜杠命令任意位置触发

以前斜杠命令只有在行首输入/才会触发自动补全。

现在任意位置输入/都能触发。比如你打字打到一半，想插入一个命令，直接打/就能补全，不用删掉前面的内容。这个太实用了

### 新增/plan快捷命令

想进入plan模式？直接在prompt里加/plan就行，不用再去菜单里找了（不过我咋记得这特么早就有了）

### 通配符Bash权限

现在可以用通配符来配置Bash权限了，比如：

*
  Bash(npm \*) - 允许所有npm命令
*
  Bash(git \* main) - 允许所有针对main分支的git命令

比之前一个个配置方便多了。

## MCP动态更新

这个功能偏进阶，但如果你在用MCP服务器，值得了解一下。

之前MCP服务器的工具列表是启动时加载的，运行过程中不能变。现在支持了list_changed通知，MCP服务器可以动态添加、删除、修改工具。

实际用处：

*
  你可以写一个MCP服务器，根据当前项目类型动态暴露不同的工具
*
  或者根据用户权限动态调整可用工具
*
  甚至可以实现"插件热插拔"的效果

这个改动让MCP的玩法更灵活了。如果你在做自定义工具链，可以研究一下。

## 安全提醒：敏感信息泄露修复

这个要单独说一下，因为涉及安全问题。

之前的版本有个bug：OAuth tokens、API keys、密码这些敏感信息会出现在debug日志里。

如果你之前开启过debug模式，或者把debug日志分享给别人帮忙排查问题，建议检查一下有没有泄露风险。

这个版本已经修复了，敏感信息会被过滤掉。但历史日志如果还留着，建议清理一下。

## Vim用户的福音

> 什么是Vim模式？Vim是一款经典的文本编辑器，特点是纯键盘操作，不用鼠标。很多程序员习惯了Vim的快捷键（比如用h/j/k/l移动光标，用dd删除整行），在其他工具里也想用同样的操作方式。Claude Code支持Vim模式，让这些用户可以用熟悉的方式编辑输入内容。
>
> 如果你不用Vim，这部分可以跳过。

这次Vim模式的更新挺多的，Anthropic显然是听到了社区的反馈。

新增的操作：

快捷键

功能

; 和 ,

重复f/F/t/T跳转

y操作符

复制，支持yy整行、Y到行尾

p / P

粘贴（光标后/光标前）

\>\> / \<\<

缩进/取消缩进

J

合并当前行和下一行

新增的文本对象：

终于支持iw（inner word）、aw（a word）这些了。完整列表：

*
  iw, aw, iW, aW - 单词
*
  i", a", i', a' - 引号内容
*
  i(, a(, i\[, a\[, i{, a{ - 括号内容

现在可以ciw（删除单词并进入插入模式）、yi"（复制引号内的内容）这些操作了。

几个实用场景：

*
  想快速改掉一个变量名？ciw删除当前单词并进入插入模式，直接打新名字
*
  想复制引号里的字符串？yi"搞定
*
  想把两行合并成一行？J
*
  想批量缩进代码块？\>\>或者visual模式选中后\>

之前这些操作在Claude Code里都做不了，只能用基础的hjkl移动。现在终于补上了。

## 还有一些bug修复

挑几个比较影响体验的：

中文用户相关：

*
  修复了中日韩字符输入时多余空行的问题------之前在多行输入框里打中文，经常会莫名其妙多出空行，现在好了

稳定性相关：

*
  修复了LSP启动时的竞争条件------之前偶尔会报"no server available"，尤其是刚启动的时候
*
  修复了大文件粘贴失败的问题------之前粘贴大图片会报"Image was too large"错误
*
  修复了git diff解析的内存泄漏------长对话不再越来越卡，这个改进对于跑长任务的用户很重要

终端兼容性：

*
  修复了Ghostty、iTerm2、Kitty、WezTerm的键盘模式问题------退出Claude Code后终端不会出现奇怪的输入问题了
*
  修复了这些终端下Alt+B和Alt+F不工作的问题------现在可以正常用Alt键做单词跳转了

## 我的升级建议

建议升级。这个版本的改动都是正向的，没有什么breaking change会影响你的工作流。

有个小变化：进入plan模式不再需要权限确认了，可以直接进入。

升级命令：


        npm update -g @anthropic-ai/claude-code


升完可以用claude --version确认版本号，应该显示2.1.1。

特别推荐升级的人：

*
  正在搭建Skills工作流的------热重载太香了，开发效率翻倍
*
  Vim重度用户------操作更完整了，不用再忍受残缺的vim模式
*
  中文用户------输入bug修复了，体验会好很多
*
  跑长任务的用户------内存泄漏修复+自动续写，稳定性提升明显

## 写在最后

从这次更新能看出Anthropic的产品思路：Claude Code要做的是一个完整的开发环境，而不只是一个AI助手。

Vim模式越来越完整、终端兼容性越做越好、Skills和MCP生态在持续建设......这些都指向同一个方向：让开发者可以把Claude Code当作主力开发工具，而不是偶尔调用的辅助工具。

和Cursor、Windsurf这些走"IDE插件"路线的产品相比，Claude Code选择了更重的路线。好不好用，还得看后续迭代。

*** ** * ** ***

以上就是Claude Code 2.1的核心更新。完整changelog可以到GitHub仓库查看：https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md

以及，如果你想试试我的小猫相册的话，欢迎到AppStore搜索体验，然后给我反馈～

虽然1.0版本还不够完美，但...我相信你会获得些「哇哦，还能这么干么」的小惊喜！

已经下载的朋友也可以期待下我这周末会更新的1.2版本，真的挺nb的。

![](images/04.png)


原图转写／中译（编者补充；对应 04.png）：

## 全部可辨识文字转录

### 1. 顶部状态栏

```text
23:33
```

另有蜂窝信号、Wi-Fi、充电中的电池图标，无可辨识文字。

### 2. 应用信息

```text
小猫相册 - 小红书「小猫
补光灯」作者「花叔」…
把相机胶卷变回忆 - 小红书姐妹…
打开
```

名称及简介末尾的省略号为界面本身所显示，后续内容不可见。

### 3. 应用属性栏

从左至右四列：

```text
年龄
4+
岁
```

```text
类别
摄影与录像
```

```text
开发者
云飞 陈
```

```text
语言
JA
+ 5 种语言
```

类别栏有相机图标；开发者栏有个人资料图标。

### 4. 左侧宣传截图

#### 内嵌手机状态栏

```text
00:14
5G
```

状态栏另有床形图标、信号及充电电池图标。灵动岛内的小图标带有极小文字，**无法可靠辨认**。

#### 页面正文

```text
夜深了
记得早点休息
```

粉色年度回顾卡片：

```text
年度回顾
已生成
2,025

你用光影记录了
18,181 个瞬间

上次生成: 18 分钟前
查看回顾
```

“查看回顾”右侧有播放三角形图标。

下方月度回顾区域：

```text
月度回顾
已生成
横向滑动选择月份，回顾当月照片故事
```

三张月份卡片，从左到右：

```text
12月
1,896 张
已生成
```

```text
11月
1,005 张
已生成
```

```text
10月
1,362 张
```

卡片下方：

```text
2025 年12月
1,896 张照片
```

截图底部在浮动导航栏之后仍可辨识的应用内标签：

```text
回忆
整理
我的
```

其余被导航栏遮挡的内容无法可靠转录。

### 5. 右侧宣传截图

此截图右侧超出整幅图像边界，以下保留可见部分，不补全。

#### 内嵌手机状态栏

```text
00:15
```

另有床形图标及灵动岛；灵动岛内小图标文字**不清晰**。

#### 页面标题及说明

```text
整理助手
让相册更清爽
智能识别可清理的照片，释放存储空[右侧裁切]
```

上次整理信息：

```text
上次整理
2025年12月26日 23:59[右侧裁切]
```

绿色空间清理卡片：

```text
可释放空间
215.43 G[右侧裁切]
相当于 68483 张高清照片的[右侧裁切]
当前可用 11.81 GB / 总共 511.51[右侧裁切]
9,363 条整理建议
一键智能[右侧裁切]
```

其中“一键智能”位于白色按钮内，左侧带闪光图标。不能根据可见的 `G` 推断完整单位。

下方列表：

```text
整理清单
选最好看
构图相似的照片，建议保留[右侧裁切]
```

下一行部分被导航栏遮挡，只能可靠辨识：

```text
翻[后续遮挡／不清晰]
```

其说明文字也被遮挡，无法完整、可靠转录。

底部可辨识的应用内标签：

```text
回忆
整理
```

### 6. App Store 底部浮动导航

```text
Today
游戏
App
```

右侧单独圆形按钮为放大镜搜索图标，无文字。



部分宣传预览细字、裁切与遮挡范围如上标记；不据另一张宣传截图补写本图。


