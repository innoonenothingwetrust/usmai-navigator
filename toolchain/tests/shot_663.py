import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,w=1500,h=900); C.open_build_model(pg)
    pg.evaluate("document.documentElement.dataset.theme='light'")
    pg.evaluate("(()=>{const n=[...document.querySelectorAll('.bd-n')]; })()")
    # make an issue: delete one node via the model is complex; open the Issues pill whatever its count
    print(pg.evaluate("[...document.querySelectorAll('button')].filter(b=>/Issues|Check/.test(b.textContent)).map(b=>b.className+':'+b.textContent.trim().slice(0,30))"))
    pg.evaluate("const e=[...document.querySelectorAll('button')].find(b=>/^.?\\s*Issues/.test(b.textContent.trim())); if(e) e.click()"); pg.wait_for_timeout(700)
    print(pg.evaluate("({nx:[...document.querySelectorAll('.nx')].filter(e=>e.offsetParent).map(e=>e.textContent).join(''), badge:document.querySelectorAll('.bd-issm path.h').length, sq:document.body.innerText.split('■').length-1})"))
    pg.screenshot(path=S+'iss_full.png', clip={'x':0,'y':100,'width':600,'height':560})
    bb=pg.query_selector('#bdsvg').bounding_box()
    pg.screenshot(path=S+'iss_light.png', clip={'x':bb['x']-10,'y':bb['y']-10,'width':bb['width']+20,'height':bb['height']+20})
    pg.evaluate("document.documentElement.dataset.theme='dark'"); pg.wait_for_timeout(300)
    pg.screenshot(path=S+'iss_dark.png', clip={'x':bb['x']-10,'y':bb['y']-10,'width':bb['width']+20,'height':bb['height']+20})
    pg.evaluate("document.documentElement.lang='ja'"); print(errs[:2]); b.close()
