"""Second issue only. Common layout utilities are pure imports. No January edit, input or figure logic."""
import re
import shutil
import uuid
import zipfile
from urllib.parse import urljoin, urlsplit, unquote, quote
import yaml
from lxml import etree as X, html as H
from markdown_it import MarkdownIt
from binding import *
from build import document, xml, plain, headings, wrap_tokens, LANG, EPUB, OPF, E
from typefaces import build_fonts

MD=MarkdownIt("commonmark",{"html":True}).enable("table")
GROUPS={
    "技术":[2,3,4,20,21,23,24,27,29,71],
    "论文与会议":[30],
    "AI":[19,22,28,33,36,38,40,46,48,49,50,53,56,57,58,62,65,66,68,69,70,73,77,78,79],
    "工程与职业":[16,37,44,60],
    "社会与经济":[41,42,45],
}
assert sorted(sum(GROUPS.values(),[]))==IDS
MIME={".css":"text/css",".xhtml":"application/xhtml+xml",".jpg":"image/jpeg",".jpeg":"image/jpeg",
      ".gif":"image/gif",".png":"image/png",".webp":"image/webp",".svg":"image/svg+xml",
      ".ttf":"font/ttf",".otf":"font/otf"}
# Coordinate-locked editor prose. No substitutions on the author or code layer.
NOTES={
 (29,"original",229):("，不冒称当前最新版",""),
 (16,"original",57):("仅合并排版换行，不把截图译文当成本次认可的翻译","仅合并排版换行，截图译文不代表编者意见"),
 (16,"original",163):("本次补写","编者补充"),
 (20,"original",51):("本次补写","编者补充"),
 (20,"original",221):("经原图局部放大核对为","为"),
 (20,"original",331):("阅读校核说明（本次补写，非原作者正文）","编者说明"),
 (20,"original",333):("原站同版 DOM 的代码中，","原站代码中，"),
 (20,"original",335):("独立核对 AOSP","AOSP"),
 (60,"translation",5):("本次归档独立验证的结论","编者独立验证的结论"),
 (58,"original",21):("归档补充","编者补充"),
}
def strip_yaml(text):
    """The public projection is normally header-free. Never infer a header from a thematic break."""
    m=re.match(r'\A---\n(.*?)\n---\n',text,re.S)
    if not m:
        return text
    try:
        obj=yaml.safe_load(m[1])
    except yaml.YAMLError:
        return text
    return text[m.end():] if isinstance(obj,dict) and obj.get("title") and set(obj)<=FIELDS else text

EMPH={(27,"original"):[90,94],(29,"original"):[52],(30,"original"):[28,173],
      (40,"original"):[201,350],(65,"translation"):[173,598]}
def prepare(a,part,edits):
    i=a["index"]
    path=SRC/a["id"]/(part+".md")
    raw=path.read_text()
    text=strip_yaml(raw)
    assert text==raw, "unexpected YAML in pinned projection"
    rows=raw.splitlines(True)
    dp={k for t in MD.parse(text) if t.type in ("fence","code_block") for k in range(*t.map)}
    def change(n,s,why):
        assert n-1 not in dp
        edits.append(dict(index=i,part=part,line=n,source=sha(path),before=rows[n-1],after=s,why=why))
        rows[n-1]=s
    if rows[0].startswith("# "):
        title=rows[0][2:].strip()
        if title.removesuffix("（中文翻译）")==a["source"]["title"]:
            change(1,"","篇名已在唯一一级标题显示，译文位置另有中译标题")
    for line in EMPH.get((i,part),[]):
        r=rows[line-1]
        assert r.count("**")>=2 and not r.count("**")%2
        change(line,re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",r),"中文标点旁的成对强调符被当作正文，按原标记显式排粗体")
    if i in (33,37) and part=="original":
        n=688 if i==33 else 76
        assert rows[n-1].strip()=="原文无配图" and not a["images"]
        change(n,"","无配图的归档提示，非作者段落")
    if i==77 and part!="editor":
        assert rows[3]=="# Superpowers\n"
        change(4,"","第二个相同篇名")
    for (j,p,n),(x,y) in NOTES.items():
        if (j,p)==(i,part):
            r=rows[n-1]
            assert r.count(x)==1
            r=r.replace(x,y)
            if (j,n)==(20,333):
                r="原站代码中，\x60throw\x60 与 \x60new\x60、\x60return\x60 与 \x60true\x60 之间没有空格。上文保留了 \x60thrownew\x60、\x60returntrue\x60，不能直接作为 Java 代码编译。\n"
            if (j,n)==(20,335):
                r=r.split("，不把本文节选")[0]+"。\n"
            change(n,r,"编者过程说明改为读者提示，保留勘误及限制")
    if i==20 and part=="original":
        for n in (330,338):
            assert rows[n-1].startswith("<!-- recovery-editor-note:")
            change(n,"","移除内部注界标记")
    return "".join(rows)

def absorb(el,following):
    # Keep the original character stream including the separator before a nested caption.
    el[-1].tail=(el[-1].tail or "")+(el.tail or "")
    el.tail=None
    el.append(following)

def annotate(root,i,part):
    for el in root.iter("details"):
        s=el.find("summary")
        assert s is not None
        el.tag="aside" if i!=49 else "div"
        el.set("class","supplement" if i!=49 else "annotation")
        s.tag="p"
        s.set("class","label")
    for el in list(root.iter("blockquote")):
        value=plain(el).strip()
        if value.startswith(("原图转写","原图文字","本书编者","编者图注","编者图释","Original-image transcription",
                             "原页面内嵌引用卡片","译注：","编者阅读注")):
            el.tag="aside"
            el.set("class","supplement")
            first=el.find("p")
            if first is not None and len(plain(first))<35:
                first.set("class","label")
            if i in (70,79) and part=="original" and el.getnext() is not None and el.getnext().tag=="pre":
                absorb(el,el.getnext())
            if i==79 and part=="translation" and "Context Window Comparison" in value:
                assert el.getnext().tag=="table" and "ZOE" in plain(el.getnext())
                absorb(el,el.getnext())
    # Standalone editorial appendices and the bounded insert in #53.
    start={
        (20,"original"):"编者说明",
        (37,"original"):"翻译完成！",
        (45,"translation"):"原图文字转写与中译",
        (46,"translation"):"原图文字转写",
        (48,"translation"):"原图文字转写",
        (53,"original"):"原图转写（",
        (53,"translation"):"原图全文中译",
        (56,"original"):"Original-image transcription",
        (56,"translation"):"原图文字中译",
        (58,"original"):"原图转写（",
        (58,"translation"):"图中文字中译（"
    }.get((i,part))
    if start:
        node=next(t for t in root if plain(t).startswith(start))
        holder=X.Element("aside",{"class":"supplement"})
        node.addprevious(holder)
        for t in [node]+list(node.itersiblings()):
            holder.append(t)
            if i==53 and plain(t).startswith("原图转写结束"):
                break
    for el in root.iter("p"):
        if plain(el).startswith(("（译注：","译注：")):
            el.set("class","annotation")
    for el in root.iter("aside"):
        if re.search("[一-鿿]",plain(el)[:25]):
            el.set(LANG,"zh-CN")
            el.set("lang","zh-CN")

def figures(root,a,part):
    refs=a["files"][part+".md"].get("stats",{}).get("refs",[])
    nodes=root.xpath(".//img|.//source")
    for j,(el,ref) in enumerate(zip(nodes,refs,strict=True),1):
        attr="src" if el.tag=="img" else "srcset"
        assert el.get(attr)==ref
        el.set(attr,a["id"]+"/"+ref)
        if el.tag=="source":
            # libxml's HTML4 parser nests the fallback img inside the HTML5 void source element.
            el.set("type","image/svg+xml")
            el.tail=(el.text or "")+(el.tail or "")
            el.text=None
            for child in list(el):
                el.addnext(child)
            continue
        if not el.get("alt"):
            el.set("alt",f"图 {j}")
        for k in ("style","width","height"):
            el.attrib.pop(k,None)
        p=el.getparent()
        if p.tag=="a":
            p=p.getparent()
        if p.tag=="p" and not plain(p).strip() and len(p.xpath(".//img"))==1:
            p.tag="figure"
            nxt=p.getnext()
            if nxt is not None and nxt.get("class")=="supplement" and len(nxt)==1 and nxt[0].tag=="p" and len(plain(nxt))<=380:
                nxt.tag="figcaption"
                absorb(p,nxt)

def links(root,a,part,targets,events):
    i=a["index"]
    for el in root.iter("iframe"):
        assert i==70 and el.get("src")=="https://www.youtube.com/embed/ZcKbzxziA5k"
        src=el.get("src")
        el.attrib.clear()
        el.tag="a"
        el.set("href",src)
        el.text="视频演示（YouTube）" if part=="translation" else "Video demonstration (YouTube)"
        events.append(dict(index=i,part=part,kind="外链视频",before=src,after=el.text))
    for a1 in list(root.iter("a")):
        for k in ("target","alt"):
            a1.attrib.pop(k,None)
        ref=a1.get("href")
        if not ref:
            continue
        if plain(a1)=="^1":
            assert i==70 and ref=="https://x.com/steipete/status/2017313990548865292"
            call="call-"+part
            foot="note-"+part
            a1.attrib.update({"id":call,"href":"#"+foot,"class":"ref",EPUB:"noteref"})
            a1.text="[1]"
            aside=E(root,"aside",{"class":"foot",EPUB:"footnote","id":foot})
            p=E(aside,"p")
            E(p,"a",href="#"+call,attrib={"class":"back"}).text="↩ 1"
            E(p,"a",href=ref).text=ref
            events.append(dict(index=i,part=part,kind="脚注回链",before=ref,after=foot))
            continue
        if ref.startswith("#"):
            key=plain(a1)
            if i==49:
                key={"快速开始":"快速上手","支持平台":"支持的平台","设计理念":"设计理念"}[key]
            ref2="#"+targets[key]
            a1.attrib.pop("title",None)
        else:
            base=a["source"]["canonical_url"]
            ref2=urljoin(base,ref)
            if not urlsplit(ref).scheme and ref.endswith("/") and "/blob/" in base:
                ref2=ref2.replace("/blob/","/tree/",1)
            assert urlsplit(ref2).scheme in {"https","http","mailto"},ref
            ref2=quote(ref2,safe=":/?#[]@!$&'()*+,;=%~")
        if ref2!=ref:
            events.append(dict(index=i,part=part,kind="链接",before=ref,after=ref2))
        a1.set("href",ref2)

def tables(root):
    for tab in root.iter("table"):
        labels=[]
        for h in tab.iter("th"):
            h.attrib.pop("style",None)
            h.set("scope","col")
            labels.append(plain(h))
        if any(labels):
            tab.set("class","compare")
        for row in tab.findall(".//tbody/tr"):
            for c,label in zip(row.findall("td"),labels,strict=True):
                c.attrib.pop("style",None)
                if label:
                    c.set("data-column",label)

def code_layout(root,i,part,events):
    for code in root.findall(".//pre/code"):
        data=plain(code)
        if (i==4 and data.startswith("┌───")) or (i==36 and data.startswith("+---")):
            href=f"diagrams/a{i:02}.png"
            fig=X.Element("figure",{"class":"overview"})
            E(fig,"img",src=href,alt="下方字符图的等宽全景")
            E(fig,"figcaption").text="等宽全图 · 下方保留可复制的原字符"
            code.getparent().addprevious(fig)
            events.append(dict(index=i,part=part,kind="等宽全图",code=sha(data),href=href))
        if i==71 and "❯ scrapling shell" in data:
            # Preserve literal terminal fill, including on otherwise blank lines.
            chunks=re.split(r"( {4,})(?=\n)",data)
            code.text=chunks[0]
            for fill,rest in zip(chunks[1::2],chunks[2::2],strict=True):
                el=E(code,"span",{"class":"fill"})
                el.text=fill
                el.tail=rest
            assert plain(code)==data
        elif i in (4,20,21,22,24,27,36,46,48,49,70,71,77,79) and len(data)>=60:
            kotlin=i==4 and code.get("class")=="language-kotlin"
            if kotlin:
                code.getparent().set("class","kotlin")
            code.text=""
            anchor=code
            for line in data.splitlines(True):
                v=line.removesuffix("\n")
                if v:
                    anchor=E(code,"span",{"class":"line"})
                    body=anchor
                    if kotlin:
                        # Separate the existing prefix from the wrapping text. Keep LF on anchor.
                        spaces=len(v)-len(v.lstrip(" "))
                        if spaces:
                            anchor.set("data-spaces",str(spaces))
                            E(anchor,"span",{"class":"indent"}).text=v[:spaces]
                            v=v[spaces:]
                        body=E(anchor,"span",{"class":"statement"})
                    chunks=re.split(r"(?<=\S)( {4,})(?=\S)",v)
                    body.text=chunks[0]
                    for fill,rest in zip(chunks[1::2],chunks[2::2],strict=True):
                        gap=E(body,"span",{"class":"align"})
                        gap.text=fill
                        gap.tail=rest
                if line.endswith("\n"):
                    attr="text" if anchor is code else "tail"
                    setattr(anchor,attr,(getattr(anchor,attr) or "")+"\n")
            assert plain(code)==data

def section(a,part,article,edits,levels,events):
    i=a["index"]
    lang="en" if a["translation"] and part=="original" else "zh-CN"
    sec=E(article,"section",{"id":part,LANG:lang,"lang":lang})
    if part!="original":
        E(sec,"h2",{"class":"divider"}).text="全文中译" if part=="translation" else "编者说明"
        if part=="translation":
            E(sec,"a",href="#original",attrib={"class":"jump"}).text="返回英文原文"
    raw=prepare(a,part,edits)
    root=H.fragment_fromstring(MD.render(raw),create_parent="div")
    for el in root.xpath(".//comment()"):
        el.drop_tree()
    for el in root.xpath(".//*[@align]"):
        el.attrib.pop("align")
    targets=headings(root,1 if part=="original" else 2,part,i,levels)
    annotate(root,i,part)
    figures(root,a,part)
    links(root,a,part,targets,events)
    tables(root)
    code_layout(root,i,part,events)
    before=plain(root)
    wrap_tokens(root)
    if (i,part)==(69,"original"):
        # Keep each original digit and its enclosing mark together, without adding VS16.
        numbered=[p for p in root.iter("p") if re.match(r"[1-6]\u20e3",p.text or "")]
        assert "".join(p.text[0] for p in numbered)=="1234561212312345"
        for p in numbered:
            label=X.Element("span",{"class":"keycap"})
            label.text,label.tail=p.text[:2],p.text[2:]
            p.text=None
            p.insert(0,label)
    assert plain(root)==before
    sec.append(root)

def doc(title):
    root,body=document(title)
    E(root.find("head"),"link",rel="stylesheet",type="text/css",href="february.css")
    return root,body

def chapter(a,n,group,edits,levels,events):
    m=a["source"]
    root,body=doc(m["title"])
    article=E(body,"article",{"data-source-id":a["id"]})
    header=E(article,"header")
    E(header,"p",{"class":"kicker"}).text=f"{n:02d}　{group}"
    E(header,"h1").text=m["title"]
    by=E(header,"p",{"class":"byline"})
    by.text=("、".join(m["author"]) if isinstance(m["author"],list) else m["author"])+" · "
    stamp=m["published"]
    if stamp:
        date=dt.datetime.fromisoformat(stamp).date().isoformat()
        t=E(by,"time",{"datetime":date,"data-source-published":stamp})
        t.text=date
        t.tail=" · "
        if stamp!=date:
            events.append(dict(index=a["index"],part="source.json",kind="来源时区日期，原值存 data-source-published",before=stamp,after=date))
    E(by,"a",href=m["canonical_url"]).text="来源"
    if a["translation"]:
        E(by,"a",{"class":"jump","href":"#translation"}).text="读全文中译"
    E(header,"p",{"class":"abstract"}).text=a["summary"]
    wrap_tokens(header)
    for part in parts(a):
        section(a,part,article,edits,levels,events)
    return xml(root)

def build():
    bind()
    blobs={"book.css":(CORE/"theme/book.css").read_bytes(),"february.css":(HERE/"february.css").read_bytes()}
    edits,levels,events=[],[],[]
    front,body=doc(TITLE)
    body.set("class","front")
    E(body,"p",{"class":"kicker"}).text="阅读精选　 /　2026"
    E(body,"h1").text=TITLE
    E(body,"p").text="第二期　·　43 篇文章　·　18 篇附全文中译"
    E(body,"a",href="nav.xhtml").text="目录"
    nav,body=doc(TITLE)
    toc=E(body,"nav",{EPUB:"toc","id":"toc"})
    E(toc,"h1").text=TITLE
    top=E(toc,"ol")
    blobs.update({"title.xhtml":xml(front),"nav.xhtml":b""})
    manifest=[]
    byid={a["index"]:a for a in ITEMS}
    for g,indices in GROUPS.items():
        if not indices:
            continue
        li=E(top,"li")
        E(li,"span").text=g
        sub=E(li,"ol")
        for i in indices:
            a=byid[i]
            num=len(manifest)+1
            name=a["id"]+".xhtml"
            E(E(sub,"li"),"a",href=name).text=a["source"]["title"]
            blobs[name]=chapter(a,num,g,edits,levels,events)
            manifest.append(dict(ordinal=num,category=g,id=a["id"],index=i,source_id=a["source_id"],source=a["source"],
                                summary=a["summary"],parts=parts(a),href=name,sha256=sha(blobs[name])))
            for file in a["files"]:
                if file.startswith("images/"):
                    blobs[a["id"]+"/"+file]=(SRC/a["id"]/file).read_bytes()
    blobs["nav.xhtml"]=xml(nav)
    save(OUT/"edits.json",edits)
    save(OUT/"structure.json",events)
    save(OUT/"headings.json",levels)
    chars=set("".join(plain(X.fromstring(v)) for k,v in blobs.items() if k.endswith(".xhtml")))
    fonts,sources=build_fonts(chars)
    blobs.update(fonts)
    from specimens import render_overview
    previews=[]
    for e in events:
        if e["kind"]=="等宽全图":
            page=X.fromstring(blobs["a%02d.xhtml"%e["index"]])
            data,=[plain(c) for c in page.findall(".//{*}pre/{*}code") if sha(plain(c))==e["code"]]
            blobs[e["href"]]=render_overview(data,fonts)
            previews.append(dict(**e,sha256=sha(blobs[e["href"]]),bytes=len(blobs[e["href"]])))
    save(OUT/"code-overviews.json",previews)
    save(OUT/"fonts.json",sources)
    shutil.copytree(CORE/"licenses",OUT/"licenses",dirs_exist_ok=True)
    dc="http://purl.org/dc/elements/1.1/"
    opf=X.Element(OPF+"package",nsmap={None:OPF[1:-1],"dc":dc},attrib={"version":"3.0","unique-identifier":"uid",LANG:"zh-CN"})
    md=E(opf,OPF+"metadata")
    E(md,"{"+dc+"}identifier",id="uid").text="urn:uuid:"+str(uuid.uuid5(uuid.NAMESPACE_URL,PIN+"/february"))
    E(md,"{"+dc+"}title").text=TITLE
    E(md,"{"+dc+"}language").text="zh-CN"
    E(md,"{"+dc+"}creator").text="Gracker 编选"
    E(md,OPF+"meta",property="dcterms:modified").text="2026-12-14T05:00:00Z"
    ma=E(opf,OPF+"manifest")
    spine=E(opf,OPF+"spine")
    for j,k in enumerate(blobs):
        key=f"r{j}"
        item=E(ma,OPF+"item",{"id":key,"href":k,"media-type":MIME[Path(k).suffix]})
        if k.endswith(".xhtml"):
            E(spine,OPF+"itemref",idref=key)
        if k=="nav.xhtml":
            item.set("properties","nav")
    from compat import adapt
    save(OUT/"compatibility.json",adapt(blobs,opf,ma,md))
    for record in manifest:
        record["sha256"]=sha(blobs[record["href"]])
    container=b'<?xml version="1.0"?><container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0"><rootfiles><rootfile full-path="EPUB/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'
    allfiles={"mimetype":b"application/epub+zip","META-INF/container.xml":container,"EPUB/content.opf":xml(opf),
              **{"EPUB/"+k:v for k,v in blobs.items()}}
    tmp=BOOK.with_suffix(".part")
    with zipfile.ZipFile(tmp,"w") as z:
        for name,v in allfiles.items():
            info=zipfile.ZipInfo(name,(2026,12,14,5,0,0))
            z.writestr(info,v,compress_type=zipfile.ZIP_STORED if name=="mimetype" else zipfile.ZIP_DEFLATED)
    tmp.replace(BOOK)
    save(OUT/"final-manifest.json",dict(title=TITLE,language="zh-CN",input_sha256=PIN,epub_sha256=sha(BOOK),bytes=BOOK.stat().st_size,
                                        articles=manifest,entries={k:sha(v) for k,v in allfiles.items()}))
    print(BOOK,sha(BOOK),BOOK.stat().st_size)

if __name__=="__main__":
    build()
