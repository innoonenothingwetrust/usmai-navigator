import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=False); pg.evaluate("document.getElementById('m-theory').click()"); pg.wait_for_timeout(1500)
    pg.evaluate("document.querySelectorAll('[data-thtab]')[1].click()"); pg.wait_for_timeout(1200)
    pg.evaluate("[...document.querySelectorAll('aside [data-th], #side [data-th]')].filter(e=>e.getBoundingClientRect().width>0)[2].click()"); pg.wait_for_timeout(2500)
    print(pg.evaluate("(()=>{const im=[...document.querySelectorAll('main img')]; return im.slice(0,6).map(i=>[i.getAttribute('src')||'(no src)',i.complete,i.naturalWidth,i.loading,i.getBoundingClientRect().width|0].join(' '))})()"))
    pg.evaluate("document.querySelector('main').scrollTop=99999"); pg.wait_for_timeout(2500)
    print(pg.evaluate("(()=>{const im=[...document.querySelectorAll('main img')]; return [im.length, im.filter(i=>i.complete&&i.naturalWidth===0).length, im.filter(i=>i.complete&&i.naturalWidth===0).slice(0,3).map(i=>i.getAttribute('src')||i.outerHTML.slice(0,120))]})()"))
    print(errs); b.close()
