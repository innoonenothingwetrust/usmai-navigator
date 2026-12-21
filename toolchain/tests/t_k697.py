"""t_k697.py (v697, Jacques 3 Dec 2026 08:41, live with the TAs: 'the application is constantly trying to back up and save. The icons in
   the panel appear to be flashing').
   An idle machine writes nothing and redraws nothing; a member's change is sent once; typing is not interrupted; the lead's list
   follows its own team only; the lead's verdict ('Mark seen', 'Adopt') reaches the member.
   The store here is stricter than seats.py: a collection listener hears only writes to its own collection, as on the platform.
   usage: [NAV_HTML=/path/page.html] python3 t_k697.py"""
import sys,time,json; sys.path.insert(0,'/home/claude/tests')
from collections import Counter
import seats
F=seats.JS
F2=F.replace("const fire=(p)=>{L.forEach(f=>{try{f()}catch(e){}});","const fire=(p)=>{L.forEach(([c,f])=>{if(p.startsWith(c+'/'))try{f()}catch(e){}});").replace("L.push(g);","L.push([c,g]);")
assert F2!=F and "L.push([c,g])" in F2 and "p.startsWith(c+'/')" in F2
seats.JS=F2
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
WATCH="""()=>{window.__rc={detail:0,pal:0}; if(window.__w) return; window.__w=1; const d=document.getElementById('detail'); new MutationObserver(()=>{window.__rc.detail++}).observe(d,{childList:true}); const pl=document.getElementById('bdleft'); if(pl) new MutationObserver(()=>{window.__rc.pal++}).observe(pl,{childList:true,subtree:true});}"""
def zero(R):
    for s in R.seats: s.evaluate(WATCH); s.evaluate("window.__rc={detail:0,pal:0}")
def redraws(R): return {s.name:(v['detail'],v['pal']) for s in R.seats for v in [s.evaluate("window.__rc||{detail:0,pal:0}")] if v['detail'] or v['pal']}
def wait(R,secs):
    t0=time.time()
    while time.time()-t0<secs: R.sync(150,rounds=1)
def idle(R,secs):
    zero(R); w0=len(R.writes); wait(R,secs); return dict(Counter(R.writes[w0:])), redraws(R)
band=lambda pg: pg.evaluate("(document.querySelector('#detail .tm-band')||{}).innerText||''").replace('\n',' ')
line=lambda pg: pg.evaluate("(document.getElementById('bd-sync')||{}).textContent||''")
def touch(R,pg):
    """a redraw of the canvas with no change: select the last element, then clear the selection"""
    pg.evaluate("(()=>{const g=[...document.querySelectorAll('#bdsvg [data-bd-n]')].pop(); if(g) g.scrollIntoView({block:'center'})})()"); pg.wait_for_timeout(300)
    pt=pg.evaluate("(()=>{const g=[...document.querySelectorAll('#bdsvg [data-bd-n]')].pop(); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})()")
    if pt: pg.mouse.click(pt[0],pt[1]); pg.wait_for_timeout(400); pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    return bool(pt)
def add(R,pg,k=1):
    """a real change: add k icons from the panel"""
    for i in range(k): pg.evaluate("i=>document.querySelectorAll('[data-bd-add]')[i]?.click()",i); pg.wait_for_timeout(350)
with sync_playwright() as p:
    R,tr,a,m=room(p); dm,da=dev(m),dev(a); S=R.store
    m2=R.seat('M2',uid='u_t1'); R.pick(m2,'T1'); R.reload(m2); work(m2); m2.wait_for_timeout(1200); R.sync(1200); dm2=dev(m2)
    b=R.seat('B',uid='u_t2'); R.pick(b,'T2'); R.reload(b); work(b); b.wait_for_timeout(1200); R.sync(1200)
    n=R.seat('N',uid='u_t2'); R.pick(n,'T2'); R.reload(n); work(n); n.wait_for_timeout(1200); R.sync(1200); dn=dev(n)
    roles={s.name:hud(s) for s in R.seats[1:]}
    ok('the room: Team 1 has a lead and two members, Team 2 a lead and one member', 'lead' in roles['A'] and 'member' in roles['M'] and 'member' in roles['M2'] and 'lead' in roles['B'] and 'member' in roles['N'], roles)
    wait(R,4)   # every machine has made its first save
    # ---- nobody touches anything
    w,r=idle(R,14); ok('work-period canvas, 14 s, nobody touches anything: no machine writes', not w, w); ok('... and no machine draws its view or its icon panel again', not r, r)
    ok('the member\'s line still says its sandbox is backed up', 'backed up' in line(m).lower() or 'Backed up' in line(m), line(m))
    for s in (a,m,m2,b,n): game(s,'E1'); canvas(s)
    R.sync(1200); wait(R,4)
    w,r=idle(R,12); ok('game canvas E1, 12 s, nobody touches anything: no machine writes', not w, w); ok('... and no machine draws again', not r, r)
    for s in (a,m,m2,b,n): work(s)
    R.sync(1200); wait(R,4)
    # ---- a member changes its sandbox
    zero(R); w0=len(R.writes); n0=m.evaluate("document.querySelectorAll('#bdsvg [data-bd-n]').length"); add(R,m,1); wait(R,5); w=Counter(R.writes[w0:]); r=redraws(R)
    ok('a member adds an icon: its sandbox is sent ONCE, to its own record', dict(w)=={('M','prop/T1__'+dm):1} and nn(S.get('prop/T1__'+dm))==n0+1, (dict(w),n0,nn(S.get('prop/T1__'+dm))))
    ok('... the other member of its team, the member of another team and both leads do not draw again', not [k for k in r if k!='M'], r)
    zero(R); w0=len(R.writes); t=touch(R,m); wait(R,4); w=Counter(R.writes[w0:])
    ok('the member selects an icon and lets go (the canvas is drawn again, nothing changed): nothing is sent', t and not w, (t,dict(w)))
    # ---- typing is not interrupted
    k=m.evaluate("(()=>{const t=document.querySelector('#detail textarea[data-wk]'); if(!t) return ''; t.scrollIntoView({block:'center'}); t.focus(); return t.dataset.wk})()")
    m.keyboard.type('hello'); wait(R,4)
    st1=m.evaluate("(()=>{const e=document.activeElement; return [e&&e.dataset?e.dataset.wk||'':'', e&&e.value||'']})()")
    m.keyboard.type(' world'); wait(R,4)
    st2=m.evaluate("(()=>{const e=document.activeElement; return [e&&e.dataset?e.dataset.wk||'':'', e&&e.value||'']})()")
    ok('a member types a project note, stops for 4 s and types on: the cursor is still in the field and the note is whole', bool(k) and st1==[k,'hello'] and st2==[k,'hello world'], (k,st1,st2))
    ok('... and the note is in its saved sandbox', ((S.get('prop/T1__'+dm) or {}).get('notes') or {}).get(k)=='hello world', ((S.get('prop/T1__'+dm) or {}).get('notes') or {}))
    # ---- propose; the lead's list follows its own team only
    m.evaluate("(()=>{const e=document.getElementById('pr-note'); e.scrollIntoView({block:'center'}); e.focus()})()"); m.keyboard.type('two icons'); wait(R,4)
    pn=m.evaluate("(()=>{const e=document.activeElement; return [e&&e.id||'', e&&e.value||'']})()")
    ok('the member types its line for the lead and waits 4 s: the line is still there, the cursor still in it', pn==['pr-note','two icons'], pn)
    m.evaluate("document.querySelector('[data-bd-act=\"propose\"]').click()"); wait(R,4)
    ok('Propose to team: the sandbox is saved as proposed, with the line', (S.get('prop/T1__'+dm) or {}).get('status')=='proposed' and (S.get('prop/T1__'+dm) or {}).get('note')=='two icons' and 'waiting for the lead' in band(m), ((S.get('prop/T1__'+dm) or {}).get('status'),band(m)))
    a.evaluate("document.querySelector('[data-bd-view=\"props\"]').click()"); a.wait_for_timeout(700); R.sync(600)
    card=lambda pg,d: pg.evaluate("(d)=>{const c=document.querySelector('[data-bd-prop=\"'+d+'\"]'); return c?c.innerText.replace(/\\s+/g,' '):''}",d)
    ok('the lead opens Proposals: the member\'s card says Proposed', 'Proposed' in card(a,dm) and 'two icons' in card(a,dm), card(a,dm))
    zero(R); add(R,n,1); wait(R,4); r=redraws(R)
    ok('a member of ANOTHER team changes its sandbox: the lead\'s Proposals list is not drawn again', 'A' not in r and nn(S.get('prop/T2__'+dn))>=1, (r,nn(S.get('prop/T2__'+dn))))
    zero(R); c0=card(a,dm2); k0=nn(S.get('prop/T1__'+dm2)); add(R,m2,1); wait(R,4); r=redraws(R); c1=card(a,dm2)
    ok('a member of the lead\'s OWN team changes its sandbox: the list is drawn again and shows it', 'A' in r and nn(S.get('prop/T1__'+dm2))==k0+1 and c1!=c0 and f'{k0+1} icons' in c1, (r,c0,c1))
    ok('... the other member of that team does not draw again', 'M' not in r, r)
    # ---- the lead's verdict reaches the member
    a.evaluate("(d)=>document.querySelector('[data-bd-prop=\"'+d+'\"]').click()",dm); a.wait_for_timeout(700)
    zero(R); add(R,m2,1); wait(R,4); r=redraws(R)
    ok('the lead has one proposal open; another member saves: the opened proposal is not drawn again', 'A' not in r, r)
    # found 3 Dec while taking the pictures: every save of any team's project replaced the opened proposal by the team's own project
    adev=lambda pg: pg.evaluate("(()=>{const b=document.querySelector('[data-bd-act=\"adopt\"]'); return b?(b.dataset.dev||''):null})()")
    head=lambda pg: pg.evaluate("(document.querySelector('#detail .bd-tools')||{}).innerText||''").replace('\n',' ')
    work(b); zero(R); kb=nn(S.get('work/T2')); add(R,b,1); wait(R,4); r=redraws(R)
    ok('... the lead of ANOTHER team saves its project: the opened proposal is still the member\'s, "Adopt" still names its machine, nothing is drawn again', nn(S.get('work/T2'))==kb+1 and adev(a)==dm and 'M-M' in head(a) and 'A' not in r, (kb,nn(S.get('work/T2')),adev(a),head(a)[:80],r))
    zero(R); a.evaluate("document.querySelector('[data-bd-act=\"pseen\"]').click()"); wait(R,3); r=redraws(R)
    ok('Mark seen: the verdict is saved', (S.get('propst/T1__'+dm) or {}).get('status')=='seen', S.get('propst/T1__'+dm))
    ok('... and the member reads "seen by the lead" on its own line', 'seen by the lead' in band(m), band(m))
    ok('... the other member does not draw again', 'M2' not in r, r)
    a.evaluate("document.querySelector('[data-bd-view=\"props\"]').click()"); a.wait_for_timeout(700)
    ok('... and the lead\'s list now says Seen for it', 'Seen' in card(a,dm), card(a,dm))
    a.evaluate("(d)=>document.querySelector('[data-bd-prop=\"'+d+'\"]').click()",dm); a.wait_for_timeout(700)
    a.evaluate("document.querySelector('[data-bd-act=\"adopt\"]').click()"); a.wait_for_timeout(200); kb=nn(S.get('work/T2')); add(R,b,1); wait(R,2); armed=a.evaluate("(document.querySelector('[data-bd-act=\"adopt\"]')||{}).textContent||''")
    a.evaluate("document.querySelector('[data-bd-act=\"adopt\"]').click()"); wait(R,5)
    ok('Adopt asks for a second click and still asks 2 s later, although the lead of another team saved in between', 'Click again' in armed and nn(S.get('work/T2'))==kb+1, (armed,kb,nn(S.get('work/T2'))))
    ok('Adopt: the team project is now the member\'s sandbox', nn(S.get('work/T1'))==nn(S.get('prop/T1__'+dm)) and (S.get('propst/T1__'+dm) or {}).get('status')=='adopted', (nn(S.get('work/T1')),nn(S.get('prop/T1__'+dm)),S.get('propst/T1__'+dm)))
    ok('... and the member reads "adopted by the lead"', 'adopted by the lead' in band(m), band(m))
    w,r=idle(R,8); ok('afterwards, 8 s, nobody touches anything: nothing written, nothing drawn again', not w and not r, (w,r))
    # ---- one team's project on the screen follows that team only
    cnt=lambda pg: pg.evaluate("document.querySelectorAll('#detail svg.bd-svg [data-bd-n]').length")
    m.evaluate("document.querySelector('[data-bd-team]').click()"); m.wait_for_timeout(900); R.sync(600); wait(R,3); c0=cnt(m)
    ok('a member opens "Our project · read-only": it shows the team project as the lead saved it', c0==nn(S.get('work/T1')) and c0>0, (c0,nn(S.get('work/T1'))))
    zero(R); add(R,b,1); wait(R,4); r=redraws(R)
    ok('... the lead of ANOTHER team saves: the member\'s view is not drawn again', 'M' not in r, r)
    work(a); R.sync(600); wait(R,3); zero(R); w0=len(R.writes); t=touch(R,a); wait(R,4); r=redraws(R); wa=[x for x in R.writes[w0:] if x==('A','work/T1')]
    ok('... its own lead selects an icon and lets go (saved again, nothing changed): not drawn again', t and len(wa)>=1 and 'M' not in r, (t,len(wa),r))
    zero(R); add(R,a,1); wait(R,4); r=redraws(R); c1=cnt(m)
    ok('... its own lead adds an icon: the view is drawn again and shows it', 'M' in r and c1==c0+1 and c1==nn(S.get('work/T1')), (r,c0,c1,nn(S.get('work/T1'))))
    m.evaluate("document.querySelector('[data-bd-view=\"canvas\"]').click()"); m.wait_for_timeout(900); R.sync(600); wait(R,3)
    # ---- a refused save is tried again
    m.evaluate("window.__FAILSET=/^prop\\//"); w0=len(R.writes); k0=nn(S.get('prop/T1__'+dm)); add(R,m,1); wait(R,4)
    ok('the store refuses the member\'s save: its line says so, the saved sandbox is the old one', 'not backed up yet' in line(m) and nn(S.get('prop/T1__'+dm))==k0, (line(m),k0,nn(S.get('prop/T1__'+dm))))
    m.evaluate("window.__FAILSET=null"); t=touch(R,m); wait(R,4)
    ok('the store accepts again; the member only selects an icon: the sandbox that was refused is sent', nn(S.get('prop/T1__'+dm))==k0+1 and 'ot backed up yet' not in line(m), (nn(S.get('prop/T1__'+dm)),line(m)))
    # ---- the page is opened again
    R.reload(m); work(m); m.wait_for_timeout(1200); zero(R); w0=len(R.writes); wait(R,6); w1=Counter(R.writes[w0:]); w,r=idle(R,8)
    ok('the member closes and opens the page: at most one save of its sandbox, then silence', sum(w1.values())<=1 and not w and not r, (dict(w1),w,r))
    ok('... still a member, its sandbox as it was', 'member' in hud(m) and nn(ls(m,'usm-work'))==k0+1, (hud(m),nn(ls(m,'usm-work'))))
    # ---- a change of lead rebuilds the listeners
    tpop(tr); tr.evaluate("(d)=>document.querySelector('#tmpop [data-tm-mklead=\"T1__'+d+'\"]').click()",dm2); tr.wait_for_timeout(600); unpop(tr); R.sync(1500); R.sync(1500); wait(R,5)
    ok('the trainer makes the other member the lead: it is the lead, the old lead is a member', 'lead' in hud(m2) and 'no lead' not in hud(m2) and 'member' in hud(a), (hud(m2),hud(a)))
    work(a); work(m2); R.sync(1200); wait(R,5); w,r=idle(R,12)
    ok('after the change of lead, 12 s, nobody touches anything: nothing written, nothing drawn again', not w and not r, (w,r))
    # ---- no lead at all
    tpop(tr)
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T2\"]').click()"); tr.wait_for_timeout(500); R.sync()
    unpop(tr); R.sync(1500); wait(R,4)
    ok('the trainer releases the lead of Team 2: both its machines say "no lead"', 'no lead' in hud(b) and 'no lead' in hud(n), (hud(b),hud(n)))
    w,r=idle(R,10); ok('with no lead, 10 s, nobody touches anything: nothing written, nothing drawn again', not w and not r, (w,r))
    zero(R); w0=len(R.writes); k0=nn(S.get('prop/T2__'+dn)); add(R,n,1); wait(R,4); w=Counter(R.writes[w0:])
    ok('with no lead, a machine adds an icon: one save, to its own sandbox', dict(w)=={('N','prop/T2__'+dn):1} and nn(S.get('prop/T2__'+dn))==k0+1, (dict(w),k0,nn(S.get('prop/T2__'+dn))))
    errs=[(s.name,x) for s in R.seats for x in s.errs]; ok('no page error on any machine', not errs, errs[:4])
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
