"""shot699b.py PREFIX: the team views of v699 in Japanese, photographed on the page named in NAV_HTML (once on v698, once on v699)."""
import sys,json,os; sys.path.insert(0,'/home/claude/tests')
PRE=sys.argv[1]
src=open('/home/claude/tests/t_lead690.py').read(); sys.argv=sys.argv[:1]; exec(src[:src.index("CASES=[")])
def lang(pg,l):
    if pg.evaluate("document.documentElement.lang")!=l: pg.evaluate("document.getElementById('langbtn').click()"); pg.wait_for_timeout(1000)
with sync_playwright() as p:
    R=Room(p); hi=lambda: R.b.new_context(viewport={'width':1440,'height':900},device_scale_factor=2)
    tr=R.seat('trainer',owner=True,uid='u_owner',cx=hi())
    def pick(pg,t): pop(pg); pg.select_option('#wb-team',t); pg.wait_for_timeout(900); R.sync(); R.sync(); unpop(pg)
    a=R.seat('A',uid='u_t1',cx=hi(),who='Ben'); pick(a,'T1'); a.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M3); R.reload(a); work(a); a.wait_for_timeout(1500); R.sync(1200)
    m=R.seat('M',uid='u_t1',cx=hi(),who='Aiko'); pick(m,'T1'); R.reload(m); work(m); m.wait_for_timeout(1200); R.sync(1200)
    b=R.seat('B',uid='u_t2',cx=hi(),who='Chen'); pick(b,'T2'); b.evaluate("(w)=>{localStorage.setItem('usm-work',JSON.stringify(w))}",M1); R.reload(b); work(b); b.wait_for_timeout(1500); R.sync(1200)
    m.evaluate("(()=>{document.getElementById('pr-note').focus()})()"); m.keyboard.type('one more security act'); m.evaluate("document.querySelector('[data-bd-act=\"propose\"]').click()"); m.wait_for_timeout(1800); R.sync(); R.sync(900)
    for s,name in ((a,'_6_lead_lines_japanese.png'),(m,'_7_member_lines_japanese.png')):
        lang(s,'ja'); s.mouse.move(1438,898); s.wait_for_timeout(300); s.screenshot(path=PRE+name,clip={'x':440,'y':62,'width':1000,'height':150}); lang(s,'en')
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]').click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000)
    tr.evaluate("document.querySelector('[data-bd-rv=\"draw\"]').click()"); tr.wait_for_timeout(700); tr.evaluate("document.querySelector('[data-bd-rv=\"perf\"][data-team=\"T1\"]').click()"); tr.wait_for_timeout(900); R.sync(); R.sync()
    b.evaluate("location.hash='#game-D4-P'"); b.wait_for_timeout(1500); b.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); b.wait_for_timeout(1300); b.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); b.wait_for_timeout(1200); R.sync(); b.wait_for_timeout(400)
    b.evaluate("document.querySelector('[data-bd-team=\"T1\"]').click()"); b.wait_for_timeout(1200); b.evaluate("document.querySelector('[data-rv-present]').click()"); b.wait_for_timeout(1600); lang(b,'ja')
    try: b.locator('.rvs').first.screenshot(path=PRE+'_8_sheet_japanese.png')
    except Exception as e: print('no sheet shot',str(e)[:80])
    print('errors:',[(s.name,s.errs) for s in R.seats if s.errs]); R.close()
