"""t_k697b.py (v697): the proposal goes all the way, in the ordinary test store (seats.py), where EVERY write wakes EVERY listener of
   every machine: propose, open, 'Mark seen', 'Adopt' with a pause between its two clicks while another team saves.
   Found 3 Dec while taking the pictures for v697: the opened proposal was replaced by the team's own project and 'Adopt' did nothing."""
import sys,json; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
band=lambda pg: pg.evaluate("(document.querySelector('#detail .tm-band')||{}).innerText||''").replace('\n',' ')
adev=lambda pg: pg.evaluate("(()=>{const b=document.querySelector('[data-bd-act=\"adopt\"]'); return b?(b.dataset.dev||''):null})()")
card=lambda pg,d: pg.evaluate("(d)=>{const c=document.querySelector('[data-bd-prop=\"'+d+'\"]'); return c?c.innerText.replace(/\\s+/g,' '):''}",d)
def add(pg): pg.evaluate("document.querySelectorAll('[data-bd-add]')[0]?.click()"); pg.wait_for_timeout(350)
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); S=R.store
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    a=R.seat('A',uid='u_t1',who='Ben'); pick(a,'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M1); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200)
    m=R.seat('M',uid='u_t1',who='Aiko'); pick(m,'T1'); m.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M3); R.reload(m); work(m); m.wait_for_timeout(1500); R.sync(1200); dm=dev(m)
    b=R.seat('B',uid='u_t2',who='Chen'); pick(b,'T2'); R.reload(b); work(b); b.wait_for_timeout(1500); R.sync(1200)
    ok('the room: Team 1 has a lead (project of 9) and a member (sandbox of 22); Team 2 has a lead', 'lead' in hud(a) and 'member' in hud(m) and 'lead' in hud(b) and nn(S.get('work/T1'))==9 and nn(S.get('prop/T1__'+dm))==22, (hud(a),hud(m),hud(b),nn(S.get('work/T1')),nn(S.get('prop/T1__'+dm))))
    m.evaluate("(()=>{document.getElementById('pr-note').focus()})()"); m.keyboard.type('Security System added'); m.wait_for_timeout(2500); R.sync()
    ok('the member types its line for the lead; 2.5 s later the line is still there', m.evaluate("(document.getElementById('pr-note')||{}).value||''")=='Security System added', m.evaluate("(document.getElementById('pr-note')||{}).value||''"))
    m.evaluate("document.querySelector('[data-bd-act=\"propose\"]').click()"); m.wait_for_timeout(1800); R.sync(); R.sync(900)
    a.evaluate("document.querySelector('[data-bd-view=\"props\"]').click()"); a.wait_for_timeout(900); R.sync(600)
    ok('the lead\'s list shows the proposal with its line', 'Proposed' in card(a,dm) and 'Security System added' in card(a,dm), card(a,dm))
    a.evaluate("(d)=>document.querySelector('[data-bd-prop=\"'+d+'\"]').click()",dm); a.wait_for_timeout(900)
    n0=a.evaluate("document.querySelectorAll('#detail svg.bd-svg [data-bd-n]').length")
    add(b); b.wait_for_timeout(1800); R.sync(); R.sync(900)
    n1=a.evaluate("document.querySelectorAll('#detail svg.bd-svg [data-bd-n]').length")
    ok('the lead opens it (22 icons); another team saves: it is still the member\'s proposal, 22 icons, "Adopt" names the member\'s machine', n0==22 and n1==22 and adev(a)==dm, (n0,n1,adev(a),dm))
    a.evaluate("document.querySelector('[data-bd-act=\"pseen\"]').click()"); a.wait_for_timeout(800); R.sync(); R.sync(900)
    ok('Mark seen: the member reads "seen by the lead"; the proposal is still open on the lead\'s machine', 'seen by the lead' in band(m) and adev(a)==dm and (S.get('propst/T1__'+dm) or {}).get('status')=='seen', (band(m),adev(a)))
    def deliver():   # hand the queued writes to the other machines at once (R.sync takes too long here: the second click must come within 3.5 s)
        q,R.q=R.q,[]
        for src_,p_,j_ in q:
            for s_ in R.seats:
                if s_ is not src_: s_.evaluate("([p,j])=>window.__dbrecv&&window.__dbrecv(p,j)",[p_,j_])
        return len(q)
    import time
    kb=nn(S.get('work/T2')); t0=time.time(); a.evaluate("document.querySelector('[data-bd-act=\"adopt\"]').click()"); add(b); b.wait_for_timeout(1500); nq=deliver(); a.wait_for_timeout(250)
    armed=a.evaluate("(document.querySelector('[data-bd-act=\"adopt\"]')||{}).textContent||''"); dt=time.time()-t0
    a.evaluate("document.querySelector('[data-bd-act=\"adopt\"]').click()"); a.wait_for_timeout(2200); R.sync(); R.sync(1500)
    ok('Adopt: after the first click it asks for a second, and still asks about 2 s later although another team saved in between', 'Click again' in armed and nq>=1 and nn(S.get('work/T2'))==kb+1 and dt<3.3, (armed,nq,kb,nn(S.get('work/T2')),round(dt,1)))
    ok('... the second click adopts: the team project is the member\'s sandbox (22), the lead\'s canvas shows it', nn(S.get('work/T1'))==22 and a.evaluate("document.querySelectorAll('#bdsvg [data-bd-n]').length")==22 and (S.get('propst/T1__'+dm) or {}).get('status')=='adopted', (nn(S.get('work/T1')),a.evaluate("document.querySelectorAll('#bdsvg [data-bd-n]').length"),S.get('propst/T1__'+dm)))
    ok('... and the member reads "adopted by the lead"', 'adopted by the lead' in band(m), band(m))
    a.evaluate("document.querySelector('[data-bd-view=\"props\"]').click()"); a.wait_for_timeout(900); R.sync(600)
    ok('... and the lead\'s list says Adopted', 'Adopted' in card(a,dm), card(a,dm))
    a.keyboard.press('Control+z') if False else None
    errs=[(s.name,x) for s in R.seats for x in s.errs]; ok('no page error on any machine', not errs, errs[:4])
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
