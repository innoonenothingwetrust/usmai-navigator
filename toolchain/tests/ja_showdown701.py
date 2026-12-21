"""ja_showdown701.py OUTDIR: what the Japanese screen writes during the tie-break vote (the showdown) of Day 4, for the trainer, for a team that votes
   and for a team that is in the vote. Two teams tie for first place; the trainer starts the showdown. Texts printed; pictures saved (plain, no callouts).
   Run alone (a browser script). Reads the page of NAV_HTML or the test site."""
import sys, os, json, time; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; sys.argv = sys.argv[:1]; os.makedirs(OUT, exist_ok=True)
from win_lib import *
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(700)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(250)
def click_text(pg, sel, rx): r = pg.evaluate("([s,rx])=>{const e=[...document.querySelectorAll(s)].find(e=>new RegExp(rx).test(e.textContent.trim())); if(e){e.click(); return e.textContent.trim().slice(0,60)} return null}", [sel, rx]); pg.wait_for_timeout(500); return r
def sheet(fr, to, sc, why=None):
    i = 'D4-P__%s__%s' % (fr, to); return ('reviews/' + i, {'id': i, 'game': 'D4-P', 'from': fr, 'to': to, 'by': 'lead', 'scores': sc, 'total': sum(sc), 'max': 75, 'finding': '', 'why': why or ['A reason.', '', '', '', ''], 't': '2026-12-17T04:00:00Z', 'ok': None})
def ja(pg):
    pg.evaluate("localStorage.setItem('usm-lang','ja')")
V = [[4, 4, 3, 4, 3, 4, 5, 4, 4, 3, 4, 4, 4, 4, 3], [5, 4, 4, 4, 4, 3, 4, 4, 5, 4, 3, 4, 4, 5, 4], [3, 4, 4, 3, 3, 4, 4, 4, 3, 4, 4, 3, 5, 4, 4], [4, 5, 4, 4, 4, 4, 5, 5, 4, 4, 4, 3, 4, 4, 4], [4, 3, 3, 4, 4, 4, 4, 3, 4, 3, 3, 4, 4, 3, 4], [5, 5, 4, 4, 5, 4, 4, 4, 4, 5, 4, 4, 4, 4, 5], [4, 4, 4, 3, 4, 3, 4, 4, 4, 4, 4, 4, 3, 4, 4]]
def review(pg):
    pg.evaluate("location.hash='#game-D4-P'"); pg.wait_for_timeout(1300); pg.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); pg.wait_for_timeout(1200); pg.evaluate("document.querySelector('[data-bd-view=\"review\"]')?.click()"); pg.wait_for_timeout(1400); pg.evaluate("window.scrollTo(0,0)")
def text(pg, sel='#detail'): return pg.evaluate("(s)=>{const e=document.querySelector(s); return e ? e.innerText.replace(/\\s+/g,' ').slice(0,1500) : ''}", sel)
with sync_playwright() as p:
    R = Room(p); tr = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=1000); S_ = {}
    for nm, uid, team, who in (('A', 'u_t1', 'T1', 'Ben'), ('B', 'u_t2', 'T2', 'Chen'), ('C', 'u_t3', 'T3', 'Emi')):
        pg = R.seat(nm, uid=uid, who=who, w=1440, h=900); pop(pg); pg.select_option('#wb-team', team); pg.wait_for_timeout(800); R.sync(); R.sync(); unpop(pg); S_[nm] = pg
    for pg in [tr] + list(S_.values()): ja(pg); R.reload(pg)
    R.sync(); R.sync()
    docs = {}
    for n_, fr in enumerate(('T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8')): x, y = sheet(fr, 'T1', V[n_]); docs[x] = y
    for n_, fr in enumerate(('T1', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8')): x, y = sheet(fr, 'T2', V[n_]); docs[x] = y        # the same seven sheets: Team 2 ties with Team 1
    for n_, fr in enumerate(('T1', 'T2', 'T4', 'T5', 'T6', 'T7', 'T8')): x, y = sheet(fr, 'T3', [max(0, v - 1) for v in V[n_]]); docs[x] = y
    docs['wb/_round'] = {'id': '_round', 'game': 'D4-P', 'perf': [], 'order': ['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8'], 'done': ['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8'], 'locked': True, 'clock': None}
    put(R, tr, docs); R.sync()
    # the trainer's Scores view, before the showdown (the tie is announced), then after "Start the showdown"
    tr.evaluate("location.hash='#game-D4-P'"); tr.wait_for_timeout(900); tr.evaluate("document.querySelector('[data-gm-act=\"canvas\"]')?.click()"); tr.wait_for_timeout(1200); tr.evaluate("document.querySelector('[data-bd-view=\"dash\"]')?.click()"); tr.wait_for_timeout(1200)
    print('TRAINER, the tie, before:', tr.evaluate("(document.querySelector('.rv-show')||{innerText:''}).innerText.replace(/\\s+/g,' ')")); tr.screenshot(path=OUT + '/ja_trainer_tie.png')
    print('start:', click_text(tr, 'button', r'Start the showdown|決定戦')); R.sync(); tr.wait_for_timeout(900); R.sync()
    print('TRAINER, the showdown:', tr.evaluate("(document.querySelector('.rv-show')||{innerText:''}).innerText.replace(/\\s+/g,' ')")); print('TRAINER, the clock line:', tr.evaluate("(()=>{const e=[...document.querySelectorAll('#detail p, #detail div')].find(e=>/5:00|showdown/.test(e.textContent) && e.textContent.length<200); return e?e.innerText.replace(/\\s+/g,' '):''})()")); tr.screenshot(path=OUT + '/ja_trainer_showdown.png')
    # a team that votes (Team 3), and a team in the showdown (Team 1)
    c = S_['C']; review(c); R.sync(); c.wait_for_timeout(700); print('VOTER (Team 3), Review:', text(c)[:900]); c.screenshot(path=OUT + '/ja_voter.png')
    a = S_['A']; review(a); R.sync(); a.wait_for_timeout(700); print('IN THE SHOWDOWN (Team 1), Review:', text(a)[:900]); a.screenshot(path=OUT + '/ja_in_showdown.png')
    # the Scoreboard of the trainer during the showdown
    board(tr); tr.wait_for_timeout(1200); print('TRAINER, Scoreboard, Day 4 board:', tr.evaluate("(document.getElementById('d4-board')||{innerText:''}).innerText.replace(/\\s+/g,' ')")[:700]); tr.screenshot(path=OUT + '/ja_board_showdown.png')
    print('errors', [e for s_ in R.seats for e in s_.errs][:3]); R.close()
