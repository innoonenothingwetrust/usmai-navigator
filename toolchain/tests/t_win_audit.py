"""t_win_audit.py (30 Nov 2026): safety review of the winner calculation. Read-only on the page.
   Part A: random courses, the scoreboard against an independent calculation.  Part B: edge cases, what the tool shows."""
import sys, random, json; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OKS=[]; NOTES=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:700]); sys.stdout.flush()
def note(n,i): NOTES.append((n,i)); print('NOTE',n,'::',str(i)[:500]); sys.stdout.flush()
G=['E%d'%i for i in range(1,12)]
def r1(x): 
    import math
    return math.floor(x*10+0.5)/10          # JS Math.round(x*10)/10 for x >= 0
def fmt(x): return ('%g'%x)
def expect(docs):
    S={}; RV=[]; MV=[]
    for k,v in docs.items():
        if k.startswith('scores/') and isinstance(v.get('score'),int) and not isinstance(v.get('score'),bool) and 0<=v['score']<=5 and v.get('team') and v.get('game'): S.setdefault((v['game'],v['team']),v['score'])
        if k.startswith('reviews/') and v.get('to'): RV.append(v)
        if k.startswith('mvp/') and v.get('name') and isinstance(v.get('pts'),(int,float)) and v.get('act'): MV.append(v)
    E={}
    for t in TEAMS:
        v=[S.get((g,t)) for g in G]; tot=sum(x for x in v if x is not None)
        L=[d['total'] for d in RV if d['game']=='D4-P' and d['to']==t]; peer=r1(sum(L)/len(L)) if L else None
        E[t]={'v':v,'tot':tot,'peer':peer,'top':peer or 0,'rv':len([d for d in RV if d['from']==t and d['game']!='D4-P-SHOW']),'mv':sum(d['pts'] for d in MV if d['team']==t and not d.get('void'))}
    ppl={}
    for d in MV:
        if d.get('void'): continue
        k=d['team']+'|'+d['name'].strip().lower(); ppl.setdefault(k,{'team':d['team'],'name':d['name'],'pts':0}); ppl[k]['pts']+=d['pts']
    return E,ppl
def name(t): return 'Team '+t[1:]
def check(b,docs,tag):
    E,ppl=expect(docs); h=b['team']['h']; bad=[]
    rows={r[0]:r for r in b['team']['r']}
    for t in TEAMS:
        r=rows.get(name(t)); e=E[t]
        if not r: bad.append((t,'no row')); continue
        for i,g in enumerate(G):
            want='·' if e['v'][i] is None else fmt(e['v'][i])
            if r[h.index(g)]!=want: bad.append((t,g,r[h.index(g)],want))
        if r[h.index('Running')]!=fmt(e['tot']): bad.append((t,'Running',r[h.index('Running')],e['tot']))
        wp='·' if e['peer'] is None else fmt(e['peer'])
        if r[h.index('D4-P')]!=wp: bad.append((t,'D4-P',r[h.index('D4-P')],wp))
        wt=fmt(e['top']) if e['top'] else ''
        if r[h.index('Top Protector')]!=wt: bad.append((t,'Top',r[h.index('Top Protector')],wt))
        if r[h.index('Reviews sent')]!=(str(e['rv']) if e['rv'] else ''): bad.append((t,'rv',r[h.index('Reviews sent')],e['rv']))
        if r[h.index('MVP pts')]!=(fmt(e['mv']) if e['mv'] else ''): bad.append((t,'mv',r[h.index('MVP pts')],e['mv']))
    # order of the rows: by Top Protector, then Running
    order=[r[0] for r in b['team']['r']]; keys=[(-E[t]['top'],-E[t]['tot']) for t in [ 'T'+x.split()[1] for x in order]]
    if keys!=sorted(keys): bad.append(('order',order))
    # awards: the shown team must be one of the best
    mt=max(e['top'] for e in E.values()); mg=max(e['tot'] for e in E.values())
    topset=[t for t in TEAMS if E[t]['top']==mt and mt]; gset=[t for t in TEAMS if E[t]['tot']==mg and mg]
    a1=b['aw']['Top Protector Award']['b']; a3=b['aw']['Best Game Team · Days 1–3']['b']; a2=b['aw']['Most Valuable Player (MVP)']['b']
    if topset:
        w=('%s · %s'%(name(topset[0]),fmt(mt))) if len(topset)==1 else 'Tie · '+' & '.join(name(t) for t in topset)+' · '+fmt(mt)
        if a1!=w: bad.append(('TopAward',a1,w))
    elif a1!='—': bad.append(('TopAward',a1,'—'))
    if gset:
        w=('%s · %s'%(name(gset[0]),fmt(mg))) if len(gset)==1 else 'Tie · '+' & '.join(name(t) for t in gset)+' · '+fmt(mg)
        if a3!=w: bad.append(('GameAward',a3,w))
    elif a3!='—': bad.append(('GameAward',a3,'—'))
    mp=max([p['pts'] for p in ppl.values()],default=None); pset=[p for p in ppl.values() if p['pts']==mp]
    if pset:
        one=['%s (%s)'%(p['name'],name(p['team'])) for p in pset]
        if len(one)==1: good=(a2=='%s · %s'%(one[0],fmt(mp)))
        else: good=a2.startswith('Tie · ') and a2.endswith(' · '+fmt(mp)) and sorted(a2[len('Tie · '):-len(' · '+fmt(mp))].split(' & '))==sorted(one)
        if not good: bad.append(('MVP',a2,one,mp))
    elif a2!='—': bad.append(('MVP',a2,'—'))
    return bad,dict(topset=topset,gset=gset,pset=[(p['name'],p['team']) for p in pset],a1=a1,a2=a2,a3=a3)
def course(rng):
    d={}
    for g in G:
        if rng.random()<0.85:
            for t in TEAMS:
                if rng.random()<0.93: k,v=sc(g,t,rng.randint(0,5)); d[k]=v
    for fr in TEAMS:
        for to in TEAMS:
            if fr!=to and rng.random()<0.9: k,v=rv(fr,to,rng.randint(30,75)); d[k]=v
    for n in range(rng.randint(0,25)):
        k,v=mv(n,rng.choice(TEAMS),rng.choice(['Aiko S','Ken T','Mio','Ren','Yui K','Sora','Hana','Daichi']),rng.choice([1,2,3])); d[k]=v
    return d
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); board(tr)
    # ---- Part A
    rng=random.Random(20261130); N=int(sys.argv[1]) if len(sys.argv)>1 else 300; nbad=0; first=None; ties=dict(top=0,game=0,mvp=0)
    for i in range(N):
        d=course(rng); put(R,tr,d); b=board(tr); bad,info=check(b,d,i)
        if bad: nbad+=1; first=first or (i,bad[:4])
        ties['top']+=len(info['topset'])>1; ties['game']+=len(info['gset'])>1; ties['mvp']+=len(info['pset'])>1
    ok(f'A. {N} random courses: every cell, total, average, row order and award equals the independent calculation', nbad==0, (nbad,first))
    note('A. how often a tie for first place came up in the random courses', ties)
    # ---- Part B
    def show(d): put(R,tr,d); return board(tr)
    base=dict([sc('E1',t,3) for t in TEAMS])
    # B1 tie, Best Game Team
    d=dict(base); d.update(dict([sc('E2','T5',5),sc('E2','T3',5)])); b=show(d); a=b['aw']['Best Game Team · Days 1–3']
    note('B1. Best Game Team, Team 3 and Team 5 equal at 8: the award shows', a['b']+' | says tie: '+str('tie' in (a['b']+a['note']).lower() or 'equal' in (a['b']+a['note']).lower()))
    # B2 tie, MVP
    d=dict([mv(1,'T4','Ken T',3),mv(2,'T2','Aiko S',3)]); b=show(d); a=b['aw']['Most Valuable Player (MVP)']; note('B2. MVP, two players equal at 3: the award shows', a['b']+' | table '+str([r[0] for r in b['mvp']['r']]))
    # B3 tie, Top Protector (no showdown yet)
    d=dict([rv('T1','T2',60),rv('T3','T2',60),rv('T1','T4',60),rv('T2','T4',60)]); b=show(d); a=b['aw']['Top Protector Award']; note('B3. Top Protector, Team 2 and Team 4 equal at 60, no showdown started: the award shows', a['b']+' | '+a['note'][-60:])
    # B4 a team scoring itself
    d=dict([rv('T1','T1',75),rv('T2','T1',45)]); b=show(d); r=[x for x in b['team']['r'] if x[0]=='Team 1'][0]; note('B4. a sheet from Team 1 about Team 1 (75) and one from Team 2 (45): Team 1 average shown', r[b['team']['h'].index('D4-P')])
    # B5 a rejected sheet
    d=dict([rv('T2','T1',45),rv('T3','T1',75,ok=False)]); b=show(d); r=[x for x in b['team']['r'] if x[0]=='Team 1'][0]; note('B5. two sheets about Team 1, 45 and 75, the 75 marked Rejected by the trainer: average shown', r[b['team']['h'].index('D4-P')])
    # B6 bad score values in the store
    d={'scores/E1__T1':{'id':'E1__T1','game':'E1','team':'T1','score':9,'t':'x'},'scores/E1__T2':{'id':'E1__T2','game':'E1','team':'T2','score':'4','t':'x'},'scores/E1__T3':{'id':'E1__T3','game':'E1','team':'T3','score':-2,'t':'x'},'scores/E1__T4':{'id':'E1__T4','game':'E1','team':'T4','score':2.5,'t':'x'}}; b=show(d); h=b['team']['h']
    note('B6. scores in the store of 9, "4" (text), -2 and 2.5 for Teams 1-4: shown', {x[0]:x[h.index('E1')] for x in b['team']['r'][:8] if x[0] in ('Team 1','Team 2','Team 3','Team 4')})
    # B7 rounding hides a difference
    d=dict([rv('T1','T2',60),rv('T3','T2',60),rv('T4','T2',61), rv('T1','T5',60),rv('T2','T5',60),rv('T3','T5',60),rv('T4','T5',61),rv('T6','T5',61),rv('T7','T5',60)]); b=show(d); h=b['team']['h']
    note('B7. Team 2 true average 60.333, Team 5 true average 60.333 (3 sheets vs 6 sheets): shown', {x[0]:x[h.index('D4-P')] for x in b['team']['r'] if x[0] in ('Team 2','Team 5')})
    d=dict([rv('T1','T2',60),rv('T3','T2',60),rv('T4','T2',61), rv('T1','T5',60),rv('T2','T5',61),rv('T3','T5',60),rv('T4','T5',61),rv('T6','T5',60),rv('T7','T5',60),rv('T8','T5',60)]); b=show(d)
    note('B7b. Team 2 true 60.333, Team 5 true 60.286: shown (a real difference hidden by rounding to 0.1?)', {x[0]:x[h.index('D4-P')] for x in b['team']['r'] if x[0] in ('Team 2','Team 5')}); note('B7b. award', b['aw']['Top Protector Award']['b'])
    # B8 MVP names
    d=dict([mv(1,'T1','Ken T',2),mv(2,'T1','ken t',2),mv(3,'T1','Ken T.',2),mv(4,'T2','Ken T',3),mv(5,'T1','Ken T',5,void=True)]); b=show(d); note('B8. MVP: "Ken T" 2, "ken t" 2, "Ken T." 2 in Team 1; "Ken T" 3 in Team 2; a void +5: table', b['mvp']['r']); note('B8. award', b['aw']['Most Valuable Player (MVP)']['b'])
    # B9 a team with no sheet about it, others have
    d=dict([rv('T1','T2',50)]); b=show(d); note('B9. only Team 2 has a sheet: Top Protector award', b['aw']['Top Protector Award']['b'])
    # B10 nothing at all
    b=show({}); ok('B10. empty store: the three awards show a dash, no error', all(v['b']=='—' for v in b['aw'].values()) and not tr.errs, (b['aw'],tr.errs))
    # ---- Part C: who can write a game score
    R.store['wb/_names']={'_pin':'9911','_acct':{'u_ypsilon':'judge','u_a':'T1'}}
    y=R.seat('Y',uid='u_ypsilon'); a=R.seat('A',uid='u_a')
    for s in R.seats: s.evaluate("(j)=>window.__dbrecv('wb/_names',j)",json.dumps(R.store['wb/_names']))
    for pg in (y,a): pg.wait_for_timeout(800); pg.evaluate("document.getElementById('m-games').click()"); pg.wait_for_timeout(700); pg.evaluate("(()=>{const b=document.querySelector('[data-gm-pick=E4]'); b&&b.click()})()"); pg.wait_for_timeout(900)
    q="(()=>{const b=document.getElementById('sc-box'); return b? [b.hidden, b.innerText.replace(/\\s+/g,' ').slice(0,160), !!document.querySelector('[data-gm-pick=BOARD]')] : null})()"
    jy=y.evaluate(q); ja=a.evaluate(q); note('C1. score row on game E4: judge account', jy); note('C1. score row on game E4: team machine', ja)
    ok('C1. a team machine is not offered the score row nor the scoreboard; a judge account is', ja and ja[0] is True and ja[2] is False and jy and jy[0] is False and jy[2] is True, (jy,ja))
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error in the whole audit', not errs, errs[:3])
    R.close()
print(f'{sum(OKS)}/{len(OKS)}'); json.dump(NOTES,open('/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/win_notes.json','w'),ensure_ascii=False,indent=1); sys.exit(0 if all(OKS) else 1)
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
