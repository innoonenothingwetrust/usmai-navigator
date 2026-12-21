"""t_e681.py (v681): Jacques' E1 slide, 28 Nov 2026.
A person is an operator OR a controller; sharing is allowed (one person on several processes or several components, several people on one
component, one asset on several processes); every asset has its three components; the security side is the mirror.
Drags are done on the real Build canvas. Needs guide/capture/c_1109.py and base.py.   Run: python3 t_e681.py"""
import sys, os, re, json
sys.path.insert(0, '/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv = sys.argv[:1] + ['__none__']
import c_1109 as C
from base import *
OKS = []
def ok(n, c, i=''): OKS.append(bool(c)); print('PASS' if c else 'FAIL', n, '' if c else '-> ' + str(i)[:500]); sys.stdout.flush()
edges = lambda pg, k='usm-build': pg.evaluate("(k)=>(JSON.parse(localStorage.getItem(k)||'{}').edges||[]).map(e=>[e.f,e.t,e.n])", k)
nodesxy = lambda pg: pg.evaluate("()=>Object.fromEntries((JSON.parse(localStorage.getItem('usm-build')||'{}').nodes||[]).map(n=>[n.id,[n.t,n.label,n.x,n.y]]))")
def model(side, full=False, both=False, whole=False):
    V = side == 'V'
    T = dict(DS='DS', P='VPr', SP='VPr.1', A='VA', C='VC', D='VD', H='VH', Pe='VPe') if V else dict(DS='SS', P='SPr', SP='SPr.1', A='SA', C='SC', D='SD', H='SH', Pe='SPe')
    en, op, ct = ('1.1', '1.2', '1.3') if V else ('3.3', '3.4', '3.5'); N = []; E = []
    def n(i, t, l, x, y): N.append(dict(id=i, t=T[t], label=l, x=x, y=y))
    def e(f, t, k): E.append(dict(id=100 + len(E), f=f, t=t, n=k))
    n(1, 'DS', 'System', 600, 60); n(2, 'P', 'Process A', 300, 200); n(3, 'P', 'Process B', 900, 200); n(4, 'SP', 'Sub A1', 150, 380); n(5, 'SP', 'Sub A2', 450, 380)
    n(6, 'A', 'Asset X', 300, 560); n(8, 'C', 'X code', 100, 740); n(9, 'D', 'X data', 300, 740); n(10, 'H', 'X hardware', 500, 740); n(14, 'Pe', 'Alice', 700, 380); n(15, 'Pe', 'Bob', 900, 560)
    e(1, 2, '⊂'); e(1, 3, '⊂'); e(2, 4, '⊃'); e(2, 5, '⊃'); e(6, 4, en)
    for c in (8, 9, 10): e(c, 6, en)
    e(14, 4, op); e(15, 9, ct)
    if full:   # everything the slide asks, with sharing: Alice operates three processes, Bob and Carol control, two controllers on X data, Asset X enables three processes
        n(16, 'Pe', 'Carol', 100, 900); e(6, 5, en); e(6, 3, en); e(14, 5, op); e(14, 3, op); e(15, 8, ct); e(15, 10, ct); e(16, 9, ct)
        if whole: n(7, 'A', 'Asset Y (whole)', 900, 380); e(7, 3, en)
        if both: e(14, 8, ct)
    return dict(nodes=N, edges=E, seq=500), (en, op, ct)
def drag(pg, a, b):
    N = nodesxy(pg); sx, sy = canvas_pt(pg, N[str(a)][2], N[str(a)][3]); tx, ty = canvas_pt(pg, N[str(b)][2], N[str(b)][3])
    pg.mouse.move(sx, sy); pg.mouse.down(); pg.mouse.move((sx + tx) / 2, (sy + ty) / 2, steps=6); pg.mouse.move(tx, ty, steps=6); pg.wait_for_timeout(150); pg.mouse.up(); pg.wait_for_timeout(500)
    return pg.inner_text('#bd-toast')
def load(pg, m, key='usm-build'):
    pg.evaluate("([k,m])=>{const o=JSON.parse(localStorage.getItem(k)||'{}'); localStorage.setItem(k,JSON.stringify(Object.assign(o,m))); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss','0')}", [key, m]); C.reload(pg)
with sync_playwright() as p:
    # ---- 1. the canvas: what a drag accepts and refuses, value side then security side
    for side in ('V', 'S'):
        m, (en, op, ct) = model(side); sd = 'value' if side == 'V' else 'security'
        b, pg, errs = C.fresh(p, owner=True); load(pg, m); pg.click('#m-build'); pg.wait_for_timeout(1200)
        def step(name, a, bb, k, want, why=''):
            e0 = edges(pg); t = drag(pg, a, bb); e1 = edges(pg); made = [a, bb, k] in e1 and [a, bb, k] not in e0
            ok(f'{sd}: {name}', made == want and (want or (why in t and len(e1) == len(e0))), (made, t[:200], e1[len(e0):]))
        step('an operator is linked to a second process', 14, 5, op, True)
        step('an operator dropped on a component is refused: operator or controller, not both', 14, 8, ct, False, 'operates a process, so it cannot also control an asset')
        step('a controller is linked to a second component', 15, 8, ct, True)
        step('a controller dropped on a process is refused, and no other arrow is drawn', 15, 3, op, False, 'controls an asset, so it cannot also operate a process')
        step('a second operator on the same process is accepted', 14, 3, op, True)
        step('one asset enables a second process', 6, 5, en, True)
        step('one asset enables a third process', 6, 3, en, True)
        step('a person dropped on a decomposed process is refused, and no other arrow is drawn', 14, 2, op, False, 'is decomposed: a person operates its lowest sub-processes')
        step('a person dropped on an asset that has its components is refused', 15, 6, ct, False, 'has its code, data and hardware')
        ok(f'{sd}: no page error', not errs, errs[:2]); b.close()
    # ---- 2. two controllers on one component (separation of duties): a third person with no role yet
    b, pg, errs = C.fresh(p, owner=True); m, _ = model('V'); m['nodes'].append(dict(id=20, t='VPe', label='Dan', x=900, y=380)); load(pg, m); pg.click('#m-build'); pg.wait_for_timeout(1200)
    e0 = edges(pg); t = drag(pg, 20, 9); e1 = edges(pg)
    ok('a second person is accepted as controller of a component that already has one (separation of duties)', [20, 9, '1.3'] in e1 and [15, 9, '1.3'] in e1, (t[:150], e1[len(e0):]))
    b.close()
    # ---- 3. the checks of Day 1 (the E1 set), on the project canvas
    def day1(pg): return pg.evaluate("(()=>{const d=document.querySelector('.wk-day'); return d ? d.innerText : ''})()")
    def checks(extra):
        b, pg, errs = C.fresh(p, owner=True); pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(900)
        m, _ = model('V', full=True, **extra); load(pg, m, 'usm-work'); pg.wait_for_timeout(600)
        if not pg.query_selector('#bdsvg'): pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(900)
        prog = pg.evaluate("[...document.querySelectorAll('.wk-day .wk-prog')].map(e=>e.textContent)")
        pg.evaluate("document.getElementById('bd-chkpill')?.click()"); pg.wait_for_timeout(500); side = pg.evaluate("(document.querySelector('#bd-grid .bd-side')||document.body).innerText")
        pg.evaluate("document.getElementById('bd-chkpill')?.click()"); pg.wait_for_timeout(300); pg.evaluate("localStorage.setItem('usm-iss','1'); localStorage.setItem('usm-bd-ltab','issues')"); C.reload(pg); pg.wait_for_timeout(700)
        if not pg.query_selector('#bdsvg'): pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(900)
        iss = pg.evaluate("[...document.querySelectorAll('.bd-issl')].map(e=>e.textContent.trim())"); return b, pg, errs, prog, side, iss
    b, pg, errs, prog, side, iss = checks({})
    ok('a model with every statement of the slide and shared people and assets: Day 1 is 8 of 8', prog and prog[0] == '8/8', prog)
    ok('… and Issues lists nothing', iss == [], iss); ok('… no page error', not errs, errs[:2]); b.close()
    b, pg, errs, prog, side, iss = checks(dict(whole=True))
    ok('one asset left whole: Day 1 is 7 of 8', prog and prog[0] == '7/8', prog)
    ok('… the line reads "Every Value Asset has its three components, one of each (1 of 2)"', 'Every Value Asset has its three components, one of each (1 of 2)' in side, side[:900]); b.close()
    b, pg, errs, prog, side, iss = checks(dict(both=True))
    ok('a person who both operates and controls (a model from before the rule): Day 1 is 7 of 8', prog and prog[0] == '7/8', prog)
    ok('… the line reads "A person operates or controls, not both · 1 person does both"', 'A person operates or controls, not both · 1 person does both' in side, side[:900])
    ok('… Issues lists Alice under "Operator or controller"', any('Alice' in x and 'both operates a process and controls an asset' in x for x in iss), iss)
    pg.evaluate("(()=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>/both operates/.test(e.textContent)); if(e) e.click()})()"); pg.wait_for_timeout(600)
    has = pg.evaluate("!!document.querySelector('[data-bd-issdo^=\"rolesplit|14|op\"]') && !!document.querySelector('[data-bd-issdo^=\"rolesplit|14|ctl\"]')")
    ok('… clicking it offers "Keep as operator · a new person controls" and "Keep as controller · a new person operates"', has)
    if has: pg.evaluate("document.querySelector('[data-bd-issdo^=\"rolesplit|14|op\"]').click()"); pg.wait_for_timeout(800)
    e2 = edges(pg, 'usm-work'); newp = [e for e in e2 if e[2] == '1.3' and e[1] == 8 and e[0] not in (14, 15, 16)]
    ok('"Keep as operator": Alice keeps her three operate arrows and a new person takes her control arrow', sum(1 for e in e2 if e[0] == 14 and e[2] == '1.2') == 3 and not any(e[0] == 14 and e[2] == '1.3' for e in e2) and len(newp) == 1, e2)
    prog = pg.evaluate("[...document.querySelectorAll('.wk-day .wk-prog')].map(e=>e.textContent)"); ok('… Day 1 is back to 8 of 8', prog and prog[0] == '8/8', prog)
    ok('… no page error', not errs, errs[:2]); b.close()
    # ---- 4. the three example projects follow the rules, in English and in Japanese
    for lang in ('en', 'ja'):
        b, pg, errs = C.fresh(p, owner=True)
        if lang == 'ja': pg.evaluate("localStorage.setItem('usm-lang','ja')"); C.reload(pg)
        pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(900); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1200)
        for ex in ('bank|3', 'hospital|3', 'plant|3'):
            pg.select_option('[data-wkx="pick"]', ex); pg.wait_for_timeout(2000)
            m = pg.evaluate("JSON.parse(localStorage.getItem('usm-work')||'{}')"); N = {n['id']: n for n in m['nodes']}; E = m['edges']
            both = [N[i].get('label') for i in {e['f'] for e in E if e['n'] in ('1.2', '3.4')} & {e['f'] for e in E if e['n'] in ('1.3', '3.5')}]
            def parts(a): return {N[e['f']]['t'] for e in E if e['t'] == a and e['n'] in ('1.1', '3.3') and e['f'] in N and re.match(r'[VS][CDH]$', N[e['f']]['t'])}
            whole = [n.get('label') for n in N.values() if n['t'] in ('VA', 'SA') and len(parts(n['id'])) != 3]
            prog = pg.evaluate("[...document.querySelectorAll('.wk-day .wk-prog')].map(e=>e.textContent)")
            issn = pg.evaluate("(document.querySelector('[data-bd-ltab=\"issues\"]')||document.getElementById('bd-isspill')||{}).textContent||''")
            ok(f'{lang}: example {ex.split("|")[0]}: no person does both, every asset has its three components, Day 1 is 8 of 8, Issues 0', not both and not whole and prog[0] == '8/8' and '· 0' in issn, (both, whole, prog, issn))
            if lang == 'ja':
                labs = pg.evaluate("[...document.querySelectorAll('#bdsvg .bd-n')].map(g=>[...g.querySelectorAll('text')].map(t=>t.textContent).join(' '))")
                eng = [l for l in labs if re.search(r'· (Code|Data|Hardware)$', l) or 'Security platform administrators' in l]
                ok(f'ja: example {ex.split("|")[0]}: the new component names and the new person are drawn in Japanese', not eng, eng[:4])
            pg.evaluate("localStorage.removeItem('usm-work-ex')"); C.reload(pg); pg.evaluate("document.getElementById('m-work').click()"); pg.wait_for_timeout(700); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1000)
        ok(f'{lang}: examples: no page error', not errs, errs[:2]); b.close()
    # ---- 5. Japanese: the refusal is translated
    b, pg, errs = C.fresh(p, owner=True); m, _ = model('V'); load(pg, m); pg.evaluate("localStorage.setItem('usm-lang','ja')"); C.reload(pg); pg.click('#m-build'); pg.wait_for_timeout(1300)
    t = drag(pg, 14, 8); pg.wait_for_timeout(500); t = pg.inner_text('#bd-toast')
    ok('Japanese: the refusal of an operator on a component is shown in Japanese', '運用者かコントローラーのどちらか' in t and 'cannot' not in t, t[:200]); b.close()
print(f' {sum(OKS)}/{len(OKS)}'); sys.exit(0 if all(OKS) else 1)
