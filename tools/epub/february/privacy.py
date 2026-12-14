"""Re-evaluate the pinned, case-by-case February decisions. No imported worker code."""
import ast
import collections
import html
import io
import re
from PIL import Image,ExifTags
from lxml import etree as X
from binding import *

def fields(name,buf):
    if name.endswith((".xhtml",".css",".md",".json",".svg",".opf",".xml")) or name=="mimetype":
        yield "svg" if name.endswith(".svg") else "text",buf.decode()
    elif name.endswith((".otf",".ttf")):
        from fontTools.ttLib import TTFont
        f=TTFont(io.BytesIO(buf))
        for record in f["name"].names:
            yield "font.name"+str(record.nameID),record.toUnicode()
    else:
        with Image.open(io.BytesIO(buf)) as im:
            ex=im.getexif()
            for k,v in ex.items():
                yield "EXIF."+str(ExifTags.TAGS.get(k,k)),str(v)
            for k in (34665,34853):
                if k in ex:
                    yield "EXIF."+str(k),str(ex.get_ifd(k))
            for k,v in im.info.items():
                if isinstance(v,bytes):
                    v=v.decode("latin1") if k=="icc_profile" else v.decode("utf8","replace")
                yield str(k),str(v)

def audit(z):
    policy=load(R/"privacy-check.json")
    rules=W/"privacy.py"
    review=W/"privacy-review.json"
    assert sha(rules)==policy["rules_sha256"] and sha(review)==policy["old_review_sha256"]
    patterns=ast.literal_eval(next(n.value for n in ast.parse(rules.read_text()).body if isinstance(n,ast.Assign) and getattr(n.targets[0],"id",None)=="patterns"))
    patterns={k:re.compile(v,re.I) for k,v in patterns.items()}
    rows=[]
    inventory=[]
    def scan(scope,name,data):
        row=dict(scope=scope,name=name,sha256=sha(data),fields=[])
        inventory.append(row)
        for field,value in fields(name,data):
            row["fields"].append(field)
            text=html.unescape(value)
            for kind,rule in patterns.items():
                for m in rule.finditer(text):
                    context=text[max(0,m.start()-45):m.end()+45]
                    rows.append(dict(scope=scope,file=name,field=field,type=kind,line=text.count("\n",0,m.start())+1,
                                     offset=m.start(),match_digest=sha(m[0]),context_digest=sha(context)))
    for name in sorted(policy["inventory"]):
        data=(SRC/name).read_bytes()
        assert sha(data)==policy["inventory"][name]["sha256"]
        scan("projection",name,data)
    old=policy["hits"]
    assert len(old)==len(rows)==599
    look=collections.defaultdict(list)
    for row,item in zip(rows,old,strict=True):
        assert all(row[k]==v for k,v in item.items() if k in row) and item["basis"] and item["url"]
        row.update(old_key=item["old_key"],basis=item["basis"],url=item["url"])
        look[row["file"],row["field"],row["type"],row["match_digest"]].append(row)
    # Matching the full input file, field, kind and value is necessary. Pin every transformed
    # context separately; new contexts cannot use a blanket identifier or path exception.
    for k in z.namelist():
        scan("book",k,z.read(k))
        if k.endswith((".xhtml",".opf",".css",".svg")):
            text=z.read(k).decode()
            for bad in (str(Path.home()),"reading-weekly/batches","recovery-editor-note","aliases=","parent-remediation",
                        "urlsha256:","parent-preflight","逐帧 OCR","隐私核验","本次补写","本次归档","收藏者私密"):
                assert bad not in text,(k,bad)
    locked=load(PRIVACY_DECISIONS) if PRIVACY_DECISIONS.exists() else {}
    exceptions={}
    missing=[]
    for r in rows[len(old):]:
        name=r["file"].removeprefix("EPUB/")
        kind=r["type"]
        field=r["field"]
        if "/images/" in name:
            candidates=[name.replace("-reader.svg",".svg")]
        elif re.fullmatch(r"a\d+\.xhtml",name):
            data=z.read(r["file"]).decode()
            line=html.unescape(data)[:r["offset"]]
            if "<section " in line:
                part=re.findall(r'<section id="(\w+)"',line)[-1]+".md"
                candidates=[name[:-6]+"/"+part]
            else:
                candidates=[name[:-6]+"/"+part for part in ("source.json","summary.md")]
        else:
            candidates=[]
        choices=[v for c in candidates for v in look[c,field,kind,r["match_digest"]]]
        exact=[v for v in choices if v["context_digest"]==r["context_digest"]]
        match=exact or choices
        if not exact:
            key=sha(json.dumps([name,field,kind,r["match_digest"],r["context_digest"]]))
            key+="-"+str(r["offset"])
            exceptions[key]=dict(file=name,offset=r["offset"],field=field,type=kind,line=r["line"],match_digest=r["match_digest"],
                                 context_digest=r["context_digest"],prior=sorted(set(v["old_key"] for v in choices)))
            if key not in locked or any(locked[key].get(k)!=val for k,val in exceptions[key].items()) or not locked[key].get("reason"):
                missing.append(key)
            else:
                r["decision"]=locked[key]["reason"]
            r["review_key"]=key
        r["prior"]=sorted({v["old_key"] for v in match})
        r["basis"]=sorted({v["basis"] for v in match})
    report=dict(book=sha(BOOK),method="输入逐项匹配父证据含上下文，成书按篇和段核值，新增上下文另锁。原图同哈希沿用像素判定，无新 OCR。",
                rules=sha(rules),prior=sha(review),inventory=inventory,hits=rows,projection_hits=len(old),
                book_hits=len(rows)-len(old),new_contexts=len(exceptions),unresolved=len(missing),
                counts=collections.Counter(x["type"] for x in rows[len(old):]))
    save(OUT/"privacy.json",report)
    save(OUT/"context-review.json",exceptions)
    print("privacy",report["counts"],len(exceptions),"changed contexts",len(missing),"unresolved")
    assert not missing and set(locked)==set(exceptions)
    status("privacy_checked",book=sha(BOOK),hits=len(rows),unresolved=0)
