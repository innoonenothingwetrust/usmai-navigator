"""t_race690.py (v690): the finishing order of a race no longer depends on what the trainer has on screen;
   a change of lead in a race keeps the team's model and its finish; the Lead line of the Team window shows the account."""
import sys,re,json; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_race.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index('with sync_playwright() as p:')])
def complete(R,pg): pg.evaluate("document.querySelector('[data-bd-act=\"race-complete\"]').click()"); pg.wait_for_timeout(500); R.sync(900); R.sync()
def tboard(tr): tr.evaluate("(()=>{const b=document.querySelector('[data-bd-view=\"board\"]'); if(b&&!document.getElementById('race-board')) b.click()})()"); tr.wait_for_timeout(500)
hud=lambda pg: pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")
ls=lambda pg,k: json.loads(pg.evaluate("(k)=>localStorage.getItem(k)",k) or 'null')
nn=lambda d: len((d or {}).get('nodes') or [])
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); L={}; S=R.store
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    for t in ('T1','T2','T4'):
        L[t]=R.seat('L'+t,uid='u_'+t.lower()); pick(L[t],t); seed(R,L[t],M1,'E1')
    game(tr,'E1'); canvas(tr); tboard(tr)
    def start(): game(tr,'E1'); canvas(tr); tboard(tr); tr.select_option('#race-game','E1'); tr.evaluate("document.querySelector('[data-bd-act=\"race-start\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync(1500); R.sync()
    def end(): game(tr,'E1'); canvas(tr); tboard(tr); tr.evaluate("document.querySelector('[data-bd-act=\"race-end\"]').click()"); tr.wait_for_timeout(600); R.sync(); R.sync(900)
    rows=lambda: [(r[0],r[1],r[3],r[4]) for r in board(tr)[:3]]
    # ---- A. the trainer is on another view for the whole race
    start(); tr.evaluate("document.getElementById('m-graph').click()"); tr.wait_for_timeout(400)
    complete(R,L['T4']); L['T4'].wait_for_timeout(3000); complete(R,L['T1']); L['T1'].wait_for_timeout(3000); complete(R,L['T2']); R.sync(900)
    rc=S.get('wb/_race') or {}; fin=rc.get('fin') or {}
    ok('A. trainer on the Graph view: each finish is stamped at once, by the trainer\'s page, without the race board on screen', set(fin)=={'T4','T1','T2'} and fin['T4']<fin['T1']<fin['T2'] and not (rc.get('est') or {}), (fin,rc.get('est')))
    gaps=[(lambda a,b:(__import__('datetime').datetime.fromisoformat(b.replace('Z','+00:00'))-__import__('datetime').datetime.fromisoformat(a.replace('Z','+00:00'))).total_seconds())(fin[x],fin[y]) for x,y in (('T4','T1'),('T1','T2'))] if len(fin)==3 else []
    ok('A. the stamps are about 3.5 s apart, as the teams finished', len(gaps)==2 and all(2.5<g<7 for g in gaps), gaps)
    game(tr,'E1'); canvas(tr); tboard(tr); r1=rows()
    ok('A. the trainer comes back: the board shows Team 4, Team 1, Team 2, three different times', [x[1] for x in r1]==['Team 4','Team 1','Team 2'] and len(set(x[2] for x in r1))==3 and [x[0] for x in r1]==['1','2','3'], r1)
    end(); r2=rows()
    ok('A. after End: the same order and the scores 5, 4, 3', [x[1] for x in r2]==['Team 4','Team 1','Team 2'] and [x[3] for x in r2]==['5','4','3'], r2)
    ok('A. no "team clock" mark: every time is the trainer\'s', 'team clock' not in tr.evaluate("document.getElementById('race-board').innerText"))
    # ---- B. the trainer's page is closed while two teams finish
    for t in L: seed(R,L[t],M1,'E1')
    start(); tr.goto('about:blank'); R.seats.remove(tr)
    complete(R,L['T4']); L['T4'].wait_for_timeout(3000); complete(R,L['T1']); R.sync(900)
    ok('B. trainer page closed: no stamp can be set (nobody else may set one)', not ((S.get('wb/_race') or {}).get('fin') or {}), (S.get('wb/_race') or {}).get('fin'))
    R.seats.append(tr); R.reload(tr,h=''); tr.wait_for_timeout(1500); R.sync(1500)
    rc=S.get('wb/_race') or {}; fin=rc.get('fin') or {}; est=rc.get('est') or {}
    ok('B. the trainer reopens the page (any view): the two finishes get each team\'s own time, in the true order, marked', set(fin)=={'T4','T1'} and fin['T4']<fin['T1'] and set(est)=={'T4','T1'} and fin['T4']==(S.get('builds/T4') or {}).get('rdone'), (fin,est))
    complete(R,L['T2']); R.sync(900); rc=S.get('wb/_race') or {}
    ok('B. the third team finishes with the trainer\'s page open: stamped by the trainer, not marked', 'T2' in (rc.get('fin') or {}) and 'T2' not in (rc.get('est') or {}) and rc['fin']['T1']<rc['fin']['T2'], (rc.get('fin'),rc.get('est')))
    game(tr,'E1'); canvas(tr); tboard(tr); bd=board(tr)[:3]
    ok('B. board: Team 4 and Team 1 carry "team clock", Team 2 does not; order Team 4, Team 1, Team 2', [r[1] for r in bd]==['Team 4','Team 1','Team 2'] and 'team clock' in bd[0][3] and 'team clock' in bd[1][3] and 'team clock' not in bd[2][3], [(r[1],r[3]) for r in bd])
    # ---- C. a lead laptop dies after COMPLETE; a teammate takes the lead: the finish stays
    f1=rc['fin']['T1']; b1=json.dumps((S.get('builds/T1') or {}).get('nodes'),sort_keys=True)
    m=R.seat('M1',uid='u_t1'); pick(m,'T1'); m.evaluate("(b)=>localStorage.setItem('usm-build',JSON.stringify(b))",MP); R.reload(m); game(m,'E1'); canvas(m); R.sync(900)
    ok('C. a member with its own model (2 elements) on the race canvas: the team model is untouched', json.dumps((S.get('builds/T1') or {}).get('nodes'),sort_keys=True)==b1 and 'member' in hud(m), hud(m))
    L['T1'].close(); R.seats.remove(L['T1'])
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    lead_line=tr.evaluate("(()=>{const g=document.querySelector('#tmpop [data-tm-grp=\"T1\"] .tm-leadrow'); return g?g.innerText.replace(/\\s+/g,' '):''})()")
    acct=tr.evaluate("(()=>{const g=document.querySelector('#tmpop [data-tm-grp=\"T1\"] .tm-rmach .tm-accode'); return g?g.innerText.trim():''})()")
    ok('Team window: the Lead line shows the account number in the account column, like the machine lines', acct.startswith('#') and acct in lead_line and tr.evaluate("!document.querySelector('#tmpop .tm-leadrow .tm-ml')"), (lead_line,acct))
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T1\"]').click()"); tr.wait_for_timeout(500); R.sync()
    unpop(tr); R.sync(1200)
    ok('C. released: the member says "no lead"; the team model and its finish are untouched', 'no lead' in hud(m) and json.dumps((S.get('builds/T1') or {}).get('nodes'),sort_keys=True)==b1 and (S.get('wb/_race') or {}).get('fin',{}).get('T1')==f1, hud(m))
    m.evaluate("document.getElementById('m-work').click()"); m.wait_for_timeout(700); m.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); m.wait_for_timeout(1200)
    took=m.evaluate("(()=>{const x=document.querySelector('[data-bd-act=\"takelead\"]'); if(!x) return false; x.click(); return true})()"); m.wait_for_timeout(1500); R.sync(); R.sync(1500)
    game(m,'E1'); canvas(m); m.wait_for_timeout(1500); R.sync(1200); d1=S.get('builds/T1') or {}
    ok('C. the member takes the lead and opens the race canvas: it holds the team model (9), frozen, with the finish time', took and 'lead' in hud(m) and nn(ls(m,'usm-build'))==9 and json.dumps(d1.get('nodes'),sort_keys=True)==b1 and bool(d1.get('rdone')) and d1.get('frozen') is True, (took,hud(m),nn(ls(m,'usm-build')),d1.get('rdone'),d1.get('frozen')))
    ok('C. the finish of Team 1 on the board is the same as before the change', (S.get('wb/_race') or {}).get('fin',{}).get('T1')==f1, ((S.get('wb/_race') or {}).get('fin'),f1))
    end(); r3=rows()
    ok('C. End: Team 4, Team 1, Team 2', [x[1] for x in r3]==['Team 4','Team 1','Team 2'], r3)
    # ---- D. a lead laptop dies BEFORE COMPLETE; the new lead finishes the race
    for t in ('T2','T4'): seed(R,L[t],M1,'E1')
    start(); L['T2'].close(); R.seats.remove(L['T2'])
    m2=R.seat('M2',uid='u_t2'); pick(m2,'T2'); R.sync(900)
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    tr.evaluate("(d)=>document.querySelector('#tmpop [data-tm-mklead=\"T2__'+d+'\"]').click()",m2.evaluate("localStorage.getItem('usm-dev')")); tr.wait_for_timeout(600); unpop(tr); R.sync(1500); R.sync(1500)
    game(m2,'E1'); canvas(m2); m2.wait_for_timeout(1500); R.sync(1200)
    ok('D. lead laptop of Team 2 dies before COMPLETE; the trainer makes a second laptop the lead: it holds the team model (9) and may call COMPLETE', 'lead' in hud(m2) and nn(ls(m2,'usm-build'))==9 and nn(S.get('builds/T2'))==9 and go(m2)=='enabled', (hud(m2),nn(ls(m2,'usm-build')),nn(S.get('builds/T2')),go(m2),cnt(m2)))
    tr.evaluate("document.getElementById('m-graph').click()"); tr.wait_for_timeout(300)
    complete(R,m2); R.sync(900)
    ok('D. it calls COMPLETE: stamped by the trainer (on another view)', 'T2' in ((S.get('wb/_race') or {}).get('fin') or {}), (S.get('wb/_race') or {}).get('fin'))
    end(); print('errs',[e for s_ in R.seats for e in s_.errs][:3]); ok('no page error', not [e for s_ in R.seats for e in s_.errs])
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
