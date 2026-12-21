import sys; sys.path.insert(0,'/home/claude/guide/capture'); sys.argv=sys.argv[:1]+['__none__']
import c_1109 as C
from base import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    # header at 1024, en and ja
    b,pg,errs=C.fresh(p,owner=True,w=1024,h=700); pg.evaluate("document.documentElement.dataset.theme='light'"); pg.wait_for_timeout(200)
    H="(()=>{const h=document.querySelector('.top');const u=h.querySelector('.usmrow').getBoundingClientRect();const t=h.querySelector('.togglecol').getBoundingClientRect();return [Math.round(h.getBoundingClientRect().height),Math.round(u.top),Math.round(u.bottom),Math.round(t.top), u.right<=1024]})()"
    print('hdr en 1024', pg.evaluate(H)); pg.screenshot(path=S+'hdr1024b.png', clip={'x':0,'y':0,'width':1024,'height':110})
    for w in (1000,1100,1101,1280):
        pg.set_viewport_size({'width':w,'height':700}); pg.wait_for_timeout(250); print('hdr',w,pg.evaluate(H))
    # narrow: theory tabs static
    pg.set_viewport_size({'width':800,'height':700}); pg.evaluate("document.getElementById('m-theory').click()"); pg.wait_for_timeout(900)
    print('narrow th-tabs', pg.evaluate("[getComputedStyle(document.querySelector('#t-theory .th-tabs')).position, getComputedStyle(document.querySelector('#t-theory>h2')).position]"))
    pg.set_viewport_size({'width':1300,'height':700}); pg.wait_for_timeout(200); print('wide th-tabs', pg.evaluate("getComputedStyle(document.querySelector('#t-theory .th-tabs')).position")); print(errs[:2]); b.close()
    # dark PAE page + workbench pinned PAE
    b,pg,errs=C.fresh(p,owner=True,w=1500,h=1000); D="document.documentElement.dataset.theme='dark'"; pg.evaluate(D)
    pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(800); pg.evaluate("location.hash='#PAE-PE-0046'"); pg.wait_for_timeout(900); pg.evaluate(D)
    pg.evaluate("document.querySelectorAll('.ann,.ann-layer,[data-ann]').forEach(e=>e.remove())"); pg.screenshot(path=S+'all_pae_dark.png', clip={'x':580,'y':90,'width':920,'height':640})
    pg.evaluate("[...document.querySelectorAll('button')].find(b=>/Post to Workbench/.test(b.textContent)).click()"); pg.wait_for_timeout(900)
    print('after post:', pg.evaluate("[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&/notebook|Post|Add/i.test(b.textContent)).map(b=>b.textContent.trim().slice(0,40)).slice(0,8)"))
    b.close()
