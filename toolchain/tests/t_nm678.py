"""t_nm678.py (v678): the name field flashes while empty; a team machine cannot close the Team window without a name."""
import sys,json,re; sys.path.insert(0,"/home/claude/tests")
import seats
seats.JS=seats.JS.replace("get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),","get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),delete:()=>{delete S[p];fire(p);try{window.__dbset(p,'null')}catch(e){};return Promise.resolve()},").replace("window.__dbrecv=(p,j)=>{S[p]=JSON.parse(j);fire(p)};","window.__dbrecv=(p,j)=>{const v=JSON.parse(j); if(v===null) delete S[p]; else S[p]=v; fire(p)};")
assert 'delete:()' in seats.JS and 'v===null' in seats.JS
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:500]); sys.stdout.flush()
SHOT=sys.argv[1] if len(sys.argv)>1 else ''
isopen=lambda pg: pg.evaluate("!!document.getElementById('tmpop')")
def pop(pg):
    if not isopen(pg): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
X=lambda pg: (pg.evaluate("document.querySelector('[data-tmpop-x]').click()"), pg.wait_for_timeout(300))
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); a=R.seat('A',uid='u_a',who='')
    pop(a); X(a); ok('before a team is chosen, the Team window closes as usual', not isopen(a))
    pop(a); a.select_option('#wb-team','T1'); a.wait_for_timeout(800); R.sync(); pop(a)
    ph=a.evaluate("(()=>{const f=document.getElementById('tm-me'); const c=getComputedStyle(f); return [f.placeholder,c.animationName,c.animationIterationCount]})()")
    ok('the empty name field says "Please type your name here" and flashes', ph==['Please type your name here','tmNeed','infinite'], ph)
    if SHOT: a.locator('#tmpop').screenshot(path=SHOT+'_need.png')
    X(a); s1=isopen(a); a.keyboard.press('Escape'); a.wait_for_timeout(300); s2=isopen(a); a.mouse.click(30,600); a.wait_for_timeout(300); s3=isopen(a); a.evaluate("document.getElementById('tmhud').click()"); a.wait_for_timeout(300); s4=isopen(a)
    ok('without a name the window stays open: the X, Esc, a click outside and the Team button do not close it', [s1,s2,s3,s4]==[True]*4, [s1,s2,s3,s4])
    msg=a.evaluate("document.body.innerText.includes('Please type your name before you close this window')"); foc=a.evaluate("document.activeElement && document.activeElement.id")
    ok('it says why, and the cursor is in the name field', msg and foc=='tm-me', (msg,foc))
    a.fill('#tm-me','Aiko Tanaka'); X(a); R.sync(); R.sync(600); seat=[v for k,v in R.store.items() if k.startswith('seat/T1__') and v]
    ok('with a name typed, the X closes the window and the name is saved, even without leaving the field first', not isopen(a) and any(x.get('who')=='Aiko Tanaka' for x in seat), (isopen(a),seat))
    pop(a); an=a.evaluate("getComputedStyle(document.getElementById('tm-me')).animationName"); X(a); ok('once named: no flashing, and the window closes', an=='none' and not isopen(a), an)
    pop(tr); tn=tr.evaluate("!!document.getElementById('tm-me')"); X(tr); ok('the trainer is never held', not isopen(tr), tn)
    # a TA view is not held
    b=R.seat('B',uid='u_b',who=''); pop(b); b.select_option('#wb-team','T2'); b.wait_for_timeout(800); R.sync(); dev=b.evaluate("localStorage.getItem('usm-dev')")
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(300); tr.evaluate("(d)=>{const r=document.querySelector('#tmpop [data-tm-mcol=\"'+d+'\"]'); r.value='ta'; r.dispatchEvent(new Event('change',{bubbles:true}))}",dev); tr.wait_for_timeout(500); R.sync(); R.sync(1000)
    pop(b); X(b); ok('a TA machine is not held', not isopen(b), b.evaluate("document.getElementById('tmhud').innerText"))
    c=R.seat('C',uid='u_c',who=''); pop(c); c.select_option('#wb-team','T3'); c.wait_for_timeout(800); R.sync(); c.evaluate("document.getElementById('langbtn').click()"); c.wait_for_timeout(1500); pop(c); jp=c.evaluate("document.getElementById('tm-me').placeholder"); X(c); jm=c.evaluate("document.body.innerText.includes('このウィンドウを閉じる前に、お名前を入力してください')")
    ok('Japanese: the field and the message', jp=='ここにお名前を入力してください' and jm and isopen(c), (jp,jm))
    # v678d: a machine that already has its team but no name gets the window by itself after a reload
    d=R.seat('D',uid='u_d',who=''); pop(d); d.select_option('#wb-team','T4'); d.wait_for_timeout(800); R.sync(); d.evaluate("document.getElementById('tmpop')?.remove()")
    d.reload(); d.wait_for_timeout(4500); R.reload() if False else None
    for k,v in list(R.store.items()): d.evaluate("(a)=>window.__dbrecv(a[0],a[1])",[k,json.dumps(v)])
    d.wait_for_timeout(1500); o1=isopen(d); X(d); o2=isopen(d)
    ok('a machine with a team and no name: after a reload the Team window opens by itself, and stays until the name is typed', o1 and o2, (o1,o2,d.evaluate("document.getElementById('tmhud').innerText")))
    d.fill('#tm-me','Dee'); X(d); d.reload(); d.wait_for_timeout(4500)
    for k,v in list(R.store.items()): d.evaluate("(a)=>window.__dbrecv(a[0],a[1])",[k,json.dumps(v)])
    d.wait_for_timeout(1500); ok('once named, the window does not open by itself any more', not isopen(d))
    tr.reload(); tr.wait_for_timeout(4500); ok('the trainer never gets the window by itself', not isopen(tr))
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error on any machine', not errs, errs[:3]); R.close()
print(f"\n{sum(OKS)}/{len(OKS)}"); sys.exit(0 if all(OKS) else 1)
