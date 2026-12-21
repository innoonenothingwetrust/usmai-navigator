"""t_k696.py (v696): the owner's 'Start again' block on the Scoreboard: remove what a rehearsal left (game scores, MVP points, Day 4) and put it back."""
import sys, json, time; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OKS=[]
def ok(n,c,d=''): OKS.append(bool(c)); print(('PASS ' if c else 'FAIL ')+n+('' if c else '  :: '+str(d)[:500])); sys.stdout.flush()
RSJ="""(()=>{const b=document.getElementById('rs-box'); if(!b) return null; const T=(e)=>e.innerText.replace(/\\s+/g,' ').trim();
  return {open:b.querySelector('.rs-t').getAttribute('aria-expanded'), rows:Object.fromEntries([...b.querySelectorAll('tr[data-rs-row]')].map(r=>[r.dataset.rsRow,[...r.children].map(T)])), note:(b.querySelector('.rs-n')||{innerText:''}).innerText, shown:getComputedStyle(b).display}})()"""
def sheet(fr,to,total,ok_=None,t='2026-12-01T09:00:00Z'):
    sc=[total//15]*15; sc[0]+=total-sum(sc); i='D4-P__%s__lead__%s'%(fr,to)
    return ('reviews/'+i,{'id':i,'game':'D4-P','from':fr,'to':to,'by':'lead','scores':sc,'total':total,'max':75,'finding':'F %s'%fr,'why':['w','','','',''],'t':t,'ok':ok_})
def vote(fr,to): i='D4-P-SHOW__'+fr; return ('reviews/'+i,{'id':i,'game':'D4-P-SHOW','from':fr,'to':to,'by':'lead','scores':[],'total':0,'max':0,'t':'2026-12-01T10:00:00Z'})
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner',w=1500,h=1000); jd=R.seat('j1',uid='u_j1'); S=R.store
    jd.evaluate("localStorage.setItem('usm-judge','1')"); R.reload(jd)
    rs=lambda pg=tr: pg.evaluate(RSJ)
    def dash():
        tr.evaluate("document.getElementById('m-games').click()"); tr.wait_for_timeout(500)
        tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(900)
        tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1100)
        tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    def click(k,a,pg=tr,ms=700): pg.evaluate("([k,a])=>{const b=document.querySelector('[data-rs=\"'+k+'\"][data-rs-act=\"'+a+'\"]'); if(b) b.click(); return !!b}",[k,a]); pg.wait_for_timeout(ms); R.sync()
    def remove(k): click(k,'remove',ms=300); click(k,'remove',ms=900); tr.wait_for_timeout(700)
    def recv(path,doc):
        R.store[path]=doc
        for s in R.seats: s.evaluate("([p,j])=>window.__dbrecv(p,j)",[path,json.dumps(doc)])
        tr.wait_for_timeout(300)
    docs=dict([sc('E1','T1',5),sc('E1','T2',3),sc('E2','T1',4),sc('E2','T3',2),sc('E4','T3',2),sc('E4','T2',1),
               mv(1,'T1','Ken T',3),mv(2,'T2','Aiko S',2),mv(3,'T1','Ken T',2,void=True),
               sheet('T2','T1',60),sheet('T3','T1',45),sheet('T4','T1',75,ok_=False),sheet('T1','T2',50),vote('T5','T1'),vote('T6','T2')])
    RD={'id':'_round','game':'D4-P','perf':['T2'],'order':['T1','T2','T3','T4','T5','T6','T7','T8'],'done':['T1'],'locked':True}; docs['wb/_round']=RD
    put(R,tr,docs); b0=board(tr); tr.wait_for_timeout(600); b0=board(tr); d40=tr.evaluate("(document.getElementById('d4-board')||{innerText:''}).innerText")
    col=lambda b,h: {r[0]:r[b['team']['h'].index(h)] for r in b['team']['r']}
    ok('start: the Scoreboard shows game scores, Day 4 scores and MVP points', col(b0,'E1')['Team 1']=='5' and col(b0,'D4-P')['Team 1']=='52.5' and b0['mvp']['r'] and 'Round locked' in d40, (col(b0,'E1'),col(b0,'D4-P'),b0['mvp'],d40[:80]))
    x=rs(); ok('owner: the block "Start again" is at the bottom of the Scoreboard, closed', x and x['open']=='false' and not x['rows'], x)
    board(jd); jd.wait_for_timeout(500); ok('a judge machine that is not the owner sees the Scoreboard without the block', jd.evaluate("!!document.querySelector('.sc-awards')") and jd.evaluate(RSJ) is None, jd.evaluate(RSJ))
    click('x','open'); x=rs()
    ok('opened: three lines with what is in the shared store now', x['open']=='true' and x['rows']['sc'][1]=='6 scores' and x['rows']['mv'][1]=='3 awards' and x['rows']['d4'][1]=='4 sheets · 2 showdown votes · the round is locked' and all(x['rows'][k][2]=='Remove them' for k in ('sc','mv','d4')), x)
    # arming
    snap=json.dumps(S,sort_keys=True); click('sc','remove',ms=300); x=rs()
    ok('first click asks for a second one and removes nothing', x['rows']['sc'][2]=='Click again to remove them' and json.dumps(S,sort_keys=True)==snap, x['rows']['sc'])
    tr.wait_for_timeout(6500); x=rs(); ok('without a second click within 6 seconds the line goes back; nothing removed', x['rows']['sc'][2]=='Remove them' and json.dumps(S,sort_keys=True)==snap, x['rows']['sc'])
    # ---- game scores
    remove('sc'); x=rs(); scd=[k for k in docs if k.startswith('scores/')]; H=S.get('scores/_removed') or {}
    ok('game scores removed: every score record is marked with the same time; a record remembers the removal', all(S[k].get('gone')==H.get('gone') for k in scd) and H.get('gone') and H.get('done') is True and H.get('n')==6, (H,[S[k].get('gone') for k in scd]))
    ok('the MVP points and the Day 4 records are untouched', all(S[k]==docs[k] for k in docs if not k.startswith('scores/')), [k for k in docs if not k.startswith('scores/') and S[k]!=docs[k]])
    b=board(tr); ok('Scoreboard: no game score left; Day 4 and MVP as before', all(v in ('·','') for v in col(b,'E1').values()) and all(v in ('·','') for v in col(b,'E4').values()) and col(b,'D4-P')==col(b0,'D4-P') and b['mvp']==b0['mvp'], (col(b,'E1'),col(b,'D4-P')))
    ok('the line says when and what was removed, and offers "Put them back"', x['rows']['sc'][1].startswith('removed on') and x['rows']['sc'][1].endswith('· 6 scores') and x['rows']['sc'][2]=='Put them back', x)
    bj=board(jd); ok('another machine (judge) no longer shows the game scores either', all(v in ('·','') for v in col(bj,'E1').values()), col(bj,'E1'))
    click('sc','back',ms=900); x=rs(); b=board(tr)
    ok('put back: the score records are exactly as they were; the Scoreboard too', all(S[k]==docs[k] for k in scd) and 'gone' not in S['scores/_removed'] and b['team']==b0['team'] and x['rows']['sc'][1]=='6 scores' and x['rows']['sc'][2]=='Remove them', (S['scores/_removed'],x['rows']['sc']))
    third=tr.evaluate("(async()=>{const q=(a)=>document.querySelector('[data-rs=\"sc\"][data-rs-act=\"'+a+'\"]'), w=(ms)=>new Promise(r=>setTimeout(r,ms)); q('remove').click(); await w(150); q('remove').click(); await w(450); const b=q('back'); if(b) b.click(); return !!b})()"); tr.wait_for_timeout(600); R.sync(); H=S.get('scores/_removed') or {}
    ok('a third quick click right after a removal does not undo it', third and H.get('done') is True and H.get('gone') and all(S[k].get('gone')==H['gone'] for k in scd), (third,H))
    tr.wait_for_timeout(1300); click('sc','back',ms=900); ok('a moment later "Put them back" works', all(S[k]==docs[k] for k in scd), [k for k in scd if S[k]!=docs[k]])
    # ---- MVP points
    remove('mv'); x=rs(); mvd=[k for k in docs if k.startswith('mvp/')]; H=S.get('mvp/_removed') or {}; b=board(tr)
    ok('MVP points removed (the voided one too): marked, remembered; the Scoreboard has no player', all(S[k].get('gone')==H.get('gone') for k in mvd) and H.get('done') is True and H.get('n')==3 and not (b['mvp'] or {}).get('r') and b['team']['r'] and col(b,'E1')==col(b0,'E1'), (H,b['mvp']))
    click('mv','back',ms=900); b=board(tr); ok('put back: the MVP records are as they were (the voided award still void); the MVP table too', all(S[k]==docs[k] for k in mvd) and S['mvp/m3'].get('void') is True and b['mvp']==b0['mvp'], b['mvp'])
    # ---- Day 4
    remove('d4'); x=rs(); rvd=[k for k in docs if k.startswith('reviews/')]; H=S.get('reviews/D4-P__removed') or {}; b=board(tr)
    ok('Day 4 removed: sheets and votes marked with one time; the removal remembers the round as it was', all(S[k].get('gone')==H.get('gone') for k in rvd) and H.get('done') is True and H.get('n')==6 and H.get('v')==2 and H.get('round')==RD, (H,[S[k].get('gone') for k in rvd]))
    ok('the round is empty again', S['wb/_round']=={'game':'D4-P','perf':[],'locked':False}, S['wb/_round'])
    ok('Scoreboard: no Day 4 board, no Day 4 score, no Top Protector; game scores and MVP as before', not tr.evaluate("!!document.getElementById('d4-board')") and all(v in ('·','') for v in col(b,'D4-P').values()) and col(b,'E1')==col(b0,'E1') and b['mvp']==b0['mvp'], (col(b,'D4-P'),b['aw']))
    ok('the line: removed, 4 sheets, 2 showdown votes and the round; "Put them back"', x['rows']['d4'][1].startswith('removed on') and x['rows']['d4'][1].endswith('· 4 sheets · 2 showdown votes · and the round') and x['rows']['d4'][2]=='Put them back', x['rows']['d4'])
    bj=board(jd); ok('another machine: no Day 4 board and no Day 4 score either', not jd.evaluate("!!document.getElementById('d4-board')") and all(v in ('·','') for v in col(bj,'D4-P').values()), col(bj,'D4-P'))
    dash()
    t=tr.evaluate("document.querySelector('main').innerText"); ok('the trainer\'s Scores view is as before any Day 4: no reviews, order to draw, round not locked', 'No reviews yet for D4-P' in t and 'Draw the order' in t and 'Lock the round' in t, t[:300])
    b=board(tr); tr.wait_for_timeout(400); click('x','open') if rs()['open']=='false' else None
    click('d4','back',ms=1000); x=rs(); b=board(tr); d4=tr.evaluate("(document.getElementById('d4-board')||{innerText:''}).innerText")
    ok('put back: sheets (the rejected one still rejected), votes and round exactly as they were', all(S[k]==docs[k] for k in rvd) and S['wb/_round']==RD and 'gone' not in S['reviews/D4-P__removed'] and S['reviews/D4-P__T4__lead__T1']['ok'] is False, ([k for k in rvd if S[k]!=docs[k]],S['wb/_round']))
    ok('the Scoreboard and the Day 4 board are as at the start', b['team']==b0['team'] and b['aw']==b0['aw'] and d4==d40, (col(b,'D4-P'),d4[:120]))
    # ---- a removal that stops partway
    tr.evaluate("window.__FAILSET=/scores\\/E2__T3/"); remove('sc'); x=rs(); H=S.get('scores/_removed') or {}; g=[k for k in scd if S[k].get('gone')]
    ok('a removal that stops partway says so; what was removed stays marked; the rest is still counted', 'stopped before the end' in x['rows']['sc'][1] and x['rows']['sc'][2]=='Remove them' and H.get('done') is False and 0<len(g)<6 and 'scores/E2__T3' not in g, (x['rows']['sc'],g,H))
    st=H.get('gone'); tr.evaluate("window.__FAILSET=null"); remove('sc'); x=rs(); H=S['scores/_removed']
    ok('clicking again completes it: all six carry the time of the first try', all(S[k].get('gone')==st for k in scd) and H.get('gone')==st and H.get('done') is True and H.get('n')==6 and x['rows']['sc'][2]=='Put them back', (st,[S[k].get('gone') for k in scd],H))
    tr.evaluate("window.__FAILSET=/scores\\/E4__T3/"); click('sc','back',ms=900); x=rs(); H=S['scores/_removed']; g=[k for k in scd if S[k].get('gone')]
    ok('a putting back that stops partway says so and can be clicked again', 'Putting back stopped' in x['rows']['sc'][1] and x['rows']['sc'][2]=='Put them back' and H.get('backing') is True and 0<len(g)<6, (x['rows']['sc'],g))
    tr.evaluate("window.__FAILSET=null"); click('sc','back',ms=900); x=rs(); b=board(tr)
    ok('clicking again completes the putting back: all six as they were', all(S[k]==docs[k] for k in scd) and 'gone' not in S['scores/_removed'] and b['team']==b0['team'], [k for k in scd if S[k]!=docs[k]])
    # ---- new records after a removal
    remove('sc'); a,d=sc('E1','T5',4); d['t']='2026-12-07T09:00:00Z'; recv(a,d); R.sync(); b=board(tr); x=rs()
    ok('a new score saved after a removal counts; "Put them back" is no longer offered for the old ones', col(b,'E1')['Team 5']=='4' and col(b,'E1')['Team 1'] in ('·','') and x['rows']['sc'][1]=='1 score' and x['rows']['sc'][2]=='Remove them', (col(b,'E1'),x['rows']['sc']))
    old=S['scores/_removed']['gone']; remove('sc'); H=S['scores/_removed']; click('sc','back',ms=900); b=board(tr)
    ok('a second removal is its own: putting back restores the new score only; the rehearsal scores stay removed', H['n']==1 and H['gone']!=old and 'gone' not in S[a] and all(S[k].get('gone')==old for k in scd) and col(b,'E1')['Team 5']=='4' and col(b,'E1')['Team 1'] in ('·',''), (H,col(b,'E1')))
    # ---- a new Day 4 round after a removal
    remove('d4'); dash()
    tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T3\"]').click()"); tr.wait_for_timeout(700); R.sync(); b=board(tr); tr.wait_for_timeout(300); click('x','open') if rs()['open']=='false' else None; x=rs()
    ok('once a team is named again the old Day 4 can no longer be put back; the line shows the new round', x['rows']['d4'][1]=='the round has started' and x['rows']['d4'][2]=='Remove them' and tr.evaluate("!!document.getElementById('d4-board')") and S['wb/_round'].get('perf')==['T3'], (x['rows']['d4'],S['wb/_round']))
    # ---- an empty round shows no Day 4 board
    put(R,tr,{'wb/_round':{'id':'_round','game':'D4-P','perf':[],'locked':False}}); board(tr); tr.wait_for_timeout(500); e1=tr.evaluate("!!document.getElementById('d4-board')")
    put(R,tr,{'wb/_round':{'id':'_round','game':'D4-P','perf':[],'locked':False,'order':['T2','T1']}}); board(tr); tr.wait_for_timeout(500); e2=tr.evaluate("!!document.getElementById('d4-board')")
    ok('an empty round shows no Day 4 board; a drawn order shows it', (e1,e2)==(False,True), (e1,e2))
    x=rs(); ok('nothing in the store: the lines say "nothing there" and offer nothing (Day 4: the drawn order)', x['rows']['sc'][1:]==['nothing there',''] and x['rows']['mv'][1:]==['nothing there',''] and x['rows']['d4'][1]=='the round has started', x['rows'])
    # ---- full screen and Japanese
    put(R,tr,docs); board(tr); tr.wait_for_timeout(400)
    tr.evaluate("document.querySelector('[data-fs=\"#sc-page\"]').click()"); tr.wait_for_timeout(600); f=rs()['shown']; tr.keyboard.press('Escape'); tr.wait_for_timeout(400)
    ok('the block is not shown when the Scoreboard is projected on the full screen', f=='none' and rs()['shown']!='none', f)
    tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1500); x=rs()
    ok('Japanese: the block is in Japanese', x['rows']['sc'][0]=='ゲームのスコア · 1〜3日目' and x['rows']['sc'][1]=='スコア 6 件' and x['rows']['mv'][1]=='付与 3 件' and x['rows']['d4'][1]=='シート 4 枚 · 決定戦の投票 2 票 · ラウンドは締め切り済み' and x['rows']['d4'][2]=='削除する', x['rows'])
    dash()
    tr.evaluate("(()=>{const b=document.querySelector('[data-bd-rv=\"open\"][data-team=\"T1\"]'); b&&b.click()})()"); tr.wait_for_timeout(1200)
    t=tr.evaluate("document.querySelector('main').innerText").replace('\n',' ')
    ok('Japanese, Scores view: "from N teams", the sentence under the table and the names after "No sheet yet from" are in Japanese', 'チームから' in t and 'from 2 teams' not in t and 'The trainer does not score' not in t and 'トレーナーは採点しません。シートは届いた時点で集計されます' in t and 'シート未提出： チーム 5, チーム 6, チーム 7, チーム 8.' in t, t[t.find('評価'):t.find('評価')+500])
    tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1200)
    print('errs',tr.errs[:3],jd.errs[:3]); ok('no page error on either machine', not tr.errs and not jd.errs, (tr.errs[:2],jd.errs[:2])); R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
