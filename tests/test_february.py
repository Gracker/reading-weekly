import os
from pathlib import Path
import sys
import unittest
import zipfile

from lxml import etree as X
from markdown_it import MarkdownIt

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools/epub/february"))
from binding import BOOK, W, SRC, IDS, TRANS, ITEMS, package, sha, BASE, FIELDS, load

OLD = os.getenv("FEB_BASELINE")=="1"
def text(i,n):
    p=(W/"public" if OLD else SRC)/f"a{i:02}"/(n+".md")
    if OLD:
        assert sha(p)==BASE[str(i)]["public"][str(p)]
    return p.read_text()

def plain(el):
    return "".join(el.itertext())

def section(root,n):
    return root.find(f".//{{*}}section[@id='{n}']")

def page(z,i):
    return X.fromstring(z.read(f"EPUB/a{i:02}.xhtml"))

def blocks(p):
    return [tok.content for tok in MarkdownIt().enable("table").parse(p.read_text())
            if tok.type in {"code_block","fence"}]

class Regression(unittest.TestCase):
    def test_45_full_preface(self):
        raw=(package(45)/"translation.md").read_text()
        s=text(45,"translation")
        for v in ["### 一场来自未来的金融史思想实验","# **前言**","利空","以下是一个情景，不是预测",
                  "Alap Shah 提出了这个问题","另外两篇","左尾风险","2028 年 6 月的宏观备忘录"]:
            self.assertIn(v,raw)
            self.assertTrue(v in s.split("\n---\n")[0],"前言缺 "+v)
        self.assertTrue(s.startswith(raw.replace("r=1g6uar&utm_campaign=post&utm_medium=web&","")[raw.index("### 一场来自未来的金融史思想实验"):].split("\n---\n")[0]))

    def test_56_negation(self):
        self.assertIn("## An Art, not a Science",text(56,"original"))
        self.assertTrue("## 是艺术，不是科学" in text(56,"translation"),"译题否定缺失")

class Book(unittest.TestCase):
    def test_yaml(self):
        from edition import strip_yaml
        for x in ["前言\n---\n正文","---\n前言\n---\n正文","---\ntitle: [bad\n---\n正文",
                  "---\ntitle: text\n小说: 正文\n---\n尾","---\nauthor: A\n",
                  (package(45)/"translation.md").read_text()]:
            self.assertEqual(strip_yaml(x),x)
        self.assertEqual(strip_yaml("---\ntitle: A\nauthor: B\n---\n前言\n---\n尾"),"前言\n---\n尾")

    def test_edition_and_languages(self):
        with zipfile.ZipFile(BOOK) as z:
            self.assertEqual(sorted(n for n in z.namelist() if n.startswith("EPUB/a") and n.endswith(".xhtml")),
                             [f"EPUB/a{i:02}.xhtml" for i in IDS])
            self.assertEqual(len({a["source_id"] for a in ITEMS}),43)
            for a in ITEMS:
                i=a["index"]
                p=page(z,i)
                self.assertEqual(p.find(".//{*}article").get("data-source-id"),a["id"])
                self.assertEqual(set(load(SRC/a["id"]/"source.json")),FIELDS)
                self.assertEqual(section(p,"original").get("lang"),"en" if i in TRANS else "zh-CN")
                self.assertEqual(section(p,"translation") is not None,i in TRANS)
                if i in TRANS:
                    self.assertEqual(section(p,"translation").get("lang"),"zh-CN")
                    for k in ["original","translation"]:
                        self.assertIsNotNone(p.find(f".//{{*}}a[@href='#{k}']"))
            for t in ["一场来自未来的金融史思想实验","前言","以下是一个情景，不是预测","左尾风险","另外两篇","2028 年 6 月的宏观备忘录"]:
                self.assertIn(t,plain(section(page(z,45),"translation"))[:700])
            self.assertIn("是艺术，不是科学",[plain(n) for n in section(page(z,56),"translation").iter() if X.QName(n).localname.startswith("h")])

    def test_empty_editor(self):
        empty=[]
        with zipfile.ZipFile(BOOK) as z:
            for i in IDS:
                e=section(page(z,i),"editor")
                if not text(i,"editor").strip():
                    empty.append(i)
                    self.assertIsNone(e)
                else:
                    self.assertTrue(plain(e.find("{*}div")).strip())
        self.assertEqual(len(empty),13)

    def test_timestamp(self):
        with zipfile.ZipFile(BOOK) as z:
            for a in ITEMS:
                t=page(z,a["index"]).find(".//{*}time")
                stamp=a["source"]["published"]
                if not stamp:
                    self.assertIsNone(t)
                else:
                    self.assertEqual(t.get("datetime"),stamp[:10])
                    self.assertEqual(t.text,stamp[:10])
                    self.assertEqual(t.get("data-source-published",t.text),stamp)

    def test_source_bytes(self):
        nc=ni=0
        with zipfile.ZipFile(BOOK) as z:
            for a in ITEMS:
                i=a["index"]
                p=page(z,i)
                for file in a["files"]:
                    if file.startswith("images/"):
                        self.assertTrue(z.read("EPUB/"+a["id"]+"/"+file)==(package(i)/file).read_bytes()==(SRC/a["id"]/file).read_bytes())
                        ni+=1
                    if file in ("original.md","translation.md"):
                        actual=[plain(e) for e in section(p,Path(file).stem).findall(".//{*}pre/{*}code")]
                        self.assertEqual(actual,blocks(package(i)/file))
                        self.assertEqual(actual,blocks(SRC/a["id"]/file))
                        nc+=len(actual)
        self.assertEqual((nc,ni),(208,226))

    def test_kotlin_continuations(self):
        import tempfile
        from binding import QA, CORE
        from reader import attach, BASE_URL, kotlin_rows, check_kotlin, sync_playwright

        with tempfile.TemporaryDirectory(dir=QA) as tmp, zipfile.ZipFile(BOOK) as z, sync_playwright() as pw:
            folder=Path(tmp).resolve()
            for name in z.namelist():
                if name in ("EPUB/a04.xhtml","EPUB/book.css","EPUB/february.css") or name.startswith(
                        ("EPUB/fonts/","EPUB/a04/images/","EPUB/diagrams/")):
                    z.extract(name,folder)
            expected=blocks(package(4)/"original.md")
            browser=pw.chromium.launch(args=["--single-process","--disable-gpu"])
            pg=browser.new_page(viewport={"width":360,"height":780},color_scheme="dark",
                                offline=True,service_workers="block")
            events=[]
            attach(pg,folder,events)
            pg.goto(BASE_URL+"EPUB/a04.xhtml")
            for px in (23,24):
                with self.subTest(rootPx=px):
                    pg.evaluate("size=>document.documentElement.style.fontSize=size+'px'",px)
                    layout=pg.evaluate((CORE/"layout.js").read_text())
                    self.assertEqual(layout["code"],expected)
                    self.assertEqual(layout["selectionOmitsFinalLF"],list(range(len(expected))))
                    for key in ("innerTextMismatch","copyMismatch","overflow","overlap","clipped","missing"):
                        self.assertEqual(layout[key],[])
                    check_kotlin(kotlin_rows(pg))
            self.assertEqual(events,[])
            browser.close()

    def test_keycap_shaping(self):
        import tempfile
        from binding import QA
        from reader import BASE_URL, attach, keycap_runs, check_keycaps, sync_playwright

        with tempfile.TemporaryDirectory(dir=QA) as tmp, zipfile.ZipFile(BOOK) as z, sync_playwright() as pw:
            folder=Path(tmp).resolve()
            for name in z.namelist():
                if name in ("EPUB/a69.xhtml","EPUB/a30.xhtml","EPUB/book.css","EPUB/february.css") or \
                        name.startswith(("EPUB/fonts/","EPUB/a69/images/","EPUB/a30/images/")):
                    z.extract(name,folder)
            browser=pw.chromium.launch(args=["--single-process","--disable-gpu"])
            pg=browser.new_page(viewport={"width":900,"height":900},offline=True,service_workers="block")
            events=[]
            client=attach(pg,folder,events)
            for i in (30,69):
                with self.subTest(article=i):
                    pg.goto(BASE_URL+f"EPUB/a{i}.xhtml")
                    rows=keycap_runs(pg,client)
                    check_keycaps(i,rows)
                    self.assertEqual(pg.locator("body").text_content(),plain(page(z,i).find("{*}body")))
            self.assertEqual(events,[])
            browser.close()

    def test_svg_sources_and_view(self):
        with zipfile.ZipFile(BOOK) as z:
            opf=X.fromstring(z.read("EPUB/content.opf"))
            linked={e.get("href") for e in opf.findall(".//{*}link[@rel='dcterms:source']")}
            self.assertEqual(linked,{f"a71/images/{k}.svg" for k in ("01","02","22")})
            for name in linked:
                reader=name[:-4]+"-reader.svg"
                self.assertIsNotNone(opf.find(f".//{{*}}item[@href='{reader}']"))
                self.assertIn(reader.encode(),z.read("EPUB/a71.xhtml"))
                original=z.read("EPUB/"+name)
                rendered=z.read("EPUB/"+reader)
                self.assertEqual(plain(X.fromstring(original).find(".//{*}text")) if name.endswith("22.svg") else b"",
                                 plain(X.fromstring(rendered).find(".//{*}text")) if name.endswith("22.svg") else b"")
                if name.endswith("22.svg"):
                    self.assertIn(b"SymbolsNerdFont",original)
                    self.assertNotIn(b"@font-face",rendered)
                    self.assertIn("❯",rendered.decode())
                else:
                    self.assertEqual(rendered.replace(b'id="svg-',b'id="').replace(b'url(#svg-',b'url(#'),original)

    def test_footnotes_and_captions(self):
        with zipfile.ZipFile(BOOK) as z:
            for part in ("original","translation"):
                el=section(page(z,70),part)
                ref=el.find(".//{*}a[@class='ref']")
                aside=el.find(".//{*}aside[@class='foot']")
                self.assertEqual("#"+aside.get("id"),ref.get("href"))
                self.assertEqual(aside.find(".//{*}a[@class='back']").get("href"),"#"+ref.get("id"))
            self.assertEqual(len(section(page(z,65),"translation").findall(".//{*}aside[@class='supplement']")),11)
            for i,t in ((46,"10–40%"),(65,"会议联系人示例"),(71,"抓取器解析设置"),(79,"ZOE")):
                supplements=section(page(z,i),"translation").xpath(".//*[@class='supplement']")
                self.assertTrue(any(t in plain(p) for p in supplements),(i,t))
