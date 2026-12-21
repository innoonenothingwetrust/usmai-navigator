import sys, random; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OUT='/mnt/user-data/outputs/d4/'
random.seed(4)
def sheet(fr,to,lo,hi,t):
    s=[random.randint(lo,hi) for _ in range(15)]; i='D4-P__%s__%s'%(fr,to)
    return ('reviews/'+i,{'id':i,'game':'D4-P','from':fr,'to':to,'by':'lead','scores':s,'total':sum(s),'max':75,'finding':'SECRET-FINDING the asset has no security asset.','why':[],'t':t,'ok':None})
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner',w=1600,h=1000)
    order=['T3','T7','T1','T5','T8','T2','T6','T4']; docs={}
    for k,(to,lo,hi) in enumerate((('T3',2,5),('T7',3,5),('T1',1,4))):
        for fr in TEAMS:
            if fr!=to: a,b=sheet(fr,to,lo,hi,'2026-12-16T0%d:1%d:00Z'%(k+1,TEAMS.index(fr))); docs[a]=b
    for fr in ('T1','T2','T6','T8'): a,b=sheet(fr,'T5',2,5,'2026-12-16T04:2%d:00Z'%TEAMS.index(fr)); docs[a]=b
    import time
    docs['wb/_round']={'id':'_round','game':'D4-P','perf':['T5'],'order':order,'done':['T3','T7','T1'],'locked':False,'clock':{'run':True,'base':int(time.time()*1000)-(9*60+20)*1000},'t':'2026-12-16T04:00:00Z'}
    put(R,tr,docs); tr.evaluate("document.documentElement.setAttribute('data-theme','dark')")
    board(tr); tr.wait_for_timeout(1500)
    tr.evaluate("document.getElementById('d4-board').scrollIntoView({block:'start'}); window.scrollBy(0,-90)"); tr.wait_for_timeout(300)
    tr.screenshot(path=OUT+'v695_day4_board_on_scoreboard.png')
    print(tr.evaluate("document.getElementById('d4-board').innerText"))
    tr.evaluate("document.querySelector('[data-fs=\"#d4-board\"]').click()"); tr.wait_for_timeout(900)
    print('fs', tr.evaluate("document.getElementById('d4-board').className")); tr.screenshot(path=OUT+'v695_day4_board_full_screen.png')
    tr.keyboard.press('Escape'); tr.wait_for_timeout(400)
    tr.evaluate("document.documentElement.setAttribute('data-theme','light')"); tr.evaluate("document.querySelector('[data-fs=\"#d4-board\"]').click()"); tr.wait_for_timeout(900); tr.screenshot(path=OUT+'v695_day4_board_full_screen_white.png')
    print('errs',tr.errs[:3]); R.close()
