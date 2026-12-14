from proof import *
from privacy import audit
if __name__=="__main__":
    bind()
    with zipfile.ZipFile(BOOK) as z:
        roots=check_package(z)
        fonts(z,roots)
        provenance(z,roots)
        audit(z)
