"""c_1126.py (26 Nov 2026, v676): the two pictures of the Build races: 114_race_bar (a team canvas during E1) and 115_race_view (the race view on the Judge board).
Several machines are needed (a trainer and four team leads), so this script uses the multi-seat harness of the tests (tests/seats.py) with the callouts of base.py."""
import sys,os,json; sys.path.insert(0,'/home/claude/tests'); HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
os.environ.setdefault('NAV_HTML','/home/claude/site/index.html')
import seats; from seats import *
from base import shot, box
WANT=sys.argv[1:]; want=lambda n: not WANT or n in WANT
N=lambda L:[{"id":i,"t":t,"label":l,"x":x,"y":y} for i,t,l,x,y in L]
E_=lambda L:[{"id":100+k,"f":f,"t":t,"n":n} for k,(f,t,n) in enumerate(L)]
VN=[(1,'DS','Retail bank',430,70),(2,'VPr','Payments',250,210),(3,'VPr','Lending',610,210),(4,'VA','Payments engine',250,370),(6,'VA','Loan system',610,370),(5,'VPe','Payments officer',90,290),(7,'VPe','Credit officer',770,290),
    (8,'VC','Payments software',120,520),(9,'VD','Payment instructions',250,520),(10,'VH','Payment servers',380,520),(11,'VC','Loan software',480,520),(12,'VD','Loan files',610,520),(13,'VH','Loan servers',740,520),(14,'VPe','Payments engineers',250,660),(15,'VPe','Loan system administrators',610,660)]  # v681: every asset has its three components; one person operates, another controls
VE=[(1,2,'⊂'),(1,3,'⊂'),(4,2,'1.1'),(6,3,'1.1'),(5,2,'1.2'),(7,3,'1.2'),(8,4,'1.1'),(9,4,'1.1'),(10,4,'1.1'),(11,6,'1.1'),(12,6,'1.1'),(13,6,'1.1'),(14,8,'1.3'),(14,9,'1.3'),(14,10,'1.3'),(15,11,'1.3'),(15,12,'1.3'),(15,13,'1.3')]
def model(nodes,edges): return {"nodes":N(nodes),"edges":E_(edges),"seq":400,"title":"","frozen":False,"vb":None}
FULL=model(VN,VE); PART5=model(VN[:13],VE[:5]+VE[6:12]); PART3=model(VN[:4],VE[:3])  # PART5: a team part of the way (one process not operated, no controllers yet)
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(200)
def game(pg,gid): pg.click('#m-games'); pg.wait_for_timeout(900); pg.evaluate("(g)=>document.querySelector('[data-gm-pick=\"'+g+'\"]').click()",gid); pg.wait_for_timeout(600)
def canvas(pg): pg.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); pg.wait_for_timeout(900)
with sync_playwright() as p:
    R=Room(p)
    def seat(name,**k):
        cx=R.b.new_context(viewport={'width':1440,'height':860},device_scale_factor=1.5); cx.add_init_script(path=os.path.join(HERE,'ann.js')); return R.seat(name,cx=cx,**k)
    tr=seat('trainer',owner=True,uid='u_owner'); T={}
    for i,(t,m) in enumerate((('T1',FULL),('T2',FULL),('T3',PART5),('T4',PART3))):
        pg=seat('L'+t,uid='u_'+t.lower()); pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
        pg.evaluate("(m)=>{localStorage.setItem('usm-build',JSON.stringify(m)); localStorage.removeItem('usm-race-done')}",m); R.reload(pg); game(pg,'E1'); canvas(pg); R.sync(); T[t]=pg
    game(tr,'E1'); canvas(tr); tr.evaluate("document.querySelector('[data-bd-view=\"board\"]').click()"); tr.wait_for_timeout(700)
    tr.select_option('#race-game','E1'); tr.evaluate("document.querySelector('[data-bd-act=\"race-start\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync(1800); R.sync()
    for pg in T.values(): pg.wait_for_timeout(300)
    if want('114_race_bar'):
        pg=T['T3']; pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
        b=box(pg,'#race-bar'); print('bar',b)
        shot(pg,'v2/114_race_bar.png',[
          dict(loc='#race-bar .race-clk', n=1, t='The race and the shared clock', pos=[470, b[1]-58], w=300),
          dict(loc='#race-bar .race-n', n=2, t='Checks met', pos=[790, b[1]-58], w=170),
          dict(loc='#race-bar .race-go', n=3, t='COMPLETE: greyed until every check is green', pos=[1000, b[1]-74], w=330, wrap=True),
          dict(loc='#race-bar .race-ck', n=4, t='The checks of the race: green tick, or red ✗', pos=[900, b[1]+b[3]+120], w=380, wrap=True),
        ], clip=[0,0,1440,860])
    # two teams finish, one after the other
    for t,wait in (('T1',2600),('T2',3400)):
        T[t].wait_for_timeout(wait); T[t].evaluate("document.querySelector('[data-bd-act=\"race-complete\"]').click()"); T[t].wait_for_timeout(700); R.sync(1800); R.sync(); R.sync()
    R.sync(1800); R.sync()
    if want('115_race_view'):
        tr.evaluate("window.scrollTo(0,0)"); tr.wait_for_timeout(400); b=box(tr,'#race-board'); print('board',b, tr.evaluate("[...document.querySelectorAll('#race-board tbody tr')].map(r=>r.innerText.replace(/\\s+/g,' '))"))
        rows="#race-board tbody tr"
        shot(tr,'v2/115_race_view.png',[
          dict(loc='#race-board .race-h .race-t', n=1, t='The race, the clock, teams complete', pos=[470, b[1]-58], w=340),
          dict(loc='#race-board .race-ctl', n=2, t='Trainer: the race, Start or End', pos=[1040, b[1]-58], w=300),
          dict(loc=rows+' >> nth=0 >> td >> nth=0', n=3, t='Finishing order', pos=[150, b[1]+b[3]+30], w=180),
          dict(loc=rows+' >> nth=2 >> td >> nth=2', n=4, t='Checks of each team', pos=[620, b[1]+b[3]+30], w=220),
          dict(loc=rows+' >> nth=0 >> td >> nth=3', n=5, t='Time of COMPLETE', pos=[900, b[1]+b[3]+30], w=200),
          dict(loc=rows+' >> nth=0 >> td >> nth=4', n=6, t='Game score, entered by the TA', pos=[1130, b[1]+b[3]+30], w=280),
        ], clip=[0,0,1440,860])
    print([e for s_ in R.seats for e in s_.errs][:3]); R.close()
