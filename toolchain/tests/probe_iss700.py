"""probe_iss700.py OUTDIR: what the project canvas shows for a model like Jacques's screenshot of 4 Dec 2026 12:07
(three Value Assets with no components, a person on each): Day 1 progress, the Issues tab, the list. NAV_HTML=/path/page.html for another page."""
import sys, os, re, json
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.path.insert(0, '/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv = sys.argv[:1] + ['__none__']
import c_1109 as C
from base import *
def model(ctl=True, comps=()):
    N = []; E = []
    def n(i, t, l, x, y): N.append(dict(id=i, t=t, label=l, x=x, y=y))
    def e(f, t, k): E.append(dict(id=100 + len(E), f=f, t=t, n=k))
    n(1, 'DS', 'Programme delivery', 640, 70); n(2, 'VPr', 'Systems engineering', 360, 210); n(3, 'VPr', 'Secure manufacturing', 920, 210)
    n(4, 'VPr.1', 'Design', 220, 370); n(5, 'VPr.1', 'Integration & test', 500, 370)
    n(6, 'VA', 'Engineering workbench', 220, 540); n(7, 'VA', 'Test range', 500, 540); n(8, 'VA', 'Production line', 920, 380)
    n(11, 'VPe', 'Design engineers', 80, 250); n(12, 'VPe', 'Test engineers', 640, 300); n(13, 'VPe', 'Line operators', 1120, 210)
    n(14, 'VPe', 'Tool administrators', 80, 620); n(15, 'VPe', 'Range administrators', 660, 620); n(16, 'VPe', 'Plant engineers', 1120, 470)
    e(1, 2, '⊂'); e(1, 3, '⊂'); e(2, 4, '⊃'); e(2, 5, '⊃'); e(6, 4, '1.1'); e(7, 5, '1.1'); e(8, 3, '1.1'); e(11, 4, '1.2'); e(12, 5, '1.2'); e(13, 3, '1.2')
    if ctl: e(14, 6, '1.3'); e(15, 7, '1.3'); e(16, 8, '1.3')
    k = 20
    for a, kinds in comps:
        for q, t in enumerate(kinds):
            n(k, t, '', {6: 120, 7: 400, 8: 820}[a] + 110 * q, 760); e(k, a, '1.1'); k += 1
    return dict(nodes=N, edges=E, seq=500)
def openp(pg):
    pg.click('#m-work'); pg.wait_for_timeout(500); pg.evaluate("document.querySelector('[data-wb-act=\"project\"]').click()"); pg.wait_for_timeout(1000)
def load(pg, m, iss=True):
    pg.evaluate("([m,i])=>{const o=JSON.parse(localStorage.getItem('usm-work')||'{}'); localStorage.setItem('usm-work',JSON.stringify(Object.assign(o,m))); localStorage.setItem('usm-chk-open','0'); localStorage.setItem('usm-iss',i?'1':'0'); localStorage.setItem('usm-bd-ltab','issues'); localStorage.setItem('usm-bd-left','open')}", [m, iss]); C.reload(pg)
    if not pg.query_selector('#bdsvg'): openp(pg)
READ = """(()=>{const q=(s)=>[...document.querySelectorAll(s)].map(e=>e.textContent.replace(/\\s+/g,' ').trim());
  return {prog:q('.wk-day .wk-prog'), tab:q('[data-bd-ltab="issues"]')[0]||'', pill:q('#bd-isspill')[0]||'', lines:q('.bd-issl'), groups:q('.bd-issgt'), why:q('.bd-isswhy'), note:q('#bdissl .gm-note'), fix:q('.bd-issfix'), head:q('.bd-issh'), ver:q('.ver, #ver, .hver')[0]||''}})()"""
if __name__ == '__main__':
    with sync_playwright() as p:
        b, pg, errs = C.fresh(p, owner=True, w=1440, h=900); openp(pg); load(pg, model()); pg.wait_for_timeout(600)
        r = pg.evaluate(READ); print(json.dumps(r, ensure_ascii=False, indent=1)); pg.screenshot(path=os.path.join(OUT, 'case.png'))
        pg.evaluate("document.getElementById('bd-chkpill')?.click()"); pg.wait_for_timeout(600); pg.screenshot(path=os.path.join(OUT, 'case_check.png'))
        print('errs', errs[:3]); b.close()
