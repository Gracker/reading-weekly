"""Read a pinned publication and its public archive. Produce a separate reading edition."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import re
import shutil
import uuid
import zipfile
from urllib.parse import urljoin, urlsplit, quote

from lxml import etree as X, html as H

from issue import HERE, MD, PIN, digest, edit
from typefaces import build_fonts

ROOT = HERE.parents[1]
MONTH = ROOT / "months" / "2026-01"
LANG = "{http://www.w3.org/XML/1998/namespace}lang"
EPUB = "{http://www.idpf.org/2007/ops}type"
OPF = "{http://www.idpf.org/2007/opf}"
TITLE = "Gracker文章精选-2026-第一期"
NS = {None: "http://www.w3.org/1999/xhtml", "epub": "http://www.idpf.org/2007/ops"}
E = X.SubElement


def load(path):
    return json.loads(path.read_text())


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def source_manifest():
    # The current manifest advances to r3 after publication. Rebuild from the
    # immutable r2 input record rather than confusing source and output digests.
    archived = MONTH / "releases" / "2026-01-r2.json"
    return load(archived if archived.is_file() else MONTH / "manifest.json")


def inputs(parent):
    stage = load(parent / "stage.json")
    acceptance = load(parent / "parent-acceptance.json")
    manifest = source_manifest()
    old = Path(acceptance["epub"]["path"])
    assert digest(old.read_bytes()) == PIN == manifest["epub_sha256"] == acceptance["epub"]["sha256"]
    assert load(parent / "built.json") == acceptance["epub"]
    assert len(stage) == len({x["id"] for x in stage}) == 35
    snapshot = []
    for a, meta, record in zip(stage, manifest["articles"], acceptance["accepted"], strict=True):
        folder = MONTH / "articles" / a["slug"]
        assert a["id"] == record["id"] and a["hashes"] == record["files"]
        assert a["index"] == record["input_index"] and a["chapter"] == meta["category"]
        assert meta["directory"] == "articles/" + a["slug"] and meta["title"] == a["meta"]["title"]
        assert a["summary"] == (folder / "summary.md").read_text().strip()
        files = {
            str(p.relative_to(folder)): digest(p.read_bytes())
            for p in sorted(folder.rglob("*"))
            if p.is_file() and p.name != ".DS_Store"
        }
        for k, v in record["files"].items():
            assert files["source.json" if k == "public-source.json" else k] == v
        assert load(folder / "source.json") == a["meta"]
        snapshot.append(dict(index=a["index"], id=a["id"], slug=a["slug"], files=files))
    return old, stage, snapshot


def plain(el):
    return "".join(el.itertext())


def document(title):
    root = X.Element("html", nsmap=NS, attrib={LANG: "zh-CN", "lang": "zh-CN"})
    head = E(root, "head")
    E(head, "title").text = title
    E(head, "link", rel="stylesheet", type="text/css", href="book.css")
    return root, E(root, "body")


def xml(root):
    return X.tostring(root, encoding="utf-8", xml_declaration=True)


def headings(root, base, part, index, log):
    ladder = []
    targets = {}
    for n, h in enumerate(root.xpath(".//h1|.//h2|.//h3|.//h4|.//h5|.//h6"), 1):
        source = int(h.tag[1])
        while ladder and source <= ladder[-1]:
            ladder.pop()
        ladder.append(source)
        level = base + len(ladder)
        assert level <= 6
        new = "h" + str(level)
        key = f"{part}-{n}"
        targets[plain(h).strip()] = key
        log.append(dict(index=index, part=part, anchor=key, before=h.tag, after=new, title=plain(h)))
        h.tag = new
        h.set("id", key)
    return targets


def figures(root, a, part):
    # Unwrap inline images without consuming either adjacent text run or link.
    for img in list(root.iter("img")):
        p = img.getparent()
        if p.tag != "p":
            continue
        suffix = img.tail
        img.tail = None
        following = list(p)[p.index(img) + 1 :]
        fig = X.Element("figure")
        p.addnext(fig)
        fig.append(img)
        if following or (suffix or "").strip():
            q = X.Element("p")
            fig.addnext(q)
            q.text = suffix
            q.extend(following)
        if not len(p) and not (p.text or "").strip():
            p.getparent().remove(p)
        note = fig.getnext()
        if note is not None and note.get("class") == "caption":
            fig.append(note)
            note.tag = "figcaption"
            note.attrib.clear()
    for j, (img, source) in enumerate(zip(root.iter("img"), a["docs"][part]["refs"], strict=True), 1):
        assert img.get("src") == source
        img.set("src", a["slug"] + "/" + source)
        if not img.get("alt"):
            img.set("alt", "播放器刷新图标" if a["index"] == 36 and j in (2, 3) else f"图 {j}")
        if img.get("title") == "null":
            img.attrib.pop("title")
        fig = img.getparent()
        cap = fig.find("figcaption")
        if cap is not None:
            label = X.Element("b")
            label.text = f"图 {j} · 编者图注"
            label.tail = "　" + (cap.text or "")
            cap.text = None
            fig.insert(0, img)
            cap.insert(0, label)
    assert not root.xpath(".//p[@class='caption']")


def wrap_tokens(root):
    # Only problematic runs. No inserted whitespace, discretionary hyphens or ZWSP.
    rx = re.compile(r"https?://[^\s，。；、）】」<>]+|[A-Za-z0-9_~+./#%?&=:*-]{18,}")
    for node in list(root.xpath(".//text()[not(ancestor::code or ancestor::pre or ancestor::a)]")):
        matches = list(rx.finditer(node))
        if not matches:
            continue
        sibling = node.getparent()
        is_tail = node.is_tail
        setattr(sibling, "tail" if is_tail else "text", node[: matches[0].start()])
        for n, m in enumerate(matches):
            span = X.Element("span", {"class": "run"})
            span.text = m[0]
            span.tail = node[m.end() : matches[n + 1].start() if n + 1 < len(matches) else len(node)]
            if is_tail:
                sibling.addnext(span)
            else:
                sibling.insert(0, span)
            sibling, is_tail = span, True


def section(a, part, article, changes, levels):
    i = a["index"]
    english = part == "original" and "translation" in a["docs"]
    lang = "en" if english else "zh-CN"
    s = E(article, "section", attrib={"id": part, "lang": lang, LANG: lang})
    raw = (MONTH / "articles" / a["slug"] / (part + ".md")).read_text()
    text = edit(a, part, raw, changes)
    if part != "original":
        heading = raw.splitlines()[0][2:] if raw.startswith("# ") else "编者说明"
        if part == "translation":
            heading = "全文中译" if i in (37, 49) else "全文中译　" + heading
        E(s, "h2", {"class": "divider"}).text = heading
        if part == "translation":
            E(s, "a", href="#original", attrib={"class": "jump"}).text = "返回英文原文"
    root = H.fragment_fromstring(MD.render(text), create_parent="div")
    for br in root.xpath("./br"):
        root.remove(br)
    heads = headings(root, 1 if part == "original" else 2, part, i, levels)
    for link in root.xpath(".//a[@href]"):
        href = link.get("href")
        if link.get("class") == "ref":
            link.set(EPUB, "noteref")
        if href.startswith("#") and i == 8:
            if plain(link) in heads:
                link.set("href", "#" + heads[plain(link)])
            else:
                assert "捐助" in plain(link) or "License" in plain(link)
                link.tag = "span"
                del link.attrib["href"]
        elif not href.startswith("#"):
            target = urljoin(a["meta"]["canonical_url"], href)
            assert urlsplit(target).scheme in {"http", "https", "mailto"}
            link.set("href", quote(target, safe=":/?#[]@!$&'()*+,;=%~"))
    for aside in root.iter("aside"):
        cls = aside.get("class")
        if cls == "foot":
            aside.set(EPUB, "footnote")
        else:
            aside.set(LANG, "zh-CN")
            aside.set("lang", "zh-CN")
            if cls == "supplement":
                label = X.Element("p", {"class": "label"})
                label.text = "编者图注"
                aside.insert(0, label)
    figures(root, a, part)
    for th in root.iter("th"):
        th.set("scope", "col")
        th.attrib.pop("style", None)
    for td in root.iter("td"):
        td.attrib.pop("style", None)
    # These were plain paragraphs (or prefixes) in the old edition.
    commands = {
        70: ["adb shell am start -n com.android.settings/.Settings -W"],
        75: ["linux>gcc-ohellohello.c"],
        41: ["adb logcat -b events | grep wm_on", "adb logcat -b all | grep Slow"],
    }
    if part == "original":
        for cmd in commands.get(i, []):
            (p,) = [x for x in root.iter("p") if (x.text or "").startswith(cmd)]
            pre = X.Element("pre", {"class": "command"})
            E(pre, "code").text = cmd
            p.addprevious(pre)
            p.text = p.text[len(cmd) :]
            if not len(p) and not p.text.strip():
                p.getparent().remove(p)
            changes.append(
                dict(
                    index=i,
                    part=part,
                    kind="命令排版",
                    before=cmd,
                    after=cmd,
                    why="原段落命令单列，保留显示字符",
                )
            )
    if i == 8 and part == "original":
        table = root.find(".//table")
        table.set("class", "compare")
        labels = [plain(th).split("（")[0] for th in table.findall(".//th")]
        assert labels == ["图片类型", "原图", "Luban", "Wechat"]
        for row in table.findall(".//tbody/tr"):
            for cell, label in zip(row.findall("td")[1:], labels[1:], strict=True):
                cell.set("data-column", label)
    if i in (49, 58):
        for code in root.findall(".//pre/code"):
            data = code.text
            if not (data.startswith("$sudo getconf") or (i == 49 and "agent-browser" in data)):
                continue
            # Compact padding only between terminal columns, never indentation.
            chunks = re.split(r"(?<=\S)( {4,})(?=\S)", data)
            code.text = chunks[0]
            for space, rest in zip(chunks[1::2], chunks[2::2], strict=True):
                align = E(code, "span", {"class": "align"})
                align.text = space
                if i == 58:
                    align.set("class", "align pad" + str(len(space)))
                if i == 49 and rest.startswith("#"):
                    first, newline, extra = rest.partition("\n")
                    comment = E(code, "span", {"class": "remark"})
                    comment.text = first
                    comment.tail = newline + extra
                else:
                    align.tail = rest
            assert plain(code) == data
    if i in (8, 37, 41, 70):
        for code in root.findall(".//pre/code"):
            data = code.text
            if len(data) < 60:
                continue
            # Each source line keeps its own LF and leading whitespace. Visual
            # continuations get a hanging indent via CSS only.
            code.text = ""
            anchor = code
            for line in data.splitlines(keepends=True):
                v = line.removesuffix("\n")
                if v:
                    anchor = E(code, "span", {"class": "line rule" if v.startswith("# ===") else "line"})
                    anchor.text = v
                if line.endswith("\n"):
                    attr = "text" if anchor is code else "tail"
                    setattr(anchor, attr, (getattr(anchor, attr) or "") + "\n")
            assert plain(code) == data
    before = plain(root)
    wrap_tokens(root)
    assert before == plain(root)
    for url in root.xpath(".//aside[@class='foot']//span[@class='run']"):
        assert url.text.startswith("https://")
        url.tag = "a"
        url.set("href", url.text)
    s.append(root)


def make_page(a, ordinal, changes, levels):
    title = a["meta"]["title"]
    root, body = document(title)
    article = E(body, "article", {"data-source-id": a["id"]})
    header = E(article, "header")
    E(header, "p", {"class": "kicker"}).text = f"{ordinal:02d}　{a['chapter']}"
    E(header, "h1").text = title
    by = E(header, "p", {"class": "byline"})
    by.text = a["author"] + " · "
    published = a["meta"]["published"]
    if published:
        date = datetime.fromisoformat(published).date().isoformat()
        stamp = E(by, "time", datetime=date)
        stamp.text = date
        stamp.tail = " · "
        if stamp.text != published:
            stamp.set("data-source-published", published)
            changes.append(
                dict(
                    index=a["index"],
                    part="source.json",
                    field="published",
                    kind="篇头日期",
                    before=published,
                    after=stamp.text,
                    why="按来源时区显示日期，datetime 与显示日期一致，原时间戳保留在 time 的 data-source-published 属性",
                )
            )
    E(by, "a", href=a["meta"]["canonical_url"]).text = "来源"
    if "translation" in a["docs"]:
        E(by, "a", href="#translation", attrib={"class": "jump"}).text = "读全文中译"
    E(header, "p", {"class": "abstract"}).text = a["summary"]
    wrap_tokens(header)
    for part in a["docs"]:
        section(a, part, article, changes, levels)
    return xml(root)


def build(parent, out):
    old, items, files = inputs(parent)
    out.mkdir(parents=True, exist_ok=True)
    assert (out / (TITLE + ".epub")).resolve() != old.resolve()
    changes, levels = [], []
    # Reuse the original, hash-pinned manifest, nav, images and raster fallbacks.
    with zipfile.ZipFile(old) as z:
        blobs = {n: z.read(n) for n in z.namelist()}
    for num, a in enumerate(items, 1):
        blobs["EPUB/" + a["slug"] + ".xhtml"] = make_page(a, num, changes, levels)
    opf = X.fromstring(blobs["EPUB/content.opf"])
    opf.find(".//{*}identifier").text = "urn:uuid:" + str(
        uuid.uuid5(uuid.NAMESPACE_URL, PIN + "/reading/20261214")
    )
    opf.find(".//{*}meta[@property='dcterms:modified']").text = "2026-12-14T03:20:00Z"
    guide = opf.find(OPF + "guide")
    if guide is not None:
        opf.remove(guide)
    title, body = document(TITLE)
    body.set("class", "front")
    E(body, "p", {"class": "kicker"}).text = "阅读精选　 /　2026"
    E(body, "h1").text = TITLE
    E(body, "p").text = "第一期　·　35 篇文章　·　8 篇附全文中译"
    E(body, "a", href="nav.xhtml").text = "目录"
    blobs["EPUB/title.xhtml"] = xml(title)
    blobs["EPUB/book.css"] = (HERE / "theme/book.css").read_bytes()
    chars = set()
    for k, b in blobs.items():
        if k.endswith(".xhtml"):
            chars.update(plain(X.fromstring(b)))
    fonts, sources = build_fonts(chars)
    for n, (href, font) in enumerate(fonts.items()):
        blobs["EPUB/" + href] = font
        E(
            opf.find(OPF + "manifest"),
            OPF + "item",
            href=href,
            id=f"face{n}",
            attrib={"media-type": "font/" + Path(href).suffix[1:]},
        )
    blobs["EPUB/content.opf"] = xml(opf)
    book = out / (TITLE + ".epub")
    with zipfile.ZipFile(book, "w") as z:
        for k, v in blobs.items():
            info = zipfile.ZipInfo(k, (2026, 12, 14, 3, 20, 0))
            z.writestr(
                info, v, compress_type=zipfile.ZIP_STORED if k == "mimetype" else zipfile.ZIP_DEFLATED
            )
    save(out / "edits.json", changes)
    save(out / "headings.json", levels)
    save(out / "inputs.json", files)
    save(out / "fonts.json", sources)
    shutil.copytree(HERE / "licenses", out / "licenses", dirs_exist_ok=True)
    print(book, book.stat().st_size, digest(book.read_bytes()), len(changes), "edits")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("parent", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    build(args.parent, args.out)
