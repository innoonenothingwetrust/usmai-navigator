import sys,os; sys.path.insert(0,'/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); A=sys.argv[1:]; sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
out,lang,hid=A[0],A[1],A[2]
with sync_playwright() as p:
    b,pg,errs=C.fresh(p)
    if lang=='ja': pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1500)
    pg.evaluate("document.getElementById('m-manual').click()"); pg.wait_for_timeout(2500)
    f=pg.query_selector('#mn-frame').content_frame(); f.evaluate("(h)=>document.getElementById(h).scrollIntoView()",hid); pg.wait_for_timeout(1500)
    print(pg.query_selector('#mn-frame').get_attribute('src'), errs)
    pg.screenshot(path=out); b.close()
