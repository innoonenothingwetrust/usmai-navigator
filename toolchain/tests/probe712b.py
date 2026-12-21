"""probe712b.py: where the BIA of an example and of "our project" is kept in the browser, and what one choice on the row of the impact writes."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
_argv = sys.argv; src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")]); sys.argv = _argv
import seats as _s
from playwright.sync_api import sync_playwright
KEYS = """()=>Object.keys(localStorage).map(k=>[k,(localStorage.getItem(k)||'').length,(localStorage.getItem(k)||'').includes('\\\\"pt\\\\"')||(localStorage.getItem(k)||'').includes('"pt"')])"""
with sync_playwright() as p:
    _s.NAV = '/home/claude/site/index_v712.html'; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    work(pg); pg.wait_for_timeout(400)
    if not pg.query_selector('[data-wkx="pick"]'): work(pg)
    pg.select_option('[data-wkx="pick"]', 'bank|3'); pg.wait_for_timeout(2200)
    pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelector('[data-bia-step=\"a2\"]').click()"); pg.wait_for_timeout(700)
    print('keys:', [k for k in pg.evaluate(KEYS) if k[2] or 'work' in k[0]])
    bia = pg.evaluate("()=>{const o=JSON.parse(localStorage.getItem('usm-work-meta')||'null'); return ['usm-work-meta', JSON.stringify(o).slice(0,500), Object.keys(o), Object.keys(o.notes||{})]}")
    print('bia in:', bia[0], bia[2], bia[3]); print(bia[1])
    # one choice on the row of the impact: Operational 4 -> 5
    pg.select_option('tr.bia-imp select[data-bia-k="o"]', '5'); pg.wait_for_timeout(900)
    row = pg.evaluate("()=>[...document.querySelectorAll('#detail table.bia-t tbody tr')].filter(tr=>!tr.classList.contains('bia-d')).slice(0,3).map(tr=>[...tr.children].map(td=>{const s=td.querySelector('select'); return s?s.value:(td.innerText||'').replace(/\\s+/g,' ').trim()}).join(' | '))")
    for r in row: print('  ', r[:200])
    bia2 = pg.evaluate("()=>{const o=JSON.parse(localStorage.getItem('usm-work-meta')||'null'); return ['usm-work-meta', (o.notes||o).bia]}")
    B = json.loads(bia2[1]); print('after the choice · proc with categories:', {k: {c: v.get(c) for c in 'ofgrl'} for k, v in B['proc'].items() if any(v.get(c) for c in 'ofgrl')})
    print('lines:', {k: {c: v.get(c) for c in ('il',) + tuple('ofgrl')} for k, v in list(B['pt'].items())[:6]})
    print('errors', pg.errs[:3]); R.close()
