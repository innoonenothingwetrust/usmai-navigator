"""t_t689.py (v689): the trainer's Team window as one list: closed groups, strip, columns, no pills, Make lead,
   and an open choice list is not thrown away when news arrives (Jacques, 30 Nov 2026)."""
import sys,json,re; sys.path.insert(0,'/home/claude/tests')
from seats import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:600]); sys.stdout.flush()
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(200)
def grp(pg,k,o=True): pg.evaluate("(a)=>{const d=document.querySelector('#tmpop details.tm-grp[data-tm-grp=\"'+a[0]+'\"]'); if(d&&d.open!==a[1]) d.querySelector('summary').click()}",[k,o]); pg.wait_for_timeout(300)
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000)
    def join(n,uid,t,who,col=None):
        pg=R.seat(n,uid=uid,who=''); pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(700); R.sync(); pop(pg)
        if who: pg.fill('#tm-me',who); pg.dispatch_event('#tm-me','change'); pg.wait_for_timeout(300)
        if col: pg.evaluate("(c)=>{const b=document.querySelector('[data-tm-col=\"'+c+'\"]'); b&&b.click()}",col); pg.wait_for_timeout(300)
        R.sync(); R.sync(); unpop(pg); return pg, pg.evaluate("localStorage.getItem('usm-dev')")
    a,da=join('a','u_t1','T1','Aiko Tanaka','gold'); b,db=join('b','u_t1','T1','Kenji Sato','red'); c,dc=join('c','u_t1','T1','Mika Ito',None); d,dd=join('d','u_t2','T2','Sora','blue')
    y=R.seat('Y',uid='u_ypsilon'); y.wait_for_timeout(500); R.sync(); R.sync(900)
    nm=dict(R.store.get('wb/_names') or {}); nm['_acct']={'u_t1':'T1','u_t2':'T2','u_ypsilon':'judge'}; nm['_albl']={'u_ypsilon':'Ypsilon'}; R.store['wb/_names']=nm
    for s_ in R.seats: s_.evaluate("(j)=>window.__dbrecv('wb/_names',j)",json.dumps(nm))
    R.store['lead/T2']={'team':'T2','dev':'','who':'','released':'2026-11-30T10:00:00Z'}
    for s_ in R.seats: s_.evaluate("(j)=>window.__dbrecv('lead/T2',j)",json.dumps(R.store['lead/T2']))
    R.sync(900); pop(tr)
    # --- one list, closed
    g=tr.evaluate("[...document.querySelectorAll('#tmpop .tm-roster details.tm-grp')].map(d=>[d.dataset.tmGrp,d.open])")
    ok('one list of ten groups: Judges, Team 1 to Team 8, Not assigned; all closed at first', [x[0] for x in g]==['_judges','T1','T2','T3','T4','T5','T6','T7','T8','_none'] and not any(x[1] for x in g), g)
    ok('the three old sections are gone', tr.evaluate("document.querySelectorAll('#tmpop details.tm-leads, #tmpop details.tm-accts, #tmpop details.tm-colsd').length")==0)
    st=tr.evaluate("(document.querySelector('#tmpop .tm-strip')||{}).innerText||''").replace('\n',' ')
    ok('the strip counts teams, machines, TAs and leads, and names the team with no lead', re.search(r'2\s+of 8 teams have a machine',st) and re.search(r'4\s+machines',st) and re.search(r'1\s+lead\b',st) and 'no lead:' in st and 'Team 2' in st, st)
    t1=tr.evaluate("document.querySelector('#tmpop details[data-tm-grp=\"T1\"] > summary').innerText.replace(/\\s+/g,' ')")
    t2=tr.evaluate("document.querySelector('#tmpop details[data-tm-grp=\"T2\"] > summary').innerText.replace(/\\s+/g,' ')")
    ok('a closed team is one line: name, machines, account mark, lead, last seen; a team with no lead says so', 'Team 1' in t1 and '3' in t1 and re.search(r'#[A-Z0-9]{4}',t1) and 'lead Aiko Tanaka' in t1 and 'today' in t1 and 'no lead' in t2, (t1,t2))
    wd=tr.evaluate("(()=>{const p=document.getElementById('tmpop'); return [Math.round(p.getBoundingClientRect().width), p.classList.contains('tm-wide')]})()"); ok('the trainer’s window opens wide', wd[0]>=1000 and wd[1], wd)
    # --- open: columns, no pills
    grp(tr,'T1'); grp(tr,'_judges')
    cols=tr.evaluate("""(()=>{const R=[...document.querySelectorAll('#tmpop details[data-tm-grp="T1"] .tm-rmach')]; const x=(r,s)=>Math.round(r.querySelector(s).getBoundingClientRect().left); return R.map(r=>[x(r,'.tm-c1'),x(r,'.tm-c2'),x(r,'.tm-c3'),x(r,'.tm-c4'),x(r,'.tm-c5'),x(r,'select'),Math.round(r.getBoundingClientRect().height)])})()""")
    ok('the three machine lines of Team 1 share the same columns (name, machine ID, account, last seen, role), one row each', len(cols)==3 and all(len(set(r[i] for r in cols))==1 for i in range(6)) and all(cols[0][i]<cols[0][i+1] for i in range(5)) and all(r[6]<45 for r in cols), cols)
    ja=tr.evaluate("""(()=>{const r=document.querySelector('#tmpop details[data-tm-grp="_judges"] .tm-racct'), m=document.querySelector('#tmpop details[data-tm-grp="T1"] .tm-rmach'); const x=(e)=>Math.round(e.getBoundingClientRect().left); return [x(r.querySelector('.tm-a4')),x(m.querySelector('.tm-c4')),x(r.querySelector('select')),x(m.querySelector('select'))]})()""")
    ok('an account line uses the same columns as a machine line (account mark and role list line up)', ja[0]==ja[1] and ja[2]==ja[3], ja)
    pill=tr.evaluate("""(()=>{const o=[]; document.querySelectorAll('#tmpop .tm-chip, #tmpop .tm-ldm, #tmpop .tm-acta').forEach(e=>{const c=getComputedStyle(e); o.push([e.textContent.trim(),c.backgroundColor,c.color,c.borderTopLeftRadius,c.paddingLeft])}); return o})()""")
    COL={'Gold':'rgb(255, 192, 0)','Red':'rgb(192, 0, 0)','Blue':'rgb(0, 0, 255)','Orange':'rgb(255, 153, 0)'}
    ok('no pill: machine labels and LEAD have no background, no rounded box, no padding; the label is written in its USM colour', len(pill)>=3 and all(x[1]=='rgba(0, 0, 0, 0)' and x[3]=='0px' and x[4]=='0px' for x in pill) and all(x[2]==COL[x[0].split()[0]] for x in pill if x[0].split()[0] in COL), pill)
    tr.screenshot(path=OUT+'v689_t_open.png')
    # --- Make lead
    L0=(R.store.get('lead/T1') or {}).get('dev'); n=tr.evaluate("document.querySelectorAll('#tmpop details[data-tm-grp=\"T1\"] [data-tm-mklead]').length")
    tr.evaluate("(d)=>document.querySelector('#tmpop [data-tm-mklead=\"T1__'+d+'\"]').click()",db); tr.wait_for_timeout(600); R.sync(); R.sync(900)
    L1=R.store.get('lead/T1') or {}; hb=b.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")
    ok('Make lead on a machine line: two links for three machines; one click makes that machine the lead (same record as before: lead/T1)', n==2 and L0==da and L1.get('dev')==db and L1.get('from')=='trainer' and 'lead' in hb, (n,L0,L1,hb))
    ok('no "Assign the lead…" list is left', tr.evaluate("document.querySelectorAll('[data-tm-assign]').length")==0)
    # --- an open choice list survives news from a team machine
    pop(tr); grp(tr,'T1')
    tr.evaluate("(d)=>{const s=document.querySelector('#tmpop [data-tm-mcol=\"'+d+'\"]'); s.__mark=1; s.focus()}",dc); tr.wait_for_timeout(200)
    pop(a); a.fill('#tm-me','Aiko T. renamed'); a.dispatch_event('#tm-me','change'); a.wait_for_timeout(400); R.sync(); R.sync(1200); tr.wait_for_timeout(600)
    keep=tr.evaluate("(d)=>{const s=document.querySelector('#tmpop [data-tm-mcol=\"'+d+'\"]'); return [!!(s&&s.__mark), document.activeElement===s, document.getElementById('tmpop').innerText.includes('Aiko T. renamed')]}",dc)
    ok('while a choice list has the focus, news from a team machine does not rebuild the window (the list stays as it is)', keep==[True,True,False], keep)
    tr.select_option('[data-tm-mcol="%s"]'%dc,'blue'); tr.wait_for_timeout(700); R.sync(); R.sync(900)
    after=tr.evaluate("(d)=>{const s=document.querySelector('#tmpop [data-tm-mcol=\"'+d+'\"]'); return [!!(s&&s.__mark), s?s.value:'', document.getElementById('tmpop').innerText.includes('Aiko T. renamed')]}",dc)
    ok('once chosen: the choice is saved, and the window catches up with the news that waited', after==[False,'blue',True] and ((R.store.get('wb/_names') or {}).get('_col') or {}).get(dc)=='blue', (after,(R.store.get('wb/_names') or {}).get('_col')))
    tr.evaluate("(d)=>{const s=document.querySelector('#tmpop [data-tm-mcol=\"'+d+'\"]'); s.__mark=1; s.focus()}",dc); tr.wait_for_timeout(150)
    a.fill('#tm-me','Aiko again'); a.dispatch_event('#tm-me','change'); a.wait_for_timeout(400); R.sync(); R.sync(900)
    h1=tr.evaluate("document.getElementById('tmpop').innerText.includes('Aiko again')"); tr.evaluate("document.activeElement.blur()"); tr.wait_for_timeout(500)
    h2=tr.evaluate("document.getElementById('tmpop').innerText.includes('Aiko again')")
    ok('clicking away without choosing also lets the window catch up', (h1,h2)==(False,True), (h1,h2))
    # --- groups remember
    unpop(tr); pop(tr); g=dict(tr.evaluate("[...document.querySelectorAll('#tmpop .tm-roster details.tm-grp')].map(d=>[d.dataset.tmGrp,d.open])"))
    ok('the groups I opened are still open when the window is opened again; the others stay closed', g['T1'] and g['_judges'] and not g['T2'] and not g['_none'], g)
    # --- black background and Japanese
    tr.evaluate("localStorage.setItem('usm-pae-explorer-theme','dark')"); R.reload(tr); pop(tr); tr.wait_for_timeout(400); tr.screenshot(path=OUT+'v689_t_black.png')
    tr.evaluate("localStorage.setItem('usm-pae-explorer-theme','light'); localStorage.setItem('usm-lang','ja')"); R.reload(tr); tr.wait_for_timeout(800); pop(tr); tr.wait_for_timeout(900)
    jt=tr.evaluate("document.querySelector('#tmpop .tm-roster').innerText.replace(/\\s+/g,' ')"); js=tr.evaluate("document.querySelector('#tmpop .tm-strip').innerText.replace(/\\s+/g,' ')")
    ok('Japanese: the list and the strip are translated', '審査員' in jt and 'チーム 1' in jt and 'リードにする' in jt and '未割り当て' in jt and 'リードなし' in js, (jt[:300],js))
    tr.screenshot(path=OUT+'v689_t_ja.png')
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error on any machine', not errs, errs[:3]); R.close()
print(f'{sum(OKS)}/{len(OKS)}'); sys.exit(0 if all(OKS) else 1)
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
