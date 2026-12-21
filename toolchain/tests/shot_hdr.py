import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    b,pg,errs=C.fresh(p,owner=True,w=1024,h=700)
    pg.evaluate("document.documentElement.dataset.theme='light'"); pg.wait_for_timeout(300)
    print(pg.evaluate("(()=>{const h=document.querySelector('header')||document.querySelector('.top');const r=h.getBoundingClientRect();return [h.className,r.height,[...h.children].map(c=>c.className+':'+Math.round(c.getBoundingClientRect().top)+'-'+Math.round(c.getBoundingClientRect().bottom)+' w'+Math.round(c.getBoundingClientRect().width))]})()"))
    pg.screenshot(path=S+'hdr1024.png', clip={'x':0,'y':0,'width':1024,'height':130}); b.close()
