"""Independent package and fidelity checks. Runs without any reader or network."""

import argparse
from collections import Counter
from io import BytesIO
from pathlib import Path
import posixpath
import re
import subprocess
from urllib.parse import urlsplit, unquote
import zipfile

from fontTools.ttLib import TTFont
from PIL import Image
from lxml import etree as X, html as H

from build import TITLE, EPUB, MONTH, inputs, load, save, plain
from issue import MD, BOUNDS, GUTTERS, digest, edit


def verified_content(a, root, log):
    checks = []
    for part, doc in a["docs"].items():
        i = a["index"]
        sec = root.find(f".//section[@id='{part}']")
        assert [m.get("src") for m in sec.iter("img")] == [a["slug"] + "/" + p for p in doc["refs"]]
        raw = (MONTH / "articles" / a["slug"] / (part + ".md")).read_text()
        corrected = edit(a, part, raw, log)
        # Independently compare the Markdown text projection, excluding added labels.
        projected = H.fragment_fromstring(MD.render(corrected), create_parent="div")
        body = sec.find("div")
        extra = body.xpath(".//figcaption/b[1]|.//p[@class='label']")
        for e in extra:
            e.getparent().text = e.tail
            e.getparent().remove(e)

        def norm(el):
            return "".join(plain(el).split())

        assert norm(body) == norm(projected), (i, part)
        expected_inline = [plain(c) for c in projected.xpath(".//code[not(parent::pre)]")]
        assert [plain(c) for c in body.xpath(".//code[not(parent::pre)]")] == expected_inline
        # Only these explicitly identified non-author regions can lose a pre block.
        exceptions = []
        if part == "original":
            exceptions = BOUNDS.get(str(i), []).copy()
            if i == 59:
                exceptions.extend([(14, 244), (595, 799)])
        if part == "editor":
            exceptions = {30: [(13, 58)], 51: [(13, 22), (30, 52)], 77: [(9, 33), (60, 79)]}.get(i, [])
        source = []
        skipped = []
        for token in MD.parse(raw):
            if token.type not in {"code_block", "fence"}:
                continue
            n = token.map[0] + 1
            record = dict(
                line=n, end=token.map[1], length=len(token.content), sha256=digest(token.content.encode())
            )
            if any(start <= n <= token.map[1] <= end for start, end in exceptions):
                skipped.append(dict(record, reason="editor image transcript"))
            elif i == 58 and part == "original" and n in GUTTERS:
                skipped.append(dict(record, reason="detached line numbers"))
            else:
                source.append(record)
        rendered = [digest(plain(c).encode()) for c in body.xpath(".//pre[not(@class='command')]/code")]
        assert [c["sha256"] for c in source] == rendered, (i, part)
        checks.append(
            dict(
                index=i,
                part=part,
                publicSha256=doc["sha256"],
                projectedText=digest(norm(body).encode()),
                inlineCode=len(expected_inline),
                blocks=source,
                rendered=rendered,
                excepted=skipped,
                promotedCommands=len(body.xpath(".//pre[@class='command']")),
            )
        )
    return checks


def verify(parent, out):
    old, stage, files = inputs(parent)
    assert load(out / "inputs.json") == files
    assert not subprocess.check_output(
        ["git", "status", "--porcelain", "--", "months/2026-01"], cwd=MONTH.parents[1]
    )
    prev = load(parent / "verified.json")
    book = out / (TITLE + ".epub")
    summary = dict(
        book=str(book),
        bytes=book.stat().st_size,
        sha256=digest(book.read_bytes()),
        parent=digest(old.read_bytes()),
        files=sum(len(a["files"]) for a in files),
    )
    hitlist = []
    allowed = Counter((h["area"], h["file"], h["kind"], h["match"]) for h in prev["privacy_hits"])

    def scan(area, name, text):
        assert "cubox.pro/" not in text and "file:///" not in text
        for key, pat in prev["privacy_rules"].items():
            for line in text.splitlines():
                for found in re.finditer(pat, line, re.I):
                    k = (area, name, key, found[0])
                    if (
                        key == "private"
                        and name == "EPUB/ae5a3922fd28b626a.xhtml"
                        and found[0] == "~/.claude/projects/"
                    ):
                        # New token span ends just before the Chinese comma.
                        (k,) = [
                            old
                            for old in allowed
                            if old[:3] == k[:3] and old[3].startswith(found[0] + "，")
                        ]
                    if (
                        key == "phone"
                        and name == "EPUB/a2b1f00060a778dd7.xhtml"
                        and found[0] == "14705174979"
                        and '<a href="https://www.zhihu.com/question/14705174979">https://www.zhihu.com/question/14705174979</a>'
                        in line
                        and line.count(found[0]) == 2
                        and line.index(found[0]) == found.start()
                    ):
                        # One *additional* occurrence is the href of the already checked public URL.
                        assert allowed[k] > 0
                        allowed[k] += 1
                    assert allowed[k] > 0, k
                    allowed[k] -= 1
                    hitlist.append(dict(file=name, category=key, match=found[0], baseline="verified.json"))

    xml, fonts, images = {}, [], {}
    with zipfile.ZipFile(book) as z:
        names = z.namelist()
        assert len(set(names)) == len(names) and z.testzip() is None
        assert names[0] == "mimetype" and z.read(names[0]) == b"application/epub+zip"
        assert z.infolist()[0].compress_type == zipfile.ZIP_STORED and not z.infolist()[0].extra
        for n in names:
            assert not n.startswith("/") and ".." not in n.split("/") and "\\" not in n
            if n.endswith((".xml", ".opf", ".css", ".xhtml")):
                data = z.read(n)
                scan("epub", n, data.decode())
                if n.endswith(".css"):
                    continue
                t = X.fromstring(data, X.XMLParser(resolve_entities=False, no_network=True))
                for x in t.iter():
                    if isinstance(x.tag, str):
                        x.tag = X.QName(x).localname
                ids = t.xpath("//@id")
                assert len(ids) == len(set(ids))
                xml[n] = t
        path = xml["META-INF/container.xml"].find(".//rootfile").get("full-path")
        opf = xml[path]
        assert opf.findtext(".//title") == TITLE and opf.findtext(".//language") == "zh-CN"
        assert opf.find(".//identifier").get("id") == opf.get("unique-identifier")
        manifest = opf.findall(".//item")
        man = {x.get("id"): "EPUB/" + x.get("href") for x in manifest}
        assert len(man) == len(manifest) == len(set(man.values()))
        assert set(man.values()) | {path, "mimetype", "META-INF/container.xml"} == set(names)
        spine = [x.get("idref") for x in opf.findall(".//itemref")]
        assert spine == prev["spine"] == ["titlepage", "nav"] + [a["slug"] for a in stage]
        nav = xml[man["nav"]]
        assert [x.get("id") for x in manifest if x.get("properties") == "nav"] == ["nav"]
        assert nav.find(".//nav").get(EPUB) == "toc"
        assert [(x.get("href"), x.text) for x in nav.iter("a")] == [
            (a["slug"] + ".xhtml", a["meta"]["title"]) for a in stage
        ]
        assert [x.text for x in nav.iter("span")] == list(prev["chapters"])
        local = 0
        chars = set()
        refs = []
        fallbacks = set()
        for k, t in xml.items():
            if not k.endswith(".xhtml"):
                continue
            assert not t.xpath(
                "//script|//iframe|//object|//form|//embed|//style|//@*[starts-with(name(),'on')]"
            )
            text = plain(t)
            chars.update(text)
            chars.update("".join(t.xpath("//@alt")))
            assert not re.search(
                r"[\uFFFD⼀-⿕]|锟斤拷|Ã.|Â.|Process notes|Classification:|\[unclear\]", text
            )
            assert all(x.get("alt") for x in t.iter("img"))
            for val in t.xpath("//@href|//@src"):
                u = urlsplit(val)
                if u.scheme:
                    assert u.scheme in ("https", "http", "mailto") and not u.username
                    continue
                assert not u.netloc
                dest = (
                    posixpath.normpath(posixpath.join(posixpath.dirname(k), unquote(u.path)))
                    if u.path
                    else k
                )
                assert dest in names, (k, dest)
                if u.fragment:
                    assert unquote(u.fragment) in xml[dest].xpath("//@id")
                local += 1
            refs.extend("EPUB/" + s for s in t.xpath("//img/@src"))
        for item in manifest:
            k = man[item.get("id")]
            mime = item.get("media-type")
            data = z.read(k)
            if mime.startswith("image/"):
                im = Image.open(BytesIO(data))
                assert Image.MIME[im.format] == mime
                assert not im.getexif().get_ifd(34853) and not set(im.getexif()) & {42032, 42033}
                for j in range(getattr(im, "n_frames", 1)):
                    im.seek(j)
                    im.load()
                images[k] = dict(
                    format=im.format,
                    size=list(im.size),
                    sha256=digest(data),
                    frames=getattr(im, "n_frames", 1),
                )
                assert images[k] == prev["images"][k]
                scan(
                    "image_metadata",
                    k,
                    str(dict(im.getexif()))
                    + " "
                    + str({n: v for n, v in im.info.items() if isinstance(v, str)}),
                )
                if item.get("fallback"):
                    assert mime == "image/webp" and man[item.get("fallback")].endswith(".png")
                    fallbacks.add(man[item.get("fallback")])
            elif mime.startswith("font/"):
                assert mime == "font/" + Path(k).suffix[1:]
                font = TTFont(BytesIO(data))
                (src,) = [r for r in load(out / "fonts.json") if "EPUB/" + r["href"] == k]
                assert src["sha256"] == digest(data) and src["weight"] == font["OS/2"].usWeightClass
                assert (
                    "fvar" not in font
                    and "CFF2" not in font
                    and font["name"].getDebugName(6) == Path(k).stem
                )
                assert (out / "licenses" / src["license"]).read_text() == font["name"].getDebugName(13)
                fonts.append((k, set(font.getBestCmap())))
            else:
                assert mime == {".xhtml": "application/xhtml+xml", ".css": "text/css"}[Path(k).suffix]
        css = z.read(man["style"]).decode()
        assert set(re.findall(r'url\("([^"]+)"\)', css)) == {k[5:] for k, cmap in fonts}
        assert len(fonts) == 4 and len({digest(str(sorted(cmap)).encode()) for _, cmap in fonts}) == 2
        assert len(set(refs)) == 135 and len(refs) == 143
        assert set(refs) | fallbacks == set(images) and len(fallbacks) == prev["fallback_png"]
        assert [k for k in refs if k not in prev["images"]] == []
    effective = {ord(c) for c in chars if c not in "\t\n\r"}
    fallback = effective - set.union(*(cmap for _, cmap in fonts))
    assert not any(0x3400 <= n <= 0x9FFF for n in fallback)
    support = {}
    for fn in [
        "Apple Color Emoji.ttc",
        "Apple Symbols.ttf",
        "Supplemental/STIXTwoMath.otf",
        "Supplemental/Arial Unicode.ttf",
    ]:
        cmap = TTFont(Path("/System/Library/Fonts") / fn, fontNumber=0, lazy=True).getBestCmap()
        support[fn] = "".join(map(chr, sorted(fallback.intersection(cmap))))
        fallback.difference_update(cmap)
    assert not fallback, list(map(chr, fallback))
    log = []
    sections = []
    tids = []
    for a in stage:
        i = a["index"]
        t = xml[man[a["slug"]]]
        article = t.find("./body/article")
        assert article.get("data-source-id") == a["id"]
        assert plain(article.find("header/h1")) == a["meta"]["title"]
        stamp = article.find("header/p[@class='byline']/time")
        published = a["meta"]["published"]
        if published:
            assert stamp.get("datetime") == stamp.text == published[:10]
            assert stamp.get("data-source-published") == (published if published != stamp.text else None)
        else:
            assert stamp is None
        assert plain(article.find("header/p[@class='abstract']")) == a["summary"]
        assert [sec.get("id") for sec in article.findall("section")] == list(a["docs"])
        if "translation" in a["docs"]:
            tids.append(a["id"])
        if i == 70:
            assert article.find("section").get("id") == "editor"
        if i in (70, 49, 41, 75):
            assert (
                plain(article.find("section[@id='editor']/div")).strip()
                == plain(
                    H.fragment_fromstring(
                        MD.render((MONTH / "articles" / a["slug"] / "editor.md").read_text()),
                        create_parent="div",
                    )
                ).strip()
            )
        if i == 48:
            assert "本书编者补充的 AI 辅助译文，不属于原文作者的译文" in plain(
                article.find("section[@id='quotes-zh']")
            )
        sections.extend(verified_content(a, article, log))
    assert tids == prev["translation_ids"] and len(tids) == 8
    edits = load(out / "edits.json")
    assert log == [e for e in edits if e["kind"] not in ("命令排版", "篇头日期")]
    dates = [e for e in edits if e["kind"] == "篇头日期"]
    assert len(dates) == 1 and dates[0]["index"] == 28
    date = dates[0]
    assert date["before"] == next(a for a in stage if a["index"] == 28)["meta"]["published"]
    assert date["after"] == date["before"][:10]
    commands = [e for e in edits if e["kind"] == "命令排版"]
    assert len(commands) == 4
    for e in commands:
        slug = next(a["slug"] for a in stage if a["index"] == e["index"])
        assert e["before"] == e["after"] and e["before"] in [
            plain(c) for c in xml[man[slug]].xpath("//pre[@class='command']/code")
        ]
        with zipfile.ZipFile(old) as original:
            assert e["before"] in plain(X.fromstring(original.read(man[slug])))
    log = edits
    summary.update(
        spine=spine,
        articles=len(stage),
        translationIds=tids,
        localLinks=local,
        zipEntries=len(names),
        uniqueImages=len(set(refs)),
        references=len(refs),
        fallbackPNG=len(fallbacks),
        gif=prev["gif"],
        fonts=[k for k, _ in fonts],
        codepoints=len(effective),
        systemFallback=support,
        uncovered=[],
        privacyRuleCount=len(prev["privacy_rules"]),
        baselineMatches=len(hitlist),
        unrecognized=[],
        changes=dict(Counter(h["kind"] for h in log)),
        codeBlocks=sum(len(s["blocks"]) for s in sections),
        inlineCode=sum(s["inlineCode"] for s in sections),
        nonSourceBlocks=sum(len(s["excepted"]) for s in sections),
        parts=len(sections),
    )
    save(out / "integrity.json", summary)
    save(out / "media.json", images)
    save(out / "fidelity.json", sections)
    save(out / "privacy.json", hitlist)
    print(
        summary["sha256"],
        summary["articles"],
        summary["codeBlocks"],
        len(refs),
        "references",
        len(hitlist),
        "known hits",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("parent", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    verify(args.parent, args.out)
