import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1700,h=1000)
    pg.evaluate("document.documentElement.dataset.theme='dark'")
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(1200)
    pg.evaluate("[...document.querySelectorAll('[data-bia-step],.bia-tab')].find(x=>/A2/.test(x.textContent)).click()"); pg.wait_for_timeout(900)
    info=pg.evaluate("""()=>({foc:[...document.querySelectorAll('#bia-side .bia-pt.foc text')].map(t=>t.textContent), on:(document.querySelector('.bia-q8b.on')||{}).textContent,
      cls:[...document.querySelectorAll('#bia-side .bia-pt')].map(g=>g.getAttribute('class')+':'+g.querySelector('text').textContent),
      fill:getComputedStyle(document.querySelector('#bia-side .bia-pt circle')).fill, anim:getComputedStyle(document.querySelector('#bia-side .bia-pt.foc')||document.body).animationName})""")
    print(info, errs[:2])
    m=pg.query_selector('#bia-side svg.bia-map'); m.scroll_into_view_if_needed(); pg.add_style_tag(content="svg.bia-map .bia-pt.foc{animation:none!important}"); m.screenshot(path=S+'map_white.png')
    pg.add_style_tag(content="svg.bia-map .bia-pt.zU text{fill:#C00000!important}svg.bia-map .bia-pt.zM text{fill:#0000FF!important}svg.bia-map .bia-pt.zO text{fill:#FF9900!important}")
    m.screenshot(path=S+'map_zone.png')
    cv=pg.query_selector('.bia-cvw') or pg.query_selector('.bia-cvs'); cv.scroll_into_view_if_needed(); pg.wait_for_timeout(300); cv.screenshot(path=S+'cv_dark.png')
    # click another chip: focus follows
    pg.evaluate("document.querySelectorAll('.bia-q8b')[2].click()"); pg.wait_for_timeout(900)
    print(pg.evaluate("()=>({foc:[...document.querySelectorAll('#bia-side .bia-pt.foc text')].map(t=>t.textContent), on:(document.querySelector('.bia-q8b.on')||{}).textContent})"))
    b.close()
