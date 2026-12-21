import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=False); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1500)
    print(pg.evaluate("[...document.querySelectorAll('select')].map(s=>[s.id,s.className,[...s.attributes].filter(a=>a.name.startsWith('data-')).map(a=>a.name+'='+a.value).join(','),s.options.length,s.options[1]?.textContent.slice(0,30),s.getBoundingClientRect().width|0].join(' | '))"))
    b.close()
