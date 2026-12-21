"""t_k700.py (v700, Jacques 4 Dec 2026 12:07: 'Here we have a view in the left panel that there are no issues, and in my main panel at the
   top, it says I have 2 left ... the rule that you had to decompose your assets to its components. This is a little bug, right?').
   The Issues list applies the rule of 28 Nov (v681) as the Day 1 check does: every Value Asset has its three components; control is read
   on the components.
   1. his case (three Value Assets with no component, a person on each): Day 1 6 of 8 AND Issues 3, each asset listed with its three Add buttons;
   2. the fix path through the buttons of the list, to Issues 0 and Day 1 8 of 8; where the components land; Ctrl+Z;
   3. the kinds that did not change (one component missing, two of a kind, a component with nobody, a person on an asset that has its components);
   4. the rule holds over a family of models: Issues 0 goes with Day 1 8 of 8;
   5. the sentences, English and Japanese; an example project;
   6. the Day 4 sheet counts a whole asset as a rule break;
   7. free Build (the Build menu) is as before: an asset may be drawn whole there, and is then controlled itself.
   usage: [NAV_HTML=/path/page.html] python3 t_k700.py      (on v699 the checks marked NEW fail: that is the bug)"""
import sys,json,re,copy; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
NONE='has no components: it needs its code, its data and its hardware'
WHY_CMP='Every Value Asset has its three components: one Value Code, one Value Data and one Value Hardware. No asset stays whole, and none has two of a kind.'
WHY_CTL='Each code, data and hardware is controlled by a person (1.3): who configures and changes it. Control lands on the three components and not on the Value Asset: a person on the asset is an error. One person may control several components, and several people may control one. A person who controls does not also operate a process.'
NOISS='No issue in the value model: every parent has two or more children, every lowest process its asset and its operator, every asset its three components, every component its controller.'
OLD=['An asset with no components is controlled itself','Where an asset is decomposed, all three are there','every asset its controller.','Each lowest asset is controlled by a person']
def mk(nodes,edges): return {"nodes":[dict(id=i,t=t,label=l,x=x,y=y) for i,t,l,x,y in nodes],"edges":[dict(id=100+k,f=f,t=t,n=n) for k,(f,t,n) in enumerate(edges)],"seq":500,"title":"","frozen":False,"vb":None}
# ---- his case: three Value Assets with no component, a person on each (the usual tree on the default canvas: the assets are the lowest icons)
HN=[(1,'DS','Programme delivery',640,70),(2,'VPr','Systems engineering',360,210),(3,'VPr','Secure manufacturing',920,210),(4,'VPr.1','Design',220,370),(5,'VPr.1','Integration & test',500,370),
    (6,'VA','Engineering workbench',220,540),(7,'VA','Test range',500,540),(8,'VA','Production line',920,380),(11,'VPe','Design engineers',80,250),(12,'VPe','Test engineers',640,300),(13,'VPe','Line operators',1120,210),
    (14,'VPe','Tool administrators',80,620),(15,'VPe','Range administrators',660,620),(16,'VPe','Plant engineers',1120,470)]
HE=[(1,2,'⊂'),(1,3,'⊂'),(2,4,'⊃'),(2,5,'⊃'),(6,4,'1.1'),(7,5,'1.1'),(8,3,'1.1'),(11,4,'1.2'),(12,5,'1.2'),(13,3,'1.2')]
HC=[(14,6,'1.3'),(15,7,'1.3'),(16,8,'1.3')]
HIS=mk(HN,HE+HC); NOBODY=mk(HN,HE)
# ---- a complete model (Day 1 8 of 8), and one fault at a time
FN=[(1,'DS','System',600,60),(2,'VPr','Process A',300,190),(3,'VPr','Process B',900,190),(4,'VPr.1','Sub A1',180,330),(5,'VPr.1','Sub A2',420,330),(6,'VA','Asset X',300,470),(7,'VA','Asset Y',900,330),
    (21,'VC','X code',150,600),(22,'VD','X data',300,600),(23,'VH','X hardware',450,600),(24,'VC','Y code',760,470),(25,'VD','Y data',900,470),(26,'VH','Y hardware',1040,470),
    (11,'VPe','Alice',60,250),(12,'VPe','Dan',1100,190),(14,'VPe','Bob',600,600),(15,'VPe','Carol',900,610)]
FE=[(1,2,'⊂'),(1,3,'⊂'),(2,4,'⊃'),(2,5,'⊃'),(6,4,'1.1'),(6,5,'1.1'),(7,3,'1.1'),(21,6,'1.1'),(22,6,'1.1'),(23,6,'1.1'),(24,7,'1.1'),(25,7,'1.1'),(26,7,'1.1'),
    (11,4,'1.2'),(11,5,'1.2'),(12,3,'1.2'),(14,21,'1.3'),(14,22,'1.3'),(14,23,'1.3'),(15,24,'1.3'),(15,25,'1.3'),(15,26,'1.3')]
def fam():
    drop=lambda ids:[n for n in FN if n[0] not in ids]; cut=lambda ids,more=():[e for e in FE if e[0] not in ids and e[1] not in ids and e not in more]
    Y=(24,25,26); X=(21,22,23)
    return [
     ('complete',FN,FE,0,'8/8',''),
     ('one asset whole, its person on the asset',drop(Y),cut(Y)+[(15,7,'1.3')],1,'7/8',NONE),
     ('one asset whole, nobody controls it',drop(Y),cut(Y),1,'7/8',NONE),
     ('every asset whole, a person on each',drop(X+Y),cut(X+Y)+[(14,6,'1.3'),(15,7,'1.3')],2,'6/8',NONE),
     ('one component missing',drop((23,)),cut((23,)),1,'7/8','is decomposed but has no Value Hardware'),
     ('two components of one kind',FN+[(27,'VC','X code 2',150,700)],FE+[(27,6,'1.1'),(14,27,'1.3')],1,'7/8','has 2 Value Code components: exactly one of each'),
     ('a component nobody controls',FN,[e for e in FE if e!=(15,25,'1.3')],1,'7/8','is a component with no person controlling it'),
     ('a person on an asset that has its components',FN,FE+[(15,7,'1.3')],1,'7/8','cannot control it at the asset'),
     ('a person who operates and controls',FN,FE+[(11,21,'1.3')],1,'7/8','both operates a process and controls an asset'),
     ('a lowest process nobody operates',FN,[e for e in FE if e!=(12,3,'1.2')],1,'7/8','is a lowest process with no person operating it'),
     ('a lowest process no asset enables',FN,[e for e in FE if e!=(6,5,'1.1')],1,'7/8','is a lowest process with no Value Asset enabling it'),
     ('a process with one sub-process',drop((5,)),cut((5,)),1,'7/8','has only one sub-process'),
     ('a Value Process outside the Digital System',FN,[e for e in FE if e!=(1,3,'⊂')],2,'7/8','is not composed in a Digital System'),   # 2: the Digital System is then composed of one process only
    ]
READ="""(()=>{const q=(s)=>[...document.querySelectorAll(s)].map(e=>e.textContent.replace(/\\s+/g,' ').trim());
  return {prog:q('.wk-day .wk-prog'), tab:q('[data-bd-ltab="issues"]')[0]||'', pill:q('#bd-isspill')[0]||'', lines:q('.bd-issl'), groups:q('.bd-issgt'), why:q('.bd-isswhy'), note:q('#bdissl .gm-note'),
          fix:q('.bd-issfix'), btn:[...document.querySelectorAll('[data-bd-issdo]')].map(e=>[e.getAttribute('data-bd-issdo'),e.textContent.trim()]), legend:q('#bd-legend')[0]||'', panel:(document.getElementById('bdissl')||{}).innerText||'', chk:[...document.querySelectorAll('#wk-checks li')].map(e=>(e.classList.contains('no')?'✗ ':'✓ ')+e.textContent.replace(/[✓✗]/g,'').replace(/\\s+/g,' ').trim())}})()"""
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    def load(pg,m,lang=None):
        pg.evaluate("([m,l])=>{const o=JSON.parse(localStorage.getItem('usm-work')||'{}'); localStorage.setItem('usm-work',JSON.stringify(Object.assign(o,m))); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); if(l) localStorage.setItem('usm-lang',l)}",[m,lang])
        R.reload(pg); work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('#bdsvg'): work(pg)
        return pg.evaluate(READ)
    st=lambda pg: pg.evaluate(READ)
    now=lambda pg: pg.evaluate("JSON.parse(localStorage.getItem('usm-work')||'{}')")
    def line(pg,rx):
        r=pg.evaluate("(rx)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(e){e.click(); return true} return false}",rx); pg.wait_for_timeout(550); return r
    def press(pg,sel):
        r=pg.evaluate("(s)=>{const e=document.querySelector(s); if(e){e.click(); return e.textContent.trim()} return null}",sel); pg.wait_for_timeout(650); return r
    n=lambda t: int((re.search(r'· (\d+)',t) or [0,-1])[1])
    # ---- 1. his case
    r=load(tr,HIS)
    ok('his case (three Value Assets with no component, a person on each): Day 1 is 6 of 8, with the two lines of his screenshot in red', r['prog'][:1]==['6/8'] and [c for c in r['chk'] if c.startswith('✗')]==['✗ Every Value Asset has its three components, one of each (0 of 3)','✗ Every code, data and hardware controlled by a person (1.3)'], (r['prog'],r['chk']))
    ok('NEW · the Issues tab and the Issues button both read "✗ Issues · 3" (v699: "✓ Issues · 0")', n(r['tab'])==3 and n(r['pill'])==3 and '✗' in r['tab'] and '✓' not in r['tab'], (r['tab'],r['pill']))
    ok('NEW · the list has the group "Three components · 3" and one line per asset: "VA (name) has no components: it needs its code, its data and its hardware"', r['groups']==['Three components · 3'] and len(r['lines'])==3 and all(NONE in l for l in r['lines']) and all(any(a in l for l in r['lines']) for a in ('Engineering workbench','Test range','Production line')), (r['groups'],r['lines']))
    ok('NEW · the rule under the group is the rule of 28 Nov, and the sentence "No issue in the value model" is not shown', r['why']==[WHY_CMP] and not r['note'], (r['why'],r['note']))
    ok('NEW · the canvas legend counts them: "Solid ring: an issue · 3 listed under Issues"', '3 listed under Issues' in r['legend'], r['legend'])
    ok('none of the sentences of the old rule is in the panel', not [o for o in OLD if o in r['panel']], [o for o in OLD if o in r['panel']])
    # "Next issue" goes to the first of them and opens what to do
    press(tr,'[data-bd-act="iss-next"]'); r=st(tr)
    ok('NEW · "Next issue →" goes to the first asset and opens "Do: add the missing components; each then needs the person who controls it (1.3)." with the three buttons ＋ Add Value Code / Data / Hardware', len(r['fix'])==1 and 'add the missing components; each then needs the person who controls it (1.3).' in r['fix'][0] and [b[1] for b in r['btn']]==['＋ Add Value Code','＋ Add Value Data','＋ Add Value Hardware'] and [b[0] for b in r['btn']]==['cmp|6|VC','cmp|6|VD','cmp|6|VH'], (r['fix'],r['btn']))
    # ---- 2. the fix path
    t1=press(tr,'[data-bd-issdo="cmp|6|VC"]'); toast=tr.inner_text('#bd-toast'); r=st(tr); m=now(tr)
    ok('NEW · "＋ Add Value Code": a Value Code is on the canvas, linked to the asset by 1.1, selected to be named; the message says so', t1=='＋ Add Value Code' and 'Value Code added to Engineering workbench. Name it on the right' in toast and any(e['t']==6 and e['n']=='1.1' and [x for x in m['nodes'] if x['id']==e['f'] and x['t']=='VC'] for e in m['edges']), (toast,[(e['f'],e['t'],e['n']) for e in m['edges'] if e['id']>=500]))
    ok('… the asset\'s line now reads "is decomposed but has no Value Data and no Value Hardware"; its person on the asset is listed ("cannot control it at the asset"); the new Value Code is listed ("is a component with no person controlling it")', any('Engineering workbench' in l and 'is decomposed but has no Value Data and no Value Hardware' in l for l in r['lines']) and any('Tool administrators' in l and 'cannot control it at the asset' in l for l in r['lines']) and any(l.startswith('✗ VC') and 'is a component with no person controlling it' in l for l in r['lines']), r['lines'])
    # Undo takes the component back, and the room given to the canvas with it
    grew=(m.get('vb') or {}).get('h'); tr.evaluate("document.getElementById('vundo').click()"); tr.wait_for_timeout(800); r=st(tr); m=now(tr)
    ok('Undo (the arrow at the top; Ctrl+Z once the name field is left) takes the component back: three lines "has no components" again, no Value Code on the canvas, the canvas back to its size', grew==960 and n(r['tab'])==3 and all(NONE in l for l in r['lines']) and not [x for x in m['nodes'] if x['t']=='VC'] and not m.get('vb'), (grew,r['tab'],r['lines'],m.get('vb')))
    def fill(a,label):
        for t in ('VC','VD','VH'):
            if not tr.query_selector(f'[data-bd-issdo="cmp|{a}|{t}"]'): line(tr,re.escape('('+label+')')+r' (has no components|is decomposed but)')
            press(tr,f'[data-bd-issdo="cmp|{a}|{t}"]')
    fill(6,'Engineering workbench'); r=st(tr); m=now(tr); A={x['id']:x for x in m['nodes']}
    cs=sorted([(A[e['f']]['t'],round(A[e['f']]['x']-A[6]['x']),round(A[e['f']]['y']-A[6]['y'])) for e in m['edges'] if e['t']==6 and e['n']=='1.1' and A[e['f']]['t'] in ('VC','VD','VH')])
    ok('NEW · the three buttons one after the other: the asset has one Value Code, one Value Data, one Value Hardware; its line "Three components" is gone', [c[0] for c in cs]==['VC','VD','VH'] and not any('Engineering workbench' in l and ('has no components' in l or 'is decomposed but' in l) for l in r['lines']), (cs,r['lines']))
    ok('NEW · the asset sat at the bottom edge of the canvas: the canvas got room below (720 to 960 high) and the three components stand in a row under the asset (0, 150 and 300 to the right, 170 below)', (m.get('vb') or {}).get('h')==960 and cs==[('VC',0,170),('VD',150,170),('VH',300,170)], (m.get('vb'),cs))
    far=[(x['t'],x.get('label')) for x in m['nodes'] for y in m['nodes'] if x['id']<y['id'] and abs(x['x']-y['x'])<60 and abs(x['y']-y['y'])<60]
    ok('… no icon sits on another', not far, far)
    ok('… the list now asks for a controller of each of the three, and lists the person still on the asset: 2 + 1 + 3 = 6', n(r['tab'])==6 and sum('is a component with no person controlling it' in l for l in r['lines'])==3 and sum('cannot control it at the asset' in l for l in r['lines'])==1, (r['tab'],r['lines']))
    line(tr,'Tool administrators.*cannot control it at the asset'); r=st(tr)
    ok('the line of the person on the asset offers "Move the control to the components" and "Only remove the arrow"', [b[1] for b in r['btn']]==['Move the control to the components','Only remove the arrow'], r['btn'])
    press(tr,'[data-bd-issdo^="ctldown|6|"]'); toast=tr.inner_text('#bd-toast'); r=st(tr); m=now(tr); A={x['id']:x for x in m['nodes']}
    c6=sorted(A[e['t']]['t'] for e in m['edges'] if e['n']=='1.3' and e['f']==14)
    ok('"Move the control to the components": Tool administrators controls the three components, the arrow to the asset is gone, 2 issues left', 'Tool administrators now controls 3 components of Engineering workbench' in toast and c6==['VC','VD','VH'] and n(r['tab'])==2 and all(NONE in l for l in r['lines']), (toast,c6,r['tab'],r['lines']))
    for a,label,per in ((7,'Test range','Range administrators'),(8,'Production line','Plant engineers')):
        fill(a,label); line(tr,per+'.*cannot control it at the asset'); press(tr,f'[data-bd-issdo^="ctldown|{a}|"]')
    r=st(tr); m=now(tr); A={x['id']:x for x in m['nodes']}
    ok('NEW · the same for the two other assets: Issues · 0 with the tick, and Day 1 is 8 of 8', n(r['tab'])==0 and '✓' in r['tab'] and n(r['pill'])==0 and r['prog'][:1]==['8/8'], (r['tab'],r['prog'],r['lines']))
    ok('NEW · the sentence shown when there is no issue names the three components and the controller of each component', r['note']==['✓ '+NOISS], r['note'])
    rows={a:sorted([(A[e['f']]['t'],round(A[e['f']]['x']-A[a]['x']),round(A[e['f']]['y']-A[a]['y'])) for e in m['edges'] if e['t']==a and e['n']=='1.1' and A[e['f']]['t'] in ('VC','VD','VH')]) for a in (6,7,8)}
    far=[(x['t'],x.get('label'),y['t'],y.get('label')) for x in m['nodes'] for y in m['nodes'] if x['id']<y['id'] and abs(x['x']-y['x'])<60 and abs(x['y']-y['y'])<60]
    ok('… each asset has its three components below it, none more than 420 px away, no icon on another; the rows of the two assets away from the right edge are level', all(len(v)==3 and all(0<c[2]<=420 and abs(c[1])<=420 for c in v) for v in rows.values()) and all(len({c[2] for c in rows[a]})==1 for a in (6,7)) and not far, (rows,far))
    print('   rows (kind, right of the asset, below the asset):',rows)
    # ---- 3. the cases that did not change, and the old sentence that is gone
    r=load(tr,NOBODY)
    ok('NEW · three whole assets with nobody on them: three lines "has no components", and no line "has no person controlling it" (v699 listed that, and offered to link a person to the asset)', n(r['tab'])==3 and all(NONE in l for l in r['lines']) and not any('has no person controlling it' in l for l in r['lines']), r['lines'])
    F=fam(); tab=[]
    for name,N_,E_2,ni,prog,sent in F:
        r=load(tr,mk(N_,E_2)); tab.append((name,n(r['tab']),r['prog'][:1],[l for l in r['lines']]))
        ok(f'{name}: Issues · {ni}, Day 1 {prog}'+(f', the line "…{sent[:60]}"' if sent else ', the tick'), n(r['tab'])==ni and r['prog'][:1]==[prog] and (any(sent in l for l in r['lines']) if sent else ('✓' in r['tab'] and r['note']==['✓ '+NOISS])), (r['tab'],r['prog'],r['lines'],r['note']))
        if name=='a component nobody controls': ok('… the rule under "Controlled by a person (1.3)" is the rule of 28 Nov', r['why']==[WHY_CTL], r['why'])
        if name=='one component missing':
            line(tr,'is decomposed but has no'); r2=st(tr); ok('… one button only: ＋ Add Value Hardware', [b[1] for b in r2['btn']]==['＋ Add Value Hardware'], r2['btn'])
            m0=now(tr); press(tr,'[data-bd-issdo="cmp|6|VH"]'); m1=now(tr); B={x['id']:x for x in m1['nodes']}; nw=[x for x in m1['nodes'] if x['id']>=500]
            ok('… an asset that already has components: the new one is placed beside them (within 120 px of the place to their right) and the canvas keeps its size, as before', len(nw)==1 and abs(nw[0]['x']-450)<=120 and abs(nw[0]['y']-600)<=120 and m1.get('vb')==m0.get('vb'), ([(x['t'],x['x'],x['y']) for x in nw],m1.get('vb')))
    # ---- 4. over the family: no issue goes with every check green
    bad=[t for t in tab if (t[1]==0)!=(t[2]==['8/8'])]
    ok('NEW · over the 13 models: Issues · 0 exactly when Day 1 is 8 of 8', not bad, bad)
    # ---- 5. Japanese, and an example project
    r=load(tr,HIS,'ja')
    ok('NEW · Japanese: the three lines read （name）にはコンポーネントがありません：コード・データ・ハードウェアが必要です, the rule under the group is in Japanese, no English left of the new sentences', len(r['lines'])==3 and all('にはコンポーネントがありません：コード・データ・ハードウェアが必要です' in l for l in r['lines']) and r['why']==['すべての価値資産に3つのコンポーネントがあります：価値コード1つ、価値データ1つ、価値ハードウェア1つ。分離しないままの資産は認められません。同じ種類は1つだけです。'] and 'has no components' not in r['panel'] and 'No asset stays whole' not in r['panel'], (r['lines'],r['why']))
    r=load(tr,mk(FN,[e for e in FE if e!=(15,25,'1.3')]),'ja')
    ok('NEW · Japanese: the rule under 人がコントロールする（1.3） is the new one', r['why']==['各コード・データ・ハードウェアは人がコントロールします（1.3）：設定し変更する人です。コントロールは3つのコンポーネントに置き、価値資産には置きません。資産に人を結ぶのは誤りです。1人が複数のコンポーネントをコントロールでき、1つのコンポーネントを複数の人がコントロールすることもできます。コントロールする人は、プロセスを運用しません。'], r['why'])
    r=load(tr,mk(FN,FE),'ja')
    ok('NEW · Japanese: no issue: 価値モデルに課題はありません：… すべての資産に3つのコンポーネント、すべてのコンポーネントにコントロールする人が揃っています。', len(r['note'])==1 and 'すべての資産に3つのコンポーネント、すべてのコンポーネントにコントロールする人が揃っています。' in r['note'][0] and 'No issue' not in r['panel'], r['note'])
    tr.evaluate("localStorage.setItem('usm-lang','en')"); r=load(tr,mk(FN,FE)); tr.select_option('[data-wkx="pick"]','bank|3'); tr.wait_for_timeout(2200); r=st(tr)
    ok('the example project (bank, Day 3): Day 1 8 of 8, Issues · 0, the new sentence', r['prog'][:1]==['8/8'] and n(r['tab'])==0 and r['note']==['✓ '+NOISS], (r['prog'],r['tab'],r['note']))
    tr.evaluate("localStorage.removeItem('usm-work-ex')")
    # ---- 7. free Build is as before (no Day 1 check there; a picture at Level 1 or 2 draws an asset whole)
    OLDNOTE='No issue in the value model: every parent has two or more children, every lowest process its asset and its operator, every asset its controller.'
    OLDCTL='Each lowest asset is controlled by a person (1.3): who configures and changes it. An asset with no components is controlled itself.'
    def build(pg,m):
        pg.evaluate("(m)=>{localStorage.setItem('usm-build',JSON.stringify(m)); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang','en')}",m)
        R.reload(pg); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300); return pg.evaluate(READ)
    r=build(tr,HIS)
    ok('free Build, his-case model (whole assets, a person on each): Issues · 0 and the sentence as it was ("… every asset its controller."): an asset may be drawn whole there', n(r['tab'])==0 and r['note']==['✓ '+OLDNOTE] and not r['lines'], (r['tab'],r['note'],r['lines']))
    r=build(tr,NOBODY)
    ok('free Build, whole assets with nobody on them: three lines "has no person controlling it", as before, and the rule sentence as before', n(r['tab'])==3 and all('has no person controlling it' in l for l in r['lines']) and len(r['why'])==1 and r['why'][0].startswith(OLDCTL) and 'has no components' not in r['panel'], (r['tab'],r['lines'],r['why']))
    r=build(tr,mk([x for x in FN if x[0]!=23],[e for e in FE if 23 not in e[:2]]))
    ok('free Build, an asset with two of its three components: "is decomposed but has no Value Hardware", as before', any('is decomposed but has no Value Hardware' in l for l in r['lines']), r['lines'])
    tr.evaluate("localStorage.removeItem('usm-build')"); R.reload(tr); tr.evaluate("document.getElementById('m-build').click()"); tr.wait_for_timeout(1200)
    if tr.query_selector('[data-bd-act="ex-pick"]'): tr.evaluate("document.querySelector('[data-bd-act=\"ex-pick\"]').click()"); tr.wait_for_timeout(500)
    tr.select_option('#bd-ex','l2-ransomware'); tr.wait_for_timeout(1500); r=st(tr)
    ok('free Build, the default example (a Level 2 picture, its asset drawn whole): the asset is not asked for components', r['lines'] and 'has no components' not in r['panel'] and any('Customer database' in l and 'has no person controlling it' in l for l in r['lines']), r['lines'])
    # ---- 6. the Day 4 sheet: a whole asset is a rule break
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    a=R.seat('A',uid='u_t1',who='Ben'); pick(a,'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",HIS); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200)
    b=R.seat('B',uid='u_t2',who='Chen'); pick(b,'T2'); b.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M1); R.reload(b); work(b); b.wait_for_timeout(1500); R.sync(1200)
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    b.evaluate("location.hash='#game-D4-P'"); b.wait_for_timeout(1500); b.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); b.wait_for_timeout(1300); b.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); b.wait_for_timeout(1200); R.sync(); b.wait_for_timeout(400)
    b.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); b.wait_for_timeout(1200); b.evaluate("document.querySelector('[data-rv-present]').click()"); b.wait_for_timeout(1600)
    sh=b.evaluate("(()=>{const e=document.querySelector('.rvs'); return e?e.innerText.replace(/\\s+/g,' ').trim():''})()"); mt=re.search(r'the tool finds (\d+) rule breaks on this canvas',sh)
    ok('NEW · the Day 4 sheet of a team that reviews his-case model reads "the tool finds 3 rule breaks on this canvas" (v699: 0)', bool(mt) and mt.group(1)=='3', sh[:400])
    errs=[(s.name,x) for s in R.seats for x in s.errs]; ok('no page error on any machine', not errs, errs[:4])
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
