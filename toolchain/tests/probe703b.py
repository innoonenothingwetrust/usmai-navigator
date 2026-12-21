import sys, json, re; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
def titles(pg): return [b.get('title') for b in pg.evaluate("(()=>{try{return JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]}catch(e){return []}})()")]
hudt = lambda pg: pg.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')")
with sync_playwright() as p:
    R, tr, a, m = room(p)
    print('before: lead', titles(a), '| member', titles(m), '| store', {k: [b.get('title') for b in v.get('books', [])] for k, v in R.store.items() if k.startswith('wb/T1')})
    hand(R, a, dev(m)); m.wait_for_timeout(1500); R.sync(900)
    print('after hand-over: old lead', hudt(a)[:30], titles(a), '| new lead', hudt(m)[:30], titles(m), '| store', {k: [b.get('title') for b in v.get('books', [])] for k, v in R.store.items() if k.startswith('wb/T1')})
    R.close()
