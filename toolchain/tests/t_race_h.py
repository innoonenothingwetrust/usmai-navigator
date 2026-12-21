"""t_race.py (v674): E1-E3 are timed Build races: check sets, COMPLETE, the race view of the trainer and TAs, the Games text."""
import sys,re,json; sys.path.insert(0,'/home/claude/tests')
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:800]); sys.stdout.flush()
SHOT=sys.argv[1] if len(sys.argv)>1 else ''
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(200)
N=lambda L:[{"id":i,"t":t,"label":l,"x":x,"y":y} for i,t,l,x,y in L]
E_=lambda L,b=100:[{"id":b+k,"f":f,"t":t,"n":n} for k,(f,t,n) in enumerate(L)]
VN=[(1,'DS','Bank',300,80),(2,'VPr','Payments',180,220),(3,'VPr','Onboarding',420,220),(4,'VA','Ledger',300,380),(5,'VPe','Operations',560,300)]
VE=[(1,2,'⊂'),(1,3,'⊂'),(4,2,'1.1'),(4,3,'1.1'),(5,2,'1.2'),(5,3,'1.2'),(5,4,'1.3')]
SN=[(11,'SS','SOC',900,80),(12,'SPr','Monitoring',780,220),(13,'SPr','Response',1020,220),(14,'SA','SIEM',900,380),(15,'SPe','Analyst',1140,300)]
SE=[(11,12,'⊂'),(11,13,'⊂'),(14,12,'3.3'),(14,13,'3.3'),(15,12,'3.4'),(15,13,'3.4'),(15,14,'3.5')]
PN=[(21,'TV','Fraud ring',600,80),(22,'SPo','Policy',600,480),(23,'VER','Auditor',780,520),(24,'REP','Reporter',1020,520)]
PE=[(21,4,'2.1'),(22,1,'3.1'),(12,4,'3.6'),(23,12,'4.1'),(24,22,'4.2')]
def model(nodes,edges): return {"nodes":N(nodes),"edges":E_(edges),"seq":400,"title":"","frozen":False,"vb":None}
M1=model(VN,VE); M2=model(SN,SE); M3=model(VN+SN+PN,VE+SE+PE); MP=model(VN[:2],VE[:1])
def game(pg,gid):
    pg.click('#m-games'); pg.wait_for_timeout(900)
    pg.evaluate("(g)=>{const b=[...document.querySelectorAll('button')].find(b=>b.querySelector('.gm-badge,.gm-id,span')&&b.textContent.trim().startsWith(g)&&b.className.includes('gm')); if(b) b.click()}",gid); pg.wait_for_timeout(600)
def canvas(pg): pg.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); pg.wait_for_timeout(900)
def seed(R,pg,m,gid):
    pg.evaluate("(m)=>{localStorage.setItem('usm-build',JSON.stringify(m)); localStorage.removeItem('usm-race-done')}",m); R.reload(pg); game(pg,gid); canvas(pg); R.sync()
bar=lambda pg: pg.evaluate("(()=>{const e=document.getElementById('race-bar'); return e&&!e.hidden?e.innerText.replace(/\\s+/g,' ').trim():''})()")
cnt=lambda pg: pg.evaluate("(()=>{const e=document.querySelector('#race-bar .race-n'); return e?e.innerText.replace(/\\s+/g,' ').trim():''})()")
go=lambda pg: pg.evaluate("(()=>{const b=document.querySelector('[data-bd-act=\"race-complete\"]'); return b?(b.disabled?'disabled':'enabled'):'none'})()")
board=lambda pg: pg.evaluate("[...document.querySelectorAll('#race-board tbody tr')].map(r=>[...r.children].map(c=>c.innerText.replace(/\\s+/g,' ').trim()))")
