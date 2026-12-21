"""v680: the centre card of the Graph Connections map. On WHITE its box and lettering are exactly those of v678 (the last page before the colour work);
on BLACK the box is solid in its family colour with black lettering on gold and orange, white on red and blue.
Run:  python3 t_w680.py            (opens site/index.html and site/index678.html; needs guide/capture/c_1109.py and base.py)"""
import sys, os, json, subprocess
ROLE = os.environ.get('W680_ROLE')
if ROLE:
    sys.path.insert(0, '/home/claude/guide/capture'); os.chdir('/home/claude/guide/capture'); sys.argv = sys.argv[:1] + ['__none__']
    import c_1109 as C
    from base import *
    JS = "(()=>{const r=document.querySelector('.gm0c'),t=document.querySelector('.gmt0');if(!r||!t)return null;return [(r.getAttribute('class').match(/f-\\w+/)||[''])[0],getComputedStyle(r).fill,getComputedStyle(t).fill,t.textContent.trim().slice(0,40)]})()"
    out = {}
    with sync_playwright() as p:
        b, pg, errs = C.fresh(p, owner=True)
        for th in ('light', 'dark'):
            pg.evaluate("(t)=>localStorage.setItem('usm-pae-explorer-theme',t)", th); pg.reload(wait_until='commit'); pg.wait_for_timeout(3500)
            pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1200)
            n = pg.evaluate("(()=>{[...document.querySelectorAll('#gstart .layer-h')].forEach(h=>{if(h.getAttribute('aria-expanded')==='false')h.click()}); return document.querySelectorAll('#gstart button:not(.layer-h)').length})()")
            rows = []
            for i in range(0, n, max(1, n // 60)):
                pg.evaluate("(i)=>{[...document.querySelectorAll('#gstart .layer-h')].forEach(h=>{if(h.getAttribute('aria-expanded')==='false')h.click()}); document.querySelectorAll('#gstart button:not(.layer-h)')[i].click()}", i); pg.wait_for_timeout(600)
                r = pg.evaluate(JS)
                if r: rows.append([i] + r)
                pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(450)
            out[th] = rows
        out['errs'] = errs; b.close()
    print('JSON' + json.dumps(out)); sys.exit(0)
def run(page):
    e = dict(os.environ, W680_ROLE='1', NAV_HTML=page)
    o = subprocess.run([sys.executable, os.path.abspath(__file__)], env=e, capture_output=True, text=True, timeout=1500).stdout
    return json.loads([l for l in o.split('\n') if l.startswith('JSON')][-1][4:])
new = run(os.environ.get('W680_PAGE', '/home/claude/site/index.html')); old = run('/home/claude/site/index678.html')
ok = 0; tot = 0
def chk(name, cond, info=''):
    global ok, tot; tot += 1; ok += bool(cond); print(('PASS ' if cond else 'FAIL ') + name, info)
W = 'rgb(255, 255, 255)'; K = 'rgb(0, 0, 0)'
COL = {'f-gold': 'rgb(255, 192, 0)', 'f-red': 'rgb(192, 0, 0)', 'f-blue': 'rgb(0, 0, 255)', 'f-orange': 'rgb(255, 153, 0)'}
nl, ol = new['light'], old['light']
fams = sorted({r[1] for r in nl})
chk('the sample holds gold, red, blue and orange centre cards', all(f in fams for f in COL), str(fams) + ' in %d maps' % len(nl))
chk('white: same maps opened on both pages', [r[0] for r in nl] == [r[0] for r in ol] and [r[4] for r in nl] == [r[4] for r in ol])
d = [(a[4], a[2], b[2]) for a, b in zip(nl, ol) if a[2] != b[2]]
chk('white: every centre box has the fill it had in v678', not d, str(d[:3]))
d = [(a[4], a[1], a[3], b[3]) for a, b in zip(nl, ol) if a[3] != b[3]]
chk('white: every centre lettering has the colour it had in v678', not d, str(d[:3]))
chk('white: no centre lettering is white', not [r for r in nl if r[3] == W])
nd = new['dark']
d = [r for r in nd if r[1] in COL and r[2] != COL[r[1]]]
chk('black: gold, red, blue and orange cards are solid in their colour', not d, str(d[:3]))
d = [r for r in nd if (r[1] in ('f-gold', 'f-orange') and r[3] != K) or (r[1] in ('f-red', 'f-blue') and r[3] != W)]
chk('black: black lettering on gold and orange, white on red and blue', not d, str(d[:3]))
chk('no page error', not new['errs'], str(new['errs'][:2]))
print(' %d/%d' % (ok, tot)); sys.exit(0 if ok == tot else 1)
