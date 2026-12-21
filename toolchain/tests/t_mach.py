"""t_mach.py (v667): machine names ("Team 8 Gold 1"), dates, forgetting a machine."""
import sys,re,json,datetime; sys.path.insert(0,'/home/claude/tests')
import seats
seats.JS=seats.JS.replace("get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),","get:()=>Promise.resolve({exists:!!S[p],data:()=>S[p]}),delete:()=>{delete S[p];fire(p);try{window.__dbset(p,'null')}catch(e){};return Promise.resolve()},").replace("window.__dbrecv=(p,j)=>{S[p]=JSON.parse(j);fire(p)};","window.__dbrecv=(p,j)=>{const v=JSON.parse(j); if(v===null) delete S[p]; else S[p]=v; fire(p)};")
assert 'delete:()' in seats.JS and 'v===null' in seats.JS
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:700]); sys.stdout.flush()
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
    return pg.evaluate("document.getElementById('tmpop').innerText")
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(200)
SHOT=sys.argv[1] if len(sys.argv)>1 else ''
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    S=[R.seat(n,uid='u_t8',who='') for n in 'ABCDE']; a,b,c,d,e=S   # v678: these machines get their names (or none) from the test itself; a,b,c,d,e=S
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    def clean():
        for k in [k for k,v in R.store.items() if v is None]: del R.store[k]
    pick(e,'T7'); 
    for s_ in S: pick(s_,'T8'); s_.wait_for_timeout(30)
    def name(pg,n): pop(pg); pg.fill('#tm-me',n); pg.evaluate("document.getElementById('tm-me').dispatchEvent(new Event('change',{bubbles:true}))"); pg.wait_for_timeout(300); R.sync()
    def colr(pg,k): pop(pg); pg.evaluate("document.querySelector('[data-tm-col=\"%s\"]').click()"%k); pg.wait_for_timeout(600); R.sync(); R.sync()
    name(a,'Kenji'); colr(a,'gold'); name(b,'Taro'); colr(b,'gold'); name(c,'Aoi'); colr(c,'red'); name(d,'Ren')
    for s_ in S: unpop(s_)
    clean(); st8={k:v for k,v in R.store.items() if k.startswith('seat/T8__')}
    ok('every machine records when it first joined (since), and keeps it', len(st8)==5 and all(v.get('since') for v in st8.values()), st8)
    mine=lambda pg: (pop(pg), pg.evaluate("(document.querySelector('#tmpop .tm-mine')||{}).innerText||''"))[1]
    ma,mb,mc,md,me_=[mine(x) for x in S]; [unpop(x) for x in S]
    ok('each machine reads its own name in its Team box: Gold 8-1, Gold 8-2, Red 8-1, Machine 8-n', (ma,mb,mc)==('This machine: Team 8 Gold 8-1','This machine: Team 8 Gold 8-2','This machine: Team 8 Red 8-1') and re.match(r'This machine: Team 8 Machine 8-[12]$',md) and re.match(r'This machine: Team 8 Machine 8-[12]$',me_) and md!=me_, (ma,mb,mc,md,me_))
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    rows=lambda: tr.evaluate("[...document.querySelectorAll('[data-tm-mcol]')].map(s=>[s.dataset.t, s.closest('label').querySelector('span').innerText.replace(/\\s+/g,' ')])")
    r=rows(); print('   rows:',r)
    t8=[x[1] for x in r if x[0]=='T8']
    ok('the trainer sees the five machines of Team 8 by name, in the order gold, red, no colour', len(t8)==5 and t8[0].startswith('Gold 8-1 LEAD · Kenji') and t8[1].startswith('Gold 8-2 · Taro') and t8[2].startswith('Red 8-1 · Aoi') and t8[3].startswith('Machine ') and t8[4].startswith('Machine '), t8)
    ok('each row says when the machine last opened the Navigator ("today hh:mm")', all(re.search(r'today \d\d:\d\d',x) for x in t8), t8)
    ok('the machine seen on two teams says so on both', any('also in Team 7' in x for x in t8) and any(x[0]=='T7' and 'also in Team 8' in x[1] for x in r), r)
    if SHOT: tr.evaluate("document.querySelector('#tmpop .tm-roster').scrollIntoView({block:'start'})"); tr.wait_for_timeout(300); tr.screenshot(path=SHOT+'_members.png')
    # the trainer's colour wins and renumbers
    ddev=[v['dev'] for v in st8.values() if v.get('who')=='Ren'][0]
    tr.select_option('[data-tm-mcol="%s"]'%ddev,'red'); tr.wait_for_timeout(700); R.sync(); R.sync()
    t8=[x[1] for x in rows() if x[0]=='T8']; ok('the trainer sets Ren to Red: Ren becomes Red 2 (Aoi joined first and stays Red 1)', any(x.startswith('Red 8-1 · Aoi') for x in t8) and any(x.startswith('Red 8-2 · Ren') for x in t8), t8)
    m=mine(d); unpop(d); ok('Ren\'s own Team box follows: Team 8 Red 2', m=='This machine: Team 8 Red 8-2', m)
    ok('the panel of the trainer stayed open on Members', tr.evaluate("!!document.querySelector('#tmpop .tm-roster details.tm-grp[open]')"), '')
    # reload keeps the number
    R.reload(b); m=mine(b); unpop(b); ok('after a reload Taro is still Gold 2', m=='This machine: Team 8 Gold 8-2', m)
    # forget one
    fg=tr.evaluate("[...document.querySelectorAll('[data-tm-fgall]')].map(b=>b.innerText)"); ok('the trainer is offered to forget the machines with no name and no colour: 1 (E on Team 8; on Team 7 E is the lead and is kept)', fg==['Forget the 1 machine with no name and no color'], fg)
    cdev=[v['dev'] for v in st8.values() if v.get('who')=='Aoi'][0]
    c.close(); R.seats.remove(c)
    tr.evaluate("document.querySelector('[data-tm-fg=\"T8__%s\"]').click()"%cdev); tr.wait_for_timeout(700); R.sync(); R.sync(); clean()
    t8=[x[1] for x in rows() if x[0]=='T8']; ok('Forget on Aoi (machine closed): the record is gone and Ren is now Red 1', ('seat/T8__'+cdev) not in R.store and len(t8)==4 and any(x.startswith('Red 8-1 · Ren') for x in t8), (t8,[k for k in R.store if k.startswith('seat/')]))
    # forget all needs two clicks
    tr.evaluate("document.querySelector('[data-tm-fgall]').click()"); tr.wait_for_timeout(400); clean()
    n1=len([k for k in R.store if k.startswith('seat/T')]); lab=tr.evaluate("document.querySelector('[data-tm-fgall]').innerText")
    ok('the first click removes nothing and asks to click again', n1==5 and lab=='Click again to forget 1 machine', (n1,lab))
    e.close(); R.seats.remove(e)
    tr.evaluate("document.querySelector('[data-tm-fgall]').click()"); tr.wait_for_timeout(800); R.sync(); R.sync(); clean()
    left=sorted(v.get('who','') for k,v in R.store.items() if k.startswith('seat/T')); ok('the second click removes the unnamed record of Team 8 and nothing else (the lead of Team 7 stays)', left==['','Kenji','Ren','Taro'] and not tr.evaluate("!!document.querySelector('[data-tm-fgall]')"), left)
    ok('names, colours and the code of the trainer are untouched', (R.store.get('wb/_names') or {}).get('_col')=={ddev:'red'}, R.store.get('wb/_names'))
    # a forgotten machine that is still open comes back by itself
    ldev=(R.store.get('lead/T8') or {}).get('dev'); nb=tr.evaluate("[!!document.querySelector('[data-tm-fg=\"T8__%s\"]'), document.querySelectorAll('[data-tm-fg^=\"T8__\"]').length]"%ldev); ok('the lead of the team has no Forget button; the two others have', ldev and nb==[False,2], (ldev,nb))
    a,nm,lab=[(x,n,l) for x,n,l in ((S[0],'Kenji','Gold 8-1'),(b,'Taro','Gold 8-2')) if [v['dev'] for v in st8.values() if v.get('who')==n][0]!=ldev][0]; adev=[v['dev'] for v in st8.values() if v.get('who')==nm][0]
    tr.evaluate("document.querySelector('[data-tm-fg=\"T8__%s\"]').click()"%adev); tr.wait_for_timeout(700); R.sync(); clean(); gone=('seat/T8__'+adev) not in R.store
    R.reload(a); clean(); ok('a machine forgotten by mistake comes back the next time it opens the page, under the same name', gone and (R.store.get('seat/T8__'+adev) or {}).get('who')==nm and mine(a)=='This machine: Team 8 '+lab, (gone,R.store.get('seat/T8__'+adev)))
    unpop(a)
    # the lead cannot be forgotten
    acc=tr.evaluate("[...document.querySelectorAll('#tmpop [data-tm-acct]')].map(s=>s.closest('label').querySelector('span').textContent.replace(/\\s+/g,' '))"); print('   accounts:',acc)
    ok('the Accounts list gives the day with the time', len(acc)>=1 and all(re.search(r'today \d\d:\d\d',x) for x in acc), acc)
    now=datetime.datetime.now(); y=(now-datetime.timedelta(days=1)).astimezone().isoformat(); o=datetime.datetime(2026,11,3,10,10).astimezone().isoformat()
    for dev,at in (('yyyy0001',y),('oooo0002',o)): tr.evaluate("([p,j])=>window.__dbrecv(p,j)",['seat/T3__'+dev,json.dumps({'team':'T3','dev':dev,'who':'','uid':'u_t3','col':'','at':at})])
    tr.wait_for_timeout(600); t3=[x[1] for x in rows() if x[0]=='T3']; print('   T3:',t3)
    ok('yesterday and older days are written out', len(t3)==2 and any(re.search(r'yesterday \d\d:\d\d',x) for x in t3) and any('3 Nov 10:10' in x for x in t3), t3)
    # Japanese
    unpop(tr); tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1500)
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(600)
    ja=tr.evaluate("document.querySelector('#tmpop .tm-roster').innerText"); print('   ja:',ja[:400].replace('\n',' | '))
    ok('in Japanese the names, the day and Forget are translated', 'ゴールド 8-1' in ja and '今日' in ja and '昨日' in ja and '11月3日' in ja and '削除' in ja and 'マシン 3-1' in ja and 'Gold 8-1' not in ja and 'today' not in ja, ja[:500])
    for s_ in R.seats: ok('no page error on '+s_.name, not s_.errs, s_.errs)
    if SHOT: pop(a); a.wait_for_timeout(300); a.screenshot(path=SHOT+'_box.png')
    R.close()
print(sum(OKS),'of',len(OKS),'pass')
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
