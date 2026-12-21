import sys,os; sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); A=sys.argv[1:]; sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True)
    for h in A:
        if h.startswith('js:'): print(h, '=>', pg.evaluate(h[3:])); continue
        pg.goto('about:blank'); pg.goto('file://'+NAV+h, wait_until='commit'); pg.wait_for_timeout(3500)
        print(h, pg.evaluate("[...new Set([...document.querySelectorAll('#detail [id], #detail [class]')].slice(0,400).map(e=>e.id?('#'+e.id):('.'+String(e.className.baseVal??e.className).split(' ')[0])))].slice(0,45).join(' ')"))
    print(errs); b.close()
