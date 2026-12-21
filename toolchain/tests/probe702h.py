import sys, json, re; sys.path.insert(0, '/home/claude/tests')
src = open('/home/claude/tests/t_lead690.py').read(); sys.argv = sys.argv[:1]; exec(src[:src.index("CASES=[")])
def wb(pg): return [b.get('title') for b in pg.evaluate("(()=>{try{return JSON.parse(localStorage.getItem('usm-wb')||'{}').books||[]}catch(e){return []}})()")]
def st(R): return {k: [b.get('title') for b in (v.get('books') or [])] for k, v in R.store.items() if k.startswith('wb/T1')}
with sync_playwright() as p:
    R, tr, a, m = room(p)
    print('after room():   lead', wb(a), '| member', wb(m), '| store', st(R))
    book(R, m, 'MINE-2'); m.wait_for_timeout(1500); R.sync(900); R.sync(900)
    print('member made MINE-2: member', wb(m), '| store', st(R))
    R.reload(m); m.wait_for_timeout(2000); R.sync(900)
    print('member reloaded:    member', wb(m), '| store', st(R), '|', m.evaluate("document.getElementById('tmhud').innerText.replace(/\\s+/g,' ')"))
    R.reload(a); a.wait_for_timeout(2000); R.sync(900)
    print('lead reloaded:      lead', wb(a), '| store', st(R))
    R.close()
