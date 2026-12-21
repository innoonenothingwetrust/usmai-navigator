"""probe_iss705a.py (7 Dec 2026, Jacques 09:37: 'I open one up, I respond, it does the action and closes back up. I have to refind it, reopen it.
   So when you're working with one entity with multiple things to do, make sure that stays open.')
   What the Issues list of the project does after an action taken in it: which lines are open (their "Do:" shown), and whether the line
   that was worked on is still in view. Prints the state after each step; no PASS/FAIL (run it on v704 and on the new build and compare).
   usage: [NAV_HTML=/path/page.html] python3 probe_iss705a.py [OUTDIR for pictures]"""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
OUT = sys.argv[1] if len(sys.argv) > 1 else ''
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
def mk(nodes, edges): return {"nodes": [dict(id=i, t=t, label=l, x=x, y=y) for i, t, l, x, y in nodes], "edges": [dict(id=100 + k, f=f, t=t, n=n) for k, (f, t, n) in enumerate(edges)], "seq": 500, "title": "", "frozen": False, "vb": None}
HN = [(1, 'DS', 'Programme delivery', 640, 70), (2, 'VPr', 'Systems engineering', 360, 210), (3, 'VPr', 'Secure manufacturing', 920, 210), (4, 'VPr.1', 'Design', 220, 370), (5, 'VPr.1', 'Integration & test', 500, 370),
      (6, 'VA', 'Engineering workbench', 220, 540), (7, 'VA', 'Test range', 500, 540), (8, 'VA', 'Production line', 920, 380), (11, 'VPe', 'Design engineers', 80, 250), (12, 'VPe', 'Test engineers', 640, 300), (13, 'VPe', 'Line operators', 1120, 210),
      (14, 'VPe', 'Tool administrators', 80, 620), (15, 'VPe', 'Range administrators', 660, 620), (16, 'VPe', 'Plant engineers', 1120, 470)]
HE = [(1, 2, '⊂'), (1, 3, '⊂'), (2, 4, '⊃'), (2, 5, '⊃'), (6, 4, '1.1'), (7, 5, '1.1'), (8, 3, '1.1'), (11, 4, '1.2'), (12, 5, '1.2'), (13, 3, '1.2')]
HC = [(14, 6, '1.3'), (15, 7, '1.3'), (16, 8, '1.3')]
FN = [(1, 'DS', 'System', 600, 60), (2, 'VPr', 'Process A', 300, 190), (3, 'VPr', 'Process B', 900, 190), (4, 'VPr.1', 'Sub A1', 180, 330), (5, 'VPr.1', 'Sub A2', 420, 330), (6, 'VA', 'Asset X', 300, 470), (7, 'VA', 'Asset Y', 900, 330),
      (21, 'VC', 'X code', 150, 600), (22, 'VD', 'X data', 300, 600), (23, 'VH', 'X hardware', 450, 600), (24, 'VC', 'Y code', 760, 470), (25, 'VD', 'Y data', 900, 470), (26, 'VH', 'Y hardware', 1040, 470),
      (11, 'VPe', 'Alice', 60, 250), (12, 'VPe', 'Dan', 1100, 190), (14, 'VPe', 'Bob', 600, 600), (15, 'VPe', 'Carol', 900, 610)]
FE = [(1, 2, '⊂'), (1, 3, '⊂'), (2, 4, '⊃'), (2, 5, '⊃'), (6, 4, '1.1'), (6, 5, '1.1'), (7, 3, '1.1'), (21, 6, '1.1'), (22, 6, '1.1'), (23, 6, '1.1'), (24, 7, '1.1'), (25, 7, '1.1'), (26, 7, '1.1'),
      (11, 4, '1.2'), (11, 5, '1.2'), (12, 3, '1.2'), (14, 21, '1.3'), (14, 22, '1.3'), (14, 23, '1.3'), (15, 24, '1.3'), (15, 25, '1.3'), (15, 26, '1.3')]
STATE = """(()=>{const il=document.getElementById('bdissl'); if(!il) return {err:'no list'}; const sc=il.closest('aside, .bd-fspal')||il, R=sc.getBoundingClientRect();
  const L=[...il.querySelectorAll('.bd-issl')].map(b=>{const li=b.closest('li'), r=b.getBoundingClientRect(), fx=li.querySelector(':scope > .bd-issfix');
    return {t:b.textContent.replace(/\\s+/g,' ').trim().slice(0,92), on:b.classList.contains('on'), open:!!fx, btn:fx?[...fx.querySelectorAll('button,select')].map(e=>e.tagName==='SELECT'?'[pick: '+(e.closest('label').querySelector('span')||{}).textContent+']':e.textContent.trim()):[], view:r.top>=R.top-2&&r.bottom<=Math.min(R.bottom,innerHeight)+2}});
  const s=(window.BD&&BD.sel)||null; return {n:L.length, L, top:Math.round(sc.scrollTop), tab:(document.querySelector('[data-bd-ltab="issues"]')||{}).textContent||'', sel:(document.querySelector('#bd-insp-sec h4')||{}).textContent||'', focus:(document.activeElement&&(document.activeElement.id||document.activeElement.tagName))||''}})()"""
def show(pg, what):
    s = pg.evaluate(STATE); print('\n' + what, '|', s.get('tab', '').strip(), '| list scrolled to', s.get('top'), '| focus:', s.get('focus'), flush=True)
    for l in s.get('L', []):
        print('   %s %s %s' % ('OPEN ' if l['open'] else '     ', 'in view' if l['view'] else 'OUT    ', l['t']) + ('   -> ' + ' · '.join(l['btn']) if l['btn'] else ''), flush=True)
    return s
with sync_playwright() as p:
    R = Room(p); tr = R.seat('trainer', owner=True, uid='u_owner')
    print('build', tr.evaluate("document.getElementById('usm-ver').textContent"), flush=True)
    def load(pg, m):
        pg.evaluate("([m])=>{const o=JSON.parse(localStorage.getItem('usm-work')||'{}'); localStorage.setItem('usm-work',JSON.stringify(Object.assign(o,m))); localStorage.removeItem('usm-work-ex'); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open'); localStorage.setItem('usm-pae-explorer-theme','dark')}", [m])
        R.reload(pg); work(pg); pg.wait_for_timeout(500)
        if not pg.query_selector('#bdsvg'): work(pg)
    def line(pg, rx):
        r = pg.evaluate("(rx)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(e){e.click(); return true} return false}", rx); pg.wait_for_timeout(600); return r
    def press(pg, sel):
        r = pg.evaluate("(s)=>{const e=document.querySelector(s); if(e){e.click(); return e.textContent.trim()} return null}", sel); pg.wait_for_timeout(750); return r
    shot = lambda n: OUT and tr.screenshot(path=f'{OUT}/{n}.png')
    # ---- S1: an asset with no component: three things to do on ONE line
    print('\n===== S1. three Value Assets with no component (his case of 4 Dec): the line of one asset, then "+ Add Value Code"'); load(tr, mk(HN, HE + HC))
    show(tr, 'S1.0 at the start'); line(tr, r'Engineering workbench\) has no components'); show(tr, 'S1.1 the line of Engineering workbench is clicked'); shot('s1_1_line_open')
    print('   pressed:', press(tr, '[data-bd-issdo="cmp|6|VC"]')); show(tr, 'S1.2 after "+ Add Value Code"'); shot('s1_2_after_add_code')
    b = tr.query_selector('[data-bd-issdo="cmp|6|VD"]'); print('   is "+ Add Value Data" of that asset on the screen without a new click on its line?', bool(b))
    if not b: line(tr, r'Engineering workbench\) is decomposed but')
    print('   pressed:', press(tr, '[data-bd-issdo="cmp|6|VD"]')); show(tr, 'S1.3 after "+ Add Value Data"')
    b = tr.query_selector('[data-bd-issdo="cmp|6|VH"]'); print('   is "+ Add Value Hardware" of that asset on the screen without a new click on its line?', bool(b))
    if not b: line(tr, r'Engineering workbench\) is decomposed but')
    print('   pressed:', press(tr, '[data-bd-issdo="cmp|6|VH"]')); show(tr, 'S1.4 after "+ Add Value Hardware"'); shot('s1_4_after_three')
    # ---- S2: his picture of 7 Dec: a person on an asset that has its components
    print('\n===== S2. a person on an asset that has its components; two components of another asset with nobody'); load(tr, mk(FN, [e for e in FE if e not in ((14, 22, '1.3'), (14, 23, '1.3'))] + [(15, 7, '1.3')]))
    show(tr, 'S2.0 at the start'); line(tr, r'Asset Y\) has its components'); show(tr, 'S2.1 the line of Asset Y is clicked'); shot('s2_1_line_open')
    print('   pressed:', press(tr, '[data-bd-issdo^="ctloff|7|"]')); show(tr, 'S2.2 after "Only remove the arrow"')
    # ---- S3: a lowest process with no asset and no operator: two lines for ONE icon
    print('\n===== S3. a lowest process with no Value Asset and no operator (two lines for one icon)'); load(tr, mk(FN, [e for e in FE if e not in ((6, 5, '1.1'), (11, 5, '1.2'))]))
    show(tr, 'S3.0 at the start'); line(tr, r'Sub A2\) is a lowest process with no Value Asset'); show(tr, 'S3.1 its line "no Value Asset" is clicked')
    tr.select_option('[data-bd-issfix="va|5"]', 'new'); tr.wait_for_timeout(800); show(tr, 'S3.2 after "Enable it with: + a new Value Asset"'); shot('s3_2_after_new_asset')
    load(tr, mk(FN, [e for e in FE if e not in ((6, 5, '1.1'), (11, 5, '1.2'))])); line(tr, r'Sub A2\) is a lowest process with no Value Asset')
    tr.select_option('[data-bd-issfix="va|5"]', '6'); tr.wait_for_timeout(800); show(tr, 'S3.3 the same, with an asset already on the canvas (Asset X)')
    print('\npage errors:', tr.errs[:3]); R.close()
