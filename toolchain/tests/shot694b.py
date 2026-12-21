import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    pg.evaluate("document.documentElement.setAttribute('data-theme','dark')"); pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(900)
    pg.evaluate("document.querySelectorAll('#gstart .layer-h[aria-expanded=\"false\"]').forEach(b=>b.click())"); pg.wait_for_timeout(300)
    ks=pg.evaluate("[...document.querySelectorAll('#gstart [data-gk]')].filter(b=>getComputedStyle(b.querySelector('.gly *')||b).stroke.includes('255, 153')||/orange/.test(b.innerHTML)).map(b=>b.dataset.gk+' | '+b.innerText.replace(/\\s+/g,' ')).slice(0,12)"); print(ks)
    k=sys.argv[1] if len(sys.argv)>1 else (ks[0].split(' | ')[0] if ks else '')
    pg.evaluate("(k)=>document.querySelector('#gstart [data-gk=\"'+k+'\"]').click()",k); pg.wait_for_timeout(1000)
    for q in (sys.argv[2:] or ['Malware']):
        pg.fill('#gto',q); pg.wait_for_timeout(700)
        s=pg.evaluate("[...document.querySelectorAll('#gsug [role=option], #gsug button, #gsug li')].map(x=>x.innerText.replace(/\\s+/g,' ')).slice(0,6)"); print(q,s)
        pg.keyboard.press('ArrowDown'); pg.keyboard.press('Enter'); pg.wait_for_timeout(2500)
        h=pg.evaluate("(()=>{const h=document.querySelector('h3.req'); if(!h) return null; h.scrollIntoView({block:'center'}); const r=h.getBoundingClientRect(); return [h.innerText,[...h.querySelectorAll('span')].map(s=>s.className+' '+getComputedStyle(s).color),r.top]})()"); print(h)
        if h: pg.screenshot(path=OUT+'v694_orange.png',clip={'x':400,'y':max(0,h[2]-50),'width':1100,'height':120})
    R.close()
