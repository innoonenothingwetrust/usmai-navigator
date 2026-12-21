import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
SCAN="""()=>{const o={};document.querySelectorAll('body *').forEach(e=>{if(!e.offsetParent)return;const c=getComputedStyle(e);const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());if(c.color==='rgb(0, 0, 255)'&&own){let x=e,bg='';while(x&&x.nodeType===1){const k=getComputedStyle(x).backgroundColor;if(k!=='rgba(0, 0, 0, 0)'){bg=k;break}x=x.parentNode}if(bg==='rgb(22, 32, 58)'){const key=e.tagName+'.'+(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className);o[key]=(o[key]||0)+1}}});return o}"""
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=900)
    D="document.documentElement.dataset.theme='dark'"
    pg.evaluate(D)
    for m in ['m-work','m-chains','m-tq','m-graph','m-build','m-usecases','m-train']:
        try:
            pg.evaluate("i=>{const e=document.getElementById(i); if(e) e.click()}",m); pg.wait_for_timeout(900); pg.evaluate(D); print(m, pg.evaluate(SCAN))
        except Exception as e: print(m,'ERR',str(e)[:80])
    pg.click('#m-work'); pg.wait_for_timeout(700)
    for src in ['thr','ctl','fw','chain','tgt']:
        pg.click(f'[data-wb-src="{src}"]'); pg.wait_for_timeout(500); print('wb',src,pg.evaluate(SCAN))
    pg.screenshot(path=S+'wb_dark2.png', clip={'x':880,'y':150,'width':620,'height':330})
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(1200); print('bia',pg.evaluate(SCAN))
    pg.evaluate("document.documentElement.dataset.theme='light'"); pg.click('#m-work'); pg.wait_for_timeout(700)
    print('light tabs',pg.evaluate("[...document.querySelectorAll('.wb-tab-b')].map(b=>getComputedStyle(b).color+'/'+getComputedStyle(b).backgroundColor)"))
    print(errs[:2]); b.close()
