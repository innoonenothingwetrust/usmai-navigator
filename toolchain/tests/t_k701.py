"""t_k701.py (v701, Jacques 4 Dec 2026 15:25 "agree" to "list them": in the project the Issues list names two more cases that the
   Day 1 check already counted: no Digital System on the canvas, and a second Digital System).
   1. no Digital System: Day 1 7 of 8 AND the top Value Processes listed; "＋ Add a Digital System" puts one above them, composes
      them in it, to Issues 0 and 8 of 8; where it lands; Undo;
   2. the same with the processes at the top edge: the canvas gets room at the top;
   3. a second Digital System with nothing in it: listed; "Remove this Digital System";
   4. a second Digital System with a process in it: "Move its 1 Value Process into …", then "Remove this Digital System";
   5. which one is the root; an External Digital System is not a second one;
   6. over a family of models: Issues 0 goes with Day 1 8 of 8;
   7. Japanese; an example project;
   8. the Day 4 sheet counts them;
   9. free Build (the Build menu) is as before.
   usage: [NAV_HTML=/path/page.html] python3 t_k701.py      (on v700 the checks marked NEW fail)"""
import sys,json,re,copy; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
NOTIN='is not composed in a Digital System'
SECOND='is a second Digital System: the value model has one, at its root'
WHY_DS='The value model has one Digital System at its root, and every Value Process is composed in it.'
DO_NEW='place a Digital System and compose this process in it.'
DO_MOVE='keep one Digital System: move what is composed in it into the other one. If it is a provider outside your organisation, select it and tick External · third party on the right instead.'
DO_DEL='remove it: nothing is composed in it. If it is a provider outside your organisation, select it and tick External · third party on the right instead.'
NOISS='No issue in the value model: every parent has two or more children, every lowest process its asset and its operator, every asset its three components, every component its controller.'
def mk(nodes,edges,ext=()):
    m={"nodes":[dict(id=i,t=t,label=l,x=x,y=y) for i,t,l,x,y in nodes],"edges":[dict(id=100+k,f=f,t=t,n=n) for k,(f,t,n) in enumerate(edges)],"seq":500,"title":"","frozen":False,"vb":None}
    for n in m['nodes']:
        if n['id'] in ext: n['ext']=True
    return m
# ---- the complete model of t_k700 (Day 1 8 of 8): one Digital System (1), two Value Processes (2, 3), two sub-processes, two assets with their components, the people
FN=[(1,'DS','System',600,60),(2,'VPr','Process A',300,190),(3,'VPr','Process B',900,190),(4,'VPr.1','Sub A1',180,330),(5,'VPr.1','Sub A2',420,330),(6,'VA','Asset X',300,470),(7,'VA','Asset Y',900,330),
    (21,'VC','X code',150,600),(22,'VD','X data',300,600),(23,'VH','X hardware',450,600),(24,'VC','Y code',760,470),(25,'VD','Y data',900,470),(26,'VH','Y hardware',1040,470),
    (11,'VPe','Alice',60,250),(12,'VPe','Dan',1100,190),(14,'VPe','Bob',600,600),(15,'VPe','Carol',900,610)]
FE=[(1,2,'⊂'),(1,3,'⊂'),(2,4,'⊃'),(2,5,'⊃'),(6,4,'1.1'),(6,5,'1.1'),(7,3,'1.1'),(21,6,'1.1'),(22,6,'1.1'),(23,6,'1.1'),(24,7,'1.1'),(25,7,'1.1'),(26,7,'1.1'),
    (11,4,'1.2'),(11,5,'1.2'),(12,3,'1.2'),(14,21,'1.3'),(14,22,'1.3'),(14,23,'1.3'),(15,24,'1.3'),(15,25,'1.3'),(15,26,'1.3')]
N0=[n for n in FN if n[0]!=1]; E0=[e for e in FE if e[2]!='⊂']                       # no Digital System
NODS=mk(N0,E0)
UP=mk([(i,t,l,x,y-100) for i,t,l,x,y in N0],E0)                                      # the same, 100 higher: the processes at y 90
LOW=mk([(i,t,l,x,y+240) for i,t,l,x,y in N0],E0); LOW['vb']={'x':0,'y':0,'w':1200,'h':960}                      # the same, 240 lower on a taller canvas: room above the row
turn=lambda N_,dx=0:[(i,t,l,round(150+(y-190)*2.2)+dx,round(80+(x-60)*0.54)) for i,t,l,x,y in N_]                # the same drawing turned: the root at the left, the tree to the right
COL=mk(turn(N0),E0)                                                                                             # the two Value Processes in a column at x 150
COLROOM=mk(turn(N0,300),E0); COLROOM['vb']={'x':0,'y':0,'w':1500,'h':720}                                       # the same, 300 to the right on a wider canvas
TAKEN=mk([(i,t,l,x,y+240) for i,t,l,x,y in N0]+[(40,'VPe','Eve',600,270)],E0+[(40,3,'1.2')]); TAKEN['vb']={'x':0,'y':0,'w':1200,'h':960}   # a person stands where the Digital System would go
ONE=mk([n for n in N0 if n[0] not in (3,7,24,25,26,12,15)],[e for e in E0 if not ({e[0],e[1]}&{3,7,24,25,26,12,15})])   # one Value Process only (Process A and what is under it)
X2=(30,'DS','Legacy platform',1000,60)
TWO_EMPTY=mk(FN+[X2],FE)                                                            # a second Digital System with nothing in it
TWO_WITH=mk(FN+[X2],[e for e in FE if e!=(1,3,'⊂')]+[(30,3,'⊂')])                   # Process B composed in the second one
ROOT30=mk(FN+[X2],[e for e in FE if e[2]!='⊂']+[(30,2,'⊂'),(30,3,'⊂')])             # everything in the second one: the first is the extra
EXT=mk(FN+[(31,'DS','Cloud provider',1000,60)],FE+[(31,3,'1.1'),(15,31,'1.3')],ext=(31,))   # an External Digital System, linked as the rules ask (it enables a lowest process, a controller controls it)
def fam():
    drop=lambda ids:[n for n in FN if n[0] not in ids]; cut=lambda ids,more=():[e for e in FE if e[0] not in ids and e[1] not in ids and e not in more]
    Y=(24,25,26); X=(21,22,23)
    return [
     ('complete',FN,FE,0,'8/8'),
     ('one asset whole, its person on the asset',drop(Y),cut(Y)+[(15,7,'1.3')],1,'7/8'),
     ('one asset whole, nobody controls it',drop(Y),cut(Y),1,'7/8'),
     ('every asset whole, a person on each',drop(X+Y),cut(X+Y)+[(14,6,'1.3'),(15,7,'1.3')],2,'6/8'),
     ('one component missing',drop((23,)),cut((23,)),1,'7/8'),
     ('two components of one kind',FN+[(27,'VC','X code 2',150,700)],FE+[(27,6,'1.1'),(14,27,'1.3')],1,'7/8'),
     ('a component nobody controls',FN,[e for e in FE if e!=(15,25,'1.3')],1,'7/8'),
     ('a person on an asset that has its components',FN,FE+[(15,7,'1.3')],1,'7/8'),
     ('a person who operates and controls',FN,FE+[(11,21,'1.3')],1,'7/8'),
     ('a lowest process nobody operates',FN,[e for e in FE if e!=(12,3,'1.2')],1,'7/8'),
     ('a lowest process no asset enables',FN,[e for e in FE if e!=(6,5,'1.1')],1,'7/8'),
     ('a process with one sub-process',drop((5,)),cut((5,)),1,'7/8'),
     ('a Value Process outside the Digital System',FN,[e for e in FE if e!=(1,3,'⊂')],2,'7/8'),
     ('NEW · no Digital System',N0,E0,2,'7/8'),
     ('NEW · no Digital System and one Value Process only',[n for n in N0 if n[0] not in (3,7,24,25,26,12,15)],[e for e in E0 if not ({e[0],e[1]}&{3,7,24,25,26,12,15})],1,'6/8'),
     ('NEW · a second Digital System with nothing in it',FN+[X2],FE,1,'7/8'),
     ('NEW · two Digital Systems, one Value Process in each',FN+[X2],[e for e in FE if e!=(1,3,'⊂')]+[(30,3,'⊂')],3,'7/8'),
    ]
READ="""(()=>{const q=(s)=>[...document.querySelectorAll(s)].map(e=>e.textContent.replace(/\\s+/g,' ').trim());
  return {prog:q('.wk-day .wk-prog'), tab:q('[data-bd-ltab="issues"]')[0]||'', pill:q('#bd-isspill')[0]||'', lines:q('.bd-issl'), groups:q('.bd-issgt'), why:q('.bd-isswhy'), note:q('#bdissl .gm-note'),
          fix:q('.bd-issfix'), btn:[...document.querySelectorAll('[data-bd-issdo]')].map(e=>[e.getAttribute('data-bd-issdo'),e.textContent.trim()]), sel:[...document.querySelectorAll('[data-bd-issfix]')].map(e=>[...e.options].map(o=>o.textContent.trim())), panel:(document.getElementById('bdissl')||{}).innerText||'', chk:[...document.querySelectorAll('#wk-checks li')].map(e=>(e.classList.contains('no')?'✗ ':'✓ ')+e.textContent.replace(/[✓✗]/g,'').replace(/\\s+/g,' ').trim())}})()"""
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    def load(pg,m,lang=None):
        pg.evaluate("([m,l])=>{const o=JSON.parse(localStorage.getItem('usm-work')||'{}'); localStorage.setItem('usm-work',JSON.stringify(Object.assign(o,m))); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang',l||'en')}",[m,lang])
        R.reload(pg); work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('#bdsvg'): work(pg)
        return pg.evaluate(READ)
    st=lambda pg: pg.evaluate(READ)
    now=lambda pg: pg.evaluate("JSON.parse(localStorage.getItem('usm-work')||'{}')")
    def line(pg,rx):
        r=pg.evaluate("(rx)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(e){e.click(); return true} return false}",rx); pg.wait_for_timeout(550); return r
    def press(pg,sel):
        r=pg.evaluate("(s)=>{const e=document.querySelector(s); if(e){e.click(); return e.textContent.trim()} return null}",sel); pg.wait_for_timeout(650); return r
    def undo(pg): pg.evaluate("document.getElementById('vundo').click()"); pg.wait_for_timeout(800)
    selid=lambda pg: pg.evaluate("(()=>{const g=document.querySelector('g.bd-n.sel'); return g?g.getAttribute('data-bd-n'):''})()")
    near=lambda m:[(a['id'],b['id']) for a in m['nodes'] for b in m['nodes'] if a['id']<b['id'] and abs(a['x']-b['x'])<60 and abs(a['y']-b['y'])<60]
    n=lambda t: int((re.search(r'· (\d+)',t) or [0,-1])[1])
    red=lambda r:[c for c in r['chk'] if c.startswith('✗')]
    # ---- 1. no Digital System
    r=load(tr,NODS)
    ok('no Digital System on the canvas: Day 1 is 7 of 8, the red line is "A Digital System at the root (DS composed of VPr)"', r['prog'][:1]==['7/8'] and red(r)==['✗ A Digital System at the root (DS composed of VPr)'], (r['prog'],red(r)))
    ok('NEW · the Issues tab and the Issues button read "✗ Issues · 2" (v700: "✓ Issues · 0")', n(r['tab'])==2 and n(r['pill'])==2 and '✗' in r['tab'], (r['tab'],r['pill']))
    ok('NEW · group "In a Digital System · 2", one line per top Value Process: "VPr (Process A) is not composed in a Digital System"', r['groups']==['In a Digital System · 2'] and len(r['lines'])==2 and all(NOTIN in l for l in r['lines']) and any('Process A' in l for l in r['lines']) and any('Process B' in l for l in r['lines']), (r['groups'],r['lines']))
    ok('NEW · the rule under the group: one Digital System at the root, every Value Process composed in it', r['why']==[WHY_DS] and not r['note'], (r['why'],r['note']))
    line(tr,r'\(Process B\) '+NOTIN); r=st(tr)
    ok('NEW · the line opens "Do: place a Digital System and compose this process in it." with one button, "＋ Add a Digital System", and no list to choose from', len(r['fix'])==1 and DO_NEW in r['fix'][0] and r['btn']==[['newds|3|0','＋ Add a Digital System']] and not r['sel'], (r['fix'],r['btn'],r['sel']))
    t1=press(tr,'[data-bd-issdo="newds|3|0"]'); toast=tr.inner_text('#bd-toast'); r=st(tr); m=now(tr)
    ds=[x for x in m['nodes'] if x['t']=='DS']; comp=sorted(e['t'] for e in m['edges'] if e['n']=='⊂' and ds and e['f']==ds[0]['id'])
    ok('NEW · "＋ Add a Digital System": one Digital System is on the canvas and both Value Processes are composed in it; the message says so', t1=='＋ Add a Digital System' and len(ds)==1 and comp==[2,3] and 'Digital System added: 2 Value Processes composed in it. Name it on the right' in toast, (toast,ds,comp))
    ok('NEW · it stands above them, 160 up and half-way between them (600, 30); the row of canvas buttons lies over the top of the canvas, so the canvas first gets room at the top (240, as its +▲ button gives); no icon sits on another', ds and (ds[0]['x'],ds[0]['y'])==(600,30) and m.get('vb')=={'x':0,'y':-240,'w':1200,'h':960} and not near(m), (ds,m.get('vb')))
    ok('NEW · Issues · 0 with the tick, Day 1 is 8 of 8', n(r['tab'])==0 and '✓' in r['tab'] and r['prog'][:1]==['8/8'] and r['note']==['✓ '+NOISS], (r['tab'],r['prog'],r['note']))
    foc=tr.evaluate("(document.activeElement||{}).id||''")
    ok('… the new Digital System is selected and the cursor is in its name', foc=='bd-label' and selid(tr)==str(ds[0]['id']), (foc,selid(tr)))
    undo(tr); r=st(tr); m=now(tr)
    ok('Undo (the arrow at the top) takes it back: no Digital System, the canvas at its size, two lines again, 7 of 8', not [x for x in m['nodes'] if x['t']=='DS'] and not m.get('vb') and n(r['tab'])==2 and r['prog'][:1]==['7/8'], (r['tab'],r['prog'],m.get('vb')))
    # ---- 2. where it stands: a row at the top edge, a row with room above, a column (as the example projects are drawn), a column with room, a spot that is taken
    VB0={}   # the canvas area as it was after the click on the line (on a canvas wider than the window, going to an icon near an edge gives the view room there: as before) and before the button
    def add(m0,pid=2):
        r=load(tr,m0); line(tr,r'\(Process A\) '+NOTIN); VB0['v']=now(tr).get('vb'); press(tr,f'[data-bd-issdo="newds|{pid}|0"]'); r=st(tr); m=now(tr); return r,m,[x for x in m['nodes'] if x['t']=='DS']
    r,m,ds=add(UP)
    ok('NEW · the Value Processes 30 below the top edge: room at the top and the Digital System 160 above them (600, -70)', ds and (ds[0]['x'],ds[0]['y'])==(600,-70) and m.get('vb')=={'x':0,'y':-240,'w':1200,'h':960} and n(r['tab'])==0 and r['prog'][:1]==['8/8'] and not near(m), (ds,m.get('vb'),r['tab'],r['prog']))
    undo(tr); m=now(tr)
    ok('… Undo takes the Digital System and the room back', not [x for x in m['nodes'] if x['t']=='DS'] and not m.get('vb'), m.get('vb'))
    r,m,ds=add(LOW)
    ok('NEW · a row with room above it (240 or more to the top edge): the Digital System 160 above them (600, 270), the canvas keeps its size', ds and (ds[0]['x'],ds[0]['y'])==(600,270) and m.get('vb')==VB0['v']=={'x':0,'y':0,'w':1200,'h':960} and n(r['tab'])==0 and not near(m), (ds,m.get('vb'),VB0['v'],r['tab']))
    r,m,ds=add(COL)
    ok('NEW · the Value Processes in a column (the root at the left, as the example projects are drawn): the Digital System stands left of them, 200 out and half-way down (-50, 372); the canvas gets room at the left (300, as its ◀+ button gives)', ds and (ds[0]['x'],ds[0]['y'])==(-50,372) and m.get('vb')=={'x':-300,'y':0,'w':1500,'h':720} and n(r['tab'])==0 and r['prog'][:1]==['8/8'] and not near(m), (ds,m.get('vb'),r['tab'],r['prog']))
    comp=sorted(e['t'] for e in m['edges'] if e['n']=='⊂' and ds and e['f']==ds[0]['id'])
    ok('… and both Value Processes are composed in it', comp==[2,3], comp)
    undo(tr); m=now(tr)
    ok('… Undo takes the Digital System and the room back', not [x for x in m['nodes'] if x['t']=='DS'] and not m.get('vb'), m.get('vb'))
    r,m,ds=add(COLROOM)
    ok('NEW · a column with room at its left: the Digital System 200 left of them (250, 372), the canvas keeps its size', ds and (ds[0]['x'],ds[0]['y'])==(250,372) and m.get('vb')==VB0['v'] and n(r['tab'])==0 and not near(m), (ds,m.get('vb'),VB0['v'],r['tab']))
    r,m,ds=add(TAKEN)
    ok('NEW · something already stands on the spot (a person at 600, 270): the Digital System takes a free place beside it, no icon sits on another; Issues · 0', ds and (ds[0]['x'],ds[0]['y'])!=(600,270) and not near(m) and n(r['tab'])==0 and abs(ds[0]['x']-600)<=260 and abs(ds[0]['y']-270)<=260, (ds,near(m),r['tab']))
    r,m,ds=add(ONE)
    ok('NEW · one Value Process only: the Digital System stands 160 above it; one line is left, "DS is composed of only one Value Process" (the rule of two or more)', ds and (ds[0]['x'],ds[0]['y'])==(300,30) and n(r['tab'])==1 and any('is composed of only one Value Process' in l for l in r['lines']) and not near(m), (ds,r['tab'],r['lines']))
    # ---- 3. a second Digital System with nothing in it
    r=load(tr,TWO_EMPTY)
    ok('a second Digital System: Day 1 is 7 of 8, the red line is "2 Digital Systems · the root is one"', r['prog'][:1]==['7/8'] and red(r)==['✗ 2 Digital Systems · the root is one'], (r['prog'],red(r)))
    ok('NEW · "✗ Issues · 1": "DS (Legacy platform) is a second Digital System: the value model has one, at its root", under "In a Digital System · 1" with the rule', n(r['tab'])==1 and r['groups']==['In a Digital System · 1'] and len(r['lines'])==1 and 'Legacy platform' in r['lines'][0] and SECOND in r['lines'][0] and r['lines'][0].replace('✗','').strip().startswith('DS') and r['why']==[WHY_DS], (r['tab'],r['groups'],r['lines'],r['why']))
    line(tr,'Legacy platform'); r=st(tr)
    ok('NEW · the line opens "Do: remove it: nothing is composed in it. …" with the button "Remove this Digital System"; the sentence names the tick "External · third party" for a provider', len(r['fix'])==1 and DO_DEL in r['fix'][0] and r['btn']==[['dsdel|30|1','Remove this Digital System']], (r['fix'],r['btn']))
    press(tr,'[data-bd-issdo="dsdel|30|1"]'); toast=tr.inner_text('#bd-toast'); r=st(tr); m=now(tr)
    ok('NEW · "Remove this Digital System": it is gone, the root is selected, Issues · 0, 8 of 8', not [x for x in m['nodes'] if x['id']==30] and 'Digital System removed' in toast and n(r['tab'])==0 and r['prog'][:1]==['8/8'] and selid(tr)=='1', (toast,r['tab'],r['prog'],selid(tr)))
    undo(tr); r=st(tr); m=now(tr)
    ok('… Undo brings it back', [x for x in m['nodes'] if x['id']==30] and n(r['tab'])==1, r['tab'])
    # ---- 4. a second Digital System with a Value Process in it
    r=load(tr,TWO_WITH)
    ok('NEW · two Digital Systems with one Value Process each: 7 of 8; three lines: each is "composed of only one Value Process" (as before), and the second one "is a second Digital System" (the first placed is the root)', r['prog'][:1]==['7/8'] and n(r['tab'])==3 and sum('is composed of only one Value Process' in l for l in r['lines'])==2 and sum(SECOND in l and 'Legacy platform' in l for l in r['lines'])==1, (r['prog'],r['tab'],r['lines']))
    line(tr,'Legacy platform.*second Digital System'); r=st(tr)
    ok('NEW · its line opens "Do: keep one Digital System: move what is composed in it into the other one. …" with the button "Move its 1 Value Process into DS · System"', len(r['fix'])==1 and DO_MOVE in r['fix'][0] and r['btn']==[['dsmove|30|1','Move its 1 Value Process into DS · System']], (r['fix'],r['btn']))
    press(tr,'[data-bd-issdo="dsmove|30|1"]'); toast=tr.inner_text('#bd-toast'); r=st(tr); m=now(tr)
    ok('NEW · the button: Process B is composed in the root, nothing is left in the second one; one line left, and it now offers "Remove this Digital System"', sorted((e['f'],e['t']) for e in m['edges'] if e['n']=='⊂')==[(1,2),(1,3)] and '1 Value Process moved into System' in toast and n(r['tab'])==1 and SECOND in r['lines'][0] and r['btn']==[['dsdel|30|1','Remove this Digital System']], (toast,r['tab'],r['lines'],r['btn']))
    press(tr,'[data-bd-issdo="dsdel|30|1"]'); r=st(tr)
    ok('NEW · then "Remove this Digital System": Issues · 0, 8 of 8', n(r['tab'])==0 and r['prog'][:1]==['8/8'], (r['tab'],r['prog']))
    # ---- 5. which one is the root; an External Digital System
    r=load(tr,ROOT30)
    ok('NEW · everything composed in the second one placed: that one is the root, the empty first one is listed ("DS (System) is a second Digital System")', n(r['tab'])==1 and 'System)' in r['lines'][0] and 'Legacy' not in r['lines'][0] and SECOND in r['lines'][0], r['lines'])
    r=load(tr,EXT)
    ok('an External Digital System beside the Digital System is not a second one: 8 of 8, Issues · 0', r['prog'][:1]==['8/8'] and n(r['tab'])==0 and 'second Digital System' not in r['panel'], (r['prog'],r['tab'],r['lines']))
    # ---- 6. over the family
    tab=[]
    for name,N_,E_2,ni,prog in fam():
        r=load(tr,mk(N_,E_2)); tab.append((name,n(r['tab']),r['prog'][:1]))
        ok(f'{name}: Issues · {ni}, Day 1 {prog}', n(r['tab'])==ni and r['prog'][:1]==[prog], (r['tab'],r['prog'],r['lines'],red(r)))
    bad=[t for t in tab if (t[1]==0)!=(t[2]==['8/8'])]
    ok('over the 17 models: Issues · 0 exactly when Day 1 is 8 of 8', not bad, bad)
    # ---- 7. Japanese, and an example project
    r=load(tr,NODS,'ja'); line(tr,'Process A'); r=st(tr)
    ok('NEW · Japanese, no Digital System: two lines （name）はデジタルシステムの中に構成されていません, the rule in Japanese, the button ＋ デジタルシステムを追加', len(r['lines'])==2 and all('はデジタルシステムの中に構成されていません' in l for l in r['lines']) and r['why']==['価値モデルは根にデジタルシステムを1つ持ち、すべての価値プロセスがその中に構成されます。'] and [b[1] for b in r['btn']]==['＋ デジタルシステムを追加'] and 'Digital System' not in r['panel'], (r['lines'],r['why'],r['btn']))
    press(tr,'[data-bd-issdo="newds|2|0"]'); toast=tr.inner_text('#bd-toast')
    ok('NEW · Japanese: the message after the button', 'デジタルシステムを追加しました：価値プロセス 2 個をその中に構成しました' in toast, toast)
    r=load(tr,TWO_WITH,'ja'); line(tr,'Legacy platform.*2つ目'); r=st(tr)
    ok('NEW · Japanese, a second Digital System: the line, what to do and the button その価値プロセス 1 個を DS · System に移す', any('（Legacy platform）は2つ目のデジタルシステムです：価値モデルのデジタルシステムは根に1つだけです' in l for l in r['lines']) and r['fix'] and 'デジタルシステムは1つにします：' in r['fix'][0] and '「外部 · 第三者」' in r['fix'][0] and [b[1] for b in r['btn']]==['その価値プロセス 1 個を DS · System に移す'] and 'second Digital System' not in r['panel'] and 'keep one' not in r['panel'], (r['lines'],r['fix'],r['btn']))
    press(tr,'[data-bd-issdo="dsmove|30|1"]'); toast=tr.inner_text('#bd-toast'); r=st(tr)
    ok('NEW · Japanese: the message, then the button このデジタルシステムを削除 and its sentence', '価値プロセス 1 個を System に移しました' in toast and [b[1] for b in r['btn']]==['このデジタルシステムを削除'] and r['fix'] and '削除します：その中には何も構成されていません。' in r['fix'][0], (toast,r['btn'],r['fix']))
    press(tr,'[data-bd-issdo="dsdel|30|1"]'); toast=tr.inner_text('#bd-toast')
    ok('NEW · Japanese: the message after the removal', 'デジタルシステムを削除しました' in toast, toast)
    Y=(24,25,26); r=load(tr,mk([x for x in FN if x[0] not in Y],[e for e in FE if e[0] not in Y and e[1] not in Y]),'ja'); line(tr,'Asset Y'); r=st(tr)
    ok('NEW · Japanese, an asset with no component: the three buttons read ＋ 価値コードを追加, ＋ 価値データを追加, ＋ 価値ハードウェアを追加 (v700 wrote "＋ Value Code を追加")', [b[1] for b in r['btn']]==['＋ 価値コードを追加','＋ 価値データを追加','＋ 価値ハードウェアを追加'], r['btn'])
    press(tr,'[data-bd-issdo="cmp|7|VC"]'); toast=tr.inner_text('#bd-toast')
    ok('NEW · Japanese: the message after adding one reads 価値コードを Asset Y に追加しました', '価値コードを Asset Y に追加しました' in toast and 'Value Code' not in toast, toast)
    tr.evaluate("localStorage.setItem('usm-lang','en')"); r=load(tr,mk(FN,FE)); tr.select_option('[data-wkx="pick"]','bank|3'); tr.wait_for_timeout(2200); r=st(tr)
    ok('the example project (bank, Day 3): Day 1 8 of 8, Issues · 0', r['prog'][:1]==['8/8'] and n(r['tab'])==0 and r['note']==['✓ '+NOISS], (r['prog'],r['tab'],r['note']))
    tr.evaluate("localStorage.removeItem('usm-work-ex')")
    # ---- 9. free Build is as before
    OLDNOTE='No issue in the value model: every parent has two or more children, every lowest process its asset and its operator, every asset its controller.'
    def build(pg,m):
        pg.evaluate("(m)=>{localStorage.setItem('usm-build',JSON.stringify(m)); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang','en')}",m)
        R.reload(pg); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300); return pg.evaluate(READ)
    r=build(tr,NODS)
    ok('free Build, no Digital System: Issues · 0 as before (a picture may have none)', n(r['tab'])==0 and not r['lines'] and r['note']==['✓ '+OLDNOTE], (r['tab'],r['lines'],r['note']))
    r=build(tr,TWO_EMPTY)
    ok('free Build, two Digital Systems: Issues · 0 as before', n(r['tab'])==0 and 'second Digital System' not in r['panel'], (r['tab'],r['lines']))
    r=build(tr,mk(FN,[e for e in FE if e!=(1,3,'⊂')]))
    ok('free Build, a Value Process outside the Digital System that is there: listed as before, with the rule sentence as before and the list "Composed in"', any('Process B' in l and NOTIN in l for l in r['lines']) and 'Every Value Process is composed in the Digital System.' in r['why'], (r['lines'],r['why']))
    tr.evaluate("localStorage.removeItem('usm-build')")
    # ---- 8. the Day 4 sheet counts them
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    a=R.seat('A',uid='u_t1',who='Ben'); pick(a,'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",NODS); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200)
    b=R.seat('B',uid='u_t2',who='Chen'); pick(b,'T2'); b.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M1); R.reload(b); work(b); b.wait_for_timeout(1500); R.sync(1200)
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    b.evaluate("location.hash='#game-D4-P'"); b.wait_for_timeout(1500); b.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); b.wait_for_timeout(1300); b.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); b.wait_for_timeout(1200); R.sync(); b.wait_for_timeout(400)
    b.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); b.wait_for_timeout(1200); b.evaluate("document.querySelector('[data-rv-present]').click()"); b.wait_for_timeout(1600)
    sh=b.evaluate("(()=>{const e=document.querySelector('.rvs'); return e?e.innerText.replace(/\\s+/g,' ').trim():''})()"); mt=re.search(r'the tool finds (\d+) rule breaks on this canvas',sh)
    ok('NEW · the Day 4 sheet of a team that reviews a project with no Digital System reads "the tool finds 2 rule breaks on this canvas" (v700: 0)', bool(mt) and mt.group(1)=='2', sh[:300])
    errs=[(s.name,x) for s in R.seats for x in s.errs]; ok('no page error on any machine', not errs, errs[:4])
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
