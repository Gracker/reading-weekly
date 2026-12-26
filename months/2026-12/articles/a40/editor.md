# 编者说明

Yanhua（@yanhua1010）2026 年 2 月 8 日发表于 X Article 的中文原作，无需中译。文中 Claudian 插件的 BRAT 安装方式、Opus 模型与 yolo 权限模式、16 个 Skills 的划分、CLAUDE.md 的写法，都是作者当时的配置，具体版本与权限选项以各自项目页为准；文中的「约 30 分钟」「以前至少要一个下午」是作者自己估的时间。

作者开头说自己此前翻译过 Heinrich（@arscontexta）的「obsidian + claude code 101」，本文只引用其观点和一张文章卡片封面，Heinrich 原文不在本包内。

## 图中文字（编者转写，按图序）

封面（cover.jpg）：脑形轮廓内，笔记本经虚线箭头指向对话框；外围有文档、画笔、分享、相机、齿轮和展开图标。文档图标为 M ↓，无其他文字。

引帖封面（block-3.jpg）：Heinrich 的文章卡片封面，圆图中央可辨 CLAUDE CODE（Claude Code）。外圈分格小字在 3168×1267 原尺寸及裁片下仍无法逐字辨认，此处只记录可辨部分，不据疑似字形补写；此图是所引文章的预览，不参与正文论证。

正文图 1（block-14.jpg）：中央 Obsidian 指向左侧 Claudian 插件（→ Claude Code）和 Terminal 插件（>_），右侧虚线箭头分别指向读文件、改文件、调工具、发内容。下方 3 份 .md 文件与文件夹相连，标注 Markdown 文件系统。

正文图 2（block-23.jpg）：中央 .claude/skills/，四个分区——发布：公众号、X，一句话触发、自动发布；图像生成：封面图、配图、信息图、小红书系列、漫画、幻灯片、公众号封面、小红书封面、YouTube 缩略图、Gemini 生成，共 10 个 Skills；内容转换：网页 → Markdown、推文 → Markdown；工具：图片压缩。

正文图 3（block-30.jpg）：播客 / YouTube ↓ Podwise → 结构化 Markdown → Claudian + Claude（AI，读 CLAUDE.md、写初稿）→ 审阅定稿 → 智能配图 Skill（4 张插图）→ 发布到 X / 公众号 / 小红书（下方有 X、对话气泡及小红书图标）。底部括号标注「约 30 分钟」。

正文图 4（block-52.jpg）：自下而上，Obsidian（容器）：知识、Markdown、目录结构 → Claude Code + Claudian（智能）：读、想、做 → Skills（双手）：生成图片、发布内容、转换格式。三层均以虚线连接右侧 CLAUDE.md（操作手册）。

正文图 5（block-61.jpg）：中栏「skills 总结」可见内容——
• 封面最重要：封面图决定点击率，优先生成高质量封面；
2. 平台特定优化：公众号用 wechat-cover-generator 生成封面，配合 baoyu-article-illustrator 添加配图；小红书用 xiaohongshu-cover-generator 生成封面，或用 baoyu-xhs-images 生成系列图；YouTube 用 youtube-thumbnail-generator 生成缩略图；X 用 baoyu-image-gen 配图，配合 baoyu-post-to-x 发布；
3. 风格一致性：同一项目用同一图像生成引擎，封面生成器针对各平台做过优化；
4. 图像生成引擎：OpenAI/Google API 走 baoyu-image-gen（稳定、高质量），Gemini Web 走 baoyu-danger-gemini-web（免费、需逆向工程），另有各平台专用封面生成器；
5. 批量处理：并行代理处理独立任务，图像生成推荐 4 个并发；
6. 内容转换：baoyu-url-to-markdown 存网页素材，baoyu-danger-x-to-markdown 存推文参考。
界面：顶部标签「终端：xiademac...」「如何基于obsidian和 cla...」「skills 总结」，前两项为界面省略。左侧栏列出订阅工具汇总、公众号、工具、文章、images、内容创作指南、日记、小红书、信息图风格提示词、nexitally、obsidian教程、skills、skills 总结、x。右侧 Claudian 显示「Hello, night owl」（你好，夜猫子）、skills 总结.md、「How can I help you today?」（今天需要什么帮助？）、claude-opus-4.6、Thinking: High（高强度思考）、YOLO（开启）。
