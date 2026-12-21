"""probe704b.py: the Graph's results page with words that hold characters of markup: nothing typed may become markup, and the page must keep working."""
import sys, json, re, os; sys.path.insert(0, '/home/claude/tests')
from seats import *
WORDS = ['<img src=x onerror="window.__X=1">', 'encryption <b>key</b>', 'a"b', "it's", 'x&amp;y', 'back\\slash', '“smart”', '</script><script>window.__X=2</script>', 'data-gk="P:CK-0001"']
with sync_playwright() as p:
    R = Room(p); pg = R.seat('trainer', owner=True, uid='u_owner', w=1440, h=900)
    pg.evaluate("document.getElementById('m-graph').click()"); pg.wait_for_timeout(1500)
    base = pg.evaluate("({img:document.images.length, b:document.querySelectorAll('#detail b, #gtrail b, #sug b').length, scripts:document.scripts.length})")
    for W in WORDS:
        pg.click('#q'); pg.fill('#q', ''); pg.keyboard.type(W, delay=5); pg.wait_for_timeout(600)
        s = pg.evaluate("(()=>{const s=document.getElementById('sug'); return {first:(s.querySelector('button')||{innerText:''}).innerText.replace(/\\s+/g,' ').trim(), hint:(s.querySelector('.hint')||{innerText:''}).innerText.trim(), img:s.querySelectorAll('img').length, bold:s.querySelectorAll('b').length}})()")
        pg.keyboard.press('Enter'); pg.wait_for_timeout(1100)
        d = pg.evaluate("""(()=>{const d=document.getElementById('detail'); const tr=[...document.querySelectorAll('#gtrail .gtr')].map(b=>b.innerText.replace(/\\s+/g,' ').trim());
          return {h3:(d.querySelector('h3.req')||{innerText:''}).innerText.trim(), empty:(d.querySelector('.empty')||{innerText:''}).innerText.trim(), rows:d.querySelectorAll('.gfr').length, X:window.__X||0, img:document.images.length, scripts:document.scripts.length,
            trail_last:tr[tr.length-1]||'', trail_n:tr.length, key:(()=>{try{return JSON.parse(localStorage.getItem('usm-pae-explorer')||'{}').gk||''}catch(e){return 'ERR'}})(), inj:d.querySelectorAll('h3.req *, .empty *').length, trail_inj:[...document.querySelectorAll('#gtrail .gtr')].filter(b=>b.querySelector('img,b,script,i')).length}})()""")
        print(json.dumps({'typed': W, 'sug': s, 'page': d}, ensure_ascii=False)); print()
    # reload with the last page open: it comes back
    R.reload(pg); pg.wait_for_timeout(800)
    d = pg.evaluate("(()=>{const d=document.getElementById('detail'); return {mode:document.querySelector('.modes [aria-current=\"page\"], .mode[aria-pressed=\"true\"]')?1:0, h3:(d.querySelector('h3.req')||{innerText:''}).innerText.trim(), X:window.__X||0}})()")
    print('after reload', json.dumps(d, ensure_ascii=False), '· base', base, '· page errors', pg.errs[:5]); R.close()
