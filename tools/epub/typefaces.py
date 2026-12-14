"""Build deterministic, horizontal, static OpenType faces from local OFL sources."""

import io
import os
from pathlib import Path

from fontTools import subset, version
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from issue import HERE, digest


def build_fonts(characters):
    han = Path(os.environ["HAN_FONT"])
    mono = Path(os.environ["MONO_DIR"])
    data, report = {}, []
    for family, upstream, url in [
        ("ReaderHan", "NotoSansCJK", "https://github.com/notofonts/noto-cjk/tree/main/Sans"),
        ("ReaderMono", "JetBrainsMono", "https://github.com/JetBrains/JetBrainsMono"),
    ]:
        lic = (HERE / "licenses" / (upstream + "-OFL.txt")).read_text()
        for weight, style in ((400, "Regular"), (700, "Bold")):
            cjk = family == "ReaderHan"
            path = han if cjk else mono / (upstream + "-" + style + ".ttf")
            face = TTFont(path, fontNumber=2 if cjk else 0, recalcTimestamp=False)
            names = face["name"]
            assert names.getDebugName(0) in lic and "Open Font License" in names.getDebugName(13)
            assert names.getDebugName(1) == ("Noto Sans CJK SC" if cjk else "JetBrains Mono")
            assert not face["OS/2"].fsType
            name = family + "-" + style
            record = dict(
                file=path.name,
                face=2 if cjk else 0,
                version=names.getDebugName(5),
                source=url,
                original=digest(path.read_bytes()),
                sourceBytes=path.stat().st_size,
                fontTools=version,
                weight=weight,
                license=upstream + "-OFL.txt",
            )
            opts = subset.Options()
            opts.layout_features = []  # no discretionary ligatures in source code
            opts.name_IDs = ["*"]
            opts.drop_tables += ["vhea", "vmtx", "VORG", "VVAR", "BASE"]
            sub = subset.Subsetter(options=opts)
            sub.populate(text="".join(sorted(characters | set(map(chr, range(32, 127))))))
            sub.subset(face)
            if cjk:
                instantiateVariableFont(face, {"wght": weight}, inplace=True, downgradeCFF2=True)
                face["CFF "].cff.fontNames[0] = name
                for n, fd in enumerate(face["CFF "].cff.topDictIndex[0].FDArray):
                    fd.FontName = name + "-" + str(n)
            for tag in ["STAT", "DSIG"]:
                if tag in face:
                    del face[tag]
            names = face["name"]
            names.names = [r for r in names.names if r.nameID in {0, 5, 7, 8, 9, 10, 11, 12, 14}]
            for field, value in {
                1: family,
                2: style,
                3: name + "-20261214",
                4: family + " " + style,
                6: name,
                13: lic,
            }.items():
                names.setName(value, field, 3, 1, 1033)
            face["OS/2"].fsSelection = (face["OS/2"].fsSelection & ~96) | (32 if weight == 700 else 64)
            face["head"].macStyle = 1 if weight == 700 else 0
            assert "fvar" not in face and "CFF2" not in face and face["OS/2"].usWeightClass == weight
            buf = io.BytesIO()
            face.save(buf)
            href = "fonts/" + name + (".otf" if cjk else ".ttf")
            data[href] = buf.getvalue()
            record.update(
                href=href, bytes=len(data[href]), sha256=digest(data[href]), cmap=len(face.getBestCmap())
            )
            report.append(record)
    return data, report
