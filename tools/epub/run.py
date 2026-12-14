"""Run the local recheck in a new directory. No publication or review-state writes."""

import argparse
import importlib.metadata
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
from datetime import datetime

from build import TITLE, ROOT, inputs, save, load, digest

TOOLS = "tools/epub/"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parent", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    parent = args.parent.resolve()
    out = args.out.resolve()
    qa = ROOT / ".epub-qa"
    qa.mkdir(exist_ok=True)
    os.chdir(ROOT)
    out.mkdir(parents=True, exist_ok=True)
    if any(f.name not in {"任务说明.md", ".DS_Store"} for f in out.iterdir()):
        raise SystemExit("Choose a fresh QA output directory")
    old, stage, before = inputs(parent)
    book = out / (TITLE + ".epub")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", CALIBRE_CONFIG_DIRECTORY=str(qa / "calibre"))
    env.setdefault(
        "MONO_DIR", str(Path.home() / ".hermes/skills/openclaw-imports/frontend-dev/canvas-fonts")
    )
    env.setdefault(
        "HAN_FONT",
        "/Applications/Android Studio.app/Contents/plugins/design-tools/resources/layoutlib/data/fonts/NotoSansCJK-Regular.ttc",
    )
    commands = []

    def run(name, argv, expected=0, **extra):
        path = out / (name + ".log")
        start = datetime.now().astimezone().isoformat()
        argv = list(map(str, argv))
        with path.open("w") as f:
            proc = subprocess.run(argv, stdout=f, stderr=subprocess.STDOUT, env=dict(env, **extra))
        commands.append(
            dict(name=name, start=start, argv=argv, env=extra, returncode=proc.returncode, log=path.name)
        )
        save(out / "commands.json", commands)
        print(name, proc.returncode, path.name, flush=True)
        if proc.returncode != expected:
            raise SystemExit(path.read_text()[-1600:])

    exe = sys.executable
    tests = [exe, "-m", "unittest", "discover", "-s", "tests", "-v"]
    run("calibre-version", ["calibre-debug", "--version"])
    run("python-version", [exe, "--version"])
    run("old-regressions", tests, 1, BOOK=str(old))
    assert "FAILED (failures=" in (out / "old-regressions.log").read_text()
    run("build", [exe, TOOLS + "build.py", parent, out])
    run("regressions", tests, BOOK=str(book))
    run("integrity", [exe, TOOLS + "check.py", parent, out])
    if shutil.which("epubcheck"):
        run("epubcheck-version", ["epubcheck", "--version"])
        run("epubcheck", ["epubcheck", book])
    run("render", [exe, TOOLS + "render.py", parent, out])
    run("git-unchanged", ["git", "diff", "--exit-code", "HEAD", "--", "months/2026-01"])
    assert inputs(parent)[2] == before == load(out / "inputs.json")
    info = load(out / "integrity.json")
    viewer = load(out / "calibre.json")
    assert viewer["new"]["book"] == digest(book.read_bytes()) == info["sha256"]
    for s in load(out / "screenshots.json"):
        assert digest((out / s["path"]).read_bytes()) == s["sha256"]
        assert s["book"] == viewer[s["edition"]]["book"]
    replay = " ".join(
        [
            shlex.quote(exe),
            TOOLS + "run.py",
            shlex.quote(str(parent)),
            '''".epub-qa/recheck-$(date +%Y%m%d-%H%M%S)"''',
        ]
    )
    save(
        out / "run.json",
        dict(
            cwd=str(ROOT),
            parent=str(parent),
            out=str(out),
            commands=commands,
            environment={
                k: env.get(k)
                for k in (
                    "PYTHONDONTWRITEBYTECODE",
                    "PYTHONPATH",
                    "HAN_FONT",
                    "MONO_DIR",
                    "CALIBRE_CONFIG_DIRECTORY",
                )
            },
            versions={
                k: importlib.metadata.version(k)
                for k in ("lxml", "Pillow", "fonttools", "markdown-it-py", "playwright")
            },
            originalUnchanged=True,
            rerun=replay,
            epubcheck=bool(shutil.which("epubcheck")),
        ),
    )


if __name__ == "__main__":
    main()
