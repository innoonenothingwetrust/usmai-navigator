"""probe_member_upgrade711.py (7 Dec 2026, 15:38, for "Does this impact the registration notes for the members which are going on as we speak?"; made from the probe of this morning, the one for the step from v701 to the build of 07:47, with the two version numbers moved on and nothing else):
   a member who JOINED on v710 (typed its name, chose its colour, made a notebook); the page then becomes v711 at the SAME address
   and the machine reloads. Is it asked to register again? Does it keep its name, colour, team and notebook? Same for the TA's machine (the lead).
   The member machine is updated FIRST (the lead still on v710), then the lead: on the day the machines reload in any order.
   How: the page file at one path is v710, then replaced by v711 (same address, as a published update), then a plain reload.
   usage: python3 probe_member_upgrade711.py [OLD.html NEW.html]"""
import sys, json, re, os, shutil; sys.path.insert(0, '/home/claude/tests')
import seats
from seats import *
OLD = sys.argv[1] if len(sys.argv) > 2 else '/home/claude/site/index_v710.html'
NEW = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/site/index_v711.html'
D = '/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/upg711'; os.makedirs(D, exist_ok=True)
PAGE = D + '/index.html'; shutil.copyfile(OLD, PAGE); seats.NAV = PAGE
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:600]), flush=True)
def pop(pg):
    if not pg.evaluate("!!document.getElementById('tmpop')"): pg.evaluate("document.getElementById('tmhud').click()"); pg.wait_for_timeout(700)
def unpop(pg): pg.evaluate("document.querySelector('[data-tmpop-x]')?.click()"); pg.wait_for_timeout(300)
hud = lambda pg: pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ').trim()")
ver = lambda pg: pg.evaluate("document.getElementById('usm-ver').textContent")
isopen = lambda pg: pg.evaluate("!!document.getElementById('tmpop')")
ptxt = lambda pg: pg.evaluate("(()=>{const e=document.getElementById('tmpop'); return e?e.innerText.replace(/\\n+/g,' | ').replace(/\\s+/g,' ').trim():''})()")
def machine(pg):
    o = isopen(pg); pop(pg); t = ptxt(pg); j = t.find('This machine'); s = t[j:].split(' | ')[0] if j >= 0 else ''
    if not o: unpop(pg)
    return s
titles = lambda pg: pg.evaluate("(()=>{try{return (JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]).map(b=>b.title)}catch(e){return []}})()")
lsall = lambda pg: pg.evaluate("(()=>{const o={}; for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i); o[k]=localStorage.getItem(k)} return o})()")
def book(R, pg, title):
    pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(600)
    pg.evaluate("document.querySelector('[data-wb-act=\"new\"]')?.click()"); pg.wait_for_timeout(500)
    pg.fill('#wb-title', title); pg.keyboard.press('Tab'); pg.wait_for_timeout(1900); R.sync(600)
def reload_plain(R, pg):
    """a reload as a browser does it: the page starts again and reads the storage as it is now"""
    pg.evaluate("(j)=>{window.name='S0:'+j}", json.dumps(R.store)); pg.reload(wait_until='commit'); pg.wait_for_timeout(4500); R.sync(700)
with sync_playwright() as p:
    R = Room(p)
    tr = R.seat('trainer', owner=True, uid='u_owner')
    a = R.seat('A', uid='u_t1', who='Ben')                                   # the TA's machine of the account: the first one
    pop(a); a.select_option('#wb-team', 'T1'); a.wait_for_timeout(900); R.sync(); R.sync(); unpop(a)
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    tr.select_option('[data-tm-acct="u_t1"]', 'T1'); tr.wait_for_timeout(700); R.sync(); R.sync(); unpop(tr)   # the trainer assigns the account to Team 1
    book(R, a, 'TEAM-BOOK'); a.wait_for_timeout(1200); R.sync(900)
    b = R.seat('B', uid='u_t1', who=''); R.sync(); R.sync(); b.wait_for_timeout(1200)                          # a NEW machine of the same account, no name
    errs = {'A': [], 'B': []}
    a.on('pageerror', lambda e: errs['A'].append(str(e)[:200])); b.on('pageerror', lambda e: errs['B'].append(str(e)[:200]))
    print('before the update: versions', ver(tr), ver(a), ver(b), flush=True)
    ok('on v710 a new member machine is held in the Team window until it has a name', ver(b) == 'v710' and isopen(b), (ver(b), isopen(b)))
    b.evaluate("(()=>{const i=[...document.querySelectorAll('#tmpop input')].find(i=>/type your name/i.test(i.placeholder||'')); i.focus(); i.value='Mika'; i.dispatchEvent(new Event('input',{bubbles:true})); i.dispatchEvent(new Event('change',{bubbles:true})); i.blur()})()"); b.wait_for_timeout(800); R.sync()
    b.evaluate("(()=>{const e=[...document.querySelectorAll('#tmpop button')].find(e=>/^gold$/i.test(e.textContent.trim())); e.click()})()"); b.wait_for_timeout(600); R.sync(); unpop(b); b.wait_for_timeout(400)
    book(R, b, 'MINE-ON-710'); b.wait_for_timeout(1500); R.sync(900); R.sync(900)
    hb0, mb0, tb0, ha0, ma0, ta0 = hud(b), machine(b), titles(b), hud(a), machine(a), titles(a)
    keep = ('usm-me', 'usm-dev', 'usm-team', 'usm-col', 'usm-color')
    lb0 = lsall(b); la0 = lsall(a)
    print('   member on v710:', repr(hb0), '|', repr(mb0), '| notebooks', tb0, flush=True)
    print('   lead on v710:  ', repr(ha0), '|', repr(ma0), '| notebooks', ta0, flush=True)
    print('   keys in the member browser storage:', sorted(lb0), flush=True)
    ok('on v710 the member is registered: member of Team 1, with its name-colour line', 'Team 1' in hb0 and 'member' in hb0 and 'Gold' in mb0 and not isopen(b), (hb0, mb0))
    ok('on v710 the member holds the notebook it made (MINE-ON-710)', 'MINE-ON-710' in tb0, tb0)

    # ---- the page becomes v711 at the same address; the MEMBER machine reloads first (the lead is still on v710)
    shutil.copyfile(NEW, PAGE); n0 = len(R.writes)
    reload_plain(R, b); b.wait_for_timeout(600)
    wr = [w for w in R.writes[n0:] if w[0] == 'B']
    print('after the update, member reloaded: version', ver(b), '| lead still', ver(a), '| writes by the member machine:', sorted(set(w[1].split('/')[0] for w in wr)), flush=True)
    ok('MEMBER · after the reload the page shows v711 beside the title', ver(b) == 'v711', ver(b))
    ok('MEMBER · it is NOT asked to register again: the Team window does not open by itself', not isopen(b), ptxt(b)[:200])
    ok('MEMBER · the Team button reads as before the update', hud(b) == hb0, (hud(b), hb0))
    ok('MEMBER · "This machine: …" reads as before (same team, same colour, same number)', machine(b) == mb0 and mb0, (machine(b), mb0))
    ok('MEMBER · the notebook made on v710 is still in its Workbench', 'MINE-ON-710' in titles(b), titles(b))
    ok('MEMBER · it holds the team\'s notebook too', 'TEAM-BOOK' in titles(b), titles(b))
    lb1 = lsall(b)
    ok('MEMBER · its name and machine identity in the browser storage are unchanged', all(lb1.get(k) == lb0.get(k) for k in keep) and lb1.get('usm-me') == 'Mika', {k: (lb0.get(k), lb1.get(k)) for k in keep})
    ok('MEMBER · the reload wrote no notebook and no project to the shared storage (its seat line only)', all(w[1].startswith('seat/') for w in wr), wr[:6])
    ok('LEAD (still on v710) · unchanged while the member is on v711', hud(a) == ha0 and ver(a) == 'v710' and titles(a) == ta0, (hud(a), ver(a), titles(a)))

    # ---- the LEAD machine reloads
    n1 = len(R.writes); reload_plain(R, a); a.wait_for_timeout(600)
    print('lead reloaded: version', ver(a), '|', repr(hud(a)), '|', repr(machine(a)), '| notebooks', titles(a), flush=True)
    ok('LEAD · after the reload the page shows v711', ver(a) == 'v711', ver(a))
    ok('LEAD · it is not asked to register again, and is still the lead', not isopen(a) and hud(a) == ha0 and 'lead' in hud(a), (isopen(a), hud(a), ha0))
    ok('LEAD · "This machine: …" reads as before', machine(a) == ma0 and ma0, (machine(a), ma0))
    ok('LEAD · it holds the team\'s notebook as before', titles(a) == ta0, (titles(a), ta0))
    ok('MEMBER · unchanged after the lead reloaded', hud(b) == hb0 and 'MINE-ON-710' in titles(b) and not isopen(b), (hud(b), titles(b)))

    # ---- the member reloads once more on v711 (every later start)
    reload_plain(R, b); b.wait_for_timeout(600)
    ok('MEMBER · a second reload on v711: still registered, still its notebook and the team\'s', not isopen(b) and hud(b) == hb0 and machine(b) == mb0 and 'MINE-ON-710' in titles(b) and 'TEAM-BOOK' in titles(b), (isopen(b), hud(b), machine(b), titles(b)))
    ok('no page error on the two machines', not errs['A'] and not errs['B'], errs)
    R.close()
print('%d checks, %d failed' % (len(res), res.count(False)))
print('exit', 0 if all(res) else 1)
sys.exit(0 if all(res) else 1)
