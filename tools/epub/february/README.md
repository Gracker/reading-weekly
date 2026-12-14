# 第二期构建与复验

在工作树根目录运行。交付的 repro/ 也可整体复制到独立可写目录再运行。需要本机已有的父审材料、源包、字体缓存、Java、Calibre 及 Playwright 浏览器。构建过程不安装依赖，不联网抓文章，不执行文中示例。

```sh
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=/opt/homebrew/Cellar/ocrmypdf/17.2.0/libexec/lib/python3.14/site-packages
export HAN_FONT="$HOME/.hermes/cache/reading-weekly-fonts/NotoSansCJK-Regular.ttc"
export MONO_DIR="$HOME/.hermes/cache/reading-weekly-fonts"
export FEB_OUT="$(git rev-parse --show-toplevel)/.epub-qa/parent-recheck-$(date +%Y%m%d-%H%M%S)"
/opt/homebrew/opt/python@3.14/bin/python3.14 tools/epub/february/run.py
```

默认依次运行 bind、baseline、build、tests、verify、epubcheck、reader。`HERMES_HOME` 指定状态与工具缓存根，`FEB_BATCH` 可显式指定本期审定材料批次，`EPUBCHECK_JAR` 可覆盖已核验的官方 JAR；默认从当前用户目录解析，不在源码固定机器用户名。`core-pins.json` 固定已批准的15个公共文件，支持在当前仓库验证而不依赖实现者工作树的临时清单。可在命令后指定一个或多个阶段。baseline 只读取旧公开稿中的两篇，运行预期失败的两个用例，明确核失败原因。后续构建只用 result.json 绑定的 out/。要复核现书，可将本次交接目录内 EPUB 与 JSON、licenses/ 拷入新 FEB_OUT，再指定 tests verify epubcheck reader。独立复跑不会更新正式目录状态。请勿使用 Python 优化模式。

## 证据和边界

- binding.py 固定候选、父核文件及公共哈希。edition.py 的分类、编注和行号仅适用于本期。共享 build.py 仅提供 XHTML 构件、标题栈和长词处理。共享 typefaces.py 以四份静态字体导出本书字集。共享 render.py 仅提供 Calibre 调用、视口及树解码。共同依赖的 issue.py 会在导入时读取旧数据，第二期没有调用其编辑、篇号、输入或豁免逻辑。
- compat.py 保持原件为 OPF dcterms:source 链接的来源资料。阅读副本只处理指定 SVG 的 XML ID 与远程字面规则。specimens.py 用本期内嵌字体绘制两份原字符图概览，未替代可选取代码。february.css 补充本期的终端留白、表头和脚注，独立于主题。
- proof.py 从包、父审基线和成书反查，逐项核旧投影差分和父修复重放。正文对照单独用 CommonMark 解析。只对回链、视频标签和字符图图题执行逆变换。privacy.py 读取既有规则字典，按输入上下文核定旧判定，成书变动另锁文件、偏移、字段、类型、值及上下文。锁定判定由 `FEB_PRIVACY_DECISIONS` 指定，默认位于当前批次的 `publication-inputs/privacy-decisions.json`，属于内部审计输入，不进入公开 Git，不可用作其他书的豁免。缺失或上下文改变仍会阻断验证。
- reader.py 保留 Calibre 解析树及其哈希。按解析器保存的目标逐条核回原始链接后，在离线 Chromium 恢复原生跳转。对照原书、阅读树、DOM、选择文本和图片。截图取自浏览器真实重排，抽看记录另列。
- 只交父验。handoff.py 是本次交接打包工具，需要最终截图抽看记录和原始工作树，不属于构建步骤，不对外发送。
