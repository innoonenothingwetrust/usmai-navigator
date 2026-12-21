"""probe_member_midway710.py (7 Dec 2026, 15:38, Jacques: "Does this impact the registration notes for the members which are going on
   as we speak?"): members IN THE MIDDLE of joining when the page went from v704 to v710 at the same address (course copy, 7 Dec, about 15:29).
   The TA's machine (the first machine of the team account) stays on v704 until the end.
   1. Machine B opened the page on v704: the Team window is open, no name yet. The page becomes v710. B does NOT reload: it types its
      name and clicks its colour on the v704 page it still has. Later it reloads: v710.
   2. Machine C opened the page on v704, no name yet. The page becomes v710. C reloads first (v710), then types its name and colour.
   3. Machine D opens the page for the first time after the update: v710, while the TA's machine is still on v704.
   4. The trainer's Team panel lists the three, before and after the trainer's own reload. The TA's machine, still on v704, reads as
      before; then it reloads: v710, same line.
   5. What each machine wrote to the shared storage: the same kind of document from the v704 page and from the v710 page.
   How: the page file at one path is v704, then replaced by v710 (same address, as a published update).
   This is the page's own logic on a store held by the test, not Anthropic's storage and not real machines.
   usage: python3 probe_member_midway710.py [OLD.html NEW.html]"""
import sys, json, re, os, shutil; sys.path.insert(0, '/home/claude/tests')
import seats
from seats import *
OLD = sys.argv[1] if len(sys.argv) > 2 else '/home/claude/site/index_v704.html'
NEW = sys.argv[2] if len(sys.argv) > 2 else '/home/claude/site/index_v710.html'
bld = lambda f: 'v' + re.search(r'<!-- build v(\d+) -->', open(f, encoding='utf8').read()).group(1)
VO, VN = bld(OLD), bld(NEW)      # control runs: OLD = NEW (no change of version, the same steps)
PH = []                        # (label, index in R.writes): the phases, for the list of what was written
D = '/tmp/claude-0/-home-claude/e17813b9-0777-5729-9923-c388e58cb9da/scratchpad/mid710/run_%d' % os.getpid(); os.makedirs(D, exist_ok=True)      # one folder for each run: two runs at the same time must not share the page file
PAGE = D + '/index.html'; shutil.copyfile(OLD, PAGE); seats.NAV = PAGE
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:700]), flush=True)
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
def words(pg):
    """the words the member guide quotes, as this page writes them in its Team window"""
    pop(pg)
    return pg.evaluate("(()=>{const p=document.getElementById('tmpop'); const i=[...p.querySelectorAll('input')].find(i=>/type your name/i.test(i.placeholder||'')); const t=p.innerText; return {placeholder:i?i.placeholder:'', colour_q:(t.match(/What color are you\\?/)||[''])[0], colours:[...p.querySelectorAll('button')].map(b=>b.textContent.trim()).filter(x=>/^(gold|red|blue|orange)$/i.test(x))}})()")
def type_name(pg, nm):
    pop(pg)
    r = pg.evaluate("(n)=>{const i=[...document.querySelectorAll('#tmpop input')].find(i=>/type your name/i.test(i.placeholder||'')); if(!i) return false; i.focus(); i.value=n; i.dispatchEvent(new Event('input',{bubbles:true})); i.dispatchEvent(new Event('change',{bubbles:true})); i.blur(); return true}", nm); pg.wait_for_timeout(800); return r
def colour(pg, c):
    r = pg.evaluate("(c)=>{const e=[...document.querySelectorAll('#tmpop button')].find(e=>new RegExp('^'+c+'$','i').test(e.textContent.trim())); if(!e) return false; e.click(); return true}", c); pg.wait_for_timeout(600); return r
def reload_plain(R, pg):
    """a reload as a browser does it: the page starts again and reads the storage as it is now"""
    pg.evaluate("(j)=>{window.name='S0:'+j}", json.dumps(R.store)); pg.reload(wait_until='commit'); pg.wait_for_timeout(4500); R.sync(700)
def machine_ids(R, nm):
    return [k.split('__')[-1][:4] for k, v in R.store.items() if k.startswith('seat/') and nm in json.dumps(v)]
def roster(tr):
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(400)
    r = tr.evaluate("[...document.querySelectorAll('[data-tm-mcol]')].map(s=>[s.dataset.t, s.closest('label').querySelector('span').innerText.replace(/\\s+/g,' ').trim(), s.value])"); unpop(tr); return r
with sync_playwright() as p:
    R = Room(p)
    tr = R.seat('trainer', owner=True, uid='u_owner')
    a = R.seat('A', uid='u_t1', who='Ben')                                   # the TA's machine of the account: the first one
    pop(a); a.select_option('#wb-team', 'T1'); a.wait_for_timeout(900); R.sync(); R.sync(); unpop(a)
    pop(tr); tr.evaluate("document.querySelectorAll('#tmpop .tm-roster details.tm-grp').forEach(d=>d.open=true)"); tr.wait_for_timeout(300)
    tr.select_option('[data-tm-acct="u_t1"]', 'T1'); tr.wait_for_timeout(700); R.sync(); R.sync(); unpop(tr)   # the trainer assigns the account to Team 1
    b = R.seat('B', uid='u_t1', who=''); R.sync(); R.sync(); b.wait_for_timeout(1200)                          # two NEW machines of the account, on the old page, no name yet
    c = R.seat('C', uid='u_t1', who=''); R.sync(); R.sync(); c.wait_for_timeout(1200)
    errs = {}
    for k, pg in (('trainer', tr), ('A', a), ('B', b), ('C', c)):
        errs[k] = []; pg.on('pageerror', (lambda kk: (lambda e: errs[kk].append(str(e)[:200])))(k))
    PH.append(('start: the trainer, the TA machine A, the new machines B and C open the page (%s)' % VO, 0))
    ha0, ma0 = hud(a), machine(a)
    print('before the update: versions', ver(tr), ver(a), ver(b), ver(c), '| TA machine:', repr(ha0), '|', repr(ma0), flush=True)
    ok('before the update the two new machines are on %s, held in the Team window, with no name' % VO, ver(b) == VO and ver(c) == VO and isopen(b) and isopen(c), (ver(b), ver(c), isopen(b), isopen(c)))
    wb_old = words(b); print('   words on the %s page:' % VO, wb_old, flush=True)

    # ---- the page becomes v710 at the same address (the published update). Nobody has reloaded yet.
    shutil.copyfile(NEW, PAGE); n0 = len(R.writes); PH.append(('1. the page is replaced (%s); B, not reloaded, types its name and colour' % VN, n0))
    ok('1. machine B, not reloaded, still shows %s and its Team window' % VO, ver(b) == VO and isopen(b), (ver(b), isopen(b)))
    ok('1. B types its name on the %s page it still has' % VO, type_name(b, 'Mika')); R.sync()
    ok('1. B clicks its colour (Gold) on that page', colour(b, 'Gold')); R.sync(); unpop(b); b.wait_for_timeout(400)
    hb1, mb1 = hud(b), machine(b); print('   B after name and colour, still on', ver(b), ':', repr(hb1), '|', repr(mb1), flush=True)
    ok('1. B is registered: member of Team 1, Gold, and its Team window is closed', 'Team 1' in hb1 and 'member' in hb1 and 'Gold' in mb1 and not isopen(b), (hb1, mb1, isopen(b)))
    wB = sorted(set(w[1] for w in R.writes[n0:] if w[0] == 'B')); print('   B wrote:', [re.sub(r'(?<=/).+', '…', x) for x in wB], flush=True)
    ok('1. B wrote its seat line only (no notebook, no project)', wB and all(x.startswith('seat/') for x in wB), wB)
    R.sync(); r1 = roster(tr); print('   trainer (on %s, not reloaded) lists:' % ver(tr), r1, flush=True)
    ok('1. the trainer, still on %s, lists B (Mika) in Team 1' % VO, ver(tr) == VO and any(t == 'T1' and 'Mika' in nm for t, nm, _ in r1), r1)

    # ---- 2. machine C reloads first, then registers on v710
    n1 = len(R.writes); PH.append(('2. C reloads (%s), then types its name and colour' % VN, n1)); reload_plain(R, c); c.wait_for_timeout(600)
    ok('2. machine C reloads: the page shows %s beside the title' % VN, ver(c) == VN, ver(c))
    ok('2. C (no name yet) is held in the Team window again, opened by itself', isopen(c), ptxt(c)[:200])
    wc_new = words(c); print('   words on the %s page:' % VN, wc_new, flush=True)
    ok('2. the words the guide quotes are the same on %s and on %s' % (VO, VN), wc_new == wb_old and wc_new['placeholder'] == 'Please type your name here' and wc_new['colour_q'] == 'What color are you?' and [x.lower() for x in wc_new['colours']] == ['gold', 'red', 'blue', 'orange'], (wb_old, wc_new))
    ok('2. C types its name', type_name(c, 'Ken')); R.sync()
    ok('2. C clicks its colour (Red)', colour(c, 'Red')); R.sync(); unpop(c); c.wait_for_timeout(400)
    hc1, mc1 = hud(c), machine(c); print('   C on', ver(c), ':', repr(hc1), '|', repr(mc1), flush=True)
    ok('2. C is registered: member of Team 1, Red, Team window closed', 'Team 1' in hc1 and 'member' in hc1 and 'Red' in mc1 and not isopen(c), (hc1, mc1, isopen(c)))
    wC = sorted(set(w[1] for w in R.writes[n1:] if w[0] == 'C'))
    ok('2. C wrote to its own lines only: its seat, the line of its account, its own Workbench document (none of the team, none of another machine)', wC and all(re.match(r'(seat|wb)/T1__umit|seat/acct__u_t1$', x) or x.split('__')[-1][:4] in machine_ids(R, 'Ken') for x in wC) and not any(x in ('wb/T1', 'lead/T1') for x in wC), wC)

    # ---- 3. machine D opens the page for the first time after the update
    n2 = len(R.writes); PH.append(('3. D opens the page for the first time (%s), types its name and colour' % VN, n2)); d = R.seat('D', uid='u_t1', who=''); errs['D'] = []; d.on('pageerror', lambda e: errs['D'].append(str(e)[:200])); R.sync(); R.sync(); d.wait_for_timeout(1200)
    ok('3. a machine that opens the page now gets %s, and the Team window by itself' % VN, ver(d) == VN and isopen(d), (ver(d), isopen(d)))
    hd0 = hud(d); print('   D, Team button before a name:', repr(hd0), flush=True)
    ok('3. its Team button already shows Team 1 (the account is assigned)', 'Team 1' in hd0, hd0)
    ok('3. D types its name', type_name(d, 'Aya')); R.sync()
    ok('3. D clicks its colour (Blue)', colour(d, 'Blue')); R.sync(); unpop(d); d.wait_for_timeout(400)
    hd1, md1 = hud(d), machine(d); print('   D on', ver(d), ':', repr(hd1), '|', repr(md1), flush=True)
    ok('3. D is registered: member of Team 1, Blue, Team window closed', 'Team 1' in hd1 and 'member' in hd1 and 'Blue' in md1 and not isopen(d), (hd1, md1, isopen(d)))
    ok('3. the TA\'s machine, still on %s, reads as before the update' % VO, ver(a) == VO and hud(a) == ha0 and machine(a) == ma0, (ver(a), hud(a), ha0, machine(a), ma0))

    # ---- 4. the trainer: before and after its own reload
    PH.append(('4. the trainer reloads; then B reloads; then the TA machine A reloads', len(R.writes)))
    R.sync(); r2 = roster(tr); print('   trainer (on %s) lists:' % ver(tr), r2, flush=True)
    has = lambda r: all(any(t == 'T1' and nm_ in nm for t, nm, _ in r) for nm_ in ('Mika', 'Ken', 'Aya', 'Ben'))
    ok('4. the trainer, still on %s, lists the TA and the three members in Team 1' % VO, ver(tr) == VO and has(r2), r2)
    reload_plain(R, tr); tr.wait_for_timeout(600); r3 = roster(tr); print('   trainer (on %s) lists:' % ver(tr), r3, flush=True)
    ok('4. the trainer reloads (%s): the same four, with the same colours' % VN, ver(tr) == VN and has(r3) and sorted(r3) == sorted(r2), (r2, r3))

    # ---- B reloads at last; then the TA's machine
    reload_plain(R, b); b.wait_for_timeout(600)
    ok('1. B reloads later: %s, not asked for its name again, same line' % VN, ver(b) == VN and not isopen(b) and hud(b) == hb1 and machine(b) == mb1, (ver(b), isopen(b), hud(b), hb1, machine(b), mb1))
    reload_plain(R, a); a.wait_for_timeout(600)
    ok('4. the TA\'s machine reloads: %s, not asked again, same line' % VN, ver(a) == VN and not isopen(a) and hud(a) == ha0 and machine(a) == ma0, (ver(a), isopen(a), hud(a), ha0, machine(a), ma0))
    ok('after all reloads the three members read as before', hud(c) == hc1 and hud(d) == hd1 and machine(c) == mc1 and machine(d) == md1 and not isopen(c) and not isopen(d), (hud(c), hud(d)))

    # ---- 5. what was stored: the seat documents written from the v704 page and from the v710 page
    sd = {k: v for k, v in R.store.items() if k.startswith('seat/')}
    by = {}
    for k, v in sd.items():
        nm = next((x for x in ('Mika', 'Ken', 'Aya', 'Ben') if x in json.dumps(v)), None)
        if nm: by[nm] = v
    shape = lambda v: sorted((k, type(x).__name__) for k, x in v.items())
    print('   fields of a seat document (name: type):', shape(by.get('Mika', {})), flush=True)
    ok('5. the seat document B wrote from the %s page has the same fields as those C and D wrote from %s' % (VO, VN), set(by) >= {'Mika', 'Ken', 'Aya'} and shape(by['Mika']) == shape(by['Ken']) == shape(by['Aya']), {k: shape(v) for k, v in by.items()})
    dev = {}
    for m, pth in R.writes:
        g = re.match(r'(?:seat|wb)/T1__(\w+)$', pth)
        if g and m in 'ABCD': dev.setdefault(g.group(1), m)
    norm = lambda pth: re.sub(r'T1__(\w+)$', lambda g: 'T1__<machine ' + dev.get(g.group(1), '?') + '>', pth)
    PH.append(('end', len(R.writes)))
    for (lab, i), (_, j) in zip(PH, PH[1:]):
        seen = []
        for m, pth in R.writes[i:j]:
            e = m + ' -> ' + norm(pth)
            if e not in seen: seen.append(e)
        print('WRITES · ' + lab + ': ' + (' ; '.join(sorted(seen)) or '(none)'), flush=True)
    own = all((pth.startswith('seat/acct__') or re.match(r'(seat|wb)/T1__', pth) and dev.get(pth.split('__')[-1]) == m) for m, pth in R.writes if m in 'BCD')
    ok('5. each member machine wrote only its own lines (its seat, its account line, its own Workbench document): never the team\'s documents, never another machine\'s', own, [(m, norm(pth)) for m, pth in R.writes if m in 'BCD'][:12])
    kinds = sorted(set(k.split('/')[0] for k in R.store)); print('   kinds of document in the storage at the end:', kinds, flush=True)
    kinds_w = sorted(set(w[1].split('/')[0] for w in R.writes[n0:])); print('   kinds written after the update, by all machines:', kinds_w, flush=True)
    ok('no page error on any machine', not any(errs.values()), errs)
    R.close()
print('%d checks, %d failed' % (len(res), res.count(False)))
print('exit', 0 if all(res) else 1)
sys.exit(0 if all(res) else 1)
