import sys,json,re,os; sys.path.insert(0,'/home/claude/tests')
from seats import *
S='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/search701'
with sync_playwright() as p:
    R=Room(p); pg=R.seat('trainer',owner=True,uid='u_owner',w=1440,h=900)
    pg.evaluate("document.getElementById('m-threats').click()"); pg.wait_for_timeout(800)
    pg.click('#q'); pg.fill('#q',''); pg.keyboard.type('encryption',delay=15); pg.wait_for_timeout(400); pg.keyboard.press('Enter'); pg.wait_for_timeout(1000)
    pos=lambda: pg.evaluate("(()=>{const h=document.getElementById('rg-h'), d=document.getElementById('detail'); const ph=document.querySelector('#detail .phead'); return {rg:h?Math.round(h.getBoundingClientRect().top):null, detailTop:Math.round(d.getBoundingClientRect().top), scroll:[d.scrollTop, document.scrollingElement.scrollTop, (document.querySelector('main')||{}).scrollTop], phead: ph?[Math.round(ph.getBoundingClientRect().bottom), ph.className]:null}})()")
    print('before',pos())
    pg.click('#detail [data-tqlist]')
    for t in (300,600,900,1500,2500):
        pg.wait_for_timeout(300 if t==300 else t-(300 if t==600 else 600 if t==900 else 900 if t==1500 else 1500)); print(t,pos())
    pg.screenshot(path=S+'/s702_tr_list2.png')
    R.close()
