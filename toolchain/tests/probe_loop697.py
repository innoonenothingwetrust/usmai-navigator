"""probe_loop697.py (3 Dec 2026): does an idle member machine write its sandbox again and again?
The store here is stricter than seats.py: a collection listener hears only writes to its own collection, as on the platform."""
import sys,time; sys.path.insert(0,'/home/claude/tests')
from collections import Counter
import seats
F=seats.JS
F2=F.replace("const fire=(p)=>{L.forEach(f=>{try{f()}catch(e){}});","const fire=(p)=>{L.forEach(([c,f])=>{if(p.startsWith(c+'/'))try{f()}catch(e){}});").replace("L.push(g);","L.push([c,g]);")
assert F2!=F and "L.push([c,g])" in F2 and "p.startsWith(c+'/')" in F2
seats.JS=F2
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
WATCH="""()=>{window.__rc={detail:0,pal:0}; const d=document.getElementById('detail'); new MutationObserver(()=>{window.__rc.detail++}).observe(d,{childList:true}); const pl=document.getElementById('bdleft'); if(pl) new MutationObserver(()=>{window.__rc.pal++}).observe(pl,{childList:true,subtree:true});}"""
def idle(R,secs):
    w0=len(R.writes); t0=time.time()
    while time.time()-t0<secs: R.sync(150,rounds=1)
    return Counter(R.writes[w0:])
with sync_playwright() as p:
    R,tr,a,m=room(p); dm,da=dev(m),dev(a)
    print('roles:',hud(a),'|',hud(m)); sys.stdout.flush()
    for s in (a,m): s.evaluate(WATCH)
    c=idle(R,20); print('IDLE 20 s, lead + 1 member, nobody touches anything. Writes:',dict(c)); print('redraws lead:',a.evaluate("window.__rc"),' member:',m.evaluate("window.__rc")); sys.stdout.flush()
    print('member status line:',m.evaluate("(document.getElementById('bd-sync')||{}).textContent"))
    # a second member machine of the same team
    m2=R.seat('M2',uid='u_t1'); R.pick(m2,'T1'); R.reload(m2); work(m2); m2.wait_for_timeout(1500); R.sync(1200); m2.evaluate(WATCH)
    print('roles:',hud(m2)); 
    for s in (a,m): s.evaluate("window.__rc={detail:0,pal:0}")
    c=idle(R,20); print('IDLE 20 s, lead + 2 members. Writes:',dict(c)); print('redraws lead:',a.evaluate("window.__rc"),' member:',m.evaluate("window.__rc"),' member 2:',m2.evaluate("window.__rc")); sys.stdout.flush()
    print('errors:',[s.errs for s in R.seats])
    R.close()
