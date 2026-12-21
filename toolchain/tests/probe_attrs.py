import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
A="""()=>{const m={}; document.querySelectorAll('aside *, #side *, nav *, main *').forEach(e=>{ if(e.getBoundingClientRect().width===0) return; for(const a of e.attributes) if(a.name.startsWith('data-')&&!/^data-(cap|i18n)/.test(a.name)) m[a.name]=(m[a.name]||0)+1; }); return Object.entries(m).sort((a,b)=>b[1]-a[1]).slice(0,22).map(x=>x.join(':')).join(' ')}"""
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True)
    for m in ['m-graph','m-theory','m-manual','m-threats','m-chains','m-build','m-work']:
        pg.evaluate("i=>document.getElementById(i).click()",m); pg.wait_for_timeout(1500); print(m,'|',pg.evaluate(A))
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx="pick"]','bank|3'); pg.wait_for_timeout(900); print('project ex |',pg.evaluate(A))
    pg.evaluate("document.querySelector('.bia-wkv [data-wk-bia], .bia-wkv button')?.click()"); pg.wait_for_timeout(900); print('bia? |',pg.evaluate(A)); print(pg.evaluate("[...document.querySelectorAll('.bia-wkv *')].filter(e=>e.tagName==='BUTTON').map(e=>[...e.attributes].map(a=>a.name).join(',')+':'+e.textContent.trim().slice(0,14))"))
    b.close()
