import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=900)
    pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.click('#m-work'); pg.wait_for_timeout(900)
    print(pg.evaluate("""()=>[...document.querySelectorAll('button')].filter(b=>/^(Targets|Threats|Security acts|Obligations|Security Domains)$/.test(b.textContent.trim())).map(b=>{const c=getComputedStyle(b);return b.textContent.trim()+' | '+b.className+' | '+c.color+' | '+c.backgroundColor+' | '+[...b.attributes].map(a=>a.name+'='+a.value).join(' ')})"""))
    # every element in dark whose text colour is pure blue on a non-transparent non-black background
    print(pg.evaluate("""()=>{const o={};document.querySelectorAll('body *').forEach(e=>{if(!e.offsetParent)return;const c=getComputedStyle(e);if(c.color==='rgb(0, 0, 255)'&&e.childElementCount===0&&e.textContent.trim()){let x=e,bg='';while(x&&x.nodeType===1){const k=getComputedStyle(x).backgroundColor;if(k!=='rgba(0, 0, 0, 0)'){bg=k;break}x=x.parentNode}const key=(e.className&&e.className.baseVal!==undefined?e.className.baseVal:e.className)+' on '+bg;o[key]=(o[key]||0)+1}});return o}"""))
    el=pg.query_selector('.wb-src') or pg.query_selector('#wb-src'); 
    pg.screenshot(path=S+'wb_dark.png', clip={'x':880,'y':150,'width':620,'height':330}); b.close()
