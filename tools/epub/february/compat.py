"""Retain the source artwork as metadata-linked source records. Only the reading renditions change IDs."""
from binding import *
from lxml import etree as X
import re
from build import OPF,E

def adapt(blobs,opf,ma,md):
    changes=[]
    items={v.get("href"):v for v in ma}
    remote=re.search(rb'url\("(https://asciinema.org/fonts/[^"]+\.woff2[^"]*)"\)',blobs["a71/images/22.svg"])[1].decode()

    for n in ("01","02"):
        path="a71/images/"+n+".svg"
        display=path.replace(".svg","-reader.svg")
        orig=blobs[path]
        output=orig
        ids=re.findall(rb'\bid="([0-9][a-f0-9]+)"',orig)
        assert len(ids)==(4 if n=="01" else 2)
        for key in ids:
            assert orig.count(key)==2
            for pre,post in ((b'id="',b'"'),(b'url(#',b')')):
                assert orig.count(pre+key+post)==1
                output=output.replace(pre+key+post,pre+b"svg-"+key+post)
        blobs[display]=output
        items[path].set("href",display)
        E(md,OPF+"link",{"rel":"dcterms:source","href":path,"media-type":"image/svg+xml"})
        blobs["a71.xhtml"]=blobs["a71.xhtml"].replace(path.encode(),display.encode())
        changes.append(dict(path=path,display=display,original=sha(orig),rendition=sha(output),prefix="svg-",ids=[s.decode() for s in ids]))
    # EPUBCheck 5.4.0 flags the embedded @font-face both with and without remote-resources.
    # Keep its declaration intact in the linked original. The reading copy drops only the network rule.
    path="a71/images/22.svg"
    display=path.replace(".svg","-reader.svg")
    orig=blobs[path]
    face=re.search(rb"@font-face\s*\{[^}]+\}",orig)[0]
    assert remote.encode() in face
    output=orig.replace(face,b"")
    assert b"@font-face" not in output
    blobs[display]=output
    items[path].set("href",display)
    E(md,OPF+"link",{"rel":"dcterms:source","href":path,"media-type":"image/svg+xml"})
    blobs["a71.xhtml"]=blobs["a71.xhtml"].replace(path.encode(),display.encode())
    changes.append(dict(path=path,display=display,original=sha(orig),rendition=sha(output),removed_rule=face.decode()))
    return dict(remote=remote,images=changes)
