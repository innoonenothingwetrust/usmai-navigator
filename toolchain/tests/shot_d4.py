"""shot_d4.py: the trainer's Day 4 'Scores' view and the Scoreboard with made-up sheets (read-only; simulated store)."""
import sys, random; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OUT='/mnt/user-data/outputs/d4/'; import os; os.makedirs(OUT,exist_ok=True)
random.seed(4)
def sheet(fr,to,lo,hi,t):
    s=[random.randint(lo,hi) for _ in range(15)]; i='D4-P__%s__%s'%(fr,to)
    return ('reviews/'+i,{'id':i,'game':'D4-P','from':fr,'to':to,'by':'lead','scores':s,'total':sum(s),'max':75,'finding':'The asset that enables the payment process has no security asset supporting it.','why':[],'t':t,'ok':None})
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner',w=1600,h=1000)
    order=['T3','T7','T1','T5','T8','T2','T6','T4']; done=['T3','T7','T1']; docs={}
    for k,(to,lo,hi) in enumerate((('T3',2,5),('T7',3,5),('T1',1,4))):
        for fr in TEAMS:
            if fr!=to: a,b=sheet(fr,to,lo,hi,'2026-12-16T0%d:1%d:00Z'%(k+1,TEAMS.index(fr))); docs[a]=b
    for fr in ('T1','T2','T6','T8'): a,b=sheet(fr,'T5',2,5,'2026-12-16T04:2%d:00Z'%TEAMS.index(fr)); docs[a]=b
    def raw(fr,sc,why,fi,ok=None):
        i='D4-P__%s__T5'%fr; docs['reviews/'+i]={'id':i,'game':'D4-P','from':fr,'to':'T5','by':'lead','scores':sc,'total':sum(sc),'max':75,'finding':fi,'why':why,'t':'2026-12-16T04:30:00Z','ok':ok}
    raw('T1',[4,3,4,3,2,3,5,4,4,3,3,2,4,4,3],['The payment process is right; the asset is too broad.','','Every security act is linked to a threat.','',''],'The asset that enables the payment process has no security asset supporting it.')
    raw('T3',[5]*15,[],'' )
    raw('T4',[0]*15,[],'', False)
    docs['wb/_round']={'id':'_round','game':'D4-P','perf':['T5'],'order':order,'done':done,'locked':False,'t':'2026-12-16T04:00:00Z'}
    put(R,tr,docs); tr.evaluate("document.documentElement.setAttribute('data-theme','dark')")
    tr.evaluate("document.getElementById('m-games').click()"); tr.wait_for_timeout(700)
    tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(900)
    tr.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Team canvas'); b&&b.click()})()"); tr.wait_for_timeout(1200)
    print('views',tr.evaluate("[...document.querySelectorAll('[data-bd-view]')].map(b=>b.dataset.bdView+':'+b.innerText.trim())"))
    tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]')?.click()"); tr.wait_for_timeout(1200)
    tr.evaluate("document.querySelector('[data-bd-rv=\"open\"][data-team=\"T5\"]').click()"); tr.wait_for_timeout(600)
    tr.screenshot(path=OUT+'v695_Scores_view_team_open.png',clip={'x':0,'y':0,'width':1600,'height':900})
    print(tr.evaluate("(document.querySelector('.rv-round')||{}).innerText")); print(tr.evaluate("(document.querySelector('.rv-tab')||{}).innerText"))
    b=board(tr); tr.wait_for_timeout(500); tr.screenshot(path=OUT+'tmp_sb.png',full_page=True); print(b['aw']); print(b['team']['h']); [print(r) for r in b['team']['r']]
    print('errs',tr.errs[:3]); R.close()
