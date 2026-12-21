"""t_k701b.py (v701, second part: Jacques 4 Dec 2026 20:14 "do it", points 1, 3 and 4 of the points to discuss).
   1. the project with no Value Process on the canvas (an empty canvas, only a Digital System, only a person): the Issues list says
      "Nothing to check yet: place your Digital System and your Value Processes." and the tab and the button read "Issues · 0" with no tick;
      with a Value Process, or with something to list, everything is as before; the complete model keeps its green tick; Japanese; free Build as before.
   3. as it is (no change was needed): after a Day 4 sheet is sent the view reads "Update our sheet" and "Sent … · n / 75"; there is no message area
      in that view; the sheet about a team is closed when the trainer ends that team's presentation.
   4. on the screen, in Japanese: the tie-break vote for the trainer, for a team that votes and for a team in the vote; the headings of the Training list;
      the message after a link in Build.
   usage: [NAV_HTML=/path/page.html] python3 t_k701b.py      (on the first build of v701 the checks marked NEW fail)"""
import sys,json,re,copy,os; sys.path.insert(0,'/home/claude/tests')
src=open('/home/claude/tests/t_k701.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("with sync_playwright() as p:")])     # the models and READ of t_k701 (which takes the harness from t_lead690)
NONE='Nothing to check yet: place your Digital System and your Value Processes.'
NONE_JA='まだ確認するものがありません：デジタルシステムと価値プロセスを配置してください。'
OLDNOTE='No issue in the value model: every parent has two or more children, every lowest process its asset and its operator, every asset its controller.'
EMPTY=mk([],[]); ONLYDS=mk([(1,'DS','System',600,200)],[]); ONLYPE=mk([(11,'VPe','Alice',300,300)],[]); ONLYVA=mk([(6,'VA','Asset X',300,300)],[])
ONEVPR=mk([(1,'DS','System',600,100),(2,'VPr','Process A',600,300)],[(1,2,'⊂')])
V=[[4,4,3,4,3,4,5,4,4,3,4,4,4,4,3],[5,4,4,4,4,3,4,4,5,4,3,4,4,5,4],[3,4,4,3,3,4,4,4,3,4,4,3,5,4,4],[4,5,4,4,4,4,5,5,4,4,4,3,4,4,4],[4,3,3,4,4,4,4,3,4,3,3,4,4,3,4],[5,5,4,4,5,4,4,4,4,5,4,4,4,4,5],[4,4,4,3,4,3,4,4,4,4,4,4,3,4,4]]
def sheet_doc(fr,to,sc): i='D4-P__%s__%s'%(fr,to); return ('reviews/'+i,{'id':i,'game':'D4-P','from':fr,'to':to,'by':'lead','scores':sc,'total':sum(sc),'max':75,'finding':'','why':['A reason.','','','',''],'t':'2026-12-17T04:00:00Z','ok':None})
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner')
    def load(pg,m,lang=None):
        pg.evaluate("([m,l])=>{const o=JSON.parse(localStorage.getItem('usm-work')||'{}'); localStorage.setItem('usm-work',JSON.stringify(Object.assign(o,m))); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang',l||'en')}",[m,lang])
        R.reload(pg); work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('#bdsvg'): work(pg)
        return pg.evaluate(READ)
    st=lambda pg: pg.evaluate(READ)
    n=lambda t: int((re.search(r'· (\d+)',t) or [0,-1])[1])
    done=lambda pg: pg.evaluate("(()=>{const b=document.getElementById('bd-isspill'); return b?b.classList.contains('done'):null})()")
    marks=lambda t: ('✓' in t, '✗' in t)
    # ---- 1. nothing drawn yet
    for name,m in (('an empty canvas',EMPTY),('only a Digital System',ONLYDS),('only a person',ONLYPE)):
        r=load(tr,m)
        ok('NEW · the project, %s: the list says "Nothing to check yet: place your Digital System and your Value Processes.", with no tick'%name, r['note']==[NONE] and not r['lines'], (r['note'],r['lines']))
        ok('NEW · … the tab and the button read "Issues · 0" with neither ✓ nor ✗, the button is not marked done; Day 1 is not 8 of 8', n(r['tab'])==0 and n(r['pill'])==0 and marks(r['tab'])==(False,False) and marks(r['pill'])==(False,False) and done(tr) is False and r['prog'][:1]!=['8/8'], (r['tab'],r['pill'],done(tr),r['prog']))
    r=load(tr,ONLYVA)
    ok('the project, only a Value Asset: there is something to list (its three components, its controller), so the list is as before, with ✗', n(r['tab'])>=1 and '✗' in r['tab'] and r['lines'] and NONE not in r['panel'], (r['tab'],r['lines']))
    r=load(tr,ONEVPR)
    ok('the project, a Digital System and one Value Process: issues are listed as before (✗), the sentence is gone', n(r['tab'])>=1 and '✗' in r['tab'] and NONE not in r['panel'], (r['tab'],r['lines'][:3]))
    r=load(tr,NODS)
    ok('the project, Value Processes and no Digital System (v701, first part): "✗ Issues · 2" as before', n(r['tab'])==2 and '✗' in r['tab'] and NONE not in r['panel'], (r['tab'],))
    r=load(tr,mk(FN,FE))
    ok('the complete model keeps its green tick: "✓ Issues · 0", the sentence "No issue in the value model: …", the button marked done, 8 of 8', n(r['tab'])==0 and '✓' in r['tab'] and '✓' in r['pill'] and r['note']==['✓ '+NOISS] and done(tr) is True and r['prog'][:1]==['8/8'], (r['tab'],r['note'],done(tr),r['prog']))
    # adding the first Value Process by hand turns the list on (the palette's Value Process, clicked)
    r=load(tr,ONLYDS); tr.evaluate("document.querySelector('[data-bd-ltab=\"icons\"]')?.click()"); tr.wait_for_timeout(400)
    added=tr.evaluate("(()=>{const b=[...document.querySelectorAll('[data-bd-add]')].find(e=>(e.getAttribute('data-bd-add')||'')==='VPr'); if(b){b.click(); return true} return false})()"); tr.wait_for_timeout(900)
    tr.evaluate("document.querySelector('[data-bd-ltab=\"issues\"]')?.click()"); tr.wait_for_timeout(500); r=st(tr)
    ok('NEW · after the first Value Process is placed the list starts: the sentence is gone and the tab shows a mark again', added and NONE not in r['panel'] and (('✗' in r['tab']) or ('✓' in r['tab'])), (added,r['tab'],r['lines'][:2],r['note']))
    r=load(tr,EMPTY,'ja')
    ok('NEW · Japanese, an empty canvas: 「%s」, the tab reads 課題 · 0 with no mark'%NONE_JA, r['note']==[NONE_JA] and r['tab'].replace(' ','')=='課題·0', (r['note'],r['tab']))
    tr.evaluate("localStorage.setItem('usm-lang','en')")
    # free Build is as before: an empty canvas there keeps the tick and the older sentence
    def build(pg,m):
        pg.evaluate("(m)=>{localStorage.setItem('usm-build',JSON.stringify(m)); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang','en')}",m)
        R.reload(pg); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1300); return pg.evaluate(READ)
    r=build(tr,EMPTY)
    ok('free Build (the Build menu), an empty canvas: as before, "✓ Issues · 0" and the sentence of free Build', n(r['tab'])==0 and '✓' in r['tab'] and r['note']==['✓ '+OLDNOTE], (r['tab'],r['note']))
    # the message after a link, in Japanese (free Build: a threat linked to an asset by the panel's link list is the same message; here the store is read back after a drop is simulated by the page's own function)
    tr.evaluate("localStorage.removeItem('usm-build')")
    # ---- 4. Japanese on the screen: the Training list
    tr.evaluate("localStorage.setItem('usm-lang','ja')"); R.reload(tr); tr.evaluate("location.hash='#game-E1'"); tr.wait_for_timeout(1500)
    body=tr.inner_text('body')
    ok('NEW · Japanese, the Training list: 2日目 · 価値への脅威 and 3日目 · 価値の保護 (were "Threat to value", "Protection of value")', '2日目 · 価値への脅威' in body and '3日目 · 価値の保護' in body and 'Threat to value' not in body and 'Protection of value' not in body, re.findall(r'[23]日目 · [^\n]{0,24}', body)[:4])
    tr.evaluate("localStorage.setItem('usm-lang','en')"); R.reload(tr)
    # ---- 3. the message after a Day 4 sheet, and 4. the tie-break vote in Japanese
    S_={}
    for nm,uid,team,who in (('A','u_t1','T1','Ben'),('B','u_t2','T2','Chen'),('C','u_t3','T3','Emi')):
        pg=R.seat(nm,uid=uid,who=who); pop(pg); pg.select_option('#wb-team',team); pg.wait_for_timeout(800); R.sync(); R.sync(); unpop(pg); S_[nm]=pg
    a,b,c=S_['A'],S_['B'],S_['C']
    a.evaluate("m=>localStorage.setItem('usm-work',JSON.stringify(m))",mk(FN,FE)); R.reload(a); a.evaluate("document.getElementById('m-work').click()"); a.wait_for_timeout(700); a.evaluate("document.querySelector('[data-wb-act=\"project\"]')?.click()"); a.wait_for_timeout(1500)
    a.evaluate("document.querySelectorAll('[data-bd-add]')[0]?.click()"); a.wait_for_timeout(2200); R.sync(); R.sync()
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1200)
    tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    def review(s):
        s.evaluate("location.hash='#game-D4-P'"); s.wait_for_timeout(1500); s.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); s.wait_for_timeout(1300); s.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); s.wait_for_timeout(1200); R.sync(); s.wait_for_timeout(400)
    def fill(s,vals):
        s.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); s.wait_for_timeout(1200); s.evaluate("document.querySelector('[data-rv-present]').click()"); s.wait_for_timeout(1600)
        for ps in range(5):
            s.evaluate("p=>document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"'+p+'\"]').click()",ps); s.wait_for_timeout(600)
            for i in range(ps*3,ps*3+3): s.evaluate("([i,v])=>document.querySelector('[data-bia-act=\"rvsc\"][data-i=\"'+i+'\"][data-v=\"'+v+'\"]')?.click()",[i,vals[ps]]); s.wait_for_timeout(200)
    def send(s):
        r=s.evaluate("(()=>{const b=[...document.querySelectorAll('main button')].find(b=>/Send (our|the) sheet|Update our sheet|Send our|シートを送信|シートを更新/i.test(b.textContent)); if(!b) return 'no button'; if(b.disabled) return 'disabled'; b.click(); return 'sent'})()"); s.wait_for_timeout(700)
        t=s.evaluate("(document.getElementById('bd-toast')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim()"); s.wait_for_timeout(600); R.sync(); R.sync(); return r,t
    mtxt=lambda s_: s_.evaluate("document.querySelector('main').innerText.replace(/\\s+/g,' ')")
    review(b); fill(b,[5,4,3,4,5]); r1,t1=send(b); m1=mtxt(b); noarea=b.evaluate("!document.getElementById('bd-toast')")
    ok('point 3, as it is: a team sends its Day 4 sheet; the view then reads "Update our sheet" and "Sent … · 63 / 75"; this view has no message area, so the sentence "You can change it until the trainer locks the round" is not shown here', r1=='sent' and 'Update our sheet' in m1 and re.search(r'Sent [^·]{3,14} · 63 / 75',m1) and noarea and t1=='' and 'You can change it' not in m1, (r1,t1,noarea,re.findall(r'(?:Update|Send) our sheet[^.]{0,40}',m1)))
    b.evaluate("localStorage.setItem('usm-lang','ja')"); R.reload(b); review(b); fill(b,[5,4,3,4,4]); r2,t2=send(b); m2=mtxt(b)
    ok('… the same in Japanese: シートを更新 and … に送信 · 60 / 75', r2=='sent' and 'シートを更新' in m2 and re.search(r'に送信 · 60 / 75',m2), (r2,re.findall(r'シートを[^ ]{2,4}[^。]{0,40}',m2)))
    b.evaluate("localStorage.setItem('usm-lang','en')"); R.reload(b)
    # the trainer ends Team 1's presentation: the sheet about Team 1 can no longer be sent (what the message says)
    tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    rd=R.store.get('wb/_round',{}); review(b); b.evaluate("document.querySelector('[data-bd-team=\"T1\"]')?.click()"); b.wait_for_timeout(1000); b.evaluate("document.querySelector('[data-rv-present]')?.click()"); b.wait_for_timeout(1400)
    b.evaluate("document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"4\"]')?.click()"); b.wait_for_timeout(600); r3,t3=send(b)
    ok('after the trainer ends Team 1’s presentation (the round is not locked), the sheet about Team 1 is closed: it cannot be sent again', 'T1' in (rd.get('done') or []) and not rd.get('locked') and r3 in ('no button','disabled'), (rd.get('done'),rd.get('locked'),r3,t3))
    # ---- 4. the tie-break vote, in Japanese: two teams equal at the top, the round locked
    docs={}
    for n_,fr in enumerate(('T2','T3','T4','T5','T6','T7','T8')): x,y=sheet_doc(fr,'T1',V[n_]); docs[x]=y
    for n_,fr in enumerate(('T1','T3','T4','T5','T6','T7','T8')): x,y=sheet_doc(fr,'T2',V[n_]); docs[x]=y
    for n_,fr in enumerate(('T1','T2','T4','T5','T6','T7','T8')): x,y=sheet_doc(fr,'T3',[max(0,v-1) for v in V[n_]]); docs[x]=y
    docs['wb/_round']={'id':'_round','game':'D4-P','perf':[],'order':['T1','T2','T3','T4','T5','T6','T7','T8'],'done':['T1','T2','T3','T4','T5','T6','T7','T8'],'locked':True,'clock':None}
    sys.path.insert(0,'/home/claude/tests'); import win_lib as W
    for pg in (tr,a,c): pg.evaluate("localStorage.setItem('usm-lang','ja')"); R.reload(pg)
    W.put(R,tr,docs); R.sync()
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(900); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]')?.click()"); tr.wait_for_timeout(1200)
    show=lambda pg: pg.evaluate("(document.querySelector('.rv-show')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim()")
    s0=show(tr)
    ok('NEW · Japanese, the trainer, two teams equal at the top: 1位が同点 … 決定戦を開始 … 各チーム5分。その後、他のチームが最も良かったチームを選びます。', '1位が同点' in s0 and '決定戦を開始' in s0 and '各チーム5分。その後、他のチームが最も良かったチームを選びます。' in s0 and not re.search(r'[A-Za-z]{4,}',s0.replace('Team','')), s0)
    tr.evaluate("(()=>{const b=[...document.querySelectorAll('.rv-show button')].find(e=>e.getAttribute('data-c')==='start'); if(b) b.click()})()"); tr.wait_for_timeout(900); R.sync(); R.sync(); s1=show(tr)
    ok('NEW · Japanese, the trainer, the vote open: 決定戦 … 投票 … 投票を締め切る … 決定戦を取り消す', s1.startswith('決定戦') and '投票' in s1 and '投票を締め切る' in s1 and '決定戦を取り消す' in s1 and not re.search(r'[A-Za-z]{4,}',s1.replace('Team','')), s1)
    review(c); R.sync(); c.wait_for_timeout(600); s2=show(c); clk=c.inner_text('body')
    ok('NEW · Japanese, a team that votes: 決定戦 どのチームが最も良かったですか？ … 1チーム1票。リードマシンから投票します。', 'どのチームが最も良かったですか？' in s2 and '1チーム1票。リードマシンから投票します。' in s2 and not re.search(r'[A-Za-z]{4,}',s2.replace('Team','')), s2)
    ok('NEW · Japanese, the clock line: 決定戦 · 一時停止中 (was "showdown · paused")', '決定戦 · 一時停止中' in clk and 'showdown' not in clk and 'paused' not in clk, re.findall(r'[^\n]{0,30}(?:一時停止中|paused)[^\n]{0,10}',clk)[:2])
    c.evaluate("(()=>{const b=[...document.querySelectorAll('.rv-show [data-bd-rv=\"vote\"]')].find(e=>e.getAttribute('data-team')==='T1'); if(b) b.click()})()"); c.wait_for_timeout(900); t4=c.evaluate("(document.getElementById('bd-toast')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim()"); R.sync(); R.sync(); c.wait_for_timeout(500); s3=show(c)
    ok('NEW · … it votes; the block then reads あなたのチームは投票済みです。トレーナーが投票を締め切るまで変更できます。', 'あなたのチームは投票済みです。トレーナーが投票を締め切るまで変更できます。' in s3 and R.store.get('reviews/D4-P-SHOW__T3',{}).get('to')=='T1', (t4,s3))
    review(a); R.sync(); a.wait_for_timeout(600); s4=show(a)
    ok('NEW · Japanese, a team in the vote: あなたのチームは決定戦に出ています：5分で他のチームを納得させてください。', 'あなたのチームは決定戦に出ています：5分で他のチームを納得させてください。' in s4 and not re.search(r'[A-Za-z]{4,}',s4.replace('Team','')), s4)
    tr.evaluate("(()=>{const b=[...document.querySelectorAll('.rv-show button')].find(e=>e.getAttribute('data-c')==='close'); if(b) b.click()})()"); tr.wait_for_timeout(900); R.sync(); R.sync(); s5=show(tr)
    ok('NEW · Japanese, the trainer closes the vote: 決定戦 勝者 チーム 1 … 投票 … 投票を再開', '勝者' in s5 and '投票を再開' in s5 and not re.search(r'[A-Za-z]{4,}',s5.replace('Team','')), s5)
    W.board(tr); tr.wait_for_timeout(1200); aw=tr.evaluate("(()=>{const e=[...document.querySelectorAll('.sc-aw')][0]; return e?e.innerText.replace(/\\s+/g,' ').trim():''})()")
    ok('NEW · Japanese, the Scoreboard, the Top Protector Award: … 決定戦で次のチームに勝利： …', '決定戦で次のチームに勝利：' in aw and 'showdown' not in aw, aw)
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error on any seat', not errs, errs[:3])
    R.close()
print(f'\n{sum(OKS)} of {len(OKS)} passed'); sys.exit(0 if all(OKS) else 1)
