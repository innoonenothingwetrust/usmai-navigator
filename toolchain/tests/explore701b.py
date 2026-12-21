"""explore701b.py OUTDIR: the lower part of the trainer's Team popover (Not assigned, Backup, Settings), and its text."""
import sys, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1]; sys.argv = sys.argv[:1]
from win_lib import *
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(700)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(250)
with sync_playwright() as p:
    R = Room(p); tr = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=1000)
    for nm, uid, team, who in (('A', 'u_t1', 'T1', 'Ben'), ('B', 'u_t2', 'T2', 'Chen'), ('C', 'u_t2', 'T2', 'Dai')):
        pg = R.seat(nm, uid=uid, who=who); pop(pg); pg.select_option('#wb-team', team); pg.wait_for_timeout(800); R.sync(); R.sync(); unpop(pg)
    pop(tr); tr.wait_for_timeout(400)
    tr.evaluate("document.querySelectorAll('#tmpop details').forEach(d=>d.open=true)"); tr.wait_for_timeout(500)
    tr.evaluate("(()=>{const p=document.getElementById('tmpop'); const sc=[p,...p.querySelectorAll('*')].find(e=>e.scrollHeight>e.clientHeight+40&&/(auto|scroll)/.test(getComputedStyle(e).overflowY)); if(sc) sc.scrollTop=sc.scrollHeight; return sc?sc.className||sc.id:'none'})()"); tr.wait_for_timeout(400)
    tr.screenshot(path=OUT + '/A4_team_popover_bottom.png')
    t = tr.evaluate("document.getElementById('tmpop').innerText").replace('\n', ' | '); i = t.find('Not assigned | ·'); print(t[i:i + 2600])
    R.close()
