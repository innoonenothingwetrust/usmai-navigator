"""probe_place700.py OUTDIR: where the '＋ Add Value …' buttons of the Issues list put the three components of an asset that had none, in three layouts."""
import sys, os, re, json
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.argv = sys.argv[:1]
import importlib.util
spec = importlib.util.spec_from_file_location('pi', '/home/claude/tests/probe_iss700.py'); pi = importlib.util.module_from_spec(spec); spec.loader.exec_module(pi)
from playwright.sync_api import sync_playwright
C = pi.C
def layout(kind):
    N = []; E = []
    def n(i, t, l, x, y): N.append(dict(id=i, t=t, label=l, x=x, y=y))
    def e(f, t, k): E.append(dict(id=100 + len(E), f=f, t=t, n=k))
    if kind == 'room':      # assets high on the canvas, room below
        n(1, 'DS', 'System', 600, 70); n(2, 'VPr', 'Process A', 320, 190); n(3, 'VPr', 'Process B', 860, 190); n(6, 'VA', 'Asset A', 320, 340); n(7, 'VA', 'Asset B', 860, 340)
        n(11, 'VPe', 'Operator A', 140, 190); n(12, 'VPe', 'Operator B', 1040, 190); n(14, 'VPe', 'Controller A', 140, 340); n(15, 'VPe', 'Controller B', 1040, 340)
        e(1, 2, '⊂'); e(1, 3, '⊂'); e(6, 2, '1.1'); e(7, 3, '1.1'); e(11, 2, '1.2'); e(12, 3, '1.2'); e(14, 6, '1.3'); e(15, 7, '1.3')
    if kind == 'bottom':    # the usual tree on the default canvas: the assets are the lowest icons, near the bottom edge
        n(1, 'DS', 'System', 600, 70); n(2, 'VPr', 'Process A', 320, 200); n(3, 'VPr', 'Process B', 860, 200); n(4, 'VPr.1', 'Sub A1', 200, 370); n(5, 'VPr.1', 'Sub A2', 440, 370)
        n(6, 'VA', 'Asset A1', 200, 560); n(7, 'VA', 'Asset A2', 440, 560); n(8, 'VA', 'Asset B', 860, 380)
        n(11, 'VPe', 'Operator A', 60, 250); n(12, 'VPe', 'Operator B', 1040, 200); n(14, 'VPe', 'Controller A', 320, 620); n(16, 'VPe', 'Controller B', 1040, 380)
        e(1, 2, '⊂'); e(1, 3, '⊂'); e(2, 4, '⊃'); e(2, 5, '⊃'); e(6, 4, '1.1'); e(7, 5, '1.1'); e(8, 3, '1.1'); e(11, 4, '1.2'); e(11, 5, '1.2'); e(12, 3, '1.2'); e(14, 6, '1.3'); e(14, 7, '1.3'); e(16, 8, '1.3')
    return dict(nodes=N, edges=E, seq=500)
def run(p, kind, m):
    b, pg, errs = C.fresh(p, owner=True, w=1440, h=900); pi.openp(pg); pi.load(pg, m); pg.wait_for_timeout(600)
    pg.evaluate("(()=>{const h=[...document.querySelectorAll('button')].find(b=>/Hide brief/.test(b.textContent)); if(h) h.click()})()"); pg.wait_for_timeout(300)
    assets = [n for n in m['nodes'] if n['t'] == 'VA']
    for a in assets:
        for t in ('VC', 'VD', 'VH'):
            if not pg.query_selector(f'[data-bd-issdo="cmp|{a["id"]}|{t}"]'):
                pg.evaluate("(l)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>e.textContent.includes('('+l+')')&&/has no|is decomposed but/.test(e.textContent)); if(e) e.click()}", a['label']); pg.wait_for_timeout(450)
            pg.evaluate("(s)=>{const e=document.querySelector(s); if(e) e.click()}", f'[data-bd-issdo="cmp|{a["id"]}|{t}"]'); pg.wait_for_timeout(600)
    mm = pg.evaluate("JSON.parse(localStorage.getItem('usm-work')||'{}')"); A = {n['id']: n for n in mm['nodes']}
    for a in assets:
        cs = [(A[e['f']]['t'], round(A[e['f']]['x'] - a['x']), round(A[e['f']]['y'] - a['y'])) for e in mm['edges'] if e['t'] == a['id'] and e['n'] == '1.1' and A[e['f']]['t'] in ('VC', 'VD', 'VH')]
        print(kind, a['label'], '-> components at (dx, dy) from the asset:', cs)
    print(kind, 'canvas', mm.get('vb'), pg.evaluate(pi.READ)['tab'])
    pg.evaluate("document.querySelector('#bd-scroll')?.scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    bb = pg.evaluate("(()=>{const r=document.querySelector('#bd-scroll').getBoundingClientRect(); return [r.left,r.top,r.width,r.height]})()")
    pg.screenshot(path=os.path.join(OUT, f'place_{kind}.png')); print(kind, 'errs', errs[:2]); b.close()
if __name__ == '__main__':
    with sync_playwright() as p:
        for kind in ('room', 'bottom'): run(p, kind, layout(kind))
