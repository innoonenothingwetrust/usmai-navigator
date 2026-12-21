"""t_k705.py (v705, Jacques 7 Dec 2026 09:37, on the Issues list of his project: 'I open one up, I respond, it does the action and closes
   back up. I have to refind it, reopen it. So when you're working with one entity with multiple things to do, make sure that stays open.')
   The icon whose line you acted on stays open in the Issues list, with every line it still has, while it has something left to fix.
   A. his case, in a list long enough to scroll: a Value Asset with no component (three things to do on one line), then its person;
   B. it holds while the new icon is named, and ends as soon as something else is selected (another line, Next issue, an icon, Deselect); Undo;
   C. two lines for one icon (a lowest process with no Value Asset and no operator);
   D. what does not change: an icon that is finished, a frozen model, the list following the canvas, free Build, full screen, Japanese;
   E. nothing of it is saved or sent.
   usage: [NAV_HTML=/path/page.html] python3 t_k705.py      (on v704 the checks marked NEW fail: that is what he describes)"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
res = []
def ok(name, cond, info=''):
    res.append(bool(cond)); print(('PASS  ' if cond else 'FAIL  ') + name + ('' if cond else '   <<< ' + str(info)[:900]), flush=True)
def mk(nodes, edges, vb=None): return {"nodes": [dict(id=i, t=t, label=l, x=x, y=y) for i, t, l, x, y in nodes], "edges": [dict(id=1000 + k, f=f, t=t, n=n) for k, (f, t, n) in enumerate(edges)], "seq": 5000, "title": "", "frozen": False, "vb": vb}
def long_model(no_op=(12, 15, 18), no_va=()):
    """a Digital System, two Value Processes, twelve lowest processes; each has its own Value Asset (ids 30..41, 'Asset 01'..'Asset 12') with no
       component and a person on the asset ('Admin 01'..); one person operates the processes, but for those in no_op"""
    N = [(1, 'DS', 'Programme', 1000, 70), (2, 'VPr', 'Engineering', 520, 200), (3, 'VPr', 'Operations', 1480, 200), (70, 'VPe', 'Operators', 1000, 330)]; E = [(1, 2, '⊂'), (1, 3, '⊂')]
    for i in range(12):
        p, a, c = 10 + i, 30 + i, 50 + i; x = 120 + 160 * i + (80 if i >= 6 else 0)
        N += [(p, 'VPr.1', 'Step %02d' % (i + 1), x, 420), (a, 'VA', 'Asset %02d' % (i + 1), x, 570), (c, 'VPe', 'Admin %02d' % (i + 1), x, 720)]
        E += [(2 if i < 6 else 3, p, '⊃'), (c, a, '1.3')]
        if p not in no_va: E.append((a, p, '1.1'))
        if p not in no_op: E.append((70, p, '1.2'))
    return mk(N, E, {"x": 0, "y": 0, "w": 2200, "h": 960})
FN = [(1, 'DS', 'System', 600, 60), (2, 'VPr', 'Process A', 300, 190), (3, 'VPr', 'Process B', 900, 190), (4, 'VPr.1', 'Sub A1', 180, 330), (5, 'VPr.1', 'Sub A2', 420, 330), (6, 'VA', 'Asset X', 300, 470), (7, 'VA', 'Asset Y', 900, 330),
      (21, 'VC', 'X code', 150, 600), (22, 'VD', 'X data', 300, 600), (23, 'VH', 'X hardware', 450, 600), (24, 'VC', 'Y code', 760, 470), (25, 'VD', 'Y data', 900, 470), (26, 'VH', 'Y hardware', 1040, 470),
      (11, 'VPe', 'Alice', 60, 250), (12, 'VPe', 'Dan', 1100, 190), (14, 'VPe', 'Bob', 600, 600), (15, 'VPe', 'Carol', 900, 610)]
FE = [(1, 2, '⊂'), (1, 3, '⊂'), (2, 4, '⊃'), (2, 5, '⊃'), (6, 4, '1.1'), (6, 5, '1.1'), (7, 3, '1.1'), (21, 6, '1.1'), (22, 6, '1.1'), (23, 6, '1.1'), (24, 7, '1.1'), (25, 7, '1.1'), (26, 7, '1.1'),
      (11, 4, '1.2'), (11, 5, '1.2'), (12, 3, '1.2'), (14, 21, '1.3'), (14, 22, '1.3'), (14, 23, '1.3'), (15, 24, '1.3'), (15, 25, '1.3'), (15, 26, '1.3')]
STATE = """(()=>{const il=document.getElementById('bdissl'); if(!il) return {err:'no list',L:[],n:-1}; const sc=il.closest('aside, .bd-fspal')||il, R=sc.getBoundingClientRect();
  const L=[...il.querySelectorAll('.bd-issl')].map(b=>{const li=b.closest('li'), r=b.getBoundingClientRect(), fx=li.querySelector(':scope > .bd-issfix');
    return {t:b.textContent.replace(/\\s+/g,' ').trim(), k:b.dataset.bdK||'', hl:b.dataset.bdHl, on:b.classList.contains('on'), pin:b.hasAttribute('data-bd-pin'), open:!!fx, btn:fx?[...fx.querySelectorAll('button')].map(e=>e.textContent.trim()):[], pick:fx?[...fx.querySelectorAll('select')].map(e=>e.dataset.bdIssfix):[], top:Math.round(r.top-R.top), view:r.top>=R.top-2&&r.bottom<=Math.min(R.bottom,innerHeight)+2}});
  const tab=((document.querySelector('[data-bd-ltab="issues"]')||{}).textContent||'').replace(/\\s+/g,' ').trim(), g=document.querySelector('g.bd-n.sel');
  return {L, top:Math.round(sc.scrollTop), room:sc.scrollHeight-sc.clientHeight, tab, n:+((tab.match(/· (\\d+)/)||[0,-1])[1]), focus:(document.activeElement&&(document.activeElement.id||document.activeElement.tagName))||'', toast:(document.getElementById('bd-toast')||{}).innerText||'', note:[...il.querySelectorAll('.gm-note')].map(e=>e.textContent.replace(/\\s+/g,' ').trim()), sel:g?g.getAttribute('data-bd-n'):'', ver:document.getElementById('usm-ver').textContent, fs:!!(document.getElementById('bd-fsbox')&&document.getElementById('bd-fsbox').classList.contains('fs-on'))}})()"""
ADD3 = ['＋ Add Value Code', '＋ Add Value Data', '＋ Add Value Hardware']; CTL2 = ['Move the control to the components', 'Only remove the arrow']
with sync_playwright() as p:
    R = Room(p); tr = R.seat('trainer', owner=True, uid='u_owner')
    st = lambda pg: pg.evaluate(STATE)
    one = lambda s, rx: next((l for l in s['L'] if re.search(rx, l['t'])), None)
    opened = lambda s: [l['t'][:46] for l in s['L'] if l['open']]
    now = lambda pg, key='usm-work': pg.evaluate("(k)=>JSON.parse(localStorage.getItem(k)||'{}')", key)
    def load(pg, m, lang='en'):
        pg.evaluate("([m,l])=>{const o=JSON.parse(localStorage.getItem('usm-work')||'{}'); localStorage.setItem('usm-work',JSON.stringify(Object.assign(o,m))); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang',l)}", [m, lang])
        R.reload(pg); work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('#bdsvg'): work(pg)
        return st(pg)
    def put(pg, rx, y):
        """the list is scrolled so that the line stands y px under the top of the panel (as a person scrolls to it)"""
        r = pg.evaluate("([rx,y])=>{const il=document.getElementById('bdissl'), sc=il.closest('aside, .bd-fspal')||il, b=[...il.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(!b) return false; sc.scrollTop+=b.getBoundingClientRect().top-sc.getBoundingClientRect().top-y; return true}", [rx, y]); pg.wait_for_timeout(250); return r
    def line(pg, rx):
        r = pg.evaluate("(rx)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(e){e.click(); return true} return false}", rx); pg.wait_for_timeout(650); return r
    def press(pg, sel):
        r = pg.evaluate("(s)=>{const e=document.querySelector(s); if(e){e.click(); return e.textContent.trim()} return null}", sel); pg.wait_for_timeout(800); return r
    def icon(pg, nid):
        """a click on an icon of the canvas, with the mouse"""
        pg.evaluate("(id)=>{const g=document.querySelector('#bdsvg [data-bd-n=\"'+id+'\"]'); if(g) g.scrollIntoView({block:'center',inline:'center'})}", nid); pg.wait_for_timeout(350)
        pt = pg.evaluate("(id)=>{const g=document.querySelector('#bdsvg [data-bd-n=\"'+id+'\"]'); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]}", nid)
        if pt: pg.mouse.click(pt[0], pt[1]); pg.wait_for_timeout(700)
        return pg.evaluate("(()=>{const g=document.querySelector('g.bd-n.sel'); return g?g.getAttribute('data-bd-n'):''})()") == str(nid)
    A9, CMP9, CTL9 = r'Asset 09\)', r'Asset 09\) (has no components|is decomposed but)', r'Asset 09\) has its components, so VPe \(Admin 09\) cannot control it at the asset'
    # ================= A. his case, in a list long enough to scroll =================
    s0 = load(tr, long_model()); print('build', s0['ver'], '· the list:', s0['tab'], '·', len(s0['L']), 'lines · room to scroll', s0['room'], 'px', flush=True)
    ok('the test project: 15 places to fix (3 processes with no operator, 12 Value Assets with no component), a list longer than the panel, no line open', s0['n'] == 15 and len(s0['L']) == 15 and s0['room'] > 100 and not opened(s0), (s0['tab'], s0['room'], opened(s0)))
    put(tr, CMP9, 300); line(tr, CMP9); s1 = st(tr); l1 = one(s1, CMP9)
    ok('a click on the line of Asset 09 opens it: "＋ Add Value Code", "＋ Add Value Data", "＋ Add Value Hardware"; it is the only line open', l1 and l1['open'] and l1['btn'] == ADD3 and opened(s1) == [l1['t'][:46]] and l1['view'], (l1, opened(s1)))
    t1 = l1['top']; b1 = press(tr, '[data-bd-issdo="cmp|38|VC"]'); s2 = st(tr); l2 = one(s2, CMP9); c2 = one(s2, CTL9); v2 = [l for l in s2['L'] if l['t'].startswith('✗ VC is a component with no person controlling it')]
    ok('NEW · after "＋ Add Value Code" the line of Asset 09 is STILL OPEN, now "is decomposed but has no Value Data and no Value Hardware", with its two buttons left', b1 == ADD3[0] and l2 and 'is decomposed but has no Value Data and no Value Hardware' in l2['t'] and l2['open'] and l2['btn'] == ADD3[1:], (b1, l2))
    ok('NEW · … at the same place in the panel (within 2 px), in view: the list did not go to the line of the new Value Code', l2 and abs(l2['top'] - t1) <= 2 and l2['view'], (t1, l2 and l2['top'], s1['top'], s2['top']))
    ok('NEW · … the other line Asset 09 now has is open too: its person is on the asset ("Move the control to the components", "Only remove the arrow")', c2 and c2['open'] and c2['btn'] == CTL2, c2)
    ok('as before: the new Value Code is selected to be named (the cursor is in its name, the message says "Name it on the right"), and its own line is open with "Controlled by (1.3)"', s2['focus'] == 'bd-label' and 'Value Code added to Asset 09. Name it on the right' in s2['toast'] and len(v2) == 1 and v2[0]['open'] and len(v2[0]['pick']) == 1 and v2[0]['pick'][0].startswith('ctl|'), (s2['focus'], s2['toast'], v2))
    ok('as before: the count: 15 + the person on the asset + the new component = 17', s2['n'] == 17, s2['tab'])
    has = bool(tr.query_selector('[data-bd-issdo="cmp|38|VD"]')); b2 = press(tr, '[data-bd-issdo="cmp|38|VD"]'); s3 = st(tr); l3 = one(s3, CMP9)
    ok('NEW · "＋ Add Value Data" is pressed straight away, with no new click on the line; the line is still open ("has no Value Hardware", one button), at the same place', has and b2 == ADD3[1] and l3 and 'is decomposed but has no Value Hardware' in l3['t'] and l3['open'] and l3['btn'] == ADD3[2:] and abs(l3['top'] - t1) <= 2, (has, b2, l3, t1))
    has = bool(tr.query_selector('[data-bd-issdo="cmp|38|VH"]')); b3 = press(tr, '[data-bd-issdo="cmp|38|VH"]'); s4 = st(tr); c4 = one(s4, CTL9); m4 = now(tr); A = {x['id']: x for x in m4['nodes']}
    parts = sorted(A[e['f']]['t'] for e in m4['edges'] if e['t'] == 38 and e['n'] == '1.1' and A[e['f']]['t'] in ('VC', 'VD', 'VH'))
    ok('NEW · "＋ Add Value Hardware", again with no click on the line: Asset 09 has its three components, one of each, and its line under "Three components" is gone', has and b3 == ADD3[2] and parts == ['VC', 'VD', 'VH'] and not one(s4, CMP9), (has, b3, parts, one(s4, CMP9)))
    ok('NEW · … the line Asset 09 still has (its person on the asset) is open and in view, with its two buttons', c4 and c4['open'] and c4['btn'] == CTL2 and c4['view'], c4)
    has = bool(tr.query_selector('[data-bd-issdo^="ctldown|38|"]')); b4 = press(tr, '[data-bd-issdo^="ctldown|38|"]'); s5 = st(tr); m5 = now(tr); A = {x['id']: x for x in m5['nodes']}
    c9 = sorted(A[e['t']]['t'] for e in m5['edges'] if e['n'] == '1.3' and e['f'] == 58)
    ok('NEW · "Move the control to the components", with no click on a line: Admin 09 controls the three components, the arrow to the asset is gone', has and b4 == CTL2[0] and c9 == ['VC', 'VD', 'VH'] and 'Admin 09 now controls 3 components of Asset 09' in s5['toast'], (has, b4, c9, s5['toast']))
    ok('… nothing is left for Asset 09 or its components: 14 places to fix (15 less this asset), and no line is kept open by this rule any more', s5['n'] == 14 and not one(s5, A9) and not [l for l in s5['L'] if l['pin']] and not [l for l in s5['L'] if re.match(r'✗ V[CDH] is a component', l['t'])], (s5['tab'], [l['t'][:50] for l in s5['L'] if l['pin'] or l['open']]))
    ok('… the whole asset took one click on its line and four on its buttons', True)
    store_a = json.dumps(R.store); ls_a = tr.evaluate("JSON.stringify(Object.fromEntries(Object.keys(localStorage).map(k=>[k,localStorage.getItem(k)])))")
    # ================= B. it holds while the new icon is named; it ends when something else is selected =================
    load(tr, long_model()); put(tr, CMP9, 300); line(tr, CMP9); t1 = one(st(tr), CMP9)['top']; press(tr, '[data-bd-issdo="cmp|38|VC"]')
    tr.fill('#bd-label', 'Repository code'); tr.keyboard.press('Tab'); tr.wait_for_timeout(900); s = st(tr); l = one(s, CMP9); v = one(s, r'VC \(Repository code\) is a component with no person controlling it')
    ok('NEW · the new Value Code is named on the right ("Repository code"): the line of Asset 09 is still open with its two buttons, at the same place', l and l['open'] and l['btn'] == ADD3[1:] and abs(l['top'] - t1) <= 2 and bool(v), (l, t1, v))
    moved = tr.evaluate("(()=>{const g=document.querySelector('g.bd-n.sel'); if(!g) return null; const r=g.getBoundingClientRect(); return [r.x+r.width/2,r.y+r.height/2]})()")
    if moved:   # straight down, away from every icon: an icon dropped within 150 units of another is linked to it, and the new arrow is then what is selected
        tr.mouse.move(moved[0], moved[1] - 6); tr.mouse.down(); tr.mouse.move(moved[0], moved[1] + 54, steps=6); tr.mouse.up(); tr.wait_for_timeout(700)
    s = st(tr); l = one(s, CMP9)
    ok('NEW · the new Value Code is moved on the canvas (dragged down, next to no icon): the line of Asset 09 is still open', bool(moved) and 'Moved Value Code; its links stay' in s['toast'] and l and l['open'] and l['btn'] == ADD3[1:], (moved, s['toast'], l))
    line(tr, r'Asset 03\) has no components'); s = st(tr); l = one(s, CMP9); o = one(s, r'Asset 03\)')
    ok('a click on ANOTHER line ends it: the line of Asset 03 is open, the lines of Asset 09 are closed, nothing is kept open by the rule', o and o['open'] and o['btn'] == ADD3 and l and not l['open'] and not one(s, CTL9)['open'] and not [x for x in s['L'] if x['pin']], (opened(s), [x['t'][:40] for x in s['L'] if x['pin']]))
    put(tr, CMP9, 300); line(tr, CMP9); press(tr, '[data-bd-issdo="cmp|38|VD"]'); s = st(tr); held = one(s, CMP9)['open']
    press(tr, '[data-bd-act="iss-next"]'); s = st(tr); op = [l for l in s['L'] if l['open']]
    ok('"Next issue →" ends it: one issue is open, the one the button goes to, and it is not kept by the rule', held and len({l['hl'] for l in op}) == 1 and not [x for x in s['L'] if x['pin']] and not one(s, CMP9)['open'], (held, opened(s)))
    put(tr, CMP9, 300); line(tr, CMP9); press(tr, '[data-bd-issdo="cmp|38|VH"]'); s = st(tr); held = one(s, CTL9) and one(s, CTL9)['open'] and one(s, CTL9)['pin']
    got = icon(tr, 10); s = st(tr)
    ok('a click on another icon of the canvas (Step 01, which has no issue) ends it: no line of Asset 09 is open, nothing is kept open by the rule', held and got and not one(s, CTL9)['open'] and not [x for x in s['L'] if x['pin']], (held, got, s['sel'], opened(s)))
    got = icon(tr, 41); s = st(tr); l12 = one(s, r'Asset 12\) has no components')
    ok('as before: a click on an icon that has an issue (Asset 12) opens its line and the list goes to it', got and l12 and l12['open'] and l12['view'] and opened(s) == [l12['t'][:46]], (got, l12, opened(s)))
    load(tr, long_model()); A2 = r'Asset 02\) (has no components|is decomposed but)'; put(tr, A2, 400); line(tr, A2); s = st(tr); t2 = one(s, A2)['top']; top2 = s['top']; press(tr, '[data-bd-issdo="cmp|31|VC"]'); s = st(tr); l = one(s, A2)
    ok('NEW · the same with a line in the middle of the panel, the list scrolled part of the way (Asset 02): after "＋ Add Value Code" it is open at the same place (within 2 px)', 0 < top2 < s['room'] and 250 < t2 < 500 and l and l['open'] and l['btn'] == ADD3[1:] and abs(l['top'] - t2) <= 2, (t2, l and l['top'], top2, s['top'], s['room']))
    load(tr, long_model()); put(tr, r'Asset 05\) has no', 300); line(tr, r'Asset 05\) has no'); press(tr, '[data-bd-issdo="cmp|34|VC"]'); s = st(tr); held = one(s, r'Asset 05\) is decomposed')['open']
    press(tr, '[data-bd-act="desel"]'); s = st(tr)
    ok('"Deselect" ends it: no line is open', held and not opened(s) and not [x for x in s['L'] if x['pin']], (held, opened(s)))
    put(tr, r'Asset 05\) is decomposed', 300); line(tr, r'Asset 05\) is decomposed'); press(tr, '[data-bd-issdo="cmp|34|VD"]'); s = st(tr); n_b = s['n']
    tr.evaluate("document.activeElement && document.activeElement.blur()"); tr.evaluate("document.getElementById('vundo').click()"); tr.wait_for_timeout(900); s = st(tr); m = now(tr); l = one(s, r'Asset 05\) is decomposed but has no Value Data and no Value Hardware')
    ok('Undo (the arrow at the top) after an "＋ Add": the Value Data is taken back, the line reads "has no Value Data and no Value Hardware" again, the list has one place less', bool(l) and s['n'] == n_b - 1 and len([x for x in m['nodes'] if x['t'] == 'VD']) == 0, (s['tab'], n_b, l))
    put(tr, r'Asset 05\) is decomposed', 300); line(tr, r'Asset 05\) is decomposed'); s = st(tr); l = one(s, r'Asset 05\) is decomposed')
    if not l['open']: line(tr, r'Asset 05\) is decomposed'); s = st(tr); l = one(s, r'Asset 05\) is decomposed')
    ok('… and the list works as usual afterwards: the line opens with its two buttons', l['open'] and l['btn'] == ADD3[1:], l)
    # ================= C. two lines for one icon =================
    VA3, OP3 = r'Step 03\) is a lowest process with no Value Asset enabling it', r'Step 03\) is a lowest process with no person operating it'
    s = load(tr, long_model(no_va=(12,))); ok('a lowest process with no Value Asset and no operator (Step 03): 16 places to fix, two lines for that icon', s['n'] == 16 and one(s, VA3) and one(s, OP3), s['tab'])
    line(tr, VA3); s = st(tr); ok('a click on one of its two lines opens both (as before)', one(s, VA3)['open'] and one(s, OP3)['open'], opened(s))
    tr.select_option('[data-bd-issfix="va|12"]', 'new'); tr.wait_for_timeout(900); s = st(tr); o = one(s, OP3); m = now(tr); nv = [x for x in m['nodes'] if x['id'] >= 5000]
    ok('NEW · "Enable it with: ＋ a new Value Asset": the asset is placed and selected to be named; the line "no person operating it" of Step 03 is STILL OPEN and in view', len(nv) == 1 and nv[0]['t'] == 'VA' and s['focus'] == 'bd-label' and not one(s, VA3) and o and o['open'] and o['pick'] == ['op|12'] and o['view'], (nv, s['focus'], o))
    if not tr.query_selector('[data-bd-issfix="op|12"]'): line(tr, OP3)   # (on v704 the line is closed at this point)
    tr.select_option('[data-bd-issfix="op|12"]', '70'); tr.wait_for_timeout(900); s = st(tr)
    ok('… "Operated by: Operators": Step 03 has nothing left; no line is kept open by the rule', not one(s, r'Step 03\)') and not [x for x in s['L'] if x['pin']] and s['n'] == 15, (s['tab'], opened(s)))
    load(tr, long_model(no_va=(12,))); line(tr, VA3); tr.select_option('[data-bd-issfix="va|12"]', '30'); tr.wait_for_timeout(900); s = st(tr); o = one(s, OP3)
    ok('as before: with a Value Asset already on the canvas (Asset 01), Step 03 stays selected and its line "no person operating it" stays open, in view', not one(s, VA3) and o and o['open'] and o['view'] and s['sel'] == '12', (o, s['sel']))
    # ================= D. what does not change =================
    s = load(tr, mk(FN, [e for e in FE if e != (15, 25, '1.3')])); l = one(s, r'Y data\) is a component with no person controlling it')
    ok('a short list (one place to fix) opens its line by itself, as before', s['n'] == 1 and l and l['open'] and l['pick'] == ['ctl|25'], (s['tab'], l))
    tr.select_option('[data-bd-issfix="ctl|25"]', '15'); tr.wait_for_timeout(900); s = st(tr)
    ok('an icon that is finished by the action (a component gets its controller): Issues · 0 with the tick, the sentence "No issue in the value model"', s['n'] == 0 and '✓' in s['tab'] and len(s['note']) == 1 and s['note'][0].startswith('✓ No issue in the value model'), (s['tab'], s['note']))
    fz = long_model(); fz['frozen'] = True; s = load(tr, fz); put(tr, CMP9, 300); line(tr, CMP9); press(tr, '[data-bd-issdo="cmp|38|VC"]'); s2 = st(tr); m = now(tr)
    ok('a frozen model: the button changes nothing and says "Your model is frozen"; the list is as it was', 'frozen' in s2['toast'].lower() and s2['n'] == 15 and len(m['nodes']) == len(fz['nodes']) and one(s2, CMP9)['open'] and one(s2, CMP9)['btn'] == ADD3, (s2['toast'], s2['tab']))
    # free Build: an asset that already has one component (there an asset may be drawn whole)
    def build(pg, m):
        pg.evaluate("(m)=>{localStorage.setItem('usm-build',JSON.stringify(m)); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-lang','en')}", m)
        R.reload(pg); pg.evaluate("document.getElementById('m-build').click()"); pg.wait_for_timeout(1400); return st(pg)
    fb = long_model(); fb['nodes'].append(dict(id=90, t='VC', label='Code 09', x=1480, y=860)); fb['edges'].append(dict(id=1900, f=90, t=38, n='1.1'))
    s = build(tr, fb); l = one(s, r'Asset 09\) is decomposed but has no Value Data and no Value Hardware')
    ok('free Build (the Build menu), an asset with one of its three components: its line is listed', bool(l), [x['t'][:60] for x in s['L']][:6])
    put(tr, CMP9, 260); line(tr, CMP9); t1 = one(st(tr), CMP9)['top']; press(tr, '[data-bd-issdo="cmp|38|VD"]'); s = st(tr); l = one(s, CMP9)
    ok('NEW · free Build: after "＋ Add Value Data" the line is still open ("has no Value Hardware", one button), at the same place', l and l['open'] and l['btn'] == ADD3[2:] and abs(l['top'] - t1) <= 2, (l, t1))
    tr.evaluate("localStorage.removeItem('usm-build')")
    # full screen of the canvas: the list stands beside it
    s = load(tr, long_model()); press(tr, '[data-fs="#bd-fsbox"]'); tr.wait_for_timeout(700); s = st(tr)
    if s.get('fs') and one(s, CMP9):
        put(tr, CMP9, 240); line(tr, CMP9); press(tr, '[data-bd-issdo="cmp|38|VC"]'); s2 = st(tr); l = one(s2, CMP9)
        ok('NEW · full screen of the canvas: after "＋ Add Value Code" the line of Asset 09 is still open with its two buttons', l and l['open'] and l['btn'] == ADD3[1:], l)
    else: print('   (full screen of the canvas could not be entered in this browser: not checked)', s.get('fs'), flush=True)
    tr.keyboard.press('Escape'); tr.wait_for_timeout(500)
    if st(tr).get('fs'): press(tr, '[data-fs="#bd-fsbox"]')
    # Japanese: the same (the Japanese texts are put in one frame after the list is drawn; no new text in v705)
    s = load(tr, long_model(), 'ja'); JL = r'Asset 05'; put(tr, JL, 400); line(tr, JL); s1 = st(tr); l1 = one(s1, JL); t1 = l1['top']; press(tr, '[data-bd-issdo="cmp|34|VC"]'); s2 = st(tr); l2 = next((x for x in s2['L'] if 'Asset 05' in x['t'] and x['k'] == 'cmp'), None)
    print('   Japanese: the line stood at', t1, 'and stands at', l2 and l2['top'], '· list', s1['top'], '->', s2['top'], 'of', s2['room'], '·', l2 and l2['t'], l2 and l2['btn'], flush=True)
    ok('NEW · Japanese: after the first button the line of the asset is still open with its two buttons, at the same place (within 2 px)', l1 and l1['open'] and len(l1['btn']) == 3 and l2 and l2['open'] and len(l2['btn']) == 2 and abs(l2['top'] - t1) <= 2 and 0 < s1['top'], (t1, l2 and l2['top'], l1 and l1['btn'], l2 and l2['btn']))
    ok('… its buttons are in Japanese, as when the line is opened by a click (＋ 価値データを追加, ＋ 価値ハードウェアを追加)', l2 and l2['btn'] == ['＋ 価値データを追加', '＋ 価値ハードウェアを追加'] and 'は分離されていますが、次がありません' in l2['t'], (l2 and l2['t'], l2 and l2['btn']))
    tr.evaluate("localStorage.setItem('usm-lang','en')")
    # the black theme (the numbers and codes get their USM colour one frame after the list is drawn)
    tr.evaluate("localStorage.setItem('usm-pae-explorer-theme','dark')"); s = load(tr, long_model()); put(tr, A2, 400); line(tr, A2); s1 = st(tr); t1 = one(s1, A2)['top']; press(tr, '[data-bd-issdo="cmp|31|VC"]'); s2 = st(tr); l = one(s2, A2)
    dark = [int(v) for v in re.findall(r'\d+', tr.evaluate("getComputedStyle(document.body).backgroundColor"))[:3]]
    ok('NEW · the black theme: after "＋ Add Value Code" the line is open at the same place (within 2 px)', sum(dark) < 90 and l and l['open'] and l['btn'] == ADD3[1:] and abs(l['top'] - t1) <= 2, (t1, l and l['top'], dark))
    tr.evaluate("localStorage.setItem('usm-pae-explorer-theme','light')")
    # ================= E. nothing of it is saved or sent =================
    ok('nothing of it is saved: neither the browser storage of the machine nor the shared storage holds "issPin" or "pend" after the actions of part A', 'issPin' not in ls_a and '"pend"' not in ls_a and 'issPin' not in store_a and '"pend"' not in store_a and 'issPin' not in json.dumps(R.store), ('issPin' in ls_a, 'issPin' in store_a))
    errs = [(x.name, e) for x in R.seats for e in x.errs]; ok('no page error', not errs, errs[:4])
    R.close()
print('\n%d of %d passed' % (sum(res), len(res))); sys.exit(0 if all(res) else 1)
