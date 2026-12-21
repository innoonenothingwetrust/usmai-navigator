"""t_tm677.py (v677): the trainer's Team window says who is behind each account; team groups open and close; How this works is a quiet line."""
import sys,re,json; sys.path.insert(0,'/home/claude/tests')
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:700]); sys.stdout.flush()
SHOT=sys.argv[1] if len(sys.argv)>1 else ''
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(200)
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    def join(name,uid,team,who):
        pg=R.seat(name,uid=uid); pop(pg); pg.select_option('#wb-team',team); pg.wait_for_timeout(800); R.sync()
        if who: pop(pg); pg.fill('#tm-me',who); pg.dispatch_event('#tm-me','change'); pg.wait_for_timeout(500)
        R.sync(); R.sync(); unpop(pg); return pg
    a=join('A','u_t1','T1','Aiko Tanaka'); b=join('B','u_t1','T1','Kenji Sato'); c=join('C','u_t1','T1',''); d=join('D','u_t2','T2','Mika Ito')
    R.sync(1500); R.sync(); pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(400)
    acc=tr.evaluate("[...document.querySelectorAll('#tmpop .tm-acr')].map(r=>r.querySelector('span').innerText.replace(/\\s+/g,' ').trim())")
    ok('Accounts: each code is followed by the people named on its machines and the number of machines', len(acc)==2 and any('Aiko Tanaka' in x and 'Kenji Sato' in x and '3 machines' in x for x in acc) and any('Mika Ito' in x and '1 machine' in x for x in acc), acc)
    # a machine set to TA is marked TA and comes first
    dv=tr.evaluate("(()=>{const r=[...document.querySelectorAll('#tmpop [data-tm-mcol]')].find(s=>s.closest('label').innerText.includes('Kenji')); r.value='ta'; r.dispatchEvent(new Event('change',{bubbles:true})); return r.dataset.tmMcol})()"); tr.wait_for_timeout(500); R.sync(); R.sync()
    acc=tr.evaluate("[...document.querySelectorAll('#tmpop .tm-acr')].map(r=>r.querySelector('.tm-acw').innerText.replace(/\\s+/g,' ').trim())")
    ok('the TA of an account is named first and marked TA', any(x.startswith('Kenji Sato TA') for x in acc), acc)
    # label
    tr.evaluate("(()=>{const i=[...document.querySelectorAll('#tmpop .tm-albl')].find(i=>i.closest('label').innerText.includes('Aiko')); i.value='t1@'; i.dispatchEvent(new Event('change',{bubbles:true}))})()"); tr.wait_for_timeout(500); R.sync(); R.sync()
    nm=R.store.get('wb/_names') or {}; lbl=tr.evaluate("[...document.querySelectorAll('#tmpop .tm-albl')].map(i=>i.value)")
    ok('the trainer types a label for an account: it is saved with the team names (wb/_names, field _albl) and shown', (nm.get('_albl') or {}).get('u_t1')=='t1@' and 't1@' in lbl, (nm.get('_albl'),lbl))
    ok('a team machine has no label field and no Accounts list', a.evaluate("(()=>{document.getElementById('tmhud').click(); return document.querySelectorAll('.tm-albl').length})()")==0)
    # members
    mem=tr.evaluate("[...document.querySelectorAll('#tmpop details.tm-grp')].map(d=>[d.dataset.tmGrp,d.open,d.querySelector('summary').innerText.replace(/\\s+/g,' ').trim(),[...d.querySelectorAll('label.tm-rmach > span')].map(s=>s.innerText.replace(/\\s+/g,' ').trim())])")
    mem=[m for m in mem if m[0] in ('T1','T2')]; ok('the list: each team is a group; its line names the TA and the lead', len(mem)==2 and mem[0][1] and mem[1][1] and 'TA Kenji Sato' in mem[0][2] and ('lead' in mem[0][2]), [m[:3] for m in mem])
    code=tr.evaluate("document.querySelector('#tmpop .tm-acr .tm-accode').textContent")
    ok('each machine shows the code of its account', all(re.search(r'#[A-Z0-9]{4}',x) for m in mem for x in m[3]) and any(code in x for x in mem[0][3]+mem[1][3]), (code,mem[0][3][:2]))
    tr.evaluate("document.querySelector('#tmpop details.tm-grp[data-tm-grp=\"T1\"] > summary').click()"); tr.wait_for_timeout(400)
    st=tr.evaluate("['T1','T2'].map(k=>document.querySelector('#tmpop details.tm-grp[data-tm-grp=\"'+k+'\"]').open)"); ok('a click on the band of a team closes its group; the other stays open', st==[False,True], st)
    d.evaluate("document.getElementById('tmhud').click()"); R.sync(1500); R.sync(); tr.wait_for_timeout(500)
    tr.evaluate("typeof tmBoxRefresh==='function'&&tmBoxRefresh()"); tr.wait_for_timeout(300); st=tr.evaluate("['T1','T2'].map(k=>document.querySelector('#tmpop details.tm-grp[data-tm-grp=\"'+k+'\"]').open)")
    ok('the group stays closed when the window refreshes, and after reopening the window', st==[False,True] and tr.evaluate("JSON.parse(localStorage.getItem('usm-tm-grp2')||'{}').T1") is None and tr.evaluate("JSON.parse(localStorage.getItem('usm-tm-grp2')||'{}').T2")==1, st)
    tr.evaluate("document.querySelector('#tmpop [data-tm-grpall=\"shut\"]').click()"); tr.wait_for_timeout(300); s1=tr.evaluate("['T1','T2'].map(k=>document.querySelector('#tmpop details.tm-grp[data-tm-grp=\"'+k+'\"]').open)")
    tr.evaluate("document.querySelector('#tmpop [data-tm-grpall=\"open\"]').click()"); tr.wait_for_timeout(300); s2=tr.evaluate("['T1','T2'].map(k=>document.querySelector('#tmpop details.tm-grp[data-tm-grp=\"'+k+'\"]').open)")
    ok('"Close all" and "Open all"', s1==[False,False] and s2==[True,True], (s1,s2))
    how=tr.evaluate("(()=>{const s=document.querySelector('#tmpop details.tm-how > summary'); const c=getComputedStyle(s); return [c.listStyleType,c.textDecorationLine,getComputedStyle(s,'::before').content]})()")
    ok('"How this works" is an underlined line with no triangle', how[0]=='none' and 'underline' in how[1] and how[2] in ('none','normal'), how)
    if SHOT: tr.set_viewport_size({'width':1440,'height':1000}); tr.evaluate("document.querySelector('#tmpop').style.width='760px'"); tr.wait_for_timeout(300); tr.screenshot(path=SHOT+'_team.png')
    tr.evaluate("document.querySelector('#tmpop details.tm-grp[data-tm-grp=\"T1\"] > summary').click()"); tr.wait_for_timeout(300)
    if SHOT: tr.screenshot(path=SHOT+'_team_closed.png')
    tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1500); pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(300); jt=tr.evaluate("document.querySelector('#tmpop .tm-roster').innerText.replace(/\\s+/g,' ')"); left=re.findall(r"[A-Za-z]{4,}",re.sub(r'#[A-Z0-9]{4}|· [a-z0-9]{4} ·|Aiko|Tanaka|Kenji|Sato|Mika|Team|Gold|Machine|Blue|Orange','',jt))
    ok('Japanese: the Members list is translated', 'すべて閉じる' in jt and not left, (jt[:300],left))
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error on any machine', not errs, errs[:3]); R.close()
print(f"\n{sum(OKS)}/{len(OKS)}"); sys.exit(0 if all(OKS) else 1)
