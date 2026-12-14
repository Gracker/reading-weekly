# 编者说明与原图转写

以下按原文图序排列。方括号中的缺字标记和图面位置说明由编者添加。

公众号「程序猿DD」署名 DD，开头推荐 Shrivu Shankar 的《How I Use Every Claude Code Feature》。下文是中文译介，未单列译者。个人项目、团队习惯和偏好出自 Shankar。订阅语属于 Substack，加群及推荐阅读属于公众号。两段预格式文本与中文页相符。GHA 段的「PR1」对应英文原作脚注 1：当时团队要求 AI 发起的 PR 经两人批准。中文页没有展开脚注。

## 图 1

这是公众号的欢迎屏配图，首行星号表示图标。图片替代文字另提到 Max/Wang，不能据此给下文署名。

![同帧大图（1280 × 737）](images/01-source.jpeg)

```text
* Welcome to Claude Code

CLAUDE
CODE

Press Enter to continue

公众号 · 程序猿DD
```

## 图 2

英文作者的副项目截图显示已用 60k，消息占 40.4k；正文约 20k 的初始开销说的是工作仓库。逐项沿用界面显示值，不回算百分比。两项 MCP 工具分别占 611 和 682 个 token。截图下方是项目说明路径和斜杠命令统计，没有待补的脚本。存档右下另有「公众号 · 程序猿DD」。

![同帧大图（1158 × 720）](images/02-source.png)

```text
> /context
  └
      Context Usage
                           claude-sonnet-4-5-20250929 · 60k/200k tokens (30%)

                             System prompt: 2.5k tokens (1.2%)
                             System tools: 13.3k tokens (6.6%)
                             MCP tools: 1.3k tokens (0.6%)
                             Memory files: 2.2k tokens (1.1%)
                             Messages: 40.4k tokens (20.2%)
                             Free space: 140k (70.2%)

     MCP tools · /mcp
     └ mcp__ide__getDiagnostics (ide): 611 tokens
     └ mcp__ide__executeCode (ide): 682 tokens

     Memory files · /memory
     └ Project (/home/ubuntu/investment-99/CLAUDE.md): 2.2k tokens

     SlashCommand Tool · 0 commands
     └ Total: 864 tokens
```
