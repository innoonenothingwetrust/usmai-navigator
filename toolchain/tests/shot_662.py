import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    for th in ['dark','light']:
        b,pg,errs=C.fresh(p,owner=True,w=1500,h=950)
        D="document.documentElement.dataset.theme='%s'"%th; pg.evaluate(D)
        pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
        pg.evaluate("location.hash='#PAE-RG-0004'"); pg.wait_for_timeout(900); pg.evaluate(D)
        pg.evaluate("document.querySelectorAll('.ann,.ann-layer,[data-ann]').forEach(e=>e.remove())")
        pg.screenshot(path=S+f'exp_{th}.png'); print(th,errs[:1]); b.close()
