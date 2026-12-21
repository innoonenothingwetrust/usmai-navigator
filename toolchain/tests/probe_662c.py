import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
JS="""()=>{const out=[];document.querySelectorAll('svg').forEach(s=>{if(!s.querySelector('.bd-n'))return;let e=s,bg='';while(e&&e.nodeType===1){const c=getComputedStyle(e).backgroundColor;if(c&&c!=='rgba(0, 0, 0, 0)'){bg=c+' @'+(e.id||e.className.baseVal||e.className);break}e=e.parentNode}out.push((s.id||s.getAttribute('class'))+' -> '+bg)});return out}"""
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True)
    pg.evaluate("document.documentElement.dataset.theme='dark'")
    C.open_build_model(pg); pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.wait_for_timeout(300); print('build',pg.evaluate(JS))
    C.open_project(pg); pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.wait_for_timeout(300); print('project',pg.evaluate(JS))
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(1200); print('bia',pg.evaluate(JS))
    print(errs[:2]); b.close()
