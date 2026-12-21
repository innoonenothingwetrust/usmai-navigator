import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=1000)
    pg.evaluate("document.documentElement.dataset.theme='light'")
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
    pg.evaluate("location.hash='#PAE-PE-0046'"); pg.wait_for_timeout(1000)
    pg.evaluate("document.querySelectorAll('.ann,.ann-layer,[data-ann]').forEach(e=>e.remove())")
    print(pg.evaluate("({pv:!!document.querySelector('#detail .pv1 svg.pv'), all:(document.querySelector('[data-pv-all]')||{}).textContent, rows:document.querySelectorAll('#detail .pv1 .pv-row').length})"))
    pg.screenshot(path=S+'pv_light.png')
    pg.click('[data-pv-tgl]'); pg.wait_for_timeout(300); print('closed', pg.evaluate("document.querySelector('#detail .pv1 .pvw').hidden"), pg.evaluate("localStorage.getItem('usm-pv')"))
    pg.evaluate("location.hash='#PAE-RG-0004'"); pg.wait_for_timeout(900); print('stays closed on next PAE', pg.evaluate("document.querySelector('#detail .pv1 .pvw').hidden"))
    pg.click('[data-pv-tgl]'); pg.wait_for_timeout(300)
    pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.wait_for_timeout(300); pg.evaluate("document.querySelectorAll('.ann,.ann-layer,[data-ann]').forEach(e=>e.remove())"); pg.screenshot(path=S+'pv_dark.png')
    pg.click('[data-pv-all]'); pg.wait_for_timeout(1200); print('all ->', pg.evaluate("[document.querySelector('#m-threats').getAttribute('aria-pressed')||document.querySelector('#m-threats').className, (document.querySelector('#pv-h')||{}).textContent, document.querySelectorAll('#detail .pv-row[data-open]').length]"))
    pg.evaluate("document.querySelector('#detail .pv-row[data-open]').dispatchEvent(new MouseEvent('click',{bubbles:true}))"); pg.wait_for_timeout(1000); print('row opens PAE; view on it:', pg.evaluate("!!document.querySelector('#detail .pv1 svg.pv')"))
    # count PAEs without the view
    print(pg.evaluate("(()=>{let n=0,no=0;for(const p of D.paes){n++; if(!(p.tgt&&p.thr&&TG[p.tgt]&&TC[p.thr])) no++;} return [n,no]})()") if pg.evaluate("typeof D!=='undefined'") else 'D not global')
    print(errs[:3]); b.close()
