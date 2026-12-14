"""Headless reflow of the Calibre viewer's parsed *entire* EPUB, final layout in Chromium."""

import argparse
import re
from pathlib import Path
import subprocess
import tempfile
import zipfile
from urllib.parse import unquote, urlsplit

from lxml import etree as X
from playwright.sync_api import sync_playwright

from build import HERE, TITLE, LANG, EPUB, NS, digest, inputs, load, plain, save, xml

MODES = {"phone": (360, 780, 16), "wide": (900, 1060, 18), "night": (360, 780, 23)}
# use a common anchor from both editions, except where markup changed
SAMPLES = [
    (75, "opening", "body", ""),
    (75, "source", "pre", "#include"),
    (70, "warning", "body", ""),
    (70, "script", "pre", "#!/bin/bash"),
    (70, "indent", "pre", "parse_config() {"),
    (58, "terminal", "pre", "$sudo getconf"),
    (58, "comparison", "p,table", "Single thread with CAS"),
    (41, "outline", "h2,h3,h4", "文章结构"),
    (41, "depth", "h4,h6", "FocusedApplication"),
    (8, "table", "table", "标准拍照"),
    (49, "cli", "pre", "agent-browser open <url"),
    (60, "english", "#original li", "test case"),
    (60, "translation", "#translation", ""),
    (23, "transcript", "img", ""),
    (34, "interview", "body", ""),
    (34, "diagram", "img", ""),
    (36, "notes", "h2,h3,h4,h5", "References"),
    (48, "quotes", "#quotes-zh", ""),
    (21, "essay", "body", ""),
    (26, "advice", "p,h2", "最好的工程师痴迷"),
    (48, "brief", "body", ""),
    (37, "typescript", "pre", "import { query }"),
    (25, "pagewalk", "img", "2"),
    (59, "app", "img", "0"),
    (51, "quote", "blockquote", ""),
    (28, "url", "body", ""),
    (77, "editor", "#editor", ""),
    (35, "methods", "img", ""),
]
CAL = (
    "from calibre.srv.render_book import render;import sys;"
    "render(sys.argv[1],sys.argv[2],virtualize_resources=False,max_workers=1)"
)


def restore(v):
    if v.get("s") == "c":
        e = X.Comment(v["x"])
    else:
        e = X.Element(v["n"], nsmap=NS if v["n"] == "html" else None)
        for key, value, *ns in v.get("a", []):
            attr = {1: LANG, 2: EPUB}[ns[0]] if ns else key
            e.set(attr, value)
        e.text = v.get("x")
        for c in v.get("c", []):
            e.append(restore(c))
    e.tail = v.get("l")
    return e


def viewer(book, folder, tag, out):
    sha = digest(book.read_bytes())
    cmd = ["calibre-debug", "-c", CAL, str(book), str(folder)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    (out / f"calibre-{tag}.log").write_text(r.stdout + r.stderr)
    r.check_returncode()
    man = load(folder / "calibre-book-manifest.json")
    evidence = dict(argv=cmd, returncode=r.returncode, book=sha, spine=man["spine"], files={})
    with zipfile.ZipFile(book) as z:
        for path in man["spine"]:
            source = X.fromstring(z.read(path))
            tree = restore(load(folder / path)["tree"])
            assert plain(tree) == plain(source), path
            assert [plain(x) for x in tree.iter("code")] == [plain(x) for x in source.findall(".//{*}code")]
            assert tree.xpath("//img/@src") == source.xpath("//*[local-name()='img']/@src")
            evidence["files"][path] = dict(
                xhtml=digest(z.read(path)),
                tree=digest((folder / path).read_bytes()),
                body=digest(plain(tree.find("body")).encode()),
                codes=[digest(plain(c).encode()) for c in tree.findall(".//pre/code")],
            )
            (folder / path).write_bytes(xml(tree))
        css = "EPUB/book.css"
        sheet = (folder / css).read_bytes()
        expected = re.sub(
            rb"page-break-(\w+): (\w+);", rb"break-\1: \2; -webkit-column-break-\1: \2;", z.read(css)
        )
        assert sheet.endswith(expected)
        evidence["css"] = dict(original=digest(z.read(css)), viewer=digest(sheet))
        for path in z.namelist():
            if "/images/" in path or "/fonts/" in path:
                assert z.read(path) == (folder / path).read_bytes()
    return evidence


def measure(pw, folder, tag, mode, ids, evidence, out, shots):
    width, height, size = MODES[mode]
    errors = []
    browser = pw.chromium.launch(args=["--single-process", "--disable-gpu"])
    page = browser.new_page(
        viewport={"width": width, "height": height},
        device_scale_factor=1,
        color_scheme="dark" if mode == "night" else "light",
        service_workers="block",
    )
    prefix = "https://reader.invalid/"
    metrics = []

    def route(request):
        url = request.request.url
        path = (folder / unquote(urlsplit(url).path).lstrip("/")).resolve()
        if url.startswith(prefix) and path.is_relative_to(folder.resolve()) and path.is_file():
            mime = {".xhtml": "application/xhtml+xml", ".otf": "font/otf", ".ttf": "font/ttf"}.get(
                path.suffix
            )
            request.fulfill(path=path, content_type=mime)
        else:
            errors.append("blocked " + url)
            request.abort()

    page.route("**/*", route)
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type in ("error", "warning") else None)
    page.on("requestfailed", lambda req: errors.append(str(req.failure)))
    client = page.context.new_cdp_session(page)
    client.send("DOM.enable")
    client.send("CSS.enable")
    for path in evidence["spine"]:
        idx = ids.get(Path(path).stem, 0)
        page.goto(prefix + path)
        page.evaluate(
            """([size,dark])=>{
          const root=document.documentElement;
          root.style.fontSize=size+'px';
          root.style.backgroundColor=dark?'#1b1e20':'#fff';
          root.style.color=dark?'#e1e4e4':'#202525';
        }""",
            [size, mode == "night"],
        )
        result = page.evaluate((HERE / "layout.js").read_text())
        assert digest(result.pop("text").encode()) == evidence["files"][path]["body"], path
        assert [digest(c.encode()) for c in result.pop("code")] == evidence["files"][path]["codes"], path
        result.update(index=idx, chapter=path)
        fonts = {}
        doc = client.send("DOM.getDocument", {})["root"]["nodeId"]
        for sel in ["h1", "section p", "pre code", "strong", "p code"]:
            node = client.send("DOM.querySelector", {"nodeId": doc, "selector": sel})["nodeId"]
            if node:
                fonts[sel] = client.send("CSS.getPlatformFontsForNode", {"nodeId": node})["fonts"]
        result["usedFonts"] = fonts
        metrics.append(result)
        for i, key, selector, needle in SAMPLES:
            if i != idx:
                continue
            target = page.evaluate(
                """([sel,needle])=>{
              const list=Array.from(document.querySelectorAll(sel));
              const el=sel==='img'?list[Number(needle||0)]:list.find(e=>e.textContent.includes(needle));
              if(!el) return null;
              let y=sel==='body'?0:el.getBoundingClientRect().top+scrollY-16;
              if(needle==='parse_config() {'){
                const n=(Array.from(el.querySelectorAll('.line')).find(x=>x.textContent.startsWith(needle))||el.querySelector('code')).firstChild,range=document.createRange();
                range.setStart(n,n.data.indexOf(needle));
                range.collapse(true);
                y=range.getBoundingClientRect().top+scrollY-18;
              }
              window.scrollTo(0,y);
              return [el.tagName,scrollY,el.textContent.trim().slice(0,45)];
            }""",
                [selector, needle],
            )
            assert target, (idx, selector, needle)
            pathpng = Path("screenshots") / mode / f"{i:02d}-{key}-{tag}.png"
            page.screenshot(path=out / pathpng)
            shots.append(
                dict(
                    index=i,
                    chapter=path,
                    mode=mode,
                    edition=tag,
                    viewport=[width, height],
                    rootPx=size,
                    anchor=target,
                    selector=selector,
                    path=str(pathpng),
                    sha256=digest((out / pathpng).read_bytes()),
                    book=evidence["book"],
                )
            )
    browser.close()
    totals = {
        k: sum(len(r[k]) for r in metrics)
        for k in ("overflow", "overlap", "clipped", "missing", "copyMismatch", "innerTextMismatch")
    }
    save(
        out / f"layout-{tag}-{mode}.json",
        dict(
            engine=browser.version,
            mode=mode,
            book=evidence["book"],
            viewport=[width, height],
            rootPx=size,
            console=errors,
            totals=totals,
            chapters=metrics,
        ),
    )
    print(tag, mode, totals, "console", errors[:2], flush=True)
    return dict(
        version=browser.version,
        edition=tag,
        mode=mode,
        console=errors,
        totals=totals,
        selectionOmitsFinalLF=sum(len(x["selectionOmitsFinalLF"]) for x in metrics),
        images=sum(x["images"] for x in metrics),
        articles=sum(x["index"] != 0 for x in metrics),
    )


def run(parent, out):
    old, items, _ = inputs(parent)
    ids = {a["slug"]: a["index"] for a in items}
    shots, results, books = [], [], {}
    with sync_playwright() as pw:
        for tag, path in [("new", out / (TITLE + ".epub")), ("old", old)]:
            with tempfile.TemporaryDirectory(dir=HERE.parents[1] / ".epub-qa") as tmp:
                books[tag] = viewer(path, Path(tmp), tag, out)
                save(out / "calibre.json", books)
                for mode in MODES:
                    results.append(measure(pw, Path(tmp), tag, mode, ids, books[tag], out, shots))
                    save(out / "screenshots.json", shots)
                    save(out / "layout.json", results)
    assert len(shots) == len(SAMPLES) * len(MODES) * 2
    assert all(
        not r["console"] and r["images"] == 143 and r["articles"] == 35 and not any(r["totals"].values())
        for r in results
        if r["edition"] == "new"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("parent", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    run(args.parent, args.out)
