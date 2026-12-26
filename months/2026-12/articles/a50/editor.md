# 编者注

- 第 4 项 Hook 示例里，`Stop` 事件在整轮回答结束时触发；若想每次工具调用成功后就自动审查，对应事件是 `PostToolUse`。配置以 Claude Code 官方文档为准：[Hooks](https://code.claude.com/docs/en/hooks)、[交互模式](https://code.claude.com/docs/en/interactive-mode)。
- 示例中的 `async: true` 表示后台运行、不等待审查结束，下一轮回答可能先于审查结果出现。
- 末句止于「（插件启动后」：原作者发布时即未写完，本书照原样保留，未代为补写。
- 文中插件命令需先安装插件；安装步骤见同作者的《安装说明》，本书另收一篇。
