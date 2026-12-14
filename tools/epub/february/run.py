"""Run from the worktree root. FEB_OUT must be under .epub-qa."""
import subprocess
from binding import *

JAR=Path(os.environ.get("EPUBCHECK_JAR", HERMES_HOME / "cache/epubcheck/5.4.0/unpacked/epubcheck-5.4.0/epubcheck.jar"))
PY=sys.executable
def execute(name,cmd,expected=0,**env):
    log=OUT/"commands.json"
    entries=load(log) if log.exists() else []
    rec=dict(stage=name,cwd=str(ROOT),command=cmd,started=now(),expected=expected,
             env={**{k:os.environ.get(k) for k in ("PYTHONPATH","PYTHONDONTWRITEBYTECODE","HAN_FONT","MONO_DIR","FEB_OUT")},**env})
    if BOOK.exists() and name not in ("bind","baseline","build"):
        rec["book"]=sha(BOOK)
    target=OUT/"logs"/f"{len(entries):03}-{name}.log"
    target.parent.mkdir(exist_ok=True,parents=True)
    with target.open("w") as f:
        r=subprocess.run(cmd,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT,env={**os.environ,**env})
    rec.update(returncode=r.returncode,finished=now(),log=str(target.relative_to(OUT)),log_sha256=sha(target))
    if name=="build" and r.returncode==0:
        rec["book"]=sha(BOOK)
    save(log,entries+[rec])
    output=target.read_text()
    print(name,r.returncode,output[-1700:],flush=True)
    if r.returncode!=expected:
        status(name+"_failed",exit_code=r.returncode,log=rec["log"])
        raise SystemExit(r.returncode or 1)
    if name=="baseline":
        assert "FAILED (failures=2)" in output and "前言缺" in output and "译题否定缺失" in output
    status(name+"_complete",exit_code=r.returncode,book=rec.get("book"),log=rec["log"])

if __name__=="__main__":
    tasks=["bind","baseline","build","tests","verify","epubcheck","reader"]
    for name in sys.argv[1:] or tasks:
        if name=="baseline":
            execute(name,[PY,"-m","unittest","discover","-s","tests","-p","test_february.py","-k","Regression","-v"],1,FEB_BASELINE="1")
        elif name=="tests":
            execute(name,[PY,"-m","unittest","discover","-s","tests","-p","test_february*.py","-v"],FEB_BASELINE="0")
        elif name=="epubcheck":
            assert sha(JAR.parents[2]/"epubcheck-5.4.0.zip")==load(ROOT/"docs/epub-layout-profile.json")["standard_validation"]["official_zip_sha256"]
            execute(name,["/usr/bin/java","-jar",str(JAR),str(BOOK),"-j",str(OUT/"epubcheck.json")])
            report=load(OUT/"epubcheck.json")
            assert report["checker"]["checkerVersion"]=="5.4.0" and not report["messages"]
            assert all(report["checker"][key]==0 for key in ("nFatal","nError","nWarning"))
        else:
            module={"bind":"binding","build":"edition","verify":"verify","reader":"reader"}[name]
            execute(name,[PY,"-u",str(HERE/(module+".py"))])
