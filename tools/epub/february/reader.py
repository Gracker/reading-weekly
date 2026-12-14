"""Whole-spine Calibre parsing + offline Chromium. Only the synthetic local origin can be fulfilled."""
import io
import re
import subprocess
import tempfile
import zipfile
from urllib.parse import urlsplit, unquote
from lxml import etree as X
from playwright.sync_api import sync_playwright
from PIL import Image
from binding import *
from render import MODES, CAL, restore
from build import plain, xml

SAMPLES=[
 (36,"overview",".overview",""),(4,"overview",".overview",""),(2,"title","body",""),(4,"kotlin","pre","class AndroidFeature"),(4,"tree","pre","HoopsNow/"),
 (4,"deep","h4","为什么要多模块"),(16,"long-title","body",""),(20,"editor","#editor",""),
 (21,"terminal","pre","dumpsys"),(22,"mixed","body",""),(27,"caption","figure:has(figcaption)",""),
 (36,"diagram","pre",""),(40,"narrative","#original p",""),(45,"english","#original",""),
 (45,"preface","#translation",""),(45,"scenario","#translation p","以下是一个情景"),
 (45,"chart","#translation aside",""),(46,"principles","#translation aside strong","图 1 中译"),
 (48,"cli","#original pre","cd /root"),(53,"insert","#translation aside",""),
 (56,"negation","#translation h3,#translation h4","是艺术，不是科学"),
 (57,"comparison","#translation table",""),(65,"translated-caption","#translation aside",""),
 (70,"note-call","#original p:has(.ref)",""),(70,"note","#original .foot",""),
 (71,"poster","#original picture img",""),(71,"deep","#translation h5",""),
 (71,"shell",'#original img[src$="22-reader.svg"]',""),(71,"shell-zh",'#translation img[src$="22-reader.svg"]',""),
 (79,"opening","body",""),(79,"table","#translation table","")
]

def viewer(folder):
    version=subprocess.run(["calibre-debug","--version"],capture_output=True,text=True,check=True)
    cmd=["calibre-debug","-c",CAL,str(BOOK),str(folder)]
    r=subprocess.run(cmd,capture_output=True,text=True)
    (OUT/"calibre.log").write_text(r.stdout+r.stderr)
    r.check_returncode()
    man=load(folder/"calibre-book-manifest.json")
    save(OUT/"calibre-book-manifest.json",man)
    records=dict(book=sha(BOOK),argv=cmd,returncode=r.returncode,version=version.stdout.strip(),version_command=version.args,
                 version_returncode=version.returncode,spine=man["spine"],files={},resources={},css={})
    expected=load(OUT/"final-manifest.json")
    assert expected["epub_sha256"]==records["book"]
    assert man["spine"]==["EPUB/title.xhtml","EPUB/nav.xhtml"]+["EPUB/"+a["href"] for a in expected["articles"]]
    with zipfile.ZipFile(BOOK) as z,zipfile.ZipFile(OUT/"calibre-trees.zip","w",compression=zipfile.ZIP_DEFLATED) as trees:
        for path in man["spine"]:
            raw=(folder/path).read_bytes()
            trees.writestr(path+".json",raw)
            node=restore(json.loads(raw)["tree"])
            orig=X.fromstring(z.read(path))
            assert plain(node)==plain(orig),path
            assert [plain(c) for c in node.iter("code")]==[plain(c) for c in orig.findall(".//{*}code")]
            imgs=node.xpath("//img/@src")
            sources=node.xpath("//source/@srcset")
            assert imgs==orig.xpath("//*[local-name()='img']/@src")
            assert sources==orig.xpath("//*[local-name()='source']/@srcset")
            # Calibre viewer stores internal targets in JSON for its own JS handler.
            # Validate this target against the EPUB, then expose it as a native XHTML link.
            restored_links=[]
            for el,source in zip(node.xpath("//a[@href]"),orig.xpath("//*[local-name()='a'][@href]"),strict=True):
                if el.get("href")!="javascript:void(0)":
                    continue
                href=source.get("href")
                value,=[json.loads(v) for k,v in el.attrib.items() if k.startswith("data-") and v.startswith("{")]
                file,sep,frag=href.partition("#")
                assert value["name"]==("EPUB/"+file if file else path) and (value.get("frag") or "")==frag,(path,href,value)
                el.set("href",href)
                restored_links.append(dict(href=href,viewer=value))
            records["files"][path]=dict(links=restored_links,xhtml=sha(z.read(path)),tree=sha(raw),restored=sha(xml(node)),
               body=sha(plain(node.find("body"))),sections={s.get("id"):sha(plain(s)) for s in node.iter("section")},
               codes=[sha(plain(c)) for c in node.findall(".//pre/code")],images=imgs,sources=sources)
            (folder/path).write_bytes(xml(node))
        for k in z.namelist():
            if "/images/" in k or "/fonts/" in k or "/diagrams/" in k:
                assert z.read(k)==(folder/k).read_bytes(),k
                records["resources"][k]=sha(z.read(k))
            if k.endswith(".css"):
                sheet=(folder/k).read_bytes()
                assert sheet.endswith(re.sub(rb"page-break-(\w+): (\w+);",rb"break-\1: \2; -webkit-column-break-\1: \2;",z.read(k)))
                records["css"][k]=dict(source=sha(z.read(k)),viewer=sha(sheet))
                trees.writestr(k,sheet)
    save(OUT/"calibre.json",records)
    status("calibre_parsed",book=records["book"],spine=len(man["spine"]))
    return records

def getfonts(client,selectors):
    doc=client.send("DOM.getDocument",{})["root"]["nodeId"]
    res={}
    for sel in selectors:
        n=client.send("DOM.querySelector",{"nodeId":doc,"selector":sel})["nodeId"]
        if n:
            res[sel]=client.send("CSS.getPlatformFontsForNode",{"nodeId":n})["fonts"]
    return res

def attach(page,folder,events):
    def handle(route):
        url=route.request.url
        p=(folder/unquote(urlsplit(url).path).lstrip("/")).resolve()
        if url.startswith(BASE_URL) and p.is_relative_to(folder) and p.is_file():
            mime={".xhtml":"application/xhtml+xml",".otf":"font/otf",".ttf":"font/ttf",".svg":"image/svg+xml"}.get(p.suffix)
            route.fulfill(path=p,content_type=mime)
        else:
            events.append(["blocked",url])
            route.abort()
    page.route("**/*",handle)
    page.on("pageerror",lambda e:events.append(["error",str(e)]))
    page.on("console",lambda m:events.append([m.type,m.text]) if m.type in ("error","warning") else None)
    page.on("requestfailed",lambda req:events.append(["failed",req.url,req.failure]))
    c=page.context.new_cdp_session(page)
    c.send("DOM.enable")
    c.send("CSS.enable")
    return c

BASE_URL="https://reader.invalid/"
def shoot(page,shots,mode,i,key,selector,book,extra=None):
    target=Path("screenshots")/mode/f"{i:02}-{key}.png"
    page.screenshot(path=OUT/target)
    shots.append(dict(index=i,mode=mode,book=book,path=str(target),sha256=sha(OUT/target),selector=selector,
                      viewport=page.viewport_size,anchor=extra))

def svg_check(browser,folder,shots,book):
    events=[]
    pg=browser.new_page(viewport={"width":1920,"height":700},offline=True,service_workers="block")
    c=attach(pg,folder,events)
    from fontTools.ttLib import TTFont
    system=Path("/System/Library/Fonts/Menlo.ttc")
    face=TTFont(system,fontNumber=0)
    assert face.getBestCmap()[ord("❯")]=="uni276F"
    local=dict(path=str(system),sha256=sha(system),face=0,name=face["name"].getDebugName(6),
               version=face["name"].getDebugName(5),copyright=face["name"].getDebugName(0),
               license_name_id13=face["name"].getDebugName(13),glyph=face.getBestCmap()[ord("❯")],
               use="仅系统本机渲染，没有提取或分发 Menlo。远端 Symbols Nerd Font 没有下载、加载或嵌入。")
    report=dict(book=book,events=events,offline=True,comparisons=[],terminal={},local_font=local)
    for src in load(OUT/"compatibility.json")["images"]:
        proof={}
        for key in ("path","display"):
            event0=len(events)
            name=src[key]
            # Actual size as an image resource (SVG secure image mode). No font installation.
            pg.goto(BASE_URL+"EPUB/a71.xhtml")
            pg.evaluate("""async src=>{
                const im=document.createElementNS('http://www.w3.org/1999/xhtml','img');
                im.src=src;document.body.replaceChildren(im);document.body.style='margin:0';
                im.style='margin:0;max-width:none';await im.decode()
            }""",name)
            raw=pg.locator("img").screenshot()
            with Image.open(io.BytesIO(raw)) as im:
                proof[key]=dict(dimensions=im.size,pixels=sha(im.convert("RGBA").tobytes()))
            if "22" not in name:
                continue
            assert not events[event0:]
            pg.goto(BASE_URL+"EPUB/"+name)
            detail=pg.evaluate("""async ()=>{
                await document.fonts.ready;
                let list=[...document.querySelectorAll('tspan')].filter(x=>!x.children.length && x.textContent.trim());
                let rec=list.map((e,i)=>{
                    e.setAttribute("id","measured"+i);
                    const t=e.textContent.trimEnd(),r=e.getBoundingClientRect();
                    const last=e.getEndPositionOfChar(Math.min(e.getNumberOfChars(),t.length)-1);
                    return {i,text:t,x:r.left,y:r.top,end:last.x,h:r.height};
                });
                return {records:rec,fonts:[...document.fonts].map(x=>[x.family,x.status])};
            }""")
            sel=["#measured"+str(v["i"]) for v in detail["records"] if "❯" in v["text"] or "scrapling shell" in v["text"]]
            assert len(sel)>=2,sel
            detail["platform"]=getfonts(c,sel)
            detail["events"]=events[event0:]
            report["terminal"][key]=detail
            shoot(pg,shots,"offline",71,"terminal-"+key,"svg",book)
        report["comparisons"].append(dict(**src,**{"measurements":proof,"equal":proof["path"]==proof["display"]}))
    pg.close()
    save(OUT/"svg-offline.json",report)
    assert not events
    for record in report["terminal"].values():
        assert all(f["postScriptName"]==local["name"] for used in record["platform"].values() for f in used)
        assert all(state=="unloaded" for family,state in record["fonts"])
    assert report["terminal"]["display"]["records"]==report["terminal"]["path"]["records"]
    return report

def kotlin_rows(page):
    """Measure actual ink starts within each source line, including nested alignment spans."""
    return page.evaluate(r"""() => {
      const result=[], range=document.createRange();
      const blocks=[...document.querySelectorAll('pre code.language-kotlin')];
      blocks.forEach((code,block)=>{
        code.querySelectorAll('.line').forEach((line,index)=>{
          const box=line.getBoundingClientRect(), style=getComputedStyle(line);
          const height=parseFloat(style.lineHeight), rows=[];
          const walker=document.createTreeWalker(line,NodeFilter.SHOW_TEXT);
          let offset=0;
          while(walker.nextNode()){
            const node=walker.currentNode;
            for(const m of node.data.matchAll(/\S/gu)){
              range.setStart(node,m.index);
              range.setEnd(node,m.index+m[0].length);
              const rect=range.getBoundingClientRect();
              const row=Math.floor(((rect.top+rect.bottom)/2-box.top)/height);
              if(!rows.length || rows.at(-1).row!==row)
                rows.push({row,x:rect.left,offset:offset+m.index});
            }
            offset+=node.length;
          }
          const text=line.textContent;
          result.push({block,index,indent:text.search(/\S/),prefix:text.trimStart().slice(0,24),
                       left:box.left,em:parseFloat(style.fontSize),rows});
        });
      });
      return result;
    }""")


def check_kotlin(lines):
    # The frozen chapter has 19 multiline Kotlin snippets, with up to seven levels.
    assert len(lines)==279 and lines[0]["prefix"].startswith("class AndroidFeature")
    columns={}
    for line in lines:
        first,*rest=line["rows"]
        assert first["row"]==0,("indent alone on first row",line)
        em=line["em"]
        x=(first["x"]-line["left"])/em
        assert abs(columns.setdefault(line["indent"],x)-x)<.05,("inconsistent indent",line)
        for row in rest:
            assert row["x"]-first["x"]>=.30*em,("continuation returned to source column",line)
    assert sorted(columns)==list(range(0,29,4))
    assert all(columns[i]-columns[i-4]>=.55 for i in range(4,29,4)),columns
    assert any(len(line["rows"])>1 for line in lines if line["indent"]>=16)


def keycap_runs(page,client):
    """Inspect whole graphemes. Isolate a run for CDP only if it has no dedicated element."""
    rows=page.evaluate(r"""async () => {
      await document.fonts.ready;
      const seg=new Intl.Segmenter('und',{granularity:'grapheme'});
      const walk=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT), runs=[];
      while(walk.nextNode()){
        const t=walk.currentNode;
        if(!t.data.includes('\u20e3')) continue;
        for(const {index,segment} of seg.segment(t.data)){
          if(segment.includes('\u20e3')) runs.push({t,index,segment});
        }
      }
      const sel=getSelection(), r=document.createRange();
      return runs.reverse().map(({t,index,segment},i)=>{
        let el=t.parentElement;
        const temporary=el.textContent!==segment;
        if(temporary){
          r.setStart(t,index);r.setEnd(t,index+segment.length);
          el=document.createElementNS('http://www.w3.org/1999/xhtml','span');
          r.surroundContents(el);
        }
        el.setAttribute('data-keycap-probe',i);
        r.selectNodeContents(el);sel.removeAllRanges();sel.addRange(r);
        const selection=sel.toString();sel.removeAllRanges();
        return {segment,temporary,selector:'[data-keycap-probe="'+i+'"]',
                textContent:el.textContent,innerText:el.innerText,selection,
                family:getComputedStyle(el).fontFamily,width:r.getBoundingClientRect().width};
      }).reverse();
    }""")
    try:
        fonts=getfonts(client,[r["selector"] for r in rows])
        for row in rows:
            row["fonts"]=fonts[row["selector"]]
    finally:
        page.evaluate("""rows=>{for(const row of rows){
          const el=document.querySelector(row.selector);
          el.removeAttribute('data-keycap-probe');
          if(row.temporary) el.replaceWith(...el.childNodes);
        }}""",rows)
    return rows


def check_keycaps(i,rows):
    digits="1234561212312345" if i==69 else "1234"
    suffix="\u20e3" if i==69 else "\ufe0f\u20e3"
    expected=[d+suffix for d in digits]
    for field in ("segment","textContent","innerText","selection"):
        assert [row[field] for row in rows]==expected,(i,field)
    # The local macOS reference is the single emoji glyph used by a30.
    bad=[(n,row["fonts"]) for n,row in enumerate(rows,1) if row["width"]<=0 or
         [(f["postScriptName"],f["glyphCount"]) for f in row["fonts"]]!=[("AppleColorEmoji",1)]]
    assert not bad,(i,"unshaped keycaps",len(bad),bad)


def measure(browser,folder,mode,cal,shots):
    w,h,px=MODES[mode]
    pg=browser.new_page(viewport={"width":w,"height":h},device_scale_factor=1,offline=True,
         color_scheme="dark" if mode=="night" else "light",service_workers="block")
    events=[]
    client=attach(pg,folder,events)
    chapters=[]
    interactions=[]
    for path in cal["spine"]:
        i=int(Path(path).stem[1:]) if path.startswith("EPUB/a") else 0
        pg.goto(BASE_URL+path)
        pg.evaluate("""([size,dark])=>{
          const root=document.documentElement;
          root.style.fontSize=size+'px';root.style.backgroundColor=dark?'#1b1e20':'#fff';
          root.style.color=dark?'#e1e4e4':'#202525';
        }""",[px,mode=="night"])
        m=pg.evaluate((CORE/"layout.js").read_text())
        if i==4:
            m["kotlin"]=kotlin_rows(pg)
            check_kotlin(m["kotlin"])
        orig=cal["files"][path]
        dom=pg.evaluate("""()=>({
          images:[...document.images].map(e=>e.getAttribute('src')),
          loaded:[...document.images].map(e=>[e.currentSrc,e.naturalWidth,e.naturalHeight]),
          sources:[...document.querySelectorAll('source')].map(e=>e.getAttribute('srcset')),
          sections:Object.fromEntries([...document.querySelectorAll('section')].map(e=>[e.id,e.textContent])),
          offline:!navigator.onLine,
          tables:[...document.querySelectorAll('table.compare')].map(t=>[...t.querySelectorAll('tr:nth-child(1) td')].map(td=>[td.dataset.column,getComputedStyle(td,'::before').content])),
          selection:[...document.querySelectorAll('pre code')].map(el=>{
            const r=document.createRange(),s=getSelection();r.selectNodeContents(el);
            s.removeAllRanges();s.addRange(r);const copy=s.toString();s.removeAllRanges();
            return [el.innerText,copy]})
        })""")
        for href,(url,nw,nh) in zip(dom["images"],dom["loaded"],strict=True):
            expected=href
            if mode=="night" and href.endswith("02-reader.svg"):
                expected=href.replace("02-reader.svg","01-reader.svg")
            assert url==BASE_URL+"EPUB/"+expected and nw>0 and nh>0,(href,url,nw,nh)
        assert dom["offline"] and dom["images"]==orig["images"] and dom["sources"]==orig["sources"]
        dom["sections"]={k:sha(v) for k,v in dom["sections"].items()}
        assert dom["sections"]==orig["sections"]
        m.update(index=i,chapter=path,body=sha(m.pop("text")),codes=[sha(t) for t in m.pop("code")])
        assert m["body"]==orig["body"] and m["codes"]==orig["codes"]
        m["selection"]=[dict(inner=sha(inner),selected=sha(sel),plusLF=sha(sel+"\n")) for inner,sel in dom.pop("selection")]
        assert all(v["inner"]==source and (v["selected"]==source or v["plusLF"]==source)
                   for v,source in zip(m["selection"],m["codes"],strict=True))
        m["dom"]=dom
        m["usedFonts"]=getfonts(client,["h1","section p","pre code","strong","p code","h3","figcaption p"])
        if i in (30,69):
            m["keycaps"]=keycap_runs(pg,client)
            check_keycaps(i,m["keycaps"])
        chapters.append(m)
        for idx,key,sel,needle in SAMPLES:
            if idx!=i:
                continue
            target=pg.evaluate("""([sel,needle])=>{
                const e=[...document.querySelectorAll(sel)].find(e=>e.textContent.includes(needle));
                if(!e)return null;
                scrollTo(0,sel==='body'?0:e.getBoundingClientRect().top+scrollY-16);
                return [scrollY,e.tagName,e.textContent.trim().slice(0,50)];
            }""",[sel,needle])
            assert target,(i,sel,needle)
            shoot(pg,shots,mode,i,key,sel,cal["book"],target)
        if i==70:
            assert pg.evaluate("""()=>[...document.querySelectorAll('.foot .back')].every(a=>{
                let r=document.createRange();r.selectNodeContents(a);
                return new Set([...r.getClientRects()].map(q=>Math.round(q.bottom))).size<=2 &&
                    a.getBoundingClientRect().height<=parseFloat(getComputedStyle(a).lineHeight)+2
            })""")
            for part in ("original","translation"):
                for cls,ident in (("ref","note-"),("back","call-")):
                    anchor=pg.locator("#"+part+" ."+cls)
                    anchor.click(timeout=4000)
                    pg.wait_for_function("id=>location.hash==='#'+id",arg=ident+part,timeout=3500)
                    state=pg.evaluate("""()=>{let e=document.getElementById(location.hash.slice(1)),b=e.getBoundingClientRect();
                      return {hash:location.hash,visible:b.top<innerHeight&&b.bottom>=0,y:scrollY}}""")
                    interactions.append(state)
                    assert state["visible"]
    pg.close()
    totals={k:sum(len(m[k]) for m in chapters) for k in ("overflow","overlap","clipped","missing","copyMismatch","innerTextMismatch","selectionOmitsFinalLF")}
    save(OUT/f"layout-{mode}.json",dict(book=cal["book"],mode=mode,engine=browser.version,viewport=[w,h],rootPx=px,
         console=events,totals=totals,chapters=chapters,interactions=interactions))
    row=dict(book=cal["book"],mode=mode,version=browser.version,totals=totals,console=events,articles=sum(bool(m["index"]) for m in chapters),
             images=sum(m["images"] for m in chapters),blocks=sum(len(m["codes"]) for m in chapters),footnote_clicks=len(interactions))
    print(mode,totals,events[:2],flush=True)
    status("reflow_"+mode,**row)
    return row

def run():
    shots=[]
    summary=[]
    with tempfile.TemporaryDirectory(dir=QA) as tmp:
        folder=Path(tmp).resolve()
        cal=viewer(folder)
        with sync_playwright() as pw:
            browser=pw.chromium.launch(args=["--single-process","--disable-gpu"])
            try:
                proof=svg_check(browser,folder,shots,cal["book"])
                save(OUT/"screenshots.json",shots)
                for mode in MODES:
                    browser.close()
                    browser=pw.chromium.launch(args=["--single-process","--disable-gpu"])
                    summary.append(measure(browser,folder,mode,cal,shots))
                    save(OUT/"screenshots.json",shots)
                    save(OUT/"layout.json",summary)
            finally:
                browser.close()
    assert all(x["equal"] for x in proof["comparisons"])
    assert len(shots)==len(SAMPLES)*3+2 and sha(BOOK)==cal["book"]
    for row in summary:
        assert row["articles"]==43 and row["blocks"]==208 and not row["console"]
        assert not any(v for k,v in row["totals"].items() if k!="selectionOmitsFinalLF")

if __name__=="__main__":
    run()
