import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=1000)
    pg.evaluate("document.documentElement.dataset.theme='light'")
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(800); pg.evaluate("location.hash='#PAE-RG-0004'"); pg.wait_for_timeout(900)
    pg.click('[data-pv-tgl]'); pg.wait_for_timeout(200); c1=pg.evaluate("document.querySelector('#detail .pv1 .pvw').hidden"); pg.click('[data-pv-tgl]'); pg.wait_for_timeout(200); c2=pg.evaluate("document.querySelector('#detail .pv1 .pvw').hidden"); print('PAE page toggle closed/open:',c1,c2)
    pg.evaluate("[...document.querySelectorAll('button')].find(b=>/Open in graph/.test(b.textContent)).click()"); pg.wait_for_timeout(1800)
    pg.evaluate("document.querySelectorAll('.ann,.ann-layer,[data-ann]').forEach(e=>e.remove())")
    print(pg.evaluate("({mode:document.querySelector('#m-graph').getAttribute('aria-pressed'), pv:!!document.querySelector('#detail .pv1 svg.pv'), n:document.querySelectorAll('.pv1').length, peek:document.querySelectorAll('.peek-b .pv1,#rtcard .pv1,.xcard .pv1').length})"))
    pg.screenshot(path=S+'pvg_light.png')
    pg.click('#detail [data-pv-tgl]'); pg.wait_for_timeout(300); print('graph closed:', pg.evaluate("document.querySelector('#detail .pv1 .pvw').hidden"))
    pg.click('#detail [data-pv-tgl]'); pg.wait_for_timeout(300)
    pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.wait_for_timeout(300); pg.screenshot(path=S+'pvg_dark.png')
    pg.click('#detail [data-pv-all]'); pg.wait_for_timeout(1200); print('all ->', pg.evaluate("[document.querySelector('#m-threats').getAttribute('aria-pressed'), document.querySelectorAll('#detail .pv-row[data-open]').length]"))
    print(errs[:3]); b.close()
