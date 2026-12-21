"""t_mg678.py (v678): the same person on a new browser: the trainer replaces the old machine in one click."""
import sys,json,re; sys.path.insert(0,'/home/claude/tests')
import seats
seats.JS=seats.JS.replace("get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),","get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),delete:()=>{delete S[p];fire(p);try{window.__dbset(p,'null')}catch(e){};return Promise.resolve()},").replace("window.__dbrecv=(p,j)=>{S[p]=JSON.parse(j);fire(p)};","window.__dbrecv=(p,j)=>{const v=JSON.parse(j); if(v===null) delete S[p]; else S[p]=v; fire(p)};")
assert 'delete:()' in seats.JS and 'v===null' in seats.JS
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:600]); sys.stdout.flush()
SHOT=sys.argv[1] if len(sys.argv)>1 else ''
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def opn(pg): pop(pg); pg.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); pg.wait_for_timeout(300)
def hud(pg): return pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    def join(n,uid,who,team='T1'):
        pg=R.seat(n,uid=uid); pop(pg); pg.select_option('#wb-team',team); pg.wait_for_timeout(800); R.sync(); pop(pg); pg.fill('#tm-me',who); pg.dispatch_event('#tm-me','change'); pg.wait_for_timeout(500); R.sync(); R.sync(); return pg, pg.evaluate("localStorage.getItem('usm-dev')")
    def setcol(dev,v):
        opn(tr); tr.evaluate("(a)=>{const r=document.querySelector('#tmpop [data-tm-mcol=\"'+a[0]+'\"]'); r.value=a[1]; r.dispatchEvent(new Event('change',{bubbles:true}))}",[dev,v]); tr.wait_for_timeout(500); R.sync(); R.sync(800)
    def recv(path):
        for s_ in R.seats: s_.evaluate("(a)=>window.__dbrecv(a[0],a[1])",[path,json.dumps(R.store[path])])
    btns=lambda: (opn(tr), tr.evaluate("[...document.querySelectorAll('#tmpop [data-tm-mg]')].map(b=>b.getAttribute('data-tm-mg'))"))[1]
    rows=lambda: (opn(tr), tr.evaluate("[...document.querySelectorAll('#tmpop details.tm-grp[data-tm-grp=\"T1\"] .tm-ac > span')].map(s=>s.innerText.replace(/\\s+/g,' ').trim())"))[1]
    def old(team,dev,who,uid,mins=180):
        import datetime; at=(datetime.datetime.utcnow()-datetime.timedelta(minutes=mins)).strftime('%Y-%m-%dT%H:%M:%S.000Z')
        R.store['seat/%s__%s'%(team,dev)]={'team':team,'dev':dev,'who':who,'uid':uid,'col':'','at':at,'since':at}; recv('seat/%s__%s'%(team,dev))
    da='old1aaaa'; old('T1',da,'Aiko Tanaka','u_t1'); old('T1','othr2bbb','Aiko Tanaka','u_other'); c,dc=join('C','u_t1','Kenji Sato'); R.sync(1200)
    setcol(da,'gold'); R.store['lead/T1']={'team':'T1','dev':da,'who':'Aiko Tanaka','since':'2026-11-27T08:00:00Z'}; recv('lead/T1'); tr.wait_for_timeout(400)
    ok('no offer while every person has one machine (same name on another account does not count; another name on the same account does not count)', btns()==[], btns())
    a2,da2=join('A2','u_t1','  aiko   TANAKA '); R.sync(1500); b=btns()
    ok('the same account and the same name on a new browser: the offer shows on the NEW machine only', b==['T1__'+da2], (b,da,da2))
    if SHOT: tr.set_viewport_size({'width':1440,'height':1000}); opn(tr); tr.evaluate("document.querySelector('#tmpop').style.width='1000px'"); tr.evaluate("document.querySelectorAll('#tmpop details.tm-leads, #tmpop details.tm-accts, #tmpop details.tm-how').forEach(d=>d.open=false)"); tr.evaluate("document.querySelector('#tmpop details.tm-colsd').scrollIntoView({block:'start'})"); tr.wait_for_timeout(400); tr.locator('#tmpop details.tm-colsd').screenshot(path=SHOT+'_offer.png')
    r0=rows(); tr.evaluate("document.querySelector('#tmpop [data-tm-mg]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync(1200); r1=rows(); nm=R.store.get('wb/_names') or {}; L=R.store.get('lead/T1') or {}
    ok('one click: the old machine leaves the list', len(r0)==4 and len(r1)==3 and not any(da[:4] in x for x in r1) and not R.store.get('seat/T1__'+da), (r0,r1))
    ok('the colour moves to the new machine', (nm.get('_col') or {}).get(da2)=='gold' and da not in (nm.get('_col') or {}), nm.get('_col'))
    ok('the lead moves to the new machine', L.get('dev')==da2 and any('lead' in x.lower() and da2[:4] in x for x in r1), (L,r1))
    h=hud(a2); ok('the new machine shows itself as the lead of its team', 'lead' in h and 'no lead' not in h, h)
    ok('the offer is gone afterwards; the other machines are untouched', btns()==[] and any('Kenji Sato' in x for x in r1) and any('othr' in x for x in r1), r1)
    if SHOT: tr.evaluate("document.querySelectorAll('#tmpop details.tm-leads, #tmpop details.tm-accts, #tmpop details.tm-how').forEach(d=>d.open=false)"); tr.wait_for_timeout(300); tr.locator('#tmpop details.tm-colsd').screenshot(path=SHOT+'_after.png')
    k,dk=join('K','u_t1','kenji sato'); R.sync(1200)
    ok('two laptops that are both open with the same name: no offer (the older one must have been silent for 2 minutes)', btns()==[], btns())
    # a TA on a new browser keeps the TA setting
    de='oldta3cc'; old('T2',de,'Mika Ito','u_t3'); setcol(de,'ta'); e2,de2=join('E2','u_t3','Mika Ito','T2'); R.sync(1200)
    b=btns(); tr.evaluate("(d)=>document.querySelector('#tmpop [data-tm-mg=\"T2__'+d+'\"]')?.click()",de2); tr.wait_for_timeout(900); R.sync(); R.sync(1200); nm=R.store.get('wb/_names') or {}; h=hud(e2)
    ok('a TA who changed browser: the TA setting moves too, and the new laptop goes read-only', b==['T2__'+de2] and (nm.get('_col') or {}).get(de2)=='ta' and de not in (nm.get('_col') or {}) and h.startswith('TA ·'), (b,nm.get('_col'),nm.get('_tat'),h))
    ok('a team machine has no such button', a2.evaluate("(()=>{document.getElementById('tmhud').click(); return document.querySelectorAll('[data-tm-mg]').length})()")==0)
    # Japanese
    old('T1','jp77dddd','Kenji Sato','u_t1'); tr.wait_for_timeout(500)
    tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1500); opn(tr); jt=tr.evaluate("(document.querySelector('#tmpop [data-tm-mg]')||{}).textContent||''")
    ok('Japanese: the button is translated', jt=='同じ人 · 古いマシンを置き換える', jt)
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error on any machine', not errs, errs[:3]); R.close()
print(f"\n{sum(OKS)}/{len(OKS)}"); sys.exit(0 if all(OKS) else 1)
