"""t_wp_audit2.py (30 Nov 2026): safety review part 2, follow-up: what the race board shows AFTER the trainer came back,
   and a lead laptop that dies in the middle of a race. Read-only on the page."""
import sys,re,json; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_race.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index('with sync_playwright() as p:')])
def note(n,i): print('NOTE',n,'::',str(i)[:900]); sys.stdout.flush()
def complete(R,pg): pg.evaluate("document.querySelector('[data-bd-act=\"race-complete\"]').click()"); pg.wait_for_timeout(500); R.sync(900); R.sync()
def tboard(tr): tr.evaluate("(()=>{const b=document.querySelector('[data-bd-view=\"board\"]'); if(b&&!document.getElementById('race-board')) b.click()})()"); tr.wait_for_timeout(500)
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); L={}
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    for t in ('T1','T2','T4'):
        L[t]=R.seat('L'+t,uid='u_'+t.lower()); pick(L[t],t); seed(R,L[t],M1,'E1')
    game(tr,'E1'); canvas(tr); tboard(tr)
    def start(): tboard(tr); tr.select_option('#race-game','E1'); tr.evaluate("document.querySelector('[data-bd-act=\"race-start\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync(1500); R.sync()
    def end(): tboard(tr); tr.evaluate("document.querySelector('[data-bd-act=\"race-end\"]').click()"); tr.wait_for_timeout(600); R.sync(); R.sync(900)
    # A. trainer away; Team 4 first, Team 1 five seconds later, Team 2 five seconds later
    start(); tr.evaluate("document.getElementById('m-graph').click()"); tr.wait_for_timeout(400)
    complete(R,L['T4']); L['T4'].wait_for_timeout(5000); complete(R,L['T1']); L['T1'].wait_for_timeout(5000); complete(R,L['T2']); L['T2'].wait_for_timeout(1500); R.sync(900)
    game(tr,'E1'); canvas(tr); tboard(tr); r0=[(r[0],r[1],r[3],r[4]) for r in board(tr)[:3]]
    R.sync(1500); R.sync(1500); tr.wait_for_timeout(800); r1=[(r[0],r[1],r[3],r[4]) for r in board(tr)[:3]]
    fin=dict((R.store.get('wb/_race') or {}).get('fin') or {})
    note('A. true order Team 4, Team 1 (+5 s), Team 2 (+5 s), trainer away. Board at the moment the trainer comes back', r0)
    note('A. the same board two seconds later, once the stamps are stored', r1)
    note('A. stamps', fin)
    end(); r2=[(r[0],r[1],r[3],r[4]) for r in board(tr)[:3]]; res=(R.store.get('wb/_last') or R.store.get('wb/_race') or {})
    note('A. after End: final board', r2); note('A. what is stored as the result', {k:v for k,v in res.items() if k in ('res','fin','ended','game')})
    print('VERDICT A:', 'ORDER KEPT' if [x[1] for x in r2]==['Team 4','Team 1','Team 2'] else 'ORDER LOST', '| times distinct:', len(set(x[2] for x in r2))==3)
    # B. the lead laptop of Team 1 dies in a race
    for t in L: seed(R,L[t],M1,'E1')
    m=R.seat('M1',uid='u_t1'); pick(m,'T1'); game(m,'E1'); canvas(m); R.sync(900)
    start(); b1=R.store.get('builds/T1') or {}; before=json.dumps(b1,sort_keys=True); note('B. Team 1 project in the store before: keys and size', (sorted(b1.keys())[:12],len(before)))
    L['T1'].close(); R.seats.remove(L['T1'])
    hm0=m.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')"); note('B. lead laptop closed; the member machine says', (hm0, bar(m)[:200]))
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T1\"]').click()"); tr.wait_for_timeout(500); R.sync()
    unpop(tr); R.sync(900); note('B. after the trainer releases Team 1: the member machine says', (m.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')"), bar(m)[:260]))
    m.evaluate("document.getElementById('m-work').click()"); m.wait_for_timeout(700); m.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); m.wait_for_timeout(1200)
    took=m.evaluate("(()=>{const x=document.querySelector('[data-bd-act=\"takelead\"]'); if(!x) return false; x.click(); return true})()"); m.wait_for_timeout(1200); R.sync(); R.sync(1200)
    hm=m.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')"); game(m,'E1'); canvas(m); R.sync(900)
    b2=R.store.get('builds/T1') or {}; same=json.dumps({k:v for k,v in b2.items() if k in ('nodes','edges')},sort_keys=True)==json.dumps({k:v for k,v in b1.items() if k in ('nodes','edges')},sort_keys=True)
    note('B. the member takes the lead (Workbench > project > Take the lead): found, Team button, team project unchanged', (took,hm,same))
    note('B. back on the canvas during the race: count, COMPLETE, bar', (cnt(m),go(m),bar(m)[:200]))
    if go(m)=='enabled':
        complete(R,m); tboard(tr); R.sync(1200); note('B. the new lead calls COMPLETE: board', [(r[0],r[1],r[3]) for r in board(tr)[:3]])
    # C. make lead from the trainer's window instead (v689)
    end(); print('errs',[e for s_ in R.seats for e in s_.errs][:3]); R.close()
