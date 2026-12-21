import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=950)
    D="document.documentElement.dataset.theme='dark'"; pg.evaluate(D)
    for m in ['m-chains','m-work','m-threats','m-graph']:
        pg.evaluate("i=>document.getElementById(i).click()",m); pg.wait_for_timeout(1200)
        print(m, pg.evaluate("""()=>{const o={};document.querySelectorAll('body *').forEach(e=>{if(e.childElementCount||!e.offsetParent)return;const t=e.textContent.trim();if(!/^\\d{1,2}$/.test(t)&&!/^[A-Z]{1,3}\\d?$/.test(t))return;const c=getComputedStyle(e);const k=e.tagName+'.'+e.className+' < '+e.parentNode.className+' '+c.color;o[k]=(o[k]||0)+1});return o}"""))
    print(pg.evaluate("""()=>{const e=[...document.querySelectorAll('.layer-h .lt')].find(x=>x.offsetParent&&getComputedStyle(x).color==='rgb(0, 0, 255)');if(!e)return null;const out=[];for(const sh of document.styleSheets){let R=[];try{R=sh.cssRules}catch(x){continue}for(const r of R){try{if(r.selectorText&&(e.matches(r.selectorText)||e.parentNode.matches(r.selectorText))&&/color/.test(r.cssText))out.push(r.cssText.slice(0,160))}catch(x){}}}return [e.parentNode.className,e.parentNode.getAttribute('style'),out]}"""))
    b.close()
