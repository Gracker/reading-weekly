**编者说明**

这是 @yibie 对 Addy Osmani 英文长文《My LLM coding workflow going into 2026》的中文译介。原博客在 addyosmani.com，帖内给的是短链 https://t.co/Q94EUVUdjL。本包只收这条 X 中文帖，没有另取英文博客；正文里的「我」、做法和判断都属于 Osmani。

- 来源本身是中文译介，不另做中译，引号沿用原帖的半角。
- 帖末的链接预览卡与图内文字转写由归档编者补入，不是作者正文，列在下面。
- 「Claude Code 约 90% 的代码是它自己写的」是 Osmani 转述 Anthropic 内部的情况，帖内没有给出处。
- Claude Skills、Chrome DevTools MCP、Conductor、Gemini 都是他当时的个人用法，没有附实测数据。

## 文末链接预览

My LLM coding workflow going into 2026 | AddyOsmani.com

预览中译：迈入 2026 年，我如何用大语言模型编程｜AddyOsmani.com

> AI coding assistants became game-changers this year, but harnessing them effectively takes skill and structure. Here's my workflow for planning, coding, and ...

「今年，AI 编程助手改变了开发方式，但要用好它们，需要技巧和一套有条理的方法。下面是我用来规划、编程和……的工作流程。」（卡片描述到此截断）

![文末短链预览卡：四个开发循环，以及各环节的 AI 介入点](images/preview.jpg)

### 预览卡图中文字转写与中译

**WHERE CAN AI IMPROVE DX?**（AI 能在哪些环节改善开发者体验？）

- Design Loop（设计循环）：Design（设计）、Deliberate（权衡）、Plan（规划）、Observe（观察）、Analyze（分析）。左侧从设计到权衡再到规划，观察指向分析。Chatbot for SWEs（面向软件工程师的聊天助手）标在设计处，AI Auto-triage（AI 自动分流）标在规划与思考之间。
- Inner Loop（开发内循环）：Think（思考）、Code（编码）、Build（构建）、Test（测试）。图中分别标出 AI refactorings & maintenance（AI 重构与维护）、Code completion & intent-to-code（代码补全与根据意图生成代码）、AI-assisted debug & auto-error-fixes（AI 辅助调试与自动修复错误）、Automated testing（自动化测试）。
- Submit Loop（提交循环）：Lint（静态检查）、PreSubmit（提交前检查）、Code Review（代码审查）、Submit（提交）。审查处标有 AI-assisted code review（AI 辅助代码审查）。
- Outer Loop（外循环）：Postsubmit（提交后检查）指向 Staging（预发布环境），再到 Canary（金丝雀发布，即先向小部分用户发布）、Production（生产环境）。生产环境中从上到下依次是 Experiment（实验）、Flag Flip（切换功能开关）、Release（发布）。从生产环境回到 Measure（测量），旁边标出 Resource efficiency（资源使用效率）与 AI performance refactorings（AI 辅助的性能重构）。
