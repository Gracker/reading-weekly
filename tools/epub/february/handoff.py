"""Local handoff for the identified build only. No publishing or parent ledger edits."""
import collections
import importlib.metadata
import shutil
import zipfile
from binding import *
from run import JAR

def verify_run():
    book=sha(BOOK)
    rec=load(OUT/"final-manifest.json")
    assert rec["epub_sha256"]==book
    for n in ("calibre","package","privacy","images","code","coverage","font-audit","svg-offline","visual-review"):
        assert load(OUT/(n+".json"))["book"]==book,n
    cmd=load(OUT/"commands.json")[-7:]
    assert [v["stage"] for v in cmd]==["bind","baseline","build","tests","verify","epubcheck","reader"]
    assert [v["returncode"] for v in cmd]==[0,1,0,0,0,0,0]
    for c in cmd:
        assert c.get("book",book)==book and sha(OUT/c["log"])==c["log_sha256"]
    assert "Ran 15 tests" in (OUT/cmd[3]["log"]).read_text()
    check=load(OUT/"epubcheck.json")["checker"]
    assert check["checkerVersion"]=="5.4.0" and not (check["nFatal"] or check["nError"] or check["nWarning"])
    assert load(OUT/"privacy.json")["unresolved"]==0
    assert len(load(OUT/"code.json")["blocks"])==208
    assert len(load(OUT/"images.json")["images"])==226
    repeat=QA/"reproduce"
    assert sha(repeat/BOOK.name)==book
    repeated=load(repeat/"commands.json")
    assert [v["stage"] for v in repeated]==["build","tests","verify"]
    for c in repeated:
        assert c["returncode"]==0 and c["book"]==book
        copy(repeat/c["log"],OUT/"reproduce"/c["log"])
    save(OUT/"reproduce/commands.json",repeated)
    version={name:importlib.metadata.version(name) for name in ("lxml","markdown-it-py","Pillow","fonttools","playwright","PyYAML")}
    save(OUT/"final-run.json",dict(book=book,commands=cmd,python=sys.version,versions=version,
         jar=JAR,jar_sha256=sha(JAR),epubcheck_zip_sha256=sha(JAR.parents[2]/"epubcheck-5.4.0.zip"),
         report_sha256=sha(OUT/"epubcheck.json"),repeated_sha256=sha(repeat/BOOK.name)))
    coverage=load(OUT/"coverage.json")["articles"]
    cal=load(OUT/"calibre.json")
    shots=load(OUT/"screenshots.json")
    assert len(shots)==len({v["path"] for v in shots})==95
    for v in shots:
        assert v["book"]==book and sha(OUT/v["path"])==v["sha256"]
    layout=load(OUT/"layout.json")
    assert [r["mode"] for r in layout]==["phone","wide","night"]
    checks=[]
    for m in layout:
        assert m["book"]==book and not m["console"] and m["articles"]==43 and m["blocks"]==208
        assert m["totals"]["selectionOmitsFinalLF"]==208
        assert not any(v for k,v in m["totals"].items() if k!="selectionOmitsFinalLF")
        details=load(OUT/("layout-"+m["mode"]+".json"))
        assert details["book"]==book and len(details["chapters"])==45
        assert len(details["interactions"])==4 and all(x["visible"] for x in details["interactions"])
        for row in details["chapters"]:
            if not row["index"]:
                continue
            item=next(q for q in coverage if q["index"]==row["index"])
            projected={p:values["full_epub_text"] for p,values in item["sections"].items()}
            parsed=cal["files"][row["chapter"]]
            assert projected==parsed["sections"]==row["dom"]["sections"]
            assert parsed["codes"]==row["codes"] and parsed["images"]==row["dom"]["images"]
            for n,v in enumerate(row["codes"]):
                assert row["selection"][n]["inner"]==row["selection"][n]["plusLF"]==v
            checks.append(dict(index=row["index"],mode=m["mode"],sections=projected,code=len(row["codes"]),images=row["images"]))
    assert len(checks)==129
    save(OUT/"reader-coverage.json",dict(book=book,checks=checks))
    core=core_check()
    save(OUT/"shared-core-verification.json",dict(files=core,changed=[],hash_list=sha(CORE_PIN_FILE)))
    for path in [CORE_PIN_FILE,ROOT/"tests/test_february.py",ROOT/"tests/test_february_configuration.py",*[ROOT/v["path"] for v in core],
                 *[f for f in HERE.iterdir() if f.is_file()]]:
        copy(path,OUT/"repro"/path.relative_to(ROOT))
    copy(PRIVACY_DECISIONS,OUT/"repro/private-inputs/privacy-decisions.json")
    return book,layout,cmd

def copy(source,target):
    target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists():
        assert sha(source)==sha(target),target
    else:
        tmp=target.with_suffix(target.suffix+".part")
        shutil.copyfile(source,tmp)
        assert sha(tmp)==sha(source)
        tmp.replace(target)
    assert sha(source)==sha(target)

def deliver():
    assert os.environ.get("FEB_DELIVERY"), "Set FEB_DELIVERY explicitly for a private handoff"
    assert not DEST.is_relative_to(OUT) and not OUT.is_relative_to(DEST)
    book,layout,cmd=verify_run()
    assert book in (OUT/"第二期交接报告.md").read_text()
    status("copying_for_parent_review",book=book)
    inventory={}
    for p in sorted(OUT.rglob("*")):
        if not p.is_file() or p.name in {"result.json","readback.json",".DS_Store"}:
            continue
        assert not p.is_symlink()
        name=str(p.relative_to(OUT))
        target=DEST/name
        copy(p,target)
        inventory[name]=dict(sha256=sha(p),readback=sha(target),bytes=p.stat().st_size)
    with zipfile.ZipFile(DEST/BOOK.name) as z:
        assert z.testzip() is None and {k:sha(z.read(k)) for k in z.namelist()}==load(DEST/"final-manifest.json")["entries"]
    save(OUT/"readback.json",dict(book=book,formal_path=DEST/BOOK.name,crc="ok",verified=now(),files=inventory))
    copy(OUT/"readback.json",DEST/"readback.json")
    result=dict(phase="ready_for_parent_review",parent_review="pending",publication_allowed=False,
       input_result_sha256=PIN,source=R,worktree=ROOT,formal_directory=DEST,
       epub=dict(title=TITLE,language="zh-CN",path=DEST/BOOK.name,sha256=book,bytes=BOOK.stat().st_size,
                 readback_sha256=sha(DEST/BOOK.name),rebuild_sha256=sha(QA/"reproduce"/BOOK.name)),
       counts=DATA["counts"],indices=IDS,translations=TRANS,ids=[a["source_id"] for a in ITEMS],
       categories={k:len(v) for k,v in load(OUT/"package.json")["groups"].items()},
       regression=dict(expected_failures=2,passed=15),epubcheck=load(OUT/"epubcheck.json")["checker"],
       layout=layout,screenshots=95,visually_reviewed=len(load(OUT/"visual-review.json")["samples"]),
       privacy=dict(projection=599,book=572,context_reviews=88,unresolved=0),
       shared_files_unchanged=15,compatibility=dict(svg=3,additional_code_overviews=2),
       fonts=dict(subsets=4,missing_codepoints_per_weight=67,detail="font-audit.json"),
       limitations=["每视口 208 个代码选择结果比正文少末尾一个 LF。无内部字符差异。",
                    "手机上长标识符会折行，字符图和终端缩略图宜放大阅读。保留可复制原字符及已有中译。",
                    "本机终端 SVG 使用系统 Menlo。未嵌入系统字库，其他设备回退及特殊字符不保证。",
                    "仅 Calibre 解析及离线 Chromium 重排。未测微信读书、原生分页、系统剪贴板和外部链接可用性。"],
       implementation_blockers=[],pending=["父代理独立内容、排版、隐私及发布复验"],commands=cmd,
       readback=dict(file="readback.json",sha256=sha(DEST/"readback.json"),files=len(inventory)),
       artifacts={k:dict(path=DEST/k,sha256=v["sha256"],bytes=v["bytes"]) for k,v in inventory.items() if "/" not in k},
       report=DEST/"第二期交接报告.md",source_kit=DEST/"repro",updated_at=now())
    save(OUT/"result.json",result)
    copy(OUT/"result.json",DEST/"result.json")
    save(QA/"result.json",result)
    assert sha(DEST/"result.json")==sha(QA/"result.json")
    status("ready_for_parent_review",book=book,result=sha(DEST/"result.json"),verified_files=len(inventory),publication_allowed=False)
    assert sha(DEST/"status.json")==sha(QA/"status.json")
    print("parent review pending",book,len(inventory),sha(DEST/"result.json"))

if __name__=="__main__":
    deliver()
