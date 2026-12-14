"""Two code figures rendered from text, independent of the 226 original media files."""
import io
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
from binding import sha

def render_overview(source,fonts):
    mono=fonts["fonts/ReaderMono-Regular.ttf"]
    han=fonts["fonts/ReaderHan-Regular.otf"]
    f0=ImageFont.truetype(io.BytesIO(mono),36)
    f1=ImageFont.truetype(io.BytesIO(han),36)
    sets=[TTFont(io.BytesIO(b)).getBestCmap() for b in (mono,han)]
    rows=source.splitlines()
    assert all(ord(c) in sets[0] or ord(c) in sets[1] for row in rows for c in row)
    step=f0.getlength("0")
    canvas=Image.new("RGB",(round(max(sum(1 if ord(c) in sets[0] else 2 for c in row) for row in rows)*step)+80,54*len(rows)+52),"#f2f6f5")
    pen=ImageDraw.Draw(canvas)
    for j,row in enumerate(rows):
        x=40
        for ch in row:
            mono=ord(ch) in sets[0]
            pen.text((x,j*54+66),ch,font=f0 if mono else f1,fill="#173333",anchor="ls")
            x+=step*(1 if mono else 2)
    buf=io.BytesIO()
    canvas.save(buf,"PNG")
    return buf.getvalue()
