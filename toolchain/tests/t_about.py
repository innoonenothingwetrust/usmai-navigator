"""t_about.py: in Japanese, the About text of each palette icon placed on the canvas is shown in Japanese (v633)."""
import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C, re
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=False); pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1300); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1200)
    n=pg.evaluate("document.querySelectorAll('[data-bd-add]').length"); bad=[]; okc=0
    for i in range(n):
        pg.evaluate("i=>document.querySelectorAll('[data-bd-add]')[i].click()",i); pg.wait_for_timeout(450)
        t=pg.evaluate("(()=>{const s=document.querySelector('#bd-grid .bd-side, .bd-side'); return s?s.innerText:''})()")
        code=pg.evaluate("i=>document.querySelectorAll('[data-bd-add]')[i].getAttribute('data-bd-add')",i)
        eng=[l for l in t.split('\n') if re.search(r'[A-Za-z]{4,} [a-z]{3,} [a-z]{2,} [a-z]{3,}',l) and not re.search(r'[぀-ヿ一-鿿]',l)]
        if eng: bad.append((code,eng[0][:90]))
        else: okc+=1
    print('icons',n,'| About and panel in Japanese for',okc,'| English lines left:',bad[:8]); print('errors',errs[:2]); print('SUMMARY',okc,'of',n); b.close()
