"""shot696.py: pictures of the owner's 'Start again' block on the Scoreboard (v696; simulated store, made-up scores)."""
import sys, random; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OUT='/mnt/user-data/outputs/v696/'; import os; os.makedirs(OUT,exist_ok=True)
random.seed(4)
def sheet(fr,to,lo,hi,t):
    s=[random.randint(lo,hi) for _ in range(15)]; i='D4-P__%s__lead__%s'%(fr,to)
    return ('reviews/'+i,{'id':i,'game':'D4-P','from':fr,'to':to,'by':'lead','scores':s,'total':sum(s),'max':75,'finding':'','why':[],'t':t,'ok':None})
with sync_playwright() as p:
    R=Room(p); cx=R.b.new_context(viewport={'width':1500,'height':950},device_scale_factor=2); tr=R.seat('trainer',owner=True,uid='u_owner',cx=cx)
    docs={}
    for k,(to,lo,hi) in enumerate((('T3',2,5),('T7',3,5))):
        for fr in TEAMS:
            if fr!=to: a,b=sheet(fr,to,lo,hi,'2026-12-03T0%d:1%d:00Z'%(k+1,TEAMS.index(fr))); docs[a]=b
    docs['wb/_round']={'id':'_round','game':'D4-P','perf':[],'order':['T3','T7','T1','T5','T8','T2','T6','T4'],'done':['T3','T7'],'locked':False}
    n=0
    for g,ts in (('E1',('T1','T2','T3','T4','T5','T6','T7','T8')),('E2',('T1','T2','T3','T4','T5','T6')),('E3',('T2','T5'))):
        for t in ts: a,b=sc(g,t,random.randint(1,5)); docs[a]=b
    for i,(t,nm,pts,act) in enumerate((('T1','Ken T',3,'Led the build'),('T2','Aiko S',2,'Asked a sharp question'),('T6','Ooi Y',3,'Found a mistake'),('T1','Ken T',2,'Explained the model'))):
        a,b=mv(i+1,t,nm,pts,act); docs[a]=b
    put(R,tr,docs); tr.evaluate("document.documentElement.setAttribute('data-theme','dark')"); board(tr); tr.wait_for_timeout(700)
    def clip(name,pad_top=260,h=None):
        tr.evaluate("document.getElementById('rs-box').scrollIntoView({block:'end'})"); tr.wait_for_timeout(350)
        r=tr.evaluate("(()=>{const b=document.getElementById('rs-box').getBoundingClientRect(); const m=document.querySelector('main').getBoundingClientRect(); return [m.x,b.y,m.width,b.height]})()")
        y=max(0,r[1]-pad_top); tr.screenshot(path=OUT+name,clip={'x':r[0],'y':y,'width':r[2],'height':min(950-y,(r[3]+pad_top+16) if h is None else h)})
    def click(k,a,ms=700): tr.evaluate("([k,a])=>{const b=document.querySelector('[data-rs=\"'+k+'\"][data-rs-act=\"'+a+'\"]'); b&&b.click()}",[k,a]); tr.wait_for_timeout(ms); R.sync()
    clip('v696_1_closed.png',pad_top=330)
    click('x','open'); clip('v696_2_open.png',pad_top=200)
    click('d4','remove',300); clip('v696_3_click_again.png',pad_top=60)
    click('d4','remove',1000); clip('v696_4_day4_removed.png',pad_top=60)
    tr.evaluate("document.querySelector('main').scrollTop=0; document.getElementById('detail').scrollTop=0"); tr.wait_for_timeout(400); tr.screenshot(path=OUT+'v696_5_scoreboard_after_day4_removed.png')
    tr.evaluate("document.documentElement.setAttribute('data-theme','light')"); tr.wait_for_timeout(300); clip('v696_6_white.png',pad_top=60)
    click('d4','back',1000); tr.evaluate("document.documentElement.setAttribute('data-theme','dark')"); clip('v696_7_put_back.png',pad_top=60)
    print('errs',tr.errs[:3]); R.close()
