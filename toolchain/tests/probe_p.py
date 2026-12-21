import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
B="""(sc)=>[...document.querySelectorAll(sc+' button, '+sc+' select, '+sc+' a')].filter(e=>e.getBoundingClientRect().width>0).map(e=>(e.id?'#'+e.id+' ':'')+(e.className?'.'+String(e.className).split(' ')[0]+' ':'')+[...e.attributes].filter(a=>a.name.startsWith('data-')).map(a=>a.name+'='+a.value).join(',')+'|'+e.textContent.trim().slice(0,22)).slice(0,60)"""
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True); pg.goto('file://'+C.NAV+'#game-E8'); pg.reload(); pg.wait_for_timeout(3200); pg.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('[data-bd-view=\"board\"]').click()"); pg.wait_for_timeout(1200); print('BOARD',[x for x in pg.evaluate(B,'main') if 'bd-add' not in x][:26])
    print('classes',pg.evaluate("[...new Set([...document.querySelectorAll('main [class]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>String(e.className).split(' ')[0]))].slice(0,50).join(' ')"))
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(1100); pg.evaluate("document.querySelector('[data-bia-step]')?.click()"); pg.wait_for_timeout(700)
    print('BIA',[x for x in pg.evaluate(B,'main') if 'bia-k' not in x and 'bia-p' not in x][:30]); print('cv classes',pg.evaluate("[...new Set([...document.querySelectorAll('main [class*=cv], main [class*=canvas]')].map(e=>e.tagName+'.'+String(e.className.baseVal??e.className).split(' ')[0]))].join(' ')"))
    b.close()
