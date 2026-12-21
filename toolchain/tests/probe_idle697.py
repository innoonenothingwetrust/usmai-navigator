"""probe_idle697.py (3 Dec 2026): which machine writes or redraws while NOBODY touches anything? Every role, the main views.
Store stricter than seats.py: a collection listener hears only writes to its own collection, as on the platform.
usage: NAV_HTML=/path/site.html python3 probe_idle697.py"""
import sys,time,json; sys.path.insert(0,'/home/claude/tests')
from collections import Counter
import seats
F=seats.JS
F2=F.replace("const fire=(p)=>{L.forEach(f=>{try{f()}catch(e){}});","const fire=(p)=>{L.forEach(([c,f])=>{if(p.startsWith(c+'/'))try{f()}catch(e){}});").replace("L.push(g);","L.push([c,g]);")
assert F2!=F and "L.push([c,g])" in F2 and "p.startsWith(c+'/')" in F2
seats.JS=F2
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
WATCH="""()=>{window.__rc={detail:0,pal:0}; if(window.__w) return; window.__w=1; const d=document.getElementById('detail'); new MutationObserver(()=>{window.__rc.detail++}).observe(d,{childList:true}); const pl=document.getElementById('bdleft'); if(pl) new MutationObserver(()=>{window.__rc.pal++}).observe(pl,{childList:true,subtree:true});}"""
def idle(R,secs,label):
    for s in R.seats: s.evaluate(WATCH); s.evaluate("window.__rc={detail:0,pal:0}")
    w0=len(R.writes); t0=time.time()
    while time.time()-t0<secs: R.sync(150,rounds=1)
    c=Counter(R.writes[w0:]); rd={s.name:s.evaluate("window.__rc") for s in R.seats}
    rd={k:(v['detail'],v['pal']) for k,v in rd.items() if v['detail'] or v['pal']}
    print(f'{label}: writes {dict(c) if c else "none"} | redraws (view, icon panel) {rd if rd else "none"}'); sys.stdout.flush()
    return c,rd
with sync_playwright() as p:
    R,tr,a,m=room(p); dm,da=dev(m),dev(a)
    m2=R.seat('M2',uid='u_t1'); R.pick(m2,'T1'); R.reload(m2); work(m2); m2.wait_for_timeout(1200); R.sync(1200)
    b=R.seat('B',uid='u_t2'); R.pick(b,'T2'); R.reload(b); work(b); b.wait_for_timeout(1200); R.sync(1200)
    o=R.seat('O',uid='u_t3'); R.pick(o,'T3'); R.reload(o); work(o); o.wait_for_timeout(1200); R.sync(1200)
    tpop(tr)
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T3\"]').click()"); tr.wait_for_timeout(500); R.sync()
    unpop(tr); R.sync(1200)
    print('roles:',[(s.name,hud(s)) for s in R.seats[1:]]); sys.stdout.flush()
    idle(R,12,'1 work-period canvas, everyone')
    for s in (a,m,m2,b,o): s.evaluate("document.getElementById('m-work').click()"); s.wait_for_timeout(500)
    R.sync(900); idle(R,10,'2 Workbench home, everyone')
    for s in (a,m,m2,b,o): game(s,'E1'); canvas(s)
    R.sync(1200); idle(R,12,'3 game canvas E1, no race')
    game(tr,'E1'); canvas(tr); tr.evaluate("document.querySelector('[data-bd-view=\"board\"]').click()"); tr.wait_for_timeout(700)
    tr.select_option('#race-game','E1'); tr.evaluate("document.querySelector('[data-bd-act=\"race-start\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync(1800); R.sync()
    idle(R,14,'4 game canvas E1, race running, trainer on the Judge board')
    for s in (m,m2): work(s)
    for s in (m,): s.evaluate("document.querySelector('[data-bd-team]')?.click()"); s.wait_for_timeout(700)
    work(a); work(b); R.sync(1200)
    idle(R,12,'5 work period: member M on "Our project · read-only", M2 in its sandbox, leads on their canvas')
    # the lead opens Proposals while members idle
    a.evaluate("document.querySelector('[data-bd-view=\"props\"]')?.click()"); a.wait_for_timeout(700); m.evaluate("document.querySelector('[data-bd-view=\"canvas\"]')?.click()"); m.wait_for_timeout(700); R.sync(900)
    idle(R,12,'6 work period: lead A on Proposals, members in their sandbox')
    print('errors:',[(s.name,s.errs) for s in R.seats if s.errs])
    R.close()
