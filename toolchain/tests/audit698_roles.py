"""audit698_roles.py (3 Dec 2026, Jacques: 'a full review, top to bottom, left, right'): the views that depend on WHO the machine is,
on one shared store: trainer, lead, member, a machine of a team with no lead, a TA machine, a judge account; the work period, the
proposals, a race, the Scoreboard with 'Start again', Day 4 (review, the sheet, the trainer's Scores, the Day 4 board, the feedback).
Every state is scanned with audit_js.AUDIT on the white and on the black background, in English and in Japanese.
usage: audit698_roles.py OUT.json [SHOTDIR]"""
import sys,json,re,time,os; sys.path.insert(0,'/home/claude/tests')
from audit_js import AUDIT
OUT=sys.argv[1]; SHOTDIR=sys.argv[2] if len(sys.argv)>2 else ''
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
SHOT=SHOTDIR
from win_lib import put, sc, mv
_src=open('/home/claude/guide/capture/c_1109.py',encoding='utf8').read(); _i=_src.index('MODEL = '); _ns={}; exec(_src[_i:_src.index('def seed_model')],_ns); MODEL=_ns['MODEL']
RES={}; SK=[]
def theme(pg,t):
    if pg.evaluate("document.documentElement.dataset.theme")!=t: pg.evaluate("document.getElementById('themebtn').click()"); pg.wait_for_timeout(450)
def scan(pg,label):
    r={}
    try: pg.mouse.move(1438,898); pg.wait_for_timeout(200)
    except Exception: pass
    for t in ('light','dark'):
        theme(pg,t); r[t+'/en']=pg.evaluate(AUDIT)
        if SHOT:
            try: pg.screenshot(path=os.path.join(SHOT,re.sub(r'[^A-Za-z0-9]+','_',label)+'_'+t+'.png'))
            except Exception: pass
        pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1000); r[t+'/ja']=pg.evaluate(AUDIT)
        pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(700)
    theme(pg,'light'); RES[label]=r; print('scanned',label); sys.stdout.flush()
def step(label,pg,fn=None,w=900):
    try:
        if fn: fn()
        pg.wait_for_timeout(w); scan(pg,label)
    except Exception as e: SK.append(label); print('SKIP',label,str(e).split('\n')[0][:160]); sys.stdout.flush()
JS=lambda pg,s:(lambda: pg.evaluate(s))
with sync_playwright() as p:
    R=Room(p); S=R.store; tr=R.seat('trainer',owner=True,uid='u_owner')
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    tpop(tr); tr.fill('[data-tm-pin]','9911'); tr.dispatch_event('[data-tm-pin]','change'); tr.wait_for_timeout(400); R.sync(); unpop(tr)
    a=R.seat('A',uid='u_t1',who='Ben'); pick(a,'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",MODEL); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200)
    a.evaluate("document.querySelectorAll('[data-bd-add]')[0]?.click()"); a.wait_for_timeout(2200); R.sync(); R.sync()
    m=R.seat('M',uid='u_t1',who='Aiko'); pick(m,'T1'); m.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M3); R.reload(m); work(m); m.wait_for_timeout(1500); R.sync(1200); dm=dev(m)
    b=R.seat('B',uid='u_t2',who='Chen'); pick(b,'T2'); b.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M1); R.reload(b); work(b); b.wait_for_timeout(1500); R.sync(1200)
    o=R.seat('O',uid='u_t3',who='Dai'); pick(o,'T3'); R.reload(o); work(o); o.wait_for_timeout(1200); R.sync(1200)
    t=R.seat('T',uid='u_t2',who='Tess'); pick(t,'T2'); R.reload(t); R.sync(900); dt=dev(t)
    y=R.seat('Y',uid='u_ypsilon',who=''); y.wait_for_timeout(800); R.sync(); R.sync(900)
    tpop(tr)
    for _ in range(2): tr.evaluate("document.querySelector('#tmpop [data-tm-release=\"T3\"]').click()"); tr.wait_for_timeout(500); R.sync()
    tr.evaluate("(d)=>{const r=document.querySelector('#tmpop [data-tm-mcol=\"'+d+'\"]'); if(r){r.value='ta'; r.dispatchEvent(new Event('change',{bubbles:true}))}}",dt); tr.wait_for_timeout(500); R.sync(); R.sync(900)
    tpop(tr); tr.evaluate("(()=>{const s=document.querySelector('#tmpop select[data-tm-acct=\"u_ypsilon\"]'); if(s){s.value='judge'; s.dispatchEvent(new Event('change',{bubbles:true}))}})()"); tr.wait_for_timeout(500); R.sync(); R.sync(1200); unpop(tr)
    print('roles:',[(s.name,hud(s)) for s in R.seats]); sys.stdout.flush()
    # ---- the Team window of each kind of machine
    step('trainer: Team window, every group open',tr,lambda: tpop(tr)); unpop(tr)
    for s,nm in ((a,'lead'),(m,'member'),(o,'no lead'),(t,'TA'),(y,'judge')):
        step(nm+': Team window',s,lambda s=s: (pop(s), s.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"))); unpop(s)
    # ---- the work period
    step('lead: work period, own canvas',a,lambda: work(a))
    step('member: work period, sandbox',m,lambda: work(m))
    step('no lead: work period, the line with Take the lead',o,lambda: work(o))
    step('TA: work period, team read-only',t,lambda: work(t))
    step('judge: Workbench',y,JS(y,"document.getElementById('m-work').click()"))
    step('judge: work period, all teams',y,lambda: work(y))
    def propose(): m.evaluate("(()=>{document.getElementById('pr-note').focus()})()"); m.keyboard.type('Security System added'); m.evaluate("document.querySelector('[data-bd-act=\"propose\"]').click()"); m.wait_for_timeout(1800); R.sync(); R.sync(900)
    step('member: proposed, waiting for the lead',m,propose)
    step('lead: Proposals list',a,lambda: (a.evaluate("document.querySelector('[data-bd-view=\"props\"]').click()"), a.wait_for_timeout(700), R.sync(500)))
    step('lead: one proposal open',a,lambda: a.evaluate("(d)=>document.querySelector('[data-bd-prop=\"'+d+'\"]').click()",dm))
    step('lead: Adopt asked a second time',a,JS(a,"document.querySelector('[data-bd-act=\"adopt\"]').click()"),300)
    a.wait_for_timeout(3600)
    def seen(): a.evaluate("document.querySelector('[data-bd-act=\"pseen\"]').click()"); a.wait_for_timeout(700); R.sync(); R.sync(900)
    step('member: seen by the lead',m,seen)
    step('member: Our project, read-only',m,JS(m,"document.querySelector('[data-bd-team]').click()"))
    m.evaluate("document.querySelector('[data-bd-view=\"canvas\"]')?.click()"); a.evaluate("document.querySelector('[data-bd-view=\"canvas\"]')?.click()")
    step('trainer: work period, View a team',tr,lambda: (work(tr), tr.select_option('#bd-team','T1')))
    step('trainer: work period, all teams projects',tr,JS(tr,"document.querySelector('[data-bd-view=\"board\"]').click()"))
    step('lead: Clear canvas asked a second time',a,lambda: (a.evaluate("document.querySelector('details.bd-file summary').click()"), a.wait_for_timeout(300), a.evaluate("document.querySelector('[data-bd-act=\"clear\"]').click()")),300)
    a.wait_for_timeout(3800); a.keyboard.press('Escape')
    # ---- a race
    for s in (a,m,b,o): game(s,'E1'); canvas(s)
    R.sync(900)
    step('lead: game canvas E1, no race',a)
    def race(): game(tr,'E1'); canvas(tr); tr.evaluate("document.querySelector('[data-bd-view=\"board\"]').click()"); tr.wait_for_timeout(700); tr.select_option('#race-game','E1'); tr.evaluate("document.querySelector('[data-bd-act=\"race-start\"]').click()"); tr.wait_for_timeout(500); R.sync(); R.sync(1800); R.sync()
    step('trainer: Judge board, race running',tr,race)
    step('lead: game canvas E1, race running',a)
    step('member: game canvas E1, race running',m)
    step('no lead: game canvas E1, race running',o)
    step('lead: frozen model, change refused',a,lambda: (a.evaluate("document.querySelector('[data-bd-act=\"freeze\"]').click()"), a.wait_for_timeout(500), a.evaluate("document.querySelectorAll('[data-bd-add]')[0]?.click()")),250)
    a.evaluate("document.querySelector('[data-bd-act=\"freeze\"]')?.click()")
    step('judge: Judge board',y,lambda: (game(y,'E1'), canvas(y), y.evaluate("document.querySelector('[data-bd-view=\"board\"]')?.click()")))
    step('trainer: game page E1 with the scores of the teams',tr,lambda: game(tr,'E1'))
    try: tr.evaluate("document.querySelector('[data-bd-act=\"race-stop\"],[data-bd-act=\"race-end\"]')?.click()")
    except Exception: pass
    # ---- the Scoreboard
    put(R,tr,dict([sc('E1','T1',5),sc('E1','T2',4),sc('E1','T3',4),sc('E2','T1',3),sc('E2','T2',5),sc('E4','T1',4),sc('E4','T2',4),mv(1,'T1','Ben',3),mv(2,'T2','Chen',3),mv(3,'T2','Chen',2)])); R.sync(600)
    SB="(()=>{document.getElementById('m-games').click(); setTimeout(()=>document.querySelector('[data-gm-pick=BOARD]').click(),500)})()"
    step('trainer: Scoreboard',tr,JS(tr,SB),1300)
    step('trainer: Scoreboard, Start again open',tr,JS(tr,"document.querySelector('[data-rs-act=\"open\"]').click()"))
    step('trainer: Scoreboard, Remove asked a second time',tr,JS(tr,"document.querySelector('[data-rs-act=\"remove\"]').click()"),300)
    tr.wait_for_timeout(6300)
    step('judge: Scoreboard',y,JS(y,SB),1300)
    # ---- Day 4
    def d4(): tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200)
    step('trainer: Day 4 game page',tr,d4)
    def dash(): tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    step('trainer: Day 4 Scores, before the round',tr,dash)
    def draw(): tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    step('trainer: Day 4 Scores, order drawn, Team 1 presenting',tr,draw)
    def review(s): s.evaluate("location.hash='#game-D4-P'"); s.wait_for_timeout(1500); s.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); s.wait_for_timeout(1300); s.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); s.wait_for_timeout(1200); R.sync(); s.wait_for_timeout(400)
    step('lead of another team: Day 4 Review',b,lambda: review(b))
    step('presenting lead: Day 4 Review',a,lambda: review(a))
    def follow(s): s.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); s.wait_for_timeout(1200); s.evaluate("document.querySelector('[data-rv-present]').click()"); s.wait_for_timeout(1600)
    step('lead of another team: following, the sheet empty',b,lambda: follow(b))
    def fill():
        for ps in range(5):
            b.evaluate("p=>document.querySelector('[data-bia-act=\"pass\"][data-bia-pass=\"'+p+'\"]').click()",ps); b.wait_for_timeout(500)
            for i in range(ps*3,ps*3+3): b.evaluate("([i,v])=>document.querySelector('[data-bia-act=\"rvsc\"][data-i=\"'+i+'\"][data-v=\"'+v+'\"]')?.click()",[i,[5,4,3,4,5][ps]]); b.wait_for_timeout(150)
            w=b.query_selector('[data-bia-why]')
            if w: w.fill('pass %d: the reasons of Team 2'%(ps+1)); b.evaluate("document.querySelector('[data-bia-why]').dispatchEvent(new Event('change',{bubbles:true}))"); b.wait_for_timeout(150)
            if ps==1: scan(b,'lead of another team: the sheet, pass 2 scored')
    step('lead of another team: the sheet, Close pass, ready to send',b,fill)
    def send(): b.evaluate("(()=>{const x=[...document.querySelectorAll('main button')].find(b=>/Send (our|the) sheet|Update our sheet|Send our/i.test(b.textContent)); if(x&&!x.disabled) x.click()})()"); b.wait_for_timeout(1200); R.sync(); R.sync()
    step('lead of another team: the sheet, sent',b,send)
    step('TA of that team: following',t,lambda: (review(t), follow(t)))
    step('trainer: Day 4 Scores, one sheet in',tr,lambda: (tr.wait_for_timeout(500), R.sync()))
    step('trainer: Day 4 Scores, the sheets about Team 1 open',tr,JS(tr,"document.querySelector('[data-bd-rv=\"open\"]').click()"))
    step('trainer: Day 4 Scores, a sheet rejected',tr,lambda: (tr.evaluate("document.querySelector('[data-bd-rv=\"ok\"][data-v=\"0\"]').click()"), tr.wait_for_timeout(600), R.sync()))
    tr.evaluate("document.querySelector('[data-bd-rv=\"ok\"][data-v=\"\"]')?.click()"); tr.wait_for_timeout(500); R.sync()
    step('trainer: Scoreboard with the Day 4 board',tr,JS(tr,SB),1400)
    step('trainer: Day 4 board, full screen',tr,JS(tr,"document.querySelector('[data-fs=\"#d4-board\"]').click()"),700)
    tr.keyboard.press('Escape'); tr.evaluate("document.querySelector('[data-fs=\"#d4-board\"]')&&document.querySelector('.fs-on')&&document.querySelector('[data-fs=\"#d4-board\"]').click()")
    def lock(): game(tr,'D4-P'); tr.wait_for_timeout(600); dash(); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]')?.click()"); tr.wait_for_timeout(800); R.sync(); tr.evaluate("document.querySelector('[data-bd-rv=\"lock\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    step('trainer: Day 4 Scores, round locked',tr,lock)
    step('presenting lead: the feedback after the lock',a,lambda: review(a))
    step('lead of another team: after the lock',b,lambda: (b.evaluate("document.getElementById('m-games').click()"), b.wait_for_timeout(500), review(b)))
    errs=[(s.name,x) for s in R.seats for x in s.errs]
    json.dump({'res':RES,'skipped':SK,'errs':errs},open(OUT,'w')); print('states',len(RES),'| skipped',SK,'| page errors',errs[:5])
    R.close()
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
