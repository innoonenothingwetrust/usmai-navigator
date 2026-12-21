import sys; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    pg.evaluate("document.documentElement.setAttribute('data-theme','dark')"); pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(900)
    def shot(n): 
        pg.wait_for_timeout(900); h=pg.evaluate("(()=>{const h=document.querySelector('h3.req'); if(!h) return null; h.scrollIntoView({block:'center'}); const r=h.getBoundingClientRect(); return [h.innerText,[...h.querySelectorAll('span')].map(s=>getComputedStyle(s).color),r.top]})()"); print(n,h)
        if h: pg.screenshot(path=OUT+f'v694_{n}.png',clip={'x':400,'y':max(0,h[2]-50),'width':1100,'height':120})
    pg.evaluate("document.querySelector('#classes .stage[data-thr=\"EX\"]').click()"); shot('threat')
    pg.evaluate("document.querySelector('#classes .stage[data-thr=\"\"]').click()"); pg.wait_for_timeout(500)
    pg.evaluate("document.querySelector('#targets .chip[data-tgt=\"INF.PD\"]').click()"); shot('target')
    pg.evaluate("document.querySelector('#classes .stage[data-thr=\"EX\"]').click()"); shot('both')
    pg.evaluate("document.querySelector('#classes .stage[data-thr=\"\"]').click()"); pg.wait_for_timeout(400)
    pg.evaluate("document.querySelector('#targets .chip[data-tgt=\"GOV.RK\"]').click()"); shot('security_element')
    print('errs',pg.errs[:3]); R.close()
from PIL import Image
import os
ims=[Image.open(OUT+f'v694_{n}.png') for n in ('threat','target','both','security_element') if os.path.exists(OUT+f'v694_{n}.png')]
o=Image.new('RGB',(1100,sum(i.height for i in ims))); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
os.makedirs('/mnt/user-data/outputs/v694',exist_ok=True); o.save('/mnt/user-data/outputs/v694/v694_titles_on_black.png')
