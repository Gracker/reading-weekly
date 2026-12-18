本书编者说明（AI 辅助）：本篇作者为 Xudong Han（@Xudong07452910），2026-08-28 01:15（UTC）发布的 X 长推文《How Warp builds self-improving agents on Claude》。本篇是普通长推文，不是 X Article（接口 article 字段为空），正文按 fxtwitter 接口 text 字段逐字恢复，全文 524 字符、11 个自然段。

内容范围：作者转述 Claude 官方博客对 Warp「自进化 Agent」做法的介绍：Agent 每次完成任务由人正常反馈，另一个 Improver Agent 定期汇总反馈、找出反复犯的错误，对原 Skill 提小改动，再经 Git PR 由人 Review、Merge，让下一次会话带上经验；Warp 已把这套机制用于 Code Review、写 Spec 和 GitHub Issue Triage。作者的核心观察是：学习不是往 Prompt 里塞规则，反馈要说明「为什么错」，Skill 要保持小。文中对 Claude 博客内容的概括为作者转述，本书未核原文。

配图与读图限定：原推文无配图，故无图中文字转写。

其他说明：推文本身没有标题，接口只给出所附链接卡片的标题（claude.com 博客文章，链接已出现在推文正文末行），本书一级标题沿用入库清单标题；卡片页未展开收录。中文源，不造译文。

AI 辅助范围：原文恢复与结构还原（据 X 数据接口的帖子正文，或 X 文章 Draft.js 块与实体映射）、图片本地化、图中文字 AI 读图转写、≤100 字中文总结、全文中译（如有），均由本书编者使用 AI 工具完成，未经人工逐字校对；作者原文未作改写，发现的原稿问题只记录不修改。书中未执行原文中的任何安装或运行命令。
