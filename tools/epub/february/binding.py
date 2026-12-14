"""February only. All path selections and regression fixtures derive from the signed-off input list."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Integrity checks require assertions")
HERE = Path(__file__).resolve().parent
CORE = HERE.parent
ROOT = CORE.parents[1]
sys.path.insert(1, str(CORE))
QA = ROOT / ".epub-qa"
OUT = Path(os.environ.get("FEB_OUT", QA / "run")).resolve()
HERMES_HOME = Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes"))
DEST = Path(os.environ.get("FEB_DELIVERY", QA / "february-delivery")).resolve()
assert OUT.is_relative_to(QA) and OUT != QA
BATCH = Path(os.environ.get("FEB_BATCH", HERMES_HOME / "state/reading-weekly/batches/2026-02")).resolve()
CORE_PIN_FILE = HERE / "core-pins.json"
PRIVACY_DECISIONS = Path(os.environ.get("FEB_PRIVACY_DECISIONS", BATCH / "publication-inputs/privacy-decisions.json")).resolve()
P = BATCH / "parent-preflight-20261214"
R = BATCH / "parent-remediation-20261214"
W = BATCH / "final-convergence-20261214-104429"
SRC = R / "out"
PIN = "ec04a7b5774ee4fc324b7c3c7e828701c28f41c642fdbed28e448128908a3c8c"
TITLE = "Gracker文章精选-2026-第二期"
BOOK = OUT / (TITLE + ".epub")
IDS = [2,3,4,16,19,20,21,22,23,24,27,28,29,30,33,36,37,38,40,41,42,44,45,46,48,49,50,53,56,57,58,60,62,65,66,68,69,70,71,73,77,78,79]
TRANS = [44,45,46,48,50,53,56,57,58,60,65,66,68,70,71,73,77,79]
FIELDS = set("title author published input_url canonical_url lane".split())

def load(p):
    return json.loads(p.read_text())

def save(p, value):
    p.parent.mkdir(parents=True,exist_ok=True)
    tmp = p.with_suffix(p.suffix+".part")
    tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2,default=str)+"\n")
    tmp.replace(p)

def sha(data):
    if isinstance(data,Path):
        data = data.read_bytes()
    if isinstance(data,str):
        data = data.encode()
    return hashlib.sha256(data).hexdigest()

def now():
    return dt.datetime.now().astimezone().isoformat()

def status(phase, **fields):
    path = (QA if OUT==QA/"run" else OUT) / "status.json"
    rec = load(path) if path.exists() else {}
    step = dict(phase=phase,updated_at=now(),**fields)
    rec.setdefault("checkpoints",[]).append(step)
    rec.update(phase=phase, updated_at=step["updated_at"],publication_allowed=False,
               parent_review="pending",input_result_sha256=PIN,article_count=43,output=str(OUT))
    save(path,rec)
    if os.environ.get("FEB_MIRROR_STATUS") == "1":
        save(DEST / path.name,rec)

def core_check():
    files = load(CORE_PIN_FILE)["files"]
    assert len(set(x["path"] for x in files))==len(files)==15
    for v in files:
        v["actual"] = sha(ROOT/v["path"])
        assert v["sha256"] == v["actual"],v
    assert sha(CORE/"theme/book.css")=="e67c88eccd63c2aa4d11fd9ebe19b600a4d4286142c67d1184127b2f397b135a"
    return files

assert sha(R/"result.json")==PIN
DATA = load(R/"result.json")
ITEMS = DATA["items"]
BASE = load(R/"baseline.json")["articles"]
assert [x["index"] for x in ITEMS]==IDS and DATA["translations"]==TRANS

def package(i):
    return Path(BASE[str(i)]["package"])

def parts(a):
    return [n for n in ("original","translation","editor") if n+".md" in a["files"]
            and (SRC/a["id"]/(n+".md")).read_text().strip()]

def bind():
    cert=load(P/"corrected-material-verification.json")
    ledger=P/"parent-review-ledger.json"
    assert cert["source_result_sha256"]==PIN and cert["parent_ledger_sha256"]==sha(ledger)
    selected=[(q["index"],q["source_id"]) for q in load(ledger)["items"] if q["decision"]=="publish_candidate"]
    assert selected==[(a["index"],a["source_id"]) for a in ITEMS]
    assert len(set(y for x,y in selected))==43 and [q["id"] for q in ITEMS]==load(ledger)["candidate_ids"]
    for name,v in DATA["artifacts"].items():
        assert sha(R/name)==v["sha256"]
    assert ITEMS==load(Path(DATA["manifest"]))["items"]
    hashes={str(p.relative_to(SRC)):sha(p) for p in sorted(SRC.rglob("*")) if p.is_file()}
    assert len(hashes)==416 and hashes==cert["files"]=={f["relative_path"]:f["sha256"] for a in ITEMS for f in a["files"].values()}
    for a in ITEMS:
        d=SRC/a["id"]
        assert Path(a["path"])==d and load(d/"source.json")==a["source"] and set(a["source"])==FIELDS
        assert (d/"summary.md").read_text().strip()==a["summary"] and 0<len(a["summary"])<=100
        assert ("translation" in parts(a))==(a["index"] in TRANS)==a["translation"]
        assert ("editor" in parts(a))==a["editor_present"]
        for k,f in a["files"].items():
            assert Path(f["path"])==d/k and f["relative_path"]==str((d/k).relative_to(SRC))
    save(OUT/"inputs.json",dict(result_sha256=PIN,source=R,ledger=sha(ledger),parent=sha(P/"corrected-material-verification.json"),
                                items=ITEMS,counts=DATA["counts"],core=core_check()))
    print(DATA["counts"],flush=True)

if __name__=="__main__":
    bind()
    status("inputs_verified",counts=DATA["counts"],core_files=15)
