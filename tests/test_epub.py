"""Run with BOOK set to a real EPUB. The old issue deliberately fails."""

import hashlib
import os
from pathlib import Path
import re
import unittest
import zipfile

from lxml import etree as ET


class Issue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = zipfile.ZipFile(os.environ["BOOK"])
        cls.addClassCleanup(cls.book.close)
        cls.pages = {}
        for path in cls.book.namelist():
            if path.endswith(".xhtml"):
                t = ET.fromstring(cls.book.read(path))
                for x in t.iter():
                    if isinstance(x.tag, str):
                        x.tag = ET.QName(x).localname
                if t.find(".//article") is not None:
                    cls.pages[Path(path).stem] = t
        cls.css = cls.book.read("EPUB/book.css").decode()

    def article(self, prefix):
        return next(x for k, x in self.pages.items() if k.startswith(prefix))

    def test_hierarchy(self):
        self.assertEqual(len(self.pages), 35)
        for k, t in self.pages.items():
            with self.subTest(article=k):
                heads = [x for x in t.iter() if re.fullmatch("h[1-6]", str(x.tag))]
                self.assertEqual(sum(h.tag == "h1" for h in heads), 1)
                self.assertEqual(sum(h.text == heads[0].text for h in heads), 1)
                self.assertFalse(any(h.text == "原文" for h in heads))
                for x, y in zip(heads, heads[1:]):
                    self.assertLessEqual(int(y.tag[1]), 1 + int(x.tag[1]))
        self.assertIsNotNone(self.article("a641").find(".//h4"))

    def test_mixed_text(self):
        s = "".join(self.article("aae7").itertext())
        self.assertNotRegex(s, r"[⼀-⿕]|he110|hel1o|输人|�")
        self.assertIn("stdio.h›", s)
        self.assertIn("｝", s)
        self.assertNotIn("Atask", "".join(self.article("a6c79").itertext()))
        self.assertIn("A task", "".join(self.article("a6c79").itertext()))

    def test_inline_terminal_and_long_code(self):
        t = self.article("a984")
        self.assertEqual(t.find(".//section").get("id"), "editor")
        self.assertIn("DEFAULT_ITERATIONS", "".join(t.find(".//section").itertext()))
        script = next(
            "".join(x.itertext())
            for x in t.findall(".//pre/code")
            if "#!/bin/bash" in "".join(x.itertext())
        )
        self.assertEqual(
            hashlib.sha256(script.encode()).hexdigest(),
            "48aa64bba70d142ac6900d2f174b025742b25459af9410f89a5dd3a2479ae3fa",
        )
        self.assertFalse(any("# 文件名" in (x.text or "") for x in t.iter("h2")))
        self.assertTrue(self.article("a641").xpath("//p/code"))
        self.assertIn("white-space: pre-wrap", self.css)
        self.assertIn("font-variant-ligatures: none", self.css)
        self.assertIsNotNone(t.find(".//pre[@class='command']"))

    def test_layout(self):
        self.assertNotRegex(self.css, r"body\s*\{[^}]*overflow-wrap:\s*anywhere")
        for keyword in (
            "font-face",
            "table-layout",
            "word-break",
            "overflow-wrap",
            "blockquote",
            "em;",
            "h6",
        ):
            self.assertIn(keyword, self.css)
        self.assertEqual(len(self.article("a641").findall(".//table//tr")), 7)
        self.assertEqual(len(self.article("a129").findall(".//ul/li")), 12)
        self.assertIsNotNone(self.article("a0c90").find(".//blockquote"))
        self.assertEqual(len(self.article("a2c86").findall(".//table//tr")), 7)
        self.assertFalse(
            any(
                re.fullmatch(r"1\n2\n[\d\n]*", x.text or "")
                for x in self.article("a2c86").findall(".//pre/code")
            )
        )

    def test_notes_and_bilingual(self):
        t = self.article("a03316")
        self.assertEqual(len(t.findall(".//a[@{http://www.idpf.org/2007/ops}type='noteref']")), 8)
        self.assertEqual(len(t.findall(".//aside[@{http://www.idpf.org/2007/ops}type='footnote']")), 8)
        bi = [t for t in self.pages.values() if t.find(".//section[@id='translation']") is not None]
        self.assertEqual(len(bi), 8)
        for t in bi:
            self.assertEqual(t.find(".//section[@id='original']").get("lang"), "en")
            self.assertIsNotNone(t.find(".//a[@href='#translation']"))
        self.assertIn("AI 辅助译文", "".join(self.article("ad506").itertext()))
        self.assertIn("6eafe509526ca54fa0dc22297f32c949b639ed2e", "".join(self.article("a401").itertext()))

    def test_images_and_review_boundaries(self):
        self.assertEqual(sum(len(t.findall(".//img")) for t in self.pages.values()), 143)
        for t in self.pages.values():
            self.assertNotRegex(
                "".join(t.itertext()), r"(?i)classification:|process notes|\[unclear\]|裁片坐标|\^\[\d\]\^"
            )
        self.assertEqual(len(self.article("a0c90").findall(".//figcaption")), 25)
        self.assertNotIn("Classification", "".join(self.article("ab7d8").itertext()))

    def test_narrow_and_static(self):
        from fontTools.ttLib import TTFont
        import io

        for weight in ("Regular", "Bold"):
            self.assertIn(f"EPUB/fonts/ReaderHan-{weight}.otf", self.book.namelist())
            font = TTFont(io.BytesIO(self.book.read(f"EPUB/fonts/ReaderHan-{weight}.otf")))
            self.assertEqual(font["name"].getDebugName(6), "ReaderHan-" + weight)
            self.assertNotIn("fvar", font)
        self.assertIn("break-spaces", self.css)
        self.assertEqual(len(self.article("a641").findall(".//td[@data-column]")), 18)
        self.assertFalse(self.article("aef74").findall(".//section[@id='editor']//pre"))

    def test_source_heading_and_spacing(self):
        self.assertEqual(len(self.article("aa81").findall(".//section[@id='original']//h2")), 22)
        self.assertIn("Demystifying", self.article("ad506").find(".//section[@id='original']//h2").text)
        self.assertEqual(len(self.article("aef74").findall(".//section[@id='original']//h2")), 10)
        for i in ["a2c86", "aa81", "adc9", "a03316"]:
            self.assertNotRegex(
                "".join(self.article(i).itertext()), "和和|推迟到到|另外就就|互联网的的|核心争议争议"
            )

    def test_chinese_punctuation_after_emphasis(self):
        for prefix in ("a0c90", "a03316", "ae5a3", "aef74"):
            for element in self.article(prefix).findall(".//section[@id='original']//strong"):
                self.assertNotRegex(element.tail or "", r'^ +["]?[，。、！？：；]')

    def test_byline_date(self):
        page = self.article("afc58")
        date = page.find(".//p[@class='byline']/time")
        self.assertIsNotNone(date)
        self.assertEqual(date.get("datetime"), "2026-01-14")
        self.assertEqual(date.text, "2026-01-14")
        self.assertEqual(date.get("data-source-published"), "2026-01-14T00:14:04.381000+00:00")

    def test_short_byline_links_stay_together(self):
        self.assertRegex(self.css, r"\.byline a\s*\{[^}]*white-space:\s*nowrap")
