"""t_k695.py (v695): the Day 4 board on the Scoreboard."""
import sys, random, time, json, math; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OKS=[]
def ok(n,c,d=''): OKS.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n+('' if c else '  :: '+str(d)[:400]))
random.seed(7)
def sheet(fr,to,sc):
    i='D4-P__%s__%s'%(fr,to); return ('reviews/'+i,{'id':i,'game':'D4-P','from':fr,'to':to,'by':'lead','scores':sc,'total':sum(sc),'max':75,'finding':'SECRET-FINDING','why':['SECRET-WHY'],'t':'2026-12-16T04:00:00Z','ok':None})
txt=lambda pg: pg.evaluate("(document.getElementById('d4-board')||{innerText:''}).innerText")
rows=lambda pg: pg.evaluate("[...document.querySelectorAll('#d4-board .d4b-tab tbody tr')].map(r=>[...r.children].map(c=>c.textContent.trim()))")
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000); mem=R.seat('m1',uid='u_t1'); S=R.store
    put(R,tr,{}); board(tr)
    ok('no Day 4 round and no sheet: the board is not shown; the Scoreboard is as before', not tr.evaluate("!!document.getElementById('d4-board')") and tr.evaluate("!!document.querySelector('.sc-awards')"))
    docs={}; exp={}
    for to,base in (('T3',[3]*15),('T7',[4]*15),('T1',[2]*15)):
        tots=[]
        for fr in TEAMS:
            if fr==to: continue
            sc=[max(0,min(5,b+random.choice((-1,0,0,1)))) for b in base]; a,b=sheet(fr,to,sc); docs[a]=b; tots.append((sc,sum(sc)))
        exp[to]=tots
    for fr in ('T1','T2','T6','T8'):
        sc=[random.randint(2,5) for _ in range(15)]; a,b=sheet(fr,'T5',sc); docs[a]=b; exp.setdefault('T5',[]).append((sc,sum(sc)))
    docs['wb/_round']={'id':'_round','game':'D4-P','perf':['T5'],'order':['T3','T7','T1','T5','T8','T2','T6','T4'],'done':['T3','T7','T1'],'locked':False,'clock':{'run':True,'base':int(time.time()*1000)-9*60000}}
    put(R,tr,docs); board(tr); tr.wait_for_timeout(1300); t=txt(tr); r=rows(tr)
    import math
    want=sorted(((math.floor(sum(x[1] for x in v)/len(v)*10+0.5)/10, to, len(v), v) for to,v in exp.items()), key=lambda x:(-x[0], TEAMS.index(x[1])))
    ok('the board shows the team presenting now and the sheets received for it', 'PRESENTING NOW' in t.upper() and 'Team 5' in t and '4 / 7' in t, t[:200])
    ok('it names the teams still to send their sheet: Team 3, Team 4, Team 7', 'waiting for Team 3, Team 4, Team 7' in t.replace('\n',' '), t[:260])
    ok('the order with a tick on the teams that have presented', all(('%d · Team %s'%(i+1,x[1])) in t for i,x in enumerate(docs['wb/_round']['order'])) and tr.evaluate("document.querySelectorAll('#d4-board .rv-ord .ok-y').length")==3 and tr.evaluate("document.querySelector('#d4-board .rv-ord.now').innerText").startswith('4 · Team 5'))
    ok('the shared clock runs on the board (Security pass after 9 minutes)', 'Security' in tr.evaluate("document.querySelector('#d4-board .rv-clk').innerText") and not tr.evaluate("document.querySelector('#d4-board .rv-clk').hidden"))
    ok('teams ranked by their Day 4 score, best first; totals equal an independent calculation', [x[1] for x in r]==['Team '+w[1][1:] for w in want] and [x[-1] for x in r]==['%.1f'%w[0] for w in want] and [x[0] for x in r]==['1','2','3','4'], (r,[(w[1],w[0]) for w in want]))
    w5=[w for w in want if w[1]=='T5'][0]; import math; passes=['%.1f'%(math.floor(sum(sum(sc[k*3:k*3+3]) for sc,_ in w5[3])/len(w5[3])*10+0.5)/10) for k in range(5)]; r5=[x for x in r if x[1]=='Team 5'][0]
    ok('the five pass columns of Team 5 equal an independent calculation; sheets "4 / 7"', r5[3:8]==passes and r5[2].replace(' ','')=='4/7', (r5,passes))
    sb=board(tr)['team']['r']; ok('the totals are the same as the D4-P column of the Scoreboard', all(float([x for x in sb if x[0]==q[1]][0][14])==float(q[-1]) for q in r), ([(x[0],x[14]) for x in sb][:4],[(q[1],q[-1]) for q in r]))
    ok('no finding, no reason on the board', 'SECRET' not in t and 'Confirm' not in t and 'Reject' not in t)
    tr.evaluate("document.querySelector('[data-fs=\"#d4-board\"]').click()"); tr.wait_for_timeout(700)
    ok('Full screen puts the board alone on the screen', tr.evaluate("document.getElementById('d4-board').classList.contains('fs-on')")); tr.keyboard.press('Escape'); tr.wait_for_timeout(400)
    # tie and lock
    d2=dict(docs); a,b=sheet('T2','T8',[4]*15); d2[a]=b; a,b=sheet('T3','T6',[4]*15); d2[a]=b; d2['wb/_round']=dict(docs['wb/_round'],locked=True,perf=[]); put(R,tr,d2); board(tr); tr.wait_for_timeout(900); r=rows(tr); t=txt(tr)
    rk={x[1]:x[0] for x in r}; ok('two teams with the same score share the rank; "Round locked" and "no team named yet" are shown', rk.get('Team 6')==rk.get('Team 8') and 'Round locked' in t and 'no team named yet' in t, (rk,t[:160]))
    # who sees it
    put(R,tr,docs); mem.evaluate("document.getElementById('m-games').click()"); mem.wait_for_timeout(700)
    ok('a team machine is offered neither the Scoreboard nor the Day 4 board', not mem.evaluate("!!document.querySelector('[data-gm-pick=BOARD]')") and not mem.evaluate("!!document.getElementById('d4-board')"))
    mem.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); mem.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(700)
    cnt=lambda pg: pg.evaluate("[...document.querySelectorAll('button[data-d4-board]')].length")
    ok('Day 4 page: the "Day 4 board" button is there for the trainer, not for a team machine', cnt(tr)==1 and cnt(mem)==0, (cnt(tr),cnt(mem)))
    tr.evaluate("document.querySelector('button[data-d4-board]').click()"); tr.wait_for_timeout(900)
    ok('the button opens the Scoreboard with the Day 4 board', tr.evaluate("!!document.getElementById('d4-board')"))
    w0=dict(R.writes) if hasattr(R,'writes') and isinstance(R.writes,dict) else None
    tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(500)
    tr.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Team canvas'); b&&b.click()})()"); tr.wait_for_timeout(1000); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(900)
    st=tr.evaluate("(()=>{const b=document.querySelector('.rv-perf .bd-alt.on'); if(!b) return null; const c=getComputedStyle(b); return [b.innerText.trim(), c.backgroundColor, c.color]})()")
    ok('Scores view: the button of the presenting team is clearly marked (light on dark or dark on light)', st and st[0]=='Team 5' and st[1]!=st[2] and st[1] in ('rgb(237, 237, 237)','rgb(17, 17, 17)'), st)
    # ---- ruling 17:14: a rejected sheet is not counted; a team's line opens its sheets
    ok('Scores view: no icon panel and no line of canvas steps', tr.evaluate("(()=>{const a=document.querySelector('aside'); return (!a||a.getBoundingClientRect().width<40||getComputedStyle(a).display==='none') && !/Load the round/.test(document.querySelector('#detail, main').innerText)})()"))
    tr.evaluate("document.querySelector('[data-bd-rv=\"open\"][data-team=\"T5\"]').click()"); tr.wait_for_timeout(600)
    sh=tr.evaluate("[...document.querySelectorAll('.rv-sheets tbody tr:not(.rv-whyr)')].map(r=>[...r.children].map(c=>c.textContent.trim()))"); e5=exp['T5']
    ok('click Team 5: its four sheets, one line per sending team, each pass total in its USM colour (gold, red, blue, orange) with the three scores, and the sheet total', [x[0] for x in sh]==['Team 1','Team 2','Team 6','Team 8'] and [int(x[6]) for x in sh]==[v[1] for v in e5] and sh[0][1]==str(sum(e5[0][0][0:3]))+('%d · %d · %d'%tuple(e5[0][0][0:3])) and tr.evaluate("getComputedStyle(document.querySelector('.rv-sheets tr.rv-s td:nth-child(2) .rv-n')).color")=='rgb(255, 192, 0)' and tr.evaluate("getComputedStyle(document.querySelector('.rv-sheets tr.rv-s td:nth-child(3) .rv-n')).color")=='rgb(192, 0, 0)' and tr.evaluate("getComputedStyle(document.querySelector('.rv-sheets tr.rv-s td:nth-child(4) .rv-n')).color")=='rgb(0, 0, 255)' and tr.evaluate("getComputedStyle(document.querySelector('.rv-sheets tr.rv-s td:nth-child(5) .rv-n')).color")=='rgb(255, 153, 0)', (sh[:2],e5[0]))
    ok('the opened block names the teams that have not sent a sheet', 'Team 3, Team 4, Team 7' in tr.evaluate("document.querySelector('.rv-key').innerText"))
    tr.evaluate("document.querySelector('.rv-sheets [data-bd-rv=\"ok\"][data-id=\"D4-P__T2__T5\"]').click()"); tr.wait_for_timeout(700); R.sync(); tr.wait_for_timeout(500)
    keep=[v for k,v in zip(('T1','T2','T6','T8'),e5) if k!='T2']; want5=math.floor(sum(v[1] for v in keep)/3*10+0.5)/10
    g=tr.evaluate("[...document.querySelectorAll('.rv-tab > tbody > tr:not(.rv-det)')].map(r=>[...r.children].map(c=>c.textContent.trim()))"); g5=[x for x in g if x[0]=='Team 5'][0]
    ok('Reject the sheet of Team 2: Team 5 is now the average of the three other sheets; the line says "1 rejected"', float(g5[-2])==want5 and '3 from 3 teams' in g5[1] and '1 rejected' in g5[1] and S.get('reviews/D4-P__T2__T5')['ok'] is False, (g5,want5))
    ok('the rejected sheet stays visible, marked "not counted", with "Count it again"', tr.evaluate("(()=>{const r=document.querySelector('.rv-sheets tr.rv-out'); return !!r && /Rejected: not counted/.test(r.innerText) && /Count it again/.test(r.innerText)})()"))
    sb=board(tr); r=rows(tr); t=txt(tr)
    ok('Scoreboard and Day 4 board show the same new score for Team 5; the board counts 3 sheets but still lists it as received (4 / 7)', float([x for x in sb['team']['r'] if x[0]=='Team 5'][0][14])==want5 and float([x for x in r if x[1]=='Team 5'][0][-1])==want5 and [x for x in r if x[1]=='Team 5'][0][2].replace(' ','')=='3/7' and '4 / 7' in t and 'waiting for Team 3, Team 4, Team 7' in t.replace('\n',' '), ([x for x in r if x[1]=='Team 5'],t[:160]))
    S0=json.dumps(S.get('reviews/D4-P__T2__T5'),sort_keys=True)
    tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(500); tr.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()=='Team canvas'); b&&b.click()})()"); tr.wait_for_timeout(1000); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(900)
    tr.evaluate("document.querySelector('.rv-sheets [data-bd-rv=\"ok\"][data-id=\"D4-P__T2__T5\"]').click()"); tr.wait_for_timeout(700); R.sync(); tr.wait_for_timeout(400)
    g5=[x for x in tr.evaluate("[...document.querySelectorAll('.rv-tab > tbody > tr:not(.rv-det)')].map(r=>[...r.children].map(c=>c.textContent.trim()))") if x[0]=='Team 5'][0]
    ok('"Count it again": the sheet counts again (4 sheets, the first score)', '4 from 4 teams' in g5[1] and 'rejected' not in g5[1] and float(g5[-2])==[w[0] for w in want if w[1]=='T5'][0], g5)
    # ---- 17:15: accepted as they arrive; marks "to check"
    d3=dict(docs)
    for fr,sc,why in (('T3',[5]*15,['x']*5),('T4',[0]*15,['x']*5),('T7',[3]*15,[])):
        i_='D4-P__%s__T5'%fr; d3['reviews/'+i_]={'id':i_,'game':'D4-P','from':fr,'to':'T5','by':'lead','scores':sc,'total':sum(sc),'max':75,'finding':'' if not why else 'f','why':why,'t':'2026-12-16T05:00:00Z','ok':None}
    put(R,tr,d3); tr.wait_for_timeout(900)
    if not tr.evaluate("!!document.querySelector('.rv-sheets')"): tr.evaluate("document.querySelector('[data-bd-rv=\"open\"][data-team=\"T5\"]').click()"); tr.wait_for_timeout(500)
    fl={r[0]:r[-1] for r in tr.evaluate("[...document.querySelectorAll('.rv-sheets tbody tr:not(.rv-whyr)')].map(r=>[...r.children].map(c=>c.textContent.replace(/\\s+/g,' ').trim()))")}
    ok('marks "to check" with the reason: all scores 5; all scores 0; every score the same and no reasons written; none on an ordinary sheet', 'all scores 5' in fl['Team 3'] and 'all scores 0' in fl['Team 4'] and 'every score the same' in fl['Team 7'] and 'no reasons written' in fl['Team 7'] and 'To check' not in fl['Team 1'], fl)
    g5=[x for x in tr.evaluate("[...document.querySelectorAll('.rv-tab > tbody > tr:not(.rv-det)')].map(r=>[...r.children].map(c=>c.textContent.replace(/\\s+/g,' ').trim()))") if x[0]=='Team 5'][0]
    ok('a mark rejects nothing: all seven sheets count; the line says "3 to check"', '7 from 7 teams' in g5[1] and '3 to check' in g5[1] and 'rejected' not in g5[1], g5)
    ok('no "Confirm" button any more: a sheet is accepted as it arrives', not tr.evaluate("[...document.querySelectorAll('#detail button, main button')].some(b=>/^Confirm/.test(b.innerText.trim()))") and tr.evaluate("[...document.querySelectorAll('.rv-finds button')].every(b=>/Reject this sheet|not counted/.test(b.innerText))"))
    # Japanese
    tr.evaluate("(()=>{try{localStorage.setItem('usm-lang','ja')}catch(e){}})()")
    print('errs',[e for s_ in R.seats for e in s_.errs][:3]); ok('no page error', not [e for s_ in R.seats for e in s_.errs]); R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
