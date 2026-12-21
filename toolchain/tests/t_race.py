"""t_race.py (v674): E1-E3 are timed Build races: check sets, COMPLETE, the race view of the trainer and TAs, the Games text."""
import sys,re,json; sys.path.insert(0,'/home/claude/tests')
from seats import *
OKS=[]
def ok(n,c,i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL',n,'' if c else '-> '+str(i)[:800]); sys.stdout.flush()
SHOT=sys.argv[1] if len(sys.argv)>1 else ''
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(600)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(200)
N=lambda L:[{"id":i,"t":t,"label":l,"x":x,"y":y} for i,t,l,x,y in L]
E_=lambda L,b=100:[{"id":b+k,"f":f,"t":t,"n":n} for k,(f,t,n) in enumerate(L)]
VN=[(1,'DS','Bank',300,80),(2,'VPr','Payments',180,220),(3,'VPr','Onboarding',420,220),(4,'VA','Ledger',300,380),(5,'VPe','Operations',560,300),(6,'VC','Ledger code',160,540),(7,'VD','Ledger data',300,540),(8,'VH','Ledger hardware',440,540),(9,'VPe','Engineers',300,680)]  # v681: every asset has its three components; one person operates, another controls
VE=[(1,2,'⊂'),(1,3,'⊂'),(4,2,'1.1'),(4,3,'1.1'),(5,2,'1.2'),(5,3,'1.2'),(6,4,'1.1'),(7,4,'1.1'),(8,4,'1.1'),(9,6,'1.3'),(9,7,'1.3'),(9,8,'1.3')]
SN=[(11,'SS','SOC',900,80),(12,'SPr','Monitoring',780,220),(13,'SPr','Response',1020,220),(14,'SA','SIEM',900,380),(15,'SPe','Analyst',1140,300),(16,'SC','SIEM code',760,540),(17,'SD','SIEM data',900,540),(18,'SH','SIEM hardware',1040,540),(19,'SPe','SIEM administrators',900,680)]
SE=[(11,12,'⊂'),(11,13,'⊂'),(14,12,'3.3'),(14,13,'3.3'),(15,12,'3.4'),(15,13,'3.4'),(16,14,'3.3'),(17,14,'3.3'),(18,14,'3.3'),(19,16,'3.5'),(19,17,'3.5'),(19,18,'3.5')]
PN=[(21,'TV','Fraud ring',600,80),(22,'SPo','Policy',600,480),(23,'VER','Auditor',780,520),(24,'REP','Reporter',1020,520)]
PE=[(21,4,'2.1'),(22,1,'3.1'),(12,4,'3.6'),(23,12,'4.1'),(24,22,'4.2')]
def model(nodes,edges): return {"nodes":N(nodes),"edges":E_(edges),"seq":400,"title":"","frozen":False,"vb":None}
M1=model(VN,VE); M2=model(SN,SE); M3=model(VN+SN+PN,VE+SE+PE); MP=model(VN[:2],VE[:1])
def game(pg,gid):
    pg.click('#m-games'); pg.wait_for_timeout(900)
    pg.evaluate("(g)=>{const b=[...document.querySelectorAll('button')].find(b=>b.querySelector('.gm-badge,.gm-id,span')&&b.textContent.trim().startsWith(g)&&b.className.includes('gm')); if(b) b.click()}",gid); pg.wait_for_timeout(600)
def canvas(pg): pg.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); pg.wait_for_timeout(900)
def seed(R,pg,m,gid):
    pg.evaluate("(m)=>{localStorage.setItem('usm-build',JSON.stringify(m)); localStorage.removeItem('usm-race-done')}",m); R.reload(pg); game(pg,gid); canvas(pg); R.sync()
bar=lambda pg: pg.evaluate("(()=>{const e=document.getElementById('race-bar'); return e&&!e.hidden?e.innerText.replace(/\\s+/g,' ').trim():''})()")
cnt=lambda pg: pg.evaluate("(()=>{const e=document.querySelector('#race-bar .race-n'); return e?e.innerText.replace(/\\s+/g,' ').trim():''})()")
go=lambda pg: pg.evaluate("(()=>{const b=document.querySelector('[data-bd-act=\"race-complete\"]'); return b?(b.disabled?'disabled':'enabled'):'none'})()")
board=lambda pg: pg.evaluate("[...document.querySelectorAll('#race-board tbody tr')].map(r=>[...r.children].map(c=>c.innerText.replace(/\\s+/g,' ').trim()))")
with sync_playwright() as p:
    R=Room(p); tr=R.seat('trainer',owner=True,uid='u_owner'); a=R.seat('A',uid='u_t1'); b=R.seat('B',uid='u_t2'); c=R.seat('C',uid='u_t1')
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    pick(a,'T1'); pick(b,'T2'); pick(c,'T1')
    # ---- the Games page
    game(a,'E1'); t=a.evaluate("document.getElementById('detail').innerText")
    ok('Training > E1 is named "Digital System race", a Build race', 'Digital System race' in t and 'Build race' in t and 'how the race runs' in t.lower(), t[:400])
    ok('it lists the eight checks of the race', a.evaluate("document.querySelectorAll('.race-rules li').length")==8 and 'Every code, data and hardware controlled by a person (1.3)' in t and 'A person operates or controls, not both' in t, t[-900:])
    ok('the frame is Launch 1 · Build 7 · COMPLETE & freeze 1 · Defend & review 5 · Reset 1', all(x in t for x in ('Launch','Build','COMPLETE & freeze','Defend & review','Reset')) and a.evaluate("document.getElementById('gm-time').textContent")=='15:00', t[:600])
    if SHOT: a.screenshot(path=SHOT+'_games_e1.png',full_page=False)
    game(a,'E2'); t2=a.evaluate("document.getElementById('detail').innerText"); game(a,'E3'); t3=a.evaluate("document.getElementById('detail').innerText")
    ok('E2 is "Security System race" with its eight security checks; E3 is "Protect it" with E1 + E2 + five PAE checks', 'Security System race' in t2 and 'Every security code, data and hardware controlled by a person (3.5)' in t2 and 'Protect it' in t3 and 'Every check of E1' in t3 and 'The Reporter reports to the Security Policy (4.2)' in t3, (t2[:200],t3[:200]))
    allt=a.evaluate("(()=>{document.querySelector('[data-gm=\"HOW\"],[data-gm-how]')?.click(); return document.body.innerText})()")
    ok('nothing says "to be determined" any more', 'to be determined' not in (t+t2+t3+allt).lower(), [x for x in (t+t2+t3+allt).split('\n') if 'to be determined' in x.lower()][:3])
    # ---- practice: the check sets, before any race
    seed(R,a,M1,'E1'); x=bar(a); ok('E1 check set: a complete Digital System is 8 of 8 (practice, no race started)', cnt(a).replace(' ','') in ('✓8of8',) and 'has not started' in x and go(a)=='none', (cnt(a),x[:200]))
    seed(R,a,M2,'E2'); ok('E2 check set: a complete Security System is 8 of 8', cnt(a).replace(' ','')=='✓8of8', (cnt(a),bar(a)[:700]))
    seed(R,a,M1,'E2'); ok('E2 on a canvas with only the Digital System: 0 of 8', cnt(a).replace(' ','')=='✗0of8', cnt(a))
    seed(R,a,M3,'E3'); ok('E3 check set: both systems connected by one end-to-end PAE is 21 of 21', cnt(a).replace(' ','')=='✓21of21', (cnt(a),bar(a)[:1500]))
    if SHOT: a.screenshot(path=SHOT+'_e3_practice.png')
    seed(R,a,model(VN+SN,VE+SE),'E3'); ok('E3 without the PAE links: 16 of 21', cnt(a).replace(' ','')=='✗16of21', cnt(a))
    # ---- the race
    seed(R,a,M1,'E1'); seed(R,b,MP,'E1'); game(c,'E1'); canvas(c)
    game(tr,'E1'); canvas(tr); tr.evaluate("document.querySelector('[data-bd-view=\"board\"]').click()"); tr.wait_for_timeout(700)
    t=tr.evaluate("(document.getElementById('race-board')||{}).innerText||''"); ok('trainer, Judge board: the race view, "No race has been started yet", Start the race', 'No race has been started yet' in t and tr.evaluate("!!document.querySelector('[data-bd-act=\"race-start\"]')"), t)
    ok('a team machine has no start button', not a.evaluate("!!document.querySelector('[data-bd-act=\"race-start\"]')"))
    tr.select_option('#race-game','E1'); tr.evaluate("document.querySelector('[data-bd-act=\"race-start\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync(1800); R.sync()
    rc=R.store.get('wb/_race') or {}; ok('Start writes the race for everyone (wb/_race: game E1, start time, on)', rc.get('game')=='E1' and rc.get('on') is True and rc.get('at'), rc)
    xa=bar(a); ok('team 1 lead: the bar shows the shared clock (Launch), 8 of 8 and COMPLETE enabled', 'Launch' in xa and cnt(a).replace(' ','')=='✓8of8' and go(a)=='enabled', (xa[:200],go(a)))
    ok('team 2 lead (2 of 8): COMPLETE is refused', go(b)=='disabled' and cnt(b).startswith('✗'), (cnt(b),go(b)))
    ok('a member machine of team 1: COMPLETE is refused, "Only the lead machine…"', go(c)=='disabled' and 'Only the lead machine' in bar(c), bar(c)[:300])
    if SHOT: b.screenshot(path=SHOT+'_team_building.png')
    # v675: a team whose lead is not assigned cannot call COMPLETE from any machine
    d=R.seat('D',uid='u_t3'); pick(d,'T3'); seed(R,d,M1,'E1')
    rel={'team':'T3','dev':'','who':'','released':'2026-11-26T00:00:00.000Z','held':True}; R.store['lead/T3']=rel; nob={'team':'T3','nodes':[],'edges':[],'seq':1,'updated':'2026-11-26T00:00:00.000Z'}; R.store['builds/T3']=nob   # v690: a machine of a team with no lead no longer writes the team's model, so the test itself puts the model of a team that never had a lead (before, the page overwrote it)
    for s_ in R.seats: s_.evaluate("([p,j])=>window.__dbrecv&&window.__dbrecv(p,j)",['lead/T3',json.dumps(rel)]); s_.evaluate("([p,j])=>window.__dbrecv&&window.__dbrecv(p,j)",['builds/T3',json.dumps(nob)])
    d.wait_for_timeout(600); d.evaluate("window.__keepalive=1"); R.sync(1800); R.sync(); xd=bar(d); d3=R.store.get('builds/T3') or {}
    ok('a team with no lead machine: 8 of 8 but COMPLETE is refused, with "Your team has no lead machine yet"; nothing counts for the race', go(d)=='disabled' and 'no lead machine yet' in xd and cnt(d).replace(' ','')=='✓8of8' and not d3.get('rat'), (go(d),xd[:300],{k:d3.get(k) for k in ('rat','rn')}, d.evaluate("(document.getElementById('tmhud')||{}).innerText")))
    R.sync(1800); R.sync(); rows=board(tr)
    ok('race view before any COMPLETE: every team listed, team 1 "8 of 8", team 2 its count, both building', len(rows)==8 and any('8 of 8' in r[2] and r[3]=='building' for r in rows) and any(re.search(r'[1-7] of 8',r[2]) for r in rows) and sum('Not on the team canvas yet' in r[2] for r in rows)==6 and 'Team 3' in [r[1] for r in rows if 'Not on' in r[2]], rows)
    a.wait_for_timeout(1200); a.evaluate("document.querySelector('[data-bd-act=\"race-complete\"]').click()"); a.wait_for_timeout(800); R.sync(1800); R.sync(); R.sync()
    xa=bar(a); d1=R.store.get('builds/T1') or {}
    ok('team 1 calls COMPLETE: its model is frozen, the time is recorded and shown', re.search(r'COMPLETE 0:\d\d',xa) and d1.get('frozen') is True and d1.get('rdone') and d1.get('rat')==rc['at'] and d1.get('rn')==8, (xa[:200],{k:d1.get(k) for k in ('frozen','rdone','rat','rn','rN')}))
    rows=board(tr); rc=R.store.get('wb/_race') or {}
    ok('race view: team 1 is first, with its COMPLETE time; the trainer\'s clock stamps the finish', rows[0][0]=='1' and re.search(r'0:\d\d',rows[0][3]) and 'T1' in (rc.get('fin') or {}), (rows[:2],rc))
    if SHOT: tr.screenshot(path=SHOT+'_race_view.png')
    # team 2 finishes its system
    b.evaluate("(m)=>localStorage.setItem('usm-build',JSON.stringify(m))",M1); R.reload(b); game(b,'E1'); canvas(b); R.sync(1800); R.sync()
    ok('team 2, now 8 of 8, may call COMPLETE', go(b)=='enabled', (cnt(b),go(b)))
    b.evaluate("document.querySelector('[data-bd-act=\"race-complete\"]').click()"); b.wait_for_timeout(800); R.sync(1800); R.sync(); R.sync(); rows=board(tr)
    ok('finishing order: team 1 first, team 2 second', rows[0][0]=='1' and rows[1][0]=='2' and rows[2][0]=='', rows[:3])
    ok('game score from the order: 1st 5, 2nd 4; nothing yet for teams still building', rows[0][4]=='5' and rows[1][4]=='4' and rows[2][4]=='', rows[:3])
    hd=tr.evaluate("document.querySelector('#race-board .race-h').innerText.replace(/\\s+/g,' ')"); ok('the header counts "2 of 8 teams complete" and shows the clock', '2 of 8 teams complete' in hd and re.search(r'\d:\d\d',hd), hd)
    # a TA (judge view, not the owner) sees the race view without the controls
    ta=R.seat('TA',uid='u_ta'); ta.evaluate("localStorage.setItem('usm-judge','1')"); R.reload(ta); game(ta,'E1'); canvas(ta); ta.evaluate("document.querySelector('[data-bd-view=\"board\"]')?.click()"); ta.wait_for_timeout(700); R.sync()
    rt=board(ta); ok('a TA sees the same race view, without Start or End', len(rt)==8 and rt[0][0]=='1' and not ta.evaluate("!!document.querySelector('[data-bd-act=\"race-end\"],[data-bd-act=\"race-start\"]')"), rt[:2])
    # unfreezing withdraws the COMPLETE
    a.evaluate("document.querySelector('[data-bd-act=\"freeze\"]').click()"); a.wait_for_timeout(600); R.sync(1800); R.sync(); R.sync(); rows=board(tr); rc=R.store.get('wb/_race') or {}
    ok('team 1 unfreezes: its COMPLETE is withdrawn; team 2 is now first', rows[0][0]=='1' and 'T1' not in (rc.get('fin') or {}) and sum(1 for r in rows if r[0])==1, (rows[:3],rc.get('fin')))
    # the Games clock follows the race
    game(c,'E1'); c.wait_for_timeout(700); gt=c.evaluate("document.getElementById('gm-time').textContent"); ok('the clock on the Games page follows the shared race clock', gt!='15:00' and re.match(r'1[34]:\d\d',gt), gt)
    # end
    tr.evaluate("document.querySelector('[data-bd-act=\"race-end\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync()
    hd=tr.evaluate("document.querySelector('#race-board .race-h').innerText.replace(/\\s+/g,' ')"); ok('End the race: "Race ended", the results stay; the trainer can start a new race', 'Race ended' in hd and tr.evaluate("!!document.querySelector('[data-bd-act=\"race-start\"]')") and board(tr)[0][0]=='1', hd)
    re_=board(tr); ok('after End: the team complete has 5, every team not complete has 1; the scale is written under the table', re_[0][4]=='5' and all(r[4]=='1' for r in re_[1:]) and '1st 5 · 2nd 4 · 3rd and 4th 3' in tr.evaluate("document.getElementById('race-board').innerText"), re_)
    ok('on the team canvas the bar goes back to practice', 'has not started' in bar(b), bar(b)[:200])
    # the results stay with the ended race even when a team unfreezes afterwards; the canvas carries to the next race, which unfreezes it
    b.evaluate("document.querySelector('[data-bd-act=\"freeze\"]').click()"); b.wait_for_timeout(600); R.sync(1800); R.sync(); rows=board(tr)
    ok('after End, a team unfreezing does not change the results of the ended race', rows[0][0]=='1' and 'Team 2' in rows[0][1] and re.search(r'\d:\d\d',rows[0][3]), rows[:2])  # v681: the time may pass 1:00 on a slow run (this is what failed once on v680)
    b.evaluate("document.querySelector('[data-bd-act=\"freeze\"]').click()"); b.wait_for_timeout(600); n0=len((R.store.get('builds/T2') or {}).get('nodes') or [])
    tr.select_option('#race-game','E2'); tr.evaluate("document.querySelector('[data-bd-act=\"race-start\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync(1800); R.sync(); d2=R.store.get('builds/T2') or {}
    ok('a new race (E2) unfreezes the frozen model and keeps what was built (E3 reuses E1 and E2)', d2.get('frozen') is False and len(d2.get('nodes') or [])==n0==9 and d2.get('rg')=='E2' and cnt(b).replace(' ','')=='✗0of8', ({k:d2.get(k) for k in ('frozen','rg','rn','rN')},n0,cnt(b)))
    tr.evaluate("document.querySelector('[data-bd-act=\"race-end\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync()
    # Japanese
    b.evaluate("document.getElementById('langbtn').click()"); b.wait_for_timeout(1500); jb=bar(b); left=re.findall(r"[A-Za-z]{4,}",re.sub(r'COMPLETE|Bank|Payments|Onboarding|Ledger|Operations','',jb))
    ok('Japanese: the race bar is translated', 'レース' in jb and not left, (jb[:300],left))
    tr.evaluate("document.getElementById('langbtn').click()"); tr.wait_for_timeout(1500); jt=tr.evaluate("document.getElementById('race-board').innerText.replace(/\\s+/g,' ')"); left=re.findall(r"[A-Za-z]{4,}",re.sub(r'COMPLETE|Team','',jt))
    ok('Japanese: the race view is translated', '順位' in jt and not left, (jt[:400],left))
    if SHOT: tr.screenshot(path=SHOT+'_race_view_ja.png')
    game(b,'E2'); jg=b.evaluate("document.getElementById('detail').innerText"); left=[w for w in re.findall(r"[A-Za-z]{5,}",re.sub(r'COMPLETE|Navigator|D1AM2[^\n]*','',jg))]
    ok('Japanese: the Games page of E2 is translated', 'セキュリティシステム・レース' in jg and len(left)<=2, (jg[:300],left[:20]))
    if SHOT: b.screenshot(path=SHOT+'_games_e2_ja.png')
    errs=[e for s_ in R.seats for e in s_.errs]; ok('no page error on any machine', not errs, errs[:3]); R.close()
print(f"\n{sum(OKS)}/{len(OKS)}"); sys.exit(0 if all(OKS) else 1)
