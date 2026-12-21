"""t_tie688.py (v688): ties are shown as ties; only whole scores 0-5 count; the line under the score row names the right award."""
import sys, json; sys.path.insert(0,'/home/claude/tests')
from win_lib import *
OUT='/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/'
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:700]); sys.stdout.flush()
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); board(tr)
    def show(d): put(R,tr,d); return board(tr)
    base=dict([sc('E1',t,3) for t in TEAMS])
    d=dict(base); d.update(dict([sc('E2','T5',5),sc('E2','T3',5)])); b=show(d); a=b['aw']['Best Game Team · Days 1–3']['b']
    ok('Best Game Team, Team 3 and Team 5 equal at 8: shown as a tie with both names', a=='Tie · Team 3 & Team 5 · 8', a)
    d=dict(base); d.update(dict([sc('E2','T5',5)])); b=show(d); a=b['aw']['Best Game Team · Days 1–3']['b']; ok('one team ahead: one name, as before', a=='Team 5 · 8', a)
    b=show(dict(base)); a=b['aw']['Best Game Team · Days 1–3']['b']; ok('all eight teams equal: a tie naming the eight', a.startswith('Tie · Team 1 & Team 2') and a.endswith('Team 8 · 3'), a)
    d=dict([mv(1,'T4','Ken T',3),mv(2,'T2','Aiko S',3),mv(3,'T1','Mio',2)]); b=show(d); a=b['aw']['Most Valuable Player (MVP)']['b']; st=[r[0] for r in b['mvp']['r']]
    ok('Most Valuable Protector, two players equal at 3: a tie with both names; both have the star in the table, the third has none', a in ('Tie · Ken T (Team 4) & Aiko S (Team 2) · 3','Tie · Aiko S (Team 2) & Ken T (Team 4) · 3') and sorted(st)==sorted(['★ Ken T','★ Aiko S','Mio']), (a,st))
    d=dict([mv(1,'T4','Ken T',3),mv(2,'T2','Aiko S',2)]); b=show(d); a=b['aw']['Most Valuable Player (MVP)']['b']; ok('one player ahead: one name, as before', a=='Ken T (Team 4) · 3', a)
    d=dict([rv('T1','T2',60),rv('T3','T2',60),rv('T1','T4',60),rv('T2','T4',60),rv('T1','T3',40)]); b=show(d); a=b['aw']['Top Protector Award']
    ok('Top Protector, Team 2 and Team 4 equal at 60, no showdown: a tie with both names and "a tie: start the showdown"', a['b']=='Tie · Team 2 & Team 4 · 60' and 'a tie: start the showdown' in a['note'], a)
    tr.screenshot(path=OUT+'v688_ties.png')
    d2=dict(d); d2['wb/_round']={'game':'D4-P','show':{'teams':['T2','T4'],'open':True,'done':False,'winner':None}}; b=show(d2); a=b['aw']['Top Protector Award']
    ok('showdown open: still a tie, "showdown in progress"', a['b']=='Tie · Team 2 & Team 4 · 60' and 'showdown in progress' in a['note'] and 'start the showdown' not in a['note'], a)
    d2['wb/_round']={'game':'D4-P','show':{'teams':['T2','T4'],'open':False,'done':True,'winner':None}}; b=show(d2); a=b['aw']['Top Protector Award']
    ok('vote closed and still equal: a tie, "still equal after the vote: the trainer decides"', a['b']=='Tie · Team 2 & Team 4 · 60' and 'the trainer decides' in a['note'], a)
    d2['wb/_round']={'game':'D4-P','show':{'teams':['T2','T4'],'open':False,'done':True,'winner':'T4'}}; b=show(d2); a=b['aw']['Top Protector Award']
    ok('showdown won by Team 4: one name, "won in a showdown with Team 2"', a['b']=='Team 4 · 60' and 'won in a showdown with' in a['note'] and 'Team 2' in a['note'], a)
    d=dict([rv('T1','T2',61),rv('T1','T4',60)]); b=show(d); a=b['aw']['Top Protector Award']; ok('one team ahead: one name, no tie text', a['b']=='Team 2 · 61' and 'tie' not in a['note'].lower(), a)
    d={'scores/E1__T1':{'id':'E1__T1','game':'E1','team':'T1','score':9,'t':'x'},'scores/E1__T2':{'id':'E1__T2','game':'E1','team':'T2','score':'4','t':'x'},'scores/E1__T3':{'id':'E1__T3','game':'E1','team':'T3','score':-2,'t':'x'},'scores/E1__T4':{'id':'E1__T4','game':'E1','team':'T4','score':2.5,'t':'x'},'scores/E1__T5':{'id':'E1__T5','game':'E1','team':'T5','score':0,'t':'x'},'scores/E1__T6':{'id':'E1__T6','game':'E1','team':'T6','score':5,'t':'x'}}
    b=show(d); h=b['team']['h']; got={x[0]:(x[h.index('E1')],x[h.index('Running')]) for x in b['team']['r']}
    ok('scores of 9, "4" as text, -2 and 2.5 are left out (·, total 0); 0 and 5 count', all(got['Team %d'%i]==('·','0') for i in (1,2,3,4)) and got['Team 5']==('0','0') and got['Team 6']==('5','5') and b['aw']['Best Game Team · Days 1–3']['b']=='Team 6 · 5', got)
    put(R,tr,{}); tr.evaluate("(()=>{const b=document.querySelector('[data-gm-pick=E4]'); b&&b.click()})()"); tr.wait_for_timeout(800); t=tr.evaluate("(document.getElementById('sc-msg')||{}).textContent||''")
    ok('the line under the score row names Best Game Team and the Top Protector Award, not Most Valuable Protector', t=='Counts toward Best Game Team · Days 1–3; the Day 4 peer scores decide the Top Protector Award.', t)
    tr.evaluate("localStorage.setItem('usm-lang','ja')"); R.reload(tr); d=dict(base); d.update(dict([sc('E2','T5',5),sc('E2','T3',5),rv('T1','T2',60),rv('T1','T4',60),mv(1,'T4','Ken T',3),mv(2,'T2','Aiko S',3)])); put(R,tr,d); tr.wait_for_timeout(400)
    tr.evaluate("document.getElementById('m-games').click()"); tr.wait_for_timeout(700); tr.evaluate("(()=>{const b=document.querySelector('[data-gm-pick=BOARD]'); b&&b.click()})()"); tr.wait_for_timeout(1200)
    ja=tr.evaluate("[...document.querySelectorAll('.sc-aw')].map(a=>a.querySelector('b').textContent.trim()+' | '+a.querySelector('.gm-muted').textContent.trim().slice(-22))")
    ok('Japanese: the three ties read 同点 with チーム names', all(x.startswith('同点 · ') for x in ja) and 'チーム 3 & チーム 5' in ja[2] and 'チーム 2 & チーム 4' in ja[0] and '決定戦を開始' in ja[0], ja)
    tr.screenshot(path=OUT+'v688_ties_ja.png')
    ok('no page error', not tr.errs, tr.errs[:3]); R.close()
print(f'{sum(OKS)}/{len(OKS)}'); sys.exit(0 if all(OKS) else 1)
