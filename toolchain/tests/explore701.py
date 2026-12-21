"""explore701.py OUTDIR: plain pictures (no callouts) of what the Manual of v682 does not show, to write its new text from the screen:
   A the trainer's Team popover (one list, Judges, strip, a team opened, the backup block)   B a judge's Team popover
   C the Scoreboard with the Day 4 board   D the Scores view with a team's sheets opened (one rejected, one "to check")
   E "Start again" opened on the Scoreboard   F the same after a removal."""
import sys, os, json, time, random; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; sys.argv = sys.argv[:1]; os.makedirs(OUT, exist_ok=True)
from win_lib import *
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(700)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(250)
def click_text(pg, sel, rx): r = pg.evaluate("([s,rx])=>{const e=[...document.querySelectorAll(s)].find(e=>new RegExp(rx).test(e.textContent.trim())); if(e){e.click(); return e.textContent.trim().slice(0,60)} return null}", [sel, rx]); pg.wait_for_timeout(500); return r
def setacct(tr, uid, v):
    pop(tr); r = tr.evaluate("(a)=>{const s=document.querySelector('#tmpop select[data-tm-acct=\"'+a[0]+'\"]'); if(!s) return 'none'; s.value=a[1]; s.dispatchEvent(new Event('change',{bubbles:true})); return 'ok'}", [uid, v]); tr.wait_for_timeout(500); return r
def sheet(fr, to, sc, why=None, finding='Their operator also controls the asset.'):
    i = 'D4-P__%s__%s' % (fr, to); return ('reviews/' + i, {'id': i, 'game': 'D4-P', 'from': fr, 'to': to, 'by': 'lead', 'scores': sc, 'total': sum(sc), 'max': 75, 'finding': finding, 'why': why or ['Every element of the process is on the canvas.', 'Two threats are missing.', '', '', ''], 't': '2026-12-17T04:00:00Z', 'ok': None})
random.seed(11)
with sync_playwright() as p:
    R = Room(p); tr = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=1000)
    seats_ = {}
    for nm, uid, team, who in (('A', 'u_t1', 'T1', 'Ben'), ('B', 'u_t2', 'T2', 'Chen'), ('C', 'u_t2', 'T2', 'Dai'), ('D', 'u_t3', 'T3', 'Emi')):
        pg = R.seat(nm, uid=uid, who=who); pop(pg); pg.select_option('#wb-team', team); pg.wait_for_timeout(800); R.sync(); R.sync(); unpop(pg); seats_[nm] = pg
    y = R.seat('Y', uid='u_ypsilon', who='Ypsilon'); y.wait_for_timeout(600); R.sync(); R.sync(1000)
    print('judge set:', setacct(tr, 'u_ypsilon', 'judge')); R.sync(); R.sync(1000)
    # A. the trainer's Team popover
    pop(tr); tr.wait_for_timeout(500); tr.screenshot(path=OUT + '/A1_team_popover_closed.png')
    print('open all:', click_text(tr, '#tmpop button, #tmpop summary, #tmpop .lnk', r'^Open all')); tr.wait_for_timeout(500)
    tr.evaluate("document.getElementById('tmpop').style.maxHeight='none'"); tr.screenshot(path=OUT + '/A2_team_popover_open_all.png', full_page=True)
    tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(400); tr.screenshot(path=OUT + '/A3_team_popover_everything.png', full_page=True)
    print('popover text:', tr.evaluate("document.getElementById('tmpop').innerText").replace('\n', ' | ')[:2600])
    unpop(tr)
    # B. the judge's own popover
    y.wait_for_timeout(500); pop(y); y.screenshot(path=OUT + '/B_judge_popover.png'); print('judge hud:', y.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")); print('judge popover:', y.evaluate("document.getElementById('tmpop').innerText").replace('\n', ' | ')[:700]); unpop(y)
    # C. the Scoreboard with the Day 4 board
    docs = {}
    for to, base in (('T3', [3] * 15), ('T7', [4] * 15), ('T1', [2] * 15)):
        for fr in TEAMS:
            if fr == to: continue
            sc_ = [max(0, min(5, b + random.choice((-1, 0, 0, 1)))) for b in base]; a, b = sheet(fr, to, sc_); docs[a] = b
    for fr in ('T1', 'T2', 'T6', 'T8'):
        sc_ = [random.randint(2, 5) for _ in range(15)]; a, b = sheet(fr, 'T5', sc_); docs[a] = b
    a, b = sheet('T4', 'T3', [5] * 15, why=['', '', '', '', ''], finding=''); docs[a] = b          # all 5, no reasons: "to check"
    docs['wb/_round'] = {'id': '_round', 'game': 'D4-P', 'perf': ['T5'], 'order': ['T3', 'T7', 'T1', 'T5', 'T8', 'T2', 'T6', 'T4'], 'done': ['T3', 'T7', 'T1'], 'locked': False, 'clock': {'run': True, 'base': int(time.time() * 1000) - 9 * 60000}}
    for n_, (g, t, s_) in enumerate((('E1', 'T1', 5), ('E1', 'T2', 4), ('E1', 'T3', 3), ('E2', 'T1', 4), ('E2', 'T2', 5), ('E2', 'T3', 3), ('E3', 'T1', 3), ('E3', 'T2', 5))): a, b = sc(g, t, s_); docs[a] = b
    for n_, (team, name, pts) in enumerate((('T1', 'Ben', 3), ('T2', 'Chen', 3), ('T2', 'Chen', 2), ('T3', 'Emi', 2))): a, b = mv(n_ + 1, team, name, pts); docs[a] = b
    put(R, tr, docs); board(tr); tr.wait_for_timeout(1300); tr.evaluate("window.scrollTo(0,0)"); tr.screenshot(path=OUT + '/C_scoreboard_day4_board.png', full_page=True)
    print('board:', tr.evaluate("(document.getElementById('d4-board')||{innerText:''}).innerText").replace('\n', ' | ')[:600])
    # E. Start again (bottom of the Scoreboard)
    print('start again:', click_text(tr, '.rs button', r'Start again')); tr.wait_for_timeout(600); tr.evaluate("document.querySelector('.rs').scrollIntoView({block:'center'})"); tr.wait_for_timeout(300); tr.screenshot(path=OUT + '/E_start_again_open.png')
    print('rs:', tr.evaluate("(document.querySelector('.rs')||{innerText:''}).innerText").replace('\n', ' | ')[:900])
    # D. the Scores view, a team opened
    tr.evaluate("document.querySelector('[data-gm-pick=\"D4-P\"]').click()"); tr.wait_for_timeout(600); tr.screenshot(path=OUT + '/D0_d4p_page.png')
    click_text(tr, 'button', r'^Team canvas$'); tr.wait_for_timeout(1000); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]').click()"); tr.wait_for_timeout(1000); tr.screenshot(path=OUT + '/D1_scores_view.png', full_page=True)
    tr.evaluate("document.querySelector('[data-bd-rv=\"open\"][data-team=\"T3\"]').click()"); tr.wait_for_timeout(700)
    tr.evaluate("document.querySelector('.rv-sheets [data-bd-rv=\"ok\"][data-id=\"D4-P__T2__T3\"]').click()"); tr.wait_for_timeout(800); R.sync(); tr.wait_for_timeout(500)
    if not tr.evaluate("!!document.querySelector('.rv-sheets')"): tr.evaluate("document.querySelector('[data-bd-rv=\"open\"][data-team=\"T3\"]').click()"); tr.wait_for_timeout(600)
    tr.screenshot(path=OUT + '/D2_scores_team_opened.png', full_page=True)
    print('sheets:', tr.evaluate("(document.querySelector('.rv-sheets')||{innerText:''}).innerText").replace('\n', ' | ')[:900])
    print('errors', [e for s_ in R.seats for e in s_.errs][:3]); R.close()
# Copy made for Navigator_v712_source on 19 Dec 2026, on Jacques's word ("remove"): a first name used for test seats was replaced. The judge seat is now u_ypsilon (label Ypsilon); the test member of Team 8 is now Taro. Nothing else was changed.
