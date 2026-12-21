import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
from PIL import Image
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    # header widths (trainer)
    b,pg,errs=C.fresh(p,owner=True,w=1200,h=800); pg.evaluate("document.documentElement.dataset.theme='dark'")
    H="(()=>{const h=document.querySelector('.top');const u=h.querySelector('.usmrow').getBoundingClientRect();const t=h.querySelector('.togglecol').getBoundingClientRect();const m=h.querySelector('.modes').getBoundingClientRect();return {h:Math.round(h.getBoundingClientRect().height),key:[Math.round(u.top),Math.round(u.bottom),Math.round(u.left)],team:[Math.round(t.top),Math.round(t.bottom),Math.round(t.left),Math.round(t.right)],modesTop:Math.round(m.top)}})()"
    for w in (1100,1150,1200,1250,1300,1301,1400):
        pg.set_viewport_size({'width':w,'height':800}); pg.wait_for_timeout(250); print(w,pg.evaluate(H))
    pg.set_viewport_size({'width':1200,'height':800}); pg.wait_for_timeout(250); pg.screenshot(path=S+'hdr1200.png', clip={'x':0,'y':0,'width':1200,'height':120})
    # issues canvas on dark: red cross
    C.open_build_model(pg); pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.wait_for_timeout(300)
    pg.evaluate("const e=[...document.querySelectorAll('button')].find(b=>/^.?\\s*Issues/.test(b.textContent.trim())); if(e) e.click()"); pg.wait_for_timeout(700)
    print('badge stroke', pg.evaluate("getComputedStyle(document.querySelector('.bd-issm path:not(.h)')).stroke"))
    bb=pg.query_selector('#bdsvg').bounding_box(); pg.screenshot(path=S+'x664.png', clip={'x':bb['x'],'y':bb['y'],'width':min(700,bb['width']),'height':min(420,bb['height'])})
    print(errs[:2]); b.close()
    # member: colour buttons on dark
    b,pg,errs=C.fresh(p,owner=False,w=1300,h=900); pg.evaluate("document.documentElement.dataset.theme='dark'")
    pg.evaluate("const e=document.querySelector('.tmhud'); if(e) e.click()"); pg.wait_for_timeout(700)
    print('colb', pg.evaluate("[...document.querySelectorAll('.tm-colb')].map(b=>b.textContent+':'+getComputedStyle(b).color+'/'+getComputedStyle(b,'::before').backgroundColor)"))
    el=pg.query_selector('.tm-cols')
    if el:
        bb=el.bounding_box(); pg.screenshot(path=S+'colb1.png', clip={'x':bb['x']-10,'y':bb['y']-40,'width':520,'height':100})
        pg.click('.tm-colb[data-tm-col=\"blue\"]'); pg.wait_for_timeout(500); el=pg.query_selector('.tm-cols'); bb=el.bounding_box(); pg.screenshot(path=S+'colb2.png', clip={'x':bb['x']-10,'y':bb['y']-40,'width':520,'height':100})
    print(errs[:2]); b.close()
