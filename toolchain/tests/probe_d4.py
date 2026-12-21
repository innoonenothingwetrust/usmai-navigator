import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
D="""()=>[...document.querySelectorAll('main button, main select, main [data-gm-act], main [data-sc-act], main [data-d4]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>e.tagName+'|'+[...e.attributes].filter(a=>a.name.startsWith('data-')).map(a=>a.name+'='+a.value).join(',')+'|'+e.textContent.trim().slice(0,40))"""
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True)
    pg.goto('file://'+C.NAV+'#game-D4-P'); pg.reload(); pg.wait_for_timeout(3500)
    for x in pg.evaluate(D)[:14]: print(' ',x)
    print('== team canvas'); pg.evaluate("[...document.querySelectorAll('button')].find(b=>/Team canvas/.test(b.textContent)).click()"); pg.wait_for_timeout(1500)
    for x in pg.evaluate(D)[:30]: print(' ',x)
    print('== scores'); pg.evaluate("[...document.querySelectorAll('button')].find(b=>/^Scores/.test(b.textContent.trim())).click()"); pg.wait_for_timeout(1500)
    for x in pg.evaluate(D)[:60]: print(' ',x)
    print(errs); b.close()
