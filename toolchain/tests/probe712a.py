"""probe712a.py VER [OUTDIR]: the BIA of the three example projects, read from the screen.
   For each example (bank, hospital, plant) and each day (2, 3): step B as text (every process, its risk, its protection, its quadrant);
   step A2: the choices it offers, by kind, and its rows; "Copy as text" is not clicked. On v712 also a picture of A2 (black, 1440 px).
   Output: JSON on stdout (or OUTDIR/probe712a_VER.json). Used to compare v711 with v712: the figures of the examples must not move."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
VER = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
_argv = sys.argv; src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")]); sys.argv = _argv
import seats as _s
from playwright.sync_api import sync_playwright
A2 = """()=>{const T=document.querySelector('#detail table.bia-t'); if(!T) return null; const rows=[...T.querySelectorAll('tbody tr')].map(tr=>({cls:tr.className, cells:[...tr.children].map(td=>{const s=td.querySelector('select'); return s?('['+(s.dataset.biaK)+(s.dataset.biaP?'@P':s.dataset.biaPt?'@L':'')+'='+(s.value||'–')+']'):(td.innerText||'').replace(/\\s+/g,' ').trim()})}));
  const sel=[...T.querySelectorAll('select')].map(s=>(s.dataset.biaP?'process':s.dataset.biaPt?'line':'other')+':'+s.dataset.biaK); const n={}; sel.forEach(k=>{n[k]=(n[k]||0)+1});
  return {rows, n, lede:(document.querySelector('#detail p.lede')||{}).innerText||'', note:[...document.querySelectorAll('#detail p.gm-muted')].map(p=>p.innerText).slice(-1)[0]||''}}"""
BL = """()=>[...document.querySelectorAll('#detail .bia-subl li, #detail table.bia-t tbody tr')].map(e=>(e.innerText||'').replace(/\\s+/g,' ').trim()).filter(Boolean)"""
with sync_playwright() as p:
    _s.NAV = '/home/claude/site/index_v%s.html' % VER; R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900); D = {}
    pg.evaluate("()=>{localStorage.setItem('usm-pae-explorer-theme','dark'); localStorage.setItem('usm-lang','en')}"); R.reload(pg)
    D['_ver'] = pg.evaluate("document.getElementById('usm-ver').textContent").strip()
    step = lambda k: (pg.evaluate("k=>{const e=document.querySelector('[data-bia-step=\"'+k+'\"]'); if(e) e.click()}", k), pg.wait_for_timeout(700))
    for ex in ('bank', 'hospital', 'plant'):
        for day in (3,):
            work(pg); pg.wait_for_timeout(400)
            if not pg.query_selector('[data-wkx="pick"]'): work(pg)
            pg.select_option('[data-wkx="pick"]', '%s|%d' % (ex, day)); pg.wait_for_timeout(2200)
            pg.evaluate("document.getElementById('m-bia').click()"); pg.wait_for_timeout(1200)
            step('b'); D['%s|%d|B' % (ex, day)] = pg.evaluate(BL)
            step('a2'); D['%s|%d|A2' % (ex, day)] = pg.evaluate(A2)
            if OUT and ex == 'bank' and day == 3: pg.screenshot(path=os.path.join(OUT, 'a2_bank3_v%s.png' % VER))
    D['_errs'] = pg.errs[:5]; R.close()
txt = json.dumps(D, ensure_ascii=False, indent=1)
if OUT: open(os.path.join(OUT, 'probe712a_%s.json' % VER), 'w', encoding='utf8').write(txt)
print(D['_ver'], '· page errors', D['_errs']); a = D['bank|3|A2']; print('A2 bank day 3: choices', a and a['n']); print('lede:', a and a['lede'][:150]); print('note:', a and a['note'][:120])
for r in (a or {'rows': []})['rows'][:9]: print('  ', r['cls'][:14].ljust(14), ' | '.join(r['cells'])[:230])
