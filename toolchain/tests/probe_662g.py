import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=950)
    D="document.documentElement.dataset.theme='dark'"; pg.evaluate(D)
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900); pg.evaluate("location.hash='#PAE-RG-0004'"); pg.wait_for_timeout(900); pg.evaluate(D)
    print(pg.evaluate("""()=>{const o={};document.querySelectorAll('body *').forEach(e=>{if(!e.offsetParent)return;const c=getComputedStyle(e).backgroundColor;if(c==='rgba(0, 0, 0, 0)'||c==='rgb(0, 0, 0)')return;const k=e.tagName+'.'+(e.className.baseVal!==undefined?e.className.baseVal:e.className)+' '+c;o[k]=(o[k]||0)+1});return o}"""))
    print('TAG', pg.evaluate("(document.querySelector('.tag.ck')||document.querySelector('.tags')||{}).outerHTML").__str__()[:900])
    print('SC', pg.evaluate("document.querySelector('.selbar').outerHTML")[:1200])
    print('SIDE', pg.evaluate("""(()=>{const h=[...document.querySelectorAll('*')].find(e=>e.childElementCount<4&&/REQUIRED BY FRAMEWORKS/i.test(e.textContent)&&e.textContent.length<40);let s=h;while(s&&s.textContent.length<300)s=s.parentNode;return s.outerHTML.slice(0,2600)})()"""))
    b.close()
