"""Reviewed edits for 2026-01 r2 only. Coordinates refer to the immutable public files."""

import hashlib
import json
import re
import unicodedata
from pathlib import Path

from markdown_it import MarkdownIt

if not __debug__:
    raise RuntimeError("Run without -O. Integrity assertions must be enabled.")

HERE = Path(__file__).resolve().parent
BOUNDS = json.loads((HERE / "boundaries.json").read_text())
CAPS = json.loads((HERE / "captions.json").read_text())
MD = MarkdownIt("commonmark").enable("table")
PIN = "d310534dceb4f5fb00c3afba839a3d4d31d77163bdc28ca10620bf5f5ba76d5e"
# These look like code in the old EPUB. The original package and corresponding
# figures identify the first group as added transcriptions, the second as gutters.
GUTTERS = [78, 128, 204, 253, 299, 315, 327, 387, 577, 660, 680, 792, 878, 974, 1069, 1149]
FIGURES = {
    75: {
        37: "hello.c 经预处理、编译和汇编，依次生成 hello.i、hello.s 和 hello.o。链接器把 hello.o 与 printf.o 合成可执行文件 hello。",
        55: "图 1-5　从键盘读取 hello 命令。输入通过 USB 控制器、I/O 桥和总线送到主存。",
        64: '图 1-6　磁盘上的 hello 可执行文件经磁盘控制器、I/O 总线、I/O 桥和内存总线进入主存。主存中包含 hello 代码和字符串 `"hello, world\\n"`。',
        71: "程序计数器（PC）指向下一条指令，算术逻辑单元（ALU）负责运算。总线接口和 I/O 桥把处理器、主存和外设连起来，图形适配器连接显示器。",
        82: "半栈科学　写代码，也写思想。",
    },
    70: {
        13: "冷启动覆盖进程初始化、Activity.onCreate 和 Activity.onStart，温启动覆盖后两段，热启动只标出 Activity.onStart。",
        65: "图中用高速摄像机记录手指点击图标到应用显示第一帧的时间。",
        671: "带「千里马学框架」水印的课程推广二维码，内容未核实。",
    },
    59: {
        14: "小猫相册的商店页。四张预览依次展示照片回顾、相册整理、年度统计和快门次数。画面可见 18,181 个瞬间、可释放空间 215.43 GB 和快门 18,069 次。",
        595: "手机端的小猫相册商店页，左侧是年度回顾，右侧是整理助手。右边缘有裁切，底部导航遮住了部分文字。",
    },
    5: {
        13: "AI 辅助编程插画。水印为「掘金技术社区 @ RockByte」。",
        116: "人物、机器人与代码屏幕。水印为「掘金技术社区 @ RockByte」。",
    },
    67: {12: "封面为建筑屋顶和穹顶塔楼。"},
    68: {31: "多列纵写书法，题款及印章不清。"},
}
SPECIAL_END = {(59, 14): 244, (59, 595): 799, (5, 13): 15, (5, 116): 118, (67, 12): 14}
TYPO = {
    41: [
        (9, "Foucsed", "Focused"),
        (48, "Foucsed", "Focused"),
        (25, "看是窗口否显示", "看窗口是否显示"),
        (150, "看是窗口否显示", "看窗口是否显示"),
        (108, "定位anr问时间点", "定位anr问题时间点"),
    ],
    23: [(40, "destory", "destroy"), (12, "写入对应对应Trace", "写入对应Trace")],
    26: [(101, "推迟到到", "推迟到")],
    58: [
        (10, "原理和和程序", "原理和程序"),
        (970, "另外就就是", "另外就是"),
        (54, "缓存的的大小", "缓存的大小"),
        (68, "Invaidate", "Invalidate"),
        (1059, "缓存一制性协议", "缓存一致性协议"),
    ],
    53: [(20, "互联网的的", "互联网的"), (169, "总的来的说", "总的来说")],
}
# Image-note blocks with technical details worth retaining verbatim.
ASIDES = {
    (60, "original"): [(29, 62), (81, 105), (331, 352), (430, 449), (542, 555)],
    (60, "translation"): [(29, 39), (58, 70), (300, 308), (390, 407), (525, 535)],
    (70, "original"): [(122, 162), (676, 676)],
    (27, "original"): [(17, 17), (51, 51)],
    (27, "translation"): [(18, 18), (53, 53)],
    (37, "translation"): [(5, 5)],
    (78, "original"): [(13, 13), (127, 127), (134, 134)],
    (35, "original"): [(7, 99)],
    (59, "original"): [(252, 264), (278, 343)],
}
ANNOTATIONS = {
    (75, "original"): [(24, 24)],
    (27, "translation"): [(61, 61)],
    (60, "translation"): [(312, 312)],
    (37, "translation"): [(930, 932)],
}
HEADERS = {
    75: 7,
    8: 6,
    70: 7,
    23: 6,
    45: 5,
    82: 7,
    25: 6,
    60: 11,
    27: 6,
    59: 7,
    40: 5,
    5: 8,
    57: 13,
    67: 7,
    34: 5,
    28: 5,
    68: 7,
    78: 7,
    56: 11,
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def edit(item, part, raw, audit):
    i = item["index"]
    if digest(raw.encode()) != item["docs"][part]["sha256"]:
        raise ValueError("Unreviewed input")
    lines = [""] + raw.splitlines()
    original = part == "original"

    def replace(start, end, value, kind, why):
        before = "\n".join(lines[start : end + 1])
        assert before and before != value, (i, start, before[:40])
        audit.append(
            dict(index=i, part=part, lines=[start, end], kind=kind, why=why, before=before, after=value)
        )
        lines[start : end + 1] = [value] + [""] * (end - start)

    def word(n, src, dst, kind="排版", why="恢复剪藏中丢失的词界或强调边界"):
        assert lines[n].count(src) == 1, (i, n, src)
        replace(n, n, lines[n].replace(src, dst), kind, why)

    def caption(first, last, text, j):
        replace(
            first,
            last,
            '\n<p class="caption">' + MD.renderInline(text) + "</p>\n",
            "图注",
            f"图 {j}，据原图和编者转写提炼，去掉坐标、检查记录及装饰笔画",
        )

    if part in ("original", "translation"):
        assert lines[1].startswith("# ")
        end = HEADERS.get(i, 1)
        if end > 1:
            assert lines[end] == "---"
        note = "2026-01-12 编辑" if i == 25 else ""
        replace(1, end, note, "篇头", "标题、署名及来源合并到篇头，译题并入中译标题，保留另注的编辑日期")
    elif lines[1].startswith("# "):
        replace(1, 1, "", "篇头", "标题并入分节标题")
    if part == "editor" and i in (30, 48, 51, 77):
        replace(3, 3, "", "编者图文", "移去已不适用的缺字标记说明")
        for a, b, value in json.loads((HERE / "editor.json").read_text())[str(i)]:
            replace(
                a, b, value, "编者图文", "据随书图和图注保留中文信息及版本限制，界面与流程不用空格模拟源码"
            )
        if i == 77:
            for n in range(43, 47):
                cleaned = (
                    lines[n]
                    .replace("<br><br>", "¶")
                    .replace("<br>　", "")
                    .replace("<br>", "")
                    .replace("¶", "<br/>")
                )
                replace(n, n, cleaned, "编者图文", "去掉原截图硬折行，保留示例项分行")
    if original:
        punctuation = {
            34: [
                9,
                77,
                79,
                200,
                246,
                294,
                405,
                496,
                551,
                780,
                788,
                873,
                1032,
                1123,
                1263,
                1349,
                1557,
                1652,
                1745,
                1749,
                1757,
                1884,
                1969,
                1973,
                2059,
                2152,
            ],
            36: [159, 161, 163, 167, 169, 171, 173],
            51: [249],
            77: [65],
        }
        for n in punctuation.get(i, []):
            cleaned = re.sub(r'\*\* +(?="?[，。、！？：；])', "**", lines[n])
            assert MD.renderInline(cleaned).count("<strong>") == MD.renderInline(lines[n]).count("<strong>")
            replace(n, n, cleaned, "标点间距", "去掉加粗末尾与中文标点间的抓取空格，避免句号孤悬行首")
        for n, src, dst in TYPO.get(i, []):
            word(
                n,
                src,
                dst,
                "原稿小误",
                "剪藏与公开稿同形，据同段用词、对应标题或明确的叠字、倒置、漏字校勘",
            )
        if i in (26, 48, 77):
            for n, x in enumerate(lines):
                if i == 26 and re.fullmatch(r"\*\*(?:\d+\. .+|最后的想法)\*\*", x) or i == 48 and n == 3:
                    replace(n, n, "## " + x[2:-2], "标题", "原稿独立加粗题与相邻同级分节统一")
                if i == 77 and n in (3, 11, 17, 23, 31, 41, 45, 53, 63, 71):
                    replace(n, n, "## " + x, "标题", "十项导读的分节，保留原链接")
        if i in (23, 48, 68):
            for n, x in enumerate(lines):
                if re.fullmatch(r"https?://[^\s]+", x):
                    replace(n, n, "<" + x + ">", "链接", "独立网址恢复为同文链接")
        if i == 75:
            for n in [11, 27, 29, 33, 40, 49, 51, 58, 60, 67]:
                for match in list(re.finditer("[⼀-⿕]", lines[n])):
                    pos = match.start()
                    char = match[0]
                    regular = unicodedata.normalize("NFKC", char)
                    if char == "⼈" and lines[n][pos - 1] == "输":
                        regular = "入"
                    audit.append(
                        dict(
                            index=i,
                            part=part,
                            lines=[n, n],
                            column=pos + 1,
                            kind="原稿字形",
                            before=char,
                            after=regular,
                            why="剪藏已含康熙部首，按字形及图 1-5 的「输入」校勘",
                        )
                    )
                    lines[n] = lines[n][:pos] + regular + lines[n][pos + 1 :]
            for n, src, dst in [
                (27, "he110.c", "hello.c"),
                (40, "hel1o.c", "hello.c"),
                (40, "he11o", "hello"),
                (58, "he11o", "hello"),
                (58, "hell0", "hello"),
                (51, '字符串./hello"', '字符串"./hello"'),
                (33, "compilationsystem", "compilation system"),
            ]:
                word(
                    n,
                    src,
                    dst,
                    "原稿小误",
                    "剪藏已有，图 1 的 hello.c → hello、图 2/3 和同篇上下文互证，补配对引号或英文空格",
                )
            replace(95, 95, "", "抓取残片", "公众号卡片后单独一行的逗号")
        if i in (41, 51, 59, 40):
            for n, s in enumerate(lines):
                if s == "*":
                    v = lines[n + 1].lstrip()
                    if i == 41 and n == 10:
                        v = v.replace(r"\*\*", "**")
                    # Keep one physical newline between successive items.
                    replace(n, n + 1, "* " + v, "列表", "独立星号与下一行构成一个条目")
                    lines[n + 1] = None
        if i == 41:
            word(104, "## 2 ", "### 2 ", why="与第一项并列，后接日志子项")
        for n, a in enumerate(BOUNDS.get(str(i), []), 1):
            start, end = a
            assert "归档补充" in lines[start]
            if i == 53 and n < 13:
                replace(start, end, "", "装饰图", "仅有相同的无文字检查结论，照片原样保留")
                continue
            if i == 53:
                text = "海滩背景上的 13 个环境选项。能辨认木星、海勒卡拉、优胜美地、春之光、胡德山、夏之光和秋之光，其余小字不清。"
            elif i == 28:
                text = lines[end]
                if n == 4:
                    text = text.split("右下口号")[0] + "右下角口号部分字迹不清。"
            else:
                text = CAPS[str(i)][n - 1]
            caption(start, end, text, n)
        for n, text in FIGURES.get(i, {}).items():
            caption(
                n,
                SPECIAL_END.get((i, n), n),
                text,
                raw.count("](images/", 0, len("\n".join(raw.splitlines()[:n]))),
            )
        if i in (8, 45):
            k = lines.index("原文无配图。")
            replace(k - 2 if i == 8 else k, k, "", "归档标记", "无图检查结论")
        if i == 23:
            replace(579, 579, "", "抓取残片", "图 6 后的图床占位提示，图与图注保留")
        if i == 58:
            fences = [x for x in MD.parse(raw) if x.type == "fence"]
            assert [x.map[0] + 1 for x in fences[::2]] == GUTTERS
            for gutter, src in zip(fences[::2], fences[1::2], strict=True):
                seq = gutter.content.splitlines()
                assert seq == [str(j + 1) for j in range(len(seq))]
                assert abs(len(seq) - len(src.content.splitlines())) <= 1
                replace(
                    gutter.map[0] + 1,
                    gutter.map[1],
                    "",
                    "行号栏",
                    f"独立 1…{len(seq)} 行号，后接 {len(src.content.splitlines())} 行独立代码块，不将行号拼入代码",
                )
            word(375, r"\*\*并发很难而锁的性能糟糕。\*\*", "<strong>并发很难而锁的性能糟糕。</strong>")
            rows = re.findall(r"((?:Single|Two) [A-Za-z ]+?) ([0-9,]+)", lines[383])
            assert (
                "Method Time (ms) " + " ".join(a + " " + b for a, b in rows) == lines[383]
                and len(rows) == 6
            )
            replace(
                383,
                383,
                "| Method | Time (ms) |\n|---|---:|\n" + "\n".join(f"| {a} | {b} |" for a, b in rows),
                "表格",
                "依据 Table 1、单位与连续六组方法和时间恢复两列",
            )
            for n in (18, 20, 24, 1038, 1187, 1189, 1199):
                m = re.fullmatch(r"\\\[(.*)\\\]\((/.*)\)", lines[n])
                assert m
                replace(
                    n,
                    n,
                    "[" + m[1] + "](<" + m[2] + ">)",
                    "链接",
                    "还原转义方括号及含空格的相对路径，按源站地址解析",
                )
        if i == 60:
            for n, src, dst in [
                (23, "evals**that", "evals** that"),
                (70, "A**task", "A **task"),
                (72, "**checks** )**.**", "**checks**)."),
                (73, "or**trajectory", "or **trajectory"),
                (75, "An**evaluation", "An **evaluation"),
                (76, "**scaffold** )", "**scaffold**)"),
                (394, "credit**.**", "credit."),
            ]:
                word(n, src, dst)
            for lo, hi in [(137, 151), (153, 176), (178, 199)]:
                assert lines[lo + 1].startswith("**Methods** **Strengths** **Weaknesses**")
                if lo == 137:
                    cells = [x.strip() for x in "\n".join(lines[138:152]).split("•")[1:]]
                    assert len(cells) == 15 and cells[6] == "Fast"
                    groups = ["\n".join("* " + x for x in g) for g in (cells[:6], cells[6:12], cells[12:])]
                else:
                    groups = [
                        x.strip() for x in "\n".join(lines[lo + 2 : hi + 1]).split("<br />") if x.strip()
                    ]
                value = (
                    "#### "
                    + lines[lo]
                    + "\n\n"
                    + "\n\n".join(
                        "**" + k + "**\n\n" + g
                        for k, g in zip(("Methods", "Strengths", "Weaknesses"), groups, strict=True)
                    )
                )
                replace(lo, hi, value, "列表", "比对同篇中译方法、优点、缺点，恢复三组列表，保留英文各项")
        if i == 53:
            word(254, "**。**", "。")
        if i == 25:
            word(535, "**case 2：**", "<strong>case 2：</strong>")
        if i == 67:
            for n in (77, 89):
                v = lines[n].split("**")[1]
                word(n, "**" + v + "**", "<strong>" + v + "</strong>")
        if i == 36:
            for n, lead in [(31, "📌 挽具即产品"), (50, "📌 核心争议"), (185, "📌 Cowork 逆向分析")]:
                word(n, lead, "**" + lead + "**\n\n", "排版", "单列与下句粘连的图钉小题，保留原稿用词")
            for n in (17, 24):
                replace(n, n, "", "抓取残片", "播放器错误提示，保留视频链接及截图")
                word(n + 4, " 刷新", "", "抓取残片", "播放器按钮文字")
            for j in range(1, 9):
                s = rf"^\[{j}\]^"
                (n,) = [k for k, v in enumerate(lines) if s in v]
                word(
                    n,
                    s,
                    f'<a class="ref" id="ref{j}" href="#fn{j}">[{j}]</a>',
                    "脚注",
                    "保留原号，链接到文末",
                )
                k = 210 + (j - 1) * 3
                assert lines[k] == rf"\[{j}\]"
                replace(
                    k,
                    k + 2,
                    f'<aside class="foot" id="fn{j}">\n\n[\\[{j}\\]](#ref{j}) '
                    + lines[k + 2]
                    + "\n\n</aside>\n",
                    "脚注",
                    "独立注释并提供返回链接",
                )
    for bounds, kind in [(ASIDES, "图文补充"), (ANNOTATIONS, "注释")]:
        for start, end in bounds.get((i, part), []):
            content = "\n".join(lines[start : end + 1])
            if i == 35:
                content = content.replace(lines[7] + "\n\n" + lines[9], "**八种串行优化方法**")
                content = re.sub(r"(?m)^## (.+)$", r"**\1**", content)
            elif i == 59:
                content = content.replace("### 原图 2 转写", "**终端文字**").replace(
                    "### 原图 3 转写", "**更新日志节选**"
                )
                content = content.replace(
                    lines[start + 2], "仅含画面内的条目，末条有截断。" if start == 278 else ""
                )
                if start == 278:
                    content = content.replace(lines[309], "").replace(lines[311], "**中文对照**")
            elif i in (27, 37) and content.startswith("> "):
                content = content[2:]
            elif i == 37:
                content = (
                    content.replace("## 译注（不属于作者正文）", "**译注**")
                    .replace("本文按本次实际读取的 X 文章版本翻译。", "译自收录的 X 文章版本。")
                    .replace(
                        "本次只核对来源与翻译，未运行会调用付费模型或操作文件的示例。", "示例未经运行验证。"
                    )
                )
            cls = "supplement" if kind == "图文补充" else "annotation"
            replace(
                start,
                end,
                f'\n<aside class="{cls}">\n\n{content}\n\n</aside>\n',
                kind,
                "按图文或译注边界独立排版，保留技术转写、限定条件和原示例",
            )
    return "\n".join(x for x in lines[1:] if x is not None) + "\n"
