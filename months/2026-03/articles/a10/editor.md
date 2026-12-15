本书编者说明与节内补译（AI 辅助）

这是 CodeMX 的个人编译记录。两小时耗时和内存设置是作者案例，不能外推为所有环境的结果。原文先选择 `sdk_phone64_x86_64`，随后导出 `sdk_phone16k_x86_64`，最终 lunch 又使用前者；示例目标并不一致。此外，OOM 日志中的生成目标是 `out/soong/build.aosp_arm64.ninja`，与前文最终列出的 x86_64 目标不同；这组日志不能作为该 x86_64 配置的完整复现实证。导出变量前的 `// 手机：` 也不是通常的 shell 注释写法。原例保留，不能整段直接当作已验证脚本执行。

代码和日志中的不换行空格按原站可见文本保留，复制到终端时需另行审查。此处不把空格、目标或注释静默修成另一份代码。

对应「编译步骤」中的 lunch 帮助全文补译：

「lunch 命令选择后续 Android 构建使用的配置。

用法：lunch TARGET_PRODUCT [TARGET_RELEASE [TARGET_BUILD_VARIANT]]。选择产品、发布配置和构建变体。如未提供，TARGET_RELEASE 默认为 trunk_staging，TARGET_BUILD_VARIANT 默认为 eng。

用法：lunch TARGET_PRODUCT-TARGET_RELEASE-TARGET_BUILD_VARIANT。选择产品、发布配置和构建变体。此旧格式为兼容而保留。

注意，以前的交互式菜单和硬编码的精选目标列表已经移除。如需产品列表、某个产品的发布配置列表或变体列表，请分别运行 list_products、list_releases 或 list_variants。」

对应「报错」中的输出补译：正在分析 Android.bp 文件并生成 ninja 文件；生成目标失败；进程被终止（Killed）；Soong 引导构建以状态 1 失败，部分目标构建失败。`Out of memory` 为「内存不足」。产品名、路径、变量名、工具名和命令均为标识符，保留原样。
