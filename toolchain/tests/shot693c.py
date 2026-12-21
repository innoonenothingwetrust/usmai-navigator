import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    for th in ('dark','light'):
        pg.evaluate("(t)=>document.documentElement.setAttribute('data-theme',t)",th)
        pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(900)
        for src in ('tgt','thr','ctl','fw','chain'):
            pg.evaluate("(s)=>document.querySelector('[data-wb-src=\"'+s+'\"]').click()",src); pg.wait_for_timeout(500)
            pg.screenshot(path=OUT+f'v693c_wb_{src}_{th}.png',clip={'x':1010,'y':150,'width':440,'height':560})
        pg.evaluate("document.getElementById('m-chains').click()"); pg.wait_for_timeout(900)
        pg.evaluate("(()=>{const c=document.querySelector('#chains .chip'); c&&c.click()})()"); pg.wait_for_timeout(700)
        pg.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Clear all'); })()")
        pg.screenshot(path=OUT+f'v693c_expr_{th}.png',clip={'x':0,'y':60,'width':400,'height':940})
    print('errs',pg.errs[:3]); R.close()
