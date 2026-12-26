Obsidian 1.12 加了 CLI，但 Claude Code 并不会自动用，你要是不要求它用，它还是会直接去操作目录和文件、用 grep 搜索、用 mv 移动等等。

相比直接操作文件，用 CLI 的优势在于：
- 查 vault 结构不用 ls/find 遍历了，obsidian vault 一条命令搞定
- 看一篇长笔记不用读全文，obsidian outline 只返回标题大纲
- 搜索内容走 Obsidian 索引，比 grep 全文匹配快且省 token
- 反向链接、孤儿笔记、死链这些，以前要自己写逻辑，现在 backlinks / orphans / unresolved 一行搞定
- 最关键的：移动和重命名笔记必须用 obsidian move / rename，直接 mv 会丢链接和附件

具体的使用方法：
1. 先在 Obsidian 的设置里开启命令行工具，并且需要保持 Obsidian 的 App 在前台运行。
2. 在 Claude Code 的 CLAUDE.md 里添加优先使用 Obsidian CLI 的要求和常用命令。

当然，直接在 Claude Code 里聊也行，但它有可能根本不知道 CLI 的存在，你还得给它解释半天，不如直接改 CLAUDE.md 方便：

## Obsidian CLI（优先使用）

Obsidian 1.12+ 提供了命令行工具，操作 vault 时应优先使用 CLI 而非直接读写文件，可大幅节省 token 并正确处理链接/附件。
完整文档：https://help.obsidian.md/cli

### 查询类（只读）
obsidian vault                          # vault 概况
obsidian files folder=Inbox             # 列出文件
obsidian outline file=<name>            # 文件标题大纲
obsidian search query=<text>            # 全文搜索
obsidian tags counts sort=count         # 标签统计
obsidian backlinks file=<name>          # 反向链接
obsidian orphans                        # 孤儿笔记
obsidian unresolved                     # 未解析链接

### 写入类
obsidian create name=<name> template=<tpl>     # 创建文件
obsidian move file=<name> to=<path>            # 移动（自动更新链接）
obsidian rename file=<name> name=<new>         # 重命名（自动更新链接）
obsidian property:set file=<name> name=<k> value=<v>  # 设置属性

### 使用原则
- 查结构 → obsidian vault / files，不要 ls
- 看大纲 → obsidian outline，不要读全文
- 搜索 → obsidian search，不要 grep
- 移动/重命名 → obsidian move / rename，不要 mv