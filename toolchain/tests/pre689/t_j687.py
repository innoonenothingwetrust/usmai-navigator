"""t_j687.py (v687): the trainer makes an account a Judge in the Accounts list; the judge is listed at the top of the Team window;
   the judge's machines are in Judge view with no code and join no team (Jacques, 30 Nov 2026)."""
import sys,json; sys.path.insert(0,'/home/claude/tests')
import seats
from seats import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:600]); sys.stdout.flush()
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def opn(pg): pop(pg); pg.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); pg.wait_for_timeout(300)
def hud(pg): return pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")
def jline(pg): opn(pg); return pg.evaluate("(document.querySelector('#tmpop .tm-judges')||{}).innerText||''").replace('\n',' ')
def setacct(tr,uid,v):
    opn(tr); r=tr.evaluate("(a)=>{const s=document.querySelector('#tmpop select[data-tm-acct=\"'+a[0]+'\"]'); if(!s) return 'none'; if(![...s.options].some(o=>o.value===a[1])) return 'noopt'; s.value=a[1]; s.dispatchEvent(new Event('change',{bubbles:true})); return 'ok'}",[uid,v]); tr.wait_for_timeout(500); return r
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    opn(tr); tr.fill('[data-tm-pin]','9911'); tr.dispatch_event('[data-tm-pin]','change'); tr.wait_for_timeout(400); R.sync()
    a=R.seat('A',uid='u_a'); pop(a); a.select_option('#wb-team','T1'); a.wait_for_timeout(800); R.sync(); pop(a); a.fill('#tm-me','Ann'); a.dispatch_event('#tm-me','change'); a.wait_for_timeout(500); R.sync(); R.sync()
    y=R.seat('Y',uid='u_ypsilon'); y.wait_for_timeout(800); R.sync(); R.sync(1000)
    h0=hud(y); j0=jline(tr)
    ok('before: the unassigned account is asked to choose a team; the trainer sees the line Judges with none yet', 'Choose your team' in h0 and j0.startswith('Judges') and 'none yet' in j0, (h0,j0))
    w0=len(R.writes); r=setacct(tr,'u_ypsilon','judge'); R.sync(); R.sync(1000)
    nm=R.store.get('wb/_names') or {}; neww=sorted(set(pth for _,pth in R.writes[w0:]))
    ok('the Accounts list offers Judge; choosing it stores judge for that account in wb/_names._acct and writes nothing else', r=='ok' and (nm.get('_acct') or {}).get('u_ypsilon')=='judge' and neww==['wb/_names'], (r,nm.get('_acct'),neww))
    j1=jline(tr); top=tr.evaluate("(()=>{const j=document.querySelector('#tmpop .tm-judges'),g=document.querySelector('#tmpop .wb-tgrid'),l=document.querySelector('#tmpop .tm-leads'); return !!(j&&g&&l&&j.getBoundingClientRect().top<g.getBoundingClientRect().top&&j.getBoundingClientRect().top<l.getBoundingClientRect().top)})()")
    code=tr.evaluate("(()=>{const s=document.querySelector('#tmpop select[data-tm-acct=\"u_ypsilon\"]'); return s.closest('label').querySelector('.tm-accode').textContent})()")
    ok('the judge is listed at the top of the trainer’s Team window, above the teams and the leads, with the account mark', top and code in j1 and 'none yet' not in j1, (top,code,j1))
    row=tr.evaluate("(()=>{const s=document.querySelector('#tmpop select[data-tm-acct=\"u_ypsilon\"]'); return [s.value, s.closest('label').innerText.replace(/\\s+/g,' ')]})()")
    first=tr.evaluate("(()=>{const s=document.querySelector('#tmpop .tm-accts select[data-tm-acct]'); return s.getAttribute('data-tm-acct')})()")
    ok('the account row reads Judge, shows no machine count, and judges come first in the list', row[0]=='judge' and 'Judge · sees every team' in row[1] and 'machine' not in row[1] and first=='u_ypsilon', (row,first))
    h1=hud(y); y.evaluate("document.getElementById('m-games').click()"); y.wait_for_timeout(1500)
    jb=y.evaluate("!!document.querySelector('[data-gm-pick=BOARD]')"); ls=y.evaluate("localStorage.getItem('usm-judge')")
    ok('the judge’s machine: Team button reads Judge · all teams, the Judge board is offered, with no code typed', h1.startswith('Judge · all teams') and jb and ls is None, (h1,jb,ls))
    opn(y); st=y.evaluate("(()=>{const s=document.getElementById('wb-team'); return [s.disabled, !!document.querySelector('#tmpop [data-tm-judge=off]'), !!document.getElementById('tm-jcode'), document.getElementById('tmpop').innerText.includes('Set by the trainer')]})()")
    ok('the judge’s Team window: no team to choose, no Turn off, no code field, Set by the trainer', st==[True,False,False,True], st)
    tx=y.evaluate("document.getElementById('tmpop').innerText"); ok('the judge’s Team window does not ask to choose a team', 'Step 1' not in tx and 'join no team' in tx, tx[:300])
    t=y.evaluate("(()=>{const s=document.getElementById('wb-team'); s.disabled=false; s.value='T2'; s.dispatchEvent(new Event('change',{bubbles:true})); return localStorage.getItem('usm-build-team')})()")
    y.wait_for_timeout(600); R.sync(); seatsT2=[k for k in R.store if k.startswith('seat/T2__')]
    ok('a judge account cannot join a team even if the list is forced', not t and not seatsT2 and hud(y).startswith('Judge'), (t,seatsT2,hud(y)))
    R.reload(y); R.sync(1000); h2=hud(y)
    y2=R.seat('Y2',uid='u_ypsilon'); y2.wait_for_timeout(800); R.sync(); R.sync(1000); h3=hud(y2)
    ok('it holds after a reload, and a second machine of the same account is a judge too', h2.startswith('Judge · all teams') and h3.startswith('Judge · all teams'), (h2,h3))
    # a team account that had joined a team, then made judge: it leaves the team
    setacct(tr,'u_a','judge'); R.sync(); R.sync(1000); ha=hud(a); bt=a.evaluate("localStorage.getItem('usm-build-team')")
    ok('an account already on a team, set to Judge, leaves its team', ha.startswith('Judge · all teams') and not bt, (ha,bt))
    setacct(tr,'u_a','T1'); R.sync(); R.sync(1000); ha2=hud(a)
    ok('set back to a team, it is a team machine again', ha2.startswith('Team 1'), ha2)
    opn(tr); tr.evaluate("(()=>{const p=document.getElementById('tmpop'); p.querySelectorAll('details').forEach(d=>d.open=d.classList.contains('tm-accts')); p.scrollTop=0; (p.querySelector('.tm-judges')||p).scrollIntoView({block:'start'})})()"); tr.wait_for_timeout(400); tr.screenshot(path=OUT+'v687_trainer_judges.png')
    opn(y); y.screenshot(path=OUT+'v687_judge_machine.png')
    setacct(tr,'u_ypsilon',''); R.sync(); R.sync(1000); h4=hud(y); j2=jline(tr); y.evaluate("document.getElementById('m-games').click()"); y.wait_for_timeout(1200); jb2=y.evaluate("!!document.querySelector('[data-gm-pick=BOARD]')")
    ok('the trainer sets it back to Not assigned: the machine is no judge any more and the line is empty again', 'Choose your team' in h4 and not jb2 and 'none yet' in j2, (h4,jb2,j2))
    # Japanese
    setacct(tr,'u_ypsilon','judge'); R.sync(); R.sync(1000)
    for pg in (tr,y): pg.evaluate("localStorage.setItem('usm-lang','ja')"); R.reload(pg); pg.wait_for_timeout(1500)
    R.sync(); R.sync(1000); hj=hud(y); jj=jline(tr); tr.wait_for_timeout(600); jj=jline(tr)
    ok('Japanese: the Team button and the line read 審査員', hj.startswith('審査員 · 全チーム') and jj.startswith('審査員'), (hj,jj))
    errs=[e for s_ in R.seats for e in getattr(s_,'errs',[])]
    ok('no page error', not errs, errs[:3])
    R.close()
print(f'{sum(OKS)}/{len(OKS)}'); sys.exit(0 if all(OKS) else 1)
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
