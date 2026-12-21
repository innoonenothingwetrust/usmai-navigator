"""probe_fix700.py OUTDIR: walk the fix path of the Issues list on the model of probe_iss700 (three whole assets, a person on each)."""
import sys, os, re, json
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.argv = sys.argv[:1]
import importlib.util
spec = importlib.util.spec_from_file_location('pi', '/home/claude/tests/probe_iss700.py'); pi = importlib.util.module_from_spec(spec); spec.loader.exec_module(pi)
from playwright.sync_api import sync_playwright
C = pi.C
def st(pg):
    r = pg.evaluate(pi.READ); return r
def model_now(pg): return pg.evaluate("JSON.parse(localStorage.getItem('usm-work')||'{}')")
with sync_playwright() as p:
    b, pg, errs = C.fresh(p, owner=True, w=1440, h=900); pi.openp(pg); pi.load(pg, pi.model()); pg.wait_for_timeout(600)
    def click_line(rx):
        return pg.evaluate("(rx)=>{const e=[...document.querySelectorAll('.bd-issl')].find(e=>new RegExp(rx).test(e.textContent)); if(e){e.click(); return true} return false}", rx)
    def click_fix(sel):
        return pg.evaluate("(s)=>{const e=document.querySelector(s); if(e){e.click(); return e.textContent.trim()} return null}", sel)
    print('0', st(pg)['tab'], st(pg)['prog'][0])
    print('click line', click_line('Engineering workbench')); pg.wait_for_timeout(600)
    r = st(pg); print('fix:', r['fix']); print('buttons:', pg.evaluate("[...document.querySelectorAll('[data-bd-issdo]')].map(e=>[e.getAttribute('data-bd-issdo'), e.textContent.trim()])"))
    pg.screenshot(path=os.path.join(OUT, 'fix1.png'))
    for t in ('VC', 'VD', 'VH'):
        if not pg.query_selector(f'[data-bd-issdo="cmp|6|{t}"]'): print('reselect', click_line('Engineering workbench')); pg.wait_for_timeout(500)
        print('add', t, click_fix(f'[data-bd-issdo="cmp|6|{t}"]')); pg.wait_for_timeout(700)
        r = st(pg); print('   toast:', pg.inner_text('#bd-toast')[:160]); print('   ', r['tab'], r['prog'][0]); [print('      ', l) for l in r['lines']]
    pg.screenshot(path=os.path.join(OUT, 'fix2.png'))
    m = model_now(pg); N = {n['id']: n for n in m['nodes']}
    print('new nodes:', [(n['id'], n['t'], n.get('label'), round(n['x']), round(n['y'])) for n in m['nodes'] if n['id'] >= 500]); print('new edges:', [(e['f'], e['t'], e['n']) for e in m['edges'] if e['id'] >= 500])
    print('click over', click_line('cannot control it at the asset')); pg.wait_for_timeout(600); r = st(pg); print('fix:', r['fix'])
    print('buttons:', pg.evaluate("[...document.querySelectorAll('[data-bd-issdo]')].map(e=>[e.getAttribute('data-bd-issdo'), e.textContent.trim()])"))
    print('move', click_fix('[data-bd-issdo^="ctldown|6|"]')); pg.wait_for_timeout(700); r = st(pg); print('   toast:', pg.inner_text('#bd-toast')[:200]); print('   ', r['tab'], r['prog'][0]); [print('      ', l) for l in r['lines']]
    m = model_now(pg); print('1.3 edges:', [(N.get(e['f'], {}).get('label'), e['t']) for e in m['edges'] if e['n'] == '1.3'])
    pg.screenshot(path=os.path.join(OUT, 'fix3.png'))
    print('errs', errs[:3]); b.close()
