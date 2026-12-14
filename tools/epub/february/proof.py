"""Independent read-back. Never call the page assembler, its edit functions or a January checker."""
import difflib
import io
import re
import zipfile
from collections import Counter
from urllib.parse import urlsplit
from lxml import etree as X, html as H
from markdown_it import MarkdownIt
from PIL import Image
from fontTools.ttLib import TTFont
from binding import *

M=MarkdownIt("commonmark",{"html":True}).enable("table")
def plain(el):
    return "".join(el.itertext())
def parse(raw):
    root=X.fromstring(raw)
    for el in root.iter():
        el.tag=X.QName(el).localname
    return root

def check_package(z):
    files=z.namelist()
    final=load(OUT/"final-manifest.json")
    assert z.testzip() is None and len(set(files))==len(files)
    assert files[0]=="mimetype" and not z.getinfo(files[0]).compress_type and z.read(files[0])==b"application/epub+zip"
    assert final["entries"]=={k:sha(z.read(k)) for k in files}
    assert sha(BOOK)==final["epub_sha256"] and z.read("EPUB/book.css")== (CORE/"theme/book.css").read_bytes()
    assert parse(z.read("META-INF/container.xml")).find(".//rootfile").get("full-path")=="EPUB/content.opf"
    opf=parse(z.read("EPUB/content.opf"))
    assert opf.findtext("metadata/title")==TITLE and opf.findtext("metadata/language")=="zh-CN"
    entries={v.get("id"):v.get("href") for v in opf.findall("manifest/item")}
    linked=opf.findall("metadata/link")
    assert len(entries)==len(opf.find("manifest"))==len(set(entries.values()))
    assert len(linked)==3 and all(v.get("rel")=="dcterms:source" and v.get("media-type")=="image/svg+xml" for v in linked)
    assert set(files[3:])=={"EPUB/"+k for k in [*entries.values(),*(v.get("href") for v in linked)]}
    types={".jpeg":"image/jpeg",".jpg":"image/jpeg",".png":"image/png",".gif":"image/gif",".webp":"image/webp",
           ".xhtml":"application/xhtml+xml",".svg":"image/svg+xml",".css":"text/css",".ttf":"font/ttf",".otf":"font/otf"}
    for v in opf.find("manifest"):
        assert v.get("media-type")==types[Path(v.get("href")).suffix]
    spine=[entries[x.get("idref")] for x in opf.find("spine")]
    assert len(spine)==len(set(spine))==45
    roots={k:parse(z.read("EPUB/"+k)) for k in spine}
    assert spine[:2]==["title.xhtml","nav.xhtml"]
    assert set(spine[2:])=={q["id"]+".xhtml" for q in ITEMS}
    assert spine[2:]==[a["href"] for a in final["articles"]]
    nav=roots["nav.xhtml"]
    assert opf.find("manifest/item[@properties='nav']").get("href")=="nav.xhtml"
    for k in spine[:2]:
        assert roots[k].findtext("head/title")==plain(roots[k].find(".//h1"))==TITLE
    groups={plain(li.find("span")):li.xpath("./ol/li/a/@href") for li in nav.xpath("//nav/ol/li")}
    assert all(groups.values()) and sum(groups.values(),[])==spine[2:]
    assert [plain(t) for t in nav.iter("a")]==[plain(roots[k].find(".//h1")) for k in spine[2:]]
    links=0
    for path,root in roots.items():
        ids=root.xpath("//@id")
        assert len(ids)==len(set(ids)) and len(list(root.iter("h1")))==1
        assert not root.xpath("//script|//iframe|//details|//form|//*[@onclick or @onerror]")
        assert all(t in entries.values() for t in root.xpath("//img/@src|//source/@srcset|//link/@href"))
        for a in root.xpath("//a[@href]"):
            ref=a.get("href")
            if urlsplit(ref).scheme:
                assert urlsplit(ref).scheme in ("https","http","mailto")
            else:
                k,sep,fragment=ref.partition("#")
                target=roots[k or path]
                assert not sep or fragment in target.xpath("//@id")
                links+=1
        for table in root.xpath("//table[@class='compare']"):
            labels=[plain(t) for t in table.iter("th")]
            assert all(t.get("scope")=="col" for t in table.iter("th"))
            for row in table.xpath("./tbody/tr"):
                assert [v.get("data-column","") for v in row]==labels
    counts=Counter(X.QName(el).localname for x in roots.values() for el in x.iter())
    save(OUT/"package.json",dict(book=sha(BOOK),crc="ok",first=files[0],entries=len(files),manifest=len(entries),linked_sources=len(linked),
                                 spine=spine,groups=groups,internal_links=links,counts=counts))
    return roots

def codes(text):
    raw=text.splitlines(True)
    return [dict(line=t.map[0]+1,end=t.map[1],kind=t.type,language=t.info,sha256=sha(t.content),
                 raw=sha("".join(raw[t.map[0]:t.map[1]])),chars=len(t.content),bytes=len(t.content.encode()))
            for t in M.parse(text) if t.type in ("fence","code_block")]

def replay(before,delta):
    lines=before.splitlines(True)
    for change in reversed(delta):
        p=change["before_line"]-1
        n=len(change["removed"].splitlines())
        assert "".join(lines[p:p+n])==change["removed"]
        lines[p:p+n]=change["added"].splitlines(True)
    return "".join(lines)

def provenance(z,roots):
    stage=W/"stage-audit.json"
    assert sha(stage)==load(R/"baseline.json")["inputs"][str(stage)]
    audit=load(stage)
    changes={(x["index"],x["file"]):x for x in load(R/"changes.json")}
    edits=load(OUT/"edits.json")
    used=[]
    projected=[]
    images=[]
    blocks=[]
    refs=[]
    compat=load(OUT/"compatibility.json")
    for x in compat["images"]:
        orig=z.read("EPUB/"+x["path"])
        copy=z.read("EPUB/"+x["display"])
        assert sha(orig)==x["original"] and sha(copy)==x["rendition"]
        if "ids" in x:
            for key in x["ids"]:
                copy=copy.replace(("svg-"+key).encode(),key.encode())
            assert copy==orig
        else:
            assert orig.replace(x["removed_rule"].encode(),b"")==copy and b"https://asciinema.org/fonts/" not in copy
    for a in ITEMS:
        i=a["index"]
        ident=a["id"]
        raw=BASE[str(i)]
        d=SRC/ident
        old=W/"public"/ident
        pkg=package(i)
        page=roots[ident+".xhtml"]
        art=page.find(".//article")
        meta=load(d/"source.json")
        assert set(meta)==FIELDS and meta==a["source"] and sha(d/"source.json")==sha(old/"source.json")
        assert plain(art.find("header/h1"))==meta["title"]
        by=art.find("header/p[@class='byline']")
        assert plain(by).startswith(("、".join(meta["author"]) if isinstance(meta["author"],list) else meta["author"])+" · ")
        assert by.find("a").get("href")==meta["canonical_url"]
        assert plain(art.find("header/p[@class='abstract']"))==(d/"summary.md").read_text().strip()
        archive=Path(raw["archive"]["path"])
        assert sha(archive)==raw["archive_sha256"]
        for k,v in {**raw["public"],**raw["package_text"]}.items():
            assert sha(Path(k))==v,k
        info=dict(index=i,archive=archive,archive_sha256=sha(archive),package=pkg,package_text=raw["package_text"],
                  public=old,source_id=a["source_id"],raw_coverage="archive identity; complete bound package is text and image authority",
                  sections={},files={})
        for fn,record in a["files"].items():
            file=d/fn
            baseline=old/fn
            prior=sha(baseline) if baseline.exists() else None
            assert sha(file)==record["sha256"]
            if (i,fn) in changes:
                c=changes[i,fn]
                assert prior==c["before"] and sha(file)==c["after"]
                assert replay(baseline.read_text() if prior else "",c["edits"])==file.read_text()
                used.append((i,fn))
            else:
                assert prior==sha(file) or (fn=="editor.md" and prior is None and not file.read_bytes())
            info["files"][fn]=dict(old=prior,projection=sha(file))
            if fn.startswith("images/"):
                data=z.read("EPUB/"+ident+"/"+fn)
                assert data==(pkg/fn).read_bytes()==file.read_bytes()==baseline.read_bytes()
                item=dict(path=ident+"/"+fn,package=sha(pkg/fn),projection=sha(file),epub=sha(data),bytes=len(data))
                if fn.endswith(".svg"):
                    assert X.QName(X.fromstring(data)).localname=="svg"
                    item["format"]="SVG"
                else:
                    with Image.open(io.BytesIO(data)) as im:
                        item.update(format=im.format,frames=getattr(im,"n_frames",1),size=im.size)
                        assert im.format=={".gif":"GIF",".jpg":"JPEG",".jpeg":"JPEG",".png":"PNG",".webp":"WEBP"}[file.suffix]
                        for frame in range(item["frames"]):
                            im.seek(frame)
                            im.load()
                images.append(item)
                continue
            if fn in ("source.json","summary.md"):
                continue
            part=file.stem
            sec=art.find(f"section[@id='{part}']")
            text=file.read_text()
            if not text.strip():
                assert fn=="editor.md" and sec is None
                continue
            div=sec.find("div")
            lines=text.splitlines(True)
            section={}
            if part!="editor":
                source=(pkg/fn).read_text()
                prev=baseline.read_text()
                delta=list(difflib.unified_diff(source.splitlines(),prev.splitlines(),n=0))
                bound=audit[str(i)][fn]
                assert sha(pkg/fn)==bound["before"] and prior==bound["after"] and delta==bound["diff"]
                section.update(source=sha(source),prior=prior,prior_diff=sha(json.dumps(delta)),diff_hunks=sum(s.startswith("@@ ") for s in delta),
                               projection=sha(text),repair=(i,fn) in changes)
                p,q,r=codes(source),codes(prev),codes(text)
                actual=[plain(e) for e in div.findall(".//pre/code")]
                assert len(r)==len(actual)==record["stats"]["code_blocks"]
                for idx,(v,w,y,data) in enumerate(zip(p,q,r,actual,strict=True)):
                    assert all(v[k]==w[k]==y[k] for k in ("kind","language","sha256"))
                    assert y["raw"]==w["raw"] and sha(data)==y["sha256"]
                    blocks.append(dict(index=i,part=part,ordinal=idx,source=v,prior=w,projection=y,epub=sha(data)))
                wanted=record["stats"]["refs"]
                actual_refs=div.xpath(".//img[not(parent::figure[@class='overview'])]/@src|.//source/@srcset")
                assert actual_refs==[ident+"/"+k.replace(".svg","-reader.svg") if i==71 and k in ("images/01.svg","images/02.svg","images/22.svg") else ident+"/"+k for k in wanted]
                assert set(wanted)=={k for k in a["files"] if k.startswith("images/")}
                refs.append(dict(index=i,part=part,source=re.findall(r"images/[\w.\-]+",source),projection=wanted,epub=actual_refs))
                assert refs[-1]["source"]==wanted,(i,part)
            for ed in edits:
                if (ed["index"],ed["part"])!=(i,part):
                    continue
                k=ed["line"]-1
                assert lines[k]==ed["before"] and sha(file)==ed["source"]
                if ed["after"]=="":
                    assert (i in (33,37) and lines[k].strip()=="原文无配图") or lines[k].startswith("<!-- recovery-editor-note:") or lines[k].strip().removeprefix("# ").removesuffix("（中文翻译）")==meta["title"]
                else:
                    if "强调符" in ed["why"]:
                        assert ed["after"].replace("<strong>","**").replace("</strong>","**")==lines[k]
                    else:
                        assert (i,part,ed["line"]) in ALLOWED
                lines[k]=ed["after"]
            read_text="".join(lines)
            # Independent CommonMark reference with explicit inverses for two additions only.
            ref=H.fragment_fromstring(M.render(read_text),create_parent="div")
            assert [plain(c) for c in ref.iter("code")]==[plain(c) for c in div.iter("code")]
            expected=plain(ref)
            actual=plain(div)
            for overview in div.findall("figure[@class='overview']"):
                assert i in (4,36) and plain(overview)=="等宽全图 · 下方保留可复制的原字符"
                assert actual.count(plain(overview))==1
                actual=actual.replace(plain(overview),"",1)
            if i==70 and part!="editor":
                note=div.find("aside[@class='foot']")
                assert actual.endswith(plain(note)) and note.find("p/a[@class='back']").get("href")=="#call-"+part
                video="视频演示（YouTube）" if part=="translation" else "Video demonstration (YouTube)"
                assert actual.count(video)==1 and actual.count("[1]")==1
                actual=actual.removesuffix(plain(note)).replace(video,"",1).replace("[1]","^1",1)
            if actual!=expected:
                k=next((k for k,(u,v) in enumerate(zip(actual,expected)) if u!=v),min(len(actual),len(expected)))
                raise AssertionError((i,part,k,repr(actual[max(0,k-20):k+60]),repr(expected[max(0,k-20):k+60])))
            section.update(chars=len(expected),reading_markdown=sha(read_text),reference_text=sha(expected),epub_inverse_text=sha(actual),
                           full_epub_text=sha(plain(sec)),inline_and_block_code=len(list(div.iter("code"))),
                           image_notes=len(div.xpath(".//*[@class='supplement']")),img_alt=[sha(s) for s in div.xpath(".//img/@alt")])
            info["sections"][part]=section
        projected.append(info)
    gifs={x["path"]:x["frames"] for x in images if x["format"]=="GIF"}
    assert len(images)==226 and gifs==DATA["gif_frames"] and sum(gifs.values())==1109 and len(blocks)==208
    assert set(used)==set(changes) and len(used)==36 and len(refs)==61
    for name,data in [("images",dict(images=images,gifs=gifs,references=refs,compatibility=compat)),
                      ("code",dict(blocks=blocks)),("coverage",dict(articles=projected,repairs=used,prior_audit=stage,prior_audit_sha256=sha(stage)))]:
        save(OUT/(name+".json"),dict(book=sha(BOOK),**data))
    print("Verified 43 source packages, 61 texts, 36 repairs, 208 code blocks, 226 images and 1109 GIF frames")
    status("coverage_verified",book=sha(BOOK),images=226,blocks=208,frames=1109)

ALLOWED={(29,"original",229),(16,"original",57),(16,"original",163),(20,"original",51),(20,"original",221),
         (20,"original",331),(20,"original",333),(20,"original",335),(60,"translation",5),(58,"original",21)}

def fonts(z,roots):
    chars=set("".join(plain(t) for t in roots.values()))
    profile=load(ROOT/"docs/epub-layout-profile.json")["fonts"]
    rows=load(OUT/"fonts.json")
    cmap={400:set(),700:set()}
    for pin,row in zip(profile,rows,strict=True):
        assert all(row[k]==pin[k] for k in pin)
        src=Path(os.environ["HAN_FONT"]) if row["face"] else Path(os.environ["MONO_DIR"])/row["file"]
        assert sha(src)==row["original"] and src.stat().st_size==row["sourceBytes"]
        lic=OUT/"licenses"/row["license"]
        assert sha(lic)==sha(CORE/"licenses"/lic.name)
        raw=z.read("EPUB/"+row["href"])
        assert row["sha256"]==sha(raw) and row["bytes"]==len(raw)
        f=TTFont(io.BytesIO(raw))
        weight=f["OS/2"].usWeightClass
        name=f["name"].getDebugName
        assert name(13)==lic.read_text() and name(6)==Path(row["href"]).stem
        assert name(1) in ("ReaderMono","ReaderHan") and name(2)==("Bold" if weight==700 else "Regular")
        assert weight==pin["weight"] and not ({"fvar","CFF2","gvar"} & set(f.keys()))
        if "CFF " in f:
            assert f["CFF "].cff.fontNames[0]==name(6)
        else:
            assert "glyf" in f
        mapping=f.getBestCmap()
        assert len(mapping)==row["cmap"] and ".notdef" not in mapping.values()
        cmap[weight].update(map(chr,mapping))
        row.update(path=str(src),license_sha256=sha(lic),family=name(1),postscript=name(6),static=True,
                   outline="CFF" if "CFF " in f else "glyf",actual_cmap=sorted(mapping))
    missing={k:sorted(f"U+{ord(c):04X} {c}" for c in chars-v if not c.isspace()) for k,v in cmap.items()}
    assert cmap[400]==cmap[700]
    save(OUT/"font-audit.json",dict(book=sha(BOOK),faces=rows,characters=len(chars),missing=missing))
    print("font gaps",len(missing[400]),"".join(sorted(c for c in chars-cmap[400] if not c.isspace())))
    status("fonts_verified",book=sha(BOOK),missing=len(missing[400]))
