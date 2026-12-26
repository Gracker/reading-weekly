# 在 Claude Code 里调用 Codex 有四种方式：

1. ! 前缀直接运行

在输入框直接输入，不经过 Claude：
!codex review --uncommitted
!codex exec "解释当前目录的架构"
!codex "帮我写单元测试"

2. 让 Claude 调用（当前对话）

直接告诉我执行，我会通过 Bash 工具运行，比如：
▎ "帮我用 codex 审查一下未提交的代码"

我会执行 codex review --uncommitted 并把结果带回来分析。

3. 插件命令（已配置好的）

重启后可用：
/codex:review
/codex:adversarial-review
/codex:rescue 帮我调查这个 bug

4. 设置 Hook 自动触发

在每次 Claude 写完文件后自动跑 Codex 审查：
// ~/.claude/settings.json
"hooks": {
"Stop": [{
"hooks": [{
"type": "command",
"command": "codex review --uncommitted",
"async": true
}]
}]
}

目前比较合适的三种快速实用方案：

快速审查 → !codex review --uncommitted
复杂任务交给 Codex → 告诉我，我来调用并整合结果
想让 Codex 接管一个卡住的任务 → /codex:rescue（插件启动后
