import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    print(pg.evaluate("[...document.querySelectorAll('[id^=\"m-\"]')].map(b=>b.id)"))
    for th in ('dark','light'):
        pg.evaluate("(t)=>document.documentElement.setAttribute('data-theme',t)",th)
        for v in ('m-graph','m-chains','m-work'):
            if not pg.evaluate("(v)=>{const b=document.getElementById(v); if(b){b.click(); return true} return false}",v): continue
            pg.wait_for_timeout(1000)
            if v=='m-graph':
                pg.evaluate("document.querySelectorAll('#gstart .layer-h[aria-expanded=\"false\"]').forEach(b=>b.click())"); pg.wait_for_timeout(300)
                pg.evaluate("(()=>{const x=[...document.querySelectorAll('#gstart .layer-h')].find(h=>/SECURITY DOMAINS/i.test(h.innerText)); x&&x.scrollIntoView({block:'start'})})()"); pg.wait_for_timeout(300)
            if v=='m-chains':
                pg.evaluate("(()=>{const c=document.querySelector('#chains .chip'); c&&c.click()})()"); pg.wait_for_timeout(800)
            pg.screenshot(path=OUT+f'v693b_{v}_{th}.png')
    print('errs',pg.errs[:3]); R.close()
