import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    for th in ['dark','light']:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1700,'height':1000}, device_scale_factor=4)
        pg.add_init_script(MOCK); pg.add_init_script(C.OWNER); pg.route("**fonts.g**", lambda r: r.abort()); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('file://'+NAV, wait_until='commit', timeout=60000); pg.wait_for_selector("#m-bia",state="attached",timeout=60000); pg.wait_for_timeout(2500)
        pg.evaluate("t=>document.documentElement.dataset.theme=t",th)
        pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx=\"pick\"]','bank|3'); pg.wait_for_timeout(1200)
        pg.evaluate("[...document.querySelectorAll('[data-bia-step],.bia-tab')].find(x=>/A2/.test(x.textContent)).click()"); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelectorAll('.bia-q8b')[0].click()"); pg.wait_for_timeout(1000)
        cv=pg.query_selector('.bia-cvw'); cv.scroll_into_view_if_needed(); pg.wait_for_timeout(300); bb=cv.bounding_box()
        pg.screenshot(path=S+f'cvz_{th}.png', clip={'x':bb['x']+bb['width']*0.52,'y':bb['y'],'width':bb['width']*0.2,'height':230})
        print(th, errs[:2]); b.close()
