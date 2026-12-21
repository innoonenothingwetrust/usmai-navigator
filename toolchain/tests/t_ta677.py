"""t_ta677.py (v677): the trainer's list ends a TA view however it began (Jacques, 27 Nov 2026)."""
import sys,json; sys.path.insert(0,'/home/claude/tests')
import seats
seats.JS=seats.JS.replace("get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),","get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),delete:()=>{delete S[p];fire(p);try{window.__dbset(p,'null')}catch(e){};return Promise.resolve()},").replace("window.__dbrecv=(p,j)=>{S[p]=JSON.parse(j);fire(p)};","window.__dbrecv=(p,j)=>{const v=JSON.parse(j); if(v===null) delete S[p]; else S[p]=v; fire(p)};")
assert 'delete:()' in seats.JS and 'v===null' in seats.JS
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:500]); sys.stdout.flush()
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def opn(pg): pop(pg); pg.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); pg.wait_for_timeout(300)
def hud(pg): return pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    opn(tr); tr.fill('[data-tm-pin]','9911'); tr.dispatch_event('[data-tm-pin]','change'); tr.wait_for_timeout(400); R.sync()
    def setcol(dev,v):
        opn(tr); r=tr.evaluate("(a)=>{const r=document.querySelector('#tmpop [data-tm-mcol=\"'+a[0]+'\"]'); if(!r) return false; r.value=a[1]; r.dispatchEvent(new Event('change',{bubbles:true})); return true}",[dev,v]); tr.wait_for_timeout(500); R.sync(); R.sync(1000); return r
    def join(n,uid,who):
        pg=R.seat(n,uid=uid); pop(pg); pg.select_option('#wb-team','T1'); pg.wait_for_timeout(800); R.sync(); pop(pg); pg.fill('#tm-me',who); pg.dispatch_event('#tm-me','change'); pg.wait_for_timeout(500); R.sync(); R.sync(); return pg, pg.evaluate("localStorage.getItem('usm-dev')")
    def selfta(pg):
        opn(pg); pg.fill('#tm-jcode','9911'); pg.select_option('#tm-tateam','T1'); pg.evaluate("document.querySelector('[data-tm-ta=on]').click()"); pg.wait_for_timeout(800); R.sync(); R.sync(1000)
    a,da=join('A','u_a','Ann'); b,db=join('B','u_b','Bob'); c,dc=join('C','u_c','Cy'); d,dd=join('D','u_d','Dee'); R.sync(1500)
    setcol(da,'ta'); h1=hud(a); setcol(da,''); h2=hud(a)
    ok('the trainer sets a machine to TA, then to Not chosen: the laptop is read-only, then a team machine again', h1.startswith('TA · Team 1 · read-only') and h2.startswith('Team 1') and 'read-only' not in h2, (h1,h2))
    selfta(b); h0=hud(b); setcol(db,'ta'); setcol(db,'gold'); h3=hud(b)
    ok('a laptop that switched TA view on itself (trainer code), then set to TA and to Gold by the trainer: it leaves TA view', h0.startswith('TA ·') and h3.startswith('Team 1') and 'read-only' not in h3, (h0,h3))
    b.reload(); b.wait_for_timeout(2500); R.sync(); R.sync(1000); h4=hud(b); ok('…and stays out after a reload', 'read-only' not in h4 and h4.startswith('Team 1'), h4)
    setcol(dc,'ta'); hc=hud(c); opn(tr); f=tr.evaluate("(d)=>{const b=document.querySelector('#tmpop [data-tm-fg$=\"__'+d+'\"]'); if(!b) return false; b.click(); return true}",dc); tr.wait_for_timeout(600); R.sync(); R.sync(1000); h5=hud(c); nm=R.store.get('wb/_names') or {}
    ok('Forget on a TA machine also ends its TA view (the TA setting is removed with the record)', f and hc.startswith('TA ·') and 'read-only' not in h5 and dc not in (nm.get('_col') or {}), (f,hc,h5,nm.get('_col')))
    selfta(d); h6=hud(d); setcol(da,'red'); h7=hud(d); d.reload(); d.wait_for_timeout(2500); R.sync(); R.sync(1000); h8=hud(d)
    ok('a TA view the trainer did not touch stays on (also after a reload)', h6.startswith('TA ·') and h7.startswith('TA ·') and h8.startswith('TA ·'), (h6,h7,h8))
    selfta(b); h9=hud(b); R.sync(1000); b.reload(); b.wait_for_timeout(2500); R.sync(); R.sync(1000); h10=hud(b)
    ok('after the trainer ended it, the TA can switch TA view on again with the code, and it holds', h9.startswith('TA ·') and h10.startswith('TA ·'), (h9,h10))
    # Release: the second click still counts after the window refreshed in between (v677c)
    e_,de=join('E','u_e','Eve'); R.store['lead/T1']={'team':'T1','dev':de,'who':'Eve','since':'2026-11-27T08:00:00Z'}
    for s_ in R.seats: s_.evaluate("(a)=>window.__dbrecv(a[0],a[1])",['lead/T1',json.dumps(R.store['lead/T1'])])
    tr.wait_for_timeout(500); opn(tr)
    t1=tr.evaluate("(()=>{const b=document.querySelector('#tmpop [data-tm-release=\"T1\"]'); if(!b) return 'none'; b.click(); return b.textContent})()")
    setcol(da,'blue'); opn(tr)   # anything that redraws the window
    t2=tr.evaluate("(()=>{const b=document.querySelector('#tmpop [data-tm-release=\"T1\"]'); const t=b?b.textContent:'none'; b&&b.click(); return t})()"); tr.wait_for_timeout(600); R.sync(); L=R.store.get('lead/T1') or {}
    ok('Release: first click asks to click again; the window redraws; the second click still releases the lead', t1=='Click again to release' and t2=='Click again to release' and L.get('dev')=='' , (t1,t2,L))
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error on any machine', not errs, errs[:3]); R.close()
print(f"\n{sum(OKS)}/{len(OKS)}"); sys.exit(0 if all(OKS) else 1)
