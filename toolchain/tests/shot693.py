"""shot693.py: Graph lists and Threat Registry panel, black and white (v693)."""
import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    for th in ('dark','light'):
        pg.evaluate("(t)=>document.documentElement.setAttribute('data-theme',t)",th)
        pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(900)
        k=pg.evaluate("(()=>{const b=[...document.querySelectorAll('[data-gk]')].find(x=>/^RN:3\\.6/.test(x.dataset.gk))||document.querySelector('[data-gk^=\"C:\"]'); if(b){b.click(); return b.dataset.gk} return ''})()"); pg.wait_for_timeout(1200)
        pg.evaluate("(()=>{const g=document.querySelector('.gg'); g&&g.scrollIntoView({block:'start'})})()"); pg.wait_for_timeout(400)
        pg.screenshot(path=OUT+f'v693_graph_{th}.png'); print(th,k,pg.evaluate("[...document.querySelectorAll('.ggh')].map(h=>h.innerText.replace(/\\s+/g,' ')+':'+h.parentElement.querySelectorAll('.gi .gl .gly').length+'/'+h.parentElement.querySelectorAll('.gi').length)"))
        pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(900)
        pg.evaluate("document.querySelectorAll('#classes .fam-h[aria-expanded=\"false\"]').forEach(b=>b.click())"); pg.wait_for_timeout(400)
        pg.evaluate("document.getElementById('t-thr').scrollIntoView({block:'start'})"); pg.wait_for_timeout(300)
        pg.screenshot(path=OUT+f'v693_threat_{th}.png')
    print('errs',pg.errs[:3]); R.close()
