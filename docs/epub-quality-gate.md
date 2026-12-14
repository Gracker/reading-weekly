# 技术选集 EPUB 排版与发布质量标准

本方案已由父代理完成内容、标准与真实阅读效果复核，作为后续各期的排版基线。首个验收样本为第一期 r3，EPUB SHA-256：`e9f11e3635dca7d9e58d540107b853910b1816cc22599e631ded2bdc17562aaa`。官方 EPUBCheck 5.4.0 零错误、零警告，13 项回归通过（含来源修订锚点回归）；本地 Calibre / Chromium 三视口通过，不代表微信读书真机已测试。

主题、字体来源与工具版本见 [epub-layout-profile.json](epub-layout-profile.json)。后续复用主题和字体生成方法，每期重新生成字集；第一期篇号、过滤边界、隐私例外和断言不得直接套到新一期。可选编注文件读取后为空时，不生成空标题或空段。

## 标准校验必做

`run.py` 是第一期重跑工具，不替代发布门。即使它因 PATH 没有 `epubcheck` 而跳过标准校验，也不得发布。使用已核验的官方 JAR 显式运行 `java -jar "$EPUBCHECK_JAR" "$BOOK" -j "$QA/epubcheck.json"`，保存同一书哈希、版本、返回码和零错误结果。源 `published` 原值保留；XHTML 的日期属性须符合目标规范，不把微秒时间串原样塞入 `datetime`。

本机字体源固定在独立缓存；复跑前显式设置 `HAN_FONT="$HOME/.hermes/cache/reading-weekly-fonts/NotoSansCJK-Regular.ttc"`、`MONO_DIR="$HOME/.hermes/cache/reading-weekly-fonts"`。字库来源哈希与许可证见排版配置，不随 IDE 或其他技能升级而隐式换版。

## 从发现问题到复验

1. 固定一个旧 EPUB 的 SHA-256、文章顺序、每个稿件及每张图的字节哈希、引用顺序和 GIF 解码帧数。先在只读输入上复现错误，再写能在旧书失败的测试。标明测试、校勘和阅读器各自的覆盖范围。
2. 用原稿、剪藏、原图、旧书实际 DOM 交叉定位。文字有疑义时保留原状并记录。按来源文件和行号锚定更正，逐项保存前后文本和理由。不要从图像位置、审读结论或背景图形推演源代码。对新增期次重新找边界，禁止沿用上期行号。保留原始材料、署名、时间、编译限制、译注和版本证据。
3. 从 Markdown 标记树建立局部标题栈，每篇一个一级标题。核查列表、脚注及返回链接、引用和跨语种导航。将编辑说明和含信息的图注与作者段落分开。检查粗体前后丢失的英文词界及中文标点。对多列窄表提供可回退的标签，确认行列归属。
4. 用相对单位与阅读器可覆盖的文本颜色。终端、内联代码和长 URL 单独换行。核对原文围栏及缩进代码的内容、DOM textContent、可见 innerText 和浏览器实际选择文本。发现差异保留原始计数。第一期中 Chromium 选取省略每块末尾的一个换行，这与代码中间丢字符应分别报告。不要执行文中命令。
5. 确认字体来源、授权和实际字重。保留授权文本。记录每个子集字节及哈希，检查字体 cmap、静态轮廓、名称、常用字符和本机回退。导入系统可能替换字体。对公式、符号、表情及繁简混排抽查实际字形。
6. 复验 ZIP 首项和 CRC、OPF 语言和资源、导航与 spine、内部 ID、链接、字体和图像 MIME、EXIF 及隐私命中。原图要逐一对账，fallback 另列。记录 EPUBCheck 的实际版本和结果，无工具则明示。
7. 以相同 EPUB 的哈希关联阅读引擎输入、中间树、章节和截图。在窄屏、宽屏、放大字号的深色主题下扫全书，再人工读代码、终端、表格、长文、图文、注释和普通叙述。识别横向越界、裁切、重复标题、孤标点、过度换行和缺失资源。指标不替代逐页抽查。每次修正后重新构建并取证，避免用上次样张。独立记录真机导入、分页和复制结果。

## 本次复跑

从仓库根目录运行。以下设置只影响当前命令。脚本在全新结果目录中工作，沿用本机已有库。Python 禁用优化模式，以保留断言。现有依赖为 Python 3.14、lxml、Pillow、markdown-it-py、fontTools、Playwright 及 Chromium、Calibre。精确版本、字库哈希及路径在交付的 `run.json`、`fonts.json` 和 `calibre.json`。

```sh
PARENT="$HOME/.hermes/state/reading-weekly/remediation/2026-01/parent-publication-20261214"
QA=".epub-qa/recheck-$(date +%Y%m%d-%H%M%S)"
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=/opt/homebrew/Cellar/ocrmypdf/17.2.0/libexec/lib/python3.14/site-packages \
/opt/homebrew/opt/python@3.14/bin/python3.14 tools/epub/run.py "$PARENT" "$QA"
```

单独核对已生成版本时，将 `OUT` 设为交付目录。检查器在该目录写 QA JSON。只读复验可以先把 EPUB、`inputs.json`、`edits.json`、`fonts.json`、`licenses/` 复制到独立测试目录。

```sh
BOOK="$OUT/Gracker文章精选-2026-第一期.epub" PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=/opt/homebrew/Cellar/ocrmypdf/17.2.0/libexec/lib/python3.14/site-packages \
/opt/homebrew/opt/python@3.14/bin/python3.14 -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPATH=/opt/homebrew/Cellar/ocrmypdf/17.2.0/libexec/lib/python3.14/site-packages \
/opt/homebrew/opt/python@3.14/bin/python3.14 tools/epub/check.py "$PARENT" "$OUT"
```

`run.py` 先运行预期失败的旧书基线，再调用 `build.py`、单元测试、`check.py` 和 `render.py`。默认使用 Android Studio 随附字体集合的简体中文面和本机 JetBrains Mono 两种字重。可用 `HAN_FONT` 与 `MONO_DIR` 指向同一版的文件。仅运行检查时无需原始字库。脚本不下载依赖，不同步或发送文件。

## 迁移边界

- `theme/book.css`、`typefaces.py`、`layout.js`、标题栈和校验方法可复用。`issue.py`、`boundaries.json`、`captions.json`、`editor.json`、旧书清单约定、隐私例外、指定样章和断言与第一期绑定。复用时替换这些内容并重新核对证据。工具只面向可信、已核验的出版物。
- 本地测量采用 Calibre 阅读器解析树与 Chromium 滚动重排。阅读器可能关闭出版物 CSS、伪元素、嵌字或内链弹窗。未验证微信读书分页、操作系统剪贴板或导入限制。单行显示的视觉折行不写进脚本。
- 参考 [Readium CSS 的样式加载顺序](https://readium.org/css/docs/CSS06-stylesheets_order.html) 和 [用户设置](https://readium.org/css/docs/CSS12-user_prefs.html) 来区分阅读器样式和书内样式。参考 [Standard Ebooks 手册的 XHTML 与 CSS 模式](https://github.com/standardebooks/manual/blob/master/5-general-xhtml-and-css-patterns.rst) 的引文、插图与注释结构。本方案针对中文技术文章自行设定字号和段距。
