import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=1000); D="document.documentElement.dataset.theme='light'"; pg.evaluate(D)
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(800); pg.evaluate("location.hash='#PAE-RG-0004'"); pg.wait_for_timeout(900)
    pg.evaluate("[...document.querySelectorAll('button')].find(b=>/Post to Workbench/.test(b.textContent)).click()"); pg.wait_for_timeout(700)
    pg.evaluate("[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/New notebook/.test(b.textContent)).click()"); pg.wait_for_timeout(1200)
    pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelectorAll('.ann,.ann-layer,[data-ann]').forEach(e=>e.remove())")
    print(pg.evaluate("({pv:document.querySelectorAll('.pv1').length, hidden:(document.querySelector('.pv1 .pvw')||{}).hidden, blocks:document.querySelectorAll('.wb-card').length})"))
    pg.click('.pv1 [data-pv-tgl]'); pg.wait_for_timeout(400); print('open:', pg.evaluate("[document.querySelector('.pv1 .pvw').hidden, localStorage.getItem('usm-pv-wb'), localStorage.getItem('usm-pv')]"))
    el=pg.query_selector('.pv1'); el.scroll_into_view_if_needed(); pg.wait_for_timeout(300); pg.screenshot(path=S+'wb_pv.png')
    print(errs[:3]); b.close()
