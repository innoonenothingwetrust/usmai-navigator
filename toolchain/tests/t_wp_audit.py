"""t_wp_audit.py (30 Nov 2026): safety review, part 2: the build race in the work of a day. Read-only on the page."""
import sys,re,json; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_race.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index('with sync_playwright() as p:')])
OKS=[]; NOTES=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:800]); sys.stdout.flush()
def note(n,i): NOTES.append((n,i)); print('NOTE',n,'::',str(i)[:700]); sys.stdout.flush()
def complete(R,pg): pg.evaluate("document.querySelector('[data-bd-act=\"race-complete\"]').click()"); pg.wait_for_timeout(500); R.sync(900); R.sync()
def tboard(tr): tr.evaluate("(()=>{const b=document.querySelector('[data-bd-view=\"board\"]'); if(b&&!document.getElementById('race-board')) b.click()})()"); tr.wait_for_timeout(500)
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    L={}
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    for t in ('T1','T2','T3','T4','T5'):
        L[t]=R.seat('L'+t,uid='u_'+t.lower()); pick(L[t],t); seed(R,L[t],M1,'E1')
    game(tr,'E1'); canvas(tr); tboard(tr)
    def start(g='E1'):
        tboard(tr); tr.select_option('#race-game',g); tr.evaluate("document.querySelector('[data-bd-act=\"race-start\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync(1500); R.sync()
    def end(): tboard(tr); tr.evaluate("document.querySelector('[data-bd-act=\"race-end\"]').click()"); tr.wait_for_timeout(600); R.sync(); R.sync(900)
    # ---- S1: the trainer watches the race board; order T3, T1, T2, T5; T4 never finishes
    start(); ready={t:(go(L[t]),cnt(L[t])) for t in L}
    ok('S1. five lead machines with a complete Digital System: 8 of 8 and COMPLETE enabled on each', all(v[0]=='enabled' for v in ready.values()), ready)
    for t in ('T3','T1','T2','T5'): complete(R,L[t]); L[t].wait_for_timeout(1100)
    R.sync(1200); rows=board(tr); o=[(r[0],r[1],r[4]) for r in rows[:5]]
    ok('S1. trainer on the race board: order Team 3, 1, 2, 5 and points 5, 4, 3, 3; Team 4 still building', [x[1] for x in o[:4]]==['Team 3','Team 1','Team 2','Team 5'] and [x[2] for x in o[:4]]==['5','4','3','3'], rows[:6])
    end(); rows=board(tr); r4=[r for r in rows if r[1]=='Team 4'][0]; r6=[r for r in rows if r[1]=='Team 6'][0]
    note('S1. after End: Team 4 (built, never called COMPLETE) and Team 6 (never joined) get', (r4[2:],r6[2:]))
    sc_docs=[k for k in R.store if k.startswith('scores/')]
    note('S1. score records written to the scoreboard by the race itself', sc_docs or 'none: the race points are shown on the race board only; the TA types them in Training > the game > Score (TA)')
    # ---- S2: the trainer is NOT on the race board while teams finish
    for t in L: L[t].evaluate("(()=>{const b=document.querySelector('[data-bd-act=\"unfreeze\"],[data-bd-act=\"race-undo\"]'); b&&b.click()})()")
    for t in L: seed(R,L[t],M1,'E1')
    start(); tr.evaluate("document.getElementById('m-graph').click()"); tr.wait_for_timeout(500)
    complete(R,L['T2']); L['T2'].wait_for_timeout(3000); complete(R,L['T4']); L['T4'].wait_for_timeout(3000); complete(R,L['T1']); L['T1'].wait_for_timeout(1500); R.sync(1200)
    fin0=dict((R.store.get('wb/_race') or {}).get('fin') or {})
    game(tr,'E1'); canvas(tr); tboard(tr); R.sync(1200); rows=board(tr); fin1=dict((R.store.get('wb/_race') or {}).get('fin') or {})
    note('S2. trainer away from the race board while Team 2, then Team 4 (+3 s), then Team 1 (+3 s) called COMPLETE: finish stamps while away', fin0 or 'none')
    note('S2. when the trainer comes back to the board: rows', [(r[0],r[1],r[3],r[4]) for r in rows[:4]])
    note('S2. stamps written on coming back', fin1)
    same=len(set(v[:19] for v in fin1.values()))==1 if fin1 else None
    ok('S2. the true order (2, 4, 1) is kept when the trainer was away from the board', [r[1] for r in rows[:3]]==['Team 2','Team 4','Team 1'], ([(r[0],r[1],r[3]) for r in rows[:4]],fin1))
    note('S2. all three teams stamped in the same second', same)
    end()
    # ---- S3: a lead laptop whose clock is 10 minutes fast, trainer away from the board (no stamp)
    for t in L: seed(R,L[t],M1,'E1')
    start(); tr.evaluate("document.getElementById('m-graph').click()"); tr.wait_for_timeout(400)
    complete(R,L['T1']); L['T1'].wait_for_timeout(1500)
    L['T3'].evaluate("(()=>{const D=Date, off=-600000; window.Date=class extends D{constructor(...a){ if(a.length) super(...a); else super(D.now()+off);} static now(){return D.now()+off}}})()")
    complete(R,L['T3']); R.sync(900)
    b1=R.store.get('builds/T1') or {}; b3=R.store.get('builds/T3') or {}; rc=R.store.get('wb/_race') or {}
    note('S3. Team 3 laptop clock 10 minutes slow, COMPLETE after Team 1: recorded rdone T1, T3, race start', (b1.get('rdone'),b3.get('rdone'),rc.get('at')))
    y=R.seat('Y',uid='u_ypsilon'); R.store['wb/_names']=dict(R.store.get('wb/_names') or {},_acct={'u_ypsilon':'judge'})
    for s_ in R.seats: s_.evaluate("(j)=>window.__dbrecv('wb/_names',j)",json.dumps(R.store['wb/_names']))
    y.wait_for_timeout(700); game(y,'E1'); canvas(y); y.evaluate("(()=>{const b=document.querySelector('[data-bd-view=\"board\"]'); b&&b.click()})()"); y.wait_for_timeout(900); R.sync(900)
    yr=board(y); yb=y.evaluate("[!!document.querySelector('[data-bd-act=\"race-start\"]'),!!document.querySelector('[data-bd-act=\"race-end\"]'),!!document.getElementById('race-board')]")
    ok('S3b. a judge account sees the race view, with no Start and no End', yb==[False,False,True], yb)
    note('S3. what a judge (not the trainer) sees while the trainer is away: rows', [(r[0],r[1],r[3]) for r in yr[:3]])
    game(tr,'E1'); canvas(tr); tboard(tr); R.sync(1200); end()
    # ---- S4: reload of a lead laptop in the middle of a race
    for t in L: seed(R,L[t],M1,'E1')
    start(); R.reload(L['T2']); game(L['T2'],'E1'); canvas(L['T2']); R.sync(900); x=bar(L['T2']); g=go(L['T2'])
    ok('S4. a lead laptop reloaded in the middle of a race: the clock, 8 of 8 and COMPLETE are back', ('Launch' in x or 'Build' in x) and g=='enabled', (x[:200],g))
    complete(R,L['T2']); R.sync(900); rows=board(tr); ok('S4. …and its COMPLETE counts', rows[0][1]=='Team 2' and rows[0][0]=='1', rows[:2]); end()
    # ---- S5: the lead laptop dies during a race; Release, another machine takes the lead
    for t in L: seed(R,L[t],M1,'E1')
    m=R.seat('M1',uid='u_t1'); pick(m,'T1'); game(m,'E1'); canvas(m); R.sync(900)
    start(); before=json.dumps((R.store.get('builds/T1') or {}).get('nodes'),sort_keys=True)
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T1\"]').click()"); tr.wait_for_timeout(500); R.sync()
    tr.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); R.sync(900)
    took=m.evaluate("(()=>{const x=document.querySelector('[data-bd-act=\"takelead\"]'); if(!x) return false; x.click(); return true})()"); m.wait_for_timeout(1200); R.sync(); R.sync(1200)
    hm=m.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')"); after=json.dumps((R.store.get('builds/T1') or {}).get('nodes'),sort_keys=True)
    note('S5. lead of Team 1 released by the trainer in a race; a member presses Take the lead: button found, its Team button, project unchanged in the store', (took,hm,before==after and len(before)>50))
    gm_=go(m); cm=cnt(m); note('S5. the new lead machine during the race: count and COMPLETE', (cm,gm_,bar(m)[:160]))
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error on any machine', not errs, errs[:3])
    R.close()
print(f'{sum(OKS)}/{len(OKS)}'); json.dump(NOTES,open('/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/wp_notes.json','w'),ensure_ascii=False,indent=1)
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
