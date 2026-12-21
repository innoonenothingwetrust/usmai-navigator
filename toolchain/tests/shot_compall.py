import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1440,h=1000); pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(700); pg.select_option('[data-wkx="pick"]','bank|3'); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelector('.bia-wkv [data-wk-comp]').click()"); pg.wait_for_timeout(900); pg.click('.comp-ar >> nth=2'); pg.wait_for_timeout(900); pg.evaluate("document.querySelector('main').scrollTop=0")
    pg.screenshot(path='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/compall.png'); b.close()
