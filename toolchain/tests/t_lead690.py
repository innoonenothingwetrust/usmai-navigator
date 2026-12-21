"""t_lead690.py (v690, Jacques 30 Nov 2026 'Fix'): a change of lead never replaces the team's project.
   Every path is run with a NON-EMPTY sandbox on the machine that becomes the lead:
   Make lead · Release + Take the lead · Nobody is lead until chosen + Take · Hand over · Give up + Take ·
   Make lead while the page of the new lead is closed · spare laptop · reload of a lead · a lead from before v690 · storage error."""
import sys,re,json; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_race.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index('with sync_playwright() as p:')])
ONLY=sys.argv[1:] if False else []
def work(pg): pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(700); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); pg.wait_for_timeout(1300)
hud=lambda pg: pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")
ls=lambda pg,k: json.loads(pg.evaluate("(k)=>localStorage.getItem(k)",k) or 'null')
nn=lambda d: len((d or {}).get('nodes') or [])
dev=lambda pg: pg.evaluate("localStorage.getItem('usm-dev')")
def books(d): return [b.get('title') for b in ((d or {}).get('books') or [])]
def edit(R,pg):
    """a real edit on the canvas: select the last element, press the Delete button of the canvas"""
    n0=nn(ls(pg,'usm-work'))
    if pg.evaluate("(()=>{const g=[...document.querySelectorAll('#bdsvg [data-bd-n]')].pop(); if(!g) return false; g.scrollIntoView({block:'center'}); return true})()"):
        pg.wait_for_timeout(300); pt=pg.evaluate("(()=>{const g=[...document.querySelectorAll('#bdsvg [data-bd-n]')].pop(); const r=g.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})()")
        pg.mouse.click(pt[0],pt[1]); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-bd-act=\"del-sel\"]')?.click()"); pg.wait_for_timeout(1800)
    R.sync(900); return n0, nn(ls(pg,'usm-work'))
def book(R,pg,title):
    pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(600)
    pg.evaluate("document.querySelector('[data-wb-act=\"new\"]')?.click()"); pg.wait_for_timeout(500)
    pg.fill('#wb-title',title); pg.keyboard.press('Tab'); pg.wait_for_timeout(1900); R.sync(600)
SB={"nodes":M1["nodes"][:2],"edges":[],"seq":50,"title":"","frozen":False,"vb":None}
def room(p,with_m=True,m_sandbox=True):
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    R.pick=pick
    a=R.seat('A',uid='u_t1'); pick(a,'T1'); book(R,a,'TEAM-BOOK')
    a.evaluate("([w,b])=>{localStorage.setItem('usm-work',JSON.stringify(w)); localStorage.setItem('usm-build',JSON.stringify(b)); localStorage.removeItem('usm-race-done')}",[M1,M3])
    R.reload(a); game(a,'E1'); canvas(a); a.wait_for_timeout(1500); R.sync(900); work(a); a.wait_for_timeout(1500); R.sync(1200)
    m=None
    if with_m:
        m=R.seat('M',uid='u_t1'); pick(m,'T1')
        if m_sandbox:
            book(R,m,'MINE-BOOK'); m.evaluate("([w,b])=>{localStorage.setItem('usm-work',JSON.stringify(w)); localStorage.setItem('usm-build',JSON.stringify(b))}",[SB,MP])
        R.reload(m); work(m); m.wait_for_timeout(1500); R.sync(1200)
    return R,tr,a,m
def tpop(tr): pop(tr); tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
def release(R,tr):
    tpop(tr)
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T1\"]').click()"); tr.wait_for_timeout(500); R.sync()
    unpop(tr); R.sync(1200)
def take(R,pg):
    t=pg.evaluate("(()=>{const x=document.querySelector('[data-bd-act=\"takelead\"]'); if(!x) return false; x.click(); return true})()"); pg.wait_for_timeout(1500); R.sync(); R.sync(1500); return t
def hand(R,a,d):
    pop(a); a.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); a.wait_for_timeout(300)
    for _ in range(2): a.evaluate("(d)=>{const b=document.querySelector('#tmpop [data-tm-hand=\"'+d+'\"]'); b&&b.click()}",d); a.wait_for_timeout(500)
    a.wait_for_timeout(3200); R.sync(); unpop(a); R.sync(1500)
CASES=['Make lead','Release, then Take the lead','Nobody is lead until chosen, then Take the lead','Hand over to the member','Give up the lead, then the member takes it']
import os
PART=os.environ.get('PART','')   # a, b, c: the test in three parts, to run side by side
with sync_playwright() as p:
    for CASE in (CASES[:2] if PART=='a' else CASES[2:4] if PART=='b' else CASES[4:] if PART=='c' else CASES):
        R,tr,a,m=room(p); dm,da=dev(m),dev(a); S=R.store
        ok(f'[{CASE}] start: the team project has 9 elements (work period) and 22 (game canvas); the member has a sandbox of 2', nn(S.get('work/T1'))==9 and nn(S.get('builds/T1'))==22 and nn(ls(m,'usm-work'))==2 and nn(S.get('prop/T1__'+dm))==2, (nn(S.get('work/T1')),nn(S.get('builds/T1')),nn(ls(m,'usm-work')),nn(S.get('prop/T1__'+dm))))
        ok(f'[{CASE}] start: the team notebooks are the lead\'s; the member\'s own notebook is in its sandbox', books(S.get('wb/T1'))==['TEAM-BOOK'] and 'MINE-BOOK' in books(S.get('wb/T1__'+dm)), (books(S.get('wb/T1')),books(S.get('wb/T1__'+dm))))
        w0=len(R.writes)
        if CASE=='Make lead':
            tpop(tr); tr.evaluate("(d)=>document.querySelector('#tmpop [data-tm-mklead=\"T1__'+d+'\"]').click()",dm); tr.wait_for_timeout(600); unpop(tr); R.sync(1500); R.sync(1500)
        elif CASE.startswith('Release'):
            release(R,tr)
            ok(f'[{CASE}] with no lead, the old lead and the member say "no lead"', 'no lead' in hud(a) and 'no lead' in hud(m), (hud(a),hud(m)))
            e=edit(R,m); ok(f'[{CASE}] with no lead, an edit on the member machine goes to its sandbox only: the team project keeps 9', e==(2,1) and nn(S.get('work/T1'))==9 and nn(S.get('prop/T1__'+dm))==1, (e,nn(S.get('work/T1')),nn(S.get('prop/T1__'+dm))))
            e=edit(R,a); ok(f'[{CASE}] with no lead, an edit on the OLD lead machine goes to its sandbox only: the team project keeps 9', e==(9,8) and nn(S.get('work/T1'))==9 and nn(S.get('prop/T1__'+da))==8, (e,nn(S.get('work/T1')),nn(S.get('prop/T1__'+da))))
            ok(f'[{CASE}] Take the lead is offered on the member machine', take(R,m))
        elif CASE.startswith('Nobody'):
            tpop(tr)
            for _ in range(2): tr.evaluate("(()=>{const b=document.querySelector('#tmpop [data-tm-holdall]'); b&&b.click()})()"); tr.wait_for_timeout(350)
            R.sync()
            unpop(tr); R.sync(1500)
            ok(f'[{CASE}] every machine says "no lead"; the project keeps 9', 'no lead' in hud(a) and 'no lead' in hud(m) and nn(S.get('work/T1'))==9, (hud(a),hud(m),nn(S.get('work/T1'))))
            ok(f'[{CASE}] Take the lead is offered on the member machine', take(R,m))
        elif CASE.startswith('Hand over'):
            hand(R,a,dm)
        else:
            hand(R,a,''); ok(f'[{CASE}] after "Give up the lead" both machines say "no lead"; the project keeps 9', 'no lead' in hud(a) and 'no lead' in hud(m) and nn(S.get('work/T1'))==9, (hud(a),hud(m),nn(S.get('work/T1'))))
            ok(f'[{CASE}] Take the lead is offered on the member machine', take(R,m))
        R.sync(1500); m.wait_for_timeout(800)
        mine=1 if CASE.startswith('Release') else 2
        ok(f'[{CASE}] the member machine is now the lead', 'lead' in hud(m) and 'no lead' not in hud(m), hud(m))
        ok(f'[{CASE}] THE TEAM PROJECT IS UNCHANGED: 9 elements, the same as before', nn(S.get('work/T1'))==9 and json.dumps(S['work/T1']['nodes'],sort_keys=True)==json.dumps(M1['nodes'],sort_keys=True), nn(S.get('work/T1')))
        ok(f'[{CASE}] the new lead\'s canvas now shows the team project (9), not its sandbox', nn(ls(m,'usm-work'))==9 and m.evaluate("document.querySelectorAll('#bdsvg [data-bd-n]').length")==9, (nn(ls(m,'usm-work')),m.evaluate("document.querySelectorAll('#bdsvg [data-bd-n]').length")))
        ok(f'[{CASE}] its own sandbox is kept: under Proposals in the shared storage, and in its browser', nn(S.get('prop/T1__'+dm))==mine and nn(ls(m,'usm-work-mine'))==mine, (nn(S.get('prop/T1__'+dm)),nn(ls(m,'usm-work-mine'))))
        ok(f'[{CASE}] the team notebooks are unchanged and the new lead now holds them', books(S.get('wb/T1'))==['TEAM-BOOK'] and books(ls(m,'usm-wb'))==['TEAM-BOOK'] and 'MINE-BOOK' in books(S.get('wb/T1__'+dm)), (books(S.get('wb/T1')),books(ls(m,'usm-wb')),books(S.get('wb/T1__'+dm))))
        bad=[w for w in R.writes[w0:] if w[1] in ('work/T1','builds/T1','wb/T1') and w[0]!='M' and not (w[0]=='A' and (CASE.startswith('Hand') or CASE.startswith('Give')))]   # a lead that hands over or gives up saves its last state first: that is the team project
        ok(f'[{CASE}] during the change nobody but the old lead (its last save, on hand over) and the new lead wrote the team project or notebooks', not bad, bad)
        m.evaluate("document.querySelector('[data-bd-view=\"props\"]')?.click()"); m.wait_for_timeout(700); pv=m.evaluate("document.getElementById('detail').innerText.replace(/\\s+/g,' ')"); m.evaluate("document.querySelector('[data-bd-view=\"canvas\"]')?.click()"); m.wait_for_timeout(700)
        ok(f'[{CASE}] the new lead sees its own old sandbox in its Proposals list', 'Proposals' in pv and 'M-M' in pv, pv[:300])
        game(m,'E1'); canvas(m); m.wait_for_timeout(1500); R.sync(1200)
        ok(f'[{CASE}] game canvas: the team model is unchanged (22) and the new lead holds it', nn(S.get('builds/T1'))==22 and nn(ls(m,'usm-build'))==22 and nn(ls(m,'usm-build-mine'))==2, (nn(S.get('builds/T1')),nn(ls(m,'usm-build')),nn(ls(m,'usm-build-mine'))))
        work(m); e=edit(R,m)
        ok(f'[{CASE}] the new lead works on: its edit (one element deleted) is saved as the team project, 9 -> 8', e==(9,8) and nn(S.get('work/T1'))==8, (e,nn(S.get('work/T1'))))
        if not CASE.startswith('Release'):
            work(a); e=edit(R,a); ra=hud(a)
            ok(f'[{CASE}] the OLD lead machine can no longer change the team project: its edit goes to its sandbox', e==(9,8) and nn(S.get('work/T1'))==8 and json.dumps(S['work/T1']['nodes'])==json.dumps(ls(m,'usm-work')['nodes']) and nn(S.get('prop/T1__'+da))==8, (e,ra,nn(S.get('work/T1')),nn(S.get('prop/T1__'+da))))
        if CASE=='Make lead':
            R.reload(m); work(m); m.wait_for_timeout(1200); R.sync(900)
            ok('[reload] the lead closes and reopens the page: still the lead, the project still 8, nothing reloaded over it', 'lead' in hud(m) and nn(S.get('work/T1'))==8 and nn(ls(m,'usm-work'))==8, (hud(m),nn(S.get('work/T1')),nn(ls(m,'usm-work'))))
            e=edit(R,m); ok('[reload] and its next edit is saved: 8 -> 7', e==(8,7) and nn(S.get('work/T1'))==7, (e,nn(S.get('work/T1'))))
        ok(f'[{CASE}] no page error', not [x for s_ in R.seats for x in s_.errs], [x for s_ in R.seats for x in s_.errs][:3])
        R.close()
    if PART in ('a','b'): print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
    # ---- the page of the new lead is closed while the trainer makes it the lead
    R,tr,a,m=room(p); dm=dev(m); S=R.store
    m.goto('about:blank'); R.seats.remove(m)
    tpop(tr); tr.evaluate("(d)=>document.querySelector('#tmpop [data-tm-mklead=\"T1__'+d+'\"]').click()",dm); tr.wait_for_timeout(600); unpop(tr); R.sync(1500)
    R.seats.append(m); R.reload(m,h=''); work(m); m.wait_for_timeout(1500); R.sync(1500)
    ok('[closed page] Make lead while the new lead\'s page is closed; it opens later: lead, team project unchanged (9), its canvas shows 9, sandbox kept (2)', 'lead' in hud(m) and nn(S.get('work/T1'))==9 and nn(ls(m,'usm-work'))==9 and nn(ls(m,'usm-work-mine'))==2, (hud(m),nn(S.get('work/T1')),nn(ls(m,'usm-work')),nn(ls(m,'usm-work-mine'))))
    e=edit(R,m); ok('[closed page] and it works on: 9 -> 8', e==(9,8) and nn(S.get('work/T1'))==8, (e,nn(S.get('work/T1'))))
    R.close()
    # ---- the lead laptop dies; the trainer releases; a spare laptop with an empty canvas takes the lead
    R,tr,a,m=room(p,with_m=False); S=R.store
    a.close(); R.seats.remove(a); release(R,tr)
    sp=R.seat('SPARE',uid='u_t1'); R.pick(sp,'T1'); work(sp); R.sync(900)
    ok('[spare laptop] it joins with no lead: says "no lead", writes nothing to the team project (9)', 'no lead' in hud(sp) and nn(S.get('work/T1'))==9, (hud(sp),nn(S.get('work/T1'))))
    ok('[spare laptop] Take the lead is offered', take(R,sp)); sp.wait_for_timeout(800)
    ok('[spare laptop] it is the lead and holds the team project: 9 in the storage, 9 on its canvas, the team notebook too', 'lead' in hud(sp) and nn(S.get('work/T1'))==9 and nn(ls(sp,'usm-work'))==9 and books(ls(sp,'usm-wb'))==['TEAM-BOOK'] and books(S.get('wb/T1'))==['TEAM-BOOK'], (hud(sp),nn(S.get('work/T1')),nn(ls(sp,'usm-work')),books(ls(sp,'usm-wb'))))
    game(sp,'E1'); canvas(sp); sp.wait_for_timeout(1500); R.sync(900)
    ok('[spare laptop] game canvas: the team model (22) is on the spare laptop and unchanged in the storage', nn(S.get('builds/T1'))==22 and nn(ls(sp,'usm-build'))==22, (nn(S.get('builds/T1')),nn(ls(sp,'usm-build'))))
    work(sp); e=edit(R,sp); ok('[spare laptop] it works on: 9 -> 8', e==(9,8) and nn(S.get('work/T1'))==8, (e,nn(S.get('work/T1'))))
    R.close()
    # ---- a lead from before v690 (no note in its browser), and a lead whose canvas is empty
    R,tr,a,m=room(p,with_m=False); S=R.store
    ok('[first machine] the first machine of a team is its lead and its canvas is the team project', 'lead' in hud(a) and nn(S.get('work/T1'))==9 and (ls(a,'usm-lead-rec') or {}).get('team')=='T1', (hud(a),ls(a,'usm-lead-rec')))
    a.evaluate("localStorage.removeItem('usm-lead-rec')"); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(900)
    ok('[lead from before v690] no note in its browser: it stays the lead with its own canvas; nothing is set aside', 'lead' in hud(a) and nn(ls(a,'usm-work'))==9 and ls(a,'usm-work-mine') is None and nn(S.get('work/T1'))==9, (hud(a),nn(ls(a,'usm-work')),ls(a,'usm-work-mine')))
    e=edit(R,a); ok('[lead from before v690] its edit is saved: 9 -> 8', e==(9,8) and nn(S.get('work/T1'))==8, (e,nn(S.get('work/T1'))))
    a.evaluate("(()=>{localStorage.removeItem('usm-lead-rec'); localStorage.setItem('usm-work',JSON.stringify({nodes:[],edges:[],seq:1,title:'',frozen:false,vb:null}))})()"); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(900)
    ok('[empty canvas] a lead whose canvas is empty does not empty the team project: the saved project (8) is loaded', nn(S.get('work/T1'))==8 and nn(ls(a,'usm-work'))==8, (nn(S.get('work/T1')),nn(ls(a,'usm-work'))))
    b=R.seat('B',uid='u_t2'); b.evaluate("(w)=>localStorage.setItem('usm-work',JSON.stringify(w))",SB); R.pick(b,'T2'); R.reload(b); work(b); b.wait_for_timeout(1500); R.sync(900)
    ok('[new team] the first machine of a team that has nothing saved: its canvas (2) becomes the team project', 'lead' in hud(b) and nn(S.get('work/T2'))==2, (hud(b),nn(S.get('work/T2'))))
    R.close()
    # ---- the storage does not answer when the new lead reads the project
    R,tr,a,m=room(p); dm=dev(m); S=R.store
    m.evaluate("window.claude.use('db').then(db=>{const o=db.doc; window.__fail=2; db.doc=(p)=>{const x=o(p); if(/^work\\//.test(p)){const g=x.get; x.get=()=>window.__fail-->0?Promise.reject(new Error('down')):g()} return x}})")
    tpop(tr); tr.evaluate("(d)=>document.querySelector('#tmpop [data-tm-mklead=\"T1__'+d+'\"]').click()",dm); tr.wait_for_timeout(600); unpop(tr); R.sync(1200)
    e=edit(R,m); st=m.evaluate("(document.getElementById('bd-sync')||{}).textContent||''")
    ok('[storage error] while the project cannot be read, the new lead writes nothing to it (9 stays) and says so', nn(S.get('work/T1'))==9 and ('trying again' in st or 'Loading' in st), (e,st,nn(S.get('work/T1'))))
    m.wait_for_timeout(9500); R.sync(1500)
    ok('[storage error] it tries again by itself; then the team project (9) is on its canvas and unchanged in the storage', nn(S.get('work/T1'))==9 and nn(ls(m,'usm-work'))==9 and 'lead' in hud(m), (nn(S.get('work/T1')),nn(ls(m,'usm-work')),hud(m)))
    e=edit(R,m); ok('[storage error] and it works on: 9 -> 8', e==(9,8) and nn(S.get('work/T1'))==8, (e,nn(S.get('work/T1'))))
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
