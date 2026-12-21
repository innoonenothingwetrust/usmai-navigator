import sys,re; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
txt=lambda pg: pg.evaluate("document.querySelector('main').innerText").replace('\n',' | ')
def seg(t,k,n=260):
    i=t.find(k); return t[max(0,i-60):i+n] if i>=0 else '(no %s)'%k
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True); pg.on('dialog',lambda d:(print('DIALOG',d.message),d.accept()))
    pg.goto('file://'+C.NAV+'#game-D4-P'); pg.reload(); pg.wait_for_timeout(3500)
    pg.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); pg.wait_for_timeout(1200); pg.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); pg.wait_for_timeout(1200); t=txt(pg); print('A',seg(t,'Draw'))
    for i in range(3):
        pg.evaluate("document.querySelector('[data-bd-rv=\"clk\"][data-c=\"next\"]').click()"); pg.wait_for_timeout(600); print('N',seg(txt(pg),'Next stage',60)[-170:])
    pg.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); pg.wait_for_timeout(1000)
    pg.evaluate("document.querySelector('[data-bd-rv=\"lock\"]').click()"); pg.wait_for_timeout(900); t=txt(pg); print('L',seg(t,'Draw',420)); print([x for x in pg.evaluate("[...document.querySelectorAll('main [data-bd-rv]')].map(e=>e.getAttribute('data-bd-rv')+':'+e.textContent.trim().slice(0,22))") if 'perf' not in x])
    print(errs); b.close()
